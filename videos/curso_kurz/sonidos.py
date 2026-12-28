# -*- coding: utf-8 -*-
MUSICA = dict(id="sextob_ciencias__lyria_tramo1", desde=0.0, entra=.2, sale=1.6)
GEN = {
    "bostezo": ("Cute giant cartoon creature yawning softly, sleepy, warm, funny", 1.8, 1),
    "pop": ("Clean soft bubbly pop, motion graphics element appearing, bright, short", .5, 3),
    "swish": ("Smooth quick airy whoosh transition, motion graphics, soft", .8, 3),
    "orbita": ("Soft magical shimmer glissando rising, planet travelling around orbit, sparkly", 1.8, 1),
    "tictac": ("Clock ticking fast, light wooden ticks accelerating", 2.6, 1),
    "logro": ("Bright positive chime, two notes, game reward, short", .9, 1),
    "giro": ("Object spinning backwards, rewinding wobble swoosh, playful", .9, 1),
    "viento": ("Hot desert planet wind, low rumbling ambience, seamless", 6.0, 1),
    "sorpresa": ("Funny short surprised cartoon gasp boing, small", .6, 1),
    "nubes": ("Big soft clouds sweeping in, puffy low whoosh", 1.4, 1),
    "derrite": ("Metal melting into bubbling liquid with sizzling steam", 1.8, 1),
    "sube": ("Temperature rising tone, tense synth riser with sizzling, short", 2.0, 1),
    "caida": ("Small spacecraft falling through thick atmosphere, whistling rumble", 1.6, 1),
    "golpe": ("Heavy metal capsule landing thud on rock with dust and creak", 1.2, 1),
    "bip": ("Single old space probe radio beep, clean, retro", .5, 1),
    "apaga": ("Electronic device powering down and dying, short sad", 1.2, 1),
}
def eventos(P, T0, T1, total):
    K = lambda k, p, n=1: P("p_" + str(k), p, n)
    c1, c2, c3, c4, c5, c6 = T0("p_1") - .3, T0("p_2") - .04, K(2, "ver") - .12, K(3, "abajo") - .3, T0("p_4") - .3, T1("p_4") + .32
    e = [(.12, "bostezo", -8), (K(0, "dia") - .5, "swish", -14), (K(0, "dia") - .05, "pop", -7), (K(0, "mas") - .1, "pop", -10), (K(0, "ano") - .1, "pop", -7)]
    e += [(x - .25, "swish", -10) for x in (c1, c2, c3, c5, c6)]
    e += [(c1 + .35, "orbita", -10, dict(dur=1.9)), (c1 + .4, "pop", -11), (K(1, "dias") + .1, "logro", -11), (K(1, "pero") - .1, "swish", -13), (K(1, "pero") + .5, "pop", -11), (K(1, "lento"), "tictac", -11, dict(dur=2.6)), (K(1, "doscientos", 2), "logro", -13), ((K(1, "doscientos", 2) + .5) + .05, "logro", -8)]
    e += [(c2 + .15, "pop", -12), (c2 + .27, "pop", -12), (c2 + .39, "pop", -11), (K(2, "reves") - .1, "giro", -6), (K(2, "reves"), "pop", -9)]
    e += [(c3, "viento", -20, dict(dur=6.0, entra=.5, sale=.5)), (c3 + .15, "pop", -12), (c3 + .3, "pop", -12), (K(2, "saldria") - .3, "orbita", -13), (K(2, "oeste") - .4, "sorpresa", -8), (K(3, "nubes") - .4, "nubes", -5)]
    e += [(c4 - .2, "nubes", -9), (c4 + .3, "viento", -17, dict(dur=5.4, entra=.4, sale=.4)), (c4 + .3, "sube", -11), (K(3, "plomo") - 1.6, "pop", -13), (K(3, "plomo") - .3, "derrite", -4)]
    e += [(c5 + .1, "viento", -19, dict(dur=6.0, entra=.3, sale=.8)), (K(4, "aterrizo") - 1.0, "caida", -9, dict(dur=1.45)), (K(4, "aterrizo") + .48, "golpe", -3), (K(4, "aterrizo") - .1, "pop", -10), (K(4, "mil"), "pop", -9), (K(4, "mil") + .55, "bip", -13), (K(4, "aguanto") - .2, "pop", -10), (K(4, "aguanto") + .2, "tictac", -13, dict(dur=1.9)), (K(4, "horas") + .25, "apaga", -7), (c6 + .3, "bostezo", -8)]
    return e
