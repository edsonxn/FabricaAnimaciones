# -*- coding: utf-8 -*-
"""Relieve de Elwynn para P6C: suben las montañas DIBUJADAS en el mapa (contornos a mano); bosque, ríos y el pie de la ciudad quedan llanos."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); W, H = 1024, 683
im = Image.open(os.path.join(A, "mapas/elwynn_4k.jpg")).convert("RGB").resize((W, H), Image.LANCZOS); a = np.asarray(im).astype(float)
bl = lambda x, r: np.asarray(Image.fromarray(np.clip(x * 255, 0, 255).astype("u1")).filter(ImageFilter.GaussianBlur(r))).astype(float) / 255
# cordilleras a mano (px de la vista de 900 x 600): el filtro por color levantaba ríos, letreros y la propia ciudad
SIERRAS = [[(318, 62), (420, 34), (545, 52), (580, 150), (520, 170), (500, 120), (400, 72), (345, 118)], [(395, 125), (478, 128), (505, 175), (478, 205), (400, 190), (345, 190), (320, 160)],
           [(530, 172), (640, 160), (760, 168), (835, 190), (835, 370), (790, 330), (745, 235), (640, 212), (575, 232), (560, 320), (480, 330), (455, 290), (520, 230)],
           [(128, 250), (170, 300), (240, 320), (262, 350), (175, 350), (165, 410), (128, 400), (108, 330)]]
c = Image.new("L", (W, H)); dr = ImageDraw.Draw(c)
for q in SIERRAS: dr.polygon([(x * W / 900, y * H / 600) for x, y in q], fill=255)
agua = bl(np.clip((a[..., 2] - a[..., 0] + 14) / 20, 0, 1), 3); m = np.asarray(c.filter(ImageFilter.GaussianBlur(9))).astype(float) / 255 * (1 - np.clip(agua * 1.8, 0, 1))
r = np.random.default_rng(141); n = np.zeros((H, W))
for k, w in ((9, .5), (20, .3), (44, .2)):
    x = np.asarray(Image.fromarray((r.random((int(k * H / W) + 2, k)) * 255).astype("u1")).resize((W, H), Image.BICUBIC)) / 255; n += w * (1 - np.abs(2 * x - 1))
yy, xx = np.mgrid[0:H, 0:W]; d = np.hypot((xx / W - .3225) * 100, (yy / H - .485) * 66.7); lado = np.clip((d - 9) / 8, 0, 1)              # llano alrededor de la puerta
mar = np.clip((xx / W - .10) / .05, 0, 1); orilla = np.clip(np.minimum.reduce([xx, yy, W - xx, H - yy]) / 60, 0, 1)
h = bl(np.clip(m * (.35 + .9 * n), 0, 1) * lado * mar * orilla, 4); h /= h.max()
Image.fromarray((h * 255).astype("u1")).save(os.path.join(A, "mapas/elwynn_relieve.png")); print("relieve: cubre", round(float((h > .3).mean()), 2), "del mapa · puerta", round(float(h[int(.485 * H), int(.3225 * W)]), 3))
b = Image.blend(im, Image.fromarray((h * 255).astype("u1")).convert("RGB"), .6); b.resize((900, 600)).save(os.path.join(A, "previews/elwynn_relieve.jpg"))
