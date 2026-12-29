# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de tes_enemigos_mal (29-dic-2026, Gavilán): «15 enemigos de Skyrim que llevas AÑOS matando MAL».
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
IMG = "/videos/tes_enemigos_mal/atlas/img"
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
    EX.setdefault("sol", [-40, 70, -30]); EX.setdefault("dofSano", True); EX.setdefault("modulos", ["/videos/tes_enemigos_mal/atlas/capas_enemigos.js"]); EX.setdefault("ambientacion", True)
    mejora(nombre, g0, g1, capas, camara, EX, None)
    for c in capas:
        if c.get("tipo") in ("disparo", "estallido", "rebotes"): c["t0"] = c["t"]; c.setdefault("vuelve", "cada disparo o explosión es el que cuenta la voz")
        if c.get("tipo") in ("barra", "tajos"): c.setdefault("vuelve", "la barra de vida y el espadazo son parte de la pelea")
        if c.get("tipo") in ("tajos", "ondas_paso"): c["t0"] = min(c["items"], key=lambda q: float(q["t"]))["t"]
    capas.append(dict(tipo="sin_punto", solidos=True) if nombre in ("at_nunca",) else dict(tipo="sin_punto"))
    capas.insert(1, dict(tipo="mas_papel", textura="/videos/tes_enemigos_mal/atlas/img/mas_papel.png"))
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
    R = f"/videos/tes_enemigos_mal/atlas/diorama/{nombre}"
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


K = .0148      # unidades de motor por unidad del juego: tú = 1.82, el centurión = 4.1


def Q(X, x, z):
    """punto a x, z unidades del motor desde X (x = este, z = hacia la cámara)"""
    return [round(X[0] + x / 100, 5), round(X[1] + z / 75, 5)]


def CAM(X, *ks): return [[t, *Q(X, x, z)] for t, x, z in ks]


def LT(texto, estilo, entrada, u, v, dy, t0, t1, px=50, **k):
    if estilo in ("piedra", "mision"): k.setdefault("legible", True); px = round(px * 1.12)
    if k.get("color") and estilo in ("piedra", "mision", "placa"): k["colorTexto"] = k["color"]      # rojo = mal, oro = bien, también en la letra
    return dict(tipo="letrero", texto=texto, estilo=estilo, entrada=entrada, u=round(u, 4), v=round(v, 4), dy=dy, t0=t0, t1=t1, px=px, **k)


def ISLA(u, v, r, t0, t1, brillo="#e2b54a", alto=.8, sem=1, ex=1.0, n=64, sub=.8):
    """solo el lugar brota: losa de contorno irregular con acantilado (§R73)"""
    f = [(2, .06, sem * 1.7), (3, .05, sem * 2.9 + 1), (5, .03, sem * 4.1)]
    R = lambda a: r * (1 + sum(k * math.sin(m * a + p) for m, k, p in f))
    pol = [[round(u + ex * R(a) * math.cos(a) / 100, 5), round(v + R(a) * math.sin(a) / 75, 5)] for a in [i * 2 * math.pi / n for i in range(n)]]
    return dict(tipo="losa", poligono=pol, tinteK=.03, grosor=1.0, elev=[[t0, 0], [t0 + sub, alto], [t1 - .5, alto], [t1, 0]], sale=[[t0, 0], [t0 + .3, 1], [t1 - .1, 1], [t1, 0]],
                op=[[t0, 0], [t0 + .1, 1], [t1 - .1, 1], [t1, 0]], brillo=brillo, brilloAncho=2.2, canto="#2b2116", centro=[u, v]), pol


def SALA(n, X, t0, t1, giro=0, dy=None, **k):
    """la sala REAL del juego (salas.py) brota entera del papel, a su escala"""
    PIS[0] = pisos.H(n, giro)
    d = dict(tipo="modelo", gltf=MT + f"s_{n}.glb", u=X[0], v=X[1], escala=K, nivel=0, giro=giro, dy=round(DZ[0] + .02, 3) if dy is None else dy, t0=t0, t1=t1, entra="sube", mancha=False, realceTex=.30, posa="la sala real del juego", vuelve="el escenario de la toma")
    d.update(k); return d


def UT(X, t0, t1, *cosas):
    return [M3(c[0], *Q(X, c[1], c[2]), t0 + .09 * i, t1, **{k: v for k, v in {**dict(ancho=c[3], giro=c[4], posa="utilería apoyada", mancha=c[3] * .7), **(c[5] if len(c) > 5 else {})}.items() if v is not None}) for i, c in enumerate(cosas)]


def _en(cam, t):
    """posición (x, z) de un recorrido [(t, x, z)…] en t"""
    if not isinstance(cam, list): return cam
    if t <= cam[0][0]: return cam[0][1:3]
    for a, b in zip(cam, cam[1:]):
        if t <= b[0]:
            f = (float(t) - float(a[0])) / max(float(b[0]) - float(a[0]), 1e-6); return (a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f)
    return cam[-1][1:3]


def _suave(cam, paso=.08, n=5):
    """recorrido [(t, x, z)…] con las esquinas redondeadas (media móvil corta), sin mover principio ni fin"""
    a, b = float(cam[0][0]), float(cam[-1][0]); m = max(2, int((b - a) / paso)); P_ = [_en(cam, G(a + (b - a) * i / m)) for i in range(m + 1)]; o = []
    for i in range(m + 1):
        w = min(n, i, m - i); q = P_[i - w:i + w + 1]; o.append((G(a + (b - a) * i / m), sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q)))
    return o


def ACT(nombre, X, cam, t0, t1, anims, mira=None, nom=None, **k):
    """actor del juego con sus animaciones reales. cam = (x, z) o [(t, x, z)…] desde X · mira = blanco (x, z) | recorrido | [(t, blanco)…] | «ruta»: SIEMPRE mira a su blanco"""
    fijo = not isinstance(cam, list); c = [(t0, *cam), (t1, cam[0] + 1e-4, cam[1])] if fijo else (_suave(cam) if len(cam) > 2 else cam)
    T = [float(q[0]) for q in c]; a, b = max(float(t0), 0), float(t1); n = max(2, int((b - a) / .1)); yaw, prev = [], None
    lista = mira if isinstance(mira, list) and mira and len(mira[0]) == 2 else [(t0, mira or "ruta")]
    def rumbo(t, m):
        p = _en(c, t)
        if m == "ruta":
            for e in (.12, .4, 1.2, 4):
                q0, q1 = _en(c, t - e), _en(c, t + e)
                if math.hypot(q1[0] - q0[0], q1[1] - q0[1]) > .03: return math.atan2(q1[0] - q0[0], q1[1] - q0[1])
            return prev or 0.
        q = _en(m, t); return math.atan2(q[0] - p[0], q[1] - p[1])
    for i in range(n + 1):
        t = G(a + (b - a) * i / n); j = max([0] + [z for z, l in enumerate(lista) if float(l[0]) <= float(t)]); y = rumbo(t, lista[j][1])
        if j and float(t) - float(lista[j][0]) < .5: y0 = rumbo(t, lista[j - 1][1]); f = (float(t) - float(lista[j][0])) / .5; f = f * f * (3 - 2 * f); y = y0 + math.atan2(math.sin(y - y0), math.cos(y - y0)) * f
        if prev is not None: y = prev + math.atan2(math.sin(y - prev), math.cos(y - prev))
        yaw.append([t, round(math.degrees(y) + 180, 2)]); prev = y
    lim = [yaw[0]] + [q for p, q, r in zip(yaw, yaw[1:], yaw[2:]) if abs(q[1] - p[1]) > .3 or abs(r[1] - q[1]) > .3] + [yaw[-1]]
    d = dict(tipo="modelo", gltf=MT + f"a_{nombre}.glb", u=Q(X, *c[0][1:])[0], v=Q(X, *c[0][1:])[1], camina=[[t, *Q(X, x, z)] for t, x, z in c], encara=lim, frente=180, escala=K, nivel=0, t0=t0, t1=t1, anims=[list(q) for q in anims], fundido=.16, mancha=1.3, dy=round(DZ[0] + .03, 3), realceTex=.32 if not nombre.startswith("tu") else .55, nombre=nom)
    if PIS[0] and "dy" not in k:
        ks = [[G(a + (b - a) * i / n), round(SUELO(*_en(c, G(a + (b - a) * i / n))), 3)] for i in range(n + 1)]
        ks = [[t, round(sum(q[1] for q in ks[max(0, i - 2):i + 3]) / len(ks[max(0, i - 2):i + 3]) + .07, 3)] for i, (t, _) in enumerate(ks)]
        d["dy"] = [ks[0]] + [q for p, q, r in zip(ks, ks[1:], ks[2:]) if abs(q[1] - p[1]) > .004 or abs(r[1] - q[1]) > .004] + [ks[-1]]
    d.update(k); return {x: y for x, y in d.items() if y is not None}


import pisos  # noqa: E402
PIS = [None]     # altura real del piso de la sala de la toma (pisos.H): nadie flota ni se hunde
DZ = [0.]      # cuánto sube la sala sobre la losa para que su PISO tape el papel (−z del piso × K + un pelo); cada toma pone el suyo


def EN(X, cam, dy=0):
    dy = round(dy + DZ[0], 3)
    return [[t, *Q(X, x, z), dy] for t, x, z in cam] if isinstance(cam, list) else [*Q(X, *cam), dy]


def HACIA(p, q, d):
    l = math.hypot(q[0] - p[0], q[1] - p[1]) or 1; return (p[0] + (q[0] - p[0]) * d / l, p[1] + (q[1] - p[1]) * d / l)


def SUELO(x, z): return DZ[0] + (PIS[0](x, z) if PIS[0] else 0.)


def EN_P(X, cam, dy=0):
    """como EN, pero a `dy` sobre el piso REAL de cada punto"""
    return [[t, *Q(X, x, z), round(SUELO(x, z) + dy, 3)] for t, x, z in cam] if isinstance(cam, list) else [*Q(X, *cam), round(SUELO(*cam) + dy, 3)]


def TINTA(X, x, z, r, forma, color, t0, t1, **k):
    if PIS[0] and "dy" not in k and "camina" not in k:
        e = 1.75 if forma == "mancha" else 1.2; ex = k.get("ex", 1); c0 = SUELO(x, z); L = []
        for j in range(17):
            for i in range(17):
                a, b = (i / 8 - 1) * e * r * ex, (j / 8 - 1) * e * r; d = math.hypot(a / ex, b) / r; h = max(SUELO(x + a, z + b), SUELO(x + a * .97, z + b * .97)); L.append(round(min(max(h, c0 - 1.2 - d), c0 + .45), 3))
        k["relieve"] = L; k["dy"] = .02       # .05 sobre el piso con el .03 de la capa: los pies (ACT, +.07) van SIEMPRE por encima de la tinta
    if color == "rojo" and forma == "mancha": k.setdefault("op", .66)
    k.setdefault("vuelve", "las marcas del suelo son el hilo del video: rojo = donde te paras, oro = donde funciona")
    return dict(tipo="tinta", u=Q(X, x, z)[0], v=Q(X, x, z)[1], r=r, forma=forma, color=color, t0=t0, t1=t1, dy=k.pop("dy", round(DZ[0] + .04, 3)), **k)


def COREO(X):
    return lambda t, x, z, **q: dict(t=t, u=Q(X, x, z)[0], v=Q(X, x, z)[1], **q)


YO = "tú: el guerrero es el espectador y pelea en todas las tomas a propósito"


# ======================================================================= at_p14 · el atronach de las llamas (sala real de Fellglow)
# «Le das el último espadazo, te quedas a ver cómo cae, y explota. Contigo al lado. / No fue mala suerte: explota siempre que muere. Y tu bola de fuego no le
#  hace nada, porque está hecho de fuego. / Hielo, que es lo que más le duele. Y el último golpe, de lejos: con arco o con magia.»
# ★ LA ONDA CON MEDIDA: la bola de fuego se frena EXACTO en el borde de la mancha roja; la segunda vez, tú estás dos pasos más allá, en el oro, y te lame los pies.
def DERIVA(nombre, clip, vel=1., n=14):
    """cuánto se mueve de verdad el cuerpo dentro de un clip: [(s, adelante, a su derecha)] en unidades del motor"""
    f = os.path.join(AQUI, "pruebas", f"_deriva_{nombre}_{clip}.json")
    if not os.path.exists(f):
        import actor as AC
        g = "C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_tes/a_" + nombre + ".glb"; j, _, _ = AC.lee(g); an = next(q for q in j["animations"] if q["name"] == clip); T = max(j["accessors"][q["input"]]["max"][0] for q in an["samplers"]); L = []
        for i in range(n + 1): V = __import__("numpy").concatenate([q[0] for q in AC.posa(g, clip, T * i / n)]) * K; m = (V.max(0) + V.min(0)) / 2; L.append([T * i / n, -float(m[2]), float(m[0])])
        json.dump([[t, a - L[0][1], b - L[0][2]] for t, a, b in L], open(f, "w"))
    return [(t / vel, a, b) for t, a, b in json.load(open(f))]


def REL(x, z, r, n=32):
    """relieve del piso alrededor de (x, z) para una onda de radio r (n+1 × n+1 alturas sobre el pie)"""
    c0 = SUELO(x, z); return [round(min(max(SUELO(x + (i / n - .5) * 2.1 * r, z + (j / n - .5) * 2.1 * r) - c0, -.6), .7), 3) for j in range(n + 1) for i in range(n + 1)]


def QUIETO_EN(p, hacia, nombre, clip, t0, vel=1., esc=1.):
    """recorrido que CANCELA la deriva del clip: el cuerpo se ve siempre en p mientras mira a `hacia`"""
    dx, dz = hacia[0] - p[0], hacia[1] - p[1]; h = math.hypot(dx, dz); dx, dz = dx / h, dz / h
    return [(G(float(t0) + t), p[0] - a * dx + b * dz, p[1] - a * dz - b * dx) for t, a, b in ((t, a * esc, b * esc) for t, a, b in DERIVA(nombre, clip, vel))]


