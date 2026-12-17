# hoja de prueba de las MG nuevas (17-dic): python videos/fo_24_horas/_prueba_mg.py
import os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "nucleo"))
import mg_fo as F
AQUI = os.path.dirname(os.path.abspath(__file__))
fondo = Image.open(os.path.join(AQUI, "..", "_atlas_fo_modelos", "x.jpg")).convert("RGB") if False else Image.new("RGB", (1920, 1080), (120, 110, 90))
MG = [("reloj", F.reloj_dias(0, "Minuto cero", "23 de octubre de 2077", hora="09:47"), 5, [.5]),
      ("reloj99", F.reloj_dias(99, "No hay nada vivo allá afuera", None, de=95), 5, [.5]),
      ("defcon", F.defcon([("00:15", None, "3 objetos sumergidos sin identificar"), ("03:30", 3, "aviones a gran altitud"),
                           ("09:13", 2, "4 lanzamientos probables"), ("09:17", 1, "misiles en el aire")], fallo="FALLO"), 9, [.6, 1.8, 3.0, 4.2, 5.6]),
      ("sucesion", F.sucesion([("", "PRESIDENTE DE LA CÁMARA", "NUNCA LLEGÓ"), ("", "SECRETARIO DEL INTERIOR", "MURIÓ EN LA ENFERMERÍA"),
                               ("", "SECRETARIO DEL TESORO", "MURIÓ · DÍA 7"), ("SIGUIENTE EN LA LISTA", "THOMAS ECKHART", "")], 3), 6, [.7, 1.6, 2.5, 3.4]),
      ("carrera", F.carrera((60, 100), [("AGUA", (120, 200, 255), [(60, .5), (75, .32), (90, .15), (100, .05)]),
                                        ("RADIACIÓN", F.ROJO, [(60, .95), (70, .9), (72, .55), (85, .4), (97, .2), (100, .15)])],
                            cruce=(97, "SALE · DÍA 97")), 6, [.6, 2.0, 3.6])]
fil = []
for nom, fn, dur, marcas in MG:
    cel = []
    for dt in np.linspace(.15, dur - .35, 5):
        a = fn(float(dt), dur, marcas)
        im = Image.fromarray(a[..., [2, 1, 0, 3]] if isinstance(a, np.ndarray) else a, "RGBA") if isinstance(a, np.ndarray) else a
        bg = fondo.copy().convert("RGBA"); x = (1920 - im.width) // 2; y = (1080 - im.height) // 2
        bg.alpha_composite(im, (max(0, x), max(0, y)))
        c = bg.convert("RGB").resize((384, 216)); ImageDraw.Draw(c).text((6, 4), f"{nom} {dt:.1f}", fill=(255, 255, 0)); cel.append(c)
    fil.append(cel)
H = Image.new("RGB", (384 * 5, 216 * len(fil)))
for j, cel in enumerate(fil):
    for i, c in enumerate(cel): H.paste(c, (384 * i, 216 * j))
H.save(os.path.join(AQUI, "previews", "prueba_mg.jpg"), quality=85); print("ok")
