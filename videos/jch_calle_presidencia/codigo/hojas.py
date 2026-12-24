# -*- coding: utf-8 -*-
"""Hojas de revisión del video mudo: python hojas.py <carpeta> [t t t…] (sin tiempos: cada 1.5 s)."""
import os, subprocess, sys
from PIL import Image, ImageDraw
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); M = os.path.join(V, "salida", "jch_calle_presidencia_mudo.mp4"); D = os.path.join(V, "previews", sys.argv[1]); os.makedirs(D, exist_ok=True)
T = list(map(float, sys.argv[2:])) or [i * 1.5 + .1 for i in range(62)]
for n in range(0, len(T), 21):
    H = Image.new("RGB", (7 * 300, 3 * 533)); d = ImageDraw.Draw(H)
    for i, t in enumerate(T[n:n + 21]):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", M, "-frames:v", "1", "-vf", "scale=300:533", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        if len(r) == 300 * 533 * 3: H.paste(Image.frombytes("RGB", (300, 533), r), (i % 7 * 300, i // 7 * 533)); d.rectangle((i % 7 * 300, i // 7 * 533, i % 7 * 300 + 44, i // 7 * 533 + 14), fill="black"); d.text((i % 7 * 300 + 3, i // 7 * 533 + 1), f"{t:.1f}", fill="yellow")
    H.save(os.path.join(D, f"h{n // 21 + 1}.jpg"), quality=88)
print("hojas", len(T))
