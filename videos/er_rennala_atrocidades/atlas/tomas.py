# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de «5 atrocidades de RENNALA que ignoraste» (Runa Caída, 19-dic-2026; sesión Gavilán).
Mecanismo copiado de videos/er_zampaheces_atrocidades/atlas/tomas.py (helpers F/E/W, toma() con paso a local, CONTRATO DEL
HUD, hud.py, preparar_er.py, sfx_tomas.py); las FORMAS son nuevas (capas `_rn` en nucleo/atlas3d/atlas.js; §R51/§R58: nada de
Lugares, Midra, Bayle ni Zampaheces se repite). Receta §R73 para ER: estilo_atlas3d §12. Atlas 20-30 % y al INICIO (§R64).
Clips reales en VENTANAS (U13). PAPEL = el MAPA ORIGINAL de las Tierras Intermedias (tecla M): `ti_mundo_8k.jpg` (8192 × 7745),
orientación original (giro ≤ ±35°). Lugares MEDIDOS en `_medir/lugares_rn.json` (los ⚠ cruzados con Fextralife).
  PYTHONUTF8=1 python videos/er_rennala_atrocidades/atlas/tomas.py   → atlas/tomas/*.json + _lista.json + _hud.json + _ventanas.json
  PYTHONUTF8=1 python nucleo/atlas3d/chequeo.py videos/er_rennala_atrocidades/atlas/tomas --canal runa_caida
  python nucleo/atlas3d/turno.py --yo er_rennala_atrocidades "python -X utf8 nucleo/atlas3d/render.py videos/er_rennala_atrocidades/atlas/tomas/<n>.json videos/er_rennala_atrocidades/atlas/render/<n>.mp4"
  python -X utf8 videos/er_rennala_atrocidades/atlas/hud.py [<n> …] [--cuadros]  → atlas/final/<n>.mp4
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
R = "/videos/er_rennala_atrocidades"
W_, H_ = 1920, 1080

_TLP = os.environ.get("RN_TL") or os.path.join(V, "timeline.json")   # RN_TL = timeline provisional de _pruebas (solo para cuadros)
TL = json.load(open(_TLP, encoding="utf-8")) if os.path.exists(_TLP) else {"escenas": []}
FR = {f["key"]: f for e in TL["escenas"] for f in e.get("frases", [])}
ESC = {e["id"]: e for e in TL["escenas"]}
_LP = os.path.join(AQUI, "_medir", "lugares_rn.json")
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
        for k in ("t0", "t1", "t", "tPara", "tHuye", "rojo", "tIn", "tAtaca", "tHuyeI", "tFin", "invierte", "huida", "tRompe", "tAtrapa", "tGuia", "tLlega", "abre", "brote", "tCopia", "tRoja", "tHilo", "tRuta", "tFlores", "tAugurios", "tOlla", "tDeja", "tOlvido", "tRetrato", "tBaja", "tCae", "tLlave"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in list(c):                                   # 20-dic: TODO tiempo con nombre tXxx (tJuntas, tSepara, tUnge…) a local
            if re.match(r"^t[A-Z]", k) and k not in ("tLlave", "tDeja", "tOlvido", "tRetrato", "tBaja", "tCae", "tPara", "tHuye", "tIn", "tAtaca",
                    "tHuyeI", "tFin", "tRompe", "tAtrapa", "tGuia", "tLlega", "tCopia", "tRoja", "tHilo", "tRuta", "tFlores", "tAugurios", "tOlla") \
                    and isinstance(c[k], (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("puntos", "uno"):                         # tiempos anidados (espectros_rn, cascos_rn)
            if isinstance(c.get(k), dict):
                c[k] = loc(c[k])
            elif isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], dict):
                c[k] = [loc(x) for x in c[k]]
        for k in ("relieve", "pinturaK", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "brilloK", "oscuro", "zoom",
                  "focoK", "sat", "avance", "k"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        for k in ("crecer", "golpes", "rayos", "atar"):
            if c.get(k):
                c[k] = [round(x - g0, 3) for x in c[k]]
        for k in ("cielo", "niebla"):                       # ambiente: claves anidadas (op, densidad)
            if isinstance(c.get(k), dict):
                c[k] = loc(c[k])
        if isinstance(c.get("densidad"), list) and c["densidad"] and isinstance(c["densidad"][0], list):
            c["densidad"] = [[round(a - g0, 3), b] for a, b in c["densidad"]]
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


def cam(t, u, v, dist, incl, giro=0, **kw):
    """`y` = altura a la que mira (cámara a ras que mira arriba, §12.2-6); `fov`."""
    return dict(t=round(t, 3), u=u, v=v, dist=dist, incl=incl, giro=giro, **kw)


def anclas(**kw):
    """id → [u, v, alto] (alto por defecto .6) para los marcadores del HUD (`.anclas.json` del render)."""
    return {k: [v[0], v[1], v[2] if len(v) > 2 else .6] for k, v in kw.items()}


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=round(t0, 3), dur=dur, **kw)


def LOSA(pol, tramos, elev=.8, grosor=.45, brillo=ORO_VIVO, ancla=None, tinte=None, tinteK=None, **kw):
    """la zona que nombra la voz sube en losa con GLOW dorado en cada (t_sube, t_baja) — t_baja None = hasta el final."""
    E_, S_, O_ = [], [], []
    pc = kw.pop("polvoColor", "#b8a37a")
    for a, b in tramos:
        E_ += [[a, 0], [a + .8, elev]]; S_ += [[a - .1, 0], [a + .35, 1]]; O_ += [[a - .1, 0], [a, 1]]
        if b is not None:
            E_ += [[b, elev], [b + .7, 0]]; S_ += [[b + .5, 1], [b + 1.1, 0]]; O_ += [[b + .55, 1], [b + .72, 0]]
    c = dict(tipo="losa", poligono=pol, tinteK=.02, grosor=grosor, elev=E_, sale=S_, op=O_, brillo=brillo, brilloAncho=kw.pop("brilloAncho", 1.1),
             canto=kw.pop("canto", "#2a1e10"), recibeSombra=False, **kw)   # 20-dic: con sol bajo la losa se hacía sombra a sí misma = anillos punteados negros
    if tinte:
        c["tinte"] = tinte
    if tinteK is not None:
        c["tinteK"] = tinteK
    if ancla:
        c["ancla"] = ancla
    out = [c]
    for a, _ in tramos:
        out.append(polvo(a, .8, poligono=pol, n=34, trozos=0, tam=.7, vel=.6, sube=.5, color=pc, semilla=int(a * 7) % 97))
    return out


def ZPOL(z):
    """contorno REAL de la zona (u,v de ti_mundo_8k) que dejó preparar_er.py en dio/<z>_pol.json."""
    return json.load(open(os.path.join(AQUI, "dio", z + "_pol.json")))


CAJAS = {"academia": [.158, .502, .238, .572]}      # z → [u0, v0, u1, v1] de preparar_er.py (la MISMA en la capa diorama)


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

# ======================================================================= T1_gancho · intro_2 + introb_0
# «Uno de ellos acabó en un CEMENTERIO, detrás de la CASA DE LA REINA. Y lo que DEJÓ junto a las LÁPIDAS explica por qué los
#  demás ya no se ACUERDAN de nada.» · «Hoy, cinco atrocidades de RENNALA, Reina de la LUNA LLENA. La señora de la ACADEMIA de
#  Raya Lucaria, en LIURNIA de los Lagos. La que casi todos recuerdan como una MADRE triste, SENTADA entre sus LIBROS.»
# DIRECCIÓN (19-dic, Gavilán): intro_0/intro_1 (la lágrima, el menú del renacer) = clips y MG del hilo, antes de la toma. La
#  toma entra por la Mesa de la Gracia Perdida (el papel TI sobre la madera, el borde oeste a la vista) y se lanza a Liurnia ·
#  «un CEMENTERIO» = ★ las lápidas BROTAN del suelo una a una, torcidas, tras la Mansión de Caria · «la CASA DE LA REINA» = la
#  mansión sube en losa con filo lunar · «lo que DEJÓ junto a las lápidas» = una gota plateada se enciende junto a una lápida
#  (sin nombre: el guion lo destapa en el n.º 1) · ★ «ya no se ACUERDAN de nada» = a cada lápida se le BORRA el epitafio y sus
#  letras se despegan, suben en espiral y se deshacen en polvo azul · VENTANA «Hoy, cinco atrocidades de…» = clip real ·
#  cámara a ras al sur de la Academia mirando al norte: ★ «Reina de la LUNA LLENA» = la luna llena SALE por el horizonte sobre
#  la casa de Caria · «ACADEMIA de Raya Lucaria» = losa con filo azul · «LIURNIA de los Lagos» = la niebla del lago sube ·
#  ★ «una MADRE triste» = la cara de la luna se FUNDE con Rennala sentada con su huevo · ★ «SENTADA entre sus LIBROS» = los
#  libros de la Gran Biblioteca despegan y orbitan la Academia · vuelta: la luna baja y se encoge hasta el ícono de Raya
#  Lucaria, los libros caen.
T1_G0, T1_G1 = F("intro_2") - .3, E("introb_0") + 2.3      # +2 s: la luna aterriza cuando la voz ya acabó
CEM_RN, CASA_RN, ACAD_RN = [L["cementerio_caria"][0] - .003, L["cementerio_caria"][1]], L["mansion_caria"], L["raya_lucaria"]
LUNA_UV = [.191, .478]                                              # la luna BROTA del lago, entre la Academia y Caria (al norte de la Academia)
LAGO_RN = [.214, .515]                                              # el lago de Liurnia al este de la Academia (marcador «Liurnia»)
tCem_1, tCasa_1, tReina_1, tDejo_1 = W("intro_2", "cementerio"), W("intro_2", "casa"), W("intro_2", "reina"), W("intro_2", "dejo")
tLapidas_1, tDemas_1, tAcuerdan_1 = W("intro_2", "lapidas"), W("intro_2", "demas"), W("intro_2", "acuerdan")
tHoy_1, tRennala_1, tReinaL_1, tLuna_1 = W("introb_0", "hoy"), W("introb_0", "rennala"), W("introb_0", "reina"), W("introb_0", "luna")
tAcad_1, tLiurnia_1, tMadre_1, tSentada_1, tLibros_1 = (W("introb_0", "academia"), W("introb_0", "liurnia"), W("introb_0", "madre"),
                                                        W("introb_0", "sentada"), W("introb_0", "libros"))
T1_V1 = [round(E("intro_2") - .15, 2), round(tRennala_1 - .1, 2)]
tBaja_1 = E("introb_0") - .2

POL_CASA_RN = ovalo([.2, .407], .017, .014, giro=-28)      # la mansión; el cementerio queda FUERA, al oeste
POL_ACAD_RN = ovalo([ACAD_RN[0] - .001, ACAD_RN[1] - .002], .021, .019, n=48)   # óvalo liso (el contorno recortado del diorama hacía «cristales»)

capas_T1 = [
    MAPA(oscuro=[[T1_G0, .18], [tCem_1 + .4, .12], [T1_V1[0], .12], [T1_V1[1], .25], [tMadre_1, .32], [T1_G1, .2]]),
    dict(tipo="ambiente", cielo=dict(arriba="#0f1626", abajo="#4f5f78", op=[[T1_G0, 0], [tCem_1, .6], [T1_V1[1], .95], [T1_G1, .95]]),
         niebla=dict(color="#7d8ea4", densidad=[[T1_G0, .002], [tCem_1 + .5, .009], [T1_V1[0], .009], [T1_V1[1], .004],
                                                [tLiurnia_1 - .2, .004], [tLiurnia_1 + 1.2, .011], [T1_G1, .008]])),
    # ★ «un CEMENTERIO… las LÁPIDAS… ya no se ACUERDAN de nada»
    dict(tipo="lapidas_rn", estrella=True, u=CEM_RN[0], v=CEM_RN[1], n=7, radio=1.05, alto=.8, giro=-15, t0=tCem_1 - .05, cada=.11,
         tDeja=tDejo_1 + .05, junto="sur", tOlvido=tDemas_1 - .1, t1=T1_V1[1], ancla="cem", semilla=31),
    polvo(tCem_1 + .1, 1.1, poligono=circulo(CEM_RN, .014), n=40, trozos=0, tam=.5, vel=.5, sube=.45, color="#8f8a80", semilla=5),
    dict(tipo="luz", xyz=[round((CEM_RN[0] - .5) * 100, 2), 2.2, round((CEM_RN[1] - .5) * DV, 2)], color="#9fc4ff", dist=7, decae=1.5,
         intensidad=[[tCem_1, 0], [tCem_1 + .8, 4], [T1_V1[0], 4], [T1_V1[0] + .3, 0]]),
    # «detrás de la CASA DE LA REINA»: la Mansión de Caria sube con filo lunar
    *LOSA(POL_CASA_RN, [(tCasa_1 - .05, T1_V1[0] + .2)], elev=.22, grosor=.16, brillo="#86aef0", brilloAncho=.7, ancla="casa"),
    # «la ACADEMIA de Raya Lucaria»
    *LOSA(POL_ACAD_RN, [(tAcad_1 - .1, T1_G1 - 1.5)], elev=.4, grosor=.25, brillo="#9fc4ff", brilloAncho=1.2, ancla="acad"),
    # ★ «Reina de la LUNA LLENA… una MADRE triste»: la luna sale y su cara se funde con Rennala; al final baja al ícono
    dict(tipo="luna_rn", estrella=True, u=LUNA_UV[0], v=LUNA_UV[1], alto=3.4, radio=2.7, t0=tReinaL_1 - .4, sube=2.0,
         tRetrato=tMadre_1 - .05, tBaja=tBaja_1, a=ACAD_RN, dur=1.35, imagen=f"{R}/atlas/fotos/rennala_luna.jpg"),
    # ★ «SENTADA entre sus LIBROS»: los libros de la Gran Biblioteca despegan y orbitan la Academia; caen con la luna
    dict(tipo="libros_rn", estrella=True, u=ACAD_RN[0], v=ACAD_RN[1], n=12, radio=2.2, alto=1.9, tam=1.15, t0=tSentada_1 - .1, cada=.05,
         tCae=tBaja_1 + 1.15, t1=T1_G1 - .9, semilla=57),
    # «LIURNIA de los Lagos»: la niebla del lago sube alrededor de la Academia
    dict(tipo="niebla", poligono=ovalo([ACAD_RN[0] + .006, ACAD_RN[1] - .01], .05, .04), n=26, tam=3.2, alto=.7, color="#a9b9cc",
         deriva=[.0005, -.0002], semilla=8, op=[[tLiurnia_1 - .2, 0], [tLiurnia_1 + 1.0, .32], [tMadre_1 - .3, .32], [tMadre_1 + .5, .12], [T1_G1, .12]]),
    nova(tBaja_1 + 1.2, ACAD_RN, radio=1.8, color="#b9d2ff", intensidad=34),
    polvo(tBaja_1 + 1.15, .3, poligono=circulo(ACAD_RN, .016), n=40, trozos=0, tam=.6, vel=.7, sube=.5, color="#c7d6ee", vida=.55, semilla=11),
    luz_flash(tBaja_1 + 1.2, ACAD_RN, color="#cfe0ff", pico=160, y=3),
]

camara_T1 = [
    cam(T1_G0, .235, .44, 34, 62, -6),                                    # entrada: Liurnia en el papel, de lejos
    cam(tCem_1 + .25, CEM_RN[0] + .002, CEM_RN[1] + .004, 14, 52, -16),    # «un CEMENTERIO»: brotan las lápidas
    cam(tCasa_1 + .3, CEM_RN[0] + .006, CEM_RN[1] + .003, 18, 50, -30),    # «la CASA de la reina»: la mansión entra a la derecha
    cam(tDejo_1 + .3, CEM_RN[0] + .001, CEM_RN[1] + .002, 7.5, 47, -20),   # «lo que DEJÓ»: la gota junto a la lápida
    cam(tDemas_1 + .2, CEM_RN[0], CEM_RN[1] + .001, 8.5, 46, -12, y=.8),   # «los demás ya no se acuerdan»: las letras suben
    cam(T1_V1[0], CEM_RN[0], CEM_RN[1] + .001, 10, 47, -8, y=1.1),
    cam(T1_V1[1], ACAD_RN[0] - .001, ACAD_RN[1] - .016, 26, 48, -4, y=.8), # (tras el clip) la Academia abajo, el lago al norte
    cam(tLuna_1 + .5, ACAD_RN[0] - .002, ACAD_RN[1] - .024, 22, 46, -6, y=1.6),   # «LUNA LLENA»: brota del lago
    cam(tAcad_1 + .3, ACAD_RN[0] - .001, ACAD_RN[1] - .018, 20, 47, -8, y=1.2),
    cam(tLiurnia_1 + .5, ACAD_RN[0] + .004, ACAD_RN[1] - .016, 22, 49, -14, y=1.0),   # «LIURNIA de los lagos»: deriva, sube la niebla
    cam(tMadre_1 + .3, (LUNA_UV[0] + ACAD_RN[0]) / 2, (LUNA_UV[1] + ACAD_RN[1]) / 2 + .01, 21, 47, -8, y=2.2),  # «una MADRE triste»: la luna de cerca, ya es ella
    cam(tLibros_1 + .2, ACAD_RN[0] - .001, ACAD_RN[1] - .024, 22, 48, -5, y=1.8),  # «entre sus LIBROS»: orbitan la Academia
    cam(tBaja_1 + 1.0, ACAD_RN[0], ACAD_RN[1] - .01, 23, 52, -2),         # la luna baja al ícono
    cam(T1_G1, ACAD_RN[0], ACAD_RN[1] + .002, 18, 58, 0),                  # vuelta al mapa sin corte
]

HUD_T1 = [
    dict(tipo="zona", t=tCasa_1 + .1, texto="Mansión de los Caria"),
    dict(tipo="marcador", ancla="cem", t0=tCem_1 + .35, t1=tCasa_1 + .1, titulo="Un cementerio", sub="detrás de la casa", lado="arriba",
         largo=55),
    dict(tipo="marcador", ancla="casa", t0=tCasa_1 + .5, t1=tDejo_1 - .1, titulo="Mansión de los Caria", sub="la casa de la reina",
         icono="caria_manor", lado="arriba", largo=50),
    dict(tipo="marcador", ancla="cem", t0=tLapidas_1 + .1, t1=tDemas_1 - .1, titulo="Lo que dejó", lado="abajo", largo=45, color=LUNA),
    dict(tipo="aviso", t0=tRennala_1 - .05, t1=tAcad_1 - .25, texto="Cinco atrocidades", sub="de Rennala"),
    dict(tipo="zona", t=tLuna_1 - .4, texto="Liurnia de los Lagos"),      # la luna ya sale del lago de Liurnia (antes seguía «Mansión»)
    dict(tipo="marcador", ancla="luna", t0=tLuna_1 + .3, t1=tAcad_1 - .1, titulo="Reina de la Luna Llena", lado="abajo", largo=40, color=LUNA),
    dict(tipo="marcador", ancla="acad", t0=tAcad_1 + .2, t1=tLiurnia_1 - .1, titulo="Academia de Raya Lucaria", icono="raya_lucaria",
         lado="arriba", largo=50),
    dict(tipo="marcador", ancla="lago", t0=tLiurnia_1 + .3, t1=tMadre_1 - .1, titulo="Liurnia de los Lagos", sub="el lago", lado="abajo",
         largo=40, color=LUNA),
    dict(tipo="marcador", ancla="luna", t0=tMadre_1 + .6, t1=tBaja_1, titulo="Rennala", sub="la madre triste", lado="abajo", largo=40, color=LUNA),
    dict(tipo="marcador", ancla="acad", t0=tBaja_1 + 1.3, t1=T1_G1, titulo="Raya Lucaria", icono="raya_lucaria", lado="arriba", largo=45),
]

toma("T1_gancho", T1_G0, T1_G1, capas_T1, camara_T1, hud=HUD_T1, sol=[-35, 42, 48], ambientacion=True, fondo="#0b0a09",
     anclas=anclas(cem=[*CEM_RN, 1.4], casa=[*CASA_RN, .9], acad=[*ACAD_RN, 1.0], luna=[*LUNA_UV, 1.6], lago=[*LAGO_RN, .3]),   # luna: el rótulo va DEBAJO del disco (encima tapaba la luna blanca)
     desenfoque=[[T1_G0, 10], [tCem_1 + .3, 5], [tDejo_1 + .3, 4], [T1_V1[0], 5], [T1_V1[1], 5], [tLuna_1 + .5, 3], [tMadre_1, 2],
                 [tLibros_1 + .2, 3], [T1_G1, 8]],
     estrella=["«lo que dejó junto a las LÁPIDAS explica por qué los demás ya no se ACUERDAN de nada» → un cementerio brota tras "
               "la Mansión de Caria; a cada lápida se le borra el epitafio y sus letras se despegan, suben en espiral y se deshacen "
               "en polvo azul → principio 2 (el verbo le pasa al objeto)",
               "«Reina de la LUNA LLENA… una MADRE triste» → la luna llena sale por el horizonte sobre Caria y su cara se funde "
               "con Rennala sentada con su huevo; al cerrar baja y se encoge hasta el ícono de Raya Lucaria → principio 1",
               "«SENTADA entre sus LIBROS» → los libros de la Gran Biblioteca despegan y orbitan la Academia, aleteando, y caen "
               "de golpe cuando la luna aterriza → principio 1"])
VENTANAS["T1_gancho"] = [[*T1_V1, "introb_0: «Hoy, cinco atrocidades de…»: clip real de Rennala (Gran Biblioteca)"]]

# ======================================================================= T2_academia · p5_1 + p5_2 (clip) + p5_3 + p5_4
# «La ACADEMIA de Raya Lucaria es la escuela de hechiceros más importante de las TIERRAS INTERMEDIAS. Un CASTILLO de piedra
#  azul en medio de un LAGO, con una LUNA enorme detrás. Entras con una LLAVE robada, cruzas los TEJADOS, peleas contra el
#  lobo rojo, y al final de todo la ENCUENTRAS a ella.» · (p5_2 = clip de la fase 2) · «Si la VENCES, su RECUERDO se canjea
#  por ese mismo hechizo, la LUNA LLENA de Rennala. Y su descripción cuenta, en una sola línea, cómo llegó al poder.» · «La
#  reina Rennala descubrió esta cautivadora LUNA cuando era joven y, más tarde, acabó HECHIZANDO toda la ACADEMIA.»
# DIRECCIÓN (20-dic, Gavilán): p5_0 = tarjeta del hilo · la toma abre sobre Liurnia en papel · «ACADEMIA» = marcador con su
#  ícono y un pulso azul en la isla · «hechiceros» = nova azul · «TIERRAS INTERMEDIAS» = la cámara se aleja al mapa · «un
#  CASTILLO de piedra azul» = SOLO la isla de la Academia BROTA del lago en acantilado (diorama, bosque gris azul de Liurnia) y
#  la cámara baja a ras · ★ «en medio de un LAGO, con una LUNA enorme detrás» = el camino de luna se enciende en el agua desde
#  el pie del castillo hacia la cámara (la luna detrás, fuera de cuadro, la delata su reflejo) · ★ «una LLAVE robada» = el velo
#  azul que sella la puerta sur; la llave de brillo llega volando, gira en la cerradura y el velo se deshace en motas · «cruzas
#  los TEJADOS» = ruta punteada por los tejados hasta la Gran Biblioteca · VENTANA «peleas contra el lobo rojo» · ★ «la
#  ENCUENTRAS a ella» = un remolino de estrellas baja sobre la Gran Biblioteca y se condensa en Rennala de pie · VENTANA p5_2
#  (fase 2, clip) · «si la VENCES» = Rennala se deshace en estrellas · «su RECUERDO… la LUNA LLENA» = fichas 2D (recuerdo →
#  hechizo) · VENTANA «su descripción cuenta» (clip del hechizo) · «esta cautivadora LUNA» = vuelve el camino de luna · ★
#  «HECHIZANDO toda la ACADEMIA» = la isla vuelve a subir y una ola de luz lunar con runas la cubre entera; cada torre se
#  enciende cuando la alcanza → corte al MG del hilo (p5_5). Esquina de arriba a la derecha LIBRE de 149 a 158 (ficha de cita).
T2_G0, T2_G1 = E("p5_0") + .05, E("p5_4") + .35
BIB_RN, PSUR_RN = L["gran_biblioteca"], L["puerta_academia_sur"]
ORILLA_RN = [.197, .568]                                            # pie sur de la isla, donde empieza el camino de luna
TORRES_RN = [BIB_RN, [.199, .546], [.187, .536], [.204, .533], [.191, .548], [.2, .524]]
TEJADOS_RN = [PSUR_RN, [.202, .548], [.199, .543], [.197, .537], [.195, .532], BIB_RN]
tAcad_2, tHech_2, tTierras_2, tCastillo_2 = W("p5_1", "academia"), W("p5_1", "hechiceros"), W("p5_1", "tierras"), W("p5_1", "castillo")
tLago_2, tLuna_2, tLlave_2, tTejados_2 = W("p5_1", "lago"), W("p5_1", "luna"), W("p5_1", "llave"), W("p5_1", "tejados")
tLobo_2, tFinal_2, tEncuentras_2 = W("p5_1", "peleas"), W("p5_1", "final"), W("p5_1", "encuentras")
tVences_2, tRecuerdo_2, tLunaLl_2, tDescr_2, tPoder_2 = (W("p5_3", "vences"), W("p5_3", "recuerdo"), W("p5_3", "luna"), W("p5_3", "su", 1),
                                                         W("p5_3", "poder"))
tDescubrio_2, tLuna4_2, tHechizando_2, tAcad4_2 = W("p5_4", "descubrio"), W("p5_4", "luna"), W("p5_4", "hechizando"), W("p5_4", "academia")
T2_V1 = [round(tLobo_2 - .15, 2), round(tFinal_2 - .25, 2)]                       # lobo rojo
T2_V2 = [round(F("p5_2") - .1, 2), round(E("p5_2") + .15, 2)]                     # fase 2 (luna llena)
T2_V3 = [round(tDescr_2 - .1, 2), round(tPoder_2 + .05, 2)]                       # el hechizo / su descripción
# 20-dic (revisor ✗): a relieve 1 la isla era un cilindro-chimenea; el tope es .55 (roca baja con acantilado, la MISMA isla
# toda la toma) y baja al papel antes del corte
REL_2 = [[tTierras_2 - .2, 0], [tCastillo_2 + .9, .55], [T2_V1[0] + .3, .55], [T2_V1[0] + 1.1, .42], [tHechizando_2 - .5, .42],
         [tHechizando_2 + .5, .55], [T2_G1 - 1.6, .55], [T2_G1 - .15, 0]]

capas_T2 = [
    MAPA(oscuro=[[T2_G0, .15], [tCastillo_2, .3], [T2_G1, .3]]),
    dict(tipo="ambiente", cielo=dict(arriba="#18233a", abajo="#c3d2ea", op=[[T2_G0, .3], [tCastillo_2, .95], [T2_G1, .95]]),
         niebla=dict(color="#8fa1b6", densidad=[[T2_G0, .003], [tCastillo_2 + .5, .010], [T2_G1, .010]])),
    DIORAMA("academia", relieve=REL_2, pinturaK=[[tCastillo_2 - .2, 0], [tCastillo_2 + 1.2, .25], [T2_G1, .25]], op=1, alto=4,
            roca="#566273", paredK=1, borde=1.4, segs=520, suavizar=.8),
    polvo(tTierras_2 - .1, 1.8, poligono=ZPOL("academia"), n=110, trozos=14, tam=1.0, vel=1.2, sube=1.0, color="#9aa6b4", op=.55, semilla=21),
    # «ACADEMIA… escuela de HECHICEROS»: pulso azul en la isla (aún en papel)
    # ★ «en medio de un LAGO, con una LUNA enorme detrás»: el reflejo de la luna en el agua; vuelve en «esta cautivadora LUNA»
    dict(tipo="camino_luna_rn", estrella=True, u=ORILLA_RN[0], v=ORILLA_RN[1], largo=12, ancho=2.6, giro=0, t0=tLago_2 - .1,
         luna=dict(dist=8.3, alto=3.2, radio=2.3),   # más cerca: con cámara cenital la luna rozaba el borde de arriba
         op=[[tLago_2 - .2, 1], [tLlave_2 - .4, 1], [tLlave_2, 0], [tDescubrio_2, 0], [tLuna4_2, 1], [tHechizando_2 + 1.2, 1], [T2_G1 - .6, 0]]),
    dict(tipo="luz", xyz=[round((ACAD_RN[0] - .5) * 100, 2), 9, round((ACAD_RN[1] - .5) * DV - 9, 2)], color="#cfe0ff", dist=26, decae=1.2,
         intensidad=[[tLago_2, 0], [tLuna_2 + .4, 40], [tLlave_2 - .3, 40], [tLlave_2, 0], [tDescubrio_2, 0], [tLuna4_2 + .4, 40], [T2_G1 - .6, 0]]),
    # ★ «una LLAVE robada»: el velo de la puerta sur se abre con la llave de brillo
    dict(tipo="sello_rn", estrella=True, u=PSUR_RN[0] + .45 * (ACAD_RN[0] - PSUR_RN[0]), v=PSUR_RN[1] + .45 * (ACAD_RN[1] - PSUR_RN[1]), de=[.214, .578], ancho=1.5, alto=1.7, giro=-10, t0=tLago_2,
         tLlave=tLlave_2 - .3, dur=1.0, imagen=f"{R}/atlas/fotos/llave_academia.png", ancla="puerta", semilla=77),
    # «cruzas los TEJADOS»
    ruta(TEJADOS_RN, tTejados_2 - .2, 1.6, color="#cfe0ff", ancho=.12, dy=.25, guion=.26, hueco=.2, borde="#cfe0ff",
         puntaColor="rgba(220,235,255,1)", puntaColor2="rgba(110,150,255,0)", op=[[tTejados_2, 1], [tFinal_2 - .6, 1], [tFinal_2 - .1, 0]]),
    # ★ «la ENCUENTRAS a ella»: estrellas que se condensan en Rennala sobre la Gran Biblioteca; «si la VENCES» se deshace
    dict(tipo="reina_rn", estrella=True, imagen=f"{R}/atlas/fotos/rennala_pie.png", u=BIB_RN[0], v=BIB_RN[1], dy=-.12, alto=2.4, t0=tFinal_2 - .4,
         cond=1.6, t1=tVences_2, ancla="reina", semilla=63),
    # ★ «HECHIZANDO toda la ACADEMIA»: la ola de luz lunar con runas cubre la isla; cada torre se enciende
    dict(tipo="hechizo_rn", estrella=True, u=BIB_RN[0], v=BIB_RN[1] + .008, radio=4.4, t0=tHechizando_2 - .1, dur=1.7, torres=TORRES_RN,
         t1=T2_G1 - 1.2),
    luz_flash(tHechizando_2, BIB_RN, color="#a9c6ff", pico=120, y=4),
]

camara_T2 = [
    cam(T2_G0, .232, .53, 34, 60, -4),                                       # Liurnia en papel
    cam(tAcad_2 + .5, ACAD_RN[0] + .006, ACAD_RN[1], 28, 56, -6),           # «la ACADEMIA»
    cam(tTierras_2 + .3, .215, .535, 36, 58, -2),                            # «las TIERRAS INTERMEDIAS»: brota la isla
    cam(tCastillo_2 + .8, ACAD_RN[0], ACAD_RN[1] + .006, 22, 40, -4, y=1.2), # «un CASTILLO»
    cam(tLago_2 + .4, ACAD_RN[0] + .017, ACAD_RN[1] + .012, 28, 52, 0, y=4.7, fov=29),   # «en medio de un LAGO»: el camino de luna; la luna detrás
    cam(tLuna_2 + .6, ACAD_RN[0] + .017, ACAD_RN[1] + .01, 29, 51, 2, y=4.9, fov=29),
    cam(tLlave_2 + .3, PSUR_RN[0] + .45 * (ACAD_RN[0] - PSUR_RN[0]), PSUR_RN[1] + .45 * (ACAD_RN[1] - PSUR_RN[1]) + .002, 11, 32, -10, y=2.4),  # «una LLAVE robada»: la puerta sur
    cam(tTejados_2 + .5, .201, .545, 14, 46, -14, y=1.6),                    # «cruzas los TEJADOS»
    cam(T2_V1[0], BIB_RN[0] + .002, BIB_RN[1] + .006, 14, 46, -14, y=1.8),
    cam(T2_V1[1], BIB_RN[0], BIB_RN[1] + .003, 13, 44, -10, y=2.8),          # (tras el lobo) la Gran Biblioteca
    cam(tEncuentras_2 + .4, BIB_RN[0], BIB_RN[1] + .001, 8, 30, -6, y=3.4), # «la ENCUENTRAS a ella»: entera, con margen
    cam(T2_V2[0], BIB_RN[0], BIB_RN[1] + .001, 8.5, 31, -4, y=3.4),
    cam(T2_V2[1], BIB_RN[0], BIB_RN[1] + .002, 13, 44, 6, y=2.6),
    cam(tLunaLl_2 + .3, ACAD_RN[0] - .001, ACAD_RN[1] - .002, 14, 50, 10),
    cam(T2_V3[1], ACAD_RN[0], ACAD_RN[1], 20, 52, 14),
    cam(tLuna4_2 + .3, ACAD_RN[0] + .016, ACAD_RN[1] + .01, 30, 54, 0, y=4.7, fov=29),      # «esta cautivadora LUNA»: el reflejo y la luna vuelven
    cam(tHechizando_2 + .4, ACAD_RN[0] + .006, ACAD_RN[1] + .002, 27, 52, 2, y=4.3, fov=32),  # «HECHIZANDO toda la Academia»
    cam(T2_G1, ACAD_RN[0] + .01, ACAD_RN[1] + .004, 26, 58, 4, fov=34),
]

HUD_T2 = [
    dict(tipo="zona", t=tAcad_2, texto="Academia de Raya Lucaria"),
    dict(tipo="marcador", ancla="acad", t0=tAcad_2 + .4, t1=tTierras_2 - .1, titulo="Academia de Raya Lucaria", sub="escuela de hechiceros",
         icono="raya_lucaria", lado="arriba", largo=50),
    dict(tipo="zona", t=tTierras_2, texto="Las Tierras Intermedias"),
    dict(tipo="marcador", ancla="puerta", t0=tLlave_2 - .1, t1=tTejados_2 - .1, titulo="Llave de brillo de la Academia", lado="arriba",
         largo=40, color=LUNA),
    dict(tipo="marcador", ancla="reina", t0=tEncuentras_2 + .2, t1=T2_V2[0], titulo="Rennala", sub="Reina de la Luna Llena", lado="arriba",
         largo=40, color=LUNA),
    dict(tipo="pegatina", ruta="atlas/fotos/recuerdo_rennala.png", xy=(470, 470), anc="cm", t0=tRecuerdo_2 - .1, t1=T2_V3[0], tam=260,
         giro=-3, titulo="Recuerdo de la Reina de la Luna Llena"),
    dict(tipo="pegatina", ruta="atlas/fotos/luna_llena_icono.png", xy=(800, 470), anc="cm", t0=tLunaLl_2 - .3, t1=T2_V3[0], tam=260,
         giro=3, titulo="Luna Llena de Rennala"),
    dict(tipo="marcador", ancla="bib", t0=T2_V3[1] + .2, t1=tHechizando_2 - .2, titulo="Gran Biblioteca", sub="donde reina", lado="abajo",
         largo=45),
    dict(tipo="marcador", ancla="acad", t0=tHechizando_2 + .5, t1=T2_G1, titulo="Toda la Academia", sub="hechizada", lado="abajo", largo=50,
         color=LUNA),
]

toma("T2_academia", T2_G0, T2_G1, capas_T2, camara_T2, hud=HUD_T2, sol=[-35, 42, 48], ambientacion=True, fondo="#0b0a09",
     anclas=anclas(acad=[*ACAD_RN, 3.4], bib=[*BIB_RN, 3.6], puerta=[*PSUR_RN, 3.0], reina=[*BIB_RN, 4.6]),
     desenfoque=[[T2_G0, 9], [tCastillo_2 + .8, 5], [tLago_2 + .4, 4], [tLlave_2 + .3, 3], [T2_V1[1], 4], [tEncuentras_2, 2], [tEncuentras_2 + .5, .8], [T2_V2[0], .8], [T2_V2[1], 3],
                 [T2_V3[1], 5], [tHechizando_2 + .4, 5], [T2_G1, 7]],
     estrella=["«en medio de un LAGO, con una LUNA enorme detrás» → la luna no se dibuja: su reflejo enciende un camino de luz que "
               "rielan las olas desde el pie del castillo hasta la cámara → principio 1",
               "«Entras con una LLAVE robada» → un velo azul con cerradura sella la puerta sur; la llave de brillo llega volando, "
               "gira en la cerradura y el velo se deshace en motas → principio 2",
               "«la ENCUENTRAS a ella» → un remolino de estrellas baja sobre la Gran Biblioteca y se condensa en Rennala de pie; «si "
               "la VENCES» se deshace en estrellas → principio 2",
               "«HECHIZANDO toda la ACADEMIA» → la isla vuelve a subir y una ola de luz lunar con runas la cubre entera; cada torre "
               "se enciende cuando la alcanza → principio 2"])
VENTANAS["T2_academia"] = [[*T2_V1, "p5_1: pelea contra el lobo rojo de Radagon en la Academia"],
                           [*T2_V2, "p5_2: Rennala fase 2, gigante sobre el mar de estrellas, lanza la Luna Llena"],
                           [*T2_V3, "p5_3: el hechizo Luna Llena de Rennala (lanzado por el jugador o su descripción)"]]


# ======================================================================= T3_lunas · p5_6 (papel del REINO DE LAS SOMBRAS)
# «Y no la descubrió SOLA. En el REINO DE LAS SOMBRAS, el hechizo de su hermana pequeña, las LUNAS GEMELAS de Rellana, dice
#  que de NIÑAS las dos conocieron estas lunas, ACURRUCADAS la una junto a la otra. Rellana se fue LEJOS, a SERVIR en otra
#  tierra. Rennala se QUEDÓ con la luna, y con todo lo que la luna le daba.»
# DIRECCIÓN (20-dic, Gavilán): el papel cambia al mapa ORIGINAL del Reino de las Sombras (sombras_8k, el del kit) · «no la
#  descubrió SOLA» = la cámara cruza el papel nuevo · «REINO DE LAS SOMBRAS» = letrero + el Castillo de Ensis sube en losa ·
#  VENTANA «el hechizo de su hermana pequeña, las Lunas gemelas de Rellana» (clip: Rellana lanza las Lunas gemelas) · ★ al
#  volver, DOS LUNAS pintadas como el ícono del hechizo flotan sobre Ensis; «ACURRUCADAS» = se acercan hasta montarse una
#  sobre otra y sus halos laten juntos · ★ «Rellana se fue LEJOS, a SERVIR» = se separan: la de Rellana baja y se hunde en el
#  castillo (un resplandor que se queda) · ★ «Rennala se QUEDÓ con la luna» = la otra sube y se va al norte, fuera del papel,
#  dejando una estela de motas («todo lo que la luna le daba») → la cámara vuelve al papel.
# ⚠ Castillo de Ensis medido a ojo en sombras_8k (castillo con foso al N de la Llanura de las Tumbas, puente al SO).
TEX_SOMB = "/videos/_kit_atlas3d/mapas/er/sombras_8k.jpg"
ENSIS = [.441, .563]
POL_ENSIS = ovalo(ENSIS, .016, .011, giro=-20)
T3_G0, T3_G1 = F("p5_6") - .05, E("p5_6") + .55
tSola_3, tReino_3, tHechizo_3, tNinas_3 = W("p5_6", "sola"), W("p5_6", "reino"), W("p5_6", "hechizo"), W("p5_6", "ninas")
tGemelas_3, tAcurr_3, tLejos_3, tServir_3 = W("p5_6", "gemelas"), W("p5_6", "acurrucadas"), W("p5_6", "lejos"), W("p5_6", "servir")
tRellana2_3, tRennala_3, tQuedo_3, tTodo_3 = W("p5_6", "rellana", 1), W("p5_6", "rennala"), W("p5_6", "quedo"), W("p5_6", "todo")
T3_V1 = [round(tHechizo_3 - .15, 2), round(W("p5_6", "dice") - .35, 2)]         # Rellana lanza las Lunas gemelas
VA_3 = [ENSIS[0] + .003, ENSIS[1] - .014]   # 3.ª ronda: la de Rennala se QUEDA (sube poco, crece y brilla); antes se iba chiquita al norte

capas_T3 = [
    MAPA(textura=TEX_SOMB, oscuro=[[T3_G0, .12], [tNinas_3, .3], [tRennala_3 + 1.5, .3], [T3_G1, .15]]),
    dict(tipo="ambiente", cielo=dict(arriba="#0d1424", abajo="#4b5a78", op=[[T3_G0, .3], [T3_V1[1], .9], [T3_G1, .6]]),
         niebla=dict(color="#6f7f9c", densidad=[[T3_G0, .003], [T3_V1[1], .008], [T3_G1, .004]])),
    *LOSA(POL_ENSIS, [(tReino_3 + .6, None)], elev=.75, grosor=.5, brillo="#9cbcff", ancla="ensis", brilloAncho=.25, polvoColor="#9aa0b0", daSombra=False, canto="#6a5234",
          brilloK=[[tReino_3 + .6, 1], [tReino_3 + 2.4, .1]]),   # 3.ª ronda: el aro grueso parecía pulsera de plástico   # 2.ª ronda: sin sombra fantasma, filo fino, mapa nítido   # opaca, con canto (revisor: «moneda de vidrio»)
    # ★ las Lunas gemelas: brotan bajo el clip, se ACURRUCAN, se separan; la de Rennala se va al norte
    dict(tipo="lunas_gemelas_rn", estrella=True, u=ENSIS[0], v=ENSIS[1], alto=3.6, radio=1.55, sep=3.4, t0=tGemelas_3 - .4,
         tJuntas=tAcurr_3 - .2, tSepara=tLejos_3 - .6, tVa=tRennala_3 + .1, va=VA_3, vaAlto=5.2, vaEscala=.18, vaBrilla=1, brilloColor="rgba(225,200,255,1)", ancla="par", anclaB="lunaB", semilla=41),
    polvo(tLejos_3 + .6, .8, poligono=circulo(ENSIS, .003), n=22, trozos=0, tam=.18, vel=.25, sube=1.6, color="#d9c4ff", op=.8, vida=.8, semilla=17),   # chispas LILAS de Rellana (3.ª ronda: las grandes eran «palomitas»)
]

camara_T3 = [
    cam(T3_G0, ENSIS[0] + .05, ENSIS[1] + .06, 40, 60, 10),                  # el papel nuevo, de lejos
    cam(tReino_3 + .4, ENSIS[0] + .01, ENSIS[1] + .015, 26, 56, 4),          # «el REINO DE LAS SOMBRAS»: Ensis
    cam(T3_V1[0], ENSIS[0], ENSIS[1] + .01, 22, 52, 0, y=1.2),
    cam(T3_V1[1], ENSIS[0], ENSIS[1] + .006, 17, 47, -4, y=3.0),             # tras el clip: las dos lunas sobre Ensis
    cam(tAcurr_3 + .6, ENSIS[0], ENSIS[1] + .004, 13, 46, -2, y=3.4),        # «ACURRUCADAS»: de cerca
    cam(tLejos_3 + .3, ENSIS[0], ENSIS[1] + .006, 15, 47, 2, y=2.6),         # «se fue LEJOS»
    cam(tServir_3 + .8, ENSIS[0], ENSIS[1] + .004, 15.5, 48, 3, y=2.4),      # la de Rellana se hunde en el castillo (3.ª ronda: sin la bajada a y 1,6 = tirón)
    cam(tRennala_3 + 1.2, ENSIS[0] + .003, ENSIS[1] - .006, 18, 48, 4, y=3.2),
    cam(tQuedo_3 + 1.0, ENSIS[0] + .002, ENSIS[1] - .01, 20, 46, 2, y=2.4),   # «se QUEDÓ con la luna»: la sigue al norte
    cam(T3_G1, ENSIS[0] + .002, ENSIS[1] - .008, 24, 50, 0, y=2.0),
]

HUD_T3 = [
    dict(tipo="zona", t=tReino_3, texto="Reino de las Sombras"),
    dict(tipo="marcador", ancla="ensis", t0=tReino_3 + .7, t1=T3_V1[0] - .05, titulo="Castillo de Ensis", icono="castle_sol", lado="abajo", largo=40),
    dict(tipo="pegatina", ruta="atlas/fotos/lunas_gemelas_icono.png", xy=(250, 420), anc="cm", t0=T3_V1[1] + .1, t1=tAcurr_3 + 1.4, tam=230,
         giro=-3, titulo="Lunas gemelas de Rellana"),
    dict(tipo="marcador", ancla="par", t0=tAcurr_3 + .3, t1=tLejos_3 - .2, titulo="Rennala y Rellana", sub="de niñas", lado="arriba",
         largo=35, color=LUNA),
    dict(tipo="pegatina", ruta="atlas/fotos/rellana_carta.jpg", xy=(250, 420), anc="cm", t0=tLejos_3 - .1, t1=tRennala_3 - .2, tam=230,
         giro=2, titulo="Rellana, caballero cariano"),
    dict(tipo="marcador", ancla="ensis", t0=tServir_3 + .2, t1=tRennala_3 + .6, titulo="Rellana se queda aquí", sub="al servicio de Messmer",
         lado="abajo", largo=40),
    dict(tipo="marcador", ancla="lunaB", t0=tQuedo_3 - .1, t1=tTodo_3 - .2, titulo="Rennala", sub="se queda con la luna", lado="arriba",
         largo=30, color=LUNA),
]

toma("T3_lunas", T3_G0, T3_G1, capas_T3, camara_T3, hud=HUD_T3, sol=[-35, 42, 48], ambientacion=True, fondo="#0b0a09",
     anclas=anclas(ensis=[*ENSIS, 1.2], par=[*ENSIS, 6.2], lunaB=[*VA_3, 5.4]),
     desenfoque=[[T3_G0, 9], [tReino_3 + .4, 6], [T3_V1[1], 4], [tAcurr_3 + .6, 3], [tRennala_3, 4], [T3_G1, 8]],
     estrella=["«ACURRUCADAS la una junto a la otra» → dos lunas pintadas como el ícono de las Lunas gemelas flotan sobre el "
               "Castillo de Ensis, se acercan hasta montarse y sus halos laten juntos → principio 2",
               "«Rellana se fue LEJOS, a SERVIR en otra tierra» → las lunas se separan: la de Rellana baja y se hunde en el "
               "castillo, que se queda brillando → principio 2",
               "«Rennala se QUEDÓ con la luna» → la otra luna sube y se va al norte, fuera del papel, soltando una estela de "
               "motas («todo lo que la luna le daba») → principio 1"])
VENTANAS["T3_lunas"] = [[*T3_V1, "p5_6: Rellana (Castillo de Ensis) lanza las Lunas gemelas"]]

# ======================================================================= T4_caballeros · p5_8 + p5_9
# «CASCO de los caballeros hechizados que en su día SIRVIERON a la familia real cariana. Los caballeros hechizados, UNGIDOS
#  por la Reina de la Luna, fueron HÉROES dignos de los más altos honores, pero CAYERON en desgracia con el DECLIVE de la
#  familia real.» · «Caballeros hechizados. Héroes mientras la reina brillaba. Y cuando su casa se vino abajo, cayeron con
#  ella. UNO de ellos sigue ahí, TIRADO dentro de la misma ESCUELA que su reina tenía hechizada.»
# DIRECCIÓN (20-dic, Gavilán): no hay render de cuerpo entero del caballero cariano → la escena se cuenta con el CASCO (el
#  objeto que nombra la voz, ícono oficial) · «CASCO» = ficha del casco · «SIRVIERON a la familia real cariana» = la Mansión
#  Caria sube en losa · ★ «los caballeros hechizados» = una guardia de honor de 7 cascos brota en arco delante de la Mansión ·
#  ★ «UNGIDOS por la Reina de la Luna» = baja un haz de luz lunar y cada casco queda con su filo azul · «HÉROES… altos
#  honores» = los cascos se ELEVAN con un brillo · ★ «CAYERON en desgracia con el DECLIVE» = caen en dominó, se tumban y se
#  apagan a gris; la losa de la Mansión baja · VENTANA p5_9 «Caballeros hechizados… cayeron con ella» · «UNO de ellos sigue
#  ahí, TIRADO» = un solo casco tumbado con el destello de botín dentro de la Academia · «la misma ESCUELA que su reina tenía
#  hechizada» = la Academia sube en losa teñida de azul.
# ⚠ el cadáver está «cerca de la Iglesia del cuco» (la voz lo dice en p5_7); el casco se pone dentro de la isla de la
#  Academia, sin rótulo de la iglesia (sin coordenada medida).
CASCO_UNO = [ACAD_RN[0] - .003, ACAD_RN[1] + .003]
T4_G0, T4_G1 = F("p5_8") - .1, E("p5_9") + .6
tCasco_4, tSirvieron_4, tFamilia_4, tCab2_4 = W("p5_8", "casco"), W("p5_8", "sirvieron"), W("p5_8", "familia"), W("p5_8", "caballeros", 1)
tUngidos_4, tHeroes_4, tCayeron_4, tDeclive_4 = W("p5_8", "ungidos"), W("p5_8", "heroes"), W("p5_8", "cayeron"), W("p5_8", "declive")
tUno_4, tTirado_4, tEscuela_4, tHechizada_4 = W("p5_9", "uno"), W("p5_9", "tirado"), W("p5_9", "escuela"), W("p5_9", "hechizada")
T4_V1 = [round(F("p5_9") - .15, 2), round(tUno_4 - .2, 2)]                         # caballeros carianos / Mansión Caria

capas_T4 = [
    MAPA(oscuro=[[T4_G0, .15], [tCab2_4, .3], [tDeclive_4 + .5, .42], [T4_V1[1], .25], [T4_G1, .15]]),
    dict(tipo="ambiente", cielo=dict(arriba="#0f1626", abajo="#4f5f78", op=[[T4_G0, .3], [tCab2_4, .85], [T4_G1, .5]]),
         niebla=dict(color="#7d8ea4", densidad=[[T4_G0, .003], [tCab2_4, .007], [T4_G1, .004]])),
    *LOSA(POL_CASA_RN, [(tSirvieron_4 - .2, tDeclive_4)], elev=.3, grosor=.2, brillo="#86aef0", ancla="casa", brilloAncho=.8),
    # ★ guardia de honor de cascos: brota, la ungen, se eleva, cae en dominó; uno tirado en la Academia
    dict(tipo="cascos_rn", estrella=True, imagen=f"{R}/atlas/fotos/casco_cariano.png", u=CASA_RN[0], v=CASA_RN[1] + .004, n=7, radio=2.6,
         alto=1.5, t0=tCab2_4 - .3, tUnge=tUngidos_4 - .1, tHonor=tHeroes_4 - .1, tCae=tCayeron_4 - .1, t1=T4_V1[0] + .3,
         uno=dict(u=CASCO_UNO[0], v=CASCO_UNO[1], t0=T4_V1[1] - .1, alto=1.4), ancla="guardia", anclaUno="uno", semilla=29),
    polvo(tCayeron_4 + .3, 1.6, poligono=circulo([CASA_RN[0], CASA_RN[1] + .02], .02), n=70, trozos=0, tam=.8, vel=.7, sube=.6, color="#a9a397", semilla=44),
    *LOSA(POL_ACAD_RN, [(tEscuela_4 - .3, None)], elev=.3, grosor=.2, brillo="#9fc4ff", ancla="acad", tinte="#4a78d8", tinteK=.35, brilloAncho=1.0),
]

camara_T4 = [
    cam(T4_G0, CASA_RN[0] + .02, CASA_RN[1] + .05, 34, 60, 6),               # «CASCO de los caballeros»
    cam(tFamilia_4 + .3, CASA_RN[0], CASA_RN[1] + .024, 22, 54, 2),          # «la familia real cariana»: la Mansión
    cam(tCab2_4 + .6, CASA_RN[0], CASA_RN[1] + .03, 11, 46, -2, y=.9),      # la guardia de cascos
    cam(tUngidos_4 + .6, CASA_RN[0], CASA_RN[1] + .03, 13, 45, -4, y=1.4),  # «UNGIDOS»: el haz desde arriba
    cam(tHeroes_4 + .8, CASA_RN[0], CASA_RN[1] + .031, 10.5, 46, 2, y=1.3),    # «HÉROES»
    cam(tCayeron_4 + 1.0, CASA_RN[0] + .002, CASA_RN[1] + .032, 10.5, 50, 6, y=.5),  # «CAYERON»: el dominó
    cam(T4_V1[0], CASA_RN[0], CASA_RN[1] + .03, 18, 55, 6),
    cam(T4_V1[1], CASCO_UNO[0], CASCO_UNO[1] + .004, 7.5, 46, -4, y=.6),       # «UNO de ellos sigue ahí, TIRADO»
    cam(tTirado_4 + 1.0, CASCO_UNO[0], CASCO_UNO[1] + .002, 5.5, 44, -8, y=.6),
    cam(tEscuela_4 + .5, ACAD_RN[0], ACAD_RN[1] + .004, 22, 54, -4),          # «la misma ESCUELA… hechizada»
    cam(T4_G1, ACAD_RN[0], ACAD_RN[1], 28, 58, 0),
]

HUD_T4 = [
    dict(tipo="pegatina", ruta="atlas/fotos/casco_cariano.png", xy=(330, 600), anc="cm", t0=tCasco_4 + .1, t1=tCab2_4 - .2, tam=230,
         giro=3, titulo="Casco cariano"),   # el título largo no cabía en la placa de 230
    dict(tipo="marcador", ancla="casa", t0=tFamilia_4 - .1, t1=tCab2_4 + .6, titulo="Mansión Caria", sub="la familia real cariana",
         icono="caria_manor", lado="abajo", largo=40),
    dict(tipo="marcador", ancla="guardia", t0=tUngidos_4 + .6, t1=tHeroes_4 - .2, titulo="Caballeros hechizados", sub="ungidos por la Reina",
         lado="arriba", largo=35, color=LUNA),
    dict(tipo="marcador", ancla="guardia", t0=tHeroes_4 + .3, t1=tCayeron_4 - .2, titulo="Héroes", sub="los más altos honores", lado="arriba", largo=35),
    dict(tipo="marcador", ancla="casa", t0=tDeclive_4 - .1, t1=T4_V1[0], titulo="El declive", sub="de la familia real", lado="abajo", largo=40),
    dict(tipo="marcador", ancla="uno", t0=tTirado_4 - .3, t1=tEscuela_4 - .2, titulo="Casco de caballero cariano", sub="tirado en la Academia",
         lado="arriba", largo=35),
]

toma("T4_caballeros", T4_G0, T4_G1, capas_T4, camara_T4, hud=HUD_T4, sol=[-35, 42, 48], ambientacion=True, fondo="#0b0a09",
     anclas=anclas(casa=[*CASA_RN, .9], acad=[*ACAD_RN, 1.0], guardia=[CASA_RN[0], CASA_RN[1] + .03, 2.4], uno=[*CASCO_UNO, .9]),
     desenfoque=[[T4_G0, 9], [tFamilia_4 + .3, 6], [tCab2_4 + .6, 4], [tCayeron_4 + 1.0, 3], [T4_V1[1], 4], [tEscuela_4 + .5, 6], [T4_G1, 8]],
     estrella=["«los caballeros hechizados, UNGIDOS por la Reina de la Luna» → una guardia de honor de cascos carianos brota "
               "delante de la Mansión Caria y un haz de luz lunar los unge uno a uno → principio 2",
               "«HÉROES… pero CAYERON en desgracia con el declive» → los cascos se elevan y luego caen en dominó, se tumban y se "
               "apagan a gris mientras la Mansión baja → principio 2",
               "«UNO de ellos sigue ahí, TIRADO» → un solo casco tumbado con el destello de botín dentro de la Academia → principio 1"])
VENTANAS["T4_caballeros"] = [[*T4_V1, "p5_9: caballeros carianos / Mansión Caria (gameplay)"]]

# ======================================================================= T5_represalia · p5b_0 + p5b_1 + p5b_2
# «Lo más REVELADOR viene de su propia FAMILIA. SELUVIS, el mago que sirve a RANNI en las TRES HERMANAS, te vende un hechizo
#  llamado Represalia de los Caria. Y su descripción confiesa algo que la reina nunca dijo en voz alta.» · «Esta era la manera
#  en que, en SECRETO, la familia real cariana se PREPARABA contra la DESLEALTAD en la ACADEMIA. La LUNA y las ESTRELLAS
#  tomarían un día CAMINOS DIFERENTES.» · «La familia real sabía que esa lealtad era prestada. Que la ESCUELA que la luna había
#  hechizado tarde o temprano se le iba a VOLVER EN CONTRA. Y en vez de ganarse esa lealtad, PREPARÓ en secreto un hechizo
#  para CASTIGARLA.»
# DIRECCIÓN (20-dic, Gavilán): «su propia FAMILIA» = la Mansión Caria · «SELUVIS… RANNI… TRES HERMANAS» = las Tres Hermanas
#  suben en losa con sus torres marcadas · VENTANA «te vende… Represalia… su descripción confiesa…» · ★ «en SECRETO… se
#  PREPARABA» = sobre la Mansión se forman, casi invisibles, las espadas de brillo de la Represalia, en corona, apuntando al
#  sur · «la DESLEALTAD en la ACADEMIA» = la cámara se tiende hasta la Academia, al fondo · ★ «la LUNA y las ESTRELLAS
#  tomarían CAMINOS DIFERENTES» = una luna y un enjambre de estrellas salen juntos del lago y el camino se bifurca: la luna a
#  la Mansión, las estrellas a la Academia · VENTANA «la familia real sabía que esa lealtad era prestada» · «se le iba a
#  VOLVER EN CONTRA» = una flecha dorada sale de la Academia hacia la Mansión · ★ «PREPARÓ en secreto un hechizo para
#  CASTIGARLA» = las espadas se encienden, se alinean hacia la Academia y destellan, listas. Esquina de arriba a la derecha
#  LIBRE de 271 a 300 (cita de runa-video): marcadores abajo o a la izquierda.
HERM_RN, SELU_RN, RANNI_RN = L["tres_hermanas"], L["torre_seluvis"], L["torre_ranni"]
POL_HERM_RN = ovalo([HERM_RN[0] + .001, HERM_RN[1] + .004], .011, .017, giro=10)
CRUCE_RN = [.206, .47]                                              # el lago entre la Mansión y la Academia
T5_G0, T5_G1 = F("p5b_0") - .3, E("p5b_2") + .9
tRevel_5, tFamilia_5, tSeluvis_5, tRanni_5, tHerm_5 = W("p5b_0", "revelador"), W("p5b_0", "familia"), W("p5b_0", "seluvis"), W("p5b_0", "ranni"), W("p5b_0", "tres")
tSecreto_5, tPrepara_5, tDesl_5, tAcad_5 = W("p5b_1", "secreto"), W("p5b_1", "preparaba"), W("p5b_1", "deslealtad"), W("p5b_1", "academia")
tLuna_5, tCaminos_5, tDif_5 = W("p5b_1", "luna"), W("p5b_1", "caminos"), W("p5b_1", "diferentes")
tEscuela_5, tVolver_5, tGanarse_5, tPreparo_5, tCastigar_5 = (W("p5b_2", "escuela"), W("p5b_2", "volver"), W("p5b_2", "ganarse"),
                                                              W("p5b_2", "preparo"), W("p5b_2", "castigarla"))
T5_V1 = [round(W("p5b_0", "te") - .15, 2), round(F("p5b_1") - .9, 2)]          # Seluvis / la Represalia
T5_V2 = [round(F("p5b_2") - .1, 2), round(W("p5b_2", "que", 1) - .2, 2)]          # «la familia real sabía… prestada»

capas_T5 = [
    MAPA(oscuro=[[T5_G0, .15], [tSecreto_5, .32], [T5_G1, .28]]),
    dict(tipo="ambiente", cielo=dict(arriba="#0f1626", abajo="#4f5f78", op=[[T5_G0, .3], [tSecreto_5, .85], [T5_G1, .7]]),
         niebla=dict(color="#7d8ea4", densidad=[[T5_G0, .003], [tSecreto_5, .006], [T5_G1, .005]])),
    *LOSA(POL_HERM_RN, [(tHerm_5 - .3, T5_V1[0] + .4)], elev=.3, grosor=.2, brillo="#8fb4ff", ancla="herm", brilloAncho=.8),
    # «su propia FAMILIA»: la Mansión sube (antes 6 s de mapa quieto)
    *LOSA(POL_CASA_RN, [(tFamilia_5 - .4, tRanni_5 - .2)], elev=.3, grosor=.2, brillo="#86aef0", brilloAncho=.8),
    # «la ESCUELA que la luna había HECHIZADO»: la Academia sube con chispas de luna que la envuelven
    *LOSA(POL_ACAD_RN, [(T5_V2[1] - .1, tVolver_5 + 1.4)], elev=.35, grosor=.22, brillo="#9fc4ff", brilloAncho=1.0),
    polvo(T5_V2[1] + .5, 1.6, poligono=POL_ACAD_RN, n=70, trozos=0, tam=.45, vel=.3, sube=1.8, color="#c9dcff", op=.9, vida=1.4, semilla=19),
    # ★ las espadas de la Represalia: en secreto sobre la Mansión, apuntando a la Academia; al final se encienden
    dict(tipo="espadas_rn", estrella=True, u=CASA_RN[0], v=CASA_RN[1] + .004, au=ACAD_RN[0], av=ACAD_RN[1], n=8, radio=2.3, alto=3.2,
         largo=2.4, t0=tSecreto_5 - 1.1, tRevela=tPreparo_5 - .1, tApunta=tCastigar_5 - .6, ancla="espadas", semilla=53),
    # ★ la luna y las estrellas: juntas y luego por caminos diferentes
    dict(tipo="caminos_rn", estrella=True, u=CRUCE_RN[0], v=CRUCE_RN[1], a=[CASA_RN[0] + .004, CASA_RN[1] + .016], b=[ACAD_RN[0] + .003, ACAD_RN[1] - .02],
         t0=tLuna_5 - .2, tSepara=tCaminos_5 - .1, dur=1.8, alto=2.0, t1=T5_V2[0] + .3, anclaA="lunaC", anclaB="estC", semilla=71),
    # «se le iba a VOLVER EN CONTRA»: trazo dorado en el suelo, de la Academia a la Mansión (20-dic: la flecha 3D era un tubo gigante)
    ruta([[ACAD_RN[0] + .002, ACAD_RN[1] - .014], [CRUCE_RN[0] - .006, CRUCE_RN[1] + .01], [CASA_RN[0] + .002, CASA_RN[1] + .016]], tVolver_5 - .2, 1.3,
         color="#ffcf6e", ancho=.32, dy=.2, guion=.7, hueco=.35, borde="#3a2a10", op=[[tVolver_5 - .2, 1], [tPreparo_5 - .3, 1], [tPreparo_5 + .3, 0]]),
    polvo(tCastigar_5 - .3, 1.0, poligono=circulo([CASA_RN[0], CASA_RN[1] + .004], .016), n=50, trozos=0, tam=.6, vel=.9, sube=1.4,
          color="#a8c8ff", op=.8, semilla=88),
]

camara_T5 = [
    cam(T5_G0, CASA_RN[0] + .01, CASA_RN[1] + .04, 32, 60, 4),               # «lo más REVELADOR»
    cam(tFamilia_5 + .3, CASA_RN[0], CASA_RN[1] + .02, 24, 56, 0),           # «su propia FAMILIA»
    cam(tRanni_5 + .2, HERM_RN[0] + .004, HERM_RN[1] + .016, 20, 54, -6),    # Seluvis, Ranni, las Tres Hermanas
    cam(T5_V1[0], HERM_RN[0] + .004, HERM_RN[1] + .014, 19, 54, -6),
    cam(T5_V1[1], CASA_RN[0], CASA_RN[1] + .026, 16, 48, 4, y=2.2),           # tras el clip: la Mansión
    cam(tSecreto_5 + 1.2, CASA_RN[0], CASA_RN[1] + .024, 12.5, 46, 6, y=3.0),  # «en SECRETO»: las espadas
    cam(tDesl_5 + .4, CASA_RN[0] + .004, CASA_RN[1] + .045, 26, 52, 8, y=1.8, fov=36), # «DESLEALTAD en la ACADEMIA»: se tiende al sur
    cam(tAcad_5 + .8, CRUCE_RN[0] + .016, CRUCE_RN[1] + .004, 32, 62, 8, fov=36),            # Mansión y Academia en cuadro
    cam(tCaminos_5 + 1.6, CRUCE_RN[0] + .016, CRUCE_RN[1] + .004, 30, 62, 6, y=1.0, fov=36),        # «CAMINOS DIFERENTES»
    cam(T5_V2[0], CRUCE_RN[0] + .016, CRUCE_RN[1] + .004, 30, 62, 6, y=1.0, fov=36),
    cam(T5_V2[1] + .4, ACAD_RN[0], ACAD_RN[1] - .006, 19, 50, -4, y=1.2),                 # «la ESCUELA que la luna había hechizado»
    cam(tVolver_5 + 1.0, CRUCE_RN[0] + .016, CRUCE_RN[1] - .004, 30, 60, 6, fov=36),        # «VOLVER EN CONTRA»: la flecha al norte
    # 20-dic (revisor): de frente las espadas parecían caer en vertical sobre la Mansión → cámara de LADO, Mansión y Academia en cuadro
    cam(tPreparo_5 + .6, CASA_RN[0] + .004, CASA_RN[1] + .03, 16, 48, 38, y=2.6),   # «PREPARÓ en secreto un hechizo»
    cam(tCastigar_5 + .3, CASA_RN[0] + .01, CASA_RN[1] + .045, 26, 52, 38, y=1.8, fov=36),
    cam(T5_G1, CASA_RN[0] + .012, CASA_RN[1] + .05, 30, 56, 38, y=1.0, fov=36),
]

HUD_T5 = [
    dict(tipo="marcador", ancla="casa", t0=tFamilia_5 - .1, t1=tSeluvis_5 + .4, titulo="Mansión Caria", sub="su propia familia", icono="caria_manor",
         lado="abajo", largo=40),
    dict(tipo="marcador", ancla="seluvis", t0=tSeluvis_5 + .2, t1=T5_V1[0], titulo="Torre de Seluvis", lado="abajo", largo=30),
    dict(tipo="marcador", ancla="ranni", t0=tRanni_5, t1=T5_V1[0], titulo="Torre de Ranni", lado="arriba", largo=30),
    dict(tipo="zona", t=tHerm_5, texto="Las Tres Hermanas"),
    dict(tipo="marcador", ancla="espadas", t0=tSecreto_5 + .6, t1=tDesl_5 - .2, titulo="En secreto", sub="la familia real cariana", lado="abajo",
         largo=35, color=LUNA),
    dict(tipo="zona", t=tAcad_5 - .3, texto="Liurnia de los Lagos"),   # «Las Tres Hermanas» se quedaba en la Academia
    dict(tipo="marcador", ancla="acad", t0=tAcad_5 - .1, t1=tLuna_5 + .2, titulo="Academia de Raya Lucaria", sub="la deslealtad", icono="raya_lucaria",
         lado="abajo", largo=30),
    dict(tipo="marcador", ancla="lunaC", t0=tDif_5 - .2, t1=T5_V2[0], titulo="La luna", lado="abajo", largo=25, color=LUNA),
    dict(tipo="marcador", ancla="estC", t0=tDif_5 + .1, t1=T5_V2[0], titulo="Las estrellas", lado="abajo", largo=25),
    dict(tipo="marcador", ancla="acad", t0=tEscuela_5 - .1, t1=tVolver_5 + .9, titulo="La escuela hechizada", lado="abajo",   # sin sub: sobre el aro no se leía (runa-video lo dice en su banda; 20-dic)
         largo=55, color=LUNA),   # más largo: el subtítulo caía sobre el aro brillante (§R72)
    dict(tipo="pegatina", ruta="atlas/fotos/represalia_icono.png", xy=(250, 470), anc="cm", t0=tPreparo_5 - .1, t1=T5_G1 - .2, tam=230,
         giro=-3, titulo="Represalia de los Caria"),
]

toma("T5_represalia", T5_G0, T5_G1, capas_T5, camara_T5, hud=HUD_T5, sol=[-35, 42, 48], ambientacion=True, fondo="#0b0a09",
     anclas=anclas(casa=[*CASA_RN, .9], herm=[*HERM_RN, 1.0], seluvis=[*SELU_RN, 1.4], ranni=[*RANNI_RN, 1.6], acad=[*ACAD_RN, 1.0],
                   espadas=[CASA_RN[0], CASA_RN[1] + .004, 4.4], lunaC=[*CASA_RN, 2.0], estC=[*ACAD_RN, 2.0]),
     desenfoque=[[T5_G0, 9], [tFamilia_5 + .3, 6], [T5_V1[1], 5], [tSecreto_5 + 1.2, 3], [tAcad_5 + .8, 7], [T5_V2[1], 5],
                 [tPreparo_5 + .6, 3], [T5_G1, 7]],
     estrella=["«en SECRETO, la familia real cariana se PREPARABA» → sobre la Mansión Caria se forman, casi invisibles, las "
               "espadas de brillo de la Represalia en corona, todas con la punta hacia la Academia → principio 2",
               "«la LUNA y las ESTRELLAS tomarían un día CAMINOS DIFERENTES» → una luna y un enjambre de estrellas salen juntos "
               "del lago y el camino se bifurca: la luna a la Mansión, las estrellas a la Academia → principio 1",
               "«PREPARÓ en secreto un hechizo para CASTIGARLA» → las espadas se encienden, se alinean hacia la Academia y "
               "destellan, listas → principio 2"])
VENTANAS["T5_represalia"] = [[*T5_V1, "p5b_0: Seluvis en su torre / el hechizo Represalia de los Caria lanzado"],
                             [*T5_V2, "p5b_2: Rennala o la Academia de Raya Lucaria (gameplay)"]]

# ======================================================================= T6_juramento · p4_3 … p4_7
# «JURAMENTADO. El TROL no está ahí porque quiera. Está porque JURÓ. Y la Espada de caballero trol, que sueltan los trols
#  fantasma que todavía patrullan Liurnia, EXPLICA de qué juramento se trata.» · (cita) «Arma de los trols al servicio de la
#  familia real cariana. Los trols fueron LLAMADOS al servicio cuando la reina INVOCÓ el juramento que hicieron. Son tratados
#  como auténticos CABALLEROS de Caria y luchan como IGUALES junto a sus camaradas humanos.» · «Como iguales. Suena bonito.
#  Pero esos trols los encuentras convertidos en espectros azules. En el camino a LOS CUATRO CAMPANARIOS, al norte del lago.
#  Y en la MANSIÓN de los Caria, la casa de la familia, plantados en el PATIO. MUERTOS, y todavía de GUARDIA.» · «En esa misma
#  mansión, al final del camino, te espera LORETTA… Y también es un espectro. En la casa de la reina, hasta los GUARDIANES de la
#  PUERTA siguen sirviendo después de muertos.» · «Y cuando la reina pelea contigo, ni siquiera los deja descansar. Los SACA
#  de donde estén para que te APLASTEN en su BIBLIOTECA. Un JURAMENTO hecho en vida que, para ella, no se termina NUNCA.»
# DIRECCIÓN (20-dic, Gavilán): «JURAMENTADO» = el emblema cariano aparece grabado en el suelo de la Mansión · «el TROL» = un
#  trol fantasma (recorte del trol del juego, en azul translúcido) brota en el patio · VENTANA «la Espada de caballero trol…
#  patrullan Liurnia» · «EXPLICA» = ficha de la Espada · ★ «LLAMADOS… la reina INVOCÓ el juramento» = el emblema se levanta y
#  lanza ondas de llamada por Liurnia; donde llegan brotan columnas de luz con más trols fantasma (Cuatro Campanarios, puerta)
#  · ★ «CABALLEROS… como IGUALES» = la espada del trol y la del caballero cariano, del mismo tamaño, se cruzan en X sobre la
#  Mansión · VENTANA «Como iguales. Suena bonito. Pero… espectros azules» · «LOS CUATRO CAMPANARIOS» = la cámara va al cerro y
#  su trol · «plantados en el PATIO» · ★ «MUERTOS, y todavía de GUARDIA» = todos los fantasmas se encienden a la vez · «LORETTA»
#  = rótulo al fondo de la Mansión · VENTANA Loretta · «los GUARDIANES de la PUERTA» = el trol de la puerta · VENTANA «la
#  reina pelea contigo» · ★ «los SACA de donde estén… BIBLIOTECA» = cada fantasma se arranca del suelo hecho cometa azul y
#  vuela en arco a la Gran Biblioteca · «no se termina NUNCA» = giran en corona sobre ella mientras la cámara se aleja.
#  Esquina de arriba a la derecha LIBRE de 375 a 390 (cita): marcadores abajo, ficha a la izquierda.
# ⚠ Cuatro Campanarios medidos a ojo en ti_mundo_8k (cerro al oeste de la Academia, entre la Mansión y el Árbol menor, como
#  dice fandom) · ⚠ el trol es el recorte del trol común (no hay render del trol caballero), teñido de espectro.
BELF_RN = [.158, .502]
PATIO_A, PATIO_B = [CASA_RN[0] - .011, CASA_RN[1] + .008], [CASA_RN[0] + .011, CASA_RN[1] + .009]   # separados ~2 cuerpos (revisor: salían encimados)
PUERTA_RN, LORETTA_RN = L["mansion_caria_puerta"], [CASA_RN[0] - .002, CASA_RN[1] - .008]
T6_G0, T6_G1 = F("p4_3") - .3, E("p4_7") + 1.0
tJurado_6, tTrol_6, tJuro_6, tExplica_6 = W("p4_3", "juramentado"), W("p4_3", "trol"), W("p4_3", "juro"), W("p4_3", "explica")
tFamilia_6, tLlamados_6, tInvoco_6, tCab_6, tIguales_6 = W("p4_4", "familia"), W("p4_4", "llamados"), W("p4_4", "invoco"), W("p4_4", "caballeros"), W("p4_4", "iguales")
tCuatro_6, tMansion_6, tPatio_6, tMuertos_6, tGuardia_6 = W("p4_5", "cuatro"), W("p4_5", "mansion"), W("p4_5", "patio"), W("p4_5", "muertos"), W("p4_5", "guardia")
tFinal_6, tLoretta_6, tGuard_6, tPuerta_6 = W("p4_6", "final"), W("p4_6", "loretta"), W("p4_6", "guardianes"), W("p4_6", "puerta")
tSaca_6, tAplasten_6, tBib_6, tJur7_6, tNunca_6 = W("p4_7", "saca"), W("p4_7", "aplasten"), W("p4_7", "biblioteca"), W("p4_7", "juramento"), W("p4_7", "nunca")
T6_V1 = [round(W("p4_3", "y") - .15, 2), round(tExplica_6 - .2, 2)]           # Espada de caballero trol / trols fantasma
T6_V2 = [round(F("p4_5") - .15, 2), round(W("p4_5", "en", 2) - .2, 2)]           # «Como iguales. Suena bonito. Pero… espectros azules»
T6_V3 = [round(W("p4_6", "te") - .15, 2), round(W("p4_6", "espectro") + .8, 2)]   # Loretta, caballero real
T6_V4 = [round(F("p4_7") - .15, 2), round(tSaca_6 - .3, 2)]                    # Rennala fase 2 invoca al trol
POL_BIB_RN = ovalo(BIB_RN, .006, .005)

capas_T6 = [
    MAPA(oscuro=[[T6_G0, .15], [tTrol_6, .3], [tSaca_6, .35], [T6_G1, .2]]),
    dict(tipo="ambiente", cielo=dict(arriba="#0f1626", abajo="#4f5f78", op=[[T6_G0, .3], [tTrol_6, .85], [T6_G1, .6]]),
         niebla=dict(color="#7d8ea4", densidad=[[T6_G0, .003], [tTrol_6, .006], [T6_G1, .004]])),
    # ★ el juramento: emblema grabado en la Mansión; al INVOCAR se levanta y llama por Liurnia
    dict(tipo="juramento_rn", estrella=True, u=CASA_RN[0] + .002, v=CASA_RN[1] - .006, imagen=f"{R}/atlas/fotos/emblema_caria.png", tam=2.0,
         t0=tJurado_6, tInvoca=tInvoco_6 - .1, n=3, radioMax=24, t1=tSaca_6 + .4),
    # ★ los trols fantasma: brotan, montan guardia, y la reina los SACA hacia su biblioteca
    dict(tipo="espectros_rn", estrella=True, imagen=f"{R}/atlas/fotos/troll_espectro.png", alto=2.3,
         puntos=[dict(u=PATIO_A[0], v=PATIO_A[1], t=tTrol_6 - .1, ancla="trol"),
                 dict(u=PATIO_B[0], v=PATIO_B[1], t=tInvoco_6 + .5, ancla="trol2"),
                 dict(u=BELF_RN[0], v=BELF_RN[1], t=tInvoco_6 + .9, ancla="trolB"),
                 dict(u=CASA_RN[0] + .02, v=PUERTA_RN[1] + .002, t=tInvoco_6 + 1.2, ancla="trolP", tPulso=tPuerta_6 - .3)],   # 2.ª ronda: junto a la puerta (no tapa el emblema) y se enciende solo
         tGuardia=tMuertos_6, destelloGuardia=1.0, tSaca=tSaca_6 - .1, a=BIB_RN, altoA=2.0, t1=T6_G1 + 1, semilla=37),
    # ★ como IGUALES: la espada del trol y la del caballero se cruzan
    dict(tipo="cruce_rn", estrella=True, u=CASA_RN[0] + .006, v=CASA_RN[1] + .004, alto=2.4, largo=3.0,
         imgA=f"{R}/atlas/fotos/espada_trol.png", imgB=f"{R}/atlas/fotos/espada_cariana.png", t0=tCab_6 - .3, tCruza=tIguales_6, t1=T6_V2[0] + .4, ancla="cruce"),
    *LOSA(POL_BIB_RN, [(tBib_6 - .5, None)], elev=.3, grosor=.18, brillo="#9fc4ff", ancla="bib", brilloAncho=.8, polvoColor="#a8c4ff"),
    polvo(tSaca_6 - .1, 1.2, poligono=circulo([CASA_RN[0], CASA_RN[1] + .01], .012), n=50, trozos=0, tam=.6, vel=.8, sube=1.6, color="#a8c8ff", op=.8, semilla=61),
]

camara_T6 = [
    cam(T6_G0, CASA_RN[0] + .006, CASA_RN[1] + .03, 24, 58, 4, fov=38),     # «JURAMENTADO»: el escudo cariano en la Mansión
    cam(tTrol_6 + .6, PATIO_A[0], PATIO_A[1] + .014, 8.5, 44, -2, y=1.4),   # «el TROL»: el fantasma del patio
    cam(T6_V1[0], PATIO_A[0], PATIO_A[1] + .014, 8, 44, 2, y=1.4),
    cam(T6_V1[1], CASA_RN[0], CASA_RN[1] + .02, 11, 46, 4, y=1.2),           # «EXPLICA de qué juramento»
    cam(tFamilia_6 + .4, CASA_RN[0], CASA_RN[1] + .02, 12, 48, 2, y=1.0),   # la familia real cariana
    cam(tInvoco_6 + .8, CASA_RN[0] + .006, CASA_RN[1] + .05, 28, 56, -2, fov=34),   # «INVOCÓ»: las ondas cruzan Liurnia
    cam(tCab_6 + .2, CASA_RN[0] + .006, CASA_RN[1] + .022, 10, 42, 0, y=2.4),     # «CABALLEROS… IGUALES»: el cruce
    cam(T6_V2[0], CASA_RN[0] + .006, CASA_RN[1] + .022, 10.5, 42, 2, y=2.4),
    cam(T6_V2[1], BELF_RN[0], BELF_RN[1] + .016, 10, 44, -8, y=1.4),        # «LOS CUATRO CAMPANARIOS»
    cam(tCuatro_6 + 1.4, BELF_RN[0], BELF_RN[1] + .014, 8.5, 44, -6, y=1.4),
    cam(tMansion_6 + .5, CASA_RN[0], CASA_RN[1] + .024, 11, 46, 0, y=1.2),   # «la MANSIÓN… el PATIO»
    cam(tPatio_6 - .2, CASA_RN[0], CASA_RN[1] + .02, 10, 46, -2, y=1.2),       # 3.ª ronda: el acercamiento arranca en «patio»
    cam(tMuertos_6 + .8, CASA_RN[0], CASA_RN[1] + .02, 9.5, 46, -2, y=1.2),   # «MUERTOS, y todavía de GUARDIA»: cerca del patio, se encienden a la vez (2.ª ronda: abierto = chiquitos)
    cam(tFinal_6 + .3, LORETTA_RN[0], LORETTA_RN[1] + .016, 11, 48, 4, y=.8),     # «al final del camino… LORETTA»
    cam(T6_V3[0], LORETTA_RN[0], LORETTA_RN[1] + .016, 11, 48, 4, y=.8),
    cam(T6_V3[1], CASA_RN[0] + .01, CASA_RN[1] + .016, 10, 44, -19, y=1.4),   # 3.ª ronda: de lado, el trol de la puerta queda junto al emblema, no encima    # «los GUARDIANES de la PUERTA»
    cam(T6_V4[0], CASA_RN[0] + .01, CASA_RN[1] + .016, 10, 46, -17, y=1.4),   # 4.ª ronda: la losa centrada; el trol de la puerta al ESTE del patio (no se encima)
    cam(T6_V4[1], CASA_RN[0] + .018, .48, 32, 60, 6, fov=34),                # «los SACA»: Mansión y Academia en cuadro
    cam(tBib_6 + 1.0, BIB_RN[0], BIB_RN[1] - .006, 16, 48, 0, y=2.6),        # «en su BIBLIOTECA»
    cam(tNunca_6 - .5, BIB_RN[0], BIB_RN[1] + .004, 12, 44, 4, y=3.0),       # «no se termina NUNCA»: la corona gira
    cam(T6_G1, BIB_RN[0] + .008, BIB_RN[1] + .01, 25, 60, 6, y=1.0, fov=36),   # 2.ª ronda: a 30 asomaba el borde del mapa
]

HUD_T6 = [
    dict(tipo="marcador", ancla="trol", t0=tJuro_6 - .2, t1=T6_V1[0], titulo="Juró", sub="por eso sigue aquí", lado="arriba", largo=30, color=LUNA),
    dict(tipo="pegatina", ruta="atlas/fotos/espada_trol.png", xy=(250, 470), anc="cm", t0=T6_V1[1] + .1, t1=tFamilia_6 + 1.2, tam=230, giro=-8,
         titulo="Espada de caballero trol"),
    dict(tipo="marcador", ancla="casa", t0=tFamilia_6 + .1, t1=tLlamados_6 - .2, titulo="Mansión Caria", sub="la familia real cariana", icono="caria_manor",
         lado="abajo", largo=35),
    dict(tipo="marcador", ancla="trol", t0=tLlamados_6, t1=tInvoco_6 + .6, titulo="Llamados al servicio", lado="abajo", largo=30),
    dict(tipo="marcador", ancla="trolB", t0=tInvoco_6 + 1.5, t1=tCab_6 - .3, titulo="La reina invocó", sub="el juramento", lado="abajo", largo=30, color=LUNA),
    dict(tipo="marcador", ancla="cruce", t0=tIguales_6 + .3, t1=T6_V2[0], titulo="Como iguales", lado="abajo", largo=25),
    dict(tipo="marcador", ancla="trolB", t0=tCuatro_6 - .2, t1=tMansion_6 - .3, titulo="Los cuatro campanarios", icono="four_belfries", lado="abajo", largo=30),
    dict(tipo="marcador", ancla="casa", t0=tMansion_6 + .1, t1=tPatio_6 - .5, titulo="Mansión Caria", sub="la casa de la familia", icono="caria_manor",
         lado="abajo", largo=120),   # bajo la losa: con 35 tapaba el emblema y los pies de los trols
    dict(tipo="marcador", ancla="trol", t0=tPatio_6 - .4, t1=tMuertos_6, titulo="El patio de la Mansión", lado="arriba", largo=30),
    dict(tipo="marcador", ancla="casa", t0=tMuertos_6 + .3, t1=tFinal_6, titulo="Muertos", sub="y todavía de guardia", lado="abajo", largo=120, color=LUNA),
    dict(tipo="marcador", ancla="loretta", t0=tFinal_6 + .2, t1=T6_V3[0], titulo="Loretta", sub="caballero real", lado="arriba", largo=30),
    dict(tipo="marcador", ancla="trolP", t0=tGuard_6 - .2, t1=T6_V4[0], titulo="Puerta de la Mansión", sub="guardianes después de muertos", lado="arriba", largo=30),
    dict(tipo="marcador", ancla="bib", t0=tBib_6 - .1, t1=tNunca_6 - .6, titulo="Gran Biblioteca", sub="donde te aplastan", lado="abajo", largo=35),
    dict(tipo="marcador", ancla="bib", t0=tNunca_6 - .4, t1=T6_G1, titulo="Un juramento", sub="que no se termina nunca", lado="abajo", largo=35, color=LUNA),
]

toma("T6_juramento", T6_G0, T6_G1, capas_T6, camara_T6, hud=HUD_T6, sol=[-35, 42, 48], ambientacion=True, fondo="#0b0a09",
     anclas=anclas(casa=[*CASA_RN, .9], bib=[*BIB_RN, 1.0], loretta=[*LORETTA_RN, .8]),
     desenfoque=[[T6_G0, 9], [tTrol_6 + .6, 3], [tInvoco_6 + .8, 6], [tCab_6 + .2, 3], [T6_V2[1], 4], [tMuertos_6 + .8, 6],
                 [T6_V3[1], 3], [T6_V4[1], 7], [tNunca_6 - .5, 4], [T6_G1, 8]],
     estrella=["«la reina INVOCÓ el juramento» → el emblema cariano grabado en la Mansión se levanta y lanza ondas de llamada; "
               "donde llegan brotan columnas de luz con trols fantasma → principio 2",
               "«luchan como IGUALES» → la espada del trol y la del caballero cariano, del mismo tamaño, se cruzan en X sobre la "
               "Mansión → principio 1",
               "«MUERTOS, y todavía de GUARDIA» → todos los trols fantasma de Liurnia se encienden a la vez → principio 2",
               "«los SACA de donde estén… en su BIBLIOTECA» → cada fantasma se arranca del suelo hecho cometa azul, vuela a la "
               "Gran Biblioteca y gira en corona sobre ella («no se termina nunca») → principio 2"])
VENTANAS["T6_juramento"] = [[*T6_V1, "p4_3: Espada de caballero trol / trols fantasma patrullando Liurnia"],
                            [*T6_V2, "p4_5: trols espectrales azules (Mansión Caria o camino de los Cuatro Campanarios)"],
                            [*T6_V3, "p4_6: Loretta, caballero real, espectro a caballo (Mansión Caria)"],
                            [*T6_V4, "p4_7: Rennala fase 2 invoca al trol"]]

# @@TOMAS@@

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

