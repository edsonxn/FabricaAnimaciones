"""Nitidez por frase según el PLAN (sin colocar): python _nitidez_plan.py"""
import json, asignar_clips as A, _plan_clips as Q
from collections import defaultdict
M = {k.split("@")[0]: v.get("alto") for k, v in json.load(open("bodega/_crudo/_meta.json", encoding="utf-8")).items()}
DUR = {}
def clips():
    out = []
    for f, n, p in A.planos(): out.append(dict(archivo=f"{f}_{n}.mp4", frase=f, n=n, dur=p["b"] - p["a"], v=p["v"], caja=p["caja"]))
    return out
_j = json.load
C = clips()
A.json = type("J", (), dict(load=staticmethod(lambda fh: dict(clips=C)), dumps=json.dumps, dump=json.dump))
F = defaultdict(lambda: [0, 0, 0, 0])
for a, b, c, d, f, r in A.reparto():
    s = (b - a) - sum(max(0, min(b, z) - max(a, y)) for y, z in Q.TAPA)
    if s <= .02: continue
    x = F[f]; x[0] += s
    if not c: x[3] += s; continue
    h = int(M.get(c["v"]) or 1080) * (c["caja"][3] - c["caja"][1])
    if "FOTO" in c["v"]: x[1] += s
    elif h < 800: x[2] += s
    if r: x[3] += s
T = [sum(x[i] for x in F.values()) for i in range(4)]
print("visibles %.0f s · fotos %.1f %% · recortes %.1f %% · repite %.1f s" % (T[0], 100*T[1]/T[0], 100*T[2]/T[0], T[3]))
for f, x in F.items():
    if x[1] > .1 or x[2] > .1 or x[3] > .4: print(f"{f:9s} visible {x[0]:5.1f} foto {x[1]:5.1f} recorte {x[2]:5.1f} repite {x[3]:4.1f}  {sorted({c['v'] for c in C if c['frase']==f})}")
