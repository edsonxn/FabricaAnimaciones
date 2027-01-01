import sys; _a = sys.argv; sys.argv = ["x"]
from toma8 import *; from toma8 import S; sys.argv = _a
from letras import W, H; from PIL import Image
GRIS = (200, 200, 200)
SAC = [(PEGA, 12, .16)] + [(h, 7, .12) for h in VOLT] + [(C[12] + .18, 8, .16), (DESC, 6, .14), (KO, 5, .12)] + [(q(C[n] + .14), 14, .16) for n in (18, 19, 20, 21)] + [(q(C[22] + .1 * n), 9, .12) for n in range(1, 8)] + [(CAE, 16, .24)]
EF = [("golpe", PEGA, .14, 820, 560, .4), ("golpe", q(C[18] + .14), .12, 860, 470, .4), ("golpe", q(C[19] + .14), .12, 1000, 560, .4), ("barrido", C[13], .10, 900, 0)]
L = [(DESC, C[16], "Desconectado", 900, 105, GRIS, 84), (C[16], C[18], "Desconectado", 1290, 120, GRIS, 48), (C[28], VUELVE, "Desconectado", 1290, 120, GRIS, 48)]
NEGRO = Image.new("RGBA", (W, H), (0, 0, 0, 255))
def extra(im, t): return NEGRO if t >= C[32] - 1e-3 else im
