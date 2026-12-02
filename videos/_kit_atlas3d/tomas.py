# -*- coding: utf-8 -*-
"""Tomas 3D de la prueba del kit ATLAS 3D, v2 (2-dic-2026): «¿Por qué Villa del Lago vive bajo asedio?».

Voz del canal (Remy Eleven, voz/frases.json); arranques de cada frase en montaje.INICIOS. Aquí todo se escribe en SEGUNDOS
GLOBALES del video y `toma()` lo pasa a tiempo local de cada toma. Línea de tiempo:
  A intro       0.0 –  8.9  escritorio → MOSAICO de mapas de zona → suben Elwynn y Crestagrana (polvo) → cenital sobre Crestagrana
  B crestagrana 8.9 – 39.0  (empalme exacto con A) el relieve crece con polvo; Villa del Lago con sus edificios reales; Solomon;
                            orcos desde las Estepas; Petravista; Gath'Ilzogg; gnolls Pielsombra; Morganth en la Torre de Ilgalar;
                            al final vuelve a cenital y el relieve se aplana (empalme con C)
  C cartas     39.0 – 51.4  mosaico: suben Poniente y el Ocaso, flechas 3D con las cartas, los dos dicen que no y se hunden
  D corte      51.4 – 59.0  la montaña Roca Negra en corte: orcos abajo, Vuelo Negro arriba
  E bolvar     59.0 – 68.3  Elwynn con la Ventormenta del juego; Bolvar y su estandarte; un dragón cruza: «Lo era»
  F final      68.3 – 80.5  Crestagrana de noche con todo a la vez
Sin fantasmas, siluetas ni brillos: todos los modelos con sus texturas del juego (wow.export, WoW Forever 1.60).
"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
R = "/videos/_kit_atlas3d"
WX = R + "/wx"
NPC = WX + "/npc_ok/"
GRUNT, GATH, SOLOMON, MORGANTH, BOLVAR = (NPC + n + ".glb" for n in ("grunt", "gath", "solomon", "morganth", "bolvar"))
GNOLL = WX + "/creature/gnoll/gnoll_shadowhidegnollwhelpskin.glb"
DRAGON = WX + "/creature/dragonwhelp/dragonwhelpskinblack.glb"
EDIF = WX + "/world/wmo/azeroth/buildings/"
KEEP, TORRE_M, STORMWIND = EDIF + "big_keep/big_keep.glb", EDIF + "redridge_magetower/redridge_magetower.glb", EDIF + "stormwind/stormwind.glb"
CREST = dict(tipo="mapa", textura=R + "/mapas/crestagrana_4k.jpg", altura=R + "/mapas/crestagrana_alt.png", segs=520)
MOS = dict(tipo="mapa", textura=R + "/mapas/mosaico_8k.jpg", segs=160, relieve=0)
ELW_MAPA = dict(tipo="mapa", textura=R + "/mapas/zonas4k/elwynn.jpg", segs=160, relieve=0)
W, H = 1920, 1080
CORTES = {"A": (0.0, 8.9), "B": (8.9, 39.0), "C": (39.0, 51.4), "D": (51.4, 59.0), "E": (59.0, 68.3), "F": (68.3, 80.5)}

# --- mosaico: rectángulo de cada zona y sus contornos (nucleo/atlas3d/mosaico.py)
MO = json.load(open(os.path.join(AQUI, "mapas", "mosaico_8k.json")))
RECT, POL = MO["rect_uv"], MO["poligonos"]


def en(zona, lu, lv):
    """punto (lu, lv) del mapa de la zona → uv del mosaico."""
    u0, v0, u1, v1 = RECT[zona]
    return [round(u0 + lu * (u1 - u0), 4), round(v0 + lv * (v1 - v0), 4)]


ESC_CREST = 1 / (RECT["crestagrana"][2] - RECT["crestagrana"][0])        # 1 unidad del mosaico = ESC unidades de Crestagrana
CEN_CREST = en("crestagrana", .5, .5)
D_EMPALME = 20.0                                                          # distancia de la cenital del empalme (mosaico)
TOPE_CREST = 3.6                                                          # altura de la cara de la losa de Crestagrana
CENITAL_A = dict(u=CEN_CREST[0], v=CEN_CREST[1], y=TOPE_CREST, dist=D_EMPALME, incl=89, giro=0, fov=35)
CENITAL_B = dict(u=.5, v=.5, y=0, dist=round(D_EMPALME * ESC_CREST, 2), incl=89, giro=0, fov=35)
LAGO_M, CENTINELA_M, OSCURA_M = en("crestagrana", .26, .43), en("poniente", .55, .50), en("ocaso", .75, .45)

# --- Crestagrana (uv del mapa de la zona)
FAROLES = [[0.02, 0.67], [0.09, 0.69], [0.15, 0.70], [0.23, 0.71], [0.29, 0.64], [0.325, 0.55], [0.33, 0.50], [0.30, 0.47]]
RUTA_ORCOS = [[0.62, 0.0], [0.645, 0.12], [0.67, 0.26], [0.69, 0.38], [0.672, 0.505]]
PETRAVISTA = [[0.62, 0.48], [0.70, 0.44], [0.75, 0.52], [0.74, 0.62], [0.66, 0.64], [0.61, 0.57]]
PIELSOMBRA = [[0.74, 0.40], [0.85, 0.37], [0.91, 0.47], [0.87, 0.58], [0.77, 0.58], [0.72, 0.48]]
GNOLLS = [(0.770, 0.452, "Ready1H"), (0.822, 0.452, "Stand"), (0.818, 0.530, "Attack1H"), (0.772, 0.528, "Stand")]
TORRE = (0.795, 0.478)
ARB_N = [[0.12, 0.30], [0.40, 0.29], [0.43, 0.40], [0.37, 0.43], [0.16, 0.44]]
ARB_S = [[0.04, 0.60], [0.30, 0.60], [0.42, 0.66], [0.40, 0.78], [0.06, 0.80]]
PUEBLO = [[0.19, 0.36], [0.35, 0.36], [0.35, 0.47], [0.19, 0.47]]
CAMINO_S = [[0.0, 0.665], [0.35, 0.665], [0.35, 0.735], [0.0, 0.735]]
# Villa del Lago con los edificios del juego (prueba render/prueba/a3d_prueba_lago_03.50.jpg)
CASAS = [("redridge_townhall/redridge_townhall", .245, .405, 3.4, 20), ("redridge_inn/redridge_inn", .268, .44, 3.0, -15),
         ("chapel/redridgechapel", .292, .418, 2.4, 10), ("redridge_blacksmith/redridge_blacksmith", .226, .432, 2.2, 30),
         ("redridge_humantwostory/redridge_humantwostory", .21, .455, 2.0, 0), ("redridge_stable/redridge_stable", .24, .458, 2.0, 40),
         ("redridge_human_farm/redridge_human_farm", .31, .445, 2.2, -30)]
KEEP_UV = (0.672, 0.548)               # el Fuerte de Petravista va ARRIBA del cerro, donde lo dibuja el mapa del juego
GATH_UV = (0.682, 0.592)               # Gath delante del portón, en la misma explanada
MUNDO = True                           # v4: Crestagrana REAL (wow.export) en la toma B; False = el mapa de papel con relieve
SOLOMON_UV = (.255, .468)
if MUNDO:                              # claros reales (render/_W/grid*.jpg): frente al portón, alrededor de la torre, ayuntamiento
    GATH_UV = (0.683, 0.613)
    GNOLLS = [(0.775, 0.418, "Ready1H"), (0.797, 0.416, "Stand"), (0.806, 0.509, "Attack1H"), (0.784, 0.513, "Stand")]
    SOLOMON_UV = (.287, .463)
# explanadas: cima del cerro del fuerte + una por casa de Villa del Lago (si no, la ladera las entierra)
CREST["aplanar"] = [[0.674, 0.562, 3.6]] + [[u, v, round(an * .62, 2)] for _, u, v, an, _ in CASAS]


def toma(letra, nombre, capas, camara, **E):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo (t0, t1, claves [[t, x]], camina, cámara)."""
    g0, g1 = CORTES[letra]

    def loc(c):
        c = dict(c)
        for k in ("t0", "t1", "t"):
            if k in c and isinstance(c[k], (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "zoom", "oscuro"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        if c.get("camina"):
            c["camina"] = [[round(a - g0, 3), u, v] for a, u, v in c["camina"]]
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        return c
    for k in ("noche",):
        if isinstance(E.get(k), list):
            E[k] = [[round(a - g0, 3), b] for a, b in E[k]]
    E.update(ancho=W, alto=H, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(E, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=t0, dur=dur, **kw)


def casas(t0=None, paso=.15):
    out = []
    for i, (ruta, u, v, an, gi) in enumerate(CASAS):
        c = dict(tipo="modelo", gltf=EDIF + ruta + ".glb", u=u, v=v, ancho=an, giro=gi, mancha=False, hunde=.15)
        if t0 is not None:
            c.update(t0=t0 + i * paso, entra="crece", durEntra=.55)
        out.append(c)
    return out


def marcha(n, t0, t1, ruta, desfase=.5, lado=.012, **kw):
    """n orcos (grunt con su textura) que bajan por la ruta en fila de a dos, escalonados; terminan en sitios distintos."""
    out, alto = [], kw.pop("alto", 1.6)
    for i in range(n):
        a = t0 + (i // 2) * desfase + (i % 2) * .2
        dl = (i % 2 - .5) * lado + (i // 2) * .004
        r = [[u + dl, v - (i // 2) * .012 * (j / (len(ruta) - 1))] for j, (u, v) in enumerate(ruta)]
        k = [[a + (t1 - t0) * j / (len(ruta) - 1), u, v] for j, (u, v) in enumerate(r)]
        out.append(dict(tipo="modelo", gltf=GRUNT, u=r[0][0], v=r[0][1], anim="Walk", camina=k, t0=a, alto=alto, giro=200, **kw))
    return out


# ============================================================ A · escritorio → mosaico → losas → cenital sobre Crestagrana
capasA = [dict(tipo="escritorio"),
          dict(MOS, gris=[[2.4, 0], [3.3, .5]], falda=False),
          dict(tipo="vela", u=1.09, v=0.86, escala=3.2, intensidad=[[0, 260], [3.0, 260], [5.0, 60]]),
          dict(tipo="losa", poligono=POL["elwynn"], tinteK=.03, grosor=1.0, elev=[[2.6, 0], [3.5, 1.6]], sale=[[2.5, 0], [3.0, 1]],
               op=[[2.5, 0], [2.7, 1]], ancla="elwynn"),
          dict(tipo="losa", poligono=POL["crestagrana"], tinteK=.03, grosor=1.0, elev=[[4.0, 0], [4.9, 2.6]], sale=[[3.9, 0], [4.4, 1]],
               op=[[3.9, 0], [4.1, 1]], ancla="crestagrana"),
          polvo(2.6, .9, poligono=POL["elwynn"], n=70, trozos=26, tam=2.4, vel=2.2, sube=1.6, semilla=3),
          polvo(4.0, .9, poligono=POL["crestagrana"], n=70, trozos=30, tam=2.2, vel=2.0, sube=1.8, semilla=7, colorTierra="#5a2e1a")]
camA = [dict(t=0, u=.52, v=.6, dist=150, incl=30, giro=-26),
        dict(t=2.4, u=.47, v=.52, dist=88, incl=52, giro=-10),
        dict(t=4.4, u=.58, v=.48, dist=62, incl=58, giro=-4),
        dict(t=6.6, u=CEN_CREST[0] - .02, v=CEN_CREST[1] + .01, y=TOPE_CREST, dist=34, incl=74, giro=-1),
        dict(t=8.2, **CENITAL_A), dict(t=8.9, **CENITAL_A)]
toma("A", "A_intro", capasA, camA, fondo="#120d08", sol=[-60, 90, 40], noche=[[0, .45], [2.0, .45], [3.6, 0]])

# ============================================================ B · Crestagrana
capasB = [dict(CREST, relieve=[[8.9, 0], [9.2, 0], [11.6, 6.5], [37.4, 6.5], [38.9, 0]]),
          polvo(9.2, 2.2, area=[0.04, 0.04, 0.96, 0.96], n=150, trozos=50, tam=3.2, vel=1.4, sube=2.4, vida=2.2, semilla=21,
                colorTierra="#5a2e1a"),
          dict(tipo="arboles", poligono=ARB_N, n=110, semilla=4, crecer=[10.6, 12.6], color="#b4642a", tam=.42, huecos=[PUEBLO]),
          dict(tipo="arboles", poligono=ARB_S, n=150, semilla=9, crecer=[10.9, 12.9], color="#a8582a", tam=.42, huecos=[CAMINO_S]),
          dict(tipo="luces", ruta=FAROLES, t0=13.0, dur=2.6, tam=.9)]
capasB += casas(t0=11.2)
capasB += [polvo(11.2, 1.3, area=[0.20, 0.39, 0.32, 0.47], n=60, trozos=18, tam=1.2, vel=.8, sube=.9, vida=1.6, semilla=5),
           dict(tipo="modelo", gltf=SOLOMON, u=SOLOMON_UV[0], v=SOLOMON_UV[1], alto=1.2, anim="EmoteTalk", giro=-95, t0=11.9, entra="sube", ancla="solomon"),
           # Petravista y la Torre de Ilgalar ya están (los orcos se quedan con el fuerte; el brujo vive en la torre)
           dict(tipo="modelo", gltf=KEEP, u=KEEP_UV[0], v=KEEP_UV[1], ancho=4.6, giro=-20, mancha=False, hunde=.2, tono="#9a8c78"),
           dict(tipo="modelo", gltf=TORRE_M, u=TORRE[0], v=TORRE[1], ancho=2.6, giro=30, mancha=False, hunde=.15),
           dict(tipo="flecha", de=[0.62, 0.02], a=[0.67, 0.50], t0=19.9, dur=1.6, ancho=1.3, dy=1.6, arco=2.4, color="#c62a1e",
                borde="#3b0b06", brillo="#ff8a6a", op=[[25.0, 1], [26.0, 0]]),
           dict(tipo="region", poligono=PETRAVISTA, color="#c3271c", borde="#ff8a5c", op=[[23.4, 0], [24.2, 1], [25.6, 1], [26.3, 0]], elev=[[23.4, 0], [24.4, .08]],
                opMax=.2, ancla="petravista"),
           dict(tipo="bandera", u=.652, v=.545, alto=2.6, t0=23.9, emblema="montana", giro=30, dy=[[23.9, -2.8], [24.6, 0]]),
           dict(tipo="bandera", u=.695, v=.575, alto=2.2, t0=24.3, emblema="montana", giro=10, dy=[[24.3, -2.4], [25.0, 0]]),
           polvo(23.9, .8, u=KEEP_UV[0], v=KEEP_UV[1], radio=.03, n=30, trozos=10, tam=1.0, vel=.8, sube=.8, semilla=8)]
capasB += marcha(6, 20.0, 24.4, RUTA_ORCOS, **({"alto": 2.1, "lado": .016} if MUNDO else {}))
capasB += [dict(tipo="modelo", gltf=GATH, u=GATH_UV[0], v=GATH_UV[1], alto=1.75, anim="EmoteRoar", giro=-78 if MUNDO else -66, t0=26.6, entra="sube", aro="#e0402a",
                ancla="gath"),
           polvo(26.6, .5, u=GATH_UV[0], v=GATH_UV[1], radio=.008, n=26, trozos=0, tam=.8, vel=.7, sube=.6, semilla=12),
           dict(tipo="region", poligono=PIELSOMBRA, color="#8a4cff", borde="#d8b8ff", op=[[32.4, 0], [33.2, 1], [34.9, 1], [35.5, 0]], elev=[[32.4, 0], [33.4, .08]],
                ancla="pielsombra", opMax=.15)]
for i, (u, v, an) in enumerate(GNOLLS):
    t0 = 31.5 + i * .3
    capasB += [dict(tipo="modelo", gltf=GNOLL, u=u, v=v, alto=1.45 if MUNDO else 1.15, anim=an, giro=-60 + (i - 1.5) * 25, t0=t0, entra="sube", ancla=f"gnoll{i}"),
               polvo(t0, .4, u=u, v=v, radio=.006, n=16, trozos=0, tam=.6, vel=.6, sube=.5, semilla=30 + i),
               dict(tipo="ruta", ruta=[[TORRE[0], TORRE[1] + .02], [u, v]], t0=37.1 + i * .2, dur=.6, color="#b98cff", borde="#2a0d4a",
                    ancho=.14, guion=.4, hueco=.3, punta=False, dy=1.0)]
capasB += [dict(tipo="modelo", gltf=MORGANTH, u=TORRE[0], v=TORRE[1] + .024, alto=1.25, anim="ChannelCastDirected", giro=-50, t0=35.6,
                entra="sube", aro="#b98cff", ancla="morganth"),
           polvo(35.6, .5, u=TORRE[0], v=TORRE[1] + .024, radio=.007, n=24, trozos=0, tam=.9, vel=.6, sube=.9, color="#8f78b8", semilla=41)]
camB = [dict(t=8.9, **CENITAL_B),
        dict(t=10.4, u=.42, v=.48, dist=50, incl=62, giro=-10),
        dict(t=12.0, u=.258, v=.445, y=4.6, dist=12.5, incl=32, giro=-18),
        dict(t=16.8, u=.256, v=.452, y=4.7, dist=9.5, incl=27, giro=-38),
        dict(t=18.8, u=.56, v=.26, dist=46, incl=50, giro=-4),
        dict(t=21.5, u=.645, v=.32, dist=38, incl=46, giro=8),
        dict(t=24.0, u=.672, v=.555, y=6.0, dist=20, incl=36, giro=16),
        dict(t=26.4, u=.680, v=.585, y=6.2, dist=9.5, incl=38, giro=22),
        dict(t=30.0, u=.680, v=.586, y=6.2, dist=8.5, incl=34, giro=36),
        dict(t=31.8, u=.785, v=.49, dist=19, incl=36, giro=30),
        dict(t=35.4, u=.795, v=.497, y=4.9, dist=12.5, incl=26, giro=40),
        dict(t=37.4, u=.79, v=.49, y=4.2, dist=15, incl=30, giro=46),
        dict(t=38.9, **CENITAL_B), dict(t=39.0, **CENITAL_B)]
# --- MUNDO REAL (2-dic, v4): Crestagrana exportada de wow.export (12 casillas, nucleo/atlas3d/mundo_glb.py) con sus
# edificios, árboles y agua. El marco = WorldMapArea de la zona, así el mundo cae EXACTO sobre el mapa de papel: las mismas
# u,v sirven para los dos. Sobran las casas, el fuerte, la torre, los árboles y los faroles hechos a mano.
MARCO_CREST = [-1570.83, -3741.67, -8575, -10022.92]
MUNDO_CREST = dict(tipo="mundo", gltf=WX + "/mundo/crestagrana.glb", marco=MARCO_CREST)
if MUNDO:
    def _sobra(c):
        return c.get("tipo") in ("arboles", "luces", "mapa") or (c.get("tipo") == "modelo" and c.get("gltf", "").startswith(EDIF))
    capasB = [dict(tipo="mapa", textura=CREST["textura"], segs=100, relieve=0, op=[[9.6, 1], [10.8, 0], [37.8, 0], [38.7, 1]]),
              dict(MUNDO_CREST, relieve=[[8.9, .002], [9.3, .002], [11.8, 1], [37.4, 1], [38.9, .002]],
                   op=[[9.3, 0], [10.4, 1], [38.0, 1], [38.8, 0]])] + [c for c in capasB if not _sobra(c)]
    # sin `y`: la cámara mira al suelo real (sueloSuave); más inclinada para ver entre los árboles y las montañas
    camB = [dict(t=8.9, **CENITAL_B),
            dict(t=10.4, u=.42, v=.48, dist=50, incl=62, giro=-10),
            dict(t=12.0, u=.288, v=.458, dist=9, incl=30, giro=-18),
            dict(t=16.8, u=.287, v=.463, dist=7, incl=26, giro=-30), dict(t=17.5, u=.287, v=.463, dist=7.5, incl=28, giro=-28),
            dict(t=18.8, u=.62, v=.09, dist=19, incl=70, giro=-4),         # sigue a los orcos desde arriba: las crestas
            dict(t=21.6, u=.645, v=.14, dist=16, incl=70, giro=4),          # reales los tapan si la cámara va baja
            dict(t=23.0, u=.672, v=.33, dist=18, incl=62, giro=10),
            dict(t=24.0, u=.68, v=.56, dist=20, incl=40, giro=16),
            dict(t=26.4, u=.683, v=.613, sobre=.9, dist=9, incl=34, giro=12),
            dict(t=30.0, u=.683, v=.613, sobre=.9, dist=8, incl=30, giro=26),
            dict(t=31.8, u=.79, v=.465, dist=16, incl=55, giro=30),
            dict(t=35.4, u=.797, v=.495, dist=10, incl=40, giro=40),
            dict(t=37.4, u=.79, v=.47, dist=15, incl=45, giro=46),
            dict(t=38.9, **CENITAL_B), dict(t=39.0, **CENITAL_B)]
toma("B", "B_crestagrana", capasB, camB, sol=[-50, 60, 20], noche=[[8.9, 0], [14.0, 0], [18.0, .3], [38.0, .3], [38.9, 0]],
     anclas=dict(lago=[0.262, 0.40, 3.2], estepas=[0.66, 0.05, 2]))

# ============================================================ C · las cartas: Poniente y el Ocaso
capasC = [dict(MOS, gris=.5),
          dict(tipo="losa", poligono=POL["crestagrana"], tinteK=.03, grosor=1.0, elev=2.6, ancla="crestagrana"),
          dict(tipo="losa", poligono=POL["poniente"], tinteK=.03, grosor=1.0, elev=[[42.5, 0], [43.3, 1.8], [47.9, 1.8], [48.8, .2]],
               sale=[[42.4, 0], [42.9, 1]], gris=[[47.9, 0], [48.8, .55]], ancla="poniente"),
          dict(tipo="losa", poligono=POL["ocaso"], tinteK=.03, grosor=1.0, elev=[[44.0, 0], [44.8, 1.8], [48.1, 1.8], [49.0, .2]],
               sale=[[43.9, 0], [44.4, 1]], gris=[[48.1, 0], [49.0, .55]], ancla="ocaso"),
          polvo(42.5, .8, poligono=POL["poniente"], n=60, trozos=22, tam=2.2, vel=1.8, sube=1.5, semilla=51),
          polvo(44.0, .8, poligono=POL["ocaso"], n=60, trozos=22, tam=2.2, vel=1.8, sube=1.5, semilla=52),
          polvo(47.9, 1.0, poligono=POL["poniente"], n=40, trozos=0, tam=2.0, vel=1.2, sube=.8, semilla=53, op=.6),
          polvo(48.1, 1.0, poligono=POL["ocaso"], n=40, trozos=0, tam=2.0, vel=1.2, sube=.8, semilla=54, op=.6),
          dict(tipo="flecha", de=LAGO_M, a=CENTINELA_M, t0=42.2, dur=1.3, ancho=1.5, dy=4.2, arco=3.2, curva=.12,
               op=[[46.9, 1], [47.8, .25]]),
          dict(tipo="flecha", de=LAGO_M, a=OSCURA_M, t0=43.8, dur=1.1, ancho=1.5, dy=4.2, arco=2.6, curva=-.15,
               op=[[47.1, 1], [48.0, .25]])]
camC = [dict(t=39.0, **CENITAL_A),
        dict(t=40.6, u=.66, v=.56, y=2.2, dist=44, incl=68, giro=-6),
        dict(t=42.4, u=.54, v=.61, dist=62, incl=57, giro=-8),
        dict(t=45.2, u=.51, v=.635, dist=66, incl=54, giro=-3),
        dict(t=51.4, u=.52, v=.635, dist=72, incl=58, giro=5)]
toma("C", "C_cartas", capasC, camC, sol=[-40, 80, 30],
     anclas=dict(lago=[LAGO_M[0], LAGO_M[1], TOPE_CREST + .4], centinela=[CENTINELA_M[0], CENTINELA_M[1], 3.2],
                 oscura=[OSCURA_M[0], OSCURA_M[1], 3.2]))

# ============================================================ D · corte de la montaña Roca Negra
MONTANA = [[-80, -6], [80, -6], [80, 0], [58, 9], [44, 21], [32, 36], [20, 47], [10, 60], [2, 52], [-8, 57], [-22, 42], [-34, 31],
           [-48, 19], [-62, 9], [-80, 0]]
BAJA = [[-40, 4], [24, 4], [28, 8], [26, 16], [10, 18.5], [-20, 17.5], [-38, 13]]
ALTA = [[-16, 30], [16, 30], [19, 36], [10, 43.5], [-6, 44], [-16, 38]]
capasD = [dict(tipo="corte", montana=MONTANA, camaras=[BAJA, ALTA], profundo=14, cara="#6e5236",
               vigas=[[-30, 4, 10], [-12, 4, 11], [6, 4, 11], [-8, 30, 9], [8, 30, 9]],
               faroles=[[-34, 10], [-20, 12], [-3, 12.5], [14, 12], [-11, 37], [12, 37]]),
          dict(tipo="luz", color="#a060ff", xyz=[0, 37, -4], dist=70, intensidad=[[51.4, 0], [54.4, 0], [56.4, 80], [59.0, 100]],
               halo="rgba(190,140,255,1)", haloTam=28, haloMax=140),
          dict(tipo="luz", color="#ffb060", xyz=[-10, 12, 2], dist=60, intensidad=170),
          dict(tipo="luz", color="#e6e0ff", xyz=[0, 40, 6], dist=40, intensidad=[[51.4, 0], [54.4, 0], [55.4, 75]])]
for i, x in enumerate([-31, -22, -13, -4, 5]):
    capasD.append(dict(tipo="modelo", gltf=GRUNT if i != 2 else GATH, xyz=[x, 4, -7], suelo=4, alto=8.5,
                       anim=["Ready1H", "Stand", "EmoteRoar", "Stand", "Ready1H"][i], giro=-62 if i < 3 else -118, mancha=False,
                       t0=51.4 + i * .12, entra="sube"))
for i, (x, y, z) in enumerate([(-7, 33.5, -7), (5, 34.8, -6.5), (-1, 37.2, -9.5)]):
    capasD.append(dict(tipo="modelo", gltf=DRAGON, xyz=[x, y, z], suelo=30, alto=4.4, anim="Fly", giro=[60, -50, 10][i] - 90,
                       t0=54.4 + i * .3, entra="escala", vuela=[.55, 2.0], fase=i * 1.7, ancla=f"dragon{i}"))
camD = [dict(t=51.4, u=.47, v=.5, y=24, dist=118, incl=6, giro=0),
        dict(t=54.2, u=.43, v=.5, y=11, dist=40, incl=3, giro=-4),
        dict(t=56.6, u=.5, v=.5, y=36, dist=34, incl=2, giro=3),
        dict(t=59.0, u=.5, v=.5, y=30, dist=54, incl=3, giro=0)]
toma("D", "D_corte", capasD, camD, fondo="#0d0a08", sol=[30, 60, 90], luz=.9, noche=.2,
     anclasXYZ=dict(orcos=[-13, 15, -7], dragones=[-1, 44, -7], cima=[10, 61, 0]))

# ============================================================ E · Bolvar en Ventormenta (mapa de Elwynn)
SW = (0.20, 0.30)
BOL = (0.300, 0.420)
capasE = [dict(ELW_MAPA),
          dict(tipo="modelo", gltf=STORMWIND, u=SW[0], v=SW[1], ancho=26, giro=0, mancha=False, t0=59.0),
          dict(tipo="bandera", u=BOL[0] - .012, v=BOL[1] - .01, alto=3.6, t0=60.4, color="#1f3f8f", emblema="leon", giro=20,
               dy=[[60.4, -3.8], [61.3, 0]]),
          polvo(60.4, .5, u=BOL[0] - .012, v=BOL[1] - .01, radio=.006, n=18, trozos=0, tam=.8, vel=.6, sube=.6, semilla=61),
          dict(tipo="modelo", gltf=BOLVAR, u=BOL[0], v=BOL[1], alto=2.2, anim="EmoteTalk", giro=-125, t0=59.0, t1=64.9, ancla="bolvar"),
          dict(tipo="modelo", gltf=BOLVAR, u=BOL[0], v=BOL[1], alto=2.2, anim="EmoteNo", giro=-125, t0=64.9, t1=66.6),
          dict(tipo="modelo", gltf=BOLVAR, u=BOL[0], v=BOL[1], alto=2.2, anim="Stand", giro=-125, t0=66.6),
          # el que «no es posible»: un dragón negro cruza sobre la ciudad
          dict(tipo="modelo", gltf=DRAGON, u=.05, v=.18, dy=7, alto=3.0, anim="Fly", t0=66.2, vel=1.2,
               camina=[[66.2, .02, .16], [68.3, .44, .58]], mancha=1.6)]
camE = [dict(t=59.0, u=.30, v=.40, dist=58, incl=50, giro=-22),
        dict(t=61.2, u=.27, v=.37, dist=30, incl=38, giro=-12),
        dict(t=63.6, u=BOL[0], v=BOL[1], y=1.8, dist=8.5, incl=16, giro=-32),
        dict(t=66.4, u=BOL[0], v=BOL[1], y=1.9, dist=10, incl=20, giro=-46),
        dict(t=68.3, u=.27, v=.37, dist=26, incl=34, giro=-40)]
toma("E", "E_bolvar", capasE, camE, sol=[-40, 80, 30], anclas=dict(ventormenta=[SW[0], SW[1] - .04, 9]))

# ============================================================ F · final: todo a la vez, de noche
capasF = [dict(CREST, relieve=6.5),
          dict(tipo="arboles", poligono=ARB_N, n=110, semilla=4, color="#b4642a", tam=.42, huecos=[PUEBLO]),
          dict(tipo="arboles", poligono=ARB_S, n=150, semilla=9, color="#a8582a", tam=.42, huecos=[CAMINO_S]),
          dict(tipo="luces", ruta=FAROLES, t0=68.3, dur=.1, tam=.9),
          dict(tipo="region", poligono=PETRAVISTA, color="#c3271c", borde="#ff8a5c", opMax=.2, ancla="petravista"),
          dict(tipo="region", poligono=PIELSOMBRA, color="#8a4cff", borde="#d8b8ff", opMax=.15, ancla="pielsombra"),
          dict(tipo="modelo", gltf=KEEP, u=KEEP_UV[0], v=KEEP_UV[1], ancho=4.6, giro=-20, mancha=False, hunde=.2, tono="#9a8c78"),
          dict(tipo="modelo", gltf=TORRE_M, u=TORRE[0], v=TORRE[1], ancho=2.6, giro=30, mancha=False, hunde=.15),
          dict(tipo="bandera", u=.672, v=.512, alto=2.6, emblema="montana", giro=30)]
capasF += casas()
ORCOS_F = [(0.56, 0.26), (0.585, 0.245), (0.61, 0.235), (0.575, 0.215), (0.60, 0.27)]
if MUNDO:
    ORCOS_F = [(0.668, 0.47), (0.655, 0.462), (0.681, 0.462), (0.66, 0.48), (0.676, 0.481)]
for i, (u, v) in enumerate(ORCOS_F):
    capasF += [dict(tipo="modelo", gltf=GRUNT if i else GATH, u=u, v=v, alto=2.1, anim="Ready1H" if i else "EmoteRoar", giro=(85 if MUNDO else -10) + i * 7,
                    t0=68.5 + i * .12, entra="sube", **({"ancla": "orcos"} if i == 0 else {})),
               polvo(68.5 + i * .12, .4, u=u, v=v, radio=.006, n=12, trozos=0, tam=.8, vel=.6, sube=.5, semilla=70 + i)]
for i, (u, v) in enumerate([(0.13, 0.695), (0.165, 0.705), (0.20, 0.70)]):
    capasF += [dict(tipo="modelo", gltf=GNOLL, u=u, v=v, alto=1.7, anim="Stand" if i != 1 else "Attack1H", giro=-30 + i * 20,
                    t0=69.9 + i * .15, entra="sube", **({"ancla": "gnolls"} if i == 1 else {})),
               polvo(69.9 + i * .15, .4, u=u, v=v, radio=.006, n=12, trozos=0, tam=.8, vel=.6, sube=.5, semilla=80 + i)]
for i, (u, v) in enumerate([(0.30, 0.40), (0.36, 0.36), (0.25, 0.37)]):
    capasF.append(dict(tipo="modelo", gltf=DRAGON, u=u, v=v, dy=8 + i, alto=3.8, anim="Fly", giro=150 + i * 40, t0=71.3 + i * .25,
                       entra="escala", vuela=[.7, 1.8], fase=i, mancha=False, **({"ancla": "dragones"} if i == 0 else {})))
camF = [dict(t=68.3, u=.585, v=.245, y=4.8, dist=11, incl=30, giro=8),
        dict(t=69.5, u=.585, v=.247, y=4.8, dist=10, incl=28, giro=16),
        dict(t=69.8, u=.38, v=.48, dist=36, incl=40, giro=0),
        dict(t=70.3, u=.167, v=.70, y=5.0, dist=10, incl=28, giro=-14),
        dict(t=71.0, u=.167, v=.70, y=5.0, dist=9.5, incl=27, giro=-6),
        dict(t=71.8, u=.30, v=.385, y=12.5, dist=19, incl=34, giro=-20),
        dict(t=72.9, u=.30, v=.385, y=12.0, dist=18, incl=32, giro=-8),
        dict(t=73.4, u=.30, v=.42, dist=34, incl=40, giro=-10),
        dict(t=75.2, u=.27, v=.44, dist=22, incl=33, giro=-16),
        dict(t=80.5, u=.258, v=.445, dist=14, incl=27, giro=-32)]
if MUNDO:                              # el mismo mundo real de noche; la cámara mira a la altura de los personajes (sobre=)
    capasF = [dict(MUNDO_CREST)] + [c for c in capasF if not _sobra(c)]
    camF = [{**{k: v for k, v in c.items() if k != "y"}, **({"sobre": 8.0 if c["y"] > 10 else 1.0} if "y" in c else {})} for c in camF]
    for c in camF:                     # los orcos en el claro al norte del fuerte (en el papel estaban entre crestas)
        if abs(c["u"] - .585) < .001: c.update(u=.668, v=.47, giro=c["giro"] + 168, incl=c["incl"] + 6)   # desde el norte: el fuerte detrás
        if c["t"] == 80.5: c.update(u=.282, v=.452)
toma("F", "F_final", capasF, camF, sol=[-50, 60, 20], noche=.55, anclas=dict(lago=[0.26, 0.445, 4.4]))
print("tomas escritas; empalme A-B: cenital mosaico dist", D_EMPALME, "= Crestagrana dist", CENITAL_B["dist"])
