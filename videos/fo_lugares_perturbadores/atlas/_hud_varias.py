"""Pasa hud.py a varias tomas en paralelo (solo CPU: PIL + ffmpeg; el 3D no se toca). 15-dic.
Uso (en turno.py): python -X utf8 videos/fo_lugares_perturbadores/atlas/_hud_varias.py T5 T11 ... [--n 4]"""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__))
a = sys.argv[1:]; n = 4
if "--n" in a:
    i = a.index("--n"); n = int(a[i + 1]); del a[i:i + 2]

def uno(T):
    with open(os.path.join(AQUI, f"_hud3_{T}.log"), "w", encoding="utf-8") as f:
        r = subprocess.run([sys.executable, "-X", "utf8", os.path.join(AQUI, "hud.py"), T], stdout=f, stderr=subprocess.STDOUT)
    print(("OK " if r.returncode == 0 else "FALLO ") + T, flush=True)
    return r.returncode

with ThreadPoolExecutor(n) as ex:
    malos = [T for T, rc in zip(a, ex.map(uno, a)) if rc]
sys.exit(1 if malos else 0)
