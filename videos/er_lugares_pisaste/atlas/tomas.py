# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de «5 atrocidades de Elden Ring que PISASTE sin saberlo» (Runa Caída, 4-dic-2026).
PRIMER uso del kit en Elden Ring. Base del video = SECUENCIA YT + mg_er (R37: el estilo del canal no cambia); el Atlas cubre
≈ 30 % (decisión del usuario, 4-dic): ⅔ tomas de MAPA y ⅓ DIORAMA del mapa pintado (excepción SOLO de este video: más que el
5 % habitual, cada diorama distinto en giro, encuadre y ★, U7/R51), con clips reales intercalados (≤ 20 s sin clip, U13).
PAPEL = el MAPA ORIGINAL de las Tierras Intermedias (pantalla de la tecla M, `../mapas/mundo.jpg` 9644 × 9118 → `mundo_8k.jpg`):
se ve tal cual, con sus pergaminos de región en inglés (no se borran, tapan ni tiñen, U14/U15); los nombres en español van
como rótulos 2D anclados (`hud.py`). Lugares en `../mapas/lugares.json` (u,v = fracción de mundo.jpg, MEDIDOS sobre el mapa:
nada supuesto). Sin wow.export en Elden Ring: donde el kit pone minis, van pegatinas 2D ancladas o recortes de Flow, y el 3D
grande es solo el DIORAMA del mapa pintado (modo 1, §3.3), preparado con `preparar_er.py` (no con preparar.py: el mapa de
ER no tiene agua azul ni montaña rayada) → `dio/<z>_{alt,pin,agua,mont}.png` + `dio/<z>_pol.json`.
Cada toma se escribe en SEGUNDOS GLOBALES del video anclados a las PALABRAS de la voz (`../timeline.json`); `toma()` lo pasa
a tiempo local (incluidos relieve, pinturaK, op, elev, sale, desenfoque). El MP4 entra en efectos.py como FX tipo="video".
  PYTHONUTF8=1 python videos/er_lugares_pisaste/atlas/tomas.py      → atlas/tomas/*.json + _lista.json + _hud.json + _ventanas.json
  PYTHONUTF8=1 python nucleo/atlas3d/chequeo.py videos/er_lugares_pisaste/atlas/tomas --canal runa_caida --previos ...
  python nucleo/atlas3d/turno.py --yo er_lugares_pisaste "python nucleo/atlas3d/render.py videos/er_lugares_pisaste/atlas/tomas/<n>.json videos/er_lugares_pisaste/atlas/render/<n>.mp4"
  python videos/er_lugares_pisaste/atlas/hud.py [<n> …] [--cuadros]  → atlas/final/<n>.mp4 (capa 2D de Elden Ring encima)
Previos (formas que NO se repiten, R51): videos/fo_mojave_despues/atlas, videos/cod_villanos_zombies/atlas,
videos/_kit_atlas3d/tomas, videos/wow_bandas_9dic/atlas.

CONTRATO DEL HUD (`HUD[toma] = [...]`, tiempos GLOBALES; lo dibuja hud.py encima del render con la estética de mg_er):
  dict(tipo="zona", t, texto)                           rótulo de región arriba a la izquierda (como la pantalla del mapa)
  dict(tipo="marcador", ancla=<id de anclas>, t0, t1, titulo, sub=None, color=None|"#hex", lado="arriba"|"abajo", largo=80,
       icono=<atlas/iconos/<nombre> sin .png> | None, icono_alto=78)   ícono ORIGINAL del mapa en el punto + hilo + nombre
       (íconos: royal_capital, stormveil, raya_lucaria, haligtree, elphael, farum_azula, eternal_city, ordina, jarburg,
        sellia, castle_morne, caria_manor, volcano_manor, divine_tower, minor_erdtree, church, village, ruins, site_of_grace…)
  dict(tipo="pegatina", slug=<pegatinas/slug.png>, ancla=<id> | xy=(x, y) px, t0, t1, tam=260, giro=-3, titulo=None)
  dict(tipo="descripcion", t0, t1, nombre, texto, tipo_obj=None, icono=<slug de pegatinas> | None, xy=(x, y), anc="cm",
       ancho=900, escala=1)          ficha de objeto de mg_er (la PRUEBA del puesto); *entre asteriscos* = dorado
  dict(tipo="mensaje", t0, t1, lineas=[…], ancla=<id> | xy, marcas=[t globales], escala=.62)   mensaje del suelo ámbar
  dict(tipo="aviso", t0, t1, texto, sub=None, xy=(960, y))   rótulo grande de mg_er.puesto («ENEMIGO ABATIDO»), 1920 × 250
  Todo entre y ≈ 120 y 1000 px (rótulo de región arriba a la izquierda hasta x ≈ 700).
Colores (mg_er): ORO = lo que nombra la voz · ROJO = la atrocidad · LUNA = Ranni / lo lunar · PODRE = escarlata de Malenia ·
FRENESI = la Llama Frenética · todo lo demás, pergamino.
"""
import json
import math
import os
import re
import unicodedata

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/er_lugares_pisaste"
W_, H_ = 1920, 1080

_TLP = os.path.join(V, "timeline.json")
TL = json.load(open(_TLP, encoding="utf-8")) if os.path.exists(_TLP) else {"escenas": []}
FR = {f["key"]: f for e in TL["escenas"] for f in e.get("frases", [])}
ESC = {e["id"]: e for e in TL["escenas"]}
_LP = os.path.join(V, "mapas", "lugares.json")
L = {k: v["uv"] for k, v in json.load(open(_LP, encoding="utf-8")).items()} if os.path.exists(_LP) else {}

ORO, ORO_VIVO, PERGAMINO, ROJO = "#d6b66e", "#ffd27a", "#e2d8be", "#c0392b"
LUNA, PODRE, FRENESI, CENIZA = "#96baff", "#d2405a", "#ffd23a", "#8a8070"


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def F(k):
    """inicio GLOBAL de la frase k (p. ej. 'p3_2')."""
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
    """fin GLOBAL de esa palabra."""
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
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo. `hud` = CONTRATO DEL HUD (globales)."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = dict(c)
        for k in ("t0", "t1", "t"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "pinturaK", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "brilloK", "oscuro", "zoom",
                  "focoK", "sat"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        return c
    for k in ("desenfoque",):
        if isinstance(EX.get(k), list):
            EX[k] = [[round(a - g0, 3), b] for a, b in EX[k]]
    EX.setdefault("fondo", "#0b0a09")
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]
    HUD[nombre] = [dict(h) for h in hud]


TEX = f"{R}/mapas/mundo_8k.jpg"


def MAPA(**kw):
    """el papel: el mapa ORIGINAL tal cual (sin tinte ni gris salvo que la toma lo pida para el foco)."""
    c = dict(tipo="mapa", textura=TEX, segs=64, relieve=0, orla=0, falda="#2a221c")
    c.update(kw)
    return c


def cam(t, u, v, dist, incl, giro=0):
    return dict(t=round(t, 3), u=u, v=v, dist=dist, incl=incl, giro=giro)


def anclas(**kw):
    """id → [u, v, alto] (alto por defecto .6) para los marcadores del HUD (`.anclas.json` del render)."""
    return {k: [v[0], v[1], v[2] if len(v) > 2 else .6] for k, v in kw.items()}


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=round(t0, 3), dur=dur, **kw)


def LOSA(pol, tramos, elev=.8, grosor=.45, brillo=ORO_VIVO, ancla=None, tinte=None, tinteK=None, **kw):
    """la zona que nombra la voz sube en losa con GLOW dorado en cada (t_sube, t_baja) — t_baja None = hasta el final."""
    E_, S_, O_ = [], [], []
    for a, b in tramos:
        E_ += [[a, 0], [a + .8, elev]]; S_ += [[a - .1, 0], [a + .35, 1]]; O_ += [[a - .1, 0], [a, 1]]
        if b is not None:
            E_ += [[b, elev], [b + .7, 0]]; S_ += [[b + .5, 1], [b + 1.1, 0]]; O_ += [[b + 1.0, 1], [b + 1.2, 0]]
    c = dict(tipo="losa", poligono=pol, tinteK=.02, grosor=grosor, elev=E_, sale=S_, op=O_, brillo=brillo, brilloAncho=1.1,
             canto="#2a1e10", **kw)
    if tinte:
        c["tinte"] = tinte
    if tinteK is not None:
        c["tinteK"] = tinteK
    if ancla:
        c["ancla"] = ancla
    out = [c]
    for a, _ in tramos:
        out.append(polvo(a, .8, poligono=pol, n=34, trozos=0, tam=.7, vel=.6, sube=.5, color="#b8a37a", semilla=int(a * 7) % 97))
    return out


def ZPOL(z):
    """contorno REAL de la zona (u,v de mundo.jpg) que dejó preparar_er.py en dio/<z>_pol.json."""
    return json.load(open(os.path.join(AQUI, "dio", z + "_pol.json")))


CAJAS = {      # z → [u0, v0, u1, v1] con la que se corrió preparar_er.py (la MISMA en la capa diorama; 4-dic)
    "liurnia_sur": [0.16, 0.595, 0.31, 0.705],   # Aldea de los albináuricos (0,248 0,663), Laskyar, meseta del Altar
    "altus": [0.29, 0.24, 0.45, 0.37],           # Dominula (0,379 0,279); corte por el borde de la meseta
    "picos_sol": [0.56, 0.14, 0.73, 0.27],       # Castillo de Sól (0,630 0,195), lago helado hundido
}


def DIORAMA(z, relieve, pinturaK, op, alto=7, arboles=None, **kw):
    """capa diorama del mapa pintado (receta §3.3.1; tiempos GLOBALES): misma textura que el papel → con relieve 0 = papel."""
    c = dict(tipo="diorama", caja=CAJAS[z], poligono=ZPOL(z), textura=TEX,
             altura=f"{R}/atlas/dio/{z}_alt.png", pintura=f"{R}/atlas/dio/{z}_pin.png", aguaMapa=f"{R}/atlas/dio/{z}_agua.png",
             alto=alto, zocalo=.9, estratos=1.6, relieve=relieve, pinturaK=pinturaK, op=op)
    if arboles:
        c["arboles"] = arboles
    c.update(kw)
    return c


def nova(t0, uv, t1=None, radio=1.4, color=ORO_VIVO, cada=1.2, intensidad=30, dy=.05):
    return dict(tipo="nova", u=uv[0], v=uv[1], radio=radio, color=color, t0=round(t0, 3), t1=round(t1 if t1 else t0 + 1.05, 3),
                cada=cada, intensidad=intensidad, dy=dy)


def flecha(de, a, t0, color, dur=1.2, ancho=1.0, arco=4.0, curva=.12, **kw):
    return dict(tipo="flecha", de=de, a=a, t0=round(t0, 3), dur=dur, color=color, ancho=ancho, arco=arco, curva=curva, **kw)


def ruta(pts, t0, dur, color="#f3dfa6", ancho=.55, **kw):
    c = dict(tipo="ruta", ruta=pts, t0=round(t0, 3), dur=dur, color=color, borde="#2a1e10", ancho=ancho, guion=1.6, hueco=.7,
             punta=True, puntaColor="rgba(255,235,180,1)", puntaColor2="rgba(255,200,90,0)")
    c.update(kw)
    return c


def luz_flash(t, uv, color=ORO_VIVO, pico=220, y=4):
    return dict(tipo="luz", xyz=[round((uv[0] - .5) * 100, 2), y, round((uv[1] - .5) * 100, 2)], color=color, dist=40, decae=1.4,
                intensidad=[[t - .01, 0], [t + .06, pico], [t + .9, 0]])


M = .4          # cada toma se renderiza .4 s de más a cada lado para el fundido con lo de alrededor (efectos.py: solape .6)

# ======================================================================= TOMAS (las escribe la dirección: _dirigir/resultado)


# ======================================================================= T1_alfileres · 39,1-67,9 s · introb_0 + introb_1
# «Elden Ring está lleno de sitios así. Los cruzas con prisa, mirando el mapa para saber a dónde vas, y nunca te preguntas
#  qué pasó ahí antes de que llegaras.» · «Hoy el mapa es la escena del crimen. Cinco lugares que pisaste. En cada uno, una
#  prueba escondida en la descripción de un objeto, o en la boca de alguien a quien casi nadie escucha hasta el final. Y
#  detrás de cada uno, un culpable.»
# DIRECCIÓN (4-dic; ajustada tras el crítico el mismo día): todo sobre el MAPA ORIGINAL plano (sin losas ni diorama: la voz
#  no nombra zonas, nombra «el mapa»).
#  A · «sitios así» = la Aldea de los albináuricos que acaba de contar la intro: abre encima y se aleja mientras brotan los
#      ÍCONOS ORIGINALES del mapa en sus lugares MEDIDOS («lleno»).
#  B · «Los cruzas con prisa» = pisadas a zancadas que salen JUSTO de las Ruinas del Bosque Neblinoso (la entrada a Nokron, el
#      puesto III) y cruzan Necrolimbo sin pararse; «mirando el MAPA para saber a DÓNDE vas» = un TRAZO DE TINTA rodea a mano
#      Velo Tormentoso en el papel, como quien marca su destino en un mapa de viaje (★; la guía de la gracia queda para T7, que
#      tiene la frase exacta, y la baliza de luz para T8); «vas» = las zancadas llegan dentro del círculo. «y nunca te
#      preguntas» = la cámara mira atrás y las ruinas laten en rojo. VENTANA (U13) «qué pasó ahí antes de que llegaras» =
#      clip real scene-006.
#  C · «la escena del crimen» = el mapa entero como pieza de evidencia, se apaga; «Cinco» = las MANCHAS DE SANGRE del juego (★)
#      se derraman V→I con su ícono original; «prueba escondida» = el brillo del objeto sale DE DEBAJO del papel en Nokron (★)
#      + la descripción de la Hoja dactilocida (fragmento literal; la entera es del puesto III); «la boca de alguien» = Viejo
#      Albus (pegatina con su CARA, §R44) en la aldea y su voz que nadie oye; «DETRÁS de cada uno» = detrás de cada charco se
#      levanta del papel una FICHA DE SOSPECHOSO en blanco, de la aldea hacia fuera mientras la cámara se aleja, y en
#      «culpable» le cae encima un «?» rojo sangre (★). Sin figuras, siluetas ni fantasmas (U10, §6). Sin hilos entre los 5 ni
#      alfileres (eso es del cierre, T8).
T1_G0, T1_G1 = F("introb_0") - M, E("introb_1") + M


def _l1(g):
    """tiempo LOCAL para los campos anidados y sueltos que toma() no convierte (iconos[].t, manchas[].t, lista[].t, apaga,
    pregunta…)."""
    return round(g - T1_G0, 3)


T1_IC = R + "/atlas/iconos/"
T1_ALDEA, T1_RUINAS, T1_VELO = L["aldea_albinauricos"], L["ruinas_neblinoso"], L["velo_tormentoso"]
# los «sitios así» (ícono ORIGINAL del mapa, lugar MEDIDO en lugares.json); aldea, ruinas y Velo llevan marcador 2D aparte
T1_SITIOS = [("ruins", "ruinas_laskyar"), ("minor_erdtree", "arbol_menor_liurnia"), ("church", "iglesia_elleh"),
             ("underground_river_well", "pozo_siofra"), ("royal_capital", "leyndell"), ("shaded_castle", "castillo_sombrio"),
             ("dominula_windmill_village", "dominula"), ("minor_erdtree", "arbol_menor_nieve"), ("castle_sol", "castillo_sol")]
T1_SITIOS.sort(key=lambda s: math.hypot(L[s[1]][0] - T1_ALDEA[0], L[s[1]][1] - T1_ALDEA[1]))   # brotan de la aldea hacia fuera
tLleno_1 = W("introb_0", "lleno")
T1_ICONOS = [dict(img=T1_IC + ic + ".png", u=L[k][0], v=L[k][1], t=_l1(tLleno_1 + i * .13)) for i, (ic, k) in enumerate(T1_SITIOS)]
T1_IPOZO = [k for _, k in T1_SITIOS].index("pozo_siofra")
# zancadas medidas sobre el mapa (llano de Necrolimbo, al sur del lago): Ruinas del Bosque Neblinoso → delante de Velo Tormentoso
T1_PASOS = [[.459, .785], [.445, .783], [.430, .781], [.415, .779], [.400, .777], [.388, .771], [.376, .763], [.364, .755],
            [.352, .747], [.343, .740]]
# el castillo DIBUJADO en el mapa ocupa u .305-.345 · v .700-.755 (medido en mundo_8k, _dirigir/T1_alfileres/zoom_velo.jpg):
# el trazo de tinta lo rodea entero (radio 3,0 × 3,36 unidades) y la última zancada (.343, .740) queda dentro
T1_VELO_C = [round(T1_VELO[0] + .001, 4), round(T1_VELO[1] - .004, 4)]
tCruzas_1, tMirando_1, tVas_1 = W("introb_0", "cruzas"), W("introb_0", "mirando"), W("introb_0", "vas")
tMapa_1 = W("introb_0", "mapa")
tY_1, tNunca_1 = W("introb_0", "y"), W("introb_0", "nunca")
tEscena_1, tCrimen_1, tCinco_1, tPisaste_1 = (W("introb_1", "escena"), W("introb_1", "crimen"), W("introb_1", "cinco"),
                                              W("introb_1", "pisaste"))
tEn_1, tPrueba_1, tEscondida_1 = W("introb_1", "en"), W("introb_1", "prueba"), W("introb_1", "escondida")
tBoca_1, tAlguien_1, tEscucha_1 = W("introb_1", "boca"), W("introb_1", "alguien"), W("introb_1", "escucha")
tYb_1, tDetras_1, tCulpable_1 = W("introb_1", "y"), W("introb_1", "detras"), W("introb_1", "culpable")
# los cinco lugares del crimen (puesto, lugar medido, ícono original, título, subtítulo); el III va en la entrada a Nokron
T1_CRIMEN = [("V", L["capilla"], "chapel_of_anticipation", "V · El primer paso", None),
             ("IV", L["dominula"], "dominula_windmill_village", "IV · Dominula", None),
             ("III", T1_RUINAS, "eternal_city", "III · Nokron, Ciudad Eterna", "bajo el Bosque Neblinoso"),
             ("II", L["castillo_sol"], "castle_sol", "II · Castillo de Sól", None),
             ("I", T1_ALDEA, "albinauric_village", "I · Aldea de los albináuricos", None)]
T1_TM = [tCinco_1 + .06, tCinco_1 + .32, tCinco_1 + .58, tCinco_1 + .84, tPisaste_1 - .06]     # se derraman V → I
# «detrás de cada uno»: las fichas se levantan de la aldea (donde está la cámara) hacia fuera, mientras la cámara se aleja
T1_ORDEN = sorted(range(5), key=lambda i: math.hypot(T1_CRIMEN[i][1][0] - T1_ALDEA[0], T1_CRIMEN[i][1][1] - T1_ALDEA[1]))
T1_TF = {i: tDetras_1 + .02 + n * .2 for n, i in enumerate(T1_ORDEN)}
T1_ENCARA = [-11, 60]                       # giro e incl de la cámara del plano general final: hacia ahí miran las fichas
T1_ATRAS = 1.8                              # unidades detrás del charco, vistas desde esa cámara
T1_DU = -math.sin(math.radians(T1_ENCARA[0])) * T1_ATRAS / 100                    # dónde queda la bisagra de cada ficha
T1_DV = -math.cos(math.radians(T1_ENCARA[0])) * T1_ATRAS / (100 * 7745 / 8192)    # (D = 100·alto/ancho de mundo_8k)

capas_T1 = [
    MAPA(gris=[[tEscena_1 - .1, 0], [tCrimen_1 + .2, .35]], oscuro=[[tEscena_1 - .1, 0], [tCrimen_1 + .2, .42]]),
    # A · «lleno de sitios así»: los íconos originales brotan; se hunden escondidos en la ventana
    dict(tipo="iconos_mapa_er1", t0=T1_ICONOS[0]["t"] + T1_G0, iconos=T1_ICONOS, alto=2.4, dy=.15, apaga=_l1(tNunca_1 + .35),
         alerta=[dict(i=T1_IPOZO, t=_l1(tY_1 + .05))]),
    # B · «Los cruzas con prisa»: zancadas que no se paran en las ruinas
    dict(tipo="huellas", ruta=T1_PASOS, t0=round(tCruzas_1, 3), dur=round(tVas_1 - tCruzas_1 - .1, 2), paso=.95, tam=.8, lado=.26,
         color="#2b1a10", dy=.06, fresca=.35),
    # ★ «mirando el MAPA para saber a DÓNDE vas»: un trazo de tinta rodea a mano Velo Tormentoso, el destino, en el papel
    dict(tipo="circulo_tinta_er1", estrella=True, u=T1_VELO_C[0], v=T1_VELO_C[1], r=3.0, achata=1.12, giro=55, vueltas=1.12,
         t0=round(tMapa_1 - .25, 3), dur=1.1, t1=round(tNunca_1 + .35, 3), ancho=.24, color="#2a1408", filo="#efe2bf",
         filoK=.45, dy=.05, semilla=13),
    nova(tVas_1 - .04, T1_VELO, radio=2.2, color=ORO_VIVO, intensidad=24),
    # «y nunca te preguntas qué pasó AHÍ»: lo que acabas de cruzar late en rojo
    nova(tY_1, T1_RUINAS, radio=1.8, color=ROJO, cada=.9, t1=tY_1 + 1.0, intensidad=20),
    # C · ★ «escena del crimen / Cinco lugares»: las manchas de sangre del juego
    dict(tipo="charcos_sangre_er1", estrella=True, t0=round(T1_TM[0], 3),
         manchas=[dict(u=uv[0], v=uv[1], t=_l1(T1_TM[i])) for i, (_, uv, _, _, _) in enumerate(T1_CRIMEN)],
         r=2.0, color="#8a0c0a", brillo="#ff2a1a", dy=.06, late=1.6, semilla=9),
] + [nova(T1_TM[i], uv, radio=2.6, color=ROJO, intensidad=14) for i, (_, uv, _, _, _) in enumerate(T1_CRIMEN)] + [
    # ★ «una prueba escondida»: el brillo del objeto sale de DEBAJO del mapa en la entrada a Nokron
    dict(tipo="brillo_oculto_er1", estrella=True, u=T1_RUINAS[0], v=T1_RUINAS[1], t0=round(tPrueba_1 - .35, 3),
         t1=round(tBoca_1 - .4, 3), tam=1.1, dy=1.0, color="#fff1c9", halo="#ffcf6a", semilla=29),
    # «a quien casi nadie ESCUCHA»: la voz de Albus se abre en anillos pálidos que no llegan a nadie
    nova(tEscucha_1 - .1, T1_ALDEA, t1=tYb_1 - .3, radio=2.8, color=PERGAMINO, cada=1.25, intensidad=6),
] + [   # U11: el papel suelta polvo donde se despliega cada ficha
    polvo(T1_TF[i], .6, u=round(T1_CRIMEN[i][1][0] + T1_DU, 4), v=round(T1_CRIMEN[i][1][1] + T1_DV, 4), radio=.012, n=12,
          tam=.8, vel=.5, sube=.45, vida=1.2, color="#b8a37a", trozos=0, op=.7, semilla=50 + i) for i in T1_ORDEN
] + [
    # ★ «DETRÁS de cada uno, UN CULPABLE»: una ficha de sospechoso en blanco detrás de cada charco; en «culpable», el «?»
    dict(tipo="sospechosos_er1", estrella=True, t0=round(T1_TF[T1_ORDEN[0]], 3),
         lista=[dict(u=T1_CRIMEN[i][1][0], v=T1_CRIMEN[i][1][1], t=_l1(T1_TF[i])) for i in T1_ORDEN],
         ancho=3.8, alto=5.2, atras=T1_ATRAS, encara=T1_ENCARA, inclina=17, pregunta=_l1(tCulpable_1 - .05), paso=.12,
         color="#e8d9b0", filete="#5a3a1c", tinta="#8a0c0a", dy=.04, semilla=41),
]

camara_T1 = [
    cam(T1_G0, .250, .676, 22, 50, -16),                    # encima de la aldea que contó la intro
    cam(tLleno_1 - .3, .262, .668, 27, 53, -12),
    cam(W("introb_0", "los") - .25, .37, .55, 92, 60, -2),    # «lleno»: se aleja y el mapa se llena de íconos
    cam(W("introb_0", "prisa") + .05, .446, .784, 30, 52, -16),   # «cruzas»: baja a las ruinas y sigue las zancadas
    cam(tVas_1 + .05, .356, .750, 32, 53, -24),               # (el círculo de tinta entra por la izquierda y queda en cuadro)
    cam(tNunca_1 - .1, .378, .760, 36, 54, -14),             # «y nunca te preguntas»: mira atrás, a lo que cruzaste
    cam(tNunca_1 + .33, .380, .761, 36.5, 54, -13),          # (se queda hasta que la ventana la tapa)
    cam(F("introb_1") - .5, .44, .535, 128, 64, 2),           # escondida en la ventana: el mapa ENTERO como evidencia
    cam(tEscena_1, .44, .535, 126, 64, 3),
    cam(tEn_1 - .05, .44, .535, 122, 64, 5),
    cam(tPrueba_1 - .1, .425, .772, 38, 55, -8),              # «En cada uno»: baja a la entrada de Nokron
    cam(tBoca_1 - 1.0, .418, .770, 40, 55, -6),
    cam(tAlguien_1 - .05, .256, .662, 30, 62, 12),            # «la boca de alguien»: a la aldea, por el otro lado
    cam(tYb_1 - .1, .262, .666, 28, 63, 9),
    cam(tCulpable_1 - .9, .45, .53, 124, 60, -10),           # «detrás de cada uno»: atrás hasta ver las cinco fichas (otro ángulo)
    cam(T1_G1, .45, .53, 120, 60, -12),
]

HUD_T1 = [
    dict(tipo="zona", t=T1_G0, texto="Liurnia, tierra encharcada"),
    dict(tipo="marcador", ancla="aldea", t0=T1_G0 + .38, t1=W("introb_0", "los") - .3, titulo="Aldea de los albináuricos",
         icono="albinauric_village", lado="arriba", largo=70),
    dict(tipo="zona", t=W("introb_0", "los") - .25, texto="Necrolimbo"),
    dict(tipo="marcador", ancla="ruinas", t0=tCruzas_1 - .1, t1=tMirando_1 + .2, titulo="Ruinas del Bosque Neblinoso",
         icono="ruins", lado="arriba", largo=70),
    dict(tipo="marcador", ancla="velo", t0=tVas_1 - .25, t1=tNunca_1 + .05, titulo="Castillo de Velo Tormentoso",
         icono="stormveil", lado="arriba", largo=60),
    dict(tipo="zona", t=F("introb_1") - .15, texto="Las Tierras Intermedias"),
    dict(tipo="aviso", t0=tEscena_1 - .05, t1=tCinco_1 - .02, texto="ESCENA DEL CRIMEN", sub="Hoy, el mapa", xy=(960, 520)),
] + [dict(tipo="marcador", ancla="m" + p, t0=T1_TM[i], t1=tEn_1 - .05, titulo=tit, sub=sub, color=ROJO, icono=ic,
          lado="arriba" if p == "III" else "abajo", largo={"V": 30, "IV": 40, "III": 110, "II": 30, "I": 25}[p])
     for i, (p, _, ic, tit, sub) in enumerate(T1_CRIMEN)] + [
    dict(tipo="zona", t=tPrueba_1 - .1, texto="Necrolimbo"),
    dict(tipo="descripcion", t0=tEscondida_1 + .2, t1=tBoca_1 - .35, nombre="Hoja dactilocida", tipo_obj="Objeto clave",
         icono="hoja_dactilocida", xy=(560, 560), anc="cm", ancho=820, escala=.9,
         texto="…Este amuleto *manchado de sangre* es *la prueba de la alta traición* cometida por las ciudades eternas…"),
    dict(tipo="zona", t=tBoca_1 - .3, texto="Liurnia, tierra encharcada"),
    dict(tipo="pegatina", slug="albus", ancla="ald_cara", t0=tBoca_1, t1=tDetras_1 - .1, tam=300, giro=-3, titulo="Viejo Albus"),
    dict(tipo="zona", t=tCulpable_1 - .9, texto="Las Tierras Intermedias"),
]

toma("T1_alfileres", T1_G0, T1_G1, capas_T1, camara_T1, hud=HUD_T1,
     anclas=anclas(aldea=T1_ALDEA, ruinas=T1_RUINAS, velo=T1_VELO, ald_cara=[T1_ALDEA[0], T1_ALDEA[1], 1.2],
                   **{"m" + p: [uv[0], uv[1], 3.0] for p, uv, _, _, _ in T1_CRIMEN}),
     desenfoque=[[T1_G0, 8], [W("introb_0", "los") - .25, 7], [W("introb_0", "prisa") + .05, 8], [F("introb_1") - .5, 6],
                 [tEn_1, 6], [tPrueba_1 - .1, 8], [tYb_1, 8], [tCulpable_1 - .9, 6]],
     estrella=["«escena del crimen / Cinco lugares» → las MANCHAS DE SANGRE del juego se derraman V→I sobre los cinco "
               "lugares y laten → principio 4 (la interfaz del juego es la prueba)",
               "«mirando el mapa para saber a dónde vas» → un trazo de TINTA rodea a mano Velo Tormentoso en el papel, como "
               "quien marca su destino, y las zancadas llegan dentro → principio 2 (el verbo le pasa al mapa)",
               "«una prueba escondida» → el brillo del objeto sale de DEBAJO del mapa en la entrada a Nokron → principio 2",
               "«detrás de cada uno, un culpable» → detrás de cada charco se despliega del papel una FICHA DE SOSPECHOSO en "
               "blanco y en «culpable» le cae encima un «?» rojo sangre: el culpable sin cara ni nombre → principio 3 (la "
               "relación abstracta se vuelve objeto de mesa)"])
# U13: «y nunca te preguntas qué pasó ahí antes de que llegaras» = la cabalgata real por Necrolimbo (beat scene-006, 42,26-50,48)
VENTANAS["T1_alfileres"] = [[round(tNunca_1 + .05, 2), round(F("introb_1") - .15, 2), "scene-006"]]


# ======================================================================= T2 · capilla (p5_0 «Número cinco» → p5_3 «llevaba encima»)
# PAPEL SOLO: el mapa ORIGINAL (tecla M) de la costa oeste de Necrolimbo, inclinado y cerca, sin losa (la Capilla de la Espera
# NO está dibujada en el mapa y no hay contorno real que levantar: inventarlo sería mentir) ni 3D grande. Todo va anclado a la
# gracia «El primer paso» (lugares.json capilla, MEDIDA en el mapa), donde sales a Necrolimbo, con rótulos honestos.
# Ritmo: plano medio de la costa que se acerca a la gracia → VENTANA 1 (scene-017: fundido de negro = el DESPERTAR en la
# capilla, 136,5-141,8) → la toma vuelve y tus HUELLAS salen de junto a la gracia hacia la Iglesia de Elleh («el juego empieza») →
# «a tu espalda»: la cámara DA LA VUELTA (giro −8 → +155, sin volver atrás: el mapa queda mirando al sur, como quien se gira) y
# detrás del arranque de tus huellas se dibuja con TIZA una escena del crimen: la pared sur, el contorno del cuerpo tirado
# contra ella y la sangre que se extiende → VENTANA 2 (scene-019: el cadáver REAL contra el muro, 154,7-157,3) → al volver el
# charco ya es grande: «TU DONCELLA», un hilo dorado la une a tus huellas («la que te tocaba a ti»), Mohg, «su cadáver sirve
# para una misión» y, en «lo que llevaba encima», el brillo de objeto del juego sobre el cuerpo (el dedo lo enseña efectos.py
# en 171,55: aquí NO se muestra).
# ★ «empieza» → tus huellas salen de junto a El primer paso hacia la Iglesia de Elleh, y nacen justo delante de su cuerpo: te
#   fuiste sin verla → principio 2
# ★ «a tu espalda» → la cámara se da la vuelta 163° sobre el arranque de las huellas → principio 2
# ★ «tirada contra el muro, en un charco de su propia sangre» → contorno de tiza contra una pared de tiza + charco de sangre que
#   se extiende (sigue creciendo mientras se ve el clip real) → principio 1
# ★ «la que te tocaba a ti» → un hilo dorado sale de la doncella y corre ENTRE tus huellas hasta donde fuiste → principio 3
# ★ «lo que llevaba encima» → el brillo blanco-dorado de objeto recogible de Elden Ring sobre el cuerpo → principio 4
# Fuentes: wiki EN Chapel of Anticipation («slumped against the south wall, lying in a pool of her blood. Her body holds the
# Tarnished's Wizened Finger»), Church of Elleh («just north of the First Step»), Finger Maidens (su sangre empapa el Favor
# del Señor de la Sangre para Varré = la misión), Tarnished's Wizened Finger («looted from a corpse at the Chapel»).
# Pegatina doncella_cadaver = recorte del clip real scene-019 (el cadáver de la capilla; 5-dic: doncella_dedos era una VIVA, Therolina).


def _t2():
    GRACIA, ELLEH = L["capilla"], L["iglesia_elleh"]          # 0,3836 0,8062 · 0,38 0,792 (✅ MAP)
    U_, V_ = 1 / 100, 1 / 94.54                               # 1 unidad del mundo en u y en v (mundo_8k 8192 × 7745)
    CX, CY = .3841, .8033                                     # centro del cuerpo: 0,3 u al norte de la gracia, en campo abierto
    ESCALA = 2.2                                              # el contorno mide ≈ 1,36 × 0,55 u (≈ 225 px a dist 10,4)
    # ↑ medido en mundo_8k (_dirigir/T2_capilla/plano_t2.jpg): alrededor hay cuatro edificios dibujados (S u ,3839-,3869 v ≥ ,809;
    #   NO u ,3759-,3797 v ,7974-,8014; O u ,3713-,3746 v ,8023-,8054; E u ,3867-,3900 v ,7952-,7979): la tiza y el charco van
    #   en el campo abierto entre ellos, sin tocar ninguno, para no dar a entender que alguno es la capilla (NO está en el mapa).

    def cuerpo(x, y):                                         # x = hacia el ESTE (pies), y = hacia el NORTE, en unidades
        return [round(CX + x * ESCALA * U_, 5), round(CY - y * ESCALA * V_, 5)]
    SILUETA = [(-.305, 0), (-.29, .04), (-.255, .058), (-.215, .045), (-.20, .06), (-.16, .10), (-.10, .125), (-.06, .13),
               (-.05, .11), (-.09, .095), (-.14, .065), (-.05, .06), (.03, .055), (.12, .07), (.22, .09), (.30, .085),
               (.31, .06), (.23, .05), (.14, .03), (.06, .015), (.14, -.005), (.24, -.02), (.31, -.03), (.30, -.055),
               (.21, -.05), (.10, -.045), (.02, -.05), (-.07, -.06), (-.12, -.075), (-.08, -.105), (-.10, -.12),
               (-.16, -.09), (-.20, -.06), (-.215, -.045), (-.255, -.058), (-.29, -.04), (-.305, 0)]
    CONTORNO = [cuerpo(x, y) for x, y in SILUETA]             # tumbado a lo largo de la pared, cabeza al oeste
    MURO = [cuerpo(-.35, -.135), cuerpo(.35, -.135)]          # la pared SUR (de tiza), pegada al cuerpo
    PIE0 = cuerpo(.02, .18)                                   # tu primera huella: justo delante del cuerpo
    HUELLAS = [PIE0, [.3833, .7966], [.3814, .7941], [.3803, .7929]]      # hacia la Iglesia de Elleh (al norte)
    MANOS = cuerpo(-.08, .04)                                 # donde brilla el botín
    TIZA = dict(color="#f4f1e8", borde="#2a2622", guion=.09, hueco=.025, punta=False, dy=-.3)

    g0, g1 = W("p5_0", "Numero") - .3 - M, F("p5b_0") - .05
    tNum, tCap, tPri, tDes = W("p5_0", "Numero"), W("p5_0", "Capilla"), W("p5_1", "primero"), W("p5_1", "Despiertas")
    tSal, tEmp = W("p5_1", "Sales"), W("p5_1", "empieza")
    tCas, tPar, tEsp = W("p5_2", "casi"), W("p5_2", "pared"), W("p5_2", "espalda")
    tUna, tTir, tMur = W("p5_2", "Una"), W("p5_2", "tirada"), W("p5_2", "muro")
    tTuD, tToc = W("p5_2", "doncella", 1), W("p5_2", "tocaba")
    tMoh, tMis, tEnc = W("p5_3", "Mohg"), W("p5_3", "mision"), W("p5_3", "encima")
    v1a, v1b = round(tDes - .04, 3), round(tSal - .74, 3)     # VENTANA 1: 136,50 → 141,80 (el despertar, scene-017)
    v2a, v2b = round(tMur + .43, 3), round(tTuD - .77, 3)     # VENTANA 2: 154,72 → 157,30 (el cadáver real, scene-019)
    PEG_DONCELLA = [.3997, .8064, .3]                         # resuelta con la cámara (medir.py): pegatina a la izq. del cuerpo
    toma("T2_capilla", g0, g1,
         [MAPA(),
          nova(tPri, GRACIA, t1=v1a, radio=1.0, color=ORO_VIVO, cada=1.25, intensidad=18),
          nova(v1a - .35, GRACIA, radio=1.9, color="#fff4d6", cada=1.1, intensidad=40),
          luz_flash(v1a - .33, GRACIA, color="#fff4d6", pico=160, y=3),
          dict(tipo="huellas", ruta=HUELLAS, t0=round(tSal - .59, 3), dur=round(tEmp + .55 - (tSal - .59), 3), paso=.12, tam=.16,
               lado=.05, color="#2a1a0e", fresca=.35, dy=.05),
          ruta(MURO, tPar - .03, .55, ancho=.045, **dict(TIZA, guion=.22, hueco=.05)),      # la pared: trazo grueso y largo
          ruta(CONTORNO, tTir - .08, 1.05, ancho=.028, estrella=True, **TIZA),
          dict(tipo="charco_sangre_t2c", u=cuerpo(-.05, -.03)[0], v=cuerpo(-.05, -.03)[1], radio=.36, alarga=1.45, giro=0,
               t0=round(tMur - .08, 3), dur=3.6, color="#6a0c0c", borde="#2a0404", brillo=.5, semilla=7, dy=.04, estrella=True),
          ruta([cuerpo(.02, .10)] + HUELLAS, tToc, .9, color=ORO_VIVO, borde="#3a2a10", ancho=.03, guion=.07, hueco=.035, punta=False,
               dy=-.29),
          dict(tipo="botin_t2c", u=MANOS[0], v=MANOS[1], dy=.3, t0=round(tEnc, 3), tam=.32, color="#fff4d6", halo=ORO_VIVO,
               motas=9, intensidad=6, alcance=3.2, semilla=11, estrella=True)],
         [cam(g0, .3790, .7990, 30, 50, -14), cam(tCap, .3822, .8035, 20, 52, -12), cam(tPri, .3832, .8045, 15.5, 54, -10.5),
          cam(v1a, .3835, .8048, 13.5, 55, -9.5), cam(v1b, .3835, .8000, 11.2, 54, -9),
          cam(tEmp, .3820, .7960, 10.5, 53, -8.5), cam(tCas, .3824, .7972, 11.4, 54, -8),
          cam(tEsp + .6, .3841, .8030, 11.0, 51, 155), cam(v2a, .3841, .8032, 10.5, 54, 160),
          cam(v2b, .3841, .8033, 10.3, 55, 163), cam(tMoh, .3843, .8032, 11.0, 56, 166),
          cam(tEnc, .3842, .8033, 10.6, 56.5, 168), cam(g1, .3841, .8034, 10.1, 58, 173)],
         hud=[dict(tipo="zona", t=g0 + .2, texto="NECROLIMBO"),
              dict(tipo="aviso", t0=tNum, t1=E("p5_0") + .3, texto="LA CAPILLA DE LA ESPERA", sub="NÚMERO CINCO", xy=(960, 860)),
              dict(tipo="marcador", ancla="gracia", t0=tCap, t1=v1a, titulo="EL PRIMER PASO",
                   sub="aquí sales a Necrolimbo · la capilla no sale en el mapa", icono="site_of_grace", lado="arriba"),
              dict(tipo="marcador", ancla="elleh", t0=tEmp, t1=tCas + .9, titulo="IGLESIA DE ELLEH", sub="justo al norte",
                   icono="church", icono_alto=70, lado="arriba"),
              dict(tipo="pegatina", slug="doncella_cadaver", ancla="peg_doncella", t0=tUna, t1=v2a, tam=250, giro=-3,
                   titulo="UNA DONCELLA DE LOS DEDOS"),
              dict(tipo="marcador", ancla="cuerpo", t0=tTuD, t1=tMoh - .9, titulo="TU DONCELLA", sub="la que te tocaba a ti",
                   color=ROJO, lado="arriba"),
              dict(tipo="pegatina", slug="mohg_cara", xy=(345, 500), t0=tMoh, t1=tMis - .1, tam=240, giro=2,
                   titulo="EN EL VIDEO DE MOHG"),
              dict(tipo="marcador", ancla="cuerpo", t0=tMis, t1=tEnc - .2, titulo="SU CADÁVER",
                   sub="su sangre sirve para una misión", color=ROJO, lado="arriba")],
         desenfoque=[[g0, 7], [tCap, 7.5], [tPri, 8], [tSal, 8], [tCas, 8.5], [tUna, 9], [tTuD, 8.5], [tEnc, 9], [g1, 9]],
         estrella=["«empieza» → tus huellas salen de junto a El primer paso hacia la Iglesia de Elleh y nacen justo delante de su cuerpo: "
                   "te fuiste sin verla → principio 2",
                   "«a tu espalda» → la cámara se da la vuelta 163° sobre el arranque de las huellas → principio 2",
                   "«tirada contra el muro, en un charco de su propia sangre» → contorno de tiza contra la pared sur de tiza y un "
                   "charco de sangre que se extiende (charco_sangre_t2c) → principio 1",
                   "«la que te tocaba a ti» → un hilo dorado sale de la doncella y corre entre tus huellas hasta donde fuiste: "
                   "estaba atada a ti → principio 3",
                   "«lo que llevaba encima» → el brillo de objeto recogible de Elden Ring sobre el cuerpo (botin_t2c) → principio 4"],
         anclas=anclas(gracia=GRACIA + [.6], elleh=ELLEH + [.6], cuerpo=[CX, CY, .25], peg_doncella=PEG_DONCELLA))
    # U13 (≤ 20 s de 3D sin clip): 128,9-136,5 (7,6 s) · 141,8-154,7 (12,9 s) · 157,3-171,5 (14,2 s). Durante cada ventana la
    # toma sigue corriendo debajo (el charco crece, la cámara avanza) y vuelve sin salto.
    VENTANAS["T2_capilla"] = [[v1a, v1b, "scene-017"], [v2a, v2b, "scene-019"]]


_t2()


# ============================================================ T3 · DOMINULA (p4, 246-297 s) · losa + DIORAMA altus + ★ aspas + ★ sangre
# Dirección (4-dic, disenar-tomas-3d), frase por frase:
#  «Número cuatro. Dominula, la aldea del molinar» → el pueblo DIBUJADO del mapa sube en losa con glow (contorno medido con
#    cv2 sobre mundo_8k: _dirigir/T3_dominula/dominula_pol.json) y a sus 5 molinos dibujados les brotan torre y aspas (★A).
#  «Al oeste de la Meseta Altus» → la cámara se abre a la meseta y brotan los árboles dorados de Altus (U16).
#  «Molinos que giran, flores por todas partes» → la meseta SUBE en diorama (mapa pintado, pinturaK ≤ .3 para que se sigan
#    viendo los molinos y casas dibujados); las aspas echan a girar; brotan flores rosas (las del clip 031); órbita HORARIA
#    vista desde arriba de +22 a −11 (33°) que baja a incl 37 y se acerca de 14,5 a 8,6.
#  «unas mujeres… que bailan en corro a tu alrededor» → pegatina de una bailarina (clip 031) + huellas en corro alrededor
#    de «Tú»; «Hasta que el baile…» → las huellas se cierran en espiral hacia ti → VENTANA clip 031 («emboscada»).
#  «Y en el centro del pueblo te espera un Apóstol Sacrodermo» → vuelve desde otro ángulo, nova roja en la plaza, el
#    diorama baja al papel y el Apóstol aparece con su cara (captura en Dominula) y su marcador.
#  «Es uno de los sitios más bonitos del juego» → cae la foto REAL del pueblo junto a él. «Hasta que lees la ropa» → el
#    traje (pegatina) arriba a la derecha, donde efectos.py pone su ficha → VENTANA clip 033 (el traje y la cara).
#  «…las que bailan en las fiestas de Dominula, la aldea de los molinos» → pueblo abajo a la izquierda (cuarto de arriba a
#    la derecha LIBRE para la ficha, 275-291,6 s): farolillos en corro y pétalos; las aspas aceleran en «molinos».
#  «Y termina con tres palabras» → las aspas se frenan y se PARAN. «Ligeramente manchado de sangre» → cae una gota roja,
#    la mancha se extiende y las huellas del corro reaparecen rojas (★C). «Ligeramente.» → otra gota. «una fiesta salió un
#    poco movida» → la mancha cubre el pueblo entero (la ironía de «ligeramente») y la cámara se aleja al mapa original.
# Medidas: plaza y molinos sobre mundo.jpg (mismas u, v que mundo_8k); clips de debajo en beats.json (031, 033).
T3_PL = (0.3778, 0.2800)                                        # plaza del pueblo (centro), medida
T3_MOL = [[0.3811, 0.2685, 1.0, -8], [0.3790, 0.2724, 1.1, 6], [0.3812, 0.2764, .95, -14],   # [u, v, escala, eje°] de los 5
          [0.3635, 0.2774, 1.05, 12], [0.3682, 0.2820, 1.0, -4]]                             # molinos DIBUJADOS en el mapa
T3_POL = [[0.3844, 0.2683], [0.383, 0.2678], [0.3815, 0.2685], [0.379, 0.268], [0.3782, 0.2689], [0.3785, 0.272],
          [0.3769, 0.2743], [0.3765, 0.2763], [0.3753, 0.2772], [0.374, 0.2758], [0.3742, 0.2741], [0.3725, 0.2728],
          [0.3714, 0.2747], [0.3692, 0.2749], [0.3688, 0.2768], [0.3669, 0.2776], [0.3656, 0.277], [0.3644, 0.2733],
          [0.3609, 0.2731], [0.3594, 0.2736], [0.3594, 0.2884], [0.3658, 0.2906], [0.3725, 0.2917], [0.3764, 0.2914],
          [0.3758, 0.2901], [0.3762, 0.2889], [0.3785, 0.2888], [0.3819, 0.2865], [0.3842, 0.2857], [0.3866, 0.2867],
          [0.3868, 0.2822], [0.3857, 0.2807], [0.3852, 0.2778], [0.384, 0.2755]]   # contorno del pueblo (cv2, 34 vértices)
_t3b = json.load(open(os.path.join(V, "beats.json"), encoding="utf-8"))
T3_BEAT = {b["id"]: b for b in (_t3b if isinstance(_t3b, list) else _t3b.get("beats", []))}


def _t3_loc(k, g0):
    """claves [[t global, valor]] → locales (toma() no convierte las claves propias de las capas nuevas: vel, crece)."""
    return [[round(a - g0, 3), b] for a, b in k]


def _t3_espiral(c, r0, r1, vueltas, n=40, a0=0.0):
    out = []
    for i in range(n):
        s = i / (n - 1)
        a, r = a0 + s * vueltas * 2 * math.pi, r0 + (r1 - r0) * s
        out.append([round(c[0] + r * math.cos(a) / 100, 5), round(c[1] + r * math.sin(a) / (100 * 7745 / 8192), 5)])
    return out


def toma_t3_dominula():
    g0, g1 = F("p4_0") - .2 - M, E("p4_4") + .3 + M                       # 245,78 → 297,21
    tNum, tDom, tMol = W("p4_0", "numero"), W("p4_0", "dominula"), W("p4_0", "molinar")
    tAl, tMes, tAlt = W("p4_1", "al"), W("p4_1", "meseta"), W("p4_1", "altus")
    tMoli, tGir, tFlo, tPar = W("p4_1", "molinos"), W("p4_1", "giran"), W("p4_1", "flores"), W("p4_1", "partes")
    tMuj, tBai, tCor, tAlr = W("p4_1", "mujeres"), W("p4_1", "bailan"), W("p4_1", "corro"), W("p4_1", "alrededor")
    tHas, tBaile, tEnC, tCen, tApo = (W("p4_1", "hasta"), W("p4_1", "baile"), W("p4_1", "en", 2), W("p4_1", "centro"),
                                      W("p4_1", "apostol"))
    tSit, tRopa = W("p4_2", "sitios"), W("p4_2", "ropa")
    tTra, tCer, tFie, tDom2 = W("p4_3", "traje"), W("p4_3", "ceremonial"), W("p4_3", "fiestas"), W("p4_3", "dominula")
    tMol2, tTer, tLig, tMan, tSan = (W("p4_3", "molinos"), W("p4_3", "termina"), W("p4_3", "ligeramente"),
                                     W("p4_3", "manchado"), W("p4_3", "sangre"))
    tLig2, tFie2, tMov = W("p4_4", "ligeramente"), W("p4_4", "fiesta"), W("p4_4", "movida")
    b31, b33 = T3_BEAT["scene-031"], T3_BEAT["scene-033"]
    v1 = [round(max(tBaile - .08, b31["t0"]), 3), round(b31["t1"] - .02, 3)]   # «…se convierte en una emboscada» (clip 031)
    v2 = [round(b33["t0"] + .01, 3), round(tCer - .6, 3)]                       # el traje y la cara (clip 033)
    VENTANAS["T3_dominula"] = [v1 + ["scene-031"], v2 + ["scene-033"]]

    corro = ovalo(T3_PL, .0055, .0058, n=30)
    corro = corro + [corro[0]]
    espiral = _t3_espiral(T3_PL, .55, .14, 1.6, n=44, a0=.3)
    farol = ovalo(T3_PL, .0075, .0079, n=24)
    farol = farol + [farol[0]]
    se_va = [[tEnC - .2, 1], [tEnC + .5, 0]]                  # las huellas del corro se borran al volver del clip
    capas = [
        MAPA(),
        DIORAMA("altus", relieve=[[tMoli, 0], [tMoli + 1.54, .55], [tPar + .5, 1], [tCen - .38, 1], [tCen + .92, 0]],
                pinturaK=[[tMoli, 0], [tMoli + 1.8, .3], [tCen - .38, .3], [tCen + .7, 0]], op=1, sueloSuave=True),
        *LOSA(T3_POL, [(tDom, tAl)]),
        # ★C (suelo): la mancha que se extiende desde la plaza y, en «salió un poco movida», cubre el pueblo
        dict(tipo="mancha_sangre_t3", u=T3_PL[0] + .0006, v=T3_PL[1] + .0004, radio=.55, t0=tLig + .68, gotas=12, semilla=13,
             crece=_t3_loc([[tLig + .68, 0], [tLig + 1.0, .2], [tMan, .26], [tSan + .5, .92], [tLig2 + .62, 1.0],
                            [tLig2 + 1.1, 1.32]], g0), estrella=True),
        dict(tipo="mancha_sangre_t3", u=T3_PL[0], v=T3_PL[1], radio=1.9, t0=tFie2 - .3, gotas=18, semilla=7, poligono=T3_POL,
             crece=_t3_loc([[tFie2 - .3, 0], [tMov + .2, 1.0], [tMov + 1.3, 1.18]], g0), estrella=True),
        # el corro: huellas alrededor de «Tú», que se cierran en espiral; luego las mismas, rojas
        dict(tipo="huellas", ruta=corro, t0=tBai, dur=1.6, paso=.16, tam=.14, lado=.045, color="#2a1a0e", dy=.05, fresca=.5,
             op=se_va),
        dict(tipo="huellas", ruta=espiral, t0=tHas - .45, dur=1.8, paso=.15, tam=.13, lado=.04, color="#2a1a0e", dy=.05,
             fresca=.5, op=se_va, estrella="«bailan en corro a tu alrededor. Hasta que el baile…» → huellas en corro alrededor "
                                            "de «Tú» que se cierran en espiral hacia ti antes del clip de la emboscada → principio 2"),
        dict(tipo="huellas", ruta=corro, t0=tSan - .1, dur=1.1, paso=.16, tam=.15, lado=.045, color="#9a1218", dy=.06,
             fresca=.4),
        # U16: árboles dorados de Altus (3 bosquecillos, dentro del corte del diorama) y flores rosas; siguen al diorama
        dict(tipo="arboles", poligono=ovalo((0.3515, 0.2815), .0042, .0062), n=18, tam=.16, color="#c47a22",
             crecer=[tAlt, tAlt + 1.0], semilla=17),
        dict(tipo="arboles", poligono=ovalo((0.3925, 0.2945), .0052, .0040), n=22, tam=.16, color="#d4a03a",
             crecer=[tAlt + .25, tAlt + 1.25], semilla=19),
        dict(tipo="arboles", poligono=ovalo((0.3640, 0.2985), .0040, .0035), n=14, tam=.15, color="#b5651e",
             crecer=[tAlt + .5, tAlt + 1.5], semilla=29),
        dict(tipo="arboles", poligono=ovalo((0.3745, 0.2835), .0205, .0145), n=380, tam=.045, color="#e0607a",
             huecos=[ovalo(T3_PL, .0036, .0038)], crecer=[tFlo, tFlo + 1.4], semilla=23),
        # ★A: aspas en los 5 molinos dibujados: brotan en «molinar», giran desde «giran», aceleran en «molinos» y se paran
        dict(tipo="aspas_dominula_t3", molinos=T3_MOL, t0=tMol, dur=.8, alto=.34, largo=.2, semilla=31,
             vel=_t3_loc([[tMol, 0], [tGir - .2, 0], [tGir + .9, .45], [tDom2, .45], [tMol2, 1.0], [tTer, .85],
                          [tLig - .1, 0]], g0),
             estrella="«Molinos que giran» → a los cinco molinos DIBUJADOS del mapa les brotan torre y aspas de celosía 3D "
                      "que giran, aceleran en «la aldea de los molinos» y se paran en «tres palabras» → principio 5"),
        # la fiesta: farolillos en corro y pétalos; se apagan en «Ligeramente»
        dict(tipo="luces", ruta=farol, paso=.3, tam=.34, t0=tCer - .55, dur=2.1, op=[[tLig - .05, 1], [tLig + .45, 0]]),
        polvo(tFie, 1.2, u=T3_PL[0], v=T3_PL[1], radio=.006, n=44, color="#e8829a", tam=.35, vel=.5, sube=1.5, vida=2.4,
              op=.9, semilla=41),
        nova(tEnC, T3_PL, radio=.7, color=ROJO, intensidad=24),
        luz_flash(tApo, T3_PL, color=ROJO, pico=160, y=3),
        dict(tipo="gota", u=T3_PL[0] + .0006, v=T3_PL[1] + .0004, alto=7, t0=tLig, dur=.7, color="#d0202a", tam=.5),
        dict(tipo="gota", u=T3_PL[0] - .0012, v=T3_PL[1] + .0009, alto=6, t0=tLig2, dur=.65, color="#d0202a", tam=.4),
        # «uno de los sitios más bonitos del juego»: la foto real del pueblo cae junto a él
        dict(tipo="lamina", imagen=f"{R}/pantallas/dominula.jpg", u=0.3865, v=0.3005, ancho=3.0, giro=-8, t0=tSit - .25,
             dur=.9, alto=7, op=[[tRopa + .55, 1], [tRopa + .9, 0]]),
    ]
    S = .3                                                               # «sobre»: mira al suelo EXACTO del pueblo en el diorama
    camara = [
        cam(g0, .383, .300, 24, 63, 10),
        cam(tDom - .08, .3795, .287, 13, 60, 7),
        cam(tMol, .3765, .2790, 7.8, 57, 3),
        cam(tAl + .42, .373, .291, 12, 58, 12),
        dict(cam(tMoli + .04, .371, .293, 14.5, 55, 22), sobre=S),
        dict(cam(tFlo + .48, .373, .288, 12.5, 46, 19), sobre=S),
        dict(cam(tMuj - .2, .3755, .2845, 10.8, 39, 11), sobre=S),
        dict(cam(tCor - .24, .377, .2825, 9.6, 37, 2), sobre=S),
        dict(cam(tBaile - .18, .378, .2815, 9.0, 40, -6), sobre=S),
        dict(cam(v1[1] + .05, .378, .2815, 8.6, 44, -10), sobre=S),
        dict(cam(tCen + .52, .378, .2815, 8.0, 54, -11.5), sobre=S),
        cam(tApo + .24, .3785, .2822, 7.6, 65, -10),
        cam(tSit - .04, .3765, .2855, 9.6, 64, -6),
        cam(tRopa - 1.1, .377, .2850, 8.8, 63, -3),
        cam(v2[0] - .08, .379, .2835, 8.4, 62, -1),
        cam(v2[1], .3905, .2745, 9.6, 60, 2),                            # pueblo abajo a la izquierda: ficha arriba a la derecha
        cam(tMol2, .3890, .2750, 8.8, 61, 4),
        cam(tLig + .57, .3870, .2758, 7.6, 62, 5),
        cam(tLig2 + .45, .3855, .2765, 7.3, 63, 6),
        cam(tMov + .06, .381, .287, 15, 66, 3),
        cam(g1, .3805, .289, 17, 67, 2),
    ]
    hud = [
        dict(tipo="aviso", t0=tNum, t1=tMol - .6, texto="Dominula", sub="Número cuatro", xy=(960, 864)),
        dict(tipo="marcador", ancla="dominula", t0=tMol - .5, t1=tMoli + .3, titulo="Dominula", sub="la aldea del molinar",
             color=ORO, lado="abajo", largo=70, icono="dominula_windmill_village", icono_alto=74),
        dict(tipo="zona", t=tMes, texto="Meseta Altus"),
        dict(tipo="pegatina", slug="bailarina_dominula", ancla="baila", t0=tMuj - .1, t1=tHas + .1, tam=280, giro=3,
             titulo="Las bailarinas"),
        dict(tipo="marcador", ancla="tu", t0=tAlr - .15, t1=v1[0] + .3, titulo="Tú", color=ORO_VIVO, lado="abajo", largo=46),
        dict(tipo="marcador", ancla="plaza", t0=tApo - .1, t1=E("p4_1") + .5, titulo="Apóstol Sacrodermo",
             sub="te espera en la plaza", color=ROJO, lado="arriba", largo=70),
        dict(tipo="pegatina", slug="apostol_dominula", ancla="apostol", t0=tApo - .05, t1=E("p4_1") + .45, tam=300, giro=-3),
        dict(tipo="pegatina", slug="traje_festivo", ancla="traje", t0=tRopa - .15, t1=v2[0], tam=300, giro=2),
        dict(tipo="marcador", ancla="plaza", t0=tDom2 - .1, t1=tTer, titulo="Dominula", sub="la aldea de los molinos",
             color=ORO, lado="abajo", largo=60, icono="dominula_windmill_village", icono_alto=64),
    ]
    toma("T3_dominula", g0, g1, capas, camara, hud=hud,
         anclas=anclas(dominula=[0.3735, 0.2890, .9], plaza=[T3_PL[0], T3_PL[1], .5], tu=[T3_PL[0], T3_PL[1], .3],
                       baila=[0.3950, 0.2905, .6], apostol=[0.3500, 0.2835, .6], traje=[0.4005, 0.2885, .6]),
         desenfoque=[[g0, 6.5], [tMol, 7.5], [tMoli, 7], [tPar + .5, 8.5], [tCen - .4, 8.5], [tCen + .9, 7], [v2[1], 7],
                     [tLig2 + .4, 7.5], [g1, 7]],
         focoRango=.2, dofSano=True, sol=[-40, 66, -25],
         estrella=["«Molinos que giran» → a los cinco molinos DIBUJADOS del mapa les brotan torre y aspas de celosía 3D que "
                   "giran, aceleran en «la aldea de los molinos» y se paran en «tres palabras» → principio 5",
                   "«Ligeramente manchado de sangre» → gota roja en la plaza, la mancha se extiende y las huellas del corro "
                   "reaparecen rojas; en «salió un poco movida» la mancha cubre el pueblo entero → principio 2",
                   "«bailan en corro a tu alrededor. Hasta que el baile…» → huellas en corro alrededor de «Tú» que se cierran "
                   "en espiral hacia ti antes del clip de la emboscada → principio 2"])


toma_t3_dominula()


# ======================================================================= T4 · NOKRON (396,0-465,4) · el papel que se deshace en estrellas
# Voz p3_0-p3_5: «Número tres. Nokron, la Ciudad Eterna. Bajo Necrolimbo hay otro mundo. Bajas a un río subterráneo, y te
# encuentras con algo que no debería estar ahí. Un cielo estrellado. Bajo tierra. […] Dice que los destruyeron.»
# ★ (R51; 4-dic, 2.ª versión tras el crítico: sin bisagra, sin rendija y sin portazo, que eran K2b/K1): el papel del mundo,
# por el contorno REAL de la región del río Siofra (Siofra + Nokron; la isla de Mohgwyn, al este, queda fuera; medido sobre
# ../mapas/rios_8k.jpg = el mapa SUBTERRÁNEO del juego, la capa «subterráneo» de la propia tecla M, mismo marco u,v que
# mundo_8k), primero se TRASLUCE («hay otro mundo»: como una hoja a contraluz, se ve el mapa de abajo) y luego se DESHACE en
# polvo de estrellas desde el pozo («no debería estar ahí»): por la boca se ve ESE mapa original a su hondura, con
# paralaje de verdad, y colgado entre los dos un cielo de estrellas. «Hace mucho tiempo» → las motas caen y el papel se
# REHACE (tramo cerrado ≈436,7-440,8, con la ira dorada encima del papel) · «desterrados» → se deshace otra vez con frente
# dorado · «profundo» → el suelo se aleja al doble · «falso» → deja de titilar y asoma la roca · «destruyeron» → las
# estrellas se apagan una a una, el subsuelo se vuelve ceniza y DESPUÉS el papel se rehace intacto (464,3; U4).
# Tramos abiertos a la vista (U1, ≤ 14 s cada uno; las ventanas los cortan): 402,7-411,3 · 416,0-419,95 · 423,05-431,15 ·
# 434,85-436,7 · 440,9-454,2 · 457,2-464,3. La malla es PLANA (a ras del papel): no hay 3D grande, la hondura vive en el
# shader.
# Ventanas (U13, clip real del beat de debajo): 048/049 cielo estrellado y ruinas de noche · 050 monje Nox · 051 atuendo
# Nox · 054 Nokron. Cuarto de arriba a la derecha LIBRE de 434,8 a 451,4 (ficha de la capucha Nox de efectos.py).
# Medido en atlas/_dirigir/T4_nokron/ (medir_tapa.py, poligono.py, proyectar_v2.py).
T4_SIOFRA = [[0.5616, 0.6635], [0.5548, 0.662], [0.544, 0.6677], [0.5274, 0.6671], [0.5196, 0.6692], [0.5118, 0.6759],
             [0.5064, 0.6883], [0.5025, 0.6924], [0.4845, 0.6935], [0.4771, 0.6981], [0.4757, 0.7079], [0.4806, 0.7209],
             [0.4801, 0.7317], [0.4781, 0.7358], [0.4664, 0.7462], [0.4591, 0.7648], [0.4601, 0.7735], [0.4654, 0.7808],
             [0.4732, 0.7844], [0.4854, 0.7942], [0.4898, 0.7937], [0.5001, 0.7864], [0.5172, 0.7818], [0.5294, 0.7833],
             [0.5406, 0.7777], [0.5475, 0.7782], [0.5587, 0.7864], [0.5621, 0.7864], [0.565, 0.7839], [0.566, 0.6718]]
T4_RIOS = f"{R}/mapas/rios_8k.jpg"
T4_C = (0.513, 0.735)                     # centro de la boca (u, v)
T4_POZO = (0.475, 0.77)                   # el pozo del río Siofra: de ahí arranca el deshacerse


def _t4():
    g0, g1 = F("p3_0") - .15 - M, F("p3b_0")
    F4 = F("p3_4")
    t_nok, t_eter = W("p3_0", "Nokron"), W("p3_0", "Eterna")
    t_hay, t_bajas, t_rio = W("p3_1", "hay"), W("p3_1", "Bajas"), W("p3_1", "rio")
    t_enc, t_deb, t_ahi, t_cielo1 = W("p3_1", "encuentras"), W("p3_1", "deberia"), W("p3_1", "ahi"), W("p3_1", "cielo")
    t_ruin, t_estr2 = W("p3_2", "Ruinas"), W("p3_2", "estrellas")
    t_lag, t_copia = W("p3_2", "lagrima"), W("p3_2", "copia")
    t_cielo3, t_adorno, t_la3 = W("p3_3", "cielo"), W("p3_3", "adorno"), W("p3_3", "La")
    t_nox, t_ira, t_dest, t_prof = W("p3_4", "Nox"), W("p3_4", "ira"), W("p3_4", "desterrados"), W("p3_4", "profundo")
    t_falso, t_espera = W("p3_4", "falso"), W("p3_4", "espera")
    t_dest5, t_bajo5, t_cielo5, t_duro = W("p3_5", "Desterrados"), W("p3_5", "bajo"), W("p3_5", "cielo"), W("p3_5", "duro")
    t_dice, t_destr = W("p3_5", "dice"), W("p3_5", "destruyeron")
    V1 = [W("p3_1", "estrellado") - .02, W("p3_2", "paisaje") - .23]     # 411,30-416,00 · 048 → 049
    V2 = [W("p3_2", "unos") + .06, t_lag - .16]                          # 419,95-423,05 · 050
    V3 = [t_la3 - .07, F4 - .27]                                         # 431,15-434,85 · 051
    V4 = [W("p3_5", "Y") + .24, t_duro + .18]                            # 454,20-457,20 · 054
    xyz = lambda uv, y: [round((uv[0] - .5) * 100, 2), y, round((uv[1] - .5) * 100 * 7745 / 8192, 2)]
    papel = dict(
        tipo="papel_estrellas_t4n", estrella=True, poligono=T4_SIOFRA, fondo=T4_RIOS, origen=list(T4_POZO), semilla=404,
        color="#cfe0ff", color2=ORO_VIVO, color3=LUNA, tinteFondo="#c4d0f2", exposicion=1.7, techo=-1.0, paso=.5,
        densidad=.42, filo=.018, motas=650, sube=2.0, vida=1.5, t0=round(t_hay - .1, 3),
        # «hay otro mundo» se trasluce · «Bajas» más · al terminar de deshacerse ya no hace falta (se apaga dentro de V1)
        op=[[t_hay - .05, 0], [t_hay + 1.2, .28], [t_bajas, .3], [t_bajas + 1.4, .55], [t_deb + 2.1, .55], [V1[0] + .6, 0]],
        # «no debería estar ahí» se deshace desde el pozo · «Hace mucho tiempo» se rehace · «desterrados» otra vez ·
        # «destruyeron» se rehace intacto
        sale=[[t_deb - .05, 0], [t_deb + 2.0, 1.08], [F4 - .05, 1.08], [F4 + 1.55, 0],
              [t_dest - .05, 0], [t_dest + 1.9, 1.08], [t_destr + .7, 1.08], [t_destr + 2.2, 0]],
        dy=[[t_hay, -2.2], [t_prof - .1, -2.2], [t_prof + 1.4, -5.5]],                    # «a lo más profundo» → se aleja
        brilloK=[[t_deb - .1, 1.3], [t_deb + 2.4, .9], [F4, 1.1], [t_dest - .1, 1.5], [t_dest + 2.2, .9], [t_destr, 1.2]],
        tinteK=[[t_dest - .3, 0], [t_dest - .1, 1.0], [t_destr + .3, 1.0], [t_destr + .7, .3]],  # 2.ª vez: frente y motas de oro
        # las estrellas «respiran» todo el rato (el ★ sigue vivo alrededor de las ventanas)
        intensidad=[[t_deb, 0], [t_deb + 1.4, .6], [t_deb + 2.4, 1.0], [V1[0], 1.1], [V1[1] + .2, .9], [t_ruin, 1.0],
                    [t_estr2, 1.35], [V2[0], 1.0], [V2[1], 1.1], [t_lag + .3, .95], [t_copia, 1.2], [t_cielo3, 1.3],
                    [t_adorno, .7], [V3[0], .9], [V3[1], 1.0], [F4 + 1.6, 0], [t_dest - .1, 0], [t_dest + 1.2, .8],
                    [t_prof + 1.4, 1.1], [t_falso - .2, 1.2], [t_falso + .8, .8], [t_espera, 1.0], [t_dest5, .9],
                    [t_cielo5, 1.25], [V4[0], 1.0], [V4[1], 1.1], [t_dice, 1.2], [t_destr, 1.15]],
        gris=[[t_falso - .1, 0], [t_falso + .8, .85], [t_falso + 2.5, .45], [t_cielo5 - .1, .45], [t_cielo5 + .6, .8],
              [t_cielo5 + 1.6, .4]],                                                       # «falso» → asoma la roca
        oscuro=[[t_destr - .1, 0], [t_destr + .7, 1.0]],                                   # «destruyeron» → se apagan
        crecer=[round(t_copia, 3), round(t_copia + 1.8, 3)], centro=[0.500, 0.755], radio=1.3,  # «te copia» → invocación
        anclas={"f_rio": [0.535, 0.725, .4], "f_nokron": [0.497, 0.735, .4], "f_lagrima": [0.500, 0.755, .3],
                "f_fondo": [0.505, 0.74, .4], "f_monje": [0.500, 0.730, .3]},    # a la vista por la boca (proyectar_v2)
        anclaCielo="cielo")
    capas = [
        MAPA(oscuro=[[t_deb, 0], [t_deb + 2.0, .18], [F4 + .1, .18], [F4 + 1.6, 0], [t_dest - .1, 0], [t_dest + 1.8, .18],
                     [t_destr + .7, .18], [t_destr + 2.2, 0]]),
        papel,
        # «la ira de la Voluntad Mayor» → anillo dorado sobre el papel ya rehecho y luz dorada desde arriba
        nova(t_ira, T4_C, t1=t_ira + 2.3, radio=8.5, color=ORO_VIVO, cada=1.15, intensidad=40, dy=.1),
        dict(tipo="luz", xyz=xyz(T4_C, 14), color=ORO_VIVO, dist=50, decae=1.2,
             intensidad=[[t_ira - .02, 0], [t_ira + .15, 300], [t_ira + 1.6, 0]]),
        # «más duro todavía» → anillo rojo sobre la boca
        nova(V4[1] + .05, T4_C, t1=V4[1] + 1.2, radio=7, color=ROJO, cada=1.1, intensidad=30, dy=.1),
    ]
    K = [  # t, u, v, dist, incl, giro, y (la «y» baja la mirada DENTRO de la boca cuando hace falta)
        (g0, .505, .735, 70, 64, 18, 0), (t_eter, .490, .755, 52, 61, 10, 0),
        (t_hay, .505, .740, 38, 58, 2, 0), (t_rio, .512, .733, 31, 56, -6, 0),
        (t_deb, .514, .732, 27, 54, -12, -.6), (t_cielo1, .514, .732, 24, 55, -16, -1.0),
        (V1[1], .503, .745, 19, 57, -30, -1.2), (t_ruin, .503, .745, 18.5, 57, -33, -1.2),
        (V2[1], .500, .752, 16.5, 58, -40, -1.6), (t_copia, .500, .752, 16, 59, -43, -1.6),
        (t_cielo3, .510, .742, 18, 55, -47, -1.0), (t_la3 - .3, .510, .742, 19, 54, -49, -1.0),
        # 434,8-451,3 el foco corre a la izquierda del cuadro (a lo largo del eje «derecha» de la cámara): arriba a la
        # derecha vive la ficha de la capucha Nox
        (V3[1], .537, .759, 32, 56, -38, 0), (t_ira, .539, .757, 34, 58, -32, 0),
        (t_dest, .540, .755, 31, 57, -26, -.5), (t_prof + 1.45, .541, .753, 27, 60, -20, -2.4),
        (t_falso, .541, .751, 25, 55, -14, -1.4), (t_espera, .542, .749, 24, 55, -9, -1.8),
        (t_dest5, .534, .744, 25, 53, -5, -.6), (t_cielo5 - .2, .524, .740, 25, 54, -2, -.6),
        (V4[1], .513, .738, 27, 55, 6, -.5), (t_dice + .1, .513, .738, 28, 56, 9, -.5),
        (t_destr, .513, .738, 30, 57, 12, 0), (g1, .513, .738, 40, 60, 16, 0),
    ]
    camara = [dict(cam(t, u, v, d, i, gi), y=y) for t, u, v, d, i, gi, y in K]
    hud = [
        dict(tipo="zona", t=g0, texto="NECROLIMBO · BOSQUE NEBLINOSO"),
        dict(tipo="aviso", t0=F("p3_0") + .05, t1=t_eter + .9, texto="NOKRON, LA CIUDAD ETERNA", sub="Número tres"),
        dict(tipo="marcador", ancla="pozo", t0=t_nok + .1, t1=t_bajas - .1, titulo="Pozo del río Siofra",
             sub="la bajada al subsuelo", icono="underground_river_well", lado="arriba", largo=70),
        dict(tipo="marcador", ancla="ruinas_nb", t0=t_eter - .1, t1=t_bajas - .1, titulo="Ruinas del Bosque Neblinoso",
             sub="su cráter baja a Nokron", icono="ruins", lado="abajo", largo=60),
        dict(tipo="zona", t=t_bajas + .2, texto="RÍO SIOFRA · BAJO NECROLIMBO"),
        dict(tipo="marcador", ancla="f_rio", t0=t_enc + .2, t1=V1[0] + .1, titulo="Río Siofra", sub="un río bajo tierra",
             color=ORO, lado="arriba", largo=70),
        dict(tipo="marcador", ancla="cielo", t0=t_ahi + .04, t1=t_ruin - .23, titulo="Un cielo estrellado", sub="bajo tierra",
             color=LUNA, lado="abajo", largo=60),
        dict(tipo="marcador", ancla="f_nokron", t0=t_ruin, t1=V2[0] + .1, titulo="Ruinas de Nokron", sub="la Ciudad Eterna",
             icono="eternal_city", color=ORO, lado="arriba", largo=70),
        dict(tipo="pegatina", slug="lagrima_mimetica", ancla="f_lagrima", t0=t_lag, t1=t_cielo3 - .3, tam=230, giro=-4,
             titulo="Lágrima mimética"),
        dict(tipo="marcador", ancla="cielo", t0=t_cielo3 + .06, t1=V3[0] + .1, titulo="Ese cielo", sub="no es un adorno",
             color=ROJO, lado="abajo", largo=60),
        # papel ya rehecho: los Nox, encima de donde estaba la boca
        dict(tipo="marcador", ancla="nox_arriba", t0=t_nox - .1, t1=t_dest - .2, titulo="Los Nox",
             sub="la ira de la Voluntad Mayor", color=ORO, lado="abajo", largo=60),
        dict(tipo="marcador", ancla="f_fondo", t0=t_prof - .1, t1=t_falso - .4, titulo="Desterrados", sub="a lo más profundo",
             color=ROJO, lado="abajo", largo=60),
        dict(tipo="marcador", ancla="cielo", t0=t_falso + .15, t1=t_espera - .25, titulo="Un falso cielo nocturno",
             sub="bajo tierra", color=LUNA, lado="abajo", largo=60),
        dict(tipo="pegatina", slug="monje_nox", ancla="f_monje", t0=t_espera - .05, t1=t_dest5 - .25, tam=300, giro=3,
             titulo="Monje Nox · a la espera"),
        dict(tipo="marcador", ancla="cielo", t0=t_bajo5, t1=V4[0] + .1, titulo="Desterrados", sub="bajo un cielo falso",
             color=LUNA, lado="abajo", largo=60),
        dict(tipo="aviso", t0=t_dice, t1=t_destr - .02, texto="DESTERRADOS", sub="Lo que dice el texto en inglés",
             xy=(960, 870)),
        dict(tipo="aviso", t0=t_destr, t1=g1, texto="DESTRUIDOS", sub="Lo que dice el texto japonés",
             xy=(960, 870)),
    ]
    toma("T4_nokron", g0, g1, capas, camara, hud=hud, desenfoque=[[g0, 8], [t_ruin - 1.5, 9], [t_dest, 8.5], [g1, 8]],
         anclas=anclas(pozo=T4_POZO, ruinas_nb=(0.459, 0.785), nox_arriba=(T4_C[0], T4_C[1], .6)),
         estrella=["«debería» → el papel del río Siofra se trasluce y se deshace en polvo de estrellas desde el pozo: por la "
                   "boca se ve el mapa subterráneo original a su hondura, con un cielo estrellado colgado bajo tierra → "
                   "principio 5",
                   "«Hace» → las motas caen y el papel se rehace; la ira dorada cae sobre el papel entero → principio 6",
                   "«profundo» → el suelo de la boca se aleja al doble de hondo → principio 2",
                   "«falso» → el cielo deja de titilar y asoma la roca entre las estrellas → principio 6",
                   "«destruyeron» → las estrellas se apagan una a una, el subsuelo se vuelve ceniza y el papel se rehace; "
                   "el aviso pasa de DESTERRADOS a DESTRUIDOS → principio 7"])
    VENTANAS["T4_nokron"] = [[round(V1[0], 3), round(V1[1], 3), "scene-048"], [round(V2[0], 3), round(V2[1], 3), "scene-050"],
                             [round(V3[0], 3), round(V3[1], 3), "scene-051"], [round(V4[0], 3), round(V4[1], 3), "scene-054"]]


_t4()


# ======================================================================= T5_sol · N.º 2 · EL CASTILLO DE SÓL (597,6-629,3 s)
# Dirección (disenar-tomas-3d, 4-dic-2026), frase por frase:
#   «Número dos. El Castillo de Sól» → del noreste del papel (Picos, lago helado, Árbol Hierático arriba) la cámara empuja al
#     castillo; el DIBUJO del castillo sube en losa con glow en «Castillo» y su ícono ORIGINAL se clava en «Sól».
#   «En los Picos de los gigantes» → grúa atrás y arriba: los montes rayados alrededor (rótulo de región).
#   «camino del Campo sacroníveo» → la cámara gira y mira AL OESTE, por donde sigue el camino: rótulo «al oeste»; la losa baja.
#   «Un castillo enterrado en la nieve» → sube el DIORAMA picos_sol (1,6 s, órbita del sur al sureste que desacelera) y ★: el
#     ícono del Castillo de Sól se despliega del papel como un recortable de libro y un ventisquero lo entierra hasta las
#     murallas; en «nieve» empieza a nevar.
#   «con el Comandante Niall … pierna de metal» → VENTANA: clip REAL de la pelea con Niall (scene-072). Escondido ahí, la
#     cámara pasa a tele (fov 28 → 24) y baja a incl 47: al volver, el diorama se ve más rasante.
#   «Y en una iglesia del castillo» → foto de la Iglesia del Eclipse; «sobre un altar, el Shotel del eclipse» → el arma.
#   «eclipse» → el ícono se pliega, la nieve se deshace y el diorama baja (1,2 s, incl 68) al papel ORIGINAL.
#   «La mayoría sube» → el castillo vuelve a subir en losa (el verbo le pasa al mapa); «medallón» → la mitad IZQUIERDA.
#   «llave del Árbol Hierático» → flecha de RELACIÓN (no es ruta) del castillo al Árbol, con la cámara girando al norte para
#     que la flecha vaya «hacia delante»; «de Miquella» → su cara. «La coges y te vas» → el medallón se va y la cámara se aleja.
#   Después (efectos.py): clip real de la iglesia (629-635) y el MG eclipse_fallido.
# Medidas sobre mapas/mundo.jpg (4-dic): dibujo del castillo u .6227-.6368 · v .1793-.2071 (contorno a mano siguiendo las
# murallas; el automático con cv2 se fundía con el rayado del monte del oeste); Campo sacroníveo = la llanura nevada del oeste
# (u .50-.60) → rótulo en (.555, .215); Árbol Hierático = lugares.json; el pergamino «Mountaintops of the Giants» (.709, .393)
# queda fuera de la losa y del diorama (no se corta ninguna letra). El castillo está a 18 unidades del borde de arriba del
# mapa (orla 0): las claves de cámara se comprobaron con rayos contra el relieve del diorama (_dirigir/T5_sol/marco3d.py)
# para que nunca se vea el borde; por eso el diorama no baja de incl 47 y la toma usa fov 28 (tele, más maqueta).
T5_CAS = (.6295, .1945)                                   # centro del dibujo del castillo (el ★ y la losa)
T5_POL = [[.6288, .1789], [.6353, .1789], [.6353, .1908], [.6356, .1940], [.6372, .2006], [.6359, .2027], [.6318, .2066],
          [.6282, .2075], [.6261, .2069], [.6226, .2028], [.6223, .1980], [.6252, .1951], [.6255, .1902], [.6287, .1876]]


def T5_cam(t, u, v, dist, incl, giro, fov=28):
    return dict(cam(t, u, v, dist, incl, giro), fov=fov)


T5_tN, T5_tCas, T5_tSol = W("p2_1", "numero"), W("p2_1", "castillo"), W("p2_1", "sol")
T5_tPic, T5_tCam, T5_tCpo = W("p2_2", "picos"), W("p2_2", "camino"), W("p2_2", "campo")
T5_tCa2, T5_tEnt, T5_tNie = W("p2_2", "castillo"), W("p2_2", "enterrado"), W("p2_2", "nieve")
T5_tCom, T5_tIgl, T5_tAlt = W("p2_2", "comandante"), W("p2_2", "iglesia"), W("p2_2", "altar")
T5_tSho, T5_tEcl = W("p2_2", "shotel"), W("p2_2", "eclipse")
T5_tSub, T5_tMed, T5_tLla = W("p2_3", "sube"), W("p2_3", "medallon"), W("p2_3", "llave")
T5_tArb, T5_tMiq, T5_tCog, T5_tVas = W("p2_3", "arbol"), W("p2_3", "miquella"), W("p2_3", "coges"), W("p2_3", "vas")
T5_g0, T5_g1 = T5_tN - 1.55, T5_tVas + 1.0               # 597,6 (fundido con el MG cien) → 629,3 (clip de la iglesia)
VENTANAS["T5_sol"] = [[round(T5_tCom - .25, 3), round(T5_tIgl - .9, 3), "scene-072"]]   # Niall, clip real (609,7-613,8)

toma("T5_sol", T5_g0, T5_g1, [
    MAPA(),
    DIORAMA("picos_sol", op=1, alto=4.5,   # 5-dic: con 7 los Picos salían como bultos (el usuario lo vio en 10:08)
            relieve=[[T5_tCa2 - .95, 0], [T5_tCa2 - .15, .55], [T5_tEnt + .05, 1], [T5_tEcl + .3, 1], [T5_tSub - .25, 0]],
            pinturaK=[[T5_tCa2 - .85, 0], [T5_tCa2 + .3, 1], [T5_tEcl + .35, 1], [T5_tSub - .3, 0]]),
    *LOSA(T5_POL, [(T5_tCas, T5_tCpo - .15), (T5_tSub, T5_tCog)], elev=.7, grosor=.35),
    # ★ «enterrado»: el ícono ORIGINAL del mapa se despliega del papel (bisagra con rebote) y la nieve lo entierra
    dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/iconos/castle_sol.png", u=T5_CAS[0], v=T5_CAS[1], alto=2.2,
         t0=round(T5_tCa2 - .05, 3), t1=round(T5_tEcl + .95, 3),
         elev=[[T5_tCa2, 0], [T5_tCa2 + .5, 1], [T5_tEcl + .1, 1], [T5_tEcl + .65, 0]],
         sale=[[T5_tEnt - .05, 0], [T5_tNie + .3, .72], [T5_tIgl - .75, 1], [T5_tEcl + .15, 1], [T5_tEcl + .75, 0]],
         op=[[T5_tCa2 - .05, 0], [T5_tCa2 + .1, 1], [T5_tEcl + .7, 1], [T5_tEcl + .95, 0]],
         hunde=.42, semilla=37, ancla="castillo_cima", estrella=True),
    dict(tipo="nieve", poligono=circulo((T5_CAS[0], T5_CAS[1] + .003), .026), n=300, tam=.2, alto=6, vel=1.5, deriva=.5,
         color="#f4f8fc", t0=round(T5_tNie, 3), t1=round(T5_tEcl + .8, 3), opMax=.85, semilla=23),
    polvo(T5_tCa2, .7, u=T5_CAS[0], v=T5_CAS[1], radio=.012, n=20, trozos=0, tam=.7, vel=.5, sube=.45, color="#e9e3d3",
          semilla=17),
    polvo(T5_tEnt, 1.0, u=T5_CAS[0], v=T5_CAS[1] + .001, radio=.016, n=30, trozos=0, tam=.9, vel=.4, sube=.35,
          color="#f4f7fb", semilla=29),
    polvo(T5_tEcl + .15, .8, u=T5_CAS[0], v=T5_CAS[1], radio=.014, n=24, trozos=0, tam=.8, vel=.45, sube=.3,
          color="#eef2f6", semilla=41),
    flecha(list(T5_CAS), L["arbol_hieratico"], T5_tLla - .05, ORO_VIVO, dur=1.1, ancho=.9, arco=3.2, curva=.1, oro="#fff1c4",
           op=[[T5_tLla - .1, 1], [T5_tCog, 1], [T5_tCog + .7, 0]]),
], [
    T5_cam(T5_g0, .655, .262, 40, 62, -8),                  # noreste del papel: Picos, lago helado, Árbol Hierático
    T5_cam(T5_tN + .2, .641, .228, 27, 62, -6),
    T5_cam(T5_tSol + .1, .6295, .197, 13, 61, -3),          # «Sól»: el castillo en losa
    T5_cam(T5_tPic - .1, .629, .198, 12.2, 61, -1),
    T5_cam(T5_tCam - .2, .633, .214, 24, 64, 6),            # «Picos de los gigantes»: grúa atrás
    T5_cam(T5_tCpo + .55, .602, .214, 27, 62, 16),          # «Campo sacroníveo»: mira al oeste, empieza el giro
    T5_cam(T5_tCa2 - .85, .618, .207, 21, 57, 20),          # sube el diorama: órbita del sur al sureste que desacelera
    T5_cam(T5_tCa2 + .05, .627, .202, 16, 54, 30),
    T5_cam(T5_tEnt + .45, .629, .202, 13.2, 54, 40),
    T5_cam(T5_tCom - .3, .629, .202, 12.6, 53, 46),         # (ventana Niall: el cambio a tele queda escondido)
    T5_cam(T5_tIgl - .9, .629, .202, 14, 48, 51, fov=24),
    T5_cam(T5_tAlt - .1, .629, .201, 13.5, 47, 54, fov=24),
    T5_cam(T5_tEcl + .3, .629, .201, 14, 48, 56, fov=24),
    T5_cam(T5_tSub - .25, .628, .198, 17, 68, 48),          # el diorama ya bajó: papel ORIGINAL a incl 68
    T5_cam(T5_tMed - .5, .628, .197, 13.5, 64, 40),
    T5_cam(T5_tLla - .55, .616, .176, 19, 65, 24),          # «llave»: gira al norte, se abre hacia el Árbol Hierático
    T5_cam(T5_tArb + .3, .604, .150, 28, 68, 12),
    T5_cam(T5_tCog, .605, .152, 28.5, 68, 10),
    T5_cam(T5_g1, .624, .214, 36, 64, 6),                   # «te vas»: se aleja
], hud=[
    dict(tipo="aviso", t0=round(T5_tN - .15, 3), t1=round(T5_tSol + .35, 3), texto="El Castillo de Sól", sub="Número dos",
         xy=(960, 864)),
    dict(tipo="marcador", ancla="castillo", t0=round(T5_tSol + .25, 3), t1=round(T5_tCpo + .95, 3), titulo="Castillo de Sól",
         icono="castle_sol", icono_alto=78, lado="arriba", largo=70),
    dict(tipo="zona", t=round(T5_tPic, 3), texto="Picos de los gigantes"),
    dict(tipo="marcador", ancla="sacroniveo", t0=round(T5_tCpo - .05, 3), t1=round(T5_tCa2 - .2, 3), titulo="Campo sacroníveo",
         sub="al oeste", lado="arriba", largo=60),
    dict(tipo="pegatina", slug="iglesia_eclipse_foto", xy=(500, 500), t0=round(T5_tIgl - .05, 3), t1=round(T5_tSho - .1, 3),
         tam=300, giro=-3, titulo="Iglesia del Eclipse"),
    dict(tipo="pegatina", slug="shotel_eclipse", xy=(1520, 520), t0=round(T5_tSho - .05, 3), t1=round(T5_tEcl + .5, 3),
         tam=280, giro=4, titulo="Shotel del eclipse"),
    dict(tipo="pegatina", slug="medallon_izq", xy=(480, 560), t0=round(T5_tMed - .05, 3), t1=round(T5_tCog, 3), tam=260,
         giro=-4, titulo="Medallón secreto · izquierda"),
    dict(tipo="marcador", ancla="arbol_hieratico", t0=round(T5_tArb - .05, 3), t1=round(T5_g1, 3), titulo="Árbol Hierático",
         icono="haligtree", icono_alto=78, lado="arriba", largo=55),
    dict(tipo="pegatina", slug="miquella", xy=(1450, 380), t0=round(T5_tMiq - .05, 3), t1=round(T5_g1 - .3, 3), tam=230,
         giro=3, titulo="Miquella"),
], estrella="«enterrado» → el ícono ORIGINAL del Castillo de Sól se despliega del papel como recortable de libro y un "
            "ventisquero lo entierra hasta las murallas → principios 1 y 2",
   desenfoque=[[T5_g0, 7], [T5_tCa2 - .9, 7], [T5_tEnt, 9], [T5_tEcl + .3, 9], [T5_tSub - .2, 7], [T5_g1, 7]],
   anclas=anclas(castillo=(T5_CAS[0], T5_CAS[1], 1.2), sacroniveo=(.555, .215, .4),
                 arbol_hieratico=(L["arbol_hieratico"][0], L["arbol_hieratico"][1], .6)))


# ======================================================================= T6_aldea · N.º 1 · La Aldea de los albináuricos
# Dirigida el 4-dic-2026 (disenar-tomas-3d). 819,1-854,0 s: dos tramos de 3D (12,5 s y 19,4 s) con el clip real de las
# vasijas en medio (VENTANA = scene-098). Papel del continente → «Aldea»: losa de la cresta del pueblo con glow → «Liurnia /
# bajo los acantilados de la meseta del Altar»: DIORAMA liurnia_sur (la meseta se levanta arriba a la izquierda del pueblo;
# el giro se para en 46 con la idea nueva, «Al suroeste de Liurnia», y arranca una ÓRBITA INVERTIDA 46 → 19, −27° que
# desacelera en 3,5 s: contraria a la de T5 (+36°, va justo antes) y con otra amplitud, otro ritmo y otra llegada que la de
# T3 (−33° lenta en 13 s, acaba en −11); la cámara baja a 36° y deja el pueblo abajo a la derecha, al pie del acantilado)
# → vuelve al papel y ★ el DIBUJO del pueblo se raja y salta en pedazos
# («hecho pedazos») → clip de vasijas → ★ vasijas en el escombro, una tiembla («encuentren») → centro del pueblo: Asesino de
# augurios (pegatina) → huellas de los perseguidores → sello rojo de la «sentencia» de los caballeros de Cuclillo → ★ las
# grietas se vuelven sangre («sangre profanada»). HUD: el cuarto de arriba a la derecha (x .52-.97 · y .03-.50) queda LIBRE
# de 841 a 853 s para la ficha de la vasija de efectos.py. Sin ruta ni marcador de Raya Lucaria: ninguna fuente dice de
# dónde salen los Cuclillos que persiguen a los albináuricos. Termina al empezar «Si hablas con una de esas vasijas» (+M).
def _t6_aldea():
    g0, g1 = F("p1_0") - M, F("p1_3") + M
    L6 = lambda t: round(t - g0, 3)       # claves propias de las capas nuevas: toma() solo pasa a local las que conoce
    t_uno, t_aldea = W("p1_0", "uno"), W("p1_0", "aldea")
    t_liur, t_bajo, t_mes, t_un = W("p1_1", "liurnia"), W("p1_1", "bajo"), W("p1_1", "meseta"), W("p1_1", "un")
    t_hecho, t_ped, t_ped1 = W("p1_1", "hecho"), W("p1_1", "pedazos"), WE("p1_1", "pedazos")
    t_los, t_albin, t_para = W("p1_1", "los", 1), W("p1_1", "albin"), W("p1_1", "para")
    t_no, t_encu, t_centro, t_ases = W("p1_1", "no"), W("p1_1", "encuentren"), W("p1_1", "centro"), W("p1_1", "asesino")
    t_pers, t_antes, t_la, t_vasija = W("p1_2", "perseguian"), W("p1_2", "antes"), W("p1_2", "la"), W("p1_2", "vasija")
    t_sent, t_cucl, t_sang, t_prof1 = W("p1_2", "sentencia"), W("p1_2", "cuclillo"), W("p1_2", "sangre"), WE("p1_2", "profanada")
    VA, VB = round(t_albin + .16, 3), round(t_para, 3)     # ventana: el clip real de las vasijas (scene-098, 831,3-834,6)
    t_baja = round(t_liur - .86, 3)                        # la losa se hunde antes de que suba el diorama
    t_dio = round(t_baja + 1.2, 3)                         # = op 0 de la losa: entra el diorama (con relieve 0 = el papel)

    ALDEA, MESETA, CENTRO = (0.2490, 0.6645), (0.2050, 0.6480), (0.2495, 0.6648)     # lugares.json + dibujo del pueblo
    VAS = [(0.2440, 0.6637), (0.2535, 0.6625), (0.2507, 0.6680), (0.2470, 0.6678)]    # dentro de la rotura
    HUELLAS = [(0.2290, 0.6578), (0.2318, 0.6592), (0.2340, 0.6603), (0.2360, 0.6613)]  # llegan hasta el borde roto
    # cresta del pueblo = contorno del diorama ∩ caja (0,226 0,645 0,281 0,6795): ningún pergamino de región dentro
    CRESTA = [[0.226, 0.6679], [0.2287, 0.6668], [0.2311, 0.6685], [0.2343, 0.6673], [0.238, 0.6711], [0.239, 0.6748],
              [0.2398, 0.6713], [0.2445, 0.6708], [0.2492, 0.6722], [0.2513, 0.6742], [0.2528, 0.6719], [0.2563, 0.6729],
              [0.2593, 0.6725], [0.2628, 0.6753], [0.2727, 0.6789], [0.2764, 0.6779], [0.2778, 0.6754], [0.2803, 0.6756],
              [0.2798, 0.6795], [0.281, 0.6795], [0.281, 0.6684], [0.2763, 0.6648], [0.2741, 0.6642], [0.2724, 0.6619],
              [0.2694, 0.6608], [0.2652, 0.6608], [0.2619, 0.6574], [0.2576, 0.6578], [0.2539, 0.6563], [0.2529, 0.6547],
              [0.2492, 0.6527], [0.2429, 0.6529], [0.2418, 0.6515], [0.2357, 0.6498], [0.2329, 0.6476], [0.226, 0.6455]]
    xyz = lambda uv, y: [round((uv[0] - .5) * 100, 2), y, round((uv[1] - .5) * 100 * 9118 / 9644, 2)]

    REL = [[t_bajo, 0], [t_bajo + .51, .35], [t_mes - .35, .6], [t_mes + .5, 1], [t_un - .12, 1], [t_ped - .1, 0]]
    PIN = [[t_bajo, 0], [t_mes - .55, .25], [t_mes + .5, 1], [t_un - .12, 1], [t_hecho, 0]]
    OPD = [[t_dio - .05, 0], [t_dio, 1], [t_ped + .45, 1], [t_ped + .5, 0]]

    capas = [
        MAPA(),
        *LOSA(CRESTA, [(t_aldea, t_baja)]),
        DIORAMA("liurnia_sur", REL, PIN, OPD, alto=6, exagera=1.25, sueloSuave=True,   # 5-dic: 8.5×1.7 = torres con la textura estirada
                arboles=dict(n=160, tam=.45, coniferas=.3, semilla=12)),
        nova(t_uno, ALDEA, radio=2.2, intensidad=40),
        # ★ «hecho PEDAZOS»: el dibujo del pueblo se raja (t0) y salta en placas del propio papel (rompe); «sangre» = rojo
        dict(tipo="pedazos_aldea_er", u=CENTRO[0], v=CENTRO[1], radio=1.3, ancho=.55, giro=18, anillos=3, sectores=7,
             t0=t_hecho, rompe=L6(t_ped), sangre=L6(t_sang), grosor=.22, salto=.75, anchoGrieta=.16, colorGrieta="#ff7a2a",
             colorSangre="#c0101c", canto="#3a2a1c", hueco="#0d0806", semilla=29, estrella=True),
        polvo(t_ped, .5, u=CENTRO[0], v=CENTRO[1], radio=.012, n=26, trozos=14, tamTrozo=.09, colorTierra="#3a2a1c",
              color="#b8a37a", tam=1.1, vel=.9, sube=.8, vida=1.4, semilla=61),
        dict(tipo="luz", xyz=xyz(CENTRO, 2.5), color="#ff8a3a", dist=14, decae=1.4,
             intensidad=[[t_ped - .01, 0], [t_ped + .07, 150], [t_ped + 1.1, 20], [t_ped + 1.8, 0]]),
        # ★ «para que no los ENCUENTREN»: vasijas que asoman del escombro (justo antes del clip de las de verdad); una tiembla
        dict(tipo="vasijas_aldea_er", pos=[list(p) for p in VAS], t0=t_los, paso=.07, alto=.42, dy=.03,
             tiembla=[[L6(t_encu), 1], [L6(t_ases - 1.0), 3]], semilla=41, color="#8e7d66", faja="#4a3b2c", estrella=True),
        nova(t_no, VAS[1], radio=.55, color="#f3e6c8", intensidad=12, dy=.25),
        nova(t_centro, CENTRO, radio=1.1, color=ROJO, intensidad=40, dy=.2),
        dict(tipo="huellas", ruta=[list(p) for p in HUELLAS], t0=t_pers, dur=1.4, paso=.42, tam=.32, lado=.12, color="#4a120c",
             dy=.04, fresca=.4),
        nova(t_vasija, VAS[0], radio=.7, intensidad=18, dy=.25),
        dict(tipo="sello", u=CENTRO[0], v=CENTRO[1], radio=1.5, color="#ff5040", t0=t_sent, dur=1.0, gira=3, dy=.17, semilla=7),
        nova(t_sang, CENTRO, radio=2.0, color=ROJO, intensidad=60, dy=.2),
        dict(tipo="luz", xyz=xyz(CENTRO, 2.5), color="#ff3020", dist=14, decae=1.4,
             intensidad=[[t_sang - .01, 0], [t_sang + .08, 110], [t_sang + 1.2, 0]]),
    ]
    cam_ = [cam(g0, .2385, .6605, 29, 57, 18), cam(t_aldea, .2425, .6625, 21, 55, 24), cam(t_dio, .2410, .6615, 17.5, 53, 46),
            # órbita INVERTIDA del diorama (gramática: sentidos alternos entre dioramas seguidos): 46 → 31 → 22 → 19, −27° que
            # desacelera (10 → 8,5 → 3 °/s); la meseta se queda arriba a la izquierda, hacia (700-755, 305-340), y el pueblo
            # abajo a la derecha, hacia (1045-1095, 700-767): se lee el «bajo» (proyectado con la fórmula de camaraEn)
            dict(cam(t_mes - .55, .2372, .6605, 16.2, 44, 31), sobre=.6),
            dict(cam(t_mes + .5, .2354, .6606, 15.6, 37, 22), sobre=1.0),
            dict(cam(t_un - .12, .2348, .6606, 15.1, 36, 19), sobre=1.0),
            # vuelta: picado a 66° y deshace parte del giro (19 → 27 → 35); bajo el clip llega a 40, igual que antes
            cam(t_ped, .2495, .6648, 8.5, 66, 27), cam(t_ped1, .2495, .6648, 7.6, 58, 31), cam(VA, .2500, .6646, 7.2, 55, 35),
            cam(VB, .2588, .6510, 7.4, 51, 40), cam(t_ases, .2599, .6526, 7.0, 53, 33), cam(t_la - .26, .2626, .6533, 7.5, 55, 26),
            cam(t_sent, .2636, .6549, 7.8, 57, 20), cam(t_sang, .2638, .6561, 7.6, 56, 16), cam(g1, .2668, .6566, 8.8, 58, 12)]
    for q in cam_:
        q.setdefault("sobre", 0)          # objetivo = suelo EXACTO de cada clave (sigue al diorama y a la losa)
    hud = [
        dict(tipo="zona", t=t_liur, texto="Liurnia, tierra encharcada"),
        dict(tipo="marcador", ancla="aldea", t0=t_aldea, t1=t_liur + .43, titulo="Aldea de los albináuricos",
             icono="albinauric_village", color=ORO),
        dict(tipo="marcador", ancla="meseta", t0=t_mes, t1=t_un, titulo="Meseta del Altar", color=ORO),
        dict(tipo="pegatina", slug="asesino_augurios", ancla="centro", t0=t_ases, t1=t_antes + .1, tam=250, giro=-3,
             titulo="Asesino de augurios"),
        dict(tipo="marcador", ancla="centro", t0=t_cucl, t1=t_prof1 + .1, titulo="La sentencia",
             sub="de los caballeros de Cuclillo", color=ROJO, lado="arriba"),
    ]
    toma("T6_aldea", g0, g1, capas, cam_, hud=hud, sol=[-35, 72, 34], focoRango=.2,
         desenfoque=[[g0, 6], [t_mes - .55, 9], [t_un - .12, 9], [t_ped, 5], [VA, 6], [g1, 6]],
         anclas=anclas(aldea=(*ALDEA, .6), meseta=(*MESETA, .6), centro=(*CENTRO, .6)),
         estrella=["«pedazos» → el dibujo del pueblo en el papel se raja con brasa y salta en placas que caen ladeadas sobre "
                   "un hueco encendido → principio 2",
                   "«encuentren» → vasijas de barro asoman del escombro del pueblo y una tiembla: hay alguien dentro → principio 1",
                   "«sangre» → las grietas del pueblo roto se vuelven rojo sangre y laten → principio 6"])
    VENTANAS["T6_aldea"] = [[VA, VB, "scene-098"]]


_t6_aldea()


# ======================================================================= T7 · la DIRECCIÓN de Gideon (p1d_3 · 1000,95-1025,63 s)
# Voz (p1d_3): «Y Gideon, tan tranquilo, TE DA LA DIRECCIÓN EXACTA de la OTRA MITAD. Si tienes la IZQUIERDA: BUSCA el PUEBLO
# de los ALBINÁURICOS, al SUROESTE de LIURNIA, bajo los ACANTILADOS del ALTAR; algunos VIEJOS del pueblo ESCONDIERON AHÍ la
# otra mitad. Si tienes la DERECHA: busca a la MUJER albináurica, la que se ESCONDE en una CUEVA al OESTE de las RUINAS de
# LASKYAR.» Antes: el clip real de Gideon en la Mesa Redonda (scene-117) cubre «Y Gideon, tan tranquilo»; la toma entra en
# «te da» y sale tras «Laskyar» (en el «Adrián…» de p1d_4 vuelve el clip de la pelea, scene-120, bajo la tarjeta de Adrián).
# Justo antes van el MG mesa_peones (tablero con peones, 969-985) y la emboscada de Ensha en clip: aquí NO hay tablero, ni
# peones, ni carta: la dirección se cuenta con la interfaz del propio juego.
# Modo: PAPEL = mapa ORIGINAL de las Tierras Intermedias (Liurnia sur) inclinado, cerca y con desenfoque; sin diorama (el
# diorama de esta misma zona es T6_aldea) y sin 3D grande. UNA losa: la meseta del Altar del claro de luna (contorno REAL
# sacado con cv2 del mapa, `_dirigir/T7_direccion/altarD.json`: la meseta que cierra la aldea por el oeste; sin letras).
# Puntos (mapas/lugares.json, medidos sobre mundo.jpg): aldea .248 .663 (el edificio dibujado en la loma bajo la meseta),
# Laskyar .265 .648 (el centro del cúmulo de ruinas del lago), Latenna .240 .645 (⚠ solo «al oeste de Laskyar» = ZONA:
# anillo ancho y marcador sin ícono, no alfiler). Gideon dice «cueva» (sus palabras en el juego, wiki: «She hides in a
# cave to the west of the Laskyar Ruins»); su sitio real es la Cabaña del lobo aletargado, y eso es lo que pone el rótulo.
# Mitades (wiki, raw/en_Haligtree_Secret_Medallion_(Left/Right).txt): IZQUIERDA = la del Castillo de Sól · DERECHA = la de
# Albus (la aldea). Con la izquierda te manda a la aldea (ahí está la derecha); con la derecha, a Latenna.
# CÁMARA (v3, 4-dic, tras el crítico, R51): T6_aldea mira esta misma aldea y la meseta desde el SUR (giro +18 → +82) y T1
# abre sobre la aldea desde el sur (giro −16). T7 se planta al OESTE, ENCIMA del Altar, y mira al ESTE, hacia el lago:
# giro −74 → −134 (siempre hacia el norte, sin volver atrás). Así la guía de gracia nace lejos, sobre el agua, y BAJA
# HACIA LA CÁMARA hasta la aldea, que queda al pie de los acantilados que pisa el espectador; en «acantilados» la cámara
# retrocede y baja (dist 18, incl 48) para que la meseta suba DELANTE, en primer término, con la aldea a sus pies y el
# medallón todavía arriba; en «escondieron ahí» empuja hasta la aldea; bajo la ventana del clip (scene-119) gira a OESNOROESTE
# (−122 → −134) para que «al oeste de Laskyar» se lea como una flecha que cruza el cuadro hacia la derecha y abajo, y no
# hacia el fondo. Sol al NE (arriba a la izquierda del cuadro, como en la referencia): la sombra de la losa cae hacia el
# espectador y no tapa la aldea.
# Dirección por frase (cámara al OESTE, sobre el Altar, mirando al ESTE: la aldea abajo a la derecha, Latenna abajo al
# centro, Laskyar al fondo en el lago y el medallón arriba, sobre el agua):
# «te da la dirección exacta» → el lago de Liurnia sur visto desde el Altar, con la aldea, Laskyar y Latenna; Gideon arriba ·
# «otra mitad» → ★ el MEDALLÓN SECRETO (las dos mitades REALES del juego) sube del lago y flota con su halo como un objeto
# por recoger; en «mitad» las dos mitades se separan · «izquierda» → la mitad derecha se deshace en ★ RAYOS DE GUÍA DE GRACIA
# (los hilos dorados que en Elden Ring salen de la gracia y señalan adónde ir) y queda sola la izquierda («Mitad izquierda ·
# la del Castillo de Sól») · «busca el pueblo» → los rayos bajan en arco hasta la aldea y abren un anillo de luz en el
# suelo · «albináuricos» → el ícono ORIGINAL del mapa y su nombre · «Liurnia» → el rótulo de región · «acantilados» → la
# meseta del Altar sube en losa con glow, la aldea queda a sus pies · «viejos» → Albus · «escondieron ahí» → la mitad
# derecha se rehace sobre la aldea y SE HUNDE en el papel (★ el verbo le pasa al mapa), polvo y un latido en «ahí» ·
# «derecha» → en el medallón que flota se apaga la izquierda y se enciende la derecha («Mitad derecha · la de Albus») ·
# «busca a la mujer albináurica» → VENTANA: el clip real de Latenna con Lobo (scene-119) · «la que se esconde» → vuelve el
# mapa: los rayos salen ahora hacia el oeste de Laskyar y entra la cara de Latenna a la derecha, junto a su zona ·
# «cueva» → el anillo de su zona y su rótulo (abajo, para no pisar el de Laskyar) · «oeste» → flecha de Laskyar al
# escondite, que cruza el cuadro hacia abajo a la derecha · «ruinas de Laskyar» → el ícono de ruinas y su nombre · en
# «Laskyar» el medallón se hunde en el lago y queda el mapa original con los dos sitios marcados.
T7_ALDEA, T7_LAT, T7_LASK = L["aldea_albinauricos"], L["cueva_latenna"], L["ruinas_laskyar"]   # .248 .663 · .24 .645 · .265 .648
T7_MED = [0.268, 0.628]          # donde flota el medallón: el lago al NE de las ruinas de Laskyar (sin letras), apartado de
#                                  su ícono para que la cámara final (oesnoroeste) no lo monte encima de las ruinas
T7_DYM = 2.1                     # altura del centro del medallón sobre el papel
T7_ALTAR = [[0.1419, 0.6267], [0.1446, 0.632], [0.145, 0.6468], [0.1446, 0.6515], [0.1419, 0.6541], [0.1419, 0.6588],
            [0.1397, 0.659], [0.139, 0.664], [0.1436, 0.6675], [0.1448, 0.6673], [0.1449, 0.664], [0.1519, 0.6618],
            [0.1536, 0.6574], [0.166, 0.6574], [0.1717, 0.6646], [0.1745, 0.6649], [0.1755, 0.6696], [0.1849, 0.6719],
            [0.1988, 0.6717], [0.2, 0.6669], [0.2058, 0.6669], [0.2065, 0.6644], [0.2093, 0.6644], [0.218, 0.6582],
            [0.219, 0.6529], [0.2168, 0.6479], [0.2163, 0.6323], [0.2122, 0.6293], [0.2005, 0.6272], [0.1592, 0.6281],
            [0.1591, 0.6259], [0.1544, 0.6219], [0.1444, 0.6229], [0.1443, 0.6258]]   # meseta del Altar (cv2, mundo.jpg)
t7Te, t7Di, t7Ot, t7Mi = W("p1d_3", "te"), W("p1d_3", "direccion"), W("p1d_3", "otra"), W("p1d_3", "mitad")
t7Iz, t7Al, t7Su = W("p1d_3", "izquierda"), W("p1d_3", "albinauricos"), W("p1d_3", "suroeste")
t7Li, t7Ac, t7Alt = W("p1d_3", "liurnia"), W("p1d_3", "acantilados"), W("p1d_3", "altar")
t7Vi, t7Es, t7Ah = W("p1d_3", "viejos"), W("p1d_3", "escondieron"), W("p1d_3", "ahi")
t7Si2, t7De, t7Bu2 = W("p1d_3", "si", 1), W("p1d_3", "derecha"), W("p1d_3", "busca", 1)
t7Qu, t7Cu, t7Oe = W("p1d_3", "que"), W("p1d_3", "cueva"), W("p1d_3", "oeste")
t7Ru, t7La = W("p1d_3", "ruinas"), W("p1d_3", "laskyar")
t7g0, t7g1 = round(t7Te - M, 3), round(E("p1d_3") + .45 + M, 3)       # 1000,95 → 1025,63
t7Va, t7Vb = round(t7Bu2 + .26, 3), 1020.45      # VENTANA «a la mujer albináurica» = clip de Latenna y Lobo (scene-119 acaba en 1020,53)
t7Ba = round(t7Ah + .4, 3)                        # fin de la rama izquierda: se recogen rótulos y losa (tras «ahí»)


def _l7(k):
    """claves [[t global, v]] → tiempo LOCAL de la toma (toma() no convierte izq/der/sep)."""
    return [[round(a - t7g0, 3), b] for a, b in k]


t7capas = [
    MAPA(),
    # «bajo los acantilados del Altar»: la meseta del Altar del claro de luna sube con glow; la aldea queda a sus pies
    *LOSA(T7_ALTAR, [(t7Ac - .15, t7Ba)], elev=.8, grosor=.45),
    # ★ «otra mitad» → el medallón secreto REAL sube del lago y flota; «mitad»: se separa en sus dos mitades;
    # «izquierda»: la derecha se deshace en los rayos de guía; «derecha»: cambia de mitad en su sitio; al final se hunde
    dict(tipo="medallon_er7", estrella=True, u=T7_MED[0], v=T7_MED[1], alto=2.0, junta=150,
         imagen=f"{R}/pegatinas/medallon_izq.png", imagen2=f"{R}/pegatinas/medallon_der.png",
         t0=round(t7Ot - .1, 3), t1=t7g1,
         dy=[[t7Ot - .1, .2], [t7Ot + .75, T7_DYM], [t7La, T7_DYM], [t7La + .65, -1.8]],
         sep=_l7([[t7Mi - .05, 0], [t7Mi + .55, .3]]),
         izq=_l7([[t7Si2 + .1, 1], [t7Si2 + .6, 0]]),
         der=_l7([[t7Iz, 1], [t7Iz + .55, 0], [t7De - .4, 0], [t7De + .05, 1]]),
         destellos=[round(t7Iz - t7g0, 3), round(t7De - t7g0, 3)],
         op=[[t7La + .3, 1], [t7La + .7, 0]], color=ORO_VIVO, sombra=.42, vaiven=.05, ancla="medallon", anclaAbajo=True),
    # ★ «busca el pueblo» → rayos de GUÍA DE GRACIA del medallón a la aldea; anillo de luz en el suelo donde se posan
    dict(tipo="guia_gracia_er7", estrella=True, de=T7_MED, dyDe=T7_DYM, a=T7_ALDEA, dyA=.2, t0=round(t7Iz + .05, 3),
         t1=round(t7Su, 3), cada=.28, vuelo=1.4, n=16, tam=.4, arco=1.5, onda=.28, abre=.55, estela=.32, radio=.85,
         color=ORO_VIVO, op=[[t7Ba, 1], [t7Ba + .7, .35]], semilla=71),
    # «escondieron ahí» → la mitad derecha se rehace sobre la aldea y se hunde en el papel; polvo; latido en «ahí»
    dict(tipo="medallon_er7", u=T7_ALDEA[0], v=T7_ALDEA[1], alto=1.4, junta=150,
         imagen=f"{R}/pegatinas/medallon_izq.png", imagen2=f"{R}/pegatinas/medallon_der.png",
         t0=round(t7Es - .2, 3), t1=round(t7Ah + .5, 3), izq=0, der=1, sep=0,
         dy=[[t7Es - .2, 1.5], [t7Es + .15, 1.5], [t7Ah + .05, -1.3]], color=ORO_VIVO, sombra=.4, vaiven=0),
    polvo(t7Es + .4, .9, u=T7_ALDEA[0], v=T7_ALDEA[1], radio=.007, n=30, trozos=0, tam=.55, vel=.5, sube=.45, color="#b8a37a",
          semilla=17),
    nova(t7Ah, T7_ALDEA, radio=1.5, color=ORO_VIVO, intensidad=24),
    luz_flash(t7De, T7_MED, color=ORO_VIVO, pico=160, y=T7_DYM + .8),
    # «la que se esconde en una cueva» → los rayos salen ahora hacia el oeste de Laskyar: la ZONA de Latenna (anillo ancho)
    dict(tipo="guia_gracia_er7", de=T7_MED, dyDe=T7_DYM, a=T7_LAT, dyA=.2, t0=round(t7Vb + .1, 3), t1=round(t7Oe, 3),
         cada=.28, vuelo=1.25, n=16, tam=.4, arco=1.3, onda=.3, abre=.5, estela=.32, radio=1.0, color=ORO_VIVO,
         op=[[t7La + 1.0, 1], [t7g1, .6]], semilla=29, ancla="latenna_luz"),
    # «al oeste de las ruinas de Laskyar» → flecha de Laskyar al escondite
    flecha(T7_LASK, [T7_LAT[0] + .006, T7_LAT[1]], t7Oe - .05, ORO, dur=.9, ancho=.75, arco=1.0, curva=.12),
]
t7cam = [cam(t7g0, .254, .650, 15.0, 52, -74),          # desde el OESTE, sobre el Altar: el lago al fondo, la aldea abajo a la der.
         cam(t7Ot, .259, .645, 13.5, 53, -77),          # empuja hacia el agua: el medallón sube arriba, sobre el lago
         cam(t7Iz, .258, .648, 14.0, 53, -79),          # medallón arriba, aldea abajo: los rayos van a bajar hacia la cámara
         cam(t7Al, .258, .650, 15.0, 54, -81),          # sigue a los rayos hasta la aldea
         cam(t7Li, .256, .652, 15.5, 53, -82),          # casi quieta mientras se leen el ícono y «Liurnia»
         cam(t7Alt, .230, .650, 18.0, 48, -84),         # retrocede y baja: la meseta sube DELANTE y la aldea queda a sus pies
         cam(t7Vi, .232, .652, 17.2, 49, -86),          # meseta abajo, aldea al centro, medallón arriba
         cam(t7Ah, .248, .654, 12.8, 54, -90),          # empuja hasta la aldea: la mitad se hunde en el papel
         cam(t7De, .257, .643, 13.0, 55, -96),          # vuelve al medallón: cambia de mitad
         cam(t7Va, .256, .644, 12.8, 55, -97),          # quieta al entrar la ventana (clip de Latenna)
         cam(t7Vb, .249, .645, 12.5, 55, -122),         # (bajo la ventana) gira a oesnoroeste: Laskyar y su oeste cruzan el cuadro
         cam(t7Oe, .249, .646, 12.0, 55, -128),         # el escondite de Latenna y Laskyar
         cam(t7g1, .252, .648, 15.5, 60, -134)]         # se aparta: el mapa original con los dos sitios marcados
t7hud = [
    dict(tipo="pegatina", slug="gideon_cara", xy=(1585, 330), t0=t7Di - .1, t1=t7Iz - .15, tam=240, giro=3, titulo="Gideon"),
    dict(tipo="marcador", ancla="medallon", t0=t7Mi + .1, t1=t7Iz - .1, titulo="Medallón secreto",
         sub="del Árbol Hierático · en dos mitades", lado="abajo", largo=60),
    dict(tipo="marcador", ancla="medallon", t0=t7Iz + .05, t1=t7Su - .2, titulo="Mitad izquierda",
         sub="la del Castillo de Sól", lado="abajo", largo=60),
    dict(tipo="marcador", ancla="aldea", t0=t7Al - .05, t1=t7Ba, titulo="Aldea de los albináuricos",
         sub="al suroeste de Liurnia", icono="albinauric_village", icono_alto=74, lado="abajo", largo=60),
    dict(tipo="zona", t=t7Li - .1, texto="Liurnia, tierra encharcada"),
    dict(tipo="marcador", ancla="altar", t0=t7Alt - .05, t1=t7Es - .3, titulo="Altar del claro de luna",
         sub="los acantilados sobre la aldea", lado="abajo", largo=60),
    dict(tipo="pegatina", slug="albus", xy=(1560, 740), t0=t7Vi - .1, t1=t7Ba, tam=200, giro=-3, titulo="Albus"),
    dict(tipo="marcador", ancla="medallon", t0=t7De + .02, t1=t7Cu - .2, titulo="Mitad derecha",
         sub="la de Albus", lado="abajo", largo=60),
    dict(tipo="pegatina", slug="latenna", xy=(1480, 640), t0=t7Qu - .1, t1=t7g1, tam=200, giro=3, titulo="Latenna"),
    dict(tipo="marcador", ancla="latenna_luz", t0=t7Cu - .05, t1=t7g1, titulo="Cabaña del lobo aletargado",
         sub="su escondite, al oeste de Laskyar", lado="abajo", largo=60),
    dict(tipo="marcador", ancla="laskyar", t0=t7Ru - .05, t1=t7g1, titulo="Ruinas de Laskyar", sub="en el lago",
         icono="ruins", icono_alto=70, lado="abajo", largo=45),
]
t7hud = [{k: round(v, 3) if isinstance(v, float) else v for k, v in h.items()} for h in t7hud]
toma("T7_direccion", t7g0, t7g1, t7capas, t7cam, hud=t7hud, sol=[34, 72, -38],
     desenfoque=[[t7g0, 7], [t7Ac, 7.5], [t7Ah, 8], [t7De, 7.5], [t7g1, 7]], focoRango=.2,
     estrella=["«la dirección exacta… busca» → los rayos de GUÍA DE GRACIA de Elden Ring (los hilos dorados que señalan "
               "adónde ir) salen del medallón y bajan en arco hasta la aldea y hasta el escondite de Latenna, donde abren "
               "un anillo de luz → principio 4 (la interfaz del juego es la prueba)",
               "«la otra mitad» → el medallón secreto REAL flota sobre el lago partido en sus dos mitades; con «izquierda» "
               "queda una, con «derecha» cambia por la otra en su sitio → principio 1 (el sustantivo concreto se vuelve "
               "objeto)",
               "«escondieron ahí» → la mitad derecha se rehace sobre la aldea y se hunde en el papel → principio 2 (el verbo "
               "le pasa al mapa)"],
     anclas=anclas(aldea=[*T7_ALDEA, .35], altar=[0.200, 0.655, .35], laskyar=[*T7_LASK, .35]))
VENTANAS["T7_direccion"] = [[t7Va, t7Vb, "scene-119"]]


# ======================================================================= T8 · EL MAPA ES UN EXPEDIENTE: alfileres, hilo rojo y lacre
# Voz (cierre_0 + cierre_1): «Esa es la lista. Una capilla donde despiertas junto al cadáver de tu doncella. Una aldea de molinos
# con trajes manchados de sangre. Una ciudad enterrada bajo un cielo falso. Un castillo que rezaba por un eclipse. Y un pueblo que
# te mandaron a terminar. Cinco lugares. Y si los marcas en el mapa, verás que no están escondidos. Están en el camino. Pasaste
# por todos. El mapa de Elden Ring no es un paisaje. Es un expediente.»  VENTANA F(cierre_0) − .45 → E(cierre_1) + .8 (≈ 35 s).
# Dirección (4-dic, disenar-tomas-3d): NO es el mapa entero con cinco puntos (esa composición es de T1). Es una recapitulación
# LUGAR POR LUGAR a ras de papel: cinco planos cercanos, cada uno con su giro, unidos por barridos que suben y bajan; en cada
# lugar CAE un alfiler de latón que se clava en el punto MEDIDO de `lugares.json`, con su ícono original y su nombre (rótulo
# debajo: el ícono queda en el pie del alfiler, donde está en el mapa). Dos VENTANAS de clip real (U13; antes vienen ≈ 12 s del
# MG mesa_peones sin clip) tapan los dos saltos largos de cámara (Necrolimbo → Altus y Cimas → Liurnia):
#   · «despiertas junto al cadáver de tu doncella» → scene-018 desde 2,9 s (el cadáver de la doncella junto al jugador; el beat
#     de debajo, scene-131, es la aldea en llamas y no coincide: va como FX `video` en efectos.py, después de TOMAS);
#   · «Y un pueblo que te mandaron a terminar» → scene-131 desde 1,2 s (la Aldea de los albináuricos ardiendo; el beat de debajo,
#     scene-133, no coincide: FX `video`). Máximo sin clip: 1104,3 → 1119,6 = 15,3 s; 1122,2 → 1131,4 = 9,2 s; 1133,7 → 1151,3
#     = 17,6 s (la toma sigue la tarjeta de Edmas, cierre_2).
# Luego el plano medio del sur (Capilla, Nokron, aldea; ninguna esquina sale del papel) y, con «Están en el camino», el ★: un
# HILO ROJO de expediente se tiende de alfiler en alfiler en el ORDEN DE LA PARTIDA (Necrolimbo → Liurnia → Nokron, tras Radahn →
# Altus → Cimas de los Gigantes) y la cámara lo sigue hacia el norte hasta Dominula y Sól. Con «no es un paisaje» la cámara se
# aleja y el papel resulta estar en la MESA del cartógrafo (§4.0: mesa al cerrar): se ondula, se queman los bordes, aparece la
# utilería (procedural: nada de modelos de otro juego) y con «Es un expediente» un sello de latón aplasta el lacre rojo en la
# Capilla, donde empieza el hilo (el video también acaba en la capilla: «tu doncella sigue ahí»). Rótulo de mg_er EXPEDIENTE.
# Capas propias (atlas.js, sufijo T8): alfiler_t8, mancha_t8, cielo_t8, faro_t8, hilo_rojo_t8, lacre_t8.
# Encuadres medidos con un proyector (fov 35, 16:9) y la curva de cámara de atlas.js: fuera de las ventanas, ninguna esquina sale
# del papel hasta la revelación de la mesa (_dirigir/T8_expediente/py/camT8.py).
def _t8():
    g0, g1 = round(F("cierre_0") - .45, 3), round(E("cierre_1") + .8, 3)
    Lc = lambda t: round(t - g0, 3)          # a LOCAL a mano: toma() no convierte papel, vineta, quema, hunde, late ni tenso
    CAP, DOM, NOK, SOL, ALD = (L[k] for k in ("capilla", "dominula", "ruinas_neblinoso", "castillo_sol", "aldea_albinauricos"))
    # palabras (globales)
    tCap, tDesp, tAld = W("cierre_0", "capilla"), W("cierre_0", "despiertas"), W("cierre_0", "aldea")
    tMan, tCiu, tEnt = W("cierre_0", "manchados"), W("cierre_0", "ciudad"), W("cierre_0", "enterrada")
    tCie, tCas, tEcl, tTer = W("cierre_0", "cielo"), W("cierre_0", "castillo"), WE("cierre_0", "eclipse"), W("cierre_0", "terminar")
    tCin, tMar, tEsc = W("cierre_1", "cinco"), W("cierre_1", "marcas"), W("cierre_1", "escondidos")
    tEst, tTod = W("cierre_1", "estan", 1), W("cierre_1", "todos")          # «Están en el camino» (el 2.º «están»)
    tMap2, tEld, tPai, tExp = W("cierre_1", "mapa", 1), W("cierre_1", "elden"), W("cierre_1", "paisaje"), W("cierre_1", "expediente")
    tSan, tFal = WE("cierre_0", "sangre"), WE("cierre_0", "falso")
    # ventanas de clip real (la toma se aparta en [a, b]; fuera, fundido .3)
    v1a, v1b = round(tDesp + .55, 3), round(tAld - .2, 3)                     # 1119,56 → 1122,21
    v2a, v2b = round(tEcl + .03, 3), round(tTer - .15, 3)                     # 1131,40 → 1133,72
    # los alfileres se clavan (impacto) con la palabra; el de Sól, cuando la cámara llega
    i1, i2, i3, i4, i5 = tCap + .05, tAld + .08, tCiu + .12, tCas + .32, tTer + .02
    # el hilo, en el orden de la partida; llega a cada alfiler a velocidad constante (= capaHiloRojoT8)
    Dz = 100 * 9118 / 9644
    ORDEN = [CAP, ALD, NOK, DOM, SOL]
    largos = [math.hypot((b[0] - a[0]) * 100, (b[1] - a[1]) * Dz) for a, b in zip(ORDEN, ORDEN[1:])]
    hT0, hDur = round(tEst + .04, 3), round(tTod + .34 - (tEst + .04), 3)     # 1141,30 → 1144,30 (Sól en «todos»)
    llega = [hT0 + hDur * sum(largos[:i]) / sum(largos) for i in range(len(ORDEN))]
    HUNDE = .5                                                               # parte de la aguja que entra en Nokron
    capas = [
        MAPA(falda=False, quema=[[Lc(tMap2 - .45), 0], [Lc(tPai - .3), 1]]),   # papel limpio hasta la mesa; luego borde quemado
        dict(tipo="escritorio", semilla=5, papel=[[Lc(tMap2 - .45), 0], [Lc(tPai - .3), .6]],
             vineta=[[Lc(tMap2 - .45), 0], [Lc(tPai - .1), .5]],
             utileria=[dict(tipo="libro", u=-.11, v=.27, giro=18, alto=9), dict(tipo="libro", u=-.1, v=.47, giro=-12, alto=5),
                       dict(tipo="vela", u=-.12, v=.11, alto=11), dict(tipo="tintero", u=1.07, v=.55, alto=6),
                       dict(tipo="pluma", u=1.07, v=.55, alto=24, giro=-65), dict(tipo="copa", u=1.09, v=.31, alto=6.5)]),
        # 1 · Capilla de la Espera (gracia El primer paso)
        dict(tipo="alfiler_t8", u=CAP[0], v=CAP[1], t0=i1, inclina=6, rumbo=30, semilla=11, late=[Lc(tExp + .08)]),
        # 2 · Dominula: «manchados de sangre» → la mancha se extiende bajo el alfiler y se queda en el expediente
        dict(tipo="alfiler_t8", u=DOM[0], v=DOM[1], t0=i2, inclina=8, rumbo=200, semilla=12, late=[Lc(tTod + .02), Lc(tExp + .14)]),
        dict(tipo="mancha_t8", u=DOM[0] + .004, v=DOM[1] + .002, t0=tMan + .02, dur=.9, radio=2.3, semilla=23),
        # 3 · Nokron: «enterrada» → el alfiler se hunde; «bajo un cielo falso» → se cierra encima una cúpula de cielo estrellado
        dict(tipo="alfiler_t8", u=NOK[0], v=NOK[1], t0=i3, inclina=5, rumbo=110, semilla=13,
             hunde=dict(t=Lc(tEnt + .02), dur=.7, k=HUNDE), late=[Lc(tExp + .2)]),
        dict(tipo="cielo_t8", u=NOK[0], v=NOK[1], t0=tCie - .05, dur=1.0, radio=3.2, semilla=31, t1=tEst - .3, estrella=True),
        # 4 · Castillo de Sól
        dict(tipo="alfiler_t8", u=SOL[0], v=SOL[1], t0=i4, inclina=7, rumbo=320, semilla=14, late=[Lc(tTod + .1), Lc(tExp + .26)]),
        # 5 · Aldea de los albináuricos (cae al volver de la ventana, en «terminar»)
        dict(tipo="alfiler_t8", u=ALD[0], v=ALD[1], t0=i5, inclina=9, rumbo=250, semilla=15, late=[Lc(tExp + .32)]),
        # «no están escondidos» → de los cinco sube una columna de luz que se ve desde lejos
        dict(tipo="faro_t8", puntos=[CAP, DOM, NOK, SOL, ALD], t0=tEsc, cada=.12, dur=.5, alto=16, radio=.55, color=ORO_VIVO,
             t1=tEst - .1),
        # ★ «Están en el camino» → el hilo rojo de expediente, de alfiler en alfiler en el orden de la partida
        dict(tipo="hilo_rojo_t8", puntos=[[CAP[0], CAP[1], 2.35], [ALD[0], ALD[1], 2.35], [NOK[0], NOK[1], 2.35 - HUNDE * 2.6],
                                          [DOM[0], DOM[1], 2.35], [SOL[0], SOL[1], 2.35]],
             t0=hT0, dur=hDur, color="#b3261e", grosor=.11, comba=.035, tenso=[[Lc(tTod + .4), 0], [Lc(tPai + .1), 1]],
             estrella=True),
        # «Es un expediente» → la barra de lacre gotea sobre la Capilla y un sello de latón la aplasta (liso, sin emblema)
        dict(tipo="lacre_t8", u=CAP[0], v=CAP[1], t0=tEld - .3, gotas=[Lc(tPai - .7), Lc(tPai - .1), Lc(tPai + .45)],
             sella=Lc(tExp + .03), radio=2.6, color="#8e1b14", semilla=41, estrella=True),
    ]
    cam_ = [cam(g0, .392, .79, 31, 60, -26), cam(tCap + .18, .3836, .802, 23.5, 56, -16),
            cam(v1a, .3838, .8035, 22.5, 55, -13),                                   # → salto oculto por la ventana 1
            cam(v1b - .25, .379, .275, 21, 56, 14), cam(tMan + .8, .3792, .2765, 19.5, 55, 18),
            cam(tSan + .23, .44, .52, 54, 60, 6),        # barrido alto hacia el sur
            cam(tCiu + .06, .459, .781, 22, 56, -8), cam(tFal - .33, .4592, .783, 19.5, 54, -13),
            cam(tFal + .25, .55, .49, 58, 61, 8),                                   # barrido alto hacia el norte
            cam(tCas + .25, .63, .193, 22, 62, 28), cam(v2a, .6302, .1945, 20.5, 61, 31),   # → salto oculto por la ventana 2
            cam(v2b - .25, .248, .659, 21.5, 56, -30), cam(tCin - .14, .2485, .6605, 20.5, 55, -32),
            cam(tMar - .15, .35, .73, 30, 52, -26), cam(tEst - .21, .355, .732, 31, 53, -22),   # plano medio del sur
            cam(llega[2] + .35, .43, .55, 44, 54, -2),                                # sigue al hilo hacia el norte
            cam(llega[4], .51, .25, 32, 58, 20), cam(tMap2 - .4, .508, .252, 33, 58, 23),     # Dominula y Sól
            cam(tPai + .38, .47, .56, 126, 48, 8), cam(g1, .46, .6, 116, 49, 6)]    # la mesa del cartógrafo
    T8_ANCLAS = anclas(cap=[CAP[0], CAP[1], .25], dom=[DOM[0], DOM[1], .25], nok=[NOK[0], NOK[1], .25],
                       sol=[SOL[0], SOL[1], .25], ald=[ALD[0], ALD[1], .25])
    MK = dict(tipo="marcador", lado="abajo", color=ORO)
    hud = [  # cercanos: ícono original en el pie del alfiler + nombre y la atrocidad debajo
           dict(MK, ancla="cap", t0=i1 + .1, t1=v1a + .1, titulo="Capilla de la Espera", sub="el cadáver de tu doncella",
                icono="chapel_of_anticipation", largo=64),
           dict(MK, ancla="dom", t0=i2 + .12, t1=tMan + .98, titulo="Dominula, la aldea del molinar",
                sub="trajes manchados de sangre", icono="dominula_windmill_village", largo=64),
           dict(MK, ancla="nok", t0=i3 + .12, t1=tFal - .43, titulo="Nokron, la Ciudad Eterna", sub="enterrada bajo un cielo falso",
                icono="eternal_city", largo=64),
           dict(MK, ancla="sol", t0=i4 + .12, t1=v2a + .1, titulo="Castillo de Sól", sub="rezaba por un eclipse",
                icono="castle_sol", largo=64),
           dict(MK, ancla="ald", t0=i5 + .14, t1=tCin + .5, titulo="Aldea de los albináuricos", sub="te mandaron a terminarla",
                icono="albinauric_village", largo=64),
           # plano medio: con «si los marcas en el mapa» vuelven las marcas (cortas, sin subtítulo)
           dict(MK, ancla="cap", t0=tMar + .02, t1=llega[2] + .2, titulo="Capilla", icono="chapel_of_anticipation", icono_alto=50,
                largo=44),
           dict(MK, ancla="nok", t0=tMar + .2, t1=llega[2] + .2, titulo="Nokron", icono="eternal_city", icono_alto=50, largo=44),
           dict(MK, ancla="ald", t0=tMar + .38, t1=llega[2] + .2, titulo="Aldea albináurica", icono="albinauric_village",
                icono_alto=50, largo=44),
           # el hilo llega al norte: Dominula y Sól se marcan cuando se anudan
           dict(MK, ancla="dom", t0=llega[3] + .05, t1=tMap2 - .2, titulo="Dominula", icono="dominula_windmill_village",
                icono_alto=50, largo=44),
           dict(MK, ancla="sol", t0=llega[4] + .05, t1=tMap2 - .2, titulo="Castillo de Sól", icono="castle_sol", icono_alto=50,
                largo=44),
           # remate: el rótulo grande de mg_er, ABAJO (arriba están Sól y Dominula; el lacre queda por encima de la banda)
           dict(tipo="aviso", t0=tExp + .1, t1=g1, texto="EXPEDIENTE", sub="Cinco lugares que pisaste", xy=(960, 950))]
    toma("T8_expediente", g0, g1, capas, cam_, hud=hud, sol=[-45, 60, 35],
         desenfoque=[[g0, 7], [tCap + .18, 7.5], [tSan - .07, 7], [tSan + .23, 5], [tCiu + .06, 7.5], [tFal - .33, 7], [tFal + .25, 5],
                     [tCas + .25, 7.5], [tCin - .14, 7.5], [tMar - .15, 6], [llega[2] + .35, 5.5], [llega[4], 6], [tPai + .38, 6],
                     [g1, 6.5]],
         focoRango=.24, anclas=T8_ANCLAS,
         estrella=["«Están en el camino» → un hilo rojo de expediente se tiende de alfiler en alfiler en el orden de la partida "
                   "(Necrolimbo → Liurnia → Nokron → Altus → Cimas) y la cámara lo sigue hacia el norte → principio 3",
                   "«Es un expediente» → la cámara se aleja, el papel está en la mesa del cartógrafo (se ondula, bordes quemados) y "
                   "un sello de latón aplasta lacre rojo en la Capilla, donde empieza el hilo → principio 8",
                   "«enterrada bajo un cielo falso» → el alfiler de Nokron se hunde en el papel y se cierra encima una cúpula de "
                   "cielo estrellado → principio 2",
                   "«manchados de sangre» → una mancha de sangre se extiende bajo el alfiler de Dominula y se queda → principio 2"])
    VENTANAS["T8_expediente"] = [[v1a, v1b, "scene-018"], [v2a, v2b, "scene-131"]]


_t8()


if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
    json.dump(HUD, open(os.path.join(AQUI, "tomas", "_hud.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(VENTANAS, open(os.path.join(AQUI, "tomas", "_ventanas.json"), "w", encoding="utf-8"), indent=1)
    EV = {"_tiempos": "global"}     # lo que mete el HUD = eventos 2D para el chequeo de huecos (chequeo.py, `_eventos2d.json`)
    for n, hs in HUD.items():
        EV[n] = sorted([[round(h.get("t0", h.get("t", 0)), 3),
                         f"{h['tipo']} {h.get('titulo') or h.get('texto') or h.get('nombre') or h.get('slug') or ''}"]
                        for h in hs if h["tipo"] in ("marcador", "pegatina", "aviso", "descripcion", "mensaje")])
    json.dump(EV, open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for n, (a, b) in LISTA.items():
        print(f"{n:24s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")
