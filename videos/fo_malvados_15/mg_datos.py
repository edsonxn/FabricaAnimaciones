# -*- coding: utf-8 -*-
"""Datos de las MG nuevas de este video (los usa efectos.py y la hoja de prueba). Textos de fuentes_wiki/."""
import os
import mg_fo_malvados as N
_P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pegatinas")
def p(s): return os.path.join(_P, s + ".png")
def recibo(dur=10.0):
    return N.recibo("CONTRATO DE COMPRAVENTA", ["Los representantes de la Legión", "compran a JEANNIE MAY CRAWFORD,", "del pueblo de Novac, la esclava", "CARLA BOONE y su hijo no nacido."],
                    [("Por la esclava", "1000 chapas"), ("Por el bebé", "500 chapas")], p("p15_jeannie"), (.485, .36, 1.7), "PAGADO", "M. Scribonius Libo Drusus"), dur
def identidad(dur=13.0):
    return N.identidad("JOHN HENRY EDEN", [("INFANCIA", "Kentucky", "NO HUBO"), ("PERRO", "Honey", "NO EXISTIÓ"), ("VIDA", "La suya", "COPIADA")], None, p("p10_eden"),
                       sub="PRESIDENTE", cara_real=(.5, .5, 1.0), sello="ES UNA COMPUTADORA"), dur
def cerebro(dur=9.0):
    return N.cerebro(), dur
def lata(dur=10.0):
    return N.lata("LONGNECK LUKOWSKI'S", "CARNE", [("Carne", 2), ("Rata topo", None), ("Necrófago", None)]), dur
def ventilacion(dur=10.0):
    return N.ventilacion(p("p3_oficina"), (.50, .42), rotulos=[(.60, .22, "PRESIDENTE"), (.24, .58, "GUARDIAS"), (.74, .62, "VICEPRESIDENTE")], tarda=3.0), dur
def correos(dur=9.0):
    return N.correos([("P. OWENS", "NIÑA ESTÚPIDA"), ("R. WEST", "¡ERES UNA SINTÉTICA!"), ("M. COLE", "NO VOY A MORIR POR TI")]), dur
def voces(dur=14.0):
    return N.voces([[("hombre", "Yo... no creo que pueda"), ("carne", "continuar."), ("maquina", "¿Continuar?")],
                    [("carne", "Fue una locura."), ("hombre", "Ahora lo veo.")],
                    [("mujer", "Locura."), ("maquina", "¿Locura?")],
                    [("hombre", "No hay esperanza.")],
                    [("carne", "Váyanse."), ("hombre", "Váyanse, mientras"), ("mujer", "todavía tengan esperanza.")]]), dur
CASOS = dict(recibo=recibo, identidad=identidad, cerebro=cerebro, lata=lata, ventilacion=ventilacion, correos=correos, voces=voces)
