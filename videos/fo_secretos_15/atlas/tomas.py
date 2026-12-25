# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D (Pip-Boy) de «Los 15 SECRETOS de Fallout que se te pasaron» (Radio Yermo, 24-dic-2026).
Andamiaje de videos/fo_armas_nunca/atlas/tomas.py; las TOMAS son nuevas. Piso de calidad §R73 + acabado PRO/AAA (atlas3d_capas §12-§13).
Escenarios reales a la medida de los actores (pueblos.py) y personajes animados del juego (personas.py): decorado y gente guardan la
proporción del juego (persona = 128 unidades). Cada toma en SEGUNDOS GLOBALES anclados a las PALABRAS de la voz (`../timeline.json`).
  python atlas/tomas.py                → atlas/tomas/*.json + _lista.json + _hud.json + _ventanas.json + _eventos2d.json
  SIN_MEJORAS=1 python atlas/tomas.py  → las mismas sin el acabado PRO/AAA (prueba con/sin)
"""
import json
import math
import os
import re
import unicodedata

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/fo_secretos_15"
W_, H_ = 1920, 1080

_TLP = os.path.join(V, "timeline.json")
PROV = not os.path.exists(_TLP)                    # 24-dic: mientras no haya timeline.json, tiempos estimados con las tomas de voz (_tl_prov.py)
TL = json.load(open(os.path.join(AQUI, "_tl_prov.json") if PROV else _TLP, encoding="utf-8"))
FR = {f["key"]: f for e in TL["escenas"] for f in e.get("frases", [])}
ESC = {e["id"]: e for e in TL["escenas"]}
L = {k: v["uv"] for k, v in json.load(open(os.path.join(AQUI, "mapas", "lugares.json"), encoding="utf-8")).items()}
# fuera del mapa (para flechas que salen del Mojave): u,v fuera de [0,1] · area_51 corregida el 3-dic (al NNO del Strip, director T8)
FUERA = {"shady_sands": [-.32, .62], "los_angeles": [-.3, 1.15], "area_51": [.10, -.47], "colorado": [1.4, .15],
         "zion": [1.32, -.1]}

# 15-dic (excepción a §R54): paleta, cámara, HUD y rótulos COMPARTIDOS en estilo_comun.json → la respuesta del usuario sobre
# T1 se aplica ahí y llega a las 11 tomas sin reescribirlas
ESTILO = json.load(open(os.path.join(AQUI, "estilo_comun.json"), encoding="utf-8"))
_PAL = ESTILO["paleta"]
ÁMBAR = AMBAR = _PAL["AMBAR"]
ROJO, CIAN, ACERO, OXIDO, NARANJA, ACIDO, MAGENTA, FOSFORO = (_PAL[k] for k in ("ROJO", "CIAN", "ACERO", "OXIDO", "NARANJA",
                                                                                 "ACIDO", "MAGENTA", "FOSFORO"))
_CAM = ESTILO["camara"]


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def F(k):
    """inicio GLOBAL de la frase k (p. ej. 'c3_2')."""
    return FR[k]["t0"]


def E(k):
    """fin GLOBAL de la frase k."""
    return FR[k]["t1"]


def W(k, pal, n=0):
    """inicio GLOBAL de la n-ésima palabra de la frase k que empieza por `pal` (sin acentos)."""
    p = _n(pal)
    hits = [w["s"] for w in FR[k]["words"] if _n(w["w"]).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"{k}: no está «{pal}» ({FR[k]['texto'][:60]}…)")
    return hits[n]


def WE(k, pal, n=0):
    p = _n(pal)
    hits = [w["e"] for w in FR[k]["words"] if _n(w["w"]).startswith(p)]
    return hits[n]


def circulo(c, r, n=28):
    return [[round(c[0] + r * math.cos(a), 4), round(c[1] + r * math.sin(a), 4)] for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def ovalo(c, ru, rv, n=36, giro=0.0):
    g = math.radians(giro)
    out = []
    for a in np.linspace(0, 2 * math.pi, n, endpoint=False):
        x, y = ru * math.cos(a), rv * math.sin(a)
        out.append([round(c[0] + x * math.cos(g) - y * math.sin(g), 4), round(c[1] + x * math.sin(g) + y * math.cos(g), 4)])
    return out


def a_lo_largo(pts, s):
    """punto a la fracción s (0-1) del largo de una polilínea."""
    P = np.array(pts, float)
    seg = np.hypot(*(P[1:] - P[:-1]).T); acu = np.concatenate([[0], np.cumsum(seg)]); s = min(max(s, 0), 1) * acu[-1]
    i = min(int(np.searchsorted(acu, s, side="right")) - 1, len(seg) - 1)
    k = (s - acu[i]) / max(seg[i], 1e-9)
    q = P[i] + (P[i + 1] - P[i]) * k
    return [round(float(q[0]), 4), round(float(q[1]), 4)]


LISTA, HUD = {}, {}
VENTANAS = {}   # toma → [[a, b, beat], …] (GLOBALES): ahí efectos.py aparta la toma y se ve el clip real de debajo (U13)


def toma(nombre, g0, g1, capas, camara, hud=(), **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo (incluye `crecer`, `t0`, `t1`).
    `hud` = lista del CONTRATO DEL HUD (tiempos globales)."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c0 = c; c = dict(c)
        if c.get("tipo") == "modelo":
            # 19-dic §R78 (revisor aparte): la sombra del SOL caía lejos, en el mapa bajo la losa → todo se leía FLOTANDO.
            # Los modelos van sin sombra de sol y con mancha de contacto oscura pegada debajo (atlas.js sombraSol/manchaNegra).
            c.setdefault("sombraSol", c.pop("_sol", False)); c.setdefault("manchaNegra", True)
        for k in list(c):                                         # t0, t1, t, abre y TODA clave t_* (t_fig, t_falla, t_regla…) = hora
            if (k in ("t0", "t1", "t", "abre", "tNo", "tBaja") or k.startswith("t_")) and isinstance(c.get(k), (int, float)) and not isinstance(c[k], bool):
                c[k] = round(c[k] - g0, 3)
        if isinstance(c.get("manchas"), list):                    # charcos_sangre_er1: manchas [{u, v, t}] = hora
            c["manchas"] = [dict(m, t=round(m["t"] - g0, 3)) if isinstance(m.get("t"), (int, float)) else m for m in c["manchas"]]
        if isinstance(c.get("items"), list):
            c["items"] = [dict(it, t=round(it["t"] - g0, 3)) if isinstance(it.get("t"), (int, float)) else it for it in c["items"]]
        for k in ("relieve", "pinturaK", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "brilloK", "oscuro", "zoom",
                  "sat", "focoK", "quema", "marcha", "giro", "cuenta", "tenso", "tumba", "ritmo", "peligro", "yAbs"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        for q in ("anims",):                                       # [[t, clip, vel, bucle], …]
            if isinstance(c.get(q), list):
                c[q] = [[round(x[0] - g0, 3)] + list(x[1:]) for x in c[q]]
        if isinstance(c.get("golpes"), list):
            c["golpes"] = [round(x - g0, 3) for x in c["golpes"]]
        if isinstance(c.get("disparos"), list):                    # rayos: t0/t1 de cada bala
            c["disparos"] = [{k: (round(v - g0, 3) if k in ("t0", "t1", "t") else v) for k, v in d.items()} for d in c["disparos"]]
        if c.get("tipo") == "pro":                                 # cualquier lista de claves [[t, x], …] a cualquier profundidad
            def _p(v):
                if isinstance(v, dict):
                    return {k: _p(x) for k, x in v.items()}
                if isinstance(v, list) and v and isinstance(v[0], list) and len(v[0]) == 2:
                    return [[round(a - g0, 3), b] for a, b in v]
                return v
            c = {k: _p(v) for k, v in c.items()}
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        if c.get("tipo") == "ambiente":                           # 20-dic (revisor T6): cielo.op y niebla.densidad iban en hora GLOBAL
            for sub in ("cielo", "niebla", "sol", "luz"):            # → claves() devolvía siempre el 1.er valor y nunca oscurecía
                if isinstance(c.get(sub), dict):
                    c[sub] = {k: ([[round(a - g0, 3), b] for a, b in v] if isinstance(v, list) and v and isinstance(v[0], list) else v)
                              for k, v in c[sub].items()}
        if c.get("tipo") in ("modelo", "haz") and isinstance(c.get("camina"), list):   # [[t, u, v], …]
            c["camina"] = [[round(p[0] - g0, 3)] + list(p[1:]) for p in c["camina"]]
        if c.get("tipo") == "jugador_md1" and isinstance(c.get("ruta"), list):   # ruta [[t, u, v], …] en tiempo local
            c["ruta"] = [[round(p[0] - g0, 3)] + list(p[1:]) for p in c["ruta"]]
        if c.get("tipo") == "nidos_nv":                           # puntos = [u, v, t, huevos]
            c["puntos"] = [[p[0], p[1], round(p[2] - g0, 3)] + list(p[3:]) for p in c["puntos"]]
            if isinstance(c.get("rey_t"), (int, float)):
                c["rey_t"] = round(c["rey_t"] - g0, 3)
        if c.get("tipo") == "destellos_horizonte":                 # 18-dic (revisor): `abre` aquí es el ABANICO en grados, no una hora,
            c["abre"] = c0.get("abre", c.get("abre"))              # y `tiempos` sí son horas (los destellos salían 6,8 s tarde)
            if isinstance(c.get("tiempos"), list):
                c["tiempos"] = [round(x - g0, 3) for x in c["tiempos"]]
        if c.get("tipo") == "estela_ast" and isinstance(c.get("pts"), list):   # pts [[t, u, v, h], …] (18-dic: estelas de aviones)
            c["pts"] = [[round(p[0] - g0, 3)] + list(p[1:]) for p in c["pts"]]
        if c.get("tipo") in ("figuras_nv", "chevrones_nv"):                         # puntos = [u, v, t]: el 3.º es tiempo
            c["puntos"] = [[p[0], p[1], round(p[2] - g0, 3)] for p in c["puntos"]]
        return c
    for k in ("desenfoque",):
        if isinstance(EX.get(k), list):
            EX[k] = [[round(a - g0, 3), b] for a, b in EX[k]]
    EX.setdefault("fondo", "#010603")
    EX.setdefault("sol", [45, 30, -60]); EX.setdefault("mide_dy", True)
    capas = list(capas) + acabado(nombre, EX, g0)
    r_ = _CAM.get("ritmo", 1.0)
    if r_ < 1 and len(camara) > 1:      # cámara más ágil: cada movimiento dura r_ de su tramo y el resto se queda quieta
        cs = sorted(camara, key=lambda k: k["t"])
        camara = [cs[0]]
        for a_, b_ in zip(cs, cs[1:]):
            th = round(b_["t"] - (b_["t"] - a_["t"]) * r_, 3)
            if th - a_["t"] > .05:
                camara.append(dict(a_, t=th))
            camara.append(b_)
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]
    HUD[nombre] = [dict(h) for h in hud]


def MAPA(**kw):
    c = dict(tipo="mapa", textura=f"{R}/atlas/mapas/mojave_pip.jpg", segs=64, relieve=0, orla=0, falda="#020a04")
    c.update(kw)
    return c


def cam(t, u, v, dist, incl, giro=0):
    """clave de cámara; dist/incl/giro pasan por estilo_comun.json["camara"] (neutro = 1, 0, 1)."""
    return dict(t=round(t, 3), u=u, v=v, dist=round(dist * _CAM["dist_k"], 3), incl=max(-10, min(85, incl + _CAM["incl_suma"])),
                giro=round(giro * _CAM["giro_k"], 2))


def anclas(**kw):
    """id → [u, v, alto] (alto por defecto .6) para los marcadores del HUD (`.anclas.json` del render)."""
    return {k: [v[0], v[1], v[2] if len(v) > 2 else .6] for k, v in kw.items()}


def polvo(t0, dur=.9, **kw):
    """`punto` [u, v] con `radio` en unidades del motor (el motor lo quiere en fracción del mapa)."""
    if "punto" in kw:
        p = kw.pop("punto"); kw.update(u=p[0], v=p[1], radio=round(kw.get("radio", 1.0) / 100, 5), trozos=0)     # los terrones del motor miden .16 u: a escala de persona son peñascos
    return dict(tipo="polvo", t0=round(t0, 3), dur=dur, **kw)


def LOSA(pol, tramos, elev=.8, grosor=.45, brillo=FOSFORO, ancla=None, tinte=None, tinteK=None, brilloAncho=.38, **kw):
    """losa que sube en cada (t_sube, t_baja) — t_baja None = hasta el final — con glow y polvo por el borde."""
    E_, S_, O_ = [], [], []
    for a, b in tramos:
        E_ += [[a, 0], [a + .8, elev]]; S_ += [[a - .1, 0], [a + .35, 1]]; O_ += [[a - .1, 0], [a, 1]]
        if b is not None:
            E_ += [[b, elev], [b + .7, 0]]; S_ += [[b + .5, 1], [b + 1.1, 0]]; O_ += [[b + 1.0, 1], [b + 1.2, 0]]
    c = dict(tipo="losa", poligono=pol, tinteK=.03, grosor=grosor, elev=E_, sale=S_, op=O_, brillo=brillo, brilloAncho=brilloAncho,
             canto=kw.pop("canto", "#1a5a28"), **kw)   # 20-dic: canto propio (T4: el oscuro se asomaba como puntos en el filo)          # 19-dic (revisor): con #04200c el canto lejano salía como puntitos negros
    if tinte:
        c["tinte"] = tinte
    if tinteK is not None:
        c["tinteK"] = tinteK
    if ancla:
        c["ancla"] = ancla
    out = [c]
    for a, _ in tramos:
        out.append(polvo(a, .8, poligono=pol, n=34, trozos=0, tam=.7, vel=.6, sube=.5, color="#4f9a5c", semilla=int(a * 7) % 97))
    return out


def nova(t0, uv, t1=None, radio=1.4, color=ACIDO, cada=1.2, intensidad=30, dy=.05):
    return dict(tipo="nova", u=uv[0], v=uv[1], radio=radio, color=color, t0=round(t0, 3), t1=round(t1 if t1 else t0 + 1.05, 3),
                cada=cada, intensidad=intensidad, dy=dy)


def flecha(de, a, t0, color, dur=1.2, ancho=1.0, arco=4.0, curva=.12, **kw):
    return dict(tipo="flecha", de=de, a=a, t0=round(t0, 3), dur=dur, color=color, ancho=ancho, arco=arco, curva=curva, **kw)


def ruta(pts, t0, dur, color="#a8ffb8", ancho=.13, **kw):
    c = dict(tipo="ruta", ruta=pts, t0=round(t0, 3), dur=dur, color=color, borde="#05210c", ancho=ancho, guion=.5, hueco=.35,
             punta=False, puntaColor="rgba(200,255,210,1)", puntaColor2="rgba(60,255,110,0)")
    c.update(kw)
    return c


def luz_flash(t, uv, color=NARANJA, pico=260, y=4):
    return dict(tipo="luz", xyz=[round((uv[0] - .5) * 100, 2), y, round((uv[1] - .5) * 100, 2)], color=color, dist=40, decae=1.4,
                intensidad=[[t - .01, 0], [t + .06, pico], [t + .9, 0]])


def vuelo(gltf, ks, frente, tumba=None, estela=None, sombra=None, **kw):
    """18-dic §R78: un avión/vertibird del juego que VUELA por `ks` = [[t, u, v, h], …] (h = altura sobre el papel): la nariz sigue
    el rumbo de cada tramo (`frente` según dónde trae la nariz el .glb, ver CARR), `tumba` = cabeceo, y su ESTELA en el aire
    (estela_ast) con la misma trayectoria si `estela` = dict(color, ancho, …)."""
    # sombra = (altura del suelo, tamaño): mancha en el SUELO bajo el avión (atlas.js `sombraSuelo`), para que no se lea flotando
    if sombra is not None:
        kw = dict(kw, sombraSuelo=sombra[0], mancha=sombra[1])
    c = [dict(tipo="modelo", gltf=gltf, u=ks[0][1], v=ks[0][2], frente=frente, **({} if sombra is not None else {"mancha": False}),
              camina=[[k[0], k[1], k[2]] for k in ks], dy=[[k[0], k[3]] for k in ks], **({"tumba": tumba} if tumba else {}), **kw)]
    if estela is not None:
        e = dict(tipo="estela_ast", pts=[list(k) for k in ks], color="#e8f4ec", ancho=.05, guion=0, cola=2.5, cabeza=False)
        e.update(estela)
        c.append(e)
    return c


M = .4          # cada toma se renderiza .4 s de más a cada lado para el fundido con lo de alrededor (efectos.py: solape .6)


# ---------------------------------------------------------------------------------------- material común
MF = "/videos/_kit_atlas3d/modelos_fo/"
EXV, EXH, EXU = 22, 14, 3.0        # (mapas del Mojave) exageración sobre la escala del relieve: vehículos, personas, utilería
ESC_V, ESC_H = .0028, .005         # 17-dic §R78: escala ABSOLUTA de los .glb de modelo.py (unidades del juego): camión ≈ 0,8 u, persona ≈ 0,38 u


def DIO(n):
    """diorama: relieve REAL (LAND del .esm) + su polígono (pueblos.py → diorama/<n>_*)."""
    d = json.load(open(os.path.join(AQUI, "diorama", f"{n}.json"), encoding="utf-8"))
    d["pol"] = json.load(open(os.path.join(AQUI, "diorama", f"{n}_pol.json"), encoding="utf-8"))
    d["n"] = n
    return d


def capa_dio(D, rel, op, pinturaK, roca="#6e5c49", textura=None):
    return dict(tipo="diorama", caja=D["caja"], textura=textura or f"{R}/atlas/mapas/mojave_pip.jpg", altura=f"{R}/atlas/diorama/{D['n']}_alt.png",
                alturaFina=f"{R}/atlas/diorama/{D['n']}_alt16.png", pintura=f"{R}/atlas/diorama/{D['n']}_" + ("pin2.jpg" if os.path.exists(os.path.join(AQUI, "diorama", f"{D['n']}_pin2.jpg")) else "pin.png"), aguaMapa=f"{R}/atlas/diorama/{D['n']}_agua.png", poligono=D["pol"],
                alto=D["alto"], zocalo=D["zocalo"], exagera=1.0, suavizar=.8, borde=1.6, segs=560, estratos=1.2, roca=roca, paredK=1,
                relieve=rel, pinturaK=pinturaK, op=op)


def alto_dio(D, z):
    return round(D["zocalo"] + D["escala"] * D["estiraY"] * (z - D["hmin"]), 3)


_AMJ = json.load(open(os.path.join(AQUI, "mapas", "afin_mojave.json"), encoding="utf-8"))["_M"]


def uv_mj(x, y):
    """coordenadas de WastelandNV (FalloutNV.esm) → u, v del mapa del Pip-Boy del Mojave (afín de los marcadores)."""
    return [round(x * _AMJ[0][0] + y * _AMJ[1][0] + _AMJ[2][0], 5), round(x * _AMJ[0][1] + y * _AMJ[1][1] + _AMJ[2][1], 5)]




# ---------------------------------------------------------------------------------------- ayudantes de fo_secretos_15
SIN = os.environ.get("SIN_MEJORAS") == "1"
PRO_TOMA = {}
SOL = {}                  # toma → claves [[t global, [x, y, z]], …] del sol (la sombra larga del Forastero en T4)


def acabado(nombre, EX, g0):
    """capa `pro` + AAA sobrio (atlas3d_capas §13, estilo_atlas3d §14.1). SIN_MEJORAS=1 = como fo_armas_nunca."""
    EX.setdefault("ambientacion", True)
    EX["modulos"] = [f"{R}/atlas/capas_s15.js"]
    if SIN:
        return []
    EX["modulos"].insert(0, "/nucleo/atlas3d/capas_pro.js")
    EX.update(calidad="aaa", tonemap=True, bloomUmbral=.77, bloomRadio=15, bloom=.2,
              ambientacion=dict(tinte=[1.0, 1.0, 1.0], sat=.93, contraste=1.03, solTinte=.05, ao=.42, sol=1.16, relleno=.68, tonemap=True,
                                rim=dict(color="#cfe6c0", int=.45)))
    p = dict(tipo="pro", muestras=24, sombraNubes=.15, sol=SOL.get(nombre) or [[g0, list(EX["sol"])]], viento=dict(dir=[-.8, .3], fuerza=.04, vel=1.0),
             niebla=dict(densidad=.004, base=0, alto=1.3, dia=1.0, color="#b9b28e", rayo="#ffe9c4", rayos=.25, max=90, grumos=.6, g=.55),
             lente=dict(obturador=.5, apertura=4.5, foco=1.0, sol=.012), bloom=dict(k=.22, umbral=.82, abre=.8), ao=.5, aoRadio=.3,
             color=dict(exposicion=1.18, contraste=1.05, sat=.98, vineta=.2, grano=.008, sombras="#e2efe0", luces="#fff3e0"))
    for k, v in PRO_TOMA.get(nombre, {}).items():
        p[k] = {**p[k], **v} if isinstance(p.get(k), dict) else v
    return [p]


def pt(S, x, y):
    """coordenadas del juego → u, v dentro de un escenario de pueblos.py (S = DIO(n) o dict con centro/uv/escala)."""
    e = S["escala"] / 100
    return [round(S["uv"][0] + (x - S["centro"][0]) * e, 5), round(S["uv"][1] - (y - S["centro"][1]) * e, 5)]


def claves_dio(tramos):
    REL, OPD, PIN = [], [], []
    for a, b in tramos:
        REL += [[a, 0], [a + .3, .3], [a + .8, .8], [a + 1.15, 1], [b - .05, 1], [b + .6, 0]]
        OPD += [[a - .05, 0], [a + .35, 1], [b + .05, 1], [b + .5, 0]]
        PIN += [[a + .25, 0], [a + 1.0, 1], [b - .3, 1], [b + .1, 0]]          # 25-dic: con .9 el mapa verde asomaba como manchas de pasto
    return REL, OPD, PIN


SECO = "vintageradio|burnedbook|harmonica"


def ESCENARIO(S, tramos, oculta=None, gltf=None, polv="#a98f74", semilla=5, pie=True, vuelve=None, pintado=False, suave=None, cruce=False):
    """el sitio real brota del mapa en cada tramo (a, b) y se hunde: relieve del .esm + todo lo construido + polvo."""
    REL, OPD, PIN = claves_dio(tramos)
    if pintado: PIN = [[tramos[0][0] - .1, 1], [tramos[-1][1] + .6, 1]]      # brota de la tierra_s15, no del mapa: sin pintura verde (T1 5.0 salía un manchón)
    out = [capa_dio(S, REL, OPD, PIN)]
    if (pintado if suave is None else suave): out[0]["sueloSuave"] = True      # 25-dic: lo de encima sube al paso de la malla (sin esto el tocón y la manta se enterraban .5 s)
    for i, (a, b) in enumerate(tramos):
        out.append(polvo(a + .1, 1.1, poligono=S["pol"], n=70, trozos=0, tam=.42, vel=.5, sube=.5, color=polv, op=.5, semilla=semilla + i))
        if pie:                                                            # pie=False: lo construido ya estaba en pie sobre el mapa (EN_MAPA) y el relieve sube debajo
            if not cruce:
                out.append(ciudad(S, gltf or S["n"], a + .2, b + .2, oculta=oculta, **({"vuelve": vuelve or "el MISMO sitio, que la voz vuelve a nombrar"} if i or vuelve else {})))
                continue
            o_ = "|" + oculta if oculta else ""                            # cruce: en tres capas del MISMO .glb: lo que ya estaba (.14 s), las rocas nuevas (.4 s) y lo chico (`SECO`, cambia de golpe: fundido salía doble)
            fin = [[b - .25, 1], [b + .18, 0]]
            for oc, op in ((f"rockcanyon|{SECO}{o_}", [[a + .68, 0], [a + .82, 1]]), (f"^(?!.*rockcanyon){o_}", [[a + .68, 0], [a + 1.1, 1]]), (f"^(?!.*({SECO})){o_}", [[a + .74, 0], [a + .75, 1]])):
                out.append(ciudad(S, gltf or S["n"], a + .68, b + .2, oculta=oc, entra="no", op=op + fin, vuelve="el MISMO sitio, por capas"))
    return out


_MED = dict(scrubwastes01=(107, 97, 76), dirtwastes01=(114, 102, 86), crackeddirtwastes01=(175, 166, 147), asphaltwasteland01=(68, 68, 61))      # tono medio de cada suelo del juego


def EN_MAPA(S, a, b, n=None, tierra=None, semilla=5, polv="#a98f74", tex="scrubwastes01", tam=1.5, tono=(146, 124, 88), baja=0, pausa=None, **kw):
    """24-dic (tope de 3D grande, U1): el sitio real de pie sobre el MAPA PLANO, sin relieve: sus piezas a ras (sec_<n>_llano, _aplana.py), su sombra
    y el suelo real del juego a ras (capa tierra_s15). tierra = (uv, rx, ry) en unidades del motor; baja = s antes de b en que la tierra se va (el relieve sube debajo)."""
    uv, rx, ry = tierra or (S["uv"], 1.6, 1.2)
    k_ = [o / m for o, m in zip(tono, _MED[tex])]; br = max(1, max(k_)); tono = "#" + "".join(f"{min(255, round(255 * q / br)):02x}" for q in k_)      # para que el suelo plano y el relieve sean del mismo color
    return [dict(tipo="tierra_s15", u=uv[0], v=uv[1], rx=rx, ry=ry, tex=f"{R}/atlas/texturas/{tex}.png", tam=tam, tono=tono, brillo=round(br, 3), semilla=semilla, t0=round(a, 3), op=[[a - .1, 0], [a + .3, 1]] + ([[pausa[0] + .6, 1], [pausa[0] + 1.1, 0]] if pausa else []) + ([[pausa[1] - .1, 0], [pausa[1] + .2, 1]] if pausa and pausa[1] < b - 1 else []) + ([[b - baja - .4, 1], [b - baja, 0]] if not pausa or pausa[1] < b - 1 else []), decorado=True, vuelve="la tierra del sitio que se nombra"),
            polvo(a + .05, .9, punto=uv, radio=rx * .7, n=26, trozos=0, tam=.35, vel=.5, sube=.4, color=polv, op=.45, semilla=semilla),
            ciudad(S, n or S["n"], a, b, **kw)]


def ciudad(S, n, a, b, **kw):
    kw = {k: v for k, v in kw.items() if v is not None}
    return dict(dict(tipo="modelo", gltf=MF + f"sec_{n}.glb", u=S["uv"][0], v=S["uv"][1], escala=S["escala"], estiraY=S["estiraY"], nivel=NIVEL.get(n, 0),
                     giro=0, mancha=False, t0=round(a, 3), t1=round(b, 3), entra="sube", op=[[a, 1], [b - .45, 1], [b - .02, 0]], decorado=True, _sol=True), **kw)


NIVEL = {"hh_fabrica": -37, "presa_hoover": -2704}
_VISTOS = set()


def camino(K):
    """una pausa (dos puntos iguales) conserva el rumbo que traía: se arrastra 4 milésimas en vez de girar de golpe."""
    K = [list(k) for k in K]
    for i in range(1, len(K)):
        if K[i][1:] == K[i - 1][1:]:
            a, b = (K[i - 2], K[i - 1]) if i > 1 else (K[i], K[i + 1])
            du, dv = b[1] - a[1], b[2] - a[2]; m = math.hypot(du, dv) or 1
            K[i][1] = round(K[i][1] + du / m * 4e-5, 6); K[i][2] = round(K[i][2] + dv / m * 4e-5, 6)
    return K


PROPIOS = {n: f"{R}/atlas/modelos/vivo_{n}_s15.glb" for n in ("ulises", "empleado_2", "chance", "chance_manos", "chance_esp", "mensajero_cava")}      # 25-dic: copias de este video (Ulises con brazos y manos de su tono; el traje del empleado con su textura)


def actor(n, uv, t0, t1, anims, giro=180, esc=None, S=None, **kw):
    """PNJ animado del juego (personas.py). giro 180 = de frente a la cámara (mira al sur); con `camina`, el rumbo sale de la ruta."""
    esc = esc or S["escala"]
    c = dict(tipo="modelo", gltf=MF + f"vivo_{n}.glb", u=uv[0], v=uv[1], escala=round(esc, 6), nivel=0, t0=round(t0, 3), t1=round(t1, 3),
             anims=[list(a) for a in anims], mancha=round(.62 * 128 * esc, 3), op=[[t0, 0], [t0 + .3, 1], [t1 - .35, 1], [t1, 0]], realceTex=.16)
    if n in PROPIOS and not (n == "empleado_2" and "espectral" in kw):
        c["gltf"] = PROPIOS[n]
    if "camina" in kw:
        c["frente"] = 180
    else:
        c["giro"] = giro
    if n in _VISTOS:
        c["vuelve"] = f"el MISMO personaje ({n})"
    _VISTOS.add(n)
    c.update(kw)
    if "camina" in c:
        c["camina"] = camino(c["camina"])
    return c


def cosa(gltf, uv, t0, t1, **kw):
    """objeto suelto del juego (sacar_modelos.py)."""
    c = dict(tipo="modelo", gltf=MF + gltf + ".glb", u=uv[0], v=uv[1], t0=round(t0, 3), t1=round(t1, 3), op=[[t0, 0], [t0 + .2, 1], [t1 - .3, 1], [t1, 0]])
    if gltf in _VISTOS:
        c["vuelve"] = f"el MISMO objeto ({gltf})"
    _VISTOS.add(gltf)
    c.update(kw)
    return c


def luzp(uv, dy, claves_, color="#ffcf8a", dist=2.0, decae=1.8):
    return dict(tipo="luz", u=uv[0], v=uv[1], dy=dy, color=color, dist=dist, decae=decae, intensidad=[[round(a, 3), b] for a, b in claves_])


def cielo(tramos, arriba="#20321c", abajo="#a9a16a", niebla="#5b5a3c", dens=.02, op=.9):
    """cielo y bruma solo mientras el sitio está en pie."""
    O, N = [], []
    for a, b in tramos:
        O += [[a + .3, 0], [a + 1.2, op], [b - .1, op], [b + .5, 0]]
        N += [[a + .2, 0], [a + 1.2, dens], [b - .1, dens], [b + .5, 0]]
    return dict(tipo="ambiente", cielo=dict(arriba=arriba, abajo=abajo, op=O), niebla=dict(color=niebla, densidad=N))


def cs(t, uv, dist, incl, giro=0, sobre=0.0, fov=35):
    """cámara a ras: mira a `uv` a la altura `sobre` del suelo."""
    c = dict(cam(t, uv[0], uv[1], dist, incl, giro), fov=fov)
    if sobre:
        c["sobre"] = sobre
    return c


def cy(t, uv, y, dist, incl, giro=0, fov=35):
    """cámara que mira a `uv` a la altura ABSOLUTA `y`."""
    return dict(cam(t, uv[0], uv[1], dist, incl, giro), y=round(y, 3), sobre=round(y, 3), fov=fov)     # `sobre` = lo mismo, para que chequeo.py mida (manda `y`)


_ALT = {}


def suelo(S, uv):
    """altura del terreno del escenario S en `uv` (unidades del motor), leída de su mapa de alturas: P() del motor le suma esto a `dy`."""
    import cv2
    n = S["n"]
    if n not in _ALT:
        a = cv2.imread(os.path.join(AQUI, "diorama", f"{n}_alt16.png"), cv2.IMREAD_UNCHANGED).astype(float)          # BGR: R = byte alto, G = byte bajo
        _ALT[n] = (a[..., 2] * 256 + a[..., 1]) / 65535
    a = _ALT[n]; x0, y0, x1, y1 = S["caja"]
    i, j = int((uv[1] - y0) / (y1 - y0) * (a.shape[0] - 1)), int((uv[0] - x0) / (x1 - x0) * (a.shape[1] - 1))
    return round(S["zocalo"] + float(a[min(max(i, 0), a.shape[0] - 1), min(max(j, 0), a.shape[1] - 1)]) * S["alto"], 3)


def mas(uv, du, dv):
    return [round(uv[0] + du / 100, 5), round(uv[1] + dv / 100, 5)]        # du, dv en unidades del motor


PL = 1.5 / 128            # minis sobre el mapa plano: una persona = 1,5 unidades


# ====================================================================== T1 · p15_1..p15_3 · H&H Tools (~34 s)
# Mapa del Pip-Boy → «norte de New Vegas»: brota la fábrica REAL (hh_tools_wl) → «H&H Tools»: se encienden sus letreros → «Anthony House»: él
# en su puerta → «dueño del Strip»: el Lucky 38 (en su sitio real) se enciende → ★ «le robó toda la herencia»: los billetes de antes de la
# guerra vuelan en fila del Lucky 38 a la fábrica y la torre se apaga → «Y se pasó la vida»: la fábrica se hunde y sube SU PLANTA DE OFICINAS sin
# techo (interior real): Anthony pasea → «tapiar los baños»: la puerta del baño y tablones que se clavan → «torretas»: brotan en los
# cubículos → «frascos de sangre»: cada empleado deja el suyo → «gen del traidor»: el escáner los cuenta → ★ «mirarlo a los ojos»: Anthony
# pasa y todos se dan la vuelta y se tapan → sellos de las 4 prohibiciones (HUD); el extraterrestre de la fila cae ante la torreta.
HH = DIO("hh_fabrica")
OF = dict(uv=HH["uv"], centro=[2240, 3024], escala=.0022, estiraY=1.0, n="hh_oficinas_abierto")


def _T1():
    a, b, c_ = "p15_1", "p15_2", "p15_3"
    g0, g1 = F(a) - M, E(c_) + M + .1
    tN, tFab, tHH, tAnt = W(a, "norte"), W(a, "fabrica"), W(a, "h&h") if any(_n(w["w"]).startswith("hh") for w in FR[a]["words"]) else W(a, "tools") - .3, W(a, "anthony")
    tDue, tMur, tRobo, tHer = W(a, "dueno"), W(a, "murio"), W(a, "robo"), W(a, "herencia")
    tVida, tVeng, tMan, tTap, tBan = W(b, "vida"), W(b, "venganza"), W(b, "mando"), W(b, "tapiar"), W(b, "banos")
    tTor, tOfi, tPed, tFra, tSan, tGen, tTra = W(b, "torretas"), W(b, "oficinas"), W(b, "pedia"), W(b, "frascos"), W(b, "sangre"), W(b, "gen"), W(b, "traidor")
    tPro, tMir, tOjo, tMas, tCar, tExt, tFla, tFlan = (W(c_, "prohibido"), W(c_, "mirarlo"), W(c_, "ojos"), W(c_, "masones"), W(c_, "carpinteros"),
                                                       W(c_, "extraterrestres"), W(c_, "flamencos"), W(c_, "flandes"))
    U = HH["uv"]; T0, T1_ = tN - .1, F(b) - .45
    PUE, LET, LET2, LET3 = pt(HH, -19398, 112560), pt(HH, -19398, 112708), pt(HH, -19161, 114334), pt(HH, -18592, 113792)
    LK = [.496, .2698]                                                   # lucky38_wl de WastelandNV
    RL = (tHH + .75, T1_)                                                # relieve solo para «el medio hermano… le robó la herencia»; antes, la fábrica de pie sobre el mapa
    c = [MAPA()] + ESCENARIO(HH, pintado=True, tramos=[RL], pie=False) + EN_MAPA(HH, T0, T1_ + .2, tierra=(U, 6.0, 4.6), tex="asphaltwasteland01", tam=.8, tono=(120, 112, 96), pausa=RL, oculta=r"stripwall|rubblepile05|otbldgdestroy02|utilitypolewire|ibeam03|rubblepileedgingcorner01|gourd|metalplank|barrier03\.?00[0-9]|barrier03|junkdoor|boxcarwall03|otbldgdescorner0[46]|tllamppost01\.?007|subcouchdirty01", t1=round(T1_ + .1, 3), op=[[T0, 1], [T1_ - .02, 1], [T1_ + .1, .3]])
    # letreros que se encienden
    for i, (p, dy) in enumerate(((LET, .3), (LET3, .24), (LET2, .24))):
        c.append(luzp(p, dy, [[tHH + .18 * i, 0], [tHH + .18 * i + .06, 1.6], [tHH + .18 * i + .14, .2], [tHH + .18 * i + .24, 1.5], [tAnt - .6, 1.5], [tAnt - .25, .6], [T1_ - .4, .6], [T1_, 0]], color="#ffd27a", dist=.7))
    c.append(actor("anthony", PUE, tAnt - .35, T1_ + .1, [[tAnt - .35, "habla"], [tRobo - .1, "senala"], [tHer + .2, "vigila"]], giro=172, S=HH))
    # el Lucky 38 de su hermano, en su sitio real: se enciende y se apaga cuando le quitan la herencia
    c.append(cosa("lucky38_torre", LK, tDue + .15, T1_ + .5, alto=2.8, entra="sube", giro=0, mancha="auto", op=[[tDue + .15, 0], [tDue + .35, 1], [T1_ + .1, 1], [T1_ + .5, 0]]))
    c.append(luzp(mas(LK, .8, 1.2), 2.2, [[tDue, 0], [tDue + .5, 2.2], [tRobo + .2, 2.2], [tHer + .3, .1], [T1_, 0]], color="#ff9d5c", dist=3.2, decae=1.5))
    for i in range(18):                                                    # ★ los billetes vuelan en fila de una casa a la otra
        t0 = tRobo - .35 + .042 * i; t1 = t0 + .85; PD = mas(PUE, .125 + .062 * (i % 3) + .006 * (i // 6), .135 + .034 * ((i // 3) % 2))          # y se quedan apilados junto a él
        X = [LK[0] + (PUE[0] - LK[0]) * .5 + .005 * math.sin(i * 2.1), LK[1] + (PUE[1] - LK[1]) * .5 + .003 * math.cos(i * 1.7)]
        c.append(cosa("fajo_verde", LK, t0, T1_ + .1, ancho=.42, mancha=False, camina=[[t0, *LK], [(t0 + t1) / 2, *X], [t1, *PD]], frente=(-6, 5, 9, -8, 3, 12)[i % 6],
                      dy=[[t0, 1.7], [(t0 + t1) / 2, 1.9 + .12 * (i % 3)], [t1, round(.003 + .0165 * (i // 6), 4)]], tumba=[[t0, 0], [t1, 360]], zoom=[[t0, 1], [(t0 + t1) / 2, .8], [t1, .131]], realceTex=.45, vuelve="el MISMO fajo, en fila"))
    c.append(luzp(mas(PUE, .24, .36), .22, [[tRobo + .8, 0], [tHer, .32], [T1_ - .2, .32], [T1_, 0]], color="#fff2d8", dist=.9))          # el dinero caía en la sombra del edificio
    c.append(luzp(mas(PUE, .08, .14), .12, [[tRobo + .8, 0], [tHer, .1], [T1_ - .2, .1], [T1_, 0]], color="#ffe08a", dist=.6))
    # la planta de oficinas, sin techo
    s0, s1 = F(b) + .05, g1 - 1.15
    c.append(ciudad(OF, "hh_oficinas_abierto", s0, s1 + .4, oculta="utlcat|toolbox01"))
    c.append(polvo(s0, 1.0, poligono=ovalo(U, .036, .036, 24), n=60, trozos=0, tam=.6, vel=.5, sube=.4, color="#8fa58a", op=.5, semilla=8))
    q = lambda x, y: pt(OF, x, y)
    PAS = [[1200, 3330], [1700, 3205], [2368, 3205], [2368, 2600], [2368, 3150]]                      # su ronda por el pasillo
    tp = [tVida, tVida + .9, tVeng + .2, tMan + .1]
    c.append(actor("anthony", q(*PAS[0]), tVida - .5, tBan + 1.4, [[tVida - .5, "camina"], [tMan - .1, "grita"]], S=OF,
                   camina=[[tp[0] - .5, *q(1250, 3250)], [tp[1], *q(1700, 3205)], [tp[2], *q(2230, 3205)], [tp[3], *q(2368, 3080)]]))
    # los baños: la puerta de verdad y tres tablones que la tapian
    B0 = q(2368, 3262)
    c.append(cosa("puerta_bano", B0, s0 + .4, tMir - .2, escala=OF["escala"] * 1.35, giro=0, entra="sube"))
    for i, (dy, gi) in enumerate(((.05, 8), (.13, -11), (.21, 5))):
        t0 = tTap + .28 * i
        c.append(cosa("tablon_a", mas(B0, -.107, .035), t0, tMir - .2, ancho=.34, giro=0, dy=[[t0, dy + .5], [t0 + .16, dy]], mancha=False,
                      vuelve="otro tablón del MISMO tapiado"))
        c.append(polvo(t0 + .16, .3, punto=mas(B0, 0, .05), radio=.1, n=8, trozos=2, tam=.04, vel=.16, sube=.08, color="#c9b088", op=.4, semilla=20 + i))
    # las torretas brotan en los cubículos
    TT = [(2790, 3050), (2885, 2714), (2470, 2690), (2460, 3225)]          # 25-dic: libres de sillas y escritorios
    for i, (x, y) in enumerate(TT):
        t0 = tTor + .17 * i
        c.append(cosa("torreta_pie", q(x, y), t0, s1 + .2, escala=OF["escala"] * 1.0, entra="sube", mancha=.2, vuelve="otra torreta de la MISMA guardia",
                      giro=[[t0, 120], [t0 + .7, 120], [t0 + 1.5, 190], [tPed + .5, 150], [tExt - .2, 200 + 10 * i], [tExt + .25, 180]]))
        c.append(luzp(q(x, y), .16, [[t0 + .3, 0], [t0 + .4, .5], [s1 - .3, .4], [s1, 0]], color="#ff3b2a", dist=.35))
    # los empleados: cada uno deja su frasco de sangre
    EM = [("empleado", 2590, 3170, 180), ("empleado_2", 2735, 3000, 190), ("empleado", 2590, 2870, 170), ("empleado_2", 2735, 2740, 185), ("empleado", 2590, 2630, 175)]
    for i, (n, x, y, gi) in enumerate(EM):
        t0 = tPed - .3 + .16 * i
        tv = tMir + .16 * i                                           # ★ se dan la vuelta conforme él pasa
        c.append(actor(n, q(x, y), t0, s1 + .2, [[t0, "quieto"], [tFra - .2 + .15 * i, "camina"], [tFra + .45 + .15 * i, "quieto"], [tv, "teme"]], S=OF,
                       giro=[[t0, gi], [tv, gi], [tv + .35, gi - 165]], vuelve="los MISMOS empleados"))
        tf = tFra + .12 * i
        c.append(cosa("frasco_sangre", mas(q(x, y), .10, .06), tf, tMir + .3, escala=OF["escala"] * 1.2, dy=[[tf, .55], [tf + .28, .02]], mancha=False,
                      vuelve="otro frasco, de otro empleado", realceTex=.35))
    # «gen del traidor»: el escáner recorre la fila
    c.append(dict(tipo="haz", desde=[*mas(q(2660, 3400), .1, -.9), 2.2], camina=[[tGen - .35, *q(2660, 3240)], [tTra - .1, *q(2660, 2380)], [tTra + .5, *q(2740, 2560)]],
                  t0=tGen - .35, t1=tMir - .1, radio=.42, radioFin=.24, color="#8dff7a", intensidad=26, op=.55))
    # ★ «mirarlo a los ojos»: Anthony recorre el pasillo de cubículos
    c.append(actor("anthony", q(2665, 3300), tPro - .35, s1 + .2, [[tPro - .35, "camina"], [tMas - .25, "senala"], [tExt - .1, "grita"], [tFla, "vigila"]], S=OF,
                   camina=[[tPro - .35, *q(2665, 3310)], [tMas - .25, *q(2665, 2840)]]))
    c.append(luzp(q(2665, 3000), .7, [[tPro - .3, 0], [tPro + .2, 1.6], [s1 - .4, 1.4], [s1, 0]], color="#fff0cf", dist=1.7))
    # «extraterrestres»: uno se coló en la fila y las torretas lo encuentran
    XA = q(2650, 2715)
    c.append(cosa("alien_pie", XA, tExt - .55, tFla + .5, escala=OF["escala"] * 1.05, giro=185, entra="sube", mancha=.22, realceTex=.35, golpes=[tExt + .42, tExt + .56, tExt + .7],
                  tumba=[[tExt + .62, 0], [tExt + 1.0, -86]], op=[[tExt - .55, 0], [tExt - .35, 1], [tFla, 1], [tFla + .45, 0]]))
    c.append(dict(tipo="rayos", estilo="proyectil", color="#ff5a3a", colorCola="#c01810", tam=.07, chispaTam=.04, luzInt=.5, luzDist=.6,
                  disparos=[dict(de=q(*TT[k % 3]), a=XA, t0=tExt + .3 + .13 * k, t1=tExt + 1.2, dur=.1, arco=0, dyDe=.17, dyA=.16, cola=.5, impTam=.01, luz=(k == 0)) for k in range(4)]))
    for m in c:                                                            # la planta pisa 5 centésimas por encima del mapa: si no, el mapa asoma por el suelo
        if m.get("tipo") == "modelo" and m["t0"] >= F(b) - .6:
            m["dy"] = [[k[0], round(k[1] + .05, 3)] for k in m["dy"]] if isinstance(m.get("dy"), list) else round(m.get("dy", 0) + .05, 3)
    c.append(cielo([RL], arriba="#1d2c20", abajo="#a59a66"))
    cam_ = [cam(g0, U[0], U[1] + .03, 26, 60, 0),
            cs(tN + 1.1, U, 7.2, 42, -8, .1), cs(tFab + .5, U, 5.0, 28, -14, .15),
            cs(tHH + .5, LET, 2.3, 30, 12, .24), cs(tAnt + .7, PUE, .95, 11, 17, .1, 20), cs(tDue - .25, PUE, .95, 12, 12, .1, 18),
            cs(tDue + .8, [(U[0] + LK[0]) / 2, .256], 9.6, 34, 6, .5), cs(tRobo + .7, [(U[0] + LK[0]) / 2, .2555], 8.0, 31, -4, .6), cs((tRobo + tHer) / 2 + .42, mas(PUE, .1, .5), 5.2, 47, -7, .4), cs(tHer + .2, mas(PUE, .1, .08), 1.35, 19, -8, .1, 28), cs(T1_ - .3, mas(PUE, .1, .08), 1.2, 18, -5, .1, 28),
            cs(T1_ + .1, U, 5.6, 40, -4, .1),
            cs(s0 + .9, mas(U, .1, .1), 7.6, 52, -6), cs(tVeng, q(2000, 3150), 3.2, 40, -10, .1),
            cs(tTap - .1, mas(B0, 0, .06), 1.3, 34, 7, .12), cs(tBan + .3, mas(B0, 0, .08), 1.3, 33, 3, .1),
            cs(tTor + .5, q(2700, 2830), 3.3, 47, -13, .1), cs(tPed, q(2670, 2850), 2.5, 40, -7, .1),
            cs(tFra + .5, q(2660, 2840), 1.7, 27, 9, .12), cs(tTra + .2, q(2660, 2810), 1.75, 32, 15, .12),
            cs(tMir - .1, q(2660, 2960), 1.35, 27, 4, .13), cs(tOjo + .2, q(2665, 2880), 1.05, 26, -4, .14),
            cs(tCar, q(2650, 2760), 1.8, 28, -12, .15), cs(tExt + .1, mas(XA, 0, -.1), 1.35, 36, -8, .15), cs(tFla + .1, q(2640, 2860), 1.7, 37, -5, .12),
            cs(s1 - .2, U, 7.0, 52, -3), cam(g1, U[0], U[1] + .02, 17, 60, 0)]
    hud = [dict(tipo="zona", t=g0, texto="NEW VEGAS NORTE"), dict(tipo="anio", t=g0, valor=2281), dict(tipo="anio", t=F(b), valor=2020), dict(tipo="anio", t=tFra - .1, valor=2022), dict(tipo="anio", t=tPro - .1, valor=2023),
           dict(tipo="marcador", ancla="fabrica", t0=tHH - .1, t1=tDue - .3, titulo="H&H Tools", sub="Fábrica de herramientas · Las Vegas Norte", largo=70),
           dict(tipo="marcador", ancla="lucky", t0=tDue + .3, t1=T1_ - .1, titulo="Lucky 38", sub="Robert House, el dueño del Strip", largo=50, lado="abajo"),
           dict(tipo="marcador", ancla="anthony", t0=tAnt + .15, t1=tDue - .2, titulo="Anthony House", sub="El medio hermano", largo=60, lado="abajo"),
           dict(tipo="marcador", ancla="puerta", t0=tHer - .25, t1=T1_ - .05, titulo="La herencia", sub="Se la queda Anthony", largo=60),
           dict(tipo="aviso", t0=tTap - .1, t1=tTor - .1, texto="BAÑOS TAPIADOS", sub="Aviso a los empleados · 14 de mayo de 2020"),
           dict(tipo="fichas_adn", t0=tFra - .1, t1=tMir - .25, xy=(1430, 200), titulo="PRUEBA DE SANGRE", marcas=[tFra + .12 * i for i in range(5)], busca=tGen - .2, halla=tTra,
                sello="¿GEN DEL TRAIDOR?"),
           dict(tipo="prohibiciones", t0=tPro - .1, t1=g1, xy=(96, 150), titulo="PROHIBIDO", filas=[(tMir, "ojos", "MIRARLO A LOS OJOS"), (tMas, "mason", "MASONES"), (tCar, "martillo", "CARPINTEROS"),
                (tExt, "alien", "EXTRATERRESTRES"), (tFla, "flandes", "FLAMENCOS")], nota=(min(tFlan - .2, g0 + 37.1), "(los de Flandes)"))]
    toma("T1", g0, g1, c, cam_, hud, sol=[40, 34, 30], focoRango=.16, near=.006, sobreSuelo=.03,
         desenfoque=[[g0, 12], [tFab, 5], [tAnt, 3], [tDue + .5, 5], [tVeng, 4], [tMir, 3], [s1, 4], [g1, 12]],
         anclas=anclas(fabrica=[*LET, .42], lucky=[*LK, .9], anthony=[*PUE, .02], puerta=[*mas(PUE, .19, .15), .06]),
         estrella=["«le robó toda la herencia» → los fajos de antes de la guerra vuelan en fila del Lucky 38 a la puerta de Anthony y la torre se queda a oscuras → principio 2 (acción que cruza el mapa)",
                   "«prohibido mirarlo a los ojos» → Anthony recorre los cubículos y cada empleado se da la vuelta y se tapa a su paso → principio 1 (reacción en cadena)"])


# ====================================================================== T2 · p14_2..p14_4 · la tumba de Chance (~40 s)
# Goodsprings → al norte brota el barranco REAL (chance_wl) con su montículo → «sin marcar»: el HUD busca el icono y no hay → «Chance»: su
# espectro de Khan, callado → «Bitter Springs»: el mapa vuela al este y cinco Khans se apagan bajo los fogonazos de la RNC → «cómic oficial»: la viñeta
# → «De camino»: la fila de Khans marcha sobre el mapa → «Demonios»: el barranco otra vez, lanzallamas contra Chance → ★ «dobló el cañón»: el
# lanzallamas del juego se tuerce en sus manos y el fuego se corta → «malherido» · «Benny le dejó una droga» → «pala»: cazadores sobre
# el mapa → «en la tumba está su cuchillo»: el Mensajero cava y el cuchillo sale con la sangre.
CT = DIO("chance_tumba")


def _T2():
    a, b, d = "p14_2", "p14_3", "p14_4"
    g0, g1 = F(a) - M, E(d) + M + .5
    tNor, tGoo, tRoc, tTum, tMar, tCha, tKha, tHab, tMat, tBit = (W(a, "norte"), W(a, "goodsprings"), W(a, "rocas"), W(a, "tumba"), W(a, "marcar"), W(a, "chance"), W(a, "khan"),
                                                                 W(a, "hablaba"), W(a, "matanza"), W(a, "bitter"))
    tHis, tCom, tAll = W(a, "historia"), W(a, "comic"), W(a, "all")
    tCam, tTop, tBan, tDem, tCarg, tSolo, tDob, tMan, tCan, tLan, tQue, tMal, tBen, tDej, tDro, tTer = (W(b, "camino"), W(b, "toparon"), W(b, "banda"), W(b, "demonios"), W(b, "cargo"),
        W(b, "solo"), W(b, "doblo"), W(b, "manos"), W(b, "canon"), W(b, "lanzallamas"), W(b, "quedo"), W(b, "malherido"), W(b, "benny"), W(b, "dejo"), W(b, "droga"), W(b, "terminara"))
    tPal, tSob, tCaz, tEnt, tCuc, tSan, tPel = W(d, "pala"), W(d, "sobrevives"), W(d, "cazadores"), W(d, "tumba") - .5, W(d, "cuchillo"), W(d, "sangre"), W(d, "pelea")
    U = CT["uv"]; GS, BS, GK = L["goodsprings"], L["bitter_springs"], L["great_khan_encampment"]
    A = (tGoo + .1, tMat - .35); B = (tDem - .55, tTer + .4); D = (tEnt - .75, g1 - .75)
    TU = pt(CT, -72139, 25942)
    c = [MAPA()] + ESCENARIO(CT, [B], suave=True, oculta="burialmound") + EN_MAPA(CT, *A, n="chance_tumba_llano", tierra=(mas(U, .3, -.5), 4.6, 3.9), tex="dirtwastes01", tam=2.4, semilla=6) + EN_MAPA(CT, *D, n="chance_tumba_llano", tierra=(mas(U, .3, -.5), 4.6, 3.9), tex="dirtwastes01", tam=2.4, semilla=7, vuelve="la MISMA tumba, que la voz vuelve a nombrar")
    e = CT["escala"]
    for i, (t0, t1) in enumerate((A, D)):                                   # la tabla de su cabecera (grave02a, captura p14_tumba)
        c.append(cosa("lapida_tabla", mas(TU, .27, -.05), t0, t1 + .05, escala=e * 1.0, giro=195, tumba=-5, mancha=.2, vuelve="la MISMA tumba"))
    # A · la tumba: solo un montículo entre rocas, y el que está debajo
    c.append(luzp(TU, .5, [[tTum - .1, 0], [tTum + .5, .7], [A[1] - .3, .7], [A[1], 0]], color="#ffe0a0", dist=1.4))
    c.append(actor("chance_esp", mas(TU, -.24, -.12), tCha - .25, A[1] + .02, [[tCha - .25, "quieto"], [tHab - .1, "brazos"]], S=CT, giro=[[tCha - .25, 150], [tKha + .4, 172]],
                   espectral=dict(color="#5f9a78", borde="#2f8a58", int=.18, op=.8), mancha=False, posa="el espectro callado: «no hablaba»"))
    # Bitter Springs, en su lugar del mapa: cinco Khans que se apagan
    KH = [(-1.1, .2), (-.45, -.35), (.25, .15), (.9, -.3), (1.45, .35)]
    for i, (du, dv) in enumerate(KH):
        t0 = tMat - .45 + .07 * i; ta = tBit + .1 + .17 * i
        c.append(actor("khan", mas(BS, du, dv), t0, ta + .75, [[t0, "brazos"], [ta - .1, "quieto"]], giro=180 + 14 * (i - 2), esc=PL, entra="sube", golpes=[ta], decorado=True,
                       tumba=[[ta + .05, 0], [ta + .5, -84 if i % 2 else 80]], op=[[t0, 0], [t0 + .2, 1], [ta + .35, 1], [ta + .75, 0]], vuelve="su gente, los MISMOS Khans"))
    c.append(dict(tipo="rayos", estilo="proyectil", color="#ffd27a", colorCola="#ff7a2a", tam=.16, chispaTam=.08, luzInt=6, luzDist=3,
                  disparos=[dict(de=mas(BS, -4.2 + .5 * i, 1.6 - .5 * i), a=mas(BS, *KH[i]), t0=tBit - .06 + .17 * i, t1=tBit + 1.7, dur=.16, arco=.15, dyDe=1.1, dyA=1.0, cola=.4, impTam=.7, luz=(i % 2 == 0)) for i in range(5)]))
    c.append(dict(tipo="region", poligono=ovalo(BS, .03, .02, 40), color="#5a0f0a", borde="#ff6a4a", elev=.03, opMax=.42, op=[[tBit, 0], [tBit + .4, 1], [tCom, 1], [tCom + .6, 0]]))
    for i, (du, dv) in enumerate(KH):                                      # «la historia completa»: donde cayó cada uno queda una tumba
        t0 = tHis - .2 + .13 * i
        c.append(cosa(f"tumba_{1 + i % 3}", mas(BS, du, dv), t0, F(b) + .1, alto=.75, giro=170 + 13 * i, entra="sube", mancha=.7, vuelve="las cinco tumbas de la MISMA matanza"))
    # B · la marcha y la pelea
    RT = [GK, [.383, .497], [.360, .500], [.341, .505], U]
    c.append(ruta(RT, F(b) - .3, tDem - .4 - F(b), color="#ffb56a", op=[[F(b) - .3, 1], [B[0], 1], [B[0] + .6, 0]]))
    for i, n in enumerate(("benny", "khan", "chance_manos", "khan")):
        s0 = .30 - .075 * i; t0 = F(b) - .25 + .06 * i; t1 = B[0] + .2
        K = [[round(t0 + (t1 - t0) * k / 5, 3), *a_lo_largo(RT, s0 + .42 * k / 5)] for k in range(6)]
        c.append(actor(n, K[0][1:], t0, t1, [[t0, "camina"]], esc=PL * .85, camina=K, vuelve="la MISMA partida, de camino"))
    P0 = mas(TU, 1.0, -.28)                                         # la pelea es AL LADO del túmulo, no encima
    DE = [mas(P0, .22, -.10), mas(P0, .62, -.30), mas(P0, .74, .16)]
    tG = tDob + .05                                                 # agarra el cañón
    # Chance embiste, agarra, dobla y cae
    c.append(actor("chance", mas(TU, -.35, -.72), B[0] + .5, tG - .14, [[B[0] + .5, "quieto"], [tCarg - .1, "corre"]], S=CT,
                   camina=[[tCarg - .1, *mas(TU, -.35, -.72)], [tCarg + (tG - tCarg) * .55, *mas(TU, .38, -.6)], [tG - .15, *mas(P0, -.042, -.112)], [tG, *mas(P0, -.032, -.112)]], op=[[B[0] + .5, 0], [B[0] + .8, 1], [tG - .15, 1], [tG - .14, 0]]))
    c.append(actor("chance_manos", mas(P0, -.042, -.112), tG - .15, tQue - .2, [[tG - .15, "dobla", 1, False], [tLan + .1, "quieto"]], S=CT, camina=[[tG - .15, *mas(P0, -.042, -.112)], [tG, *mas(P0, -.032, -.112)]],
                   op=[[tG - .15, 1], [tQue, 1]], mancha=.25, vuelve="el MISMO Chance, ya con las dos manos en el cañón"))
    c.append(actor("chance_manos", mas(P0, -.032, -.112), tQue - .199, B[1] + .12, [[tLan + .1, "quieto"], [tQue - .17, "herido"]], S=CT, fundido=.66, giro=[[tLan + .1, 270], [tQue - .17, 270], [tQue + .49, 180]], op=[[tQue - .2, 1], [B[1] - .03, 1], [B[1] + .03, 0]], mancha=.25))
    c.append(polvo(tQue + .02, .8, punto=mas(P0, -.03, -.06), radio=.16, n=9, trozos=7, tam=.08, vel=.25, sube=.1, color="#a98f6a", op=.55, semilla=57))
    c.append(actor("demonio", DE[0], B[0] + .55, tLan + 1.7, [[B[0] + .55, "apunta"], [tDem + .45, "dispara"], [tCarg - .2, "apunta"], [tG, "tuerce", 1, False], [tLan + .1, "huye"]], S=CT, camina=[[B[0] + .5, *mas(DE[0], .02, 0)], [tLan + .1, *DE[0]], [tLan + 1.7, *mas(DE[0], 1.5, -.7)]]))
    for i in (1, 2):
        ts = B[0] + .55 + .1 * i
        c.append(actor("demonio_2", DE[i], ts, tLan + 1.5, [[ts, "apunta"], [tLan + .15 * i, "huye"]], S=CT, camina=[[ts, *mas(DE[i], .02, .005)], [tLan + .15 * i, *DE[i]], [tLan + 1.5, *mas(DE[i], 1.6, -.5 + .4 * i)]],
                       posa="el resto de la banda, en guardia", decorado=True))
    c.append(polvo(tG + .02, .7, punto=P0, radio=.06, n=16, trozos=6, tam=.07, vel=.7, sube=.6, color="#ffcf7a", op=.9, semilla=34))      # el metal cruje
    c.append(polvo(tLan + .15, .9, punto=DE[0], radio=.3, n=22, trozos=5, tam=.3, vel=.4, sube=.3, color="#a98f74", op=.6, semilla=35))
    # el chorro del lanzallamas: apunta a Chance y se corta al doblarse
    c.append(dict(tipo="lanzallamas", de=[*mas(DE[0], -.21, .02), .275], a=[*mas(P0, -.85, -.02), .2], t0=round(tDem + .5, 3), t1=round(tCarg - .35, 3), n=360, tam=.27, cono=.11, vida=.46, brillo=.36))
    c.append(luzp(mas(P0, -.4, .1), .5, [[tDem + .5, 0], [tDem + .7, .6], [tCarg - .35, .7], [tCarg + .15, .12], [tG + .1, 0]], color="#ff8a3a", dist=1.6))
    c.append(dict(tipo="llama_s15", puntos=[[*mas(P0, -.98, -.02), -.01, .27], [*mas(P0, -1.08, .04), -.01, .17], [*mas(P0, -1.16, -.04), -.01, .33], [*mas(P0, -1.28, .03), -.01, .2], [*mas(P0, -1.36, -.06), -.01, .25], [*mas(P0, -.88, .03), -.01, .15]], n=9, ancho=.42, junta=.2, halo=.3, op=[[tCarg, 0], [tCarg + .3, 1], [tQue, .8], [B[1] - .3, .35], [B[1], 0]]))
    # Benny: llega, deja la jeringa y se va
    PB = mas(P0, -.40, .16)
    c.append(actor("benny", mas(P0, -1.3, -.5), tMal, B[1] + .35, [[tMal, "camina"], [tDej - .15, "quieto"], [tDro + .5, "camina"]], S=CT,
                   camina=[[tMal, *mas(P0, -1.35, -.52)], [tDej - .15, *PB], [tDro + .5, *PB], [B[1] + .35, *mas(PB, -.75, .55)]], op=[[tMal, 0], [tMal + .3, 1], [B[1] - .42, 1], [B[1] - .24, 0]]))
    c.append(cosa("jeringa", mas(P0, -.2, .27), tDej + .1, B[1] + .1, ancho=.15, giro=60, dy=[[tDej + .1, .3], [tDej + .45, .015]], mancha=False, realceTex=.4, ancla="jeringa"))
    c.append(luzp(mas(P0, -.2, .34), .16, [[tDej + .3, 0], [tDro, .12], [B[1] - .2, .12], [B[1], 0]], color="#c9ff9a", dist=.5))
    # D · cazadores que rondan, la pala y el cuchillo
    for i in range(4):
        t0 = tSob - .35 + .12 * i; fase = i * 1.57; R_ = 1.05 + .3 * (i % 2)
        K = [[round(t0 + .22 * k, 3), *mas(U, R_ * math.cos(fase + .42 * k), .78 * R_ * math.sin(fase + .42 * k))] for k in range(int((tEnt - .2 - t0) / .22) + 1)]
        c.append(actor("cazador", K[0][1:], t0, tEnt - .1, [[t0, "vuela"], [tCaz + .15 * i, "pica"], [tCaz + 1.0 + .1 * i, "vuela"]], esc=PL * .7, camina=K, dy=[[t0, 1.6], [tCaz + .1, .7 + .22 * i], [tEnt, 1.7]],
                       mancha=.7, sombraSuelo=0, vuelve="otro cazador del MISMO enjambre"))
    tPa0 = min(tPal - .3, F(d) - .1)
    c.append(cosa("pala", mas(U, 0, .15), tPa0, tSob + .55, escala=PL * 2.0, tumba=[[tPa0, 60], [tPal + .1, 6]], giro=[[tPa0, -60], [tPal + .1, 78], [tSob + .5, 104]], dy=[[tPa0, 1.9], [tPal - .25, 1.5], [tPal + .05, 0]], mancha=.8, ancla="pala"))
    c.append(polvo(tPal + .05, .6, punto=mas(U, 0, .15), radio=.4, n=18, trozos=8, tam=.3, vel=.4, sube=.4, color="#a98f74", op=.6, semilla=33))
    c.append(actor("mensajero_cava", mas(TU, -.40, -.16), tCuc - 1.73, D[1] + .2, [[tCuc - 1.73, "hoyo", 1, False]], S=CT, giro=209))
    for i in range(3):
        c.append(polvo(tCuc - .22 + .22 * i, .6, punto=mas(TU, .03, .03), radio=.1, n=7, trozos=9, tam=.045, vel=.1, sube=.05, color="#9a7a50", op=.5, semilla=50 + i))
    c.append(cosa("cuchillo_chance_s15_plano", mas(TU, .05, .03), tCuc - .15, D[1] + .2, ancho=.24, mancha=.16, giro=4, tumba=[[tCuc - .15, -40], [tCuc + .5, -60]],
                  dy=[[tCuc - .15, -.06], [tCuc + .45, .105]], realceTex=.4, ancla="cuchillo"))
    c.append(luzp(mas(TU, .05, .1), .5, [[tCuc, 0], [tCuc + .4, .35], [tSan - .05, .35], [tSan + .2, .25], [D[1], 0]], color="#ffd9a8", dist=1.2))
    c.append(luzp(mas(TU, .05, -.1), .3, [[tSan - .1, 0], [tSan + .15, .2], [D[1], .15]], color="#d01818", dist=.8))
    c.append(cielo([A], arriba="#22341f", abajo="#b3a56c", dens=.03)); 
    c.append(cielo([B], arriba="#2c1c12", abajo="#c07a3e", niebla="#6a452a", dens=.035))
    c.append(cielo([D], arriba="#121c1a", abajo="#5f7a58", niebla="#3a4a36", dens=.035))
    cam_ = [cam(g0, GS[0], GS[1], 17, 58, 0), cs(tGoo - .1, GS, 11.5, 52, 5), cs(tRoc - .15, U, 7.0, 56, 10, .1), cs(tTum + .4, TU, 2.3, 30, 4, .12),
            cs(tMar + .5, TU, 1.75, 26, -5, .15), cs(tKha + .5, mas(TU, -.16, -.05), 1.35, 28, -13, .26), cs(A[1] - .3, mas(TU, -.16, -.05), 1.7, 29, -17, .2), cs(A[1] + .05, mas(TU, .3, 0), 3.0, 32, -14, .2),
            cs(tBit - .4, mas(BS, .15, 0), 5.6, 33, -8, .75), cs(tHis + .3, mas(BS, .2, 0), 4.4, 30, 7, .35), cs(tCom + .4, mas(BS, 1.3, .1), 5.6, 38, 9, .35), cs(tAll + .7, mas(BS, 1.5, .2), 6.4, 44, 5, .3),
            cs(F(b) + .1, a_lo_largo(RT, .24), 6.0, 38, -12, .6), cs(tBan, a_lo_largo(RT, .56), 5.0, 33, -3, .6), cs(tDem - .15, mas(P0, -.45, 0), 3.0, 34, 4, .22), cs(tDem + .6, mas(P0, -.35, 0), 2.5, 25, 9, .26),
            cs(tSolo - .1, mas(P0, -.1, 0), 2.0, 14, 13, .29), cs(tDob + .25, mas(P0, .04, -.04), 1.15, 9, 9, .33, 32), cs(tCan + .5, mas(P0, .06, -.04), 1.0, 8, -2, .34, 29),
            cs(tQue + .3, mas(P0, -.1, 0), 1.7, 19, -7, .16), cs(tBen + .5, mas(P0, -.3, .04), 1.7, 17, -14, .24), cs(tDro + .1, mas(P0, -.28, .1), 1.25, 24, -10, .2, 36), cs(B[1] - .1, mas(P0, -.25, .1), 1.5, 34, -6, .12),
            cs(tPal + .15, mas(U, 0, .15), 4.4, 36, 3, .9), cs(tCaz + .4, mas(U, 0, .1), 6.6, 33, 11, .9), cs(D[0] + .9, TU, 2.0, 27, 17, .22), cs(tCuc + .1, mas(TU, -.08, .02), 1.2, 28, 9, .18, 32), cs(tSan + .3, mas(TU, .05, .02), .9, 27, -1, .15, 15),
            cs(D[1] - .1, TU, 2.3, 34, -6, .2), cam(g1, U[0], U[1] + .01, 13, 58, 0)]
    for x in c:                                                     # 25-dic: el motor solo funde lo que nace translúcido (sin esto el montículo se apagaba de golpe)
        if x.get("tipo") == "modelo" and x.get("op"): x["op"] = [[t, .998 if v == 1 else v] for t, v in x["op"]]
    hud = [dict(tipo="zona", t=g0, texto="GOODSPRINGS"), dict(tipo="anio", t=g0, valor=2281), dict(tipo="anio", t=tMat, valor=2278), dict(tipo="anio", t=F(b), valor=2281), dict(tipo="anio", t=F(d), valor=2281),
           dict(tipo="sin_icono", ancla="tumba", t0=tTum + .1, t1=tCha - .1, filas=[(tMar, "MARCADOR"), (tMar + .45, "NOMBRE")]),
           dict(tipo="marcador", ancla="chance", t0=tCha, t1=A[1] - .1, titulo="Chance", sub="Gran Khan · Tumba al norte de Goodsprings", largo=40),
           dict(tipo="zona", t=tBit - .3, texto="BITTER SPRINGS"),
           dict(tipo="marcador", ancla="bitter", t0=tBit, t1=tHis + .15, titulo="Bitter Springs", sub="La matanza de los Khans", largo=60),
           dict(tipo="pegatina", slug="p14_chance", t0=tCom - .15, t1=F(b) - .25, xy=(1390, 560), tam=560, titulo="ALL ROADS", giro=3.0, anc="cm"),
           dict(tipo="zona", t=F(b), texto="AL NORTE DE GOODSPRINGS"),
           dict(tipo="marcador", ancla="demonios", t0=tDem, t1=tCarg + .3, titulo="Demonios", sub="Fiends: saqueadores del Mojave", largo=60),
           dict(tipo="marcador", ancla="canon", t0=tMan - .1, t1=tLan + .35, titulo="Lanzallamas", sub="Doblado con las manos", largo=60),
           dict(tipo="marcador", ancla="jeringa", t0=tDej + .4, t1=B[1] - .1, titulo="Una droga", sub="Se la deja Benny", largo=70),
           dict(tipo="requisitos", t0=tPal - .15, t1=tEnt + .2, xy=(110, 640), filas=[(tPal, "PALA", True), (tCaz, "CAZADORES", False)]),
           dict(tipo="marcador", ancla="cuchillo", t0=tCuc + .2, t1=g1 - .7, titulo="Cuchillo de Chance", sub="Con la sangre de esa pelea", largo=80)]
    toma("T2", g0, g1, c, cam_, hud, sol=[34, 26, 34], focoRango=.16, near=.008, sobreSuelo=.04,
         desenfoque=[[g0, 12], [tTum, 4], [tBit, 5], [tDem, 4], [tDob, 2.5], [tDro, 3], [tCaz, 5], [tCuc, 3], [g1, 12]],
         anclas=anclas(tumba=[*TU, .12], chance=[*mas(TU, -.24, -.12), .55], bitter=[*mas(BS, .2, -.2), 1.7], demonios=[*DE[1], .6], canon=[*mas(P0, .05, 0), .30]),
         estrella=["«dobló con las manos el cañón de un lanzallamas» → Chance llega corriendo entre el fuego, agarra el cañón y el lanzallamas del juego se tuerce hacia arriba: el chorro se corta en seco → principio 2 (acción que cambia el mundo)",
                   "«la matanza de Bitter Springs» → el mapa vuela hasta el campamento y cinco Khans caen uno tras otro bajo las trazadoras → principio 8 (ritmo)",
                   "«está su cuchillo» → la paletada lo saca de la tierra y sube girando con la sangre encendida → principio 3 (revelación)"])


# ====================================================================== T3 · p13_1..p13_2 · Lone Wolf Radio (~17 s)
# Goodsprings → la brújula baja al sur y brota el cerro REAL con el remolque y sus antenas → «antenas»: emiten en anillos → ★ «Adentro»: el
# remolque se despega del cerro, pierde el techo y GIRA hasta enseñar la pared de adentro: radios, botellas y la pintada (posiciones del .esm), con su
# dueño al micrófono → «todos se han ido»: las siluetas de su gente salen y se deshacen → «solo»: queda él → «que todo termine»: se desvanece y se apaga la luz.
LW = DIO("lone_wolf")


def _T3():
    a, b = "p13_1", "p13_2"
    g0, g1 = F(a) - M, E(b) + M + .25
    tToc, tSur, tGoo, tRem, tVie, tLle, tAnt, tLon, tAde, tEqu, tBot, tVac, tPar, tPin = (W(a, "toca"), W(a, "sur"), W(a, "goodsprings"), W(a, "remolque"), W(a, "viejo"), W(a, "lleno"),
        W(a, "antenas"), W(a, "lone"), W(a, "adentro"), W(a, "equipo"), W(a, "botellas"), W(a, "vacias"), W(a, "pared"), W(a, "pintada"))
    tDic, tTod, tIdo, tEst, tSol, tQue, tTer = W(b, "dice"), W(b, "todos"), W(b, "ido"), W(b, "estoy"), W(b, "solo"), W(b, "que"), W(b, "termine")
    U, GS, e = LW["uv"], L["goodsprings"], LW["escala"]
    P0 = tRem - .15                                                     # de «remolque» a «Radio» va de pie sobre el mapa
    A = (tAde - .72, tQue - .62)                                        # 3D grande ≤ 14 s: «Que todo termine» = el sitio se hunde y queda la señal muriendo
    tFi = A[1] - .15
    RC = dict(uv=pt(LW, -70816, -30382), centro=[-70816, -30382], escala=e, estiraY=1.0)
    r = lambda x, y: pt(RC, x, y)
    c = [MAPA()] + EN_MAPA(LW, P0, A[1] + .2, tierra=(U, 4.4, 3.2), tex="dirtwastes01", tam=2.0, baja=A[1] - A[0] - .4, oculta="cliff|rockcanyon") + ESCENARIO(LW, [A], oculta="antenna|bottlecap", vuelve="la pared del MISMO cerro")
    # el mapa ya habla de ondas al empezar: la señal sale de Goodsprings hacia el sur
    c.append(dict(tipo="ondas_nv", u=GS[0], v=GS[1], t0=g0 + .1, t1=tGoo + .6, radio=2.6, n=3, cada=.8, color="#ffc04a"))
    c.append(dict(tipo="ondas_nv", u=U[0], v=U[1], t0=tQue, t1=tTer + .6, radio=2.0, n=1, cada=1.6, color="#7a5a22", vuelve="la MISMA señal, que se apaga"))
    # el remolque: cerrado hasta «Adentro»; ahí se despega, gira media vuelta y pierde el techo
    tG0, tG1 = tAde - .15, tEqu + .75
    GI = [[A[0], 0], [tG0, 0], [tG0 + (tG1 - tG0) * .35, 42], [tG0 + (tG1 - tG0) * .7, 118], [tG1, 158], [tFi, 172]]
    DY = [[A[0], 0], [tG0, 0], [tG1 - .3, .62], [A[1] - .05, .62], [A[1] + .55, 0]]
    R1 = dict(u=RC["uv"][0], v=RC["uv"][1], escala=e, nivel=0, mancha=False, giro=GI, dy=DY, decorado=True, _sol=True)
    c.append(dict(tipo="modelo", gltf=MF + "sec_lone_remolque.glb", t0=P0 + .1, t1=tG1 + .1, entra="sube", op=[[P0 + .1, 1], [tG0 + .5, 1], [tG1, 0]], **R1))
    c.append(dict(tipo="modelo", gltf=MF + "sec_lone_remolque_abierto.glb", t0=tG0 + .45, t1=A[1] + .3, op=[[tG0 + .45, 1], [A[1] - .3, 1], [A[1] + .2, 0]], **R1))
    c.append(polvo(tG0, .9, punto=RC["uv"], radio=1.5, n=46, trozos=14, tam=.26, vel=.5, sube=.4, color="#a98f74", op=.6, semilla=17))
    # antenas: anillos de señal desde sus puntas reales
    for i, (x, y, h) in enumerate(((-71134, -30596, 1.25), (-71038, -30410, 1.2), (-71019, -30385, 1.3))):
        c.append(dict(tipo="onda_aire", u=r(x, y)[0], v=r(x, y)[1], dy=h, t0=tLle + .35 * i, t1=tG0 + .1, color="#ffc04a", radio=.5, cada=1.1))
    # su dueño, dentro del remolque (gira con él): sentado a la radio, solo
    def dentro(x, y, t):
        gi = math.radians(float(np.interp(t, [k[0] for k in GI], [k[1] for k in GI]))); X, Y = (x + 70816) * e, -(y + 30382) * e
        return mas(RC["uv"], X * math.cos(gi) + Y * math.sin(gi), -X * math.sin(gi) + Y * math.cos(gi))
    pf = dentro(-70816 - 138, -30382 - 38, tPin); YP = alto_dio(LW, 8167) + .62                       # el piso del remolque ya levantado
    c.append(actor("radista", pf, tG1 - .05, A[1] + .1, [[tG1 - .05, "pinta"], [tDic - .1, "sentado"]], S=LW, giro=[[tG1, -20], [tDic - .15, -20], [tDic + .35, 160]], yAbs=[[tG1, YP], [A[1], YP], [A[1] + .1, YP]], dy=.62 + 33 * e, mancha=.2,
                   op=[[tG1 - .05, 0], [tG1 + .25, 1], [tFi, 1], [tFi + .35, .0]]))
    c.append(luzp(dentro(-70880, -30390, tPin), .62 + .62, [[tG1 - .3, 0], [tG1, .6], [tDic, .5], [tFi, .4], [tFi + .35, .05], [A[1], 0]], color="#ffc98a", dist=1.8))
    c.append(luzp(dentro(-70810, -30275, tPin), .62 + .42, [[tEqu + .3, 0], [tEqu + .7, 1.3], [tBot, .7], [tFi, .5], [tFi + .3, 0]], color="#8dffa8", dist=.7))
    c.append(luzp(dentro(-71085, -30330, tPin), .62 + .3, [[tBot - .1, 0], [tBot + .25, 1.3], [tPar, .5], [tFi, .3], [tFi + .3, 0]], color="#ffb45a", dist=.7))
    c.append(luzp(dentro(-70937, -30470, tPin), .62 + .45, [[tPar - .1, 0], [tPin, .45], [tFi, .35], [tFi + .4, 0]], color="#fff2d8", dist=.9))
    # «todos se han ido»: su gente se aleja por el cerro y se deshace
    for i, n in enumerate(("empleado_2", "empleado", "mensajero_libre", "empleado")):
        t0 = tTod - .1 + .09 * i; p = mas(RC["uv"], *((-1.1, .5), (-.4, .8), (.4, .8), (1.05, .45))[i])
        c.append(actor(n, p, t0, tEst + .25, [[t0, "camina", 1.15]], S=LW, camina=[[t0, *p], [tEst + .25, *mas(p, (-.75, -.45, .45, .75)[i], .22)]], mancha=.25,
                       espectral=dict(color="#9fb59a", borde="#d8ffe0", int=.4, op=.6), op=[[t0, 0], [t0 + .3, .95], [tIdo + .2, .85], [tEst + .2, 0]], vuelve="los que ya no están: siluetas de su gente"))
    c.append(cielo([A], arriba="#1a2630", abajo="#c8925a", niebla="#6b5a44", dens=.028))
    V = mas(RC["uv"], 0, 0)
    cam_ = [cam(g0, GS[0], GS[1], 16, 57, 0), cs(tSur + .1, mas(GS, 0, 2.5), 12.5, 50, 5), cs(tRem + .35, U, 6.2, 38, 12, .3), cs(tVie + .5, U, 4.4, 33, 18, .4),
            cs(tAnt + .4, mas(V, -.5, 0), 3.2, 27, 24, .8), cs(tLon + .3, V, 3.9, 28, 10, .55), cs(tEqu + .2, V, 3.6, 40, -3, .8), cs(tBot + .1, V, 3.0, 46, -8, .85),
            cs(tPar, V, 2.6, 44, -3, .95), cs(tPin + .4, dentro(-70796, -30470, tPin), 1.6, 31, 6, 1.12, 32), cs(tTod - .05, V, 4.2, 30, 12, .5),
            cs(tIdo + .1, V, 4.0, 27, 15, .5), cs(tEst + .4, pf, 1.5, 46, 6, .95, 32), cs(tSol + .12, pf, 1.35, 44, 0, .95, 30), cs(A[1] + .1, V, 2.9, 40, 0, .8), cam(tTer, U[0], U[1], 8, 50, 2), cam(g1, U[0], U[1], 12, 56, 0)]
    hud = [dict(tipo="zona", t=g0, texto="GOODSPRINGS"), dict(tipo="anio", t=g0, valor=2281),
           dict(tipo="brujula", t0=tToc, t1=tRem + .6, xy=(960, 905), de=0, a=180, t_giro=tSur - .1, marca="S"),
           dict(tipo="zona", t=tRem, texto="AL SUR DE GOODSPRINGS"),
           dict(tipo="marcador", ancla="remolque", t0=tLon - .1, t1=tEqu - .1, titulo="Lone Wolf Radio", sub="Remolque al sur de Goodsprings", largo=70),
           dict(tipo="onda_radio", t0=tEqu - .05, t1=tPin - .1, xy=(1510, 250), titulo="EQUIPO DE RADIO", apaga=tBot + .2, segundo=(tBot, "BOTELLAS VACÍAS")),
           dict(tipo="pintada", t0=tDic, t1=g1 - .45, xy=(960, 905), lineas=[(tTod, tIdo + .3, "«TODOS SE HAN IDO.»"), (tEst, tSol + .35, "«ESTOY COMPLETAMENTE SOLO.»"), (tQue, tTer + .4, "«QUE TODO TERMINE.»")])]
    toma("T3", g0, g1, c, cam_, hud, sol=[-48, 22, 34], focoRango=.17, near=.01, sobreSuelo=.04,
         desenfoque=[[g0, 12], [tRem, 5], [tAnt, 4], [tPin, 2.5], [tSol, 3], [g1, 12]], anclas=anclas(remolque=[*V, 1.05]),
         estrella=["«Adentro hay equipo de radio, botellas vacías, y una pared pintada» → el remolque real se despega del cerro, pierde el techo y gira media vuelta para enseñar lo que tiene adentro → principio 3 (revelación)",
                   "«todos se han ido» → su gente sale en siluetas y se deshace; queda él solo con la lámpara, y se apaga → principio 8 (silencio)"])


# ====================================================================== T4 · p12_1..p12_4 · el Lonesome Drifter y su padre (~43 s)
# El lago seco de El Dorado: brotan el anuncio de Sunset Sarsaparilla y el campamento REAL (drifter_wl), él toca junto a la fogata → «lo contratan para el casino, y
# se van»: por el mapa, los viajeros van y vienen del lago al Strip sin pararse → «su padre»: cae la tarde y ★ una SOMBRA con sombrero, larguísima, cubre
# al músico y se retira → «la guitarra, y una Mágnum» → «salva a cualquier desconocido»: sobre el mapa, un perseguido, el Forastero que aparece,
# un disparo y nadie → «ni una carta»: contador en cero → «V.A.T.S.»: la mira sobre el músico, el Forastero sale de la nada y te apunta A TI →
# «No les dio tiempo»: se deshace a medio hacer.
DC = DIO("drifter_camp")


def _T4():
    a, b, d, f_ = "p12_1", "p12_2", "p12_3", "p12_4"
    g0, g1 = F(a) - M, E(f_) + M + .35
    tAnu, tSar, tLag, tMus, tGui, tDri, tCasi, tCon, tCas, tVan = (W(a, "anuncio"), W(a, "sarsaparilla"), W(a, "lago"), W(a, "musico"), W(a, "guitarra"), W(a, "drifter"), W(a, "casi"),
                                                                  W(a, "contratan"), W(a, "casino"), W(a, "van"))
    tPre, tCue, tPad, tTip, tMis, tAba, tMad, tSolo, tCos, tGu2, tMag, tCua = (W(b, "preguntas"), W(b, "cuenta"), W(b, "padre"), W(b, "tipo"), W(b, "misterioso"), W(b, "abandono"), W(b, "madre"),
        W(b, "solo"), W(b, "cosas"), W(b, "guitarra"), W(b, "magnum"), W(b, "cuarenta"))
    tNom, tFal, tSen, tApa, tSal, tVid, tDes, tSeva, tHij, tCar = (W(d, "nombre"), W(d, "falta"), W(d, "senor"), W(d, "aparece"), W(d, "salva"), W(d, "vida"), W(d, "desconocido"), W(d, "va", 0), W(d, "hijo"), W(d, "carta"))
    tDir, tMas, tApu, tVat, tApar, tFor, tMat, tTi, tNo, tTie = (W(f_, "director"), W(f_, "mas"), W(f_, "apuntabas"), W(f_, "v.a.t.s"), W(f_, "apareciera"), W(f_, "forastero"), W(f_, "matara"),
        WE(f_, "ti") + .05, W(f_, "no"), W(f_, "tiempo"))
    U, STR = DC["uv"], [.492, .2577]
    A, B, D = (tAnu - .3, tCasi - .1), (F(b) - .05, tNom - .5), (tMas - .35, g1 - .85)
    q = lambda x, y: pt(DC, x, y)
    DR, FO, AN = q(40109, 13986), q(40004, 14107), q(40090, 14329)
    GS_ = 180                                                                 # rumbo de la silla del juego
    SB = (tPre + .55, tMad + .55)                                              # la sombra del padre cae sobre el relieve de verdad (momento fuerte)
    c = [MAPA()] + ESCENARIO(DC, [SB], pie=False, pintado=True) + ESCENARIO(DC, [D], semilla=8, suave=True, vuelve="el MISMO campamento, ya de noche") + EN_MAPA(DC, *A, tierra=(U, 4.6, 3.8), tex="crackeddirtwastes01", tam=2.6, semilla=6, oculta="rockcanyon") + EN_MAPA(DC, *B, pausa=SB, tierra=(U, 4.6, 3.8), tex="crackeddirtwastes01", tam=2.6, semilla=6, oculta="rockcanyon", vuelve="el MISMO campamento, que la voz vuelve a nombrar")
    # el músico, en sus tres apariciones (es el mismo hombre)
    c.append(actor("drifter", DR, A[0] + .45, A[1] + .3, [[A[0] + .45, "sentado"]], S=DC, giro=GS_))
    OF = [[A[0] + .8, 0], [A[0] + 1.2, 1], [A[1] - .2, 1], [A[1] + .1, 0], [B[0] + .8, 0], [B[0] + 1.2, 1], [B[1] - .2, 1], [B[1] + .1, 0], [D[0] + .8, 0], [D[0] + 1.2, 1], [D[1] - .2, 1], [D[1] + .1, 0]]
    c.append(dict(tipo="llama_s15", puntos=[[*FO, .045, .30]], n=7, ancho=.5, halo=.42, op=OF))
    c.append(luzp(FO, .24, [[t_, round(.95 * k_, 3)] for t_, k_ in OF], color="#ff9a4a", dist=1.5))
    c.append(luzp(mas(AN, 0, 1.1), 1.2, [[tSar - .15, 0], [tSar - .08, 1.1], [tSar + .02, .2], [tSar + .12, 1.2], [A[1] - .2, 1.0], [A[1], 0]], color="#ffd8a0", dist=3.2))
    c.append(polvo(tLag - .1, 1.8, punto=mas(U, -1.6, .5), radio=1.0, n=26, tam=.7, vel=1.3, sube=.2, color="#c9b98c", op=.2, semilla=74))      # la racha de polvo del lago seco
    c.append(polvo(tGui + .1, 1.2, punto=FO, radio=.08, n=14, tam=.05, vel=.15, sube=1.3, color="#ffb45a", op=.9, semilla=75))
    # «lo contratan para el casino, y se van»: el camino del lago al Strip, ida y vuelta, sin pararse
    RT = [U, [.655, .505], [.612, .452], [.560, .375], [.515, .300], STR]
    c.append(ruta(RT, tCasi, tCas - tCasi + .3, color="#ffd27a", op=[[tCasi, 1], [F(b) - .1, 1], [F(b) + .4, 0]]))
    for i, n in enumerate(("mensajero_libre", "empleado_2", "khan", "mensajero_libre")):
        t0 = tCasi + .1 + .22 * i; t1 = F(b) + .15
        K = [[round(t0 + (t1 - t0) * k / 6, 3), *a_lo_largo(RT, .20 + .12 * i + .46 * k / 6)] for k in range(7)]
        c.append(actor(n, K[0][1:], t0, t1, [[t0, "camina", 1.3]], esc=PL * 1.05, camina=K, vuelve="otro que pasa de largo"))
    # B · «su padre»: la sombra
    c.append(actor("drifter_pie", mas(DR, -.30, .14), B[0] + .35, B[1] + .25, [[B[0] + .35, "quieto"], [tPre, "habla"], [tMis, "mira"], [tAba, "quieto"], [tSolo, "habla"]], S=DC, giro=[[B[0], 160], [tPad, 172], [tMis, 184], [tSolo, 150]], oculta="swm|magnumpistol",
                   vuelve="el MISMO músico, de pie"))
    c.append(actor("mensajero_libre", mas(DR, -.74, -.28), B[0] + .4, B[1] + .25, [[B[0] + .4, "quieto"], [tPre - .3, "asoma"], [tMis + .2, "quieto"], [tSolo + .3, "saquea"]], S=DC, giro=[[B[0], 265], [tMis, 250]],
                   vuelve="el MISMO Mensajero", posa="escucha"))
    # el Forastero está DETRÁS de la cámara: solo se ve su sombra real, con el sol bajo a su espalda
    SO = [[tPad - .5, *mas(DR, .25, 5.2)], [tTip + .2, *mas(DR, .08, 2.55)], [tAba, *mas(DR, .08, 2.5)], [tMad + .9, *mas(DR, 1.6, 6.8)]]
    so = lambda K: [[round(t_ - g0, 3), *mas(DR, *p_)] for t_, p_ in K]
    c.append(dict(tipo="sombra_s15", tex=f"{R}/atlas/texturas/sombra_forastero.png", ancho=1.0, ensancha=1.2, pies=so([(tPad - .5, (1.5, 4.6)), (tTip + .15, (.45, 2.7)), (tAba, (.36, 2.5)), (tMad + .7, (2.4, 5.4))]),
                  cabeza=so([(tPad - .5, (.6, 2.4)), (tTip + .15, (-.16, .36)), (tAba, (-.24, -.02)), (tMad + .7, (1.5, 3.0))]), op=[[tPad - .5, 0], [tPad - .3, .82], [tMad + .3, .82], [tMad + .7, 0]]))          # su silueta real, tendida en el suelo
    c.append(polvo(tTip, 1.6, punto=mas(DR, .4, 1.6), radio=.5, n=18, tam=.35, vel=.6, sube=.2, color="#c9a878", op=.18, semilla=76))
    # las dos cosas que dejó
    c.append(cosa("guitarra_nv", mas(DR, .02, .155), tCos - .2, B[1] + .1, alto=.336, giro=[[tCos - .2, 150], [tGu2 - .05, 184]], decorado=True, dy=[[tCos - .2, .45], [tGu2 - .05, .0]], tumba=[[tCos - .2, 0], [tGu2 - .05, -25]], mancha=False, realceTex=.3))
    c.append(luzp(mas(DR, .15, .5), .6, [[tGu2 - .1, 0], [tGu2 + .1, .5], [tMag, .3], [B[1], 0]], color="#ffc27a", dist=.9))
    MG = mas(U, -.38, .75)                                                   # sobre su saco de dormir
    c.append(cosa("magnum_44", MG, tMag - .15, B[1] + .1, ancho=.17, giro=24, dy=[[tMag - .15, .5], [tMag + .15, .064]], mancha=.21, sombraSuelo=.017, manchaForma=[1.0, .5], realceTex=.4, ancla="magnum"))
    c.append(luzp(mas(MG, .2, .3), .4, [[tMag, 0], [tMag + .3, .25], [B[1] - .3, .25], [B[1], 0]], color="#fff0d0", dist=1.0))
    # C · sobre el mapa: el perseguido, el disparo y nadie
    X = mas(U, -4.6, 3.0)
    c.append(actor("empleado_2", mas(X, -3.2, .5), tNom + .2, F(f_) + .6, [[tNom + .2, "camina", 2.1], [tApa - .1, "teme"], [tSeva, "quieto"]], esc=PL, camina=[[tNom + .2, *mas(X, -3.4, .4)], [tApa - .1, *mas(X, 1.35, -.4)], [tSal + .1, *mas(X, 2.0, -.3)]], vuelve="un desconocido cualquiera"))
    c.append(actor("demonio_2", mas(X, -4.7, 1.0), tNom + .35, tSeva + .8, [[tNom + .35, "huye"], [tVid + .1, "muere"]], esc=PL, camina=[[tNom + .35, *mas(X, -4.9, 1.1)], [tVid + .1, *mas(X, -1.75, .5)]], golpes=[tVid + .08],
                   vuelve="el que lo persigue"))
    PF = mas(X, .85, .75)                                                    # en medio de los dos: el salvado queda DETRÁS de él, fuera de la línea de tiro
    c.append(actor("forastero", PF, tApa - .12, tSeva + .35, [[tApa - .12, "apunta"], [tSal + .1, "dispara"], [tDes, "quieto"], [tSeva - .1, "camina"]], esc=PL * 1.08, camina=[[tApa - .12, *mas(PF, .02, .0)], [tSeva - .1, *PF], [tSeva + .75, *mas(PF, .9, 1.0)]],
                   op=[[tApa - .12, 0], [tApa + .1, 1], [tSeva + .14, 1], [tSeva + .34, 0]], ancla="forastero_c"))
    for t_, uv_, s_ in ((tApa - .12, PF, 71), (tSeva + .15, mas(PF, .5, .2), 72)):
        c.append(polvo(t_, .8, punto=uv_, radio=.35, n=16, tam=.55, vel=.35, sube=1.0, color="#a8b0a0", op=.28, semilla=s_))
    c.append(dict(tipo="rayos", estilo="proyectil", color="#ffe7a8", colorCola="#ff9a3c", tam=.13, chispaTam=.08, luzInt=9, luzDist=4,
                  disparos=[dict(de=mas(PF, -.75, -.12), a=mas(X, -1.52, .52), t0=tVid - .04, t1=tVid + 1.2, dur=.12, arco=.02, dyDe=1.09, dyA=.74, cola=.5, impTam=.5)], op=[[tVid + .16, 1], [tVid + .3, 0]]))
    c.append(dict(tipo="region", poligono=circulo(U, .012, 40), color="#0d1a10", borde="#ffc04a", elev=.03, opMax=.6, op=[[tHij - .1, 0], [tHij + .2, 1], [D[0], 1], [D[0] + .4, 0]]))
    c.append(actor("drifter_pie", mas(U, 0, .2), tSeva + .55, D[0] + .35, [[tSeva + .55, "quieto"], [tHij - .1, "mira"], [tCar, "habla"]], esc=PL * 1.15, giro=[[tHij, 172], [tCar, 188]], vuelve="el hijo, solo en su lago"))
    # D · V.A.T.S.
    c.append(actor("drifter", DR, D[0] + .75, D[1] + .3, [[D[0] + .75, "sentado"]], S=DC, giro=GS_))
    PV = mas(DR, .40, .42)
    VA = [[tApar - .1, "apunta"], [tMat, "dispara"], [tTi + .15, "apunta"]]
    c.append(actor("forastero", PV, tApar - .1, tNo + .15, VA, S=DC, giro=[[tApar - .1, 235], [tMat - .1, 190], [tNo, 186]], op=[[tApar - .1, 0], [tApar + .12, 1], [tNo, 1], [tNo + .12, 0]], realceTex=.28))
    c.append(actor("forastero", PV, tNo, D[1] + .2, [[tNo, "apunta"]], S=DC, giro=186, espectral=dict(color="#6fe08a", borde="#3aa85a", int=.2, op=.8), mancha=False, op=[[tNo, 0], [tNo + .12, 1], [tTie, .75], [tTie + .55, 0]], posa="se deshace a medio hacer"))
    c.append(polvo(tApar - .1, .7, punto=PV, radio=.12, n=14, tam=.16, vel=.2, sube=.4, color="#a8b0a0", op=.3, semilla=73))
    c.append(luzp(mas(PV, -.08, .3), .42, [[tMat + .12, 0], [tMat + .16, 1.1], [tMat + .34, 0], [tTi - .02, 0], [tTi + .02, 1.3], [tTi + .24, 0]], color="#ffdf9a", dist=1.4))
    c.append(polvo(tTie + .1, 1.0, punto=PV, radio=.1, n=34, trozos=0, tam=.12, vel=.25, sube=1.1, color="#8dffa8", op=.9, semilla=77))
    c.append(cielo([A], arriba="#3a5a6a", abajo="#e0c890", niebla="#9a8a60", dens=.016))
    c.append(cielo([B], arriba="#38203a", abajo="#f0884a", niebla="#7a4a3a", dens=.02))
    c.append(cielo([D], arriba="#0c2416", abajo="#5fa86a", niebla="#24462c", dens=.02))
    cam_ = [cam(g0, U[0], U[1] + .01, 17, 57, 0), cs(tAnu + .35, mas(AN, 0, .2), 5.6, 31, -14, .4), cs(tSar + .5, mas(AN, .1, .3), 4.2, 27, -17, .42), cs(tMus, mas(DR, -.08, 0), 2.0, 27, -5, .3),
            cs(tDri + .1, DR, 1.3, 26, 9, .3), cs(tCasi + .4, mas(U, -1.4, -1.0), 10.5, 41, 9, .4), cs(tCas, a_lo_largo(RT, .70), 17, 47, 2, .3), cs(tVan + .3, a_lo_largo(RT, .66), 15.5, 45, -5, .3),
            cs(tPre + .5, mas(DR, -.45, .1), 1.9, 27, -13, .25), cs(tPad, mas(DR, -.4, .1), 2.1, 26, -6, .2), cs(tMis + .4, mas(DR, -.35, .15), 2.4, 36, 0, .12), cs(tMad + .3, mas(DR, -.3, .1), 2.0, 28, 5, .2),
            cs(tGu2 + .1, mas(DR, -.08, .05), 1.2, 27, 15, .28, 32), cs(tMag + .35, MG, 1.0, 40, -8, .06, 24), cs(B[1] - .7, MG, .95, 36, -14, .06, 21), cs(B[1] - .1, mas(MG, -.6, .4), 3.4, 40, -10, .1, 30), cs(tNom + .45, mas(X, -1.2, .1), 8.4, 36, -3, .6), cs(tApa + .1, mas(X, .2, .3), 6.6, 27, 10, .7),
            cs(tVid + .2, mas(X, .2, .3), 5.8, 26, 3, .7), cs(tSeva + .5, mas(X, .8, .3), 6.6, 28, 11, .7), cs(tHij + .3, mas(U, .2, 0), 6.6, 32, 2, 1.25), cs(tDir, mas(U, .2, 0), 6.0, 31, -6, 1.3),
            cs(tMas + .3, DR, 5.0, 30, -10, .1), cs(tMas + 1.0, DR, 2.4, 17, -11, .28), cs(tVat + .1, DR, 1.35, 9, 0, .3), cs(tFor, mas(DR, .19, .2), 1.5, 11, 6, .27), cs(tTi + .1, mas(PV, -.06, 0), 1.0, 8, 2, .29), cs(tTie + .3, mas(PV, 0, 0), 1.3, 14, -7, .28),
            cs(D[1] - .05, U, 4.4, 38, -3), cam(g1, U[0], U[1] + .01, 13, 58, 0)]
    hud = [dict(tipo="zona", t=g0, texto="LAGO SECO EL DORADO"), dict(tipo="anio", t=g0, valor=2281),
           dict(tipo="marcador", ancla="anuncio", t0=tAnu + .1, t1=tLag - .1, titulo="Sunset Sarsaparilla", sub="Anuncio de antes de la guerra", largo=50),
           dict(tipo="marcador", ancla="seco", t0=tLag, t1=tGui - .1, titulo="El Dorado Dry Lake", sub="Lago seco", largo=60),
           dict(tipo="marcador", ancla="sombra", t0=tTip + .3, t1=tAba + .45, titulo="Su padre", sub="Los abandonó", largo=60),
           dict(tipo="marcador", ancla="drifter", t0=tDri - .3, t1=tCasi - .1, titulo="Lonesome Drifter", sub="El hijo del Forastero Misterioso", largo=60),
           dict(tipo="marcador", ancla="strip", t0=tCas - .1, t1=F(b) - .05, titulo="Casino The Tops", sub="Teatro Aces", largo=60, lado="abajo"),
           dict(tipo="marcador", ancla="magnum", t0=tMag + .05, t1=B[1] - .6, titulo="Mágnum .44", sub="Y la guitarra: todo lo que dejó", largo=40),
           dict(tipo="marcador", ancla="forastero_c", t0=tApa + .15, t1=tSeva - .1, titulo="¿?", sub="El juego nunca dice el nombre", largo=50),
           dict(tipo="cartas", t0=tHij - .15, t1=tDir + .5, ancla="lago", titulo="CARTAS A SU HIJO", sella=tCar),
           dict(tipo="vats_s15", t0=tApu, t1=tApar + .35, ancla="blanco", titulo="LONESOME DRIFTER", partes=[(0, -215, "95"), (-230, -10, "82"), (230, -10, "82"), (0, 130, "91")], elige=tVat + .25),
           dict(tipo="fogonazo", tiros=[tMat + .14, tTi], t1=tNo + .1, texto="TU SALUD", cae=tTi),
           dict(tipo="sello", t0=tTie - .05, t1=g1 - .5, l1="NO LES DIO TIEMPO", l2="Idea del director, nunca terminada", xy=(560, 330), giro=-6, color="#ffc04a", escala=.8)]
    SOL["T4"] = [[g0, [40, 30, 34]], [B[0], [40, 30, 34]], [tPad - .6, [4, 11, 40]], [B[1] - .3, [4, 11, 40]], [B[1] + .3, [40, 30, 34]], [g1, [40, 30, 34]]]      # la tarde: sol a ras a la espalda de la cámara
    toma("T4", g0, g1, c, cam_, hud, sol=[40, 30, 34], focoRango=.16, near=.008, sobreSuelo=.04,
         desenfoque=[[g0, 12], [tMus, 3.5], [tCas, 5], [tPad, 3.5], [tMag, 4], [tApa, 4], [tDir, 5], [tVat, 2.5], [tTie, 3], [g1, 12]],
         anclas=anclas(anuncio=[*AN, 1.35], drifter=[*DR, .5], strip=[*STR, .1], lago=[*mas(U, 0, .2), 2.5], blanco=[*DR, .29], seco=[*mas(DR, .62, .12), .03], sombra=[*mas(DR, .02, .62), .02]),
         estrella=["«Un tipo misterioso, que los abandonó» → con el sol bajo, la sombra real del Forastero llega desde detrás de la cámara, cubre a su hijo y se retira sin que se le vea → principio 3 (lo que no se enseña)",
                   "«y te matara a ti» → el Forastero deja de mirar al músico, gira hacia la cámara y dispara → principio 2 (rompe la cuarta pared)",
                   "«No les dio tiempo» → se vuelve un modelo a medio hacer y se deshace con el arma en alto → principio 8 (remate)"])


# ====================================================================== T5 · p11_1..p11_4 · el rancho de Ulises (~42 s)
# Nipton → al este brota el rancho REAL (wolfhorn_wl), gira el molino → «Entras, saqueas, y sigues»: el Mensajero en la choza → «la casa de Ulises»: él ya
# estaba ahí, de brazos cruzados, mirándote → «al final de Lonesome Road»: su camino en el mapa → ★ «rechazó el chip»: la ficha de platino llega a Ulises, él se aparta y
# rueda hasta ti → «en inglés… en español»: el rótulo del mapa se reescribe → «la colina»: la tumba susurra → «iba a ser tu compañero»:
# caminan juntos y a media colina lo cortan → «la despedida»: las velas de los que lo escribieron.
WR, WC, WH = DIO("wolfhorn_rancho"), DIO("wolfhorn_casa"), DIO("wolfhorn_colina")
WC = dict(WC, uv=pt(WR, *WC["centro"]))                                 # la choza crece desde su sitio exacto en el rancho (25-dic): nunca se ven dos


def _T5():
    a, b, d, f_ = "p11_1", "p11_2", "p11_3", "p11_4"
    g0, g1 = F(a) - M, E(f_) + M + .35
    tEste, tNip, tRan, tAban, tMol, tEnt, tSaq, tSig = W(a, "este"), W(a, "nipton"), W(a, "rancho"), W(a, "abandonado"), W(a, "molino"), W(a, "entras"), W(a, "saqueas"), W(a, "sigues")
    tCasa, tUli, tMen, tEsp, tFin, tRoad, tRec, tChi, tPla, tToc, tTi = (W(b, "casa"), W(b, "ulises"), W(b, "mensajero"), W(b, "espera"), W(b, "final"), W(b, "road"), W(b, "rechazo"), W(b, "chip"),
        W(b, "platino"), W(b, "toco"), W(b, "ti"))
    tIng, tWol, tEnte, tEspa, tCamp, tTra, tSec, tCaso = W(d, "ingles"), W(d, "wolfhorn"), W(d, "enteras"), W(d, "espanol"), W(d, "campamento"), W(d, "traductor"), W(d, "secreto"), W(d, "caso")
    tCol, tTum, tAce, tSus, tNoe, tUl2, tCompa, tCor, tEspa2, tEsa, tDes, tEscr = (W(f_, "colina"), W(f_, "tumba"), W(f_, "acercas"), W(f_, "susurros"), W(f_, "el", 0), W(f_, "ulises"), W(f_, "companero"),
        W(f_, "cortaron"), W(f_, "espacio"), W(f_, "esa"), W(f_, "despedida"), W(f_, "escribieron"))
    U, NI, PR, DV = WR["uv"], L["nipton"], L["primm"], L["canyon_wreckage"]
    A, B, D = (tNip + .15, tEnt + .1), (tEnt - .15, tFin - .3), (tCol + .45, g1 - 1.3)
    DR = (tSus - 1.6, D[1])                                              # la colina solo sube cuando te acercas a la tumba
    CH, MO = pt(WR, -7384, -86288), pt(WR, -9731, -85964)
    H = lambda x, y: pt(WC, x, y)
    OCU = r"flagpole|polereg|scfbridge|bucket|rockcanyon06\.?004|rockcanyon14\.?001"                        # lo que se atraviesa entre la cámara y la tumba
    c = [MAPA()] + ESCENARIO(WH, [DR], semilla=13, oculta=OCU, pintado=True, cruce=True) + (EN_MAPA(WR, A[0], B[0] + .5, n="wolfhorn_rancho_llano", oculta="powerstationblock", tierra=(U, 4.8, 3.6), tam=.9, baja=-.3, op=[[A[0], 1], [B[0] + .06, 1], [B[0] + .5, 0]]) + EN_MAPA(WC, B[0], B[1] + .35, n="wolfhorn_casa_llano", tierra=(WC["uv"], 4.0, 3.0), tam=2.0, semilla=9, entra="no", oculta="dlcpittscf", zoom=[[B[0], round(WR["escala"] / WC["escala"], 4)], [B[0] + .12, round(WR["escala"] / WC["escala"], 4)], [B[0] + .7, 1]]) +
                    EN_MAPA(WH, D[0], DR[0] + .97, baja=.22, n="wolfhorn_colina_llano", tierra=(WH["uv"], 4.2, 3.4), tam=2.4, semilla=12, oculta=OCU + "|" + SECO, op=[[D[0], 1], [DR[0] + .8, 1], [DR[0] + .95, 0]]) + [ciudad(WH, "wolfhorn_colina_llano", D[0], DR[0] + .97, oculta=f"^(?!.*({SECO}))", op=[[D[0], 1], [DR[0] + .74, 1], [DR[0] + .75, 0]], vuelve="el MISMO sitio, por capas")])
    # el Mensajero llega andando por el rancho, chiquito, al paso
    pa = [[A[0] + .6, *pt(WR, -8300, -86850)], [A[1] + .2, *pt(WR, -9250, -86380)]]
    c.append(actor("mensajero_libre", pa[0][1:], A[0] + .6, B[0] + .3, [[A[0] + .6, "camina", 1.4]], S=WR, camina=pa, esc=WR["escala"] * 1.35))
    c.append(luzp(MO, .35, [[tMol - .2, 0], [tMol + .1, 2.0], [A[1], 0]], color="#ffd9a0", dist=1.3))
    # entra, saquea y sigue
    P1, P2, P3 = H(-7850, -86830), H(-7560, -86625), H(-7395, -86650)
    c.append(actor("mensajero_libre", P1, B[0] + .45, B[1] + .3, [[B[0] + .45, "camina"], [tSaq - .15, "saquea", 1.3], [tSig, "camina"], [tCasa + .1, "quieto"], [tUli + .1, "asoma"]], S=WC,
                   camina=[[B[0] + .45, *P1], [tSaq - .15, *P2], [tSig, *P2], [round(tSig + .3 * (tCasa + .1 - tSig), 3), *mas(P2, .15, -.055)], [tCasa + .1, *P3], [tUli + .1, *mas(P3, -.012, .002)], [B[1] + .3, *mas(P3, -.02, .003)]]))
    for i, (n, w, al) in enumerate((("ficha", .03, 0), ("caja_municion", .13, 0), ("chapa", .026, 0))):          # lo que se lleva
        t0 = tSaq + .1 + .22 * i
        c.append(cosa(n, mas(P2, .27 - .11 * i, .06 + .105 * (i % 2)), B[0] + .3, t0 + .5 if n != "caja_municion" else B[1] + .3, ancho=w, mancha=.1, giro=40 * i, op=[[B[0] + .3, 0], [B[0] + .5, 1], [t0 + .3, 1], [t0 + .5, 0]] if n != "caja_municion" else [[B[0] + .3, 0], [B[0] + .5, 1], [B[1], 1], [B[1] + .3, 0]], realceTex=.4))          # la caja se queda: solo se lleva lo de dentro
    c.append(luzp(mas(P2, .1, .5), .6, [[B[0] + .3, 0], [B[0] + .8, .7], [B[1] - .1, .6], [B[1] + .2, 0]], color="#ffe0b0", dist=1.6))
    # Ulises ya estaba ahí
    PU = H(-7690, -86590)
    c.append(actor("ulises", PU, tCasa + .15, B[1] + .3, [[tCasa + .15, "brazos"], [tEsp - .1, "habla"]], S=WC, giro=[[tCasa, 235], [tUli, 225], [tEsp, 188]], realceTex=.3))
    c.append(luzp(mas(PU, .15, .4), .6, [[tCasa + .1, 0], [tUli, .5], [B[1] - .2, .45], [B[1], 0]], color="#ffc08a", dist=1.2))
    # su camino y el chip: sobre el mapa
    c.append(ruta([PR, [.366, .752], [.351, .757], [.336, .745], DV], tFin - .35, tRoad + .35 - tFin, color="#ffb56a", op=[[tFin - .35, 1], [tTi + .3, 1], [F(d) + .2, 0]]))
    UM, YO = mas(DV, .7, .2), mas(PR, -.1, .1)
    c.append(actor("ulises", UM, tFin + .1, F(d) + .1, [[tFin + .1, "camina"], [tRoad + .1, "brazos"], [tChi + .1, "camina"], [tPla + .35, "brazos"]], esc=PL * 1.1,
                   camina=[[tFin + .1, *mas(DV, -.9, .5)], [tRoad + .1, *UM], [tChi + .1, *UM], [tPla + .35, *mas(UM, -.2, -1.35)], [F(d) + .1, *mas(UM, .1, -1.33)]], ancla="ulises"))
    c.append(actor("mensajero_libre", YO, tPla + .1, F(d) + .1, [[tPla + .1, "quieto"], [tToc - .5, "saquea"], [tTi, "quieto"]], esc=PL * 1.1, giro=[[tPla + .1, 250], [tToc, 235]], entra="sube", ancla="tu"))
    FI = [[tRec - .2, *mas(UM, 3.4, 2.6)], [tChi - .05, *mas(UM, .55, .35)], [tPla + .1, *mas(UM, .5, .4)], [tToc - .1, *mas(YO, -.75, .15)], [F(d) + .1, *mas(YO, -.72, .15)]]
    c.append(cosa("ficha_platino", FI[0][1:], tRec - .2, F(d) + .1, ancho=.95, frente=0, camina=FI, dy=[[tRec - .2, 2.4], [tRec + .25, 2.2], [tChi - .05, .5], [tPla + .1, .5], [(tPla + tToc) / 2, 1.5], [tToc - .1, .5], [F(d), .5]],
                  tumba=[[tRec - .2, 0], [tChi - .05, 450], [tPla + .1, 450], [tToc - .1, 1170], [F(d), 1170]], mancha=.9, sombraSuelo=0, realceTex=.6, ancla="ficha"))
    c.append(luzp(mas(YO, -.7, .7), 1.2, [[tToc - .1, 0], [tToc + .2, 7], [F(d) - .1, 6], [F(d) + .1, 0]], color="#e8f4ff", dist=3))
    # «en inglés… en español»: el sitio en el mapa, y tú que pasas sin verlo
    PZ = ovalo(U, .026, .019, 40)
    c += LOSA(PZ, [(tIng - .1, tCol - .75)], elev=.32, grosor=.22, brilloAncho=.14)
    c.append(actor("mensajero", mas(U, -4.2, 1.6), tWol, tCamp - .3, [[tWol, "corre", .8]], esc=PL * .9, ancla="tu_b", camina=[[tWol, *mas(U, -4.6, 2.2)], [tCamp - .3, *mas(U, 4.6, 2.3)]], vuelve="tú, que pasas de largo"))
    c.append(polvo(tEnte - .2, 1.3, punto=mas(U, .6, 1.7), radio=.5, n=14, trozos=0, tam=.35, vel=.4, sube=.25, color="#b7a67c", op=.25, semilla=42))
    c.append(actor("ulises", mas(U, -1.9, -.2), tCamp - .1, tCol - .6, [[tCamp - .1, "brazos"], [tSec, "habla"]], esc=PL * 1.55, giro=[[tCamp, 160], [tTra, 172]], entra="crece", dy=.32, vuelve="el nombre se lo dice: es él", realceTex=.3,
                   op=[[tCamp - .1, 0], [tCamp + .2, .95], [tCaso, .95], [tCol - .6, 0]]))
    c.append(luzp(mas(U, -1.0, 1.6), 2.6, [[tCamp, 0], [tCamp + .4, 2.2], [tCaso, 2.2], [tCol - .5, 0]], color="#ffb45a", dist=7))
    c.append(actor("mensajero_libre", mas(U, 2.6, 1.2), tTra - .15, tCol - .6, [[tTra - .15, "camina"], [tSec, "quieto"], [tCaso - .35, "camina"]], esc=PL * .95, camina=[[tTra - .15, *mas(U, 1.95, .85)], [tSec, *mas(U, .95, .75)], [tCaso - .35, *mas(U, .95, .75)], [tCol - .6, *mas(U, 1.95, .95)]],
                   vuelve="el MISMO Mensajero, sin hacer caso"))
    # la colina: la tumba susurra
    Q = lambda x, y: pt(WH, x, y)
    TB = Q(-9932, -83602)
    c.append(dict(tipo="almas", u=TB[0], v=TB[1], dy=.04, t0=tAce - .1, t1=tEsa - .2, color="#b9ffd0", radio=.42, alto=1.0, n=60, tam=.03, haz=False, op=.9, semilla=41))
    c.append(dict(tipo="susurro", de=[*TB, .06], a=[*mas(TB, -.55, .30), .42], t0=tSus - .2, t1=tNoe + .1, color="#b9ffd0", hilos=6, ancho=.10, tam=.035))
    c.append(luzp(TB, .22, [[tTum, 0], [tTum + .4, .2], [tSus, .4], [tNoe, .15], [D[1], .1]], color="#cfe8d8", dist=.9))
    MA, MB = mas(TB, -1.55, .10), mas(TB, -.52, .10)
    c.append(actor("mensajero_libre", MA, tTum + .1, D[1] + .3, [[tTum + .1, "camina"], [tAce + .5, "asoma"], [tUl2 - .3, "camina"], [tCor + .1, "quieto"], [tEsa, "saquea"]], S=WH,
                   camina=[[tTum + .1, *MA], [tAce + .5, *MB], [tUl2 - .3, *mas(MB, .01, -.005)], [tCor + .1, *mas(TB, -.46, .11)], [D[1], *mas(TB, -.45, .105)]], vuelve="el MISMO Mensajero"))
    US = [[tUl2 - .25, *mas(TB, -1.75, .06)], [tCor, *mas(TB, -.82, .09)]]
    c.append(actor("ulises", US[0][1:], tUl2 - .25, tCor + .05, [[tUl2 - .25, "camina"]], S=WH, camina=US, realceTex=.3))
    for i in range(4):                                                     # lo cortan: el modelo se queda en rebanadas que se apagan
        t0 = tCor + .02 + .05 * i
        c.append(actor("ulises", US[1][1:], t0, tEspa2 + .35 + .1 * i, [[t0, "camina", .15]], S=WH, camina=[[t0, *US[1][1:]], [tEspa2 + .5, *mas(US[1][1:], -.24 * i - .01, -.02 * i)]], mancha=False,
                       espectral=dict(color=("#6fe08a", "#ff6a5a", "#58d6ff", "#e8e8e8")[i], borde=("#2f8a48", "#a02a1c", "#1f7f9c", "#8a8a8a")[i], int=.18, op=.7), op=[[t0, .9], [tEspa2 - .1, .6], [tEspa2 + .35 + .1 * i, 0]], posa="se queda congelado al cortarlo"))
    # «la despedida de los que lo escribieron»: una luz por cada uno, alrededor de la tumba
    for i in range(5):
        an_ = math.radians(94 + 12 * i); p = mas(TB, .44 * math.cos(an_), .32 * math.sin(an_)); tv = tEsa + .1 + (D[1] - 1.0 - tEsa) * i / 4
        c.append(luzp(p, .07, [[tv, 0], [tv + .2, .1], [max(D[1] - .1, tv + .3), .09], [D[1] + .3, 0]], color="#ffc070", dist=.42))
        c.append(cosa("candelero", p, tEsa - .5 + .08 * i, D[1] + .3, alto=.1406, mancha=.1, realceTex=.35, vuelve="otra vela de la MISMA despedida"))
        c.append(dict(tipo="llama_s15", puntos=[[*p, .139, .1]], t0=round(tv, 3), op=[[tv, 0], [tv + .1, 1], [max(D[1] - .1, tv + .3), 1], [D[1] + .3, 0]], vuelve="otra vela de la MISMA despedida"))
    c.append(cielo([A], arriba="#4a6470", abajo="#dcbf86", niebla="#8f7f58", dens=.012))
    c.append(cielo([B], arriba="#43566a", abajo="#e0a868", niebla="#8a6c4a", dens=.018))
    c.append(cielo([DR], arriba="#141a30", abajo="#6a6a86", niebla="#3a4050", dens=.022))
    cam_ = [cam(g0, NI[0], NI[1], 15, 57, 0), cs(tNip, mas(NI, 3.2, -1.0), 12.5, 50, 6), cs(tRan + .2, pt(WR, -8600, -86250), 5.2, 32, 20, .3), cs(tMol + .15, mas(MO, .45, .12), 3.1, 26, 33, .62), cs(tMol + .4, mas(MO, .5, .12), 3.05, 26, 31, .62),
            cs(B[0] + .15, H(-7500, -86500), 4.2, 32, 2, .3), cs(B[0] + .95, H(-7520, -86540), 2.7, 29, -8, .3), cs(tSaq + .4, H(-7560, -86640), 1.4, 29, -8, .19), cs(tCasa - .1, H(-7540, -86620), 1.7, 28, -10, .24), cs(tUli + .35, H(-7565, -86610), 1.5, 27, -6, .22),
            cs(tEsp + .1, H(-7600, -86600), 1.4, 27, -2, .22), cs(B[1] - .1, H(-7560, -86600), 1.9, 28, -8, .2), cs(tFin + .6, mas(DV, 1.5, .4), 9.0, 38, 11, .4), cs(tRoad + .4, mas(DV, 1.3, .5), 7.0, 31, 6, .5), cs(tChi + .1, mas(UM, .6, .1), 5.4, 27, -4, .5),
            cs(tToc, mas(YO, -.8, .1), 5.2, 27, 8, .45), cs(tTi + .3, mas(YO, -.4, .1), 4.1, 26, 12, .45),
            cs(tIng, U, 10.5, 47, 2), cs(tEnte, U, 9.0, 41, -9, .3), cs(tCamp + .4, U, 7.6, 28, -2, 1.0), cs(tTra + .5, U, 6.9, 27, 7, 1.05), cs(tCaso, U, 7.6, 30, 3, .95),
            cs(D[0] + 1.0, TB, 4.2, 27, -26, .2), cs(tAce + .3, mas(TB, -.4, .05), 2.3, 27, -32, .2, 30), cs(tSus + .4, mas(TB, -.2, 0), 1.9, 20, -34, .17, 24), cs(tUl2 + .2, mas(TB, -.95, .05), 2.4, 25, -28, .22, 30),
            cs(tCor + .1, mas(TB, -.75, .05), 2.2, 25, -24, .2, 28), cs(tEspa2 + .2, mas(TB, -.85, .03), 2.2, 26, -28, .2, 28), cs(tEsa + .9, mas(TB, -.3, .02), 1.8, 27, -34, .15, 28), cs(tEscr + .1, mas(TB, -.35, 0), 2.2, 30, -35, .12, 28), cam(g1, U[0], U[1], 13, 57, 0)]
    hud = [dict(tipo="zona", t=g0, texto="NIPTON"), dict(tipo="anio", t=g0, valor=2281), dict(tipo="zona", t=tRan, texto="AL ESTE DE NIPTON"),
           dict(tipo="marcador", ancla="rancho", t0=tRan, t1=tMol + .15, titulo="Rancho abandonado", sub="Al este de Nipton", largo=70),
           dict(tipo="botin", t0=tSaq - .05, t1=tCasa - .1, xy=(1420, 620), filas=[(tSaq + .1, "Chapas", "x12"), (tSaq + .35, "Munición", "x24"), (tSaq + .6, "Lata vacía", "x1")]),
           dict(tipo="marcador", ancla="ulises_c", t0=tUli - .1, t1=B[1] - .05, titulo="Ulises", sub="Su casa. Y tú, saqueándola.", largo=30),
           dict(tipo="zona", t=tFin, texto="CAMINO A LA DIVISORIA"), dict(tipo="zona", t=F(d) - .1, texto="AL ESTE DE NIPTON"),
           dict(tipo="marcador", ancla="divisoria", t0=tFin + .2, t1=tChi - .1, titulo="Lonesome Road", sub="El mensajero que te espera al final", largo=60, lado="abajo"),
           dict(tipo="marcador", ancla="ficha", t0=tChi, t1=tToc - .15, titulo="Chip de platino", sub="Ulises lo rechazó", largo=60, sube=-230, color="#e8f4ff"),
           dict(tipo="marcador", ancla="tu", t0=tToc - .05, t1=F(d) - .05, titulo="Tú", sub="Mojave Express, Primm", largo=60),
           dict(tipo="traduce", t0=tIng - .1, t1=tCol - .5, ancla="rotulo", ingles="WOLFHORN RANCH", espanol="CAMPAMENTO ULISES", t_ing=tWol - .15, t_esp=tCamp - .1, xy=(1290, 260), nota=(tTra, "El traductor nos contó el secreto"), nota_x=640),
           dict(tipo="marcador", ancla="tu_b", t0=tEnte - .1, t1=tEspa + .3, titulo="Tú", sub="Pasas de largo", largo=50),
           dict(tipo="marcador", ancla="tumba", t0=tTum - .1, t1=tSus - .2, titulo="Una tumba", sub="En la colina del rancho", largo=70),
           dict(tipo="disco", t0=tCor - .1, t1=tEsa + .1, xy=(1405, 92), titulo="ULISES · COMPAÑERO", sello="CORTADO POR ESPACIO", lleno=tEspa2)]
    toma("T5", g0, g1, c, cam_, hud, sol=[-44, 30, 36], focoRango=.16, near=.008, sobreSuelo=.04,
         desenfoque=[[g0, 12], [tMol, 4], [tSaq, 3], [tEsp, 2.5], [tFin + .5, 5], [tChi, 4], [tIng, 5], [tAce, 3.5], [tCor, 2.5], [tEscr, 3], [g1, 12]],
         anclas=anclas(rancho=[*CH, .45], ulises_c=[*PU, .56], divisoria=[*DV, .3], rotulo=[*mas(U, 1.2, -.5), .5], tumba=[*TB, .25]),
         estrella=["«rechazó llevar el chip de platino, y por eso te tocó a ti» → la ficha llega a Ulises, él se aparta de su camino y la ficha rebota hasta tus pies → principio 2 (acción que cruza el mapa)",
                   "«iba a ser tu compañero, y lo cortaron» → suben juntos la colina y a medio paso Ulises se queda congelado, se parte en capas de color y se borra → principio 8 (corte en seco)",
                   "«se oyen susurros» → la tumba respira: hilos de luz y ondas pequeñas que solo salen al acercarse → principio 1 (reacción)"])


# ====================================================================== T6 · p10_3..p10_5 · la nube roja (~25 s)
# «una nube roja empieza a cubrir el Mojave»: un frente con muro rojo cruza el mapa de este a oeste y todo cambia de luz → «fantasmas a los que no les hacen nada
# las balas»: Helios Uno REAL, un soldado de la RNC vacía el fusil contra hologramas que siguen andando → «luces que salen de Helios Uno»: la torre las dispara al cielo → ★ «un cohete de
# REPCONN»: despega del sitio de pruebas, cruza el mapa y cae de punta en la presa → suelta la nube → «se retiran»: la RNC y la Legión corren por la corona en
# sentidos opuestos → «Elijah, y tú»: quedan dos figuras en la presa.
HE, PH = DIO("helios_uno"), DIO("presa_hoover")


def _T6():
    a, b, d = "p10_3", "p10_4", "p10_5"
    g0, g1 = F(a) - M, E(d) + M + .75
    tNub, tRoj, tCub, tMoj, tNad, tDon, tDen, tFan, tNada, tBal, tLuc, tHel = (W(a, "nube"), W(a, "roja"), W(a, "cubrir"), W(a, "mojave"), W(a, "nadie"), W(a, "donde"), W(a, "dentro"), W(a, "fantasmas"), W(a, "nada"),
        W(a, "balas"), W(a, "luces"), W(a, "helios"))
    tTer, tCoh, tRep, tEst, tPre, tHoo, tSue, tNu2, tTod, tRNC, tLeg, tRet = (W(b, "terminar"), W(b, "cohete"), W(b, "repconn"), W(b, "estrella"), W(b, "presa"), W(b, "hoover"), W(b, "suelta"), W(b, "nube"), W(b, "todos"),
        W(b, "republica"), W(b, "legion"), W(b, "retiran"))
    tQue, tDos, tPer, tEli, tTu = W(d, "quedan"), W(d, "dos"), W(d, "personas"), W(d, "elijah"), W(d, "tu")
    UH, UP, RP, ME = HE["uv"], PH["uv"], uv_mj(-8192, -28848), [.56, .52]
    A, B = (tDen - .35, tTer + .1), (tRep + .35, g1 - .7)
    c = [MAPA()] + EN_MAPA(HE, *A, tierra=(mas(UH, 0, 2.0), 5.0, 6.4), tam=.55, tono=(135, 112, 84), polv="#a86a5a") + ESCENARIO(PH, [B], polv="#a86a5a", semilla=11, oculta="awning|securitycheckpoint")
    c[1].update(alt=.001)                                                 # la tierra a ras tapaba las botas (personas de .10 de alto)
    ROJ = "#c23424"
    c.append(dict(tipo="nubes_mapa", alto=7.5, escala=2.2, vel=[-.05, .012], color=ROJ, op=[[tNub - .4, 0], [tRoj + .3, .45], [tMoj, .5], [tDen, .12], [A[1], .16], [B[0], .1], [tNu2, .22], [tRNC, .08], [B[1], .1], [g1, .5]]))
    # lo que la nube se come: cuatro lugares de su camino levantan una bocanada roja al paso del frente
    for i, n in enumerate(("hoover_dam", "boulder_city", "188_trading_post", "black_mountain")):
        t0 = tRoj + .32 * i
        c.append(polvo(t0, 1.6, punto=L[n], radio=1.7, n=34, trozos=0, tam=1.7, vel=.8, sube=1.5, color=ROJ, op=.6, semilla=60 + i))
    # Helios Uno: las balas atraviesan
    q = lambda x, y: pt(HE, x, y)
    SR = q(20900, -9480)
    HO = [q(21150, -9380), q(21330, -9335), q(21215, -9640)]
    # el fusil va cruzado en la cadera (38° a la izquierda del cuerpo): el cuerpo gira para que el CAÑÓN mire al fantasma, y la bala nace en su boca (medido en el .glb, clip «tira»)
    _dx, _dz = (HO[0][0] - SR[0]) * 100, (HO[0][1] - SR[1]) * 100; _th = math.atan2(_dx, _dz) - math.atan2(-41.7, -53.7); _hh = _th - math.pi
    _rot = lambda x, z: ((x * math.cos(_th) + z * math.sin(_th)) * HE["escala"], (-x * math.sin(_th) + z * math.cos(_th)) * HE["escala"])
    BOC = mas(SR, *_rot(-25.3, -52.1)); _dn = math.hypot(_dx, _dz); LEJ = lambda k: mas(BOC, .95 * _dx / _dn + .02 * (k % 3 - 1), .95 * _dz / _dn + .02 * (k % 2))
    c.append(actor("rnc", SR, A[0] + .5, tLuc + .35, [[A[0] + .5, "apunta"], [tFan + .1, "tira", 2.0], [tBal + .5, "huye"]], S=HE, yAbs=.005, dy=.005, camina=[[A[0] + .5, *mas(SR, -.004 * math.sin(_hh), -.004 * math.cos(_hh))], [tBal + .5, *SR], [tLuc + .35, *mas(SR, -.32, .16)]], realceTex=.3))
    for i, p in enumerate(HO):
        t0 = tFan - .3 + .16 * i
        c.append(actor("holograma", p, t0, tLuc + .5, [[t0, "camina", .8]], S=HE, yAbs=.005, dy=.005, camina=[[t0, *p], [tLuc + .5, *mas(p, -.12, -.01 - .02 * i)]], espectral=dict(color="#e0603a", borde="#b0381c", int=.2, op=.74), mancha=False,
                       vuelve="otro fantasma de la MISMA nube"))
    c.append(dict(tipo="rayos", estilo="proyectil", color="#ffe7a0", colorCola="#ff9a3c", tam=.022, chispaTam=.012, luzInt=.25, luzDist=.4,
                  disparos=[dict(de=BOC, a=LEJ(k), t0=tFan + .1 + .25 * (k + 1), t1=tBal + .6, dur=.2, arco=0, dyDe=.0713, dyA=.131, cola=.35, impTam=.05, luz=False) for k in range(8)]))
    c.append(luzp(mas(SR, .15, .45), .5, [[A[0] + .5, 0], [tFan - .2, .9], [tBal + .8, .9], [tLuc + .4, 0]], color="#ffd2a8", dist=1.7))
    TO = q(21081, -1265)
    for i in range(5):                                                     # «luces que salen de Helios Uno»
        t0 = tLuc - .1 + .2 * i; an_ = 1.2 * i
        c.append(dict(tipo="estela_ast", t0=t0, vuelve="otra luz de la MISMA torre", pts=[[t0, *TO, 1.6], [t0 + .55, *mas(TO, .9 * math.cos(an_), .5 * math.sin(an_)), 3.4], [t0 + 1.5, *mas(TO, 4.2 * math.cos(an_), 2.6 * math.sin(an_)), 6.5]], color="#fff0b0", ancho=.05, guion=0, cola=.5, cabeza=True))
    c.append(luzp(TO, 2.2, [[tLuc - .1, 0], [tLuc + .2, 14], [A[1] - .1, 10], [A[1] + .2, 0]], color="#fff0b0", dist=5))
    # ★ el cohete de REPCONN: espera de pie en su plataforma, sube derecho, se tumba en el arco y cae de punta (curva de Bézier; la nariz sigue la tangente)
    yC = alto_dio(PH, 4344)                                              # la corona de la presa
    IM = pt(PH, 74816, 29250); LC = 2.6                                    # LC = largo del cohete en unidades del motor
    _d = np.array([(IM[0] - RP[0]) * 100, (IM[1] - RP[1]) * 100]); D_ = float(np.hypot(*_d)); hx, hy = _d / D_
    tI = tHoo - .15; tDes = tCoh - .1; yI = yC - .75
    Bz = [(0, .5 * LC + .03), (0, 9.5), (D_ * .72, 13.5), (D_ - .4 * LC, yI + .3 * LC)]
    def _bz(k):
        q_ = 1 - k; w_ = (q_ ** 3, 3 * q_ * q_ * k, 3 * q_ * k * k, k ** 3); d_ = (3 * q_ * q_, 6 * q_ * k, 3 * k * k)
        x, y = (sum(w * p[m] for w, p in zip(w_, Bz)) for m in (0, 1)); dx, dy = (sum(d_[n_] * (Bz[n_ + 1][m] - Bz[n_][m]) for n_ in range(3)) for m in (0, 1))
        return x, y, math.atan2(dy, dx)
    NC = 48; KC = []
    for n_ in range(NC + 1):
        s_ = n_ / NC; KC.append((round(tDes + (tI - tDes) * s_, 3), *_bz(.45 * s_ ** 1.9 + .55 * s_ ** 1.15)))
    uvC = lambda x: [round(RP[0] + hx * x / 100, 5), round(RP[1] + hy * x / 100, 5)]
    EJE = 190 / 1454 * LC                                                  # el eje del casco va a esa altura sobre el origen del modelo
    def _org(x, y, th): return uvC(x + EJE * math.sin(th)), y - EJE * math.cos(th)                       # origen del modelo
    def _cola(x, y, th): return uvC(x - .47 * LC * math.cos(th)), y - .47 * LC * math.sin(th)
    def coh(t):
        s_ = min(max((t - tDes) / (tI - tDes), 0), 1); return _bz(.45 * s_ ** 1.9 + .55 * s_ ** 1.15)
    O_ = [(t, *_org(x, y, th), th) for t, x, y, th in KC]
    c.append(cosa("cohete_repconn", RP, tTer - .55, tI + .04, ancho=LC, frente=180, camina=[[t, *o] for t, o, y, th in O_], yAbs=[[t, round(y, 3)] for t, o, y, th in O_], dy=[[t, round(y, 3)] for t, o, y, th in O_],
                  mancha=1.5, sombraSuelo=-.044, realceTex=.25, op=[[tTer - .55, 0], [tTer - .2, 1]], tumba=[[t, round(-math.degrees(th), 2)] for t, o, y, th in O_]))
    CO = [[t, *_cola(x, y, th)[0], round(max(.04, _cola(x, y, th)[1]), 3)] for t, x, y, th in KC[::2]]
    c.append(dict(tipo="estela_ast", t0=tDes, pts=CO, color="#e8c8ae", ancho=.09, guion=0, cola=1.3, cabeza=False, vuelve="la estela del MISMO cohete"))
    c.append(dict(tipo="estela_ast", t0=tDes, pts=CO, color="#ff8a2a", ancho=.2, guion=0, cola=.09, cabeza=False, vuelve="el fuego del MISMO cohete"))
    c.append(polvo(tDes - .1, 1.6, punto=RP, radio=1.1, n=60, tam=.75, vel=.9, sube=.5, color="#cbb8a0", op=.5, semilla=81))
    c.append(luzp(mas(RP, .5, .7), 1.4, [[tTer - .5, 0], [tTer - .1, 5], [tDes, 5], [tDes + .3, 0]], color="#ffe0b8", dist=4.5))          # suelo del cohete a la vista: su sombra se lee
    c.append(luzp(RP, .5, [[tDes - .1, 0], [tDes + .1, 9], [tDes + .7, 5], [tDes + 1.2, 0]], color="#ff9a4a", dist=5))
    c.append(dict(tipo="luz", u=IM[0], v=IM[1], dy=round(yC + .9 - suelo(PH, IM), 3), color="#ffc890", dist=11, decae=1.5, intensidad=[[tI - .02, 0], [tI + .05, 30], [tI + .7, 7], [tTod, 4], [g1, 2]]))
    c.append(nova(tI, IM, t1=tI + 1.3, radio=3.2, color="#ff8a5a", cada=1.3, intensidad=8, dy=round(yC + .1 - suelo(PH, IM), 3)))
    c.append(dict(tipo="humo_columna", puntos=[[*p, e_, round(yI - suelo(PH, p), 3)] for p, e_ in ((IM, 1.0), (mas(IM, -.8, .1), .7), (mas(IM, .85, .1), .75))], color="#8e2418", brasaColor="#ff6a2a", viento=[-.5, .35], alto=3.4, capas=20, op=[[tI, 0], [tI + .5, .9], [tTod + .1, .85], [tRNC - .1, .14], [tQue, .1], [g1 - .5, .3], [g1, 0]]))
    fue = lambda p, y: [*p, round(yC + y - suelo(PH, p), 3)]
    for i, (du, dv, y_) in enumerate(((-2.2, .3, 1.5), (-1.0, -.5, 2.9), (.1, .2, 3.5), (1.2, -.4, 2.7), (2.3, .4, 1.3))):      # revienta: cinco lenguas de fuego y luego arde la corona
        c.append(dict(tipo="lanzallamas", de=fue(IM, .1), a=fue(mas(IM, du, dv), y_), t0=round(tI, 3), t1=round(tI + .4, 3), n=54, tam=2.3, cono=.9, vida=.95, semilla=101 + 7 * i, vuelve="otra lengua de la MISMA explosión"))
    c.append(dict(tipo="lanzallamas", de=fue(IM, 0), a=fue(mas(IM, -.25, .1), 1.5), t0=round(tI + .35, 3), t1=round(tRNC - .5, 3), n=170, tam=1.0, cono=.45, vida=.75, semilla=171, vuelve="el fuego de la MISMA explosión"))
    # la RNC y la Legión corren por la corona, cada una por su lado
    YC_ = yC
    for i in range(4):                                                    # arrancan juntas al centro y salen por los dos lados
        for n, s_, t_ in (("rnc", -1, tRNC - .2), ("legion", 1, tLeg - .2)):
            t0 = t_ + .14 * i; x0 = 74816 + s_ * (110 + 130 * i)
            c.append(actor(n, pt(PH, x0, 29760), t0, tQue + .1, [[t0, "huye", 1.1]], esc=PH["escala"] * 1.9, camina=[[t0, *pt(PH, x0, 29800 - 90 * (i % 2))], [tQue + .1, *pt(PH, x0 + s_ * 620, 29800 - 90 * (i % 2))]], yAbs=YC_, dy=YC_, mancha=.1, realceTex=.35,
                           vuelve="la MISMA tropa que se retira"))
    # los dos que quedan
    PE, PT = pt(PH, 74700, 29760), pt(PH, 74930, 29740)
    c.append(actor("elijah", PE, tPer - .2, B[1] + .35, [[tPer - .2, "brazos"], [tEli - .1, "alza"], [tTu, "habla"]], esc=PH["escala"] * 1.5, giro=[[tPer, 160], [tEli, 178]], yAbs=YC_, dy=YC_, mancha=.09, realceTex=.35, ancla="elijah"))
    c.append(actor("mensajero_libre", PT, tDos - .1, B[1] + .35, [[tDos - .1, "quieto"], [tEli, "asoma"], [tTu - .05, "saquea"]], esc=PH["escala"] * 1.5, giro=[[tDos, 200], [tTu, 184]], yAbs=YC_, dy=YC_, mancha=.08, realceTex=.35, ancla="tu", vuelve="tú"))
    c.append(dict(tipo="luz", u=PE[0], v=mas(PT, 0, .25)[1], dy=round(YC_ + .3 - suelo(PH, [PE[0], mas(PT, 0, .25)[1]]), 3), color="#ffd0a0", dist=1.2, decae=1.6, intensidad=[[tQue, 0], [tDos, .9], [B[1] - .1, .9], [B[1] + .2, 0]]))
    for s_, t_ in ((-1, tRNC - .3), (1, tLeg - .3)):                      # que las dos tropas se distingan del concreto rojo
        x_ = pt(PH, 74816 + s_ * 430, 29500)
        c.append(dict(tipo="luz", u=x_[0], v=x_[1], dy=round(YC_ + .38 - suelo(PH, x_), 3), color="#fff0dc", dist=1.5, decae=1.4, intensidad=[[t_, 0], [t_ + .4, 1.5], [tQue - .1, 1.5], [tQue + .3, 0]]))
    c.append(cielo([A], arriba="#2a0c0a", abajo="#b04a2c", niebla="#7a2a1c", dens=.03))
    c.append(cielo([B], arriba="#240806", abajo="#c0452a", niebla="#8a2c1c", dens=.028))
    PRO_TOMA["T6"] = dict(color=dict(exposicion=1.5, sombras="#f2dcd2"), frente=dict(desde=[1.02, .40], hasta=[.02, .62], avance=[[g0, -.05], [tNub - .3, .02], [tMoj + .3, .52], [tDen, .62], [tCoh, .72], [tI, .8], [tTod, 1.1]], ancho=9, ruido=5, sol="#ff9a72", solK=.52, cielo="#d8705a", cieloK=.6,
                                      muro=[[tNub - .4, 0], [tNub, .9], [tNad, .9], [tDen - .2, .35], [A[1], .5], [B[0], .15], [g1, .1]], muroAlto=3.2, muroAncho=5, muroColor="#a02a1c"))
    _sig = []
    for k_, d_, i_, g_ in ((.30, 7.5, 27, 9), (.52, 10.5, 28, 4), (.74, 12.0, 28, -1)):                # la cámara lo sigue por el aire
        t_ = tDes + (tI - tDes) * k_; x_, y_, _ = coh(t_); _sig.append(cy(round(t_, 3), uvC(x_), y_, d_, i_, g_))
    cam_ = [cam(g0, .66, .47, 30, 52, 5), cs(tRoj + .2, [.67, .47], 24, 40, 12, .5), cs(tMoj, [.61, .50], 20, 35, 5, .5), cs(tNad + .4, [.60, .53], 17, 40, -5, .3),
            cs(tDen + .1, mas(SR, .1, -1.6), 9.0, 40, -6, .7), cs(tFan - .3, mas(SR, .14, -.15), 2.6, 29, 6, .16), cs(tFan + .1, mas(SR, .14, 0), 1.15, 27, 12, .065, 18), cs(tNada + .1, mas(SR, .15, -.01), .95, 27, -9, .065, 17), cs(tBal + .2, mas(SR, .13, -.01), 1.1, 28, -16, .08, 18), cs(tBal + .75, mas(SR, .1, -.3), 2.2, 40, -14, .5),
            cs(tLuc + .6, TO, 6.2, 28, -11, 1.8), cs(tHel + .4, TO, 7.8, 29, 3, 1.4), cy(tTer + .25, RP, 1.4, 8.5, 33, 5), cy(tDes - .05, RP, 1.5, 5.6, 27, 11),
            *_sig, cy(tI + .35, IM, 2.7, 12.5, 27, -6), cy(tTod, IM, 2.9, 10.5, 30, 2),
            cy(tRNC + .4, pt(PH, 74816, 29760), YC_ + .05, 1.6, 27, 8, 19), cy(tRet + .2, pt(PH, 74816, 29760), YC_ + .05, 1.9, 30, 12, 20), cy(tDos, pt(PH, 74816, 29750), YC_ + .055, 1.15, 28, 6, 18), cy(tEli + .1, pt(PH, 74800, 29750), YC_ + .055, .95, 24, -5, 11),
            cy(tTu + .25, pt(PH, 74816, 29750), YC_ + .055, 1.0, 25, 3, 11), cy(tTu + .6, pt(PH, 74816, 29750), YC_ + .06, 1.3, 33, 2, 20), cy(max(B[1] - .05, tTu + .9), UP, 2.6, 9.5, 44, 0), cam(g1, .62, .50, 30, 57, 0)]
    hud = [dict(tipo="zona", t=g0, texto="EL MOJAVE"), dict(tipo="anio", t=g0, valor=2281),
           dict(tipo="contaminacion", t0=tRoj - .1, t1=tDen - .2, xy=(1360, 190), titulo="NUBE ROJA", claves=[[tRoj, 3], [tMoj + .3, 52], [tDen, 64]], nota=(tNad, "ORIGEN: DESCONOCIDO")),
           dict(tipo="sin_dano", t0=tFan + .3, t1=tLuc - .1, golpes=[tFan + .42 + .25 * k for k in range(7)], ancla="fantasma", texto="0"),
           dict(tipo="zona", t=tDen, texto="HELIOS UNO"),
           dict(tipo="marcador", ancla="helios", t0=tHel - .42, t1=tTer - .05, titulo="Helios Uno", sub="Las luces salen de su torre", largo=60),
           dict(tipo="zona", t=tTer + .2, texto="SITIO DE PRUEBAS REPCONN"),
           dict(tipo="marcador", ancla="repconn", t0=tTer + .4, t1=tRep + .1, titulo="Cohete de REPCONN", sub="Sitio de pruebas REPCONN", largo=40),
           dict(tipo="zona", t=tEst, texto="PRESA HOOVER"),
           dict(tipo="marcador", ancla="presa", t0=tPre - .15, t1=tNu2, titulo="Presa Hoover", sub="El cohete suelta la nube", largo=80),
           dict(tipo="retirada", t0=tRNC - .1, t1=tQue - .1, izq=(tRNC, "RNC"), der=(tLeg, "LEGIÓN"), se=tRet),
           dict(tipo="marcador", ancla="elijah", t0=tEli - .05, t1=tTu + .5, titulo="Elijah", sub="Exlíder de la Hermandad del Acero", largo=20, sube=[[tTu - .05, -640], [tTu + .1, -615], [tTu + .3, -420], [tTu + .5, -240]], lado="abajo"),
           dict(tipo="marcador", ancla="tu", t0=tTu - .2, t1=tTu + .5, titulo="Tú", largo=20, sube=[[tTu - .05, -640], [tTu + .1, -615], [tTu + .3, -420], [tTu + .5, -240]], lado="abajo")]
    toma("T6", g0, g1, c, cam_, hud, sol=[36, 30, 40], focoRango=.17, near=.006, sobreSuelo=.03, nearAuto=True,
         desenfoque=[[g0, 8], [tRoj, 5], [tFan, 2.5], [tLuc, 4], [tCoh, 4], [tPre, 4], [tRNC, 3], [tEli, 2.2], [B[1], 5], [g1, 12]],
         anclas=anclas(helios=[*TO, 2.1], repconn=[*RP, 2.7], presa=[*IM, round(yC + .1 - suelo(PH, IM), 3)], fantasma=[*HO[0], .13]),
         estrella=["«un cohete de REPCONN se estrella contra la presa Hoover» → despega de su plataforma real, cruza el mapa dejando estela y cae de punta en la presa, que revienta en nube roja → principio 2 (acción continua a través del mapa)",
                   "«una nube roja empieza a cubrir el Mojave» → un frente con muro rojo avanza de este a oeste y cambia la luz de todo lo que toca → principio 1 (el mapa reacciona)",
                   "«La República y la Legión se retiran» → corren por la corona de la presa en sentidos opuestos y dejan el centro vacío para los dos que quedan → principio 8 (vaciar el cuadro)"])


def _hoja_eventos():
    """hora de cada letrero 2D (para los sonidos y para revisar a tiempo)."""
    EV = {"_tiempos": "global"}
    for n, hs in HUD.items():
        L_ = []
        for h in hs:
            t = h.get("t0", h.get("t", 0))
            L_.append([round(t, 3), f"{h['tipo']} {h.get('titulo') or h.get('texto') or h.get('l1') or h.get('slug') or h.get('valor', '')}"])
            for f in h.get("filas", []) + h.get("lineas", []):
                L_.append([round(f[0], 3), f"{h['tipo']} · {f[-1] if isinstance(f[-1], str) else f[1]}"])
        EV[n] = sorted(L_)
    return EV


if __name__ == "__main__":
    for f in [g for k, g in sorted(globals().items()) if re.fullmatch(r"_T\d+", k)]:
        f()
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    # clips reales dentro de una toma (U13): [desde, hasta, qué]. efectos.py aparta la toma ahí y retoma con `desde`
    tC, tV = W("p12_1", "casi"), E("p12_1")
    VENTANAS.update({"T4": [[round(tC + .25, 2), round(tV + .1, 2), "p12_1 el Drifter cantando en el teatro Aces (clip real)"]]})
    LISTA = dict(sorted(LISTA.items(), key=lambda kv: kv[1][0]))
    print("tiempos:", "PROVISIONALES (_tl_prov.json)" if PROV else "timeline.json")
    json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
    json.dump(HUD, open(os.path.join(AQUI, "tomas", "_hud.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(VENTANAS, open(os.path.join(AQUI, "tomas", "_ventanas.json"), "w", encoding="utf-8"), indent=1)
    json.dump(_hoja_eventos(), open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for n, (a, b) in LISTA.items():
        print(f"{n:24s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")

