# -*- coding: utf-8 -*-
"""Mapa del Pip-Boy para la DEMO del Kit Atlas 3D en Radio Yermo (2-dic-2026).

El mapa ORIGINAL del Yermo Capital (la textura del mapa del mundo de Fallout 3, «Fo3 worldmap.png» de Nukapedia) es gris:
el propio Pip-Boy lo muestra teñido de verde fósforo. Aquí:
  yc_pip.jpg          = yc_4k.jpg (×4 Real-ESRGAN del original) con la rampa de fósforo del Pip-Boy (mg_fo.VERDE / FONDO)
  formas.json         = la Cuenca Tidal (polígono trazado sobre el mapa), el Potomac (camino más oscuro del mapa, Dijkstra),
                        la ruta de Liberty Prime (ESQUEMA: el mapa no dibuja el puente), puntos con su fuente
  dio/dc_*.png        = el DIORAMA de la orilla de D.C. (preparar.py diorama supone mapas pintados de WoW — café/verde/azul —
                        y en un mapa gris no encuentra ni agua ni montes: estas son las mismas piezas con el contrato de la
                        capa «diorama»: _alt, _pin, _agua, _rec), como MAQUETA DE TERMINAL: cada manzana de la ciudad sube
                        como bloque, el agua (río + cuenca) queda abajo.
  python videos/_atlas_yermo/mapas/pipboy.py [--ver]
"""
import json
import os
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
N = 1634                                    # lado del original (u, v = px / N)
FONDO = np.array([6, 28, 10], np.float32)   # mg_fo.FONDO (RGB)
VERDE = np.array([40, 255, 70], np.float32)
BRILLO = np.array([200, 255, 205], np.float32)

# Cuenca Tidal: bolsa oscura al norte del Monumento a Jefferson, entre la orilla del Potomac y las manzanas de D.C.
# (trazada a mano sobre yc_4k con rejilla de 10 px del original)
CUENCA = [(1378, 1447), (1404, 1445), (1436, 1446), (1437, 1470), (1452, 1471), (1470, 1472), (1472, 1490), (1470, 1504),
          (1430, 1505), (1392, 1504), (1381, 1497), (1374, 1478), (1374, 1460)]
# isla del monumento (disco claro con la cúpula al centro)
JEFFERSON = (1425, 1546)
# Lugares: marcadores del mapa interactivo de Nukapedia (Map:FO3 World Map; videos/fo_yermo_capital/mapas/_coords.json)
LUGARES = {
    "ciudadela": (.7656, .8631), "jefferson": (1425 / N, 1546 / N), "rivet_city": (.9614, .9219), "megaton": (.5689, .7068),
    "big_town": (.5101, .5101), "canterbury": (.9219, .3732), "arefu": (.3732, .4513), "tenpenny": (.2748, .9219),
    "paradise_falls": (.4127, .295), "refugio101": (.5101, .6673), "lincoln": (.8244, .7849), "washington": (.8631, .7849),
}
# Ruta de Liberty Prime, ESQUEMA (la misión: Ciudadela → puente caído sobre el Potomac → metro irradiado → segundo puente →
# monumento; el mapa del Pip-Boy no dibuja los puentes: se marca «ESQUEMA»)
RUTA_PRIME = [(1251, 1410), (1268, 1424), (1292, 1436), (1335, 1446), (1372, 1452), (1384, 1478), (1392, 1508),
              (1408, 1528), (1425, 1546)]


def rampa(g):
    """gris (0-1) → fósforo del Pip-Boy (RGB float)."""
    L = np.clip((g - .03) / .92, 0, 1) ** 1.05
    c = FONDO[None, None] * (1 - L[..., None]) + VERDE[None, None] * L[..., None]
    k = np.clip((L - .82) / .18, 0, 1)[..., None]
    return c * (1 - k * .6) + BRILLO[None, None] * k * .6


