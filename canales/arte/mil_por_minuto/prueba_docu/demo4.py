# -*- coding: utf-8 -*-
"""Prueba 4 (30-nov-2026): LÍNEAS DE PRODUCCIÓN en 2D con el acabado de mg_docu (máquinas de acero del canal, bandas que
corren, el producto se transforma estación por estación, contador de piezas). Esquemas DE EJEMPLO, no plantas reales.
27 latas de aluminio · 28 botellas PET · 29 lápices (vista de arriba) · 30 galletas · 31 papas fritas · 32 tornillos ·
33 autos (robots que sueldan) · 34 papel higiénico.
    python demo4.py | hoja [n,m] | <n> | unir
"""
import math
import sys

import numpy as np

from comun import Kit, D
from mg_docu import (AMARILLO, ACERO, ACERO_C, ACERO_M, ACERO_O, AZUL_PANEL, BLANCO, CIAN, GRIS, HUESO, NARANJA, ROJO,  # noqa
                     back, cl, eio, eo, lerp, mezcla, seg)

DUR = 8.0
METAL = (176, 188, 200)
MADERA = (214, 166, 112)
_C = {}


def cam_a(px, py, zoom):
    cw, ch = D.W / zoom, D.H / zoom
    cx = cl((px - cw / 2) / max(1e-6, D.W - cw)) if zoom > 1.001 else .5
    cy = cl((py - ch / 2) / max(1e-6, D.H - ch)) if zoom > 1.001 else .5
    return cx, cy


def hud(Hd):
    from PIL import Image
    return Hd.im.convert("RGBa").resize((D.W, D.H), Image.BOX).convert("RGBA")


def tablero(t, titulo, unidad, por_min, base=0):
    Hd = D.Lienzo()
    D.kicker(Hd, 110, 120, titulo, t, .1)
    D.contador_piezas(Hd, 1800, 70, base + por_min * t / 60, unidad, a=255 * eo(seg(t, .4, .9)))
    return hud(Hd)


def foco(t, px, py, z=1.3, t0=2.6, t1=3.6, t2=5.8, t3=6.8):
    """Cámara: se acerca a (px, py) y vuelve."""
    u = eio(seg(t, t0, t1)) * (1 - eio(seg(t, t2, t3)))
    z0 = 1.1
    zoom = z0 + (z - z0) * u
    cx, cy = cam_a(lerp(960, px, u), lerp(575, py, u), zoom)
    return dict(zoom=zoom, cx=cx, cy=cy)


def items(t, vel, esp, x0, x1, fase=0.0):
    """Posiciones de piezas que corren por una banda de x0 a x1 (se repiten)."""
    largo = x1 - x0
    n = int(math.ceil(largo / esp)) + 1
    return [x0 + ((t * vel + fase + q * esp) % (n * esp)) for q in range(n) if x0 + ((t * vel + fase + q * esp) % (n * esp)) <= x1]


def chip(L, x, y, s, t, t0):
    """Etiqueta mínima bajo una máquina."""
    L.pastilla(x, y, s, 20, fondo=AZUL_PANEL, tinta=HUESO, esc=back(seg(t, t0, t0 + .4)), peso="SemiBold")


def golpe_ram(t, periodo, fase=0.0, bajada=.18):
    """0 = arriba, 1 = abajo: el pistón baja rápido y sube despacio una vez por periodo."""
    p = ((t + fase) / periodo) % 1
    return eo(p / bajada) if p < bajada else 1 - eio((p - bajada) / (1 - bajada))


# =========================================================== 27 · latas de aluminio
def lata_perfil(L, x, yb, etapa):
    if etapa == 0:
        L.rect(x - 40, yb - 46, x + 40, yb, 8, fill=METAL)
        L.rect(x - 36, yb - 44, x - 26, yb - 2, 4, fill=(224, 232, 240))
        return
    w, h = 32, 150
    col = METAL if etapa == 1 else (28, 32, 38)
    if etapa >= 3:
        L.poli([(x - w, yb), (x - w, yb - h + 26), (x - w + 10, yb - h + 8), (x - w + 10, yb - h), (x + w - 10, yb - h),
                (x + w - 10, yb - h + 8), (x + w, yb - h + 26), (x + w, yb)], col)
    else:
        L.rect(x - w, yb - h, x + w, yb, 6, fill=col)
    if etapa >= 2:
        L.rect(x - w, yb - 96, x + w, yb - 60, 0, fill=NARANJA)
        L.texto(x, yb - 78, "MPM", 18, ACERO, "mm", 255)
    L.rect(x - w + 5, yb - h + 30, x - w + 13, yb - 8, 3, fill=(236, 240, 246) if etapa == 1 else (90, 100, 112))


