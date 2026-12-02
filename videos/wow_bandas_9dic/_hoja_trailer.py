# -*- coding: utf-8 -*-
"""Hoja de cuadros de una fuente SIN bajarla: un cuadro cada P s (ffmpeg sobre la URL de yt-dlp, 360p) → previews/_cand/_h_<id>_<a>.jpg
en mosaicos de 6x5 de 213x120 con el segundo debajo. Uso: python _hoja_trailer.py ID [a b] [-p 2]   (2-dic-2026, fase 1 clips)"""
import os, subprocess, sys, tempfile, glob
from PIL import Image, ImageDraw
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ENV = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
a = [x for x in sys.argv[1:]]
p = 2.0
if "-p" in a:
    p = float(a[a.index("-p") + 1]); del a[a.index("-p"):a.index("-p") + 2]
vid = a[0]; t0 = float(a[1]) if len(a) > 1 else 0; t1 = float(a[2]) if len(a) > 2 else None
r = subprocess.run(["yt-dlp", "-f", "bv*[height<=360]/bv*[height<=480]/b", "-g", "--no-warnings", f"https://www.youtube.com/watch?v={vid}"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV, timeout=120)
url = r.stdout.strip().splitlines()[0]
tmp = tempfile.mkdtemp()
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t0), "-i", url]
if t1: cmd += ["-t", str(t1 - t0)]
cmd += ["-vf", f"fps=1/{p},scale=213:120", os.path.join(tmp, "f%04d.png")]
subprocess.run(cmd, timeout=900)
fs = sorted(glob.glob(os.path.join(tmp, "f*.png")))
W, H, C, R = 213, 120, 6, 5
os.makedirs("previews/_cand", exist_ok=True)
for b in range(0, len(fs), C * R):
    lote = fs[b:b + C * R]
    im = Image.new("RGB", (W * C, (H + 13) * ((len(lote) + C - 1) // C)), (20, 20, 20)); d = ImageDraw.Draw(im)
    for k, f in enumerate(lote):
        x, y = (k % C) * W, (k // C) * (H + 13)
        im.paste(Image.open(f).convert("RGB"), (x, y))
        d.text((x + 3, y + H), f"{t0 + (b + k) * p:.0f}", fill=(200, 255, 200))
    out = f"previews/_cand/_h_{vid}_{int(t0 + b * p)}.jpg"; im.save(out, quality=82); print(out)
