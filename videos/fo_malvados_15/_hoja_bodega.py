# -*- coding: utf-8 -*-
"""Hoja de contacto de cada video de bodega: python _hoja_bodega.py [id …] [--cada s] [--de s --a s] → previews/_bod/<id>_N.jpg (48 cuadros por hoja, con su segundo)"""
import os, subprocess, sys, json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs("previews/_bod", exist_ok=True)
A = sys.argv[1:]
def op(n, d):
    if n in A:
        i = A.index(n); v = float(A[i + 1]); del A[i:i + 2]; return v
    return d
cada, de, a = op("--cada", 0), op("--de", 0), op("--a", 0)
ids = A or [f[:-4] for f in os.listdir("bodega") if f.endswith(".mp4") and not os.path.exists(f"previews/_bod/{f[:-4]}_0.jpg")]
F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22)
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
def cua(p, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-ss", f"{t:.2f}", "-i", p, "-frames:v", "1", "-vf", "scale=320:180:force_original_aspect_ratio=decrease,pad=320:180:-1:-1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return Image.frombytes("RGB", (320, 180), r) if len(r) == 172800 else Image.new("RGB", (320, 180))
for i in ids:
    p = f"bodega/{i}.mp4"; D = dur(p); fin = min(a or D, D); c = cada or max(3, min(12, D / 96))
    T = [de + c * k for k in range(int((fin - de) / c))]
    with ThreadPoolExecutor(6) as ex: C = list(ex.map(lambda t: cua(p, t), T))
    for n in range(0, len(T), 48):
        im = Image.new("RGB", (320 * 6, 180 * 8))
        for k, (t, q) in enumerate(zip(T[n:n + 48], C[n:n + 48])):
            x, y = k % 6 * 320, k // 6 * 180; im.paste(q, (x, y)); d = ImageDraw.Draw(im)
            d.text((x + 5, y + 3), f"{t:.0f}", font=F, fill=(255, 255, 0), stroke_width=3, stroke_fill=(0, 0, 0))
        im.save(f"previews/_bod/{i}_{n // 48}.jpg", quality=80)
    print(i, f"{D:.0f}s cada {c:.1f}", len(T))
