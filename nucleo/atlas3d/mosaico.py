# -*- coding: utf-8 -*-
"""Mosaico de MAPAS DE ZONA del juego en su posición real (2-dic-2026, kit ATLAS 3D).

Como «Azeroth Mapped Out»: el «mapa grande» no es la pintura vieja del continente sino los mapas de zona del juego pegados
donde van, así que al acercarse a una zona se ve SU mapa (el mismo que luego sube en relieve) y la transición es continua.

Posición = UiMapAssignment (Region en coordenadas del mundo; X al norte, Y al oeste) de cada mapa de zona: wago.tools/db2.
Quién manda en cada píxel: en los mapas de zona de Classic, la zona propia va a color y con dibujo, y lo de fuera es pergamino
liso → «zonidad» = distancia de color al pergamino + detalle local. Donde ninguna zona manda (mar), la pintura del continente.

  python nucleo/atlas3d/mosaico.py <config.json>
config: {"uimap": "uimap.json" (continente + zonas: [minX, minY, maxX, maxY]), "zonas": {"nombre": "ruta.jpg", ...},
         "continente": "pintura.jpg", "mundo": [Y_oeste, Y_este, X_norte, X_sur], "ancho": 8192, "salida": "mosaico.jpg"}
Escribe la salida y <salida>.json con el rectángulo uv de cada zona dentro del mosaico y la función mundo→uv.
"""
import json
import os
import sys

import cv2
import numpy as np


