# -*- coding: utf-8 -*-
"""Cuadros sueltos + hoja de una toma:  python videos/wow_oro_1_30/atlas/cuadros.py P5B <carpeta> 0.6 2.4 …   (siempre dentro de turno.py)
Al acabar la suya hace las que haya en previews/tanda.txt (una por renglón: «P5A c1 1.3 3.1 …»): varias tomas por turno, y se pueden sumar con el turno ya formado."""
import glob, os, subprocess, sys
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", ".."))
os.environ["PYTHONUTF8"] = "1"
T, n, ts = sys.argv[1], sys.argv[2], sys.argv[3:]
x = os.path.join(A, "previews", "tomas", T, n + "_extra.txt")                      # más segundos sin perder el lugar en la fila
if os.path.exists(x): ts = sorted(set(ts) | set(open(x).read().split()), key=float)
d = os.path.join(A, "previews", "tomas", T, n)
for f in glob.glob(os.path.join(d, "a3d_*.jpg")): os.remove(f)
subprocess.run([sys.executable, os.path.join(A, "tomas.py")], check=True)
subprocess.run([sys.executable, os.path.join(A, "sanos.py"), os.path.join(A, "tomas", T + ".json")], check=True)      # un modelo dañado tumba la toma: se sabe antes de abrir el navegador
subprocess.run([sys.executable, os.path.join(R, "nucleo/atlas3d/render.py"), os.path.join(A, "tomas", T + ".json"), d, "--cuadros"] + ts, cwd=R, check=True)
fs = sorted(glob.glob(os.path.join(d, "a3d_*.jpg"))); h = Image.new("RGB", (1920, 360 * ((len(fs) + 2) // 3)))
for i, f in enumerate(fs):
    im = Image.open(f).convert("RGB").resize((640, 360)); ImageDraw.Draw(im).text((8, 6), os.path.basename(f)[:-4].split("_")[-1] + " s", fill="white", stroke_width=2, stroke_fill="black", font_size=20)
    h.paste(im, ((i % 3) * 640, (i // 3) * 360))
h.save(d + "_hoja.jpg", quality=88); print("hoja", d + "_hoja.jpg")
q = os.path.join(A, "previews", "tanda.txt")
if "--sola" not in os.environ.get("CUADROS", "") and os.path.exists(q):
    ls = [l.split() for l in open(q, encoding="utf-8") if l.strip()]; os.replace(q, q[:-4] + "_hecha.txt")
    for l in ls:                                                                    # si una falla, las demás siguen
        r = subprocess.run([sys.executable, os.path.abspath(__file__)] + l, env={**os.environ, "CUADROS": "--sola"}); print("tanda", l[0], "ok" if r.returncode == 0 else "FALLÓ", flush=True)
q = os.path.join(A, "previews", "tomas", T, n + "_tanda.txt")                      # otras tomas que se suman a ESTE turno ya formado (también con --sola)
if os.path.exists(q):
    ls = [l.split() for l in open(q, encoding="utf-8") if l.strip()]; os.replace(q, q[:-4] + "_hecha.txt")
    for l in ls: r = subprocess.run([sys.executable, os.path.abspath(__file__)] + l); print("tanda", l[0], "ok" if r.returncode == 0 else "FALLÓ", flush=True)
