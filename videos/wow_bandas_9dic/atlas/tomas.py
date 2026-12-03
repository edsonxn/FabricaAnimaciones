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


def MAPA(nombre, **kw):
    c = dict(tipo="mapa", textura=f"{R}/mapas/{nombre}.jpg", altura=f"{R}/mapas/{nombre}_alt.png", segs=420)
    c.update(kw)
    return c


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


def bandera(t0, uv, color, emblema="ojo", alto=2.6, giro=20, ancla=None):
    c = dict(tipo="bandera", u=uv[0], v=uv[1], alto=alto, t0=t0, color=color, emblema=emblema, giro=giro,
             dy=[[t0, -alto - .2], [t0 + .7, 0]])
    if ancla:
        c["ancla"] = ancla
    return [c, polvo(t0, .5, u=uv[0], v=uv[1], radio=.006, n=18, trozos=0, tam=.8, vel=.6, sube=.6, semilla=int(t0 * 10) % 97)]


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
capas = [MAPA(NK, relieve=[[g0, 0], [g0 + 2.2, 7]]),
         polvo(g0 + .2, 2.0, area=[.05, .05, .95, .95], n=140, trozos=40, tam=3.0, vel=1.3, sube=2.2, vida=2.0, semilla=3)]
capas += bandera(tH, P_HY, VERDE, "montana", ancla="hyjal") + bandera(tC, P_CU, AZUL, "ojo", ancla="cuna")
capas += bandera(tF, P_FA, BRONCE, "montana", ancla="faucenegra")
capas += [dict(tipo="ruta", ruta=[P_CU, P_HY], t0=tT, dur=1.0, color="#9fd0ff", borde="#10243a", ancho=.22, guion=.5, hueco=.35, dy=.6),
          dict(tipo="ruta", ruta=[P_FA, [(P_FA[0] + P_HY[0]) / 2, P_FA[1] - .03], P_HY], t0=tT + .3, dur=1.2, color="#ffd08a",
               borde="#3a2410", ancho=.22, guion=.5, hueco=.35, dy=.6),
          polvo(tT + 1.4, .8, u=P_HY[0], v=P_HY[1], radio=.012, n=40, trozos=8, tam=1.2, vel=.9, sube=1.0, semilla=9)]
cam = [dict(t=g0, u=.5, v=.5, dist=98, incl=88, giro=0, fov=35),
       dict(t=g0 + 2.6, u=.42, v=.55, dist=72, incl=60, giro=-8),
       dict(t=tH - .3, u=P_HY[0], v=P_HY[1], dist=34, incl=48, giro=-16),
       dict(t=tC - .2, u=(P_HY[0] + P_CU[0]) / 2, v=(P_HY[1] + P_CU[1]) / 2, dist=46, incl=52, giro=-6),
       dict(t=tF - .3, u=(P_CU[0] + P_FA[0]) / 2, v=(P_CU[1] + P_FA[1]) / 2, dist=50, incl=50, giro=6),
       dict(t=W("t_donde_4", "ocupa"), u=P_FA[0], v=P_FA[1], dist=24, incl=40, giro=18),
       dict(t=tT - .4, u=.5, v=.55, dist=64, incl=56, giro=4),
       dict(t=g1, u=P_HY[0], v=P_HY[1], dist=36, incl=46, giro=-10)]
toma("K1_kalimdor", g0, g1, capas, cam, sol=[-40, 80, 30],
     anclas=dict(hyjal=[*P_HY, 3.0], cuna=[*P_CU, 3.0], faucenegra=[*P_FA, 3.0]))

# ======================================================================= K2 · corte del Monte Hyjal: la cima arriba, la prisión abajo
HYJ = [[-90, -24], [90, -24], [90, 0], [70, 6], [52, 14], [38, 24], [26, 36], [14, 46], [4, 50], [-6, 48], [-18, 40], [-32, 28],
       [-48, 16], [-66, 7], [-90, 0]]
