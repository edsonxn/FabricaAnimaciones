# -*- coding: utf-8 -*-
"""Baja lo que falta de a uno, con pausa; si YouTube pide verificación 2 veces seguidas, PARA (no se esquiva). Desde la raíz."""
import json, os, subprocess, sys, time
V = "videos/wow_premios_viaje"
bq = json.load(open(f"{V}/busquedas.json", encoding="utf-8"))
ids = sys.argv[1:] or [k for k, v in bq.items() if "_copia" not in v and v["_frase"] != "retazo" and not os.path.exists(f"{V}/medios/{k}.mp4")]
seg = 0
for k in ids:
    r = subprocess.run([sys.executable, "fab.py", "wow_premios_viaje", "bajar", k, "-j", "1"] + (["--rehacer"] if sys.argv[1:] else []),
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    lin = next((l for l in (r.stdout + r.stderr).splitlines() if k in l and ("ok " in l or "FALL" in l)), "?")
    print(lin.strip()[:150], flush=True)
    seg = seg + 1 if "not a bot" in lin else 0
    if seg >= 2:
        print("YouTube pide verificación: paro aquí"); break
    time.sleep(20)
print("faltan:", *[k for k, v in bq.items() if "_copia" not in v and v["_frase"] != "retazo" and not os.path.exists(f"{V}/medios/{k}.mp4")])
