# -*- coding: utf-8 -*-
"""altura (en fracción del alto del modelo en reposo) de un hueso en una animación: python mide_huesos.py modelo.glb Anim hueso [t]"""
import json, struct, sys, numpy as np
def lee(p):
    b = open(p, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; return json.loads(b[20:20 + n]), b[28 + n:]
def acc(j, bn, i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; k = {"SCALAR": 1, "VEC3": 3, "VEC4": 4, "MAT4": 16}[a["type"]]; dt = {5126: "<f4", 5123: "<u2", 5125: "<u4", 5121: "u1"}[a["componentType"]]
    return np.frombuffer(bn, dt, a["count"] * k, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)
def mat(t, r, s):
    x, y, z, w = r; M = np.eye(4); M[:3, :3] = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]) * np.array(s); M[:3, 3] = t; return M
def pose(p, anim, t=.3):
    j, bn = lee(p); N = j["nodes"]; T = {i: [list(n.get("translation", [0, 0, 0])), list(n.get("rotation", [0, 0, 0, 1])), list(n.get("scale", [1, 1, 1]))] for i, n in enumerate(N)}
    A = next((a for a in j["animations"] if a["name"].split(" (")[0] == anim), None)
    if A:
        for c in A["channels"]:
            s = A["samplers"][c["sampler"]]; ti = acc(j, bn, s["input"])[:, 0]; o = acc(j, bn, s["output"]); q = min(t, ti[-1]); k = max(0, np.searchsorted(ti, q) - 1); k2 = min(k + 1, len(ti) - 1); f = 0 if k2 == k else np.clip((q - ti[k]) / (ti[k2] - ti[k]), 0, 1); v = o[k] * (1 - f) + o[k2] * f
            i = {"translation": 0, "rotation": 1, "scale": 2}.get(c["target"]["path"]);
            if i is not None: T[c["target"]["node"]][i] = list(v / np.linalg.norm(v) if i == 1 else v)
    pa = {h: i for i, n in enumerate(N) for h in n.get("children", [])}; M = {}
    def w(i):
        if i not in M: M[i] = (w(pa[i]) if i in pa else np.eye(4)) @ mat(*T[i])
        return M[i]
    H = {n.get("name", str(i)): w(i)[:3, 3] for i, n in enumerate(N)}
    lo, hi = np.full(3, 9e9), np.full(3, -9e9)
    for m in j["meshes"]:
        for pr in m["primitives"]: a = j["accessors"][pr["attributes"]["POSITION"]]; lo = np.minimum(lo, a["min"]); hi = np.maximum(hi, a["max"])
    return H, lo, hi
if __name__ == "__main__":
    H, lo, hi = pose(sys.argv[1], sys.argv[2], float(sys.argv[4]) if len(sys.argv) > 4 else .3); print("caja", lo.round(2), hi.round(2))
    for k, v in H.items():
        if sys.argv[3].lower() in k.lower(): print(k, v.round(2))
