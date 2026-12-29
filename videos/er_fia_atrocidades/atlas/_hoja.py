# -*- coding: utf-8 -*-
"""python _hoja.py salida.jpg cols ancho alto img…  → hoja de imágenes con nombre"""
import os, sys
from PIL import Image, ImageDraw
o, c, w, h = sys.argv[1], *map(int, sys.argv[2:5]); I = sys.argv[5:]; H = Image.new("RGB", (c * w, -(-len(I) // c) * h), "#4a5a70"); d = ImageDraw.Draw(H)
for i, p in enumerate(I):
    m = Image.open(p).convert("RGBA"); s = m.size; m.thumbnail((w - 6, h - 18)); x, y = i % c * w, i // c * h; H.paste(m, (x + 3, y + 16), m); d.text((x + 4, y + 2), f"{os.path.basename(p)[:-4]} {s[0]}x{s[1]}", fill="white")
H.save(o, quality=86)
