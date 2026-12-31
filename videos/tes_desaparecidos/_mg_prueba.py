# -*- coding: utf-8 -*-
"""Hoja de los MG nuevos en su cuadro final (y uno intermedio).  python _mg_prueba.py"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, "../../nucleo")
import mg_tes_casos as K
P = lambda s: "pegatinas/" + s + ".png"
J = "../_atlas_tamriel/mapas/skyrim_8k.jpg"
L = [
 ("caso", K.caso(11, "Fura Morrard", P("angeline"), "Soledad", "Angeline, su madre", "SIN CUERPO", 0), 6, [2.0], (1.0, 5)),
 ("caso2", K.caso(4, "Svidi", P("lynly"), "Paraje de Ivar", "Sibbi, desde la cárcel", "NO SE DEJA ENCONTRAR", 0), 6, [2.0], (5,)),
 ("hilo", K.hilo("Lo que nadie le dijo a la madre", J, (.18, .1, .72), [
    (P("angeline"), "Angeline", (.331, .2001), (.5, .35, 1.2), 0, None, (-90, 70)),
    (P("aldis"), "Capitán Aldis", (.331, .2001), (.5, .35, 1.2), 2, ("LO SABE", 3), (190, 20)),
    (None, "Fura", (.5446, .4927), None, 1, None, (120, 40))], [(0, 2, 1, 3, "SU PATRULLA NO VOLVIÓ")]), 12, [.3, 1.5, 4, 6], (4.0, 11)),
 ("anios", K.anios("La mina de Roca del Cuervo", 191, 0, 1, sub="AÑOS SIN\nSABER DE ÉL"), 8, [.4, 4.2], (2.5, 7)),
 ("diario", K.diario("El diario de Wyndelio", ("Primera entrada", "Cuarta Era, año 200", 4, 200), ("Última entrada", "Primera Era, año 1050", 1, 1050)), 9, [.4, 2.5, 5], (4, 8.5)),
 ("gatillo", K.gatillo("La señal eres tú", P("varona"), (.5, .35, 1.2), ("PARTIDA 1 · NUNCA LE HABLAS", "SIGUE VIVA"), ("PARTIDA 2 · LA SALUDAS", "MUERTA")), 12, [.4, 2, 4, 6, 7.5], (3.5, 11)),
]
for n, fn, dur, mk, ts in L:
    for t in ts:
        a = fn(t, dur, mk)
        f = np.full((1080, 1920, 3), (96, 120, 84), np.uint8)
        h, w = a.shape[:2]
        y, x = max(0, (1080 - h) // 2), max(0, (1920 - w) // 2)
        a = a[:1080, :1920]; h, w = a.shape[:2]
        k = a[..., 3:] / 255.
        f[y:y + h, x:x + w] = f[y:y + h, x:x + w] * (1 - k) + a[..., :3] * k
        Image.fromarray(f[..., ::-1]).resize((960, 540)).save(f"previews/mg_{n}_{t}.jpg", quality=88)
        print(n, t, a.shape)
fs = sorted(x for x in os.listdir("previews") if x.startswith("mg_") and x != "mg_hoja.jpg")
H = Image.new("RGB", (1920, 544 * ((len(fs) + 1) // 2)))
for i, x in enumerate(fs):
    H.paste(Image.open("previews/" + x), (i % 2 * 962, i // 2 * 544))
H.save("previews/mg_hoja.jpg", quality=85); print(fs)
