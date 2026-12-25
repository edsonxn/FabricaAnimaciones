"""Pares de cuadros del mp4 ya renderizado justo antes y después de un t0/t1: python parejas.py salida.jpg T:seg …"""
import sys, subprocess, io
from PIL import Image, ImageDraw
W, H = 480, 270; ps = [a.split(":") for a in sys.argv[2:]]; o = Image.new("RGB", (W * 4, H * ((len(ps) + 1) // 2)))
for i, (T, s) in enumerate(ps):
    for j, d in enumerate((-.05, .07)):
        b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{float(s) + d:.3f}", "-i", f"render/{T}.mp4", "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout
        im = Image.open(io.BytesIO(b)).convert("RGB"); ImageDraw.Draw(im).text((6, 4), f"{T} {float(s) + d:.2f}", fill="white", stroke_width=2, stroke_fill="black"); o.paste(im, ((i % 2 * 2 + j) * W, i // 2 * H))
o.save(sys.argv[1], quality=88)
