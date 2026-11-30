# -*- coding: utf-8 -*-
"""Mosaico de clips: `python _mosaico.py NOMBRE 012 017 …` → previews/_rehechos_NOMBRE.jpg, una fila por beat con 4 cuadros
(10 %, 37 %, 63 %, 90 % del clip) a 320x180 y el rótulo beat · fuente@segundo. Para mirar los rehechos y los clips largos de
fuentes que cortan a cámara (Bellular) sin regenerar todas las hojas. Subagente A, 30-nov-2026."""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw

os.chdir(os.path.dirname(os.path.abspath(__file__)))
fu = json.load(open("fuentes.json", encoding="utf-8"))
nombre, beats = sys.argv[1], sys.argv[2:]
W, H, N = 320, 180, 4
filas = []
for b in beats:
    sid = "scene-" + b.zfill(3)
    src = os.path.join("medios", sid + ".mp4")
    if not os.path.exists(src):
        continue
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                               capture_output=True, text=True).stdout.strip() or 6)
    fila = Image.new("RGB", (W * N + 150, H), (15, 15, 15))
    for k, f in enumerate((.1, .37, .63, .9)):
        tmp = os.path.join("previews", "_rec", "_m.png")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{dur * f:.2f}", "-i", src, "-frames:v", "1", "-vf",
                        f"scale={W}:{H}", tmp])
        fila.paste(Image.open(tmp).convert("RGB"), (150 + k * W, 0))
    r = fu.get(sid, {})
    d = ImageDraw.Draw(fila)
    d.text((4, 6), sid, fill=(255, 220, 120))
    d.text((4, 26), f"{r.get('video', '')}", fill=(220, 220, 220))
    d.text((4, 44), f"@{r.get('desde', 0):.0f}  {dur:.1f}s", fill=(220, 220, 220))
    filas.append(fila)
hoja = Image.new("RGB", (W * N + 150, H * len(filas)), (0, 0, 0))
for k, f in enumerate(filas):
    hoja.paste(f, (0, k * H))
out = os.path.join("previews", f"_rehechos_{nombre}.jpg")
hoja.save(out, quality=78)
print(out, len(filas))
