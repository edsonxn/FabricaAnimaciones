# -*- coding: utf-8 -*-
"""Hoja de cuadros de un tramo crudo: python _hoja.py <id> [paso_s] [ini fin]  → previews/crudo_<id>[_n].jpg (rótulo = segundo del VIDEO original)"""
import glob, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D); F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20)
v = sys.argv[1]; paso = float(sys.argv[2]) if len(sys.argv) > 2 else 3; A = float(sys.argv[3]) if len(sys.argv) > 3 else 0; Z = float(sys.argv[4]) if len(sys.argv) > 4 else 1e9
W, H, C, FI = 384, 216, 5, 8; cel = []
for p in sorted(glob.glob(f"bodega/_crudo/{glob.escape(v)}@*.mp4"), key=lambda p: int(p.rsplit("@", 1)[1].split("-")[0])):
    i = int(p.rsplit("@", 1)[1].split("-")[0]); r = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-ss", str(max(0, A - i)), "-i", p, "-t", str(min(Z, 1e6) - max(A, i)), "-vf", f"fps=1/{paso},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    n = W * H * 3
    for k in range(len(r) // n):   # fps=1/paso entrega el cuadro del centro de cada intervalo
        cel.append((max(A, i) + k * paso + paso / 2, Image.frombytes("RGB", (W, H), r[k * n:(k + 1) * n])))
for h in range(0, len(cel), C * FI):
    L = cel[h:h + C * FI]; im = Image.new("RGB", (C * W, -(-len(L) // C) * H)); d = ImageDraw.Draw(im)
    for q, (t, x) in enumerate(L):
        X, Y = q % C * W, q // C * H; im.paste(x, (X, Y)); d.text((X + 5, Y + 3), f"{t:.0f}", font=F, fill="yellow", stroke_width=3, stroke_fill="black")
    im.save(f"previews/crudo_{v}_{h // (C * FI) + 1}.jpg", quality=80); print(f"previews/crudo_{v}_{h // (C * FI) + 1}.jpg", len(L))
