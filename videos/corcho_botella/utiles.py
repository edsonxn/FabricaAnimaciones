# -*- coding: utf-8 -*-
"""Atajos de dirección 2.5D de este video + utilería propia (segunda tanda de hojas: `U`)."""
import math
import os

import cv2
import numpy as np

import acuarela25d as D
import ambientes25d as A
import piezas_corcho as P
from acuarela import H, TINTA, W, cinta, clamp, curva, e_back, e_in, e_out, elipse, lerp, pr, rgb, rrect, suave, terminar, tr
from personajes import BLANCO, ROSA
from piezas_corcho import (AZUL, CX, GAS, HIELO, HO, ORO, ORO_O, PLATA, PLATA_O, ROJO, SIDRA, VID, VID_O, H1, _h, _ojos, adulto, botella, brillo, forma,
                           lavado, letra, linea, mano, placa, rotulo, tarjeta_h)
from utileria import flecha, manometro, termometro

Y0 = 230                                   # altura de la mesa en los tres lugares
VERDE = rgb("3f9a58")
AZUL_T = rgb("2f63b0")                     # azul que se lee sobre blanco
TINTA2 = rgb("33304a")


def ap(t, a, d=0.42, b=None, ds=0.3, k=1.6):
    """0 → 1 con rebote al entrar en `a`; si hay `b`, se encoge para salir justo en `b`."""
    e = e_back(pr(t, a, a + d), k)
    if b is not None:
        e *= 1 - e_in(pr(t, b - ds, b))
    return max(0.0, e)


def en(t, a, b=None, d=0.35):
    """0 → 1 suave entre a y a + d, y de vuelta a 0 en b."""
    e = suave(pr(t, a, a + d))
    return e if b is None else e * (1 - suave(pr(t, b - d, b)))


def pulso(t, a, d=0.5):
    u = pr(t, a, a + d)
    return math.sin(u * math.pi) if 0 < u < 1 else 0.0


def cam(t, claves, lugar, sac=0.0):
    c = D.camara_claves(t, claves, **lugar.camara)
    q = np.array([math.sin(t * 0.9) * 9, math.cos(t * 0.7) * 6, 0.0])      # nunca está muerta: respira
    if sac > 0.4:
        q = q + (sac * math.sin(t * 91), sac * math.cos(t * 73), 0)
    return D.Camara(c.pos + q, c.mira, c.lente, **lugar.camara)


def parado(h, x, z, esc, t=0, y=Y0, **k):
    """Pieza de pie sobre la mesa (su ancla es la base)."""
    return h.en(x, y, z, esc, piso=y, **k)


def _persona(nombre, x, y, s, fn, base=(960, 1000)):
    return D.Hoja(nombre, fn, base, viva=True, caja=(250, 0, 1670, 1080))


# ------------------------------------------------------------ más hojas
def _taza(im, t):
    forma(im, elipse(CX, 906, 190, 34), rgb("eef3f6"), t, 1000, tinta=6, sombra=(PLATA_O, 0, -8, 0.4))
    linea(im, curva([(CX + 118, 740), (CX + 196, 742), (CX + 190, 822), (CX + 104, 834)], 7), 24, seed=1001, t=t)
    linea(im, curva([(CX + 118, 740), (CX + 194, 743), (CX + 188, 820), (CX + 104, 833)], 7), 13, ROJO, 1002, t)
    forma(im, curva([(CX - 134, 690), (CX - 122, 800), (CX - 78, 892), (CX + 78, 892), (CX + 122, 800), (CX + 134, 690)], 6, True), ROJO, t, 1003, tinta=6.5,
          sombra=(ROJO * 0.6, 24, 0, 0.5), luz=(BLANCO, -14, 6, 0.3))
    forma(im, elipse(CX, 692, 134, 32), BLANCO, t, 1004, tinta=5.5)
    forma(im, elipse(CX, 698, 116, 24), rgb("5a3320"), t, 1005, tinta=3, luz=(rgb("a87048"), 0, 9, 0.6))


def _tanque(im, t):
    forma(im, rrect(CX, 640, 230, 620, 96), rgb("6fa8c9"), t, 1010, tinta=7, sombra=(rgb("3d6d8c"), 34, 0, 0.55), luz=(BLANCO, -20, 6, 0.35))
    forma(im, rrect(CX, 962, 250, 38, 10), rgb("3d6d8c"), t, 1011, tinta=5.5)
    forma(im, rrect(CX, 300, 70, 70, 10), PLATA, t, 1012, tinta=5)
    forma(im, elipse(CX, 258, 66, 20), ROJO, t, 1013, tinta=5)
    forma(im, rrect(CX, 650, 200, 150, 18), BLANCO, t, 1014, tinta=5)
    rotulo(im, "GAS", CX, 654, 96, AZUL_T, t, 1015, tinta=False)


