# -*- coding: utf-8 -*-
"""Cuadros sueltos de revisión (§R78): lee atlas/cuadros.json = {"T1": [t, …]} AL ARRANCAR y deja previews/atlas/<T>/ + hoja.
Va SIEMPRE dentro de turno.py. Así, mientras se espera turno, se pueden sumar tomas a la lista sin formarse otra vez."""
import glob, json, os, subprocess, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
P = json.load(open(os.path.join(AQUI, "cuadros.json"), encoding="utf-8"))
from PIL import Image, ImageDraw
for T, ts in P.items():
    sal = os.path.join(AQUI, "..", "previews", "atlas", T); os.makedirs(sal, exist_ok=True)
    for v in glob.glob(os.path.join(sal, "*.jpg")): os.remove(v)
    t0 = time.time()
    r = subprocess.run([sys.executable, "-X", "utf8", "nucleo/atlas3d/render.py", f"videos/mc_pack_seed/atlas/tomas/{T}.json", sal, "--cuadros", *map(str, ts)], cwd=RAIZ)
    fs = sorted(glob.glob(os.path.join(sal, "*.jpg")), key=os.path.getmtime)
    print(T, "rc", r.returncode, len(fs), "cuadros", round(time.time() - t0, 1), "s", flush=True)
    for h in range(0, len(fs), 9):
        H = Image.new("RGB", (1920, 1080))
        for i, p in enumerate(fs[h:h + 9]):
            im = Image.open(p).convert("RGB").resize((640, 360)); ImageDraw.Draw(im).text((8, 340), f"{T} {ts[h + i]} s", fill="white", stroke_width=2, stroke_fill="black")
            H.paste(im, (i % 3 * 640, i // 3 * 360))
        H.save(os.path.join(AQUI, "..", "previews", "atlas", f"{T}_hoja{h // 9 + 1}.jpg"), quality=88)
