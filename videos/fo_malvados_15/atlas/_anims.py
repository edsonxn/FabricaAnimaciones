# -*- coding: utf-8 -*-
"""¿existe en su .glb cada animación que pide cada actor? python _anims.py"""
import json, struct
M = {}
for T in ("T1", "T2", "T3", "T4", "T5"):
    for i, c in enumerate(json.load(open(f"tomas/{T}.json", encoding="utf-8"))["capas"]):
        if c.get("tipo") != "modelo" or not c.get("anims"): continue
        g = c["gltf"]
        if g not in M:
            b = open("C:/FabricaAnimaciones" + g, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; M[g] = [a["name"] for a in json.loads(b[20:20 + n]).get("animations", [])]
        f = sorted({a[1] for a in c["anims"]} - set(M[g]))
        if f: print(T, i, g.split("/")[-1], "FALTA", f, "tiene", M[g])
print("listo", len(M))
