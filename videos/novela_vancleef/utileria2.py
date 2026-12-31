# -*- coding: utf-8 -*-
"""Utilería de mano de la parte 1: python utileria2.py → set/{martillo,cucharon,cajon,plato}.glb y set/arma_*.glb (sacadas del reparto). Mango a lo largo de X, agarre en el origen."""
import io, os, sys, numpy as np
from PIL import Image
import utileria1 as Q; from utileria1 import nuevo, giro, metal, disco, A, sets1; import sets2, viste
E = lambda g, ax: viste._eje(ax, g); X90 = E(-90, (0, 0, 1))      # +y → +x
def madera(s, c=(.80, .62, .42)): return s.textura(sets2.tx("deadminecarvedlog", c=c), "madera_mango")
def martillo():
    s, v = nuevo(); m = madera(s); f = s.textura(metal((104, 106, 112)), "fierro", .45); giro(s, [(0, -.055), (.018, -.055), (.021, -.02), (.016, .12), (.017, .30), (0, .30)], m, "mango", n=14, eje=X90)
    sets2.viga(s, (.30, -.085, 0), (.30, .075, 0), .062, .062, f, .3, "cabeza", (1, 0, 0)); sets2.viga(s, (.30, .07, 0), (.30, .13, 0), .05, .018, f, .3, "una", (1, 0, 0)); s.guarda(A + "/set/martillo.glb")
def cucharon():
    s, v = nuevo(); f = s.textura(metal((128, 118, 104)), "peltre", .5); giro(s, [(0, -.12), (.010, -.12), (.012, 0), (.009, .34), (0, .34)], f, "mango", n=12, eje=X90); giro(s, [(.0, -.055), (.035, -.05), (.058, -.025), (.066, .008), (.060, .008), (.05, -.02), (0, -.044)], f, "cazo", (.395, -.004, 0), 24); disco(s, .056, -.006, s.textura(Image.new("RGB", (8, 8), (146, 90, 42)), "caldo", .35), "caldo", c=(.395, 0, 0)); s.guarda(A + "/set/cucharon.glb")
def cajon():
    """cajón de la mesa de Edwin, abierto: por dentro .52 x .36 yd a la vista y otros .10 metidos en el mueble (+z local = hacia el mueble); trae su boca oscura y el travesaño de arriba (29-dic, Ajolote: flotaba 5 cm delante del mueble cerrado). Va en (4.64, 3.56, 1.5) con giro 90: las medidas de la boca siguen la cara inclinada del pedestal derecho"""
    s, v = nuevo(); m = madera(s, (.62, .46, .32)); up = (0, 1, 0)
    for i in range(4): sets2.viga(s, (-.268, .012, -.125 + i * .125), (.268, .012, -.125 + i * .125), .124, .022, m, .8, "fondo")
    for z in (-.195, .305): sets2.viga(s, (-.279, .075, z), (.279, .075, z), .022, .13, m, .8, "costado")
    for x in (-.273, .273): sets2.viga(s, (x, .075, -.2), (x, .075, .31), .022, .13, m, .8, "frente")
    s.guarda(A + "/set/cajon.glb")
    s, v = nuevo(); m = madera(s, (.62, .46, .32)); neg = s.textura(Image.new("RGB", (8, 8), (7, 5, 4)), "boca_oscura")      # aparte: en papi el cajón ya está tirado en el suelo
    sets2.viga(s, (-.279, .100, .264), (.279, .100, .264), .014, .19, neg, 1., "boca", (0, .98, -.18)); sets2.viga(s, (-.284, .203, .240), (.284, .203, .240), .035, .022, m, .8, "travesano")
    s.guarda(A + "/set/boca_cajon.glb")
def flecha():
    """clavada: la punta en el origen, el astil hacia -x y un poco arriba (viene de un tejado)"""
    s, v = nuevo(); m = madera(s, (.72, .52, .36)); r = s.textura(Image.new("RGB", (8, 8), (150, 26, 24)), "pluma"); M = E(-24, (0, 0, 1)) @ E(90, (0, 0, 1)); giro(s, [(0, -.04), (.009, -.04), (.009, .62), (0, .62)], m, "astil", n=10, eje=M)
    for g in (0, 120, 240):
        q = M @ E(g, (0, 1, 0)); P = [q @ np.array(p) for p in ((.006, .44, 0), (.042, .50, 0), (.042, .61, 0), (.006, .60, 0))]; P = [p.tolist() for p in P]; s.malla(P + P, [(q @ np.array([0, 0, 1.])).tolist()] * 4 + [(q @ np.array([0, 0, -1.])).tolist()] * 4, [[0, 0], [1, 0], [1, 1], [0, 1]] * 2, [[0, 1, 2], [0, 2, 3], [6, 5, 4], [7, 6, 4]], r, "pluma")
    s.guarda(A + "/set/flecha.glb")
def barril_rueda():
    """el barril de pólvora centrado y con radio 1: rueda con la capa `dados` (r = su radio en yardas)"""
    g = os.path.join(sets1.WX, "world/generic/human/passivedoodads/deadminepowderkeg/deadminepowderkeg.glb"); s = nuevo()[0]; lo, hi = viste.caja(g); c = (np.array(lo) + np.array(hi)) / 2; k = 1 / .27
    for n, (P, N, U, I, m) in enumerate(viste.piezas(g, None)): s.malla((P - c) * k, N, U, I, s.textura(Image.open(io.BytesIO(m[0])), f"b{n}", .8, alfa=m[1] == "MASK"), "barril")
    [m.update(alphaMode="MASK", alphaCutoff=.5) for m in s.J["materials"] if m.get("alphaMode") == "BLEND"]; s.guarda(A + "/set/barril_rueda.glb")
def armas():
    for n, g, re_ in (("garrote", "defias_a", "Main-hand"), ("daga", "sombra", "Main-hand"), ("baston", "ines", "Main-hand"), ("fusil", "olmo", "Main-hand"), ("espada_gryan", "gryan", "Main-hand")):
        s = nuevo()[0]; L = []
        for P, N, U, I, m in viste.piezas(f"{A}/npc/{g}.glb", "^[qpv]_.*[0-9]$|Head_|Off-hand|Shoulder"):
            i = s.textura(Image.open(io.BytesIO(m[0])), f"{n}_{len(L)}", .6, alfa=m[1] == "MASK"); s.malla(P, N, U, I, i, n); L.append(P)
        s.guarda(f"{A}/set/arma_{n}.glb"); V = np.concatenate(L); print(n, V.min(0).round(2), V.max(0).round(2))
def arco():
    """arco sencillo de los Defias: palo a lo largo de Y, agarre en el origen, cuerda hacia -x"""
    s, v = nuevo(); m = madera(s, (.66, .44, .30)); c = s.textura(Image.new("RGB", (8, 8), (214, 204, 180)), "cuerda"); a = np.linspace(-1, 1, 15); P = np.stack([-.24 * a ** 2 + .05 * abs(a) ** 6, a * .72, a * 0], -1)
    for i in range(14): g = .034 - .016 * abs(a[i] + a[i + 1]) / 2; sets2.viga(s, P[i], P[i + 1] + (P[i + 1] - P[i]) * .1, g, g, m, .5, "palo", (0, 0, 1))
    sets2.viga(s, P[0], P[-1], .006, .006, c, .5, "cuerda", (0, 0, 1)); s.guarda(A + "/set/arco.glb")
if __name__ == "__main__": martillo(); cucharon(); cajon(); arco(); flecha(); barril_rueda(); armas()
