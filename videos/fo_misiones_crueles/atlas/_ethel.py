# -*- coding: utf-8 -*-
"""31-dic (revisor): Ethel sentada tenía las manos dentro de la falda. Sube los antebrazos `G` grados en sus dos clips sentados (gira en el codo, eje lateral del cuerpo) y quita las piezas de herida de los tobillos (gorelegs). CPU, una sola vez."""
import json, math, os, struct, sys, numpy as np
from _pose import M, K
P = os.path.join(K, "vivo_ethel.glb"); O = P + ".antes"
if not os.path.exists(O): open(O, "wb").write(open(P, "rb").read())
SUBE, CLIPS = float(sys.argv[1]) if len(sys.argv) > 1 else 14, ("sentada", "habla_s")
import shutil; shutil.copyfile(O, P); m = M(P); J = m.J; B = bytearray(m.B); N = {d.get("name"): i for i, d in enumerate(J["nodes"])}; pad = {h: i for i, d in enumerate(J["nodes"]) for h in d.get("children", [])}
def q_de(R):
    t = np.trace(R)
    if t > 0: s = math.sqrt(t + 1) * 2; return np.array([(R[2, 1] - R[1, 2]) / s, (R[0, 2] - R[2, 0]) / s, (R[1, 0] - R[0, 1]) / s, s / 4])
    i = int(np.argmax(np.diag(R))); j, k = (i + 1) % 3, (i + 2) % 3; s = math.sqrt(1 + R[i, i] - R[j, j] - R[k, k]) * 2; q = np.zeros(4); q[i] = s / 4; q[j] = (R[j, i] + R[i, j]) / s; q[k] = (R[k, i] + R[i, k]) / s; q[3] = (R[k, j] - R[j, k]) / s; return q
def rot(G): R = G[:3, :3]; return R / np.linalg.norm(R, axis=0)
for a in J["animations"]:
    if a["name"] not in CLIPS: continue
    for lado in ("L", "R"):
        n = next(i for k, i in N.items() if k and k.replace("_", " ").replace(".", " ") in (f"Bip01 {lado} Forearm",)); h = next(i for k, i in N.items() if k and k.replace("_", " ") == f"Bip01 {lado} Hand")
        ch = next(c for c in a["channels"] if c["target"] == {"node": n, "path": "rotation"} or (c["target"]["node"] == n and c["target"]["path"] == "rotation")); sm = dict(a["samplers"][ch["sampler"]]); tt = m.acc(sm["input"])[:, 0]; out = []
        for t in tt:
            G = m.mundo(a["name"], float(t)); Rp, Rn = rot(G[pad[n]]), rot(G[n]); g = math.radians(SUBE); v = G[h][:3, 3] - G[n][:3, 3]
            for s in (1, -1):
                c_, s_ = math.cos(g * s), math.sin(g * s); W = np.array([[1, 0, 0], [0, c_, -s_], [0, s_, c_]])
                if (W @ v)[1] > v[1]: break
            q = q_de(Rp.T @ W @ Rn); out.append(q if not out or q @ out[-1] >= 0 else -q)
        d = np.asarray(out, "<f4").tobytes(); B += b"\0" * (-len(B) % 4); J["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=len(d))); B += d
        J["accessors"].append(dict(bufferView=len(J["bufferViews"]) - 1, componentType=5126, count=len(out), type="VEC4")); sm["output"] = len(J["accessors"]) - 1; sm["interpolation"] = "LINEAR"; a["samplers"].append(sm); ch["sampler"] = len(a["samplers"]) - 1; m.B = bytes(B); print(a["name"], lado, len(out), "claves; la mano estaba a", np.round(G[h][:3, 3], 1))
for d in J["nodes"]:
    if d.get("name", "").startswith("P_gore") and "mesh" in d: del d["mesh"]; print("quitada", d["name"])
B += b"\0" * (-len(B) % 4); J["buffers"][0]["byteLength"] = len(B); j = json.dumps(J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
open(P + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(B)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)); os.replace(P + ".tmp", P)
