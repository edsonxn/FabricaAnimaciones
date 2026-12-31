# -*- coding: utf-8 -*-
"""Ajolote, 29-dic: el piso de popa y los muelles del barco del juego traen tablas de casi dos yardas, estiradas y con herrajes repetidos.
Aquí esas caras (relleno_8 que miran hacia arriba) pasan a la duela de la cubierta. CPU, 1 s: python -X utf8 ajo_tablas.py [entra] [sale]"""
import json, os, struct, sys
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); D = {5126: "<f4", 5123: "<u2", 5125: "<u4", 5121: "u1"}; K = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}
def lee(p):
    b = open(p, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; return json.loads(b[20:20 + n]), bytearray(b[28 + n:])
def ac(j, B, i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; k = K[a["type"]]; return np.frombuffer(bytes(B), D[a["componentType"]], a["count"] * k, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)
def malla(j, B, n):
    p = next(m for m in j["meshes"] if m.get("name") == n)["primitives"][0]; at = p["attributes"]; return p, ac(j, B, at["POSITION"]).astype(float), ac(j, B, at["TEXCOORD_0"]).astype(float), ac(j, B, p["indices"]).reshape(-1, 3)
def arriba(P, I):
    N = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); a = np.linalg.norm(N, axis=1); return N[:, 1] / (a + 1e-9), a / 2
def gradiente(P, U, T):
    e = np.stack([(P[T[1]] - P[T[0]])[[0, 2]], (P[T[2]] - P[T[0]])[[0, 2]]]); return np.linalg.solve(e, np.stack([U[T[1]] - U[T[0]], U[T[2]] - U[T[0]]]))
def hace(ent, sal, ver=False):
    j, B = lee(ent); p, P, U, I = malla(j, B, "relleno_8"); q, P2, U2, I2 = malla(j, B, "relleno_22"); up, ar = arriba(P, I); u2, a2 = arriba(P2, I2)
    if ver:
        for T in I2[(u2 > .9) & (a2 > 20)][:14]: print("duela", np.round(P2[T].mean(0), 1), np.round(gradiente(P2, U2, T), 3).tolist())
        s = (up > .9); y = P[I[s]].mean(1)
        for a, b in ((-2, 3), (-15, -10), (-26, -20), (-33, -27)): k = (y[:, 1] > a) & (y[:, 1] < b); print(a, b, k.sum(), round(ar[s][k].sum()), y[k].min(0).round() if k.any() else "", y[k].max(0).round() if k.any() else "")
    def mete(x, tipo, comp, tgt):
        while len(B) % 4: B.append(0)
        x = np.ascontiguousarray(x); j["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=x.nbytes, target=tgt)); B.extend(x.tobytes()); a = dict(bufferView=len(j["bufferViews"]) - 1, componentType=comp, count=len(x) if tipo != "SCALAR" else x.size, type=tipo)
        if tipo == "VEC3": a["min"], a["max"] = x.min(0).tolist(), x.max(0).tolist()
        j["accessors"].append(a); return len(j["accessors"]) - 1
    s = up > .8; V, W, NN = [], [], []; No = ac(j, B, p["attributes"]["NORMAL"])
    for T in I[s]:
        X = P[T][:, [0, 2]]
        g = gradiente(P, U, T); d = g[:, 1] / np.hypot(*g[:, 1]); uv = np.stack([X @ d, X @ np.array([-d[1], d[0]])], 1) / 7.   # a lo ancho del muelle, como estaba
        V.append(P[T]); W.append(uv); NN.append(No[T])
    V, W, NN = (np.concatenate(x).astype("<f4") for x in (V, W, NN)); W -= np.floor(W.min(0))
    p["indices"] = mete(I[~s].astype("<u4").ravel(), "SCALAR", 5125, 34963)
    j["meshes"].append(dict(name="piso_tablas", primitives=[dict(attributes=dict(POSITION=mete(V, "VEC3", 5126, 34962), NORMAL=mete(NN.astype("<f4"), "VEC3", 5126, 34962), TEXCOORD_0=mete(W, "VEC2", 5126, 34962)), material=q["material"])]))
    im = next(i for i, m in enumerate(j["meshes"]) if m.get("name") == "relleno_8"); io = next(i for i, n in enumerate(j["nodes"]) if n.get("mesh") == im); j["nodes"].append({**j["nodes"][io], "name": "piso_tablas", "mesh": len(j["meshes"]) - 1}); pa = next((n for n in j["nodes"] if io in n.get("children", [])), None); (pa["children"] if pa else j["scenes"][0]["nodes"]).append(len(j["nodes"]) - 1)
    while len(B) % 4: B.append(0)
    j["buffers"][0]["byteLength"] = len(B); t = json.dumps(j, separators=(",", ":")).encode(); t += b" " * (-len(t) % 4)
    tmp = sal + ".tmp"; open(tmp, "wb").write(b"glTF" + struct.pack("<II", 2, 28 + len(t) + len(B)) + struct.pack("<I", len(t)) + b"JSON" + t + struct.pack("<I", len(B)) + b"BIN\0" + bytes(B)); os.replace(tmp, sal); print("tablas", int(s.sum()), "caras", round(ar[s].sum()), "yd2")
if __name__ == "__main__": hace(f"{A}/set/{sys.argv[1]}.glb", f"{A}/set/{sys.argv[2]}.glb", "ver" in sys.argv)
