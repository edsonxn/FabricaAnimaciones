# -*- coding: utf-8 -*-
"""PRUEBA del Modo 3 «INMERSIÓN» del Kit Atlas 3D (spec estilo_atlas3d.md §3.6; 7-dic-2026).
Genera videos/_kit_atlas3d/tomas/I_inmersion.json (60 s, 1920x1080): papel de Crestagrana → brasa en el Fuerte de Petravista →
el mundo real (wow.export) se revela en círculo → vuelo rasante por el puente, la puerta entre torres y el patio en llamas →
contrapicado de la fortaleza → vuelta (sube, el círculo se cierra, la brasa se apaga sobre el papel).  Uso: python videos/_kit_atlas3d/inmersion.py"""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
W = "/videos/_kit_atlas3d/"
KEEP = (0.692, 0.560)                      # fortaleza (bloque verde) del Fuerte de Petravista
MARCO = [-1570.83, -3741.67, -8575, -10022.92]
ANCHO, ALTO = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1920, 1080)

capas = [
    dict(tipo="mapa", textura=W + "mapas/crestagrana_4k.jpg", segs=100, relieve=0),
    dict(tipo="region", poligono=[[.640, .515], [.725, .515], [.725, .625], [.640, .625]], color="#c3271c", borde="#ff8a5c",
         op=[[1.6, 0], [3.0, 1], [8.0, 1], [10.0, 0]], elev=[[1.6, 0], [3.0, .08]], opMax=.22),
    dict(tipo="ambiente",
         cielo=dict(arriba="#14101c", abajo="#ff7a2e", op=[[13.5, 0], [15.5, 1], [54.2, 1], [55.2, 0]]),
         niebla=dict(color="#7a4020", densidad=[[13.5, 0], [17, .05], [24, .07], [44, .07], [50, .05], [54.2, .05], [55.2, 0]]),
         relleno=dict(arriba="#ff8a40", abajo="#10200f", int=[[13.5, 0], [17, .4], [50, .4], [54.2, .4], [55.2, 0]])),
    dict(tipo="mundo", gltf=W + "wx/mundo/crestagrana.glb", marco=MARCO,
         relieve=[[11.0, .002], [12.0, .002], [16.5, 1], [50.5, 1], [54.0, 1], [54.6, .002]],
         revela=dict(centro=list(KEEP), borde=.035,
                     radio=[[11.8, 0], [13.0, .02], [15.0, .08], [17.0, .20], [20.0, .45], [24.0, 1.6], [49.5, 1.6], [51.0, .5], [53.0, .10], [54.3, 0]],
                     brillo=[[11, 1], [20, 1], [24, 0], [49.5, 0], [51, 1]])),
    dict(tipo="brasa", u=KEEP[0], v=KEEP[1], dy=.7, tam=4.5, luz=220,
         int=[[7.6, 0], [8.4, .06], [10.5, .22], [11.7, .6], [12.4, 2.0], [13.6, .9], [15, .45], [17, .15], [22, 0],
              [52.4, 0], [53.6, .8], [54.8, .35], [56.2, .12], [57.8, 0]]),
    dict(tipo="fuego", estrella="estandarte ardiendo", semilla=41, luz=1, luzInt=2.5, op=[[15.5, 0], [17.5, 1], [50.5, 1], [52, 0]], viento=[.6, -.2],
         puntos=[[.6923, .5438, .75, .9], [.7010, .5560, .55, .6], [.6560, .5755, .6, .8], [.6770, .6010, .6, .8],
                 [.7056, .6040, .55, .8], [.6539, .5321, .5, .9], [.6830, .5650, .45, .5], [.6700, .5800, .4, .4], [.6850, .5790, .5, 1.6], [.6640, .5990, .45, 1.4],
                 [.6700, .6040, .5, 0], [.6880, .5960, .5, 0], [.6600, .6120, .45, 0], [.6955, .5870, .5, 0], [.6790, .5800, .5, 0], [.6640, .5900, .4, 0]]),
]
# cámara: papel inclinado que deriva → baja a la brasa → mundo → vuelo rasante (curva monótona, sin cortes)
cam = [
    dict(t=0.0, u=.50, v=.50, dist=70, incl=62, giro=0, fov=35),
    dict(t=4.0, u=.56, v=.52, dist=56, incl=56, giro=-8),
    dict(t=8.0, u=.64, v=.55, dist=40, incl=55, giro=-14),
    dict(t=12.0, u=.692, v=.56, dist=24, incl=58, giro=-18),
    dict(t=14.5, u=.675, v=.585, dist=9, incl=40, giro=-45),
    dict(t=17.0, u=.652, v=.612, dist=3.4, incl=15, giro=-62, sobre=.9),
    dict(t=21.0, u=.646, v=.614, dist=2.0, incl=9, giro=-62, sobre=.33),
    dict(t=25.0, u=.6666, v=.601, dist=2.0, incl=8, giro=-64, sobre=.33),
    dict(t=29.0, u=.6815, v=.592, dist=3.6, incl=11, giro=-78, sobre=.55),
    dict(t=34.0, u=.700, v=.590, dist=3.6, incl=11, giro=-100, sobre=.55),
    dict(t=39.0, u=.690, v=.577, dist=2.0, incl=9, giro=-140, sobre=.35),
    dict(t=44.0, u=.664, v=.574, dist=2.0, incl=8, giro=-175, sobre=.35),
    dict(t=47.0, u=.6923, v=.5438, dist=5.5, incl=-14, giro=-100, sobre=3.0),
    dict(t=49.5, u=.6923, v=.5438, dist=5.5, incl=-12, giro=-95, sobre=3.2),
    dict(t=51.0, u=.692, v=.56, dist=4, incl=30, giro=-120, sobre=.5),
    dict(t=53.0, u=.692, v=.56, dist=18, incl=56, giro=-40),
    dict(t=56.0, u=.60, v=.54, dist=52, incl=58, giro=-8),
    dict(t=60.0, u=.50, v=.50, dist=70, incl=62, giro=0),
]
E = dict(sol=[-50, 60, 20], noche=[[0, 0], [7, 0], [11, .75], [15, 1], [54.2, 1], [56.5, 0]], ancho=ANCHO, alto=ALTO, de=0, a=60,
         near=.01, far=1500, sobreSuelo=.07, nearAuto=True, desenfoque=0, capas=capas, camara=cam,
         estrella="«estandarte» → el estandarte del fuerte arde y se consume en la calle → principio 3 (elemento propio)")
os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
json.dump(E, open(os.path.join(AQUI, "tomas", "I_inmersion.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