GALERIA = [[-52, -14], [40, -14], [46, -10], [44, -4], [20, -3], [-20, -3.5], [-48, -6], [-56, -10]]
CELDA = [[-10, -21], [6, -21], [9, -17], [6, -13.5], [-8, -13.5], [-12, -17]]
CELDAS = [[[-44, -13], [-36, -13], [-36, -7], [-44, -7]], [[24, -13], [32, -13], [32, -7], [24, -7]]]
CIMA = [[-8, 42], [10, 42], [12, 47], [2, 49.5], [-6, 47]]


def corte_hyjal(t_luz_abajo, t_luz_arriba):
    c = [dict(tipo="corte", montana=HYJ, camaras=[GALERIA, CELDA] + CELDAS + [CIMA], profundo=16, cara="#5f6b4e",
              interior="#2c2a22", faroles=[[-40, -10], [-20, -9], [0, -9], [20, -9], [36, -9]],
              vigas=[[-30, -14, 9], [-6, -14, 10], [16, -14, 10]]),
         dict(tipo="luz", color="#3cff7a", xyz=[-2, -17, -4], dist=40, intensidad=[[t_luz_abajo, 0], [t_luz_abajo + 1.2, 140]],
              halo="rgba(80,255,140,1)", haloTam=18, haloMax=120),
         dict(tipo="luz", color="#ffd27a", xyz=[2, 47, 2], dist=60, intensidad=[[t_luz_arriba, 0], [t_luz_arriba + 1.0, 160]],
              halo="rgba(255,220,140,1)", haloTam=26, haloMax=140),
         dict(tipo="luz", color="#ffb060", xyz=[-10, -8, 2], dist=60, intensidad=90)]
    return c


ANC_CORTE = dict(celda=[-2, -12, -6], galeria=[-30, -2, -6], cima=[2, 52, 0])
g0, g1 = F("t_lore_0") - .2, E("t_lore_1") + .3
t_il = W("t_lore_0", "encerrado")
cam = [dict(t=g0, u=.5, v=.5, y=18, dist=150, incl=4, giro=0),
       dict(t=t_il, u=.5, v=.5, y=-6, dist=80, incl=2, giro=-3),
       dict(t=W("t_lore_0", "diez"), u=.5, v=.5, y=-15, dist=42, incl=2, giro=2),
       dict(t=g1, u=.5, v=.5, y=-14, dist=34, incl=1, giro=5)]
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
capas = [MAPA(HM, relieve=[[g0, 2], [g0 + 1.6, 8]])]
capas += bandera(tB, BL, AZUL, "ojo", ancla="bluebell") + bandera(tFy, FY, AZUL, "ojo", ancla="fayran")
capas += [dict(tipo="ruta", ruta=[BL, [(BL[0] + EN[0]) / 2 - .02, (BL[1] + EN[1]) / 2], EN], t0=tPie, dur=2.0, color="#fff2c0",
               borde="#3a2a10", ancho=.2, guion=.45, hueco=.3, dy=.5)]
capas += bandera(tPie + 2.0, EN, VERDE, "montana", ancla="entrada")
capas += bandera(W("h_donde_3", "cumbre"), CU, ORO, "ojo", alto=3.2, ancla="cumbre")
cam = [dict(t=g0, u=.5, v=.55, dist=70, incl=62, giro=-6),
       dict(t=tB - .2, u=BL[0], v=BL[1], dist=30, incl=46, giro=-12),
       dict(t=tFy - .2, u=(BL[0] + FY[0]) / 2, v=(BL[1] + FY[1]) / 2, dist=46, incl=52, giro=0),
       dict(t=tPie + .4, u=(BL[0] + EN[0]) / 2, v=(BL[1] + EN[1]) / 2, dist=32, incl=40, giro=-18),
       dict(t=W("h_donde_3", "vuela"), u=EN[0], v=EN[1], dist=30, incl=38, giro=-6),
       dict(t=g1, u=CU[0], v=CU[1], dist=26, incl=30, giro=12)]
toma("K3_hyjal", g0, g1, capas, cam, sol=[-40, 80, 30],
     anclas=dict(bluebell=[*BL, 3.0], fayran=[*FY, 3.0], entrada=[*EN, 3.0], cumbre=[*CU, 4.0]))

