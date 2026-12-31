# -*- coding: utf-8 -*-
"""set/bodega_d.glb = la bodega sin el costal suelto de (-3.95, -2.15) (30-dic, Ajolote: en `despedida` quedaba en el piso otro idéntico al que Nuevo se lleva). `cien` sigue con bodega.glb.
Se corre una vez cada que se rehornea bodega.glb: python saco_bodega.py"""
import json, os, struct, numpy as np
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "set"); b = open(os.path.join(A, "bodega.glb"), "rb").read(); n = struct.unpack_from("<I", b, 12)[0]; j = json.loads(b[20:20 + n]); T = 0; cambia = bytearray(b)
def lugar(i, k):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; t = {5126: np.float32, 5125: np.uint32, 5123: np.uint16}[a["componentType"]]; assert v.get("byteStride", 0) in (0, k * t().itemsize)
    p = 28 + n + v.get("byteOffset", 0) + a.get("byteOffset", 0); return p, np.frombuffer(b, t, a["count"] * k, p).reshape(-1, k)
for x in j["nodes"]:
    if "mesh" not in x: continue
    if {"matrix", "translation", "rotation", "scale"} & set(x): continue      # faroles colgados
    for q in j["meshes"][x["mesh"]]["primitives"]:
        P = lugar(q["attributes"]["POSITION"], 3)[1]; o, I = lugar(q["indices"], 1); J = np.array(I).reshape(-1, 3); c = P[J.astype(int)]
        k = ((abs(c[:, :, 0] + 3.95) < .75) & (abs(c[:, :, 2] + 2.15) < .75)).all(1) & (c[:, :, 1].max(1) < .62) & (not x.get("name", "").startswith(("piso", "casco", "techo", "cuaderna", "bao")))
        if k.any(): print(x.get("name"), int(k.sum()), "triángulos", c[k].reshape(-1, 3).min(0).round(2), c[k].reshape(-1, 3).max(0).round(2)); J[k] = J[k][:, :1]; s = J.astype(I.dtype).tobytes(); cambia[o:o + len(s)] = s; T += int(k.sum())
print("total", T); open(os.path.join(A, "bodega_d.glb"), "wb").write(cambia)
