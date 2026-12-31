# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de tes_desaparecidos (29-dic-2026, Gavilán): «15 enemigos de Skyrim que llevas AÑOS matando MAL».
Idea: EL SUELO TE DICE DÓNDE PONERTE (tinta roja = donde te paras siempre; oro = donde funciona). Cada pelea va en su SALA REAL del juego (salas.py) con los
monstruos y sus animaciones del juego (actores.py). Capas nuevas en capas_enemigos.js. Tiempos GLOBALES anclados a la voz (`G`); `toma` los pasa a local.
  bash atlas/chq.sh   (= _base.py + _tomas_cuerpo.py → tomas.py → tomas/*.json → chequeo, repetidos, cuota)"""
import json
import math
import os
import re
import sys
import unicodedata

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
W_, H_ = 1920, 1080
MAPA8K = "/videos/_atlas_tamriel/mapas/skyrim_8k.jpg"
IMG = "/videos/tes_desaparecidos/atlas/img"
MT = "/videos/_kit_atlas3d/modelos_tes/"
GIRO_MAX = 35


class G(float):
    """segundo GLOBAL: sumar o restar un número da otro G; restar dos G da una duración (float)."""
    def __add__(s, o): return G(float(s) + float(o))
    __radd__ = __add__
    def __sub__(s, o): return float(s) - float(o) if isinstance(o, G) else G(float(s) - float(o))


def mezcla(a, b, k):
    return G(float(a) + (float(b) - float(a)) * k)


# ------------------------------------------------------------------ voz: palabras con su segundo ABSOLUTO
_TLR, _TLE = os.path.join(V, "timeline.json"), os.path.join(AQUI, "_timeline_estimado.json")
ESTIMADO = not os.path.exists(_TLR)
TL = json.load(open(_TLE if ESTIMADO else _TLR, encoding="utf-8"))
if ESTIMADO:
    print("  AVISO: sin timeline.json → tiempos ESTIMADOS (_timeline_estimado.json); rehacer con la voz real")
FRASES = {f["key"]: f for e in TL["escenas"] for f in e["frases"]}


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def W(key, pal, n=0):
    """segundo GLOBAL en que empieza la n-ésima palabra de la frase `key` que empieza por `pal` (sin acentos)."""
    p = _n(pal)
    hits = [w["s"] for w in FRASES[key]["words"] if _n(w["w"]).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"{key}: no está «{pal}» (n={n})")
    return G(hits[n])


F = lambda key: G(FRASES[key]["t0"])
E = lambda key: G(FRASES[key]["t1"])

# ------------------------------------------------------------------ lugares
CO = json.load(open(os.path.join(AQUI, "coords.json"), encoding="utf-8"))
# pueblos y ciudades: el ícono DIBUJADO del papel (lo que ve el espectador), no la coordenada calculada (rev/coords_check.jpg)
DIBUJO = {"helgen": [.5240, .7420], "riverwood": [.5325, .6500], "riften": [.877, .787], "puente": [.2555, .274], "whiterun": [.544, .515], "shors": [.845, .697],
          "solitude": [.339, .200], "windhelm": [.782, .398], "markarth": [.106, .494], "dawnstar": [.5615, .205], "darkwater": [.7633, .6028], "hillgrund": [.6750, .5485],
          "luz_oscura": [.836, .868], "dawnguard": [.912, .784], "solstheim": [.905, .135], "establo_markarth": [.128, .487]}


def U(nombre):
    return list(DIBUJO[nombre]) if nombre in DIBUJO else [round(CO[nombre][0], 4), round(CO[nombre][1], 4)]


LISTA, VENTANAS, PRO_TOMA, EXTRA_TOMA, SFX, TOMAS = {}, {}, {}, {}, {}, {}

def _norte_arriba(camara):
    """el mapa nunca queda de lado: comprime los giros a ±GIRO_MAX conservando el ritmo (copiado de wow_oro_60)."""
    ks = [q for q in camara if "giro" in q]
    if not ks:
        return camara
    gs, prev = [], None
    for q in ks:
        g = ((q["giro"] + 180) % 360) - 180
        if prev is not None:
            while g - prev > 180:
                g -= 360
            while g - prev < -180:
                g += 360
        gs.append(g); prev = g
    lo, hi = min(gs), max(gs)
    if max(abs(lo), abs(hi)) > GIRO_MAX:
        c, span = (lo + hi) / 2, hi - lo
        f = min(1.0, 2 * GIRO_MAX / span) if span > 0 else 1.0
        gs = [(g - c) * f for g in gs]
    for q, g in zip(ks, gs):
        q["giro"] = round(g, 2)
    return camara



def mejora(nombre, g0, g1, capas, camara, EX, L):
    """Mejoras del Ajolote (24-dic): capas PRO (atlas3d_capas.md §13) + acabado AAA con paleta sobria (estilo_atlas3d.md §14.1). Tiempos GLOBALES: `loc` los pasa."""
    EX["modulos"] = ["/nucleo/atlas3d/capas_pro.js"] + EX["modulos"]
    EX.update(calidad="aaa", tonemap=True, bloomUmbral=.77, bloomRadio=15, bloom=.2,
              ambientacion=dict(tinte=[1.0, 1.0, 1.0], sat=.93, contraste=1.03, solTinte=.05, ao=.4, sol=1.16, relleno=.66, tonemap=True, rim=dict(color="#b8d0f2", int=.5)))
    n = max([b for _, b in EX["noche"]]) if isinstance(EX.get("noche"), list) else 0
    pro = dict(tipo="pro", muestras=32 if nombre == "at_gancho" else 24, sombraNubes=.18, sol=[[0, list(EX["sol"])]],
               viento=dict(dir=[-.8, .3], fuerza=.05, vel=1.1),
               niebla=dict(densidad=.004, base=0, alto=1.3, dia=1.0, color="#c4bba8" if n < .3 else "#8c93a3", rayo="#ffe9c4", rayos=.25, max=90, grumos=.6, g=.55),
               lente=dict(obturador=.5, apertura=5, foco=1.0, sol=.015), bloom=dict(k=.24, umbral=.80, abre=.8), ao=.5, aoRadio=.4,
               color=dict(exposicion=1.17 + .10 * n, contraste=1.05, sat=.98, vineta=.24, grano=.008, sombras="#dfe9f7", luces="#fff3e0"))
    for k, v in PRO_TOMA.get(nombre, {}).items():
        pro[k] = {**pro[k], **v} if isinstance(pro.get(k), dict) else v
    capas.append(pro)
    for c in capas:
        if c.get("tipo") == "modelo" and c.get("mancha") is True: c["mancha"] = "auto"
    capas += [dict(c) for c in EXTRA_TOMA.get(nombre, lambda a, b: [])(g0, g1)]


sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(V)), "nucleo", "atlas3d"))
import chequeo as CQ  # noqa: E402  (misma proyección que el candado)


def acomoda(capas, cam, fin, prof=75.0, asp=16 / 9):
    """cada letrero entero dentro del cuadro TODA su vida (y fuera de la franja del aviso de arriba en los primeros 3 s): lo mueve lo mínimo sobre el papel y, si ni así, lo achica"""
    for c in capas:
        if c.get("tipo") != "letrero": continue
        a, b = max(0, c["t0"]) + .1, min(fin, c["t1"]) - .1
        ts = [a + (b - a) * i / 39 for i in range(40)] if b > a else [a]
        cs = [(t, CQ.camara_en(cam, t)) for t in ts]
        def mal(u, v, px):
            alto, medio = CQ._caja_letrero(dict(c, px=px)); s_ = 0
            for t, k in cs:
                q = CQ.proyectar([(u, v, c.get("dy", 3))], k, prof, asp)
                if not q: s_ += 5; continue
                x, y = q[0]; s_ += max(0, abs(x) + medio / asp - .91) + max(0, y + alto - (.52 if t < 3 else .91)) + max(0, -.91 - y)
            return s_ / len(cs)
        px, u0, v0 = c["px"], c["u"], c["v"]
        for _ in range(6):
            if mal(u0, v0, px) <= 0: mejor = (0, u0, v0); break
            D_ = max(k["dist"] for _, k in cs); mejor = None
            for i in range(-12, 13):
                for j in range(-12, 13):
                    u, v = u0 + i * D_ * .045 / 100, v0 + j * D_ * .035 / 75; m = mal(u, v, px); f = m * 60 + math.hypot(i, j) * .05
                    if mejor is None or f < mejor[3]: mejor = (m, u, v, f)
            if mejor[0] <= 1e-6: break
            px *= .9
        if (mejor[1], mejor[2], px) != (u0, v0, c["px"]): print(f"      «{c['texto']}» movido ({(mejor[1] - u0) * 100:+.1f}, {(mejor[2] - v0) * 75:+.1f}) u · px {c['px']:.0f}→{px:.0f}" + (f" · AÚN {mejor[0]:.3f}" if mejor[0] > 1e-6 else ""))
        c.update(u=round(mejor[1], 4), v=round(mejor[2], 4), px=round(px, 1))


def _loc(x, g0):
    """todo G → segundo local de la toma"""
    if isinstance(x, G): return round(float(x) - float(g0), 3)
    if isinstance(x, dict): return {k: _loc(v, g0) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return [_loc(v, g0) for v in x]
    return x


def toma(nombre, g0, g1, capas, camara, **EX):
    """escribe tomas/<nombre>.json con TODO lo que lleva tiempo pasado a local. El inicio cae en un múltiplo exacto de 1/30 s."""
    g0, g1 = G(math.floor(float(g0) * 30 + 1e-6) / 30), G(math.ceil(float(g1) * 30 - 1e-6) / 30)
    EX.setdefault("sol", [-40, 70, -30]); EX.setdefault("dofSano", True); EX.setdefault("modulos", ["/videos/tes_desaparecidos/atlas/capas_enemigos.js"]); EX.setdefault("ambientacion", True)
    mejora(nombre, g0, g1, capas, camara, EX, None)
    for c in capas:
        if c.get("tipo") in ("disparo", "estallido", "rebotes"): c["t0"] = c["t"]; c.setdefault("vuelve", "cada disparo o explosión es el que cuenta la voz")
        if c.get("tipo") in ("barra", "tajos"): c.setdefault("vuelve", "la barra de vida y el espadazo son parte de la pelea")
        if c.get("tipo") in ("tajos", "ondas_paso"): c["t0"] = min(c["items"], key=lambda q: float(q["t"]))["t"]
    capas.append(dict(tipo="sin_punto", solidos=True) if nombre in ("at_nunca",) else dict(tipo="sin_punto"))
    capas.insert(1, dict(tipo="mas_papel", textura="/videos/tes_desaparecidos/atlas/img/mas_papel.png"))
    EX = _loc(EX, g0)
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 4), capas=[_loc(c, g0) for c in capas], camara=_norte_arriba([_loc(c, g0) for c in camara]))
    dio = any(c["tipo"] == "diorama" for c in EX["capas"])
    for k in EX["camara"]:
        if not dio: k["incl"] = max(k["incl"], 26)
    acomoda(EX["capas"], EX["camara"], EX["a"])
    for c in camara:
        if not isinstance(c["t"], G): raise ValueError(f"{nombre}: clave de cámara sin G: {c}")
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [round(float(g0), 4), round(float(g1), 4)]


def PAPEL(**kw):
    c = dict(tipo="mapa", textura=MAPA8K, segs=64, relieve=0, orla=.35, falda="#0d0b08", gris=.2)
    c.update(kw)
    return c


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=t0, dur=dur, **kw)


def DIORAMA(nombre):
    """terreno real de un lugar (atlas/diorama/<nombre>.json de terreno.py): dict con uv, escala, estiraY, nivel_centro…"""
    p = os.path.join(AQUI, "diorama", nombre + ".json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def uv_juego(ter, x, y):
    """coordenadas del juego → u, v con la MISMA escala del terreno/ciudad (como _atlas_tes_modelos)."""
    C, K, (CX, CY) = ter["uv"], ter["escala"], ter["centro"]
    return [round(C[0] + (x - CX) * K / 100, 5), round(C[1] - (y - CY) * K / 75.0, 5)]


def _disco(u, v, r, n=24):
    return [[round(u + r * math.cos(a) / 100, 5), round(v + r * math.sin(a) / 75.0, 5)] for a in [i * 2 * math.pi / n for i in range(n)]]


def DIO_CAPAS(nombre, tS, tL, tB, tF, arboles, roca="#6c675f", agua=None, ciudad=None, cielo=("#5d6b78", "#d8c9a6"),
              niebla="#c9b99a", densidad=.014):
    """el lugar BROTA con su relieve real (§R73: solo la zona, con acantilado) y vuelve al papel sin corte:
    tS→tL sube, tB→tF baja. arboles = [(modelos, n, alto, hueco)]. Devuelve (capas, ter, alto_juego)."""
    ter = DIORAMA(nombre)
    pol = json.load(open(os.path.join(AQUI, "diorama", nombre + "_pol.json"), encoding="utf-8"))
    C, K, EXG = ter["uv"], ter["escala"], ter["estiraY"]
    R = f"/videos/tes_desaparecidos/atlas/diorama/{nombre}"
    rel = [[tS, 0], [tL, 1], [tB, 1], [tF, 0]]
    d = dict(tipo="diorama", caja=ter["caja"], textura=MAPA8K, altura=f"{R}_alt.png", pintura=f"{R}_pin.png", poligono=pol,
             alto=ter["alto"], zocalo=ter["zocalo"], exagera=1.0, suavizar=.8, borde=1.6, segs=560, estratos=1.2, roca=roca,
             paredK=1, relieve=rel, pinturaK=[[tS, 0], [tL, .62], [tB, .62], [tF, 0]],
             op=[[tS - .05, 0], [tS + .3, 1], [tF - .1, 1], [tF + .2, 0]])
    if agua:
        d.update(aguaMapa=f"{R}_agua.png", agua=agua)
    capas = [d]
    for i, (mods, n, alto, hueco) in enumerate(arboles):
        capas.append(dict(tipo="arboles", poligono=pol, huecos=[_disco(C[0], C[1], hueco)] if hueco else [], n=n, modelos=mods,
                          alto=alto, semilla=11 + 2 * i, crecer=[tS + .1 + .1 * i, tL], op=[[tB, 1], [tF - .2, 0]]))
    if ciudad:
        capas.append(dict(tipo="modelo", gltf=MT + ciudad, u=C[0], v=C[1], escala=K, estiraY=EXG, nivel=0, giro=0, mancha=False,
                          t0=tS + .15, t1=tF - .15, entra="sube"))
    capas.append(dict(tipo="ambiente", cielo=dict(arriba=cielo[0], abajo=cielo[1], op=[[tS, 0], [tL, 1], [tB, 1], [tF, 0]]),
                      niebla=dict(color=niebla, densidad=[[tS, 0], [tL, densidad], [tB, densidad], [tF, 0]])))
    alto_juego = lambda z: round(ter["zocalo"] + K * EXG * (z - ter["hmin"]), 3)
    return capas, ter, alto_juego



_ST = {}
def SIN_TEX(n):
    """mallas SIN textura del .glb (barreras, estelas, páginas y destellos del motor de Skyrim): saldrían como láminas blancas"""
    f = os.path.join(AQUI, "..", "..", "_kit_atlas3d", "modelos_tes", n + ".glb")
    if n not in _ST:
        _ST[n] = ""
        if n != "whiterun_rn_ciudad" and os.path.exists(f):
            b = open(f, "rb").read(); j = json.loads(b[20:20 + int.from_bytes(b[12:16], "little")]); ms = j.get("materials", [])
            sin = lambda q: "material" not in q or not ("baseColorTexture" in ms[q["material"]].get("pbrMetallicRoughness", {}) or "emissiveTexture" in ms[q["material"]])
            L = [x["name"] for x in j["nodes"] if "mesh" in x and all(sin(q) for q in j["meshes"][x["mesh"]]["primitives"])]
            _ST[n] = "|".join("^" + re.escape(re.sub(r"[\[\]./:]", "", x.replace(" ", "_"))) for x in L)
    return _ST[n]


def M3(nombre, u, v, t0, t1, **k):
    k.setdefault("mancha", False); k.setdefault("opaco", True); k.setdefault("entra", "sube"); k.setdefault("realceTex", .34)
    fuera = "|".join(x for x in (k.get("oculta"), {"fogata_gigante_off": "L1_Land", "colegio_pj_ciudad": "mgeyebarrier"}.get(nombre), SIN_TEX(nombre)) if x)
    if fuera: k["oculta"] = fuera
    return dict(tipo="modelo", gltf=MT + nombre + ".glb", u=round(u, 4), v=round(v, 4), t0=t0, t1=t1, **k)


