# -*- coding: utf-8 -*-
"""Baja al piso lo que flota sobre la cubierta en set/barco.glb (27-dic, nota de Edson: barril flotando). python apoya_barco.py [--seco]"""
import json, struct, sys, numpy as np, trimesh, sets2
from rayo import hits
f = "set/barco.glb"; b = bytearray(open(f, "rb").read()); n = struct.unpack("<I", b[12:16])[0]; g = json.loads(b[20:20 + n]); base = 20 + n + 8; s = trimesh.load(f, process=False)
for nd in g["nodes"]:
    if not str(nd.get("name")).startswith("relleno_35") or "mesh" not in nd: continue
    for p in g["meshes"][nd["mesh"]]["primitives"]:
        a = g["accessors"][p["attributes"]["POSITION"]]; v = g["bufferViews"][a["bufferView"]]; o = base + v.get("byteOffset", 0) + a.get("byteOffset", 0); V = np.frombuffer(b, np.float32, a["count"] * 3, o).reshape(-1, 3).copy(); ia = g["accessors"][p["indices"]]; iv = g["bufferViews"][ia["bufferView"]]; I = np.frombuffer(b, {5123: np.uint16, 5125: np.uint32}[ia["componentType"]], ia["count"], base + iv.get("byteOffset", 0) + ia.get("byteOffset", 0)).reshape(-1, 3)
        if any(k in nd for k in ("translation", "rotation", "scale", "matrix")): continue
        _, q = np.unique(V.round(3), axis=0, return_inverse=True); q = q.ravel(); G = trimesh.graph.connected_component_labels(np.r_[q[I[:, :2]], q[I[:, 1:]]], node_count=q.max() + 1)[q]
        for c in np.unique(G):
            m = G == c; W = V[m]; e = np.ptp(W, axis=0)
            if not (.4 < e.max() < 2.2 and e.min() > .35 and 7.5 < W[:, 0].mean() < 18.8 and -1 < W[:, 2].mean() < 44): continue
            x, z, y0 = W[:, 0].mean(), W[:, 2].mean(), W[:, 1].min(); pi = sets2.cub(x, z)
            if y0 - pi < .12: continue
            h = [k for k in hits([f], np.array([x, W[:, 1].max() + .01, z], float), np.array([0., -1, 0]), 40)]; ab = [k for k in h if k[3][1] < y0 - .03]; t = ab[0][3][1] if ab else pi
            if y0 - t > .12: print(nd["name"], f"({x:.1f},{z:.1f}) flota {y0 - t:.2f} yd, tam {e.round(2)}"); V[m, 1] -= y0 - max(t, pi) + .02
        b[o:o + V.nbytes] = V.astype(np.float32).tobytes()
if "--seco" not in sys.argv: open(f, "wb").write(b)
