# -*- coding: utf-8 -*-
"""25-dic (revisor T2): la melena de Chance hasta los hombros (su carta del cómic). Estira hacia abajo y saca hacia fuera la mitad inferior del peinado del juego. CPU, una sola vez por .glb.
  python _pelo_largo.py modelos/vivo_chance_s15.glb …"""
import os, struct, json, sys, numpy as np
from _pose import M
Y0, LARGO = 119.0, 12.0
for p in sys.argv[1:]:
    m = M(p); B = bytearray(m.B)
    if m.J["asset"].get("extras", {}).get("pelo_largo"): print(p, "ya"); continue
    for d in m.J["nodes"]:
        if d.get("name") != "P_NoHat": continue
        for pr in m.J["meshes"][d["mesh"]]["primitives"]:
            v = m.acc(pr["attributes"]["POSITION"]).astype(float); s = np.clip((Y0 - v[:, 1]) / (Y0 - 109.1), 0, 1); z = v[:, 2].copy()
            at = np.clip((z + 1.5) / 4, 0, 1); v[:, 1] -= LARGO * (1 - .55 * at) * s ** 1.3
            v[:, 2] += s ** 1.2 * (at * 6.5 - (1 - at) * 4.5); v[:, 0] *= 1 + .12 * s * at
            a = m.J["accessors"][pr["attributes"]["POSITION"]]; bv = m.J["bufferViews"][a["bufferView"]]; o = bv.get("byteOffset", 0) + a.get("byteOffset", 0); st = bv.get("byteStride") or 12; w = v.astype("<f4")
            for i in range(len(w)): B[o + i * st:o + i * st + 12] = w[i].tobytes()
            a["min"], a["max"] = [float(x) for x in w.min(0)], [float(x) for x in w.max(0)]; print(p, a["min"], a["max"])
    m.J["asset"].setdefault("extras", {})["pelo_largo"] = 1
    j = json.dumps(m.J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
    open(p + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(B)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)); os.replace(p + ".tmp", p)
