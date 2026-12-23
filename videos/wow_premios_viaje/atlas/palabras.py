# -*- coding: utf-8 -*-
"""Palabras con su segundo LOCAL de cada toma:  python videos/wow_premios_viaje/atlas/palabras.py [T …]"""
import json, os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
import reparto
F = {f["key"]: f for e in json.load(open(os.path.join(A, "..", "timeline.json"), encoding="utf-8"))["escenas"] for f in e["frases"]}
S, ks = reparto.segundos(), list(F)
for n, k0, _, k1, _ in reparto.TOMAS:
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    a, b = S[n]; print(f"## {n} {a:.2f} · {b - a:.2f} s")
    for k in ks[ks.index(k0):ks.index(k1) + 1]: print("  ", k, " ".join(f"{w['w']}[{w['s'] - a:.2f}]" for w in F[k]["words"]))
