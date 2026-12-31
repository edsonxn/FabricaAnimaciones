# -*- coding: utf-8 -*-
"""¿Por dónde camina la gente? (27-dic, nota de Edson: «pasan arriba de una caja o atraviesan una caja»). CPU, sin GPU: python pisadas.py [todo] [escenas]
Recorre a cada personaje cuadro a cuadro (15/s) contra la geometría REAL del set y de lo que se pone encima, con el mismo piso que usa el motor (el rayo que baja de yg + 1.6: por eso se suben a las cajas).
SUBE: los pies van más arriba que el piso de alrededor · ATRAVIESA: algo sólido dentro del cuerpo (de la rodilla a la cabeza) · FLOTA / HUNDIDO: altura fija que no toca el piso · CHOCA: dos cuerpos encimados · SALTO: el piso brinca de golpe.
Sin `todo` solo salen los que se ven en cámara. Los brazos no cuentan: el cuerpo es un cilindro."""
import math, os, sys, numpy as np, numba as nb
from scipy.spatial import cKDTree
import prev, traza, viste
sys.stdout.reconfigure(encoding="utf8", errors="replace"); TODAS = "sopa asamblea cien obra carta despedida encargo escolta".split(); RAD = dict(nina=.17, fen=.18, mam=.40)
@nb.njit(cache=True, fastmath=True)
def pisos(T, X, Z, Y):
    o = np.empty(len(X))
    for i in range(len(X)):
        x, z, t, b = X[i], Z[i], Y[i] + 1.6, -1e9
        for k in range(len(T)):
            a0, a1, a2, b0, b1, b2, c0, c1, c2 = T[k]; e = (b2 - c2) * (a0 - c0) + (c0 - b0) * (a2 - c2)
            if abs(e) < 1e-9: continue
            u = ((b2 - c2) * (x - c0) + (c0 - b0) * (z - c2)) / e; v = ((c2 - a2) * (x - c0) + (a0 - c0) * (z - c2)) / e
            if u < 0 or v < 0 or u + v > 1: continue
            h = u * a1 + v * b1 + (1 - u - v) * c1
            if h < t and h > b: b = h
        o[i] = b
    return o
