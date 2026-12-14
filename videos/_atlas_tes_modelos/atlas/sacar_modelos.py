# -*- coding: utf-8 -*-
"""Modelos de Skyrim SE para la demo (13-dic-2026): ciudad + sueltos → videos/_kit_atlas3d/modelos_tes/*.glb (no van a git).
  python -I -X utf8 videos/_atlas_tes_modelos/atlas/sacar_modelos.py [nombre …]
"""
import subprocess
import sys

K = "nucleo/atlas3d/bethesda/"
C = "videos/_kit_atlas3d/bethesda_crudo/tes/"
SUELTOS = {
    "pino05": "meshes/landscape/trees/treepineforest05.nif", "pino03": "meshes/landscape/trees/treepineforest03.nif",
    "matorral": "meshes/landscape/plants/thicket01.nif", "arbusto_amarillo": "meshes/landscape/plants/yellowshrub02.nif",
    "arbusto_tundra": "meshes/landscape/plants/tundrashrub03.nif", "arbusto_seco": "meshes/landscape/plants/deadshrub01.nif",
    "roca_l01": "meshes/landscape/rocks/rockl01.nif", "roca_l03": "meshes/landscape/rocks/rockl03.nif",
    "rocas_l01": "meshes/landscape/rocks/rockpilel01.nif",
    "dragon": "meshes/actors/dragon/character assets/dragon.nif",
    "vela_cuerno": "meshes/clutter/candles/candlehorntable01.nif", "candelabro": "meshes/clutter/candles/candlehornfloor01.nif",
    "libro1": "meshes/clutter/books/basicbook01.nif", "libro4": "meshes/clutter/books/basicbook04.nif",
    "jarra": "meshes/clutter/dining set/basictankard01.nif", "copa": "meshes/clutter/glazedgoblet01.nif",
}
pedir = sys.argv[1:] or ["ciudad", "afueras", *SUELTOS]
for n in pedir:
    if n == "ciudad":
        cmd = [sys.executable, "-I", "-X", "utf8", K + "ciudad.py", "tes", C + "whiterun_refs.json", "whiterun_ciudad",
               "--centro", "27297", "-3488", "0", "--incluye", "architecture/,landscape/rocks,landscape/trees,landscape/cliffs",
               "--quita", "lod,effects,fx"]
    elif n == "afueras":            # granjas, establos y cercas de fuera de la muralla (Tamriel), sin repetir la ciudad
        cmd = [sys.executable, "-I", "-X", "utf8", K + "ciudad.py", "tes", C + "whiterun_tamriel.json", "whiterun_afueras",
               "--centro", "27297", "-3488", "0", "--incluye", "architecture/", "--quita", "lod,effects,fx,wrcitywalls,wrwall",
               "--caja", "16797", "-13988", "37797", "7012", "--fuera", "18800", "-11900", "36000", "5000"]
    else:
        cmd = [sys.executable, "-I", "-X", "utf8", K + "modelo.py", "tes", n, SUELTOS[n]]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("==", n, r.returncode, "\n".join(l for l in r.stdout.splitlines() if l.startswith(("MALLAS", "GLB", "REFS", "FALLA")))[-400:], flush=True)
