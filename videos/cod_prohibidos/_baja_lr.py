# -*- coding: utf-8 -*-
"""Tramos en baja resolución + hoja con el segundo exacto cada 2 s (elegir clips con precisión).  python _baja_lr.py ID:t0-t1 ..."""
import os, subprocess, sys, glob
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_sb", "lr"); F = ImageFont.truetype("arialbd.ttf", 18)
def uno(a):
    v, r = a.split(":"); t0, t1 = map(int, r.split("-")); b = os.path.join(D, f"{v}_{t0}-{t1}")
    if not glob.glob(b + ".mp4"):
        subprocess.run(["yt-dlp", "-q", "--no-warnings", "-f", "bv[height<=360][ext=mp4]/bv[height<=480]", "--force-keyframes-at-cuts", "--download-sections", f"*{t0}-{t1}", "-o", b + ".mp4", "https://youtu.be/" + v], capture_output=True, timeout=100)
    os.makedirs(b, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", b + ".mp4", "-vf", "fps=1/2:round=down,scale=320:180", os.path.join(b, "%03d.jpg")], capture_output=True)
    fs = sorted(glob.glob(os.path.join(b, "*.jpg")))
    if not fs: return a, "FALLO"
    W = 8; H = -(-len(fs) // W); s = Image.new("RGB", (W * 320, H * 180 + 24)); g = ImageDraw.Draw(s); g.text((4, 2), a, font=F, fill="yellow")
    for i, f in enumerate(fs):
        x, y = i % W * 320, i // W * 180 + 24; s.paste(Image.open(f), (x, y)); g.rectangle((x, y, x + 50, y + 20), fill="black"); g.text((x + 3, y), str(t0 + 2 * i), font=F, fill="white")
    s.save(b + ".jpg", quality=80); return a, len(fs)
with ThreadPoolExecutor(5) as ex:
    for r in ex.map(uno, sys.argv[1:]): print(*r)
