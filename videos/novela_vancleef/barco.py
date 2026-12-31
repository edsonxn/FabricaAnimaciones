# -*- coding: utf-8 -*-
"""El barco real de Minas de la Muerte (az_deadmines_b.glb + sus 517 muebles). dood(caja) → lista para traza.foto; coordenadas GLB: x = p.x, y = p.z, z = -p.y"""
import json, os, re, numpy as np, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(A, "../../nucleo/atlas3d")]; import viste
WX = os.path.abspath(os.path.join(A, "../_kit_atlas3d/wx")); B = os.path.join(A, "exp/crudo/az_deadmines_b.glb"); _I = {}
for d, _, F in os.walk(WX + "/world"):
    for f in F:
        if f.endswith(".glb"): _I.setdefault(f[:-4].lower(), os.path.join(d, f).replace("\\", "/"))
def pieza(n): return _I.get(os.path.basename(n).rsplit(".", 1)[0].lower())
def dood(x0, x1, y0, y1, z0, z1, menos="zzz", base=B):
    L, falta = [], set()
    for d in json.load(open(base[:-4] + ".dood.json"))["D"]:
        x, y, z = d["p"][0], d["p"][2], -d["p"][1]
        if not (x0 <= x <= x1 and y0 <= y <= y1 and z0 <= z <= z1) or re.search(menos, d["f"]): continue
        g = pieza(d["f"]); q = d["q"]; Q = [q[0], q[2], -q[1], q[3]]
        L.append((g, x, y, z, Q, d["s"])) if g else falta.add(os.path.basename(d["f"]))
    return L, falta
_T = None
def alturas(x, z):
    """todas las alturas de la malla del juego en (x, z)"""
    global _T
    if _T is None: _T = np.concatenate([p[0][p[3].reshape(-1, 3)] for p in viste.piezas(B, None)]); _T = _T[(_T[..., 0].max(1) > -260) & (_T[..., 0].min(1) < -40)]
    A, B_, C = _T[:, 0], _T[:, 1], _T[:, 2]; d = (B_[:,2]-C[:,2])*(A[:,0]-C[:,0])+(C[:,0]-B_[:,0])*(A[:,2]-C[:,2]); ok = abs(d) > 1e-7; e = np.where(ok, d, 1); u = ((B_[:,2]-C[:,2])*(x-C[:,0])+(C[:,0]-B_[:,0])*(z-C[:,2]))/e; w = ((C[:,2]-A[:,2])*(x-C[:,0])+(A[:,0]-C[:,0])*(z-C[:,2]))/e; m = ok & (u >= 0) & (w >= 0) & (u+w <= 1)
    return sorted({round(float(q), 1) for q in (u*A[:,1]+w*B_[:,1]+(1-u-w)*C[:,1])[m]})
