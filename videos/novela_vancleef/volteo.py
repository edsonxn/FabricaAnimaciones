# -*- coding: utf-8 -*-
"""¿qué piezas tienen caras de espaldas? (el motor pinta SOLO la de enfrente): la vuelta de cada triángulo contra su normal. python volteo.py set/a.glb …"""
import sys, numpy as np, sets1
from recorta_wmo import leer, datos
for f in sys.argv[1:]:
    j, B = leer(f); o = []
    for m in j["meshes"]:
        for p in m["primitives"]:
            a = p["attributes"]
            if "NORMAL" not in a or "indices" not in p: continue
            P, N, I = datos(j, B, a["POSITION"]).astype(float), datos(j, B, a["NORMAL"]).astype(float), datos(j, B, p["indices"]).reshape(-1, 3).astype(int); t = P[I]; g = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); k = np.linalg.norm(g, axis=1) > 1e-9; mal = float(((g * N[I].mean(1)).sum(1) < 0)[k].mean()) if k.any() else 0
            if mal > .15: o.append((round(mal * 100), len(I), m.get("name")))
    print(f.split("/")[-1], sorted(o, reverse=True)[:30] or "bien")
