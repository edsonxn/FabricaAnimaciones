"""Pasa los sonidos de las tomas 3D (atlas/sfx/listo/*.wav) a sfx/at_<nombre>.mp3, donde los busca efectos.py."""
import glob, os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for f in sorted(glob.glob("atlas/sfx/listo/*.wav")):
    d = "sfx/at_" + os.path.splitext(os.path.basename(f))[0] + ".mp3"
    if not os.path.exists(d) or os.path.getmtime(d) < os.path.getmtime(f):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-b:a", "192k", d], check=True); print(d)