# ======================================================================= K4 · Marjal Revolcafango: la guarida
MJ = "marjal_3d"
GU, TH = UV(MJ, "guarida_onyxia"), UV(MJ, "theramore")
g0, g1 = F("o_guarida_1") - .2, E("o_guarida_2") + .4
tTh, tCam = W("o_guarida_1", "Theramore"), W("o_guarida_2", "camada")
capas = [MAPA(MJ, relieve=[[g0, 1], [g0 + 1.8, 6]]),
         dict(tipo="region", poligono=[[GU[0] - .07, GU[1] - .06], [GU[0] + .07, GU[1] - .06], [GU[0] + .08, GU[1] + .05],
                                       [GU[0] - .06, GU[1] + .06]], color="#c3271c", borde="#ff8a5c",
              op=[[W("o_guarida_1", "Marjal"), 0], [W("o_guarida_1", "Marjal") + .8, 1]], opMax=.18, elev=.06, ancla="guarida")]
capas += bandera(tTh, TH, AZUL, "leon", ancla="theramore")
capas += crias(tCam - .3, GU, n=4, semilla=2)
cam = [dict(t=g0, u=.55, v=.45, dist=66, incl=62, giro=-6),
       dict(t=tTh, u=(GU[0] + TH[0]) / 2, v=(GU[1] + TH[1]) / 2, dist=48, incl=50, giro=-4),
       dict(t=tCam - .6, u=GU[0], v=GU[1], dist=26, incl=36, giro=-14),
       dict(t=g1, u=GU[0], v=GU[1], dist=20, incl=28, giro=14)]
toma("K4_marjal", g0, g1, capas, cam, sol=[-40, 70, 30], noche=.15,
     anclas=dict(guarida=[*GU, 3.0], theramore=[*TH, 3.0]))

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
capas = [MAPA(RS, relieve=[[g0, 1.5], [g0 + 1.8, 6.5]])]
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
cam = [dict(t=g0, u=.6, v=.55, dist=72, incl=62, giro=-4),
       dict(t=t0v, u=VM[0], v=VM[1], dist=26, incl=42, giro=-14),
       dict(t=tLim + 1.5, u=VM[0], v=VM[1], dist=22, incl=36, giro=8),
       dict(t=tSo, u=VL[0], v=VL[1], dist=22, incl=36, giro=-10),
       dict(t=tBo, u=(VL[0] + SW[0]) / 2, v=(VL[1] + SW[1]) / 2, dist=56, incl=52, giro=-4),
       dict(t=tBo + 1.4, u=SW[0], v=SW[1], dist=22, incl=34, giro=-18),
       dict(t=tPre, u=BOLV[0], v=BOLV[1], dist=14, incl=24, giro=-30),
       dict(t=tMax - .4, u=(SW[0] + VM[0]) / 2, v=(SW[1] + VM[1]) / 2, dist=58, incl=54, giro=0),
       dict(t=g1, u=RT[0], v=RT[1], dist=26, incl=40, giro=10)]
