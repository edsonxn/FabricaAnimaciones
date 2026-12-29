# -*- coding: utf-8 -*-
"""Hojas de revisión de clips (§R71: 3 cuadros por clip) -> previews/medios/hoja_NN.jpg. 23-dic-2026.
python _hojas_clips.py [scene-001 scene-002 ...]"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__))
beats = json.load(open(os.path.join(AQUI, "beats.json"), encoding="utf-8"))
solo = set(sys.argv[1:])
W, H, POR = 320, 180, 10
f = ImageFont.truetype("arial.ttf", 15)
lista = [b for b in beats if (not solo or b["id"] in solo) and os.path.exists(os.path.join(AQUI, "medios", b["id"] + ".mp4"))]
tmp = os.path.join(AQUI, "previews", "medios", "_tmp"); os.makedirs(tmp, exist_ok=True)
def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)
for h in range(0, len(lista), POR):
    grupo = lista[h:h + POR]
    hoja = Image.new("RGB", (W * 3 + 330, H * len(grupo)), (20, 20, 20))
    d = ImageDraw.Draw(hoja)
    for r, b in enumerate(grupo):
        p = os.path.join(AQUI, "medios", b["id"] + ".mp4"); D = dur(p)
        for c, fr in enumerate((.15, .5, .85)):
            o = os.path.join(tmp, "f.jpg")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{D*fr:.2f}", "-i", p, "-frames:v", "1", "-vf", f"scale={W}:{H}", o])
            if os.path.exists(o): hoja.paste(Image.open(o).convert("RGB"), (c * W, r * H)); os.remove(o)
        txt = b["id"] + "\n" + b["texto"]
        lines, line = [], ""
        for w in txt.replace("\n", " \n ").split(" "):
            if w == "\n": lines.append(line); line = ""; continue
            if len(line) + len(w) > 38: lines.append(line); line = w
            else: line = (line + " " + w).strip()
        lines.append(line)
        d.multiline_text((W * 3 + 8, r * H + 6), "\n".join(lines[:10]), font=f, fill=(235, 235, 235))
    hoja.save(os.path.join(AQUI, "previews", "medios", f"hoja_{h // POR + 1:02d}.jpg"), quality=82)
print(len(lista), "clips en", (len(lista) + POR - 1) // POR, "hojas")
