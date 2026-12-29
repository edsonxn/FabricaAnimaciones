# -*- coding: utf-8 -*-
"""Hoja de contacto rápida de un video de la caché: saltos con -ss en paralelo, sin decodificarlo entero.
   python _hoja_video.py <id> [desde] [hasta] [n]  → previews/_h_<id>.jpg (con el segundo escrito)"""
import subprocess, sys, io, os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
C = r"X:\FabricaPesados\videos\er_fia_atrocidades\_cache"
v = sys.argv[1]; f = os.path.join(C, v + ".mp4") if not os.path.exists(v) else v
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
a = float(sys.argv[2]) if len(sys.argv) > 2 else 0; b = min(dur - .5, float(sys.argv[3])) if len(sys.argv) > 3 else dur - .5
n = int(sys.argv[4]) if len(sys.argv) > 4 else 30
ts = [a + (b - a) * (k + .5) / n for k in range(n)]
def uno(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1", "-vf", "scale=320:180", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True)
    return Image.open(io.BytesIO(r.stdout)).convert("RGB") if r.stdout else Image.new("RGB", (320, 180))
with ThreadPoolExecutor(4) as ex: ims = list(ex.map(uno, ts))
H = Image.new("RGB", (6 * 320, -(-n // 6) * 180)); fo = ImageFont.truetype("arialbd.ttf", 22)
for k, (t, i) in enumerate(zip(ts, ims)):
    d = ImageDraw.Draw(i); d.rectangle((0, 0, 74, 26), fill=(0, 0, 0)); d.text((4, 1), f"{t:.0f}", font=fo, fill=(255, 230, 80)); H.paste(i, (k % 6 * 320, k // 6 * 180))
o = f"previews/_h_{os.path.splitext(os.path.basename(f))[0]}.jpg"; H.save(o, quality=85); print(o, round(dur))
