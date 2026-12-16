# -*- coding: utf-8 -*-
"""PRUEBA (no se entrega): Riften brota con su relieve real + lago Honrich de agua + ciudad entera + álamos del juego.
Revisa: ciudad apoyada (no flota/no se hunde), agua del lago, álamos dorados, cámara a ras hacia la Mansión Riftweald.
  python atlas/_prueba_riften.py → tomas/prueba_riften.json ; cuadros dentro de turno.py"""
import json, math, os
AQUI = os.path.dirname(os.path.abspath(__file__))
R = "/videos/tes_recompensas_nunca/atlas"
MT = "/videos/_kit_atlas3d/modelos_tes/"
PAPEL = "/videos/_atlas_tamriel/mapas/skyrim_8k.jpg"
TER = json.load(open(os.path.join(AQUI, "diorama", "riften.json"), encoding="utf-8"))
POL = json.load(open(os.path.join(AQUI, "diorama", "riften_pol.json"), encoding="utf-8"))
C, K, EXG = TER["uv"], TER["escala"], TER["estiraY"]
CX, CY = TER["centro"]
uv = lambda x, y: [round(C[0] + (x - CX) * K / 100, 5), round(C[1] - (y - CY) * K / 75.0, 5)]
alto_juego = lambda z: round(TER["zocalo"] + K * EXG * (z - TER["hmin"]), 3)
MANSION = uv(175232, -95744)
Y_M = alto_juego(11136)


def disco(u, v, r, n=24):
    return [[round(u + r * math.cos(a) / 100, 5), round(v + r * math.sin(a) / 75.0, 5)] for a in [i * 2 * math.pi / n for i in range(n)]]


tS, tL = .0, .1
c = [dict(tipo="mapa", textura=PAPEL, segs=64, relieve=0, falda=False, gris=.12, orla=.35),
     dict(tipo="diorama", caja=TER["caja"], textura=PAPEL, altura=f"{R}/diorama/riften_alt.png", pintura=f"{R}/diorama/riften_pin.png",
          aguaMapa=f"{R}/diorama/riften_agua.png", poligono=POL, alto=TER["alto"], zocalo=TER["zocalo"], exagera=1.0, suavizar=.8,
          borde=1.6, segs=560, estratos=1.2, roca="#6c675f", paredK=1, agua="#3d6f8f",
          relieve=[[tS, 0], [tL, 1], [20, 1]], pinturaK=[[tS, 0], [tL, .62]], op=[[tS - .05, 0], [tS + .4, 1]]),
     dict(tipo="arboles", poligono=POL, huecos=[disco(C[0], C[1], 1.3)], n=1800, modelos=[MT + "aspen01.glb", MT + "aspen03.glb"],
          alto=.30, semilla=11, crecer=[tS + .1, tL], op=1),
     dict(tipo="arboles", poligono=POL, huecos=[disco(C[0], C[1], 1.3)], n=500, modelos=[MT + "pino05.glb", MT + "pino03.glb"],
          alto=.36, semilla=13, crecer=[tS + .2, tL], op=1),
     dict(tipo="modelo", gltf=MT + "riften_ciudad.glb", u=C[0], v=C[1], escala=K, estiraY=EXG, nivel=0, giro=0,   # ciudad.py restó z = nivel_centro: el 0 del .glb = el suelo
         
          mancha=False, t0=tS + .2, t1=20, entra="sube"),
     dict(tipo="contador_hielo", u=MANSION[0], v=MANSION[1], dy=.52, alto=.2, sep=.5, nombre="ESCALOFRÍO", fijo=8,
          tuyo=[[3.6, 8], [5.4, 8], [8.6, 46]], congela=5.0, grieta=6.4, t0=3.6, t1=9.2),
     dict(tipo="modelo", gltf=MT + "obj_escalofrio.glb", u=MANSION[0] - .003, v=MANSION[1] + .002, escala=.0045, tumba=90, dy=.5, oculta="[Bb]lood|^Scb",
          mancha=False, t0=3.4, t1=9.2, giro=30),
     dict(tipo="ambiente", cielo=dict(arriba="#5d6b78", abajo="#d8c9a6", op=[[tS, 0], [tL, 1]]),
          niebla=dict(color="#c9b99a", densidad=[[tS, 0], [tL, .014]]))]
cam = [dict(t=0, u=C[0], v=C[1], dist=3.5, incl=85, giro=0), dict(t=.45, u=C[0], v=C[1], dist=3.5, incl=85, giro=0),
       dict(t=1.6, u=C[0], v=C[1], dist=16, incl=34, giro=-8),
       dict(t=3.5, u=C[0], v=C[1], y=.6, dist=3.2, incl=24, giro=-12),
       dict(t=5.5, u=MANSION[0], v=MANSION[1], y=Y_M + .5, dist=1.7, incl=6, giro=-18),
       dict(t=7.5, u=MANSION[0], v=MANSION[1], y=Y_M + .45, dist=1.3, incl=0, giro=-24),
       dict(t=9.5, u=C[0], v=C[1], dist=26, incl=46, giro=-10)]
d = dict(ancho=1920, alto=1080, de=0, a=9.5, capas=c, camara=cam, sol=[-45, 38, -40], fondo="#2a241c", desenfoque=4, focoRango=.14,
         dofSano=True)
json.dump(d, open(os.path.join(AQUI, "tomas", "prueba_riften.json"), "w", encoding="utf-8"), indent=1)
print("mansión", MANSION, Y_M, "ciudad", C)
