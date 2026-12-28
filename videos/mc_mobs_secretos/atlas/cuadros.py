# -*- coding: utf-8 -*-
"""Cuadros sueltos de revisión (§R78): lee atlas/cuadros.json = {"T1": [t, …]} AL ARRANCAR y deja previews/atlas/<T>/ + hoja.
python -X utf8 cuadros.py [T1 …] (sin nombres: todas las de la lista). Va SIEMPRE dentro de turno.py; antes reescribe esas tomas con tomas.py. Así, mientras se espera turno, se pueden sumar tomas a la lista sin formarse otra vez."""
import glob, json, os, subprocess, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
COLA = os.path.join(AQUI, "cola.json")                              # --cola: las tomas de cola.json EN EL MOMENTO de tomar el turno (se suman mientras se espera) y la vacía
if sys.argv[1:] == ["--cola"]: sys.argv[1:] = json.load(open(COLA, encoding="utf-8")); json.dump([], open(COLA, "w")); print("cola:", sys.argv[1:], flush=True); sys.argv[1:] or sys.exit(0)
QUE = sys.argv[1:] or list(json.load(open(os.path.join(AQUI, "cuadros.json"), encoding="utf-8")))
subprocess.run([sys.executable, "-X", "utf8", os.path.join(AQUI, "tomas.py"), *QUE], check=True)      # con el timeline.json de ESTE momento
P = json.load(open(os.path.join(AQUI, "cuadros.json"), encoding="utf-8")); P = {k: P[k] for k in QUE}
from PIL import Image, ImageDraw
for T, ts in P.items():
    sal = os.path.join(AQUI, "..", "previews", "atlas", T); os.makedirs(sal, exist_ok=True)
    for v in glob.glob(os.path.join(sal, "*.jpg")): os.remove(v)
    t0 = time.time()
    r = subprocess.run([sys.executable, "-X", "utf8", "nucleo/atlas3d/render.py", f"videos/mc_mobs_secretos/atlas/tomas/{T}.json", sal, "--cuadros", *map(str, ts)], cwd=RAIZ)
    fs = sorted(glob.glob(os.path.join(sal, "*.jpg")), key=os.path.getmtime)
    print(T, "rc", r.returncode, len(fs), "cuadros", round(time.time() - t0, 1), "s", flush=True)
    for h in range(0, len(fs), 9):
        H = Image.new("RGB", (1920, 1080))
        for i, p in enumerate(fs[h:h + 9]):
            im = Image.open(p).convert("RGB").resize((640, 360)); ImageDraw.Draw(im).text((8, 340), f"{T} {ts[h + i]} s", fill="white", stroke_width=2, stroke_fill="black")
            H.paste(im, (i % 3 * 640, i // 3 * 360))
        H.save(os.path.join(AQUI, "..", "previews", "atlas", f"{T}_hoja{h // 9 + 1}.jpg"), quality=88)
    if T == "elenco":                                                # todo el reparto en una sola hoja: 5 columnas, con nombre
        sys.path.insert(0, AQUI); from tomas import ELENCO
        H = Image.new("RGB", (5 * 576, -(-len(fs) // 5) * 324))
        for i, p in enumerate(fs):
            im = Image.open(p).convert("RGB").resize((576, 324)); m, _, _, k = ELENCO[i]
            ImageDraw.Draw(im).text((8, 304), m + " " + " ".join(os.path.basename(str(v)) if q == "tex" else f"{q}={v}" for q, v in k.items() if q != "y"), fill="white", stroke_width=2, stroke_fill="black")
            H.paste(im, (i % 5 * 576, i // 5 * 324))
        H.save(os.path.join(AQUI, "..", "previews", "atlas", "elenco.jpg"), quality=90)
