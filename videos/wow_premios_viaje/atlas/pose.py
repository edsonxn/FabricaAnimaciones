# -*- coding: utf-8 -*-
"""Caja real de un modelo EN CADA ANIMACIÓN (CPU):  python pose.py modelo.glb "SwimIdle (" "Drown (" …  → alto en reposo y, por animación, y/x/z mínimos y máximos como fracción de ese alto (0 = la base que apoya el motor)"""
import json, struct, sys
import numpy as np
b = open(sys.argv[1], "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); bn = b[28 + n:]
def lee(i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; k = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}[a["type"]]; t = {5126: np.float32, 5122: np.int16, 5123: np.uint16, 5121: np.uint8, 5125: np.uint32}[a["componentType"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); s = v.get("byteStride", 0); w = np.dtype(t).itemsize * k
    x = np.lib.stride_tricks.as_strided(np.frombuffer(bn, np.uint8, offset=o)[:], (a["count"], w), (s or w, 1)).copy().view(t).astype(float)
    return x / {np.int16: 32767, np.uint8: 255}[t] if a.get("normalized") and t in (np.int16, np.uint8) else x
padre = {h: i for i, x in enumerate(j["nodes"]) for h in x.get("children", [])}
def M(T, q, S):
    x, y, z, w = np.array(q) / np.linalg.norm(q); R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]); m = np.eye(4); m[:3, :3] = R * np.array(S); m[:3, 3] = T; return m
def mundos(pose):
    L = {}
    def g(i):
        if i not in L:
            x = j["nodes"][i]; p = pose.get(i, {}); l = M(p.get("translation", x.get("translation", [0, 0, 0])), p.get("rotation", x.get("rotation", [0, 0, 0, 1])), p.get("scale", x.get("scale", [1, 1, 1]))); L[i] = g(padre[i]) @ l if i in padre else l
        return L[i]
    for i in range(len(j["nodes"])): g(i)
    return L
def caja(pose):
    L = mundos(pose); lo, hi = np.full(3, 9e9), np.full(3, -9e9)
    for i, x in enumerate(j["nodes"]):
        if "mesh" not in x: continue
        for p in j["meshes"][x["mesh"]]["primitives"]:
            a = p["attributes"]; V = np.c_[lee(a["POSITION"]), np.ones(j["accessors"][a["POSITION"]]["count"])]
            if "skin" in x and "JOINTS_0" in a:
                s = j["skins"][x["skin"]]; IB = lee(s["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1); B = np.stack([L[k] @ IB[q] for q, k in enumerate(s["joints"])]); J = lee(a["JOINTS_0"]).astype(int); W = lee(a["WEIGHTS_0"]); P = np.einsum("nk,nkab,nb->na", W, B[J], V)[:, :3]
            else: P = (V @ L[i].T)[:, :3]
            lo, hi = np.minimum(lo, P.min(0)), np.maximum(hi, P.max(0))
    return lo, hi
lo0, hi0 = caja({}); H = hi0[1] - lo0[1]; print("reposo: alto", H.round(3), "base", lo0[1].round(3))
for q in sys.argv[2:]:
    an = next((x for x in j["animations"] if x["name"].startswith(q)), None)
    if not an: print(q, "no está"); continue
    C = [(c["target"]["node"], c["target"]["path"], lee(an["samplers"][c["sampler"]]["input"])[:, 0], lee(an["samplers"][c["sampler"]]["output"])) for c in an["channels"] if "node" in c["target"]]; dur = max(t[-1] for _, _, t, _ in C)
    for f in (0, .33, .66, .98):
        pose = {}
        for nd, pa, t, v in C: pose.setdefault(nd, {})[pa] = v[np.abs(t - dur * f).argmin()]
        lo, hi = caja(pose); print(f"{q:14s} {dur * f:5.2f} s  y {((lo[1] - lo0[1]) / H):+.2f} a {((hi[1] - lo0[1]) / H):+.2f} · x {lo[0] / H:+.2f} a {hi[0] / H:+.2f} · z {lo[2] / H:+.2f} a {hi[2] / H:+.2f}")
