# -*- coding: utf-8 -*-
"""Mapa de alturas de lo que hay dentro de una toma (CPU): python alto.py <escena> x0 x1 z0 z1 [yg] [paso]  → por dónde se puede caminar (altura del piso que usaría el motor)"""
import sys, numpy as np, prev, pisadas as P
def mapa(n, x0, x1, z0, z1, y=0., p=.2):
    T = np.concatenate([t[0] for t in P.mundo(prev.Toma(n), (x0, x1, z0, z1))]).reshape(-1, 3, 3); X, Z = np.meshgrid(np.arange(x0, x1, p), np.arange(z0, z1, p)); h = P.pisos(T.reshape(-1, 9).astype(float), X.ravel(), Z.ravel(), np.full(X.size, y)).reshape(X.shape)
    print("   z\\x " + " ".join(f"{x:4.1f}" for x in X[0])); [print(f"{z:6.1f} " + " ".join(f"{v:4.1f}" if v > -90 else "  --" for v in l)) for z, l in zip(Z[:, 0], h)]
if __name__ == "__main__": mapa(sys.argv[1], *map(float, sys.argv[2:]))
