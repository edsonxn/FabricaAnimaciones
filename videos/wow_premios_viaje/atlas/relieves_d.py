# -*- coding: utf-8 -*-
"""Relieves de las tomas D (Gavilán, 21-dic).  python relieves_d.py  → mapas/{interior_jintha, interior_cascada, vallefresno_lago, cuna_garganta}.png (.npy = 0-1)"""
import os
import numpy as np
from PIL import Image, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); W, H, D = 4096, 2732, 66.7
s = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1))
mezcla = lambda x, a, b: s((x - a) / (b - a))
X, Y = np.meshgrid((np.arange(W) + .5) / W, (np.arange(H) + .5) / H)


def ruido(paso, sem):
    r = np.random.default_rng(sem).random((int(D / paso) + 3, int(100 / paso) + 3)).astype("float32")
    return np.asarray(Image.fromarray(r).resize((W, H), Image.BICUBIC))


def guarda(n, z, b=1.6):
    z = np.clip(z, 0, 1); im = Image.fromarray((z * 255).round().astype("uint8")).filter(ImageFilter.GaussianBlur(b)); im.save(os.path.join(A, "mapas", n + ".png")); np.save(os.path.join(A, "mapas", n + ".npy"), np.asarray(im).astype("float32") / 255)


def local(c): return (X - c[0]) * 100, (Y - c[1]) * D


def jintha(c=(.630, .745)):                                    # cuatro terrazas de 1,9 de fondo mirando al sur y una escalera hundida en medio
    x, z = local(c); lev = (2.4 - z) / 1.9
    esc = np.clip(np.floor(lev) + 1, 0, 4) / 4; ram = np.clip(lev, 0, 4) / 4
    h = np.where(np.abs(x) < .46, ram, esc); lado = 1 - mezcla(np.abs(x) + (ruido(1.1, 2) - .5) * .8, 3.7, 5.4); atras = 1 - mezcla(-z, 6.2, 9.5)
    guarda("interior_jintha", h * lado * atras, 1.1)


def cascada(c=(.808, .4535)):                                  # meseta al oeste (1,0), pared de ~1 de ancho y el mar al este (0); el cauce, apenas hundido
    x, z = local(c); borde = x + (ruido(1.3, 5) - .5) * .9 * mezcla(np.abs(z), .5, 1.6)
    h = (1 - mezcla(borde, -.95, .10)) * (1 - .035 * (1 - mezcla(np.abs(z), .45, .75))); h *= .90 + .10 * ruido(2.2, 9) * mezcla(np.abs(z), .7, 2)
    bajo = 0 * np.exp(-((x - 1.15) ** 2 + (z - .35) ** 2) / .55)
    guarda("interior_cascada", np.maximum(h, bajo) * (1 - mezcla(-x, 6, 11)) if False else np.maximum(h * (1 - mezcla(-x, 7, 13)) * (1 - mezcla(np.abs(z), 7, 13)), bajo), 1.4)


def lago(c=(.487, .705)):
    x, z = local(c); a = np.arctan2(z / 2.35, x / 4.1); r = np.hypot(x / 4.1, z / 2.35) * (1 + .07 * np.sin(3 * a + 1) + .05 * np.sin(5 * a + 2.2))
    guarda("vallefresno_lago", (.55 * mezcla(r, .80, 1.12) + .10 * mezcla(r, 1.2, 2.4) * ruido(1.6, 4)) * (1 - mezcla(r, 3.2, 4.6)), 2)


def garganta(c=(.590, .845)):                                  # cañón de norte a sur: suelo de 3 de ancho, paredes de nieve
    x, z = local(c); eje = .35 * np.sin(z * .55); d = np.abs(x - eje) + (ruido(1.0, 7) - .5) * .7
    p = mezcla(d, 1.45, 3.1) * (.72 + .28 * ruido(1.7, 8)); guarda("cuna_garganta", p * (1 - mezcla(np.abs(z), 5.6, 9.5)) * (1 - mezcla(d, 5, 9)), 2)


def playa():                                                    # sur de Tanaris: la costa trazada a mano sobre el mapa M
    from PIL import ImageDraw
    c = [(.40, .60), (.62, .60), (.605, .80), (.617, .83), (.608, .88), (.602, .895), (.597, .912), (.588, .930), (.575, .942), (.566, .960), (.553, .976), (.535, .985), (.520, .976), (.514, .960), (.500, .945), (.494, .900), (.484, .876), (.460, .866), (.40, .86)]
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([(u * W, v * H) for u, v in c], fill=255); k = lambda r: np.asarray(m.filter(ImageFilter.GaussianBlur(r))).astype("float32") / 255
    a, b = k(16), k(55); z = np.where(np.asarray(m) > 0, .30 + .30 * mezcla(a, .5, 1) + .22 * mezcla(b, .55, 1) * (.7 + .3 * ruido(1.4, 6)), .30 * mezcla(a, 0, .5) ** 1.2 * .9)
    guarda("tanaris_playa", z * mezcla(Y, .70, .82), 5)


def mulgore(c=(.385, .27)):                                   # las cinco mesas de Cima del Trueno y, 12 unidades al norte, la meseta de las arañas (no sale en el mapa M)
    h = np.zeros((H, W), "float32"); q = (ruido(.9, 31) - .5)
    for u, v, rx, rz, al, w in ((.349, .205, 1.9, 1.5, .52, .5), (.396, .233, 2.0, 1.1, .60, .5), (.452, .219, 1.6, 1.2, .50, .5), (.385, .300, 2.7, 1.7, .66, .5), (.415, .332, 1.5, 1.3, .46, .5), (.331, .086, 2.9, 1.75, 1.0, .35)):
        x, z = local((u, v)); r = np.hypot(x / rx, z / rz) + q * .16; h = np.maximum(h, al * (1 - mezcla(r, .94, .94 + w / rx)) * (.965 + .035 * ruido(.7, 8)))
    guarda("mulgore_mesetas", h, 1.2)


if __name__ == "__main__":
    jintha(); cascada(); lago(); garganta(); playa(); mulgore(); print("ok")
