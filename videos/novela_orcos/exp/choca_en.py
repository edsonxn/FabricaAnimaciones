"¿alguna frase en inglés se encima con la siguiente o se sale de la escena?"
import json, sys, soundfile as sf
W = json.load(open("tiempos_voz.json", encoding="utf-8")); E = {}
U = json.load(open("audio/en/dur.json", encoding="utf-8")); A = json.load(open("audio/lineas/dur.json", encoding="utf-8")); A.update(json.load(open("audio/lineas/dur_resto.json", encoding="utf-8")))
import re; T = {}
for k, v in A.items(): T.setdefault((re.sub(r"\[[^\]]*\]\s*", "", v["texto"])), []).append(k)
for n in range(1, 13):
    L = W[str(n)]
    for (t, d, x), b in zip(L, L[1:] + [None]):
        K = [k for k in T.get(x, []) if k in U and abs(A[k]["dur"] - d) < .03]
        if not K or not b or b[0] - t < .3: continue
        e = U[K[0]]["dur"]
        if t + e > b[0] + .02: print(n, K, x, f"termina {t + e:.2f} y la otra empieza {b[0]:.2f}", U[K[0]]["texto"])