toma("K5_alianza_este", g0, g1, capas, cam, sol=[-40, 80, 30],
     anclas=dict(vigilia=[*VM, 3.0], solomon=[*SOL, 2.2], bolvar=[*BOLV, 2.4], thaurissan=[*RT, 3.0], lago=[*VL, 2.5],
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
g0, g1 = F("o_alianza2_7") - .2, E("o_alianza2_8") + .4
tHa, tKa = W("o_alianza2_7", "Haleh"), W("o_alianza2_8", "Kalimdor")
capas = [MAPA(MR, relieve=[[g0, 2], [g0 + 1.4, 5]])]
capas += bandera(g0 + .3, M["bolvar"], AZUL, "leon", ancla="ventormenta")
capas += [flecha(M["bolvar"], M["haleh"], tHa - .2, AZUL, dur=2.4, ancho=1.6, arco=9, curva=-.08)]
capas += bandera(tHa + 2.2, M["haleh"], AZUL, "ojo", ancla="haleh")
cam = [dict(t=g0, u=M["bolvar"][0], v=M["bolvar"][1], dist=40, incl=50, giro=0),
       dict(t=tHa + .6, u=.62, v=.42, dist=92, incl=60, giro=-4),
       dict(t=tKa, u=.4, v=.2, dist=70, incl=58, giro=-8),
       dict(t=g1, u=M["haleh"][0], v=M["haleh"][1], dist=34, incl=44, giro=-12)]
toma("K7_cruce", g0, g1, capas, cam, sol=[-40, 80, 30], anclas=dict(ventormenta=[*M["bolvar"], 3.0], haleh=[*M["haleh"], 3.0]))

# ======================================================================= K8 · la Horda por el mundo (Orgrimmar → Desolace → Peste → Marjal)
g0, g1 = F("o_horda_5") - .2, E("o_hordab_0") + .4
tRx, tMy = W("o_horda_5", "Rexxar"), W("o_horda_6", "Myranda")
tBr = W("o_hordab_0", "Brasaliza")
capas = [MAPA(MR, relieve=[[g0, 2], [g0 + 1.4, 5]])]
capas += bandera(g0 + .2, M["eitrigg_thrall"], ROJO, "montana", ancla="orgrimmar")
capas += [flecha(M["eitrigg_thrall"], M["rexxar"], tRx - .6, ROJO, dur=1.4, arco=4)]
capas += bandera(tRx + .8, M["rexxar"], ROJO, "montana", ancla="rexxar")
capas += [flecha(M["rexxar"], M["myranda"], tMy - .8, ROJO, dur=2.2, ancho=1.4, arco=10, curva=-.06)]
capas += bandera(tMy + 1.4, M["myranda"], ROJO, "ojo", ancla="myranda")
capas += [flecha(M["myranda"], M["brasaliza"], tBr - 1.4, ROJO, dur=2.2, ancho=1.4, arco=10, curva=.08),
          dict(tipo="modelo", gltf=DRAGON, u=M["brasaliza"][0], v=M["brasaliza"][1], dy=2.5, alto=6, anim="Fly", giro=200,
               t0=tBr + .8, entra="escala", vuela=[.5, 1.4], ancla="brasaliza")]
cam = [dict(t=g0, u=M["eitrigg_thrall"][0], v=M["eitrigg_thrall"][1], dist=44, incl=52, giro=-6),
       dict(t=tRx + .4, u=(M["eitrigg_thrall"][0] + M["rexxar"][0]) / 2, v=M["rexxar"][1], dist=46, incl=50, giro=4),
       dict(t=tMy + .2, u=.5, v=.38, dist=110, incl=64, giro=0),
       dict(t=tBr - .6, u=.45, v=.55, dist=100, incl=62, giro=-4),
       dict(t=g1, u=M["brasaliza"][0], v=M["brasaliza"][1], dist=24, incl=34, giro=14)]
toma("K8_horda_mundo", g0, g1, capas, cam, sol=[-40, 80, 30],
     anclas=dict(orgrimmar=[*M["eitrigg_thrall"], 3.0], rexxar=[*M["rexxar"], 3.0], myranda=[*M["myranda"], 3.0],
                 brasaliza=[*M["brasaliza"], 6.0]))

# ======================================================================= K9 · la prueba de los cráneos: 4 vuelos (+ resumen)
g0, g1 = F("o_hordab_1") - .2, E("o_hordab_6") + .4
tAz, tVe = W("o_hordab_2", "Aruspice"), W("o_hordab_2", "Somnus")
tBz, tRo = W("o_hordab_3", "Chronalis"), W("o_hordab_3", "Axtroz")
tDk, tQu = W("o_hordab_5", "Drakkisath"), W("o_hordab_6", "Quince")
B = M["brasaliza"]
capas = [MAPA(MR, relieve=5),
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
cam = [dict(t=g0, u=B[0], v=B[1], dist=30, incl=40, giro=10),
       dict(t=tAz - .4, u=.45, v=.45, dist=118, incl=66, giro=0),
       dict(t=tVe + .4, u=.62, v=.62, dist=110, incl=64, giro=4),
       dict(t=tBz + .4, u=.4, v=.75, dist=96, incl=62, giro=-4),
       dict(t=tRo + .6, u=.7, v=.5, dist=104, incl=64, giro=4),
       dict(t=W("o_hordab_4", "orden"), u=.5, v=.5, dist=124, incl=70, giro=0),
       dict(t=tDk, u=.62, v=.62, dist=96, incl=62, giro=6),
       dict(t=tQu, u=.5, v=.5, dist=126, incl=68, giro=0),
       dict(t=g1, u=.5, v=.5, dist=132, incl=72, giro=-3)]
toma("K9_craneos", g0, g1, capas, cam, sol=[-40, 80, 30],
     anclas=dict(brasaliza=[*B, 6.0], mazthoril=[*M["mazthoril"], 3.0], somnus=[*M["somnus"], 3.0],
                 chronalis=[*M["chronalis"], 3.0], axtroz=[*M["axtroz"], 3.0], cumbre=[*M["cumbre_roca_negra"], 3.0]))

# ======================================================================= K10 · corte de la Guarida: túnel con huevos, guardas y la sala
CUEVA = [[-90, -12], [90, -12], [90, 2], [70, 8], [52, 16], [36, 22], [22, 26], [8, 27], [-6, 24], [-20, 20], [-38, 14], [-56, 8],
         [-74, 4], [-90, 2]]
TUNEL = [[-74, 6.5], [-66, 6.5], [-50, 3.5], [-36, -.5], [-30, -2.5], [-30, 1.5], [-38, 3.5], [-52, 7.5], [-66, 10.5], [-74, 10.5]]
SALA = [[-30, -8], [26, -8], [34, -4], [38, 4], [34, 11], [22, 16], [0, 18], [-20, 15], [-30, 9], [-32, 2]]
NIDO = [[30, -7], [46, -7], [48, -1], [42, 3], [34, 2]]
g0, g1 = F("o_fases_0") - .2, E("o_fases_1") + .4
tHu, tGu, tOn = W("o_fases_0", "huevos"), W("o_fases_0", "guardas"), W("o_fases_1", "tres")
capas = [dict(tipo="corte", montana=CUEVA, camaras=[TUNEL, SALA, NIDO], profundo=16, cara="#5a4a3a", interior="#3a2a20",
              faroles=[[-12, 12], [12, 12]]),
         dict(tipo="luz", color="#ff6a20", xyz=[0, -4, -6], dist=70, intensidad=[[g0, 40], [tOn, 60], [tOn + 1.5, 220]],
              halo="rgba(255,140,60,1)", haloTam=24, haloMax=120),
         dict(tipo="luz", color="#ffcf7a", xyz=[-56, 6, -4], dist=30, intensidad=[[tHu, 0], [tHu + .8, 120]],
              halo="rgba(255,220,140,1)", haloTam=14, haloMax=80),
         dict(tipo="luz", color="#ff3a2a", xyz=[-24, -2, -4], dist=30, intensidad=[[tGu, 0], [tGu + .8, 140]],
              halo="rgba(255,80,60,1)", haloTam=16, haloMax=90)]
capas += [dict(tipo="modelo", gltf=CRIA, xyz=[-60 + i * 5, 6 - i * 1.6, -8], suelo=0, alto=2.6, anim="Fly", giro=-90 + i * 30,
               t0=tHu + .3 + i * .25, entra="escala", vuela=[.4, 2.0], fase=i) for i in range(3)]
capas += [dict(tipo="modelo", gltf=CRIA, xyz=[38 + (i % 2) * 4, -3 + i, -8], suelo=-7, alto=3.0, anim="Fly", giro=90 + i * 20,
               t0=tOn + .4 + i * .3, entra="escala", vuela=[.5, 2.0], fase=i + 2) for i in range(3)]
cam = [dict(t=g0, u=.5, v=.5, y=10, dist=150, incl=6, giro=0),
       dict(t=tHu, u=.2, v=.5, y=5, dist=60, incl=3, giro=-6),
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
