# -*- coding: utf-8 -*-
"""Hoja de TODOS los efectos en su estado final sobre fondo claro (sin clips, solo procesador).  python _hoja_efectos.py [pref]"""
import os, sys
sys.path[:0] = [os.path.abspath("."), os.path.abspath("../../nucleo")]
import cv2, numpy as np
import secuencia_fx as FX
c = FX.cargar()
pref = sys.argv[1] if len(sys.argv) > 1 else "ef_"
ev = sorted((max(d["de"] + .3, d["a"] - .75), d.get("nombre", d["tipo"])) for d in c.fx if d["tipo"] == "mg")
base = cv2.GaussianBlur(np.random.default_rng(1).integers(90, 200, (1080, 1920, 3), np.uint8), (0, 0), 9)
base = np.clip(base.astype(int) + np.array((-10, 10, 0)), 0, 255).astype(np.uint8)
M = []
ev = [e for e in ev if len(sys.argv) < 3 or any(k in e[1] for k in sys.argv[2].split(","))]
for t, n in ev:
    f = c.aplicar(base.copy(), t)
    m = cv2.resize(f, (480, 270), interpolation=cv2.INTER_AREA)
    cv2.rectangle(m, (0, 0), (480, 20), (20, 18, 18), -1)
    cv2.putText(m, f"{t:.1f} {n}".encode("ascii", "replace").decode(), (4, 15), 0, .45, (90, 214, 255), 1, cv2.LINE_AA)
    M.append(m)
for h in range(0, len(M), 24):
    g = M[h:h + 24]; g += [np.zeros_like(M[0])] * (-len(g) % 4)
    cv2.imwrite(f"previews/{pref}{h // 24 + 1}.jpg", np.vstack([np.hstack(g[i:i + 4]) for i in range(0, len(g), 4)]), [1, 88])
print(len(M), "efectos")
