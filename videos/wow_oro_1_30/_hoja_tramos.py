# -*- coding: utf-8 -*-
"""python _hoja_tramos.py <de> <a> <paso> <salida.jpg>: cuadros de los tramos ya dibujados (o del MASTER), con su segundo."""
import sys, glob, re, subprocess, io, concurrent.futures as cf
from PIL import Image, ImageDraw
de, a, paso, out = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
M = glob.glob("salida/*_MASTER.mp4"); T = sorted((int(m[1]), int(m[2]), f) for f in glob.glob("salida/tramo_*.mp4") for m in [re.search(r"_(\d+)_(\d+)\.mp4", f)])
def uno(t):
    f, r = (M[0], t) if M else next(((f, t - x) for x, y, f in T if x <= t < y), (None, 0))
    if not f: return t, None
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{r:.2f}", "-i", f, "-frames:v", "1", "-vf", "scale=384:216", "-f", "image2pipe", "-c:v", "mjpeg", "-"], capture_output=True).stdout
    return t, Image.open(io.BytesIO(b)).convert("RGB") if b else None
ts = [de + i * paso for i in range(int((a - de) / paso))]
with cf.ThreadPoolExecutor(3) as x: L = list(x.map(uno, ts))
H = Image.new("RGB", (1920, 216 * -(-len(L) // 5)))
for i, (t, im) in enumerate(L):
    if im is None: continue
    ImageDraw.Draw(im).text((4, 4), f"{t:.0f}", fill=(255, 255, 0), stroke_width=2, stroke_fill=(0, 0, 0)); H.paste(im, (i % 5 * 384, i // 5 * 216))
H.save(out, quality=86); print(out, len(L), "faltan", [t for t, i in L if i is None])
