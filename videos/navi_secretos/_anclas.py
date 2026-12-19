# -*- coding: utf-8 -*-
"""Revisa TODAS las anclas de efectos.py contra la voz transcrita, sin renderizar (lista todas las malas de una vez):
python _anclas.py"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
sys.path.insert(0, AQUI)
import secuencia_fx as SF  # noqa: E402

malas = []
_orig = SF.Capa.ancla


def ancla(self, x):
    try:
        return _orig(self, x)
    except SystemExit as e:
        if str(e) not in malas:
            malas.append(str(e))
        return 0.0


SF.Capa.ancla = ancla
try:
    SF.cargar()
except SystemExit as e:
    malas.append("(otro) " + str(e))
for m in malas:
    print("MALA:", m)
print(len(malas), "anclas malas")
