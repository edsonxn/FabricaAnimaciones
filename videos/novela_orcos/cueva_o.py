# -*- coding: utf-8 -*-
"""La cueva de los diablillos (md_warmcave, sala de en medio). python cueva_o.py → set/cueva.glb + cueva_alto.npz. El grupo entra por x = 0 y los diablillos llenan x −5…−24; largo en x, z ±10"""
import numpy as np, lugar_o as LO; from glb_corta import corta
F = "C:/FabricaPesados/wowexport/world/wmo/dungeon/md_mountaincave/md_warmcave.glb"; E = .75; C0 = (-72, -7.6, 13)
def frio(im):
    "de naranja a piedra fría: los diablillos son rojos y tienen que resaltar"
    im = im.convert("RGB"); x = np.asarray(im, np.float32) / 255; g = x @ np.array([.45, .4, .15], np.float32); g = g[..., None]; y = g * np.array([.92, .88, 1.10]) * .78 + x * .22; return LO.L.Image.fromarray((np.clip(y * .98, 0, 1) * 255).astype("uint8"))
if __name__ == "__main__":
    T = corta(F, "set/cueva.glb", lambda C: ((C[..., 0].min(1) > -140) & (C[..., 0].min(1) < 45) & (C[..., 2].min(1) > -34) & (C[..., 2].max(1) < 95)), mueve=C0, esc=E, tinte=frio); print(T.reshape(-1, 3).min(0), T.reshape(-1, 3).max(0), len(T))
    a, b, d = T[:, 0], T[:, 1], T[:, 2]; D = (b[:, 2] - d[:, 2]) * (a[:, 0] - d[:, 0]) + (d[:, 0] - b[:, 0]) * (a[:, 2] - d[:, 2]); D = np.where(abs(D) < 1e-9, 1e-9, D); n = 121; x0 = -60.; H = np.zeros((n, n), np.float32)
    for i in range(n):
        for j in range(n):
            x, z = x0 + j, x0 + i; u = ((b[:, 2] - d[:, 2]) * (x - d[:, 0]) + (d[:, 0] - b[:, 0]) * (z - d[:, 2])) / D; v = ((d[:, 2] - a[:, 2]) * (x - d[:, 0]) + (a[:, 0] - d[:, 0]) * (z - d[:, 2])) / D; k = (u >= 0) & (v >= 0) & (u + v <= 1); y = (u * a[:, 1] + v * b[:, 1] + (1 - u - v) * d[:, 1])[k]; y = y[y < 2.4]; H[i, j] = y.max() if len(y) else 0      # el piso, no el techo
    np.savez("set/cueva_alto.npz", H=H, x0=x0, paso=1., c=np.zeros(3)); print("z\\x", list(range(-36, 10, 3)))
    for z in range(-12, 15, 3): print(z, [round(float(H[z + 60, x + 60]), 1) for x in range(-36, 10, 3)])
