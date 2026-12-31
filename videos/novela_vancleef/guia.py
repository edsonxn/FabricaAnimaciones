# -*- coding: utf-8 -*-
"""guía rápida de una toma: python guia.py escena → cortes de cámara y líneas, en segundos de la escena"""
import json, os, sys
A = os.path.dirname(os.path.abspath(__file__)); V = json.load(open(A + "/tiempos.json", encoding="utf8")); from libreto import E
for n in sys.argv[1:]:
    e = json.load(open(f"{A}/toma/{n}.json", encoding="utf8")); a = V["esc"][n][0]; P = next(c for c in e["capas"] if c["tipo"] == "planos")["lista"]
    D = {q[0]: json.load(open(A + "/voz.json", encoding="utf8")).get(q[0], {}).get("dur", 0) for q in E[n]["lineas"]}
    L = [(p["de"] - a, f"▣{i} {p.get('a') or p.get('quien') or 'libre'}{'/' + str(p['b']) if p.get('b') else ''}") for i, p in enumerate(P)] + [(V["voz"][q[0]] - a, f"{q[0]} {q[1]}({D[q[0]]:.1f}) {q[2][:38]}") for q in E[n]["lineas"]]
    print("══", n, f"{V['esc'][n][1] - a:.1f} s"); print(" · ".join(f"{x:.2f} {y}" for x, y in sorted(L)))
