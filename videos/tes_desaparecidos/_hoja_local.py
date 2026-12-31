# -*- coding: utf-8 -*-
"""python _hoja_local.py salida.jpg archivo.mp4 …  → 4 cuadros por archivo"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 16); W, H = 300, 169; A = sys.argv[2:]
im = Image.new("RGB", (W * 8 + 8, (H + 20) * -(-len(A) // 2))); d = ImageDraw.Draw(im)
for q, p in enumerate(A):
    X, Y = q % 2 * (W * 4 + 8), q // 2 * (H + 20); L = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout or 0)
    d.text((X + 3, Y + 1), f"{'/'.join(p.replace(chr(92), '/').split('/')[-3:])} {L:.1f}s", font=F, fill="yellow")
    for k, f in enumerate((.03, .35, .65, .95)):
        r = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{L * f:.2f}", "-i", p, "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        if len(r) == W * H * 3: im.paste(Image.frombytes("RGB", (W, H), r), (X + k * W, Y + 20))
im.save(sys.argv[1], quality=82)
