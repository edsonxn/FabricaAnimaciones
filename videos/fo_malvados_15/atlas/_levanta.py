# -*- coding: utf-8 -*-
"""28-dic (revisor T5): el «alza» del juego (1hmaimup) solo levanta la CARA. Clip «levanta» hecho aquí por CPU: la tubería sube por encima de la cabeza, aguanta y amaga dos veces
(nadie le pega a nadie a cuadro). Se repite tras personas.py.   python -X utf8 _levanta.py"""
import json, math, os, struct, numpy as np
from _pose import M, K
f = K + "/vivo_recluta.glb"; m = M(f); J = m.J; J["animations"] = [a for a in J["animations"] if a["name"] != "levanta"]; B = bytearray(m.B)
N = {d.get("name"): i for i, d in enumerate(J["nodes"])}; U, F_, H = (N[f"Bip01 R {x}"] for x in ("UpperArm", "Forearm", "Hand")); PAD = {c: i for i, d in enumerate(J["nodes"]) for c in d.get("children", [])}
nz = lambda v: v / np.linalg.norm(v)
def q2(R):
    w = math.sqrt(max(0, 1 + R[0, 0] + R[1, 1] + R[2, 2])) / 2
    if w > 1e-3: return np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1], 4 * w * w]) / (4 * w)
    v = np.linalg.eigh(R + R.T)[1][:, -1]; return np.r_[v, 0]
def gira(a, b):
    a, b = nz(a), nz(b); v = np.cross(a, b); c = a @ b; X = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + X + X @ X / (1 + c)
def rot(G): return G[:3, :3] / np.linalg.norm(G[:3, :3], axis=0)
G = m.mundo("quieto", 0); P0 = m._P; ad = nz(np.array([1, 0, 1.]) * (G[N["Bip01 R Toe0"]][:3, 3] - G[N["Bip01 R Foot"]][:3, 3])); der = nz(np.array([1, 0, 1.]) * (G[U][:3, 3] - G[N["Bip01 L UpperArm"]][:3, 3])); arr = np.array([0, 1., 0])
def pose(k):                                   # k: 0 = brazo abajo … 1 = tubería en alto
    du0, df0 = G[F_][:3, 3] - G[U][:3, 3], G[H][:3, 3] - G[F_][:3, 3]
    mez = lambda a, b, c: nz(nz(a) * (1 - k) ** 2 + 2 * k * (1 - k) * c + k * k * b)
    du = mez(du0, .72 * arr + .42 * der + .45 * ad, .8 * ad + .6 * der); df = mez(df0, .93 * arr - .16 * der - .10 * ad, ad + .35 * arr)
    Ru = gira(du0, du) @ rot(G[U]); lu = rot(G[PAD[U]]).T @ Ru; Rf0 = Ru @ rot(G[U]).T @ rot(G[F_]); Rf = gira(Ru @ rot(G[U]).T @ df0, df) @ Rf0; return q2(lu), q2(Ru.T @ Rf)
T = np.round(np.arange(0, 2.41, 1 / 30), 4); su = lambda x: (lambda c: c * c * (3 - 2 * c))(min(1, max(0, x)))
Kk = [su(t / .38) - .30 * su((t - .75) / .12) + .30 * su((t - .95) / .25) - .30 * su((t - 1.5) / .12) + .30 * su((t - 1.7) / .25) for t in T]; S = [pose(k) for k in Kk]
def mete(V, tipo):
    V = np.asarray(V, np.float32); B.extend(b"\0" * (-len(B) % 4)); J["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=V.nbytes)); B.extend(V.tobytes()); a = dict(bufferView=len(J["bufferViews"]) - 1, componentType=5126, count=len(V), type=tipo)
    if tipo == "SCALAR": a.update(min=[float(V.min())], max=[float(V.max())])
    J["accessors"].append(a); return len(J["accessors"]) - 1
ti = mete(T.reshape(-1, 1), "SCALAR"); sm, ch = [], []; base = next(a for a in J["animations"] if a["name"] == "quieto")
for c in base["channels"]:
    n, p = c["target"]["node"], c["target"]["path"]; k = {U: 0, F_: 1}.get(n) if p == "rotation" else None
    V = np.repeat(P0[n][p][None], len(T), 0) if k is None else np.array([s[k] for s in S])
    if p == "rotation":
        for i in range(1, len(V)):
            if V[i] @ V[i - 1] < 0: V[i] = -V[i]
    sm.append(dict(input=ti, output=mete(V, "VEC4" if p == "rotation" else "VEC3"), interpolation="LINEAR")); ch.append(dict(sampler=len(sm) - 1, target=dict(c["target"])))
J["animations"].append(dict(name="levanta", samplers=sm, channels=ch)); B.extend(b"\0" * (-len(B) % 4)); J["buffers"][0]["byteLength"] = len(B); s = json.dumps(J, separators=(",", ":")).encode(); s += b" " * (-len(s) % 4)
open(f + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(s) + len(B)) + struct.pack("<I4s", len(s), b"JSON") + s + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)); os.replace(f + ".tmp", f); print("levanta", len(ch))
