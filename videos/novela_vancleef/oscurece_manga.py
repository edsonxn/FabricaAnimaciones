# -*- coding: utf-8 -*-
"""La niña de `camino` (29-dic): python oscurece_manga.py → npc/nina_luna.lig.glb. Al alzar el brazo, la luna le pegaba al puño y al sobaco de la manga por dentro y brillaban más que su cara (+21.9).
Copia nina.lig.glb con un color por vértice (COLOR_0): blanco en todo, oscuro en el aro del puño y en la parte de abajo de la manga. Las demás escenas siguen con nina.lig.glb."""
import json, struct, numpy as np
DT = {5126: "f4", 5123: "u2", 5121: "u1", 5125: "u4"}; NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}
def lee(B, j, i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; dt = np.dtype(DT[a["componentType"]]); k = NC[a["type"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); s = v.get("byteStride") or dt.itemsize * k
    return np.stack([np.frombuffer(B, dt, k, o + s * q) for q in range(a["count"])])
def caras(P, I, U):
    T = P[I]; g = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); g /= np.linalg.norm(g, axis=1)[:, None] + 1e-12; C = T.mean(1); u = U[I]; manga = (u[..., 1].min(1) > .80) & (u[..., 0].min(1) > .645) & (abs(C[:, 2]) > .09) & (C[:, 1] > .74) & (C[:, 1] < .90)
    aro = manga & (u[..., 1].mean(1) > .972); return aro, manga & ~aro & (g[:, 1] < -.30)
if __name__ == "__main__":
    b = open("npc/nina.lig.glb", "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); B = bytearray(b[28 + n:28 + n + struct.unpack("<I", b[20 + n:24 + n])[0]])
    for m in j["meshes"]:
        p = m["primitives"][0]; P = lee(B, j, p["attributes"]["POSITION"]); I = lee(B, j, p["indices"]).reshape(-1, 3).astype(int); aro, bajo = caras(P, I, lee(B, j, p["attributes"]["TEXCOORD_0"])); c = np.ones((len(P), 4), "f4")
        for s, k in ((bajo, .10), (aro, .12)):      # solo los vértices que no comparte con la tela de fuera: el borde se funde solo
            v = np.setdiff1d(I[s].ravel(), I[~(aro | bajo)].ravel()); c[v, :3] = np.minimum(c[v, :3], k)
        # v3: la franja hundida que queda arriba del doblez comparte vértices con la tela de fuera y seguía azul: sus caras llevan vértices propios, más oscuros hacia el doblez
        T = P[I]; g = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); C = T.mean(1); u = lee(B, j, p["attributes"]["TEXCOORD_0"])[I]; f = np.where((u[..., 1].min(1) > .80) & (u[..., 0].min(1) > .60) & (abs(C[:, 2]) > .09) & (C[:, 1] > .80) & (C[:, 1] < .845) & (g[:, 1] < 0))[0]; dup = I[f].ravel()
        cd = np.ones((len(dup), 4), "f4"); cd[:, :3] = np.interp(P[dup, 1], (.80, .845), (.34, .72))[:, None]; c = np.concatenate([c, cd]); I2 = I.copy(); I2[f] = len(P) + np.arange(len(dup)).reshape(-1, 3)
        for k in list(p["attributes"]):
            A0 = j["accessors"][p["attributes"][k]]; v = lee(B, j, p["attributes"][k]); v = np.concatenate([v, v[dup]]); B += b"\0" * (-len(B) % 4); j["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=v.nbytes, target=34962)); B += v.tobytes(); j["accessors"].append({**{q: w for q, w in A0.items() if q != "byteOffset"}, "bufferView": len(j["bufferViews"]) - 1, "count": len(v)}); p["attributes"][k] = len(j["accessors"]) - 1
        i2 = I2.ravel().astype("<u4"); B += b"\0" * (-len(B) % 4); j["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=i2.nbytes, target=34963)); B += i2.tobytes(); j["accessors"].append(dict(bufferView=len(j["bufferViews"]) - 1, componentType=5125, count=len(i2), type="SCALAR")); p["indices"] = len(j["accessors"]) - 1; print("franja", len(f))
        print("aro", aro.sum(), "bajo", bajo.sum(), "vértices oscuros", (c[:, 0] < 1).sum()); B += b"\0" * (-len(B) % 4)
        j["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=c.nbytes, target=34962)); B += c.tobytes(); j["accessors"].append(dict(bufferView=len(j["bufferViews"]) - 1, componentType=5126, count=len(c), type="VEC4")); p["attributes"]["COLOR_0"] = len(j["accessors"]) - 1
    j["buffers"][0]["byteLength"] = len(B); J = json.dumps(j, separators=(",", ":")).encode(); J += b" " * (-len(J) % 4); B += b"\0" * (-len(B) % 4)
    open("npc/nina_luna.lig.glb", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(J) + len(B)) + struct.pack("<I4s", len(J), b"JSON") + J + struct.pack("<I4s", len(B), b"BIN\0") + B)
