# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D (Pip-Boy) de «Fallout New Vegas: qué pasó con el Mojave DESPUÉS» (Radio Yermo, 3-dic-2026).
Papel = el MAPA ORIGINAL del mundo de New Vegas (Pip-Boy, `../mapas/mojave_original.png`) llevado a 6K con ESRGAN y teñido de
fósforo con la rampa de mg_fo (`../mapas/pipboy.py` → `../mapas/mojave_pip.jpg`). El mapa de FNV NO trae letras: los nombres
son marcadores 2D anclados (HUD, `hud.py`), nunca letras inventadas sobre el papel (§9.2). Lugares: `../mapas/lugares.json`
(191 marcadores de Map:FNV_World_Map, u,v = px/1024 del mapa original).
Cada toma se escribe en SEGUNDOS GLOBALES del video anclados a las PALABRAS de la voz (`../timeline.json`); `toma()` lo pasa a
tiempo local. El MP4 entra en efectos.py como FX tipo="video" (bloque TOMAS, como videos/wow_bandas_9dic/efectos.py).
  python atlas/tomas.py      → atlas/tomas/*.json + atlas/tomas/_lista.json (ventanas globales) + atlas/tomas/_hud.json
  python nucleo/atlas3d/turno.py --yo fo_mojave_despues "python nucleo/atlas3d/render.py videos/fo_mojave_despues/atlas/tomas/<n>.json videos/fo_mojave_despues/atlas/render/<n>.mp4"
  python videos/fo_mojave_despues/atlas/hud.py [<n> …]     → atlas/final/<n>.mp4 (interfaz Pip-Boy anclada + acabado CRT)
Previos del canal (formas que NO se repiten, R51): videos/_atlas_yermo (papel_intro, potomac, diorama_pureza, prime, limpia,
reparto, boston). Sin wow.export en Fallout: el 3D grande solo es diorama del mapa (modo 1); figuras = pegatinas 2D ancladas.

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
R = "/videos/fo_mojave_despues"
W_, H_ = 1920, 1080

_TLP = os.path.join(V, "timeline.json")
TL = json.load(open(_TLP, encoding="utf-8")) if os.path.exists(_TLP) else {"escenas": []}
FR = {f["key"]: f for e in TL["escenas"] for f in e.get("frases", [])}
ESC = {e["id"]: e for e in TL["escenas"]}
L = {k: v["uv"] for k, v in json.load(open(os.path.join(V, "mapas", "lugares.json"), encoding="utf-8")).items()}
# fuera del mapa (para flechas que salen del Mojave): u,v fuera de [0,1] · area_51 corregida el 3-dic (al NNO del Strip, director T8)
FUERA = {"shady_sands": [-.32, .62], "los_angeles": [-.3, 1.15], "area_51": [.10, -.47], "colorado": [1.4, .15],
         "zion": [1.32, -.1]}

ÁMBAR = AMBAR = "#ffc04a"
ROJO, CIAN, ACERO, OXIDO, NARANJA, ACIDO, MAGENTA, FOSFORO = ("#c0302a", "#58d6ff", "#9fd0ff", "#e07b39", "#ffb347",
                                                             "#9dff3a", "#ff5fa2", "#7dff8a")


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
        for k in ("t0", "t1", "t"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "pinturaK", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "brilloK", "oscuro", "zoom"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        return c
    for k in ("desenfoque",):
        if isinstance(EX.get(k), list):
            EX[k] = [[round(a - g0, 3), b] for a, b in EX[k]]
    EX.setdefault("fondo", "#010603")
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]
    HUD[nombre] = [dict(h) for h in hud]


def MAPA(**kw):
    c = dict(tipo="mapa", textura=f"{R}/mapas/mojave_pip.jpg", segs=64, relieve=0, orla=0, falda="#020a04")
    c.update(kw)
    return c


def cam(t, u, v, dist, incl, giro=0):
    return dict(t=round(t, 3), u=u, v=v, dist=dist, incl=incl, giro=giro)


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

# ======================================================================= TOMAS (las escribe la dirección: _dirigir/resultado)


# ======================================================================= T1 · los 4 finales: NIEBLA DE GUERRA y 4 estandartes (intro_2)
# «Quince años después, la serie de Prime Video volvió a New Vegas. Y sus creadores lo dijeron así: quince años más tarde,
#  cada facción puede creer que ganó.» (dirigida frase por frase el 3-dic)
# · «Quince años después» → el Mojave entero en el papel; aviso «QUINCE AÑOS DESPUÉS» y el año del marco de 2281 a 2296.
# · «la serie de Prime Video» → el póster de la temporada 2 (pegatina) mientras la cámara baja hacia la ciudad.
# · «volvió a New Vegas» → la losa de NEW VEGAS (contorno a mano sobre la rejilla de calles del mapa: Westside, Freeside,
#   el Strip, South Vegas y McCarran) sube con glow; marcador NEW VEGAS.
# · «sus creadores lo dijeron así» → ★ la NIEBLA DE GUERRA (la «fog of war» de Jonathan Nolan a IGN) se cierra como un iris
#   sobre New Vegas, la losa se hunde bajo el velo; aviso «NIEBLA DE GUERRA».
# · «quince años más tarde» → la cámara se aleja: el Mojave entero bajo el velo, y debajo laten 4 contactos de color.
# · «cada facción» → se abren 4 CLAROS a la vez, cada uno con el filo de su color, y en cada uno sube el estandarte REAL de
#   su bando en su sitio real: el oso de la RNC en la Presa Hoover, el toro de la Legión en Fortification Hill, la cara de
#   House en el Lucky 38 (el Strip) y una bandera EN BLANCO para «nadie» en Goodsprings, donde despertó el Mensajero.
# · «puede creer que ganó» → 4 marcadores «¡GANAMOS!» en el color de cada uno; en «ganó» cada claro se enciende y la niebla
#   se disipa: los 4 estandartes quedan sobre el mapa ORIGINAL limpio (la toma termina en el papel sin velo, U2/U4).
# Nada vuela (sin sombras de vuelo). Formas que no repite: T4 (tinte del Strip ×4), _atlas_yermo «reparto» (flechas a
# asentamientos) ni ninguna toma del kit: un velo con claros no existía (capa nueva `niebla_guerra_t1`).
NV_T1 = [[0.416, 0.1874], [0.4829, 0.1846], [0.5314, 0.1886], [0.5486, 0.1943], [0.6143, 0.1931], [0.6183, 0.2314],
         [0.6114, 0.2686], [0.5989, 0.2771], [0.5989, 0.32], [0.584, 0.3486], [0.5783, 0.4], [0.5314, 0.4143],
         [0.4743, 0.4171], [0.4343, 0.4], [0.4171, 0.3486], [0.4274, 0.3086], [0.4143, 0.2514]]
L38_T1 = [.494, .264]          # el Lucky 38, dentro del Strip (justo al sur de the_strip_north_gate .492, .2577)
BANDOS_T1 = [  # (ancla del HUD, uv, color, estandarte, radio del claro)
    ("house", L38_T1, CIAN, dict(textura=f"{R}/pegatinas/c14_house.png", ancho=4.4, largo=2.75, colorRollo="#0f3a22"), 4.2),
    ("rnc", L["hoover_dam"], AMBAR, dict(textura=f"{R}/pegatinas/c2_rnc.png", ancho=4.4, largo=2.6, colorRollo="#efe9d8"), 3.4),
    ("legion", L["fortification_hill"], ROJO, dict(textura=f"{R}/pegatinas/c13_legion.png", ancho=3.4, largo=3.6,
                                                    colorRollo="#8e1b14"), 3.4),
    ("nadie", L["goodsprings"], FOSFORO, dict(color="#d6f5da", orla="#2f9a45", emblema="ninguno", ancho=2.6, largo=4.2,
                                              colorRollo="#0b3a1a"), 4.2)]
k_T1 = "intro_2"
g0_T1, g1_T1 = F(k_T1) - M, E(k_T1) + M
tQ_T1, tDes_T1, tSe_T1, tVol_T1 = W(k_T1, "quince"), W(k_T1, "despues"), W(k_T1, "serie"), W(k_T1, "volvio")
tNV_T1, tCre_T1, tDij_T1, tAsi_T1 = W(k_T1, "new"), W(k_T1, "creadores"), W(k_T1, "dijeron"), W(k_T1, "asi")
tQ2_T1, tCada_T1, tPue_T1, tGano_T1 = W(k_T1, "quince", 1), W(k_T1, "cada"), W(k_T1, "puede"), W(k_T1, "gano")

capas_T1 = [MAPA()]
capas_T1 += LOSA(NV_T1, [(tVol_T1 - .05, tCre_T1 + .45)], ancla="nv")
capas_T1.append(dict(tipo="niebla_guerra_t1", estrella=True, t0=round(tCre_T1 + .1, 3), entra=1.7, centro=[.515, .30], radio0=30,
                     t1=round(tCada_T1, 3), abre=.7, escalon=0, aviso=round(tCada_T1 - tQ2_T1, 3), escalonAviso=.38,
                     ojos=[dict(u=uv[0], v=uv[1], r=r, color=col) for _, uv, col, _, r in BANDOS_T1],
                     color="#020a05", color2="#1f4a2c", densidad=.45, alto=.35, escala=.06, deriva=[.35, .12], filo=.6, semilla=7,
                     op=[[round(tGano_T1 + .3, 3), 1], [round(g1_T1 - .1, 3), 0]]))   # U2/U4: tras «ganó» se disipa; acaba en el mapa limpio
for a, uv, col, est, _ in BANDOS_T1:            # giro -3 = el de la cámara al final: el paño da la cara
    capas_T1.append(dict(tipo="estandarte", estrella=True, u=uv[0], v=uv[1], giro=-3, alto=8, t0=round(tCada_T1, 3), dur=1.0,
                         ancla=a, **est))
for i, (a, uv, col, est, _) in enumerate(BANDOS_T1):
    capas_T1.append(polvo(tCada_T1, .8, u=uv[0], v=uv[1], radio=.025, n=22, trozos=0, tam=.9, vel=.8, sube=.6, color="#4f9a5c",
                          semilla=31 + i))
for i, (a, uv, col, est, _) in enumerate(BANDOS_T1):
    capas_T1.append(luz_flash(tGano_T1 + i * .06, uv, color=col, pico=90, y=5))     # «ganó»: cada claro se enciende

cam_T1 = [cam(g0_T1, .57, .43, 80, 58, -8),                      # el Mojave entero, deriva lenta
          cam(tDes_T1 + .4, .56, .41, 76, 57, -6),
          cam(tVol_T1 - .1, .54, .35, 50, 54, 0),                 # baja hacia la ciudad con el póster
          cam(tNV_T1 + .2, .53, .335, 40, 52, 6),                 # la losa arriba: New Vegas llena ~45 % del ancho
          cam(tCre_T1, .528, .333, 38, 51, 10),                   # meseta: el iris de la niebla entra por los bordes
          cam(tAsi_T1 + .1, .54, .35, 46, 52, 8),                 # se abre: la niebla ya tapó la ciudad
          cam(tCada_T1 - .2, .57, .40, 68, 48, -2),               # el Mojave bajo el velo, los 4 claros en cuadro
          cam(g1_T1, .565, .405, 66.5, 47.5, -4)]                 # empuje lentísimo, sin salirse de los rótulos
HUD_T1 = [dict(tipo="zona", t=g0_T1, texto="MOJAVE"),
          dict(tipo="anio", t=g0_T1, valor=2281),
          dict(tipo="anio", t=tDes_T1, valor=2296),
          dict(tipo="aviso", t0=tQ_T1, t1=tSe_T1 - .1, texto="QUINCE AÑOS DESPUÉS", sub="DE 2281 A 2296", xy=(960, 230)),
          dict(tipo="pegatina", slug="i_serie_t2", xy=(1590, 560), t0=tSe_T1, t1=tNV_T1 + .3, tam=330, giro=-4,
               titulo="TEMPORADA 2"),
          dict(tipo="zona", t=tNV_T1, texto="NEW VEGAS"),
          dict(tipo="marcador", ancla="nv", t0=tNV_T1, t1=tDij_T1 - .05, titulo="NEW VEGAS", sub="LA SERIE VUELVE · 2296",
               lado="arriba", largo=70),
          dict(tipo="aviso", t0=tDij_T1, t1=tCada_T1 - .3, texto="«NIEBLA DE GUERRA»", sub="ASÍ LO LLAMÓ JONATHAN NOLAN",
               xy=(960, 860)),
          dict(tipo="zona", t=tAsi_T1, texto="MOJAVE"),
          dict(tipo="marcador", ancla="rnc_pie", t0=tPue_T1, t1=g1_T1, titulo="¡GANAMOS!", sub="RNC · PRESA HOOVER",
               color=AMBAR, lado="abajo", largo=70),
          dict(tipo="marcador", ancla="legion", t0=tPue_T1 + .12, t1=g1_T1, titulo="¡GANAMOS!", sub="LEGIÓN DE CÉSAR",
               color=ROJO, lado="arriba", largo=80),
          dict(tipo="marcador", ancla="house_pie", t0=tPue_T1 + .24, t1=g1_T1, titulo="¡GANAMOS!", sub="SR. HOUSE · LUCKY 38",
               color=CIAN, lado="abajo", largo=70),
          dict(tipo="marcador", ancla="nadie", t0=tPue_T1 + .36, t1=g1_T1, titulo="¡GANAMOS!", sub="NADIE · TÚ",
               color=FOSFORO, lado="arriba", largo=60)]
toma("T1_mojave_cuatro", g0_T1, g1_T1, capas_T1, cam_T1, hud=HUD_T1, sol=[-45, 65, 25],
     anclas=anclas(rnc_pie=[*L["hoover_dam"], .3], house_pie=[*L38_T1, .3]),
     desenfoque=[[g0_T1, 6], [tVol_T1 - .1, 7], [tNV_T1 + .2, 9], [tAsi_T1 + .1, 9], [tCada_T1 - .2, 6], [g1_T1, 6]],
     estrella="«cada facción» → la niebla de guerra de Nolan tapa el Mojave y se abren 4 claros, cada uno con el "
              "estandarte REAL de su bando en su sitio (oso de la RNC, toro de la Legión, cara de House, bandera en "
              "blanco de nadie) → principios 1 y 3")


# ======================================================================= T2_shady_oeste  [F(c1_1) 100.86 → «existe» + 1,2]
# Voz: «En New Vegas, Shady Sands es la capital de la RNC: casi treinta y cinco mil habitantes. Nunca la pisas, pero de ahí
# sale todo lo que la RNC tiene en el Mojave. | En la serie ya no existe.» (lo demás de c1_2 = clips de la serie: Hank, la
# bomba, el refrigerador y Maximus NO se dibujan).
# FORMA (R51, propia): la cámara mira al OESTE por encima del borde del papel, al «Pip-Boy apagado» de fuera del mapa, y ahí
# vive Shady Sands como una CIUDAD DE LUCES ámbar flotando en lo negro (posición de ESQUEMA: el rótulo lo dice). La cámara
# orbita de 72° a 34° hasta que la ciudad queda arriba a la izquierda y la Long 15 abajo a la derecha; luego se abre al
# Mojave entero siguiendo la línea de la RNC, y al final se acerca otra vez a la ciudad para la nova. No es boston (flecha
# que sale + cenital) ni reparto (abanico de flechas + novas): aquí no hay flechas, hay LUCES que se encienden y se apagan.
# ★1 «Nunca la pisas» → el CURSOR ▲ del jugador del Pip-Boy corre por la Long 15 REAL desde el Mojave Outpost y, en
#    «pisas», CHOCA: el borde jugable (en el juego, un muro invisible) se enciende como una valla de fósforo justo donde
#    acaba la carretera y el cursor rebota, tiembla un «no» y se queda pegado parpadeando → principio 4 (la interfaz del
#    juego es la prueba). Capas nuevas `cursor_pip_t2` y `valla_fosforo_t2` (atlas.js); sin huellas ni pasos.
# ★2 «capital» → el símbolo de capital de los mapas (⊙: anillo + punto) hecho con luces en el vacío → principio 1.
# ★3 «existe» → la nova apaga la ciudad del centro hacia afuera, la línea se corta y las luces de la RNC en el Mojave
#    bajan una tras otra de oeste a este → principio 6.
# Datos: 34 852 habitantes en 2281 (Fallout Wiki, Shady Sands; _investigacion.md); I-15 / Long 15 trazada con cv2 sobre
# mojave_original.png (_dirigir/T2_shady_oeste/_via.py); sitios de la RNC = marcadores de lugares.json.
T2_SHADY = [-.10, .81]          # ESQUEMA: al oeste-noroeste del Mojave Outpost, fuera del papel (no es FUERA["shady_sands"]:
#                                 a -.32,.62 no cabe en un plano inclinado; misma dirección, más cerca; el rótulo dice «esquema»)
T2_FIN15 = [.2183, .9482]       # donde se acaba la Long 15 = límite jugable (trazado real)
T2_I15 = [[.2183, .9482], [.2251, .9414], [.2739, .9072], [.2925, .8984], [.3027, .8916], [.3389, .8755], [.3511, .8608],
          [.353, .8389], [.3594, .8271], [.3633, .7935], [.3633, .771], [.3667, .7437], [.3643, .7119], [.3765, .6909],
          [.3799, .6787], [.3833, .6313], [.4004, .6138], [.4092, .6089], [.4243, .5928], [.4595, .5635], [.4771, .5303],
          [.4922, .519], [.498, .5112], [.498, .4741], [.5024, .4619], [.4858, .4512], [.4741, .4399], [.4707, .4272],
          [.4775, .4204], [.4932, .415], [.4937, .3877], [.4902, .3599]]      # Long 15 → Mojave Outpost → I-15 → McCarran
T2_CURSOR = [[.2925, .8984], [.2739, .9072], [.2251, .9414], T2_FIN15]           # del Outpost al final de la Long 15 (9 u)
# la valla: cruza la carretera en su final MEDIDO, perpendicular a su último tramo; lo único medido es ese punto (el mapa
# no dibuja el borde jugable), así que es corta (2,8 u al NO, 1,6 u al SE: el lado SE cae hacia la banda de abajo) y
# sus puntas se desvanecen; el aviso del HUD dice qué es
_t2_d15 = np.array(T2_FIN15) - np.array(T2_I15[1])
_t2_d15 = _t2_d15 / np.linalg.norm(_t2_d15)
_t2_p15 = np.array([_t2_d15[1], -_t2_d15[0]])                                  # perpendicular a su último tramo, hacia el SE
T2_VALLA = [[round(float(x), 4) for x in np.array(T2_FIN15) - .028 * _t2_p15], T2_FIN15,
            [round(float(x), 4) for x in np.array(T2_FIN15) + .016 * _t2_p15]]   # ≈ [.1985, .9284] → fin → [.2296, .9595]
T2_FUERA = [[-.046, .833], [.02, .874], [.10, .912], [.17, .937], T2_FIN15]     # esquema: de la ciudad al borde jugable
# sitios de la RNC en 2281 (lugares.json) que la línea alimenta; los que no quedan cerca de la I-15 se encienden al final
T2_RNC = ["mojave_outpost", "ranger_station_charlie", "ncr_ranger_safehouse", "camp_mccarran", "ranger_station_foxtrot",
          "ncr_sharecropper_farms", "camp_golf", "ranger_station_alpha"]


def _t2_ciudad(n=70, radio=5.2, semilla=281):
    """luces de la ciudad: filotaxis (ángulo áureo) con un temblor fijo, del centro hacia afuera (orden de encendido)."""
    import random
    r_ = random.Random(semilla)
    pts = []
    for i in range(n):
        r = radio * math.sqrt((i + .5) / n) / 100
        a = i * 2.39996 + r_.uniform(-.3, .3)
        pts.append([round(T2_SHADY[0] + r * math.cos(a) + r_.uniform(-.0025, .0025), 4),
                    round(T2_SHADY[1] + r * math.sin(a) + r_.uniform(-.0025, .0025), 4)])
    return pts


def _t2_cuando(uv, t0, dur, ruta_=T2_I15):
    """segundo GLOBAL en que la cabeza de la `ruta` (suave = smoothstep) pasa por el punto de la I-15 más cercano a `uv`."""
    P_ = np.array(ruta_, float) * 100
    seg = np.hypot(*(P_[1:] - P_[:-1]).T)
    acu = np.concatenate([[0], np.cumsum(seg)])
    q = np.array(uv, float) * 100
    mejor = (1e9, 0.0)
    for i in range(len(seg)):
        a, b = P_[i], P_[i + 1]
        k = float(np.clip(np.dot(q - a, b - a) / max(np.dot(b - a, b - a), 1e-9), 0, 1))
        d = float(np.hypot(*(a + (b - a) * k - q)))
        mejor = min(mejor, (d, (acu[i] + seg[i] * k) / acu[-1]))
    f = mejor[1]
    lo, hi = 0.0, 1.0
    for _ in range(40):                       # suave(x) = x²(3 − 2x) = f
        x = (lo + hi) / 2
        lo, hi = (x, hi) if x * x * (3 - 2 * x) < f else (lo, x)
    return t0 + lo * dur, mejor[0]


def _t2_farol(uv, t, apaga, tam=1.5):
    """un farol ámbar en un sitio de la RNC (luces con 2 puntos casi iguales = 1 farol); baja a .3 en `apaga`."""
    return dict(tipo="luces", ruta=[list(uv), [round(uv[0] + .0003, 4), uv[1]]], paso=50, t0=round(t, 3), dur=.25, tam=tam,
                nucleo="rgba(255,214,120,1)", op=[[round(t, 3), 1], [round(apaga, 3), 1], [round(apaga + .35, 3), .3]])


def _t2():
    g0, g1 = F("c1_1") - M, W("c1_2", "existe") + 1.2 + M
    tSha, tCap, tCasi, tHab = W("c1_1", "shady"), W("c1_1", "capital"), W("c1_1", "casi"), W("c1_1", "habitantes")
    tNun, tPis, tDe, tSale = W("c1_1", "nunca"), W("c1_1", "pisas"), W("c1_1", "de", 1), W("c1_1", "sale")
    tTodo, tTiene, tMoj = W("c1_1", "todo"), W("c1_1", "tiene"), W("c1_1", "mojave")
    tSerie, tExi = W("c1_2", "serie"), W("c1_2", "existe")
    ciudad = _t2_ciudad()
    anillo = circulo(T2_SHADY, .062, 40)
    anillo = anillo + [anillo[0]]
    tTr, dTr = tTodo + .1, 2.1                                    # la línea entra al Mojave por el Outpost
    # cuándo se enciende cada farol: al pasar la cabeza de la línea; los que quedan lejos de la I-15, al final, en fila
    faroles, tarde = [], 0
    for k in T2_RNC:
        t, d = _t2_cuando(L[k], tTr, dTr)
        if d > 6:                                                 # a más de 6 u de la I-15: después de que llega a McCarran
            t = tTr + dTr + .12 * tarde
            tarde += 1
        faroles.append((k, t + .05))
    orden_oe = sorted(faroles, key=lambda x: L[x[0]][0])          # se apagan de oeste a este
    apaga = {k: tExi + .45 + .09 * i for i, (k, _) in enumerate(orden_oe)}
    capas = [
        MAPA(),
        # «de ahí sale»: la línea de suministro, ESQUEMA por fuera del mapa (guion corto) y REAL por la I-15
        ruta(T2_FUERA, tDe, .75, color=AMBAR, borde="#2a1600", ancho=.6, guion=.9, hueco=.9, dy=.2,
             puntaColor="rgba(255,220,140,1)", puntaColor2="rgba(255,170,40,0)",
             op=[[g0, 1], [tExi + .2, 1], [tExi + .6, 0]]),
        ruta(T2_I15, tTr, dTr, color=AMBAR, borde="#2a1600", ancho=.75, guion=1.8, hueco=.8,
             puntaColor="rgba(255,220,140,1)", puntaColor2="rgba(255,170,40,0)",
             op=[[g0, 1], [tExi + .45, 1], [tExi + 1.1, .35]]),
        # «Shady Sands»: el núcleo · ★2 «capital»: el anillo (⊙) · «casi 35 000 habitantes»: se llena hasta «habitantes»
        dict(tipo="luces", ruta=ciudad[:10], paso=50, t0=tSha, dur=.7, tam=.55, nucleo="rgba(255,222,150,1)",
             op=[[g0, 1], [tExi + .05, 1], [tExi + .35, 0]]),
        dict(tipo="luces", ruta=anillo, paso=1.25, t0=tCap, dur=.8, tam=.4, nucleo="rgba(255,238,196,1)", estrella=True,
             op=[[g0, 1], [tExi + .45, 1], [tExi + .8, 0]]),
        dict(tipo="luces", ruta=ciudad[10:], paso=50, t0=tCasi, dur=tHab - tCasi - .25, tam=.42, nucleo="rgba(255,214,130,1)",
             op=[[g0, 1], [tExi + .15, 1], [tExi + .6, 0]]),
    ]
    capas += [_t2_farol(L[k], t, apaga[k]) for k, t in faroles]
    capas += [
        # ★1 «Nunca la pisas»: el borde jugable no se ve hasta que algo choca con él: en «pisas» se enciende como valla de
        # fósforo desde el punto del golpe (la onda la recorre), se queda encendida mientras la línea de la RNC lo cruza
        # (ella sí pasa) y baja a media luz cuando la red se enciende
        dict(tipo="valla_fosforo_t2", ruta=T2_VALLA, golpe=T2_FIN15, t0=tPis - .08, dur=.35, t=tPis, t1=tSerie, alto=2.2,
             color="#8dffa0", barrotes=1.1, op=[[g0, 1], [tTodo + .1, 1], [tTodo + .7, .45]], estrella=True),
        # el cursor ▲ del jugador aparece en el Outpost en la pausa tras «habitantes», corre por la Long 15 (llega con
        # impulso), choca en «pisas», rebota 1 u, tiembla y se queda pegado parpadeando; se apaga en «sale»
        dict(tipo="cursor_pip_t2", ruta=T2_CURSOR, t0=tNun - .35, t=tPis, t1=tSale, tam=1.8, retro=1.0, parpadeo=2.4,
             color="#dcffe0", filo="#02140a", dy=.45, estrella=True),
        # «ya no existe»: la nova NARANJA (bombas) golpea la ciudad
        nova(tExi, T2_SHADY, t1=tExi + 1.1, radio=13, color=NARANJA, cada=2.0, intensidad=60, dy=.6),
        luz_flash(tExi, T2_SHADY, color=NARANJA, pico=260, y=4),
        polvo(tExi + .1, 1.0, u=T2_SHADY[0], v=T2_SHADY[1], radio=.07, n=44, trozos=0, tam=2.2, vel=1.4, sube=1.2,
              color="#6a4a2a", op=.7, semilla=35),
    ]
    camara = [
        cam(g0, .03, .84, 46, 54, 72),             # «En New Vegas»: el papel abajo, el borde oeste y lo negro arriba
        cam(tCap + .5, -.03, .83, 42, 53, 64),     # «capital»: cruza el borde hacia la ciudad mientras sale el anillo (para)
        cam(tCasi + 1.0, .03, .85, 50, 55, 46),    # «casi treinta y cinco mil»: orbita y se abre mientras se llena
        cam(tNun, .10, .86, 57, 57, 34),           # «Nunca»: ciudad arriba a la izquierda, Long 15 abajo a la derecha
        cam(tMoj, .32, .62, 88, 58, 36),           # «Mojave»: todo lo de la RNC encendido (para)
        cam(g1, .22, .70, 80, 57, 40),             # «existe»: se arrima a la ciudad sin perder las luces del Mojave
    ]
    hud = [
        dict(tipo="anio", t=g0, valor=2281),
        dict(tipo="zona", t=tSha, texto="FUERA DEL MAPA · OESTE"),
        dict(tipo="marcador", ancla="shady", t0=W("c1_1", "sands"), t1=tNun, titulo="SHADY SANDS",
             sub="capital de la RNC · esquema", color=AMBAR, lado="arriba"),
        dict(tipo="pegatina", slug="c1_shady", xy=(1460, 640), t0=tCap, t1=tHab, tam=300, giro=-4, titulo="Shady Sands"),
        dict(tipo="contador", t0=tCasi, t1=tNun + .3, de=0, a=34852, etiqueta="HABITANTES · 2281", xy=(470, 650)),
        dict(tipo="aviso", t0=tPis, t1=tSale, texto="FIN DEL MAPA JUGABLE", sub="Shady Sands queda fuera", xy=(1180, 735)),
        dict(tipo="zona", t=tDe, texto="MOJAVE"),
        dict(tipo="marcador", ancla="outpost", t0=tSale + .1, t1=tMoj + .3, titulo="MOJAVE OUTPOST", sub="por aquí entra la RNC",
             color=AMBAR, lado="arriba"),
        dict(tipo="marcador", ancla="mccarran", t0=tTiene, t1=tSerie, titulo="CAMPAMENTO McCARRAN", sub="cuartel de la RNC",
             color=AMBAR, lado="arriba"),
        dict(tipo="anio", t=tSerie, valor=2296),
        dict(tipo="sello", t0=tExi + .55, t1=g1, l1="SHADY SANDS", l2="DESTRUIDA", color=NARANJA, xy=(340, 330), giro=-8),  # donde
        #   estaba la ciudad (x ≈ 290-330 px a esa hora), cuando la nova ya se abrió; sin fecha: la fecha de la caída es dudosa (c1_3)
    ]
    toma("T2_shady_oeste", g0, g1, capas, camara, hud=hud,
         desenfoque=[[g0, 7], [tNun + 1.2, 7], [tTiene - .5, 6], [tSerie, 6], [tExi, 7.5], [g1, 7]],
         anclas=anclas(shady=T2_SHADY + [3], outpost=L["mojave_outpost"] + [1.5], mccarran=L["camp_mccarran"] + [1.5],
                       fin15=T2_FIN15 + [.6]),
         estrella=["«pisas» → el cursor ▲ del jugador del Pip-Boy choca contra el borde jugable, que se enciende como valla de "
                   "fósforo donde acaba la Long 15, y rebota → principio 4",
                   "«capital» → el símbolo de capital de los mapas (⊙, anillo + punto) hecho con luces en el vacío → principio 1",
                   "«existe» → la nova apaga la ciudad del centro afuera, se corta la línea y bajan las luces de la RNC en el "
                   "Mojave de oeste a este → principio 6"])


_t2()


# ======================================================================= T3 · rnc_tres (c2_2 «cerca de Primm» → c2_3 «Lucy»)
# PAPEL + UNA losa (Primm). Sin 3D grande: la frase ubica, cuenta personas y cuenta una traición, nada físico que levantar.
# Cámara: plano de punto que ORBITA despacio (giro −12 → −70, sin volver atrás) desde el sur de Primm hasta mirar al ENE por
# encima del puesto: la flecha de la Legión se va al fondo desenfocado (sale por arriba del cuadro) y la de vuelta con Lucy
# llega hacia la cámara. El puesto de la RNC no tiene coordenada en la fuente («cerca de Primm», The Profligate): va al
# ESTE del pueblo, en el desierto vacío del mapa (ningún marcador de FNV ahí), rotulado «cerca de Primm», sin fingir más.
# ★ «veinticinco años en el mismo puesto» → 25 anillos de crecimiento brotan UNO POR AÑO alrededor de la bandera (contador
#   0 → 25 en el HUD: cada anillo nace con su número y los dos llegan a 25 al acabar «años»); ★ «vende su posición» →
#   esos mismos anillos se cierran en una DIANA roja con cruz de mira y del centro sale la flecha ROJA hacia la Legión (al
#   este): el puesto de 25 años convertido en blanco.
# v2 (3-dic, notas del crítico): el ranger sale con la CARA (R44/U8): pegatinas/c2_ranger_cara.png = recorte desde arriba
#   (casco, máscara y hombros) del mismo render NCRVeteranRanger.png; anclas de TODAS las pegatinas resueltas otra vez con
#   la colocación real de atlas/hud.py («cb» 30 px por encima del ancla): con la de antes Rodríguez, el ranger, el
#   Necrófago y Lucy se salían por arriba del cuadro. Contador y aviso con anc="lt" (hud.py centra si no se dice).
#   mg_fo.contador rueda SIEMPRE de .2 a 1,4 s (no lee t_a): los anillos nacen en ese tramo con su misma curva
#   (ritmo="eo"). El aviso sin «→»: Bahnschrift no tiene esa flecha (salía un cuadro vacío).


def _t3():
    PRIMM_POL = [[.3592, .7150], [.3914, .7150], [.3914, .7700], [.3703, .7700], [.3666, .7787], [.3603, .7787], [.3619, .7675],
                 [.3534, .7578], [.3534, .7480], [.3541, .7420], [.3559, .7300], [.3578, .7205]]
    # ↑ el pueblo por sus calles medidas en mojave_pip.jpg (≈ 3,8 × 6,4 u), SIN el lazo del suroeste = California Sunset Drive-in
    PRIMM_C = L["primm"]                             # marcador de Map:FNV_World_Map
    PUESTO = [.412, .750]                            # «cerca de Primm», al este del pueblo (aproximado: la fuente no da sitio)
    ROD, RAN, BIFF = [.4065, .7455], [.418, .746], [.4125, .7575]     # los 3 soldados alrededor de la bandera
    NECRO = [.399, .7305]                            # el Necrófago, al NO del puesto (fuera de los anillos)
    HACIA_LEGION = [.52, .72]                        # al este, sin lugar con nombre (la fuente no dice adónde)
    g0, g1 = W("c2_2", "cerca") - .2 - M, E("c2_3") + M
    _l3 = lambda t: round(t - g0, 3)                 # tiempo LOCAL para claves que toma() no convierte (diana)
    tPri, tQue, tPue, tTre = W("c2_2", "Primm"), W("c2_2", "queda"), W("c2_2", "puesto"), W("c2_2", "tres")
    tRod, tRan, tBif = W("c2_2", "Rodriguez"), W("c2_2", "ranger"), W("c2_2", "Biff")
    tVei, tPue2 = W("c2_2", "veinticinco"), W("c2_2", "puesto", 1)
    tNec, tVen, tPos, tLeg = W("c2_3", "Necrofago"), W("c2_3", "vende"), W("c2_3", "posicion"), W("c2_3", "Legion")
    tCam, tLuc = W("c2_3", "cambio"), W("c2_3", "Lucy")
    bajaPrimm = tBif + .3                            # Primm se hunde: el foco pasa al puesto antes de los 25 años
    CERCA = [[.3925, .7478], [.4010, .7488], [.4095, .7497]]          # del borde este de Primm a la bandera: «cerca»
    LUCY_FLECHA = [.4027, .7312, 1.151]   # punto s = .97 de la flecha de vuelta (bezier de capaFlecha con curva -.14, alto 1 +
                                          # 1,6·sin πs): la pegatina de Lucy va montada ENCIMA de la punta que aterriza
    # anclas de las caras: resueltas con la cámara y el tamaño real de cada pegatina (_dirigir/T3_rnc_tres/resolver.py; hud.py
    # pega la pegatina «cb» 30 px por encima del ancla) y comprobadas cuadro a cuadro (cajas_hud.py): ninguna pisa a otra ni
    # al contador/aviso ni sale del cuadro. Rodríguez arriba-izq., el ranger arriba-der., Biff abajo-der., el Necrófago a la
    # izquierda y Lucy sobre la punta de la flecha de vuelta, a la derecha del Necrófago.
    CARA_ROD, CARA_RAN = [.3773, .7395, 2.4], [.413, .7755, 2.8]              # pegatina centrada ≈ (520, 285) y (1480, 265)
    CARA_BIFF, CARA_NECRO = [.3952, .7888, 2.2], [.3739, .7181, 2.0]          # ≈ (1460, 730) y (380, 400)
    XY_CONT = (6, 72)                                # contador arriba a la IZQUIERDA (esquina sup. izq., anc="lt"): a la
                                                     # derecha tapaba los anillos ★ y a Biff; aquí hereda el hueco de Rodríguez
    toma("T3_rnc_tres", g0, g1,
         [MAPA()]
         + LOSA(PRIMM_POL, [(tPri - .1, bajaPrimm)], elev=.8, grosor=.45, brillo=FOSFORO)
         + [ruta(CERCA, tQue, .7, color=AMBAR, ancho=.32, guion=.5, hueco=.3, puntaColor="rgba(255,214,120,1)",
                 puntaColor2="rgba(255,170,40,0)"),
            dict(tipo="bandera", u=PUESTO[0], v=PUESTO[1], alto=2.4, color="#e0a83a", orla="#7a2a1a", giro=-40,
                 t0=round(tPue - .15, 3), ancla="bandera_rnc"),
            polvo(tPue - .1, .7, u=PUESTO[0], v=PUESTO[1], radio=.006, n=16, trozos=0, tam=.6, vel=.45, sube=.5, color="#c9a05a",
                  semilla=13),
            dict(tipo="luces", ruta=[ROD, RAN, BIFF], paso=50, tam=.9, t0=round(tTre, 3), dur=.5,
                 nucleo="rgba(255,214,120,1)")]
         + [nova(t, p, radio=.9, color=AMBAR, cada=1.1, intensidad=22) for t, p in ((tRod, ROD), (tRan, RAN), (tBif, BIFF))]
         + [dict(tipo="anillos_puesto_t3", u=PUESTO[0], v=PUESTO[1], n=25, r0=.3, paso=.075, ancho=.035, color=AMBAR,
                 t0=round(tVei + .2, 3), dur=1.2, ritmo="eo", diana=_l3(tVen), colorDiana=ROJO, cierra=.8, cruz=True, dy=.08,
                 estrella=True),
            nova(tNec, NECRO, radio=1.0, color=FOSFORO, cada=1.1, intensidad=20),
            luz_flash(tVen + .05, PUESTO, color=ROJO, pico=180, y=3),
            flecha(PUESTO, HACIA_LEGION, tPos - .1, ROJO, dur=1.3, ancho=.9, arco=2.2, curva=-.1, oro="#ff9a8a", borde="#1a0302"),
            flecha(HACIA_LEGION, NECRO, tCam - .15, "#58c46a", dur=.9, ancho=.6, arco=1.6, curva=-.14, oro="#c8ffd0",
                   borde="#03160a"),
            nova(tLuc, NECRO, radio=1.1, color="#c8ffd0", cada=1.2, intensidad=20)],
         [cam(g0, .366, .744, 15.5, 54, -12), cam(tQue + .9, .377, .7455, 12.8, 56, -22),
          cam(tRod - .5, .395, .747, 12.2, 58, -35), cam(tVei - .1, .405, .7485, 11.6, 60, -48),
          cam(tNec - .1, .4085, .749, 13.8, 57, -58), cam(g1, .415, .7495, 17.5, 52, -70)],
         hud=[dict(tipo="zona", t=g0 + .2, texto="PRIMM · MOJAVE SUR"), dict(tipo="anio", t=g0 + .2, valor=2296),
              dict(tipo="marcador", ancla="primm", t0=tPri + .1, t1=bajaPrimm + .3, titulo="PRIMM", sub="sur del Mojave",
                   lado="arriba"),
              dict(tipo="marcador", ancla="bandera_rnc", t0=tPue + .3, t1=tRod - .2, titulo="PUESTO DE LA RNC",
                   sub="cerca de Primm", color=AMBAR, lado="arriba"),
              dict(tipo="pegatina", slug="c2_rodriguez", ancla="cara_rod", t0=tRod, t1=tVei - .1, tam=230, giro=-4,
                   titulo="CAPITANA RODRÍGUEZ"),
              dict(tipo="pegatina", slug="c2_ranger_cara", ancla="cara_ran", t0=tRan, t1=tVei - .1, tam=230, giro=3,
                   titulo="UN RANGER"),
              dict(tipo="pegatina", slug="c2_biff", ancla="cara_biff", t0=tBif, t1=tNec - .3, tam=250, giro=-2, titulo="BIFF"),
              dict(tipo="contador", t0=tVei, t1=tNec - .3, de=0, a=25, etiqueta="AÑOS EN EL MISMO PUESTO", xy=XY_CONT, anc="lt"),
              dict(tipo="pegatina", slug="c1_necrofago", ancla="cara_necro", t0=tNec, t1=g1, tam=250, giro=-3,
                   titulo="EL NECRÓFAGO"),
              dict(tipo="aviso", t0=tLeg - .1, t1=g1, texto="POSICIÓN VENDIDA A LA LEGIÓN", xy=(1200, 110),
                   anc="lt"),
              dict(tipo="pegatina", slug="c2_lucy", ancla="lucy", t0=tLuc, t1=g1, tam=230, giro=4, titulo="LUCY")],
         desenfoque=[[g0, 7], [tPri, 8], [tVei, 9], [tNec, 8.5], [g1, 8]],
         estrella=["«veinticinco años en el mismo puesto» → 25 anillos de crecimiento brotan uno por año alrededor de la bandera "
                   "de la RNC (contador 0 → 25) → principio 6",
                   "«vende su posición» → los mismos 25 anillos se cierran en una diana roja con cruz de mira y del centro sale la "
                   "flecha roja hacia la Legión → principio 5"],
         anclas=anclas(primm=PRIMM_C + [1.4], cara_rod=CARA_ROD, cara_ran=CARA_RAN, cara_biff=CARA_BIFF,
                       cara_necro=CARA_NECRO, lucy=LUCY_FLECHA))
    # revisión antes del render (3-dic, hallazgo 45, R35/U13: la traición es un suceso): en «a cambio de Lucy» la toma se
    # aparta y se ve el clip REAL de debajo (scene-026 = FVn1ZWOPcio ≈ 43 s: Lucy entre legionarios), que ya no vuelve a la
    # toma: la ventana llega al final (g1) y el clip sigue solo en la secuencia. La flecha de vuelta y la cara de Lucy quedan
    # debajo (las tapa el plano real de Lucy en manos de la Legión).
    VENTANAS["T3_rnc_tres"] = [[round(tCam - .25, 3), round(g1, 3), "scene-026"]]


_t3()


# ======================================================================= T4 · garras_quarry (c3_3: «Hay cuatro. … Ahora, garras mortales.»)
# Papel Pip-Boy + losas, SIN 3D grande (la frase es dónde + de dónde vinieron + un cambio de dueño). El Strip sube en losa y
# «Hay cuatro» la RASGA con 4 zarpazos (contador 0→4); el HUD lleva a Freeside (Atomic Wrangler, Shotgun Jeff con la cara);
# la cámara baja a la cantera (losa de Quarry Junction) y 4 rastros de garra suben por la I-15 hasta el Strip (ESQUEMA, lo
# dice el aviso). ★ «cambio de gerencia»: placas de facción que se ESTAMPAN sobre el Strip una tras otra (RNC ámbar → Legión
# roja → robots cian → garras ácido, colores §9.1), cada una con el emblema REAL de su gerente en la misma esquina, junto a
# la placa (bandera de la RNC, estandarte de la Legión, Securitrón, garra mortal), y el zarpazo grande remata «mortales».
# Tinte de facción .4 (§6: .3-.5; el color también se lee por el glow y el polvo). Contornos medidos en
# mapas/mojave_pip.jpg (atlas/_dirigir/T4_garras_quarry): STRIP = la manzana entre el borde este de la I-15, la calle de la
# puerta norte y las calles del sur y del este (contiene el Lucky 38); QJ = el tajo escalonado de la cantera, trazado a mano.
T4_STRIP = [[.4712, .2585], [.5100, .2585], [.5100, .3195], [.4712, .3195]]
T4_QJ = [[.418, .503], [.430, .4995], [.445, .503], [.458, .507], [.470, .511], [.476, .519], [.474, .530], [.465, .538],
         [.452, .545], [.437, .549], [.424, .547], [.415, .539], [.411, .527], [.412, .514]]
# eje de la I-15 medido en el papel, de la salida de la cantera (sur) a la altura del Strip (norte)
T4_I15 = [[.4988, .520], [.5009, .516], [.502, .512], [.5008, .504], [.5004, .5], [.5011, .484], [.5013, .472], [.4973, .464],
          [.4944, .456], [.4859, .448], [.4802, .44], [.4767, .432], [.4739, .424], [.4718, .416], [.4699, .408], [.4688, .4],
          [.4684, .392], [.4682, .384], [.468, .376], [.4679, .368], [.4678, .36], [.4678, .352], [.4676, .344], [.4677, .336],
          [.4675, .328], [.4673, .32], [.467, .312], [.4669, .308], [.4672, .304]]
T4_RUTA = [[.452, .523], [.468, .5205], [.484, .5195]] + T4_I15 + [[.476, .300], [.484, .297], [.489, .295]]


def _t4_desplaza(pts, d):
    """la polilínea desplazada `d` unidades de mapa en perpendicular (+ = a la derecha del avance): un rastro por garra."""
    P_ = np.array(pts, float) * 100.0
    out = []
    for i in range(len(P_)):
        a, b = P_[max(i - 1, 0)], P_[min(i + 1, len(P_) - 1)]
        t = (b - a) / max(np.hypot(*(b - a)), 1e-9)
        q = P_[i] + np.array([-t[1], t[0]]) * d
        out.append([round(float(q[0]) / 100, 4), round(float(q[1]) / 100, 4)])
    return out


def _t4_zarpazo(t0, u, v, giro, largo=1.5, ancho=.55, n=3, dur=.2, fin=None, semilla=7, **kw):
    """capa nueva `zarpazo_t4` (atlas.js, capaZarpazoT4): n tajos de garra que rasgan lo que haya debajo."""
    c = dict(tipo="zarpazo_t4", u=u, v=v, giro=giro, largo=largo, ancho=ancho, n=n, t0=round(t0, 3), dur=dur, color=ACIDO,
             semilla=semilla)
    if fin:
        c["op"] = [[fin, 1], [fin + .5, 0]]
    c.update(kw)
    return c


def _t4_placa(t, e, color, fin=None):
    """★ placa de facción que CAE sobre el Strip y se estampa (rebote corto, polvo del color); se apaga en `fin`.
    El glow se compensa con brilloK (eMax es la altura de la caída) y destella al pegar."""
    alto = e + 1.6
    bk = alto / e
    c = dict(tipo="losa", poligono=T4_STRIP, grosor=.45, canto="#04200c", tinte=color, tinteK=.4, brillo=color, brilloAncho=1.3,
             elev=[[t - .02, alto], [t + .14, e + .55], [t + .24, e], [t + .34, e + .1], [t + .46, e]],
             op=[[t - .12, 0], [t - .02, 1]] + ([[fin, 1], [fin + .25, 0]] if fin else []),
             brilloK=[[t - .02, 1], [t + .24, bk * 1.8], [t + .9, bk]], estrella=True)
    return [c, polvo(t + .24, .9, poligono=T4_STRIP, n=40, trozos=6, tam=.8, vel=1.1, sube=.6, color=color,
                     semilla=int(t * 13) % 97)]


def _t4():
    k = "c3_3"
    g0, g1 = F(k) - M, E(k) + M
    t_cuatro, t_atomic, t_wrangler = W(k, "cuatro"), W(k, "atomic"), W(k, "wrangler")
    t_shotgun, t_subieron, t_quarry, t_sur = W(k, "shotgun"), W(k, "subieron"), W(k, "quarry"), W(k, "sur")
    t_gerencia, t_rnc, t_legion = W(k, "gerencia"), W(k, "rnc"), W(k, "legion")
    t_robots, t_garras, t_mortales = W(k, "robots"), W(k, "garras"), W(k, "mortales")
    t_strip = g0 + .08

    # --- losas: el Strip (base fósforo, se va bajo la primera placa) y la cantera
    strip = LOSA(T4_STRIP, [(t_strip, None)], elev=.8, brillo=FOSFORO)
    strip[0]["op"] += [[t_rnc + .3, 1], [t_rnc + .5, 0]]
    capas = [MAPA(oscuro=[[t_rnc - .5, 0], [t_rnc, .15]])] + strip
    capas += LOSA(T4_QJ, [(t_quarry, t_sur + .7)], elev=.8, brillo=FOSFORO)
    # ★ placas de gerencia: se estampan en la palabra y la anterior se apaga .3 s después
    capas += _t4_placa(t_rnc, .95, AMBAR, fin=t_legion + .3)
    capas += _t4_placa(t_legion, 1.1, ROJO, fin=t_robots + .3)
    capas += _t4_placa(t_robots, 1.25, CIAN, fin=t_garras + .3)
    capas += _t4_placa(t_garras, 1.4, ACIDO)

    # --- «Hay cuatro»: cuatro zarpazos rasgan la cara del Strip, al ritmo del contador 0→4
    for i, (u, v, gr) in enumerate([(.482, .275, -40), (.500, .281, -55), (.481, .296, -35), (.499, .303, -60)]):
        capas.append(_t4_zarpazo(t_cuatro + .03 + i * .22, u, v, gr, fin=t_subieron + .1, semilla=11 + i))
    # --- Freeside / Atomic Wrangler: latido en el barrio (el bar no está en el mapa del mundo: el nombre va en el HUD)
    capas.append(nova(t_atomic, [.506, .246], t1=t_subieron, radio=1.0, color=FOSFORO, cada=1.2, intensidad=24))
    # --- «subieron de Quarry Junction»: polvo en el tajo y 4 rastros de garra por la I-15 hasta el Strip (ESQUEMA)
    t_rastro = t_quarry + 1.2
    capas.append(polvo(t_rastro, 1.0, u=.452, v=.523, radio=.012, n=30, trozos=8, tam=.8, vel=1.0, sube=.8, color="#4f9a5c",
                       semilla=31))
    for i, d in enumerate((-1.7, -.9, .9, 1.7)):
        capas.append(dict(tipo="zarpas", ruta=_t4_desplaza(T4_RUTA, d), t0=round(t_rastro + .15 * i, 3), dur=3.4, paso=1.6,
                          tam=1.0, color=ACIDO, opMax=.95, op=[[t_rnc - .65, 1], [t_rnc - .05, 0]]))
    capas.append(nova(t_gerencia, [.487, .298], radio=1.3, color=ACIDO, intensidad=28))
    # --- «mortales»: el zarpazo grande cruza la placa nueva de punta a punta
    capas.append(_t4_zarpazo(t_mortales, .4905, .2885, -51, largo=4.4, ancho=1.3, dur=.28, semilla=41,
                             estrella="«garras mortales» → zarpazo grande sobre la placa ácida → principio 2"))

    camara = [cam(g0, .493, .279, 17.5, 56, -16), cam(t_wrangler + .36, .497, .272, 16.5, 57, -10),
              cam(t_subieron - .65, .498, .268, 16, 58, -6),
              cam(t_quarry + .2, .466, .41, 40, 62, 8), cam(t_quarry + 1.6, .447, .521, 13, 55, 18),
              cam(t_sur + .2, .452, .515, 14, 55, 14), cam(t_gerencia - .95, .474, .38, 28, 56, 4),
              cam(t_gerencia + .35, .4905, .280, 15.5, 57, -24), cam(t_legion, .4905, .279, 15, 57, -29),
              cam(t_garras - .4, .4905, .278, 14.4, 58, -33), cam(g1, .4905, .277, 16, 60, -37)]

    hud = [dict(tipo="zona", t=g0, texto="LAS VEGAS · EL STRIP"), dict(tipo="anio", t=g0, valor=2296),
           dict(tipo="contador", t0=t_cuatro - .25, t1=t_atomic + .3, de=0, a=4, etiqueta="garras mortales en el Strip",
                xy=(1480, 200)),
           dict(tipo="marcador", ancla="strip_e", t0=t_cuatro, t1=t_atomic - .05, titulo="EL STRIP", lado="arriba", largo=70),
           dict(tipo="marcador", ancla="freeside", t0=t_atomic, t1=t_subieron, titulo="FREESIDE", sub="Atomic Wrangler",
                lado="arriba", largo=50),
           dict(tipo="pegatina", slug="c3_wrangler", xy=(1480, 330), t0=t_wrangler, t1=t_subieron, tam=300, giro=-4,
                titulo="ATOMIC WRANGLER"),
           dict(tipo="pegatina", slug="c3_jeff_cara", xy=(1540, 720), t0=t_shotgun, t1=t_quarry + .2, tam=250, giro=3,
                titulo="SHOTGUN JEFF · cantinero"),
           dict(tipo="zona", t=t_quarry, texto="QUARRY JUNCTION · LA CANTERA DEL SUR"),
           dict(tipo="marcador", ancla="quarry", t0=t_quarry + .05, t1=t_sur + .7, titulo="QUARRY JUNCTION",
                sub="la cantera del sur", lado="arriba", largo=60),
           dict(tipo="pegatina", slug="c3_quarry", xy=(330, 790), t0=t_quarry + .5, t1=t_sur + 1.0, tam=300, giro=-5,
                titulo="QUARRY JUNCTION"),
           dict(tipo="aviso", t0=t_rastro - .2, t1=t_gerencia - .5, texto="DE LA CANTERA AL STRIP", sub="ruta aproximada",
                xy=(1450, 900)),
           dict(tipo="zona", t=t_gerencia, texto="LAS VEGAS · EL STRIP"),
           dict(tipo="marcador", ancla="strip_e", t0=t_rnc, t1=t_legion - .05, titulo="GERENCIA: RNC", sub="primero",
                color=AMBAR, lado="arriba", largo=70),
           dict(tipo="marcador", ancla="strip_e", t0=t_legion, t1=t_robots - .05, titulo="GERENCIA: LEGIÓN", sub="luego",
                color=ROJO, lado="arriba", largo=70),
           dict(tipo="marcador", ancla="strip_e", t0=t_robots, t1=t_garras - .05, titulo="GERENCIA: ROBOTS",
                sub="un ejército de robots", color=CIAN, lado="arriba", largo=70),
           dict(tipo="marcador", ancla="strip_e", t0=t_garras, t1=g1, titulo="GERENCIA: GARRAS MORTALES", sub="ahora",
                color=ACIDO, lado="arriba", largo=70),
           # ★ el gerente en turno, con su emblema REAL, en la misma esquina junto al canto SE de la placa (cada uno cae con
           # su placa y se va justo antes del siguiente): bandera RNC → estandarte de la Legión → Securitrón → garra mortal
           dict(tipo="pegatina", slug="c2_rnc", xy=(1680, 850), t0=t_rnc, t1=t_legion - .05, tam=200, giro=-5),
           dict(tipo="pegatina", slug="c13_legion", xy=(1680, 840), t0=t_legion, t1=t_robots - .05, tam=190, giro=4),
           dict(tipo="pegatina", slug="c3_securitron", xy=(1680, 800), t0=t_robots, t1=t_garras - .05, tam=230, giro=-4,
                titulo="SECURITRONES"),
           dict(tipo="pegatina", slug="c3_garra", xy=(1680, 860), t0=t_garras + .1, t1=g1, tam=250, giro=-6,
                titulo="GARRA MORTAL"),
           dict(tipo="sello", t0=t_mortales, t1=g1, l1="BAJO NUEVA", l2="GERENCIA", color=ACIDO, xy=(450, 800), giro=-8)]

    toma("T4_garras_quarry", g0, g1, capas, camara, hud=hud,
         anclas=anclas(strip_e=[.5125, .289, 1.5], freeside=[.506, .246, .6], quarry=[.4375, .5127, .6]),
         desenfoque=[[g0, 8], [t_subieron, 8], [t_quarry + .2, 5.5], [t_quarry + 1.6, 7.5], [t_gerencia - .95, 6.5],
                     [t_gerencia + .35, 8], [g1, 8.5]],
         focoRango=.2, dofSano=True, sol=[-40, 70, 30],
         estrella=["«cambio de gerencia» → placas de facción (RNC ámbar, Legión roja, robots cian, garras ácido) que se "
                   "ESTAMPAN una tras otra sobre la losa del Strip, cada una con el emblema real de su gerente al lado "
                   "(bandera RNC, estandarte de la Legión, Securitrón, garra mortal) → principio 6",
                   "«Hay cuatro» / «garras mortales» → zarpazos de garra que rasgan la cara del Strip (4 chicos al ritmo del "
                   "contador y uno grande que remata) → principio 2"])


_t4()


# ======================================================================= T5 · khan_novac (c4_4 · 370.4-381.9 s)
# «La descripción oficial de la temporada los resume así: como las cucarachas, siempre sobreviven. Y ya tienen territorio
#  hasta Los Ángeles, en guerra con la Legión.»
# Dirección (R51, 3-dic; v2 tras el crítico): la manzana REAL de Novac (la celda del mapa entre la carretera del motel y la
# Hwy 95, sacada con _dirigir/T5_khan_novac/_contorno.py) sube con glow ÓXIDO (Khan) y la bandera Khan DEL JUEGO se levanta
# encima; con «cucarachas» la losa se alza como una piedra y debajo bullen ★ radcucarachas; con «siempre» la piedra cae de
# golpe y las deja patas arriba; con «sobreviven» se enderezan y huyen HACIA la cámara; con «territorio» la ★ plaga corre
# por las carreteras REALES del mapa (cruce del motel → Nipton Road → I-15 por el Mojave Outpost), sale del mapa y llega a
# Los Ángeles, donde se clava otra bandera Khan sobre su mancha; con «guerra» llegan las flechas rojas de la Legión desde el
# vacío del SE y con «Legión» cae su pendón.
# Cámara = CONTRAPLANO de T2 (que sale por la misma Long 15 mirando al NO desde el SE, giro 72→34, con la ciudad arriba a
# la izquierda): aquí Novac de perfil desde el OESTE (giro −84, mirando al este; sol del SSO de lado para que la sombra
# cuente el hueco bajo la piedra) y, con «sobreviven», la cámara RETROCEDE delante de la ola por el eje de la huida (rumbo
# SO ≈ giro −65: travelling hacia atrás, no barrido lateral), girando en sentido CONTRARIO a T2-T4 (−84 → −55, ≤ 9°/s).
# Llega al plano final con «territorio» y la plaga BAJA por la I-15 HACIA la cámara: Los Ángeles queda en PRIMER PLANO
# abajo al centro, sobre lo negro (fuera del mapa), con la esquina SO del Mojave detrás y encima (la punta del mapa apunta
# a la cámara). Sin 3D grande (la losa no pasa de 2.4).
T5_POL = [[.6272, .6781], [.6205, .6928], [.6158, .7258], [.6233, .7354], [.6384, .7398], [.6332, .7326], [.6311, .7251],
          [.6311, .716], [.6355, .7025], [.6379, .6817], [.6366, .6815], [.6358, .6856], [.6355, .6807]]
T5_LA = [-.12, 1.06]          # Los Ángeles FUERA del mapa, al SO por la I-15 (más cerca que FUERA["los_angeles"] para que
                              # quepa con la esquina del Mojave; el marcador dice «fuera del mapa»)
T5_RUTA = [[.6200, .6950], [.6219, .6863], [.6256, .6750], [.6194, .6731], [.6131, .6719], [.6110, .6838], [.6098, .6925],
           [.6069, .7000], [.6013, .7063], [.5938, .7106], [.5881, .7163], [.5850, .7225], [.5813, .7300], [.5769, .7375],
           [.5731, .7431], [.5675, .7463], [.5619, .7500], [.5581, .7563], [.5569, .7650], [.5563, .7713], [.5559, .7888],
           [.5503, .7963], [.5488, .8100], [.5478, .8300], [.5465, .8325], [.5338, .8326], [.5206, .8333], [.5166, .8369],
           [.5153, .8438], [.5141, .8538], [.5135, .8650], [.5133, .8731], [.5115, .8798], [.5075, .8838], [.5013, .8850],
           [.4950, .8835], [.4867, .8831], [.4681, .8805], [.4548, .8783], [.4097, .8786], [.3964, .8757], [.3831, .8677],
           [.3698, .8605], [.3566, .8534], [.3512, .8526], [.3459, .8605], [.3380, .8698], [.3300, .8765], [.3066, .8911],
           [.2830, .9064], [.2616, .9211], [.2409, .9357], [.2205, .9494], [.2000, .9680], [.1700, .9950], [.0800, 1.0300],
           T5_LA]                 # carreteras medidas sobre mojave_pip (_dirigir/T5_khan_novac/_q12.jpg, _q34.jpg)
T5_MANCHA = [[round(T5_LA[0] + .064 * (1 + .13 * math.sin(3 * a + .6) + .07 * math.sin(5 * a + 1.9)) * math.cos(a), 4),
              round(T5_LA[1] + .05 * (1 + .13 * math.sin(3 * a + .6) + .07 * math.sin(5 * a + 1.9)) * math.sin(a), 4)]
             for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)]   # territorio Khan: mancha orgánica, no un círculo
T5_PENDON = [-.035, 1.118]    # campamento de la Legión frente a la mancha (viene del SE)
T5_KHAN = f"{R}/atlas/tex/khan_pano.png"   # paño de Nv_greatkhanflag.png sin la franja del palo (ver preparación)



def _t5():
    g0, g1 = F("c4_4") - M, E("c4_4") + M
    tLa, tOf, tRes = F("c4_4"), W("c4_4", "oficial"), W("c4_4", "resume")
    tComo, tSie, tSob = W("c4_4", "como"), W("c4_4", "siempre"), W("c4_4", "sobreviven")
    tY, tTer, tAng = W("c4_4", "y"), W("c4_4", "territorio"), W("c4_4", "angeles")
    tGue, tLeg = W("c4_4", "guerra"), W("c4_4", "legion")
    tCae = tSie + .02                 # la piedra toca el papel
    tNido = tComo + .12               # asoman las radcucarachas
    tOla = tSob + .17                 # la plaga sale de Novac…
    dOla = tAng - .1 - tOla           # …y llega a Los Ángeles con «Ángeles»
    capas = [
        MAPA(),
        # 1) la manzana de Novac: sube (370.4), se alza como piedra con «como las cucarachas», cae con «siempre», se esconde
        dict(tipo="losa", poligono=T5_POL, grosor=.45, tinteK=.03, canto="#04200c", brillo=OXIDO, brilloAncho=1.1,
             elev=[[tLa - .1, 0], [tLa + .7, .8], [tComo - .05, .8], [tComo + .8, 2.4], [tSie - .2, 2.4], [tCae, .2],
                   [tCae + .1, .34], [tCae + .24, .25], [tSob + .75, .25], [tSob + 1.5, 0]],
             sale=[[tLa - .2, 0], [tLa + .25, 1], [tSob + .75, 1], [tSob + 1.45, 0]],
             op=[[tLa - .2, 0], [tLa - .1, 1], [tSob + 1.3, 1], [tSob + 1.55, 0]],
             brilloK=[[tLa, 3], [tComo, 3], [tComo + .8, 1], [tSie - .2, 1], [tCae, 4], [tSob + 1.5, 4]]),
        polvo(tLa, .8, poligono=T5_POL, n=30, trozos=0, tam=.7, vel=.6, sube=.5, color="#4f9a5c", semilla=5),
        polvo(tComo + .1, .7, poligono=T5_POL, n=18, trozos=12, tam=.55, vel=.35, sube=.25, color="#4f9a5c", semilla=13),
        polvo(tCae, .3, poligono=T5_POL, n=64, trozos=16, tam=1.2, vel=2.2, sube=.6, vida=1.6, color="#5fae6a", semilla=19),
        # 2) Los Ángeles (fuera del mapa): la mancha Khan
        dict(tipo="region", poligono=T5_MANCHA, color=OXIDO, borde="#ffb27a", opMax=.2, suma=True, segs=60,
             op=[[tAng - .35, 0], [tAng + .25, 1]]),
        # 3) la ola por las carreteras reales
        ruta(T5_RUTA, tOla, dOla, color="#ff9a5c", ancho=.5, borde="#2a1206", puntaColor="rgba(255,190,140,1)",
             puntaColor2="rgba(224,123,57,0)"),
        # ★ las radcucarachas: nido bajo la piedra (salen, el golpe las tumba, se enderezan y huyen al OSO, HACIA la cámara)…
        dict(tipo="radcucarachas_t5", poligono=T5_POL, n=16, t0=tNido, vel=2.1, tam=1.25,
             vuelca=[round(tCae + .01 - tNido, 3), round(tSob - tNido, 3)], rumbo=[-1, .55], velHuye=3.4,
             op=[[tY + .1, 1], [tY + .6, 0]], semilla=7, estrella=True),
        # ★ …y la plaga que cruza el Mojave hasta Los Ángeles (las últimas se quedan)
        dict(tipo="radcucarachas_t5", ruta=T5_RUTA, paso=2.2, lado=1.3, t0=tOla, dur=round(dOla, 3), vida=1.5, quedan=14,
             vel=3.2, tam=1.5, semilla=31, estrella=True),
        # 4) banderas Khan (textura del juego), de cara a la cámara: sobre la losa con «resume» (sube y baja con ella) y en
        #    Los Ángeles, en el lado este de la mancha (deja sitio al rótulo, que va al NNO = a la izquierda en este plano)
        dict(tipo="estandarte", textura=T5_KHAN, u=.625, v=.712, giro=-80, alto=3.2, ancho=1.6, largo=1.85, colorRollo="#3a2414",
             t0=tRes - .3, dur=1.0),
        dict(tipo="estandarte", textura=T5_KHAN, u=T5_LA[0] + .04, v=T5_LA[1] - .004, giro=-52, alto=4.4, ancho=2.2, largo=2.55,
             colorRollo="#3a2414", t0=tAng - .3, dur=.9),
        # 5) «en guerra con la Legión»: flechas rojas desde el vacío del SE, respuesta Khan y el pendón que cae y se clava
        flecha([.03, 1.165], [T5_LA[0] + .035, T5_LA[1] + .014], tGue - .05, ROJO, dur=.7, ancho=1.3, arco=5, curva=-.1),
        flecha([-.05, 1.185], [T5_LA[0] + .012, T5_LA[1] + .03], tGue + .12, ROJO, dur=.7, ancho=1.3, arco=4.5, curva=.12),
        polvo(tGue + .65, .3, u=T5_LA[0] + .035, v=T5_LA[1] + .014, radio=.012, n=18, trozos=6, tam=.9, vel=1.4, sube=.4,
              color="#c86a3a", semilla=41),
        polvo(tGue + .82, .3, u=T5_LA[0] + .012, v=T5_LA[1] + .03, radio=.012, n=18, trozos=6, tam=.9, vel=1.4, sube=.4,
              color="#c86a3a", semilla=43),
        flecha([T5_LA[0] - .004, T5_LA[1] + .004], [T5_PENDON[0] - .006, T5_PENDON[1] - .004], tGue + .3, OXIDO, dur=.6,
               ancho=1.0, arco=3.5, curva=.1),
        dict(tipo="pendon", u=T5_PENDON[0], v=T5_PENDON[1], alto=4.6, t0=tLeg - .2, cae=.45, giro=-30, inclina=6,
             color="#a63c0a", orla="#d8a63a", emblema=f"{R}/pegatinas/c13_legion.png", haloColor="rgba(255,70,40,1)",
             intensidad=[[tLeg + .35, 0], [tLeg + .7, .35]]),
        polvo(tLeg + .25, .3, u=T5_PENDON[0], v=T5_PENDON[1], radio=.01, n=24, trozos=8, tam=1.0, vel=1.6, sube=.5,
              color="#c86a3a", semilla=47),
    ]
    # contraplano: de perfil desde el OESTE (casi quieta mientras pasa lo de la piedra: −84 → −76 en 6 s) y con «sobreviven»
    # retrocede delante de la ola por el eje de la huida (u,v y dist a la vez: travelling hacia atrás) y gira ≤ 10°/s en el
    # sentido contrario a T2-T4 (−76 → −60); con «territorio» ya está en el plano final y la ola baja HACIA ella por la
    # I-15; acaba con un empuje lentísimo (≈ 0,6 u/s, −60 → −55) con Los Ángeles en primer plano
    cam_ = [cam(g0, .627, .709, 15, 50, -84), dict(cam(tRes, .627, .709, 13.5, 48, -82), y=.4),
            dict(cam(tComo, .627, .71, 13.5, 46, -80), y=1.9), dict(cam(tSie, .626, .71, 13.5, 46, -78), y=2.4),   # 3-dic: más alta y
            # un poco más lejos: con la piedra alzada (2,4) la bandera Khan quedaba bajo las pestañas del Pip-Boy
            dict(cam(tSob, .62, .714, 14, 47, -76), y=.3), cam(tY + .18, .33, .865, 42, 48, -67),
            cam(tTer + .4, .005, 1.003, 63, 46, -60), cam(tAng, -.008, 1.008, 63, 46, -58), cam(g1, -.025, 1.015, 62, 46, -55)]
    toma("T5_khan_novac", g0, g1, capas, cam_, sol=[-12, 70, 50], desenfoque=[[g0, 7], [tComo, 8], [tSob, 8], [tTer, 6], [g1, 6]],
         focoRango=.2,
         anclas=anclas(novac=[.6285, .6745, .7], la=[T5_LA[0] - .038, T5_LA[1] - .03, .6]),   # «la»: NNO de LA, dentro de la mancha
         estrella=["«cucarachas» → la losa de Novac se alza como una piedra y debajo bullen radcucarachas 3D → principio 1",
                   "«siempre sobreviven» → la piedra cae de golpe, quedan patas arriba pataleando y se enderezan → principio 6",
                   "«territorio hasta Los Ángeles» → la plaga corre por las carreteras reales y sale del mapa hasta Los Ángeles → principio 8"],
         hud=[dict(tipo="anio", t=g0 + .05, valor=2296),
              dict(tipo="zona", t=g0 + .05, texto="NOVAC"),
              dict(tipo="aviso", t0=tOf - .45, t1=tComo - .1, texto="DESCRIPCIÓN OFICIAL · TEMPORADA 2",
                   sub="«como una radcucaracha, siempre parecen sobrevivir»", xy=(560, 190)),
              dict(tipo="marcador", ancla="novac", t0=tLa + .45, t1=tSob + .3, titulo="NOVAC", sub="la ocupa una banda Khan",
                   color=OXIDO, lado="abajo"),
              dict(tipo="sello", t0=tSob + .05, t1=tY + .5, l1="SIGUEN VIVOS", l2=None, color=OXIDO, xy=(1460, 300), giro=-7),
              dict(tipo="zona", t=tY, texto="DE NOVAC A LOS ÁNGELES"),   # Bahnschrift no trae «→»
              dict(tipo="marcador", ancla="la", t0=tAng + .15, t1=g1, titulo="LOS ÁNGELES", sub="territorio Khan · fuera del mapa",
                   color=OXIDO, lado="arriba"),
              dict(tipo="sello", t0=tGue + .05, t1=g1, l1="EN GUERRA", l2="con la Legión", color=ROJO, xy=(430, 835), giro=-6)])


_t5()


# ======================================================================= T6 · el MENSAJERO: de la tumba a la cama, ocho días en coma
# Voz (c6_1): «…cuando Benny le dispara al Mensajero el once de octubre, Y DESPIERTAS EN LA CASA DEL DOCTOR MITCHELL EL
# DIECINUEVE, A LAS OCHO DE LA MAÑANA. OCHO DÍAS EN COMA.» VENTANA de la idea: W(c6_1, 'despiertas') − .3 → E(c6_1).
# Antes de la toma, el clip real de Benny sacando la pistola (scene-054, BxOiVxTB0KY 260) sobre «Benny le dispara al
# Mensajero el once de octubre»; la toma entra en «despiertas» y cuenta DÓNDE (de la tumba a la cama hay un paseo) y CUÁNTO
# (8 días). Después, el clip real de Goodsprings sobre «En la serie, Goodsprings no sale ni una vez» (scene-055, efectos).
# Modo: papel ORIGINAL del Pip-Boy de cerca, inclinado y con desenfoque; sin 3D grande ni losa (Goodsprings es un punto del
# mapa, no una zona con contorno). Puntos medidos en mapas/lugares.json (Map:FNV_World_Map): cementerio .3555, .5264 ·
# Goodsprings .3342, .5668 (4,6 u al SSO). La casa de Doc Mitchell no tiene marcador propio en el mapa del mundo: está
# DENTRO del pueblo y se ancla al marcador de Goodsprings (no se inventa otro punto).
# Dirección por frase:
# (fundido, de noche) el mapa apagado sobre el cementerio; el marcador «CEMENTERIO DE GOODSPRINGS · 11 OCT» lo enmarca ·
# «despiertas» → ★ un trazo de ELECTROCARDIOGRAMA de fósforo se levanta sobre la tumba y corre hacia el pueblo a velocidad
# constante, como la línea de un monitor: 8 latidos (uno por día) y su sombra en el suelo · «casa» → la casa se marca en el
# pueblo, donde acabará el trazo, y abajo a la izquierda la fecha rueda 11 → 19 de octubre de 2281 · «Mitchell» → su CARA al
# lado de la casa · «diecinueve» → el 8.º latido, el ALTO, estalla sobre la casa con un ping verde y la fecha cae en 19:
# despiertas · «a las ocho de la mañana» → ★ AMANECE en la pantalla: el mapa apagado se enciende y el reloj del Pip-Boy marca
# 08:00 · «Ocho días en coma» → los 8 latidos se encienden uno por uno, de la tumba a la cama (la cuenta), y en «coma» se
# estampa el sello «8 DÍAS / EN COMA». La cámara mira el trazo de lado (perpendicular a la línea tumba → casa: la tumba a la
# izquierda, la cama a la derecha), lo acompaña mientras se dibuja y se aparta despacio girando un poco.
T6_CEM, T6_GS = L["goodsprings_cemetery"], L["goodsprings"]          # [.3555, .5264] · [.3342, .5668]
T6_FOTO = [round(T6_GS[0] + .32 * (T6_GS[0] - T6_CEM[0]), 4), round(T6_GS[1] + .32 * (T6_GS[1] - T6_CEM[1]), 4)]  # tras la casa


def _t6_mira(f, q):
    """objetivo de cámara a la fracción f de la línea tumba → casa, corrido q unidades «hacia el fondo» (ESE, lejos de la
    cámara: el trazo baja en el cuadro y deja aire arriba para sus latidos)."""
    return [round(T6_CEM[0] + f * (T6_GS[0] - T6_CEM[0]) + q * .00883, 4), round(T6_CEM[1] + f * (T6_GS[1] - T6_CEM[1]) + q * .00469, 4)]


t6De = W("c6_1", "despiertas")                                          # «y DESPIERTAS»: entra la toma y arranca el monitor
t6Ca, t6Mi = W("c6_1", "casa"), W("c6_1", "mitchell")                    # «la CASA del doctor MITCHELL»
t6Di = W("c6_1", "diecinueve")                                          # «el DIECINUEVE»: latido alto + la fecha en 19
t6Oc, t6Ma = W("c6_1", "ocho"), W("c6_1", "mañana")                      # «a las OCHO de la MAÑANA»
t6O8, t6Co = W("c6_1", "ocho", 1), W("c6_1", "coma")                     # «OCHO días en COMA»
t6g0, t6g1 = t6De - .3 - M, E("c6_1") + M                               # la VENTANA de la idea, con el margen del fundido
t6_lat = t6De
t6_dur = round((t6Di - t6De) / .92, 3)                                  # el latido 8 (s = .92) cae justo en «diecinueve»
t6_big = t6_lat + .92 * t6_dur
t6capas = [MAPA(oscuro=[[t6g0, .45], [t6Oc - .1, .45], [t6Ma + .3, 0]]),     # ★ de noche (la del disparo) → amanece «a las ocho»
         # ★ «despiertas… el diecinueve… Ocho días en coma» → el monitor de la tumba a la cama: 8 latidos, el último alto
         dict(tipo="latido_t6", de=T6_CEM, a=T6_GS, t0=t6_lat, dur=t6_dur, t=t6O8, paso=.15, cada=1.0, latidos=8, alto=1.05,
              altoFin=2.3, dy=.45, ancho=.055, color=FOSFORO, encara=.5, resto=.42, sombra=.45, estrella=True),
         nova(t6_big - .02, T6_GS, radio=1.7, color=FOSFORO, intensidad=26)]                        # despiertas: ping en la casa
t6cam = [dict(t=t6g0, **dict(zip("uv", _t6_mira(.22, 1.0))), dist=9.6, incl=58, giro=-111),           # la tumba a la izquierda
       dict(t=t6Di, **dict(zip("uv", _t6_mira(.44, 1.25))), dist=11.0, incl=56, giro=-115),         # acompaña al trazo
       dict(t=t6Oc, **dict(zip("uv", _t6_mira(.50, 1.3))), dist=11.6, incl=55, giro=-117),          # el trazo entero, de lado
       dict(t=t6g1, **dict(zip("uv", _t6_mira(.58, 1.45))), dist=13.2, incl=53, giro=-121)]          # se aparta despacio
t6hud = [dict(tipo="zona", t=t6g0, texto="GOODSPRINGS"), dict(tipo="anio", t=t6g0, valor=2281),
       dict(tipo="marcador", ancla="cementerio", t0=t6g0 + .15, t1=t6O8 + .1, titulo="CEMENTERIO DE GOODSPRINGS",
            sub="11 OCT · EL DISPARO", lado="arriba", largo=230),      # alto: por encima de los latidos
       dict(tipo="marcador", ancla="casa", t0=t6Ca - .05, t1=t6g1, titulo="CASA DEL DOCTOR MITCHELL", sub="19 OCT · DESPIERTAS",
            lado="abajo", largo=80),
       # rueda .2-1.4 s tras t0 (mg_fo.contador): entra tras la casa y cae en 19 con «diecinueve» y el latido alto
       dict(tipo="contador", t0=t6Di - 1.38, t1=t6Oc - .12, de=11, a=19, etiqueta="OCTUBRE DE 2281", unidad="", xy=(470, 860)),
       dict(tipo="pegatina", slug="c6_mitchell", ancla="foto", t0=t6Mi - .05, t1=t6g1, tam=280, giro=4, titulo="DOC MITCHELL"),
       dict(tipo="aviso", t0=t6Oc - .1, t1=t6O8 + 1.15, texto="08:00 A. M.", sub="19 de octubre de 2281", xy=(510, 860)),
       dict(tipo="sello", t0=t6Co, t1=t6g1, l1="8 DÍAS", l2="EN COMA", color=FOSFORO, xy=(560, 330), giro=-7, escala=.9)]
t6hud = [{k: round(v, 3) if isinstance(v, float) else v for k, v in h.items()} for h in t6hud]
toma("T6_mensajero", t6g0, t6g1, t6capas, t6cam, hud=t6hud, sol=[40, 70, 15], desenfoque=[[t6g0, 7], [t6Oc, 7.5], [t6g1, 8.5]],
     focoRango=.22,
     estrella=["«despiertas… el diecinueve… Ocho días en coma» → un monitor de latido de fósforo se levanta sobre la tumba y "
               "corre hasta la cama: 8 latidos, uno por día, el último alto en «diecinueve» (despiertas); en «Ocho» se "
               "encienden uno por uno → principio 1 (el sustantivo concreto se vuelve objeto)",
               "«a las ocho de la mañana» → la noche del disparo se levanta: el mapa apagado del Pip-Boy se enciende en su "
               "sitio mientras el reloj marca 08:00 → principio 6 (el estado cambia en su sitio)"],
     anclas=anclas(cementerio=[*T6_CEM, .45], casa=[*T6_GS, .45], foto=[*T6_FOTO, .45]))


# ======================================================================= T7 · presa_bola (c7_2 + c7_3 · 535.5-556.1 s)
# «¿Y en la serie? Nada. La presa solo aparece en un cartel borroso y dentro de una bola de nieve. Nadie dice quién la
#  controla en dos mil doscientos noventa y seis. Lo más cerca es el Campamento McCarran, en los créditos del cuarto
#  episodio: la RNC contra la Legión, con esqueletos en el suelo.»
# Dirección (R51, 3-dic). Viene de los 4 desenlaces del término (c7_1) y de la foto aérea de la presa (pv c7_presa).
# · «¿Y en la serie?» → papel de cerca, desde el SSO con el lago Mead al fondo; ping de radar sobre la presa.
# · «Nada» → marcador PRESA HOOVER «en la serie: nada».
# · «La presa» → la losa con el contorno REAL de la presa (coronamiento + cañón con la central, medido sobre el 6K con
#   _dirigir/T7_presa_bola/_contorno_presa2.py) sube con glow de fósforo.
# · «un cartel borroso» → (revisión antes del render, 3-dic: SÍ hay cuadro real) FTV S2E5 Still 075 de la Fallout Wiki:
#   el cartel borroso detrás de Fisto (la wiki: «a blurred billboard … Hoover Dam»), pegatina grande «CARTEL BORROSO ·
#   EPISODIO 5»; en «bola» la releva en el mismo sitio la bola de nieve real de la consola de House (ep. 7).
# · «dentro de una bola de nieve» → ★ la losa se suelta del papel, vuela en arco, se encoge y se posa en una peana que
#   brota del mapa; alrededor crece una bola de cristal (capa nueva `bola_nieve_t7`). Con «nieve» la bola se SACUDE y la
#   nieve sube en remolino. Marcador BOLA DE NIEVE «episodio 7».
# · «Nadie dice quién la controla» → ★ (integración 3-dic, sugerencia fuerte de la crítica: que no sea la 3.ª vez que 4
#   facciones desfilan en un mismo punto, como T1 y T4) el asta del coronamiento, dentro de la bola, está VACÍA desde que
#   brota; los 4 desenlaces del término de antes (RNC «Nadie», Legión «dice», House «quién», tú «la») nacen como medallones
#   que GIRAN alrededor de la bola sin posarse nunca, y en «controla» se alejan y se apagan: el asta sigue vacía. Aviso
#   «¿QUIÉN LA CONTROLA?» · «en 2296 nadie lo dice».
# · «Lo más cerca» → la cámara se aleja y salta al NO sobre el papel (la bola queda atrás, desenfocada); ping ámbar en
#   McCarran antes de llegar.
# · «el Campamento McCarran, en los créditos del cuarto episodio» → marcador ámbar y el cuadro REAL de esos créditos
#   (CampMcCarran FOTV.png, image2 de la infobox: la terminal con su letrero y los muertos de las dos facciones).
# · «la RNC contra la Legión» → flecha ámbar que sale del campamento hacia el este en «RNC» y flecha roja que llega del
#   este en «Legión»; chocan en el borde del campamento (polvo). Emblemas reales (c2_rnc, c13_legion) en sus colas.
# · «con esqueletos en el suelo» → ★ esqueletos tumbados de hueso de fósforo YA ESTÁN en el suelo del campamento y se
#   revelan uno a uno cuando se asienta el polvo de la batalla (capa nueva `esqueletos_t7`, golpe 0; integración 3-dic:
#   que no entren como los huesos de `sallow_t10` en T10). La toma acaba en el papel.
# · VENTANA de clip real (integración 3-dic, sugerencia de la crítica, U1/U13): el salto de cámara de la presa a McCarran
#   (~33 u en ~2,5 s) no se ve: entre el fin del aviso y «McCarran» la toma se aparta y se ve el clip real que hay debajo
#   (scene-064 = rpEY_kz-z30 ≈ 678-680 s, combate en la presa, ya en medios/). `VENTANAS` → tomas/_ventanas.json →
#   efectos.py parte la toma en dos piezas.
# Cámara: órbita en el sentido CONTRARIO a T2-T6 (el giro SUBE: −26 → +14, ≤ 4°/s salvo el salto), mirando a la altura
# de la bola mientras está (y = 2.2: la bola en foco) y salto de 33 u al NO entre «seis» y «McCarran» (abre a dist 34 en
# el medio). Sin 3D grande: la bola es un objeto de 4,7 u sobre el papel, no un diorama; el papel se ve todo el tiempo.
T7_PRESA = [[.7902, .4852], [.7782, .4927], [.7759, .4977], [.7777, .5044], [.7723, .507], [.7723, .5127], [.7752, .5174],
            [.7739, .535], [.7809, .5396], [.7835, .5454], [.7862, .5528], [.805, .5528], [.8117, .5454], [.8117, .5392],
            [.8162, .5343], [.8154, .5085], [.8122, .5026], [.8143, .4967], [.8042, .4871]]
# coronamiento + cañón con la central: contorno de _dirigir/T7_presa_bola/_contorno_presa2.py (mojave_6k, umbral 32) con el
# borde sur bajado a v .5528 para que la mancha clara de la central (v .532-.551) suba ENTERA y no partida
T7_C = [.7925, .5188]                                            # centroide del contorno = centro de la bola
T7_MCC = L["camp_mccarran"]                                      # [.4958, .3337]
T7_RNC = [[.4975, .3345], [.5235, .3392]]                        # la RNC sale del campamento hacia el este…
T7_LEG = [[.586, .357], [.5305, .3428]]                          # …y la Legión llega del este (rumbo de Fortification Hill)
T7_CHOQUE = [.527, .341]
T7_HUESOS = [[.5205, .3445, 20], [.5125, .3362, -65], [.5262, .3368, 110], [.5048, .3402, 160], [.5168, .3478, -20],
             [.5228, .3318, 70], [.5088, .3446, -135], [.5298, .3462, 35], [.5005, .3365, -95]]   # orden de caída
T7_ANCLAS = anclas(presa=[.7966, .4895, 1.3], bola=[T7_C[0], T7_C[1], 5.7], mccarran=[*T7_MCC, .6],
                   rnc=[.4975, .3345, .4], legion=[.586, .357, .4])


def _t7():
    k2, k3 = "c7_2", "c7_3"
    g0, g1 = F(k2) - M, E(k3) + M
    tSer, tNada, tPre, tCar = W(k2, "serie"), W(k2, "nada"), W(k2, "presa"), W(k2, "cartel")
    tDen, tBola, tNie = W(k2, "dentro"), W(k2, "bola"), W(k2, "nieve")
    tNad, tDic, tQui, tLa, tCon = W(k2, "nadie"), W(k2, "dice"), W(k2, "quien"), W(k2, "la", 2), W(k2, "controla")
    tSeis = W(k2, "seis")
    tLo, tCam, tMcc, tCre = W(k3, "lo"), W(k3, "campamento"), W(k3, "mccarran"), W(k3, "creditos")
    tRnc, tLeg, tEsq, tSue = W(k3, "rnc"), W(k3, "legion"), W(k3, "esqueletos"), W(k3, "suelo")
    tH = tDen                       # relevo losa → bola (misma pieza, misma altura: sin costura)
    D_ = lambda t: round(t - tH, 3)                              # desfases DESDE t0 de la bola (toma() no los convierte)
    capas = [
        MAPA(),
        nova(tSer, T7_C, t1=tSer + 1.5, radio=3.6, color=FOSFORO, cada=1.1, intensidad=26),
        # la presa sube con glow (contorno real) y en «dentro» cede el relevo a la bola (se apaga en el mismo cuadro)
        dict(tipo="losa", poligono=T7_PRESA, grosor=.45, tinteK=.03, canto="#04200c", brillo=FOSFORO, brilloAncho=1.1,
             elev=[[tPre - .1, 0], [tPre + .7, .8]], sale=[[tPre - .2, 0], [tPre + .25, 1]],
             op=[[tPre - .2, 0], [tPre - .1, 1], [tH - .02, 1], [tH, 0]],
             brilloK=[[tPre, 3], [tPre + .9, 1.3], [tH - .35, 1.3], [tH - .02, 2.4]]),
        polvo(tPre, .8, poligono=T7_PRESA, n=34, trozos=0, tam=.7, vel=.6, sube=.5, color="#4f9a5c", semilla=61),
        # ★ la bola de nieve: el asta VACÍA y los 4 desenlaces girando alrededor sin posarse (se van en «controla»)
        dict(tipo="bola_nieve_t7", poligono=T7_PRESA, grosor=.45, elev=.8, centro=T7_C, t0=tH, dur=1.0, escala=.42, radio=2.3,
             peana=.8, color="#9dffb8", filo=FOSFORO, nieve=260, sacude=D_(tNie + .04), banderas=[],
             orbitan=[dict(t=D_(tNad), color=AMBAR, textura=f"{R}/pegatinas/c2_rnc.png"),
                      dict(t=D_(tDic), color=ROJO, textura=f"{R}/pegatinas/c13_legion.png"),
                      dict(t=D_(tQui), color=CIAN, textura=f"{R}/pegatinas/c14_house.png"),
                      dict(t=D_(tLa), color="#041a0b", orla=FOSFORO)],
             vanse=D_(tCon), radioOrbita=1.3, tamOrbita=.44, velOrbita=1.5, anguloOrbita=-1.2,
             banderaEn=[.45, -2.85], giroBandera=-11, op=[[tMcc - .3, 1], [tMcc + .3, 0]], semilla=77,
             estrella=True),
        polvo(tH + .12, .9, u=T7_C[0], v=T7_C[1], radio=.026, n=40, trozos=10, tam=.8, vel=1.1, sube=.6, color="#5fae6a",
              semilla=67),
        luz_flash(tH + .55, T7_C, color=FOSFORO, pico=140, y=4.5),
        # McCarran: ping ámbar antes de llegar, flechas de la batalla de los créditos y el polvo del choque
        nova(tLo, T7_MCC, t1=tCre, radio=2.2, color=AMBAR, cada=1.1, intensidad=28),
        flecha(*T7_RNC, tRnc - .05, AMBAR, dur=.8, ancho=.8, arco=1.6, curva=.1),
        flecha(*T7_LEG, tLeg - .1, ROJO, dur=.9, ancho=1.0, arco=2.6, curva=-.12),
        polvo(tLeg + .78, .35, u=T7_CHOQUE[0], v=T7_CHOQUE[1], radio=.012, n=26, trozos=8, tam=.9, vel=1.6, sube=.5,
              color="#c86a3a", semilla=73),
        # ★ los esqueletos YA están en el suelo del campamento: la nube de la batalla se asienta y los va descubriendo
        polvo(tEsq - .45, 1.2, u=.5155, v=.3405, radio=.03, n=70, trozos=0, tam=1.3, vel=.35, sube=.8, vida=2.2,
              color="#8fcf98", semilla=79),
        dict(tipo="esqueletos_t7", puntos=T7_HUESOS, t0=tEsq - .05, dur=round(tSue + .15 - tEsq, 3), tam=1.15, color="#d9ffd8",
             contorno="#031408", opMax=.95, golpe=0, fundido=.55, semilla=17, estrella=True),
    ]
    cam_ = [cam(g0, .789, .528, 22, 60, -26), cam(tPre, .792, .519, 17.5, 57, -22), cam(tCar, .7921, .5165, 15.6, 55, -20),
            dict(cam(tH, T7_C[0], T7_C[1], 15.8, 52, -18), y=1.0), dict(cam(tBola + .3, T7_C[0], T7_C[1], 15.6, 48, -15), y=2.2),
            dict(cam(tQui, T7_C[0], T7_C[1], 15.2, 47, -11), y=2.3), dict(cam(tSeis, T7_C[0], T7_C[1], 16, 49, -6), y=2.1),
            cam(tLo + .1, .655, .43, 34, 58, 0), cam(tMcc + .1, .52, .343, 18.5, 55, 6), cam(tRnc, .522, .342, 17.5, 54, 10),
            cam(g1, .521, .341, 16.5, 55, 14)]
    hud = [dict(tipo="anio", t=g0 + .05, valor=2296),
           dict(tipo="zona", t=g0 + .05, texto="PRESA HOOVER"),
           dict(tipo="marcador", ancla="presa", t0=tNada - .05, t1=tH - .1, titulo="PRESA HOOVER", sub="en la serie: nada",
                lado="arriba"),
           # revisión antes del render (3-dic, hallazgos 9 y 17): los cuadros REALES de la serie (Fallout Wiki), grandes:
           # uno tras otro: el cartel borroso detrás de Fisto (ep. 5) y la bola de nieve en la consola de
           # House (ep. 7); el cartel a la izquierda (a la derecha tapaba la losa de la presa) y la bola a la derecha de la
           # bola 3D. Sustituyen a la foto de la presa «en el juego» y al aviso de texto.
           dict(tipo="pegatina", slug="at_cartel_e5", xy=(380, 620), t0=tCar - .1, t1=tBola - .1, tam=540, giro=-3,
                titulo="CARTEL BORROSO · EPISODIO 5"),
           dict(tipo="pegatina", slug="at_bola_e7", xy=(1430, 640), t0=tBola - .1, t1=tCon - .1, tam=420, giro=3,
                titulo="LA BOLA DE NIEVE · EPISODIO 7"),
           dict(tipo="marcador", ancla="bola", t0=tBola + .05, t1=tCon - .05, titulo="BOLA DE NIEVE", sub="con la presa dentro",
                lado="arriba", largo=70),
           dict(tipo="aviso", t0=tCon, t1=tSeis + .75, texto="¿QUIÉN LA CONTROLA?", sub="en 2296 nadie lo dice", xy=(960, 190)),
           dict(tipo="zona", t=tLo, texto="CAMPAMENTO McCARRAN"),
           dict(tipo="marcador", ancla="mccarran", t0=tCam + .05, t1=g1, titulo="CAMPAMENTO McCARRAN",
                sub="créditos del episodio 4", color=AMBAR, lado="arriba"),
           # (hallazgos 9 y 17) el cuadro REAL de los créditos del ep. 4: la terminal de McCarran con el letrero y los
           # muertos de la RNC y la Legión en el suelo; se queda hasta el final (cubre «créditos», «RNC contra la Legión» y
           # «esqueletos en el suelo»), arriba a la derecha y por encima del emblema de la Legión
           dict(tipo="pegatina", slug="at_mccarran_e4", xy=(1270, 262), t0=tMcc + .34, t1=g1, tam=480, giro=3,
                titulo="McCARRAN · CRÉDITOS DEL EPISODIO 4"),
           dict(tipo="pegatina", slug="c2_rnc", xy=(330, 600), t0=tRnc - .05, t1=g1, tam=170, giro=-4),
           dict(tipo="pegatina", slug="c13_legion", xy=(1600, 450), t0=tLeg - .1, t1=g1, tam=130, giro=5)]
    toma("T7_presa_bola", g0, g1, capas, cam_, hud=hud, sol=[-40, 70, 30],
         desenfoque=[[g0, 7], [tH, 7.5], [tSeis, 8], [tLo + .1, 7], [tMcc + .1, 7.5], [g1, 8.5]], focoRango=.22, dofSano=True,
         anclas=T7_ANCLAS,
         estrella=["«dentro de una bola de nieve» → la losa de la presa (contorno real) se suelta, se encoge y queda dentro de "
                   "una bola de cristal que brota del mapa; con «nieve» se sacude y la nieve sube en remolino → principio 5",
                   "«Nadie dice quién la controla» → el asta del coronamiento, dentro de la bola, sigue VACÍA: los 4 desenlaces "
                   "(RNC, Legión, House, tú) giran alrededor de la bola sin posarse y en «controla» se alejan → principio 6",
                   "«con esqueletos en el suelo» → se asienta el polvo de la batalla y descubre esqueletos de hueso de fósforo "
                   "tumbados en el suelo del Campamento McCarran → principio 1"])
    # ventana de clip real sobre el salto presa → McCarran (efectos.py parte la toma; ver la cabecera de T7)
    VENTANAS["T7_presa_bola"] = [[round(tSeis + .8, 3), round(tMcc + .2, 3), "scene-064"]]


_t7()


# ======================================================================= T8 · la HERMANDAD en el ÁREA 51: la mesa redonda en el aire
# Voz (c8_3 + c8_4): «La Hermandad desentierra el Área cincuenta y uno, y ahí se reúnen cuatro capítulos del oeste. Sin invitar
# a la Commonwealth. Hasta que estalla una guerra civil dentro de la Hermandad, con un dirigible derribado. Todo por ganarse el
# reconocimiento del Elder Maxson, allá en el este.» VENTANA 600,92-621,17 (F(c8_3) − M → E(c8_4) + M).
# Datos (Fallout Wiki, Area 51 § «In the TV series», leída con la API el 3-dic; _investigacion.md §7; rumbos y distancias con
# coordenadas de Wikipedia y una afín de 8 pueblos del mapa, _dirigir/T8_hermandad_area51/_geo.py):
# · los Caballeros de San Fernando llegan al Área 51 en el CASWENNAN; la arena lo tapaba todo menos la torre de control de
#   las turbinas, escondida en un COHETE de parque infantil; las turbinas eólicas del perímetro duermen en silos bajo tierra
#   y barren la arena en minutos (wiki Area 51, «In the TV series»);
# · Quintus reúne allí a los Elders de Gran Cañón, Coronado y Yosemite para preparar la guerra contra la Hermandad de la
#   Commonwealth: la Commonwealth no está invitada (la foto del episodio 4, pegatinas/c8_guerra, enseña CUATRO dirigibles);
# · los dirigibles se disparan entre sí, uno queda destruido y sus restos en llamas caen en las dunas cerca de la base (la
#   wiki NO dice cuál: en pantalla, «uno de los cuatro»);
# · McRae (Yosemite) se ofrece «por el reconocimiento del Elder Maxson», que está en la Commonwealth (Boston, 3 821 km al este).
# · El Área 51 está a 132 km al NNO de Las Vegas (rumbo −27° en el papel): FUERA del mapa de New Vegas. Rumbos reales desde
#   la base: Yosemite 284°, San Fernando 220°, Coronado 195°, Gran Cañón 115°, Boston 88°.
# Modo (v2, tras la crítica del lote 2): PLANO LATERAL. La cámara está al OESTE de la base y mira al ESTE a lo largo del
# borde norte del mapa del Pip-Boy: el papel ORIGINAL, con su regla, es la franja en diagonal de la derecha y de arriba y llena
# el 51-60 % del cuadro (51-59 % todavía visible con el HUD encima); la base, MAQUETA-ESQUEMA en el vacío a 6 u del borde y
# sobre la recta real Strip → Área 51 (distancia COMPRIMIDA: el rótulo dice «esquema · 130 km al NNO de Vegas»), y la
# formación quedan en el lado del vacío, a la izquierda. Ni T2 ni T5 (lugar de fuera en primer plano sobre lo negro, con el
# papel detrás y arriba), ni la toma «boston» de _atlas_yermo. Sin 3D grande (sin diorama, mundo ni corte) y sin losas: es la
# primera toma del video que sale del papel hacia el NORTE.
# Dirección por frase:
# (fundido) la isla de arena en el vacío, junto al borde del Mojave; de la base solo asoma el cohete de parque infantil; cinco
#   puestos grises (waypoints del Pip-Boy) en el suelo · «Hermandad» → llega el CASWENNAN desde el SO, por el rumbo real de San
#   Fernando, y su puesto se enciende ACERO; rótulo CASWENNAN · «desentierra» → ★ se enciende la punta del cohete, las seis
#   turbinas SALEN de sus silos una tras otra y arrancan, la duna se hunde temblando y salen de la arena los tres hangares de
#   arco y la torre de vigía, con arena que vuela · «Área cincuenta y uno» → rótulo ÁREA 51 (esquema) arriba, sobre lo negro, y
#   la foto de la base en el episodio 2 · «se reúnen cuatro capítulos del oeste» → ★ Yosemite (O),
#   Coronado (SSO) y Gran Cañón (ESE) llegan cada uno por su rumbo real y se colocan con la proa al centro: una mesa redonda en
#   el aire; aviso con los cuatro nombres (ningún barco lleva nombre salvo el Caswennan) · «Sin invitar» → ★ el quinto puesto,
#   al ESTE, sigue gris: parpadea y aparece en él un dirigible FANTASMA en alambre gris apagado (op .5, sin brillo); rótulo SIN
#   INVITAR · «Commonwealth» → una línea gris sale hacia el este y se corta; rótulo COMMONWEALTH · «estalla» → ★ alarma: los
#   puestos y las luces laten en NARANJA (el rojo es de la Legión) · «guerra civil dentro de la Hermandad» → fuego cruzado ACERO
#   contra ACERO entre los cuatro (mismo color: es dentro); sello GUERRA CIVIL y la foto de los cuatro dirigibles (episodio 4) ·
#   «dirigible» → los otros tres disparan a la vez a uno, estalla · «derribado» → cae de morro y de lado con estela de humo y se
#   estrella junto a la base (fuego y columna de humo); rótulo DERRIBADO · uno de los cuatro (no dice cuál) · «reconocimiento»
#   → ★ los tres que quedan giran la proa al ESTE (en cuadro: hacia la esquina de arriba a la izquierda) · «Maxson» → su cara,
#   abajo sobre lo negro · «allá en el este» → un RUMBO ACERO corto sale de la isla por la recta de la línea gris, pasa el
#   corte y lo corta el borde de ARRIBA del cuadro; en ese borde, el rótulo COMMONWEALTH · 3 800 km al este.
#   Cámara: órbita que BAJA (−86 → −118, 32°; T7 sube) y se ACERCA todo el rato (28 → 23,5 en la guerra → 20 al final),
#   sin seguir el rumbo: el objetivo se queda en la base.
# Formas que NO repite: T2 (ciudad de luces en el vacío del SO, cámara al SE), T5 v2 (Novac de perfil que acaba con Los Ángeles
# en primer plano sobre lo negro y el papel detrás y arriba), _atlas_yermo (papel_intro, potomac, diorama_pureza, prime,
# limpia, reparto; «boston» = ruta larga que sale del mapa con la cámara alejándose: aquí rumbo corto, cortado por el cuadro,
# y la cámara se acerca) ni _kit_atlas3d: dirigibles en formación, un puesto vacío y una base que sale de la arena no
# existían (capas nuevas `area51_t8`, `dirigible_t8` y `fuego_t8`).
T8_A = [.328, -.062]          # el Área 51 en el esquema: sobre la recta Strip (.492, .2577) → Área 51 real, 6,2 u al N del borde
T8_RP = 4.8                   # radio de los puestos (centro de cada dirigible)


def _t8_pol(rb, r, dy=None):
    """punto a `r` unidades de la base con rumbo `rb` (0 = N, 90 = E); con `dy`, [u, v, dy]."""
    a = math.radians(rb)
    p = [round(T8_A[0] + .01 * r * math.sin(a), 4), round(T8_A[1] - .01 * r * math.cos(a), 4)]
    return p + [dy] if dy is not None else p


# id → (rumbo del puesto, altura, rumbo REAL de llegada desde el Área 51)
T8_BARCOS = {"SF": (224, 2.4, 220), "Y": (284, 2.6, 284), "CO": (192, 2.8, 195), "GC": (118, 2.2, 115)}
T8_VACIO = (88, 2.5)                     # el quinto puesto: al ESTE, por donde queda la Commonwealth (Boston, 88°)
T8_CAIDA = _t8_pol(165, 5.0)             # donde se estrella el derribado (junto a la base, al SSE: «near the base», wiki)
T8_TURB = [30, 62, 150, 168, 252, 322]   # rumbos de las 6 turbinas del perímetro (esquema; salen en este orden)


def _t8():
    k3, k4 = "c8_3", "c8_4"
    g0, g1 = F(k3) - M, E(k4) + M
    L_ = lambda t: round(t - g0, 3)                                                    # noqa: E731 (campos propios → local)
    tHer, tDes, tArea, tAhi = W(k3, "hermandad"), W(k3, "desentierra"), W(k3, "area"), W(k3, "ahi")
    tReu, tCua, tSin, tInv, tCom = W(k3, "reunen"), W(k3, "cuatro"), W(k3, "sin"), W(k3, "invitar"), W(k3, "commonwealth")
    tEst, tGue, tHe2, tDir, tDer = W(k4, "estalla"), W(k4, "guerra"), W(k4, "hermandad"), W(k4, "dirigible"), W(k4, "derribado")
    tTodo, tRec, tMax, tAll = W(k4, "todo"), W(k4, "reconocimiento"), W(k4, "maxson"), W(k4, "alla")
    # llegadas (t0, dur): el Caswennan con «Hermandad»; los otros tres con «ahí se reúnen cuatro capítulos»
    LLEGA = {"SF": (tHer - .29, 2.8), "Y": (tAhi - .34, 2.6), "CO": (tAhi + .01, 2.6), "GC": (tAhi + .36, 2.5)}
    tCae, tSuelo = tDir + .02, tDer + .95                                              # golpe con «dirigible»; al suelo 615,77
    PROA = {"SF": tRec - .1, "Y": tRec + .05, "GC": tRec + .2}
    alarma = [L_(tEst), L_(tTodo + .6)]
    capas = [
        MAPA(),
        # 1) la base: isla de arena, hangares y torre que salen de la arena con «desentierra», turbinas y los 5 puestos
        dict(tipo="area51_t8", u=T8_A[0], v=T8_A[1], radio=5.0, t0=tDes, dur=1.6, rTurbina=4.3,
             turbinas=T8_TURB, torre=[330, 1.8], hangares=dict(rumbo=200, r=.7, puertas=340), cohete=[60, 2.0],
             puestos=[dict(rumbo=T8_BARCOS[k][0], r=T8_RP, t=L_(LLEGA[k][0] + LLEGA[k][1] - .15)) for k in T8_BARCOS]
             + [dict(rumbo=T8_VACIO[0], r=T8_RP, t=None)],
             vacio=L_(tSin), alarma=alarma, colorAlarma=NARANJA, ancla="base", semilla=51, estrella=True),
        # 2) los cuatro dirigibles, cada uno desde el rumbo REAL de su capítulo (19 u fuera), proa al centro de la base
        *[{x: y for x, y in dict(
            tipo="dirigible_t8", id=k, de=_t8_pol(lleg, 19, h + 3), a=_t8_pol(rb, T8_RP, h), mira=T8_A, t0=LLEGA[k][0],
            dur=LLEGA[k][1], curva=(1.6 if k in ("SF", "CO") else -1.6), largo=2.4, alarma=alarma, colorAlarma=NARANJA, semilla=11 + i,
            ancla=("caswennan" if k == "SF" else None), estrella=True,
            proa=(dict(t=L_(PROA[k]), rumbo=88, dur=1.8, deriva=[.009, 0], sube=.3) if k in PROA else None),
            cae=(dict(t=L_(tCae), suelo=L_(tSuelo), a=T8_CAIDA, humo=6) if k == "CO" else None)).items() if y is not None}
          for i, (k, (rb, h, lleg)) in enumerate(T8_BARCOS.items())],
        # 3) el quinto, el de la Commonwealth: solo un FANTASMA en alambre que parpadea en su puesto vacío
        dict(tipo="dirigible_t8", id="CW", fantasma=True, a=_t8_pol(T8_VACIO[0], T8_RP, T8_VACIO[1]), mira=T8_A, t0=tSin - .05,
             dur=0, largo=2.4, ancla="vacio", estrella=True,
             op=[[tSin - .05, 0], [tSin + .25, .5], [tCom + .5, .5], [tCom + 1.2, 0]]),
        # 4) «Commonwealth»: la línea gris sale del puesto vacío hacia el este y se corta (no llega)
        ruta([_t8_pol(88, 5.5), _t8_pol(88, 10.5)], tCom - .05, .6, color="#9fb0a4", ancho=.5, borde="#0a1a10",
             puntaColor="rgba(200,215,205,1)", puntaColor2="rgba(120,140,128,0)",
             op=[[tCom + .6, 1], [tCom + 1.0, .5], [tEst - .5, .5], [tEst - .1, 0]], estrella=True),
        # 5) «guerra civil dentro de la Hermandad»: fuego cruzado ACERO contra ACERO; la última andanada, con «dirigible»
        dict(tipo="fuego_t8", t0=tEst + .1, vuela=.3, color="#bfe4ff", largo=.9, estrella=True,
             disparos=[[a, b, L_(t)] for a, b, t in [
                 ("SF", "GC", tEst + .12), ("GC", "Y", tEst + .38), ("CO", "SF", tEst + .65), ("Y", "CO", tEst + .9),
                 ("SF", "Y", tGue + .55), ("GC", "CO", tGue + .8), ("Y", "GC", tGue + 1.07), ("CO", "GC", tHe2 - .1),
                 ("SF", "CO", tHe2 + .2), ("GC", "SF", tHe2 + .45), ("Y", "SF", tHe2 + .75),
                 ("SF", "CO", tDir - .3), ("GC", "CO", tDir - .24), ("Y", "CO", tDir - .18)]]),
        # 6) alarma en la base, el estallido en el aire y el choque en el suelo
        nova(tEst, T8_A, tEst + 2.1, radio=4.6, color=NARANJA, cada=1.0, intensidad=30, dy=.12),
        luz_flash(tEst, T8_A, color=NARANJA, pico=160, y=4),
        nova(tCae, _t8_pol(192, T8_RP), radio=2.2, color=NARANJA, cada=1.2, intensidad=60, dy=2.8),
        luz_flash(tCae, _t8_pol(192, T8_RP), color=NARANJA, pico=220, y=3.2),
        nova(tSuelo, T8_CAIDA, radio=3.0, color=NARANJA, cada=1.2, intensidad=50, dy=.15),
        luz_flash(tSuelo, T8_CAIDA, color=NARANJA, pico=300, y=2.5),
        polvo(tSuelo, .35, u=T8_CAIDA[0], v=T8_CAIDA[1], radio=.012, n=70, trozos=18, tam=1.2, vel=2.4, sube=.8, vida=1.8,
              color="#6fa070", semilla=81),
        # 7) «desentierra»: la arena vuela de la duna y de cada silo cuando sale su turbina (mismo escalón de .07 s que la capa)
        polvo(tDes, .9, u=_t8_pol(200, .7)[0], v=_t8_pol(200, .7)[1], radio=.018, n=60, trozos=10, tam=.9, vel=1.3, sube=.7,
              vida=1.6, color="#5fae6a", semilla=61),
        *[polvo(tDes + .07 * i, .7, u=_t8_pol(rb, 4.3)[0], v=_t8_pol(rb, 4.3)[1], radio=.006, n=14, trozos=0, tam=.6,
                vel=1.8, sube=.6, vida=1.3, color="#5fae6a", semilla=63 + i) for i, rb in enumerate(T8_TURB)],
        # 8) «allá en el este»: un RUMBO corto (no una ruta a Boston) por la misma recta de la línea gris que se cortó; pasa
        #    el corte y lo corta el borde de ARRIBA del cuadro (~19 u). La cámara no lo sigue: se arrima a las proas.
        ruta([_t8_pol(88, 5.6), _t8_pol(88, 19)], tAll - .05, .7, color=ACERO, ancho=.5, borde="#0b1a26",
             puntaColor="rgba(210,235,255,1)", puntaColor2="rgba(120,180,255,0)", estrella=True),
    ]
    # PLANO LATERAL (v2, crítica del lote 2): la cámara está al OESTE de la base y mira al ESTE a lo largo del borde norte del
    # papel; el mapa ORIGINAL es la franja en diagonal de la derecha y de arriba (51-60 % del cuadro, medido con _plan_v2b.py
    # y _cobertura.py), la base y la formación quedan en el lado del vacío (izquierda). Órbita que BAJA −86 → −118 (32°,
    # ≈ 1,6°/s: T7 sube, T8 baja) y la cámara se ACERCA todo el rato (28 → 23,5 para la guerra → 20 al final, sin seguir el
    # rumbo: el objetivo se queda en la base). Tras las llegadas, los dirigibles a ≥ 130 px del borde (_pos.mjs).
    C_ = lambda t, du, dv, d, i, gi, y=1.0: dict(cam(t, round(T8_A[0] + du, 4), round(T8_A[1] + dv, 4), d, i, gi), y=y)  # noqa: E731
    cam_ = [C_(g0, -.02, .095, 28, 47, -86, .8), C_(tAhi - .6, -.02, .09, 27, 47, -91), C_(tSin, -.005, .08, 26, 46, -97),
            C_(tEst, .0, .068, 24.5, 47, -103, 1.2), C_(tDir, -.006, .068, 24, 47, -108, 1.2), C_(tRec, -.008, .068, 23.5, 47, -112),
            C_(g1, -.01, .06, 20, 46, -118)]
    gris = "#9fb0a4"
    toma("T8_hermandad_area51", g0, g1, capas, cam_, sol=[-60, 80, 10],
         desenfoque=[[g0, 7], [tEst, 8], [tSuelo + 1, 8], [tAll, 6.5], [g1, 6.5]], focoRango=.2,
         anclas=anclas(cw_corte=_t8_pol(88, 10.5) + [.5], caida=T8_CAIDA + [.8], rumbo=_t8_pol(88, 14.5) + [.3]),
         estrella=["«desentierra» → del cohete de juegos que asomaba se enciende la consola, las turbinas salen de sus silos y "
                   "barren la duna, y salen de la arena los hangares de arco y la torre → principio 2",
                   "«se reúnen cuatro capítulos» → cuatro dirigibles clase Prydwen llegan cada uno por el rumbo real de su "
                   "capítulo y forman una mesa redonda en el aire → principio 1",
                   "«Sin invitar a la Commonwealth» → el quinto puesto, al este, sigue gris con un dirigible fantasma en alambre "
                   "y su línea al este se corta → principio 3",
                   "«guerra civil… derribado» → fuego cruzado ACERO contra ACERO, la alarma enciende los puestos y un dirigible "
                   "cae de morro con estela de humo → principio 6",
                   "«allá en el este» → los tres que quedan giran la proa al este, la cámara se arrima por detrás y un rumbo "
                   "ACERO corto pasa por donde se cortó la línea gris hasta el borde del cuadro → principio 8"],
         hud=[dict(tipo="anio", t=g0 + .05, valor=2296),
              dict(tipo="zona", t=g0 + .05, texto="ÁREA 51 · FUERA DEL MAPA"),
              dict(tipo="marcador", ancla="caswennan", t0=tHer + .85, t1=tAhi + .7, titulo="CASWENNAN",
                   sub="Caballeros de San Fernando", color=ACERO, lado="abajo", largo=100),
              dict(tipo="marcador", ancla="base", t0=tArea - .05, t1=tReu + .25, titulo="ÁREA 51",
                   sub="esquema · 130 km al NNO de Vegas", lado="arriba", largo=200),
              dict(tipo="pegatina", slug="c8_area51", xy=(190, 860), t0=tArea + .1, t1=tAhi + .5, tam=280, giro=-4,
                   titulo="ÁREA 51 · EPISODIO 2"),
              dict(tipo="aviso", t0=tCua - .05, t1=tInv, texto="CUATRO CAPÍTULOS DEL OESTE",
                   sub="San Fernando · Coronado · Gran Cañón · Yosemite", xy=(150, 935), anc="lm"),
              dict(tipo="marcador", ancla="vacio", t0=tSin + .1, t1=tCom - .05, titulo="SIN INVITAR",
                   sub="el sitio de la Commonwealth", color=gris, lado="arriba", largo=30),
              dict(tipo="marcador", ancla="cw_corte", t0=tCom + .2, t1=tEst - .1, titulo="COMMONWEALTH",
                   color=gris, lado="arriba", largo=20),
              # 3-dic (integración): a (640, 175) y escala 1 el sello tapaba la línea y las pestañas del Pip-Boy (y ≈ 74)
              dict(tipo="sello", t0=tGue - .05, t1=tDir - .2, l1="GUERRA CIVIL", l2="dentro de la Hermandad", color=ACERO,
                   xy=(640, 205), giro=-7, escala=.82),
              dict(tipo="pegatina", slug="c8_guerra", xy=(1640, 830), t0=tHe2 - .7, t1=tDir - .05, tam=320, giro=3,
                   titulo="CUATRO DIRIGIBLES · EPISODIO 4"),
              # revisión antes del render (3-dic, hallazgos 22 y 31, R35): el derribo REAL del ep. 4 (FTV S2E4 Still 293:
              # el dirigible ardiendo en las dunas junto a la base y los otros tres en el aire), grande, en «dirigible»
              dict(tipo="pegatina", slug="at_derribado_e4", xy=(1490, 760), t0=tDir, t1=tMax - .2, tam=540, giro=-3,
                   titulo="DIRIGIBLE DERRIBADO · EPISODIO 4"),
              dict(tipo="marcador", ancla="caida", t0=tDer + .45, t1=tRec + .6, titulo="DERRIBADO",
                   sub="uno de los cuatro", color=NARANJA, lado="arriba", largo=60),
              dict(tipo="pegatina", slug="c8_maxson", xy=(900, 860), t0=tMax - .15, t1=g1, tam=260, giro=-3,
                   titulo="ELDER MAXSON"),
              dict(tipo="zona", t=tAll, texto="DEL ÁREA 51 A LA COMMONWEALTH"),
              dict(tipo="marcador", ancla="rumbo", t0=tAll + .45, t1=g1, titulo="COMMONWEALTH",
                   sub="3 800 km al este", color=ACERO, lado="abajo", largo=50)])


_t8()


# ======================================================================= T9 · los DLC: el MAPA DE QUINTUS, calcado y en el aire
# Voz (c10_2): «En el tercer episodio, el mapa de un tal Quintus marca el Gran Vacío al oeste de Jacobstown, y la Divisoria
# más al noroeste. Pero ese mapa parece copiado del de un fan, y el director del juego dejó esos lugares en el aire a
# propósito.» VENTANA: F(c10_2) − M → E(c10_2) + M (la frase entera; antes, c10_1 con sus pegatinas de los DLC; después, el
# aviso «MAPA DE QUINTUS · SIN CONFIRMAR» de efectos.py en c10_3: aquí NO se repite ese sello).
# Modo: papel ORIGINAL del Pip-Boy, de cerca → medio, inclinado y con desenfoque; sin 3D grande ni losa. El Gran Vacío y
# la Divisoria NO están en el mapa del juego: el mapa de la serie se dibuja en una hoja de CALCO que cuelga más allá del
# borde oeste (el mapa del juego no se tiñe ni se tapa: el papel es un velo de .2 y Jacobstown queda FUERA de la hoja).
# Jacobstown medido en mapas/lugares.json (.2154, .2703); los dos círculos son la DIRECCIÓN que da la serie (oeste,
# noroeste), no coordenadas: van en la hoja de Quintus (en el aire, literal), nunca como marcador del mapa del juego.
# Dirección por frase:
# «En el tercer episodio» → de cerca sobre Jacobstown (norte arriba), aviso «TEMPORADA 2 · EPISODIO 3»; desde el oeste
#   entra planeando una hoja de papel de calco con su sombra · «el mapa» → se posa (cinta en las esquinas, bocanada de
#   polvo) y la cámara se aleja hacia el oeste · «de un tal Quintus» → su CARA · «marca el Gran Vacío» → un lápiz de acero
#   (sombra real) traza a mano un círculo en la hoja, ya fuera del borde del mapa; pegatina del Gran Vacío encima · «al
#   oeste de Jacobstown» → el lápiz tira una flecha desde Jacobstown hacia el círculo y Jacobstown hace ping en el mapa del
#   juego (marcador) · «y la Divisoria más al noroeste» → flecha al noroeste y segundo círculo; pegatina de la Divisoria;
#   el lápiz se va · «Pero ese mapa» → una luz recorre el filo de la hoja (ese papel, no el mapa) · «parece copiado del de
#   un fan» → ★ una SEGUNDA hoja (la del fan, trazos crema y limpios) se desliza por debajo desde el sur y, al posarse en
#   «fan», sus marcas caen justo bajo las de Quintus (doble línea) y una luz las recorre a la vez en las dos: calcado ·
#   «el director del juego» → la cara de Josh Sawyer · «dejó esos lugares en el aire» → ★ las dos hojas se despegan por la
#   esquina de atrás, se comban y un golpe de viento se las lleva al noroeste subiendo (sus sombras se separan y se
#   aclaran); en «esos lugares» los dos círculos brillan una última vez · «a propósito» → salen del cuadro: queda el mapa
#   del juego limpio, solo con Jacobstown. Cámara: norte arriba; se aleja y deriva al oeste mientras se dibuja, casi quieta
#   para el calco y vuelve hacia Jacobstown (al sureste) mientras las hojas se van al noroeste: se separan.
T9_JAC = L["jacobstown"]                                                   # [.2154, .2703]
T9_GV, T9_GV_R = [-.045, .30], .042                                        # círculo del Gran Vacío (hoja de Quintus)
T9_DIV, T9_DIV_R = [-.15, .18], .036                                       # círculo de la Divisoria (más al noroeste)
T9_FAN = (.0012, .0009)                                                    # el calco del fan: casi encima (doble línea)
T9_CREMA = "#f3e3b6"                                                       # trazos del fan (ni facción ni fósforo)


def _t9_mano(c, r, a0, vueltas=1.08, n=48, semilla=0):
    """círculo a mano en u,v: empieza en el ángulo a0 (grados; 0 = este, 90 = sur), da algo más de una vuelta y el radio
    respira un poco (el mapa es cuadrado: un círculo en u,v es un círculo en el mundo)."""
    fase = (semilla * 2.399) % 6.283
    out = []
    for i in range(n + 1):
        a = math.radians(a0) + 2 * math.pi * vueltas * i / n
        k = r * (1 + .05 * math.sin(2 * a + fase) + .025 * i / n)
        out.append([round(c[0] + k * math.cos(a), 4), round(c[1] + k * math.sin(a), 4)])
    return out


def _t9_mueve(pts, d):
    return [[round(p[0] + d[0], 4), round(p[1] + d[1], 4)] for p in pts]


def _t9():
    k = "c10_2"
    tTer, tEpi = W(k, "tercer"), W(k, "episodio")                     # «En el TERCER EPISODIO»
    tMapa, tQui, tMar = W(k, "mapa"), W(k, "quintus"), W(k, "marca")  # «el MAPA de un tal QUINTUS MARCA»
    tGran, tVac = W(k, "gran"), W(k, "vacio")                         # «el GRAN VACÍO»
    tOes, tJac = W(k, "oeste"), W(k, "jacobstown")                    # «al OESTE de JACOBSTOWN»
    tDiv, tNor = W(k, "divisoria"), W(k, "noroeste")                  # «y la DIVISORIA más al NOROESTE»
    tPer, tMap2 = W(k, "pero"), W(k, "mapa", 1)                       # «PERO ese MAPA»
    tCop, tFan = W(k, "copiado"), W(k, "fan")                         # «parece COPIADO del de un FAN»
    tDir = W(k, "director")                                           # «el DIRECTOR del juego»
    tDej, tEso = W(k, "dejo"), W(k, "esos")                           # «DEJÓ ESOS lugares»
    tAir, tPro = W(k, "aire"), W(k, "proposito")                      # «en el AIRE a PROPÓSITO»
    g0, g1 = F(k) - M, E(k) + M

    # --- las marcas del mapa de Quintus (en u,v; el lápiz las dibuja en SU hoja, no en el mapa del juego)
    c_gv = _t9_mano(T9_GV, T9_GV_R, 0, semilla=3)                      # empieza en el este (del lado de Jacobstown)
    a_oe = [[.19, .271], [.13, .263], [.07, .268], [.03, .283], [.004, .298]]   # flecha: de Jacobstown al oeste
    a45 = .7071
    a_no = [[round(T9_GV[0] - T9_GV_R * a45 * 1.12, 4), round(T9_GV[1] - T9_GV_R * a45 * 1.12, 4)],
            [-.097, .243],
            [round(T9_DIV[0] + T9_DIV_R * a45 * 1.25, 4), round(T9_DIV[1] + T9_DIV_R * a45 * 1.25, 4)]]   # al noroeste
    c_dv = _t9_mano(T9_DIV, T9_DIV_R, 45, semilla=8)                   # empieza en el sureste (donde llega la flecha)
    marcas = [c_gv, a_oe, a_no, c_dv]

    # --- ★ las dos hojas de calco (la de Quintus encima; la del fan entra por debajo en «copiado»)
    hojaQ = dict(tipo="hoja_calco_t9", id="quintus", u=-.015, v=.25, ancho=44, alto=26, giro=-3, dy=.06, color="#d3ecd7",
                 opPapel=.15, filo=ACERO, cinta=True, res=56, semilla=31,
                 t0=tTer, t=tMapa, desde=[-.10, .05], desdeDy=3.0, giroDesde=-9,
                 t1=tDej, durVuelo=3.0, vuela=7, hacia=[-.17, -.36], ladeo=14,
                 anclas={"hoja_aire": [.1, .36, .5]}, renderOrder=5, estrella=True)
    hojaF = dict(tipo="hoja_calco_t9", id="fan", u=-.03, v=.245, ancho=43, alto=25.5, giro=2.5, dy=.03, color="#efe4c4",
                 opPapel=.12, filo="#f2e2b8", cinta=True, res=56, semilla=57,
                 trazos=[dict(pts=_t9_mueve(c_gv, T9_FAN), color=T9_CREMA, ancho=.14),
                         dict(pts=_t9_mueve(a_oe, T9_FAN), color=T9_CREMA, ancho=.14, flecha=True),
                         dict(pts=_t9_mueve(a_no, T9_FAN), color=T9_CREMA, ancho=.14, flecha=True),
                         dict(pts=_t9_mueve(c_dv, T9_FAN), color=T9_CREMA, ancho=.14)],
                 t0=tCop - .05, t=tFan, desde=[-.05, .17], desdeDy=0, giroDesde=6,
                 t1=tDej + .12, durVuelo=3.0, vuela=6, hacia=[-.22, -.33], ladeo=18,
                 anclas={"hoja_fan": [.08, .36, .3]}, renderOrder=4, estrella=True)
    rectQ = [[-.235, .12], [.205, .12], [.205, .38], [-.235, .38]]          # para la bocanada al posarse (≈ el filo)
    capas = [MAPA(),
             hojaF, hojaQ,                                                   # la del fan, debajo (renderOrder 4 < 5)
             dict(tipo="sombra_calco_t9", hoja="quintus", fuerza=.4,
                  op=[[tTer, 1], [tMapa, 1], [tMapa + .3, .15], [tDej, .15], [tDej + .35, 1]]),
             dict(tipo="sombra_calco_t9", hoja="fan", fuerza=.35,
                  op=[[tCop, .1], [tDej + .1, .1], [tDej + .45, 1]]),
             polvo(tMapa - .05, .7, poligono=rectQ, n=30, trozos=0, tam=.7, vel=.7, sube=.25, color="#5f9e6a", semilla=19, op=.5),
             # el lápiz de Quintus (acero = Hermandad): círculo, flecha al oeste, flecha al noroeste, círculo
             dict(tipo="lapiz_t9", hoja="quintus", pts=c_gv, t0=tMar - .18, dur=round(tVac + .12 - (tMar - .18), 3), color=ACERO,
                  ancho=.2, lapiz=True, tamLapiz=4, semilla=5),
             dict(tipo="lapiz_t9", hoja="quintus", pts=a_oe, t0=tOes - .25, dur=round(tJac - .06 - (tOes - .25), 3), color=ACERO,
                  ancho=.2, flecha=True, lapiz=True, semilla=6),
             nova(tJac, T9_JAC, radio=1.6, color=FOSFORO, intensidad=24),     # Jacobstown sí está en el mapa del juego
             dict(tipo="lapiz_t9", hoja="quintus", pts=a_no, t0=tDiv - .2, dur=.55, color=ACERO, ancho=.2, flecha=True,
                  lapiz=True, semilla=7),
             dict(tipo="lapiz_t9", hoja="quintus", pts=c_dv, t0=tDiv + .43, dur=round(tNor + .25 - (tDiv + .43), 3), color=ACERO,
                  ancho=.2, lapiz=True, semilla=8),
             # «ese mapa»: una luz recorre el filo de la hoja de Quintus
             dict(tipo="lapiz_t9", hoja="quintus", modo="repaso", borde=.25, t0=tMap2 - .05, dur=1.0, color=ACERO, ancho=.22,
                  largo=.18),
             # «fan»: la misma luz corre A LA VEZ por las marcas de las dos hojas (coinciden)
             dict(tipo="lapiz_t9", hoja="quintus", modo="repaso", pts=marcas, t0=tFan + .05, dur=.9, color=ACERO, ancho=.2),
             dict(tipo="lapiz_t9", hoja="fan", modo="repaso", pts=_t9_mueve_todo(marcas), t0=tFan + .05, dur=.9,
                  color=T9_CREMA, ancho=.16),
             # «esos lugares»: los dos círculos brillan por última vez mientras la hoja se despega
             dict(tipo="lapiz_t9", hoja="quintus", modo="repaso", pts=[c_gv, c_dv], t0=tEso, dur=.75, color=ACERO, ancho=.24,
                  largo=.3),
             polvo(tDej + .08, .6, poligono=[[.0, .38], [.205, .38], [.205, .3]], n=22, trozos=0, tam=.8, vel=1.0, sube=.6,
                   color="#5f9e6a", semilla=23, op=.45)]                    # el golpe de viento levanta polvo del filo
    # integración 3-dic (crítica del lote 2, alternar el sentido de las órbitas T7 ↑ · T8 ↓ · T9 ↑ · T10 ↓ · T11 ↑): el giro
    # SUBE −8 → +17 (25°; el director lo tenía bajando 12 → −8, 20°), mismas claves de u, v, dist e incl
    camara = [cam(g0, .19, .28, 17, 58, -8),                                  # de cerca sobre Jacobstown
              cam(tMapa, .12, .281, 28, 57, -3),                              # la hoja se posa: se aleja al oeste
              cam(tMar, .085, .283, 35, 56, 2),                               # Jacobstown y el círculo, ya fuera del borde
              cam(tDiv, .045, .255, 43, 55.5, 8),                             # las dos marcas y Jacobstown
              cam(tPer, .045, .25, 43.5, 55, 11),
              cam(tFan, .05, .25, 44, 55, 13),                                # casi quieta para el calco
              cam(g1, .10, .276, 34, 53, 17)]                                 # vuelve a Jacobstown: las hojas se van al NO
    hud = [dict(tipo="zona", t=g0, texto="JACOBSTOWN · NOROESTE"), dict(tipo="anio", t=g0, valor=2296),
           dict(tipo="aviso", t0=tTer - .05, t1=tQui - .3, texto="TEMPORADA 2 · EPISODIO 3", sub="Fallout, la serie",
                xy=(960, 190)),
           # revisión antes del render (3-dic, hallazgo 18, R34): el cuadro REAL del ep. 3 con el mapa de la Costa Oeste en
           # la pared, detrás de Quintus (Fallout Wiki, The Profligate § Brotherhood map), abajo a la derecha; se va antes
           # del marcador de Jacobstown
           dict(tipo="pegatina", slug="at_quintus_mapa_e3", xy=(1400, 770), t0=tMapa - .1, t1=tOes - .1, tam=600, giro=-2,
                titulo="EL MAPA DE QUINTUS · EPISODIO 3"),
           dict(tipo="pegatina", slug="c10_quintus", xy=(1640, 270), t0=tQui - .1, t1=tPer - .1, tam=250, giro=4,
                titulo="QUINTUS"),
           dict(tipo="pegatina", slug="c10_gran_vacio", ancla="gv", t0=tGran - .05, t1=tPer - .1, tam=210, giro=-4,
                titulo="GRAN VACÍO"),
           dict(tipo="marcador", ancla="jacobstown", t0=tJac - .05, t1=g1, titulo="JACOBSTOWN", sub="en el mapa del juego",
                lado="abajo", largo=90),
           dict(tipo="pegatina", slug="c10_divisoria", xy=(160, 600), t0=tDiv - .05, t1=tPer - .1, tam=190, giro=5,
                titulo="LA DIVISORIA"),
           dict(tipo="marcador", ancla="hoja_fan", t0=tCop + .7, t1=tDej - .05, titulo="MAPA DE UN FAN", sub="parece copiado",
                color=T9_CREMA, lado="arriba", largo=70),
           # (hallazgo 18) el mapa REAL del fan (Plkp1830) que la wiki da como base del de Quintus, arriba a la derecha;
           # en «director» lo releva en el mismo sitio la cara de Sawyer
           dict(tipo="pegatina", slug="at_mapa_fan", xy=(1450, 330), t0=tCop - .1, t1=tDir - .1, tam=470, giro=3,
                titulo="EL MAPA DEL FAN · Plkp1830"),
           dict(tipo="pegatina", slug="c8_sawyer", xy=(1660, 250), t0=tDir - .05, t1=g1, tam=240, giro=-3,
                titulo="JOSH SAWYER · DIRECTOR"),
           dict(tipo="marcador", ancla="hoja_aire", t0=tAir - .3, t1=tPro + .3, titulo="EN EL AIRE", sub="a propósito",
                color=ACERO, lado="abajo", largo=60)]
    hud = [{kk: round(vv, 3) if isinstance(vv, float) else vv for kk, vv in h.items()} for h in hud]
    toma("T9_dlc_quintus", g0, g1, capas, camara, hud=hud, sol=[-30, 70, 25],
         desenfoque=[[g0, 7], [tNor, 7.5], [tDej, 8], [g1, 8]], focoRango=.2,
         estrella=["«copiado» → el mapa de Quintus es una hoja de papel de CALCO sobre el del juego; la del fan se desliza "
                   "por debajo y sus marcas caen justo bajo las de Quintus (doble línea) mientras una luz las recorre a la "
                   "vez → principio 3 (la relación abstracta se vuelve objeto de mesa)",
                   "«en el aire» → las dos hojas se despegan por la esquina, se comban y el viento se las lleva del cuadro "
                   "(sus sombras se separan del mapa); queda el mapa del juego limpio con solo Jacobstown → principio 2 "
                   "(el verbo le pasa al mapa)"],
         anclas=anclas(jacobstown=[*T9_JAC, .35], gv=[T9_GV[0], T9_GV[1] - T9_GV_R - .012, .3],
                       div=[*T9_DIV, .3]))


def _t9_mueve_todo(listas):
    return [_t9_mueve(p, T9_FAN) for p in listas]


_t9()


# ======================================================================= T10 · legion_marcha (c13_2 «La Legión…» + c13_3 «…su sucesor»)
# Papel Pip-Boy + losas y minis, SIN 3D grande (losas ≤ 1,4 de alto): la orilla ESTE del Colorado (la tierra de la Legión,
# medida en mapas/mojave_pip.jpg con cv2 desde el borde del agua hasta u .907, antes de la mira del Pip-Boy) sube en losa
# roja; en «guerra civil» se PARTE en dos por una grieta dentada que corre roja de la orilla al este: la mitad norte sube
# (más roja y con más glow) y la sur se hunde (más apagada) (★ 1, principio 2). «dos Césares»: un pendón de la Legión cae en cada mitad; «cada uno llama falso al
# otro»: dos rayos rojos de un pendón al otro se cruzan sobre la grieta y en «falso» los emblemas destellan. «Entre los dos
# campamentos» sube un muro de tierra en la grieta (glow fósforo = la zona con foco) y brotan las empalizadas con sus
# antorchas; «esqueleto»: Edward Sallow sale de la tierra tendido sobre el muro, le cae su armadura con la corona de laurel
# y de su mano derecha sube la nota, que se enciende renglón a renglón (★ 2, principio 1, capa nueva `sallow_t10`).
# Al final todo baja al papel ORIGINAL y quedan las minis sobre el mapa. La serie NO dice dónde están los campamentos: la
# orilla este es la tierra de la Legión en el juego; el sitio exacto es ESQUEMA y lo dice el HUD («la serie no dice dónde»).
# Cámara desde el ESE → SSE (giro 62 → 22: lado del mapa que ninguna toma del video usa; mira al río y a Nevada), sin
# vacío más allá del borde este salvo una esquina (≤ 6 %) en el primer segundo; de lejos (46) al esqueleto (14: 7,4 en la
# versión del director; la crítica pidió ≥ 14 para que el papel no salga blando).
T10_LEGION = [[.8799, .3701], [.8599, .3745], [.8589, .3818], [.8535, .3867], [.8472, .3872], [.8428, .3823], [.8296, .3823],
              [.8267, .394], [.8228, .3965], [.8159, .396], [.8062, .4126], [.7983, .4141], [.7896, .4116], [.7852, .415],
              [.7852, .4302], [.7891, .4375], [.7896, .4448], [.8013, .4473], [.8091, .4546], [.8154, .4561], [.8218, .4644],
              [.8203, .4722], [.8159, .478], [.8066, .4785], [.7915, .4741], [.7852, .48], [.7979, .5], [.8013, .5508],
              [.8037, .5522], [.8086, .5503], [.8159, .5532], [.8257, .5635], [.8237, .5684], [.8071, .5713], [.8062, .6138],
              [.8027, .6455], [.8105, .6826], [.8101, .7021], [.8179, .7139], [.8188, .7441], [.8247, .7529], [.8232, .7798],
              [.8291, .835], [.833, .8433], [.833, .8579], [.835, .8594], [.9072, .8579], [.9072, .4199], [.9023, .4126],
              [.8989, .4009], [.897, .3735], [.8882, .3745]]
# las dos mitades = T10_LEGION menos una franja de ±.0022 alrededor de la grieta (por la raja se ve el papel)
T10_N = [[.8599, .3745], [.8589, .3818], [.8535, .3867], [.8472, .3872], [.8428, .3823], [.8296, .3823], [.8267, .394],
         [.8228, .3965], [.8159, .396], [.8062, .4126], [.7983, .4141], [.7896, .4116], [.7852, .415], [.7852, .4302],
         [.7891, .4375], [.7896, .4448], [.8013, .4473], [.8091, .4546], [.8154, .4561], [.8218, .4644], [.8203, .4722],
         [.8159, .478], [.8066, .4785], [.7915, .4741], [.7852, .48], [.7979, .5], [.8013, .5508], [.8037, .5522],
         [.8086, .5503], [.8159, .5532], [.8257, .5635], [.8237, .5684], [.8071, .5713], [.8062, .6138], [.8027, .6455],
         [.8042, .6524], [.8055, .6527], [.8131, .6472], [.8211, .6542], [.8291, .6482], [.8371, .6552], [.8449, .6493],
         [.8529, .6543], [.8611, .6482], [.8691, .6552], [.8769, .6493], [.8849, .6543], [.8929, .6483], [.9015, .6537],
         [.9072, .6531], [.9072, .4199], [.9023, .4126], [.8989, .4009], [.897, .3735], [.8882, .3745], [.8799, .3701]]
T10_S = [[.8105, .6826], [.8101, .7021], [.8179, .7139], [.8188, .7441], [.8247, .7529], [.8232, .7798], [.8291, .835],
         [.833, .8433], [.833, .8579], [.835, .8594], [.9072, .8579], [.9072, .6576], [.9005, .6583], [.8931, .6537],
         [.8851, .6597], [.8771, .6547], [.8689, .6608], [.8609, .6538], [.8531, .6597], [.8451, .6547], [.8369, .6608],
         [.8289, .6538], [.8209, .6598], [.8129, .6528], [.8065, .6573], [.8051, .6571]]
# el muro de tierra = franja de ±.0072 alrededor de un eje SUAVE (curva larga, no el diente de la grieta) que tapa
# toda la raja (queda sin tapar el 0,2 %, en la orilla), recortada a la orilla
T10_MURO = [[.8063, .6628], [.812, .6627], [.8256, .6605], [.8291, .6607], [.8388, .6625], [.8442, .6629], [.861, .6605],
            [.8775, .6629], [.8834, .6626], [.8965, .6605], [.9072, .6623], [.9072, .6476], [.9022, .6466],
            [.8963, .6461], [.8779, .6485], [.8665, .6465], [.8605, .6461], [.8442, .6485], [.8406, .6482],
            [.8308, .6464], [.8254, .6461], [.8105, .6484], [.8032, .6478]]
T10_GRIETA = [[.790, .652], [.806, .655], [.813, .650], [.821, .657], [.829, .651], [.837, .658], [.845, .652], [.853, .657],
              [.861, .651], [.869, .658], [.877, .652], [.885, .657], [.893, .651], [.901, .656], [.920, .654]]
T10_CN, T10_CS = [.864, .624], [.860, .686]       # campamento de cada César (ESQUEMA: la serie no los sitúa)
T10_ESQ = [.856, .655]                            # Edward Sallow, tendido sobre el muro (cabeza al oeste)


def _t10_arco(cen, r, a0, a1, n=30):
    """arco de circunferencia en u,v (grados; 90 = hacia el sur): la empalizada con su puerta hacia el muro."""
    return [[round(cen[0] + r * math.cos(math.radians(a)), 4), round(cen[1] + r * math.sin(math.radians(a)), 4)]
            for a in np.linspace(a0, a1, n)]


def _t10():
    k2, k3 = "c13_2", "c13_3"
    tLeg = W(k2, "legion")
    g0, g1 = tLeg - .2 - M, E(k3) + M

    def L_(t):                          # tiempo LOCAL para los campos que toma() no convierte (fuego, pasos de sallow_t10)
        return round(t - g0, 3)

    tGue, tCiv, tDos, tCes = W(k2, "guerra"), W(k2, "civil"), W(k2, "dos"), W(k2, "cesares")
    tCada, tUno, tFal, fin2 = W(k2, "cada"), W(k2, "uno"), W(k2, "falso"), E(k2)
    tEnt, tCam, tEsq, tEdw = W(k3, "entre"), W(k3, "campamentos"), W(k3, "esqueleto"), W(k3, "edward")
    tArm, tMano, tNota, tNom, tSuc = W(k3, "armadura"), W(k3, "mano"), W(k3, "nota"), W(k3, "nombre"), W(k3, "sucesor")
    tBaja = tSuc + .22                  # todo vuelve al papel ORIGINAL (U4) mientras la voz cierra «sucesor»

    def baja(e):                        # elev que acaba en el papel
        return [[tBaja, e], [tBaja + .65, 0]]

    SALE_FIN = [[tBaja + .4, 1], [tBaja + .9, 0]]
    OP_FIN = [[tBaja + .9, 1], [tBaja + 1.05, 0]]

    capas = [MAPA(oscuro=[[tEnt - .3, 0], [tEnt + .5, .12], [tBaja, .12], [tBaja + .8, 0]])]
    # --- «La Legión»: la orilla este entera sube en losa roja (tinte de facción .28) con su glow
    capas.append(dict(tipo="losa", poligono=T10_LEGION, grosor=.45, canto="#3a0d08", tinte=ROJO,
                      tinteK=[[tLeg, .03], [tLeg + .6, .28]], brillo=ROJO, brilloAncho=1.2,
                      elev=[[tLeg - .05, 0], [tLeg + .75, .8]], sale=[[tLeg - .15, 0], [tLeg + .3, 1]],
                      op=[[tLeg - .15, 0], [tLeg - .05, 1], [tGue, 1], [tGue + .04, 0]]))
    capas.append(polvo(tLeg, .8, poligono=T10_LEGION, n=40, trozos=0, tam=.7, vel=.6, sube=.5, color="#8a3a2a", semilla=57))
    # --- ★ «guerra civil»: la losa se raja (grieta roja que corre de la orilla al este) y se PARTE: el norte sube, el sur se hunde
    capas.append(dict(tipo="losa", poligono=T10_N, grosor=.45, canto="#3a0d08", tinte=ROJO, tinteK=.32, brillo=ROJO,
                      brilloAncho=1.3, elev=[[tGue, .8], [tCiv, .8], [tCiv + .6, 1.4]] + baja(1.4),
                      sale=SALE_FIN, op=[[tGue - .02, 0], [tGue, 1]] + OP_FIN,
                      brilloK=[[tGue, 1.75], [tCiv + .6, 1.0], [tEnt - .1, 1.0], [tEnt + .5, .35]],
                      estrella="«guerra civil» → la losa roja de la Legión se raja con una grieta que corre de la orilla "
                               "al este y se PARTE en dos: una mitad sube y la otra se hunde → principio 2"))
    capas.append(dict(tipo="losa", poligono=T10_S, grosor=.45, canto="#3a0d08", tinte=ROJO, tinteK=.24, brillo=ROJO,
                      brilloAncho=1.0, elev=[[tGue, .8], [tCiv, .8], [tCiv + .6, .45]] + baja(.45),
                      oscuro=[[tCiv, 0], [tCiv + .6, .15], [tBaja, .15], [tBaja + .6, 0]],
                      sale=SALE_FIN, op=[[tGue - .02, 0], [tGue, 1]] + OP_FIN,
                      brilloK=[[tCiv, 1.0], [tCiv + .6, 1.5], [tEnt - .1, 1.5], [tEnt + .5, .5]]))
    capas.append(ruta(T10_GRIETA, tGue - .05, .32, color=ROJO, ancho=.32, guion=2.4, hueco=.12, borde="#2a0503",
                      puntaColor="rgba(255,120,90,1)", puntaColor2="rgba(255,40,20,0)", op=[[tEnt - .4, 1], [tEnt - .05, 0]]))
    capas.append(polvo(tCiv, .8, poligono=T10_MURO, n=44, trozos=12, tam=.8, vel=1.0, sube=.7, color="#c8705a", semilla=61))
    capas.append(luz_flash(tCiv, T10_ESQ, color=ROJO, pico=240, y=3))
    # --- «dos Césares»: un pendón de la Legión cae en cada mitad (se clavan en «dos» y en «Césares»), vueltos 3/4 a cámara
    #     (integración 3-dic: caída más lenta que la de T5 —.7 s, no .45— para que la pieza no se repita igual)
    for (u, v), t, gi, an in ((T10_CN, tDos, 28, "cesar1"), (T10_CS, tCes, 62, "cesar2")):
        capas.append(dict(tipo="pendon", u=u, v=v, alto=2.6, t0=round(t - .55, 3), cae=.7, giro=gi, inclina=4,
                          color="#8e1b14", orla="#d8a63a", emblema=f"{R}/pegatinas/c13_legion.png",
                          haloColor="rgba(255,70,40,1)", ancla=an,
                          intensidad=[[tFal - .05, 0], [tFal + .12, .9], [tFal + .9, .3], [tEnt - .2, .3], [tEnt + .3, 0]]))
        capas.append(polvo(t + .15, .45, u=u, v=v, radio=.009, n=22, trozos=6, tam=.7, vel=1.2, sube=.45, color="#8a3a2a",
                           semilla=int(t * 7) % 97))
    # --- «cada uno llama falso al otro»: un rayo rojo de cada pendón al otro; se cruzan sobre la grieta
    capas.append(dict(tipo="mirada", de=T10_CN, a=T10_CS, dyDe=2.75, dyA=1.85, t0=tCada, dur=.45, t1=tEnt - .3, color=ROJO,
                      ancho=.07))
    capas.append(dict(tipo="mirada", de=T10_CS, a=T10_CN, dyDe=2.75, dyA=1.85, t0=tUno, dur=.45, t1=tEnt - .3, color=ROJO,
                      ancho=.07))
    # --- «Entre los dos campamentos»: el muro de tierra sube en la grieta (glow fósforo = la zona con foco) y brotan las
    # empalizadas (puerta hacia el muro; antorchas en «campamentos» + .6)
    capas.append(dict(tipo="losa", poligono=T10_MURO, grosor=1.3, canto="#04200c", tinteK=.03, brillo=FOSFORO, brilloAncho=.9,
                      elev=[[tEnt - .02, 0], [tEnt + .65, .9]] + baja(.9),
                      sale=[[tEnt - .12, 0], [tEnt + .35, 1]] + SALE_FIN, op=[[tEnt - .12, 0], [tEnt - .02, 1]] + OP_FIN))
    capas.append(polvo(tEnt, .8, poligono=T10_MURO, n=36, trozos=8, tam=.7, vel=.7, sube=.6, color="#4f9a5c", semilla=67))
    for cen, a0, a1, dt, sem in ((T10_CN, 125, 415, -.1, 81), (T10_CS, -55, 235, .05, 83)):
        capas.append(dict(tipo="empalizada", ruta=_t10_arco(cen, .015, a0, a1), paso=.32, alto=.7, grosor=.06,
                          t0=round(tCam + dt, 3), dur=.8, centro=cen, inclina=-18, fuego=L_(tCam + .6), cadaFuego=5,
                          color="#3a2414", punta="#b08a5a", semilla=sem))
    # --- ★ «esqueleto de Edward Sallow, con su armadura. Y en la mano, una nota…» (capa nueva sallow_t10)
    capas.append(polvo(tEsq, .9, u=T10_ESQ[0], v=T10_ESQ[1], radio=.011, n=30, trozos=6, tam=.55, vel=.55, sube=.45,
                       color="#a9b89a", semilla=91))
    capas.append(dict(tipo="sallow_t10", u=T10_ESQ[0], v=T10_ESQ[1], giro=180, largo=2.4, t0=round(tEsq - .1, 3),
                      armadura=L_(tArm), mano=L_(tMano), nota=L_(tNota), nombre=L_(tNom), sucesor=L_(tSuc), alzaNota=.9,
                      tamNota=.74, ancla="craneo", anclaNota="nota",
                      estrella="«esqueleto de Edward Sallow, con su armadura… en la mano, una nota» → el esqueleto sale de "
                               "la tierra sobre el muro, le CAE su armadura con la corona de laurel y de su mano sube la "
                               "nota, que se enciende renglón a renglón → principio 1"))
    capas.append(polvo(tArm + .26, .5, u=T10_ESQ[0], v=T10_ESQ[1], radio=.006, n=14, trozos=0, tam=.35, vel=.5, sube=.3,
                       color="#9aa88a", semilla=93))
    capas.append(dict(tipo="luz", xyz=[round((T10_ESQ[0] - .5) * 100, 2), 4.2, round((T10_ESQ[1] + .0025 - .5) * 100, 2)],
                      color=AMBAR, dist=7, decae=1.6,
                      intensidad=[[tNota, 0], [tNota + .5, 10], [tSuc, 14], [tBaja, 14], [tBaja + .7, 5]]))

    # integración 3-dic (crítica del lote 2): la cámara no baja de 14 u (antes 7,4-8,2 en «esqueleto … nota»: el papel del
    # Pip-Boy, ESRGAN de un original de 2048 px, salía blando); el esqueleto y la nota, algo más grandes para compensar
    camara = [dict(cam(g0, .845, .615, 46, 62, 62), y=.4), dict(cam(tGue, .848, .635, 38, 59, 58), y=.8),
              dict(cam(tDos, .855, .652, 25, 55, 52), y=1.2), dict(cam(W(k2, "llama"), .8585, .6515, 20, 53, 47), y=1.6),
              dict(cam(tEnt, .858, .6545, 17.5, 52, 42), y=1.8), dict(cam(tEsq, .856, .656, 15.5, 50, 37), y=2.1),
              dict(cam(tArm, .856, .656, 14.6, 49, 33), y=2.2), dict(cam(tNota, .8552, .657, 14, 50, 29), y=2.4),
              dict(cam(tSuc, .8552, .657, 14.4, 52, 26), y=2.3), dict(cam(g1, .856, .655, 16.5, 60, 22), y=.4)]

    hud = [dict(tipo="zona", t=g0, texto="ORILLA ESTE DEL COLORADO · TIERRA DE LA LEGIÓN"), dict(tipo="anio", t=g0, valor=2296),
           dict(tipo="marcador", ancla="legion", t0=tLeg + .15, t1=tGue - .05, titulo="LEGIÓN DE CÉSAR",
                sub="al este del Colorado", color=ROJO, lado="arriba", largo=80),
           dict(tipo="marcador", ancla="grieta", t0=tCiv, t1=tDos - .1, titulo="GUERRA CIVIL", sub="la Legión, partida en dos",
                color=ROJO, lado="arriba", largo=70),
           dict(tipo="marcador", ancla="cesar1", t0=tDos + .15, t1=tFal - .05, titulo="CÉSAR", sub="pretendiente 1",
                color=ROJO, lado="arriba", largo=45),
           dict(tipo="marcador", ancla="cesar2", t0=tCes + .15, t1=tFal - .05, titulo="CÉSAR", sub="pretendiente 2",
                color=ROJO, lado="arriba", largo=60),
           # revisión antes del render (3-dic, hallazgo 21, R44): los dos Césares de la serie con la CARA (infobox de
           # «Caesar (TV series)» y de «False Caesar» en la Fallout Wiki), cada uno del lado de su pendón
           dict(tipo="pegatina", slug="at_cesar_a", xy=(1610, 330), t0=tDos + .1, t1=tEnt - .3, tam=290, giro=4,
                titulo="UN CÉSAR · EPISODIO 3"),
           dict(tipo="pegatina", slug="at_cesar_b", xy=(320, 640), t0=tCes + .1, t1=tEnt - .3, tam=290, giro=-4,
                titulo="EL OTRO CÉSAR"),
           dict(tipo="marcador", ancla="cesar1", t0=tFal, t1=tEnt - .15, titulo="FALSO CÉSAR", sub="dice el otro",
                color=ROJO, lado="arriba", largo=45),
           dict(tipo="marcador", ancla="cesar2", t0=tFal, t1=tEnt - .15, titulo="FALSO CÉSAR", sub="dice el otro",
                color=ROJO, lado="arriba", largo=60),
           dict(tipo="zona", t=tEnt, texto="ENTRE LOS DOS CAMPAMENTOS · ESQUEMA"),
           dict(tipo="marcador", ancla="muro", t0=tEnt + .3, t1=tEsq - .1, titulo="EL MURO", sub="tierra entre los dos",
                lado="abajo", largo=60),
           dict(tipo="aviso", t0=tCam, t1=tEsq - .1, texto="ESQUEMA", sub="la serie no dice dónde están", xy=(1480, 880)),
           dict(tipo="marcador", ancla="craneo", t0=tEsq + .2, t1=tEdw - .05, titulo="EL ESQUELETO", lado="arriba", largo=60),
           dict(tipo="marcador", ancla="craneo", t0=tEdw, t1=tArm - .05, titulo="EDWARD SALLOW", sub="César, el fundador",
                color=ROJO, lado="arriba", largo=60),
           dict(tipo="marcador", ancla="craneo", t0=tArm, t1=tNota - .1, titulo="EDWARD SALLOW", sub="con su armadura",
                color=ROJO, lado="arriba", largo=60),
           # (hallazgos 10 y 21) los cuadros REALES del ep. 3 (página Caesar de la Fallout Wiki), grandes y en el mismo
           # sitio uno tras otro: el esqueleto con su armadura (antes: la foto de César VIVO del juego) y su mano con la nota
           dict(tipo="pegatina", slug="at_sallow_e3", xy=(1490, 690), t0=tEsq, t1=tMano - .25, tam=520, giro=3,
                titulo="EL ESQUELETO DE CÉSAR · EPISODIO 3"),
           dict(tipo="pegatina", slug="at_nota_e3", xy=(1490, 690), t0=tMano - .2, t1=g1 - .3, tam=520, giro=-3,
                titulo="LA NOTA EN SU MANO · EPISODIO 3"),
           dict(tipo="marcador", ancla="nota", t0=tNota + .1, t1=g1 - .2, titulo="LA NOTA", sub="el nombre de su sucesor",
                color=AMBAR, lado="arriba", largo=60)]
    hud = [{k: round(v, 3) if isinstance(v, float) else v for k, v in h.items()} for h in hud]

    toma("T10_legion_marcha", g0, g1, capas, camara, hud=hud,
         anclas=anclas(legion=[.857, .60, .9], grieta=[.862, .655, 1.0], muro=[.884, .655, .3]),
         desenfoque=[[g0, 6], [tDos, 7], [tEnt, 8], [tEsq, 9], [tSuc, 9], [g1, 7.5]],
         focoRango=.2, dofSano=True, sol=[-45, 75, 25],
         estrella=["«guerra civil» → la losa roja de la Legión se raja con una grieta que corre de la orilla al este y se "
                   "PARTE en dos: una mitad sube y la otra se hunde → principio 2",
                   "«esqueleto de Edward Sallow, con su armadura… en la mano, una nota» → el esqueleto sale de la tierra "
                   "sobre el muro, le CAE su armadura con la corona de laurel y de su mano sube la nota, que se enciende "
                   "renglón a renglón → principio 1"])


_t10()


# ======================================================================= T11 · House y las 77 ojivas (c14_1)
# «El día de la Gran Guerra, setenta y siete cabezas nucleares venían hacia Las Vegas. House desactivó cincuenta y nueve,
#  y los cañones láser del Lucky treinta y ocho derribaron otras nueve.» (dirigida frase por frase el 3-dic)
# Dato (_investigacion.md §4, wiki/Robert_House): 77 cabezas apuntaban a Las Vegas, la presa y sus alrededores; House
# desactivó 59 y los cañones láser del Lucky 38 destruyeron otras 9. La fecha (23-oct-2077) es la de la Gran Guerra en el
# canon (wiki/Great_War; anotada en _investigacion.md §4 el 3-dic). La voz no dice qué pasó con las
# 9 que sobran: siguen en el aire sin destino dibujado y se van con el fundido final (nada cae, nada estalla en tierra).
# · «El día de la Gran Guerra» → el valle de Las Vegas en el papel Pip-Boy visto desde el NORTE (el borde norte del papel
#   queda detrás de la cámara: cero vacío); el año del marco pasa a 2077 y el aviso «LA GRAN GUERRA · 23 DE OCTUBRE DE 2077».
# · «setenta y siete cabezas nucleares venían» → 77 ojivas NARANJA aparecen como contactos del Pip-Boy (un aro que se
#   abre) y bajan en línea hacia el valle desde el sur, el este y el oeste, con estela de humo y su sombra en el papel;
#   aviso «77 CABEZAS NUCLEARES».
# · «hacia Las Vegas» → la losa de la ciudad (contorno real de T1 sobre la rejilla de calles) sube con glow NARANJA,
#   marcador LAS VEGAS · OBJETIVO.
# · «House» → en el Lucky 38 se enciende el disco de RADAR cian (anillos que se abren) y su cara en el monitor (pegatina
#   c14_house con la CARA, §R44, abajo a la izquierda, lejos del cielo de las ojivas).
# · «desactivó cincuenta y nueve» → ★ el BRAZO del radar barre desde el Lucky 38 y cada ojiva cuya sombra toca se
#   APAGA EN EL AIRE (un hilo cian de puntos del disco a la ojiva, pierde la luz y la estela, cae y se desvanece) al ritmo
#   exacto del contador 0 → 59 (mismas curvas); las 18 que el brazo no apaga siguen encendidas: el problema que queda.
# · «y los cañones láser del Lucky treinta y ocho» → la losa baja, la cámara se arrima al Lucky 38: se encienden sus
#   cañones (luz cian), marcador CAÑONES LÁSER en el punto y la foto real del Lucky 38 (pegatina c5_lucky38).
# · «derribaron otras nueve» → 9 RAYOS láser (`mirada`) salen del Lucky 38, uno cada .375 s desde «láser» hasta «nueve»;
#   cada uno llega a SU ojiva justo cuando pasa por el punto (misma fórmula de vuelo en Python y en JS), la revienta en el
#   aire (destello, chispas y anillo de humo) y una mira del Pip-Boy la cuenta: 1/9 … 9/9.
# Formas que no repite: T1 (niebla de guerra con claros), T2-T6 (flechas al vacío, anillos de puesto, zarpazos,
# cucarachas, latido), _atlas_yermo «prime» (mininuke en arco que revienta en nova en el suelo): aquí nada toca tierra,
# todo pasa en el aire sobre la ciudad. Órbita con el giro SUBIENDO (152 → 187, desde el norte): al revés que T2-T6.
NV_T11 = [[0.416, 0.1874], [0.4829, 0.1846], [0.5314, 0.1886], [0.5486, 0.1943], [0.6143, 0.1931], [0.6183, 0.2314],
          [0.6114, 0.2686], [0.5989, 0.2771], [0.5989, 0.32], [0.584, 0.3486], [0.5783, 0.4], [0.5314, 0.4143],
          [0.4743, 0.4171], [0.4343, 0.4], [0.4171, 0.3486], [0.4274, 0.3086], [0.4143, 0.2514]]   # = NV_T1 (contorno real)
L38_T11 = [.494, .264]          # el Lucky 38: el mismo punto que T1 (punta norte del Strip, junto a the_strip_north_gate)
CANON_T11 = 1.6                 # altura de los cañones sobre el papel (la losa ya bajó cuando disparan)
DISCO_T11 = .9                  # altura del disco de radar (encima de la cara de la losa de la ciudad: .85)
k_T11 = "c14_1"
g0_T11, g1_T11 = F(k_T11) - M, E(k_T11) + M
tDia_T11, tGran_T11, tSet_T11, tNuc_T11 = W(k_T11, "dia"), W(k_T11, "gran"), W(k_T11, "setenta"), W(k_T11, "nucleares")
tLas_T11, tHou_T11, tDes_T11 = W(k_T11, "las"), W(k_T11, "house"), W(k_T11, "desactivo")
tCin_T11, tNue1_T11 = W(k_T11, "cincuenta"), W(k_T11, "nueve")
tCan_T11, tLsr_T11, tLuc_T11 = W(k_T11, "canones"), W(k_T11, "laser"), W(k_T11, "lucky")
tDer_T11, tOtr_T11, tNue2_T11 = W(k_T11, "derribaron"), W(k_T11, "otras"), W(k_T11, "nueve", 1)
tBaja_T11 = tLsr_T11 - 1.4      # la losa de la ciudad baja (op 0 en tBaja + 1.2, antes del primer rayo)


def _dentro_T11(pol, q):
    c, n = False, len(pol)
    for i in range(n):
        (ui, vi), (uj, vj) = pol[i], pol[i - 1]
        if (vi > q[1]) != (vj > q[1]) and q[0] < (uj - ui) * (q[1] - vi) / (vj - vi) + ui:
            c = not c
    return c


def _eoinv_T11(y):              # inversa de mg_fo._eo (1 − (1 − u)³): el contador del HUD rueda con esa curva
    return 1 - (1 - min(max(y, 0.0), 1.0)) ** (1 / 3)


def _vuelo_T11(o, t):           # = posOjiva() de capaOjivasT11 (atlas.js): recta de `a` a `b` (y = 0) en T s desde t0 + e
    s = (t - (tSet_T11 + o["e"])) / o["T"]
    return [o["a"][0] + (o["b"][0] - o["a"][0]) * s, o["a"][1] + (o["b"][1] - o["a"][1]) * s, o["a"][2] * (1 - s)]


def _rumbo_T11(p):              # rumbo desde el Lucky 38 (0 = norte, 90 = este), en grados; el mapa mide 100 x 100
    return math.degrees(math.atan2((p[0] - L38_T11[0]) * 100, -(p[1] - L38_T11[1]) * 100))


# --- cámara: el valle desde el NORTE (el borde norte del papel queda detrás: ni un píxel de vacío) y el giro SUBE
#     152 → 187 (al revés que T2-T6); arriba en cuadro = el sur, de donde bajan las ojivas; se arrima al Lucky 38
cam_T11 = [dict(t=g0_T11, u=.54, v=.31, dist=52, incl=57, giro=152, y=3),               # el valle; aún nada en el cielo
           dict(t=tSet_T11, u=.535, v=.305, dist=51, incl=57, giro=156, y=4),           # entran las 77 por arriba y los lados
           dict(t=tLas_T11, u=.515, v=.29, dist=47, incl=56, giro=163, y=5),            # la ciudad sube: el objetivo
           dict(t=tDes_T11, u=.505, v=.282, dist=45, incl=55.5, giro=168, y=6),         # el radar barre (abajo a la
           dict(t=tNue1_T11 + .3, u=.5, v=.277, dist=43, incl=55, giro=172, y=6),        #  derecha queda sitio: contador)
           dict(t=tLsr_T11 - .1, u=.497, v=.27, dist=37.5, incl=54, giro=179, y=7),      # junto al Lucky 38: los rayos
           dict(t=tNue2_T11, u=.495, v=.266, dist=35, incl=53, giro=185, y=7),
           dict(t=g1_T11, u=.494, v=.265, dist=34.5, incl=52.8, giro=187, y=7)]


def _pant_T11(p, t):            # píxel 1920x1080 de [u, v, alto] con la cámara de arriba (lineal entre claves; fov 35)
    ks = cam_T11
    j = max(0, min(len(ks) - 2, sum(1 for k in ks if k["t"] <= t) - 1))
    a, b = ks[j], ks[j + 1]
    s = min(max((t - a["t"]) / (b["t"] - a["t"]), 0), 1)
    q = {n: a[n] + (b[n] - a[n]) * s for n in ("u", "v", "dist", "incl", "giro", "y")}
    o = np.array([(q["u"] - .5) * 100, q["y"], (q["v"] - .5) * 100])
    ri, rg = math.radians(q["incl"]), math.radians(q["giro"])
    pos = o + q["dist"] * np.array([math.cos(ri) * math.sin(rg), math.sin(ri), math.cos(ri) * math.cos(rg)])
    f = (o - pos) / np.linalg.norm(o - pos); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); up = np.cross(r, f)
    d = np.array([(p[0] - .5) * 100, p[2], (p[1] - .5) * 100]) - pos
    z, th = d @ f, math.tan(math.radians(17.5))
    return (960 + (d @ r) / (z * th * 16 / 9) * 960, 540 - (d @ up) / (z * th) * 540) if z > 1 else (-1e4, -1e4)


def _en_cuadro_T11(p, t, mx=90, arriba=60):
    x, y = _pant_T11(p, t)
    return mx < x < 1920 - mx and 90 + arriba < y < 990 - mx


# --- 77 ojivas: blanco en el valle, 64 dentro de la ciudad y 13 justo alrededor («Las Vegas y sus alrededores»), SIN
#     apuntar a sitios con nombre (integración 3-dic, crítica del lote 2 / §R04-9: el reparto 7 Nellis + 6 Camp Golf del
#     director no sale de ninguna fuente); bajan del sur, el este y el oeste (nunca por detrás de la cámara, que está al
#     norte), sin tocar tierra en la toma. Cada una se sortea hasta que está EN CUADRO cuando la ciudad sube («Las») y
#     cuando el radar barre («desactivó»).
_r_T11 = np.random.RandomState(2077)
_blancos_T11 = []
while len(_blancos_T11) < 64:
    q = [.418 + .198 * _r_T11.rand(), .19 + .225 * _r_T11.rand()]
    if _dentro_T11(NV_T11, q):
        _blancos_T11.append(q)
while len(_blancos_T11) < 77:                                  # alrededores: hasta ~.025 fuera del contorno de la ciudad
    q = [.39 + .255 * _r_T11.rand(), .162 + .28 * _r_T11.rand()]
    if not _dentro_T11(NV_T11, q):
        _blancos_T11.append(q)
_orden_T11, _rumbos_T11 = _r_T11.permutation(77), _r_T11.permutation(77)
OJ_T11 = []
for i, b in enumerate(_blancos_T11):
    e = 1.75 * (1 - (1 - (_orden_T11[i] + 1) / 77) ** 1.6)     # entran de «setenta» a «nucleares», más al principio
    for n_ in range(600):                                      # rumbo repartido: 90 = este, 180 = sur, 270 = oeste
        rb = math.radians(80 + 200 * (_rumbos_T11[i] + _r_T11.rand()) / 77 if n_ < 300 else _r_T11.uniform(80, 280))
        rh, y0, T = _r_T11.uniform(.15, .30), _r_T11.uniform(12, 20), _r_T11.uniform(15, 19)
        o = dict(e=round(e, 3), a=[round(b[0] + math.sin(rb) * rh, 4), round(b[1] - math.cos(rb) * rh, 4), round(y0, 2)],
                 b=[round(b[0], 4), round(b[1], 4)], T=round(T, 2))
        if all(_en_cuadro_T11(_vuelo_T11(o, t), t) for t in (tLas_T11, tDes_T11 + .6)):
            break
    OJ_T11.append(o)

# --- las 9 que derriban los láseres: en cuadro en su instante (con sitio para su mira 1/9 arriba), lejos del Lucky 38 en
#     pantalla (el rayo se lee) y alternando el lado con el rayo anterior; las 9 más lejanas sobreviven y salen de cuadro
tGolpe_T11 = [tLsr_T11 + i * (tNue2_T11 - tLsr_T11) / 8 for i in range(9)]   # de «láser» a «nueve»: cada .375 s


def _nota_blanco_T11(o, t):
    p = _vuelo_T11(o, t)
    dh = math.hypot((p[0] - L38_T11[0]) * 100, (p[1] - L38_T11[1]) * 100)
    return abs(dh - 9) + abs(p[2] - 8) * .8 + (0 if _en_cuadro_T11(p, t, 140, 120) else 50)


def _lejos_T11(i, tg, previas):  # su mira 1/9… no pisa las de los dos golpes anteriores (siguen en pantalla)
    x, y = _pant_T11(_vuelo_T11(OJ_T11[i], tg), tg)
    return all(math.hypot(x - a, y - b) > 260 for a, b in (_pant_T11(q, tg) for q in previas[-2:]))


_libres_T11, GOLPE_T11, _pg_T11 = list(range(77)), [], []
for k, tg in enumerate(tGolpe_T11):
    cand = sorted(_libres_T11, key=lambda i: _nota_blanco_T11(OJ_T11[i], tg))
    cand = ([i for i in cand if _lejos_T11(i, tg, _pg_T11)] or cand)[:6]
    if GOLPE_T11:                                              # alterna el lado del rayo (rumbo) con el anterior
        r0 = _rumbo_T11(_vuelo_T11(OJ_T11[GOLPE_T11[-1]], tGolpe_T11[k - 1]))
        cand.sort(key=lambda i: -abs(((_rumbo_T11(_vuelo_T11(OJ_T11[i], tg)) - r0 + 180) % 360) - 180))
    GOLPE_T11.append(cand[0]); _libres_T11.remove(cand[0]); _pg_T11.append(_vuelo_T11(OJ_T11[cand[0]], tg))
_sobran_T11 = sorted(_libres_T11, key=lambda i: -_nota_blanco_T11(OJ_T11[i], tGolpe_T11[-1]))[:9]   # las más lejanas
APAGA_T11 = [i for i in _libres_T11 if i not in _sobran_T11]                                       # 59
assert len(APAGA_T11) == 59 and len(GOLPE_T11) == 9 and len(_sobran_T11) == 9

# --- ★ el barrido: la k-ésima ojiva apagada cae en el instante en que el contador 0 → 59 marca k (curva _eo de mg_fo,
#     1,2 s desde «desactivó»); el brazo pasa por su rumbo justo ahí (claves del brazo = esos rumbos, en orden horario)
tBarre_T11 = tDes_T11
_med_T11 = tBarre_T11 + .3
APAGA_T11.sort(key=lambda i: _rumbo_T11(_vuelo_T11(OJ_T11[i], _med_T11)))
BRAZO_T11, _prev_T11 = [], None
for k, i in enumerate(APAGA_T11):
    ta = tBarre_T11 + 1.2 * _eoinv_T11((k + 1) / 59)
    OJ_T11[i]["apaga"] = round(ta - tSet_T11, 3)
    rb = _rumbo_T11(_vuelo_T11(OJ_T11[i], ta))
    if _prev_T11 is not None:
        rb = max(rb, _prev_T11 + .4)                           # el brazo nunca retrocede (horario)
    BRAZO_T11.append([round(ta - tHou_T11, 3), round(rb, 2)]); _prev_T11 = rb
BRAZO_T11 = [[round(tBarre_T11 - tHou_T11 - .02, 3), round(BRAZO_T11[0][1] - 4, 2)]] + BRAZO_T11 + \
            [[round(BRAZO_T11[-1][0] + .35, 3), round(BRAZO_T11[-1][1] + 9, 2)]]
for k, i in enumerate(GOLPE_T11):
    OJ_T11[i]["golpe"] = round(tGolpe_T11[k] - tSet_T11, 3)
P_GOLPE_T11 = [[round(x, 4) for x in _vuelo_T11(OJ_T11[i], tGolpe_T11[k])] for k, i in enumerate(GOLPE_T11)]

capas_T11 = [MAPA()]
capas_T11 += LOSA(NV_T11, [(tLas_T11 - .05, tBaja_T11)], brillo=NARANJA, ancla="nv")   # «hacia Las Vegas»: el objetivo
capas_T11.append(dict(tipo="radar_t11", estrella=True, u=L38_T11[0], v=L38_T11[1], radio=26, y=DISCO_T11,
                      t0=round(tHou_T11, 3), t1=round(tLsr_T11 - .2, 3), brazo=BRAZO_T11, estela=38, color=CIAN))   # ★
capas_T11.append(dict(tipo="ojivas_t11", estrella=True, t0=round(tSet_T11, 3), ojivas=OJ_T11, centro=L38_T11,
                      yRadar=DISCO_T11, color=NARANJA, cian=CIAN, humo="#cfe9d4", vida=3, paso=.06, tam=1.0,
                      op=[[round(g1_T11 - .55, 3), 1], [round(g1_T11 - .05, 3), 0]]))     # termina en el papel limpio
capas_T11.append(dict(tipo="luz", xyz=[round((L38_T11[0] - .5) * 100, 2), CANON_T11, round((L38_T11[1] - .5) * 100, 2)],
                      color=CIAN, dist=26, decae=1.3, halo="rgba(150,240,255,1)", haloTam=5, haloMax=70,
                      intensidad=[[round(tCan_T11 - .1, 3), 0], [round(tCan_T11 + .3, 3), 70], [round(tNue2_T11 + .4, 3), 70],
                                  [round(g1_T11, 3), 0]]))                                 # «cañones»: el Lucky 38 se arma
for k, pg in enumerate(P_GOLPE_T11):        # «derribaron otras nueve»: cada rayo llega a su ojiva en el instante del golpe
    capas_T11.append(dict(tipo="mirada", de=L38_T11, a=pg[:2], dyDe=CANON_T11, dyA=pg[2], t0=round(tGolpe_T11[k] - .1, 3),
                          dur=.1, t1=round(tGolpe_T11[k] + .14, 3), color="#c8f8ff", ancho=.1))

_xyA_T11 = (1600, 700)          # avisos a la derecha (el texto va de x ≈ 1160 a 1560): ahí no pasa ninguna ojiva
HUD_T11 = [dict(tipo="zona", t=g0_T11, texto="LAS VEGAS"),
           dict(tipo="anio", t=g0_T11, valor=2296),
           dict(tipo="anio", t=tGran_T11, valor=2077),
           dict(tipo="aviso", t0=tDia_T11, t1=tSet_T11 + .2, texto="LA GRAN GUERRA", sub="23 DE OCTUBRE DE 2077", xy=_xyA_T11),
           dict(tipo="aviso", t0=tSet_T11 + .45, t1=tLas_T11 - .15, texto="77 CABEZAS NUCLEARES", sub="RUMBO A LAS VEGAS",
                xy=_xyA_T11),
           dict(tipo="marcador", ancla="nv", t0=tLas_T11 + .1, t1=tHou_T11 + .4, titulo="LAS VEGAS", sub="OBJETIVO",
                color=NARANJA, lado="abajo", largo=60),
           dict(tipo="pegatina", slug="c14_house", xy=(300, 790), t0=tHou_T11, t1=tCan_T11 - .2, tam=250, giro=-4,
                titulo="SR. HOUSE"),                                   # abajo a la izquierda: el cielo queda libre
           dict(tipo="contador", t0=round(tBarre_T11 - .2, 3), t1=tCan_T11 - .25, de=0, a=59, etiqueta="DESACTIVADAS POR HOUSE",
                xy=(1470, 820)),                                       # abajo a la derecha (832 x 302 px): sin ojivas
           dict(tipo="zona", t=tCan_T11, texto="LUCKY 38"),
           dict(tipo="pegatina", slug="c5_lucky38", xy=(1620, 250), t0=tCan_T11, t1=g1_T11, tam=270, giro=4,
                titulo="LUCKY 38"),                                    # arriba a la derecha: ahí no hay golpes
           dict(tipo="marcador", ancla="l38", t0=tCan_T11 + .1, t1=g1_T11, titulo="CAÑONES LÁSER", color=CIAN,
                lado="abajo", largo=50)]
HUD_T11 += [dict(tipo="marcador", ancla=f"golpe{k + 1}", t0=round(tg - .35, 3), t1=round(tg + .5, 3), titulo=f"{k + 1}/9",
                 color=CIAN, lado="arriba", largo=36) for k, tg in enumerate(tGolpe_T11)]
toma("T11_house_77", g0_T11, g1_T11, capas_T11, cam_T11, hud=HUD_T11, sol=[-45, 65, 25], focoRango=.25,
     anclas=anclas(l38=[*L38_T11, .3], **{f"golpe{k + 1}": pg for k, pg in enumerate(P_GOLPE_T11)}),
     desenfoque=[[g0_T11, 6], [tLas_T11, 7], [tLsr_T11 - .1, 7.5], [g1_T11, 7]],
     estrella=["«desactivó» → el brazo del radar de House barre desde el Lucky 38 y cada ojiva cuya sombra toca se "
               "APAGA en el aire (hilo cian, sin luz ni estela, cae y se desvanece) al ritmo del contador 0 → 59 → "
               "principios 2 y 6",
               "«derribaron otras nueve» → 9 rayos del Lucky 38 revientan cada ojiva en el aire y la mira del Pip-Boy las "
               "cuenta 1/9 … 9/9 → principio 4"])



if __name__ == "__main__":
    json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
    json.dump(HUD, open(os.path.join(AQUI, "tomas", "_hud.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(VENTANAS, open(os.path.join(AQUI, "tomas", "_ventanas.json"), "w", encoding="utf-8"), indent=1)
    # lo que el HUD mete encima de cada toma = eventos 2D para el chequeo de huecos (chequeo.py, `_eventos2d.json`)
    EV = {"_tiempos": "global"}
    for n, hs in HUD.items():
        EV[n] = sorted([[round(h.get("t0", h.get("t", 0)), 3),
                         f"{h['tipo']} {h.get('titulo') or h.get('texto') or h.get('l1') or h.get('etiqueta') or h.get('slug') or h.get('valor', '')}"]
                        for h in hs if h["tipo"] in ("marcador", "pegatina", "aviso", "sello", "contador", "reticula", "anio")])
    json.dump(EV, open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for n, (a, b) in LISTA.items():
        print(f"{n:24s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")
