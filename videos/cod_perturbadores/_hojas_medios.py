# -*- coding: utf-8 -*-
"""Hojas de revisión de medios/ (18-dic-2026): 3 cuadros por clip (20 %, 50 %, 80 %) con el id del beat y el principio de su frase.
python _hojas_medios.py [scene-NNN ...] -> previews/hoja_medios_NN.jpg (12 clips por hoja, 640 px de ancho por fila de 3)."""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
B = {b["id"]: b for b in json.load(open("beats.json", encoding="utf-8"))}
pedidos = sys.argv[1:] or sorted(B)
F = ImageFont.truetype("arialbd.ttf", 15)
TW, TH = 300, 169


def dur(r):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", r], capture_output=True, text=True)
    try:
        return float(o.stdout.strip())
    except ValueError:
        return 0.0


def cuadro(r, t):
    o = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", r, "-frames:v", "1", "-vf", f"scale={TW}:{TH}", "-f", "image2pipe",
                        "-vcodec", "png", "-"], capture_output=True)
    from io import BytesIO
    try:
        return Image.open(BytesIO(o.stdout)).convert("RGB")
    except Exception:
        return Image.new("RGB", (TW, TH), (80, 0, 0))


filas = []
for s in pedidos:
    r = os.path.join("medios", s + ".mp4")
    fila = Image.new("RGB", (TW * 3 + 8, TH + 22), (20, 20, 20))
    d = ImageDraw.Draw(fila)
    if os.path.exists(r):
        D = dur(r)
        for k, f in enumerate((.2, .5, .8)):
            fila.paste(cuadro(r, D * f), (k * (TW + 4), 22))
        txt = f"{s}  {D:.1f}s  {B[s]['texto'][:95]}"
    else:
        txt = f"{s}  FALTA  {B[s]['texto'][:95]}"
    d.text((4, 3), txt, fill=(255, 230, 0), font=F)
    filas.append(fila)
os.makedirs("previews", exist_ok=True)
n = 0
for i in range(0, len(filas), 12):
    grupo = filas[i:i + 12]
    h = Image.new("RGB", (grupo[0].width, sum(g.height for g in grupo)), (0, 0, 0))
    y = 0
    for g in grupo:
        h.paste(g, (0, y))
        y += g.height
    n += 1
    h.save(f"previews/hoja_medios_{n:02d}.jpg", quality=82)
print(n, "hojas")