def _bot_gas(im, t):
    """Botella de vidrio llena de puro gas azul con carita."""
    forma(im, P.perfil(), rgb("d8ecf5"), t, 1020, tinta=0, alfa=0.7)
    forma(im, P.perfil(14, y0=215), GAS, t, 1021, tinta=0, alfa=0.92, sombra=(AZUL, 20, -10, 0.4), luz=(BLANCO, -16, 10, 0.5))
    linea(im, P.perfil(), 6, TINTA, 1022, t, cerrado=True, punta=False)
    _ojos(im, "feliz", [(CX - 34, 720), (CX + 34, 720)], 0, 1.7, t, 1023, 1.0)
    linea(im, curva([(CX - 22, 768), (CX, 784), (CX + 22, 768)], 5), 6, seed=1025, t=t)
    linea(im, curva([(CX - 104, 600), (CX - 112, 720), (CX - 110, 900)], 6), 9, BLANCO, 1026, t, alfa=0.8)


def _pesa(im, t):
    """Pesa de hierro de 10 kg. Ancla (960, 720) = donde se apoya."""
    linea(im, curva([(CX - 54, 420), (CX - 62, 330), (CX + 62, 330), (CX + 54, 420)], 8), 40, seed=1030, t=t)
    linea(im, curva([(CX - 54, 420), (CX - 62, 332), (CX + 62, 332), (CX + 54, 420)], 8), 25, rgb("767b88"), 1031, t)
    forma(im, np.array([(CX - 118, 410), (CX + 118, 410), (CX + 168, 720), (CX - 168, 720)], np.float32), rgb("5b606d"), t, 1032, tinta=7.5,
          sombra=(rgb("33363f"), 30, 0, 0.55), luz=(BLANCO, -16, 10, 0.28))
    rotulo(im, "+10 KG", CX, 580, 82, BLANCO, t, 1033)


def _trozo(k):
    def f(im, t):
        rg = np.random.default_rng(90 + k)
        n = 4 + k % 2
        a = np.sort(rg.uniform(0, 6.28, n)) if k else np.array([0.3, 2.1, 3.6, 5.1])
        r = rg.uniform(46, 104, n)
        p = np.stack([CX + r * np.cos(a), 540 + r * np.sin(a)], 1)
        forma(im, p, VID, t, 1040 + k, tinta=5.5, sombra=(VID_O, 10, 8, 0.5), luz=(BLANCO, -9, -8, 0.6))
    return f


def _boom(col, col2, n, seed):
    """Estallido de tebeo (estrella de puntas redondeadas)."""
    def f(im, t):
        rg = np.random.default_rng(seed)
        for q, c in ((1.0, col), (0.64, col2)):
            p = []
            for k in range(2 * n):
                a = k * math.pi / n
                r = (rg.uniform(300, 390) if k % 2 == 0 else rg.uniform(185, 225)) * q
                p.append((CX + r * math.cos(a) * 1.15, 540 + r * math.sin(a)))
            forma(im, np.array(p, np.float32), c, t, seed + int(q * 10), tinta=8 if q == 1 else 0, luz=(BLANCO, -12, -12, 0.3))
    return f


def _goma(im, t, cara="feliz"):
    """La goma bicolor de los comentarios. 200×110 → pintada en grande."""
    s = 2.4
    y = 540

    def T(p):
        return np.asarray(p, np.float32) * s + (CX, y)
    forma(im, T(rrect(0, 0, 200, 110, 22)), rgb("e8705f"), t, 1060, tinta=4 * s, sombra=(rgb("b04438"), 0, 30, 0.5), luz=(BLANCO, -20, -30, 0.3))
    q = rrect(0, 0, 200, 110, 22)
    q = np.array([(max(x, 24 - y * 0.18), y) for x, y in q], np.float32)
    forma(im, T(q), rgb("4f7ad0"), t, 1061, tinta=3 * s, sombra=(rgb("2f519a"), 0, 30, 0.5), luz=(BLANCO, -10, -26, 0.25))
    _ojos(im, cara, [tuple(T([(-66, -8)])[0]), tuple(T([(-16, -8)])[0])], 0, 2.6, t, 1062, 1.0)
    if cara == "triste":
        linea(im, T(curva([(-54, 28), (-41, 19), (-28, 28)], 5)), 4 * s, seed=1064, t=t)
    elif cara == "susto":
        forma(im, T(elipse(-41, 24, 7, 9)), rgb("6a2b2b"), t, 1064, tinta=2.6 * s)
    else:
        linea(im, T(curva([(-55, 18), (-41, 28), (-27, 18)], 5)), 4 * s, seed=1064, t=t)


