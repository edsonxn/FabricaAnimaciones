# -*- coding: utf-8 -*-
"""Maqueta en CPU de una toma ya escrita (muñecos en reposo, sin luces): python prev.py obra [desde hasta] → previews/m_obra.jpg, un cuadro a la mitad de cada plano, con su segundo relativo."""
import json, math, os, sys, numpy as np
from PIL import Image, ImageDraw
import traza, viste
A = traza.A; R = os.path.join(A, "../.."); ru = lambda g: os.path.abspath(R + g) if g.startswith("/") else g
lin = lambda k, t, i: float(np.interp(t, [q[0] for q in k], [q[i] for q in k]))
class Toma:
    def __init__(s, n):
        s.D = json.load(open(f"{A}/{os.environ.get('SAL', 'toma')}/{n}.json", encoding="utf8")); m = s.D["capas"][0]; s.M = m["marco"]; s.sets = [ru(m["gltf"])] + [ru(g if isinstance(g, str) else g["gltf"]) for g in m.get("anexos", [])]; s.alt = np.concatenate([p[0][np.asarray(p[2]).reshape(-1, 3)] for g in s.sets for p in traza.malla(g, "matas")]); s.act = {c["id"]: c for c in s.D["capas"] if c["tipo"] == "actor"}; s.L = next(c for c in s.D["capas"] if c["tipo"] == "planos")["lista"]; s.C = {}
        s.ad = [q for c in s.D["capas"] if c["tipo"] == "adornos" for q in c["lista"]]; s.lo, s.hi = s.alt.min(1), s.alt.max(1)
    def X(s, u, v): M = s.M; return M[0] + u * (M[1] - M[0]), M[2] + v * (M[3] - M[2])
    def piso(s, x, z, y0):
        k = (round(x, 1), round(z, 1), round(y0, 1))
        if k in s.C: return s.C[k]
        c = s.alt[(s.lo[:, 0] <= x) & (s.hi[:, 0] >= x) & (s.lo[:, 2] <= z) & (s.hi[:, 2] >= z)]; a, b, d = c[:, 0], c[:, 1], c[:, 2]; e = (b[:, 2] - d[:, 2]) * (a[:, 0] - d[:, 0]) + (d[:, 0] - b[:, 0]) * (a[:, 2] - d[:, 2]); ok = abs(e) > 1e-9; e = np.where(ok, e, 1); u = ((b[:, 2] - d[:, 2]) * (x - d[:, 0]) + (d[:, 0] - b[:, 0]) * (z - d[:, 2])) / e; v = ((d[:, 2] - a[:, 2]) * (x - d[:, 0]) + (a[:, 0] - d[:, 0]) * (z - d[:, 2])) / e; h = (u * a[:, 1] + v * b[:, 1] + (1 - u - v) * d[:, 1])[ok & (u >= 0) & (v >= 0) & (u + v <= 1)]; h = h[h < y0 + 1.6]; s.C[k] = float(h.max()) if len(h) else y0; return s.C[k]
    def tr(s, i, t):
        r = s.act[i]["tramos"][0]
        for q in s.act[i]["tramos"]: r = q if t >= q["de"] else r
        return r
    def pos(s, i, t):
        c, q = s.act[i], s.tr(i, t); x, z = s.X(*((lin(q["camina"], t, 1), lin(q["camina"], t, 2)) if "camina" in q else (q["u"], q["v"]))); y = q["fijo"] if q.get("fijo") is not None else s.piso(x, z, q["yg"] if q.get("yg") is not None else c.get("yg", 0)); return np.array([x, y, z])
    def rumbo(s, i, t):
        q = s.tr(i, t); p = s.pos(i, t)
        if "camina" in q:
            k = q["camina"]; d = np.array([lin(k, t + .1, 1) - lin(k, t - .1, 1), lin(k, t + .1, 2) - lin(k, t - .1, 2)]) * [s.M[1] - s.M[0], s.M[3] - s.M[2]]
            if math.hypot(*d) > .07: return math.atan2(-d[1], d[0])
        m = q.get("mira")
        if isinstance(m, (int, float)): return math.radians(m)
        d = (np.array([*s.X(*m)]) if isinstance(m, list) else s.pos(m, t)[[0, 2]] if m in s.act else np.array([p[0] + 1, p[2]])) - p[[0, 2]]; return math.atan2(-d[1], d[0])
    def camara(s, i, t):
        p = s.L[i]; f = s.L[i + 1]["de"] if i + 1 < len(s.L) else s.D["a"]; f = p.get("hastaT", f); k = min(1, max(0, (t - p["de"]) / (f - p["de"]))); H = p.get("hasta") or {}; N = lambda n, d=0.: p.get(n, d) + (H.get(n, p.get(n, d)) - p.get(n, d)) * k
        if "libre" in p:
            q = {n: v + (H.get(n, v) - v) * k for n, v in p["libre"].items()}; x, z = s.X(q["u"], q["v"]); T = np.array([x, q["yg"], z]); a, g = math.radians(q["incl"]), math.radians(q["giro"]); return T + q["dist"] * np.array([math.cos(a) * math.sin(g), math.sin(a), math.cos(a) * math.cos(g)]), T, q["fov"]
        te = t if p.get("sigue") else p.get("en", max(p["de"], s.D["de"]) + .001); a = p["a"]; al = s.act[a]["altoYd"]; pa = s.pos(a, te); r = s.rumbo(a, p.get("fija", te)); b = p.get("b")
        if p.get("hombro"):
            c0, m0 = s.pos(b, te) + [0, s.act[b]["altoYd"] * .9, 0], pa + [0, al * .9, 0]; e = (c0 - m0) * [1, 0, 1]; e /= np.linalg.norm(e); la = np.array([e[2], 0, -e[0]]); m = m0 + la * N("lado"); m[1] += N("baja", -.05); return c0 + e * N("atras", 1.) + la * p["hombro"] * N("sep", .55) + [0, N("alto", .12), 0], m, N("fov", 32)
        if b: pb = s.pos(b, te); e = (pb - pa) * [1, 0, 1]; e /= np.linalg.norm(e) + 1e-9
        else: pb = pa; e = np.array([math.cos(r), 0, -math.sin(r)])
        m = pa + (pb - pa) * N("medio"); m[1] += al * N("h", .88)
        if p.get("papel"): m[1] = pa[1] + al * .62; return m + e * .55 + [0, .4, 0], m + e * .3, 40
        if p.get("hueso"): m[1] = pa[1] + al * (.55 if "Hand" in p["hueso"] else .75); m += np.array([math.cos(r), 0, -math.sin(r)]) * .3
        g = math.radians(N("ang", 30)); d = np.array([e[0] * math.cos(g) + e[2] * math.sin(g), 0, -e[0] * math.sin(g) + e[2] * math.cos(g)]); la = np.array([d[2], 0, -d[0]]) * N("lado"); return m + d * N("lejos", 2.) + [0, N("alto"), 0] + la, m + la, N("fov", 35)
    def foto(s, i, t, W=370, H=208):
        o, m, f = s.camara(i, t); L = [(g, 0, 0, 0, 0, 1, "matas") for g in s.sets]
        for n, c in s.act.items():
            q = s.tr(n, t)
            if q.get("oculto"): continue
            p = s.pos(n, t); g = ru(c["gltf"]); oc = "EyeGlow|-hand|Shoulder|Head_Item|Shield"; b = viste.caja(g, oc)[1][1]; L.append((g, *p, math.degrees(s.rumbo(n, t)), c["altoYd"] / b, oc))
        for q in s.ad:
            if q.get("de", -1e9) <= t < q.get("a", 1e9): x, z = s.X(q["u"], q["v"]); Q = q["q"]; L.append((ru(q["gltf"]), x, q["yg"], z, math.degrees(2 * math.atan2(Q[1], Q[3])), q["esc"], None))
        return traza.foto(L, tuple(o), tuple(m), f, W, H, amb=.6)
