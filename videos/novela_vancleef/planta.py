# -*- coding: utf-8 -*-
"""Planta de un set sin toma: python planta.py set[,set] x0 x1 z0 z1 piso → previews/planta_<set>.jpg (rojo = estorba de rodilla a cabeza, naranja = bajo, gris = piso)"""
import sys, numpy as np
from PIL import Image, ImageDraw

def tris(f):
    import json, struct
    b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]; o = []
    def acc(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; k = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[a["type"]]; d = {5126: "f4", 5125: "u4", 5123: "u2", 5121: "u1"}[a["componentType"]]; s = v.get("byteOffset", 0) + a.get("byteOffset", 0); st = v.get("byteStride")
        if st and st != k * np.dtype(d).itemsize: return np.stack([np.frombuffer(B, d, k, s + st * q) for q in range(a["count"])])
        return np.frombuffer(B, d, a["count"] * k, s).reshape(-1, k)
    def anda(i, M):
        x = j["nodes"][i]; m = np.eye(4)
        if "matrix" in x: m = np.array(x["matrix"]).reshape(4, 4).T
        else:
            q = x.get("rotation", [0, 0, 0, 1]); a, c, d, w = q; R = np.array([[1 - 2 * (c * c + d * d), 2 * (a * c - d * w), 2 * (a * d + c * w)], [2 * (a * c + d * w), 1 - 2 * (a * a + d * d), 2 * (c * d - a * w)], [2 * (a * d - c * w), 2 * (c * d + a * w), 1 - 2 * (a * a + c * c)]]); m[:3, :3] = R * np.array(x.get("scale", [1, 1, 1])); m[:3, 3] = x.get("translation", [0, 0, 0])
        M = M @ m
        if "mesh" in x and "matas" not in x.get("name", ""):
            for p in j["meshes"][x["mesh"]]["primitives"]: P = acc(p["attributes"]["POSITION"]) @ M[:3, :3].T + M[:3, 3]; I = acc(p["indices"]).ravel() if "indices" in p else np.arange(len(P)); o.append(P[I.astype(int)].reshape(-1, 3, 3))
        for h in x.get("children", []): anda(h, M)
    for i in j["scenes"][0]["nodes"]: anda(i, np.eye(4))
    return np.concatenate(o)
if __name__ == "__main__":
    n = sys.argv[1]; x0, x1, z0, z1, y = map(float, sys.argv[2:7]); E = min(1400 / (x1 - x0), 1000 / (z1 - z0)); W, H = int((x1 - x0) * E), int((z1 - z0) * E); im = np.zeros((H, W, 3), np.uint8) + 25; r = np.random.default_rng(1)
    T = np.concatenate([tris(f"set/{g}.glb") for g in n.split(",")]); c = T.mean(1); a = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1) / 2; k = (T[..., 0].min(1) < x1) & (T[..., 0].max(1) > x0) & (T[..., 2].min(1) < z1) & (T[..., 2].max(1) > z0) & (T[..., 1].min(1) < y + 2.2) & (T[..., 1].max(1) > y - .4); T, a = T[k], a[k]
    m = np.minimum(np.ceil(a * 500).astype(int) + 3, 60000); i = np.repeat(np.arange(len(T)), m); u, v = r.random((2, len(i))); s = u + v > 1; u[s], v[s] = 1 - u[s], 1 - v[s]; p = T[i, 0] + (T[i, 1] - T[i, 0]) * u[:, None] + (T[i, 2] - T[i, 0]) * v[:, None]; h = p[:, 1] - y; q, w = ((p[:, 0] - x0) * E).astype(int), ((p[:, 2] - z0) * E).astype(int); ok = (q >= 0) & (q < W) & (w >= 0) & (w < H)
    for lo, hi, col in ((-.3, .12, (85, 85, 85)), (.15, .5, (220, 150, 40)), (.5, 1.8, (210, 60, 50))): z = ok & (h > lo) & (h < hi); im[w[z], q[z]] = col
    im = Image.fromarray(im); d = ImageDraw.Draw(im)
    for v in range(int(np.ceil(x0)), int(x1) + 1): d.line(((v - x0) * E, 0, (v - x0) * E, H), fill="#345"); d.text(((v - x0) * E + 2, 0), str(v), "white")
    for v in range(int(np.ceil(z0)), int(z1) + 1): d.line((0, (v - z0) * E, W, (v - z0) * E), fill="#345"); d.text((0, (v - z0) * E), str(v), "white")
    im.save(f"previews/planta_{n.split(',')[0]}.jpg")
