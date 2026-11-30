# -*- coding: utf-8 -*-
"""Mide recorte_por a tamaño real: `python _rec_hoja.py NOMBRE 011 022 …` → previews/_rec/NOMBRE.jpg (2 columnas de 960x540,
cuadro a 1/3 y 2/3 del clip, rejilla cada 10 %; rótulo = beat + fuente). Subagente A, 30-nov-2026."""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw

os.chdir(os.path.dirname(os.path.abspath(__file__)))
fu = json.load(open("fuentes.json", encoding="utf-8")) if os.path.exists("fuentes.json") else {}
nombre, beats = sys.argv[1], sys.argv[2:]
os.makedirs(os.path.join("previews", "_rec"), exist_ok=True)
W, H = 960, 540
tiles = []
for b in beats:
    sid = "scene-" + b.zfill(3)
    src = os.path.join("medios", sid + ".mp4")
    if not os.path.exists(src):
        continue
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                               capture_output=True, text=True).stdout.strip() or 6)
    t = dur / 2
    tmp = os.path.join("previews", "_rec", "_t.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", src, "-frames:v", "1", "-vf",
                    f"scale={W}:{H}", tmp])
    im = Image.open(tmp).convert("RGB")
    d = ImageDraw.Draw(im)
    for k in range(1, 10):
        d.line([(W * k / 10, 0), (W * k / 10, H)], fill=(255, 255, 0), width=1)
        d.line([(0, H * k / 10), (W, H * k / 10)], fill=(255, 255, 0), width=1)
    r = fu.get(sid, {})
    d.rectangle([0, 0, 330, 22], fill=(0, 0, 0))
    d.text((4, 4), f"{sid} {r.get('video', '')}@{r.get('desde', 0):.0f}", fill=(255, 220, 120))
    tiles.append(im)
cols = 2
rows = (len(tiles) + cols - 1) // cols
hoja = Image.new("RGB", (W * cols, H * rows), (20, 20, 20))
for k, im in enumerate(tiles):
    hoja.paste(im, ((k % cols) * W, (k // cols) * H))
hoja.save(os.path.join("previews", "_rec", nombre + ".jpg"), quality=80)
print(os.path.join("previews", "_rec", nombre + ".jpg"), len(tiles))
