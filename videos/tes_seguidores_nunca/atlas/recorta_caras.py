# -*- coding: utf-8 -*-
"""Recorta la CARA (R44) de cada retrato de UESP a mano (CAJA = cx, cy, lado en fracción): img/<slug>_cara.png (cerrada, medallas) y
../pegatinas/<slug>.png (algo más abierta, para Tlacuache). Luz subida en los retratos oscuros."""
import os
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
A = os.path.dirname(os.path.abspath(__file__))
CAJA = {"annekke": (.515, .125, .19), "belrand": (.512, .095, .19), "ciceron": (.528, .165, .19), "durak": (.425, .115, .2), "eola": (.495, .11, .17), "golldir": (.503, .085, .17),
        "illia": (.485, .105, .19), "iniciada": (.617, .115, .2), "kharjo": (.535, .125, .22), "serana": (.51, .115, .18), "stenvar": (.507, .11, .19), "sven": (.485, .105, .18),
        "sylgja": (.607, .115, .17), "talvas": (.483, .115, .19), "teldryn": (.483, .195, .22), "vigilancia": (.44, .30, .3)}
for s, (cx, cy, l) in CAJA.items():
    im = Image.open(f"{A}/img/caras_src/{s}.jpg").convert("RGB"); w = im.width
    for k, out, px in ((1.0, f"{A}/img/{s}_cara.png", 512), (1.45, f"{A}/../pegatinas/{s}.png", 700)):
        L = l * k * w; x0 = max(0, min(w - L, cx * w - L / 2)); y0 = max(0, cy * w - L * (.5 if k == 1 else .42))
        c = im.crop((int(x0), int(y0), int(x0 + L), int(y0 + L))).resize((px, px), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2, 90, 2))
        m = np.asarray(c.convert("L").crop((px // 4, px // 4, px * 3 // 4, px * 3 // 4))).mean()
        if m < 105: c = c.point(lambda v, g=max(.55, np.log(105 / 255) / np.log(m / 255)): int(255 * (v / 255) ** g))
        ImageEnhance.Color(c).enhance(1.1).save(out)
fs = list(CAJA); o = Image.new("RGB", (8 * 240, 4 * 240))
for i, s in enumerate(fs):
    o.paste(Image.open(f"{A}/img/{s}_cara.png").resize((240, 240)), (i % 8 * 240, i // 8 * 480)); o.paste(Image.open(f"{A}/../pegatinas/{s}.png").resize((240, 240)), (i % 8 * 240, i // 8 * 480 + 240))
o.save(f"{A}/rev/caras_hoja.jpg", quality=88)