def muestra(T, paso=.09):
    """puntos regados sobre los triángulos (n, 3, 3) → puntos, índice del triángulo"""
    P, I = [T.reshape(-1, 3)], [np.repeat(np.arange(len(T)), 3)]; L = np.max([np.linalg.norm(T[:, 0] - T[:, 1], axis=1), np.linalg.norm(T[:, 1] - T[:, 2], axis=1), np.linalg.norm(T[:, 2] - T[:, 0], axis=1)], 0)
    n = np.clip(np.ceil(L / paso).astype(int), 1, 160)
    for m in np.unique(n[n > 1]):
        q = np.where(n == m)[0]; g = np.array([(a, b) for a in range(m + 1) for b in range(m + 1 - a)], np.float32) / m
        for c in np.array_split(q, max(1, len(q) * len(g) // 400000 + 1)): t = T[c]; w = g[None, :, :1] * t[:, None, 0] + g[None, :, 1:] * t[:, None, 1] + (1 - g.sum(1))[None, :, None] * t[:, None, 2]; P.append(w.reshape(-1, 3)); I.append(np.repeat(c, len(g)))
    return np.concatenate(P), np.concatenate(I)
def mundo(q, caja):
    """triángulos de todo lo sólido dentro de la caja (x0, x1, z0, z1): [(T, nombre, de, a)]"""
    o = []; x0, x1, z0, z1 = caja
    def mete(g, R, t, nom, de=-1e9, a=1e9):
        for P, N, U, I, m in viste.piezas(g, "matas"):
            if not len(I): continue
            T = (P @ R.T + t)[I.reshape(-1, 3)]; k = (T[:, :, 0].max(1) > x0) & (T[:, :, 0].min(1) < x1) & (T[:, :, 2].max(1) > z0) & (T[:, :, 2].min(1) < z1)
            if k.any(): o.append((T[k], nom, de, a))
    for g in q.sets: mete(g, np.eye(3), 0, os.path.basename(g)[:-4])
    for z in q.ad:
        x, zz = q.X(z["u"], z["v"]); a, b, c, d = z["q"]; R = np.array([[1 - 2 * (b * b + c * c), 2 * (a * b - c * d), 2 * (a * c + b * d)], [2 * (a * b + c * d), 1 - 2 * (a * a + c * c), 2 * (b * c - a * d)], [2 * (a * c - b * d), 2 * (b * c + a * d), 1 - 2 * (a * a + b * b)]]) * z.get("esc", 1); mete(prev.ru(z["gltf"]), R, np.array([x, z["yg"], zz]), os.path.basename(z["gltf"])[:-4], z.get("de", -1e9), z.get("a", 1e9))
    return o
def junta(F, hueco=.3):
    """[(t, dato…)] → tramos seguidos"""
    S = []
    for f in F:
        if S and f[0] - S[-1][-1][0] <= hueco: S[-1].append(f)
        else: S.append([f])
    return S
def ve(q, t, p, al):
    i = max(x for x, w in enumerate(q.L) if w["de"] <= t); o, m, f = q.camara(i, t); o, m = np.array(o, float), np.array(m, float); z = m - o; z /= np.linalg.norm(z); r = np.cross(z, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, z); h = math.tan(math.radians(f / 2)); n = 0
    for y in (.05, .3, .6, .9): v = p + [0, al * y, 0] - o; pz = v @ z; n += pz > .1 and abs(v @ r) < pz * h * 16 / 9 and abs(v @ u) < pz * h
    return n, i
def revisa(n, todo=False, calla=False):
    q = prev.Toma(n); a0, a1 = q.D["de"], q.D["a"]; TT = np.arange(a0, a1 - 1e-3, 1 / 15); R = []; V = {}; pl = lambda t: max(x for x, w in enumerate(q.L) if w["de"] <= t)
    for i, c in q.act.items():
        X = np.empty((len(TT), 2)); G = np.empty(len(TT)); FJ = np.full(len(TT), np.nan); oc = np.zeros(len(TT), bool); po = []; mv = np.zeros(len(TT), bool)
        for k, t in enumerate(TT):
            w = q.tr(i, t); X[k] = q.X(*((prev.lin(w["camina"], t, 1), prev.lin(w["camina"], t, 2)) if "camina" in w else (w["u"], w["v"]))); G[k] = w["yg"] if w.get("yg") is not None else c.get("yg", 0); FJ[k] = w["fijo"] if w.get("fijo") is not None else np.nan; oc[k] = bool(w.get("oculto")); po.append(w.get("reposo", "")); mv[k] = "camina" in w and w["camina"][0][0] - .05 <= t <= w["camina"][-1][0] + .05
        V[i] = dict(X=X, G=G, FJ=FJ, oc=oc, po=po, mv=mv, al=c["altoYd"], r=RAD.get(i, .24))
    vis = [i for i in V if not V[i]["oc"].all()]; XX = np.concatenate([V[i]["X"][~V[i]["oc"]] for i in vis]); caja = (XX[:, 0].min() - 1.5, XX[:, 0].max() + 1.5, XX[:, 1].min() - 1.5, XX[:, 1].max() + 1.5); M = mundo(q, caja); an = [(math.cos(g) * .55, math.sin(g) * .55) for g in np.arange(0, 6.28, math.pi / 6)]
    suelo = [m for m in M if m[1] in {os.path.basename(g)[:-4] for g in q.sets}]; Ts = np.concatenate([m[0] for m in suelo]).reshape(-1, 9).astype(np.float64); P, D = [], []
    for k, (T, nom, de, a) in enumerate(M): p, _ = muestra(T); P.append(p); D.append(np.full(len(p), k))
    P, D = np.concatenate(P), np.concatenate(D)
    for i in vis:
        v = V[i]; X = v["X"]; s = np.where(~v["oc"])[0]; c = Ts[(Ts[:, [0, 3, 6]].max(1) > X[s, 0].min() - 1) & (Ts[:, [0, 3, 6]].min(1) < X[s, 0].max() + 1) & (Ts[:, [2, 5, 8]].max(1) > X[s, 1].min() - 1) & (Ts[:, [2, 5, 8]].min(1) < X[s, 1].max() + 1)]
        y = pisos(c, X[:, 0].copy(), X[:, 1].copy(), v["G"]); al = v["al"]; real = y.copy(); fj = ~np.isnan(v["FJ"]); y[fj] = v["FJ"][fj]; y[y < -1e8] = v["G"][y < -1e8]; v["y"] = y
        A = np.stack([pisos(c, X[:, 0] + dx, X[:, 1] + dz, np.where(fj, v["FJ"], v["G"])) for dx, dz in an]); A[A < -1e8] = np.nan
        with np.errstate(all="ignore"): med = np.nanmedian(A, 0)
        cerca = np.zeros(len(TT)); quien = [""] * len(TT); K = np.where((P[:, 0] > X[s, 0].min() - .6) & (P[:, 0] < X[s, 0].max() + .6) & (P[:, 2] > X[s, 1].min() - .6) & (P[:, 2] < X[s, 1].max() + .6))[0]; tr = cKDTree(P[K][:, [0, 2]]) if len(K) else None; r = v["r"]; ant = None
        for k in s:
            if tr is None: break
            sen = v["po"][k].startswith(("Sit", "Kneel", "WASit", "Sleep", "Death", "Stealth")); clave = (round(X[k, 0], 3), round(X[k, 1], 3), round(y[k], 3), sen)
            if ant and ant[0] == clave: cerca[k], quien[k] = ant[1]; continue
            j = K[tr.query_ball_point(X[k], r)]; p = P[j]; ok = (p[:, 1] > y[k] + (.32 if al > 1.5 else .25)) & (p[:, 1] < y[k] + al * (.55 if sen else .92)); ok &= np.array([M[d][2] <= TT[k] < M[d][3] for d in D[j]], bool) if len(j) else ok; j, p = j[ok], p[ok]
            if len(j): d = np.hypot(p[:, 0] - X[k, 0], p[:, 2] - X[k, 1]); m = d.argmin(); cerca[k] = r - d[m]; quien[k] = f"{M[D[j[m]]][1]} ({p[m, 0]:.1f}, {p[m, 1]:.1f}, {p[m, 2]:.1f})"
            ant = (clave, (cerca[k], quien[k]))
        def saca(tipo, malo, dato):
            for S in junta([(TT[k], k) for k in s if malo[k]]):
                ks = [k for _, k in S]; w = [ve(q, TT[k], np.array([X[k, 0], y[k], X[k, 1]]), al) for k in ks]; nv = sum(a > 0 for a, _ in w); z = max(ks, key=lambda k: dato[k])
                if len(ks) < 2: continue
                R.append(dict(esc=n, id=i, tipo=tipo, de=ks[0] / 15, a=ks[-1] / 15, n=float(dato[z]), en=quien[z] if tipo == "ATRAVIESA" else f"({X[z, 0]:.1f}, {y[z]:.1f}, {X[z, 1]:.1f})", ve=nv / 15, planos=sorted({b for a, b in w if a}), camina=bool(v["mv"][ks].any())))
        saca("SUBE", y - med > .2, y - med); saca("HUNDIDO", med - y > .25, med - y); saca("FLOTA", fj & (y - real > .15) & ~np.array([p.startswith(("Sit", "WASit")) for p in v["po"]]), y - real); saca("ATRAVIESA", cerca > .06, cerca)
        # BRINCO: aparece en otro lado sin corte de cámara (o en el corte, si se nota: > 1.2 yd no cuenta)
        for k in range(1, len(TT)):
            dd = math.dist(X[k], X[k - 1])
            if dd > .45 and not v["oc"][k] and not v["oc"][k - 1] and pl(TT[k]) == pl(TT[k - 1]):
                nv = ve(q, TT[k], np.array([X[k, 0], y[k], X[k, 1]]), al)[0]; R.append(dict(esc=n, id=i, tipo="BRINCO", de=k / 15, a=k / 15, n=dd, en=f"({X[k-1,0]:.1f}, {X[k-1,1]:.1f}) a ({X[k,0]:.1f}, {X[k,1]:.1f})", ve=.2 if nv else 0, planos=[pl(TT[k])], camina=True))
        # RAPIDO: avanza a más de 5 yd/s (parece que patina)
        vel = np.r_[0, np.hypot(*(X[1:] - X[:-1]).T) * 15]; vel[vel > 6.7] = 0; saca("PATINA", vel > 4.6, vel)
    vv = [i for i in vis]
    for a in range(len(vv)):
        for b in range(a + 1, len(vv)):
            A, B = V[vv[a]], V[vv[b]]; d = np.hypot(*(A["X"] - B["X"]).T); lim = A["r"] + B["r"]; malo = (d < lim * .85) & ~A["oc"] & ~B["oc"] & (abs(A["y"] - B["y"]) < 1)
            for S in junta([(TT[k], k) for k in np.where(malo)[0]]):
                ks = [k for _, k in S]; w = [ve(q, TT[k], np.array([A["X"][k, 0], A["y"][k], A["X"][k, 1]]), A["al"]) for k in ks]; nv = sum(x > 0 for x, _ in w)
                if len(ks) > 1: R.append(dict(esc=n, id=vv[a], tipo="CHOCA", de=ks[0] / 15, a=ks[-1] / 15, n=float(lim - d[ks].min()), en="con " + vv[b], ve=nv / 15, planos=sorted({b_ for x, b_ in w if x}), camina=bool(A["mv"][ks].any() or B["mv"][ks].any())))
    R.sort(key=lambda r: r["de"]); S = [r for r in R if todo or r["ve"] > .1]
    if not calla:
        print(f"{n}: {len(R)} casos, {sum(r['ve'] > .1 for r in R)} a la vista")
        for r in S: print(f"   +{r['de']:5.1f} a +{r['a']:5.1f}  {r['id']:9} {r['tipo']:9} {r['n']:.2f} yd  {'camina' if r['camina'] else 'quieto'}  {r['en']}  se ve {r['ve']:.1f} s en planos {r['planos']}")
    return R
if __name__ == "__main__":
    for n in [x for x in sys.argv[1:] if x != "todo"] or TODAS: revisa(n, "todo" in sys.argv)
