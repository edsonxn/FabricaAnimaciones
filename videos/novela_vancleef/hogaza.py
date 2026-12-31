# -*- coding: utf-8 -*-
"""La hogaza de `papi`, `camino` y `asamblea` (29-dic): python hogaza.py → set/pan.glb. Mismo tamaño y mismo apoyo que la de utileria1.pan(), pero tejida de punta a punta:
la otra tenía el polo arriba, y ahí se juntaban los tajos en un punto (parecía pelota) y se veía la costura. Sustituye a retoca_pan.py."""
import os, numpy as np
from PIL import Image, ImageFilter
import utileria1 as U
A = os.path.dirname(os.path.abspath(__file__)); TAJOS = (.28, .43, .58, .73); VUELTA = .155      # dónde cruza cada tajo el lomo, de punta a punta; VUELTA: cuánto lo rodea (bolillo.py lo alarga)
def _corta(y, u):
    """0-1: qué tan adentro de un tajo está; y de punta a punta, u alrededor (.25 = lomo)"""
    m = 0; fila = 0
    for i, c in enumerate(TAJOS): k = ((u + .25) % 1 - .5) / VUELTA; d = y - c - .055 * k; an = .021 * np.sqrt(np.clip(1 - k * k, 0, 1)); m = np.maximum(m, np.clip((an - abs(d)) / .008 + .5, 0, 1) * (abs(k) < 1)); fila = np.maximum(fila, np.exp(-((d - an) / .010) ** 2) * (abs(k) < 1))
    return m, fila
def forma(a, b):
    """a: 0-π de punta a punta · b: 0-2π alrededor (π/2 arriba) → x, y, z en yardas, base en y=0"""
    q = np.sin(a) ** .72; sy, cz = np.sin(b), np.cos(b); m, _ = _corta(a / np.pi, b / 2 / np.pi % 1)
    y = np.where(sy > 0, .100 * sy, -.085 * abs(sy) ** .55) * q; return np.stack([.24 * np.cos(a), .085 + y - .007 * m * q, .14 * cz * q * np.where(sy < 0, 1 - .10 * sy ** 2, 1)], -1)
def corteza(W=768):
    g = np.random.default_rng(11); y, u = np.mgrid[0:1:W * 1j, 0:1:W * 1j]
    n = [np.asarray(Image.fromarray(np.pad(g.random((k, k)), ((0, 0), (0, 1)), "wrap").astype(np.float32)).resize((W, W), Image.BICUBIC)) for k in (5, 14, 44, 130)]; f = .36 * n[0] + .30 * n[1] + .22 * n[2] + .12 * n[3]
    alto = np.sin(u * 2 * np.pi); c = np.array((198, 122, 54)) * (.70 + .60 * f[..., None])
    c = c * (1 - .20 * np.clip(alto, 0, 1) ** 2 * n[1])[..., None] * (1 - .34 * np.clip(-alto - .25, 0, 1))[..., None] * (1 - .20 * np.clip(abs(y - .5) * 2 - .62, 0, 1) / .38)[..., None]      # lomo tostado a manchas, piso y puntas más oscuros
    h = np.clip((n[2] * .5 + n[3] * .5 - .50) * 3.2, 0, 1) * np.clip(alto, 0, 1) * .30; c = c * (1 - h[..., None]) + np.array((236, 214, 176)) * h[..., None]      # harina
    m, o = _corta(y, u); c = c * (1 - m[..., None]) + np.array((232, 190, 122)) * (.84 + .30 * n[2][..., None]) * m[..., None]; return np.clip(c * (1 - .45 * (o * (1 - m))[..., None]), 0, 255).astype(np.uint8)
def hogaza():
    s, v = U.nuevo(); a, b = np.meshgrid(np.linspace(0, np.pi, 61), np.linspace(0, 2 * np.pi, 57))
    U.malla_reja(s, forma(a, b), np.stack([b / 2 / np.pi, a / np.pi], -1), s.textura(Image.fromarray(corteza()).filter(ImageFilter.GaussianBlur(.6)), "pan", .85), "pan", True); s.guarda(A + "/set/pan.glb")
if __name__ == "__main__": hogaza()