def esc_latas(L, t):
    vel, esp = 150, 170
    P = esp / vel
    # bobina
    r = 150
    L.circulo(230, 500, r, fill=(150, 162, 176))
    for k in range(1, 9):
        L.circulo(230, 500, r * k / 9, borde=(118, 130, 146), w=2)
    a = -t * 1.4
    L.linea([(230, 500), (230 + r * math.cos(a), 500 + r * math.sin(a))], (90, 100, 112), 4)
    L.circulo(230, 500, 26, fill=ACERO_O)
    L.linea([(230, 650), (480, 640)], (200, 210, 222), 9, puntas=False)
    L.discontinua([(230, 650), (480, 640)], (150, 160, 172), 3, 255, tramo=10, hueco=20, off=-t * 60)
    # prensa de copas
    D.maquina(L, 470, 250, 740, 700, "PRENSA", t)
    L.rect(500, 330, 710, 640, 8, fill=(12, 20, 30))
    y_r = 350 + 210 * golpe_ram(t, P)
    L.rect(560, 340, 650, y_r, 4, fill=ACERO_C)
    L.rect(540, y_r, 670, y_r + 24, 4, fill=(210, 220, 230))
    L.rect(530, 600, 680, 640, 4, fill=ACERO_M)
    if golpe_ram(t, P) > .9:
        L.circulo(605, 600, 30 + 40 * (golpe_ram(t, P) - .9) * 10, borde=BLANCO, w=3, a=160)
    D.banda(L, 740, 1880, 700, t, vel)
    est = [(1070, "ESTIRADO"), (1380, "IMPRESIÓN"), (1640, "CUELLO")]
    for x in items(t, vel, esp, 760, 1880):
        etapa = sum(x > ex for ex, _ in est)
        lata_perfil(L, x, 700, etapa)
    for i, (ex, nom) in enumerate(est):
        D.maquina(L, ex - 120, 300, ex + 120, 520, None, t + i)
        L.rect(ex - 18, 520, ex + 18, 520 + 30 * golpe_ram(t, P, fase=(ex - 760) / vel % P), 3, fill=ACERO_C)
        for x in items(t, vel, esp, 760, 1880):
            if abs(x - ex) < 14:
                L.circulo(ex, 640, 28 + (14 - abs(x - ex)) * 3, borde=CIAN, w=3, a=200, g=True)
        chip(L, ex, 830, nom, t, .6 + i * .2)
    chip(L, 230, 830, "BOBINA", t, .3)
    chip(L, 605, 830, "COPA", t, .45)
    cam = foco(t, 1230, 560, 1.32)
    return dict(**cam, encima=tablero(t, "LATAS DE ALUMINIO", "LATAS", 2000 * 60, 125000),
                fuente_txt="PRUEBA 27 · Latas: bobina → copa → estirado → impresión → cuello · esquema de ejemplo")


# =========================================================== 28 · botellas PET
def _contornos_pet(cx):
    key = ("pet", cx)
    if key not in _C:
        pre = [(cx - 20, 410), (cx + 20, 410), (cx + 20, 428), (cx + 14, 432), (cx + 14, 530)] + \
              [(cx + 14 * math.cos(a), 530 + 14 * math.sin(a)) for a in np.linspace(0, math.pi, 10)] + \
              [(cx - 14, 530), (cx - 14, 432), (cx - 20, 428)]
        bot = [(cx - 20, 410), (cx + 20, 410), (cx + 20, 428), (cx + 14, 432), (cx + 14, 446), (cx + 62, 500), (cx + 66, 520),
               (cx + 62, 560), (cx + 66, 600), (cx + 66, 668), (cx + 56, 690), (cx - 56, 690), (cx - 66, 668), (cx - 66, 600),
               (cx - 62, 560), (cx - 66, 520), (cx - 62, 500), (cx - 14, 446), (cx - 14, 432), (cx - 20, 428)]
        _C[key] = (D.remuestrear(pre, 140), D.remuestrear(bot, 140))
    return _C[key]


def botella(L, x, lleno=0.0, tapa=False, contorno=None, col=(70, 128, 168)):
    pre, bot = _contornos_pet(0)
    pts = [(px + x, py) for px, py in (contorno or bot)]
    L.poli(pts, col)
    if lleno > 0:
        yt = 686 - 236 * lleno
        L.rect(x - 60, max(yt, 452 if lleno > .95 else yt), x + 60, 684, 10, fill=NARANJA)
        L.linea([(x - 60, yt), (x + 60, yt)], AMARILLO, 3, 255, puntas=False)
    L.linea(pts + [pts[0]], (180, 222, 246), 2.5, 255, puntas=False)
    L.rect(x - 48, 520, x - 40, 660, 4, fill=(200, 232, 250))
    if tapa:
        L.rect(x - 24, 390, x + 24, 414, 5, fill=AMARILLO)
        for k in range(5):
            L.linea([(x - 18 + k * 9, 392), (x - 18 + k * 9, 412)], (200, 150, 0), 2, 255, puntas=False)


