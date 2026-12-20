# -*- coding: utf-8 -*-
"""Kit Atlas · MINECRAFT (13-dic-2026): modelos de bloque DEL JUEGO → malla voxel para atlas.js (capa «voxel»).
Lee blockstates/*.json + models/block/*.json (padres, texturas «#ref», elementos con from/to, uv, rotación de cara y de
elemento, cullface, tintindex, shade) tal como los usa el juego, y arma una malla con:
  · caras ocultas eliminadas (cullface contra bloque lleno y opaco), sombreado de cara del juego (arriba 1 · abajo .5 ·
    norte/sur .8 · este/oeste .6) y oclusión ambiental por vértice (iluminación suave),
  · tinte de bioma (hierba/follaje del colormap del juego; abedul y abeto con su color fijo),
  · ANIMACIÓN en la GPU: cada vértice lleva su grupo (sube del papel), su «pop» (aparece bloque a bloque), su «fuera»
    (lo borra una explosión) y la ventana en que la cara está tapada por su vecino (así, mientras un vecino aún no aparece
    o ya voló, la cara SE VE y nunca hay agujeros).
Uso: M = Mundo(); M.pon(x, y, z, "oak_stairs", facing="east", half="bottom"); … ; M.guarda(carpeta, nombre)
Texturas: videos/_kit_atlas3d/modelos_mc (extraer.py). Atlas con celdas de 32 px (tile de 16 + 8 px de borde envuelto)
para que el mipmap no mezcle texturas vecinas.
"""
import json
import math
import os
import struct

import numpy as np
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
MC = os.path.join(RAIZ, "videos", "_kit_atlas3d", "modelos_mc")
NUNCA = 1e9
# Paquete de texturas opcional (15-dic-2026, mc_herobrine): MC_PACK=programmer_art usa las texturas VIEJAS (pre-1.14, el look
# de Alpha/Beta 2010) que trae el juego en assets/minecraft/resourcepacks/programmer_art.zip (extraído a
# modelos_mc/programmer_art/); lo que el paquete no trae sale del juego actual.
PACK = os.environ.get("MC_PACK", "")


def tex_png(nombre):
    if PACK:
        p = os.path.join(MC, PACK, "assets", "minecraft", "textures", nombre + ".png")
        if os.path.exists(p):
            return p
    return os.path.join(MC, "textures", nombre + ".png")
DIRS = {"down": (0, -1, 0), "up": (0, 1, 0), "north": (0, 0, -1), "south": (0, 0, 1), "west": (-1, 0, 0), "east": (1, 0, 0)}
SOMBRA = {"down": .5, "up": 1.0, "north": .8, "south": .8, "west": .6, "east": .6}
TRANSPARENTES = ("leaves", "glass", "ice", "water")
FOLLAJE_FIJO = {"birch_leaves": (128, 167, 85), "spruce_leaves": (97, 153, 97), "cherry_leaves": (255, 255, 255)}


def _j(ruta):
    return json.load(open(ruta, encoding="utf-8"))


def _limpio(n):
    n = n.replace("minecraft:", "")
    return n


class Modelos:
    """resuelve blockstate + modelo (cadena de padres) → lista de elementos con texturas concretas."""

    def __init__(self):
        self.cache_m, self.cache_b = {}, {}

    def modelo(self, nombre):
        nombre = _limpio(nombre)
        if nombre in self.cache_m:
            return self.cache_m[nombre]
        d = _j(os.path.join(MC, "models", nombre + ".json"))
        tex, elems, ao = {}, None, True
        cadena = [d]
        while "parent" in cadena[-1] and not _limpio(cadena[-1]["parent"]).startswith("builtin/"):
            cadena.append(_j(os.path.join(MC, "models", _limpio(cadena[-1]["parent"]) + ".json")))
        for m in reversed(cadena):
            tex.update(m.get("textures", {}))
            if "elements" in m:
                elems = m["elements"]
            if "ambientocclusion" in m:
                ao = m["ambientocclusion"]

        def res(t, n=0):
            while t.startswith("#") and n < 10:
                t = tex.get(t[1:], t); n += 1
            return _limpio(t)
        out = []
        for e in elems or []:
            caras = {}
            for k, f in e.get("faces", {}).items():
                caras[k] = dict(f, texture=res(f["texture"]))
            out.append(dict(e, faces=caras))
        self.cache_m[nombre] = (out, ao)
        return out, ao

    def estado(self, bloque, props):
        """blockstate → [(modelo, x, y)]"""
        if bloque not in self.cache_b:
            self.cache_b[bloque] = _j(os.path.join(MC, "blockstates", bloque + ".json"))
        bs = self.cache_b[bloque]
        P = {k: str(v).lower() for k, v in props.items()}

        def casa(cond):
            if "OR" in cond:
                return any(casa(c) for c in cond["OR"])
            if "AND" in cond:
                return all(casa(c) for c in cond["AND"])
            return all(P.get(k) in str(v).split("|") for k, v in cond.items())
        res = []
        if "variants" in bs:
            for clave, var in bs["variants"].items():
                req = dict(kv.split("=") for kv in clave.split(",")) if clave else {}
                if all(P.get(k) == v for k, v in req.items()):
                    var = var[0] if isinstance(var, list) else var
                    res.append((var["model"], var.get("x", 0), var.get("y", 0)))
                    break
            if not res:                                  # props incompletas: la primera variante
                var = list(bs["variants"].values())[0]
                var = var[0] if isinstance(var, list) else var
                res.append((var["model"], var.get("x", 0), var.get("y", 0)))
        else:
            for parte in bs["multipart"]:
                if "when" not in parte or casa(parte["when"]):
                    a = parte["apply"]; a = a[0] if isinstance(a, list) else a
                    res.append((a["model"], a.get("x", 0), a.get("y", 0)))
        return res


