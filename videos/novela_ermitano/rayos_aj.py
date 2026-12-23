# -*- coding: utf-8 -*-
"""qué hay en cada punto del encuadre: python rayos_aj.py <set.glb> <toma> <segundo> → rejilla de (x, y, z) que ve esa cámara"""
import sys, math, numpy as np
from cam_aj import camaras
from viste import piezas
def rejilla(glb, toma, t, nx=9, ny=5, T=None):
    c = min(camaras(toma), key=lambda c: abs(c["t"] - t)); T = np.concatenate([p[0][p[3].reshape(-1, 3)] for p in piezas(glb, r"suelo_|web")]) if T is None else T; o = np.array(c["cam"], float); f = np.array(c["mira"], float) - o; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); h = math.tan(math.radians(c["fov"] / 2)); G = []
    e1, e2, s = T[:, 1] - T[:, 0], T[:, 2] - T[:, 0], o - T[:, 0]; q = np.cross(s, e1)
    for j in range(ny):
        L = []
        for i in range(nx):
            a, b = (i / (nx - 1) * 2 - 1) * .96, (1 - j / (ny - 1) * 2) * .94; d = f + r * a * h * 16 / 9 + u * b * h; k = np.cross(d, e2); de = (e1 * k).sum(1); ok = np.abs(de) > 1e-9; v = 1 / np.where(ok, de, 1); U = v * (s * k).sum(1); V = v * (q @ d); D = v * (e2 * q).sum(1); m = ok & (U >= 0) & (V >= 0) & (U + V <= 1) & (D > .05); L.append(o + d * D[m].min() if m.any() else None)
        G.append(L)
    return c, G
if __name__ == "__main__":
    c, G = rejilla(sys.argv[1], sys.argv[2], float(sys.argv[3])); print(sys.argv[2], sys.argv[3], c["foco"], np.round(c["cam"], 1), "fov", round(c["fov"]), "gente", [(g[0], np.round(g[1], 1).tolist()) for g in c["gente"]])
    for L in G: print(" ".join("%5.1f,%4.1f,%5.1f" % (p[0], p[1], p[2]) if p is not None else "        cielo   " for p in L))