def esc_pet(L, t):
    P = 1.6
    # horno de preformas
    D.maquina(L, 100, 330, 720, 690, "HORNO", t)
    L.rect(130, 400, 690, 650, 8, fill=(14, 18, 26))
    for yy in (420, 630):
        L.linea([(150, yy), (670, yy)], NARANJA, 6, 180 + 60 * math.sin(t * 6 + yy), g=True, puntas=False)
    pre, bot = _contornos_pet(0)
    for x in items(t, 60, 70, 150, 670):
        c = mezcla((120, 176, 214), (255, 150, 80), (x - 150) / 520)
        pts = [(px + x, py + 40) for px, py in pre]
        L.poli(pts, c)
    # sopladora
    p = (t / P) % 1
    cx = 870
    D.maquina(L, 740, 290, 1000, 380, "SOPLADO", t, franja=False)
    cierre = eo(seg(p, 0, .15)) * (1 - eo(seg(p, .55, .7)))
    if p < .7:
        u = eio(seg(p, .15, .55))
        forma = D.transformar(pre, bot, u)
        botella(L, cx, contorno=forma, col=mezcla((255, 150, 80), (70, 128, 168), u))
        if .15 < p < .55:
            L.circulo(cx, 420, 18, fill=CIAN, a=200, g=True)
    else:
        xs = lerp(cx, 1040, eio(seg(p, .7, 1.0)))
        botella(L, xs)
    off = 100 * (1 - cierre)
    for s in (-1, 1):
        x_in = cx + s * (74 + off)
        x_out = x_in + s * 90
        L.rect(min(x_in, x_out), 390, max(x_in, x_out), 700, 6, fill=ACERO_M)
        L.rect(min(x_in, x_out), 390, max(x_in, x_out), 404, 6, fill=ACERO_C)
    # banda, llenadora y taponadora
    D.banda(L, 1000, 1880, 700, t, 165 / P)
    for q in range(6):
        x = 1040 + (p + q) * 165
        if x > 1880:
            continue
        lleno = cl((x - 1150) / 230)
        botella(L, x, lleno=lleno, tapa=x > 1560)
    D.maquina(L, 1120, 250, 1420, 360, "LLENADO", t + 1, franja=False)
    for k in range(3):
        nx = 1180 + k * 90
        L.rect(nx - 8, 360, nx + 8, 400, 3, fill=ACERO_C)
    D.maquina(L, 1500, 250, 1640, 360, "TAPA", t + 2, franja=False)
    L.rect(1560, 360, 1580, 380 + 6 * math.sin(t * 20), 3, fill=ACERO_C)
    chip(L, 410, 830, "PREFORMAS", t, .3)
    chip(L, 870, 830, "SE INFLA", t, .45)
    chip(L, 1270, 830, "SE LLENA", t, .6)
    chip(L, 1570, 830, "SE TAPA", t, .75)
    cam = foco(t, 870, 540, 1.45, 1.6, 2.6, 4.8, 5.8)
    return dict(**cam, encima=tablero(t, "BOTELLAS DE PLÁSTICO", "BOTELLAS", 1200 * 60, 48000),
                fuente_txt="PRUEBA 28 · Botella PET: preforma → horno → soplado → llenado → tapa · esquema de ejemplo")


# =========================================================== 29 · lápices (vista de arriba)
ESTACIONES_L = [(520, "MINAS"), (860, "PEGADO"), (1200, "CORTE"), (1540, "PINTURA")]
Y0L, Y1L = 360, 720


def _tablilla(L, a, b, etapa):
    if b - a < 1:
        return
    n = 9
    paso = (Y1L - Y0L) / n
    if etapa < 3:
        L.rect(a, Y0L, b, Y1L, 0, fill=MADERA if etapa < 2 else (200, 150, 98))
        for k in range(n):
            yc = Y0L + (k + .5) * paso
            if etapa == 0:
                L.rect(a, yc - 8, b, yc + 8, 0, fill=(170, 120, 74))
            elif etapa == 1:
                L.rect(a, yc - 8, b, yc + 8, 0, fill=(170, 120, 74))
                L.rect(a, yc - 5, b, yc + 5, 0, fill=(52, 56, 62))
            else:
                L.linea([(a, yc), (b, yc)], (188, 138, 88), 2, 255, puntas=False)
        if etapa == 2:
            L.linea([(a, Y0L + 3), (b, Y0L + 3)], (240, 220, 190), 3, 255, puntas=False)
    else:
        for k in range(n):
            y0 = Y0L + k * paso + 4
            y1 = y0 + paso - 8
            col = MADERA if etapa == 3 else AMARILLO
            L.rect(a, y0, b, y1, 0, fill=col)
            if etapa == 4:
                L.rect(a, y0 + (y1 - y0) * .35, b, y0 + (y1 - y0) * .5, 0, fill=(255, 220, 90))
                L.rect(a, y1 - 5, b, y1, 0, fill=(210, 150, 0))


