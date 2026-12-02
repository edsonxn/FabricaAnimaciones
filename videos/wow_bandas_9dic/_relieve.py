# -*- coding: utf-8 -*-
"""Relieve de los mapas 3D (2-dic-2026): `preparar.py alturas` sale del color del arte y deja PLANA la nieve (Cuna del Invierno)
y el monte Hyjal (verde). Aquí se corrige con lo que dice el mapa del juego: el Hyjal es una montaña con la cima en la Cumbre de
la Eternidad (lienzo 19888, 11152; Nordrassil), Cuna del Invierno es un valle alto con crestas, el Marjal es bajo.
python _relieve.py  → mapas/<n>_alt.png (pisa la salida de preparar.py)"""
import json
import os

import cv2
import numpy as np

D = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(D, "mapas")
R = json.load(open(os.path.join(M, "_rects.json")))
CUMBRE = (19888, 11152)


def uv(n, x, y):
    (x0, y0), (x1, y1) = R[n]["rect"]
    return (x - x0) / (x1 - x0), (y - y0) / (y1 - y0)


def cargar(n):
    a = cv2.imread(os.path.join(M, n + "_alt.png"), cv2.IMREAD_UNCHANGED).astype(np.float32)
    a = a / (65535 if a.max() > 255 else 255)
    im = cv2.imread(os.path.join(M, n + ".jpg"))
    im = cv2.resize(im, (a.shape[1], a.shape[0]), interpolation=cv2.INTER_AREA)
    return a, im


def domo(shape, u, v, ru, rv):
    h, w = shape
    Y, X = np.mgrid[0:h, 0:w]
    d = ((X / w - u) / ru) ** 2 + ((Y / h - v) / rv) ** 2
    return np.exp(-d * 2.2)


def nieve(im):
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32)
    m = ((hsv[..., 1] < 45) & (hsv[..., 2] > 170)).astype(np.float32)
    return cv2.GaussianBlur(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), (0, 0), 6)


def trazo(im):
    g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255, (0, 0), 1.2)
    e = cv2.GaussianBlur(np.abs(cv2.Laplacian(g, cv2.CV_32F, ksize=3)), (0, 0), 4)
    return np.clip(e / (np.percentile(e, 99) + 1e-6), 0, 1)


def guardar(n, a):
    a = cv2.GaussianBlur(np.clip(a, 0, 1), (0, 0), 1.5)
    cv2.imwrite(os.path.join(M, n + "_alt.png"), (a * 65535).astype(np.uint16))
    print(n, a.shape, round(float(a.mean()), 3))


for n in ("norte_kalimdor", "hyjal_3d"):
    a, im = cargar(n)
    u, v = uv(n, *CUMBRE)
    ru = 1500 / (R[n]["rect"][1][0] - R[n]["rect"][0][0])
    rv = 1100 / (R[n]["rect"][1][1] - R[n]["rect"][0][1])
    a = a * .45 + domo(a.shape, u, v, ru, rv) * .62 + trazo(im) * .12
    if n == "norte_kalimdor":
        s = nieve(im)
        a = a + s * (.30 + trazo(im) * .30)
    guardar(n, a)

a, im = cargar("marjal_3d")
guardar("marjal_3d", a * .55)
