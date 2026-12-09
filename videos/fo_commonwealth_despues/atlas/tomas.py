# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D (Pip-Boy) de «Fallout 4: qué pasó con la Commonwealth DESPUÉS» (Radio Yermo, 9-dic-2026).
Papel = el MAPA ORIGINAL del Pip-Boy de Fallout 4 (fondo del mapa interactivo de la wiki, `../mapas/commonwealth_original.png`)
llevado a 6K con ESRGAN y pasado por la rampa de fósforo de mg_fo (`../mapas/pipboy.py` → `../mapas/commonwealth_pip.jpg`).
Trae sus íconos y el marco de la zona jugable; NO trae letras: los nombres son marcadores 2D anclados (HUD, `hud.py`), nunca
letras inventadas sobre el papel (§9.2). Lugares: `../mapas/lugares.json` (428 marcadores de Map:Fo4_Commonwealth, u,v =
px/2048 del mapa original).
Cada toma se escribe en SEGUNDOS GLOBALES del video anclados a las PALABRAS de la voz (`../timeline.json`); `toma()` lo pasa a
tiempo local. El MP4 final (render + HUD) entra en efectos.py como FX tipo="video" (bloque TOMAS, como fo_mojave_despues).
  python videos/fo_commonwealth_despues/atlas/tomas.py   → atlas/tomas/*.json + _lista.json + _hud.json + _ventanas.json
  python nucleo/atlas3d/turno.py --yo fo_commonwealth_despues "python nucleo/atlas3d/render.py videos/fo_commonwealth_despues/atlas/tomas/<n>.json videos/fo_commonwealth_despues/atlas/render/<n>.mp4"
  python videos/fo_commonwealth_despues/atlas/hud.py [<n> …]     → atlas/final/<n>.mp4 (interfaz Pip-Boy de FO4 + fósforo)
Previos del canal con el kit (formas que NO se repiten, U7/§R58): videos/_atlas_yermo (7 tomas) y videos/fo_mojave_despues
(T1-T11). Sin wow.export en Fallout: el 3D grande solo es diorama del mapa (modo 1); figuras = fotos/pegatinas 2D ancladas.

CONTRATO DEL HUD (`HUD[toma] = [...]`, tiempos GLOBALES; lo dibuja hud.py encima del render):
  dict(tipo="marcador", ancla, t0, t1, titulo, sub=None, color=None|"#hex", lado="der"|"izq", largo=70)
       (cuadro de selección del mapa de FO4 que se cierra sobre el punto + rótulo al lado; NO el del Mojave)
  dict(tipo="foto", slug=<pegatinas/slug.png>, ancla=<id>, xy=(x, y) centro, t0, t1, tam=380, giro=-3, titulo)
       (tarjeta-foto con marco de fósforo y línea punteada a su punto, U17)
  dict(tipo="encendido", t0, dur=.45)    (la pantalla del Pip-Boy se prende; solo en el arranque del video)
  dict(tipo="pestana", t, texto="MAPA"|"RADIO"|"DATOS"|"INV"|"EST")   (la pestaña elegida cambia y parpadea)
  dict(tipo="zona", t, texto) · dict(tipo="anio", t, valor="07.2296")  (barra de abajo: zona a la izquierda, fecha a la derecha)
  dict(tipo="pegatina"|"aviso"|"contador"|"sello"|"reticula", …)       (piezas de mg_fo, como en el Mojave)
  Todo entre y ≈ 92 y 988 px. `python atlas/tomas.py` escribe tomas/_eventos2d.json para el chequeo de huecos.
Colores dentro del fósforo (§9.1): Minutemen = AZUL MILICIA, Hermandad = ACERO, Instituto = BLANCO, Ferrocarril = ROJO
LADRILLO, saqueadores/bandas = ÓXIDO, radiación/Mar Resplandeciente = ÁCIDO, bombas = NARANJA. Todo lo demás, verde.
"""
import json
import math
import os
import re
import unicodedata

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/fo_commonwealth_despues"
W_, H_ = 1920, 1080

_TLP = os.path.join(V, "timeline.json")
TL = json.load(open(_TLP, encoding="utf-8")) if os.path.exists(_TLP) else {"escenas": []}
FR = {f["key"]: f for e in TL["escenas"] for f in e.get("frases", [])}
L = {k: v["uv"] for k, v in json.load(open(os.path.join(V, "mapas", "lugares.json"), encoding="utf-8")).items()}
# el marco de la zona jugable que el propio mapa del Pip-Boy dibuja (medido en commonwealth_original.png, 2048 px)
MARCO = [[.137, .0147], [.984, .0147], [.984, .844], [.137, .844]]

FOSFORO, BRILLO = "#7dff8a", "#c8ffd2"
AZUL, ACERO, BLANCO, LADRILLO, OXIDO, ACIDO, NARANJA, AMBAR = ("#6fb7ff", "#9fd0ff", "#eaf6ee", "#d0553a", "#e07b39",
                                                              "#9dff3a", "#ffb347", "#ffc04a")


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def F(k):
    return FR[k]["t0"]


def E(k):
    return FR[k]["t1"]


def W(k, pal, n=0):
    """inicio GLOBAL de la n-ésima palabra de la frase k que empieza por `pal` (sin acentos; Whisper deja «d�as»)."""
    p = _n(pal)
    hits = [w["s"] for w in FR[k]["words"] if _n(w["w"]).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"{k}: no está «{pal}» ({FR[k]['texto'][:60]}…)")
    return hits[n]


def circulo(c, r, n=28):
    return [[round(c[0] + r * math.cos(a), 4), round(c[1] + r * math.sin(a), 4)] for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def envolvente(pts, margen=.012, pasadas=3):
    """contorno de un barrio a partir de sus marcadores REALES (no a ojo): envolvente convexa, inflada `margen` desde el
    centroide y redondeada con Chaikin."""
    P = np.array(pts, float)
    P = P[np.lexsort((P[:, 1], P[:, 0]))]

    def giro(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for p in P:
        while len(lo) >= 2 and giro(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in P[::-1]:
        while len(hi) >= 2 and giro(hi[-2], hi[-1], p) <= 0:
            hi.pop()
        hi.append(p)
    H = np.array(lo[:-1] + hi[:-1])
    c = H.mean(0)
    H = c + (H - c) * (1 + margen / np.maximum(np.linalg.norm(H - c, axis=1, keepdims=True), 1e-6))
    for _ in range(pasadas):
        Q = []
        for i in range(len(H)):
            a, b = H[i], H[(i + 1) % len(H)]
            Q += [a * .75 + b * .25, a * .25 + b * .75]
        H = np.array(Q)
    return [[round(float(x), 4), round(float(y), 4)] for x, y in H]


LISTA, HUD = {}, {}
VENTANAS = {}   # toma → [[a, b, beat], …] (GLOBALES): ahí efectos.py aparta la toma y se ve el clip real de debajo (U13)


def toma(nombre, g0, g1, capas, camara, hud=(), **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo; `hud` = CONTRATO DEL HUD (globales)."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = dict(c)
        for k in ("t0", "t1", "t", "abre", "t_rompe", "t_elegido"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        if isinstance(c.get("items"), list):
            c["items"] = [dict(it, t=round(it["t"] - g0, 3)) if isinstance(it.get("t"), (int, float)) else it for it in c["items"]]
        for k in ("relieve", "pinturaK", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "brilloK", "oscuro", "zoom",
                  "sat", "focoK", "quema"):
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
    c = dict(tipo="mapa", textura=f"{R}/mapas/commonwealth_pip.jpg", segs=64, relieve=0, orla=0, falda="#020a04")
    c.update(kw)
    return c


def cam(t, u, v, dist, incl, giro=0):
    return dict(t=round(t, 3), u=u, v=v, dist=dist, incl=incl, giro=giro)


def anclas(**kw):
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


def ruta(pts, t0, dur, color="#a8ffb8", ancho=.55, **kw):
    c = dict(tipo="ruta", ruta=pts, t0=round(t0, 3), dur=dur, color=color, borde="#05210c", ancho=ancho, guion=1.6, hueco=.7,
             punta=True, puntaColor="rgba(200,255,210,1)", puntaColor2="rgba(60,255,110,0)")
    c.update(kw)
    return c


M = .4          # cada toma se renderiza .4 s de más a cada lado para el fundido con lo de alrededor (efectos.py: solape .6)

# ======================================================================= TOMAS

# ======================================================================= T1 · intro_senal (intro_0, el GANCHO: 0-9,8 s)
# «Buenos días, Commonwealth. Aquí Radio Yermo, transmitiendo desde el techo de una parada Red Rocket, con vista a lo que
#  queda de Boston.» (dirigida frase por frase el 9-dic)
# · arranque → la pantalla del Pip-Boy se PRENDE (franja que se abre) sobre el mapa entero de la Commonwealth.
# · «Commonwealth» → el marco de la zona jugable que dibuja el propio mapa se enciende y se recorre (ruta por sus 4 lados).
# · «Radio Yermo» → la pestaña del Pip-Boy salta de MAPA a RADIO (parpadea) y un aviso «RADIO YERMO · EN EL AIRE».
# · «transmitiendo» → ★ la SEÑAL: tres frentes de onda salen de la Red Rocket y ENCIENDEN cada ícono del mapa original al
#   pasar (el verbo le pasa al mapa, principio 2); la pestaña vuelve a MAPA y la cámara se zambulle hacia el origen.
# · «el techo de una parada» → tarjeta-foto de la Red Rocket (cuadro del clip real del juego) con línea punteada a su ícono.
# · «Red Rocket» → la losa de la parada sube con glow y su marcador de FO4 se cierra sobre ella.
# · «con vista a» → la línea de vista (ruta punteada) se tiende de la Red Rocket a Boston y la cámara viaja con ella.
# · «lo que queda de Boston» → el centro de Boston (contorno = envolvente de sus marcadores reales: Diamond City, Boston
#   Common, Goodneighbor, Old North Church…) sube con glow; marcador BOSTON · LO QUE QUEDA. Termina en el papel con la losa.
# Formas que no repite: nada del Mojave (niebla de guerra T1) ni de _atlas_yermo (papel_intro con cenital); capa nueva
# `senal_radio_cw` (atlas.js, bloque fo_commonwealth_despues).
k_T1 = "intro_0"
g0_T1, g1_T1 = 0.0, E(k_T1) + M
tCom_T1, tAqui_T1, tRad_T1, tTra_T1 = W(k_T1, "commonwealth"), W(k_T1, "aqui"), W(k_T1, "radio"), W(k_T1, "transmitiendo")
tDes_T1, tTe_T1, tPar_T1, tRed_T1 = W(k_T1, "desde"), W(k_T1, "techo"), W(k_T1, "parada"), W(k_T1, "red")
tCon_T1, tVis_T1, tQue_T1, tBos_T1 = W(k_T1, "con"), W(k_T1, "vista"), W(k_T1, "queda"), W(k_T1, "boston")
RR_T1 = L["red_rocket_truck_stop"]
BOS_PTS_T1 = [L[k] for k in ("diamond_city", "boston_public_library", "trinity_plaza", "hubris_comics", "boston_common",
                             "mass_fusion_building", "boston_bugle_building", "old_north_church", "railroad_hq", "faneuil_hall",
                             "goodneighbor", "police_precinct_8", "trinity_tower")]
BOS_T1 = envolvente(BOS_PTS_T1, margen=.014)
BOSC_T1 = [round(float(np.mean([p[0] for p in BOS_PTS_T1])), 4), round(float(np.mean([p[1] for p in BOS_PTS_T1])), 4)]
RRPOL_T1 = circulo(RR_T1, .022, 30)
VISTA_T1 = [RR_T1, [round(RR_T1[0] + (BOSC_T1[0] - RR_T1[0]) * .5 + .01, 4), round(RR_T1[1] + (BOSC_T1[1] - RR_T1[1]) * .5 - .01, 4)],
            BOSC_T1]

capas_T1 = [MAPA()]
capas_T1.append(ruta(MARCO + [MARCO[0]], tCom_T1 - .05, 1.5, color=BRILLO, ancho=.38, guion=2.4, hueco=.9, punta=True,
                     op=[[tCom_T1, 1], [tTra_T1, 1], [tDes_T1 - .1, 0]]))   # se apaga antes de la zambullida
capas_T1.append(dict(tipo="senal_radio_cw", estrella=True, u=RR_T1[0], v=RR_T1[1], textura=f"{R}/mapas/commonwealth_pip.jpg",
                     t0=round(tTra_T1 - .05, 3), pulsos=3, cada=1.05, vel=34, ancho=2.4, estela=7, alcance=95,
                     color=BRILLO, ganancia=1.7, luz=45))
capas_T1 += LOSA(RRPOL_T1, [(tRed_T1 - .05, tVis_T1 + .3)], elev=.9, ancla="rr")
capas_T1.append(ruta(VISTA_T1, tCon_T1 + .02, 1.25, color=BRILLO, ancho=.5, guion=1.1, hueco=.8))
capas_T1 += LOSA(BOS_T1, [(tBos_T1 - .3, None)], elev=1.1, grosor=.5, ancla="boston")

cam_T1 = [cam(g0_T1, .53, .44, 96, 64, 0),                        # el mapa entero, la pantalla se prende
          cam(tCom_T1, .52, .43, 92, 63, -2),                      # deriva mientras se recorre el marco
          cam(tTra_T1, .45, .34, 76, 61, -5),                      # la señal sale: la cámara empieza a bajar hacia el origen
          cam(tPar_T1, .30, .16, 31, 56, -9),                      # sobre la Red Rocket
          cam(tRed_T1 + .25, .292, .15, 27, 55, -10),              # meseta: la losa sube, se lee el marcador
          cam(tVis_T1, .36, .22, 45, 54, -6),                      # «vista»: la cámara se va con la línea de vista
          cam(tBos_T1 + .1, .53, .40, 50, 56, 2),                  # llega a Boston
          cam(g1_T1, .55, .42, 47, 57, 4)]                         # empuje lentísimo
HUD_T1 = [dict(tipo="encendido", t0=g0_T1, dur=.45),
          dict(tipo="zona", t=g0_T1, texto="COMMONWEALTH"),
          dict(tipo="anio", t=g0_T1, valor="07.2296"),
          dict(tipo="pestana", t=tRad_T1, texto="RADIO"),
          dict(tipo="aviso", t0=tRad_T1 - .1, t1=tPar_T1 - .15, texto="RADIO YERMO", sub="EN EL AIRE", xy=(70, 250), anc="lm"),
          dict(tipo="pestana", t=tDes_T1, texto="MAPA"),
          dict(tipo="foto", slug="cw_red_rocket", ancla="rr", xy=(1450, 420), t0=tTe_T1, t1=tCon_T1 + .3, tam=420, giro=3,
               titulo="EL TECHO DE LA RED ROCKET"),
          dict(tipo="zona", t=tRed_T1, texto="PARADA RED ROCKET · CONCORD"),
          dict(tipo="marcador", ancla="rr", t0=tRed_T1 + .05, t1=tVis_T1 + .5, titulo="RED ROCKET", sub="JUNTO A SANCTUARY",
               lado="izq", largo=60),
          dict(tipo="zona", t=tBos_T1, texto="BOSTON"),
          dict(tipo="marcador", ancla="boston", t0=tBos_T1, t1=g1_T1, titulo="BOSTON", sub="LO QUE QUEDA", lado="der", largo=80)]
toma("T1_intro_senal", g0_T1, g1_T1, capas_T1, cam_T1, hud=HUD_T1, sol=[-45, 65, 25],
     anclas=anclas(rr=[*RR_T1, .9], boston=[*BOSC_T1, 1.1]),
     desenfoque=[[g0_T1, 5], [tTra_T1, 6], [tPar_T1, 8], [tVis_T1, 7], [tBos_T1 + .1, 8], [g1_T1, 8]],
     estrella="«transmitiendo» → la señal de Radio Yermo sale de la Red Rocket y ENCIENDE cada ícono del mapa original al "
              "pasar (tres frentes de onda) → principio 2")


# ======================================================================= T2 · intro_lugares (intro_4, 44,8-52,3 s)
# «Hoy recorremos la Commonwealth» → plano general que GIRA despacio sobre el mapa entero.
# «lugar por lugar» → ★ en cada lugar del video (en el orden de los capítulos) un palito de luz sube y una FICHA numerada se
#   levanta de acostada a ponerse de pie (capa nueva `fichas_pie_cw`).
# «nueve años después» → la fecha de la barra del Pip-Boy rueda año por año: 10.2287 → 07.2296.
k_T2 = "intro_4"
g0_T2, g1_T2 = F(k_T2) - M, E(k_T2) + M
tRec_T2, tLug_T2, tPie_T2, tNue_T2 = W(k_T2, "recorremos"), W(k_T2, "lugar"), W(k_T2, "pie"), W(k_T2, "nueve")
ORDEN_T2 = ["museum_of_freedom", "sanctuary_hills", "diamond_city", "goodneighbor", "crater_of_atom", "nuka_world_transit_center",
            "the_castle", "railroad_hq", "the_institute", "the_prydwen"]
paso_T2 = (tPie_T2 - tLug_T2) / (len(ORDEN_T2) - 1)
capas_T2 = [MAPA(), dict(tipo="fichas_pie_cw", estrella=True, alto=4.5, tam=6.4, color=BRILLO,
                         items=[dict(u=L[k][0], v=L[k][1], n=i + 1, t=round(tLug_T2 + i * paso_T2, 3)) for i, k in enumerate(ORDEN_T2)])]
cam_T2 = [cam(g0_T2, .5, .5, 96, 52, -16), cam(tLug_T2, .49, .5, 93, 55, -6), cam(tNue_T2, .48, .49, 90, 58, 8),
          cam(g1_T2, .48, .49, 88, 59, 14)]
HUD_T2 = [dict(tipo="zona", t=g0_T2, texto="COMMONWEALTH"), dict(tipo="anio", t=g0_T2, valor="10.2287"),
          dict(tipo="pegatina", slug="i_boston", titulo="LA COMMONWEALTH", t0=tRec_T2, t1=tLug_T2 + 1.6, xy=(1600, 760), tam=300, giro=4)]
HUD_T2 += [dict(tipo="anio", t=round(tNue_T2 + i * .075, 3), valor=f"{10 if i < 8 else 7:02d}.{2288 + i}") for i in range(9)]
toma("T2_intro_lugares", g0_T2, g1_T2, capas_T2, cam_T2, hud=HUD_T2, sol=[-40, 62, 20],
     desenfoque=[[g0_T2, 5], [g1_T2, 6]],
     estrella="«lugar por lugar» → en cada lugar del video una ficha numerada se pone DE PIE, en el orden de los capítulos")


# ======================================================================= T3 · linea_111 (linea_0, desde «veintitrés»)
# (lo de antes, «Primero, las fechas. Fallout cuatro empieza», es clip real: la toma entra en la fecha)
# «el veintitrés de octubre de 2287» → la barra del Pip-Boy rebobina a 10.2287; la cámara baja hacia el Refugio 111, que
#   está cubierto de ★ ESCARCHA (agujas de hielo que crecen sobre el mapa: capa nueva `escarcha_cw`).
# «cuando sales» → la escarcha se AGRIETA y se desprende celda a celda; foto del refugio.
# «del Refugio ciento once» → la losa del refugio sube; marcador.
# «doscientos diez años congelado» → contador 0 → 210 AÑOS; la cámara se aparta e inclina.
k_T3 = "linea_0"
g0_T3, g1_T3 = W(k_T3, "veintitres") - .45, E(k_T3) + M
tVei_T3, tOct_T3, tCua_T3, tSal_T3 = W(k_T3, "veintitres"), W(k_T3, "octubre"), W(k_T3, "cuando"), W(k_T3, "sales")
tRef_T3, tDos_T3, tCon_T3 = W(k_T3, "refugio"), W(k_T3, "doscientos", 1), W(k_T3, "congelado")
V111 = L["vault_111"]
capas_T3 = [MAPA(), dict(tipo="escarcha_cw", estrella=True, u=V111[0], v=V111[1], radio=4.6, t0=round(g0_T3 + .1, 3), crece=3.2,
                         t_rompe=round(tSal_T3 + .05, 3), color="#d8f6ff", dy=.1, semilla=11)]
capas_T3 += LOSA(circulo(V111, .02, 30), [(tRef_T3 - .05, None)], elev=.9, ancla="v111")
cam_T3 = [cam(g0_T3, .29, .11, 30, 58, -4), cam(tCua_T3, .215, .085, 30, 58, -4), cam(tRef_T3 + .4, .2, .08, 20, 56, -2),
          cam(tDos_T3, .2, .08, 20, 65, -2), cam(g1_T3, .2, .08, 20, 70, -2)]
HUD_T3 = [dict(tipo="zona", t=g0_T3, texto="SANCTUARY HILLS"), dict(tipo="anio", t=g0_T3, valor="07.2296"),
          dict(tipo="anio", t=tOct_T3, valor="10.2287"),
          dict(tipo="foto", slug="l_refugio111", ancla="v111", xy=(1460, 430), t0=tCua_T3, t1=tDos_T3 - .2, tam=380, giro=-3,
               titulo="EL REFUGIO 111"),
          dict(tipo="zona", t=tRef_T3, texto="REFUGIO 111"),
          dict(tipo="marcador", ancla="v111", t0=tRef_T3 + .1, t1=g1_T3, titulo="REFUGIO 111", sub="SALES AQUÍ", lado="izq", largo=60),
          dict(tipo="contador", t0=tDos_T3 - .1, t1=g1_T3, a=210, unidad="AÑOS", etiqueta="CONGELADO", xy=(1440, 300))]
toma("T3_linea_111", g0_T3, g1_T3, capas_T3, cam_T3, hud=HUD_T3, sol=[-45, 60, 25], anclas=anclas(v111=[*V111, .9]),
     desenfoque=[[g0_T3, 6], [tSal_T3, 8], [g1_T3, 7]],
     estrella="«sales del Refugio» → la escarcha que cubre el refugio se agrieta y se desprende celda a celda")


# ======================================================================= T4 · concord_jared (c1_5 + c1_6)
# «los saqueadores que atacan Concord» → flecha de óxido de Lexington a Concord; la losa de Concord sube.
# «vienen por ella» → foto de Mamá Murphy clavada en Concord.
# [VENTANA: «Años antes, Mamá Murphy le vio el futuro a un niño… Pasó.» = clip real]
# «Y Jared, ya jefe de los saqueadores» → Lexington sube teñida de óxido; foto de Jared.
# «la persigue desde entonces» → ★ HUELLAS de bota que caminan de Lexington a Concord, a paso constante.
k_T4a, k_T4b = "c1_5", "c1_6"
g0_T4, g1_T4 = F(k_T4a) - M, E(k_T4b) + M
tSaq_T4, tCon_T4, tVie_T4, tEll_T4 = W(k_T4a, "saqueadores"), W(k_T4a, "concord"), W(k_T4a, "vienen"), W(k_T4a, "ella")
tPas_T4, tJar_T4, tPer_T4 = W(k_T4b, "paso"), W(k_T4b, "jared", 1), W(k_T4b, "persigue")
V0_T4, V1_T4 = round(F(k_T4b) + .25, 3), round(tPas_T4 - .15, 3)
LEX, MUS = L["lexington"], L["museum_of_freedom"]
CON_T4 = [round((L["concord"][0] + MUS[0]) / 2, 4), round((L["concord"][1] + MUS[1]) / 2, 4)]
capas_T4 = [MAPA(), dict(tipo="flecha", de=LEX, a=CON_T4, t0=round(tSaq_T4 - .05, 3), dur=1.0, color=OXIDO, ancho=.45, curva=.05,
                         op=[[V0_T4, 1], [V0_T4 + .3, 0]])]
capas_T4 += LOSA(circulo(CON_T4, .024, 30), [(tCon_T4 - .1, None)], elev=.9, ancla="concord")
capas_T4 += LOSA(circulo(LEX, .022, 30), [(tJar_T4 - .1, None)], elev=.8, ancla="lex", tinte=OXIDO, tinteK=.25, brillo=OXIDO)
capas_T4.append(dict(tipo="huellas", estrella=True,
                     ruta=[LEX, [round((LEX[0] + CON_T4[0]) / 2 + .015, 4), round((LEX[1] + CON_T4[1]) / 2, 4)], CON_T4],
                     t0=round(tPer_T4 - .1, 3), dur=2.3, paso=1.3, tam=1.25, lado=.36, color="#ffb08a", dy=.08))
cam_T4 = [cam(g0_T4, .38, .22, 34, 58, -8), cam(tSaq_T4, .37, .21, 30, 55, -4), cam(tCon_T4 + .2, .33, .17, 23, 56, -10),
          cam(V0_T4, .33, .17, 22, 56, -11), cam(V1_T4, .40, .25, 25, 52, 6), cam(tJar_T4 + .3, .405, .255, 24, 52, 7),
          cam(tPer_T4, .37, .215, 33, 58, 0), cam(g1_T4, .365, .21, 35, 59, -2)]
HUD_T4 = [dict(tipo="zona", t=g0_T4, texto="CONCORD"), dict(tipo="anio", t=g0_T4, valor="10.2287"),
          dict(tipo="marcador", ancla="concord", t0=tCon_T4 + .05, t1=tVie_T4, titulo="CONCORD", sub="MUSEO DE LA LIBERTAD", lado="izq", largo=60),
          dict(tipo="foto", slug="c1_murphy", ancla="concord", xy=(1430, 420), t0=tVie_T4 - .1, t1=V0_T4 + .3, tam=380, giro=3,
               titulo="VIENEN POR MAMÁ MURPHY"),
          dict(tipo="zona", t=V1_T4, texto="LEXINGTON"),
          dict(tipo="foto", slug="c1_jared", ancla="lex", xy=(1450, 700), t0=tJar_T4, t1=g1_T4, tam=360, giro=-3,
               titulo="JARED · JEFE DE LOS SAQUEADORES")]
VENTANAS["T4_concord_jared"] = [[V0_T4, V1_T4, k_T4b]]
toma("T4_concord_jared", g0_T4, g1_T4, capas_T4, cam_T4, hud=HUD_T4, sol=[-50, 58, 20],
     anclas=anclas(concord=[*CON_T4, .9], lex=[*LEX, .8]),
     desenfoque=[[g0_T4, 6], [tCon_T4, 8], [tPer_T4, 7], [g1_T4, 7]],
     estrella="«la persigue desde entonces» → pisadas de bota caminan de Lexington a Concord, a paso constante")


# ======================================================================= T5 · sanctuary_1775 (c2_2)
# «Y Sanctuary» → la losa de Sanctuary sube.
# «sobre un terreno real» → ★ el Pip-Boy se REGRADÚA: una retícula de paralelos y meridianos se tiende sobre Sanctuary y
#   Concord (rutas finas) y su esquina marca las coordenadas REALES del puente de Old North (42°28′ N · 71°21′ O).
# «el parque histórico de Concord» → foto real del parque.
# «donde empezó la guerra de independencia» → sello 19·IV·1775; la cámara se inclina y gira.
k_T5 = "c2_2"
g0_T5, g1_T5 = F(k_T5) - M, E(k_T5) + M
tSan_T5, tTer_T5, tPar_T5, tDon_T5, tGue_T5 = (W(k_T5, "sanctuary"), W(k_T5, "terreno"), W(k_T5, "parque"), W(k_T5, "donde"),
                                              W(k_T5, "guerra"))
SAN = L["sanctuary_hills"]
U0_T5, U1_T5, V0g_T5, V1g_T5 = .17, .40, .035, .215
capas_T5 = [MAPA()]
capas_T5 += LOSA(circulo(SAN, .022, 30), [(tSan_T5 - .1, None)], elev=.9, ancla="san")
lineas_T5 = ([[[U0_T5, v], [U1_T5, v]] for v in np.linspace(V0g_T5, V1g_T5, 5)] +
             [[[u, V0g_T5], [u, V1g_T5]] for u in np.linspace(U0_T5, U1_T5, 6)])
for i, ln in enumerate(lineas_T5):
    capas_T5.append(ruta([[round(float(a), 4), round(float(b), 4)] for a, b in ln], tTer_T5 + i * .09, .55, color=BRILLO, ancho=.11,
                         guion=.9, hueco=.45, punta=False, op=[[tTer_T5, 1], [tGue_T5 + .3, 1], [g1_T5, .35]]))
cam_T5 = [cam(g0_T5, .235, .095, 24, 60, -6), cam(tTer_T5, .26, .115, 32, 68, -2), cam(tPar_T5, .285, .125, 40, 74, 0),
          cam(tGue_T5, .285, .13, 36, 54, 10), cam(g1_T5, .29, .135, 33, 50, 14)]
HUD_T5 = [dict(tipo="zona", t=g0_T5, texto="SANCTUARY HILLS"), dict(tipo="anio", t=g0_T5, valor="07.2296"),
          dict(tipo="marcador", ancla="san", t0=tSan_T5 + .05, t1=tTer_T5 + .2, titulo="SANCTUARY", sub="TU CASA", lado="der", largo=60),
          dict(tipo="marcador", ancla="grid", t0=tTer_T5 + .7, t1=g1_T5, titulo="42°28' N · 71°21' O", sub="COORDENADAS REALES",
               lado="der", largo=70),
          dict(tipo="foto", slug="c2_concord_real", ancla="san", xy=(1440, 760), t0=tPar_T5, t1=g1_T5, tam=400, giro=2,
               titulo="PARQUE HISTÓRICO · CONCORD REAL"),
          dict(tipo="sello", t0=tDon_T5 + .3, t1=g1_T5, l1="19·IV·1775", l2="AQUÍ EMPEZÓ LA GUERRA", xy=(560, 800), color=AMBAR,
               giro=-7, escala=.8)]
toma("T5_sanctuary_1775", g0_T5, g1_T5, capas_T5, cam_T5, hud=HUD_T5, sol=[-35, 64, 25],
     anclas=anclas(san=[*SAN, .9], grid=[U0_T5, V0g_T5, .1]),
     desenfoque=[[g0_T5, 7], [tTer_T5, 5], [tGue_T5, 7], [g1_T5, 8]],
     estrella="«sobre un terreno real» → el Pip-Boy se regradúa con la retícula de coordenadas reales de Concord")


# ======================================================================= T6 · diamond_corte (c3_2 + c3_3)
# «en Diamond City ondean las banderas de la facción que ganó» → losa de la Gran Joya Verde; las 4 banderas de facción
#   (Minutemen, Hermandad, Instituto, Ferrocarril) suben alrededor.
# [VENTANA: «Y si gana el Instituto, su director habla por la radio… somos el futuro.» = clip real]
# «una misión que se cortó» → sello CONTENIDO CORTADO.
# «si te volvías enemigo del Instituto» → la losa del Instituto sube, blanca.
# «este invadía Diamond City» → ★ tres flechas de BOCETO (trazo discontinuo) del Instituto a Diamond City… y un tajo
#   ámbar las CORTA: se apagan a medio camino.
k_T6a, k_T6b = "c3_2", "c3_3"
g0_T6, g1_T6 = F(k_T6a) - M, E(k_T6b) + M
tDia_T6, tBan_T6, tY_T6 = W(k_T6a, "diamond"), W(k_T6a, "banderas"), W(k_T6a, "y")
tMis_T6, tCor_T6, tEne_T6, tIns_T6, tInv_T6, tCity_T6 = (W(k_T6b, "mision"), W(k_T6b, "corto"), W(k_T6b, "enemigo"),
                                                         W(k_T6b, "instituto"), W(k_T6b, "invadia"), W(k_T6b, "city"))
V0_T6, V1_T6 = round(tY_T6 + .1, 3), round(F(k_T6b) - .2, 3)
DC, INS = L["diamond_city"], L["the_institute"]
capas_T6 = [MAPA()]
capas_T6 += LOSA(circulo(DC, .02, 30), [(tDia_T6 - .1, None)], elev=.9, ancla="dc")
for i, (col, a) in enumerate([(AZUL, 0), (ACERO, 1.57), (BLANCO, 3.14), (LADRILLO, 4.71)]):
    capas_T6.append(dict(tipo="bandera", u=round(DC[0] + .027 * math.cos(a + .6), 4), v=round(DC[1] + .027 * math.sin(a + .6), 4),
                         t0=round(tBan_T6 + i * .14, 3), t1=V0_T6 + .2, alto=3.2, color=col, giro=20 + 35 * i))
capas_T6 += LOSA(circulo(INS, .018, 30), [(tIns_T6 - .1, None)], elev=.7, ancla="ins", tinte=BLANCO, tinteK=.18, brillo=BLANCO)
for i, off in enumerate((-.012, 0, .012)):
    mid = [round((INS[0] + DC[0]) / 2 + off * 1.6 + .01, 4), round((INS[1] + DC[1]) / 2 - off * .5, 4)]
    capas_T6.append(ruta([[round(INS[0] + off, 4), round(INS[1] + .012, 4)], mid, [round(DC[0] + off * .7, 4), round(DC[1] - .02, 4)]],
                         tInv_T6 - .2 + i * .12, 1.3, color=BLANCO, ancho=.42, guion=.7, hueco=.55,
                         op=[[tCity_T6 + .2, 1], [tCity_T6 + .75, .12]]))
CORTE_T6 = [[.443, .478], [.515, .462]]
capas_T6.append(ruta(CORTE_T6, tCity_T6 + .05, .3, color=AMBAR, ancho=.7, guion=40, hueco=.01, punta=False))
cam_T6 = [cam(g0_T6, .48, .535, 30, 56, -6), cam(tBan_T6, .472, .535, 19, 48, 6), cam(V0_T6, .472, .535, 18, 47, 8),
          cam(V1_T6, .475, .48, 34, 62, -4), cam(tInv_T6, .475, .475, 31, 64, -3), cam(g1_T6, .476, .475, 29, 67, -1)]
HUD_T6 = [dict(tipo="zona", t=g0_T6, texto="DIAMOND CITY"), dict(tipo="anio", t=g0_T6, valor="07.2296"),
          dict(tipo="foto", slug="c3_diamond", ancla="dc", xy=(1450, 410), t0=tDia_T6, t1=V0_T6 + .3, tam=380, giro=-3,
               titulo="LA GRAN JOYA VERDE"),
          dict(tipo="sello", t0=tCor_T6 + .02, t1=tIns_T6 - .2, l1="CONTENIDO CORTADO", l2="UNA MISIÓN QUE NO SALIÓ", xy=(960, 300),
               color=AMBAR, giro=-6, escala=.75),
          dict(tipo="zona", t=tIns_T6, texto="EL INSTITUTO CONTRA DIAMOND CITY"),
          dict(tipo="marcador", ancla="ins", t0=tIns_T6, t1=g1_T6, titulo="EL INSTITUTO", sub="INVADE DIAMOND CITY", lado="izq", largo=60,
               color=BLANCO)]
VENTANAS["T6_diamond_corte"] = [[V0_T6, V1_T6, k_T6a]]
toma("T6_diamond_corte", g0_T6, g1_T6, capas_T6, cam_T6, hud=HUD_T6, sol=[-50, 60, 20],
     anclas=anclas(dc=[*DC, .9], ins=[*INS, .7]),
     desenfoque=[[g0_T6, 6], [tBan_T6, 9], [V1_T6, 6], [g1_T6, 7]],
     estrella="«este invadía Diamond City» → flechas de boceto del Instituto a Diamond City que un tajo CORTA a medio camino")


# ======================================================================= T7 · goodneighbor (c4_1 + c4_2)
# «Hancock, el alcalde necrófago de Goodneighbor» → losa de Goodneighbor; foto de Hancock.
# «se llama John McDonough» → el marcador cambia de nombre.
# «el hermano del alcalde de Diamond City» → la losa de Diamond City sube y un hilo de luz une las dos ciudades.
# «se fue cuando su hermano echó a los necrófagos» → ★ ÉXODO: una columna de puntos sale de Diamond City y fluye a
#   Goodneighbor (capa nueva `exodo_cw`); el último llega solo…
# «se volvió necrófago a propósito» → … y se vuelve verde ácido, crece y late.
k_T7a, k_T7b = "c4_1", "c4_2"
g0_T7, g1_T7 = F(k_T7a) - M, E(k_T7b) + M
tHan_T7, tJoh_T7, tHer_T7, tDia_T7 = W(k_T7a, "hancock"), W(k_T7a, "john"), W(k_T7a, "hermano"), W(k_T7a, "diamond")
tEch_T7, tVol_T7, tPro_T7 = W(k_T7b, "echo"), W(k_T7b, "volvio"), W(k_T7b, "proposito")
GN = L["goodneighbor"]
MID_T7 = [round((DC[0] + GN[0]) / 2, 4), round((DC[1] + GN[1]) / 2 + .012, 4)]
capas_T7 = [MAPA()]
capas_T7 += LOSA(circulo(GN, .016, 30), [(tHan_T7 - .1, None)], elev=.9, ancla="gn")
capas_T7 += LOSA(circulo(DC, .02, 30), [(tDia_T7 - .15, None)], elev=.9, ancla="dc")
capas_T7.append(ruta([GN, MID_T7, DC], tHer_T7, .9, color=BRILLO, ancho=.3, guion=.5, hueco=.35, punta=False,
                     op=[[tEch_T7 - .2, 1], [tEch_T7 + .3, .25]]))
capas_T7.append(dict(tipo="exodo_cw", estrella=True, ruta=[DC, [MID_T7[0], round(MID_T7[1] - .004, 4)], GN], t0=round(tEch_T7 - .05, 3),
                     n=34, dur=1.6, viaje=1.7, tam=.9, color=BRILLO, colorElegido=ACIDO, t_elegido=round(tPro_T7 - .05, 3), dy=1.2,
                     semilla=9))
cam_T7 = [cam(g0_T7, .61, .465, 22, 58, 6), cam(tJoh_T7, .605, .468, 20, 55, 9), cam(tHer_T7, .545, .495, 34, 60, 0),
          cam(tEch_T7, .54, .5, 32, 56, -5), cam(tVol_T7, .59, .475, 24, 52, -9), cam(g1_T7, .605, .468, 19, 50, -12)]
HUD_T7 = [dict(tipo="zona", t=g0_T7, texto="GOODNEIGHBOR"), dict(tipo="anio", t=g0_T7, valor="07.2296"),
          dict(tipo="foto", slug="c4_hancock", ancla="gn", xy=(1450, 430), t0=tHan_T7 + .05, t1=tJoh_T7 - .1, tam=380, giro=3,
               titulo="HANCOCK · ALCALDE"),
          dict(tipo="marcador", ancla="gn", t0=tJoh_T7, t1=tEch_T7 - .1, titulo="JOHN McDONOUGH", sub="SU NOMBRE REAL", lado="der", largo=60),
          dict(tipo="foto", slug="c3_mcdonough", ancla="dc", xy=(520, 380), t0=tDia_T7, t1=tEch_T7 + .4, tam=340, giro=-3,
               titulo="SU HERMANO · EL ALCALDE"),
          dict(tipo="zona", t=tEch_T7, texto="DE DIAMOND CITY A GOODNEIGHBOR"),
          dict(tipo="marcador", ancla="gn", t0=tPro_T7 + .1, t1=g1_T7, titulo="HANCOCK", sub="NECRÓFAGO A PROPÓSITO", lado="der",
               largo=70, color=ACIDO)]
toma("T7_goodneighbor", g0_T7, g1_T7, capas_T7, cam_T7, hud=HUD_T7, sol=[-40, 62, 22],
     anclas=anclas(gn=[*GN, .9], dc=[*DC, .9]),
     desenfoque=[[g0_T7, 7], [tHer_T7, 6], [tVol_T7, 8], [g1_T7, 9]],
     estrella="«echó a los necrófagos» → una columna de puntos sale de Diamond City a Goodneighbor y el último se vuelve ácido")


# ======================================================================= T8 · mar_cero (c6_1)
# «Es la zona cero» → la losa del Cráter de Atom sube teñida de ácido; foto del Mar Resplandeciente.
# «La bomba… el 23 de octubre de 2077» → la barra rebobina a 10.2077.
# «estalló aquí» → ★ HONGO: destello, tallo que sube y sombrero que se abre (capa nueva `hongo_cw`) + onda de choque.
# «y el hongo se vio desde Sanctuary» → la cámara se aleja hasta tener Sanctuary y el hongo en el cuadro; línea de vista.
k_T8 = "c6_1"
g0_T8, g1_T8 = F(k_T8) - M, E(k_T8) + M
tZon_T8, tBom_T8, tOct_T8, tEst_T8, tHon_T8, tSan_T8 = (W(k_T8, "zona"), W(k_T8, "bomba"), W(k_T8, "octubre"), W(k_T8, "estallo"),
                                                       W(k_T8, "hongo"), W(k_T8, "sanctuary"))
CRA = L["crater_of_atom"]
capas_T8 = [MAPA()]
capas_T8 += LOSA(circulo(CRA, .03, 34), [(tZon_T8 - .1, None)], elev=.8, ancla="cra", tinte=ACIDO, tinteK=.22, brillo=ACIDO)
capas_T8.append(dict(tipo="hongo_cw", estrella=True, u=CRA[0], v=CRA[1], t0=round(tEst_T8, 3), alto=18, radio=8, luz=2600, semilla=23))
capas_T8.append(dict(tipo="nova", u=CRA[0], v=CRA[1], radio=16, t0=round(tEst_T8 + .05, 3), t1=round(tEst_T8 + 1.4, 3), cada=9,
                     color=ACIDO, dy=.3))
capas_T8.append(ruta([SAN, [round((SAN[0] + CRA[0]) / 2 + .03, 4), round((SAN[1] + CRA[1]) / 2, 4)], CRA], tHon_T8, 1.1, color=BRILLO,
                     ancho=.45, guion=1.2, hueco=.8))
capas_T8 += LOSA(circulo(SAN, .02, 30), [(tHon_T8 + .5, None)], elev=.7, ancla="san8")
cam_T8 = [cam(g0_T8, .22, .80, 30, 58, 8), cam(tBom_T8, .21, .82, 28, 56, 5), cam(tEst_T8, .24, .80, 48, 30, 4),
          cam(tHon_T8, .25, .72, 62, 33, 0), cam(g1_T8, .26, .64, 78, 37, -3)]
HUD_T8 = [dict(tipo="zona", t=g0_T8, texto="MAR RESPLANDECIENTE"), dict(tipo="anio", t=g0_T8, valor="07.2296"),
          dict(tipo="zona", t=tZon_T8, texto="ZONA CERO"),
          dict(tipo="foto", slug="c6_mar", ancla="cra", xy=(1450, 400), t0=tZon_T8 + .1, t1=tOct_T8, tam=380, giro=-3,
               titulo="EL MAR RESPLANDECIENTE"),
          dict(tipo="anio", t=tOct_T8, valor="10.2077"),
          dict(tipo="marcador", ancla="san8", t0=tSan_T8, t1=g1_T8, titulo="SANCTUARY", sub="DE AQUÍ SE VIO", lado="der", largo=70)]
toma("T8_mar_cero", g0_T8, g1_T8, capas_T8, cam_T8, hud=HUD_T8, sol=[-55, 50, 15], ambientacion=True,
     anclas=anclas(cra=[*CRA, .8], san8=[*SAN, .7]),
     desenfoque=[[g0_T8, 7], [tEst_T8, 6], [tHon_T8, 5], [g1_T8, 5]],
     estrella="«estalló aquí» → el hongo sube del Cráter de Atom y la cámara se aleja hasta verlo desde Sanctuary")


# ======================================================================= T9 · far_harbor (c7_1)
# «La Isla de Far Harbor» → flecha de la costa hacia FUERA del mapa, al norte (la isla no está en este mapa).
# «en la costa de Maine, al norte» → ★ la NIEBLA de la isla entra por el borde norte del mapa y la cámara la mira de frente.
# «ahí vive DiMA, el hermano de Nick» → foto de DiMA clavada en el punto de fuga del norte.
k_T9 = "c7_1"
g0_T9, g1_T9 = F(k_T9) - M, E(k_T9) + M
tIsl_T9, tCos_T9, tNor_T9, tDim_T9 = W(k_T9, "isla"), W(k_T9, "costa"), W(k_T9, "norte"), W(k_T9, "dima")
FH_T9 = [.9, -.07]
NIEBLA_T9 = [[.55, -.16], [1.04, -.16], [1.04, .07], [.86, .1], [.7, .06], [.55, .03]]
capas_T9 = [MAPA(), dict(tipo="flecha", de=[.79, .24], a=[.9, -.02], t0=round(tIsl_T9, 3), dur=1.2, color=BRILLO, ancho=.5, curva=.04, arco=.25, dy=.3, grosor=.05),
            dict(tipo="niebla", estrella=True, poligono=NIEBLA_T9, n=34, tam=7, alto=1.2, color="#cfe8d4", deriva=[.0, .006], semilla=17,
                 op=[[tCos_T9 - .4, 0], [tNor_T9 + .4, .42], [g1_T9, .48]])]
cam_T9 = [cam(g0_T9, .78, .30, 40, 58, 4), cam(tCos_T9, .82, .2, 42, 52, 10), cam(tNor_T9 + .3, .85, .1, 46, 48, 14),
          cam(g1_T9, .86, .09, 44, 47, 16)]
HUD_T9 = [dict(tipo="zona", t=g0_T9, texto="COSTA NORTE"), dict(tipo="anio", t=g0_T9, valor="07.2296"),
          dict(tipo="foto", slug="c7_isla", ancla="fh", xy=(500, 420), t0=tIsl_T9 + .3, t1=tDim_T9 - .3, tam=380, giro=-3,
               titulo="LA ISLA · MAINE"),
          dict(tipo="zona", t=tNor_T9, texto="FAR HARBOR · FUERA DEL MAPA"),
          dict(tipo="foto", slug="c5_dima", ancla="fh", xy=(1450, 520), t0=tDim_T9 - .2, t1=g1_T9, tam=360, giro=3,
               titulo="DIMA · HERMANO DE NICK")]
toma("T9_far_harbor", g0_T9, g1_T9, capas_T9, cam_T9, hud=HUD_T9, sol=[-30, 55, 30],
     anclas=anclas(fh=[*FH_T9, 1.2]),
     desenfoque=[[g0_T9, 6], [tNor_T9, 8], [g1_T9, 9]],
     estrella="«en la costa de Maine, al norte» → la niebla de la isla entra por el borde norte del mapa")


# ======================================================================= T10 · nuka_puestos (c8_1 + c8_2)
# «El parque de Nuka-Cola cae en manos de saqueadores» → la estación del monorraíl sube teñida de óxido; foto.
# «en abril de 2286» → la barra marca 04.2286.
# «Porter Gage junta a tres bandas» → pegatina de Gage; tres banderas de óxido se clavan alrededor.
# «o la Commonwealth se llena de puestos de saqueadores» → ★ la cámara se aleja y la MANCHA: la marca de los saqueadores
#   brota de asentamiento en asentamiento desde Nuka-World (capa nueva `puestos_cw`).
# «o matas a los jefes de las bandas» → marcador sobre Nuka-World.
k_T10a, k_T10b = "c8_1", "c8_2"
g0_T10, g1_T10 = F(k_T10a) - M, E(k_T10b) + M
tPar_T10, tAbr_T10, tPor_T10, tTre_T10 = W(k_T10a, "parque"), W(k_T10a, "abril"), W(k_T10a, "porter"), W(k_T10a, "tres")
tCom_T10, tLle_T10, tMat_T10 = W(k_T10b, "commonwealth"), W(k_T10b, "llena"), W(k_T10b, "matas")
NW = L["nuka_world_transit_center"]
_CAT = {k: v["cat"] for k, v in json.load(open(os.path.join(V, "mapas", "lugares.json"), encoding="utf-8")).items()}
ASENT_T10 = [v for k, v in L.items() if k != "nuka_world_transit_center" and _CAT[k] in ("Farm", "Settlement", "Sanctuary Hills", "Drive-in")]
capas_T10 = [MAPA()]
capas_T10 += LOSA(circulo(NW, .02, 30), [(tPar_T10 - .1, None)], elev=.9, ancla="nw", tinte=OXIDO, tinteK=.2, brillo=OXIDO)
for i, a in enumerate((-.9, .4, 1.7)):
    capas_T10.append(dict(tipo="bandera", u=round(NW[0] + .03 * math.cos(a), 4), v=round(NW[1] + .03 * math.sin(a), 4),
                          t0=round(tTre_T10 + i * .18, 3), t1=round(tLle_T10, 3), alto=4.6, color=[OXIDO, LADRILLO, NARANJA][i], giro=30 * i))
capas_T10.append(dict(tipo="puestos_cw", estrella=True, origen=NW, puntos=ASENT_T10, t0=round(tLle_T10 - .1, 3), dur=2.0, color=OXIDO,
                      tam=2.6, mancha=5.5))
cam_T10 = [cam(g0_T10, .15, .34, 30, 58, 10), cam(tPor_T10, .13, .34, 22, 52, 14), cam(tTre_T10 + .4, .125, .345, 20, 50, 16),
           cam(tLle_T10, .4, .4, 80, 60, 4), cam(tMat_T10, .47, .43, 92, 62, -2), cam(g1_T10, .48, .43, 94, 63, -4)]
HUD_T10 = [dict(tipo="zona", t=g0_T10, texto="NUKA-WORLD · ESTACIÓN"), dict(tipo="anio", t=g0_T10, valor="07.2296"),
           dict(tipo="foto", slug="c8_nukaworld", ancla="nw", xy=(1450, 420), t0=tPar_T10, t1=tPor_T10 - .2, tam=380, giro=-3,
                titulo="NUKA-WORLD"),
           dict(tipo="anio", t=tAbr_T10, valor="04.2286"),
           dict(tipo="pegatina", slug="c8_gage", titulo="PORTER GAGE", t0=tPor_T10, t1=tCom_T10 - .3, xy=(1560, 420), tam=300, giro=-4),
           dict(tipo="zona", t=tLle_T10, texto="COMMONWEALTH · PUESTOS DE SAQUEADORES"),
           dict(tipo="marcador", ancla="nw", t0=tMat_T10, t1=g1_T10, titulo="LOS JEFES", sub="O LOS MATAS", lado="der", largo=70,
                color=OXIDO)]
toma("T10_nuka_puestos", g0_T10, g1_T10, capas_T10, cam_T10, hud=HUD_T10, sol=[-45, 58, 20],
     anclas=anclas(nw=[*NW, .9]),
     desenfoque=[[g0_T10, 7], [tTre_T10, 9], [tLle_T10, 5], [g1_T10, 5]],
     estrella="«se llena de puestos de saqueadores» → la marca de los saqueadores brota de asentamiento en asentamiento")


# ======================================================================= T11 · castillo (c9_1)
# «Cuando conoces a Preston Garvey» → en el Museo de la Libertad, foto de Preston.
# «los Minutemen casi no existen» → la cámara se suelta y cruza el mapa hacia el sur.
# «los Artilleros los masacraron en Quincy» → Quincy sube teñida de óxido con BRASAS encendidas; foto.
# «Si los levantas, recuperas El Castillo» → la losa del Castillo sube en azul Minutemen.
# «y su artillería» → ★ OBUSES: arcos de artillería salen del Castillo y caen sobre la ciudad (capa nueva `obuses_cw`).
k_T11 = "c9_1"
g0_T11, g1_T11 = F(k_T11) - M, E(k_T11) + M
tPre_T11, tCas_T11, tArt_T11, tQui_T11 = W(k_T11, "preston"), W(k_T11, "casi"), W(k_T11, "artilleros"), W(k_T11, "quincy")
tLev_T11, tCast_T11, tArti_T11 = W(k_T11, "levantas"), W(k_T11, "castillo"), W(k_T11, "artilleria")
QUI, CAS = L["quincy_ruins"], L["the_castle"]
capas_T11 = [MAPA()]
capas_T11 += LOSA(circulo(MUS, .018, 30), [(tPre_T11 - .1, tCas_T11 + .2)], elev=.7, ancla="mus")
capas_T11 += LOSA(circulo(QUI, .022, 30), [(tArt_T11 - .1, None)], elev=.8, ancla="qui", tinte=OXIDO, tinteK=.25, brillo=OXIDO)
capas_T11.append(dict(tipo="brasa", u=QUI[0], v=QUI[1], dy=1.2, tam=1.3, int=.7, luz=110, luzDist=10, semilla=5,
                      op=[[tQui_T11 - .3, 0], [tQui_T11, 1], [tCast_T11 - .4, 1], [tCast_T11 + .1, 0]]))
capas_T11 += LOSA(circulo(CAS, .02, 30), [(tCast_T11 - .1, None)], elev=.9, ancla="cas", tinte=AZUL, tinteK=.2, brillo=AZUL)
capas_T11.append(dict(tipo="obuses_cw", estrella=True, de=CAS, blancos=[[.665, .52], [.61, .56], [.70, .49], [.585, .505], [.64, .47]],
                      t0=round(tArti_T11 - .25, 3), cada=.28, vuelo=.9, alto=9, color=AZUL))
cam_T11 = [cam(g0_T11, .325, .16, 24, 58, -10), cam(tCas_T11, .38, .26, 44, 60, -6), cam(tArt_T11, .55, .6, 52, 58, 2),
           cam(tQui_T11 + .3, .635, .725, 26, 55, 6), cam(tLev_T11, .66, .69, 30, 54, 9), cam(tCast_T11 + .3, .70, .6, 30, 50, 12),
           cam(g1_T11, .68, .56, 38, 46, 14)]
HUD_T11 = [dict(tipo="zona", t=g0_T11, texto="MUSEO DE LA LIBERTAD"), dict(tipo="anio", t=g0_T11, valor="10.2287"),
           dict(tipo="foto", slug="c8_preston", ancla="mus", xy=(1450, 430), t0=tPre_T11, t1=tCas_T11 + .3, tam=360, giro=3,
                titulo="PRESTON GARVEY"),
           dict(tipo="zona", t=tArt_T11, texto="QUINCY"),
           dict(tipo="foto", slug="c9_quincy", ancla="qui", xy=(470, 400), t0=tQui_T11 - .1, t1=tLev_T11, tam=360, giro=-3,
                titulo="QUINCY · LA MASACRE"),
           dict(tipo="zona", t=tCast_T11, texto="EL CASTILLO"),
           dict(tipo="marcador", ancla="cas", t0=tCast_T11, t1=g1_T11, titulo="EL CASTILLO", sub="MINUTEMEN", lado="der", largo=60,
                color=AZUL)]
toma("T11_castillo", g0_T11, g1_T11, capas_T11, cam_T11, hud=HUD_T11, sol=[-50, 56, 18],
     anclas=anclas(mus=[*MUS, .7], qui=[*QUI, .8], cas=[*CAS, .9]),
     desenfoque=[[g0_T11, 7], [tArt_T11, 5], [tQui_T11, 8], [g1_T11, 7]],
     estrella="«y su artillería» → arcos de obús salen del Castillo y caen sobre Boston")


# ======================================================================= T12 · ferrocarril (c10_2)
# «el Ferrocarril» → la losa de la Iglesia de Old North sube en ladrillo.
# «vuela el Instituto y también el Prydwen» → ★ dos ESTALLIDOS (fuego y humo) con 1,4 s de diferencia: el Instituto bajo
#   tierra y el dirigible sobre el aeropuerto; la cámara barre de uno al otro.
# «tienes que matar al Maestre Maxson» → foto de Maxson clavada en el Prydwen.
k_T12 = "c10_2"
g0_T12, g1_T12 = F(k_T12) - M, E(k_T12) + M
tFer_T12, tVue_T12, tIns_T12, tPry_T12, tMat_T12 = (W(k_T12, "ferrocarril"), W(k_T12, "vuela"), W(k_T12, "instituto"), W(k_T12, "prydwen"),
                                                    W(k_T12, "matar"))
RRHQ, PRY = L["railroad_hq"], L["the_prydwen"]
capas_T12 = [MAPA()]
capas_T12 += LOSA(circulo(RRHQ, .016, 30), [(tFer_T12 - .1, None)], elev=.9, ancla="rr12", tinte=LADRILLO, tinteK=.2, brillo=LADRILLO)
for i, (p, tt) in enumerate(((INS, tIns_T12), (PRY, tPry_T12 - .1))):
    capas_T12.append(dict(tipo="fuego", estrella=True, t0=round(tt - .05, 3), puntos=[[p[0], p[1], 3.2, .3]], llamas=12, chispas=46, humo=7,
                          luz=True, luzInt=60, luzDist=2.2, semilla=13 + i * 7, op=[[tt - .1, 0], [tt + .05, 1]]))
capas_T12 += LOSA(circulo(PRY, .016, 30), [(tPry_T12 - .2, None)], elev=.8, ancla="pry", tinte=ACERO, tinteK=.15, brillo=ACERO)
cam_T12 = [cam(g0_T12, .62, .43, 36, 60, -4), cam(tFer_T12, .655, .425, 22, 55, -8), cam(tVue_T12 + .2, .57, .42, 36, 58, -2),
           cam(tPry_T12, .70, .44, 32, 54, 6), cam(tMat_T12, .728, .448, 22, 50, 10), cam(g1_T12, .732, .45, 20, 48, 12)]
HUD_T12 = [dict(tipo="zona", t=g0_T12, texto="BOSTON"), dict(tipo="anio", t=g0_T12, valor="07.2296"),
           dict(tipo="marcador", ancla="rr12", t0=tFer_T12 + .05, t1=tIns_T12 + .7, titulo="EL FERROCARRIL", sub="IGLESIA DE OLD NORTH",
                lado="der", largo=60, color=LADRILLO),
           dict(tipo="zona", t=tIns_T12, texto="EL INSTITUTO"),
           dict(tipo="zona", t=tPry_T12, texto="AEROPUERTO DE BOSTON · EL PRYDWEN"),
           dict(tipo="foto", slug="c10_prydwen", ancla="pry", xy=(470, 420), t0=tPry_T12, t1=tMat_T12 - .1, tam=360, giro=-3,
                titulo="EL PRYDWEN"),
           dict(tipo="foto", slug="c10_maxson", ancla="pry", xy=(1450, 440), t0=tMat_T12 - .1, t1=g1_T12, tam=360, giro=3,
                titulo="MAESTRE MAXSON · ELIMINAR")]
toma("T12_ferrocarril", g0_T12, g1_T12, capas_T12, cam_T12, hud=HUD_T12, sol=[-45, 55, 20], ambientacion=True,
     anclas=anclas(rr12=[*RRHQ, .9], pry=[*PRY, .8]),
     desenfoque=[[g0_T12, 7], [tFer_T12, 8], [tVue_T12, 6], [tMat_T12, 8], [g1_T12, 8]],
     estrella="«vuela el Instituto y también el Prydwen» → dos estallidos con 1,4 s de diferencia y la cámara barre de uno al otro")


if __name__ == "__main__":
    json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
    json.dump(HUD, open(os.path.join(AQUI, "tomas", "_hud.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(VENTANAS, open(os.path.join(AQUI, "tomas", "_ventanas.json"), "w", encoding="utf-8"), indent=1)
    EV = {"_tiempos": "global"}
    for n, hs in HUD.items():
        EV[n] = sorted([[round(h.get("t0", h.get("t", 0)), 3),
                         f"{h['tipo']} {h.get('titulo') or h.get('texto') or h.get('l1') or h.get('etiqueta') or h.get('slug') or h.get('valor', '')}"]
                        for h in hs if h["tipo"] in ("marcador", "pegatina", "aviso", "sello", "contador", "reticula", "anio", "foto",
                                                     "pestana", "encendido")])
    json.dump(EV, open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for n, (a, b) in LISTA.items():
        print(f"{n:24s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")
