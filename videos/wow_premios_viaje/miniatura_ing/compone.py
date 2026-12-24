# -*- coding: utf-8 -*-
"""Composición base para Flow: escena real de la toma Atlas P5B + modelo real de Negolash.  python compone.py fondo.png gigante.png sal.png"""
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
f, g, o = sys.argv[1:4]
F = Image.open(f).convert("RGB"); w = 1380; h = int(w * 9 / 16); x, y = 190, 150
F = F.crop((x, y, x + w, y + h)).resize((1376, 774), Image.LANCZOS)
F = ImageEnhance.Contrast(ImageEnhance.Color(F).enhance(1.25)).enhance(1.12)
G = Image.open(g).convert("RGBA"); H = 1130; G = G.resize((int(G.width * H / G.height), H), Image.LANCZOS)
a = np.asarray(G).copy().astype("f4"); corte = int(H * .56); y_ = np.arange(H)[:, None]
a[..., 3] *= np.clip((corte - y_) / 60, 0, 1); G = Image.fromarray(a.astype("u1"), "RGBA")
px, py = 1376 - G.width + 150, 28
F.paste(G, (px, py), G); F.save(o); print(F.size)
