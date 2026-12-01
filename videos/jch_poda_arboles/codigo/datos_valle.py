# -*- coding: utf-8 -*-
"""Exporta el valle real de Juchipila (de campana_dc_agua/datos: Copernicus GLO-30 + OSM) a valle.json para three.js.
Relieve 351x351 (±7 km, 40 m), calles, ríos y casas a ±3 km del centro. Coordenadas en metros, x = este, y = norte."""
import json
import os

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(AQUI, "..", "..", "campana_dc_agua", "datos")
R = 3200

z = np.load(os.path.join(SRC, "valle.npz"))["z"]
j = json.load(open(os.path.join(SRC, "valle.json"), encoding="utf-8"))
dentro = lambda p: abs(p[0]) < R and abs(p[1]) < R
red = lambda pts: [[round(x), round(y)] for x, y in pts]
out = {
    "medio": j["medio"], "n": j["n"], "zc": round(j["z_centro"], 1),
    "z": [round(float(v), 1) for v in z.ravel()],
    "calles": [{"a": c["ancho"], "p": red(c["pts"])} for c in j["calles"] if any(dentro(p) for p in c["pts"])],
    "rios": [{"t": r["tipo"], "p": red(r["pts"])} for r in j["rios"]],
    "casas": [[round(c["x"], 1), round(c["y"], 1), round(c["ang"], 3), c["fr"], c["pr"], c["al"]] for c in j["casas"]
              if abs(c["x"]) < R and abs(c["y"]) < R],
}
json.dump(out, open(os.path.join(AQUI, "valle.json"), "w"), separators=(",", ":"))
print("calles", len(out["calles"]), "ríos", len(out["rios"]), "casas", len(out["casas"]),
      f"{os.path.getsize(os.path.join(AQUI, 'valle.json')) / 1e6:.1f} MB")
