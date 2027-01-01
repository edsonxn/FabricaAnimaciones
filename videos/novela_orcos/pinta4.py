import sys; _a = sys.argv; sys.argv = ["x"]
from toma4 import *; from toma4 import S; sys.argv = _a
from letras import letra, U, W, H, AM, ORO, BL; import math
from PIL import Image
G = [q(t + .08) for t in CAEN]
SAC = [(G[0], 12, .22), (G[1], 14, .22), (G[2], 9, .2), (LETRERO, 26, .34), (V[5] + .16, 9, .2), (MUERDE, 12, .2), (TOC[0], 10, .16), (TOC[1], 8, .16), (TOC[2], 10, .16), (CAE + .34, 24, .32), (DESMAYA + .24, 14, .25)]
EF = [("barrido", C[4], .16, 900, 0), ("barrido", C[9], .16, -1000, 0), ("golpe", MUERDE + .03, .16, 1080, 620, .4), ("golpe", TOC[0] + .03, .14, 860, 540, .4), ("barrido", C[16], .16, 900, 0)]
L = [(G[0], C[1], "Tomasgarcia se une al grupo.", 960, 960, AM, 78), (G[1], C[2], "Miomio se une al grupo.", 960, 960, AM, 78), (G[2], C[3], "Curita se une al grupo.", 960, 960, AM, 78),
     (AUS, C[8], "Ahora estás ausente", 960, 960, AM, 92), (DESPIERTA, C[19], "Ya no estás ausente", 960, 960, AM, 92)]
def extra(im, t):
    "el objetivo de la misión, enorme: cae del cielo y rebota"
    if C[3] + .08 <= t < C[4]:
        im = im or Image.new("RGBA", (W, H)); u = t - LETRERO; y = 260 - 700 * max(0, -u / .14) ** 1.0 if u < 0 else 260 + 34 * math.exp(-u * 9) * math.sin(u * 40); a = letra("Medallón del Filo Ardiente", 118, ORO); b = letra("0/1", 210, BL)
        for e, yy in ((a, y), (b, y + 185)): 
            if yy + e.height / 2 > 0: im.alpha_composite(e, (int(960 - e.width / 2), max(0, int(yy - e.height / 2))), (0, max(0, -int(yy - e.height / 2))))
    return im
