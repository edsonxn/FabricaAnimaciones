# -*- coding: utf-8 -*-
"""Siluetas de un modelo animado en varias poses y ángulos (sin GPU), para elegir la sombra: python siluetas.py <glb> <salida.jpg>; imprime nodos de párpado con --nodos"""
import json, struct, sys, numpy as np
from PIL import Image, ImageDraw
b = open(sys.argv[1], "rb").read(); n = struct.unpack("<I", b[12:16])[0]; J = json.loads(b[20:20 + n]); B = b[28 + n:]
CT = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32, 5120: np.int8, 5122: np.int16}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
def acc(i):
    a = J["accessors"][i]; v = J["bufferViews"][a["bufferView"]]; k = NC[a["type"]]; d = np.dtype(CT[a["componentType"]]); o = v.get("byteOffset", 0) + a.get("byteOffset", 0); st = v.get("byteStride", 0) or d.itemsize * k
    return np.ndarray((a["count"], k), d, B, o, (st, d.itemsize)).astype(np.float64)
N = J["nodes"]
if "--nodos" in sys.argv: print([x.get("name") for x in N if "lid" in x.get("name", "").lower() or "eye" in x.get("name", "").lower()]); print([a["name"] for a in J["animations"]]); sys.exit()
def mat(t, q, s):
    x, y, z, w = q; R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]); M = np.eye(4); M[:3, :3] = R * np.array(s); M[:3, 3] = t; return M
padre = {c: i for i, x in enumerate(N) for c in x.get("children", [])}
def pose(an, t):
    L = {i: [x.get("translation", [0, 0, 0]), x.get("rotation", [0, 0, 0, 1]), x.get("scale", [1, 1, 1])] for i, x in enumerate(N)}
    for c in an["channels"]:
        s = an["samplers"][c["sampler"]]; T, V = acc(s["input"])[:, 0], acc(s["output"]); k = {"translation": 0, "rotation": 1, "scale": 2}.get(c["target"]["path"])
        if k is None: continue
        i = int(np.clip(np.searchsorted(T, t) - 1, 0, len(T) - 1)); j = min(i + 1, len(T) - 1); f = 0 if T[j] <= T[i] else np.clip((t - T[i]) / (T[j] - T[i]), 0, 1); a, d = V[i], V[j]
        if k == 1 and a @ d < 0: d = -d
        v = a * (1 - f) + d * f; L[c["target"]["node"]][k] = v / np.linalg.norm(v) if k == 1 else v
    G = {}
    def g(i):
        if i not in G: M = np.array(N[i]["matrix"]).reshape(4, 4).T if "matrix" in N[i] else mat(*L[i]); G[i] = g(padre[i]) @ M if i in padre else M
        return G[i]
    out = []
    for i, x in enumerate(N):
        if "mesh" not in x: continue
        for p in J["meshes"][x["mesh"]]["primitives"]:
            A = p["attributes"]; P = np.c_[acc(A["POSITION"]), np.ones(J["accessors"][A["POSITION"]]["count"])]; I = acc(p["indices"])[:, 0].astype(int).reshape(-1, 3)
            if "skin" in x:
                sk = J["skins"][x["skin"]]; ib = acc(sk["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1); JM = np.array([g(j) for j in sk["joints"]]) @ ib; ji, w = acc(A["JOINTS_0"]).astype(int), acc(A["WEIGHTS_0"]); w = w / np.maximum(w.sum(1, keepdims=True), 1e-9); Q = np.einsum("nk,nkij,nj->ni", w, JM[ji], P)
            else: Q = P @ g(i).T
            out.append(Q[:, :3][I])
    return np.concatenate(out)
if "--parpados" in sys.argv:
    for nm in ("Stand", "EmoteTalk ", "Walk"):
        an = next(a for a in J["animations"] if a["name"].startswith(nm))
        for c in an["channels"]:
            x = N[c["target"]["node"]]
            if "Lid" in x.get("name", "") and c["target"]["path"] != "scale":
                p = c["target"]["path"]; o = acc(an["samplers"][c["sampler"]]["output"]); r = np.array(x.get(p, [0, 0, 0, 1] if p == "rotation" else [0, 0, 0])); m = 2 * np.degrees(np.arccos(np.clip(np.abs(o @ r), 0, 1))) if p == "rotation" else np.linalg.norm(o - r, axis=1) * 1000; print(nm, x["name"], p, "min %.1f med %.1f max %.1f n %d" % (m.min(), np.median(m), m.max(), len(m)))
    sys.exit()
if "--rugido" in sys.argv: poses, ang, W, H = [("BattleRoar", f / 10) for f in range(1, 9)], [0, 20, 160, 180, 200], 300, 210
else: poses, ang, W, H = [("FlyStand", .1), ("FlyStand", .45), ("FlyStand", .8), ("ToFly", .7), ("BattleRoar", .5), ("EmoteRoar", .5), ("Stand", 0)], [0, 25, 50, 90, 130, 180], 300, 210
hoja = Image.new("L", (W * len(ang), H * len(poses)), 230); d = ImageDraw.Draw(hoja)
for r, (nm, f) in enumerate(poses):
    an = next((a for a in J["animations"] if a["name"].startswith(nm)), None)
    if not an: continue
    dur = max(acc(s["input"]).max() for s in an["samplers"]); T = pose(an, f * dur)
    for c, g in enumerate(ang):
        a = np.radians(g); u = T[..., 0] * np.cos(a) + T[..., 2] * np.sin(a); v = -T[..., 1]; e = min((W - 20) / np.ptp(u), (H - 20) / np.ptp(v)); X = np.stack([(u - (u.max() + u.min()) / 2) * e + W * (c + .5), (v - (v.max() + v.min()) / 2) * e + H * (r + .5)], -1)
        for tr in X: d.polygon([tuple(q) for q in tr], fill=20)
        d.text((W * c + 4, H * r + 3), f"{nm} {f} giro {g} dur {dur:.1f}", fill=90)
hoja.save(sys.argv[2], quality=88)
