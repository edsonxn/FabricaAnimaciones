# -*- coding: utf-8 -*-
"""Cada toma 3D dibujada con TODO lo que lleva encima, un cuadro cada `paso` s → previews/tomas_N.jpg   python _hoja_tomas.py [paso]"""
import os, sys
sys.path[:0] = [os.path.abspath("."), os.path.abspath("../../nucleo")]
import cv2, numpy as np
import secuencia_fx as FX
paso = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
c = FX.cargar(); M = []
for v in sorted((d for d in c.fx if d["tipo"] == "video"), key=lambda d: d["de"]):
    for t in np.arange(v["de"] + .6, v["a"] - .2, paso):
        m = cv2.resize(c.aplicar(np.zeros((1080, 1920, 3), np.uint8), float(t)), (480, 270), interpolation=cv2.INTER_AREA)
        n = os.path.basename(str(v.get("ruta", v.get("nombre", ""))))[:-4]
        cv2.putText(m, f"{n} {t:.1f}", (4, 14), 0, .45, (0, 0, 0), 3); cv2.putText(m, f"{n} {t:.1f}", (4, 14), 0, .45, (90, 214, 255), 1, cv2.LINE_AA); M.append(m)
for h in range(0, len(M), 24):
    g = M[h:h + 24]; g += [np.zeros_like(M[0])] * (-len(g) % 4)
    cv2.imwrite(f"previews/tomas_{h // 24 + 1}.jpg", np.vstack([np.hstack(g[i:i + 4]) for i in range(0, len(g), 4)]), [1, 86])
print(len(M))
