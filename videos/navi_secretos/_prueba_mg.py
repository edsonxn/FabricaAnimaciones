# -*- coding: utf-8 -*-
"""Hoja de prueba de las animaciones nuevas de navi_secretos (§R48): python _prueba_mg.py -> previews/mg_<nombre>.jpg"""
import os, sys
sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo")
import numpy as np
from PIL import Image, ImageDraw
import mg_oot as O
P = "pegatinas/"
fondo = Image.open(r"C:\FabricaAnimaciones\videos\navi_secretos\pegatinas\arbol_deku.png").convert("RGB").resize((1920, 1080))
def hoja(nombre, fn, dur, marcas, tiempos):
    cuad = []
    for t in tiempos:
        a = fn(t, dur, marcas)
        im = Image.fromarray(a[..., [2, 1, 0, 3]], "RGBA")
        f = fondo.copy().convert("RGBA")
        f.alpha_composite(im, ((1920 - im.width) // 2, (1080 - im.height) // 2))
        f = f.convert("RGB").resize((640, 360)); ImageDraw.Draw(f).text((6, 6), f"{t:.1f}s", fill=(255, 255, 0)); cuad.append(f)
    W = Image.new("RGB", (1280, 360 * ((len(cuad) + 1) // 2)))
    for i, c in enumerate(cuad): W.paste(c, ((i % 2) * 640, (i // 2) * 360))
    os.makedirs("previews", exist_ok=True); W.save(f"previews/mg_{nombre}.jpg", quality=82)
ninos = [(P + "kokiri_0.png", "Kokiri"), (P + "saria.png", "Saria"), (P + "mido.png", "Mido"), (P + "kokiri_3.png", "Kokiri"), (P + "link_nino.png", "Link")]
hoja("kokiri", O.kokiri_lejos(ninos), 9, [2.0, 5.5], [1.0, 3.0, 4.5, 7.0])
hoja("nombre", O.navi_nombre(), 9, [2.2, 4.5], [1.2, 3.0, 5.0, 7.5])
items = [(P + "keese.png", "Keese", "enemigo", (255, 255, 0)), (P + "rey_dodongo.png", "Rey Dodongo", "jefe", (255, 255, 0)),
         (P + "saria.png", "Saria", "personaje", (150, 150, 255)), (P + "cofre_oot.png", "Cofre", "todo lo demás", (0, 255, 0))]
hoja("colores", O.fijar_colores(items), 10, [.8, 2.2, 3.6, 5.0, 6.5], [1.5, 3.0, 5.6, 8.5])
hoja("audicion", O.audicion(), 10, [1.5, 3.2, 5.5], [1.0, 2.5, 4.2, 8.5])
print("ok")
