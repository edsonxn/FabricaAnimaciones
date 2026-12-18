# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de «5 atrocidades del Zampaheces que AYUDASTE a cometer» (Runa Caída, 18-dic-2026; sesión Gavilán).
Mecanismo copiado de videos/er_bayle_atrocidades/atlas/tomas.py (helpers F/E/W, toma() con paso a local, CONTRATO DEL HUD,
hud.py, preparar_er.py, sfx_tomas.py); las FORMAS son nuevas (capas `_zh` en nucleo/atlas3d/atlas.js; §R51/§R58: nada de
Lugares, Midra ni Bayle se repite). Receta §R73 para ER: estilo_atlas3d §12. Atlas 20-30 % y al INICIO (§R64), ninguna toma en
la bisagra entre puestos del tramo 30-40 % (fórmula Runa 16-dic). Clips reales en VENTANAS (U13).
PAPEL = el MAPA ORIGINAL de las Tierras Intermedias (tecla M) del kit: `_kit_atlas3d/mapas/er/ti_mundo_8k.jpg` (8192 × 7745), tal
cual, orientación original (giro ≤ ±35°). Lugares MEDIDOS en `_medir/lugares_zh.json`.
  PYTHONUTF8=1 python videos/er_zampaheces_atrocidades/atlas/tomas.py   → atlas/tomas/*.json + _lista.json + _hud.json + _ventanas.json
  PYTHONUTF8=1 python nucleo/atlas3d/chequeo.py videos/er_zampaheces_atrocidades/atlas/tomas --canal runa_caida
  python nucleo/atlas3d/turno.py --yo er_zampaheces_atrocidades "python -X utf8 nucleo/atlas3d/render.py videos/er_zampaheces_atrocidades/atlas/tomas/<n>.json videos/er_zampaheces_atrocidades/atlas/render/<n>.mp4"
  python -X utf8 videos/er_zampaheces_atrocidades/atlas/hud.py [<n> …] [--cuadros]  → atlas/final/<n>.mp4
CONTRATO DEL HUD: el de videos/er_lugares_pisaste/atlas/tomas.py (zona, marcador, pegatina, descripcion, mensaje, aviso).
"""
import json
import math
import os
import re
import unicodedata

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/er_zampaheces_atrocidades"
W_, H_ = 1920, 1080

_TLP = os.environ.get("ZH_TL") or os.path.join(V, "timeline.json")   # ZH_TL = timeline provisional de _pruebas (solo para cuadros)
TL = json.load(open(_TLP, encoding="utf-8")) if os.path.exists(_TLP) else {"escenas": []}
FR = {f["key"]: f for e in TL["escenas"] for f in e.get("frases", [])}
ESC = {e["id"]: e for e in TL["escenas"]}
_LP = os.path.join(AQUI, "_medir", "lugares_zh.json")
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
        for k in ("t0", "t1", "t", "tPara", "tHuye", "rojo", "tIn", "tAtaca", "tHuyeI", "tFin", "invierte", "huida", "tRompe", "tAtrapa", "tGuia", "tLlega", "abre", "brote", "tCopia", "tRoja", "tHilo", "tRuta", "tFlores", "tAugurios", "tOlla"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "pinturaK", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "brilloK", "oscuro", "zoom",
                  "focoK", "sat", "avance", "k"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        for k in ("crecer", "golpes", "rayos", "atar"):
            if c.get(k):
                c[k] = [round(x - g0, 3) for x in c[k]]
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


TEX = "/videos/_kit_atlas3d/mapas/er/ti_mundo_8k.jpg"   # mundo.jpg (9644 × 9118) a 8192 × 7745 (base común del kit)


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
            E_ += [[b, elev], [b + .7, 0]]; S_ += [[b + .5, 1], [b + 1.1, 0]]; O_ += [[b + .55, 1], [b + .72, 0]]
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
    """contorno REAL de la zona (u,v de ti_mundo_8k) que dejó preparar_er.py en dio/<z>_pol.json."""
    return json.load(open(os.path.join(AQUI, "dio", z + "_pol.json")))


CAJAS = {}      # z → [u0, v0, u1, v1] de preparar_er.py (la MISMA en la capa diorama)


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


DV = 100 * 7745 / 8192                     # profundidad del papel en unidades (u ×100, v ×DV)


def luz_flash(t, uv, color=ORO_VIVO, pico=220, y=4):
    return dict(tipo="luz", xyz=[round((uv[0] - .5) * 100, 2), y, round((uv[1] - .5) * DV, 2)], color=color, dist=40, decae=1.4,
                intensidad=[[t - .01, 0], [t + .06, pico], [t + .9, 0]])


M = .4          # cada toma se renderiza .4 s de más a cada lado para el fundido con lo de alrededor (efectos.py: solape .6)


# ======================================================================= TOMAS (se dirigen sobre timeline.json)

# ======================================================================= T1_gancho · intro_1 + intro_2 + introb_0
# «La cinemática lo presenta con dos palabras: el repugnante. Y casi nadie se acuerda de él, porque la siguiente vez que lo
#  ves está sentado en el suelo de un cuarto cerrado, en la Mesa Redonda, rodeado de cadáveres. Y no te ataca.» ·
#  «No puede. Hay algo que lo detiene. Y ese algo, al final, lo quitas tú.» · «Hoy, cinco atrocidades del Zampaheces. El
#  asesino que no se conforma con matar: siembra algo en los cadáveres para que sus almas nunca vuelvan a casa.»
# DIRECCIÓN (18-dic, Gavilán): intro_0 (la horca de la cinemática) = clip real del hilo, antes de la toma. La toma abre en el
#  mapa ORIGINAL de las Tierras Intermedias tendido en una MESA (escritorio con pilas de libros, sin utilería de otro juego) ·
#  «el REPUGNANTE» = mensaje del suelo con las dos palabras · «casi NADIE se acuerda» = el mapa se apaga un poco · «la
#  siguiente vez que lo VES» = la cámara se sale del papel a la madera de la mesa (la Mesa Redonda no está en el mapa) ·
#  «está SENTADO» = el espíritu rojo recortado (`espiritu_zh`) se materializa entre pilas de libros (detrás de la puerta hay una biblioteca) · «MESA REDONDA» = rótulo de zona ·
#  VENTANA 1 «rodeado de cadáveres. Y no te ataca» = clip real del cuarto · ★ «No PUEDE. Hay algo que lo DETIENE» = una
#  cúpula de luz dorada (la paz de la Mesa) lo encierra; él empuja en «puede» y en «detiene» y la cúpula se abolla · ★ «lo
#  QUITAS tú» = grietas en «quitas», revienta en esquirlas en «tú» · la cámara vuelve al papel y sube: «CINCO atrocidades» =
#  tres zonas suben en losa con glow (Leyndell, Monte Gelmir, el Árbol Hierático) · VENTANA 2 «el asesino que no se conforma
#  con matar» = clip real de una invasión · ★ «SIEMBRA algo en los CADÁVERES… nunca VUELVAN A CASA» = semillas rojas en los
#  cinco cadáveres de la Maldición; las almas suben hacia el Árbol Áureo y raíces rojas las arrastran de vuelta · vuelta: las
#  losas bajan y la cámara queda sobre el mapa.
T1_G0, T1_FIN0, T1_G1 = F("intro_1") - .15, E("introb_0") + .3, E("introb_1") + .4   # 18-dic: + introb_1 (cuota §R64)
tAlguien_1, tAbrio_1, tLlevo_1, tManos2_1 = W("introb_1", "alguien"), W("introb_1", "abrio"), W("introb_1", "llevo"), W("introb_1", "manos")
PUERTA1_ZH = [-.085, .452]                                         # la puerta del cuarto (la misma de T2)
MESA_ZH = [-.085, .47]                         # en la madera, al oeste del papel (fuera del mapa: u < 0)
LIBROS_ZH = [[-.15, .418, 30, 1.4], [-.035, .412, -20, 1.0], [-.162, .508, 70, 1.6], [-.025, .52, -55, .8]]   # pilas de libros (la biblioteca), fuera de la cúpula (r .046)
SEM_ZH = [L["muralla_este"], L["mansion_fortificada"], L["mansion_volcan"], L["elphael"], [L["elphael"][0] + .007, L["elphael"][1] + .005]]
POL_LEY_ZH = ovalo(L["leyndell"], .036, .03)
POL_GEL_ZH = ovalo([L["mansion_volcan"][0] + .004, L["mansion_volcan"][1] + .006], .03, .024, giro=-15)
POL_HAL_ZH = ovalo([.582, .108], .026, .028)
tRepug_1, tCasi_1, tSiguiente_1, tVes_1 = W("intro_1", "repugnante"), W("intro_1", "casi"), W("intro_1", "siguiente"), W("intro_1", "ves")
tSentado_1, tMesa_1, tRodeado_1, tAtaca_1 = W("intro_1", "sentado"), W("intro_1", "mesa"), W("intro_1", "rodeado"), WE("intro_1", "ataca")
tNo_1, tPuede_1, tDetiene_1 = W("intro_2", "no"), W("intro_2", "puede"), W("intro_2", "detiene")
tEse_1, tQuitas_1, tTu_1, tManos_1 = W("intro_2", "ese"), W("intro_2", "quitas"), WE("intro_2", "quitas"), W("intro_2", "manos")
tHoy_1, tCinco_1, tAsesino_1 = W("introb_0", "hoy"), W("introb_0", "cinco"), W("introb_0", "asesino")
tSiembra_1, tCadaveres_1, tNunca_1, tCasa_1 = W("introb_0", "siembra"), W("introb_0", "cadaveres"), W("introb_0", "nunca"), W("introb_0", "casa")
T1_V1 = [round(tRodeado_1 - .1, 2), round(tAtaca_1 + .25, 2)]
T1_V2 = [round(tAsesino_1 - .1, 2), round(tSiembra_1 - .2, 2)]

capas_T1 = [
    dict(tipo="escritorio", semilla=17, papel=1,
         utileria=[*[dict(tipo="libro", u=a, v=b, giro=g, alto=h) for a, b, g, h in LIBROS_ZH], dict(tipo="libro", u=1.09, v=.36, giro=-24, alto=8),
                   dict(tipo="libro", u=1.1, v=.6, giro=12, alto=5)]),
    MAPA(oscuro=[[tCasi_1 - .2, 0], [tCasi_1 + .6, .35], [tCinco_1 - .6, .35], [tCinco_1 + .2, 0]]),
    # «está SENTADO»: el espíritu rojo, sentado, entre las velas
    dict(tipo="espiritu_zh", imagen=f"{R}/atlas/fotos/zampaheces_espiritu.png", u=MESA_ZH[0], v=MESA_ZH[1], dy=-.25, alto=3.8,
         t0=tVes_1 - .1, golpes=[tPuede_1 + .05, tDetiene_1 + .1], ancla="espiritu", semilla=9,   # se materializa desde «lo VES»
         op=[[tTu_1 + .9, 1], [tTu_1 + 1.5, 0], [tLlevo_1 - .2, 0], [tLlevo_1 + .5, 1]]),   # vuelve a recibir lo que le llevas
    dict(tipo="luz", xyz=[round((MESA_ZH[0] - .5) * 100, 2), 3.5, round((MESA_ZH[1] - .5) * DV, 2)], color="#ff6a3a", dist=16, decae=1.5,
         intensidad=[[tSentado_1 - .1, 0], [tSentado_1 + .5, 26], [tTu_1 + .9, 26], [tTu_1 + 1.5, 0]]),
    # ★ «No PUEDE. Hay algo que lo DETIENE… lo QUITAS tú»: la paz de la Mesa Redonda = cúpula dorada que él empuja y tú rompes
    dict(tipo="tregua_zh", estrella=True, u=MESA_ZH[0], v=MESA_ZH[1], dy=-.25, radio=4.6, t0=tNo_1 - .35,
         golpes=[tPuede_1 + .05, tDetiene_1 + .1], tRompe=tQuitas_1 - .1, t1=tTu_1 + 2.5, color="#ffd27a", semilla=41),
    luz_flash(tTu_1 + .1, MESA_ZH, color=ORO_VIVO, pico=180, y=4),
    # «CINCO atrocidades»: las tres zonas de los cadáveres suben en losa con glow
    *LOSA(POL_LEY_ZH, [(tCinco_1 - .1, tCasa_1 + .9)], elev=.6, ancla="leyndell"),
    # «le LLEVÓ lo que pedía»: de los cinco puntos, flechas doradas de vuelta a su rincón de la Mesa Redonda
    *[flecha(p, MESA_ZH, tLlevo_1 + i * .15, "#ffd27a", dur=1.4, ancho=.9, arco=10, curva=.1) for i, p in enumerate(SEM_ZH)],
    luz_flash(tManos2_1, MESA_ZH, color="#ff3a2a", pico=120, y=3),
    *LOSA(POL_GEL_ZH, [(tCinco_1 + .45, tCasa_1 + .9)], elev=.6, ancla="gelmir"),
    *LOSA(POL_HAL_ZH, [(tCinco_1 + 1.0, tCasa_1 + .9)], elev=.6, ancla="halig"),
    # ★ «SIEMBRA algo en los CADÁVERES… nunca VUELVAN A CASA»: semillas rojas; las almas suben al Árbol Áureo y las arrastran
    dict(tipo="semilla_zh", estrella=True, puntos=SEM_ZH, a=L["arbol_aureo"], t0=tSiembra_1 + .05, cada=.28, tAtrapa=tNunca_1 - .05,
         desfase=.18, t1=T1_G1 + 1, alto=9, sube=.5, tam=2.6),
]

camara_T1 = [
    cam(T1_G0, .43, .45, 92, 60, 0),                                       # entrada: el mapa entero sobre la mesa
    cam(tRepug_1 + .3, .40, .46, 84, 58, -4),                              # «el repugnante»
    cam(tSiguiente_1, .14, .47, 62, 54, -10),                              # «la siguiente vez que lo VES»: hacia el borde
    cam(tSentado_1 + .3, MESA_ZH[0] + .03, MESA_ZH[1] - .004, 22, 46, -26),    # «sentado»: en la madera, la lámina de 3/4
    cam(tMesa_1 + .4, MESA_ZH[0] + .025, MESA_ZH[1] - .006, 20, 45, -30),
    cam(T1_V1[1], MESA_ZH[0] + .022, MESA_ZH[1] - .006, 21, 46, -30),
    cam(tDetiene_1 + .2, MESA_ZH[0] + .02, MESA_ZH[1] - .008, 21, 45, -33),     # «detiene»: la cúpula de cerca
    cam(tQuitas_1 + .1, MESA_ZH[0] + .02, MESA_ZH[1] - .008, 22, 46, -32),
    cam(tTu_1 + .9, MESA_ZH[0] + .03, MESA_ZH[1] - .006, 28, 50, -28),           # las esquirlas salen
    cam(tCinco_1 + .2, .40, .30, 70, 56, -12),                             # «cinco»: el norte, tres zonas
    cam(T1_V2[1], .42, .28, 62, 55, -6),
    cam(tCadaveres_1 + .3, .42, .29, 58, 54, -2),                          # «siembra… cadáveres»
    cam(tNunca_1 + .3, .44, .30, 56, 54, 2),                               # «nunca vuelvan»: las raíces
    cam(T1_FIN0, .44, .32, 76, 60, 4),                                     # vuelta al mapa sin corte
    cam(tAbrio_1 + .2, .20, .40, 86, 60, 0),                               # «alguien más»: las cinco y la Mesa a la vez
    cam(tLlevo_1 + 1.4, .12, .43, 80, 60, -4),                             # «le llevó lo que pedía»: las flechas vuelven
    cam(tManos2_1 + .2, MESA_ZH[0] + .012, MESA_ZH[1] + .008, 24, 54, -8), # «con sus propias manos»
    cam(T1_G1, .08, .42, 56, 58, -2),
]

HUD_T1 = [
    dict(tipo="zona", t=T1_G0, texto="Las Tierras Intermedias"),
    dict(tipo="mensaje", t0=tRepug_1 - .1, t1=tSiguiente_1 - .2, lineas=["El repugnante"], xy=(960, 300)),
    dict(tipo="zona", t=tMesa_1 - .05, texto="Mesa Redonda"),
    dict(tipo="marcador", ancla="espiritu", t0=tSentado_1 + .3, t1=T1_V1[0], titulo="Zampaheces", sub="espíritu", lado="arriba",
         largo=60, color=ROJO),
    dict(tipo="marcador", ancla="espiritu", t0=tEse_1 - .05, t1=tQuitas_1 - .1, titulo="La paz de la Mesa Redonda",
         icono="table_of_lost_grace", lado="abajo", largo=55),
    dict(tipo="pegatina", ruta="atlas/fotos/llave_prision.png", xy=(1480, 420), anc="cm", t0=tQuitas_1 - .15, t1=tManos_1 + .9,
         tam=250, giro=4, titulo="Llave de la prisión"),
    dict(tipo="aviso", t0=tHoy_1 - .1, t1=tCinco_1 + 1.6, texto="Cinco atrocidades", sub="del Zampaheces"),
    dict(tipo="zona", t=tCinco_1, texto="Las Tierras Intermedias"),
    dict(tipo="marcador", ancla="leyndell", t0=tCinco_1 + .4, t1=T1_V2[0], titulo="Leyndell", icono="royal_capital", lado="abajo", largo=50),
    dict(tipo="marcador", ancla="gelmir", t0=tCinco_1 + .9, t1=T1_V2[0], titulo="Monte Gelmir", icono="volcano_manor", lado="arriba", largo=50),
    dict(tipo="marcador", ancla="halig", t0=tCinco_1 + 1.4, t1=T1_V2[0], titulo="Árbol Hierático", icono="haligtree", lado="abajo", largo=50),
    dict(tipo="marcador", ancla="arbol", t0=tNunca_1 - .3, t1=T1_FIN0, titulo="Árbol Áureo", sub="a casa", lado="abajo", largo=70),
    dict(tipo="marcador", ancla="puerta1", t0=tAlguien_1 - .1, t1=tLlevo_1 - .2, titulo="Alguien más", sub="le abrió la puerta", lado="arriba",
         largo=50, color=ROJO),
    dict(tipo="marcador", ancla="espiritu", t0=tLlevo_1 + .9, t1=tManos2_1 - .3, titulo="Le llevó lo que pedía", lado="arriba", largo=45),
    dict(tipo="pegatina", ruta="atlas/fotos/titere_zampaheces.png", xy=(1450, 470), anc="cm", t0=tManos2_1 - .3, t1=T1_G1, tam=300, giro=3,
         titulo="Tú"),
]

toma("T1_gancho", T1_G0, T1_G1, capas_T1, camara_T1, hud=HUD_T1, sol=[-50, 34, 30], ambientacion=True, fondo="#0b0a09",
     anclas=anclas(puerta1=[*PUERTA1_ZH, 2.0], espiritu=[MESA_ZH[0], MESA_ZH[1], 3.7], leyndell=[*L["leyndell"], 1.0], gelmir=[*L["mansion_volcan"], 1.0],
                   halig=[.582, .108, 1.0], arbol=[*L["arbol_aureo"], 3.0]),
     desenfoque=[[T1_G0, 10], [tSentado_1 + .3, 6], [tDetiene_1, 5], [tTu_1 + .9, 7], [tCinco_1 + .2, 9], [tAbrio_1, 10], [tManos2_1 + .2, 6], [T1_G1, 9]],
     estrella=["«Hay algo que lo DETIENE… lo QUITAS tú» → una cúpula de luz dorada (la paz de la Mesa Redonda) encierra al "
               "espíritu; él la abolla al empujar y en «quitas» se agrieta y revienta en esquirlas → principio 2 (el verbo le "
               "pasa al objeto)",
               "«SIEMBRA algo en los cadáveres… nunca VUELVAN A CASA» → semillas rojas en los cinco cadáveres; las almas suben "
               "hacia el Árbol Áureo y raíces rojas las arrastran de vuelta al suelo → principio 1"])
VENTANAS["T1_gancho"] = [[*T1_V1, "intro_1: el espíritu del Zampaheces en su cuarto de la Mesa Redonda, entre cadáveres"],
                         [*T1_V2, "introb_0: una invasión del Zampaheces (el asesino)"]]



# ======================================================================= T2_puerta · p5_1 (+ «Detrás hay una biblioteca»)
# «La Mesa Redonda es el refugio de los Sinluz. Ahí duermes, compras, mejoras tus armas. Y al fondo, junto al estudio de
#  Gideon, hay una puerta que no se abre. Se abre sola cuando tocas un lugar de gracia en la Meseta Altus.» · «Detrás hay una
#  biblioteca.»
# DIRECCIÓN (18-dic, Gavilán): vuelve a la MADERA donde T1 dejó la Mesa Redonda (al oeste del papel), ahora sin el espíritu ·
#  «refugio… DUERMES, COMPRAS, MEJORAS tus armas» = tres marcadores con el ícono del juego que saltan uno por golpe ·
#  «hay una PUERTA que no se abre» = sube un portón de madera de dos hojas; bajo las hojas late una rendija roja (lo de dentro)
#  · «se abre SOLA cuando TOCAS un lugar de gracia en la Meseta ALTUS» = la cámara cruza el papel al este y SOLO la Meseta
#  Altus brota con su acantilado (diorama ≈ 5 s) y su arboleda dorada · ★ «lugar de GRACIA» = la gracia se enciende y suelta
#  la GUÍA de la gracia: rayos dorados rectos que se estiran por encima de Liurnia hasta la Mesa · ★ «Detrás hay una
#  BIBLIOTECA» = la guía toca el portón y las dos hojas se abren SOLAS, sale luz dorada → VENTANA al clip real de la
#  biblioteca (p5_2) · vuelta: la meseta baja al papel.
T2_G0, T2_G1 = F("p5_1") - .2, W("p5_2", "biblioteca") + .9
PUERTA_ZH = [-.085, .452]
GRACIA_ZH = [L["altus"][0] + .004, L["altus"][1] + .012]
CAJAS["altus"] = [.28, .245, .435, .415]
tRefugio_2, tDuermes_2, tCompras_2, tMejoras_2 = W("p5_1", "refugio"), W("p5_1", "duermes"), W("p5_1", "compras"), W("p5_1", "mejoras")
tFondo_2, tGideon_2, tPuerta_2, tNo_2 = W("p5_1", "fondo"), W("p5_1", "gideon"), W("p5_1", "puerta"), W("p5_1", "no")
tSola_2, tTocas_2, tGracia_2, tMeseta_2, tAltus_2 = W("p5_1", "sola"), W("p5_1", "tocas"), W("p5_1", "gracia"), W("p5_1", "meseta"), W("p5_1", "altus")
tDetras_2, tBiblio_2 = W("p5_2", "detras"), W("p5_2", "biblioteca")
T2_LLEGA = tDetras_2 - .15
REL_2 = [[tSola_2 + .2, 0], [tTocas_2 + .1, .4], [tGracia_2, 1], [tAltus_2 + .9, 1], [T2_LLEGA + .3, 0]]

capas_T2 = [
    dict(tipo="escritorio", semilla=17, papel=1,
         utileria=[*[dict(tipo="libro", u=a, v=b, giro=g, alto=h) for a, b, g, h in LIBROS_ZH],
                   dict(tipo="libro", u=1.09, v=.36, giro=-24, alto=8), dict(tipo="libro", u=1.1, v=.6, giro=12, alto=5)]),
    MAPA(),
    # «DUERMES»: motas doradas de gracia junto a la cama · «MEJORAS tus armas»: chispas de la forja
    polvo(tDuermes_2 - .2, 1.6, u=-.135, v=.49, radio=.005, n=60, trozos=0, tam=.45, vel=.3, sube=1.6, color="#ffd27a", semilla=80),
    luz_flash(tDuermes_2, [-.135, .49], color="#ffd27a", pico=50, y=1.2),
    polvo(tMejoras_2 - .1, .7, u=-.03, v=.43, radio=.004, n=40, trozos=0, tam=.4, vel=1.6, sube=1.4, color="#ff9a3a", semilla=81),
    luz_flash(tMejoras_2, [-.03, .43], color="#ff8a3a", pico=60, y=1.2),
    # «hay una PUERTA que no se abre… se abre SOLA»
    dict(tipo="puerta_zh", estrella=True, u=PUERTA_ZH[0], v=PUERTA_ZH[1], giro=-24, ancho=2.2, alto=3.2, dy=-.25,
         t0=tPuerta_2 - .3, abre=T2_LLEGA, ancla="puerta"),
    # «Meseta ALTUS»: solo la meseta brota con su acantilado; arboleda dorada
    # 18-dic §R78: el diorama salía como una columna de picos → losa limpia con brillo (solo la meseta sube)
    *LOSA(ZPOL("altus"), [(tSola_2 - .1, T2_LLEGA + .5)], elev=.7, ancla="altus2"),
    polvo(tSola_2 + .3, 1.1, poligono=ZPOL("altus"), n=80, trozos=8, tam=1.0, vel=.8, sube=.9, color="#b8a37a", op=.5, semilla=5),
    dict(tipo="ambiente", cielo=dict(arriba="#2a2318", abajo="#d9b56a", op=[[tSola_2, 0], [tGracia_2, .7], [tAltus_2 + .9, .7],
                                                                        [T2_LLEGA + .3, 0]]),
         niebla=dict(color="#c9a86a", densidad=[[tSola_2, 0], [tGracia_2, .006], [tAltus_2 + .9, .006], [T2_LLEGA + .3, 0]])),
    # ★ «un lugar de GRACIA»: la gracia se enciende y su guía cruza el papel hasta la Mesa
    dict(tipo="gracia_zh", estrella=True, u=GRACIA_ZH[0], v=GRACIA_ZH[1], a=PUERTA_ZH, t0=tGracia_2 - .25, tGuia=tGracia_2 + .6,
         tLlega=T2_LLEGA, t1=T2_LLEGA + .7, n=3, abanico=6, dy=.4, alto=1.4, ancho=1.1),
    luz_flash(T2_LLEGA + .05, PUERTA_ZH, color=ORO_VIVO, pico=150, y=3),
]

camara_T2 = [
    cam(T2_G0, -.05, .47, 30, 52, -18),                                    # la madera, el papel al fondo
    cam(tDuermes_2, -.07, .462, 25, 50, -22),                              # «duermes, compras, mejoras»
    cam(tFondo_2 + .3, PUERTA_ZH[0] + .02, PUERTA_ZH[1] + .004, 21, 47, -26),   # «al fondo»
    cam(tNo_2 + .2, PUERTA_ZH[0] + .018, PUERTA_ZH[1] + .004, 18, 46, -26),     # «que no se abre»: la rendija
    cam(tTocas_2, .17, .40, 64, 54, -12),                                  # cruza el papel al este
    cam(tGracia_2 + .2, GRACIA_ZH[0] - .004, GRACIA_ZH[1] + .018, 30, 40, -10),  # «gracia»: la meseta a ras
    cam(tAltus_2 + .2, .16, .41, 72, 56, -16),                             # la guía cruza Liurnia
    cam(T2_LLEGA + .3, PUERTA_ZH[0] + .02, PUERTA_ZH[1] + .006, 22, 47, -24),   # las hojas se abren solas
    cam(T2_G1, PUERTA_ZH[0] + .018, PUERTA_ZH[1] + .004, 19, 46, -26),
]

HUD_T2 = [
    dict(tipo="zona", t=T2_G0, texto="Mesa Redonda"),
    dict(tipo="marcador", ancla="cama", t0=tDuermes_2 - .1, t1=tFondo_2, titulo="Duermes", icono="site_of_grace", lado="arriba", largo=45),
    dict(tipo="marcador", ancla="tienda", t0=tCompras_2 - .1, t1=tFondo_2, titulo="Compras", icono="npc", lado="abajo", largo=45),
    dict(tipo="marcador", ancla="forja", t0=tMejoras_2 - .1, t1=tFondo_2, titulo="Mejoras tus armas", icono="forge_of_the_giants",
         lado="arriba", largo=45),
    dict(tipo="marcador", ancla="puerta", t0=tPuerta_2 + .4, t1=tTocas_2 - .3, titulo="Junto al estudio de Gideon", sub="cerrada",
         lado="arriba", largo=50),
    dict(tipo="zona", t=tMeseta_2 - .1, texto="Meseta Altus"),
    dict(tipo="marcador", ancla="gracia", t0=tGracia_2 + .1, t1=T2_LLEGA - 1.2, titulo="Lugar de gracia", icono="site_of_grace",
         lado="arriba", largo=60),
    dict(tipo="zona", t=T2_LLEGA, texto="Mesa Redonda"),
]

toma("T2_puerta", T2_G0, T2_G1, capas_T2, camara_T2, hud=HUD_T2, sol=[-40, 36, 34], ambientacion=True, fondo="#0b0a09",
     anclas=anclas(cama=[-.135, .49, .8], tienda=[-.05, .5, .8], forja=[-.03, .43, .8], puerta=[PUERTA_ZH[0], PUERTA_ZH[1], 3.4],
                   gracia=[GRACIA_ZH[0], GRACIA_ZH[1], 3.6]),
     desenfoque=[[T2_G0, 9], [tNo_2, 6], [tTocas_2, 9], [tGracia_2 + .2, 5], [tAltus_2 + .2, 9], [T2_LLEGA + .3, 6], [T2_G1, 7]],
     estrella=["«un lugar de GRACIA en la Meseta Altus» → solo la meseta brota, la gracia se enciende y su GUÍA (rayos dorados "
               "rectos) se estira por encima de Liurnia hasta la Mesa → principio 1 (la frase traza su camino en el mapa)",
               "«una PUERTA que no se abre. Se abre SOLA» → el portón de dos hojas, con la rendija roja que late, se abre sin que nadie "
               "lo toque cuando llega la guía; sale luz dorada → principio 2"])
VENTANAS["T2_puerta"] = []

# ======================================================================= T3_bajo · p5_6 (desde «Mi semillero») + «Un respiro breve»
# «Mi semillero está maduro y esperando. Ha sido un respiro muy breve, eso tengo que decirlo. Ahora ve y libera mi carne.
#  Está encerrada en la prisión de las alcantarillas, bajo la capital.» · «Un respiro breve.»
# DIRECCIÓN (18-dic, Gavilán): mapa ORIGINAL, el norte de las Tierras Intermedias · «Mi SEMILLERO» = pegatina de la Maldición
#  del semillero (la que llevas en la bolsa) · «un RESPIRO muy breve» = la cámara baja sobre Leyndell y la capital sube en losa
#  con glow · «libera mi CARNE» = marcador del pozo de la plaza (por ahí se baja) · ★ «ENCERRADA en la prisión… BAJO la
#  capital» = la capital entera se levanta como una TAPA y debajo, en el papel, hay una boca de alcantarilla con barrotes que
#  late en rojo y suelta humo (lo encerrado); la cámara se agacha a mirar bajo la tapa · «Un respiro BREVE» = la tapa cae de
#  golpe (polvo) y la luz roja se cuela por los bordes · vuelta: la losa baja al papel.
T3_G0, T3_G1 = W("p5_6", "mi") - .2, WE("p5_7", "breve") + .5     # 18-dic: NO antes de 179,7 (tregua_rota 2D del hilo 139-176)
POZO = L["plaza_pozo"]
tSemillero_3, tMaduro_3, tRespiro_3, tBreve_3 = W("p5_6", "semillero"), W("p5_6", "maduro"), W("p5_6", "respiro"), W("p5_6", "breve")
tLibera_3, tCarne_3, tEncerrada_3, tPrision_3 = W("p5_6", "libera"), W("p5_6", "carne"), W("p5_6", "encerrada"), W("p5_6", "prision")
tBajo_3, tCapital_3, tUn_3, tBreve2_3 = W("p5_6", "bajo"), W("p5_6", "capital"), W("p5_7", "un"), W("p5_7", "breve")
_ELEV_3 = [[tBreve_3 - .2, 0], [tBreve_3 + .6, .8], [tEncerrada_3 - .2, .8], [tEncerrada_3 + .9, 4.0], [tUn_3 + .1, 4.0],
           [tBreve2_3 - .05, .5], [tBreve2_3 + .15, .8], [T3_G1 - .6, .8], [T3_G1, 0]]

capas_T3 = [
    MAPA(oscuro=[[tEncerrada_3, 0], [tEncerrada_3 + .8, .25], [tUn_3, .25], [tBreve2_3 + .4, 0]]),
    dict(tipo="losa", poligono=ZPOL("leyndell"), tinteK=.02, grosor=.7, elev=_ELEV_3,
         sale=[[tBreve_3 - .3, 0], [tBreve_3 + .15, 1], [T3_G1 - .1, 1], [T3_G1 + .3, 0]],
         op=[[tBreve_3 - .3, 0], [tBreve_3 - .2, 1]], brillo=ORO_VIVO, brilloAncho=1.1, canto="#2a1e10", ancla="capital", pisa=False),   # no pisable: la rejilla se queda en el papel
    polvo(tBreve_3 - .2, .8, poligono=ZPOL("leyndell"), n=40, trozos=0, tam=.8, vel=.6, sube=.5, color="#b8a37a", semilla=3),
    # ★ «ENCERRADA… BAJO la capital»: bajo la tapa, la boca de la alcantarilla late en rojo
    dict(tipo="rejilla_zh", estrella=True, u=POZO[0], v=POZO[1], radio=1.7, t0=tEncerrada_3 + .2, t1=T3_G1 + 1, barrotes=7,
         ancla="rejilla", semilla=13),
    luz_flash(tPrision_3, POZO, color="#ff3a2a", pico=120, y=2.5),
    # «Un respiro BREVE»: la tapa cae de golpe
    polvo(tBreve2_3, 1.1, poligono=ZPOL("leyndell"), n=120, trozos=14, tam=1.1, vel=1.2, sube=.8, color="#8a7a60", op=.6, semilla=21),
    luz_flash(tBreve2_3 + .1, POZO, color="#ff4a2a", pico=90, y=1.2),
]

camara_T3 = [
    cam(T3_G0, .42, .33, 74, 60, 4),                                       # el norte del papel
    cam(tRespiro_3 + .2, L["leyndell"][0], L["leyndell"][1] + .01, 46, 56, 8),   # «respiro»: baja sobre Leyndell
    cam(tCarne_3 + .2, POZO[0] - .006, POZO[1] + .01, 34, 52, 12),         # «carne»: el pozo
    cam(tEncerrada_3 + .8, POZO[0] - .004, POZO[1] + .024, 30, 36, 14),    # la tapa sube: a ras para ver debajo
    cam(tBajo_3 + .2, POZO[0], POZO[1] + .02, 24, 32, 18),                 # «bajo la capital»: la boca roja
    cam(tUn_3 + .2, POZO[0], POZO[1] + .018, 26, 34, 16),
    cam(tBreve2_3 + .3, L["leyndell"][0], L["leyndell"][1] + .012, 40, 52, 10),  # la tapa cae
    cam(T3_G1, L["leyndell"][0], L["leyndell"][1] + .01, 50, 58, 6),       # vuelta al mapa
]

HUD_T3 = [
    dict(tipo="zona", t=T3_G0, texto="Las Tierras Intermedias"),
    dict(tipo="pegatina", ruta="atlas/fotos/semilla_maldicion.png", xy=(430, 430), anc="cm", t0=tSemillero_3 - .1, t1=tRespiro_3 + .3,
         tam=240, giro=-4, titulo="Maldición del semillero"),
    dict(tipo="zona", t=tRespiro_3 + .1, texto="Leyndell, capital real"),
    dict(tipo="marcador", ancla="capital", t0=tBreve_3 + .3, t1=tLibera_3 + .1, titulo="Leyndell", icono="royal_capital", lado="arriba", largo=55),
    dict(tipo="marcador", ancla="pozo", t0=tCarne_3 - .1, t1=tEncerrada_3 + .2, titulo="El pozo", sub="por ahí se baja",
         lado="abajo", largo=50),
    dict(tipo="marcador", ancla="rejilla", t0=tPrision_3, t1=tUn_3 + .4, titulo="Prisión de las alcantarillas",
         icono="subterranean_shunning_grounds", lado="arriba", largo=70, color=ROJO),
]

toma("T3_bajo", T3_G0, T3_G1, capas_T3, camara_T3, hud=HUD_T3, sol=[-35, 40, 25], ambientacion=True, fondo="#0b0a09",
     anclas=anclas(capital=[*L["leyndell"], 1.4], pozo=[POZO[0], POZO[1], 1.2], rejilla=[POZO[0], POZO[1], 1.4]),
     desenfoque=[[T3_G0, 10], [tRespiro_3 + .2, 7], [tEncerrada_3 + .8, 5], [tBajo_3 + .2, 4], [tBreve2_3 + .3, 7], [T3_G1, 9]],
     estrella=["«ENCERRADA en la prisión de las alcantarillas, BAJO la capital» → Leyndell entera se levanta como una tapa y debajo, "
               "en el papel, una boca de alcantarilla con barrotes late en rojo y suelta humo; en «un respiro BREVE» la tapa cae de "
               "golpe → principio 4 (lo escondido se destapa)"])
VENTANAS["T3_bajo"] = []

# ======================================================================= T4_firma · p4_1 → p4_3
# «Para seguir con su historia necesitas más Maldiciones del semillero. Y el juego te las va dejando en cadáveres, repartidos
#  por el mapa. En la capital. En la Mansión del Volcán. En Elphael, el tutor del Árbol Hierático.» · «Las recoges como quien
#  recoge runas. Pero fíjate en cómo están esos cadáveres. Casi todos están sentados en una silla. Y algunos, atados a ella.» ·
#  «No es un decorado al azar. Es una firma. El Zampaheces no deja los cuerpos tirados donde caen. Los sienta. Los ata. Y luego
#  hace su trabajo con calma.»
# DIRECCIÓN (18-dic, Gavilán): mapa ORIGINAL del norte, sin losas (T1 ya subió estas zonas) · «repartidos por el MAPA» = cinco
#  destellos de objeto tirado (el brillo del botín en el juego) · «En la CAPITAL / la Mansión del VOLCÁN / ELPHAEL» = la cámara
#  salta de uno a otro con su marcador e ícono del juego · «como quien recoge RUNAS» = de cada destello sube un remolino de runas
#  doradas · VENTANA 1 «fíjate en cómo están esos cadáveres» = clip real de un cadáver de la maldición · ★ «SENTADOS en una
#  silla… ATADOS» = en los cinco puntos brota una silla y cae sentado un cadáver con la cabeza vencida; en «atados» la cuerda
#  da su primera vuelta · ★ «Es una FIRMA» = un trazo rojo une las cinco sillas de un solo golpe, como una rúbrica sobre el
#  mapa · «Los SIENTA. Los ATA» = de cerca, segunda vuelta de cuerda · «hace su trabajo con CALMA» = la semilla roja late en el
#  pecho de los cinco · vuelta: la cámara sube al mapa.
T4_G0, T4_G1 = F("p4_1") - .2, E("p4_3") + .4
SILLAS_ZH = [[*L["mansion_volcan"], 20], [*L["mansion_fortificada"], -15], [*L["muralla_este"], 10], [*L["elphael"], 0],
             [L["elphael"][0] + .014, L["elphael"][1] + .008, -30]]
RUBRICA_ZH = [SILLAS_ZH[0][:2], [.30, .26], [.37, .335], SILLAS_ZH[1][:2], [.448, .405], SILLAS_ZH[2][:2], [.52, .25],
              [.555, .17], SILLAS_ZH[3][:2], SILLAS_ZH[4][:2]]
tSemi_4, tCadav_4, tReparto_4, tMapa_4 = W("p4_1", "semillero"), W("p4_1", "cadaveres"), W("p4_1", "repartidos"), W("p4_1", "mapa")
tCapital_4, tVolcan_4, tElphael_4, tHierat_4 = W("p4_1", "capital"), W("p4_1", "volcan"), W("p4_1", "elphael"), W("p4_1", "hieratico")
tRecoges_4, tRunas_4, tFijate_4, tSentados_4 = W("p4_2", "recoges"), W("p4_2", "runas"), W("p4_2", "fijate"), W("p4_2", "sentados")
tSilla_4, tAtados_4 = W("p4_2", "silla"), W("p4_2", "atados")
tAzar_4, tFirma_4, tTirados_4, tSienta_4, tAta_4, tCalma_4 = (W("p4_3", "azar"), W("p4_3", "firma"), W("p4_3", "tirados"),
                                                              W("p4_3", "sienta"), W("p4_3", "ata"), W("p4_3", "calma"))
T4_V1 = [round(tFijate_4 - .1, 2), round(tSentados_4 - .35, 2)]

capas_T4 = [
    MAPA(),
    # «repartidos por el MAPA»: el brillo del botín tirado en los cinco cadáveres
    *[dict(tipo="nova", u=p[0], v=p[1], radio=.9, color="#fff0c0", t0=round(tCadav_4 + i * .18, 3), t1=round(tRunas_4 + .6, 3),
           cada=.8, intensidad=14, dy=.05) for i, p in enumerate(SILLAS_ZH)],
    # «como quien recoge RUNAS»: de cada punto sube un remolino de runas doradas
    *[polvo(tRunas_4 - .3 + i * .08, 1.3, poligono=circulo(p[:2], .006), n=40, trozos=0, tam=.5, vel=.4, sube=2.4, color="#ffd27a",
            op=.9, semilla=30 + i) for i, p in enumerate(SILLAS_ZH)],
    # ★ «SENTADOS en una silla… ATADOS… Los SIENTA. Los ATA… con CALMA»
    dict(tipo="silla_zh", estrella=True, puntos=SILLAS_ZH, t0=tSentados_4 - .35, cada=.22, atar=[tAtados_4 + .1, tAta_4 + .05],
         brote=tCalma_4 - .4, escala=2.4, dy=0),
    # ★ «Es una FIRMA»: una rúbrica roja une las cinco sillas de un trazo
    ruta(RUBRICA_ZH, tFirma_4 - .25, 1.3, color="#d02a1e", ancho=.4, borde="#3a0a06", guion=40, hueco=0, estrella=True,
         puntaColor="rgba(255,120,90,1)", puntaColor2="rgba(200,20,10,0)"),
    luz_flash(tFirma_4 + 1.0, SILLAS_ZH[4][:2], color="#ff4a2a", pico=120, y=4),
]

camara_T4 = [
    cam(T4_G0, .44, .27, 88, 60, 0),                                               # el norte entero
    cam(tCapital_4 - .1, L["leyndell"][0], L["leyndell"][1] + .01, 44, 56, 4),    # «en la capital»
    cam(tVolcan_4 + .1, SILLAS_ZH[0][0], SILLAS_ZH[0][1] + .01, 40, 55, -4),      # «la Mansión del Volcán»
    cam(tElphael_4 + .3, SILLAS_ZH[3][0] + .006, SILLAS_ZH[3][1] + .01, 40, 55, 6),   # «Elphael»
    cam(tRunas_4 + .2, .44, .28, 80, 60, 2),                                       # «runas»: los cinco a la vez
    cam(T4_V1[1], SILLAS_ZH[1][0], SILLAS_ZH[1][1] + .012, 16, 46, -16),           # «sentados»: la silla de la capital, cerca
    cam(tAtados_4 + .4, SILLAS_ZH[1][0], SILLAS_ZH[1][1] + .01, 13, 45, -22),      # «atados»
    cam(tFirma_4 - .2, .43, .29, 78, 60, 0),                                       # «firma»: la rúbrica entera
    cam(tTirados_4, .43, .29, 74, 60, 2),
    cam(tSienta_4 - .1, SILLAS_ZH[0][0], SILLAS_ZH[0][1] + .011, 15, 46, 14),      # «los sienta. Los ata»: la del Volcán
    cam(tCalma_4, SILLAS_ZH[0][0], SILLAS_ZH[0][1] + .01, 14, 45, 18),
    cam(T4_G1, .40, .30, 60, 58, 6),                                               # vuelta al mapa
]

HUD_T4 = [
    dict(tipo="zona", t=T4_G0, texto="Las Tierras Intermedias"),
    dict(tipo="pegatina", ruta="atlas/fotos/semilla_maldicion.png", xy=(1500, 420), anc="cm", t0=W("p4_1", "maldiciones") - .2,
         t1=tCadav_4, tam=210, giro=5, titulo="Más Maldiciones del semillero"),
    dict(tipo="marcador", ancla="cap", t0=tCapital_4 - .1, t1=tVolcan_4 - .1, titulo="La capital", icono="royal_capital", lado="arriba", largo=55),
    dict(tipo="marcador", ancla="silla0", t0=tVolcan_4 - .05, t1=tElphael_4, titulo="Mansión del Volcán", icono="volcano_manor",
         lado="arriba", largo=55),
    dict(tipo="marcador", ancla="elf", t0=tElphael_4 + .1, t1=tRecoges_4, titulo="Elphael", icono="elphael", lado="abajo", largo=55),
    dict(tipo="marcador", ancla="halig4", t0=tHierat_4 - .2, t1=tRunas_4 + .4, titulo="Árbol Hierático", icono="haligtree", lado="arriba",
         largo=70),
    dict(tipo="marcador", ancla="silla1", t0=tSilla_4 - .1, t1=tAzar_4, titulo="Sentado", sub="y atado", lado="arriba", largo=45, color=ROJO),
    dict(tipo="zona", t=tFirma_4, texto="La firma"),
    dict(tipo="marcador", ancla="silla0", t0=tSienta_4 - .15, t1=T4_G1, titulo="Los sienta. Los ata.", lado="arriba", largo=45, color=ROJO),
]

toma("T4_firma", T4_G0, T4_G1, capas_T4, camara_T4, hud=HUD_T4, sol=[30, 36, -30], ambientacion=True, fondo="#0b0a09",
     anclas=anclas(cap=[*L["leyndell"], 1.0], elf=[*L["elphael"], 1.0], halig4=[.582, .1, 2.0]),
     desenfoque=[[T4_G0, 10], [tCapital_4, 8], [tRunas_4 + .2, 10], [T4_V1[1], 5], [tFirma_4 - .2, 10], [tSienta_4, 5], [T4_G1, 9]],
     estrella=["«SENTADOS en una silla. Y algunos, ATADOS a ella» → en los cinco puntos de la Maldición brota una silla y cae sentado "
               "un cadáver con la cabeza vencida; la cuerda da una vuelta en «atados» y otra en «los ata»; la semilla le late en el "
               "pecho en «calma» → principio 2",
               "«Es una FIRMA» → un trazo rojo une las cinco sillas de un golpe, como una rúbrica sobre el mapa → principio 1"])
VENTANAS["T4_firma"] = [[*T4_V1, "p4_2: un cadáver de la Maldición del semillero sentado (y atado) en su silla"]]

# ======================================================================= T5_copia · p4b_0 → p4b_3
# «Ahora, el detalle que casi nadie vio. La Mesa Redonda no es un edificio cualquiera. Es una copia de la Mansión fortificada de
#  Leyndell, la que cruzas en la capital. Las mismas salas, el mismo trazado.» · «Y si en la Mansión fortificada vas hasta el
#  final de la biblioteca, justo en la sala que equivale a su cuarto en la Mesa Redonda, encuentras un cadáver. Atado a una
#  silla. Con una Maldición del semillero encima.» · «El fantasma de la Mesa Redonda está sentado en la copia de una habitación
#  donde, en el mundo real, dejó un muerto atado. Como si no se hubiera movido nunca.» · «Y hay dos más en Elphael…»
# DIRECCIÓN (18-dic, Gavilán): ★ «Es una COPIA de la Mansión fortificada» = en Leyndell se TRAZA en oro la planta de la Mansión,
#  sala por sala; en «las mismas salas» una copia se despega, vuela en arco por encima del papel y cae sobre la Mesa Redonda (en
#  la madera, donde arrancó el video); destello y las dos se ponen blancas: coinciden · «el final de la BIBLIOTECA… su CUARTO» =
#  la última sala se enciende roja en las dos · VENTANA «encuentras un cadáver. Atado a una silla» = clip real del cadáver de la
#  biblioteca · ★ «está SENTADO en la copia de una habitación donde… dejó un muerto ATADO» = un hilo rojo en arco une las dos
#  salas rojas · «Y hay DOS MÁS en ELPHAEL» = vuelo al norte, Elphael sube en losa · VENTANA «Esas dos maldiciones están ahí» ·
#  ★ «Fue a MATAR al único sitio que acogía a los repudiados» = desde los dos cadáveres una mancha de sangre se extiende por la
#  losa dorada del refugio · vuelta: el mapa.
T5_G0, T5_G1 = F("p4b_0") - .2, E("p4b_3") + .4
MANSION_ZH = L["mansion_fortificada"]
SALAS_ZH = [[-1.6, -.3, -1.0, .3], [-1.0, -.65, .2, .65], [.2, -.25, 1.0, .25], [1.0, -.9, 1.6, -.25], [1.0, .25, 1.6, .9],
            [1.6, -.45, 2.4, .45], [2.4, -.22, 2.85, .22]]          # entrada · gran salón · pasillo · alas · biblioteca · el cuarto
ELF2_ZH = [L["elphael"], [L["elphael"][0] + .014, L["elphael"][1] + .008]]
tDetalle_5, tMesa_5, tCopia_5, tMansion_5 = W("p4b_0", "detalle"), W("p4b_0", "mesa"), W("p4b_0", "copia"), W("p4b_0", "mansion")
tCruzas_5, tSalas_5, tTrazado_5 = W("p4b_0", "cruzas"), W("p4b_0", "salas"), W("p4b_0", "trazado")
tBiblio_5, tCuarto_5, tEncuentras_5, tEncima_5 = W("p4b_1", "biblioteca"), W("p4b_1", "cuarto"), W("p4b_1", "encuentras"), W("p4b_1", "encima")
tFantasma_5, tSentado_5, tReal_5, tAtado_5, tNunca_5 = (W("p4b_2", "fantasma"), W("p4b_2", "sentado"), W("p4b_2", "real"),
                                                        W("p4b_2", "atado"), W("p4b_2", "nunca"))
tDos_5, tElphael_5, tMarg_5, tQuería_5 = W("p4b_3", "dos"), W("p4b_3", "elphael"), W("p4b_3", "marginados"), W("p4b_3", "queria")
tEsas_5, tConocerte_5, tMatar_5, tRepud_5 = W("p4b_3", "esas"), W("p4b_3", "conocerte"), W("p4b_3", "matar"), W("p4b_3", "repudiados")
T5_V1 = [round(tEncuentras_5 - .5, 2), round(tEncima_5 + .45, 2)]
T5_V2 = [round(tQuería_5 - .6, 2), round(tConocerte_5 + .2, 2)]

capas_T5 = [
    dict(tipo="escritorio", semilla=17, papel=1,
         utileria=[*[dict(tipo="libro", u=a, v=b, giro=g, alto=h) for a, b, g, h in LIBROS_ZH],
                   dict(tipo="libro", u=1.09, v=.36, giro=-24, alto=8), dict(tipo="libro", u=1.1, v=.6, giro=12, alto=5)]),
    MAPA(oscuro=[[tFantasma_5, 0], [tSentado_5, .22], [tNunca_5 + .4, .22], [tDos_5, 0]]),
    # ★ la planta de la Mansión fortificada se traza en Leyndell y su COPIA vuela a la Mesa Redonda
    dict(tipo="plano_zh", estrella=True, u=MANSION_ZH[0], v=MANSION_ZH[1], dy=.35, u2=MESA_ZH[0], v2=MESA_ZH[1], dy2=.05,
         escala=1.25, giro=-10, salas=SALAS_ZH, t0=tMansion_5 - .1, dibuja=2.6, tCopia=tSalas_5 - .3, vuelo=2.0,
         tRoja=tBiblio_5 + .2, salaRoja=6, tHilo=tSentado_5 - .1, alto=14, t1=tDos_5 + .6, ancla="planta", ancla2="copia"),
    luz_flash(tTrazado_5 + .1, MESA_ZH, color="#fff2c0", pico=110, y=2),
    *LOSA(ovalo(L["elphael"], .03, .03), [(tDos_5 + .3, T5_G1 - .3)], elev=.7, ancla="elphael5"),
    # ★ «Fue a MATAR al único sitio que acogía a los repudiados»
    dict(tipo="mancha_zh", estrella=True, puntos=ELF2_ZH, t0=tMatar_5 - .2, crece=2.0, radio=2.6, t1=T5_G1 - .2, semilla=7),
    luz_flash(tMatar_5 + .2, L["elphael"], color="#ff3a2a", pico=90, y=3),
]

camara_T5 = [
    cam(T5_G0, .30, .44, 70, 58, 0),                                             # del papel a la madera
    cam(tMesa_5, MESA_ZH[0] + .02, MESA_ZH[1] - .01, 26, 50, -14),               # «la Mesa Redonda»
    cam(tMansion_5 + .2, MANSION_ZH[0] + .004, MANSION_ZH[1] + .012, 20, 52, 10),  # la planta se traza
    cam(tCruzas_5 + .3, MANSION_ZH[0], MANSION_ZH[1] + .014, 18, 54, 16),
    cam(tSalas_5 + .3, .17, .45, 66, 56, 4),                                     # la copia vuela: se ven las dos
    cam(tTrazado_5 + .7, MESA_ZH[0] + .01, MESA_ZH[1] - .006, 19, 50, -10),      # cae sobre la Mesa
    cam(tBiblio_5 + .3, MESA_ZH[0] + .016, MESA_ZH[1] - .004, 15, 48, -16),      # el cuarto rojo
    cam(T5_V1[0], MANSION_ZH[0] + .01, MANSION_ZH[1] + .01, 16, 50, 8),
    cam(T5_V1[1], MANSION_ZH[0] + .01, MANSION_ZH[1] + .01, 16, 50, 8),
    cam(tSentado_5 + .4, .17, .46, 62, 54, 0),                                   # el hilo rojo de una a otra
    cam(tNunca_5, .19, .45, 58, 54, 3),
    cam(tElphael_5 + .3, L["elphael"][0] + .006, L["elphael"][1] + .012, 19, 54, -6),   # Elphael
    cam(T5_V2[0], L["elphael"][0] + .006, L["elphael"][1] + .012, 17, 54, -8),
    cam(T5_V2[1], L["elphael"][0] + .006, L["elphael"][1] + .012, 16, 52, 6),
    cam(tRepud_5, L["elphael"][0] + .006, L["elphael"][1] + .011, 14, 50, 12),   # la mancha se extiende
    cam(T5_G1, .5, .2, 60, 58, 6),
]

HUD_T5 = [
    dict(tipo="aviso", t0=tDetalle_5 - .2, t1=tMesa_5, texto="El detalle", sub="que casi nadie vio"),
    dict(tipo="marcador", ancla="copia", t0=tMesa_5 + .1, t1=tMansion_5, titulo="Mesa Redonda", icono="table_of_lost_grace", lado="arriba", largo=45),
    dict(tipo="marcador", ancla="planta", t0=tMansion_5 + .1, t1=tSalas_5, titulo="Mansión fortificada", sub="Leyndell",
         icono="royal_capital", lado="arriba", largo=50),
    dict(tipo="mensaje", t0=tSalas_5 - .2, t1=tTrazado_5 + .5, lineas=["Las mismas salas"], xy=(960, 300)),
    dict(tipo="marcador", ancla="copia", t0=tTrazado_5 + .6, t1=tBiblio_5, titulo="El mismo trazado", lado="arriba", largo=45),
    dict(tipo="marcador", ancla="planta", t0=tBiblio_5 - .1, t1=tCuarto_5 - .2, titulo="La biblioteca", lado="abajo", largo=40),
    dict(tipo="marcador", ancla="copia", t0=tCuarto_5 - .1, t1=T5_V1[0], titulo="Su cuarto", lado="arriba", largo=40, color=ROJO),
    dict(tipo="marcador", ancla="planta", t0=T5_V1[1] + .1, t1=tSentado_5, titulo="Un muerto atado", sub="al final de la biblioteca",
         lado="arriba", largo=45, color=ROJO),
    dict(tipo="marcador", ancla="copia", t0=tSentado_5 + .1, t1=tDos_5, titulo="Él, sentado", sub="en la copia del cuarto", lado="abajo",
         largo=45, color=ROJO),
    dict(tipo="marcador", ancla="planta", t0=tReal_5 - .1, t1=tNunca_5 - .3, titulo="En el mundo real", sub="el muerto atado", lado="abajo",
         largo=45, color=ROJO),
    dict(tipo="mensaje", t0=tNunca_5 - .3, t1=tDos_5 - .1, lineas=["Como si no se hubiera movido nunca"], xy=(960, 300)),
    dict(tipo="zona", t=tElphael_5, texto="Elphael, Árbol Hierático"),
    dict(tipo="marcador", ancla="elphael5", t0=tMarg_5 - .2, t1=T5_V2[0], titulo="Refugio de los marginados", icono="elphael",
         lado="arriba", largo=55),
    dict(tipo="marcador", ancla="elphael5", t0=T5_V2[1] + .1, t1=T5_G1, titulo="Dos Maldiciones más", lado="arriba", largo=55, color=ROJO),
]

toma("T5_copia", T5_G0, T5_G1, capas_T5, camara_T5, hud=HUD_T5, sol=[-30, 38, 20], ambientacion=True, fondo="#0b0a09",
     desenfoque=[[T5_G0, 10], [tMansion_5 + .2, 5], [tSalas_5 + .3, 10], [tBiblio_5, 5], [tSentado_5 + .4, 10], [tElphael_5, 7],
                 [tRepud_5, 5], [T5_G1, 9]],
     estrella=["«Es una COPIA de la Mansión fortificada… las mismas salas» → en Leyndell se traza en oro la planta, sala por sala; una "
               "copia vuela en arco y cae sobre la Mesa Redonda y las dos se ponen blancas: coinciden → principio 1",
               "«está SENTADO en la copia de una habitación donde… dejó un muerto ATADO» → el cuarto se enciende rojo en las dos "
               "plantas y un hilo rojo en arco las une → principio 2",
               "«Fue a MATAR al único sitio que acogía a los repudiados» → desde los dos cadáveres una mancha de sangre se extiende por "
               "la losa dorada de Elphael → principio 4"])
VENTANAS["T5_copia"] = [[*T5_V1, "p4b_1: el cadáver atado a la silla al final de la biblioteca de la Mansión fortificada"],
                        [*T5_V2, "p4b_3: los dos cadáveres con la Maldición en Elphael"]]

# ======================================================================= T6_celda · p3_1 (desde «alcantarillas») → p3_2
# «Con la llave en la mano bajas a las alcantarillas de Leyndell, al Subsuelo de los marginados. Un laberinto de túneles, flores
#  que te duermen y augurios encerrados que nadie quiere ver. Al fondo, pasada una mano gigante enterrada, hay una celda.» ·
# «Dentro está su cuerpo. El de verdad. Dándose cabezazos contra la pared. Y en cuanto te acercas, grita.»
# (5 s después de la bisagra p4b→p3: a media explicación, §R64)
# DIRECCIÓN (18-dic, Gavilán): mapa ORIGINAL de Leyndell · «al SUBSUELO» = el papel se apaga y debajo se EXCAVA un laberinto de
#  túneles con borde verde de cloaca, pasillo a pasillo · «FLORES que te duermen» = flores moradas que laten en los callejones ·
#  «AUGURIOS encerrados» = ojos rojos · «Al FONDO» = la ruta dorada con chispa recorre el camino hasta la última esquina · ★
#  «hay una CELDA» = la puerta de hierro brota al final del laberinto, da dos golpes desde dentro y se abre con luz · VENTANA
#  «Dentro está su cuerpo… cabezazos contra la pared» = el clip real · «en cuanto te acercas, GRITA» = la cámara se pega a la
#  puerta abierta, destello rojo y polvo que sale de la celda · vuelta: el papel se vuelve a encender.
T6_G0, T6_G1 = W("p3_1", "alcantarillas") - .3, E("p3_2") + .4
LAB_ZH, LAB_W, LAB_H, LAB_N = L["plaza_pozo"], 10.0, 7.0, [7, 5]
CELDA_ZH = [LAB_ZH[0] + (LAB_W / 2 - LAB_W / LAB_N[0] / 2) / 100, LAB_ZH[1] + (LAB_H / 2 - LAB_H / LAB_N[1] / 2) / 94.55]
tLeyndell_6, tSubsuelo_6, tLaberinto_6, tFlores_6 = W("p3_1", "leyndell"), W("p3_1", "subsuelo"), W("p3_1", "laberinto"), W("p3_1", "flores")
tAugurios_6, tVer_6, tFondo_6, tMano_6, tCelda_6 = W("p3_1", "augurios"), W("p3_1", "ver"), W("p3_1", "fondo"), W("p3_1", "mano", 1), W("p3_1", "celda")
tDentro_6, tPared_6, tAcercas_6, tGrita_6 = W("p3_2", "dentro"), W("p3_2", "pared"), W("p3_2", "acercas"), W("p3_2", "grita")
T6_V1 = [round(tDentro_6 + .2, 2), round(tPared_6 + .5, 2)]
CELDA_ABRE_6 = tCelda_6 + .95

capas_T6 = [
    MAPA(oscuro=[[tSubsuelo_6 - .2, 0], [tSubsuelo_6 + .6, .45], [tGrita_6 + .3, .45], [T6_G1, .1]]),
    # el Subsuelo: un laberinto de túneles se excava bajo la capital
    dict(tipo="laberinto_zh", u=LAB_ZH[0], v=LAB_ZH[1], dy=.05, ancho=LAB_W, alto=LAB_H, celdas=LAB_N, t0=tSubsuelo_6, dibuja=2.8,
         tRuta=tFondo_6 - .2, ruta=4.0, tFlores=tFlores_6 - .1, tAugurios=tAugurios_6, t1=T6_G1 + 1, semilla=11, ancla="fondo"),
    # ★ «hay una CELDA»: la puerta brota al final, golpes desde dentro y se abre
    dict(tipo="puerta_celda", u=CELDA_ZH[0], v=CELDA_ZH[1], giro=0, ancho=.9, alto=1.6, t0=tCelda_6 - .35, abre=CELDA_ABRE_6,
         color="#4a4f57", brillo="#ff6a4a", ancla="celda", estrella=True),
    polvo(tCelda_6 - .35, .5, u=CELDA_ZH[0], v=CELDA_ZH[1], radio=.004, n=16, trozos=0, tam=.5, vel=.5, sube=.4, semilla=61),
    # «en cuanto te acercas, GRITA»
    polvo(tGrita_6 - .1, .8, u=CELDA_ZH[0], v=CELDA_ZH[1], radio=.006, n=50, trozos=6, tam=.7, vel=1.4, sube=1.0, color="#c84a3a",
          op=.7, semilla=62),
    luz_flash(tGrita_6, CELDA_ZH, color="#ff2a1a", pico=140, y=1.5),
]

camara_T6 = [
    cam(T6_G0, L["leyndell"][0], L["leyndell"][1] + .01, 44, 56, 6),                 # «las alcantarillas de Leyndell»
    cam(tSubsuelo_6 + .3, LAB_ZH[0], LAB_ZH[1] + .012, 26, 62, 4),                  # el Subsuelo se excava
    cam(tLaberinto_6 + .6, LAB_ZH[0] + .004, LAB_ZH[1] + .014, 20, 64, 0),
    cam(tVer_6, LAB_ZH[0] + .006, LAB_ZH[1] + .016, 18, 60, -6),
    cam(tMano_6, CELDA_ZH[0] - .012, CELDA_ZH[1] + .004, 13, 56, -10),             # sigue la ruta al fondo
    cam(tCelda_6 + .3, CELDA_ZH[0], CELDA_ZH[1] - .006, 11, 50, -4),                 # la celda
    cam(T6_V1[0], CELDA_ZH[0], CELDA_ZH[1] - .006, 10, 50, -2),
    cam(T6_V1[1], CELDA_ZH[0], CELDA_ZH[1] - .006, 10, 50, -2),
    cam(tGrita_6 + .2, CELDA_ZH[0], CELDA_ZH[1] - .006, 8.5, 48, 2),               # «grita»: pegada a la puerta
    cam(T6_G1, LAB_ZH[0] + .01, LAB_ZH[1] + .016, 22, 58, 4),                      # vuelta al papel
]

HUD_T6 = [
    dict(tipo="zona", t=T6_G0, texto="Leyndell, capital real"),
    dict(tipo="zona", t=tSubsuelo_6 + .2, texto="Subsuelo de los marginados"),
    dict(tipo="marcador", ancla="fondo", t0=tFlores_6 - .1, t1=tAugurios_6, titulo="Flores que te duermen", lado="arriba", largo=40),
    dict(tipo="marcador", ancla="fondo", t0=tAugurios_6 + .1, t1=tFondo_6, titulo="Augurios encerrados", lado="arriba", largo=40, color=ROJO),
    dict(tipo="marcador", ancla="fondo", t0=tMano_6 - .1, t1=tCelda_6 - .4, titulo="La mano gigante enterrada", lado="abajo", largo=40),
    dict(tipo="marcador", ancla="celda", t0=tCelda_6 + .1, t1=T6_V1[0], titulo="La celda", lado="arriba", largo=40, color=ROJO),
    dict(tipo="marcador", ancla="celda", t0=T6_V1[1] + .1, t1=T6_G1, titulo="Su cuerpo", sub="el de verdad", lado="arriba", largo=40, color=ROJO),
]

toma("T6_celda", T6_G0, T6_G1, capas_T6, camara_T6, hud=HUD_T6, sol=[-25, 34, 30], ambientacion=True, fondo="#0b0a09",
     desenfoque=[[T6_G0, 9], [tSubsuelo_6 + .3, 6], [tCelda_6 + .3, 3], [tGrita_6 + .2, 3], [T6_G1, 8]],
     estrella=["«Un LABERINTO de túneles… Al FONDO… hay una CELDA» → bajo Leyndell se excava un laberinto pasillo a pasillo, la ruta "
               "dorada lo recorre hasta la última esquina y ahí brota la puerta de la celda, que da dos golpes desde dentro y se abre "
               "→ principio 4 (lo escondido se destapa)"])
VENTANAS["T6_celda"] = [[*T6_V1, "p3_2: el cuerpo del Zampaheces en su celda dándose cabezazos contra la pared"]]

# ======================================================================= T7_trasno · p2_1 → p2_2
# «En Liurnia, en la Cabaña del marisquero, hay un tipo grandote con una máscara de hierro. Te vende Gambones cocidos y Cangrejos
#  cocidos. Le dicen el Granuja, y su nombre es Trasno Terrible. Es un ladrón, un preso, un tramposo. Y es de los personajes más
#  queridos del juego.» · «Si le compras gambones, Trasno se muda. Termina en las Afueras de la capital, junto al foso de la
#  muralla de Leyndell. Ahí sigue vendiendo su marisco. Y si le preguntas, te cuenta algo que no le contó a nadie.»
# DIRECCIÓN (18-dic, Gavilán): mapa ORIGINAL de Liurnia · «la CABAÑA del marisquero» sube en losa · pegatinas: Trasno con su
#  máscara, los Gambones y los Cangrejos cocidos · VENTANA «un ladrón, un preso, un tramposo… de los más queridos» = clip real
#  de Trasno · ★ «Trasno SE MUDA» = sus pisadas de bota de hierro se estampan una tras otra desde la cabaña, cruzan Liurnia y
#  suben hasta el foso de la capital · «sigue vendiendo su MARISCO» = brota su olla sobre brasas con vapor y gambones · «te
#  cuenta algo que no le contó a NADIE» = letrero y la cámara se acerca a la olla (y de ahí al clip del hilo).
T7_G0, T7_G1 = F("p2_1") - .2, E("p2_2") + .4
CAB_ZH, FOSO_ZH = L["cabana_marisquero"], L["foso_exterior"]
MUDANZA_ZH = [CAB_ZH, [.25, .545], [.29, .48], [.335, .425], [.375, .39], [.405, .365], FOSO_ZH]
tLiurnia_7, tCabana_7, tGrandote_7, tGamb_7 = W("p2_1", "liurnia"), W("p2_1", "cabana"), W("p2_1", "grandote"), W("p2_1", "gambones")
tCangr_7, tGranuja_7, tLadron_7, tQueridos_7 = W("p2_1", "cangrejos"), W("p2_1", "granuja"), W("p2_1", "ladron"), W("p2_1", "queridos")
tCompras_7, tMuda_7, tAfueras_7, tFoso_7 = W("p2_2", "compras"), W("p2_2", "muda"), W("p2_2", "afueras"), W("p2_2", "foso")
tAhi_7, tMarisco_7, tPreguntas_7, tNadie_7 = W("p2_2", "ahi"), W("p2_2", "marisco"), W("p2_2", "preguntas"), W("p2_2", "nadie")
T7_V1 = [round(tLadron_7 - .7, 2), round(tCompras_7 - .5, 2)]

capas_T7 = [
    MAPA(),
    *LOSA(ovalo(CAB_ZH, .022, .02), [(tCabana_7 - .2, tMuda_7 + 1.5)], elev=.7, ancla="cabana"),
    *LOSA(ovalo(FOSO_ZH, .024, .018, giro=-10), [(tAfueras_7 - .1, T7_G1 - .3)], elev=.6, ancla="foso"),
    # ★ «Trasno SE MUDA»: sus pisadas cruzan Liurnia hasta el foso de la capital; ahí brota su olla
    dict(tipo="huellas_zh", estrella=True, ruta=MUDANZA_ZH, t0=tMuda_7 - .2, dur=3.4, paso=2.8, tam=2.4, color="#f6e7c1", tOlla=tFoso_7 + .1,
         escala=1.6, t1=T7_G1 + 1, ancla="olla", semilla=9),
    polvo(tFoso_7 + .1, .6, u=FOSO_ZH[0], v=FOSO_ZH[1], radio=.006, n=24, trozos=0, tam=.6, vel=.6, sube=.5, semilla=71),
]

camara_T7 = [
    cam(T7_G0, .22, .57, 46, 56, -6),                                          # «En Liurnia»
    cam(tCabana_7 + .3, CAB_ZH[0], CAB_ZH[1] + .012, 18, 54, -10),             # la cabaña
    cam(tGranuja_7, CAB_ZH[0], CAB_ZH[1] + .012, 16, 54, -14),
    cam(T7_V1[0], CAB_ZH[0], CAB_ZH[1] + .012, 15, 54, -16),
    cam(T7_V1[1], .31, .49, 56, 58, -4),                                       # vuelve del clip: la ruta entera
    cam(tFoso_7 - .3, .36, .43, 52, 58, 4),                                    # las pisadas llegan
    cam(tAhi_7 + .2, FOSO_ZH[0], FOSO_ZH[1] + .012, 13, 52, 10),               # el foso: la olla
    cam(tPreguntas_7, FOSO_ZH[0], FOSO_ZH[1] + .01, 9, 50, 14),
    cam(T7_G1, FOSO_ZH[0], FOSO_ZH[1] + .009, 7, 48, 18),                      # se pega a la olla (al clip)
]

HUD_T7 = [
    dict(tipo="zona", t=T7_G0, texto="Liurnia de los Lagos"),
    dict(tipo="marcador", ancla="cabana", t0=tCabana_7 + .1, t1=tGrandote_7 - .2, titulo="Cabaña del marisquero", lado="arriba", largo=45),
    dict(tipo="pegatina", ruta="pegatinas/trasno.png", xy=(1450, 480), anc="cm", t0=tGrandote_7 - .2, t1=tGranuja_7 + 3.0, tam=330, giro=3,
         titulo="Máscara de hierro"),
    dict(tipo="pegatina", ruta="pegatinas/gambones.png", xy=(470, 470), anc="cm", t0=tGamb_7 - .2, t1=tGranuja_7 - .3, tam=230, giro=-5,
         titulo="Gambones cocidos"),
    dict(tipo="pegatina", ruta="pegatinas/cangrejos.png", xy=(520, 760), anc="cm", t0=tCangr_7 - .2, t1=tGranuja_7 - .3, tam=210, giro=4,
         titulo="Cangrejos cocidos"),
    dict(tipo="aviso", t0=tGranuja_7 - .2, t1=T7_V1[0], texto="Trasno Terrible", sub="el Granuja"),
    dict(tipo="marcador", ancla="cabana", t0=T7_V1[1] + .1, t1=tAfueras_7, titulo="Se muda", lado="arriba", largo=45),
    dict(tipo="zona", t=tAfueras_7, texto="Afueras de la capital"),
    dict(tipo="marcador", ancla="foso", t0=tFoso_7 + .2, t1=tAhi_7 + .1, titulo="Foso de la muralla", sub="Leyndell", lado="arriba", largo=50),
    dict(tipo="marcador", ancla="olla", t0=tAhi_7 + .3, t1=tPreguntas_7 - .2, titulo="Sigue vendiendo marisco", lado="arriba", largo=40),
    dict(tipo="mensaje", t0=tPreguntas_7, t1=T7_G1, lineas=["Algo que no le contó a nadie"], xy=(960, 300)),
]

toma("T7_trasno", T7_G0, T7_G1, capas_T7, camara_T7, hud=HUD_T7, sol=[35, 40, -20], ambientacion=True, fondo="#0b0a09",
     desenfoque=[[T7_G0, 9], [tCabana_7 + .3, 6], [T7_V1[1], 10], [tAhi_7 + .2, 5], [T7_G1, 3]],
     estrella=["«Trasno SE MUDA» → sus pisadas de bota de hierro se estampan una tras otra desde la Cabaña del marisquero, cruzan "
               "Liurnia y suben hasta el foso de la capital, donde brota su olla de marisco con vapor → principio 2"])
VENTANAS["T7_trasno"] = [[*T7_V1, "p2_1: Trasno Terrible (el Granuja) en la Cabaña del marisquero"]]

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