def at_p14():
    a, b, c = "p14_1", "p14_2", "p14_3"; g0, g1 = F(a) - .15, E(c) + .35
    tEsp, tQue, tCae, tExp, tCon, tLad = W(a, "espadazo") + .38, W(a, "quedas"), W(a, "cae"), W(a, "explota"), W(a, "contigo"), W(a, "lado")
    tSie, tTu, tBola, tNada, tHec, tFue = W(b, "siempre"), W(b, "tu"), W(b, "bola"), W(b, "nada"), W(b, "hecho"), W(b, "fuego", 1)
    tHie, tDue, tUlt, tGol, tLej, tArc, tMag = W(c, "hielo"), W(c, "duele"), W(c, "ultimo"), W(c, "golpe"), W(c, "lejos"), W(c, "arco"), W(c, "magia")
    X = U("fellglow"); losa, pol = ISLA(X[0], X[1], 9.6, g0 + .02, g1 + 9, brillo="#ff9a4a", sem=4, ex=1.12)
    V0, V1 = F(b) + .1, tTu - .25; VENTANAS["at_p14"] = [[V0, V1, b]]
    DZ[0] = .09; PIS[0] = pisos.H('fellglow'); A0 = (-1.3, .1); R = 3.5; ORO = (4.9, 1.9)
    yo = [(g0, 2.6, 1.6), (tEsp - .75, .35, .72), (tExp + .02, .30, .72), (tExp + .55, 2.1, 1.9), (V0, 2.2, 1.95)]
    # el clip «muere» echa el cuerpo 1.1 u hacia atrás: se compensa para que la explosión salga de él
    tM1 = tCae - .55; at1 = [(g0, *A0)] + QUIETO_EN(A0, (.3, .72), 'atronach', 'muere', tM1); fu1 = [(g0, *A0), (V0 + .5, A0[0] + .001, A0[1])]
    mago = (2.5, 1.0); arq = [(tDue + .1, 3.2, 1.3), (tGol + .15, *ORO), (g1 + 1, ORO[0] + .001, ORO[1])]
    tFl = tLej + .10; tMu = tFl + .42; tEx2 = tMu + .5
    capas = [PAPEL(gris=.2), losa, SALA("fellglow", X, g0 + .1, g1 + 9),
        polvo(g0 + .1, .9, poligono=pol, n=70, trozos=16, tam=1.3, vel=1.2, sube=1.0, semilla=14),
        TINTA(X, *A0, R / .8, "mancha", "rojo", tQue - .1, tExp + .5, semilla=3, crece=.5, late=[[tCae, 0], [tExp, 1]]),
        ACT("tu", X, yo, g0 + .3, V0 + .2, [[g0, "corre", .9], [tEsp - .75, "tajo", 1.25, False], [tEsp + .35, "idle", 1], [tExp + .02, "cae", 1.25, False]], mira=A0, vuelve=YO, golpes=[tExp + .05], golpeColor="#ff9040"),
        ACT("atronach", X, at1, g0 + .3, tExp + .12, [[g0, "pelea", 1], [tEsp - .02, "golpeado", 1.3, False], [tCae - .55, "muere", 1, False]], mira=yo, golpes=[tEsp], realceTex=.8, zoom=[[tExp - .5, 1], [tExp + .1, 1.22]]),
        dict(tipo="llamas", camina=EN(X, fu1), alto=2.5, ancho=.75, n=90, luz=13, fuerza=[[g0 + .5, 0], [g0 + .9, 1], [tEsp, 1], [tEsp + .1, .3], [tEsp + .8, .9], [tCae - .5, .8], [tCae - .1, .35], [tExp - .35, .45], [tExp - .1, 1.3], [tExp, 2.4], [tExp + .1, 0]], t0=g0 + .3, t1=tExp + .12),
        dict(tipo="tajos", items=[dict(t=tEsp - .12, u=Q(X, -.5, .4)[0], v=Q(X, -.5, .4)[1], dy=1.25, giro=200, r=1.5, color="#fff0c8")]),
        dict(tipo="estallido", u=Q(X, *A0)[0], v=Q(X, *A0)[1], dy=.1 + DZ[0], t=tExp, r=R, estrella="«explota. Contigo al lado» → la bola de fuego se frena exacto en el borde de la mancha roja donde estabas; la segunda vez tú estás en el oro y no llega → estallido + tinta (capas nuevas) → principio 2"),
        TINTA(X, *A0, R * 1.05, "quemado", "negro", tExp + .1, V0 + .3, semilla=6, crece=.5, late=[[tExp, 1], [tExp + 2.5, .2]]),
        LT("TE ALCANZA", "placa", "cae", *Q(X, 2.2, 1.9), 1.75, tCon - .05, V0 + .1, 56, color="#ff7a5c"),
        # tras el clip: hecho de fuego
        ACT("tu_mago", X, mago, V1 - .3, tDue + .1, [[V1 - .3, "carga", 1.6, True], [tBola - .12, "suelta", 1, False], [tNada, "idle", 1], [tHie - .75, "carga", 1.8, True], [tHie - .02, "suelta", 1, False]], mira=A0, vuelve=YO),
        ACT("atronach", X, [(V1 - .3, *A0)] + QUIETO_EN(A0, ORO, 'atronach', 'muere', tMu, 1.6, 1.22), V1 - .3, tEx2 + .1, [[V1 - .3, "idle", 1], [tNada - .2, "pelea", 1], [tHie + .28, "golpeado", 1.15, False], [tUlt, "pelea", 1], [tMu, "muere", 1.6, False]], mira=[(V1 - .3, mago), (tDue + .3, ORO)], golpes=[tHie + .3, tMu], golpeColor="#8fdcff", realceTex=.8, zoom=[[tNada - .1, 1], [tFue, 1.16], [tHie + .2, 1.16], [tHie + .7, 1], [tEx2 - .3, 1], [tEx2 + .1, 1.22]], vuelve="el atronach de la toma"),
        dict(tipo="llamas", camina=EN(X, A0), alto=2.5, ancho=.75, n=110, luz=13, fuerza=[[V1 - .3, .8], [tBola + .35, .8], [tBola + .6, 1.5], [tFue, 1.25], [tHie + .3, 1.2], [tHie + .45, .12], [tDue + 1.2, .2], [tUlt + .3, .8], [tMu, .8], [tMu + .2, .35], [tEx2 - .15, .6], [tEx2, 2.4], [tEx2 + .1, 0]], t0=V1 - .3, t1=tEx2 + .1, semilla=8, vuelve="el fuego del atronach"),
        dict(tipo="disparo", clase="fuego", a=EN(X, (mago[0] - .5, mago[1] - .1), 1.35), b=EN(X, A0, 1.2), t=tBola + .05, dur=.42, arco=.25),
        dict(tipo="barra", u=Q(X, *A0)[0], v=Q(X, *A0)[1], dy=3.15, A=3.2, t0=tBola - .3, t1=tMu + .1, vida=[[tHie + .3, 1], [tHie + .6, .34], [tMu, .34], [tMu + .2, 0]], tiembla=[tBola + .5, tHie + .3], rotulo=[[tNada - .1, "FUEGO: NADA", "#ff9a5c"], [tHie + .05, "HIELO: LO QUE MÁS LE DUELE", "#9fe3ff"], [tUlt - .1, "EL ÚLTIMO, DE LEJOS", "#ffd46a"]]),
        dict(tipo="disparo", clase="hielo", a=EN(X, (mago[0] - .5, mago[1] - .1), 1.35), b=EN(X, A0, 1.2), t=tHie + .02, dur=.28, arco=.1, fuerza=1.5),
        TINTA(X, *A0, 2.1, "escarcha", "azul", tHie + .28, tUlt + 1.2, semilla=11, crece=.35, op=[[tHie, 0], [tHie + .3, 1], [tUlt, .9], [tUlt + 1.2, .2]], vuelve="el hielo que pide la frase"),
        dict(tipo="velo", camina=EN_P(X, [(tHie, *A0), (tUlt + 1, A0[0] + .001, A0[1])]), r=.62, alto=2.2, color="#bfe6fa", op=[[tHie + .25, 0], [tHie + .4, .95], [tDue + .8, .7], [tUlt + .4, 0]], n=50, t0=tHie + .25, vuelve="el vaho del hielo"),
        TINTA(X, *A0, R * 1.05, "quemado", "negro", tEx2 + .1, g1 + 5, semilla=6, crece=.5, late=[[tEx2, 1], [g1, .5]], vuelve="lo que deja la explosión"),
        TINTA(X, *A0, R / .8, "mancha", "rojo", tUlt - .1, g1 + 5, semilla=3, crece=.5),
        ACT("tu_arco", X, arq, tDue + .1, g1 + 5, [[tDue + .1, "corre", .8], [tGol + .15, "tensa", 2.6, False], [tFl - .02, "suelta", 1, False], [tFl + .8, "idle", 1]], mira=[(tDue + .1, "ruta"), (tGol - .15, A0)], realceTex=.7, vuelve=YO),
        TINTA(X, *ORO, 1.45, "aro", "oro", tUlt + .05, g1 + 5, crece=.6, late=[[tEx2, 0], [tEx2 + .3, 1], [g1, .5]]),
        dict(tipo="disparo", clase="flecha", a=EN(X, (ORO[0] - .5, ORO[1] - .15), 1.4), b=EN(X, A0, 1.25), t=tFl, dur=.40, arco=.5),
        dict(tipo="estallido", u=Q(X, *A0)[0], v=Q(X, *A0)[1], dy=.1 + DZ[0], t=tEx2, r=R, semilla=22, vuelve="la misma explosión, contigo fuera: es la comparación"),
        LT("AQUÍ NO LLEGA", "placa", "clavo", *Q(X, *ORO), 2.55, tEx2 + .15, g1 + 5, 58, color="#ffd46a")]
    c_ = COREO(X)
    cam = [c_(g0, 0, 0, dist=38, incl=54, giro=-20), c_(tEsp - .7, -.3, .3, sobre=1.2, dist=12.0, incl=27, giro=-16), c_(tCae, -.4, .9, sobre=1.0, dist=12.2, incl=30, giro=-9), c_(tExp + .1, -.2, .5, sobre=1.2, dist=12.8, incl=30, giro=-6), c_(V0, .2, .7, sobre=1.0, dist=14.0, incl=32, giro=-3),
           c_(V1 - .05, .6, .4, sobre=1.5, dist=11.2, incl=27, giro=14), c_(tNada + .2, -.2, .3, sobre=1.6, dist=8.6, incl=25, giro=9), c_(tHie, .1, .3, sobre=1.6, dist=8.0, incl=25, giro=6), c_(tDue, .2, .3, sobre=1.6, dist=8.8, incl=27, giro=3), c_(tLej, 1.9, 1.0, sobre=1.0, dist=14.6, incl=33, giro=-4), c_(tEx2 + .3, 1.8, 1.0, sobre=1.0, dist=15.0, incl=35, giro=-8), c_(g1, 2.4, 1.2, sobre=.9, dist=14.4, incl=33, giro=-11)]
    SFX["at_p14"] = []
    toma("at_p14", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.26, fondo="#1d1a18", sol=[-38, 40, 26],
         estrella="«explota. Contigo al lado» → la bola de fuego se frena exacto en el borde de la mancha roja; de lejos, en el aro de oro, no llega → estallido + tinta (capas nuevas) → principio 2")



