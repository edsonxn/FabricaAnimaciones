# -*- coding: utf-8 -*-
"""Relieve real (terreno.py) de los 4 lugares del video que brotan enteros. python -I -X utf8 atlas/haz_dioramas.py [nombre…]"""
import json, os, subprocess, sys
os.chdir(r"C:/FabricaAnimaciones"); A = "videos/tes_seguidores_nunca/atlas/diorama/"
D = {   # centro del juego, uv en el papel, radio (juego), k, agua_z, paleta
 "riverwood": ([21900, -45400], [.5325, .6500], 4700, .00128, -265, [[20255, -45893], [22722, -41780], [19500, -44800], [18500, -46000], [22000, -43800]], dict(pasto="#6c7a3a", tierra="#7a6646", roca="#77736a", nieve="#e8ecf0", nieve_z=9000)),
 "darkwater": ([121300, -33900], [.7633, .6028], 4300, .00140, -10330, [[122000, -38500], [120500, -37500], [118500, -34500], [122500, -36500]], dict(pasto="#8a8152", tierra="#80694a", roca="#7b7468", nieve="#e8ecf0", nieve_z=None)),
 "luz_oscura": ([147400, -116700], [.836, .868], 3500, .00130, None, None, dict(pasto="#93803c", tierra="#7c5f3a", roca="#6f6a62", nieve="#e8ecf0", nieve_z=20000)),
 "hillgrund": ([82900, -16700], [.6750, .5485], 3000, .00165, -8950, [[86000, -17000], [85800, -14500], [86000, -19000]], dict(pasto="#847d48", tierra="#75624a", roca="#74706a", nieve="#e8ecf0", nieve_z=None)),
}
for n in sys.argv[1:] or D:
    c, uv, R, k, az, sem, pal = D[n]
    cfg = dict(land=[f"videos/_kit_atlas3d/bethesda_crudo/tes/seg_{n}.json"], agua_z=az, agua_semilla=sem, centro=c, uv=uv, k=k, D=75, radio=R, caja_m=int(R * 1.4), exag=1.0, zocalo=.55,
               salida=A + n, px=768, semilla=7 + len(n), ruido=.2, paleta=pal)
    json.dump(cfg, open(A + n + "_cfg.json", "w"), indent=1)
    print(n, subprocess.run([sys.executable, "-I", "-X", "utf8", "nucleo/atlas3d/bethesda/terreno.py", A + n + "_cfg.json"], capture_output=True, text=True, encoding="utf-8", errors="replace"))
