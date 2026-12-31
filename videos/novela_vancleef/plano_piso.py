# -*- coding: utf-8 -*-
"""Planta de lo que estorba al caminar: python plano_piso.py <escena> x0 x1 z0 z1 piso → previews/piso_<escena>.jpg (rojo = estorba entre la rodilla y la cabeza, gris = suelo, líneas = rutas con su segundo)"""
import sys, numpy as np, prev, pisadas
from PIL import Image, ImageDraw
n = sys.argv[1]; x0, x1, z0, z1, y = map(float, sys.argv[2:7]); q = prev.Toma(n); M = pisadas.mundo(q, (x0, x1, z0, z1)); E = min(1300 / (x1 - x0), 1000 / (z1 - z0)); W, H = int((x1 - x0) * E), int((z1 - z0) * E); im = np.zeros((H, W, 3), np.uint8) + 25
for T, nom, de, a in M:
    p, _ = pisadas.muestra(T); i, j = ((p[:, 0] - x0) * E).astype(int), ((p[:, 2] - z0) * E).astype(int); ok = (i >= 0) & (i < W) & (j >= 0) & (j < H); h = p[:, 1] - y
    for lo, hi, c in ((-.3, .15, (80, 80, 80)), (.3, 1.7, (210, 60, 50))): k = ok & (h > lo) & (h < hi); im[j[k], i[k]] = c if nom in [g.split("/")[-1].split("\\")[-1][:-4] for g in q.sets] else (230, 170, 40) if lo > 0 else c
im = Image.fromarray(im); d = ImageDraw.Draw(im); C = ("#6cf", "#f9c", "#9f9", "#ff6", "#c9f", "#fff", "#f96"); k = 0
for i, c in q.act.items():
    P = []
    for t in np.arange(q.D["de"], q.D["a"], .1):
        w = q.tr(i, t)
        if not w.get("oculto"): p = q.pos(i, t); P.append(((p[0] - x0) * E, (p[2] - z0) * E, t - q.D["de"]))
    if not any(0 < a < W and 0 < b < H for a, b, _ in P): continue
    col = C[k % 7]; k += 1; d.line([p[:2] for p in P], fill=col, width=2); u = None
    for a, b, t in P:
        if u is None or abs(a - u[0]) + abs(b - u[1]) > 45: d.ellipse((a - 4, b - 4, a + 4, b + 4), outline=col); d.text((a + 5, b - 5), f"{i} {t:.0f}", col); u = (a, b)
for v in range(int(x0), int(x1) + 1): d.text(((v - x0) * E, 0), str(v), "white"); d.line(((v - x0) * E, 0, (v - x0) * E, H), fill="#334")
for v in range(int(z0), int(z1) + 1): d.text((0, (v - z0) * E), str(v), "white"); d.line((0, (v - z0) * E, W, (v - z0) * E), fill="#334")
im.save(f"previews/piso_{n}.jpg", quality=88)