# ======================================================================= at_p15 · el draugr (cámara final REAL del Túmulo de las Cataratas Lúgubres, con su muro de palabras)
# «Se abre el ataúd, y tú haces lo educado: esperas a que salga. / Error. Mientras se levanta, no puede atacar, y tampoco puede defenderse. Te está regalando
#  los primeros golpes.»
# ★ EL RELOJ DE ORO: tú esperas SENTADO en la mancha roja; alrededor del ataúd se enciende una esfera de oro que se va vaciando mientras el muerto se levanta: ese es el tiempo que te regala.
def at_p15():
    a, b = "p15_1", "p15_2"; g0, g1 = F(a) - .15, E(b) + .35
    tAb, tAta, tTu, tEdu, tEsp, tSal = W(a, "abre"), W(a, "ataud"), W(a, "tu"), W(a, "educado"), W(a, "esperas"), W(a, "salga")
    tErr, tMie, tLev, tAtq, tDef, tReg, tPri, tGol = W(b, "error"), W(b, "mientras"), W(b, "levanta"), W(b, "atacar"), W(b, "defenderse"), W(b, "regalando"), W(b, "primeros"), W(b, "golpes")
    X = U("cataratas"); losa, pol = ISLA(X[0], X[1], 13.6, g0 + .02, g1 + 9, brillo="#8fd0ff", sem=2, ex=1.12)
    DZ[0] = .36; PIS[0] = pisos.H('cataratas'); H = .95 + DZ[0]; C0 = (2.49, 4.28); ROJO = (-1.0, 2.6); OR = (.85, 6.1); vL = 5.0 / (float(tGol) + .4 - float(tSal) + .5); t0L = tSal - .5; q = lambda s: t0L + s / vL
    dr = [(g0, *C0), (q(2.2), *C0), (q(4.1), C0[0] + .15, C0[1] + 1.5), (g1 + 1, C0[0] + .15, C0[1] + 1.501)]
    yo = [(g0, ROJO[0] - .9, ROJO[1] - 1.9), (tTu, *ROJO), (tErr + .25, *ROJO), (tErr + .75, -.35, 4.6), (tMie + .55, *OR), (g1 + 1, OR[0] + .001, OR[1])]
    yo2 = [(tErr + .15, *ROJO), (tErr + .8, -.35, 4.6), (tMie + .75, *OR), (g1 + 1, OR[0] + .001, OR[1])]
    G4 = [tDef - .1, tReg + .1, tPri, tGol]
    AN = 102
    capas = [PAPEL(gris=.2), losa, SALA("cataratas", X, g0 + .1, g1 + 9),
        polvo(g0 + .1, .9, poligono=pol, n=80, trozos=18, tam=1.3, vel=1.2, sube=1.0, semilla=15),
        dict(tipo="modelo", gltf=MT + "s_tapa.glb", u=Q(X, *C0)[0], v=Q(X, *C0)[1], camina=[[g0, *Q(X, *C0)], [tAb, *Q(X, *C0)], [tAta + .25, *Q(X, C0[0], C0[1] - .62)], [g1 + 1, *Q(X, C0[0], C0[1] - .621)]], encara=[[g0, 0], [g1, 0]], escala=K, nivel=0, dy=[[tAb, H], [tAta, H + .06], [tAta + .3, H - .15]], tumba=[[tAb + .3, 0], [tAta + .3, 58]], t0=g0 + .45, t1=g1 + 9, entra="sube", mancha=False, realceTex=.3, posa="la tapa del ataúd"),
        dict(tipo="luz", u=Q(X, *C0)[0], v=Q(X, *C0)[1], dy=1.7, color="#a9dcf0", intensidad=[[tAb, 0], [tAta, 13], [tErr, 5], [g1, 3]], dist=9, decae=1.5),
        polvo(tAb + .1, 1.0, poligono=_disco(*Q(X, *C0), 1.3), n=40, trozos=6, tam=.8, vel=.7, sube=1.2, semilla=9),
        TINTA(X, *ROJO, 1.75, "mancha", "rojo", tEsp - .2, tMie + .8, semilla=5, crece=.6, dy=H, late=[[tErr - .05, 0], [tErr + .1, 1], [tErr + .7, .2]]),
        ACT("tu", X, yo[:3], g0 + .3, tErr + .15, [[g0, "anda", 1], [tTu, "descansa", 1.6, False]], mira=[(g0, "ruta"), (tTu, C0)], dy=H + .05, vuelve=YO),
        ACT("tu", X, yo2, tErr + .15, g1 + 1, [[tErr + .15, "corre", 1.05], [G4[0] - .5, "tajo", 1.3, False], [G4[1] - .5, "reves", 1.3, False], [G4[2] - .55, "tajo", 1.4, False], [G4[3] - .55, "poder", 1.35, False]], mira=[(tErr + .15, "ruta"), (tMie + .5, dr)], dy=H + .05, vuelve=YO),
        ACT("draugr", X, dr, g0 + .1, g1 + 9, [[g0, "acostado", 1], [t0L, "levanta", round(vL, 3), False]], encara=[[g0, AN], [q(3.3), AN], [q(4.9), AN + 78], [g1 + 1, AN + 80]], dy=[[q(2.4), H + .02], [q(3.6), H + .02]], entra="sube", golpes=G4, golpeColor="#ffd46a", realceTex=.5, mancha=False),
        dict(tipo="tajos", items=[dict(t=t - .05, u=Q(X, 1.75, 5.95)[0], v=Q(X, 1.75, 5.95)[1], dy=H + 1.2 + .08 * (i % 2), giro=[200, 20, 215, 190][i], r=1.0 + .06 * i, color="#ffd46a") for i, t in enumerate(G4)]),
        TINTA(X, C0[0] - .05, C0[1] + .35, 2.35, "reloj", "oro", tErr + .35, g1 + 5, giro=180, crece=.5, dy=H, resta=[[tMie, 1], [tGol + .3, .04]], late=[[tMie, .2], [tGol, .7]],
              estrella="«mientras se levanta, no puede atacar» → reloj de oro en el piso alrededor del ataúd que se vacía al ritmo en que el muerto se levanta: es el tiempo que te regala → tinta «reloj» (capa nueva) → principio 2"),
        dict(tipo="barra", camina=EN(X, [(tDef - .4, C0[0], C0[1] + .3), (g1 + 1, C0[0] + .15, C0[1] + 1.4)]), dy=2.95 + .95, A=2.7, t0=tAtq - .2, t1=g1 + 1, texto="DRAUGR", vida=[z for i, t in enumerate(G4) for z in ([t, 1 - .22 * i], [t + .15, 1 - .22 * (i + 1)])], tiembla=G4),
        LT("CATARATAS LÚGUBRES", "piedra", "sube", *Q(X, -3.2, 8.4), .4, g0 + .5, tEsp - .55, 50),
        LT("ESPERAS TU TURNO", "tinta", "sube", *Q(X, ROJO[0], ROJO[1] + 2.2), H, tEsp + .05, tErr + .25, 50),
        LT("GOLPES GRATIS", "placa", "rebote", *Q(X, -.6, 6.9), .4, tReg - .1, g1 + 5, 58, color="#ffd46a")]
    c_ = COREO(X)
    cam = [c_(g0, 0, 0, dist=44, incl=55, giro=18), c_(tAta + .1, .9, 3.4, sobre=2.0, dist=13.2, incl=33, giro=14), c_(tEsp, -.6, 2.6, sobre=2.0, dist=12.4, incl=27, giro=9), c_(tErr, .2, 3.2, sobre=2.0, dist=11.2, incl=28, giro=5), c_(tLev, 1.3, 4.4, sobre=2.0, dist=10.2, incl=29, giro=-2), c_(tDef, 1.6, 4.9, sobre=2.1, dist=9.0, incl=27, giro=-9), c_(g1, 1.5, 4.9, sobre=2.0, dist=10.2, incl=33, giro=-16)]
    SFX["at_p15"] = []
    toma("at_p15", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.26, fondo="#161a1e", sol=[-30, 44, 24], noche=[[g0, .1], [tAb, .3], [g1, .3]],
         estrella="«mientras se levanta, no puede atacar» → el reloj de oro que se vacía alrededor del ataúd mientras se levanta → tinta «reloj» (capa nueva) → principio 2")


# ======================================================================= at_gancho · los 15 plantados por todo Skyrim
# «Están por todo el mapa: del Túmulo de las Cataratas Lúgubres a la Última Vigilia. Y de cada uno te llevas dos cosas: lo que haces, y lo que funciona. /
#  Quédate hasta el número uno, porque ese lo has matado cien veces. Y las cien, desde el peor sitio posible.»
# ★ LA OLA DE TINTA cruza Skyrim de oeste a este y a su paso brotan los 15 monstruos en su sitio; «lo que haces» → 15 guerreros caen de golpe en 15 manchas rojas; «lo que funciona»
# → los 15 corren a la vez a su marca de oro, al costado. Tras el clip: tú solo sobre el papel y la SOMBRA de algo enorme que te cubre (el n.º 1 no se enseña).
QUINCE = [("volkihar", "gargola", 6.4, 144, "avisa", (0, 0)), ("gato", "gato_sable_nieve", 4.2, 84, "avisa", (0, 0)), ("madre_musgo", "spriggan", 6.2, 149, "garra", (0, 0)), ("castillo_vampiro", "vampiro", 5.8, 117, "drena", (-1.2, .4)),
          ("skyborn", "madre_fatua", 5.6, 151, "camina", (0, 1.6)), ("cataratas", "draugr", 6.4, 144, "tajo", (-1.6, .4)), ("crater_diente", "dragon", 7.0, 389, "idle", (0, 0)), ("mzinchaleft", "centurion", 8.4, 277, "corte", (.6, -1.6)),
          ("sima_helada", "cascarudo", 4.6, 123, "avisa", (-1.8, -1.6)), ("fellglow", "atronach", 6.2, 151, "pelea", (.8, -.6)), ("alftand", "falmer", 5.6, 102, "garra", (3.0, 1.8)), ("trol", "trol", 6.4, 137, "ruge", (3.0, 2.0)),
          ("mzulft", "esfera", 6.4, 157, "tajo", (0, -.6)), ("forelhost", "sacerdote", 6.0, 175, "lanza", (-4.2, 2.6)), ("ultima_vigilia", "ebano", 6.2, 126, "tajo", (-.4, -2.4))]


def VISTO(cam, X, M, alto, t0, t1, margen=1.0):
    """tramos [(a, b)…] en que un modelo plantado en X+M está a la vista: fuera de ellos no se pinta (la cámara vuela y vuelve)"""
    u, v = Q(X, *M); C_ = [dict(k, t=float(k["t"])) for k in cam]; n = max(2, int((float(t1) - float(t0)) / .1)); L = []
    for i in range(n + 1):
        t = float(t0) + (float(t1) - float(t0)) * i / n; q = CQ.proyectar([(u, v, .02)], CQ.camara_en(C_, t), 75.0, 16 / 9); ok = bool(q) and abs(q[0][0]) < margen and abs(q[0][1]) < margen
        if ok and L and t - L[-1][1] < max(.45, .5 * (L[-1][1] - L[-1][0])): L[-1][1] = t
        elif ok: L.append([t, t])
    return [(G(a), G(b + .1)) for a, b in L if b - a > .5]


def at_gancho():
    k2, k, k4 = "intro_2", "intro_3", "intro_4"; g0 = F(k2) - .1; g1 = E(k4) + .3
    DZ[0] = 0.; PIS[0] = None
    tQui, tSky, tMal, tSin = W(k2, "quince"), W(k2, "Skyrim"), W(k2, "mal"), W(k2, "sin"); tSab, tDon, tPon = W(k2, "saber"), W(k2, "donde"), W(k2, "ponerte")
    tEst, tMap, tTum, tCat, tUlt, tVig, tCada, tDos, tHaz, tFun = W(k, "estan"), W(k, "mapa"), W(k, "tumulo"), W(k, "cataratas"), W(k, "ultima"), W(k, "vigilia"), W(k, "cada"), W(k, "dos"), W(k, "haces"), W(k, "funciona")
    tPor, tCien, tCien2, tPeor, tSit = W(k4, "ese"), W(k4, "cien"), W(k4, "cien", 1), W(k4, "peor"), W(k4, "sitio")
    VA = [tSin - .05, tSab - .35]; VEN = [E(k) + .3, tPor - .1]; VENTANAS["at_gancho"] = [VA + [k2], VEN + [k4]]; fin = VEN[0] + .3
    Xc, Xv = U("cataratas"), U("ultima_vigilia"); Z = [.40, .47]
    cam = [dict(t=g0, u=.30, v=.55, sobre=2, dist=62, incl=36, giro=-24), dict(t=tSky, u=.50, v=.56, sobre=2, dist=86, incl=41, giro=-8), dict(t=VA[0] + .2, u=.57, v=.58, sobre=1, dist=90, incl=44, giro=5),
           dict(t=VA[1] - .1, u=Xc[0] + .012, v=Xc[1] + .02, sobre=2.6, dist=24, incl=30, giro=-18), dict(t=tPon + .4, u=Xc[0] + .02, v=Xc[1] + .02, sobre=2.6, dist=23, incl=31, giro=-10), dict(t=tMap + .1, u=Xc[0] + .02, v=Xc[1] - .06, sobre=2, dist=56, incl=40, giro=-4), dict(t=tCat, u=Xc[0] + .03, v=Xc[1] - .02, sobre=2, dist=38, incl=36, giro=0),
           dict(t=tUlt - .1, u=.72, v=.62, sobre=2, dist=46, incl=38, giro=6), dict(t=tVig + .15, u=Xv[0] - .03, v=Xv[1] - .01, sobre=2.6, dist=27, incl=32, giro=14), dict(t=tCada - .2, u=Xv[0] - .04, v=Xv[1] - .01, sobre=2.4, dist=30, incl=34, giro=11), dict(t=tDos + .2, u=.55, v=.56, sobre=1, dist=94, incl=47, giro=3), dict(t=tHaz + .3, u=.54, v=.57, dist=101, incl=48, giro=0), dict(t=VEN[0], u=.54, v=.57, dist=101, incl=47, giro=-3),
           dict(t=VEN[1] - .3, u=Z[0], v=Z[1] - .01, sobre=1.6, dist=15, incl=32, giro=12), dict(t=tCien2, u=Z[0], v=Z[1], sobre=1.4, dist=19, incl=42, giro=5), dict(t=g1, u=Z[0], v=Z[1], sobre=1.0, dist=27, incl=58, giro=-4)]
    S_ = [[g0 + .15, 0], [tSky + .5, .62], [tMal - .75, 1.05]]
    def pasa(u):
        for (a, x), (b, y) in zip(S_, S_[1:]):
            if u <= y: return G(float(a) + (float(b) - float(a)) * (u - x) / (y - x))
        return G(tMal)
    capas = [PAPEL(gris=.1), dict(tipo="ola_tinta", de=[0, .45], a=[1, .45], s=S_, color="#241207", ancho=.13, t0=g0, t1=VA[0] + .3, op=[[g0, .95], [VA[0], .8]],
             estrella="«quince enemigos de Skyrim» → una ola de tinta cruza el mapa y a su paso brotan los 15 monstruos, cada uno en su sitio real; «lo que haces» → 15 guerreros caen en 15 manchas rojas; «lo que funciona» → los 15 corren a la vez a su aro de oro → ola_tinta (capa nueva) → principio 2")]
    for i, (lug, mod, alto, h, clip, (ox, oz)) in enumerate(QUINCE):
        X = U(lug); alto *= 1.4; ts = pasa(X[0]); lado = 1 if mod == "dragon" else -1 if X[0] > .8 or i % 2 == 0 else 1; M_ = (ox, oz); RO = (ox + .5 * lado, oz + 5.0); OR = (ox + (4.8 if mod not in ("dragon", "centurion") else 6.0) * lado, oz + 1.6); tr, tf = tHaz - .22 + .035 * i, tFun - .32 + .035 * i
        yo = [(tr, *RO), (tf, *RO), (tf + .62, *OR), (fin, OR[0] + .001, OR[1])]; FR = (ox + 6.5, oz + 7.5) if mod == "dragon" else RO      # el dragón, de 3/4 hacia la cámara
        E_ = dict(escala=round(alto / h, 5), mancha=alto * .62, dy=.02, realceTex=.95, vuelve="los 15 enemigos del video, cada uno en su sitio")
        if mod == "dragon": E_["realceTex"] = 1.1
        tramos = [(ts, VA[0] + .25, True)] + [(a, b, False) for a, b in VISTO(cam, X, M_, alto, VA[1] - .1, fin) if mod != "dragon" or b - a > 1.5]
        for a, b, nace in tramos:
            capas.append(ACT(mod, X, M_, a, b, [[a, clip, 1, True]] if mod != "dragon" else [[a, "inhala", 1, False], [G(a + 1.5), "idle", 1, True], [G(a + 2.9), "muerde", 1, False], [G(a + 4.6), "idle", 1, True]], mira=[(a, FR), (tf, yo)] if float(b) > float(tf) else FR, **E_, **(dict(zoom=([[a, 1]] if float(a) < float(VA[1]) else [[a, .01], [G(a + .2), 1.06], [G(a + .28), 1]]) + ([[b, 1]] if float(b) > float(fin) - .05 else [[G(b - .22), 1], [b, .01]])) if not nace else {}), **(dict(zoom=[[ts, .01], [ts + .26, 1.14], [ts + .42, 1]]) if nace else {})))
            if mod == "atronach": capas.append(dict(tipo="llamas", u=Q(X, *M_)[0], v=Q(X, *M_)[1], alto=alto * 1.2, ancho=alto * .32, n=70, luz=0, fuerza=[[a, 0], [a + .3, 1]] if nace else 1, t0=a, t1=b, vuelve="las llamas del atronach"))
            if mod == "madre_fatua": capas.append(dict(tipo="velo", camina=EN(X, [(a, *M_), (b, M_[0] + .001, M_[1])]), r=alto * .24, alto=alto * .9, op=[[a - .02, 0], [a + (.3 if nace else .02), 1], [b - .02, 1], [b, 0]], n=50))
        capas += [polvo(ts, .7, poligono=_disco(*Q(X, *M_), 1.8), n=16, trozos=3, tam=.9, vel=1.0, sube=1.0, semilla=30 + i),
            TINTA(X, *RO, 2.6, "mancha", "rojo", tr, tf + .5, semilla=i + 2, crece=.22, op=.85), TINTA(X, *OR, 2.4, "aro", "oro", tf, fin, crece=.4, grosor=.2, late=[[tf + .5, 0], [tf + .7, 1]]),
            ACT("tu", X, yo, tr, fin, [[tr, "idle", 1], [tf, "corre", 1.3], [tf + .6, "tajo", 1, False]], mira=[(tr, M_), (tf, "ruta"), (tf + .5, M_)], escala=.042, entra="cae", mancha=2, realceTex=.7, vuelve=YO)]
    # «dónde ponerte»: el idioma del suelo, junto al draugr de las Cataratas
    M_ = (-1.6, .4); RO, OR = (-1.0, 5.6), (4.4, 2.2); y2 = [(VA[1] - .2, *RO), (tDon, *RO), (tPon + .15, *OR), (tMap, OR[0] + .001, OR[1])]
    capas += [TINTA(Xc, *RO, 2.3, "mancha", "rojo", VA[1] - .1, tEst + .4, semilla=4, crece=.3), TINTA(Xc, *OR, 2.1, "aro", "oro", tDon - .1, tMap, crece=.4, grosor=.18, late=[[tPon, 0], [tPon + .3, 1]]),
        ACT("tu", Xc, y2, VA[1] - .2, tMap + .3, zoom=[[VA[1] - .2, 1], [tMap, 1], [tMap + .3, .01]], anims=[[VA[1] - .2, "bloquea", 1, True], [tDon - .05, "corre", 1.2, True], [tPon + .12, "tajo", 1, False], [tPon + 1.2, "bloquea", 1, True]], mira=[(VA[1] - .2, M_), (tDon, "ruta"), (tPon, M_)], escala=.042, mancha=2, realceTex=.7, vuelve=YO)]
    capas += [LT("CATARATAS LÚGUBRES", "pergamino", "desenrolla", Xc[0] - .016, Xc[1] + .06, .5, tTum - .1, tCat + .75, 50), LT("ÚLTIMA VIGILIA", "pergamino", "desenrolla", Xv[0] + .012, Xv[1] + .03, .5, tUlt - .1, tCada - .1, 50),
        LT("LO QUE HACES", "placa", "golpe", .52, .955, .4, tHaz - .1, tFun - .25, 64, color="#ff7a5c"), LT("LO QUE FUNCIONA", "placa", "golpe", .52, .955, .4, tFun - .1, VEN[0] + .2, 64, color="#ffd46a")]
    # la sombra del número uno
    tz = VEN[1] - .4
    capas += [ACT("tu", Z, (0, 0), tz, g1 + 1, [[tz, "idle", 1], [tCien2 - .1, "bloquea", 1, True]], mira=(6, -3), escala=.026, mancha=1.8, realceTex=.5, vuelve=YO),
        TINTA(Z, 0, 0, 3.0, "mancha", "rojo", tCien - .1, g1 + 5, semilla=5, crece=.5, late=[[tPeor, 0], [tSit, 1]]),
        dict(tipo="sombra", imagen="/videos/tes_enemigos_mal/pegatinas/dragon_cenital.png", camina=[[tCien - .3, *Q(Z, 30, -18), 0], [tCien2 + .2, *Q(Z, 8, -5), 0], [tSit, *Q(Z, 1.2, -.6), 0], [g1, *Q(Z, .4, .2), 0]], A=[[tCien - .3, 11], [g1, 13.5]], giro=[[tCien - .3, 150], [g1, 162]], op=[[tCien - .3, 0], [tCien2, .82], [g1, .9]], borroso=[[tCien, 1.6], [g1, .7]]),
        dict(tipo="arboles", poligono=_disco(*Z, 15), huecos=[_disco(*Z, 5.5)], n=26, modelos=[MT + "pino05.glb", MT + "pino03.glb"], alto=3.4, semilla=12, crecer=[VEN[0] + .2, VEN[0] + .8]),
        LT("EL PEOR SITIO POSIBLE", "placa", "sube", *Q(Z, 0, 5.4), .3, tPeor, g1 + 5, 60, color="#ff7a5c")]
    SFX["at_gancho"] = []
    toma("at_gancho", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .7, 3], [g1, 3]], focoRango=.3, fondo="#1f2a30", sol=[-46, 40, 24],
         estrella="«quince enemigos de Skyrim… lo que haces, y lo que funciona» → ola de tinta de la que brotan los 15 monstruos; 15 guerreros corren a la vez de su mancha roja a su aro de oro → ola_tinta (capa nueva) → principio 2")