def _butaca(im, t):
    """Butaca de cine roja. Ancla (960, 930)."""
    c, o = rgb("cf3b34"), rgb("8b1f1d")
    forma(im, rrect(CX, 470, 380, 480, 70), c, t, 1070, tinta=7.5, sombra=(o, 30, 10, 0.5), luz=(BLANCO, -18, -10, 0.25))
    for k in range(3):
        for j in range(3):
            forma(im, elipse(CX - 104 + 104 * k, 340 + 104 * j, 10, 10), o, t, 1071 + 3 * k + j, tinta=2.4)
    forma(im, rrect(CX, 740, 420, 130, 46), c, t, 1081, tinta=7.5, sombra=(o, 0, -26, 0.5), luz=(BLANCO, 0, 16, 0.3))
    for d in (-1, 1):
        forma(im, rrect(CX + d * 236, 700, 82, 250, 34), rgb("5a3a28"), t, 1083 + d, tinta=7, luz=(BLANCO, -10, -8, 0.2))
        forma(im, rrect(CX + d * 170, 868, 44, 126, 8), rgb("3b3b45"), t, 1086 + d, tinta=6)


def _cohete(im, t):
    """Cohete con su chorro de rombos. Ancla (960, 720) = la tobera."""
    for k in range(4):
        y = 772 + 74 * k + 5 * math.sin(t * 26 + k)
        w = 40 - 6 * k
        forma(im, np.array([(CX, y - 36), (CX + w, y), (CX, y + 36), (CX - w, y)], np.float32), ORO if k % 2 else rgb("ff9a3c"), t, 1090 + k, tinta=4, alfa=0.95 - 0.12 * k)
        brillo(im, CX, y, 60, rgb("ff9a3c"), 0.35)
    for d in (-1, 1):
        forma(im, np.array([(CX + d * 66, 560), (CX + d * 138, 706), (CX + d * 62, 690)], np.float32), ROJO, t, 1095 + d, tinta=6)
    forma(im, curva([(CX, 170), (CX + 58, 270), (CX + 72, 430), (CX + 66, 690), (CX - 66, 690), (CX - 72, 430), (CX - 58, 270)], 7, True), BLANCO, t, 1097, tinta=7,
          sombra=(PLATA_O, 24, 0, 0.5))
    forma(im, curva([(CX, 170), (CX + 54, 262), (CX, 280), (CX - 54, 262)], 6, True), ROJO, t, 1098, tinta=5.5)
    forma(im, elipse(CX, 400, 34, 34), HIELO, t, 1099, tinta=6, luz=(BLANCO, -6, -6, 0.6))
    forma(im, np.array([(CX - 44, 690), (CX + 44, 690), (CX + 58, 730), (CX - 58, 730)], np.float32), rgb("5b606d"), t, 1100, tinta=5.5)


def _pastel5(im, t):
    """Disco de energía: 5 % para el corcho, 95 % para el gas."""
    forma(im, elipse(CX, 540, 330, 330), GAS, t, 1110, tinta=8, sombra=(AZUL, 24, 24, 0.35), luz=(BLANCO, -20, -20, 0.4))
    a = np.linspace(-math.pi / 2 - 0.157, -math.pi / 2 + 0.157, 12)
    forma(im, np.vstack([[(CX, 540)], np.stack([CX + 372 * np.cos(a), 540 + 372 * np.sin(a)], 1)]).astype(np.float32), P.CORCHO, t, 1111, tinta=7,
          sombra=(P.CORCHO_O, 10, 0, 0.5))
    rotulo(im, "GAS", CX, 600, 150, AZUL_T, t, 1112)
    rotulo(im, "95 %", CX, 730, 92, BLANCO, t, 1113)


def _termo(im, t, k):
    """Termómetro grande con cara de escala: clave 0..24 → de +20 a −89."""
    u = k / 24.0
    c = ROJO * (1 - u) + AZUL * u
    forma(im, rrect(CX, 480, 150, 760, 75), BLANCO, t, 1120, tinta=8, sombra=(PLATA_O, 20, 0, 0.4))
    alto = 610 * (1 - 0.86 * u)
    forma(im, rrect(CX, 830 - alto / 2, 62, alto, 30), c, t, 1121, tinta=0)
    forma(im, elipse(CX, 880, 112, 112), c, t, 1122, tinta=8, luz=(BLANCO, -20, -20, 0.45))
    for j in range(8):
        linea(im, [(CX + 34, 190 + 74 * j), (CX + 66, 190 + 74 * j)], 6, seed=1123 + j, t=t)


