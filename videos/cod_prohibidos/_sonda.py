# -*- coding: utf-8 -*-
"""Tira de cuadros de un video sin bajarlo entero: python _sonda.py ID@desde-hasta/paso ... -> previews/_sonda.jpg"""
import io, subprocess, sys, json, os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
C = "previews/_urls.json"; U = {}
def url(v):
    if v not in U:
        U[v] = subprocess.run(["yt-dlp", "-q", "--no-warnings", "-f", "bv[height<=360][vcodec^=avc]/bv[height<=360]", "-g", "https://youtu.be/" + v], capture_output=True, text=True).stdout.strip()
    return U[v]
P = []
for a in sys.argv[1:]:
    v, r = a.split("@"); r, st = (r.split("/") + ["2"])[:2]; x, y = map(float, r.split("-")); s = x
    while s <= y + .01: P.append((v, s)); s += float(st)
with ThreadPoolExecutor(5) as ex: list(ex.map(url, sorted({p[0] for p in P})))
def c(p):
    for _ in range(4):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{p[1]:.2f}", "-i", url(p[0]), "-frames:v", "1", "-vf", "scale=240:135", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True, timeout=60).stdout
        if r: return Image.open(io.BytesIO(r)).convert("RGB")
    return Image.new("RGB", (240, 135), "red")
with ThreadPoolExecutor(4) as ex: I = list(ex.map(c, P))
N = 7; h = Image.new("RGB", (240 * N, 135 * ((len(P) + N - 1) // N))); d = ImageDraw.Draw(h)
for i, (p, m) in enumerate(zip(P, I)):
    x, y = i % N * 240, i // N * 135; h.paste(m, (x, y)); d.rectangle((x, y + 121, x + 130, y + 135), fill="black"); d.text((x + 3, y + 123), f"{p[0][:8]}@{p[1]:.1f}", fill="yellow")
h.save("previews/_sonda.jpg", quality=82); print(len(P))
