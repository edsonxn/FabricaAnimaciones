"""Qué hueso es el párpado en cada modelo: escala que en Stand pasa casi todo el tiempo en 0 y brinca a 1, pegado a la cara."""
import json, struct, sys, glob, os, numpy as np
def abre(p):
    b = open(p, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; return json.loads(b[20:20 + n]), b[28 + n:]
CT = {5126: ("f4", 4), 5123: ("u2", 2), 5121: ("u1", 1), 5125: ("u4", 4), 5122: ("i2", 2)}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
def acc(g, B, i):
    a = g["accessors"][i]; v = g["bufferViews"][a["bufferView"]]; d, s = CT[a["componentType"]]; n = NC[a["type"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); st = v.get("byteStride", s * n)
    return np.ndarray((a["count"], n), "<" + d, B, o, (st, s)).copy()
for p in sys.argv[1:] or sorted(glob.glob("npc/*.glb")):
    g, B = abre(p); N = g["nodes"]; k = os.path.basename(p)[:-4]
    an = [a for a in g.get("animations", []) if a["name"].split()[0].split("_")[0] in ("Stand",) or a["name"] == "Stand"][:1]
    if not an: print(k, "sin Stand", [a["name"] for a in g.get("animations", [])][:6]); continue
    W = {}
    for m in g["meshes"]:
        for pr in m["primitives"]:
            at = pr["attributes"]
            if "JOINTS_0" in at:
                J, w, P = acc(g, B, at["JOINTS_0"]), acc(g, B, at["WEIGHTS_0"]), acc(g, B, at["POSITION"])
                for c in range(4):
                    for j in np.unique(J[:, c][w[:, c] > .4 * w.max()]): W.setdefault(int(j), []).append(P[(J[:, c] == j) & (w[:, c] > .4 * w.max())])
    js = g["skins"][0]["joints"]; out = []
    for ch in an[0]["channels"]:
        if ch["target"]["path"] != "scale": continue
        s = an[0]["samplers"][ch["sampler"]]; v = acc(g, B, s["output"]); t = acc(g, B, s["input"])[:, 0]; n = ch["target"]["node"]
        if v.min() < .2 and n in js:
            q = W.get(js.index(n)); q = np.concatenate(q) if q else None
            out.append((N[n].get("name"), f"mín {v.min():.2f} máx {v.max():.2f} n{len(v)} t{t[0]:.2f}-{t[-1]:.2f} cerrado {np.mean(v[:,0]>.5):.2f}", None if q is None else (len(q), np.round(q.mean(0), 3).tolist())))
    print(k, an[0]["name"]); [print("   ", *o) for o in out]