def _hielos(im, t):
    """Cubeta de hielos. Ancla (960, 900). La botella va detrás."""
    for k, (x, y, r) in enumerate([(-150, 560, .2), (-70, 540, -.3), (20, 556, .4), (110, 540, -.1), (170, 566, .3)]):
        forma(im, tr(rrect(0, 0, 92, 84, 14), CX + x, y, 1, r), HIELO, t, 1140 + k, tinta=5, alfa=0.9, luz=(BLANCO, -10, -10, 0.8), sombra=(AZUL, 10, 10, 0.35))
    forma(im, np.array([(CX - 232, 580), (CX + 232, 580), (CX + 176, 900), (CX - 176, 900)], np.float32), PLATA, t, 1150, tinta=7.5, sombra=(PLATA_O, 36, 0, 0.6),
          luz=(BLANCO, -26, 0, 0.6))
    forma(im, rrect(CX, 580, 500, 40, 18), PLATA, t, 1151, tinta=6, luz=(BLANCO, 0, 8, 0.6))


def _trapo(im, t):
    """Trapo doblado que tapa el corcho. Ancla (960, 540)."""
    p = curva([(-150, -70), (-40, -128), (90, -108), (164, -20), (150, 120), (70, 78), (10, 150), (-60, 90), (-140, 130), (-176, 20)], 7, True) + (CX, 540)
    forma(im, p, rgb("f4f1e6"), t, 1160, tinta=7, sombra=(rgb("bcb49c"), 20, 14, 0.6))
    for k in range(3):
        linea(im, curva([(CX - 146 + 30 * k, 480 + 50 * k), (CX, 450 + 60 * k), (CX + 146 - 10 * k, 490 + 46 * k)], 6), 9, ROJO, 1161 + k, t, alfa=0.85)


def _arco(im, t):
    """Escuadra de 45°: mesa y botella inclinada. Ancla (960, 800) = vértice."""
    a = np.linspace(0, -math.pi / 4, 20)
    forma(im, np.vstack([[(CX, 800)], np.stack([CX + 640 * np.cos(a), 800 + 640 * np.sin(a)], 1)]).astype(np.float32), ORO, t, 1170, tinta=6.5, alfa=0.9,
          sombra=(ORO_O, 0, -14, 0.4))
    rotulo(im, "45°", CX + 455, 712, 150, BLANCO, t, 1171)


def _giro(im, t):
    """Flecha circular GIRA (elipse vista en escorzo)."""
    a = np.linspace(0.5, 5.6, 40)
    p = np.stack([CX + 260 * np.cos(a), 540 + 92 * np.sin(a)], 1)
    forma(im, cinta(p, 34, 34), ORO, t, 1180, tinta=7, sombra=(ORO_O, 0, -8, 0.5))
    e = p[-1]
    forma(im, np.array([e + (-26, -66), e + (66, 4), e + (-46, 40)], np.float32), ORO, t, 1182, tinta=6)


def _senal(im, t):
    """Señal de peligro con corcho. Ancla (960, 940) = pie del poste."""
    forma(im, rrect(CX, 760, 34, 380, 8), rgb("8a6a4a"), t, 1190, tinta=5.5)
    forma(im, np.array([(CX - 26, 190), (CX + 26, 190), (CX + 290, 596), (CX + 270, 634), (CX - 270, 634), (CX - 290, 596)], np.float32), ORO, t, 1191, tinta=11, sombra=(ORO_O, 0, -26, 0.4))
    rotulo(im, "¡OJO!", CX, 520, 128, ROJO, t, 1192)


def _pelo(im, t):
    """Pelusa entera (fibra vista de lejos) rizada."""
    p = curva([(CX - 420, 620), (CX - 300, 470), (CX - 120, 600), (CX + 40, 480), (CX + 220, 600), (CX + 420, 450)], 14)
    linea(im, p, 58, seed=1200, t=t)
    linea(im, p, 40, rgb("d8c3a0"), 1201, t)
    linea(im, p + (0, -4), 13, rgb("fff3d8"), 1202, t, alfa=0.8)


def _ola(im, t):
    """Superficie del líquido vista de canto, enorme."""
    x = np.linspace(-20, W + 20, 60)
    y = 540 + 10 * np.sin(x / 120 + t * 2.2) + 6 * np.sin(x / 47 - t * 3)
    forma(im, np.vstack([np.stack([x, y], 1), [(W + 20, 1100), (-20, 1100)]]).astype(np.float32), SIDRA, t, 1210, tinta=6, alfa=0.9, luz=(rgb("fff2b8"), 0, 16, 0.6))


def _gotita(im, t):
    forma(im, curva([(0, -70), (30, -10), (34, 26), (0, 54), (-34, 26), (-30, -10)], 7, True) + (CX, 540), SIDRA, t, 1220, tinta=5, luz=(BLANCO, -10, -8, 0.7))


def _calendario(im, t, k):
    forma(im, rrect(CX, 560, 380, 400, 26), BLANCO, t, 1230, tinta=7, sombra=(PLATA_O, 0, -14, 0.4))
    forma(im, rrect(CX, 400, 380, 100, 22), ROJO, t, 1231, tinta=7)
    for d in (-1, 1):
        forma(im, rrect(CX + d * 100, 356, 26, 74, 12), PLATA, t, 1232 + d, tinta=5)
    rotulo(im, "DÍA", CX, 404, 74, BLANCO, t, 1234)
    rotulo(im, str(k), CX, 600, 250, TINTA2, t, 1235 + k, tinta=False)


