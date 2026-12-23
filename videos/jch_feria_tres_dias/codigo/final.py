"""render mudo -> mezcla final -> detectores -> revision del MASTER (todo dentro de turno.py)."""
import subprocess, sys
for c in (["nucleo/face3d/render.py", "jch_feria_tres_dias"], ["nucleo/face3d/mezcla.py", "jch_feria_tres_dias", "--final"], ["nucleo/detectores.py", "jch_feria_tres_dias", "--master"], ["videos/jch_feria_tres_dias/codigo/revisa_master.py"]):
    print("==", c, flush=True); r = subprocess.run([sys.executable] + c, cwd="C:/FabricaAnimaciones").returncode; print("salida", r, flush=True)
    if r and "detectores" not in c[0]: sys.exit(r)
