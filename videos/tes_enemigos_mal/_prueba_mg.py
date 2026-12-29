# -*- coding: utf-8 -*-
"""Hoja de prueba de los MG nuevos: cada uno en 3-4 momentos sobre gris. python _prueba_mg.py [nombre…] → previews/_mg_<nombre>.jpg"""
import os, sys
import numpy as np
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(A, "..", "..", "nucleo"))
import mg_tes as T
P = lambda s: os.path.join(A, "pegatinas", s + ".png")
F3 = [("draugr", (.5, .14, 2.0)), ("atronach", (.52, .16, 2.0)), ("madre_fatua", (.56, .1, 2.3)), ("cascarudo", (.82, .25, 1.9)), ("esfera", (.5, .18, 1.9)),
      ("vampiro", (.4, .1, 2.6)), ("gato_sable", (.86, .4, 1.9)), ("spriggan", (.6, .16, 2.0)), ("falmer", (.62, .13, 2.3)), ("sacerdote", (.48, .1, 2.4)),
      ("centurion", (.5, .2, 1.9)), ("trol", (.5, .2, 1.8)), ("gargola", (.75, .22, 1.9)), ("ebano", (.4, .18, 2.0)), ("dragon", (.5, .4, 1.1))]
F3[-1] = ("dragon", (.5, .4, 1.1))
P = lambda s: os.path.join(A, "pegatinas", {"dragon_3d": "dragon"}.get(s, s) + ".png")
L = {
 "bestiario": (T.bestiario(15, "Draugr", P("draugr"), "Esperar a que salga", "Pegarle mientras sale", [("fuego", 0), ("hielo", -1), ("rayo", 0), ("veneno", None)], cuerpo=P("draugr_3d")), [], (.6, 1.1, 2.5)),
 "tablon": (T.tablon("Quince enemigos", [(P(s + "_3d"), f) for s, f in F3], 0), [2.0], (.8, 2.3, 4)),
 "una": (T.una_de_diez("Mientras se cura", P("spriggan_3d"), "Spriggan", 0, 1, 2, foco=(.55, .25, 1.3), remate= ("Guarda el aguante", 2)), [.6, 2.6, 5], (1.5, 2.9, 5.6)),
 "oido": (T.oido("Lo que oye un falmer", P("falmer_3d"), "Falmer", [("Corriendo, armadura pesada", 1.0, 0), ("Caminando", .55, 1), ("Con Amortiguar", .22, 2)], foco=(.62, .13, 2.3), tu=P("tu_3d")), [.5, 3, 5], (1.8, 4.2, 6)),
 "vuelve": (T.vuelve("La salud de un trol", P("trol"), "Trol", 0, 1, 2, 3, ("El fuego la frena", 3)), [.3, 2.5, 5, 9], (2.2, 4.6, 6.5, 10)),
 "escaner": (T.escaner("¿Estatua o gárgola?", P("gargola_piedra_3d"), P("gargola_3d"), 0, 1, 2), [.3, 2.6, 5], (1.2, 3.2, 5.5)),
 "rebote": (T.rebote("Tu ataque poderoso", P("guerrero_ebano"), "Guerrero de ébano", 0, 1, 2, arma=P("mandoble"), tu=P("tu_3d")), [.4, 1.8, 5], (1.2, 2.05, 3.2, 6.6)),
 "arriba": (T.desde_arriba("Un dragón, visto desde arriba", 0, 1, 2, cenital=P("dragon_cenital"), tu=P("tu_3d")), [.3, 2, 4], (1.2, 3, 5.6)),
 "cazados": (T.cazados("Quince enemigos y su punto débil", [(P(x + "_3d"), f, "Atronach de llamas", "Pégale mientras sale del ataúd") for x, f in F3]), [], (2.5,)),
}
for n, (fn, mk, ts) in L.items():
    if len(sys.argv) > 1 and n not in sys.argv[1:]:
        continue
    fs = []
    for t in ts:
        a = fn(t, 12, mk)
        im = Image.fromarray(a[..., [2, 1, 0, 3]])
        f = Image.new("RGBA", (1920, 1080), (120, 132, 120, 255)); f.alpha_composite(im, (max(0, (1920 - im.width) // 2), max(0, (1080 - im.height) // 2)))
        fs.append(f.convert("RGB").resize((800, 450)))
    h = Image.new("RGB", (1600, 450 * ((len(fs) + 1) // 2)))
    for i, f in enumerate(fs):
        h.paste(f, (800 * (i % 2), 450 * (i // 2)))
    h.save(os.path.join(A, "previews", f"_mg_{n}.jpg"), quality=88); print(n, a.shape)