def rio():
    im = cv2.imread(os.path.join(AQUI, "yc_original.png"), 0)
    import heapq
    b = cv2.GaussianBlur(im.astype(np.float32) / 255, (0, 0), 10)
    s = cv2.resize(b, (N // 4, N // 4), interpolation=cv2.INTER_AREA)
    cost = (s + .02) ** 3
    H, W = s.shape
    a, z = (int(15 / 800 * H), int(55 / 800 * W)), (int(790 / 800 * H), int(690 / 800 * W))
    dist = np.full(s.shape, np.inf); prev = {}; dist[a] = 0; q = [(0, a)]
    while q:
        d, (y, x) = heapq.heappop(q)
        if (y, x) == z:
            break
        if d > dist[y, x]:
            continue
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                yy, xx = y + dy, x + dx
                if (dy or dx) and 0 <= yy < H and 0 <= xx < W:
                    nd = d + cost[yy, xx] * (1.414 if dy and dx else 1)
                    if nd < dist[yy, xx]:
                        dist[yy, xx] = nd; prev[(yy, xx)] = (y, x); heapq.heappush(q, (nd, (yy, xx)))
    p = [z]
    while p[-1] != a:
        p.append(prev[p[-1]])
    pts = np.array([[x * 4 + 2, y * 4 + 2] for y, x in p[::-1]], np.float32)
    ap = cv2.approxPolyDP(pts.reshape(-1, 1, 2), 6, False)[:, 0, :]
    return [[round(float(x) / N, 4), round(float(y) / N, 4)] for x, y in ap]


def diorama(caja, base, lado=1024):
    """Maqueta de terminal de la orilla de D.C.: manzanas como bloques, agua abajo, el resto llano y suave."""
    im = cv2.imread(os.path.join(AQUI, "yc_4k.jpg"), 0)
    h, w = im.shape
    u0, v0, u1, v1 = caja
    rec = im[int(v0 * h):int(v1 * h), int(u0 * w):int(u1 * w)]
    rec = cv2.resize(rec, (lado, int(rec.shape[0] * lado / rec.shape[1])), interpolation=cv2.INTER_AREA)
    hh, ww = rec.shape
    cv2.imwrite(base + "_rec.jpg", rec)
    g = rec.astype(np.float32) / 255
    a2px = lambda u, v: (int((u - u0) / (u1 - u0) * ww), int((v - v0) / (v1 - v0) * hh))
    # AGUA = lo oscuro cerca del cauce del Potomac + la Cuenca Tidal
    fj = json.load(open(os.path.join(AQUI, "formas.json"), encoding="utf-8"))
    lin = np.zeros((hh, ww), np.uint8)
    cv2.polylines(lin, [np.array([a2px(u, v) for u, v in fj["rio"]], np.int32)], False, 255, 1)
    dl = cv2.distanceTransform(255 - lin, cv2.DIST_L2, 5)
    escuro = cv2.GaussianBlur(g, (0, 0), 3) < .2
    ag = (escuro & (dl < 80 * lado / 1024)).astype(np.uint8)
    cu = np.zeros((hh, ww), np.uint8)
    cv2.fillPoly(cu, [np.array([a2px(x / N, y / N) for x, y in CUENCA], np.int32)], 1)
    ag = cv2.morphologyEx(ag | cu, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    ag = cv2.morphologyEx(ag, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    # CALLES = líneas claras finas (sombrero de copa) → separan las MANZANAS
    tope = cv2.morphologyEx(rec, cv2.MORPH_TOPHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    claro = ((tope > 34) | (rec > 205)).astype(np.uint8)
    # solo lo LINEAL (calles rectas de la rejilla y los bordes gruesos); las motas claras de la textura no parten manzanas
    calle = (cv2.morphologyEx(claro, cv2.MORPH_OPEN, np.ones((1, 15), np.uint8)) |
             cv2.morphologyEx(claro, cv2.MORPH_OPEN, np.ones((15, 1), np.uint8)))
    calle = cv2.dilate(calle, np.ones((3, 3), np.uint8))
    ciudad = cv2.GaussianBlur(calle.astype(np.float32), (0, 0), 14) > .16          # donde hay rejilla de calles
    ciudad = cv2.morphologyEx(ciudad.astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15), np.uint8)).astype(bool)
    manz = (ciudad & (calle == 0) & (ag == 0)).astype(np.uint8)
    manz = cv2.morphologyEx(manz, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)) & (calle == 0) & (ag == 0)
    manz = cv2.erode(manz.astype(np.uint8), np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(manz, 4)
    rr = np.random.default_rng(7)
    alto_m = np.zeros(n, np.float32)
    for i in range(1, n):
        A = st[i, cv2.CC_STAT_AREA]
        if 30 < A < 9000:
            alto_m[i] = .26 + .34 * rr.random() ** 1.5
    bloques = alto_m[lab]
    base_t = .12 + .1 * cv2.GaussianBlur(g, (0, 0), 6)                               # lo demás: llano suave
    alt = np.where(bloques > 0, bloques, base_t)
    # isla del monumento: disco un poco más alto y la cúpula
    cx, cy = a2px(JEFFERSON[0] / N, JEFFERSON[1] / N)
    yy, xx = np.mgrid[0:hh, 0:ww]
    r = np.hypot(xx - cx, yy - cy) / (ww / ((u1 - u0) * N))                          # en px del original
    alt = np.where(r < 34, np.maximum(alt, .2), alt)
    alt = np.maximum(alt, np.clip(1 - r / 9, 0, 1) ** .5 * .55)
    agf = cv2.GaussianBlur(ag.astype(np.float32), (0, 0), 1.6)
    alt = alt * (1 - agf) + 0.0 * agf
    alt = cv2.GaussianBlur(alt, (0, 0), .8)
    cv2.imwrite(base + "_alt.png", np.clip(alt * 255, 0, 255).astype(np.uint8))
    # PINTURA: el mismo mapa en fósforo, sin los bordes blancos gruesos de las celdas (se rellenan con lo de alrededor)
    borde = (cv2.morphologyEx(rec, cv2.MORPH_TOPHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))) > 70).astype(np.uint8)
    borde = cv2.dilate(borde, np.ones((3, 3), np.uint8))
    limpio = cv2.inpaint(rec, borde * 255, 4, cv2.INPAINT_TELEA).astype(np.float32) / 255
    pin = rampa(limpio * .8 + .08)
    pin = np.where((bloques > 0)[..., None], pin * 1.18 + 8, pin)                   # techos un poco más claros
    cv2.imwrite(base + "_pin.png", cv2.cvtColor(np.clip(pin, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
    cv2.imwrite(base + "_agua.png", (cv2.GaussianBlur(cv2.dilate(ag * 255, np.ones((3, 3), np.uint8)), (0, 0), 1.2)))
    print(base, rec.shape, f"agua {ag.mean() * 100:.1f} %, manzanas {int((alto_m > 0).sum())}, ciudad {ciudad.mean() * 100:.0f} %")


def main():
    ver = "--ver" in sys.argv
    # 1) textura del Pip-Boy
    dst = os.path.join(AQUI, "yc_pip.jpg")
    if not os.path.exists(dst):
        g = cv2.imread(os.path.join(AQUI, "yc_4k.jpg"), 0).astype(np.float32) / 255
        c = rampa(g)
        cv2.imwrite(dst, cv2.cvtColor(np.clip(c, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
        print(dst, g.shape)
    # 2) formas
    fp = os.path.join(AQUI, "formas.json")
    fj = json.load(open(fp, encoding="utf-8")) if os.path.exists(fp) else {}
    if "rio" not in fj:
        fj["rio"] = rio()
    fj["cuenca"] = [[round(x / N, 4), round(y / N, 4)] for x, y in CUENCA]
    fj["ruta_prime"] = [[round(x / N, 4), round(y / N, 4)] for x, y in RUTA_PRIME]
    fj["lugares"] = {k: [round(u, 4), round(v, 4)] for k, (u, v) in LUGARES.items()}
    fj["_fuente"] = ("río = camino más oscuro del mapa original (desenfoque 10 px, Dijkstra); cuenca trazada a mano; "
                     "lugares = marcadores de Map:FO3 World Map (Nukapedia); ruta_prime = ESQUEMA")
    json.dump(fj, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    # 3) diorama de la orilla de D.C.
    os.makedirs(os.path.join(AQUI, "dio"), exist_ok=True)
    diorama((.722, .814, .968, .978), os.path.join(AQUI, "dio", "dc"))
    if ver:
        im = cv2.imread(os.path.join(AQUI, "yc_original.png"))
        P = lambda u, v: (int(u * N), int(v * N))
        cv2.polylines(im, [np.array([P(*p) for p in fj["rio"]], np.int32)], False, (0, 140, 255), 2)
        cv2.polylines(im, [np.array([P(*p) for p in fj["cuenca"]], np.int32)], True, (0, 255, 255), 1)
        cv2.polylines(im, [np.array([P(*p) for p in fj["ruta_prime"]], np.int32)], False, (255, 80, 255), 2)
        for k, (u, v) in fj["lugares"].items():
            cv2.circle(im, P(u, v), 5, (0, 0, 255), 2); cv2.putText(im, k, (P(u, v)[0] + 6, P(u, v)[1]), 0, .45, (0, 0, 255), 1)
        cv2.imwrite(os.path.join(AQUI, "_ver_formas.jpg"), im[1250:1634, 1100:1634])
        cv2.imwrite(os.path.join(AQUI, "_ver_todo.jpg"), cv2.resize(im, (900, 900)))


if __name__ == "__main__":
    main()
