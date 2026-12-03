# -*- coding: utf-8 -*-
"""Línea de tiempo GLOBAL de la demo (la comparten atlas/tomas.py y montaje.py): dónde empieza cada frase de la voz.
Las tomas de ElevenLabs traen ~0,45 s de silencio al final; aquí van los respiros extra y la estática de sintonía (modo B:
antes del saludo y antes de la despedida)."""
import json
import os
import re
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
FR = json.load(open(os.path.join(AQUI, "voz", "frases.json"), encoding="utf-8"))
SINT = .9                                    # estática de sintonía (fx_radio.sintonia) antes de f00 y f14
PAUSA = {0: .35, 2: .25, 4: .3, 5: .3, 7: .1, 8: .15, 9: .45, 11: .3, 13: .2}     # respiro DESPUÉS de la frase i
INICIO = .35

INI, FIN = [], []
_t = INICIO
for f in FR:
    if f["filtro"].endswith("+sint"):
        _t += SINT
    INI.append(round(_t, 3))
    FIN.append(round(_t + (f["palabras"][-1][2] if f["palabras"] else f["dur"]), 3))
    _t += f["dur"] + PAUSA.get(f["i"], .08)
TOTAL = round(_t + .9, 3)


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def W(i, pal, n=0):
    """inicio GLOBAL de la n-ésima palabra de la frase i que empieza por `pal` (sin acentos)."""
    p = _n(pal)
    hits = [s for w, s, e in FR[i]["palabras"] if _n(w).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"f{i:02d}: no está «{pal}» ({FR[i]['texto'][:60]}…)")
    return round(INI[i] + hits[n], 3)


def WE(i, pal, n=0):
    """fin GLOBAL de esa palabra."""
    p = _n(pal)
    hits = [e for w, s, e in FR[i]["palabras"] if _n(w).startswith(p)]
    return round(INI[i] + hits[n], 3)


if __name__ == "__main__":
    for i, f in enumerate(FR):
        print(f"f{i:02d} {INI[i]:7.2f} → {FIN[i]:7.2f}  {f['texto'][:70]}")
    print("TOTAL", TOTAL)
