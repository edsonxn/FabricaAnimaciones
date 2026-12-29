"""sec_gomorra_puerta.glb → sec_gomorra_puerta_abierto.glb: sin el techo volado de la marquesina ni sus postes (tapaban a los actores de la puerta al bajar la cámara).
El archivo original no se toca. Se corre tras `pueblos.py ciudad gomorra_puerta`."""
import json, struct, numpy as np
MFD = "../../_kit_atlas3d/modelos_fo/"; d = open(MFD + "sec_gomorra_puerta.glb", "rb").read(); L = struct.unpack("<I", d[12:16])[0]; J = json.loads(d[20:20 + L]); B = bytearray(d[28 + L:]); C = json.load(open(MFD + "sec_gomorra_puerta.json"))["centro"]
DT = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32}
def acc(i, w=False):
    a = J["accessors"][i]; v = J["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0)
    return a, o, v.get("byteStride")
def mat(x):
    t = np.array(x.get("translation", [0, 0, 0]), float); q = x.get("rotation", [0, 0, 0, 1]); s = np.array(x.get("scale", [1, 1, 1]), float); X, Y, Z, W = q
    R = np.array([[1 - 2 * (Y * Y + Z * Z), 2 * (X * Y - Z * W), 2 * (X * Z + Y * W)], [2 * (X * Y + Z * W), 1 - 2 * (X * X + Z * Z), 2 * (Y * Z - X * W)], [2 * (X * Z - Y * W), 2 * (Y * Z + X * W), 1 - 2 * (X * X + Y * Y)]])
    return R * s, t
n = 0
for x in J["nodes"]:
    if "gamorrah01" not in x["name"] or "mesh" not in x: continue
    R, t = mat(x)
    for p in J["meshes"][x["mesh"]]["primitives"]:
        a, o, st = acc(p["attributes"]["POSITION"]); st = st or 12
        v = np.array([struct.unpack_from("<3f", B, o + st * i) for i in range(a["count"])]) @ R.T + t
        X, Y, Z = v[:, 0] + C[0], C[1] - v[:, 2], v[:, 1] + C[2]; S = .69 * X - .724 * Y
        a, o, _ = acc(p["indices"]); f = np.frombuffer(B, DT[a["componentType"]], a["count"], o).reshape(-1, 3).copy()
        k = (S[f].max(1) > -5950) & (Z[f].max(1) > 1062); f[k] = f[k][:, :1]; n += int(k.sum())
        B[o:o + f.nbytes] = f.tobytes()
r = struct.pack("<I4s", len(B), b"BIN\0") + bytes(B); b = json.dumps(J, separators=(",", ":")).encode(); b += b" " * (-len(b) % 4)
open(MFD + "sec_gomorra_puerta_abierto.glb", "wb").write(struct.pack("<4sII", b"glTF", 2, 20 + len(b) + len(r)) + struct.pack("<I4s", len(b), b"JSON") + b + r); print(n, "triángulos fuera")
