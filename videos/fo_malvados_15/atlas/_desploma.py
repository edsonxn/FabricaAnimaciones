# -*- coding: utf-8 -*-
"""«cae» (dadsdeath del juego) tarda 7.5 s en llegar al suelo: en las tomas nadie alcanzaba a caer. Agrega a cada vivo_* el clip «desploma»: el MISMO gesto,
de pie → rodillas → al suelo, en 1.15 s. Se repite sin daño tras personas.py.   python -X utf8 _desploma.py"""
import json, os, struct, sys
import numpy as np
MF = "C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_fo/"
CUALES = sys.argv[1:] or ["tribu", "tribu_2", "crenshaw", "jeannie", "huesped"]
TX, TY = [0, .42, .58, 1.0, 1.15], [3.0, 5.45, 6.45, 7.45, 7.75]        # segundo nuevo → segundo del clip original
for n in CUALES:
    f = MF + f"vivo_{n}.glb"; b = open(f, "rb").read(); k = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + k]); B = bytearray(b[28 + k:])
    def acc(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; w = {"SCALAR": 1, "VEC3": 3, "VEC4": 4}[a["type"]]
        return np.frombuffer(bytes(B), np.float32, a["count"] * w, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, w).copy()
    def mete(V, tipo):
        V = np.asarray(V, np.float32); B.extend(b"\0" * (-len(B) % 4)); j["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=V.nbytes)); B.extend(V.tobytes())
        a = dict(bufferView=len(j["bufferViews"]) - 1, componentType=5126, count=len(V), type=tipo)
        if tipo == "SCALAR": a.update(min=[float(V.min())], max=[float(V.max())])
        j["accessors"].append(a); return len(j["accessors"]) - 1
    j["animations"] = [a for a in j["animations"] if a["name"] != "desploma"]
    o = next(a for a in j["animations"] if a["name"] == "cae"); t = np.linspace(0, TX[-1], 47); q = np.interp(t, TX, TY); ti = mete(t.reshape(-1, 1), "SCALAR"); S, Cc = [], []
    for c in o["channels"]:
        s = o["samplers"][c["sampler"]]; T, V = acc(s["input"])[:, 0], acc(s["output"]); rot = c["target"]["path"] == "rotation"
        if s.get("interpolation", "LINEAR") == "CUBICSPLINE": V = V.reshape(len(T), 3, -1)[:, 1]
        if rot:
            for i in range(1, len(V)):
                if V[i] @ V[i - 1] < 0: V[i] = -V[i]
        W = np.stack([np.interp(q, T, V[:, i]) for i in range(V.shape[1])], 1)
        if rot: W /= np.linalg.norm(W, axis=1, keepdims=True)
        if j["nodes"][c["target"]["node"]]["name"] == "Scene Root" and c["target"]["path"] == "translation": W[:] = V[0]      # sin la deriva del original
        S.append(dict(input=ti, output=mete(W, "VEC4" if rot else "VEC3"), interpolation="LINEAR")); Cc.append(dict(sampler=len(S) - 1, target=dict(c["target"])))
    j["animations"].append(dict(name="desploma", samplers=S, channels=Cc)); B.extend(b"\0" * (-len(B) % 4)); j["buffers"][0]["byteLength"] = len(B)
    s = json.dumps(j, separators=(",", ":")).encode(); s += b" " * (-len(s) % 4)
    d = struct.pack("<4sII", b"glTF", 2, 28 + len(s) + len(B)) + struct.pack("<I4s", len(s), b"JSON") + s + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)
    open(f + ".tmp", "wb").write(d); os.replace(f + ".tmp", f); print(n, len(S), round(len(d) / 1e6, 1), "MB")
