# -*- coding: utf-8 -*-
"""La vara de Dartol en la mano del aventurero (nov_guardia no trae arma): añade al .glb una malla suelta «Main-hand_vara»; el motor
(colgarAdjuntos) la cuelga de la mano derecha. La inclinación en reposo se calcula para que al CAMINAR quede vertical.  → modelos/guardia_vara.glb"""
import json, math, os, struct, sys
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); Q = sys.argv[1] if len(sys.argv) > 1 else "guardia"      # guardia | raene (ella la sostiene parada, antes de entregarla)
F, O, ANIM = {"guardia": (A + "/modelos/guardia_botas.glb", A + "/modelos/guardia_vara.glb", "Walk ("), "raene": ("E:/FabricaAnimaciones/wowexport/npc_ok/pv_raene.glb", A + "/modelos/raene_vara.glb", "Stand (")}[Q]
b = open(F, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); m = struct.unpack("<I", b[20 + n:24 + n])[0]; bn = bytearray(b[28 + n:28 + n + m])


def lee(i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; k = {"SCALAR": 1, "VEC3": 3, "VEC4": 4, "MAT4": 16}[a["type"]]
    t = {5126: np.float32, 5122: np.int16}[a["componentType"]]; x = np.frombuffer(bytes(bn), t, a["count"] * k, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k).astype(float)
    return x / 32767 if t is np.int16 else x


def rot(q):
    x, y, z, w = np.array(q) / np.linalg.norm(q)
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


padre = {h: i for i, x in enumerate(j["nodes"]) for h in x.get("children", [])}
mano = next(i for i, x in enumerate(j["nodes"]) if x.get("name") in ("bone_HandR", "HandR"))
def mundo(pose):
    R, i = np.eye(3), mano
    while i is not None:
        R = rot(pose.get(i, j["nodes"][i].get("rotation", [0, 0, 0, 1]))) @ R; i = padre.get(i)
    return R


W0 = mundo({}); an = next(x for x in j["animations"] if x["name"].startswith(ANIM)); S = {}
for c in an["channels"]:
    if c["target"]["path"] == "rotation": s = an["samplers"][c["sampler"]]; S[c["target"]["node"]] = (lee(s["input"])[:, 0], lee(s["output"]))
dur = max(t[-1] for t, _ in S.values()); quiere = np.array([.20, .98, 0]); d = np.zeros(3); res = []
for t in np.linspace(0, dur, 24, endpoint=False):
    M = mundo({i: q[np.abs(ts - t).argmin()] for i, (ts, q) in S.items()}) @ W0.T; res.append(M); d += M.T @ quiere
d /= np.linalg.norm(d); inc = [math.degrees(math.acos(np.clip((M @ d)[1], -1, 1))) for M in res]
print("vara en reposo", d.round(2), "· caminando se aparta de la vertical entre", round(min(inc)), "y", round(max(inc)), "grados")
# geometría: palo torneado, dos anillos de bronce, garra y cristal (eje local +Y; origen = la mano)
def torno(perfil, lados=14):
    V, I = [], []
    for r_, y in perfil: V += [[r_ * math.cos(k / lados * 2 * math.pi), y, r_ * math.sin(k / lados * 2 * math.pi)] for k in range(lados)]
    for a in range(len(perfil) - 1):
        for k in range(lados): p, q = a * lados + k, a * lados + (k + 1) % lados; I += [p, p + lados, q, q, p + lados, q + lados]
    return np.array(V, "f4"), np.array(I, "u2")
LO, HI = -1.02, .74
piezas = [(torno([(.001, LO), (.020, LO), (.026, LO + .1), (.024, -.4), (.028, -.1), (.026, .1), (.024, .4), (.030, HI - .08), (.036, HI), (.001, HI)]), [.24, .13, .06], [0, 0, 0], .85),
          (torno([(.001, HI - .12), (.044, HI - .12), (.048, HI - .09), (.044, HI - .06), (.034, HI - .05), (.050, HI + .02), (.070, HI + .08), (.055, HI + .10), (.001, HI + .03)]), [.62, .42, .16], [0, 0, 0], .4),
          (torno([(.001, HI + .02), (.058, HI + .12), (.050, HI + .20), (.001, HI + .32)], 6), [.35, .85, .45], [.18, .95, .40], .15)]
X = np.cross(d, [0, 0, 1.]); X /= np.linalg.norm(X); Z = np.cross(X, d); B = np.stack([X, d, Z], 1)
prims = []
def mete(x, target):
    while len(bn) % 4: bn.append(0)
    j["bufferViews"].append(dict(buffer=0, byteOffset=len(bn), byteLength=x.nbytes, target=target)); bn.extend(x.tobytes()); return len(j["bufferViews"]) - 1
for (V, I), co, em, ru in piezas:
    V = (V @ B.T).astype("f4"); N = np.zeros_like(V); T = I.reshape(-1, 3); f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])
    for k in range(3): np.add.at(N, T[:, k], f)
    N = (N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)).astype("f4")
    j["accessors"] += [dict(bufferView=mete(V, 34962), componentType=5126, count=len(V), type="VEC3", min=V.min(0).tolist(), max=V.max(0).tolist()), dict(bufferView=mete(N, 34962), componentType=5126, count=len(N), type="VEC3"), dict(bufferView=mete(I, 34963), componentType=5123, count=len(I), type="SCALAR")]
    q = len(j["accessors"]); j["materials"].append(dict(name="vara", doubleSided=True, emissiveFactor=em, pbrMetallicRoughness=dict(baseColorFactor=[*co, 1], metallicFactor=0, roughnessFactor=ru))); prims.append(dict(attributes=dict(POSITION=q - 3, NORMAL=q - 2), indices=q - 1, material=len(j["materials"]) - 1))
