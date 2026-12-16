# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D (Pip-Boy) de «Los 25 lugares más PERTURBADORES de Fallout» (Radio Yermo, 15-dic-2026).
Andamiaje copiado de videos/fo_lugares_perturbadores/atlas/tomas.py (ayudantes + contrato del HUD); las TOMAS son nuevas.
PISO DE CALIDAD §R73 (receta _ref_forsaken, §8.16) + modelos reales de NV (§8.17): primer video del canal con ellos.
Mapas en ./mapas (Mojave + marcadores del .esm, FO3 yc_pip, FO4 commonwealth_pip) y ./dlc (Zion, Sierra Madre, Divisoria, Big MT).
Papel = el MAPA ORIGINAL del mundo de New Vegas (Pip-Boy, `../mapas/mojave_original.png`) llevado a 6K con ESRGAN y teñido de
fósforo con la rampa de mg_fo (`../mapas/pipboy.py` → `../mapas/mojave_pip.jpg`). El mapa de FNV NO trae letras: los nombres
son marcadores 2D anclados (HUD, `hud.py`), nunca letras inventadas sobre el papel (§9.2). Lugares: `../mapas/lugares.json`
(191 marcadores de Map:FNV_World_Map, u,v = px/1024 del mapa original).
Cada toma se escribe en SEGUNDOS GLOBALES del video anclados a las PALABRAS de la voz (`../timeline.json`); `toma()` lo pasa a
tiempo local. El MP4 entra en efectos.py como FX tipo="video" (bloque TOMAS, como videos/wow_bandas_9dic/efectos.py).
  python atlas/tomas.py      → atlas/tomas/*.json + atlas/tomas/_lista.json (ventanas globales) + atlas/tomas/_hud.json
  python nucleo/atlas3d/turno.py --yo fo_lugares_perturbadores "python nucleo/atlas3d/render.py videos/fo_lugares_perturbadores/atlas/tomas/<n>.json videos/fo_lugares_perturbadores/atlas/render/<n>.mp4"
  python videos/fo_lugares_perturbadores/atlas/hud.py [<n> …]     → atlas/final/<n>.mp4 (interfaz Pip-Boy anclada + acabado CRT)
Previos del canal con el kit (formas que NO se repiten, U7/§R58): videos/_atlas_yermo (7), videos/fo_mojave_despues (T1-T11)
videos/fo_commonwealth_despues (T1-T12), videos/fo_nv_enemigos (T1-T6) y videos/_atlas_fo_modelos: `chequeo.py --canal radio_yermo` y `repetidos.py`. Sin wow.export en Fallout: el 3D grande solo es diorama del mapa (modo 1); figuras = pegatinas 2D ancladas.

CONTRATO DEL HUD (`HUD[toma] = [...]`, tiempos GLOBALES; lo dibuja hud.py encima del render, con el acabado de fósforo):
  dict(tipo="marcador", ancla=<id de anclas>, t0, t1, titulo, sub=None, color=None|"#hex", lado="arriba"|"abajo", largo=90)
  dict(tipo="pegatina", slug=<pegatinas/slug.png>, ancla=<id> | xy=(x, y) px, t0, t1, tam=260, giro=-4, titulo=None)
       (con ancla: «cb» 30 px por encima del punto; con xy: centrada salvo anc="lt"…)
  dict(tipo="sello", t0, t1, l1, l2=None, color="#hex", xy=(x, y) centro, giro=-8, escala=1)  (sello estampado de mg_fo)
  dict(tipo="aviso", t0, t1, texto, sub=None, xy=(x, y), anc="cm")                      (aviso del Pip-Boy, con sombra)
  dict(tipo="contador", t0, t1, de, a, etiqueta, unidad="", xy=(x, y), anc="cm")        (rueda de `de` a `a` entre t0+.2 y
       t0+1,4 s, curva 1−(1−u)³ de mg_fo.contador; no hay t_a)
  Todo entre y ≈ 90 y 990 px: pestañas en y ≈ 52, línea de abajo en y ≈ 1004. Bahnschrift no trae «→», «▲» ni «▶».
  `python atlas/tomas.py` escribe además tomas/_eventos2d.json (lo que mete el HUD = eventos 2D para el chequeo de huecos).
  dict(tipo="reticula", t0, t1)                                                         (mira cenital con brújula)
  dict(tipo="zona", t, texto) · dict(tipo="anio", t, valor)                             (línea de abajo del marco)
Colores dentro del fósforo (§9.1): RNC = ÁMBAR, Legión = ROJO, House/Lucky 38 = CIAN, Hermandad = ACERO, Khan = ÓXIDO,
bombas = NARANJA, radiación = ÁCIDO, Enclave = MAGENTA. Todo lo demás, verde.
"""
import json
import math
import os
import re
import unicodedata

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/fo_lugares_perturbadores"
W_, H_ = 1920, 1080

_TLP = os.path.join(V, "timeline.json")
if os.path.exists(_TLP):
    TL = json.load(open(_TLP, encoding="utf-8"))
else:                                   # PROVISIONAL (2,5 palabras/s) hasta que el hilo corra `tiempo`: solo para probar
    import importlib.util as _iu
    _sp = _iu.spec_from_file_location("_tlp", os.path.join(AQUI, "_tl_provisional.py")); _m = _iu.module_from_spec(_sp)
    _sp.loader.exec_module(_m); TL = _m.hacer()
    print("⚠ timeline PROVISIONAL (no hay timeline.json): nada de esto se entrega")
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
        c = dict(c)
        for k in list(c):                                         # t0, t1, t, abre y TODA clave t_* (t_fig, t_falla, t_regla…) = hora
            if (k in ("t0", "t1", "t", "abre", "tNo", "tBaja") or k.startswith("t_")) and isinstance(c.get(k), (int, float)) and not isinstance(c[k], bool):
                c[k] = round(c[k] - g0, 3)
        if isinstance(c.get("manchas"), list):                    # charcos_sangre_er1: manchas [{u, v, t}] = hora
            c["manchas"] = [dict(m, t=round(m["t"] - g0, 3)) if isinstance(m.get("t"), (int, float)) else m for m in c["manchas"]]
        if isinstance(c.get("items"), list):
            c["items"] = [dict(it, t=round(it["t"] - g0, 3)) if isinstance(it.get("t"), (int, float)) else it for it in c["items"]]
        for k in ("relieve", "pinturaK", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "brilloK", "oscuro", "zoom",
                  "sat", "focoK", "quema", "marcha", "giro", "cuenta", "tenso", "tumba"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        if c.get("tipo") == "modelo" and isinstance(c.get("camina"), list):   # [[t, u, v], …]
            c["camina"] = [[round(p[0] - g0, 3)] + list(p[1:]) for p in c["camina"]]
        if c.get("tipo") == "jugador_md1" and isinstance(c.get("ruta"), list):   # ruta [[t, u, v], …] en tiempo local
            c["ruta"] = [[round(p[0] - g0, 3)] + list(p[1:]) for p in c["ruta"]]
        if c.get("tipo") == "nidos_nv":                           # puntos = [u, v, t, huevos]
            c["puntos"] = [[p[0], p[1], round(p[2] - g0, 3)] + list(p[3:]) for p in c["puntos"]]
            if isinstance(c.get("rey_t"), (int, float)):
                c["rey_t"] = round(c["rey_t"] - g0, 3)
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


def LOSA(pol, tramos, elev=.8, grosor=.45, brillo=FOSFORO, ancla=None, tinte=None, tinteK=None, **kw):
    """losa que sube en cada (t_sube, t_baja) — t_baja None = hasta el final — con glow y polvo por el borde."""
    E_, S_, O_ = [], [], []
    for a, b in tramos:
        E_ += [[a, 0], [a + .8, elev]]; S_ += [[a - .1, 0], [a + .35, 1]]; O_ += [[a - .1, 0], [a, 1]]
        if b is not None:
            E_ += [[b, elev], [b + .7, 0]]; S_ += [[b + .5, 1], [b + 1.1, 0]]; O_ += [[b + 1.0, 1], [b + 1.2, 0]]
    c = dict(tipo="losa", poligono=pol, tinteK=.03, grosor=grosor, elev=E_, sale=S_, op=O_, brillo=brillo, brilloAncho=1.1,
             canto="#04200c", **kw)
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


M = .4          # cada toma se renderiza .4 s de más a cada lado para el fundido con lo de alrededor (efectos.py: solape .6)

# ======================================================================= TOMAS (frase por frase sobre timeline.json)
# (se escriben al llegar guion.py + timeline.json del hilo director)

# ---------------------------------------------------------------------------------------- material de la Sierra Madre (DLC)
MF = "/videos/_kit_atlas3d/modelos_fo/"
PIP_SM = f"{R}/atlas/dlc/sierra_madre_pip.jpg"                 # mapa del Pip-Boy de Dead Money (fósforo, ESRGAN 4K)
SM = json.load(open(os.path.join(AQUI, "diorama", "sierra.json"), encoding="utf-8"))         # relieve REAL de NVDLC01Villa
SM_POL = json.load(open(os.path.join(AQUI, "diorama", "sierra_pol.json"), encoding="utf-8"))
_ASM = json.load(open(os.path.join(AQUI, "dlc", "afin_sierra_madre.json"), encoding="utf-8"))["_M"]


def uv_sm(x, y):
    """coordenadas de NVDLC01Villa (DeadMoney.esm) → u, v del mapa del Pip-Boy de Dead Money (afín de 5 marcadores)."""
    return [round(x * _ASM[0][0] + y * _ASM[1][0] + _ASM[2][0], 5), round(x * _ASM[0][1] + y * _ASM[1][1] + _ASM[2][1], 5)]


K_SM = SM["escala"]                                              # 0,003152 del motor por unidad del juego
CASINO = uv_sm(-9705, 19547)                                     # REFR nvdlc01_sierramadreext (escala 1,5; rz 5,8469 rad)
FUENTE = uv_sm(-10334, 10349)                                    # la fuente de la villa = centro de sierra_pueblo.glb
CENTRO_SM = SM["uv"]


def alto_sm(z):
    return round(SM["zocalo"] + K_SM * SM["estiraY"] * (z - SM["hmin"]), 3)


# ====================================================================== T1 · GANCHO · intro_1 (casino Sierra Madre, ~14 s)
# «En New Vegas hay un casino que un millonario construyó para salvar a la mujer que amaba. Cuando descubrió que ella lo
# traicionaba, hizo que el ascensor solo pudiera bajar.»
# Entrada desde lo alto del mapa del Pip-Boy de Dead Money con desenfoque → «casino»: brota la Villa con su relieve REAL
# (acantilado de roca) y suben el pueblo (1 073 piezas del .esm) y el casino en su sitio → «millonario construyó»: cámara a
# ras desde la fuente mirando ARRIBA al casino, que se enciende dorado → «traicionaba»: entra la NUBE roja (niebla, cielo y
# ceniza roja) y el dorado se apaga → ★ «el ascensor solo pudiera bajar»: pozo holográfico sobre la entrada, ▲ rojo que se
# tacha y la cabina que cae y se mete bajo tierra (destello dorado al cruzar) → vuelta al mapa sin corte (todo se encoge).
def _T1():
    g0, g1 = F("intro_1") - M, E("intro_1") + .9 + M
    tSube = F("intro_1") - .2                     # promesa 0:07 (15-dic): el casino ya se distingue cuando la voz dice «casino»
    tLleno = tSube + 1.2
    tOro = W("intro_1", "construyo")
    tNube = W("intro_1", "traicionaba") - .2
    tPozo = W("intro_1", "ascensor") - .3
    tNo = W("intro_1", "ascensor") + .25
    tBaja = W("intro_1", "solo")
    A_, B_ = 19.0, 4.0
    dur = max(1.0, (E("intro_1") - .15 - tBaja) / math.sqrt((A_ - 3 * .4) / (A_ - 3 * .4 + B_)))
    tCruza = tBaja + dur * math.sqrt((A_ - 3 * .4) / (A_ - 3 * .4 + B_))
    tVuelta, tMapa = E("intro_1") + .1, E("intro_1") + .9
    ZM = [[tVuelta, 1], [tMapa, .5]]
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tVuelta, 1], [tMapa, 0]]
    FUERA = [[tVuelta + .2, 1], [tMapa - .1, 0]]
    c = [MAPA(textura=PIP_SM)]
    c.append(dict(tipo="diorama", caja=SM["caja"], textura=PIP_SM, altura=f"{R}/atlas/diorama/sierra_alt.png",
                  pintura=f"{R}/atlas/diorama/sierra_pin.png", aguaMapa=f"{R}/atlas/diorama/sierra_agua.png", poligono=SM_POL,
                  alto=SM["alto"], zocalo=SM["zocalo"], exagera=1.0, suavizar=.8, borde=1.6, segs=560, estratos=1.2,
                  roca="#5c4a40", paredK=1, relieve=REL,
                  pinturaK=[[tSube + .3, 0], [tLleno + .4, .8], [tVuelta, .8], [tMapa - .1, 0]],
                  op=[[tSube - .05, 0], [tSube + .4, 1], [tMapa + .05, 1], [tMapa + .1, 0]]))
    c.append(polvo(tSube + .1, 1.1, poligono=SM_POL, n=90, trozos=10, tam=1.3, vel=1.0, sube=1.2, color="#a98f74", op=.5, semilla=3))
    # el pueblo entero y el casino, del .esm, en su sitio y a la misma escala que el relieve (apoyados: nivel = suelo del juego)
    c.append(dict(tipo="modelo", gltf=MF + "sierra_pueblo.glb", u=FUENTE[0], v=FUENTE[1], escala=K_SM, estiraY=SM["estiraY"],
                  nivel=1024, giro=0, mancha=False, t0=tSube + .2, t1=tMapa + .1, entra="sube", zoom=ZM,
                  op=[[tSube + .2, 1], [tVuelta + .3, 1], [tMapa - .1, 0]], ancla="villa"))
    c.append(dict(tipo="modelo", gltf=MF + "sierra_madre.glb", u=CASINO[0], v=CASINO[1], escala=round(K_SM * 1.5, 6),
                  estiraY=SM["estiraY"], giro=round(-math.degrees(5.8469) % 360, 1), mancha=False, t0=tSube + .15, t1=tMapa + .1,
                  entra="sube", zoom=ZM, op=[[tSube + .15, 1], [tVuelta + .3, 1], [tMapa - .1, 0]], ancla="casino"))
    c.append(dict(tipo="luz", u=CASINO[0], v=CASINO[1], dy=alto_sm(1000) + 8, color="#ffe9c0", dist=18, decae=1.4,
                  intensidad=[[tSube + .4, 0], [W("intro_1", "casino"), 40], [tOro - .3, 40], [tOro, 0]]))
    Y0 = alto_sm(1000)
    # el casino se ENCIENDE dorado («construyó para salvar a la mujer que amaba») y se apaga cuando llega la traición
    for du, dv, dy, k in ((0, .012, 3.0, 1), (-.05, -.01, 9.0, .7), (.05, -.01, 9.0, .7), (0, -.02, 15.0, .9)):
        c.append(dict(tipo="luz", u=round(CASINO[0] + du, 4), v=round(CASINO[1] + dv, 4), dy=Y0 + dy, color="#ffc45a", dist=14, decae=1.5,
                      intensidad=[[tOro - .3, 0], [tOro + .5, 70 * k], [tNube, 70 * k], [tNube + 1.0, 12 * k], [tVuelta, 0]]))
    # la NUBE (traición): cielo de sangre, niebla roja que rueda por la villa y ceniza roja que cae
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#1a0a0c", abajo="#a3302a",
                                               op=[[tSube + .3, 0], [tLleno, .8], [tNube, .8], [tNube + 1.2, 1], [tVuelta, 1], [tMapa - .25, 0]]),
                  niebla=dict(color="#5a3528", densidad=[[tSube + .2, 0], [tLleno, .012], [tNube, .012], [tNube + 1.4, .018],
                                                         [tVuelta, .018], [tMapa, 0]])))
    c.append(dict(tipo="niebla", poligono=SM_POL, n=44, tam=9, alto=2.6, color="#c8402f", deriva=[.0012, -.0008],
                  op=[[tNube, 0], [tNube + 1.3, .5], [tVuelta, .5], [tMapa - .3, 0]], semilla=9))
    c.append(dict(tipo="nieve", poligono=SM_POL, n=1600, tam=.15, alto=11, vel=.35, deriva=.5, color="#e0533f",
                  t0=tNube + .2, t1=tVuelta + .3, semilla=27))
    # ★ el ascensor que solo baja
    c.append(dict(tipo="ascensor_sm", u=CASINO[0], v=CASINO[1], dy=.05, alto=A_, bajo=B_, lado=4.4, pisos=9, color="#ffd27a",
                  colorNo=ROJO, t0=tPozo, tNo=tNo, tBaja=tBaja, dur=round(dur, 3), t1=tMapa, ancla="ascensor",
                  op=[[tVuelta, 1], [tVuelta + .5, 0]],
                  estrella="«el ascensor solo pudiera bajar» → pozo del ascensor sobre el casino: ▲ tachado y la cabina que cae bajo tierra → principio 1"))
    c.append(nova(tCruza, CASINO, radio=3.2, color="#ffd27a", intensidad=60, dy=.1))
    c.append(dict(tipo="luz", u=CASINO[0], v=CASINO[1], dy=Y0 + .6, color="#ffd27a", dist=16, decae=1.4,
                  intensidad=[[tCruza - .05, 0], [tCruza + .08, 160], [tCruza + 1.0, 0]]))
    c.append(polvo(tCruza, .5, u=CASINO[0], v=CASINO[1], radio=.025, vida=.8, n=70, trozos=6, tam=1.2, vel=1.1, sube=.9, color="#8a6f5a",
                   op=.55, semilla=41))
    # cámara: baja de lo alto (desenfoque) a ras de la villa y mira arriba (rasante §R73 = AVISO en chequeo, 15-dic)
    cam_ = [cam(g0, CENTRO_SM[0], CENTRO_SM[1] + .01, 70, 60, -4),
            cam(tSube + .3, CASINO[0], round((CASINO[1] + CENTRO_SM[1]) / 2, 5), 56, 50, -2),
            dict(cam(W("intro_1", "casino"), CASINO[0], CASINO[1], 46, 26, 4), y=6.0, fov=38),     # «casino»: el casino de frente
            # §R73 ingrediente 6: a RAS desde la villa mirando ARRIBA al casino y al pozo (cielo/niebla tapan el fondo)
            dict(cam(tOro + .4, CASINO[0], CASINO[1], 42, 8, 6), y=8.0, fov=35),
            dict(cam(W("intro_1", "amaba"), CASINO[0], CASINO[1], 44, -2, 10), y=8.5, fov=35),
            dict(cam(tNube + .6, CASINO[0], CASINO[1], 46, -3, 13), y=9.0, fov=35),
            dict(cam(tPozo + .5, CASINO[0], CASINO[1], 60, -4, 9), y=13.5, fov=35),      # cabe el ▲ (y ≈ 24) con su tacha
            dict(cam(tBaja + .6, CASINO[0], CASINO[1], 56, -4, 5), y=12.0, fov=35),      # sigue a la cabina
            dict(cam(tCruza + .15, CASINO[0], CASINO[1], 42, 2, 2), y=6.0, fov=35),
            cam(tMapa, CENTRO_SM[0], CENTRO_SM[1], 48, 50, -2),
            cam(g1, CENTRO_SM[0], CENTRO_SM[1] + .005, 58, 56, -4)]
    hud = [dict(tipo="zona", t=g0, texto="SIERRA MADRE"),
           dict(tipo="marcador", ancla="casino", t0=W("intro_1", "casino") - .1, t1=tNube - .3, titulo="CASINO SIERRA MADRE", color=AMBAR),
           dict(tipo="pegatina", slug="t1_sinclair", xy=(330, 330), t0=W("intro_1", "millonario"), t1=W("intro_1", "cuando"),
                tam=250, giro=-5, titulo="FREDERICK SINCLAIR"),
           dict(tipo="pegatina", slug="t1_vera", xy=(1590, 360), t0=W("intro_1", "mujer"), t1=tNube + 1.2, tam=270, giro=4,
                titulo="VERA KEYES"),
           dict(tipo="marcador", ancla="ascensor", t0=tNo + .35, t1=tVuelta, titulo="ASCENSOR: SOLO BAJA", color=AMBAR, lado="abajo")]
    toma("T1", g0, g1, c, cam_, hud=hud, sol=[-70, 34, -45], ambientacion=True, fondo="#010603", focoRango=.14,
         desenfoque=[[g0, 10], [tSube + .1, 5], [tSube + .5, 3], [tLleno, 3], [tVuelta, 3], [tMapa, 6], [g1, 14]],
         estrella=["«el ascensor solo pudiera bajar» → pozo del ascensor sobre el casino: ▲ tachado y la cabina que cae bajo tierra → principio 1"],
         anclas=anclas(casino=[*CASINO, Y0 + 17.5], villa=[*FUENTE, alto_sm(1024) + 2.0], ascensor=[*CASINO, Y0 + 6.0]))


# ---------------------------------------------------------------------------------------- material del Mojave (WastelandNV)
_AMJ = json.load(open(os.path.join(AQUI, "mapas", "afin_mojave.json"), encoding="utf-8"))["_M"]


def uv_mj(x, y):
    """coordenadas de WastelandNV (FalloutNV.esm) → u, v del mapa del Pip-Boy del Mojave (afín de los marcadores)."""
    return [round(x * _AMJ[0][0] + y * _AMJ[1][0] + _AMJ[2][0], 5), round(x * _AMJ[0][1] + y * _AMJ[1][1] + _AMJ[2][1], 5)]


def DIO(n):
    """diorama de un pueblo del Mojave: relieve REAL (LAND del .esm) + su polígono (pueblos.py → diorama/<n>_*)."""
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


# ======================================================================== T2 · p25_1..p25_4 · Bitter Springs (~37 s)
# «Hoy es un campo de refugiados de la RNC. Pero aquí vivía una tribu de los Grandes Khans. / Murieron cuatro soldados de la
# RNC, y la RNC mandó a sus tiradores. Por mala información, dispararon contra todos: guerreros, niños y ancianos. / Al
# suroeste del campo hay doce tumbas, seis a cada lado de un camino, una con un casco de púas de los Khans encima. / Y la
# bandera de la RNC ondea al revés: la señal de auxilio.»
# Entrada por el mapa del Mojave con desenfoque → «campo»: brota Bitter Springs con su relieve REAL (cañón) y sube el pueblo
# del .esm (360 piezas, tiendas de refugiados) → «Khans»: el campo se tiñe de ÓXIDO (luz de hoguera) → «tiradores»/«dispararon»:
# trazadoras ÁMBAR desde el borde norte del cañón sobre el campo, fogonazos → «suroeste»: la cámara baja a ras al cementerio →
# ★ «doce tumbas»: las 12 tumbas REALES del .esm brotan una a una en sus dos filas y el camino se dibuja entre ellas → «casco
# de púas»: el casco Khan baja sobre su tumba → «bandera»: cámara a ras mirando ARRIBA a la bandera → ★ «al revés»: la bandera
# normal se apaga y en su sitio aparece la de auxilio del juego (nv_ncr_flag_s_flipped, de cabeza) → vuelta al mapa.
BS = DIO("bitter_springs")
_UT = json.load(open(os.path.join(AQUI, "diorama", "bitter_springs_utileria.json"), encoding="utf-8"))   # [nif, x, y, z, z_suelo, rz]
EXU = 3.0                         # utilería del juego exagerada ×3 (a escala real una tumba mide 0,03 del motor: no se ve)


def _T2():
    k = ("p25_1", "p25_2", "p25_3", "p25_4")
    g0, g1 = F(k[0]) - M, E(k[3]) + .9 + M
    tSube = F(k[0]) - .38                 # promesa 0:56.8 (15-dic): el campo ya se distingue al empezar la frase
    tLleno = tSube + 1.2
    tKhan = W(k[0], "tribu")
    tMuer = W(k[1], "murieron")
    tTir = W(k[1], "tiradores")
    tDisp = W(k[1], "dispararon")
    tGue = W(k[1], "guerreros")
    tSO = W(k[2], "suroeste")
    tDoce = W(k[2], "doce")
    tCam = W(k[2], "camino")
    tCasco = W(k[2], "casco")
    tBand = W(k[3], "bandera")
    tRev = W(k[3], "bandera") + .5        # promesa 1:27.1 (15-dic): ya está de cabeza antes de «ondea al revés»
    tAux = W(k[3], "auxilio")
    tVuelta, tMapa = E(k[3]) + .1, E(k[3]) + .9
    tBaja, tVuelve = tMuer + .9, tSO - .1           # 3D en dos tramos
    tV2 = min(tVuelta, tVuelve + 13.3)                # el 2.º tramo cabe en 14 s: el cañón baja con «auxilio»
    tM2 = tV2 + .5
    ZM = [[tV2, 1], [tM2, .5]]                       # (≤ 14 s cada tramo): en medio, el mapa 2D con la losa
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tMuer - .1, 1], [tBaja, 0], [tVuelve - .2, 0],
           [tVuelve + .3, .7], [tVuelve + .7, 1], [tV2, 1], [tM2, 0]]
    OPD = [[tSube - .05, 0], [tSube + .4, 1], [tBaja - .1, 1], [tBaja + .2, 0], [tVuelve - .3, 0], [tVuelve, 1], [tM2 + .05, 1],
           [tM2 + .1, 0]]
    CEN = BS["uv"]
    CAMPO = uv_mj(72300, 89300)                     # las tiendas de refugiados (nv_bs-refugee-tent) en el fondo del cañón
    TUMBAS = uv_mj(67500, 87880)
    BAND = uv_mj(73265, 93256)
    BORDE_N = [uv_mj(71200 + i * 700, 93600 - (i % 2) * 250) for i in range(5)]   # el borde norte del cañón (la RNC arriba)
    c = [MAPA()]
    c.append(capa_dio(BS, REL, OPD, [[tSube + .3, 0], [tLleno + .4, .85], [tMuer, .85], [tBaja - .2, 0], [tVuelve, 0],
                                     [tVuelve + .5, .85], [tV2, .85], [tM2 - .1, 0]]))
    c.append(polvo(tSube + .1, 1.1, poligono=BS["pol"], n=90, trozos=10, tam=.5, vel=.5, sube=.6, color="#a98f74", op=.5, semilla=5))
    # ojo: los pueblos del Mojave salen de ciudad.py con la z RELATIVA a su centro (centro z = nivel_centro) → nivel 0;
    # el de la Sierra Madre (centro z = 0) va con z absoluta y nivel = suelo del juego
    c.append(dict(tipo="modelo", gltf=MF + "bitter_springs_pueblo.glb", u=CEN[0], v=CEN[1], escala=BS["escala"], estiraY=BS["estiraY"],
                  nivel=0, giro=0, mancha=False, t0=tSube + .2, t1=tMapa + .1, entra="sube", zoom=ZM,
                  op=[[tSube + .2, 1], [tMuer, 1], [tBaja - .3, 0], [tVuelve, 0], [tVuelve + .4, 1], [tV2 + .1, 1], [tM2 - .1, 0]],
                  ancla="campo"))
    # promesa «campo de refugiados»: las tiendas encendidas desde que sube el campo
    c.append(dict(tipo="luz", u=CAMPO[0], v=CAMPO[1], dy=alto_dio(BS, 5600) + 1.2, color="#ffe2b0", dist=6, decae=1.3,
                  intensidad=[[tSube + .5, 0], [tLleno, 26], [tKhan, 26], [tKhan + .6, 8], [tMuer, 8], [tBaja - .3, 0]]))
    # las hogueras de los Khans (brasas en el campo) hasta que llega la RNC
    for i, (du, dv) in enumerate(((0, 0), (-.004, .003), (.005, -.002))):
        c.append(dict(tipo="brasa", u=round(CAMPO[0] + du, 5), v=round(CAMPO[1] + dv, 5), dy=alto_dio(BS, 5600) + .04, tam=.08, int=.8,
                      luz=6, luzDist=.9, semilla=7 + i, op=[[tKhan - .2, 0], [tKhan + .3, 1], [tMuer, 1], [tBaja - .3, 0]]))
    # «una tribu de los Grandes Khans»: el campo se tiñe de ÓXIDO (hogueras) hasta que llega la RNC
    for du, dv, ki in ((0, 0, 1), (-.004, .003, .7), (.005, -.002, .7)):
        c.append(dict(tipo="luz", u=round(CAMPO[0] + du, 5), v=round(CAMPO[1] + dv, 5), dy=alto_dio(BS, 5600) + .5, color=OXIDO, dist=4,
                      decae=1.6, intensidad=[[tKhan - .3, 0], [tKhan + .6, 18 * ki], [tMuer, 18 * ki], [tBaja - .3, 0]]))
    # la masacre, en el MAPA 2D: la zona sube en losa ámbar (la RNC) y las trazadoras le caen encima
    c += LOSA(BS["pol"], [(tBaja - .3, tVuelve - .6)], elev=.8, brillo=AMBAR, ancla="losa")
    # «mandó a sus tiradores» / «dispararon contra todos»: trazadoras ÁMBAR desde el borde norte sobre el campo
    import random
    rr = random.Random(25)
    tiros = [tTir + .1 + i * .35 for i in range(4)] + [tDisp + i * .16 for i in range(int((tSO - .6 - tDisp) / .16))]
    for i, t in enumerate(tiros):
        de = BORDE_N[i % len(BORDE_N)]
        a = [round(CAMPO[0] + rr.uniform(-.006, .006), 5), round(CAMPO[1] + rr.uniform(-.004, .004), 5)]
        c.append(dict(tipo="mirada", de=de, a=a, t0=round(t, 3), dur=.18, t1=round(t + .3, 3), dyDe=2.2, dyA=.86,
                      color=AMBAR, ancho=.12, chispaTam=1.2, op=1,                # 15-dic noche: más gruesas (se perdían en la hoja)
                      vuelve="los MISMOS tiradores de la RNC: una sola ráfaga de «mandó a sus tiradores» a «dispararon contra todos»"))
    for t in tiros[4::3]:
        c.append(luz_flash(t + .18, CAMPO, color=AMBAR, pico=110, y=1.4))
    # promesa «dispararon contra todos»: cada impacto levanta polvo y deja una marca roja en el campo
    for i, t in enumerate(tiros[4::2]):
        a = [round(CAMPO[0] + rr.uniform(-.005, .005), 5), round(CAMPO[1] + rr.uniform(-.0035, .0035), 5)]
        c.append(polvo(t + .18, .5, u=a[0], v=a[1], radio=.0012, vida=.7, n=30, trozos=0, tam=.07, vel=.3, sube=.25, color="#c9a574",
                       op=.7, semilla=200 + i, dy=.02))
    # 15-dic noche (promesas: «dispararon contra todos» = solo rayitas): los Grandes Khans del campo (figuras del juego) corren al
    # sur, lejos de los tiradores, y caen uno a uno bajo la ráfaga
    EXK = round(BS["escala"] * 14, 7)
    rk = random.Random(41)
    span = tSO - .9 - tDisp
    for q in range(8):
        p0 = [round(CAMPO[0] + rk.uniform(-.005, .005), 5), round(CAMPO[1] + rk.uniform(-.004, .001), 5)]
        tc = round(tDisp + .25 + q * span / 8, 3)                                  # cuando le dan
        p1 = [round(p0[0] + rk.uniform(-.0015, .0015), 5), round(p0[1] + .0012 + (tc - tTir) * .0007, 5)]
        lado = 88 if q % 2 else -88
        c.append(dict(tipo="modelo", gltf=MF + "khan_2.glb", u=p0[0], v=p0[1], escala=EXK, nivel=0, mancha=False,
                      camina=[[round(tTir - .2, 3), *p0], [tc, *p1]], frente=180,
                      tumba=[[round(tc - .05, 3), 0], [round(tc + .3, 3), lado]], dy=[[tc, 0], [round(tc + .3, 3), .006]],
                      t0=round(tTir - .5, 3), t1=round(tc + 2.0, 3), entra="sube",                 # caído, se funde en su mancha
                      op=[[tTir - .5, 0], [tTir - .2, 1], [tc + 1.3, 1], [tc + 1.9, 0]], **({"ancla": "khans"} if q == 0 else {}),
                      **({"vuelve": "los Khans de Bitter Springs: misma figura del juego para las 8 víctimas"} if q else {})))
    c.append(dict(tipo="charcos_sangre_er1", t0=round(tDisp, 3), r=.3, dy=.02, late=1.6, semilla=7, ancla="masacre",
                  manchas=[dict(u=round(CAMPO[0] + du, 5), v=round(CAMPO[1] + dv, 5), t=round(tDisp + .6 * j, 3), r=.22 + .04 * (j % 3))
                           for j, (du, dv) in enumerate(((0, 0), (-.003, .002), (.004, -.001), (-.001, -.003), (.002, .003), (-.004, -.001)))],
                  op=[[tDisp, 1], [tSO - .6, 1], [tSO - .2, 0]],
                  vuelve="no es Elden Ring: la sangre de la masacre de Bitter Springs, una mancha por ráfaga (la de T10 es el foso)"))
    # ★ las 12 tumbas REALES, una a una, en sus dos filas (y = de sur a norte); el casco Khan baja sobre la suya
    graves = sorted([u for u in _UT if u[0].startswith("grave")], key=lambda u: (u[1] > 67500, u[2]))
    for i, (nif, x, y, z, zg, rz) in enumerate(graves):
        uv = uv_mj(x, y)
        t0 = tSO + .25 + .08 * i                           # promesa 1:18.7: las tumbas ya están cuando dice «doce tumbas»
        c.append(dict(tipo="modelo", gltf=MF + {"grave01a": "tumba_1", "grave02a": "tumba_2", "grave03a": "tumba_3"}[nif] + ".glb",
                      u=uv[0], v=uv[1], escala=round(BS["escala"] * EXU, 7), nivel=0, giro=round(-math.degrees(rz) % 360, 1),
                      dy=round((z - zg) * BS["escala"] * BS["estiraY"], 4), mancha=False, t0=round(t0, 3), t1=tMapa + .1, entra="sube",
                      op=[[t0, 1], [tBand - .5, 1], [tBand, 0]], **({"ancla": "tumbas"} if i == 0 else {})))
    c.append(dict(tipo="luz", u=TUMBAS[0], v=TUMBAS[1], dy=alto_dio(BS, 5330) + .6, color="#ffe2b0", dist=3, decae=1.2,
                  intensidad=[[tSO, 0], [tSO + .6, 32], [tBand - .5, 32], [tBand, 0]]))
    c.append(dict(tipo="luz", u=TUMBAS[0], v=TUMBAS[1], dy=alto_dio(BS, 5330) + 2.5, color="#fff0d0", dist=6, decae=1.1,
                  intensidad=[[tSO, 0], [tSO + .6, 18], [tBand - .5, 18], [tBand, 0]]))
    c.append(ruta([uv_mj(67500, 87150), uv_mj(67500, 88650)], tCam - .2, 1.0, color="#d8c09a", ancho=.04, punta=False,
                  op=[[tCam - .2, 1], [tCasco - .6, 1], [tCasco - .2, 0]]))
    hx, hy, hz, hzg = 68143, 88241, 5440, 5382                         # el casco sobre grave02a (68132, 88252)
    HU = uv_mj(hx, hy)
    c.append(dict(tipo="modelo", gltf=MF + "casco_khan.glb", u=HU[0], v=HU[1], escala=round(BS["escala"] * EXU, 7), nivel=100,
                  giro=200, mancha=False, t0=tCasco - .4, t1=tBand + .1, ancla="casco",
                  dy=[[tCasco - .4, .35], [tCasco + .5, round((hz - hzg) * BS["escala"] * BS["estiraY"], 4)]],
                  op=[[tCasco - .4, 0], [tCasco - .1, 1], [tCasco + 1.3, 1], [tCasco + 1.7, 0]]))
    c.append(polvo(tCasco + .5, .5, u=HU[0], v=HU[1], radio=.01, vida=.7, n=40, trozos=0, tam=.05, vel=.15, sube=.1, color="#b89a74",
                   op=.6, semilla=13))
    c.append(dict(tipo="luz", u=HU[0], v=HU[1], dy=alto_dio(BS, 5400) + .15, color=OXIDO, dist=.8, decae=1.5,
                  intensidad=[[tCasco, 0], [tCasco + .5, 6], [tBand - .5, 4], [tBand, 0]]))
    # ★ la bandera: la normal (op 1 hasta «al revés») y la de auxilio del juego en su mismo sitio
    KB = BS["escala"] * BS["estiraY"]
    dyB = round((7299 - 6292) * KB, 4)
    ASTA = uv_mj(72910, 93289)
    MED = [round((ASTA[0] + BAND[0]) / 2, 5), round((ASTA[1] + BAND[1]) / 2, 5)]                                       # flagpole01: z 6828, suelo 6304 (la tela cuelga de su punta)
    c.append(dict(tipo="modelo", gltf=MF + "asta.glb", u=ASTA[0], v=ASTA[1], escala=BS["escala"], estiraY=BS["estiraY"], nivel=0,
                  giro=180, dy=round((6828 - 6304) * KB, 4), mancha=False, t0=tBand - .6, t1=tMapa + .1, zoom=ZM,
                  op=[[tBand - .6, 0], [tBand - .2, 1], [tV2 + .1, 1], [tM2 - .1, 0]]))
    for gl, opb in (("bandera_rnc", [[tBand - .6, 0], [tBand - .2, 1], [tRev, 1], [tRev + .12, 0]]),
                    ("bandera_rnc_reves", [[tRev + .02, 0], [tRev + .15, 1], [tV2 + .1, 1], [tM2 - .1, 0]])):
        c.append(dict(tipo="modelo", gltf=MF + gl + ".glb", u=BAND[0], v=BAND[1], escala=BS["escala"], estiraY=BS["estiraY"], nivel=0,
                      giro=0, dy=dyB, mancha=False, oculta="^(?!NV_NCRFlag)", t0=tBand - .6 if gl == "bandera_rnc" else tRev,
                      t1=tRev + .06 if gl == "bandera_rnc" else tMapa + .1, zoom=ZM,   # el op no apaga una malla opaca: corte con t1
                      op=opb, **({"ancla": "bandera"} if gl == "bandera_rnc" else {})))
    c.append(dict(tipo="luz", u=BAND[0], v=BAND[1], dy=alto_dio(BS, 6292) + dyB + .2, color=AMBAR, dist=1.5, decae=1.4,
                  intensidad=[[tRev - .05, 0], [tRev + .1, 30], [tAux + .6, 10], [tVuelta, 0]]))
    # atmósfera: tarde de polvo en el cañón
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#14100a", abajo="#7a5a36",
                                               op=[[tSube + .3, 0], [tLleno, .8], [tV2, .8], [tM2 - .25, 0]]),
                  niebla=dict(color="#4a3a28", densidad=[[tSube + .2, 0], [tLleno, .02], [tV2, .02], [tM2, 0]])))
    Y_ = alto_dio(BS, 5600)
    cam_ = [cam(g0, CEN[0], CEN[1] + .004, 30, 62, -6),
            cam(tSube + .15, CAMPO[0], CAMPO[1], 10, 52, -4),
            dict(cam(tLleno + .5, CAMPO[0], CAMPO[1], 7.5, 40, 4), sobre=0),
            dict(cam(tKhan + .4, CAMPO[0], CAMPO[1], 5.5, 26, 14), sobre=0),
            cam(tBaja, CEN[0], CEN[1], 11, 50, 4),                                          # el mapa 2D con la losa
            cam(tTir + .3, CAMPO[0], round(CAMPO[1] - .0012, 5), 3.8, 60, -6),                                 # de donde tiran (norte) al campo y los Khans que corren
            cam(tDisp + .4, CAMPO[0], round(CAMPO[1] - .0005, 5), 3.4, 62, 4),                                 # caen bajo la ráfaga (alta: las trazadoras no rozan la lente)
            cam(tGue + .4, CAMPO[0], CAMPO[1], 3.6, 62, 6),
            cam(tVuelve - .3, TUMBAS[0], TUMBAS[1], 6, 48, 20),                             # «al suroeste»: viaja a las tumbas
            dict(cam(tSO + 1.0, TUMBAS[0], TUMBAS[1], 2.2, 24, 30), sobre=.05),   # a ras del cementerio, ya con las 12
            dict(cam(tCasco - .3, HU[0], HU[1], 2.2, 34, 30), sobre=.05),                     # el casco, desde arriba de las rocas
            dict(cam(tCasco + .9, HU[0], HU[1], 1.9, 36, 26), sobre=.05),
            cam((tCasco + 1.0 + tBand - .1) / 2, MED[0] - .01, MED[1] + .01, 6, 52, 0),       # salta por ENCIMA del cañón a la bandera
            # a ras, mirando ARRIBA; centro entre el asta y el origen de la bandera (la tela cuelga ~355 u al oeste de su origen)
            dict(cam(tBand - .1, MED[0], MED[1], 1.1, 6, -30), sobre=round(dyB * .8, 3), fov=35),
            dict(cam(min(tAux + .3, tV2 - .5), MED[0], MED[1], .95, -2, -20), sobre=round(dyB * .85, 3), fov=35),
            cam(tV2 + .1, MED[0], MED[1], 4, 46, -10),                                      # sube antes de que el cañón baje
            cam(tMapa, CEN[0], CEN[1], 14, 52, -4),
            cam(g1, CEN[0], CEN[1] + .003, 26, 58, -6)]
    hud = [dict(tipo="zona", t=g0, texto="BITTER SPRINGS"),
           dict(tipo="marcador", ancla="campo", t0=tLleno - .2, t1=tKhan - .2, titulo="CAMPO DE REFUGIADOS", sub="RNC", color=AMBAR),
           dict(tipo="sello", t0=tKhan + .2, t1=tMuer - .3, l1="GRANDES KHANS", l2="SU HOGAR", color=OXIDO, xy=(1480, 300), giro=-6),
           # 15-dic: con la cámara a ras del campo ninguna ancla queda en cuadro (se leía «…IADORES DE LA RNC» cortado): aviso fijo
           dict(tipo="aviso", t0=tTir, t1=tDisp - .2, texto="LLEGAN LOS TIRADORES DE LA RNC", xy=(960, 190)),
           dict(tipo="contador", t0=tMuer, t1=tTir - .1, de=0, a=4, etiqueta="SOLDADOS DE LA RNC MUERTOS", xy=(960, 190)),
           dict(tipo="aviso", t0=tGue - .1, t1=tSO - .2, texto="GUERREROS · NIÑOS · ANCIANOS", xy=(960, 190)),
           dict(tipo="marcador", ancla="tumbas", t0=tDoce - .1, t1=tCasco - .3, titulo="12 TUMBAS", sub="6 Y 6", color=OXIDO),
           dict(tipo="marcador", ancla="casco", t0=tCasco + .5, t1=tBand - .4, titulo="CASCO KHAN", color=OXIDO, lado="arriba"),
           dict(tipo="marcador", ancla="bandera", t0=tRev + .3, t1=tVuelta, titulo="AL REVÉS = AUXILIO", color=AMBAR, lado="abajo")]
    toma("T2", g0, g1, c, cam_, hud=hud, sol=[-80, 22, 30], ambientacion=True, fondo="#010603", focoRango=.14, near=.01,
         sobreSuelo=.06,                     # la cámara a ras del cementerio/casco nunca se mete bajo el cañón
         desenfoque=[[g0, 14], [tSube - .3, 6], [tSube + .3, 4], [tLleno, 3], [tVuelta, 3], [tMapa, 6], [g1, 14]],
         estrella=["«doce tumbas, seis a cada lado de un camino» → las 12 tumbas REALES del .esm brotan una a una en sus dos filas y el camino se dibuja entre ellas → principio 1",
                   "«la bandera de la RNC ondea al revés» → la bandera normal se apaga y en su sitio aparece la de auxilio del juego, de cabeza → principio 6"],
         anclas=anclas(campo=[*CAMPO, .65], tumbas=[*TUMBAS, .3], casco=[*HU, .45],   # 15-dic: alturas medidas con _alturas.py (las de alto_dio quedaban sobre la cámara)
                       bandera=[*BAND, .15]))


# ======================================================================== T3 · p24_1..p24_4 · Estación de rangers Charlie (~41 s)
# «Es una base de la RNC al suroeste de Novac, fortificada con caravanas apiladas. La primera vez que pasas, los rangers te
# saludan. / Si vuelves después de ciertas misiones, están todos muertos. La Legión entró, los mató, y debajo de dos cadáveres
# de la primera sala escondió una mina. / En el dormitorio dejó otra trampa: un cable, una escopeta bajo las literas apuntando
# a dos extintores viejos, y una mina de chapa delante. / Y en la radio dejó una cinta: la Legión firma la masacre y avisa
# que se llevó a un rehén.»
# Mapa del Mojave → «suroeste de Novac»: flecha de Novac a Charlie → «fortificada»: brota Charlie con su relieve REAL y sus
# caravanas apiladas (289 piezas del .esm) → «rangers te saludan»: tres sombreros de ranger (el del juego) se mecen sobre la
# base → ★ «están todos muertos»: los sombreros CAEN al suelo y la base se tiñe de ROJO → «la Legión»: la bandera de la Legión
# SUBE donde estaban → el diorama se hunde en el mapa y sobre el mismo papel se arma la MESA de la trampa (★ objetos del juego
# a escala de mesa): dos sombreros tirados, la mina frag aparece DEBAJO → «dormitorio»: litera; «cable», «escopeta bajo las
# literas», «dos extintores», «mina de chapa delante», cada pieza a su palabra → «radio»: la radio del juego y la holocinta;
# la cinta se lee en una terminal RobCo (la interfaz como prueba) → vuelta al mapa.
CH = DIO("charlie")
EXM = 40.0                        # la mesa: utilería del juego ×40 (un sombrero de ranger ≈ .5 del motor)


def _T3():
    k = ("p24_1", "p24_2", "p24_3", "p24_4")
    g0, g1 = F(k[0]) - M, E(k[3]) + .9 + M
    tNov = W(k[0], "novac")
    tSube = tNov - .9                                # 15-dic noche (promesas): la base YA en pie al decir «fortificada con caravanas»
    tLleno = tSube + 1.2
    tCarav = W(k[0], "caravanas")
    tSal = W(k[0], "rangers")
    tMuer = W(k[1], "muertos")
    tLeg = W(k[1], "legion")
    tMato = W(k[1], "mato")
    tDeb = W(k[1], "debajo")
    tCad = W(k[1], "cadaveres")
    tEsc = W(k[1], "escondio")
    tMina = W(k[1], "mina")
    tDorm = W(k[2], "dormitorio")
    tCable = W(k[2], "cable")
    tEscop = W(k[2], "escopeta")
    tLit = W(k[2], "literas")
    tApu = W(k[2], "apuntando")
    tExt = W(k[2], "extintores")
    tChapa = W(k[2], "chapa")
    tRadio = W(k[3], "radio")
    tCinta = W(k[3], "cinta")
    tFirma = W(k[3], "firma")
    tReh = W(k[3], "rehen")
    tVuelta, tMapa = E(k[3]) + .1, E(k[3]) + .9
    tBaja = min(tMato + .3, tSube + 13.8)            # el 3D grande (diorama) de tSube a tBaja: ≤ 14 s
    CEN = CH["uv"]
    NOV = uv_mj(22204.9, -32624.3)
    CARV = uv_mj(4017, -51448)                       # dos de las 7 caravanas (mobilehomeasnv del .esm) del cerco de la base
    KC = CH["escala"] * CH["estiraY"]
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja - .4, 1], [tBaja + .5, 0]]
    OPD = [[tSube - .05, 0], [tSube + .4, 1], [tBaja + .2, 1], [tBaja + .6, 0]]
    c = [MAPA()]
    # «al suroeste de Novac»: la flecha baja de Novac a Charlie sobre el mapa
    c.append(flecha(NOV, CEN, tNov - .2, AMBAR, dur=1.1, ancho=.7, arco=3.0, curva=.1, op=[[tNov - .2, 1], [tSube + .6, 1], [tSube + 1.0, 0]]))
    c.append(capa_dio(CH, REL, OPD, [[tSube + .3, 0], [tLleno + .4, .85], [tBaja - .4, .85], [tBaja, 0]]))
    c.append(polvo(tSube + .1, 1.1, poligono=CH["pol"], n=80, trozos=10, tam=.5, vel=.5, sube=.6, color="#a98f74", op=.5, semilla=21))
    c.append(dict(tipo="modelo", gltf=MF + "charlie_pueblo.glb", u=CEN[0], v=CEN[1], escala=CH["escala"], estiraY=CH["estiraY"],
                  nivel=0, giro=0, mancha=False, t0=tSube + .2, t1=tBaja + .7, entra="sube",
                  op=[[tSube + .2, 1], [tBaja - .3, 1], [tBaja + .3, 0]], ancla="base"))
    # «los rangers te saludan»: tres sombreros de ranger se mecen sobre la base; ★ «todos muertos»: caen al suelo
    SOMB = [[CEN[0] - .004, CEN[1] + .002], [CEN[0] + .001, CEN[1] - .003], [CEN[0] + .005, CEN[1] + .003]]
    for i, uv in enumerate(SOMB):
        f = i * .12
        c.append(dict(tipo="modelo", gltf=MF + "sombrero_ranger.glb", u=uv[0], v=uv[1], escala=round(CH["escala"] * 14, 7), nivel=0,
                      giro=[[tSal + f, 20 + 40 * i], [tSal + .5 + f, 40 + 40 * i], [tSal + 1.0 + f, 10 + 40 * i], [tMuer, 30 + 40 * i]],
                      dy=[[tSal + f, .32], [tSal + .4 + f, .38], [tSal + .8 + f, .32], [tMuer - .1, .34], [tMuer + .35 + f, .02]],
                      mancha=False, t0=round(tSal - .2 + f, 3), t1=tBaja, entra="sube",
                      op=[[tSal - .2 + f, 0], [tSal + .1 + f, 1], [tBaja - .5, 1], [tBaja - .2, 0]], **({"ancla": "rangers"} if i == 1 else {})))
    c.append(polvo(tMuer + .4, .5, u=CEN[0], v=CEN[1], radio=.006, vida=.6, n=40, trozos=0, tam=.05, vel=.15, sube=.08,
                   color="#b89a74", op=.6, semilla=24))
    # la base se tiñe de ROJO (la Legión) y SUBE su bandera donde caían los sombreros
    for du, dv, ki in ((0, 0, 1), (-.005, .004, .6), (.006, -.003, .6)):
        c.append(dict(tipo="luz", u=round(CEN[0] + du, 5), v=round(CEN[1] + dv, 5), dy=alto_dio(CH, 6794) + .5, color=ROJO, dist=4,
                      decae=1.6, intensidad=[[tMuer - .1, 0], [tMuer + .5, 8 * ki], [tBaja - .3, 8 * ki], [tBaja, 0]]))
    c.append(dict(tipo="modelo", gltf=MF + "bandera_legion.glb", u=CEN[0] + .001, v=CEN[1], escala=round(CH["escala"] * 4, 7), nivel=0,
                  giro=200, mancha=False, t0=tLeg - .3, t1=tBaja + .2, entra="sube", ancla="legion",
                  op=[[tLeg - .3, 0], [tLeg, 1], [tBaja - .4, 1], [tBaja - .1, 0]]))
    # ---- la MESA de la trampa, sobre el mismo papel (el diorama ya se hundió): utilería del juego a escala de mesa
    def mesa(dx, dz):
        return [round(CEN[0] + dx / 100, 5), round(CEN[1] + dz / 100, 5)]
    E_ = round(CH["escala"] * EXM, 6)
    tFinSala, tFinDorm = tDorm - .3, tRadio - .2

    def pieza(gl, dx, dz, t0, t1, giro=0, dy=0.0, ancla=None, entra="sube", esc=E_):
        uv = mesa(dx, dz)
        d = dict(tipo="modelo", gltf=MF + gl + ".glb", u=uv[0], v=uv[1], escala=esc, nivel=0, giro=giro, dy=dy, mancha=False,
                 t0=round(t0, 3), t1=round(t1 + .05, 3), entra=entra, op=[[t0, 0], [t0 + .25, 1], [t1 - .3, 1], [t1, 0]])
        if ancla:
            d["ancla"] = ancla
        return d
    # «debajo de dos cadáveres de la primera sala escondió una mina»: dos sombreros tirados; la mina frag asoma DEBAJO
    c.append(dict(pieza("sombrero_ranger", -.35, .05, tCad - .3, tFinSala, giro=30, ancla="cadaveres"), vuelve="los MISMOS rangers que saludaban: sus sombreros, ahora tirados en la primera sala sobre la mina"))
    c.append(dict(pieza("sombrero_ranger", .4, -.1, tCad - .15, tFinSala, giro=160), vuelve="los MISMOS rangers que saludaban: sus sombreros, ahora tirados en la primera sala sobre la mina"))
    c.append(dict(pieza("mina_frag", .02, 0, tEsc, tFinSala, giro=0), ancla="mina",
                  dy=[[tEsc, -.12], [tEsc + .5, 0]]))
    c.append(dict(tipo="luz", u=mesa(0, 0)[0], v=mesa(0, 0)[1], dy=.25, color=ROJO, dist=1.6, decae=1.5,
                  intensidad=[[tEsc, 0], [tMina, 8], [tMina + .25, 2], [tMina + .5, 8], [tMina + .75, 2], [tMina + 1.0, 8], [tFinSala, 0]]))
    # el dormitorio, pieza a pieza a su palabra
    # 15-dic, hoja de prueba: la litera ×40 tapaba la mesa y el cable ×40 era una TABLA blanca → litera ×18 al fondo, cable ×12
    # 15-dic noche (promesas: «una cama sencilla y un palo»): LITERA de dos pisos (dos camas del juego, una encima de otra) y la
    # escopeta de la trampa DEBAJO, apuntando a los extintores; todo arriba antes de «escopeta»
    EL = round(E_ * .55, 6); HL = round(126 * EL * .62, 3)          # alto de un piso
    c.append(pieza("litera", -.45, -.35, tDorm - .1, tFinDorm, giro=0, ancla="dormitorio", esc=EL))
    c.append(pieza("colchon", -.45, -.35, tDorm + .05, tFinDorm, giro=0, dy=round(HL * .38, 3), esc=EL))
    c.append(pieza("litera", -.45, -.35, tDorm + .2, tFinDorm, giro=0, dy=HL, esc=EL))
    c.append(pieza("colchon", -.45, -.35, tDorm + .35, tFinDorm, giro=0, dy=round(HL * 1.38, 3), esc=EL))
    c.append(pieza("cable_trampa", -.1, .25, tCable - .3, tFinDorm, giro=0, ancla="cable", entra=None, esc=round(E_ * .3, 6)))
    c.append(pieza("escopeta_trampa", -.45, -.3, tCable - .2, tFinDorm, giro=90, dy=.03, ancla="escopeta", esc=round(E_ * .75, 6)))
    c.append(pieza("extintor", .95, -.05, tExt - .2, tFinDorm, giro=0, ancla="extintores"))
    c.append(pieza("extintor", 1.15, .12, tExt - .05, tFinDorm, giro=40))
    c.append(pieza("mina_chapa", .55, .35, tChapa - .2, tFinDorm, giro=0, ancla="chapa"))
    c.append(dict(tipo="luz", u=mesa(.3, 0)[0], v=mesa(.3, 0)[1], dy=.9, color="#ffe2b0", dist=3, decae=1.3,
                  intensidad=[[tDorm - .2, 0], [tDorm + .4, 6], [tFinDorm - .2, 6], [tFinDorm, 0]]))
    c.append(dict(tipo="luz", u=mesa(1.05, .05)[0], v=mesa(1.05, .05)[1], dy=.3, color=ROJO, dist=1.2, decae=1.5,
                  intensidad=[[tApu, 0], [tApu + .3, 7], [tFinDorm - .2, 7], [tFinDorm, 0]]))
    # «en la radio dejó una cinta»: la radio del juego y la holocinta que sale de ella
    c.append(pieza("radio_ham", 0, -.1, tRadio - .2, tMapa, giro=180, ancla="radio"))
    c.append(dict(pieza("holodisco", .55, .25, tCinta - .1, tMapa, giro=30, entra=None), dy=[[tCinta - .1, .5], [tCinta + .4, 0]]))
    c.append(dict(tipo="luz", u=mesa(0, .2)[0], v=mesa(0, .2)[1], dy=.8, color=FOSFORO, dist=2.4, decae=1.4,
                  intensidad=[[tRadio - .2, 0], [tRadio + .3, 6], [tVuelta, 6], [tMapa, 0]]))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#120c08", abajo="#6a4a2e", op=[[tSube + .3, 0], [tLleno, .8], [tBaja, .8], [tBaja + .6, 0]]),
                  niebla=dict(color="#3e2c20", densidad=[[tSube + .2, 0], [tLleno, .025], [tBaja, .025], [tBaja + .6, 0]])))
    Y_ = alto_dio(CH, 6794)
    M0 = mesa(.2, 0)
    cam_ = [cam(g0, CEN[0], CEN[1] - .03, 34, 62, -4),
            cam(tSube - .2, CEN[0], CEN[1], 13, 54, -4),
            dict(cam(tLleno, CEN[0], CEN[1], 6, 40, 6), sobre=.1),
            dict(cam(tCarav - .7, CARV[0], CARV[1], 3.4, 34, 10), sobre=.1),            # las caravanas apiladas, antes de su palabra
            dict(cam(tSal, CEN[0], CEN[1], 5, 30, 18), sobre=.2),                          # a ras de las caravanas
            dict(cam(tMuer + .4, CEN[0], CEN[1], 4.5, 34, 24), sobre=.1),
            dict(cam(tLeg + .6, CEN[0], CEN[1], 4.2, 30, 30), sobre=.25),                  # la bandera de la Legión, de abajo
            cam(tBaja + .6, M0[0], M0[1], 7, 52, 10),                                       # baja a la mesa
            cam(tCad + .5, M0[0], M0[1], 4.2, 42, 14),
            cam(tMina + .3, mesa(0, 0)[0], mesa(0, 0)[1], 3.2, 40, 20),
            cam(tDorm + .3, mesa(-.3, -.2)[0], mesa(-.3, -.2)[1], 4.4, 42, -8),
            cam(tCable - .4, mesa(-.4, -.3)[0], mesa(-.4, -.3)[1], 2.6, 36, -20),          # la litera y la escopeta debajo, de cerca
            cam(tExt + .3, M0[0], M0[1], 5.0, 42, 0),
            cam(tChapa + .3, mesa(.6, .2)[0], mesa(.6, .2)[1], 4.0, 44, 10),
            cam(tRadio + .3, mesa(0, 0)[0], mesa(0, 0)[1], 4.4, 40, 4),
            cam(tVuelta, mesa(0, 0)[0], mesa(0, 0)[1], 5.6, 46, 0),
            cam(tMapa, CEN[0], CEN[1], 16, 56, -4),
            cam(g1, CEN[0], CEN[1] - .01, 28, 60, -4)]
    hud = [dict(tipo="zona", t=g0, texto="ESTACIÓN RANGER CHARLIE"),
           dict(tipo="marcador", ancla="base", t0=tLleno - .2, t1=tCarav - .8, titulo="ESTACIÓN RANGER CHARLIE", sub="RNC", color=AMBAR),
           dict(tipo="marcador", ancla="caravanas", t0=tCarav - .5, t1=tSal - .2, titulo="CARAVANAS APILADAS", color=AMBAR, lado="arriba"),
           dict(tipo="marcador", ancla="rangers", t0=tSal + .3, t1=tMuer - .2, titulo="TE SALUDAN", color=AMBAR, lado="arriba"),
           dict(tipo="sello", t0=tMuer + .3, t1=tLeg - .1, l1="TODOS MUERTOS", l2="", color=ROJO, xy=(1460, 300), giro=-6),
           dict(tipo="marcador", ancla="legion", t0=tLeg + .3, t1=tBaja - .3, titulo="LA LEGIÓN", color=ROJO, lado="arriba"),
           dict(tipo="marcador", ancla="mina", t0=tMina, t1=tFinSala, titulo="MINA FRAG", sub="BAJO DOS CADÁVERES", color=ROJO, lado="abajo"),
           dict(tipo="marcador", ancla="cable", t0=tCable + .1, t1=tEscop - .5, titulo="CABLE", color=ROJO, lado="abajo"),
           dict(tipo="marcador", ancla="escopeta", t0=tEscop - .4, t1=tExt - .2, titulo="ESCOPETA", sub="BAJO LAS LITERAS", color=ROJO, lado="arriba"),
           dict(tipo="marcador", ancla="extintores", t0=tExt + .3, t1=tChapa - .2, titulo="2 EXTINTORES VIEJOS", color=ROJO, lado="arriba"),
           dict(tipo="marcador", ancla="chapa", t0=tChapa + .2, t1=tFinDorm, titulo="MINA DE CHAPA", color=ROJO, lado="abajo"),
           dict(tipo="marcador", ancla="radio", t0=tRadio + .2, t1=tCinta + .6, titulo="LA RADIO", color=FOSFORO, lado="arriba"),
           dict(tipo="terminal", t0=tCinta - .1, t1=tVuelta + .2, titulo="HOLOCINTA · RADIO DE CHARLIE", xy=(1180, 260), ancho=640,
                lineas=[[tFirma - .3, "FIRMA: LA LEGIÓN"], [tFirma + .3, "LA MASACRE ES NUESTRA"], [tReh - .5, "REHÉN: SE LO LLEVAMOS"]], rojo=2,
                color_orden=ROJO)]
    toma("T3", g0, g1, c, cam_, hud=hud, sol=[-70, 24, 40], ambientacion=True, fondo="#010603", focoRango=.14, near=.01,
         sobreSuelo=.06,
         desenfoque=[[g0, 14], [tSube - .3, 6], [tSube + .3, 4], [tLleno, 3], [tVuelta, 3], [tMapa, 6], [g1, 14]],
         estrella=["«están todos muertos» → los tres sombreros de ranger que saludaban CAEN al suelo y la base se tiñe de rojo → principio 6",
                   "«un cable, una escopeta bajo las literas apuntando a dos extintores viejos, y una mina de chapa delante» → la trampa se arma pieza a pieza en una MESA con la utilería del juego → principio 3"],
         anclas=anclas(base=[*CEN, Y_ + .5], rangers=[*SOMB[1], Y_ + .45], caravanas=[*CARV, Y_ + .3], legion=[CEN[0] + .001, CEN[1], Y_ + .5],
                       cadaveres=[*mesa(-.35, .05), .15], mina=[*mesa(.02, 0), .1], cable=[*mesa(-.1, .25), .1],
                       escopeta=[*mesa(-.45, -.3), .1], extintores=[*mesa(1.05, .03), .5], chapa=[*mesa(.55, .35), .08],
                       radio=[*mesa(0, -.1), .6]))


# ======================================================================== T4 · p23_1..p23_4 · Black Mountain (~42 s)
# «Antes de la guerra era una estación militar que vigilaba los satélites de China. Después llegaron los supermutantes de
# Marcus, buscando un refugio para los suyos. / Con los años, una nightkin inestable, Tabitha, se proclamó profeta, y Marcus
# se fue para no partir a su gente en dos. / Tabitha convirtió la antena en una fortaleza, fundó su propio país, el Estado de
# Utobitha, y dio una orden: a cualquier humano se le mata nada más verlo. / Y usa la antena para lo más perturbador de todo:
# transmite su propio programa de radio por medio Mojave.»
# Mapa → «estación militar»: brota Black Mountain con su relieve REAL (la montaña más alta del sur) y sus 155 piezas del .esm
# (antenas, búnker) → «satélites de China»: la gran antena del juego se ilumina → «nightkin, Tabitha»: la nightkin del juego
# sube en la cima → la montaña se hunde en el mapa → «su gente»: los supermutantes como PEONES en la cima; ★ «Marcus se fue
# para no partir a su gente en dos»: la mitad marcha por el mapa hasta Jacobstown (el verbo le pasa al mapa) → «fortaleza»:
# la antena SUBE sobre el papel → «su propio país»: la región del Estado de Utobitha se pinta en MAGENTA → «nada más verlo»:
# un radar barre la región desde la antena → ★ «transmite su programa de radio por medio Mojave»: la señal sale de la antena
# y ENCIENDE el mapa a su paso; la cámara se abre a todo el Mojave (la escala sale del cuadro) → vuelta.
BM = DIO("black_mountain")


def _T4():
    k = ("p23_1", "p23_2", "p23_3", "p23_4")
    g0, g1 = F(k[0]) - M, E(k[3]) + .9 + M
    tSube = g0 - .5                                    # 15-dic noche (promesas): «Antes de la guerra era una estación militar» empieza a 0,4 s → la montaña ya brota en la entrada
    tLleno = tSube + 1.2
    tSat = W(k[0], "satelites")
    tMut = W(k[0], "supermutantes")
    tNk = W(k[1], "nightkin")
    tTab = W(k[1], "tabitha")
    tProf = W(k[1], "profeta")
    tMarc = W(k[1], "marcus")
    tDos = W(k[1], "dos")
    tAnt = W(k[2], "antena")
    tFort = W(k[2], "fortaleza")
    tPais = W(k[2], "pais")
    tUto = W(k[2], "utobitha")
    tOrden = W(k[2], "orden")
    tHum = W(k[2], "humano")
    tVer = W(k[2], "verlo")
    tAnt2 = W(k[3], "antena")
    tTrans = W(k[3], "transmite")
    tMoj = W(k[3], "mojave")
    tVuelta, tMapa = E(k[3]) + .1, E(k[3]) + .9
    tBaja = tNk - .3                                   # 3D grande de tSube a tBaja (≤ 14 s); Tabitha ya sobre el mapa, con su tarjeta
    CEN = BM["uv"]
    JAC = uv_mj(-108427.4, 96469.8)
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja - .4, 1], [tBaja + .5, 0]]
    OPD = [[tSube - .05, 0], [tSube + .4, 1], [tBaja + .2, 1], [tBaja + .6, 0]]
    YC = alto_dio(BM, 8896)
    c = [MAPA()]
    c.append(capa_dio(BM, REL, OPD, [[tSube + .3, 0], [tLleno + .4, .85], [tBaja - .4, .85], [tBaja, 0]], roca="#6a5a4a"))
    c.append(polvo(g0, .8, poligono=BM["pol"], n=90, trozos=12, tam=.6, vel=.5, sube=.7, color="#9a8a76", op=.5, semilla=31))
    c.append(dict(tipo="modelo", gltf=MF + "black_mountain_pueblo.glb", u=CEN[0], v=CEN[1], escala=BM["escala"], estiraY=BM["estiraY"],
                  nivel=0, giro=0, mancha=False, t0=tSube + .2, t1=tBaja + .7, entra="sube",
                  op=[[tSube + .2, 1], [tBaja - .3, 1], [tBaja + .3, 0]], ancla="estacion"))
    # «vigilaba los satélites de China»: la cima se enciende (luz fría de radar)
    c.append(dict(tipo="luz", u=CEN[0], v=CEN[1], dy=YC + .6, color=CIAN, dist=3, decae=1.4,
                  intensidad=[[g0, 8], [tSat - .3, 10], [tSat + .3, 22], [tMut - .2, 10], [tNk, 0]]))
    # «una nightkin inestable, Tabitha»: la nightkin del juego sube en la cima
    c.append(dict(tipo="modelo", gltf=MF + "nightkin.glb", u=CEN[0] + .002, v=CEN[1] + .001, escala=round(BM["escala"] * 9, 7), nivel=0,
                  giro=200, mancha=False, t0=tNk - .1, t1=tMarc, entra="sube", ancla="tabitha",
                  op=[[tNk - .1, 0], [tNk + .2, 1], [tMarc - .4, 1], [tMarc - .1, 0]]))
    c.append(dict(tipo="luz", u=CEN[0] + .002, v=CEN[1] + .001, dy=.8, color=MAGENTA, dist=2.4, decae=1.5,
                  intensidad=[[tNk - .2, 0], [tTab, 16], [tMarc - .3, 16], [tMarc, 0]]))
    # «su gente» en el mapa: los supermutantes como peones en la cima; ★ la mitad se va con Marcus hasta Jacobstown
    via = [CEN, [round(CEN[0] - .03, 5), round(CEN[1] - .05, 5)], [round((CEN[0] + JAC[0]) / 2, 5), round((CEN[1] + JAC[1]) / 2 - .02, 5)], JAC]
    c.append(dict(tipo="peones", ruta=[[CEN[0] + .006, CEN[1] + .004], [CEN[0] + .012, CEN[1] + .008]], n=4, sep=.9, alto=2.2,
                  color="#7a8a5a", oro="#b8a060", t0=tMarc - .4, marcha=[[tMarc - .4, 0]], lider=0,      # hoja 15-dic: desde tBaja tapaban a Tabitha
                  op=[[tMarc - .5, 0], [tMarc - .2, 1], [tFort - .4, 1], [tFort, 0]], ancla="tabitha2"))
    c.append(dict(tipo="peones", ruta=via, n=4, sep=.9, alto=2.2, color="#5a7a8a", oro="#b8a060", t0=tMarc - .4,
                  marcha=[[tMarc, 0], [tDos + 1.0, 1]], lider=0,
                  op=[[tMarc - .5, 0], [tMarc - .2, 1], [tFort - .4, 1], [tFort, 0]], ancla="marcus"))
    # «la antena en una fortaleza»: la antena del juego SUBE sobre el papel
    c.append(dict(tipo="modelo", gltf=MF + "antena_black_mountain.glb", u=CEN[0], v=CEN[1], escala=round(BM["escala"] * 2.5, 7), nivel=0,
                  giro=160, mancha=False, t0=tAnt - .2, t1=tMapa + .1, entra="sube", ancla="antena",
                  op=[[tAnt - .2, 0], [tAnt + .1, 1], [tVuelta + .3, 1], [tMapa - .1, 0]]))
    # «su propio país»: el Estado de Utobitha, pintado en MAGENTA
    c.append(dict(tipo="region", poligono=ovalo(CEN, .03, .026, 40, 15), color=MAGENTA, borde=MAGENTA, elev=.02, opMax=.14,
                  op=[[tPais - .3, 0], [tPais + .3, 1], [tTrans - .3, 1], [tTrans + .3, 0]]))
    # «nada más verlo»: el radar barre el país desde la antena
    c.append(dict(tipo="radar_t11", u=CEN[0], v=CEN[1], radio=3.0, y=.35, t0=round(tOrden - .2, 3), t1=round(tAnt2, 3),
                  brazo=[[.5, 0], [2.0, 360], [3.5, 720]], estela=50, color=MAGENTA))
    # ★ «transmite su propio programa de radio por medio Mojave»: la señal enciende el mapa a su paso
    c.append(dict(tipo="senal_radio_cw", u=CEN[0], v=CEN[1], textura=f"{R}/atlas/mapas/mojave_pip.jpg", t0=round(tTrans - .1, 3),
                  pulsos=3, cada=1.0, vel=26, alcance=60, color="#ffb0e0", ganancia=1.8,
                  op=[[tTrans - .1, 1], [tVuelta, 1], [tMapa, 0]]))
    c.append(dict(tipo="luz", u=CEN[0], v=CEN[1], dy=1.8, color=MAGENTA, dist=6, decae=1.2,
                  intensidad=[[tAnt2 - .2, 0], [tAnt2 + .3, 30], [tTrans, 40], [tVuelta, 20], [tMapa, 0]]))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#0c0a10", abajo="#4a3a40", op=[[tSube + .3, 0], [tLleno, .8], [tBaja, .8], [tBaja + .6, 0]]),
                  niebla=dict(color="#2c2630", densidad=[[tSube + .2, 0], [tLleno, .02], [tBaja, .02], [tBaja + .6, 0]])))
    cam_ = [cam(g0, CEN[0], CEN[1] + .004, 12, 46, -6),
            dict(cam(tLleno + .5, CEN[0], CEN[1], 9, 38, 10), sobre=0),
            dict(cam(tSat + .3, CEN[0], CEN[1], 6.5, 26, 24), sobre=.1),                   # la antena, de abajo
            dict(cam(tMut + .5, CEN[0], CEN[1], 7.5, 32, 30), sobre=0),
            cam(tTab + .2, CEN[0] + .002, CEN[1] + .001, 6.5, 50, 30),                     # Tabitha (ya sobre el mapa, con su tarjeta)
            cam(tMarc, CEN[0] - .01, CEN[1] - .01, 14, 56, 20),
            cam(tDos + .6, (CEN[0] + JAC[0]) / 2, (CEN[1] + JAC[1]) / 2, 34, 62, 6),        # hasta Jacobstown
            cam(tAnt + .3, CEN[0], CEN[1], 10, 46, -10),
            cam(tUto + .3, CEN[0], CEN[1], 12, 56, -6),
            cam(tVer, CEN[0], CEN[1], 10, 60, 0),
            cam(tAnt2 + .3, CEN[0], CEN[1], 9, 42, 10),
            cam(tMoj + .3, CEN[0], CEN[1] - .05, 58, 62, 4),                                  # todo el Mojave
            cam(tMapa, CEN[0], CEN[1] - .05, 56, 62, 2),
            cam(g1, CEN[0], CEN[1] - .04, 50, 62, 0)]
    hud = [dict(tipo="zona", t=g0, texto="BLACK MOUNTAIN"),
           dict(tipo="marcador", ancla="estacion", t0=g0 + .15, t1=tSat + 1.6, titulo="BLACK MOUNTAIN", sub="ESTACIÓN MILITAR · ANTES DE LA GUERRA", color=CIAN),
           dict(tipo="aviso", t0=tSat + .2, t1=tMut - .1, texto="VIGILABA SATÉLITES DE CHINA", xy=(960, 190)),
           dict(tipo="marcador", ancla="estacion", t0=tMut + .2, t1=tNk - .3, titulo="SUPERMUTANTES DE MARCUS", color=ACIDO),
           dict(tipo="marcador", ancla="tabitha", t0=tTab - .2, t1=tMarc - .2, titulo="TABITHA", sub="NIGHTKIN INESTABLE", color=MAGENTA, lado="arriba"),
           # 15-dic noche (promesa «Tabitha» con la CARA, §R44): su tarjeta con la cara del juego, a la izquierda, antes de su nombre
           dict(tipo="pegatina", slug="t4_tabitha_cara", xy=(330, 400), t0=tNk - .1, t1=tProf + .8, tam=270, giro=-4, titulo="TABITHA"),
           dict(tipo="sello", t0=tProf, t1=tMarc - .2, l1="PROFETA", l2="", color=MAGENTA, xy=(1460, 300), giro=-6),
           # 15-dic: la columna sale de cuadro y Jacobstown no entra: aviso fijo en vez de marcador sin ancla visible
           dict(tipo="aviso", t0=tMarc + .3, t1=tFort - .5, texto="MARCUS SE LLEVA A LA MITAD A JACOBSTOWN", xy=(960, 190)),
           dict(tipo="marcador", ancla="antena", t0=tFort, t1=tPais - .2, titulo="LA FORTALEZA", color=MAGENTA, lado="arriba"),
           dict(tipo="sello", t0=tUto - .3, t1=tOrden - .2, l1="ESTADO DE", l2="UTOBITHA", color=MAGENTA, xy=(1440, 320), giro=-5),
           dict(tipo="aviso", t0=tHum - .1, t1=tAnt2 - .3, texto="¿HUMANO? SE LE MATA NADA MÁS VERLO", xy=(960, 190)),
           dict(tipo="marcador", ancla="antena", t0=tAnt2, t1=tTrans - .1, titulo="LA ANTENA", sub="LO MÁS PERTURBADOR", color=MAGENTA, lado="arriba"),
           dict(tipo="marcador", ancla="antena", t0=tTrans, t1=tVuelta, titulo="RADIO UTOBITHA", sub="POR MEDIO MOJAVE", color=MAGENTA, lado="arriba")]
    toma("T4", g0, g1, c, cam_, hud=hud, sol=[60, 26, -40], ambientacion=True, fondo="#010603", focoRango=.14, near=.01,
         desenfoque=[[g0, 6], [g0 + .3, 3], [tVuelta, 3], [tMapa, 6], [g1, 14]],   # 15-dic noche: legible desde la 1.ª palabra
         estrella=["«Marcus se fue para no partir a su gente en dos» → la mitad de los peones supermutantes marcha por el mapa hasta Jacobstown → principio 2",
                   "«transmite su propio programa de radio por medio Mojave» → la señal sale de la antena y enciende el mapa a su paso; la cámara se abre a todo el Mojave → principio 8"],
         anclas=anclas(estacion=[*CEN, .35], tabitha=[CEN[0] + .002, CEN[1] + .001, YC + .7], tabitha2=[CEN[0] + .006, CEN[1] + .004, 1.4],
                       marcus=[*JAC, 1.4], antena=[*CEN, 2.2]))


# ======================================================================== T5 · p22_1..p22_3 · Ultra-Luxe (~33 s)
# «Es el casino más elegante del Strip de New Vegas: trajes blancos, máscaras, y un restaurante donde no entras sin
# reservación. / Lo dirige la Sociedad del Guante Blanco, una antigua tribu que firmó un contrato con el señor House. Ellos
# dejaban de comer gente, y él nunca revelaba cómo se llamaba su tribu antes. / Su creador dijo que estaban inspirados en lo
# que es Las Vegas en el fondo: un depredador escondido detrás del lujo.»
# Mapa → «casino»: brota el Strip con su relieve REAL y sus casinos del WastelandNV (diorama del canal: _atlas_fo_modelos) y
# la cámara baja al extremo SUR, a la cúpula del Ultra-Luxe → «máscaras»: la máscara blanca del juego sube sobre la cúpula
# → «restaurante»: el letrero del Gourmand del juego → «Sociedad del Guante Blanco»: su letrero → el Strip se hunde en el
# mapa → ★ «firmó un contrato con el señor House»: entre la Lucky 38 (sube en su sitio) y el Ultra-Luxe se despliega el
# CONTRATO con sus dos cláusulas; «nunca revelaba» le cae el sello SECRETO → ★ «un depredador escondido detrás del lujo»:
# tres zarpazos ROJOS rasgan el papel del Strip de punta a punta (el verbo le pasa al mapa) → vuelta.
_VG = "/videos/_atlas_fo_modelos/atlas/diorama/"
VG = json.load(open(os.path.join(V, "..", "_atlas_fo_modelos", "atlas", "diorama", "vegas.json"), encoding="utf-8"))
VG["pol"] = json.load(open(os.path.join(V, "..", "_atlas_fo_modelos", "atlas", "diorama", "vegas_pol.json"), encoding="utf-8"))


def _T5():
    k = ("p22_1", "p22_2", "p22_3")
    g0, g1 = F(k[0]) - M, E(k[2]) + .9 + M
    tSube = g0 - .5                                    # 15-dic noche (promesas): «Es el casino más elegante» a 0,4 s → el Strip ya brota en la entrada
    tLleno = tSube + 1.2
    tTraj = W(k[0], "trajes")
    tMasc = W(k[0], "mascaras")
    tRest = W(k[0], "restaurante")
    tRes = W(k[0], "reservacion")
    tSoc = W(k[1], "sociedad")
    tAnt = W(k[1], "antigua")
    tContr = W(k[1], "contrato")
    tHouse = W(k[1], "house")
    tDej = W(k[1], "dejaban")
    tNunca = W(k[1], "nunca")
    tCre = W(k[2], "creador")
    tVeg = W(k[2], "vegas")
    tDep = W(k[2], "depredador")
    tLujo = W(k[2], "lujo")
    tVuelta, tMapa = E(k[2]) + .1, E(k[2]) + .9
    tBaja = tAnt
    CEN = VG["uv"]
    UL = uv_mj(-18420, 88140)                          # ultraluxdome_wl (-18441, 88153) / ultraluxhotel_wl (-18401, 88113)
    L38 = uv_mj(-18889, 96472)
    YUL = alto_dio(VG, 4087)
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja - .4, 1], [tBaja + .5, 0]]
    OPD = [[tSube - .05, 0], [tSube + .4, 1], [tBaja + .2, 1], [tBaja + .6, 0]]
    c = [MAPA()]
    c.append(dict(tipo="diorama", caja=VG["caja"], textura=f"{R}/atlas/mapas/mojave_pip.jpg", altura=_VG + "vegas_alt.png",
                  pintura=_VG + "vegas_pin.png", aguaMapa=_VG + "vegas_agua.png", poligono=VG["pol"], alto=VG["alto"], zocalo=VG["zocalo"],
                  exagera=1.0, suavizar=.8, borde=1.6, segs=560, estratos=1.2, roca="#8a6f55", paredK=1, relieve=REL,
                  pinturaK=[[tSube + .3, 0], [tLleno + .4, .75], [tBaja - .4, .75], [tBaja, 0]], op=OPD))
    c.append(polvo(g0, .8, poligono=VG["pol"], n=80, trozos=10, tam=1.0, vel=.8, sube=1.0, color="#c9a477", op=.5, semilla=51))
    c.append(dict(tipo="modelo", gltf=MF + "vegas_ciudad.glb", u=CEN[0], v=CEN[1], escala=VG["escala"], estiraY=VG["estiraY"],
                  nivel=VG["nivel_centro"], giro=0, mancha=False, t0=tSube + .2, t1=tBaja + .7, entra="sube",
                  op=[[tSube + .2, 1], [tBaja - .3, 1], [tBaja + .3, 0]], ancla="strip"))
    # la cúpula del Ultra-Luxe se enciende de BLANCO (los trajes) y la máscara de la Sociedad sube sobre ella
    c.append(dict(tipo="luz", u=UL[0], v=UL[1], dy=YUL + .5, color="#f4f0ff", dist=3, decae=1.5,
                  intensidad=[[g0, 18], [tTraj - .3, 18], [tTraj + .3, 26], [tBaja - .3, 26], [tBaja, 0]]))
    # 15-dic noche (promesa «el casino más elegante»): el Ultra-Luxe se SEÑALA desde la entrada: luz cálida baja y halo en el suelo
    c.append(dict(tipo="luz", u=UL[0], v=UL[1] + .003, dy=YUL + .15, color=AMBAR, dist=2.2, decae=1.6,
                  intensidad=[[g0, 0], [g0 + .3, 14], [tTraj, 14], [tTraj + .5, 0]]))
    c.append(dict(tipo="modelo", gltf=MF + "mascara_wg.glb", u=UL[0], v=UL[1], escala=round(VG["escala"] * 40, 6), nivel=0, giro=180,
                  dy=[[tMasc - .2, YUL + .35], [tMasc + .6, YUL + .55], [tBaja - .3, YUL + .6]], mancha=False,
                  t0=tMasc - .2, t1=tBaja, op=[[tMasc - .2, 0], [tMasc + .1, 1], [tBaja - .5, 1], [tBaja - .2, 0]], ancla="mascara"))
    c.append(dict(tipo="modelo", gltf=MF + "letrero_gourmand.glb", u=UL[0] + .003, v=UL[1] + .004, escala=round(VG["escala"] * 5, 6), nivel=0,
                  giro=180, dy=YUL - .35, mancha=False, t0=tRest - .2, t1=tBaja, entra="sube",
                  op=[[tRest - .2, 0], [tRest + .1, 1], [tBaja - .5, 1], [tBaja - .2, 0]], ancla="gourmand"))
    c.append(dict(tipo="modelo", gltf=MF + "letrero_guante.glb", u=UL[0] - .004, v=UL[1] + .003, escala=round(VG["escala"] * 5, 6), nivel=0,
                  giro=180, dy=YUL - .35, mancha=False, t0=tSoc - .3, t1=tBaja, entra="sube",
                  op=[[tSoc - .3, 0], [tSoc, 1], [tBaja - .5, 1], [tBaja - .2, 0]], ancla="guante"))
    # ★ el CONTRATO, sobre el papel, entre la Lucky 38 y el Ultra-Luxe
    c.append(dict(tipo="modelo", gltf=MF + "lucky38.glb", u=L38[0], v=L38[1], escala=round(VG["escala"] * .5, 6), nivel=0, giro=0,
                  mancha=False, t0=tHouse - .4, t1=tMapa + .1, entra="sube", ancla="house",
                  op=[[tHouse - .4, 0], [tHouse - .1, 1], [tVuelta + .3, 1], [tMapa - .1, 0]]))
    MID = [round((UL[0] + L38[0]) / 2 + .012, 5), round((UL[1] + L38[1]) / 2, 5)]
    c.append(dict(tipo="decreto", u=MID[0], v=MID[1], dy=.15, ancho=3.4, alto=2.6, inclina=62, giro=0, titulo="CONTRATO",
                  lineas=["LA SOCIEDAD DEJA", "DE COMER GENTE", "", "HOUSE CALLA EL NOMBRE", "DE SU TRIBU"], firma="R. HOUSE",
                  sello=dict(t=round(tNunca + .2 - g0, 3), texto="SECRETO", color=ROJO), t0=tContr - .3, t1=tVeg - .2,
                  op=[[tContr - .3, 1], [tVeg - .2, 1]], ancla="contrato"))
    # ★ «un depredador escondido detrás del lujo»: tres zarpazos rasgan el papel del Strip
    c.append(dict(tipo="zarpazo_t4", u=CEN[0], v=round((CEN[1] + UL[1]) / 2, 5), largo=4.2, ancho=1.6, n=3, giro=70, t0=round(tDep - .05, 3),
                  dur=.3, color=ROJO, nucleo="#140202", op=[[tDep - .05, 1], [tVuelta, 1], [tMapa, 0]], semilla=9))
    c.append(dict(tipo="luz", u=CEN[0], v=round((CEN[1] + UL[1]) / 2, 5), dy=1.2, color=ROJO, dist=6, decae=1.3,
                  intensidad=[[tDep - .1, 0], [tDep + .2, 40], [tLujo + .4, 14], [tVuelta, 0]]))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#1d1838", abajo="#c9845a", op=[[tSube + .3, 0], [tLleno, .9], [tBaja, .9], [tBaja + .6, 0]]),
                  niebla=dict(color="#a88a70", densidad=[[tSube + .2, 0], [tLleno, .006], [tBaja, .006], [tBaja + .6, 0]])))
    cam_ = [cam(g0, UL[0], UL[1], 8, 44, 6),                                          # el Ultra-Luxe al centro desde el 1.er cuadro
            dict(cam(tLleno + .4, UL[0], UL[1], 5.5, 30, 10), sobre=.2),
            dict(cam(tTraj, UL[0], UL[1], 4.2, 18, 14), sobre=.35),                        # la cúpula del Ultra-Luxe a ras
            dict(cam(tMasc + .5, UL[0], UL[1], 3.4, 14, 20), sobre=.55),                   # mirando ARRIBA a la máscara
            dict(cam(tRest + .3, UL[0] + .002, UL[1] + .003, 3.6, 22, 30), sobre=.2),
            dict(cam(tSoc + .3, UL[0] - .002, UL[1] + .002, 3.8, 24, 4), sobre=.2),
            cam(tBaja + .6, MID[0], MID[1], 12, 56, 0),
            cam(tContr + .5, MID[0], MID[1], 7.5, 46, 0),                                   # el contrato
            cam(tNunca + .6, MID[0], MID[1], 6.5, 44, -4),
            cam(tVeg, CEN[0], round((CEN[1] + UL[1]) / 2, 5), 14, 58, 0),
            cam(tLujo + .3, CEN[0], round((CEN[1] + UL[1]) / 2, 5), 11, 54, 6),
            cam(tMapa, CEN[0], CEN[1], 18, 58, 0),
            cam(g1, CEN[0], CEN[1] + .01, 28, 60, -2)]
    hud = [dict(tipo="zona", t=g0, texto="ULTRA-LUXE"),
           dict(tipo="marcador", ancla="ultra", t0=g0 + .15, t1=tTraj - .2, titulo="ULTRA-LUXE", sub="EL CASINO MÁS ELEGANTE DEL STRIP", color=AMBAR),
           dict(tipo="marcador", ancla="mascara", t0=tMasc + .3, t1=tRest - .3, titulo="TRAJES BLANCOS · MÁSCARAS", color="#f4f0ff", lado="arriba"),
           dict(tipo="sello", t0=tRest + .4, t1=tSoc - .3, l1="SIN RESERVACIÓN", l2="NO ENTRAS", color=AMBAR, xy=(1460, 300), giro=-6),
           dict(tipo="marcador", ancla="guante", t0=tSoc + .2, t1=tBaja - .3, titulo="SOCIEDAD DEL GUANTE BLANCO", color="#f4f0ff"),
           dict(tipo="marcador", ancla="house", t0=tHouse + .2, t1=tDej - .2, titulo="SEÑOR HOUSE", sub="LUCKY 38", color=CIAN, lado="arriba"),
           dict(tipo="aviso", t0=tDej, t1=tNunca - .1, texto="DEJAN DE COMER GENTE", xy=(960, 190)),
           dict(tipo="marcador", ancla="contrato", t0=tNunca + .4, t1=tCre - .3, titulo="SU TRIBU DE ANTES", sub="SECRETO", color=ROJO, lado="arriba"),
           dict(tipo="aviso", t0=tCre, t1=tVeg + .2, texto="SU CREADOR: «INSPIRADOS EN LAS VEGAS»", xy=(960, 190)),
           dict(tipo="aviso", t0=tVeg + .4, t1=tDep - .2, texto="LAS VEGAS, EN EL FONDO", xy=(960, 190)),
           dict(tipo="marcador", ancla="strip", t0=tDep + .4, t1=tVuelta, titulo="UN DEPREDADOR", sub="DETRÁS DEL LUJO", color=ROJO)]
    toma("T5", g0, g1, c, cam_, hud=hud, sol=[-60, 20, 50], ambientacion=True, fondo="#010603", focoRango=.14, near=.01,
         sobreSuelo=.06,
         desenfoque=[[g0, 6], [g0 + .3, 3], [tVuelta, 3], [tMapa, 6], [g1, 14]],   # 15-dic noche: legible desde la 1.ª palabra
         estrella=["«firmó un contrato con el señor House» → entre la Lucky 38 y el Ultra-Luxe se despliega el contrato con sus cláusulas y le cae el sello SECRETO → principio 3",
                   "«un depredador escondido detrás del lujo» → tres zarpazos rojos rasgan el papel del Strip → principio 2"],
         anclas=anclas(strip=[*CEN, alto_dio(VG, 4400) + .4], ultra=[*UL, YUL + .6], mascara=[*UL, YUL + .9], gourmand=[UL[0] + .003, UL[1] + .004, YUL],
                       guante=[UL[0] - .004, UL[1] + .003, YUL], house=[*L38, 1.6], contrato=[*MID, 2.2]))


# ======================================================================== T6 · p21_1..p21_3 · Campamento Searchlight (~39 s)
# «El día que cayeron las bombas, la policía de Searchlight desvió un convoy de residuos nucleares que venía de San Onofre, y
# lo guardó en el cuartel de bomberos del pueblo. Ahí se quedaron los contenedores, más de doscientos años. / Siglos después,
# la RNC convirtió el pueblo en base. Y aprovechando un hueco en las patrullas, unos legionarios de Vulpes Inculta entraron
# al cuartel y abrieron los contenedores. / Los legionarios murieron al instante, y casi todos los soldados se volvieron
# necrófagos o murieron por la radiación.»
# Mapa, AÑO 2077 → «convoy … de San Onofre»: el camión del juego RUEDA por el mapa desde el oeste hasta Searchlight →
# «cuartel de bomberos»: brota Searchlight con su relieve REAL y sus 155 piezas; el cuartel (esquina sureste) se ilumina →
# ★ «los contenedores, más de doscientos años»: los barriles del juego se apilan uno a uno junto al cuartel y el año corre
# hasta 2281 → «la RNC lo convirtió en base»: luz ÁMBAR → el pueblo se hunde en el mapa → ★ «legionarios … entraron al
# cuartel»: sus PISADAS llegan desde el este hasta la puerta → «abrieron los contenedores»: el líquido radiactivo INUNDA el
# pueblo → «necrófagos»: los soldados necrófagos de la RNC del juego se levantan del verde → vuelta.
SL = DIO("searchlight")


def _T6():
    k = ("p21_1", "p21_2", "p21_3")
    g0, g1 = F(k[0]) - M, E(k[2]) + .9 + M
    tBomb = W(k[0], "bombas")
    tConv = W(k[0], "convoy")
    tSan = W(k[0], "san")
    tGuar = W(k[0], "guardo")
    tBomb2 = W(k[0], "bomberos")
    tCont = W(k[0], "contenedores")
    tDosc = W(k[0], "doscientos")
    tSig = W(k[1], "siglos")
    tRNC = W(k[1], "rnc")
    tHueco = W(k[1], "hueco")
    tLeg = W(k[1], "legionarios")
    tEntr = W(k[1], "entraron")
    tAbr = W(k[1], "abrieron")
    tMur = W(k[2], "murieron")
    tSold = W(k[2], "soldados")
    tNecro = W(k[2], "necrofagos")
    tMur2 = W(k[2], "murieron", 1)
    tVuelta, tMapa = E(k[2]) + .1, E(k[2]) + .9
    tSube = tGuar - .3
    tLleno = tSube + 1.2
    tBaja = tHueco - .1
    CEN = SL["uv"]
    FH = uv_mj(29082, -99398)                                      # nvsearchlightfirehouse
    PUERTA = uv_mj(28174, -98652)                                   # nv_signfirehouse_sl (el letrero, junto a la puerta)
    YF = alto_dio(SL, 6798)
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja - .4, 1], [tBaja + .5, 0]]
    OPD = [[tSube - .05, 0], [tSube + .4, 1], [tBaja + .2, 1], [tBaja + .6, 0]]
    c = [MAPA()]
    # «un convoy de residuos nucleares que venía de San Onofre»: el camión rueda desde el oeste
    ini = [round(CEN[0] - .16, 5), round(CEN[1] - .03, 5)]
    med = [round(CEN[0] - .07, 5), round(CEN[1] - .012, 5)]
    c.append(dict(tipo="modelo", gltf=MF + "camion.glb", u=ini[0], v=ini[1], escala=round(SL["escala"] * 22, 6), nivel=0, giro=90,
                  mancha=False, t0=g0 + .4, t1=tSube + .3, camina=[[g0 + .4, *ini], [tConv - .4, *ini], [tSan, *med], [tGuar - .2, *CEN]],
                  op=[[g0 + .4, 0], [g0 + .8, 1], [tSube - .1, 1], [tSube + .2, 0]], ancla="convoy"))   # 15-dic: desde la entrada
    c.append(dict(tipo="luz", u=CEN[0], v=CEN[1], dy=1.0, color=ACIDO, dist=6, decae=1.4,
                  intensidad=[[g0 + .5, 0], [g0 + 1.0, 10], [tSube, 10], [tSube + .3, 0]]))
    c.append(capa_dio(SL, REL, OPD, [[tSube + .3, 0], [tLleno + .4, .85], [tBaja - .4, .85], [tBaja, 0]]))
    c.append(polvo(tSube + .1, 1.1, poligono=SL["pol"], n=80, trozos=10, tam=.5, vel=.5, sube=.6, color="#a98f74", op=.5, semilla=61))
    c.append(dict(tipo="modelo", gltf=MF + "searchlight_pueblo.glb", u=CEN[0], v=CEN[1], escala=SL["escala"], estiraY=SL["estiraY"],
                  nivel=0, giro=0, mancha=False, t0=tSube + .2, t1=tBaja + .7, entra="sube",
                  op=[[tSube + .2, 1], [tBaja - .3, 1], [tBaja + .3, 0]], ancla="pueblo"))
    c.append(dict(tipo="luz", u=FH[0], v=FH[1], dy=YF + .4, color="#ffe2b0", dist=2.4, decae=1.4,
                  intensidad=[[tBomb2 - .3, 0], [tBomb2 + .2, 14], [tRNC, 14], [tRNC + .3, 0]]))
    # ★ los contenedores, uno a uno junto al cuartel (dos filas de tres + uno encima)
    BAR = [(-.0025, -.0015, 0), (-.0010, -.0015, 0), (.0005, -.0015, 0), (-.0018, .0, 0), (-.0003, .0, 0), (.0012, .0, 0), (-.001, -.0008, .14)]
    for i, (du, dv, dz) in enumerate(BAR):
        t0 = tCont - .2 + .12 * i
        c.append(dict(tipo="modelo", gltf=MF + "barril.glb", u=round(FH[0] - .004 + du, 5), v=round(FH[1] + .003 + dv, 5),
                      escala=round(SL["escala"] * 8, 6), nivel=0, giro=17 * i, dy=dz, mancha=False, t0=round(t0, 3), t1=tBaja, entra="sube",
                      op=[[t0, 0], [t0 + .15, 1], [tBaja - .5, 1], [tBaja - .2, 0]], **({"ancla": "contenedores"} if i == 4 else {})))
    c.append(dict(tipo="luz", u=FH[0] - .004, v=FH[1] + .003, dy=YF + .25, color=ACIDO, dist=1.4, decae=1.6,
                  intensidad=[[tCont, 0], [tCont + .6, 7], [tRNC - .2, 7], [tRNC, 2], [tBaja, 0]]))
    # «la RNC convirtió el pueblo en base»: luz ÁMBAR sobre el pueblo
    c.append(dict(tipo="luz", u=CEN[0], v=CEN[1], dy=alto_dio(SL, 6857) + .9, color=AMBAR, dist=5, decae=1.5,
                  intensidad=[[tRNC - .2, 0], [tRNC + .4, 22], [tBaja - .3, 22], [tBaja, 0]]))
    # ★ las pisadas de los legionarios llegan desde el este hasta la puerta del cuartel (mapa plano)
    c.append(dict(tipo="huellas", ruta=[[round(FH[0] + .05, 5), round(FH[1] - .01, 5)], [round(FH[0] + .02, 5), round(FH[1] - .002, 5)], PUERTA],
                  t0=round(tLeg - .2, 3), dur=round(tAbr - tLeg - .1, 3), paso=.5, tam=.34, lado=.13, color="#3a0a08",
                  op=[[tLeg - .2, 1], [tMur2, 1], [tVuelta, 0]], ancla="legion"))
    # los contenedores en el mapa plano (los MISMOS) y el líquido radiactivo que inunda el pueblo
    for i, (du, dv, dz) in enumerate(BAR[:4]):
        c.append(dict(tipo="modelo", gltf=MF + "barril.glb", u=round(FH[0] - .006 + du * 2.5, 5), v=round(FH[1] + .005 + dv * 2.5, 5),
                      escala=round(SL["escala"] * 22, 6), nivel=0, giro=25 * i, mancha=False, t0=round(tBaja + .4, 3), t1=tMapa,
                      op=[[tBaja + .4, 0], [tBaja + .7, 1], [tNecro, 1], [tNecro + .4, 0]],
                      vuelve="los MISMOS contenedores del cuartel, ya sobre el mapa plano, antes de que los abran",
                      **({"ancla": "barriles"} if i == 0 else {})))
    c.append(dict(tipo="radiacion_nv", poligono=ovalo(CEN, .022, .02, 36, 10), t0=round(tAbr, 3), sube=2.2, alto=.18, color=ACIDO,
                  burbujas=40, luzInt=24, op=[[tAbr, 1], [tVuelta, 1], [tMapa, 0]], semilla=21))
    # «se volvieron necrófagos»: los soldados necrófagos de la RNC se levantan del verde
    NEC = [(-.010, .004, 200), (.006, -.007, 150), (-.002, .011, 230), (.012, .006, 170), (-.013, -.008, 190)]
    for i, (du, dv, g) in enumerate(NEC):
        t0 = tNecro - .3 + .15 * i
        c.append(dict(tipo="modelo", gltf=MF + "necrofago_rnc.glb", u=round(CEN[0] + du, 5), v=round(CEN[1] + dv, 5), escala=round(SL["escala"] * 28, 6),
                      nivel=0, giro=g, mancha=False, t0=round(t0, 3), t1=tMapa + .1, entra="sube",
                      op=[[t0, 0], [t0 + .3, 1], [tVuelta + .3, 1], [tMapa - .1, 0]], **({"ancla": "necro"} if i == 0 else {})))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#0e120a", abajo="#5a6a3a", op=[[tSube + .3, 0], [tLleno, .8], [tBaja, .8], [tBaja + .6, 0]]),
                  niebla=dict(color="#334028", densidad=[[tSube + .2, 0], [tLleno, .02], [tBaja, .02], [tBaja + .6, 0]])))
    cam_ = [cam(g0, round(ini[0] + .02, 5), ini[1], 24, 60, -4),
            cam(tConv + .3, round(ini[0] * .7 + med[0] * .3, 5), round(ini[1] * .7 + med[1] * .3, 5), 12, 52, -4),
            cam(tSan + .2, med[0], med[1], 12, 52, -4),                                     # el convoy rueda
            cam(tGuar - .3, CEN[0], CEN[1], 13, 54, -6),
            dict(cam(tLleno + .3, FH[0], FH[1], 6, 36, 20), sobre=.05),
            dict(cam(tBomb2 + .5, FH[0], FH[1], 3.6, 24, 30), sobre=.1),                     # el cuartel a ras
            dict(cam(tCont + .6, FH[0] - .004, FH[1] + .003, 2.4, 22, 20), sobre=.05),       # los contenedores
            dict(cam(tSig, FH[0] - .002, FH[1], 4.5, 30, 10), sobre=.05),
            dict(cam(tRNC + .4, CEN[0], CEN[1], 7, 40, 0), sobre=0),
            cam(tBaja + .6, FH[0] + .01, FH[1], 9, 52, 6),
            cam(tLeg + .4, FH[0] + .025, FH[1] - .004, 7, 48, 10),                           # las pisadas desde el este
            cam(tEntr + .4, FH[0] + .005, FH[1], 6, 46, 4),
            cam(tAbr + .8, CEN[0], CEN[1], 9, 50, 0),                                         # la inundación
            cam(tMur + .4, CEN[0], CEN[1], 8, 46, -6),
            cam(tNecro + .5, CEN[0], CEN[1], 6, 40, -10),                                     # los necrófagos
            cam(tMapa, CEN[0], CEN[1], 16, 56, -4),
            cam(g1, CEN[0], CEN[1], 28, 60, -4)]
    hud = [dict(tipo="zona", t=g0, texto="CAMPAMENTO SEARCHLIGHT"),
           dict(tipo="anio", t=tBomb - .2, valor=2077),
           dict(tipo="marcador", ancla="convoy", t0=tConv + .2, t1=tGuar - .3, titulo="CONVOY NUCLEAR", sub="DESDE SAN ONOFRE", color=ACIDO),
           dict(tipo="marcador", ancla="pueblo", t0=tBomb2 - .1, t1=tCont - .3, titulo="CUARTEL DE BOMBEROS", sub="SEARCHLIGHT", color=AMBAR),
           dict(tipo="marcador", ancla="contenedores", t0=tCont + .3, t1=tDosc - .1, titulo="LOS CONTENEDORES", color=ACIDO, lado="arriba"),
           dict(tipo="contador", t0=tDosc - .1, t1=tSig - .1, de=2077, a=2281, etiqueta="AHÍ SE QUEDARON", xy=(960, 190)),
           dict(tipo="anio", t=tSig, valor=2281),
           dict(tipo="marcador", ancla="pueblo", t0=tRNC + .2, t1=tBaja - .3, titulo="BASE DE LA RNC", color=AMBAR),
           dict(tipo="aviso", t0=tHueco, t1=tLeg - .2, texto="UN HUECO EN LAS PATRULLAS", xy=(960, 190)),
           dict(tipo="marcador", ancla="legion", t0=tLeg + .2, t1=tAbr - .2, titulo="LEGIONARIOS DE VULPES INCULTA", color=ROJO),
           dict(tipo="marcador", ancla="barriles", t0=tAbr + .1, t1=tMur - .2, titulo="ABREN LOS CONTENEDORES", color=ACIDO, lado="arriba"),
           dict(tipo="sello", t0=tMur, t1=tSold - .1, l1="MUERTOS", l2="AL INSTANTE", color=ROJO, xy=(1460, 300), giro=-6),
           dict(tipo="marcador", ancla="necro", t0=tNecro + .2, t1=tMur2 - .1, titulo="SOLDADOS NECRÓFAGOS", sub="RNC", color=ACIDO, lado="arriba"),
           dict(tipo="aviso", t0=tMur2, t1=tVuelta, texto="O MUERTOS POR LA RADIACIÓN", xy=(960, 190))]
    toma("T6", g0, g1, c, cam_, hud=hud, sol=[70, 22, -30], ambientacion=True, fondo="#010603", focoRango=.14, near=.01,
         sobreSuelo=.06,
         desenfoque=[[g0, 14], [tSube - .3, 6], [tSube + .3, 4], [tLleno, 3], [tVuelta, 3], [tMapa, 6], [g1, 14]],
         estrella=["«ahí se quedaron los contenedores, más de doscientos años» → los barriles del juego se apilan uno a uno junto al cuartel y el año corre de 2077 a 2281 → principio 1",
                   "«unos legionarios … entraron al cuartel y abrieron los contenedores» → sus pisadas cruzan el mapa hasta la puerta y el verde radiactivo inunda el pueblo → principio 2"],
         anclas=anclas(convoy=[*med, .9], pueblo=[*FH, YF + .55], contenedores=[FH[0] - .004, FH[1] + .003, YF + .35],
                       legion=[round(FH[0] + .03, 5), round(FH[1] - .005, 5), .5], barriles=[FH[0] - .006, FH[1] + .005, .9],
                       necro=[CEN[0] - .010, CEN[1] + .004, 1.0]))


# ======================================================================== T7 · p20_2..p20_4 · Villa de la Sierra Madre (~45 s)
# «Los edificios eran de arena pegada con saliva y pegamento, y cuando hubo accidentes, los jefes destruyeron los informes
# médicos. / Y había algo peor que el dueño no sabía. A cambio de su tecnología, los ejecutivos de Big MT usaron la Sierra
# Madre como campo de pruebas, y a sus trabajadores como cobayas. / Cuando la ventilación barata se atascó, salió una nube
# roja: un tóxico experimental de Big MT. Les dieron trajes que nadie había probado, el polvo corroyó los cierres, y los
# hombres quedaron sellados adentro. Salieron cortándolos con cuchillos de carne.»
# FORMA NUEVA (no la del gancho T1): sin casino ni ascensor; la villa vista DE CERCA y luego como laboratorio.
# Mapa de Dead Money → «edificios … de arena»: brota la Villa (relieve REAL + 1 073 piezas) y los edificios SUELTAN arena →
# «informes médicos»: arden en la plaza de la fuente → la villa se hunde en el mapa → «Big MT»: el cerebro de un Think Tank
# del juego baja sobre la villa → ★ «campo de pruebas … cobayas»: una JAULA brota del papel y encierra la villa entera →
# ★ «nube roja»: un remolino ROJO gira sobre la villa → «trajes que nadie había probado»: dentro aparecen los trajes del juego
# (la Gente Fantasma) → «sellados adentro» / «cuchillos de carne» en 2D → vuelta.
def _T7():
    k = ("p20_2", "p20_3", "p20_4")
    g0, g1 = F(k[0]) - M, E(k[2]) + .9 + M
    tEdif = W(k[0], "edificios")
    tArena = W(k[0], "arena")
    tSaliva = W(k[0], "saliva")
    tAcc = W(k[0], "accidentes")
    tDestr = W(k[0], "destruyeron")
    tInf = W(k[0], "informes")
    tPeor = W(k[1], "peor")
    tDueno = W(k[1], "dueno")
    tTec = W(k[1], "tecnologia")
    tBig = W(k[1], "big")
    tCampo = W(k[1], "campo")
    tCob = W(k[1], "cobayas")
    tVent = W(k[2], "ventilacion")
    tNube = W(k[2], "nube")
    tTox = W(k[2], "toxico")
    tTraj = W(k[2], "trajes")
    tCorr = W(k[2], "corroyo")
    tSell = W(k[2], "sellados")
    tCuch = W(k[2], "cuchillos")
    tVuelta, tMapa = E(k[2]) + .1, E(k[2]) + .9
    tSube = tEdif - .2
    tLleno = tSube + 1.2
    tBaja = tTec - .3                                          # 3D grande de tSube a tBaja (≤ 14 s)
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja - .4, 1], [tBaja + .5, 0]]
    OPD = [[tSube - .05, 0], [tSube + .4, 1], [tBaja + .2, 1], [tBaja + .6, 0]]
    C_ = FUENTE
    c = [MAPA(textura=PIP_SM)]
    c.append(dict(tipo="diorama", caja=SM["caja"], textura=PIP_SM, altura=f"{R}/atlas/diorama/sierra_alt.png",
                  pintura=f"{R}/atlas/diorama/sierra_pin.png", aguaMapa=f"{R}/atlas/diorama/sierra_agua.png", poligono=SM_POL,
                  alto=SM["alto"], zocalo=SM["zocalo"], exagera=1.0, suavizar=.8, borde=1.6, segs=560, estratos=1.2,
                  roca="#5c4a40", paredK=1, relieve=REL, pinturaK=[[tSube + .3, 0], [tLleno + .4, .8], [tBaja - .4, .8], [tBaja, 0]], op=OPD))
    c.append(dict(tipo="modelo", gltf=MF + "sierra_pueblo.glb", u=FUENTE[0], v=FUENTE[1], escala=K_SM, estiraY=SM["estiraY"],
                  nivel=1024, giro=0, mancha=False, t0=tSube + .2, t1=tBaja + .7, entra="sube",
                  op=[[tSube + .2, 1], [tBaja - .3, 1], [tBaja + .3, 0]], ancla="villa",
                  vuelve="la MISMA villa del gancho (es el lugar del puesto 20): aquí sin casino, a ras de sus calles"))
    # «de arena pegada con saliva»: los edificios SUELTAN arena (cortinas de polvo que se escurren de la villa)
    YV = alto_sm(1241)
    for i, (du, dv) in enumerate(((0, 0), (-.03, .02), (.035, -.015), (-.015, -.03), (.02, .03))):
        c.append(polvo(tArena + .15 * i, 2.2, u=round(C_[0] + du, 5), v=round(C_[1] + dv, 5), radio=.012, vida=1.8, n=90, trozos=6, tam=.9,
                       vel=.35, sube=-.25, color="#c8a878", op=.7, semilla=70 + i, dy=YV + 1.6))
    # «los jefes destruyeron los informes médicos»: arden en la plaza de la fuente
    c.append(dict(tipo="fuego", puntos=[[C_[0] + .004, C_[1] + .003, .9, 0]], llamas=7, chispas=30, humo=4, luz=320, luzDist=4,
                  op=[[tDestr - .2, 0], [tDestr + .2, 1], [tBaja - .4, 1], [tBaja - .1, 0]], semilla=17))
    # «Big MT»: el cerebro de un Think Tank baja sobre la villa (mapa plano)
    c.append(dict(tipo="modelo", gltf=MF + "cerebro_think_tank.glb", u=C_[0], v=round(C_[1] - .03, 5), escala=round(K_SM * 9, 6), nivel=0,
                  giro=180, dy=[[tBig - .4, 6.0], [tBig + .6, 1.2]], mancha=False, t0=tBig - .4, t1=tMapa + .1, ancla="bigmt",
                  op=[[tBig - .4, 0], [tBig, 1], [tVuelta + .3, 1], [tMapa - .1, 0]]))
    c.append(dict(tipo="luz", u=C_[0], v=round(C_[1] - .03, 5), dy=3.5, color=CIAN, dist=10, decae=1.3,
                  intensidad=[[tBig - .3, 0], [tBig + .4, 30], [tNube, 18], [tVuelta, 0]]))
    # ★ «campo de pruebas … cobayas»: la JAULA brota del papel y encierra la villa
    c.append(dict(tipo="jaula", u=C_[0], v=C_[1], radio=6, alto=5.5, barras=16, color="#8a9aa8", brillo=CIAN,
                  intensidad=[[tCampo, 0], [tCob, 1.2], [tNube, .5], [tVuelta, .5]], t0=round(tCampo - .2, 3), dur=1.6,
                  op=[[tCampo - .2, 1], [tVent - .3, 1], [tVent + .2, 0]], ancla="jaula"))
    # ★ «la ventilación barata se atascó, salió una nube roja» (15-dic noche, promesas: la jaula TAPABA la nube) → la jaula se va
    # en «ventilación»; de la rejilla de la villa sale el chorro rojo y se hace remolino que cubre la villa ANTES de «nube»
    VENT = [round(C_[0] + .004, 5), round(C_[1] + .003, 5)]
    c.append(polvo(tVent + .3, 3.4, u=VENT[0], v=VENT[1], radio=.002, vida=2.4, n=260, trozos=0, tam=.9, vel=.9, sube=3.2, color="#d8443a",
                   op=.85, semilla=71, dy=YV))
    c.append(dict(tipo="ventisca", u=C_[0], v=C_[1], radio=5, alto=4.5, n=900, tam=1.1, vel=1.1, color="#d8443a", t0=round(tVent + .8, 3),
                  op=[[tVent + .8, 0], [tNube - .7, 1], [tVuelta, 1], [tMapa, 0]], semilla=9))
    c.append(dict(tipo="luz", u=VENT[0], v=VENT[1], dy=YV + 1.5, color=ROJO, dist=16, decae=1.2,
                  intensidad=[[tVent + .2, 0], [tVent + 1.2, 40], [tNube + .6, 60], [tVuelta, 40], [tMapa, 0]]))
    # «trajes que nadie había probado»: los trajes del juego (la Gente Fantasma), dentro de la nube
    GF = [(-.028, .018, 160), (.024, -.012, 210), (-.006, -.03, 190), (.032, .022, 230)]
    for i, (du, dv, g) in enumerate(GF):
        t0 = tTraj - .2 + .18 * i
        c.append(dict(tipo="modelo", gltf=MF + "gente_fantasma.glb", u=round(C_[0] + du, 5), v=round(C_[1] + dv, 5), escala=round(K_SM * 12, 6),
                      nivel=0, giro=g, mancha=False, t0=round(t0, 3), t1=tMapa + .1, entra="sube",
                      op=[[t0, 0], [t0 + .3, 1], [tVuelta + .3, 1], [tMapa - .1, 0]], **({"ancla": "trajes"} if i == 0 else {})))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#140c0a", abajo="#6a4a38", op=[[tSube + .3, 0], [tLleno, .8], [tBaja, .8], [tBaja + .6, 0]]),
                  niebla=dict(color="#3a2c24", densidad=[[tSube + .2, 0], [tLleno, .006], [tBaja, .006], [tBaja + .6, 0]])))
    cam_ = [cam(g0, C_[0], C_[1] + .06, 90, 64, -4),
            cam(tSube - .2, C_[0], C_[1] + .02, 55, 56, -4),
            dict(cam(tLleno + .3, C_[0], C_[1], 26, 36, 14), sobre=2),
            dict(cam(tArena + .4, C_[0] + .01, C_[1], 16, 24, 26), sobre=2.5),              # a ras de las calles: la arena cae
            dict(cam(tAcc, C_[0], C_[1] + .005, 12, 22, 10), sobre=1.8),
            dict(cam(tInf + .3, C_[0] + .004, C_[1] + .003, 7, 20, -6), sobre=1.2),         # los informes arden
            dict(cam(tDueno, C_[0], C_[1], 22, 40, -10), sobre=1.5),
            cam(tBaja + .6, C_[0], C_[1] - .01, 60, 56, -4),
            cam(tBig + .5, C_[0], C_[1] - .02, 46, 46, 0),                                    # el cerebro de Big MT
            cam(tCob + .3, C_[0], C_[1], 30, 46, 6),                                          # la jaula entera
            cam(tVent + .3, C_[0] + .004, C_[1] + .003, 16, 40, 8),                           # la rejilla que escupe la nube
            cam(tNube + .6, C_[0], C_[1], 22, 38, 12),                                        # el remolino rojo
            cam(tTraj + .6, C_[0], C_[1], 16, 30, 18),
            cam(tSell, C_[0], C_[1], 22, 38, 10),
            cam(tVuelta, C_[0], C_[1], 50, 48, 4),
            cam(tMapa, C_[0], C_[1] + .03, 80, 60, 0),
            cam(g1, C_[0], C_[1] + .05, 95, 64, -2)]
    hud = [dict(tipo="zona", t=g0, texto="VILLA DE LA SIERRA MADRE"),
           dict(tipo="marcador", ancla="villa", t0=tArena, t1=tAcc - .3, titulo="ARENA + SALIVA + PEGAMENTO", color=AMBAR),
           dict(tipo="aviso", t0=tAcc - .1, t1=tDestr - .2, texto="ACCIDENTES", xy=(960, 190)),
           dict(tipo="marcador", ancla="villa2", t0=tInf - .1, t1=tPeor - .2, titulo="INFORMES MÉDICOS", sub="DESTRUIDOS", color=ROJO, lado="abajo"),
           dict(tipo="aviso", t0=tPeor, t1=tTec - .2, texto="ALGO QUE EL DUEÑO NO SABÍA", xy=(960, 190)),
           dict(tipo="marcador", ancla="bigmt", t0=tBig + .2, t1=tCampo - .2, titulo="BIG MT", sub="SU TECNOLOGÍA", color=CIAN, lado="arriba"),
           dict(tipo="marcador", ancla="jaula", t0=tCampo + .3, t1=tCob - .2, titulo="CAMPO DE PRUEBAS", color=CIAN, lado="arriba"),
           dict(tipo="sello", t0=tCob, t1=tVent - .1, l1="COBAYAS", l2="SUS TRABAJADORES", color=CIAN, xy=(1460, 300), giro=-6),
           dict(tipo="aviso", t0=tVent, t1=tNube - .1, texto="VENTILACIÓN BARATA: SE ATASCA", xy=(960, 190)),
           dict(tipo="marcador", ancla="vent", t0=tVent + 1.0, t1=tTox - .3, titulo="NUBE ROJA", color=ROJO, lado="arriba"),
           dict(tipo="marcador", ancla="vent", t0=tTox - .2, t1=tTraj - .3, titulo="NUBE ROJA", sub="TÓXICO EXPERIMENTAL DE BIG MT", color=ROJO, lado="arriba"),
           dict(tipo="marcador", ancla="trajes", t0=tTraj + .3, t1=tCorr - .2, titulo="TRAJES SIN PROBAR", color=ROJO, lado="arriba"),
           dict(tipo="aviso", t0=tCorr, t1=tSell - .1, texto="EL POLVO CORROE LOS CIERRES", xy=(960, 190)),
           dict(tipo="sello", t0=tSell, t1=tCuch - .2, l1="SELLADOS", l2="ADENTRO", color=ROJO, xy=(1460, 300), giro=-6),
           dict(tipo="aviso", t0=tCuch - .1, t1=tVuelta + .3, texto="LOS CORTARON CON CUCHILLOS DE CARNE", xy=(960, 190))]
    toma("T7", g0, g1, c, cam_, hud=hud, sol=[-50, 28, 40], ambientacion=True, fondo="#010603", focoRango=.14, near=.05,
         sobreSuelo=.3,
         desenfoque=[[g0, 14], [tSube - .3, 6], [tSube + .3, 4], [tLleno, 3], [tVuelta, 3], [tMapa, 6], [g1, 14]],
         estrella=["«usaron la Sierra Madre como campo de pruebas, y a sus trabajadores como cobayas» → una jaula brota del papel y encierra la villa entera bajo el cerebro de Big MT → principio 3",
                   "«salió una nube roja» → un remolino rojo gira sobre la villa dentro de la jaula y de él salen los trajes → principio 5"],
         anclas=anclas(villa=[*C_, YV + 2.5], villa2=[*C_, 1.4], bigmt=[C_[0], round(C_[1] - .03, 5), 5.5], jaula=[*C_, 2.0], vent=[round(C_[0] + .004, 5), round(C_[1] + .003, 5), 2.0], trajes=[C_[0] - .05, C_[1] + .03, 2.4]))


# ======================================================================== T8 · p19_1..p19_4 · Hopeville, la Divisoria (~39 s)
# «Era un pueblo rodeado de silos nucleares, sobre un terreno que temblaba seguido. / El Ejército hizo un trato con Big MT: usar
# Hopeville como campo de pruebas del control del clima. Y a la gente de la zona, como cobayas. / Y a los obreros que protestaban,
# los mandaban a Big MT como sujetos de prueba. / Siglos después, un mensajero entregó un paquete en Hopeville. Llevaba los
# códigos de lanzamiento. Los misiles estallaron dentro de sus silos sellados, y los temblores borraron la comunidad entera.
# Ese mensajero eras tú.»
# Mapa de la Divisoria (Lonesome Road) → «pueblo»: brota Hopeville (relieve REAL del mundo NVDLC04Road01World + sus piezas) →
# «silos nucleares»: los cohetes del silo del juego SUBEN alrededor → «temblaba»: el cuadro tiembla → «trato con Big MT»: el
# mismo tanque-cerebro de T7 → «control del clima»: una cúpula de cielo falso se cierra sobre el pueblo → «obreros … a Big MT»:
# una fila de puntos sale de Hopeville hacia el norte → ★ «un mensajero entregó un paquete»: la FLECHA DEL JUGADOR del mapa camina
# hasta Hopeville → «estallaron dentro de sus silos»: el suelo se agrieta y se abre un agujero en cada silo → «borraron la
# comunidad»: tachón → ★ «Ese mensajero eras tú»: la flecha se queda sola y se marca TÚ.
PIP_LR = f"{R}/atlas/dlc/divisoria_pip.jpg"
_ALR = json.load(open(os.path.join(AQUI, "dlc", "afin_divisoria.json"), encoding="utf-8"))["_M"]


def uv_lr(x, y):
    """coordenadas de NVDLC04Road01World (LonesomeRoad.esm) → u, v del mapa del Pip-Boy de la Divisoria (afín de 11 marcadores)."""
    return [round(x * _ALR[0][0] + y * _ALR[1][0] + _ALR[2][0], 5), round(x * _ALR[0][1] + y * _ALR[1][1] + _ALR[2][1], 5)]


def _T8():
    k = ("p19_1", "p19_2", "p19_3", "p19_4")
    HV = DIO("hopeville")
    g0, g1 = F(k[0]) - M, E(k[3]) + .9 + M
    tPueblo = W(k[0], "pueblo")
    tSilos = W(k[0], "silos")
    tTemb = W(k[0], "temblaba")
    tEj = W(k[1], "ejercito")
    tBig = W(k[1], "big")
    tHope = W(k[1], "hopeville")
    tCampo = W(k[1], "campo")
    tClima = W(k[1], "clima")
    tGente = W(k[1], "gente")
    tCob = W(k[1], "cobayas")
    tObr = W(k[2], "obreros")
    tMand = W(k[2], "mandaban")
    tSuj = W(k[2], "sujetos")
    tSig = W(k[3], "siglos")
    tMens = W(k[3], "mensajero")
    tPaq = W(k[3], "paquete")
    tHope2 = W(k[3], "hopeville")
    tCod = W(k[3], "codigos")
    tMis = W(k[3], "misiles")
    tEst = W(k[3], "estallaron")
    tSell = W(k[3], "sellados")
    tTembl = W(k[3], "temblores")
    tBorr = W(k[3], "borraron")
    tEse = W(k[3], "ese")
    tEras = W(k[3], "eras")
    tVuelta, tMapa = E(k[3]) + .1, E(k[3]) + .9
    tSube = tPueblo - .3
    tLleno = tSube + 1.2
    tBaja = tHope - .1                                            # 3D grande ≈ 9,5 s
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja - .4, 1], [tBaja + .5, 0]]
    OPD = [[tSube - .05, 0], [tSube + .4, 1], [tBaja + .2, 1], [tBaja + .6, 0]]
    CEN = HV["uv"]
    HQ = uv_lr(2080, 8096)                                         # cuartel general de la base de misiles
    # los silos: búnker del silo, entradas oeste y este y estación de carga (marcadores del .esm)
    SIL = [uv_lr(-3776, 3680), uv_lr(704, 5152), uv_lr(5184, 3712), uv_lr(1760, 1024)]
    SC = [round(sum(p[0] for p in SIL) / 4, 5), round(sum(p[1] for p in SIL) / 4, 5)]
    c = [MAPA(textura=PIP_LR)]
    c.append(capa_dio(HV, REL, OPD, [[tSube + .3, 0], [tLleno + .4, .85], [tBaja - .4, .85], [tBaja, 0]], roca="#5d5048", textura=PIP_LR))
    c.append(polvo(tSube + .1, 1.1, poligono=HV["pol"], n=80, trozos=10, tam=.6, vel=.5, sube=.7, color="#a98f74", op=.5, semilla=81))
    c.append(dict(tipo="modelo", gltf=MF + "hopeville_pueblo.glb", u=CEN[0], v=CEN[1], escala=HV["escala"], estiraY=HV["estiraY"],
                  nivel=0, giro=0, mancha=False, t0=tSube + .2, t1=tBaja + .7, entra="sube",
                  op=[[tSube + .2, 1], [tBaja - .3, 1], [tBaja + .3, 0]], ancla="pueblo"))
    # «rodeado de silos nucleares»: los cohetes del silo SUBEN, uno por silo, con su luz verde
    for i, (u, v) in enumerate(SIL):
        t0 = tSilos - .2 + .2 * i
        c.append(dict(tipo="modelo", gltf=MF + "misil_silo.glb", u=u, v=v, escala=HV["escala"], estiraY=1.0, nivel=0, giro=0, mancha=False,
                      t0=round(t0, 3), t1=tBig + .3, entra="sube", op=[[t0, 0], [t0 + .2, 1], [tBig - .3, 1], [tBig, 0]],
                      **({"ancla": "silo"} if i == 1 else {})))
        c.append(dict(tipo="luz", u=u, v=v, dy=1.2, color=ACIDO, dist=2.2, decae=1.5,
                      intensidad=[[t0, 0], [t0 + .4, 9], [tBig - .3, 9], [tBig, 0]]))
    # «sobre un terreno que temblaba seguido»
    c.append(dict(tipo="temblor_mc", t0=round(tTemb - .1, 3), dur=1.6, amp=.35, semilla=4))
    c.append(polvo(tTemb, 1.4, poligono=HV["pol"], n=60, trozos=8, tam=.5, vel=.4, sube=.4, color="#8a7660", op=.45, semilla=82))
    # «el Ejército hizo un trato con Big MT»: el MISMO tanque-cerebro de la Sierra Madre, al norte
    BM = [CEN[0] + .02, round(CEN[1] - .09, 5)]
    c.append(dict(tipo="modelo", gltf=MF + "cerebro_think_tank.glb", u=BM[0], v=BM[1], escala=round(HV["escala"] * 7, 6), nivel=0,
                  giro=200, mancha=False, t0=tBig - .4, t1=tSig + 1.2, entra="sube", ancla="bigmt",
                  op=[[tBig - .4, 0], [tBig, 1], [tSig + .6, 1], [tSig + 1.0, 0]],
                  vuelve="Big MT, el mismo laboratorio que usó la Sierra Madre (T7): la voz lo repite a propósito"))
    c.append(dict(tipo="luz", u=BM[0], v=BM[1], dy=2.5, color=CIAN, dist=6, decae=1.4,
                  intensidad=[[tBig - .3, 0], [tBig + .3, 14], [tObr, 14], [tObr + .5, 30], [tSig + .4, 30], [tSig + 1.0, 0]]))
    # «campo de pruebas del control del clima»: cúpula de cielo falso sobre el pueblo
    c.append(dict(tipo="cielo_t8", u=CEN[0], v=CEN[1], t0=round(tCampo - .1, 3), dur=1.2, radio=7, alto=5, semilla=8,
                  t1=round(tObr - .2, 3), op=[[tCampo - .1, 1], [tCob + .4, 1], [tObr - .2, 0]], ancla="clima"))
    # «a los obreros que protestaban, los mandaban a Big MT»: fila de puntos de Hopeville al tanque-cerebro
    c.append(dict(tipo="exodo_cw", ruta=[CEN, [CEN[0] + .01, CEN[1] - .045], BM], t0=round(tObr - .2, 3), n=30, dur=round(tSig - tObr - 1.6, 2), viaje=2.6, tam=.8,
                  color="#ffd27a", dy=.4, op=[[tObr - .2, 1], [tSig + .6, 1], [tSig + 1.0, 0]], semilla=12))   # t0 (no t): bug 15-dic
    # ★ «un mensajero entregó un paquete en Hopeville»: la flecha del jugador camina desde el sureste hasta el cuartel
    INI = [round(HQ[0] + .07, 5), round(HQ[1] + .05, 5)]
    MED = [round(HQ[0] + .035, 5), round(HQ[1] + .03, 5)]
    c.append(dict(tipo="jugador_md1", ruta=[[tMens - .2, *INI], [tPaq, *MED], [tHope2 + .2, *HQ]], tam=1.4, color="#ffd27a", dy=.12,
                  op=[[tMens - .3, 0], [tMens, 1], [tMapa, 1], [g1, .6]], ancla="mensajero"))
    # «los misiles estallaron dentro de sus silos sellados»: el suelo se agrieta y se abre en cada silo
    for i, (u, v) in enumerate(SIL):
        te = tEst + .25 * i
        c.append(dict(tipo="agujero_nv", u=u, v=v, t_grietas=round(te - .5, 3), dur_grietas=.6, t0=round(te, 3), radio=1.1, largo=2.4, n=7,
                      semilla=30 + i, op=[[te - .5, 1], [tEse, 1], [tEse + .4, 0]], **({"ancla": "agujero"} if i == 1 else {})))
        c.append(dict(tipo="luz", u=u, v=v, dy=1.0, color="#ffb347", dist=5, decae=1.4, intensidad=[[te - .05, 0], [te + .1, 60], [te + .9, 0]]))
    c.append(dict(tipo="temblor_mc", t0=round(tTembl - .1, 3), dur=2.2, amp=.5, semilla=6,
                  vuelve="la voz cierra con el MISMO temblor del principio: ahora es el que borra el pueblo"))
    c.append(polvo(tTembl, 2.0, u=CEN[0], v=CEN[1], radio=.04, vida=2.2, n=120, trozos=12, tam=.9, vel=.6, sube=.8, color="#6a5a48",
                   op=.55, semilla=83))
    cam_ = [cam(g0, CEN[0], CEN[1] + .03, 30, 62, 6),
            cam(tSube - .1, CEN[0], CEN[1] + .01, 20, 54, 6),
            dict(cam(tLleno + .2, CEN[0], CEN[1], 10, 36, 18), sobre=.3),
            dict(cam(tSilos + .6, SC[0], SC[1], 19, 34, 14), sobre=.4),                  # los silos suben, todos en cuadro
            dict(cam(tTemb + .3, SC[0], SC[1], 17, 32, 8), sobre=.3),
            dict(cam(tBig + .3, CEN[0] + .01, CEN[1] - .03, 14, 44, 0), sobre=.2),       # mira al norte: Big MT
            cam(tBaja + .6, CEN[0], CEN[1] - .01, 18, 52, 0),
            cam(tClima + .3, CEN[0], CEN[1], 16, 44, -6),                                  # la cúpula
            cam(tObr + .5, CEN[0] + .01, CEN[1] - .045, 11, 44, -4),
            cam(tSuj + .2, BM[0] - .005, BM[1] + .02, 9, 42, 4),                              # los sujetos llegan al cerebro                        # la fila a Big MT
            cam(tSig, HQ[0] + .03, HQ[1] + .02, 16, 52, 6),
            cam(tPaq + .4, HQ[0] + .025, HQ[1] + .02, 12, 48, 10),                          # la flecha camina
            cam(tCod, HQ[0], HQ[1], 10, 44, 6),
            cam(tEst + .5, SC[0], SC[1], 21, 50, 0),                                        # los silos revientan
            cam(tBorr + .3, SC[0], SC[1], 23, 54, -4),
            cam(tEras - .3, HQ[0], HQ[1], 8, 44, 8),                                         # ese mensajero eras tú
            cam(tMapa, CEN[0], CEN[1], 22, 58, 4),
            cam(g1, CEN[0], CEN[1] + .02, 30, 62, 4)]
    hud = [dict(tipo="zona", t=g0, texto="HOPEVILLE · LA DIVISORIA"),
           dict(tipo="marcador", ancla="silo", t0=tSilos + .2, t1=tTemb - .2, titulo="SILOS NUCLEARES", color=ACIDO, lado="arriba"),
           dict(tipo="aviso", t0=tTemb, t1=tEj - .2, texto="EL SUELO TEMBLABA SEGUIDO", xy=(960, 190)),
           dict(tipo="marcador", ancla="bigmt", t0=tEj, t1=tHope - .1, titulo="EJÉRCITO × BIG MT", sub="UN TRATO", color=CIAN, lado="arriba"),
           dict(tipo="marcador", ancla="clima", t0=tCampo + .4, t1=tGente - .1, titulo="CONTROL DEL CLIMA", sub="CAMPO DE PRUEBAS", color=CIAN, lado="arriba"),
           dict(tipo="aviso", t0=tGente, t1=tObr - .2, texto="LA GENTE DE LA ZONA: COBAYAS", xy=(960, 190)),
           dict(tipo="marcador", ancla="bigmt", t0=tMand, t1=tSig - .2, titulo="OBREROS QUE PROTESTABAN", sub="SUJETOS DE PRUEBA", color=AMBAR, lado="arriba"),
           dict(tipo="marcador", ancla="mensajero", t0=tPaq - .1, t1=tCod - .2, titulo="UN MENSAJERO", sub="ENTREGA UN PAQUETE", color=AMBAR, lado="arriba"),
           dict(tipo="aviso", t0=tCod, t1=tMis - .1, texto="DENTRO: LOS CÓDIGOS DE LANZAMIENTO", xy=(960, 190)),
           dict(tipo="marcador", ancla="agujero", t0=tEst + .4, t1=tTembl - .2, titulo="ESTALLAN EN SUS SILOS", sub="SELLADOS", color=ROJO, lado="arriba"),
           dict(tipo="sello", t0=tBorr, t1=tEse - .2, l1="COMUNIDAD", l2="BORRADA", color=ROJO, xy=(1460, 300), giro=-6),
           dict(tipo="marcador", ancla="mensajero", t0=tEse, t1=tVuelta + .3, titulo="ESE MENSAJERO", sub="ERAS TÚ", color=AMBAR, lado="arriba")]
    toma("T8", g0, g1, c, cam_, hud=hud, sol=[60, 26, -20], ambientacion=True, fondo="#010603", focoRango=.14, near=.01,
         sobreSuelo=.06,
         desenfoque=[[g0, 14], [tSube - .3, 6], [tSube + .3, 4], [tLleno, 3], [tVuelta, 3], [tMapa, 6], [g1, 14]],
         estrella=["«un mensajero entregó un paquete en Hopeville» → la flecha del jugador del mapa camina hasta el cuartel, y en «ese mensajero eras tú» se marca: la interfaz es la prueba → principio 4",
                   "«los misiles estallaron dentro de sus silos sellados» → donde subieron los cohetes, el suelo se agrieta y se abre: el estado cambia en su sitio → principio 6"],
         anclas=anclas(pueblo=[*CEN, alto_dio(HV, 14200) + .6], silo=[*SIL[1], 1.6], bigmt=[*BM, 2.8], clima=[*CEN, 5.2],
                       mensajero=[*HQ, .9], agujero=[*SIL[1], .6]))


# ======================================================================== T9 · p18_1..p18_3 · Nipton (~37 s)
# «Todos ven las cruces y el pueblo quemado por la Legión. Casi nadie sabe que el pueblo lo vendieron. / El alcalde, Joseph B.
# Steyn, servía a los soldados de la RNC de noche, y a los Powder Gangers de día. Un tal señor Fox le ofreció ocho mil chapas por
# reunirlos a todos a la vez. El señor Fox era Vulpes Inculta. / Steyn tenía un escondite listo para huir hacia el oeste. La
# Legión lo sacó a rastras con todos los demás, y lo quemó vivo en la pila de neumáticos.»
# Mapa → «las cruces y el pueblo quemado»: brota Nipton (relieve REAL + sus 151 piezas, con las cruces donde el .esm las pone) y
# arden las CINCO pilas de neumáticos que el juego deja humeando → «lo vendieron» (sello) → «el alcalde»: el ayuntamiento se
# enciende → ★ «de noche … de día»: la luz del ayuntamiento pasa de azul RNC a ámbar Powder Ganger → «ocho mil chapas»: una pila
# de chapas sube contando hasta 8 000 → «reunirlos a todos a la vez»: los peones del pueblo se juntan → ★ «el señor Fox era Vulpes
# Inculta»: el alias se TACHA → «huir hacia el oeste»: la flecha sale y se corta → «la pila de neumáticos»: arde la de enfrente.
NP = DIO("nipton")


def _T9():
    k = ("p18_1", "p18_2", "p18_3")
    g0, g1 = F(k[0]) - M, E(k[2]) + .9 + M
    tCruces = W(k[0], "cruces")
    tPueblo = W(k[0], "pueblo")
    tQuem = W(k[0], "quemado")
    tNadie = W(k[0], "nadie")
    tVend = W(k[0], "vendieron")
    tAlc = W(k[1], "alcalde")
    tRnc = W(k[1], "rnc")
    tNoche = W(k[1], "noche")
    tPowder = W(k[1], "powder")
    tDia = W(k[1], "dia")
    tFox = W(k[1], "fox")
    tOcho = W(k[1], "ocho")
    tChap = W(k[1], "chapas")
    tReun = W(k[1], "reunirlos")
    tFox2 = W(k[1], "fox", 1)
    tVul = W(k[1], "vulpes")
    tEsc = W(k[2], "escondite")
    tHuir = W(k[2], "huir")
    tOeste = W(k[2], "oeste")
    tLeg = W(k[2], "legion")
    tRast = W(k[2], "rastras")
    tQuemo = W(k[2], "quemo")
    tNeum = W(k[2], "neumaticos")
    tVuelta, tMapa = E(k[2]) + .1, E(k[2]) + .9
    tSube = g0 - .5                                                # 15-dic noche (promesas): cruces y pueblo quemado YA en la entrada
    tLleno = tSube + 1.2
    tBaja = g0 + 13.4                                              # 3D grande ≤ 14 s (el pueblo ya está desde la entrada)
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja - .4, 1], [tBaja + .5, 0]]
    OPD = [[tSube - .05, 0], [tSube + .4, 1], [tBaja + .2, 1], [tBaja + .6, 0]]
    AY = uv_mj(-33136, -89928)                                     # ayuntamiento de Nipton
    YA = alto_dio(NP, 6920)
    # las cinco pilas de neumáticos que el juego deja humeando (fxtiresmoke del .esm)
    HUMO = [uv_mj(*p) for p in ((-31218, -95617), (-32524, -91563), (-33639, -91370), (-35022, -95148), (-35455, -94970))]
    PILA = uv_mj(-33614, -91363)                                   # la de enfrente del ayuntamiento (tirepile01 + fxtiresmoke)
    CRZ = uv_mj(-33449, -91847)                                    # una de las cruces con esqueleto
    c = [MAPA()]
    # «Todos ven las cruces»: las cruces REALES del .esm (nv_crucifix) en su sitio, a ras de cámara desde el 1.er cuadro (15-dic noche:
    # en la hoja del director eran «dos formas rojas chiquitas» → sin luz roja, cámara a ras, hasta que la voz deja las cruces)
    CRS = [(-33531, -94416, 4.72), (-33552, -92750, 4.65), (-32848, -92470, 1.80), (-33624, -94045, 4.76), (-33570, -92954, 4.89),
           (-32945, -93384, 1.48), (-33449, -91847, 5.76), (-32882, -94135, 1.65), (-33460, -91486, 6.01), (-32668, -91737, 1.03)]
    CRC = uv_mj(sum(p_[0] for p_ in CRS) / len(CRS), sum(p_[1] for p_ in CRS) / len(CRS))   # centro de las cruces (cámara)
    for i_, (x_, y_, r_) in enumerate(CRS):
        uv_ = uv_mj(x_, y_); t0_ = g0 - .6 + .04 * i_
        c.append(dict(tipo="modelo", gltf=MF + "cruz.glb", u=uv_[0], v=uv_[1], escala=round(NP["escala"] * 14, 6), nivel=0,
                      giro=round(-math.degrees(r_) % 360, 1), mancha=False, t0=round(t0_, 3), t1=round(tVend, 3), entra="sube",
                      op=[[t0_, 1], [tVend - .4, 1], [tVend, 0]], **({"ancla": "cruces0"} if i_ == 6 else {}),
                      ))
    c.append(dict(tipo="luz", u=CRZ[0], v=CRZ[1], dy=YA + .5, color="#ffd2a0", dist=2.0, decae=1.4,
                  intensidad=[[g0, 10], [tVend - .3, 10], [tVend, 0]]))
    c.append(capa_dio(NP, REL, OPD, [[tSube + .3, 0], [tLleno + .4, .85], [tBaja - .4, .85], [tBaja, 0]]))
    c.append(polvo(g0, .8, poligono=NP["pol"], n=70, trozos=10, tam=.25, vel=.25, sube=.3, color="#a98f74", op=.5, semilla=91))
    c.append(dict(tipo="modelo", gltf=MF + "nipton_pueblo_mate.glb", u=NP["uv"][0], v=NP["uv"][1], escala=NP["escala"], estiraY=NP["estiraY"],
                  nivel=0, giro=0, mancha=False, t0=tSube + .2, t1=tBaja + .7, entra="sube",
                  op=[[tSube + .2, 1], [tBaja - .3, 1], [tBaja + .3, 0]], ancla="pueblo"))
    # «el pueblo quemado por la Legión»: arden las pilas de neumáticos donde el juego las deja humeando
    c.append(dict(tipo="fuego", puntos=[[u, v, .22, 0] for u, v in HUMO], llamas=5, chispas=14, humo=5, luz=14, luzDist=1.0, semilla=33,
                  op=[[g0, .6], [g0 + .3, 1], [tBaja - .4, 1], [tBaja, 0]], ancla="humo",
                  vuelve="otro fuego que pide la voz: aquí son las pilas de neumáticos REALES que el juego deja ardiendo en Nipton"))
    c.append(dict(tipo="luz", u=CRZ[0], v=CRZ[1], dy=YA + .25, color=ROJO, dist=1.4, decae=1.5,
                  intensidad=[[g0, 4], [tCruces + .3, 6], [tNadie, 6], [tNadie + .4, 0]]))
    # «el pueblo quemado»: las ascuas de las pilas suben de golpe a su palabra
    c.append(polvo(tQuem - .1, 1.6, u=CRZ[0], v=CRZ[1], radio=.004, vida=1.4, n=70, trozos=0, tam=.06, vel=.3, sube=.9, color="#ff8a3a",
                   op=.85, semilla=94))
    # 15-dic noche: el pueblo se hunde en tBaja (3D ≤ 14 s) y el AYUNTAMIENTO del juego se queda de pie sobre el mapa para el
    # noche/día (×1,6 para que se lea)
    c.append(dict(tipo="modelo", gltf=MF + "nipton_ayuntamiento.glb", u=AY[0], v=AY[1], escala=round(NP["escala"] * 1.6, 7), nivel=0,
                  giro=0, mancha=False, t0=round(tBaja - .5, 3), t1=round(tFox, 3), entra="sube",
                  op=[[tBaja - .5, 0], [tBaja - .2, 1], [tFox - .4, 1], [tFox, 0]],
                  vuelve="el MISMO ayuntamiento del pueblo, que se queda de pie cuando el pueblo se hunde"))
    # el alcalde: su ayuntamiento, de NOCHE (azul RNC) y de DÍA (ámbar Powder Gangers)
    c.append(dict(tipo="luz", u=AY[0], v=AY[1], dy=YA + .4, color="#6a9bff", dist=2.2, decae=1.4,
                  intensidad=[[tAlc - .2, 0], [tAlc + .3, 3], [tRnc - .2, 3], [tNoche, 7], [tPowder - .2, 7], [tPowder + .1, 0]]))
    c.append(dict(tipo="luz", u=AY[0], v=AY[1], dy=YA + .6, color=AMBAR, dist=2.4, decae=1.4,
                  intensidad=[[tPowder - .2, 0], [tPowder + .2, 6], [tBaja - .3, 6], [tBaja, 0]]))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#0a0e1c", abajo="#2c3a5a",
                                               op=[[tSube + .3, 0], [tLleno, .7], [tNoche, .9], [tPowder - .2, .9], [tPowder + .3, 0]]),
                  niebla=dict(color="#2a2a30", densidad=[[tSube + .2, 0], [tLleno, .03], [tBaja, .03], [tBaja + .6, 0]])))
    # ★ «ocho mil chapas»: la pila de chapas sube contando junto al ayuntamiento (mapa plano)
    MON = [round(AY[0] + .012, 5), round(AY[1] - .004, 5)]
    c.append(dict(tipo="monedas_dlg", u=MON[0], v=MON[1], dy=0, n=26, valorMax=8000, umbral=8000,
                  cuenta=[[tOcho - .1, 0], [tChap + .3, 8000]], radio=.16, grosor=.032, t0=round(tFox - .2, 3), t1=round(tFox2, 3),
                  op=[[tFox - .2, 0], [tFox, 1], [tFox2 - .3, 1], [tFox2, 0]], ancla="chapas"))
    # «reunirlos a todos a la vez» / «lo sacó a rastras con todos los demás»: los vecinos se juntan frente al ayuntamiento
    c.append(dict(tipo="peones", ruta=[[round(AY[0] - .014, 5), round(AY[1] + .012, 5)], [AY[0], round(AY[1] + .003, 5)]], n=6, sep=.35,
                  alto=.6, color="#8a7a6a", oro="#c0a878", t0=round(tReun - .2, 3), marcha=[[tReun - .2, 0], [tVul, 1], [tRast, 1], [tQuemo, 1.6]],
                  lider=0, op=[[tReun - .3, 0], [tReun, 1], [tRast - .6, 1], [tRast - .1, 0]], ancla="vecinos",      # a «rastras» ya actúan las figuras del juego
                  vuelve="los vecinos del pueblo (no la tropa de T4): Fox paga por juntarlos a todos"))
    # «huir hacia el oeste»: la flecha sale del ayuntamiento al oeste… y se corta cuando llega la Legión
    c.append(flecha(AY, [round(AY[0] - .03, 5), round(AY[1] - .002, 5)], tHuir - .2, AMBAR, dur=1.1, ancho=.18, arco=.35,
                    op=[[tHuir - .2, 1], [tLeg - .1, 1], [tLeg + .2, 0]],
                    vuelve="la huida que no fue: la misma flecha de ruta, pero se corta a medio camino"))
    # 15-dic noche (promesas: eran PEONES): «La Legión lo sacó a rastras … y lo quemó vivo en la pila de neumáticos» →
    # las 4 pilas REALES de enfrente del ayuntamiento (refs del .esm, ×6 para que se lean) suben antes de «quemó»; dos legionarios
    # sacan a Steyn (traje del juego) de su ayuntamiento y lo llevan A RASTRAS hasta la pila (va inclinado de espaldas); arde.
    EXP = round(NP["escala"] * 13, 7)                               # hoja 15-dic: a ×6 la gente medía la mitad que un peón
    PILAS = [("neumaticos", -33631.8, -91268.1, 1.8214), ("neumaticos", -33595.4, -91457.0, 4.2714),
             ("neumaticos_2", -33781.9, -91535.5, 1.9914), ("neumaticos_2", -33770.6, -91337.2, .4882)]
    for i_, (gl, x_, y_, r_) in enumerate(PILAS):
        uv_ = uv_mj(x_, y_); t0_ = tRast - .4 + .12 * i_
        c.append(dict(tipo="modelo", gltf=MF + gl + ".glb", u=uv_[0], v=uv_[1], escala=EXP, nivel=0, giro=round(-math.degrees(r_) % 360, 1),
                      mancha=False, t0=round(t0_, 3), t1=round(tMapa, 3), entra="sube", op=[[t0_, 1], [tVuelta + .3, 1], [tMapa, 0]],
                      **({"ancla": "pila"} if i_ == 0 else {})))
    PUERTA = uv_mj(-33136, -90948)                                 # la puerta sur del ayuntamiento (ref del .esm)
    LLEGA = uv_mj(-33640, -91250)                                  # al pie de la pila
    def ruta_(du, dv, t_a, t_b):
        return [[round(t_a, 3), round(PUERTA[0] + du, 5), round(PUERTA[1] + dv, 5)], [round(t_b, 3), round(LLEGA[0] + du, 5), round(LLEGA[1] + dv, 5)]]
    tLlega = tQuemo - .35
    tSeVan = tNeum + .9                                             # los legionarios se apartan del fuego y se desvanecen
    for i_, (du, dv) in enumerate(((.0012, -.0004), (.0012, .0006))):
        c.append(dict(tipo="modelo", gltf=MF + "legionario.glb", u=PUERTA[0] + du, v=PUERTA[1] + dv, escala=EXP, nivel=0, mancha=False,
                      camina=ruta_(du, dv, tRast - .2, tLlega) + [[round(tSeVan, 3), round(LLEGA[0] + du + .0016, 5), round(LLEGA[1] + dv * 3, 5)]],
                      frente=180, t0=round(tLeg - .3, 3), t1=round(tSeVan + .1, 3), entra="sube",
                      op=[[tLeg - .3, 0], [tLeg, 1], [tSeVan - .4, 1], [tSeVan, 0]], **({"ancla": "legion"} if i_ == 0 else {})))
    c.append(dict(tipo="modelo", gltf=MF + "civil_traje.glb", u=PUERTA[0], v=PUERTA[1], escala=EXP, nivel=0, mancha=False,
                  camina=ruta_(0, .0001, tRast - .2, tLlega), frente=180, tumba=[[tRast - .3, 0], [tRast + .1, -62], [tLlega, -62], [tLlega + .4, -88]],
                  dy=[[tRast + .1, 0], [tLlega, 0], [tLlega + .4, .03]], t0=round(tLeg - .3, 3), t1=round(tQuemo + 1.7, 3), entra="sube",
                  op=[[tLeg - .3, 0], [tLeg, 1], [tQuemo + 1.0, 1], [tQuemo + 1.6, 0]], ancla="steyn"))       # lo consume el fuego
    c.append(dict(tipo="fuego", puntos=[[uv_mj(x_, y_)[0], uv_mj(x_, y_)[1], .02, 0] for _, x_, y_, _r in PILAS], llamas=7, chispas=24, humo=8,
                  luz=18, luzDist=1.2, semilla=35, op=[[tQuemo - .2, 0], [tQuemo + .2, 1], [tVuelta + .3, 1], [tMapa, 0]],
                  vuelve="la pila donde quemaron a Steyn: el MISMO fuego de neumáticos del pueblo, ahora a su palabra"))
    # «lo quemó vivo en la pila de neumáticos»: arde la pila de enfrente del ayuntamiento
    c.append(dict(tipo="luz", u=PILA[0], v=PILA[1], dy=.6, color="#ff6a1a", dist=2.2, decae=1.4,
                  intensidad=[[tQuemo - .2, 0], [tQuemo + .2, 24], [tVuelta, 24], [tMapa, 0]]))
    c.append(polvo(tQuemo, 3.0, u=PILA[0], v=PILA[1], radio=.003, vida=2.6, n=80, trozos=4, tam=.5, vel=.3, sube=1.4, color="#2a2420",
                   op=.6, semilla=92))
    cam_ = [dict(cam(g0, CRZ[0], CRZ[1], 2.0, 26, 22), sobre=.06),                    # las cruces y el pueblo humeando, a ras, desde el 1.er cuadro
            dict(cam(tPueblo, CRZ[0], round(CRZ[1] + .002, 5), 2.6, 28, 10), sobre=.06),
            dict(cam(tNadie - .2, CRZ[0], CRZ[1], 1.6, 22, 24), sobre=.05),                   # las cruces y el humo, a ras
            dict(cam(tVend, NP["uv"][0], NP["uv"][1], 2.6, 30, 6), sobre=.05),
            dict(cam(tAlc + .2, AY[0], AY[1], 1.4, 24, -14), sobre=.06),                      # el ayuntamiento
            cam(tNoche, AY[0], AY[1], 2.2, 50, -24),                                          # el ayuntamiento ya sobre el mapa
            cam(tDia, AY[0], AY[1], 2.4, 52, -4),
            cam(tChap + .2, MON[0] - .004, MON[1], 3.0, 44, 6),                               # las chapas
            cam(tReun + .4, AY[0] - .005, AY[1] + .006, 2.8, 44, 0),                          # se juntan
            cam(tVul + .2, AY[0], AY[1], 3.4, 48, -4),
            cam(tHuir + .3, AY[0] - .014, AY[1], 3.8, 46, 4),                                 # la huida al oeste
            cam(tRast + .2, round((PUERTA[0] + LLEGA[0]) / 2, 5), round((PUERTA[1] + LLEGA[1]) / 2, 5), 2.6, 48, -8),   # a rastras
            cam(tQuemo - .5, LLEGA[0], LLEGA[1], 1.8, 48, 6),                                  # la pila de neumáticos, antes de «quemó»
            cam(tNeum + .3, LLEGA[0], LLEGA[1], 1.6, 46, 14),
            cam(tMapa, NP["uv"][0], NP["uv"][1], 7, 56, 0),
            cam(g1, NP["uv"][0], NP["uv"][1] - .01, 12, 62, -4)]
    hud = [dict(tipo="zona", t=g0, texto="NIPTON"),
           dict(tipo="marcador", ancla="cruces", t0=g0 + .15, t1=tQuem - .1, titulo="LAS CRUCES", sub="NIPTON", color=ROJO, lado="arriba"),
           dict(tipo="marcador", ancla="humo", t0=tQuem + .05, t1=tNadie - .2, titulo="PUEBLO QUEMADO", sub="POR LA LEGIÓN", color=ROJO, lado="arriba"),
           dict(tipo="sello", t0=tVend, t1=tAlc - .1, l1="VENDIDO", l2="POR SU ALCALDE", color=AMBAR, xy=(1460, 300), giro=-6),
           dict(tipo="marcador", ancla="pueblo", t0=tAlc + .2, t1=tRnc - .2, titulo="JOSEPH B. STEYN", sub="ALCALDE", color=AMBAR, lado="arriba"),
           dict(tipo="aviso", t0=tRnc - .1, t1=tPowder - .2, texto="DE NOCHE: SOLDADOS DE LA RNC", xy=(960, 190)),
           dict(tipo="aviso", t0=tPowder - .1, t1=tFox - .2, texto="DE DÍA: POWDER GANGERS", xy=(960, 190)),
           dict(tipo="marcador", ancla="chapas", t0=tChap + .4, t1=tReun - .1, titulo="8 000 CHAPAS", color=AMBAR, lado="arriba"),
           dict(tipo="marcador", ancla="vecinos", t0=tReun + .2, t1=tFox2 - .2, titulo="TODOS A LA VEZ", color=AMBAR, lado="arriba"),
           dict(tipo="tachon", t0=tFox2 - .3, t1=tEsc - .2, falso="SEÑOR FOX", sub="EL COMPRADOR", real="VULPES INCULTA",
                tacha=tVul - .1, color=ROJO, xy=(960, 260)),
           dict(tipo="aviso", t0=tEsc, t1=tLeg - .2, texto="UN ESCONDITE PARA HUIR AL OESTE", xy=(960, 190)),
           dict(tipo="marcador", ancla="steyn", t0=tRast - .2, t1=tQuemo - .6, titulo="STEYN", sub="A RASTRAS", color=ROJO, lado="arriba"),
           dict(tipo="marcador", ancla="pila", t0=tQuemo - .5, t1=tNeum - .25, titulo="LA PILA DE NEUMÁTICOS", color=ROJO, lado="arriba"),
           dict(tipo="sello", t0=tNeum - .2, t1=tVuelta + .3, l1="QUEMADO VIVO", l2="EN LA PILA DE NEUMÁTICOS", color=ROJO, xy=(1460, 300), giro=-6)]
    toma("T9", g0, g1, c, cam_, hud=hud, sol=[-40, 18, 40], ambientacion=True, fondo="#010603", focoRango=.14, near=.005,
         sobreSuelo=.03,
         desenfoque=[[g0, 6], [g0 + .3, 3], [tVuelta, 3], [tMapa, 6], [g1, 14]],   # 15-dic noche: legible desde la 1.ª palabra
         estrella=["«servía a los soldados de la RNC de noche, y a los Powder Gangers de día» → el ayuntamiento cambia de luz en su sitio: azul RNC → ámbar Powder Ganger → principio 6",
                   "«El señor Fox era Vulpes Inculta» → el alias se TACHA en rojo y debajo se escribe el nombre real → principio 7"],
         anclas=anclas(pueblo=[*AY, .1], humo=[*CRZ, .2], cruces=[*CRZ, .25],   # 15-dic: alturas medidas (_alturas.py)
                       chapas=[*MON, .5], vecinos=[AY[0] - .004, AY[1] + .006, .5],
                       pila=[*uv_mj(-33631.8, -91268.1), .45], steyn=[*uv_mj(-33400, -91100), .5]))


# ======================================================================== T10 · p17_1..p17_4 · Fortification Hill (~31 s)
# «Tras perderlo en la primera batalla de la presa Hoover, la Legión volvió y levantó una fortaleza de chapa, con campos de
# tiendas rojas. / Solo se llega en la balsa de Cottonwood Cove. / En el centro del campamento hay una arena: un foso de chatarra
# donde esclavos y soldados capturados de la RNC pelean a muerte, para divertir a los legionarios. / Y entre las tiendas hay un
# soldado de la RNC crucificado.»
# Mapa → «presa Hoover»: destello y sello DERROTA en la presa → «volvió»: el PENDÓN de la Legión cae del cielo y se clava en la
# colina → «fortaleza de chapa»: brota la colina (relieve REAL + el Fuerte del .esm) y ★ su cerco de estacas con antorchas sube
# alrededor → «tiendas rojas»: se encienden rojas → «la balsa»: la barca del juego en SU embarcadero → «una arena»: el foso de
# los esclavos del .esm late; la ficha V.A.T.S. de la pelea → «crucificado»: la cruz del juego sube donde el .esm la clava.
FH_ = DIO("fortification")


def _T10():
    k = ("p17_1", "p17_2", "p17_3", "p17_4")
    g0, g1 = F(k[0]) - M, E(k[3]) + .9 + M
    tPresa = W(k[0], "presa")
    tLeg = W(k[0], "legion")
    tVolv = W(k[0], "volvio")
    tFort = W(k[0], "fortaleza")
    tChapa = W(k[0], "chapa")
    tTiend = W(k[0], "tiendas")
    tRojas = W(k[0], "rojas")
    tBalsa = W(k[1], "balsa")
    tCove = W(k[1], "cove")
    tCentro = W(k[2], "centro")
    tArena = W(k[2], "arena")
    tFoso = W(k[2], "foso")
    tEscl = W(k[2], "esclavos")
    tPel = W(k[2], "pelean")
    tMuerte = W(k[2], "muerte")
    tDiv = W(k[2], "divertir")
    tTiend2 = W(k[3], "tiendas")
    tSold = W(k[3], "soldado")
    tCruz = W(k[3], "crucificado")
    tVuelta, tMapa = E(k[3]) + .1, E(k[3]) + .9
    tSube = tFort - 1.6                                             # 15-dic noche (promesas): el Fuerte YA en pie al decir «fortaleza de chapa»
    tLleno = tSube + 1.2
    tBaja = min(tEscl + .9, tSube + 13.8)                           # 3D grande ≤ 14 s
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja - .4, 1], [tBaja + .5, 0]]
    OPD = [[tSube - .05, 0], [tSube + .4, 1], [tBaja + .2, 1], [tBaja + .6, 0]]
    CEN = FH_["uv"]
    PRESA = uv_mj(74712, 24848)
    TIEN = uv_mj(91600, 47704)                                      # las tiendas (cl_tent* del .esm)
    FOSO = uv_mj(90184, 45748)                                      # nvslavepit01: el foso de los esclavos
    BARCA = uv_mj(79126, 55040)                                     # boat01a: la barca del embarcadero
    CRUZ = uv_mj(89298, 44221)                                      # nv_crucifixfurniture
    YF = alto_dio(FH_, 7604)
    c = [MAPA()]
    # «la primera batalla de la presa Hoover»: destello rojo en la presa
    c.append(dict(tipo="luz", u=PRESA[0], v=PRESA[1], dy=1.5, color=ROJO, dist=8, decae=1.3,
                  intensidad=[[tPresa - .1, 0], [tPresa + .2, 40], [tLeg, 10], [tVolv + .2, 0]]))
    # «la Legión volvió»: el pendón de la Legión cae del cielo y se clava en la colina
    c.append(dict(tipo="pendon", u=round(CEN[0] - .004, 5), v=round(CEN[1] + .006, 5), alto=2.6, t0=round(tVolv - .3, 3), cae=.45,
                  t1=round(tFort - .65, 3), giro=200, inclina=5, color="#8a1a14", orla="#c9a24a", emblema="montana", emblemaColor="#f0d080",
                  brilloColor="#ffcf6a", intensidad=[[tVolv, 0], [tVolv + .4, 1], [tSube + .6, .4]], ancla="pendon"))
    c.append(capa_dio(FH_, REL, OPD, [[tSube + .3, 0], [tLleno + .4, .85], [tBaja - .4, .85], [tBaja, 0]]))
    c.append(polvo(tSube + .1, 1.1, poligono=FH_["pol"], n=80, trozos=10, tam=.3, vel=.3, sube=.4, color="#a98f74", op=.5, semilla=101))
    c.append(dict(tipo="modelo", gltf=MF + "fortification_pueblo.glb", u=CEN[0], v=CEN[1], escala=FH_["escala"], estiraY=FH_["estiraY"],
                  nivel=0, giro=0, mancha=False, t0=tSube + .2, t1=tBaja + .7, entra="sube",
                  op=[[tSube + .2, 1], [tBaja - .3, 1], [tBaja + .3, 0]], ancla="fuerte"))
    # ★ «una fortaleza de chapa»: su cerco de estacas BROTA alrededor y enciende antorchas
    c.append(dict(tipo="empalizada", ruta=ovalo([CEN[0] + .003, CEN[1] + .001], .011, .009, 46, 0), paso=.07, alto=.32, grosor=.035,
                  t0=round(tFort - .9, 3), dur=1.4, centro=CEN, inclina=10, fuego=round(tChapa + 1.0, 3), cadaFuego=6, color="#6f6458",
                  punta="#a89a88", semilla=7, op=[[tFort - .9, 1], [tBaja - .3, 1], [tBaja, 0]], ancla="cerco"))
    # «campos de tiendas rojas»
    for du, dv in ((0, 0), (-.003, .002), (.003, -.001)):
        c.append(dict(tipo="luz", u=round(TIEN[0] + du, 5), v=round(TIEN[1] + dv, 5), dy=YF + .2, color="#ff3a22", dist=1.2, decae=1.5,
                      intensidad=[[tTiend - .1, 0], [tRojas, 9], [tBaja - .4, 9], [tBaja, 0]]))
    # «solo se llega en la balsa de Cottonwood Cove»: la barca del juego, en SU embarcadero
    c.append(dict(tipo="modelo", gltf=MF + "balsa.glb", u=BARCA[0], v=BARCA[1], escala=round(FH_["escala"] * 3, 6), nivel=0, giro=0, mancha=False,
                  t0=tBalsa - .3, t1=tCentro, entra="sube", op=[[tBalsa - .3, 0], [tBalsa, 1], [tCentro - .4, 1], [tCentro, 0]], ancla="barca"))
    c.append(dict(tipo="luz", u=BARCA[0], v=BARCA[1], dy=.4, color=CIAN, dist=1.6, decae=1.5,
                  intensidad=[[tBalsa - .2, 0], [tBalsa + .3, 10], [tCentro - .3, 10], [tCentro, 0]]))
    # «una arena: un foso de chatarra»: el foso late rojo; «pelean a muerte»: golpes de polvo
    c.append(dict(tipo="luz", u=FOSO[0], v=FOSO[1], dy=YF + .15, color=ROJO, dist=.9, decae=1.6,
                  intensidad=[[tCentro - .2, 0], [tCentro + .3, 10], [tPel, 6], [tPel + .2, 14], [tMuerte, 6], [tMuerte + .2, 16], [tTiend2, 0]]))
    for i, tg in enumerate((tFoso, tPel, tMuerte)):
        c.append(polvo(tg, .9, u=FOSO[0], v=FOSO[1], radio=.0015, vida=.9, n=40, trozos=0, tam=.08, vel=.25, sube=.15, color="#8a7660",
                       op=.6, semilla=102 + i, dy=YF if tg < tBaja else .02))
    # 15-dic noche (promesas: «pelean a muerte» era un punto rojo): en el foso, un ESCLAVO y un SOLDADO DE LA RNC capturado
    # (figuras del juego, ×6) se acometen a cada golpe; en «muerte» el soldado cae de espaldas
    EXF = round(FH_["escala"] * 14, 7)                             # hoja 15-dic: a ×6 eran motas
    A1 = [round(FOSO[0] - .0009, 5), round(FOSO[1], 5)]; A2 = [round(FOSO[0] + .0009, 5), round(FOSO[1], 5)]
    def embiste(a, b, tg):      # da un paso hacia el otro y vuelve
        m = [round(a[0] + (b[0] - a[0]) * .35, 5), round(a[1] + (b[1] - a[1]) * .35, 5)]
        return [[round(tg - .25, 3), *a], [round(tg, 3), *m], [round(tg + .35, 3), *a]]
    _g = [round(tArena + .2 + i_ * (tMuerte - .3 - tArena - .2) / 6, 3) for i_ in range(7)]     # se acometen por turnos hasta «muerte»
    golpes1, golpes2 = _g[0::2], _g[1::2]
    cam1 = [[round(tArena - .4, 3), *A1]] + [q for tg in golpes1 for q in embiste(A1, A2, tg)]
    cam2 = [[round(tArena - .4, 3), *A2]] + [q for tg in golpes2 for q in embiste(A2, A1, tg)]
    cam1.sort(); cam2.sort()
    c.append(dict(tipo="modelo", gltf=MF + "esclavo.glb", u=A1[0], v=A1[1], escala=EXF, nivel=0, mancha=False, camina=cam1, frente=180,
                  tumba=[[tArena - .4, 0]] + [q for tg in golpes1 for q in ([round(tg, 3), 14], [round(tg + .35, 3), 0])],
                  t0=round(tArena - .4, 3), t1=round(tDiv + .6, 3), entra="sube", op=[[tArena - .4, 0], [tArena - .1, 1], [tDiv + .2, 1], [tDiv + .6, 0]],
                  ancla="luchador"))
    c.append(dict(tipo="modelo", gltf=MF + "soldado_rnc.glb", u=A2[0], v=A2[1], escala=EXF, nivel=0, mancha=False, camina=cam2, frente=180,
                  tumba=[[tArena - .4, 0]] + [q for tg in golpes2 for q in ([round(tg, 3), 14], [round(tg + .35, 3), 0])] + [[tMuerte - .1, -10], [tMuerte + .35, -88]],
                  dy=[[tMuerte, 0], [tMuerte + .35, .01]],
                  t0=round(tArena - .4, 3), t1=round(tDiv + .6, 3), entra="sube", op=[[tArena - .4, 0], [tArena - .1, 1], [tDiv + .2, 1], [tDiv + .6, 0]]))
    # «pelean a muerte»: ya en el mapa plano, la sangre se derrama en el foso a cada golpe (el estado cambia en su sitio)
    c.append(dict(tipo="charcos_sangre_er1", t0=round(tPel - .1, 3), r=.22, dy=.02, late=1.4, semilla=21, ancla="sangre",
                  manchas=[dict(u=FOSO[0], v=FOSO[1], t=round(tPel, 3), r=.18),
                           dict(u=round(FOSO[0] + .0012, 5), v=round(FOSO[1] - .0008, 5), t=round(tMuerte, 3), r=.24),
                           dict(u=round(FOSO[0] - .001, 5), v=round(FOSO[1] + .0009, 5), t=round(tDiv, 3), r=.2)],
                  op=[[tPel - .1, 1], [tTiend2, 1], [tTiend2 + .4, 0]],
                  vuelve="no es Elden Ring: es la sangre del foso de Fortification Hill (pelean a muerte), solo se reusa la mancha"))
    # «un soldado de la RNC crucificado»: la cruz del juego sube donde el .esm la clava (mapa plano)
    c.append(dict(tipo="modelo", gltf=MF + "cruz.glb", u=CRUZ[0], v=CRUZ[1], escala=round(FH_["escala"] * 12, 6), nivel=0, giro=20,
                  mancha=False, t0=tSold - 1.1, t1=tMapa + .1, entra="sube", op=[[tSold - 1.1, 0], [tSold - .8, 1], [tVuelta + .3, 1], [tMapa, 0]],
                  ancla="cruz", vuelve="la cruz del soldado de la RNC en Fortification Hill (las de T9 son las de Nipton): otra cruz real del .esm"))
    # 15-dic noche (promesas: «cruz vacía que parece poste»): el soldado de la RNC (figura del juego) EN la cruz, brazos en el travesaño
    c.append(dict(tipo="modelo", gltf=MF + "soldado_rnc.glb", u=CRUZ[0], v=CRUZ[1], escala=round(FH_["escala"] * 12, 6), nivel=0, giro=20,
                  dy=round(FH_["escala"] * 12 * 195, 5), mancha=False, t0=tSold - 1.1, t1=tMapa + .1, entra="sube",
                  op=[[tSold - 1.1, 0], [tSold - .8, 1], [tVuelta + .3, 1], [tMapa, 0]], ancla="crucificado",
                  vuelve="el MISMO soldado de la RNC de la arena: ahora, el que crucificaron entre las tiendas"))
    c.append(dict(tipo="luz", u=CRUZ[0], v=round(CRUZ[1] + .004, 5), dy=1.6, color="#ffc890", dist=4.0, decae=1.2,
                  intensidad=[[tSold - 1.1, 0], [tSold - .6, 26], [tVuelta, 26], [tMapa, 0]]))       # hoja 15-dic: salía en silueta
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#160a08", abajo="#7a3a24", op=[[tSube + .3, 0], [tLleno, .8], [tBaja, .8], [tBaja + .6, 0]]),
                  niebla=dict(color="#3a2420", densidad=[[tSube + .2, 0], [tLleno, .03], [tBaja, .03], [tBaja + .6, 0]])))
    cam_ = [cam(g0, PRESA[0], PRESA[1], 16, 58, 10),
            cam(tPresa + .4, PRESA[0], PRESA[1], 11, 52, 10),                                # la presa
            cam(tSube - .1, CEN[0], CEN[1], 6, 50, 4),                                        # el pendón clavado y el Fuerte que brota
            dict(cam(tFort - .5, CEN[0], CEN[1], 4.6, 42, 10), sobre=.05),                      # el Fuerte entero: cerco de chapa y tiendas
            dict(cam(tChapa + .6, CEN[0], CEN[1], 2.8, 26, 26), sobre=.06),                  # el cerco a ras
            dict(cam(tRojas, TIEN[0], TIEN[1], 2.0, 28, 34), sobre=.06),                      # las tiendas rojas
            dict(cam(tBalsa + .2, (BARCA[0] + CEN[0]) / 2, (BARCA[1] + CEN[1]) / 2, 6.5, 42, 10), sobre=.06),   # la barca
            dict(cam(tCentro + .1, FOSO[0], FOSO[1], 1.8, 34, -10), sobre=.06),               # la arena, antes de su palabra
            dict(cam(tFoso, FOSO[0], FOSO[1], 1.3, 30, -16), sobre=.06),                      # el foso
            cam(tBaja + .6, FOSO[0], FOSO[1], 1.6, 48, -4),                                    # la pelea, de cerca
            cam(tMuerte + .5, FOSO[0], FOSO[1], 1.5, 50, 4),
            cam(tDiv, CEN[0], CEN[1], 4.5, 50, 0),
            dict(cam(min(tTiend2, tSold - 1.3), CRUZ[0], CRUZ[1], 3.6, 40, 8), y=1.0),     # mira a la altura del crucificado
            dict(cam(tSold, CRUZ[0], CRUZ[1], 3.6, 40, 14), y=1.0),                        # el crucificado, antes de «soldado»
            cam(tMapa, CEN[0], CEN[1], 8, 56, 4),
            cam(g1, CEN[0], CEN[1], 14, 62, 4)]
    hud = [dict(tipo="zona", t=g0, texto="FORTIFICATION HILL"),
           dict(tipo="sello", t0=tPresa + .1, t1=tVolv - .2, l1="DERROTA", l2="1.ª BATALLA DE LA PRESA HOOVER", color=ROJO, xy=(1460, 300), giro=-6),
           dict(tipo="marcador", ancla="pendon", t0=tVolv + .3, t1=tSube + .4, titulo="LA LEGIÓN VUELVE", color=ROJO, lado="arriba"),
           dict(tipo="marcador", ancla="cerco", t0=tFort - .4, t1=tTiend - .1, titulo="FORTIFICATION HILL", sub="FORTALEZA DE CHAPA", color=AMBAR, lado="arriba"),
           dict(tipo="aviso", t0=tTiend, t1=tBalsa - .3, texto="CAMPOS DE TIENDAS ROJAS", xy=(960, 190)),
           dict(tipo="marcador", ancla="barca", t0=tBalsa + .1, t1=tCentro - .2, titulo="LA ÚNICA ENTRADA", sub="BALSA DE COTTONWOOD COVE", color=CIAN, lado="arriba"),
           dict(tipo="marcador", ancla="foso", t0=tArena - .5, t1=tEscl - .2, titulo="LA ARENA", sub="FOSO DE CHATARRA", color=ROJO, lado="arriba"),
           dict(tipo="ficha_vats", ancla="foso", t0=tEscl - .1, t1=tDiv + .8, titulo="PELEA A MUERTE",
                datos=[(tEscl, "ESCLAVOS", 1, 1), (tPel - .6, "SOLDADOS RNC CAPTURADOS", 1, 1)], golpe=tMuerte),
           dict(tipo="aviso", t0=tDiv - .1, t1=tTiend2 - .2, texto="PARA DIVERTIR A LOS LEGIONARIOS", xy=(960, 190)),
           dict(tipo="marcador", ancla="cruz", t0=tSold - .3, t1=tVuelta + .3, titulo="SOLDADO DE LA RNC", sub="CRUCIFICADO", color=ROJO, lado="arriba")]
    toma("T10", g0, g1, c, cam_, hud=hud, sol=[50, 24, -10], ambientacion=True, fondo="#010603", focoRango=.14, near=.005,
         sobreSuelo=.03,
         desenfoque=[[g0, 14], [tSube - .3, 6], [tSube + .3, 4], [tLleno, 3], [tVuelta, 3], [tMapa, 6], [g1, 14]],
         estrella=["«la Legión volvió y levantó una fortaleza de chapa» → el pendón de la Legión cae y se clava, y de la colina BROTA el cerco de estacas con sus antorchas → principio 5",
                   "«un soldado de la RNC crucificado» → la cruz del juego sube donde el .esm la clava, entre las tiendas → principio 1"],
         anclas=anclas(pendon=[CEN[0] - .004, CEN[1] + .006, 2.6], cerco=[CEN[0], CEN[1] - .009, .2], barca=[*BARCA, .2],   # 15-dic: alturas medidas (_alturas.py)
                       foso=[*FOSO, .03], cruz=[*CRUZ, 1.6]))


# ======================================================================== T11 · p16_1..p16_3 · la cámara acorazada del Sierra Madre (~38 s)
# «Frederick Sinclair construyó una villa, un casino y, en el sótano, una cámara acorazada casi imposible de abrir. Era su
# refugio para sobrevivir al fin del mundo con la mujer que amaba, la cantante Vera Keyes. / Pero Vera planeaba robarle su
# fortuna con Dean Domino, y Sinclair lo descubrió. / Hizo que el ascensor de la cámara solo pudiera bajar, y reprogramó los
# hologramas para que nunca llegara ningún rescate. Después Vera le confesó todo, y él quiso deshacerlo. Ya era tarde.»
# FORMA NUEVA (ni la villa del gancho ni la jaula de T7): mapa de Dead Money → «villa»: brota la villa → «casino»: el casino del
# juego se enciende → «cámara acorazada»: delante del casino SUBE la puerta blindada y no se abre → la villa se hunde → ★ «su
# refugio»: el papel se abre en un POZO con escalera en espiral bajo el casino → «fin del mundo»: el hongo nuclear se alza
# LEJOS, en el borde del mapa → ★ «Vera … con Dean Domino»: el hilo rojo de expediente une a Vera, a Dean y la fortuna →
# «solo pudiera bajar / hologramas»: la terminal de seguridad del casino → «ningún rescate»: los puntitos de los que vienen a
# rescatar se quedan todos fuera con una X → «ya era tarde».
def _T11():
    k = ("p16_1", "p16_2", "p16_3")
    g0, g1 = F(k[0]) - M, E(k[2]) + .9 + M
    tVilla = W(k[0], "villa")
    tCasino = W(k[0], "casino")
    tSot = W(k[0], "sotano")
    tCam = W(k[0], "camara")
    tImp = W(k[0], "imposible")
    tAbrir = W(k[0], "abrir")
    tRef = W(k[0], "refugio")
    tFin = W(k[0], "fin")
    tMujer = W(k[0], "mujer")
    tVera = W(k[0], "vera")
    tVera2 = W(k[1], "vera")
    tRob = W(k[1], "robarle")
    tFortu = W(k[1], "fortuna")
    tDean = W(k[1], "dean")
    tDesc = W(k[1], "descubrio")
    tAsc = W(k[2], "ascensor")
    tBajar = W(k[2], "bajar")
    tHolo = W(k[2], "hologramas")
    tNunca = W(k[2], "nunca")
    tResc = W(k[2], "rescate")
    tConf = W(k[2], "confeso")
    tDesh = W(k[2], "deshacerlo")
    tTarde = W(k[2], "tarde")
    tVuelta, tMapa = E(k[2]) + .1, E(k[2]) + .9
    tTerm = W("p16_4", "terminal")                                  # «En su terminal dejó escrito» (la toma acaba 1 s después)
    tSube = g0 - .5                                                 # 15-dic noche (promesas): el casino de Sinclair YA en pie en su 1.ª palabra
    tLleno = tSube + 1.2
    tBaja = tRef - .3                                               # 3D grande ≈ 8 s
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja - .4, 1], [tBaja + .5, 0]]
    OPD = [[tSube - .05, 0], [tSube + .4, 1], [tBaja + .2, 1], [tBaja + .6, 0]]
    PUESTA = [round(340.83 / 1024, 5), round(510.29 / 1024, 5)]     # la Puesta del Sol (donde está Dean Domino; wiki Map:FNVDM)
    ENTR = [CASINO[0], round(CASINO[1] + .03, 5)]                   # delante del casino (al sur, hacia la villa)
    Y0 = alto_sm(1000)
    c = [MAPA(textura=PIP_SM)]
    c.append(dict(tipo="diorama", caja=SM["caja"], textura=PIP_SM, altura=f"{R}/atlas/diorama/sierra_alt.png",
                  pintura=f"{R}/atlas/diorama/sierra_pin.png", aguaMapa=f"{R}/atlas/diorama/sierra_agua.png", poligono=SM_POL,
                  alto=SM["alto"], zocalo=SM["zocalo"], exagera=1.0, suavizar=.8, borde=1.6, segs=560, estratos=1.2,
                  roca="#4a3c34", paredK=1, relieve=REL, pinturaK=[[tSube + .3, 0], [tLleno + .4, .8], [tBaja - .4, .8], [tBaja, 0]], op=OPD))
    c.append(dict(tipo="modelo", gltf=MF + "sierra_pueblo.glb", u=FUENTE[0], v=FUENTE[1], escala=K_SM, estiraY=SM["estiraY"],
                  nivel=1024, giro=0, mancha=False, t0=tSube + .2, t1=tBaja + .7, entra="sube",
                  op=[[tSube + .2, 1], [tBaja - .3, 1], [tBaja + .3, 0]], ancla="villa",
                  vuelve="la villa de Sinclair: es el lugar del puesto 16 (la cámara está bajo su casino)"))
    c.append(dict(tipo="modelo", gltf=MF + "sierra_madre.glb", u=CASINO[0], v=CASINO[1], escala=round(K_SM * 1.5, 6),
                  estiraY=SM["estiraY"], giro=round(-math.degrees(5.8469) % 360, 1), mancha=False, t0=tSube + .2, t1=tBaja + .7,
                  entra="sube", op=[[tSube + .2, 1], [tBaja - .3, 1], [tBaja + .3, 0]], ancla="casino",
                  vuelve="el casino de Sinclair: aquí se ve por su sótano, no por el ascensor del gancho"))
    c.append(dict(tipo="luz", u=CASINO[0], v=CASINO[1], dy=Y0 + 6, color="#ffe9c0", dist=14, decae=1.5,
                  intensidad=[[g0, 24], [tCasino + .4, 30], [tBaja - .3, 30], [tBaja, 0]]))
    # «una cámara acorazada casi imposible de abrir»: la puerta blindada sube delante del casino… y no se abre
    c.append(dict(tipo="puerta_celda", u=ENTR[0], v=ENTR[1], giro=180, ancho=5.0, alto=6.4, t0=round(tCam - .3, 3), t1=round(tBaja, 3),
                  color="#5a5f66", brillo="#ffd27a", op=[[tCam - .3, 1], [tBaja - .3, 1], [tBaja, 0]], ancla="boveda"))
    c.append(dict(tipo="luz", u=ENTR[0], v=ENTR[1], dy=Y0 + 2.5, color=ROJO, dist=6, decae=1.5,
                  intensidad=[[tImp - .1, 0], [tImp + .2, 22], [tAbrir + .4, 6], [tBaja, 0]]))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#120a08", abajo="#5a3a2a", op=[[tSube + .3, 0], [tLleno, .8], [tBaja, .8], [tBaja + .6, 0]]),
                  niebla=dict(color="#3a2a22", densidad=[[tSube + .2, 0], [tLleno, .008], [tBaja, .008], [tBaja + .6, 0]])))
    # ★ «su refugio»: el papel se abre en un pozo con escalera en espiral, bajo el casino
    c.append(dict(tipo="descenso_md4", u=CASINO[0], v=CASINO[1], t0=round(tRef - .1, 3), dur=2.4, radio=3.2, hondo=12, anillos=10,
                  color="#ffd27a", t1=round(tAsc, 3), op=[[tRef - .1, 1], [tAsc - .4, 1], [tAsc, 0]], ancla="refugio"))
    # «el fin del mundo»: el hongo se alza LEJOS, en el borde del mapa
    c.append(dict(tipo="hongo_cw", u=.78, v=.22, t0=round(tFin - .2, 3), alto=22, radio=7, luz=1800, semilla=4,
                  op=[[tFin - .2, 1], [tMujer, 1], [tMujer + .4, 0]], ancla="hongo"))
    # ★ «Vera planeaba robarle su fortuna con Dean Domino»: el hilo rojo une a Vera (el casino), a Dean (la Puesta del Sol) y vuelve
    # a la fortuna; «lo descubrió»: se tensa
    c.append(dict(tipo="hilo_rojo_t8", puntos=[[CASINO[0], round(CASINO[1] + .01, 5), .8], [PUESTA[0], PUESTA[1], .8],
                                               [round(CASINO[0] + .03, 5), round(CASINO[1] - .02, 5), .8]],
                  t0=round(tVera2 - .1, 3), dur=round(tDean + .6 - tVera2, 3), grosor=.14, tenso=[[tDesc - .1, 0], [tDesc + .4, 1]],
                  t1=round(tAsc, 3), op=[[tVera2 - .1, 1], [tAsc - .3, 1], [tAsc, 0]]))
    # «nunca llegara ningún rescate»: los que vienen a rescatar se quedan TODOS fuera, con su X
    c.append(dict(tipo="rastros_nv", a=ENTR, fondo=[CASINO], n=9, llegan=0, fuera=9, desde=.06, arco=[1.2, 2.6], t0=round(tNunca - .4, 3),
                  color="#7dff8a", semilla=13, ancla="rescate"))
    # 15-dic noche (promesas: «terminal de Sinclair» no salía): SU terminal (modelo del juego) brota delante del casino en «ya era
    # tarde» y escribe la nota; la cámara se le acerca para que esté arriba y legible ANTES de «terminal»
    TERM = [round(ENTR[0] - .012, 5), round(ENTR[1] + .006, 5)]
    c.append(dict(tipo="modelo", gltf=MF + "terminal_sm.glb", u=TERM[0], v=TERM[1], escala=round(K_SM * 24, 6), nivel=0, giro=200,
                  mancha=False, t0=round(tTarde - .3, 3), t1=round(g1 + .1, 3), entra="sube",
                  op=[[tTarde - .3, 0], [tTarde, 1], [g1, 1]], ancla="terminal"))
    c.append(dict(tipo="luz", u=TERM[0], v=TERM[1], dy=1.6, color="#7dff8a", dist=6, decae=1.4,
                  intensidad=[[tTarde - .2, 0], [tTarde + .3, 18], [g1, 18]]))
    cam_ = [dict(cam(g0, CASINO[0], CASINO[1], 70, 26, -24), y=14.0, fov=40),             # el casino de Sinclair, de pie, desde el 1.er cuadro
            dict(cam(tVilla - .3, FUENTE[0], FUENTE[1], 34, 38, -18), sobre=2),
            dict(cam(tCasino + .4, CASINO[0], CASINO[1], 48, 12, -18), y=7.0, fov=38),             # el casino, de lado (T1 = de frente)
            dict(cam(tCam, ENTR[0], ENTR[1], 40, 8, -12), y=7.0, fov=35),                          # la puerta blindada, al pie del casino
            dict(cam(tAbrir, ENTR[0], ENTR[1], 36, 9, 10), y=7.0, fov=35),
            cam(tBaja + .6, CASINO[0], CASINO[1], 26, 52, 0),
            cam(tRef + 1.4, CASINO[0], CASINO[1], 18, 60, 8),                                        # el pozo, desde arriba
            cam(tFin + .3, (CASINO[0] + .78) / 2, (CASINO[1] + .22) / 2, 78, 40, 0),               # el hongo lejos
            cam(tVera + .2, CASINO[0], CASINO[1], 40, 56, 0),
            cam(tDean + .3, (CASINO[0] + PUESTA[0]) / 2, (CASINO[1] + PUESTA[1]) / 2, 62, 58, 4),   # el hilo rojo
            cam(tDesc + .3, (CASINO[0] + PUESTA[0]) / 2, (CASINO[1] + PUESTA[1]) / 2, 56, 54, 4),
            cam(tHolo, ENTR[0], ENTR[1], 40, 56, 0),
            cam(tResc + .3, ENTR[0], round(ENTR[1] + .03, 5), 22, 54, -4),                          # los rescates que no llegan
            cam(tDesh, CASINO[0], CASINO[1], 36, 56, -4),
            cam(tTarde + .2, TERM[0], TERM[1], 12, 46, 8),                                         # la terminal de Sinclair
            cam(tVuelta + .4, TERM[0], TERM[1], 9, 48, 12),
            cam(g1, TERM[0], round(TERM[1] + .01, 5), 30, 58, 6)]
    hud = [dict(tipo="zona", t=g0, texto="CASINO SIERRA MADRE · LA CÁMARA"),
           dict(tipo="marcador", ancla="casino0", t0=g0 + .15, t1=tVilla - .1, titulo="CASINO SIERRA MADRE", sub="DE FREDERICK SINCLAIR", color=AMBAR, lado="abajo"),   # 15-dic: el ancla va pegada al borde de arriba
           dict(tipo="marcador", ancla="villa", t0=tVilla + .2, t1=tCasino - .2, titulo="SU VILLA", color=AMBAR, lado="arriba"),
           dict(tipo="marcador", ancla="casino", t0=tCasino + .1, t1=tSot - .1, titulo="SU CASINO", color=AMBAR, lado="arriba"),
           dict(tipo="marcador", ancla="boveda", t0=tSot + .1, t1=tImp - .2, titulo="EN EL SÓTANO", sub="CÁMARA ACORAZADA", color=AMBAR, lado="arriba"),
           dict(tipo="sello", t0=tImp, t1=tRef - .2, l1="CASI IMPOSIBLE", l2="DE ABRIR", color=ROJO, xy=(1460, 300), giro=-6),
           dict(tipo="marcador", ancla="refugio", t0=tRef + .3, t1=tFin - .2, titulo="SU REFUGIO", color=AMBAR, lado="arriba"),
           dict(tipo="marcador", ancla="hongo", t0=tFin, t1=tMujer - .1, titulo="EL FIN DEL MUNDO", color=ROJO, lado="arriba"),
           dict(tipo="marcador", ancla="refugio", t0=tMujer, t1=tVera2 - .2, titulo="VERA KEYES", sub="LA CANTANTE", color=MAGENTA, lado="arriba"),
           dict(tipo="aviso", t0=tRob - .1, t1=tDean - .2, texto="PLANEABA ROBARLE SU FORTUNA", xy=(960, 190)),
           dict(tipo="aviso", t0=tDean - .1, t1=tDesc - .2, texto="CON DEAN DOMINO", xy=(960, 190)),
           dict(tipo="sello", t0=tDesc, t1=tAsc - .2, l1="DESCUBIERTOS", color=ROJO, xy=(1460, 300), giro=-6),
           dict(tipo="terminal", t0=tAsc - .2, t1=tConf - .2, titulo="SIERRA MADRE · SEGURIDAD", xy=(1180, 260), ancho=640,
                lineas=[[tAsc - .1, "ASCENSOR: SOLO BAJA"], [tHolo, "HOLOGRAMAS: REPROGRAMADOS"], [tResc - .2, "RESCATE: DENEGADO"]], rojo=2,
                color_orden=ROJO),
           dict(tipo="marcador", ancla="rescate", t0=tResc + .2, t1=tConf - .1, titulo="NINGÚN RESCATE", color=ROJO, lado="arriba"),
           dict(tipo="aviso", t0=tConf - .1, t1=tTarde - .3, texto="VERA CONFIESA · ÉL QUIERE DESHACERLO", xy=(960, 190)),
           dict(tipo="sello", t0=tTarde - .3, t1=tVuelta - .2, l1="YA ERA TARDE", color=ROJO, xy=(1460, 300), giro=-6),
           dict(tipo="marcador", ancla="terminal", t0=tTarde + .3, t1=g1, titulo="SU TERMINAL", sub="FREDERICK SINCLAIR", color=AMBAR, lado="arriba"),
           dict(tipo="terminal", t0=tVuelta - .1, t1=g1, titulo="SINCLAIR · NOTA PERSONAL", xy=(1240, 330), ancho=620,
                lineas=[[tVuelta, "LA PUERTA ESTÁ SELLADA"], [tTerm + .1, "NI LA VOZ DE VERA LA ABRIRÁ"]], rojo=1, color_orden=ROJO)]
    toma("T11", g0, g1, c, cam_, hud=hud, sol=[-40, 20, 50], ambientacion=True, fondo="#010603", focoRango=.14, near=.05,
         sobreSuelo=.3,
         desenfoque=[[g0, 6], [g0 + .3, 3], [tVuelta, 3], [tMapa, 6], [g1, 14]],   # 15-dic noche: legible desde la 1.ª palabra
         estrella=["«era su refugio para sobrevivir al fin del mundo» → bajo el casino el papel se abre en un pozo con escalera en espiral, y el hongo nuclear se alza lejos en el borde del mapa → principios 2 y 8",
                   "«Vera planeaba robarle su fortuna con Dean Domino, y Sinclair lo descubrió» → el hilo rojo de expediente une a Vera, a Dean y la fortuna, y se TENSA al descubrirlo → principio 3"],
         anclas=anclas(villa=[*FUENTE, alto_sm(1241) + 3], terminal=[*TERM, 1.7], casino=[*CASINO, Y0 + 14], casino0=[*CASINO, .65], boveda=[*ENTR, Y0 + 4.5], refugio=[*CASINO, 1.5],
                       hongo=[.78, .22, 20], rescate=[ENTR[0], round(ENTR[1] + .06, 5), 1.0]))


def _hoja_eventos():
    EV = {"_tiempos": "global"}
    for n, hs in HUD.items():
        EV[n] = sorted([[round(h.get("t0", h.get("t", 0)), 3),
                         f"{h['tipo']} {h.get('titulo') or h.get('texto') or h.get('l1') or h.get('etiqueta') or h.get('slug') or h.get('valor', '')}"]
                        for h in hs if h["tipo"] in ("marcador", "pegatina", "aviso", "sello", "contador", "reticula", "anio", "foto",
                                                     "terminal", "espejismo", "interferencia", "misiones", "ficha_vats", "brujula", "explorado", "mezcla", "cota", "quemadura", "sin_icono", "tachon")]
                       + [[round(d[0], 3), f"ficha_vats {d[1]}"] for h in hs if h["tipo"] == "ficha_vats" for d in h["datos"]]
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
    json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
    json.dump(HUD, open(os.path.join(AQUI, "tomas", "_hud.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(VENTANAS, open(os.path.join(AQUI, "tomas", "_ventanas.json"), "w", encoding="utf-8"), indent=1)
    json.dump(_hoja_eventos(), open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for n, (a, b) in LISTA.items():
        print(f"{n:24s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")