def _boton(im, t):
    forma(im, rrect(CX, 540, 960, 230, 70), ROJO, t, 1240, tinta=9, sombra=(ROJO * 0.62, 0, -30, 0.6), luz=(BLANCO, 0, 14, 0.25))
    rotulo(im, "SUSCRÍBETE", CX, 546, 150, BLANCO, t, 1241)


def _napoleon(im, t):
    """Bicornio para la goma de Rhinox."""
    forma(im, curva([(-300, 60), (-220, -60), (0, -190), (220, -60), (300, 60), (150, 24), (0, 12), (-150, 24)], 8, True) + (CX, 540), rgb("2f3a63"), t, 1250, tinta=8,
          luz=(BLANCO, -12, -10, 0.2))
    linea(im, curva([(CX - 280, 580), (CX - 150, 546), (CX, 534), (CX + 150, 546), (CX + 280, 580)], 7), 15, ORO, 1251, t)
    for k, c in enumerate((AZUL_T, BLANCO, ROJO)):
        forma(im, elipse(CX, 446, 52 - 17 * k, 52 - 17 * k), c, t, 1252 + k, tinta=3.5)


def _ojo(im, t, k):
    """Ojo enorme que se cierra: k = 0 abierto … 6 cerrado."""
    u = k / 6.0
    forma(im, curva([(-330, 0), (-170, -170), (170, -170), (330, 0), (170, 160), (-170, 160)], 8, True) + (CX, 540), BLANCO, t, 1260, tinta=11)
    forma(im, elipse(CX, 540, 128, 128), rgb("7a4a2a"), t, 1261, tinta=8, luz=(rgb("d89a5a"), 14, 14, 0.5))
    forma(im, elipse(CX, 540, 62, 62), TINTA, t, 1262, tinta=0)
    forma(im, elipse(CX - 34, 498, 26, 26), BLANCO, t, 1263, tinta=0)
    if u > 0:
        y = 540 - 180 + 330 * u
        forma(im, curva([(-344, 0), (-180, -190), (180, -190), (344, 0), (180, y - 540 + 26), (-180, y - 540 + 26)], 8, True) + (CX, 540), rgb("f2c39a"), t, 1264, tinta=10)
    for j in range(5):
        a = -2.35 + 0.39 * j
        linea(im, [(CX + 300 * math.cos(a), 540 + 185 * math.sin(a)), (CX + 372 * math.cos(a), 540 + 262 * math.sin(a))], 13, seed=1265 + j, t=t)


def _escarcha(im, t):
    for k in range(9):
        a = k * 0.7
        q = np.array([CX + 150 * math.cos(a) * (1 if k % 2 else 0.6), 540 + 260 * math.sin(a * 1.7)])
        for j in range(3):
            b = j * math.pi / 3 + k
            d = np.array([math.cos(b), math.sin(b)]) * (24 + 5 * (k % 4))
            linea(im, [q - d, q + d], 7, BLANCO, 1280 + 3 * k + j, t, alfa=0.95)


def _manguera(im, t):
    p = curva([(CX + 220, 645), (CX + 230, 520), (CX + 90, 400), (CX - 110, 330), (CX - 215, 350), (CX - 220, 440)], 12)
    linea(im, p, 40, seed=1300, t=t)
    linea(im, p, 26, rgb("4a4d57"), 1301, t)
    linea(im, p + (-4, -5), 7, BLANCO, 1302, t, alfa=0.5)


def _cielo(im, t):
    """Tarjeta «el cielo»."""
    forma(im, rrect(CX, 540, 700, 460, 24), rgb("fbf7ee"), t, 1310, tinta=7)
    forma(im, rrect(CX, 540, 640, 400, 10), rgb("4f9fe8"), t, 1311, tinta=4, luz=(rgb("cfeaff"), 0, 60, 0.5))
    brillo(im, CX - 190, 440, 130, ORO, 0.6)
    forma(im, elipse(CX - 190, 440, 58, 58), ORO, t, 1312, tinta=5)
    for x, y, q in ((60, 500, 1.0), (170, 610, 0.8)):
        forma(im, curva([(-110, 30), (-80, -30), (-20, -52), (40, -34), (100, 0), (96, 34), (0, 40)], 8, True) * q + (CX + x, y), BLANCO, t, 1313 + int(x), tinta=4.5)


