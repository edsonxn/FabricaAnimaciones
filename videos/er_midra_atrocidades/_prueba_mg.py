# -*- coding: utf-8 -*-
"""Hoja de prueba de las 3 animaciones nuevas de Midra (R48) → previews/prueba_mg_nuevas.jpg"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "nucleo"))
import numpy as np
from PIL import Image
import mg_er as E
G = lambda s: os.path.join(os.path.dirname(os.path.abspath(__file__)), "pegatinas", s + ".png")
casos = [
    ("tres_avisos", E.tres_avisos(), 16, [2, 5, 8, 11, 13], [1.5, 4, 7, 10.5, 12.5, 15]),
    ("receta_ciega", E.receta_ciega(ingredientes=(("Piedra espiritual", None), ("Uva hinchada", G("uva_hinchada"))),
                                    resultado=("Llama frenética emergente", G("llama_emergente"))), 14, [1, 3, 5, 7, 9, 11], [.8, 2, 4, 6, 8.5, 12]),
    ("espadon_interior", E.espadon_interior(icono=G("espadon_maldicion"), remate="Desde el interior"), 14, [1, 3, 6, 9, 11],
     [.8, 1.6, 3.6, 5.5, 7.5, 12]),
]
filas = []
for nom, fn, dur, mk, ts in casos:
    fila = []
    for t in ts:
        a = fn(t, dur, mk)
        im = Image.fromarray(a[..., [2, 1, 0, 3]])
        fondo = Image.new("RGBA", im.size, (60, 70, 60, 255)); fondo.alpha_composite(im)
        fondo = fondo.convert("RGB"); fondo.thumbnail((420, 300)); fila.append(fondo)
    filas.append(fila)
W = sum(f.width for f in filas[0]); H = sum(max(f.height for f in r) for r in filas)
hoja = Image.new("RGB", (max(sum(f.width for f in r) for r in filas), H), (20, 20, 20)); y = 0
for r in filas:
    x = 0
    for f in r: hoja.paste(f, (x, y)); x += f.width
    y += max(f.height for f in r)
hoja.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "previews", "prueba_mg_nuevas.jpg"), quality=85)
print(hoja.size)
