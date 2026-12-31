# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D (Pip-Boy) de «Los 15 MISIONES más CRUELES de Fallout» (Radio Yermo, 28-dic-2026).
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
R = "/videos/fo_misiones_crueles"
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
CONGELADAS = set()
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
    if NB: capas = list(capas) + [dict(tipo="niebla_m15", disparos=NB, decorado=True)]      # 28-dic: la bruma de CADA tramo (el motor solo respeta la del último «ambiente»)

    # 30-dic: sobre el papel (sin relieve que llene el fondo) la cámara nunca baja de 26°: se veía el borde del mapa (chequeo INCL_HORIZONTE)
    GR = [c["relieve"] for c in capas if c.get("tipo") == "diorama" and isinstance(c.get("relieve"), list)]
    def _sube(t): return any(any(a[0] <= t <= b[0] and min(a[1], b[1]) > .5 for a, b in zip(R_, R_[1:])) for R_ in GR)
    if nombre != "T1": camara = [dict(k, incl=k["incl"] if _sube(k["t"]) else max(26, k["incl"])) for k in camara]

    # 31-dic: las matas a menos de .75 de la cámara (o pegadas a su línea de vista) se quitan: tapaban el lente (T1 20.9-22.5)
    CS = []
    for A_, B_ in zip(camara, camara[1:]):
        for i in range(13):
            k = i / 12; z = {n: A_[n] + (B_[n] - A_[n]) * k for n in ("u", "v", "dist", "incl", "giro")}
            if z["dist"] < 4: h = z["dist"] * math.cos(math.radians(z["incl"])); CS.append((z["u"] * 100, z["v"] * 100, h * math.sin(math.radians(z["giro"])), h * math.cos(math.radians(z["giro"])), h))
    AC = [(k[1] * 100, k[2] * 100) for c in capas if "/vivo_" in str(c.get("gltf", "")) and c["escala"] < .006 for a, b in zip(c.get("camina") or [[0, c["u"], c["v"]]], (c.get("camina") or [[0, c["u"], c["v"]]])[1:] or [[0, c["u"], c["v"]]]) for i in range(9) for k in [[0, a[1] + (b[1] - a[1]) * i / 8, a[2] + (b[2] - a[2]) * i / 8]]]      # ni encima de un personaje o su ruta
    def _tapa(p):
        if any((p[0] * 100 - x) ** 2 + (p[1] * 100 - y) ** 2 < .1 for x, y in AC): return True
        for x, y, dx, dy, h in CS:
            qx, qy = p[0] * 100 - x - dx, p[1] * 100 - y - dy; al = -(qx * dx + qy * dy) / max(h, .01); la = abs(qx * dy - qy * dx) / max(h, .01)
            if qx * qx + qy * qy < .5625 or (0 < al < h * .85 and la < .10 + .22 * al): return True
        return False
    capas = [dict(c, puntos=[p for p in c["puntos"] if not _tapa(p)]) if c.get("tipo") == "pasto_cr" else c for c in capas]

    # 31-dic (revisor T1): sombra de contacto pegada al terreno para TODO personaje, marcadores colgados de la cabeza y grano fino en los suelos pintados
    _l = lambda K: [[round(k[0] - g0, 3), *k[1:]] for k in K] if isinstance(K, list) else K
    IT, ids = [], []
    capas = [dict(c) for c in capas]
    for c in capas:
        n_ = re.search(r"/vivo_(\w+)\.glb", str(c.get("gltf", "")))
        if not n_ or c.get("mancha") is False: continue
        e_ = c["escala"]; pe = n_[1] in ("rey", "rex", "violetta", "lupa"); c["mancha"] = False
        if c.get("ancla"): ids.append(c["ancla"])
        IT.append(dict({"t0": round(c["t0"] - g0, 3), "t1": round(c["t1"] - g0, 3), "op": _l(c.get("op")), "rx": round((30 if pe else 38) * e_, 4), "rz": round((62 if pe else 32) * e_, 4),
                        "pts": _l(c["camina"]) if c.get("camina") else [[0, c["u"], c["v"]]]}, **({"giro": _l(c.get("giro", 0))} if not c.get("camina") else {}), **{b: _l(c[a]) for a, b in (("yAbs", "y"), ("dy", "dy")) if c.get(a) is not None}))
    if IT: capas.append(dict(tipo="contacto_cr", items=IT, decorado=True))
    if ids: capas.append(dict(tipo="cabeza_cr", ids=ids, decorado=True))
    capas += [dict(tipo="detalle_cr", u=c["centro"][0], v=c["centro"][1], rx=round(c["rx"] * .85, 3), ry=round(c["ry"] * .85, 3), tex=f"{R}/atlas/texturas/dirtwastes01.png", tam=.9, k=.7, op=c["op"], decorado=True, vuelve="el grano del suelo que ya está") for c in capas if c.get("tipo") == "suelo_cr"]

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
        if c.get("tipo") in ("figuras_nv", "chevrones_nv", "ventanas_cr"):                         # puntos = [u, v, t]: el 3.º es tiempo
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


def flecha(de, a, t0, color, dur=1.2, ancho=1.0, arco=4.0, curva=.12, hasta=None, **kw):      # hasta = hora en que ya no se ve (31-dic, revisor: sin apagarse, de cerca eran vigas)
    if hasta: kw["op"] = [[hasta - .3, 1], [hasta, 0]]
    return dict(tipo="flecha", de=de, a=a, t0=round(t0, 3), dur=dur, color=color, ancho=ancho, arco=arco, curva=curva, **kw)


def ruta(pts, t0, dur, color="#a8ffb8", ancho=.13, hasta=None, **kw):
    if hasta: kw["op"] = [[hasta - .3, 1], [hasta, 0]]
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




# ---------------------------------------------------------------------------------------- ayudantes de fo_misiones_crueles
SIN = os.environ.get("SIN_MEJORAS") == "1"
PRO_TOMA = {}
SOL = {}                  # toma → claves [[t global, [x, y, z]], …] del sol (la sombra larga del Forastero en T4)


