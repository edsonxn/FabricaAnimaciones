"""Regenera las tomas, las revisa y las renderiza con su capa 2D. Va ENTERO dentro de turno.py (GPU):

    python nucleo/atlas3d/turno.py --yo cod_cambios_zombies "python -X utf8 videos/cod_cambios_zombies/atlas/render_todo.py"
    (con timeline provisional: anteponer CZ_TL=videos/cod_cambios_zombies/atlas/_pruebas/timeline_prov.json)

Para si chequeo/repetidos dan ERROR. Deja atlas/render/T*.mp4 (+ .anclas.json) y T*_3d.mp4 (crudo) y un resumen con la
duración real de cada mp4 en atlas/render/_entrega.txt.
"""
import json
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, "..", "..", ".."))
PY = sys.executable
env = dict(os.environ, PYTHONUTF8="1")


def corre(*a):
    print(">>", " ".join(a), flush=True)
    r = subprocess.run(list(a), cwd=RAIZ, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout[-3000:], r.stderr[-2000:], flush=True)
    return r


corre(PY, "-X", "utf8", os.path.join(AQUI, "tomas.py"))
r = corre(PY, "-X", "utf8", "nucleo/atlas3d/chequeo.py", "videos/cod_cambios_zombies/atlas/tomas", "--canal", "cronicas_cod")
_err = [l for l in r.stdout.splitlines() if "ERROR" in l and "RESUMEN" not in l and "efectos.py" not in l]
if _err:                       # el ERROR de «efectos.py no mete las tomas» es de Tlacuache (aún no las monta): no frena
    sys.exit("chequeo con ERROR en las tomas: no se renderiza")
r = corre(PY, "-X", "utf8", "nucleo/atlas3d/repetidos.py", "videos/cod_cambios_zombies")
if "0 reciclajes" not in r.stdout:
    sys.exit("repetidos con ERROR: no se renderiza")
lista = json.load(open(os.path.join(AQUI, "tomas", "_lista.json"), encoding="utf-8"))
os.makedirs(os.path.join(AQUI, "render"), exist_ok=True)
lineas = []
for n, (g0, g1) in lista.items():
    corre(PY, "-X", "utf8", "nucleo/atlas3d/render.py", f"videos/cod_cambios_zombies/atlas/tomas/{n}.json",
          f"videos/cod_cambios_zombies/atlas/render/{n}_3d.mp4")
    corre(PY, "-X", "utf8", os.path.join(AQUI, "hud.py"), n)
    mp4 = os.path.join(AQUI, "render", n + ".mp4")
    d = subprocess.run(["C:/ffmpeg/bin/ffprobe.exe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4],
                       capture_output=True, text=True).stdout.strip()
    lineas.append(f"{n}: {mp4}  dur={float(d):.2f} s  global {g0:.2f}-{g1:.2f}")
tl = os.environ.get("CZ_TL", "timeline.json")
open(os.path.join(AQUI, "render", "_entrega.txt"), "w", encoding="utf-8").write(f"timeline: {tl}\n" + "\n".join(lineas) + "\n")
print("\n".join(lineas))