_T = None
def _uno(a):
    global _T
    n, i, t = a; _T = _T or Toma(n)
    try: return _T.foto(i, t)
    except Exception as e: print(i, repr(e)); return None
if __name__ == "__main__":
    from multiprocessing import Pool
    n = sys.argv[1]; D = json.load(open(f"{A}/{os.environ.get('SAL', 'toma')}/{n}.json", encoding="utf8")); L = next(c for c in D["capas"] if c["tipo"] == "planos")["lista"]; a0 = D["de"]; lo, hi = (map(float, sys.argv[2:4]) if len(sys.argv) > 3 else (0, 1e9)); I = [i for i, p in enumerate(L) if lo <= max(p["de"], a0) - a0 < hi]; C = 5; W, H = 370, 208; S = Image.new("RGB", (C * (W + 4), ((len(I) + C - 1) // C) * (H + 20)), (20, 20, 24)); d = ImageDraw.Draw(S); FI = [L[i + 1]["de"] if i + 1 < len(L) else D["a"] for i in I]
    with Pool(2) as p: R_ = p.map(_uno, [(n, i, (max(L[i]["de"], a0) + f) / 2) for i, f in zip(I, FI)], chunksize=1)
    for k, (i, f, im) in enumerate(zip(I, FI, R_)):
        x, y = (k % C) * (W + 4), (k // C) * (H + 20); z = max(L[i]["de"], a0)
        if im: S.paste(im, (x, y))
        d.text((x + 4, y + H + 3), f"{i} +{z - a0:.1f} {L[i].get('a', 'libre')} {f - z:.1f}s", (255, 226, 150))
    S.save(f"{A}/previews/m_{n}.jpg", quality=88)
