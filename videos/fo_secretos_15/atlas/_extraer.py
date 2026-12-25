# -*- coding: utf-8 -*-
"""Un solo turno de máquina: utilería + personajes animados + escenarios (solo lo que falte)."""
import subprocess, sys
A = "C:/FabricaAnimaciones/videos/fo_secretos_15/atlas/"
for c in (["personas.py", "--faltan"], ["sacar_modelos.py", "--faltan"], ["pueblos.py", "ciudad"]):
    subprocess.run([sys.executable, "-I", "-X", "utf8", A + c[0], *c[1:]], cwd="C:/FabricaAnimaciones")
