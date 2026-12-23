# -*- coding: utf-8 -*-
"""Prueba 2.5D de Kuriox (Ajolote, 22-dic-2026): un solo plano secuencia (plano_p.py) con el kit nucleo/acuarela25d.py."""
from escena_base import Escena, TL

import plano_p


def cuadro(t):
    return plano_p.cuadro(t)


class Mundo(Escena):
    def render(self, lz, t):
        return cuadro(t)


CLASES = {e["id"]: Mundo for e in TL["escenas"]}
