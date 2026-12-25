# -*- coding: utf-8 -*-
"""hoja de cuadros §R78 de una toma: previews/_camara/<T>/a3d_*.jpg → previews/_camara/<T>_hoja.jpg (4 col, 320x180 c/u)."""
import glob, os, sys
from PIL import Image, ImageDraw, ImageFont
T = sys.argv[1]; W, H = (int(x) for x in (sys.argv[2:4] if len(sys.argv) > 3 else (320, 180)))
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "previews", "_camara")
fs = sorted(glob.glob(os.path.join(D, T, "a3d_*.jpg")), key=lambda f: float(f.rsplit("_", 1)[1][:-4]))
cols = 4
hoja = Image.new("RGB", (W * cols, H * ((len(fs) + cols - 1) // cols)), "black")
fu = ImageFont.truetype("arialbd.ttf", 18)
for i, f in enumerate(fs):
    im = Image.open(f).convert("RGB").resize((W, H)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 70, 22], fill="black"); d.text((4, 1), f.rsplit("_", 1)[1][:-4], fill="yellow", font=fu)
    hoja.paste(im, ((i % cols) * W, (i // cols) * H))
sal = os.path.join(D, f"{T}_hoja.jpg"); hoja.save(sal, quality=82); print(sal, len(fs))
