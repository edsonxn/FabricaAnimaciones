# -*- coding: utf-8 -*-
"""caja de una pieza YA ANIMADA (piel puesta): python mide_malla.py nombre Anim [t] → por pieza, mín y máx"""
import sys, numpy as np, limpia, mide_huesos as m
def mallas(p, anim, t):
    j, bn = m.lee(p); N = j["nodes"]; T = {i: [list(n.get("translation", [0, 0, 0])), list(n.get("rotation", [0, 0, 0, 1])), list(n.get("scale", [1, 1, 1]))] for i, n in enumerate(N)}
    A = next((a for a in j["animations"] if a["name"].split(" (")[0] == anim), None)
    for c in (A["channels"] if A else []):
        s = A["samplers"][c["sampler"]]; ti = m.acc(j, bn, s["input"])[:, 0]; o = m.acc(j, bn, s["output"]); q = min(t, ti[-1]); k = max(0, np.searchsorted(ti, q) - 1); k2 = min(k + 1, len(ti) - 1); f = 0 if k2 == k else np.clip((q - ti[k]) / (ti[k2] - ti[k] + 1e-9), 0, 1)
        i = {"translation": 0, "rotation": 1, "scale": 2}.get(c["target"]["path"])
        if i is None: continue
        b = o[k2] if i != 1 or np.dot(o[k], o[k2]) >= 0 else -o[k2]; v = o[k] * (1 - f) + b * f; T[c["target"]["node"]][i] = list(v / np.linalg.norm(v) if i == 1 else v)
    pa = {h: i for i, n in enumerate(N) for h in n.get("children", [])}; M = {}
    def w(i):
        if i not in M: M[i] = (w(pa[i]) if i in pa else np.eye(4)) @ m.mat(*T[i])
        return M[i]
    for n in N:
        if "mesh" not in n or "skin" not in n: continue
        s = j["skins"][n["skin"]]; ib = m.acc(j, bn, s["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1); B = np.stack([w(q) @ ib[k] for k, q in enumerate(s["joints"])])
        for p_ in j["meshes"][n["mesh"]]["primitives"]:
            at = p_["attributes"]; I = np.unique(m.acc(j, bn, p_["indices"])[:, 0]); V = m.acc(j, bn, at["POSITION"])[I]; J = m.acc(j, bn, at["JOINTS_0"])[I].astype(int); P = m.acc(j, bn, at["WEIGHTS_0"])[I].astype(float); P = P / P.sum(1, keepdims=True)
            H = np.c_[V, np.ones(len(V))]; yield n["name"], np.einsum("vk,vkab,vb->va", P, B[J], H)[:, :3], (j["materials"][p_["material"]] if "materials" in j else {}).get("name")
if __name__ == "__main__":
    for n, v, mt in mallas(limpia.C % sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else .3): print(n[-12:], mt, v.min(0).round(2), v.max(0).round(2))
