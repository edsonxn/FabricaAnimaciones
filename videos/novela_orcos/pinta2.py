from toma2 import *; from toma2 import S; from letras import mision, W, H, AM; import math
SAC = [(CLIC[0], 7, .14), (CLIC[1], 7, .14), (CLIC[2], 7, .14), (HUYE + .06, 12, .25), (FRENA, 18, .28), (FRENA + .2, 14, .22)]
EF = [("barrido", C[1], .16, 900, 0), ("barrido", C[7], .2, 1200, 0), ("barrido", C[10], .16, 900, 0), ("golpe", FRENA + .03, .2, 900, 640, .5), ("barrido", C[11], .2, -1200, 0)]; L = []
TX_ = ["Escúchame bien, joven recluta, porque esto solo lo voy a decir una vez y de ello depende tu vida, la de tus compañeros y el honor de tu clan.", "El Valle de los Retos no perdona a quien no pone atención. Muchos llegaron antes que tú. Ninguno me escuchó. Ya no están.", "Lo primero, y lo más importante de todo, es que nunca, bajo ninguna circunstancia…"]
def extra(im, t):
    from PIL import Image
    for i, cl in enumerate(CLIC):
        a = C[2 + i]
        if a <= t < cl + .10:
            u = min(1, (t - a) / .08); ap = t >= cl - 1e-3; o = mision("Tu lugar en el mundo", TX_, int(ap)); z = (.86 + .14 * u) * (.985 if ap else 1); o = o if z == 1 else o.resize((int(o.width * z), int(o.height * z)))
            im = im or Image.new("RGBA", (W, H)); im.alpha_composite(o, (int((440 if i != 1 else 1450) - o.width / 2), int(570 - o.height / 2)))
    return im
