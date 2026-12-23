# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de «Los 20 EASTER EGGS más difíciles de los Zombies de CoD» (Expediente 141, 22-dic-2026; Gavilán).
Expediente 141 = Atlas ≤ 10 % y SOLO al inicio (§R64): T1 en el gancho (intro_b) y T2 en el puesto 18 (≈1:30, primer 35 %).
Mecanismo copiado de videos/cod_cambios_zombies/atlas/tomas.py (toma() con paso a local, plan 2D para hud.py).
FORMAS NUEVAS en el canal (§R58): velas de ritual que se apagan (T1) y bastones elementales que se clavan (T2); ya usadas y
PROHIBIDAS aquí: tapa, caja que salta (cambios_zombies) · sala en losa roja + foco, sonar, anillo de contención + haces + nova,
foto que cae (villanos_zombies).
Mapas ORIGINALES (../mapas/_fuentes.txt): mapa del ritual de Morg City (Shadows of Evil, el del propio juego, con los 4 sitios
tachados) y pergamino de los generadores de Origins (BO2). Posiciones medidas a mano: _dirigir/puntos.jpg.
  python videos/cod_easter_eggs/atlas/_dirigir/tl_prov.py         (timeline provisional; CEE_TL=… para probar)
  PYTHONUTF8=1 python videos/cod_easter_eggs/atlas/tomas.py
  PYTHONUTF8=1 python nucleo/atlas3d/chequeo.py videos/cod_easter_eggs/atlas/tomas --canal cronicas_cod