def mascara_zona(img):
    """Máscara 0/1 de la zona PROPIA en su mapa de Classic (a color) frente al pergamino sepia de alrededor: GrabCut con
    el borde como fondo seguro y el centro como zona segura; se queda la mancha más grande, sin huecos."""
    h, w = img.shape[:2]
    sw, sh = 512, int(round(512 * h / w))
    sm = cv2.resize(img, (sw, sh), interpolation=cv2.INTER_AREA)
    m = np.full((sh, sw), cv2.GC_PR_FGD, np.uint8)
    b = int(sh * .075); m[:b] = 0; m[-b:] = 0; m[:, :b] = 0; m[:, -b:] = 0
    cv2.ellipse(m, (sw // 2, sh // 2), (int(sw * .12), int(sh * .12)), 0, 0, 360, cv2.GC_FGD, -1)
    cv2.grabCut(sm, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    z = ((m == 1) | (m == 3)).astype(np.uint8)
    z = cv2.morphologyEx(z, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(z)
    if n > 1: z = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    cs, _ = cv2.findContours(z, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    z = np.zeros_like(z); cv2.drawContours(z, cs, -1, 1, -1)
    return cv2.resize(z.astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR)


def zonidad(img, ruta=None):
    """(puntaje, marco, máscara): puntaje = máscara GrabCut suavizada + preferencia suave por el centro del mapa."""
    cache = ruta and ruta.rsplit(".", 1)[0] + "_mascara.png"
    if cache and os.path.exists(cache) and os.path.getmtime(cache) > os.path.getmtime(ruta):
        mk = cv2.imread(cache, 0).astype(np.float32) / 255
    else:
        mk = mascara_zona(img)
        if cache: cv2.imwrite(cache, (mk * 255).astype(np.uint8))
    h, w = img.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    dx, dy = (xx / w - .5) / .5, (yy / h - .5) / .5
    prior = np.exp(-((dx / .8) ** 4 + (dy / .8) ** 4))
    marco = np.clip(np.minimum.reduce([xx / (w * .045), (w - 1 - xx) / (w * .045), yy / (h * .05), (h - 1 - yy) / (h * .05)]) - .6, 0, 1)
    s = cv2.GaussianBlur(mk, (0, 0), w / 180) + .3 * prior
    return s.astype(np.float32), marco.astype(np.float32), mk


def mosaico(cfg, base):
    U = json.load(open(os.path.join(base, cfg["uimap"])))
    yw, ye, xn, xs = cfg["mundo"]
    W = cfg.get("ancho", 8192); H = int(round(W * (xn - xs) / (yw - ye)))
    nombres = list(cfg["zonas"])
    # 1) pesos a resolución baja (memoria: el mosaico final es de 8K y la PC puede estar renderizando otra cosa)
    w_, h_ = 1600, int(round(1600 * H / W))

    def malla(ww, hh):
        gy, gx = np.mgrid[0:hh, 0:ww].astype(np.float32)
        return yw - (gx + .5) / ww * (yw - ye), xn - (gy + .5) / hh * (xn - xs)

    def mapeo(n, img, Y, X):
        x0, y0, x1, y1 = U["zonas"][n]
        hz, wz = img.shape[:2]
        return ((y1 - Y) / (y1 - y0) * wz).astype(np.float32), ((x1 - X) / (x1 - x0) * hz).astype(np.float32)

    Yb, Xb = malla(w_, h_)
    punt, masc, marc, rect, imgs = [], [], [], {}, {}
    for n in nombres:
        ruta = os.path.join(base, cfg["zonas"][n]); img = cv2.imread(ruta); imgs[n] = ruta
        z, marco, mk = zonidad(img, ruta)
        mx, my = mapeo(n, img, Yb, Xb)
        rm = lambda a: cv2.remap(a, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        zz, mm = rm(z), rm(marco)
        punt.append(np.where(mm > .02, zz + 2 * np.log(np.maximum(mm, 1e-3)), -9).astype(np.float32))
        masc.append(rm(mk)); marc.append(mm)
        x0, y0, x1, y1 = U["zonas"][n]
        rect[n] = [(yw - y1) / (yw - ye), (xn - x1) / (xn - xs), (yw - y0) / (yw - ye), (xn - x0) / (xn - xs)]
    punt = np.stack(punt); duenio = punt.argmax(0); pmax = punt.max(0)
    pesos = np.exp(30.0 * (punt - pmax)) * (punt > -8)
    pesos /= np.maximum(pesos.sum(0), 1e-6)
    cobertura = cv2.GaussianBlur(np.stack(marc).max(0), (0, 0), w_ / 500) ** 1.5
    # 2) color a resolución completa, zona por zona, por franjas (poca memoria)
    out = np.zeros((H, W, 3), np.uint8)
    franja = 1024
    fondo_perg = None
    for r0 in range(0, H, franja):
        r1 = min(H, r0 + franja)
        gy, gx = np.mgrid[r0:r1, 0:W].astype(np.float32)
        Y = yw - (gx + .5) / W * (yw - ye); X = xn - (gy + .5) / H * (xn - xs)
        acc = np.zeros((r1 - r0, W, 3), np.float32)
        # coordenadas de esta franja dentro de la malla de pesos
        bx = (gx + .5) / W * w_ - .5; by = (gy + .5) / H * h_ - .5
        for i, n in enumerate(nombres):
            pw = cv2.remap(pesos[i], bx, by, cv2.INTER_LINEAR)
            if pw.max() < 1e-4: continue
            img = cv2.imread(imgs[n])
            mx, my = mapeo(n, img, Y, X)
            col = cv2.remap(img, mx, my, cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_CONSTANT)
            acc += col.astype(np.float32) * pw[..., None]
        k = cv2.remap(cobertura, bx, by, cv2.INTER_LINEAR)[..., None]
        if fondo_perg is None:   # tono del pergamino: mediana de lo que no es zona en la malla baja
            lo = cv2.resize(np.zeros((1, 1, 3), np.uint8), (1, 1))
            sel = (pmax > -8) & (np.stack(masc).max(0) < .05)
            muestras = []
            for i, n in enumerate(nombres):
                img = cv2.imread(imgs[n]); mx, my = mapeo(n, img, Yb, Xb)
                c = cv2.remap(img, mx, my, cv2.INTER_LINEAR)
                muestras.append(c[sel & (duenio == i)])
            fondo_perg = np.median(np.concatenate(muestras), 0).astype(np.float32)
        rng = np.random.default_rng(3)
        ruido = sum(cv2.resize(rng.normal(0, 1, (int(H / q) + 2, int(W / q) + 2)).astype(np.float32), (W, H),
                               interpolation=cv2.INTER_CUBIC)[r0:r1] * a_ for q, a_ in ((400, 6), (90, 4), (14, 3), (3, 2.5)))
        fondo = fondo_perg[None, None, :] + ruido[..., None] * np.array([.8, 1, 1.15], np.float32)
        out[r0:r1] = np.clip(acc * k + fondo * (1 - k), 0, 255).astype(np.uint8)
        print("franja", r0, "/", H, flush=True)
    # polígono de cada zona = su máscara GrabCut donde además ella manda → losas que calzan con el dibujo
    poligonos = {}
    for i, n in enumerate(nombres):
        m = ((masc[i] > .5) & (duenio == i)).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        if not cs: continue
        c = max(cs, key=cv2.contourArea)
        c = cv2.approxPolyDP(c, w_ / 1400, True)[:, 0, :]
        poligonos[n] = [[round(float(x) / w_, 5), round(float(y) / h_, 5)] for x, y in c]
    sal = os.path.join(base, cfg["salida"])
    cv2.imwrite(sal, out, [cv2.IMWRITE_JPEG_QUALITY, 94])
    json.dump(dict(mundo=cfg["mundo"], ancho=W, alto=H, rect_uv=rect, poligonos=poligonos), open(sal.rsplit(".", 1)[0] + ".json", "w"), indent=1)
    print("mosaico", W, "x", H, "->", sal)


def mundo_a_uv(meta, x, y):
    yw, ye, xn, xs = meta["mundo"]
    return (yw - y) / (yw - ye), (xn - x) / (xn - xs)


if __name__ == "__main__":
    ruta = sys.argv[1]
    mosaico(json.load(open(ruta, encoding="utf-8")), os.path.dirname(os.path.abspath(ruta)))
