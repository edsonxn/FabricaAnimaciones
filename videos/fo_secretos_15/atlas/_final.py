# -*- coding: utf-8 -*-
"""render final de las tomas dadas (con ✔ del revisor) + su capa 2D: python _final.py T3 … → render/Tn.mp4 → final/Tn.mp4"""
import os, subprocess, sys, time
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", "..")); PY = [sys.executable, "-X", "utf8"]
os.makedirs(os.path.join(A, "render"), exist_ok=True); mal = 0
for t in sys.argv[1:]:
    t0 = time.time(); r = subprocess.run([*PY, os.path.join(R, "nucleo", "atlas3d", "render.py"), os.path.join(A, "tomas", t + ".json"), os.path.join(A, "render", t + ".mp4")], cwd=R).returncode
    print(t, "render", r, round(time.time() - t0), "s", flush=True)
    if r == 0: r = subprocess.run([*PY, os.path.join(A, "hud.py"), t], cwd=R).returncode; print(t, "hud", r, round(time.time() - t0), "s", flush=True)
    mal += r != 0
sys.exit(mal)
