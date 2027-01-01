# -*- coding: utf-8 -*-
"""Recorta un .glb por caja y lo recoloca. corta(entrada, salida, deja(C)->mascara de triángulos, mueve=(x,y,z), giro=°, esc=1)"""
import json, struct, numpy as np, math
CT = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)
def lee(f):
    b = open(f, "rb").read(); l = struct.unpack("<I", b[12:16])[0]; return json.loads(b[20:20 + l]), bytearray(b[28 + l:])
def acc(J, B, i):
    a = J["accessors"][i]; v = J["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); t = CT[a["componentType"]]; n = NC[a["type"]]; st = v.get("byteStride", 0)
    if st and st != n * t().itemsize: return np.array([np.frombuffer(B, t, n, o + st * k) for k in range(a["count"])])
    return np.frombuffer(B, t, a["count"] * n, o).reshape(-1, n).copy()
def matriz(n):
    if "matrix" in n: return np.array(n["matrix"], float).reshape(4, 4).T
    M = np.eye(4); s = n.get("scale", [1, 1, 1]); x, y, z, w = n.get("rotation", [0, 0, 0, 1]); R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]); M[:3, :3] = R * np.array(s); M[:3, 3] = n.get("translation", [0, 0, 0]); return M
def corta(ent, sal, deja, mueve=(0, 0, 0), giro=0, esc=1, tinte=None):
    J, B = lee(ent); mundo = {}; hijos = {c for n in J["nodes"] for c in n.get("children", [])}; T = []
    def baja(i, M): mundo[i] = M @ matriz(J["nodes"][i]); [baja(c, mundo[i]) for c in J["nodes"][i].get("children", [])]
    [baja(i, np.eye(4)) for i in range(len(J["nodes"])) if i not in hijos]
    for i, n in enumerate(J["nodes"]):
        if "mesh" not in n: continue
        P = []
        for p in J["meshes"][n["mesh"]]["primitives"]:
            v = acc(J, B, p["attributes"]["POSITION"]); w = v @ mundo[i][:3, :3].T + mundo[i][:3, 3]; t = (acc(J, B, p["indices"]) if "indices" in p else np.arange(len(v))).reshape(-1, 3).astype(np.uint32); k = deja(w[t])
            if not k.any(): continue
            t = t[k]; T.append(w[t]); B += b"\0" * (-len(B) % 4); J["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=t.nbytes, target=34963)); B += t.tobytes(); J["accessors"].append(dict(bufferView=len(J["bufferViews"]) - 1, componentType=5125, count=t.size, type="SCALAR")); P.append(dict(p, indices=len(J["accessors"]) - 1))
        if P: J["meshes"].append(dict(primitives=P)); n["mesh"] = len(J["meshes"]) - 1
        else: del n["mesh"]
    if tinte:                                   # recolorea las texturas que lleva dentro
        import io; from PIL import Image
        for m in J.get("images", []):
            v = J["bufferViews"][m["bufferView"]]; o = v.get("byteOffset", 0); im = tinte(Image.open(io.BytesIO(bytes(B[o:o + v["byteLength"]])))); q = io.BytesIO(); im.save(q, "PNG"); q = q.getvalue(); B += b"\0" * (-len(B) % 4); J["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=len(q))); B += q; m["bufferView"] = len(J["bufferViews"]) - 1; m["mimeType"] = "image/png"
    c, s = math.cos(math.radians(giro)), math.sin(math.radians(giro)); R = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]) * esc; h = math.radians(giro) / 2; t = -R @ np.array(mueve, float)
    J["nodes"].append(dict(name="raiz", children=J["scenes"][0]["nodes"], translation=t.tolist(), rotation=[0, math.sin(h), 0, math.cos(h)], scale=[esc] * 3)); J["scenes"][0]["nodes"] = [len(J["nodes"]) - 1]
    B += b"\0" * (-len(B) % 4); J["buffers"][0]["byteLength"] = len(B); j = json.dumps(J).encode(); j += b" " * (-len(j) % 4); open(sal, "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(B)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(B), b"BIN\0") + B)
    T = np.concatenate(T) if T else np.zeros((0, 3, 3)); return T @ R.T + t
