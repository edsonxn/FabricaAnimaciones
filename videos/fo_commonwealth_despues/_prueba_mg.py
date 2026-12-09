# -*- coding: utf-8 -*-
"""Hoja de prueba de las 4 animaciones NUEVAS de este video (mg_fo: visiones, palabras_prohibidas, matriz_finales, hermanos)
→ previews/_prueba_mg.jpg (fondo = un cuadro real de los clips)."""
import os, sys, subprocess
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
import mg_fo as F
P = lambda s: os.path.join(AQUI, "pegatinas", s + ".png")
fs = [
    (F.visiones([(P("c1_minutemen"), "Minutemen", "Una tierra con esperanza otra vez"),
                 (P("c1_hermandad"), "Hermandad", "Una tierra asegurada y contenida"),
                 (P("c1_ferrocarril"), "Ferrocarril", "Nunca sabrán de tu sacrificio"),
                 (P("c1_instituto"), "Instituto", "No te amarán, pero salvarás a la humanidad")], grieta=3),
     8.0, [1.0, 2.2, 3.4, 4.6, 6.0]),
    (F.palabras_prohibidas(["Synth", "Instituto", "Ferrocarril", "Minutemen"],
                           objetos=["Tema de Fallout 4", "Guía de la Commonwealth", "Criolator", "Mark 28", "Consola del Instituto"]),
     9.0, [3.0, 4.0, 4.8, 5.6, 6.4, 7.2]),
    (F.matriz_finales([(P("c1_minutemen"), "Minutemen"), (P("c1_hermandad"), "Hermandad"), (P("c1_ferrocarril"), "Ferrocarril"),
                       (P("c1_instituto"), "Instituto")], ["¿Prydwen en el cielo?", "¿Maxson vivo?"],
                      [[None, True], [True, True], [False, False], [False, True]], quedan=(0, 1),
                      remate="Solo pintó un nombre en un casco"), 9.0, [.8, 1.6, 2.4, 3.2, 4.6, 6.2]),
    (F.hermanos((P("c4_hancock"), "John Hancock", "alcalde de Goodneighbor", None),
                (P("c3_mcdonough"), "Alcalde McDonough", "alcalde de Diamond City", None), "hermanos",
                revela=(1, "SYNTH")), 7.0, [1.0, 2.8]),
]
ts = [.4, 2.0, 4.0, 6.6]
fr = os.path.join(AQUI, "previews", "_fondo_prueba.jpg")
subprocess.run([r"C:\ffmpeg\bin\ffmpeg", "-v", "error", "-y", "-ss", "3", "-i", os.path.join(AQUI, "medios", "scene-040.mp4"),
                "-frames:v", "1", "-vf", "scale=1920:1080", fr])
fondo = np.array(Image.open(fr).convert("RGB")) if os.path.exists(fr) else np.full((1080, 1920, 3), 60, np.uint8)
filas = []
for fn, dur, marcas in fs:
    fila = []
    for t in ts:
        a = fn(t, dur, marcas)
        im = Image.fromarray(fondo.copy())
        p = Image.fromarray(a[..., [2, 1, 0, 3]])
        if p.width > 1920:
            p = p.resize((1920, int(p.height * 1920 / p.width)))
        im.paste(p, ((1920 - p.width) // 2, (1080 - p.height) // 2), p)
        fila.append(im.resize((640, 360)))
    filas.append(fila)
hoja = Image.new("RGB", (640 * len(ts), 360 * len(filas)))
for r, fila in enumerate(filas):
    for c, im in enumerate(fila):
        hoja.paste(im, (640 * c, 360 * r))
hoja.save(os.path.join(AQUI, "previews", "_prueba_mg.jpg"), quality=85)
print("previews/_prueba_mg.jpg")
