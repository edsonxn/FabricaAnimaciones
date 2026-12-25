# -*- coding: utf-8 -*-
"""UN turno: saca vivo_chance_manos (si falta) y cuadros + hojas HUD de las tomas dadas."""
import os, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", "..")); PY = [sys.executable, "-X", "utf8"]
def c(*a): print("==", *a[:3], flush=True); return subprocess.run([*PY, *a], cwd=R).returncode
if not os.path.exists(os.path.join(R, "videos", "_kit_atlas3d", "modelos_fo", "vivo_chance_manos.glb")): c(os.path.join(A, "personas.py"), "vivo_chance_manos")
if not os.path.exists(os.path.join(R, "videos", "_kit_atlas3d", "modelos_fo", "candelero.glb")): c(os.path.join(A, "sacar_modelos.py"), "candelero")
c(os.path.join(A, "tomas.py"))
for t in sys.argv[1:] or [f"T{i}" for i in range(1, 7)]:
    c(os.path.join(A, "_cuadros.py"), t, "--paso", "2", "--anclas", "--sueltos", "--mas"); c(os.path.join(A, "_hojas_hud.py"), t)
import time; print("LISTO", time.strftime("%H:%M:%S"), flush=True)
