# -*- coding: utf-8 -*-
"""AMBIENTES DEL KIT 2.5D DE KURIOX (22-dic-2026): lugares pintados en CAPAS de profundidad para acuarela25d.

Nació de una corrección del usuario a la prueba de la palomita («los fondos se ven vacíos»): el objeto nunca vive en papel
blanco, vive en un LUGAR. Cada lugar son hojas a distintas distancias (pared · mueble · algo colgando · suelo o mesa · utilería
apoyada · primer plano borroso · motas en el aire), así que al mover la cámara todo el cuarto hace parallax.

    A = Comedor(piso=230)                      # mesa de fiesta de noche, ventana, guirnalda, lámpara
    A = Bodega(piso=230)                       # bodega de piedra con arcos, barricas, pupitres de botellas, velas
    A = Cocina(piso=230)                       # cocina de día con repisa, refrigerador, talavera
    L = A.poses(t)                             # lista de poses (con sombras y suelo) para sumar a las del video
    luz = A.luz(t, focos=[...])                # la luz del lugar (la lámpara y las velas pintan lo que tienen cerca)
    A.camara = kwargs de cámara (apertura, bruma) que le quedan bien al lugar

Reglas: el centro de la mesa queda LIBRE para el protagonista (|x| < 420, z entre -350 y 250); todo lo apoyado lleva `piso`; las
hojas de fondo no hierven (una textura cada una). `quita=("vela", …)` saca utilería; `aire=0..1` = cuántas motas.
"""
import math

import numpy as np

import acuarela25d as D
from acuarela import (H, TINTA, W, brillo, cinta, curva, degradado, elipse, forma, lavado, linea, mancha_pts, rgb, rrect)

BLANCO = rgb("fbf7ee")
ORO = rgb("f3c14b")
VERDE = rgb("3f7d4e")
VERDE_O = rgb("27543a")
ROJO = rgb("c8402f")
MADERA = rgb("a5683c")
MADERA_O = rgb("6f4226")
FOCO = np.array([1.0, 0.78, 0.38], np.float32)


# ------------------------------------------------------------ piezas sueltas (se pintan en el cuadro W×H, ancla que se indica)
def _base(im, col):
    """Fondo opaco sobre lo que haya (blanco o negro): así la hoja no es transparente."""
    im[:] = np.asarray(col, np.float32)


def _papel_tapiz(im, col, seed, paso=118):
    osc = col * 0.84
    for j in range(-1, int(H / paso) + 2):
        for i in range(-1, int(W / paso) + 2):
            x, y = i * paso + (j % 2) * paso / 2, j * paso
            lavado(im, curva([(x, y - 34), (x + 17, y), (x, y + 34), (x - 17, y)], 5, True), osc, 0.42, seed + i + 40 * j, humedo=4)
            lavado(im, elipse(x, y, 5, 5), osc, 0.6, seed + i)


