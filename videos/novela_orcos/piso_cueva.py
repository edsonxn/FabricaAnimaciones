# -*- coding: utf-8 -*-
"""Altura del piso de una pieza del set/ puesta en el lugar: piso("boca", (cx, y0, cz), giro) → f(x, z, tope) = lo más alto por debajo de tope, o None"""
import trimesh, numpy as np, math
def piso(n, pos, giro=0, esc=1):
    m = trimesh.load(f"set/o_{n}.glb").to_geometry(); T = m.triangles * esc; c, s = math.cos(math.radians(giro)), math.sin(math.radians(giro)); T = np.stack([T[..., 0] * c + T[..., 2] * s, T[..., 1], -T[..., 0] * s + T[..., 2] * c], -1) + np.array(pos)
    a, b, d = T[:, 0], T[:, 1], T[:, 2]; D = (b[:, 2] - d[:, 2]) * (a[:, 0] - d[:, 0]) + (d[:, 0] - b[:, 0]) * (a[:, 2] - d[:, 2]); D = np.where(abs(D) < 1e-9, 1e-9, D)
    def f(x, z, tope=1e9):
        u = ((b[:, 2] - d[:, 2]) * (x - d[:, 0]) + (d[:, 0] - b[:, 0]) * (z - d[:, 2])) / D; v = ((d[:, 2] - a[:, 2]) * (x - d[:, 0]) + (a[:, 0] - d[:, 0]) * (z - d[:, 2])) / D; k = (u >= 0) & (v >= 0) & (u + v <= 1); y = (u * a[:, 1] + v * b[:, 1] + (1 - u - v) * d[:, 1])[k]; y = y[y < tope]; return float(y.max()) if len(y) else None
    return f
