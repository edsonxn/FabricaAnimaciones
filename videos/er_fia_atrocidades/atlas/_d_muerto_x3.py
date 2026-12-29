# -*- coding: utf-8 -*-
"""python _d_muerto_x3.py. Igual que el abrazo: la lámina solo mide 368x476: se reescala ×3 con el mismo ESRGAN de los mapas (color) y el alfa suave aparte. Va por turno.py."""
import os, sys
import cv2, numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..", "..", "..", "nucleo", "atlas3d")))
from reescalar import red, x4
a = cv2.imread(os.path.join(AQUI, "fotos", "d_muerto.png"), cv2.IMREAD_UNCHANGED); al = a[..., 3]
# el color de la figura se extiende fuera del borde para que no entre un halo del fondo
rgb = cv2.inpaint(a[..., :3], (al < 128).astype(np.uint8), 5, cv2.INPAINT_TELEA)
o = x4(rgb, red()); W, H = a.shape[1] * 3, a.shape[0] * 3
o = cv2.resize(o, (W, H), interpolation=cv2.INTER_AREA); b = cv2.resize(rgb, (W, H), interpolation=cv2.INTER_LANCZOS4); o = cv2.addWeighted(o, .82, b, .18, 0)
A = cv2.GaussianBlur(cv2.resize(al, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32), (0, 0), 1.6); A = np.clip((A - 128) * 2.2 + 118, 0, 255)
cv2.imwrite(os.path.join(AQUI, "fotos", "d_muerto_x3.png"), np.dstack([o, A.astype(np.uint8)])); print("ok", o.shape)
