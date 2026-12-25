# -*- coding: utf-8 -*-
"""Plano sin GPU de un modelo (frente, costado y planta, en unidades del .glb):  python -X utf8 plano.py ruta.glb …  → previews/_plano.jpg"""
import json, os, struct, sys
import numpy as np
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); WX = "C:/FabricaPesados/wowexport/"
def nube(f):
    b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]; O = []
    def lee(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; t = {5126: "<f4", 5123: "<u2", 5125: "<u4", 5121: "u1"}[a["componentType"]]; c = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[a["type"]]; s = v.get("byteStride") or 0; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); w = np.dtype(t).itemsize * c
        if s and s != w: return np.stack([np.frombuffer(B, t, c, o + k * s) for k in range(a["count"])])
        return np.frombuffer(B, t, a["count"] * c, o).reshape(-1, c)
    for m in j["meshes"]:
        for p in m["primitives"]:
            P, I = lee(p["attributes"]["POSITION"]).astype(float), lee(p["indices"]).reshape(-1, 3).astype(int); T = P[I]; ar = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1); q = np.random.default_rng(1); k = q.choice(len(T), 14000, p=ar / ar.sum()); w = q.dirichlet((1, 1, 1), 14000); O.append((T[k] * w[:, :, None]).sum(1))
    return np.concatenate(O)
fs = sys.argv[1:]; im = Image.new("RGB", (1200, 330 * len(fs)), "white"); d = ImageDraw.Draw(im)
for r, f in enumerate(fs):
    P = nube(f if ":" in f else WX + f); lo, hi = P.min(0), P.max(0); e = 300 / (hi - lo).max()
    for c, (a, b, s, n) in enumerate([(0, 1, -1, "x→ y↑"), (2, 1, -1, "z→ y↑"), (0, 2, 1, "x→ z↓")]):
        X = (P[:, a] - lo[a]) * e + 20 + c * 400; Y = (P[:, b] - lo[b]) * e if s > 0 else (hi[b] - P[:, b]) * e; o = np.argsort(P[:, 3 - a - b]); g = ((P[:, 3 - a - b] - lo[3 - a - b]) / (np.ptp(P[:, 3 - a - b]) + 1e-9) * 190).astype(int); xy = np.stack([X, Y + 24 + r * 330], 1).astype(int); px = im.load()
        for i in o:
            x, y = xy[i]
            if 0 <= x < 1200 and 0 <= y < im.height: px[int(x), int(y)] = (int(190 - g[i]),) * 3
        for v in range(int(np.ceil(lo[b])), int(hi[b]) + 1): yy = ((v - lo[b]) * e if s > 0 else (hi[b] - v) * e) + 24 + r * 330; d.line([(8 + c * 400, yy), (16 + c * 400, yy)], fill="red"); d.text((0 + c * 400, yy - 12), str(v), fill="red")
        d.text((40 + c * 400, 4 + r * 330), f"{os.path.basename(f)}  {n}  x[{lo[0]:.2f},{hi[0]:.2f}] y[{lo[1]:.2f},{hi[1]:.2f}] z[{lo[2]:.2f},{hi[2]:.2f}]" if c == 0 else n, fill="blue")
im.save(A + "/previews/_plano.jpg")