Paleta (mg_cod): ámbar #f2b134 · morado #a35cff · rojo #d23b2f · hueso #ece6d6.
"""
import json
import math
import os
import re
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/cod_easter_eggs"
W_, H_ = 1920, 1080
AMBAR, MORADO, ROJO, HUESO = "#f2b134", "#a35cff", "#d23b2f", "#ece6d6"

_TLP = os.environ.get("CEE_TL") or os.path.join(V, "timeline.json")
TL = json.load(open(_TLP if os.path.isabs(_TLP) else os.path.join(V, "..", "..", _TLP), encoding="utf-8"))
FRASES = [f for e in TL["escenas"] for f in e.get("frases", [])]


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def _palabras():
    """todas las palabras del timeline en orden, con su frase (las frases se buscan por TEXTO, no por clave)."""
    out = []
    for f in FRASES:
        for w in f["words"]:
            out.append((_n(w["w"]), w["s"], w["e"]))
    return out


PAL = _palabras()


def busca(texto):
    """índice en PAL de la primera palabra de la secuencia `texto` (exacta, sin acentos ni signos)."""
    q = [_n(x) for x in texto.split() if _n(x)]
    for i in range(len(PAL) - len(q) + 1):
        if all(PAL[i + j][0] == q[j] for j in range(len(q))):
            return i
    raise KeyError(f"no está «{texto}» en el timeline ({_TLP})")


def W(texto, pal=None, n=0):
    """inicio de la palabra `pal` (n-ésima) dentro de la secuencia `texto`; sin pal = inicio de `texto`."""
    i = busca(texto)
    if pal is None:
        return PAL[i][1]
    L = len([x for x in texto.split() if _n(x)])
    hits = [k for k in range(i, i + L) if PAL[k][0].startswith(_n(pal))]
    return PAL[hits[n]][1]


def WE(texto, pal=None, n=0):
    i = busca(texto)
    L = len([x for x in texto.split() if _n(x)])
    if pal is None:
        return PAL[i + L - 1][2]
    hits = [k for k in range(i, i + L) if PAL[k][0].startswith(_n(pal))]
    return PAL[hits[n]][2]


LISTA, PLAN2D = {}, {}


def toma(nombre, g0, g1, capas, camara, plan2d=(), **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = dict(c)
        for k in ("t0", "t1", "t", "abre", "salta"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("enciende", "apaga"):
            if isinstance(c.get(k), list):
                c[k] = [None if x is None else round(x - g0, 3) for x in c[k]]
        for k in ("relieve", "pinturaK", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "brilloK", "oscuro", "zoom",
                  "focoK", "sat", "quema", "papel", "vineta", "densidad", "mezcla", "int"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        for k in ("niebla", "cielo", "relleno"):
            if isinstance(c.get(k), dict):
                c[k] = loc(c[k])
        if isinstance(c.get("bastones"), list):
            c["bastones"] = [loc(b) for b in c["bastones"]]
        return c
    for k in ("desenfoque", "noche"):
        if isinstance(EX.get(k), list):
            EX[k] = [[round(a - g0, 3), b] for a, b in EX[k]]
    EX.setdefault("fondo", "#07080a")
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]
    PLAN2D[nombre] = [dict(p) for p in plan2d]


def cam(t, u, v, dist, incl, giro=0, **kw):
    return dict(t=round(t, 3), u=u, v=v, dist=dist, incl=incl, giro=giro, **kw)


def circulo(c, ru, aspecto, n=28):
    """polígono circular en el mundo: radio ru en u; en v se corrige por la proporción del mapa (MAPA / D)."""
    return [[round(c[0] + ru * math.cos(a), 4), round(c[1] + ru * aspecto * math.sin(a), 4)]
            for a in (2 * math.pi * i / n for i in range(n))]


# ======================================================================= T1 · SHADOWS OF EVIL (intro_b, el gancho)
# «Y no es lo único. En Shadows of Evil, sin cuatro jugadores no hay final.»
# DIRECCIÓN (22-dic, Gavilán) — modo: mapa ORIGINAL (el mapa del ritual de Morg City que está colgado en el juego, con «RITUAL
#  SITES» y los 4 sitios tachados a mano) en penumbra noir + MINI 3D (velas) — sin losa: la toma vive de la luz.
#   «Y no es lo único»               → el mapa sale de lo oscuro (oscuro .6 → .35), cámara alta que baja despacio; se leen
#        las X rojas del propio mapa · 2D: cintilla de fuente
#   «En SHADOWS OF EVIL»             → 2D «SHADOWS OF EVIL · BLACK OPS III · 2015» sobre el letrero MORG CITY
#   ★ «sin CUATRO JUGADORES»         → sobre cada X del mapa brota una VELA con su sigilo rojo y se enciende, una por
#        palabra-golpe (4 en ≈ 1 s, en el sentido del reloj); su luz cálida baña el papel · 2D: placa «JUGADORES» con 4
#        siluetas que se encienden a la vez que su vela (principio 3: cada uno es un jugador)
#   ★ «NO hay final»                 → la vela más cercana da un estirón y se APAGA (hilo de humo) y su silueta cae en rojo;
#        en «FINAL» las otras tres mueren en dominó, los sigilos quedan en brasa y el mapa se hunde en la oscuridad
#        (principio 6: la regla actúa sobre el mapa; forma NUEVA en el canal) · 2D «SIN 4, NO HAY FINAL»
#   vuelta                           → queda el mapa ORIGINAL en penumbra (U4); empalma con la pegatina de Revelations.
_A1 = "Y no es lo único"
_B1 = "En Shadows of Evil, sin cuatro jugadores no hay final"
tY_1, tSh_1 = W(_A1), W(_B1, "shadows")
tCua_1, tJug_1, tJugE_1 = W(_B1, "cuatro"), W(_B1, "jugadores"), WE(_B1, "jugadores")
tNo_1, tHay_1, tFin_1, tFinE_1 = W(_B1, "no"), W(_B1, "hay"), W(_B1, "final"), WE(_B1, "final")
T1_G0, T1_G1 = round(tY_1 - .15, 3), round(tFinE_1 + .5, 3)
if not os.environ.get("CEE_TL"):                                 # ventanas pedidas por Tlacuache con el timeline real (22-dic)
    T1_G0, T1_G1 = 14.6, 21.6

_m = lambda x, y: [round(x / 2400, 4), round(y / 1800, 4)]       # px del mapa de Morg City (2400×1800) → u, v
RIT = [_m(970, 260), _m(2020, 1246), _m(1344, 1344), _m(370, 1336)]   # las 4 X del mapa, en el sentido del reloj (puntos.jpg)
CAE = 2                                                          # la primera que se apaga: la de abajo al centro (la más cercana)
_paso = max(.16, (tJugE_1 - tCua_1) / 4)
ENC_1 = [round(tCua_1 + i * _paso, 3) for i in range(4)]
APA_1 = [round(tHay_1 - .06 + j * .05, 3) for j in range(3)]   # las otras 3 mueren antes del corte (la llama tarda .22 s)
APAGA_1 = [None] * 4
APAGA_1[CAE] = round(tNo_1 - .05, 3)
for i, t in zip([k for k in range(4) if k != CAE], APA_1):
    APAGA_1[i] = t
LETRERO = _m(420, 175)                                           # el letrero «MORG CITY» del propio mapa

capas_T1 = [
    dict(tipo="mapa", textura=f"{R}/mapas/morg_city_mapa_bo3_orla.jpg", segs=64, relieve=0, orla=.25, orlaReal=True, falda="#07080a",
         oscuro=[[T1_G0, .16], [tSh_1 - .8, .1], [tCua_1, .17], [tNo_1, .22], [tFin_1 + .3, .45], [T1_G1, .5]]),
    dict(tipo="velas_ritual", t0=round(ENC_1[0] - .4, 3), puntos=RIT, enciende=ENC_1, apaga=APAGA_1, enderezar=.9, tam=4.2, sigiloTam=11, color="#ffb04a",
         sigilo=ROJO, ancla="vela", semilla=23,
         estrella="«sin CUATRO jugadores no hay FINAL» → 4 velas de ritual se encienden y una sola apagada apaga las demás → principio 6"),
    dict(tipo="luz", u=.5, v=.55, dy=18, color="#ffb070", dist=120, decae=.6,
         intensidad=[[T1_G0, 0], [ENC_1[0], 0], [ENC_1[-1] + .3, 60], [tNo_1, 60], [tFin_1 + .45, 0]]),
    dict(tipo="niebla", n=10, alto=3.0, tam=16, op=.2, color="#1b1714", semilla=5),
    dict(tipo="ambiente", niebla=dict(color="#0b0908", densidad=[[T1_G0, .004], [T1_G1, .005]]),
         relleno=dict(arriba="#b89a7a", abajo="#0a0806", int=[[T1_G0, .3], [T1_G1, .25]])),
]
cam_T1 = [                                               # lente largo (fov 24): las velas de los lados quedan de pie, no abiertas
    cam(T1_G0, .5, .5, 192, 66, -8, fov=24),             # el mapa entero, alto (las 4 X a la vista); deriva lenta desde el arranque
    cam(tSh_1, .5, .51, 176, 63, -4, fov=24),
    cam(tCua_1, .5, .52, 166, 58, -2, fov=24),           # baja a 58°: las velas se ven de pie, las cuatro en cuadro
    cam(tNo_1, .5, .55, 160, 56, 0, fov=24),            # se arrima un poco a la que se apaga (abajo al centro)
    cam(T1_G1, .5, .535, 163, 60, 2, fov=24),
]
plan_T1 = [
    dict(tipo="etiqueta", t0=tSh_1 - .05, t1=tCua_1 - .3, ancla="letrero", titulo="SHADOWS OF EVIL", sub="BLACK OPS III · 2015",
         color="ambar", lado="der"),
    dict(tipo="jugadores", t0=tCua_1 - .25, t1=T1_G1 + .3, n=4, titulo="JUGADORES", enciende=ENC_1,
         apaga=[round(a + .06, 3) for a in APAGA_1], texto="SIN 4, NO HAY FINAL"),   # la silueta cae cuando la llama ya murió
    dict(tipo="fuente", t0=tCua_1 - .25, t1=T1_G1 - .2, texto="MAPA: SHADOWS OF EVIL · BLACK OPS III"),
]
toma("T1", T1_G0, T1_G1, capas_T1, cam_T1, plan2d=plan_T1, sol=[-35, 55, 30], ambientacion=True, noche=.36, luz=.95,
     desenfoque=[[T1_G0, 7], [tCua_1, 7.5], [T1_G1, 7]], focoRango=.26,
     anclas=dict(letrero=[*LETRERO, .4]),
     estrella="«sin CUATRO jugadores no hay FINAL» → 4 velas de ritual se encienden y una sola apagada apaga las demás → principio 6")

# ======================================================================= T2 · ORIGINS (p18)
# «Número dieciocho. Origins. Para el final había que construir los cuatro bastones elementales, fuego, hielo, rayo y viento,
#  y mejorarlos todos. Cada bastón es una búsqueda aparte.»
# DIRECCIÓN (22-dic, Gavilán) — modo: mapa ORIGINAL (pergamino «115 Conversion Generator Locations» de Origins, BO2, con los
#  6 generadores a mano) en LOSA baja (≤ 1,6: no es 3D grande) + MINI 3D (bastones). Datos (wiki Elemental_Staffs y
#  115_Generator, leídos hoy): cada bastón entra al Crazy Place por SU túnel — fuego junto al spawn (Generador 1) camino al 3,
#  hielo junto a la iglesia (el Generador 6 está detrás de ella), viento junto al Generador 4, rayo junto al 5 — y los cuatro
#  se arman en la parte baja del Excavation Site (el centro del pergamino). Colores del juego: rojo, azul, amarillo, morado.
#   «Número dieciocho. ORIGINS.»     → el pergamino sale de la penumbra y sube en losa con filo ámbar (el cartel del puesto
#        y la pegatina son de efectos.py: esquina derecha y franja de abajo LIBRES)
#   «para el final había que CONSTRUIR» → en el Excavation Site (centro) se prende una luz ámbar con halo · 2D «EXCAVATION SITE · aquí se arman»
#   ★ «FUEGO, HIELO, RAYO y VIENTO»  → en cada palabra un bastón CAE y se CLAVA en la boca de su túnel (onda + polvo) y su
#        cristal vive con su elemento: brasas, escarcha que se abre, arcos eléctricos, espiral de viento (forma NUEVA) ·
#        2D: lista de 4 fichas de color que entran con cada palabra
#   «y MEJORARLOS todos»             → de cada bastón corre una ruta de su color al Excavation Site, que late · 2D ▲ en cada ficha
#   ★ «cada bastón es una BÚSQUEDA APARTE» → el pergamino se parte en 4 territorios teñidos del color de cada bastón
#        (principio 3: la escala del trabajo = 4 mapas dentro del mapa); la cámara se aleja para verlos todos
#   vuelta                           → la losa baja a ras; queda el pergamino ORIGINAL con los 4 bastones (U4).
_C2 = "Número dieciocho"
_D2 = "Para el final había que construir los cuatro bastones elementales"
_E2 = "fuego, hielo, rayo y viento, y mejorarlos todos"
_F2 = "Cada bastón es una búsqueda aparte"
tNum_2, tOri_2 = W(_C2), W("Origins")
tCons_2, tCua_2 = W(_D2, "construir"), W(_D2, "cuatro")
tFue_2, tHie_2, tRay_2, tVie_2 = W(_E2, "fuego"), W(_E2, "hielo"), W(_E2, "rayo"), W(_E2, "viento")
tMej_2, tTod_2 = W(_E2, "mejorarlos"), WE(_E2, "todos")
tCada_2, tBus_2, tApaE_2 = W(_F2), W(_F2, "busqueda"), WE(_F2, "aparte")
T2_G0, T2_G1 = round(tNum_2 - .15, 3), round(tApaE_2 + .5, 3)
if not os.environ.get("CEE_TL"):
    T2_G0, T2_G1 = 157.8, 171.8

_o = lambda x, y: [round(x / 1024, 4), round(y / 512, 4)]       # px del pergamino (1024×512; el _4k es ×4 exacto) → u, v
ASP = 2.0                                                        # MAPA / D (100 / 50)
EXC = _o(455, 215)                                               # Excavation Site (el círculo del centro)
BAST = [  # (nombre, palabra, sitio, elemento, color 3D, color 2D)
    ("FUEGO", tFue_2, _o(800, 365), "fuego", "#ff5a1f", "fuego"),
    ("HIELO", tHie_2, _o(235, 248), "hielo", "#4fb2ff", "hielo2"),
    ("RAYO", tRay_2, _o(425, 84), "rayo", "#b066ff", "rayo"),
    ("VIENTO", tVie_2, _o(515, 370), "viento", "#f2cc40", "viento"),
]
LOSA2 = [[.006, .008], [.994, .008], [.994, .992], [.006, .992]]
EL2 = 1.4

capas_T2 = [
    dict(tipo="mapa", textura=f"{R}/mapas/origins_mapa_bo2_4k_orla.jpg", segs=64, relieve=0, orla=.25, orlaReal=True, falda="#07080a",
         oscuro=[[T2_G0, .45], [tOri_2, .45], [tOri_2 + .7, .82], [tApaE_2 - .1, .82], [T2_G1, .3]]),   # el suelo se apaga bajo la losa (sin doble)
    dict(tipo="losa", poligono=LOSA2, textura=f"{R}/mapas/origins_mapa_bo2_4k.jpg", tinteK=.02, grosor=.22, canto="#3a2c1c",
         elev=[[T2_G0, 0], [tOri_2 - .1, 0], [tOri_2 + .7, EL2], [tApaE_2 - .1, EL2], [T2_G1 - .05, 0]],
         brillo=AMBAR, brilloAncho=1.0),
    dict(tipo="luz", u=EXC[0], v=EXC[1], dy=3, color=AMBAR, dist=30, decae=1.4, t0=tCons_2, halo="rgba(255,214,130,.95)",
         halo2="rgba(242,177,52,0)", haloTam=14, haloMax=90,
         intensidad=[[tCons_2 - .1, 0], [tCons_2 + .3, 50], [tFue_2, 25], [tMej_2 + .5, 90], [tCada_2, 30], [T2_G1, 20]]),
]
capas_T2.append(dict(tipo="baston_elemental", t0=round(BAST[0][1] + .12, 3), dur=.4, cae=14, alto=8.5, inclina=0, enderezar=.9, semilla=61,
                     bastones=[dict(u=uv[0], v=uv[1], t0=round(tw + .12, 3), elemento=el, color=col, ancla="b" + str(i))
                               for i, (nom, tw, uv, el, col, _c2) in enumerate(BAST)],
                     estrella="«fuego, hielo, rayo y viento» → cada bastón cae y se clava en la boca de su túnel con su elemento vivo → principio 6"))
for i, (nom, tw, uv, el, col, _c2) in enumerate(BAST):
    capas_T2.append(dict(tipo="ruta", ruta=[uv, [round((uv[0] + EXC[0]) / 2, 4), round((uv[1] + EXC[1]) / 2 + .03, 4)], EXC],
                         t0=round(tMej_2 + i * .08, 3), dur=.7, color=col, borde="#1b140c", ancho=.38, guion=1.1, hueco=.6,
                         puntaColor="rgba(255,240,200,1)", op=[[tMej_2, 1], [tCada_2 + .2, 1], [tCada_2 + .6, .35]]))
    capas_T2.append(dict(tipo="region", poligono=circulo(uv, min(.064, (uv[1] - .03) / ASP), ASP, 32), color=col, borde=col, opMax=.09, segs=40,
                         t0=round(tCada_2 + i * .12, 3), op=[[tCada_2 + i * .12 - .05, 0], [tCada_2 + i * .12 + .3, 1], [T2_G1, .8]]))
capas_T2 += [
    dict(tipo="polvo", t0=round(tOri_2 + .15, 3), dur=1.0, area=[0, 0, 1, 1], n=90, trozos=14, tam=1.2, vel=.9, sube=-.4,
         color="#a89a80", semilla=11),
    dict(tipo="ambiente", niebla=dict(color="#16130e", densidad=[[T2_G0, .004], [T2_G1, .004]]),
         relleno=dict(arriba="#e6d6b4", abajo="#15110c", int=.5)),
]
cam_T2 = [
    cam(T2_G0, .52, .5, 142, 66, 4, fov=26),                     # el pergamino entero, alto (el cartel tapa la franja de abajo)
    cam(tOri_2 + .5, .52, .52, 131, 62, 2, fov=26),
    cam(tCons_2, .49, .5, 109, 58, -1, fov=26),                   # al Excavation Site
    cam(tFue_2, .5, .5, 117, 56, -2, fov=26),                    # ve los 4 túneles (fuego a la derecha, hielo a la izquierda)
    cam(tVie_2 + .4, .49, .425, 123, 57, -3, fov=26),
    cam(tMej_2 + .5, .49, .43, 117, 58, -2, fov=26),
    cam(tBus_2, .5, .45, 130, 62, 1, fov=26),                      # se aleja: los 4 territorios
    cam(T2_G1, .5, .46, 135, 63, 1, fov=26),
]
plan_T2 = [
    dict(tipo="etiqueta", t0=tCons_2 - .05, t1=tFue_2 + .1, ancla="exc", titulo="EXCAVATION SITE", sub="aquí se arman los cuatro",
         color="ambar", lado="arriba"),
    dict(tipo="lista", t0=tCua_2 - .1, t1=T2_G1 - .05, y=.16, titulo="BASTONES ELEMENTALES",
         items=[[b[0], b[5]] for b in BAST], entra=[round(b[1] + .05, 3) for b in BAST], marca=tMej_2 + .1),
    dict(tipo="fuente", t0=T2_G0 + .3, t1=T2_G1 - .2, texto="MAPA: ORIGINS · BLACK OPS II"),
]
toma("T2", T2_G0, T2_G1, capas_T2, cam_T2, plan2d=plan_T2, sol=[35, 60, -25], ambientacion=True, noche=.3, luz=1.0,
     desenfoque=[[T2_G0, 7], [tFue_2, 7.5], [T2_G1, 7]], focoRango=.28,
     anclas=dict(exc=[*EXC, EL2 + .5]),
     estrella="«fuego, hielo, rayo y viento» → cada bastón cae y se clava en la boca de su túnel con su elemento vivo → principio 6")

# ======================================================================= salida
json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
json.dump(PLAN2D, open(os.path.join(AQUI, "tomas", "_plan2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
EV = {"_tiempos": "global"}
for n, piezas in PLAN2D.items():
    ev = []
    for q in piezas:
        if q["tipo"] == "fuente":
            continue
        ev.append([round(q["t0"], 2), f'{q["tipo"]} {q.get("titulo", "")}'.strip()])
        for k in ("enciende", "apaga", "entra"):
            for x in q.get(k, []) or []:
                if x is not None:
                    ev.append([round(x, 2), f'{q["tipo"]} {k}'])
        if q.get("marca") is not None:
            ev.append([round(q["marca"], 2), f'{q["tipo"]} marca'])
    EV[n] = sorted(ev)
json.dump(EV, open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({k: [round(a, 2), round(b, 2), round(b - a, 2)] for k, (a, b) in LISTA.items()})
