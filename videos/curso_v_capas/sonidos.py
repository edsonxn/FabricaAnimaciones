# -*- coding: utf-8 -*-
MUSICA = dict(id="sextob_ciencias__lyria_tramo1", entra=.1, sale=1.4)
def eventos(P, T0, T1, total):
    k = lambda i, p, n=1: P(f"p_{i}", p, n); arm = k(0, "armada"); c = [T0(f"p_{i}") for i in range(6)]
    e = [(.28, "swish", -6), (.8, "pop", -6), (.95, "boing", -14), (arm - .25, "orbita", -7), (arm - .15, "swish", -6)] + [(k(0, "capas") - .3 + i * .07, "pop", -11 - i) for i in range(5)]
    e += [(c[1] - .5, "swish", -10), (k(1, "cielo") - .1, "orbita", -11), (k(1, "colinas") - .1, "swish", -9), (k(1, "colinas") + .15, "boing", -13), (k(1, "personaje") - .08, "boing", -7), (k(1, "luz") - .1, "cristal", -7), (k(1, "letras") - .08, "pop", -4), (k(1, "letras") + .1, "logro", -11)]
    e += [(c[2] + .3 + i * .58, "boing" if i in (1, 2) else "pop", -9) for i in range(5)]   # = EV(i) de escena.js (K.c2 + .55)
    e += [(c[3] - .5, "swish", -9), (k(3, "fondo") - .15, "swish", -6), (k(3, "cambias", 2) - .1, "swish", -6), (k(3, "mundo") - .2, "swish", -5), (k(3, "mundo"), "logro", -11)]
    e += [(c[4] + .02, "pop", -8), (c[4] + .05, "teclas", -13, dict(dur=max(.6, k(4, "espanol") - c[4]), sale=.1)), (k(4, "espanol") + .1, "pop", -7), (k(4, "espanol") + .62, "orbita", -7), (k(4, "programa") - .1, "boing", -11)]
    e += [(c[5] - .45, "swish", -8), (c[5], "cristal", -9), (P("p_5", "videofabrica") - .1, "logro", -9), (P("p_5", "empiezas") - .1, "pop", -10)]
    return e
