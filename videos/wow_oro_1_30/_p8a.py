# -*- coding: utf-8 -*-
"""Tarjeta del Polvo mágico sobre los cuadros de P8A de c5 y de la última carpeta → previews/p8a_tarjeta.jpg."""
import glob, re
import numpy as np
from PIL import Image, ImageDraw
import efectos as e
t0 = e.PLAN["P8A"][0]; C = {}
for k in ("c5", "c6", "c7"):
    for f in glob.glob(f"atlas/previews/tomas/P8A/{k}/*.jpg"):
        t = float(re.search(r"_([\d.]+)\.jpg$", f)[1])
        if 10.35 < t < 16.5: C[t] = f
d = [x for x in e.FX if x.get("fn") and "polvo" in x.get("nombre", "") and abs(x["en"] - t0 - 10.4) < 1][0]
L = []
for t in sorted(C):
    im = Image.open(C[t]).convert("RGBA").resize((1920, 1080))
    if d["en"] <= t0 + t < d["en"] + d["dur"]:
        c = d["fn"](t0 + t - d["en"], d["dur"], None); c = Image.fromarray(np.ascontiguousarray(c[..., [2, 1, 0, 3]]), "RGBA")
        z = Image.new("RGBA", im.size); z.paste(c, (int(d.get("x", .5) * 1920 - c.width / 2), int(d.get("y", .5) * 1080 - c.height / 2))); im.alpha_composite(z)
    im = im.convert("RGB").resize((480, 270)); ImageDraw.Draw(im).text((5, 5), f"{t}", fill=(0, 0, 255)); L.append(im)
H = Image.new("RGB", (1920, 270 * -(-len(L) // 4)))
for i, x in enumerate(L): H.paste(x, (i % 4 * 480, i // 4 * 270))
H.save("previews/p8a_tarjeta.jpg", quality=88); print(len(L), sorted(C))