# ======================================================================= at_p11 · la esfera enana (cámara REAL de Mzulft, con los tubos por donde salen)
# ★ LA ROSA DE LOS CUATRO ELEMENTOS en el piso: cuatro cuñas alrededor de la esfera; rayo y fuego llegan IGUAL y las dos se encogen una cuarta parte; hielo y veneno rebotan y su cuña se apaga en rojo.
def at_p11():
    a, b, c = "p11_1", "p11_2", "p11_3"; g0 = W(a, "todo") + .9; g1 = E(c) + .3
    tRob, tRay = W(a, "robots"), W(a, "rayo"); tNo, tR2, tIg, tFu, tDos, tRec, tEsf, tCua, tMagi = W(b, "no"), W(b, "rayo"), W(b, "exactamente"), W(b, "fuego"), W(b, "dos"), W(b, "recortados"), W(b, "esfera"), W(b, "cuarta"), W(b, "magia")
    tHi, tVe, tCero, tBola = W(c, "hielo"), W(c, "veneno"), W(c, "cero"), W(c, "bola")
    X = U("mzulft"); DZ[0] = .22; PIS[0] = pisos.H("mzulft"); losa, pol = ISLA(X[0], X[1], 10.6, g0 + .02, g1 + 9, brillo="#ffcf7a", sem=7, ex=1.15)
    V0, V1 = E(b) + .15, tHi - .55; VENTANAS["at_p11"] = [[V0, V1, c]]
    S0 = (1.1, -.3); es = [(g0, .0, 3.4), (tRob + .35, .45, 1.6), (tRay - .35, *S0), (g1 + 1, S0[0] + .001, S0[1])]
    M1 = (-2.1, 2.1); M2 = (-1.7, 1.9); H_ = 1.35; bl = EN_P(X, S0, 1.35); mano = EN_P(X, (M1[0] + .34, M1[1] - .28), 1.12); mano2 = EN_P(X, (M2[0] + .5, M2[1] - .4), 1.35)
    F2 = tFu + .02; AM, NA, HI, VE = "#6fb4ff", "#ff7a1e", "#9fe9ff", "#8fdc3a"
    cu = lambda gi, col, t0, t1, r=3.3, **k: TINTA(X, *S0, r, "sector", col, t0, t1, giro=gi, abreK=[[g0, 74]], crece=.45, **k)
    capas = [PAPEL(gris=.2), losa, SALA("mzulft", X, g0 + .05, g1 + 9),
        polvo(g0 + .1, .9, poligono=pol, n=70, trozos=16, tam=1.3, vel=1.2, sube=1.0, semilla=41),
        ACT("esfera", X, es, g0 + .25, g1 + 9, [[g0, "rueda", 1.2], [tRay - .45, "abre", 1.5, False], [tRay + .75, "golpeado", 1.3, False], [tNo + .7, "burla", .8, True], [F2 + .45, "golpeado", 1.3, False], [tDos + .5, "burla", .8, True], [tCero + .1, "tajo", 1, False], [tCero + 1.4, "burla", 1, True]], mira=[(g0, "ruta"), (tRay - .6, M1)], entra="sube", golpes=[tRay + .5, F2 + .45], golpeColor="#fff0c0", realceTex=.7),
        ACT("tu_mago", X, [(g0, -3.0, 2.9), (tRay - .6, *M1), (g1 + 1, M1[0] + .001, M1[1])], g0 + .3, V0 + .2, [[g0, "idle", 1], [tRay - .5, "carga", 2, True], [tRay + .02, "suelta", 1, False], [tNo + .3, "idle", 1], [F2 - .9, "carga", 1.8, True], [F2 - .02, "suelta", 1, False], [tDos, "carga", 1, True]], mira=es, vuelve=YO),
        dict(tipo="disparo", clase="rayo", a=mano, b=bl, t=tRay + .12, dur=.45, fuerza=1.3), dict(tipo="disparo", clase="rayo", a=mano, b=bl, t=tR2 + .05, dur=.45, fuerza=1.2),
        dict(tipo="disparo", clase="fuego", a=mano, b=bl, t=F2 + .05, dur=.38, arco=.2, fuerza=1.3),
        cu(152, AM, tRay + .15, tRec - .05, estrella="«el rayo le hace exactamente lo mismo que el fuego, y los dos llegan recortados» → rosa de cuatro cuñas en el piso: rayo y fuego se encogen a la vez una cuarta parte; hielo y veneno rebotan y su cuña se apaga → tinta sector (capa nueva) → principio 2"), cu(48, NA, F2 + .2, tRec - .05),
        cu(152, AM, tRec - .05, g1 + 5, r=2.48, late=[[tRec, 1], [tRec + .8, 0]]), cu(48, NA, tRec - .05, g1 + 5, r=2.48, late=[[tRec, 1], [tRec + .8, 0]]),
        TINTA(X, *S0, 3.4, "aro", "#e9d9ae", tRec - .1, V0 + .2, grosor=.035, crece=.5, op=.8),
        dict(tipo="barra", camina=EN_P(X, S0, 3.05), A=3.1, t0=tRay - .2, t1=V0, vida=[[tRay + .4, 1], [tRay + .55, .85], [tR2 + .2, .85], [tR2 + .4, .70], [F2 + .42, .70], [F2 + .6, .55]], tiembla=[tRay + .4, tR2 + .2, F2 + .42], rotulo=[[g0, "ESFERA ENANA", "#f0dcae"], [tRay + .3, "RAYO", "#8fc6ff"], [F2 + .3, "FUEGO: LO MISMO", "#ff9a4c"], [tEsf - .1, "RESISTE UN 25 % DE MAGIA", "#ffd46a"]]),
        LT("MZULFT", "piedra", "gira", *Q(X, -3.6, 5.0), .3, g0 + .4, tNo + .2, 54),
        # hielo y veneno: cero
        ACT("tu_arco", X, M2, V1 - .3, g1 + 9, [[V1 - .3, "tensa", 2.4, False], [tHi - .02, "suelta", 1.2, False], [tHi + .3, "tensa", 3.4, False], [tVe + .02, "suelta", 1, False], [tVe + .85, "tensa", 1.6, False], [tBola + .4, "suelta", 1, False], [tBola + 1.2, "tensa", 1.6, False]], mira=S0, vuelve=YO),
        cu(-28, HI, V1 - .2, tHi + .45, r=3.3), cu(-132, VE, V1 - .2, tVe + .45, r=3.3), cu(-28, "rojo", tHi + .4, g1 + 5, r=3.3, op=.7), cu(-132, "rojo", tVe + .4, g1 + 5, r=3.3, op=.7),
        dict(tipo="disparo", clase="hielo", a=mano2, b=EN_P(X, (S0[0] - .5, S0[1] + .4), 1.25), t=tHi + .05, dur=.26, arco=.1, rebota=True, lado=1, fuerza=1.6),
        dict(tipo="disparo", clase="veneno", a=mano2, b=EN_P(X, (S0[0] - .5, S0[1] + .4), 1.25), t=tVe + .08, dur=.32, arco=.25, rebota=True, lado=-1, fuerza=1.5),
        dict(tipo="disparo", clase="flecha", a=mano2, b=EN_P(X, (S0[0] - .4, S0[1] + .3), 1.25), t=tBola + .45, dur=.26, arco=.15),
        dict(tipo="barra", camina=EN_P(X, S0, 3.05), A=3.1, t0=V1 - .1, t1=g1 + 5, vida=[[V1, .55], [tBola + .7, .55], [tBola + .85, .36]], tiembla=[tBola + .7], rotulo=[[V1 - .1, "HIELO", "#9fe9ff"], [tVe - .1, "VENENO", "#a9e84a"], [tCero - .08, "DAÑO: CERO", "#ff8a6a"], [tBola + .6, "UNA FLECHA NORMAL, SÍ", "#ffd46a"]])]
    c_ = COREO(X)
    cam = [c_(g0, 0, .6, dist=38, incl=54, giro=17), c_(tRay - .5, .2, .7, sobre=1.4, dist=11.6, incl=30, giro=17), c_(tNo + .4, .3, .5, sobre=1.4, dist=10.4, incl=31, giro=11), c_(tFu, .4, .4, sobre=1.4, dist=10.2, incl=33, giro=4), c_(tRec, .7, .2, sobre=1.2, dist=11.0, incl=43, giro=-2), c_(V0, .8, .1, sobre=1.2, dist=11.4, incl=46, giro=-7),
           c_(V1 - .05, .3, .6, sobre=1.4, dist=10.6, incl=34, giro=-14), c_(tCero, .5, .3, sobre=1.4, dist=9.4, incl=33, giro=-9), c_(tBola + .3, .8, .0, sobre=1.4, dist=8.0, incl=29, giro=-3), c_(g1, .9, -.1, sobre=1.3, dist=8.8, incl=33, giro=3)]
    SFX["at_p11"] = []
    toma("at_p11", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.26, fondo="#1b1a17", sol=[-32, 42, 24],
         estrella="«los dos llegan recortados» → rosa de cuatro cuñas alrededor de la esfera: rayo y fuego pierden a la vez una cuarta parte; hielo y veneno rebotan → tinta sector (capa nueva) → principio 2")


