"""dist.py T a b [min] → parejas de capas que caminan y se enciman a la vista entre a y b (sin GPU)"""
import json, sys, bisect, math
from tapa import proyector
T, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); m = float(sys.argv[4]) if len(sys.argv) > 4 else .9
E = json.load(open(f"tomas/{T}.json", encoding="utf8")); D = 66.7
def pos(K, t):
    i = max(0, min(len(K) - 2, bisect.bisect([k[0] for k in K], t) - 1)); p, q = K[i], K[i + 1]; u = min(1, (t - p[0]) / (q[0] - p[0])); return p[1] + (q[1] - p[1]) * u, p[2] + (q[2] - p[2]) * u
o = {}; t = a
while t <= b:
    pr = proyector(E, t)[0]; v = []
    for i, c in enumerate(E["capas"]):
        if c.get("camina") and c.get("t0", 0) <= t <= c.get("t1", 99):
            u, w = pos(c["camina"], t); z, x, y = pr(u, w, c["alto"] * .5)
            if z > .2 and abs(x) < 1.78 and abs(y) < 1 and z < 16: v.append((i, u * 100, w * D))
    for i, p in enumerate(v):
        for q in v[i + 1:]:
            d = math.hypot(p[1] - q[1], p[2] - q[2])
            if d < m: o.setdefault((p[0], q[0]), []).append((round(t, 2), round(d, 2)))
    t += 1 / 30
for k, l in sorted(o.items(), key=lambda x: x[1][0]): print(k, f"{l[0][0]}-{l[-1][0]}", "mín", min(d for _, d in l))
