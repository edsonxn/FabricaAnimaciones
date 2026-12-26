# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de tes_seguidores_nunca (25-dic-2026, Gavilán): «15 SEGUIDORES de Skyrim que NUNCA debes llevar contigo».
Idea: LAS DOS HUELLAS (tú = oro, tu seguidor = hueso, rojo = el defecto). Formas nuevas en capas_seguidor.js. Tiempos GLOBALES anclados a la voz:
todo segundo que sale de W/F/E es un `G` (float marcado) y `toma` pasa a local cualquier `G`, esté donde esté.
  PYTHONUTF8=1 python videos/tes_seguidores_nunca/atlas/tomas.py [toma …]"""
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
IMG = "/videos/tes_seguidores_nunca/atlas/img"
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
    EX.setdefault("sol", [-40, 70, -30]); EX.setdefault("dofSano", True); EX.setdefault("modulos", ["/videos/tes_seguidores_nunca/atlas/capas_seguidor.js"]); EX.setdefault("ambientacion", True)
    mejora(nombre, g0, g1, capas, camara, EX, None)
    capas.append(dict(tipo="sin_punto", solidos=True) if nombre == "at_p15" else dict(tipo="sin_punto"))
    if nombre not in ("at_gancho", "at_p13a"): capas.insert(1, dict(tipo="mas_papel", textura="/videos/tes_seguidores_nunca/atlas/img/mas_papel.png"))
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
    R = f"/videos/tes_seguidores_nunca/atlas/diorama/{nombre}"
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


def Q(X, x, z):
    """punto a x, z unidades del motor desde X"""
    return [round(X[0] + x / 100, 5), round(X[1] + z / 75, 5)]


def CAM(X, *ks):
    """recorrido de una ficha: (t, x, z) en unidades desde X → [[t, u, v]…]"""
    return [[t, *Q(X, x, z)] for t, x, z in ks]


def LT(texto, estilo, entrada, u, v, dy, t0, t1, px=50, **k):
    if estilo in ("piedra", "mision"): k.setdefault("legible", True); px = round(px * 1.12)      # §R72: placa opaca y letra blanca
    return dict(tipo="letrero", texto=texto, estilo=estilo, entrada=entrada, u=round(u, 4), v=round(v, 4), dy=dy, t0=t0, t1=t1, px=px, **k)


def ISLA(u, v, r, t0, t1, brillo="#e2b54a", alto=.8, sem=1, ex=1.0, n=64):
    """solo el lugar brota: losa de contorno irregular (isla de papel con acantilado) que sube en t0 y baja en t1 (§R73). ex = más ancha que honda."""
    f = [(2, .10, sem * 1.7), (3, .07, sem * 2.9 + 1), (5, .035, sem * 4.1)]
    R = lambda a: r * (1 + sum(k * math.sin(m * a + p) for m, k, p in f))
    pol = [[round(u + ex * R(a) * math.cos(a) / 100, 5), round(v + R(a) * math.sin(a) / 75, 5)] for a in [i * 2 * math.pi / n for i in range(n)]]
    return dict(tipo="losa", poligono=pol, tinteK=.03, grosor=1.0, elev=[[t0, 0], [t0 + .8, alto], [t1 - .5, alto], [t1, 0]], sale=[[t0, 0], [t0 + .3, 1], [t1 - .1, 1], [t1, 0]],
                op=[[t0, 0], [t0 + .1, 1], [t1 - .1, 1], [t1, 0]], brillo=brillo, brilloAncho=2.2, canto="#2b2116", centro=[u, v]), pol


def MONTE(pol, t0, huecos, n=26, mods=None, alto=.62, semilla=5, rocas=4, op=None):
    """matorral, árboles y piedras del juego en la losa, con huecos donde pasa la acción"""
    c = dict(tipo="arboles", poligono=pol, huecos=[_disco(*h) for h in huecos], crecer=[t0, t0 + .9])
    if op: c["op"] = op
    return [dict(c, n=n, modelos=mods or [MATORRAL[1], MATORRAL[3], MATORRAL[0]], alto=alto, semilla=semilla), dict(c, n=rocas, modelos=ROCAS, alto=.36, semilla=semilla + 40)]


def UT(X, t0, t1, *cosas):
    """utilería de Skyrim apoyada: (modelo, x, z, ancho, giro[, extras]) con x, z en unidades desde X; entra escalonada"""
    return [M3(c[0], *Q(X, c[1], c[2]), t0 + .09 * i, t1, **{k: v for k, v in {**dict(ancho=c[3], giro=c[4], posa="utilería apoyada", mancha=c[3] * .7), **(c[5] if len(c) > 5 else {})}.items() if v is not None}) for i, c in enumerate(cosas)]


MATORRAL = [MT + n + ".glb" for n in ("matorral", "arbusto_amarillo", "arbusto_tundra", "arbusto_seco")]
PINOS = [MT + "pino05.glb", MT + "pino03.glb"]
ALAMOS = [MT + "aspen01.glb", MT + "aspen03.glb"]
ROCAS = [MT + "roca_l01.glb", MT + "roca_l03.glb", MT + "rocas_l01.glb"]
CARA = lambda s: f"{IMG}/{s}_cara.png"
YO = "tú: la ficha de oro es el espectador y camina en todas las tomas a propósito (idea «las dos huellas»)"


def escalon(cam, pol, h=1.92, d=.22):
    """dy que suaviza el borde de la losa cuando una ficha sale o vuelve a subir (si no, cae de golpe en un cuadro)"""
    def dentro(u, v):
        c = False
        for (x0, y0), (x1, y1) in zip(pol, pol[1:] + pol[:1]):
            if (y0 > v) != (y1 > v) and u < (x1 - x0) * (v - y0) / (y1 - y0) + x0: c = not c
        return c
    out = [[cam[0][0], 0]]; prev = None
    for a, b in zip(cam, cam[1:]):
        for i in range(241):
            t = mezcla(a[0], b[0], i / 240); f = i / 240; x = dentro(a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f)
            if prev is not None and x != prev: out += [[t - .012, 0], [t, h], [t + d, 0]] if prev else [[t - d, 0], [t - .012, h], [t, 0]]
            prev = x
    return out


def TU(cam, t0, t1, **k):
    d = dict(tipo="huella_ficha", gltf=MT + "heroe.glb", color="oro", A=2.0, altoG=1.32, frente=180, camina=cam, t0=t0, t1=t1, nombre="TÚ", placa=.62, clip=[[t0, "tajo", 0]], pies=[0, 1.5], vuelve=YO)
    d.update(k); return d


def SEG(slug, nombre, tope, cam, t0, t1, **k):
    d = dict(tipo="huella_ficha", imagen=CARA(slug), color="hueso", A=2.4, nombre=nombre, sub=f"TOPE {tope}" if tope else None, dorso=tope, camina=cam, t0=t0, t1=t1)
    d.update(k); return d


# ======================================================================= at_gancho · intro_3-4
# «Vamos a buscarlos uno por uno, por todo el mapa: de las posadas de Soledad a las cenizas de Solstheim. Y de cada uno te enseño el nivel exacto
#  en el que deja de crecer. / Quédate hasta el número uno, porque es la favorita de casi todos. Y seguramente la llevas detrás ahora mismo.»
# ★ LAS DOS HUELLAS: tú cruzas el mapa dejando pisadas de oro y detrás va un seguidor sin cara cuyo rastro de hueso se corta una y otra vez; al paso
# de los dos se levantan las 15 monedas en su sitio; «nivel exacto» → las monedas GIRAN en cascada y enseñan su tope. «detrás ahora mismo» → la n.º 1, negra, cae a tu espalda.
QUINCE = [(15, "golldir", 30, .675, .560), (14, "belrand", 40, .345, .185), (13, "sven", 20, .5325, .665), (12, "kharjo", 30, .515, .235), (11, "stenvar", 40, .800, .435), (10, "annekke", 30, .768, .615),
          (9, "talvas", 25, .968, .190), (8, "illia", 40, .836, .860), (7, "vigilancia", 50, .172, .435), (6, "eola", 30, .085, .528), (5, None, None, .905, .755), (4, None, None, .860, .118),
          (3, None, None, .570, .165), (2, None, None, .620, .235), (1, None, None, .480, .350)]


def at_gancho():
    k3, k4 = "intro_3", "intro_4"
    g0, g1 = F(k3) - .15, E(k4) + .35
    tVam, tUno, tMap, tPos, tSld, tCen, tSol, tCada, tNiv, tDeja = (W(k3, p) for p in ("vamos", "uno", "mapa", "posadas", "soledad", "cenizas", "solstheim", "cada", "nivel", "deja"))
    tQ, tNum, tFav, tSeg, tDet, tAho = W(k4, "quedate"), W(k4, "numero"), W(k4, "favorita"), W(k4, "seguramente"), W(k4, "detras"), W(k4, "ahora")
    VEN = [E(k3) + .35, F(k4) + 1.5]
    fin = [.655, .425]
    ruta = [[g0, .318, .232], [tUno, .300, .262], [tMap, .285, .300], [mezcla(tMap, tCen, .27), .330, .420], [mezcla(tMap, tCen, .53), .480, .490], [mezcla(tMap, tCen, .78), .640, .440], [tCen + .2, .775, .400], [tSol + .1, .862, .262], [tSol + .6, .900, .232], [VEN[0], .900, .232]]
    tras = lambda d: [[t + d, u - .042 + .024 * min(1, i / 3), v + .066] for i, (t, u, v) in enumerate(ruta[:5])] + [[tCen - .1, .592, .508]]
    salto = [[VEN[0] + .25, fin[0] - .02, fin[1] - .012], [tSeg, *fin], [g1, *fin]]
    corta = [(VEN[0] - .02, g1 + 9)]
    dio, ter, _ = DIO_CAPAS("solstheim", tCen - .55, tSol + .3, VEN[0] + .1, VEN[0] + .5, [], roca="#4c4a48", cielo=("#54687c", "#cfd2cf"), niebla="#b9c0c4", densidad=.001)
    orden = sorted(QUINCE, key=lambda q: q[3]); monedas = []
    for i, (n, slug, tope, u, v) in enumerate(orden):
        ts = mezcla(tVam + .3, tSol + .3, i / 14); tg = tNiv - .25 + .085 * i
        monedas.append(dict(tipo="huella_ficha", color="hueso" if slug else "negra", A=3.4, imagen=CARA(slug) if slug else "", signo=None if slug else str(n), dorso=tope if tope else "?", camina=[[ts, u, v]], t0=ts, t1=VEN[0] + .3, tam=[[tg - .3, 1], [tg + .5, 1.95]], minF=0,
                            huellas=False, voltea=[[tg, 0], [tg + .55, 180]], inclina=.8, vuelve="los 15 lugares del recorrido: cada moneda es un seguidor distinto"))
    capas = [PAPEL(gris=.12), *dio, *monedas,
        TU(ruta + salto, g0 - .5, g1 + 1, A=2.4, dy=[[tCen + .2, 0], [tCen + .5, .55], [VEN[0], .55], [VEN[0] + .2, 0]], paso=1.9, corta=corta, quedan=True, mira=None, entra="nada", placa=.8, tamPisada=.62),
        M3("barca", .80, .36, tCen + .25, VEN[0] + .2, ancho=9.0, frente=0, camina=[[t, u, v] for t, u, v in ruta[6:9]], mancha=5, entra="escala", posa="navega", vuelve="la barca de Solstheim: sale otra vez con Talvas"),
        dict(tipo="huella_ficha", color="hueso", A=2.7, imagen="", signo="?", nombre="TU SEGUIDOR", placa=.8, camina=tras(.35), t0=g0 - .2, t1=VEN[0] + .2, paso=1.9, quedan=True, entra="nada", tamPisada=.62, corta=[(tMap + .55, tMap + .95), (tSld + .1, tSld + .45), (tCen - .1, tCen + 9)], rojo=[[tCen - .35, 0], [tCen, 1]],
             estrella="«vamos a buscarlos uno por uno, por todo el mapa» → las dos huellas: tus pisadas de oro cruzan Skyrim y las del seguidor, color hueso, se cortan una y otra vez → ficha (capa nueva) → principio 2"),
        LT("SOLEDAD", "cartel", "clavo", .345, .262, .5, tSld - .35, tCen + .3, 54),
        LT("SOLSTHEIM", "pergamino", "desenrolla", .905, .315, .6, tSol - .1, tCada + .3, 56),
        LT("EL NIVEL EN QUE DEJAN DE CRECER", "placa", "sube", .47, .84, .4, tNiv + .3, VEN[0], 62),
        dict(tipo="huella_ficha", color="negra", A=3.0, imagen="", signo="1", nombre="N.º 1", sub="¿QUIÉN ES?", subColor="#ffd46a", camina=[[tDet - .35, *Q(fin, 5.2, -.6)], [tDet + .2, *Q(fin, 2.5, -2.3)], [g1, *Q(fin, 2.5, -2.3)]], dy=[[tDet - .35, 0], [tDet - .08, 1.0], [tDet + .2, 0]], t0=VEN[1] - .4, t1=g1 + 1, entra="cae", huellas=False, brinco=0, rojo=[[tDet, 0], [tAho, 1]], placaArriba=True, placa=.7, placaDy=.1,
             vuelve="la número uno: la que llevas detrás"),
        dict(tipo="arboles", poligono=_disco(fin[0] + .02, fin[1] - .035, 12.5), huecos=[_disco(fin[0] + .015, fin[1] + .02, 7.5), _disco(fin[0], fin[1] + .19, 9)], n=44, modelos=PINOS, alto=3.2, semilla=21, crecer=[VEN[0] + .2, VEN[0] + 1.0]),
        polvo(tDet + .15, .9, poligono=_disco(*Q(fin, 2.5, -2.3), 2.2), n=30, trozos=8, tam=1.0, vel=1.1, sube=.9, semilla=5),
        LT("LA FAVORITA DE CASI TODOS", "tinta", "barrido", *Q(fin, 5.4, 2.0), .1, tFav - .1, tDet - .3, 46)]
    cam = [dict(t=g0, u=.312, v=.262, sobre=1, dist=25, incl=42, giro=-22), dict(t=tUno, u=.306, v=.275, sobre=1, dist=27, incl=44, giro=-18), dict(t=tMap, u=.40, v=.320, dist=42, incl=51, giro=-10),
           dict(t=tSld - .2, u=.60, v=.335, dist=66, incl=57, giro=0), dict(t=tCen + .2, u=.635, v=.325, dist=66, incl=57, giro=3), dict(t=tSol + .6, u=.82, v=.235, sobre=1, dist=38, incl=48, giro=12), dict(t=tCada + .5, u=.80, v=.26, dist=40, incl=48, giro=10),
           dict(t=tNiv + .3, u=.525, v=.50, dist=103, incl=62, giro=0), dict(t=VEN[0], u=.525, v=.502, dist=102, incl=61, giro=-2),
           dict(t=VEN[1] - .3, u=fin[0] + .026, v=fin[1] - .008, sobre=1.4, dist=17, incl=28, giro=14), dict(t=tSeg, u=fin[0] + .026, v=fin[1] - .010, sobre=1.5, dist=15, incl=28, giro=6), dict(t=tDet + .1, u=fin[0] + .014, v=fin[1] - .012, sobre=2.5, dist=15.2, incl=27, giro=-1), dict(t=g1, u=fin[0] + .013, v=fin[1] - .012, sobre=2.2, dist=15.0, incl=26, giro=-8)]
    VENTANAS["at_gancho"] = [VEN + [k4]]
    SFX["at_gancho"] = [(g0 + .3 + .42 * i, "paso_" + "ab"[i % 2], .16) for i in range(7)] + [(tCen - .5, "piedra_sube", .16), (tCen + .1, "remo", .24), (tNiv - .15, "monedas", .16), (tNiv + .5, "oro", .2), (tNiv + .95, "monedas_b", .16), (tDet + .12, "golpe", .34), (tAho, "latido", .3)]
    toma("at_gancho", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .9, 3], [g1, 3]], focoRango=.26, fondo="#1f2a30", sol=[-46, 40, 24],
         estrella="«uno por uno, por todo el mapa» → tus pisadas de oro y las de hueso que se cortan; las 15 monedas giran y enseñan su tope → ficha (capa nueva) → principio 2")


# ======================================================================= at_p15 · Golldir
# «Lo encuentras en la Tumba de Hillgrund. Le ayudas a vengar a su tía, y se ofrece a acompañarte. / El problema: puede quedarse agachado, y ya no se
#  levanta. Ni agachándote tú, ni terminando su misión.»
# La ladera real de Hillgrund con su tumba; ★ el OJO DE SIGILO del HUD: el tuyo se abre y se va cuando te levantas; el de Golldir se queda cerrado encima de él, agachado, para siempre.
def at_p15():
    a, b = "p15_1", "p15_2"; g0 = F(a) - .1; g1 = min(E(b) + .3, g0 + 14.9)      # < 15 s seguidos sin clip
    tTum, tHil, tVen, tTia, tOfr, tAco = W(a, "tumba"), W(a, "hillgrund"), W(a, "vengar"), W(a, "tia"), W(a, "ofrece"), W(a, "acompanarte")
    tPro, tAga, tLev, tNi, tTu, tNi2, tMis = W(b, "problema"), W(b, "agachado"), W(b, "levanta"), W(b, "ni"), W(b, "tu"), W(b, "ni", 1), W(b, "mision")
    X = [.675, .560]; losa, pol = ISLA(X[0], X[1], 9.2, g0 + .05, g1 - .7, brillo="#cfd8e6", alto=.8, sem=13, ex=1.4)
    H_, G1 = Q(X, -3.2, .6), Q(X, -1.6, 2.6)
    gol = [[tVen - .2, *H_], [tOfr, *H_], [tAga - .2, *G1], [g1, *G1]]
    yo = [[g0 + .7, *Q(X, 6.6, 1.4)], [tVen - .1, *Q(X, 1.6, 1.8)], [tOfr, *Q(X, 1.6, 1.8)], [tAga - .2, *Q(X, 3.6, 2.8)], [g1, *Q(X, 3.6, 2.8)]]
    capas = [PAPEL(gris=.2), losa, *MONTE(pol, g0 + .3, [(*Q(X, x, z), 3.0) for x, z in ((-3, 1), (0, 2), (3, 3), (6, 4), (-1, 5), (3, 6), (9, 4))], n=18, semilla=31, rocas=9, op=[[g1 - 1.0, 1], [g1 - .7, 0]]),
        dict(tipo="arboles", poligono=_disco(*Q(X, 1.5, -5.6), 5.0), huecos=[_disco(*Q(X, -4.5, -4.0), 4.8)], n=16, modelos=PINOS, alto=3.4, semilla=6, crecer=[g0 + .4, g0 + 1.3], op=[[g1 - 1.0, 1], [g1 - .7, 0]]),
        polvo(g0 + .1, .9, poligono=pol, n=60, trozos=14, tam=1.3, vel=1.2, sube=1.0, semilla=81),
        M3("rocas_l01", *Q(X, -4.2, -5.2), g0 + .25, g1 - .7, ancho=8.4, giro=10, realceTex=.8, mancha=6),
        *[M3("piedra_circulo", *Q(X, x, z), g0 + .4 + .07 * n, g1 - .7, ancho=w, giro=gi, realceTex=.8, mancha=1.2, vuelve="el círculo de piedras de la tumba") for n, (x, z, w, gi) in enumerate(((-7.6, -2.4, 1.5, 24), (-5.7, -1.9, 1.6, 8), (-2.4, -1.9, 1.6, -8), (-.6, -2.6, 1.5, -22)))],
        M3("sarcofago", *Q(X, -4.1, -1.7), g0 + .5, g1 - .7, ancho=2.6, giro=0, realceTex=.8, mancha=2),
        LT("TUMBA DE HILLGRUND", "piedra", "sube", *Q(X, -2.6, 5.4), .4, tTum - .1, tVen - .2, 50),
        M3("ataud", *Q(X, -6.6, 1.2), tVen - .3, g1 - .7, ancho=2.6, giro=60, mancha=2.2, realceTex=.9, posa="el ataúd de su tía"),
        dict(tipo="luz", u=Q(X, -6.6, 1.2)[0], v=Q(X, 0, 1.4)[1], dy=1.6, color="#7fd0ff", intensidad=[[tVen, 0], [tTia, 26], [tOfr, 8], [tPro, 0]], dist=6, decae=1.6),
        SEG("golldir", "GOLLDIR", 30, gol, tVen - .2, g1 + 1, A=2.5, huellas=False, agacha=[[tAga - .1, 0], [tAga + .25, 1]], rojo=[[tLev - .2, 0], [tLev + .2, 1]]),
        TU(yo, g0 + .7, g1 + 1, A=2.2, agacha=[[tNi, 0], [tNi + .3, 1], [tTu + .25, 1], [tTu + .6, 0]], mira=[[g0, -40], [tVen, -40], [tAga, 0], [g1, 0]]),
        dict(tipo="ojo_sigilo", camina=gol, dy=[[tAga, 3.6], [tAga + .3, 2.9]], A=2.9, abre=[[tAga, 1], [tAga + .3, .12]], t0=tAga, t1=g1 + 1, rojo=[[tLev, 0], [tLev + .1, 1]],
             estrella="«puede quedarse agachado, y ya no se levanta» → el ojo de sigilo del juego se cierra sobre él y ahí se queda; el tuyo se abre y desaparece al levantarte → ojo_sigilo (capa nueva) → principio 2"),
        dict(tipo="ojo_sigilo", camina=yo, dy=[[tNi, 4.2], [tNi + .3, 3.4], [tTu + .25, 3.4], [tTu + .6, 4.3]], A=2.5, abre=[[tNi, 1], [tNi + .3, .12], [tTu + .2, .12], [tTu + .5, 1]], t0=tNi, t1=tNi2 + .4, color="#ffd873", vuelve="tu ojo contra el suyo: es la comparación"),
        LT("MISIÓN TERMINADA", "mision", "escribe", *Q(X, 3.6, 7.0), .1, tNi2 + .1, g1 + 1, 48)]
    c = lambda t, x, z, **q: dict(t=t, u=Q(X, x, z)[0], v=Q(X, x, z)[1], **q)
    cam = [c(g0, 0, 0, dist=38, incl=56, giro=22), c(tHil, -1.4, -1.2, sobre=1.8, dist=21, incl=33, giro=17), c(tTia, -1.6, -.2, sobre=1.7, dist=18, incl=29, giro=10), c(tPro, .2, 1.0, sobre=1.7, dist=18.5, incl=27, giro=3),
           c(tLev, .4, 1.8, sobre=1.9, dist=15.5, incl=25, giro=-5), c(tTu, 1.0, 2.2, sobre=2.0, dist=16, incl=26, giro=-9), c(g1, .6, 2.4, sobre=1.6, dist=14.5, incl=30, giro=-13)]
    SFX["at_p15"] = [(g0 + .1, "piedra_sube", .2), (tVen - .2, "rastrillo", .12), (tAga + .1, "ojo", .22), (tLev, "fallo", .3), (tNi + .15, "ojo", .16), (tTu + .4, "cuero", .16), (tNi2 + .1, "aviso", .3)]
    toma("at_p15", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.24, fondo="#23292c", sol=[-34, 34, 26],
         estrella="«puede quedarse agachado, y ya no se levanta» → el ojo de sigilo cerrado encima de Golldir y el tuyo que se abre → ojo_sigilo (capa nueva) → principio 2")


# ======================================================================= at_p14 · Belrand
# «Está en El Skeever Travieso, en Soledad, y se anuncia como dos por uno: espada y hechizo. Quinientas monedas. / Su mejor habilidad es Destrucción. Hasta
#  tiene una ventaja de hielo. Y no conoce ni un hechizo de Destrucción. Cero.»
# La posada real; ★ un LETRERO DE TABERNA «2 × 1» colgado de cadenas; tres orbes (fuego, hielo, rayo) que tosen y se apagan; «Cero» → el letrero se parte.
def at_p14():
    a, b = "p14_1", "p14_2"; g0, g1 = F(a) - .1, E(b) + .35
    tSke, tSol, tAnu, tDos, tEsp, tHec, tQui = W(a, "skeever"), W(a, "soledad"), W(a, "anuncia"), W(a, "dos"), W(a, "espada"), W(a, "hechizo"), W(a, "quinientas")
    tMej, tDes, tVen, tHie, tNo, tNi, tDes2, tCero = W(b, "mejor"), W(b, "destruccion"), W(b, "ventaja"), W(b, "hielo"), W(b, "no"), W(b, "ni"), W(b, "destruccion", 1), W(b, "cero")
    VEN = [E(a) - .15, F(b) + 1.35]
    X = [.352, .222]; losa, pol = ISLA(X[0], X[1], 7.4, g0 + .05, g1 + 2, brillo="#ffd9a0", alto=.8, sem=2, ex=1.25)
    B_, Y_ = Q(X, -.8, 2.0), Q(X, -6.6, 2.4); K_ = Q(X, 5.0, -.6)
    capas = [PAPEL(gris=.2), losa, *MONTE(pol, g0 + .3, [(X[0], X[1], 6.0), (*Q(X, 3, 5), 3)], n=16, semilla=4),
        polvo(g0 + .1, .9, poligono=pol, n=60, trozos=14, tam=1.3, vel=1.2, sube=1.0, semilla=8),
        M3("skeever", *Q(X, -5.0, -2.6), g0 + .25, g1 + 1, ancho=6.4, giro=0, realce=True, mancha=5),
        LT("EL SKEEVER TRAVIESO · SOLEDAD", "cartel", "rebote", *Q(X, -3.4, 5.4), .4, tSke - .15, tAnu - .3, 50),
        dict(tipo="cartel_2x1", u=K_[0], v=K_[1], dy=4.6, A=4.9, arriba="2 × 1", izq="ESPADA", der="HECHIZO", t0=tAnu - .1, t1=g1 + 1, rompe=tCero - .05, giro=[[tAnu, -14], [g1, 4]],
             estrella="«se anuncia como dos por uno: espada y hechizo… Cero» → letrero de taberna 2 × 1 colgado de cadenas que se parte por la mitad del hechizo → cartel_2x1 (capa nueva) → principio 2"),
        SEG("belrand", "BELRAND", 40, [[tAnu - .3, *B_], [tNi, *B_], [g1, *B_]], tAnu - .3, g1 + 1, A=2.5, entra="cae", rojo=[[tCero, 0], [tCero + .2, 1]]),
        TU([[tDos, *Q(X, -8.6, 4.4)], [tQui - .4, *Y_], [g1, *Y_]], tDos, g1 + 1, A=2.1),
        M3("bolsa_monedas", *Q(X, -3.7, 3.0), tQui - .25, g1 + 1, ancho=1.5, giro=20, entra="cae", mancha=1.2, posa="las 500 monedas en el suelo"),
        dict(tipo="contador", u=Q(X, -3.7, 3.0)[0], v=Q(X, -3.7, 3.0)[1], dy=1.9, A=1.25, valor=[[tQui - .1, 500]], sub="MONEDAS", t0=tQui - .1, t1=VEN[0] + .2),
        dict(tipo="hechizos_cero", A=1.25, t1=tCero + .5, items=[dict(u=Q(X, -.9, 1.2)[0], v=Q(X, 0, 1.2)[1], dy=4.2, tipo="fuego", t=tDes - .1, apaga=tNo + .1), dict(u=Q(X, .55, 1.2)[0], v=Q(X, 0, 1.2)[1], dy=4.7, tipo="hielo", t=tHie - .7, apaga=tNi + .1), dict(u=Q(X, 2.0, 1.2)[0], v=Q(X, 0, 1.2)[1], dy=4.2, tipo="rayo", t=tHie + .1, apaga=tDes2 - .1)],
             estrella="«no conoce ni un hechizo» → fuego, hielo y rayo intentan encender sobre él y se apagan en humo → hechizos_cero (capa nueva) → principio 2"),
        LT("CERO HECHIZOS", "tinta", "zoom", *Q(X, 5.2, 4.6), .1, tCero - .1, g1 + 1, 54)]
    cam = [dict(t=g0, u=X[0] - .01, v=X[1] - .01, dist=36, incl=56, giro=-20), dict(t=tSol, u=Q(X, -2.6, 0)[0], v=X[1], sobre=2.4, dist=23, incl=36, giro=-13), dict(t=tDos, u=Q(X, 1.2, 0)[0], v=X[1], sobre=2.2, dist=20.5, incl=29, giro=-6),
           dict(t=tQui, u=Q(X, -.6, 0)[0], v=Q(X, 0, .6)[1], sobre=2.0, dist=21, incl=31, giro=0), dict(t=VEN[1], u=Q(X, -1.2, 0)[0], v=X[1], sobre=2.2, dist=20.5, incl=28, giro=5), dict(t=tNi, u=Q(X, -.4, 0)[0], v=X[1], sobre=2.5, dist=20.5, incl=27, giro=10), dict(t=g1, u=Q(X, .8, 0)[0], v=Q(X, 0, .8)[1], sobre=1.7, dist=21, incl=30, giro=13)]
    VENTANAS["at_p14"] = [VEN + [b]]
    SFX["at_p14"] = [(g0 + .1, "piedra_sube", .18), (tAnu + .1, "cuerda", .2), (tQui, "monedas", .3), (tDes, "fuego_carga", .14), (tHie - .55, "hielo", .08), (tHie + .3, "rayo_carga", .18), (tNo + .15, "fallo", .22), (tNi + .15, "fallo", .2), (tCero, "madera", .36), (tCero + .5, "madera_b", .24)]
    toma("at_p14", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.24, sol=[-26, 30, 30],
         estrella="«dos por uno: espada y hechizo… Cero» → letrero de taberna que se parte y tres hechizos que se apagan → cartel_2x1 y hechizos_cero (capas nuevas) → principio 2")


# ======================================================================= at_p13a · Sven y los mojones
# «El bardo de Cauce Boscoso. De todas las personas que te pueden acompañar, solo hay dos con el tope tan bajo: nivel veinte, y ahí se queda.»
# ★ el camino con MOJONES de piedra (10, 20, 30, 40, 50) y toda la compañía marchando; en el 20 Sven se clava y los demás siguen de largo. Cámara: travelín lateral a ras del camino.
def at_p13a():
    k = "p13_1"; g0, g1 = F(k) - .1, E(k) + .35
    tCau, tTod, tPer, tAco, tSolo, tDos, tTop, tNiv, tVei, tQue = W(k, "cauce"), W(k, "todas"), W(k, "personas"), W(k, "acompanar"), W(k, "solo"), W(k, "dos"), W(k, "tope"), W(k, "nivel"), W(k, "veinte"), W(k, "queda")
    O = [.548, .668]; ej = lambda s, l=0: Q(O, 34 * s, -7.0 * s + 1.4 * math.sin(s * 5) + l)       # camino de Cauce Boscoso hacia el este, bajo la Garganta del Mundo
    s20 = .40
    def marcha(d, l, fin=1.0): return [[tTod - .5, *ej(.02 - d, l)], [tAco, *ej(.17 - d, l)], [tTop, *ej(.36 - d, l)], [tVei + .1, *ej(.46 - d, l)], [g1 + .5, *ej(fin - d, l)]]
    sv = [[g0 + .5, *ej(.05, 1.7)], [tTod - .2, *ej(.05, 1.7)], [tAco, *ej(.20, 1.7)], [tNiv, *ej(s20 - .01, 1.7)], [g1, *ej(s20 - .01, 1.7)]]
    capas = [PAPEL(gris=.15), dict(tipo="camino_vivo", pts=[ej(i / 8) for i in range(-1, 10)], ancho=4.3, liso=True, color="#d9c79c", fondo="#6b4a2a", t0=g0 + .3, crece=1.4, t1=g1 + 1, vuelve="aquí es solo la calzada de tierra, sin flechas"),
        *[dict(tipo="arboles", poligono=[ej(-.05, l0), ej(.5, l0), ej(1.05, l0), ej(1.05, l1), ej(.5, l1), ej(-.05, l1)], n=n, modelos=m, alto=al, semilla=s, crecer=[g0 + .3, g0 + 1.6]) for l0, l1, n, m, al, s in ((-10, -5.6, 30, PINOS, 3.0, 3), (4.4, 7, 16, MATORRAL[:2], .55, 8), (-9, -5, 9, ROCAS, .8, 5))],
        dict(tipo="hitos", A=3.2, giro=-6, t1=g1 + 1, items=[dict(u=ej(s, -3.9)[0], v=ej(s, -3.9)[1], n=n, t=mezcla(tTod, tTop, i / 5), **(dict(rojo=tVei) if n == 20 else {})) for i, (s, n) in enumerate(((.19, 10), (s20, 20), (.61, 30), (.82, 40), (1.03, 50)))],
             estrella="«solo hay dos con el tope tan bajo: nivel veinte, y ahí se queda» → el camino con mojones de nivel tallados en piedra: Sven se clava en el 20 y la fila sigue → hitos (capa nueva) → principio 2"),
        M3("riverwood_seg_ciudad", *ej(-.02, -6.4), g0 + .2, g1 + 1, ancho=11, giro=0, realceTex=.6, mancha=7, vuelve="las casas de Cauce Boscoso: la siguiente toma entra al pueblo"),
        SEG("sven", "SVEN", 20, sv, g0 + .5, g1 + 1, A=2.6, rojo=[[tVei - .1, 0], [tVei + .2, 1]]),
        TU(marcha(-.13, -.7), tTod - .5, g1 + 1, A=2.2),
        *[SEG(s, None, t, marcha(d, l), tTod - .4 + .12 * i, g1 + 1, A=2.1, sub=None, vuelve="la compañía entera marcha detrás de ti: son los demás seguidores del video") for i, (s, t, d, l) in enumerate((("belrand", 40, .06, -1.3), ("illia", 40, .115, -.1), ("stenvar", 40, .175, -1.4), ("teldryn", 60, .23, -.2), ("ciceron", 50, .29, -1.4)))],
        LT("CAUCE BOSCOSO", "cinta", "gira", *ej(.26, 4.6), .1, tCau - .1, tPer, 52),
        LT("NIVEL 20 Y AHÍ SE QUEDA", "oro", "zoom", *ej(s20 + .235, 4.8), .1, tVei - .1, g1 + 1, 54)]
    c = lambda t, s, **q: dict(t=t, u=ej(s)[0], v=ej(s)[1], **q)
    cam = [c(g0, .10, sobre=.5, dist=30, incl=46, giro=-22), c(tCau + .4, .09, sobre=1.5, dist=21, incl=29, giro=-14), c(tPer, .13, sobre=1.4, dist=19.5, incl=24, giro=-8), c(tSolo, .27, sobre=1.4, dist=19, incl=24, giro=0), c(tNiv, .39, sobre=1.4, dist=17.5, incl=23, giro=6), c(tQue, .43, sobre=1.4, dist=16, incl=23, giro=11), c(g1, .46, sobre=1.4, dist=18, incl=25, giro=15)]
    SFX["at_p13a"] = [(g0 + .1, "piedra_sube", .16)] + [(mezcla(tTod, tTop, i / 5) + .3, "madera" if i % 2 else "golpe", .13) for i in range(5)] + [(tAco + .36 * i, "paso_" + "ab"[i % 2], .17) for i in range(12)] + [(tVei, "golpe", .32)]
    toma("at_p13a", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.26, sol=[-30, 26, 30], fondo="#8a97a0",
         estrella="«nivel veinte, y ahí se queda» → camino con mojones de nivel: Sven se clava en el 20 y la compañía sigue → hitos (capa nueva) → principio 2")


# ======================================================================= at_p13b · la flauta
# «Pero lo peor es la flauta. A veces se para, se pone a tocar, y deja de seguirte. Para que avance, tienes que chocar con él corriendo.»
# Cauce Boscoso ENTERO con su río; ★ de la flauta real sale un pentagrama en espiral con las notas; tú te vas, el rastro de hueso se corta; vuelves corriendo, ¡choque!, y las notas saltan.
def at_p13b():
    k = "p13_3"; g0, g1 = F(k) - .1, E(k) + .35
    tPeo, tFla, tPar, tToc, tDej, tSeg, tAva, tCho, tCor = W(k, "peor"), W(k, "flauta"), W(k, "para"), W(k, "tocar"), W(k, "deja"), W(k, "seguirte"), W(k, "avance"), W(k, "chocar"), W(k, "corriendo")
    dio, ter, H = DIO_CAPAS("riverwood", g0 + .1, g0 + 1.2, g1 - 1.0, g1 - .1, [(PINOS, 60, 1.7, 0), (MATORRAL[:3], 70, .3, 0)], roca="#6d6a62", agua="#3f7f96", ciudad="riverwood_seg_ciudad.glb", cielo=("#6f93b0", "#dfe3dc"), niebla="#c4ccc8", densidad=.004)
    J = lambda x, y: uv_juego(ter, x, y)
    # la calle principal de Cauce Boscoso va de suroeste a noreste (x 20.500-23.500)
    P0, S0 = Q(J(21300, -46800), .9, 1.7), Q(J(22500, -46900), 1.0, 1.9); L1 = Q(S0, 10.5, .6)
    for c in dio:
        if c["tipo"] == "arboles": c["huecos"] = [_disco(*J(x, y), r) for x, y, r in ((21900, -46900, 2.2), (23300, -46800, 2.0), (22000, -45400, 2.6), (23600, -44500, 1.5), (23600, -47500, 1.6), (20900, -46600, 1.5), (21600, -48400, 1.4), (20300, -44600, 1.6), (22600, -48600, 3.2), (24800, -46000, 1.4))]
    golpe = tCho + .25
    sv = [[g0 + .7, *P0], [tPar - .1, *S0], [golpe, *S0], [g1, *Q(S0, 2.6, -.4)]]
    yo = [[g0 + .7, *Q(P0, 2.9, .2)], [tPar - .1, *Q(S0, 3.0, .2)], [tSeg, *L1], [tAva, *L1], [golpe, *Q(S0, 1.15, .15)], [golpe + .3, *Q(S0, 3.0, .3)], [g1, *Q(S0, 6.0, .2)]]
    capas = [PAPEL(gris=.2), *dio,
        SEG("sven", None, 20, sv, g0 + .7, g1 + 1, A=2.0, dy=[[golpe, .42], [golpe + .4, 0]], pisDy=.22, sub="SVEN", subColor="#fbf4e2", rojo=[[tDej - .1, 0], [tDej + .2, 1], [golpe, 1], [golpe + .3, 0]], tumba=[[golpe - .02, 0], [golpe + .12, 26], [golpe + .5, 0]], vuelve="Sven otra vez: es su puesto"),
        TU(yo, g0 + .7, g1 + 1, A=1.7, pisDy=.22, tumba=[[golpe - .02, 0], [golpe + .12, -14], [golpe + .45, 0]]),
        M3("flauta", *Q(S0, .5, 1.25), tFla - .2, g1 + 1, ancho=2.2, dy=[[tFla - .2, 3.3], [tPar, 3.3], [tToc, .80], [golpe, .80], [golpe + .3, 3.0], [golpe + .75, .1]], giro=[[tFla - .2, -30], [tToc, 12], [golpe, 12], [golpe + .7, 150]], entra="escala", realceTex=.8, posa="la flauta de Sven"),
        dict(tipo="notas_flauta", u=Q(S0, .2, .4)[0], v=Q(S0, .2, .4)[1], dy=2.7, t0=tToc - .2, t1=golpe + .1, r=2.2, alto=2.8, vueltas=1.5, fase=-20, crece=1.2,
             estrella="«se para, se pone a tocar, y deja de seguirte» → de la flauta sale un pentagrama en espiral con las notas mientras tu rastro de oro se aleja solo → notas_flauta (capa nueva) → principio 2"),
        dict(tipo="contador", u=Q(S0, .9, 0)[0], v=Q(S0, .9, 0)[1], dy=3.6, A=1.6, valor=[[golpe, 0]], antes="¡PUM!", t0=golpe, t1=golpe + .8, color="#ff8a6a", borde="#ff5a40") if False else polvo(golpe - .02, .8, poligono=_disco(*Q(S0, .9, .1), 1.5), n=46, trozos=16, tam=1.1, vel=1.8, sube=1.2, semilla=14),
        LT("DEJA DE SEGUIRTE", "runa", "barrido", *Q(S0, .4, 5.0), .1, tDej - .1, tAva - .1, 50),
        LT("CHOCA CON ÉL", "cartel", "zoom", *Q(S0, .4, 4.0), .1, tCho + .95, g1 + 1, 54)]
    cam = [dict(t=g0, u=P0[0] + .006, v=P0[1] - .002, sobre=.6, dist=15, incl=40, giro=32), dict(t=tFla, u=S0[0] - .004, v=S0[1] - .004, sobre=1.5, dist=14, incl=31, giro=28), dict(t=tToc, u=S0[0] + .002, v=S0[1] - .002, sobre=1.8, dist=12.5, incl=30, giro=20),
           dict(t=tSeg, u=S0[0] + .045, v=S0[1] - .006, sobre=1.0, dist=22, incl=40, giro=6), dict(t=tAva, u=S0[0] + .045, v=S0[1] - .006, sobre=1.0, dist=22.5, incl=44, giro=-6), dict(t=golpe, u=S0[0] + .006, v=S0[1] - .002, sobre=1.4, dist=14, incl=30, giro=-18), dict(t=g1, u=S0[0] + .018, v=S0[1] - .002, sobre=1.2, dist=24, incl=45, giro=-24)]
    SFX["at_p13b"] = [(g0 + .1, "piedra_sube", .18), (tToc - .15, "flauta", .20), (tDej + .1, "paso_a", .16), (tDej + .5, "paso_b", .16), (golpe, "golpe", .42), (golpe + .7, "madera_b", .24)]
    toma("at_p13b", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.26, sol=[-30, 36, 26], fondo="#2a3438",
         estrella="«se pone a tocar, y deja de seguirte» → pentagrama en espiral de su flauta y tu rastro que se va solo → notas_flauta (capa nueva) → principio 2")


# ======================================================================= at_p12 · Kharjo
# «El problema es que su casa camina. La caravana va y viene entre Lucero del Alba y Riften. Lo despides con tus cosas encima, y él vuelve a la caravana. Esté donde esté. /
#  Así que persigues por medio Skyrim a unos comerciantes, para pedirle a un gato que te devuelva tu espada.»
# ★ el CAMINO VIVO: la ruta real de la caravana cruza el mapa y sus flechas corren hacia donde va; las tiendas se plantan en una punta y se levantan en la otra. Tu rastro de oro persigue y siempre llega tarde.
def at_p12():
    a, b = "p12_2", "p12_3"; g0, g1 = F(a) - .1, E(b) + .35
    tPro, tCas, tCar, tVa, tVie, tLuc, tRif, tDes, tCos, tVue, tCa2, tEst, tEs2 = W(a, "problema"), W(a, "casa"), W(a, "caravana"), W(a, "va"), W(a, "viene"), W(a, "lucero"), W(a, "riften"), W(a, "despides"), W(a, "cosas"), W(a, "vuelve"), W(a, "caravana", 1), W(a, "este"), W(a, "este", 1)
    tPer, tMed, tCom, tGat, tDev, tEsp = W(b, "persigues"), W(b, "medio"), W(b, "comerciantes"), W(b, "gato"), W(b, "devuelva"), W(b, "espada")
    VEN = [tDes + .1, tDes + 1.8]
    A_, R_ = [.590, .262], [.866, .764]
    rut = [A_, [.598, .335], [.655, .372], [.722, .412], [.778, .470], [.760, .545], [.738, .600], [.770, .650], [.822, .690], R_]
    def en(s):
        x = max(0, min(1, s)) * (len(rut) - 1); i = min(int(x), len(rut) - 2); f = x - i; return [round(rut[i][q] + (rut[i + 1][q] - rut[i][q]) * f, 5) for q in (0, 1)]
    def tramo(t0, s0, t1, s1, n=8, l=(0, 0)): return [[mezcla(t0, t1, i / n), *Q(en(s0 + (s1 - s0) * i / n), *l)] for i in range(n + 1)]
    kh = [[g0 - .2, *en(0)], *tramo(tCas, .02, tVa, .55), *tramo(tVa + .15, .57, tVie - .02, .30, 4), *tramo(tVie + .35, .30, tRif + .3, .97), *tramo(tDes + 1.9, .97, tEs2 - .1, .10), *tramo(tPer + .2, .12, tMed + .8, .80), *tramo(tCom, .80, tGat - .1, .56, 4), [g1, *en(.56)]]
    kh = [k for i, k in enumerate(kh) if i == 0 or float(k[0]) > float(kh[i - 1][0]) + .01]
    def lado(s, d=8.2):
        """carril de TÚ: a d unidades del camino, siempre por fuera (norte/este): nunca atraviesa la ficha de Kharjo"""
        p, q = en(s - .05), en(s + .05); x, z = (q[0] - p[0]) * 100, (q[1] - p[1]) * 75; m = math.hypot(x, z) or 1; return Q(en(s), z / m * d, -x / m * d)
    def carril(t0, s0, t1, s1, n=8, d=8.2): return [[mezcla(t0, t1, i / n), *lado(s0 + (s1 - s0) * i / n, d)] for i in range(n + 1)]
    yo = [[tDes - .6, *Q(en(.99), -10.5, 2.8)], [VEN[0] + .1, *Q(en(.99), -9.5, 2.4)], [VEN[1] - .3, *lado(.92)], *carril(tCa2 + .1, .90, tEs2 + .5, .30, d=11.5), *carril(tPer + .9, .30, tMed + 1.6, .60, 6, d=11.5), [tGat - .2, *lado(.56)], [g1, *lado(.56)]]
    yo = [k for i, k in enumerate(yo) if i == 0 or float(k[0]) > float(yo[i - 1][0]) + .01]
    capas = [PAPEL(gris=.12),
        dict(tipo="camino_vivo", pts=rut, ancho=1.7, color="#f4e3b4", fondo="#6a4322", t0=tCas - .1, crece=1.6, t1=g1 + 1, corre=[[tCas, 0], [tVa, .55], [tVie, .28], [tRif + .3, 1.0], [tDes + 1.9, 1.0], [tEs2, .1], [tPer, .1], [tMed + .8, .85], [tGat, .6], [g1, .6]],
             estrella="«la caravana va y viene entre Lucero del Alba y Riften» → la ruta cruza el mapa y sus flechas corren hacia donde va la caravana, ida y vuelta; tu rastro de oro siempre llega tarde → camino_vivo (capa nueva) → principio 2"),
        LT("LUCERO DEL ALBA", "piedra", "clavo", *Q(A_, -8, -7.5), .4, tLuc - .1, tRif + 1.3, 46), LT("RIFTEN", "piedra", "clavo", *Q(R_, 9.5, 0), .4, tRif - .1, tEst - .3, 46),
        SEG("kharjo", "KHARJO", 30, kh, g0 - .2, g1 + 1, A=5.0, paso=2.5, entra="nada", tamPisada=.36, placa=.85, dejan=[[tEst, 1], [tPer, .45]], rojo=[[tCos, 0], [tCa2, 1]]),
        M3("saco", *kh[0][1:], tCos - .25, g1 + 1, ancho=2.2, camina=[[t, *Q([u, v], -3.4, .5)] for t, u, v in kh if float(t) > float(tCos) - 1.5], entra="cae", mancha=1.5, posa="tus cosas, encima de él"),
        TU(yo, tDes - .6, g1 + 1, A=4.0, oculta="ironlong", paso=2.3, tamPisada=.42, corta=[(tDes - 3, tCa2)]),
        LT("ESTÉ DONDE ESTÉ", "tinta", "escribe", .62, .640, .4, tEst - .1, tPer - .1, 50),
        M3("espada_acero", *Q(en(.56), -.2, .6), tDev - .4, g1 + 1, ancho=7.5, dy=[[tDev - .4, 9.6], [g1, 10.2]], giro=[[tDev - .4, -50], [g1, -5]], tumba=[[tDev - .4, 58], [g1, 58]], entra="crece", realceTex=.55, posa="tu espada, en manos del gato"),
        LT("TU ESPADA", "cinta", "sube", *Q(en(.56), 8.5, -4), 4.5, tEsp - .1, g1 + 1, 54)]
    cam = [dict(t=g0, u=.60, v=.28, sobre=1.2, dist=20, incl=34, giro=-26), dict(t=tCas + .3, u=.612, v=.30, sobre=1.0, dist=26, incl=42, giro=-20), dict(t=tVa, u=.70, v=.40, dist=50, incl=53, giro=-10), dict(t=tLuc, u=.72, v=.45, dist=66, incl=57, giro=-4), dict(t=tRif, u=.742, v=.535, dist=76, incl=58, giro=0),
           dict(t=VEN[0], u=.75, v=.56, dist=74, incl=57, giro=3), dict(t=VEN[1] + .05, u=.80, v=.66, sobre=1, dist=44, incl=50, giro=14), dict(t=tEs2, u=.728, v=.49, dist=72, incl=57, giro=4), dict(t=tMed, u=.735, v=.50, dist=71, incl=56, giro=-6),
           dict(t=tGat, u=en(.56)[0] + .014, v=en(.56)[1], sobre=3.2, dist=32, incl=40, giro=-15), dict(t=g1, u=en(.56)[0] + .018, v=en(.56)[1] + .014, sobre=4.6, dist=28.5, incl=34, giro=-24)]
    VENTANAS["at_p12"] = [VEN + [a]]
    SFX["at_p12"] = [(tCas + .3 * i, "paso_" + "ab"[i % 2], .16) for i in range(9)] + [(tCos - .05, "golpe", .2)] + [(tPer + .8 + .24 * i, "paso_" + "ab"[i % 2], .15) for i in range(9)] + [(tDev - .1, "espada_saca", .24)]
    toma("at_p12", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.3, sol=[-44, 44, 20],
         estrella="«su casa camina: va y viene entre Lucero del Alba y Riften» → camino vivo con flechas que cambian de sentido y tu rastro que llega tarde → camino_vivo (capa nueva) → principio 2")


# ======================================================================= at_p11 · Stenvar
# «Otros mercenarios, si los despediste hace poco, vuelven gratis. Él también tenía esa frase grabada: esta va por mi cuenta. Pero una condición mal puesta hace que nunca la diga. / Cinco despedidas, dos mil quinientas monedas.»
# ★ dos caminos salen de El calor de la vela: el de los demás, con la barrera abierta y GRATIS; el de Stenvar, con cinco PEAJES de 500 que se levantan uno por uno con lluvia de monedas; el contador llega a 2 500.
def at_p11():
    a, b = "p11_2", "p11_3"; g0, g1 = F(a) - .1, W(b, "monedas") + .75
    tOtr, tMer, tDes, tVue, tGra, tEl, tFra, tCue, tPer, tCon, tMal, tNun = W(a, "otros"), W(a, "mercenarios"), W(a, "despediste"), W(a, "vuelven"), W(a, "gratis"), W(a, "tambien"), W(a, "frase"), W(a, "cuenta"), W(a, "pero"), W(a, "condicion"), W(a, "mal"), W(a, "nunca")
    tCin, tDsp, tDmi, tQui, tMon = W(b, "cinco"), W(b, "despedidas"), W(b, "dos"), W(b, "quinientas"), W(b, "monedas")
    VEN = [tFra - .1, tCue + .75]
    X = [.700, .455]; losa, pol = ISLA(X[0], X[1], 8.6, g0 + .05, g1 + 2, brillo="#bfe0ff", alto=.8, sem=5, ex=1.75)
    A1, A2 = -3.4, 2.6                                                 # carril de arriba (gratis) y de abajo (peajes)
    tp = [mezcla(tCin - .15, tQui + .1, i / 4) for i in range(5)]; xs = [-5.4 + 3.6 * i for i in range(5)]
    yo = [[tPer - .2, *Q(X, -4.6, A2 + 5.0)], [tCon, *Q(X, -7.4, A2 + .3)], [tCin - .5, *Q(X, -7.2, A2 + .3)]] + [[tp[i] + .2, *Q(X, xs[i] + .3, A2 + .3)] for i in range(5)] + [[g1, *Q(X, 11.8, A2 + .3)]]
    st = [[tEl - .2, *Q(X, -10.8, A2 - .2)], [tCin - .4, *Q(X, -10.6, A2 - .2)]] + [[tp[i] + .45, *Q(X, xs[i] - 2.1, A2 - .2)] for i in range(5)] + [[g1, *Q(X, 7.2, A2 - .2)]]
    capas = [PAPEL(gris=.2), losa, *MONTE(pol, g0 + .3, [(*Q(X, x, z), 3.6) for x in (-10, -5, 0, 5, 10) for z in (-3, 2.6)], n=26, semilla=6, rocas=9),
        polvo(g0 + .1, .9, poligono=pol, n=70, trozos=16, tam=1.3, vel=1.2, sube=1.0, semilla=18, color="#e4e9ee"), dict(tipo="nieve", n=260, op=[[g0, .0], [g0 + 1, .8]]) if False else polvo(tEl - .2, .6, poligono=_disco(*Q(X, -10.4, A2), 1.6), n=20, trozos=4, tam=.9, vel=1, sube=.7, semilla=3),
        M3("calor_vela_techo", *Q(X, -10.6, -7.6), g0 + .2, g1 + 1, ancho=9.5, giro=0, realce=True, mancha=7),
        LT("EL CALOR DE LA VELA · VENTALIA", "pergamino", "barrido", *Q(X, -8.4, 5.6), .4, g0 + .5, tGra + .3, 44),
        dict(tipo="camino_vivo", pts=[Q(X, x, A1) for x in (12.5, 6, 0, -6, -13)], ancho=1.9, color="#cfe8b0", fondo="#40512c", t0=tOtr, crece=.9, t1=g1 + 1, corre=[[g0, 0], [tVue - .2, 0], [tGra + .4, .35], [g1, .35]], vuelve="el camino de los demás"),
        dict(tipo="peajes", gratis=True, A=2.6, giro=90, t1=g1 + 1, items=[dict(u=Q(X, 0, A1)[0], v=Q(X, 0, A1)[1], t0=tMer, t=tMer)], placa=1.0, sube=.5, vuelve="la barrera abierta de los otros contra las cinco de Stenvar"),
        SEG("belrand", None, 40, [[tMer, *Q(X, 11, A1)], [tVue - .1, *Q(X, 11, A1)], [tGra + .5, *Q(X, -8.6, A1)], [g1, *Q(X, -8.6, A1)]], tMer, g1 + 1, sub=None, A=2.3, rojo=None, vuelve="los otros mercenarios: Belrand vuelve gratis"),
        dict(tipo="camino_vivo", pts=[Q(X, x, A2) for x in (-13, -6, 0, 6, 12.8)], ancho=2.6, color="#f3dfae", fondo="#5d3a1f", t0=tEl - .3, crece=.9, t1=g1 + 1, corre=[[tCin - .4, 0], [g1, .4]], vuelve="el camino de Stenvar"),
        dict(tipo="peajes", A=3.0, giro=90, t1=g1 + 1, precio="500", sube=1.35, placa=1.05, items=[dict(u=Q(X, xs[i], A2)[0], v=Q(X, xs[i], A2)[1], t0=mezcla(tPer, tNun, i / 5), t=tp[i]) for i in range(5)],
             estrella="«cinco despedidas, dos mil quinientas monedas» → cinco barreras de peaje en el camino de Stenvar: cada una se levanta con lluvia de monedas y −500 → peajes (capa nueva) → principio 2"),
        SEG("stenvar", "STENVAR", 40, st, tEl - .2, g1 + 1, A=2.5, rojo=[[tNun - .1, 0], [tNun + .2, 1]]), TU(yo, tPer - .2, g1 + 1, A=2.0),
        LT("LA CONDICIÓN ESTÁ MAL PUESTA", "tinta", "sube", *Q(X, -4.6, 7.2), .4, tCon - .1, tCin - .2, 46),
        dict(tipo="contador", u=Q(X, 6.6, 7.6)[0], v=Q(X, 6.6, 7.6)[1], dy=1.0, A=1.9, valor=[[tCin - .3, 0]] + [[tp[i], 500 * (i + 1)] for i in range(5)], sub="MONEDAS", t0=tp[0] + .7, t1=g1 + 1, vuelve="la cuenta de Stenvar: 500 cada vez")]
    c = lambda t, x, z, **q: dict(t=t, u=Q(X, x, z)[0], v=Q(X, x, z)[1], **q)
    cam = [c(g0, -4, -3, dist=42, incl=58, giro=18), c(tMer, -5.0, -3.2, sobre=1.2, dist=25, incl=40, giro=22), c(tGra, -3.4, -2.0, sobre=1.2, dist=23, incl=32, giro=13), c(VEN[1], -5.0, .6, sobre=1.2, dist=21, incl=36, giro=9), c(tMal, -4.0, 1.4, sobre=1.3, dist=19, incl=31, giro=4),
           c(tCin, -4.6, 2.4, sobre=1.4, dist=17, incl=29, giro=-9), c(tDmi, 1.4, 3.4, sobre=1.4, dist=20, incl=30, giro=-15), c(g1, 6.0, 3.4, sobre=1.5, dist=22.5, incl=32, giro=-22)]
    VENTANAS["at_p11"] = [VEN + [a]]
    SFX["at_p11"] = [(g0 + .1, "piedra_sube", .18), (tMer + .2, "madera", .16), (tGra, "barrera", .22), (tNun, "rastrillo", .22)] + [e for i in range(5) for e in ((tp[i], "barrera", .16), (tp[i] + .12, ("monedas", "oro", "monedas_b")[i % 3], .30))]
    toma("at_p11", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.28, sol=[-30, 36, 30],
         estrella="«cinco despedidas, dos mil quinientas monedas» → cinco peajes de 500 frente a la barrera GRATIS de los demás → peajes (capa nueva) → principio 2")


# ======================================================================= at_p10 · Annekke
# «Dale dos espadas, y no sabe usarlas a la vez. Dale una espada y un pico, y entonces sí: pelea con un pico de minero en la mano izquierda. / Y tiene una hija, Sylgja, con la que te
#  puedes casar. Haz la cuenta. Tu seguidora, la que te carga las cosas, es tu suegra.»
# Cruce de Agua Oscura entero, con su mina; dos espadas giran y se caen; la espada y el PICO pegan. Después el pueblo vuelve al papel y ★ el ÁRBOL DE FAMILIA de luz se tiende sobre el mapa: Annekke → Sylgja (Peñón de Shor) → tú → ¡suegra!
def at_p10():
    a, b = "p10_2", "p10_3"; g0, g1 = F(a) - .1, E(b) + .35
    tDos, tEsp, tNo, tVez, tUna, tPic, tEnt, tSi, tPel, tMin, tIzq = W(a, "dos"), W(a, "espadas"), W(a, "no"), W(a, "vez"), W(a, "una"), W(a, "pico"), W(a, "entonces"), W(a, "si"), W(a, "pelea"), W(a, "minero"), W(a, "izquierda")
    tHij, tSyl, tCas, tHaz, tCue, tSeg, tCar, tSue = W(b, "hija"), W(b, "sylgja"), W(b, "casar"), W(b, "haz"), W(b, "cuenta"), W(b, "seguidora"), W(b, "carga"), W(b, "suegra")
    VEN = [E(a) - .2, F(b) + 1.0]; tB = VEN[0] - .1; tF = VEN[1] - .1
    dio, ter, H = DIO_CAPAS("darkwater", g0 + .1, g0 + 1.2, tB, tF, [(PINOS, 26, 1.7, 0), (MATORRAL[1:], 80, .34, 0)], roca="#77705f", agua="#4a8791", ciudad="darkwater_seg_limpio.glb", cielo=("#7b95a3", "#e2d8bd"), niebla="#d2c6aa", densidad=.004)
    J = lambda x, y: uv_juego(ter, x, y)
    for c in dio:
        if c["tipo"] == "arboles": c["huecos"] = [_disco(*J(x, y), r) for x, y, r in ((121500, -33700, 1.8), (122100, -35300, 1.9), (120300, -35300, 2.6), (120300, -36500, 3.0), (123900, -35700, 1.8), (121500, -36800, 2.4))]
    AN = J(120300, -35200); DW = U("darkwater"); SH = U("shors")
    AP = Q(DW, 0, 2.0); YP, SP = Q(DW, 0, 14.0), Q(SH, 2.4, -1.0)
    g = lambda t: t
    capas = [PAPEL(gris=.15), *dio,
        LT("CRUCE DE AGUA OSCURA", "cartel", "desenrolla", *Q(AN, -4.6, 3.2), .5, g0 + .5, tNo - .2, 46),
        SEG("annekke", "ANNEKKE", 30, [[g0 + .6, *AN], [tB, *AN]], g0 + .6, tF, A=2.3, placaDy=-.1, clavada=True),
        *[M3("espada_hierro", *Q(AN, s * 2.9, .4), tDos - .15 + .15 * (s > 0), tUna - .05 if s < 0 else tUna - .02, ancho=3.4, tumba=[[tDos - .2, 58], [tNo, 58], [tVez + .2, 0]], giro=[[tDos - .2, 24 * s], [tNo, 24 * s], [tVez + .2, 70 * s]], dy=[[tDos - .15, 2.6], [tNo, 2.4], [tVez, .12]], entra="crece", realceTex=1.7, posa="las dos espadas se le caen", vuelve="dos espadas: es la frase") for s in (-1, 1)],
        LT("DOS ESPADAS: NO", "tinta", "clavo", *Q(AN, -4.4, 3.2), .3, tNo - .1, tUna - .1, 50),
        M3("espada_hierro", *Q(AN, 2.8, .4), tUna - .1, tB, ancho=3.4, tumba=58, dy=[[tUna, 2.4], [tPel, 2.4], [tPel + .3, 1.7], [tPel + .6, 2.4], [tMin, 2.4], [tMin + .3, 1.7], [tMin + .6, 2.4]], giro=[[tUna, 22], [tPel, 10], [tPel + .3, 62], [tPel + .6, 16], [tMin, 16], [tMin + .3, 62], [tMin + .6, 16]], entra="crece", realceTex=1.7, posa="corta", vuelve="espada y pico: ahora sí"),
        M3("pico", *Q(AN, -2.8, .4), tPic - .15, tB, ancho=2.9, dy=[[tPic, 2.5], [tPel + .3, 2.7], [tPel + .55, 1.3], [tPel + .9, 2.6], [tIzq - .2, 2.9], [tIzq + .05, 1.2], [tB, 2.4]], giro=[[tPic, 120], [tPel + .3, 150], [tPel + .55, 80], [tPel + .9, 130], [tIzq - .2, 160], [tIzq + .05, 75], [tB, 120]], entra="crece", realceTex=1.0, brillo="#ffcf80", brilloK=.2, posa="pega con el pico"),
        polvo(tPel + .52, .6, poligono=_disco(*Q(AN, -2.9, .8), .9), n=26, trozos=14, tam=.7, vel=1.4, sube=1.0, semilla=9, color="#ffe0a0"), polvo(tIzq + .03, .7, poligono=_disco(*Q(AN, -2.9, .8), 1.0), n=34, trozos=18, tam=.8, vel=1.6, sube=1.1, semilla=19, color="#ffe0a0"),
        LT("CON PICO: SÍ", "oro", "rebote", *Q(AN, -4.2, 1.5), .3, tSi - .15, tB, 46),
        # el árbol de la suegra, ya en el papel
        SEG("annekke", "ANNEKKE", 30, [[tF - .1, *AP], [g1, *AP]], tF - .1, g1 + 1, A=3.4, sub=None, vuelve="Annekke, ahora en el mapa: la suegra", rojo=[[tSue - .1, 0], [tSue + .2, 1]], placa=.75),
        SEG("sylgja", "SYLGJA", None, [[tSyl - .2, *SP], [g1, *SP]], tSyl - .2, g1 + 1, A=3.4, sub=None, placa=.75, entra="cae"),
        TU([[tCas - .6, *Q(YP, -6, 3)], [tCas + .2, *YP], [g1, *YP]], tCas - .6, g1 + 1, A=2.8),
        dict(tipo="lazo", a=[*AP, 3.9], b=[*SP, 3.9], arco=1.6, t0=tHij - .1, dur=.7, t1=g1 + 1, texto="SU HIJA", px=1.7, grosor=.11, color="#f4ecd6",
             estrella="«tiene una hija… con la que te puedes casar… es tu suegra» → un árbol de familia de luz se tiende sobre el mapa, de Cruce de Agua Oscura a Peñón de Shor, y se cierra en ti → lazo (capa nueva) → principio 2"),
        dict(tipo="lazo", a=[*SP, .5], b=[*YP, .6], donde=.52, arco=.5, t0=tCas - .1, dur=.6, t1=g1 + 1, texto="TU ESPOSA", px=1.5, grosor=.11, color="#ffd873", vuelve="el árbol se completa"),
        dict(tipo="lazo", a=[*YP, .6], b=[*AP, .5], donde=.42, arco=.5, t0=tSue - .35, dur=.45, t1=g1 + 1, texto="TU SUEGRA", px=1.5, grosor=.15, color="#ff5a40", colorT="#ff9a78", vuelve="el árbol se completa"),
        LT("PEÑÓN DE SHOR", "runa", "sube", *Q(SH, 6.6, 4.4), .3, tSyl, tSeg, 42)]
    capas = [{k: v for k, v in c.items() if k != "clavada" and not (k == "tumba" and v is None)} for c in capas]
    cam = [dict(t=g0, u=ter["uv"][0], v=ter["uv"][1] + .02, dist=36, incl=56, giro=26), dict(t=tEsp, u=AN[0], v=AN[1] + .002, sobre=1.6, dist=14, incl=30, giro=19), dict(t=tNo, u=AN[0], v=AN[1] + .004, sobre=1.5, dist=13, incl=31, giro=12), dict(t=tPic, u=AN[0], v=AN[1] + .002, sobre=1.7, dist=13, incl=30, giro=3), dict(t=tIzq, u=AN[0] - .002, v=AN[1] + .002, sobre=1.7, dist=12, incl=30, giro=-7),
           dict(t=VEN[1], u=.800, v=.690, sobre=1.0, dist=37, incl=47, giro=-12), dict(t=tCas, u=.802, v=.696, sobre=1.4, dist=35, incl=44, giro=-3), dict(t=tCar, u=.800, v=.700, sobre=1.8, dist=32, incl=41, giro=5), dict(t=g1, u=.798, v=.700, sobre=2.0, dist=31, incl=40, giro=9)]
    VENTANAS["at_p10"] = [VEN + [b]]
    SFX["at_p10"] = [(g0 + .1, "piedra_sube", .18), (tDos, "espada_saca", .22), (tVez, "espada_cae", .30), (tVez + .16, "espada_cae", .2), (tPel + .3, "espada_cae", .12), (tPel + .52, "pico", .34), (tIzq + .03, "pico_b", .36), (tSyl + .1, "golpe", .18), (tHij, "tension", .26), (tCas, "tension", .24), (tSue, "golpe", .36)]
    toma("at_p10", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.28, sol=[32, 34, 28],
         estrella="«es tu suegra» → árbol de familia de luz sobre el mapa que se cierra en ti; antes, espada y pico pegan de verdad → lazo (capa nueva) → principio 2")


# ======================================================================= at_p9 · Talvas
# «Aprendiz de mago en Tel Mithryn, en Solstheim. Todos los demás seguidores suben contigo, hasta su tope. Talvas no sube nunca. / Está fijo en el nivel veinticinco. Lo conoces con nivel diez, y te parece
#  un genio. Llegas al sesenta, y sigue siendo el becario.»
# ★ LA MAREA es tu nivel: el mar de Solstheim sube por la regla y te levanta en tu barca, y con ella flotan los demás; Talvas está clavado en su seta, en la marca 25: con marea 10 te mira desde arriba, con marea 60 está en el fondo.
def at_p9():
    a, b = "p9_1", "p9_2"; g0, g1 = F(a) - .1, E(b) + .35
    tMag, tTel, tSol, tTod, tSub, tTop, tTal, tNo, tNun = W(a, "mago"), W(a, "tel"), W(a, "solstheim"), W(a, "todos"), W(a, "suben"), W(a, "tope"), W(a, "talvas"), W(a, "no"), W(a, "nunca")
    tFij, tVei, tCon, tDie, tPar, tGen, tLle, tSes, tSig, tBec = W(b, "fijo"), W(b, "veinticinco"), W(b, "conoces"), W(b, "diez"), W(b, "parece"), W(b, "genio"), W(b, "llegas"), W(b, "sesenta"), W(b, "sigue"), W(b, "becario")
    VEN = [E(a) + .1, tCon + .25]
    X = [.870, .195]; K, B0 = .105, .55
    losa, pol = ISLA(X[0], X[1], 7.6, g0 + .05, g1 + 2, brillo="#bfe8ff", alto=.5, sem=3, ex=1.2)
    niv = [[g0 + .8, 0], [tTod - .2, 4], [tTop + .3, 42], [tNun, 42], [tFij, 42], [VEN[0] + .3, 42], [VEN[0] + .6, 10], [tGen, 10], [tLle, 12], [tSes + .3, 60], [g1, 60]]
    def flota(t):
        for (x0, y0), (x1, y1) in zip(niv, niv[1:]):
            if float(x0) <= float(t) <= float(x1): s = (float(t) - float(x0)) / max(1e-6, float(x1) - float(x0)); return y0 + (y1 - y0) * s * s * (3 - 2 * s)
        return niv[-1][1] if float(t) > float(niv[-1][0]) else niv[0][1]
    def dyn(tope=99, extra=0.0):
        """altura de lo que flota: la marea, sin pasar de su tope (muestreada)"""
        ts = [mezcla(g0, g1, i / 160) for i in range(161)]; return [[t, round(min(flota(t), tope) * K + .06 + extra, 3)] for t in ts]
    T_ = Q(X, 1.9, -1.2); hT = 25 * K + .12
    capas = [PAPEL(gris=.2), losa,
        polvo(g0 + .1, .9, poligono=pol, n=60, trozos=8, tam=1.3, vel=1.1, sube=1.0, semilla=71, color="#dfeaf0"),
        M3("torre_telvanni", *Q(X, 4.3, -6.0), g0 + .3, g1 + 1, alto=8.4, giro=-20, realce=True, realceTex=.6, mancha=5),
        *UT(X, g0 + .5, g1 + 1, ("roca_l01", -6.6, -3.0, 2.2, 20), ("roca_l03", 6.6, 2.6, 1.8, 110), ("roca_l01", 1.9, -1.2, 2.6, 60, dict(alto=25 * K, ancho=None, vuelve="la roca donde está clavado Talvas"))),
        LT("TEL MITHRYN", "pergamino", "sube", *Q(X, 5.6, 5.2), .4, tTel - .15, tTod - .35, 52),
        dict(tipo="marea", u=X[0], v=X[1], r=7.0, k=K, base=B0, nivel=niv, marcas=[10, 20, 30, 40, 50, 60], fija=25, t0=g0 + .7, t1=g1 + 1, ru=Q(X, 9.8, 0)[0], rv=Q(X, 0, -.6)[1], A=1.6,
             estrella="«todos los demás suben contigo… Talvas no sube nunca… fijo en el nivel veinticinco» → la marea es tu nivel: el mar sube por la regla, te levanta a ti y a los demás, y Talvas, clavado en el 25, termina en el fondo → marea (capa nueva) → principio 2"),
        SEG("talvas", "TALVAS", None, [[g0 + .8, *T_], [g1, *T_]], g0 + .8, g1 + 1, A=2.3, dy=hT, sub="NIVEL 25 FIJO", huellas=False, rojo=[[tNo - .1, 0], [tNo + .2, 1]], hunde=[[tSub, 0], [tTop, 1], [VEN[0], 1], [VEN[0] + .5, 0], [tLle + .4, 0], [tSes, .3]], placaArriba=True, placa=.86, placaDy=.1),
        M3("barca", *Q(X, -4.8, 2.0), g0 + .9, g1 + 1, ancho=7.0, giro=[[g0, 72], [g1, 104]], dy=dyn(extra=-.17), entra="escala", posa="flota en la marea", vuelve="la barca de Solstheim"),
        TU([[g0 + .9, *Q(X, -4.8, 2.0)], [g1, *Q(X, -4.8, 2.0)]], g0 + .9, g1 + 1, A=1.7, dy=dyn(extra=.12), huellas=False, mira=[[g0, 30], [tCon, 60], [g1, 35]]),
        *[SEG(s, None, t, [[tTod - .2 + .12 * i, *Q(X, x, z)], [g1, *Q(X, x, z)]], tTod - .2 + .12 * i, g1 + 1, A=1.75, sub=f"TOPE {t}", dy=dyn(t), huellas=False, placa=.8, vuelve="los demás seguidores flotan hasta su tope: es la comparación") for i, (s, t, x, z) in enumerate((("kharjo", 30, -.2, 3.8), ("illia", 40, 3.3, 4.6), ("teldryn", 60, 6.1, -1.3)))],
        dict(tipo="contador", u=Q(X, -4.8, 2.0)[0], v=Q(X, -4.8, 2.0)[1], dy=[[t, round(d[1] + 3.3, 3)] for t, d in ((x[0], x) for x in dyn())], A=1.3, corre=True, valor=[[t, n if n > 4 else 1] for t, n in niv], sub="TU NIVEL", t0=tSub - .1, t1=g1 + 1, vuelve="tu nivel, el que sube con la marea"),
        LT("TE PARECE UN GENIO", "placa", "desenrolla", *Q(X, -5.6, 6.4), .3, tPar - .1, tLle - .1, 42),
        LT("SIGUE SIENDO EL BECARIO", "cinta", "clavo", *Q(X, -2.4, 6.6), .3, tSig - .1, g1 + 1, 52)]
    c = lambda t, x, z, **q: dict(t=t, u=Q(X, x, z)[0], v=Q(X, x, z)[1], **q)
    cam = [c(g0, 0, 0, dist=40, incl=55, giro=-24), c(tTel, 2.0, -1.0, sobre=2.8, dist=25, incl=30, giro=-24), c(tTod, 1.4, 0, sobre=2.8, dist=24, incl=28, giro=-15), c(tTop, 1.2, 0, sobre=4.4, dist=25, incl=26, giro=-7), c(tNo, 1.2, 0, sobre=4.4, dist=24, incl=24, giro=-2),
           c(VEN[1], 1.2, 0, sobre=2.7, dist=22, incl=22, giro=5), c(tGen, 1.4, 0, sobre=2.7, dist=21.8, incl=21, giro=8), c(tSes, 1.2, 0, sobre=4.6, dist=26.5, incl=28, giro=13), c(g1, 1.2, 0, sobre=4.6, dist=25.6, incl=27.5, giro=18)]
    VENTANAS["at_p9"] = [VEN + [b]]
    SFX["at_p9"] = [(g0 + .1, "piedra_sube", .18), (tTod - .2, "marea", .18), (tNo, "fallo", .24), (VEN[1] + .1, "remo", .2), (tLle, "marea", .20), (tSes + .1, "chapuzon", .20)]
    toma("at_p9", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.3, sol=[-28, 32, 30], fondo="#3b4c56",
         estrella="«Talvas no sube nunca» → la marea es tu nivel y él está clavado en el 25 → marea (capa nueva) → principio 2")


# ======================================================================= at_p8 · Illia
# «Y es muy buena. Demasiado. Cerca del nivel veinte aprende la tormenta de hielo, y la lanza a cada rato. La tormenta atraviesa a los enemigos, y te atraviesa a ti. / Si peleas con espada, tú estás justo en medio. Te hiela, te frena, y
#  te quita el aguante. Tu propia escolta.»
# La Torre de Luz Oscura real; ★ la TORMENTA DE HIELO sale de Illia, barre a los esqueletos y sigue de largo hasta congelarte. Cámara baja, a tu lado, con la tormenta viniendo de frente.
def at_p8():
    a, b = "p8_2", "p8_3"; g0, g1 = F(a) - .1, E(b) + .35
    tBue, tDem, tCer, tVei, tApr, tTor, tLan, tTo2, tAt1, tEne, tAt2, tTi = W(a, "buena"), W(a, "demasiado"), W(a, "cerca"), W(a, "veinte"), W(a, "aprende"), W(a, "tormenta"), W(a, "lanza"), W(a, "tormenta", 1), W(a, "atraviesa"), W(a, "enemigos"), W(a, "atraviesa", 1), W(a, "ti")
    tPel, tEsp, tMed, tHie, tFre, tQui, tAgu, tPro = W(b, "peleas"), W(b, "espada"), W(b, "medio"), W(b, "hiela"), W(b, "frena"), W(b, "quita"), W(b, "aguante"), W(b, "propia")
    V1, V2 = [tVei + .1, tVei + 1.8], [F(b) - .25, F(b) + 1.25]
    X = [.815, .870]; losa, pol = ISLA(X[0], X[1], 8.4, g0 + .05, g1 + 2, brillo="#bfe6ff", alto=.8, sem=7, ex=1.45)
    I_, Y_ = Q(X, -6.0, -1.6), Q(X, 6.4, 2.6); E1, E2, E3 = Q(X, -.6, -1.4), Q(X, 1.6, .9), Q(X, 3.2, -.9)
    tr = [[tTo2 - .3, *Q(I_, .8, .2)], [tAt1 + .1, *Q(X, -2.4, -.8)], [tEne + .2, *Q(X, 1.6, .2)], [tAt2 + .2, *Q(X, 4.2, 1.5)], [tTi + .35, *Y_], [tTi + 1.6, *Q(X, 11.5, 4.2)]]
    paso = lambda q: min((t for t, u, v in [[mezcla(tr[i][0], tr[i + 1][0], s / 20), tr[i][1] + (tr[i + 1][1] - tr[i][1]) * s / 20, tr[i][2] + (tr[i + 1][2] - tr[i][2]) * s / 20] for i in range(len(tr) - 1) for s in range(21)] if (u - q[0]) * 100 > -1.2), key=float)
    capas = [PAPEL(gris=.2), losa, *MONTE(pol, g0 + .3, [(*Q(X, x, z), 3.4) for x, z in ((-6, -2), (-1, -1), (3, 1), (6.4, 2.6), (0, 5), (5, 6), (-7, 3))], n=22, mods=ALAMOS, alto=3.2, semilla=12, rocas=8),
        polvo(g0 + .1, .9, poligono=pol, n=60, trozos=14, tam=1.3, vel=1.2, sube=1.0, semilla=28),
        M3("luzoscura_seg_ciudad", *Q(X, -7.0, -6.4), g0 + .3, tHie + .2, alto=6.8, giro=0, oculta="^impextwall|^impextrubble01", realce=True, mancha=6),
        LT("TORRE DE LUZ OSCURA", "cartel", "sube", *Q(X, 4.4, 1.0), .4, g0 + .6, tVei, 40),
        SEG("illia", "ILLIA", 40, [[tBue - .4, *I_], [g1, *I_]], tBue - .4, g1 + 1, A=2.7, hielo=[[tApr, 0], [tTor, .5], [tTo2, .5], [tAt1 + .4, 0]], rojo=[[tPro - .1, 0], [tPro + .2, 1]]),
        dict(tipo="hechizos_cero", A=1.7, t1=tTo2, items=[dict(u=I_[0], v=I_[1], dy=4.2, tipo="hielo", t=tApr - .1, apaga=tTo2 + 9)], vuelve="el hechizo que aprende Illia, este sí prende"),
        *[dict(tipo="huella_ficha", color="rojo", gltf=MT + "craneo.glb", altoG=.85, frente=165, A=2.0, camina=[[tLan - .5 + .12 * i, *q], [g1, *q]], t0=tLan - .5 + .12 * i, t1=g1 + 1, huellas=False, realce=.8, hielo=[[paso(q) - .05, 0], [paso(q) + .25, 1]], tumba=[[paso(q), 0], [paso(q) + .35, 74 - 20 * i]], vuelve="los enemigos: los tres caen con la misma tormenta") for i, q in enumerate((E1, E2, E3))],
        dict(tipo="tormenta_hielo", camina=tr, r=2.5, dy=1.7, t0=tTo2 - .3, t1=tTi + 1.3,
             estrella="«la tormenta atraviesa a los enemigos, y te atraviesa a ti» → la ventisca de Illia barre a los tres esqueletos, deja el suelo escarchado y sigue de largo hasta congelarte → tormenta_hielo (capa nueva) → principio 2"),
        TU([[tLan - .3, *Q(X, 10.6, 4.0)], [tTo2, *Y_], [tFre, *Y_], [g1, *Q(Y_, -.5, -.1)]], tLan - .3, g1 + 1, A=2.3, hielo=[[tTi + .1, 0], [tTi + .4, .9], [g1, .9]], mira=[[tLan, -70], [tTi, -70], [tMed, -35], [g1, -20]], rojo=None),
        dict(tipo="tormenta_hielo", camina=[[tEsp - .1, *Q(I_, 1.0, .2)], [tHie + .1, *Q(Y_, -1.0, 0)], [tFre + .4, *Q(Y_, 6, 1.6)]], r=2.1, dy=1.7, t0=tEsp - .1, t1=tFre + .3, vuelve="la lanza a cada rato: segunda tormenta"),
        LT("JUSTO EN MEDIO", "runa", "zoom", *Q(X, -.4, 5.0), .4, tMed - .15, tFre, 52),
        dict(tipo="contador", u=Y_[0], v=Y_[1], dy=5.2, A=1.9, corre=True, valor=[[tFre, 100], [tAgu + .3, 0]], sub="AGUANTE", color="#8dffb0", borde="#5fae6a", t0=tFre - .1, t1=g1 + 1, vuelve="tu aguante cae a cero"),
        LT("TU PROPIA ESCOLTA", "piedra", "zoom", *Q(X, 4.6, 7.6), .4, tPro - .1, g1 + 1, 50)]
    c = lambda t, x, z, **q: dict(t=t, u=Q(X, x, z)[0], v=Q(X, x, z)[1], **q)
    cam = [c(g0, -1, -1, dist=40, incl=52, giro=30), c(tDem, -5.4, -2.6, sobre=2.4, dist=19, incl=27, giro=25), c(V1[0], -5.4, -2.0, sobre=2.4, dist=16, incl=23, giro=16), c(V1[1], -3.6, -1.6, sobre=2.0, dist=18, incl=27, giro=10), c(tTo2, -1.4, -.4, sobre=1.6, dist=19.5, incl=29, giro=0), c(tEne, .8, .2, sobre=1.6, dist=18, incl=27, giro=-9),
           c(tTi + .3, 1.6, 1.0, sobre=1.6, dist=19.8, incl=27.5, giro=-14), c(V2[1], .6, .8, sobre=1.8, dist=21.5, incl=29, giro=-24), c(tFre, .9, 1.0, sobre=2.1, dist=20.5, incl=27, giro=-17), c(g1, .7, 1.2, sobre=2.2, dist=18.5, incl=26, giro=-7)]
    VENTANAS["at_p8"] = [V1 + [a], V2 + [b]]
    SFX["at_p8"] = [(g0 + .1, "piedra_sube", .16), (tApr, "hielo", .12), (tLan, "huesos", .10), (tTo2 - .3, "ventisca", .24), (tAt1 + .4, "huesos", .22), (tEne + .2, "huesos", .18), (tTi + .1, "hielo", .26), (tHie, "hielo", .20), (tFre + .1, "latido", .3), (tPro, "golpe", .24)]
    toma("at_p8", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.28, sol=[-30, 26, 26], noche=[[g0, 0], [tTor, .2], [tTo2, .35], [g1, .3]],
         estrella="«atraviesa a los enemigos, y te atraviesa a ti» → tormenta de hielo que barre a todos y te congela → tormenta_hielo (capa nueva) → principio 2")


# ======================================================================= at_p7 · Vigilancia
# «Si lo despides, o lo dejas esperando más de dos días, vuelve al establo. Y para recuperarlo, pagas otra vez las quinientas.»
# El establo de Markarth; ★ la CORREA de cuero del poste se estira, se tensa al rojo y de un tirón devuelve al perro al establo; caen otras 500.
def at_p7():
    k = "p7_2"; g0, g1 = F(k) - .1, E(k) + .35
    tDsp, tDej, tEsp, tMas, tDos, tDia, tVue, tEst, tRec, tPag, tOtr, tQui = W(k, "despides"), W(k, "dejas"), W(k, "esperando"), W(k, "mas"), W(k, "dos"), W(k, "dias"), W(k, "vuelve"), W(k, "establo"), W(k, "recuperarlo"), W(k, "pagas"), W(k, "otra"), W(k, "quinientas")
    X = [.165, .520]; losa, pol = ISLA(X[0], X[1], 7.6, g0 + .05, g1 + 2, brillo="#ffcf9a", alto=.8, sem=9, ex=1.55)
    PO = Q(X, -3.9, .8); L_ = Q(X, 6.4, 2.6)
    pe = [[g0 + .6, *Q(X, -3.0, 1.8)], [tDej - .2, *Q(X, 4.6, 2.2)], [tEsp, *L_], [tVue - .12, *L_], *[[mezcla(tVue - .1, tEst + .1, q), *Q(X, x, z)] for q, x, z in ((.12, 5.6, 1.4), (.35, 3.4, .1), (.65, .4, -.1), (.85, -1.6, .8), (1, -2.6, 1.7))], [g1, *Q(X, -2.6, 1.7)]]
    yo = [[g0 + .6, *Q(X, 2.9, 2.8)], [tDej - .1, *Q(X, 8.0, 2.4)], [tEsp + .4, *Q(X, 15.5, 1.4)], [tVue + .3, *Q(X, 15.5, 1.4)], [tQui - .2, *Q(X, 2.6, 2.4)], [g1, *Q(X, 2.6, 2.4)]]
    capas = [PAPEL(gris=.2), losa, *MONTE(pol, g0 + .3, [(*Q(X, x, z), 3.0) for x, z in ((-6, -3), (-3, 1), (0, 2), (4, 2), (7, 3), (10, 4), (0, 6))], n=22, semilla=15, rocas=12),
        polvo(g0 + .1, .9, poligono=pol, n=60, trozos=14, tam=1.3, vel=1.2, sube=1.0, semilla=33),
        M3("establo", *Q(X, -6.4, -3.8), g0 + .25, g1 + 1, ancho=8.6, giro=0, realce=True, mancha=6.5), *UT(X, g0 + .5, g1 + 1, ("heno", -.4, -3.2, 1.7, 20), ("heno", 1.2, -3.9, 1.7, 80, dict(vuelve="pacas del establo")), ("barril", -1.6, -2.2, .8, 0), ("cubo", -2.6, -1.0, .7, 0)),
        LT("ESTABLOS DE MARKARTH", "placa", "clavo", *Q(X, -5.4, 5.0), .4, g0 + .45, tDej + .35, 48),
        dict(tipo="huella_ficha", gltf=MT + "perro.glb", color="hueso", altoG=.84, frente=180, A=2.5, nombre="VIGILANCIA", sub="TOPE 50", camina=pe, t0=g0 + .6, t1=g1 + 1, pisada="pata", rojo=[[tMas, 0], [tDia, 1]], realce=.9, paso=1.3,
             estrella="«si lo dejas esperando más de dos días, vuelve al establo» → el reloj de días pasa de 2 a 3, el perro se pone rojo, da media vuelta y se regresa solo por otro camino de huellas → contador + rastro de patas → principio 2"),
        TU(yo, g0 + .6, g1 + 1, A=2.1, dy=escalon(yo, pol)),
        dict(tipo="contador", u=Q(X, 4.0, 2.6)[0], v=L_[1], dy=5.6, A=1.9, valor=[[tEsp - .1, 0], [tMas - .1, 2], [tDia - .05, 3]], sub="DÍAS", t0=tEsp - .1, t1=tVue + .4, vuelve="el reloj de los dos días"),
        polvo(tEst - .05, .8, poligono=_disco(*Q(X, -2.4, 1.8), 1.6), n=40, trozos=12, tam=1.1, vel=1.5, sube=1.0, semilla=44),
        *[M3("bolsa_monedas", *Q(X, -.4 + 1.1 * i, 2.9 - .3 * i), tPag - .1 + (tOtr - tPag + .25) * i, g1 + 1, ancho=1.3, giro=20 + 90 * i, entra="cae", mancha=1.0, posa="las 500 otra vez", vuelve="se paga dos veces: es la frase") for i in (0, 1)],
        LT("VUELVE AL ESTABLO", "cinta", "escribe", *Q(X, 4.4, 5.0), .4, tEst - .25, tPag - .25, 48),
        LT("OTRAS 500 MONEDAS", "oro", "sube", *Q(X, 4.0, 6.2), .4, tOtr - .1, g1 + 1, 56)]
    c = lambda t, x, z, **q: dict(t=t, u=Q(X, x, z)[0], v=Q(X, x, z)[1], **q)
    cam = [c(g0, -2, 0, dist=38, incl=50, giro=-10), c(tDsp, -2.4, 0, sobre=1.8, dist=19.5, incl=30, giro=-4), c(tEsp, 2.8, 1.4, sobre=1.7, dist=20.5, incl=27, giro=14), c(tDia, 3.0, 1.6, sobre=1.8, dist=19, incl=25, giro=24), c(tEst, -1.6, 1.2, sobre=1.6, dist=16.5, incl=26, giro=10), c(tPag, -.6, 1.6, sobre=1.7, dist=18.5, incl=28, giro=-6), c(g1, -.4, 2.0, sobre=1.6, dist=19, incl=31, giro=-12)]
    SFX["at_p7"] = [(g0 + .1, "piedra_sube", .16), (tDsp, "ladrido", .22), (tDia - .05, "aviso", .26), (tDia + .1, "gemido", .22), *[(tVue + .13 * i, "paso_" + "ab"[i % 2], .16) for i in range(7)], (tEst + .1, "ladrido", .2), (tPag, "monedas", .26), (tOtr + .15, "monedas", .32)]
    toma("at_p7", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.26, sol=[-24, 28, 32],
         estrella="«más de dos días, vuelve al establo» → el reloj llega a 3, el perro se pone rojo y se regresa solo, dejando un segundo rastro de patas → principio 2")


# ======================================================================= at_p6 · Eola
# «Y después de todo eso, Eola se queda muda. Le pides algo, y no suena nada. Su tipo de voz no tiene grabadas las frases de seguidora.»
# ★ las VOCES se ven: de ti salen barras de oro que vibran hasta ella; de vuelta, una línea roja plana. Cámara: de lado, siguiendo la voz de ida y la nada de vuelta.
def at_p6():
    k = "p6_2"; g0, g1 = F(k) - .1, E(k) + .35
    tDes, tEol, tMud, tPid, tNo, tNad, tTip, tVoz, tNo2, tGra, tFra, tSeg = W(k, "despues"), W(k, "eola"), W(k, "muda"), W(k, "pides"), W(k, "no"), W(k, "nada"), W(k, "tipo"), W(k, "voz"), W(k, "no", 1), W(k, "grabadas"), W(k, "frases"), W(k, "seguidora")
    X = [.215, .600]; losa, pol = ISLA(X[0], X[1], 6.8, g0 + .05, g1 + 2, brillo="#ffb79a", alto=.8, sem=11, ex=1.6)
    Y_, E_ = Q(X, -5.6, 1.4), Q(X, 5.4, 1.4)
    capas = [PAPEL(gris=.2), losa, *MONTE(pol, g0 + .3, [(*Q(X, x, z), 2.8) for x, z in ((-6, 1), (-3, 1), (0, 1), (3, 1), (6, 1), (0, 5), (-4, 4), (4, 4))], n=20, semilla=25, rocas=8),
        polvo(g0 + .1, .9, poligono=pol, n=60, trozos=14, tam=1.3, vel=1.2, sube=1.0, semilla=53),
        *UT(X, g0 + .4, g1 + 1, ("mesa_alquimia", 1.6, -4.2, 2.6, 0), ("candelabro", -2.2, -4.0, 1.1, 0), ("candelabro", 4.4, -4.2, 1.1, 0, dict(vuelve="candelabros de su santuario")), ("craneo", -.2, -3.4, .7, -20), ("cuenco_mara", 7.4, -2.4, 1.4, 0), ("huesos_colgados", -5.2, -3.8, 2.4, 0)),
        dict(tipo="luz", u=X[0], v=Q(X, 0, -3)[1], dy=3, color="#ff9a5a", intensidad=[[g0, 0], [g0 + 1, 30], [g1, 24]], dist=12, decae=1.5),
        TU([[g0 + .6, *Q(Y_, -4, .6)], [tEol, *Y_], [g1, *Y_]], g0 + .6, g1 + 1, A=2.3, mira=[[g0, 60], [g1, 60]]),
        SEG("eola", "EOLA", 30, [[tEol - .3, *E_], [g1, *E_]], tEol - .3, g1 + 1, A=2.7, entra="cae", rojo=[[tMud - .1, 0], [tMud + .2, 1]]),
        LT("MARKARTH", "cartel", "gira", *Q(X, -1.0, 5.2), .4, g0 + .5, tMud - .1, 48),
        LT("MUDA", "tinta", "rebote", *Q(X, .7, 3.6), .4, tMud - .1, tTip, 60),
        dict(tipo="onda_voz", a=[*Q(Y_, 1.7, -.2), 3.0], b=[*Q(E_, -1.7, -.2), 3.0], fuerza=[[tPid, 1], [tNo, 1]], avance=[[tPid - .3, 0], [tNo - .1, 1.15]], color="#ffc64a", n=40, alto=2.2, t0=tPid - .3, t1=tNo + .5, ancho=.13,
             estrella="«le pides algo, y no suena nada» → tu voz viaja como barras de oro que vibran; la suya vuelve como una línea roja plana → onda_voz (capa nueva) → principio 2"),
        dict(tipo="onda_voz", a=[*Q(E_, -1.7, .5), 2.4], b=[*Q(Y_, 1.7, .5), 2.4], fuerza=0, avance=[[tNo, 0], [tNad + .5, 1.15]], color="#ff4a32", n=40, alto=1, t0=tNo, t1=g1 + 1, ancho=.13, semilla=9, vuelve="la respuesta: nada"),
        dict(tipo="contador", u=Q(X, 0, 0)[0], v=Q(X, 0, 1.6)[1], dy=4.6, A=2.4, valor=[[tGra - .2, 0]], sub="FRASES GRABADAS", color="#ff8a6a", borde="#ff5a40", t0=tGra - .2, t1=g1 + 1, vuelve="cero frases")]
    c = lambda t, x, z, **q: dict(t=t, u=Q(X, x, z)[0], v=Q(X, x, z)[1], **q)
    cam = [c(g0, 0, -1, dist=36, incl=52, giro=14), c(tEol, .6, .9, sobre=1.4, dist=21, incl=27, giro=20), c(tMud, 2.4, 1.4, sobre=1.4, dist=17.5, incl=24, giro=16), c(tPid + .2, -1.6, .4, sobre=2.0, dist=17, incl=22, giro=-10), c(tNad, .6, .4, sobre=2.0, dist=18, incl=22, giro=-4), c(tGra, 0, .4, sobre=2.4, dist=19, incl=24, giro=6), c(g1, 0, .7, sobre=2.4, dist=17.5, incl=22, giro=-2)]
    SFX["at_p6"] = [(g0 + .1, "piedra_sube", .16), (tEol, "golpe", .18), (tMud, "fallo", .26), (tPid - .2, "tension", .24), (tNad, "fallo", .24), (tGra, "golpe", .24)]
    toma("at_p6", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.26, sol=[-24, 24, 30], noche=[[g0, .1], [tEol, .4], [g1, .45]],
         estrella="«no suena nada» → tu voz son barras de oro que vibran, la suya una línea plana → onda_voz (capa nueva) → principio 2")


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
    """render/<n>_sfx.json: [{t (s LOCAL en que se dispara el archivo), sonido (ruta), volumen}]; lo que cae dentro de un clip real se quita"""
    f = os.path.join(AQUI, "sfx", "picos.json"); P = json.load(open(f)) if os.path.exists(f) else {}; g0, g1 = LISTA[n]; L = []
    for t, s, v in sorted(SFX.get(n, []), key=lambda q: float(q[0])):
        if any(float(a) - .1 < float(t) < float(b) - .1 for a, b, _ in VENTANAS.get(n, [])): continue
        x = float(t) - g0 - (0 if s in LARGOS else P.get(s, 0))
        L.append(dict(t=round(max(0, x), 3), sonido=f"videos/tes_seguidores_nunca/atlas/sfx/listo/{s}.wav", volumen=v))
    os.makedirs(os.path.join(AQUI, "render"), exist_ok=True)
    json.dump(L, open(os.path.join(AQUI, "render", n + "_sfx.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def main():
    ped = sys.argv[1:] or list(TOMAS)
    pl = os.path.join(AQUI, "tomas", "_lista.json"); pv = os.path.join(AQUI, "tomas", "_ventanas.json")
    vl = json.load(open(pl, encoding="utf-8")) if os.path.exists(pl) else {}
    vv = json.load(open(pv, encoding="utf-8")) if os.path.exists(pv) else {}
    for n in ped:
        TOMAS[n]()
        print(f"  {n:10s} {LISTA[n][0]:7.2f}-{LISTA[n][1]:7.2f}  {LISTA[n][1] - LISTA[n][0]:5.2f} s  clips {[[round(float(a), 2), round(float(b), 2)] for a, b, _ in VENTANAS.get(n, [])]}")
        esc_sfx(n)
    vl.update(LISTA); vl = {k: v for k, v in sorted(vl.items(), key=lambda q: q[1][0]) if k in TOMAS}
    vv.update({n: [[round(float(a), 3), round(float(b), 3), k] for a, b, k in VENTANAS.get(n, [])] for n in ped}); vv = {k: v for k, v in vv.items() if k in TOMAS and v}
    json.dump(vl, open(pl, "w", encoding="utf-8"), indent=1); json.dump(vv, open(pv, "w", encoding="utf-8"), indent=1)
    json.dump([dict(id=k, de=v[0], a=v[1], mp4=f"videos/tes_seguidores_nunca/atlas/render/{k}.mp4") for k, v in vl.items()], open(os.path.join(AQUI, "_lista.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA.update(vl); parejas_repetidas()
    t = sum(b - a for a, b in vl.values()); q = sum(b - a for l in vv.values() for a, b, _ in l); T = TL.get("total") or max(E(k) for k in FRASES)
    ini = sum(max(0, min(b, .35 * T) - a) for a, b in vl.values())
    print(f"  tomas {t:.1f} s − clips {q:.1f} = {t - q:.1f} s a la vista = {100 * (t - q) / T:.1f} % de {T:.0f} s · en el primer 35 %: {100 * ini / t:.0f} % · fin {max(b for _, b in vl.values()) / T * 100:.0f} %")


if __name__ == "__main__":
    main()
