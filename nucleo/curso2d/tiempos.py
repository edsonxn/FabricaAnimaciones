# -*- coding: utf-8 -*-
"""Mide las voces de varias piezas del curso (seleccionar + tiempo). Va dentro de turno.py (Whisper usa la GPU)."""
import subprocess, sys
mal = 0
for v in sys.argv[1:]:
    for etapa in ("seleccionar", "tiempo"):
        r = subprocess.run([sys.executable, "fab.py", v, etapa])
        print(f"== {v} {etapa}: {r.returncode}", flush=True)
        if r.returncode:
            mal = 1; break
sys.exit(mal)
