# -*- coding: utf-8 -*-
"""Cuadros SUELTOS para comprobar arreglos sin rehacer la hoja entera: python sueltos.py T8:8.8,17.7 T4:20.2 → previews/atlas/_fix/<T>/ (va dentro de turno.py)"""
import glob, os, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", ".."))
import json
if sys.argv[1:] == ["--cola"]: sys.argv[1:] = json.load(open(os.path.join(A, "sueltos_cola.json"))) if os.path.exists(os.path.join(A, "sueltos_cola.json")) else []; print("sueltos:", sys.argv[1:], flush=True)      # la lista se lee al tomar el turno
for q in sys.argv[1:]:
    T, ts = q.split(":"); sal = os.path.join(A, "..", "previews", "atlas", "_fix", T); os.makedirs(sal, exist_ok=True)
    for v in glob.glob(os.path.join(sal, "*.jpg")): os.remove(v)
    r = subprocess.run([sys.executable, "-X", "utf8", "nucleo/atlas3d/render.py", f"videos/mc_mobs_secretos/atlas/tomas/{T}.json", sal, "--cuadros", *ts.split(",")], cwd=R)
    print(T, "rc", r.returncode, len(glob.glob(os.path.join(sal, "*.jpg"))), "cuadros", flush=True)
