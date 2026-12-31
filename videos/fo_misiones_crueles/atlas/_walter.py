# -*- coding: utf-8 -*-
"""31-dic (revisor): el sombrero le tapaba la cara a Walter sentado (la cámara no baja de 26°). Le levanta cuello y cabeza en el clip `sentado`. CPU, una vez: python _walter.py <cuello°> <cabeza°>"""
import json, math, os, struct, sys, shutil, numpy as np
from _pose import M, K
P = os.path.join(K, "vivo_walter.glb"); O = P + ".antes"
if not os.path.exists(O): shutil.copyfile(P, O)
shutil.copyfile(O, P); m = M(P); J = m.J; B = bytearray(m.B); N = {d.get("name"): i for i, d in enumerate(J["nodes"])}; pad = {h: i for i, d in enumerate(J["nodes"]) for h in d.get("children", [])}
src = open("_ethel.py", encoding="utf-8").read(); exec(src[src.index("def q_de"):src.index("for a in J[")])
a = next(a for a in J["animations"] if a["name"] == "sentado")
for hueso, gr in (("Bip01 Neck1", float(sys.argv[1])), ("Bip01 Head", float(sys.argv[2]))):      # del padre al hijo: el segundo ya ve girado el primero
    n = N[hueso]; ch = next(c for c in a["channels"] if c["target"]["node"] == n and c["target"]["path"] == "rotation"); sm = dict(a["samplers"][ch["sampler"]]); out = []; g = math.radians(gr); W = np.array([[1, 0, 0], [0, math.cos(g), -math.sin(g)], [0, math.sin(g), math.cos(g)]])
    for t in m.acc(sm["input"])[:, 0]:
        G = m.mundo("sentado", float(t)); q = q_de(rot(G[pad[n]]).T @ W @ rot(G[n])); out.append(q if not out or q @ out[-1] >= 0 else -q)
    d = np.asarray(out, "<f4").tobytes(); B += b"\0" * (-len(B) % 4); J["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=len(d))); B += d
    J["accessors"].append(dict(bufferView=len(J["bufferViews"]) - 1, componentType=5126, count=len(out), type="VEC4")); sm["output"] = len(J["accessors"]) - 1; sm["interpolation"] = "LINEAR"; a["samplers"].append(sm); ch["sampler"] = len(a["samplers"]) - 1; m.B = bytes(B); print(hueso, len(out))
B += b"\0" * (-len(B) % 4); J["buffers"][0]["byteLength"] = len(B); j = json.dumps(J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
open(P + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(B)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)); os.replace(P + ".tmp", P)
