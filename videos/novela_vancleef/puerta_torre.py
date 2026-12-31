# -*- coding: utf-8 -*-
"""La penumbra detrás de la puerta de la torre de la Colina (por el arco se veía el cielo del otro lado): python puerta_torre.py → set/fondo_puerta.glb"""
import numpy as np
from sets2 import *
s, v = nuevo(); m = s.textura(tx("deadminecarvedlog", c=(.10, .085, .075)), "penumbra"); c = np.array((27.4, 0, 18.8)); l = np.array((.55, 0, .84)); n = np.array((.84, 0, -.55)); y = lambda p, h: tuple(p + np.array((0, h, 0)))
viga(s, y(c - l * 3.4, 7.6), y(c + l * 3.4, 7.6), .3, 8.4, m, 3., "penumbra")
# el cuarto que se ve por el arco (27-dic, nota del Ajolote: era un hueco negro liso): muro de piedra al fondo, dos muros de lado, vigas, una tea en su aro, barril y costales. La lumbre la pone la toma (fogata en TEA)
pz = s.textura(Image.fromarray(np.clip(np.asarray(Image.open(A + "/set/_piedra_torre.png").convert("RGB"), np.float32) * 1.25, 0, 255).astype(np.uint8)), "piedra", .95); md = s.textura(tx("deadminecarvedlog", c=(.62, .46, .34)), "viga"); n = np.array((.75, 0, -.66)); l = np.array((.66, 0, .75)); c = np.array((29.1, 0, 17.0)); F = 3.91
viga(s, y(c - l * 3.0, F + 2.6), y(c + l * 3.0, F + 2.6), .3, 5.4, pz, 2.4, "muro")
for z in (-1, 1): viga(s, y(c + l * z * 2.9, F + 2.6), y(c + l * z * 2.9 + n * 2.6, F + 2.6), .3, 5.4, pz, 2.4, "muro"); viga(s, y(c + l * z * 1.55 + n * .25, F), y(c + l * z * 1.55 + n * .25, F + 5.2), .26, .26, md, 1.4, "poste", tuple(n))
viga(s, y(c - l * 2.9 + n * .3, F + 3.9), y(c + l * 2.9 + n * .3, F + 3.9), .28, .3, md, 1.4, "viga")
TEA = c - l * .35 + n * .42; viga(s, y(TEA - n * .3, F + 1.72), y(TEA + n * .04, F + 1.72), .07, .07, md, 1., "aro"); viga(s, y(TEA, F + 1.45), y(TEA, F + 2.15), .075, .075, md, 1., "tea", tuple(n))
b = c + l * .95 + n * 1.; v.pon(W + "barrel/westfallbarrel01.glb", b[0], F, b[2], 20, .9, apoya=True)
print("TEA", (TEA + np.array((0, F + 2.15, 0))).round(2))
v.cierra(); s.guarda(A + "/set/fondo_puerta.glb")
