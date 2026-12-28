# -*- coding: utf-8 -*-
MUSICA = dict(id="duo_promo_60__lyria_1", desde=0.0, entra=.15, sale=1.6)
GEN = {
    "pluma": ("Ballpoint pen writing quickly on paper, scratchy, close, dry", 1.2, 3),
    "marca": ("Highlighter marker swiping once on paper, soft squeak, close", .7, 2),
    "dobla": ("Folding a sheet of paper, single crisp crease, close", .7, 3),
    "hoja": ("Turning a page of a spiral notebook, quick, close", .8, 2),
    "crece": ("Paper stack shooting upward fast, rising cartoon whoosh with paper flutter", 2.0, 1),
    "pop": ("Tiny soft paper pop, cute", .5, 2),
    "pila": ("Stack of paper dropped on a wooden desk, soft thud", .7, 2),
    "manotazo": ("Open hand gently patting a stack of paper", .6, 1),
    "estira": ("Elastic stretching quickly, short playful, then stop", .7, 1),
    "ups": ("Funny short cartoon oops slide whistle down, small", .9, 1),
    "rollo": ("Toilet paper roll unrolling quickly on a floor, soft rolling paper", 3.0, 1),
    "hurra": ("Small party popper and tiny confetti, cheerful, light", 1.2, 1),
    "sello": ("Medal badge stamped on paper, satisfying stamp", .6, 1),
}
def eventos(P, T0, T1, total):
    K = lambda k, p, n=1: P("p_" + str(k), p, n)
    c = [T0("p_1") - .22, T0("p_2") - .18, K(2, "veintisiete") - .42, T0("p_3") - .2, T0("p_4") - .2, K(4, "estudiante") - .75]
    e = [(x - .26, "hoja", -7) for x in c]
    e += [(.05, "pluma", -10), (K(0, "doblar") - .05, "dobla", -5), (K(0, "hoja") + .14, "dobla", -5), (K(0, "cuarenta") - .1, "dobla", -6), (K(0, "cuarenta"), "pluma", -9), (K(0, "dos"), "marca", -9), (K(0, "dos") + .1, "crece", -5), (K(0, "luna") - .05, "pluma", -10), (K(0, "luna") + .1, "pop", -8)]
    e += [(K(1, "doblez") - .3 + k * .42, "dobla", -7) for k in range(4)] + [(K(1, "duplica") - .1, "pluma", -11), (K(1, "grosor") - .1, "marca", -11), (K(1, "siete") - .55, "crece", -17, dict(dur=.8)), (K(1, "siete") - .05, "pila", -7), (K(1, "siete") + .1, "pluma", -11), (K(1, "cuaderno") - .7, "pluma", -11), (K(1, "cuaderno") - .1, "pila", -4)]
    e += [(K(2, "diez") - .1, "pila", -7), (K(2, "diez"), "pluma", -11), (K(2, "mano") - .3, "manotazo", -4), (K(2, "mano") - .37, "pluma", -11), (c[2] + .1, "pluma", -9, dict(dur=1.0)), (K(2, "veintisiete"), "marca", -12), (K(2, "gana") - .1, "crece", -8, dict(dur=1.1)), (K(2, "everest") + .1, "pop", -8)]
    p = K(3, "cuarenta")
    e += [(c[3] + .3, "pluma", -11)] + [(p + x, "estira", d) for x, d in ((-.1, -15), (.22, -14), (.5, -13), (.78, -12), (1.06, -10), (1.4, -8))] + [(K(3, "kilometros") - .15, "estira", -4), (K(3, "kilometros") - .05, "pluma", -10), (K(3, "pasaste") - .1, "pluma", -10), (K(3, "pasaste") + .15, "ups", -7)]
    e += [(c[4] + .1, "pluma", -9), (K(4, "real"), "marca", -9), (K(4, "record") - .1, "pluma", -8, dict(dur=1.2)), (K(4, "record") + .6, "pluma", -10), (K(4, "doce") - .05, "sello", -3), (K(4, "estudiante") + .3, "rollo", -5, dict(dur=3.0)), (K(4, "papel"), "pluma", -12), (K(4, "papel") + .5, "marca", -10), (T1("p_4") - .1, "hurra", -4)]
    return e
