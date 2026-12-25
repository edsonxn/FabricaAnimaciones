# -*- coding: utf-8 -*-
"""perfil del relieve de cada diorama (altura sobre su base, en unidades del motor) hacia el sur, SO, SE y norte del centro"""
import json, sys, os
import numpy as np
from PIL import Image
AQ = os.path.dirname(os.path.abspath(__file__))
for n in sys.argv[1:]:
    D = json.load(open(f"{AQ}/diorama/{n}.json")); im = np.asarray(Image.open(f"{AQ}/diorama/{n}_alt.png")).astype(float)
    im = im[..., 0] if im.ndim == 3 else im
    im = im / (65535 if im.max() > 255 else 255)
    u0, v0, u1, v1 = D["caja"]; H, W = im.shape
    def h(u, v):
        x = (u - u0) / (u1 - u0) * (W - 1); y = (v - v0) / (v1 - v0) * (H - 1)
        return im[int(np.clip(y, 0, H - 1)), int(np.clip(x, 0, W - 1))] * D["alto"] + D["zocalo"]
    u, v = D["uv"]; R = (u1 - u0) / 2 / 1.35 * 100
    print(n, "R", round(R, 2), "centro", round(h(u, v), 2))
    for nom, a in (("S", 90), ("SO", 125), ("SE", 55), ("E", 0), ("O", 180), ("N", 270)):
        a = np.radians(a); print("  ", nom, [round(h(u + r * np.cos(a) / 100, v + r * np.sin(a) / 100), 2) for r in np.linspace(0, R, 9)])
