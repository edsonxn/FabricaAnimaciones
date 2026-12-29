# -*- coding: utf-8 -*-
"""28-dic: qué pieza de un sec_* hay en el píxel (x, y) del cuadro t: python -X utf8 _rayo.py T4 14.0 sec_gomorra_puerta_abierto 57,298 72,356"""
import json, math, os, sys, numpy as np
A_ = sys.argv; sys.argv = ["x"]
import _anclas_cpu as AC, trimesh
C, Q = AC.C, AC.Q; T, t, n = A_[1], float(A_[2]), A_[3]
d, D, dios, _ = AC._medidas(T); K = d["camara"]; ks = [k["t"] for k in K]; suelo = lambda u, v: max([0] + [o.alt(u, v, t) for o in dios])
c_ = lambda f, de: Q.curva_mono(ks, [k.get(f, de) if k.get(f) is not None else de for k in K], t)
ty = Q.curva_mono(ks, [k["y"] if k.get("y") is not None else suelo(k["u"], k["v"]) + (k.get("sobre") or 0) for k in K], t); inc, gi = math.radians(c_("incl", 0)), math.radians(c_("giro", 0))
ob = np.array([(c_("u", 0) - .5) * 100, ty, (c_("v", 0) - .5) * D]); pos = ob + c_("dist", 0) * np.array([math.cos(inc) * math.sin(gi), math.sin(inc), math.cos(inc) * math.cos(gi)]); f = ob - pos; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); up = np.cross(r, f); fx = 540 / math.tan(math.radians(c_("fov", 35) / 2))
s = next(c for c in d["capas"] if n in str(c.get("gltf")) and c["t0"] <= t <= c["t1"]); o3 = np.array([(s["u"] - .5) * 100, 0, (s["v"] - .5) * D]); e = np.array([s["escala"], s["escala"] * s.get("estiraY", 1), s["escala"]])
sc = trimesh.load(C.aruta(s["gltf"]), force="scene"); P = []
for nd in sc.graph.nodes_geometry:
    M, g = sc.graph[nd]; m = sc.geometry[g]; v = trimesh.transform_points(m.vertices, M) - [0, s.get("nivel", 0), 0]; mt = getattr(m.visual, "material", None); P.append((nd, v * e + o3, m.faces, getattr(mt, "name", None), v))
for a in A_[4:]:
    x, y = map(float, a.split(",")); w = f * fx + r * (x - 960) + up * (540 - y); w /= np.linalg.norm(w); H = []
    for nd, v, F, mt, v0 in P:
        A, B, Cc = v[F[:, 0]], v[F[:, 1]], v[F[:, 2]]; e1, e2 = B - A, Cc - A; h = np.cross(w, e2); de = (e1 * h).sum(1); de[abs(de) < 1e-15] = 1e-15; q = pos - A; u = (q * h).sum(1) / de; qq = np.cross(q, e1); vv = (qq @ w) / de; tt = (e2 * qq).sum(1) / de; ok = (u >= 0) & (vv >= 0) & (u + vv <= 1) & (tt > 0)
        if ok.any(): i = np.where(ok)[0][tt[ok].argmin()]; H.append((tt[i], nd, mt, v0[F[i]].mean(0).round().tolist(), (v0.max(0) - v0.min(0)).round().tolist(), len(F)))
    print(a, *[str(z) for z in sorted(H)[:3]], sep="\n   ")