def acabado(nombre, EX, g0):
    """capa `pro` + AAA sobrio (atlas3d_capas §13, estilo_atlas3d §14.1). SIN_MEJORAS=1 = como fo_armas_nunca."""
    EX.setdefault("ambientacion", True)
    EX["modulos"] = [f"{R}/atlas/capas_m15.js", f"{R}/atlas/capas_cr.js"]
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
    if pintado: PIN = [[tramos[0][0] - .1, 1], [tramos[-1][1] + .6, 1]]      # brota de la tierra_m15, no del mapa: sin pintura verde (T1 5.0 salía un manchón)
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
    y el suelo real del juego a ras (capa tierra_m15). tierra = (uv, rx, ry) en unidades del motor; baja = s antes de b en que la tierra se va (el relieve sube debajo)."""
    uv, rx, ry = tierra or (S["uv"], 1.6, 1.2)
    k_ = [o / m for o, m in zip(tono, _MED[tex])]; br = max(1, max(k_)); tono = "#" + "".join(f"{min(255, round(255 * q / br)):02x}" for q in k_)      # para que el suelo plano y el relieve sean del mismo color
    if os.path.exists(os.path.join(AQUI, "diorama", S["n"] + "_pasto.json")):      # 29-dic: el MISMO suelo pintado del relieve, tendido sobre el mapa (no un mosaico)
        return [dict(tipo="suelo_cr", caja=S["caja"], centro=list(uv), rx=rx, ry=ry, tex=f"{R}/atlas/diorama/{S['n']}_pin2.jpg", op=[[a - .1, 0], [a + .3, 1], [b - baja - .4, 1], [b - baja, 0]], decorado=True, vuelve="la tierra del sitio que se nombra"),
                polvo(a + .05, .9, punto=uv, radio=rx * .7, n=26, trozos=0, tam=.35, vel=.5, sube=.4, color=polv, op=.45, semilla=semilla), ciudad(S, n or S["n"], a, b, **kw)]
    return [dict(tipo="tierra_m15", u=uv[0], v=uv[1], rx=rx, ry=ry, tex=f"{R}/atlas/texturas/{tex}.png", tam=tam, tono=tono, brillo=round(br, 3), semilla=semilla, t0=round(a, 3), op=[[a - .1, 0], [a + .3, 1]] + ([[pausa[0] + .6, 1], [pausa[0] + 1.1, 0]] if pausa else []) + ([[pausa[1] - .1, 0], [pausa[1] + .2, 1]] if pausa and pausa[1] < b - 1 else []) + ([[b - baja - .4, 1], [b - baja, 0]] if not pausa or pausa[1] < b - 1 else []), decorado=True, vuelve="la tierra del sitio que se nombra"),
            polvo(a + .05, .9, punto=uv, radio=rx * .7, n=26, trozos=0, tam=.35, vel=.5, sube=.4, color=polv, op=.45, semilla=semilla),
            ciudad(S, n or S["n"], a, b, **kw)]


def ciudad(S, n, a, b, **kw):
    kw = {k: v for k, v in kw.items() if v is not None}
    return dict(dict(tipo="modelo", gltf=MF + f"sec_{n}.glb", u=S["uv"][0], v=S["uv"][1], escala=S["escala"], estiraY=S["estiraY"], nivel=NIVEL.get(n, 0),
                     giro=0, mancha=False, t0=round(a, 3), t1=round(b, 3), entra="sube", op=[[a, 1], [b - .45, 1], [b - .02, 0]], decorado=True, _sol=True), **kw)


NIVEL = {"presa_hoover": -2704, "repconn_foso": 29.5}      # 31-dic: con 31 el piso quedaba a .006 del mapa y de lejos el mapa se lo comía (franja negra)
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
    if n == "rex": c["op"] = [[t, .998 if v == 1 else v] for t, v in c["op"]]      # 31-dic: con opacidad 1 el motor vuelve opaco el vidrio del domo y tapa el cerebro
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
    return dict(tipo="tierra_m15", u=S["uv"][0], v=S["uv"][1], rx=r, ry=r, tex=f"{R}/atlas/texturas/{tex}.png", tam=9, tono=tono, brillo=brillo, semilla=semilla, t0=round(tramos[0][0] + .7, 3), op=op, yFija=.012, decorado=True, vuelve="el desierto de alrededor")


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


def ladera(S, uv, giro=None, camina=None, semi=.13):
    """31-dic: claves `tumba` para que un animal de cuatro patas siga la pendiente (nivelado, se le hundían las de adelante). `giro` = grados o claves; `camina` = su ruta."""
    alt = lambda p, dx, dz: suelo(S, mas(p, dx, dz))
    if camina:
        K = [k for a, b in zip(camina, camina[1:]) for i in range(max(1, int((b[0] - a[0]) / .2))) for f in [i / max(1, int((b[0] - a[0]) / .2))] for k in [(a[0] + (b[0] - a[0]) * f, [a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f], math.atan2(b[1] - a[1], b[2] - a[2]))]]
    else:
        G = giro if isinstance(giro, list) else [[0, giro]]; K = [(t, uv, math.radians(g) + math.pi) for t, g in G]
    return [[round(t, 3), round(-math.degrees(math.atan2(alt(p, semi * math.sin(h), semi * math.cos(h)) - alt(p, -semi * math.sin(h), -semi * math.cos(h)), 2 * semi)), 2)] for t, p, h in K]


def impulso(K, t, sale=False, g=6):
    """31-dic: anticipación de un animal que arranca en `t`: baja el pecho 5 cuadros antes (sale=False) y lo recoge en los primeros de la carrera (sale=True)."""
    v = lambda x: next((a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) for a, b in zip(K, K[1:]) if a[0] <= x <= b[0]), K[-1][1])
    if sale: return [[t, round(v(t) + g, 2)], [round(t + .2, 3), round(v(t + .2), 2)]] + [k for k in K if k[0] > t + .21]
    return [k for k in K if k[0] < t - .23] + [[round(t - .22, 3), round(v(t - .22), 2)], [round(t - .02, 3), round(v(t) + g, 2)]]


def mas(uv, du, dv):
    return [round(uv[0] + du / 100, 5), round(uv[1] + dv / 100, 5)]        # du, dv en unidades del motor


PL = 1.5 / 128            # minis sobre el mapa plano: una persona = 1,5 unidades


def mira(a, b):
    """giro de un actor parado en `a` que mira a `b`."""
    return round(math.degrees(math.atan2(-(b[0] - a[0]), -(b[1] - a[1]))) % 360, 1)


def DETALLE(uv, rx, ry, a, b, tex="dirtwastes01", k=.7):
    """31-dic (revisor T1): grano fino del suelo sobre el relieve, donde la cámara va a ras. En EN_MAPA lo pone solo toma()."""
    return dict(tipo="detalle_cr", u=uv[0], v=uv[1], rx=rx, ry=ry, tex=f"{R}/atlas/texturas/{tex}.png", tam=.9, k=k, op=[[a + 1.0, 0], [a + 1.4, 1], [b - .1, 1], [b + .1, 0]], decorado=True, vuelve="el grano del suelo que ya está")


def PASTO(S, op, zona=None, menos=(), escala=.5, extra=()):      # 31-dic: .5 (a 1.0 le llegaba a la cintura a la gente)
    """29-dic: las matas de pasto del juego donde el .esm las siembra (_suelo_real.py). zona = (x0, y0, x1, y1) en coordenadas del juego; menos = [(x0, y0, x1, y1), …] despejado (por ahí pasan los actores)."""
    d = json.load(open(os.path.join(AQUI, "diorama", S["n"] + "_pasto.json"))); d += [list(x) for x in extra]
    d = [p for p in d if (not zona or zona[0] < p[0] < zona[2] and zona[1] < p[1] < zona[3]) and not any(z[0] < p[0] < z[2] and z[1] < p[1] < z[3] for z in menos)]
    t = lambda m: (lambda k: k if os.path.exists(os.path.join(AQUI, "..", "..", "_kit_atlas3d", "modelos_fo", f"pasto_{k}.glb")) else "4")(re.search(r"(\d)\.nif", m)[1])
    return dict(tipo="pasto_cr", puntos=[[*pt(S, p[0], p[1]), t(p[2]), p[3], p[4]] for p in d], modelos={k: MF + f"pasto_{k}.glb" for k in sorted({t(p[2]) for p in d})}, escala=round(S["escala"] * escala, 6), op=op, decorado=True, vuelve="el pasto del MISMO sitio")


# ====================================================================== T1 · intro_0..intro_2 · la chatarrería de Gibson (~33 s)
# El mapa baja a la chatarrería REAL, que brota → Gibson llama con el brazo en alto → la cámara barre el patio hasta Rey, que sale corriendo entre la chatarra
# → ★ «la muerte»: el sol se cae y la sombra de ella se alarga hasta el perro, que sigue corriendo; ahí se corta → el plato de lámina se llena de chapas
# → del plato a Rex, sentado al lado → aviso de misión → [clip: Radio Yermo] → ★ caja de regalo: salta la tapa, caen las paredes, la calavera.
GI = DIO("gibson_patio")


def _T1():
    a, b, d = "intro_0", "intro_1", "intro_2"
    g0, g1 = 0.0, E(d) + M
    tAnc, tLla, tTom, tRey, tMam, tAlg, tY, tCor = W(a, "anciana"), W(a, "llama"), W(a, "toma"), W(a, "rey"), W(a, "mami"), W(a, "algo"), W(a, "y"), W(a, "corriendo")
    tTie, tMue, tTu, tPag, tSet, tCha, tCer, tEnf, tOtr, tPer = W(b, "tiene"), W(b, "muerte"), W(b, "tu"), W(b, "pagar"), W(b, "setecientas"), W(b, "chapas"), W(b, "cerebro"), W(b, "enfermo"), W(b, "otro"), W(b, "perro")
    tEso, tSec, tHas, tExp, tEst, tEn, tUno, tReg, tCal = F(d), W(d, "secundaria"), W(d, "hasta"), W(d, "experiencia"), W(d, "esto"), W(d, "en"), W(d, "uno"), W(d, "regalo"), W(d, "calavera")
    q = lambda x, y: pt(GI, x, y); U = GI["uv"]; e = GI["escala"]
    N1 = (g0 + .3, tTu + .05); tC = round(tTu + .17, 3); N2 = (tC, tEnf - .1); N3 = (tEnf - .95, tEst + .45); V1 = (tEst - .25, tEn - .2)
    PG = q(23120, -20420); R0, R1, R2 = q(24400, -20640), q(23760, -20615), q(23390, -20565)
    OC = r"carstack04\.?009|tirewall01\.?006|tirepile01\.?008|metalshelving02|car03hulkbodystatic\.?005|baseball$"      # chatarra del lado de la CÁMARA (sur del pasillo): se aparta como en un set; la del fondo queda entera
    c = [MAPA()] + ESCENARIO(GI, [N1], oculta=OC, suave=True, polv="#a08a5e") + EN_MAPA(GI, *N2, n="gibson_patio_llano", tierra=(q(23600, -20500), 9.5, 8.5), oculta=OC, tex="scrubwastes01", tam=2.0, semilla=4) + ESCENARIO(GI, [N3], oculta=OC, suave=True, cruce=True, pintado=True, semilla=12, vuelve="el MISMO patio: el que paga")
    # 31-dic (revisor, 12,00-13,18 verde): el paso al plato es un CORTE en negro en tC: hasta ahí el patio sigue entero y PINTADO; desde ahí, su mismo suelo tendido, ya a opacidad completa y a cuadro completo
    for x in c:
        if x["tipo"] == "diorama" and x["op"][0][0] < tC < x["op"][-1][0] + 2 and x["op"][0][0] < N2[0] - 5:
            for k, v in (("relieve", 0), ("op", 0), ("pinturaK", 1)): x[k] = [p for p in x[k] if p[0] < N1[1] - .4 and p[1] == 1 or p[0] < 3] + [[tC, 1], [round(tC + .02, 3), v]]
        elif x["tipo"] == "diorama": x["pinturaK"] = [[N3[0] - .2, 1], [N3[1] + .6, 1]]
        elif x["tipo"] == "suelo_cr": x["op"] = [[tC - .06, 0], [tC, 1]] + x["op"][2:]
        elif "sec_gibson_patio_llano" in str(x.get("gltf")): x.update(entra="no", op=[[tC, 0], [round(tC + .02, 3), 1]] + x["op"][1:])
        elif "sec_gibson_patio.glb" in str(x.get("gltf")) and x["t0"] < 5: x.update(t1=round(tC + .6, 3), op=[x["op"][0], [tC, 1], [round(tC + .02, 3), 0]])
    libre = [(23040, -20900, 24500, -20540), (22900, -21000, 23560, -20330)]      # 31-dic: despejado también Gibson y el lado de la cámara
    c.append(PASTO(GI, [[g0 + .6, 0], [g0 + 1.4, 1], [N3[1] - .2, 1], [N3[1] + .3, 0]], menos=libre, escala=.5))
    c.append(DETALLE(q(23650, -20660), 4.4, 2.8, N1[0], tC + .05)); c.append(DETALLE(q(23330, -20620), 3.2, 2.6, N3[0] - .9, N3[1]))
    # Gibson: brazo en alto, llamando
    c.append(actor("gibson", PG, g0 + .9, tY + .15, [[g0 + .9, "quieto"], [tLla - .45, "llama_alto"]], S=GI, giro=[[g0 + .9, 222], [tLla, 246]], ancla="gibson"))
    c.append(actor("gibson", PG, tTie - .2, N1[1] + .3, [[tTie - .2, "llama_alto"]], S=GI, giro=[[tTie - .2, 246]], op=[[tTie - .2, 1], [tC, 1], [tC + .02, 0]], ancla="gibson_c", vuelve="la MISMA Gibson: la que proyecta la sombra"))
    # Rey: levanta la cabeza, sale corriendo y, en la sombra, va en cámara lenta. NUNCA llega
    FA = .34      # fase del galope con que arranca (recogido)
    RI = [round(R0[i] + (R1[i] - R0[i]) * .025, 5) for i in (0, 1)]      # 31-dic: 6 cuadros de impulso (se agacha y arranca despacio)
    rey = lambda t: a_lo_largo([R0, R1, R2], 0) if t <= tY else [round(x0 + (x1 - x0) * k, 5) for x0, x1, k in ((*z, (t - ta) / (tb - ta)) for ta, tb, p0, p1 in ((tY, tY + .2, R0, RI), (tY + .2, tTie, RI, R1), (tTie, N1[1] + .3, R1, R2)) if ta <= t <= tb + 1e-6 for z in zip(p0, p1))][:2]
    c.append(actor("rey", R0, tRey + .22, tY, [[tRey + .22, "mira"], [tMam, "quieto"]], S=GI, giro=[[tRey + .22, 128], [tMam, 128], [tMam + .4, 96]], op=[[tRey + .22, 0], [tRey + .34, 1], [tY - .005, 1], [tY, 0]], ancla="rey", tumba=impulso(ladera(GI, R0, [[tRey + .22, 128], [tMam, 128], [tMam + .4, 96]]), tY), posa="espera a que lo llamen"))
    c.append(actor("rey", R0, tY - FA, N1[1] + .3, [[tY - FA, "corre"], [tTie, "corre", .36]], S=GI, op=[[tY - FA, 0], [tY - .006, 0], [tY - .005, 1], [tC, 1], [tC + .02, 0]], camina=[[tY, *R0], [tY + .2, *RI], [tTie, *R1], [N1[1] + .3, *R2]], ancla="rey_c", tumba=impulso(ladera(GI, R0, camina=[[tY, *R0], [tY + .2, *RI], [tTie, *R1], [N1[1] + .3, *R2]]), tY, True), vuelve="el MISMO Rey"))
    for i in range(9):
        t = tY + .1 + .27 * i
        if t < tTie + .5: c.append(polvo(t, .75, punto=rey(t), radio=.07, n=9, tam=.11, vel=.22, sube=.22, color="#b39c6c", op=.42, semilla=40 + i))
    # ★ su sombra, con el brazo en alto, se alarga hasta él
    pie = mas(PG, .02, .01); cab = lambda k: mas(PG, .88 * (.4 + k), .47 * (.4 + k))
    c.append(dict(tipo="sombra_s15", pies=[[g0, *pie]], cabeza=[[g0, *cab(0)], [tTie, *cab(0)], [tMue + .25, *cab(.95)], [N1[1] + .2, *cab(1.3)]], ancho=.55, ensancha=2.1, tex=f"{R}/atlas/texturas/sombra_gibson.png", t0=g0, op=[[tTie - .3, 0], [tTie + .3, .75], [tC, .85], [tC + .02, 0]]))
    # el plato de lámina se llena como si fueran croquetas
    X = q(23230, -20620); kP = 1.5
    c.append(cosa("plato_lamina", X, tC, N3[1], escala=round(e * kP, 6), giro=20, mide_dy=True, dy=.014, mancha=.2, realceTex=.4, op=[[tC, 0], [tC + .02, 1], [N3[1] - .3, 1], [N3[1], 0]], ancla="plato"))
    c.append(dict(tipo="contacto_cr", items=[dict(t0=tC, t1=N3[1], op=[[tC, .8], [N3[1] - .3, .8], [N3[1], 0]], rx=.15, rz=.13, pts=[[0, *mas(X, .012, .004)]], giro=0)], decorado=True))      # 31-dic: el plato apoyado
    NC = 46
    for i in range(NC):
        k = i / (NC - 1); t0 = tPag + (tCer + .1 - tPag) * k; capa_ = 0 if i < 22 else 1 if i < 38 else 2; j = i - (0, 22, 38)[capa_]
        r = (.050, .040, .024)[capa_] * math.sqrt((j + .5) / (22, 16, 8)[capa_]); an = j * 2.39996 + capa_; P1 = mas(X, r * math.cos(an), r * math.sin(an)); P0 = mas(X, r * math.cos(an) * .5 + .03, r * math.sin(an) * .5 - .02); y1 = .010 + .0085 * capa_
        c.append(cosa("chapa_nuka" if i % 3 == 1 else "chapa", P1, t0, N3[1], ancho=.026, frente=37 * i % 360, camina=[[t0, *P0], [t0 + .26, *P1]], dy=[[t0, .30], [t0 + .26, y1], [t0 + .33, y1 + .012], [t0 + .40, y1]], tumba=[[t0, 40 * (i % 7)], [t0 + .26, 360 + 14 * ((i * 7) % 5 - 2)], [t0 + .4, 360 + 7 * ((i * 7) % 5 - 2)]],
                      op=[[t0, 0], [t0 + .04, 1], [N3[1] - .3, 1], [N3[1], 0]], mancha=False, realceTex=.35, posa="chapa que ya cayó al plato", decorado=i > 0, vuelve="las MISMAS chapas, que llenan el plato"))
    # el enfermo: Rex, junto al plato; y tú, que pagaste
    PX = q(23330, -20540)
    c.append(actor("rex", PX, tEnf - 1.6, N3[1], [[tEnf - 1.6, "quieto"], [tEnf - .1, "mira_i"], [tEso, "jadea"]], S=GI, giro=[[tEnf - .55, 205], [tEnf, 205], [tOtr + .2, 176]], ancla="rex", op=[[tEnf - 1.6, 1], [N3[1] - .1, 1], [N3[1], 0]], tumba=ladera(GI, PX, [[tEnf - .55, 205], [tEnf, 205], [tOtr + .2, 176]])))
    CA, CB, tP = q(23560, -20560), q(23430, -20505), tSec + .35      # 31-dic: entra caminando (100 u/s) por el borde cuando la cámara ya abrió; parado desde antes se veía sin cabeza
    c.append(actor("courier", CA, tSec - .95, tP, [[tSec - .95, "camina"]], S=GI, camina=[[tSec - .95, *CA], [tP, *CB]], ancla="courier", op=[[tSec - .95, 1], [tP - .001, 1], [tP, 0]]))
    c.append(actor("courier", CB, tP, N3[1], [[tP, "quieto"], [tHas, "habla"]], S=GI, giro=[[tP, mira(CA, CB)], [tP + .5, 128]], op=[[tP - .001, 0], [tP, 1], [N3[1] - .1, 1], [N3[1], 0]], ancla="courier_q", vuelve="el MISMO mensajero, ya parado"))
    c.append(actor("gibson", q(23225, -20435), tEso - .3, N3[1], [[tEso - .3, "cadera"], [tHas, "habla"]], S=GI, giro=[[tEso - .3, 214], [tHas, 238]], ancla="gibson_b", vuelve="la MISMA Gibson, ya cobrada"))
    c.append(luzp(mas(PG, .5, .5), .62, [[g0 + 1.0, 0], [g0 + 1.6, .55], [tTie, .5], [tMue, .12], [N1[1], .1]], color="#ffdca6", dist=2.2))
    c.append(luzp(mas(X, .22, .3), .42, [[N2[0], .5], [tEnf, .55], [N3[1], .5]], color="#ffd9a0", dist=1.4))
    c.append(LLANO(GI, [(N1[0], tC - .13), N3], "scrubwastes01", "#d8c49a"))
    # el regalo del número uno
    B = mas(U, 0, .4); tB = V1[1] - .35
    c += LOSA(circulo(B, .032, 44), [(tB - .5, None)], elev=.3, grosor=.3, brilloAncho=.16)
    c.append(dict(tipo="regalo_cr", u=B[0], v=B[1], dy=.3, lado=2.9, alto=2.3, giro=24, papel=f"{R}/atlas/texturas/papel_regalo.png", cinta=f"{R}/atlas/texturas/liston.png", t0=tB, t_tapa=tReg, t_abre=tReg + .42, t1=g1 + 1))
    c.append(cosa("calavera", B, tReg - .1, g1 + 1, ancho=1.55, giro=[[tReg, 214], [tCal + .3, 190], [g1, 176]], dy=.35, sombraSuelo=.385, mancha=1.5, realceTex=.45, op=[[tReg - .1, 1], [g1 + 1, 1]], ancla="calavera"))
    c.append(dict(tipo="contacto_cr", items=[dict(t0=tReg + .5, t1=g1 + 1, op=[[tReg + .5, 0], [tReg + .8, 1]], rx=r_, rz=z_, pts=[[0, *mas(B, *d_)]], giro=0, dy=.382) for r_, z_, d_ in ((.95, .85, (.1, .02)), (.55, .5, (0, .05)))], decorado=True))      # 31-dic: la calavera pesa sobre el cartón
    c.append(polvo(tB + .42, .8, punto=B, radio=1.6, n=26, tam=.4, vel=.8, sube=.3, color="#7fae7c", op=.5, semilla=71)); c.append(polvo(tReg + .95, .8, punto=B, radio=2.6, n=30, tam=.4, vel=.7, sube=.3, color="#7fae7c", op=.45, semilla=72))
    c.append(luzp(mas(B, 1.8, 3.2), 3.4, [[tB - .3, 0], [tB + .2, 9], [g1, 9]], color="#ffe2b4", dist=8)); c.append(luzp(mas(B, -2.4, -1.2), 2.6, [[tReg + .3, 0], [tCal, 6], [g1, 6]], color="#8fc7ff", dist=6))
    c.append(cielo([N1], arriba="#6f7a86", abajo="#e3cf97", niebla="#a89a6a", dens=.016, nube=("#f3e6c4", .55), sierra=("#6d6448", "#8f8765")))
    c.append(cielo([N3], arriba="#6f7a86", abajo="#e3cf97", niebla="#a89a6a", dens=.016, nube=("#f3e6c4", .55), sierra=("#6d6448", "#8f8765")))
    for x in c:
        if x.get("tipo") == "modelo" and x.get("op"): x["op"] = [[t, .998 if v == 1 else v] for t, v in x["op"]]
    DE = lambda t, d_=0.0, l=0.0: mas(rey(t), d_, l)                          # d_ > 0 = detrás de él (al este)
    cam_ = [cam(g0, U[0] - .012, U[1] + .03, 27, 62, 0), cs(g0 + 1.35, q(23700, -20600), 9.5, 30, 10, .5), cs(tAnc + .35, mas(PG, .10, 0), 1.62, 9, 20, .33), cs(tTom - .1, mas(PG, .12, 0), 1.30, 6, 26, .36), cs(tRey + .1, mas(PG, .5, 0), 1.7, 8, 22, .36),
            cs(tMam + .75, DE(0, .02), 1.25, 8, -8, .20), cs(tY - .05, DE(0, 0), 1.08, 7, -16, .19), cs(tY + .75, DE(tY + .75, -.12), 1.35, 6, -20, .19), cs(tCor + .1, DE(tCor + .1, -.2), 1.55, 6, -14, .19), cs(tTie - .3, DE(tTie - .3, -.3), 1.85, 7, -4, .2), cs(tTie + .3, mas(PG, 1.44, .12), 2.85, 9, 7, .22),
            cs(tMue - .05, mas(PG, .84, .28), 2.45, 13, 18, .16), cs(N1[1] - .05, mas(PG, .62, .24), 1.95, 14, 27, .17), cs(tC, mas(PG, .61, .24), 1.9, 14, 28, .17), cs(tC + .012, mas(X, 0, .02), .72, 34, -10, .05),
            cs(tSet, mas(X, 0, 0), .60, 33, -6, .03), cs(tCer + .1, mas(X, .01, 0), .52, 36, 2, .03), cs(tEnf - .1, mas(X, .06, -.02), .62, 24, 8, .06), cs(tOtr + .1, mas(PX, 0, 0), 1.06, 7, 16, .18), cs(tPer + .5, mas(PX, 0, 0), 1.0, 5, 20, .185),
            cs(tSec, mas(PX, -.12, -.05), 1.72, 8, 12, .27), cs(tExp, mas(PX, -.16, -.08), 1.84, 9, 7, .28), cs(V1[0] + .3, mas(PX, -.18, -.1), 1.94, 10, 3, .29),
            cam(N3[1] + .2, U[0], U[1], 16, 52, -6), cam(tB - .3, B[0], B[1], 15, 52, -12), cs(tB + .9, B, 11.5, 34, -8, 1.5), cs(tReg, B, 10.2, 30, -2, 1.6), cs(tCal, mas(B, 0, 0), 8.0, 31, 5, 1.05), cs(g1, mas(B, 0, 0), 6.6, 27, 9, .95)]
    hud = [dict(tipo="zona", t=g0, texto="CHATARRERÍA DE GIBSON"), dict(tipo="anio", t=g0, valor=2281), dict(tipo="zona", t=tB - .3, texto=""),
           dict(tipo="marcador", ancla="novac", t0=g0 - .6, t1=g0 + 1.25, titulo="Novac", largo=60),
           dict(tipo="marcador", ancla="gibson", t0=tAnc + .3, t1=tRey + .25, titulo="La vieja Gibson", sub="Vive sola con sus perros", largo=40),
           dict(tipo="marcador", ancla="rey", t0=tMam + .55, t1=tY + .05, titulo="Rey", largo=50),
           dict(tipo="hueso", t0=tSet - .05, t1=tEnf - .1, xy=(1590, 300), titulo="700 CHAPAS", sub="REY"),
           dict(tipo="marcador", ancla="rex", t0=tOtr, t1=tEso + .68, titulo="Rex", sub="El enfermo", largo=50, color="#ffc04a"),
           dict(tipo="nota_pip", t0=tEso + .7, t1=V1[0] + .05, xy=(120, 150), titulo="Nothin' But a Hound Dog", sub="MISIÓN SECUNDARIA", t_exp=tExp - .1)]
    VENTANAS["T1"] = [[round(V1[0], 2), round(V1[1], 2), "intro_2 «Esto es Radio Yermo… quince misiones más crueles de Fallout» (clips reales de varias misiones)"]]
    SOL["T1"] = [[g0, [-20, 40, 42]], [tTie - .1, [-24, 38, 40]], [tMue + .3, [-66, 12, -34]], [N1[1], [-67, 10, -35]], [N1[1] + .3, [-34, 34, 36]], [g1, [-34, 34, 36]]]
    PRO_TOMA["T1"] = dict(lente=dict(obturador=[[g0, .5], [N2[1] - .6, .5], [N2[1] - .2, .2], [V1[0], .2], [V1[0] + .6, .5]]), color=dict(exposicion=[[g0, .92], [tTie, .95], [tMue + .3, .78], [N1[1] - .06, .72], [tC - .03, .01], [tC + .035, .01], [tC + .2, .95], [g1, .95]], sat=.98), niebla=dict(rayos=[[g0, .2], [tTie, .22], [tMue, .5], [N1[1], .5], [N1[1] + .3, .15]]))
    toma("T1", g0, g1, c, cam_, hud, sol=[-20, 40, 42], focoRango=.16, near=.008, sobreSuelo=.03,
         desenfoque=[[g0, 10], [tAnc, 4], [tMam, 4], [tCor, 3], [tMue, 3], [tSet, 4], [tEnf - .2, 3], [tOtr, 2], [tSec, 2], [tB, 5], [g1, 7]],
         anclas=anclas(plato=[*X, .06], novac=[*L["novac"], .3]),
         estrella=["«Lo que tiene para él es la muerte» → el sol se cae y la sombra de Gibson, con el brazo en alto, se alarga por el patio hasta el perro que sigue corriendo → principio 1 (la metáfora hecha cosa)",
                   "«setecientas chapas por su cerebro» → el plato de lámina del perro se llena de chapas como si fueran croquetas → principio 3 (el dato es un objeto)",
                   "«el regalo es una calavera» → salta la tapa del regalo, las cuatro paredes caen y ahí está → principio 8 (remate)"])


# ====================================================================== T2 · p15_0..p15_4 · REPCONN y Chris Haversam (~49 s)
# Un cohetito cruza el mapa de Novac a REPCONN → el centro real brota en maqueta → la cámara se mete al foso de lanzamiento: la secta mira su cohete → Chris, de espaldas, con la llave
# → [clip: pielsuave] → él y un necrófago, misma pose → la calva → el lavabo de su refugio, con el pelo cayendo → [clip: compañero] → se va andando por el mapa
# → ★ toda la secta voltea hacia él, uno por uno → aprieta la última pieza → los cohetes suben detrás y él se queda → ★ la tobera del último le queda de aureola.
RD = DIO("repconn_domo")      # la cúpula del foso y su antena: por ahí se mete la cámara
FOSO = dict(uv=RD["uv"], centro=[9000, -3150, 7136], escala=.004, estiraY=1.0, n="repconn_foso")
RZ = DIO("repconn_zona")


def _T2():
    a, b, c_, d, e_ = "p15_0", "p15_1", "p15_2", "p15_3", "p15_4"
    g0, g1 = F(a) - M, E(e_) + .3
    tVue, tCen, tNov, tSec, tNec, tQui, tMec, tChr, tPie, tDes, tPor, tTam, tNe2 = W(a, "vuela"), W(b, "centro"), W(b, "novac"), W(b, "secta"), W(b, "necrofagos"), W(b, "quiere"), W(b, "mecanico"), W(b, "chris"), W(b, "pielsuave"), W(b, "desprecio"), W(b, "porque"), W(b, "tambien"), W(b, "necrofago", 1)
    tNo, tCal = F(c_), W(c_, "calvo")
    tRea, tRef, tEmp, tPel, tCon, tUn, tHiz = W(d, "reactor"), W(d, "refugio"), W(d, "empezo"), W(d, "pelo"), W(d, "conclusiones"), W(d, "un"), W(d, "no", 1)
    tCru, tTod, tHum, tLoN, tDsp, tDia, tDej, tTie, tPre, tNom, tSan = W(e_, "cruel"), W(e_, "toda"), W(e_, "humano"), W(e_, "necesitan"), W(e_, "despegar"), W(e_, "dia"), W(e_, "dejar"), W(e_, "tierra"), W(e_, "premio"), W(e_, "nombran"), W(e_, "santo")
    q = lambda x, y: pt(FOSO, x, y); e = FOSO["escala"]; NV, RU, V34 = L["novac"], FOSO["uv"], L["vault_34"]
    V1 = (tPie - .2, tPor - .1); V2 = (tUn - .15, tHiz - .1)
    A1 = (tSec - .75, tRea - .15); A2 = (tHiz + 1.55, g1 + 1)
    foso = lambda A, i, **k: ciudad(FOSO, "repconn_foso", A[0], A[1], **({"vuelve": "el MISMO foso, que la voz retoma"} if i else {}), **k)
    c = [MAPA()] + EN_MAPA(RZ, tCen - .75, tSec + .1, n="repconn_zona_llano", tierra=(RZ["uv"], 6.6, 5.4), semilla=3) + EN_MAPA(RD, tCen - .35, A1[0] + .55, n="repconn_domo_llano", oculta="hatch", tierra=(RD["uv"], 5.2, 4.4), semilla=9)
    c.append(dict(tipo="tierra_m15", u=RU[0], v=RU[1], rx=4.4, ry=4.4, tex=f"{R}/atlas/texturas/asphaltwasteland01.png", tam=1.4, tono="#4a443c", brillo=.8, semilla=6, t0=A1[0], op=[[A1[0] + .3, 0], [A1[0] + .55, 1], [A1[1] - .4, 1], [A1[1], 0], [A2[0] + .1, 0], [A2[0] + .4, 1]], yFija=-.004, decorado=True, vuelve="el fondo de los fosos"))
    # el cohetito que cruza de Novac a REPCONN
    K = []
    for i in range(9):
        k = i / 8; p = a_lo_largo([NV, [(NV[0] + RU[0]) / 2, (NV[1] + RU[1]) / 2 - .035], RU], k); K.append([tVue - .1 + (tCen - .25 - tVue + .1) * k, *p, .35 + 3.6 * math.sin(math.pi * k)])
    c += vuelo(MF + "cohete_repconn.glb", K, frente=180, tumba=[[K[0][0], -42], [K[4][0], 0], [K[8][0], 42]], estela=dict(color="#ffd9a0", ancho=.16, cola=3.2), sombra=(.02, 1.6), ancho=.95, t0=K[0][0], t1=K[8][0] + .1, op=[[K[0][0], 0], [K[0][0] + .2, 1], [K[8][0], 1], [K[8][0] + .1, 0]], realceTex=.3)
    c.append(ruta([NV, [(NV[0] + RU[0]) / 2, (NV[1] + RU[1]) / 2 - .035], RU], tVue - .1, tCen - tVue, color="#ffc04a", ancho=.12, hasta=A1[0] + .1))
    c.append(polvo(tCen - .3, 1.0, punto=RU, radio=2.2, n=34, tam=.4, vel=.8, sube=.5, color="#a08a5e", op=.5, semilla=8))
    # el foso
    c.append(foso(A1, 0, oculta="reprocket"))
    c.append(foso((A2[0], tDia - .35), 1, oculta="reprocket")); c.append(foso((tDia - .35, A2[1]), 1, entra="no", op=[[tDia - .35, 1], [A2[1], 1]], oculta="reprocket|replauncher|barrel02_006"))
    # la secta, mirando su cohete
    J = q(8700, -2880); G = [q(8520, -2960), q(8640, -2700), q(8800, -2790), q(8480, -2800)]
    c.append(actor("jason", J, tSec - .1, tMec + .1, [[tSec - .1, "quieto"], [tNec + .3, "habla"]], S=FOSO, giro=[[tSec - .1, 205], [tNec + .3, 236]], ancla="jason"))
    for i, p in enumerate(G):
        t = tSec + .05 + .16 * i; c.append(actor("brillante", p, t, tMec + .1, [[t, "quieto"], [tNec + .1 * i, "mira"]], S=FOSO, giro=[[t, 210 + 9 * i], [tQui - .3 + .1 * i, 238 - 4 * i]], vuelve="otro de la secta", ancla=f"g{i}"))
    c.append(luzp(mas(J, .15, .25), .55, [[tSec, 0], [tSec + .5, 1.1], [tMec, 1]], color="#7dff9a", dist=2.4))
    # Chris y su llave
    PC = q(9000, -3235)
    c.append(actor("chris", PC, tMec - .25, V1[0] + .3, [[tMec - .25, "repara"], [tChr + .9, "quieto"]], S=FOSO, giro=[[tMec - .25, 292], [tChr + .75, 292], [tChr + 1.35, 196]], ancla="chris"))
    c.append(luzp(mas(PC, .35, -.05), .34, [[tMec, 0], [tMec + .1, 2.2], [tMec + .22, .2], [tMec + .5, 2.4], [tMec + .62, .2], [tChr, 2.0], [tChr + .15, .2], [tChr + .5, 1.8], [tChr + .8, 0]], color="#ffd08a", dist=1.1))
    # misma pose, dos caras
    PN = q(8890, -3235)
    c.append(actor("chris", PC, V1[1] - .3, A1[1], [[V1[1] - .3, "quieto"], [tNe2 + .2, "habla"], [tNo + .2, "quieto"]], S=FOSO, giro=[[V1[1] - .3, 176], [tNe2 + .3, 164]], ancla="chris2"))
    c.append(actor("brillante", PN, V1[1] - .3, tCal - .2, [[V1[1] - .3, "quieto"], [tNo - .1, "mira"]], S=FOSO, giro=[[V1[1] - .3, 176], [tNo - .1, 176], [tNo + .4, 252]], ancla="necro", vuelve="uno de la secta, junto a Chris"))
    c.append(luzp(mas(PC, .02, .12), .78, [[tNo + .8, 0], [tCal, 2.4], [tCal + .3, 1.0], [A1[1], .9]], color="#fff2d8", dist=.9)); c.append(luzp(mas(PN, .1, .8), .6, [[V1[1] - .3, .9], [A1[1], .8]], color="#ffd9a8", dist=2.4))
    # el lavabo del refugio 34
    S34 = dict(uv=V34, centro=[1800, 500, 5816], escala=.004, estiraY=1.0, n="v34_reactor"); LB = pt(S34, 1800, -120); PP = pt(S34, 1800, 560)
    c.append(dict(tipo="tierra_m15", u=V34[0], v=V34[1], rx=2.9, ry=3.1, tex=f"{R}/atlas/texturas/asphaltwasteland01.png", tam=1.0, tono="#55504a", brillo=.8, semilla=14, t0=tRea - .5, op=[[tRea - .5, 0], [tRea - .1, 1], [tCru - .5, 1], [tCru - .1, 0]], yFija=.004, decorado=True, vuelve="el piso del refugio"))
    c.append(ciudad(S34, "v34_reactor_abierto", tRea - .5, tCru - .1, ancla="puerta")); c.append(polvo(tRea - .4, .9, punto=V34, radio=1.6, n=26, tam=.3, vel=.5, sube=.4, color="#7d8a78", op=.45, semilla=12))
    c.append(luzp(mas(PP, 0, .9), 1.1, [[tRea - .1, 0], [tRea + .1, 7], [tRea + .3, 2], [tRea + .5, 8], [tEmp, 6], [tCru - .3, 4]], color="#8dff6a", dist=4)); c.append(luzp(mas(LB, .5, .7), .7, [[tRef - .1, 0], [tRef + .3, 1.6], [tCru - .3, 1.4]], color="#ffe2b8", dist=2.2))
    kL = .0044; c.append(cosa("lavabo", LB, tRef - .1, V2[0] + .3, escala=kL, giro=0, dy=0, mancha=.5, realceTex=.3, entra="sube", ancla="lavabo"))
    for i, t in enumerate((tEmp + .15, tPel - .1, tPel + .45, tCon - .45)):
        P0 = mas(LB, (-.035, .035, -.005, .02)[i], (.01, .005, .03, -.01)[i]); y1 = (.245, .25, .265, .285)[i]; c.append(cosa("pelo_suelto", P0, t, V2[0] + .3, ancho=(.105, .10, .115, .11)[i], giro=[[t, 40 * i], [t + .7, 40 * i + 150]], dy=[[t, .62], [t + .7, y1], [t + .8, y1 + .008], [t + .9, y1]], tumba=[[t, 0], [t + .7, (345, 375, 352, 368)[i]]], op=[[t, 0], [t + .08, 1], [V2[0] + .25, 1], [V2[0] + .3, 0]], mancha=False, posa="mechón que ya cayó al lavabo", decorado=i > 0, vuelve="el MISMO pelo"))
    # se va andando: no hizo caso
    c.append(actor("chris", mas(V34, .3, 3.0), tHiz - .3, tCru - .1, [[tHiz - .3, "camina"]], esc=PL, camina=[[tHiz - .3, *mas(V34, .3, 3.0)], [tCru - .1, *mas(V34, -.7, 6.4)]], ancla="chris3"))
    # ★ toda la secta voltea
    PW = q(8900, -3190); H = [q(8740, -2960), q(8600, -2830), q(8710, -2760), q(8850, -2790), q(8620, -2990)]; TT = [tCru + .1, tTod, tTod + .32, tTod + .6, tTod + .88]
    c.append(actor("chris", PW, A2[0] + .1, tDia - .3, [[A2[0] + .1, "repara"], [tHum + .1, "quieto"], [tLoN - .1, "repara"]], S=FOSO, giro=[[A2[0] + .1, 214], [tHum, 214], [tHum + .45, 172], [tLoN - .3, 172], [tLoN + .15, 236]], ancla="chris4"))
    for i, (p, t) in enumerate(zip(H, TT)):
        o = 95 if i in (0, 1, 4) else 0 if i == 2 else 265; m = mira(p, PW)
        c.append(actor("jason" if i == 2 else "brillante", p, A2[0] + .1, tDia - .3, [[A2[0] + .1, "quieto"], [t, "mira"], [tHum, "quieto"]], S=FOSO, giro=[[A2[0] + .1, o if i != 2 else m + 120], [t, o if i != 2 else m + 120], [t + .3, m]], vuelve="la MISMA secta, que ahora lo mira", ancla=f"h{i}"))
        c.append(luzp(mas(p, 0, .18), .5, [[t - .02, 0], [t + .12, .55], [tLoN, .3], [tDia - .3, .2]], color="#9dffb0", dist=.7))
    LU = [q(9150, -3300), q(9180, -2990), q(9660, -2960)]
    for i, p in enumerate(LU): c.append(luzp(p, .8, [[tDsp - .3 + .3 * i, 0], [tDsp - .2 + .3 * i, 5], [tDia - .35, 4]], color="#66ff7a", dist=3))
    # los cohetes suben; él se queda
    PF = q(8720, -3060); kC = round(e * .62, 6)
    for i, (x, y, t, v) in enumerate(((8500, -2560, tDia + .1, .4), (8960, -2500, tDej - .15, .4), (8722, -2830, tPre + .1, .33))):
        p = q(x, y); y0 = 727 * kC; ks = [[t + dt, round(y0 + v * 2.1 * dt ** 1.8, 3)] for dt in (0, .3, .6, .9, 1.3, 1.7, 2.1, 2.5, 3.0, 3.5)]; ultimo = i == 2; fin = g1 + 1 if ultimo else t + 1.4
        if ultimo: ks = [[t, y0], [t + .6, y0 + .13], [tNom - .25, y0 + .24], [tSan, y0 + .30], [g1 + 1, y0 + .36]]      # 31-dic: a ras del piso la llama no cabía bajo la tobera
        o_ = round(254 * kC * .7071, 4); c.append(cosa("cohete_repconn", mas(p, -o_ + .14, -o_ + .12), tDia - .4, fin, escala=kC, giro=45, tumba=-90, dy=[[tDia - .4, y0]] + ks, mancha=False, sombraSuelo=.012, realceTex=.3, op=[[tDia - .4, 1], [fin - .1, 1], [fin, 0]], ancla=f"cohete{i}", vuelve="los cohetes de la secta, ya de pie", posa="cohete en su plataforma hasta que despega", decorado=i > 0))
        c.append(dict(tipo="chorro_cr", u=p[0], v=p[1], dy=[[tDia - .4, .06]] + [[z[0], round(z[1] - y0 + .06, 3)] for z in ks], radio=.20, largo=.85, op=[[t - .35, 0], [t - .05, 1], [fin - .1, 1], [fin, 0]] if not ultimo else [[t - .2, 0], [t + .1, 1], [tNom, 1.05], [tSan - .1, .95], [g1 + 1, .9]]))
        c.append(luzp(mas(p, 0, .5), .5, [[t - .3, 0], [t, 9], [t + 1.4, 5 if not ultimo else 8], [fin, 0 if not ultimo else 7]], color="#ffab5a", dist=5))
    c.append(actor("chris", PF, tDia - .3, g1 + 1, [[tDia - .3, "quieto"], [tDej, "mira"], [tTie + .2, "triste"], [tNom, "quieto"]], S=FOSO, giro=[[tDia - .3, 176], [tDej, 176], [tDej + .4, 200], [tPre, 200], [tPre + .5, 180]], posa="se queda en tierra: es la frase", ancla="chris5"))
    c.append(dict(tipo="aureola_cr", u=q(8720, -3010)[0], v=q(8720, -3010)[1], dy=.37, radio=.155, op=[[tNom - .3, 0], [tSan - .1, .9], [tSan + .1, 1.25], [g1 + 1, 1.1]], vuelve="el fuego del último cohete"))      # 31-dic (revisor): detrás de SU cabeza y entera, no alrededor de la tobera
    c.append(luzp(mas(PF, .25, .8), .7, [[tDia - .3, .9], [g1, 1.0]], color="#ffe0b8", dist=2.2)); c.append(luzp(mas(PF, 0, -.35), .8, [[tNom, 0], [tSan, 3.2], [g1, 3]], color="#ffb060", dist=1.6))
    Hd = mas(PC, 0, 0)
    cam_ = [cam(g0, (NV[0] + RU[0]) / 2 + .03, (NV[1] + RU[1]) / 2 + .01, 34, 58, 4), cam(tVue + .4, (NV[0] + RU[0]) / 2, (NV[1] + RU[1]) / 2, 30, 52, 0), cs(tCen - .1, mas(RU, 1.5, -2.5), 21, 46, -8, .4), cs(tNov + .1, mas(RU, .8, -1.2), 13.5, 30, -14, .8), cs(A1[0] + .1, RU, 7.5, 44, -12, .6),
            cs(A1[0] + .55, q(8800, -3050), 7.0, 80, -10, .3), cs(tNec - .15, mas(J, -.1, 0), 2.6, 16, -14, .38), cs(tQui + .25, mas(J, -.05, -.05), 2.2, 6, 4, .50), cs(tMec - .3, mas(J, .25, .3), 2.1, 9, 10, .48),
            cs(tMec + .35, mas(PC, .12, 0), 1.55, 11, 24, .33), cs(tChr + .8, mas(PC, .02, 0), 1.12, 7, 10, .37), cs(V1[0] + .1, mas(PC, 0, 0), .92, 5, 4, .40),
            cs(V1[1] - .1, mas(PC, -.22, 0), 1.35, 7, -8, .36), cs(tNe2, mas(PC, -.20, 0), 1.12, 5, 6, .38), cs(tNo + .2, mas(PC, -.10, 0), 1.0, 9, 10, .40), cs(tCal + .2, Hd, .80, 38, 8, .40), cs(A1[1] - .15, Hd, .70, 42, -6, .41),
            cam(tRea - .02, (RU[0] + V34[0]) / 2, (RU[1] + V34[1]) / 2, 38, 56, 0), cs(tRef + .15, mas(V34, 0, .3), 5.6, 30, 12, .5), cs(tEmp, mas(LB, 0, -.1), 1.7, 14, 4, .42), cs(tPel + .5, LB, 1.05, 20, -8, .36), cs(V2[0] + .1, LB, .82, 26, -12, .34),
            cs(V2[1] - .1, mas(V34, 0, 3.6), 6.8, 20, 14, .8), cs(tCru - .45, mas(V34, -.5, 5.8), 5.8, 22, 8, .8), cs(tCru - .28, mas(V34, -.6, 6.2), 5.6, 24, 8, .8),
            cs(tCru + .02, mas(PW, -.25, -.4), 3.1, 24, -14, .36), cs(tTod + .5, mas(PW, -.1, -.6), 2.6, 14, -4, .38), cs(tHum - .05, mas(PW, -.05, -.3), 1.7, 8, 6, .40), cs(tLoN - .15, mas(PW, 0, -.1), 1.35, 6, 9, .40),
            cs(tDsp, mas(PW, .35, -.1), 2.4, 9, -10, .5), cs(tDia - .4, mas(PF, .2, -.6), 4.2, 9, -14, .8), cs(tDia + .15, mas(PF, .1, -.7), 4.8, 1, -10, .95), cs(tDej + .2, mas(PF, .1, -.7), 4.8, 1, -6, 1.0), cs(tTie + .3, mas(PF, .05, -.3), 3.0, 1, -4, .7),
            cs(tPre + .2, mas(PF, 0, 0), 1.6, -4, 2, .50), cs(tNom, mas(PF, 0, 0), 1.0, -6, 0, .49), cs(tSan + .1, mas(PF, 0, 0), .88, -7, 0, .49), cs(g1, mas(PF, 0, 0), .80, -7, 0, .49)]
    hud = [dict(tipo="zona", t=g0, texto="CARRETERA 95"), dict(tipo="zona", t=tCen, texto="CENTRO DE PRUEBAS REPCONN"), dict(tipo="zona", t=tRea - .1, texto="REFUGIO 34"), dict(tipo="zona", t=A2[0], texto="CENTRO DE PRUEBAS REPCONN"), dict(tipo="anio", t=g0, valor=2281),
           dict(tipo="marcador", ancla="novac", t0=tNov - .15, t1=tNov + 1.4, titulo="Novac", largo=50),
           dict(tipo="marcador", ancla="jason", t0=tNec + .35, t1=tMec - .3, titulo="Jason El Iluminado", largo=60),
           dict(tipo="marcador", ancla="chris", t0=tChr + .05, t1=V1[0] - .02, titulo="Chris Haversam", sub="El mecánico", largo=50),
           dict(tipo="dos_iguales", ancla="necro", t0=tPor + .15, t1=tCal - .45, xy=(690, 250), xy2=(1190, 250), t2=tTam, t_no=tNo + .05, l1="NECRÓFAGO", l2="NECRÓFAGO"),
           dict(tipo="diagnostico", t0=tRef + .75, t1=V2[0] + .05, xy=(1290, 250), filas=[[tPel, "Se le cae el pelo"], [tCon - .1, "Conclusión: necrófago"]]),
           dict(tipo="marcador", ancla="chris4", t0=tHum - .05, t1=tLoN + .1, titulo="Humano", largo=60, color="#ffc04a"),
           dict(tipo="santoral", t0=tNom + .1, t1=g1 + .5, t_s=tSan - .05, xy=(960, 885), texto="SANTO")]
    VENTANAS["T2"] = [[round(V1[0], 2), round(V1[1], 2), "p15_1 «A ti te dice pielsuave, con desprecio» (Chris hablando, scene-006)"], [round(V2[0], 2), round(V2[1], 2), "p15_3 «Un compañero le dijo que una cosa no tenía que ver» (gente del Refugio 34, scene-008)"]]
    SOL["T2"] = [[g0, [-30, 34, 30]], [g1, [-30, 34, 30]]]
    PRO_TOMA["T2"] = dict(color=dict(exposicion=[[g0, 1.1], [tSec - .4, 1.05], [tSec, .92], [A1[1], .95], [tRea + .2, 1.05], [tCru, .92], [tDia, .86], [g1, .84]], sat=.97), niebla=dict(rayos=[[g0, .15], [tSec, .5], [A1[1], .5], [tRea + .2, .1], [tCru, .5], [g1, .6]]))
    toma("T2", g0, g1, c, cam_, hud, sol=[-30, 34, 30], focoRango=.18, near=.05, sobreSuelo=.03, desenfoque=[[g0, 8], [tNov, 6], [tNec, 4], [tMec, 3], [tRea, 6], [tEmp, 5], [tCru, 3], [tDia, 3], [tSan, 4], [g1, 5]], anclas=anclas(novac=[*NV, .5]),
         estrella=["«toda la secta sabe que es humano» → los cinco están de espaldas y voltean hacia Chris uno por uno, y solo él no se entera → principio 5 (el secreto se ve en las miradas)",
                   "«se le empezó a caer el pelo» → los mechones caen al lavabo del refugio mientras el reactor parpadea detrás → principio 3 (el dato es un objeto)",
                   "«lo nombran santo» → el fuego de la tobera del último cohete queda justo detrás de su cabeza, como aureola → principio 1 (la metáfora hecha cosa)"])


# ====================================================================== T3 · p14_0..p14_6 · Refugio 34 (~62 s)
# Las pisadas de Chris, al revés, de REPCONN al refugio → bajo el papel del mapa se prenden ventanitas: «abajo quedó gente» → la milpa se seca surco por surco → el rastro verde corre hasta el refugio
# → [clip: necrófagos] → el cuarto real de la terminal con el agua subiendo → [palanca 2D] → los que salieron llegan al campo → [clip: el líder] → ★ el soldado pasa de largo frente a la familia y levanta la caja de mazorcas.
GR = DIO("granjas_campo")
AE = DIO("aerotech_campo")


def _T3():
    n0, a, b, d, s_, e_, z_ = (f"p14_{i}" for i in range(7))
    g0, g1 = F(n0) - M, E(z_) + .3
    tCat, tRef, tDej, tTre, tAba, tQue, tGen = W(n0, "catorce"), W(a, "refugio"), W(a, "dejo"), W(a, "treinta"), W(a, "abajo"), W(a, "quedo"), W(a, "gente")
    tUno, tRep, tCon, tMue, tCos, tSig, tRad, tHas, tEse, tAde = F(b), W(b, "republica"), W(b, "contratan"), W(b, "mueren"), W(b, "cosechas"), W(b, "sigues"), W(b, "radiacion"), W(b, "hasta"), W(b, "ese"), W(b, "adentro")
    tTer, tMen, tMi, tAlg, tAtr, tPue, tAyu, tFav = W(d, "terminal"), W(d, "mensaje"), W(d, "mi"), W(d, "algunos"), W(d, "atrapados"), W(d, "puertas"), W(d, "ayuda"), W(d, "favor")
    tSal, tAca, tCam, tLid = W(e_, "salvas"), W(e_, "acaban"), W(e_, "campo"), W(e_, "su")
    tLaR, tCie, tSol, tPre, tEsc, tVer = F(z_), W(z_, "cierto"), W(z_, "solo"), W(z_, "premia"), W(z_, "escoges"), W(z_, "verduras")
    RU, V34 = L["repconn_test_site"], L["vault_34"]
    V1 = (tAde + .1, F(d) - .15); V2 = (F(s_) - .15, F(e_) - .12); V3 = (tLid + .1, F(z_) - .25)
    A1 = (tUno - .55, tSig + 1.0); A2 = (V1[1] - .4, V2[0] + .4); A3 = (V2[1] - .4, g1 + 1)
    # las pisadas desandadas
    CM = [RU, mas(RU, 3.4, -9), mas(V34, -5.5, 17), mas(V34, -2.2, 7.5), mas(V34, 0, 1.6)]; dC = tTre + .15 - (g0 + .15)
    c = [MAPA(), dict(tipo="huellas", ruta=CM, t0=g0 + .15, dur=dC, paso=1.15, tam=1.05, lado=.34, color="#ffd27a", fresca=.4, dy=.05, op=[[g0, 1], [tAba - .4, 1], [tAba - .05, 0]])]      # 31-dic (revisor): pisadas y guiones se van antes de que se enciendan las ventanitas
    c.append(ruta(CM, g0 + .1, dC, color="#c98f2e", ancho=.07, hasta=tAba - .05)); c += LOSA(ovalo(V34, .021, .017, 40), [(tTre - .35, tUno - .8)], elev=.22, grosor=.25)
    # la gente que quedó abajo: ventanitas bajo el papel, en tres pisos
    PV = []
    for i in range(3):
        for j in range(7):
            if (i, j) in ((0, 0), (0, 6), (2, 5)): continue
            PV.append([*mas(V34, -2.25 + .75 * j, 2.45 + .85 * i), round(tAba - .05 + .19 * i + .11 * ((j * 3) % 7) + (.35 if j % 3 == 1 else 0), 3)])
    c.append(dict(tipo="ventanas_cr", puntos=PV, ancho=.40, alto=.46, color="#ffb35c", op=[[tAba - .1, 1], [tUno - .55, 1], [tUno - .3, 0]]))
    c.append(luzp(mas(V34, 0, 3.3), .5, [[tAba, 0], [tGen, 4], [tUno - .6, 4], [tUno - .3, 0]], color="#ffb35c", dist=6))
    # la milpa se seca surco por surco
    q = lambda x, y: pt(GR, x, y); eg = GR["escala"]; PC = q(-5300, 84700)
    c += EN_MAPA(GR, *A1, n="granjas_campo_llano", tierra=(q(-5250, 85000), 7.5, 6.2), semilla=6, oculta="corn|maize|cropfurrow")
    c.append(PASTO(GR, [[A1[0] + .1, 0], [A1[0] + .4, 1], [A1[1] - .4, 1], [A1[1] - .1, 0]], zona=(-6900, 83300, -3700, 86600), menos=[(-5900, 84050, -4700, 85250)]))
    XS = [-5720, -5560, -5400, -5240, -5080, -4920]
    for i, x in enumerate(XS):
        ts = tMue - .15 + .2 * i
        for j in range(5):
            y = 84180 + 215 * j + (i % 2) * 70; p = q(x + 14 * ((j * 7) % 3 - 1), y); k = 1 + .10 * (((i * 3 + j * 5) % 4) - 1.5); gi = (i * 67 + j * 101) % 360; tj = ts + .05 * j
            sel = dict(mancha=.22, giro=gi, realceTex=.3, entra="no", decorado=not (i == 2 and j == 1), vuelve="la MISMA milpa, mata por mata")
            c.append(cosa("maiz_sano", p, A1[0] + .05, tj + .3, escala=round(eg * k, 5), **sel, op=[[A1[0] + .05, 0], [A1[0] + .3, 1], [tj + .02, 1], [tj + .3, 0]], tumba=[[tj - .1, 0], [tj + .3, 14]]))
            c.append(cosa("maiz_seco", p, tj, A1[1], escala=round(eg * k * .96, 5), **sel, op=[[tj, 0], [tj + .22, 1], [A1[1] - .4, 1], [A1[1], 0]], tumba=[[tj, 6], [tj + .5, 12 + 5 * ((i + j) % 3)]]))
    P1, P2 = q(-5010, 84560 - 420), q(-5180, 84060); PM = q(-5430, 84160)
    c.append(actor("caravanero", P1, A1[0] + .1, A1[1], [[A1[0] + .1, "quieto"], [tMue - .1, "mira"]], S=GR, giro=[[A1[0] + .1, 120], [tMue - .2, 120], [tMue + .3, 150]], ancla="campesino"))
    c.append(actor("caravanero_2", P2, A1[0] + .2, A1[1], [[A1[0] + .2, "quieto"], [tCos, "quieto"]], S=GR, giro=[[A1[0] + .2, 100], [tCos, 160]]))
    c.append(actor("courier", PM, A1[0] + .5, A1[1], [[A1[0] + .5, "escucha"], [tMue + .4, "quieto"]], S=GR, giro=[[A1[0] + .1, 262], [tMue + .3, 262], [tMue + .8, 200]], ancla="mensajero"))
    c.append(luzp(q(-5300, 83950), .7, [[A1[0], 0], [A1[0] + .3, 1.3], [A1[1] - .3, 1.2]], color="#ffe2b0", dist=3.4))
    # el rastro verde: de la milpa al refugio
    TR = [q(-5300, 84900), mas(GR["uv"], 4, -1.5), [(GR["uv"][0] + V34[0]) / 2, (GR["uv"][1] + V34[1]) / 2 - .012], mas(V34, -3, .8), V34]
    c.append(ruta(TR, tSig - .1, tEse - tSig + .3, color="#a6ff3e", ancho=.34, guion=.9, hueco=.12, hasta=V1[0] + .28)); c.append(ruta(TR, tSig + .05, tEse - tSig + .3, color="#e9ffb8", ancho=.09, guion=.9, hueco=.12, hasta=V1[0] + .28, vuelve="el centro del MISMO rastro"))
    for i in range(6):
        p = a_lo_largo(TR, (i + .5) / 6); t = tSig - .1 + (tEse - tSig + .3) * (i + .5) / 6; c.append(dict(nova(t, p, t1=t + 1.4, radio=.9 + .22 * i, color="#a6ff3e", cada=9, intensidad=7 + 2 * i), vuelve="el pulso del MISMO rastro, punto por punto"))
    SA = dict(uv=V34, centro=[2700, 600, 5816], escala=.0021, estiraY=1.0); c.append(ciudad(SA, "v34_agua_abierto", tEse - .55, V1[0] + .3, oculta="goorad|vruinedrubblepilelg02_.*_p7|mainframesmallr01|vfevchamber_000_p4", ancla="boca2")); c.append(polvo(tEse - .5, 1.0, punto=V34, radio=3, n=40, tam=.35, vel=.6, sube=.5, color="#7d8a78", op=.5, semilla=22)); c.append(luzp(mas(V34, 0, .8), .8, [[tEse - .2, 0], [tEse + .1, 9], [V1[0], 7]], color="#a6ff3e", dist=5))
    # la terminal, con el agua que sube
    ST = dict(uv=V34, centro=[3232, -1300, 6080], escala=.004, estiraY=1.0, n="v34_terminal"); w_ = lambda x, y: pt(ST, x, y); PT = w_(3232, -1090)
    c.append(dict(tipo="tierra_m15", u=V34[0], v=V34[1], rx=3.4, ry=3.1, tex=f"{R}/atlas/texturas/asphaltwasteland01.png", tam=1.1, tono="#4c4a44", brillo=.8, semilla=17, t0=A2[0], op=[[A2[0], 0], [A2[0] + .3, 1], [A2[1] - .3, 1], [A2[1], 0]], yFija=.004, decorado=True, vuelve="el piso del refugio"))
    c.append(ciudad(ST, "v34_terminal_abierto", A2[0], A2[1], entra="no", oculta="vclosedlocker|vlocker"))
    AG = [w_(2700, -2000), w_(3860, -2000), w_(3860, -800), w_(2700, -800)]
    c.append(dict(tipo="agua", poligono=AG, dy=[[A2[0], .015], [tMi, .05], [tAyu, .20], [V2[0], .235]], op=[[A2[0], 0], [A2[0] + .3, .8], [A2[1] - .3, .8], [A2[1], 0]], color="#0e2a20", colorClaro="#2f5a44", espuma="#9fd0a8", bordeSuave=.04, escala=5, brillo=.6, vel=1.3))
    c.append(luzp(mas(PT, 0, .28), .52, [[A2[0], 1.0], [tMen, 2.6], [V2[0], 2.4]], color="#7dff9a", dist=1.8))
    c.append(luzp(w_(2900, -1300), 1.0, [[A2[0], .5]] + sum([[[t - .05, .5], [t + .06, 6.5], [t + .55, .5]] for t in (tMi, tAlg, tAtr, tPue, tAyu, tFav)], []), color="#ff3b22", dist=3.6)); c.append(luzp(w_(3600, -1500), 1.1, [[A2[0], 1.0], [V2[0], .9]], color="#ffd6a0", dist=3))
    # el campo de refugiados
    r_ = lambda x, y: pt(AE, x, y); ea = AE["escala"]
    c += EN_MAPA(AE, *A3, n="aerotech_campo_llano", tierra=(r_(620, 76900), 7.2, 6.0), semilla=10)
    for i, (x, y, gi) in enumerate(((60, 77080, 168), (-330, 76930, 150), (1370, 77060, 200))): c.append(cosa("tienda_soldado", r_(x, y), A3[0], g1 + 1, escala=ea, giro=gi, mancha=1.0, entra="no", realceTex=.25, decorado=True, vuelve="las tiendas del campo"))
    c.append(cosa("bandera_rnc", r_(1230, 77290), A3[0], g1 + 1, escala=ea, giro=180, mancha=.3, entra="no", decorado=True)); c.append(cosa("barril", r_(330, 77110), A3[0], g1 + 1, escala=ea, giro=20, mancha=.3, entra="no", decorado=True)); c.append(cosa("litera_rnc", r_(1010, 77130), A3[0], g1 + 1, escala=ea, giro=95, mancha=.6, entra="no", decorado=True))
    FA = [("refugio_m", 560, 76900, 0), ("refugio_f", 690, 76930, .18), ("refugio_m", 810, 76965, .4), ("refugio_f", 470, 76985, .55)]
    for i, (n, x, y, dt) in enumerate(FA):
        t = A3[0] + .1; ll = tCam + .15 + dt; p0, p1 = r_(x + 25, y + 330 + 30 * i), r_(x, y)
        c.append(actor(n, p0, t, V3[0] + .3, [[t, "camina"], [ll, "quieto"], [ll + .4, "mira"]], S=AE, camina=[[t, *p0], [ll, *p1], [V3[0] + .3, *p1]], ancla=f"fam{i}", vuelve="la gente del Refugio 34"))
    # ★ el soldado pasa de largo y levanta la caja
    PF = [r_(530, 77010), r_(640, 77040), r_(745, 77015)]; t = V3[1] - .3; CJ = r_(1010, 76860)
    for i, (n, p) in enumerate(zip(("refugio_f", "refugio_m", "refugio_f"), PF)):
        t2 = tCie + .1 + .18 * i; c.append(actor(n, p, t, g1 + 1, [[t, "quieto"], [t2, "mira"], [tVer + .3, "llora" if n == "refugio_f" else "quieto"]], S=AE, giro=[[t, 150], [t2, 152], [t2 + .5, 196], [tEsc + .2, 215], [tVer, 226]], ancla=f"fila{i}", vuelve="la MISMA familia, que espera"))
    llega = tEsc + .05; s0, s1 = r_(330, 76840), r_(930, 76850)
    c.append(actor("rnc_marcha", s0, t, llega + .02, [[t, "camina"]], S=AE, camina=[[t, *s0], [llega + .02, *s1]], ancla="soldado", op=[[t, 0], [t + .12, 1], [llega - .01, 1], [llega, 0]]))
    c.append(actor("rnc_marcha", s1, llega, g1 + 1, [[llega, "quieto"], [tVer + .15, "saluda"]], S=AE, giro=[[llega, 268], [llega + .35, 268], [tVer, 212]], ancla="soldado2", op=[[llega - .01, 0], [llega, 1]]))
    dyC = [[t, .0], [tVer - .1, .0], [tVer + .35, .13], [g1 + 1, .15]]
    c.append(cosa("caja_madera", CJ, t, g1 + 1, escala=round(ea * .34, 6), giro=8, dy=dyC, mancha=.4, entra="no", realceTex=.3, ancla="caja", posa="la caja espera a que la escojan"))
    for i in range(7): c.append(cosa("maiz_sano", mas(CJ, -.06 + .02 * i, .02 * (i % 3 - 1)), t, g1 + 1, escala=round(ea * .30, 6), giro=50 * i, dy=[[x, round(y + .11, 3)] for x, y in dyC], tumba=[[t, -16 + 5 * i]], mancha=False, entra="no", realceTex=.35, decorado=True, vuelve="la cosecha que sí premian"))
    c.append(luzp(mas(CJ, .05, .35), .65, [[t, .3], [tEsc, .5], [tVer, 3.2], [g1, 2.8]], color="#ffe2a0", dist=1.7)); c.append(luzp(mas(PF[1], 0, .5), .8, [[t, 1.7], [tEsc, 1.5], [tVer + .2, .35], [g1, .3]], color="#ffd9b0", dist=2.6))
    c.append(cielo([(A1[0] + .1, A1[1] - .5), (A3[0], g1 + 1)], arriba="#6f8796", abajo="#cdbb93", niebla="#a89a78", dens=.05, sierra=("#7d7660", "#9c9378")))
    MD = a_lo_largo(CM, .45); MD2 = a_lo_largo(CM, .8)
    cam_ = [cam(g0, *mas(RU, .6, -2.5), 13, 40, -10), cam(tCat + .4, *a_lo_largo(CM, .22), 19, 46, -4), cam(tRef - .2, *MD, 24, 48, 4), cam(tDej + .2, *MD2, 17, 42, 8), cs(tTre + .15, mas(V34, 0, .4), 10.5, 36, 4, .5), cs(tAba + .05, mas(V34, 0, 1.9), 9.0, 44, 0, 0), cs(tGen + .1, mas(V34, 0, 2.6), 7.0, 52, -6, 0), cs(tUno - .5, mas(V34, 0, 2.8), 6.4, 54, -8, 0),
            cs(tUno + .35, q(-5250, 84700), 6.2, 24, -14, .3), cs(tRep, q(-5230, 84150), 3.9, 13, -10, .38), cs(tCon + .3, q(-5220, 84110), 3.2, 10, -2, .36), cs(tCos - .1, q(-5270, 84170), 3.5, 13, 9, .32), cs(tSig - .15, q(-5300, 84260), 4.1, 19, 13, .3),
            cam(tSig + .85, *a_lo_largo(TR, .3), 17, 46, 8), cam(tHas, *a_lo_largo(TR, .7), 19, 48, 4), cs(tEse + .3, mas(V34, 0, 0), 9.5, 32, 0, .6), cs(V1[0] + .2, V34, 7.4, 27, -5, .7),
            cs(V1[1] - .1, w_(3232, -1230), 2.6, 21, 12, .42), cs(tTer + .5, w_(3232, -1170), 1.75, 14, 5, .42), cs(tMi - .1, w_(3260, -1120), 1.15, 9, 0, .40), cs(tAtr, w_(3275, -1105), 1.0, 8, -5, .39), cs(tAyu + .1, w_(3275, -1100), .92, 8, -8, .40), cs(V2[0] + .2, w_(3275, -1100), .86, 9, -9, .41),
            cs(V2[1] - .1, r_(560, 76750), 4.0, 15, -14, .42), cs(tCam, r_(620, 76900), 3.0, 10, -4, .40), cs(V3[0] + .1, r_(640, 76930), 2.3, 7, 4, .40),
            cs(V3[1] - .1, r_(690, 76900), 3.3, 9, -10, .38), cs(tSol, r_(720, 76900), 2.7, 8, -7, .37), cs(tEsc, r_(800, 76880), 2.1, 9, 2, .35), cs(tVer + .1, r_(890, 76860), 1.7, 10, 9, .31), cs(g1, r_(915, 76850), 1.5, 11, 12, .30)]
    hud = [dict(tipo="zona", t=g0, texto="CENTRO DE PRUEBAS REPCONN"), dict(tipo="zona", t=tTre, texto="REFUGIO 34"), dict(tipo="zona", t=A1[0] + .1, texto="GRANJAS DE LA RNC"), dict(tipo="zona", t=tEse, texto="REFUGIO 34"), dict(tipo="zona", t=A3[0] + .2, texto="AEROTECH: CAMPO DE REFUGIADOS"), dict(tipo="anio", t=g0, valor=2281),
           dict(tipo="marcador", ancla="v34", t0=tTre + .1, t1=tQue + .5, titulo="Refugio 34", largo=60),
           dict(tipo="marcador", ancla="campesino", t0=tRep - .1, t1=tMue + .2, titulo="Campesinos de la RNC", largo=60),
           dict(tipo="terminal", t0=tMen - .15, t1=V2[0] + .05, xy=(1180, 250), ancho=610, titulo="ROBCO TERMLINK", lineas=[[tMi - .05, "Mi familia y algunos más"], [tAtr - .1, "están atrapados detrás"], [tPue - .3, "de esas puertas."], [tAyu - .05, "Ayuda, por favor."]], rojo=3),
           dict(tipo="marcador", ancla="fam1", t0=tAca + .1, t1=V3[0] - .05, titulo="La gente del Refugio 34", largo=70),
           dict(tipo="marcador", ancla="caja", t0=tEsc + .35, t1=g1 + .5, titulo="Las verduras", largo=150, color="#ffc04a")]
    VENTANAS["T3"] = [[round(V1[0], 2), round(V1[1], 2), "p14_2 «Adentro, los vecinos ya son necrófagos salvajes» (scene-015)"], [round(V2[0], 2), round(V2[1], 2), "p14_4 entera: animación `palanca` a cuadro completo (capa 2D)"], [round(V3[0], 2), round(V3[1], 2), "p14_5 «Y su líder te dice que ojalá se hubieran quedado» (el líder, scene-019)"]]
    SOL["T3"] = [[g0, [-28, 36, 34]], [g1, [-28, 36, 34]]]
    PRO_TOMA["T3"] = dict(color=dict(exposicion=[[g0, 1.1], [A1[0], 1.0], [A1[1], 1.05], [A2[0], .82], [V2[0], .8], [V2[1], 1.0], [g1, .98]], sat=.98), niebla=dict(rayos=[[g0, .1], [A1[0] + .3, .3], [A1[1], .1], [A2[0], .5], [V2[0], .5], [V2[1], .25]]))
    toma("T3", g0, g1, c, cam_, hud, sol=[-28, 36, 34], focoRango=.18, near=.008, sobreSuelo=.03, anclas=anclas(v34=[*V34, .35]), desenfoque=[[g0, 7], [tTre, 6], [tGen, 6], [tRep, 3], [tCos, 3], [tHas, 6], [tMi, 4], [V2[0], 4], [tCam, 3], [g1, 4]],
         estrella=["«Y abajo quedó gente» → bajo el papel del mapa se van prendiendo las ventanitas de tres pisos de refugio → principio 5 (lo escondido se deja ver)",
                   "«se les mueren las cosechas» → la milpa pasa de verde a paja surco por surco, como una fila de fichas → principio 2 (el dato ocurre delante de ti)",
                   "«solo te premia si escoges las verduras» → el soldado pasa de largo frente a la familia y levanta la caja de mazorcas → principio 8 (remate)"])


# ====================================================================== T4 · p13_0..p13_6 · los tres perros (~74 s)
# Freeside, la escuela del Rey: Rex sentado en la puerta y el domo que le parpadea → [clip: doctor Henry] → la receta → tres donantes, cada uno en su suelo → [clip: peleas] → el patio de Gibson: Rey pegado a ella, los otros perros llegan y se sientan
# → [clip: Gibson] → «perfecto»: Rey cruza de ella hacia ti → Rex sale curado → [clip: el Rey] → ★ de noche, el plato de Rey, solo. No se ve nada de la operación.
FR_ = DIO("freeside_rey")


def _T4():
    n0, a, b, d, e_, f_, z_ = (f"p13_{i}" for i in range(7))
    g0, g1 = F(n0) - M, E(z_) + .3
    tHou, tPer, tRex, tMecP, tRei, tJef, tElv, tLef, tCere, tY, tRec, tOtr, tCer2, tDeO = W(n0, "hound"), W(n0, "perro"), W(a, "rex"), W(a, "mecanico"), W(a, "rey"), W(a, "jefe"), W(a, "elvis"), W(a, "le"), W(a, "cerebro"), W(a, "y"), W(a, "receta"), W(a, "otro"), W(a, "cerebro", 1), W(a, "de", 3)
    tHay, tDon, tVio, tPv, tLup, tPl, tYR, tQue, tGib, tALas, tPel, tAl, tVen = F(b), W(b, "donantes"), W(b, "violetta"), W(b, "perra"), W(b, "lupa"), W(b, "madre"), W(b, "rey"), W(b, "que"), W(b, "gibson"), W(b, "a"), W(b, "peleando"), W(b, "al"), W(b, "venden")
    tAnc, tComo, tFam, tMay, tOt, tPers, tSet = F(d), W(d, "como"), W(d, "familia"), W(d, "mayor"), W(d, "otros"), W(d, "perros"), W(d, "setecientas")
    tSi, tReg, tLe, tOfr, tInm, tQu2, tPre, tYe, tCon, tPerf = F(e_), W(e_, "regateando"), W(e_, "le"), W(e_, "ofreces"), W(e_, "inmortalidad"), W(e_, "que", 1), W(e_, "precio"), W(e_, "y", 1), W(e_, "contesta"), W(e_, "perfecto")
    tCur, tYel, tTem, tHab, tNue = W(f_, "cura"), W(f_, "y"), W(f_, "temido"), W(f_, "habla"), W(f_, "nuevo")
    tEl, tR1, tDue, tR2, tAun, tMej = F(z_), W(z_, "rey"), W(z_, "dueno"), W(z_, "tambien"), W(z_, "a"), W(z_, "mejor")
    V1 = (tY + .05, tRec + .1); V2 = (tALas + .15, tAl - .05); V3 = (tOfr - .15, tPre - .1); V4 = (tHab - .15, F(z_) - .15)
    A1 = (g0 + .5, V1[0] + .5); A1b = (V1[1] - .4, tHay + .25); A2 = (tHay - .1, V2[0] + .3); A3 = (V2[1] - .4, V3[0] + .3); A4 = (V3[1] - .4, E(e_) + .15); A5 = (E(e_) + .1, V4[0] + .3); A6 = (V4[1] - .4, g1 + 1)
    S = FR_; k_ = S["escala"]; s_ = lambda x, y: mas(S["uv"], -(x - S["centro"][0]) * k_, (y - S["centro"][1]) * k_)      # la escuela da la cara al norte: el sitio entero se gira 180° para que mire a la cámara
    OC = "streettraffic|streetlight|streetpost|utilitypole"
    c = [MAPA()]
    def escuela(A, i):
        P0 = s_(1831, -1500)
        c.append(dict(tipo="tierra_m15", u=P0[0], v=P0[1], rx=9.5, ry=8.0, tex=f"{R}/atlas/texturas/asphaltwasteland01.png", tam=1.5, tono="#6b675f", brillo=1.0, semilla=21, t0=A[0], op=[[A[0], 0], [A[0] + .35, 1], [A[1] - .2, 1], [A[1], 0]], decorado=True, vuelve="la calle de Freeside"))
        c.append(ciudad(S, "freeside_rey_llano", A[0], A[1], giro=180, oculta=OC, ancla="escuela", **({"vuelve": "la MISMA escuela, que la voz retoma"} if i else {}), **({"entra": "no"} if i else {})))
        c.append(luzp(s_(1831, -1290), 2.0, [[A[0] + .3, 0], [A[0] + .5, 5], [A[0] + .6, 1.5], [A[0] + .8, 7], [A[1], 6]], color="#b06cff", dist=6)); c.append(luzp(s_(1700, -1150), .9, [[A[0] + .3, 0], [A[0] + .7, 2.2], [A[1], 2.0]], color="#ffd9a4", dist=4))
    escuela(A1, 0); escuela(A1b, 1); escuela(A5, 2)
    c.append(polvo(A1[0] + .1, 1.1, punto=S["uv"], radio=6, n=50, tam=.4, vel=.6, sube=.5, color="#8d8473", op=.5, semilla=18))
    # Rex en la puerta; el domo le parpadea
    RX = s_(1845, -1200); h_ = .335
    c.append(actor("rex", RX, A1[0] + .6, A1[1], [[A1[0] + .6, "sienta"], [tRex, "mira"], [tJef, "jadea"], [tLef, "gime"]], S=S, giro=[[A1[0] + .6, 205], [tRex, 205], [tRex + .5, 176], [tLef, 176], [tLef + .5, 196]], ancla="rex"))
    fl = [[tLef - .1, 0]] + sum([[[t, 2.0], [t + .08, .1]] for t in (tLef, tLef + .22, tLef + .62, tCere, tCere + .16, tCere + .55)], []) + [[V1[0] + .4, .2], [V1[0] + .5, 0]]      # 31-dic (revisor): el foco iba pegado al domo y lo quemaba a blanco; y las luces de A1, A1b y A5 estaban encendidas a la vez
    c.append(luzp(mas(RX, .12, .42), h_ + .08, fl, color="#ff4a30", dist=1.0)); c.append(luzp(mas(RX, -.5, .6), .5, [[A1[0] + .6, 0], [tRex, .9], [A1[1], .9], [A1[1] + .05, 0]], color="#ffe2bc", dist=1.9))
    c.append(actor("courier", s_(1700, -1180), tMecP - .3, A1[1], [[tMecP - .3, "camina"], [tRei + .1, "escucha"]], S=S, camina=[[tMecP - .3, *s_(1520, -1060)], [tRei + .1, *s_(1700, -1180)], [A1[1], *s_(1700, -1180)]], ancla="mensajero"))
    # la receta: Rex la escucha
    c.append(actor("rex", RX, A1b[0], A1b[1], [[A1b[0], "sienta"], [tCer2, "mira_i"], [tDeO - .1, "mira"]], S=S, giro=[[A1b[0], 186], [tCer2, 186], [tCer2 + .5, 168]], ancla="rex_b")); c.append(luzp(mas(RX, .12, .42), h_ + .08, [[A1b[0] - .05, 0], [A1b[0], .2], [tOtr, 1.7], [tOtr + .1, .15], [tCer2, 1.7], [tCer2 + .1, .15], [tDeO, 1.7], [tDeO + .1, .15], [A1b[1], .15], [A1b[1] + .05, 0]], color="#ff4a30", dist=1.0)); c.append(luzp(mas(RX, -.5, .6), .5, [[A1b[0] - .05, 0], [A1b[0], .9], [A1b[1], .9], [A1b[1] + .05, 0]], color="#ffe2bc", dist=1.9))
    # los tres donantes, cada uno en su suelo
    DV, DL, DR = uv_mj(-46465, 65550), uv_mj(89048, 44371), L["gibson_scrap_yard"]; eD = .0125
    for i, (p, t) in enumerate(((DV, tDon), (DL, tDon + .14), (DR, tDon + .28))): c += [ruta(ovalo(p, .040, .036, 36), t, .55, color="#ffc04a", ancho=.5, hasta=V2[0] + .28), luzp(p, 2.0, [[t, 0], [t + .2, 14], [tVio, 6], [tVio + .4, 0]], color="#ffc04a", dist=9)]
    for p, t, tx, tn, sm in ((DV, tVio - .5, "crackeddirtwastes01", "#a58f6c", 31), (DL, tLup - .8, "dirtwastes01", "#b98a62", 32), (DR, tYR - .7, "scrubwastes01", "#b7a478", 33)):
        c.append(dict(tipo="tierra_m15", u=p[0], v=p[1], rx=3.6, ry=2.9, tex=f"{R}/atlas/texturas/{tx}.png", tam=1.0, tono=tn, brillo=1.1, semilla=sm, t0=t, op=[[t, 0], [t + .35, 1], [A2[1] - .08, 1], [A2[1], 0]], decorado=True, vuelve="el suelo de cada donante")); c.append(polvo(t + .1, .9, punto=p, radio=2.4, n=24, tam=.35, vel=.5, sube=.4, color="#a98f74", op=.45, semilla=sm)); c.append(luzp(mas(p, -.8, 1.2), 1.3, [[t, 0], [t + .4, 3.4], [A2[1], 3.2]], color="#ffe0b4", dist=5))
    c.append(actor("violetta", mas(DV, .1, .35), tVio - .35, tLup + .4, [[tVio - .35, "quieto"], [tVio + .5, "ladra"], [tPv + .5, "husmea"]], esc=eD, giro=[[tVio - .35, 150], [tVio + .4, 150], [tVio + .8, 192]], ancla="violetta"))
    for g, du, dv, an, gi in (("fogata_legion", 1.5, -.3, 1.0, 0), ("neumaticos", -1.7, -.9, 1.6, 30), ("barril", 1.9, -1.4, .5, 0), ("caja_madera", -1.3, -.1, .5, 20)): c.append(cosa(g, mas(DV, du, dv), tVio - .3, tLup + .4, ancho=an, giro=gi, mancha=an * .7, realceTex=.25, entra="sube", decorado=True, oculta="FirePitA:?1$", vuelve="utilería del campamento de los Maníacos"))
    c.append(actor("lupa", mas(DL, 0, .3), tLup - .6, tYR + .3, [[tLup - .6, "sienta"], [tPl - .1, "ladra"], [tPl + .9, "quieto"]], esc=eD * 1.12, giro=[[tLup - .6, 206], [tPl, 206], [tPl + .5, 172]], ancla="lupa"))
    for g, du, dv, an, gi in (("estandarte_legion", -1.5, -.5, .9, 180), ("bandera_legion", 1.6, -.6, 1.0, 180), ("tienda_cesar", .2, -2.0, 3.2, 180)): c.append(cosa(g, mas(DL, du, dv), tLup - .55, tYR + .3, ancho=an, giro=gi, mancha=an * .6, realceTex=.25, entra="sube", decorado=True, vuelve="utilería de El Fuerte"))
    for i, du in enumerate((-.75, .8)): c.append(actor("lupa", mas(DL, du, .75), tPl + .3 + .2 * i, tYR + .3, [[tPl + .3 + .2 * i, "sienta"]], esc=eD * .5, giro=170 + 25 * i, vuelve="sus cachorros: es la madre de los perros de la Legión", decorado=True))
    c.append(actor("rey", mas(DR, .3, .45), tYR - .5, A2[1], [[tYR - .5, "quieto"], [tQue, "sienta"], [tGib, "mira"]], esc=eD, giro=[[tYR - .5, 158], [tQue, 158], [tQue + .5, 188]], ancla="rey")); c.append(actor("gibson", mas(DR, -.55, .2), tGib - .9, A2[1], [[tGib - .9, "cadera"]], esc=eD, giro=[[tGib - .9, 196], [tGib, 196], [tGib + .4, 160]], ancla="gibson_m"))
    for g, du, dv, an, gi in (("pila_autos", -1.3, -1.5, 2.6, 20), ("neumaticos_2", 1.7, -.7, 1.2, 0), ("barril", 2.1, .1, .7, 0)): c.append(cosa(g, mas(DR, du, dv), tYR - .45, A2[1], ancho=an, giro=gi, mancha=an * .6, realceTex=.25, entra="sube", decorado=True, vuelve="chatarra de Gibson"))
    # el patio de Gibson, el grupo a la derecha
    q = lambda x, y: pt(GI, x, y); OG = r"carstack04\.?009|tirewall01\.?006|tirepile01\.?008|metalshelving02|car03hulkbodystatic\.?005"; NO = "crueles"
    for i, A in enumerate((A3, A4, A6)):
        c += EN_MAPA(GI, *A, n="gibson_patio_llano", tierra=(q(23600, -20500), 9.5, 8.5), oculta=OG, tex="scrubwastes01", tam=2.0, semilla=4 + i, vuelve="el patio de Gibson, que la voz vuelve a nombrar", entra="no", baja=-.25)
        c.append(PASTO(GI, [[A[0] + .1, 0], [A[0] + .4, 1], [A[1] - .4, 1], [A[1] - .1, 0]], menos=[(22950, -20800, 24500, -20380)]))
    GB, RE, CO = q(23420, -20455), q(23475, -20535), q(23625, -20590)
    c.append(actor("gibson", GB, A3[0] + .05, A3[1], [[A3[0] + .05, "cadera"], [tAnc, "habla"], [tFam - .1, "llama_alto"], [tOt - .2, "habla"], [tSet - .1, "toma"], [tReg, "cadera"]], S=GI, giro=[[A3[0], 132], [tFam - .2, 132], [tFam + .2, 170], [tMay, 170], [tOt, 110], [tSet - .3, 110], [tSet, 134]], ancla="gibson"))
    c.append(actor("rey", RE, A3[0] + .05, A3[1], [[A3[0] + .05, "quieto"], [tVen, "mira"], [tComo, "sienta"], [tMay - .1, "gime"], [tPers, "mira"]], S=GI, giro=[[A3[0], 150], [tComo - .3, 150], [tComo + .3, 196], [tPers, 196], [tPers + .5, 128]], ancla="rey_p"))
    c.append(actor("courier", CO, A3[0] + .05, A3[1], [[A3[0] + .05, "quieto"], [tAnc + .4, "escucha"], [tSi, "explica"], [tLe, "invita"]], S=GI, giro=[[A3[0], 236], [tOt, 236], [tOt + .5, 210], [tSet, 236]], ancla="courier"))
    for i, (x, y) in enumerate(((23712, -20545), (23735, -20603), (23692, -20662), (23482, -20676), (23582, -20668))):      # 31-dic: delante de las llantas (antes 0, 1 y 3 quedaban dentro)
        t = tOt - .5 + .2 * i; ll = t + 1.5; p0, p1 = q(x + 260, y - (30, 60, 90, 110, 120)[i]), q(x, y)
        c.append(actor("rey", p0, t, A3[1], [[t, "corre"], [ll, "sienta"], [ll + 1.4 + .3 * i, ("jadea", "mira", "mira_i", "ladra", "jadea")[i]]], S=GI, esc=round(GI["escala"] * (.92, 1.0, .86, .96, .9)[i], 6), camina=[[t, *p0], [ll, *p1], [A3[1], *p1]], vuelve="los OTROS perros de Gibson", ancla=f"otro{i}", realceTex=(.05, .3, .22, .1, .36)[i]))
    c.append(luzp(mas(GB, .5, .6), .62, [[A3[0], 1.0], [A3[1], .9]], color="#ffdca6", dist=2.6))
    # «perfecto»: Rey cruza de ella hacia ti
    c.append(actor("gibson", GB, A4[0] + .05, A4[1], [[A4[0] + .05, "quieto"], [tCon, "habla"], [tPerf + .05, "cadera"]], S=GI, giro=[[A4[0], 128]], ancla="gibson_2")); c.append(actor("courier", CO, A4[0] + .05, A4[1], [[A4[0] + .05, "invita"], [tPerf, "quieto"]], S=GI, giro=[[A4[0], 246], [tPerf, 246], [tPerf + .4, 226]]))
    RE2 = q(23560, -20600); c.append(actor("rey", RE, A4[0] + .05, tPerf - .1, [[A4[0] + .05, "sienta"], [tCon, "mira"]], S=GI, op=[[A4[0] + .05, 0], [A4[0] + .17, 1], [tPerf - .105, 1], [tPerf - .1, 0]], giro=[[A4[0], 196], [tCon, 196], [tCon + .4, 160]], ancla="rey_q")); c.append(actor("rey", RE, tPerf - .1, A4[1], [[tPerf - .1, "camina"], [tPerf + .75, "mira_i"]], S=GI, camina=[[tPerf - .1, *RE], [tPerf + .75, *RE2], [A4[1], *RE2]], op=[[tPerf - .11, 0], [tPerf - .1, 1], [A4[1] - .1, 1], [A4[1], 0]], ancla="rey_r"))
    c.append(luzp(mas(GB, .5, .6), .62, [[A4[0], 1.0], [A4[1], .9]], color="#ffdca6", dist=2.6))
    # Rex, curado: sale corriendo de la escuela
    R0, R1_ = s_(1831, -1330), s_(1800, -1060); c.append(actor("rex", R0, A5[0] + .15, V4[0] + .3, [[A5[0] + .15, "corre"], [tYel, "ladra"], [tTem - .1, "jadea"]], S=S, camina=[[A5[0] + .15, *R0], [tYel, *R1_], [V4[0] + .3, *R1_]], ancla="rex_c")); c.append(luzp(mas(R1_, .12, .45), .45, [[tCur, 0], [tCur + .4, 1.1], [V4[0], 1.0], [A5[1], 0]], color="#7dffb0", dist=1.1)); c.append(luzp(mas(R1_, -.6, .7), .6, [[A5[0] - .05, 0], [A5[0], 1.1], [A5[1], 1.1], [A5[1] + .05, 0]], color="#ffe2bc", dist=2.4))
    # ★ de noche: el plato de Rey, solo
    X = q(23230, -20620)
    c.append(dict(tipo="tierra_m15", u=X[0], v=X[1], rx=1.1, ry=.9, tex=f"{R}/atlas/texturas/dirtwastes01.png", tam=.42, tono="#cdb88e", brillo=1.1, semilla=8, t0=A6[0], op=[[A6[0], 0], [A6[0] + .1, 1], [g1 + 1, 1]], decorado=True, vuelve="el suelo del patio, de cerca")); c.append(cosa("plato_lamina", X, A6[0] + .05, g1 + 1, escala=round(GI["escala"] * 1.5, 6), giro=20, mide_dy=True, dy=.014, mancha=.2, realceTex=.4, ancla="plato", posa="el plato se queda solo: es la frase", op=[[A6[0], 1], [g1 + 1, 1]]))
    PG = q(23120, -20420); c.append(actor("gibson", PG, A6[0] + .05, g1 + 1, [[A6[0] + .05, "quieto"], [tDue, "camina"]], S=GI, camina=[[A6[0], *PG], [tDue, *mas(PG, .01, -.004)], [g1 + 1, *q(22990, -20170)]], ancla="gibson_n"))
    c.append(luzp(mas(X, .10, .16), .55, [[A6[0], .7], [tR1, 1.5], [tAun, 1.1], [tMej, .35], [g1, .25]], color="#ffca82", dist=1.3)); c.append(luzp(mas(PG, -.8, -1.2), 1.0, [[A6[0], 2.4], [tAun, 2.4], [tAun + .1, .3], [tAun + .25, 2.0], [tMej, 1.6], [tMej + .1, 0]], color="#ffb35c", dist=3.4))
    c.append(cielo([(A1[0], A1[1] - .5), (A1b[0], A1b[1] - .5), (A3[0], A3[1] - .5), (A4[0], A4[1] - .5), (A5[0], A5[1] - .5)], arriba="#39465c", abajo="#c99a6c", niebla="#8b7660", dens=.045, sierra=("#4d4a4a", "#7c6a5c")))
    c.append(cielo([(A6[0], g1 + 1)], arriba="#070b16", abajo="#1c2536", niebla="#121824", dens=.05, sierra=("#0b0f18", "#141b28")))
    U = S["uv"]; K1, K2 = s_(1831, -1300), RX; T_ = q(23360, -20560)
    cam_ = [cam(g0, U[0] + .02, U[1] + .03, 30, 52, -10), cam(tHou, *mas(K1, .3, .5), 13, 30, -12), cs(tPer, mas(K1, 0, .3), 7.6, 13, -6, 1.15), cs(tRex, mas(RX, 0, -.05), 2.4, 9, 6, .50), cs(tMecP + .2, RX, 1.9, 8, 14, .28), cs(tJef, mas(RX, .12, -.08), 2.0, 7, -4, .42), cs(tElv, mas(RX, .1, -.02), 2.3, 3, -12, .42), cs(tCere, mas(RX, .02, 0), 1.25, 10, 8, .29), cs(V1[0] + .1, RX, 1.05, 11, 12, .30),
            cs(V1[1] - .1, mas(RX, -.22, 0), 1.7, 8, -12, .32), cs(tCer2, mas(RX, -.20, 0), 1.45, 8, -4, .31), cs(tHay - .1, mas(RX, -.18, 0), 1.3, 9, 2, .31),
            cam(tDon - .05, (DV[0] + DL[0]) / 2, (DV[1] + DR[1]) / 2, 74, 62, 0), cs(tVio + .35, mas(DV, .1, 0), 6.4, 20, -12, .55), cs(tPv + .8, mas(DV, .1, .1), 4.2, 13, 2, .50), cs(tLup - .75, mas(DV, .1, .1), 4.0, 14, 6, .50), cam(tLup - .3, (DV[0] + DL[0]) / 2, (DV[1] + DL[1]) / 2, 34, 50, 0), cs(tLup + .4, mas(DL, 0, 0), 7.2, 19, 14, .7), cs(tPl + .7, mas(DL, 0, .1), 4.6, 12, -2, .58), cs(tYR - .75, mas(DL, 0, .1), 4.4, 13, -6, .58), cam(tYR - .3, (DL[0] + DR[0]) / 2, (DL[1] + DR[1]) / 2, 32, 50, 0), cs(tYR + .4, mas(DR, 0, 0), 6.4, 19, -14, .7), cs(tGib, mas(DR, -.05, .1), 4.3, 12, 2, .62), cs(V2[0] + .1, mas(DR, -.05, .1), 3.9, 12, 8, .62),
            cs(V2[1] - .1, q(23480, -20540), 2.6, 11, -10, .32), cs(tVen, q(23450, -20540), 2.1, 9, -2, .32), cs(tComo - .2, mas(T_, .05, 0), 1.75, 8, 6, .31), cs(tFam + .2, mas(T_, 0, 0), 1.5, 7, 10, .30), cs(tMay + .1, mas(T_, .1, 0), 1.55, 7, 6, .27), cs(tPers + .5, q(23570, -20540), 2.9, 14, -8, .33), cs(tSet - .1, q(23440, -20540), 2.9, 13, -4, .34), cs(tSi, q(23440, -20540), 2.7, 11, 0, .34), cs(tLe, q(23450, -20540), 2.5, 10, 4, .34), cs(V3[0] + .1, q(23470, -20540), 2.3, 10, 6, .34),
            cs(V3[1] - .1, q(23500, -20530), 1.9, 8, -10, .32), cs(tPerf, q(23520, -20540), 1.55, 7, -2, .30), cs(E(e_) + .1, q(23555, -20560), 1.4, 8, 4, .27),
            cs(E(e_) + .42, mas(R1_, 0, -.3), 3.6, 8, 14, .5), cs(tYel, mas(R1_, 0, -.05), 1.4, 7, 4, .32), cs(V4[0] + .1, mas(R1_, .05, 0), 1.15, 5, -8, .32),
            cs(V4[1] - .1, mas(X, .02, 0), .60, 34, -14, .03), cs(tR1 + .2, mas(X, .02, 0), .40, 30, -6, .03), cs(tDue - .3, mas(X, .02, -.02), .46, 28, -2, .04), cs(tR2, mas(X, -.14, -.30), 1.7, 27, 5, .12), cs(tAun + .3, mas(X, -.20, -.46), 2.1, 27, 8, .15), cs(g1, mas(X, -.24, -.52), 2.3, 28, 10, .15)]
    hud = [dict(tipo="zona", t=g0, texto="FREESIDE"), dict(tipo="zona", t=tHay, texto="EL MOJAVE"), dict(tipo="zona", t=A3[0] + .2, texto="CHATARRERÍA DE GIBSON"), dict(tipo="zona", t=A5[0] + .1, texto="FREESIDE"), dict(tipo="zona", t=A6[0] + .2, texto="CHATARRERÍA DE GIBSON"), dict(tipo="anio", t=g0, valor=2281),
           dict(tipo="marcador", ancla="rex", t0=tRex + .1, t1=tJef - .1, titulo="Rex", sub="El enfermo", largo=60, color="#ffc04a"),
           dict(tipo="receta", t0=tOtr - .35, t1=tHay - .05, xy=(1190, 130), t_a=tOtr, t_b=tDeO),
           dict(tipo="marcador", ancla="violetta", t0=tVio + .1, t1=tLup - .8, titulo="Violetta", sub="La de los Maníacos", largo=70), dict(tipo="marcador", ancla="lupa", t0=tLup + .15, t1=tYR - .8, titulo="Lupa", sub="La de la Legión", largo=70), dict(tipo="marcador", ancla="rey", t0=tYR + .1, t1=V2[0], titulo="Rey", sub="El de la vieja Gibson", largo=70),
           dict(tipo="marcador", ancla="gibson", t0=tAnc + .1, t1=tFam + .1, titulo="La vieja Gibson", largo=50),
           dict(tipo="dos_reyes", t0=tR1 - .1, t1=g1 + .5, xy=(1500, 330), t_b=tR2 - .15, t_c=tMej + .05)]
    VENTANAS["T4"] = [[round(V1[0], 2), round(V1[1], 2), "p13_1 «Y el doctor Henry te da la receta» (scene-022)"], [round(V2[0], 2), round(V2[1], 2), "p13_2 «A las dos primeras hay que ganárselas peleando» (scene-024)"], [round(V3[0], 2), round(V3[1], 2), "p13_4 «le ofreces casi la inmortalidad. Que si de verdad le va a poner precio» (Gibson, scene-026)"], [round(V4[0], 2), round(V4[1], 2), "p13_5 «le habla como a un bebé…» (el Rey y Rex, scene-028)"]]
    SOL["T4"] = [[g0, [-34, 26, 36]], [V4[0], [-34, 26, 36]], [V4[1] - .5, [30, 22, -24]], [g1, [30, 22, -24]]]
    PRO_TOMA["T4"] = dict(color=dict(exposicion=[[g0, 1.05], [A1[0] + .5, .92], [V1[1], .92], [tHay, 1.05], [A3[0], .95], [A5[1], .92], [A6[0], .42], [g1, .36]], sat=.98), niebla=dict(rayos=[[g0, .1], [tPer, .35], [tHay, .1], [A3[0], .25], [A6[0], .5]]))
    for x in c:
        if "vivo_rex" in str(x.get("gltf")): x["oculta"] = "##SkullCap"      # 31-dic (revisor): el vidrio del domo salía blanco y tapaba el cerebro según el ángulo; queda el aro
    toma("T4", g0, g1, c, cam_, hud, sol=[-34, 26, 36], focoRango=.18, near=.008, sobreSuelo=.03, desenfoque=[[g0, 8], [tPer, 5], [tRex, 3], [tCere, 4], [tVio, 5], [tFam, 4], [tPers, 3], [tPerf, 4], [tR1, 5], [g1, 4]],
         estrella=["«Le falla el cerebro» → el domo de Rex parpadea en rojo como un foco flojo y él agacha la cabeza → principio 5 (lo de adentro se ve por fuera)",
                   "«tiene otros perros que cuidar» → los otros cinco entran corriendo y se sientan en fila, y el que se vende queda enfrente → principio 2 (la cuenta se ve)",
                   "«A uno de los dos le fue mejor» → de noche, el plato de Rey se queda solo mientras se apaga la luz de la casa → principio 8 (remate)"])


# ====================================================================== T5 · p12_0..p12_6 · Walter y Ethel (~64 s)
# El Strip de noche: una banca y dos viejitos → su rancho, en chiquito a sus pies, se resbala hasta las botas de Heck → los dos caminando hacia las luces con sus maletas → [clip: Heck y el congelador]
# → tú se lo cuentas → ★ Walter se pone de pie y a Ethel se le queda la mano en el aire → [menú 2D] → el securitrón → [clip] → cercan a Heck en la plaza → la banca vacía y los dos que se van del brazo.
SB = DIO("strip_banca")


def _T5():
    n0, a, b, d, s_, e_, z_ = (f"p12_{i}" for i in range(7))
    g0, g1 = F(n0) - M, E(z_) + .35
    tDoc, tPhe, tWil = W(n0, "doce"), W(n0, "pheeble"), W(n0, "will")
    tBan, tStr, tDos, tVie, tWal, tEth, tMag, tHec, tQui, tRan, tVin, tNew, tCob = W(a, "banca"), W(a, "strip"), W(a, "dos"), W(a, "viejitos"), W(a, "walter"), W(a, "ethel"), W(a, "magnate"), W(a, "heck"), W(a, "quito"), W(a, "rancho"), W(a, "vinieron"), W(a, "new"), W(a, "cobrarselo")
    tTu, tCue, tUno, tAbl, tCor, tW2, tPon, tMuc, tSu, tSuH, tDic, tCua, tYo = F(d), W(d, "cuentas"), W(d, "uno"), W(d, "ablanda"), W(d, "corazon"), W(d, "walter"), W(d, "pone"), W(d, "muchacho"), W(d, "su"), W(d, "su", 1), W(d, "dice"), W(d, "cualquier"), W(d, "yo")
    tFor, tFin, tMat, tY2, tSeg, tH2, tMu, tAcu, tPer, tBus = W(e_, "forma"), W(e_, "fina"), W(e_, "matas"), W(e_, "y", 1), W(e_, "seguridad"), W(e_, "heck"), W(e_, "muere"), W(e_, "acusado"), W(e_, "persona"), W(e_, "buscando")
    tLo, tRui, tPaq, tFam, tSi, tAlc = F(z_), W(z_, "ruina"), W(z_, "paquete"), W(z_, "familiar"), W(z_, "si"), W(z_, "alcanzaba")
    S = SB; e = S["escala"]; q = lambda x, y: pt(S, x, y); U = S["uv"]; ST = L["the_strip_north_gate"]
    V1 = (F(b) - .15, F(d) - .12); V2 = (F(s_) - .15, F(e_) - .12); V3 = (tMat - .12, tY2 + .1)
    A1 = (g0 + .7, tVin + .35); A2 = (V1[1] - .4, V2[0] + .4); A3 = (V2[1] - .4, V3[0] + .4); A4 = (V3[1] - .4, g1 + 1)
    c = [MAPA()]
    for i, A in enumerate((A1, A2, A3, A4)):
        c.append(dict(tipo="tierra_m15", u=U[0], v=U[1], rx=10.5, ry=10.5, tex=f"{R}/atlas/texturas/asphaltwasteland01.png", tam=1.3, tono="#5f5a55", brillo=.9, semilla=23, t0=A[0], op=[[A[0], 0], [A[0] + .35, 1], [A[1] - .4, 1], [A[1], 0]], decorado=True, vuelve="el piso del Strip"))
        c.append(ciudad(S, "strip_banca_llano", A[0], A[1], **({"vuelve": "la MISMA plaza, que la voz retoma", "entra": "no"} if i else {})))
        for (x, y), h, k, col in (((1185, 1740), .95, 2.6, "#ffcf8e"), ((760, 1780), 1.3, 3.2, "#ff5a8c"), ((1330, 1500), 1.2, 1.8, "#59c8ff"), ((760, 2480), 1.4, 3.0, "#ffb35c")): c.append(luzp(q(x, y), h, [[A[0] + .1, 0], [A[0] + .5, k], [A[1], k]], color=col, dist=4))
    c.append(polvo(A1[0] + .1, 1.0, punto=U, radio=6, n=44, tam=.4, vel=.6, sube=.5, color="#7d7468", op=.45, semilla=27))
    BC, WA, ET = q(1190, 1893), q(1162, 1874), q(1220, 1874); M1, M2 = q(1092, 1850), q(1288, 1852)
    banca = lambda A, i: [cosa("banca_strip", BC, A[0], A[1], escala=e, giro=0, mancha=.5, entra="no", ancla="banca", posa="la banca del Strip"), cosa("maleta", M1, A[0], A[1], escala=round(e * .8, 6), giro=74, mancha=.16, entra="no", posa="su equipaje", decorado=i > 0), cosa("baul_viaje", M2, A[0], A[1], escala=round(e * .62, 6), giro=16, mancha=.25, entra="no", posa="su equipaje", decorado=True)]
    # la banca y su rancho, que se resbala hasta Heck
    c += banca(A1, 0)
    c.append(actor("walter", WA, A1[0] + .1, A1[1], [[A1[0] + .1, "sentado"], [tMag + .2, "habla_s"]], S=S, giro=[[A1[0] + .1, 180], [tHec, 180], [tHec + .5, 152]], ancla="walter", posa="motivo")); c.append(actor("ethel", ET, A1[0] + .1, A1[1], [[A1[0] + .1, "sentada"], [tEth + .3, "habla_s"], [tQui + .3, "sentada"]], S=S, giro=[[A1[0] + .1, 176], [tHec, 176], [tHec + .5, 148]], ancla="ethel", posa="motivo"))
    HK = q(1296, 1768); c.append(actor("heck", HK, tMag - .15, A1[1], [[tMag - .15, "quieto"], [tQui + .1, "cadera"]], S=S, giro=[[tMag - .15, 118], [tQui - .2, 118], [tQui + .4, 150]], ancla="heck"))
    G0, G1_ = q(1172, 1775), q(1256, 1722); kq = [[tMag - .4, *G0], [tQui - .05, *G0], [tRan + .25, *G1_], [A1[1], *mas(G1_, .001, .001)]]
    for g, dx, dy_, an, gi in (("granero", 0, 0, .33, 20), ("molino", .17, -.07, .13, 0), ("maiz_sano", -.17, .07, .09, 0), ("maiz_sano", -.13, .12, .09, 40), ("maiz_sano", -.19, .13, .09, 80)):
        c.append(cosa(g, mas(G0, dx, dy_), tMag - .4, A1[1], ancho=an, giro=gi, camina=[[t, *mas([u, v], dx, dy_)] for t, u, v in kq], frente=gi, mancha=round(an * .6, 3), realceTex=.35, entra="sube", ancla="rancho" if g == "granero" else None, decorado=g != "granero", vuelve="el rancho de Walter y Ethel, en chiquito"))
    c.append(dict(tipo="tierra_m15", u=G0[0], v=G0[1], rx=.38, ry=.28, tex=f"{R}/atlas/texturas/dirtwastes01.png", tam=.3, tono="#b99a6e", brillo=1.0, semilla=29, t0=tMag - .4, op=[[tMag - .4, 0], [tMag - .1, 1], [A1[1] - .3, 1], [A1[1], 0]], yFija=.012, decorado=True, vuelve="la tierra que quedó pelona"))
    c.append(luzp(mas(G0, .05, .25), .35, [[tMag - .4, 0], [tMag, 1.3], [tRan + .3, .3], [A1[1], .2]], color="#ffe2a0", dist=.9))
    for i in range(4): t = tQui + .02 + .16 * i; c.append(polvo(t, .6, punto=a_lo_largo([G0, G1_], .1 + .24 * i), radio=.08, n=8, tam=.09, vel=.2, sube=.14, color="#a99878", op=.4, semilla=60 + i))
    # los dos, hacia las luces
    RC = [mas(ST, 2.6, 13), mas(ST, 1.2, 8), mas(ST, .3, 3.4)]; f0, f1 = tVin + .15, V1[0] + .35
    for n, du, dt in (("walter", -.45, 0), ("ethel", .45, .12)): p = [mas(x, du, 0) for x in RC]; c.append(actor(n, p[0], f0 + dt, f1, [[f0 + dt, "camina"]], esc=PL * .9, camina=[[f0 + dt, *mas(p[1], .2, 1)], [f1, *mas(p[2], .1, .6)]], ancla=n + "_m", vuelve=f"los MISMOS viejitos ({n}), en el camino"))
    c.append(ruta(RC, f0 - .1, 1.6, color="#ffcf8e", ancho=.12, hasta=f1)); VN = [mas(ST, dx, dy_) for dx, dy_ in ((-1.6, -1.5), (0, -2.2), (1.7, -1.4))]
    c.append(cosa("lucky38_torre", mas(ST, -.6, -3.2), f0, f1, ancho=3.4, giro=180, mancha=2.2, realceTex=.4, entra="sube", ancla="lucky")); c += [luzp(p, 1.2, [[f0 + .2 + .2 * i, 0], [f0 + .35 + .2 * i, 8], [f1, 7]], color=col, dist=5) for i, (p, col) in enumerate(zip(VN, ("#ff5a8c", "#ffcf6a", "#59c8ff")))]
    # tú se lo cuentas; ★ se levanta
    CO = q(1072, 1786); W1 = q(1150, 1812)
    c += banca(A2, 1); c.append(actor("courier", q(1175, 1560), A2[0], A2[1], [[A2[0], "camina"], [tCue - .2, "explica"], [tCor, "escucha"]], S=S, camina=[[A2[0], *q(1175, 1560)], [tCue - .2, *CO], [A2[1], *CO]], ancla="mensajero"))
    c.append(actor("walter", WA, A2[0], tW2 + .1, [[A2[0], "sentado"], [tAbl, "habla_s"]], S=S, giro=[[A2[0], 180], [tCue, 180], [tCue + .5, 152]], ancla="walter_b", posa="motivo")); c.append(actor("walter", W1, tW2 + .1, A2[1], [[tW2 + .1, "quieto"], [tPon, "habla"], [tCua - .1, "quieto"], [tYo - .1, "habla"]], S=S, op=[[tW2 + .09, 0], [tW2 + .1, 1], [A2[1] - .1, 1], [A2[1], 0]], giro=[[tW2 + .1, 180], [tPon, 166], [tSu, 166], [tSu + .5, 196], [tCua, 196], [tYo, 178]], ancla="walter_c"))
    c.append(actor("ethel", ET, A2[0], A2[1], [[A2[0], "sentada"], [tW2 + .15, "habla_s"], [tSu, "sentada"]], S=S, giro=[[A2[0], 176], [tCue, 176], [tCue + .5, 160], [tW2, 160], [tW2 + .4, 136]], ancla="ethel_b", posa="motivo"))
    c.append(luzp(mas(W1, .05, .35), .62, [[A2[0], .8], [tUno, 1.6], [tW2, 1.4], [tPon + .1, .15], [A2[1], .1]], color="#ffe0b0", dist=1.3)); c.append(luzp(mas(W1, -.4, .3), .55, [[tPon - .1, 0], [tPon + .25, 2.6], [A2[1], 2.4]], color="#ff4a3c", dist=1.6))
    # el securitrón
    kr = lambda n, P0, P1, t0, t1, fin, **k: cosa("securitron_poli", P0, t0, fin, escala=e, frente=180, rumboSuave=.4, camina=[[t0, *P0], [t1, *P1], [fin, *mas(P1, .0005 * (1 if P1[0] > P0[0] else -1), 0)]], mancha=.4, realceTex=.3, entra="no", ancla=n, posa="ya está en su sitio", **k)
    c.append(kr("sec0", q(520, 1960), q(860, 2150), A3[0], V3[0] + .35, A3[1])); c.append(luzp(q(780, 2060), .6, [[A3[0], 2.2], [A3[1], 2.4]], color="#59c8ff", dist=2.2))
    # cercan a Heck en la plaza
    HP = q(745, 2110); c.append(actor("heck", HP, A4[0], tLo + .1, [[A4[0], "quieto"], [tH2 + .1, "habla"], [tAcu + .6, "quieto"]], S=S, giro=[[A4[0], 176], [tSeg, 176], [tSeg + .4, 140], [tMu, 140], [tMu + .4, 200]], ancla="heck_b"))
    for i, (p0, p1, dt) in enumerate(((q(560, 2360), q(650, 2170), 0), (q(960, 2400), q(842, 2178), .25), (q(870, 1900), q(915, 2075), .5))): c.append(kr(f"sec{i + 1}", p0, p1, A4[0] + .05, tSeg + .35 + dt, tLo + .1, vuelve="la seguridad del Strip", decorado=i > 0))
    c.append(luzp(mas(HP, .05, .35), .7, [[A4[0], 1.4], [tMu - .1, 1.4], [tMu, 3.6], [tLo, 3.4]], color="#eaf4ff", dist=1.5)); fl = sum([[[A4[0] + .3 + .5 * i, 3.0], [A4[0] + .55 + .5 * i, .2]] for i in range(int((tLo - A4[0]) / .5))], []); c.append(luzp(mas(HP, -.55, -.1), .7, fl + [[tLo + .1, 0]], color="#ff3b30", dist=2)); c.append(luzp(mas(HP, .6, -.1), .7, [[t + .25, k] for t, k in fl] + [[tLo + .4, 0]], color="#3b7bff", dist=2))
    # la banca vacía: ellos se van del brazo
    Z = (tLo + .1, g1 + 1); c.append(cosa("banca_strip", q(700, 2075), Z[0] - .1, Z[1], escala=e, giro=0, mancha=.5, entra="no", ancla="banca_v", posa="la banca, vacía: es la frase", vuelve="una banca del Strip"))
    for n, x, dt in (("walter", 762, 0), ("ethel", 806, .0)): c.append(actor(n, q(x, 2085), Z[0] - .1, Z[1], [[Z[0] - .1, "camina"]], S=S, camina=[[Z[0] - .1, *q(x, 2085)], [Z[1], *q(x + 24, 2430)]], op=[[Z[0] - .1, 1], [Z[1], 1]], ancla=n + "_f"))
    BO = q(700, 2066)
    for i in range(16): t = tPaq - .1 + (tAlc - tPaq + .1) * i / 15; r_ = .012 + .0085 * math.sqrt(i); an = i * 2.39996; P1 = mas(BO, r_ * math.cos(an) * 1.6, r_ * math.sin(an) * .7); y1 = .118 + .004 * (i % 4); c.append(cosa("chapa_nuka" if i % 4 == 1 else "chapa", P1, t, Z[1], ancho=.038, giro=37 * i % 360, dy=[[t, y1 + .3], [t + .24, y1], [t + .31, y1 + .014], [t + .38, y1]], tumba=[[t, 40 * (i % 7)], [t + .24, 360]], op=[[t, 0], [t + .04, 1], [Z[1], 1]], mancha=False, realceTex=.35, posa="chapa que ya cayó en la banca", decorado=i > 0, vuelve="la paga, chapa por chapa"))
    c.append(luzp(mas(BO, .1, .2), .4, [[Z[0], .5], [tPaq, 1.6], [g1, 1.7]], color="#ffd08a", dist=1.0))
    c.append(cielo([(A1[0], A1[1] - .5), (A2[0], A2[1] - .5), (A3[0], A3[1] - .5), (A4[0], g1 + 1)], arriba="#0a0c1c", abajo="#4a2c4c", niebla="#2c2236", dens=.05, sierra=("#15131f", "#2a2136")))
    wk = lambda t, dv=0: [RC[1][0] + (RC[2][0] - RC[1][0]) * (t - f0) / (f1 - f0), RC[1][1] + (RC[2][1] - RC[1][1]) * (t - f0) / (f1 - f0) + dv]
    cam_ = [cam(g0, *mas(ST, 1, 2), 30, 50, -12), cam(tPhe, *mas(U, 0, .5), 14, 34, -10), cs(tBan, q(1150, 1800), 4.6, 15, -5, .55), cs(tVie, q(1190, 1870), 2.3, 4, -3, .36), cs(tWal + .2, q(1176, 1870), 1.3, 6, 3, .36), cs(tEth + .3, q(1200, 1870), 1.3, 6, -4, .35), cs(tMag + .3, q(1215, 1825), 2.1, 11, -5, .32), cs(tQui - .1, q(1220, 1810), 1.75, 15, -3, .26), cs(tRan + .3, q(1238, 1795), 1.6, 14, 2, .27),
            cs(tVin - .1, q(1235, 1800), 1.75, 13, 4, .3), cs(tVin + .55, wk(tVin + .55, -.004), 7.2, 20, -12, .7), cs(tNew + .5, wk(tNew + .5, -.009), 8.6, 15, -4, 1.1), cs(V1[0] + .2, wk(V1[0] + .2, -.012), 8.2, 13, 2, 1.2),
            cs(V1[1] - .1, q(1165, 1800), 2.7, 11, -6, .36), cs(tCue, q(1160, 1830), 1.9, 8, 4, .36), cs(tUno + .3, q(1180, 1865), 1.35, 6, 7, .35), cs(tCor + .3, q(1184, 1868), 1.15, 5, 3, .35), cs(tW2 + .3, q(1168, 1830), 1.7, 6, -4, .37), cs(tPon + .3, q(1130, 1812), 1.6, 4, -6, .33), cs(tSu + .3, q(1128, 1808), 1.45, 3, -2, .33), cs(tDic, q(1132, 1810), 1.5, 4, 4, .33), cs(tYo + .2, q(1132, 1808), 1.25, 3, 7, .33), cs(V2[0] + .1, q(1132, 1808), 1.2, 3, 8, .33),
            cs(V2[1] - .1, q(700, 2050), 2.8, 9, -14, .40), cs(tFor, q(730, 2080), 2.4, 7, -6, .38), cs(V3[0] + .1, q(800, 2110), 1.7, 5, 6, .38),
            cs(V3[1] - .1, q(745, 2110), 3.0, 15, -16, .36), cs(tSeg, q(745, 2110), 2.5, 11, -6, .37), cs(tMu, q(745, 2110), 1.8, 7, 2, .38), cs(tAcu + .3, q(748, 2110), 1.35, 5, 8, .40), cs(tPer + .3, q(762, 2110), 1.25, 5, 12, .40), cs(tLo - .1, q(762, 2110), 1.7, 8, 10, .38),
            cs(tLo + .35, q(740, 2110), 2.3, 9, -4, .34), cs(tRui + .2, q(740, 2110), 2.0, 8, 2, .32), cs(tPaq + .2, q(728, 2100), 1.85, 9, 6, .33), cs(tAlc, q(730, 2105), 1.72, 10, 9, .33), cs(g1, q(732, 2110), 1.7, 10, 11, .35)]
    hud = [dict(tipo="zona", t=g0, texto="NEW VEGAS"), dict(tipo="zona", t=tStr, texto="EL STRIP"), dict(tipo="anio", t=g0, valor=2281),
           dict(tipo="marcador", ancla="walter", t0=tWal, t1=tEth - .05, titulo="Walter", largo=60), dict(tipo="marcador", ancla="ethel", t0=tEth, t1=tMag - .1, titulo="Ethel", largo=60),
           dict(tipo="marcador", ancla="heck", t0=tHec - .05, t1=tRan - .1, titulo="Heck Gunderson", sub="El magnate", largo=50, color="#ffc04a"), dict(tipo="marcador", ancla="rancho", t0=tRan, t1=tVin + .1, titulo="Su rancho", largo=110),
           dict(tipo="apuesta", t0=tSu - .1, t1=V2[0] + .05, xy=(70, 210), t_a=tSu, t_b=tSuH, t_c=tYo),
           dict(tipo="acta", t0=tMu, t1=tLo - .05, xy=(1210, 250), filas=[[tMu + .1, "ACUSADO", "Heck Gunderson"], [tPer - .1, "VÍCTIMA", "Su hijo"]]),
           dict(tipo="marcador", ancla="sec0", t0=tFor, t1=V3[0], titulo="Seguridad del Strip", largo=50)]
    VENTANAS["T5"] = [[round(V1[0], 2), round(V1[1], 2), "p12_2 entera: Heck en el casino y el congelador (scene-031)"], [round(V2[0], 2), round(V2[1], 2), "p12_4 entera: animación `menu` a cuadro completo (capa 2D)"], [round(V3[0], 2), round(V3[1], 2), "p12_5 «Matas al hijo, dejas las pruebas en la suite de su papá» (scene-035)"]]
    SOL["T5"] = [[g0, [-30, 30, 34]], [g1, [-30, 30, 34]]]
    PRO_TOMA["T5"] = dict(color=dict(exposicion=[[g0, .9], [A1[0] + .4, .55], [tVin, .55], [tVin + .5, .85], [V1[0], .85], [A2[0], .55], [g1, .55]], sat=1.0), niebla=dict(rayos=[[g0, .1], [A1[0], .45], [g1, .45]]))
    toma("T5", g0, g1, c, cam_, hud, sol=[-30, 30, 34], focoRango=.18, near=.008, sobreSuelo=.03, desenfoque=[[g0, 8], [tVie, 4], [tWal, 3], [tRan, 3], [tNew, 5], [tCor, 3], [tSu, 3], [tMu, 3], [tAcu, 3], [tPaq, 4], [g1, 5]],
         estrella=["«les quitó el rancho» → el rancho, en chiquito a los pies de los dos, se resbala hasta las botas de Heck → principio 3 (el dato es un objeto)",
                   "«Walter le pone precio al muchacho» → se levanta de la banca, la luz cálida se apaga y la roja de neón le cruza la cara; Ethel se queda sentada → principio 5 (la decisión se ve en la luz)",
                   "«el paquete familiar, sí le alcanzaba» → las chapas caen en la banca vacía mientras los dos se van caminando → principio 8 (remate)"])


# ====================================================================== T6 · p9_0..p9_6 · la familia Weathers (~59 s)
# El río y la caleta en el mapa → [clip: Frank] → la fila de la Legión hacia un lado y Frank corriendo hacia el otro → se llega por el río a la jaula real: tres luces de collar laten → ★ los tres nombres se raspan
# → [clip: la señora Weathers] → ★ ellos ya iban huyendo… y la otra raya que venía detrás es la de Frank → el campo → [clip: Frank] → «Él.»: solo. Sin daño, sin edades, sin explosión.
CJ_ = DIO("cotton_jaula")


def _T6():
    n0, a, b, d, s_, e_, z_ = (f"p9_{i}" for i in range(7))
    g0, g1 = F(n0) - M, E(z_) + .4
    tNue, tLeft = W(n0, "nueve"), W(n0, "left")
    tFra, tLeg, tLle, tEsp, tHij, tSal, tCor, tPid, tVue = F(a), W(a, "legion"), W(a, "llevo"), W(a, "esposa"), W(a, "hijos"), W(a, "salio"), W(a, "corriendo"), W(a, "pide"), W(a, "vuelta")
    tEnc, tRio, tCot, tJau, tCol, tExp, tEsc, tNoP, tQui, tDic, tCap, tQta, tNom = W(b, "encuentras"), W(b, "rio"), W(b, "cottonwood"), W(b, "jaula"), W(b, "collares"), W(b, "explosivos"), W(b, "esclavista"), W(b, "no"), W(b, "quienes"), W(b, "dice"), W(b, "capturados"), W(b, "quita"), W(b, "nombre")
    tCua, tCaz, tIba, tHuy, tDe, tEl = F(s_), W(s_, "capturo"), W(s_, "iban"), W(s_, "huyendo"), W(s_, "de"), W(s_, "el")
    tReg, tFr2, tSab, tSeL = F(e_), W(e_, "frank"), W(e_, "saber"), W(e_, "se")
    AO, CV = L["aerotech_office_park"], L["cottonwood_cove"]; S = CJ_; e = S["escala"]; q = lambda x, y: pt(S, x, y); U = S["uv"]
    V1 = (tFra - .1, tLeg - .2); V2 = (F(d) - .12, F(s_) - .15); V3 = (tSeL - .1, F(z_) - .1)
    B1 = (tEnc - .2, V2[0] + .4); C1 = (V2[1] - .4, tReg + .1); D1 = (tReg - .05, g1 + 1)
    c = [MAPA()]
    # la caleta en el mapa: el agua late y el letrero
    c.append(cosa("bandera_legion", mas(CV, 1.4, -.6), g0, V1[0] + .4, ancho=1.5, giro=180, mancha=.9, realceTex=.3, entra="sube", ancla="cove", op=[[g0, 1], [V1[0] + .3, 1], [V1[0] + .4, 0]])); c.append(luzp(mas(CV, .8, 1.6), 1.6, [[g0, 2], [tNue, 9], [tNue + .5, 3], [tLeft, 9], [tLeft + .5, 3], [V1[0] + .3, 6]], color="#ff6a4c", dist=6))
    # la fila se va a un lado; Frank corre al otro
    MM = mas(CV, -9.5, -13); f0, f1 = V1[1] - .3, B1[0] + .35
    RL = [mas(MM, .8, .6), mas(MM, 3.4, 3.6), mas(MM, 6.0, 7.2)]; RF = [mas(MM, -.6, -.4), mas(MM, -4.2, -3.2), mas(MM, -9.5, -6.5)]
    fila = (("recluta", .0, 1.0), ("weathers", .17, 1.0), ("kenny", .29, 1.0), ("sammy", .40, 1.0), ("vivo_legion_2", .56, 1.0))
    NIN = dict(kenny=.775, sammy=.70); tBor = tEnc + .25      # 31-dic (revisor): los niños, más bajos que su mamá; y las rayas de esta parte se apagan antes de la jaula
    for n, atr, _ in fila:
        m = "recluta" if n == "vivo_legion_2" else n; k0, k1 = .56 - atr, 1.0 - atr * .56
        c.append(actor(m, a_lo_largo(RL, k0 * .55), f0, tCor + .5, [[f0, "camina"]], esc=PL * .82 * NIN.get(n, 1), camina=[[f0, *a_lo_largo(RL, k0 * .55)], [tCor + .5, *a_lo_largo(RL, k1)]], ancla="fila_" + n, vuelve="la fila de la Legión: se los lleva"))
    c.append(ruta(RL, f0, tCor - f0, color="#ff4a3c", ancho=.12, hasta=tBor)); c.append(ruta(RF, tSal - .15, 1.1, color="#ffc04a", ancho=.12, hasta=tBor))
    c.append(actor("frank", RF[0], f0, tSal - .1, [[f0, "quieto"]], esc=PL * .82, giro=[[f0, 230], [tHij, 230], [tHij + .4, 60]], ancla="frank_m")); c.append(actor("frank", RF[0], tSal - .1, f1, [[tSal - .1, "corre"]], esc=PL * .82, camina=[[tSal - .1, *RF[0]], [f1, *RF[2]]], ancla="frank_r"))
    for i in range(6): t = tSal + .1 + .3 * i; c.append(polvo(t, .7, punto=a_lo_largo(RF, (t - tSal + .1) / (f1 - tSal + .1)), radio=.35, n=9, tam=.3, vel=.4, sube=.35, color="#7f9a70", op=.4, semilla=80 + i))
    c.append(flecha(mas(CV, -1, -1), mas(AO, 1, 1), tVue - .75, "#ffc04a", dur=1.1, ancho=.7, arco=5, curva=.10, hasta=tBor))
    # la jaula real, junto al río
    OC = "headpike|transmissionbldgtall|doormetalframe"
    c += ESCENARIO(S, [B1], oculta=OC, suave=True, polv="#b08a5e", semilla=33)
    c.append(PASTO(S, [[B1[0] + .6, 0], [B1[0] + 1.3, 1], [B1[1] - .2, 1], [B1[1] + .3, 0]], menos=[(64900, -88950, 65620, -87880)]))
    c.append(DETALLE(q(65322, -88500), 3.2, 2.6, *B1))
    FM = [("weathers", q(65322, -88318), "habla", 178, .432), ("kenny", q(65248, -88368), "mira", 168, .335), ("sammy", q(65394, -88376), "mira", 192, .30)]
    for i, (n, p, cl, gi, h) in enumerate(FM):
        an = [[B1[0] + .9, "quieto"], [tJau + .25 * i, cl], [tExp, "quieto"], [tDic + .15 * i, cl if i else "llora"]]
        c.append(actor(n, p, B1[0] + .9, B1[1], an, S=S, esc=round(e * NIN.get(n, 1), 6), giro=[[B1[0] + .9, gi], [tEsc - .1, gi], [tEsc + .4 + .1 * i, 236 - 8 * i], [tQta, 236 - 8 * i], [tQta + .4, 182 + 6 * (i - 1)]], ancla=n))
    c.append(dict(tipo="led_cr", puntos=[[*mas(p, 0, .045), h] for _, p, _, _, h in FM], radio=.034, color="#ff2a1c", hz=1.25, desfase=.33, op=[[tCol - .1, 0], [tCol + .15, 1], [B1[1] - .1, 1], [B1[1] + .3, 0]]))
    for i, (_, p, _, _, h) in enumerate(FM): c.append(luzp(mas(p, 0, .13), h, [[tCol, 0]] + sum([[[t, .11], [t + .3, .02]] for t in np.arange(tCol + .1 + .26 * i, B1[1] - .4, .8).round(3).tolist()], []), color="#ff3020", dist=.18))
    ES = q(65570, -88500); c.append(actor("esclavista", ES, tExp - .2, tCap + .05, [[tExp - .2, "camina"], [tEsc + .05, "quieto"], [tQui - .1, "senala"]], S=S, camina=[[tExp - .2, *q(65760, -88380)], [tEsc + .05, *ES], [tCap + .05, *mas(ES, -.002, 0)]], ancla="esclavista")); c.append(luzp(mas(FM[0][1], .3, .9), .8, [[B1[0] + 1, 0], [B1[0] + 1.6, 1.4], [B1[1], 1.3]], color="#ffdcae", dist=2.6))
    c.append(LLANO(S, [B1], "dirtwastes01", "#d8b48a")); c.append(cielo([(B1[0], B1[1])], arriba="#7f9db8", abajo="#e6cda2", niebla="#c9ad88", dens=.02, nube=("#fff1dc", .5), sierra=("#9a7f68", "#b89c80")))
    # ★ ya iban huyendo… de él
    HM = mas(CV, -13, -20); RH = [HM, mas(HM, 5, 3.4), mas(HM, 9.2, 9.0), mas(HM, 12.0, 14.2)]; tL = tCaz + .1
    c.append(ruta(RH, C1[0] + .1, tHuy - C1[0], color="#d8ffe0", ancho=.10, hasta=D1[0] + .45))
    for i, n in enumerate(("weathers", "kenny", "sammy")): c.append(actor(n, a_lo_largo(RH, .30 - .05 * i), C1[0], C1[1], [[C1[0], "camina"]], esc=PL * .82 * NIN.get(n, 1), camina=[[C1[0], *mas(a_lo_largo(RH, .30 - .05 * i), .3 * i, 0)], [tHuy + .1, *mas(a_lo_largo(RH, .80 - .05 * i), .3 * i, 0)], [C1[1], *mas(a_lo_largo(RH, .97 - .05 * i), .3 * i, 0)]], ancla=n + "_h", vuelve="la MISMA familia, antes de la jaula"))
    c.append(cosa("estandarte_legion", mas(RH[3], .9, .4), tCua, tDe + .2, ancho=1.1, giro=180, mancha=.6, realceTex=.3, entra="sube", ancla="legion")); c.append(luzp(mas(RH[3], .4, 1.0), 1.2, [[tCua, 0], [tL, 6], [tIba, 2], [C1[1], 1.5]], color="#ff4a3c", dist=4))
    t2 = tDe - .25; RQ = [a_lo_largo(RH, k) for k in (.0, .22, .46)]; c.append(ruta(RQ, t2, .9, color="#ffb03a", ancho=.26, hasta=D1[0] + .45)); c.append(actor("frank", RQ[0], t2, C1[1], [[t2, "corre"], [tEl + .15, "quieto"]], esc=PL * .9, camina=[[t2, *RQ[0]], [tEl + .15, *RQ[2]], [C1[1], *RQ[2]]], ancla="frank_h")); c.append(luzp(mas(RQ[2], 0, 1.0), 1.2, [[t2, 0], [tEl, 5], [C1[1], 5]], color="#ffb03a", dist=4))
    # el campo: Frank espera; al final, solo
    r_ = lambda x, y: pt(AE, x, y); FP = r_(560, 76880)
    c += EN_MAPA(AE, *D1, n="aerotech_campo_llano", tierra=(r_(560, 76900), 7.2, 6.0), semilla=13, vuelve="el campo de Aerotech, que la voz vuelve a nombrar")
    for i, (x, y, gi) in enumerate(((110, 77190, 172), (1060, 77200, 186))): c.append(cosa("tienda_soldado", r_(x, y), D1[0], D1[1], escala=AE["escala"], giro=gi, mancha=1.0, entra="no", realceTex=.25, decorado=True, vuelve="las tiendas del campo"))
    c.append(cosa("litera_rnc", r_(690, 77090), D1[0], D1[1], escala=AE["escala"], giro=88, mancha=.6, entra="no", decorado=True)); c.append(cosa("caja_madera", r_(450, 76960), D1[0], D1[1], escala=round(AE["escala"] * .34, 6), giro=22, mancha=.35, entra="no", decorado=True))
    c.append(actor("frank", FP, D1[0], V3[0] + .3, [[D1[0], "llora"], [tFr2 - .1, "quieto"], [tSab, "habla"]], S=AE, giro=[[D1[0], 200], [tFr2 - .1, 200], [tFr2 + .4, 128]], ancla="frank_c")); c.append(actor("courier", r_(760, 76800), D1[0], V3[0] + .3, [[D1[0], "camina"], [tFr2, "escucha"]], S=AE, camina=[[D1[0], *r_(1010, 76690)], [tFr2, *r_(715, 76815)], [V3[0] + .3, *r_(715, 76815)]], ancla="mensajero"))
    c.append(actor("frank", FP, V3[1] - .3, g1 + 1, [[V3[1] - .3, "quieto"]], S=AE, giro=180, posa="motivo", ancla="frank_f")); c.append(luzp(mas(FP, .1, .45), .75, [[D1[0], 1.3], [V3[1], 1.6], [tReg + 11, 1.6], [g1, .5]], color="#ffe0b4", dist=1.7))
    c.append(cielo([(D1[0], g1 + 1)], arriba="#3a4256", abajo="#b98a66", niebla="#7a6757", dens=.05, sierra=("#46414a", "#6d5c55")))
    cam_ = [cam(g0, *mas(CV, -4, -4), 27, 50, 14), cs(tLeft, mas(CV, 0, 0), 12, 30, 6, .6), cs(V1[0] + .1, mas(CV, .4, 0), 8.5, 22, -2, .8),
            cs(V1[1] - .1, mas(MM, 1.2, 1.2), 9.5, 32, -12, .5), cs(tEsp, mas(MM, 1.9, 2.2), 7.6, 24, -6, .6), cs(tHij + .3, mas(MM, 1.9, 2.2), 8.6, 25, 0, .6), cs(tCor - .1, mas(MM, -.8, -.4), 11, 26, 8, .6), cam(tPid + .3, (AO[0] + CV[0]) / 2, (AO[1] + CV[1]) / 2, 44, 54, 4), cam(tVue + .2, (CV[0] * 2 + AO[0]) / 3, (CV[1] * 2 + AO[1]) / 3, 36, 52, 0),
            cs(tEnc + .5, q(65500, -89300), 14, 27, 26, .6), cs(tCot - .1, q(65350, -88700), 8.2, 19, 22, .6), cs(tJau - .15, q(65290, -88430), 4.2, 13, 13, .45), cs(tCol + .1, q(65322, -88360), 2.6, 7, 5, .34), cs(tExp + .2, q(65440, -88380), 2.7, 6, -8, .36), cs(tEsc + .3, q(65450, -88410), 2.5, 7, -10, .38), cs(tQui, q(65440, -88410), 2.3, 6, -8, .38), cs(tCap, q(65322, -88345), 1.22, 4, 0, .44), cs(tNom, q(65322, -88345), 1.12, 3, 4, .45), cs(V2[0] + .1, q(65322, -88345), 1.05, 3, 6, .45),
            cam(V2[0] + .6, *mas(U, 0, 1), 9, 34, 0), cs(V2[1] - .1, a_lo_largo(RH, .72), 14, 40, -10, .4), cs(tIba, a_lo_largo(RH, .74), 12.5, 32, -4, .5), cs(tDe - .1, a_lo_largo(RH, .66), 11, 32, 2, .5), cs(tEl + .1, a_lo_largo(RH, .50), 7.4, 22, 6, .7), cs(E(s_) + .1, a_lo_largo(RH, .46), 6.0, 18, 8, .7),
            cs(tReg + .15, r_(620, 76860), 2.9, 11, -12, .38), cs(tSab, r_(625, 76850), 1.9, 7, 0, .38), cs(V3[0] + .1, r_(620, 76855), 1.7, 6, 5, .38),
            cs(V3[1] - .1, mas(FP, 0, 0), 1.25, 3, 0, .42), cs(g1, mas(FP, .06, 0), 2.1, 6, 0, .40)]
    hud = [dict(tipo="zona", t=g0, texto="RÍO COLORADO"), dict(tipo="zona", t=V1[1], texto="EL MOJAVE"), dict(tipo="zona", t=tEnc + .3, texto="COTTONWOOD COVE"), dict(tipo="zona", t=V2[1], texto="EL MOJAVE"), dict(tipo="zona", t=tReg + .1, texto="AEROTECH: CAMPO DE REFUGIADOS"), dict(tipo="anio", t=g0, valor=2281),
           dict(tipo="marcador", ancla="fila_weathers", t0=tLle, t1=tSal, titulo="Su esposa y sus hijos", largo=70), dict(tipo="marcador", ancla="frank_r", t0=tSal + .05, t1=tPid + .1, titulo="Frank", largo=60, color="#ffc04a"),
           dict(tipo="marcador", ancla="esclavista", t0=tEsc + .1, t1=tDic, titulo="El esclavista", largo=50, color="#ff6a4c"),
           dict(tipo="nombres", t0=tCap - .55, t1=V2[0] + .05, t_q=tQta, xys=[[600, 250], [960, 190], [1320, 250]], textos=["KENNY", "SRA. WEATHERS", "SAMMY"]),
           dict(tipo="marcador", ancla="frank_h", t0=tDe + .1, t1=E(s_) + .1, titulo="Frank", largo=60, color="#ffc04a")]
    VENTANAS["T6"] = [[round(V1[0], 2), round(V1[1], 2), "p9_1 «Frank Weathers llora en un campo de refugiados» (scene-053)"], [round(V2[0], 2), round(V2[1], 2), "p9_3 entera: la señora Weathers (scene-056 y 057)"], [round(V3[0], 2), round(V3[1], 2), "p9_5 «Se lo puedes decir… él no se merecía esto» (Frank, scene-059)"]]
    SOL["T6"] = [[g0, [-36, 30, 30]], [g1, [-36, 30, 30]]]
    PRO_TOMA["T6"] = dict(color=dict(exposicion=[[g0, 1.05], [B1[0] + .5, .92], [V2[0], .92], [V2[1], 1.05], [tReg, .85], [g1, .75]], sat=.98), niebla=dict(rayos=[[g0, .1], [B1[0], .3], [V2[0], .3], [tReg, .4]]))
    toma("T6", g0, g1, c, cam_, hud, sol=[-36, 30, 30], focoRango=.18, near=.008, sobreSuelo=.03, desenfoque=[[g0, 7], [tEsp, 5], [tPid, 7], [tCot, 5], [tCol, 3], [tNom, 3], [tIba, 5], [tEl, 5], [tSab, 3], [g1, 4]],
         estrella=["«a los capturados se les quita el nombre» → los tres nombres cuelgan sobre la jaula y un raspón los deja en blanco → principio 3 (el dato es un objeto)",
                   "«ya iban huyendo. De él.» → el rastro de la familia corre por el mapa y la raya que sale detrás no es la de la Legión: es la de Frank → principio 5 (el secreto se ve en el mapa)"])
EXTRA2D = {"T4": [(W("p13_3", "setecientas"), "capa 2D del video: etiqueta 700"), (W("p13_4", "gratis"), "capa 2D del video: etiqueta GRATIS")]}      # lo que pinta efectos.py encima (reparto del coordinador)


def _hoja_eventos():
    """hora de cada letrero 2D (para los sonidos y para revisar a tiempo)."""
    EV = {"_tiempos": "global"}
    for n, hs in HUD.items():
        L_ = []
        for h in hs:
            t = h.get("t0", h.get("t", 0))
            L_.append([round(t, 3), f"{h['tipo']} {h.get('titulo') or h.get('texto') or h.get('l1') or h.get('slug') or h.get('valor', '')}"])
            for k in ("t2", "t_no", "t_q", "t_a", "t_b", "t_c", "t_s"):      # lo que la pieza mete DESPUÉS de entrar (segundo letrero, sello, raspón…)
                if isinstance(h.get(k), (int, float)): L_.append([round(h[k], 3), f"{h['tipo']} · {k}"])
            for f in h.get("filas", []) + h.get("lineas", []):
                L_.append([round(f[0], 3), f"{h['tipo']} · {f[-1] if isinstance(f[-1], str) else f[1]}"])
        EV[n] = sorted(L_ + [[round(t, 3), x] for t, x in EXTRA2D.get(n, [])])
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
    import _glb_sano as GS      # 31-dic: ningún .glb roto (NaN, falta) llega a la fila de la GPU: aquí truena en 1 s
    malos = [(u, GS.revisa(f) if os.path.exists(f) else "NO EXISTE") for u in GS.usados() for f in [os.path.join(GS.R, u.lstrip("/"))]]; malos = [m for m in malos if m[1]]
    for n, (a, b) in LISTA.items():
        print(f"{n:24s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")
    if malos: sys.exit("GLB ROTO (python _glb_sano.py --arregla): " + "; ".join(f"{u} {m}" for u, m in malos))