def esc_lapiz(L, t):
    vel, esp, ancho = 80, 360, 260
    for xx in np.arange(-(t * vel) % 60, 1920, 60):                     # rodillos de la mesa
        L.rect(xx, Y0L - 30, xx + 14, Y1L + 30, 4, fill=(40, 52, 66))
    for x in items(t, vel, esp, -ancho, 1920 + ancho):
        a, b = x - ancho / 2, x + ancho / 2
        cortes = [a] + [ex for ex, _ in ESTACIONES_L if a < ex < b] + [b]
        for j in range(len(cortes) - 1):
            mid = (cortes[j] + cortes[j + 1]) / 2
            _tablilla(L, cortes[j], cortes[j + 1], sum(mid > ex for ex, _ in ESTACIONES_L))
    for i, (ex, nom) in enumerate(ESTACIONES_L):
        L.rect(ex - 70, Y0L - 80, ex + 70, Y1L + 80, 10, fill=ACERO_M)
        L.rect(ex - 70, Y0L - 80, ex + 70, Y0L - 60, 10, fill=ACERO_C)
        for yy in (Y0L - 50, Y1L + 50):
            L.circulo(ex - 46, yy, 6, fill=ACERO_O)
            L.circulo(ex + 46, yy, 6, fill=ACERO_O)
        if nom == "CORTE":
            for k in range(3):
                yc = Y0L + 60 + k * 120
                ang = t * 9 + k
                L.circulo(ex, yc, 38, fill=(200, 210, 220))
                for d in range(8):
                    aa = ang + d * math.pi / 4
                    L.linea([(ex + 30 * math.cos(aa), yc + 30 * math.sin(aa)), (ex + 46 * math.cos(aa), yc + 46 * math.sin(aa))],
                            (200, 210, 220), 5, 255, puntas=False)
                L.circulo(ex, yc, 10, fill=ACERO_O)
        elif nom == "PINTURA":
            for k in range(14):
                L.circulo(ex + 40 * math.sin(t * 7 + k), Y0L + 20 + k * 25, 5, fill=AMARILLO, a=255, g=True)
        elif nom == "MINAS":
            for k in range(9):
                L.circulo(ex, Y0L + (k + .5) * (Y1L - Y0L) / 9, 7, fill=(52, 56, 62))
        else:
            L.rect(ex - 50, Y0L - 10, ex + 50, Y1L + 10, 8, fill=(70, 100, 130))
            L.texto(ex, (Y0L + Y1L) / 2, "PRENSA", 20, HUESO, "mm", 255, "SemiBold")
        chip(L, ex, Y1L + 130, nom, t, .3 + i * .15)
    chip(L, 200, Y1L + 130, "TABLILLA DE CEDRO", t, .2)
    cam = foco(t, 1200, 540, 1.3, 2.4, 3.4, 5.6, 6.6)
    return dict(**cam, encima=tablero(t, "LÁPICES · VISTA DESDE ARRIBA", "LÁPICES", 9 * 60 * 13, 51000),
                fuente_txt="PRUEBA 29 · Lápiz: tablilla → minas → pegado → corte → pintura · vista desde arriba · esquema de ejemplo")


# =========================================================== 30 · galletas
def esc_galletas(L, t):
    vel, esp = 90, 110
    yb = 720
    D.banda(L, 80, 1880, yb, t, vel)
    # tolva de masa
    L.poli([(130, 260), (350, 260), (270, 470), (210, 470)], ACERO_M)
    L.poli([(150, 280), (330, 280), (262, 450), (218, 450)], (226, 196, 150))
    L.rect(226, 470, 254, yb - 50, 6, fill=(226, 196, 150))
    # lámina que adelgaza

    def grueso(x):
        return 60 if x < 420 else (32 if x < 600 else 14)
    xs = np.arange(200, 761, 8)
    top = [(x, yb - grueso(x)) for x in xs]
    L.poli(top + [(760, yb), (200, yb)], (226, 196, 150))
    for x in np.arange(200 + (t * vel) % 30, 760, 30):
        L.circulo(x, yb - grueso(x) / 2, 2.5, fill=(200, 166, 120))
    for rx, g in ((420, 32), (600, 14)):
        L.circulo(rx, yb - g - 46, 46, fill=ACERO_C)
        aa = t * vel / 46
        L.linea([(rx, yb - g - 46), (rx + 40 * math.cos(aa), yb - g - 46 + 40 * math.sin(aa))], ACERO_O, 5)
        L.circulo(rx, yb - g - 46, 12, fill=ACERO_O)
    # cortador giratorio
    aa = t * vel / 70
    L.circulo(780, yb - 14 - 70, 70, fill=ACERO_C)
    for k in range(8):
        a = aa + k * math.pi / 4
        L.circulo(780 + 70 * math.cos(a), yb - 84 + 70 * math.sin(a), 16, fill=(210, 220, 230))
    L.circulo(780, yb - 84, 16, fill=ACERO_O)
    # horno túnel
    D.maquina(L, 960, 430, 1480, 780, "HORNO", t, franja=False)
    L.rect(990, 600, 1450, yb + 4, 6, fill=(36, 16, 8))
    for k in range(5):
        L.linea([(1000, 612 + k * 4), (1440, 612 + k * 4)], NARANJA, 2, 120 + 100 * math.sin(t * 5 + k), g=True, puntas=False)
    for x in items(t, vel, esp, 830, 1880):
        u = cl((x - 990) / 460)
        col = mezcla((240, 222, 176), (208, 136, 58), u)
        if x > 1580:
            col = (92, 52, 30)
        L.rect(x - 44, yb - 16, x + 44, yb, 8, fill=col)
        if x > 1580:
            L.rect(x - 36, yb - 14, x - 10, yb - 11, 2, fill=(150, 100, 70))
    # bañadora de chocolate
    D.maquina(L, 1510, 420, 1660, 560, "CHOCOLATE", t + 1, franja=False)
    for x in np.arange(1530, 1640, 10):
        L.discontinua([(x, 560), (x, yb - 18)], (92, 52, 30), 5, 255, tramo=18, hueco=4, off=-t * 200)
    chip(L, 240, 860, "MASA", t, .2)
    chip(L, 510, 860, "LAMINADO", t, .35)
    chip(L, 780, 860, "CORTE", t, .5)
    chip(L, 1220, 860, "HORNEADO", t, .65)
    chip(L, 1585, 860, "BAÑO", t, .8)
    cam = foco(t, 1300, 620, 1.35)
    return dict(**cam, encima=tablero(t, "GALLETAS CUBIERTAS", "GALLETAS", 4800 * 60, 230000),
                fuente_txt="PRUEBA 30 · Galletas: masa → laminado → corte → horno → chocolate · esquema de ejemplo")