# ======================================================================= at_p12 · el cascarudo (nido REAL de Abismo Glacial, con sus huevos)
# ★ LA DISTANCIA DEL ESCUPITAJO: huyes y el arco de veneno te cae exacto en la mancha roja; un reloj verde de 7 s te quema. Tras el clip el agua corta la cueva en dos: frena en la orilla y tu flecha cruza.
def at_p12():
    a, b, c = "p12_1", "p12_2", "p12_3"; g0 = F(a) - .1; g1 = E(c) + .3
    tBi, tEsc, tAle, tDis, tNec, tE2 = W(a, "bicho"), W(a, "escupe"), W(a, "alejas"), W(a, "distancia"), W(a, "necesita"), W(a, "escupirte"); tSi, tSie, tCer, tPin, tEnv = W(b, "sigue"), W(b, "siete"), W(b, "cerca"), W(b, "pinzas"), W(b, "envenena")
    tAc, tAg, tGu, tCr, tRo, tOt, tOr, tAr = W(c, "acercarte"), W(c, "agua"), W(c, "gusta"), W(c, "cruzarla"), W(c, "rodillas"), W(c, "otra"), W(c, "orilla"), W(c, "arco")
    X = U("sima_helada"); DZ[0] = .16; PIS[0] = pisos.H("frostflow"); losa, pol = ISLA(X[0], X[1], 13.2, g0 + .02, g1 + 9, brillo="#a8ff7a", sem=5, ex=1.2)
    V0, V1 = tCer - .1, E(b) + .3; VENTANAS["at_p12"] = [[V0, V1, b]]
    C0 = (2.9, -.6); RO = (-2.75, 1.0); boca = EN_P(X, (C0[0] - 1.0, C0[1] + .3), 1.0); tS = tE2 + .06
    yo = [(g0, 1.2, .1), (tEsc, 1.2, .1), (tDis - .1, *RO), (V0 + .5, RO[0] - .001, RO[1])]
    # tras el clip: el agua entre los dos (río de orilla a orilla)
    Ag = (-.7, .2); yo2 = [(V1 - .3, 1.4, .2), (tAg - .1, 1.25, .25), (tCr + .1, -2.8, .72), (g1 + 1, -2.801, .72)]; OT = (-2.8, .72)
    bi2 = [(V1 - .3, 3.0, -.5), (tAg, 3.0, -.5), (tGu + .55, 1.7, -.15), (tRo, 1.6, -.1), (tOt, 1.95, -.3), (g1 + 1, 1.951, -.3)]
    capas = [PAPEL(gris=.2), losa, SALA("frostflow", X, g0 + .05, g1 + 9),
        polvo(g0 + .1, .9, poligono=pol, n=70, trozos=16, tam=1.3, vel=1.2, sube=1.0, semilla=12),
        ACT("cascarudo", X, C0, g0 + .25, V0 + .2, [[g0, "avisa", 1, False], [g0 + 2.4, "cabeza", .8, True], [tDis - .2, "avisa", 1, False], [tS - .62, "escupe", 1, False], [tS + .6, "avisa", 1, True]], mira=yo, realceTex=2.0),
        ACT("tu", X, yo, g0 + .35, V0 + .2, [[g0, "bloquea", 1, True], [tAle - .3, "atras", 1.2, True], [tDis - .1, "idle", 1], [tS + .5, "golpeado", 1, False], [tS + 2.2, "bloquea", 1, True]], mira=C0, vuelve=YO, golpes=[tS + .5], golpeColor="#b6ff5a"),
        dict(tipo="surco", pts=[[tAle - .2, *Q(X, 1.9, -.2), SUELO(1.9, -.2)], [tAle + .5, *Q(X, .3, .25), SUELO(.3, .25)], [tDis - .1, *Q(X, -1.3, .6), SUELO(-1.3, .6)]], ancho=.42, color="rojo", dy=.10, t1=V0),
        TINTA(X, *RO, 1.6, "mancha", "rojo", tDis - .1, tSi - .05, semilla=5, crece=.4, late=[[tNec, 0], [tS + .5, 1], [tS + 1.2, .1]]),
        LT("LA DISTANCIA PERFECTA PARA ÉL", "pergamino", "desenrolla", *Q(X, .2, 4.6), .3, tDis + .15, tSi - .2, 58, color="#ff7a5c"),
        dict(tipo="disparo", clase="acido", a=boca, b=EN_P(X, RO, 1.1), t=tS, dur=.5, arco=1.5, fuerza=1.6, n=90, estrella="«le das justo la distancia que necesita para escupirte» → el arco de ácido cae exacto en la mancha roja a la que huiste; luego el agua parte la cueva: se frena en la orilla y tu flecha la cruza → disparo + charca (capas nuevas) → principio 2"),
        dict(tipo="disparo", clase="acido", a=boca, b=EN_P(X, (RO[0] + .4, RO[1] + .1), 1.0), t=tS + .10, dur=.52, arco=1.2, fuerza=1.2, semilla=12),
        TINTA(X, *RO, 1.5, "reloj", "#86d42a", tSi - .1, V0 + .2, crece=.4, resta=[[tSie - .3, 1], [V0 + 2, 0]]),
        dict(tipo="barra", camina=EN_P(X, RO, 2.75), A=2.7, t0=tS + .45, t1=V0, vida=[[tS + .5, 1], [tS + .7, .86], [tSi, .84], [V0, .52]], tiembla=[tS + .5], rotulo=[[g0, "TÚ", "#f0dcae"], [tSie - .15, "7 SEGUNDOS QUEMANDO", "#b9f05a"]]),
        # la otra orilla
        ACT("cascarudo", X, bi2, V1 - .3, g1 + 9, [[V1 - .3, "muerde", 1, True], [tAg - .1, "camina", 1.2, True], [tRo - .2, "avisa", 1.1, False], [tOt, "atras", 1, False], [tAr + .45, "cabeza", 1.1, False], [tAr + 1.6, "idle", 1]], mira=yo2, realceTex=2.0, golpes=[tAr + .47], golpeColor="#ffe9b0", vuelve="el cascarudo de la toma"),
        ACT("tu", X, yo2, V1 - .3, tCr + .15, [[V1 - .3, "bloquea", 1.2, True], [tAg - .1, "corre", 1, True]], mira=[(V1 - .3, bi2), (tAg - .1, "ruta")], vuelve=YO),
        ACT("tu_arco", X, OT, tCr + .15, g1 + 9, [[tCr + .15, "idle", 1], [tAr - 1.1, "tensa", 2.2, False], [tAr, "suelta", 1, False], [tAr + .7, "idle", 1]], mira=[(tCr + .15, bi2)], vuelve=YO),
        dict(tipo="luz", u=Q(X, 2.2, 1.0)[0], v=Q(X, 2.2, 1.0)[1], dy=2.6, color="#cfe6ff", intensidad=[[g0, 0], [g0 + 1, 11], [g1, 11]], dist=7, decae=1.3, vuelve="luz de cueva sobre el bicho"),
        dict(tipo="charca", u=Q(X, *Ag)[0], v=Q(X, *Ag)[1], rx=1.75, rz=6.4, dy=round(DZ[0] + .09, 3), color="#1f6076", t0=tAg - .25, toca=[[tAg + .55, *Q(X, .4, .35)], [tAg + .8, *Q(X, -.4, .45)], [tAg + 1.05, *Q(X, -1.2, .55)], [tGu + .5, *Q(X, 1.0, 0)], [tRo, *Q(X, .95, .1)]]),
        TINTA(X, 1.95, -.15, 1.5, "mancha", "rojo", tCr, g1 + 5, semilla=9, crece=.5, op=.8), TINTA(X, *OT, 1.12, "aro", "oro", tOt - .1, g1 + 5, crece=.5, late=[[tOr, 0], [tAr, 1], [g1, .5]]),
        dict(tipo="disparo", clase="flecha", a=EN_P(X, (OT[0] + .5, OT[1] - .1), 1.4), b=EN_P(X, (1.7, -.25), .95), t=tAr + .06, dur=.40, arco=.5),
        LT("NO CRUZA EL AGUA", "tinta", "sube", *Q(X, 1.4, 4.6), .3, tCr + .2, g1 + 5, 58, color="#9fe3ff", vuelve="mismo cartel de la toma")]
    c_ = COREO(X)
    cam = [c_(g0, 0, 0, dist=42, incl=54, giro=-18), c_(tEsc - .3, 1.8, -.1, sobre=1.1, dist=8.9, incl=28, giro=-18), c_(tAle + .2, 1.0, .1, sobre=1.1, dist=10.0, incl=29, giro=-12), c_(tNec, -.2, .3, sobre=1.1, dist=11.4, incl=30, giro=-5), c_(tS + .5, -.5, .4, sobre=1.2, dist=10.8, incl=29, giro=2), c_(V0, -.9, .5, sobre=1.3, dist=10.0, incl=29, giro=9),
           c_(V1 - .05, 1.6, .2, sobre=1.1, dist=9.1, incl=30, giro=14), c_(tAg + .3, .4, .3, sobre=1.0, dist=11.0, incl=34, giro=9), c_(tCr + .2, -.4, .3, sobre=1.0, dist=11.2, incl=33, giro=3), c_(tRo, .2, .2, sobre=1.0, dist=10.0, incl=30, giro=-4), c_(tAr + .4, -.6, .3, sobre=1.0, dist=10.5, incl=31, giro=-10), c_(g1, -.5, .3, sobre=1.0, dist=11.2, incl=34, giro=-13)]
    SFX["at_p12"] = []
    toma("at_p12", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.26, fondo="#141b20", sol=[-28, 42, 26], noche=[[g0, .15], [g1, .15]],
         estrella="«le das justo la distancia que necesita» → el arco de ácido cae exacto donde huiste; el agua parte la cueva y tu flecha la cruza → disparo + charca (capas nuevas) → principio 2")


