# -*- coding: utf-8 -*-
"""El cajón de la carta está sacado del mueble: su tirador ya no va en el frente vacío (atravesaba la tabla de atrás del cajón y parecía otra carta).
python tirador.py [glb …] → colapsa esos triángulos en set/camarote.glb (y camarote_roto.glb). Lo llama sets.py al rehacer el camarote."""
import json, os, struct, sys, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); CAJA = np.array([[4.75, 1.60, 3.47], [4.96, 1.775, 3.64]])
def quita(f):
    b = bytearray(open(f, "rb").read()); m = struct.unpack("<I", b[12:16])[0]; j = json.loads(bytes(b[20:20 + m])); o0 = 28 + m; n = 0
    def lee(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; T, k = {5126: ("<f4", 3), 5125: ("<u4", 1), 5123: ("<u2", 1)}[a["componentType"]]; o = o0 + v.get("byteOffset", 0) + a.get("byteOffset", 0); assert "byteStride" not in v or k == 1 or v["byteStride"] == 12
        return o, np.frombuffer(bytes(b[o:o + a["count"] * k * int(T[-1])]), T).reshape(-1, k).copy()
    for q in j["meshes"]:
        for p in q["primitives"]:
            P = lee(p["attributes"]["POSITION"])[1]; o, I = lee(p["indices"]); T = I.reshape(-1, 3); den = ((P[T] >= CAJA[0]) & (P[T] <= CAJA[1])).all((1, 2)); n += int(den.sum())
            if den.any(): T[den] = T[den][:, :1]; r = T.astype(I.dtype).tobytes(); b[o:o + len(r)] = r
    open(f + ".n", "wb").write(b); os.replace(f + ".n", f); print(os.path.basename(f), n, "triángulos del tirador fuera")
if __name__ == "__main__":
    for f in sys.argv[1:] or [A + "/set/camarote.glb"] + [A + "/set/camarote_roto.glb"] * os.path.exists(A + "/set/camarote_roto.glb"): quita(f)