# =========================================================== 31 · papas fritas
def papa(L, x, y, col, r=22, giro=0.0):
    L.circulo(x, y, r, fill=col)
    L.circulo(x + r * .35 * math.cos(giro), y + r * .35 * math.sin(giro), r * .16, fill=mezcla(col, ACERO, .3))


def esc_papas(L, t):
    # lavadora de tambor
    L.circulo(230, 480, 150, fill=ACERO_M)
    L.circulo(230, 480, 130, fill=(16, 26, 38))
    L.poli([(230 + 130 * math.cos(a), 480 + 130 * math.sin(a)) for a in np.linspace(0, math.pi, 30)], (40, 96, 150))
    D.burbujas(L, 130, 330, 500, 600, t, 14, 5)
    for k in range(6):
        a = t * 1.6 + k * math.pi / 3
        papa(L, 230 + 80 * math.cos(a), 480 + 80 * math.sin(a), (150, 104, 62), 22, a * 2)
    for k in range(6):
        a = -t * 1.6 + k * math.pi / 3
        L.linea([(230, 480), (230 + 128 * math.cos(a), 480 + 128 * math.sin(a))], ACERO_C, 3, 120, puntas=False)
    # peladora de rodillos
    D.maquina(L, 400, 560, 660, 700, "PELADORA", t, franja=False)
    for x in np.arange(420, 650, 28):
        L.circulo(x, 560, 13, fill=(200, 180, 150))
        aa = t * 8
        L.linea([(x - 10 * math.cos(aa), 560 - 10 * math.sin(aa)), (x + 10 * math.cos(aa), 560 + 10 * math.sin(aa))], ACERO, 2)
    for x in items(t, 70, 80, 410, 650):
        u = (x - 410) / 240
        papa(L, x, 528, mezcla((150, 104, 62), (236, 212, 150), u), 20, x / 20)
    # rebanadora
    L.circulo(730, 560, 60, fill=ACERO_C)
    for k in range(6):
        a = t * 14 + k * math.pi / 3
        L.linea([(730, 560), (730 + 56 * math.cos(a), 560 + 56 * math.sin(a))], (230, 236, 242), 5)
    L.circulo(730, 560, 14, fill=ACERO_O)
    D.banda(L, 780, 1880, 720, t, 120)
    # freidora
    L.rect(860, 600, 1360, 760, 10, fill=ACERO_M)
    L.rect(880, 630, 1340, 740, 6, fill=(170, 110, 30))
    D.burbujas(L, 890, 1330, 640, 735, t, 30, 5, col=(255, 220, 140), a=200)
    for x in items(t, 120, 26, 760, 1880, fase=7):
        if x < 860:
            y = 560 + (x - 760) / 100 * 150
        elif x < 1360:
            y = 690 + 14 * math.sin(x / 40 + t * 3)
        else:
            y = 712
        u = cl((x - 880) / 460)
        col = mezcla((248, 236, 180), (232, 170, 50), u)
        L.rect(x - 11, y - 3, x + 11, y + 3, 3, fill=col)
        if x > 1640:
            L.circulo(x + 3, y - 2, 1.6, fill=NARANJA)
    # tambor de sazonador
    L.rect(1420, 520, 1640, 640, 30, fill=ACERO_C)
    for k in range(6):
        xx = 1440 + ((k * 36 + t * 140) % 200)
        L.linea([(xx, 524), (xx - 20, 636)], ACERO_M, 6, 255, puntas=False)
    rng = np.random.default_rng(int(t * 30))
    for _ in range(26):
        L.circulo(rng.uniform(1440, 1620), rng.uniform(645, 712), 2.4, fill=NARANJA, g=True)
    # embolsadora
    P = 1.4
    p = (t / P) % 1
    D.maquina(L, 1700, 250, 1860, 470, None, t, franja=False)
    L.poli([(1720, 470), (1840, 470), (1800, 540), (1760, 540)], ACERO_M)
    h = 160 * eo(seg(p, 0, .3))
    yb_bolsa = 560 + h + 110 * eio(seg(p, .8, 1.0))
    L.rect(1716, 550 + 110 * eio(seg(p, .8, 1.0)), 1844, yb_bolsa, 8, fill=NARANJA)
    L.rect(1716, 550 + 110 * eio(seg(p, .8, 1.0)), 1844, 566 + 110 * eio(seg(p, .8, 1.0)), 4, fill=AMARILLO)
    if .3 < p < .75:
        for k in range(8):
            yy = 540 + ((k * 23 + t * 400) % 120)
            L.circulo(1770 + 14 * math.sin(k * 3), yy, 4, fill=(232, 170, 50))
    chip(L, 230, 860, "LAVADO", t, .2)
    chip(L, 530, 860, "PELADO", t, .32)
    chip(L, 730, 860, "REBANADO", t, .44)
    chip(L, 1110, 860, "FRITO", t, .56)
    chip(L, 1530, 860, "SAZÓN", t, .68)
    chip(L, 1780, 860, "BOLSA", t, .8)
    cam = foco(t, 1110, 640, 1.4, 2.4, 3.4, 5.6, 6.6)
    return dict(**cam, encima=tablero(t, "PAPAS FRITAS", "BOLSAS", 300 * 60, 18400),
                fuente_txt="PRUEBA 31 · Papas: lavado → pelado → rebanado → frito → sazón → bolsa · esquema de ejemplo")


