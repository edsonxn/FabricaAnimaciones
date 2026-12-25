# -*- coding: utf-8 -*-
"""25-dic: copia del cuchillo de Chance girada en su plano (φ) para que la hoja con sangre dé la cara a la cámara. python _cuchillo.py -55"""
import sys, os, json, struct, numpy as np
from _pose import M, K
m = M("cuchillo_chance_s15"); B = bytearray(m.B); f = np.radians(float(sys.argv[1])); c, s = np.cos(f), np.sin(f); R = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
for q in {json.dumps(p["attributes"], sort_keys=True) for h in m.J["meshes"] for p in h["primitives"]}:
    q = json.loads(q)
    for at in ("POSITION", "NORMAL"):
        a = m.J["accessors"][q[at]]; w = (m.acc(q[at]).astype(float) @ R.T).astype("<f4"); bv = m.J["bufferViews"][a["bufferView"]]; o = bv.get("byteOffset", 0) + a.get("byteOffset", 0); st = bv.get("byteStride") or 12
        for i in range(len(w)): B[o + i * st:o + i * st + 12] = w[i].tobytes()
        if at == "POSITION": a["min"], a["max"] = [float(x) for x in w.min(0)], [float(x) for x in w.max(0)]; print(a["min"], a["max"])
j = json.dumps(m.J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4); p = os.path.join(K, "cuchillo_chance_s15_plano.glb")
open(p, "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(B)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)); print(p)
