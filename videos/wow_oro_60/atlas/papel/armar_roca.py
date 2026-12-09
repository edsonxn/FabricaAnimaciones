# -*- coding: utf-8 -*-
"""Mesa de roca_1a (8-dic-2026): los mapas ORIGINALES de la Guía de mazmorras de la Montaña Roca Negra, apilados en diagonal.
  python atlas/papel/armar_roca.py → mapas/mazmorras/roca_{base,cumbre}_4k.jpg (4096x2304, mismo tamaño → mismas UV globales)
  base   = fondo oscuro + Profundidades de Roca Negra (1584-2, abajo a la izquierda)
  cumbre = fondo oscuro + Cumbre de Roca Negra (1583-7, arriba a la derecha), para la losa que flota ARRIBA."""
import os
import numpy as np
from PIL import Image, ImageFilter

AQ = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(os.path.dirname(AQ))
SRC = os.path.join(os.path.dirname(V), "wow_bandas_9dic", "mapas", "mazmorras")
OUT = os.path.join(V, "mapas", "mazmorras")
W, H = 4096, 2304
PROF = (.02, .37, .54, .974)      # u0, v0, u1, v1 (los mismos RECT que usa tomas.py)
CUMB = (.46, .026, .98, .63)
rng = np.random.default_rng(7)
ruido = Image.fromarray((rng.normal(0, 6, (H // 8, W // 8)) + 16).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
fondo = Image.merge("RGB", [ruido.point(lambda x: int(x * k)) for k in (1.0, .85, .6)]).filter(ImageFilter.GaussianBlur(6))


def poner(img, f, r):
    m = Image.open(os.path.join(SRC, f)).convert("RGB")
    x0, y0, x1, y1 = int(r[0] * W), int(r[1] * H), int(r[2] * W), int(r[3] * H)
    img.paste(m.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))
    return img


poner(fondo.copy(), "1584-2_4k.jpg", PROF).save(os.path.join(OUT, "roca_base_4k.jpg"), quality=92)
poner(fondo.copy(), "1583-7_4k.jpg", CUMB).save(os.path.join(OUT, "roca_cumbre_4k.jpg"), quality=92)
print("listo")
