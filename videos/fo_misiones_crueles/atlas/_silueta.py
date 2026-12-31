# -*- coding: utf-8 -*-
"""silueta REAL de un actor en un clip y un segundo → texturas/sombra_<n>.png: negro con alfa, difuminada hacia la cabeza.  python _silueta.py <n> <clip> <s> [x|z]"""
import json, os, struct, sys, numpy as np, cv2
NA, CLIP, SEG = sys.argv[1], sys.argv[2], float(sys.argv[3])
A = os.path.dirname(os.path.abspath(__file__))
b = open(os.path.join(A, "..", "..", "_kit_atlas3d", "modelos_fo", f"vivo_{NA}.glb"), "rb").read(); n = struct.unpack("<I", b[12:16])[0]; J = json.loads(b[20:20 + n]); B = b[28 + n:]
CT = {5120: "i1", 5121: "u1", 5122: "<i2", 5123: "<u2", 5125: "<u4", 5126: "<f4"}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
def acc(i):
    a = J["accessors"][i]; v = J["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); c = NC[a["type"]]; t = np.dtype(CT[a["componentType"]]); st = v.get("byteStride") or c * t.itemsize
    r = np.stack([np.frombuffer(B, t, c, o + k * st) for k in range(a["count"])]) if st != c * t.itemsize else np.frombuffer(B, t, c * a["count"], o).reshape(-1, c)
    return r / np.iinfo(t).max if a.get("normalized") else r
P = {i: dict(translation=np.array(d.get("translation", [0, 0, 0]), float), rotation=np.array(d.get("rotation", [0, 0, 0, 1]), float), scale=np.array(d.get("scale", [1, 1, 1]), float), matrix=d.get("matrix")) for i, d in enumerate(J["nodes"])}
an = next(a for a in J["animations"] if a["name"] == CLIP)
for ch in an["channels"]:
    if ch["target"]["path"] in ("translation", "rotation", "scale"): P[ch["target"]["node"]][ch["target"]["path"]] = (lambda S_: acc(S_["output"])[min(int(np.searchsorted(acc(S_["input"]).ravel(), SEG)), J["accessors"][S_["output"]]["count"] - 1)])(an["samplers"][ch["sampler"]]).astype(float)
def loc(p):
    if p["matrix"]: return np.array(p["matrix"], float).reshape(4, 4).T
    x, y, z, w = p["rotation"] / np.linalg.norm(p["rotation"]); R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    M = np.eye(4); M[:3, :3] = R * p["scale"]; M[:3, 3] = p["translation"]; return M
G = {}
def rec(i, M):
    G[i] = M @ loc(P[i]); [rec(k, G[i]) for k in J["nodes"][i].get("children", [])]
for r in J["scenes"][0]["nodes"]: rec(r, np.eye(4))
V, T, m0 = [], [], 0
for i, d in enumerate(J["nodes"]):
    if "mesh" not in d: continue
    for q in J["meshes"][d["mesh"]]["primitives"]:
        at = q["attributes"]; v = np.c_[acc(at["POSITION"]), np.ones(J["accessors"][at["POSITION"]]["count"])]
        if "skin" in d:
            s = J["skins"][d["skin"]]; ib = acc(s["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1); JM = np.stack([G[j] @ ib[k] for k, j in enumerate(s["joints"])]); w = acc(at["WEIGHTS_0"]); w = w / w.sum(1, keepdims=True); jo = acc(at["JOINTS_0"]).astype(int)
            v = np.einsum("nk,nkij,nj->ni", w, JM[jo], v)
        else: v = v @ G[i].T
        V.append(v[:, :3]); T.append(acc(q["indices"]).reshape(-1, 3).astype(int) + m0); m0 += len(v)
V, T = np.vstack(V), np.vstack(T); lo, hi = V.min(0), V.max(0); print("caja", lo.round(1), hi.round(1))
eje = {"x": 0, "z": 2}.get(sys.argv[4] if len(sys.argv) > 4 else "", 0 if hi[0] - lo[0] >= hi[2] - lo[2] else 2); H = 1024; k = (H - 60) / (hi[1] - lo[1]); W = 640; cx = (lo[eje] + hi[eje]) / 2
im = np.zeros((H, W), np.uint8); xy = np.c_[(V[:, eje] - cx) * k + W / 2, H - 10 - (V[:, 1] - lo[1]) * k]
for t in T: cv2.fillConvexPoly(im, np.int32(xy[t] * 16), 255, cv2.LINE_AA, 4)
im = cv2.morphologyEx(im, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); f = im.astype(float); s1, s2 = cv2.GaussianBlur(f, (0, 0), 3), cv2.GaussianBlur(f, (0, 0), 9); g = np.linspace(1, 0, H)[:, None]; f = s2 * g + s1 * (1 - g)
o = np.zeros((H, W, 4), np.uint8); o[..., 3] = np.clip(f, 0, 255); cv2.imwrite(os.path.join(A, "texturas", f"sombra_{NA}.png"), o)
cv2.imwrite(os.path.join(A, "..", "previews", "_camara", f"silueta_{NA}.png"), 255 - f.astype(np.uint8)); print("ancho/alto útil", (hi[eje] - lo[eje]) / (hi[1] - lo[1]), "eje", eje)
