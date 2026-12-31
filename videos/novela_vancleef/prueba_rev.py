# -*- coding: utf-8 -*-
"""Prueba del revelado (SIEMPRE dentro de turno.py): python prueba_rev.py sopa:0.4,12.3 camino:16.0 …  → previews/rev/{antes,desp}_<escena>/ a 1080p, toma/ contra toma/rev/
hoja: python prueba_rev.py hoja sopa:0.4 … → previews/rev/antes_despues.jpg (izquierda antes, derecha después; sin GPU)"""
import glob, json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
A = os.path.dirname(os.path.abspath(__file__)); P = A + "/previews/rev"; os.makedirs(P, exist_ok=True); hoja = sys.argv[1] == "hoja"; Q = []
for q in [x for x in sys.argv[1 + hoja:] if ":" in x]:
    n, s = q.split(":"); de = json.load(open(f"{A}/toma/{n}.json", encoding="utf8"))["de"]; T = [round(de + float(x), 2) for x in s.split(",")]
    for lado, f in (("antes", f"{A}/toma/{n}.json"), ("desp", f"{A}/toma/rev/{n}.json")):
        if "--desp" in sys.argv and lado == "antes": continue
        if not hoja: r = subprocess.run([sys.executable, A + "/../../nucleo/atlas3d/render.py", f, f"{P}/{lado}_{n}", "--cuadros", *map(str, T)], cwd=A + "/../..", capture_output=True, text=True, encoding="utf8", errors="replace"); print(lado, n, r.returncode, (r.stdout + r.stderr)[-400:] if r.returncode else "")
    Q += [(n, t, t - de) for t in T]
if hoja:
    H = Image.new("RGB", (1920, 540 * len(Q))); d = ImageDraw.Draw(H); fu = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22)
    for i, (n, t, r) in enumerate(Q):
        for j, lado in enumerate(("antes", "desp")):
            F = glob.glob(f"{P}/{lado}_{n}/*.jpg"); f = min(F, key=lambda f: abs(float(re.search(r"_(\d+\.\d+)\.jpg$", f)[1]) - t)); H.paste(Image.open(f).convert("RGB").resize((960, 540), Image.LANCZOS), (j * 960, i * 540)); d.text((j * 960 + 8, i * 540 + 6), f"{'ANTES' if not j else 'DESPUÉS'}  {n} +{r:.1f}", fill=(255, 235, 170), font=fu, stroke_width=2, stroke_fill=(0, 0, 0))
    H.save(P + "/antes_despues.jpg", quality=90); print(P + "/antes_despues.jpg")
