# -*- coding: utf-8 -*-
"""Preparación de un mapa para el ATLAS 3D (2-dic-2026).

  python nucleo/atlas3d/preparar.py alturas <mapa.jpg> <salida.png> [--montes 1.0] [--agua 0.4] [--detalle 0.35]
      Mapa de alturas SACADO DEL ARTE del propio mapa (como «Azeroth Mapped Out»: el relieve sube desde el dibujo):
      las montañas del mapa de WoW están pintadas con trazos café de mucho contraste → altas; los prados lisos → bajos;
      el agua (azul) → hundida. Se suaviza para que el terreno no tenga dientes y se le suma un poco del detalle del trazo.
  python nucleo/atlas3d/preparar.py zona <mapa.jpg> u,v [--umbral 0.42] [--eps 1.2]
      Contorno REAL de una zona del mapa del continente (las fronteras son líneas oscuras): relleno desde el punto u,v hasta
      la frontera → polígono [[u, v], ...] listo para una «losa» (como las zonas recortadas de «Azeroth Mapped Out»).
  python nucleo/atlas3d/preparar.py foco <mapa.jpg> <salida.png> u,v u,v u,v ...
      Máscara blanca del polígono (para que todo lo de fuera se ponga gris/oscuro en el shader).
"""
import sys

import cv2
import numpy as np


def alturas(ruta, salida, montes=1.0, agua=.4, detalle=.35, lado=1024):
    im = cv2.imread(ruta)
    h0, w0 = im.shape[:2]
    esc = lado / w0
    im = cv2.resize(im, (lado, int(h0 * esc)), interpolation=cv2.INTER_AREA)
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32)
    L = lab[..., 0] / 255
    # energía del trazo: los cerros están dibujados con rayas oscuras/claras muy juntas
    g = cv2.GaussianBlur(L, (0, 0), 1.2)
    lap = np.abs(cv2.Laplacian(g, cv2.CV_32F, ksize=3))
    energia = cv2.GaussianBlur(lap, (0, 0), 9)
    energia = energia / (np.percentile(energia, 99) + 1e-6)
    # color de montaña: café/ocre poco saturado o gris roca (no verde de pradera ni azul de agua)
    H, S, V = hsv[..., 0], hsv[..., 1] / 255, hsv[..., 2] / 255
    cafe = ((H > 3) & (H < 30) & (S > .28) & (V > .18) & (V < .92)).astype(np.float32)
    claro = ((S < .3) & (V > .55)).astype(np.float32)          # caminos, letras y agua pálida: planos
    verde = ((H > 30) & (H < 85) & (S > .25)).astype(np.float32)
    azul = (((H > 85) & (H < 135) & (S > .12)) | ((S < .25) & (V > .5) & (V < .9))).astype(np.float32)
    azul = cv2.morphologyEx(azul, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))   # solo manchas grandes (lagos), no líneas
    color = cv2.GaussianBlur(np.clip(cafe - verde * .6 - claro, 0, 1), (0, 0), 6)
    color = np.clip(color * 1.6, 0, 1)
    a = np.clip(energia, 0, 1.5) * (.08 + .92 * color)
    a = cv2.GaussianBlur(a, (0, 0), 5)
    a = a / (np.percentile(a, 99.5) + 1e-6)
    a = np.clip(a, 0, 1) ** 1.35 * montes
    # cumbres: el propio trazo marca crestas → un poco de detalle encima de las montañas
    cresta = cv2.GaussianBlur(1 - L, (0, 0), 1.5) - cv2.GaussianBlur(1 - L, (0, 0), 6)
    a += np.clip(cresta, -.2, .2) * detalle * np.clip(a * 2, 0, 1)
    a -= cv2.GaussianBlur(azul, (0, 0), 4) * agua * .35
    a = cv2.GaussianBlur(a, (0, 0), 1.4)
    a = (a - a.min()) / (a.max() - a.min() + 1e-6)
    cv2.imwrite(salida, (a * 255).astype(np.uint8))
    print(salida, a.shape)


def zona(ruta, semilla, umbral=.42, eps=1.2, cierre=3):
    im = cv2.imread(ruta)
    h, w = im.shape[:2]
    L = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) / 255
    local = cv2.GaussianBlur(L, (0, 0), 6)
    borde = ((L < local - .07) | (L < umbral)).astype(np.uint8)            # línea más oscura que su entorno
    borde = cv2.morphologyEx(borde, cv2.MORPH_CLOSE, np.ones((cierre, cierre), np.uint8))
    m = np.zeros((h + 2, w + 2), np.uint8)
    libre = (1 - borde).astype(np.uint8) * 255
    u, v = semilla
    cv2.floodFill(libre, m, (int(u * w), int(v * h)), 128)
    zona_m = (libre == 128).astype(np.uint8)
    zona_m = cv2.dilate(zona_m, np.ones((3, 3), np.uint8), iterations=2)   # llega hasta la mitad de la línea de frontera
    zona_m = cv2.morphologyEx(zona_m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    cs, _ = cv2.findContours(zona_m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea)
    c = cv2.approxPolyDP(c, eps, True)[:, 0, :]
    pol = [[round(float(x) / w, 4), round(float(y) / h, 4)] for x, y in c]
    return pol, cv2.contourArea(c) / (w * h)


def foco(ruta, salida, puntos, borde=6):
    im = cv2.imread(ruta)
    h, w = im.shape[:2]
    m = np.zeros((h, w), np.uint8)
    pts = np.array([[float(u) * w, float(v) * h] for u, v in (p.split(",") for p in puntos)], np.int32)
    cv2.fillPoly(m, [pts], 255)
    m = cv2.GaussianBlur(m, (0, 0), borde)
    cv2.imwrite(salida, m)
    print(salida)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "alturas":
        kw = {}
        for k in ("montes", "agua", "detalle"):
            if "--" + k in a:
                i = a.index("--" + k); kw[k] = float(a[i + 1]); del a[i:i + 2]
        alturas(a[1], a[2], **kw)
    elif a[0] == "zona":
        kw = {}
        for k in ("umbral", "eps"):
            if "--" + k in a:
                i = a.index("--" + k); kw[k] = float(a[i + 1]); del a[i:i + 2]
        pol, area = zona(a[1], [float(x) for x in a[2].split(",")], **kw)
        print(f"# {len(pol)} vértices, {area * 100:.2f} % del mapa")
        print(pol)
    elif a[0] == "foco":
        foco(a[1], a[2], a[3:])
