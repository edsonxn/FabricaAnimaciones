# -*- coding: utf-8 -*-
"""Hoja de prueba de las animaciones nuevas del Direct (22-dic): comparador, trifuerza_tres, reparto."""
import sys, os
sys.path.insert(0, "nucleo")
from PIL import Image, ImageDraw
import mg_oot as O
P = "videos/zelda_pelicula/pegatinas/"
TRI = [(P + "tr_zelda_arco.jpg", (.27, .36, 2.6), "Sabiduría", "Zelda", "izq"),
       (P + "tr_ganondorf.jpg", (.37, .36, 3.0), "Poder", "Ganondorf", "arriba"),
       (P + "tr_link.jpg", (.47, .33, 3.0), "Valor", "Link", "der")]
CARTAS = [(P + "latukefu.jpg", (.5, .45, 1.3), "Uli Latukefu", "Ganondorf", None, False),
          (P + "lachman.jpg", (.5, .3, 1.0), "Dichen Lachman", "Impa", None, False),
          (P + "helberg.jpg", (.6, .35, 1.3), "Simon Helberg", "Beedle", None, False),
          (P + "sam_neill.jpg", (.5, .3, 1.0), "Sam Neill", "el rey Rhoam", "1947 – 2026", True)]
casos = [
    ("comparador", O.comparador(P + "tr_luna.jpg", veredicto="FIEL", sub="Breath of the Wild"), 5.0, [1.0, 2.0], [.3, 1.4, 2.2, 4.0]),
    ("comparador der", O.comparador(P + "tr_islas.jpg", veredicto="FIEL", sub="Tears of the Kingdom", lado="der"), 5.0, [1.0, 2.0], [.3, 1.4, 2.2, 4.0]),
    ("trifuerza", O.trifuerza_tres(TRI), 6.0, [.6, 1.8, 3.0], [.9, 2.1, 3.4, 5.0]),
    ("reparto", O.reparto(CARTAS), 7.0, [.6, 1.8, 3.0, 4.4], [.4, 2.0, 3.4, 5.6]),
]
filas = []
for nom, fn, dur, mk, ts in casos:
    fila = []
    for t in ts:
        a = fn(t, dur, mk)
        bg = Image.new("RGBA", (1920, 1080), (70, 90, 70, 255))
        if a.shape[0] > 2:
            im = Image.fromarray(a[..., [2, 1, 0, 3]], "RGBA")
            bg.alpha_composite(im, ((1920 - im.width) // 2, (1080 - im.height) // 2))
        c = bg.convert("RGB").resize((640, 360))
        ImageDraw.Draw(c).text((8, 8), f"{nom} t={t}", fill=(255, 255, 0))
        fila.append(c)
    filas.append(fila)
hoja = Image.new("RGB", (640 * 4, 360 * len(filas)))
for j, fila in enumerate(filas):
    for i, c in enumerate(fila):
        hoja.paste(c, (640 * i, 360 * j))
hoja.save("videos/zelda_pelicula/previews/mg_nuevas_direct.jpg", quality=85)
print("ok")
