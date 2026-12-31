# -*- coding: utf-8 -*-
"""Medición de los exteriores (no son tomas finales): python prueba_ext.py [alto] [muestras] → toma/ext_colina.json y toma/ext_arroyo.json"""
import sys, os; from comun1 import *
AL, MU = int((sys.argv + [1080])[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 16
OC = "Main-hand|Off-hand|Shield|Shoulder"; hay = lambda n: os.path.exists(f"{A}/npc/{n}.glb")
def pon(e, id, n, tr, ve=None, alto=1.98, **k):
    if not hay(n): print("falta", n); n = "marda"
    aj = f"{A}/npc/{n}.adj.json"; e.actor(id, f"{U}npc/{n}.glb", tr, ve=ve, oculta=k.pop("oculta", OC), altoYd=alto, **(dict(adjuntos=json.load(open(aj))) if os.path.exists(aj) else {}), **k)
def colina():
    e = escena("colina", 0, 8); OX, OZ = 19., -13.5
    pon(e, "hope", "hope", [(0, (18.05, -13.5), (20.6, -13.6))], [[0, "marda"]], 1.86); pon(e, "marda", "marda_mayor", [(0, [(0, 22.6, -13.7), (2.6, 20.75, -13.6)], "hope", dict(zancada=1.5))], [[0, "hope"]], 1.95)
    for k, n in enumerate(("pobre_a", "pobre_b", "pobre_c", "pobre_d", "pobre_a", "pobre_c")): x = 24.0 + k * 1.35; pon(e, f"f{k}", n, [(0, [(0, x, -13.6 + .25 * (-1) ** k), (3.2, x - 1.3, -13.6 + .2 * (-1) ** k)], (18, -13.5), dict(zancada=1.4))], [[0, "marda" if k == 0 else f"f{k-1}"]], 1.9)
    cam(e, 0, (31, 4.6, -21.5), (20, 1.7, -11), 44, (28, 3.4, -20.5), (20, 1.7, -12), 42); cam(e, 3, (18.9, 1.95, -15.6), (18.6, 1.45, -13.3), 48, (19.2, 1.9, -15.3), (18.9, 1.45, -13.4), 44); cam(e, 5.5, (16.9, 2.0, -12.3), (20.8, 1.55, -13.7), 36, (17.1, 1.95, -12.5), (20.8, 1.6, -13.7), 32)
    e.capas.append(dict(tipo="motas", u=e.uv(20, -13)[0], v=e.uv(20, -13)[1], yg=.3, radio=8, alto=3.5, n=40, color="#fff0c8", tam=.014, op=.35)); cierra(e, A + "/toma/ext_colina.json", AL, MU)
def arroyo():
    e = escena("arroyo", 0, 8); V = 1.35; g = lambda x, z, n=8: [(0, x, z), (n, x + V * n, z + .15)]
    for id, n, x, z in (("nuevo", "nuevo", -6., 3.), ("marda", "marda", -4.4, 3.1), ("olmo", "olmo", -5.2, 4.7), ("ines", "ines", -7.4, 4.1), ("sombra", "sombra", -6.4, 1.2), ("fen", "fendrel", -8.0, 2.2)): pon(e, id, n, [(0, g(x, z), (30, 3), dict(zancada=1.5))], [[0, "nuevo" if id != "nuevo" else (20, 0, 6)]], 1.98)
    cam(e, 0, (-19, 2.0, .5), (0, 3.2, 3.), 46, (-14, 1.9, .8), (6, 3.0, 3.), 44); cam(e, 3, (4.6, 1.9, 5.4), (-1.6, 1.5, 3.0), 42, (8.2, 1.9, 5.2), (2.0, 1.5, 3.0), 40); cam(e, 5.5, (8.6, 1.7, .6), (2.6, 1.6, 3.2), 34, (11.2, 1.7, .9), (5.2, 1.6, 3.2), 32)
    e.capas.append(dict(tipo="motas", u=e.uv(2, 3)[0], v=e.uv(2, 3)[1], yg=.3, radio=9, alto=4, n=60, color="#ffb27a", tam=.016, op=.45)); cierra(e, A + "/toma/ext_arroyo.json", AL, MU)
colina(); arroyo()
