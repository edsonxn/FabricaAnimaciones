# -*- coding: utf-8 -*-
"""Un solo turno: cuadros de T3 → render de T6 T7 T5 → render de T3 SOLO si para entonces ya tiene su ✔ en REVISION.md"""
import os, re, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", ".."))
def corre(*a): return subprocess.run([sys.executable, "-X", "utf8", os.path.join(A, a[0]), *a[1:]], cwd=R).returncode
corre("sueltos.py", "T3:21.6,22.6,23.31")
corre("entrega.py", "T6", "T7", "T5")
if re.search(r"^revisión pre-render ✔ T3 ", open(os.path.join(A, "REVISION.md"), encoding="utf-8").read(), re.M): corre("entrega.py", "T3")
else: print("T3 SIN ✔: no se renderiza", flush=True)
print("FIN LOTE", flush=True)
