# -*- coding: utf-8 -*-
"""Arma un GLB por arena con lo que dejó arenas_export.py (dentro de turno.py):  python arenas_glb.py [clave ...]
Con interiores: en las arenas techadas (Dalaran, Robódromo, Torre del Grajo) se pelea DENTRO del edificio y mundo_glb.py lo quitaría.
Deja videos/_kit_atlas3d/wx/mundo/arena_<clave>.glb y <copia>/medidas/<clave>.json (piso por rejilla y lo que arde)."""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from arenas_export import ARENAS, BASE
RAIZ = os.path.abspath(AQUI + "/../../.."); MUNDO = RAIZ + "/videos/_kit_atlas3d/wx/mundo"
BLENDER = "C:/Program Files/Blender Foundation/Blender 4.2/blender.exe"
CENTRO = {   # en casillas; coordenada del GLB = (32 − casilla) × 533,33 yd en los dos ejes (mundo_glb.py deja el origen en el centro del mapa)
    "dalaran": (30.522, 29.56), "robodromo": (32.523, 32.315), "enigma": (31.5, 31.5), "torre_grajo": (29.266, 29.265), "tolviron": (31.2, 52.09), "ashamane": (21.608, 25.346),
    "pico_tigre": (30.8, 30.9), "nagrand": (19.523, 35.832), "filospada": (20.63, 26.78), "punta_gancho": (32.64, 30.1), "mugambala": (29.56, 35.61), "empireo": (30.646, 34.343),
    "nokhudon": (24.17, 33.0), "carniceria": (31.45, 31.38)}

if __name__ == "__main__":
    os.makedirs(BASE + "/medidas", exist_ok=True)
    for k in sys.argv[1:] or ARENAS:
        _, d, cas = ARENAS[k]; sal = f"{MUNDO}/arena_{k}.glb"; med = f"{BASE}/medidas/{k}.json"
        x, z = (round((32 - v) * 1600 / 3, 1) for v in CENTRO[k])
        env = {**os.environ, "ARENA_CENTRO": f"{x},{z}", "ARENA_MEDIDA": med}
        if os.path.exists(sal):                      # ya armada: solo se vuelve a medir
            subprocess.run([BLENDER, "-b", "-P", AQUI + "/medir_arena.py"], env={**env, "ARENA_GLB": sal}, capture_output=True); print(k, "medida", flush=True); continue
        if not all(os.path.exists(f"{BASE}/export/maps/{d}/_{c}.ok") for c in cas):
            print(k, "SIN EXPORTAR COMPLETA", flush=True); continue
        tmp = f"{BASE}/medidas/{k}.glb"
        r = subprocess.run([BLENDER, "-b", "-P", AQUI + "/../mundo_glb.py", "-P", AQUI + "/medir_arena.py", "--", f"{BASE}/export/maps/{d}", tmp, *cas, "--con-interiores"],
                           env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
        open(f"{BASE}/medidas/{k}.log", "w", encoding="utf-8").write(r.stdout + r.stderr)
        if os.path.exists(tmp) and os.path.exists(med):
            import shutil; shutil.move(tmp, sal); print(k, "ok", round(os.path.getsize(sal) / 1e6, 1), "MB", flush=True)
        else:
            print(k, "FALLÓ:", (r.stdout + r.stderr)[-500:], flush=True)