# =========================================================== 32 · tornillos
def tornillo(L, x, y, largo=150, rosca=0.0, cabeza=1.0):
    hw = 14 + 12 * cabeza
    L.rect(x, y - hw, x + 22, y + hw, 4, fill=METAL)
    L.rect(x + 22, y - 10, x + 22 + largo, y + 10, 2, fill=METAL)
    L.poli([(x + 22 + largo, y - 10), (x + 40 + largo, y), (x + 22 + largo, y + 10)], METAL)
    n = int(largo / 10 * rosca)
    for k in range(n):
        xx = x + 30 + k * 10
        L.linea([(xx, y - 11), (xx + 7, y + 11)], (120, 132, 146), 2.5, 255, puntas=False)
    L.rect(x + 2, y - hw + 4, x + 8, y + hw - 4, 2, fill=(224, 232, 240))


def _contornos_cabeza():
    if "cab" not in _C:
        x0, y = 700, 560
        slug = [(x0, y - 10), (x0 + 60, y - 10), (x0 + 60, y + 10), (x0, y + 10)]
        head = [(x0, y - 10), (x0 + 18, y - 10), (x0 + 18, y - 34), (x0 + 40, y - 34), (x0 + 40, y + 34), (x0 + 18, y + 34),
                (x0 + 18, y + 10), (x0, y + 10)]
        _C["cab"] = (D.remuestrear(slug, 100), D.remuestrear(head, 100))
    return _C["cab"]


def esc_tornillos(L, t):
    P = 1.2
    p = (t / P) % 1
    # rollo de alambre
    L.circulo(200, 520, 130, fill=(130, 142, 156))
    for k in range(1, 8):
        L.circulo(200, 520, 130 * k / 8, borde=(100, 112, 126), w=2)
    a = -t * 1.2
    L.linea([(200, 520), (200 + 130 * math.cos(a), 520 + 130 * math.sin(a))], ACERO_O, 4)
    L.linea([(320, 560), (620, 560)], METAL, 20, puntas=False)
    # cabeceadora (corte)
    D.maquina(L, 430, 300, 1000, 800, "CABECEADORA", t)
    L.rect(470, 380, 960, 720, 10, fill=(12, 20, 30))
    L.linea([(470, 560), (620, 560)], METAL, 20, puntas=False)
    L.rect(600, 470, 700, 650, 6, fill=ACERO_C)
    slug, head = _contornos_cabeza()
    u = eio(seg(p, .25, .4))
    forma = D.transformar(slug, head, u)
    sale = eio(seg(p, .7, 1.0))
    forma = [(x, y - 170 * sale) for x, y in forma]
    L.poli(forma, METAL)
    L.linea(forma + [forma[0]], (220, 228, 236), 2, 255, puntas=False)
    xp = lerp(930, 742, eo(seg(p, 0, .25))) if p < .4 else lerp(742, 930, eio(seg(p, .45, .7)))
    if .25 < p < .4:
        xp = lerp(760, 742, u)
    L.rect(xp, 520, xp + 160, 600, 6, fill=ACERO_C)
    L.rect(xp + 160, 500, xp + 190, 620, 4, fill=ACERO_M)
    if .25 < p < .33:
        L.circulo(740, 560, 30 + 200 * (p - .25), borde=BLANCO, w=3, a=200, g=True)
    # laminado de rosca
    D.maquina(L, 1080, 330, 1560, 790, "ROSCADO", t + 1)
    L.rect(1110, 410, 1530, 720, 10, fill=(12, 20, 30))
    for yy, sgn in ((470, 1), (650, -1)):
        L.rect(1130, yy - 40, 1510, yy + 40, 6, fill=ACERO_C)
        off = (t * 120 * sgn) % 20
        for xx in np.arange(1130 + off, 1510, 20):
            L.linea([(xx, yy - 36), (xx + 12, yy + 36)], ACERO_M, 3, 255, puntas=False)
    ur = seg(p, .05, .95)
    tornillo(L, lerp(1160, 1340, ur), 560, 150, rosca=ur)
    # caja de salida

    L.poli([(1630, 640), (1880, 640), (1850, 880), (1660, 880)], ACERO_M)
    rng = np.random.default_rng(3)
    alto = 40 + 70 * cl(t / DUR)
    for k in range(60):
        xx, yy = rng.uniform(1680, 1830), rng.uniform(870 - alto, 870)
        L.linea([(xx, yy), (xx + 26 * math.cos(k), yy + 26 * math.sin(k) * .4)], METAL, 6, 255, puntas=False)
    for k in range(3):
        u2 = ((t * 1.5 + k / 3) % 1)
        tornillo(L, 1620 + 120 * u2, 600 + 200 * u2 ** 2, 60, 1)
    chip(L, 200, 880, "ALAMBRE", t, .2)
    chip(L, 715, 880, "CABEZA EN FRÍO", t, .35)
    chip(L, 1320, 880, "ROSCA", t, .5)
    cam = foco(t, 720, 560, 1.55, 1.2, 2.2, 4.4, 5.4)
    return dict(**cam, encima=tablero(t, "TORNILLOS", "TORNILLOS", 300 * 60 * 2, 640000),
                fuente_txt="PRUEBA 32 · Tornillo: alambre → corte → cabeza en frío → rosca · esquema de ejemplo")


