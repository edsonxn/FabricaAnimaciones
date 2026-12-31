# -*- coding: utf-8 -*-
"""CARAS (R44): recorte cabeza+hombros desde pegatinas/_orig/ → pegatinas/<slug>.png (700 px). (archivo, centro x, arriba y, lado en fracción del ANCHO, luz)
Los recortes sacados de clips del propio juego entran igual: _orig/<slug>_clip.png."""
import os, sys
from PIL import Image, ImageEnhance
O = "pegatinas/_orig/"
R = {"haming": ("haming_f.png", .48, .17, .52, 1.1), "torolf": ("torolf.jpg", .58, .0, .34, 1.1), "froki": ("froki.jpg", .50, .0, .30, 1.1), "gralnach": ("gralnach_f.png", .47, .04, .52, 1), "wilhelm": ("wilhelm.jpg", .47, .0, .27, 1.15),
     "wyndelius": ("wyndelius.jpg", .46, .0, .36, 1), "valdr": ("valdr.jpg", .47, .01, .32, 1.1), "eydis": ("eydis_f.png", .51, .02, .50, 1.15), "skuli": ("skuli_f.png", .55, .05, .48, 1.6),
     "angeline": ("angeline_f.png", .57, .13, .56, 1.2), "aldis": ("aldis_f.png", .51, .06, .46, 1.45), "derkeethus": ("derkeethus_f.png", .50, .07, .52, 1), "meeko": ("meeko_f.png", .48, .02, .95, 1.05),
     "isabelle": ("isabelle_f.png", .55, .06, .46, 1.1), "ranmir": ("ranmir_f.png", .48, .03, .50, 1.1), "vex": ("vex_f.png", .50, .10, .46, 1), "torkild": ("torkild_f.png", .50, .02, .56, 1.05), "wulf": ("wulf_f.png", .50, .10, .55, 1.1),
     "selveni": ("selveni_f.png", .50, .0, .48, 1.1), "constance": ("constance_f.png", .46, .0, .50, 1), "grelod": ("grelod_f.png", .47, .0, .52, 1), "christer": ("christer_f.png", .48, .10, .46, 1.2), "fjola": ("fjola_f.png", .49, .14, .46, 1.15),
     "crescio": ("crescio_f.png", .49, .05, .50, 1.05), "lynly": ("lynly_f.png", .50, .09, .50, 1), "glover": ("glover_f.png", .53, .22, .50, 1.25), "zafiro": ("zafiro_f.png", .50, .06, .48, 1.1), "neloth": ("neloth_f.png", .54, .09, .46, 1.1),
     "sibbi": ("sibbi.jpg", .505, .0, .28, 1.1), "varona": ("varona.jpg", .49, .03, .30, 1.2), "graciano_bloodmoon": ("graciano_bloodmoon.jpg", .50, .01, .34, 1.15), "vigilancia": ("vigilancia_f.png", .56, .03, .48, 1.2)}
for s, (f, cx, y, l, luz) in R.items():
    if not os.path.exists(O + f): print("falta", f); continue
    im = Image.open(O + f).convert("RGB"); L = int(l * im.width); x = min(max(0, int(cx * im.width - L / 2)), im.width - L); y = int(y * im.width)
    c = im.crop((x, y, x + L, min(im.height, y + L))); c = c.resize((700, int(700 * c.height / c.width)), Image.LANCZOS); ImageEnhance.Brightness(c).enhance(luz).save(f"pegatinas/{s}.png")
