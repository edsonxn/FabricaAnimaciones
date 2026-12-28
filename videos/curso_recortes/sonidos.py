# -*- coding: utf-8 -*-
MUSICA = dict(id="sextob_ciencias__lyria_tramo3", desde=0.0, entra=.15, sale=1.4)
GEN = {
    "papel": ("Single piece of thick cardstock paper slapped flat onto a wooden table, crisp close dry foley", .5, 3),
    "rasga": ("Fast big sheet of paper sliding and ripping across, stop motion paper transition, dry close foley", .8, 2),
    "marcha": ("Three soldiers boots marching in step on dry dirt, close, no music", 1.6, 1),
    "emu": ("Emu bird deep drumming boom call, low hollow throaty thump, close", 1.2, 1),
    "graznido": ("Funny short surprised big bird grunt squawk, comedic, dry", .6, 2),
    "trigo": ("Large animals rustling through dry wheat field, stalks swishing", 3.0, 1),
    "balas": ("Handful of brass bullet casings pouring onto wooden table, metallic clinks", 1.2, 2),
    "metal": ("Heavy metal machine gun placed on table, short metallic clunk", .6, 2),
    "carrera": ("Big bird running fast on dry dirt, rapid heavy two-legged footsteps, loop", 4.0, 1),
    "motor": ("1930s old truck engine rattling over bumpy dirt road, close", 4.5, 1),
    "pum": ("Single loud comedic gunshot bang with short outdoor echo", 1.0, 1),
    "estampida": ("Flock of large birds stampeding away in all directions, thundering feet fading out", 2.4, 1),
    "maquina": ("Old mechanical typewriter typing fast then carriage bell ding", 1.4, 1),
    "medalla": ("Bright tiny comedic medal ding sparkle, short", .7, 1),
    "aguja": ("Small wooden ratchet spinning up quickly, short toy mechanism", 1.0, 1),
    "grillos": ("Australian outback dusk ambience, soft crickets and light wind", 5.0, 1),
}
def eventos(P, T0, T1, total):
    K = lambda k, p, n=1: P("p_" + str(k), p, n)
    c = [T0(f"p_{i}") - .28 for i in range(1, 6)]
    ev = [(.10 + i * .09, "papel", -9 - i) for i in range(4)]
    ev += [(K(0, "ejercito") - .5, "marcha", -9), (K(0, "pajaros") - .1, "emu", -5), (K(0, "ganaron") + .02, "medalla", -9), (K(0, "ganaron") + .6, "graznido", -12)]
    ev += [(x - .2, "rasga", -10) for x in (c[0], c[1], c[2], c[3], c[4])]
    ev += [(K(1, "veinte") - .15, "trigo", -11)] + [(K(1, "veinte") + .15 + i * .07, "papel", -14) for i in range(5)] + [(K(1, "emus"), "graznido", -13), (K(1, "trigo"), "emu", -11)]
    ev += [(K(2, "tres") - .05, "papel", -5), (K(2, "dos") - .05, "papel", -5), (K(2, "dos") + .1, "metal", -9), (K(2, "dos") + .28, "metal", -9), (K(2, "diez") - .05, "papel", -5), (K(2, "diez") + .1, "balas", -8)]
    pero = K(3, "pero") - .22; rui = K(3, "ruido")
    ev += [(K(3, "plan") - .05 + i * .05, "papel", -14) for i in range(6)] + [(K(3, "juntarlos"), "estampida", -20, dict(dur=.8, sale=.3)), (K(3, "disparar") - .35, "metal", -8), (K(3, "disparar") + .05, "papel", -4)]
    ev += [(pero, "carrera", -7, dict(dur=rui - .35 - pero, sale=.12)), (pero, "motor", -15, dict(dur=rui - .35 - pero, sale=.12)), (K(3, "cincuenta") - .5, "aguja", -12)]
    ev += [(rui, "pum", -2), (rui + .08, "graznido", -7), (rui + .12, "estampida", -5), (K(3, "jala"), "papel", -8), (K(3, "jala") + .1, "papel", -8)]
    ev += [(K(4, "reporte") - .2, "maquina", -11), (K(4, "diez"), "balas", -7), (K(4, "novecientos"), "papel", -8)] + [(K(4, "diez", 2) + i * .045, "papel", -13) for i in range(10)] + [(K(4, "por"), "graznido", -8)]
    ev += [(c[4] + .1, "motor", -14, dict(dur=3.0, sale=1.6)), (c[4], "grillos", -16, dict(entra=.5, sale=1.5)), (K(5, "emus") - .2, "emu", -5), (K(5, "emus") + .15, "graznido", -9), (K(5, "emus") + 1.05, "medalla", -10)]
    return ev
