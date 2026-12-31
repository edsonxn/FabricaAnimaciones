# -*- coding: utf-8 -*-
"""CPU: escalones de UN cuadro en lo que deberia seguir igual (luz a destiempo, union mala del modo turbo, piso que cambia).
python -X utf8 ajo_union.py <mp4> <toma.json>  -> cuadros donde muchos bloques cambian de golpe, contra los 3 de antes y los 3 de despues.
No depende de la camara: compara el cambio del cuadro con el de sus vecinos en el MISMO bloque. Cada aviso se amplia a mano."""
import sys, os, json, cv2, numpy as np
f, J = sys.argv[1], json.load(open(sys.argv[2], encoding="utf8"))
v = cv2.VideoCapture(f); ant = None; D = []
while v.grab():
    g = cv2.resize(v.retrieve()[1], (640, 360), interpolation=3).astype(np.float32)
    D.append(np.zeros((18, 32)) if ant is None else np.abs(g - ant).mean(2).reshape(18, 20, 32, 20).mean((1, 3))); ant = g
D = np.array(D); n = len(D); cor = sorted(x for x in {0, n} | {int(np.ceil((p["de"] - J["de"]) * 30 - .01)) for c in J["capas"] if c.get("tipo") == "planos" for p in c["lista"]} if 0 <= x <= n); S = []
for a, b in zip(cor, cor[1:]):
    for k in range(a + 1, b):
        w = [j for j in range(k - 3, k + 4) if a < j < b and j != k]
        if len(w) < 2: continue
        q = D[w].max(0); z = (D[k] > 1.5 + 1.8 * q)
        if z.mean() >= (.02 if a + 1 < k < b - 1 else .08): S.append((k, round(k / 30, 2), "%d%%" % round(z.mean() * 100), round(float(D[k][z].mean()), 1), "a %d del corte" % min(k - a, b - k)))
print(os.path.basename(f), n, "cuadros · ESCALONES (cuadro, s, parte del cuadro, cambio):", S)
