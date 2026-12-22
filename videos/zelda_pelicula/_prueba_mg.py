# -*- coding: utf-8 -*-
"""Hoja de prueba de las animaciones nuevas (§R48) de zelda_pelicula: cuadros con marcas simuladas sobre gris."""
import sys, os
sys.path.insert(0, "nucleo")
import numpy as np
from PIL import Image, ImageDraw
import mg_oot as O
casos = [
    ("calendario", O.calendario(), 6.0, [.3, 1.8, 3.3], [.5, 2.2, 3.0, 5.5]),
    ("taquilla", O.taquilla(), 6.0, [.4, 1.8, 3.4], [1.0, 2.6, 4.8, 5.6]),
    ("lista_fans", O.lista_fans(["¿Link va a hablar?", "¿Qué juego adapta?", "¿Quién es Ganondorf?", "¿Suena el tema de Kondo?"],
                                activo=1, veredictos={0: "NO", 1: "EN EL AIRE"}), 4.0, [1.5], [.4, 1.2, 1.7, 3.0]),
    ("tira_cine", O.tira_cine([("1989", "Caricatura de la tele", "NO"), ("2007", "Película animada de Imagi", "NO"),
                               ("2008", "Tráiler de imagen real", "BROMA"), ("2015", "Serie de Netflix", "FALSO")],
                              final=("2027", "La película de Nintendo y Sony", "SÍ")), 8.0, [.5, 1.8, 3.1, 4.4, 5.7],
     [.9, 2.3, 4.6, 6.6]),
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
hoja.save(sys.argv[1] if len(sys.argv) > 1 else "videos/zelda_pelicula/previews/mg_nuevas.jpg", quality=85)
print("ok")
