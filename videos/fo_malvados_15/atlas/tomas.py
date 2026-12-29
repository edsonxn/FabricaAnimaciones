# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D (Pip-Boy) de «Los 15 personajes más MALVADOS de Fallout» (Radio Yermo, 28-dic-2026).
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
R = "/videos/fo_malvados_15"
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
CONGELADAS = {"T1", "T2", "T5"}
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
    NB = [dict(t0=N[i][0] - .2, t1=N[i + 3][0] - .5, color=c["niebla"]["color"], dens=N[i + 1][1]) for c in capas if c.get("tipo") == "ambiente" and c.get("niebla") for N in [c["niebla"]["densidad"]] for i in range(0, len(N), 4)]
    if NB: capas = list(capas) + [dict(tipo="niebla_s15", disparos=NB, decorado=True)]      # 28-dic: la bruma de CADA tramo (el motor solo respeta la del último «ambiente»)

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
    os.makedirs(os.path.join(AQUI, os.environ.get("FAB_TOMAS", "tomas")), exist_ok=True)
    if nombre in CONGELADAS and os.path.exists(os.path.join(AQUI, os.environ.get("FAB_TOMAS", "tomas"), nombre + ".json")):      # 28-dic: su render final ya está en la fila: el .json no se vuelve a escribir
        LISTA[nombre] = [g0, g1]; HUD[nombre] = [dict(h) for h in hud]; return
    json.dump(EX, open(os.path.join(AQUI, os.environ.get("FAB_TOMAS", "tomas"), nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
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




# ---------------------------------------------------------------------------------------- ayudantes de fo_malvados_15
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
    if os.path.exists(os.path.join(AQUI, "diorama", S["n"] + "_lejos.json")):      # 28-dic (§R87): las casillas vecinas del .esm, para que detrás haya cerros y no el mapa pelón
        LJ = DIO(S["n"] + "_lejos"); r_, o_, p_ = [], [], []
        for a, b in tramos:
            r_ += [[a + .15, 0], [a + 1.1, 1], [b - .1, 1], [b + .45, 0]]; o_ += [[a + .1, 0], [a + .55, 1], [b, 1], [b + .35, 0]]; p_ += [[a + .1, 0], [a + .5, 1], [b, 1], [b + .3, 1]]
        out.append(dict(capa_dio(LJ, r_, o_, p_), segs=420, estratos=0, borde=.6))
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


NIVEL = {"presa_hoover": -2704}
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


PROPIOS = {}


def actor(n, uv, t0, t1, anims, giro=180, esc=None, S=None, **kw):
    """PNJ animado del juego (personas.py). giro 180 = de frente a la cámara (mira al sur); con `camina`, el rumbo sale de la ruta."""
    esc = esc or S["escala"]
    c = dict(tipo="modelo", gltf=MF + f"vivo_{n}.glb", u=uv[0], v=uv[1], escala=round(esc, 6), nivel=0, t0=round(t0, 3), t1=round(t1, 3),
             anims=[list(a) for a in anims], mancha=round(.62 * 128 * esc, 3), op=[[t0, 0], [t0 + .12, 1], [t1 - .1, 1], [t1, 0]], realceTex=.16)      # 28-dic: .35 de fundido dejaba al que se va SIN CABEZA varios cuadros (T4 17.3)
    if n in PROPIOS:
        c["gltf"] = PROPIOS[n]
    if "camina" in kw:
        c["frente"] = 180; c["rumboSuave"] = .45      # 28-dic (revisor): nadie se voltea en un cuadro
    else:
        c["giro"] = giro
    if n in _VISTOS:
        c["vuelve"] = f"el MISMO personaje ({n})"
    _VISTOS.add(n)
    c.update(kw)
    if "camina" in c:
        c["camina"] = camino(c["camina"])
    return c


BOCA_ARMA = dict(vangraff_l=(-17, 88, -45, 39), vangraff_p=(-26, 83, -52, 40), boone=(-34, 84, -62, 40), boone_ap=(-40, 71, -57, 45), sal=(4, 84, -37, 9), nero=(4, 84, -37, 9))      # medido en la pose «dispara»/«apunta»: punta del arma y grados que el arma se abre del cuerpo


def tiro(n, a, b, esc):
    """28-dic (revisor): (giro del cuerpo para que el ARMA apunte a `b`, uv de la punta del arma, su altura)."""
    x, y, z, ab = BOCA_ARMA[n]; g = mira(a, b) - ab; r = math.radians(g)
    return round(g, 1), mas(a, (x * math.cos(r) + z * math.sin(r)) * esc, (-x * math.sin(r) + z * math.cos(r)) * esc), round(y * esc, 3)


def cosa(gltf, uv, t0, t1, **kw):
    """objeto suelto del juego (sacar_modelos.py)."""
    c = dict(tipo="modelo", gltf=MF + gltf + ".glb", u=uv[0], v=uv[1], t0=round(t0, 3), t1=round(t1, 3), op=[[t0, 0], [t0 + .2, 1], [t1 - .3, 1], [t1, 0]])
    if gltf.startswith("ceniza"):
        c["oculta"] = "smoke"
    if gltf in _VISTOS:
        c["vuelve"] = f"el MISMO objeto ({gltf})"
    _VISTOS.add(gltf)
    c.update(kw)
    return c


def luzp(uv, dy, claves_, color="#ffcf8a", dist=2.0, decae=1.8):
    return dict(tipo="luz", u=uv[0], v=uv[1], dy=dy, color=color, dist=dist, decae=decae, intensidad=[[round(a, 3), b] for a, b in claves_])


def LLANO(S, tramos, tex, tono, r=75, brillo=1.2, semilla=33):
    """28-dic (§R87): el desierto sigue hasta el horizonte. Entre el relieve y la sierra se veía la mesa negra del mapa, una franja recta; solo mientras el relieve está arriba."""
    op = []
    for a, b in tramos: op += [[a + .7, 0], [a + 1.2, 1], [b - .15, 1], [b + .15, 0]]
    return dict(tipo="tierra_s15", u=S["uv"][0], v=S["uv"][1], rx=r, ry=r, tex=f"{R}/atlas/texturas/{tex}.png", tam=9, tono=tono, brillo=brillo, semilla=semilla, t0=round(tramos[0][0] + .7, 3), op=op, yFija=.012, decorado=True, vuelve="el desierto de alrededor")


def cielo(tramos, arriba="#20321c", abajo="#a9a16a", niebla="#5b5a3c", dens=.02, op=.9, nube=None, sierra=None):
    """cielo y bruma solo mientras el sitio está en pie. 28-dic: nube=(color, k) y sierra=(cerca, lejos): nubes y sierra en bruma, para que el horizonte no sea una raya con un color liso (§R87)."""
    O, N = [], []
    for a, b in tramos:
        O += [[a + .3, 0], [a + 1.2, op], [b - .1, op], [b + .5, 0]]
        N += [[a + .2, 0], [a + 1.2, dens], [b - .1, dens], [b + .5, 0]]
    CI = dict(arriba=arriba, abajo=abajo, op=O)
    if nube: CI.update(horizonte=abajo, abajo=niebla, nubeColor=nube[0], nubes=nube[1])
    if sierra: CI["horizonteSilueta"] = dict(estilo="montana", altura=.085, color=sierra[0], color2=sierra[1])
    return dict(tipo="ambiente", cielo=CI, niebla=dict(color=niebla, densidad=N))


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


def mira(a, b):
    """giro de un actor parado en `a` que mira a `b`."""
    return round(math.degrees(math.atan2(-(b[0] - a[0]), -(b[1] - a[1]))) % 360, 1)


# ====================================================================== T1 · p15_0..p15_5 · Jeannie May Crawford (~58 s)
# El mapa baja a Novac y brota el motel REAL con Dinky → [clip: el motel y Jeannie] → «Menos de Carla»: Carla en el patio, Boone en la boca del dinosaurio
# → ★ «flor de un cactus»: alrededor de Carla sale un cerco de cactus en flor y Jeannie no puede acercarse → «Una noche»: la única puerta encendida; dos
# esclavistas se llevan SOLO a Carla → [clip: Boone] → «El recibo sí sabe»: la caja fuerte de piso escupe el recibo y las chapas se apilan → «la
# invitas a caminar»: el paseo frente a Dinky → [clip: la boina] → la boca del dinosaurio dispara → el recibo, con su sello.
NO = DIO("novac_noche")
_fd = (.743, -.669)                                                      # hacia dónde mira Dinky (rz 132 del .esm)
DI = lambda d, l=0: pt(NO, 24789 + _fd[0] * d + _fd[1] * -l, -32501 + _fd[1] * d + _fd[0] * l)       # d = delante de Dinky, l = a su izquierda
BOCA = dict(d=590, l=90, z=8063)                                         # Boone de pie en la boca (medido en dinky.glb)


def _T1():
    z, a, b, d, e_, f_ = (f"p15_{i}" for i in range(6))
    g0, g1 = F(z) - M, E(f_) + M
    tJea, tMot, tSuy, tCui, tMen, tCar, tEsp, tBoo, tFra, tDic, tFlo, tBon, tMan, tAce = (W(z, "jeannie"), W(a, "motel"), W(a, "suyo"), W(a, "cuida"), W(a, "menos"), W(a, "carla"), W(a, "esposa"), W(a, "boone"),
        W(a, "francotirador"), W(a, "dice"), W(a, "flor"), W(a, "bonita"), W(a, "manera"), W(a, "acercarse"))
    tEcl, tEnt, tLle, tSol, tCa2, tBo2 = W(b, "esclavistas"), W(b, "entran"), W(b, "llevan"), W(b, "solo"), W(b, "carla"), W(b, "boone")
    tRec, tSab, tCla, tSob, tSen, tOtr, tCha = W(d, "recibo"), W(d, "sabe"), W(d, "clausula"), W(d, "sobrevive"), W(d, "senora"), W(d, "otras"), W(d, "chapas")
    tDec, tCob, tNoc, tInv, tCam, tEnf, tPon, tBoi, tDes, tDin, tRes = (W(e_, "decides"), W(e_, "cobra"), W(e_, "noche"), W(e_, "invitas"), W(e_, "caminar"), W(e_, "enfrente"), W(e_, "pones"), W(e_, "boina"),
        W(e_, "desde"), W(e_, "dinosaurio", 1), W(e_, "resto"))
    tGua, tSup, tDev = W(f_, "guardo"), W(f_, "supongo"), W(f_, "devoluciones")
    U = NO["uv"]; q = lambda x, y: pt(NO, x, y)
    A = (tJea - .75, F(b) + .7); N1 = (F(b) - .25, tCa2 + 1.15); N2 = (tCob - .1, F(f_) + .42); C = (tRec - .5, N2[0] + .55); D = (F(f_) + .45, g1 - .3)
    V1, V2, V3 = (tCui - .15, tMen - .15), (tBo2 - .1, F(d) - .1), (tPon - .6, W(e_, "y", 1) - .1)
    PC = q(23520, -30470)                                                 # patio del motel
    PJ = mas(PC, .95, .45)
    c = [MAPA()] + ESCENARIO(NO, [N1], suave=True, cruce=True, pintado=True, oculta="parkingblock") + ESCENARIO(NO, [N2], suave=True, semilla=9, oculta="parkingblock", vuelve="el MISMO pueblo, la noche del paseo") + EN_MAPA(NO, *A, n="novac_noche_llano", oculta="parkingblock", tierra=(q(24000, -31300), 10.5, 8.6), tex="dirtwastes01", tam=2.4, semilla=3)
    # la dueña, en su patio
    c.append(actor("jeannie", mas(PC, -.75, .25), A[0] + .5, V1[1], [[A[0] + .5, "quieto"], [tMot, "habla"], [tSuy, "senala"]], S=NO, giro=[[A[0] + .5, 172], [tSuy, 150]], ancla="jeannie"))
    # «Menos de Carla»: ella en el patio, y él allá arriba
    c.append(actor("carla", PC, tMen - .4, F(b) + .1, [[tMen - .4, "cadera"], [tDic, "brazos"]], S=NO, giro=[[tMen - .4, 196], [tDic, 176]], ancla="carla"))
    BO = DI(BOCA["d"], BOCA["l"])
    PB = mas(PC, -.45, .12)
    c.append(actor("boone", PB, tCar, tFlo, [[tCar, "camina"], [tBoo + .25, "quieto"], [tDic - .2, "camina"]], S=NO, camina=[[tCar, *mas(PC, -.60, .82)], [tBoo + .25, *PB], [tDic - .2, *mas(PB, .012, .02)], [tFlo, *mas(PC, -1.0, .85)]], ancla="boone"))
    # ★ el cerco de cactus: brota alrededor de ella y le cierra el paso a Jeannie
    c.append(actor("jeannie", mas(PC, 2.1, .95), tDic - .3, F(b) + .1, [[tDic - .3, "camina"], [tFlo + .35, "quieto"], [tMan - .1, "niega"]], S=NO, camina=[[tDic - .3, *mas(PC, 1.75, .8)], [tFlo + .35, *PJ], [tMan, *PJ], [tAce, *mas(PJ, -.008, -.0035)]], vuelve="la MISMA Jeannie", ancla="jeannie_b"))
    for i in range(13):
        an = 2 * math.pi * i / 13 + .21; r = .56 + .07 * (i % 3); t0 = tFlo - .25 + .075 * ((i * 5) % 13)
        P_ = mas(PC, r * math.cos(an), .82 * r * math.sin(an)); flor = i % 3 != 1
        c.append(cosa("cactus_barril_flor" if flor else f"cactus_barril_{1 + i % 3}", P_, t0, F(b) + .1, escala=NO["escala"] * (1.25 + .25 * (i % 2)), giro=40 * i, entra="sube", mancha=.3, realceTex=.3, decorado=i > 0, vuelve="el MISMO cerco de cactus", **({"ancla": "cactus"} if i == 0 else {})))
        if i % 3 == 0: c.append(polvo(t0, .7, punto=P_, radio=.08, n=8, tam=.09, vel=.18, sube=.25, color="#b79a6c", op=.5, semilla=20 + i))
    c.append(luzp(mas(PC, 0, .5), .5, [[tFlo - .1, 0], [tBon, .8], [F(b) - .4, .7], [F(b), 0]], color="#ffd0a0", dist=1.8))
    # la noche: la única puerta encendida
    PU = q(23350, -30040); FN = lambda s, l=0: q(23350 + .86 * s + .5 * l, -30040 - .5 * s + .86 * l)       # s = desde la puerta hacia el patio
    c.append(luzp(FN(245, -30), .85, [[tEnt - .3, 0], [tEnt, 1.5], [tCa2 + .3, 1.2], [tCa2 + .8, 0]], color="#ffe6cc", dist=2.2))      # la cara de Carla: el foco de la puerta le queda a la espalda
    c.append(luzp(FN(40, 95), 1.02, [[N1[0] + .5, 0], [tEcl - .1, 1.5], [tEnt, 1.5], [tEnt + .1, 2.6], [tEnt + .7, 1.7], [tCa2 + .3, 1.5], [tCa2 + .8, 0]], color="#ffb05a", dist=2.6))
    L_ = (N1[0] + .55, N1[1] + .25)
    for n, s0, l0, s1, l1, an_ in (("esclavista", 600, -140, 150, -130, "senala"), ("esclavista_2", 520, 150, 150, 105, "apunta")):
        p1 = FN(s1, l1); gg = math.radians(mira(p1, FN(115)) + (107 if an_ == "senala" else 0))      # el brazo de «senala» se abre 107° a la derecha del cuerpo
        c.append(actor(n, FN(s0, l0), L_[0], L_[1], [[L_[0], "camina"], [tEnt + .5, an_], [tLle, "camina"]], S=NO,
                       camina=[[L_[0], *FN(s0, l0)], [tEnt + .5, *FN(s1, l1)], [tLle, *mas(p1, -.012 * math.sin(gg), -.012 * math.cos(gg))], [L_[1], *FN(s1 + 420, l1 - 210)]], ancla=n))
    c.append(actor("carla", FN(20), tEnt + .1, L_[1], [[tEnt + .1, "camina"], [tEnt + .65, "teme"], [tLle, "camina"]], S=NO, op=[[tEnt + .1, 0], [tEnt + .22, 1], [L_[1] - .35, 1], [L_[1], 0]], camina=[[tEnt + .1, *FN(48)], [tEnt + .65, *FN(112)], [tLle, *FN(118)], [L_[1], *FN(400, -200)]], ancla="carla_b", vuelve="la MISMA Carla"))
    c.append(polvo(tLle + .1, 1.4, punto=FN(260, -60), radio=.3, n=12, tam=.2, vel=.2, sube=.15, color="#6d6250", op=.25, semilla=31))
    # la caja fuerte de piso y lo que tiene adentro
    X = mas(U, -.6, 1.2); H = 1.15; MARCO = "SafeFloor01:?1$"           # la losa lisa sin textura que la rodea: parecía sin terminar
    c += LOSA(circulo(X, .034, 40), [(C[0], C[1] - .4)], elev=.3, grosor=.25, brilloAncho=.16)
    c.append(cosa("caja_piso", X, C[0] + .15, C[1], ancho=2.5, giro=[[C[0], 160], [tSab, 184]], entra="sube", dy=.3, sombraSuelo=.3, mancha=2.4, realceTex=.4, oculta=MARCO, ancla="caja"))
    c.append(cosa("holodisco", mas(X, .1, .1), tRec, tCla - .1, ancho=1.0, giro=[[tRec, 0], [tCla, 200]], tumba=[[tRec, 0], [tSab, 72]], dy=[[tRec, .5], [tRec + .45, 2.2], [tSab + .6, 2.0], [tCla - .1, 2.3]], mancha=False, realceTex=.6, brillo=.1))
    for m_, (t_, n, du, dv) in enumerate(((tSab + .1, 8, -2.0, 1.15), (tCla + .1, 4, 1.75, 1.15), (tOtr - .1, 4, .55, 2.05))):                    # 1000, 500 y otras 500: una chapa por cada 125
        for i in range(n):
            t0 = t_ + .09 * i; P0, P1 = mas(X, .1, .3), mas(X, du + .05 * math.sin(i * 2.3), dv + .04 * math.cos(i * 3.1))
            c.append(cosa("chapa_nuka" if (i + m_) % 2 else "chapa", P0, t0, C[1], ancho=.95, frente=0, camina=[[t0, *P0], [t0 + .4, *P1]], dy=[[t0, .9], [t0 + .2, 2.3], [t0 + .4, .33 + .115 * i]], tumba=[[t0, 0], [t0 + .4, 360]], mancha=.9 if i == 0 else False, sombraSuelo=.3, realceTex=.5, posa="la pila de chapas que ya cayó",
                          decorado=i > 0, vuelve="las MISMAS chapas, que se apilan"))
    c.append(luzp(mas(X, .3, 1.0), 2.2, [[tRec - .1, 0], [tRec + .2, 7], [C[1] - .5, 6], [C[1], 0]], color="#ffd9a0", dist=5))
    # el paseo: ella delante, tú te quedas atrás
    yB = alto_dio(NO, BOCA["z"]); BL = BO
    J0, J1 = DI(1330, -620), DI(1440, -130); T0 = N2[0] + .55; tPar = tEnf + .5
    c.append(actor("jeannie", J0, T0, tDes + .6, [[T0, "camina"], [tPar, "quieto"], [tPon - .5, "habla"], ], S=NO, camina=[[T0, *J0], [tPar, *J1], [tPar + 1, *DI(1440.5, -129.5)]], vuelve="la MISMA Jeannie", ancla="jeannie_c"))
    c.append(actor("jeannie", J1, tRes + .1, N2[1] + .35, [[tRes + .1, "habla"], [tRes + .15, "desploma", 1.25, False]], S=NO, giro=210, vuelve="la MISMA Jeannie", ancla="jeannie_d"))
    c.append(actor("courier", DI(1300, -900), T0, V3[0] + .6, [[T0, "camina"], [tPar, "habla"]], S=NO, camina=[[T0, *DI(1395, -760)], [tPar, *DI(1500, -290)], [tPar + 1, *DI(1500.5, -289)]]))
    c.append(actor("courier_boina", DI(1560, 40), V3[0], tDes + .7, [[V3[0], "quieto"], [V3[1] + .15, "sombrero"]], S=NO, giro=[[V3[0], 214], [tDes, 205]], op=[[V3[0], 0], [V3[0] + .4, 1], [tDes + .4, 1], [tDes + .7, 0]], ancla="boina", vuelve="tú, ya con la boina"))
    GB, BB, yb = tiro("boone_ap", BO, J1, NO["escala"])
    c.append(actor("boone", BO, T0, N2[1], [[T0, "quieto"], [tDes - .5, "apunta"], [tRes, "dispara", 1, False]], S=NO, giro=GB, yAbs=round(alto_dio(NO, BOCA["z"]), 3), mancha=False, ancla="boone_b", vuelve="el MISMO Boone"))
    c.append(luzp(DI(BOCA["d"] + 40, BOCA["l"] - 40), round((BOCA["z"] + 60 - 6960) * NO["escala"], 3), [[tDes - .6, .0], [tDes - .2, .5], [tRes - .02, .5], [tRes + .02, 2.2], [tRes + .16, .3], [N2[1], 0]], color="#ffd08a", dist=2.6))
    c.append(dict(tipo="rayos", estilo="proyectil", color="#ffe7a8", colorCola="#ff9a3c", tam=.03, chispaTam=.02, luzInt=1, luzDist=1, disparos=[dict(de=BB, a=mas(J1, .05, .05), t0=tRes, t1=tRes + .8, dur=.09, arco=0, dyDe=round(yB + yb - suelo(NO, BB), 3), dyA=.36, cola=.5, impTam=.01)]))
    c.append(polvo(tRes + .55, .9, punto=J1, radio=.14, n=14, tam=.13, vel=.2, sube=.15, color="#a98f6a", op=.45, semilla=61))
    c.append(luzp(mas(J1, .4, .7), .9, [[N2[0] + .7, 0], [N2[0] + 1.3, .75], [tRes + .3, .75], [tRes + .9, .15], [N2[1], 0]], color="#9fc0ff", dist=3.2))
    c.append(LLANO(NO, [N1, N2], "dirtwastes01", "#e8dcc4"))
    # la caja se cierra con el recibo dentro
    c.append(cosa("caja_piso", mas(U, 0, .8), D[0], g1, ancho=2.9, giro=[[D[0], 150], [g1, 176]], entra="cae", mancha=2.6, realceTex=.4, oculta=MARCO, ancla="caja_f", vuelve="la MISMA caja: ahí lo guardó"))
    c.append(polvo(D[0] + .3, .8, punto=mas(U, 0, .8), radio=1.0, n=20, tam=.4, vel=.6, sube=.3, color="#7fae7c", op=.4, semilla=62))
    c.append(luzp(mas(U, .5, 2.4), 2.6, [[D[0], 0], [D[0] + .5, 8], [g1, 7]], color="#ffe0b0", dist=6))
    c.append(cielo([A], arriba="#33506a", abajo="#e0c890", niebla="#9a8a60", dens=.014)); c.append(cielo([N1], arriba="#070d1c", abajo="#27405a", niebla="#141c28", dens=.03, nube=("#3a5674", 0.5), sierra=("#0b1420", "#15253a"))); c.append(cielo([N2], arriba="#070d1c", abajo="#2c4a66", niebla="#141c28", dens=.03, nube=("#3f5f80", 0.5), sierra=("#0b1420", "#172a40")))
    for x in c:
        if x.get("tipo") == "modelo" and x.get("op"): x["op"] = [[t, .998 if v == 1 else v] for t, v in x["op"]]
    MJ = lambda t: (lambda s: DI(1315 + 155 * s, -760 + 550 * s))(max(0, min(1, (t - T0) / (tPar - T0))))      # 28-dic: a la altura de los dos que caminan, con las patas de Dinky encima
    cam_ = [cam(g0, .52, .56, 46, 66, 0), cam(tJea - .2, U[0], U[1] + .01, 20, 52, -4), cs(tMot, mas(PC, -.45, .25), 2.9, 28, 4, .42), cs(tSuy + .2, mas(PC, -.62, .2), 1.42, 26, 12, .36), cs(V1[0] + .3, mas(PC, -.62, .2), 1.36, 26, 16, .35),
            cs(tMen - .3, mas(PC, .1, 0), 2.7, 32, 20, .33), cs(tCar + .3, mas(PC, -.05, 0), 1.75, 26, 18, .34), cs(tBoo + .2, mas(PC, -.26, .03), 1.7, 26, 10, .34), cs(tFra + .5, mas(PC, -.3, .04), 1.45, 26, 6, .36), cs(tDic + .3, mas(PC, .4, .2), 2.6, 31, 12, .28), cs(tFlo + .4, mas(PC, .22, .05), 2.1, 29, 8, .27), cs(tMan, mas(PC, .35, .1), 1.95, 26, 2, .29), cs(tAce + .3, mas(PC, .2, .05), 2.4, 33, -4, .24),
            cs(F(b) + .1, FN(300), 7.0, 34, 18, .5), cs(tEcl, FN(260), 3.0, 17, 26, .4), cs(tEnt + .4, FN(140), 1.95, 12, 20, .33), cs(tLle + .4, FN(260, -60), 2.3, 14, 14, .33), cs(tCa2 + .3, FN(360, -120), 4.6, 24, 8, .5),
            cs(V2[0] + .3, FN(300), 7.5, 40, 2, .3), cam(V2[1] - .4, U[0], U[1] + .005, 16, 55, 0),
            cs(tRec, mas(X, .1, .3), 8.6, 40, -7, .9), cs(tSab + .5, mas(X, .3, .2), 8.2, 34, 0, 1.1), cs(tCla + .2, mas(X, .9, .2), 9.6, 36, 3, 1.0), cs(tOtr + .5, mas(X, 1.2, .3), 9.8, 34, 6, .8), cs(tDec + .1, mas(X, 1.0, .5), 10, 44, 6, .5),
            cs(T0 + .3, DI(900, -350), 8.4, 22, 12, 1.5), cs(T0 + 1.25, MJ(T0 + 1.25), 1.75, 7, 22, .34), cs(tEnf + .2, MJ(tEnf + .2), 1.72, 6, 27, .33), cs(V3[0] + .2, DI(1480, -170), 1.8, 8, 30, .32), cs(V3[1] - .1, DI(1550, 30), 1.8, 10, 30, .38), cs(tDes - .1, DI(1540, 20), 1.75, 7, 28, .45),
            cy(tDes + .6, BL, yB + .1, 3.4, 5, 30, 34), cy(tDin + .25, BL, yB + .36, 1.55, 4, 34, 32), cy(tRes + .15, BL, yB + .38, 1.35, 4, 34, 32), cs(tRes + .43, DI(1410, -110), 3.0, 13, 29, .55), cs(F(f_) + .3, DI(1425, -120), 2.6, 17, 25, .35),
            cs(D[0] + .5, mas(U, .3, .7), 9.5, 42, -6, .8), cs(tSup, mas(U, 1.6, .7), 7.8, 35, 4, .9), cs(tDev + .3, mas(U, 1.6, .7), 7.0, 34, 8, .9), cam(g1, U[0], U[1] + .01, 11, 52, 6)]
    filas = lambda t1_, t2_, t3_: [(t1_, "CARLA BOONE", 1000), (t2_, "SU BEBÉ", 500), (t3_, "SI SOBREVIVE", 500)]
    hud = [dict(tipo="zona", t=g0, texto="NOVAC"), dict(tipo="anio", t=g0, valor=2281),
           dict(tipo="marcador", ancla="jeannie", t0=tJea + .55, t1=V1[0] + .2, titulo="Jeannie May Crawford", sub="Dueña del motel Dino Dee-Lite", largo=60),
           dict(tipo="marcador", ancla="carla", t0=tCar - .1, t1=tBoo - .1, titulo="Carla", sub="La esposa de Boone", largo=50),
           dict(tipo="marcador", ancla="boone", t0=tBoo + .05, t1=tDic - .15, titulo="Craig Boone", sub="Francotirador, turno de noche", largo=40),
           dict(tipo="marcador", ancla="cactus", t0=tBon, t1=F(b) - .2, titulo="Flor de cactus", sub="Muy bonita; no te acerques", largo=60, lado="abajo"),
           dict(tipo="marcador", ancla="esclavista", t0=tEcl + .1, t1=tLle + .5, titulo="Esclavistas", sub="La Legión de César", largo=50, color="#ff5a48"),
           dict(tipo="marcador", ancla="carla_b", t0=tSol - .05, t1=tCa2 + .8, titulo="Solo a Carla", largo=60),
           dict(tipo="recibo", t0=tRec + .3, t1=tDec + .1, xy=(1180, 130), titulo="RECIBO DE COMPRA", sub="La Legión · Novac", filas=filas(tSab, tCla + .1, tOtr), clave=2),
           dict(tipo="marcador", ancla="boina", t0=V3[1] + .1, t1=tDes + .1, titulo="La boina de Boone", sub="La señal", largo=50),
           dict(tipo="recibo", t0=F(f_) + .25, t1=g1 - .25, xy=(1060, 130), titulo="RECIBO DE COMPRA", sub="La Legión · Novac", filas=filas(F(f_) + .47, F(f_) + .56, F(f_) + .65), clave=2, sello=(tDev - .05, "SIN DEVOLUCIONES"))]
    VENTANAS["T1"] = [[round(V1[0], 2), round(V1[1], 2), "p15_1 el motel Dino Dee-Lite y Jeannie May atendiendo (clip real FNV)"], [round(V2[0], 2), round(V2[1], 2), "p15_2 Boone en la boca de Dinky, su diálogo de «One for My Baby» (clip real)"],
                      [round(V3[0], 2), round(V3[1], 2), "p15_4 ponerse la boina del 1st Recon en el Pip-Boy / frente a Dinky (clip real)"]]
    día, noche = [44, 34, 30], [-26, 40, 22]
    SOL["T1"] = [[g0, día], [N1[0], día], [N1[0] + .5, noche], [N1[1], noche], [N1[1] + .5, día], [N2[0], día], [N2[0] + .5, noche], [N2[1], noche], [N2[1] + .5, día]]
    nx = lambda n_, v_: [[g0, v_]] + [k for a_, b_ in (N1, N2) for k in ([a_ + .1, v_], [a_ + .8, n_], [b_ - .1, n_], [b_ + .5, v_])]
    PRO_TOMA["T1"] = dict(color=dict(exposicion=nx(.80, 1.32), sat=nx(.80, 1.0), sombras="#dfe8f2"), niebla=dict(rayos=nx(.06, .25)))
    toma("T1", g0, g1, c, cam_, hud, sol=día, focoRango=.16, near=.008, sobreSuelo=.04,
         desenfoque=[[g0, 12], [tSuy, 4], [tCar, 3], [tFra, 3], [tFlo, 3], [tEnt, 3], [tRec, 4], [tInv, 4], [tDes, 3], [tDev, 4], [g1, 12]],
         anclas=anclas(jeannie=[*mas(PC, -.75, .25), .56], carla=[*PC, .56], cactus=[*mas(PC, .5, .3), .15]),
         estrella=["«era como la flor de un cactus» → un cerco de cactus en flor brota alrededor de Carla y Jeannie se queda fuera, sin poder dar otro paso → principio 1 (la metáfora hecha cosa)",
                   "«él, desde la boca del dinosaurio, hace el resto» → la cámara sube del paseo a los dientes de Dinky, un destello, y vuelve a la calle vacía → principio 2 (acción que cruza el cuadro)",
                   "«por si había devoluciones» → el recibo sale de la caja y le cae el sello SIN DEVOLUCIONES → principio 8 (remate)"])


# ====================================================================== T2 · p14_0..p14_6 · Alice McLafferty (~66 s)
# El patio REAL de la Crimson Caravan y su dueña → [clip: Crimson] → el libro con los tres nombres de la competencia → el mapa entero: las tres
# caravanas caen cada una en su sitio (láser · plasma · las dos) → ★ Griffin: tres hombres con las manos en alto, tres disparos, tres montones → [clip:
# los Van Graff] → «los caminos libres»: columnas de humo donde estaba la competencia y una sola carreta en marcha → [clip: Alice te contrata] → Cass en el
# Puesto del Mojave, con el contrato que compra cenizas → [comentario] → los tres montoncitos sobre su libro.
CR, GR, OP = DIO("crimson_patio"), DIO("griffin_sitio"), DIO("outpost_sitio")


def _T2():
    z, a, b, d, e_, f_, h_ = (f"p14_{i}" for i in range(7))
    g0, g1 = F(z) - M, E(h_) + M
    tAli, tDir, tCom, tCal, tMet, tCpt, tDej = W(z, "alice"), W(a, "dirige"), W(a, "compania"), W(a, "california"), W(a, "metodo"), W(a, "competencia"), W(a, "deje")
    tCas, tGri, tDun, tUna, tHom, tTre, tCen = W(b, "cassidy"), W(b, "griffin"), W(b, "durable"), W(b, "en"), W(b, "hombres"), W(b, "tres"), W(b, "ceniza")
    tFir, tVan, tTra, tQue, tQud, tCam_, tLib = W(d, "firma"), W(d, "van"), W(d, "trato"), W(d, "queman"), W(d, "quedan"), W(d, "caminos"), W(d, "libres")
    tCon, tPar, tCss, tNom, tMan, tPre, tQui, tNoS, tHec = W(e_, "contrata"), W(e_, "para"), W(e_, "cass"), W(e_, "nombre"), W(e_, "mando"), W(e_, "pregunta"), W(e_, "quieren"), W(e_, "no", 1), W(e_, "hecha")
    tCue, tRed, tCo2, tMon = W(h_, "cuentas"), W(h_, "reducir"), W(h_, "competencia"), W(h_, "montoncitos")
    UC, UG, UO = CR["uv"], GR["uv"], OP["uv"]; KA, GF, DU = L["cassidy_caravans_wreckage"], L["griffin_wares_sacked_caravan"], L["durable_dunn_s_sacked_caravan"]
    q, o = (lambda x, y: pt(CR, x, y)), (lambda x, y: pt(OP, x, y))
    A = (tAli - .7, F(b) + .15); N = (tUna - .2, F(d) + .15); O = (tCss - .6, F(f_) + .2)
    V1, V2, V3, V4 = (tCom - .15, W(a, "y") - .1), (F(d), tTra - .15), (F(e_), W(e_, "compres") - .1), (F(f_) - .1, F(h_) - .1)
    AL = q(14480, 17190)
    c = [MAPA()] + ESCENARIO(GR, [N], suave=True) + ESCENARIO(OP, [O], suave=True, semilla=11) + EN_MAPA(CR, *A, n="crimson_patio_llano", tierra=(q(14350, 17750), 9.2, 7.4), tex="asphaltwasteland01", tam=2.0, tono=(132, 118, 96), semilla=4) 
    c.append(actor("alice", AL, A[0] + .5, A[1], [[A[0] + .5, "quieto"], [tDir, "habla"], [tMet - .1, "cadera"], [tCpt, "senala"], [tDej + .3, "brazos"]], S=CR, giro=[[A[0] + .5, 176], [tMet, 190], [tDej, 172]], ancla="alice"))
    for i, (x, y, r, an_) in enumerate(((14060, 17130, 215, "quieto"), (14700, 17330, 128, "muge"))):
        c.append(actor("brahman", q(x, y), A[0] + .55, A[1], [[A[0] + .55, an_]], S=CR, giro=r, decorado=True, vuelve="el ganado de la MISMA caravana"))
    for x, y, g_, k_, n_ in ((14330, 17250, 12, .42, "caja_novac"), (14395, 17300, 70, .36, "caja_novac"), (14290, 17170, -30, 1, "caja_municion")):      # la carga de la caravana, a su espalda
        c.append(cosa(n_, q(x, y), A[0] + .5, A[1], escala=CR["escala"] * k_, giro=g_, mancha=.5, realceTex=.3, decorado=True, vuelve="la carga de la caravana"))
    c.append(actor("caravanero", q(14930, 16990), A[0] + .6, A[1], [[A[0] + .6, "camina"]], S=CR, camina=[[A[0] + .6, *q(14930, 16990)], [V1[0] + .3, *q(14760, 16960)], [A[1], *q(14690, 16900)]], decorado=True))
    # el mapa entero: tres caravanas, cada una en su sitio
    for k, (P_, tm, n1) in enumerate(((KA, tCas, "caravanero"), (GF, tGri, "caravanero_2"), (DU, tDun, "caravanero"))):
        t0 = F(b) - .35 if k == 0 else tm - .95; tf = tm + .2
        gi = (-28, -34, -36)[k]; ra = math.radians(gi)
        c.append(cosa("carreta", mas(P_, .0, -.25), t0, tf + 1.2, alto=1.35, giro=90 + gi, entra="sube", mancha=2.4, realceTex=.3, tumba=[[tf + .05, 0], [tf + .5, -16]], op=[[t0, 0], [t0 + .2, 1], [tf + .55, 1], [tf + 1.2, 0]], ancla=f"car{k}", vuelve="otra caravana de la competencia", decorado=k > 0))
        c.append(actor("brahman", mas(P_, 2.6 * math.cos(ra), -.25 - 2.6 * math.sin(ra)), t0 + .05, tf + .9, [[t0, "quieto"], [tf - .1, "golpe"]], esc=PL * .85, giro=270 + gi, entra="sube", decorado=True, vuelve="otro animal de tiro"))
        c.append(actor(n1, mas(P_, .9, 1.0), t0 + .1, tf + .8, [[t0, "quieto"], [tf - .25, "teme"]], esc=PL * .85, giro=165 + 15 * k, entra="sube", vuelve="otro caravanero de la competencia"))
        for j, (n2, col, du) in enumerate((("vangraff_l", "#ff4a34", -3.7), ("vangraff_p", "#6dff7a", -4.1))):
            if k < 2 and j != k: continue
            t1_ = tm - .75; PV = mas(P_, du, 1.5 - 2.3 * j); gT, BA, yA = tiro(n2, PV, mas(P_, 0, -.25), PL * .9)
            c.append(actor(n2, PV, t1_, tf + 1.0, [[t1_, "apunta"], [tm - .02, "dispara", 1, False]], esc=PL * .9, giro=gT, entra="sube", vuelve="los MISMOS matones de los Van Graff", ancla=f"vg{k}{j}"))
            c.append(dict(tipo="rayos", estilo="proyectil", color=col, colorCola=col, tam=.2, chispaTam=.2, luzInt=9, luzDist=4, disparos=[dict(de=BA, a=mas(P_, .2 + .3 * i, -.1 + .25 * i), t0=tm + .1 * i, t1=tm + 1.0, dur=.1, arco=0, dyDe=yA, dyA=.8, cola=.7, impTam=.5, luz=i == 0) for i in range(3)]))
        c.append(dict(tipo="hoguera_s15", puntos=[[*mas(P_, -.5, -.42), .42, 1.7, 1.15], [*mas(P_, .5, -.40), .42, 1.45, 1.0], [*mas(P_, .05, -.12), .40, 2.1, 1.35]], humo=5, chispas=8, semilla=41 + k, op=[[tf - .1, 0], [tf + .2, 1], [N[0] - .1, .9], [N[0] + .25, 0]], vuelve="otra caravana ardiendo"))
        c.append(luzp(mas(P_, 0, .8), 1.3, [[tf - .1, 0], [tf + .1, 5], [N[0], 4], [N[0] + .4, 0]], color="#ff9a4a", dist=6))
    # ★ Griffin: tres hombres, tres montones
    GP = [mas(UG, .92, .42), mas(UG, 1.52, .30), mas(UG, 2.08, .46)]; GI = [-26, 0, 26]; TX = [tHom - .15, tHom + .55, tTre - .1]
    c.append(cosa("carreta", mas(UG, 1.75, -.75), N[0] + .35, N[1] + .1, escala=GR["escala"], giro=78, tumba=0, mancha=.9, realceTex=.3, decorado=True, vuelve="la carreta de Griffin"))
    c.append(dict(tipo="hoguera_s15", puntos=[[*mas(UG, 1.66, -.80), .16, .52, .36], [*mas(UG, 1.86, -.79), .16, .44, .32], [*mas(UG, 1.76, -.70), .15, .66, .42]], humo=4, chispas=6, semilla=47, op=[[N[0] + .8, 0], [N[0] + 1.2, 1], [N[1] - .1, .8], [N[1] + .2, 0]], vuelve="la caravana que ya arde"))
    c.append(luzp(mas(UG, 1.7, -.2), .6, [[N[0] + .8, 0], [N[0] + 1.2, 1.4], [N[1] - .2, 1.2], [N[1] + .1, 0]], color="#ff8a3a", dist=2.4))
    for i, n in enumerate(("caravanero", "caravanero_2", "caravanero")):
        t0 = N[0] + .55
        c.append(actor(n, GP[i], t0, TX[i] + .5, [[t0, "alto"]], S=GR, giro=180 + GI[i] * .5, op=[[t0, 0], [t0 + .3, 1], [TX[i] + .05, 1], [TX[i] + .32, 0]], ancla=f"h{i}", vuelve="los hombres de Griffin"))
        c.append(actor(n, GP[i], TX[i], TX[i] + .6, [[t0, "alto"]], S=GR, giro=180 + GI[i] * .5, espectral=dict(color="#ff5a30" if i != 1 else "#58ff70", borde="#ffd0a0" if i != 1 else "#d8ffd0", int=1.1, op=.95), mancha=False, op=[[TX[i], 0], [TX[i] + .06, 1], [TX[i] + .25, 1], [TX[i] + .6, 0]], posa="se deshace de pie", vuelve="los hombres de Griffin"))
        c.append(cosa("ceniza", GP[i], TX[i] + .18, N[1] + .1, escala=GR["escala"] * .85, giro=50 * i, entra="sube", mancha=.4, realceTex=.4, ancla=f"m{i}", vuelve="otro montón de ceniza", decorado=i > 0))
        c.append(polvo(TX[i] + .1, 1.4, punto=GP[i], radio=.09, n=34, tam=.09, vel=.16, sube=.55, color="#c8c4b8", op=.7, semilla=80 + i))
        c.append(polvo(TX[i] + .05, .7, punto=GP[i], radio=.07, n=18, tam=.04, vel=.3, sube=.9, color="#ffb060" if i != 1 else "#a0ff90", op=.95, semilla=84 + i))
        c.append(luzp(mas(GP[i], 0, .2), .35, [[TX[i] - .04, 0], [TX[i], 2.2], [TX[i] + .3, 0]], color="#ff7040" if i != 1 else "#70ff80", dist=1.6))
    VG = [mas(UG, .28, .86), mas(UG, .42, -.30)]
    for j, n in enumerate(("vangraff_l", "vangraff_p")):
        c.append(actor(n, VG[j], N[0] + .55, TX[2 - j] + .75, [[N[0] + .55, "apunta"], [TX[j] - .03, "dispara", 1, False], [TX[j] + .5, "apunta"]] + ([[TX[2] - .03, "dispara", 1, False], [TX[2] + .5, "apunta"]] if j == 0 else []), S=GR,
                       giro=(lambda T_: [[N[0], T_(j)], [TX[j] + .35, T_(j)], [TX[2] - .15, T_(2 - j)]])(lambda i: tiro(n, VG[j], GP[i], GR["escala"])[0]), vuelve="los MISMOS matones de los Van Graff", ancla=f"tirador{j}"))
    TG = [tiro("vangraff_l", VG[0], GP[0], GR["escala"]), tiro("vangraff_p", VG[1], GP[1], GR["escala"]), tiro("vangraff_l", VG[0], GP[2], GR["escala"])]      # los rayos salen de la punta del arma
    c.append(dict(tipo="rayos", estilo="proyectil", color="#ff6040", colorCola="#ff2a10", tam=.03, chispaTam=.03, luzInt=1, luzDist=1.2, disparos=[dict(de=TG[i][1], a=GP[i], t0=TX[i] - .02, t1=TX[i] + .6, dur=.09, arco=0, dyDe=TG[i][2], dyA=.33, cola=.8, impTam=.05) for i in (0, 2)]))
    c.append(dict(tipo="rayos", estilo="proyectil", color="#7dff86", colorCola="#1fae3a", tam=.045, chispaTam=.03, luzInt=1, luzDist=1.2, disparos=[dict(de=TG[1][1], a=GP[1], t0=TX[1] - .02, t1=TX[1] + .6, dur=.12, arco=0, dyDe=TG[1][2], dyA=.33, cola=.5, impTam=.05)]))
    # el trato: humo donde estaba la competencia, y una sola carreta en marcha
    for k, P_ in enumerate((KA, GF, DU)):
        c.append(dict(tipo="humo_columna", puntos=[[*P_, .8, .2]], alto=5.5, capas=18, viento=[-.5, .35], color="#3a3630", brasaColor="#ff6a2a", decorado=k > 0, vuelve="el humo de cada caravana", op=[[tTra - .4, 0], [tQue, .85], [F(e_), .7], [F(e_) + .4, 0]], semilla=90 + k))
        c.append(cosa("ceniza_gris", P_, tQue - .1 + .1 * k, F(e_) + .3, ancho=1.9, giro=70 * k, entra="sube", mancha=1.4, realceTex=.12, vuelve="lo que quedó de cada caravana", decorado=True))
    PA = mas(UC, .1, 1.1)
    R1 = [UC, [.560, .285], [.572, .360], [.553, .452], [.590, .560], [.6248, .6799]]; R2 = [UC, [.505, .250], [.455, .300], [.420, .420], [.372, .600], [.330, .770], [.2945, .8998]]
    for i, r_ in enumerate((R1, R2)):
        c.append(ruta(r_, tCam_ - .3 + .15 * i, 1.3, color="#8dffa0", ancho=.22, op=[[tCam_ - .3, 1], [F(e_), 1], [F(e_) + .4, 0]], vuelve="otro camino libre"))
    KR = [[round(tCam_ - .1 + .3 * i, 3), *a_lo_largo(R1, .10 + .045 * i)] for i in range(int((F(e_) + .3 - tCam_) / .3) + 1)]
    KB = [[t, *a_lo_largo(R1, .10 + .045 * i + .062)] for i, (t, *_x) in enumerate(KR)]
    c.append(cosa("carreta", KR[0][1:], tCam_ - .1, F(e_) + .3, alto=1.35, frente=0, camina=KR, mancha=2.0, realceTex=.3, ancla="unica", vuelve="la única carreta que queda"))
    c.append(actor("brahman", KB[0][1:], tCam_ - .1, F(e_) + .3, [[tCam_ - .1, "camina"]], esc=PL * .85, camina=KB, vuelve="su animal de tiro"))
    # Cass en el Puesto del Mojave
    PK = o(-80250, -100470)
    c.append(actor("cass", PK, O[0] + .5, O[1], [[O[0] + .5, "quieto"], [tNom + .2, "cadera"], [tPre - .1, "habla"], [tNoS, "senala"], [tHec, "niega"]], S=OP, giro=[[O[0] + .5, 195], [tMan, 205], [tNoS, 192]], ancla="cass"))
    c.append(actor("courier", mas(PK, -.60, .26), O[0] + .55, O[1], [[O[0] + .55, "camina"], [tNom - .1, "habla"], [tMan + .4, "quieto"], [tQui, "explica2"], [tHec, "quieto"]], S=OP, camina=[[O[0] + .55, *mas(PK, -1.5, .62)], [tNom - .1, *mas(PK, -.60, .26)], [tNom + 1, *mas(PK, -.595, .258)]]))
    PH = mas(PK, -.30, .04)
    for i in range(6):                                                    # las chapas que ofrece la compradora caen entre los dos… y lo que compran es ceniza
        t0 = tQui - .1 + .1 * i
        c.append(cosa("chapa_nuka" if i % 2 else "chapa", mas(PK, -.48, .25), t0, tHec - .3, ancho=.13, frente=0, camina=[[t0, *mas(PK, -.48, .25)], [t0 + .35, *mas(PH, .05 * math.sin(i * 2.4), .05 * math.cos(i * 1.7))]], dy=[[t0, .33], [t0 + .16, .46], [t0 + .35, .012 + .013 * i]], tumba=[[t0, 0], [t0 + .35, 360]], mancha=False, realceTex=.5, posa="chapas ya en el suelo", decorado=i > 0, vuelve="las chapas de la oferta"))
    c.append(cosa("ceniza", PH, tHec - .5, O[1], escala=OP["escala"] * .8, giro=30, entra="sube", mancha=.4, realceTex=.4, posa="ceniza", vuelve="la ceniza de su caravana"))
    c.append(polvo(tHec - .45, 2.4, punto=mas(PK, .1, .3), radio=.5, n=60, tam=.05, vel=.12, sube=-.25, color="#d8d4c8", op=.8, semilla=95))
    # sus cuentas: tres montoncitos
    XB = mas(UC, .3, 1.6)
    c += LOSA(ovalo(XB, .055, .030, 40), [(F(h_) - .3, None)], elev=.35, grosor=.25, brilloAncho=.16)
    c.append(actor("alice", mas(XB, 0, -1.4), F(h_) - .1, g1, [[F(h_) - .1, "brazos"], [tRed, "senala"], [tMon - .1, "aplaude"]], esc=PL * 1.9, dy=.35, giro=180, vuelve="la MISMA Alice, con sus cuentas", ancla="alice_b", entra="sube"))
    for i in range(3):
        t0 = (tCue, tRed, tCo2)[i] - .05
        c.append(cosa("ceniza_gris", mas(XB, -2.6 + 2.6 * i, .9), t0, g1, ancho=1.9, dy=[[t0, 2.2], [t0 + .28, .35]], sombraSuelo=.35, giro=80 * i, mancha=1.5, realceTex=.12, ancla=f"mb{i}", vuelve="los MISMOS tres montones", decorado=i > 0))
        c.append(polvo(t0 + .26, .8, punto=mas(XB, -2.6 + 2.6 * i, .9), radio=.4, n=18, tam=.3, vel=.6, sube=.3, color="#c8c4b8", op=.6, semilla=97 + i))
    c.append(luzp(mas(XB, .4, 2.6), 3.0, [[F(h_) - .2, 0], [F(h_) + .3, 8], [g1, 7]], color="#ffe0b0", dist=8))
    c.append(cielo([A], arriba="#33506a", abajo="#e6cf9a", niebla="#a08c60", dens=.012)); c.append(cielo([N], arriba="#221c30", abajo="#b0785a", niebla="#6a4838", dens=.045, nube=("#c89474", 0.6), sierra=("#3a2a28", "#6a4a40"))); c.append(cielo([O], arriba="#3a6484", abajo="#e8d4a0", niebla="#b8a478", dens=.028, nube=("#dfe6e4", 0.5), sierra=("#8a7a62", "#a89a80"))); c.append(LLANO(OP, [O], "scrubwastes01", "#d8c8a0"))
    for x in c:
        if x.get("tipo") == "modelo" and x.get("op"): x["op"] = [[t, .998 if v == 1 else v] for t, v in x["op"]]
    MC = mas(UG, 1.5, .4)
    cam_ = [cam(g0, UC[0], UC[1] + .03, 24, 60, 0), cs(tAli + .2, mas(AL, .1, 0), 5.0, 30, 14, .5), cs(tDir + .2, mas(AL, .08, 0), 1.45, 26, 6, .34), cs(V1[0] + .3, mas(AL, .1, 0), 1.4, 26, -2, .34), cs(V1[1] - .1, mas(AL, .2, 0), 1.42, 26, -14, .34), cs(tCpt + .2, mas(AL, .30, 0), 1.38, 25.5, -8, .34), cs(tDej + .3, mas(AL, .30, 0), 1.42, 26, -3, .34),
            cam(F(b) + .1, .505, .300, 30, 58, 0), cs(tCas - .5, mas(KA, .2, .1), 13, 42, -8, .5), cs(tCas + .35, mas(KA, .2, .1), 10.6, 36, -3, .6), cs(tGri - .15, mas(GF, .2, .1), 10.8, 38, 8, .6), cs(tGri + .4, mas(GF, .2, .1), 10.0, 34, 11, .6), cs(tDun - .1, mas(DU, .1, .0), 11, 37, -9, .6), cs(tDun + .75, mas(DU, .1, .0), 10.2, 33, -12, .6),
            cs(N[0] + .5, mas(UG, 1.5, .2), 6.5, 34, -8, .3), cs(tHom - .35, mas(MC, .02, .1), 2.75, 12, -5, .33), cs(tHom + .7, mas(MC, 0, .05), 2.6, 10, 2, .32), cs(tTre + .3, MC, 2.2, 13, 8, .22), cs(tCen + .3, mas(MC, 0, .05), 1.6, 16, 14, .10), cs(N[1] - .1, MC, 2.6, 26, 16, .1),
            cs(V2[1] - .5, [.50, .31], 26, 50, 0, .3), cs(tQue + .2, [.505, .29], 21, 45, -6, .6), cs(tCam_, a_lo_largo(R1, .165), 13, 40, 5, 1.2), cs(tCam_ + .8, a_lo_largo(R1, .165 + .135), 11.5, 38, 7, 1.3), cs(F(e_) - .1, a_lo_largo(R1, .165 + .15 * (F(e_) - .1 - tCam_)), 9.5, 34, 10, .6),
            cs(V3[1] - .5, UO, 14, 46, 0, .3), cs(tCss + .5, PK, 3.2, 16, -14, .42), cs(tNom + .3, mas(PK, .02, 0), 1.9, 8, -5, .37), cs(tMan + .4, mas(PK, .03, 0), 1.55, 6, 6, .38), cs(tPre + .1, mas(PK, .03, .05), 1.5, 7, 12, .36), cs(tNoS + .2, mas(PK, .04, .06), 1.55, 9, 7, .31), cs(E(e_) - .1, mas(PK, .13, .05), 1.65, 12, -2, .33),
            cs(V4[0] + .5, mas(PK, 0, 0), 5, 36, -4, .3), cs(V4[1] - .6, UC, 16, 52, 0, .3), cs(tCue + .1, XB, 9.8, 36, -7, 1.3), cs(tCo2, mas(XB, 0, .1), 9.8, 33, 4, 1.65), cs(tMon + .3, mas(XB, 0, .1), 9.2, 31, 8, 1.8), cs(g1, mas(XB, 0, .1), 10.2, 34, 5, 1.9)]
    hud = [dict(tipo="zona", t=g0, texto="CRIMSON CARAVAN"), dict(tipo="anio", t=g0, valor=2281), dict(tipo="anio", t=F(b), valor=2281),
           dict(tipo="marcador", ancla="alice", t0=tAli - .05, t1=V1[0] + .2, titulo="Alice McLafferty", sub="Jefa de la Crimson Caravan", largo=60),
           dict(tipo="competencia", t0=tMet - .3, t1=N[0] + .2, xy=(1250, 130), titulo="LA COMPETENCIA", filas=[(tMet, tCas + .25, "CASSIDY"), (tMet + .25, tGri + .25, "GRIFFIN"), (tMet + .5, tDun + .25, "DURABLE DUNN")]),
           dict(tipo="marcador", ancla="car0", t0=tCas - .55, t1=tCas + .8, titulo="Caravanas Cassidy", largo=60), dict(tipo="marcador", ancla="car1", t0=tGri - .45, t1=tGri + .75, titulo="Mercancías Griffin", largo=60), dict(tipo="marcador", ancla="car2", t0=tDun - .4, t1=N[0] - .22, titulo="Caravana Durable Dunn", largo=60),
           dict(tipo="zona", t=N[0], texto="CARAVANA DE GRIFFIN"), dict(tipo="marcador", ancla="mc", t0=tTre + .25, t1=N[1] - .15, titulo="Tres montones", sub="Los hombres de Griffin", largo=70),
           dict(tipo="zona", t=F(d), texto="EL MOJAVE"), dict(tipo="marcador", ancla="unica", t0=tCam_ + .3, t1=F(e_) - .05, titulo="Crimson Caravan", sub="La única que queda", largo=60),
           dict(tipo="zona", t=tCss - .5, texto="PUESTO DEL MOJAVE"), dict(tipo="marcador", ancla="cass", t0=tCss + .15, t1=tMan, titulo="Cass", sub="Rose de Sharon Cassidy", largo=60),
           dict(tipo="contrato", t0=tNom - .1, t1=E(e_) + .1, xy=(1230, 150), titulo="CONTRATO", filas=[(tNom, "SE COMPRA", "EL NOMBRE", 0), (tMan - .4, "EMPRESA", "CARAVANAS CASSIDY", 0), (tHec - .45, "ESTADO", "HECHA CENIZAS", 1)]),
           dict(tipo="zona", t=F(h_) - .2, texto="CRIMSON CARAVAN"), dict(tipo="sella", t0=tMon - .05, t1=g1 - .2, texto="COMPETENCIA: REDUCIDA", xy=(470, 330), tam=74, giro=-4)]
    VENTANAS["T2"] = [[round(V1[0], 2), round(V1[1], 2), "p14_1 la Crimson Caravan por dentro: el patio con brahmanes y Alice en su escritorio (clip real FNV)"], [round(V2[0], 2), round(V2[1], 2), "p14_3 Silver Rush: los Van Graff y sus armas de energía (clip real)"],
                      [round(V3[0], 2), round(V3[1], 2), "p14_4 Alice McLafferty te da el trabajo (clip real)"], [round(V4[0], 2), round(V4[1], 2), "p14_5 comentario de Luis Gael: tarjeta + ED-E en la Divisoria (clip real)"]]
    día, tarde = [40, 32, 30], [-30, 13, 34]
    SOL["T2"] = [[g0, día], [N[0], día], [N[0] + .4, tarde], [N[1], tarde], [N[1] + .4, día]]
    toma("T2", g0, g1, c, cam_, hud, sol=día, focoRango=.16, near=.008, sobreSuelo=.04,
         desenfoque=[[g0, 12], [tDir, 3], [tCas, 6], [tHom, 3], [tQue, 6], [tNom, 3], [tMon, 4], [g1, 12]], anclas=anclas(mc=[*MC, .3]),
         estrella=["«de los hombres solo quedaron tres montones de ceniza» → tres hombres con las manos en alto; un disparo por palabra y cada uno se deshace de pie en su montón → principio 2 (acción que cambia el mundo)",
                   "«Primero ardió… Luego… Luego…» → la cámara salta por el mapa de un sitio real a otro y cada caravana arde al nombrarla, mientras su nombre se quema en el libro → principio 8 (ritmo)",
                   "«A tres montoncitos» → los montones caen uno por palabra sobre su libro y ella aplaude → principio 8 (remate)"])


# ====================================================================== T3 · p13_0..p13_5 · El capitán Curtis (~62 s)
# Camp McCarran en pie sobre el mapa y una fuga: señales rojas que salen de la base hasta el fuerte de César → el coronel Hsu le encarga el espía a Curtis →
# [clip: te manda a interrogar] → ★ medianoche: la torre, UNA ventana que se enciende y la cámara que se mete por ella hasta la radio: es él → [clip: Picus]
# → el monorriel sobre su vía, transparente un segundo: soldados y una bomba en el ducto → [clip: el tren y las barracas] → el baúl que escupe las
# piezas y el bromista que cae → Curtis se señala a sí mismo.
MB, TN, VM = DIO("mccarran_base"), DIO("torre_noche"), DIO("via_monorriel")


def _T3():
    z, a, b, d, e_, f_ = (f"p13_{i}" for i in range(6))
    g0, g1 = F(z) - M, E(f_) + M
    tCap, tCam, tStr, tEsp, tLeg, tTod, tCor, tPon, tCur, tBus = W(z, "capitan"), W(a, "campamento"), W(a, "strip"), W(a, "espia"), W(a, "legion"), W(a, "todo"), W(a, "coronel"), W(a, "pone"), W(a, "curtis"), W(a, "buscarlo")
    tDes, tMed, tAlg, tSub, tTor, tPre, tEnt, tOyes, tVoz, tEs, tPic, tLle = (W(d, "despues"), W(d, "medianoche"), W(d, "alguien"), W(d, "sube"), W(d, "torre"), W(d, "prende"), W(d, "entras"), W(d, "oyes"), W(d, "voz"),
        W(d, "es", 0), W(d, "picus"), W(d, "lleva"))
    tBom, tMon, tSol, tYa, tCul, tBro, tPie, tBau, tMue, tDef = W(e_, "bomba"), W(e_, "monorriel"), W(e_, "soldados"), W(e_, "ya"), W(e_, "culpable"), W(e_, "bromista"), W(e_, "piezas"), W(e_, "baul"), W(e_, "muerto"), W(e_, "defenderse")
    tEnc, tTra, tUni, tRes, tPri = W(f_, "encontrar"), W(f_, "traidor"), W(f_, "unico"), W(f_, "resolvio"), W(f_, "primer")
    UM, FO_ = MB["uv"], L["fortification_hill"]
    V1, V2, V3 = (F(b), F(d) - .15), (tLle - .1, F(e_) - .1), (W(e_, "lleva") - .1, tBro - .9); V0 = (W(a, "base") - .1, W(a, "hay") - .1)      # 28-dic: V0 y el alargue de V3 = ≤ 20 s sin clip real
    A = (g0 + .25, F(b) + .5); N = (F(d) - .3, tLle + .1); B = (F(e_) - .5, V3[0] + .6)
    c = [MAPA()] + ESCENARIO(TN, [N], oculta="dlc03", pintado=True, suave=True, semilla=8, polv="#5b6068") + EN_MAPA(MB, *A, n="mccarran_base", tierra=(UM, 9.2, 8.2), tex="asphaltwasteland01", tam=1.6, tono=(120, 112, 98), semilla=6) \
        + EN_MAPA(VM, *B, n="via_monorriel", tierra=(VM["uv"], 9.5, 3.4), tex="dirtwastes01", tam=1.6, semilla=12, vuelve="la vía del monorriel, que la voz nombra")
    # §R87: detrás de la torre, el Strip encendido a lo lejos (desde McCarran se ve al norte)
    SX = mas(TN["uv"], -3.5, -36)
    c.append(dict(ciudad(dict(DIO("strip_noche"), uv=SX, escala=.0021), "strip_noche", N[0] + .5, N[1] + .1, vuelve="el Strip, a lo lejos detrás de la torre"), op=[[N[0] + .5, 0], [N[0] + .9, 1], [N[1] - .1, 1], [N[1] + .1, 0]], entra="no"))
    for du, dv, h, col, q in ((-3, -9, 9, "#ff5a2a", 60), (6, -5, 12, "#ffe08a", 80), (7, 11, 5, "#bfe8ff", 40)):
        c.append(luzp(mas(SX, du, dv), h, [[N[0] + .7, 0], [N[0] + 1.1, q], [N[1] - .3, q], [N[1], 0]], color=col, dist=26))
    c.append(LLANO(TN, [N], "dirtwastes01", "#e4dac6"))
    # la fuga: de la base salen señales rojas hasta César
    PE, PE0 = pt(MB, -12467, 69500), pt(MB, -12496, 66000)                 # 28-dic: el aviso rojo sale del TECHO de la terminal, el mismo edificio que señala el rótulo
    c.append(nova(tEsp - .05, PE, t1=tLeg - .3, radio=2.0, color=ROJO, cada=.9, intensidad=16, dy=1.1))
    c.append(flecha(PE, mas(FO_, -1.15, .25), tEsp + .35, ROJO, dur=1.3, ancho=.6, arco=6.2, curva=.08, op=[[tEsp + .3, 1], [tTod + .5, 1], [tTod + 1.1, 0]], vuelve="el secreto que se fuga"))      # 28-dic: UNA punta (tres se encimaban en 11.38)
    c.append(actor("cesar", mas(FO_, 0, .9), tLeg - .5, tTod + 1.2, [[tLeg - .5, "quieto"], [tTod - .1, "brazos"]], esc=PL * 1.5, giro=196, entra="sube", ancla="cesar"))
    for i in range(3):                                                     # la ronda de la base cruza el patio mientras los secretos salen
        c.append(actor("rnc_marcha", mas(UM, -3.9, -.9 - .75 * i), g0 + 5.6 + .1 * i, tLeg - .1, [[g0 + 5.6 + .1 * i, "camina"]], esc=PL * .75, camina=[[g0 + 5.6 + .1 * i, *mas(UM, -3.9, -.9 - .75 * i)], [tLeg - .1, *mas(UM, -3.7, 3.4 - .75 * i)]], entra="sube", decorado=i > 0, vuelve="la ronda de la base", posa="marcha en fila", ancla=f"ro{i}"))
    # el coronel le da el encargo al capitán
    PH, PC_ = mas(UM, -1.0, 6.2), mas(UM, 1.35, 6.5)
    c.append(actor("hsu", PH, tCor - .7, A[1], [[tCor - .7, "quieto"], [tCor + .1, "habla"], [tPon, "senala"]], esc=PL * 1.15, giro=[[tCor - .7, 190], [tPon, mira(PH, PC_) - 24]], entra="sube", ancla="hsu"))
    c.append(actor("curtis", PC_, tPon - .15, A[1], [[tPon - .15, "camina"], [tCur + .2, "saluda"], [tBus + .1, "quieto"]], esc=PL * 1.15, camina=[[tPon - .15, *mas(PC_, 2.6, .9)], [tCur + .2, *PC_], [tCur + 1.2, *mas(PC_, -.02, .012)]], ancla="curtis"))
    c.append(luzp(mas(UM, .3, 8.0), 3.0, [[tCor - .6, 0], [tCor, 8], [A[1] - .3, 8], [A[1], 0]], color="#ffe0b0", dist=8))
    # ★ la torre de noche: cz() = coordenadas del juego → mapa; la ventana rota da a la cámara
    t_ = lambda x, y: pt(TN, x, y); yz = lambda zz: alto_dio(TN, zz)
    SU = [t_(-1500, -29050), t_(-2100, -28800), t_(-2560, -28420)]
    c.append(actor("curtis", SU[0], N[0] + .5, tTor + .25, [[N[0] + .5, "camina"]], S=TN, camina=[[N[0] + .5, *SU[0]], [tAlg + .3, *SU[1]], [tTor + .8, *SU[2]]], vuelve="alguien: todavía de espaldas y sin nombre", ancla="alguien"))
    RA, CU = t_(-2445, -28016), t_(-2447, -27948)
    c.append(actor("curtis", CU, tPre - .5, N[1] + .1, [[tPre - .5, "opera"], [tVoz - .1, "habla"]], S=TN, giro=[[tPre - .5, 182], [tEs - .1, 184], [tEs + .35, 193]], dy=round(yz(12146) - suelo(TN, CU), 3), mancha=False, decorado=True, ancla="picus", vuelve="el MISMO capitán, ya con nombre"))
    LV = lambda k: [[tPre - .03, 0], [tPre + .03, k * 1.5], [tPre + .12, k * .3], [tPre + .2, k], [N[1] - .2, k], [N[1] + .2, 0]]
    c.append(luzp(t_(-2410, -27985), round(yz(12345) - suelo(TN, t_(-2410, -27985)), 3), LV(2.6), color="#ffb45e", dist=2.0))
    c.append(luzp(t_(-2460, -28040), round(yz(12262) - suelo(TN, t_(-2460, -28040)), 3), [[tPre, 0], [tPre + .3, .16], [N[1], .16], [N[1] + .2, 0]], color="#a8ffc8", dist=.9))
    c.append(dict(tipo="onda_aire", u=t_(-2478, -27835)[0], v=t_(-2478, -27835)[1], dy=round(yz(12640) - suelo(TN, t_(-2478, -27835)), 3), t0=tPre + .25, t1=tEnt + .1, color=ROJO, radio=1.5, n=3, cada=.8, grosor=.03))
    c.append(luzp(t_(-1700, -28700), 1.3, [[N[0] + .6, 0], [N[0] + 1.1, 1.3], [tTor + 1.0, 1.1], [tTor + 1.8, .5], [N[1], 0]], color="#9fc0ff", dist=5.5))
    # el monorriel: nariz al oeste, sobre su viga; un segundo transparente
    vm = lambda x: pt(VM, x, 89948); yt = round((6014 - 4340) * VM["escala"] * VM["estiraY"], 3); KT = [[B[0] + .3, *vm(-4300)], [B[1] + .1, *vm(-13200)]]
    vel = (13200 - 4300) / (KT[1][0] - KT[0][0]); et = VM["escala"] * 1.43; tr = lambda t, ad=0, y_=0: pt(VM, -4300 - vel * (t - KT[0][0]) - ad, 89948 + y_)
    c.append(cosa("monorriel", KT[0][1:], *[KT[0][0], KT[1][0]], escala=et, nivel=0, frente=0, camina=KT, dy=yt, mancha=False, realceTex=.3, op=[[KT[0][0], 0], [KT[0][0] + .2, 1], [tBom - .3, 1], [tBom - .02, .45], [KT[1][0] - .05, .45], [KT[1][0], 0]], ancla="tren"))
    for i in range(4):
        ad = (330, 520, 800, 980)[i]; ts = tBom - .4; y_ = 45 - 50 * (i % 2)
        c.append(actor("rnc_marcha", tr(KT[0][0], ad), ts, KT[1][0], [[ts, "quieto"]], esc=et * .7, camina=[[ts, *tr(ts, ad, y_)], [KT[1][0], *tr(KT[1][0], ad, y_)]], brillo=.35, dy=round(yt + 30 * et, 3), mancha=False, posa="pasajeros de pie en el vagón, que avanza", decorado=i > 0, vuelve="los soldados que viajan al Strip"))
    c.append(cosa("bomba_ducto", tr(KT[0][0], 660), tBom - .1, KT[1][0], escala=VM["escala"] * 3.4, giro=0, frente=90, camina=[[tBom - .1, *tr(tBom - .1, 660, -110)], [KT[1][0], *tr(KT[1][0], 660, -110)]], dy=round(yt + 34 * et, 3), mancha=False, realceTex=.7, brillo=.5, ancla="bomba"))
    for i in range(5):
        tb = tBom + .55 * i
        if tb < KT[1][0] - .1: c.append(luzp(tr(tb + .1, 660, -230), round(yt + 120 * et, 3), [[tb, 0], [tb + .06, 2.4], [tb + .3, 0]], color="#ff2a1a", dist=1.1))
    # el baúl y el bromista
    XB = mas(UM, 1.6, 3.2)
    c += LOSA(ovalo(XB, .075, .048, 40), [(V3[1] - .4, F(f_) - .1)], elev=.35, grosor=.25, brilloAncho=.16)
    TB = (V3[1] - .15, F(f_) + .35)
    c.append(cosa("litera_rnc", mas(XB, -2.9, -1.0), *TB, escala=PL * 1.3, giro=62, entra="cae", dy=.35, sombraSuelo=.35, mancha=2.6, realceTex=.3))
    tAb = tPie - .1                                                       # 28-dic: la tapa se abre y de ahí salen las piezas
    c.append(cosa("baul", mas(XB, 1.1, .5), TB[0] + .1, tAb, escala=PL * 2.0, giro=108, entra="cae", dy=.35, sombraSuelo=.35, mancha=1.9, realceTex=.3, op=[[TB[0] + .1, 0], [TB[0] + .3, 1], [tAb, 1]]))
    c.append(cosa("baul_abierto", mas(XB, 1.1, .5), tAb, TB[1], escala=PL * 2.0, giro=108, dy=.35, sombraSuelo=.35, mancha=1.9, realceTex=.3, op=[[tAb, 1], [TB[1] - .3, 1], [TB[1], 0]], ancla="baul", vuelve="el MISMO baúl, ya abierto"))
    c.append(actor("crenshaw", mas(XB, -.9, .9), TB[0] + .05, TB[1], [[TB[0] + .05, "quieto"], [tBro + .1, "rie"], [tMue - .05, "desploma", 1, False]], esc=PL * 1.3, giro=[[TB[0], 168], [tMue, 192]], dy=.35, sombraSuelo=.35, entra="sube", ancla="crenshaw", oculta="HelmGlasses"))
    for i, (n, w_, du, dv) in enumerate((("c4", 1.0, 2.2, 1.7), ("detonador", 1.0, 3.0, .8), ("bomba_tiempo", 1.3, 1.2, 2.3))):
        t0 = tPie - .05 + .32 * i; P0, P1 = mas(XB, 1.1, .5), mas(XB, du, dv)
        c.append(cosa(n, P0, t0, TB[1], ancho=w_, frente=30 * i, camina=[[t0, *P0], [t0 + .5, *P1]], dy=[[t0, .5], [t0 + .25, 2.9], [t0 + .5, .35]], tumba=[[t0, 0], [t0 + .5, 360]], mancha=.9, sombraSuelo=.35, realceTex=.6, posa="la pieza que cayó del baúl", ancla=f"pz{i}"))
    c.append(polvo(tBau - .1, .8, punto=mas(XB, 1.1, .5), radio=.6, n=20, tam=.4, vel=.6, sube=.4, color="#9c8d72", op=.5, semilla=55))
    c.append(luzp(mas(XB, .3, 2.6), 3.0, [[TB[0], 0], [TB[0] + .4, 8], [TB[1] - .3, 7], [TB[1], 0]], color="#ffe0b0", dist=8))
    # «el único caso que resolvió»: el capitán se encuentra a sí mismo
    ZF = mas(UM, 0, 1.2)
    c.append(actor("curtis", mas(ZF, 0, .3), F(f_) + .2, g1, [[F(f_) + .2, "camina"], [tEnc + .35, "senala"], [tTra + .25, "brazos"], [tRes - .1, "yo"]], esc=PL * 1.45, camina=[[F(f_) + .2, *mas(ZF, -3.4, -.9)], [tEnc + .35, *mas(ZF, 0, .3)], [tEnc + 1.6, *mas(ZF, .012, .33)]], vuelve="el MISMO capitán", ancla="cur_f"))
    for i in range(4):                                                     # las pistas dan la vuelta por el mapa y vuelven a él
        t0 = tEnc - .1 + .33 * i; an = (2.72, 3.95, 5.47, .42)[i]; Q_ = mas(ZF, 7.2 * math.cos(an), 4.6 * math.sin(an) + 1)
        c.append(ruta([mas(ZF, 1.1 * math.cos(an), .3 + .9 * math.sin(an)), mas(ZF, 4.2 * math.cos(an + .16), 2.8 * math.sin(an + .16) + .7), Q_], t0, .7, color="#8dffa0", ancho=.26, op=[[t0, 1], [tUni + .6, 1], [tUni + 1.0, 0]], decorado=i > 0, vuelve="otra pista que sale…"))
        c.append(flecha(Q_, mas(ZF, .8 * math.cos(an), .62 * math.sin(an) + .33), tUni - .15 + .2 * i, ROJO, dur=.7, ancho=.4, arco=1.9, curva=.25, op=[[tUni - .15, 1], [g1, 1]], decorado=i > 0, vuelve="… y que regresa a él"))
    c.append(luzp(mas(ZF, .5, 2.4), 3.0, [[F(f_) + .1, 0], [F(f_) + .7, 8], [g1, 7]], color="#ffe0b0", dist=8))
    c.append(cielo([A], arriba="#33506a", abajo="#d8c08c", niebla="#8e8262", dens=.010)); c.append(cielo([N], arriba="#050a16", abajo="#22384e", niebla="#111a26", dens=.022, nube=("#34506c", 0.5), sierra=("#0a121c", "#142234"))); c.append(cielo([B], arriba="#0a1224", abajo="#3a4a5e", niebla="#1a2430", dens=.012))
    for x in c:
        if x.get("tipo") == "modelo" and x.get("op"): x["op"] = [[t, .998 if v == 1 else v] for t, v in x["op"]]
    VT = t_(-2447, -27990); PT = t_(-2470, -28350); R1 = lambda t: tr(t, 600)
    cam_ = [cam(g0, UM[0], UM[1] - .02, 40, 64, 0), cam(tCap + .2, UM[0], UM[1] + .01, 24, 50, -4), cs(tCam + .3, mas(UM, 0, .6), 17, 36, -9, .4), cs(tStr, mas(UM, -.6, -.2), 13.5, 31, 5, .5), cs(tEsp + .3, mas(PE0, .2, -1.0), 13.0, 34, 10, .8),
            cam(tLeg - .1, .70, .375, 40, 52, 3), cs(tTod - .2, mas(FO_, -.5, .6), 8.6, 32, 6, .8), cs(tTod + .5, mas(FO_, -.7, .6), 7.4, 30, 8, .85),
            cs(tCor + .1, mas(UM, .0, 5.7), 13, 36, -6, .9), cs(tPon + .3, mas(UM, .1, 6.2), 6.6, 29, -10, .95), cs(max(tBus + .2, tPon + .7), mas(UM, .25, 6.3), 5.6, 27, -5, .95), cs(max(V1[0] - .05, tBus + .6), mas(UM, .3, 6.3), 5.4, 27, -3, .95),
            cs(V1[0] + .9, UM, 13, 44, 0, .4), cs(N[0] - .2, UM, 25, 48, 0, .2),
            cs(tDes + .55, t_(-1900, -28300), 13, 27, 10, 2.2), cs(tMed + .3, SU[1], 2.6, 12, 22, .42), cs(tAlg + .5, mas(SU[1], -.3, -.25), 1.75, 9, 26, .34), cy(tTor + .1, PT, yz(11100), 9.0, 7, 14, 36), cy(tPre + .1, VT, yz(12290), 7.0, 10, 8, 34),
            cy(tEnt + .3, VT, yz(12270), 3.3, 17, 3, 33), cy(tOyes, mas(VT, .0, -.10), yz(12232), 1.55, 17, 0, 33), cy(tEs - .1, CU, yz(12236), .95, 10, -3, 34), cy(tEs + .5, CU, yz(12250), .64, 3, -4, 27), cy(tPic + .4, CU, yz(12252), .60, 3, 3, 25), cy(N[1] - .05, VT, yz(12290), 3.8, 24, 5, 34),
            cs(V2[0] + 1.6, UM, 26, 52, 0, .3), cs(V2[1] - .1, vm(-6200), 11, 34, -10, 1.8), cy(tBom - .2, R1(tBom - .2), yt + .13, 4.6, 27, -24, 34), cy(tMon - .1, R1(tMon - .1), yt + .12, 3.5, 26, -18, 34), cy(V3[0] - .1, R1(V3[0] - .1), yt + .12, 3.2, 26, -13, 34), cy(V3[0] + .35, R1(V3[0] + .35), yt + .12, 3.2, 26, -10, 34), cs(V3[0] + 1.5, vm(-11500), 9, 40, -6, 1.5),
            cs(V3[1] - .5, XB, 15, 46, 0, .5), cs(tBro + .1, mas(XB, -.4, .5), 9.4, 31, -8, 1.0), cs(tPie + .4, mas(XB, .35, .9), 7.2, 29, 3, .9), cs(tBau + .4, mas(XB, .45, .9), 7.2, 28, 8, .9), cs(tMue + .3, mas(XB, .2, .8), 8.2, 33, 2, .7), cs(tDef, mas(XB, .2, .7), 9.6, 38, -4, .6),
            cs(F(f_) + .6, mas(ZF, -.6, 0), 11.5, 38, -4, .8), cs(tTra, ZF, 10.5, 38, 2, .7), cs(tUni + .4, ZF, 7.4, 31, 6, .95), cs(tRes + .3, mas(ZF, 0, .2), 6.6, 28, 3, 1.15), cs(E(f_), mas(ZF, 0, .2), 6.2, 28, -2, 1.15), cam(g1, UM[0], UM[1] + .01, 12, 44, 0)]
    hud = [dict(tipo="zona", t=g0, texto="CAMPAMENTO McCARRAN"), dict(tipo="anio", t=g0, valor=2281),
           dict(tipo="marcador", ancla="base", t0=tCam + .1, t1=tEsp + .1, titulo="Campamento McCarran", sub="Base de la RNC", largo=70), dict(tipo="marcador", ancla="base", t0=tEsp + .15, t1=tLeg - .3, titulo="Un espía", sub="Aquí adentro", largo=70, color="#ff5a48"),
           dict(tipo="marcador", ancla="cesar", t0=tLeg + .1, t1=tTod + 1.0, titulo="La Legión", sub="Se entera de todo", largo=20, color="#ff5a48"),
           dict(tipo="marcador", ancla="hsu", t0=tCor + .1, t1=tBus, titulo="Coronel Hsu", largo=55), dict(tipo="marcador", ancla="curtis", t0=tCur + .25, t1=F(b) - .1, titulo="Capitán Curtis", sub="Le toca buscar al espía", largo=55),
           dict(tipo="zona", t=F(d) - .2, texto="TORRE DE CONTROL"), dict(tipo="reloj", t0=F(d) - .1, t1=tTor + .5, xy=(1490, 130), de=1438, a=1495, llega=tMed + .7),
           dict(tipo="marcador", ancla="ventana", t0=tPre + .3, t1=tEnt + .1, titulo="Radio encendida", sub="La torre, 00:55", largo=70, color="#ffcf6a"),
           dict(tipo="expediente", t0=tOyes + .1, t1=N[1] + .1, xy=(1330, 130), junta=tEs + .1, nombre=(tPic - .05, "PICUS")),
           dict(tipo="zona", t=F(e_) - .2, texto="MONORRIEL AL STRIP"), dict(tipo="marcador", ancla="bomba", t0=tBom - .05, t1=V3[0] + .1, titulo="Bomba en el ducto", sub="Tren lleno de soldados", largo=70, color="#ff5a48"),
           dict(tipo="zona", t=V3[1] - .3, texto="BARRACAS DE McCARRAN"), dict(tipo="marcador", ancla="crenshaw", t0=tBro - .05, t1=tMue - .1, titulo="Soldado Crenshaw", sub="El bromista", largo=12, sube=-50), dict(tipo="marcador", ancla="baul", t0=tBau - .05, t1=tMue + .4, titulo="Su baúl", sub="Piezas plantadas", largo=60, color="#ff5a48"),
           dict(tipo="sella", t0=tDef - .05, t1=F(f_) + .15, texto="CULPABLE IDEAL", xy=(960, 200), tam=78, giro=-4),
           dict(tipo="zona", t=F(f_) + .1, texto="CAMPAMENTO McCARRAN"), dict(tipo="sella", t0=tPri + .1, t1=g1 - .15, texto="CASO RESUELTO", xy=(1400, 250), tam=88, giro=-6, color="#8dffa0")]
    VENTANAS["T3"] = [[round(V0[0], 2), round(V0[1], 2), "p13_1 el Campamento McCarran por fuera, la terminal y las tiendas de la RNC (clip real FNV)"], [round(V1[0], 2), round(V1[1], 2), "p13_2 el capitán Curtis en su oficina y los interrogatorios en McCarran (clip real FNV, «I Put a Spell on You»)"], [round(V2[0], 2), round(V2[1], 2), "p13_3 Curtis/Picus: su diálogo cuando lo confrontas o con uniforme de la Legión (clip real)"],
                      [round(V3[0], 2), round(V3[1], 2), "p13_4 viaje en el monorriel de McCarran al Strip y, si alcanza, las barracas (clip real)"]]
    día, noche = [38, 34, 34], [-30, 36, 26]
    SOL["T3"] = [[g0, día], [N[0], día], [N[0] + .5, noche], [B[1], noche], [B[1] + .6, día]]
    nx = lambda n_, v_: [[g0, v_], [N[0] + .1, v_], [N[0] + .8, n_], [N[1] - .1, n_], [N[1] + .5, v_]]
    PRO_TOMA["T3"] = dict(color=dict(exposicion=nx(.80, 1.2), sat=nx(.82, 1.0), sombras="#dfe8f2"), niebla=dict(rayos=nx(.05, .25)))
    toma("T3", g0, g1, c, cam_, hud, sol=día, focoRango=.16, near=.008, sobreSuelo=.04,
         desenfoque=[[g0, 12], [tCam, 6], [tPon, 4], [tMed, 4], [tEnt, 4], [tEs, 3], [tMon, 5], [tBau, 4], [tRes, 4], [g1, 12]], anclas=anclas(base=[*UM, 1.3], ventana=[*VT, round(yz(12600) - suelo(TN, VT), 3)]),
         estrella=["«prende la radio… oyes la voz. Es él» → en la torre a oscuras se enciende UNA ventana y la cámara vuela hasta meterse por el vidrio roto, a un palmo de la cara de Curtis → principio 6 (la cámara cuenta)",
                   "«una bomba en el monorriel que lleva soldados» → el tren se vuelve transparente en marcha y se ven los pasajeros y la bomba que parpadea en el ducto → principio 4 (ver por dentro)",
                   "«piezas de bomba escondidas en su baúl. Muerto» → el baúl escupe las piezas y el bromista, que se reía, se desploma → principio 2 (acción que cambia el mundo)"])


# ====================================================================== T4 · p12_0..p12_5 · Nero (~61 s)
# El Strip entero en pie sobre el mapa, de noche, y Gomorra encendida → [clip: Gomorra] → el hilo rojo que llega desde McCarran → la puerta real de Gomorra:
# Nero, sus Omertas y las monedas de César que le caen a los pies mes tras mes → los demás casinos se apagan uno por uno → [clip: Clanden] → ★ el gas de
# cloro, a ras del suelo, avanza por la avenida de casino en casino; y la cámara gira al Ultra-Luxe, de donde salió → [clip: Nero] → la mentira, y los dos
# socios que se apuntan.
ST, GO = DIO("strip_noche"), DIO("gomorra_puerta")
GO["uv"] = [q + a - b for q, a, b in zip(GO["uv"], pt(ST, -1900, 7000), pt(GO, -1750, 6620))]          # la puerta a escala real sale justo de la Gomorra de la maqueta: la cámara solo baja


def _T4():
    z, a, b, d, e_, f_ = (f"p12_{i}" for i in range(6))
    g0, g1 = F(z) - M, E(f_) + M
    tNer, tJef, tGom, tStr, tGo2 = W(z, "nero"), W(z, "jefe"), W(z, "gomorra"), W(a, "strip"), W(a, "gomorra")
    tDir, tOme, tCes, tMes, tPag, tTra, tBat, tPre, tMat, tGen, tDem = W(b, "dirige"), W(b, "omertas"), W(b, "cesar"), W(b, "meses"), W(b, "pagandole"), W(b, "trato"), W(b, "batalla"), W(b, "presa"), W(b, "mata"), W(b, "gente"), W(b, "demas")
    tAlg, tNe2, tMuc, tAre, tTie, tSolu, tGas, tClo, tClo2, tSal_, tCom = W(d, "algo"), W(d, "necesitan", 1), W(d, "mucha"), W(d, "area"), W(d, "tiempo"), W(d, "solucion"), W(d, "gas"), W(d, "cloro"), W(d, "cloro", 1), W(d, "salio"), W(d, "competencia")
    tMen, tDil, tSoc, tMan, tMtl, tPid, tPru, tDic, tSab, tLle = W(e_, "mentira"), W(e_, "dile"), W(e_, "socio"), W(e_, "mando"), W(e_, "matarlo"), W(e_, "pide"), W(e_, "pruebas"), W(e_, "dice"), W(e_, "sabia"), W(e_, "llegar")
    tEra, tBie = W(f_, "eran"), W(f_, "bien")
    US = ST["uv"]; s_ = lambda x, y: pt(ST, x, y); o = lambda x, y: pt(GO, x, y)
    V1, V2, V3 = (F(a), tStr - .15), (F(d), tNe2 - .1), (F(e_), tMen - .1)
    S1 = (g0 + .25, F(b) + .3); G1 = (F(b) - .5, tTra + .15); S2 = (tTra - .25, V2[0] + .5); N = (V2[1] - .35, F(e_) + .15); G2 = (V3[1] - .5, g1)
    TS = (s_(-700, 2900), 9.8, 9.0); TG = (o(-1100, 6900), 9.0, 7.6)
    c = [MAPA()] + ESCENARIO(ST, [N], pintado=True, suave=True, oculta="gtstorecorner", semilla=8, polv="#6b665c", vuelve="el Strip, ahora con el gas") + EN_MAPA(ST, *S1, n="strip_noche", oculta="gtstorecorner", tierra=TS, tex="asphaltwasteland01", tam=1.5, tono=(98, 92, 82), semilla=4) \
        + EN_MAPA(ST, *S2, n="strip_noche", oculta="gtstorecorner", tierra=TS, tex="asphaltwasteland01", tam=1.5, tono=(98, 92, 82), semilla=5, vuelve="el Strip, para ver los OTROS casinos") + EN_MAPA(GO, *G1, n="gomorra_puerta_abierto", oculta="gomorrahlights", tierra=TG, tex="asphaltwasteland01", tam=1.8, tono=(98, 92, 82), semilla=7) \
        + EN_MAPA(GO, *G2, n="gomorra_puerta_abierto", oculta="gomorrahlights", tierra=TG, tex="asphaltwasteland01", tam=1.8, tono=(98, 92, 82), semilla=9, vuelve="la MISMA puerta, el día de la mentira")
    GOM, TOP, ULT, L38 = s_(-1900, 7000), s_(-1439, 4300), s_(2900, -2300), s_(2300, 5600)
    ATO, AUL, A38 = s_(-3820, 1500), s_(2450, -1750), s_(3000, 5900)      # 28-dic: los RÓTULOS van sobre el edificio (TOP es solo el letrero luminoso, que está junto a Gomorra)
    # las luces de los casinos: se encienden con el sitio; en «los demás casinos» se apagan una por una
    c.append(luzp(mas(GOM, .4, .5), 1.6, [[S1[0] + .5, 0], [S1[0] + 1.1, 8], [S1[1] - .3, 8], [S1[1], 0]], color="#ff5a2a", dist=4.5))
    for k, (P_, col) in enumerate(((TOP, "#7fd8ff"), (L38, "#ffe08a"), (ULT, "#ffffff"))):
        tA = tGen - .15 + .55 * k
        c.append(luzp(mas(P_, 0, .5), 1.5, [[S1[0] + .5, 0], [S1[0] + 1.2, 6], [S1[1] - .3, 6], [S1[1], 0], [S2[0] + .4, 0], [S2[0] + .9, 7], [tA, 7], [tA + .05, 1], [tA + .12, 6], [tA + .2, 0]], color=col, dist=4.5))
    c.append(luzp(mas(GOM, .4, .5), 1.6, [[S2[0] + .4, 0], [S2[0] + 1.0, 8], [S2[1] - .3, 9], [S2[1], 0]], color="#ff5a2a", dist=4.5))
    for P_, col, k in ((mas(GOM, .4, .5), "#ff3a1e", 26), (mas(TOP, 0, .5), "#7fd8ff", 22), (mas(L38, 0, .5), "#ffd27a", 30), (mas(ULT, 0, .5), "#fff2d8", 20)):      # de noche los casinos SÍ están prendidos
        c.append(luzp(P_, 1.5, [[N[0] + .3, 0], [N[0] + .8, k], [N[1] - .3, k], [N[1], 0]], color=col, dist=6))
    # el hilo del espía: de McCarran a Gomorra
    MC_ = L["camp_mccarran"]
    c.append(ruta([MC_, [.4975, .318], [.4935, .292], mas(GOM, .5, 2.2), mas(GOM, .3, .8)], V1[1] - .7, 1.2, color=ROJO, ancho=.12, op=[[V1[1] - .7, 1], [tGo2 - .15, 1], [tGo2 + .25, 0]]))
    c.append(luzp(mas(GOM, .4, .9), 1.4, [[tGo2 - .1, 0], [tGo2 + .1, 14], [tGo2 + .5, 4], [tGo2 + .8, 12], [F(b), 5], [F(b) + .2, 0]], color="#ff2a1a", dist=5))
    # la batalla por la presa, allá lejos: el día acordado
    HD = L["hoover_dam"]
    dx_, dy_ = (GOM[0] - HD[0]), (GOM[1] - HD[1]); k_ = 3.3 / (dx_ ** 2 + dy_ ** 2) ** .5 / 100      # 28-dic: la punta cae al pie de la presa, no encima
    c.append(flecha([round(HD[0] + dx_ * k_, 5), round(HD[1] + dy_ * k_, 5)], mas(GOM, .4, .4), tPre - .1, NARANJA, dur=1.0, ancho=.5, arco=7, curva=.08, op=[[tPre - .1, 1], [tGen + .3, 1], [tGen + .8, 0]]))
    PQ = DIO("presa_hoover"); PQ = dict(PQ, escala=PQ["escala"] * .62)
    c += EN_MAPA(PQ, tTra - .15, tGen + .5, n="presa_hoover", vuelve="la presa, el día de la batalla", oculta="awning|securitycheckpoint|lowermachine|lowerpipes|lowertruss|electricity|lownowires|towerbroken02", nivel=-2343, tierra=(mas(PQ["uv"], 0, .2), 3.9, 2.8), tex="scrubwastes01", tam=1.4, semilla=6)
    pq = lambda x, z: mas(PQ["uv"], x * PQ["escala"], z * PQ["escala"]); hq = lambda y: round((y + 2343) * PQ["escala"], 3)
    c.append(dict(tipo="tierra_s15", u=pq(0, 2300)[0], v=pq(0, 2300)[1], rx=3.0, ry=.75, tex=globals()["R"] + "/atlas/texturas/scrubwastes01.png", tam=1.4, tono="#0c0a08", brillo=.4, semilla=9, t0=round(tTra, 3), op=[[tTra, 0], [tTra + .4, .85], [tGen, .85], [tGen + .3, 0]], decorado=True, vuelve="la sombra de la casa de máquinas"))
    for k, (x, y, z, al) in enumerate(((2700, 4350, -2950, 1.25), (-2900, 4350, -2950, .95), (900, -150, 1900, .85))):      # 28-dic: el estallido se VE: fuego, humo y chispas sobre la corona y la casa de máquinas
        tf = tBat - .05 + .28 * k; Q_ = pq(x, z)
        c.append(dict(tipo="hoguera_s15", puntos=[[*Q_, hq(y), al, al * .8], [*mas(Q_, .22, .05), hq(y), al * .7, al * .55]], humo=7, chispas=14, semilla=61 + k, op=[[tf - .02, 0], [tf + .06, 1], [tGen + .2, .8], [tGen + .5, 0]], decorado=k > 0, vuelve="otro impacto en la presa"))
        c.append(luzp(mas(Q_, 0, .3), hq(y) + .5, [[tf - .02, 0], [tf + .05, 20], [tf + .3, 3], [tGen + .2, 2.5], [tGen + .5, 0]], color="#ff8a3a", dist=3.2))
    c.append(dict(tipo="humo_columna", puntos=[[*pq(2700, -2950), .85, hq(4350) + .5], [*pq(-2900, -2950), .75, hq(4350) + .4]], alto=3.6, capas=16, chispas=6, viento=[.3, -.2], color="#8d8178", brasa=False, opMax=.62, semilla=97, op=[[tBat - .05, 0], [tBat + .3, 1], [tGen + .2, .9], [tGen + .5, 0]]))
    for i in range(7):                                                     # la batalla: fogonazos sobre la corona
        tf = tBat - .15 + .19 * i; c.append(luzp(mas(PQ["uv"], -1.9 + .63 * ((i * 3) % 7), .5 - .5 * (i % 2)), 1.9, [[tf, 0], [tf + .04, 22], [tf + .22, 0]], color=("#ffb060", "#ff6a3a")[i % 2], dist=3.6))
    # Nero y sus Omertas en la puerta; César paga
    PN, P1, P2 = o(-1750, 6620), o(-1852, 6525), o(-1838, 6622); zt = .012
    c.append(actor("nero", PN, G1[0] + .5, G1[1], [[G1[0] + .5, "quieto"], [tDir - .05, "brazos"], [tCes, "habla"], [tPag, "senala"]], S=GO, giro=[[G1[0] + .5, 212], [tCes, 204]], dy=zt, ancla="nero"))
    for i, (P_, gi) in enumerate(((P1, 222), (P2, 206))):
        c.append(actor("omerta", P_, tOme - .55 + .15 * i, G1[1] + .3, [[tOme - .55 + .15 * i, "camina"], [tOme + .35 + .15 * i, "brazos" if i else "quieto"]], S=GO, camina=[[tOme - .55 + .15 * i, *mas(P_, (-.12, -.42)[i], (.5, .10)[i])], [tOme + .35 + .15 * i, *P_], [G1[1], *mas(P_, .004, .006)]], dy=zt, decorado=i > 0, ancla=f"om{i}", **({} if i else dict(oculta="SuitHat"))))      # sin sombrero: con la cabeza baja el ala se lo comía contra la puerta oscura y parecía DECAPITADO (17.3)
    PM = mas(PN, .30, .36); nt = 14; paso = max(.12, (tTra - .5 - tCes) / nt)
    for i in range(nt):
        t0 = tCes - .1 + paso * i; an = i * 2.4; r_ = .05 + .012 * i
        Pf = mas(PM, r_ * math.cos(an), r_ * math.sin(an) * .8)
        c.append(cosa("aureo" if i % 3 == 0 else "denario", mas(PM, 1.5, .35), t0, G1[1], ancho=.115, frente=0, camina=[[t0, *mas(PM, 1.3, .1)], [t0 + .42, *Pf]], dy=[[t0, .75], [t0 + .2, .85], [t0 + .42, .014 + .008 * (i // 4)]], tumba=[[t0, 0], [t0 + .42, 540]], mancha=False, realceTex=.6, brillo=.12, posa="moneda ya en el montón", decorado=i > 0, vuelve="otra paga de César"))
    c.append(luzp(mas(PN, .5, .8), .9, [[G1[0] + .4, 0], [G1[0] + 1.0, 2.2], [G1[1] - .2, 2.2], [G1[1], 0]], color="#ffb070", dist=3.0))
    # ★ el cloro por la avenida
    AV = [[-1900, 6500], [-1500, 5600], [-900, 4300], [-700, 2600]]
    R = lambda *q: [s_(*p) for p in q]
    c.append(dict(tipo="cloro_mal", color="#eef27a", color2="#6e7a1c", tam=.95, alto=.85, densidad=.2, semilla=21, op=[[N[0], 1], [N[1] - .3, 1], [N[1] + .2, 0]],
                  disparos=[dict(ruta=R(*AV), t0=tGas - .1, t1=tClo + 1.1, ancho=.62, n=150), dict(ruta=R([-900, 4300], [-1500, 4200], [-2100, 3500]), t0=tClo + .35, t1=tClo + 1.5, ancho=.45, n=60),
                            dict(ruta=R([-1500, 5600], [200, 5400], [1700, 5300]), t0=tClo + .1, t1=tClo + 1.5, ancho=.5, n=90), dict(ruta=R([-700, 2600], [300, 900], [1700, -900]), t0=tClo + .9, t1=tSal_ + .3, ancho=.55, n=100)]))
    c.append(luzp(s_(-1100, 4900), 1.0, [[tGas - .1, 0], [tClo + .4, 4], [N[1] - .3, 3], [N[1], 0]], color="#d8e050", dist=6))
    HU = [(-700, 3950, 0), (650, 3800, math.pi), (-650, 2700, 0), (150, 3300, math.pi), (-400, 2250, 0), (200, 2900, math.pi / 2)]      # 28-dic: caminos medidos contra el sitio (75 u libres), nadie cruza el portón
    for i, (x, y, r_) in enumerate(HU):
        t0 = N[0] + .7 + .08 * i; tc = (tClo + .1, tClo + .45, tGas + .45, tClo + 1.0, tClo + .8, tClo + 1.1)[i]; P_ = s_(x, y); dd = (math.cos(r_), math.sin(r_))
        c.append(actor("huesped", P_, t0, N[1] + .1, [[t0, "quieto"], [tNe2 + .5 + .1 * i, "camina"], [tc, "tose"], [tc + .75, "desploma", 1, False]], esc=.0027, camina=[[t0, *P_], [tNe2 + .5 + .1 * i, *mas(P_, .004 * dd[0], .004 * dd[1])], [tc, *mas(P_, .5 * dd[0], .4 * dd[1])], [N[1], *mas(P_, .502 * dd[0], .402 * dd[1])]], decorado=i > 0, vuelve="otro cliente del Strip", ancla=f"hu{i}"))
    # … y salió del Ultra-Luxe: el tanque sale de su puerta y rueda hasta Gomorra
    c.append(cosa("tanque_cloro", s_(1350, -900), tClo2 - .25, N[1] + .1, alto=.85, giro=20, entra="sube", mancha=1.0, realceTex=.4, ancla="tanque"))
    c.append(cosa("tanque_cloro", s_(1750, -500), tSal_ - .1, N[1] + .1, alto=.75, giro=110, entra="sube", mancha=.9, realceTex=.4, vuelve="el segundo tanque", decorado=True))
    c.append(luzp(s_(2200, -900), 1.3, [[tClo2 - .3, 0], [tClo2, 5], [N[1] - .2, 5], [N[1], 0]], color="#fff0c8", dist=5))
    tNE = tEra - 2.6                                                      # 28-dic: entra cuando la cámara ya lo va a ver entero, no cortado en la orilla
    # la mentira: Big Sal se entera y Nero no la ve venir
    QS, QN, QC = o(-1745, 6630), o(-1915, 6488), o(-1590, 6780)
    c.append(actor("sal", QS, G2[0] + .5, g1, [[G2[0] + .5, "quieto"], [tDil + .3, "escucha"], [tPid - .1, "asiente"], [tDic, "habla"], [tEra - .35, "apunta"]], S=GO, giro=[[G2[0] + .5, 210], [tDil + .2, mira(QS, QC) - 25], [tDic - .1, 200], [tEra - 1.15, 200], [tEra - .15, tiro("sal", QS, QN, 1)[0]]], dy=zt, ancla="sal"))
    c.append(actor("courier", QC, G2[0] + .55, tDic + 1.3, [[G2[0] + .55, "camina"], [tDil, "explica"], [tMan - .1, "explica2"], [tPid, "quieto"], [tDic - .2, "camina"]], S=GO, camina=[[G2[0] + .55, *mas(QC, .75, .10)], [tDil, *QC], [tDil + .6, *mas(QC, -.005, .004)], [tDic - .2, *mas(QC, -.006, .005)], [tDic + 1.3, *mas(QC, 1.5, .35)]], dy=zt, ancla="courier"))
    c.append(actor("nero", QN, tNE, g1, [[tNE, "camina"], [tNE + 1.3, "niega"], [tEra - .1, "apunta"]], S=GO, camina=[[tNE, *mas(QN, -.55, .62)], [tNE + 1.3, *QN], [tEra - .6, *mas(QN, .004, .003)], [tEra - .15, *mas(QN, .010, mira(QN, QS) * 0 + (QS[1] - QN[1]) / (QS[0] - QN[0]) * .006 + .003)]], dy=zt, ancla="nero_b"))
    c.append(luzp(mas(QS, -.2, .8), .9, [[G2[0] + .4, 0], [G2[0] + 1.0, 2.0], [g1, 2.0]], color="#ffe2c4", dist=3.0))
    for P_, tf, dx in ((QS, tBie + .28, -.2), (QN, tBie + .36, .2)):        # los dos disparan a la vez: solo el fogonazo
        c.append(luzp(mas(P_, dx, .05), .4, [[tf - .01, 0], [tf + .02, 6], [tf + .12, 0]], color="#ffd890", dist=1.8))
    c.append(cielo([S1, G1, S2], arriba="#0a1226", abajo="#5a3a3a", niebla="#2a2430", dens=.010)); c.append(cielo([N], arriba="#0a1226", abajo="#33405a", niebla="#141a28", dens=.026, nube=("#46567a", 0.5), sierra=("#0a0e18", "#161e30"))); c.append(cielo([G2], arriba="#0a1226", abajo="#5a3a3a", niebla="#2a2430", dens=.010))
    for x in c:
        if x.get("tipo") == "modelo" and x.get("op"): x["op"] = [[t, .998 if v == 1 else v] for t, v in x["op"]]
    MS = [(QS[0] + QN[0]) / 2, (QS[1] + QN[1]) / 2]
    cam_ = [cam(g0, US[0], US[1] - .01, 40, 62, 0), cs(tNer + .1, US, 19, 38, 6, .8), cs(tGom + .1, mas(GOM, .4, .6), 7.2, 26, -8, 1.3), cs(V1[0] + .6, mas(GOM, .5, .8), 7.8, 28, -4, 1.2), cs(tStr - .2, [.4935, .290], 15, 42, 4, .4), cs(tGo2 + .1, mas(GOM, .4, .8), 7.0, 28, 8, 1.2),
            cs(G1[0] + .3, PN, 5.2, 34, 22, .4), cs(tDir + .3, PN, 1.6, 26, 28, .32), cs(tOme + .5, mas(PN, 0, .02), 1.8, 27, 34, .34), cs(tCes + .4, mas(PN, .14, .10), 1.7, 27, 26, .19), cs(tPag + .1, mas(PN, .18, .16), 1.65, 28, 20, .12), cs(tTra - .2, mas(PN, .1, .1), 2.4, 29, 20, .32),
            cam(tTra + .45, .56, .30, 24, 50, 10), cam(tBat - .1, .789, .484, 15, 42, 4), cs(tPre + .35, [.792, .486], 11, 38, 0, .4), cs(tMat + .35, s_(200, 3600), 12.5, 36, -8, .8), cs(tGen + .8, s_(300, 1500), 15.5, 38, 0, .8), cs(E(b) + .1, s_(300, 1500), 15.2, 38, 3, .7),
            cs(V2[1] - .4, s_(-300, 3600), 13, 38, -10, .6), cs(tMuc + .2, s_(-500, 3900), 7.4, 20, -14, .6), cs(tAre + .2, s_(-500, 4000), 6.6, 17, -6, .6), cs(tSolu, s_(-900, 5200), 5.4, 14, 2, .6), cs(tGas + .3, s_(-1000, 5200), 5.0, 13, 8, .55), cs(tClo + .8, s_(-500, 4000), 6.2, 17, 14, .5),
            cs(tClo2 + .1, s_(1500, -500), 5.6, 22, -22, .5), cs(tSal_ + .4, s_(1500, -300), 5.0, 20, -26, .5), cs(tCom + .4, s_(800, 900), 9.5, 28, -14, .6),
            cs(V3[1] - .4, o(-1600, 6500), 6, 36, 14, .4), cs(tDil, mas(QS, .28, -.12), 1.8, 26, 26, .34), cs(tSoc + .2, mas(QS, .25, -.1), 1.55, 26, 28, .34), cs(tMan + .3, mas(QS, .05, .02), 2.1, 27, 32, .26), cs(tPid + .2, mas(QS, -.02, .03), 1.75, 26, 32, .34), cs(tSab + .2, mas(QS, -.05, .03), 1.5, 26, 33, .38),
            cs(tEra - .4, MS, 1.95, 27, 32, .32), cs(tBie, MS, 1.75, 26, 30, .32), cs(E(f_), MS, 1.9, 28, 26, .32), cs(g1, MS, 3.4, 34, 22, .3)]
    hud = [dict(tipo="zona", t=g0, texto="EL STRIP DE NEW VEGAS"), dict(tipo="anio", t=g0, valor=2281),
           dict(tipo="marcador", ancla="gom", t0=tJef - .05, t1=V1[0] + .1, titulo="Gomorra", sub="El casino de los Omertas", largo=20, sube=-20, color="#ff8a5a"), dict(tipo="marcador", ancla="gom", t0=tGo2 - .05, t1=F(b) - .2, titulo="La otra mitad del plan", largo=60, color="#ff5a48"),
           dict(tipo="zona", t=G1[0] + .1, texto="PUERTA DE GOMORRA"), dict(tipo="marcador", ancla="nero", t0=F(b) + .1, t1=tCes - .1, titulo="Nero", sub="Jefe de los Omertas", largo=55),
           dict(tipo="nomina", t0=tCes, t1=tTra + .05, xy=(1290, 130), titulo="PAGOS DE CÉSAR", marcas=[round(tCes + .25 + i * (tTra - .5 - tCes) / 6, 2) for i in range(6)]),
           dict(tipo="zona", t=tTra - .1, texto="EL MOJAVE"), dict(tipo="marcador", ancla="presa", t0=tBat, t1=tMat + .1, titulo="Presa Hoover", sub="El día de la batalla", largo=70), dict(tipo="zona", t=tMat + .1, texto="EL STRIP DE NEW VEGAS"),
           dict(tipo="marcador", ancla="tops", t0=tGen, t1=V2[0] + .1, titulo="The Tops", largo=45, color="#ff5a48"), dict(tipo="marcador", ancla="l38", t0=tGen + .55, t1=V2[0] + .1, titulo="Lucky 38", largo=55, color="#ff5a48"), dict(tipo="marcador", ancla="ultra", t0=tGen + 1.1, t1=V2[0] + .1, titulo="Ultra-Luxe", largo=45, color="#ff5a48"),
           dict(tipo="zona", t=V2[1] - .2, texto="EL STRIP DE NEW VEGAS"), dict(tipo="cuenta_gas", t0=V2[1] + .15, t1=tClo2 - .3, xy=(1350, 130), filas=[(V2[1] + .2, "QUE ALGO EXPLOTE", 0), (tMuc - .15, "MUCHA GENTE", 1), (tAre - .1, "UN ÁREA GRANDE", 1), (tTie - .3, "POCO TIEMPO", 1), (tGas, "GAS DE CLORO", 1)]),
           dict(tipo="marcador", ancla="tanque", t0=tClo2 + .05, t1=N[1] - .1, titulo="El cloro", sub="Salió del Ultra-Luxe", largo=60, color="#e6ee5a"),
           dict(tipo="zona", t=V3[1] - .3, texto="PUERTA DE GOMORRA"), dict(tipo="marcador", ancla="sal", t0=tDil + .5, t1=tMan - .1, titulo="Big Sal", sub="Su socio", largo=50),
           dict(tipo="dialogo", t0=tMan - .35, t1=tPid - .05, opciones=["Me equivoqué de casino.", "[MENTIRA] Nero me mandó matarte."], elige=1, t_elige=tMtl - .05),
           dict(tipo="marcador", ancla="sal", t0=tPru - .1, t1=tDic + .1, titulo="Pruebas pedidas: 0", largo=50, color="#ffcf6a"), dict(tipo="marcador", ancla="sal", t0=tSab - .05, t1=tEra - .5, titulo="«Sabía que este día…»", sub="Big Sal, sin sorpresa", largo=50, color="#ffcf6a"), dict(tipo="marcador", ancla="nero_b", t0=F(f_) - .15, t1=tBie - .1, titulo="Nero", sub="Ya se enteró", largo=55, color="#ff5a48"),
           dict(tipo="sella", t0=tBie - .05, t1=g1 - .15, texto="SOCIOS DE TODA LA VIDA", xy=(960, 200), tam=76, giro=-4)]
    VENTANAS["T4"] = [[round(V1[0], 2), round(V1[1], 2), "p12_1 el Strip de noche y la fachada o el lobby de Gomorra (clip real FNV)"], [round(V2[0], 2), round(V2[1], 2), "p12_3 Clanden en su cuarto de Gomorra, diálogo de «How Little We Know» (clip real)"],
                      [round(V3[0], 2), round(V3[1], 2), "p12_4 Nero en su oficina de Gomorra (clip real)"]]
    noche = [-28, 34, 26]
    SOL["T4"] = [[g0, noche]]
    PRO_TOMA["T4"] = dict(color=dict(exposicion=[[G1[0], .92], [G1[0] + .5, 1.18], [G1[1] - .1, 1.18], [G1[1] + .3, .92], [N[0] + .1, .92], [N[0] + .6, .46], [N[1] - .1, .46], [N[1] + .3, 1.18]], sat=.92, sombras="#dfe4f2"), niebla=dict(rayos=.06))
    toma("T4", g0, g1, c, cam_, hud, sol=noche, focoRango=.16, near=.008, sobreSuelo=.04,
         desenfoque=[[g0, 12], [tGom, 5], [tDir, 3], [tPag, 3], [tPre, 6], [tGen, 5], [tGas, 4], [tSal_, 5], [tDil, 3], [tBie, 3], [g1, 12]], anclas=anclas(gom=[*mas(GOM, .3, .2), 2.6], tops=[*ATO, .55], ultra=[*AUL, 1.1], l38=[*A38, 1.9], presa=[*mas(PQ["uv"], 0, -.9), 2.4]),
         estrella=["«gas de cloro» → una nube amarillo verdosa sale de Gomorra pegada al suelo, dobla por la avenida y va tumbando gente de casino en casino → principio 2 (acción que cruza el cuadro)",
                   "«mata a la gente de los demás casinos» → las luces de The Tops, Lucky 38 y Ultra-Luxe parpadean y se apagan una por una; solo queda Gomorra → principio 8 (ritmo)",
                   "«esos dos eran los que se llevaban bien» → Nero y Big Sal se apuntan a un metro y el fogonazo cierra el puesto → principio 8 (remate)"])


# ====================================================================== T5 · p11_0..p11_6 · El Legado Lanius (~73 s)
# La presa Hoover en pie y la cámara que la SALTA hacia el este hasta el campamento del Legado → Lanius frente a tu Mensajero, y su espada clavada junto a ti: la
# medida → [clip: Lanius] → Arizona: una tribu acampada, el cerco de la Legión que se cierra, el jefe que se arrodilla y ★ el guerrero que tumba a quince de
# los suyos, uno por uno → César le ofrece el casco y, al ponérselo, Hidebark ya es Lanius → [clip: la Legión] → ★ la decimación en su campamento: diez en fila,
# el centurión cuenta, el décimo da un paso al frente y sus compañeros lo rodean (sin golpe a cuadro) → [clip: la batalla] → la línea de abasto que se rompe al
# pasar la presa → el Mensajero solo frente a Lanius; lo piensa; y se va con todo su ejército.
LC, PD = DIO("legado_campo"), DIO("presa_hoover")


def _arco15(a=3.95, b=2.35, sep=.42, g0_=206, g1_=-26):
    """15 puestos en media luna, a igual distancia de arco y en dos filas (±sep), y la ruta del guerrero por dentro"""
    an = [math.radians(g0_ + (g1_ - g0_) * k / 400) for k in range(401)]; q = [(a * math.cos(x), -b * math.sin(x) + .3) for x in an]; L_ = [0]
    for m, n in zip(q, q[1:]): L_.append(L_[-1] + math.hypot(n[0] - m[0], n[1] - m[1]))
    P_, R__ = [], []
    for i in range(15):
        k = min(range(401), key=lambda j: abs(L_[j] - L_[-1] * i / 14)); w = an[k]; nx, ny = math.cos(w) / a, -math.sin(w) / b; h = math.hypot(nx, ny); nx, ny = nx / h, ny / h; s_ = sep if i % 2 else -sep
        P_.append((q[k][0] + nx * s_, q[k][1] + ny * s_)); R__.append((q[k][0] - nx * (sep + .62), q[k][1] - ny * (sep + .62)))
    return P_, R__


def _T5():
    z, a, b, d, e_, f_, h_ = (f"p11_{i}" for i in range(7))
    g0, g1 = F(z) - M, E(h_) + M + .6
    tLeg, tOtr, tPre, tEsp, tGen, tMas, tEsa, tMid = W(z, "legado"), W(a, "otro"), W(a, "presa"), W(a, "espera"), W(a, "general"), W(a, "mascara"), W(a, "espada"), W(a, "mide")
    tMej, tGue, tTri, tAri, tCua, tRod, tJef, tRin, tMat, tEnf, tMto, tQui = (W(b, "mejor"), W(b, "guerrero"), W(b, "tribu"), W(b, "arizona"), W(b, "cuando"), W(b, "rodeo"), W(b, "jefe"), W(b, "rindio"), W(b, "mataran"),
        W(b, "enfurecio"), W(b, "mato"), W(b, "quince"))
    tCes, tCur, tOfr, tCas, tLea, tAce, tCon, tEje = W(d, "cesar"), W(d, "curo"), W(d, "ofrecio"), W(d, "casco"), W(d, "lealtad"), W(d, "acepto"), W(d, "condicion"), W(d, "ejecutar")
    tMan, tUni, tFal, tUno, tDie, tMue, tGol, tGo2, tDan, tCom = W(e_, "manda"), W(e_, "unidad"), W(e_, "falla"), W(e_, "uno"), W(e_, "diez"), W(e_, "muere"), W(e_, "golpes"), W(e_, "golpes", 1), W(e_, "dan"), W(e_, "companeros")
    tFin, tPel, tExp, tTom, tPr2, tPer, tMnt, tDet, tMon, tPie, tRet = (W(f_, "final"), W(f_, "pelear"), W(f_, "explicas"), W(f_, "tomar"), W(f_, "presa"), W(f_, "pero"), W(f_, "mantener"), W(f_, "detras"), W(f_, "monstruo"),
        W(f_, "piensa"), W(f_, "retira"))
    tEjr, tVen, tLog = W(h_, "ejercito"), W(h_, "vencio", 1), W(h_, "logistica")
    UL, UP = LC["uv"], PD["uv"]; o = lambda x, y: pt(LC, x, y)
    V1, V2, V3 = (F(b), tCua - .4), (tEje - .1, F(e_) - .1), (F(f_) + .1, tExp - .1); V0 = (F(a) - .05, tEsp + .3)      # 28-dic: V0 = ≤ 20 s sin clip real
    P = (g0 + .25, tEsp + .5); A = (tEsp - .35, V1[0] + .6); D = (V2[1] - 1.0, V3[0] + .15); R_ = (tMon - .65, g1 - .55)
    c = [MAPA()] + ESCENARIO(LC, [D, R_], pintado=True, suave=True, semilla=8, polv="#a98f74", vuelve="el campamento del Legado") + EN_MAPA(PD, *P, n="presa_hoover", oculta="awning|securitycheckpoint", tierra=(mas(UP, 0, .3), 6.2, 4.4), tex="scrubwastes01", tam=1.6, semilla=6) \
        + EN_MAPA(LC, *A, n="legado_campo_llano", tierra=(o(109900, 20450), 8.6, 7.0), tex="scrubwastes01", tam=1.8, tono=(176, 142, 98), semilla=7)
    # Lanius y tú: su espada, clavada entre los dos, te llega a la frente
    PJ, PLa, PE_ = o(109690, 20360), o(109960, 20420), o(109800, 20390)
    c.append(actor("lanius", PLa, tGen - .5, A[1], [[tGen - .5, "paso"], [tGen + .6, "quieto"]], S=LC, camina=[[tGen - .5, *o(110150, 20455)], [tGen + .6, *PLa], [tMas + .2, *mas(PLa, -.006, .010)]], ancla="lanius"))
    c.append(actor("courier", PJ, tEsa - .4, A[1], [[tEsa - .4, "camina"], [tMid - .1, "quieto"]], S=LC, camina=[[tEsa - .4, *mas(PJ, -.55, .55)], [tMid - .1, *PJ], [tMid + .8, *mas(PJ, .006, .006)]], ancla="tu"))
    c.append(cosa("espada_legado", PE_, tEsa - .1, A[1], escala=LC["escala"], giro=0, nivel=0, tumba=[[tEsa - .1, 90], [tEsa + 1, 90]], dy=[[tEsa - .1, 1.4], [tEsa + .18, .37]], mancha=.35, realceTex=.5, ancla="espada"))
    c.append(polvo(tEsa + .16, .7, punto=PE_, radio=.14, n=18, tam=.12, vel=.3, sube=.25, color="#b99a72", op=.55, semilla=31))
    # Arizona: la tribu, el cerco y los quince
    AZ = [.892, .635]; ep = PL * 1.0
    c += LOSA(ovalo(AZ, .078, .052, 48), [(tCua - .6, F(d) + .05)], elev=.35, grosor=.25, brilloAncho=.16)
    AT = (tCua - .3, F(d) + .5); K5 = dict(dy=.35, sombraSuelo=.35)
    c.append(cosa("fogata_legion", mas(AZ, 0, -.2), *AT, escala=ep, giro=20, oculta="NV_FirePitA:?1$", entra="cae", mancha=.7, realceTex=.3, **K5))
    c.append(dict(tipo="hoguera_s15", puntos=[[*mas(AZ, -.09, -.24), .60, .80, .40], [*mas(AZ, .08, -.14), .60, 1.10, .50]], humo=4, chispas=7, semilla=43, op=[[AT[0] + .4, 0], [AT[0] + .8, 1], [AT[1] - .3, 1], [AT[1], 0]], decorado=True))      # la fogata, con lumbre
    TQ = [round(tMto - .3 + (tQui + .3 - tMto) * i / 14, 3) for i in range(15)]
    ORD = []; ARCO, RUT = _arco15()                                        # dos filas alternadas, a pasos iguales de arco: nadie dentro de nadie, ni de pie ni caído
    for i in range(15):                                                    # los quince, en media luna alrededor de la fogata; el guerrero la recorre
        an = math.radians(200 - 15.5 * i); P_ = mas(AZ, *ARCO[i]); ORD.append(P_)
        n = ("tribu_a", "tribu_b", "tribu_c")[i % 3]; t0 = AT[0] + .04 * i
        c.append(actor(n, P_, t0, AT[1], [[t0, "quieto"], [tRod + .05 * i, "teme" if i % 3 else "alto"], [TQ[i], "desploma", 1, False]], esc=ep, giro=180 + 40 * math.cos(an) * -1, dy=.35, sombraSuelo=.35, mancha=.5, decorado=i > 0, vuelve="otro de la tribu", posa="cercado, sin a dónde ir", ancla=f"tr{i}"))
    CQ = mas(AZ, .55, 1.15)
    c.append(actor("cacique", CQ, AT[0] + .2, AT[1], [[AT[0] + .2, "quieto"], [tJef - .1, "alto"], [tRin - .1, "arrodilla", 1.0, False], [tRin + .9, "rodilla"]], esc=ep * 1.08, giro=200, mancha=.55, ancla="cacique", **K5))
    HB = mas(AZ, -1.1, 1.0); nh = 15
    KH = [[AT[0] + .25, *HB], [tMto - .75, *mas(HB, .004, .006)]] + [[TQ[i] - .02, *mas(AZ, *RUT[i])] for i in range(nh)] + [[TQ[-1] + .5, *mas(AZ, 1.95, 1.72)], [AT[1], *mas(AZ, 1.954, 1.732)]]
    c.append(actor("hidebark", HB, AT[0] + .25, AT[1], [[AT[0] + .25, "quieto"], [tEnf - .1, "furia"], [tMto - .6, "ataca", 1.5], [TQ[-1] + .5, "quieto"]], esc=ep * 1.12, camina=KH, rumboSuave=.12, mancha=.55, ancla="hide", **K5))
    for i in range(12):                                                    # el cerco: doce legionarios llegan de fuera y se cierran
        an = math.radians(30 * i + 12); P1 = mas(AZ, 5.9 * math.cos(an), 3.75 * math.sin(an)); P0 = mas(AZ, 8.3 * math.cos(an), 5.6 * math.sin(an)); t0 = tCua + .05 + .03 * i
        c.append(actor("recluta" if i % 4 else "centurion", P1, t0, AT[1], [[t0, "camina"], [tRod + .35, "firme" if i % 4 else "quieto"]], esc=ep, camina=[[t0, *P0], [tRod + .35, *P1], [tRod + .8, *mas(P1, -.012 * math.cos(an), -.012 * math.sin(an))]], mancha=.5, decorado=True, vuelve="otro del cerco", posa="firme en el cerco", ancla=f"ce{i}", **K5))
    c.append(luzp(mas(AZ, 0, .4), 1.6, [[AT[0], 0], [AT[0] + .5, 5], [AT[1] - .3, 5], [AT[1], 0]], color="#ffb060", dist=7))
    # César, el casco y el cambio de nombre
    FO_ = L["fortification_hill"]; ZC = mas(FO_, 0, 1.6)
    c += LOSA(ovalo(ZC, .058, .040, 40), [(F(d) - .45, V2[0] + .15)], elev=.35, grosor=.25, brilloAncho=.16)
    TC = (F(d) - .25, V2[0] + .5); e5 = PL * 1.35; PCe, PHi = mas(ZC, 1.15, .3), mas(ZC, -1.0, .45)
    c.append(cosa("tienda_cesar", mas(ZC, .5, -1.9), *TC, ancho=6.2, giro=0, entra="cae", mancha=3.0, realceTex=.3, vuelve="la tienda de César", **K5))
    for sx in (-1, 1): c.append(cosa("estandarte_legion", mas(ZC, 3.5 * sx, -.3), TC[0] + .15, TC[1], escala=PL * 1.1, giro=0, entra="cae", mancha=.5, realceTex=.3, decorado=sx > 0, vuelve="el estandarte de la Legión", posa="estandarte clavado", **K5))
    c.append(actor("cesar", PCe, TC[0] + .1, TC[1], [[TC[0] + .1, "habla"], [tOfr - .1, "ofrece"], [tAce, "brazos"]], esc=e5, giro=[[TC[0] + .1, mira(PCe, PHi) + 32], [tAce, mira(PCe, PHi) + 40]], ancla="cesar", mancha=.8, vuelve="César, que ahora paga", **K5))
    c.append(actor("hidebark", PHi, TC[0] + .15, tAce + .06, [[TC[0] + .15, "herido"], [tCur + .1, "quieto"]], esc=e5 * 1.08, giro=mira(PHi, PCe) - 34, op=[[TC[0] + .15, 0], [TC[0] + .35, 1], [tAce - .04, 1], [tAce + .06, 0]], ancla="hide2", mancha=.8, vuelve="el MISMO guerrero", **K5))
    c.append(actor("lanius", PHi, tAce - .06, TC[1], [[tAce - .06, "quieto"], [tCon, "asiente"]], esc=e5 * 1.08, giro=mira(PHi, PCe) - 34, op=[[tAce - .06, 0], [tAce + .04, 1], [TC[1] - .3, 1], [TC[1], 0]], ancla="lan2", mancha=.8, vuelve="Hidebark con el casco puesto: ya es Lanius", **K5))
    kc = 1.35; yC = lambda y: round(.35 + y, 3)              # el casco sale de César y baja a la cabeza
    c.append(cosa("casco_legado", PCe, tOfr, tAce + .02, escala=e5 * kc, frente=0, camina=[[tOfr, *mas(PCe, -.45, .12)], [tCas + .5, *mas(ZC, 0, .5)], [tLea + .1, *mas(ZC, -.05, .52)], [tAce, *PHi]], giro=[[tOfr, 180], [tCas + .4, 200], [tLea, 150], [tAce, mira(PHi, PCe) - 34]], dy=[[tOfr, yC(1.1)], [tCas + .5, yC(1.85)], [tLea + .1, yC(1.95)], [tAce, yC(105 * e5 * 1.08)]],
                  mancha=False, realceTex=.6, brillo=.12, ancla="casco"))
    c.append(luzp(mas(ZC, .2, 2.4), 2.6, [[TC[0], 0], [TC[0] + .5, 7], [tAce - .05, 7], [tAce + .03, 16], [tAce + .3, 7], [TC[1] - .2, 7], [TC[1], 0]], color="#ffe0b0", dist=7))
    # ★ la decimación: diez en fila; al décimo le toca
    FI = [o(107985 + 92 * i, 18800 + (8 if i % 2 else -6)) for i in range(10)]; PX_ = o(108330, 18490); SC = LC
    for i in range(10):
        t0 = D[0] + .55
        if i == 6:
            c.append(actor("recluta", FI[i], t0, D[1], [[t0, "firme"], [tDie + .15, "camina"], [tMue, "arrodilla", 1.0, False], [tMue + .9, "rodilla"]], S=SC, camina=[[t0, *mas(FI[i], 0, -.004)], [tDie + .15, *FI[i]], [tMue - .05, *PX_], [tMue + .9, *mas(PX_, .012, .007)]], dy=[[t0, 0], [tMue + .1, 0], [tMue + .8, .045]], mancha=.5, vuelve="el que le tocó", ancla="diez"))
            continue
        an = math.radians((-205 + 28.5 * (i if i < 6 else i - 1)) + 0); Pc = [PX_[0] + .52 * math.cos(an) / 100, PX_[1] + .46 * math.sin(an) / 100]
        c.append(actor("recluta", FI[i], t0, D[1], [[t0, "firme"], [tGol + .1 + .04 * i, "camina"], [tDan - .3, "quieto"], [tDan - .12 + .03 * i, "levanta", 1.0, False]], S=SC, camina=[[t0, *mas(FI[i], 0, -.004)], [tGol + .1 + .04 * i, *FI[i]], [tDan - .3, *Pc], [tDan + .1, *mas(Pc, .010 * (PX_[0] - Pc[0]) * 100, .010 * (PX_[1] - Pc[1]) * 100)]], decorado=i > 0, vuelve="otro de la fila", posa="firme en la fila", ancla=f"fi{i}"))
    KC = [[D[0] + .6, *o(108060, 18690)], [tDie + .1, *o(108490, 18700)], [tMue + .2, *o(108660, 18600)], [tMue + .8, *mas(o(108660, 18600), -.012, .006)]]
    c.append(actor("centurion", KC[0][1:], D[0] + .6, D[1], [[D[0] + .6, "camina"], [tDie + .1, "senala"], [tMue - .3, "camina"], [tMue + .2, "brazos"]], S=SC, camina=KC, vuelve="el centurión que cuenta", ancla="cent"))
    c.append(actor("lanius", o(108100, 18560), D[0] + .55, D[1], [[D[0] + .55, "quieto"], [tMan, "piensa"], [tUno, "quieto"]], S=SC, giro=mira(o(108100, 18560), PX_) - 30, vuelve="Lanius, que lo ordena", ancla="lan3"))
    # la presa se toma; lo de atrás no se sostiene: la línea de abasto se estira hasta romperse
    HD, ST_ = L["hoover_dam"], L["the_strip_north_gate"]; CL = L["legate_s_camp"]
    c.append(ruta([CL, [.845, .50], HD], tTom - .15, .8, color="#8dffa0", ancho=.42, op=[[tTom - .15, 1], [R_[0] + .4, 1], [R_[0] + .8, 0]]))
    PQ = dict(PD, escala=PD["escala"] * .46)                                # 28-dic: «tomar la presa» = la presa a la vista, y la columna que llega a su orilla
    c += EN_MAPA(PQ, V3[1] - .5, tDet + .3, n="presa_hoover", vuelve="la presa que sí podrían tomar", oculta="awning|securitycheckpoint", tierra=(mas(PQ["uv"], 0, .15), 2.9, 2.1), tex="scrubwastes01", tam=1.4, semilla=9)
    for i in range(5):                                                     # la columna que sí llega a la presa
        t0 = tExp - .2 + .16 * i; w = i * .011; Pm = lambda k: [CL[0] + (HD[0] - CL[0]) * k, CL[1] + (HD[1] - CL[1]) * k + .010]
        c.append(actor("recluta" if i else "centurion", Pm(0), t0, tDet + .4, [[t0, "camina"], [tPer + .1 * i, "alza" if i else "senala", 1.0, False]], esc=PL * 1.35, camina=[[t0, *Pm(0)], [tPer + .1 * i, *Pm(.74 - .10 * i)], [tPer + 1.5, *Pm(.742 - .10 * i)]], decorado=i > 0, vuelve="la columna de la Legión que marcha a la presa", ancla=f"col{i}"))
    HI = [HD, [.735, .455], [.68, .435], [.615, .41], [.56, .365], [.50, .30]]
    for i in range(5):
        t0 = tMnt - .2 + .26 * i; col = ("#d8f070", "#ffcf6a", "#ffa04a", "#ff7a3a", ROJO)[i]; tr_ = tDet + .1 + .16 * (4 - i)
        c.append(ruta([HI[i], HI[i + 1]], t0, .3, color=col, ancho=round(.36 - .055 * i, 3), op=[[t0, 1], [tr_, 1], [tr_ + .08, .15], [tr_ + .16, .9], [tr_ + .26, 0]], decorado=i > 0, vuelve="el tramo que sigue, más flaco"))
        c.append(actor("recluta", HI[i + 1], t0 + .1, max(tr_ + .5, t0 + 1.2), [[t0 + .1, "firme"], [tr_, "rodilla"]], esc=PL * (1.5 - .1 * i), giro=175 + 8 * i, entra="sube", decorado=i > 0, vuelve="el soldado que cuida ese tramo", posa="cuida su tramo", ancla=f"ab{i}"))
    # tú, solo, frente a Lanius
    QL, QJ = o(110010, 20440), o(109730, 20330)
    QF = o(109905, 20285)                                                  # 28-dic (revisor): se aparta a su derecha y Lanius pasa sin que nadie lo tape
    c.append(actor("courier", QJ, R_[0] + .55, g1, [[R_[0] + .55, "explica"], [tPie - .2, "quieto"], [tRet - .1, "camina"], [tRet + .85, "quieto"]], S=LC, camina=[[R_[0] + .55, *mas(QJ, -.010, .001)], [tRet - .1, *QJ], [tRet + .85, *QF], [tRet + 1.5, *mas(QF, -.006, .005)], [g1, *mas(QF, -.012, .010)]], vuelve="tú, solo", ancla="tu2"))
    c.append(actor("lanius", QL, R_[0] + .55, g1, [[R_[0] + .55, "quieto"], [tPie - .45, "habla"], [tPie + .8, "quieto"], [tRet - .75, "asiente"], [tRet - .1, "paso"]], S=LC, camina=[[R_[0] + .55, *mas(QL, .008, -.004)], [tRet - .1, *QL], [tRet + 1.1, *o(109860, 20400)], [g1 - 1.3, *o(109470, 20520)], [g1, *o(109330, 20700)]], vuelve="Lanius, que lo piensa", ancla="lan4"))
    for i in range(8):                                                     # su ejército, formado junto a la tienda, da media vuelta y se va
        P0 = o(109250 + 62 * (i % 4) + 24 * (i // 4), 20668 - 105 * (i // 4)); t0 = tRet - .55 + .45 * (i // 2); x_, y_ = 109250 + 62 * (i % 4) + 24 * (i // 4), 20668 - 105 * (i // 4); xw = 109165 + 50 * (i % 2); t_ = t0 + math.hypot(xw - x_, 20850 - y_) / 125      # 28-dic (_choques.py): al poniente de la tienda y se van por detrás; antes atravesaban la lona y la peña
        c.append(actor("centurion" if i == 3 else "recluta", P0, R_[0] + .55, g1, [[R_[0] + .55, "firme" if i != 3 else "brazos"], [t0, "camina"]], S=LC, camina=[[R_[0] + .55, *mas(P0, 0, -.004)], [t0, *P0], [t_, *o(xw, 20850)], [max(g1, t_ + .3), *o(xw + 20, 20850 + 125 * (max(g1, t_ + .3) - t_))]], decorado=True, vuelve="otro de su ejército", posa="formado", ancla=f"ej{i}"))
    c.append(cielo([P, A], arriba="#4a5f78", abajo="#e0b078", niebla="#a07a58", dens=.010)); c.append(cielo([D], arriba="#2c3a50", abajo="#c88a60", niebla="#8a6048", dens=.024, nube=("#e0ac84", 0.55), sierra=("#4a342c", "#7a5848"))); c.append(cielo([R_], arriba="#33304a", abajo="#d8966a", niebla="#96684e", dens=.022, nube=("#eab48c", 0.55), sierra=("#4a342e", "#7e5a4c")))
    for x in c:
        if x.get("tipo") == "modelo" and x.get("op"): x["op"] = [[t, .998 if v == 1 else v] for t, v in x["op"]]
    CC = lambda i: ORD[i]
    cam_ = [cam(g0, UP[0] - .02, UP[1], 36, 60, 0), cs(tLeg + .2, UP, 15, 36, -14, .8), cs(tOtr + .2, mas(UP, .5, 0), 12.5, 31, -4, 1.0), cs(tPre + .3, mas(UP, 3.5, .1), 12, 30, 8, 1.0), cs(tEsp + .3, o(108400, 19600), 11, 34, 6, .6),
            cs(tGen + .3, o(109900, 20450), 3.0, 27, -10, .36), cs(tMas + .2, PLa, 1.5, 26, -14, .42), cs(tEsa - .3, PLa, 1.45, 26, -18, .42), cs(tEsa + .5, o(109815, 20390), 2.1, 26, -16, .34), cs(tMid + .5, o(109800, 20390), 1.8, 26, -12, .34), cs(V1[0] + .4, o(109800, 20390), 2.6, 32, -8, .3),
            cs(V1[1] - .4, AZ, 15.5, 46, 8, .3), cs(tCua + .2, AZ, 13.5, 40, 9, .5), cs(tRod + .5, mas(AZ, 0, .2), 12.0, 34, 7, .5), cs(tJef, mas(CQ, -.2, -.3), 8.3, 30, 10, .9), cs(tRin + .6, mas(CQ, -.2, -.2), 7.7, 30, 6, .9), cs(tMat + .2, mas(AZ, -.2, .6), 8.0, 30, -4, .6), cs(tEnf + .2, mas(HB, .1, -.1), 5.9, 27, -14, 1.0), cs(tMto - .1, mas(AZ, -1.2, .4), 8.0, 30, -8, .5), cs(TQ[7], mas(AZ, 0, -.2), 9.4, 34, 0, .4), cs(TQ[14] + .1, mas(AZ, .2, 0), 9.8, 36, 4, .4), cs(max(TQ[14] + .35, F(d) - .1), mas(AZ, .2, 0), 10.0, 37, 6, .4),
            cs(F(d) + .4, mas(ZC, 0, .2), 9.0, 30, -4, 1.0), cs(tCur + .3, mas(ZC, -.1, .35), 7.3, 27, -8, 1.4), cs(tCas + .4, mas(ZC, 0, .4), 6.4, 27, 4, 1.8), cs(tLea, mas(ZC, -.1, .4), 6.3, 27, 8, 1.95), cs(tAce + .1, mas(PHi, .4, 0), 5.5, 27, 6, 1.75), cs(V2[0], mas(PHi, .4, 0), 5.2, 27, 10, 1.75), cs(V2[0] + .9, mas(FO_, 1, 2), 16, 44, 0, .4),
            cs(D[0] + .1, o(108300, 18700), 15, 40, -20, .5), cs(tMan + .5, o(108150, 18640), 3.4, 17, -26, .40), cs(tUni + .4, o(108220, 18700), 3.3, 15, -28, .42), cs(tUno, o(108330, 18720), 3.3, 15, -22, .40), cs(tDie + .4, o(108440, 18640), 3.2, 14, -16, .40), cs(tMue + .3, PX_, 2.9, 15, -14, .47), cs(tGo2, PX_, 3.4, 20, -18, .42), cs(tCom - .2, PX_, 3.6, 25, -20, .4), cs(tCom + .9, o(108330, 18560), 6.0, 42, -16, .7), cs(D[1] - .1, o(108330, 18560), 11, 50, -12, .5),
            cs(V3[0] + .8, HD, 24, 48, 0, .3), cs(V3[1] - .3, [.842, .515], 15, 40, 6, .4), cs(tPr2 + .2, [.815, .505], 12.5, 36, 0, .4), cs(tMnt + .4, [.68, .425], 26, 46, -2, .4), cs(tDet + .5, [.65, .41], 28, 47, -4, .4),
            cs(R_[0] + .15, o(109900, 20450), 14, 34, -14, .5), cs(tMon + .55, o(109870, 20410), 3.0, 26, -22, .36), cs(tPie - .3, o(109900, 20410), 2.1, 11, -26, .40), cs(tPie + .5, mas(QL, -.12, .02), 1.5, 9, -24, .44), cs(tRet - .5, mas(QL, -.2, .02), 1.8, 9, -20, .42), cs(tRet + .6, o(109820, 20480), 3.2, 13, -16, .40), cs(tEjr + .2, o(109700, 20480), 4.0, 15, -10, .4), cs(tVen + .2, o(109690, 20420), 3.0, 13, -14, .38), cs(tLog + .3, o(109720, 20380), 2.6, 14, -18, .36), cs(g1 - .9, o(109760, 20420), 4.4, 27, -12, .3), cam(g1, UL[0], UL[1], 18, 46, 0)]
    hud = [dict(tipo="zona", t=g0, texto="PRESA HOOVER"), dict(tipo="anio", t=g0, valor=2281), dict(tipo="marcador", ancla="presa", t0=tOtr - .2, t1=tEsp + .05, titulo="Presa Hoover", sub="De este lado, la RNC", largo=70),
           dict(tipo="zona", t=tEsp + .1, texto="CAMPAMENTO DEL LEGADO"), dict(tipo="marcador", ancla="lanius", t0=tGen + .15, t1=tEsa - .2, titulo="Legado Lanius", sub="El general de César", largo=55, color="#ff5a48"),
           dict(tipo="cota", t0=tMid - .25, t1=V1[0] + .1, de="esp0", a="esp1", texto="ESPADA: 94 % DE TU ALTURA"),
           dict(tipo="zona", t=V1[1] - .2, texto="ARIZONA"), dict(tipo="anio", t=V1[1] - .2, valor=None), dict(tipo="marcador", ancla="cerco", t0=tRod - .1, t1=tJef - .1, titulo="La Legión", sub="Por los cuatro lados", largo=30, lado="abajo", color="#ff5a48"), dict(tipo="marcador", ancla="cacique", t0=tJef + .05, t1=tEnf - .15, titulo="El jefe", sub="Se rinde para salvarlos", sube=-410, lado="abajo", largo=10),
           dict(tipo="marcador", ancla="hide", t0=tEnf - .05, t1=tMto - .5, titulo="Su mejor guerrero", sube=-540, lado="abajo", largo=10, color="#ff5a48"), dict(tipo="cuenta_quince", t0=tMto - .2, t1=F(d) + .1, xy=(1290, 130), titulo="DE LOS SUYOS", marcas=TQ),
           dict(tipo="zona", t=F(d) - .1, texto="EL FUERTE DE CÉSAR"), dict(tipo="marcador", ancla="hide2", t0=tCur - .1, t1=tCas + .2, titulo="Lo curan", largo=50), dict(tipo="marcador", ancla="casco", t0=tCas + .25, t1=tAce - .05, titulo="Un casco nuevo", sub="A cambio de su lealtad", largo=22, color="#ffcf6a"), dict(tipo="marcador", ancla="lan2", t0=tAce + .1, t1=V2[0] + .1, titulo="Lanius", sub="Con una condición", largo=12, sube=-55, color="#ff5a48"),
           dict(tipo="zona", t=D[0] + .3, texto="CAMPAMENTO DEL LEGADO"), dict(tipo="anio", t=D[0] + .3, valor=2281), dict(tipo="uno_de_diez", t0=tUni - .1, t1=tGo2 - .1, xy=(560, 118), titulo="UNO DE CADA DIEZ", cual=6, corre=tUno - .3, cae=tDie + .1),
           dict(tipo="marcador", ancla="diez", t0=tGo2, t1=tCom - .1, titulo="Sus compañeros", sub="Los que dan los golpes", largo=60, color="#ff5a48"),
           dict(tipo="zona", t=V3[1] - .2, texto="EL MOJAVE"), dict(tipo="marcador", ancla="hoover", t0=tTom, t1=tPer + .2, titulo="Tomar la presa: SÍ", largo=60, color="#8dffa0"), dict(tipo="abasto", t0=tPer - .1, t1=R_[0] + .5, xy=(1330, 130), titulo="LO QUE HAY DETRÁS", filas=[(tMnt, "AGUA"), (tMnt + .3, "COMIDA"), (tMnt + .6, "TROPA")], dura=1.3),
           dict(tipo="zona", t=tMon - .3, texto="CAMPAMENTO DEL LEGADO"), dict(tipo="marcador", ancla="lan4", t0=tMon + .3, t1=tPie - .2, titulo="El Monstruo del Este", largo=50, color="#ff5a48"), dict(tipo="dialogo", t0=tMon + .55, t1=tRet - .15, opciones=["[CONVERSACIÓN 100] No vas a poder mantenerla."], elige=0, t_elige=tPie - .25, ancho=1180, y=100),
           dict(tipo="marcador", ancla="lan4", t0=tRet - .25, t1=tRet + 1.25, titulo="Se retira", sub="Con todo su ejército", largo=50, color="#8dffa0"),
           dict(tipo="sella", t0=tLog - .05, t1=g1 - .2, texto="VENCIDO POR LA LOGÍSTICA", xy=(960, 200), tam=76, giro=-4, color="#8dffa0")]
    VENTANAS["T5"] = [[round(V0[0], 2), round(V0[1], 2), "p11_1 la presa Hoover (clip real FNV; sirve ia_nv_presa_1)"], [round(V1[0], 2), round(V1[1], 2), "p11_2 el Legado Lanius de cerca en su campamento (clip real FNV)"], [round(V2[0], 2), round(V2[1], 2), "p11_3 la Legión: entrenamiento en Fortification Hill o cruces en la carretera (clip real; nada de ejecuciones a cuadro)"],
                      [round(V3[0], 2), round(V3[1], 2), "p11_5 segunda batalla de la presa Hoover, el asalto al campamento del Legado (clip real)"]]
    tarde, brasa = [-38, 30, 30], [40, 20, 24]
    SOL["T5"] = [[g0, tarde], [D[0], tarde], [D[0] + .5, brasa], [g1, brasa]]
    PRO_TOMA["T5"] = dict(color=dict(exposicion=[[g0, .82], [D[0], .82], [D[0] + .5, 1.25], [g1, 1.25]], sat=.84, sombras="#efe4dc"), niebla=dict(rayos=[[g0, .05], [D[0], .05], [D[0] + .6, .3], [D[1], .3], [D[1] + .5, .05], [R_[0], .05], [R_[0] + .6, .3], [g1, .3]]))
    toma("T5", g0, g1, c, cam_, hud, sol=tarde, focoRango=.16, near=.008, sobreSuelo=.04,
         desenfoque=[[g0, 12], [tPre, 6], [tMas, 3], [tMid, 3], [tRod, 5], [tEnf, 4], [tCas, 4], [tAce, 3], [tUno, 4], [tMue, 3], [tMnt, 6], [tPie, 3], [tEjr, 4], [g1, 12]],
         anclas=anclas(presa=[*mas(UP, -1.5, 0), 2.6], hoover=[*HD, .8], cerco=[*mas(AZ, 4.2, 2.65), 1.0], esp0=[*mas(PE_, .10, .02), .01], esp1=[*mas(PE_, .10, .02), .45]),
         estrella=["«mató a quince de los suyos» → el guerrero recorre la media luna y caen uno por uno, en tiempo con las muescas del contador, dentro del cerco de la Legión → principio 2 (acción que cambia el mundo)",
                   "«uno de cada diez soldados muere a golpes» → la fila de diez, el que da el paso al frente y los nueve que lo rodean; la cámara sube antes del golpe → principio 6 (la cámara cuenta)",
                   "«lo piensa. Y se retira» → Lanius baja la cabeza, da media vuelta y su ejército se va detrás del Mensajero que lo convenció → principio 8 (remate)"])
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
    os.makedirs(os.path.join(AQUI, os.environ.get("FAB_TOMAS", "tomas")), exist_ok=True)
    # clips reales dentro de una toma (U13): [desde, hasta, qué]. efectos.py aparta la toma ahí y retoma con `desde`
    LISTA = dict(sorted(LISTA.items(), key=lambda kv: kv[1][0]))
    print("tiempos:", "PROVISIONALES (_tl_prov.json)" if PROV else "timeline.json")
    json.dump(LISTA, open(os.path.join(AQUI, os.environ.get("FAB_TOMAS", "tomas"), "_lista.json"), "w", encoding="utf-8"), indent=1)
    json.dump(HUD, open(os.path.join(AQUI, os.environ.get("FAB_TOMAS", "tomas"), "_hud.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(VENTANAS, open(os.path.join(AQUI, os.environ.get("FAB_TOMAS", "tomas"), "_ventanas.json"), "w", encoding="utf-8"), indent=1)
    json.dump(_hoja_eventos(), open(os.path.join(AQUI, os.environ.get("FAB_TOMAS", "tomas"), "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for n, (a, b) in LISTA.items():
        print(f"{n:24s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")

