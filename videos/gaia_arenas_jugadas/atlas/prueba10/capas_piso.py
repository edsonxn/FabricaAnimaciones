# capas_piso.py x z [x z …]: TODAS las superficies del GLB (y, objeto) entre 30 y 40 bajo cada punto
import sys, trimesh, numpy as np
s = trimesh.load("videos/_kit_atlas3d/wx/mundo/lordaeron_ruinas.glb", force="scene"); a = list(map(float, sys.argv[1:])); P = list(zip(a[::2], a[1::2])); R = {p: [] for p in P}; peq = []
for n in s.graph.nodes_geometry:
    M, g = s.graph[n]; m = s.geometry[g]; v = trimesh.transform_points(m.vertices, M); lo, hi = v.min(0), v.max(0)
    if hi[1] > 33 and lo[1] < 37 and hi[0]-lo[0] < 3 and hi[2]-lo[2] < 3 and 1625 < lo[0] < 1665 and 1245 < lo[2] < 1282: peq.append(g.split(".obj")[0])
    for x, z in P:
        if not (lo[0] <= x <= hi[0] and lo[2] <= z <= hi[2]): continue
        t = v[m.faces]; A, B, C = t[:, 0], t[:, 1], t[:, 2]; d = (B[:, 0]-A[:, 0])*(C[:, 2]-A[:, 2])-(C[:, 0]-A[:, 0])*(B[:, 2]-A[:, 2])
        with np.errstate(all="ignore"):
            u = ((x-A[:, 0])*(C[:, 2]-A[:, 2])-(C[:, 0]-A[:, 0])*(z-A[:, 2]))/d; w = ((B[:, 0]-A[:, 0])*(z-A[:, 2])-(x-A[:, 0])*(B[:, 2]-A[:, 2]))/d
        k = (np.abs(d) > 1e-7) & (u >= 0) & (w >= 0) & (u+w <= 1)
        for y in A[k, 1]+u[k]*(B[k, 1]-A[k, 1])+w[k]*(C[k, 1]-A[k, 1]):
            if 30 < y < 40: R[(x, z)].append((round(float(y), 2), n[:42]))
for p in P: print(p, sorted(R[p], reverse=True)[:5])
from collections import Counter; print(Counter(peq).most_common(25))
