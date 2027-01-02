# -*- coding: utf-8 -*-
"""Datos de las seis MG nuevas (R48) de este video: los usa efectos.py. Hechos: dossier.md. FO3 y FO4 = contado por nosotros, no cita oficial."""
import os
import mg_fo_nunca as X
_P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pegatinas")


def medidor(): return X.medidor()
def llavero(): return X.llavero()
def diario(): return X.diario([("LOS PRIMEROS DÍAS", "Es mejor que tallar pisos", 0), ("DÍA 6", "¿Qué me hicieron?", 0),
                               ("DESPUÉS", "Solicito ingresar al equipo de científicos.", 1), ("AL FINAL", "Mi mente llegó al máximo hace dos días. Se está yendo muy rápido.", 1), ("HOY", "swann", 2)])
def urna(): return X.urna()
def dial(): return X.dial([("RADIO YERMO", .10), ("LAS DE SIEMPRE", .38)], ("AGATHA", .74))
def nucleos(): return X.nucleos(os.path.join(_P, "p3_nucleo.png"))


CASOS = dict(medidor=medidor, llavero=llavero, diario=diario, urna=urna, dial=dial, nucleos=nucleos)
