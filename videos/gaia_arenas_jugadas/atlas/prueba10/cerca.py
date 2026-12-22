# cerca.py x z radio: objetos del GLB de Lordaeron con el centro a menos de `radio` yardas de (x, z)
import sys, trimesh, numpy as np
x, z, r = map(float, sys.argv[1:4]); s = trimesh.load("videos/_kit_atlas3d/wx/mundo/lordaeron_ruinas.glb", force="scene")
for n in s.graph.nodes_geometry:
    M, g = s.graph[n]; b = trimesh.transform_points(trimesh.bounds.corners(s.geometry[g].bounds), M); lo, hi = b.min(0), b.max(0); c = (lo + hi) / 2
    if np.hypot(c[0]-x, c[2]-z) < r and lo[1] < 42: print(f"{np.hypot(c[0]-x, c[2]-z):5.1f}  {n:45s} {g:40s} x {lo[0]:.1f}-{hi[0]:.1f}  z {lo[2]:.1f}-{hi[2]:.1f}  y {lo[1]:.1f}-{hi[1]:.1f}")
