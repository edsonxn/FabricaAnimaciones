# -*- coding: utf-8 -*-
"""Cuadros sueltos por segundo relativo (dentro de turno.py): python detalle.py sopa:2.1,6 escolta:34.4,34.5 → previews/d_<escena>.jpg"""
import glob, json, math, os, re, subprocess, sys, tope
from PIL import Image, ImageDraw
sys.stdout.reconfigure(encoding="utf8", errors="replace"); A = os.path.dirname(os.path.abspath(__file__))
for q in sys.argv[1:]:
    n, s = q.split(":")
    if not os.path.exists(f"{A}/toma/{n}.json"): print("no hay toma", n); continue      # un nombre mal puesto no debe tirar los demás
    a = json.load(open(f"{A}/toma/{n}.json", encoding="utf8"))["de"]; T = [round(a + float(x), 2) for x in s.split(",")]; c = f"{A}/previews/d_{n}"; os.makedirs(c, exist_ok=True); [os.remove(f) for f in glob.glob(c + "/*.jpg")]
    r = subprocess.run([sys.executable, "nucleo/atlas3d/render.py", f"videos/novela_vancleef/toma/{n}.json", f"videos/novela_vancleef/previews/d_{n}", "--cuadros", *map(str, T)], cwd=A + "/../..", capture_output=True, text=True, encoding="utf8", errors="replace"); print(n, r.returncode, (r.stdout + r.stderr)[-600:] if r.returncode else "")
    F = sorted(glob.glob(c + "/*.jpg"), key=lambda f: float(re.search(r"_(\d+\.\d+)\.jpg$", f)[1])); S = Image.new("RGB", (3 * 640, math.ceil(len(F) / 3) * 360)); d = ImageDraw.Draw(S)
    for i, f in enumerate(F): x, y = i % 3 * 640, i // 3 * 360; S.paste(Image.open(f).convert("RGB").resize((640, 360), Image.LANCZOS), (x, y)); d.text((x + 6, y + 4), "+%.1f" % (float(re.search(r"_(\d+\.\d+)\.jpg$", f)[1]) - a), (255, 226, 150))
    S.save(f"{A}/previews/d_{n}.jpg", quality=88)
print("FIN")
