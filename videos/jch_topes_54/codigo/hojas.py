# -*- coding: utf-8 -*-
"""Hojas de contacto de cuadros del reel: python codigo/hojas.py <nombre> <jpg...> → previews/<nombre>.jpg (4 columnas, 300 px)."""
import sys
from PIL import Image, ImageDraw
nombre, rutas = sys.argv[1], sys.argv[2:]
cw, ch, col = 300, 533, 4
filas = (len(rutas) + col - 1) // col
hoja = Image.new("RGB", (cw * col, ch * filas), "black")
d = ImageDraw.Draw(hoja)
for i, r in enumerate(rutas):
    im = Image.open(r).resize((cw, ch))
    x, y = (i % col) * cw, (i // col) * ch
    hoja.paste(im, (x, y))
    t = r.rsplit("_", 1)[-1][:-4]
    d.rectangle([x, y, x + 64, y + 22], fill="black"); d.text((x + 4, y + 4), t, fill="yellow")
hoja.save(f"previews/{nombre}.jpg", quality=85)
print(f"previews/{nombre}.jpg")