# ======================================================================= at_p13 · la madre fatua (Altar Skyborn REAL, en la nieve)
# ★ LOS HILOS DE LUZ: de cada fuego fatuo sale un hilo que sostiene una copia de la madre; cortas las luces y las copias se apagan una por una. Ella, siempre al fondo y envuelta en niebla.
def at_p13():
    a, b, c = "p13_1", "p13_2", "p13_3"; g0 = F(a) - .1; g1 = E(c) + .15
    tLu, tFlo, tNie, tPeg, tEll = W(a, "lucecitas"), W(a, "flotando"), W(a, "nieve"), W(a, "pegas"), W(a, "ellas"); tJus, tEsp = W(b, "justo"), W(b, "espadazo")
    tYa, tPer, tApa, tLuc, tCon, tCop, tMis, tVec, tSin, tNoP = W(c, "ya"), W(c, "persigas"), W(c, "apaga"), W(c, "luces"), W(c, "ellas"), W(c, "copia"), W(c, "misma"), W(c, "veces"), W(c, "sin"), W(c, "puede")
    X = U("skyborn"); DZ[0] = .62; PIS[0] = pisos.H("skyborn", 90); losa, pol = ISLA(X[0], X[1], 11.0, g0 + .02, g1 + 9, brillo="#8fd8ff", sem=9, ex=1.05)
    V0, V1 = F(b) - .25, tJus - .1; VENTANAS["at_p13"] = [[V0, V1, b]]
    L_ = [(.6, 3.4), (3.6, 5.0), (6.0, 3.3)]; MA = (3.5, 1.3); CO = [(1.6, 1.7), (3.5, 2.7), (5.4, 1.7)]
    def fatuo(p, i, t0, t1, asusta=None):
        n = 26; T0, T1 = float(t0), float(t1); cam = []; dy = []
        for j in range(n + 1):
            t = T0 + (T1 - T0) * j / n; w = t * .9 + i * 2.1; e = max(0., min(1., (t - float(asusta)) / .5)) if asusta else 0
            cam.append((G(t), p[0] + math.cos(w) * .42 - e * .8, p[1] + math.sin(w * 1.3) * .30 + e * .25)); dy.append([G(t), round(SUELO(*p) + 1.05 + math.sin(t * 1.7 + i) * .16 + e * .5, 3)])
        return cam, dy
    def luz(i, t0, t1, asusta=None, golpe=None):
        cam, dy = fatuo(L_[i], i, t0, t1, asusta)
        d = [[t, *Q(X, x, z), y] for (t, x, z), (_, y) in zip(cam, dy)]
        return [dict(tipo="luciernaga", camina=d, r=.30, t0=t0, t1=t1, semilla=i + 3, vuelve="las lucecitas de la frase", **({"muere": golpe} if golpe else {}))]
    yo = [(g0, .2, 6.6), (tPeg - .5, 1.25, 4.0), (V0 + .3, 1.251, 4.0)]
    G3 = [tSin + .05, tSin + .62, tNoP - .12]
    y2 = [(V1 - .3, 1.3, 4.1), (tYa, 1.35, 4.15), (tPer + .3, 2.2, 3.5), (tApa, 2.21, 3.5), (tLuc + .1, 1.35, 3.9), (tSin - .1, 1.351, 3.9), (G3[0] + .1, 1.36, 3.9), (G3[1] - .05, 2.95, 5.1), (G3[1] + .1, 2.96, 5.1), (G3[2] - .02, 5.45, 3.7), (g1 + 1, 5.46, 3.7)]
    nace = tEsp + .15
    capas = [PAPEL(gris=.15), losa, SALA("skyborn", X, g0 + .05, g1 + 9, giro=90),
        polvo(g0 + .1, .9, poligono=pol, n=80, trozos=10, tam=1.3, vel=1.2, sube=1.0, semilla=13, color="#dfe8f0"),
        *luz(0, g0 + .5, V0 + .3, asusta=tPeg), *luz(1, g0 + .7, V0 + .3), *luz(2, g0 + .9, V0 + .3),
        ACT("tu", X, yo, g0 + .4, V0 + .3, [[g0, "anda", 1], [tPeg - .5, "tajo", 1.25, False], [tPeg + .55, "idle", 1]], mira=[(g0, "ruta"), (tPeg - .7, L_[0])], vuelve=YO),
        dict(tipo="tajos", items=[dict(t=tPeg - .1, u=Q(X, .8, 3.4)[0], v=Q(X, .8, 3.4)[1], dy=SUELO(.8, 3.4) + 1.3, giro=205, r=1.4, color="#ffffff")]),
        TINTA(X, 1.25, 4.0, 1.5, "mancha", "rojo", tPeg - .05, V0 + .3, semilla=4, crece=.35),
        LT("NO TE HABÍAN HECHO NADA", "pergamino", "barrido", *Q(X, 3.4, 7.2), .8, tEll + .1, V0 + .2, 48, color="#9fe3ff"),
        # sale la madre: al fondo, dentro de su niebla
        *luz(0, V1 - .3, G3[0] + .42, golpe=G3[0]), *luz(1, V1 - .3, G3[1] + .42, golpe=G3[1]), *luz(2, V1 - .3, G3[2] + .42, golpe=G3[2]),
        ACT("tu", X, y2, V1 - .3, g1 + 9, [[V1 - .3, "bloquea", 1, True], [tEsp - .45, "tajo", 1.2, False], [tEsp + .7, "atras" if False else "idle", 1], [tYa + .1, "anda", 1, True], [tPer + .4, "bloquea", 1, True], [tApa + .1, "anda", 1, True], [tLuc + .3, "bloquea", 1.2, True], [G3[0] - .42, "tajo", 1.5, False], [G3[0] + .15, "corre", 1.2, True], [G3[1] - .3, "reves", 1.7, False], [G3[1] + .15, "corre", 1.2, True], [G3[2] - .3, "tajo", 1.7, False]],
            mira=[(V1 - .3, L_[0]), (tYa, MA), (tApa, "ruta"), (tLuc, L_[0]), (G3[0] + .12, "ruta"), (G3[1] - .25, L_[1]), (G3[1] + .12, "ruta"), (G3[2] - .25, L_[2])], vuelve=YO),
        dict(tipo="tajos", items=[dict(t=tEsp - .1, u=Q(X, .8, 3.5)[0], v=Q(X, .8, 3.5)[1], dy=SUELO(.8, 3.5) + 1.3, giro=205, r=1.4, color="#ffffff")] + [dict(t=q - .1, u=Q(X, *L_[i])[0], v=Q(X, *L_[i])[1], dy=SUELO(*L_[i]) + 1.2, giro=[205, 20, 200][i], r=1.4, color="#ffd46a") for i, q in enumerate(G3)]),
        ACT("madre_fatua", X, MA, nace, g1 + 9, [[nace, "surge", 1.6, False], [nace + 3.0, "pelea", 1, True], [tCop - .3, "lanza", 1, False], [tMis, "pelea", 1, True]], mira=y2, dy=round(SUELO(*MA) + .15, 3), realceTex=.9, espectral=True, mancha=False),
        dict(tipo="velo", camina=EN_P(X, [(nace - .2, *MA), (g1 + 9, MA[0] + .001, MA[1])]), r=.78, alto=2.5, hasta=.88, color="#6f93ad", op=[[nace - .3, 0], [nace + .1, 1.0], [tNoP, 1.0], [g1, 1.0]], n=70, t0=nace - .3, vuelve="la niebla de la madre"),
        dict(tipo="luz", u=Q(X, *MA)[0], v=Q(X, *MA)[1], dy=round(SUELO(*MA) + 2.2, 2), color="#7fc8ff", intensidad=[[nace, 0], [nace + .3, 60], [nace + 1.2, 22], [tNoP, 22], [g1, 8]], dist=11, decae=1.4, vuelve="la luz de la madre"),
        TINTA(X, 3.4, 2.0, 1.55, "mancha", "rojo", tPer - .1, tCon - .1, semilla=8, crece=.35), *[TINTA(X, *L_[i], 1.0, "aro", "oro", tLuc - .25 + .18 * i, G3[i] + .4, crece=.4, late=[[G3[i] - .1, 0], [G3[i], 1]]) for i in range(3)],
        dict(tipo="lazos", items=[dict(a=EN_P(X, L_[i], 1.35), b=EN_P(X, CO[i], 1.3), t0=tCop - .35 + .55 * i, corta=G3[i], color="#9fe3ff", arco=.8, grosor=.6) for i in range(3)], t0=tCop - .35,
             estrella="«con ellas, se copia a sí misma… sin ellas, no puede» → de cada luz sale un hilo que sostiene una copia; apagas la luz, se corta el hilo y la copia se deshace → hilos (capa nueva) → principio 2")]
    for i in range(3):
        n0 = tCop - .05 + .55 * i; n1 = G3[i] + .45
        capas += [ACT("madre_fatua", X, CO[i], n0, n1, [[n0, "pelea", 1, True]], mira=y2, dy=round(SUELO(*CO[i]) + .15, 3), espectral=True, mancha=False, zoom=[[n0, .1], [n0 + .35, .92], [n1 - .4, .92], [n1, .05]], vuelve="sus copias, que es lo que cuenta la frase"),
                  dict(tipo="velo", camina=EN_P(X, [(n0 - .1, *CO[i]), (n1, CO[i][0] + .001, CO[i][1])]), r=.70, alto=2.3, hasta=.88, color="#6f93ad", op=[[n0 - .1, 0], [n0 + .3, .95], [n1 - .35, .95], [n1 + .1, 0]], n=54, semilla=20 + i, vuelve="la niebla de las copias")]
    capas += [LT("PRIMERO, LAS LUCES", "tinta", "sube", *Q(X, 3.4, 7.6), .8, tApa + .1, tCop - .3, 54, color="#ffd46a"), LT("SIN LUCES, SIN COPIAS", "placa", "sube", *Q(X, 3.4, 7.2), .8, tSin, g1 + 5, 54, color="#ffd46a", vuelve="la placa del resultado")]
    c_ = COREO(X)
    cam = [c_(g0, 1, 2, dist=40, incl=54, giro=20), c_(tFlo, 2.6, 3.8, sobre=1.8, dist=13.6, incl=30, giro=18), c_(tPeg, 2.0, 3.8, sobre=1.8, dist=10.4, incl=29, giro=12), c_(V0, 2.4, 3.8, sobre=1.7, dist=11.4, incl=30, giro=7),
           c_(V1 - .05, 2.0, 3.6, sobre=1.8, dist=10.4, incl=28, giro=-12), c_(nace + .5, 3.0, 2.4, sobre=2.2, dist=13.6, incl=27, giro=-9), c_(tApa, 3.2, 2.9, sobre=2.0, dist=13.0, incl=30, giro=-4), c_(tCop, 3.3, 2.7, sobre=2.0, dist=13.8, incl=32, giro=1), c_(tVec, 3.4, 2.7, sobre=2.0, dist=13.4, incl=32, giro=7), c_(tNoP, 3.6, 2.9, sobre=2.0, dist=13.6, incl=32, giro=12), c_(g1, 3.6, 2.9, sobre=1.9, dist=14.4, incl=34, giro=15)]
    SFX["at_p13"] = []
    toma("at_p13", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.28, fondo="#1a2530", sol=[-28, 40, 26], noche=[[g0, .2], [tPeg, .35], [nace, .5], [g1, .45]],
         estrella="«con ellas, se copia a sí misma… sin ellas, no puede» → hilos de luz que sostienen a las copias y se cortan uno por uno → hilos (capa nueva) → principio 2")


