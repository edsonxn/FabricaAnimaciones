# -*- coding: utf-8 -*-
"""recorte_por de los clips con SUBTÍTULOS del juego (docs/estilo_secuencia_yt.md § «Subtítulos del juego», 30-nov-2026):
abajo = 1 − (y_min − 10)/H con el y_min de las cajas ajenas del tercio de abajo en previews/texto_clips_cajas.json.
Lo que no es subtítulo de abajo (rótulo, título, cartel del juego) se lista aparte para mirarlo a mano.
    python _recorte.py   → _recorte.json {beat: [0, arriba, 0, abajo]} + lista en pantalla"""
import json
import sys

sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo")
from texto_clips import CONF, _forma  # noqa: E402

MAX = 0.42          # más que esto se come el cuadro: mejor otra fuente
cajas = json.load(open("previews/texto_clips_cajas.json", encoding="utf-8"))
marcados = json.load(open("previews/texto_clips.json", encoding="utf-8"))
rec, aparte, grandes = {}, {}, {}
for k in marcados:
    info = cajas[k]
    W, H = info["W"], info["H"]
    ys, otros = [], []
    for s, cc in info["cuadros"]:
        for c in cc:
            if c[5] < CONF or not _forma(c, W, H):
                continue
            if c[1] > H * 0.6:
                ys.append(c[1])
            else:
                otros.append((s, c[4]))
    if ys:
        abajo = round(1 - (min(ys) - 10) / H, 3)
        (grandes if abajo > MAX else rec)[k] = abajo
    if otros:
        aparte[k] = otros[:3]
json.dump({k: [0, 0, 0, v] for k, v in rec.items()}, open("_recorte.json", "w", encoding="utf-8"), indent=1)
print(len(rec), "recortes por abajo:", ", ".join(f"{k[6:]}:{v}" for k, v in rec.items()))
print("DEMASIADO recorte (otra fuente):", grandes)
print("texto arriba/en medio (mirar a mano):")
for k, v in aparte.items():
    print(" ", k, v)
