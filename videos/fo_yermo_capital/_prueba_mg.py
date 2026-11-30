# -*- coding: utf-8 -*-
"""Prueba de las 3 animaciones nuevas de mg_fo (anios, antes_despues, holocinta) sobre un fondo -> previews/_prueba_mg.jpg"""
import os
import sys

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
import mg_fo as F  # noqa: E402

fs = [F.anios([(2077, "La Gran Guerra"), (2277, "Fallout 3"), (2287, "Fallout 4")], foco=1),
      F.antes_despues("Hermandad de Acero", ["Líder: *Owyn Lyons*", "Base: la Ciudadela", "Misión: proteger al Yermo"],
                      ["Líder: *Arthur Maxson*", "Base: la Prydwen", "Misión: purgar lo no humano"]),
      F.holocinta("Registro de prueba", ["Una línea de prueba de la holocinta.", "Y una segunda línea, un poco más larga que la primera."],
                  autor="Alguien del Yermo")]
fondo = Image.new("RGBA", (1920, 1080), (110, 96, 70, 255))
celdas = []
for f in fs:
    for t in (0.5, 1.7, 4.2):
        a = f(t, 5.0, [])
        im = Image.fromarray(a[..., [2, 1, 0, 3]].copy(), "RGBA")
        b = fondo.copy()
        b.alpha_composite(im, ((1920 - im.width) // 2, (1080 - im.height) // 2))
        celdas.append(b.convert("RGB").resize((640, 360)))
hoja = Image.new("RGB", (1920, 1080))
for i, c in enumerate(celdas):
    hoja.paste(c, ((i % 3) * 640, (i // 3) * 360))
os.makedirs(os.path.join(AQUI, "previews"), exist_ok=True)
hoja.save(os.path.join(AQUI, "previews", "_prueba_mg.jpg"), quality=85)
print("ok")
