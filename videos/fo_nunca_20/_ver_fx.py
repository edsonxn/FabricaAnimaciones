# -*- coding: utf-8 -*-
"""Cuadro de cada efecto sobre fondo liso, sin GPU ni clips.  python _ver_fx.py <parte> <de>  ·  python _ver_fx.py hoja"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw
D = "previews/_fx"; os.makedirs(D, exist_ok=True)
if sys.argv[1] == "hoja":
    fs = sorted(os.listdir(D)); C, N = 6, 48
    for p in range(0, len(fs), N):
        g = fs[p:p + N]; H = Image.new("RGB", (C * 322, 182 * ((len(g) + C - 1) // C)))
        for i, x in enumerate(g): H.paste(Image.open(f"{D}/{x}"), (i % C * 322, i // C * 182))
        H.save(f"previews/fxs_{p // N + 1}.jpg", quality=88)
    print(len(fs)); sys.exit()
import secuencia_fx as S
k, n = int(sys.argv[1]), int(sys.argv[2])
for i, f in enumerate(S.cargar().fx):
    if len(sys.argv) > 3 and sys.argv[3] not in f.get("nombre", ""): continue
    if i % n != k or f.get("tipo") != "mg": continue
    dur = f["a"] - f["de"]; mk = f["_marcas"]; et = f["nombre"].startswith("etiqueta")
    for s, t in (("a", min(1.3, mk[0] - .1 if mk else 1.3)), ("b", dur * .82)) if et else (("b", dur * .8),):
        try: a = f["fn"](t, dur, mk)
        except Exception as e: print("FALLA", f["nombre"], repr(e)[:150]); continue
        b = np.full((1080, 1920, 3), (96, 120, 84), np.uint8)
        h, w = a.shape[:2]; y0, x0 = int(f.get("y", .5) * 1080 - h / 2), int(f.get("x", .5) * 1920 - w / 2)
        if y0 < -30 or x0 < -30 or y0 + h > 1110 or x0 + w > 1950:
            al = a[..., 3] > 40; ys, xs = np.where(al)
            if len(ys) and (y0 + ys.min() < 0 or x0 + xs.min() < 0 or y0 + ys.max() > 1080 or x0 + xs.max() > 1920): print("SE SALE", f["nombre"], x0 + xs.min(), x0 + xs.max(), y0 + ys.min(), y0 + ys.max())
        Y0, X0, Y1, X1 = max(0, y0), max(0, x0), min(1080, y0 + h), min(1920, x0 + w)
        r = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; q = r[..., 3:] / 255.
        b[Y0:Y1, X0:X1] = b[Y0:Y1, X0:X1] * (1 - q) + r[..., :3] * q
        im = Image.fromarray(b[..., ::-1]).resize((320, 180), Image.LANCZOS)
        ImageDraw.Draw(im).text((3, 2), f"{f['de']:.0f}s", fill="white"); im.save(f"{D}/{i:03d}{s}.jpg", quality=90)
