# -*- coding: utf-8 -*-
"""¿Pies hundidos o en el aire? (29-dic, Ajolote, tras suavizar el piso): python pies_piso.py [escena…] [todo]. CPU, sin navegador.
Compara la altura MEDIDA de cada pie (toma/_cuerpos_<e>.json, de cuerpos.py --mide) con el piso REAL debajo de ese pie. Solo cuenta el pie de apoyo (el más bajo respecto a su piso). Con `todo` salen también los que no se ven en cuadro.
HUNDIDO: el tobillo queda > 6 cm más abajo que lo normal de ese personaje · AIRE: > 9 cm más arriba (caminando o parado, no en salto ni sentado)."""
import json, os, sys, numpy as np, prev, pisadas as PI
def revisa(n, todo):
    f = f"toma/_cuerpos_{n}.json"
    if not os.path.exists(f): return print("==", n, "sin medir")
    J = json.load(open(f, encoding="utf8")); q = prev.Toma(n); de = q.D["de"]; viejo = os.path.getmtime(f) < os.path.getmtime(f"toma/{n}.json"); print("==", n, "(medición más vieja que la toma)" if viejo else ""); R = {}
    dy = float(np.median([x["c"][1] - q.camara(max([i for i, p in enumerate(q.L) if p["de"] <= t + 1e-6] or [0]), t)[0][1] for t, x in J[::12]])); dy = 0. if abs(dy) < .5 else dy
    for t, x in J:
        for k, o in x["o"].items():
            if "pL" in o["p"] and "pR" in o["p"]: R.setdefault(k, []).append((t, o))
    for k, L in R.items():
        F = np.array([[o["p"]["pL"], o["p"]["pR"]] for _, o in L]); F[:, :, 1] -= dy; y = np.array([o["y"] for _, o in L]) - dy; C = F.reshape(-1, 3); W = PI.mundo(q, (C[:, 0].min() - .5, C[:, 0].max() + .5, C[:, 2].min() - .5, C[:, 2].max() + .5)); W = [w for w in W if w[2] < -1e8 and w[3] > 1e8]
        if not W: continue
        T = np.concatenate([w[0] for w in W]).astype(np.float64).reshape(-1, 9); P = np.stack([PI.pisos(T, F[:, i, 0], F[:, i, 2], y - 1.0) for i in (0, 1)], 1); H = F[:, :, 1] - P; H[P < -1e8] = np.nan; m = np.nanmin(np.where(np.isnan(H), 9, H), 1); ok = m < 8
        if ok.sum() < 5: continue
        nat = float(np.median(m[ok])); S = []
        for i, (t, o) in enumerate(L):
            j = int(np.nanargmin(np.where(np.isnan(H[i]), 9, H[i]))); s = o["s"]["pL" if j == 0 else "pR"]; ve = abs(s[0]) < .5 and abs(s[1]) < .5 and s[2] > 0
            if ok[i] and (todo or ve) and not -.06 < m[i] - nat < .09: S.append((t - de, m[i] - nat))
        G = []
        for a, d in S:
            if G and a - G[-1][1] < .2 and (d < 0) == (G[-1][2] < 0): G[-1][1] = a; G[-1][2] = d if abs(d) > abs(G[-1][2]) else G[-1][2]
            else: G.append([a, a, d])
        for a, b, d in G:
            if b - a > .05 or abs(d) > .15: print("  %-8s %-8s +%.2f a +%.2f  %+.0f cm" % ("HUNDIDO" if d < 0 else "AIRE", k, a, b, d * 91.4))
a = [x for x in sys.argv[1:] if x != "todo"] or PI.TODAS + "cena canon ropero papi camino cocina tomas sopa2".split()
for n in a: revisa(n, "todo" in sys.argv)
