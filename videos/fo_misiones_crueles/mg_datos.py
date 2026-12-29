# -*- coding: utf-8 -*-
"""Datos de las seis MG nuevas (R48) de este video: los usa efectos.py. Datos y citas: misiones.md."""
import os
import mg_fo_misiones as X
_P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pegatinas")


def p(s): return os.path.join(_P, s + ".png")
def etiqueta(): return X.etiqueta("REY", "700", "GRATIS")
def menu(): return X.menu("ULTRA\nLUXE", "LOS GUNDERSON", [("El hijo", "500"), ("El padre", "1 000"), ("Los dos", "1 500")])
def palanca(): return X.palanca(("COSECHA", "espiga"), ("FAMILIA", "gente"))
def placa(): return X.placa(("PALADÍN", "DANSE"), ("PALADÍN", "TÚ"), ("SU RANGO", "SU CUARTO", "SU SERVOARMADURA"))
def borrado(): return X.borrado("BIOCIENCIA · INICIATIVA WARWICK", [("ETAPA 2", "Capturar a Roger Warwick. Interrogarlo para aprender su vida y su familia."), ("ETAPA 6", "Recuperar al sintético. Borrar toda evidencia en la superficie.")])
def relicario(): return X.relicario((p("p1_calavera"), (.44, .47, 1.7), "AVERY", "LA DEL SÓTANO"), (p("p1_avery"), (.47, .42, 1.8), "«AVERY»", "LA DEL MUELLE"))


CASOS = dict(etiqueta=etiqueta, menu=menu, palanca=palanca, placa=placa, borrado=borrado, relicario=relicario)
