# -*- coding: utf-8 -*-
"""geometría de un GLB (CPU): python _geo.py <modelo> [filtro]  → caja total y de cada nodo (unidades del juego: x, alto, -y)"""
import sys, os, numpy as np, trimesh
MF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit_atlas3d", "modelos_fo")
def carga(n): return trimesh.load(os.path.join(MF, n + ".glb"), process=False, force="scene")
def nodos(s):
    for nd in s.graph.nodes_geometry:
        M, g = s.graph[nd]; m = s.geometry[g]; v = trimesh.transform_points(m.vertices, M); yield nd, g, v, m
if __name__ == "__main__":
    s = carga(sys.argv[1]); print(sys.argv[1], np.round(s.bounds, 3).tolist())
    if len(sys.argv) > 2:
        for nd, g, v, m in nodos(s):
            if sys.argv[2] in (nd + g).lower() or sys.argv[2] == "*": print(nd[:60], len(v), np.round(v.min(0), 1).tolist(), np.round(v.max(0), 1).tolist())
