# -*- coding: utf-8 -*-
"""Modelos de Fallout New Vegas para la demo (13-dic-2026): Las Vegas del Yermo (el Strip como se ve desde fuera, Freeside,
carreteras) + sueltos → videos/_kit_atlas3d/modelos_fo/*.glb (no van a git).
  python -I -X utf8 videos/_atlas_fo_modelos/atlas/sacar_modelos.py [nombre …]
"""
import subprocess
import sys

K = "nucleo/atlas3d/bethesda/"
C = "videos/_kit_atlas3d/bethesda_crudo/fo/"
SUELTOS = {
    "lucky38": "meshes/architecture/strip/lucky38.nif",
    "palmera": "meshes/landscape/trees/nvqueenpalm01.nif", "palmera_datil": "meshes/landscape/trees/nvdatepalm01.nif",
    "yuca": "meshes/landscape/trees/yuccabnv.nif", "cactus_barril": "meshes/trees/barrel_cactus/nv_barrelcactus02.nif",
    "nopal": "meshes/trees/prickly_pear_cactus/nv_pricklypearcactus02.nif", "gobernadora": "meshes/clutter/creosotebush/creosotebushsm.nif",
    "agave": "meshes/trees/nevada_agave/nv_nevadaagave01.nif", "enebro": "meshes/trees/nv_jtown_trees/nv_westjuniper01.nif",
    "fichas": "meshes/clutter/casino/pokerchiprackfull.nif", "ficha": "meshes/clutter/casino/pokerchip01.nif",
    "cenicero": "meshes/clutter/ashtray/ashtray01.nif", "chapa": "meshes/clutter/junk/ssbottlecap.nif",
    "nuka_quartz": "meshes/clutter/junk/nv/nvnukacolaquartz.nif",
}
pedir = sys.argv[1:] or ["vegas", *SUELTOS]
for n in pedir:
    if n == "vegas":
        cmd = [sys.executable, "-I", "-X", "utf8", K + "ciudad.py", "fo", C + "strip_wl.json", "vegas_ciudad",
               "--centro", "-18889", "96472", "0", "--incluye", "architecture/,landscape/roads,nv_rocks,landscape/rocks",
               "--quita", "lod,effects,fx,sidewalk,decals,rubble,litter,curb,lightpollution,lightswl,lightsclose,imposter,decal,glows", "--caja", "-27689", "87672", "-10089", "105272"]
    else:
        cmd = [sys.executable, "-I", "-X", "utf8", K + "modelo.py", "fo", n, SUELTOS[n]]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("==", n, r.returncode, "\n".join(l for l in r.stdout.splitlines() if l.startswith(("MALLAS", "GLB", "REFS", "FALLA")))[-400:] or r.stdout[-600:], flush=True)
