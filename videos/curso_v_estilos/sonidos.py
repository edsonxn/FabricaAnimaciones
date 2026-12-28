# -*- coding: utf-8 -*-
MUSICA = dict(id="duo_promo_60__lyria_1", entra=.1, sale=1.4)
def eventos(P, T0, T1, total):
    c = [T0(f"p_{i}") for i in range(9)]; r = lambda p: P("p_7", p)
    e = [(i * .05, "pop", -10 - i) for i in range(6)] + [(x - .45, "swish", -11) for x in c[1:]]
    e += [(c[1] - .2, "rasga", -6), (c[1] + .1, "papel", -7), (c[1] + .45, "papel", -10), (c[1] + .5, "emu", -9)]
    e += [(c[2] - .2, "hoja", -5), (c[2] + .15, "pluma", -8), (c[2] + .8, "marca", -9), (c[2] + 1.5, "pluma", -12)]
    e += [(c[3] - .05, "escribe", -6), (c[3] + 1.0, "escribe", -8)]
    e += [(c[4] - .1, "gota", -3), (c[4] + .4, "pincel", -6), (c[4] + 1.6, "gota", -8)]
    e += [(c[5] - .3, "cortina", -7), (c[5] + .1, "zumbido", -10, dict(dur=1.8, sale=.4)), (c[5] + .5, "pop", -9)]
    e += [(c[6] - .1, "orbita", -7), (c[6] + .5, "cristal", -12)]
    e += [(r("salieron") - .1, "cristal", -4)] + [(r("salieron") + .05 + i * .06, "pop", -12) for i in range(6)] + [(r("receta") - .4, "swish", -8), (r("paleta") - .08, "pop", -6), (r("letra") - .08, "pluma", -8, dict(dur=.6)), (r("trazo") - .08, "pincel", -5), (r("movimiento") - .1, "orbita", -8)]
    return e + [(c[8], "cristal", -10), (P("p_8", "videofabrica") - .1, "logro", -9)]
