# -*- coding: utf-8 -*-
"""El farol de Arroyo de la Luna que quedaba justo tras los pies de Edwin (escolta 37.9) y en plena ruta suya: python mueve_farol.py [--ver] → set/arroyo.glb (1.25 yd hacia +z; una sola vez)"""
import os, sys, numpy as np, retoca_glb as R
f = os.path.dirname(os.path.abspath(__file__)) + "/set/arroyo.glb"; j, b = R.leer(f); b = bytearray(b); C = np.array((-13.45, -2.05)); DZ = 1.25; n = 0
for k in j["nodes"]:
    if "mesh" not in k or k["name"].startswith("suelo") : continue
    for p in j["meshes"][k["mesh"]]["primitives"]:
        a = j["accessors"][p["attributes"]["POSITION"]]; v = j["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); P = np.frombuffer(bytes(b[o:o + a["count"] * 12]), np.float32).reshape(-1, 3).copy()
        m = np.hypot(P[:, 0] - C[0], P[:, 2] - C[1]) < 1.0
        if m.sum() < 3: continue
        print(k["name"], len(P), "cerca", m.sum(), P[m].min(0).round(2), P[m].max(0).round(2), v.get("byteStride")); 
        if "--ver" in sys.argv or not k["name"].startswith("g_1906"): continue
        P[m, 2] += DZ; b[o:o + a["count"] * 12] = P.astype(np.float32).tobytes(); a["min"], a["max"] = P.min(0).tolist(), P.max(0).tolist(); n += m.sum()
if n: R.guarda(f, j, b)
print("movidos", n)
