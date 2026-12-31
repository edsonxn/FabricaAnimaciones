# -*- coding: utf-8 -*-
"""Gira -80° el escobillón gigante de la cubierta en obra.glb (29-dic, Ajolote: en obra +7.3 la punta quedaba a un palmo del hombro de Edwin y parecía atravesarlo). Solo mueve sus vértices, en el mismo archivo. Si se rehornea obra.glb ya sale girado (sets2.py). No correr dos veces: se niega si la punta ya no está en su lugar viejo."""
import json, os, struct, sys, numpy as np
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "set", "obra.glb"); b = bytearray(open(F, "rb").read()); n = struct.unpack_from("<I", b, 12)[0]; j = json.loads(b[20:20 + n]); o = 28 + n; C = np.array([16.6, 29.2]); GI = -80
def ver(i, k):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; t = {5126: np.float32, 5125: np.uint32, 5123: np.uint16}[a["componentType"]]; assert v.get("byteStride", 0) in (0, k * t().itemsize)
    return np.frombuffer(b, t, a["count"] * k, o + v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)
g = np.radians(GI); c, s = np.cos(g), np.sin(g)
def gira(P, centro): x, z = P[:, 0] - centro[0], P[:, 2] - centro[1]; P[:, 0] = x * c + z * s + centro[0]; P[:, 2] = -x * s + z * c + centro[1]
tot = 0
for nom in ("relleno_5", "relleno_6"):
    nd = next(x for x in j["nodes"] if x.get("name") == nom and "mesh" in x); assert not {"matrix", "translation", "rotation", "scale"} & set(nd)
    q = j["meshes"][nd["mesh"]]["primitives"][0]; P = ver(q["attributes"]["POSITION"], 3); N = ver(q["attributes"]["NORMAL"], 3); I = ver(q["indices"], 1).reshape(-1, 3).astype(int); T = P[I]
    k = ((T[:, :, 0] > 13.7) & (T[:, :, 0] < 17.72) & (T[:, :, 2] > 28.15) & (T[:, :, 2] < 30.5) & (T[:, :, 1] > 2.9) & (T[:, :, 1] < 6.1)).all(1); u = np.unique(I[k]); otros = np.intersect1d(u, np.unique(I[~k])); print(nom, "triángulos", int(k.sum()), "vértices", len(u), "compartidos", len(otros)); assert not len(otros)
    if nom == "relleno_5": assert k.sum() == 238, "ya está girado o cambió el set"
    P[u] = (lambda A: (gira(A, C), A)[1])(P[u].copy()); N[u] = (lambda A: (gira(A, (0, 0)), A)[1])(N[u].copy()); print("  ahora", P[u].min(0).round(2), P[u].max(0).round(2))
if "ver" not in sys.argv: open(F + ".n", "wb").write(b); os.replace(F + ".n", F); print("listo")
