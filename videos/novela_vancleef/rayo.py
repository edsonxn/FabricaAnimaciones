# -*- coding: utf-8 -*-
"""¿Qué hay en ese punto de la pantalla? python rayo.py <escena> <t rel> <x 0-1> <y 0-1>: primeras superficies del set que toca el rayo (nodo, punto en yd). Usa la cámara medida por cuerpos.py/lente."""
import sys, json, math, numpy as np, trimesh
def hits(glbs, o, d, n=6):
    r = []
    for g in glbs:
        s = trimesh.load(g, process=False)
        for nn in s.graph.nodes_geometry:
            M, gg = s.graph[nn]; m = s.geometry[gg]; T = (np.c_[m.vertices, np.ones(len(m.vertices))] @ M.T)[:, :3][m.faces]; e1, e2 = T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]; h = np.cross(d, e2); a = (e1 * h).sum(1); ok = abs(a) > 1e-9; a[~ok] = 1; q = o - T[:, 0]; u = (q * h).sum(1) / a; k = np.cross(q, e1); v = (d * k).sum(1) / a; t = (e2 * k).sum(1) / a; I = np.where(ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > .05))[0]
            for i in I: r.append((round(float(t[i]), 2), nn, gg, [round(float(x), 2) for x in o + d * t[i]]))
    return sorted(r)[:n]
if __name__ == "__main__":
    C, M, fov, x, y = json.loads(sys.argv[1]), json.loads(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]); C, M = map(np.array, (C, M)); f = M - C; f = f / np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); k = math.tan(math.radians(fov / 2)); d = f + r * (2 * x - 1) * k * 16 / 9 + u * (1 - 2 * y) * k; d /= np.linalg.norm(d)
    for h in hits(sys.argv[6:], C.astype(float), d): print(h)
