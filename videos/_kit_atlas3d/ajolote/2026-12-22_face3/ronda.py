"""python ronda.py <n>: compat (solo ronda 1) + reel completo mudo + hojas. Todo dentro de turno.py."""
import subprocess, sys
n = sys.argv[1]; O = "videos/_kit_atlas3d/ajolote/2026-12-22_face3"
L = ([[f"{O}/compat.py"]] if n == "1" else []) + [["nucleo/face3d/render.py", "jch_feria_tres_dias", "--revisa"], ["nucleo/face3d/render.py", "jch_feria_tres_dias", "--aun-asi"], ["videos/jch_feria_tres_dias/codigo/hojas.py", f"r{n}"]]
for c in L: print("==", c, flush=True); print("salida", subprocess.run([sys.executable] + c, cwd="C:/FabricaAnimaciones").returncode, flush=True)
