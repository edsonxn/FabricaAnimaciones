# -*- coding: utf-8 -*-
"""Quita del arroyo la maza suelta de la carreta rota (29-dic, Ajolote: en escolta +22.4 era una placa rojiza flotando junto a Marda). Se corre una vez cada que se rehornea arroyo.glb: python quita_maza.py
Anula sus triángulos en el mismo archivo; no cambia nada más."""
import json, os, struct, numpy as np
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "set", "arroyo.glb"); b = bytearray(open(F, "rb").read()); n = struct.unpack_from("<I", b, 12)[0]; j = json.loads(b[20:20 + n]); o = 28 + n
def ver(i, k):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; t = {5126: np.float32, 5125: np.uint32, 5123: np.uint16}[a["componentType"]]; assert v.get("byteStride", 0) in (0, k * t().itemsize)
    return np.frombuffer(b, t, a["count"] * k, o + v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)
nd = next(x for x in j["nodes"] if x.get("name") == "relleno_2" and "mesh" in x); assert not {"matrix", "translation", "rotation", "scale"} & set(nd), "el nodo trae transformación"
q = j["meshes"][nd["mesh"]]["primitives"][0]; P = ver(q["attributes"]["POSITION"], 3); I = ver(q["indices"], 1).reshape(-1, 3); c = P[I.astype(int)]
k = ((c[:, :, 0] > 12.8) & (c[:, :, 0] < 13.4) & (c[:, :, 2] > 6.1) & (c[:, :, 2] < 6.65)).all(1) & (c[:, :, 1].min(1) > .05); print("triángulos de la maza:", int(k.sum()))
if k.any(): I.flags.writeable or None; J = np.array(I); J[k] = J[k][:, :1]; ini = I.__array_interface__["data"][0] - np.frombuffer(b, np.uint8).__array_interface__["data"][0]; s = J.tobytes(); d = bytes(b[:ini]) + s + bytes(b[ini + len(s):]); assert len(d) == len(b); open(F + ".n", "wb").write(d); os.replace(F + ".n", F); print("lista")
