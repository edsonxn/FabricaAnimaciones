"""dibuja un .glb con piel en ciertos instantes del clip (numpy + matplotlib, sin GPU): python mira_pose.py salida.png modelo t1 t2 …"""
import sys, json, struct, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
out, mod, *ts = sys.argv[1:]; b = open(f"C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_tes/{mod}.glb", "rb").read()
L = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20+L]); B = b[28+L:]
DT = {5126: "f4", 5123: "u2", 5125: "u4", 5121: "u1"}; NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}
def acc(i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); n = NC[a["type"]]; d = np.dtype(DT[a["componentType"]])
    st = v.get("byteStride", 0) or n * d.itemsize
    return np.ndarray((a["count"], n), d, B, o, (st, d.itemsize)).astype(float)
def mat(t, q, s):
    x, y, z, w = q; R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]); M = np.eye(4); M[:3, :3] = R * np.array(s); M[:3, 3] = t; return M
N = j["nodes"]; pad = {c: i for i, n in enumerate(N) for c in n.get("children", [])}; an = (j.get("animations") or [None])[0]
def pose(t):
    P = [dict(translation=n.get("translation", [0, 0, 0]), rotation=n.get("rotation", [0, 0, 0, 1]), scale=n.get("scale", [1, 1, 1])) for n in N]
    if an:
        for c in an["channels"]:
            s = an["samplers"][c["sampler"]]; k = acc(s["input"])[:, 0]; v = acc(s["output"]); i = min(np.searchsorted(k, t), len(k)-1); P[c["target"]["node"]][c["target"]["path"]] = v[i]
    L_ = [mat(p["translation"], p["rotation"], p["scale"]) for p in P]
    def g(i): return (g(pad[i]) if i in pad else np.eye(4)) @ L_[i]
    return g
fig, ax = plt.subplots(3, max(len(ts), 1), figsize=(12, 24), squeeze=False); col = plt.cm.tab20.colors
for q, t in enumerate(ts):
    g = pose(float(t)); k = 0
    for i, n in enumerate(N):
        if "mesh" not in n: continue
        for p in j["meshes"][n["mesh"]]["primitives"]:
            v = acc(p["attributes"]["POSITION"]); v = np.c_[v, np.ones(len(v))]
            if "skin" in n:
                sk = j["skins"][n["skin"]]; ib = acc(sk["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1); M = np.array([g(a) @ ib[m] for m, a in enumerate(sk["joints"])])
                J = acc(p["attributes"]["JOINTS_0"]).astype(int); W = acc(p["attributes"]["WEIGHTS_0"]); W = W / W.sum(1, keepdims=True); w = np.einsum("vk,vkab,vb->va", W, M[J], v)
            else: w = v @ g(i).T
            nm = j["meshes"][n["mesh"]]["name"]
            for f, (a, c) in enumerate(((0, 1), (2, 1), (0, 2))): ax[f][q].scatter(w[:, a], w[:, c], s=1.2, color=col[k % 20], label=nm)
            k += 1
    for f in (0, 1, 2): ax[f][q].set_aspect("equal"); ax[f][q].set_title(f"{mod} t={t} {'frente x-y' if f == 0 else 'lado z-y'}")
ax[0][0].legend(markerscale=6, fontsize=7); plt.tight_layout(); plt.savefig(out, dpi=60)