for k, p in enumerate(prims):                                  # una malla por pieza: el motor cuelga mallas, no grupos
    j["meshes"].append(dict(primitives=[p])); j["nodes"].append(dict(name=f"Main-hand_vara_{k}", mesh=len(j["meshes"]) - 1)); j["nodes"][0].setdefault("children", []).append(len(j["nodes"]) - 1)
while len(bn) % 4: bn.append(0)
j["buffers"][0]["byteLength"] = len(bn); c = json.dumps(j, separators=(",", ":")).encode(); c += b" " * (-len(c) % 4)
open(O, "wb").write(b[:8] + struct.pack("<I", 28 + len(c) + len(bn)) + struct.pack("<I", len(c)) + b"JSON" + c + struct.pack("<I", len(bn)) + b"BIN\0" + bytes(bn)); print(O, os.path.getsize(O) // 1024, "KB")

# la vara sola, de pie: para cuando pasa de Raene al jugador
k = dict(asset=dict(version="2.0"), scene=0, scenes=[dict(nodes=list(range(len(piezas))))], nodes=[], meshes=[], materials=[], accessors=[], bufferViews=[], buffers=[{}]); bn = bytearray(); j = k
for i, ((V, I), co, em, ru) in enumerate(piezas):
    T = I.reshape(-1, 3); N = np.zeros_like(V); f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])
    for q in range(3): np.add.at(N, T[:, q], f)
    N = (N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)).astype("f4")
    k["accessors"] += [dict(bufferView=mete(V, 34962), componentType=5126, count=len(V), type="VEC3", min=V.min(0).tolist(), max=V.max(0).tolist()), dict(bufferView=mete(N, 34962), componentType=5126, count=len(N), type="VEC3"), dict(bufferView=mete(I, 34963), componentType=5123, count=len(I), type="SCALAR")]
    k["materials"].append(dict(name="vara", doubleSided=True, emissiveFactor=em, pbrMetallicRoughness=dict(baseColorFactor=[*co, 1], metallicFactor=0, roughnessFactor=ru)))
    k["meshes"].append(dict(primitives=[dict(attributes=dict(POSITION=3 * i, NORMAL=3 * i + 1), indices=3 * i + 2, material=i)])); k["nodes"].append(dict(name=f"vara_{i}", mesh=i))
while len(bn) % 4: bn.append(0)
k["buffers"][0]["byteLength"] = len(bn); c = json.dumps(k, separators=(",", ":")).encode(); c += b" " * (-len(c) % 4); O2 = os.path.join(A, "modelos/vara_dartol.glb")
open(O2, "wb").write(b[:8] + struct.pack("<I", 28 + len(c) + len(bn)) + struct.pack("<I", len(c)) + b"JSON" + c + struct.pack("<I", len(bn)) + b"BIN\0" + bytes(bn)); print(O2)
