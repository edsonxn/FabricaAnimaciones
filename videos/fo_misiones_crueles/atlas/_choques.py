# -*- coding: utf-8 -*-
"""§R87-6 nadie pisa ni atraviesa: recorre cada personaje (cada .1 s) contra la geometría del sitio donde está. python -X utf8 _choques.py T1 [T2 …]"""
import json, sys, os, re, math, numpy as np, trimesh
import tomas as K
MF = "../../_kit_atlas3d/modelos_fo/"; CEL = 8.; _C = {}


def puntos(gltf, oc):
    k = (gltf, oc)
    if k not in _C:
        s = trimesh.load(MF + gltf, force="scene"); P = []; N = []
        for nd in s.graph.nodes_geometry:
            M, g = s.graph[nd]; m = s.geometry[g]
            if oc and re.search(oc, nd, re.I): continue
            v = trimesh.transform_points(m.vertices, M); t = v[m.faces]; ar = np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1) / 2
            c = np.minimum(np.ceil(ar / 25).astype(int), 4000); i = np.repeat(np.arange(len(t)), c); r = np.random.default_rng(1).random((len(i), 2)); f = r.sum(1) > 1; r[f] = 1 - r[f]
            q = t[i, 0] + (t[i, 1] - t[i, 0]) * r[:, :1] + (t[i, 2] - t[i, 0]) * r[:, 1:]; P.append(q); N += [nd] * len(q)
        P = np.vstack(P or [np.zeros((0, 3))]); D = {}
        for j, (a, b) in enumerate(np.floor(P[:, [0, 2]] / CEL).astype(int)): D.setdefault((a, b), []).append(j)
        _C[k] = (P, N, D)
    return _C[k]


def cl(k, t):
    if t <= k[0][0]: return k[0][1:]
    for a, b in zip(k, k[1:]):
        if t <= b[0]: f = (t - a[0]) / max(1e-6, b[0] - a[0]); return [x + (y - x) * f for x, y in zip(a[1:], b[1:])]
    return k[-1][1:]


if __name__ != "__main__": sys.argv = ["x"]
L = json.load(open(os.environ.get("FAB_TOMAS", "tomas") + "/_lista.json"))
for T in sys.argv[1:]:
    d = json.load(open(os.environ.get("FAB_TOMAS", "tomas") + f"/{T}.json")); S = [c for c in d["capas"] if c["tipo"] == "modelo" and "/sec_" in c["gltf"] and c.get("escala", 0) >= .0025 and "strip" not in c["gltf"]]
    for i, c in enumerate(d["capas"]):
        if c["tipo"] != "modelo" or "vivo_" not in c["gltf"] or c.get("yAbs") is not None: continue
        mal = {}
        for t in np.arange(c["t0"], c["t1"], .1):
            q = cl(c["camina"], t) if c.get("camina") else [c["u"], c["v"]]
            for s in S:
                if not s["t0"] <= t <= s["t1"] or math.hypot(q[0] - s["u"], q[1] - s["v"]) * 100 > 20: continue
                e = s["escala"]; x, z = (q[0] - s["u"]) * 100 / e, (q[1] - s["v"]) * 100 / e; P, N, D = puntos(s["gltf"].split("/")[-1], s.get("oculta")); J = []
                for a in range(int((x - 20) // CEL), int((x + 20) // CEL) + 1):
                    for b in range(int((z - 20) // CEL), int((z + 20) // CEL) + 1): J += D.get((a, b), [])
                if not J: continue
                J = np.array(J); r = np.hypot(P[J, 0] - x, P[J, 2] - z) < 17; J = J[r]
                if not len(J): continue
                llano = "llano" in s["gltf"] or not any(o["tipo"] == "diorama" and o["relieve"][0][0] < t < o["relieve"][-1][0] for o in d["capas"])
                if llano: g = s.get("nivel", 0)
                else:
                    n_ = s["gltf"].split("sec_")[1].split(".")[0].replace("_abierto", ""); DD = K.DIO(n_); g = (K.suelo(DD, q[:2]) - DD["zocalo"]) / (e) + DD["hmin"] - json.load(open(MF + f"sec_{n_}.json"))["centro"][2]
                h = P[J, 1] - g; J = J[(h > 9) & (h < 105)]
                for n in {N[j] for j in J}: mal.setdefault(n, []).append(round(float(t), 1))
        for n, ts in mal.items(): print(T, "capa", i, c["gltf"].split("vivo_")[1][:-4], "×", n[:44], f"{ts[0]}–{ts[-1]} s", len(ts))
