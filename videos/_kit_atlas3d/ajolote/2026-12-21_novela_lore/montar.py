# -*- coding: utf-8 -*-
"""Junta las tomas (render/villa|entrada|trono|noche.mp4), pone letreros de lugar y «Continuará…», mezcla el audio → salida/…mp4"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); W, H = 1920, 1080; FU = os.path.join(A, "../../wx/fonts/"); T = json.load(open(A + "/tiempos.json"))["fin"]
os.makedirs(A + "/salida", exist_ok=True); os.makedirs(A + "/render", exist_ok=True)
fuente = lambda n, s: ImageFont.truetype(next(p for p in (FU + n, "C:/Windows/Fonts/georgia.ttf") if os.path.exists(p)), s)
def letrero(ruta, grande, chico, y, tam, centro=False):
    im = Image.new("RGBA", (W, H)); f, g = fuente("morpheus.ttf", tam), fuente("frizqt__.ttf", 34); x = W // 2 if centro else 110; an = "mm" if centro else "ls"
    so = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(so); d.text((x, y), grande, font=f, fill=(0, 0, 0, 255), anchor=an, stroke_width=7, stroke_fill=(0, 0, 0, 255))
    if chico: d.text((x + 4, y + 52), chico, font=g, fill=(0, 0, 0, 255), anchor=an, stroke_width=6, stroke_fill=(0, 0, 0, 255))
    im.alpha_composite(so.filter(ImageFilter.GaussianBlur(5))); im.alpha_composite(so.filter(ImageFilter.GaussianBlur(1))); d = ImageDraw.Draw(im); d.text((x, y), grande, font=f, fill=(255, 214, 120, 255), anchor=an)
    if chico: d.text((x + 4, y + 52), chico, font=g, fill=(240, 232, 214, 255), anchor=an)
    im.save(ruta)
letrero(A + "/render/l1.png", "Villa del Lago", "Montañas Crestagrana", 900, 104); letrero(A + "/render/l2.png", "Ventormenta", None, 940, 104); letrero(A + "/render/l3.png", "Continuará…", None, H // 2, 132, True)
fin = T["noche"]; tot = fin + 1.6; L = [(.35, 2.6), (T["villa"] + .15, T["entrada"] - .02), (fin + .15, tot)]
ent = []; [ent.extend(["-i", f"{A}/render/{n}.mp4"]) for n in T]; [ent.extend(["-loop", "1", "-t", f"{tot}", "-i", f"{A}/render/l{i}.png"]) for i in (1, 2, 3)]
fl = "".join(f"[{i}:v]setsar=1,fps=30,format=yuv420p[v{i}];" for i in range(4)) + f"[v0][v1][v2][v3]concat=n=4:v=1,tpad=stop_duration=1.6:color=black[b0];"
for i, (a, b) in enumerate(L): fl += f"[{4 + i}:v]format=rgba,fade=in:st={a:.3f}:d=0.35:alpha=1,fade=out:st={b - .35:.3f}:d=0.35:alpha=1[l{i}];[b{i}][l{i}]overlay=enable='between(t,{a},{b})'[b{i + 1}];"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ent, "-i", A + "/audio/mezcla.wav", "-filter_complex", fl.rstrip(";"), "-map", "[b3]", "-map", "7:a", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-t", f"{tot}", "-movflags", "+faststart", A + "/salida/los_verdaderos_amos_PRUEBA.mp4"], check=True)
print("listo", tot)
