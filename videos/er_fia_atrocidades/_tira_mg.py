"""Tira de movimiento de los MG nuevos (varios instantes de cada uno, sobre gris) → previews/mg_tira.jpg. Ligero, solo CPU."""
import sys, os
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
sys.path[:0] = [AQUI, os.path.join(AQUI, "..", "..", "nucleo")]
import efectos as F
M = {"precio": [1.6, 5.9], "marca": [7.5, 10.7, 12.1, 13.5], "capas": [.3, 1.2, 4, 6.5], "orden": [.3, 6, 9, 12], "alma": [.3, 3]}
filas = []
for fx in F.MG_NUEVOS:
    m = next(v for k, v in M.items() if k in fx["nombre"])
    dur = m[-1] + 3
    ims = []
    for t in np.linspace(.6, dur - .7, 6):
        a = fx["fn"](t, dur, m)
        im = Image.fromarray(a[..., [2, 1, 0, 3]].astype(np.uint8), "RGBA")
        c = Image.new("RGBA", (1920, 1080), (90, 80, 84, 255))
        c.alpha_composite(im, ((1920 - im.width) // 2, max(0, (1080 - im.height) // 2)))
        ims.append(c.convert("RGB").resize((400, 225)))
    filas.append(ims)
o = Image.new("RGB", (2400, 225 * len(filas)))
for j, f in enumerate(filas):
    for i, im in enumerate(f): o.paste(im, (400 * i, 225 * j))
o.save("previews/mg_tira.jpg")
