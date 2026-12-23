# -*- coding: utf-8 -*-
"""P1A: tres intensidades del jugador translúcido en una hoja (siempre dentro de turno.py) → previews/var/p1a.jpg"""
import glob, json, os, subprocess, sys
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", "..")); V = os.path.join(A, "previews", "var"); os.makedirs(V, exist_ok=True)
subprocess.run([sys.executable, os.path.join(A, "tomas.py")], check=True)
X = json.load(open(os.path.join(A, "tomas/P1A.json"), encoding="utf-8")); TS = "12.6 14.0 18.9".split(); H = Image.new("RGB", (3 * 800, 3 * 450))
for i, (n, k) in enumerate((("a", dict(op=[.86, .97], propia=.6)), ("b", dict(op=[.86, .97], propia=1.2)), ("c", dict(op=[.90, .98], propia=2.2)))):
    for c in X["capas"]:
        if c["tipo"] == "velado": c.clear(); c.update(tipo="velado", **{**dict(color="#3f8fff", borde="#12409c", luz=.10), **k})
    p, d = os.path.join(V, f"P1A{n}.json"), os.path.join(V, n); json.dump(X, open(p, "w", encoding="utf-8"), ensure_ascii=False)
    for f in glob.glob(d + "/a3d_*.jpg"): os.remove(f)
    subprocess.run([sys.executable, os.path.join(R, "nucleo/atlas3d/render.py"), p, d, "--cuadros"] + TS, cwd=R, check=True)
    for j, f in enumerate(sorted(glob.glob(d + "/a3d_*.jpg"))):
        H.paste(Image.open(f).convert("RGB").resize((800, 450)), (j * 800, i * 450)); ImageDraw.Draw(H).text((j * 800 + 8, i * 450 + 8), f"{n} {TS[j]} s", fill="white", stroke_width=2, stroke_fill="black", font_size=22)
H.save(os.path.join(V, "p1a.jpg"), quality=90); print("hoja lista")
