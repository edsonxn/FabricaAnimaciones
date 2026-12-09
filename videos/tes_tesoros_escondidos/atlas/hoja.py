# -*- coding: utf-8 -*-
"""Hoja de revisión: JPEG sueltos de render.py --cuadros (o cuadros de un mp4) → una imagen de 2 columnas a 320x180.
  python atlas/hoja.py <carpeta con jpg> <salida.jpg> [--g0 17.1]          (rotula con el segundo GLOBAL si se da --g0)
  python atlas/hoja.py <video.mp4> <salida.jpg> --t 0.5 3 6 … [--g0 17.1]    (saca esos cuadros del mp4 con ffmpeg)
"""
import glob
import os
import re
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
TW, TH = 320, 180


def main():
    a = sys.argv[1:]
    src, out = a[0], a[1]
    g0 = float(a[a.index("--g0") + 1]) if "--g0" in a else None
    items = []
    if src.lower().endswith(".mp4"):
        ts = []
        if "--t" in a:
            for x in a[a.index("--t") + 1:]:
                if x.startswith("--"):
                    break
                ts.append(float(x))
        tmp = tempfile.mkdtemp()
        for t in ts:
            p = os.path.join(tmp, f"{t:07.2f}.jpg")
            subprocess.run([FFMPEG, "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-q:v", "3", "-y", p])
            if os.path.exists(p):
                items.append((t, p))
    else:
        for p in sorted(glob.glob(os.path.join(src, "*.jpg"))):
            m = re.findall(r"[\d.]+", os.path.splitext(os.path.basename(p))[0].replace("_", " "))
            t = float(m[-1]) if m else 0.
            items.append((t, p))
        items.sort()
    n = len(items)
    filas = (n + 1) // 2
    hoja = Image.new("RGB", (TW * 2, TH * filas), (12, 12, 12))
    try:
        f = ImageFont.truetype("arialbd.ttf", 15)
    except Exception:
        f = ImageFont.load_default()
    for i, (t, p) in enumerate(items):
        im = Image.open(p).convert("RGB").resize((TW, TH), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        lab = f"{t:.1f}s" + (f" · {g0 + t:.1f}" if g0 is not None else "")
        d.rectangle([0, 0, 8 * len(lab) + 8, 19], fill=(0, 0, 0))
        d.text((4, 2), lab, fill=(255, 230, 90), font=f)
        hoja.paste(im, ((i % 2) * TW, (i // 2) * TH))
    hoja.save(out, quality=88)
    print(out, n, "cuadros")


if __name__ == "__main__":
    main()
