import sys; _a = sys.argv; sys.argv = ["x"]
from toma5 import *; from toma5 import S; sys.argv = _a
from letras import letra, U, W, H, AM, ORO, BL; import math
from PIL import Image
P2 = q(C[2] - .28)
SAC = [(POC, 18, .24), (HACHA[0], 14, .16), (HACHA[1], 16, .18), (HACHA[2], 6, .14), (HACHA[3], 6, .14), (HACHA[4], 8, .14), (HACHA[5], 8, .14), (CAE + .3, 18, .26), (POC2, 18, .24)]
EF = [("golpe", POC, .16, 960, 560, .3), ("golpe", POC2, .16, 1000, 600, .3), ("barrido", C[8], .12, 900, 0), ("barrido", C[20], .16, 900, 0)]
L = [(POC + .06, C[4] + .9, "Peón despierto 1/5", 960, 960, AM, 86), (POC2 + .04, C[22] + .75, "Peón despierto 1/5", 960, 960, AM, 86)]
def extra(im, t):
    "las zetas del que duerme: salen de la cabeza y suben"
    for a, b, x, y, e in ((C[0], C[1], 1080, 400, 1.15), (C[1], C[2], 1500, 560, .7), (CAE + .5, C[20], 1330, 700, .8), (C[20], C[21], 1580, 660, .8)):
        if a <= t < b:
            im = im or Image.new("RGBA", (W, H))
            for k in range(-2, int((b - a) / .55) + 1):
                u = (t - a - .55 * k) / 1.6
                if 0 < u < 1:
                    z = letra("Z", int((58 + 66 * u) * e), BL); z.putalpha(z.getchannel("A").point(lambda v: int(v * min(1, 6 * u, 3 * (1 - u))))); px, py = x + 150 * e * u + 26 * math.sin(u * 7 + k), y - 260 * e * u; im.alpha_composite(z, (int(px), max(0, int(py))))
    return im
