# -*- coding: utf-8 -*-
"""Mis efectos encima de las tomas 3D ya dibujadas: qué estorba y qué repite. → previews/tomas_N.jpg"""
import os, sys
sys.path[:0] = [os.path.abspath("."), os.path.abspath("../../nucleo")]
import cv2, numpy as np
import secuencia_fx as FX
c = FX.cargar()
V = [d for d in c.fx if d["tipo"] == "video"]
M = []
for d in sorted((x for x in c.fx if x["tipo"] == "mg"), key=lambda x: x["de"]):
    t = max(d["de"] + .5, min(d["a"] - .6, (d["de"] + d["a"]) / 2 + .3))
    if not any(v["de"] <= t < v["a"] for v in V):
        continue
    f = c.aplicar(np.zeros((1080, 1920, 3), np.uint8), t)
    m = cv2.resize(f, (640, 360), interpolation=cv2.INTER_AREA)
    cv2.rectangle(m, (0, 0), (640, 20), (20, 18, 18), -1)
    cv2.putText(m, f"{t:.1f} {d.get('nombre')}".encode("ascii", "replace").decode(), (4, 15), 0, .5, (90, 214, 255), 1, cv2.LINE_AA)
    M.append(m)
for h in range(0, len(M), 12):
    g = M[h:h + 12]; g += [np.zeros_like(M[0])] * (-len(g) % 3)
    cv2.imwrite(f"previews/tomas_{h // 12 + 1}.jpg", np.vstack([np.hstack(g[i:i + 3]) for i in range(0, len(g), 3)]), [1, 86])
print(len(M))
