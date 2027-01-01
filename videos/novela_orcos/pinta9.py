import sys; _a = sys.argv; sys.argv = ["x"]
from toma9 import *; from toma9 import S; sys.argv = _a
from letras import letra, orilla, tinta, W, H, BL, ORO; from PIL import Image; import numpy as np, cv2, math
SAC = [(C[n] + .05, 12, .2) for n in (3, 9, 17)]
EF = []; L = []; NEGRO = Image.new("RGBA", (W, H), (0, 0, 0, 255)); HORA = {3: "1:00 a. m.", 9: "2:40 a. m.", 17: "4:15 a. m."}
def tono(f, t):
    "el mundo de los muertos: casi sin color, azulado, con las orillas oscuras y luz lavada"
    global _V
    try: _V
    except NameError: y, x = np.mgrid[0:H, 0:W].astype(np.float32); _V = np.clip(1.12 - .55 * (((x / W - .5) * 1.15) ** 2 + ((y / H - .5) * 1.25) ** 2) * 2, .35, 1.)[..., None]
    g = f.astype(np.float32) @ np.float32([.30, .52, .18]); g = 255 * (g / 255) ** 1.12; o = g[..., None] * np.float32([.86, .97, 1.12]) * .90 + f * .10; b = cv2.GaussianBlur(cv2.resize(o, (W // 4, H // 4)), (0, 0), 9); o = o * .84 + cv2.resize(b, (W, H)) * .22; return np.clip(o * _V, 0, 255).astype(np.uint8)
_c = {}
def reloj(n):
    if n not in _c: o = Image.new("RGBA", (W, H)); e = letra(HORA[n], 190, BL); w, h = e.width + 150, e.height + 90; k = 2.0; orilla(o, "glue-tooltip-border", (W - w) / 2 / k, ((H - h) / 2 - .31 * H) / k, w / k, h / k, 16, (4, 4, 4, 4), (9, 9, 26, 225), k); o.alpha_composite(e, (int((W - e.width) / 2), int((H - e.height) / 2 - .31 * H))); _c[n] = o
    return _c[n]
def extra(im, t):
    for n in (7, 12, 15):
        if C[n] - 1e-3 <= t < C[n + 1] - 1e-3: return NEGRO
    for n in HORA:
        if C[n] - 1e-3 <= t < C[n + 1] - 1e-3: return reloj(n)
    return im