# =========================================================== 33 · autos: robots que sueldan
CARRO = [(-240, 0), (-240, -58), (-200, -70), (-120, -78), (-70, -138), (80, -140), (140, -84), (230, -66), (246, -30), (246, 0)]


def carro(L, x, y, col, ruedas):
    pts = [(x + a, y + b) for a, b in CARRO]
    L.poli(pts, col)
    L.poli([(x - 60, y - 128), (0 + x, y - 128), (x, y - 84), (x - 100, y - 84)], (40, 70, 100))
    L.poli([(x + 12, y - 128), (x + 74, y - 128), (x + 120, y - 84), (x + 12, y - 84)], (40, 70, 100))
    L.linea([(x - 230, y - 44), (x + 236, y - 44)], mezcla(col, BLANCO, .3), 3, 255, puntas=False)
    for wx in (-150, 160):
        L.circulo(x + wx, y, 44, fill=(14, 20, 28))
        if ruedas:
            L.circulo(x + wx, y, 40, fill=(30, 34, 40))
            L.circulo(x + wx, y, 20, fill=METAL)


def esc_autos(L, t):
    vel, esp = 100, 640
    yb = 740
    D.banda(L, 0, 1920, yb + 46, t, vel, alto=20)
    carros = items(t, vel, esp, -300, 2200, fase=180)
    # cabina de pintura (atrás)
    L.rect(900, 420, 1300, yb + 46, 10, fill=(14, 22, 32))
    rng = np.random.default_rng(int(t * 30))
    for _ in range(40):
        L.circulo(rng.uniform(910, 1290), rng.uniform(440, yb), 2, fill=NARANJA, a=255)
    for x in carros:
        u = cl((x - 930) / 340)
        col = mezcla((150, 158, 168), NARANJA, u)
        carro(L, x, yb, col, ruedas=x > 1560)
    # paredes de la cabina (delante)
    D.maquina(L, 880, 330, 1320, 430, "PINTURA", t, franja=False)
    L.rect(880, 430, 910, yb + 46, 0, fill=ACERO_M)
    L.rect(1290, 430, 1320, yb + 46, 0, fill=ACERO_M)
    # robots de soldadura
    hay = any(280 < x < 760 for x in carros)
    for i, (bx, by, a1, a2) in enumerate(((430, 930, -70, 40), (690, 930, -110, -40))):
        osc = math.sin(t * 2.4 + i * 1.7)
        tx, ty = D.brazo(L, bx, by, a1 + 8 * osc, a2 + 18 * osc, 190, 150, col=NARANJA)
        if hay and (int(t * 4 + i * 2) % 3) != 0:
            D.chispas(L, tx, ty, t, 14, 70, semilla=i)
    # robot de ruedas
    osc = math.sin(t * 1.8)
    tx, ty = D.brazo(L, 1640, 930, -95 + 10 * osc, -60 + 20 * osc, 170, 140, col=AMARILLO)
    L.circulo(tx, ty, 34, fill=(30, 34, 40))
    L.circulo(tx, ty, 16, fill=METAL)
    chip(L, 560, 1000, "SOLDADURA", t, .3)
    chip(L, 1100, 1000, "PINTURA", t, .45)
    chip(L, 1640, 1000, "RUEDAS", t, .6)
    cam = foco(t, 560, 640, 1.4, 1.6, 2.6, 4.8, 5.8)
    return dict(**cam, encima=tablero(t, "AUTOS · LÍNEA DE ENSAMBLE", "AUTOS HOY", 60, 512),
                fuente_txt="PRUEBA 33 · Auto: soldadura con robots → pintura → ruedas · esquema de ejemplo")


