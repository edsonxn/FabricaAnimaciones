# -*- coding: utf-8 -*-
# YA NO SE USA (29-dic, 15:30): `hogaza.py` teje el pan de nuevo; correr este sobre el nuevo lo echa a perder.
"""El pan de cerca (29-dic, papi 16.1): la corteza no cerraba al dar la vuelta (corte recto) y los tres tajos acababan a escuadra. python retoca_pan.py → set/pan.glb (UNA vez; el de antes se detecta por la costura)"""
raise SystemExit("usa hogaza.py")
import os, numpy as np, retoca_glb as R
f = os.path.dirname(os.path.abspath(__file__)) + "/set/pan.glb"; j, b = R.leer(f); a = R.imagen(j, b, 0); W = a.shape[1]
if abs(a[:, 0] - a[:, -1])[..., :3].mean() < 3: raise SystemExit("ya cierra")
yy, xx = np.mgrid[0:1:W * 1j, 0:1:W * 1j]; s = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)); costra = np.roll(a[..., :3], W // 2, 1)      # la media vuelta de enfrente no tiene tajos
for u in (.12, .25, .38): m = (np.exp(-((xx - u - .03 * np.sin(yy * 9)) / .022) ** 2) * s((yy - .27) / .13))[..., None]; a[..., :3] = a[..., :3] * (1 - m) + costra * m
n = 56; t = s(np.arange(n) / (n - 1))[None, :, None]; a[:, -n:, :3] = a[:, -n:, :3] * (1 - t) + a[:, :n][:, ::-1, :3] * t
a[..., :3] *= ((1 - .38 * s((yy - .70) / .30)) / np.where(yy > .8, .6, 1))[..., None]      # la base tostada entraba con un filo: de frente parecía un tronco cortado
print("costura", abs(a[:, 0] - a[:, -1])[..., :3].mean().round(2)); R.cambia(j, b, 0, a); R.guarda(f, j, b)
from PIL import Image; Image.fromarray(np.clip(np.concatenate([a, a], 1)[..., :3], 0, 255).astype(np.uint8)).save(os.path.dirname(f) + "/../previews/_pan.png")
