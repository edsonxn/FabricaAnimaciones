# -*- coding: utf-8 -*-
"""Preparación de un mapa para el ATLAS 3D (2-dic-2026).

  python nucleo/atlas3d/preparar.py alturas <mapa.jpg> <salida.png> [--montes 1.0] [--agua 0.4] [--detalle 0.35]
      Mapa de alturas SACADO DEL ARTE del propio mapa (como «Azeroth Mapped Out»: el relieve sube desde el dibujo):
      las montañas del mapa de WoW están pintadas con trazos café de mucho contraste → altas; los prados lisos → bajos;
      el agua (azul) → hundida. Se suaviza para que el terreno no tenga dientes y se le suma un poco del detalle del trazo.
  python nucleo/atlas3d/preparar.py zona <mapa.jpg> u,v [--umbral 0.42] [--eps 1.2]
      Contorno REAL de una zona del mapa del continente (las fronteras son líneas oscuras): relleno desde el punto u,v hasta
      la frontera → polígono [[u, v], ...] listo para una «losa» (como las zonas recortadas de «Azeroth Mapped Out»).
  python nucleo/atlas3d/preparar.py diorama <mapa.jpg> u0,v0,u1,v1 <base> [--lado 1024] [--montes 1] [--agua .6]
      DIORAMA de una zona (capa «diorama»): <base>_alt.png (alturas del dibujo) + <base>_pin.png (pintura del terreno
      sin letras ni íconos) + <base>_agua.png + <base>_mont.png + <base>_rec.jpg (el recorte).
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


def diorama(ruta, caja, base, lado=1024, montes=1.0, agua=.6, detalle=.35):
    """DIORAMA de una zona (como Riverglades en «Azeroth Mapped Out»): recorta `caja` (u0,v0,u1,v1) del mapa y deja
    <base>_alt.png (alturas sacadas del dibujo) y <base>_pin.png (la PINTURA del terreno: los colores del mapa sin
    letras, íconos ni trazos) + <base>_agua.png (máscara del agua). La capa «diorama» de atlas.js funde la textura
    original con esta pintura conforme sube el relieve, y al alejarse vuelve al mapa original."""
    im = cv2.imread(ruta)
    h, w = im.shape[:2]
    u0, v0, u1, v1 = caja
    rec = im[int(v0 * h):int(v1 * h), int(u0 * w):int(u1 * w)]
    esc = lado / rec.shape[1]
    rec = cv2.resize(rec, (lado, max(2, int(rec.shape[0] * esc))), interpolation=cv2.INTER_AREA if esc < 1 else cv2.INTER_CUBIC)
    cv2.imwrite(base + "_rec.jpg", rec, [cv2.IMWRITE_JPEG_QUALITY, 95])
    hh, ww = rec.shape[:2]
    f = lado / 1024
    hsv = cv2.cvtColor(rec, cv2.COLOR_BGR2HSV).astype(np.float32)
    H, S, V = hsv[..., 0], hsv[..., 1] / 255, hsv[..., 2] / 255
    L = cv2.cvtColor(rec, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) / 255
    # agua: azul de verdad (lagos y ríos; los ríos son líneas finas: apertura chica para no perderlos)
    ag = ((H > 85) & (H < 135) & (S > .10) & (V > .25)).astype(np.uint8)
    ag = cv2.morphologyEx(ag, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(ag, 8)
    for i in range(1, n):                                       # motas sueltas (íconos azules, letras) fuera
        if st[i, cv2.CC_STAT_AREA] < 40 * f * f:
            ag[lab == i] = 0
    # MONTAÑA = papel café con los trazos de cerro dibujados (mucha energía de trazo); VALLE = lo demás (prado, camino,
    # nieve, agua). El relieve sube con la DISTANCIA al valle (paredes que salen del valle, como Riverglades) y cada
    # trazo de cerro del dibujo pone su pico encima.
    g = cv2.GaussianBlur(L, (0, 0), 1.0)
    energia = cv2.GaussianBlur(np.abs(cv2.Laplacian(g, cv2.CV_32F, ksize=3)), (0, 0), 4 * f)
    energia /= np.percentile(energia, 95) + 1e-6
    cafe = ((H > 4) & (H < 28) & (S > .30)).astype(np.float32)
    verde = ((H >= 28) & (H < 85) & (S > .22)).astype(np.float32)
    claro = ((S < .22) & (V > .5)).astype(np.float32)
    m = cv2.GaussianBlur(cafe * np.clip(energia, 0, 1.5) - verde * 1.2 - claro * .8 - ag * 2, (0, 0), 5 * f)
    mont = (m > montes * .32).astype(np.uint8)
    mont = cv2.morphologyEx(mont, cv2.MORPH_OPEN, np.ones((int(7 * f) | 1,) * 2, np.uint8))
    mont = cv2.morphologyEx(mont, cv2.MORPH_CLOSE, np.ones((int(9 * f) | 1,) * 2, np.uint8))
    d = cv2.distanceTransform(mont, cv2.DIST_L2, 5)
    alt = 1 - np.exp(-d / (22 * f))
    oscuro = 1 - L
    cresta = np.clip(cv2.GaussianBlur(oscuro, (0, 0), 1.6 * f) - cv2.GaussianBlur(oscuro, (0, 0), 6 * f), 0, .3) / .3
    alt += cv2.GaussianBlur(cresta, (0, 0), 1.2 * f) * detalle * np.clip(d / (6 * f), 0, 1)
    rr = np.random.default_rng(3)
    for esc_r, peso in ((90, .18), (35, .1)):                    # ondulación suave del valle y de las cumbres
        ruido = cv2.resize(rr.random((max(2, hh // esc_r), max(2, ww // esc_r))).astype(np.float32), (ww, hh), interpolation=cv2.INTER_CUBIC)
        alt += (ruido - .5) * peso * (.35 + mont)
    alt -= cv2.GaussianBlur(ag.astype(np.float32), (0, 0), 2 * f) * agua * .25
    alt = cv2.GaussianBlur(alt, (0, 0), 1.2 * f)
    alt = np.clip((alt - np.percentile(alt, 1)) / (np.percentile(alt, 99.7) - np.percentile(alt, 1) + 1e-6), 0, 1)
    cv2.imwrite(base + "_alt.png", (alt * 255).astype(np.uint8))
    cv2.imwrite(base + "_mont.png", mont * 255)
    # PINTURA: el color de cada clase (montaña / valle) promediado SOLO con los suyos (sin mezclar el verde con el café)
    # y sin los dibujos: lo oscuro y fino (letras, íconos, contornos) se rellena antes con lo de alrededor
    gris = cv2.cvtColor(rec, cv2.COLOR_BGR2GRAY)
    k = max(5, int(9 * f)) | 1
    neg = cv2.morphologyEx(gris, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    blanco = cv2.morphologyEx(gris, cv2.MORPH_TOPHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    trazo = ((neg > 28) | ((blanco > 40) & (ag == 0))).astype(np.uint8)
    trazo = cv2.dilate(trazo, np.ones((3, 3), np.uint8)) & (1 - ag)
    limpio = cv2.inpaint(rec, trazo * 255, 5, cv2.INPAINT_TELEA).astype(np.float32)
    sig = 7 * f
    pin = np.zeros_like(limpio)
    for clase in (mont.astype(np.float32), 1 - mont.astype(np.float32) - ag, ag.astype(np.float32)):
        clase = np.clip(clase, 0, 1)
        w_ = cv2.GaussianBlur(clase, (0, 0), sig) + 1e-4
        col = cv2.GaussianBlur(limpio * clase[..., None], (0, 0), sig) / w_[..., None]
        pin += col * cv2.GaussianBlur(clase, (0, 0), 1.0)[..., None]
    pin = np.clip(pin, 0, 255).astype(np.uint8)
    hsv2 = cv2.cvtColor(pin, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv2[..., 1] = np.clip(hsv2[..., 1] * 1.15, 0, 255)         # un poco más de color (en 3D la luz lo apaga)
    pin = cv2.cvtColor(hsv2.astype(np.uint8), cv2.COLOR_HSV2BGR)
    a = cv2.GaussianBlur(cv2.dilate(ag * 255, np.ones((3, 3), np.uint8)), (0, 0), 1.2)
    cv2.imwrite(base + "_pin.png", pin)                           # opaca: con alfa 0 el navegador pierde el color
    cv2.imwrite(base + "_agua.png", a)
    print(base + "_pin.png", pin.shape, f"agua {ag.mean() * 100:.1f} %, montaña {mont.mean() * 100:.1f} %, trazos {trazo.mean() * 100:.1f} %")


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
    elif a[0] == "diorama":
        kw = {}
        for k in ("montes", "agua", "detalle", "lado"):
            if "--" + k in a:
                i = a.index("--" + k); kw[k] = float(a[i + 1]) if k != "lado" else int(a[i + 1]); del a[i:i + 2]
        diorama(a[1], [float(x) for x in a[2].split(",")], a[3], **kw)
    elif a[0] == "foco":
        foco(a[1], a[2], a[3:])
