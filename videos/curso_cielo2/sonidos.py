# -*- coding: utf-8 -*-
MUSICA = dict(archivo=r"C:\FabricaAnimaciones\videos\curso_cielo_azul\audio\musica.wav", entra=.3, sale=1.6)
GEN = {
    "pop": ("Clean soft bubbly pop, motion graphics element appearing, bright, short", .5, 3),
    "swish": ("Smooth quick airy whoosh transition, motion graphics, soft", .8, 3),
    "logro": ("Bright positive chime, two notes, game reward, short", .9, 1),
    "nubes": ("Big soft clouds sweeping in, puffy low whoosh", 1.4, 1),
    "orbita": ("Soft magical shimmer glissando rising, planet travelling around orbit, sparkly", 1.8, 1),
    "sorpresa": ("Funny short surprised cartoon gasp boing, small", .6, 1),
    "viento": ("Hot desert planet wind, low rumbling ambience, seamless", 6.0, 1),
    "bip": ("Single old space probe radio beep, clean, retro", .5, 1),
    "pajaros": ("Gentle meadow ambience, distant birds and light breeze, sunny day", 6.0, 1),
    "cristal": ("Crystal prism struck by light, glassy sparkling chord opening like a rainbow", 1.8, 1),
    "rebotes": ("Many tiny glass marbles bouncing playfully, light plinks, magical", 3.0, 1),
    "boing": ("Soft rubbery ball bounce, cute, short", .5, 3),
    "grillos": ("Warm summer evening ambience with soft crickets", 5.0, 1),
}
def eventos(P, T0, T1, total):
    c = [0, 9.6, 28.8, 55.2, 74.4, 91.2, 108.0, 120.0]; e = [(0, "pajaros", -20, dict(dur=6, entra=.6, sale=1)), (5.0, "pajaros", -22, dict(dur=4.6, entra=.8, sale=.6))]
    e += [(x - .28, "swish", -9) for x in c[1:]]; k = P
    e += [(k("intro_0", "azul") - .05, "pop", -5), (k("intro_1", "luz") - .1, "orbita", -11), (k("intro_1", "blanca") - .1, "pop", -10), (k("intro_1", "donde") - .05, "sorpresa", -10)]
    e += [(c[1] + .1, "pop", -11), (k("luz_0", "abre") - .15, "cristal", -4), (k("luz_1", "onda") - .5, "orbita", -11), (k("luz_1", "tamano") - .1, "pop", -9), (k("luz_2", "rojo") - .4, "swish", -12), (k("luz_2", "setecientos") - .1, "pop", -8), (k("luz_2", "azul") - .3, "swish", -12), (k("luz_2", "cuatrocientos") - .1, "pop", -8)]
    e += [(c[2] - .2, "nubes", -10), (c[2] + .2, "boing", -12), (c[2] + .35, "boing", -13), (k("aire_0", "nitrogeno") - .1, "pop", -9), (k("aire_0", "oxigeno") - .1, "pop", -9), (k("aire_0", "mil") - .7, "swish", -9), (k("aire_0", "mil") + .75, "logro", -11)]
    e += [(k("aire_1", "choca") + .05, "boing", -2), (k("aire_1", "choca") + .1, "rebotes", -10, dict(dur=3, sale=.6)), (k("aire_1", "dispersion") - .1, "logro", -9), (T0("aire_2") + .1, "rebotes", -9, dict(dur=3)), (T0("aire_2") + 2.6, "rebotes", -12, dict(dur=1.8, sale=.6)), (k("aire_2", "largas") - .6, "swish", -10)]
    e += [(k("aire_3", "seis") - .75 + i * .17, "boing", -8) for i in range(6)] + [(k("aire_3", "seis") - .1, "logro", -8)]
    e += [(c[3] + .3, "rebotes", -10, dict(dur=3)), (c[3] + 3.2, "rebotes", -13, dict(dur=3, sale=.8)), (k("cielo_0", "llega") - .15, "swish", -9), (k("cielo_1", "rojo") - .4, "swish", -7), (k("cielo_1", "derecho") - .4, "pop", -10), (k("cielo_2", "encima") - .3, "pop", -10), (k("cielo_2", "palido") - .1, "pop", -9)]
    e += [(k("violeta_0", "violeta") - .1, "sorpresa", -7), (k("violeta_0", "violeta", 2) - .5, "swish", -10), (k("violeta_0", "cortas") - .15, "pop", -9), (T0("violeta_1") - .4, "swish", -11), (k("violeta_1", "manda") + .25, "pop", -9), (k("violeta_1", "manda") + .75, "pop", -9), (k("violeta_1", "ojos") - .6, "nubes", -11), (k("violeta_1", "peor") - .25, "pop", -9), (T0("violeta_2") - .3, "swish", -11), (k("violeta_2", "mezcla") - .2, "orbita", -6), (k("violeta_2", "este"), "logro", -7)]
    e += [(k("atardecer_0", "lado") - .6, "orbita", -10), (k("atardecer_0", "cuarenta") - .3, "pop", -7), (k("atardecer_1", "largo"), "rebotes", -13, dict(dur=3, sale=.7)), (k("atardecer_1", "pierde") - .3, "pop", -10), (T0("atardecer_2") - .6, "swish", -10), (T0("atardecer_2") - .4, "grillos", -13, dict(dur=5, entra=.5, sale=.7)), (k("atardecer_2", "sobrevive") - .2, "orbita", -11)]
    e += [(c[6] + .3, "bip", -14), (k("mundos_0", "negro") - .2, "pop", -8), (T0("mundos_1") - .4, "swish", -10), (T0("mundos_1") - .2, "viento", -14, dict(dur=6, entra=.5, sale=.8)), (k("mundos_1", "atardeceres") - .5, "orbita", -10), (k("mundos_1", "azul") - .35, "logro", -11), (T0("mundos_1") + 1, "bip", -15)]
    e += [(c[7] + .05, "pop", -9), (k("cierre_0", "rayleigh") - .1, "pop", -8), (k("cierre_0", "mil") - .05, "pop", -6), (T0("cierre_1") - .3, "swish", -10), (T0("cierre_1"), "pajaros", -20, dict(dur=6, entra=.5, sale=.9)), (k("cierre_1", "sol") - .4, "rebotes", -11, dict(dur=3)), (k("cierre_1", "rebotando") + .1, "orbita", -11)]
    return e
