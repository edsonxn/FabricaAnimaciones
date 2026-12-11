# -*- coding: utf-8 -*-
"""Escribe busquedas.json (125 beats) a partir de _metraje_a.json (1-62) y _metraje_b.json (63-125) de los subagentes.
Cada entrada: {"url", "desde", "ve"} → {url, desde}; {"q": [...]} → lista de búsquedas de respaldo."""
import json
import os

aqui = os.path.dirname(os.path.abspath(__file__))
M = {}
for f in ("_metraje_a.json", "_metraje_b.json"):
    p = os.path.join(aqui, f)
    if os.path.exists(p):
        M.update({int(k): v for k, v in json.load(open(p, encoding="utf-8")).items() if str(k).isdigit()})
ruta = os.path.join(aqui, "busquedas.json")
d = json.load(open(ruta, encoding="utf-8"))
faltan = []
for k in list(d):
    if k.startswith("scene-"):
        n = int(k.split("-")[1])
        e = M.get(n)
        if not e:
            faltan.append(n)
        elif e.get("url"):
            d[k] = {"url": e["url"], "desde": float(e.get("desde", 0))}
        elif e.get("q"):
            d[k] = list(e["q"])
        else:
            faltan.append(n)
json.dump(d, open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(sum(1 for k in d if k.startswith("scene-")), "beats;", "sin entrada:", faltan)
