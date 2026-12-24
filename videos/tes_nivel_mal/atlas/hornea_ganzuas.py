"""ganzua_ojo (la del minijuego, con la PUNTA en el centro de su caja: gira alrededor del ojo de la cerradura) y ganzua_rota (partida en dos)"""
import json, struct, sys, numpy as np
src = open("C:/FabricaAnimaciones/videos/tes_nivel_mal/atlas/mira_pose.py", encoding="utf8").read().split("fig, ax")[0]
MT = "C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_tes/"
def carga(n):
    sys.argv = ["x", "o", n]; d = {}; exec(src, d); return d
def rot(a, eje):
    c, s = np.cos(np.radians(a)), np.sin(np.radians(a)); return np.array({"y": [[c, 0, s], [0, 1, 0], [-s, 0, c]], "x": [[1, 0, 0], [0, c, -s], [0, s, c]]}[eje])
def guarda(d, n, F):
    j, B = json.loads(json.dumps(d["j"])), bytearray(d["B"]); g = d["pose"](0); P = []
    for i, nd in enumerate(j["nodes"]):
        if "mesh" in nd:
            for p in j["meshes"][nd["mesh"]]["primitives"]:
                M = g(i); v = d["acc"](p["attributes"]["POSITION"]); v = v @ M[:3, :3].T + M[:3, 3]; q = d["acc"](p["attributes"]["NORMAL"]) @ np.linalg.inv(M[:3, :3]); P.append((p, v, q, d["acc"](p["indices"]).astype(int).reshape(-1, 3)))
    caja = F(P)
    def mete(a, tipo, comp, obj):
        while len(B) % 4: B.append(0)
        j["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=a.nbytes)); B.extend(a.tobytes())
        r = dict(bufferView=len(j["bufferViews"]) - 1, componentType=comp, count=len(a), type=tipo)
        if obj: r.update(min=a.min(0).tolist(), max=a.max(0).tolist())
        j["accessors"].append(r); return len(j["accessors"]) - 1
    for p, v, q, f in P:
        q = q / np.maximum(np.linalg.norm(q, axis=1, keepdims=True), 1e-9)
        p["attributes"]["POSITION"] = mete(v.astype("<f4"), "VEC3", 5126, True)
        if caja is not None: j["accessors"][-1].update(min=(-caja).tolist(), max=caja.tolist())      # three.js toma la caja de aquí: queda centrada en la punta
        p["attributes"]["NORMAL"] = mete(q.astype("<f4"), "VEC3", 5126, False); p["indices"] = mete(f.astype("<u4").ravel(), "SCALAR", 5125, False)
    for nd in j["nodes"]:
        for k in ("translation", "rotation", "scale", "matrix"): nd.pop(k, None)
    while len(B) % 4: B.append(0)
    j["buffers"][0]["byteLength"] = len(B); s = json.dumps(j).encode(); s += b" " * (-len(s) % 4)
    open(MT + n + ".glb", "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(s) + len(B)) + struct.pack("<I4s", len(s), b"JSON") + s + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)); print(n, len(B) // 1024, "KB")
def ojo(P):
    T = np.vstack([v for _, v, _, _ in P]); z = T[:, 2]; punta = T[z < z.min() + 4].mean(0); cab = T[z > z.max() - 6].mean(0); e = cab - punta; e /= np.linalg.norm(e); t = np.array([.62, -.42, .66]); t /= np.linalg.norm(t)
    w = np.cross(e, t); c = e @ t; K = np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]]); R = np.eye(3) + K + K @ K / (1 + c)
    for i, (p, v, q, f) in enumerate(P): P[i] = (p, (v - punta) @ R.T, q @ R.T, f)
    return np.abs(np.vstack([v for _, v, _, _ in P])).max(0)
def rota(P):
    for i, (p, v, q, f) in enumerate(P):
        v = v * [1, .9, .9]; izq = v[:, 0] < -.5; f = f[(izq[f].sum(1) % 3) == 0]; R1, R2 = rot(24, "y"), rot(-32, "y")
        v2 = np.where(izq[:, None], v @ R1.T + [-1.4, 0, 1.6], v @ R2.T + [1.6, 0, 2.2]); P[i] = (p, v2, np.where(izq[:, None], q @ R1.T, q @ R2.T), f)
d = carga("ganzua_ui"); guarda(d, "ganzua_ojo", ojo)
guarda(carga("ganzua"), "ganzua_rota", rota)
