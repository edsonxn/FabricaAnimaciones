"""compatibilidad con los reels viejos -> render final completo del reel de la feria (todo en un turno)."""
import subprocess, sys
for c in (["videos/_kit_atlas3d/ajolote/2026-12-22_face3/compat.py"], ["videos/jch_feria_tres_dias/codigo/final.py"]):
    print("==", c, flush=True); print("salida", subprocess.run([sys.executable] + c, cwd="C:/FabricaAnimaciones").returncode, flush=True)
