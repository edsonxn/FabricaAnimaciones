import sys; _a = sys.argv; sys.argv = ["x"]
from toma6 import *; from toma6 import S; sys.argv = _a
from letras import letra, U, W, H, AM, ORO, BL, VERDE; from mg_atlas import suave; import math
from PIL import Image
SAC = [(h, 12, .14) for h in GOLPES] + [(C[1] + .3, 14, .2), (DADO, 12, .2), (FLEXIONA + .06, 16, .26)] + [(h, 10, .14) for h in TOMA_] + [(PONE, 6, .14)]
EF = [("golpe", GOLPES[2], .14, 960, 600, .4), ("barrido", C[6], .14, 900, 0), ("barrido", C[12], .10, 900, 0), ("barrido", C[13], .10, 900, 0), ("barrido", C[14], .10, 900, 0)]
L = [(DADO, C[5], "Miomio ha seleccionado Necesidad", 960, 170, VERDE, 78)]
_D = U("ui-grouploot-dice-up"); _D = _D.crop(_D.getbbox()); _D = _D.resize((_D.width * 6, _D.height * 6), Image.BICUBIC)
def dado(im, t, t0, x, y, tam, n=0):
    "el dado del botín cae rodando y se planta; n = cuántos lleva"
    u = t - t0; k = min(1, u / .22); g = 200 * (1 - suave(k)); e = tam / _D.width * (1.5 - .5 * suave(k)); d = _D.rotate(g, expand=True, resample=Image.BICUBIC); d = d.resize((int(d.width * e), int(d.height * e)), Image.LANCZOS); im.alpha_composite(d, (int(x - d.width / 2), int(y - d.height / 2 - 170 * (1 - suave(k)))))
    if n and u > .12: z = letra(f"x{n}", 96, AM); im.alpha_composite(z, (int(x + tam * .55), int(y - z.height / 2)))
def extra(im, t):
    for t0, t1, x, y, tam, n in ((DADO, C[5], 1480, 420, 200, 0), *((h, C[p + 1], 1500, 230, 150, i + 2) for i, (p, h) in enumerate(zip((12, 13, 14), TOMA_))), (V[16], C[17], 1500, 230, 150, 5)):
        if t0 <= t < t1: im = im or Image.new("RGBA", (W, H)); dado(im, t, t0, x, y, tam, n)
    return im
