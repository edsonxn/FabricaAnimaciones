import sys; _a = sys.argv; sys.argv = ["x"]
from toma7 import *; from toma7 import S; sys.argv = _a
import numpy as np; from letras import W, H
SAC = [(LLEGAN + .04, 7, .16), (BARRE + .27, 6, .14)]
EF = [("barrido", C[5], .10, 900, 0), ("barrido", C[6], .10, 900, 0), ("barrido", C[7], .10, 900, 0), ("barrido", BARRE + .12, .26, 1500, 0)]
L = []
extra = lambda im, t: im
def tono(f, t):
    "afuera es de noche: se enfría el color y se cierran las orillas; lo anaranjado de la lumbre se queda como está"
    global _V
    if t >= C[11] - 1e-3: return f
    try: _V
    except NameError: y, x = np.mgrid[0:H, 0:W].astype(np.float32); _V = np.clip(1.06 - .9 * (((x / W - .5) * 1.1) ** 2 + ((y / H - .5) * 1.1) ** 2), .5, 1.)[..., None]
    g = f.astype(np.float32); l = (g @ np.float32([.30, .55, .15]))[..., None]; c = (g * .62 + l * .38) * np.float32([.84, 1.03, 1.36]) * _V
    if t >= BARRE: k = np.clip((g[..., :1] - g[..., 2:] - 70) / 70, 0, 1); c = c * (1 - k) + g * k
    return np.clip(c, 0, 255).astype(np.uint8)
