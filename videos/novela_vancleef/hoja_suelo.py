# -*- coding: utf-8 -*-
"""previews/suelo_antes_despues.jpg: a la izquierda el suelo de antes, a la derecha el nuevo (1080p de detalle.py _antes_x / _desp_x)"""
import glob, os, re
from PIL import Image, ImageDraw, ImageFont
A = os.path.dirname(os.path.abspath(__file__)); t = lambda f: float(re.search(r"_(\d+\.\d+)\.jpg$", f)[1]); F = []
for e in ("sopa", "sopa2"): F += list(zip(*[sorted(glob.glob(f"{A}/previews/d_{p}_{e}/*.jpg"), key=t) for p in ("_antes", "_desp")]))
o = Image.new("RGB", (1920 * 2, 1080 * len(F))); d = ImageDraw.Draw(o); fu = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 54)
for i, q in enumerate(F):
    for j, f in enumerate(q): o.paste(Image.open(f).convert("RGB"), (1920 * j, 1080 * i)); d.text((1920 * j + 30, 1080 * i + 24), ("ANTES", "DESPUÉS")[j], font=fu, fill="white", stroke_width=5, stroke_fill="black")
o.save(A + "/previews/suelo_antes_despues.jpg", quality=90); print(o.size, len(F))
