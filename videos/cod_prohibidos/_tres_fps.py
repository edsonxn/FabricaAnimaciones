# -*- coding: utf-8 -*-
"""Kino, Der Riese y Verrückt a 3 cuadros por segundo (símbolos nazis): python _tres_fps.py 23 25 ... -> previews/tres_N.jpg"""
import subprocess, sys, json, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
B = {b["id"]: b for b in json.load(open("beats.json", encoding="utf-8"))}; W, H, N = 213, 120, 9
def f(n):
    i = f"scene-{int(n):03d}"; L = B[i]["t1"] - B[i]["t0"] + .4
    r = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-t", f"{L:.2f}", "-i", f"medios/{i}.mp4", "-vf", f"fps=3,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return [(n, k, x) for k, x in enumerate(np.frombuffer(r, "u1").reshape(-1, H, W, 3))]
with ThreadPoolExecutor(3) as ex: T = [x for g in ex.map(f, sys.argv[1:]) for x in g]
for h in range(0, len(T), N * 15):
    g = T[h:h + N * 15]; s = Image.new("RGB", (W * N, H * 15)); d = ImageDraw.Draw(s)
    for q, (n, k, x) in enumerate(g):
        p = (q % N * W, q // N * H); s.paste(Image.fromarray(x), p); d.text((p[0] + 3, p[1] + 2), f"{n}·{k/3:.1f}", fill="yellow")
    s.save(f"previews/tres_{h // (N * 15)}.jpg", quality=85)
print(len(T), "cuadros")
