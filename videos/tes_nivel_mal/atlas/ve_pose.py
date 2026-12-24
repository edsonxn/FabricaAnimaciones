"""vista previa SÓLIDA (sombreada, con profundidad) de un .glb con piel en varios instantes, sin GPU:
  python ve_pose.py salida.png modelo.glb|nombre giro incl t1 t2 …      giro = el de la toma (M3 giro − giro de cámara), incl = grados que mira hacia abajo"""
import sys, os, numpy as np
from PIL import Image, ImageDraw
AQ = "C:/FabricaAnimaciones/videos/tes_nivel_mal/atlas/"
out, mod, giro, incl, *ts = sys.argv[1:]; giro, incl = np.radians(float(giro)), np.radians(float(incl))
src = open(AQ + "mira_pose.py", encoding="utf8").read().split("fig, ax")[0].replace("matplotlib.use(\"Agg\"); import matplotlib.pyplot as plt", "")
sys.argv = ["x", out, mod, *ts]
if mod.endswith(".glb"): src = src.replace('f"C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_tes/{mod}.glb"', "mod")
exec(src)
S = 620; hojas = []; caja = None
cy, sy, ci, si = np.cos(giro), np.sin(giro), np.cos(incl), np.sin(incl)
RY = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]); RX = np.array([[1, 0, 0], [0, ci, -si], [0, si, ci]]); R = RX @ RY
def tris(t):
    g = pose(float(t)); T = []
    for i, n in enumerate(N):
        if "mesh" not in n: continue
        for p in j["meshes"][n["mesh"]]["primitives"]:
            v = acc(p["attributes"]["POSITION"]); v = np.c_[v, np.ones(len(v))]
            if "skin" in n:
                sk = j["skins"][n["skin"]]; ib = acc(sk["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1); M = np.array([g(a) @ ib[m] for m, a in enumerate(sk["joints"])])
                J = acc(p["attributes"]["JOINTS_0"]).astype(int); W = acc(p["attributes"]["WEIGHTS_0"]); W = W / W.sum(1, keepdims=True); w = np.einsum("vk,vkab,vb->va", W, M[J], v)
            else: w = v @ g(i).T
            f = acc(p["indices"]).astype(int).reshape(-1, 3); nm = j["meshes"][n["mesh"]]["name"].lower()
            T.append((w[:, :3][f], (214, 178, 120) if "club" in nm else (120, 96, 80) if "hair" in nm else (170, 168, 176)))
    return T
for t in ts:
    T = tris(t)
    if caja is None:
        c = np.vstack([a.reshape(-1, 3) for a, q in T]); H = np.ptp(c[:, 1]); pie = c[c[:, 1] < c[:, 1].min() + .04 * H].mean(0); H = 1.0 * H; caja = 1
        H0 = np.ptp(np.vstack([a.reshape(-1, 3) for a, q in T if q[0] != 214])[:, 1])
    im = np.zeros((S, S, 3)) + 235; Z = np.full((S, S), -1e9); esc = S * .52 / H0; L = np.array([-.35, .7, .62]); L = L / np.linalg.norm(L)
    for a, q in T:
        w = (a - pie) @ R.T; nn = np.cross(w[:, 1] - w[:, 0], w[:, 2] - w[:, 0]); nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9; nn[nn[:, 2] < 0] *= -1
        luz = .3 + .7 * np.clip(nn @ L, 0, 1); X = S * .38 + w[:, :, 0] * esc; Y = S * .93 - w[:, :, 1] * esc
        for k in range(len(w)):
            x, y = X[k], Y[k]; x0, x1, y0, y1 = max(0, int(x.min())), min(S - 1, int(x.max()) + 1), max(0, int(y.min())), min(S - 1, int(y.max()) + 1)
            if x1 < x0 or y1 < y0: continue
            d = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
            if abs(d) < 1e-9: continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
            A = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / d; B_ = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / d; C = 1 - A - B_
            z = A * w[k, 0, 2] + B_ * w[k, 1, 2] + C * w[k, 2, 2]; m = (A >= -.01) & (B_ >= -.01) & (C >= -.01) & (z > Z[y0:y1 + 1, x0:x1 + 1])
            Z[y0:y1 + 1, x0:x1 + 1][m] = z[m]; im[y0:y1 + 1, x0:x1 + 1][m] = np.array(q) * luz[k]
    I = Image.fromarray(im.astype("uint8")); ImageDraw.Draw(I).text((8, 6), f"t={t}", fill=(200, 0, 0)); hojas.append(I)
k = min(4, len(hojas)); o = Image.new("RGB", (S * k, S * ((len(hojas) - 1) // k + 1)))
for i, I in enumerate(hojas): o.paste(I, (S * (i % k), S * (i // k)))
o.save(out); print(o.size)
