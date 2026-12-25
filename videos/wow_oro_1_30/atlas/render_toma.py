# -*- coding: utf-8 -*-
"""Render completo de tomas con ✔ del revisor, midiendo el ritmo:  python …/render_toma.py P5B [P4E …]   (dentro de turno.py) → render/<T>.mp4 + render/ritmo.json
Usa una copia fija del JSON aprobado (render/<T>.json) para que nada lo cambie a medio render."""
import json, os, shutil, subprocess, sys, time
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", "..")); D = os.path.join(A, "render"); os.makedirs(D, exist_ok=True); J = os.path.join(D, "ritmo.json")
for T in sys.argv[1:]:
    esc = os.path.join(D, T + ".json")
    if not os.path.exists(esc): shutil.copy(os.path.join(A, "tomas", T + ".json"), esc)
    s = json.load(open(esc, encoding="utf-8"))["a"]; t = time.time(); r = subprocess.run([sys.executable, os.path.join(R, "nucleo/atlas3d/render.py"), esc, os.path.join(D, T + ".mp4")], cwd=R); dt = time.time() - t
    m = json.load(open(J, encoding="utf-8")) if os.path.exists(J) else {}; m[T] = dict(toma_s=s, render_s=round(dt), por_segundo=round(dt / s, 1), ok=r.returncode == 0, fin=time.strftime("%Y-%m-%d %H:%M")); json.dump(m, open(J, "w", encoding="utf-8"), indent=1); print("RITMO", T, m[T], flush=True)
