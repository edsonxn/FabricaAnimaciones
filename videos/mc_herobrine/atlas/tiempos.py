# -*- coding: utf-8 -*-
"""mc_herobrine · tiempos de las tomas Atlas amarrados a las PALABRAS de la voz (timeline.json de `fab.py tiempo`).
  w("intro_2", "thirty")          → segundo del VIDEO en que empieza esa palabra dentro de esa frase
  w("intro_2", "thirty", fin=True) → en que termina;  f("intro_2") → (t0, t1) de la frase
Todo en segundos del video; cada toma convierte a tiempo local con su inicio (tomas.py)."""
import json
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(os.path.join(AQUI, "..", "timeline.json"), encoding="utf-8"))
FR = {fr["key"]: fr for e in TL["escenas"] for fr in e["frases"]}
TOTAL = TL["total"]


def _n(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def f(clave):
    fr = FR[clave]
    return round(fr["t0"], 3), round(fr["t1"], 3)


def w(clave, palabra, n=1, fin=False):
    k = 0
    for x in FR[clave]["words"]:
        if _n(x["w"]) == _n(palabra):
            k += 1
            if k == n:
                return round(x["e"] if fin else x["s"], 3)
    raise KeyError(f"{clave}: «{palabra}» #{n} no está en {[x['w'] for x in FR[clave]['words']]}")
