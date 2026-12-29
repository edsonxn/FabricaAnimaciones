# -*- coding: utf-8 -*-
"""Calles tapadas y rutas del carrito, sobre las calles reales → codigo/datos.json (metros: x oriente, y norte)."""
import json, math, os
from rutas import Red
from cierres import ROJAS, NARANJAS
R = Red(); T = ROJAS + NARANJAS; via = lambda *q, c=(): sum((R.ruta(a, b, c)[1][(1 if i else 0):] for i, (a, b) in enumerate(zip(q, q[1:]))), [])
L = lambda p: round(sum(math.dist(a, b) for a, b in zip(p, p[1:])), 1)
D = {"rojas": [R.tramo(*x) for x in ROJAS], "naranjas": [R.tramo(*x) for x in NARANJAS],
     "entra1": via((-250, -366), (-124, -369)),                                   # llega por Bonifacio Falcón y topa
     "entra2": via((-124, -369), (-89, -569), c=T),                               # se devuelve y prueba por abajo
     "vuelta": via((-16, -375), (-19, -524), (80, -532), (95, -380), (-16, -375), c=T),   # la manzana libre de junto
     "norte": R.tramo((-81, -371), (-70, -270)), "sur": R.tramo((-88, -517), (-89, -569)),
     "directa": R.tramo((-49, -677), (117, -718)), "desvio": via((-49, -677), (117, -718), c=ROJAS)}
for k, v in D.items(): print(k, [L(p) for p in v] if k in ("rojas", "naranjas") else (L(v), len(v), v[0], v[-1], v if len(v) < 30 else ''))
json.dump(D, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "datos.json"), "w"))
