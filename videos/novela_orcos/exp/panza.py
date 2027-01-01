"""Le pone un hueso «Panza» al orco de vanilla para que se le pueda salir de golpe. python exp/panza.py (lee npc/_roko_sin_panza.glb → npc/roko_panza.glb, solo para la escena 1)"""
import json, struct, sys, numpy as np; sys.path.insert(0, "exp"); from abre import abre
F = "npc/_roko_sin_panza.glb"; d, ac, _ = abre(F); b = open(F, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; m = struct.unpack("<I", b[20 + n:24 + n])[0]; B = bytearray(b[28 + n:28 + n + m])
N = d["nodes"]; S = d["skins"][0]; ix = {x.get("name"): i for i, x in enumerate(N)}; J = S["joints"]; at = d["meshes"][0]["primitives"][0]["attributes"]; assert len({(q["attributes"]["JOINTS_0"], q["attributes"]["WEIGHTS_0"]) for M in d["meshes"] for q in M["primitives"]}) == 1
P = ac(at["POSITION"]); j = ac(at["JOINTS_0"]).copy(); w = ac(at["WEIGHTS_0"]).copy(); tr = [J.index(ix["bone_" + q]) for q in ("SpineLow", "SpineUp", "Waist", "Root")]; T = (np.isin(j, tr) * (w > 0) * w.astype(float)).sum(1) / 255
s = lambda a, b_, v: (lambda u: u * u * (3 - 2 * u))(np.clip((v - a) / (b_ - a), 0, 1)); y = P[:, 1]
if "mide" in sys.argv: [print(f"{h:.2f}", P[(T > .7) & (abs(y - h) < .05)].min(0).round(2), P[(T > .7) & (abs(y - h) < .05)].max(0).round(2)) for h in np.arange(.9, 2.1, .1) if ((T > .7) & (abs(y - h) < .05)).any()]
O = np.array([.0, 1.62, .0]); q = T * s(-.12, .1, P[:, 0]) * s(1.14, 1.30, y) * (1 - s(1.58, 1.76, y)); k = len(J); c = 0
for i in np.nonzero(q > .02)[0]:
    v = w[i].astype(float) * (1 - q[i]); a = int(np.argmin(v)); v[a] = 0; v = v / max(v.sum(), 1e-6) * 255 * (1 - q[i]); j[i, a] = k; v[a] = 255 * q[i]; r = np.floor(v); r[a] += 255 - r.sum(); w[i] = r.astype(np.uint8); c += 1
def mete(i, x):
    A = d["accessors"][i]; V = d["bufferViews"][A["bufferView"]]; o = V.get("byteOffset", 0) + A.get("byteOffset", 0); e = V.get("byteStride", 0) or 4
    for h in range(len(x)): B[o + h * e:o + h * e + 4] = x[h].tobytes()
mete(at["JOINTS_0"], j); mete(at["WEIGHTS_0"], w); I = np.vstack([ac(S["inverseBindMatrices"]), np.array([[1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, *-O, 1]])]).astype("<f4")
wp = -ac(S["inverseBindMatrices"])[tr[0]][12:15]; N.append(dict(name="bone_Panza", translation=[float(v) for v in O - wp])); N[ix["bone_SpineLow"]]["children"].append(len(N) - 1); J.append(len(N) - 1)
B += b"\0" * (-len(B) % 4); d["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=I.nbytes)); B += I.tobytes(); d["accessors"].append(dict(bufferView=len(d["bufferViews"]) - 1, componentType=5126, count=len(I), type="MAT4")); S["inverseBindMatrices"] = len(d["accessors"]) - 1; d["buffers"][0]["byteLength"] = len(B)
t = json.dumps(d).encode(); t += b" " * (-len(t) % 4); open("npc/roko_panza.glb", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(t) + len(B)) + struct.pack("<I4s", len(t), b"JSON") + t + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)); print("vértices con panza:", c, "columna en", wp.round(2))
