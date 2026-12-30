# -*- coding: utf-8 -*-
"""¿Parpadea? Para cada tercia de cuadros seguidos, cuánto se aparta el de en medio del promedio de sus vecinos (0-255), ya alineados: el movimiento de cámara se cancela y queda el temblor.
  python -X utf8 parpadeo_v2.py T8_porton [t0 t1]"""
import os, sys
import cv2, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); n = sys.argv[1]; W = [float(x) for x in sys.argv[2:4]]
def lee(p, a, b):
    c = cv2.VideoCapture(p); c.set(1, a); R = []
    for _ in range(b - a): ok, f = c.read(); R.append(cv2.resize(cv2.cvtColor(f, 6), (960, 540), interpolation=cv2.INTER_AREA).astype(np.float32)) if ok else None
    return R
N = int(cv2.VideoCapture(os.path.join(A, "final_v2", n + ".mp4")).get(7)); T = [int(q * 30) for q in W] if W else None
for d in ("render", "_v2/render"):
    p = os.path.join(A, d, n + ".mp4"); R = []
    for s in ([T[0]] if T else np.linspace(15, N - 25, 10).astype(int)):
        F = lee(p, int(s), T[1] if T else int(s) + 9)
        for i in range(1, len(F) - 1):
            q = []
            for g in (F[i - 1], F[i + 1]):
                M = np.eye(2, 3, dtype=np.float32)
                try: _, M = cv2.findTransformECC(F[i], g, M, cv2.MOTION_AFFINE, (3, 20, 1e-4))
                except cv2.error: pass
                q.append(cv2.warpAffine(g, M, (960, 540), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE))
            e = np.abs(F[i] - (q[0] + q[1]) / 2)[20:-20, 20:-20]; lum = F[i].mean() - (F[i - 1].mean() + F[i + 1].mean()) / 2; R.append((e.mean(), np.percentile(e, 99), abs(lum)))
    R = np.array(R); print(f"{n} {'VIEJA' if d == 'render' else 'NUEVA'}: temblor medio {np.median(R[:, 0]):.2f} · p99 {np.median(R[:, 1]):.1f} · peor {R[:, 0].max():.2f} · salto de luz {R[:, 2].max():.2f}")
