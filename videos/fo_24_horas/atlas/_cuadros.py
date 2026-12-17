# -*- coding: utf-8 -*-
"""cuadros §R78 de varias tomas (cada `paso` s) + su hoja: python _cuadros.py T1 T2 … [--paso 2.5]"""
import json, os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
args = [a for a in sys.argv[1:] if not a.startswith("--")]; paso = 2.5
if "--paso" in sys.argv: paso = float(sys.argv[sys.argv.index("--paso") + 1]); args = [a for a in args if a != str(paso) and a != sys.argv[sys.argv.index("--paso") + 1]]
L = json.load(open(os.path.join(AQUI, "tomas", "_lista.json")))
for T in args:
    dur = L[T][1] - L[T][0]; ts = [round(i * paso, 2) for i in range(int(dur / paso) + 1)]
    dest = os.path.join(AQUI, "..", "previews", "_camara", T); os.makedirs(dest, exist_ok=True)
    for f in os.listdir(dest):
        if f.endswith(".jpg"): os.remove(os.path.join(dest, f))
    subprocess.run([sys.executable, "-X", "utf8", os.path.join(RAIZ, "nucleo", "atlas3d", "render.py"), os.path.join(AQUI, "tomas", T + ".json"), dest,
                    "--cuadros", *map(str, ts)], check=True, cwd=RAIZ)
    subprocess.run([sys.executable, os.path.join(AQUI, "_hoja.py"), T], check=True)
