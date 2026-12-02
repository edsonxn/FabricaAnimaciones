# -*- coding: utf-8 -*-
"""Tomas 3D de la prueba del kit ATLAS 3D: «¿Por qué Villa del Lago vive bajo asedio?» (Montañas Crestagrana).

Escribe tomas/<nombre>.json para nucleo/atlas3d/render.py. Tiempos LOCALES de cada toma; el montaje (montaje.py) sabe dónde
cae cada toma en el video. Línea de tiempo global (voz en voz/frases.json, arranques en montaje.INICIOS):
  A continente_intro  0.0 – 10.6   escritorio → continente → losas → zambullida
  B crestagrana      10.6 – 41.3   relieve, anochece, faroles, orcos desde las Estepas, Petravista, Gath'Ilzogg, gnolls, Morganth
  C cartas           41.3 – 56.0   rutas a Poniente y Villa Oscura (sellos NEGADA en 2D)
  D corte            56.0 – 66.0   la montaña Roca Negra vista en corte: orcos abajo, Vuelo Negro arriba (luz morada)
  C' bolvar          66.0 – 75.0   (misma escena que C, otro tramo) Ventormenta
  F final            75.0 – 89.0   Crestagrana de noche con todas las amenazas a la vez
"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
R = "/videos/_kit_atlas3d"
WX = R + "/wx"
ORCO = WX + "/character/orc/male/orcmale_hd.glb"
HUMANO = WX + "/character/human/male/humanmale_hd.glb"
GNOLL = WX + "/creature/gnoll/gnoll_redridgegnollwhelpskin.glb"
DRAGON = WX + "/creature/dragonwhelp/dragonwhelpskinblack.glb"
CREST = dict(tipo="mapa", textura=R + "/mapas/crestagrana_4k.jpg", altura=R + "/mapas/crestagrana_alt.png", segs=520)
REINOS = dict(tipo="mapa", textura=R + "/mapas/reinos_este_4k.jpg", altura=R + "/mapas/reinos_este_alt.png", segs=480)
W, H = 1920, 1080

# --- Crestagrana (coordenadas u, v del mapa de la zona)
FAROLES = [[0.02, 0.67], [0.09, 0.69], [0.15, 0.70], [0.23, 0.71], [0.29, 0.64], [0.325, 0.55], [0.33, 0.50], [0.30, 0.47]]
RUTA_ORCOS = [[0.62, 0.0], [0.645, 0.12], [0.67, 0.26], [0.70, 0.38], [0.695, 0.50]]
PETRAVISTA = [[0.62, 0.48], [0.70, 0.44], [0.75, 0.52], [0.74, 0.62], [0.66, 0.64], [0.61, 0.57]]
PIELSOMBRA = [[0.74, 0.40], [0.85, 0.37], [0.91, 0.47], [0.87, 0.58], [0.77, 0.58], [0.72, 0.48]]
GNOLLS_TORRE = [(0.765, 0.445, 0, "Ready1H"), (0.835, 0.445, 200, "Stand"), (0.83, 0.545, 230, "Attack1H"), (0.765, 0.535, 150, "Stand")]
TORRE = (0.795, 0.478)
ARB_N = [[0.12, 0.30], [0.40, 0.29], [0.43, 0.40], [0.37, 0.43], [0.16, 0.44]]
ARB_S = [[0.04, 0.60], [0.30, 0.60], [0.42, 0.66], [0.40, 0.78], [0.06, 0.80]]
PUEBLO = [[0.19, 0.36], [0.35, 0.36], [0.35, 0.47], [0.19, 0.47]]      # casas y letrero de Villa del Lago
CAMINO_S = [[0.0, 0.665], [0.35, 0.665], [0.35, 0.735], [0.0, 0.735]]
# --- Reinos del Este (coordenadas del mapa del continente)
ZONAS = json.load(open(os.path.join(AQUI, "mapas", "zonas_reinos.json")))   # contornos reales (preparar.py zona)
ELWYNN, CRESTAGRANA_C, PONIENTE, OCASO, ESTEPAS = (ZONAS[k] for k in ("elwynn", "crestagrana", "poniente", "ocaso", "estepas"))


def en_zona(pol, lu, lv):
    """punto (lu, lv) del mapa de la zona → coordenadas del continente, por la caja de la zona."""
    us, vs = [p[0] for p in pol], [p[1] for p in pol]
    return (round(min(us) + lu * (max(us) - min(us)), 4), round(min(vs) + lv * (max(vs) - min(vs)), 4))


LAGO_C = en_zona(CRESTAGRANA_C, 0.27, 0.40)
CENTINELA = en_zona(PONIENTE, 0.55, 0.50)
VILLA_OSCURA = en_zona(OCASO, 0.75, 0.45)
VENTORMENTA = en_zona(ELWYNN, 0.22, 0.25)


def toma(nombre, **E):
    E.setdefault("ancho", W); E.setdefault("alto", H)
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(E, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def marcha(n, t0, t1, ruta, desfase=0.9, **kw):
    """n siluetas que caminan por la ruta, escalonadas."""
    out = []
    for i in range(n):
        a = t0 + i * desfase
        k = [[a + (t1 - t0) * j / (len(ruta) - 1), u, v] for j, (u, v) in enumerate(ruta)]
        out.append(dict(tipo="modelo", gltf=ORCO, u=ruta[0][0], v=ruta[0][1], anim="Walk", camina=k, t0=a, alto=1.7,
                        silueta="#22100c", **kw))
    return out


# ============================================================ A · escritorio → continente
toma("A_intro", de=0, a=10.6, fondo="#120d08", sol=[-60, 90, 40],
     noche=[[0, .45], [4, .45], [6, 0]],
     capas=[dict(tipo="escritorio"),
            dict(REINOS, relieve=[[0, 0], [4.8, 0], [6.5, 1.6]], falda=False, gris=[[4.8, 0], [6.4, .78]]),
            dict(tipo="vela", u=1.09, v=0.86, escala=3.2, intensidad=[[0, 260], [5, 260], [6.5, 60]]),
            dict(tipo="losa", poligono=ELWYNN, tinte="#4f8fe0", tinteK=.32, grosor=1.0, elev=[[5.2, 0], [6.4, 1.8]],
                 sale=[[5.0, 0], [5.6, 1]], op=[[5.0, 0], [5.3, 1]], ancla="elwynn"),
            dict(tipo="losa", poligono=CRESTAGRANA_C, tinte="#f0b040", tinteK=.38, grosor=1.0, elev=[[5.8, 0], [7.0, 2.6]],
                 sale=[[5.6, 0], [6.2, 1]], op=[[5.6, 0], [5.9, 1]], ancla="crestagrana")],
     camara=[dict(t=0, u=.55, v=.64, dist=175, incl=30, giro=-28, fov=35),
             dict(t=4.6, u=.50, v=.69, dist=62, incl=60, giro=-6),
             dict(t=8.0, u=.52, v=.705, dist=40, incl=62, giro=0),
             dict(t=10.6, u=.552, v=.71, dist=9, incl=89, giro=0)])

# ============================================================ B · Crestagrana (30.7 s)
capasB = [dict(CREST, relieve=[[0, 0], [.4, 0], [3.2, 6.5]]),
          dict(tipo="arboles", poligono=ARB_N, n=110, semilla=4, crecer=[1.6, 4.2], color="#b4642a", tam=.42, huecos=[PUEBLO]),
          dict(tipo="arboles", poligono=ARB_S, n=150, semilla=9, crecer=[2.0, 4.6], color="#a8582a", tam=.42, huecos=[CAMINO_S]),
          dict(tipo="luces", ruta=FAROLES, t0=5.2, dur=2.6, tam=.9),
          dict(tipo="region", poligono=PETRAVISTA, color="#c3271c", borde="#ff8a5c", op=[[14.6, 0], [15.4, 1]], elev=[[14.6, 0], [15.6, .4]],
               ancla="petravista"),
          dict(tipo="ruta", ruta=RUTA_ORCOS, t0=10.0, dur=4.4, color="#c62a1e", borde="#3b0b06", ancho=.42, dy=.3)]
capasB += marcha(6, 10.4, 16.6, RUTA_ORCOS, desfase=.75)
capasB += [dict(tipo="bandera", u=.668, v=.528, alto=3.4, t0=15.3, emblema="montana", giro=30, ancla="bandera_rn"),
           dict(tipo="bandera", u=.728, v=.585, alto=2.6, t0=15.8, emblema="montana", giro=10),
           dict(tipo="modelo", gltf=ORCO, u=.70, v=.565, alto=3.4, anim="Stand", giro=200, t0=17.7, entra="sube", aro="#e0402a",
                ancla="gath"),
           dict(tipo="region", poligono=PIELSOMBRA, color="#8a4cff", borde="#d8b8ff", op=[[23.4, 0], [24.2, 1]], elev=[[23.4, 0], [24.4, .4]],
                ancla="pielsombra", opMax=.4)]
for i, (u, v, g, an) in enumerate(GNOLLS_TORRE):
    capasB.append(dict(tipo="modelo", gltf=GNOLL, u=u, v=v, alto=2.0, anim=an, giro=g, t0=21.5 + i * .35, entra="sube",
                       brillo="#6a2fc0", brilloK=.3, ancla=f"gnoll{i}"))
    capasB.append(dict(tipo="ruta", ruta=[list(TORRE), [u, v]], t0=27.5 + i * .25, dur=.7, color="#b98cff", borde="#2a0d4a",
                       ancho=.2, guion=.5, hueco=.35, punta=False, dy=1.2))
capasB.append(dict(tipo="modelo", gltf=HUMANO, u=TORRE[0], v=TORRE[1], dy=.6, alto=2.4, anim="ReadySpellOmni", giro=210,
                   t0=26.7, entra="escala", fantasma="#a06cff", aro="#b98cff", ancla="morganth"))
toma("B_crestagrana", de=0, a=30.7, sol=[-50, 60, 20], noche=[[0, 0], [3.6, 0], [7.5, .55], [30.7, .55]],
     capas=capasB, anclas=dict(lago=[0.27, 0.44, 1.2], estepas=[0.68, 0.06, 2]),
     camara=[dict(t=0, u=.5, v=.5, dist=95, incl=89, giro=0),
             dict(t=3.0, u=.48, v=.5, dist=88, incl=72, giro=0),
             dict(t=6.2, u=.30, v=.48, dist=40, incl=42, giro=-12),
             dict(t=9.4, u=.31, v=.47, dist=33, incl=37, giro=-4),
             dict(t=12.6, u=.64, v=.34, dist=58, incl=52, giro=8),
             dict(t=16.0, u=.68, v=.50, dist=30, incl=40, giro=16),
             dict(t=18.8, u=.695, v=.55, dist=15, incl=28, giro=22),
             dict(t=21.4, u=.75, v=.50, dist=28, incl=42, giro=30),
             dict(t=25.4, u=.79, v=.49, dist=21, incl=34, giro=42),
             dict(t=30.7, u=.785, v=.49, dist=26, incl=40, giro=52)])

# ============================================================ C · cartas a Poniente y Villa Oscura · y Bolvar (33.7 s, dos tramos)
capasC = [dict(REINOS, relieve=1.6, gris=.72),
          dict(tipo="losa", poligono=CRESTAGRANA_C, tinte="#f0b040", tinteK=.38, grosor=1.0, elev=2.4, ancla="crestagrana"),
          dict(tipo="losa", poligono=PONIENTE, tinte="#4a8cf0", tinteK=.55, grosor=1.0, elev=[[0, 0], [1.2, 1.8]], sale=[[0, 0], [.6, 1]],
               ancla="poniente"),
          dict(tipo="losa", poligono=OCASO, tinte="#7a5cf0", tinteK=.55, grosor=1.0, elev=[[.4, 0], [1.6, 1.8]], sale=[[.4, 0], [1.0, 1]],
               ancla="ocaso"),
          dict(tipo="ruta", ruta=[list(LAGO_C), [0.48, 0.722], [0.452, 0.745], list(CENTINELA)], t0=3.0, dur=2.4, color="#3b82e6",
               borde="#0b2552", ancho=.34, dy=3.4, op=[[9.6, 1], [10.4, .35]]),
          dict(tipo="ruta", ruta=[list(LAGO_C), [0.51, 0.745], list(VILLA_OSCURA)], t0=5.4, dur=1.6, color="#3b82e6", borde="#0b2552",
               ancho=.34, dy=3.4, op=[[9.6, 1], [10.4, .35]]),
          # tramo Bolvar (24.7 – 33.7)
          dict(tipo="losa", poligono=ELWYNN, tinte="#4f8fe0", tinteK=.32, grosor=1.0, elev=[[24.8, 0], [26, 1.8]], sale=[[24.8, 0], [25.4, 1]],
               op=[[24.7, 0], [24.9, 1]], ancla="elwynn"),
          dict(tipo="ruta", ruta=[list(LAGO_C), [0.48, 0.70], list(VENTORMENTA)], t0=25.2, dur=1.8, color="#e0b040", borde="#4a3008",
               ancho=.34, dy=3.4),
          dict(tipo="bandera", u=VENTORMENTA[0] - .008, v=VENTORMENTA[1] - .006, alto=3.2, t0=26.0, color="#1f3f8f", emblema="leon"),
          dict(tipo="modelo", gltf=HUMANO, u=VENTORMENTA[0] + .006, v=VENTORMENTA[1] + .004, dy=2.9, alto=4.2, anim="EmoteTalk", giro=160,
               t0=26.6, entra="escala", fantasma="#ffd36a", aro="#ffd36a", ancla="bolvar")]
camC = [dict(t=0, u=.49, v=.725, dist=52, incl=56, giro=-10),
        dict(t=7, u=.475, v=.735, dist=42, incl=52, giro=-4),
        dict(t=14.7, u=.47, v=.74, dist=46, incl=55, giro=2),
        dict(t=24.7, u=.47, v=.74, dist=46, incl=55, giro=2),
        dict(t=27.2, u=VENTORMENTA[0] + .02, v=VENTORMENTA[1] + .01, y=4, dist=30, incl=36, giro=-10),
        dict(t=33.7, u=VENTORMENTA[0] + .006, v=VENTORMENTA[1] + .004, y=5, dist=17, incl=22, giro=-18)]
anC = dict(lago=[LAGO_C[0], LAGO_C[1], 3.6], centinela=[CENTINELA[0], CENTINELA[1], 3.4], oscura=[VILLA_OSCURA[0], VILLA_OSCURA[1], 3.4],
           ventormenta=[VENTORMENTA[0], VENTORMENTA[1], 1.0])
toma("C_cartas", de=0, a=14.7, sol=[-40, 80, 30], capas=capasC, camara=camC, anclas=anC)
toma("E_bolvar", de=24.7, a=33.7, sol=[-40, 80, 30], capas=capasC, camara=camC, anclas=anC)

# ============================================================ D · corte esquemático de la montaña Roca Negra (10 s)
MONTANA = [[-80, -6], [80, -6], [80, 0], [58, 9], [44, 21], [32, 36], [20, 47], [10, 60], [2, 52], [-8, 57], [-22, 42], [-34, 31],
           [-48, 19], [-62, 9], [-80, 0]]
BAJA = [[-40, 4], [24, 4], [28, 8], [26, 16], [10, 18.5], [-20, 17.5], [-38, 13]]
ALTA = [[-16, 30], [16, 30], [19, 36], [10, 43.5], [-6, 44], [-16, 38]]
capasD = [dict(tipo="corte", montana=MONTANA, camaras=[BAJA, ALTA], profundo=14, cara="#6e5236",
               vigas=[[-30, 4, 10], [-12, 4, 11], [6, 4, 11], [-8, 30, 9], [8, 30, 9]],
               faroles=[[-34, 10], [-20, 12], [-3, 12.5], [14, 12], [-11, 37], [12, 37]]),
          dict(tipo="luz", color="#a060ff", xyz=[0, 37, -4], dist=70, intensidad=[[0, 0], [3.4, 0], [5.6, 260], [10, 320]],
               halo="rgba(190,140,255,1)", haloTam=34, haloMax=300)]
for i, x in enumerate([-31, -22, -13, -4, 5]):
    capasD.append(dict(tipo="modelo", gltf=ORCO, xyz=[x, 4, -7], suelo=4, alto=6.2, anim="Stand" if i % 2 else "Ready1H",
                       giro=90 if i < 3 else -90, silueta="#140806", mancha=False))
for i, (x, y, z) in enumerate([(-7, 33.5, -7), (5, 34.8, -6.5), (-1, 36.8, -9.5)]):
    capasD.append(dict(tipo="modelo", gltf=DRAGON, xyz=[x, y, z], suelo=30, alto=4.2, anim="Stand", giro=[60, -50, 10][i],
                       t0=3.6 + i * .3, entra="escala", vuela=[.55, 2.0], fase=i * 1.7, brillo="#7a3cff", brilloK=.35,
                       ancla=f"dragon{i}"))
toma("D_corte", de=0, a=10, fondo="#0d0a08", sol=[30, 60, 90], luz=.8, noche=.25, capas=capasD,
     anclasXYZ=dict(orcos=[-13, 15, -7], dragones=[-1, 44, -7], cima=[10, 61, 0]),
     camara=[dict(t=0, u=.47, v=.5, y=24, dist=118, incl=6, giro=0),
             dict(t=3.2, u=.43, v=.5, y=12, dist=58, incl=3, giro=0),
             dict(t=6.4, u=.5, v=.5, y=34, dist=46, incl=2, giro=0),
             dict(t=10, u=.5, v=.5, y=30, dist=56, incl=3, giro=0)])

# ============================================================ F · final: Crestagrana de noche con todo a la vez (14 s)
capasF = [dict(CREST, relieve=6.5),
          dict(tipo="arboles", poligono=ARB_N, n=110, semilla=4, color="#b4642a", tam=.42, huecos=[PUEBLO]),
          dict(tipo="arboles", poligono=ARB_S, n=150, semilla=9, color="#a8582a", tam=.42, huecos=[CAMINO_S]),
          dict(tipo="luces", ruta=FAROLES, t0=0, dur=.1, tam=.9),
          dict(tipo="region", poligono=PETRAVISTA, color="#c3271c", borde="#ff8a5c", ancla="petravista"),
          dict(tipo="region", poligono=PIELSOMBRA, color="#8a4cff", borde="#d8b8ff", opMax=.4, ancla="pielsombra"),
          dict(tipo="bandera", u=.668, v=.528, alto=3.4, t0=-1, emblema="montana", giro=30)]
for i, (u, v) in enumerate([(0.56, 0.26), (0.60, 0.24), (0.64, 0.22), (0.58, 0.20), (0.62, 0.30)]):
    capasF.append(dict(tipo="modelo", gltf=ORCO, u=u, v=v, alto=1.9, anim="Ready1H", giro=200 + i * 7, silueta="#22100c", t0=.6 + i * .15,
                       entra="sube", ancla="orcos" if i == 0 else None))
for i, (u, v) in enumerate([(0.14, 0.695), (0.18, 0.71), (0.22, 0.70)]):
    capasF.append(dict(tipo="modelo", gltf=GNOLL, u=u, v=v, alto=2.0, anim="Stand" if i != 1 else "Attack1H", giro=90 + i * 20,
                       t0=1.6 + i * .2, entra="sube", ancla="gnolls" if i == 1 else None))
for i, (u, v) in enumerate([(0.30, 0.40), (0.36, 0.36), (0.25, 0.37)]):
    capasF.append(dict(tipo="modelo", gltf=DRAGON, u=u, v=v, dy=9 + i, alto=3.2, anim="Stand", giro=200 + i * 40, t0=2.8 + i * .3,
                       entra="escala", vuela=[.7, 1.8], fase=i, mancha=False, brillo="#7a3cff", brilloK=.3,
                       ancla="dragones" if i == 0 else None))
for c in capasF:
    if c.get("ancla") is None:
        c.pop("ancla", None)
toma("F_final", de=0, a=14, sol=[-50, 60, 20], noche=.72, capas=capasF, anclas=dict(lago=[0.27, 0.44, 1.2]),
     camara=[dict(t=0, u=.40, v=.50, dist=50, incl=44, giro=28),
             dict(t=7, u=.42, v=.50, dist=66, incl=50, giro=12),
             dict(t=14, u=.44, v=.48, dist=72, incl=56, giro=0)])
print("tomas escritas")
