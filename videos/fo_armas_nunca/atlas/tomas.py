# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D (Pip-Boy) de «Las 15 ARMAS de Fallout que NUNCA debiste tener» (Radio Yermo, 19-dic-2026).
Andamiaje copiado de videos/fo_24_horas/atlas/tomas.py (ayudantes + contrato del HUD); las TOMAS son nuevas.
PISO DE CALIDAD §R73 (receta _ref_forsaken, §8.16) + modelos reales de NV (§8.17; armas = objetos planos → `ancho`, §8.20).
Mapas en ./mapas (Mojave mojave_pip + lugares.json; FO3 yc_pip + yc_lugares.json) y ./dlc. Modelos: atlas/sacar_modelos.py.
Cada toma en SEGUNDOS GLOBALES anclados a las PALABRAS de la voz (`../timeline.json`); `toma()` los pasa a tiempo local.
  python atlas/tomas.py      → atlas/tomas/*.json + _lista.json + _hud.json + _ventanas.json + _eventos2d.json
  python nucleo/atlas3d/turno.py --yo fo_armas_nunca "python nucleo/atlas3d/render.py videos/fo_armas_nunca/atlas/tomas/<n>.json videos/fo_armas_nunca/atlas/render/<n>.mp4"
  python videos/fo_armas_nunca/atlas/hud.py [<n> …]     → atlas/final/<n>.mp4 (interfaz Pip-Boy anclada + acabado CRT)
Previos del canal (formas que NO se repiten, §R58): `chequeo.py --canal radio_yermo` y `repetidos.py`; contrato del HUD = el de
videos/fo_24_horas/atlas/tomas.py (docstring).
"""
import json
import math
import os
import re
import unicodedata

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/fo_armas_nunca"
W_, H_ = 1920, 1080

_TLP = os.path.join(V, "timeline.json")
TL = json.load(open(_TLP, encoding="utf-8"))      # sin timeline.json no hay tomas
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
            c.setdefault("sombraSol", False); c.setdefault("manchaNegra", True)
        for k in list(c):                                         # t0, t1, t, abre y TODA clave t_* (t_fig, t_falla, t_regla…) = hora
            if (k in ("t0", "t1", "t", "abre", "tNo", "tBaja") or k.startswith("t_")) and isinstance(c.get(k), (int, float)) and not isinstance(c[k], bool):
                c[k] = round(c[k] - g0, 3)
        if isinstance(c.get("manchas"), list):                    # charcos_sangre_er1: manchas [{u, v, t}] = hora
            c["manchas"] = [dict(m, t=round(m["t"] - g0, 3)) if isinstance(m.get("t"), (int, float)) else m for m in c["manchas"]]
        if isinstance(c.get("items"), list):
            c["items"] = [dict(it, t=round(it["t"] - g0, 3)) if isinstance(it.get("t"), (int, float)) else it for it in c["items"]]
        for k in ("relieve", "pinturaK", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "brilloK", "oscuro", "zoom",
                  "sat", "focoK", "quema", "marcha", "giro", "cuenta", "tenso", "tumba", "ritmo", "peligro"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        if c.get("tipo") == "ambiente":                           # 20-dic (revisor T6): cielo.op y niebla.densidad iban en hora GLOBAL
            for sub in ("cielo", "niebla", "sol", "luz"):            # → claves() devolvía siempre el 1.er valor y nunca oscurecía
                if isinstance(c.get(sub), dict):
                    c[sub] = {k: ([[round(a - g0, 3), b] for a, b in v] if isinstance(v, list) and v and isinstance(v[0], list) else v)
                              for k, v in c[sub].items()}
        if c.get("tipo") == "modelo" and isinstance(c.get("camina"), list):   # [[t, u, v], …]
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


def ruta(pts, t0, dur, color="#a8ffb8", ancho=.55, **kw):
    c = dict(tipo="ruta", ruta=pts, t0=round(t0, 3), dur=dur, color=color, borde="#05210c", ancho=ancho, guion=1.6, hueco=.7,
             punta=True, puntaColor="rgba(200,255,210,1)", puntaColor2="rgba(60,255,110,0)")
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
                pintura=f"{R}/atlas/diorama/{D['n']}_pin.png", aguaMapa=f"{R}/atlas/diorama/{D['n']}_agua.png", poligono=D["pol"],
                alto=D["alto"], zocalo=D["zocalo"], exagera=1.0, suavizar=.8, borde=1.6, segs=560, estratos=1.2, roca=roca, paredK=1,
                relieve=rel, pinturaK=pinturaK, op=op)


def alto_dio(D, z):
    return round(D["zocalo"] + D["escala"] * D["estiraY"] * (z - D["hmin"]), 3)


YC = f"{R}/atlas/mapas/yc_pip.jpg"
LY = {k: v["uv"] for k, v in json.load(open(os.path.join(AQUI, "mapas", "yc_lugares.json"), encoding="utf-8")).items()}


# ====================================================================== TOMAS (pendientes de timeline.json)


_AMJ = json.load(open(os.path.join(AQUI, "mapas", "afin_mojave.json"), encoding="utf-8"))["_M"]


def uv_mj(x, y):
    """coordenadas de WastelandNV (FalloutNV.esm) → u, v del mapa del Pip-Boy del Mojave (afín de los marcadores)."""
    return [round(x * _AMJ[0][0] + y * _AMJ[1][0] + _AMJ[2][0], 5), round(x * _AMJ[0][1] + y * _AMJ[1][1] + _AMJ[2][1], 5)]


SL = DIO("searchlight")
PUEBLO_SL = MF + "searchlight_pueblo.glb"


# ====================================================================== T1 · p15_1..p15_3 · Campamento Searchlight (~43 s)
# «En Campamento Searchlight, en New Vegas, hay una iglesia. En el sótano, vigiladas por dos gecos dorados, hay una caja con tres
# granadas que llevan una cruz blanca pintada. Son las únicas de todo el juego. / Solo aparecen si … elegiste el rasgo Yermo
# Salvaje. Sin él, en esa caja encuentras dos minibombas nucleares, y te vas contento sin saber lo que te perdiste. / Cuando la
# lanzas, no estalla como una granada. Estalla como una bomba atómica: ochocientos de daño de explosión. Es un homenaje a la Santa
# Granada de Antioquía de los Monty Python.»
# Mapa del Pip-Boy con desenfoque → «Searchlight»: brota el pueblo con su relieve REAL (diorama, ~13 s) y sus edificios del juego →
# «iglesia»: la cámara baja a ras de la iglesia (wastelandchurch01, la del letrero nv_sign_churchsl del .esm) → ★ «En el sótano»:
# la iglesia se DESPEGA del suelo como una tapa y se queda flotando: debajo, en la penumbra, los dos gecos dorados del juego
# custodian la caja → «tres granadas … cruz blanca»: salen de la caja y dan vueltas en el aire con un destello blanco → «únicas»: el
# pueblo se hunde y las MISMAS tres granadas crecen sobre el mapa plano → «Sin él»: se hunden y suben dos minibombas → «lo que te
# perdiste»: vuelven como fantasmas → «Cuando la lanzas»: la del centro vuela en arco al este, cae y late (no estalla como granada)
# → ★ «Estalla»: destello, onda y hongo nuclear sobre el mapa, contador 0 → 800 → el hongo se apaga.
def _T1():
    k = ("p15_1", "p15_2", "p15_3")
    g0, g1 = F(k[0]) - M, E(k[2]) + .9 + M
    tSL = W(k[0], "searchlight"); tIgl = W(k[0], "iglesia"); tSot = W(k[0], "sotano"); tGec = W(k[0], "gecos")
    tCaja = W(k[0], "caja"); tTres = W(k[0], "tres"); tCruz = W(k[0], "cruz"); tUni = W(k[0], "unicas")
    tSolo = W(k[1], "solo"); tRasgo = W(k[1], "rasgo"); tSin = W(k[1], "sin"); tCaja2 = W(k[1], "caja"); tDos = W(k[1], "dos"); tPerd = W(k[1], "perdiste")
    tLanz = W(k[2], "lanzas"); tNo = W(k[2], "no"); tEst = W(k[2], "estalla", 1); tBomba = W(k[2], "bomba")
    tOch = W(k[2], "ochocientos"); tHom = W(k[2], "homenaje"); tMonty = W(k[2], "monty")
    tSube, tLleno = tSL - .1, tSL + 1.1
    tBaja = round(tUni + .6, 3)                                    # el pueblo se hunde con «únicas»: 13 s de diorama
    CEN = SL["uv"]
    CH = uv_mj(23650.8, -98336.0)                                 # wastelandchurch01 de Searchlight (FalloutNV.esm, z 6864)
    YI = alto_dio(SL, 6864)
    BOOM = [round(CH[0] + .034, 5), round(CH[1] + .012, 5)]       # el desierto al este del pueblo, ya en el mapa plano
    ES = SL["escala"]
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja - .4, 1], [tBaja + .6, 0]]
    OPD = [[tSube - .05, 0], [tSube + .4, 1], [tBaja + .3, 1], [tBaja + .7, 0]]
    ZM = [[tBaja - .2, 1], [tBaja + .9, 12]]                       # lo que queda sobre el mapa plano crece ×12 al hundirse el pueblo
    c = [MAPA()]
    c.append(capa_dio(SL, REL, OPD, [[tSube + .3, 0], [tLleno + .4, .85], [tBaja - .4, .85], [tBaja, 0]]))
    c.append(polvo(tSube + .1, 1.1, poligono=SL["pol"], n=80, trozos=10, tam=.5, vel=.5, sube=.6, color="#a98f74", op=.5, semilla=15))
    OPP = [[tSube + .2, 1], [tBaja - .3, 1], [tBaja + .2, 0]]
    # el pueblo SIN su iglesia + la iglesia sola (la misma .glb, mismo origen): así la iglesia se despega como una tapa.
    # `decorado`: rodean a la cámara (el origen de las dos es el centro del pueblo, no la iglesia)
    c.append(dict(tipo="modelo", gltf=PUEBLO_SL, u=CEN[0], v=CEN[1], escala=ES, estiraY=SL["estiraY"], nivel=0, giro=0, mancha=False,
                  oculta="wastelandchurch", t0=tSube + .2, t1=tBaja + .3, entra="sube", op=OPP, decorado=True))
    LEV = [[tSot - .2, 0], [tSot + .9, .5], [tUni - .3, .5], [tBaja - .3, 0]]
    c.append(dict(tipo="modelo", gltf=PUEBLO_SL, u=CEN[0], v=CEN[1], escala=ES, estiraY=SL["estiraY"], nivel=0, giro=0, mancha=False,
                  oculta="^(?!wastelandchurch)", t0=tSube + .2, t1=tBaja + .3, entra="sube", op=OPP, dy=LEV, decorado=True))
    # la penumbra del sótano y su luz dorada; los gecos dorados del juego, de pie, a los lados de la caja
    c.append(dict(tipo="luz", u=CH[0], v=CH[1], dy=.12, color="#ffcf6a", dist=.6, decae=2,
                  intensidad=[[tSot, 0], [tSot + .8, 2.5], [tBaja - .4, 2.5], [tBaja, 0]]))
    for i, (du, dv, g) in enumerate(((-.0013, .0004, 25), (.0013, -.0002, 250))):
        t0 = round(tGec - .25 + .2 * i, 3)
        c.append(dict(tipo="modelo", gltf=MF + "gecko_dorado.glb", u=round(CH[0] + du, 5), v=round(CH[1] + dv, 5), alto=.11, giro=g,
                      t0=t0, t1=round(tBaja + .1, 3), entra="sube", mancha=.16, manchaNegra=True, sombraSol=False,
                      op=[[t0, 0], [t0 + .2, 1], [tBaja - .4, 1], [tBaja, 0]], **({"ancla": "gecos"} if i == 0 else {})))
    c.append(dict(tipo="modelo", gltf=MF + "caja_municion.glb", u=CH[0], v=CH[1], ancho=.09, giro=15, t0=round(tSot + .2, 3),
                  t1=round(tBaja + .1, 3), entra="sube", mancha=.55, manchaNegra=True, sombraSol=False,
                  op=[[tSot + .2, 0], [tSot + .6, 1], [tBaja - .4, 1], [tBaja, 0]], ancla="caja"))   # su mancha = la penumbra del sótano
    # ★ las tres granadas sagradas salen de la caja y dan vueltas en el aire; con el pueblo hundido crecen sobre el mapa;
    # «sin él» se hunden y suben dos minibombas; «lo que te perdiste» vuelven como fantasmas; la del centro es la que se lanza
    tTiro, tCae = round(tLanz - .1, 3), round(tNo + .25, 3)
    MED = [round((CH[0] + BOOM[0]) / 2, 5), round((CH[1] + BOOM[1]) / 2, 5)]
    def orbita(fase, ta, tb):                                    # giran alrededor de la caja como un halo; el radio crece con el mapa
        ks, t = [], ta
        while t < tb + 1e-6:
            r = float(np.interp(t, [tBaja - .2, tBaja + .9], [.0009, .0055]))
            a = math.radians(fase + 100 * (t - ta))
            ks.append([round(t, 3), round(CH[0] + r * math.cos(a), 5), round(CH[1] + r * math.sin(a) * .9, 5)])
            t += .25
        return ks
    for i in range(3):
        t0 = round(tTres - .1 + .15 * i, 3)
        alto_ = .16 + .015 * (i == 1)
        DY = [[t0, .03], [t0 + .7, alto_], [tBaja - .2, alto_], [tBaja + .9, .5], [tSin, .5], [round(tCaja2 + .1, 3), .05], [tPerd - .3, .05],
              [tPerd + .3, .5]]
        OP = [[t0, 0], [t0 + .25, 1], [tCaja2 - .4, 1], [tCaja2 - .05, 0], [tPerd - .3, 0], [tPerd + .1, .45]]
        if i == 1:
            DY += [[tTiro, .5], [round((tTiro + tCae) / 2, 3), 2.6], [tCae, .12]]
            OP += [[tTiro - .3, .45], [tTiro, 1], [tEst - .05, 1], [tEst + .05, 0]]
            CAM = orbita(120 * i, t0, tTiro) + [[round((tTiro + tCae) / 2, 3), *MED], [tCae, *BOOM]]
            t1_ = round(tEst + .05, 3)
            TU = [[t0, 0], [tTiro, 360 * (tTiro - t0) / 9.0], [tCae, 360 * (tTiro - t0) / 9.0 + 540]]
        else:
            OP += [[tLanz - .4, .45], [tLanz - .1, 0]]
            t1_ = round(tLanz, 3)
            CAM = orbita(120 * i, t0, t1_)
            TU = [[t0, 40 * i], [t1_, 40 * i + 360 * (t1_ - t0) / 9.0]]
        GR = dict(tipo="modelo", gltf=MF + "arma_granada_sagrada.glb", u=CAM[0][1], v=CAM[0][2], ancho=.06, mancha=False,
                  sombraSol=False, dy=DY, tumba=TU, zoom=ZM, op=OP, camina=CAM, frente=0)
        # 20-dic (revisor): con op 0 seguían viéndose junto a las minibombas → fuera de verdad: dos tramos
        c.append(dict(GR, t0=t0, t1=round(tCaja2 - .03, 3), **({"ancla": "granadas"} if i == 1 else {})))
        c.append(dict(GR, t0=round(tPerd - .3, 3), t1=t1_, vuelve="la MISMA granada sagrada, como fantasma"))
    c.append(dict(tipo="luz", u=CH[0], v=CH[1], dy=.22, color="#ffffff", dist=1.0, decae=1.8,
                  intensidad=[[tTres, 0], [tTres + .5, .8], [tCruz - .05, .8], [tCruz + .25, 1.8], [tCruz + 1.0, 1.0], [tBaja - .3, 1.0], [tBaja, 0]]))
    c.append(dict(tipo="luz", u=CH[0], v=CH[1], dy=1.2, color="#ffffff", dist=7, decae=1.5,
                  intensidad=[[tBaja + .3, 0], [tBaja + .9, 18], [tCaja2 - .1, 18], [tCaja2 + .3, 0], [tPerd, 0], [tPerd + .4, 8], [tLanz, 8], [tLanz + .3, 0]]))
    c.append(dict(tipo="region", poligono=circulo(CH, .006, 36), color="#e8ffe8", borde="#ffffff", elev=.03, opMax=.22,      # «Solo aparecen si…»:
                  crecer=[tSolo - .1, tSolo + .9], op=[[tSolo - .1, 0], [tSolo + .3, 1], [tSin, 1], [tSin + .5, 0]]))    # el círculo de la condición
    for i, du in enumerate((-.0035, .0035)):
        t0 = round(tCaja2 - .15 + .2 * i, 3)
        c.append(dict(tipo="modelo", gltf=MF + "minibomba.glb", u=round(CH[0] + du, 5), v=CH[1], ancho=.04, zoom=12, mancha=False,
                      sombraSol=False, t0=t0, t1=round(tPerd + .1, 3), dy=[[t0, .05], [t0 + .6, .45], [tPerd - .4, .45], [tPerd, .05]],
                      giro=[[t0, 90], [tPerd, 90 + 120 * (tPerd - t0) / 3.0]],
                      op=[[t0, 0], [t0 + .25, 1], [tPerd - .4, 1], [tPerd, 0]], **({"ancla": "minibombas"} if i == 0 else {})))
    c.append(dict(tipo="luz", u=CH[0], v=CH[1], dy=1.0, color=ACIDO, dist=6, decae=1.6,
                  intensidad=[[tDos - .2, 0], [tDos + .4, 16], [tPerd - .4, 16], [tPerd, 0]]))
    # «no estalla como una granada»: cae al este y late tres veces
    c.append(polvo(tCae, .6, poligono=circulo(BOOM, .004, 12), n=14, trozos=0, tam=.35, vel=.3, sube=.15, color="#a98f74", op=.5, semilla=4))
    c.append(dict(tipo="luz", u=BOOM[0], v=BOOM[1], dy=.4, color="#ffffff", dist=3, decae=1.6,
                  intensidad=[[tCae, 0], [tCae + .3, 9], [tCae + .6, 0], [tCae + .9, 12], [tCae + 1.1, 0], [tCae + 1.35, 15], [tEst - .1, 0]]))
    # «Estalla como una bomba atómica»: destello, onda (dos anillos) y hongo sobre el mapa
    c.append(luz_flash(tEst, BOOM, color="#fff4d0", pico=320, y=3))
    c.append(nova(tEst, BOOM, t1=tEst + 1.3, radio=3.2, color="#ffe9a8", cada=1.3, intensidad=40))
    c.append(dict(tipo="hongo_cw", u=BOOM[0], v=BOOM[1], t0=round(tEst, 3), alto=15, radio=5.5, luz=1600, semilla=15, encima=True,
                  op=[[tEst, 0], [tEst + .5, 1], [tHom - .2, 1], [tHom + .5, 0]]))
    # lo que queda: el cráter que brilla y la ceniza que cae sobre el mapa hasta el final
    c.append(dict(tipo="region", poligono=circulo(BOOM, .012, 36), color="#1a120a", borde="#ffb347", elev=.02, opMax=.85,
                  crecer=[tEst, tEst + 1.2], op=[[tEst, 0], [tEst + .5, 1], [g1 - .6, 1], [g1, 0]]))
    c.append(dict(tipo="luz", u=BOOM[0], v=BOOM[1], dy=.3, color="#ff9a3c", dist=4, decae=1.5,
                  intensidad=[[tHom, 0], [tHom + .6, 24], [tMonty, 14], [tMonty + .5, 28], [g1, 0]]))
    c.append(polvo(round(tHom + .2, 3), round(g1 - tHom - .2, 2), poligono=circulo(BOOM, .025, 16), n=220, trozos=0, tam=.26, vel=-.12,
                   sube=2.2, color="#e6ddd0", op=.75, semilla=31))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#0e120a", abajo="#5a6a3a", op=[[tSube + .3, 0], [tLleno, .8], [tBaja, .8], [tBaja + .6, 0]]),
                  niebla=dict(color="#334028", densidad=[[tSube + .2, 0], [tLleno, .02], [tBaja, .02], [tBaja + .6, 0]])))
    cam_ = [cam(g0, CEN[0], round(CEN[1] + .02, 5), 30, 62, 0),
            cam(tSL + .2, CEN[0], CEN[1], 14, 56, -6),
            cam(tLleno + .4, CEN[0], CEN[1], 9, 46, -10),                                   # el pueblo brota
            dict(cam(tIgl + .2, CH[0], CH[1], 3.4, 28, 22), sobre=.05),                     # la iglesia a ras, de 3/4
            dict(cam(tSot + .9, CH[0], CH[1], 3.0, 24, 30), sobre=.05),                     # se despega: debajo, la penumbra
            dict(cam(tGec + .4, CH[0], CH[1], 1.7, 22, 34), sobre=.03),                    # los gecos dorados
            dict(cam(tTres + .5, CH[0], CH[1], .95, 20, 26), sobre=.04),                     # las tres granadas en el aire
            dict(cam(tCruz + .6, CH[0], CH[1], .85, 20, 18), sobre=.04),                    # la cruz blanca, de cerca
            dict(cam(tUni, CH[0], CH[1], 2.0, 26, 24), sobre=.03),
            cam(tBaja + .9, CH[0], CH[1], 5, 40, 10),                                       # el pueblo se hunde: crecen sobre el mapa
            cam(tRasgo, CH[0], CH[1], 4.5, 36, 4),
            cam(tDos + .3, CH[0], CH[1], 4.2, 34, -4),                                      # las minibombas
            cam(tPerd + .2, CH[0], CH[1], 5, 38, -8),
            cam(tLanz + .3, round((CH[0] + MED[0]) / 2, 5), round((CH[1] + MED[1]) / 2, 5), 5.5, 32, -14),                                   # el arco al este
            cam(tCae + .2, BOOM[0], BOOM[1], 6, 30, -18),                                   # cae y late
            dict(cam(tEst + .6, BOOM[0], BOOM[1], 46, 28, -18), sobre=6),                                  # el hongo, con cielo
            dict(cam(tOch + .4, BOOM[0], BOOM[1], 50, 29, -12), sobre=6),
            cam(tHom + 1.1, BOOM[0], round(BOOM[1] - .004, 5), 9, 44, -6),
            cam(g1, MED[0], round(MED[1] + .01, 5), 30, 60, 0)]
    hud = [dict(tipo="zona", t=g0, texto="MOJAVE · CAMPAMENTO SEARCHLIGHT"),
           dict(tipo="marcador", ancla="pueblo", t0=tSL + .4, t1=tIgl - .2, titulo="CAMPAMENTO SEARCHLIGHT"),
           dict(tipo="marcador", ancla="iglesia", t0=tIgl, t1=tSot - .1, titulo="IGLESIA"),
           dict(tipo="marcador", ancla="gecos", t0=tGec + .2, t1=tCaja - .2, titulo="2 GECOS DORADOS", color="#ffd35a", lado="abajo"),
           dict(tipo="marcador", ancla="granadas", t0=tCruz, t1=tUni - .2, titulo="GRANADA FRAG SAGRADA", sub="CRUZ BLANCA PINTADA"),
           dict(tipo="pegatina", slug="granada_cruz", titulo="LA CRUZ BLANCA", t0=tCruz, t1=tUni - .2, xy=(1580, 520), tam=300, giro=4),
           dict(tipo="sello", t0=tUni, t1=tRasgo - .3, l1="LAS ÚNICAS", l2="DE TODO EL JUEGO", color="#e8ffe8", xy=(1480, 300), giro=-7),
           dict(tipo="aviso", t0=tRasgo - .1, t1=tSin - .1, texto="RASGO: YERMO SALVAJE", sub="SIN ÉL NO APARECEN", xy=(960, 190)),
           dict(tipo="marcador", ancla="minibombas", t0=tDos + .3, t1=tPerd - .3, titulo="2 MINIBOMBAS NUCLEARES", color=ACIDO),
           dict(tipo="aviso", t0=tPerd - .1, t1=tLanz - .2, texto="LO QUE TE PERDISTE", xy=(960, 190)),
           dict(tipo="contador", t0=tOch - .3, t1=tHom - .2, de=0, a=800, etiqueta="DE DAÑO · EXPLOSIÓN", xy=(1590, 220)),
           dict(tipo="aviso", t0=tHom, t1=tMonty - .1, texto="HOMENAJE", sub="SANTA GRANADA DE ANTIOQUÍA", xy=(960, 190)),
           dict(tipo="sello", t0=tMonty - .1, t1=g1 - .3, l1="MONTY PYTHON", l2="Y EL SANTO GRIAL", color="#ffe9a8", xy=(1460, 300), giro=-6)]
    toma("T1", g0, g1, c, cam_, hud=hud, sol=[60, 24, -40], ambientacion=True, fondo="#010603", focoRango=.14, near=.005,
         sobreSuelo=.03,
         desenfoque=[[g0, 14], [tSube - .3, 6], [tSube + .3, 4], [tLleno, 3], [tBaja, 3], [tBaja + .9, 5], [tEst + 1, 2.5], [g1 - .8, 3], [g1, 14]],
         estrella=["«En el sótano, vigiladas por dos gecos dorados» → la iglesia del juego se DESPEGA del suelo como una tapa y deja ver "
                   "a los gecos dorados custodiando la caja → principio 3 (revelación: lo escondido debajo)",
                   "«Estalla como una bomba atómica» → la granada vuela en arco, cae, late tres veces sin estallar… y revienta en hongo "
                   "nuclear → principio 8 (ritmo: espera y golpe)"],
         anclas=anclas(pueblo=[*CEN, YI + .5], iglesia=[*CH, YI + .55]))


# ====================================================================== T2 · p14_1..p14_3 · Yermo Capital: el OVNI (~48 s)
# «En Fallout tres, mientras caminas por el Yermo Capital, un platillo volador puede estallar justo encima de tu cabeza. Llueven
# piezas, y entre ellas caen la Lanza de fuego y veinticuatro células de energía alienígena, regadas por el suelo. / Pasa una sola
# vez por partida, en un punto al azar del mapa. El arma puede quedar atorada en lo alto de un tanque de agua, o la recoge
# cualquier enemigo que pase por ahí. Lo mejor es mandar a Albóndiga a buscarla. / Es una variante del bláster alienígena: hace
# veinte de daño menos, pero prende fuego a lo que toca. Y junto al Experimental MIRV, es el arma que más rápido se rompe…»
# Mapa del Pip-Boy de Fallout 3 (norte arriba, sin relieve: FO3 no está instalado) → tú (figura del juego con traje del refugio)
# caminas por el Yermo → el platillo entra volando y revienta JUSTO encima → ★ «Llueven piezas»: estelas de humo que caen en
# abanico y, entre ellas, el arma y las 24 células que se riegan por el suelo (contador) → ★ «un punto al azar del mapa»: la
# cámara sube y un anillo SALTA de punto en punto por todo el mapa (el dado) hasta quedarse → el tanque de agua brota y el arma
# salta a su copa; un saqueador llega y mira arriba; Albóndiga corre y el arma le cae → ★ FICHA DE ARMA (2D nueva): la ficha del
# Pip-Boy se escribe (variante, −20 de daño, fuego, MIRV) mientras el arma arde, y la barra CND se vacía hasta «ROTA».
def _T2():
    k = ("p14_1", "p14_2", "p14_3")
    g0, g1 = F(k[0]) - M, E(k[2]) + .9 + M
    tYer = W(k[0], "yermo"); tCam = W(k[0], "caminas"); tPlat = W(k[0], "platillo"); tEstal = W(k[0], "estallar")
    tEnc = W(k[0], "encima"); tLluev = W(k[0], "llueven"); tLanza = W(k[0], "lanza"); tVein = W(k[0], "veinticuatro")
    tReg = W(k[0], "regadas")
    tPasa = W(k[1], "pasa"); tSola = W(k[1], "sola"); tAzar = W(k[1], "azar"); tMapa = W(k[1], "mapa"); tArma = W(k[1], "arma")
    tAto = W(k[1], "atorada"); tAlto = W(k[1], "alto"); tTanq = W(k[1], "tanque"); tRec = W(k[1], "recoge"); tEnem = W(k[1], "enemigo")
    tAlb = W(k[1], "albondiga"); tBusc = W(k[1], "buscarla")
    tVar = W(k[2], "variante"); tBla = W(k[2], "blaster"); tVei = W(k[2], "veinte"); tPren = W(k[2], "prende")
    tExp = W(k[2], "experimental"); tRap = W(k[2], "rapido"); tRomp = W(k[2], "rompe")
    S = [.612, .642]                                               # el Yermo abierto entre Springvale y el Super-Duper Mart
    TW = [round(S[0] + .007, 5), round(S[1] - .004, 5)]           # el tanque de agua
    LZ0 = [round(S[0] + .004, 5), round(S[1] + .002, 5)]          # donde cae el arma
    c = [MAPA(textura=YC)]
    # tú, caminando por el Yermo (figura del juego, de 3/4): caminas, te frenas con el estallido, vas al arma y miras las células
    T0 = [round(S[0] - .012, 5), round(S[1] + .004, 5)]
    CTU = [[tCam - .3, *T0], [round(tYer + .3, 3), round(S[0] - .0015, 5), round(S[1] + .0005, 5)], [round(tEnc + .4, 3), round(S[0] - .0025, 5), round(S[1] + .001, 5)],
           [round(tLanza + .3, 3), round(LZ0[0] - .003, 5), round(LZ0[1] + .0006, 5)]]   # 20-dic (revisor): sin patinar en los planos cercanos
    c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "errante_refugio.glb", u=T0[0], v=T0[1],
                  escala=ESC_H, nivel=0, mancha=.35, manchaNegra=True, frente=180, t0=tCam - .5, t1=tPasa + .3, camina=CTU, posa="tú, quieto: miras el cielo y luego el botín",
                  op=[[tCam - .5, 0], [tCam - .2, 1], [tPasa - .2, 1], [tPasa + .3, 0]], ancla="tu"))
    # el platillo entra volando desde el noreste y revienta justo encima
    PL0 = [round(S[0] + .09, 5), round(S[1] - .07, 5)]
    c += vuelo(MF + "ovni_estrellado.glb", [[tPlat - .4, *PL0, 7.0], [tEnc, S[0], S[1], 3.0]], 0, ancho=1.6, sombraSol=False,
               sombra=(0, 2.4), t0=tPlat - .4, t1=tEnc + .1, tumba=[[tPlat - .4, -8], [tEstal, 6], [tEnc, -10]],
               op=[[tPlat - .4, 0], [tPlat - .1, 1], [tEnc, 1], [tEnc + .08, 0]], ancla="platillo")
    c.append(dict(tipo="luz", u=S[0], v=S[1], dy=3.0, color=ACIDO, dist=4, decae=1.5,
                  intensidad=[[tPlat - .2, 0], [tPlat + .3, 12], [tEnc, 14], [tEnc + .05, 0]]))
    c.append(luz_flash(tEnc, S, color="#c8ffd0", pico=280, y=3.5))
    c.append(dict(tipo="luz", u=S[0], v=S[1], dy=3.0, color=ACIDO, dist=9, decae=1.3,                  # el resplandor verde se apaga
                  intensidad=[[tEnc, 0], [tEnc + .1, 60], [tEnc + 1.4, 0]]))
    # 20-dic (revisor 3): el platillo ESTALLA (fogonazo con rayos + chispas verdes con gravedad), no se apaga
    c.append(dict(tipo="chispas_e1", u=S[0], v=S[1], dy=3.0, radio=.6, t0=round(tEnc - .02, 3), t1=round(tEnc + .5, 3), ritmo=70, vel=[2, 5],
                  apertura=.8, grav=6, vida=[.6, 1.4], tam=.28, color="#d8ffe0", color2="#3cff6e", luz=30, dyLuz=3.0, destello=2.6, semilla=21))
    # ★ llueven piezas: estelas de humo en abanico desde el punto del estallido
    r_ = __import__("random").Random(14)
    for i in range(7):
        a = math.radians(i * 360 / 7 + r_.uniform(-15, 15)); dd = r_.uniform(.012, .022)
        fin = [round(S[0] + dd * math.cos(a), 5), round(S[1] + dd * math.sin(a), 5)]
        ta = round(tLluev - .3 + .15 * i, 3); tb = round(ta + 1.1, 3)
        c.append(dict(tipo="estela_ast", pts=[[ta, S[0], S[1], 3.0], [round((ta + tb) / 2, 3), round((S[0] + fin[0]) / 2, 5), round((S[1] + fin[1]) / 2, 5), 2.6], [tb, *fin, .05]],
                      color="#6a706c", ancho=.025, guion=.35, cola=.45, cabeza=True, tamCabeza=.2, op=[[ta, .75], [tb, .75], [tb + .25, 0]]))
        c.append(polvo(tb, .7, poligono=circulo(fin, .0008, 8), n=10, trozos=0, tam=.3, vel=.5, sube=.3, color="#8a8270", op=.55, semilla=70 + i))
    c.append(polvo(tLluev + .8, 1.4, poligono=circulo(S, .012, 20), n=20, trozos=8, tam=.2, vel=.5, sube=.3, color="#6f7a68", op=.35, semilla=14))
    # el arma (la Lanza de fuego = el bláster alienígena del juego) cae, salta a la copa del tanque y al final le cae a Albóndiga
    TOP = 1.62
    DOG = [round(TW[0] - .016, 5), round(TW[1] + .011, 5)]          # fuera de las patas del tanque (1 u)
    # (una capa por tramo, `vuelve`: los tramos quietos no son minis que posan, son el objeto en su sitio)
    BL = MF + "arma_blaster_alien.glb"
    tH0, tB0 = round(tAto - .2, 3), round(tBusc - .1, 3)
    c.append(dict(tipo="modelo", gltf=BL, u=LZ0[0], v=LZ0[1], ancho=.32, mancha=.3, manchaNegra=True, sombraSol=False, giro=30, dy=.06,
                  t0=round(tLanza - .2, 3), t1=tH0, entra="cae", ancla="lanza"))
    c.append(dict(tipo="modelo", gltf=BL, u=LZ0[0], v=LZ0[1], ancho=.32, mancha=False, sombraSol=False, frente=0, t0=tH0, t1=tAlto,
                  camina=[[tH0, *LZ0], [tAlto, *TW]], dy=[[tH0, .06], [round((tH0 + tAlto) / 2, 3), TOP + .7], [tAlto, TOP]],
                  vuelve="la MISMA Lanza de fuego salta a la copa del tanque"))
    c.append(dict(tipo="luz", u=TW[0], v=TW[1], dy=TOP + .25, color="#ff8a3a", dist=.9, decae=2,          # la Lanza en la copa se lee naranja
                  intensidad=[[tAlto - .2, 0], [tAlto + .2, 4], [tB0 - .2, 4], [tB0 + .2, 0]]))
    c.append(dict(tipo="modelo", gltf=BL, u=TW[0], v=TW[1], ancho=.32, mancha=False, sombraSol=False, giro=[[tAlto, 0], [tB0, 40]], dy=TOP, ancla="lanza_tanque",
                  t0=tAlto, t1=tB0, vuelve="la MISMA Lanza de fuego, atorada en la copa"))
    c.append(dict(tipo="modelo", gltf=BL, u=TW[0], v=TW[1], ancho=.32, mancha=.3, manchaNegra=True, sombraSol=False, frente=0, t0=tB0,
                  t1=round(tBusc + .6, 3), camina=[[tB0, *TW], [round(tBusc + .6, 3), *DOG]], dy=[[tB0, TOP], [tBusc + .6, .12]],
                  vuelve="la MISMA Lanza de fuego cae junto a Albóndiga"))
    c.append(dict(tipo="modelo", gltf=BL, u=DOG[0], v=DOG[1], ancho=.32, mancha=.3, manchaNegra=True, sombraSol=False,
                  t0=round(tBusc + .6, 3), t1=round(tRomp + .5, 3), dy=.08, giro=[[tVar, 0], [tRomp, 120]],
                  op=[[tRomp + .15, 1], [tRomp + .45, 0]], ancla="lanza2", vuelve="la MISMA Lanza de fuego, ya con su ficha"))
    c.append(dict(tipo="luz", u=LZ0[0], v=LZ0[1], dy=.4, color="#ff8a3a", dist=1.6, decae=1.6,
                  intensidad=[[tLanza, 0], [tLanza + .4, 10], [tAto - .2, 10], [tAto, 0]]))
    # las 24 células alienígenas caen y se riegan por el suelo
    rc = __import__("random").Random(24); CEL = []
    YO = [round(LZ0[0] - .003, 5), round(LZ0[1] + .0006, 5)]
    while len(CEL) < 24:
        p_ = [round(S[0] + rc.uniform(-.011, .013), 5), round(S[1] + rc.uniform(-.010, .010), 5)]
        if math.dist(p_, YO) > .003 and all(math.dist(p_, q) > .0018 for q in CEL):
            CEL.append(p_)
    for i, p_ in enumerate(CEL):
        t0 = round(tVein - .1 + .058 * i, 3)
        c.append(dict(tipo="modelo", gltf=MF + "celula_alien.glb", u=p_[0], v=p_[1], ancho=.035, giro=rc.randint(0, 359), tumba=90, mancha=False,
                      sombraSol=False, t0=t0, t1=round(tPasa + .3, 3), entra="cae", dy=.015,
                      op=[[t0, 1], [tPasa - .2, 1], [tPasa + .3, 0]], **({"ancla": "celulas"} if i == 3 else {})))
    c.append(dict(tipo="luz", u=S[0], v=S[1], dy=.4, color="#7ff0ff", dist=3, decae=1.5,
                  intensidad=[[tVein, 0], [tVein + 1.6, 9], [tPasa - .2, 9], [tPasa + .3, 0]]))
    # ★ «un punto al azar del mapa»: el anillo salta de punto en punto por todo el mapa (el dado) y se queda donde cayó el platillo
    AZ = [[.40, .50], [.68, .48], [.47, .61], [.72, .57], [.37, .56], [.60, .60], S]
    dt = (tMapa - tSola) / (len(AZ) - 1)
    for i, p_ in enumerate(AZ):
        ta = round(tSola + dt * i, 3); tb = round(ta + dt, 3) if i < len(AZ) - 1 else round(tMapa + .6, 3)
        # 20-dic (revisor 2): anillo (borde claro, relleno ≤ .15) chico y dentro del mapa encuadrado, no disco
        c.append(dict(tipo="region", poligono=circulo(p_, .012, 24), color="#3cff6e", borde="#eaffea", elev=.05, opMax=.15,
                      crecer=[ta, ta + .25], op=[[ta, 0], [ta + .08, 1], [tb - .05, 1], [tb + .05, 0]],
                      **({"ancla": "azar"} if i == len(AZ) - 1 else {})))
    # el tanque de agua brota; el saqueador llega y mira arriba; Albóndiga corre a buscarla
    c.append(dict(tipo="modelo", gltf=MF + "tanque_agua.glb", u=TW[0], v=TW[1], alto=TOP, giro=20, mancha=.9, manchaNegra=True,
                  t0=round(tAto - .5, 3), t1=round(tBusc + 1.3, 3), entra="sube", op=[[tAto - .5, 1], [tBusc + .7, 1], [tBusc + 1.2, 0]]))
    RAI0 = [round(TW[0] - .022, 5), round(TW[1] + .006, 5)]; RAI1 = [round(TW[0] - .0075, 5), round(TW[1] + .0025, 5)]
    c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "saqueador_pie.glb", u=RAI0[0], v=RAI0[1], escala=ESC_H, nivel=0,
                  mancha=.35, manchaNegra=True, frente=180, t0=round(tRec - .3, 3), t1=round(tBusc + 1.0, 3),
                  camina=[[tRec - .2, *RAI0], [round(tEnem + .6, 3), *RAI1], [round(tAlb - .2, 3), round(RAI1[0] + .0008, 5), round(RAI1[1] - .0012, 5)], [round(tBusc + 1.0, 3), round(TW[0] + .004, 5), round(TW[1] - .005, 5)]],
                  ancla="enemigo"))
    DOG0 = [round(DOG[0] - .015, 5), round(DOG[1] + .002, 5)]; DOGF = [round(DOG[0] - .012, 5), round(DOG[1] + .001, 5)]   # 20-dic: llega hacia +u → mira el arma
    c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "perro_albondiga.glb", u=DOG0[0], v=DOG0[1], escala=ESC_H, nivel=0,
                  mancha=.3, manchaNegra=True, frente=180, t0=round(tAlb - .4, 3), t1=g1,
                  camina=[[tAlb - .2, *DOG0], [round(tBusc + .4, 3), *DOGF]],
                  posa="Albóndiga, quieto a un lado, mira el arma", op=[[tAlb - .4, 0], [tAlb - .1, 1], [g1 - .6, 1], [g1, 0]], ancla="perro"))
    # «prende fuego a lo que toca»: el arma arde; «se rompe»: chispazo y se deshace en piezas
    c.append(dict(tipo="fuego", puntos=[[DOG[0], DOG[1], .3]], llamas=4, chispas=16, humo=2, semilla=14, haloEncima=True,
                  op=[[tPren - .2, 0], [tPren + .3, 1], [tRomp + .3, 1], [tRomp + .9, 0]]))
    c.append(polvo(tRomp + .1, .9, poligono=circulo(DOG, .002, 10), n=34, trozos=0, tam=.25, vel=.6, sube=.4, color="#9fffb0", op=.6, semilla=31))
    c.append(dict(tipo="luz", u=DOG[0], v=DOG[1], dy=.5, color="#9fffb0", dist=2, decae=1.6,
                  intensidad=[[tRomp - .05, 0], [tRomp + .08, 40], [tRomp + .6, 0]]))
    cam_ = [cam(g0, .55, .6, 46, 62, 0),
            cam(tCam + .2, S[0], round(S[1] + .01, 5), 18, 56, -4),
            cam(tYer + .4, round(S[0] - .006, 5), S[1], 3.6, 30, 14),
            cam(tPlat - .1, round(S[0] - .003, 5), round(S[1] + .002, 5), 4.2, 30, 16),                        # tú caminando, de 3/4
            dict(cam(tPlat + .4, round(S[0] + .03, 5), round(S[1] - .022, 5), 14, 28, 18), sobre=3.5),         # el platillo entra (con cielo)
            dict(cam(tEnc + .2, S[0], S[1], 12, 26, 12), sobre=2.8),                                            # revienta encima
            cam(tLluev + .6, S[0], S[1], 9, 32, 4),                                           # llueven piezas
            cam(tLanza + .3, LZ0[0], LZ0[1], 3.2, 30, -10),                                   # la Lanza de fuego
            cam(tVein + .8, S[0], S[1], 5.5, 42, -14),                                        # las 24 células
            cam(tReg + .4, S[0], S[1], 4.4, 26, -20),                                         # regadas por el suelo, a ras
            cam(tSola + .2, .55, .52, 70, 64, 0),                                             # el mapa entero: el dado
            cam(tMapa + .3, S[0], S[1], 30, 60, 0),
            dict(cam(tAto, TW[0], TW[1], 11, 30, 12), sobre=TOP * .6),                                             # el tanque de agua
            dict(cam(tTanq + .3, TW[0], TW[1], 10, 27, 18), sobre=TOP * .6),                                       # el arma en la copa (de abajo)
            dict(cam(tEnem + .3, round(TW[0] - .006, 5), TW[1], 9, 30, 10), sobre=TOP * .5),                      # el saqueador llega
            cam(tAlb + .3, round(TW[0] - .007, 5), round(TW[1] + .006, 5), 6, 32, 0),          # Albóndiga corre
            cam(tBusc + .7, round(DOG[0] - .006, 5), DOG[1], 3.8, 26, -6),
            cam(tVar + .4, round(DOG[0] - .005, 5), DOG[1], 3.2, 28, -14),                    # el arma con su ficha; Albóndiga la mira
            cam(tPren + .3, round(DOG[0] - .004, 5), DOG[1], 3.0, 28, -20),
            cam(tRomp + .4, round(DOG[0] - .005, 5), DOG[1], 3.4, 30, -24),
            cam(g1, DOG[0], round(DOG[1] + .006, 5), 16, 56, -6)]
    hud = [dict(tipo="zona", t=g0, texto="FALLOUT 3 · YERMO CAPITAL"),
           dict(tipo="anio", t=g0, valor=2277),
           dict(tipo="marcador", ancla="tu", t0=tCam + .2, t1=tPlat - .2, titulo="TÚ"),
           dict(tipo="marcador", ancla="platillo", t0=tPlat + .5, t1=tEnc - .2, titulo="PLATILLO VOLADOR", color=ACIDO),
           dict(tipo="aviso", t0=tLluev - .1, t1=tLanza - .1, texto="LLUEVEN PIEZAS", sub="DEL PLATILLO", xy=(960, 190)),
           dict(tipo="marcador", ancla="lanza", t0=tLanza + .2, t1=round(max(tVein - .2, tLanza + 1.8), 3), titulo="LANZA DE FUEGO", color="#ff9a4a"),
           dict(tipo="contador", t0=tVein - .2, t1=tPasa - .2, de=0, a=24, etiqueta="CÉLULAS DE ENERGÍA ALIENÍGENA", xy=(1480, 220)),
           dict(tipo="aviso", t0=tSola - .2, t1=tMapa + .4, texto="UNA SOLA VEZ POR PARTIDA", sub="EN UN PUNTO AL AZAR", xy=(960, 190)),
           dict(tipo="marcador", ancla="lanza_tanque", t0=tTanq - .2, t1=tRec - .2, titulo="ATORADA EN EL TANQUE DE AGUA", largo=150, sube=34),
           dict(tipo="marcador", ancla="enemigo", t0=tEnem, t1=tAlb - .3, titulo="CUALQUIER ENEMIGO", color=ROJO),
           dict(tipo="marcador", ancla="perro", t0=tAlb + .1, t1=tVar - .3, titulo="ALBÓNDIGA", sub="¡BÚSCALA!", lado="abajo"),
           dict(tipo="ficha_arma", t0=tVar - .1, t1=g1 - .4, titulo="LANZA DE FUEGO", xy=(1290, 190), rompe=tRomp,
                filas=[(tBla, "VARIANTE DEL", "BLÁSTER ALIENÍGENA", None), (tVei, "DAÑO", "80 · BLÁSTER 100", AMBAR),
                       (tPren, "EFECTO", "PRENDE FUEGO", "#ff9a4a"), (tExp, "SE ROMPE IGUAL QUE", "EXPERIMENTAL MIRV", None)],
                cnd=[[tVar, 1], [tExp, .7], [tRap, .45], [tRomp, 0]], sello="ROTA")]
    toma("T2", g0, g1, c, cam_, hud=hud, sol=[50, 30, -60], ambientacion=True, fondo="#010603", focoRango=.14, near=.01,
         desenfoque=[[g0, 14], [tYer, 6], [tCam, 3], [tSola, 4], [tMapa + .4, 4], [tAto, 3], [g1, 12]],
         estrella=["«Llueven piezas, y entre ellas caen la Lanza de fuego y veinticuatro células» → el platillo revienta encima de ti, "
                   "las piezas caen en abanico con su estela de humo y las 24 células se riegan por el suelo → principio 2 (acción continua)",
                   "«en un punto al azar del mapa» → un anillo SALTA de punto en punto por todo el Yermo Capital, como un dado, y se queda "
                   "donde cayó → principio 7 (exageración: el azar se ve)",
                   "«es el arma que más rápido se rompe» → la ficha del Pip-Boy se escribe y su barra CND se vacía hasta ROTA mientras el arma "
                   "arde → principio 1 (anticipación: la barra avisa antes del golpe)"],
         anclas=anclas(tanque=[round(TW[0] + .002, 5), TW[1], TOP * .55]))


JB = DIO("jacobstown")
PUEBLO_JB = MF + "jacobstown_pueblo.glb"


# ====================================================================== T3 · p13_1..p13_3 · Jacobstown: Lily y su espada (~39 s)
# «En Jacobstown, el refugio de los supermutantes en la montaña, vive Lily: una abuela nightkin que se puede unir a ti como
# compañera. / Su espada es el rotor de un vertibird, atado a un palo con correas de cuero. Si le preguntas, te cuenta que lo sacó
# de un vertibird derribado cerca de Klamath, el pueblo de Fallout dos, y que Leo le enseñó a armarla. / Con ella, a veces tumba al
# enemigo de un golpe. Y no hay forma de quitársela: no sale de su inventario, y si la matas, la espada no aparece en su cadáver.
# Solo existe en sus manos.»
# Mapa del Pip-Boy → «Jacobstown»: brota la montaña NEVADA con su relieve real y el pueblo del juego (~14 s de diorama) → «vive
# Lily»: la nightkin aparece parpadeando como con su Stealth Boy, de pie junto al hostal → ★ «Su espada es el rotor de un
# vertibird»: la espada se eleva sobre ella y GIRA como un rotor, cada vez más rápido, y baja frenando a su lado («atado a un
# palo con correas») → el pueblo se hunde; ★ «lo sacó de un vertibird derribado cerca de Klamath»: la cámara sube al borde norte
# del mapa, el casco del vertibird humea donde se acaba el papel y el rotor viaja por una ruta hasta Jacobstown → «Con ella, a
# veces tumba al enemigo de un golpe»: Lily (mini) contra un saqueador: golpe y cae → «si la matas»: Lily cae y la espada se
# deshace en chispas: «CADÁVER: SIN ESPADA».
def _T3():
    k = ("p13_1", "p13_2", "p13_3")
    g0, g1 = F(k[0]) - M, E(k[2]) + .9 + M
    tJac = W(k[0], "jacobstown"); tRef = W(k[0], "refugio"); tVive = W(k[0], "vive"); tLily = W(k[0], "lily"); tAbu = W(k[0], "abuela")
    tUnir = W(k[0], "unir")
    tEsp = W(k[1], "espada"); tRot = W(k[1], "rotor"); tAtado = W(k[1], "atado"); tCorr = W(k[1], "correas"); tPreg = W(k[1], "preguntas")
    tSaco = W(k[1], "saco"); tDerr = W(k[1], "derribado"); tKla = W(k[1], "klamath"); tFo2 = W(k[1], "fallout"); tLeo = W(k[1], "leo")
    tCon = W(k[2], "con"); tTumba = W(k[2], "tumba"); tGolpe = W(k[2], "golpe"); tQuit = W(k[2], "quitarsela"); tInv = W(k[2], "inventario")
    tMatas = W(k[2], "matas"); tApar = W(k[2], "aparece"); tCad = W(k[2], "cadaver"); tSolo = W(k[2], "solo"); tManos = W(k[2], "manos")
    tSube, tLleno = tJac - .1, tJac + 1.1
    tBaja = round(tCorr + .6, 3)                                    # 13,7 s de diorama
    CEN = JB["uv"]; JL = L["jacobstown"]
    LI = [round(CEN[0] + .0060, 5), round(CEN[1] + .0056, 5)]   # 20-dic (revisor 2): a la nieve abierta, a la derecha y delante del letrero       # Lily, en el claro nevado DELANTE del letrero (20-dic: en .0020 quedaba tapada detrás)
    YJ = alto_dio(JB, JB["nivel_centro"])
    ES = JB["escala"]
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja - .4, 1], [tBaja + .6, 0]]
    OPD = [[tSube - .05, 0], [tSube + .4, 1], [tBaja + .3, 1], [tBaja + .7, 0]]
    c = [MAPA()]
    c.append(capa_dio(JB, REL, OPD, [[tSube + .3, 0], [tLleno + .4, .9], [tBaja - .4, .9], [tBaja, 0]], roca="#7a7f86"))
    c.append(polvo(tSube + .1, 1.1, poligono=JB["pol"], n=90, trozos=10, tam=.5, vel=.5, sube=.6, color="#dfe6ea", op=.55, semilla=13))
    c.append(dict(tipo="modelo", gltf=PUEBLO_JB, u=CEN[0], v=CEN[1], escala=ES, estiraY=JB["estiraY"], nivel=0, giro=0, mancha=False,
                  t0=tSube + .2, t1=tBaja + .3, entra="sube", op=[[tSube + .2, 1], [tBaja - .3, 1], [tBaja + .2, 0]], decorado=True))
    # nieve que cae sobre el valle (Jacobstown está nevado en el juego)
    c.append(polvo(tLleno, round(tBaja - tLleno, 2), poligono=circulo(CEN, .006, 16), n=120, trozos=0, tam=.12, vel=-.15, sube=1.6,
                   color="#f4f8fb", op=.6, semilla=7))
    # Lily aparece parpadeando (Stealth Boy de los nightkin), de pie junto al hostal
    OPL = [[tLily - .3, 0], [tLily - .15, .35], [tLily, .05], [tLily + .15, .55], [tLily + .3, .15], [tLily + .55, 1], [tBaja - .3, 1], [tBaja + .1, 0]]
    # (se mueve: da pasos cortos y se vuelve hacia la cámara mientras habla de ella y mira su espada girar)
    # 20-dic (revisor 3): cada paso va HACIA la cámara (+v, algo +u): su rumbo final la deja de cara, no de espaldas
    CL = [[tLily - .3, round(LI[0] - .0002, 5), round(LI[1] - .0005, 5)], [round(tAbu + .4, 3), *LI],
          [round(tUnir + .6, 3), round(LI[0] + .00005, 5), round(LI[1] + .0001, 5)], [round(tRot + .8, 3), round(LI[0] + .0001, 5), round(LI[1] + .0002, 5)],
          [round(tAtado + .6, 3), round(LI[0] + .00015, 5), round(LI[1] + .0003, 5)], [round(tBaja, 3), round(LI[0] + .0002, 5), round(LI[1] + .0004, 5)]]
    c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "lily.glb", u=LI[0], v=LI[1], alto=.26, nivel=0, camina=CL, frente=180,
                  mancha=.2, manchaNegra=True, sombraSol=False, t0=round(tLily - .3, 3), t1=round(tBaja + .1, 3), op=OPL,
                  ancla="lily"))
    # ★ la espada se eleva y GIRA como el rotor de un vertibird, cada vez más rápido; frena y baja a su lado
    tR0, tR1 = round(tEsp - .1, 3), round(tAtado + .2, 3)
    # 20-dic (revisor 3): la espada ya no flota: va EN SU MANO (sigue sus pasos) y da una sola vuelta, como un aspa, en «rotor»
    GR = [[tR0, 0], [tRot - .1, 0], [tRot + .9, 360], [tBaja, 360]]
    HM = (-.00055, .0001)                                            # su mano derecha (mira a +v: la derecha cae en −u)
    c.append(dict(tipo="modelo", gltf=MF + "arma_espada_lily.glb", u=round(LI[0] + HM[0], 5), v=round(LI[1] + HM[1], 5), ancho=.2, mancha=False,
                  sombraSol=False, t0=round(tLily - .3, 3), t1=round(tBaja + .1, 3),
                  camina=[[p_[0], round(p_[1] + HM[0], 5), round(p_[2] + HM[1], 5)] for p_ in CL], frente=180,
                  dy=.1, tumba=72, giro=GR, op=OPL, ancla="espada"))
    c.append(dict(tipo="luz", u=LI[0], v=round(LI[1] + .002, 5), dy=.5, color="#bfe8ff", dist=1.0, decae=1.8,   # su cara y la hoja, con luz
                  intensidad=[[tLily, 0], [tLily + .5, 2.5], [tRot, 3], [tBaja, 3], [tBaja + .5, 0]]))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#0b1418", abajo="#6f8792", op=[[tSube + .3, 0], [tLleno, .8], [tBaja, .8], [tBaja + .6, 0]]),
                  niebla=dict(color="#4c5c66", densidad=[[tSube + .2, 0], [tLleno, .025], [tBaja, .025], [tBaja + .6, 0]])))
    # ★ Klamath: el casco del vertibird humea en el borde norte del mapa y el rotor viaja por su ruta hasta Jacobstown
    VB = [.13, .08]                                                  # hacia el borde noroeste (Klamath queda más allá, en Oregón)
    c.append(dict(tipo="modelo", gltf=MF + "vertibird_suelo.glb", u=VB[0], v=VB[1], ancho=1.9, giro=120, tumba=-18, mancha=2.0,                 # 20-dic: de costado a la cámara manchaNegra=True,
                  t0=round(tSaco - .3, 3), t1=round(tKla + 1.0, 3), entra="cae", posa="el vertibird derribado: chatarra quieta",
                  op=[[tDerr - .4, 1], [tKla + .5, 1], [tKla + 1.0, 0]], ancla="vertibird"))
    c.append(polvo(round(tDerr - .3, 3), round(tKla + 1.0 - tDerr, 2), poligono=circulo([round(VB[0] - .001, 5), round(VB[1] - .001, 5)], .0018, 10), n=70, trozos=0,
                   tam=.9, vel=.15, sube=3.2, color="#8a8580", op=.8, semilla=31))          # columna de humo detrás del casco
    c.append(dict(tipo="fuego", puntos=[[round(VB[0] + .003, 5), VB[1], .28]], llamas=4, chispas=10, humo=4, semilla=5,
                  op=[[tDerr - .3, 0], [tDerr + .2, 1], [tKla + .5, 1], [tKla + 1.0, 0]]))
    RT = [[.14, .11], [.19, .20], JL]                                # 20-dic: la ruta arranca DESPUÉS del casco
    c.append(ruta(RT, round(tKla + .3, 3), 1.6, color="#bfe8ff", ancho=.35, ancla="ruta_rotor", op=[[tKla - .2, 1], [tLeo + .3, 1], [tLeo + .8, 0]]))
    c.append(dict(tipo="modelo", gltf=MF + "arma_espada_lily.glb", u=VB[0], v=VB[1], ancho=.9, mancha=False, sombraSol=False, frente=0,
                  t0=round(tKla + .2, 3), t1=round(tLeo + .7, 3), camina=[[tKla + .3, *VB], [round(tKla + 1.9, 3), *JL]],
                  dy=[[tKla + .3, .8], [tKla + 1.1, 2.0], [tKla + 1.9, .6]], tumba=[[tKla + .3, 90]],
                  op=[[tKla + .2, 0], [tKla + .4, 1], [tLeo + .3, 1], [tLeo + .7, 0]], vuelve="el MISMO rotor, de Klamath a Jacobstown"))
    # Lily (mini) contra un saqueador en el mapa plano: golpe y cae; luego la matas y la espada desaparece
    LM = [round(JL[0] - .002, 5), round(JL[1] + .006, 5)]
    EN0 = [round(LM[0] + .024, 5), round(LM[1] + .01, 5)]; EN1 = [round(LM[0] + .0045, 5), round(LM[1] + .0018, 5)]
    c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "lily.glb", u=LM[0], v=LM[1], escala=round(ESC_H * 1.15, 6), nivel=0,
                  mancha=.45, manchaNegra=True, frente=180, t0=round(tCon - .4, 3), t1=round(tMatas + .1, 3),   # 20-dic: `op` no la borra (malla «tal cual») → corte con puf
                  camina=[[tCon - .2, round(LM[0] - .002, 5), LM[1]], [round(tTumba - .2, 3), *LM], [round(tGolpe + .8, 3), round(LM[0] + .0015, 5), round(LM[1] + .0004, 5)],
                          [round(tQuit + .2, 3), round(LM[0] + .0005, 5), round(LM[1] - .0006, 5)], [round(tInv + .2, 3), round(LM[0] - .0006, 5), round(LM[1] - .0002, 5)],
                          [round(tMatas, 3), round(LM[0] - .0002, 5), round(LM[1] + .0003, 5)], [round(tMatas + .35, 3), round(LM[0] - .0001, 5), round(LM[1] + .0006, 5)]],
                  golpes=[round(tGolpe - .15, 3)],
                  op=[[tCon - .4, 0], [tCon - .1, 1]], vuelve="la MISMA Lily, ya en el mapa plano", ancla="lily2"))
    LMF = [round(LM[0] - .0002, 5), round(LM[1] + .0005, 5)]
    GC = 135                                                         # 20-dic: `frente` no gira un modelo sin `camina`: giro 90 = cae de costado a la cámara
    # 20-dic: el cuerpo desaparecía por `adjuntos=False` (no por `tumba`); cadáver = Lily en el último cuadro de su muerte del juego
    # (2hrdeath, la única que mueve los 56 huesos) y se desploma de lado con `tumba`
    c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "lily_muerta_2hr.glb", u=LMF[0], v=LMF[1], escala=round(ESC_H * 1.15, 6), nivel=0,
                  mancha=.6, manchaNegra=True, giro=GC, t0=round(tMatas + .1, 3), t1=round(tSolo + .4, 3), tumba=[[tMatas + .1, 40], [tMatas + .45, 88]], dy=-.1,   # 20-dic (revisor 4): boca abajo (el brazo de 2hrdeath queda contra el suelo), asentada
                  op=[[tMatas + .1, 1], [tSolo - .1, 1], [tSolo + .4, 0]], posa="Lily muerta, tendida de lado: el cadáver sin espada",
                  vuelve="la MISMA Lily, caída"))
    c.append(polvo(round(tMatas - .1, 3), .35, poligono=circulo(LMF, .0018, 12), n=120, trozos=0, tam=.2, vel=.3, sube=.2, color="#b49a7a", op=.95, vida=.9, semilla=22))   # revisor 5: puf opaco que tapa el cambio de modelo   # el puf tapa el cambio
    CLM = [[tCon - .2, round(LM[0] - .002, 5), LM[1]], [round(tTumba - .2, 3), *LM], [round(tGolpe + .8, 3), round(LM[0] + .0015, 5), round(LM[1] + .0004, 5)],
           [round(tQuit + .2, 3), round(LM[0] + .0005, 5), round(LM[1] - .0006, 5)], [round(tInv + .2, 3), round(LM[0] - .0006, 5), round(LM[1] - .0002, 5)],
           [round(tMatas, 3), round(LM[0] - .0002, 5), round(LM[1] + .0003, 5)]]
    c.append(dict(tipo="modelo", gltf=MF + "arma_espada_lily.glb", u=round(LM[0] + .0022, 5), v=LM[1], ancho=.7, mancha=False, sombraSol=False,
                  camina=[[p_[0], round(p_[1] + .0022, 5), round(p_[2] + .0004, 5)] for p_ in CLM], frente=90,
                  t0=round(tCon - .4, 3), t1=round(tMatas + .1, 3), dy=[[tCon, .42], [tGolpe - .3, .5], [tGolpe, .3], [tGolpe + .5, .42], [tMatas, .42]],
                  giro=[[tCon, 0]], tumba=[[tCon, 75], [tGolpe - .3, 88], [tGolpe, 15], [tGolpe + .5, 72], [tMatas, 72], [tMatas + .5, 0]],
                  op=[[tCon - .4, 0], [tCon - .1, 1]], vuelve="la MISMA espada, en sus manos"))
    c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "khan_2_pie.glb", u=EN0[0], v=EN0[1], escala=ESC_H, nivel=0,
                  mancha=.4, manchaNegra=True, frente=180, t0=round(tCon - .3, 3), t1=round(tGolpe + 1.2, 3),
                  camina=[[tCon - .3, *EN0], [round(tGolpe - .2, 3), *EN1], [round(tGolpe + .4, 3), round(EN1[0] + .004, 5), round(EN1[1] + .0013, 5)], [round(tGolpe + 1.2, 3), round(EN1[0] + .006, 5), round(EN1[1] + .002, 5)]],
                  golpes=[round(tGolpe, 3)], tumba=[[tGolpe, 0], [tGolpe + .5, -90]],
                  op=[[tCon - .3, 0], [tCon, 1], [tGolpe + .7, 1], [tGolpe + 1.2, 0]], ancla="enemigo"))
    c.append(luz_flash(tGolpe, EN1, color="#ffffff", pico=90, y=1.5))
    c.append(polvo(tApar, .9, poligono=circulo(LM, .003, 10), n=20, trozos=0, tam=.07, vel=.5, sube=.5, color="#bfe8ff", op=.3, semilla=21))
    c.append(dict(tipo="luz", u=LM[0], v=round(LM[1] + .003, 5), dy=1.4, color="#e4ecff", dist=2.6, decae=1.8,        # 20-dic (revisor 3): se leen sobre el mapa oscuro
                  intensidad=[[tCon - .4, 0], [tCon, 6], [tSolo + .4, 6], [tSolo + .8, 0]]))
    cam_ = [cam(g0, CEN[0], round(CEN[1] + .03, 5), 34, 62, 0),
            cam(tJac + .3, CEN[0], CEN[1], 16, 56, 6),
            cam(tLleno + .5, CEN[0], CEN[1], 9, 40, 14),                                    # la montaña nevada brota
            dict(cam(tVive, LI[0], LI[1], 2.4, 18, 20), sobre=.2),                          # 20-dic (revisor 3): a la altura de su CARA
            dict(cam(tAbu, LI[0], LI[1], 1.3, 14, 24), sobre=.2),                           # Lily, de 3/4, de cara
            dict(cam(tRot + .3, round(LI[0] + HM[0] * .6, 5), LI[1], 1.1, 14, 28), sobre=.15),   # la espada gira en su mano
            dict(cam(tCorr, round(LI[0] + HM[0], 5), LI[1], .8, 12, 22), sobre=.12),        # la hoja atada al palo, de cerca
            dict(cam(tBaja - .45, round(LI[0] + HM[0], 5), LI[1], .9, 12, 20), sobre=.12),
            cam(tBaja + .7, JL[0], JL[1], 18, 56, 0),
            cam(tSaco - .2, round(VB[0] + .02, 5), round(VB[1] + .03, 5), 14, 46, 0),                                            # el borde norte del mapa
            dict(cam(tDerr + .3, VB[0], VB[1], 5.0, 28, 12), sobre=.4),                        # el vertibird derribado
            dict(cam(tKla + .5, VB[0], VB[1], 5.6, 30, 10), sobre=.4),                         # 20-dic (revisor 3): aguanta hasta «Klamath»
            cam(tKla + 1.3, .16, .15, 24, 50, 0),                                             # el rotor viaja a Jacobstown
            cam(tLeo + .3, JL[0], JL[1], 14, 52, 0),
            cam(tCon + .2, round(LM[0] + .006, 5), LM[1], 4.4, 36, 12),                       # Lily contra el saqueador
            cam(tGolpe + .3, round(LM[0] + .004, 5), LM[1], 3.7, 32, 18),
            dict(cam(tInv, LM[0], LM[1], 3.0, 28, 8), sobre=.1),                            # 20-dic (revisor 4): centrada y de cara
            dict(cam(tMatas, LM[0], LM[1], 3.0, 28, 8), sobre=.1),                                           # la viva se borra sin que la cámara corra
            dict(cam(tMatas + .45, round(LMF[0] - .0022, 5), LMF[1], 2.0, 26, 20), sobre=.05),   # el cuerpo cae hacia −u               # el cadáver, de costado a ras
            dict(cam(tCad + .3, round(LMF[0] - .0022, 5), LMF[1], 2.2, 27, 12), sobre=.05),
            cam(g1, LM[0], round(LM[1] + .01, 5), 16, 56, 0)]
    hud = [dict(tipo="zona", t=g0, texto="MOJAVE · JACOBSTOWN"),
           dict(tipo="anio", t=g0, valor=2281),
           dict(tipo="marcador", ancla="pueblo", t0=tJac + .4, t1=round(min(tVive - .2, g0 + 3.0), 3), titulo="JACOBSTOWN", sub="REFUGIO DE SUPERMUTANTES"),
           dict(tipo="marcador", ancla="lily", t0=tLily + .5, t1=tEsp - .2, titulo="LILY", sub="ABUELA NIGHTKIN · COMPAÑERA", color="#bfe8ff"),
           dict(tipo="pegatina", slug="c_lily", titulo="LILY", t0=tAbu - .1, t1=tRot - .2, xy=(1500, 330), tam=300, giro=-3),   # §R44: su cara
           dict(tipo="marcador", ancla="espada", t0=tRot + .3, t1=tAtado - .1, titulo="ROTOR DE VERTIBIRD", color="#bfe8ff", lado="abajo"),
           dict(tipo="pegatina", slug="a_lilyblade", titulo="LA ESPADA DE LILY", t0=round(tRot + .2, 3), t1=round(tBaja - .1, 3), xy=(1500, 330), tam=320, giro=3),   # §R31: el objeto real, con sus correas
           dict(tipo="aviso", t0=tAtado, t1=tBaja + .2, texto="ATADO A UN PALO", sub="CON CORREAS DE CUERO", xy=(480, 190)),
           dict(tipo="marcador", ancla="vertibird", t0=tDerr, t1=tFo2 - .1, titulo="VERTIBIRD DERRIBADO", sub="CERCA DE KLAMATH", color=AMBAR, lado="arriba", largo=130),
           dict(tipo="aviso", t0=tFo2 - .1, t1=tLeo - .1, texto="KLAMATH", sub="EL PUEBLO DE FALLOUT 2", xy=(960, 190)),
           dict(tipo="aviso", t0=tLeo, t1=tCon - .3, texto="LEO LE ENSEÑÓ A ARMARLA", xy=(960, 190)),
           dict(tipo="marcador", ancla="enemigo", t0=tCon + .3, t1=tGolpe - .1, titulo="ENEMIGO", color=ROJO, lado="abajo"),
           dict(tipo="sello", t0=tGolpe + .1, t1=tQuit - .2, l1="DE UN GOLPE", color="#bfe8ff", xy=(1460, 300), giro=-6),
           dict(tipo="aviso", t0=tQuit, t1=tMatas - .2, texto="NO SALE DE SU INVENTARIO", sub="NI DE SU CADÁVER", xy=(480, 190)),
           dict(tipo="marcador", ancla="lily3", t0=tApar, t1=tSolo - .1, titulo="CADÁVER: SIN ESPADA", color=ROJO, lado="arriba"),
           dict(tipo="pegatina", slug="c_lily", titulo="LILY", t0=round(tApar - .2, 3), t1=round(g0 + 37.9, 3), xy=(380, 330), tam=300, giro=-3),   # 20-dic (Tlacuache, tope 6.ª vuelta): su cara junto al cadáver
           dict(tipo="sello", t0=tSolo, t1=g1 - .3, l1="SOLO EN", l2="SUS MANOS", color="#bfe8ff", xy=(1460, 300), giro=-6)]
    toma("T3", g0, g1, c, cam_, hud=hud, sol=[45, 30, -60], ambientacion=True, fondo="#010603", focoRango=.14, near=.005,
         sobreSuelo=.03,
         desenfoque=[[g0, 14], [tSube - .3, 6], [tSube + .3, 4], [tLleno, 3], [tBaja, 3], [tBaja + .9, 6], [tKla + .6, 5], [tCon, 3], [g1, 12]],
         estrella=["«Su espada es el rotor de un vertibird» → en primer plano, la espada en la mano de Lily da una vuelta completa "
                   "como un aspa de rotor → principio 9 (movimiento secundario: el objeto revela lo que fue)",
                   "«lo sacó de un vertibird derribado cerca de Klamath» → el casco del vertibird humea en el borde del mapa y el rotor viaja "
                   "por su ruta hasta Jacobstown → principio 2 (acción continua: de dónde viene)"],
         anclas=anclas(pueblo=[*CEN, YJ + .6], lily3=[round(LMF[0] - .002, 5), LMF[1], .05]))


# ====================================================================== T4 · p12_1..p12_2 · Anchorage: la granada señuelo (~28 s)
# «En Fallout tres, Moira Brown te manda al monumento de Anchorage a probar cosas para su Guía de supervivencia del Yermo. Y el
# juego le tenía preparado un juguete: una granada que atrae a los mirelurks. / Sigue en los archivos, y solo sale por consola. Por
# fuera es una granada de fragmentación normal, y explota como una. Pero hace cero de daño. Y los mirelurks la ignoran.»
# Mapa del Pip-Boy de FO3 → Megaton (la tienda de Moira) → una FLECHA de encargo cruza el mapa hasta el monumento de Anchorage, que
# sube en losa a la orilla del Potomac → ★ «un juguete: una granada que atrae a los mirelurks»: la granada cae en el centro y late
# con un pulso rosa de señuelo; tres mirelurks salen del agua y caminan hacia ella → «solo sale por consola»: la granada parpadea
# como un objeto que no debería estar → ★ «explota como una. Pero hace cero de daño»: la lanzas entre los mirelurks, estalla con
# su destello y polvo… y los tres siguen enteros (la ficha marca DAÑO 0) → «los mirelurks la ignoran»: se dan la vuelta y se
# vuelven al río.
def _T4():
    k = ("p12_1", "p12_2")
    g0, g1 = F(k[0]) - M, E(k[1]) + .9 + M
    tMoira = W(k[0], "moira"); tManda = W(k[0], "manda"); tMonu = W(k[0], "monumento"); tProb = W(k[0], "probar")
    tGuia = W(k[0], "guia"); tJueg = W(k[0], "juego"); tJug = W(k[0], "juguete"); tGran = W(k[0], "granada"); tAtrae = W(k[0], "atrae")
    tMire = W(k[0], "mirelurks")
    tArch = W(k[1], "archivos"); tCons = W(k[1], "consola"); tFuera = W(k[1], "fuera"); tFrag = W(k[1], "fragmentacion")
    tExpl = W(k[1], "explota"); tCero = W(k[1], "cero"); tMire2 = W(k[1], "mirelurks"); tIgn = W(k[1], "ignoran")
    MEG = LY["megaton"]; AN = LY["anchorage_memorial"]
    EL = .35                                                         # alto de la losa: todo lo que pisa encima va a dy = EL
    G = [round(AN[0] - .001, 5), round(AN[1] + .001, 5)]             # donde cae la granada
    c = [MAPA(textura=YC)]
    c += LOSA(circulo(AN, .016, 40), [(round(tMonu - .1, 3), round(g1 - 1.2, 3))], elev=EL, ancla="anchorage", brilloAncho=.16, canto="#8fe0a0")
    c.append(flecha(MEG, AN, round(tManda - .1, 3), "#ffd27a", dur=1.3, ancho=.9, arco=3.0, curva=.18,
                    op=[[tManda - .1, 1], [tProb - .4, 1], [tProb, 0]]))
    # «su Guía de supervivencia del Yermo»: el libro de Moira (modelo del juego, ms03survivalbook01) se abre paso sobre la losa y gira
    c.append(dict(tipo="modelo", gltf=MF + "libro_guia_moira.glb", u=AN[0], v=round(AN[1] + .002, 5), ancho=1.3, mancha=.4, manchaNegra=False,
                  sombraSol=False, t0=round(tProb - .2, 3), t1=round(tJug - .1, 3), entra="sube",
                  dy=[[tProb - .2, EL + .1], [tProb + .4, EL + .3]], giro=[[tProb - .2, -50], [tGuia - .2, -30], [tGuia + 1.2, -10], [tJug - .1, -30]], tumba=[[tProb - .2, -55]],
                  op=[[tJug - .5, 1], [tJug - .1, 0]], ancla="guia"))
    c.append(dict(tipo="luz", u=AN[0], v=round(AN[1] + .002, 5), dy=EL + 1.2, color="#ffe9b0", dist=2.2, decae=1.6,
                  intensidad=[[tProb - .2, 0], [tProb + .3, 8], [tJug - .4, 8], [tJug, 0]]))
    # ★ el juguete: la granada cae sobre la losa y late con un pulso rosa de señuelo
    c.append(dict(tipo="modelo", gltf=MF + "arma_granada_frag.glb", u=G[0], v=G[1], ancho=.4, mancha=.08, manchaNegra=True,
                  sombraSol=False, t0=round(tJug - .2, 3), t1=round(tFrag - .2, 3), entra="cae",
                  dy=[[tJug, EL + .05], [tGran, EL + .05], [tGran + .5, EL + .22], [tArch, EL + .22], [tFrag - .3, EL + .1]],
                  giro=[[tJug, 0], [tFrag, 400]], tumba=[[tJug, 70]],
                  op=[[tArch, 1], [tArch + .15, .2], [tArch + .3, 1], [tCons - .1, 1], [tCons, .25], [tCons + .15, 1], [tCons + .3, .3],
                      [tCons + .45, 1]], ancla="granada"))
    c.append(dict(tipo="luz", u=G[0], v=G[1], dy=EL + .3, color="#ff6ad5", dist=1.4, decae=1.6,
                  intensidad=[[tGran, 0], [tGran + .3, 6], [tAtrae, 2], [tAtrae + .4, 8], [tMire, 2], [tMire + .4, 8], [tArch, 2],
                              [tArch + .4, 7], [tFrag - .3, 0]]))
    # tres mirelurks salen del río y caminan hacia la granada; la rodean; tras el estallido se dan la vuelta y vuelven al agua
    MS = []

    def CMS(p0, p1, a, i):
        """20-dic (revisor 4): siempre de cara a la granada (pasitos hacia ella) y al «la ignoran» giran POCO A POCO hacia fuera
        (4 claves de 0,1 s que van rotando el rumbo 45°) antes de irse; antes el rumbo saltaba en un cuadro."""
        P1 = [[G[0] + .0068 * math.cos(math.radians(g_)), G[1] + .0068 * math.sin(math.radians(g_))] for g_ in (180, 255, 330)]
        C_ = [sum(q[0] for q in P1) / 3, sum(q[1] for q in P1) / 3]           # = CEN (donde estalla la granada)

        def hacia(q, f):
            return [round(q[0] + f * (C_[0] - q[0]), 5), round(q[1] + f * (C_[1] - q[1]), 5)]
        q1, q2, q3 = hacia(p1, .06), hacia(p1, .11), hacia(p1, .15)
        tg = round(tIgn - .3 + .08 * (1, 0, 2)[i], 3)                  # 20-dic (revisor 5-6): el acercamiento dura hasta el giro; desfasados
        ks = [[t0, *p0], [round(tArch + .4 * i, 3), *p1], [round(tFuera + .3, 3), *q1], [round(tFrag + .2, 3), *q2], [tg, *q3]]
        din = math.atan2(C_[1] - q3[1], C_[0] - q3[0]); dout = a; q = list(q3)
        dd = (dout - din + math.pi) % (2 * math.pi) - math.pi
        for k in range(1, 16):                                          # una clave por cuadro (≤ 12° cada una), sin redondear el paso
            r = din + dd * k / 15
            q = [round(q[0] + .00003 * math.cos(r), 8), round(q[1] + .00003 * math.sin(r), 8)]
            ks.append([round(tg + k / 30, 4), *q])
        ks.append([round(g1 - .4, 3), round(G[0] + .014 * math.cos(a), 5), round(G[1] + .014 * math.sin(a), 5)])
        return ks
    for i, ang in enumerate((180, 255, 330)):
        a = math.radians(ang)
        p0 = [round(G[0] + .0135 * math.cos(a), 5), round(G[1] + .0135 * math.sin(a), 5)]
        p1 = [round(G[0] + .0068 * math.cos(a), 5), round(G[1] + .0068 * math.sin(a), 5)]
        a2 = math.radians(ang + 20)
        p2 = [round(G[0] + .0062 * math.cos(a2), 5), round(G[1] + .0062 * math.sin(a2), 5)]
        MS.append(p1)
        t0 = round(tAtrae - .2 + .35 * i, 3)
        c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "mirelurk_tenido.glb", u=p0[0], v=p0[1], escala=ESC_H, nivel=0,
                      mancha=.4, manchaNegra=False, sombraSol=False, frente=180, t0=t0, t1=round(g1 - .4, 3), dy=EL,
                      camina=CMS(p0, p1, a, i),
                      golpes=[round(tExpl + .15, 3)], golpeColor="#ffd9a0",
                      op=[[t0, 0], [t0 + .4, 1], [g1 - 1.2, 1], [g1 - .4, 0]], **({"ancla": "mirelurks"} if i == 1 else {})))
    # ★ la lanzas: arco corto hasta el centro del grupo, estalla como una frag… y nada
    CEN = [round(sum(p[0] for p in MS) / 3, 5), round(sum(p[1] for p in MS) / 3, 5)]
    c.append(dict(tipo="modelo", gltf=MF + "arma_granada_frag.glb", u=G[0], v=G[1], ancho=.3, mancha=False, sombraSol=False, frente=0,
                  t0=round(tFrag - .2, 3), t1=round(tExpl + .05, 3), camina=[[tFrag - .2, *G], [round(tExpl - .1, 3), *CEN]],
                  dy=[[tFrag - .2, EL + .1], [round((tFrag + tExpl) / 2, 3), EL + .6], [tExpl - .1, EL + .05]],
                  tumba=[[tFrag - .2, 70], [tExpl, 70 + 720]], op=[[tExpl, 1], [tExpl + .05, 0]],
                  vuelve="la MISMA granada señuelo, lanzada"))
    c.append(luz_flash(tExpl, CEN, color="#ffe2a0", pico=60, y=EL + 1.2))
    c.append(polvo(tExpl, .9, poligono=circulo(CEN, .0012, 10), n=45, trozos=0, tam=.05, vel=1.6, sube=.8, color="#ffb347", op=.95,
                   semilla=31))                                                     # la metralla del estallido (frag normal)
    c.append(polvo(tExpl, 1.2, poligono=circulo(CEN, .0035, 14), n=60, trozos=0, tam=.35, vel=.9, sube=.7, color="#a39684", op=.65,
                   semilla=12))
    cam_ = [cam(g0, round((MEG[0] + AN[0]) / 2, 5), round((MEG[1] + AN[1]) / 2 + .03, 5), 44, 62, 0),
            cam(tMoira + .2, MEG[0], MEG[1], 22, 54, -6),                                    # Megaton: la tienda de Moira
            cam(tManda + .9, round((MEG[0] + AN[0]) / 2, 5), round((MEG[1] + AN[1]) / 2, 5), 30, 58, 0),   # el encargo cruza el mapa
            cam(tProb - .6, AN[0], AN[1], 10, 44, 10),                                       # el monumento sube en losa
            dict(cam(tProb + .8, AN[0], round(AN[1] + .002, 5), 5.0, 32, 12), sobre=EL + .5),            # la Guía de Moira
            dict(cam(tJueg + .3, G[0], G[1], 4.5, 34, 18), sobre=EL),
            dict(cam(tGran + .3, G[0], G[1], 2.3, 30, 22), sobre=EL),                                        # la granada que late
            dict(cam(tMire + .2, G[0], G[1], 4.6, 38, -12), sobre=EL + .25),                                       # los mirelurks llegan
            dict(cam(tCons + .2, G[0], G[1], 3.0, 32, -20), sobre=EL),
            dict(cam(tFrag + .2, round(CEN[0] + .0035, 5), CEN[1], 4.2, 32, -6), sobre=EL + .3),                                     # la lanzas
            dict(cam(tCero + .2, round(CEN[0] + .0035, 5), CEN[1], 3.8, 32, 8), sobre=EL + .2),                                      # cero de daño: siguen enteros
            dict(cam(tIgn + .4, round(CEN[0] + .0035, 5), CEN[1], 5.0, 36, 16), sobre=EL + .2),                                      # se dan la vuelta
            cam(g1, AN[0], round(AN[1] + .01, 5), 16, 56, 0)]
    hud = [dict(tipo="zona", t=g0, texto="FALLOUT 3 · YERMO CAPITAL"),
           dict(tipo="anio", t=g0, valor=2277),
           dict(tipo="marcador", ancla="megaton", t0=tMoira, t1=tManda + .8, titulo="MEGATON", sub="MOIRA BROWN · CRATERSIDE SUPPLY",
                color=AMBAR),
           dict(tipo="marcador", ancla="anchorage", t0=tMonu + .4, t1=round(tProb - .2, 3), titulo="MONUMENTO DE ANCHORAGE"),
           dict(tipo="aviso", t0=tProb, t1=tJug - .2, texto="GUÍA DE SUPERVIVENCIA", sub="DEL YERMO · PRUEBA DE CAMPO", xy=(520, 190)),
           dict(tipo="marcador", ancla="granada", t0=tJug + .2, t1=tAtrae - .1, titulo="EL JUGUETE", color="#ff6ad5"),
           dict(tipo="marcador", ancla="mirelurks", t0=tMire, t1=tArch - .2, titulo="MIRELURKS", sub="ATRAÍDOS", color=ROJO, lado="abajo"),
           dict(tipo="ficha_arma", t0=tFuera - .1, t1=g1 - .4, titulo="GRANADA SEÑUELO", xy=(1290, 190),
                filas=[(tFrag, "POR FUERA", "FRAG NORMAL", None), (tExpl, "EXPLOTA", "COMO UNA FRAG", None),
                       (tCero, "DAÑO", "0", ROJO), (tIgn, "MIRELURKS", "LA IGNORAN", AMBAR)], sello="INÚTIL")]
    toma("T4", g0, g1, c, cam_, hud=hud, sol=[45, 30, -60], ambientacion=True, fondo="#010603", focoRango=.14, near=.01,
         desenfoque=[[g0, 14], [tMoira, 6], [tProb, 4], [tJueg, 3], [g1 - .8, 3], [g1, 12]],
         estrella=["«una granada que atrae a los mirelurks» → la granada late con un pulso rosa de señuelo y tres mirelurks salen del "
                   "río y caminan hacia ella → principio 2 (acción continua: la causa jala al efecto)",
                   "«explota como una. Pero hace cero de daño. Y los mirelurks la ignoran» → la lanzas, estalla con destello y polvo, los "
                   "tres siguen enteros y se dan la vuelta al río → principio 8 (ritmo: el golpe que no pega)"],
         anclas=anclas(megaton=[*MEG, .3]))


NL = DIO("nellis")
PUEBLO_NL = MF + "nellis_pueblo.glb"


# ====================================================================== T5 · p11_1..p11_3 · Nellis: el obús de los Boomers (~34 s)
# «En la base aérea de Nellis viven los Boomers, una tribu que recibe a todo el que se acerca de la misma forma: a cañonazos. La
# puerta la vigila de día y de noche un equipo con un obús. / En los archivos del juego hay un arma que dispara esos mismos
# proyectiles: la artillería de Nellis, en versión de mano. Es casi igual al Fat Man, y es la única arma que usa proyectiles de
# artillería de Nellis. / Nadie sabe para qué la hicieron. Solo sale por consola.»
# Mapa → la base de Nellis brota con su relieve REAL y sus hangares (diorama ~13 s) → los Boomers del juego en la puerta → «todo el
# que se acerca»: un viajero camina hacia la base… ★ «a cañonazos»: tres proyectiles caen en arco a su alrededor y el viajero
# huye → ★ «de día y de noche»: el cielo pasa del día a la noche sobre la puerta y el equipo sigue ahí → «un obús»: el cañón
# del juego dispara y retrocede → ★ «en versión de mano»: el diorama se hunde y el obús ENCOGE en el aire hasta volverse el
# lanzador de mano (modelo del juego) que gira como ficha de objeto; «casi igual al Fat Man»: su gemelo fantasma aparece al lado →
# «Nadie sabe para qué la hicieron»: gira cada vez más rápido → «Solo sale por consola»: se hunde en el mapa y no queda nada.
def _T5():
    k = ("p11_1", "p11_2", "p11_3")
    g0, g1 = F(k[0]) - M, E(k[2]) + .9 + M
    tBase = W(k[0], "base"); tNel = W(k[0], "nellis"); tViv = W(k[0], "viven"); tBoom = W(k[0], "boomers"); tTrib = W(k[0], "tribu")
    tAcer = W(k[0], "acerca"); tForma = W(k[0], "forma"); tCan = W(k[0], "canonazos"); tPuer = W(k[0], "puerta"); tDia = W(k[0], "dia")
    tNoche = W(k[0], "noche"); tEqui = W(k[0], "equipo"); tObus = W(k[0], "obus")
    tArch = W(k[1], "archivos"); tDisp = W(k[1], "dispara"); tProy = W(k[1], "proyectiles"); tArt = W(k[1], "artilleria")
    tVer = W(k[1], "version"); tMano = W(k[1], "mano"); tIgual = W(k[1], "igual"); tFat = W(k[1], "fat"); tUni = W(k[1], "unica")
    tProy2 = W(k[1], "proyectiles", 1)
    tNadie = W(k[2], "nadie"); tHic = W(k[2], "hicieron"); tSolo = W(k[2], "solo"); tCons = W(k[2], "consola")
    tSube, tLleno = tBase - .1, tBase + 1.1
    tBaja = round(tArch + .2, 3)                                    # ~13,7 s de diorama
    CEN = NL["uv"]; ES = NL["escala"]
    GATE = [.664, .165]                                             # la puerta sur, DENTRO del diorama (20-dic: .1745 caía fuera)
    OB = [round(GATE[0] + .002, 5), round(GATE[1] - .020, 5)]       # 20-dic (revisor 2): el obús DENTRO, la boca a la puerta (giro 0 = +v)
    MUZ = [OB[0], round(OB[1] + .0087, 5)]                          # la boca REAL: punta del tubo del glb (0, 155, +310) × 0,0028
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja - .4, 1], [tBaja + .6, 0]]
    OPD = [[tSube - .05, 0], [tSube + .4, 1], [tBaja + .3, 1], [tBaja + .7, 0]]
    c = [MAPA()]
    c.append(capa_dio(NL, REL, OPD, [[tSube + .3, 0], [tLleno + .4, .9], [tBaja - .4, .9], [tBaja, 0]]))
    c.append(polvo(tSube + .1, 1.1, poligono=NL["pol"], n=90, trozos=0, tam=.5, vel=.6, sube=.5, color="#b89a74", op=.55, semilla=17))
    c.append(dict(tipo="modelo", gltf=PUEBLO_NL, u=CEN[0], v=CEN[1], escala=ES, estiraY=NL["estiraY"], nivel=0, giro=0, mancha=False,
                  t0=tSube + .2, t1=tBaja + .3, entra="sube", op=[[tSube + .2, 1], [tBaja - .3, 1], [tBaja + .2, 0]], decorado=True))
    # los Boomers del juego en la puerta: uno patrulla, el otro carga el obús
    # 20-dic (revisor 4): los dos avanzan hacia +v (a recibir al que llega): se les ve la cara de 3/4, nunca el «34» de la espalda
    B1 = [[tBoom - .3, round(OB[0] - .0038, 5), round(OB[1] + .0008, 5)], [round(tTrib + .8, 3), round(OB[0] - .0042, 5), round(OB[1] + .0028, 5)],
          [round(tForma, 3), round(OB[0] - .0040, 5), round(OB[1] + .0038, 5)], [round(tPuer + .4, 3), round(OB[0] - .0036, 5), round(OB[1] + .0045, 5)],
          [round(tEqui + .3, 3), round(OB[0] - .0037, 5), round(OB[1] + .0050, 5)], [round(tArch, 3), round(OB[0] - .0036, 5), round(OB[1] + .0054, 5)]]
    B2 = [[tBoom - .1, round(OB[0] + .0060, 5), round(OB[1] - .0030, 5)], [round(tAcer, 3), round(OB[0] + .0036, 5), round(OB[1] - .0012, 5)],
          [round(tNoche, 3), round(OB[0] + .0040, 5), round(OB[1] - .0004, 5)], [round(tArch, 3), round(OB[0] + .0035, 5), round(OB[1] - .0014, 5)]]
    for i, (g, ks) in enumerate((("boomer_pie.glb", B1), ("boomer_pie_2.glb", B2))):
        c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + g, u=ks[0][1], v=ks[0][2], escala=ESC_H, nivel=0, mancha=.3,
                      manchaNegra=True, sombraSol=False, frente=180, t0=round(ks[0][0], 3), t1=round(tBaja, 3), camina=ks,
                      **({"golpes": [round(t_ - .05, 3) for t_ in (tCan, tObus)]} if i == 1 else {}),
                      op=[[ks[0][0], 0], [ks[0][0] + .3, 1], [tBaja - .5, 1], [tBaja - .1, 0]], **({"ancla": "boomers"} if i == 0 else {})))
    # el viajero se acerca… y huye a cañonazos
    V0 = [.6635, .1695]; V1 = [.665, .1615]                          # 20-dic: llega por la puerta sur, delante de la boca
    c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "civil_traje_pie.glb", u=V0[0], v=V0[1], escala=ESC_H, nivel=0,
                  mancha=.3, manchaNegra=True, sombraSol=False, frente=180, t0=round(tTrib - .3, 3), t1=round(tPuer + .6, 3),
                  camina=[[tTrib - .2, *V0], [round(tCan - .3, 3), *V1], [round(tCan - .05, 3), *V1], [round(tCan + .4, 3), round(V1[0] - .0004, 5), round(V1[1] + .0012, 5)],
                          [round(tCan + 1.6, 3), round(V0[0] - .0012, 5), round(V0[1] + .0012, 5)], [round(tPuer + .6, 3), round(V0[0] - .0016, 5), round(V0[1] + .0016, 5)]],
                  op=[[tTrib - .3, 0], [tTrib, 1], [tPuer, 1], [tPuer + .6, 0]], ancla="viajero"))
    IMP = [[round(V1[0] + .0016, 5), round(V1[1] + .0008, 5)], [round(V1[0] - .0016, 5), round(V1[1] - .0004, 5)], [round(V1[0] + .0004, 5), round(V1[1] + .0022, 5)]]
    for i, p_ in enumerate(IMP):
        ti = round(tCan - .25 + .45 * i, 3)
        # 20-dic (revisor 2): sin arcos que floten; fogonazo y humo en la BOCA real, el impacto a los pies del viajero, luces locales
        c.append(dict(tipo="luz", u=MUZ[0], v=MUZ[1], dy=.45, color="#ffd08a", dist=.8, decae=2, intensidad=[[ti - .36, 0], [ti - .3, 6], [ti - .05, 0]]))
        c.append(polvo(round(ti - .3, 3), .8, poligono=circulo(MUZ, .0008, 8), n=16, trozos=0, tam=.35, vel=.4, sube=.6, color="#8f8678", op=.3, semilla=60 + i))
        c.append(dict(tipo="luz", u=p_[0], v=p_[1], dy=.25, color="#ff9a3a", dist=.7, decae=2, intensidad=[[ti - .01, 0], [ti + .05, 5], [ti + .6, 0]]))
        c.append(polvo(ti, 1.1, poligono=circulo(p_, .0022, 10), n=50, trozos=0, tam=.5, vel=.8, sube=.6, color="#4a3a2a", op=.8,
                       semilla=40 + i))
    # ★ de día y de noche: el cielo se apaga sobre la puerta, el equipo sigue ahí
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#05081a", abajo="#22305a", op=[[tDia, 0], [tNoche, .9], [tObus, .9], [tObus + .8, 0]]),
                  niebla=dict(color="#141c33", densidad=[[tDia, 0], [tNoche, .03], [tObus, .03], [tObus + .8, 0]])))
    c.append(dict(tipo="luz", u=OB[0], v=OB[1], dy=.6, color="#ffd27a", dist=1.4, decae=1.6,                       # el farol del equipo
                  intensidad=[[tNoche - .3, 0], [tNoche + .2, 5], [tObus, 5], [tObus + .6, 0]]))
    # el obús del juego (vehículo §8.19: apoyado, entero, la boca al suroeste); dispara y retrocede
    tOb0 = round(tAcer - .3, 3)
    c.append(dict(tipo="modelo", gltf=MF + "artilleria_nellis.glb", u=OB[0], v=OB[1], escala=ESC_V, giro=0, oculta="Artillery01:?3$", mancha=.8, manchaNegra=True,
                  t0=tOb0, t1=round(tBaja - .1, 3), entra="sube", posa="el obús de la puerta, quieto entre disparo y disparo",
                  dy=[[tObus - .05, 0], [tObus + .05, -.03], [tObus + .5, 0]] + [[round(tCan - .25 + .45 * k - .3, 3) + d_, y_] for k in range(3) for d_, y_ in ((0, 0), (.05, -.025), (.3, 0))],
                  op=[[tOb0, 0], [tOb0 + .3, 1], [tBaja - .5, 1], [tBaja - .1, 0]], ancla="obus"))
    c.append(dict(tipo="luz", u=MUZ[0], v=MUZ[1], dy=.45, color="#ffe2a0", dist=.8, decae=2, intensidad=[[tObus - .01, 0], [tObus + .06, 6], [tObus + .6, 0]]))
    c.append(polvo(tObus, .9, poligono=circulo(MUZ, .0014, 10), n=20, trozos=0, tam=.4, vel=.5, sube=.3, color="#8f8678", op=.3, semilla=9))
    # ★ «en versión de mano»: el obús se eleva y ENCOGE en el aire hasta ser el lanzador de mano del juego
    AR = [round(OB[0], 5), round(OB[1], 5)]
    # 20-dic (revisor 3): el cañonazo en el aire sale de la BOCA: giro y altura quietos en el disparo, boca = punta del tubo (0, 155, 310) × ESC_V girada
    tD0 = round(tDisp - .25, 3); gD = round(200 * (tD0 - (tBaja - .1)) / (tMano - (tBaja - .1)), 1)
    dyD = round(.9 * min(1, (tD0 - (tBaja - .1)) / (tProy - (tBaja - .1))), 3)
    MZA = [round(AR[0] + 310 * ESC_V * math.sin(math.radians(gD)) / 100, 5), round(AR[1] + 310 * ESC_V * math.cos(math.radians(gD)) / 100, 5)]
    c.append(dict(tipo="modelo", gltf=MF + "artilleria_nellis.glb", u=AR[0], v=AR[1], escala=ESC_V, oculta="Artillery01:?3$", mancha=False, sombraSol=False,
                  t0=round(tBaja - .1, 3), t1=round(tMano + .2, 3), dy=[[tBaja - .1, 0], [tD0, dyD], [tDisp + .5, dyD], [tProy, .9], [tMano, 1.1]],
                  giro=[[tBaja - .1, 0], [tD0, gD], [tDisp + .5, gD], [tMano, 200]], zoom=[[tArt, 1], [tMano, .18]], op=[[tMano - .2, 1], [tMano + .2, 0]],
                  vuelve="el MISMO obús, que se eleva y encoge"))
    # «dispara esos mismos proyectiles»: el obús, ya en el aire y quieto, dispara: fogonazo y chispas en la punta del tubo
    c.append(dict(tipo="luz", u=MZA[0], v=MZA[1], dy=round(dyD + 155 * ESC_V, 3), color="#ffe2a0", dist=1.0, decae=2,
                  intensidad=[[tDisp - .01, 0], [tDisp + .05, 10], [tDisp + .5, 0]]))
    c.append(dict(tipo="destello_b", u=MZA[0], v=MZA[1], dy=round(dyD + 155 * ESC_V, 3), alto=.45, n=9, color="#ffe2a0",          # el fogonazo: estrella en la boca
                  t0=round(tDisp - .02, 3), t1=round(tDisp + .45, 3), semilla=8))
    c.append(dict(tipo="modelo", gltf=MF + "arma_fatman.glb", u=AR[0], v=AR[1], ancho=.85, mancha=.25, manchaNegra=True, sombraSol=False,
                  t0=round(tMano - .2, 3), t1=round(tCons + .9, 3), dy=[[tMano, 1.1], [tCons - .2, 1.1], [tCons + .7, -.4]],
                  giro=[[tMano, 0], [tNadie, 260], [tHic, 520], [tSolo, 1100], [tCons + .7, 1800]], tumba=[[tMano, 12]],
                  op=[[tMano - .2, 0], [tMano + .2, 1], [tCons + .3, 1], [tCons + .7, 0]], ancla="mano"))
    FM = [round(AR[0] + .009, 5), round(AR[1] - .002, 5)]
    c.append(dict(tipo="modelo", gltf=MF + "arma_fatman.glb", u=FM[0], v=FM[1], ancho=.85, mancha=False, sombraSol=False,
                  t0=round(tFat - .3, 3), t1=round(tUni + 1.0, 3), dy=[[tFat - .3, .6], [tFat + .3, 1.1]],
                  giro=[[tFat - .3, 0], [tUni + 1.0, 160]], tumba=[[tFat, 12]], op=[[tFat - .3, 0], [tFat, .85], [tUni + .6, .85], [tUni + 1.0, 0]],
                  vuelve="su gemelo fantasma: el Fat Man", ancla="fatman"))
    c.append(dict(tipo="luz", u=AR[0], v=AR[1], dy=1.2, color="#ffb347", dist=1.6, decae=1.6,
                  intensidad=[[tMano - .3, 0], [tMano + .2, 3], [tUni, 3], [tProy2, 7], [tProy2 + .6, 2], [tNadie, 2], [tSolo, 0]]))
    c.append(dict(tipo="luz", u=FM[0], v=FM[1], dy=1.2, color="#9dffb4", dist=1.6, decae=1.6,     # el gemelo, iluminado: se lee
                  intensidad=[[tFat - .3, 0], [tFat + .1, 7], [tUni + .6, 7], [tUni + 1.0, 0]]))
    c.append(polvo(round(tCons + .2, 3), .9, poligono=circulo(AR, .002, 10), n=34, trozos=0, tam=.3, vel=.5, sube=.4, color="#7fd18c",
                   op=.55, semilla=27))
    # (cámara a ras desde el suroeste, por donde llega el viajero: la base brota DELANTE, no se ve desde arriba)
    cam_ = [cam(g0, round(GATE[0] - .03, 5), round(GATE[1] + .012, 5), 14, 44, 30),
            cam(tNel + .3, round(GATE[0] - .01, 5), round(GATE[1] - .004, 5), 9, 42, 28),
            dict(cam(tLleno + .6, round(CEN[0] - .002, 5), round(CEN[1] + .008, 5), 6.5, 40, 24), sobre=.35),   # la base brota delante
            dict(cam(tBoom + .2, .665, .156, 4.4, 30, 14), sobre=.35),                                  # los Boomers en la puerta
            dict(cam(tAcer, .6655, .1585, 3.8, 30, -35), sobre=.3),      # el viajero se acerca
            dict(cam(tCan + .2, .6645, .1625, 4.6, 34, -40), sobre=.3),
            dict(cam(tCan + 1.3, .6628, .1675, 4.4, 34, -40), sobre=.3),   # sigue al viajero que huye                                       # cañonazos
            dict(cam(tPuer + .2, OB[0], round(OB[1] + .002, 5), 3.6, 30, 10), sobre=.3),                                      # la puerta, día → noche
            dict(cam(tEqui, OB[0], round(OB[1] + .002, 5), 3.4, 28, -35), sobre=.3),                                           # el equipo y su obús
            dict(cam(tArch + .3, AR[0], AR[1], 4.2, 34, -14), sobre=.7),
            dict(cam(tVer + .2, AR[0], AR[1], 2.6, 28, -20), sobre=1.0),                                      # versión de mano
            dict(cam(tFat + .2, round(AR[0] + .0045, 5), round(AR[1] - .001, 5), 3.2, 28, -4), sobre=1.1),      # casi igual al Fat Man
            dict(cam(tUni + .2, round(AR[0] + .0045, 5), round(AR[1] - .001, 5), 2.9, 28, 4), sobre=1.1),
            dict(cam(tNadie + .4, AR[0], AR[1], 1.9, 30, 16), sobre=1.1),
            dict(cam(tCons + .5, AR[0], AR[1], 4.0, 40, 8), sobre=.3),
            cam(g1, AR[0], round(AR[1] + .004, 5), 6, 34, 20)]
    hud = [dict(tipo="zona", t=g0, texto="MOJAVE · BASE AÉREA NELLIS"),
           dict(tipo="anio", t=g0, valor=2281),
           dict(tipo="marcador", ancla="pueblo", t0=tNel + .4, t1=round(max(tBoom - .2, tNel + 2.2), 3), titulo="BASE AÉREA NELLIS"),
           dict(tipo="marcador", ancla="boomers", t0=tBoom + .1, t1=tAcer - .2, titulo="BOOMERS", sub="LA TRIBU DE NELLIS", color=AMBAR),
           dict(tipo="marcador", ancla="viajero", t0=tAcer, t1=tCan - .2, titulo="CUALQUIERA QUE SE ACERQUE", lado="arriba"),
           dict(tipo="sello", t0=tCan, t1=tPuer - .1, l1="A CAÑONAZOS", color="#ffb347", xy=(470, 300), giro=-6),
           dict(tipo="aviso", t0=tPuer, t1=tEqui - .2, texto="DE DÍA Y DE NOCHE", sub="LA PUERTA TIENE GUARDIA", xy=(960, 190)),
           dict(tipo="marcador", ancla="obus", t0=tEqui, t1=tArch - .1, titulo="EL OBÚS", sub="EQUIPO DE ARTILLERÍA", color=ROJO),
           dict(tipo="aviso", t0=tArch, t1=tVer - .2, texto="EN LOS ARCHIVOS DEL JUEGO", sub="DISPARA LOS MISMOS PROYECTILES", xy=(480, 190)),
           dict(tipo="marcador", ancla="mano", t0=tMano, t1=tFat - .3, titulo="ARTILLERÍA DE NELLIS", sub="VERSIÓN DE MANO", color="#ffb347"),
           dict(tipo="marcador", ancla="fatman", t0=tFat, t1=round(tUni + .7, 3), titulo="FAT MAN", sub="CASI IGUAL", lado="abajo"),
           dict(tipo="aviso", t0=tUni, t1=tNadie - .2, texto="LA ÚNICA ARMA", sub="CON PROYECTILES DE ARTILLERÍA DE NELLIS", xy=(960, 190)),
           dict(tipo="sello", t0=tNadie, t1=tSolo - .1, l1="¿PARA QUÉ", l2="LA HICIERON?", color=AMBAR, xy=(1460, 300), giro=-6),
           dict(tipo="aviso", t0=tSolo, t1=g1 - .3, texto="NO EXISTE EN EL MOJAVE", sub="SOLO SALE POR CONSOLA", xy=(960, 190))]
    toma("T5", g0, g1, c, cam_, hud=hud, sol=[45, 30, -60], ambientacion=True, fondo="#010603", focoRango=.14, near=.01,
         desenfoque=[[g0, 14], [tSube - .3, 6], [tSube + .3, 4], [tLleno, 3], [tBaja, 3], [tBaja + .9, 4], [g1 - .8, 3], [g1, 12]],
         estrella=["«a cañonazos» → tres proyectiles caen en arco alrededor del viajero y lo hacen huir → principio 2 (acción continua)",
                   "«de día y de noche» → el cielo pasa del día a la noche sobre la puerta y el equipo sigue en su sitio, con su farol "
                   "→ principio 5 (tiempo: el paso de las horas se ve)",
                   "«en versión de mano» → el obús se eleva y ENCOGE en el aire hasta volverse el lanzador de mano del juego, con su "
                   "gemelo fantasma, el Fat Man → principio 7 (exageración de escala)"],
         anclas=anclas(pueblo=[*CEN, alto_dio(NL, NL["nivel_centro"]) + .4]))


# ====================================================================== T6 · p10_1..p10_2 · Reguladores: la pistola de Sonora (~26 s)
# «En Fallout tres, en el cuartel de los Reguladores, en un rincón oscuro del piso de arriba, está Sonora Cruz, la jefa. Ella te
# paga por cada dedo de los malvados que mates en el Yermo. / En la funda lleva una pistola de diez milímetros única, que hace cien
# de daño por disparo. Y nunca la usa: en cuanto empieza un tiroteo, Sonora huye.»
# Mapa del Pip-Boy de FO3 → el cuartel sube en DOS losas apiladas (planta baja y «el piso de arriba») → ★ «un rincón oscuro»: el
# mapa se oscurece y solo un foco se enciende en la esquina del piso de arriba, donde aparece Sonora (su retrato real) → ★ «por
# cada dedo de los malvados»: desde las guaridas de saqueadores del mapa vuelan flechas rojas que llegan al cuartel → «una pistola
# de diez milímetros única»: la pistola del juego sale de la esquina y gira como ficha de objeto; «cien de daño por disparo»:
# dispara y el contador sube a 100 → ★ «en cuanto empieza un tiroteo, Sonora huye»: fogonazos alrededor del cuartel, la pistola cae
# sin disparar, el foco se apaga y una flecha ámbar escapa del cuartel.
def _T6():
    k = ("p10_1", "p10_2")
    g0, g1 = F(k[0]) - M, E(k[1]) + .9 + M
    tCuar = W(k[0], "cuartel"); tReg = W(k[0], "reguladores"); tRin = W(k[0], "rincon"); tOsc = W(k[0], "oscuro"); tPiso = W(k[0], "piso")
    tArr = W(k[0], "arriba"); tSon = W(k[0], "sonora"); tJefa = W(k[0], "jefa"); tPaga = W(k[0], "paga"); tDedo = W(k[0], "dedo")
    tMalv = W(k[0], "malvados"); tYer = W(k[0], "yermo")
    tFunda = W(k[1], "funda"); tPist = W(k[1], "pistola"); tDiez = W(k[1], "diez"); tUnica = W(k[1], "unica"); tCien = W(k[1], "cien")
    tDisp = W(k[1], "disparo"); tNunca = W(k[1], "nunca"); tUsa = W(k[1], "usa"); tTiro = W(k[1], "tiroteo"); tSon2 = W(k[1], "sonora")
    tHuye = W(k[1], "huye")
    HQ = LY["regulator_hq"]
    E1, E2 = .3, .62                                                 # planta baja y piso de arriba
    CR = [round(HQ[0] + .0045, 5), round(HQ[1] - .0035, 5)]          # el rincón del piso de arriba
    PB = [[round(HQ[0] + u, 5), round(HQ[1] + v, 5)] for u, v in ((-.011, -.008), (.011, -.008), (.011, .008), (-.011, .008))]
    P2 = [[round(HQ[0] + u, 5), round(HQ[1] + v, 5)] for u, v in ((-.001, -.0075), (.0098, -.0075), (.0098, .0015), (-.001, .0015))]
    c = [MAPA(textura=YC)]
    c += LOSA(PB, [(round(tCuar - .1, 3), round(g1 - 1.2, 3))], elev=E1, ancla="cuartel", canto="#8fe0a0")
    c += LOSA(P2, [(round(tPiso - .2, 3), round(tHuye + .2, 3))], elev=E2, grosor=.3, brillo=AMBAR, brilloAncho=.25, canto="#e0b070")
    # ★ el rincón oscuro: todo se apaga y solo un foco cálido alumbra la esquina de arriba
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#020405", abajo="#0b120d", op=[[tOsc - .3, 0], [tOsc + .4, .85], [tPaga - .3, .85], [tPaga + .3, .3], [tFunda - .3, .3], [tFunda + .3, .85],
                                                                          [tHuye, .85], [tHuye + .8, 0]]),
                  niebla=dict(color="#050a07", densidad=[[tOsc - .3, 0], [tOsc + .4, .05], [tPaga - .3, .05], [tPaga + .3, .008], [tFunda - .3, .008],
                                                         [tFunda + .3, .05], [tHuye, .05], [tHuye + .8, 0]])))
    FOCO = [[tRin, 0], [tArr, 0], [tArr + .15, 6], [tArr + .25, 1], [tArr + .4, 8], [tTiro, 8], [tTiro + .1, 2], [tTiro + .2, 8],
            [tHuye - .1, 8], [tHuye + .1, 0]]
    c.append(dict(tipo="luz", u=CR[0], v=CR[1], dy=E2 + .7, color="#ffcf8a", dist=1.6, decae=2.5, intensidad=[[a, b * 1.45] for a, b in FOCO]))   # 20-dic (revisor 2): charco de luz, bordes oscuros
    # ★ «por cada dedo de los malvados que mates»: flechas rojas desde guaridas de saqueadores del Yermo Capital hasta el cuartel
    GU = ["springvale_school", "super_duper_mart", "bethesda_ruins", "wheaton_armory"]    # 20-dic (revisor 3): Corvega fuera, todo cabe en un plano
    for i, n in enumerate(GU):
        ti = round(tDedo - .3 + .3 * i, 3)
        c.append(flecha(LY[n], HQ, ti, ROJO, dur=.9, ancho=.55, arco=.15, dy=.1, holgura=.1, curva=.1 * (1 if i % 2 else -1),
                        op=[[ti, 1], [tYer + .6, 1], [tYer + 1.1, 0]]))
        c.append(dict(tipo="luz", u=LY[n][0], v=LY[n][1], dy=1.0, color="#ff4a3a", dist=4, decae=1.6,
                      intensidad=[[ti - .2, 0], [ti, 14], [tYer + .6, 14], [tYer + 1.1, 0]]))
        c.append(dict(tipo="region", poligono=circulo(LY[n], .01, 24), color="#ff4a3a", borde="#ff8a7a", elev=.03, opMax=.8,
                      crecer=[ti - .2, ti + .2], op=[[ti - .2, 0], [ti, 1], [tYer + .6, 1], [tYer + 1.1, 0]]))
    # ★ «por cada dedo»: el dedo cortado del juego (severedfinger.nif) gira sobre el cuartel mientras llegan las flechas
    c.append(dict(tipo="modelo", gltf=MF + "dedo_cortado.glb", u=.70, v=.48, ancho=10, mancha=False, sombraSol=False,
                  t0=round(tDedo - .4, 3), t1=round(tYer + 1.1, 3), dy=[[tDedo - .4, 1.5], [tDedo + .2, 4.0]], giro=[[tDedo - .4, 0], [tYer + 1.1, 300]],
                  tumba=[[tDedo - .4, 60]], op=[[tDedo - .4, 0], [tDedo, 1], [tYer + .6, 1], [tYer + 1.1, 0]], ancla="dedo"))
    c.append(dict(tipo="luz", u=.70, v=.48, dy=8, color="#ffe2c0", dist=8, decae=2,
                  intensidad=[[tDedo - .4, 0], [tDedo, 6], [tYer + .6, 6], [tYer + 1.1, 0]]))
    # «una pistola de diez milímetros única»: sale de la esquina, gira como ficha de objeto, dispara una vez («cien de daño»)
    tP0 = round(tFunda - .1, 3)
    c.append(dict(tipo="modelo", gltf=MF + "arma_pistola_10mm.glb", u=CR[0], v=CR[1], ancho=.45, mancha=.12, manchaNegra=True,
                  sombraSol=False, t0=tP0, t1=round(tHuye + .9, 3), entra="sube",
                  dy=[[tP0, E2 + .05], [tPist, E2 + .28], [tNunca, E2 + .28], [tTiro, E2 + .25], [tHuye + .2, E2 + .35]],
                  giro=[[tP0, 0], [tCien, 330], [tDisp - .05, 330], [tDisp + .3, 345], [tNunca, 420], [tHuye + .2, 600]],
                  tumba=[[tP0, 0], [tTiro, 0], [tHuye + .2, 85]], op=[[tHuye + .4, 1], [tHuye + .9, 0]], ancla="pistola"))
    # ★ el tiroteo: fogonazos alrededor del cuartel; el foco se apaga y una flecha ámbar escapa (Sonora huye)
    for i, (du, dv) in enumerate(((-.012, .003), (.012, .009), (-.005, -.011), (.013, -.005))):
        ti = round(tTiro - .4 + .3 * i, 3)
        p_ = [round(HQ[0] + du, 5), round(HQ[1] + dv, 5)]
        c.append(dict(tipo="luz", u=p_[0], v=p_[1], dy=E1 + .3, color="#ff9a3a", dist=1.0, decae=2, intensidad=[[ti - .01, 0], [ti + .05, 8], [ti + .4, 0]]))
        c.append(polvo(ti, .7, poligono=circulo(p_, .0012, 8), n=14, trozos=0, tam=.15, vel=1.2, sube=.3, color="#ffd27a", op=.9, semilla=50 + i))
    c.append(flecha([.757, .3732], [.82, .37], round(tHuye - .2, 3), AMBAR, dur=1.0, ancho=.7, arco=.1, dy=.05, holgura=.1,
                    curva=0, op=[[tHuye - .2, 1], [g1 - .6, 1], [g1, 0]]))
    cam_ = [cam(g0, HQ[0], round(HQ[1] + .03, 5), 40, 62, 0),
            cam(tReg + .2, HQ[0], HQ[1], 12, 46, 8),                                         # el cuartel sube
            dict(cam(tPiso + .2, HQ[0], HQ[1], 6, 38, 18), sobre=E1),                                        # el piso de arriba
            dict(cam(tSon, CR[0], CR[1], 3.2, 32, 24), sobre=E2 + .1),                                            # el rincón con su foco
            cam(tPaga + .2, HQ[0], HQ[1], 14, 50, 6),
            cam(tDedo, .667, .54, 64, 66, 0),                                    # 20-dic (revisor 5): los manchones eran z-fighting (near .01 de lejos) → nearAuto                                            # el mapa: guaridas y cuartel en cuadro (revisor 2)
            cam(tYer + .6, .67, .538, 64, 66, 2),
            dict(cam(tPist, CR[0], CR[1], 2.4, 30, 16), sobre=E2 + .25),                                           # la pistola única
            dict(cam(tDisp + .2, CR[0], CR[1], 2.3, 30, 4), sobre=E2 + .25),
            dict(cam(tTiro, HQ[0], HQ[1], 6.5, 40, -8), sobre=E1),                                           # el tiroteo
            cam(tHuye + .3, round((HQ[0] + .82) / 2, 5), round((HQ[1] + .37) / 2, 5), 15, 50, -6),
            cam(g1, round(HQ[0] + .02, 5), round(HQ[1] - .01, 5), 18, 54, -4)]
    hud = [dict(tipo="zona", t=g0, texto="FALLOUT 3 · YERMO CAPITAL"),
           dict(tipo="anio", t=g0, valor=2277),
           dict(tipo="marcador", ancla="cuartel", t0=tReg, t1=tRin - .1, titulo="CUARTEL DE LOS REGULADORES"),
           dict(tipo="aviso", t0=tRin, t1=tSon - .2, texto="UN RINCÓN OSCURO", sub="DEL PISO DE ARRIBA", xy=(960, 190)),
           dict(tipo="pegatina", slug="c_sonora", titulo="SONORA CRUZ", t0=tSon - .1, t1=tPaga - .2, xy=(1500, 330), tam=300, giro=-3),
           dict(tipo="sello", t0=tJefa, t1=tPaga - .2, l1="LA JEFA", color=AMBAR, xy=(1260, 520), giro=-6),
           dict(tipo="aviso", t0=tPaga, t1=tFunda - .3, texto="PAGA POR CADA DEDO", sub="DE LOS MALVADOS QUE MATES", xy=(960, 190)),
           dict(tipo="marcador", ancla="pistola", t0=tDiez, t1=tCien - .2, titulo="PISTOLA 10 MM", sub="ÚNICA", color=AMBAR),
           dict(tipo="contador", t0=tCien - .2, t1=tNunca - .2, de=0, a=100, etiqueta="DAÑO POR DISPARO", xy=(1480, 220)),
           dict(tipo="sello", t0=tNunca, t1=tTiro - .1, l1="NUNCA", l2="LA USA", color=ROJO, xy=(1460, 300), giro=-6),
           dict(tipo="aviso", t0=tTiro, t1=g1 - .3, texto="EMPIEZA EL TIROTEO", sub="Y SONORA HUYE", xy=(960, 190))]  # termina en g1 - .3
    toma("T6", g0, g1, c, cam_, hud=hud, sol=[45, 30, -60], ambientacion=True, nearAuto=True, fondo="#010603", focoRango=.14, near=.01,
         desenfoque=[[g0, 14], [tReg, 5], [tPiso, 3], [tPaga, 2], [tPist, 3], [g1 - .8, 3], [g1, 12]],
         estrella=["«en un rincón oscuro del piso de arriba» → el cuartel sube en dos losas apiladas, el mapa se oscurece y solo un "
                   "foco se enciende en la esquina de arriba, donde aparece Sonora → principio 3 (revelación)",
                   "«te paga por cada dedo de los malvados» → desde las guaridas de saqueadores del mapa vuelan flechas rojas que llegan "
                   "al cuartel → principio 2 (acción continua: todo el Yermo trabaja para ella)",
                   "«en cuanto empieza un tiroteo, Sonora huye» → fogonazos alrededor, la pistola cae sin disparar, el foco se apaga y "
                   "una flecha ámbar escapa → principio 8 (ritmo: el remate)"])


def _hoja_eventos():
    EV = {"_tiempos": "global"}
    for n, hs in HUD.items():
        EV[n] = sorted([[round(h.get("t0", h.get("t", 0)), 3),
                         f"{h['tipo']} {h.get('titulo') or h.get('texto') or h.get('l1') or h.get('etiqueta') or h.get('slug') or h.get('valor', '')}"]
                        for h in hs if h["tipo"] in ("marcador", "pegatina", "aviso", "sello", "contador", "reticula", "anio", "foto",
                                                     "terminal", "espejismo", "interferencia", "misiones", "ficha_vats", "brujula", "explorado", "mezcla", "cota", "quemadura", "sin_icono", "tachon", "ficha_arma")]
                       + [[round(d[0], 3), f"ficha_vats {d[1]}"] for h in hs if h["tipo"] == "ficha_vats" for d in h["datos"]]
                       + [[round(f[0], 3), f"ficha_arma {f[1]}"] for h in hs if h["tipo"] == "ficha_arma" for f in h.get("filas", [])]
                       + [[round(h["rompe"], 3), "ficha_arma rompe"] for h in hs if h["tipo"] == "ficha_arma" and h.get("rompe")]
                       + [[round(h["golpe"], 3), "ficha_vats golpe"] for h in hs if h["tipo"] == "ficha_vats" and h.get("golpe")]
                       + [[round(h["nada"], 3), "misiones SIN MISIÓN"] for h in hs if h["tipo"] == "misiones"]
                       + [[round(l[0], 3), f"terminal línea {l[1]}"] for h in hs if h["tipo"] == "terminal" for l in h["lineas"][1:]]
                       + [[round(f[0] + .3, 3), f"sin_icono tacha {f[1]}"] for h in hs if h["tipo"] == "sin_icono" for f in h["filas"]]
                       + [[round(h["tacha"] + .35, 3), f"tachon {h['real']}"] for h in hs if h["tipo"] == "tachon"])
    return EV


if __name__ == "__main__":
    for f in [g for k, g in sorted(globals().items()) if re.fullmatch(r"_T\d+", k)]:
        f()
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    # 20-dic: las tomas aún sin escribir conservan su ventana PROVISIONAL (efectos.py de yermo-video las lee desde el principio)
    PLAN = {"T1": ("p15_1", "p15_3"), "T2": ("p14_1", "p14_3"), "T3": ("p13_1", "p13_3"), "T4": ("p12_1", "p12_2"),
            "T5": ("p11_1", "p11_3"), "T6": ("p10_1", "p10_2")}
    for n, (a, b) in PLAN.items():
        LISTA.setdefault(n, [round(F(a) - M, 3), round(E(b) + .9 + M, 3)])
    # 20-dic (yermo-video): ahí se aparta la toma y va el clip real con su MG (interruptor y consolas de mg_fo)
    VENTANAS.update({"T1": [[55.0, 62.4, "p15_2 interruptor Yermo Salvaje"]], "T4": [[240.8, 246.2, "p12_2 consola"]],
                     "T5": [[310.0, 314.18, "p11_3 consola"]]})
    LISTA = dict(sorted(LISTA.items(), key=lambda kv: kv[1][0]))
    json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
    json.dump(HUD, open(os.path.join(AQUI, "tomas", "_hud.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(VENTANAS, open(os.path.join(AQUI, "tomas", "_ventanas.json"), "w", encoding="utf-8"), indent=1)
    json.dump(_hoja_eventos(), open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for n, (a, b) in LISTA.items():
        print(f"{n:24s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")