def _rot_var(p, xr, yr):
    """rota un punto (0-16) del bloque por la variante: primero x, luego y (horario visto desde arriba)."""
    x, y, z = p[0] - 8, p[1] - 8, p[2] - 8
    for _ in range((xr // 90) % 4):
        y, z = -z, y
    for _ in range((yr // 90) % 4):
        x, z = -z, x
    return (x + 8, y + 8, z + 8)


def _rot_dir(d, xr, yr):
    x, y, z = d
    for _ in range((xr // 90) % 4):
        y, z = -z, y
    for _ in range((yr // 90) % 4):
        x, z = -z, x
    return (x, y, z)


def _nombre_dir(v):
    for k, d in DIRS.items():
        if d == tuple(int(round(c)) for c in v):
            return k
    return None


def _uv_defecto(cara, f, t):
    x1, y1, z1 = f; x2, y2, z2 = t
    return {"up": [x1, z1, x2, z2], "down": [x1, 16 - z2, x2, 16 - z1], "north": [16 - x2, 16 - y2, 16 - x1, 16 - y1],
            "south": [x1, 16 - y2, x2, 16 - y1], "west": [z1, 16 - y2, z2, 16 - y1], "east": [16 - z2, 16 - y2, 16 - z1, 16 - y1]}[cara]


def _esquinas(cara, f, t):
    """4 esquinas (orden antihorario visto desde fuera) y su (fu, fv): fu → derecha del que mira, fv → abajo."""
    x1, y1, z1 = f; x2, y2, z2 = t
    if cara == "up":
        P = [(x1, y2, z1), (x1, y2, z2), (x2, y2, z2), (x2, y2, z1)]
        F = [((p[0] - x1) / max(x2 - x1, 1e-6), (p[2] - z1) / max(z2 - z1, 1e-6)) for p in P]
    elif cara == "down":
        P = [(x1, y1, z1), (x2, y1, z1), (x2, y1, z2), (x1, y1, z2)]
        F = [((p[0] - x1) / max(x2 - x1, 1e-6), (z2 - p[2]) / max(z2 - z1, 1e-6)) for p in P]
    elif cara == "north":
        P = [(x1, y1, z1), (x1, y2, z1), (x2, y2, z1), (x2, y1, z1)]
        F = [((x2 - p[0]) / max(x2 - x1, 1e-6), (y2 - p[1]) / max(y2 - y1, 1e-6)) for p in P]
    elif cara == "south":
        P = [(x1, y1, z2), (x2, y1, z2), (x2, y2, z2), (x1, y2, z2)]
        F = [((p[0] - x1) / max(x2 - x1, 1e-6), (y2 - p[1]) / max(y2 - y1, 1e-6)) for p in P]
    elif cara == "west":
        P = [(x1, y1, z1), (x1, y1, z2), (x1, y2, z2), (x1, y2, z1)]
        F = [((p[2] - z1) / max(z2 - z1, 1e-6), (y2 - p[1]) / max(y2 - y1, 1e-6)) for p in P]
    else:  # east
        P = [(x2, y1, z1), (x2, y2, z1), (x2, y2, z2), (x2, y1, z2)]
        F = [((z2 - p[2]) / max(z2 - z1, 1e-6), (y2 - p[1]) / max(y2 - y1, 1e-6)) for p in P]
    return P, F


def _rot_elem(p, rot):
    if not rot or not rot.get("angle"):
        return p
    o = rot["origin"]; a = math.radians(rot["angle"]); ax = rot["axis"]
    x, y, z = p[0] - o[0], p[1] - o[1], p[2] - o[2]
    c, s = math.cos(a), math.sin(a)
    k = 1 / math.cos(a) if rot.get("rescale") else 1
    if ax == "y":
        x, z = x * c + z * s, -x * s + z * c
        x, z = x * k, z * k
    elif ax == "x":
        y, z = y * c - z * s, y * s + z * c
        y, z = y * k, z * k
    else:
        x, y = x * c - y * s, x * s + y * c
        x, y = x * k, y * k
    return (x + o[0], y + o[1], z + o[2])


class Atlas:
    CEL, TILE, PAD, COLS = 32, 16, 8, 32

    def __init__(self):
        self.idx = {}

    def tile(self, nombre):
        if nombre not in self.idx:
            self.idx[nombre] = len(self.idx)
        return self.idx[nombre]

    def uv(self, nombre, u, v):
        """u, v en píxeles 0-16 del tile → uv del atlas (v hacia arriba, como three.js con flipY)."""
        i = self.tile(nombre)
        cx, cy = (i % self.COLS) * self.CEL + self.PAD, (i // self.COLS) * self.CEL + self.PAD
        return (cx + u) / self.ancho(), 1 - (cy + v) / self.alto()

    def ancho(self):
        return self.COLS * self.CEL

    def alto(self, n=None):
        n = n if n is not None else 1024 // self.CEL * self.COLS      # tamaño fijo: 1024 × 1024 (1024 texturas)
        return 1024

    def guarda(self, ruta):
        A = Image.new("RGBA", (self.ancho(), self.alto()), (0, 0, 0, 0))
        for nombre, i in self.idx.items():
            p = tex_png(nombre)
            im = Image.open(p).convert("RGBA")
            im = im.crop((0, 0, im.width, im.width))         # animadas: el primer cuadro
            if im.width != 16:
                im = im.resize((16, 16), Image.NEAREST)
            cx, cy = (i % self.COLS) * self.CEL, (i // self.COLS) * self.CEL
            cel = Image.new("RGBA", (self.CEL, self.CEL), (0, 0, 0, 0))
            for dx in (-1, 0, 1):                              # borde envuelto de 8 px (la textura se repite)
                for dy in (-1, 0, 1):
                    cel.paste(im, (self.PAD + dx * 16, self.PAD + dy * 16))
            A.paste(cel, (cx, cy))
        A.save(ruta)


def color_bioma(mapa="grass", temp=.8, hum=.4):
    im = Image.open(os.path.join(MC, "textures", "colormap", mapa + ".png")).convert("RGB")
    hum = hum * temp
    return im.getpixel((int((1 - temp) * 255), int((1 - hum) * 255)))


class Mundo:
    """bloques con su tiempo. pon(x, y, z, nombre, sube=grupo_t, pop=t, **props)."""

    def __init__(self, temp=.8, hum=.4):
        self.B = {}                     # (x, y, z) → dict(nombre, props, sube, pop, fuera)
        self.M = Modelos()
        self.hierba = color_bioma("grass", temp, hum)
        self.follaje = color_bioma("foliage", temp, hum)

    def pon(self, x, y, z, nombre, sube=0.0, pop=-NUNCA, fuera=NUNCA, **props):
        self.B[(x, y, z)] = dict(nombre=nombre, props=props, sube=sube, pop=pop, fuera=fuera)

    def quita(self, x, y, z):
        self.B.pop((x, y, z), None)

    def get(self, x, y, z):
        return self.B.get((x, y, z))

    # ---------------------------------------------------------------- forma de cada bloque (cacheada por nombre+props)
    def _forma(self, b):
        clave = (b["nombre"], tuple(sorted(b["props"].items())))
        if not hasattr(self, "_fc"):
            self._fc = {}
        if clave in self._fc:
            return self._fc[clave]
        partes = []
        if b["nombre"] == "water":                       # el agua no tiene modelo (la pinta el juego aparte): bloque de 14/16
            cara = lambda d: dict(texture="block/water_still", tintindex=0, cullface=d)  # noqa: E731
            el = dict(faces={d: cara(d) for d in DIRS}, **{"from": [0, 0, 0], "to": [16, 14, 16]})
            el["faces"]["up"].pop("cullface")
            self._fc[clave] = ([([el], False, 0, 0)], False, False, "agua")
            return self._fc[clave]
        if b["nombre"] == "lava":                        # la lava tampoco tiene modelo: bloque opaco de 15/16 (mc_farlands, 19-dic)
            cara = lambda d: dict(texture="block/lava_still", cullface=d)  # noqa: E731
            el = dict(faces={d: cara(d) for d in DIRS}, **{"from": [0, 0, 0], "to": [16, 15, 16]})
            el["faces"]["up"].pop("cullface")
            self._fc[clave] = ([([el], False, 0, 0)], False, True, "solido")
            return self._fc[clave]
        for modelo, xr, yr in self.M.estado(b["nombre"], b["props"]):
            elems, ao = self.M.modelo(modelo)
            partes.append((elems, ao, xr, yr))
        lleno = (len(partes) == 1 and len(partes[0][0]) == 1 and partes[0][0][0]["from"] == [0, 0, 0]
                 and partes[0][0][0]["to"] == [16, 16, 16])
        opaco = lleno and not any(s in b["nombre"] for s in TRANSPARENTES)
        clase = "planta" if any(e.get("rotation") and e["rotation"].get("angle") in (45, -45) and e["rotation"]["axis"] == "y"
                                for el, _, _, _ in partes for e in el) else "solido"
        self._fc[clave] = (partes, lleno, opaco, clase)
        return self._fc[clave]

    def _opaco(self, p):
        b = self.B.get(p)
        return b is not None and self._forma(b)[2]

    def _listo(self, b, DR, DP):
        return max(b["sube"] + DR, (b["pop"] + DP) if b["pop"] > -NUNCA / 2 else -NUNCA)

    def _tinte(self, b, tex):
        n = b["nombre"]
        if n in FOLLAJE_FIJO:
            return FOLLAJE_FIJO[n]
        if "leaves" in n:
            return self.follaje
        return self.hierba

    # ---------------------------------------------------------------- malla
    def malla(self, atlas, DR=1.0, DP=.35):
        """→ {clase: dict(arrays)}. DR = duración de la subida de un grupo; DP = del «pop» de un bloque."""
        sal = {}
        for (x, y, z), b in self.B.items():
            partes, lleno, opaco, clase = self._forma(b)
            if b["nombre"] == "water":
                clase = "agua"
            listo = self._listo(b, DR, DP)
            S = sal.setdefault(clase, dict(pos=[], nor=[], uv=[], col=[], t=[], h=[], c=[], idx=[]))
            for elems, ao_m, xr, yr in partes:
                for e in elems:
                    f, t = e["from"], e["to"]
                    for cara, fc in e["faces"].items():
                        cull = fc.get("cullface")
                        nd = _rot_dir(DIRS[cara], xr, yr)                       # normal tras la variante
                        hideFrom, hideTo = NUNCA, NUNCA
                        if cull:
                            cd = _rot_dir(DIRS[cull], xr, yr)
                            q = (x + cd[0], y + cd[1], z + cd[2])
                            nb = self.B.get(q)
                            if nb is not None and (self._opaco(q) or (nb["nombre"] == b["nombre"] and "glass" in b["nombre"])
                                                   or (nb["nombre"] == "water" and b["nombre"] == "water")):
                                if nb["sube"] == b["sube"] and nb["pop"] == b["pop"] and (nb["fuera"] == b["fuera"]
                                                                                       or (nb["fuera"] >= NUNCA / 2
                                                                                           and b["fuera"] >= NUNCA / 2)):
                                    continue                    # tapada siempre (19-dic: también si se van JUNTOS)
                                hideFrom = max(listo, self._listo(nb, DR, DP))
                                hideTo = nb["fuera"]
                                if hideFrom >= hideTo:
                                    hideFrom = NUNCA
                        P, F = _esquinas(cara, f, t)
                        uvr = fc.get("uv") or _uv_defecto(cara, f, t)
                        rot = fc.get("rotation", 0)
                        tex = fc["texture"]
                        som = SOMBRA[_nombre_dir(nd) or "up"] if e.get("shade", True) else 1.0
                        tin = self._tinte(b, tex) if "tintindex" in fc else (255, 255, 255)
                        if b["nombre"] == "water":
                            tin = (63, 118, 228)
                        base = len(S["pos"]) // 3
                        aos = self._ao(x, y, z, cara, P, xr, yr) if (lleno and ao_m and clase == "solido") else [1, 1, 1, 1]
                        for k in range(4):
                            fu, fv = F[k]
                            for _ in range((rot // 90) % 4):
                                fu, fv = fv, 1 - fu
                            u = uvr[0] + (uvr[2] - uvr[0]) * fu
                            v = uvr[1] + (uvr[3] - uvr[1]) * fv
                            p = _rot_elem(P[k], e.get("rotation"))
                            p = _rot_var(p, xr, yr)
                            S["pos"] += [x + p[0] / 16, y + p[1] / 16, z + p[2] / 16]
                            S["nor"] += list(nd)
                            S["uv"] += list(atlas.uv(tex, min(max(u, .01), 15.99), min(max(v, .01), 15.99)))
                            k_ = som * aos[k]
                            S["col"] += [tin[0] / 255 * k_, tin[1] / 255 * k_, tin[2] / 255 * k_]
                            S["t"] += [b["sube"], b["pop"], b["fuera"], 0]
                            S["h"] += [hideFrom, hideTo]
                            S["c"] += [x + .5, y + .5, z + .5]
                        # dos triángulos; si la AO es dispareja se gira la diagonal (como el juego)
                        if aos[0] + aos[2] < aos[1] + aos[3]:
                            S["idx"] += [base + 1, base + 2, base + 3, base + 1, base + 3, base]
                        else:
                            S["idx"] += [base, base + 1, base + 2, base, base + 2, base + 3]
        return sal

    def _ao(self, x, y, z, cara, P, xr, yr):
        n = _rot_dir(DIRS[cara], xr, yr)
        res = []
        for p in P:
            p = _rot_var(p, xr, yr)
            # esquina del vértice en coords de bloque (0/1) → vecinos en el plano de la cara
            cx, cy, cz = [0 if c < 8 else 1 for c in p]
            off = [(-1 if c == 0 else 1) for c in (cx, cy, cz)]
            ejes = [i for i in range(3) if n[i] == 0]
            a = [0, 0, 0]; a[ejes[0]] = off[ejes[0]]
            b = [0, 0, 0]; b[ejes[1]] = off[ejes[1]]
            base = (x + n[0], y + n[1], z + n[2])
            s1 = self._opaco((base[0] + a[0], base[1] + a[1], base[2] + a[2]))
            s2 = self._opaco((base[0] + b[0], base[1] + b[1], base[2] + b[2]))
            cc = self._opaco((base[0] + a[0] + b[0], base[1] + a[1] + b[1], base[2] + a[2] + b[2]))
            nivel = 0 if (s1 and s2) else 3 - (s1 + s2 + cc)
            res.append((.45, .62, .8, 1.0)[nivel])
        return res

    # ---------------------------------------------------------------- guardar
    def guarda(self, carpeta, nombre, DR=1.0, DP=.35, extra=None):
        os.makedirs(carpeta, exist_ok=True)
        atlas = Atlas()
        sal = self.malla(atlas, DR, DP)
        cab = dict(DR=DR, DP=DP, atlas=nombre + "_atlas.png", bin=nombre + ".bin", mallas={})
        buf = bytearray()
        for clase, S in sal.items():
            d = {}
            for k, dt, n in (("pos", "f", 3), ("nor", "f", 3), ("uv", "f", 2), ("col", "f", 3), ("t", "f", 4), ("h", "f", 2),
                             ("c", "f", 3), ("idx", "I", 1)):
                arr = np.asarray(S[k], dtype=np.float32 if dt == "f" else np.uint32)
                while len(buf) % 4:
                    buf.append(0)
                d[k] = [len(buf), int(arr.size), n]
                buf += arr.tobytes()
            cab["mallas"][clase] = d
            print(f"  {clase}: {len(S['pos']) // 3} vértices, {len(S['idx']) // 3} triángulos")
        open(os.path.join(carpeta, nombre + ".bin"), "wb").write(bytes(buf))
        atlas.guarda(os.path.join(carpeta, nombre + "_atlas.png"))
        cab["tiles"] = atlas.idx
        cab["celda"] = [Atlas.CEL, Atlas.PAD, Atlas.ancho(atlas), atlas.alto()]
        if extra:
            cab.update(extra)
        json.dump(cab, open(os.path.join(carpeta, nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
        return cab
