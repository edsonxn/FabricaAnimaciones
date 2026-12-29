# -*- coding: utf-8 -*-
"""Ajusta beats.json: el corte cae en «Número N.» (inicio de cada escena) y ningún beat pasa de ~10,6 s (se parte en punto o coma).
Correr UNA vez tras `beats`; después NO volver a correr `beats`."""
import json
tl = json.load(open("timeline.json", encoding="utf-8"))
b = json.load(open("beats.json", encoding="utf-8")); L = isinstance(b, list); B = b if L else b["beats"]
W = [w for e in tl["escenas"] for f in e["frases"] for w in f["words"]]
fin = B[-1]["t1"]
C = [x["t0"] for x in B[1:]]
for e in tl["escenas"][1:]:
    s = e["frases"][0]["words"][0]["s"] - .12
    C.remove(min(C, key=lambda c: abs(c - s))); C.append(s)
C = sorted(C)
# cortes demasiado pegados a otro
fijos = {round(e["frases"][0]["words"][0]["s"] - .12, 3) for e in tl["escenas"][1:]}
k = 0
while k < len(C) - 1:
    if C[k + 1] - C[k] < 4.0:
        q = k + 1 if round(C[k], 3) in fijos else k
        if round(C[q], 3) not in fijos:
            C.pop(q); continue
    k += 1
def parte(a, z):
    if z - a <= 10.6: return []
    m = (a + z) / 2
    op = [(abs((w["e"] + n["s"]) / 2 - m) - (1.6 if w["w"][-1] in ".?!:" else 0), n["s"] - .06) for w, n in zip(W, W[1:])
          if w["w"][-1] in ".,:?!" and a + 3.5 < n["s"] < z - 3.5]
    if not op: return []
    c = min(op)[1]; return parte(a, c) + [c] + parte(c, z)
T = [0.0] + C + [fin]; D = []
for a, z in zip(T, T[1:]): D += [a] + parte(a, z)
D += [fin]
out = [dict(id=f"scene-{i + 1:03d}", t0=round(a, 3), t1=round(z, 3), tipo="video", clip_s=8,
            texto=" ".join(w["w"] for w in W if a <= w["s"] + .001 < z)) for i, (a, z) in enumerate(zip(D, D[1:]))]
json.dump(out if L else {**b, "beats": out}, open("beats.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
d = [x["t1"] - x["t0"] for x in out]; print(len(out), "beats", round(min(d), 1), round(max(d), 1))
