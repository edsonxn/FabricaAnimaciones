# -*- coding: utf-8 -*-
"""Cuadros de revisión + hoja:  python videos/_kit_pro/cuadros.py c2 0.6 1.8 …   (dentro de turno.py)"""
import glob, os, shutil, subprocess, sys
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..")); n = sys.argv[1]; d = os.path.join(A, "previews", n)
subprocess.run([sys.executable, os.path.join(A, "tomas.py")], check=True)
subprocess.run([sys.executable, os.path.join(R, "nucleo/atlas3d/render.py"), os.path.join(A, "tomas/ocaso.json"), d, "--cuadros"] + sys.argv[2:], cwd=R, check=True)
sys.path.insert(0, A); from montaje import aviso  # noqa: E402
for f in glob.glob(os.path.join(d, "a3d_*.jpg")):          # el aviso de zona encima, como saldrá en el montaje
    im = Image.open(f).convert("RGBA"); aviso(im, float(os.path.basename(f)[:-4].split("_")[-1])); im.convert("RGB").save(f, quality=94)
fs = sorted(glob.glob(os.path.join(d, "a3d_*.jpg"))); h = Image.new("RGB", (1920, 540 * ((len(fs) + 1) // 2)))
for i, f in enumerate(fs):
    h.paste(Image.open(f).convert("RGB").resize((960, 540)), ((i % 2) * 960, (i // 2) * 540))
h.save(d + "_hoja.jpg", quality=88)
