# -*- coding: utf-8 -*-
"""Cuadros sueltos en 1080p para las piezas a pantalla completa (capturas/<nombre>.png).  python _capturas.py nombre=ID@seg ..."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "capturas"); T = os.path.join(D, "_t"); os.makedirs(T, exist_ok=True)
def uno(a):
    n, r = a.split("="); v, s = r.split("@"); s = float(s); m = os.path.join(T, n + ".mp4")
    if os.path.exists(m): os.remove(m)
    subprocess.run(["yt-dlp", "-q", "--no-warnings", "-f", "bv[height<=1080][vcodec^=avc]/bv[height<=1080]", "--force-keyframes-at-cuts", "--download-sections", f"*{s-.5}-{s+1.5}", "--remux-video", "mp4", "-o", m, "https://youtu.be/" + v], capture_output=True, timeout=100)
    p = os.path.join(D, n + ".png"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.5", "-i", m, "-frames:v", "1", "-vf", "scale=1920:1080", p], capture_output=True)
    return n, "ok" if os.path.exists(p) else "FALLO"
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(uno, sys.argv[1:]): print(*r)
