# -*- coding: utf-8 -*-
"""Las lámparas que cambian junto a un corte cambian EN el corte (30-dic, Ajolote: en `encargo` 260 y 1286-1287 salían con la luz del plano vecino).
  python luz_corte.py toma/<e>.json …     corrige en su sitio; las que cambian lejos de un corte (p. ej. la mecha que explota en canon) no se tocan."""
import json, math, sys
def encaja(e, cerca=3.5):
    I = e["de"]; C = sorted({math.ceil((q["de"] - I) * 30 - 1e-3) for c in e["capas"] if c["tipo"] == "planos" for q in c["lista"]}); o = []
    for c in e["capas"]:
        if c["tipo"] != "lampara" or not isinstance(c.get("int"), list): continue
        k = c["int"]
        for i in range(len(k) - 1):
            a, b = ((k[j][0] - I) * 30 for j in (i, i + 1))
            if not 0 <= b - a < 1.5 or k[i][1] == k[i + 1][1] or not C: continue
            N = min(C, key=lambda n: abs(n - .5 - (a + b) / 2))
            if N <= 0 or abs(N - .5 - (a + b) / 2) > cerca or (N - 1 < a and b < N): continue
            x, y = I + (N - .8) / 30, I + (N - .2) / 30
            if (i and k[i - 1][0] >= x) or (i + 2 < len(k) and k[i + 2][0] <= y): o.append(f"¡{N} no cabe!"); continue
            k[i][0], k[i + 1][0] = round(x, 5), round(y, 5); o.append(f"{a:.1f}>{b:.1f} → corte {N}")
    return o
if __name__ == "__main__":
    for f in sys.argv[1:]:
        t = open(f, encoding="utf8").read(); e = json.loads(t); o = encaja(e); print(f, "·", ", ".join(o) or "nada")
        if o: json.dump(e, open(f, "w", encoding="utf8"), ensure_ascii=t.isascii())
