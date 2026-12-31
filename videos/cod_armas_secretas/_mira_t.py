# -*- coding: utf-8 -*-
"""Efectos en los segundos dados, en grande:  python _mira_t.py 523.6 562 … → previews/mira_t.jpg"""
import os, sys
sys.path[:0] = [os.path.abspath("."), os.path.abspath("../../nucleo")]
import cv2, numpy as np
import secuencia_fx as FX
c = FX.cargar(); base = np.full((1080, 1920, 3), (120, 140, 128), np.uint8); M = []
for t in map(float, sys.argv[1:]):
    m = cv2.resize(c.aplicar(base.copy(), t), (800, 450), interpolation=cv2.INTER_AREA)
    cv2.putText(m, f"{t}", (8, 440), 0, .6, (0, 0, 0), 2); M.append(m)
M += [np.zeros_like(M[0])] * (-len(M) % 2)
cv2.imwrite("previews/mira_t.jpg", np.vstack([np.hstack(M[i:i + 2]) for i in range(0, len(M), 2)]), [1, 88])
