# -*- coding: utf-8 -*-
"""Hoja de los segundos rehechos de un parche: python -X utf8 tiras.py T a-b [a-b …] → previews/tira_T.jpg (cuadros del mp4 nuevo) y mide cada costura: salto entre cuadros vecinos del nuevo contra el del viejo."""
import io, subprocess, sys, numpy as np
from PIL import Image, ImageDraw
T, tr = sys.argv[1], [tuple(map(float, a.split("-"))) for a in sys.argv[2:]]; N, V, W, H = f"render/parche/{T}_nuevo.mp4", f"render/{T}.mp4", 480, 270
def info(f): return subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=width,height,r_frame_rate,nb_read_packets", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip()
def lee(f, a, n, w=W, h=H):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(a, 0):.4f}", "-i", f, "-frames:v", str(n), "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout; return np.frombuffer(b, np.uint8).reshape(-1, h, w, 3)
i1, i2 = info(N), info(V); print(T, "nuevo", i1, "· viejo", i2, "" if i1 == i2 else "  <<< DISTINTO"); fps = eval(i1.split(",")[2]); dur = int(i1.split(",")[3]) / fps; ts = []
for a, b in tr:
    paso = max(.2, (b - a) / 21); ts += list(np.arange(max(0, a - .1), min(dur - .04, b + .12), paso))
    for c in (a, b):
        if not .3 < c < dur - .3: continue
        s = []
        for f in (N, V): q = lee(f, c - 6.5 / fps, 13, 320, 180).astype(float); s.append([np.abs(x - y).mean() for x, y in zip(q[1:], q[:-1])])
        print(f"  costura {c:.2f}: nuevo máx {max(s[0]):.1f} mediana {np.median(s[0]):.1f} · viejo máx {max(s[1]):.1f} mediana {np.median(s[1]):.1f}", "  <<< SALTO" if max(s[0]) > 1.8 * np.median(s[0]) + 1.5 else "")
o = Image.new("RGB", (W * 4, H * ((len(ts) + 3) // 4)))
for i, t in enumerate(ts):
    q = lee(N, t, 1)
    if not len(q): continue
    im = Image.fromarray(q[0]); ImageDraw.Draw(im).text((6, 4), f"{t:.2f}", fill="white", stroke_width=2, stroke_fill="black"); o.paste(im, (i % 4 * W, i // 4 * H))
o.save(f"previews/tira_{T}.jpg", quality=86); print("  hoja", len(ts))
