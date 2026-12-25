# -*- coding: utf-8 -*-
"""25-dic: los ojos de los personajes extraídos colgaban a la altura del cuello (malla en ejes del hueso de la cabeza, girada 90°) y las cuencas quedaban vacías.
Los gira a su cuenca en cada vivo_*.glb (edita POSITION y NORMAL en su sitio; si ya están bien no toca nada). CPU."""
import glob, os, sys, struct, json, numpy as np
from _pose import M, K
for p in sys.argv[1:] or sorted(glob.glob(K + "/vivo_*.glb")):
    m = M(p); B = bytearray(m.B); G = m.mundo(); n = 0
    for d in m.J["nodes"]:
        if "mesh" not in d or not d.get("name", "").startswith(("P_EyeLeft", "P_EyeRight")): continue
        q = m.J["meshes"][d["mesh"]]["primitives"][0]["attributes"]; v = m.acc(q["POSITION"]).astype(float)
        if v[:, 0].mean() < 5: continue
        h = G[next(k for k, x in enumerate(m.J["nodes"]) if x.get("name") == "Bip01 Head")][:3, 3]; R = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1.]])
        for at, w in (("POSITION", (v - h) @ R.T + h), ("NORMAL", m.acc(q["NORMAL"]).astype(float) @ R.T if "NORMAL" in q else None)):
            if w is None: continue
            a = m.J["accessors"][q[at]]; bv = m.J["bufferViews"][a["bufferView"]]; o = bv.get("byteOffset", 0) + a.get("byteOffset", 0); st = bv.get("byteStride") or 12; w = w.astype("<f4")
            for i in range(len(w)): B[o + i * st:o + i * st + 12] = w[i].tobytes()
            if at == "POSITION": a["min"], a["max"] = [float(x) for x in w.min(0)], [float(x) for x in w.max(0)]
        n += 1
    if n:
        j = json.dumps(m.J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
        open(p + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(B)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)); os.replace(p + ".tmp", p)
    print(os.path.basename(p), n)