# ======================================================================= at_p9 · el gato sable (nieve REAL junto a la Embajada Thalmor)
# ★ EL DERRAPE: el gato escribe su propia curva en la nieve, enorme; la tuya es un arco de oro chiquito por dentro.
def at_p9():
    a, b = "p9_1", "p9_2"; g0 = F(a) - .1; g1 = E(b) + .3
    tCo, tLin, tRec, tDel, tRap, tJue = W(a, "corriendo"), W(a, "linea"), W(a, "recta"), W(a, "delante"), W(a, "rapidos"), W(a, "juego"); tGi, tFa, tHu, tRo, tPa, tLa, tPe, tCos, tDa, tVu = W(b, "gira"), W(b, "fatal"), W(b, "huyas"), W(b, "rodealo"), W(b, "pasa"), W(b, "largo"), W(b, "pegas"), W(b, "costado"), W(b, "da"), W(b, "vuelta")
    X = U("gato"); DZ[0] = .9; PIS[0] = pisos.H("gato"); losa, pol = ISLA(X[0], X[1], 19.5, g0 + .02, g1 + 9, brillo="#cfe6ff", sem=3, ex=1.25)
    V0, V1 = E(a) + .1, tGi - .15; VENTANAS["at_p9"] = [[V0, V1, b]]
    yo = [(g0, 4.6, -4.6), (tCo, 3.2, -4.2), (tRap, -4.4, -2.4), (V0 + .3, -6.2, -2.0)]
    ga = [(g0 + .2, 9.4, -5.6), (tLin, 7.4, -5.1), (tRap - .75, .6, -4.3), (tRap + .15, -3.7, -4.15), (V0 + .3, -7.6, -3.9)]      # te rebasa por el fondo, a cuerpo y medio: nunca encimados
    # tras el clip: se pasa de largo, derrapa en un arco enorme; tú, por dentro
    C_ = (-1.2, -3.0)
    arco = lambda cx, cz, r, a0, a1, t0, t1, n=9, kz=.62: [(G(float(t0) + (float(t1) - float(t0)) * i / n), cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + r * kz * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    g2 = [(V1 - .3, -6.5, -5.2), (V1 + .05, -4.5, -5.0), (tFa, 1.2, -4.6)] + arco(1.4, -1.6, 4.8, -90, 95, tFa + .12, tRo + .2, kz=.62)[1:] + [(tPa - .1, -1.0, 1.0), (tLa + .1, -4.2, -.6), (tPe + .25, -6.4, -1.9), (tDa, -7.1, -3.2), (tVu + .1, -6.0, -5.0), (g1 + 1, -1.2, -5.5)]
    y2 = [(V1 - .3, -1.6, -3.4), (tFa, -1.5, -3.3)] + arco(-.7, -2.3, 1.5, -130, 60, tHu, tPa - .2, n=6)[1:] + [(tPa + .1, -.5, -.9), (tLa + .1, -2.6, -1.9), (tPe - .1, -4.6, -2.7), (tDa, -4.9, -3.1), (g1 + 1, -4.901, -3.1)]
    AB = 1.4; ga, yo, g2, y2 = [[(t, x, z + AB) for t, x, z in P] for P in (ga, yo, g2, y2)]      # toda la jugada, 1,4 hacia el claro: arriba las ramas del pino le tapaban el paso al gato
    sz = lambda P, d=1: [[t, *Q(X, x, z), round(SUELO(x, z), 3)] for t, x, z in P[::d]]
    capas = [PAPEL(gris=.12), losa, SALA("gato", X, g0 + .05, g1 + 9, realceTex=.9),
        polvo(g0 + .1, .9, poligono=pol, n=80, trozos=10, tam=1.4, vel=1.3, sube=1.0, semilla=9, color="#eef4fa"),
        ACT("gato_sable_nieve", X, ga, g0 + .4, V0 + .3, [[g0, "corre", 1.25, True], [g0 + 4.7, "corre", .75, True]], mira=[(g0, "ruta")], realceTex=.45),
        ACT("tu", X, yo, g0 + .3, V0 + .3, [[g0, "corre", 1.2, True], [tRap + .2, "golpeado", 1.2, False], [tRap + 1.2, "corre", .65, True]], mira=[(g0, "ruta")], vuelve=YO, golpes=[tRap + .22], golpeColor="#ff6a4a"),
        dict(tipo="surco", pts=[k for k in sz(_suave(yo, paso=.35, n=1)) if k[0] >= g0 + .85], ancho=.95, color="rojo", dy=.14, t1=V0 + .1),
        LT("EN LÍNEA RECTA, GANA ÉL", "tinta", "cae", *Q(X, -2.6, .2 + AB), .3, tDel - .1, V0 + .1, 62, color="#ff7a5c"),
        ACT("gato_sable_nieve", X, g2, V1 - .3, g1 + 9, [[V1 - .3, "corre", 1.3, True], [tFa + .05, "derrapa", .8, False], [tFa + 1.0, "corre_d", 1, True], [tPa - .1, "corre", 1.3, True], [tPe + .1, "golpeado", 1, False], [tPe + 1.2, "corre_d", .9, True]], mira=[(V1 - .3, "ruta")], golpes=[tPe + .12], golpeColor="#ffd46a", realceTex=.45, vuelve="el gato de la toma"),
        ACT("tu", X, y2, V1 - .3, g1 + 9, [[V1 - .3, "bloquea", 1, True], [tHu, "corre", 1, True], [tPa - .1, "bloquea", 1, True], [tLa - .1, "corre", 1.2, True], [tPe - .42, "poder", 1.4, False], [tCos + .5, "tajo", 1.2, False], [tDa + .3, "bloquea", 1, True]], mira=[(V1 - .3, g2), (tHu, "ruta"), (tPa - .3, g2)], vuelve=YO),
        dict(tipo="surco", pts=[k for k in sz(_suave(g2[1:], paso=.22, n=1)) if k[0] <= g0 + 15.2], ancho=1.7, color="nieve", dy=.12, t1=g1 + 5, estrella="«corre muchísimo, pero gira fatal» → el gato escribe en la nieve un derrape enorme y tú, por dentro, un arco de oro chiquito; pasa de largo y le das en el costado → surco (capa nueva) → principio 2"),
        dict(tipo="surco", pts=[k for k in sz(_suave(y2[1:-1], paso=.3, n=1)) if k[0] >= tHu], ancho=.8, color="oro", dy=.16, t1=g1 + 5),
        dict(tipo="tajos", items=[dict(t=tPe - .02, u=Q(X, -5.4, -2.5 + AB)[0], v=Q(X, -5.4, -2.5 + AB)[1], dy=SUELO(-5.4, -2.5 + AB) + 1.0, giro=190, r=1.6, color="#ffd46a"), dict(t=tCos + .85, u=Q(X, -5.7, -3.1 + AB)[0], v=Q(X, -5.7, -3.1 + AB)[1], dy=SUELO(-5.7, -3.1 + AB) + 1.0, giro=20, r=1.5, color="#ffd46a")]),
        LT("GIRA FATAL", "tinta", "barrido", *Q(X, -3.0, 2.7 + AB), .3, tFa - .05, g0 + 11.1, 66, color="#9fe3ff"), LT("AL COSTADO", "piedra", "desenrolla", *Q(X, -3.6, -.2 + AB), .4, tCos - .1, g1 + 5, 58, color="#ffd46a")]
    c0 = COREO(X); c_ = lambda t, x, z, **k: c0(t, x, z + AB, **k)
    cam = [c_(g0, 0, 5, dist=38, incl=64, giro=-14), c_(tCo + .5, 4.0, -4.7, sobre=1.3, dist=10.0, incl=27, giro=-20), c_(tDel, .6, -4.1, sobre=1.2, dist=9.8, incl=27, giro=-13), c_(tRap, -3.0, -3.3, sobre=1.2, dist=9.2, incl=27, giro=-6), c_(V0, -4.6, -3.0, sobre=1.2, dist=9.4, incl=28, giro=-1),
           c_(V1 - .05, -.6, -3.7, sobre=1.0, dist=11.6, incl=33, giro=8), c_(tFa + .5, 1.4, -2.2, sobre=1.2, dist=14.8, incl=38, giro=4), c_(tRo, .6, -1.6, sobre=1.2, dist=14.6, incl=40, giro=0), c_(tLa, -2.0, -1.8, sobre=1.2, dist=12.6, incl=36, giro=-5), c_(tCos, -4.2, -2.6, sobre=1.4, dist=9.6, incl=30, giro=-10), c_(g1, -3.8, -2.6, sobre=1.2, dist=11.6, incl=35, giro=-14)]
    SFX["at_p9"] = []
    toma("at_p9", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.3, fondo="#26343f", sol=[-36, 38, 26],
         estrella="«corre muchísimo, pero gira fatal» → su derrape enorme queda escrito en la nieve y tu arco de oro va por dentro → surco (capa nueva) → principio 2")


# ======================================================================= at_p8 · el spriggan (arboleda REAL Shrouded Grove)
# ★ DE DIEZ, UNA: tu espadazo suelta diez chispas; nueve rebotan contra la corteza y entra una.
def at_p8():
    a, b = "p8_1", "p8_2"; g0 = F(a) - .1; g1 = E(b) + .3
    tCasi, tTie, tAga, tEmp, tBri, tPeg, tFue, tRap, tTod = W(a, "casi"), W(a, "tienes"), W(a, "agacha"), W(a, "empieza"), W(a, "brillar"), W(a, "pegas"), W(a, "fuerte"), W(a, "rapido"), W(a, "todo"); tMi, tCu, tCada, tGo, tSo, tEnt, tDec = W(b, "mientras"), W(b, "cura"), W(b, "cada"), W(b, "golpe"), W(b, "solo"), W(b, "entra"), W(b, "decima")
    X = U("arboleda_oculta"); DZ[0] = .26; PIS[0] = pisos.H("arboleda"); losa, pol = ISLA(X[0], X[1], 10.6, g0 + .02, g1 + 9, brillo="#9be07a", sem=6, ex=1.2)
    V0, V1 = F(b) - .1, tMi - .15; VENTANAS["at_p8"] = [[V0, V1, b]]
    S0 = (2.0, 3.3); Y0 = (3.75, 3.95); pecho = EN_P(X, S0, .95); punta = EN_P(X, (2.9, 3.65), 1.15); G1 = [tCasi + .25, tPeg, tFue + .05, tRap + .1, tTod]; GO = [tCu - .1, tGo]; tD = tGo + .02
    yo = [(g0, 5.6, 4.6), (tCasi, *Y0), (V0 + .3, Y0[0] + .001, Y0[1])]
    HOJ = "#86e04a"; r = __import__("random").Random(5)
    capas = [PAPEL(gris=.15), losa, SALA("arboleda", X, g0 + .05, g1 + 9),
        polvo(g0 + .1, .9, poligono=pol, n=70, trozos=14, tam=1.3, vel=1.2, sube=1.0, semilla=8),
        ACT("spriggan", X, S0, g0 + .25, V0 + .3, [[g0, "garra", 1, True], [tAga - .35, "arrodilla", 1.1, False], [tEmp + .3, "cura", 1, True]], mira=yo, golpes=G1, golpeColor="#ffe0a0", realceTex=.6),
        ACT("tu", X, yo, g0 + .3, V0 + .3, [[g0, "corre", 1, True], [G1[0] - .42, "tajo", 1.3, False], [tTie + .2, "bloquea", 1, True]] + [[q - .40, ("tajo", "reves", "tajo", "poder")[i], 1.55, False] for i, q in enumerate(G1[1:])] , mira=S0, vuelve=YO),
        dict(tipo="velo", camina=EN_P(X, S0), r=.85, alto=1.9, color=HOJ, claro="#c9f59a", op=[[tEmp - .1, 0], [tBri, .20], [V0 + .2, .22]], hasta=.75, n=34, t0=tEmp - .1, vuelve="las hojas con las que se cura"),
        dict(tipo="luz", u=Q(X, *S0)[0], v=Q(X, *S0)[1], dy=1.6, color="#8dff5a", intensidad=[[tEmp - .1, 0], [tBri, 6], [g1, 6]], dist=8, decae=1.4),
        TINTA(X, *Y0, 1.3, "mancha", "rojo", tPeg - .1, g1 + 5, semilla=3, crece=.4),
        dict(tipo="barra", camina=EN_P(X, S0, 2.75), A=2.9, t0=g0 + .8, t1=V0, vida=[[G1[0], .34], [G1[0] + .15, .12], [tBri, .12], [V0, .52]], tiembla=G1, rotulo=[[g0, "SPRIGGAN", "#dff0c8"], [tBri - .1, "SE ESTÁ CURANDO", "#a9f06a"]]),
        dict(tipo="tajos", items=[dict(t=q - .08, u=Q(X, 2.7, 3.6)[0], v=Q(X, 2.7, 3.6)[1], dy=DZ[0] + 1.0 + .12 * (i % 2), giro=[150, 200, 20, 190, 160][i], r=1.0 + .04 * i, color="#ff8a5a" if i else "#ffffff") for i, q in enumerate(G1)]),
        # la décima parte
        ACT("spriggan", X, S0, V1 - .3, g1 + 9, [[V1 - .3, "cura", 1, True]], mira=Y0, golpes=GO, golpeColor="#ffe0a0", realceTex=.6, vuelve="el spriggan de la toma", camina=[[V1 - .3, *Q(X, *S0)], [g1 + 9, *Q(X, S0[0] + .002, S0[1])]]),
        ACT("tu", X, Y0, V1 - .3, g1 + 9, [[V1 - .3, "bloquea", 1, True], [GO[0] - .42, "tajo", 1.3, False], [GO[0] + .55, "bloquea", 1, True], [tD - .52, "poder", 1.3, False], [tD + .8, "golpeado", .8, False]], mira=S0, vuelve=YO),
        dict(tipo="velo", camina=EN_P(X, S0), r=.85, alto=1.9, color=HOJ, claro="#c9f59a", op=.22, hasta=.75, n=34, t0=V1 - .3, vuelve="su cura"),
        dict(tipo="tajos", items=[dict(t=GO[0] - .1, u=Q(X, 2.7, 3.6)[0], v=Q(X, 2.7, 3.6)[1], dy=DZ[0] + 1.1, giro=200, r=1.0, color="#ffd46a"), dict(t=tD - .1, u=Q(X, 2.7, 3.6)[0], v=Q(X, 2.7, 3.6)[1], dy=DZ[0] + 1.1, giro=165, r=1.15, color="#ffd46a")]),
        dict(tipo="rebotes", b=pecho, t=tD, n=10, entra=4, dur=1.2, estrella="«de cada golpe solo le entra la décima parte» → el espadazo suelta diez chispas que se cuentan: nueve rebotan en abanico y entra una → rebotes (capa nueva) → principio 2"),
        dict(tipo="barra", camina=EN_P(X, S0, 2.75), A=2.9, t0=V1 - .5, t1=g1 + 5, vida=[[V1 - .5, .62], [GO[0], .70], [GO[0] + .1, .68], [tD, .76], [tD + .15, .74], [g1, .84]], tiembla=GO, rotulo=[[V1 - .5, "SE ESTÁ CURANDO", "#a9f06a"], [tSo - .1, "DE 10, ENTRA 1", "#ffd46a"]])]
    c_ = COREO(X)
    cam = [c_(g0, 0, 0, dist=38, incl=54, giro=18), c_(tCasi + .1, 2.7, 3.3, sobre=1.4, dist=9.6, incl=28, giro=16), c_(tBri, 2.4, 3.3, sobre=1.4, dist=8.0, incl=26, giro=9), c_(tTod, 2.7, 3.4, sobre=1.4, dist=8.2, incl=27, giro=1), c_(V0, 2.7, 3.4, sobre=1.4, dist=8.8, incl=29, giro=-3),
           c_(V1 - .05, 2.8, 3.4, sobre=1.4, dist=9.0, incl=29, giro=-16), c_(tGo, 2.7, 3.4, sobre=1.4, dist=7.6, incl=26, giro=-10), c_(tEnt, 2.6, 3.4, sobre=1.4, dist=8.0, incl=27, giro=-4), c_(g1, 2.5, 3.4, sobre=1.3, dist=9.4, incl=32, giro=2)]
    SFX["at_p8"] = []
    toma("at_p8", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.26, fondo="#18211f", sol=[-30, 40, 26], noche=[[g0, .1], [tBri, .3], [g1, .3]],
         estrella="«de cada golpe solo le entra la décima parte» → diez chispas salen del espadazo: nueve rebotan y entra una → rebotes (capa nueva) → principio 2")


# ======================================================================= at_p7 · el falmer (campamento REAL de Alftand)
# ★ EL PISO SUENA: cada paso deja su onda; corriendo son rojas y enormes, y le llegan; caminando son de oro, chiquitas, y se apagan antes.
def at_p7():
    a = "p7_3"; g0 = F(a) - .1; g1 = E(a) + .35
    tOir, tDel, tCor, tPes, tArm, tPue, tCam, tEnc, tAmo = W(a, "oirte"), W(a, "delata"), W(a, "correr"), W(a, "peso"), W(a, "armadura"), W(a, "puesta"), W(a, "camina"), W(a, "encantamiento"), W(a, "amortiguar")
    X = U("alftand"); DZ[0] = .26; PIS[0] = pisos.H("alftand"); losa, pol = ISLA(X[0], X[1], 12.0, g0 + .02, g1 + 9, brillo="#9fc8ff", sem=8, ex=1.2)
    F0 = (5.6, .9); t1, t2 = tDel - .15, tPes + .2
    yo = [(g0, .9, 4.3), (t1, .95, 4.3), (t2, 3.4, 3.0), (tArm + .55, 3.41, 3.0), (tPue + .75, 1.5, 4.0), (tCam, 1.45, 4.05), (tAmo - .15, 4.75, 2.1), (g1 + 1, 4.751, 2.1)]
    fa = [(g0, *F0), (tPes + .25, *F0), (tArm + .15, 4.3, 2.5), (tPue + .2, 4.31, 2.5), (tCam + .2, *F0), (tAmo + .06, *F0), (tAmo + .4, F0[0] + .95, F0[1] - .9), (g1 + 1, F0[0] + .951, F0[1] - .9)]
    pasos1 = [G(float(t1) + .27 * i) for i in range(int((float(t2) - float(t1)) / .27) + 1)]; pasos2 = [G(float(tCam) + .1 + .52 * i) for i in range(int((float(tAmo) - .15 - float(tCam)) / .52) + 1)]
    on = lambda T, r, col, du: dict(tipo="ondas_paso", items=[dict(t=t, u=Q(X, *_en(yo, t))[0], v=Q(X, *_en(yo, t))[1], dy=round(SUELO(*_en(yo, t)) + .08, 3), r=r, dur=du, color=col, relieve=REL(*_en(yo, t), r)) for t in T])
    capas = [PAPEL(gris=.2), losa, SALA("alftand", X, g0 + .05, g1 + 9),
        polvo(g0 + .1, .9, poligono=pol, n=70, trozos=14, tam=1.3, vel=1.2, sube=1.0, semilla=7),
        ACT("falmer", X, fa, g0 + .2, g1 + 9, [[g0, "escucha", 1.2, True], [tPes + .2, "corre", 1.1, True], [tArm + .08, "tajo", 1.2, False], [tArm + 1.1, "escucha", 1, True], [tPue + .2, "camina", 1.2, True], [tCam + .2, "husmea", 1, True], [tAmo + .06, "corre", .7, False], [tAmo + .5, "quieto", 1, True]], mira=[(g0, (9, -1)), (tCor - .1, yo), (tPue + .1, "ruta"), (tCam + .2, (9, -2)), (tAmo + .05, yo)], golpes=[tAmo + .02], golpeColor="#ffd46a", realceTex=.5),
        ACT("tu", X, yo, g0 + .3, g1 + 9, [[g0, "bloquea", 1, True], [t1, "corre", 1, True], [t2, "bloquea", 1, True], [tArm + .42, "golpeado", 1.3, False], [tArm + .9, "atras", 1.2, True], [tCam - .05, "anda", .9, True], [tAmo - .45, "poder", 1.4, False], [tAmo + .75, "bloquea", 1, True]], mira=[(g0, fa), (t1, "ruta"), (t2, fa), (tCam, "ruta"), (tAmo - .5, fa)], golpes=[tArm + .45], golpeColor="#ff6a4a", vuelve=YO),
        dict(on(pasos1, 4.6, "rojo", 1.15), estrella="«lo que te delata es correr» → cada paso deja su onda en el piso: corriendo son rojas y le llegan; caminando son de oro y se apagan antes → ondas_paso (capa nueva) → principio 2"), dict(on(pasos2, 1.15, "oro", .8), vuelve="los pasos callados: es la comparación de la frase"),
        TINTA(X, 3.4, 3.0, 1.4, "mancha", "rojo", t2 - .1, tCam - .1, semilla=6, crece=.35), TINTA(X, 4.75, 2.1, 1.2, "aro", "oro", tEnc, g1 + 5, crece=.5, late=[[tAmo, 0], [tAmo + .2, 1]]),
        TINTA(X, *F0, 1.5, "aro", "#9fc8ff", tOir - .3, tPes + .2, crece=.6, grosor=.06, op=.7),
        dict(tipo="tajos", items=[dict(t=tArm + .40, u=Q(X, 3.7, 2.8)[0], v=Q(X, 3.7, 2.8)[1], dy=SUELO(3.7, 2.8) + 1.2, giro=30, r=1.3, color="#ff7a5c"), dict(t=tAmo - .08, u=Q(X, 5.35, 1.35)[0], v=Q(X, 5.35, 1.35)[1], dy=SUELO(5.35, 1.35) + 1.45, giro=200, r=1.3, color="#ffd46a")]),
        LT("CORRER Y ARMADURA: TE OYE", "mision", "sacude", *Q(X, 3.4, 5.2), .3, tCor - .1, tCam - .3, 54, color="#ff7a5c"), LT("CAMINAR: NI SE ENTERA", "mision", "sube", *Q(X, 5.3, 5.0), .2, tCam, tEnc - .1, 54, color="#ffd46a", vuelve="la respuesta de la frase"), LT("AMORTIGUAR", "mision", "nace", *Q(X, 5.3, 4.5), .2, tEnc, g1 + 5, 62, color="#ffd46a", vuelve="el encantamiento, con su nombre")]
    c_ = COREO(X)
    cam = [c_(g0, 2, 1, dist=38, incl=52, giro=-20), c_(tOir, 3.6, 2.3, sobre=1.2, dist=12.4, incl=30, giro=-19), c_(tCor, 3.3, 2.4, sobre=1.4, dist=11.6, incl=36, giro=-11), c_(tArm + .3, 3.6, 2.5, sobre=1.5, dist=9.4, incl=30, giro=-4), c_(tCam + .2, 3.3, 2.6, sobre=1.4, dist=11.2, incl=35, giro=4), c_(tAmo, 4.6, 1.9, sobre=1.5, dist=8.6, incl=28, giro=12), c_(g1, 4.7, 1.8, sobre=1.4, dist=9.2, incl=31, giro=16)]
    SFX["at_p7"] = []
    toma("at_p7", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .7, 3], [g1, 3]], focoRango=.26, fondo="#151a20", sol=[-30, 42, 24], noche=[[g0, .2], [g1, .35]],
         estrella="«lo que te delata es correr» → tus pasos dejan ondas en el piso: rojas y enormes corriendo, de oro y chiquitas caminando → ondas_paso (capa nueva) → principio 2")


