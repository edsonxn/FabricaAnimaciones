# -*- coding: utf-8 -*-
"""Tomas ya publicadas de mc_farlands con el aire nuevo (mismos mundos, misma cámara) para comparar antes/después."""
import json, os, sys
R = "C:/FabricaAnimaciones"; sys.path.insert(0, R + "/nucleo/atlas3d/minecraft")
import aire
AQ = os.path.dirname(os.path.abspath(__file__))
for n, h in (("T1", "dia"), ("T2", "dia"), ("T9b", "dorada"), ("T10", "nether"), ("T7", "dia")):
    d = json.load(open(f"{R}/videos/mc_farlands/atlas/tomas/{n}.json", encoding="utf-8"))
    json.dump(aire.pon(d, h), open(f"{AQ}/toma/{n}n.json", "w", encoding="utf-8"), ensure_ascii=False)
d = json.load(open(f"{AQ}/toma/T1n.json", encoding="utf-8"))
d["capas"].append(aire.texto("NOWHERE", en=[71, 31, 62], t0=13.2, t1=15.4, tam=.34, ancla="nowhere"))
d["capas"][-2]["hora"] = [[9, "dia"], [14.5, "dorada"]]
d["de"], d["a"] = 4.9, 14.95
json.dump(d, open(f"{AQ}/toma/T1p.json", "w", encoding="utf-8"), ensure_ascii=False)
