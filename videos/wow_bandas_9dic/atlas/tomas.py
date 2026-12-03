# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D para «Las 3 BANDAS de WoW Forever» (2-dic-2026). Primera fusión kit Atlas 3D × secuencia YT.
Cada toma se escribe en SEGUNDOS GLOBALES del video, anclada a las PALABRAS de la voz (timeline.json): si cambia la voz,
se vuelve a correr y todo cae en su sitio. `toma()` lo pasa a tiempo local; el MP4 entra en efectos.py como FX tipo="video".
Mapas: ../mapas (teselas Wowhead Forever, `_mapas.py`; relieve `_relieve.py`); puntos: ../_pins.json (lienzo) → u,v con _rects.json.
  python atlas/tomas.py                → atlas/tomas/*.json + atlas/tomas/_lista.json (ventanas globales)
  python nucleo/atlas3d/render.py videos/wow_bandas_9dic/atlas/tomas/<n>.json videos/wow_bandas_9dic/atlas/render/<n>.mp4
Tomas (11): K1 kalimdor (3 puertas) · K2 corte_tumulo (prisión abajo) · K2b corte_cima (la cima encima) · K3 hyjal (vuelos y
subida a pie) · K4 marjal (la guarida) · K5 alianza_este (cadena por los Reinos del Este) · K6a rn_windsor · K6b rn_drakkisath ·
K6c rn_horda (corte de Roca Negra con 3 pisos) · K7 cruce (Ventormenta → Cuna del Invierno) · K8 horda_mundo (Orgrimmar →
Desolace → Peste → Marjal) · K9 craneos (4 vuelos desde Brasaliza) · K10 corte_guarida (túnel, huevos y sala).
Sin modelo de Onyxia (no existe en wx/): ella sale en clips; aquí solo crías (Vuelo Negro) y Brasaliza = dragón negro.
"""
import json
import os
import re
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/wow_bandas_9dic"
WX = "/videos/_kit_atlas3d/wx"
NPC = WX + "/npc_ok/"
GRUNT, SOLOMON, BOLVAR = NPC + "grunt.glb", NPC + "solomon.glb", NPC + "bolvar.glb"
CRIA = WX + "/creature/dragonwhelp/dragonwhelpskinblack.glb"
DRAGON = WX + "/creature/dragon/dragonskin1black.glb"
W_, H_ = 1920, 1080

TL = json.load(open(os.path.join(V, "timeline.json"), encoding="utf-8"))
FR = {f["key"]: f for e in TL["escenas"] for f in e["frases"]}
RECTS = json.load(open(os.path.join(V, "mapas", "_rects.json"), encoding="utf-8"))
PINS = {k: v for k, v in json.load(open(os.path.join(V, "_pins.json"), encoding="utf-8")).items() if not k.startswith("_")}
# puntos que no están en _pins.json (lienzo del mapa mundial de Wowhead; zona x,y → rect de la zona del world-map)
PINS.update({
    "cuna": [20437, 10691, "Cuna del Invierno (rótulo de ZONA, no una puerta exacta)"],
    "vigias": [20287, 10028, "Campamento de los Vigías, Cuna del Invierno 52.8, 40.4"],
    "thaurissan": [39460, 21528, "Ruinas de Thaurissan, Estepas Ardientes 65.0, 23.6 (John Andrajoso)"],
    "chronalis": [20873, 24258, "Chronalis, Tanaris 64.6, 50.6"],
    "somnus": [41161, 24526, "Pantano de las Penas (ZONA; Somnus patrulla el sureste)"],
    "axtroz": [41005, 18197, "Grim Batol, Humedales (ZONA, este)"],
})


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def F(k):
    return FR[k]["t0"]


def E(k):
    return FR[k]["t1"]


def W(k, pal, n=0):
    """inicio de la n-ésima palabra de la frase k que empieza por `pal` (sin acentos)."""
    p = _n(pal)
    hits = [w["s"] for w in FR[k]["words"] if _n(w["w"]).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"{k}: no está «{pal}» ({FR[k]['texto'][:60]}…)")
    return hits[n]


def UV(mapa, pin):
    (x0, y0), (x1, y1) = RECTS[mapa]["rect"]
    x, y = PINS[pin][:2]
    return [round((x - x0) / (x1 - x0), 4), round((y - y0) / (y1 - y0), 4)]


# revisión 2-dic: las alturas salen del color del arte → grumos/burbujas (K1) y ciudades «derretidas» (Ventormenta en K5).
# `suavizar` (kit) las desenfoca, `aplanar` deja una explanada bajo cada ciudad/asentamiento que se nombra y `orla` sigue el
# mapa más allá de su borde (en espejo y en penumbra) para que la cámara nunca vea el vacío café.
SUAV = dict(norte_kalimdor=6, hyjal_3d=5, marjal_3d=4, reinos_sur=3, mundo_ruta=3)
EXPLANADAS = {}          # mapa → [[u, v, radio]] (se llena abajo con los puntos de cada toma)


def MAPA(nombre, **kw):
    c = dict(tipo="mapa", textura=f"{R}/mapas/{nombre}.jpg", altura=f"{R}/mapas/{nombre}_alt.png", segs=420,
             suavizar=SUAV.get(nombre, 3), orla=.35, falda="#0d0b08")
    if EXPLANADAS.get(nombre):
        c["aplanar"] = EXPLANADAS[nombre]
    c.update(kw)
    return c


def explanada(mapa, *pts, r=2.5):
    EXPLANADAS.setdefault(mapa, []).extend([[p[0], p[1], r] for p in pts])


# ----------------------------------------------------------------------- REGLA DEL USUARIO (2-dic-2026)
# Vista general = el MAPA DE PAPEL ORIGINAL del continente (pergamino amarillo del juego, atlas/papel/papel.py) y PLANO;
# solo la(s) zona(s) de la que habla la voz sube(n) en LOSA con su mapa de zona original (las teselas de Wowhead de
# ../mapas/<rect>.jpg en las mismas u,v) y canto oscuro, como la toma A de videos/_kit_atlas3d/. Al pasar a otra, la
# anterior se hunde; nunca más de 3 arriba. Lo que está encima (banderas, modelos, rutas, flechas) sube con la losa.
ZONAS_LZ = json.load(open(os.path.join(AQUI, "papel", "zonas.json"), encoding="utf-8"))


def PAPEL(nombre, **kw):
    c = dict(tipo="mapa", textura=f"{R}/atlas/papel/{nombre}_base.jpg", segs=64, relieve=0, orla=.35, falda="#0d0b08",
             gris=.28)
    c.update(kw)
    return c


def POLZ(mapa, zona):
    (x0, y0), (x1, y1) = RECTS[mapa]["rect"]
    return [[round((x - x0) / (x1 - x0), 4), round((y - y0) / (y1 - y0), 4)] for x, y in ZONAS_LZ[zona]["lienzo"]]


def _dentro(pol, u, v):
    d = False
    for i in range(len(pol)):
        (ua, va), (ub, vb) = pol[i], pol[i - 1]
        if (va > v) != (vb > v) and u < (ub - ua) * (v - va) / (vb - va) + ua:
            d = not d
    return d


def adentro(mapa, zona, p, paso=.15):
    """si el pin cae en la frontera (o sobre las letras del continente), lo acerca al centro de la zona hasta que cae dentro."""
    pol = POLZ(mapa, zona)
    cu, cv = sum(a for a, _ in pol) / len(pol), sum(b for _, b in pol) / len(pol)
    q = list(p)
    for i in range(8):
        if _dentro(pol, *q):
            return [round(q[0], 4), round(q[1], 4)]
        q = [q[0] + (cu - q[0]) * paso, q[1] + (cv - q[1]) * paso]
    return q


def ZONA(mapa, zona, tramos, elev=2.0, grosor=1.2, ancla=None, puntos=()):
    """losa de la zona: sube en cada (t_sube, t_baja) — t_baja None = hasta el final — y se hunde al bajar.
    `puntos` = u,v que deben quedar dentro (aviso si no: la bandera no subiría con la losa)."""
    pol = POLZ(mapa, zona)
    for p in puntos:
        if not _dentro(pol, *p):
            print(f"  AVISO: {p} no cae dentro de la losa {zona} ({mapa})")
    E_, S_, O_ = [], [], []
    for a, b in tramos:
        E_ += [[a, 0], [a + .8, elev]]; S_ += [[a - .1, 0], [a + .35, 1]]; O_ += [[a - .1, 0], [a, 1]]
        if b is not None:
            E_ += [[b, elev], [b + .7, 0]]; S_ += [[b + .5, 1], [b + 1.1, 0]]; O_ += [[b + 1.0, 1], [b + 1.2, 0]]
    c = dict(tipo="losa", poligono=pol, textura=f"{R}/mapas/{mapa}.jpg", tinteK=.03, grosor=grosor, elev=E_, sale=S_, op=O_)
    if ancla:
        c["ancla"] = ancla
    out = [c]
    for a, _ in tramos:
        out.append(polvo(a, .9, poligono=pol, n=60, trozos=20, tam=2.0 * grosor, vel=1.8 * grosor, sube=1.5 * grosor,
                         semilla=int(a * 7) % 97))
    return out


LISTA = {}


def toma(nombre, g0, g1, capas, camara, **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = dict(c)
        for k in ("t0", "t1", "t"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "zoom", "oscuro"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        if c.get("camina"):
            c["camina"] = [[round(a - g0, 3), u, v] for a, u, v in c["camina"]]
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        return c
    if isinstance(EX.get("noche"), list):
        EX["noche"] = [[round(a - g0, 3), b] for a, b in EX["noche"]]
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=t0, dur=dur, **kw)


def bandera(t0, uv, color, emblema="ojo", alto=4.5, giro=20, ancla=None):
    c = dict(tipo="bandera", u=uv[0], v=uv[1], alto=alto, t0=t0, color=color, emblema=emblema, giro=giro,
             dy=[[t0, -alto - .2], [t0 + .7, 0]])
    if ancla:
        c["ancla"] = ancla
    return [c, polvo(t0, .5, u=uv[0], v=uv[1], radio=.006 * alto / 2.6, n=22, trozos=0, tam=.8 * alto / 2.6, vel=.6, sube=.6,
                     semilla=int(t0 * 10) % 97)]


def flecha(de, a, t0, color, dur=1.3, ancho=1.2, arco=3.0, curva=0.0, **kw):
    return dict(tipo="flecha", de=de, a=a, t0=t0, dur=dur, color=color, ancho=ancho, arco=arco, curva=curva, **kw)


def crias(t0, uv, n=3, alto=2.2, dy=5, semilla=0):
    out = []
    for i in range(n):
        out.append(dict(tipo="modelo", gltf=CRIA, u=uv[0] + (i - (n - 1) / 2) * .02, v=uv[1] + ((i % 2) - .5) * .02, dy=dy + i * .6,
                        alto=alto, anim="Fly", giro=(semilla * 40 + i * 70) % 360, t0=t0 + i * .25, entra="escala",
                        vuela=[.6, 1.8], fase=i * 1.3 + semilla, mancha=False))
    return out


AZUL, ROJO, VERDE, ORO, MORADO, BRONCE = "#2f5fd0", "#c62a1e", "#2fae4a", "#d8a23f", "#8a4cff", "#b07a2a"

# ======================================================================= K1 · norte de Kalimdor: las 3 puertas del Túmulo
NK = "norte_kalimdor"
P_HY, P_CU, P_FA = UV(NK, "entrada_bandas_hyjal"), UV(NK, "cuna"), UV(NK, "bastion_faucenegra")
g0, g1 = F("t_donde_1") - .2, E("t_donde_5") + .4
tH, tC, tF = W("t_donde_2", "Monte"), W("t_donde_2", "Cuna"), W("t_donde_3", "Faucenegra")
tT = W("t_donde_5", "tres")
tM1 = W("t_donde_1", "Monte")
# papel de Kalimdor; suben solo las zonas que nombra la voz: Hyjal (todo el rato), Cuna (hasta Faucenegra; vuelve en «tres»)
# y Azshara (desde Faucenegra) → nunca más de 3
capas = [PAPEL(NK)]
capas += ZONA(NK, "hyjal", [(tM1, None)], elev=2.4, grosor=1.4, puntos=[P_HY])
capas += ZONA(NK, "cuna_invierno", [(tC - .3, tF - .6), (tT - .2, None)], elev=2.4, grosor=1.4, puntos=[P_CU])
capas += ZONA(NK, "azshara", [(tF - .3, None)], elev=2.4, grosor=1.4, puntos=[P_FA])
capas += bandera(tH, P_HY, VERDE, "montana", alto=6, ancla="hyjal") + bandera(tC, P_CU, AZUL, "ojo", alto=6, ancla="cuna")
capas += bandera(tF, P_FA, BRONCE, "montana", alto=6, ancla="faucenegra")
capas += [dict(tipo="ruta", ruta=[P_CU, P_HY], t0=tT, dur=1.0, color="#9fd0ff", borde="#10243a", ancho=.22, guion=.5, hueco=.35, dy=.6),
          dict(tipo="ruta", ruta=[P_FA, [(P_FA[0] + P_HY[0]) / 2, P_FA[1] - .03], P_HY], t0=tT + .3, dur=1.2, color="#ffd08a",
               borde="#3a2410", ancho=.22, guion=.5, hueco=.35, dy=.6),
          polvo(tT + 1.4, .8, u=P_HY[0], v=P_HY[1], radio=.012, n=40, trozos=8, tam=1.2, vel=.9, sube=1.0, semilla=9)]
cam = [dict(t=g0, u=.5, v=.5, dist=80, incl=88, giro=0, fov=35),
       dict(t=g0 + 2.6, u=.42, v=.55, dist=72, incl=60, giro=-8),
       dict(t=tH - .3, u=P_HY[0], v=P_HY[1], dist=34, incl=48, giro=-16),
       dict(t=tC - .2, u=(P_HY[0] + P_CU[0]) / 2, v=(P_HY[1] + P_CU[1]) / 2, dist=46, incl=52, giro=-6),
       dict(t=tF - .3, u=(P_CU[0] + P_FA[0]) / 2, v=(P_CU[1] + P_FA[1]) / 2, dist=50, incl=50, giro=6),
       dict(t=W("t_donde_4", "ocupa"), u=P_FA[0], v=P_FA[1], dist=24, incl=40, giro=18),
       dict(t=tT - .4, u=.5, v=.55, dist=64, incl=56, giro=4),
       dict(t=g1, u=P_HY[0], v=P_HY[1], dist=36, incl=46, giro=-10)]
toma("K1_kalimdor", g0, g1, capas, cam, sol=[-40, 80, 30],
     anclas=dict(hyjal=[*P_HY, 6.8], cuna=[*P_CU, 6.8], faucenegra=[*P_FA, 6.8]))

# ======================================================================= K2 · corte del Monte Hyjal: la cima arriba, la prisión abajo
HYJ = [[-90, -24], [90, -24], [90, 0], [70, 6], [52, 14], [38, 24], [26, 36], [14, 46], [4, 50], [-6, 48], [-18, 40], [-32, 28],
       [-48, 16], [-66, 7], [-90, 0]]
GALERIA = [[-52, -14], [40, -14], [46, -10], [44, -4], [20, -3], [-20, -3.5], [-48, -6], [-56, -10]]
# revisión 2-dic: ningún hueco toca a otro ni al contorno (si se tocan, la triangulación tapa media galería)
CELDA = [[-10, -22.5], [6, -22.5], [9, -19.5], [6, -16.5], [-8, -16.5], [-12, -19.5]]
CELDAS = [[[-44, -22], [-34, -22], [-34, -16.5], [-44, -16.5]], [[22, -22], [32, -22], [32, -16.5], [22, -16.5]]]
CIMA = [[-6, 39.5], [8, 39.5], [10, 43.5], [2, 46.3], [-5, 44.3]]


def corte_hyjal(t_luz_abajo, t_luz_arriba):
    c = [dict(tipo="corte", montana=HYJ, camaras=[GALERIA, CELDA] + CELDAS + [CIMA], profundo=16, cara="#5f6b4e",
              interior="#2c2a22", faroles=[[-40, -10], [-20, -9], [0, -9], [20, -9], [36, -9]],
              vigas=[[-30, -14, 9], [-6, -14, 10], [16, -14, 10]]),
         dict(tipo="luz", color="#3cff7a", xyz=[-2, -19.5, -4], dist=40, intensidad=[[t_luz_abajo, 0], [t_luz_abajo + 1.2, 140]],
              halo="rgba(80,255,140,1)", haloTam=18, haloMax=120),
         dict(tipo="luz", color="#ffd27a", xyz=[2, 43, 2], dist=60, intensidad=[[t_luz_arriba, 0], [t_luz_arriba + 1.0, 160]],
              halo="rgba(255,220,140,1)", haloTam=26, haloMax=140),
         dict(tipo="luz", color="#ffb060", xyz=[-10, -8, 2], dist=60, intensidad=90)]
    return c


ANC_CORTE = dict(celda=[-2, -15, -6], galeria=[-30, -2, -6], cima=[2, 52, 0])
g0, g1 = F("t_lore_0") - .2, E("t_lore_1") + .3
t_il = W("t_lore_0", "encerrado")
cam = [dict(t=g0, u=.5, v=.5, y=18, dist=150, incl=4, giro=0),
       dict(t=t_il, u=.5, v=.5, y=-6, dist=80, incl=2, giro=-3),
       dict(t=W("t_lore_0", "diez"), u=.5, v=.5, y=-13, dist=46, incl=2, giro=2),
       dict(t=g1, u=.5, v=.5, y=-14, dist=38, incl=1, giro=5)]
toma("K2_corte_tumulo", g0, g1, corte_hyjal(t_il, 1e6), cam, fondo="#0c0f0a", sol=[30, 60, 90], luz=.9, noche=.25,
     anclasXYZ=ANC_CORTE)
g0, g1 = F("h_donde_1") - .2, E("h_donde_1") + .3
t_ar = W("h_donde_1", "cumbre")
cam = [dict(t=g0, u=.5, v=.5, y=-12, dist=46, incl=2, giro=-4),
       dict(t=W("h_donde_1", "Justo"), u=.5, v=.5, y=14, dist=120, incl=3, giro=0),
       dict(t=g1, u=.5, v=.5, y=30, dist=90, incl=4, giro=3)]
toma("K2b_corte_cima", g0, g1, corte_hyjal(g0 - 5, t_ar), cam, fondo="#0c0f0a", sol=[30, 60, 90], luz=.9, noche=.2,
     anclasXYZ=ANC_CORTE)

# ======================================================================= K3 · Monte Hyjal: vuelos y la subida a pie
HM = "hyjal_3d"
BL, FY, EN, CU = UV(HM, "bluebell"), UV(HM, "fayran"), UV(HM, "entrada_bandas_hyjal"), UV(HM, "cumbre_eternidad")
g0, g1 = F("h_donde_2") - .2, E("h_donde_3") + .4
tB, tFy, tPie = W("h_donde_2", "Bluebell"), W("h_donde_2", "Fayran"), W("h_donde_2", "pie")
explanada(HM, BL, FY, EN, CU, r=2.5)
capas = [MAPA(HM, relieve=[[g0, 2], [g0 + 1.6, 7]])]
capas += bandera(tB, BL, AZUL, "ojo", ancla="bluebell") + bandera(tFy, FY, AZUL, "ojo", ancla="fayran")
capas += [dict(tipo="ruta", ruta=[BL, [(BL[0] + EN[0]) / 2 - .02, (BL[1] + EN[1]) / 2], EN], t0=tPie, dur=2.0, color="#fff2c0",
               borde="#3a2a10", ancho=.2, guion=.45, hueco=.3, dy=.5)]
capas += bandera(tPie + 2.0, EN, VERDE, "montana", ancla="entrada")
capas += bandera(W("h_donde_3", "cumbre"), CU, ORO, "ojo", alto=5.5, ancla="cumbre")
cam = [dict(t=g0, u=.5, v=.55, dist=70, incl=62, giro=-6),
       dict(t=tB - .2, u=BL[0], v=BL[1], dist=30, incl=46, giro=-12),
       dict(t=tFy - .2, u=(BL[0] + FY[0]) / 2, v=(BL[1] + FY[1]) / 2, dist=46, incl=52, giro=0),
       dict(t=tPie + .4, u=(BL[0] + EN[0]) / 2, v=(BL[1] + EN[1]) / 2, dist=34, incl=46, giro=-18),
       dict(t=W("h_donde_3", "vuela"), u=EN[0], v=EN[1], dist=32, incl=50, giro=-6),
       dict(t=g1, u=CU[0], v=CU[1] + .04, dist=30, incl=50, giro=12)]         # antes incl 30-38: se veía el cielo y el borde
toma("K3_hyjal", g0, g1, capas, cam, sol=[-40, 80, 30],
     anclas=dict(bluebell=[*BL, 5.3], fayran=[*FY, 5.3], entrada=[*EN, 5.3], cumbre=[*CU, 6.3]))

# ======================================================================= K4 · Marjal Revolcafango: la guarida
MJ = "marjal_3d"
GU, TH = UV(MJ, "guarida_onyxia"), UV(MJ, "theramore")
g0, g1 = F("o_guarida_1") - .2, E("o_guarida_2") + .4
tTh, tCam = W("o_guarida_1", "Theramore"), W("o_guarida_2", "camada")
explanada(MJ, TH, r=3.5)
explanada(MJ, GU, r=3)
capas = [MAPA(MJ, relieve=[[g0, 1], [g0 + 1.8, 5]]),
         dict(tipo="region", poligono=[[GU[0] - .07, GU[1] - .06], [GU[0] + .07, GU[1] - .06], [GU[0] + .08, GU[1] + .05],
                                       [GU[0] - .06, GU[1] + .06]], color="#c3271c", borde="#ff8a5c",
              op=[[W("o_guarida_1", "Marjal"), 0], [W("o_guarida_1", "Marjal") + .8, 1]], opMax=.18, elev=.06, ancla="guarida")]
capas += bandera(tTh, TH, AZUL, "leon", ancla="theramore")
capas += crias(tCam - .3, GU, n=4, semilla=2)
cam = [dict(t=g0, u=.55, v=.45, dist=66, incl=62, giro=-6),
       dict(t=tTh, u=(GU[0] + TH[0]) / 2, v=(GU[1] + TH[1]) / 2, dist=48, incl=50, giro=-4),
       dict(t=tCam - .6, u=GU[0], v=GU[1] - .02, dist=28, incl=44, giro=-14),
       dict(t=g1, u=GU[0], v=GU[1] - .02, dist=24, incl=40, giro=14)]
toma("K4_marjal", g0, g1, capas, cam, sol=[-40, 70, 30], noche=.15,
     anclas=dict(guarida=[*GU, 3.0], theramore=[*TH, 5.3]))

# ======================================================================= K5 · la cadena de la Alianza por los Reinos del Este
RS = "reinos_sur"
VM, VL, SW, RT = UV(RS, "vigilia_morgan"), UV(RS, "villa_lago"), UV(RS, "bolvar"), UV(RS, "thaurissan")
SOL, BOLV = UV(RS, "solomon"), UV(RS, "bolvar")
g0, g1 = F("o_alianza1_0") - .2, E("o_alianza1b_3") + .4
t0v = W("o_alianza1_0", "Vigilia")
tLim = W("o_alianza1_1", "limpiar")
tSo, tBo = W("o_alianza1b_0", "Solomon"), W("o_alianza1b_0", "Bolvar")
tNo, tPre = W("o_alianza1b_1", "nadie"), W("o_alianza1b_2", "Prestor")
tMax = W("o_alianza1b_3", "Maxwell")
tEst = W("o_alianza1_0", "Estepas")
# papel de los Reinos del Este; suben: Estepas (Vigilia) → Crestagrana + Elwynn (la ida y vuelta Solomon ⇄ Bolvar) →
# Estepas otra vez con Maxwell y Thaurissan. Ventormenta ya no se «derrite»: la losa es plana
capas = [PAPEL(RS)]
capas += ZONA(RS, "estepas", [(tEst, tSo - 1.2), (tMax - .6, None)], puntos=[VM, RT])
capas += ZONA(RS, "crestagrana", [(tSo - .5, tMax - 1.0)], puntos=[VL, SOL])
capas += ZONA(RS, "elwynn", [(tBo - .9, tMax - .8)], puntos=[SW, BOLV])
capas += bandera(t0v, VM, AZUL, "leon", ancla="vigilia")
capas += crias(tLim, [VM[0] + .03, VM[1] - .05], n=4, alto=1.8, dy=3.5, semilla=1)
capas += [flecha(VM, VL, tSo - 1.0, AZUL, curva=.1),
          dict(tipo="modelo", gltf=SOLOMON, u=SOL[0], v=SOL[1], alto=1.6, anim="EmoteTalk", giro=-60, t0=tSo, entra="sube", ancla="solomon"),
          polvo(tSo, .5, u=SOL[0], v=SOL[1], radio=.006, n=18, trozos=0, tam=.7, vel=.6, sube=.5, semilla=11),
          flecha(VL, SW, tBo - .9, AZUL, curva=-.1, arco=4),
          dict(tipo="modelo", gltf=BOLVAR, u=BOLV[0], v=BOLV[1], alto=1.8, anim="EmoteTalk", giro=-30, t0=tBo, t1=tNo, entra="sube",
               ancla="bolvar"),
          dict(tipo="modelo", gltf=BOLVAR, u=BOLV[0], v=BOLV[1], alto=1.8, anim="EmoteNo", giro=-30, t0=tNo, t1=tNo + 1.8),
          dict(tipo="modelo", gltf=BOLVAR, u=BOLV[0], v=BOLV[1], alto=1.8, anim="Stand", giro=-30, t0=tNo + 1.8),
          polvo(tBo, .5, u=BOLV[0], v=BOLV[1], radio=.006, n=18, trozos=0, tam=.7, vel=.6, sube=.5, semilla=12),
          flecha(SW, VL, tBo + 1.2, "#6f8fe0", curva=.18, arco=3.5, ancho=.9),          # ida y vuelta
          flecha(VL, SW, tBo + 2.4, "#6f8fe0", curva=.26, arco=4.5, ancho=.9),
          flecha(SW, VM, tMax - 1.0, AZUL, curva=-.12, arco=4),
          flecha(VM, RT, tMax + 1.4, ORO, curva=.1, arco=3)]
capas += crias(tPre, [BOLV[0] + .02, BOLV[1] - .04], n=1, alto=1.6, dy=4, semilla=5)   # la sombra del Vuelo Negro junto a Bolvar
capas += bandera(tMax + 2.6, RT, ORO, "montana", ancla="thaurissan")
# revisión 2-dic: Villa del Lago está casi en el borde sur (v .90): la cámara la mira más alta y desde dentro del mapa; en
# Ventormenta, incl ≥ 44 (con 24-34 se veía el cielo detrás del borde norte)
cam = [dict(t=g0, u=.58, v=.56, dist=64, incl=64, giro=-4),
       dict(t=t0v, u=VM[0], v=VM[1], dist=28, incl=46, giro=-14),
       dict(t=tLim + 1.5, u=VM[0], v=VM[1], dist=24, incl=42, giro=8),
       dict(t=(tLim + 1.5 + tSo) / 2, u=VM[0] - .04, v=VM[1] + .02, dist=44, incl=58, giro=-4),   # el relevo: Estepas arriba con su bandera
       dict(t=tSo, u=VL[0], v=VL[1] - .05, dist=24, incl=54, giro=-10),
       dict(t=tBo, u=(VL[0] + SW[0]) / 2, v=(VL[1] + SW[1]) / 2 - .04, dist=52, incl=58, giro=-4),
       dict(t=tBo + 1.4, u=SW[0] - .03, v=SW[1], dist=24, incl=48, giro=-18),
       dict(t=tPre, u=BOLV[0], v=BOLV[1], dist=16, incl=44, giro=-30),
       dict(t=tMax - .4, u=(SW[0] + VM[0]) / 2, v=(SW[1] + VM[1]) / 2 - .03, dist=56, incl=58, giro=0),
       dict(t=g1, u=(VM[0] + RT[0]) / 2, v=(VM[1] + RT[1]) / 2 - .01, dist=44, incl=56, giro=8)]   # las dos banderas (Vigilia y Thaurissan) dentro del cuadro
toma("K5_alianza_este", g0, g1, capas, cam, sol=[-40, 80, 30],
     anclas=dict(vigilia=[*VM, 5.3], solomon=[*SOL, 2.2], bolvar=[*BOLV, 2.4], thaurissan=[*RT, 5.3], lago=[*VL, 2.5],
                 ventormenta=[*SW, 3.0]))

# ======================================================================= K6 · corte de la montaña Roca Negra (3 pisos)
RN = [[-90, -26], [90, -26], [90, 0], [62, 9], [46, 22], [32, 36], [20, 47], [10, 60], [2, 52], [-8, 57], [-22, 42], [-34, 31],
      [-50, 18], [-66, 8], [-90, 0]]
PRN = [[-54, -20], [40, -20], [46, -14], [42, -6], [10, -4], [-30, -4.5], [-52, -9], [-58, -15]]          # Profundidades
CRN_I = [[-40, 5], [24, 5], [28, 9], [26, 16], [10, 18.5], [-20, 17.5], [-38, 13]]                         # Cumbre inferior
CRN_S = [[-16, 30], [16, 30], [19, 36], [10, 43.5], [-6, 44], [-16, 38]]                                  # Cumbre superior
ANC_RN = dict(prn=[-6, -2, -6], inferior=[-6, 20, -6], superior=[2, 46, -4], celda=[-40, -8, -6])


def corte_rn(luces):
    c = [dict(tipo="corte", montana=RN, camaras=[PRN, CRN_I, CRN_S], profundo=14, cara="#6e5236",
              vigas=[[-30, -20, 10], [-6, -20, 11], [18, -20, 11], [-30, 5, 10], [-12, 5, 11], [6, 5, 11], [-8, 30, 9], [8, 30, 9]],
              faroles=[[-44, -12], [-20, -10], [4, -10], [28, -10], [-34, 11], [-20, 12], [-3, 12.5], [14, 12], [-11, 37], [12, 37]]),
         dict(tipo="luz", color="#ffb060", xyz=[-10, 10, 2], dist=60, intensidad=110)]
    for color, xyz, t, halo in luces:
        c.append(dict(tipo="luz", color=color, xyz=xyz, dist=50, intensidad=[[t, 0], [t + 1.0, 160]], halo=halo, haloTam=20, haloMax=120))
    return c


def orcos(t0, piso_y, xs, anims=("Ready1H", "Stand", "Ready1H", "Stand")):
    return [dict(tipo="modelo", gltf=GRUNT, xyz=[x, piso_y, -7], suelo=piso_y, alto=8.0, anim=anims[i % len(anims)],
                 giro=-62 if x < 0 else -118, mancha=False, t0=t0 + i * .12, entra="sube") for i, x in enumerate(xs)]


def crias_corte(t0, pts):
    return [dict(tipo="modelo", gltf=CRIA, xyz=list(p), suelo=p[1] - 3, alto=4.2, anim="Fly", giro=[-30, 60, 150][i % 3],
                 t0=t0 + i * .3, entra="escala", vuela=[.55, 2.0], fase=i * 1.7) for i, p in enumerate(pts)]


# K6a · Windsor preso en las Profundidades
g0, g1 = F("o_alianza2_0") - .2, E("o_alianza2_2") + .4
tW, tCel = W("o_alianza2_0", "Profundidades"), W("o_alianza2_0", "celda")
tArg = W("o_alianza2_2", "Argelmach")
capas = corte_rn([("#ffe9b0", [-40, -9, -4], tCel, "rgba(255,230,170,1)"),
                  ("#ff5a3a", [-10, -10, -4], tArg, "rgba(255,110,80,1)"),
                  ("#ff5a3a", [24, -10, -4], tArg + .9, "rgba(255,110,80,1)")])
cam = [dict(t=g0, u=.5, v=.5, y=16, dist=150, incl=5, giro=0),
       dict(t=tW, u=.5, v=.5, y=-8, dist=86, incl=3, giro=-3),
       dict(t=tCel, u=.3, v=.5, y=-11, dist=40, incl=2, giro=-6),
       dict(t=tArg - .3, u=.52, v=.5, y=-10, dist=62, incl=2, giro=2),
       dict(t=g1, u=.52, v=.5, y=-9, dist=58, incl=3, giro=5)]
toma("K6a_rn_windsor", g0, g1, capas, cam, fondo="#0d0a08", sol=[30, 60, 90], luz=.9, noche=.2, anclasXYZ=ANC_RN)

# K6b · Drakkisath en la Cumbre superior
g0, g1 = F("o_alianza2b_0") - .2, E("o_alianza2b_1") + .4
tDr, tSe = W("o_alianza2b_0", "Drakkisath"), W("o_alianza2b_1", "Sello")
capas = corte_rn([("#a060ff", [0, 37, -4], tDr, "rgba(190,140,255,1)"), ("#ffd27a", [16, 31, -2], tSe, "rgba(255,220,140,1)")])
capas += crias_corte(tDr + .2, [(-7, 34, -7), (5, 35, -6.5), (-1, 38, -9.5)])
cam = [dict(t=g0, u=.5, v=.5, y=6, dist=140, incl=4, giro=0),
       dict(t=tDr, u=.5, v=.5, y=36, dist=46, incl=2, giro=3),
       dict(t=tSe, u=.56, v=.5, y=33, dist=36, incl=2, giro=-4),
       dict(t=g1, u=.5, v=.5, y=30, dist=60, incl=3, giro=0)]
toma("K6b_rn_drakkisath", g0, g1, capas, cam, fondo="#0d0a08", sol=[30, 60, 90], luz=.9, noche=.2, anclasXYZ=ANC_RN)

# K6c · la Horda: Cumbre inferior y Rend arriba
g0, g1 = F("o_horda_2") - .2, E("o_horda_4") + .4
tBaja, tRend = W("o_horda_2", "baja"), W("o_horda_4", "Rend")
capas = corte_rn([("#ff7a3a", [-6, 12, -4], tBaja, "rgba(255,140,80,1)"), ("#ff3a2a", [0, 37, -4], tRend, "rgba(255,90,60,1)")])
capas += orcos(tBaja + .2, 5, [-31, -18, 4, 18])
capas += orcos(tRend + .1, 30, [-9, 7], ("EmoteRoar", "Ready1H"))
cam = [dict(t=g0, u=.5, v=.5, y=14, dist=150, incl=4, giro=0),
       dict(t=tBaja, u=.5, v=.5, y=11, dist=60, incl=2, giro=-4),
       dict(t=W("o_horda_3", "documentos"), u=.45, v=.5, y=11, dist=48, incl=2, giro=3),
       dict(t=W("o_horda_4", "Eitrigg"), u=.5, v=.5, y=22, dist=110, incl=3, giro=0),
       dict(t=tRend, u=.5, v=.5, y=36, dist=42, incl=2, giro=4),
       dict(t=g1, u=.5, v=.5, y=34, dist=50, incl=3, giro=-2)]
toma("K6c_rn_horda", g0, g1, capas, cam, fondo="#0d0a08", sol=[30, 60, 90], luz=.9, noche=.2, anclasXYZ=ANC_RN)

# ======================================================================= K7 · cruzar a Kalimdor (Ventormenta → Haleh)
MR = "mundo_ruta"
M = {k: UV(MR, k) for k in ("bolvar", "haleh", "kargath", "eitrigg_thrall", "rexxar", "myranda", "brasaliza", "mazthoril",
                             "somnus", "chronalis", "axtroz", "guarida_onyxia", "cumbre_roca_negra", "vigilia_morgan")}
M["rexxar"] = adentro(MR, "desolace", M["rexxar"])                    # el pin cae en la costa, sobre la «A» de KALIMDOR
M["cumbre_roca_negra"] = adentro(MR, "garganta", M["cumbre_roca_negra"])   # en la frontera Garganta/Estepas
g0, g1 = F("o_alianza2_7") - .2, E("o_alianza2_8") + .4
tHa, tKa = W("o_alianza2_7", "Haleh"), W("o_alianza2_8", "Kalimdor")
# papel del mundo (Kalimdor y los Reinos del Este, pinturas originales alineadas); suben Elwynn y luego Cuna del Invierno
ZM = dict(elev=1.3, grosor=.8)                    # en el mapa del mundo las zonas son chicas: losa más baja
capas = [PAPEL(MR)]
capas += ZONA(MR, "elwynn", [(g0 - 1, tHa + .4)], puntos=[M["bolvar"]], **ZM)
capas += ZONA(MR, "cuna_invierno", [(tHa - .2, None)], puntos=[M["haleh"]], **ZM)
capas += bandera(g0 + .3, M["bolvar"], AZUL, "leon", ancla="ventormenta")
capas += [flecha(M["bolvar"], M["haleh"], tHa - .2, AZUL, dur=2.4, ancho=1.6, arco=9, curva=-.08)]
capas += bandera(tHa + 2.2, M["haleh"], AZUL, "ojo", ancla="haleh")
# revisión 2-dic: el mapa mundial flotaba sobre el vacío café (dist 92 lo mostraba entero con sus bordes)
cam = [dict(t=g0, u=M["bolvar"][0] - .06, v=M["bolvar"][1] - .08, dist=36, incl=56, giro=0),
       dict(t=tHa + .6, u=.57, v=.46, dist=90, incl=72, giro=-2),     # las dos zonas (Elwynn y Cuna) dentro del cuadro
       dict(t=tKa, u=.4, v=.28, dist=58, incl=62, giro=-8),
       dict(t=g1, u=M["haleh"][0], v=M["haleh"][1] + .06, dist=32, incl=54, giro=-12)]
toma("K7_cruce", g0, g1, capas, cam, sol=[-40, 80, 30], anclas=dict(ventormenta=[*M["bolvar"], 5.3], haleh=[*M["haleh"], 5.3]))

# ======================================================================= K8 · la Horda por el mundo (Orgrimmar → Desolace → Peste → Marjal)
g0, g1 = F("o_horda_5") - .2, E("o_hordab_0") + .4
tRx, tMy = W("o_horda_5", "Rexxar"), W("o_horda_6", "Myranda")
tBr = W("o_hordab_0", "Brasaliza")
tDes, tPes, tMar = W("o_horda_5", "Desolace"), W("o_horda_6", "Peste"), W("o_hordab_0", "Marjal")
# suben por turnos: Durotar (Orgrimmar) → Desolace (Rexxar) → Peste del Oeste (Myranda) → Marjal (Brasaliza); ≤ 2 arriba
capas = [PAPEL(MR)]
capas += ZONA(MR, "durotar", [(g0 - 1, tDes + 1.0)], puntos=[M["eitrigg_thrall"]], **ZM)
capas += ZONA(MR, "desolace", [(min(tRx, tDes) - .6, tPes + .8)], puntos=[M["rexxar"]], **ZM)
capas += ZONA(MR, "peste_oeste", [(min(tMy, tPes) - .6, tMar + .8)], puntos=[M["myranda"]], **ZM)
capas += ZONA(MR, "marjal", [(min(tBr, tMar) - 1.4, None)], puntos=[M["brasaliza"]], **ZM)
capas += bandera(g0 + .2, M["eitrigg_thrall"], ROJO, "montana", ancla="orgrimmar")
capas += [flecha(M["eitrigg_thrall"], M["rexxar"], tRx - .6, ROJO, dur=1.4, arco=4)]
capas += bandera(tRx + .8, M["rexxar"], ROJO, "montana", ancla="rexxar")
capas += [flecha(M["rexxar"], M["myranda"], tMy - .8, ROJO, dur=2.2, ancho=1.4, arco=10, curva=-.06)]
capas += bandera(tMy + 1.4, M["myranda"], ROJO, "ojo", ancla="myranda")
capas += [flecha(M["myranda"], M["brasaliza"], tBr - 1.4, ROJO, dur=2.2, ancho=1.4, arco=10, curva=.08),
          dict(tipo="modelo", gltf=DRAGON, u=M["brasaliza"][0], v=M["brasaliza"][1], dy=2.5, alto=6, anim="Fly", giro=200,
               t0=tBr + .8, entra="escala", vuela=[.5, 1.4], ancla="brasaliza")]
cam = [dict(t=g0, u=M["eitrigg_thrall"][0], v=M["eitrigg_thrall"][1], dist=44, incl=56, giro=-6),
       dict(t=tRx + .4, u=(M["eitrigg_thrall"][0] + M["rexxar"][0]) / 2 + .03, v=M["rexxar"][1], dist=44, incl=56, giro=4),
       dict(t=tMy + .2, u=.5, v=.42, dist=90, incl=72, giro=0),       # Desolace y la Peste dentro del cuadro
       dict(t=(tMy + tBr) / 2, u=.5, v=.48, dist=78, incl=70, giro=3),
       dict(t=tBr - .6, u=.45, v=.55, dist=76, incl=66, giro=-4),
       dict(t=g1, u=M["brasaliza"][0] + .02, v=M["brasaliza"][1] - .03, dist=40, incl=56, giro=14)]   # con 28 el dragón tapaba todo
toma("K8_horda_mundo", g0, g1, capas, cam, sol=[-40, 80, 30],
     anclas=dict(orgrimmar=[*M["eitrigg_thrall"], 5.3], rexxar=[*M["rexxar"], 5.3], myranda=[*M["myranda"], 5.3],
                 brasaliza=[*M["brasaliza"], 6.0]))

# ======================================================================= K9 · la prueba de los cráneos: 4 vuelos (+ resumen)
g0, g1 = F("o_hordab_1") - .2, E("o_hordab_6") + .4
tAz, tVe = W("o_hordab_2", "Aruspice"), W("o_hordab_2", "Somnus")
tBz, tRo = W("o_hordab_3", "Chronalis"), W("o_hordab_3", "Axtroz")
tDk, tQu = W("o_hordab_5", "Drakkisath"), W("o_hordab_6", "Quince")
B = M["brasaliza"]
tOrd = W("o_hordab_4", "orden")
tIn, tDe2, tPe2 = W("o_hordab_6", "Inhospitas"), W("o_hordab_6", "Desolace"), W("o_hordab_6", "Peste")
# el Marjal (Brasaliza, de donde salen los 4 vuelos) arriba todo el rato; sube la zona de cada vuelo y se hunde con el
# siguiente; Drakkisath = Estepas; el resumen sube Inhóspitas → Desolace → Peste al ritmo de la voz (≤ 3 arriba)
capas = [PAPEL(MR)]
capas += ZONA(MR, "marjal", [(g0 - 1, None)], puntos=[B], **ZM)
capas += ZONA(MR, "cuna_invierno", [(tAz - .4, tVe - .4)], puntos=[M["mazthoril"]], **ZM)
capas += ZONA(MR, "pantano_penas", [(tVe - .4, tBz - .4)], puntos=[M["somnus"]], **ZM)
capas += ZONA(MR, "tanaris", [(tBz - .4, tRo - .4)], puntos=[M["chronalis"]], **ZM)
capas += ZONA(MR, "humedales", [(tRo - .4, tOrd)], puntos=[M["axtroz"]], **ZM)
capas += ZONA(MR, "garganta", [(tDk - .5, tQu - .4)], puntos=[M["cumbre_roca_negra"]], **ZM)     # Roca Negra: Garganta
capas += ZONA(MR, "estepas", [(tDk - .3, tQu - .4)], **ZM)                                          # … y Estepas
capas += ZONA(MR, "inhospitas", [(tIn - .3, tPe2 - .9)], puntos=[M["kargath"]], **ZM)
capas += ZONA(MR, "desolace", [(tDe2 - .3, None)], **ZM)
capas += ZONA(MR, "peste_oeste", [(tPe2 - .3, None)], **ZM)
capas += [
         dict(tipo="modelo", gltf=DRAGON, u=B[0], v=B[1], dy=2.5, alto=6, anim="Fly", giro=200, vuela=[.5, 1.4], ancla="brasaliza")]
for (k, col, t, emb) in (("mazthoril", "#3f74d8", tAz, "ojo"), ("somnus", VERDE, tVe, "ojo"), ("chronalis", BRONCE, tBz, "ojo"),
                         ("axtroz", ROJO, tRo, "ojo")):
    capas += [flecha(B, M[k], t - .3, col, dur=1.6, ancho=1.3, arco=8)]
    capas += bandera(t + 1.2, M[k], col, emb, ancla=k)
# resumen: toda la ruta de la Horda de un vistazo
capas += [flecha(M["eitrigg_thrall"], M["kargath"], tQu - 2.6, "#ff8a6a", dur=1.0, ancho=.8, arco=9),
          flecha(M["kargath"], M["cumbre_roca_negra"], tQu - 2.0, "#ff8a6a", dur=.6, ancho=.8, arco=2),
          flecha(M["cumbre_roca_negra"], M["eitrigg_thrall"], tQu - 1.6, "#ff8a6a", dur=1.0, ancho=.8, arco=9, curva=.1),
          flecha(B, M["cumbre_roca_negra"], tDk - .4, ROJO, dur=1.8, ancho=1.3, arco=10, curva=-.05)]
capas += bandera(tDk + 1.4, M["cumbre_roca_negra"], ROJO, "montana", ancla="cumbre")
# revisión 2-dic (papel): con dist 76-86 el vuelo a Somnus (esquina sureste) salía del cuadro → vista general a dist 88-94
cam = [dict(t=g0, u=B[0] + .02, v=B[1] - .04, dist=40, incl=54, giro=10),
       dict(t=tAz - .4, u=.45, v=.42, dist=88, incl=72, giro=0),
       dict(t=tVe + .4, u=.62, v=.56, dist=92, incl=74, giro=2),
       dict(t=tBz + .4, u=.56, v=.6, dist=90, incl=72, giro=-2),
       dict(t=tRo + .6, u=.62, v=.54, dist=92, incl=74, giro=2),
       dict(t=W("o_hordab_4", "orden"), u=.6, v=.54, dist=92, incl=74, giro=0),
       dict(t=tDk, u=.64, v=.62, dist=84, incl=70, giro=4),
       dict(t=tQu, u=.58, v=.52, dist=92, incl=74, giro=0),
       dict(t=g1, u=.58, v=.52, dist=94, incl=76, giro=-2)]
toma("K9_craneos", g0, g1, capas, cam, sol=[-40, 80, 30],
     anclas=dict(brasaliza=[*B, 6.0], mazthoril=[*M["mazthoril"], 5.3], somnus=[*M["somnus"], 5.3],
                 chronalis=[*M["chronalis"], 5.3], axtroz=[*M["axtroz"], 5.3], cumbre=[*M["cumbre_roca_negra"], 5.3]))

# ======================================================================= K10 · corte de la Guarida: túnel con huevos, guardas y la sala
CUEVA = [[-90, -12], [90, -12], [90, 2], [70, 8], [52, 16], [36, 22], [22, 26], [8, 27], [-6, 24], [-20, 20], [-38, 14], [-56, 8],
         [-74, 4], [-90, 2]]
# revisión 2-dic: túnel, sala y nido eran 3 huecos que se tocaban y el túnel asomaba por encima de la ladera (la
# triangulación se rompía): ahora son UN solo hueco (túnel bajo la ladera → sala → nido a la derecha)
GUARIDA = [[-60, 1.5], [-50, .5], [-38, -1.5], [-31, -3], [-30, -8], [26, -8], [30, -7], [46, -7], [48, -1], [42, 3], [38, 4],
           [34, 11], [22, 16], [0, 18], [-20, 15], [-30, 9], [-32, 2.2], [-38, 2.5], [-50, 4.5], [-60, 5.5]]
g0, g1 = F("o_fases_0") - .2, E("o_fases_1") + .4
tHu, tGu, tOn = W("o_fases_0", "huevos"), W("o_fases_0", "guardas"), W("o_fases_1", "tres")
capas = [dict(tipo="corte", montana=CUEVA, camaras=[GUARIDA], profundo=16, cara="#5a4a3a", interior="#3a2a20",
              faroles=[[-12, 12], [12, 12]]),
         dict(tipo="luz", color="#ff6a20", xyz=[0, -4, -6], dist=70, intensidad=[[g0, 40], [tOn, 60], [tOn + 1.5, 220]],
              halo="rgba(255,140,60,1)", haloTam=24, haloMax=120),
         dict(tipo="luz", color="#ffcf7a", xyz=[-52, 3, -4], dist=30, intensidad=[[tHu, 0], [tHu + .8, 120]],
              halo="rgba(255,220,140,1)", haloTam=14, haloMax=80),
         dict(tipo="luz", color="#ff3a2a", xyz=[-24, -2, -4], dist=30, intensidad=[[tGu, 0], [tGu + .8, 140]],
              halo="rgba(255,80,60,1)", haloTam=16, haloMax=90)]
capas += [dict(tipo="modelo", gltf=CRIA, xyz=[-56 + i * 6, 2.8 - i * 1.3, -8], suelo=0, alto=2.4, anim="Fly", giro=-90 + i * 30,
               t0=tHu + .3 + i * .25, entra="escala", vuela=[.4, 2.0], fase=i) for i in range(3)]
capas += [dict(tipo="modelo", gltf=CRIA, xyz=[38 + (i % 2) * 4, -3 + i, -8], suelo=-7, alto=3.0, anim="Fly", giro=90 + i * 20,
               t0=tOn + .4 + i * .3, entra="escala", vuela=[.5, 2.0], fase=i + 2) for i in range(3)]
cam = [dict(t=g0, u=.5, v=.5, y=10, dist=150, incl=6, giro=0),
       dict(t=tHu, u=.12, v=.5, y=3, dist=56, incl=3, giro=-6),
       dict(t=tGu, u=.36, v=.5, y=2, dist=56, incl=3, giro=-2),
       dict(t=tOn, u=.5, v=.5, y=4, dist=80, incl=3, giro=3),
       dict(t=g1, u=.52, v=.5, y=4, dist=64, incl=3, giro=6)]
toma("K10_corte_guarida", g0, g1, capas, cam, fondo="#0d0a08", sol=[30, 60, 90], luz=.9, noche=.2,
     anclasXYZ=dict(tunel=[-52, 12, -6], sala=[0, 20, -6], nido=[40, 6, -6]))

json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
tot = sum(b - a for a, b in LISTA.values())
for n, (a, b) in LISTA.items():
    print(f"{n:22s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")
print(f"{len(LISTA)} tomas · {tot:.0f} s de 3D")
