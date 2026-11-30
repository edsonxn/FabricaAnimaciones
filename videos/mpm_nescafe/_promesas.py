# -*- coding: utf-8 -*-
"""previews/promesas_NN.jpg: un cuadro real del MASTER por promesa de promesas.md (segundo + 1.5 s), 3x3 por hoja."""
import glob, re, subprocess
from PIL import Image, ImageDraw, ImageFont
FF = r"C:\ffmpeg\bin\ffmpeg.exe"
master = sorted(glob.glob("salida/*_MASTER.mp4"))[-1]
filas = []
for l in open("promesas.md", encoding="utf-8"):
    m = re.match(r"\|\s*([\d.]+)(?:-[\d.]+)?\s*\|\s*([^|]+)\|\s*([^|]+)\|", l)
    if m:
        filas.append((float(m.group(1)), m.group(2).strip(), m.group(3).strip()))
f = ImageFont.truetype("arial.ttf", 22)
cw, ch = 640, 360
for h in range(0, len(filas), 9):
    hoja = Image.new("RGB", (3 * cw, 3 * (ch + 60)), "black"); d = ImageDraw.Draw(hoja)
    for i, (t, voz, ve) in enumerate(filas[h:h + 9]):
        o = f"previews/_p{h + i}.jpg"
        subprocess.run([FF, "-v", "error", "-y", "-ss", str(t + 1.5), "-i", master, "-frames:v", "1", "-vf", f"scale={cw}:{ch}", o])
        x, y = (i % 3) * cw, (i // 3) * (ch + 60)
        try:
            hoja.paste(Image.open(o), (x, y))
        except Exception:
            pass
        d.text((x + 6, y + ch + 4), f"{t:.0f}s · {voz[:52]}", fill="yellow", font=f)
        d.text((x + 6, y + ch + 30), ve[:56], fill="white", font=f)
    hoja.save(f"previews/promesas_{h // 9 + 1:02d}.jpg", quality=85)
print(len(filas), "promesas")
