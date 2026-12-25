"""Seguro del cierre: solo sigue si las 6 tomas finales existen, están completas y hay disco. Uso dentro de turno, antes de video_paralelo."""
import os, shutil, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
mal = [n for n in ("T1", "T2", "T3", "T4", "T5", "T6") if not os.path.exists(f"atlas/final/{n}.mp4")
       or subprocess.run(["ffprobe", "-v", "error", f"atlas/final/{n}.mp4"]).returncode]
gb = shutil.disk_usage("C:/").free / 1e9
print("tomas que faltan:", mal, "disco libre %.0f GB" % gb)
sys.exit(1 if mal or gb < 15 else 0)
