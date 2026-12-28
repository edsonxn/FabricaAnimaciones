# -*- coding: utf-8 -*-
MUSICA = dict(id="amaya_mate__lyria_tramo4", desde=0.0, entra=.3, sale=1.8)
GEN = {
    "mar": ("Calm underwater ambience with gentle bubbles, soft, warm", 10.0, 1),
    "burbujas": ("Small cluster of underwater bubbles rising, cute", 1.2, 2),
    "latido": ("Two soft heartbeats, warm, close, clean, lub-dub lub-dub", 1.5, 1),
    "para": ("Heartbeat slowing down and stopping, soft, low thud", 1.2, 1),
    "pincel": ("Wet watercolor brush stroke on textured paper, close, single swipe", .8, 3),
    "gota": ("Big paint drop splashing into water, blooming, close", 1.0, 2),
    "fluye": ("Liquid flowing gently through tubes, soft gurgle", 1.8, 1),
    "chorro": ("Underwater jet propulsion whoosh with bubbles, fast, playful", 1.4, 1),
    "cansado": ("Cute small creature sighing tired, short exhale with bubbles", .9, 1),
    "pasitos": ("Tiny soft squishy tentacle steps walking on sand, cute rhythm", 1.8, 1),
    "magia": ("Soft shimmering chime, color changing, gentle sparkle", 1.2, 1),
    "metal": ("Small iron horseshoe clink, single", .6, 1),
    "olla": ("Small copper pot soft ding, single", .8, 1),
    "aprieta": ("Rubbery squishy squeeze through a narrow bottle neck, funny", 1.2, 1),
    "plop": ("Wet plop pop out into a jar, funny, single", .6, 1),
}
def eventos(P, T0, T1, total):
    K = lambda k, p, n=1: P("p_" + str(k), p, n)
    c1, c2, c3, c4 = T0("p_1") - .2, T0("p_2") - .2, T0("p_3") - .15, T0("p_4") - .15; cb = K(2, "agota") + .55
    e = [(.0, "mar", -20, dict(dur=5.2, entra=.3, sale=.5)), (c1, "mar", -22, dict(dur=7.6, entra=.4, sale=.5)), (c2, "mar", -20, dict(dur=7.4, entra=.4, sale=.5)), (c4, "mar", -20, dict(dur=6.4, entra=.4, sale=.8))]
    e += [(x - .28, "gota", -7) for x in (c1, c2, cb, c3, c4)]
    e += [(.1, "burbujas", -9), (K(0, "tres") - .1, "pincel", -9), (K(0, "tres") + .05, "latido", -4), (K(0, "nada") - .1, "burbujas", -7), (K(0, "detiene") - .4, "para", -3), (K(0, "detiene") - .1, "pincel", -11)]
    e += [(K(1, "dos") - .15, "latido", -7), (K(1, "mandan"), "fluye", -8), (K(1, "mandan") + .1, "pincel", -13), (K(1, "oxigeno") - .2, "burbujas", -8), (K(1, "tercero"), "latido", -2), (K(1, "reparte") - .2, "fluye", -5), (K(1, "reparte") - .3, "pincel", -13)]
    e += [(K(2, "pausas") - .5, "para", -3), (K(2, "sale") - .1, "chorro", -2), (K(2, "agota") - .1, "cansado", -4), (K(2, "agota") - .1, "pincel", -13), (cb + .2, "pasitos", -5), (K(2, "caminar") - .2, "pincel", -12)]
    e += [(c3 + .3, "gota", -4), (K(3, "roja") - .05, "pincel", -5), (K(3, "roja") + .12, "pincel", -5), (K(3, "azul") - .15, "magia", -5), (K(3, "azul"), "gota", -9), (K(3, "tuya") - .35, "gota", -9), (K(3, "hierro") - .15, "metal", -5), (K(3, "pulpo") - .2, "pincel", -12), (K(3, "cobre") - .15, "olla", -5)]
    e += [(K(4, "tres") - .1, "latido", -7), (K(4, "sangre") - .1, "magia", -10), (K(4, "azul") + .4, "burbujas", -9), (K(4, "azul") + .75, "aprieta", -2), (K(4, "hueso") - .05, "plop", -2), (K(4, "hueso") + .1, "burbujas", -8)]
    return e
