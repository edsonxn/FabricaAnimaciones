# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de «5 atrocidades de FIA» (Runa Caída, 28-dic-2026; Gavilán). Ayudantes copiados de er_sellen_atrocidades/atlas/tomas.py;
las FORMAS son nuevas (capas `_fi` de capas_fi.js y escenarios de escenarios_fi.js). Notas, material y trampas: atlas/NOTAS.md. PAPEL = `ti_mundo_8k.jpg` (y `ti_rios_8k.jpg`
para el subsuelo), giro ≤ ±35°. Lugares en `_medir/lugares_fi.json` (cada uno con su fuente).
  python -X utf8 videos/er_fia_atrocidades/atlas/tomas.py   → tomas/*.json + _lista.json + _hud.json + _ventanas.json
  python -X utf8 nucleo/atlas3d/chequeo.py videos/er_fia_atrocidades/atlas/tomas --canal runa_caida
  python nucleo/atlas3d/turno.py --yo er_fia_atrocidades "python -X utf8 videos/er_fia_atrocidades/atlas/cuadros.py <Tn>"      (revisión, FI_MUESTRAS=16)
  python nucleo/atlas3d/turno.py --yo er_fia_atrocidades "python -X utf8 videos/er_fia_atrocidades/atlas/renderiza.py <Tn>"    (definitivo)
"""
import json
import math
import os
import re
import unicodedata

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(AQUI, os.environ.get("FI_DEST") or "tomas"); os.makedirs(DEST, exist_ok=True)      # renderiza.py escribe los definitivos en tomas_def/ para que una prueba a la vez no se los pise


def _guarda(o, nombre):      # atómico: nadie lee nunca un JSON a medias
    p = os.path.join(DEST, nombre); t = f"{p}.{os.getpid()}.tmp"
    with open(t, "w", encoding="utf-8") as f:
        json.dump(o, f, ensure_ascii=False, indent=1)
    os.replace(t, p)


V = os.path.dirname(AQUI)
R = "/videos/er_fia_atrocidades"
W_, H_ = 1920, 1080

_TLP = os.environ.get("FI_TL") or os.path.join(V, "timeline.json")
if not os.path.exists(_TLP):                                                     # sin voz todavía: tiempos provisionales (solo para cuadros)
    _TLP = os.path.join(AQUI, "_pruebas", "timeline_prov.json"); print("!! timeline PROVISIONAL (no renderizar definitivas)")
TL = json.load(open(_TLP, encoding="utf-8")) if os.path.exists(_TLP) else {"escenas": []}
FR = {f["key"]: f for e in TL["escenas"] for f in e.get("frases", [])}
ESC = {e["id"]: e for e in TL["escenas"]}
_LP = os.path.join(AQUI, "_medir", "lugares_fi.json")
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


MUESTRAS = int(os.environ.get("FI_MUESTRAS", "0"))       # FI_MUESTRAS=16 al sacar cuadros de revisión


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
        if str(c.get("tipo", "")).endswith("_fi"):           # capas propias: tiempos y claves a cualquier profundidad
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
    _guarda(EX, nombre + ".json")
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

def MARCAS(**ev):
    """lo que cambia DENTRO de una capa `_fi` (una losa que se deshace, un tirón): {que: t0}. La capa no lo lee; es para que el chequeo de huecos lo vea.
    Solo cambios que se VEN en el cuadro y que la capa hace de verdad a ese tiempo."""
    return [dict(t0=round(t, 3), que=k) for k, t in ev.items()]


MOD = [R + "/atlas/capas_fi.js", R + "/atlas/escenarios_fi.js", "/nucleo/atlas3d/capas_pro.js"]      # pro SIEMPRE al final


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


FO = f"{R}/atlas/fotos/"


def S(x, z):
    """(u, v) de un punto local de un escenario puesto en el centro SIN capa mapa (D = 66.7)."""
    return round(.5 + x / 100, 5), round(.5 + z / 66.7, 5)


def cs(t, x, y, z, dist, incl, giro, fov=45):
    """cámara dentro de un escenario: mira al punto local (x, y, z). giro 0 = desde el sur (+z), 90 = desde el este (+x), 180 = norte, 270 = oeste."""
    u, v = S(x, z)
    return cam(t, u, v, dist, incl, giro, y=y, fov=fov)


def cq(t, pos, mira, fov=45):
    """cámara por POSICIÓN y punto al que mira (locales del escenario)."""
    dx, dy, dz = (p - q for p, q in zip(pos, mira)); h = math.hypot(dx, dz)
    return cs(t, *mira, round(math.hypot(h, dy), 3), round(math.degrees(math.atan2(dy, h)), 2), round(math.degrees(math.atan2(dx, dz)) % 360, 2), fov)


def INTERIOR(g0, g1, muestras=24, fondo="#0b0f16", niebla="#3a4250", dens=.012, exposicion=1.0, apertura=1.8, **kw):
    """revelado de los tres escenarios (el mismo que se miró en _medir/esc_*.jpg)."""
    pro, ex = LUZ(aire=(), ras=dens, lejos=dens, g0=g0, g1=g1, color=niebla, horizonte=0, rayo="#ffd9a0", muestras=muestras, exposicion=exposicion)
    pro["lente"]["apertura"] = apertura; pro["sombraNubes"] = 0; pro["niebla"].update(rayos=0, alto=3); pro.update(kw)
    ex["ambientacion"].update(sol=.02, relleno=.16); ex["ambientacion"]["rim"]["int"] = 0; ex["fondo"] = fondo
    return pro, ex


MESA = dict(tipo="mesa_redonda_fi", u=.5, v=.5, dy=0)
LADO = dict(u=.5, v=.5, dy=0)      # base de calor_fi / ascua_fi en coordenadas locales del escenario

# ------------------------------------------------------------------------------------------------ T1 · GANCHO (introb_1, introb_2) · escenario A
# DIRECCIÓN: abre pegada al abrazo · «te QUITÓ algo» el calor te sale por la espalda y sube a ella · «FUERZA vital… VOLUNTAD» las velas del cuarto se apagan en ola
#  desde la cama y su lumbre vuela hacia Fia · «que SÍ» el hogar se va a azul ceniza · «HOY» la cámara sale de espaldas por el pasillo, del frío al oro del salón ·
#  «en las CINCO apareces TÚ» cinco brasas saltan de la gracia y se quedan en la mesa, una por atrocidad.
T1_G0, T1_G1 = F("introb_1") - .25, E("introb_2") + .3
tQu, tFu, tVo, tSi, tCo = W("introb_1", "quito"), W("introb_1", "fuerza"), W("introb_1", "voluntad"), W("introb_1", "si"), W("introb_1", "como")
tHoy, tMuj, tCam, tMes, tLas, tAp = F("introb_2"), W("introb_2", "mujer"), W("introb_2", "cama"), W("introb_2", "mesa"), W("introb_2", "cinco", 1), W("introb_2", "apareces")
AB = (10.45, .95)                                                                    # el abrazo, al borde de la cama
pro_1, ex_1 = INTERIOR(T1_G0, T1_G1, muestras=32)
A1, tSue1 = (AB[0], .84), tCo + 1.1                                                    # en T1 van un palmo por delante de la cama (si giran con la cámara, el larguero los corta)
vela_a_fia = lambda x, y, z, t, s: dict(tipo="calor_fi", **LADO, ruta=[[x, y, z], [(x * 2 + A1[0]) / 3, y + .35, (z * 2 + A1[1]) / 3], [(x + A1[0] * 2) / 3, 1.55, (z + A1[1] * 2) / 3 - .15], [A1[0], 1.12, A1[1] - .06]], n=110, vel=2.2, ancho=.10, tam=.022,  # noqa: E731
                                          hebras=4, luz=.9, semilla=s, vuelve="es el mismo calor, de vela en vela", avance=[[t, 0], [t + .9, 1]], flujo=[[t, 0], [t + .15, 1], [t + 1.6, 1], [t + 2.5, 0]], t0=t, t1=t + 2.6)
capas_T1 = [
    dict(MESA, sinSilla=[5], apaga=dict(x=A1[0], z=A1[1], r=[[tFu - .1, 0], [tFu + .3, 1.2], [tVo, 3.2], [tVo + .9, 4.4]]), fuego=[[tVo, 1], [tSi, .5], [tCo + .4, .16]], frio=[[tVo + .2, 0], [tSi + .5, 1]], luzCama=[[tSue1 + .4, 0], [tHoy + 1.0, 9.0], [tMes, 9.0], [tMes + .9, 0]],
         gracia=[[tHoy + 1.5, 1], [tHoy + 2.5, .08], [tMes, .08], [tMes + .7, 1], [tLas - .15, 1], [tLas + .55, .20]]),
    dict(tipo="figura_fi", imagen=FO + "fia_abrazo_x3b.png", vuelve="es el mismo abrazo", u=S(*A1)[0], v=S(*A1)[1], dy=-.012, alto=1.36, yaw=[180, 8], luzPropia=[[T1_G0, .42], [tSi, .42], [tCo, .30]], t0=T1_G0 - 1, t1=tSue1 + 1.3, entrada="nada", mancha=.7, deshace=[[tSue1, 0], [tSue1 + 1.2, 1]], filo="#ff8a3a"),
    dict(tipo="figura_fi", imagen=FO + "fia_sentada.png", vuelve="es ella", u=S(*A1)[0], v=S(0, .76)[1], dy=0, alto=1.34, luzPropia=[[tSue1, .34], [tHoy + 1.0, .70], [tMuj, .85]], t0=tSue1, entrada="nada", mancha=.7, deshace=[[tSue1, 1], [tSue1 + 1.1, 0]], filo="#ff8a3a"),
    dict(tipo="calor_fi", **LADO, vuelve="es el mismo calor", abre=2.6, ruta=[[A1[0] + .02, .62, A1[1] - .10], [A1[0] + .16, .70, A1[1] - .20], [A1[0] + .28, .84, A1[1] - .26], [A1[0] + .32, .99, A1[1] - .27], [A1[0] + .18, 1.13, A1[1] - .22], [A1[0] - .04, 1.15, A1[1] - .08]], n=200, vel=.55, ancho=.12, tam=.022, hebras=11, luz=.9, semilla=3,
         avance=[[tQu - .15, 0], [tQu + .8, 1]], flujo=[[tQu - .15, 0], [tQu + .1, 1], [tSi, 1], [tCo + .6, 0]], t0=tQu - .2, t1=tCo + .7),
    vela_a_fia(13.1, .6, .6, tVo, 11), vela_a_fia(13.1, 1.6, -1.15, tVo - .1, 12), vela_a_fia(7.92, 1.5, -1.84, tVo + .25, 13), vela_a_fia(13.1, 1.75, 2.25, tFu + .5, 14), vela_a_fia(11.85, .96, .555, tFu + .1, 15),
    dict(tipo="ascua_fi", **LADO, vuelve="la misma brasa", ruta=[[A1[0] - .06, 1.0, A1[1] - .08], [A1[0] - .05, 1.02, A1[1] - .08]], avance=0, tam=.045, estela=20, luz=[[T1_G0, .11], [tSue1, .11], [tSue1 + 1, .8]], brillo=[[tFu + .4, 0], [tVo + .8, 1], [tHoy + 1, 1]], t0=tFu, t1=tMes + .5),
] + [dict(tipo="ascua_fi", **LADO, ruta=[[0, 1.7, 0], [math.cos(a) * .7, 1.9, math.sin(a) * .7], [math.cos(a) * 1.42, .82, math.sin(a) * 1.42]], avance=[[tLas - .25 + i * .08, 0], [tLas + .3 + i * .08, 1]], tam=.062, luz=.45, color="#ff3c16", brillo=[[tLas + .3 + i * .08, 1.4], [tLas + .8 + i * .08, 1.0]], estela=40, semilla=20 + i,
          t0=tLas - .25 + i * .08) for i, a in enumerate([-2.11 + q for q in (-1.72, -.86, 0, .86, 1.72)])] + [pro_1]
K_1 = [cs(T1_G0, A1[0], .98, A1[1], 1.75, 12, 194, 40), cs(tQu + .3, A1[0], .96, A1[1], 1.95, 9, 182, 42), cs(tVo, A1[0] + .1, .92, A1[1] - .1, 2.6, 13, 164, 46), cs(tCo - .2, A1[0], .92, .7, 2.45, 12, 184, 50), cs(tSue1 + .7, A1[0], .90, .7, 2.5, 10, 200, 50),
       cq(tHoy + 1.9, (8.0, 1.25, -.05), (10.3, .88, .74), 48), cq(tMuj - 2.0, (7.0, 1.22, -.19), (10.4, .86, .78), 46), cq(tMuj + .3, (5.7, 1.2, -.46), (10.4, .80, .80), 38), cq(tCam + .45, (4.95, 1.2, -.60), (10.4, .78, .80), 33),   # sale de espaldas por el arco, con ella y la cama en el centro
       cq(tMes + .95, (.2, 1.98, -1.95), (3.6, 1.0, .1), 46), cq(tLas + .2, (-1.9, 2.35, -2.2), (.1, .85, 0), 48), cq(T1_G1, (-1.5, 2.6, -2.5), (0, .85, 0), 46)]
toma("T1_recibo", T1_G0, T1_G1, capas_T1, K_1, estrella=["«te QUITÓ algo… tu FUERZA vital» → el calor sale en hebras por la espalda y las velas del cuarto vuelan apagándose hacia Fia → principio 2"], eventos=MARCAS(calor=tQu, velas=tFu, voluntad=tVo, ceniza=tSi, sale=tHoy + .9, salon=tMes, cinco=tLas), **ex_1)

# ------------------------------------------------------------------------------------------------ T1b · el ascua cruza el mapa (introb_3) · papel a contraluz
# DIRECCIÓN: la brasa cae de noche sobre las Tierras Intermedias, la cámara baja con ella · «para QUÉ» roza el papel junto a Leyndell y se hunde · «lo DIJO ella» el papel se vuelve
#  traslúcido y por debajo aparecen las raíces del subsuelo, con la brasa ya quieta en el trono · «casi NADIE» se apaga hasta quedar un punto que late.
T1B_G0, T1B_G1 = F("introb_3") - .1, E("introb_3") + .5
TR = L["trono"]; tQue, tCal, tDij, tNad = W("introb_3", "que"), W("introb_3", "calor"), W("introb_3", "dijo"), W("introb_3", "nadie")
tToca = tCal + .15
pro_1b, ex_1b = LUZ((), muestras=32, g0=T1B_G0, color="#2a2d3a", rayo="#ffd9a0", sombras="#cdd6ee", luces="#ffe9cc", exposicion=.62)
RU = [[.395, .60, 15], [.405, .53, 11.5], [.44, .45, 7.2], [.468, .385, 3.0], [TR[0], TR[1], .12]]
capas_T1b = [
    MAPA(), dict(tipo="ascua_fi", vuelve="la misma brasa que salió de la mesa", rutaUV=RU, avance=[[T1B_G0, .02], [tQue, .30], [tToca, 1]], tam=.34, luz=[[tQue, 60], [tQue + .4, 36], [tToca - .2, 26], [tToca + .15, 22], [tToca + .8, 34]], estela=90, brillo=[[T1B_G0, 1], [tToca - .7, 1], [tToca - .25, .72], [tToca + .3, .5], [tDij, .8], [tNad + .3, .5]], late=.2, t0=T1B_G0 - 1),
    dict(tipo="trasluz_fi", u=TR[0], v=TR[1], tope=16, r=[[tToca, .3], [tToca + 1.1, 7.5], [tDij + .8, 12], [tNad, 12], [T1B_G1, 6]], k=[[tToca - .05, 0], [tToca + .25, 1]], t0=tToca - .1), pro_1b]
K_1b = [cam(T1B_G0, .395, .60, 5.5, 49, -24, y=15, fov=40), cam(tQue, .41, .52, 8, 49, -14, y=10.5, fov=41), cam(tToca, TR[0], TR[1] + .004, 11, 47, -4, y=1.0, fov=40), cam(tDij + .8, TR[0] - .004, TR[1] + .012, 27, 58, 6, fov=38), cam(T1B_G1, TR[0], TR[1] + .004, 19, 54, 12, fov=38)]
toma("T1b_ascua", T1B_G0, T1B_G1, capas_T1b, K_1b, hud=[dict(tipo="marcador", ancla="trono", t0=tDij + .35, t1=T1B_G1 - .35, titulo="Fondo de Raíz Profunda", sub="debajo de Leyndell", lado="arriba", largo=74)], anclas=anclas(trono=[TR[0], TR[1], .6]), estrella=["«para qué quería tu CALOR» → la última brasa cae en el papel y lo pone a contraluz: debajo aparecen las raíces del trono → principio 2"], eventos=MARCAS(cae=tQue, toca=tToca, trasluz=tToca + .3, raices=tDij, apaga=tNad), **ex_1b)

# ------------------------------------------------------------------------------------------------ T2 · el pasillo (p5_1, p5_2) · escenario A, a pie
# DIRECCIÓN: a la altura de tus ojos: la mesa y sus armas · «al FONDO» por el arco · «CHIMENEA» la lumbre se aviva al cruzar la puerta · «MUJER» ella, sentada · «no te VENDE / no te MANDA» la cámara
#  se acerca despacio, sin nada que hacer · «acto SAGRADO» las velas suben a la vez, como un altar · «entre sus BRAZOS» el abrazo · «REGALO» la bendición brota entre los dos y flota hacia ti.
T2_G0, T2_G1 = F("p5_1") - .2, E("p5_2") + .4
tFo, tChi, tMu, tVe, tMa, tPe = W("p5_1", "fondo"), W("p5_1", "chimenea"), W("p5_1", "mujer"), W("p5_1", "vende"), W("p5_1", "manda"), W("p5_1", "permiso")
tVu, tSag, tBra, tReg, tBen = W("p5_2", "vulgar"), W("p5_2", "sagrado"), W("p5_2", "brazos"), W("p5_2", "regalo"), W("p5_2", "bendicion")
pro_2, ex_2 = INTERIOR(T2_G0, T2_G1)
tSw = T2_G0 + (math.ceil((tBra - T2_G0) * 30) - .5) / 30      # el relevo cae a medio cuadro, con la capa llenando la pantalla
AL2 = [[tMu, .42], [tVe, .72], [tVu - .1, .72], [tVu + .5, .46], [tSag - .1, .46], [tSag + .5, .82], [tBra - .2, .5]]      # «vulgar» la enfría, «sagrado» la enciende
capas_T2 = [
    dict(MESA, fuego=[[tChi - .4, .35], [tChi + .5, 1.25], [tMu + .5, 1], [tVu - .1, 1], [tVu + .5, .30], [tSag - .1, .30], [tSag + .5, 1.35], [tBra + .6, 1]], frio=[[tVu - .1, 0], [tVu + .5, .65], [tSag - .1, .65], [tSag + .4, 0]], velas=[[tVu - .1, .85], [tVu + .5, .45], [tSag - .1, .45], [tSag + .6, 1.8], [tBra + .6, 1.0]], luzCama=[[tSag - .1, 0], [tSag + .6, 9], [tBra + 1, 3]]),
    dict(tipo="figura_fi", imagen=FO + "fia_sentada.png", vuelve="es ella", u=S(*AB)[0], v=S(*AB)[1], dy=0, alto=1.34, luzPropia=AL2, t0=T2_G0 - 1, t1=tBra, op=[[tSag + .549, 1], [tSag + .55, 0]], entrada="nada", mancha=.7, asiento=[-.12, .24, .75, .45]),
    dict(tipo="figura_fi", imagen=FO + "fia_sentada.png", vuelve="es ella", u=S(*AB)[0], v=S(*AB)[1], dy=0, alto=1.34, luzPropia=AL2, t0=tSag + .55, op=[[tSw, 1], [tSw + .001, 0]], entra=.002, entrada="nada", mancha=.7, yaw=[192, 6], asiento=[-.12, .24, .75, .45]),
    dict(tipo="figura_fi", imagen=FO + "fia_abrazo_x3b.png", vuelve="es el mismo abrazo", u=S(*AB)[0], v=S(*AB)[1], dy=-.012, alto=1.36, luzPropia=.42, t0=tSw, entra=.002, entrada="nada", mancha=.7, yaw=[187, 8]),
    dict(tipo="figura_fi", imagen=FO + "bendicion.png", u=[[tReg - .1, S(AB[0] - .10, 0)[0]], [tReg + .9, S(AB[0] - .56, 0)[0]]], v=[[tReg - .1, S(0, AB[1] - .20)[1]], [tBen + .8, S(0, AB[1] - .50)[1]]], dy=[[tReg - .1, .80], [tReg + .8, 1.02], [tBen + .8, .94]], alto=.36, suave=1, ancla="bendicion", fondo=[[tReg, 0], [tReg + .6, .85]], luzPropia=1.35, t0=tReg - .1, entra=.5, entrada="nada", mancha=0,
         aura=dict(color="#ffcf7a", op=[[tReg - .1, 0], [tReg + .5, .10]])),
    pro_2]
# «entre sus BRAZOS»: la cámara (tú) se hunde en la capa negra y al salir ya son dos
K_2 = [cs(T2_G0, -.9, 1.15, .4, 2.6, 8, 268, 50), cs(tFo - .2, 3.0, 1.2, .2, 2.6, 6, 284, 50), cs(tChi - .3, 6.9, 1.2, 0, 2.6, 4, 270, 52), cs(tMu, 9.4, 1.0, .55, 2.7, 4, 262, 48), cs(tVe, 10.35, .84, .92, 1.55, 10, 238, 40), cs(tMa + .2, 10.42, 1.08, .92, 1.26, 4, 222, 36), cs(tPe + .5, 10.44, 1.08, .92, 1.22, 3, 204, 36),
       cs(tSag + .3, 10.4, .95, .9, 2.7, 12, 196, 46), cs(tBra - .72, 10.4, .97, .9, 1.95, 10, 192, 42), cs(tBra - .10, 10.234, .765, 1.012, .19, 2, 194, 38), cs(tBra + .10, 10.234, .765, 1.012, .19, 2, 194, 38), cs(tBra + 1.3, 10.4, .95, .9, 2.05, 10, 184, 42), cs(tBen + .4, 10.20, 1.02, .75, 1.62, 8, 178, 40), cs(T2_G1, 10.16, 1.02, .70, 1.45, 7, 175, 40)]
toma("T2_pasillo", T2_G0, T2_G1, capas_T2, K_2, hud=[dict(tipo="marcador", ancla="bendicion", t0=tBen - .1, t1=T2_G1 - .2, titulo="Bendición del baldaquino", lado="der", largo=46)], estrella=["«a cambio te deja un REGALO» → la bendición brota de entre los dos cuerpos y flota hacia el espectador → principio 3"], eventos=MARCAS(arco=tFo, lumbre=tChi, fia=tMu, permiso=tPe, altar=tSag, abrazo=tBra, regalo=tReg), **ex_2)

# ------------------------------------------------------------------------------------------------ T3 · el oficio en velas (p5b_3 «En su tierra…», p5b_4) · bodegón sobre la Mesa Redonda
# DIRECCIÓN: macro sobre la mesa a oscuras: siete velas (los campeones) y un cirio gris y frío (el noble) · «uno DETRÁS de otro» cada llama deja su vela y cruza al cirio · «VOLVIERA a vivir» el pabilo
#  del cirio se pone al rojo, casi prende · «la GRACIA» el haz dorado se enciende de golpe y lo apaga todo · «le FALTAN dos cosas» el humo se abre: «un MUERTO» el cirio, «y CAMPEONES» la fila apagada.
T3_G0, T3_G1 = W("p5b_3", "en", 1) - .5, E("p5b_4") + .4
tTi, tRe, tUno, tNo, tDab, tViv = W("p5b_3", "tierra"), W("p5b_3", "recibia"), W("p5b_3", "uno"), W("p5b_3", "noble"), W("p5b_3", "daba"), W("p5b_3", "volviera")
tGra, tAbr, tEch, tFal, tUnM, tYca = W("p5b_4", "gracia"), W("p5b_4", "abriera"), W("p5b_4", "echaron"), W("p5b_4", "faltan"), W("p5b_4", "muerto", 1), W("p5b_4", "campeones")
pro_3, ex_3 = INTERIOR(T3_G0, T3_G1, dens=.006)
pro_3["lente"]["apertura"] = 2.8
sale = np.linspace(tRe + .2, tDab + .3, 7)
VEL = [dict(x=round(-.52 + .035 * math.sin(i * 2.3), 3), y=0, z=round(.62 - i * .205, 3), h=[.30, .22, .34, .26, .31, .20, .27][i], r=.036, tSale=round(float(sale[[3, 1, 5, 0, 2, 6, 4][i]]), 3)) for i in range(7)]
CIR = dict(x=.42, y=0, z=.02, h=.40, r=.075)
HUE = [dict(x=.36, z=.29, R=.115, tNace=tFal + .1, tLlena=tUnM - .15, cirios=[dict(x=.36, z=.29, h=.24, r=.052, prende=0)]),      # «dos cosas»: dos huecos vacíos a los lados del cirio; «un muerto» = un cirio frío; «campeones» = tres velas encendidas
       dict(x=.36, z=-.25, R=.135, tNace=tFal + .75, tLlena=tYca - .15, cirios=[dict(x=.36, z=-.19, h=.19, r=.024, prende=1), dict(x=.31, z=-.27, h=.25, r=.026, prende=1), dict(x=.41, z=-.30, h=.15, r=.023, prende=1)])]
capas_T3 = [
    dict(MESA, armas=False, sinSilla=[4], gracia=[[T3_G0, 0], [tGra - .12, 0], [tGra + .12, 1.8], [tGra + 1.2, .8], [tEch + .5, .28]], velas=[[T3_G0, .25], [tGra, .25], [tGra + .3, .08]], fuego=.5),
    dict(tipo="rito_fi", u=S(1.05, 0)[0], v=S(0, .25)[1], dy=.748, velas=VEL, fria=CIR, vuelo=1.7, tSoplo=tGra + .1, tAbre=tAbr, tHumo=[round(float(x), 3) for x in tEch + .30 * np.array([0, 1, 2, 3, 4, 5, 6])], huecos=HUE, relleno=[[tGra - .3, .10], [tGra + .5, 3.4], [tEch + .5, 4.2]], t0=T3_G0 - 1), pro_3]
CX, CZ = 1.05, .25
K_3 = [cs(T3_G0, CX - .50, .93, CZ + .25, .95, 13, 40, 38), cs(tRe + .3, CX - .45, .95, CZ + .1, 1.15, 12, 22, 38), cs(tNo, CX - .05, .98, CZ, 1.35, 11, 4, 40), cs(tViv, CX + .36, 1.08, CZ, .85, 8, -22, 36), cs(tGra - .1, CX + .40, 1.12, CZ, .72, 7, -30, 36),
       cs(tGra + .9, CX - .1, 1.05, CZ, 1.9, 14, 34, 44), cs(tEch + .5, CX - .10, 1.0, CZ, 1.70, 16, 58, 42), cs(tFal, CX + .22, .97, CZ + .02, 1.28, 16, 84, 42), cs(tUnM + .1, CX + .24, .97, CZ + .02, 1.18, 15, 92, 42), cs(T3_G1, CX + .22, .96, CZ + .02, 1.24, 14, 100, 42)]
toma("T3_velas", T3_G0, T3_G1, capas_T3, K_3, hud=[dict(tipo="marcador", ancla="campeones", fijo=True, t0=tUno - .75, t1=tUno + 2.6, titulo="Los campeones", lado="arriba", largo=34), dict(tipo="marcador", ancla="noble", t0=tNo - .15, t1=tNo + 3.2, titulo="Un noble muerto", lado="izq", largo=60),
     dict(tipo="marcador", ancla="hueco1", t0=tUnM - .1, t1=T3_G1 + .5, titulo="Un muerto", lado="izq", largo=54), dict(tipo="marcador", ancla="hueco2", t0=tYca - .1, t1=T3_G1 + .5, titulo="Campeones", lado="arriba", largo=44)],
     anclas=anclas(campeones=[S(1.05 + VEL[3]["x"], 0)[0], S(0, .25 + VEL[3]["z"])[1], .748 + .34 + .15], hueco1=[S(1.05 + .36, 0)[0], S(0, .25 + .34)[1], .748 + .15], hueco2=[S(1.05 + .36, 0)[0], S(0, .25 - .25)[1], .748 + .38], noble=[S(1.05 + CIR["x"], 0)[0], S(0, .25 + CIR["z"])[1], .748 + CIR["h"] * .75]), estrella=["«recibía el calor de muchos campeones, uno DETRÁS de otro» → cada llama abandona su vela y cruza al cirio frío; la gracia sopla y las mata → principio 2"], eventos=MARCAS(**{f"llama{i}": float(x) for i, x in enumerate(sale)}, pabilo=tViv, gracia=tGra, abre=tAbr, humo=tEch, humo2=tEch + .9, humo3=tEch + 1.8, hueco1=tFal + .1, hueco2=tFal + .75, cirio=tUnM, velas3=tYca), **ex_3)

# ------------------------------------------------------------------------------------------------ T4 · salen del agua (p4_1, p4_2) · escenario B
# DIRECCIÓN: a ras del agua, el Príncipe al fondo · «PRIMERO uno», «LUEGO otro», «LUEGO tres» suben del agua · «los MATA» se consumen con filo de oro (runas) · «mira bien al SEGUNDO»
#  lo mismo hacia atrás: uno solo se rehace · «SOMBRERO» la cámara sube por él · «es ROGIER» el azul se le va y queda el hombre.
T4_G0, T4_G1 = F("p4_1") - .2, E("p4_2") + .5
tTro, tCin, tU1, tO2, tT3, tMat, tCob, tSig = W("p4_1", "trono"), W("p4_1", "cinco"), W("p4_1", "uno"), W("p4_1", "otro"), W("p4_1", "tres"), W("p4_1", "mata"), W("p4_1", "cobra"), W("p4_1", "sigue")
tSe, tSom, tEst, tRog = W("p4_2", "segundo"), W("p4_2", "sombrero"), W("p4_2", "estoque"), W("p4_2", "rogier")
tCorte = T4_G0 + (math.ceil((tRog - .17 - T4_G0) * 30) - .5) / 30      # el relevo cae justo entre dos cuadros: nunca se ven los dos a la vez
pro_4, ex_4 = INTERIOR(T4_G0, T4_G1, fondo="#3a2611", niebla="#7a5630", dens=.020)
CAMP = [("campeon1", 0, 1.4, 1.95, tU1), ("campeon_rogier", -1.7, 2.0, 1.75, tO2), ("campeon_lionel", 1.8, 2.1, 2.05, tT3), ("campeon2", 3.1, .7, 1.95, tT3 + .18), ("campeon3", -3.1, .6, 1.95, tT3 + .34)]
az = lambda n, x, z, h, t, t1: dict(tipo="figura_fi", imagen=FO + n + ".png", u=S(x, 0)[0], v=S(0, z)[1], dy=-.05, alto=h, luzPropia=1.05, op=.96, reflejo=.62, t0=t - .1, t1=t1, entra=.9, entrada="sube", mancha=.2, vuelve="el segundo vuelve", aura=dict(color="#5f9dff", agua=True, op=[[t, .9], [t + 1.2, .42]]))  # noqa: E731
capas_T4 = [dict(tipo="raigambre_fi", u=.5, v=.5, dy=0, brota=[[T4_G0, .35], [tTro, .5], [tCin + .5, 1]], luzMuerte=[[T4_G0, 1], [tTro, 1.6], [tU1, 1]])]
capas_T4 += [dict(az(n, x, z, h, t, tMat + 1.7 + i * .12), **({"suave": True} if n == "campeon3" else {}), deshace=[[tMat + .05 + i * .12, 0], [tMat + 1.5 + i * .12, 1]]) for i, (n, x, z, h, t) in enumerate(CAMP)]
capas_T4 += [dict(tipo="onda_fi", vuelve="uno, otro y tres salen de la misma agua", u=S(x, 0)[0], v=S(0, z)[1], dy=.05, radio=1.7, t0=t - .15) for n, x, z, h, t in CAMP]
capas_T4 += [dict(az("campeon_rogier", 0, 1.6, 1.75, tSig + .9, tRog + .25), entrada="nada", entra=.05, balanceo=1, op=[[tCorte - .001, .96], [tCorte, 0]], aura=dict(color="#8fbcff", agua=True, op=[[tSe, .42], [tRog - .55, .42], [tRog - .2, 40]]), deshace=[[tSe - .55, 1], [tSe + .55, 0]]),
             dict(tipo="figura_fi", imagen=FO + "rogier_pie2.png", vuelve="es él", u=S(0, 0)[0], v=S(0, 1.6)[1], dy=0, alto=1.78, luzPropia=.45, balanceo=.6, aura=dict(color="#8fbcff", agua=True, op=[[tRog - .2, 30], [tRog + .12, 5], [tRog + .9, 0]]), t0=tCorte - .001, entra=.001, entrada="nada", mancha=.6), pro_4]
K_4 = [cs(T4_G0, -.6, 4.6, -4.6, 5.6, -8, -26, 44), cs(tTro + .3, -.3, 3.2, -4.0, 7.6, 1, -10, 44), cs(tU1 - .1, 0, 1.25, .6, 6.2, 3, 8, 40), cs(tO2 + .3, -.7, 1.15, 1.3, 5.6, 4, -4, 42), cs(tT3 + .5, 0, 1.25, 1.2, 7.2, 6, 4, 46), cs(tMat, 0, 1.15, 1.2, 6.8, 8, 12, 46), cs(tSig, 0, 1.2, 1.4, 6.0, 5, 6, 44),
       cs(tSe + .1, 0, 1.36, 1.6, 2.0, 3, -9, 38), cs(tSom + .15, .04, 1.50, 1.6, 1.42, 2, -15, 36), cs(tEst + .15, -.34, 1.26, 1.6, 1.50, 3, -5, 38), cs(tRog + .2, 0, 1.24, 1.6, 2.2, 3, 5, 38), cs(T4_G1, 0, 1.24, 1.6, 1.95, 3, 10, 38)]
VENTANAS["T4_salen"] = [[tCob - .1, tSig + .75, "p4_1"]]                                # clip real: la pelea con los campeones
toma("T4_salen", T4_G0, T4_G1, capas_T4, K_4, hud=[dict(tipo="zona", t=T4_G0 + .5, nombre="Fondo de Raíz Profunda"), dict(tipo="marcador", ancla="rogier", t0=tRog + .25, t1=T4_G1 - .3, titulo="Rogier", sub="hechicero", lado="der", largo=46)], anclas=anclas(rogier=[S(.32, 0)[0], S(0, 1.6)[1], 1.35]), estrella=["«mira bien al SEGUNDO» → las runas que cobraste vuelven atrás y rehacen a uno solo: Rogier → principio 2"], eventos=MARCAS(principe=tTro, uno=tU1, otro=tO2, tres=tT3, runas=tMat, vuelve=tSe, sombrero=tSom, estoque=tEst, rogier=tRog), **ex_4)

# ------------------------------------------------------------------------------------------------ T5 · el hilo de Rogier (p4_3) · mapa con Velo Tormentoso LEVANTADO
# DIRECCIÓN: la cámara cae a ras sobre el papel y «CASTILLO» las torres brotan de su dibujo · «LLAMAR» la señal de invocación azul se abre en el puente y sube Rogier · «MARGIT» destello en la puerta del puente ·
#  «DESPUÉS» se apaga la señal y del sitio donde estaba sale un hilo de luz · «MESA REDONDA» el hilo se dispara fuera del mapa, hacia arriba: la cámara lo sigue a lo negro.
T5_G0, T5_G1 = F("p4_3") - .2, E("p4_3") + .2
tCas, tVelo, tLla, tMar, tDes, tMsa, tPier = W("p4_3", "castillo"), W("p4_3", "velo"), W("p4_3", "llamar"), W("p4_3", "margit"), W("p4_3", "despues"), W("p4_3", "mesa"), W("p4_3", "piernas")
PTE = [.3560, .7240]                                                                 # el puente de Velo Tormentoso (losa blanca del dibujo, _medir/velo_check.jpg)
pro_5, ex_5 = LUZ([(tCas - .2, tDes)], g0=T5_G0, g1=T5_G1, color="#8f8f8a", exposicion=.92)
HI5 = [[PTE[0], PTE[1], .08], [.352, .715, 3.0], [.362, .70, 7], [.385, .67, 13], [.41, .63, 22]]
capas_T5 = [
    MAPA(), dict(tipo="velo_fi", brota=[[tCas - .15, 0], [tCas + .45, .72], [tVelo + .5, 1.06], [tVelo + .8, 1]]),
    polvo(tCas - .1, 1.2, poligono=[[.306, .700], [.317, .692], [.327, .706], [.333, .73], [.338, .735], [.334, .745], [.326, .749], [.314, .734], [.312, .715]], n=60, trozos=0, tam=.5, vel=.5, sube=.4, color="#b8a37a", semilla=5),
    dict(tipo="senal_fi", u=PTE[0], v=PTE[1], dy=.05, radio=.21, color="#8fbcff", avance=[[tLla - .5, 0], [tLla + .2, 1]], brillo=[[tLla - .12, 1], [tLla + .12, 3.2], [tLla + .7, 1], [tDes - .2, 1], [tDes + .4, 0]], t0=tLla - .5), nova(tLla - .02, PTE, radio=.62, color="#8fbcff", intensidad=15),
    dict(tipo="figura_fi", imagen=FO + "rogier_pie2.png", vuelve="es él", u=PTE[0], v=PTE[1], dy=.02, alto=.95, luzPropia=.62, orilla=.30, pisa=[[.29, .05, .05], [.66, .012, .05]], entra=.8, entrada="sube", mancha=0, t0=tLla - .1, t1=tDes + .1, aura=dict(color="#6fa6ff", op=[[tLla, .16], [tLla + 1.4, .10]])),
    dict(tipo="hilo_fi", vuelve="es el mismo hilo que cruza de una toma a otra", rutaUV=HI5, grueso=.022, avance=[[tDes, 0], [tMsa - .2, .22], [tMsa + .9, 1]], brillo=[[tDes, 0], [tDes + .3, 1]], t0=tDes), pro_5]
K_5 = [cam(T5_G0, .335, .735, 30, 58, -8, fov=38), cam(tCas, .326, .728, 11.5, 40, -18, y=.5, fov=40), cam(tVelo + .8, .3245, .722, 8.6, 32, -32, y=1.0, fov=42), cam(tLla + .3, .3535, .7240, 4.4, 42, -8, y=.40, fov=40), cam(tMar + .2, .3565, .7232, 3.3, 37, 6, y=.46, fov=40),
       cam(tDes + .4, .3550, .7205, 5.2, 30, 24, y=1.2, fov=42), cam(tMsa + .4, .362, .708, 10, 42, 24, y=4.5, fov=46), cam(tMsa + 1.4, .380, .685, 14, 50, 16, y=9, fov=46), cam(T5_G1, .39, .67, 15, 54, 12, y=11, fov=46)]
VENTANAS["T5_velo"] = [[279.12, T5_G1, "p4_3"]]                    # clip real: la pelea con Margit y Rogier en el balcón (decisión de Tlacuache, revisión 2)
toma("T5_velo", T5_G0, T5_G1, capas_T5, K_5, hud=[dict(tipo="marcador", ancla="velo", t0=tVelo, t1=tLla - .4, titulo="Castillo de Velo Tormentoso", lado="der", largo=150)], anclas=anclas(velo=[.3185, .7020, .62]), estrella=["«Castillo de Velo Tormentoso» → el castillo brota torre a torre de su propio dibujo y en el puente se abre la señal de invocación → principio 2"], eventos=MARCAS(brota=tCas, llama=tLla, margit=tMar, hilo=tDes, sube=tMsa), **ex_5)

# ------------------------------------------------------------------------------------------------ T5b · «también pasó por ese cuarto» (p4_4) · escenario A como MAQUETA abierta
# DIRECCIÓN: la casa sin techo, desde arriba, en lo negro: el hilo baja a la gracia · «CUARTO» corre por el pasillo hasta la cama · «PUÑALES NEGROS» las velas de la casa se apagan en ola: noche ·
#  «se la CONTABA él» la cámara baja a ella, que escucha · «LLORABA» el hilo gotea sobre la sábana.
T5B_G0, T5B_G1 = F("p4_4") - .2, E("p4_4") + .5
tCua, tSab, tNoc, tCon, tCma, tLlo = W("p4_4", "cuarto"), W("p4_4", "sabe"), W("p4_4", "noche"), W("p4_4", "contaba"), W("p4_4", "cama"), W("p4_4", "lloraba")
pro_5b, ex_5b = INTERIOR(T5B_G0, T5B_G1, fondo="#050608", niebla="#1c222c", dens=.005)
FI5 = (AB[0] + .35, AB[1])
H5B = [[0, .86, 0], [.05, 1.75, .02], [.8, 1.95, .15], [2.2, 1.35, .25], [5.4, 1.45, 0], [7.6, 1.5, -.15], [8.8, 1.62, -.85], [10.2, 1.52, -.98], [10.72, 1.26, -.40], [10.70, .96, .28], [10.70, .76, .64], [10.765, .655, .87]]      # llega a su mano, no al pecho
capas_T5b = [
    dict(MESA, techo=0, apaga=dict(x=0, z=0, r=[[tNoc - .1, 0], [tNoc + 1.4, 9.4]]), fuego=[[tNoc, 1], [tNoc + 1.2, .6]], gracia=[[T5B_G0, .5], [T5B_G0 + .7, 1.2], [tNoc + .8, .5]]),
    dict(tipo="figura_fi", imagen=FO + "fia_sentada.png", vuelve="es ella", u=S(*FI5)[0], v=S(*FI5)[1], dy=0, alto=1.34, luzPropia=.50, t0=T5B_G0 - 1, entrada="nada", mancha=.7, yaw=[272, 24], asiento=[.10, .24, .62, .50]),
    dict(tipo="bruma_fi", t0=T5B_G0 - 1),
    dict(tipo="hilo_fi", vuelve="es el mismo hilo que cruza de una toma a otra", **LADO, ruta=H5B, grueso=.0085, avance=[[T5B_G0 + .1, 0], [T5B_G0 + .9, .16], [tCua + .5, .46], [tSab + .4, .62], [tCon - .3, .84], [tCon + .7, 1]], brillo=[[T5B_G0 + .05, 0], [T5B_G0 + .3, 1], [tNoc + .5, .9], [tNoc + 1.1, 0]], color="#8fb6ff", nGotas=2, t0=T5B_G0 - 1, t1=tNoc + 1.2),
    dict(tipo="hilo_fi", vuelve="el mismo hilo, que adelgaza al acercarse la cámara", **LADO, ruta=H5B, grueso=.0042, avance=[[tCua + .5, .46], [tSab + .4, .62], [tCon - .3, .84], [tCon + .7, 1]], brillo=[[tNoc + .5, 0], [tNoc + 1.1, .85], [tCon - .5, .8], [tCon + .1, 0]], color="#8fb6ff", nGotas=2, t0=tNoc + .4, t1=tCon + .2),
    dict(tipo="hilo_fi", vuelve="el mismo hilo visto de cerca: fino, y gotea", **LADO, ruta=H5B, grueso=.0024, avance=[[tCon - .3, .84], [tCon + .7, 1]], gota=3.3, larga=5.5, cae=2.2, gotaDesde=.88, tGota=tLlo, gotas=[[tCma, 0], [tLlo - .5, .5], [tLlo - .1, 1.5]], brillo=[[tCon - .5, 0], [tCon + .1, .9], [tLlo, 1]], color="#8fb6ff", nGotas=7, t0=tCon - .6), pro_5b]
K_5b = [cs(T5B_G0, 1.0, 1.6, 0, 15, 58, 322, 44), cs(tCua - .3, 4.2, .8, .2, 13.5, 60, 326, 44), cs(tSab, 8.4, .7, .2, 10.5, 64, 312, 42), cs(tNoc + 1.2, 9.6, .6, .3, 7.0, 58, 296, 42), cs(tCon + .2, 10.4, .72, .72, 3.35, 53, 280, 46), cs(tCma + .3, 10.70, .84, .98, 1.32, 14, 262, 54),
        cs(tLlo + .3, 10.71, .84, .98, 1.24, 12, 259, 54), cs(T5B_G1, 10.71, .84, .97, 1.16, 11, 257, 54)]
toma("T5b_hilo", T5B_G0, T5B_G1, capas_T5b, K_5b, estrella=["«te dice que LLORABA» → el hilo de su voz llega a la cama y empieza a gotear → principio 3"], eventos=MARCAS(corre=T5B_G0 + .6, llega=tCua, noche=tNoc, baja=tCon, gotas=tLlo), **ex_5b)

# ------------------------------------------------------------------------------------------------ T6 · el padre (p4b_1, p4b_2, p4b_3) · escenario C
# DIRECCIÓN: Lionel, enorme, en la puerta abierta de la iglesia, y ella pequeña a su lado · «PADRE» él es quien le tapa el sol · «lo MATASTE» la luz lo quema, desaparece y el sol entra de golpe hasta la cama ·
#  «su CUERPO de verdad» la cámara sigue la luz: hay alguien bajo la manta · (clip real de la cama en «Seco. Acostado») · «VESTIDO» aparece tendido al lado · «ABRAZAR a los muertos» recorre la tela ·
#  «no explica» se abre a la sala entera · «la CAMA, el PADRE y el VESTIDO» la luz barre las tres cosas y se va.
T6_G0, T6_G1 = F("p4b_1") - .2, E("p4b_3") + .4
tExp, tEno, tPad, tMts, tRun = W("p4b_1", "expulsada"), W("p4b_1", "enorme"), W("p4b_1", "padre"), W("p4b_1", "mataste"), W("p4b_1", "runas")
tCue, tLey, tSec, tAco, tArm = W("p4b_2", "cuerpo"), W("p4b_2", "leyndell"), W("p4b_2", "seco"), W("p4b_2", "acostado"), W("p4b_2", "armadura")
tVes, tUni, tAbz, tExl, tDej, tCam2, tPa2, tVe2, tCta = W("p4b_3", "vestido"), W("p4b_3", "uniforme"), W("p4b_3", "abrazar"), W("p4b_3", "explica"), W("p4b_3", "deja"), W("p4b_3", "cama", 1), W("p4b_3", "padre"), W("p4b_3", "vestido", 2), W("p4b_3", "cuenta")
pro_6, ex_6 = INTERIOR(T6_G0, T6_G1, fondo="#100d08", niebla="#6b5a3a", dens=.030)
pro_6["niebla"].update(rayos=.5)
LIO = (-.25, 3.7)
capas_T6 = [
    dict(tipo="iglesia_fi", u=.5, v=.5, dy=0, sol=[[T6_G0, .75], [tPad - .12, .75], [tPad + .22, 1.45], [tPad + 1.3, .85], [tMts, .55], [tMts + .7, 1.35], [tCta, 1.1], [T6_G1, .25]], velas=[[T6_G0, .7], [tCue, 1]], cuerpo=1, vestido=[[tVes - .15, 0], [tVes + .25, 1]],
         sesgo=[[T6_G0, 0], [tVes + .5, 0], [tUni - .9, -.42], [tUni + 1.3, .38], [tAbz + .6, 0], [tDej, 0], [tCam2, .5], [tPa2 + .1, .12], [tVe2 + .1, -.45], [T6_G1, -1]]),
    dict(tipo="figura_fi", imagen=FO + "lionel_pie2.png", u=S(LIO[0], 0)[0], v=S(0, LIO[1])[1], dy=-.02, alto=2.15, luzPropia=[[T6_G0, .30], [tPad - .12, .32], [tPad + .25, .56], [tPad + 1.3, .42], [tMts, .42], [tMts + .5, 2.2]], op=[[tMts + .1, 1], [tMts + .7, 0]], t0=T6_G0 - 1, t1=tMts + .7, entrada="nada", mancha=0, pisa=[[.31, .062, .075], [.65, .008, .075]], sombraPie=True),
    dict(tipo="figura_fi", imagen=FO + "fia_pie.png", vuelve="es ella", u=S(.95, 0)[0], v=S(0, 3.45)[1], dy=0, alto=1.52, luzPropia=.34, t0=T6_G0 - 1, t1=tMts + .8, entrada="nada", mancha=0, pisa=[[.25, .020, .07], [.5, .018, .08], [.75, .012, .07]], sombraPie=True),
    pro_6]
K_6 = [cs(T6_G0, .5, 1.05, 3.4, 3.7, 3, 192, 46), cs(tEno, .25, 1.15, 3.6, 3.3, 0, 178, 46), cs(tPad + .2, 0, 1.45, 3.7, 2.5, -4, 166, 44), cs(tMts, .1, 1.2, 3.5, 3.2, 4, 160, 46), cs(tRun + .4, .9, .9, 1.4, 3.1, 14, 196, 54), cs(tCue + .5, 1.6, .8, -.7, 3.3, 20, 322, 46), cs(tSec - .1, 1.7, .75, -.9, 2.6, 20, 306, 44),
       cs(tArm + .4, 1.75, .75, -.8, 2.8, 26, 334, 44), cs(tVes + .2, 1.75, .72, -.6, 2.1, 32, 352, 42), cs(tVes + 2.4, 1.84, .72, -.52, 1.86, 31, 360, 42), cs(tUni + .4, 1.86, .72, -.50, 1.80, 28, 372, 42), cs(tAbz + .4, 1.98, .72, -.5, 1.66, 24, 388, 42), cs(tExl, .9, 1.2, -.6, 5.6, 17, 344, 52), cs(tCam2 + .1, 1.0, 1.0, -.7, 4.6, 19, 332, 50), cs(tPa2 + .2, 1.6, .85, -.95, 2.8, 22, 324, 44), cs(tVe2 + .2, 1.75, .72, -.5, 2.0, 28, 352, 42), cs(T6_G1, 1.6, .85, -.6, 3.0, 22, 344, 46)]
VENTANAS["T6_padre"] = [[tSec - .1, tArm + .3, "p4b_2"]]
toma("T6_padre", T6_G0, T6_G1, capas_T6, K_6, hud=[dict(tipo="marcador", ancla="lionel", t0=tEno + .1, t1=tMts - .2, titulo="Lionel, el Corazón de León", lado="arriba", fijo=True, largo=30), dict(tipo="zona", t=tLey - .1, nombre="Iglesia inferior de la capital"), dict(tipo="botin", t0=tVes + .7, t1=tAbz - .3, texto="Vestido de la Consorte de los Finados", ruta="atlas/fotos/vestido.png", xy=(960, 900), anc="cm")], anclas=anclas(lionel=[S(LIO[0], 0)[0], S(0, LIO[1])[1], 2.12]), estrella=["«sería su PADRE… lo MATASTE» → Lionel tapa el sol de la puerta; al deshacerse, la luz cae en la cama donde está su cadáver → principio 2"], eventos=MARCAS(padre=tPad, mata=tMts, cama=tCue, vestido=tVes, tela=tAbz, sala=tExl, luz1=tCam2, luz2=tPa2, luz3=tVe2), **ex_6)

# ------------------------------------------------------------------------------------------------ T7 · la daga (p3_1, p3_2, p3_3) · escenario A, la cámara va PEGADA a la daga
# DIRECCIÓN: sale de la mano de ella hacia ti · «REGALÓ» primer giro · «DEVUELVAS» la daga vuela por el pasillo con la cámara encima · «ORO» destello, «PLATA» destello, «TAJO negro» primer plano parado ·
#  «un SOLO hombre» foco pasa de la hoja al fondo: D, vestido igual · «la RECONOCE» la daga va a su mano · «DEVOLVERLA» se apaga con ella y queda él solo, de cara a la mesa.
T7_G0, T7_G1 = F("p3_1") - .2, E("p3_3") + .3
tDg, tRg, tApr, tDv = W("p3_1", "daga"), W("p3_1", "regalo"), W("p3_1", "aprecio"), W("p3_1", "devuelvas")
tMir, tOro, tPla, tTaj, tSol2 = W("p3_2", "mirarla"), W("p3_2", "oro"), W("p3_2", "plata"), W("p3_2", "tajo"), W("p3_2", "solo")
tD, tRec, tCsg, tDev, tFel = W("p3_3", "d"), W("p3_3", "reconoce"), W("p3_3", "conseguiste"), W("p3_3", "devolverla"), W("p3_3", "felicita")
pro_7, ex_7 = INTERIOR(T7_G0, T7_G1, apertura=1.4)
RD = [[10.556, .622, .880], [9.98, 1.06, .30], [9.2, 1.22, .05], [7.4, 1.25, 0], [5.4, 1.25, 0], [3.2, 1.28, .2], [2.15, 1.30, .35], [.7, 1.32, 1.9], [-.43, 1.33, 2.04], [-.60, 1.30, 2.28]]
PD = (-1.4, 2.35)
_L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.array(RD), axis=0), axis=1))]); fr = lambda i: round(float(_L[i] / _L[-1]), 3)  # noqa: E731
DM = dict(tipo="figura_fi", alto=1.34, entrada="nada", mancha=0, t0=T7_G0 - 1, op=[[tDg - .15, 1], [tDg - .149, 0]])      # la mano por delante de la daga y su sombra en la falda
capas_T7 = [
    dict(DM, imagen=FO + "fia_sombra_daga.png", vuelve="sombra de la daga", u=S(10.4474, 0)[0], v=S(0, .9446)[1], dy=0, suave=1, luzPropia=0),
    dict(DM, imagen=FO + "fia_dedos.png", vuelve="su mano", u=S(10.4355, 0)[0], v=S(0, .9193)[1], dy=.023, escala=.98, luzPropia=.42),
    dict(MESA, sinSilla=[0, 1, 2], velas=[[T7_G0, .8], [tMir, .8], [tOro, .55], [tSol2, 1]], fuego=1),
    dict(tipo="figura_fi", imagen=FO + "fia_sentada.png", vuelve="es ella", u=S(*AB)[0], v=S(*AB)[1], dy=0, alto=1.34, luzPropia=.42, t0=T7_G0 - 1, t1=tMir, entrada="nada", mancha=.7, asiento=[-.12, .24, .75, .45]),
    dict(tipo="figura_fi", imagen=FO + "d_entero.png", u=S(*PD)[0], v=S(*PD)[1], dy=0, alto=1.86, luzPropia=[[tMir, .30], [tSol2, .34], [tRec, .40]], pisa=[[.08, .114, .026], [.40, .090, .075], [.50, .10, .07], [.83, .010, .085]], balanceo=.35, t0=tDv, entrada="nada", mancha=0),
    dict(tipo="daga_fi", **LADO, ruta=RD, alto=.42, luz=.8, escala2=[[T7_G0, .5], [tDg - .3, .5], [tRg, 1], [tMir, 1], [tRec - 1, 1.1]], ancla="daga", flota=[[tDg - .3, 0], [tRg, 1]], halo=dict(color="#ffcf7a", op=[[tRec - 1.6, 0], [tRec - .9, .16]]), avance=[[T7_G0, 0], [tDg - .3, 0], [tRg, fr(1)], [tApr + .3, fr(1) + .01], [tDv + .2, fr(2)], [tMir - .2, fr(6)], [tSol2 + .1, fr(6) + .006], [tRec - 1.2, fr(8)], [tCsg + .3, 1], [tDev, 1]],
         giro=[[T7_G0, 205], [tDg - .3, 205], [tRg, 190], [tApr, 160], [tDv + .2, 95], [tMir, 60], [tOro, 40], [tPla + .3, -10], [tTaj, -28], [tSol2, 24], [tRec - 1, 38], [tCsg, 58], [tDev, 58]], ladeo=[[T7_G0, -70], [tDg - .3, -70], [tRg, -18], [tDv, -18], [tDv + .8, -80], [tMir, -12], [tTaj, 14], [tRec, -14], [tDev, -14]],
         barrido=[[tRg - .1, -.2], [tRg + .7, 1.2], [tRg + .71, -.2], [tOro - .1, -.2], [tOro + .5, 1.2], [tOro + .51, -.2], [tPla - .05, -.2], [tPla + .55, 1.2]], op=[[tCsg + .1, 1], [tCsg + .4, 0]], t0=T7_G0 - 1), pro_7]
K_7 = [cs(T7_G0, 10.38, .93, .76, 1.5, 8, 206, 40), cs(tDg - .3, 10.42, .87, .78, 1.32, 9, 203, 40), cs(tRg, 10.18, 1.08, .45, 1.2, 6, 190, 40), cs(tApr, 10.08, 1.08, .35, 1.05, 5, 176, 40), cs(tDv + .3, 9.1, 1.2, .05, 1.0, 9, 104, 44), cs(tMir - .2, 2.2, 1.29, .34, 1.0, 9, 74, 44), cs(tOro, 2.15, 1.30, .35, .98, 5, 48, 38), cs(tPla + .3, 2.13, 1.30, .37, .96, 3, 18, 38),
       cs(tTaj + .2, 2.12, 1.30, .37, .92, 2, 2, 38), cs(tSol2 + .1, 2.0, 1.28, .5, 1.15, 4, 58, 40), cs(tSol2 + 1.45, -.75, .98, 2.2, 3.0, 11, 62, 42), cs(tD + .1, -1.3, .92, 2.35, 3.1, 13, 54, 42), cs(tRec + .2, -1.3, .92, 2.38, 2.95, 12, 46, 42), cs(tDev, -1.33, .92, 2.38, 2.9, 13, 42, 42), cs(T7_G1, -1.35, .94, 2.38, 3.1, 15, 38, 42)]
VENTANAS["T7_daga"] = [[tCsg - .1, 505.44, "p3_3"]]                                 # clip real: D recibe la daga
toma("T7_daga", T7_G0, T7_G1, capas_T7, K_7, hud=[dict(tipo="marcador", ancla="d", t0=tD + .15, t1=tRec + .4, titulo="D, cazador de los muertos", lado="izq", largo=46), dict(tipo="marcador", ancla="daga", t0=tDg + .1, t1=tRg - .15, titulo="Daga desgastada", lado="der", largo=150)], anclas=anclas(d=[S(PD[0] - .25, 0)[0], S(0, PD[1])[1], 1.5]), estrella=["«basta con MIRARLA» → la cámara viaja pegada a la daga y no la suelta hasta la mano de quien viste igual → principio 3"], eventos=MARCAS(regalo=tRg, vuela=tDv, oro=tOro, plata=tPla, tajo=tTaj, d=tD, reconoce=tRec, entrega=tDev), **ex_7)

# ------------------------------------------------------------------------------------------------ T8 · la puerta (p3_4, p3_5) · escenario A. Entra por margen de cuota (Tlacuache, 28-dic); FI_T8=0 la quita
# DIRECCIÓN: el salón de noche, quieto · «más ALLÁ de la forja» la cámara deja la mesa · «puerta ABIERTA» las dos hojas ceden y sale una raya de luz fría por el suelo · «en el SUELO» D, tumbado como en el juego (recorte de la captura), con los pies tras la falda de ella ·
#  «de PIE» ella, tranquila; la cámara NO entra: se queda en el umbral.
if os.environ.get("FI_T8", "1") == "1":
    T8_G0, T8_G1 = 514.0, E("p3_5") + .4       # entra en «hay una puerta abierta»: antes va el clip real del pasillo (scene-060)
    tAll, tAbi, tNun, tSue, tPie, tFia = W("p3_4", "alla"), W("p3_4", "abierta"), W("p3_4", "cerrada"), W("p3_5", "suelo"), W("p3_5", "pie"), W("p3_5", "fia")
    pro_8, ex_8 = INTERIOR(T8_G0, T8_G1)
    capas_T8 = [dict(MESA, sinSilla=[3, 5], porton=[[T8_G0 - 1, .26], [T8_G0 + .1, .28], [tAbi + 1.3, .40], [tNun, .42], [tSue - .1, 1]], velas=[[T8_G0 - 1, .42]], fuego=.5, frio=.6),
                dict(tipo="yace_fi", imagen=FO + "d_yace.png", u=S(-8.30, 0)[0], v=S(0, -.24)[1], dy=0, alto=.88, ang=24, giro=90, luzPropia=.30, charco=True, finDer=.86, t0=T8_G0 - 1),
                dict(tipo="figura_fi", imagen=FO + "fia_pie.png", vuelve="es ella", u=S(-8.05, 0)[0], v=S(0, .86)[1], dy=0, alto=1.56, luzPropia=[[tSue, .16], [tPie - .1, .16], [tPie + .7, .42]], t0=T8_G0 - 1, entrada="nada", mancha=0, pisa=[[.25, .020, .07], [.5, .018, .08], [.75, .012, .07]]), pro_8]
    K_8 = [cs(T8_G0, -4.8, 1.15, 0, 3.7, 6, 111, 48), cs(tAbi, -5.3, 1.15, 0, 3.0, 5, 106, 48), cs(tNun, -5.7, 1.1, 0, 2.4, 6, 97, 48), cs(tSue + .1, -8.45, .56, .16, 3.15, 23, 91, 44), cs(tPie - 1.6, -8.45, .57, .18, 3.08, 22, 90, 44), cs(T8_G1, -8.2, .82, .40, 2.30, 13, 87, 39)]
    toma("T8_porton", T8_G0, T8_G1, capas_T8, K_8, estrella=["«una puerta ABIERTA» → las hojas ceden y la luz fría dibuja en el suelo el camino hasta D → principio 2"], eventos=MARCAS(abre=tAbi, suelo=tSue, fia=tPie), **ex_8)

# @@TOMAS@@

if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    _guarda(LISTA, "_lista.json")
    _guarda(HUD, "_hud.json")
    _guarda(VENTANAS, "_ventanas.json")
    EV = {"_tiempos": "global"}     # lo que mete el HUD = eventos 2D para el chequeo de huecos (chequeo.py, `_eventos2d.json`)
    for n, hs in HUD.items():
        EV[n] = sorted([[round(h.get("t0", h.get("t", 0)), 3),
                         f"{h['tipo']} {h.get('titulo') or h.get('texto') or h.get('nombre') or h.get('slug') or ''}"]
                        for h in hs if h["tipo"] in ("marcador", "pegatina", "aviso", "descripcion", "mensaje", "botin")])
    _guarda(EV, "_eventos2d.json")
    for n, (a, b) in LISTA.items():
        print(f"{n:24s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")

