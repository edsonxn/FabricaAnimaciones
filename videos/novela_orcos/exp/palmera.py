"""Quita (la entierra 60 yd) la palmera de (26, 13.5) del valle: acababa en punta al aire y en la escena 9 salía detrás del gorro. Una sola vez (parte de _antes_rev/valle.glb)."""
import struct, json, numpy as np
b = bytearray(open("_antes_rev/valle.glb", "rb").read()); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(bytes(b[20:20 + n])); o0 = 28 + n
for nd in j["nodes"]:
    if nd.get("name") in ("g_badpalmtree02", "g_badpalmtree_trunk01", "g_badcoconut01", "g_badpalmtree02_leaves"):
        for p in j["meshes"][nd["mesh"]]["primitives"]:
            a = j["accessors"][p["attributes"]["POSITION"]]; v = j["bufferViews"][a["bufferView"]]; o = o0 + v.get("byteOffset", 0) + a.get("byteOffset", 0); st = v.get("byteStride") or 12
            P = np.ndarray((a["count"], 3), "<f4", b, o, (st, 4)); f = np.hypot(P[:, 0] - 27.5, P[:, 2] - 13.6) < 8; P[f, 1] -= 60; print(nd["name"], f.sum())
open("set/valle.glb", "wb").write(b)
