"""_llama_alto.py [arriba afuera] (grados; 50 30): a vivo_gibson.glb le agrega el clip «llama_alto»: cuerpo y cabeza de `quieto` (erguida, mirando al frente) + el brazo que llama de `llama2`, levantado y abierto (rev. 31-dic: con beckoningtochild salía encorvada y sin cara)."""
import json, os, struct, sys, numpy as np
f = "C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_fo/vivo_gibson.glb"; G, G2 = (float(x) for x in (sys.argv[1:3] + ["50", "30"][len(sys.argv[1:3]):]))
b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; J = json.loads(b[20:20 + n]); B = bytearray(b[28 + n:]); J["animations"] = [a for a in J["animations"] if a["name"] != "llama_alto"]
def lee(i):
    a = J["accessors"][i]; v = J["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); k = {"SCALAR": 1, "VEC3": 3, "VEC4": 4}[a["type"]]
    return np.frombuffer(bytes(B[o:o + a["count"] * k * 4]), np.float32).reshape(-1, k)
def mete(x, tipo):
    while len(B) % 4: B.append(0)
    J["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=x.nbytes)); B.extend(x.astype(np.float32).tobytes())
    J["accessors"].append(dict(bufferView=len(J["bufferViews"]) - 1, componentType=5126, count=len(x), type=tipo, **(dict(min=[float(x.min())], max=[float(x.max())]) if tipo == "SCALAR" else {}))); return len(J["accessors"]) - 1
A = {a["name"]: a for a in J["animations"]}; N = J["nodes"]
def pistas(a): return {(N[c["target"]["node"]]["name"], c["target"]["path"]): (lee(a["samplers"][c["sampler"]]["input"])[:, 0], lee(a["samplers"][c["sampler"]]["output"]), c["target"]["node"]) for c in a["channels"]}
Q, L = pistas(A["quieto"]), pistas(A["llama2"]); mov = {l: np.ptp(L[(f"Bip01 {l} Forearm", "rotation")][1], axis=0).sum() for l in "LR"}; lado = max(mov, key=mov.get); print("brazo que llama:", lado, mov)
dur = max(t[-1] for t, _, _ in L.values()); T = np.arange(0, dur + 1e-4, 1 / 30); dq = max(t[-1] for t, _, _ in Q.values()); it = mete(T.astype(np.float32), "SCALAR"); an = dict(name="llama_alto", samplers=[], channels=[])
brazo = lambda h: h.startswith(f"Bip01 {lado} ") and not any(x in h for x in ("Thigh", "Calf", "Foot", "Toe")) or h == f"Bip01 {lado}UpArmTwistBone" or h == f"Bip01 {lado}UpArmTwistBone"
# matriz de cada hueso en reposo de quieto, para girar el hombro en el eje del MUNDO
padre = {c: i for i, x in enumerate(N) for c in x.get("children", [])}
def qm(q): x, y, z, w = q; return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
def mul(a, b): ax, ay, az, aw = a; bx, by, bz, bw = b; return np.array([aw*bx+ax*bw+ay*bz-az*by, aw*by-ax*bz+ay*bw+az*bx, aw*bz+ax*by-ay*bx+az*bw, aw*bw-ax*bx-ay*by-az*bz])
def mundo(i):
    R = np.eye(3)
    while i is not None:
        h = N[i].get("name"); q = Q[(h, "rotation")][1][0] if (h, "rotation") in Q else N[i].get("rotation", [0, 0, 0, 1]); R = qm(q) @ R; i = padre.get(i)
    return R
hu = f"Bip01 {lado} UpperArm"; ih = Q[(hu, "rotation")][2]; RP = mundo(padre[ih]); eg = lambda e, a: np.append(RP.T @ np.array(e, float) * np.sin(np.radians(a) / 2), np.cos(np.radians(a) / 2)); giro = mul(eg([0, 0, 1], G2), eg([1, 0, 0], G))      # G = arriba, G2 = hacia afuera
for (h, p), (tq, vq, nd) in Q.items():
    if brazo(h): t0, v0, _ = L[(h, p)]; tt = np.clip(T, 0, t0[-1])
    else: t0, v0 = tq, vq; tt = np.abs((T + dq) % (2 * dq) - dq)
    if p == "rotation":
        v0 = v0.copy()
        for i in range(1, len(v0)):
            if v0[i] @ v0[i - 1] < 0: v0[i] *= -1
    v = np.column_stack([np.interp(tt, t0, v0[:, k]) for k in range(v0.shape[1])])
    if p == "rotation": v /= np.linalg.norm(v, axis=1, keepdims=True)
    if h == hu and p == "rotation" and G: v = np.array([mul(giro, x) for x in v])
    an["samplers"].append(dict(input=it, output=mete(v, "VEC4" if v.shape[1] == 4 else "VEC3"), interpolation="LINEAR")); an["channels"].append(dict(sampler=len(an["samplers"]) - 1, target=dict(node=nd, path=p)))
J["animations"].append(an); J["buffers"][0]["byteLength"] = len(B)
while len(B) % 4: B.append(0)
j = json.dumps(J, separators=(",", ":"), ensure_ascii=False).encode(); j += b" " * (-len(j) % 4)
open(f + ".tmp", "wb").write(b[:8] + struct.pack("<I", 28 + len(j) + len(B)) + struct.pack("<I", len(j)) + b"JSON" + j + struct.pack("<I", len(B)) + b"BIN\0" + bytes(B)); os.replace(f + ".tmp", f); print("llama_alto", round(float(dur), 2), "s")
