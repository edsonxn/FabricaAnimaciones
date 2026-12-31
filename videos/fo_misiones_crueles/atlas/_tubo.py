"""31-dic (revisor): tubo del techo (3x2 u, corre a lo largo de x≈0 a 178 de alto) que quedó volando al quitar el techo del cuarto de la terminal: cruzaba la cámara como cable negro. Vacía sus triángulos."""
import json, struct, numpy as np
from _pose import M, K
f = K + "/sec_v34_terminal_abierto.glb"; m = M(f); J = m.J; B = bytearray(m.B); G = m.mundo(); n = 0
for i, d in enumerate(J["nodes"]):
    if "mesh" not in d: continue
    for p in J["meshes"][d["mesh"]]["primitives"]:
        v = m.acc(p["attributes"]["POSITION"]).astype(float); v = np.c_[v, np.ones(len(v))] @ G[i].T; a = J["accessors"][p["indices"]]; ix = m.acc(p["indices"])[:, 0].reshape(-1, 3); t = v[ix][:, :, :3]
        q = ((t[:, :, 0] > -3.6) & (t[:, :, 0] < .6) & (t[:, :, 1] > 176) & (t[:, :, 1] < 180.2)).all(1)
        if not q.any(): continue
        if sum(1 for e in J["nodes"] if e.get("mesh") == d["mesh"]) > 1: print("compartida", d["name"]); continue
        ix = ix.copy(); ix[q] = 0; w = ix.reshape(-1).astype({5121: "u1", 5123: "<u2", 5125: "<u4"}[a["componentType"]]).tobytes(); o = J["bufferViews"][a["bufferView"]].get("byteOffset", 0) + a.get("byteOffset", 0); B[o:o + len(w)] = w; n += q.sum(); print(d["name"], q.sum())
j = json.dumps(J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
open(f, "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(B)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)); print(n)
