# -*- coding: utf-8 -*-
"""Giros de golpe en `camina`: rumbo cuadro a cuadro igual que atlas.js (con rumboSuave si lo trae). python giros.py T… [umbral°]  → capa, segundo, grados en 2 cuadros"""
import json, math, os, sys
A = os.path.dirname(os.path.abspath(__file__)); FP = 30
def rumbos(k):
    g = []
    for a, b in zip(k, k[1:]):
        dx, dz = (b[1] - a[1]) * 100, (b[2] - a[2]) * 66.7
        if g and math.hypot(dx, dz) < 1e-9: g.append(g[-1]); continue
        h = math.atan2(dx, dz); g.append(h if not g else g[-1] + math.atan2(math.sin(h - g[-1]), math.cos(h - g[-1])))
    return g
def rumbo(k, g, t, s):
    def tr(tt):
        j = 0
        while j < len(k) - 2 and tt > k[j + 1][0]: j += 1
        return g[j]
    return sum(tr(t + ((q + .5) / 24 - .5) * s) for q in range(24)) / 24 if s and len(k) > 2 else tr(t)
if __name__ == "__main__":
    U = 45; Ts = []
    for a in sys.argv[1:]:
        if a.isdigit(): U = int(a)
        else: Ts.append(a)
    for T in Ts:
        X = json.load(open(os.path.join(A, "tomas", T + ".json"), encoding="utf-8")); n = 0
        for i, c in enumerate(X["capas"]):
            k = c.get("camina")
            if not k or len(k) < 3: continue
            g = rumbos(k); a, b = max(0, c.get("t0", 0)), min(X["a"], c.get("t1", 1e9)); f = [rumbo(k, g, q / FP, c.get("rumboSuave", 0)) for q in range(math.ceil(a * FP), int(b * FP) + 1)]; m = []
            for q in range(len(f) - 1):
                d = abs(math.degrees(f[q + 1] - f[q])); d = d if c.get("rumboSuave") else min(d % 360, 360 - d % 360)
                if d > (25 if c.get("rumboSuave") else U): m.append(f"{(math.ceil(a * FP) + q) / FP:.2f}:{d:.0f}°")
            if m: n += 1; print(T, i, c.get("ancla", c["tipo"]), "suave" if c.get("rumboSuave") else "", *m[:12])
        print(T, "capas con giro:", n)
