# -*- coding: utf-8 -*-
"""Datos de las cinco MG nuevas de este video (los usa efectos.py y la hoja de prueba)."""
import os
import mg_fo_secretos as N
_P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pegatinas")
def p(s): return os.path.join(_P, s + ".png")
def prenda(dur=12.0):
    return N.prenda([("Guantes de cuero", ""), ("Sombrero de vaquero", ""), ("Traje de refugio", ""), ("Gafas de sol", ""), ("Vagón de metro", "")],
                    p("p1_linea"), "CABEZA", "BRAZO", "VAGÓN DE METRO", "DLC03MetroCarArmor"), dur
def cartas(dur=16.0):
    return N.cartas([("CARTA 1", "Quédate en Megatón. Pronto mandaré por ti."), ("CARTA 2", "El dolor de tu ausencia a veces me paraliza."),
                     ("CARTA 3", "Mi pajarito cantor…"), ("CARTA 4", "Vuela libre, mi pajarito. No me esperes más.")], "TE DEJÓ"), dur
def vigilancia(dur=13.0):
    return N.vigilancia([("DIAMOND CITY", 4, p("p2_cuervos"), (.5, .45, 1.15)), ("GOODNEIGHBOR", 3, p("p2_goodneighbor"), (.5, .45, 1.1)),
                         ("COVENANT", 1, p("p2_covenant"), (.5, .5, 1.1))], total="14 PÁJAROS EN TODA LA COMMONWEALTH"), dur
def avistamientos(dur=14.0):
    return N.avistamientos([("DIAMOND CITY", "GUARDIA", p("p3_guardia"), (.415, .30, 3.6), (.42, .43, .17)),
                            ("GOODNEIGHBOR", "VAGABUNDO", p("p3_vago"), (.52, .42, 3.6), (.49, .48, .13)),
                            ("GUARIDA DE LOS RECUERDOS", "CLIENTE", p("p3_guarida"), (.5, .5, 1.2), None),
                            ("BUNKER HILL", "CARAVANERO", p("p3_caravana"), (.61, .24, 3.6), (.44, .49, .14))]), dur
def entregas(dur=14.0):
    return N.entregas(("RED TOURETTE", p("p5_red"), (.5, .3, 1.7)), ("TOWER TOM", p("p5_tom"), (.5, .3, 1.7)), "LILY TOURETTE"), dur
CASOS = dict(prenda=prenda, cartas=cartas, vigilancia=vigilancia, avistamientos=avistamientos, entregas=entregas)
