# -*- coding: utf-8 -*-
"""python mira.py <set> → previews/set_<set>.jpg: seis cámaras en CPU con muñecos de referencia (las vistas viven en VISTAS)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import traza
from PIL import Image
S = "-hand|Shoulder|EyeGlow"
VISTAS = dict(
 barco=dict(g=[("set/barco.glb",), ("set/boca_dia.glb",), ("set/camarote.glb",)], cielo=(18, 22, 28), nie=420, amb=.55, sol=(.45, .5, .8),
  gente=[("edwin", 13, 2.2, 16, 90), ("nina", 14.4, 2.3, 17, 90)],
  cam=[((13, 4.6, 10), (14, 3.4, 40), 55), ((12, 4.0, 22), (13.6, 3.4, 16), 38), ((95, 14, 110), (13, 2, 20), 48), ((75, -14, 20), (20, 6, 20), 62), ((46, -4, -6), (20, 2, 25), 60), ((13, 6, 36), (13, 3, 8), 55)]),
 obra=dict(g=[("set/barco.glb",), ("set/boca_dia.glb",), ("set/obra.glb",), ("set/camarote.glb",)], cielo=(18, 22, 28), nie=420, amb=.6, sol=(.45, .5, .8), gente=[("edwin", 13, 2.3, 24.6, -90), ("nina", 14.2, 2.3, 25.6, -90)],
  cam=[((13, 4.2, 33), (13, 4.6, 20), 60), ((13.4, 4.0, 43.5), (10.5, 5, 30), 60), ((17.5, 4.4, 28), (11, 5, 34), 60), ((13, 3.8, 20), (13, 3.2, 8), 60), ((22, 13, 44), (12, 4, 22), 60), ((9.3, 8.6, 40), (13, 4, 14), 60)]),
 bodega=dict(g=[("set/bodega.glb",)], cielo=(150, 170, 190), nie=60, amb=.5, sol=(-.5, .8, .3), gente=[("nina", -3.2, 0, -2.2, -90), ("edwin", -1.0, 0, .3, 150)],
  cam=[((.6, 1.9, -7.5), (-2.6, 1.8, 6), 62), ((1.4, 1.6, 4), (-4, 1.2, -1.5), 60), ((-3.2, 5.9, 11), (-3.2, .6, -1), 55), ((-1, 2.2, -13), (0, 1.6, 6), 60), ((0, 1.7, 9), (1, 1.5, -9), 60), ((-5, 1.5, -4), (3, 1.2, 1), 60)]),
 torre=dict(g=[("set/torre.glb",)], cielo=(150, 180, 205), nie=90, amb=.6, sol=(.6, .8, .4), gente=[("edwin", 1.2, .1, 3.2, 90), ("marda_mayor", -.6, .1, -1.6, -90), ("marda", 2.4, .1, -1.6, -90)],
  cam=[((-6, 2.4, -5.5), (2, 1.6, 2), 55), ((6, 2.2, -6), (.5, 1.4, 2), 55), ((1.2, 3.2, 7.5), (1.2, 1.2, -2), 50), ((-8, 3, 5), (4, 2, -1), 60), ((1.2, 2.6, -1.4), (1.2, 1.0, 1.2), 55), ((1, 6, -8), (1, 1, 2), 60)]),
 arroyo=dict(g=[("set/arroyo.glb",)], cielo=(236, 150, 86), nie=260, amb=.55, sol=(1., .45, .35), alto="arroyo", gente=[],
  cam=[((0, 120, 1), (0, 0, 0), 70), ((60, 14, 60), (0, 3, 0), 55), ((-60, 14, 60), (0, 3, 0), 55), ((60, 14, -60), (0, 3, 0), 55), ((0, 2, 20), (0, 2.5, -30), 55), ((0, 2, -20), (0, 2.5, 30), 55)]),
 colina=dict(g=[("set/colina.glb",)], cielo=(150, 180, 205), nie=300, amb=.55, sol=(.6, .8, .4), alto="colina", gente=[],
  cam=[((0, 120, 1), (0, 0, 0), 70), ((60, 24, 60), (0, 8, 0), 55), ((-60, 24, 60), (0, 8, 0), 55), ((60, 24, -60), (0, 8, 0), 55), ((0, 2, 30), (17, 8, -22), 55), ((-14, 3, -10), (17, 6, -22), 60)]),
 camarote=dict(g=[("set/barco.glb",), ("set/boca_noche.glb",), ("set/camarote.glb",)], cielo=(8, 10, 14), nie=300, amb=.6, sol=(.45, .5, .8), gente=[("edwin", 1, .75, 1, 90)],
  cam=[((1, 2.6, -5), (1, 2.0, 6), 60), ((-3, 2.4, -3), (2, 1.8, 6), 60), ((5, 2.6, 5), (-3, 1.6, -4), 60), ((0, 2.4, 0), (6, 2, .5), 60), ((0, 2.4, 3), (-6, 2, 3), 60), ((3, 3.6, 24), (1, 2.4, 6), 45)]))
def hoja(n):
    D = VISTAS[n]; G = [(g[0], *(g[1:] or (0, 0, 0, 0, 1, None))) for g in D["g"]] + [(f"npc/{a}.glb", x, y, z, g, 1, S) for a, x, y, z, g in D["gente"]]; H = Image.new("RGB", (1920, 720))
    for k, (o, m, f) in enumerate(D["cam"]): H.paste(traza.foto(G, o, m, f, 640, 360, sol=D["sol"], amb=D["amb"], cielo=D["cielo"], niebla=D["nie"]), (640 * (k % 3), 360 * (k // 3)))
    H.save(f"previews/set_{n}.jpg", quality=90)
if __name__ == "__main__": [hoja(n) for n in sys.argv[1:]]
