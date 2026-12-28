# -*- coding: utf-8 -*-
MUSICA = dict(id="guia_ieez_50__lyria_tramo2", desde=0.0, entra=.15, sale=1.6)
GEN = {
    "escribe": ("Chalk writing quickly on a school blackboard, several short strokes and taps, close dry", 1.2, 3),
    "raya": ("Chalk scribbling fast hatching back and forth on blackboard, close dry", 1.4, 2),
    "linea": ("One long smooth chalk line drawn on blackboard, soft scrape, no squeak, close", 1.0, 2),
    "toque": ("Single short chalk tap on blackboard, dry click", .5, 2),
    "paso": ("Soft air whoosh, camera pan, gentle, short", .8, 2),
    "agua": ("Small magical water shimmer inside a stone well, gentle drip echo", 1.6, 1),
    "satelite": ("Tiny cute satellite beeps in space, two soft beeps, clean", 1.2, 1),
    "cuenta": ("Fast sequence of chalk ticks tapping on blackboard accelerating, counting", 1.8, 1),
    "timbre": ("Old school hand bell ringing cheerfully twice, distant, warm", 1.6, 1),
}
def eventos(P, T0, T1, total):
    K = lambda k, p, n=1: P("p_" + str(k), p, n)
    e = [(.12, "escribe", -9), (.5, "linea", -13), (K(0, "bibliotecario") - .5, "raya", -10), (K(0, "midio"), "cuenta", -12, dict(dur=1.25)), (K(0, "tierra") + .45, "escribe", -11), (K(0, "palo") - .12, "toque", -5), (K(0, "palo") + .06, "linea", -11, dict(dur=.3))]
    er, dia, s7, do, sa = K(1, "eratostenes"), K(2, "dia"), K(3, "siete"), K(4, "doscientos"), K(5, "satelites")
    e += [(x, "paso", -13) for x in (er - .45, K(1, "ilumina") - .7, K(1, "ahi") - .1, dia - .5, s7 - .15, do - .7, K(4, "estadios") - .1, K(4, "cuarenta") - .5, sa - .85, K(5, "ocho") + .95)]
    e += [(er - .1, "linea", -9), (er + .5, "raya", -11), (er + 1.4, "linea", -11), (K(1, "siena") - .1, "escribe", -9), (K(1, "mediodia"), "escribe", -11), (K(1, "sol") - .15, "raya", -8), (K(1, "derecho") - .1, "linea", -9), (K(1, "ilumina") + .1, "agua", -5), (K(1, "palo") - .2, "linea", -7), (K(1, "no") + .05, "linea", -10), (K(1, "no") + .35, "escribe", -8)]
    e += [(dia - .1, "linea", -10), (dia + .3, "raya", -12), (K(2, "alejandria"), "escribe", -9), (K(2, "palo") - .2, "linea", -7), (K(2, "palo") + .25, "raya", -13), (K(2, "sombra") - .2, "toque", -7), (K(2, "sombra") + .05, "escribe", -11), (K(2, "siete") - .4, "linea", -10), (K(2, "siete"), "escribe", -7)]
    e += [(s7 - .3, "linea", -9), (s7 + .05, "escribe", -11), (K(3, "caben"), "cuenta", -7, dict(dur=1.7)), (K(3, "circulo"), "escribe", -8), (K(3, "entonces") + .1, "raya", -10), (K(3, "mide"), "cuenta", -7, dict(dur=1.4)), (K(3, "distancia") - .2, "linea", -9), (K(3, "dos") - .2, "escribe", -10), (K(3, "dos") + .2, "escribe", -10)]
    e += [(do - .5, "escribe", -9), (do, "linea", -10), (do + .15, "escribe", -7), (K(4, "estadios"), "escribe", -11), (K(4, "estadios") + .3, "linea", -10), (K(4, "estadio", 2), "escribe", -12), (K(4, "cuarenta") - .1, "escribe", -5), (K(4, "cuarenta") + 1.0, "linea", -7), (K(4, "cuarenta") + 1.2, "linea", -7)]
    e += [(sa - .7, "linea", -10), (sa - .4, "raya", -12), (sa - .1, "satelite", -5), (K(5, "cuarenta"), "escribe", -7), (K(5, "ocho") + .25, "escribe", -9), (K(5, "ocho") + .55, "escribe", -8), (K(5, "ocho") + 1.75, "timbre", -11)]
    return e
