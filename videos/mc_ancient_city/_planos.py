# -*- coding: utf-8 -*-
"""Hornea planos.json: la planta (vista de arriba) de las ruinas con el color medio de su textura. python _planos.py"""
import json, os
import numpy as np
from PIL import Image
from nbt import pieza
T = "../_kit_atlas3d/modelos_mc/textures/block/"; C = {}
def color(b):
    if b in C: return C[b]
    b0 = b.replace("polished_deepslate_stairs", "polished_deepslate").replace("polished_deepslate_slab", "polished_deepslate")
    for q in (b0, b0 + "_top", b0.replace("_stairs", "s").replace("_slab", "s"), b0.replace("_stairs", "").replace("_slab", ""), b0.replace("_carpet", "_wool"), {"water": "water_still", "snow": "snow", "chest": "oak_planks", "white_candle": "white_candle"}.get(b, "deepslate")):
        if os.path.exists(T + q + ".png"):
            a = np.asarray(Image.open(T + q + ".png").convert("RGBA")).reshape(-1, 4).astype(float); a = a[a[:, 3] > 20]; c = a[:, :3].mean(0)
            if b == "water": c = c * np.array([.25, .46, .9])
            C[b] = c; return c
    C[b] = None; return None
R = {}
for n in ("barracks", "camp_1", "chamber_1", "ice_box_1", "sauna_1"):
    s, B = pieza("structures/" + n); m = np.zeros((s[0], s[2], 4)); alt = np.full((s[0], s[2]), -1)
    tope = {"ice_box_1": 3, "sauna_1": 5}.get(n, 99)                          # sin techo: se ve el interior
    for (x, y, z), b, *_ in B:
        if b in ("air", "jigsaw", "structure_void") or y > tope or y <= alt[x, z]: continue
        c = color(b)
        if c is None: continue
        m[x, z] = [*np.clip(c * (1.25 + .12 * y), 0, 255), 255]; alt[x, z] = y
    R[n] = m.astype(int).tolist(); print(n, s, int((m[..., 3] > 0).sum()))
json.dump(R, open("planos.json", "w"))