# ======================================================================= at_p5 · el centurión (sala REAL de Mzinchaleft, con su andamio)
# ★ EL HUECO: el chorro barre todo el salón en rojo y entre sus piernas queda un círculo de oro donde no llega nada.
def at_p5():
    a = "p5_2"; g0 = F(a) - .1; g1 = E(a) + .3
    tCon, tPeg, tToc, tPie, tBaj, tBra, tAga, tCab, tRod, tNoE, tEnc = W(a, "contrario"), W(a, "pegate"), W(a, "tocarle"), W(a, "piernas"), W(a, "bajar"), W(a, "brazos"), W(a, "agachar"), W(a, "cabeza"), W(a, "rodeas"), W(a, "no", 2), W(a, "encuentra")
    X = U("mzinchaleft"); DZ[0] = .22; PIS[0] = pisos.H("mzinchaleft"); losa, pol = ISLA(X[0], X[1], 11.4, g0 + .02, g1 + 9, brillo="#ffcf7a", sem=12, ex=1.2)
    C0 = (-.6, .2); FA = (5.2, 1.6); JU = (.42, 1.25)
    vu = [(G(float(tRod) - .15 + (float(tEnc) + .05 - float(tRod) + .15) * i / 8), C0[0] + 1.62 * math.cos(math.radians(51 + 134 * i / 8)), C0[1] + 1.35 * math.sin(math.radians(51 + 134 * i / 8))) for i in range(9)]
    yo = [(g0, *FA), (tPeg - .1, FA[0] + .3, FA[1] + .05), (tToc + .1, *JU), (tRod - .2, JU[0] + .01, JU[1])] + vu[1:] + [(g1 + 1, vu[-1][1] + .001, vu[-1][2])]
    G0_ = 90 + math.degrees(math.atan2(FA[0] - C0[0], FA[1] - C0[1])) - 180                       # giro del vapor: 0 = +x, 90 = al fondo
    va = [[g0, -14], [tPeg, -14], [tToc, 8], [tCab - .5, -20], [tCab + .5, -34], [tRod + .2, -20], [tEnc, 30], [g1 + 1, 40]]
    def cara(t, g):   # rumbo del modelo desde el giro del vapor
        x, z = math.cos(math.radians(g)), -math.sin(math.radians(g)); return [t, round(math.degrees(math.atan2(x, z)) + 180, 2)]
    boca = [[t, *Q(X, C0[0] + 1.05 * math.cos(math.radians(g)), C0[1] - 1.05 * math.sin(math.radians(g))), round(SUELO(*C0) + 3.25, 3)] for t, g in va]
    fz = [[g0 + .3, 0], [g0 + .5, .7], [tPeg + .55, .7], [tPeg + .9, 0], [tAga - .35, 0], [tAga - .1, 1], [tCab + .75, 1], [tCab + 1.05, 0]]
    GO = [tPie, tBra + .1, tNoE, tEnc + .1]
    capas = [PAPEL(gris=.2), losa, SALA("mzinchaleft", X, g0 + .05, g1 + 9),
        polvo(g0 + .1, .9, poligono=pol, n=70, trozos=16, tam=1.4, vel=1.2, sube=1.0, semilla=5),
        ACT("centurion", X, C0, g0 + .2, g1 + 9, [[g0, "vapor", 1, True], [tPeg + .9, "tajo", .9, False], [tBaj - .1, "corte", .85, False], [tBra + .35, "inhala", 1, False], [tAga - .15, "vapor", 1, True], [tRod - .1, "busca", 1, True]], encara=[cara(t, g) for t, g in va], golpes=GO, golpeColor="#ffd46a", realceTex=.45, mancha=2.8),
        dict(tipo="vapor", de=boca, giro=va, largo=7.4, abre=34, cae=2.0, fuerza=fz, t0=g0 + .3, estrella="«no puede agachar la cabeza» → el chorro barre el salón entero y pasa por encima: entre sus piernas queda un círculo de oro donde no llega nada → vapor + tinta (capas nuevas) → principio 2"),
        TINTA(X, *C0, 7.2, "sector", "rojo", g0 + .5, tRod + .4, barre=va, abreK=[[g0, 40]], crece=.45, op=.8),
        TINTA(X, *C0, 2.15, "aro", "oro", tPeg - .1, g1 + 5, crece=.5, grosor=.15, late=[[tPie - .1, 0], [tPie + .1, 1], [tCab, .4], [tEnc, 1]]),
        ACT("tu", X, yo, g0 + .3, g1 + 9, [[g0, "bloquea", 1.2, True], [tCon - .2, "golpeado", 1, False], [tPeg - .1, "corre", 1, True], [tToc + .05, "bloquea", 1, True], [tPie - .42, "tajo", 1.3, False], [tPie + .6, "bloquea", 1.2, True], [tBra - .3, "reves", 1.3, False], [tBra + .7, "bloquea", 1.2, True], [tRod - .15, "corre", .8, True], [tNoE - .4, "tajo", 1.3, False], [tEnc - .35, "poder", 1.3, False], [tEnc + .85, "bloquea", 1.1, True]], mira=[(g0, C0), (tPeg - .1, "ruta"), (tToc, C0), (tRod - .1, "ruta"), (tNoE - .45, C0), (tNoE + .35, "ruta"), (tEnc - .35, C0)], golpes=[tCon - .1], golpeColor="#ff9a6a", vuelve=YO),
        dict(tipo="tajos", items=[dict(t=q - .08, u=Q(X, *[_en(yo, q)[i] * .55 + C0[i] * .45 for i in (0, 1)])[0], v=Q(X, *[_en(yo, q)[i] * .55 + C0[i] * .45 for i in (0, 1)])[1], dy=DZ[0] + .95, giro=[200, 20, 160, 100, 80][i], r=1.25, color="#ffd46a") for i, q in enumerate(GO)]),
        dict(tipo="barra", camina=EN_P(X, C0, 4.95), A=3.6, t0=tToc, t1=g1 + 5, texto="CENTURIÓN ENANO", vida=[z for i, t in enumerate(GO) for z in ([t, 1 - .13 * i], [t + .15, 1 - .13 * (i + 1)])], tiembla=GO),
        LT("AQUÍ QUEMA", "piedra", "cae", *Q(X, 4.6, 4.9), .3, g0 + .8, tToc, 54, color="#ff7a5c"), LT("AQUÍ, NADA", "piedra", "sube", *Q(X, -3.9, 3.9), .1, tPie, tRod + .3, 54, color="#ffd46a", vuelve="la respuesta del piso")]
    c_ = COREO(X)
    cam = [c_(g0, 0, 0, dist=38, incl=52, giro=18), c_(tCon, 2.4, .9, sobre=2.0, dist=14.0, incl=30, giro=16), c_(tToc, 1.0, .6, sobre=2.4, dist=12.4, incl=28, giro=9), c_(tBaj, .2, .5, sobre=2.5, dist=10.6, incl=26, giro=2), c_(tCab, .8, .5, sobre=2.4, dist=12.4, incl=29, giro=-7), c_(tRod + .3, -.3, .4, sobre=2.4, dist=11.2, incl=33, giro=-14), c_(g1, -.5, .4, sobre=2.4, dist=11.0, incl=37, giro=-22)]
    SFX["at_p5"] = []
    toma("at_p5", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .7, 3], [g1, 3]], focoRango=.26, fondo="#1b1a17", sol=[-32, 42, 24],
         estrella="«no puede agachar la cabeza» → el chorro barre en rojo todo el salón y entre sus piernas queda un círculo de oro → vapor (capa nueva) → principio 2")
for _n_, _f in list(globals().items()):
    if _n_.startswith("at_") and callable(_f): TOMAS[_n_] = _f

NUBES = lambda op=.4: (lambda a, b: [dict(tipo="nubes_mapa", dy=9, op=op, velocidad=.5)])


def parejas_repetidas():
    usos = {}
    for n in LISTA:
        for c in json.load(open(os.path.join(AQUI, "tomas", n + ".json"), encoding="utf-8"))["capas"]:
            if c.get("tipo") == "letrero": usos.setdefault((c["estilo"], c["entrada"]), set()).add(n)
    for p, q in usos.items():
        if len(q) > 1: print("  LETRERO REPETIDO", p, sorted(q))


LARGOS = {"piedra_sube", "flauta", "ventisca", "marea", "cuerda", "cuero", "remo", "chapuzon", "latido", "aviso", "tension", "fuego_carga", "rayo_carga", "fallo"}   # estos EMPIEZAN en t; los demás ponen su golpe en t


def esc_sfx(n):
    """salida/<n>_sfx.json: [{t (s LOCAL en que se dispara el archivo), sonido (ruta), volumen}]; lo que cae dentro de un clip real se quita"""
    f = os.path.join(AQUI, "sfx", "picos.json"); P = json.load(open(f)) if os.path.exists(f) else {}; g0, g1 = LISTA[n]; L = []
    for t, s, v in sorted(SFX.get(n, []), key=lambda q: float(q[0])):
        if any(float(a) - .1 < float(t) < float(b) - .1 for a, b, _ in VENTANAS.get(n, [])): continue
        x = float(t) - g0 - (0 if s in LARGOS else P.get(s, 0))
        L.append(dict(t=round(max(0, x), 3), sonido=f"videos/tes_enemigos_mal/atlas/sfx/listo/{s}.wav", volumen=v))
    os.makedirs(os.path.join(AQUI, "salida"), exist_ok=True)
    json.dump(L, open(os.path.join(AQUI, "salida", n + "_sfx.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def main():
    ped = sys.argv[1:] or list(TOMAS)
    pl = os.path.join(AQUI, "tomas", "_lista.json"); pv = os.path.join(AQUI, "tomas", "_ventanas.json")
    vl = json.load(open(pl, encoding="utf-8")) if os.path.exists(pl) else {}
    vv = json.load(open(pv, encoding="utf-8")) if os.path.exists(pv) else {}
    for n in ped:
        TOMAS[n]()
        print(f"  {n:10s} {LISTA[n][0]:7.2f}-{LISTA[n][1]:7.2f}  {LISTA[n][1] - LISTA[n][0]:5.2f} s  clips {[[round(float(a), 2), round(float(b), 2)] for a, b, _ in VENTANAS.get(n, [])]}")
    vl.update(LISTA); vl = {k: v for k, v in sorted(vl.items(), key=lambda q: q[1][0]) if k in TOMAS}
    vv.update({n: [[round(float(a), 3), round(float(b), 3), k] for a, b, k in VENTANAS.get(n, [])] for n in ped}); vv = {k: v for k, v in vv.items() if k in TOMAS and v}
    json.dump(vl, open(pl, "w", encoding="utf-8"), indent=1); json.dump(vv, open(pv, "w", encoding="utf-8"), indent=1)
    json.dump([dict(id=k, de=v[0], a=v[1], mp4=f"videos/tes_enemigos_mal/atlas/salida/{k}.mp4") for k, v in vl.items()], open(os.path.join(AQUI, "_lista.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    import sfx_auto; [sfx_auto.pista(n) for n in ped]      # sonidos originales sacados de las capas
    LISTA.update(vl); parejas_repetidas()
    t = sum(b - a for a, b in vl.values()); q = sum(b - a for l in vv.values() for a, b, _ in l); T = TL.get("total") or max(E(k) for k in FRASES)
    ini = sum(max(0, min(b, .35 * T) - a) for a, b in vl.values())
    print(f"  tomas {t:.1f} s − clips {q:.1f} = {t - q:.1f} s a la vista = {100 * (t - q) / T:.1f} % de {T:.0f} s · en el primer 35 %: {100 * ini / t:.0f} % · fin {max(b for _, b in vl.values()) / T * 100:.0f} %")


if __name__ == "__main__":
    main()
