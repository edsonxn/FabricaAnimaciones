# -*- coding: utf-8 -*-
"""Vista rápida (CPU, segundos) de piezas sueltas en su cuadro final sobre un clip.  python _mini_fx.py <texto en el nombre> …"""
import sys, os
sys.path[:0] = [os.path.join("..", "..", "nucleo"), "."]
import cv2, numpy as np
import importlib.util as U; _s = U.spec_from_file_location("efx", "efectos.py"); E = U.module_from_spec(_s); _s.loader.exec_module(E)
L = [f for f in E.FX if f["tipo"] == "mg" and any(a in f["nombre"] for a in sys.argv[1:])]
fondos = [f"medios/scene-{n:03d}.mp4" for n in (21, 46, 48, 81, 101, 108, 5, 59)]; S = []
for i, f in enumerate(L):
    c = cv2.VideoCapture(fondos[i % len(fondos)]); c.set(cv2.CAP_PROP_POS_MSEC, 2500); _, b = c.read(); b = cv2.resize(b, (1920, 1080)).astype("f4")
    n = len(f.get("marcas") or []); dur = f.get("dur") or max(4., n + 3)
    a = f["fn"](dur * .8, dur, [.4 + .5 * k for k in range(n)]).astype("f4"); h, w = a.shape[:2]
    x, y = int(f["x"] * 1920 - w / 2), int(f["y"] * 1080 - h / 2)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(1920, x + w), min(1080, y + h)
    if x < -50 or y < -50 or x + w > 1970 or y + h > 1130: print("BORDE", f["nombre"], x, y, w, h)
    p = a[y0 - y:y1 - y, x0 - x:x1 - x]; al = p[..., 3:] / 255
    b[y0:y1, x0:x1] = p[..., :3] * (al if a[..., :3].max() > 0 and (a[..., :3] > a[..., 3:] + 2).any() else 1) + b[y0:y1, x0:x1] * (1 - al)
    m = cv2.resize(np.clip(b, 0, 255).astype("u1"), (480, 270), interpolation=cv2.INTER_AREA); S.append(m)
while len(S) % 4: S.append(np.zeros((270, 480, 3), "u1"))
cv2.imwrite("previews/mini_fx.jpg", np.vstack([np.hstack(S[i:i + 4]) for i in range(0, len(S), 4)])); print(len(L))