def _manota(im, t, abre=0.0):
    """Mano adulta en grande que entra desde la derecha. Ancla (470, 540) = la palma: la manga ocupa el resto de la hoja y siempre sale del cuadro."""
    forma(im, cinta([(470 + 1500, 860), (470 + 400, 640), (470 + 70, 556)], 170, 104), P.SWEATER["tia"][0], t, 1320, tinta=9, sombra=(P.SWEATER["tia"][1], 0, -36, 0.55))
    mano(im, 470, 540, math.pi + 0.25, 3.5, t, cierra=1.0 - abre, lado=1, seed=1322)


def _bolsita(im, t):
    """Bolsita de aire dentro de la fibra (elipse de cristal)."""
    forma(im, elipse(CX, 540, 230, 52), rgb("eaf7ff"), t, 1330, tinta=5.5, alfa=0.92, luz=(BLANCO, 0, 14, 0.8), sombra=(GAS, 0, -14, 0.6))


def _tache(im, t):
    q = np.array([(-1, 0), (-3, -2), (-2, -3), (0, -1), (2, -3), (3, -2), (1, 0), (3, 2), (2, 3), (0, 1), (-2, 3), (-3, 2)], np.float32) * 56 + (CX, 540)
    forma(im, q, ROJO, t, 1340, tinta=9, sombra=(ROJO * 0.6, 12, 12, 0.5), luz=(BLANCO, -10, -10, 0.3))


U = dict(
    manguera=H1("manguera", _manguera), cielo=H1("cielo", _cielo), manota=H1("manota", _manota, 470, 540), bolsita=H1("bolsita", _bolsita), tache=H1("tache", _tache),
    taza=H1("taza", _taza, 960, 915), tanque=H1("tanque", _tanque, 960, 980), bot_gas=H1("bot_gas", _bot_gas, 960, 980), pesa=H1("pesa", _pesa, 960, 720),
    boom=H1("boom", _boom(rgb("ffd45a"), BLANCO, 11, 60)), boomr=H1("boomr", _boom(rgb("f0803c"), rgb("ffe08a"), 10, 61)), butaca=H1("butaca", _butaca, 960, 930),
    cohete=H1("cohete", _cohete, 960, 720), pastel5=H1("pastel5", _pastel5), hielos=H1("hielos", _hielos, 960, 900), trapo=H1("trapo", _trapo),
    arco=H1("arco", _arco, 960, 800), giro=H1("giro", _giro), senal=H1("senal", _senal, 960, 940), pelo=H1("pelo", _pelo), gotita=H1("gotita", _gotita),
    ola=H1("ola", _ola, viva=True), boton=H1("boton", _boton), napoleon=H1("napoleon", _napoleon), escarcha=H1("escarcha", _escarcha),
    **{f"trozo{k}": H1(f"trozo{k}", _trozo(k)) for k in range(5)},
    **{f"goma_{c}": H1("goma_" + c, (lambda c: lambda im, t: _goma(im, t, c))(c)) for c in ("feliz", "triste", "susto")},
    **{f"cal{k}": H1(f"cal{k}", (lambda k: lambda im, t: _calendario(im, t, k))(k)) for k in range(3)},
    **{f"ojo{k}": H1(f"ojo{k}", (lambda k: lambda im, t: _ojo(im, t, k))(k)) for k in range(7)},
    **{f"termo{k}": H1(f"termo{k}", (lambda k: lambda im, t: _termo(im, t, k))(k), 960, 990) for k in range(25)},
)


class Desvan(D.Hoja):
    """Hoja que se desvanece hacia arriba (chorros): sin eso se le ve el borde como si fuera una cápsula de vidrio."""

    def __init__(self, h, desde=0.0, hasta=0.55):
        self.h, self.ancla, self.nombre, self.z, self.r = h, h.ancla, "desvan_" + h.nombre, h.z, (desde, hasta)

    def en(self, x, y, z, esc=1.0, **k):
        return D.Hoja.en(self, x, y, z, esc / self.z, **k)

    def textura(self, t):
        q = self.h.textura(t)
        n = q[0].shape[0]
        g = suave_v(np.clip((np.arange(n, dtype=np.float32) / n - self.r[0]) / (self.r[1] - self.r[0]), 0, 1))[:, None, None]
        return D._Tex(q[0] * g, q[1] * g, q[2])


def suave_v(u):
    return u * u * (3 - 2 * u)


HO["chorro"] = Desvan(HO["chorro"])


def mano_h(etq, k):
    """Manómetro como hoja; k 0..20 = aguja."""
    k = int(clamp(k, 0, 20))
    return _h(("mano", etq, k), lambda: H1(f"mano_{etq}_{k}", lambda im, t: manometro(im, CX, 540, 150, t, k / 20.0, 400, etq), z=1.5))


def flecha_h(col, largo=420, ancho=60):
    return _h(("flecha", tuple(np.round(col, 2)), largo), lambda: H1(f"flecha{largo}{np.round(col, 2)}", lambda im, t: flecha(im, CX - largo / 2, 540, CX + largo / 2, 540, ancho, t, col)))


