"""Cuarto pedido: la gallina que se posa en el puño de Thralldos (escena 4). python exp/exporta4.py"""
import sys, time; sys.argv = sys.argv[:1]
from exporta import *
if __name__ == "__main__":
    classic.carga()
    try:
        P = "creature/chicken/"; m = oye(idn, P + "chicken.m2"); T = [oye(idn, P + f) for f in ("chicken.blp", "chickenwhite.blp", "chickenskin.blp", "chicken_white.blp", "chickenskinwhite.blp", "chickenbrown.blp", "chickenblack.blp")]; T = [t for t in T if isinstance(t, int)]
        if isinstance(m, int): oye(saca.m2, m, "gallina", tuple(T[:1]))
        for f in ("chickendeatha", "chickenwounda", "chickenidle1", "chickenaggro", "chickena", "chickenstanda"):
            i = oye(idn, f"sound/creature/chicken/{f}.ogg")
            if isinstance(i, int): oye(saca.son, i, f"gallina_{f}.ogg")
    finally: puente.cerrar()
