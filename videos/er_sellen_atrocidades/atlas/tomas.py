# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de «5 atrocidades de SELLEN» (Runa Caída, 24-dic-2026; sesión Gavilán).
Mecanismo copiado de videos/er_rennala_atrocidades/atlas/tomas.py (helpers F/E/W, toma() con paso a local, CONTRATO DEL HUD,
hud.py, preparar_er.py, sfx_tomas.py); las FORMAS son nuevas (capas `_sl` al final de nucleo/atlas3d/atlas.js; §R51/§R58: nada de
Lugares, Midra, Bayle, Zampaheces ni Rennala se repite). Receta §R73 para ER: estilo_atlas3d §12. Atlas 20-30 % y al INICIO (§R64).
PAPEL = `ti_mundo_8k.jpg`, orientación original (giro ≤ ±35°). Lugares en `_medir/lugares_sl.json` = marcadores de Fextralife con
la afín `_kit_atlas3d/mapas/er/afin_fextralife_ti.json` (todos los marcadores ya convertidos: `marcadores_ti.json`).
  PYTHONUTF8=1 python videos/er_sellen_atrocidades/atlas/tomas.py   → atlas/tomas/*.json + _lista.json + _hud.json + _ventanas.json
  PYTHONUTF8=1 python nucleo/atlas3d/chequeo.py videos/er_sellen_atrocidades/atlas/tomas --canal runa_caida
  python nucleo/atlas3d/turno.py --yo er_sellen_atrocidades "python -X utf8 nucleo/atlas3d/render.py <toma.json> <salida.mp4>"
  python -X utf8 videos/er_sellen_atrocidades/atlas/hud.py [<n> …] [--cuadros]  → atlas/final/<n>.mp4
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
R = "/videos/er_sellen_atrocidades"
W_, H_ = 1920, 1080

_TLP = os.environ.get("SL_TL") or os.path.join(V, "timeline.json")
if not os.path.exists(_TLP):                                                     # sin voz todavía: tiempos provisionales (solo para cuadros)
    _TLP = os.path.join(AQUI, "_pruebas", "timeline_prov.json"); print("!! timeline PROVISIONAL (no renderizar definitivas)")
TL = json.load(open(_TLP, encoding="utf-8")) if os.path.exists(_TLP) else {"escenas": []}
FR = {f["key"]: f for e in TL["escenas"] for f in e.get("frases", [])}
ESC = {e["id"]: e for e in TL["escenas"]}
_LP = os.path.join(AQUI, "_medir", "lugares_sl.json")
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


SITIOS = {"pts", "poligono", "ruta", "a", "de", "pie", "hasta", "alto", "puntos"}       # pares [u, v] que NO son claves de tiempo


def _claves_local(x, g0):
    """pasa a local TODA lista de claves [[t, valor], …] que haya dentro de x (capa `pro`, ambientacion, rim, bloom…)."""
    if isinstance(x, dict):
        return {k: v if k in SITIOS and not (isinstance(v, list) and v and isinstance(v[0], dict)) else _claves_local(v, g0) for k, v in x.items()}
    if isinstance(x, list) and x and isinstance(x[0], dict):                              # puntos/marcas/barras: cada uno con sus claves
        return [_claves_local(q, g0) for q in x]
    if isinstance(x, list) and x and all(isinstance(q, (list, tuple)) and len(q) == 2 and isinstance(q[0], (int, float)) for q in x):
        return [[round(a - g0, 3), b] for a, b in x]
    return x


MUESTRAS = int(os.environ.get("SL_MUESTRAS", "0"))       # SL_MUESTRAS=16 al sacar cuadros de revisión


def PRO(muestras=24, **kw):
    """capa `pro` (docs/atlas3d_capas.md §13; tiempos GLOBALES). 32 en el gancho. Nunca con E.obturador.
    `pro` sustituye el revelado: ignora `desenfoque`, `bloom` y el color de `ambientacion` (usar lente/bloom/color de aquí); `desenfoque` se deja puesto para chequeo.py."""
    return dict(tipo="pro", muestras=MUESTRAS or muestras, **kw)


def toma(nombre, g0, g1, capas, camara, hud=(), **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo. `hud` = CONTRATO DEL HUD (globales)."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = dict(c)
        if c.get("tipo") == "pro":
            return _claves_local(c, g0)
        if str(c.get("tipo", "")).endswith("_sl"):           # capas propias: tiempos y claves a cualquier profundidad
            def baja(x):
                if isinstance(x, dict):
                    out = {}
                    for k, v in x.items():
                        tie = k in ("t0", "t1", "vela", "velas", "pasadas", "tajos") or re.match(r"^t[A-Z]", k)
                        if tie and isinstance(v, (int, float)) and not isinstance(v, bool):
                            out[k] = round(v - g0, 3)
                        elif tie and isinstance(v, list) and v and all(isinstance(q, (int, float)) for q in v):
                            out[k] = [round(q - g0, 3) for q in v]
                        else:
                            out[k] = baja(v)
                    return out
                return [baja(y) for y in x] if isinstance(x, list) and x and isinstance(x[0], dict) else x
            return baja(_claves_local(c, g0))
        for k in list(c):                                   # t0, t1, t y TODO tiempo con nombre tXxx a local
            if (k in ("t0", "t1", "t", "rojo", "invierte", "huida", "abre", "brote") or re.match(r"^t[A-Z]", k)) \
                    and isinstance(c[k], (int, float)) and not isinstance(c[k], bool):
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
        for k in ("cielo", "niebla", "nieblaBaja"):                       # ambiente: claves anidadas (op, densidad)
            if isinstance(c.get(k), dict):
                c[k] = loc(c[k])
        if isinstance(c.get("densidad"), list) and c["densidad"] and isinstance(c["densidad"][0], list):
            c["densidad"] = [[round(a - g0, 3), b] for a, b in c["densidad"]]
        return c
    for k in ("desenfoque", "ambientacion", "bloom", "noche"):
        EX.update({k: _claves_local(EX[k], g0)} if k in EX else {})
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


CAJAS = {"sellia": [.565, .678, .635, .758], "perdicion": [.335, .845, .405, .925], "gelmir": [.222, .295, .275, .350]}      # z → [u0, v0, u1, v1] de preparar_er.py (la MISMA en la capa diorama)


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
MOD = [f"{R}/atlas/capas_sl.js", "/nucleo/atlas3d/capas_pro.js"]
MOD3 = [f"{R}/atlas/capas_sl.js", f"{R}/atlas/capas_sl2.js", f"{R}/atlas/capas_sl3.js", "/nucleo/atlas3d/capas_pro.js"]     # T2-T6
FO = f"{R}/atlas/fotos/"


def MARCAS(**ev):
    """lo que cambia DENTRO de una capa `_sl` (una losa que se deshace, un tirón): {que: t0}. La capa no lo lee; es para que el chequeo de huecos lo vea.
    Solo cambios que se VEN en el cuadro y que la capa hace de verdad a ese tiempo."""
    return [dict(t0=round(t, 3), que=k) for k, t in ev.items()]


def LUZ(aire=(), ras=.030, lejos=.004, horizonte=.85, color="#b3ad9a", rayo="#ffe9c4", sombras="#e6ecf5", luces="#fff4e2", solV=(-40, 60, 34), solR=(-46, 32, 30), rim="#a4c8f5",
        muestras=24, g0=0, g1=0, exposicion=1, **kw):
    """receta 'aaa' + `pro` (§14.1). `aire` = [(a, b), …] GLOBALES = tramos a ras (3D grande): ahí baja el sol, sube la niebla y se abre la lente."""
    def tr(alto, bajo):
        K = [[g0, alto]]
        for a, b in aire:
            K += [[a - .6, alto], [a + .3, bajo], [b - .3, bajo], [b + .6, alto]]
        return K if len(K) > 1 else alto
    vec = lambda: [[t, list(v)] for t, v in tr(solV, solR)] if aire else None  # noqa: E731
    pro = PRO(muestras, sombraNubes=tr(.20, .10), niebla=dict(densidad=tr(lejos, ras), base=.35, alto=.8, dia=1, color=color, rayo=rayo, rayos=.45, horizonte=tr(0, horizonte), max=60, grumos=.7, g=.55),
              lente=dict(obturador=.5, apertura=tr(6, 4.5), foco=1, sol=.016), bloom=dict(k=.28, umbral=.78, abre=.8), ao=.5, aoRadio=.25,
              color=dict(exposicion=exposicion, contraste=1.04, sat=.97, vineta=.28, grano=.010, sombras=sombras, luces=luces))
    if aire:
        pro["sol"] = vec()
    pro.update(kw)
    ex = dict(calidad="aaa", tonemap=True, bloomUmbral=.77, bloomRadio=15, bloom=.2, modulos=MOD, near=.1, far=400, sol=list(solV), sombra=dict(min=5),
              ambientacion=dict(tinte=[1, 1, 1], sat=.93, contraste=1.03, solTinte=.05, ao=.40, sol=1.16, relleno=.66, tonemap=True, vineta=.26, rim=dict(color=rim, int=tr(.4, 1.5))))
    return pro, ex


def AMB(aire, arriba, abajo, horizonte, op=.95, dens=.004, nube="#6f7884"):
    """cielo + niebla fina solo mientras la cámara va a ras."""
    O, N = [], []
    for a, b in aire:
        O += [[a - .5, 0], [a + .2, op], [b - .2, op], [b + .4, 0]]; N += [[a - .5, 0], [a + .2, dens], [b - .2, dens], [b + .4, 0]]
    return dict(tipo="ambiente", cielo=dict(arriba=arriba, abajo=abajo, horizonte=horizonte, nubes=.45, nubeColor=nube, op=O), niebla=dict(color=abajo, densidad=N))


# ------------------------------------------------------------------------------------------------ T1 · GANCHO (intro_1, intro_2) · VIOLETA
# «El juego te lo dice en el nombre: CABEZA de piedra refulgente de Lusat. La RECOGISTE del suelo de una CUEVA, viste que SUBÍA EL DAÑO de tus
#  hechizos, y te la PUSISTE. // Ese HOMBRE te había REGALADO uno de los mejores hechizos del juego. Seguía VIVO cuando lo encontraste. Y ALGUIEN
#  necesitaba su CUERPO. TÚ le dijiste DÓNDE estaba.»
# DIRECCIÓN: abre en Caelid en papel, cayendo hacia Sellia · «nombre» la meseta de Sellia brota y ★ los cristales morados revientan el suelo de
#  dentro afuera; en el centro, tirada, la cabeza · «recogiste» la cabeza se levanta con el brillo de botín · ★ «subía el DAÑO» cinco cristales
#  en fila, cada uno más alto · ★ «te la PUSISTE» la túnica sube del suelo y la cabeza le cae encima · «ese HOMBRE» = Lusat de verdad, vivo, donde
#  estaba el disfraz · ★ «REGALADO» doce estrellas saltan de él y caen por el mapa · VENTANA «Seguía vivo…» · ★ «ALGUIEN» una sombra
#  larguísima de mujer entra desde el oeste (Necrolimbo) y le cae encima · ★ «TÚ… DÓNDE» la baliza que pones tú en el mapa, vuelta al papel.
T1_G0, T1_G1 = F("intro_1") - .1, E("intro_2") + .55
LU = L["lusat"]
tNom_1, tCab_1, tRec_1, tCueva_1 = W("intro_1", "nombre"), W("intro_1", "cabeza"), W("intro_1", "recogiste"), W("intro_1", "cueva")
tSub_1, tDano_1, tPus_1 = W("intro_1", "subia"), W("intro_1", "dano"), W("intro_1", "pusiste")
tHom_1, tReg_1, tVivo_1, tAlg_1, tCue_1, tTu_1, tDon_1 = (W("intro_2", "hombre"), W("intro_2", "regalado"), W("intro_2", "seguia"), W("intro_2", "alguien"), W("intro_2", "cuerpo"),
                                                         W("intro_2", "tu", 0), W("intro_2", "donde"))
T1_V1 = [round(tVivo_1 - .1, 2), round(tAlg_1 - .35, 2)]
AIRE_1 = [(tCab_1 - .1, tReg_1 + 1.8)]
pro_1, ex_1 = LUZ(AIRE_1, muestras=32, g0=T1_G0, color="#8d82a6", rayo="#e6d6ff", sombras="#e6def8", luces="#fff1e6", rim="#c3a4ff", ras=.026)
REL_1 = [[tNom_1 - .3, 0], [tNom_1 + .7, 1], [tReg_1 + .2, 1], [tReg_1 + 1.4, .48], [tAlg_1 + .4, .48], [tTu_1 + .2, 0]]
barra = lambda i: dict(pts=[round(LU[0] + .0042 + i * .0030, 5), round(LU[1] + .0016 - i * .0008, 5)], alto=round(.32 + i * .27, 2), t0=tDano_1 - .45 + i * .27)  # noqa: E731
capas_T1 = [
    MAPA(),
    DIORAMA("sellia", relieve=REL_1, pinturaK=[[tNom_1 - .3, 0], [tNom_1 + .7, .3], [tAlg_1, .3], [tTu_1 + .2, 0]], op=1, alto=.75, zocalo=.55, exagera=1, roca="#4a3d45", paredK=1, borde=1.6, segs=560, suavizar=1.4),
    polvo(tNom_1 - .1, 1.3, poligono=ZPOL("sellia"), n=90, trozos=16, tam=.55, vel=.9, sube=.7, color="#a08a9c", op=.5, semilla=5),
    AMB(AIRE_1, "#1d1730", "#7f7390", "#a08aa8", nube="#6a5f80"),
    dict(tipo="geoda_sl", estrella=True, u=LU[0], v=LU[1], r0=.62, r1=1.75, n=74, alto=[.28, 1.25], hueco=100, t0=tNom_1 + .45, dur=.9, t1=tTu_1 - .1, color="#5d35a6", color2="#8656d6", claro="#eadcff", semilla=11,
         brillo=[[tNom_1, 1.5], [tCab_1 + 1.2, .85], [tAlg_1, .85], [tCue_1, .30]], luz=4),
    dict(tipo="escala_sl", estrella=True, u=LU[0], v=LU[1], n=0, r0=0, r1=0, t0=tDano_1 - .5, t1=tTu_1 - .1, color="#5d35a6", color2="#9a68ea", claro="#f0e4ff", semilla=23, luz=0,
         brillo=[[tDano_1, 1.5], [tPus_1, .9], [tAlg_1, .85], [tCue_1, .30]], barras=[barra(i) for i in range(5)]),
    # la cabeza: tirada → sube → se pone
    dict(tipo="figura_sl", imagen=FO + "corona_lusat.png", u=LU[0], v=LU[1], alto=.62, t0=tNom_1 + .75, entra=.35, t1=tHom_1 - .25, ancla="cabeza", luzPropia=.26, mancha=.7,
         dy=[[tRec_1 - .1, -.04], [tCueva_1, .42], [tPus_1 - .35, .62], [tPus_1 + .12, .485]], ladeo=[[tRec_1 - .1, 62], [tRec_1 + .8, -4], [tPus_1 - .2, 3], [tPus_1 + .15, 0]],
         aura=dict(color="#b99cff", op=[[tRec_1 - .2, 0], [tRec_1 + .3, .6], [tCueva_1 + .6, .25], [tPus_1, .15], [tPus_1 + .18, .8], [tPus_1 + .9, .1]])),
    dict(tipo="figura_sl", estrella=True, imagen=FO + "tunica_lusat.png", u=LU[0], v=round(LU[1] - .0003, 5), alto=.72, entrada="sube", t0=tPus_1 - .75, entra=.7, t1=tHom_1 - .25, luzPropia=.24),
    # «ese HOMBRE»: Lusat, vivo
    dict(tipo="figura_sl", imagen=FO + "lusat_capa2.png", u=LU[0], v=LU[1], alto=1.02, dy=-.05, t0=tHom_1 - .3, entra=.5, t1=tTu_1 + .1, ancla="lusat", luzPropia=[[tHom_1, .42], [tAlg_1, .30], [tCue_1 + .3, .06]]),
    dict(tipo="estrellas_sl", estrella=True, de=[LU[0], LU[1] + .001, .55], a=[[round(LU[0] + x, 4), round(LU[1] + y, 4)] for x, y in
         ((-.030, .012), (-.022, .022), (-.034, .024), (-.012, .028), (-.018, .034), (.004, .030), (.012, .024), (-.006, .037), (.020, .016), (.024, .026), (.013, .035), (-.027, .032))],
         t0=tReg_1, cada=.13, vuelo=1.7, arco=1.9, abre=1.3, color="#b892ff", tam=.13),
    # «ALGUIEN necesitaba su CUERPO»: la sombra viene del oeste
    dict(tipo="sombra_sl", estrella=True, color="#0c0514", filo="#a57cff", pie=[LU[0] - .054, LU[1] + .032], hasta=[LU[0] - .012, LU[1] + .007], ancho=2.6, t0=tAlg_1 - .3, avance=[[tAlg_1 - .3, .18], [tCue_1 + .15, 1]],
         op=[[tAlg_1 - .3, 0], [tAlg_1 + .2, .92], [tTu_1 - .1, .92], [tTu_1 + .5, 0]]),
    dict(tipo="baliza_sl", estrella=True, u=LU[0], v=LU[1], alto=6.5, ancho=1.0, t0=tDon_1 - .15, color="#ffe2a6", ancla="baliza"),
    pro_1]
camara_T1 = [
    cam(T1_G0, .598, .733, 21, 58, -6),
    cam(tNom_1 + .2, LU[0] - .001, LU[1] + .006, 9.5, 46, -8, y=.4, fov=34),
    cam(tCab_1 + .9, LU[0], LU[1] + .001, 4.6, 24, -14, y=1.25, fov=34),                       # los cristales y la cabeza en el suelo
    cam(tCueva_1 + .3, LU[0] + .001, LU[1], 4.1, 18, -4, y=1.45, fov=34),                        # se levanta
    cam(tDano_1 + .7, LU[0] + .0062, LU[1], 4.9, 17, 6, y=1.50, fov=34),                          # la escalera del daño
    cam(tPus_1 + .3, LU[0] + .0005, LU[1], 3.5, 13, 0, y=1.40, fov=34),                          # se la pone
    cam(tHom_1 + .4, LU[0] - .001, LU[1], 4.3, 17, 14, y=1.40, fov=34),                          # Lusat
    cam(tReg_1 + 1.5, LU[0] - .003, LU[1] + .005, 7.8, 36, 20, y=1.0, fov=34),
    cam(T1_V1[0], LU[0] - .004, LU[1] + .006, 9.2, 41, 19, y=.9, fov=34),                       # las estrellas caen por la meseta
    cam(T1_V1[1], LU[0] - .012, LU[1] + .006, 10.5, 46, 10, y=.7, fov=34),
    cam(tCue_1 + .2, LU[0] - .012, LU[1] + .005, 11.5, 47, 4, y=.6, fov=34),                      # la sombra
    cam(tDon_1 + .2, LU[0] - .010, LU[1] + .008, 21, 52, -2, y=1.6),
    cam(T1_G1, LU[0] - .020, LU[1] + .010, 27, 54, -4, y=1.8)]
HUD_T1 = [
    dict(tipo="marcador", ancla="cabeza", dx=-135, dy=70, t0=tCab_1 + .35, t1=tRec_1 + .1, titulo="Cabeza de Lusat", lado="arriba", largo=42, color="#cdb4ff"),
    dict(tipo="botin", t0=tCueva_1 - .3, t1=tDano_1 - .5, texto="Cabeza de piedra refulgente de Lusat", ruta="atlas/fotos/corona_lusat.png", xy=(960, 880), anc="cm"),
    dict(tipo="marcador", ancla="lusat", t0=tHom_1 + .15, t1=T1_V1[0] - .1, titulo="Maestro Lusat", sub="te regala Estrellas de ruina", lado="arriba", largo=42, color="#cdb4ff"),
    dict(tipo="marcador", ancla="baliza", t0=tDon_1 + .15, t1=T1_G1, titulo="Escondrijo de Sellia", sub="Caelid", lado="arriba", largo=60),
]
toma("T1_cabeza", T1_G0, T1_G1, capas_T1, camara_T1, hud=HUD_T1, desenfoque=[[T1_G0, 6], [tCab_1, 4], [tAlg_1, 4], [T1_G1, 6]], fondo="#0b0a09", **ex_1,
     anclas={},
     estrella=["«La recogiste del suelo de una CUEVA» → los cristales morados de Sellia revientan el papel de dentro afuera y en el centro queda tirada la cabeza → principio 2",
               "«subía el DAÑO» → cinco cristales en fila brotan cada uno más alto que el anterior → principio 3",
               "«te la PUSISTE» → la túnica sube del suelo y la cabeza de Lusat le cae encima → principio 2",
               "«te había REGALADO uno de los mejores hechizos» → doce estrellas saltan de Lusat y caen en arco por la meseta → principio 2",
               "«ALGUIEN necesitaba su CUERPO» → una sombra larguísima de mujer entra por el oeste y se le echa encima → principio 1",
               "«TÚ le dijiste DÓNDE estaba» → la baliza de luz que el jugador pone en el mapa cae sobre la cueva → principio 1"])
VENTANAS["T1_cabeza"] = [[*T1_V1, "intro_2: Lusat vivo en la cueva de cristal morado (el jugador le habla)"]]



# ------------------------------------------------------------------------------------------------ T2 (introb_0-1) · PIEDRA Y ORO DE VELA
# «Hoy, CINCO atrocidades de Sellen. La maestra amable del SÓTANO. La primera que te enseñó hechicería, y una de las pocas personas que te habló con
#  CARIÑO en todo el viaje. // Ella misma te lo ADVIRTIÓ…: hay que saber elegir maestro. Y tú la ELEGISTE. En las cinco apareces TÚ. En unas MÁS que
#  en otras. Y cuando NO sea culpa tuya, también lo vamos a decir.»
# DIRECCIÓN: el papel entero y ★ «cinco» sus cinco máscaras de piedra revientan el mapa en las cinco paradas · «sótano» bajada a la V · ventana
#  «te habló con cariño» · «advirtió» su piedra se enciende · ★ «las cinco apareces TÚ» tu señal dorada se escribe al pie de las cinco, una tras
#  otra · «unas más» unas arden y otras apenas · «no sea culpa tuya» una se queda a oscuras · mapa.
T2_G0, T2_G1 = F("introb_0") - .15, E("introb_1") + .45
PARADA = dict(V=L["sotano_hito"], IV=L["sellen_perdicion"], III=L["sellia"], II=[.152, .5080], I=[.2180, .5640])
tCin_2, tSot_2, tEns_2, tHab_2 = W("introb_0", "cinco"), W("introb_0", "sotano"), W("introb_0", "enseno"), W("introb_0", "hablo")
tAdv_2, tHay_2, tEli_2, tApa_2, tMas_2, tCul_2 = (W("introb_1", "advirtio"), W("introb_1", "hay"), W("introb_1", "elegiste"), W("introb_1", "apareces"), W("introb_1", "mas"), W("introb_1", "culpa"))
T2_V1 = [round(tEns_2 - .2, 2), round(F("introb_1") - .15, 2)]
pro_2, ex_2 = LUZ(g0=T2_G0, color="#b3ad9a")
ex_2["modulos"] = MOD3
FUERZA = dict(V=.75, IV=1.0, III=1.0, II=.8, I=.0)      # cuánto apareces TÚ en cada una (la I: no es culpa tuya del todo)
orden_2 = ["V", "IV", "III", "II", "I"]
capas_T2 = [
    MAPA(),
    dict(tipo="bustos_sl", estrella=True, imagen=FO + "mascara_frente.png", alto=4.6, t0=tCin_2, t1=T2_G1 + 5,
         puntos=[dict(pts=PARADA[k], n=k, t0=round(tCin_2 + i * .26, 3), vela=round((tAdv_2 if k == "V" else tApa_2 + .2 + i * .22), 3), ancla="b" + k,
                      brillo=[[tMas_2, 1], [tMas_2 + .6, .55 + .45 * FUERZA[k]], [tCul_2, .55 + .45 * FUERZA[k]], [tCul_2 + .6, .30 if k == "I" else 1]]) for i, k in enumerate(orden_2)]),
    dict(tipo="senal_sl", estrella=True, t0=tEli_2, t1=T2_G1 + 5, tam=5.2, color="#ffc95a", marcas=MARCAS(unas_mas_que_otras=tMas_2, la_I_se_apaga=tCul_2),
         puntos=[dict(pts=[PARADA[k][0], round(PARADA[k][1] + .036, 4)], t0=round((tEli_2 if k == "V" else tApa_2 + (i - 1) * .24), 3),
                      k=[[tMas_2, 1], [tMas_2 + .6, .30 + .9 * FUERZA[k]], [tCul_2, .30 + .9 * FUERZA[k]], [tCul_2 + .5, .04 if k == "I" else 1]]) for i, k in enumerate(orden_2)]),
    pro_2]
V5 = PARADA["V"]
camara_T2 = [
    cam(T2_G0, .468, .720, 67, 57, 0),
    cam(tCin_2 + 1.5, .460, .722, 64, 54, -3),
    cam(tSot_2 + .5, V5[0], V5[1] - .004, 17, 45, -10, y=2.6),
    cam(T2_V1[0], V5[0], V5[1] - .004, 15, 45, -12, y=2.8),
    cam(T2_V1[1], V5[0], V5[1] - .002, 14, 45, 10, y=2.8),
    cam(tEli_2 - .4, V5[0], V5[1] - .003, 13.0, 44, -7, y=3.1),
    cam(tEli_2 + .5, V5[0], V5[1] + .008, 16.5, 47, 4, y=2.0),
    cam(tApa_2 + .7, .463, .722, 65, 54, -2),
    cam(tCul_2 - .6, .455, .718, 62, 54, -4),
    cam(tCul_2 + 1.0, PARADA["I"][0] + .02, .575, 30, 48, -7, y=1.2),
    cam(T2_G1, PARADA["I"][0] + .03, .590, 35, 52, -8, y=1.0)]
toma("T2_paradas", T2_G0, T2_G1, capas_T2, camara_T2, desenfoque=6, **ex_2, hud=[
    dict(tipo="marcador", ancla="bV", t0=tSot_2 + .3, t1=T2_V1[0] - .05, titulo="El sótano de Sellen", sub="Necrolimbo", lado="der", dy=70, largo=210),
    dict(tipo="marcador", ancla="bV", t0=tHay_2, t1=tEli_2 + .9, titulo="Hechicera Sellen", lado="der", dy=70, largo=230)],
     estrella=["«CINCO atrocidades de Sellen» → cinco máscaras de piedra con su cara revientan el papel en las cinco paradas, cada una sobre su pedestal numerado → principio 2",
               "«en las cinco apareces TÚ» → tu señal dorada de invocación se escribe sola al pie de las cinco, una detrás de otra → principio 1"])
VENTANAS["T2_paradas"] = [[*T2_V1, "introb_0: Sellen hablándole al jugador en el sótano (clase de hechicería)"]]


# ------------------------------------------------------------------------------------------------ T3 (p5_1-2) · ÁMBAR DE VELA
# «Ruinas de una POSTA, en Necrolimbo. Arriba, FLORES gigantes… ABAJO, un LUNÁTICO calabezudo que te APLASTA con la cabeza. Y detrás de él, una PUERTA,
#  un cuarto con VELAS, y una MUJER con la cara de PIEDRA. // Esa cara es una MÁSCARA. En toda su historia nunca ves lo que hay DEBAJO. Y cuando le
#  pides CLASES, Sellen es muy honesta. Te dice que la EXPULSARON de la ACADEMIA de Raya Lucaria. Que allí la consideran una BRUJA y una APÓSTATA. Y te
#  pregunta si aun así QUIERES aprender de ella.»
# DIRECCIÓN: caída a la posta · ventana de las flores · ★ «Abajo» el pedazo de mapa se levanta como la tapa de una caja: dentro, el sótano · el
#  calabezudo cabecea y el sótano retumba · «puerta» gira la hoja · «velas» prenden una a una · Sellen · ★ «debajo» le quitas la máscara y hay otra,
#  y otra · ventana de las clases mientras se vuela a la Academia · ★ «EXPULSARON» su cabeza de piedra sale despedida, rebota y rueda por Liurnia ·
#  ★ «BRUJA… APÓSTATA» las dos palabras quemadas a hierro en el papel · «quieres» se vuelve al sótano y la caja se cierra: mapa.
T3_G0, T3_G1 = F("p5_1") - .15, E("p5_2") + .6
SO = L["sotano_hito"]; ACA = L["raya_lucaria"]
tFlo_3, tAba_3, tLun_3, tApl_3, tCab_3, tPue_3, tVel_3, tMuj_3 = (W("p5_1", "flores"), W("p5_1", "abajo"), W("p5_1", "lunatico"), W("p5_1", "aplasta"), W("p5_1", "cabeza"), W("p5_1", "puerta"), W("p5_1", "velas"), W("p5_1", "mujer"))
tMas_3, tNun_3, tDeb_3, tCla_3, tDic_3, tExp_3, tAca_3, tBru_3, tApo_3, tAun_3, tApr_3 = (W("p5_2", "mascara"), W("p5_2", "nunca"), W("p5_2", "debajo"), W("p5_2", "clases"), W("p5_2", "dice"), W("p5_2", "expulsaron"),
                                                                                  W("p5_2", "academia"), W("p5_2", "bruja"), W("p5_2", "apostata"), W("p5_2", "aun"), W("p5_2", "aprender"))
T3_V1, T3_V2 = [round(tFlo_3 - .15, 2), round(tAba_3 - .15, 2)], [round(tCla_3 - .3, 2), round(tDic_3 + .15, 2)]
pro_3, ex_3 = LUZ(g0=T3_G0, color="#a89c86", luces="#ffeccc"); ex_3["modulos"] = MOD3
CAIDA = [.262, .640]                                                                     # donde queda la cabeza: orilla este de Liurnia
en_so = lambda x, z: [round(SO[0] + x / 100, 5), round(SO[1] + z / DV, 5)]  # noqa: E731    (x, z) en unidades desde el centro de la caja
SELLEN_3, LUNA_3 = en_so(.98, -.28), en_so(-.78, .10)
capas_T3 = [
    MAPA(),
    dict(tipo="sotano_sl", estrella=True, u=SO[0], v=SO[1], ancho=3.4, fondo=2.3, alto=1.05, textura=TEX, t0=tAba_3 - .35, tAbre=tAba_3 + .15, tPuerta=tPue_3 - .1, velas=[round(tVel_3 - .15 + i * .16, 3) for i in range(6)],
         tGolpe=tCab_3 + .25, tCierra=tApr_3 + .1, ancla="caja",
         marcas=MARCAS(golpe=tCab_3 + .25, puerta=tPue_3 - .1, velas=tVel_3 - .15, se_cierra=tApr_3 + .1)),
    dict(tipo="figura_sl", imagen=FO + "calabazudo.png", u=LUNA_3[0], v=LUNA_3[1], alto=1.02, t0=tLun_3 - .35, entra=.5, t1=tMas_3 - .2, ancla="lunatico", luzPropia=.30,
         dy=[[tLun_3, .05], [tApl_3, .05], [tApl_3 + .45, .42], [tCab_3 + .22, .02], [tCab_3 + .6, .05]], ladeo=[[tApl_3, 0], [tApl_3 + .45, 14], [tCab_3 + .22, -24], [tCab_3 + 1.0, 0]]),
    dict(tipo="figura_sl", imagen=FO + "sellen_pie2.png", u=SELLEN_3[0], v=SELLEN_3[1], alto=.88, t0=tMuj_3 - .45, entra=.5, t1=tMas_3 + .35, ancla="sellen", luzPropia=.60, dy=.05),
    dict(tipo="figura_sl", imagen=FO + "sellen_pie2.png", u=SELLEN_3[0], v=SELLEN_3[1], alto=.88, t0=tAun_3 - .4, entra=.4, t1=tApr_3 + .45, luzPropia=.60, dy=.05, vuelve="«quieres aprender de ella»: sigue en su cuarto"),
    dict(tipo="mascaras_sl", estrella=True, imagen=FO + "mascara_frente.png", u=SELLEN_3[0], v=round(SELLEN_3[1] + .006, 5), dy=1.14, alto=1.15, n=5, t0=tMas_3 - .1, cada=.62, t1=T3_V2[0] + .6, ancla="mascara"),
    dict(tipo="expulsa_sl", estrella=True, imagen=FO + "mascara_frente.png", de=[ACA[0], ACA[1]], a=CAIDA, t0=tExp_3 - .15, dur=2.2, arco=6.5, alto=2.6, color="#a7d8b8", t1=tAun_3 + .3, ancla="cabeza"),
    dict(tipo="polvo", t0=tExp_3 - .2, dur=1.0, poligono=ovalo(ACA, .016, .016), n=60, trozos=10, tam=.9, vel=1.2, sube=1.4, color="#c9bfa8", semilla=9),
    dict(tipo="hierro_sl", estrella=True, t0=tBru_3 - .05, t1=tAun_3 + .4, marcas=[dict(texto="BRUJA", pts=[.232, .6975], t0=tBru_3 - .05, tam=9.5, giro=7), dict(texto="APÓSTATA", pts=[.247, .7330], t0=tApo_3 - .05, tam=10.5, giro=-5)]),
    pro_3]
camara_T3 = [
    cam(T3_G0, SO[0] - .01, SO[1] - .02, 34, 58, 0),
    cam(T3_V1[0], SO[0], SO[1] - .002, 13, 50, -8),
    cam(T3_V1[1], SO[0], SO[1], 9.0, 48, -10, y=.3),
    cam(tLun_3 + .5, SO[0] - .002, SO[1] + .001, 6.6, 38, -12, y=.65),
    cam(tCab_3 + .3, LUNA_3[0] + .002, SO[1], 5.0, 34, -7, y=.65),
    cam(tPue_3 + .4, SO[0] + .003, SO[1], 5.6, 38, 6, y=.6),
    cam(tMuj_3 + .5, SELLEN_3[0], SELLEN_3[1], 3.0, 32, 8, y=.60),
    cam(tMas_3 + .7, SELLEN_3[0], SELLEN_3[1] + .003, 5.7, 38, 3, y=1.60),
    cam(T3_V2[0], SELLEN_3[0], SELLEN_3[1] + .003, 6.3, 38, -7, y=1.62),
    cam(T3_V2[1], ACA[0] + .018, ACA[1] + .030, 24, 48, 9, y=1.8),
    cam(tExp_3 + .4, ACA[0] + .026, ACA[1] + .040, 25, 48, 7, y=2.6),
    cam(tAca_3 + 1.0, CAIDA[0] - .012, CAIDA[1] - .004, 19, 49, 0, y=1.2),
    cam(tBru_3 + .2, .238, .703, 23, 56, -2),
    cam(tApo_3 + .5, .243, .716, 22, 57, -3),
    cam(tApr_3 + .1, SO[0] + .001, SO[1], 9.5, 48, -6, y=.5),
    cam(T3_G1, SO[0], SO[1] - .006, 18, 55, -3)]
toma("T3_sotano", T3_G0, T3_G1, capas_T3, camara_T3, desenfoque=6, **ex_3, hud=[
    dict(tipo="marcador", ancla="posta", t0=F("p5_1") + .3, t1=T3_V1[0] - .1, titulo="Ruinas de una posta", sub="Necrolimbo", lado="arriba", largo=52),
    dict(tipo="marcador", ancla="lunatico", t0=tLun_3 + .3, t1=tPue_3 - .2, titulo="Lunático calabezudo", lado="arriba", largo=36),
    dict(tipo="marcador", ancla="sellen", t0=tMuj_3 + .2, t1=tMas_3 - .1, titulo="Hechicera Sellen", lado="arriba", largo=36),
    dict(tipo="marcador", ancla="academia", t0=T3_V2[1] + .15, t1=tAca_3 + 1.0, titulo="Academia de Raya Lucaria", lado="arriba", largo=56)],
     anclas=anclas(posta=[*SO, .5], academia=[*ACA, 2.0]),
     estrella=["«ABAJO… una puerta, un cuarto con velas» → el pedazo de mapa se levanta como la tapa de una caja y dentro está el sótano → principio 2",
               "«nunca ves lo que hay DEBAJO» → le quitas la máscara de piedra y debajo hay otra, y otra más → principio 3",
               "«la EXPULSARON de la Academia» → su cabeza de piedra sale despedida de la Academia, rebota dos veces y rueda → principio 1",
               "«una BRUJA y una APÓSTATA» → las dos palabras quedan quemadas a hierro candente en el papel → principio 1"])
VENTANAS["T3_sotano"] = [[*T3_V1, "p5_1: flores gigantes que escupen veneno en las Ruinas de una posta"], [*T3_V2, "p5_2: pedirle clases a Sellen"]]


# ------------------------------------------------------------------------------------------------ T3b (p5_7) · AGUA Y PAPEL VIEJO
# «Quien sí las menciona es THOPS. El hechicero calvo que está sentado en una IGLESIA en ruinas, en la ORILLA de Liurnia, y que te pide una LLAVE para
#  volver a la ACADEMIA. Casi todo el mundo habla con él UNA vez, le consigue la llave, y se OLVIDA.»
# DIRECCIÓN: Liurnia con su agua viva · ★ «Thops» un libro desplegable se abre en la orilla y se levantan los arcos rotos con él sentado dentro ·
#  ventana de la llave · la bandada cruza · «se olvida» el libro se cierra solo de golpe y queda el mapa.
T3B_G0, T3B_G1 = F("p5_7") - .15, E("p5_7") + 1.0
IG = L["iglesia_thops"]; LAGO = json.load(open(os.path.join(AQUI, "_medir", "lago_liurnia.json")))
tTho_3b, tCal_3b, tIgl_3b, tOri_3b, tPid_3b, tLla_3b, tCas_3b, tUna_3b, tOlv_3b = (W("p5_7", "thops"), W("p5_7", "calvo"), W("p5_7", "iglesia"), W("p5_7", "orilla"), W("p5_7", "pide"), W("p5_7", "llave"), W("p5_7", "casi"),
                                                                             W("p5_7", "una", 2), W("p5_7", "olvida"))
T3B_V1 = [round(tPid_3b - .2, 2), round(tCas_3b - .1, 2)]
pro_3b, ex_3b = LUZ(g0=T3B_G0); ex_3b["modulos"] = MOD3
LIB = [IG[0] - .001, IG[1] + .002]
capas_T3b = [
    MAPA(),
    dict(tipo="agua", poligono=LAGO, segs=220, color="#2c4452", colorClaro="#6d8791", espuma="#7f969c", dy=.05, op=.50, escala=1.6, vel=.6, brillo=.5, bordeSuave=6),
    dict(tipo="desplegable_sl", estrella=True, u=LIB[0], v=LIB[1], ancho=5.0, giro=-6, imagen=FO + "thops_arco.png", t0=tTho_3b - .45, tCierra=tOlv_3b - .70, queda=True, ancla="libro", marcas=MARCAS(se_cierra=tOlv_3b - .70)),
    dict(tipo="aves", u=LIB[0] - .02, v=LIB[1] - .02, radio=4.6, alto=2.6, n=11, tam=.24, t0=tOri_3b - .2, op=[[tOri_3b - .2, 0], [tOri_3b + .5, 1]]),
    pro_3b]
camara_T3b = [
    cam(T3B_G0, .284, .665, 36, 56, 8),
    cam(tTho_3b + .3, LIB[0], LIB[1], 12.5, 46, 2, y=.8),
    cam(tIgl_3b, LIB[0], LIB[1], 9.0, 40, -6, y=1.0),
    cam(tOri_3b + .8, LIB[0] - .008, LIB[1] - .003, 12.5, 46, -10, y=.8),
    cam(T3B_V1[0], LIB[0] - .005, LIB[1] - .002, 11, 46, -8, y=.8),
    cam(T3B_V1[1], LIB[0], LIB[1], 9.6, 45, 4, y=.9),
    cam(tOlv_3b, LIB[0], LIB[1], 8.2, 44, 8, y=.9),
    cam(T3B_G1, LIB[0] - .01, LIB[1] - .008, 24, 54, 6)]
toma("T3b_thops", T3B_G0, T3B_G1, capas_T3b, camara_T3b, desenfoque=6, **ex_3b, hud=[
    dict(tipo="marcador", ancla="libro", t0=tCal_3b - .1, t1=tIgl_3b + .5, titulo="Hechicero Thops", lado="arriba", largo=40),
    dict(tipo="marcador", ancla="iglesia", t0=tOri_3b + .1, t1=T3B_V1[0] - .1, titulo="Liurnia de los Lagos", lado="abajo", largo=60),
    dict(tipo="marcador", ancla="libro", t0=tUna_3b, t1=tOlv_3b - .15, titulo="Hechicero Thops", sub="«una vez» y ya", lado="arriba", largo=40)],
     anclas=anclas(iglesia=[LIB[0], LIB[1] + .018, .1]),
     estrella=["«sentado en una IGLESIA en ruinas… y se OLVIDA» → un libro desplegable se abre en la orilla y levanta los arcos rotos con Thops dentro; al olvidarlo se cierra solo → principio 2"])
VENTANAS["T3b_thops"] = [[*T3B_V1, "p5_7: Thops pide la llave de piedra refulgente / la llave de la Academia"]]


# ------------------------------------------------------------------------------------------------ T3c (p5b_0-1) · LATÓN, VELAS Y TINTA
# «…THOPS tiene algo más que decirte. ESTUDIÓ en la misma ESCUELA, y la ADMIRABA de LEJOS. Para él era la HECHICERA más PROMETEDORA que había PISADO la
#  Academia. // Y entonces te CUENTA de qué la acusaron. De HACERLES algo impensable a OTROS hechiceros. Y te da el NOMBRE con el que la señalaban: la
#  BRUJA Tallada. GUARDA ese nombre. Va a VOLVER.»
# DIRECCIÓN: ★ «la admiraba de lejos» un catalejo se estira tramo a tramo en la orilla de Thops y apunta a la Academia; la cámara viaja por su mirada ·
#  ★ «más prometedora» cada alumno es una pila de libros con su vela; la de ella sube libro a libro hasta dejar chicas a las demás · ventana de la
#  acusación · «a otros hechiceros» sus velas se apagan una a una · ★ «la Bruja Tallada» se escribe con tinta, el papel se dobla y se mete DEBAJO del mapa;
#  en «va a volver» asoma una esquina. No se enseña quién ni cómo (no lo dice el juego): solo velas que se apagan.
tTho_3c, tEst_3c, tMis_3c, tEsc_3c, tAdm_3c, tLej_3c = (W("p5b_0", k) for k in ("thops", "estudio", "misma", "escuela", "admiraba", "lejos"))
tPar_3c, tHec_3c, tPro_3c, tPis_3c = (W("p5b_0", k) for k in ("para", "hechicera", "prometedora", "pisado"))
tCue_3c, tDe_3c, tHac_3c, tOtr_3c, tNom_3c, tBru_3c, tGua_3c, tVol_3c = (W("p5b_1", "entonces"), W("p5b_1", "de", 1), W("p5b_1", "hacerles"), W("p5b_1", "otros"), W("p5b_1", "nombre"), W("p5b_1", "bruja"), W("p5b_1", "guarda"), W("p5b_1", "volver"))
T3C_G0, T3C_G1 = tTho_3c - .75, E("p5b_1") + .7
T3C_V1 = [round(tCue_3c - .1, 2), round(tDe_3c - .1, 2)]
pro_3c, ex_3c = LUZ(g0=T3C_G0, color="#a99b80", luces="#ffe9c0"); ex_3c["modulos"] = MOD3[:-1] + [f"{R}/atlas/capas_sl4.js", MOD3[-1]]
CA = [IG[0] - .004, IG[1] - .004]; PI = [ACA[0] + .002, ACA[1] + .006]; NO = [PI[0] + .020, PI[1] + .022]
capas_T3c = [
    MAPA(),
    dict(tipo="catalejo_sl", estrella=True, u=CA[0], v=CA[1], hacia=PI, alto=1.5, largo=3.6, t0=tTho_3c - .3, tTramos=[tEst_3c - .1, tMis_3c + .1], tMira=tEsc_3c + .2, t1=tPro_3c, ancla="catalejo",
         marcas=MARCAS(primer_tramo=tEst_3c - .1, segundo_tramo=tMis_3c + .1, mira=tEsc_3c + .2)),
    dict(tipo="pilas_sl", estrella=True, imagen=FO + "sellen_pie2.png", altoFig=1.25, u=PI[0], v=PI[1], n=16, base=3, otras=[[-1.55, .35, 5], [1.60, .10, 4], [-2.75, -.55, 3], [2.80, -.70, 6], [-1.15, -1.45, 6], [1.25, -1.55, 5]],
         t0=tAdm_3c + .35, tSube=tHec_3c - .1, tCima=tPis_3c + .5, tApaga=tHac_3c + .2, cadaApaga=.38, ancla="cima", anclaOtras="otros", marcas=MARCAS(sube_su_pila=tHec_3c - .1, queda_arriba=tPis_3c + .5, se_apagan=tHac_3c + .2)),
    dict(tipo="papelito_sl", estrella=True, lineas=["la Bruja", "Tallada"], u=NO[0], v=NO[1], dy=1.25, ancho=2.1, t0=tNom_3c + .45, tEscribe=tBru_3c - .55, dur=1.15, tGuarda=tGua_3c + .3, tVuelve=tVol_3c,
         marcas=MARCAS(se_escribe=tBru_3c - .55, se_dobla=tGua_3c + .3, asoma=tVol_3c)),
    pro_3c]
camara_T3c = [
    cam(T3C_G0, IG[0] - .010, IG[1] - .006, 21, 53, -14),
    cam(tTho_3c + .6, CA[0], CA[1], 8.4, 36, -26, y=1.0),
    cam(tMis_3c + .5, CA[0], CA[1], 7.4, 29, -12, y=1.2),
    cam(tAdm_3c + .1, CA[0] - .014, CA[1] - .020, 10.5, 32, 28, y=1.2),
    cam(tPar_3c + .7, PI[0], PI[1], 9.6, 36, 18, y=.8),
    cam(tHec_3c + .2, PI[0], PI[1], 8.6, 32, 12, y=1.2),
    cam(tPis_3c + .6, PI[0], PI[1], 10.4, 30, -9, y=1.75),
    cam(T3C_V1[0], PI[0], PI[1], 10.0, 31, -13, y=1.75),
    cam(T3C_V1[1], PI[0], PI[1], 10.2, 33, -20, y=1.55),
    cam(tOtr_3c + .5, PI[0] + .004, PI[1] + .002, 9.6, 32, -8, y=1.5),
    cam(tNom_3c + .5, NO[0], NO[1] - .003, 5.6, 27, 4, y=1.15),
    cam(tGua_3c + .1, NO[0], NO[1], 4.9, 26, 9, y=1.05),
    cam(tVol_3c, NO[0], NO[1], 5.2, 40, 12, y=.3),
    cam(T3C_G1, NO[0], NO[1] - .004, 8.5, 50, 5, y=.1)]
toma("T3c_catalejo", T3C_G0, T3C_G1, capas_T3c, camara_T3c, desenfoque=6, **ex_3c, hud=[
    dict(tipo="marcador", ancla="catalejo", t0=tTho_3c + .3, t1=tEsc_3c, titulo="Hechicero Thops", lado="arriba", largo=44),
    dict(tipo="marcador", ancla="cima", t0=tHec_3c, t1=T3C_V1[0] - .1, titulo="Hechicera Sellen", sub="Academia de Raya Lucaria", lado="der", largo=90),
    dict(tipo="marcador", ancla="otros", t0=tOtr_3c - .1, t1=tNom_3c - .3, titulo="Otros hechiceros", lado="arriba", largo=44)],
     anclas=anclas(academia=[PI[0], PI[1], .3]),
     estrella=["«la ADMIRABA de LEJOS» → un catalejo se estira en la orilla de Thops y la cámara viaja por su mirada hasta la Academia → principio 2",
               "«la hechicera más PROMETEDORA» → cada alumno es una pila de libros con su vela y la de ella sube libro a libro hasta dejar chicas a las demás → principio 1",
               "«GUARDA ese nombre. Va a VOLVER» → el nombre se escribe con tinta, el papel se dobla y se mete debajo del mapa; al final asoma una esquina → principio 2"])
VENTANAS["T3c_catalejo"] = [[*T3C_V1, "p5b_1: Thops cuenta la acusación"]]


# ------------------------------------------------------------------------------------------------ T4 (p4_1-3) · AZUL ESPECTRAL → HIERRO Y NIEBLA
# «La mujer del sótano NO está en el sótano. Es una PROYECCIÓN. LLEVAS medio juego tomando clases con una IMAGEN. // Su CUERPO de
#  verdad está al SUR, en la PENÍNSULA del Llanto, debajo de las RUINAS de la Perdición de la Bruja. ENCADENADO, con los GRILLETES que le puso la
#  ACADEMIA. Ella misma te da la DIRECCIÓN, y te pide que vayas. // Y hay algo que casi nadie ha VISTO, porque hay que BAJAR antes de que te lo pida.
#  Sellen ya está ahí, COLGADA de las cadenas. Y les HABLA a los que la ATORMENTAN. Les JURA que no les va a servir de nada. El juego nunca explica
#  QUIÉNES son.»
# DIRECCIÓN: ★ «proyección» la mujer se abre en rendijas de luz y detrás no hay nadie · ventana de las clases · ★ «imagen» gira de canto: es
#  plana como una carta; se apaga y queda el haz vacío · «sur» la península se tiñe de tinta ·
#  «ruinas» brota la tierra de verdad · ★ «encadenado» dos cadenas cruzan el mapa desde la Academia y se tensan · ventana de la dirección ·
#  «bajar» la cámara baja al ras · «colgada» tira de las cadenas · ★ «los que la atormentan» siluetas sin cara la rodean · «quiénes son» se deshacen.
T4_G0, T4_G1 = F("p4_1") - .15, E("p4_3") + .8
PE = [L["sellen_perdicion"][0] + .006, L["sellen_perdicion"][1] + .002]      # sobre las ruinas pintadas del mapa
tNo_4, tPro_4, tLle_4, tIma_4 = W("p4_1", "no"), W("p4_1", "proyeccion"), W("p4_1", "llevas"), W("p4_1", "imagen")
tCue_4, tSur_4, tPen_4, tRui_4, tEnc_4, tGri_4, tAca_4, tEll_4 = (W("p4_2", "cuerpo"), W("p4_2", "sur"), W("p4_2", "peninsula"), W("p4_2", "ruinas"), W("p4_2", "encadenado"), W("p4_2", "grilletes"), W("p4_2", "academia"), W("p4_2", "ella"))
tVis_4, tBaj_4, tYa_4, tCol_4, tHab_4, tAto_4, tJur_4, tSer_4, tExp_4, tQui_4 = (W("p4_3", "visto"), W("p4_3", "bajar"), W("p4_3", "maestra"), W("p4_3", "colgada"), W("p4_3", "habla"), W("p4_3", "atormentan"), W("p4_3", "jura"),
                                                                           W("p4_3", "servir"), W("p4_3", "juego"), W("p4_3", "quienes"))
T4_V0 = [round(tLle_4 - .05, 2), round(tIma_4 - .45, 2)]
T4_V1 = [round(tEll_4 - .1, 2), round(tVis_4 - .1, 2)]
LLANTO = [[.391, .838], [.396, .836], [.404, .840], [.409, .848], [.420, .856], [.436, .860], [.440, .855], [.462, .857], [.470, .868], [.464, .880], [.470, .891], [.458, .899], [.460, .917], [.452, .929], [.440, .944], [.424, .955],
          [.408, .951], [.405, .943], [.414, .934], [.411, .920], [.417, .910], [.412, .902], [.402, .900], [.395, .910], [.380, .919], [.367, .920], [.350, .905], [.349, .892], [.342, .881], [.347, .871], [.360, .865], [.380, .860], [.388, .852]]
AIRE_4 = [(tRui_4 + .9, T4_V1[0] + .6), (tBaj_4 + .4, tQui_4 + .3)]
pro_4, ex_4 = LUZ(AIRE_4, g0=T4_G0, color="#7f8a99", rayo="#d9e4ff", sombras="#dfe8f8", ras=.030); ex_4["modulos"] = MOD3
capas_T4 = [
    MAPA(),
    dict(tipo="region", estilo="tinta", poligono=LLANTO, color="#33404f", borde="#c9d6ea", opMax=.42, op=[[tSur_4 - .1, 0], [tSur_4 + .7, 1], [tRui_4, 1], [tRui_4 + .8, 0]]),
    DIORAMA("perdicion", relieve=[[tRui_4 - .2, 0], [tRui_4 + .9, 1], [T4_V1[0] + .3, 1], [T4_V1[0] + 1.2, .48], [tExp_4, .48], [T4_G1 - .3, .05]], pinturaK=[[tRui_4 - .2, 0], [tRui_4 + .9, .3], [tExp_4, .3], [T4_G1 - .4, 0]], op=1,
            alto=.6, zocalo=.34, exagera=1, roca="#4b463e", paredK=1, borde=1.6, segs=520, suavizar=1.4),
    polvo(tRui_4 - .1, 1.2, poligono=ZPOL("perdicion"), n=80, trozos=14, tam=.55, vel=.9, sube=.7, color="#9a9484", op=.5, semilla=8),
    AMB(AIRE_4, "#141a24", "#6f7986", "#8d97a2", nube="#59626f"),
    dict(tipo="proyeccion_sl", estrella=True, imagen=FO + "sellen_pie2.png", u=SO[0], v=SO[1], alto=2.5, t0=F("p4_1") + .1, t1=tCue_4 + .5, tVacio=tIma_4 + .75, color="#8fd0ff", ancla="proy", abre=[[tPro_4 - .1, 0], [tPro_4 + .5, 1]],
         canto=[[tIma_4 - .35, 0], [tIma_4 + .45, 1]], marcas=MARCAS(se_abre_en_rendijas=tPro_4 - .1, gira_de_canto=tIma_4 - .3, queda_el_haz_vacio=tIma_4 + .75)),
    dict(tipo="cadenas_sl", estrella=True, imagen=FO + "mascara_frente.png", u=PE[0], v=PE[1], alto=1.20, origen=ACA, t0=tEnc_4 - .95, tCadena=tEnc_4 - .55, dur=1.15, tTira=[tCol_4, tJur_4, tSer_4], t1=T4_G1 + 4, ancla="cuerpo", marcas=MARCAS(llegan_las_cadenas=tEnc_4 - .1, se_tensan=tEnc_4 + .6, tira=tCol_4, tira_otra_vez=tJur_4)),
    dict(tipo="verdugos_sl", estrella=True, u=PE[0], v=PE[1], n=4, sitios=[dict(dx=-1.95, dz=.34), dict(dx=-.62, dz=-1.05), dict(dx=.62, dz=-1.05), dict(dx=1.95, dz=.26)], alto=1.62, t0=tHab_4 + .3, tDeshace=tExp_4 + .5, marcas=MARCAS(se_deshacen=tExp_4 + .5)),
    pro_4]
camara_T4 = [
    cam(T4_G0, SO[0], SO[1] - .010, 19, 54, -8),
    cam(tNo_4 + .6, SO[0], SO[1], 6.4, 42, -10, y=1.15),
    cam(T4_V0[0], SO[0], SO[1], 5.7, 41, 2, y=1.15),
    cam(tIma_4 + .8, SO[0], SO[1], 6.0, 41, 9, y=1.15),
    cam(tCue_4 + .8, SO[0] - .010, SO[1] + .020, 18, 52, 4),
    cam(tPen_4 + .3, .405, .888, 27, 55, 0),
    cam(tRui_4 + .9, PE[0] + .001, PE[1] + .004, 8.5, 42, 8, y=.6),
    cam(tEnc_4 + 1.0, PE[0], PE[1] + .001, 6.6, 24, 12, y=1.15, fov=34),
    cam(tGri_4 + .6, PE[0], PE[1], 5.2, 18, 5, y=1.18, fov=34),
    cam(T4_V1[0], PE[0], PE[1], 5.8, 29, -4, y=1.15, fov=34),
    cam(T4_V1[1], PE[0] + .001, PE[1] + .006, 11.0, 44, -12, y=.7),
    cam(tBaj_4 + .7, PE[0], PE[1] + .002, 7.4, 36, -9, y=.9, fov=34),
    cam(tCol_4 + .3, PE[0], PE[1], 4.9, 26, -2, y=1.20, fov=34),
    cam(tAto_4 + .4, PE[0], PE[1], 6.9, 27, 7, y=1.0, fov=34),
    cam(tExp_4 + .3, PE[0], PE[1], 7.2, 30, 11, y=.95, fov=34),
    cam(T4_G1, PE[0] + .006, PE[1] - .006, 19, 54, 8)]
toma("T4_cadenas", T4_G0, T4_G1, capas_T4, camara_T4, desenfoque=[[T4_G0, 6], [tEnc_4, 4], [T4_G1, 6]], **ex_4, hud=[
    dict(tipo="marcador", ancla="proy", t0=tPro_4 - .1, t1=tLle_4 - .1, titulo="Proyección de Sellen", lado="der", dy=60, largo=150, color="#a9d8ff"),
    dict(tipo="marcador", ancla="llanto", t0=tPen_4 - .1, t1=tRui_4 + .3, titulo="Península del Llanto", lado="arriba", largo=44),
    dict(tipo="marcador", ancla="cuerpo", t0=tGri_4 - .1, t1=T4_V1[0] - .1, titulo="El cuerpo de Sellen", lado="abajo", dy=470, largo=40),
    dict(tipo="marcador", ancla="ruinas", t0=T4_V1[1] + .15, t1=tYa_4, titulo="Ruinas de la Perdición de la Bruja", lado="abajo", dy=390, largo=40)],
     anclas=anclas(llanto=[.405, .880, .6], ruinas=[PE[0], PE[1], 1.7]),
     estrella=["«es una PROYECCIÓN… clases con una IMAGEN» → la mujer se abre en rendijas de luz, detrás no hay nadie, y al girar de canto resulta plana como una carta → principio 2",
               "«ENCADENADO, con los grilletes que le puso la ACADEMIA» → dos cadenas cruzan el mapa desde Raya Lucaria y se tensan en el cuerpo colgado → principio 1",
               "«los que la ATORMENTAN… nunca explica QUIÉNES son» → siluetas sin cara la rodean y se deshacen en niebla antes de que las reconozcas → principio 1"])
VENTANAS["T4_cadenas"] = [[*T4_V0, "p4_1: Sellen dando clase en el sótano (sin atacarla)"], [*T4_V1, "p4_2-p4_3: Sellen da la dirección y entrada de las Ruinas de la Perdición de la Bruja"]]


# ------------------------------------------------------------------------------------------------ T5a (p4b_0) · PIEDRA FRÍA Y LUZ VERDE
# «El otro cuerpo está en Liurnia, en las TRES HERMANAS. Unas ruinas cerca de la Torre de RANNI. Un suelo FALSO. Una bodega llena de GENTE quieta. Y detrás
#  de una PARED que no existe, una MARIONETA sentada, con la misma máscara que tu maestra. ESPERANDO.»
# DIRECCIÓN: planeo a las Tres Hermanas · «ruinas» brota el enlosado · ★ «falso» las losas se deshacen · ★ «gente quieta» suben colgados de sus hilos ·
#  ★ «pared que no existe» el muro se disuelve y detrás está ella, sentada bajo una luz fría · «esperando» la luz queda solo en ella · mapa.
T5A_G0, T5A_G1 = F("p4b_0") - .15, E("p4b_0") + .9
SE, RAN = L["sala_seluvis"], L["torre_ranni"]
tTre_5, tRui_5, tTor_5, tFal_5, tBod_5, tGen_5, tPar_5, tMar_5, tMis_5, tEsp_5 = (W("p4b_0", "tres"), W("p4b_0", "ruinas"), W("p4b_0", "torre"), W("p4b_0", "falso"), W("p4b_0", "bodega"), W("p4b_0", "gente"), W("p4b_0", "pared"),
                                                                             W("p4b_0", "marioneta"), W("p4b_0", "mascara"), W("p4b_0", "esperando"))
pro_5a, ex_5a = LUZ(g0=T5A_G0, color="#94a3a0", luces="#f4f6e8"); ex_5a["modulos"] = MOD3
capas_T5a = [
    MAPA(),
    dict(tipo="nubes_mapa", alto=9, escala=5, color="#d9d4c6", op=[[T5A_G0, .34], [tTre_5 + .6, .18], [tTor_5, 0]]),
    dict(tipo="bodega_sl", estrella=True, u=SE[0], v=SE[1], ancho=4.6, alto=1.05, n=15, imagen=FO + "mascara_frente.png", t0=tRui_5 - .55, tFalso=tFal_5 - .1, tGente=tBod_5 + .1, tPared=tPar_5 + .55, tEspera=tEsp_5 - .1, t1=T5A_G1 + 4, ancla="espera",
         marcas=MARCAS(suelo_se_deshace=tFal_5 - .1, suben_los_munecos=tBod_5 + .1, pared_se_disuelve=tPar_5 + .55, la_luz_queda_en_ella=tEsp_5 - .1)),
    polvo(tFal_5, 1.1, poligono=ovalo(SE, .024, .017), n=50, trozos=12, tam=.6, vel=.8, sube=.5, color="#a9a190", op=.45, semilla=3),
    pro_5a]
camara_T5a = [
    cam(T5A_G0, .262, .440, 36, 57, 6),
    cam(tTre_5 + .6, .180, .404, 20, 53, 2),
    cam(tTor_5 + .3, SE[0], SE[1] + .003, 13, 50, -8),
    cam(tFal_5 + .6, SE[0], SE[1], 9.4, 48, -10, y=.2),
    cam(tGen_5 + .8, SE[0], SE[1] - .002, 8.2, 42, 3, y=.6),
    cam(tPar_5 + .5, SE[0], SE[1] - .010, 7.6, 38, 6, y=.75),
    cam(tMis_5, SE[0], SE[1] - .022, 5.2, 34, 1, y=.90),
    cam(tEsp_5 + .4, SE[0], SE[1] - .023, 4.7, 33, -4, y=.90),
    cam(T5A_G1, SE[0], SE[1] - .018, 6.4, 40, -5, y=.7)]
toma("T5a_bodega", T5A_G0, T5A_G1, capas_T5a, camara_T5a, desenfoque=[[T5A_G0, 6], [tPar_5, 4]], **ex_5a, hud=[
    dict(tipo="marcador", ancla="hermanas", t0=tTre_5 - .1, t1=tTor_5 - .2, titulo="Tres Hermanas", sub="Liurnia", lado="arriba", largo=52),
    dict(tipo="marcador", ancla="espera", t0=tMis_5 - .6, t1=T5A_G1, titulo="La misma máscara", lado="arriba", largo=34)],
     anclas=anclas(hermanas=[.176, .400, .6], ranni=[*RAN, .8]),
     estrella=["«Un suelo FALSO» → el enlosado de las ruinas se deshace como un hechizo y debajo no hay piso → principio 2",
               "«una bodega llena de GENTE quieta» → trece muñecos suben de la oscuridad colgados de sus hilos → principio 1",
               "«detrás de una PARED que no existe, una MARIONETA sentada» → el muro se disuelve y ella está ahí, con la máscara de tu maestra → principio 2"])


# ------------------------------------------------------------------------------------------------ T5b (p4b_2-4) · PERGAMINO Y PIEDRA TALLADA
# «Ahora, la prueba. En Liurnia hay un COMERCIANTE solitario que vende una NOTA por mil doscientas RUNAS. Se llama El SECRETO del preceptor. Quien la compra la
#  usa para encontrar la BODEGA, y ya. Pero la nota cuenta OTRA cosa. Cuenta QUIÉN visita ese lugar a menudo. // La BRUJA TALLADA. El nombre que te dio
#  Thops. // Sellen CONOCÍA esa bodega. IBA y VENÍA. Y a ti te habló como si no quisiera saber nada de su dueño.»
# DIRECCIÓN: ventana del comerciante · ★ «runas» el chorro de runas cruza y se vuelve pergamino · «quién visita» un renglón se enciende y la cámara vuela al
#  norte, a la bodega · ★ «La Bruja Tallada» el nombre se talla a cincel en una losa que sube sobre la sala · ventana de Thops · ★ «Iba y venía» un farol va
#  y viene y el camino se va gastando · mapa.
T5B_G0, T5B_G1 = F("p4b_2") - .15, E("p4b_4") + .5
ME = L["mercader_liurnia"]
tCom_5, tNot_5, tRun_5, tSec_5, tBo2_5, tOtr_5, tQui_5, tVis_5, tLug_5 = (W("p4b_2", "comerciante"), W("p4b_2", "nota"), W("p4b_2", "runas"), W("p4b_2", "secreto"), W("p4b_2", "bodega"), W("p4b_2", "otra"), W("p4b_2", "quien", 1), W("p4b_2", "visita"),
                                                                  W("p4b_2", "lugar"))
tBru_5, tNom_5, tCon_5, tIba_5, tVen_5, tDue_5 = W("p4b_3", "bruja"), W("p4b_3", "nombre"), W("p4b_4", "conocia"), W("p4b_4", "iba"), W("p4b_4", "venia"), W("p4b_4", "dueno")
T5B_V3 = [round(W("p4b_2", "encontrar") - .1, 2), round(W("p4b_2", "pero") + .05, 2)]
T5B_V1, T5B_V2 = [round(tCom_5 - .2, 2), round(tNot_5 - .25, 2)], [round(tNom_5 + .15, 2), round(F("p4b_4") - .05, 2)]
pro_5b, ex_5b = LUZ(g0=T5B_G0, color="#b0a68e", luces="#ffefd4"); ex_5b["modulos"] = MOD3
LOS = [SE[0] + .004, SE[1] + .006]
capas_T5b = [
    MAPA(),
    dict(tipo="baliza_sl", u=ME[0], v=ME[1], alto=3.4, ancho=.8, t0=W("p4b_2", "en") - .5, t1=tNot_5 + .3, color="#ffdca0", vuelve="marca de lugar; aquí es el comerciante, no la cueva de Lusat"),
    dict(tipo="runas_sl", estrella=True, de=[ME[0] + .030, ME[1] + .040, 1.2], a=[ME[0], ME[1], 1.3], t0=tRun_5 - 1.1, t1=tRun_5 + .5, n=170),
    dict(tipo="nota_sl", estrella=True, u=ME[0], v=ME[1], dy=.15, ancho=3.0, t0=tNot_5 + .1, tEscribe=tNot_5 + 1.9, durEscribe=4.6, tLee=T5B_V3[1] + .2, tQuien=tQui_5 - .1, t1=tLug_5 + .2, ancla="nota", marcas=MARCAS(se_escribe=tNot_5 + 1.9, a_media_hoja=tNot_5 + 4.2, la_luz_la_repasa=T5B_V3[1] + .2, renglon_encendido=tQui_5 - .1)),
    dict(tipo="talla_sl", estrella=True, lineas=["LA BRUJA", "TALLADA"], u=LOS[0], v=LOS[1], ancho=5.6, t0=tBru_5 - .85, tTalla=tBru_5 - .25, dur=1.3, t1=tCon_5 + .3, ancla="talla"),
    dict(tipo="sendero_sl", estrella=True, pts=[[SE[0], SE[1] + .002], [.1755, .3990], [.1715, .4060], [.1762, .4130], [.1830, .4185], [.1868, .4270], [.1840, .4370]], t0=tCon_5 + .7, pasadas=[round(tCon_5 + .7 + i * 2.15, 3) for i in range(3)], dur=1.7, ancho=.55, imagen=FO + "sellen_pie2.png", alto=1.7, marcas=MARCAS(**{f"pasada_{i + 1}": tCon_5 + .7 + i * 2.15 for i in range(3)}),
         ancla="camino"),
    pro_5b]
camara_T5b = [
    cam(T5B_G0, .246, .520, 32, 56, 6),
    cam(T5B_V1[0], ME[0], ME[1], 15, 50, 8, y=.6),
    cam(T5B_V1[1], ME[0], ME[1], 10.5, 45, 4, y=1.6),
    cam(tSec_5 + .5, ME[0], ME[1], 8.6, 45, -4, y=2.0),
    cam(tOtr_5, ME[0], ME[1], 8.2, 45, -9, y=2.05),
    cam(tVis_5 + .5, ME[0], ME[1], 7.8, 44, -4, y=2.05),
    cam(tBru_5 - .55, LOS[0], LOS[1], 11.0, 46, 5, y=1.3),
    cam(tBru_5 + 1.2, LOS[0], LOS[1], 9.4, 45, -3, y=1.3),
    cam(T5B_V2[0], LOS[0], LOS[1], 9.8, 45, -5, y=1.3),
    cam(T5B_V2[1], .1775, .4125, 10.5, 48, 6, y=.4),
    cam(tVen_5 + .8, .1785, .4150, 8.8, 47, -3, y=.3),
    cam(tDue_5 - .1, .1795, .4180, 9.6, 48, 12, y=.3),
    cam(T5B_G1, .181, .420, 17, 55, -4)]
toma("T5b_nota", T5B_G0, T5B_G1, capas_T5b, camara_T5b, desenfoque=6, **ex_5b, hud=[
    dict(tipo="marcador", ancla="nota", t0=tSec_5 - .1, t1=tBo2_5, titulo="El secreto del preceptor", sub="1 200 runas", lado="der", dx=300, largo=50),
    dict(tipo="marcador", ancla="bodega", t0=tCon_5 + .5, t1=tDue_5, titulo="La bodega de Seluvis", lado="arriba", largo=56)],
     anclas=anclas(bodega=[SE[0], SE[1], .4]),
     estrella=["«una NOTA por mil doscientas RUNAS» → el chorro de runas cruza el aire y se convierte en un pergamino que se desenrolla → principio 2",
               "«La BRUJA TALLADA» → el nombre se talla a golpe de cincel en una losa que brota sobre la bodega, con esquirlas → principio 2",
               "«IBA y VENÍA» → Sellen va y viene con su farol por el mismo camino y cada pasada lo deja más gastado → principio 3"])
VENTANAS["T5b_nota"] = [[*T5B_V1, "p4b_2: el comerciante aislado de Liurnia"], [*T5B_V3, "p4b_2: el jugador atraviesa el suelo ilusorio y baja a la bodega"], [*T5B_V2, "p4b_3: Thops hablando"]]


# ------------------------------------------------------------------------------------------------ T6 (p3_1-3) · VERDE → NEGRO → AZUL DE SELLO
# «En la Aldea del ermitaño, en el Monte GELMIR, hay un hombre SENTADO entre cristales VERDES. No habla. No se levanta. Te ACERCAS, y te regala el COMETA
#  AZUR, el rayo que BORRA jefes enteros de un solo disparo. // Es AZUR. Uno de los FUNDADORES… Y el primer maestro de SELLEN. Miró tan lejos DENTRO de esa
#  corriente que encontró la OSCURIDAD, y ahí se quedó, hechizado y muerto de MIEDO. // El otro se llama LUSAT. Está en CAELID, en el Escondrijo de Sellia,
#  una cueva de cristal morado, encerrado detrás de un SELLO. Y el OBJETO que ROMPE ese sello te lo da ELLA.»
# DIRECCIÓN: brota el Gelmir · «cristales verdes» las vetas de luz se abren desde sus pies · ventana «No habla…» · ★ «Cometa Azur» el chorro cruza el mapa y
#  lo deja chamuscado · «primer maestro de Sellen» ella aparece a su lado · ★ «DENTRO… la OSCURIDAD» el papel se abre en un túnel de estrellas que acaba
#  en negro · ventana de Azur · vuelo a Caelid · «sello» Lusat detrás del vidrio · ★ «ROMPE» el objeto cruza el mapa desde ella y lo revienta · mapa.
T6_G0, T6_G1 = F("p3_1") - .15, E("p3_3") + 1.1
AZ = L["azur"]
tAld_6, tGel_6, tSen_6, tVer_6, tNoh_6, tAce_6, tCom_6, tBor_6, tJef_6 = (W("p3_1", "aldea"), W("p3_1", "gelmir"), W("p3_1", "sentado"), W("p3_1", "verdes"), W("p3_1", "no", 0), W("p3_1", "acercas"), W("p3_1", "cometa"), W("p3_1", "borra"), W("p3_1", "jefes"))
tAzu_6, tFun_6, tPri_6, tSel_6, tLej_6, tDen_6, tCor_6, tOsc_6, tMie_6 = (W("p3_2", "azur"), W("p3_2", "fundadores"), W("p3_2", "primer"), W("p3_2", "sellen"), W("p3_2", "lejos"), W("p3_2", "dentro"), W("p3_2", "corriente"), W("p3_2", "oscuridad"), W("p3_2", "miedo"))
tHec_6 = W("p3_2", "hechizado")
tLus_6, tCae_6, tEsc_6, tCue_6, tEnc_6, tSe1_6, tObj_6, tRom_6, tEll_6 = (W("p3_3", "lusat"), W("p3_3", "caelid"), W("p3_3", "escondrijo"), W("p3_3", "cueva"), W("p3_3", "encerrado"), W("p3_3", "sello", 0), W("p3_3", "objeto"), W("p3_3", "rompe"), W("p3_3", "ella"))
T6_V3 = [round(W("p3_2", "uno") - .05, 2), round(W("p3_2", "y", 0) - .05, 2)]
T6_V1, T6_V2 = [round(tNoh_6 - .1, 2), round(tAce_6 - .1, 2)], [round(tCue_6 - .15, 2), round(tEnc_6 - .1, 2)]
AIRE_6 = [(tSen_6 - .4, tCom_6 - .1)]
pro_6, ex_6 = LUZ(AIRE_6, g0=T6_G0, color="#8c9a90", rayo="#dcffe9", sombras="#e0f0ea", ras=.026); ex_6["modulos"] = MOD3
ABI = [AZ[0] + .036, AZ[1] + .036]
capas_T6 = [
    MAPA(),
    DIORAMA("gelmir", relieve=[[tGel_6 - .5, 0], [tGel_6 + .6, 1], [tCom_6 - .2, 1], [tCom_6 + .8, .48], [tAzu_6, .48], [tPri_6 - .4, 0]], pinturaK=[[tGel_6 - .5, 0], [tGel_6 + .6, .3], [tAzu_6, .3], [tPri_6 - .4, 0]], op=1,
            alto=1.0, zocalo=.34, exagera=1, roca="#4d4438", paredK=1, borde=1.6, segs=520, suavizar=1.4),
    polvo(tGel_6 - .3, 1.3, poligono=ZPOL("gelmir"), n=80, trozos=16, tam=.55, vel=.9, sube=.8, color="#a19480", op=.5, semilla=6),
    AMB(AIRE_6, "#16211e", "#73837a", "#93a196", nube="#5d6b64"),
    dict(tipo="vetas_sl", estrella=True, u=AZ[0], v=AZ[1], radio=2.3, t0=tVer_6 - .7, dur=1.5, color="#38e0a0", op=[[tPri_6 - .6, 1], [tPri_6 + .2, 0]]),
    dict(tipo="figura_sl", imagen=FO + "azur_capa3.png", u=AZ[0], v=AZ[1], alto=1.0, t0=tSen_6 - .5, entra=.5, t1=tMie_6 + .8, ancla="azur", luzPropia=[[tCom_6 - .3, .30], [tCom_6 + .2, .75], [tJef_6, .34], [tOsc_6, .30], [tHec_6, .06]],
         escala=[[tAzu_6 - .3, 1], [tPri_6 - .2, 2.0]]),
    dict(tipo="cometa_sl", estrella=True, de=[AZ[0] + .004, AZ[1] + .002, .75], a=[.430, .430, .9], t0=tCom_6 - .05, t1=tJef_6 + .5, grosor=.62, huella=[[tPri_6 - .5, 1], [tPri_6 + .4, 0]]),
    dict(tipo="figura_sl", imagen=FO + "sellen_pie2.png", u=AZ[0] + .020, v=AZ[1] + .009, alto=1.75, t0=tPri_6 + .1, entra=.6, t1=tDen_6 + .2, ancla="alumna", luzPropia=.32, vuelve="la voz la vuelve a nombrar: primer maestro de Sellen"),
    dict(tipo="abismo_sl", estrella=True, u=ABI[0], v=ABI[1], radio=4.4, t0=tLej_6 - .3, t1=F("p3_3") + .2, tNegro=tOsc_6 - .4, color="#57d9b4", ancla="abismo", marcas=MARCAS(se_va_a_negro=tOsc_6 - .4, azur_se_apaga=tHec_6, se_cierra=F("p3_3") + .2)),
    # Lusat tras el sello
    dict(tipo="figura_sl", imagen=FO + "lusat_capa2.png", u=LU[0], v=LU[1], alto=1.6, dy=-.06, t0=tCae_6 - .4, entra=.6, t1=T6_G1 + 4, ancla="lusat", luzPropia=[[tRom_6, .55], [tRom_6 + .6, .60]], vuelve="el mismo Lusat del gancho, ahora encerrado"),
    dict(tipo="figura_sl", imagen=FO + "sellen_pie2.png", u=LU[0] - .019, v=LU[1] + .009, alto=1.6, t0=tEll_6 - .55, entra=.4, t1=T6_G1 + 4, luzPropia=.55, vuelve="«te lo da ella»: se la ve al decirlo"),
    dict(tipo="quiebra_sl", estrella=True, imagen=f"{R}/pegatinas/llave_sellia.png", u=LU[0], v=round(LU[1] + .0075, 5), dy=1.52, radio=1.35, llave=1.5, de=SO, arco=7, t0=tEsc_6 - .1, tVuela=tObj_6 - .1, tClava=tRom_6 + .05, tRompe=W("p3_3", "sello", 1) + .25,
         color="#7fb2ff", ancla="sello", anclaLlave="llave", marcas=MARCAS(cruza_el_mapa=tObj_6 - .1, se_clava=tRom_6 + .05, revienta=W("p3_3", "sello", 1) + .25)),
    pro_6]
camara_T6 = [
    cam(T6_G0, .275, .355, 32, 56, 8),
    cam(tGel_6, AZ[0] + .002, AZ[1] + .006, 12, 48, 6, y=.4),
    cam(tSen_6 + .5, AZ[0], AZ[1] + .002, 6.6, 30, 10, y=1.2, fov=34),
    cam(T6_V1[0], AZ[0], AZ[1] + .001, 4.6, 22, 3, y=1.35, fov=34),
    cam(T6_V1[1], AZ[0] + .001, AZ[1] + .001, 4.4, 23, -4, y=1.35, fov=34),
    cam(tCom_6 - .1, AZ[0] + .004, AZ[1] + .002, 6.0, 32, -10, y=1.2, fov=34),
    cam(tBor_6, .335, .385, 30, 50, -14, y=.5),
    cam(tJef_6 + .5, .345, .392, 33, 52, -10, y=.5),
    cam(tAzu_6 + .4, AZ[0], AZ[1] + .004, 10.5, 46, -4, y=.9),
    cam(tSel_6 + .3, AZ[0] - .006, AZ[1] + .008, 9.5, 45, 6, y=1.0),
    cam(tDen_6 + .4, AZ[0] + .024, AZ[1] + .028, 17, 52, 4),
    cam(tOsc_6 + .3, ABI[0] - .006, ABI[1] - .001, 15.5, 55, -6),
    cam(tMie_6 + .1, AZ[0] + .005, AZ[1] + .004, 7.6, 46, -13, y=.9),
    cam(tCae_6 + .4, LU[0] - .010, LU[1] + .006, 17, 50, 0, y=.8),
    cam(T6_V2[0], LU[0], LU[1] + .004, 9.8, 45, 6, y=1.35),
    cam(T6_V2[1], LU[0], LU[1] + .004, 8.4, 45, 0, y=1.4),
    cam(tObj_6 + .2, LU[0] - .006, LU[1] + .006, 9.6, 45, -6, y=1.4),
    cam(tRom_6 + .3, LU[0], LU[1] + .005, 7.6, 42, -2, y=1.45),
    cam(tEll_6 + .2, LU[0] - .008, LU[1] + .005, 8.0, 45, 3, y=1.2),
    cam(T6_G1, LU[0] - .012, LU[1] + .008, 21, 54, 4)]
toma("T6_maestros", T6_G0, T6_G1, capas_T6, camara_T6, desenfoque=[[T6_G0, 6], [tSen_6, 4], [T6_G1, 6]], **ex_6, hud=[
    dict(tipo="marcador", ancla="aldea", t0=tAld_6 - .1, t1=tSen_6 - .2, titulo="Aldea del ermitaño", sub="Monte Gelmir", lado="arriba", largo=52),
    dict(tipo="marcador", ancla="rayo", t0=tBor_6 + .1, t1=T6_V3[0] - .1, titulo="Cometa Azur", lado="arriba", largo=64, color="#a8f0ff"),
    dict(tipo="marcador", ancla="azur", t0=T6_V3[1] + .1, t1=tLej_6 - .3, titulo="Maestro Azur", sub="fundador de la hechicería", lado="izq", largo=90, color="#a8f0d0"),
    dict(tipo="marcador", ancla="alumna", t0=tSel_6 - .1, t1=tLej_6, titulo="Sellen, su alumna", lado="der", largo=70),
    dict(tipo="marcador", ancla="escondrijo", t0=tEsc_6 + .1, t1=T6_V2[0] - .05, titulo="Escondrijo de Sellia", sub="Caelid", lado="arriba", largo=60, color="#cdb4ff"),
    dict(tipo="marcador", ancla="lusat", t0=tEll_6 - .1, t1=T6_G1, titulo="Maestro Lusat", lado="arriba", largo=40, color="#cdb4ff")],
     anclas=anclas(aldea=[*L["aldea_ermitano"], .5], escondrijo=[LU[0], LU[1], 2.0], rayo=[.345, .380, 1.4]),
     estrella=["«el COMETA AZUR, el rayo que BORRA jefes enteros» → el chorro sale de Azur, cruza medio mapa y deja la tierra chamuscada → principio 2",
               "«sentado entre cristales VERDES» → vetas de luz verde se abren por la ladera desde sus pies → principio 1",
               "«Miró tan lejos DENTRO… que encontró la OSCURIDAD» → el papel se abre en un túnel de estrellas y el fondo se va a negro → principio 1",
               "«el OBJETO que ROMPE ese sello te lo da ELLA» → el rompesellos cruza el mapa desde el sótano de Sellen y revienta el sello como vidrio → principio 2"])
VENTANAS["T6_maestros"] = [[*T6_V1, "p3_1: Azur sentado entre cristales verdes"], [*T6_V3, "p3_2: hechiceros / aulas de la Academia, o Azur de cerca"], [*T6_V2, "p3_3: cueva de cristal morado del Escondrijo de Sellia y su sello"]]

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
                        for h in hs if h["tipo"] in ("marcador", "pegatina", "aviso", "descripcion", "mensaje", "botin")])
    json.dump(EV, open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for n, (a, b) in LISTA.items():
        print(f"{n:24s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")

