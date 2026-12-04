# -*- coding: utf-8 -*-
"""PAPEL de la demo «Páramos de Poniente» (3-dic-2026): el mapa M de los REINOS DEL ESTE tal cual (U15: pergamino plano
del juego con TODAS sus letras, «Reinos del Este», «Mare Magnum») en las u,v de cada rect del lienzo de Wowhead, más el
contorno real de cada zona y la textura de las LOSAS = el mapa M de cada zona pegado en su contorno (U14).
Copiado y recortado de videos/wow_bandas_9dic/atlas/papel/papel.py + losas.py (allí: Kalimdor + Reinos del Este).
- Ajuste pintura ↔ lienzo: el de wow_bandas_9dic (`_ajuste.json`, score .71: lienzo X = ax·px + bx).
- NO se borra ningún rótulo: aquí no se junta con Kalimdor, así que el «Mare Magnum» del oeste se queda (en wow_bandas se
  quitaba porque estaba repetido con el de Kalimdor).

  python videos/_demo_atlas_poniente/atlas/papel/papel.py [--hojas]
  → papel/<rect>_base.jpg, <rect>_base_orla.jpg, <rect>_losas.jpg, zonas.json (contornos en el lienzo) [+ _rev_*.jpg]
"""
import json
import os
import sys

import cv2
import numpy as np

AQ = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(os.path.dirname(AQ))
MAP = os.path.join(V, "mapas")
AJ = json.load(open(os.path.join(AQ, "_ajuste.json")))["reinos_este"]
ZL = json.load(open(os.path.join(MAP, "_zonas_lienzo.json"), encoding="utf-8"))
ORIG, K4 = "reinos_este_original.jpg", "reinos_este_4k.jpg"
# rects del lienzo (16:9) → ancho de la textura
RECTS = {
    "reinos": ([[22200, 10600], [54200, 28600]], 7168, .15),     # el continente con «REINOS DEL ESTE» y el Mare Magnum
    "region": ([[33200, 22100], [39600, 25700]], 4096, .35),    # Poniente + Elwynn + Ventormenta + Ocaso + el mar
    "zona": ([[34000, 23200], [38320, 25630]], 4096, .35),      # Poniente de cerca (losa a ~1,2 px por unidad del lienzo)
}
# semillas de zona (lienzo) para el relleno hasta las fronteras de la pintura
SEMILLAS = {"poniente": [36389, 24419],      # Colina del Centinela (pin de Wowhead)
            "elwynn": [37315, 23437],        # Villadorada
            "ocaso": [37870, 24700]}         # Bosque del Ocaso (centro de la zona)
MM = {z: (f"{z}_4k.jpg", ZL["zonas"][z]["rect"]) for z in ("poniente", "elwynn", "ocaso")}
MARCO, ESQ, FUNDE = .022, .095, .02


def pintura():
    im = cv2.imread(os.path.join(AQ, K4))
    h0, w0 = cv2.imread(os.path.join(AQ, ORIG)).shape[:2]
    return im, im.shape[1] / w0, im.shape[0] / h0, (w0, h0)


def _refleja(p, lo, hi):
    L = hi - lo
    t = np.mod(p - lo, 2 * L)
    return lo + np.where(t < L, t, 2 * L - t)


def malla(rect, ancho, orla):
    (X0, Y0), (X1, Y1) = rect
    W_, H_ = X1 - X0, Y1 - Y0
    X0, X1, Y0, Y1 = X0 - orla * W_, X1 + orla * W_, Y0 - orla * H_, Y1 + orla * H_
    ancho = round(ancho * (1 + 2 * orla))
    H = round(ancho * (Y1 - Y0) / (X1 - X0))
    xs = X0 + (np.arange(ancho) + .5) / ancho * (X1 - X0)
    ys = Y0 + (np.arange(H) + .5) / H * (Y1 - Y0)
    return np.meshgrid(xs.astype(np.float32), ys.astype(np.float32))


def papel(nombre, pin):
    rect, ancho, orla = RECTS[nombre]
    im, fx, fy, (w0, h0) = pin
    for o in (0.0, orla):
        XX, YY = malla(rect, ancho, o)
        px = (XX - AJ["bx"]) / AJ["ax"]; py = (YY - AJ["by"]) / AJ["ay"]
        px = _refleja(px, .04 * w0, .96 * w0); py = _refleja(py, .05 * h0, .95 * h0)     # fuera del marco: espejo
        out = cv2.remap(im, (px * fx).astype(np.float32), (py * fy).astype(np.float32), cv2.INTER_CUBIC,
                        borderMode=cv2.BORDER_REFLECT)
        f = f"{nombre}_base_orla.jpg" if o else f"{nombre}_base.jpg"
        cv2.imwrite(os.path.join(AQ, f), out, [cv2.IMWRITE_JPEG_QUALITY, 93])
        print(f, out.shape[1], "x", out.shape[0])


