# -*- coding: utf-8 -*-
"""Piezas chicas de la primera mitad (27-dic): python piezas_p1.py → set/tabla_clavo.glb = el tablón que Edwin tiene sobre el banco, con el clavo justo donde pega su martillo (medido con nucleo/atlas3d/mide_pieza.py)."""
import os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A]
from PIL import Image
from sets1 import nuevo; from sets2 import tx, viga, dobles
def tabla_clavo():
    """en coordenadas de la cubierta, menos (9.25, 3.17, 11.65) = la cabeza del clavo"""
    s, v = nuevo(); tabla = s.textura(tx("dreadnaughtdeck", c=(1.0, .92, .78)), "tabla_obra"); palo = s.textura(tx("deadminecarvedlog", c=(.70, .54, .38)), "palo_obra"); fi = s.textura(Image.new("RGB", (8, 8), (112, 112, 120)), "clavo", .4)
    viga(s, (-.20, -.50, -.22), (-.20, .14, -.22), .30, .10, tabla, 1.4, "tablon_clavado", (0, 0, 1)); viga(s, (-.20, -.50, .10), (-.20, .12, .10), .30, .10, tabla, 1.4, "tablon_clavado", (0, 0, 1)); viga(s, (-.20, -.50, .42), (-.20, .15, .42), .30, .10, tabla, 1.4, "tablon_clavado", (0, 0, 1))
    viga(s, (-.31, -.16, -.42), (-.31, -.16, .62), .10, .14, palo, 1., "travesano"); viga(s, (-.24, -.52, -.42), (-.24, -.52, .62), .22, .10, palo, 1., "zoclo")
    for z, x in ((0, 0.), (-.22, -.12), (.10, -.12), (.42, -.12)): viga(s, (-.15, 0, z), (x, 0, z), .022, .022, fi, 1., "clavo"); viga(s, (x - .014, 0, z), (x, 0, z), .06, .06, fi, 1., "clavo")
    dobles(s); s.guarda(A + "/set/tabla_clavo.glb")
tabla_clavo()
