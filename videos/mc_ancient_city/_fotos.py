# -*- coding: utf-8 -*-
"""Fotos del juego (medios/wiki/) con acercamiento lento → bodega/_crudo/FOTO_<n>@0-<s>.mp4, para frases sin video. Solo procesador."""
import os, subprocess, sys
import numpy as np, cv2
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# nombre: (foto, segundos, centro inicial x,y y zoom, centro final x,y y zoom)
F = {"centro": ("Ancient_city_center.png", 9, (.50, .55, 1.02), (.41, .53, 1.45)),
     "centro2": ("Ancient_city_center.png", 5, (.41, .53, 2.3), (.41, .53, 1.5)),
     "pasillos": ("Ancient_city_hallways.png", 5, (.30, .50, 1.1), (.62, .45, 1.3)),
     "pasillos2": ("Ancient_city_hallways.png", 5, (.60, .30, 1.9), (.40, .55, 1.3)),
     "pozas": ("Ancient_city_pools.png", 5, (.50, .50, 1.35), (.42, .45, 1.1)),
     "pozas2": ("Ancient_city_pools.png", 5, (.70, .30, 1.3), (.45, .30, 1.6)),
     "puerta": ("Ancient_city_piston_door.png", 5, (.50, .50, 1.02), (.50, .50, 1.3)),
     "puerta2": ("Ancient_city_piston_door.png", 5, (.35, .45, 1.7), (.55, .45, 1.45)),
     "salon": ("Ancient_city_basement_1.png", 5, (.30, .60, 1.3), (.45, .60, 1.1)),
     "salon2": ("Ancient_city_basement_1.png", 5, (.65, .25, 1.9), (.60, .35, 1.4)),
     "boceto": ("Deep_dark_concept.jpg", 6, (.50, .72, 1.05), (.50, .32, 1.1)),
     "puente": ("MCD2_Deep_Dark_portal_bridge.png", 5, (.50, .60, 1.05), (.48, .35, 1.4)),
     "dungeons": ("MCD2_Screenshot_5.png", 6, (.50, .55, 1.4), (.50, .45, 1.05)),
     "sift": ("MCD2_Sift_ambience_1.png", 8, (.35, .50, 1.1), (.65, .55, 1.35)),
     "sift2": ("MCD2_Sift_ambience_1.png", 5, (.80, .70, 2.2), (.60, .55, 1.5)),
     "portal": ("MCD2_portal_concept_art.jpg", 5, (.50, .50, 1.05), (.50, .45, 1.5)),
     "portal2": ("MCD2_portal_concept_art.jpg", 5, (.30, .60, 1.6), (.60, .50, 1.4))}
CLARO = {"centro": 1.55, "centro2": 1.5, "pasillos": 1.5, "pasillos2": 1.5, "pozas": 1.6, "pozas2": 1.6, "boceto": 1.3, "puente": 1.7, "dungeons": 1.3}   # gamma: son capturas muy oscuras
W, H = 1920, 1080
for n, (f, seg, a, b) in F.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    im = cv2.imread(f"medios/wiki/{f}"); h, w = im.shape[:2]
    if n in CLARO: im = (255 * (im / 255.) ** (1 / CLARO[n])).astype("uint8")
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
