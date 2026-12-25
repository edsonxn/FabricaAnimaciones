# -*- coding: utf-8 -*-
"""UN turno: catálogo de modelos + T4 sin mejoras AAA + cuadros de T1-T6 con anclas + hojas con HUD. argumentos: tomas y/o --sin-catalogo"""
import os, shutil, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", "..")); D = os.path.join(A, "..", "previews", "_camara"); PY = [sys.executable, "-X", "utf8"]
T = [a for a in sys.argv[1:] if not a.startswith("--")] or [f"T{i}" for i in range(1, 7)]
def c(*a, **k): print("==", *a[:3], flush=True); return subprocess.run([*PY, *a], cwd=R, **k).returncode
if os.path.exists(os.path.join(A, "_extrae_ya")):          # lo que falte por sacar, una sola vez
    c(os.path.join(A, "sacar_modelos.py"), "ficha_platino", "lucky38_torre"); c(os.path.join(A, "personas.py"), "vivo_drifter"); os.remove(os.path.join(A, "_extrae_ya"))
if "--sin-catalogo" not in sys.argv:
    c(os.path.join(A, "_catalogo.py"))
    c(os.path.join(A, "tomas.py"), env={**os.environ, "SIN_MEJORAS": "1"}); shutil.copy(os.path.join(A, "tomas", "T4.json"), os.path.join(D, "T4_sin.json"))
c(os.path.join(A, "tomas.py"))
if "--sin-catalogo" not in sys.argv:
    c(os.path.join(R, "nucleo", "atlas3d", "render.py"), os.path.join(D, "T4_sin.json"), os.path.join(D, "T4_sin"), "--cuadros", "2", "14", "18", "24", "32", "38")
for t in T:
    c(os.path.join(A, "_cuadros.py"), t, "--paso", "2", "--anclas"); c(os.path.join(A, "_hojas_hud.py"), t)
