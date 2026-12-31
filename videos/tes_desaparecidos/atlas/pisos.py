# -*- coding: utf-8 -*-
"""Altura del piso REAL de cada sala (s_*.glb) en una cuadrícula, para que nadie flote ni se hunda: H(sala, giro)(x, z) → altura en unidades del motor sobre el z=0 de la sala.
   Se mide con los triángulos que miran hacia arriba y quedan bajo `lim` (uj); caché en pruebas/_piso_<sala>.npz (se rehace si cambia el .glb)."""
import os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, os.path.join(RAIZ, "nucleo", "atlas3d", "bethesda"))
MT = os.path.join(RAIZ, "videos", "_kit_atlas3d", "modelos_tes"); K = .0148; PASO = 5.0; R = 1000
LIM = dict(cataratas=75, frostflow=40, alftand=45, skyborn=60, gato=170)


def _mapa(n):
    f = os.path.join(MT, f"s_d_{n}.glb"); q = os.path.join(AQUI, "pruebas", f"_piso_{n}.npz"); lim = LIM.get(n, 14)
    if os.path.exists(q) and os.path.getmtime(q) > os.path.getmtime(f):
        d = np.load(q)
        if int(d["lim"]) == lim: return d["h"]
    import actor as A
    j, acc, _ = A.lee(f); N = int(2 * R / PASO) + 1; h = np.full((N, N), -9999., np.float32)
    for m in j["meshes"]:
        if any(s in m["name"] for s in ("web", "mist", "wood", "table", "chair", "web", "chandelier", "lamp", "treepine", "shrub", "vinemaple", "thicket")): continue      # las ramas no son piso (el rastro del gato trepaba al pino)
        p = m["primitives"][0]; V = acc(p["attributes"]["POSITION"]); I = acc(p["indices"]).reshape(-1, 3).astype(int); T = V[I]
        nn = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); l = np.linalg.norm(nn, axis=1) + 1e-9; ok = (np.abs(nn[:, 1]) / l > .55) & (T[:, :, 1].min(1) < lim)
        for t in T[ok]:
            a, b, c = t; x0, x1 = np.floor((t[:, 0].min() + R) / PASO), np.ceil((t[:, 0].max() + R) / PASO); z0, z1 = np.floor((t[:, 2].min() + R) / PASO), np.ceil((t[:, 2].max() + R) / PASO)
            xs = np.arange(max(0, x0), min(N - 1, x1) + 1).astype(int); zs = np.arange(max(0, z0), min(N - 1, z1) + 1).astype(int)
            if not len(xs) or not len(zs): continue
            X, Z = np.meshgrid(xs * PASO - R, zs * PASO - R); d = (b[2] - c[2]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[2] - c[2])
            if abs(d) < 1e-6: continue
            u = ((b[2] - c[2]) * (X - c[0]) + (c[0] - b[0]) * (Z - c[2])) / d; v = ((c[2] - a[2]) * (X - c[0]) + (a[0] - c[0]) * (Z - c[2])) / d; w = 1 - u - v
            e = (u > -.02) & (v > -.02) & (w > -.02); y = u * a[1] + v * b[1] + w * c[1]; e &= y < lim; H_ = h[np.ix_(zs, xs)]; h[np.ix_(zs, xs)] = np.where(e & (y > H_), y, H_)
    np.savez_compressed(q, h=h, lim=lim); return h


_C = {}


def H(n, giro=0):
    if n not in _C: _C[n] = _mapa(n)
    h = _C[n]; g = np.radians(giro)
    def f(x, z, r=.12):
        """mediana en un disco de r unidades"""
        v = []
        for dx, dz in [(0, 0), (r, 0), (-r, 0), (0, r), (0, -r)]:
            X, Z = x + dx, z + dz; a = X * np.cos(g) - Z * np.sin(g); b = X * np.sin(g) + Z * np.cos(g)   # deshace rotation.y = giro
            i, k = int(round((b / K + R) / PASO)), int(round((a / K + R) / PASO))
            if 0 <= i < h.shape[0] and 0 <= k < h.shape[1] and h[i, k] > -9000: v.append(h[i, k])
        return float(np.median(v)) * K if v else 0.
    return f


if __name__ == "__main__":
    for n in sys.argv[1:]:
        f = H(n, 90 if n == "skyborn" else 0); print("==", n, "(filas z, columnas x; m del motor)"); xs = range(-9, 10); print("      " + "".join(f"{x:6d}" for x in xs))
        for z in range(-7, 9): print(f"{z:5d} " + "".join(f"{f(x, z):6.2f}" for x in xs))
