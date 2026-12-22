# -*- coding: utf-8 -*-
"""Tras `seleccionar`: idioma de la voz, tiempos reales y 1.a hoja de cuadros (correr dentro de turno.py)."""
import subprocess, sys
v = "jch_feria_tres_dias"
for c in (["nucleo/idioma_voz.py", v], ["nucleo/face3d/tiempos.py", v], ["nucleo/face3d/render.py", v, "--cada", "2.5"]):
    r = subprocess.run([sys.executable, *c]); print(">>", c[0], r.returncode, flush=True)
    if r.returncode and "tiempos" in c[0]: sys.exit(1)
