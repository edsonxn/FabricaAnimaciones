"""render mudo -> mezcla final -> detectores -> revision del MASTER (todo dentro de turno.py)."""
import subprocess, sys
for c in (["nucleo/face3d/render.py", "jch_calles_tapadas", "--revisa"], ["nucleo/face3d/render.py", "jch_calles_tapadas"], ["nucleo/face3d/mezcla.py", "jch_calles_tapadas", "--final"], ["nucleo/detectores.py", "jch_calles_tapadas", "--master"], ["videos/jch_calles_tapadas/codigo/revisa_master.py"]):
    print("==", c, flush=True); r = subprocess.run([sys.executable] + c, cwd="C:/FabricaAnimaciones").returncode; print("salida", r, flush=True)
    if r and "detectores" not in c[0]: sys.exit(r)
