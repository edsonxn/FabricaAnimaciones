# -*- coding: utf-8 -*-
"""Contorno REAL de cada comarca (hold) de Skyrim sacado de las líneas de frontera ROJAS punteadas del mapa de papel
original (../mapas/skyrim.jpg, 2048x1536): máscara de rojo-pardo → cierre para unir los trazos → relleno desde la semilla
(la capital de la comarca, de coords.json) → contorno suavizado. Nada a ojo, nada de elipses (U7/U8, §3.2 paso 3).
    python atlas/comarcas.py [comarca …]   → atlas/comarcas.json {comarca: [[u, v], …]} + atlas/rev/comarcas_640.jpg
"""
import json
import os
import sys

import cv2
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
DIL = 9
MURO = {"hjaalmarch": ["haafingar", "reach", "whiterun", "pale"], "winterhold": ["eastmarch", "pale"]}
ESCUDOS = ("dawnstar", "winterhold", "windhelm", "morthal", "solitude")
C = json.load(open(os.path.join(AQUI, "coords.json"), encoding="utf-8"))

# comarca: semilla (u, v) — un punto DENTRO de la comarca, lejos de rótulos y montes
SEMILLAS = {
    "falkreath": (.40, .74), "reach": (.20, .50), "haafingar": (.30, .25), "hjaalmarch": (.37, .38), "pale": (.62, .40),
    "winterhold": (.64, .27), "eastmarch": (.78, .52), "rift": (.84, .74), "whiterun": (.50, .55),
}


def mascara_rojo(img, DIL=9):
    """trazos de frontera: rojo saturado (HSV h ≤ 13, s ≥ 115) que el papel sepia (h 14-20) no tiene; se dilatan
    para unir los guiones."""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h, s, v = [hsv[..., i].astype(int) for i in range(3)]
    m = (((h <= 13) | (h >= 170)) & (s >= 115) & (v >= 70) & (v <= 215)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (DIL, DIL)))
    H, W = m.shape
    for k in ESCUDOS:          # los escudos de las capitales tapan la línea de frontera que pasa por debajo: se puentean
        u, v = C[k][:2]
        cv2.circle(m, (int(u * W), int(v * H)), int(.017 * W), 255, -1)
    return m


def contorno(img, barrera, uv, DIL_=9):
    H, W = barrera.shape
    sx, sy = int(uv[0] * W), int(uv[1] * H)
    ff = np.zeros((H + 2, W + 2), np.uint8)
    ff[1:-1, 1:-1] = (barrera > 0).astype(np.uint8)
    lleno = ff.copy()
    cv2.floodFill(np.zeros((H, W), np.uint8), lleno, (sx, sy), 255, flags=4 | (2 << 8) | cv2.FLOODFILL_MASK_ONLY)
    reg = ((lleno[1:-1, 1:-1] == 2)).astype(np.uint8) * 255
    reg = cv2.dilate(reg, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (DIL_ + 3, DIL_ + 3)))   # vuelve al eje de la línea
    reg = cv2.morphologyEx(reg, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    cs, _ = cv2.findContours(reg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not cs:
        return None, 0
    c = max(cs, key=cv2.contourArea)
    a = cv2.contourArea(c) / (W * H)
    c = cv2.approxPolyDP(c, 2.5, True)[:, 0, :]
    return [[round(x / W, 4), round(y / H, 4)] for x, y in c], a


def main():
    img = cv2.imread(os.path.join(V, "mapas", "skyrim.jpg"))
    H, W = img.shape[:2]
    pedidas = sys.argv[1:] or list(SEMILLAS)
    out = {}
    ruta = os.path.join(AQUI, "comarcas.json")
    if os.path.exists(ruta):
        out = json.load(open(ruta, encoding="utf-8"))
    vis = img.copy()
    for k in pedidas:
        for dil in (9, 13, 17, 23, 29, 37):            # el guion de la frontera deja huecos: se cierra lo justo
            barrera = mascara_rojo(img, dil)
            for x in MURO.get(k, []):            # la frontera YA medida de la vecina cierra el hueco por donde se colaba
                cv2.polylines(barrera, [(np.array(out[x]) * [W, H]).astype(np.int32)], True, 255, 7)
            barrera[:3, :] = barrera[-3:, :] = 255
            barrera[:, :3] = barrera[:, -3:] = 255
            pol, area = contorno(img, barrera, SEMILLAS[k], dil)
            if pol is not None and .015 < area < .2:
                break
        if pol is None:
            print(f"  {k}: sin contorno")
            continue
        print(f"  {k:11} {len(pol):4} vértices · área {area:.3f} del mapa")
        out[k] = pol
        pts = (np.array(pol) * [W, H]).astype(np.int32)
        cv2.polylines(vis, [pts], True, (0, 200, 0), 4)
        cv2.circle(vis, (int(SEMILLAS[k][0] * W), int(SEMILLAS[k][1] * H)), 8, (255, 0, 0), -1)
    vis = img.copy()
    for k, pol in out.items():
        pts = (np.array(pol) * [W, H]).astype(np.int32)
        cv2.polylines(vis, [pts], True, (0, 200, 0), 4)
        cv2.putText(vis, k, tuple(pts.mean(0).astype(int)), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (200, 0, 0), 4)
    json.dump(out, open(ruta, "w", encoding="utf-8"))
    cv2.imwrite(os.path.join(AQUI, "rev", "comarcas_640.jpg"), cv2.resize(vis, (640, 480), interpolation=cv2.INTER_AREA))
    cv2.imwrite(os.path.join(AQUI, "rev", "barrera_640.jpg"), cv2.resize(barrera, (640, 480), interpolation=cv2.INTER_AREA))


if __name__ == "__main__":
    main()
