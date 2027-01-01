# -*- coding: utf-8 -*-
"""Cuadros del video ya armado (clip + efectos) en los segundos dados, sin render.  python _mira_t.py 595 628 …  → previews/mira_t.jpg"""
import os, sys, json
sys.path[:0] = [os.path.abspath("."), os.path.abspath("../../nucleo")]
import cv2, numpy as np
import secuencia_fx as FX
c = FX.cargar(); B = json.load(open("beats.json", encoding="utf8")); B = B if isinstance(B, list) else B["beats"]; M = []
for t in map(float, sys.argv[1:]):
    b = next(x for x in B if x["t0"] <= t < x["t1"]); v = cv2.VideoCapture(f"medios/{b['id']}.mp4"); v.set(0, (t - b["t0"]) * 1000)
    ok, f = v.read(); f = f if ok else np.zeros((1080, 1920, 3), np.uint8)
    m = cv2.resize(c.aplicar(cv2.resize(f, (1920, 1080)), t), (640, 360), interpolation=cv2.INTER_AREA)
    cv2.putText(m, f"{t:.1f}", (6, 20), 0, .6, (90, 214, 255), 2); M.append(m)
M += [np.zeros_like(M[0])] * (-len(M) % 3)
cv2.imwrite("previews/mira_t.jpg", np.vstack([np.hstack(M[i:i + 3]) for i in range(0, len(M), 3)]), [1, 86])
