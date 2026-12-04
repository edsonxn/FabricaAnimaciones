# -*- coding: utf-8 -*-
"""Hoja de prueba de las animaciones NUEVAS de este video (mg_fo: escala, tragaperras, divisas) → previews/_prueba_mg.jpg"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "nucleo"))
import mg_fo as F
fs = [(F.escala("República de Nueva California", ["Apogeo", "Estable", "En guerra", "Colapso", "Extinta"], .1, .78,
                sub_a="2281", sub_b="2296", sello="COLAPSADA"), 6.0, [1.2, 3.0]),
      (F.tragaperras("¿Qué final es canon?", ["RNC", "LEGIÓN", "HOUSE", "SÍ SEÑOR"], ["?", "?", "?"], sello="LA CASA NO DICE"), 6.0, [1.5, 2.4, 3.3]),
      (F.divisas("Monedas del Mojave", [("Chapas", .5, .55, "Las de siempre"), ("Dólar de la RNC", .8, 0.0, "Respaldado en oro"),
                                        ("Denario de la Legión", .4, .6, "Plata, con la cara de César")]), 6.0, [1.0, 2.0, 3.0])]
ts = [.3, 1.6, 3.6, 5.6]
fondo = np.full((1080, 1920, 3), 60, np.uint8)
filas = []
for fn, dur, marcas in fs:
    fila = []
    for t in ts:
        a = fn(t, dur, marcas)
        im = Image.fromarray(fondo.copy())
        p = Image.fromarray(a[..., [2, 1, 0, 3]])
        im.paste(p, ((1920 - p.width) // 2, (1080 - p.height) // 2), p)
        fila.append(im.resize((480, 270)))
    filas.append(fila)
hoja = Image.new("RGB", (480 * len(ts), 270 * len(filas)))
for r, fila in enumerate(filas):
    for c, im in enumerate(fila):
        hoja.paste(im, (480 * c, 270 * r))
os.makedirs("previews", exist_ok=True)
hoja.save("previews/_prueba_mg.jpg", quality=88)
print("previews/_prueba_mg.jpg")
