# -*- coding: utf-8 -*-
"""Hoja de los MG nuevos (mg_tes_tienda) en varios momentos.  python _mg_prueba.py"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, "../../nucleo")
import mg_tes_tienda as K
P = lambda s: "pegatinas/" + s + ".png"
F = (.5, .05, 1.3)
L = [
 ("a_et", K.etiqueta(20, "La escoba", P("escoba"), "1 moneda", ("Servía para", "Invocar un atronach de la tormenta"), None), 8, [2.0], (1.2, 2.2, 5)),
 ("b_et", K.etiqueta(18, "Piel de oso", P("piel_oso"), "Casi nada", ("Las esperaba", "Temba, en Paraje de Ivar"), (P("temba"), F)), 8, [2.0], (1.2, 5)),
 ("c_fr", K.fragua("La fragua de El Podridero", [(P("escoba"), "Escoba", 0), (P("gema_alma"), "Gema superior", 1), (P("lingote_oricalco"), "Oricalco", 2), (P("sales_vacio"), "Sales de vacío", 3)], (P("baston_rayo"), "Bastón del atronach de la tormenta"), 4, ("Por una moneda de madera", 5)), 12, [.2, .8, 1.4, 2, 4, 6], (3, 4.4, 7)),
 ("d_an", K.animales("Lo que este juego llama animal", [(P("trol"), "Trol", (.5, .3, 1.3), 0), (P("mamut"), "Mamut", (.5, .5, 1), 1), (P("cauro"), "Cauro", (.5, .5, 1), 2), (P("arana_congeladora"), "Araña congeladora", (.5, .5, 1), 3), (P("oso"), "Oso", (.5, .35, 1), 4)], ("Más daño contra todos ellos", 5)), 10, [1, 2, 3, 4, 5, 6], (2.5, 8)),
 ("e_te", K.tercio("El negocio del año", P("garra_coral"), 50, 150, remate=("Quedas igual", 3)), 12, [.2, 2, 5, 8], (3.5, 6.5, 10)),
 ("f_ca", K.cajas("Solstheim", 33, P("colgante_imperio"), 500, remate=("Por «chatarra»", 2)), 10, [.5, 4, 6], (1.1, 3, 8)),
 ("g_re", K.recompra("El negocio con Urag", P("urag"), (.5, .17, 2.6), P("pergamino_sr"), ("Se lo vendes", 2000, 0), [("Lo quieres de vuelta", 4000, 1), ("Si lo convences", 3000, 2), ("Si eres su jefe", 2000, 3)], ("Lo mejor es quedar a mano", 4)), 14, [.3, 3, 6, 8, 10], (4, 7, 12)),
]
import json
O = [(20, "escoba", "Escoba", "1")] * 20
L.append(("h_rec", K.recibo("Lo que NUNCA debes vender", [(20 - q, P("escoba" if q % 2 else "temba"), "Guanteletes de Mano Férrea", "2 000", None) for q in range(20)]), 8, [3], (.4, 5)))
for n, fn, dur, mk, ts in L:
    for t in ts:
        a = fn(t, dur, mk)
        f = np.full((1080, 1920, 3), (96, 120, 84), np.uint8)
        h, w = a.shape[:2]
        if h > 1080 or w > 1920: print("SE SALE", n, a.shape)
        y, x = max(0, (1080 - h) // 2), max(0, (1920 - w) // 2)
        a = a[:1080, :1920]; h, w = a.shape[:2]
        k = a[..., 3:] / 255.
        f[y:y + h, x:x + w] = f[y:y + h, x:x + w] * (1 - k) + a[..., :3] * k
        Image.fromarray(f[..., ::-1]).resize((640, 360)).save(f"previews/mg_{n}_{t}.jpg", quality=88)
fs = sorted(x for x in os.listdir("previews") if x.startswith("mg_") and x != "mg_hoja.jpg")
H = Image.new("RGB", (1926, 362 * ((len(fs) + 2) // 3)))
for i, x in enumerate(fs):
    H.paste(Image.open("previews/" + x), (i % 3 * 642, i // 3 * 362))
H.save("previews/mg_hoja.jpg", quality=86); print(len(fs))
