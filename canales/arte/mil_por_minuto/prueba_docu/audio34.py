# -*- coding: utf-8 -*-
"""Audio de las pruebas 3 (10 ideas) y 4 (líneas de producción). python audio34.py 3|4"""
import os
import sys

from audio import AGUA, DING, POP, POP2, TICK, W1, W2, W3
from comun import RAIZ, mezclar_audio

MUS = os.path.join(RAIZ, "videos", "mpm_monster", "audio")
MAQ, MAQ2, GOLPE, GAS, SELLO = "mpm_cocacola__maquina", "mpm_takis__maquina", "mpm_takis__golpe_metal", "mpm_cocacola__gas", \
    "mpm_takis__sello"
FREIDORA, CHISPA, CLANG = "mpm_takis__freidora", "bt_jiggies_crueles__chispazo", "euphoria_robots__clang_1"


def ev3():
    e = [(0, .3, W1, .35), (0, .45, W2, .35), (0, 1.15, POP, .7)] + [(0, 2.0 + j * .5, TICK, .45) for j in range(3)]
    e += [(1, .5, POP, .45), (1, .8, W2, .35), (1, 1.2, POP2, .45), (1, 2.5, W3, .35), (1, 4.1, W1, .35)]
    e += [(2, .3, W3, .4), (2, .8, W1, .35), (2, 1.6, POP2, .45), (2, 2.2, TICK, .35)]
    e += [(3, .8 + j * .95, TICK, .5) for j in range(6)] + [(3, .2, W2, .3)]
    e += [(4, .2, POP, .5)] + [(4, 1.12 + j * 1.3, W1, .3) for j in range(4)] + [(4, 1.4 + j * 1.3, POP2, .45) for j in range(4)]
    e += [(5, .2 + j * .25, POP, .5) for j in range(3)] + [(5, 1.1, POP, .7)] + [(5, 1.2 + j * .1, TICK, .2) for j in range(11)]
    e += [(5, 2.4, POP, .6), (5, 3.5, W2, .4)] + [(5, 4.3 + j * .06, POP2, .18) for j in range(11)] + [(5, 5.3, POP, .6)]
    e += [(6, .4 + j * .15, POP2, .45) for j in range(3)] + [(6, 1.2, W3, .3), (6, 5.0, DING, .5)]
    e += [(7, .5 + j * .25, TICK, .18) for j in range(19)] + [(7, 5.4, DING, .45)]
    e += [(8, .3, W2, .3), (8, .9, POP, .45), (8, 1.0, AGUA, .3), (8, 2.6, W3, .35)]
    e += [(9, .4 + j * .15, POP, .45) for j in range(3)] + [(9, .9, W3, .35), (9, 6.4, DING, .4)]
    return e


def ev4():
    e = []
    for i in range(8):
        e.append((i, 0.0, MAQ if i % 2 == 0 else MAQ2, .22))
    e += [(0, .2 + k * 1.133, GOLPE, .22) for k in range(7)]
    e += [(1, .24 + k * 1.6, GAS, .3) for k in range(5)] + [(1, 1.0 + k * 1.6, SELLO, .2) for k in range(5)]
    e += [(2, .4, W2, .3), (2, 2.4, W3, .3)]
    e += [(3, .3, W1, .3), (3, 2.6, W3, .3)]
    e += [(4, 0.0, FREIDORA, .35)] + [(4, .3 + k * 1.4, SELLO, .25) for k in range(5)]
    e += [(5, .3 + k * 1.2, CLANG, .35) for k in range(7)]
    e += [(6, .5 + k * 1.0, CHISPA, .2) for k in range(7)]
    e += [(7, k * 1.556, GOLPE, .18) for k in range(6)]
    return e


if __name__ == "__main__":
    n = sys.argv[1]
    if n == "3":
        from demo3 import KIT
        mezclar_audio(KIT, ev3(), os.path.join(MUS, "lyria_tramo5.mp3"), "demo3_mg_ideas.mp4")
    else:
        from demo4 import KIT
        mezclar_audio(KIT, ev4(), os.path.join(MUS, "lyria_tramo7.mp3"), "demo4_mg_lineas.mp4", vol_mus=.24)
