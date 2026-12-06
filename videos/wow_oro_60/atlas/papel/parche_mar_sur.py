# -*- coding: utf-8 -*-
"""mundo_sur: bajo y = 26500 (fondo de la pintura de Kalimdor) el papel REFLEJA el sur de Kalimdor; en x < 33000 se cambia por mar
(parche espejado del mar abierto), con 600 uds de fundido. Sirve a _papel/_base/_base_orla. Idempotente (usa copias _antes)."""
import json, os, shutil
import cv2, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(os.path.dirname(os.path.dirname(AQ)), "mapas", "_rects.json")))["mundo_sur"]["rect"]
(X0, Y0), (X1, Y1) = R
W_, H_ = X1 - X0, Y1 - Y0
for nombre, orla in (("mundo_sur_papel.jpg", 0), ("mundo_sur_base.jpg", 0), ("mundo_sur_base_orla.jpg", .35)):
    f = os.path.join(AQ, nombre); ant = os.path.join(AQ, "_antes_" + nombre)
    if not os.path.exists(ant): shutil.copy2(f, ant)
    im = cv2.imread(ant); h, w = im.shape[:2]
    ox0, oy0 = X0 - orla * W_, Y0 - orla * H_
    sx, sy = w / (W_ * (1 + 2 * orla)), h / (H_ * (1 + 2 * orla))
    px = lambda x: (x - ox0) * sx
    py = lambda y: (y - oy0) * sy
    pa = im[int(py(21300)):int(py(25000)), int(px(26300)):int(px(28000))].copy()
    pa = np.concatenate([pa, pa[:, ::-1]], 1)
    X = int(px(34500)); Yb = int(py(26400))
    cols = X
    t = np.tile(pa, (1, cols // pa.shape[1] + 1, 1))[:, :cols]
    filas = h - Yb
    t = np.tile(t, (filas // t.shape[0] + 1, 1, 1))
    for k in range(1, (filas // pa.shape[0]) + 2):                   # espejo vertical entre bloques
        pass
    t = t[:filas]
    m = np.zeros((h, w), np.float32)
    m[int(py(26500)):, :X] = 1
    rampa = np.clip((px(34500) - np.arange(w)) / (px(34500) - px(31500)), 0, 1).astype(np.float32)
    m *= rampa[None, :]
    ff = int(600 * sy)
    m = cv2.GaussianBlur(m, (0, 0), ff / 2.5)
    # no tocar la mitad este (EK): el fundido horizontal ya queda en X
    full = im.copy(); full[Yb:, :X] = t[:, :X] if t.shape[1] >= X else t
    out = (im * (1 - m[..., None]) + full * m[..., None]).astype(np.uint8)
    cv2.imwrite(f, out, [cv2.IMWRITE_JPEG_QUALITY, 92])
print("parche mar listo")
