"""pops.py T [a b] → capas que caminan y arrancan o acaban con parte del cuerpo a la vista (sin GPU)"""
import json, sys, bisect
from tapa import proyector
D = 66.7; T = sys.argv[1]; f = T if T.endswith(".json") else f"tomas/{T}.json"; E = json.load(open(f, encoding="utf8")); a, b = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (.05, E["camara"][-1]["t"] - .1)
def pos(K, t):
    i = max(0, min(len(K) - 2, bisect.bisect([k[0] for k in K], t) - 1)); p, q = K[i], K[i + 1]; u = max(0, min(1, (t - p[0]) / max(1e-6, q[0] - p[0]))); return p[1] + (q[1] - p[1]) * u, p[2] + (q[2] - p[2]) * u
def cl(v, t):
    if not v: return 1
    if t <= v[0][0]: return v[0][1]
    for p, q in zip(v, v[1:]):
        if t <= q[0]: return p[1] + (q[1] - p[1]) * (t - p[0]) / max(1e-6, q[0] - p[0])
    return v[-1][1]
for i, c in enumerate(E["capas"]):
    if not c.get("camina"): continue
    for et in ("t0", "t1"):
        t = c.get(et)
        if t is None or not a <= t <= b or cl(c.get("zoom"), t) < .08: continue
        u, v = pos(c["camina"], t); h = c["alto"]; q = proyector(E, t)[0]
        P = [q(u + du / 100, v + dv / D, y) for du, dv, y in [(0, 0, 0), (0, 0, h), (h * .8, 0, h * .5), (-h * .8, 0, h * .5), (0, h * .8, h * .5), (0, -h * .8, h * .5)]]
        n = sum(z > .2 and abs(x) < 1.78 and abs(y) < 1 for z, x, y in P)
        if n: print(T[-10:], i, c.get("ancla"), "NACE" if et == "t0" else "ACABA", t, f"{n}/6 a la vista")
