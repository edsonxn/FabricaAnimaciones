# -*- coding: utf-8 -*-
"""Exteriores: 3 cuadros sueltos de cada uno y s/cuadro sin la carga (65 - 15 cuadros) / 50. SIEMPRE dentro de turno.py. python mide_ext.py colina arroyo"""
import json, os, subprocess, sys, time
D = "videos/novela_vancleef"; q = dict(stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for n in sys.argv[1:]:
    O = json.load(open(f"{D}/toma/ext_{n}.json", encoding="utf-8")); x = time.time(); r = subprocess.run([sys.executable, "nucleo/atlas3d/render.py", f"{D}/toma/ext_{n}.json", f"{D}/previews/ext_{n}", "--cuadros", "0.1", "2.6", "3.2", "5.3", "5.7", "7.8"], capture_output=True, text=True, encoding="utf-8", errors="replace"); print(n, "cuadros", r.returncode, round(time.time() - x), "s", (r.stdout + r.stderr)[-500:], flush=True)
    for t in (0., 3.) if r.returncode == 0 else ():
        T = []
        for c in (10, 50):
            f = f"{D}/toma/_mide_ext.json"; json.dump(dict(O, de=t, a=t + c / 30), open(f, "w", encoding="utf-8"), ensure_ascii=False); x = time.time(); subprocess.run([sys.executable, "nucleo/atlas3d/render.py", f, f"{D}/previews/_mide_ext.mp4"], check=True, **q); T.append(time.time() - x); os.remove(f); os.remove(f"{D}/previews/_mide_ext.mp4")
        print("MIDE", n, t, round((T[1] - T[0]) / 40, 3), "s/cuadro", [round(v, 1) for v in T], flush=True)
print("FIN")
