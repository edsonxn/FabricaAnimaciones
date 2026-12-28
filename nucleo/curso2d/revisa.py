# -*- coding: utf-8 -*-
"""Revisión del MASTER de una pieza corta: hoja con un cuadro cada N s, tiras de movimiento, negro/congelado y volumen.
  python nucleo/curso2d/revisa.py curso_kurz [cada=1.25]   → previews/final_1.jpg, final_2.jpg (12 cuadros a 640 por hoja)"""
import os, re, subprocess, sys
from PIL import Image, ImageDraw
FF = r"C:\ffmpeg\bin\ffmpeg.exe"; R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
v = sys.argv[1]; cada = float(sys.argv[2]) if len(sys.argv) > 2 else 1.25; f = sys.argv[3] if len(sys.argv) > 3 else os.path.join(R, "videos", v, "salida", v + "_MASTER.mp4"); pv = os.path.join(R, "videos", v, "previews")
e = subprocess.run([FF, "-hide_banner", "-i", f, "-vf", "blackdetect=d=0.1:pix_th=0.06,freezedetect=n=0.0006:d=0.6", "-af", "loudnorm=print_format=summary", "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr
print(v, re.search(r"Duration: ([\d:.]+)", e).group(1), re.search(r"Video: .*?(\d+x\d+).*?([\d.]+) fps", e).groups(), *re.findall(r"Input (?:Integrated|True Peak): *([-+\d.]+ \w+)", e), "| negro:", re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e), "| quieto:", re.findall(r"freeze_(?:start|end): ([\d.]+)", e))
W, H = 640, 360; p = subprocess.run([FF, "-v", "error", "-i", f, "-vf", f"fps=1/{cada}:start_time=0:round=down,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout; n = len(p) // (W * H * 3); por = 15
for k in range(0, n, por):
    q = min(por, n - k); im = Image.new("RGB", (3 * W, -(-q // 3) * H)); d = ImageDraw.Draw(im)
    for i in range(q): x, y = i % 3 * W, i // 3 * H; im.paste(Image.frombytes("RGB", (W, H), p[(k + i) * W * H * 3:(k + i + 1) * W * H * 3]), (x, y)); d.rectangle([x, y, x + 58, y + 16], fill=0); d.text((x + 4, y + 2), f"{(k + i + 1) * cada:.1f} s", fill="yellow")
    im.save(os.path.join(pv, f"final_{k // por + 1}.jpg"), quality=88)
print("hojas:", -(-n // por), pv)
