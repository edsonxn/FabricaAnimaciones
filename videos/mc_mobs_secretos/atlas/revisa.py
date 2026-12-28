# -*- coding: utf-8 -*-
"""chequeo.py + repetidos.py sobre las tomas ya escritas, en una copia con su _lista.json provisional (la de verdad solo se
escribe al entregar los mp4: efectos.py la lee). python -X utf8 revisa.py [T8 …]"""
import atexit, json, os, shutil, subprocess, sys, tempfile
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, AQUI)
import tomas_def as TD
C = os.path.join(os.environ.get("TEMP", tempfile.gettempdir()), f"mc_mobs_secretos_rev{os.getpid()}", "mc_mobs_secretos", "atlas", "tomas"); shutil.rmtree(C, ignore_errors=True); os.makedirs(C)
atexit.register(shutil.rmtree, os.path.dirname(os.path.dirname(os.path.dirname(C))), True)
hay = [t for t in TD.TOMAS if os.path.exists(os.path.join(AQUI, "tomas", t + ".json"))]
for t in hay: shutil.copy(os.path.join(AQUI, "tomas", t + ".json"), C)
shutil.copy(os.path.join(AQUI, "tomas", "_eventos2d.json"), C)
json.dump({t: list(TD.TOMAS[t]) for t in hay}, open(os.path.join(C, "_lista.json"), "w"))
for t in sys.argv[1:] or hay:
    r = subprocess.run([sys.executable, "-X", "utf8", "nucleo/atlas3d/chequeo.py", os.path.join(C, t + ".json")], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8")
    ls = [x for x in (r.stdout + r.stderr).splitlines() if ("ERROR" in x or "AVISO" in x) and "RESUMEN" not in x and "U21" not in x and "desenfoque" not in x and "NO EXISTE pa" not in x]
    print("==", t); print("\n".join(x[:230] for x in ls))
r = subprocess.run([sys.executable, "-X", "utf8", "nucleo/atlas3d/repetidos.py", os.path.dirname(os.path.dirname(C))], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8")
print((r.stdout + r.stderr)[-1800:])
