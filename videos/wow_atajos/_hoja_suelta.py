# -*- coding: utf-8 -*-
"""Dibuja los efectos en su estado final sobre fondo claro, sin tiempos ni clips.  python _hoja_suelta.py i/n"""
import os, sys
sys.path[:0] = [os.path.abspath("."), os.path.abspath("../../nucleo")]
import cv2, numpy as np, efectos as E
i, n = (int(x) for x in sys.argv[1].split("/"))
import re as _re
D = sorted([d for g in E._GRUPOS for d in g], key=lambda d: d["en"])
if len(sys.argv) > 2: D = [d for d in D if _re.search(sys.argv[2], d["nombre"])]
D = D[len(D) * i // n:len(D) * (i + 1) // n]
base = cv2.GaussianBlur(np.random.default_rng(1).integers(90, 200, (1080, 1920, 3), np.uint8), (0, 0), 9)
M = []
for d in D:
    du = d["dur"]; c = d["fn"](max(.3, du - .75), du, d.get("marcas") or []); f = base.copy().astype(np.float32)
    if c is not None:
        h, w = c.shape[:2]; x, y = int(d["x"] * 1920 - w / 2), int(d["y"] * 1080 - h / 2); x0, y0, x1, y1 = max(0, x), max(0, y), min(1920, x + w), min(1080, y + h)
        q = c[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32); a = q[..., 3:] / 255; f[y0:y1, x0:x1] = f[y0:y1, x0:x1] * (1 - a) + q[..., :3] * a
    m = cv2.resize(f.astype(np.uint8), (480, 270), interpolation=cv2.INTER_AREA); cv2.rectangle(m, (0, 0), (480, 18), (20, 18, 18), -1)
    cv2.putText(m, f"{d['en']:.1f} +{du:.1f} {d['nombre'][:46]}".encode("ascii", "replace").decode(), (4, 14), 0, .42, (90, 214, 255), 1, cv2.LINE_AA); M.append(m)
M += [np.zeros_like(M[0])] * (-len(M) % 4)
cv2.imwrite(f"previews/suelta_{i}.jpg", np.vstack([np.hstack(M[k:k + 4]) for k in range(0, len(M), 4)]), [1, 86]); print(i, len(D))
