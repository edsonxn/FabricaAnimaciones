# -*- coding: utf-8 -*-
MUSICA = dict(id="duo_promo__lyria_2", desde=0.0, entra=.15, sale=1.6)
GEN = {
    "zumbido": ("Cute small cartoon bee buzzing in and hovering, soft, friendly", 1.8, 2),
    "celdas": ("Many soft wooden pops popping in rapid sequence, marimba-like, motion graphics", 1.4, 2),
    "pop": ("Clean round pop, flat motion graphics element appears", .5, 3),
    "cortina": ("Quick cascading soft clicks whoosh, tiles covering the screen", .8, 3),
    "tiempo": ("Fast time lapse whoosh with ticking clock spinning", 2.2, 1),
    "miel": ("Thick honey pouring and draining from a jar, glug, close", 2.2, 1),
    "cera": ("Small wax pieces being placed and pressed, soft clicks", 1.6, 1),
    "gota": ("Honey drops plopping into a small puddle, three plops", 1.0, 1),
    "error": ("Soft descending two-note wrong buzzer, friendly", .6, 1),
    "bien": ("Bright short correct ding, friendly", .6, 1),
    "junta": ("Two wooden pieces snapping together, satisfying click", .5, 1),
    "estira": ("Rubber band stretching out into a straight line and tight snap, clean", .9, 2),
    "teclas": ("Old computer keyboard typing quickly, 1990s", 1.6, 1),
    "corona": ("Tiny royal fanfare sparkle, cheerful, very short", 1.3, 1),
    "aterriza": ("Small soft bouncy landing, boing, gentle", .7, 1),
}
def eventos(P, T0, T1, total):
    K = lambda k, p, n=1: P("p_" + str(k), p, n)
    c = [K(0, "matematicas") - .3, T0("p_1") - .22, K(1, "asi") - .2, T0("p_2") - .22, T0("p_3") - .22, T0("p_4") - .22, K(4, "no", 3) - .3]
    e = [(x - .3, "cortina", -9) for x in c]
    e += [(.0, "zumbido", -7), (.3, "celdas", -10), (K(0, "forma") - .15, "pop", -5), (c[0] + .1, "pop", -9), (K(0, "dos") - .75, "tiempo", -8, dict(dur=2.0)), (K(0, "dos") - .75, "pop", -11), (K(0, "justificar") - .1, "bien", -14)]
    e += [(K(1, "fabricar") + .1, "miel", -4, dict(dur=1.7)), (K(1, "cera") - .2, "pop", -9), (K(1, "cera"), "cera", -7), (K(1, "carisimo") + .05, "pop", -9), (K(1, "sobra") - .35, "error", -7), (K(1, "comida"), "gota", -4), (K(1, "perdida") + .05, "junta", -4), (K(1, "perdida") + .3, "bien", -8)]
    t, q, h = K(2, "triangulos") - .25, K(2, "cuadrados") - .2, K(2, "hexagonos") - .2
    e += [(c[3], "celdas", -11), (K(2, "huecos") - .05, "error", -5), (K(2, "huecos") - .05, "pop", -8), (t, "celdas", -9, dict(dur=.6)), (t + .25, "bien", -12), (q, "celdas", -9, dict(dur=.6)), (q + .25, "bien", -11), (h, "celdas", -7, dict(dur=.8)), (K(2, "no") - .1, "bien", -7), (K(2, "no") - .1, "pop", -8)]
    e += [(c[4] + x, "pop", -11) for x in (.1, .22, .34)] + [(K(3, "guardar"), "miel", -11, dict(dur=1.0))] + [(K(3, "hexagono") - .45 + i * .2, "estira", -8 - i) for i in range(3)] + [(K(3, "gasta"), "bien", -9), (K(3, "siete") - .05, "pop", -5), (K(3, "dieciocho") - .05, "pop", -4)]
    e += [(K(4, "sospechaba") - .1, "pop", -7), (K(4, "treinta") - .15, "pop", -10), (K(4, "prueba") - .35, "tiempo", -9, dict(dur=1.4)), (K(4, "completa") + .1, "teclas", -9, dict(dur=1.5)), (K(4, "prueba") + .5, "celdas", -15), (K(4, "nueve") - .15, "bien", -5), (c[6] + .1, "celdas", -11), (c[6] - .05, "zumbido", -9, dict(dur=.9)), (c[6] + .5, "aterriza", -5), (K(4, "mejor") - .05, "corona", -5)]
    return e