def zonas():
    im = cv2.imread(os.path.join(AQ, ORIG))
    h, w = im.shape[:2]
    L = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) / 255
    borde = ((L < cv2.GaussianBlur(L, (0, 0), 4) - .05) | (L < .25)).astype(np.uint8)
    borde = cv2.dilate(borde, np.ones((3, 3), np.uint8), iterations=1)
    borde[(372 + 446) // 2 - 1:(372 + 446) // 2 + 1, 376:590] = 1          # las letras del continente cierran por su eje
    out = {}
    for z, (X, Y) in SEMILLAS.items():
        sx, sy = (X - AJ["bx"]) / AJ["ax"], (Y - AJ["by"]) / AJ["ay"]
        libre = (1 - borde).astype(np.uint8) * 255
        ys, xs = np.nonzero(libre[int(sy) - 12:int(sy) + 13, int(sx) - 12:int(sx) + 13])
        j = np.argmin((xs - 12) ** 2 + (ys - 12) ** 2)
        p = (int(int(sx) - 12 + xs[j]), int(int(sy) - 12 + ys[j]))
        m = np.zeros((h + 2, w + 2), np.uint8)
        cv2.floodFill(libre, m, p, 128)
        zm = cv2.dilate((libre == 128).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=2)
        zm = cv2.morphologyEx(zm, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        K = 4
        zg = cv2.GaussianBlur(cv2.resize(zm.astype(np.float32), (w * K, h * K), interpolation=cv2.INTER_LINEAR), (0, 0), 1.6 * K)
        cs, _ = cv2.findContours((zg > .5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        c = max(cs, key=cv2.contourArea)
        area = cv2.contourArea(c) / (w * h * K * K)
        c = cv2.approxPolyDP(c, .9 * K, True)[:, 0, :].astype(np.float32) / K
        out[z] = dict(area=round(area, 5), lienzo=[[round(float(AJ["ax"] * x + AJ["bx"]), 1),
                                                    round(float(AJ["ay"] * y + AJ["by"]), 1)] for x, y in c])
        print(f"zona {z}: {len(c)} puntos, {area * 100:.2f} % de la pintura")
    json.dump(out, open(os.path.join(AQ, "zonas.json"), "w", encoding="utf-8"), indent=0)
    return out


def validez(h, w):
    m = np.zeros((h, w), np.uint8)
    b = int(round(MARCO * w))
    m[b:h - b, b:w - b] = 1
    r = int(round(ESQ * w))
    for cx, cy in ((0, 0), (w, 0), (0, h), (w, h)):
        cv2.circle(m, (cx, cy), r, 0, -1)
    return cv2.distanceTransform(m, cv2.DIST_L2, 5)


def losas(nombre, zs):
    """<rect>_losas.jpg = <rect>_base.jpg con el mapa M de cada zona dentro de su contorno (+3 px, fundido 3 px)."""
    rect, _, _ = RECTS[nombre]
    base = cv2.imread(os.path.join(AQ, f"{nombre}_base.jpg")).astype(np.float32)
    H, W = base.shape[:2]
    (X0, Y0), (X1, Y1) = rect
    for z, (f, zr) in MM.items():
        src = cv2.imread(os.path.join(MAP, f) if os.path.exists(os.path.join(MAP, f)) else os.path.join(MAP, f.replace("_4k", "")))
        hs, ws = src.shape[:2]
        (x0, y0), (x1, y1) = zr
        A = np.float32([[(x1 - x0) / (X1 - X0) * W / ws, 0, (x0 - X0) / (X1 - X0) * W],
                        [0, (y1 - y0) / (Y1 - Y0) * H / hs, (y0 - Y0) / (Y1 - Y0) * H]])
        img = cv2.warpAffine(src, A, (W, H), flags=cv2.INTER_AREA if A[0, 0] < 1 else cv2.INTER_CUBIC,
                             borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        d = cv2.warpAffine(validez(hs, ws).astype(np.float32), A, (W, H), flags=cv2.INTER_LINEAR,
                           borderMode=cv2.BORDER_CONSTANT, borderValue=-1)
        val = np.clip(d / (FUNDE * ws), 0, 1)
        pol = np.array([[(x - X0) / (X1 - X0) * W, (y - Y0) / (Y1 - Y0) * H] for x, y in zs[z]["lienzo"]], np.float32)
        mk = np.zeros((H, W), np.uint8)
        cv2.fillPoly(mk, [np.round(pol).astype(np.int32)], 255)
        mk = cv2.dilate(mk, np.ones((7, 7), np.uint8))
        mk = cv2.GaussianBlur(mk.astype(np.float32) / 255, (0, 0), 3)
        a = (mk * val)[..., None]
        base = base * (1 - a) + img * a
    cv2.imwrite(os.path.join(AQ, f"{nombre}_losas.jpg"), base.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])
    print(f"{nombre}_losas.jpg")


def hojas(zs):
    for nombre in RECTS:
        for suf in ("base", "losas"):
            im = cv2.imread(os.path.join(AQ, f"{nombre}_{suf}.jpg"))
            (X0, Y0), (X1, Y1) = RECTS[nombre][0]
            H, W = im.shape[:2]
            for z in zs:
                pol = np.array([[(x - X0) / (X1 - X0) * W, (y - Y0) / (Y1 - Y0) * H] for x, y in zs[z]["lienzo"]], np.int32)
                cv2.polylines(im, [pol], True, (0, 0, 255), max(2, W // 900))
            cv2.imwrite(os.path.join(AQ, f"_rev_{nombre}_{suf}.jpg"), cv2.resize(im, (640, round(640 * H / W)), interpolation=cv2.INTER_AREA))


if __name__ == "__main__":
    pin = pintura()
    for n in RECTS:
        papel(n, pin)
    zs = zonas()
    for n in RECTS:
        losas(n, zs)
    if "--hojas" in sys.argv:
        hojas(zs)
