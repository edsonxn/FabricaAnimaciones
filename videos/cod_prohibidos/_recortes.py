# -*- coding: utf-8 -*-
"""Recorta marcas ajenas y HUD de capturas/ y aclara -> pegatinas/cap_*.png (piezas) y capturas/*_l.png (pantalla completa).  29-dic-2026"""
from PIL import Image, ImageEnhance, ImageOps
import numpy as np
# destino: (origen, (x0, y0, x1, y1) en fracción, gamma, sin_amarillo)
R = {
 "pegatinas/cap_quirofano.png": ("kino_quirofano", (.16, .20, .86, .92), 1.35, 0), "pegatinas/cap_rojo.png": ("kino_rojo", (.12, .0, .88, .78), 1.0, 0),
 "pegatinas/cap_cohete.png": ("kino_cohete", (.22, .12, .86, .80), 1.6, 0), "pegatinas/cap_normal.png": ("kino_normal", (.08, .08, .84, .84), 1.0, 0),
 "pegatinas/cap_teatro.png": ("kino_teatro", (.0, .08, .92, 1.0), 1.0, 0), "pegatinas/cap_zombi.png": ("kino_zombi", (.33, .27, .60, .75), 1.15, 0),
 "pegatinas/cap_rota.png": ("gorod_rota", (.02, .20, .88, .79), 1.0, 1), "pegatinas/cap_codigos.png": ("gorod_codigos", (.10, .22, .90, .765), 1.0, 1),
 "pegatinas/cap_braille.png": ("gorod_braille", (.12, .12, .70, .77), 1.0, 1), "pegatinas/cap_maquina.png": ("gorod_maquina", (.40, .22, .68, .62), 1.15, 0),
 "pegatinas/cap_suelo.png": ("gorod_maquina", (.10, .18, .82, 1.0), 1.1, 0), "pegatinas/cap_cabeza.png": ("mob_cabeza2", (.22, .10, .72, .92), 1.25, 0),
 "pegatinas/cap_dempsey.png": ("five_tapiado", (.33, .24, .67, .72), 1.9, 0), "pegatinas/cap_retrato.png": ("five_retrato", (.78, .24, .97, .50), 1.5, 0),
 "capturas/eis_color_l.png": ("eis_color", (.17, .17, .97, .97), 1.15, 0), "capturas/eis_bn_l.png": ("eis_bn", (.17, .17, .97, .97), 1.45, 0),
 "capturas/teddy_l.png": ("teddy_liar", (.17, .24, .81, .88), 2.0, 0), "capturas/reja_l.png": ("mob_reja", (.20, .14, 1.0, .94), 1.35, 0),
 "capturas/cabeza_l.png": ("mob_cabeza2", (.205, .0, .80, .595), 1.35, 0), "capturas/tapiado_l.png": ("five_tapiado", (.12, .08, .87, .83), 1.9, 0),
 "capturas/retrato_l.png": ("five_retrato", (.12, .06, 1.0, .94), 1.35, 0), "capturas/archivo_l.png": ("five_archivo", (0, 0, 1, 1), 1.5, 0),
}
for d, (o, c, g, am) in R.items():
    im = Image.open(f"capturas/{o}.png").convert("RGB"); W, H = im.size
    im = im.crop((int(c[0] * W), int(c[1] * H), int(c[2] * W), int(c[3] * H)))
    a = (np.asarray(im).astype("f4") / 255) ** (1 / g); im = Image.fromarray((a * 255).astype("u1"))
    if am: im = ImageEnhance.Color(im).enhance(.35)       # el amarillo es un filtro del modo «más claro» del visor
    if d.startswith("capturas"): im = im.resize((1920, 1080), Image.LANCZOS)
    im.save(d)
L = list(R); c = 6; h = Image.new("RGB", (c * 300, 190 * -(-len(L) // c)), (70, 70, 70))
for i, p in enumerate(L):
    im = Image.open(p).convert("RGB"); im.thumbnail((294, 184)); h.paste(im, (i % c * 300 + 3, i // c * 190 + 3))
h.save("_sb/_rec.jpg", quality=85)
