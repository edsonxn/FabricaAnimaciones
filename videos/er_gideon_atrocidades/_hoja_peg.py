# -*- coding: utf-8 -*-
"""previews/pegatinas_check.jpg: todas las pegatinas con su nombre de la infobox (R32/R44)."""
import glob, os
from PIL import Image, ImageDraw, ImageFont
Q = "gideon nepheli seluvis marioneta_dolores ensha hewg roderika miquella morgott mohg malenia kenneth".split()
fs = [f"pegatinas/{q}.png" for q in Q] + sorted(f for f in glob.glob("pegatinas/*.png") if "com_" not in f and os.path.basename(f)[:-4] not in Q)
W, s = 8, 240; fo = ImageFont.truetype("arialbd.ttf", 18)
im = Image.new("RGB", (W * s, -(-len(fs) // W) * (s + 26)), (90, 90, 100)); d = ImageDraw.Draw(im)
for i, f in enumerate(fs):
    a = Image.open(f).convert("RGBA"); a.thumbnail((s - 8, s - 8)); X, Y = i % W * s, i // W * (s + 26); im.paste(a, (X + (s - a.width) // 2, Y), a)
    d.text((X + 4, Y + s), os.path.basename(f)[:-4], font=fo, fill=(255, 230, 80) if i < len(Q) else "white")
im.save("previews/pegatinas_check.jpg", quality=88)
