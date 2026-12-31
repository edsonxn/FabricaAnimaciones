# -*- coding: utf-8 -*-
"""¿El foco sigue a la gente? (30-dic, Ajolote: `camino` 894-980, la niña camina hacia la cámara y el foco se queda atrás)
  python foco_sigue.py <escena>[:foco_json[:toma_revelada]] …   Sin toma revelada la revela al vuelo. Lista los planos donde la cara más grande a la vista pasa de 2.5 px de desenfoque y nadie nítido la justifica."""
import builtins, json, os, sys
A = os.path.dirname(os.path.abspath(__file__)); import revelado
def kf(K, t):
    if not isinstance(K, list): return K
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: return y if b <= a else x + (y - x) * (t - a) / (b - a)
    return K[-1][1]
def mira(z):
    n, fj, rv = (z.split(":") + ["", ""])[:3]; fj = fj or n; F = json.load(open(f"{A}/previews/foco/{fj}.json", encoding="utf8"))
    if not rv:
        revelado.open = lambda p, *a, **k: builtins.open(p.replace(f"/foco/{n}.json", f"/foco/{fj}.json"), *a, **k); rv = f"{A}/toma/rev/_fs_{n}.json"; revelado.revela(n, None, rv, False)
    d = json.load(open(rv, encoding="utf8")); L = next(c for c in d["capas"] if c["tipo"] == "planos")["lista"]; P = next(c for c in d["capas"] if c["tipo"] == "pro")["lente"]; I = d["de"]; act = {c["id"]: c for c in d["capas"] if c["tipo"] == "actor"}; print("==", n)
    for i, p in enumerate(L):
        S = [x for x in F if x[1]["p"] == i]; B = []
        for t, q in S:
            zf = kf(P["foco"], t) * q["f"]; ap = kf(P["apertura"], t); V = [(a[0], a[1] - .09) for a in q["act"] if a[1] and a[1] > .3 and abs(a[2]) < .92 and abs(a[3]) < .95 and (a[4] is None or a[4] > .05)]
            if not V: continue
            b = {a: ap * abs(1 - zf / z) for a, z in V}; g = min(V, key=lambda x: x[1]); B.append((t - I, g[0], b[g[0]], g[1], zf, min(b, key=b.get), min(b.values()), [a for a, _ in V if a in act and revelado.voz(act[a], t)]))
        M = [x for x in B if x[2] > 2.5]
        if not M: continue
        w = max(M, key=lambda x: x[2]); c0, c1 = round((max(p["de"], I) - I) * 30 + .49), round(((L[i + 1]["de"] if i + 1 < len(L) else d["a"]) - I) * 30 + .49)
        solo = all(x[5] == x[1] or x[6] > 1.5 for x in M); print(f"  plano {i:2d} {c0}-{c1} ve a {p.get('a') or 'libre':8s} cara cercana {w[1]:8s} {len(M)}/{len(B)} muestras >2.5 px, peor {w[2]:.1f} px en +{w[0]:.2f} (cara a {w[3]:.1f} yd, foco a {w[4]:.1f}); distancia {B[0][3]:.1f}→{B[-1][3]:.1f}; habla {'/'.join(w[7]) or '-'}; nítido {w[5]} {w[6]:.1f} px {'★ NADIE NÍTIDO' if solo else ''}")
for z in sys.argv[1:]:
    try: mira(z)
    except Exception as x: print("==", z, "no se pudo:", repr(x)[:200])