def _ventana(im, x, y, w, h, seed, noche=True):
    forma(im, rrect(x, y, w + 46, h + 46, 8), MADERA, 0, seed, tinta=6, sombra=(MADERA_O, 12, 10, 0.5))
    if noche:
        forma(im, rrect(x, y, w, h, 4), rgb("2c4a78"), 0, seed + 1, tinta=4)
        lavado(im, rrect(x, y + h * 0.28, w - 6, h * 0.42, 4), rgb("e79a86"), 0.55, seed + 2, humedo=16)
        rg = np.random.default_rng(seed)
        for _ in range(26):
            sx, sy = x + rg.uniform(-0.46, 0.46) * w, y - rg.uniform(0.02, 0.46) * h
            brillo(im, sx, sy, rg.uniform(1.6, 3.2), BLANCO, 1.0)
        forma(im, elipse(x + w * 0.27, y - h * 0.27, 25, 25), rgb("fff1c4"), 0, seed + 3, tinta=0)
        brillo(im, x + w * 0.27, y - h * 0.27, 60, rgb("ffe7a8"), 0.35)
        bx = x - w / 2 + 4                                                         # tejados con ventanitas prendidas
        k = 0
        while bx < x + w / 2 - 30:
            bw = min(rg.uniform(62, 104), x + w / 2 - 4 - bx)
            bh = rg.uniform(50, 118)
            yb = y + h / 2 - 3
            c = rgb("33405f") if k % 2 else rgb("3d3f63")
            forma(im, [(bx, yb), (bx, yb - bh), (bx + bw / 2, yb - bh - 30), (bx + bw, yb - bh), (bx + bw, yb)], c, 0, seed + 10 + k, tinta=2.6)
            for q in range(2):
                if rg.random() < 0.8:
                    vx, vy = bx + bw * (0.3 + 0.4 * q), yb - bh * 0.55
                    forma(im, rrect(vx, vy, 13, 18, 2), rgb("ffd978"), 0, seed + 30 + k + q, tinta=1.4)
                    brillo(im, vx, vy, 16, FOCO, 0.4)
            bx += bw + 3
            k += 1
    else:
        forma(im, rrect(x, y, w, h, 4), rgb("bfe3f2"), 0, seed + 1, tinta=4)
        lavado(im, mancha_pts(x - w * 0.15, y - h * 0.2, 60, seed + 5, 0.2, ry=26), BLANCO * 1.2, 0.9, seed + 5)
        lavado(im, curva([(x - w / 2, y + h * 0.22), (x - w * 0.2, y + h * 0.05), (x + w * 0.1, y + h * 0.2), (x + w / 2, y + h * 0.02),
                          (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], 6, True), rgb("7fae62"), 0.9, seed + 6)
        brillo(im, x, y, 200, rgb("fff3cf"), 0.22)
    for d in (0,):
        forma(im, rrect(x, y, 13, h, 2), MADERA, 0, seed + 60, tinta=3)
    forma(im, rrect(x, y - h * 0.06, w, 13, 2), MADERA, 0, seed + 61, tinta=3)
    forma(im, rrect(x, y + h / 2 + 34, w + 92, 22, 5), MADERA, 0, seed + 62, tinta=4.5)


def _cortina(im, x, y, w, h, d, col, seed):
    """Media cortina recogida (d = -1 izquierda, 1 derecha)."""
    pts = [(x, y), (x + d * w, y), (x + d * w, y + h), (x + d * w * 0.62, y + h), (x + d * w * 0.5, y + h * 0.62), (x + d * w * 0.10, y + h * 0.28)]
    forma(im, curva(pts, 6, True), col, 0, seed, tinta=5, sombra=(col * 0.6, d * -10, 6, 0.5))
    for k in range(4):
        u = 0.22 + 0.2 * k
        linea(im, curva([(x + d * w * u, y + 12), (x + d * w * (0.5 + u * 0.5), y + h * 0.5), (x + d * w * (0.62 + 0.36 * u), y + h - 8)], 7), 3,
              seed=seed + 3 + k, t=0, alfa=0.55)
    forma(im, rrect(x + d * w * 0.74, y + h * 0.62, w * 0.56, 20, 8, d * 0.25), ORO, 0, seed + 9, tinta=3.5)


def _cuadro(im, x, y, w, h, seed, tema):
    forma(im, rrect(x, y, w, h, 5), ORO * 0.92, 0, seed, tinta=5, sombra=(rgb("a87a2c"), 8, 8, 0.6))
    forma(im, rrect(x, y, w - 34, h - 34, 3), rgb("f7ead0"), 0, seed + 1, tinta=3)
    if tema == "barco":
        lavado(im, rrect(x, y + h * 0.18, w - 42, h * 0.28, 2), rgb("4f8fb5"), 0.9, seed + 2)
        forma(im, [(x - 28, y + 6), (x + 30, y + 6), (x + 20, y + 22), (x - 18, y + 22)], MADERA, 0, seed + 3, tinta=2.6)
        forma(im, [(x, y - 36), (x + 26, y), (x, y)], ROJO, 0, seed + 4, tinta=2.4)
        forma(im, [(x - 4, y - 30), (x - 22, y), (x - 4, y)], BLANCO, 0, seed + 5, tinta=2.4)
    elif tema == "flor":
        for k in range(6):
            a = k / 6 * 6.283
            forma(im, elipse(x + 17 * math.cos(a), y - 8 + 17 * math.sin(a), 13, 9, a), ROJO, 0, seed + 3 + k, tinta=2)
        forma(im, elipse(x, y - 8, 9, 9), ORO, 0, seed + 12, tinta=2)
        linea(im, [(x, y + 10), (x + 3, y + h * 0.32)], 4, VERDE, seed + 13)
    else:                                                                                     # gato de la casa
        forma(im, curva([(x - 26, y + 30), (x - 26, y - 6), (x - 30, y - 34), (x - 12, y - 20), (x + 12, y - 20), (x + 30, y - 34),
                         (x + 26, y - 6), (x + 26, y + 30)], 4, True), rgb("e39a4a"), 0, seed + 3, tinta=3)
        for d in (-1, 1):
            linea(im, [(x + d * 13 - 5, y + 2), (x + d * 13, y - 3), (x + d * 13 + 5, y + 2)], 2.6, seed=seed + 5)
        linea(im, [(x - 5, y + 13), (x, y + 16), (x + 5, y + 13)], 2.4, seed=seed + 7)


def _botella_mini(im, x, y, s, col, seed, etiqueta=True):
    p = [(-15, 0), (-15, -50), (-6, -68), (-6, -92), (6, -92), (6, -68), (15, -50), (15, 0)]
    q = np.array(p, np.float32) * s + (x, y)
    forma(im, q, col, 0, seed, tinta=3, luz=(BLANCO, -4 * s, 2, 0.4))
    if etiqueta:
        forma(im, rrect(x, y - 26 * s, 26 * s, 24 * s, 2), rgb("f7ead0"), 0, seed + 1, tinta=2)


# ---- comedor
def _comedor_pared(im, t):
    c = rgb("e8a95c")
    _base(im, c)
    lavado(im, mancha_pts(960, 420, 620, 71, 0.2, ry=330), rgb("ffe0a0") * 1.1, 0.35, 71, humedo=40)
    _papel_tapiz(im, rgb("e8a95c"), 7000)
    # zoclo de madera
    forma(im, [(-20, 640), (W + 20, 640), (W + 20, H + 20), (-20, H + 20)], MADERA, 0, 7100, tinta=5)
    for k in range(15):
        forma(im, rrect(70 + 130 * k, 850, 98, 330, 6), MADERA * 0.86, 0, 7110 + k, tinta=3, luz=(BLANCO, 4, 5, 0.14))
    forma(im, rrect(960, 640, W + 60, 24, 4), MADERA * 1.12, 0, 7130, tinta=4)
    _ventana(im, 640, 400, 330, 330, 7200, noche=True)
    _cortina(im, 640 - 10, 204, 215, 440, -1, rgb("a63a36"), 7300)
    _cortina(im, 640 + 10, 204, 215, 440, 1, rgb("a63a36"), 7320)
    forma(im, rrect(640, 204, 500, 16, 8), ORO, 0, 7340, tinta=4)
    _cuadro(im, 1010, 330, 170, 200, 7400, "barco")
    _cuadro(im, 1180, 420, 130, 150, 7420, "flor")
    _cuadro(im, 1440, 330, 180, 210, 7440, "gato")
    # reloj de pared
    forma(im, elipse(1272, 268, 56, 56), MADERA_O, 0, 7460, tinta=5)
    forma(im, elipse(1272, 268, 43, 43), BLANCO, 0, 7461, tinta=3)
    for k in range(12):
        a = k * math.pi / 6
        linea(im, [(1272 + 36 * math.cos(a), 268 + 36 * math.sin(a)), (1272 + 41 * math.cos(a), 268 + 41 * math.sin(a))], 3, seed=7462 + k)
    linea(im, [(1272, 268), (1256, 244)], 5, seed=7480)
    linea(im, [(1272, 268), (1270, 232)], 3.5, seed=7481)


def _aparador(im, t):
    """Mueble con copas, platos, botellas y planta. Ancla: (960, 900) = la base."""
    forma(im, rrect(960, 760, 900, 300, 14), rgb("7f4a2b"), 0, 7600, tinta=6, sombra=(MADERA_O * 0.8, 0, -18, 0.5))
    for k in range(3):
        forma(im, rrect(670 + 290 * k, 780, 250, 210, 8), rgb("935934"), 0, 7605 + k, tinta=4, luz=(BLANCO, 5, 6, 0.16))
        forma(im, elipse(670 + 290 * k, 712, 9, 9), ORO, 0, 7610 + k, tinta=3)
    forma(im, rrect(960, 606, 960, 26, 8), rgb("9d6239"), 0, 7615, tinta=5)
    for k, (x, c) in enumerate(((600, VERDE_O), (650, rgb("7a2f3a")), (698, rgb("c98a3a")))):
        _botella_mini(im, x, 594, 1.25, c, 7620 + 3 * k)
    for k in range(3):                                                                         # platos parados
        forma(im, elipse(800 + 56 * k, 548, 47, 47), rgb("f4efe2"), 0, 7640 + k, tinta=3.6)
        forma(im, elipse(800 + 56 * k, 548, 30, 30), rgb("8fb6d6"), 0, 7645 + k, tinta=2)
    for k in range(4):                                                                         # copas
        x = 1050 + 46 * k
        forma(im, curva([(x - 15, 520), (x + 15, 520), (x + 10, 556), (x, 562), (x - 10, 556)], 4, True), rgb("e8f1ee"), 0, 7650 + k, tinta=2.6, alfa=0.75)
        linea(im, [(x, 562), (x, 590)], 4, seed=7655 + k)
        linea(im, [(x - 12, 592), (x + 12, 592)], 4, seed=7660 + k)
    forma(im, [(1262, 540), (1352, 540), (1336, 594), (1278, 594)], rgb("d3673f"), 0, 7670, tinta=4)   # planta
    for k in range(9):
        a = -math.pi / 2 + (k - 4) * 0.30
        L = 105 - 7 * abs(k - 4)
        p = (1307 + L * math.cos(a), 540 + L * math.sin(a))
        forma(im, curva([(1307, 542), (1307 + L * 0.5 * math.cos(a - 0.16), 540 + L * 0.5 * math.sin(a - 0.16)), p,
                         (1307 + L * 0.5 * math.cos(a + 0.16), 540 + L * 0.5 * math.sin(a + 0.16))], 4, True), VERDE if k % 2 else VERDE * 1.15, 0,
              7672 + k, tinta=2.8)


def _guirnalda(im, t):
    """Cable con focos de colores que prenden por turnos. Ancla (960, 200)."""
    x = np.linspace(-40, W + 40, 60)
    sag = 70 * (1 - np.cos((x / W * 4 % 1) * 2 * math.pi)) / 2
    linea(im, np.stack([x, 170 + sag], 1), 5, VERDE_O, 7700, t, amp=0.6, punta=False)
    cols = [rgb("ffcf5c"), rgb("ff7a5c"), rgb("8fd6ff"), rgb("a6e37c")]
    for k in range(17):
        xx = 40 + k * 115
        yy = 170 + 70 * (1 - math.cos((xx / W * 4 % 1) * 2 * math.pi)) / 2
        on = 0.55 + 0.45 * math.sin(t * 37 + k * 2.1)
        c = cols[k % 4]
        forma(im, rrect(xx, yy + 9, 13, 14, 3), VERDE_O, t, 7710 + k, tinta=2)
        forma(im, curva([(xx - 11, yy + 16), (xx + 11, yy + 16), (xx + 13, yy + 32), (xx, yy + 50), (xx - 13, yy + 32)], 4, True), c, t, 7730 + k, tinta=2.6)
        brillo(im, xx, yy + 32, 46, c, 0.30 + 0.45 * on)


def _lampara(im, t):
    """Lámpara colgante de tela. Ancla (960, 420)."""
    linea(im, [(960, -30), (960, 250)], 7, seed=7800, t=0, punta=False)
    brillo(im, 960, 520, 330, FOCO, 0.42)
    forma(im, curva([(890, 250), (1030, 250), (1120, 410), (800, 410)], 3, True), rgb("d8583c"), 0, 7801, tinta=6,
          luz=(rgb("ffc46a"), 0, 26, 0.8), sombra=(rgb("8f2e22"), -14, 0, 0.45))
    for k in range(5):
        u = (k + 0.5) / 5
        linea(im, [(890 + 140 * u, 256), (800 + 320 * u, 404)], 2.6, seed=7803 + k, t=0, alfa=0.45)
    forma(im, elipse(960, 414, 152, 15), rgb("fff0b8"), 0, 7810, tinta=4)
    brillo(im, 960, 420, 130, FOCO, 0.75)


def _silla(im, t):
    """Respaldo de silla visto desde el frente. Ancla (960, 900) = base."""
    for d in (-1, 1):
        forma(im, cinta(curva([(960 + d * 120, 900), (960 + d * 126, 640), (960 + d * 112, 470)], 6), 30, 26), rgb("5f3a24"), 0, 7850 + d, tinta=5)
    for k in range(3):
        forma(im, curva([(850, 520 + 92 * k), (960, 500 + 92 * k), (1070, 520 + 92 * k), (1070, 566 + 92 * k), (960, 548 + 92 * k), (850, 566 + 92 * k)], 4, True),
              rgb("7a4a2c"), 0, 7855 + k, tinta=4.5, luz=(BLANCO, 0, 7, 0.15))


def _mesa_fiesta(im, t, camino=True):
    """Tablero de madera con camino de mesa bordado (hoja acostada: ocupa todo el cuadro)."""
    c = rgb("b8743f")
    _base(im, c)
    for k in range(9):
        y = 60 + 120 * k
        lavado(im, [(0, y - 60), (W, y - 60), (W, y + 60), (0, y + 60)], c * (0.86 + 0.08 * (k % 3)), 0.55, 7900 + k, humedo=6)
        linea(im, [(-10, y + 60), (W + 10, y + 58)], 4, MADERA_O, 7910 + k, alfa=0.75, punta=False)
        rg = np.random.default_rng(7920 + k)
        for j in range(7):
            x = rg.uniform(0, W)
            linea(im, curva([(x, y - 20 + 9 * j - 14), (x + 130, y - 26 + 9 * j - 14), (x + 270, y - 20 + 9 * j - 14)], 6), 2.2, MADERA_O, 7930 + 9 * k + j, alfa=0.35)
    for x0 in ((960,) if camino else ()):                                                                          # camino de mesa
        forma(im, rrect(x0, 540, 760, H + 80, 2), rgb("f3e6cf"), 0, 7990, tinta=5, sombra=(rgb("c9ab86"), 16, 0, 0.6))
        for d in (-1, 1):
            forma(im, rrect(x0 + d * 318, 540, 62, H + 80, 2), ROJO, 0, 7991 + d, tinta=3.5)
            for k in range(15):
                y = 20 + 76 * k
                forma(im, [(x0 + d * 318, y - 24), (x0 + d * 318 + 20, y), (x0 + d * 318, y + 24), (x0 + d * 318 - 20, y)], ORO, 0, 8000 + k + 20 * d, tinta=2)


def _vela(im, t):
    """Vela en platito, con llama. Ancla (960, 800) = base."""
    forma(im, elipse(960, 790, 92, 17), rgb("c9a14a"), t, 8100, tinta=4.5, luz=(BLANCO, 0, 5, 0.4))
    forma(im, rrect(960, 690, 66, 190, 10), rgb("f6ead2"), t, 8101, tinta=4.5, sombra=(rgb("d9b98c"), 12, 0, 0.6))
    forma(im, curva([(929, 606), (929, 660), (938, 668), (944, 632), (962, 610)], 4, True), rgb("fffaf0"), t, 8102, tinta=2.4)
    linea(im, [(960, 596), (961, 574)], 5, seed=8103, t=t)
    w = 5 * math.sin(t * 21)
    brillo(im, 960, 540, 150, FOCO, 0.55)
    forma(im, curva([(944, 566), (946, 536), (960 + w, 490), (975, 536), (976, 566), (960, 580)], 6, True), rgb("ffb13c"), t, 8104, tinta=3, amp=2.2)
    forma(im, curva([(952, 566), (955, 544), (960 + w * 0.5, 522), (967, 544), (968, 566), (960, 574)], 5, True), rgb("fff0a8"), t, 8105, tinta=0, amp=1.6)


def _frutero(im, t):
    """Frutero con uvas, manzanas y mandarinas. Ancla (960, 820) = base."""
    forma(im, curva([(890, 820), (1030, 820), (1004, 786), (916, 786)], 3, True), rgb("4f86a8"), 0, 8200, tinta=5)
    for k, (x, y, r, c) in enumerate(((880, 668, 52, ROJO), (978, 648, 56, rgb("e98a2e")), (1066, 676, 50, rgb("8fae3e")), (928, 624, 46, rgb("e98a2e")))):
        forma(im, elipse(x, y, r, r * 0.95), c, 0, 8205 + k, tinta=4.5, sombra=(c * 0.6, 11, 9, 0.55), luz=(BLANCO, -9, -9, 0.4))
        linea(im, [(x + 2, y - r * 0.8), (x + 8, y - r * 1.12)], 5, seed=8212 + k)
    for k in range(16):                                                                         # uvas que cuelgan
        f = int((math.sqrt(8 * k + 1) - 1) / 2)
        c = k - f * (f + 1) / 2
        x, y = 1094 + 27 * (c - f / 2), 780 - 28 * f + 14
        if f < 5:
            forma(im, elipse(x, y - 14, 17, 17), rgb("7d4a8a"), 0, 8220 + k, tinta=3, luz=(BLANCO, -4, -4, 0.45))
    forma(im, curva([(800, 690), (1120, 690), (1082, 760), (1004, 794), (916, 794), (838, 760)], 6, True), rgb("5b97ba"), 0, 8250, tinta=6,
          sombra=(rgb("355f7c"), 0, -14, 0.55), luz=(BLANCO, 8, 10, 0.3))
    for k in range(6):
        forma(im, elipse(860 + 40 * k, 730, 11, 11), BLANCO, 0, 8252 + k, tinta=2.4)


def _plato(im, t):
    """Plato de galletas y turrón visto de 3/4. Ancla (960, 800)."""
    forma(im, elipse(960, 770, 190, 40), rgb("f6f0e2"), 0, 8300, tinta=5, sombra=(rgb("c8b89c"), 0, -9, 0.5))
    forma(im, elipse(960, 764, 140, 26), rgb("e9ddc6"), 0, 8301, tinta=2.6)
    for k, (x, y) in enumerate(((880, 748), (948, 758), (1020, 750), (914, 720), (986, 722), (950, 694))):
        forma(im, elipse(x, y, 47, 23), rgb("cf8f4a"), 0, 8305 + k, tinta=4, sombra=(rgb("8f5a28"), 0, -7, 0.5))
        for j in range(4):
            forma(im, elipse(x - 22 + 15 * j, y - 4 + 5 * (j % 2), 4, 3), rgb("5a3420"), 0, 8320 + 5 * k + j, tinta=0)


def _nochebuena(im, t):
    """Flor de nochebuena en maceta con moño. Ancla (960, 860) = base."""
    forma(im, [(868, 700), (1052, 700), (1024, 860), (896, 860)], rgb("d6a13a"), 0, 8400, tinta=6, sombra=(rgb("8c6320"), 18, 0, 0.5))
    forma(im, rrect(960, 704, 208, 34, 8), rgb("e6b54e"), 0, 8401, tinta=5)
    for (cx, cy, r, sd) in ((850, 610, 105, 0), (1072, 604, 108, 40), (960, 540, 128, 80)):
        for k in range(8):
            a = k / 8 * 6.283 + sd
            forma(im, curva([(cx, cy), (cx + r * 0.6 * math.cos(a - 0.3), cy + r * 0.52 * math.sin(a - 0.3)), (cx + r * 1.15 * math.cos(a), cy + r * math.sin(a)),
                             (cx + r * 0.6 * math.cos(a + 0.3), cy + r * 0.52 * math.sin(a + 0.3))], 4, True), VERDE, 0, 8410 + sd + k, tinta=3.6)
        for k in range(7):
            a = k / 7 * 6.283 + sd + 0.4
            q = r * 0.86
            forma(im, curva([(cx, cy), (cx + q * 0.55 * math.cos(a - 0.36), cy + q * 0.5 * math.sin(a - 0.36)), (cx + q * math.cos(a), cy + q * 0.9 * math.sin(a)),
                             (cx + q * 0.55 * math.cos(a + 0.36), cy + q * 0.5 * math.sin(a + 0.36))], 4, True), rgb("d8392f") if k % 2 else rgb("e8503f"), 0,
                  8420 + sd + k, tinta=3.4)
        for k in range(5):
            forma(im, elipse(cx + 9 * math.cos(k * 1.256), cy + 9 * math.sin(k * 1.256), 6.5, 6.5), ORO, 0, 8432 + sd + k, tinta=2)


def _rama(im, t):
    """Primer plano: rama de pino con esferas (se ve borrosa, enmarca). Ancla (960, 540)."""
    for k in range(3):
        a0 = -0.5 + 0.42 * k
        p0 = np.array([500, 640])
        p1 = p0 + 760 * np.array([math.cos(a0), math.sin(a0)])
        linea(im, [p0, p1], 14, MADERA_O, 8500 + k)
        for j in range(26):
            u = j / 26
            q = p0 + (p1 - p0) * u
            for d in (-1, 1):
                b = a0 + d * 0.75
                L = 118 * (1 - 0.55 * u)
                linea(im, [q, q + L * np.array([math.cos(b), math.sin(b)])], 9, VERDE if (j + k) % 2 else VERDE_O, 8510 + 60 * k + 2 * j + (d > 0))
    for k, (x, y, c) in enumerate(((760, 730, ROJO), (930, 560, ORO), (1010, 800, rgb("4f86a8")))):
        forma(im, elipse(x, y, 58, 58), c, 0, 8700 + k, tinta=6, luz=(BLANCO, -12, -12, 0.6), sombra=(c * 0.5, 14, 12, 0.6))


def _mota(col):
    def f(im, t):
        brillo(im, 960, 540, 26, col, 0.55)
        brillo(im, 960, 540, 11, col, 0.6)
    return f


# ---- bodega
def _bodega_pared(im, t):
    c = rgb("a98a6a")
    _base(im, c)
    rg = np.random.default_rng(9000)
    for j in range(16):
        x = -60 + (j % 2) * 50
        k = 0
        while x < W + 60:
            w = rg.uniform(90, 150)
            q = c * rg.uniform(0.78, 1.12) * np.array([1.0, rg.uniform(0.95, 1.02), rg.uniform(0.9, 1.0)], np.float32)
            forma(im, rrect(x + w / 2, 36 + 70 * j, w - 5, 64, 14), q, 0, 9001 + 40 * j + k, tinta=2.6, amp=2.2)
            x += w
            k += 1
    for k, x in enumerate((420, 960, 1500)):                                                   # arcos con barricas al fondo
        arco = [(x - 190, 760), (x - 190, 380)] + [(x + 190 * math.cos(a), 380 + 170 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 16)] + [(x + 190, 760)]
        forma(im, np.array(arco, np.float32), rgb("4a3428"), 0, 9700 + k, tinta=9)
        for (dx, dy) in ((-92, 690), (92, 690), (0, 560)):
            forma(im, elipse(x + dx, dy, 86, 78), rgb("8d5a34"), 0, 9710 + k * 4 + int(dx), tinta=5, sombra=(MADERA_O, 14, 12, 0.6))
            forma(im, elipse(x + dx, dy, 60, 54), rgb("a26c40"), 0, 9730 + k * 4 + int(dx), tinta=3)
            forma(im, elipse(x + dx, dy + 24, 7, 7), TINTA, 0, 9750 + k, tinta=0)
        for a in np.linspace(math.pi, 2 * math.pi, 9):
            forma(im, rrect(x + 212 * math.cos(a), 380 + 192 * math.sin(a), 58, 46, 6, a + math.pi / 2), rgb("c0a07c"), 0, 9760 + int(a * 40) + k, tinta=4)


def _bodega_suelo(im, t):
    c = rgb("8c7257")
    _base(im, c)
    rg = np.random.default_rng(9100)
    for j in range(9):
        for i in range(13):
            x, y = i * 160 + (j % 2) * 80 - 20, 60 + 122 * j
            forma(im, rrect(x, y, 150, 112, 26), c * rg.uniform(0.82, 1.14), 0, 9101 + 20 * j + i, tinta=3.4, amp=2.6)


def _pupitre(im, t):
    """Caballete de botellas boca abajo. Ancla (960, 880) = base."""
    forma(im, [(720, 880), (790, 420), (1130, 420), (1200, 880)], rgb("8a5733"), 0, 9200, tinta=6, sombra=(MADERA_O, 0, -20, 0.45))
    for f in range(4):
        for c in range(5):
            u = f / 4
            x = 960 + (c - 2) * (62 + 18 * u)
            y = 470 + 108 * f
            forma(im, elipse(x, y, 24, 20), TINTA * 1.6, 0, 9210 + 6 * f + c, tinta=3)
            forma(im, elipse(x, y - 5, 21, 21), VERDE_O, 0, 9240 + 6 * f + c, tinta=3.6, luz=(BLANCO, -5, -5, 0.45))
            forma(im, elipse(x, y - 5, 9, 9), VERDE_O * 0.6, 0, 9270 + 6 * f + c, tinta=2)


def _barrica(im, t):
    """Barrica parada. Ancla (960, 880) = base."""
    forma(im, curva([(800, 880), (770, 720), (800, 560), (1120, 560), (1150, 720), (1120, 880)], 6, True), rgb("9a6238"), 0, 9300, tinta=7,
          sombra=(MADERA_O, 34, 0, 0.6), luz=(BLANCO, -14, 6, 0.16))
    for k in range(5):
        x = 850 + 55 * k
        linea(im, curva([(x, 566), (960 + (x - 960) * 1.18, 720), (x, 876)], 6), 3, seed=9302 + k, alfa=0.6)
    for y, w in ((620, 352), (820, 352)):
        forma(im, rrect(960, y, w + 8, 30, 6), rgb("6d7076"), 0, 9310 + int(y), tinta=4, luz=(BLANCO, 0, 7, 0.3))
    forma(im, elipse(960, 562, 161, 30), rgb("b57c4c"), 0, 9320, tinta=5)


# ---- cocina
def _cocina_pared(im, t):
    c = rgb("f2dcae")
    _base(im, c)
    lavado(im, mancha_pts(700, 380, 520, 95, 0.2, ry=300), rgb("fff2cf") * 1.1, 0.5, 95, humedo=40)
    for j in range(6):                                                                         # talavera
        for i in range(24):
            x, y = 40 + 80 * i, 470 + 80 * j
            k = (i + j) % 2
            forma(im, rrect(x, y, 76, 76, 4), rgb("fbf6e8") if k else rgb("dcebf0"), 0, 9400 + 30 * j + i, tinta=2.2, amp=0.6)
            if k:
                for q in range(4):
                    a = q * math.pi / 2 + math.pi / 4
                    lavado(im, elipse(x + 17 * math.cos(a), y + 17 * math.sin(a), 13, 7, a), rgb("2f68ae"), 0.85, 9600 + q + i, humedo=3)
                lavado(im, elipse(x, y, 6, 6), rgb("e0a030"), 0.9, 9610)
            else:
                lavado(im, elipse(x, y, 20, 20), rgb("6fa7c9"), 0.6, 9620 + i, humedo=4)
    forma(im, rrect(960, 420, W + 60, 22, 4), rgb("3f78b5"), 0, 9660, tinta=4)
    _ventana(im, 700, 250, 300, 250, 9670, noche=False)
    # repisa con frascos
    forma(im, rrect(1180, 380, 400, 22, 5), MADERA, 0, 9680, tinta=5)
    for k, c2 in enumerate((rgb("d86a3a"), rgb("e9c04c"), rgb("7fa85a"), rgb("b8543f"), rgb("c9a27a"))):
        x = 1030 + 74 * k
        forma(im, rrect(x, 328, 56, 76, 9), c2, 0, 9682 + k, tinta=4, luz=(BLANCO, -6, 0, 0.45))
        forma(im, rrect(x, 284, 48, 16, 4), rgb("8c6a48"), 0, 9690 + k, tinta=3.4)
        forma(im, rrect(x, 336, 36, 24, 2), BLANCO, 0, 9695 + k, tinta=2)


def _estufa_mueble(im, t):
    """Mueble bajo de cocina con olla y trastes. Ancla (960, 900)."""
    forma(im, rrect(960, 780, 1100, 250, 10), rgb("4f93a0"), 0, 9800, tinta=6, sombra=(rgb("2b5f6b"), 0, -18, 0.5))
    for k in range(4):
        forma(im, rrect(555 + 270 * k, 790, 236, 190, 8), rgb("63a9b4"), 0, 9801 + k, tinta=4, luz=(BLANCO, 5, 6, 0.2))
        forma(im, elipse(555 + 270 * k, 722, 9, 9), ORO, 0, 9806 + k, tinta=3)
    forma(im, rrect(960, 646, 1160, 30, 6), rgb("e7d3ae"), 0, 9810, tinta=5)
    forma(im, curva([(660, 630), (650, 540), (840, 540), (830, 630)], 3, True), rgb("c4452f"), 0, 9812, tinta=5, luz=(BLANCO, -10, 4, 0.4))
    forma(im, elipse(745, 536, 108, 17), rgb("d9583f"), 0, 9813, tinta=5)
    forma(im, elipse(745, 516, 15, 11), TINTA * 1.5, 0, 9814, tinta=3)
    for k in range(5):
        x = 1180 + 22 * k
        linea(im, curva([(1224, 560), (x, 500), (x - 8 + 5 * k, 448)], 5), 8, (MADERA, rgb("8a8f98"), MADERA_O)[k % 3], 9820 + k)
    forma(im, [(1180, 545), (1268, 545), (1258, 631), (1190, 631)], rgb("f0e6d2"), 0, 9830, tinta=5, sombra=(rgb("c8b491"), 10, 0, 0.5))


def _refri(im, t):
    """Refrigerador redondeado de los de antes, con imanes. Ancla (960, 960) = base."""
    forma(im, rrect(960, 560, 400, 800, 56), rgb("9ad1c4"), 0, 9900, tinta=8, sombra=(rgb("5c9b8e"), 26, 0, 0.55), luz=(BLANCO, -16, 10, 0.35))
    linea(im, [(766, 380), (1154, 380)], 6, seed=9901, punta=False)
    for y, h in ((310, 90), (490, 150)):
        forma(im, rrect(810, y, 20, h, 9), rgb("dfe3e4"), 0, 9902 + int(y), tinta=4)
    for k, (x, y, c) in enumerate(((960, 460, ROJO), (1040, 500, ORO), (1010, 590, rgb("5a8fd0")))):
        forma(im, elipse(x, y, 17, 17), c, 0, 9910 + k, tinta=3.4)
    forma(im, rrect(1060, 700, 110, 130, 3, 0.05), BLANCO, 0, 9915, tinta=3.4)
    for k in range(4):
        linea(im, [(1022, 662 + 24 * k), (1094 - 12 * k, 664 + 24 * k)], 3, seed=9916 + k, alfa=0.6)


def _mesa_cocina(im, t, camino=True):
    c = rgb("d9a866")
    _base(im, c)
    for k in range(12):
        y = 45 + 90 * k
        lavado(im, [(0, y - 45), (W, y - 45), (W, y + 45), (0, y + 45)], c * (0.88 + 0.07 * (k % 3)), 0.5, 9950 + k, humedo=6)
        linea(im, [(-10, y + 45), (W + 10, y + 43)], 3.6, rgb("8d5f34"), 9965 + k, alfa=0.7, punta=False)
    if not camino:
        return
    for i in range(14):                                                                        # mantelito a cuadros
        for j in range(8):
            if (i + j) % 2 == 0:
                lavado(im, rrect(960 + (i - 6.5) * 78, 540 + (j - 3.5) * 78, 78, 78, 1), rgb("d8503f"), 0.8, 9980 + i, humedo=2)
    linea(im, rrect(960, 540, 14 * 78, 8 * 78, 3), 5, seed=9999, cerrado=True)


# ------------------------------------------------------------ lugares
class _Lugar:
    camara = dict(apertura=6.0)
    CAMINO = False
    fondo = (0.78, 0.53, 0.24)                       # lo que asoma si la cámara mira más arriba que la pared
    dir = (-0.66, 0.72, 0.30)                          # de lado: la sombra tumbada se ve junto a la pieza, no escondida detrás

    def __init__(self, piso=230, quita=(), aire=1.0, alfa=1.0):
        self.piso, self.quita, self.aire, self.alfa = piso, set(quita), aire, alfa
        self._mk()
        rg = np.random.default_rng(5)
        self.motas = [(rg.uniform(-1500, 1500), rg.uniform(-700, piso - 40), rg.uniform(-600, 1200), rg.uniform(0.35, 1.1),
                       rg.uniform(0, 6.28), k % 2) for k in range(int(26 * aire))]
        self.HM = [D.Hoja(f"mota{self.nombre}{k}", _mota(c), hierve=False) for k, c in enumerate(self.motas_col)]

    def _aire(self, t):
        L = []
        for (x, y, z, s, f, k) in self.motas:
            L.append(self.HM[k].en(x + 60 * math.sin(t * 0.35 + f), y - 26 * math.sin(t * 0.5 + 2 * f), z, s,
                                   alfa=self.alfa * (0.35 + 0.35 * math.sin(t * 1.3 + 3 * f)), sombra=0, luz=False))
        return L

    def _extiende(self):
        """Pared y suelo repetidos a los lados y hacia la cámara: al girar nunca se ve dónde se acaba el cuarto (lo que cae fuera
        de cuadro no cuesta)."""
        L, a, Y = [], self.alfa, self.piso
        y, z, e = self.PARED
        for k in (-1, 1):
            L.append(self.h["pared"].en(k * (W - 6) * e, y, z, e, sombra=0, alfa=a, orden=-3))
        z, e = self.SUELO
        s = self.h.get("lisa") or self.h["suelo"]
        for i in (-1, 0, 1):
            for j in (0, 1):
                if i or j:
                    h = self.h["mesa"] if (i == 0 and self.CAMINO) else s
                    L.append(h.en(i * (W - 6) * e, Y, z - j * (H - 6) * e, e, rx=-90, sombra=0, alfa=a, orden=-1))
        return L

    def poses(self, t):
        return self._extiende() + [p for n, p in self._poses(t) if n not in self.quita] + self._aire(t)

    def luz(self, t, focos=(), **kw):
        k = dict(dir=self.dir, amb=self.amb, dif=0.30, sombra=0.5, focos=list(self.focos(t)) + list(focos))
        k.update(kw)
        return D.Luz(**k)


class Comedor(_Lugar):
    """Comedor de fiesta de noche: tapiz, ventana con el pueblo, guirnalda que parpadea, lámpara, mesa con camino bordado."""
    nombre, amb = "comedor", 0.80
    PARED, SUELO, CAMINO = (-20, 1700, 2.9), (150, 2.15), True
    motas_col = (np.array([1.0, 0.80, 0.42], np.float32), np.array([1.0, 0.62, 0.40], np.float32))

    def _mk(self):
        h = lambda n, f, ax=960, ay=540, hv=False: D.Hoja("comedor_" + n, f, (ax, ay), hierve=hv)
        self.h = dict(pared=h("pared", _comedor_pared), aparador=h("aparador", _aparador, 960, 900), guir=h("guir", _guirnalda, 960, 200, True),
                      lamp=h("lamp", _lampara, 960, 420), silla=h("silla", _silla, 960, 900), mesa=h("mesa", _mesa_fiesta),
                      lisa=h("lisa", lambda im, t: _mesa_fiesta(im, t, False)),
                      vela=h("vela", _vela, 960, 806, True), fruta=h("fruta", _frutero, 960, 818), plato=h("plato", _plato, 960, 806),
                      flor=h("flor", _nochebuena, 960, 858), rama=h("rama", _rama))

    def focos(self, t):
        p = 0.9 + 0.1 * math.sin(t * 17)
        return [((620, -330, 620), (1.0, 0.62, 0.26), 0.42, 900), ((-640, self.piso - 200, 330), (1.0, 0.55, 0.2), 0.36 * p, 460)]

    def _poses(self, t):
        h, Y, a = self.h, self.piso, self.alfa
        bal = 1.6 * math.sin(t * 0.9)
        return [("pared", h["pared"].en(0, -20, 1700, 2.9, sombra=0, alfa=a, orden=-3)),
                ("aparador", h["aparador"].en(330, Y + 420, 1560, 1.55, sombra=30, alfa=a, orden=-2)),
                ("silla", h["silla"].en(-560, Y + 300, 1320, 1.35, sombra=30, alfa=a, orden=-2)),
                ("silla2", h["silla"].en(480, Y + 300, 1330, 1.35, sombra=30, alfa=a, orden=-2)),
                ("mesa", h["mesa"].en(0, Y, 150, 2.15, rx=-90, sombra=0, alfa=a, orden=-1)),
                ("guir", h["guir"].en(0, -640, 1050, 1.75, rz=0.4 * math.sin(t * 0.7), sombra=0, luz=False, alfa=a)),
                ("lamp", h["lamp"].en(680, -430, 640, 1.0, rz=bal, sombra=0, luz=False, alfa=a)),
                ("vela", h["vela"].en(-640, Y, 330, 0.95, piso=Y, brilla=0.5, alfa=a)),
                ("vela2", h["vela"].en(-830, Y, 520, 0.72, piso=Y, brilla=0.5, alfa=a)),
                ("fruta", h["fruta"].en(690, Y, 420, 1.0, piso=Y, alfa=a)),
                ("plato", h["plato"].en(-610, Y, -40, 0.8, piso=Y, alfa=a)),
                ("flor", h["flor"].en(-1010, Y, 760, 1.05, piso=Y, alfa=a)),
                ("rama", h["rama"].en(-820, 330, -640, 0.62, rz=-18 + bal, sombra=0, alfa=a, orden=3)),
                ("rama2", h["rama"].en(800, -400, -640, 0.60, rz=165 - bal, sombra=0, alfa=a, orden=3))]


class Bodega(_Lugar):
    """Bodega de piedra: arcos con barricas, caballetes de botellas, velas. Oscura y tibia."""
    nombre, amb = "bodega", 0.66
    fondo = (0.30, 0.24, 0.18)
    PARED, SUELO = (-160, 1500, 2.6), (200, 2.2)
    motas_col = (np.array([1.0, 0.72, 0.36], np.float32), np.array([0.9, 0.8, 0.6], np.float32))

    def _mk(self):
        h = lambda n, f, ax=960, ay=540, hv=False: D.Hoja("bodega_" + n, f, (ax, ay), hierve=hv)
        self.h = dict(pared=h("pared", _bodega_pared), suelo=h("suelo", _bodega_suelo), pup=h("pup", _pupitre, 960, 880),
                      barr=h("barr", _barrica, 960, 880), vela=h("vela", _vela, 960, 806, True))

    def focos(self, t):
        p = 0.88 + 0.12 * math.sin(t * 19) * math.sin(t * 7.3)
        return [((-560, -120, 420), (1.0, 0.6, 0.25), 0.8 * p, 760), ((640, -100, 300), (1.0, 0.6, 0.25), 0.7 * p, 700)]

    def _poses(self, t):
        h, Y, a = self.h, self.piso, self.alfa
        return [("pared", h["pared"].en(0, -160, 1500, 2.6, sombra=0, alfa=a, orden=-3)),
                ("suelo", h["suelo"].en(0, Y, 200, 2.2, rx=-90, sombra=0, alfa=a, orden=-1)),
                ("pup", h["pup"].en(-880, Y, 820, 1.25, ry=22, piso=Y, alfa=a)),
                ("pup2", h["pup"].en(920, Y, 880, 1.25, ry=-22, piso=Y, alfa=a)),
                ("barr", h["barr"].en(-600, Y, 400, 0.85, piso=Y, alfa=a)),
                ("vela", h["vela"].en(-600, Y - 268, 400, 0.6, piso=Y - 268, brilla=0.6, alfa=a)),
                ("barr2", h["barr"].en(690, Y, 330, 0.95, piso=Y, alfa=a)),
                ("vela2", h["vela"].en(690, Y - 300, 330, 0.62, piso=Y - 300, brilla=0.6, alfa=a))]


class Cocina(_Lugar):
    """Cocina de día: talavera, ventana al cerro, repisa con frascos, mueble con olla, refrigerador de los de antes."""
    nombre, amb = "cocina", 0.86
    fondo = (0.86, 0.80, 0.66)
    PARED, SUELO = (40, 1700, 2.9), (150, 2.15)
    motas_col = (np.array([1.0, 0.95, 0.75], np.float32), np.array([1.0, 0.9, 0.6], np.float32))

    def _mk(self):
        h = lambda n, f, ax=960, ay=540, hv=False: D.Hoja("cocina_" + n, f, (ax, ay), hierve=hv)
        self.h = dict(pared=h("pared", _cocina_pared), mueble=h("mueble", _estufa_mueble, 960, 900), refri=h("refri", _refri, 960, 960),
                      mesa=h("mesa", _mesa_cocina),
                      lisa=h("lisa", lambda im, t: _mesa_cocina(im, t, False)), fruta=h("fruta", _frutero, 960, 818), plato=h("plato", _plato, 960, 806))

    def focos(self, t):
        return [((-500, -420, 900), (1.0, 0.92, 0.7), 0.25, 1200)]

    def _poses(self, t):
        h, Y, a = self.h, self.piso, self.alfa
        return [("pared", h["pared"].en(0, 40, 1700, 2.9, sombra=0, alfa=a, orden=-3)),
                ("mueble", h["mueble"].en(-260, Y + 420, 1500, 1.5, sombra=30, alfa=a, orden=-2)),
                ("refri", h["refri"].en(1130, Y + 420, 1300, 1.5, ry=-14, sombra=60, grosor=60, alfa=a, orden=-2)),
                ("mesa", h["mesa"].en(0, Y, 150, 2.15, rx=-90, sombra=0, alfa=a, orden=-1)),
                ("fruta", h["fruta"].en(-800, Y, 520, 1.0, piso=Y, alfa=a)),
                ("plato", h["plato"].en(760, Y, 380, 0.85, piso=Y, alfa=a))]
