# -*- coding: utf-8 -*-
"""Hoja de una o varias tomas con sus letreros → previews/una.jpg   python _hoja_una.py P8B,P5A [paso]"""
import os, sys
sys.path[:0] = [os.path.abspath("."), os.path.abspath("../../nucleo")]
import cv2, numpy as np
import secuencia_fx as FX
Q = sys.argv[1].split(","); paso = float(sys.argv[2]) if len(sys.argv) > 2 else .8
c = FX.cargar(); M = []
for v in sorted((d for d in c.fx if d["tipo"] == "video"), key=lambda d: d["de"]):
    n = os.path.basename(str(v.get("ruta", v.get("nombre", ""))))[:-4]
    if not any(q in n for q in Q): continue
    for t in np.arange(v["de"] + .3, v["a"] - .05, paso):
        m = cv2.resize(c.aplicar(np.zeros((1080, 1920, 3), np.uint8), float(t)), (480, 270), interpolation=cv2.INTER_AREA)
        cv2.putText(m, f"{n} {t - v['de']:.1f}", (4, 14), 0, .45, (90, 214, 255), 1, cv2.LINE_AA); M.append(m)
M += [np.zeros((270, 480, 3), np.uint8)] * (-len(M) % 5)
cv2.imwrite("previews/una.jpg", np.vstack([np.hstack(M[i:i + 5]) for i in range(0, len(M), 5)]), [1, 86]); print(len(M))
