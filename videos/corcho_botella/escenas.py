# -*- coding: utf-8 -*-
"""Qué pasa DENTRO de la botella al volar el CORCHO — ACUARELA 2.5D (estreno del kit: nucleo/acuarela25d.py + nucleo/ambientes25d.py).
Cada plano_*.py cubre un tramo y dibuja el cuadro entero: a gancho · b dentro · c bodega s. XIX · d pop · e ojo · f copa · g la fibra por dentro ·
h copa (Raúl, millón, agitar) · i la cucharita · j cierre."""
import importlib

from escena_base import Escena, TL

PLANOS = []
for nombre in ["plano_" + c for c in "abcdefghij"]:
    try:
        PLANOS.append(importlib.import_module(nombre))
    except ModuleNotFoundError as e:
        if e.name != nombre:
            raise
PLANOS.sort(key=lambda m: getattr(m, "T_INI", 0.0))


TRANS = 0.8      # cada plano entra sobre el anterior como acuarela que se desborda


def cuadro(t):
    from acuarela import H, W, pr, terminar
    from comun import desborde
    i = 0
    for k, p in enumerate(PLANOS):
        if t >= getattr(p, "T_INI", 0.0):
            i = k
    m = PLANOS[i]
    t0 = getattr(m, "T_INI", 0.0)
    if i > 0 and t < t0 + TRANS and getattr(m, "DESBORDE", True):
        return terminar(desborde(PLANOS[i - 1].cuadro_crudo(t), m.cuadro_crudo(t), pr(t, t0, t0 + TRANS), W / 2, H / 2), t)
    return m.cuadro(t)


class Mundo(Escena):
    def render(self, lz, t):
        return cuadro(t)


CLASES = {e["id"]: Mundo for e in TL["escenas"]}
