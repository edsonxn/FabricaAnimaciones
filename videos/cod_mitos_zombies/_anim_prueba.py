# -*- coding: utf-8 -*-
"""Hoja de prueba de las animaciones nuevas (R48) de cod_mitos_zombies -> previews/anim_nueva_hoja.jpg"""
import sys, os
sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo")
import numpy as np
from PIL import Image, ImageDraw
import mg_cod as C

fondo = Image.new("RGB", (1920, 1080), (70, 80, 60))
d = ImageDraw.Draw(fondo)
for y in range(0, 1080, 60):
    d.rectangle((0, y, 1920, y + 30), fill=(90, 96, 74))
pruebas = [
    ("poligrafo", C.poligrafo("Si le disparas al mono con la Ray Gun, te devuelve tu arma Pack-a-Punch", "FALSO"), [.5, 2.0, 3.2], [1.0, 2.5, 3.8]),
    ("rumor", C.rumor([("FORO · 2009", "Hay una sala secreta en Der Riese"), ("PATIO · 2010", "En la sala secreta hay un arma"),
                        ("YOUTUBE · 2011", "Si haces el ritual, te da la Ray Gun Mark 3 y perks infinitas")]), [.5, 1.4, 2.3, 3.2], [1.0, 2.0, 3.6]),
    ("pruebas", C.pruebas("100 tiradas de la Caja", 100, 0, "Dejar caer una granada antes de abrirla", "nada cambia"), [.5, 2.6], [1.2, 2.0, 3.2]),
    ("meta_subs", C.meta_subs(421, 1000), [.4, 2.2], [1.0, 1.8, 2.5]),
]
celdas = []
for nom, fn, marcas, tiempos in pruebas:
    for t in tiempos:
        a = fn(t, 6.0, marcas)
        arr = np.asarray(a)
        if arr.shape[2] == 4:
            rgba = arr[..., [2, 1, 0, 3]]
        im = Image.fromarray(rgba.astype(np.uint8), "RGBA")
        f = fondo.copy().convert("RGBA")
        x = max(0, (1920 - im.width) // 2); y = max(0, (1080 - im.height) // 2)
        f.alpha_composite(im.crop((0, 0, min(im.width, 1920), min(im.height, 1080))), (x, y))
        c = f.convert("RGB").resize((640, 360))
        ImageDraw.Draw(c).text((8, 8), f"{nom} t={t}", fill=(255, 255, 0))
        celdas.append(c)
cols = 3
filas = (len(celdas) + cols - 1) // cols
hoja = Image.new("RGB", (640 * cols, 360 * filas))
for i, c in enumerate(celdas):
    hoja.paste(c, ((i % cols) * 640, (i // cols) * 360))
os.makedirs("previews", exist_ok=True)
hoja.save("previews/anim_nueva_hoja.jpg", quality=85)
print("ok", hoja.size)
