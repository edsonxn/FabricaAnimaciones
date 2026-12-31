# -*- coding: utf-8 -*-
"""Ajolote: ¿qué malla se ve en ese punto de la hoja? python -X utf8 ajo_rayo.py <glb,glb…> x,y,z mx,my,mz fov px,py …   (px, py en una celda de 800 x 450)"""
import sys, math, numpy as np
sys.path[:0] = [".", "previews/_ajo"]; import sets1
from ajo_cala import leer
def tri(f):
    j, B = leer(f"set/{f}.glb"); o = []; vis = set(); st = [n for e in j["scenes"] for n in e["nodes"]]
    while st: n = st.pop(); vis.add(n); st += j["nodes"][n].get("children", [])
    v = lambda i, t, k: (lambda a, b: np.frombuffer(B, t, a["count"] * k, b.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k))(j["accessors"][i], j["bufferViews"][j["accessors"][i]["bufferView"]])
    for n in vis:
        n = j["nodes"][n]
        for q in j["meshes"][n["mesh"]]["primitives"] if "mesh" in n else []:
            t = {5123: np.uint16, 5125: np.uint32, 5121: np.uint8}[j["accessors"][q["indices"]]["componentType"]]; m = j["materials"][q["material"]]; I = v(q["indices"], t, 1).reshape(-1, 3).astype(int)
            o.append((f"{f}:{n.get('name')}", m.get("name"), m.get("alphaMode", "opaco"), v(q["attributes"]["POSITION"], np.float32, 3)[I]))
    return o
fs, C, M, fov, *px = sys.argv[1:]; T = [x for f in fs.split(",") for x in tri(f)]; C, M = [np.array(eval(f"({q})"), float) for q in (C, M)]
z = (M - C) / np.linalg.norm(M - C); R = np.cross(z, [0, 1, 0]); R /= np.linalg.norm(R); U = np.cross(R, z); h = math.tan(math.radians(float(fov)) / 2)
for p in px:
    x, y = eval(p); d = z + R * ((x / 400 - 1) * h * 16 / 9) + U * ((1 - y / 225) * h); d /= np.linalg.norm(d); b = []
    for n, m, al, t in T:
        a = t[:, 0]; e1 = t[:, 1] - a; e2 = t[:, 2] - a; q_ = np.cross(d, e2); D = (e1 * q_).sum(1); ok = abs(D) > 1e-12; iv = np.where(ok, 1 / np.where(ok, D, 1), 0); s = C - a; u = (s * q_).sum(1) * iv; q = np.cross(s, e1); w = (q @ d) * iv; k = (e2 * q).sum(1) * iv
        for i in np.where(ok & (u >= 0) & (w >= 0) & (u + w <= 1) & (k > .02))[0]: b.append((round(float(k[i]), 2), n, m, al, "frente" if D[i] > 0 else "espalda", (C + d * k[i]).round(1).tolist()))
    print(p); [print("   ", q) for q in sorted(b)[:5]]
