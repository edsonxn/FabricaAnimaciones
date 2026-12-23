# -*- coding: utf-8 -*-
"""Junta los cuadros MÁS NUEVOS y cercanos a los segundos pedidos:  python hoja_de.py salida.jpg G:7.9,16.4 P4B:7.0 …  (solo lee)"""
import sys, glob, re, os
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)) + "/previews/tomas/"
ims = []
for x in sys.argv[2:]:
    T, ss = x.split(":")
    fs = [(float(re.search(r"_([\d.]+)\.jpg$", f).group(1)), int(re.search(r"[\\/]c(\d+)[\\/]", f).group(1)), f) for f in glob.glob(f"{A}{T}/c*/a3d_*.jpg")]
    for s in map(float, ss.split(",")):
        d = min(abs(t - s) for t, _, _ in fs); ims.append((T, max((q for q in fs if abs(q[0] - s) <= d + .12), key=lambda q: q[1])))
n = len(ims); c = 2 if n <= 6 else 3; w = 1920 // c; h = w * 9 // 16; W = Image.new("RGB", (1920, h * -(-n // c))); D = ImageDraw.Draw(W)
for i, (T, (t, r, f)) in enumerate(ims):
    x, y = i % c * w, i // c * h; W.paste(Image.open(f).convert("RGB").resize((w, h)), (x, y)); D.rectangle([x, y, x + 150, y + 16], fill="black"); D.text((x + 4, y + 2), f"{T} {t:.2f} (c{r})", fill="white")
W.save(sys.argv[1], quality=88)
