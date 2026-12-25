# -*- coding: utf-8 -*-
"""Hoja de los letreros 2D puestos sobre los cuadros de prueba de cada toma Atlas (sin render).
Uso: python _sobre_tomas.py <n> P15A P14B …  → previews/sobre_tomas_<n>_NN.jpg. Solo cuadros con algún letrero encima.
Con --video toma los cuadros del mp4 ya renderizado (atlas/render/<toma>.mp4), uno cada 0.8 s y en los bordes de cada letrero."""
import glob
import os
import re
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw

import efectos as e

VIDEO = "--video" in sys.argv
if VIDEO:
    sys.argv.remove("--video")


def cuadros(nm):
    """[(t, imagen)] de la toma: del mp4 renderizado (--video) o de la última carpeta de cuadros."""
    if VIDEO:
        c = cv2.VideoCapture(f"atlas/render/{nm}.mp4")
        fps, n = c.get(5), int(c.get(7))
        t0, ts = e.PLAN[nm][0], set()
        for d in (x for x in e.FX if x.get("fn")):
            a, b = d["en"] - t0, d["en"] - t0 + d["dur"]
            if b > 0 and a < n / fps:
                a, b = max(a, 0) + .3, min(b, n / fps) - .3
                ts |= {round(x, 2) for x in np.append(np.arange(a, b, .8), b)}
        for t in sorted(ts):
            c.set(1, int(t * fps))
            ok, im = c.read()
            if ok:
                yield t, Image.fromarray(im[..., ::-1])
        return
    us = [u for u in glob.glob(f"atlas/previews/tomas/{nm}/*/") if glob.glob(u + "*.jpg")]
    if not us:
        print("sin cuadros", nm); return
    for f in sorted(glob.glob(max(us, key=os.path.getmtime) + "*.jpg")):
        yield float(re.search(r"_([\d.]+)\.jpg$", f)[1]), Image.open(f)


celdas = []
for nm in sys.argv[2:]:
    t0, t1 = e.PLAN[nm]
    for t, im in cuadros(nm):
        act = [d for d in e.FX if d.get("fn") and d["en"] <= t0 + t < d["en"] + d["dur"]]
        if not act:
            continue
        im = im.convert("RGBA").resize((1920, 1080))
        for d in act:
            c = d["fn"](t0 + t - d["en"], d["dur"], None)
            c = Image.fromarray(np.ascontiguousarray(c[..., [2, 1, 0, 3]]), "RGBA")
            lz = Image.new("RGBA", im.size)                        # como secuencia_fx: x, y = centro de la pieza
            lz.paste(c, (int(d.get("x", .5) * 1920 - c.width / 2), int(d.get("y", .5) * 1080 - c.height / 2)))
            im.alpha_composite(lz)
        im = im.convert("RGB").resize((640, 360))
        ImageDraw.Draw(im).text((6, 344), f"{nm} {t:.2f}", fill=(255, 255, 0))
        celdas.append(im)
for i in range(0, len(celdas), 12):
    h = Image.new("RGB", (1920, 1440))
    for j, c in enumerate(celdas[i:i + 12]):
        h.paste(c, (j % 3 * 640, j // 3 * 360))
    h.save(f"previews/sobre_tomas_{sys.argv[1]}_{i // 12 + 1:02d}.jpg", quality=86)
print(sys.argv[1], len(celdas), "cuadros")
