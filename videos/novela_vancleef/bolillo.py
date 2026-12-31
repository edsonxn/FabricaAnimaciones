# -*- coding: utf-8 -*-
"""El pan mágico de Fendrel en `escolta` (29-dic, v2): python bolillo.py → set/bolillo.glb. Es la hogaza de hogaza.py en chico, sin base plana y con los tajos dando casi toda la vuelta:
va en el puño y gira con la mano, así que por cualquier lado tiene que verse el corte (el de antes, de lado, parecía un disco de madera naranja)."""
import os, numpy as np
from PIL import Image, ImageFilter
import utileria1 as U, hogaza as H
A = os.path.dirname(os.path.abspath(__file__)); L, R = .112, .046
def bolillo():
    H.VUELTA = .20; H.TAJOS = (.25, .42, .59, .76); s, v = U.nuevo(); a, b = np.meshgrid(np.linspace(0, np.pi, 49), np.linspace(0, 2 * np.pi, 49)); q = np.sin(a) ** .62; m, _ = H._corta(a / np.pi, b / 2 / np.pi % 1); r = R * q - .005 * m * q
    c = H.corteza().astype(np.float32); g = c.mean(-1, keepdims=True); c = np.clip((g + (c - g) * .80) * np.array((1.06, 1.12, 1.12)), 0, 255).astype(np.uint8)      # menos naranja: el sol de la tarde ya lo calienta
    U.malla_reja(s, np.stack([L * np.cos(a), np.sin(b) * r * .92, np.cos(b) * r * 1.08], -1), np.stack([b / 2 / np.pi, a / np.pi], -1), s.textura(Image.fromarray(c).filter(ImageFilter.GaussianBlur(.6)), "bolillo", .85), "bolillo", True); s.guarda(A + "/set/bolillo.glb"); Image.fromarray(c).save(A + "/previews/_z.jpg")
if __name__ == "__main__": bolillo()
