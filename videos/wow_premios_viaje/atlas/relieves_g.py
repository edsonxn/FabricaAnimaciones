# -*- coding: utf-8 -*-
"""Relieves de las tomas G (Gavilán, 21-dic).  python relieves_g.py  → mapas/mundo_4k.jpg, mundo_costas.png (tierra 1, mar 0) y pantano_canal.png"""
import os
import shutil

import cv2
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(A, "../../_kit_atlas3d/mapas/mundo/azeroth_mundo_4k.jpg")


def costas():
    shutil.copy(K, os.path.join(A, "mapas/mundo_4k.jpg")); im = cv2.imread(K); im = cv2.GaussianBlur(im, (0, 0), 7); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); H, W = hsv.shape[:2]
    m = ((hsv[..., 1] > 142) & (hsv[..., 2] > 70)).astype("uint8"); caja = np.zeros_like(m)
    for a, b, c, d in ((.10, .06, .425, .885), (.645, .075, .91, .845), (.36, .61, .41, .70), (.50, .62, .57, .76), (.545, .095, .635, .20), (.125, .10, .205, .21)): caja[int(b * H):int(d * H), int(a * W):int(c * W)] = 1
    m = cv2.morphologyEx(m * caja, cv2.MORPH_CLOSE, np.ones((31, 31), "uint8")); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((25, 25), "uint8"))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 9000]).astype("float32")
    cs, _ = cv2.findContours(m.astype("uint8"), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = cv2.drawContours(np.zeros((H, W), "float32"), cs, -1, 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), 9); cv2.imwrite(os.path.join(A, "mapas/mundo_costas.png"), (m * 255).astype("uint8"))
    v = cv2.imread(K); cv2.drawContours(v, cs, -1, (0, 0, 255), 9); cv2.imwrite(os.path.join(A, "previews/_costas.jpg"), cv2.resize(v, (1100, 734), interpolation=cv2.INTER_AREA))


def canal(c=(.229, .483)):                                       # el río que pasa bajo el puente del Pantano: cauce de norte a sur, hundido entre dos orillas
    W, H, D = 4096, 2732, 66.7; X, Y = np.meshgrid((np.arange(W) + .5) / W, (np.arange(H) + .5) / H); x, z = (X - c[0]) * 100, (Y - c[1]) * D
    r = np.random.default_rng(5).random((60, 90)).astype("float32"); r = cv2.resize(r, (W, H), interpolation=cv2.INTER_CUBIC); e = np.abs(x + .35 * np.sin(z * .55)) + (r - .5) * .5
    s = lambda q: np.clip(q, 0, 1) ** 2 * (3 - 2 * np.clip(q, 0, 1)); h = .10 + .90 * s((e - 1.75) / .85); h *= .92 + .08 * r; h *= 1 - s((np.hypot(x, z) - 9) / 5)
    cv2.imwrite(os.path.join(A, "mapas/pantano_canal.png"), (np.clip(cv2.GaussianBlur(h.astype("float32"), (0, 0), 2), 0, 1) * 255).astype("uint8"))


def playa(c=(.790, .790)):                                       # la costa de Poblado Sañadiente: tierra al oeste, arena que baja y mar al este
    W, H, D = 4096, 2732, 66.7; X, Y = np.meshgrid((np.arange(W) + .5) / W, (np.arange(H) + .5) / H); x, z = (X - c[0]) * 100, (Y - c[1]) * D
    r = cv2.resize(np.random.default_rng(8).random((60, 90)).astype("float32"), (W, H), interpolation=cv2.INTER_CUBIC); s = lambda q: np.clip(q, 0, 1) ** 2 * (3 - 2 * np.clip(q, 0, 1))
    h = 1 - s((x + .5 * np.sin(z * .5) + (r - .5) * 1.4 - 2.4) / 2.6); h *= 1 - s((np.hypot(x, z) - 12) / 6); cv2.imwrite(os.path.join(A, "mapas/interior_playa.png"), (np.clip(cv2.GaussianBlur(h.astype("float32"), (0, 0), 2), 0, 1) * 255).astype("uint8"))


if __name__ == "__main__": costas(); canal(); playa()