def foto(archivos, seg=None, ancho=900, pie="Liger-Belair et al. 2017 · CC BY 4.0", nombre=None):
    """Foto(s) REALES enmarcadas (varias = secuencia de cámara rápida a `seg` por cuadro, ida y pausa)."""
    archivos = [archivos] if isinstance(archivos, str) else archivos

    def mk(k):
        def f(im, t):
            src = _h(("img", archivos[k]), lambda: cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fotos", archivos[k]))[..., ::-1].astype(np.float32) / 255)
            h = int(src.shape[0] * ancho / src.shape[1])
            if h > 900:
                w, h = int(ancho * 900 / h), 900
            else:
                w = ancho
            q = cv2.resize(src, (w, h), interpolation=cv2.INTER_AREA)
            y = 540 - 30
            forma(im, rrect(CX, y + 30, max(w, 430) + 44, h + 116, 10), rgb("fbf7ee"), t, 830, tinta=6)
            im[y - h // 2:y - h // 2 + h, CX - w // 2:CX - w // 2 + w] = q
            rotulo(im, pie, CX, y + h // 2 + 40, 24, TINTA2, t, 831, tinta=False)
        return D.Hoja(f"foto_{archivos[k]}", f, hierve=False)
    return [_h(("fotoh", a), (lambda k: lambda: mk(k))(k)) for k, a in enumerate(archivos)]


def burbujas(t, n, x0, y0, z0, alto, seed=0, vel=260.0, s=0.2, ancho=0, crece=1.0, alfa=0.9):
    """Hilito de burbujas que nace en (x0, y0, z0) y sube `alto`; cada una crece al subir."""
    rg = np.random.default_rng(seed)
    L = []
    if alto < 1:                                     # la copa nace de tamaño 0: todavía no hay por dónde subir
        return L
    for k in range(n):
        f = (t * vel / alto + k / n) % 1
        dx = rg.uniform(-ancho, ancho)
        L.append(HO["burbuja"].en(x0 + dx + 7 * math.sin(t * 3 + 9 * f + seed), y0 - alto * f, z0 + rg.uniform(-8, 8), s * (0.45 + 0.8 * f * crece),
                                  alfa=alfa * min(1, f * 8) * min(1, (1 - f) * 12), sombra=0, luz=False))
    return L


def copa(x, z, esc, t, y=Y0, llena=True, hilos=3, alfa=1.0, **k):
    """Copa en tres hojas (vidrio de atrás, líquido, burbujas, vidrio de enfrente)."""
    L = [HO["copa_a"].en(x, y, z, esc, piso=y, alfa=alfa, **k)]
    if llena:
        L.append(HO["copa_l"].en(x, y, z - 6, esc, sombra=0, alfa=alfa, **k))
        for h in range(hilos):
            L += burbujas(t, 7, x + (h - (hilos - 1) / 2) * 34 * esc, y - 300 * esc, z - 10 - h, 285 * esc, seed=h, s=0.13 * esc, vel=150, alfa=alfa)
    L.append(HO["copa_f"].en(x, y, z - 16, esc, sombra=0, alfa=alfa, **k))
    return L


def nubecitas(t, a, n, x, y, z, col="a", vel=1.0, s=1.0, dur=1.6, abre=360, sube=240, seed=0, alfa=0.9):
    """Bocanada: n nubes que salen de (x, y, z) desde el segundo a."""
    rg = np.random.default_rng(seed)
    L = []
    for k in range(n):
        u = pr(t, a + 0.03 * k, a + (0.03 * k + dur) / vel)
        an, q = rg.uniform(-math.pi, 0), rg.uniform(0.4, 1)
        if 0 < u < 1:
            e = e_out(u)
            L.append(HO["nube_" + col].en(x + math.cos(an) * abre * q * e, y + math.sin(an) * sube * q * e, z + rg.uniform(-160, 160) * e, s * (0.25 + 0.9 * e),
                                          rz=rg.uniform(-40, 40) + 20 * u, alfa=alfa * (1 - u ** 2), sombra=0, luz=False))
    return L


# ------------------------------------------------------------ botella armada por piezas
def bot(t, x, z=0.0, esc=0.8, y=Y0, con=2, cara=0, rz=0.0, cerca=False, dc=(0, 0, 0), rc=0.0, da=(0, 0, 0), ra=0.0, alfa=1.0, piso=True, vibra=0.0, corte=0.0,
        capas=0.0, ry=0.0):
    """Botella con su corcho y su alambre como hojas sueltas. con: 0 abierta, 1 corcho, 2 corcho + alambre. dc / da = cuánto se han ido el corcho y
    el alambre (mundo), rc / ra su giro. corte = 1: cortada (se ve dentro). capas 0..1 = vista explosionada en profundidad. cerca = cuello en alta."""
    x += vibra * math.sin(t * 83)
    rz += 0.25 * vibra * math.sin(t * 71)
    g = math.radians(rz)

    def sube(h):
        return x + h * esc * math.sin(g), y - h * esc * math.cos(g)
    L = []
    k = dict(piso=y) if piso and abs(rz) < 12 else dict(sombra=0 if not piso else 70)
    if corte:
        L.append(HO["c_atras"].en(x, y, z + 8 + 210 * capas, esc, rz=rz, ry=ry, alfa=alfa, prof=(x, y - 200, z + 30 + 210 * capas), **k))
        L.append(HO["c_liq"].en(x, y, z + 4 + 70 * capas, esc, rz=rz, ry=ry, alfa=alfa, sombra=40 * capas, grosor=14 * capas, prof=(x, y - 200, z + 20 + 70 * capas)))
        L.append(HO["c_frente"].en(x, y, z - 4 - 90 * capas, esc, prof=(x, y - 200, z - 20 - 90 * capas), rz=rz, ry=ry, alfa=alfa, sombra=40 * capas, grosor=10 * capas))
    else:
        L.append(HO["bot_sin"].en(x, y, z, esc, rz=rz, ry=ry, alfa=alfa, grosor=0 if cerca else 14, prof=(x, y - 200, z), **k))
        if cerca:
            L.append(HO["top0"].en(x, y, z - 3, esc, rz=rz, alfa=alfa, sombra=0, prof=(x, y - 200, z - 3)))
    if con >= 1:
        cx, cy = sube(730)
        L.append(HO[f"corcho{cara}"].en(cx + dc[0], cy + dc[1], z + 6 + dc[2] - 150 * capas, esc, rz=rz + rc, alfa=alfa, prof=(x, y - 200, z + (6 if dc[2] == 0 else dc[2]) - 150 * capas), sombra=30 if capas else 0))
    if con >= 2 or any(da):
        cx, cy = sube(775)
        L.append(HO["alambre"].en(cx + da[0], cy + da[1], z - 10 + da[2] - 260 * capas, esc, rz=rz + ra, ry=ry, alfa=alfa, prof=(x, y - 200, z - 30 + da[2] - 260 * capas), sombra=30 if capas else 0))
    return L


def boca(x, esc=0.8, y=Y0, rz=0.0, h=812):
    g = math.radians(rz)
    return x + h * esc * math.sin(g), y - h * esc * math.cos(g)


def gente(quien, nombre, fn):
    """Adulto de pie (hoja viva): fn(t) → kwargs de adulto. Ancla = los pies. 2.2 de escala: mide ~960 px."""
    def f(im, t):
        adulto(im, 960, 640, 2.2, t, quien=quien, piernas=True, **fn(t))
    return _h(("gente", nombre), lambda: D.Hoja("gente_" + nombre, f, (960, 1016), viva=True, caja=(420, 0, 1500, 1080)))


def carta(clave, t, a, b, x, y, z=-120, esc=0.74, ry=-7.0, rz=-2.5):
    """Tarjeta de comentario como cartón que entra girando y se queda."""
    from tarjetas_corcho import TARJETAS
    u = e_back(pr(t, a, a + 0.55), 1.3)
    s = e_in(pr(t, b - 0.35, b))
    if u <= 0.01 or s >= 1:
        return []
    return [tarjeta_h(TARJETAS[clave][1]).en(x + 45 + (1 - u) * 260 * (1 if x > 0 else -1), y - 500 * s, z, esc * (0.4 + 0.6 * u), mira=True, ry=lerp(80, ry, u), rz=rz + math.sin(t * 1.6),
                                             grosor=10, sombra=70, brilla=0.75, alfa=min(1, u * 3) * (1 - s))]


def plano(lugar, camara, poses, focos=None, luz=None):
    """Devuelve (cuadro_crudo, cuadro) de un plano 2.5D."""
    def crudo(t):
        L = lugar.poses(t) + [p for p in poses(t) if p is not None and p["alfa"] > 0.01 and p["esc"] > 0.004]
        return D.componer(t, L, camara(t), fondo=lugar.fondo, luz=lugar.luz(t, focos=focos(t) if focos else (), **(luz(t) if luz else {})))
    return crudo, lambda t: terminar(crudo(t), t)


def dentro_de(x, h, esc=0.8):
    """Recorta x (mundo) para que lo que va dentro de la botella no se salga del vidrio a la altura h (mundo, desde la base)."""
    hw = float(np.interp(980 - h / esc, [q[1] for q in P.P_BOT], [q[0] for q in P.P_BOT])) * esc
    return clamp(x, -hw + 30 * esc, hw - 30 * esc) if hw > 34 * esc else 0.0
