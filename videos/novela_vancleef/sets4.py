# -*- coding: utf-8 -*-
"""Lomas del fondo de Arroyo de la Luna: python sets4.py → set/lomas_arroyo.glb (anexo de «arroyo»). Un anillo bajo detrás de todo: tapa los huecos de cielo que quedaban al pie de los cerros (se corta ahí la casilla del mapa)."""
import math, numpy as np
from PIL import Image
from sets2 import nuevo, A
s, v = nuevo(); r = np.random.default_rng(3); n = 240; a = np.linspace(0, 2 * math.pi, n + 1); h = 10 + 2.2 * np.sin(a * 5 + 1) + 1.6 * np.sin(a * 11) + .9 * np.sin(a * 23 + 2); R = 236; P, N, U, I = [], [], [], []
for i in range(n + 1):
    c, q = math.cos(a[i]), math.sin(a[i])
    for k, (y, d) in enumerate(((-25, 0), (h[i] * .45, 4), (h[i], 14))): P.append([c * (R + d), y, q * (R + d)]); m = np.array([-c, .55, -q]); N.append((m / np.linalg.norm(m)).tolist()); U.append([i / 6, k / 2])
    if i < n: o = i * 3; I += [[o + k, o + 3 + k, o + 1 + k] for k in (0, 1)] + [[o + 1 + k, o + 3 + k, o + 4 + k] for k in (0, 1)]; I += [t[::-1] for t in I[-4:]]
g = r.normal(0, 1, (64, 64)); g = np.asarray(Image.fromarray(((g - g.min()) / np.ptp(g) * 255).astype(np.uint8)).resize((256, 256), Image.BICUBIC), np.float32)[..., None] / 255; im = np.array([86, 76, 58], np.float32) * (.75 + .5 * g)
m = s.textura(Image.fromarray(im.clip(0, 255).astype(np.uint8)), "lomas", .97); s.malla(P, N, U, I, m, "lomas"); s.guarda(A + "/set/lomas_arroyo.glb")
