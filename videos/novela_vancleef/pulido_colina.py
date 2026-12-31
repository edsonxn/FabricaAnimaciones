# -*- coding: utf-8 -*-
"""Tres detalles de la colina (Ajolote, 29-dic): python pulido_colina.py
1. las dos bancas se tocaban en V → la segunda queda en fila con la primera, a .9 yd (toca set/colina.glb; se puede repetir) · 2. leños de verdad sobre los cajones de lava del caldero · 3. matas en la cresta del montecito pelón → set/detalle_colina.glb (anexo en comun1.LUGAR)
La tierra quemada bajo el caldero va en la máscara (pisado_v.py). Si se rehornea colina.glb, correr esto después."""
import math, os, re, numpy as np
from PIL import Image
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import lugar as L, retoca_glb as RG
from sets1 import nuevo
A = os.path.dirname(os.path.abspath(__file__)); al = L.alto("colina"); Y = lambda x, z: float(al(np.array([float(x)]), np.array([float(z)]))[0])
def bancas():
    f = A + "/set/colina.glb"; j, b = RG.leer(f); ok = 0
    for me in j["meshes"]:
        for p in me["primitives"]:
            i = p["attributes"]["POSITION"]; P = RG.acc(j, b, i)
            if len(P) != 326 or P[:, 0].min() < 22.9 or P[:, 0].max() > 33.5: continue
            m = P[:, 0] > 27.6
            if P[m, 0].min() > 28.05: print("bancas: ya estaban"); return
            c = np.array((30.04, -8.45)); g = math.radians(9.5 + 3.9); co, se = math.cos(g), math.sin(g); q = P[m][:, [0, 2]] - c; q = np.stack([q[:, 0] * co - q[:, 1] * se, q[:, 0] * se + q[:, 1] * co], -1) + (30.3, -7.81)
            y0, y1 = Y(28.8, -8.06), Y(31.8, -7.56); P[m] = np.stack([q[:, 0], P[m][:, 1] + .03 + y0 + (y1 - y0) * (q[:, 0] - 28.8) / 3., q[:, 1]], -1); RG.pone(j, b, i, P); ok += 1; print("banca 2", P[m].min(0).round(2), P[m].max(0).round(2), "banca 1 hasta", P[~m].max(0).round(2))
    assert ok == 1; RG.guarda(f, j, b)
