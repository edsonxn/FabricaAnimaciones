# -*- coding: utf-8 -*-
"""PRUEBA (no se entrega): Carrera Blanca brota con su relieve real + ciudad entera + 8 hachas reales en escalera (Hacha de Carrera Blanca).
Revisa: ciudad apoyada, Cuenca del Dragón, las 8 hachas (texturas, sin vaina ni sangre), tamaño.
  python atlas/_prueba_whiterun.py → tomas/prueba_whiterun.json ; cuadros dentro de turno.py"""
import json, math, os
AQUI = os.path.dirname(os.path.abspath(__file__))
R = "/videos/tes_recompensas_nunca/atlas"
MT = "/videos/_kit_atlas3d/modelos_tes/"
PAPEL = "/videos/_atlas_tamriel/mapas/skyrim_8k.jpg"
TER = json.load(open(os.path.join(AQUI, "diorama", "whiterun.json"), encoding="utf-8"))
POL = json.load(open(os.path.join(AQUI, "diorama", "whiterun_pol.json"), encoding="utf-8"))
C, K, EXG = TER["uv"], TER["escala"], TER["estiraY"]
CX, CY = TER["centro"]
uv = lambda x, y: [round(C[0] + (x - CX) * K / 100, 5), round(C[1] - (y - CY) * K / 75.0, 5)]
alto_juego = lambda z: round(TER["zocalo"] + K * EXG * (z - TER["hmin"]), 3)
DRAGON = uv(26872, 209)   # Cuenca del Dragón (marcador)
HACHAS = ["hacha_1_hierro", "hacha_2_acero", "hacha_3_orco", "hacha_4_enano", "hacha_5_elfico", "hacha_6_cristal", "hacha_7_ebano", "hacha_8_daedrico"]


def disco(u, v, r, n=24):
    return [[round(u + r * math.cos(a) / 100, 5), round(v + r * math.sin(a) / 75.0, 5)] for a in [i * 2 * math.pi / n for i in range(n)]]


tS, tL = .0, .1
c = [dict(tipo="mapa", textura=PAPEL, segs=64, relieve=0, falda=False, gris=.12, orla=.35),
     dict(tipo="diorama", caja=TER["caja"], textura=PAPEL, altura=f"{R}/diorama/whiterun_alt.png", pintura=f"{R}/diorama/whiterun_pin.png",
          poligono=POL, alto=TER["alto"], zocalo=TER["zocalo"], exagera=1.0, suavizar=.8,
          borde=1.6, segs=560, estratos=1.2, roca="#6c675f", paredK=1,
          relieve=[[tS, 0], [tL, 1], [20, 1]], pinturaK=[[tS, 0], [tL, .62]], op=[[tS - .05, 0], [tS + .4, 1]]),
     dict(tipo="arboles", poligono=POL, huecos=[disco(C[0], C[1], 1.0)], n=700, modelos=[MT + "arbusto_tundra.glb", MT + "matorral.glb"],
          alto=.12, semilla=11, crecer=[tS + .1, tL], op=1),
     dict(tipo="arboles", poligono=POL, huecos=[disco(C[0], C[1], 1.2)], n=120, modelos=[MT + "pino05.glb", MT + "pino03.glb"],
          alto=.3, semilla=13, crecer=[tS + .2, tL], op=1),
     dict(tipo="modelo", gltf=MT + "whiterun_rn_ciudad.glb", u=C[0], v=C[1], escala=K, estiraY=EXG, nivel=0, giro=0,
          mancha=False, t0=tS + .2, t1=20, entra="sube"),
     dict(tipo="ambiente", cielo=dict(arriba="#6a7a88", abajo="#dccfae", op=[[tS, 0], [tL, 1]]),
          niebla=dict(color="#cdbf9f", densidad=[[tS, 0], [tL, .012]]))]
# 8 hachas en fila al SUR de la ciudad, de pie, cada una un poco más alta (escalera)
U0, V0 = C[0] - .02, C[1] + .03
for i, n in enumerate(HACHAS):
    c.append(dict(tipo="modelo", gltf=MT + n + ".glb", u=round(U0 + i * .0055, 5), v=V0, escala=.006, tumba=90, dy=.9 + i * .08,
                  oculta="[Bb]lood|^Scb", mancha=False, t0=3 + i * .25, t1=20, giro=0, entra="sube"))
cam = [dict(t=0, u=C[0], v=C[1], dist=3.5, incl=85, giro=0), dict(t=.45, u=C[0], v=C[1], dist=3.5, incl=85, giro=0),
       dict(t=1.6, u=C[0], v=C[1], dist=16, incl=34, giro=-8),
       dict(t=3.5, u=C[0], v=C[1], y=.6, dist=4, incl=24, giro=-12),
       dict(t=5.5, u=U0 + .02, v=V0, y=1.1, dist=2.6, incl=8, giro=-4),
       dict(t=7.5, u=U0 + .02, v=V0, y=1.1, dist=2.0, incl=4, giro=10),
       dict(t=9.5, u=C[0], v=C[1], dist=26, incl=46, giro=-10)]
d = dict(ancho=1920, alto=1080, de=0, a=9.5, capas=c, camara=cam, sol=[-45, 38, -40], fondo="#2a241c", desenfoque=4, focoRango=.14,
         dofSano=True)
json.dump(d, open(os.path.join(AQUI, "tomas", "prueba_whiterun.json"), "w", encoding="utf-8"), indent=1)
print("ciudad", C, "dragon", DRAGON)
