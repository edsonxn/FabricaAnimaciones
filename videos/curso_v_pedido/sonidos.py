# -*- coding: utf-8 -*-
# clip_1.mp3 = el sonido real de «Las abejas» (28,72-35,8 s), para que el resultado se OIGA
MUSICA = dict(id="guia_ieez_50__lyria_tramo2", entra=.1, sale=1.4)
def huecos(P, T0, T1, total): return [(T1("a_4") + .05, T0("b_0") - .15, -60)]
def eventos(P, T0, T1, total):
    k = lambda i, p, n=1: P(f"a_{i}", p, n); s = [T0(f"a_{i}") - .3 for i in range(5)]; clip = T1("a_4") + .12; ped = k(0, "pedido") - .1
    e = [(.02, "logro", -12), (.7, "swish", -7), (1.1, "teclas", -10, dict(dur=max(.5, ped + .3 - 1.1), sale=.1)), (ped + .42, "pop", -5)] + [(x - .1, "swish", -7) for x in s[1:]] + [(x + .1, "pop", -10) for x in s[1:]]
    e += [(s[1] + .4, "teclas", -13, dict(dur=1.0, sale=.2)), (k(1, "dato") - .1, "marca", -7), (k(1, "dato") + .1, "marca", -9), (k(1, "revisado") - .25, "sello", -6), (k(1, "revisado") - .05, "sello", -6)]
    e += [(s[2] + .1, "zumbido", -15, dict(dur=2.5, sale=.5))] + [(P("a_2", p) - .02, "celdas", -12, dict(dur=.35)) for p in ("cada", "marca", "exacto", "mueve")]
    e += [(k(3, "escenas") - .1, "pop", -6), (k(3, "musica") - .1, "logro", -9), (k(3, "efectos") - .1, "boing", -6), (k(3, "efectos") + .1, "pop", -8)]
    e += [(k(4, "revisas") - .1, "marca", -7), (k(4, "revisas"), "pop", -8), (k(4, "corriges") + .1, "bien", -9), (k(4, "corriges") + .2, "boing", -7), (clip - .3, "swish", -5), (clip, "clip", -2.5, dict(dur=T0("b_0") - .1 - clip, entra=.05, sale=.3))]
    return e + [(T0("b_0") - .45, "swish", -7), (P("b_0", "videofabrica") - .1, "logro", -9), (T0("b_0") + .3, "pop", -10)]
