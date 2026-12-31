# -*- coding: utf-8 -*-
"""s/cuadro sin la carga: python mide.py <segundo>… → (65 cuadros - 15 cuadros) / 50 a 1080p con las muestras de la toma. SIEMPRE dentro de turno.py"""
import json, os, subprocess, sys, time
D = "videos/novela_vancleef"; O = json.load(open(f"{D}/toma/prueba_camarote.json", encoding="utf-8")); print("alto", O["alto"], "muestras", next(c["muestras"] for c in O["capas"] if c["tipo"] == "pro"), flush=True)
for t in map(float, sys.argv[1:]):
    T = []
    for c in (15, 65):
        d = dict(O, de=t, a=t + c / 30); f = f"{D}/toma/_mide.json"; json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False); x = time.time(); subprocess.run([sys.executable, "nucleo/atlas3d/render.py", f, f"{D}/previews/_mide.mp4"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); T.append(time.time() - x); os.remove(f); os.path.exists(f"{D}/previews/_mide.mp4") and os.remove(f"{D}/previews/_mide.mp4")
    print("MIDE", t, round((T[1] - T[0]) / 50, 3), "s/cuadro", [round(q, 1) for q in T], flush=True)
