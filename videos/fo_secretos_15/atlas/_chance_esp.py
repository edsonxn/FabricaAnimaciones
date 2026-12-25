# -*- coding: utf-8 -*-
"""25-dic: (1) vivo_chance_esp_s15.glb = Chance para el espectro: el cráneo se encoge bajo el pelo (el material espectral es translúcido y lo enseñaba calvo). (2) pala: fuera los fierros de The Pitt, se queda el montón de tierra."""
import numpy as np
from _agarra import C
def escribe(c, ac, w):
    a = c.J["accessors"][ac]; bv = c.J["bufferViews"][a["bufferView"]]; o = bv.get("byteOffset", 0) + a.get("byteOffset", 0); st = bv.get("byteStride") or 12; w = w.astype("<f4")
    for i in range(len(w)): c.B[o + i * st:o + i * st + 12] = w[i].tobytes()
c = C("modelos/vivo_chance_manos_s15.glb")
for d in c.J["nodes"]:
    if d.get("name") == "P_HeadMale":
        ac = c.J["meshes"][d["mesh"]]["primitives"][0]["attributes"]["POSITION"]; v = c.acc(ac).astype(float); o = np.array([0, 115.5, -1.5])
        k = np.clip((v[:, 1] - 115.5) / 4, 0, 1) * np.clip((v[:, 2] + 8.2) / 2.5, 0, 1); k = np.maximum(k, np.clip((v[:, 1] - 122.5) / 2, 0, 1)); escribe(c, ac, o + (v - o) * (1 - .3 * k)[:, None])
c.guarda("modelos/vivo_chance_esp_s15.glb")
P = "modelos/vivo_mensajero_cava_s15.glb"; c = C(P)
for d in c.J["nodes"]:
    n = d.get("name", "")
    if n in ("P_Scrap,01:0", "P_Scrap03:0", "P_Scrap04:0", "P_Scrar02:0"): d.pop("mesh", None); d.pop("skin", None)
    if n == "P_Scrap:0" and "mesh" in d:
        p = c.J["meshes"][d["mesh"]]["primitives"][0]; F = c.acc(p["indices"]).reshape(-1, 3).astype(int); v = c.acc(p["attributes"]["POSITION"]).round(2); _, u = np.unique(v, axis=0, return_inverse=True); u = u.ravel(); r = np.arange(u.max() + 1)
        def raiz(x):
            while r[x] != x: x = r[x]
            return x
        for f in F:
            a = raiz(u[f[0]])
            for q in f[1:]: r[raiz(u[q])] = a
        g = np.array([raiz(u[f[0]]) for f in F]); mejor = max(set(g), key=lambda q: (g == q).sum()); print("islas", {int(q): int((g == q).sum()) for q in set(g)}); F[g != mejor] = 0
        a = c.J["accessors"][p["indices"]]; bv = c.J["bufferViews"][a["bufferView"]]; o = bv.get("byteOffset", 0) + a.get("byteOffset", 0); b = F.ravel().astype({5123: "<u2", 5125: "<u4"}[a["componentType"]]).tobytes(); c.B[o:o + len(b)] = b
for m in c.J["materials"]:
    if "Scra" in m.get("name", ""): m["pbrMetallicRoughness"]["baseColorFactor"] = [1, .74, .48, 1]
c.guarda(P)
