# -*- coding: utf-8 -*-
"""Cuadros LIMPIOS 1920x1080 (sin HUD, 32 muestras) para las miniaturas con el Atlas a la vista → atlas/_mini/.
  python nucleo/atlas3d/turno.py --yo er_fia_atrocidades "python -X utf8 videos/er_fia_atrocidades/atlas/mini.py" """
import glob, json, os, shutil, subprocess, sys
os.environ["FI_MUESTRAS"] = "32"
A = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(A, "..", "..", "..")); sys.path.insert(0, A); O = os.path.join(A, "_mini"); os.makedirs(O, exist_ok=True)
subprocess.run([sys.executable, "-X", "utf8", os.path.join(A, "tomas.py")], check=True, cwd=RAIZ)
import tomas as T
P = {"T2_pasillo": [("cuarto_fia", T.tMu + .4), ("abrazo", T.tBra + 1.4)], "T5_velo": [("velo_levantado", T.tVelo + .8)], "T1b_ascua": [("ascua_cruza", T.tQue + .2), ("ascua_raices", T.tDij + .8)]}
for n, q in P.items():
    g0 = T.LISTA[n][0]; tmp = os.path.join(A, "_pruebas", "_mini_" + n); ts = [round(t - g0, 2) for _, t in q]
    subprocess.run([sys.executable, "-X", "utf8", "nucleo/atlas3d/render.py", os.path.join(A, "tomas", n + ".json"), tmp, "--cuadros"] + [str(t) for t in ts], cwd=RAIZ, check=True)
    for (nom, _), t in zip(q, ts): shutil.copy(os.path.join(tmp, f"a3d_{n}_{t:05.2f}.jpg"), os.path.join(O, nom + ".jpg")); print("MINI", nom, flush=True)
