# -*- coding: utf-8 -*-
"""Antes y después, normal y en «modo tele» (negros levantados, gamma 1.8, más saturación). [Ajolote 25-dic]
python tele.py salida.jpg "título" antes.png despues.png ["título" antes despues]…"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
def tele(im):
    a = (np.asarray(im.convert("RGB"), np.float32) / 255) ** (1 / 1.8); g = a @ np.array([.3, .59, .11], np.float32); return Image.fromarray((np.clip(g[..., None] + (a - g[..., None]) * 1.45, 0, 1) * 255).astype(np.uint8))
if __name__ == "__main__":
    s, r = sys.argv[1], sys.argv[2:]; f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 26); W, H = 800, 450; n = len(r) // 3; S = Image.new("RGB", (W * 2 + 6, n * (H * 2 + 12)), (90, 90, 90)); d = ImageDraw.Draw(S)
    for i in range(n):
        for j, (p, q) in enumerate(((r[i * 3 + 1], "ANTES"), (r[i * 3 + 2], "DESPUÉS"))):
            im = Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS)
            for k, (v, t) in enumerate(((im, ""), (tele(im), " · modo tele"))):
                x, y = j * (W + 6), i * (2 * H + 12) + k * (H + 3); S.paste(v, (x, y)); d.text((x + 12, y + 10), f"{q} · {r[i * 3]}{t}", font=f, fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    S.save(s, quality=93)
