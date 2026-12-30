# -*- coding: utf-8 -*-
"""KIT RUNA · vista previa por CPU (sin GPU ni turno): pinta geo.bin con una luz simple para revisar formas y encuadre.
  python -X utf8 nucleo/atlas3d/runa/previa.py <carpeta> <salida.jpg> x,y,z(mira) dist incl giro fov [otra vista …] (mismas cámaras que `cs` de tomas.py)"""
import json, math, os, sys
import cv2, numpy as np
from numba import njit, prange
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texturas_runa import SAL
FIJO = dict(cera=(210, 190, 150), carbon=(22, 18, 16), alfombra=(110, 40, 26), pintura=(120, 80, 40), mesa=(110, 80, 50), vidrio=(60, 80, 100), follaje=(90, 90, 40))


@njit
def pinta(X, Y, Z, F, zb, ib, ba):
    H, W = zb.shape
    for t in range(len(F)):
        a, b, c = F[t]; za, zc, zd = Z[a], Z[b], Z[c]
        if za < .05 or zc < .05 or zd < .05: continue
        x0, y0, x1, y1, x2, y2 = X[a], Y[a], X[b], Y[b], X[c], Y[c]; ar = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if ar == 0: continue
        for y in range(max(0, int(min(y0, y1, y2))), min(H, int(max(y0, y1, y2)) + 2)):
            for x in range(max(0, int(min(x0, x1, x2))), min(W, int(max(x0, x1, x2)) + 2)):
                u = ((x - x0) * (y2 - y0) - (x2 - x0) * (y - y0)) / ar; v = ((x1 - x0) * (y - y0) - (x - x0) * (y1 - y0)) / ar
                if u < 0 or v < 0 or u + v > 1: continue
                iz = (1 - u - v) / za + u / zc + v / zd
                if iz > zb[y, x]: zb[y, x] = iz; ib[y, x] = t; ba[y, x, 0] = u / zc / iz; ba[y, x, 1] = v / zd / iz


def lee(car, n="geo"):
    J = json.load(open(os.path.join(car, n + ".json"))); b = open(os.path.join(car, n + ".bin"), "rb").read(); nv, ni = J["nv"], J["ni"]; o = 0; R = []
    for d, k in (("<f4", 3), ("<f4", 3), ("<f4", 2), ("<f4", 2), ("u1", 4)): c = nv * k; R.append(np.frombuffer(b, d, c, o).reshape(nv, k)); o += c * np.dtype(d).itemsize
    return J, *R, np.frombuffer(b, "<u4", ni, o).reshape(-1, 3)


def vista(G, mira, dist, incl, gi, fov, W=960, H=540):
    J, V, N, U, L, T, F = G; i, g = math.radians(incl), math.radians(gi); m = np.array(mira, float); ojo = m + dist * np.array([math.sin(g) * math.cos(i), math.sin(i), math.cos(g) * math.cos(i)]); f = (m - ojo) / np.linalg.norm(m - ojo); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); q = V - ojo; z = q @ f; k = H / 2 / math.tan(math.radians(fov) / 2); zz = np.where(z < .05, 1, z); X, Y = W / 2 + q @ r / zz * k, H / 2 - q @ u / zz * k
    zb, ib, ba = np.zeros((H, W)), np.full((H, W), -1, np.int64), np.zeros((H, W, 2)); pinta(X, Y, np.where(z < .05, 0, z), F.astype(np.int64), zb, ib, ba); ok = ib >= 0; t = F[ib.clip(0)]; w = np.dstack([1 - ba.sum(-1), ba]); I = lambda A: (A[t] * w[..., None]).sum(2); p, n, uv, ti = I(V), I(N), I(U), I(T[:, :3].astype(float)) / 127.5
    mat = np.zeros(len(F), int)
    for j, (_, a, c) in enumerate(J["grupos"]): mat[a // 3:(a + c) // 3] = j
    M = mat[ib.clip(0)]; c = np.zeros((H, W, 3)); nt = np.zeros((H, W, 3)); fn = np.cross(V[t[..., 1]] - V[t[..., 0]], V[t[..., 2]] - V[t[..., 0]]); fn /= np.linalg.norm(fn, axis=-1, keepdims=True) + 1e-9
    for j, (nm, *_) in enumerate(J["grupos"]):
        q = M == j; f_ = os.path.join(SAL, nm + "_c.jpg")
        if nm in FIJO or not os.path.exists(f_): c[q] = np.array(FIJO.get(nm, (150, 150, 150))) / 255; continue
        im = cv2.imread(f_)[..., ::-1]; im = cv2.resize(im, (512, 512), interpolation=cv2.INTER_AREA) / 255; c[q] = im[(-uv[q][:, 1] * 512).astype(int) % 512, (uv[q][:, 0] * 512).astype(int) % 512]
    n = n * .55 + fn * .45 * np.sign((n * fn).sum(-1, keepdims=True)); c = (c ** 2.2) * ti; E = 0
    for lp, lc, e in (((13.0, .9, .6), (1, .55, .28), 5), ((11.85, 1.0, .5), (1, .7, .4), .7), ((9.6, 2.2, -1.2), (.75, .85, 1), 3.2), ((-9., 1.8, 0), (1, .8, .6), 4), ((0, 2.3, 0), (1, .8, .45), 6)): d = np.array(lp) - p; l = np.linalg.norm(d, axis=-1, keepdims=True); E = E + np.clip((n * d / l).sum(-1, keepdims=True) * .85 + .15, 0, 1) / (l * l + .3) * np.array(lc) * e
    im = np.clip((c * (E + .10) * ok[..., None]) * 1.3, 0, 1) ** (1 / 2.2); dz = np.where(ok, 1 / np.maximum(zb, 1e-6), 50); im *= (1 - .35 * np.clip((cv2.GaussianBlur(np.minimum(dz, 50), (0, 0), 6) * 0 + np.minimum(dz, 50) - cv2.GaussianBlur(np.minimum(dz, 50), (0, 0), 6)) / .2, 0, 1))[..., None]; return (im[..., ::-1] * 255).astype(np.uint8)


if __name__ == "__main__":
    G = lee(sys.argv[1], *([os.environ["GEO"]] if "GEO" in os.environ else [])); a = sys.argv[3:]; H = [vista(G, [float(x) for x in a[i].split(",")], *[float(x) for x in a[i + 1:i + 5]]) for i in range(0, len(a), 5)]
    while len(H) % 2 and len(H) > 1: H.append(H[0] * 0)
    cv2.imwrite(sys.argv[2], np.vstack([np.hstack(H[i:i + 2]) for i in range(0, len(H), 2)]) if len(H) > 1 else H[0], [1, 90])
