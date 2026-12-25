# -*- coding: utf-8 -*-
"""Vista rápida SIN GPU de modelos .glb (muestreo de triángulos con su textura y su alfa):  python mira_glb.py salida.jpg modelo.glb …   3 vistas por modelo: frente (+X), lado, 3/4 alta. No mueve esqueletos."""
import io, json, struct, sys, numpy as np
from PIL import Image, ImageDraw
def lee(p):
    b = open(p, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); bn = b[28 + n:]
    TY = {5121: "u1", 5123: "<u2", 5125: "<u4", 5126: "<f4"}; NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}
    def acc(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; c = NC[a["type"]]; t = np.dtype(TY[a["componentType"]]); o = v.get("byteOffset", 0) + a.get("byteOffset", 0); st = v.get("byteStride", t.itemsize * c)
        r = np.frombuffer(bn, "u1", (a["count"] - 1) * st + t.itemsize * c, o); return np.stack([r[k * st:k * st + t.itemsize * c] for k in range(a["count"])]).copy().view(t).reshape(-1, c)
    mats = {}
    def img(m):
        if m in mats: return mats[m]
        mt = j["materials"][m]; t = mt.get("pbrMetallicRoughness", {}).get("baseColorTexture"); q = np.full((2, 2, 4), 200, "u1")
        if t:
            tx = j["textures"][t["index"]]; im = j["images"][tx.get("source", tx.get("extensions", {}).get("EXT_texture_webp", {}).get("source"))]
            if "bufferView" in im: v = j["bufferViews"][im["bufferView"]]; x = v.get("byteOffset", 0); q = np.asarray(Image.open(io.BytesIO(bn[x:x + v["byteLength"]])).convert("RGBA"))
        mats[m] = (q, mt.get("alphaMode")); return mats[m]
    R = []
    def nodo(i, M):
        nd = j["nodes"][i]; L = np.eye(4)
        if "matrix" in nd: L = np.array(nd["matrix"]).reshape(4, 4).T
        else:
            x, y, z, w = nd.get("rotation", [0, 0, 0, 1]); s = nd.get("scale", [1, 1, 1]); L[:3, :3] = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]) * s; L[:3, 3] = nd.get("translation", [0, 0, 0])
        M = M @ (L if "skin" not in nd else np.eye(4))
        if "mesh" in nd:
            for pr in j["meshes"][nd["mesh"]]["primitives"]:
                P = acc(pr["attributes"]["POSITION"]).astype(float); P = (np.c_[P, np.ones(len(P))] @ M.T)[:, :3]; I = acc(pr["indices"]).reshape(-1, 3) if "indices" in pr else np.arange(len(P)).reshape(-1, 3); U = acc(pr["attributes"]["TEXCOORD_0"]) if "TEXCOORD_0" in pr["attributes"] else np.zeros((len(P), 2)); R.append((P, I, U, *(img(pr["material"]) if "material" in pr else (np.full((2, 2, 4), 200, "u1"), None))))
        for h in nd.get("children", []): nodo(h, M)
    for i in j["scenes"][j.get("scene", 0)]["nodes"]: nodo(i, np.eye(4))
    return R
def vista(R, az, el, S=360):
    V = np.concatenate([r[0][np.unique(r[1])] for r in R]); c = (V.min(0) + V.max(0)) / 2; e = np.abs(V - c).max() * 1.45; a, b = np.radians([az, el])
    fw = np.array([np.cos(a) * np.cos(b), np.sin(b), np.sin(a) * np.cos(b)]); rt = np.cross([0, 1, 0], fw); rt /= np.linalg.norm(rt); up = np.cross(fw, rt)
    Z = np.full((S, S), -1e9); C = np.full((S, S, 3), 150, float); rng = np.random.default_rng(1)
    for P, I, U, q, am in R:
        T = P[I] - c; t = U[I]; n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); ar = np.linalg.norm(n, axis=1); k = np.minimum(np.ceil(ar * (S / 2 / e) ** 2 * 3).astype(int) + 2, 60000); ix = np.repeat(np.arange(len(I)), k); w = rng.random((len(ix), 2)); m = w.sum(1) > 1; w[m] = 1 - w[m]
        X = T[ix, 0] + (T[ix, 1] - T[ix, 0]) * w[:, :1] + (T[ix, 2] - T[ix, 0]) * w[:, 1:]; uv = t[ix, 0] + (t[ix, 1] - t[ix, 0]) * w[:, :1] + (t[ix, 2] - t[ix, 0]) * w[:, 1:]
        h, wd = q.shape[:2]; col = q[(np.floor((uv[:, 1] % 1) * h)).astype(int) % h, (np.floor((uv[:, 0] % 1) * wd)).astype(int) % wd]; ok = col[:, 3] > 115 if am in ("MASK", "BLEND") else np.ones(len(col), bool)
        lz = np.abs(n[ix] @ (fw * .6 + np.array([.2, .7, .3]))) / (ar[ix] + 1e-9); x = (S / 2 + X @ rt * S / 2 / e).astype(int); y = (S / 2 - X @ up * S / 2 / e).astype(int); d = X @ fw; ok &= (x >= 0) & (x < S) & (y >= 0) & (y < S); o = np.argsort(d[ok]); x, y, d = x[ok][o], y[ok][o], d[ok][o]; cc = (col[ok][o][:, :3] * (.45 + .65 * np.minimum(lz[ok][o], 1))[:, None]).clip(0, 255)
        ZZ = np.full((S, S), -1e9); CC = np.zeros((S, S, 3)); ZZ[y, x] = d; CC[y, x] = cc; g = ZZ > Z; Z[g] = ZZ[g]; C[g] = CC[g]
    return Image.fromarray(C.astype("u1"))
if __name__ == "__main__":
    F = sys.argv[2:]; H = Image.new("RGB", (1080, 384 * len(F)))
    for i, p in enumerate(F):
        R = lee(p); [H.paste(vista(R, *v), (360 * k, 384 * i + 24)) for k, v in enumerate([(0, 5), (90, 5), (35, 35)])]; V = np.concatenate([r[0] for r in R]); ImageDraw.Draw(H).text((4, 384 * i + 6), f"{p.split('/')[-1]}  {V.min(0).round(2)} {V.max(0).round(2)}", fill="white")
    H.save(sys.argv[1], quality=88)