# =========================================================== 34 · papel higiénico
def esc_papel(L, t):
    P = 2.0
    p = (t / P) % 1
    # rollo madre
    r = 175 - 30 * cl(t / DUR)
    L.circulo(230, 360, r, fill=(240, 236, 228))
    for k in range(3, 12):
        L.circulo(230, 360, r * k / 12, borde=(214, 208, 198), w=1.5)
    a = t * 2
    L.linea([(230, 360), (230 + r * math.cos(a), 360 + r * math.sin(a))], (200, 194, 182), 3)
    L.circulo(230, 360, 30, fill=ACERO_C)
    web = [(230, 360 + r), (470, 540), (700, 470), (950, 470), (1220, 400)]
    L.linea(web, (244, 242, 236), 7, puntas=False)
    L.discontinua(web[2:], (180, 176, 168), 2, 255, tramo=3, hueco=9, off=-t * 160)
    L.discontinua(web[3:], ACERO, 3, 255, tramo=2, hueco=26, off=-t * 160)
    L.circulo(470, 552, 18, fill=ACERO_C)
    # gofrado y perforado
    for yy in (430, 510):
        L.circulo(700, yy, 36, fill=ACERO_C)
        for k in range(10):
            aa = t * 4 * (1 if yy < 470 else -1) + k * math.pi / 5
            L.circulo(700 + 28 * math.cos(aa), yy + 28 * math.sin(aa), 4, fill=ACERO_O)
    L.circulo(950, 430, 34, fill=ACERO_C)
    for k in range(12):
        aa = t * 4 + k * math.pi / 6
        L.linea([(950 + 26 * math.cos(aa), 430 + 26 * math.sin(aa)), (950 + 40 * math.cos(aa), 430 + 40 * math.sin(aa))], METAL, 4,
                255, puntas=False)
    # rebobinadora: el tronco crece y cae a la banda de abajo
    rr = lerp(20, 72, eio(seg(p, 0, .75)))
    cae = eio(seg(p, .75, 1.0))
    lx, ly = lerp(1260, 1440, cae), lerp(400, 640, cae)
    D.maquina(L, 1150, 250, 1380, 320, "REBOBINADORA", t, franja=False)
    L.circulo(lx, ly, rr, fill=(246, 244, 238))
    for k in range(1, 5):
        L.circulo(lx, ly, rr * k / 5, borde=(210, 204, 194), w=1.5)
    L.circulo(lx, ly, 12, fill=(170, 130, 90))
    # abajo: el tronco pasa por la sierra y salen rollos
    yb = 900
    D.banda(L, 80, 1880, yb, t, 90, patas=False)
    off = (t * 90) % 140
    for k in range(-1, 14):
        x0 = 120 + k * 140 + off
        gap = 18 if x0 > 1150 else 0
        x1 = x0 + 140 - gap
        if x1 < 80 or x0 > 1880:
            continue
        if x0 < 1600:
            L.rect(x0, yb - 116, x1, yb, 6 if gap else 0, fill=(246, 244, 238))
            L.linea([(x1 - 2, yb - 112), (x1 - 2, yb - 4)], (210, 204, 194), 2, 255, puntas=False)
        else:
            L.rect(x0, yb - 120, x1 + gap, yb, 10, fill=NARANJA)
            L.rect(x0, yb - 76, x1 + gap, yb - 50, 0, fill=AMARILLO)
    # sierra
    sy = 700 + 30 * golpe_ram(t, 140 / 90)
    L.circulo(1150, sy, 120, fill=(200, 210, 222))
    for k in range(24):
        aa = t * 12 + k * math.pi / 12
        L.poli([(1150 + 120 * math.cos(aa), sy + 120 * math.sin(aa)), (1150 + 138 * math.cos(aa + .06), sy + 138 * math.sin(aa + .06)),
                (1150 + 120 * math.cos(aa + .13), sy + 120 * math.sin(aa + .13))], (200, 210, 222))
    L.circulo(1150, sy, 26, fill=ACERO_O)
    if golpe_ram(t, 140 / 90) > .85:
        D.chispas(L, 1150, yb - 100, t, 8, 40, col=BLANCO)
    chip(L, 230, 600, "ROLLO MADRE", t, .2)
    chip(L, 700, 600, "GOFRADO", t, .35)
    chip(L, 950, 560, "PERFORADO", t, .5)
    chip(L, 1150, 1000, "SIERRA", t, .65)
    chip(L, 1740, 1000, "EMPAQUE", t, .8)
    cam = foco(t, 1150, 720, 1.3, 3.0, 4.0, 6.2, 7.2)
    return dict(**cam, encima=tablero(t, "PAPEL HIGIÉNICO", "ROLLOS", 900 * 60, 77000),
                fuente_txt="PRUEBA 34 · Papel: rollo madre → gofrado → perforado → tronco → sierra → paquete · esquema de ejemplo")


ESCENAS = [esc_latas, esc_pet, esc_lapiz, esc_galletas, esc_papas, esc_tornillos, esc_autos, esc_papel]
TRANS = ["smoothleft", "slideleft", "circleopen", "smoothleft", "wipeleft", "zoomin", "smoothleft"]
KIT = Kit("demo4", ESCENAS, TRANS, dur=DUR)

if __name__ == "__main__":
    KIT.main(sys.argv)
