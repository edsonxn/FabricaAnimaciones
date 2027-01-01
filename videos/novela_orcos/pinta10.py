import sys; _a = sys.argv; sys.argv = ["x"]
from toma10 import *; from toma10 import S; sys.argv = _a
from letras import letra, orilla, tinta, W, H, BL, ORO, AM, K as KU; from PIL import Image, ImageDraw
ROJO_ = (255, 60, 50); GOLPES = [HACHA_, q(GIRA + .34), *PEGA2, PUM, *PUMS]
SAC = [(HACHA_, 14, .16), (q(GIRA + .34), 14, .16), (PEGA2[0], 12, .1), (PEGA2[1], 16, .18), (PUM, 26, .3), (PUMS[0], 20, .24), (PUMS[1], 20, .24), (PUMS[2], 3, .1)]
EF = [("golpe", HACHA_, .12, 960, 480, .4), ("golpe", PEGA2[1], .12, 960, 480, .4), ("golpe", PUM, .18, 960, 520, .6), ("golpe", PUMS[0], .15, 900, 520, .5), ("golpe", PUMS[1], .15, 960, 640, .5), ("barrido", C[8], .12, 900, 0)]
L = [(C[11] + .20, C[12], "No tienes permiso para despojar ese cuerpo.", 960, 150, ROJO_, 62), (C[25], C[26], "Yarrog Sombrarruina: 0/1", 960, 900, AM, 92)]
VIDA = [(C[1], 1.), (HACHA_, .74), (q(GIRA + .34), .46), (PEGA2[0], .26), (PEGA2[1], .05)]
def barra(k):
    o = Image.new("RGBA", (W, H)); w, h, k2 = 560, 34, 2.0; X, Y = (W / k2 - w) / 2, 34; orilla(o, "glue-tooltip-border", X - 6, Y - 6, w + 12, h + 12, 16, (4, 4, 4, 4), (10, 6, 6, 235), k2)
    d = ImageDraw.Draw(o); x0, y0 = X * k2 + 4, Y * k2 + 4; an = (w * k2 - 8) * k
    for j in range(int(h * k2 - 8)): u = j / (h * k2 - 8); v = 1.15 - .75 * abs(u - .32); d.line([(x0, y0 + j), (x0 + an, y0 + j)], fill=(int(min(255, 212 * v)), int(26 * v), int(20 * v), 255))
    tinta(o, "Yarrog Sombrarruina", X + w / 2, Y + h / 2, 21, ORO, k2); return o
_b = {}
def extra(im, t):
    if C[1] - 1e-3 <= t < C[7] - 1e-3:
        v = 1.
        for i, (h, k) in enumerate(VIDA[1:]):
            if t >= h - 1e-3: v = VIDA[i][1] + (k - VIDA[i][1]) * min(1, (t - h) / .12)
        v = round(v, 2); _b.setdefault(v, barra(v)); b = _b[v].copy()
        if t >= C[6] and int((t - C[6]) / .16) % 2: b = Image.eval(b.convert("RGB"), lambda q_: min(255, int(q_ * 1.45))).convert("RGBA"); b.putalpha(_b[v].getchannel("A"))
        im = im or Image.new("RGBA", (W, H)); im.alpha_composite(b)
    return im
