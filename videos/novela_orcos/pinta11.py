import sys; _a = sys.argv; sys.argv = ["x"]
from toma11 import *; from toma11 import S; sys.argv = _a
from letras import letra, orilla, tinta, W, H, BL, ORO, AM; from PIL import Image
SAC = [*[(h, 14, .14) for h in GOLPE], (ATR, 22, .22), *[(h, 12, .09) for h in PISA], (GRANDE, 16, .25)]
EF = [*[("golpe", h, .1, 960, 480, .4) for h in GOLPE], ("golpe", ATR, .15, 960, 480, .5), ("golpe", GRANDE, .2, 960, 380, .7)]
L = []; _c = {}
def pone(im, e, x, y, k=1., al=1.):
    im = im or Image.new("RGBA", (W, H))
    if abs(k - 1) > .004: e = e.resize((max(1, int(e.width * k)), max(1, int(e.height * k))), Image.LANCZOS)
    if al < .996: e = e.copy(); e.putalpha(e.getchannel("A").point(lambda v: int(v * al)))
    im.alpha_composite(e, (max(0, int(x - e.width / 2)), max(0, int(y - e.height / 2)))); return im
def hay(n, f):
    if n not in _c: _c[n] = f()
    return _c[n]
def placa(tx, tam, y, col=BL):
    o = Image.new("RGBA", (W, H)); e = letra(tx, tam, col); w, h = e.width + 110, e.height + 60; k = 2.0; orilla(o, "glue-tooltip-border", (W - w) / 2 / k, (y - h / 2) / k, w / k, h / k, 16, (4, 4, 4, 4), (9, 9, 26, 235), k); o.alpha_composite(e, (int((W - e.width) / 2), int(y - e.height / 2))); return o
def chat(n):
    o = Image.new("RGBA", (W, H)); k = 2.0; x, y, w, h = 200, 846, 1520, 150; orilla(o, "glue-tooltip-border", x / k, y / k, w / k, h / k, 16, (4, 4, 4, 4), (6, 6, 10, 240), k); e = letra("[Thralldos] dice: " + "g" * n, 78, BL); o.alpha_composite(e.crop((0, 0, min(e.width, w - 60), e.height)), (x + 34, int(y + h / 2 - e.height / 2))); return o
def extra(im, t):
    dentro = lambda n: C[n] - 1e-3 <= t < C[n + 1] - 1e-3
    if dentro(0): im = pone(im, hay("hora", lambda: placa("5:30 a. m.", 120, 950)), W / 2, H / 2)
    if dentro(1): n = 1 + int((t - C[1]) / .055); im = pone(im, hay(("g", n), lambda: chat(n)), W / 2, H / 2)
    if dentro(6) or dentro(1):
        t0 = C[6] if dentro(6) else C[1]
        for i in range(-3, 5):
            u = (t - t0 - .34 * i) / 1.1
            if 0 < u < 1: im = pone(im, hay("z", lambda: letra("Z", 210, BL)), 1130 + 330 * u + 34 * math.sin(6 * u + i), 400 - 300 * u, .28 + .62 * u, min(1, 8 * u, 5 * (1 - u)))
    if GRANDE - 1e-3 <= t < C[14] - 1e-3:
        u = t - GRANDE; k = 1 + 1.1 * max(0, 1 - u / .14) ** 2 if u < .14 else 1 + .05 * math.exp(-7 * (u - .14)) * math.cos(26 * (u - .14))
        im = pone(im, hay("uno", lambda: letra("1/1", 330, AM)), 1490, 400 - 110 * k, k); im = pone(im, hay("yar", lambda: letra("Yarrog Sombrarruina", 78, AM)), 1490, 400 + 110 * k, k)
    return im
