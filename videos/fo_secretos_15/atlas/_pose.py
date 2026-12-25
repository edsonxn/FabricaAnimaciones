# -*- coding: utf-8 -*-
"""_pose.py <modelo> <sal> clip:t:yaw:incl[:y:alto[:x]] …  → previews/_camara/<sal>.jpg   el actor POSADO y texturizado por CPU (sin GPU ni turno)"""
import json, os, struct, sys, io, math, numpy as np, cv2
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(A, "..", "..", "_kit_atlas3d", "modelos_fo")
CT = {5120: "i1", 5121: "u1", 5122: "<i2", 5123: "<u2", 5125: "<u4", 5126: "<f4"}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
class M:
    def __init__(s, n):
        b = open(n if n.endswith(".glb") else os.path.join(K, n + ".glb"), "rb").read(); l = struct.unpack("<I", b[12:16])[0]; s.J = json.loads(b[20:20 + l]); s.B = b[28 + l:]; s.im = {}
    def acc(s, i):
        a = s.J["accessors"][i]; v = s.J["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); c = NC[a["type"]]; t = np.dtype(CT[a["componentType"]]); st = v.get("byteStride") or c * t.itemsize
        r = np.ndarray((a["count"], c), t, s.B, o, (st, t.itemsize)).copy()
        return r / np.iinfo(t).max if a.get("normalized") else r
    def clips(s): return [a["name"] for a in s.J.get("animations", [])]
    def mundo(s, clip=None, t=0):
        P = [dict(translation=np.array(d.get("translation", [0, 0, 0]), float), rotation=np.array(d.get("rotation", [0, 0, 0, 1]), float), scale=np.array(d.get("scale", [1, 1, 1]), float), matrix=d.get("matrix")) for d in s.J["nodes"]]
        for a in s.J.get("animations", []):
            if a["name"] != clip: continue
            for ch in a["channels"]:
                p = ch["target"]["path"]; sm = a["samplers"][ch["sampler"]]; tt = s.acc(sm["input"])[:, 0]; o = s.acc(sm["output"]).astype(float); k = int(np.argmin(abs(tt - t)))
                P[ch["target"]["node"]][p] = o[k]
        z = getattr(s, "mez", None)                       # (clip, t, peso): el fundido entre clips del motor, solo para ver
        if z:
            s.mez = None; s._P = None; s.mundo(z[0], z[1]); Q = s._P
            for p, q in zip(P, Q):
                for k_ in ("translation", "scale"): p[k_] = p[k_] * (1 - z[2]) + q[k_] * z[2]
                a_, b_ = p["rotation"], q["rotation"]; b_ = -b_ if a_ @ b_ < 0 else b_; h = math.acos(min(1, a_ @ b_ / np.linalg.norm(a_) / np.linalg.norm(b_)))
                p["rotation"] = a_ if h < 1e-4 else (a_ * math.sin((1 - z[2]) * h) + b_ * math.sin(z[2] * h)) / math.sin(h)
        s._P = P
        def loc(p):
            if p["matrix"]: return np.array(p["matrix"], float).reshape(4, 4).T
            x, y, z, w = p["rotation"] / np.linalg.norm(p["rotation"]); R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
            m = np.eye(4); m[:3, :3] = R * p["scale"]; m[:3, 3] = p["translation"]; return m
        G = {}
        def rec(i, m):
            G[i] = m @ loc(P[i]); [rec(k, G[i]) for k in s.J["nodes"][i].get("children", [])]
        for r in s.J["scenes"][0]["nodes"]: rec(r, np.eye(4))
        return G
    def imagen(s, mat):
        if mat in s.im: return s.im[mat]
        m = s.J["materials"][mat]; pb = m.get("pbrMetallicRoughness", {}); tx = pb.get("baseColorTexture")
        if tx:
            im = s.J["images"][s.J["textures"][tx["index"]]["source"]]; v = s.J["bufferViews"][im["bufferView"]]; a = np.asarray(Image.open(io.BytesIO(s.B[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]])).convert("RGBA")).copy()
        else: a = np.full((2, 2, 4), 255, np.uint8)
        f = pb.get("baseColorFactor"); a = a.astype(np.float32)
        if f and not tx: a[..., :3] *= [q ** .45 for q in f[:3]]
        if m.get("alphaMode", "OPAQUE") == "OPAQUE": a[..., 3] = 255
        s.im[mat] = a; return a
    def malla(s, clip=None, t=0, solo=None):
        G = s.mundo(clip, t); out = []
        for i, d in enumerate(s.J["nodes"]):
            if "mesh" not in d or i not in G or (solo and not solo(d.get("name", ""))): continue
            for q in s.J["meshes"][d["mesh"]]["primitives"]:
                at = q["attributes"]; p = s.acc(at["POSITION"]); v = np.c_[p, np.ones(len(p))]
                if "skin" in d:
                    k = s.J["skins"][d["skin"]]; ib = s.acc(k["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1); JM = np.stack([G[j] @ ib[n] for n, j in enumerate(k["joints"])]); w = s.acc(at["WEIGHTS_0"]).astype(float); w /= w.sum(1, keepdims=True); jo = s.acc(at["JOINTS_0"]).astype(int)
                    v = np.einsum("nk,nkij,nj->ni", w, JM[jo], v)
                else: v = v @ G[i].T
                uv = s.acc(at["TEXCOORD_0"]).astype(float) if "TEXCOORD_0" in at else np.zeros((len(p), 2)); T = s.acc(q["indices"]).reshape(-1, 3).astype(int)
                out.append((d.get("name", ""), v[:, :3], uv, T, s.imagen(q["material"]) if "material" in q else np.full((2, 2, 4), 200., np.float32)))
        return out
def vista(ms, yaw=0, incl=10, yc=62, alto=140, xc=0, W=640, H=640, raster=None):
    """ortográfica casi: yaw 0 = mira desde +Z"""
    from _cpu import raster as RA
    P, U, T, I, tex, dim, off, n, o = [], [], [], [], [], [], [], 0, 0
    a, e = math.radians(yaw), math.radians(incl); d = alto * 6; fx = H * 6
    f = np.array([math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e)]); r = np.array([math.cos(a), 0, -math.sin(a)]); u = np.cross(f, r); C = np.array([0, yc, 0]) + r * xc + f * d
    for k, (_, v, uv, t, im) in enumerate(ms):
        q = v - C; P.append(np.c_[q @ r, q @ u, -(q @ f)]); U.append(uv); T.append(t + n); I.append(np.full(len(t), k)); n += len(v); tex.append(im.reshape(-1)); dim.append((im.shape[1], im.shape[0])); off.append(o); o += im.size
    P, U, T, I = np.vstack(P), np.vstack(U), np.vstack(T), np.concatenate(I); nn = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9
    sh = .55 + .45 * abs(nn @ np.array([.3, .5, .8])); img = np.full((H, W, 3), 90, np.float32); zb = np.full((H, W), 1e9, np.float32)
    RA(P, U, T, np.array(dim, np.int64), I.astype(np.int64), np.array(off, np.int64), np.concatenate(tex).astype(np.float32), sh, zb, img, float(fx), W, H, False)
    return cv2.cvtColor(np.clip(img, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR)
if __name__ == "__main__":
    m = M(sys.argv[1]); print(m.clips()); L = []
    for s in sys.argv[3:]:
        c = s.split(":"); L.append(vista(m.malla(c[0], float(c[1])), float(c[2]), float(c[3]), *(float(x) for x in c[4:]))); cv2.putText(L[-1], s, (6, 20), 0, .6, (0, 255, 255), 1)
    n = min(3, len(L)); L += [np.zeros_like(L[0])] * (-len(L) % n); cv2.imwrite(os.path.join(A, "..", "previews", "_camara", sys.argv[2] + ".jpg"), np.vstack([np.hstack(L[i:i + n]) for i in range(0, len(L), n)]), [1, 88])
