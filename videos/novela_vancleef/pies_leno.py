# -*- coding: utf-8 -*-
"""¿Alguien pisa los leños del caldero? (29-dic, Ajolote): python pies_leno.py → por escena y actor, lo más cerca que pasa su centro de cada leño (el pie sale ~.28 yd del centro)"""
import json, math, sys, numpy as np, retoca_glb as R
C = (19.105, -13.458); j, b = R.leer("set/detalle_colina.glb"); P = next(R.acc(j, b, j["meshes"][k["mesh"]]["primitives"][0]["attributes"]["POSITION"]) for k in j["nodes"] if k["name"] == "lenos")
an = np.degrees(np.arctan2(P[:, 2] - C[1], P[:, 0] - C[0])) % 360; from pulido_colina import LENOS; G = [q[1] for q in LENOS]; cual = np.argmin([np.abs((an - g + 180) % 360 - 180) for g in G], 0); L = [P[cual == i][:, [0, 2]] for i in range(len(G))]
for e in ("sopa", "tomas", "sopa2"):
    J = json.load(open(f"toma/{e}.json", encoding="utf8")); de = J["de"]; T = np.arange(0, J["a"] - de, .1)
    for c in J["capas"]:
        if c.get("tipo") != "actor" and "tramos" not in c: continue
        K = []; Q = c["tramos"]
        for n, q in enumerate(Q):
            a, fin = max(q["de"] - de, 0), (Q[n + 1]["de"] - de if n + 1 < len(Q) else T[-1]) - .02
            if q.get("camina"): K += [(w[0] - de, (w[1] - .5) * 480, (w[2] - .5) * 480) for w in q["camina"]]
            elif "u" in q: K.append((a, (q["u"] - .5) * 480, (q["v"] - .5) * 480))
            else: continue
            if fin > K[-1][0]: K.append((fin, *K[-1][1:]))      # se queda ahí hasta el tramo que sigue
        K.sort(); t, x, z = map(np.array, zip(*K)); X, Z = np.interp(T, t, x), np.interp(T, t, z); D = [np.min(np.hypot(X[:, None] - l[::9, 0], Z[:, None] - l[::9, 1]), 1) for l in L]
        if min(d.min() for d in D) < .9: a0 = np.degrees(np.arctan2(Z - C[1], X - C[0])) % 360; r0 = np.hypot(X - C[0], Z - C[1]); m = r0 < 1.9; print(e, c["id"], " ".join(f"leño{G[i]}° {d.min():.2f}@{T[d.argmin()]:.1f}" for i, d in enumerate(D) if d.min() < .9), "| parado en", sorted({(int(round(a, -1)), round(float(r), 1)) for a, r in zip(a0[m], r0[m])})[:14])