LENOS = ((0, 12, .27, .42, .05), (2, 132, .40, .48, .04), (1, 206, .20, .42, .05), (0, 312, .22, .42, .06))      # pieza, ángulo, radio, escala, alza. Cortos donde pasa gente (pies_leno.py); el largo, del lado que nadie pisa
def lenos(S):
    f = "C:/tmp_gavilan/export/world/generic/human/passivedoodads/firewood/firewoodpile03.obj"; q = list(L.obj(f)); tx = q[0][1]; P, N, U = (np.concatenate([np.asarray(e[k]).reshape(-1, (3, 3, 2)[k - 3]) for e in q]) for k in (3, 4, 5)); u, inv = np.unique(P.round(3), axis=0, return_inverse=True); T = inv.ravel().reshape(-1, 3); n = len(u)
    c = connected_components(coo_matrix((np.ones(2 * len(T)), (np.r_[T[:, 0], T[:, 1]], np.r_[T[:, 1], T[:, 2]])), (n, n)))[1][T[:, 0]].repeat(3); V, M_, W = [], [], []
    for k, (pz, an, r, e, alza) in enumerate(LENOS):
        s = c == pz; p = P[s]; o = p.mean(0); ej = np.linalg.svd(p - o, full_matrices=False)[2]; ej *= np.sign(np.linalg.det(ej)); a = math.radians(an); fu = np.array((math.cos(a), -alza / .42, math.sin(a))); fu /= np.linalg.norm(fu); la = np.cross((0, 1, 0), fu); la /= np.linalg.norm(la); R = np.stack([fu, la, np.cross(fu, la)]); G = ej.T @ R; p = (p - o) @ (ej.T * (e, e * .66, e * .66)) @ R; ce = np.array((19.105 + r * math.cos(a), 0, -13.458 + r * math.sin(a))); fuera = p @ fu > 0; ce[1] = -p[fuera][:, 1].min() - .015; V.append(p + ce); M_.append(N[s] @ G); W.append(U[s]); d = V[-1]; h = np.hypot(d[:, 0] - 19.105, d[:, 2] + 13.458); print("leño", k, "de r", h.min().round(2), "a", h.max().round(2), "alto", d[:, 1].min().round(2), d[:, 1].max().round(2))
    V, M_, W = map(np.concatenate, (V, M_, W)); W = W.copy(); W[:, 1] = 1 - W[:, 1]; im = np.asarray(Image.open(tx).convert("RGB"), np.float32); g_ = im.mean(-1, keepdims=True); im = Image.fromarray(np.clip((g_ + (im - g_) * .25) * (1.0, .80, .62) * .80, 0, 255).astype(np.uint8)); mt = S.textura(im, "lenos", .95); S.J["materials"][mt]["doubleSided"] = True; X = [np.asarray(q, np.float64).reshape(-1, 3, q.shape[-1]) for q in (V, M_, W)]
    for _ in range(3): X = [np.concatenate([np.stack(z, 1) for z in ((a, ab, ca), (ab, b, bc), (ca, bc, c_), (ab, bc, ca))]) for q in X for a, b, c_ in [(q[:, 0], q[:, 1], q[:, 2])] for ab, bc, ca in [((a + b) / 2, (b + c_) / 2, (c_ + a) / 2)]]
    V, M_, W = (q.reshape(-1, q.shape[-1]).astype(np.float32) for q in X); S.malla(V, M_, W, np.arange(len(V)).reshape(-1, 3), mt, "lenos")
    h = np.hypot(V[:, 0] - 19.105, V[:, 2] + 13.458) + .05 * np.sin(V[:, 0] * 37 + V[:, 2] * 29) + .03 * np.sin(V[:, 1] * 61); k = np.clip((h - .26) / .26, 0, 1); k = k * k * (3 - 2 * k); C = np.repeat((.05 + .95 * k)[:, None], 3, 1).astype(np.float32)      # carbón hacia la lumbre
    S.J["accessors"].append(dict(bufferView=S._bv(C.tobytes()), componentType=5126, count=len(C), type="VEC3")); S.J["meshes"][-1]["primitives"][0]["attributes"]["COLOR_0"] = len(S.J["accessors"]) - 1
def cresta(S, n=150):
    g = np.random.default_rng(23); im = Image.open(L.WX + "/world/nodxt/detail/westfalldetaildoodads01.png"); a = np.asarray(im, np.float32); l = a[..., :3] @ np.array([.3, .59, .11], np.float32); a[..., :3] = (l[..., None] + (a[..., :3] - l[..., None]) * .70) * np.array((1.75, 1.55, 1.15), np.float32); mt = S.textura(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), "matas_cresta", .95, alfa=True); S.J["materials"][mt].update(doubleSided=True, alphaMode="MASK", alphaCutoff=.42)
    x, z = 43.2 + g.normal(0, 2.3, n), -20.5 + g.normal(0, 3.1, n); y = al(x, z); V, N, U, I = [], [], [], []
    for i in range(n):
        (x0, y0, x1, y1), h = L.MATAS[g.integers(6)]; h *= g.uniform(.8, 1.7); w = h * (x1 - x0) / (y1 - y0) / 2 * g.uniform(1., 1.3); t = g.uniform(0, 3.14)
        for b in (t, t + 1.05, t + 2.1): c_, s_ = math.cos(b) * w, math.sin(b) * w; o = len(V); V += [[x[i] - c_, y[i] - .08, z[i] - s_], [x[i] + c_, y[i] - .08, z[i] + s_], [x[i] + c_, y[i] + h, z[i] + s_], [x[i] - c_, y[i] + h, z[i] - s_]]; N += [[0, 1, 0]] * 4; U += [[x0 / 600, y1 / 600], [x1 / 600, y1 / 600], [x1 / 600, y0 / 600], [x0 / 600, y0 / 600]]; I += [[o, o + 1, o + 2], [o, o + 2, o + 3]]
    S.malla(V, N, U, I, mt, "matas_cresta"); print(n, "matas en la cresta, alto", y.min().round(2), y.max().round(2))
if __name__ == "__main__": bancas(); S, _ = nuevo(); lenos(S); cresta(S); S.guarda(A + "/set/detalle_colina.glb")
