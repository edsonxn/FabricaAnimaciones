# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de «5 atrocidades de Midra que ENCENDISTE tú sin saberlo» (Runa Caída, 10-dic-2026).
Mecanismo copiado de videos/er_lugares_pisaste/atlas/tomas.py (helpers, CONTRATO DEL HUD, hud.py); las FORMAS son nuevas
(capas `_md1` en nucleo/atlas3d/atlas.js, copia en atlas/js/capas_md1.js; R51/R58: nada de Lugares ni de Messmer se repite).
Atlas ≤ 15 % del video y al INICIO (§R64): T1 gancho (intro) · T2 p5 · T3 p4 · T4 p3; con clips reales en VENTANAS (U13).
PAPEL = el MAPA ORIGINAL del Reino de las Sombras (pantalla de la tecla M, `../mapas/sombras.jpg` 9472 × 11530, wiki EN de
Fandom «ER SotE Full Map v.1.10») → `papel/sombras_8k.jpg`, tal cual, orientación original (giro ≤ ±35°). Lugares en
`lugares.json` (u,v = fracción de sombras.jpg, MEDIDOS: marcadores del mapa de Fextralife pasados a sombras.jpg con la afín de 7
gólems de horno, residuo ≤ ,0045; detalle y hojas en `_medir/`).
  PYTHONUTF8=1 python videos/er_midra_atrocidades/atlas/tomas.py   → atlas/tomas/*.json + _lista.json + _hud.json + _ventanas.json
  PYTHONUTF8=1 python nucleo/atlas3d/chequeo.py videos/er_midra_atrocidades/atlas/tomas --canal runa_caida
  python nucleo/atlas3d/turno.py --yo er_midra_atrocidades "python nucleo/atlas3d/render.py videos/er_midra_atrocidades/atlas/tomas/<n>.json videos/er_midra_atrocidades/atlas/render/<n>.mp4"
  python videos/er_midra_atrocidades/atlas/hud.py [<n> …] [--cuadros]  → atlas/final/<n>.mp4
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
R = "/videos/er_midra_atrocidades"
W_, H_ = 1920, 1080

_TLP = os.path.join(V, "timeline.json")
TL = json.load(open(_TLP, encoding="utf-8")) if os.path.exists(_TLP) else {"escenas": []}
FR = {f["key"]: f for e in TL["escenas"] for f in e.get("frases", [])}
ESC = {e["id"]: e for e in TL["escenas"]}
_LP = os.path.join(AQUI, "lugares.json")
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


TEX = f"{R}/atlas/papel/sombras_8k.jpg"   # sombras.jpg (9472 × 11530) a 6730 × 8192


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
    """contorno REAL de la zona (u,v de sombras.jpg) que dejó preparar_er.py en dio/<z>_pol.json."""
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


DV = 100 * 8192 / 6730                     # profundidad del papel en unidades (u ×100, v ×DV)


def luz_flash(t, uv, color=ORO_VIVO, pico=220, y=4):
    return dict(tipo="luz", xyz=[round((uv[0] - .5) * 100, 2), y, round((uv[1] - .5) * DV, 2)], color=color, dist=40, decae=1.4,
                intensidad=[[t - .01, 0], [t + .06, pico], [t + .9, 0]])


M = .4          # cada toma se renderiza .4 s de más a cada lado para el fundido con lo de alrededor (efectos.py: solape .6)

# ======================================================================= TOMAS


# ======================================================================= T1_casa · 0,05-44,8 s · intro_0 + intro_1 + intro_2 (GANCHO)
# «En lo más hondo del Reino de las Sombras hay un bosque tan oscuro que casi no ves tu propia mano. Y al fondo de ese bosque,
#  una casa. Cuando cruzas la puerta, una voz te habla desde dentro. Te dice que te vayas.» · «Te lo dice tres veces. Que te
#  marches. Que no te acerques. Que la locura brota. Y tú haces lo que hace todo el mundo en Elden Ring cuando alguien le pide
#  que se vaya. Sigues caminando.» · «Lo que había al final de esa casa no era un jefe esperándote. Era un hombre que llevaba
#  una eternidad aguantando. Y lo que aguantaba salió cuando llegaste tú.»
# DIRECCIÓN (10-dic): todo sobre el MAPA ORIGINAL del Reino de las Sombras (tecla M), sin diorama (el 3D grande va en otra toma).
#  A · «lo más hondo»: abre con el mapa ENTERO y la cámara se hunde hacia el sur, al Bosque del abismo (la zona oscura MEDIDA).
#  ★ «tan OSCURO que casi no ves tu propia MANO»: el mapa entero se apaga y solo queda la luz de una antorcha; en «mano» se
#      encoge casi a nada. «Y al FONDO de ese bosque»: la antorcha baja por el bosque hasta la Casa parroquial (lugar medido);
#      en «casa» la casa sube en losa con su brillo y la oscuridad se levanta.
#  VENTANA 1 (11,2-32,5) «Cuando cruzas la puerta…» = clip real del bosque y la puerta (intro_0) y, encima, el MG tres_avisos
#      del hilo director (17,1-32,5, no se tapa: los tres avisos y «sigues caminando» son suyos).
#  ★ «NO ERA un JEFE esperándote»: la niebla dorada de la puerta de un jefe se levanta delante de la casa y se deshace.
#  «Era un HOMBRE» = Midra (pegatina con su CARA, §R44); «una eternidad AGUANTANDO» = las grietas amarillas crecen despacio
#      bajo la casa; «SALIÓ» = revientan: destello, onda y pavesas. VENTANA 3 «cuando llegaste tú» = Midra en llamas (intro_2).
T1_G0, T1_G1 = F("intro_0") - M, E("intro_2") + M
T1_CASA = L["salon_parroquial"]["uv"] if isinstance(L.get("salon_parroquial"), dict) else L["salon_parroquial"]
T1_C = [.503, .731]                        # centro del conjunto de la casa (salón, cámara del debate, Nanaya, uvas: lugares.json)
T1_POL = ovalo(T1_C, .021, .0155, giro=-8)
T1_BOSQ = L["bosque_gracia"]
tHondo_1, tSombras_1, tBosque_1, tOscuro_1 = W("intro_0", "hondo"), W("intro_0", "sombras"), W("intro_0", "bosque"), W("intro_0", "oscuro")
tMano_1, tY_1, tFondo_1, tCasa_1 = W("intro_0", "mano"), W("intro_0", "y"), W("intro_0", "fondo"), W("intro_0", "casa")
tCuando_1, tDice_1 = W("intro_0", "cuando"), W("intro_0", "dice")
tTres_1, tMarches_1, tAcerq_1, tLocura_1, tBrota_1 = (W("intro_1", "tres"), W("intro_1", "marches"), W("intro_1", "acerques"),
                                                     W("intro_1", "locura"), W("intro_1", "brota"))
tYtu_1, tSigues_1, tCamin_1 = W("intro_1", "y"), W("intro_1", "sigues"), W("intro_1", "caminando")
tCasa2_1, tNo_1, tJefe_1, tEsper_1 = W("intro_2", "casa"), W("intro_2", "no"), W("intro_2", "jefe"), W("intro_2", "esperandote")
tHombre_1, tAguant_1, tSalio_1, tCuando3_1 = (W("intro_2", "hombre"), W("intro_2", "aguantando"), W("intro_2", "salio"),
                                              W("intro_2", "cuando"))
T1_V1 = [round(tCuando_1 + .3, 2), round(F("intro_2") - .2, 2)]   # clip de la puerta + MG tres_avisos (17,1-32,5) encima
T1_V3 = [round(tCuando3_1 - .1, 2), round(T1_G1, 2)]
# la antorcha: del centro del bosque (junto a la gracia «Bosque del abismo») baja al SO hasta la casa
T1_ANTORCHA = [[tBosque_1 - .2, .585, .656], [tY_1, .580, .662], [W("intro_0", "ese") + .1, .546, .690], [tCasa_1 - .1, .515, .721],
               [tCasa_1 + .5, .508, .727]]


def _l(g):
    return round(g - T1_G0, 3)


capas_T1 = [
    MAPA(),
    *LOSA(T1_POL, [(tCasa_1 - .15, None)], elev=.7, brillo=ORO_VIVO),
    # ★ «tan OSCURO que casi no ves tu propia MANO»: todo el mapa a negro y solo la antorcha; «mano» = la luz casi se apaga
    dict(tipo="penumbra_md1", estrella=True, ruta=[[_l(t), u, v] for t, u, v in T1_ANTORCHA], r=3.2,
         oscuro=[[tBosque_1 - .1, 0], [tOscuro_1 + .4, .95], [tCasa_1 - .4, .95], [tCasa_1 + .6, .45], [T1_V1[0] + .6, 0]],
         rK=[[tMano_1 - .5, 1], [tMano_1 + .15, .28], [tY_1 + .1, .32], [tFondo_1, 1.1]], color="#ffb45a", dy=.35,
         op=[[tBosque_1 - .15, 0], [tBosque_1 - .1, 1]]),
    # «Y al FONDO de ese bosque»: antes de verse la casa, una luz lejana se enciende donde está
    nova(tFondo_1, T1_C, t1=tCasa_1 - .1, radio=1.2, color=ORO_VIVO, cada=.8, intensidad=10),
    # «la locura BROTA» … «una eternidad AGUANTANDO» … «SALIÓ»: las grietas de la Llama Frenética bajo la casa
    dict(tipo="frenesi_md1", estrella=True, u=T1_C[0], v=T1_C[1], ramas=10, largo=6.5, ancho=.24,
         crece=[[T1_V1[1] + .1, 0], [tCasa2_1 + .3, .14], [tHombre_1, .22], [tAguant_1 + .4, .46],
                [tSalio_1 - .05, .55], [tSalio_1 + .25, 1.0]],
         estalla=_l(tSalio_1), color=FRENESI, dy=.09, semilla=23,
         op=[[T1_V1[1], 0], [T1_V1[1] + .05, 1]]),
    # ★ «NO ERA un JEFE esperándote»: la niebla dorada de jefe se levanta delante de la casa y se deshace
    dict(tipo="niebla_jefe_md1", estrella=True, u=.507, v=.7245, ancho=6.0, alto=5.2, t0=_l(tNo_1 - .25), t1=_l(tEsper_1 + .1),
         color=ORO_VIVO),
    luz_flash(tSalio_1, T1_C, color=FRENESI, pico=260, y=3),
    polvo(tSalio_1 + .02, 1.1, u=T1_C[0], v=T1_C[1], radio=.03, n=40, tam=.9, vel=1.2, sube=.9, vida=1.4, color="#c9a14a",
          trozos=0, op=.8, semilla=61),
]

camara_T1 = [
    cam(T1_G0, .50, .53, 168, 64, 0),                           # el Reino de las Sombras entero, como al abrir el mapa
    cam(tSombras_1 + .5, .55, .62, 92, 60, -5),                 # «lo más hondo»: se hunde hacia el sur
    cam(tOscuro_1 + .3, .577, .660, 38, 56, -10),               # «un bosque tan oscuro»
    cam(tMano_1 + .2, .581, .661, 24, 58, -13),                 # «tu propia mano»: pegada a la poca luz que queda
    cam(W("intro_0", "ese") + .2, .548, .690, 30, 55, -18),     # «al fondo de ese bosque»: sigue a la antorcha
    cam(tCasa_1 + .3, .512, .724, 24, 53, -22),                 # «una casa»
    cam(T1_V1[0] + .2, .510, .726, 23, 53, -23),
    cam(T1_V1[1], .520, .714, 30, 50, -27),                     # vuelve tras tres_avisos: a ras, por el lado del bosque
    cam(tNo_1 - .2, .507, .728, 17, 60, -7),                    # «no era un jefe esperándote»: delante de la puerta
    cam(tHombre_1, .506, .729, 15, 64, 0),
    cam(tAguant_1 + .3, .505, .730, 13.5, 66, 4),               # «aguantando»: encima, cada vez más cerca
    cam(tSalio_1 - .05, .505, .730, 13.8, 66, 5),
    cam(tSalio_1 + .6, .505, .730, 24, 61, 7),                  # «salió»: el estallido empuja la cámara atrás
    cam(T1_G1, .505, .730, 26, 60, 8),
]

HUD_T1 = [
    dict(tipo="zona", t=T1_G0, texto="Reino de las Sombras"),
    dict(tipo="marcador", ancla="sombras", t0=tSombras_1 + .2, t1=tBosque_1 - .2, titulo="Reino de las Sombras", lado="arriba",
         largo=40, icono="compass"),
    dict(tipo="zona", t=tBosque_1 - .1, texto="Bosque del abismo"),
    dict(tipo="marcador", ancla="gracia", t0=tOscuro_1 + .1, t1=tMano_1 - .4, titulo="Bosque del abismo", sub="lugar de gracia",
         icono="site_of_grace", lado="abajo", largo=60),
    dict(tipo="marcador", ancla="casa", t0=tCasa_1 - .05, t1=T1_V1[0] + .1, titulo="Casa parroquial de Midra", lado="arriba",
         largo=70),
    # promesa visual (director, 10-dic): «al fondo de ese bosque, UNA CASA» = foto REAL del exterior (clip scene-064, sin subtítulos)
    dict(tipo="pegatina", ruta="atlas/fotos/casa_midra.png", slug="casa_midra", xy=(1470, 470), anc="cm", t0=tFondo_1 + .2,
         t1=T1_V1[0] + .1, tam=540, giro=2.5, titulo="Casa parroquial"),
    dict(tipo="marcador", ancla="casa", t0=tCasa2_1 - .1, t1=tNo_1 - .3, titulo="Casa parroquial de Midra", lado="abajo", largo=60),
    dict(tipo="pegatina", slug="midra", ruta="atlas/fotos/midra_cara.png", ancla="casa_cara", xy=[330, 330], anc="cm",   # fija a la izq. del anillo: entera (≥ 40 px del borde) y sin tocar el letrero de la zona
         t0=tHombre_1 - .1, t1=tSalio_1 - .05, tam=300, giro=-3, titulo="Midra"),
]

toma("T1_casa", T1_G0, T1_G1, capas_T1, camara_T1, hud=HUD_T1,
     anclas=anclas(sombras=[.575, .655, .5], gracia=[T1_BOSQ[0], T1_BOSQ[1], .5], casa=[T1_C[0], T1_C[1], 1.0], casa_cara=[T1_C[0], T1_C[1], 2.2]),
     desenfoque=[[T1_G0, 6], [tSombras_1 + .5, 8], [tMano_1, 9], [T1_V1[1], 8], [tHombre_1, 9], [T1_G1, 8]],
     estrella=["«tan oscuro que casi no ves tu propia mano» → el mapa ENTERO se apaga y solo queda la luz de una antorcha, que en "
               "«mano» se encoge casi a nada y luego baja por el bosque hasta la casa → principio 2 (el verbo le pasa al mapa)",
               "«no era un jefe esperándote» → la niebla dorada de la puerta de un jefe se levanta y se deshace en pavesas → "
               "principio 4",
               "«lo que aguantaba salió» → las grietas amarillas que crecían bajo la casa revientan (destello, onda, pavesas) → "
               "principio 1"])
VENTANAS["T1_casa"] = [[*T1_V1, "intro_0 + MG tres_avisos"], [*T1_V3, "intro_2"]]


# ======================================================================= T2_ancianos · ≈149-185,6 s · p5_1 + p5_2 + p5_3 (N.º 5)
# «Para llegar a la casa de Midra hay que cruzar el Bosque del abismo. Y por él rondan unos viejos con báculo y la cabeza como un
#  racimo de uvas. Los ancianos intocables.» · «Si te alcanzan, la locura te llena hasta matarte. Casi todo el mundo cruzó ese
#  bosque igual: agachado, escondido entre los árboles, rezando para que no lo vieran.» · «Y de todos los que rondan el bosque,
#  uno solo lleva un talismán: el que vaga más cerca de la Iglesia en ruinas, al sureste. La Exaltación del anciano…»
# DIRECCIÓN (10-dic): mapa ORIGINAL; el bosque sube en losa con su contorno MEDIDO (zona oscura del papel, rejilla plan_t1.jpg).
#  «cruzar el BOSQUE» = ruta de la gracia del bosque a la casa + losa del bosque. VENTANA 1 «rondan unos viejos… uvas» = clip
#  real de un intocable (p5_1). ★ «Los ANCIANOS INTOCABLES» = cada anciano es un RACIMO de uvas-ojo encendidas que ronda su lazo
#  (patrullas ilustrativas dentro del bosque; el del talismán, en su sitio MEDIDO). ★ «si te ALCANZAN, la LOCURA te llena hasta
#  MATARTE» = uno se lanza sobre el jugador y el medidor de locura se llena muesca a muesca y revienta. «agachado» = conos de
#  vista que barren el suelo y el jugador que se cuela entre ellos; VENTANA 2 = clip real del jugador agachado (p5_2).
#  «uno SOLO» = se apagan todos menos el del talismán; «la Iglesia en ruinas» (marcador); ★ «al SURESTE» = una rosa de los
#  vientos gira y su aguja se clava hacia la iglesia. La ficha del talismán del hilo director entra en «La Exaltación» (corte).
T2_G0, T2_G1 = F("p5_1") - M, W("p5_3", "exaltacion") + .35
T2_BOSQ = [[.470, .625], [.520, .615], [.560, .618], [.600, .605], [.645, .610], [.655, .640], [.660, .675], [.645, .690],
           [.600, .700], [.560, .705], [.520, .700], [.490, .690], [.470, .660]]
T2_BC = [.565, .660]
T2_TAL = L["talisman_anciano"]
T2_IGL = L["iglesia_ruinas"]
T2_JUG = [.541, .684]                      # donde el anciano alcanza al jugador
T2_ROSA = [.592, .683]
tCasa_2, tCruzar_2, tBosque_2, tRondan_2 = W("p5_1", "casa"), W("p5_1", "cruzar"), W("p5_1", "bosque"), W("p5_1", "rondan")
tAncianos_2, tIntoc_2 = W("p5_1", "ancianos"), W("p5_1", "intocables")
tAlcanzan_2, tLocura_2, tMatarte_2 = W("p5_2", "alcanzan"), W("p5_2", "locura"), W("p5_2", "matarte")
tCasi_2, tAgachado_2 = W("p5_2", "casi"), W("p5_2", "agachado")
tTodos_2, tSolo_2, tTalisman_2 = W("p5_3", "todos"), W("p5_3", "solo"), W("p5_3", "talisman")
tVaga_2, tIglesia_2, tSureste_2 = W("p5_3", "vaga"), W("p5_3", "iglesia"), W("p5_3", "sureste")
T2_V1 = [round(tRondan_2 - .15, 2), round(tAncianos_2 - .8, 2)]
T2_V2 = [round(tAgachado_2 - .1, 2), round(E("p5_2") - .3, 2)]


def _l2(g):
    return round(g - T2_G0, 3)


T2_ANC = [dict(u=.522, v=.655, r=.007, vel=.30, fase=0.0), dict(u=.553, v=.676, r=.008, vel=-.28, fase=1.2),
          dict(u=.598, v=.668, r=.007, vel=.33, fase=2.5), dict(u=.575, v=.638, r=.008, vel=-.30, fase=4.0),
          dict(u=.640, v=.652, r=.007, vel=.30, fase=.7), dict(u=T2_TAL[0], v=T2_TAL[1], r=.006, vel=-.25, fase=3.0)]
for k, a in enumerate(T2_ANC):
    a["t"] = _l2(tAncianos_2 - .3 + k * .3)
T2_SIGILO = [[tCasi_2 + .3, .614, .628], [tAgachado_2 - .1, .586, .648], [T2_V2[1] - .2, .566, .660], [tTodos_2 + .1, .548, .672]]

capas_T2 = [
    MAPA(),
    *LOSA(T2_BOSQ, [(tBosque_2 - .1, tAgachado_2 + .5)], elev=.55, brillo=ORO_VIVO),
    ruta([L["bosque_gracia"], [.567, .662], [.548, .676], [.528, .694], [.512, .712], [.508, .724]], tCruzar_2 - .1, 2.0,
         ancho=.45),
    # ★ «Los ANCIANOS INTOCABLES»: racimos de uvas-ojo que rondan; «si te ALCANZAN» uno se lanza; «agachado» = conos de vista;
    #   «uno SOLO» = solo queda encendido el del talismán (lugar medido)
    dict(tipo="racimos_md2", estrella=True, ancianos=T2_ANC, tam=1.7,
         conos=[[_l2(tCasi_2 + .1), 0], [_l2(tCasi_2 + .7), 1], [_l2(tTodos_2 - .4), 1], [_l2(tTodos_2 + .2), 0]],
         persigue=dict(i=1, t0=_l2(tAlcanzan_2 - .1), t1=_l2(tAlcanzan_2 + .9), a=T2_JUG), destaca=dict(i=5, t=_l2(tSolo_2)),
         op=[[tAncianos_2 - .4, 0], [tAncianos_2 - .3, 1]]),
    # ★ «la LOCURA te llena hasta MATARTE»: medidor de locura de muescas alrededor del jugador que revienta en «matarte»
    dict(tipo="locura_md2", estrella=True, u=T2_JUG[0], v=T2_JUG[1], radio=1.1,
         llena=[[_l2(tLocura_2 - .2), 0], [_l2(tMatarte_2 - .05), 1]], revienta=_l2(tMatarte_2),
         op=[[tAlcanzan_2 - .2, 0], [tAlcanzan_2, 1], [tCasi_2 - .2, 1], [tCasi_2 + .2, 0]]),
    # «agachado, escondido entre los árboles»: el jugador se cuela entre los conos
    dict(tipo="jugador_md1", ruta=[[_l2(t), u, v] for t, u, v in T2_SIGILO], tam=.8, t1=_l2(tTodos_2 + .4),
         op=[[tCasi_2 + .2, 0], [tCasi_2 + .3, 1]]),
    # ★ «al SURESTE»: la rosa de los vientos gira y su aguja se clava hacia la Iglesia en ruinas (lugar medido)
    dict(tipo="rosa_md2", estrella=True, u=T2_ROSA[0], v=T2_ROSA[1], radio=2.8, t0=tSureste_2 - .35, giro=1.1, apunta=T2_IGL,
         op=[[tSureste_2 - .4, 0], [tSureste_2 - .35, 1]]),
]

camara_T2 = [
    cam(T2_G0, .570, .660, 70, 52, 0),
    cam(tCruzar_2, .556, .674, 52, 56, -6),                 # «cruzar»: la ruta baja de la gracia a la casa
    cam(tRondan_2 - .2, .560, .668, 46, 58, -8),
    cam(T2_V1[1], .588, .662, 44, 56, 6),                   # vuelve de la VENTANA 1 sobre el bosque: brotan los racimos
    cam(tIntoc_2 + .6, .586, .664, 40, 57, 8),
    cam(tAlcanzan_2 + .2, .546, .681, 22, 62, 12),          # «si te alcanzan»: encima del jugador
    cam(tMatarte_2 + .4, .546, .681, 19, 64, 14),
    cam(tCasi_2 + .3, .577, .659, 36, 60, 4),               # «casi todo el mundo»: atrás, conos y jugador
    cam(T2_V2[0], .568, .662, 31, 61, 0),
    cam(T2_V2[1], .582, .664, 34, 58, -4),
    cam(tTodos_2 + .2, .592, .665, 40, 55, -6),
    cam(tSolo_2 + .3, .625, .685, 22, 60, -10),             # «uno solo»: el del talismán
    cam(tVaga_2, .640, .689, 26, 59, -13),
    cam(tIglesia_2 + .2, .656, .695, 30, 58, -16),          # «la Iglesia en ruinas»
    cam(tSureste_2 - .1, .642, .694, 34, 60, -14),          # «al sureste»: rosa + iglesia en cuadro
    cam(T2_G1, .642, .694, 36, 60, -14),
]

HUD_T2 = [
    dict(tipo="zona", t=T2_G0, texto="Bosque del abismo"),
    dict(tipo="marcador", ancla="casa2", t0=tCasa_2 - .1, t1=tBosque_2 - .2, titulo="Casa parroquial de Midra", lado="abajo",
         largo=50),
    dict(tipo="marcador", ancla="bosque", t0=tBosque_2 + .1, t1=T2_V1[0] + .1, titulo="Bosque del abismo", lado="arriba", largo=60),
    dict(tipo="marcador", ancla="anc5", t0=tTalisman_2 - .1, t1=tIglesia_2 - .3, titulo="Exaltación del anciano", sub="talismán",
         lado="arriba", largo=55),
    dict(tipo="marcador", ancla="iglesia", t0=tIglesia_2 - .1, t1=T2_G1, titulo="Iglesia en ruinas", icono="church", lado="arriba",
         largo=50),
]

toma("T2_ancianos", T2_G0, T2_G1, capas_T2, camara_T2, hud=HUD_T2,
     anclas=anclas(casa2=[.508, .724, .8], bosque=[T2_BC[0], T2_BC[1], .8], anc5=[T2_TAL[0], T2_TAL[1], 1.2],
                   iglesia=[T2_IGL[0], T2_IGL[1], .6]),
     desenfoque=[[T2_G0, 7], [tCruzar_2, 8], [tAlcanzan_2 + .2, 9], [tCasi_2 + .3, 8], [tSolo_2 + .3, 9], [T2_G1, 8]],
     estrella=["«los ancianos intocables» → cada anciano es un RACIMO de uvas-ojo encendidas que ronda su lazo; «uno solo» "
               "apaga a todos menos el del talismán → principio 1 (lo que la voz describe, dibujado)",
               "«si te alcanzan, la locura te llena hasta matarte» → un racimo se lanza sobre el jugador, el medidor de locura se "
               "llena muesca a muesca y revienta en «matarte» → principio 2",
               "«al sureste» → una rosa de los vientos gira sobre el papel y su aguja se clava hacia la Iglesia en ruinas, con un "
               "haz que corre hasta ella → principio 4"])
VENTANAS["T2_ancianos"] = [[*T2_V1, "p5_1 intocable"], [*T2_V2, "p5_2 agachado"]]



# ----------------------------------------------------------------------- T3 · N.º 4 «La servidumbre que se quedó ciega» (p4_3-p4_4)
#  ★ «ABRE esos manuales para ver qué FRASCO desbloquea. Nadie lee el PÁRRAFO de arriba»: los tres manuales flotan sobre su
#  sitio REAL (Fextralife ValnetMap + afín), se abren, el frasco sale brillando y el párrafo de arriba se enciende en oro;
#  «fíjate DÓNDE ESTÁN» = bajan a su sitio y queda un anillo; VENTANA 1 = clip real del cadáver del manual en el bosque;
#  ★ «un cuarto OSCURO lleno de RATAS» = charco de oscuridad con ratas de ojos rojos sobre el manual 3; «no dice cómo SALIERON»
#  = pisadas de la casa a los dos cadáveres que se borran a medio camino; «su dueño ya NO VEÍA» = se cierran los párpados del
#  espectador; «la casa sigue HABITADA» = velas que se encienden en cada sala medida; VENTANA 2 = clip de los muertos de dentro;
#  ★ «las primeras llamas que FABRICAS … las recoges en un BALCÓN … te la LANZA A LA CARA» = una llama brota sobre cada manual,
#  vuela al balcón real (Llama frenética emergente) y de ahí sale disparada a la cámara: fogonazo.
T3_G0, T3_G1 = F("p4_3") - M, E("p4_4") + .35
T3_M1, T3_M2, T3_M3, T3_BAL = L["manual1"], L["manual2"], L["manual3"], L["llama_emergente"]
T3_PUERTA = [.506, .716]                   # entrada de la casa (Uva hinchada «upon entering Midra's Manse», lugar medido)
tAbre_3, tFrasco_3, tNadie_3, tParrafo_3 = W("p4_3", "abre"), W("p4_3", "frasco"), W("p4_3", "nadie"), W("p4_3", "parrafo")
tFijate_3, tDonde_3, tDos_3, tFuera_3 = W("p4_3", "fijate"), W("p4_3", "donde"), W("p4_3", "dos"), W("p4_3", "fuera")
tSolo_3, tTercero_3, tCuarto_3, tLleno_3 = W("p4_3", "solo"), W("p4_3", "tercero"), W("p4_3", "cuarto"), W("p4_3", "lleno")
tJuego_3, tSalieron_3, tDueno_3, tVeia_3 = W("p4_4", "juego"), W("p4_4", "salieron"), W("p4_4", "dueno"), W("p4_4", "veia")
tCasa_3, tHabitada_3, tMuertos_3, tCiego_3 = W("p4_4", "casa"), W("p4_4", "habitada"), W("p4_4", "muertos"), W("p4_4", "ciego")
tPrimeras_3, tFabricas_3, tRecoges_3, tBalcon_3 = W("p4_4", "primeras"), W("p4_4", "fabricas"), W("p4_4", "recoges"), W("p4_4", "balcon")
tJusto_3, tLanza_3, tCara_3 = W("p4_4", "justo"), W("p4_4", "lanza", 1), W("p4_4", "cara")
T3_V1 = [round(tDos_3 + .05, 2), round(tSolo_3 - .15, 2)]     # clip 043: cadáver del bosque recogiendo el manual
T3_V2 = [round(tMuertos_3 - .55, 2), round(tCiego_3 + .45, 2)]


def _l3(g):
    return round(g - T3_G0, 3)


T3_VELAS = [L[k] for k in ("salon_parroquial", "diario", "nanaya", "camara_debate", "midra_jefe", "camara_2piso", "uva1", "uva2",
                           "uva3", "manual3")]
capas_T3 = [
    MAPA(),
    # ★ los tres manuales sobre su sitio real: se abren, sale el FRASCO, se enciende el PÁRRAFO que nadie lee, bajan a su sitio
    dict(tipo="libros_md3", estrella=True, tam=3.4, alto=3.4, t1=tJuego_3 + 1.6,
         libros=[dict(u=m[0], v=m[1], t=_l3(tAbre_3 - .25 + k * .22)) for k, m in enumerate((T3_M1, T3_M2, T3_M3))],
         frasco=_l3(tFrasco_3 - .15), sale=[[tParrafo_3 - .3, 0], [tParrafo_3 + .15, 1], [tFijate_3 - .1, 1], [tFijate_3 + .3, 0]],
         cae=_l3(tDonde_3 - .2), op=[[tAbre_3 - .3, 0], [tAbre_3 - .25, 1]]),
    # ★ «en un cuarto OSCURO lleno de RATAS»: charco negro y ratas de ojos rojos sobre el manual 3
    dict(tipo="ratas_md3", estrella=True, u=T3_M3[0], v=T3_M3[1], radio=2.0, n=34, tam=.55, t0=tCuarto_3 - .3,
         crece=_l3(tLleno_3 - .2), t1=tJuego_3 + .2),
    # «el juego no dice cómo SALIERON»: pisadas de la puerta hacia cada cadáver que se borran a medio camino
    dict(tipo="huellas", ruta=[T3_PUERTA, [.515, .706], [.527, .697], T3_M2], t0=tJuego_3 - .1, dur=1.5, paso=1.1, tam=1.0,
         color="#f3dfa6", op=[[tJuego_3 - .15, 1], [tSalieron_3 + .5, 1], [tDueno_3, 0]]),
    dict(tipo="huellas", ruta=[T3_PUERTA, [.497, .700], [.486, .676], [.476, .656], T3_M1], t0=tJuego_3 + .15, dur=1.6, paso=1.1,
         tam=1.0, color="#f3dfa6", op=[[tJuego_3 + .1, 1], [tSalieron_3 + .6, 1], [tDueno_3 + .1, 0]]),
    # «su dueño ya NO VEÍA»: se cierran los párpados del espectador y la vista se vela de rojo quemado
    dict(tipo="parpado_md3", cierra=[[_l3(tDueno_3 - .1), 0], [_l3(tVeia_3 + .2), .88], [_l3(tCasa_3 - .4), .88],
                                    [_l3(tCasa_3 + .25), 0]], t0=tDueno_3 - .1),
    # «la casa sigue HABITADA» → velas en cada sala medida; ★ «FABRICAS … BALCÓN … te la LANZA A LA CARA»
    dict(tipo="llamas_md3", estrella=True, t0=tHabitada_3 - .3, velas=T3_VELAS, habitada=_l3(tHabitada_3 - .2),
         de=[T3_M1, T3_M2, T3_M3], balcon=T3_BAL, fabrica=_l3(tFabricas_3 - .3), lanza=_l3(tLanza_3 - .15), vuelo=.9, fogonazo=.6),
]

camara_T3 = [
    cam(T3_G0, .498, .684, 46, 55, 0),
    cam(tAbre_3 + .5, .495, .684, 40, 54, 0),               # los tres manuales en cuadro
    cam(tParrafo_3 - .2, .506, .697, 36, 52, 3),            # «el párrafo de arriba»
    cam(tDonde_3, .503, .690, 46, 58, 0),
    cam(T3_V1[0], .503, .690, 46, 58, 0),
    cam(T3_V1[1], .500, .694, 44, 58, -3),                  # «fuera de la casa»: los dos anillos del bosque y la casa
    cam(tTercero_3 + .2, .510, .718, 26, 60, 5),
    cam(tLleno_3 + .4, T3_M3[0], T3_M3[1], 15, 64, 8),      # «lleno de ratas»
    cam(tJuego_3 + .2, .506, .698, 34, 58, 2),              # pisadas hacia los cadáveres
    cam(tVeia_3, .506, .704, 30, 58, 0),
    cam(tHabitada_3 - .2, .504, .728, 21, 57, -6),          # «la casa sigue habitada»
    cam(T3_V2[0], .504, .728, 20, 57, -6),
    cam(T3_V2[1], .500, .696, 44, 55, -2),                  # los tres manuales y el balcón en cuadro
    cam(tRecoges_3, .510, .722, 28, 55, 3),
    cam(tJusto_3, T3_BAL[0], T3_BAL[1], 16, 48, 8),         # el balcón, cámara baja: la llama viene a la cara
    cam(T3_G1, T3_BAL[0], T3_BAL[1], 14, 47, 9),
]

HUD_T3 = [
    dict(tipo="zona", t=T3_G0, texto="Casa parroquial de Midra"),
    dict(tipo="marcador", ancla="m1", t0=tDonde_3 + .2, t1=T3_V1[0] + .1, titulo="Manual 1", sub="cadáver en el bosque",
         lado="arriba", largo=45),
    dict(tipo="marcador", ancla="m2", t0=tDonde_3 + .35, t1=T3_V1[0] + .1, titulo="Manual 2", sub="cadáver en el bosque",
         lado="arriba", largo=45),
    dict(tipo="marcador", ancla="m3", t0=tSolo_3 - .1, t1=tJuego_3, titulo="Manual 3", sub="cuarto de las ratas", lado="arriba",
         largo=55),
    dict(tipo="marcador", ancla="bal", t0=tBalcon_3 - .2, t1=tLanza_3 - .3, titulo="Balcón de la casa",
         sub="Llama frenética emergente", lado="arriba", largo=50),
]

toma("T3_manuales", T3_G0, T3_G1, capas_T3, camara_T3, hud=HUD_T3,
     anclas=anclas(m1=[T3_M1[0], T3_M1[1], .5], m2=[T3_M2[0], T3_M2[1], .5], m3=[T3_M3[0], T3_M3[1], .5],
                   bal=[T3_BAL[0], T3_BAL[1], 1.4]),
     desenfoque=[[T3_G0, 7], [tParrafo_3 - .2, 8], [tDueno_3, 8], [tVeia_3 + .3, 15], [tCasa_3 - .3, 15], [tCasa_3 + .4, 8],
                 [tJusto_3, 9], [T3_G1, 9]],
     estrella=["«abre esos manuales para ver qué frasco desbloquea. Nadie lee el párrafo de arriba» → los tres manuales flotan "
               "sobre su sitio real y se abren: el frasco sale brillando y el párrafo de arriba se enciende en oro, sin que nadie "
               "lo mire → principio 1 (lo que la voz describe, dibujado)",
               "«un cuarto oscuro lleno de ratas» → un charco de oscuridad se abre sobre el manual 3 y lo llenan ratas de ojos "
               "rojos que corretean → principio 2",
               "«las primeras llamas que fabricas… te la lanza a la cara» → una llama brota sobre cada manual, vuela al balcón real "
               "y sale disparada contra la cámara: fogonazo → principio 4"])
VENTANAS["T3_manuales"] = [[*T3_V1, "p4_3 cadaver del manual"], [*T3_V2, "p4_4 muertos de la casa"]]


# ----------------------------------------------------------------------- T4 · N.º 3 «La condena dorada» (p3_1-p3_2)
#  ★ «hay que BAJAR a las Catacumbas de Luz Oscura» = el papel se abre en un pozo con escalera en espiral sobre su entrada real;
#  «al fondo te espera Jori» = la ruta baja por dentro hasta su sitio medido; ★ «el bosque estaba PROHIBIDO» = una barrera de
#  púas doradas brota en el paso; «lo MATAS» = las púas saltan; VENTANA = clip real de la entrada al bosque; ★ «un RECUERDO
#  SIN USAR» = un recuerdo sube sobre Jori y parpadea como archivo roto; «COMO MIDRA» = un hilo de luz hasta el recuerdo de Midra
#  en su casa; «lo DEJARON FUERA» = el de Jori se agrieta y cae en ceniza; «GUARDANDO LA PUERTA» = la barrera vuelve, espectral.
T4_G0, T4_G1 = F("p3_1") - M, W("p3_2", "quedo", 1) - .05     # acaba antes del clip 062 (puerta → Bosque del abismo)
T4_CAT, T4_JOR, T4_MID = L["catacumbas"], L["jori"], L["midra_jefe"]
tEntrar_4, tBajar_4, tCatac_4, tFondo_4 = W("p3_1", "entrar"), W("p3_1", "bajar"), W("p3_1", "catacumbas"), W("p3_1", "fondo")
tJori_4, tProhib_4, tGuardaba_4, tMatas_4 = W("p3_1", "jori"), W("p3_1", "prohibido"), W("p3_1", "guardaba"), W("p3_1", "matas")
tPasas_4 = W("p3_1", "pasas")
tQuedo_4, tRecuerdo_4, tSin_4, tJefe_4 = W("p3_2", "quedo"), W("p3_2", "recuerdo"), W("p3_2", "sin"), W("p3_2", "jefe")
tComo_4, tDejaron_4, tGuardando_4, tNadie_4 = W("p3_2", "como"), W("p3_2", "dejaron"), W("p3_2", "guardando"), W("p3_2", "nadie")
T4_V1 = [round(tPasas_4 - .3, 2), round(F("p3_2") + 1.9, 2)]


def _l4(g):
    return round(g - T4_G0, 3)


capas_T4 = [
    MAPA(),
    # ★ «hay que BAJAR a las Catacumbas de Luz Oscura»: pozo con escalera en espiral sobre la entrada real
    dict(tipo="descenso_md4", estrella=True, u=T4_CAT[0], v=T4_CAT[1], t0=tBajar_4 - .15, dur=2.4, radio=1.5, hondo=7,
         t1=tJori_4 + .6),
    # «al fondo te espera Jori»: la ruta baja por dentro hasta él
    ruta([T4_CAT, [.618, .592], [.632, .598], [.643, .603], T4_JOR], tFondo_4 - .15, 1.4, color="#bcd2ff", ancho=.4),
    # ★ «el bosque estaba PROHIBIDO, y él guardaba el paso. Lo MATAS … guardando la PUERTA»: barrera de púas en el paso
    dict(tipo="sello_md4", estrella=True, de=[.636, .613], a=[.665, .616], curva=.3, n=13, alto=2.6, t0=tProhib_4 - .2,
         dur=1.1, rompe=_l4(tMatas_4 + .05)),
    # ★ «un RECUERDO SIN USAR … COMO MIDRA … lo DEJARON FUERA»
    dict(tipo="recuerdo_md4", estrella=True, tam=3.0, alto=3.2,
         orbes=[dict(u=T4_JOR[0], v=T4_JOR[1], t=_l4(tQuedo_4 - .1)), dict(u=T4_MID[0], v=T4_MID[1], t=_l4(tJefe_4 - .2))],
         glitch=[_l4(tSin_4 - .1), _l4(tJefe_4 - .2)], enlaza=_l4(tComo_4), apaga=_l4(tDejaron_4),
         sale=[[tJefe_4 - .25, 0], [tJefe_4 - .1, 1]], op=[[tQuedo_4 - .15, 0], [tQuedo_4 - .1, 1]]),
]

camara_T4 = [
    cam(T4_G0, .590, .640, 52, 55, 0),                      # «para entrar en el Bosque del abismo»
    cam(tBajar_4 - .2, .600, .606, 36, 58, -4),
    cam(tCatac_4 + .4, T4_CAT[0], T4_CAT[1] + .004, 20, 64, -6),   # el pozo de las catacumbas
    cam(tFondo_4 + .3, .628, .600, 20, 61, 0),              # travelling lateral por dentro hasta Jori
    cam(tJori_4 + .3, T4_JOR[0] + .012, T4_JOR[1] + .004, 20, 58, 6),  # Jori a la izquierda (el retrato del director va a la der.)
    cam(tProhib_4 - .1, .650, .612, 23, 56, 4),             # la barrera brota en el paso
    cam(T4_V1[0], .650, .612, 25, 58, 6),
    cam(T4_V1[1], T4_JOR[0], T4_JOR[1], 30, 54, -4),        # vuelve del clip: el recuerdo sobre Jori
    cam(tJefe_4 - .1, .585, .670, 62, 58, -8),              # «jefe de recuerdo, como Midra»: Jori y la casa, el hilo entre los dos
    cam(tDejaron_4 + .2, .600, .655, 64, 58, -6),
    cam(T4_G1, .612, .640, 58, 58, -5),
]

HUD_T4 = [
    dict(tipo="zona", t=T4_G0, texto="Bosque del abismo"),
    dict(tipo="marcador", ancla="cat", t0=tCatac_4 - .1, t1=tFondo_4 + .4, titulo="Catacumbas de Luz Oscura", lado="arriba",
         largo=55),
    dict(tipo="marcador", ancla="jor", t0=tJori_4 - .1, t1=tProhib_4 - .2, titulo="Jori, inquisidor anciano", lado="arriba",
         largo=50),
    dict(tipo="marcador", ancla="mid", t0=tComo_4, t1=tDejaron_4 + .6, titulo="Midra", sub="jefe de recuerdo", lado="arriba",
         largo=45),
]

toma("T4_jori", T4_G0, T4_G1, capas_T4, camara_T4, hud=HUD_T4,
     anclas=anclas(cat=[T4_CAT[0], T4_CAT[1], .4], jor=[T4_JOR[0], T4_JOR[1], .6], mid=[T4_MID[0], T4_MID[1], 3.6]),
     desenfoque=[[T4_G0, 7], [tCatac_4, 9], [tJori_4, 8], [tComo_4 - .3, 7], [T4_G1, 7]],
     estrella=["«hay que bajar a las Catacumbas de Luz Oscura» → el papel se abre en un pozo con escalera en espiral sobre su "
               "entrada real y una luz baja por ella → principio 1",
               "«el bosque estaba prohibido, y él guardaba el paso. Lo matas» → una barrera de púas doradas brota en el paso y "
               "salta en pedazos al matarlo → principio 2",
               "«un recuerdo sin usar… como Midra… lo dejaron fuera» → un recuerdo parpadea sobre Jori como archivo roto, un hilo "
               "lo une al de Midra y se deshace en ceniza → principio 4"])
VENTANAS["T4_jori"] = [[*T4_V1, "p3_1 entrada al bosque"]]


# ----------------------------------------------------------------------- T5 · N.º 3 · la fila de ejecutados (p3_4)
#  «al llegar a la casa de Midra» = la cámara baja por el camino real hasta la entrada; ★ «una FILA de cuerpos. DECAPITADOS.
#  Con el cuello ENSARTADO en púas doradas» = diez siluetas de rodillas se alzan frente a la entrada y una púa dorada les sube
#  por el cuello, una tras otra; VENTANA = clip real de la fila; «la cruza CORRIENDO para llegar a la GRACIA» = el jugador
#  pasa a la carrera entre ellos hasta la gracia (Salón de la casa parroquial, lugar medido).
T5_G0, T5_G1 = F("p3_4") - M, E("p3_4") + .15
T5_GRACIA = L["salon_parroquial"]
T5_FILA = ([.4985, .7105], [.5155, .7092])      # frente a la entrada (Uva hinchada «upon entering»), según el clip real
tLlegar_5, tPrimero_5, tEntrada_5, tFila_5 = W("p3_4", "llegar"), W("p3_4", "primero"), W("p3_4", "entrada"), W("p3_4", "fila")
tDecap_5, tCuello_5, tPuas_5 = W("p3_4", "decapitados"), W("p3_4", "cuello"), W("p3_4", "puas")
tCasi_5, tCorriendo_5, tGracia_5 = W("p3_4", "casi"), W("p3_4", "corriendo"), W("p3_4", "gracia")
T5_V1 = [round(tCuello_5 - .1, 2), round(tCasi_5 - .3, 2)]


def _l5(g):
    return round(g - T5_G0, 3)


capas_T5 = [
    MAPA(),
    ruta([L["bosque_gracia"], [.548, .676], [.528, .694], [.514, .706], [.507, .711]], tLlegar_5 - .1, 2.2, ancho=.4,
         color="#e9d6a0"),
    # ★ «una FILA de cuerpos. DECAPITADOS. Con el cuello ENSARTADO en púas doradas»
    dict(tipo="picas_md4", estrella=True, de=T5_FILA[0], a=T5_FILA[1], n=10, tam=.34, t0=tFila_5 - .3, dur=1.3,
         ensarta=_l5(tDecap_5 + .2)),
    # «la cruza CORRIENDO para llegar a la GRACIA»
    dict(tipo="jugador_md1", ruta=[[_l5(T5_V1[1] + .1), .514, .705], [_l5(tCorriendo_5 + .2), .507, .714],
                                   [_l5(tGracia_5 - .1), T5_GRACIA[0], T5_GRACIA[1]]], tam=.35,
         op=[[T5_V1[1] + .05, 0], [T5_V1[1] + .15, 1]]),
]

camara_T5 = [
    cam(T5_G0, .528, .692, 34, 56, -6),                     # el camino desde el bosque
    cam(tPrimero_5, .510, .708, 20, 54, -2),
    cam(tFila_5 + .3, .507, .7105, 7.5, 46, 0),             # la fila frente a la entrada
    cam(tDecap_5 + .6, .507, .7105, 6.2, 44, 2),
    cam(T5_V1[0], .507, .7105, 6.2, 44, 2),
    cam(T5_V1[1], .507, .716, 6.0, 50, -2),                 # «corriendo hacia la gracia»: la cámara le sigue de cerca
    cam(T5_G1, .5083, .723, 5.6, 52, -4),
]

HUD_T5 = [
    dict(tipo="zona", t=T5_G0, texto="Casa parroquial de Midra"),
    dict(tipo="marcador", ancla="ent", t0=tEntrada_5 - .2, t1=tFila_5 + .2, titulo="Entrada", lado="arriba", largo=40),
    dict(tipo="marcador", ancla="gra", t0=tCorriendo_5, t1=T5_G1, titulo="Salón de la casa parroquial", sub="gracia",
         lado="arriba", largo=45),
]

toma("T5_fila", T5_G0, T5_G1, capas_T5, camara_T5, hud=HUD_T5,
     anclas=anclas(ent=[.506, .713, .5], gra=[T5_GRACIA[0], T5_GRACIA[1], .5]),
     desenfoque=[[T5_G0, 8], [tFila_5, 9], [T5_G1, 9]],
     estrella=["«una fila de cuerpos. Decapitados. Con el cuello ensartado en púas doradas» → diez siluetas de rodillas se "
               "alzan frente a la entrada y una púa dorada les sube por el cuello, una tras otra, con su destello → principio 1"])
VENTANAS["T5_fila"] = [[*T5_V1, "p3_4 fila de ejecutados"]]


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
