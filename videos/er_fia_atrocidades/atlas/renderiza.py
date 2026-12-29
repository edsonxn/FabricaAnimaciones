# -*- coding: utf-8 -*-
"""Render definitivo + HUD de las tomas dadas, dentro de UN turno: python renderiza.py T1_cabeza [...]. Se detiene en el primer error; no reescribe los JSON."""
import json, os, subprocess, sys, time
A = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(A, "..", "..", "..")); os.makedirs(f"{A}/render", exist_ok=True); os.makedirs(f"{A}/final", exist_ok=True)
env = {k: v for k, v in os.environ.items() if k != "FI_MUESTRAS"}; env["FI_DEST"] = "tomas_def"; subprocess.run([sys.executable, "-X", "utf8", f"{A}/tomas.py"], cwd=RAIZ, check=True, env=env)      # definitivos aparte
for n in sys.argv[1:]:
    d = json.load(open(f"{A}/tomas_def/{n}.json", encoding="utf-8")); m = [c.get("muestras") for c in d["capas"] if c.get("tipo") == "pro"] + [d.get("muestras")]
    if 16 in m: raise SystemExit(f"{n}: JSON de REVISIÓN (16 muestras); corre tomas.py sin FI_MUESTRAS")
    t = time.time(); subprocess.run([sys.executable, "-X", "utf8", "nucleo/atlas3d/render.py", f"{A}/tomas_def/{n}.json", f"{A}/render/{n}.mp4"], cwd=RAIZ, check=True); t1 = time.time()
    subprocess.run([sys.executable, "-X", "utf8", f"{A}/hud.py", n], cwd=RAIZ, check=True); print(f"HECHA {n}: 3D {t1 - t:.0f} s, HUD {time.time() - t1:.0f} s", flush=True)
