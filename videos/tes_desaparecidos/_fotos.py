# -*- coding: utf-8 -*-
"""Fotos del juego (pantallas/) con acercamiento lento → bodega/_crudo/FOTO_<n>@0-<s>.mp4, para frases sin video. Solo procesador."""
import os, subprocess, sys
import numpy as np, cv2
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# nombre: (foto, segundos, centro inicial x,y y zoom, centro final x,y y zoom)
F = {"riften": ("orfanato", 12, (.42, .50, 1.05), (.62, .52, 1.30)),
     "botica": ("botica", 10, (.40, .50, 1.30), (.55, .48, 1.08)),
     "vilemyr": ("vilemyr", 10, (.48, .50, 1.05), (.54, .56, 1.28)),
     "guardia": ("guardia_brumosa", 45, (.50, .62, 1.05), (.46, .32, 1.75)),
     "guardia2": ("guardia_brumosa", 9, (.60, .40, 1.45), (.50, .55, 1.08)),
     "hroldan": ("hroldan", 12, (.50, .50, 1.05), (.50, .50, 1.30)),
     "aserradero": ("aserradero", 30, (.50, .50, 1.05), (.50, .50, 1.35))}
W, H = 1920, 1080
for n, (f, seg, a, b) in F.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    im = cv2.imread(f"pantallas/{f}.jpg"); h, w = im.shape[:2]
    k = 1.6 * max(W / w, H / h); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4); h, w = im.shape[:2]
    im = cv2.addWeighted(im, 1.25, cv2.GaussianBlur(im, (0, 0), 2.2), -.25, 0); base = max(W / w, H / h)
    o = f"bodega/_crudo/FOTO_{n}@0-{seg}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264",
                          "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", o], stdin=subprocess.PIPE)
    N = seg * 30
    for i in range(N):
        u = i / (N - 1); cx, cy, z = (a[q] + (b[q] - a[q]) * u for q in range(3)); s = base * z
        x = min(max(cx * w * s, W / 2), w * s - W / 2); y = min(max(cy * h * s, H / 2), h * s - H / 2)
        p.stdin.write(cv2.warpAffine(im, np.float32([[s, 0, W / 2 - x], [0, s, H / 2 - y]]), (W, H), flags=cv2.INTER_AREA if s < .7 else cv2.INTER_LINEAR).tobytes())
    p.stdin.close(); p.wait(); print(o)
