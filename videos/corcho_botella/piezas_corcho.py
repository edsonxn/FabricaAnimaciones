# -*- coding: utf-8 -*-
"""Piezas del corcho (acuarela 2.5D): cada función PINTA una hoja del cuadro W×H; `HO` / `letra` / `placa` las envuelven en Hoja.
Botella: centro x = 960, base y = 980, boca y = 170. Copa: base y = 980. Personas: `adulto` (tío con bigote, tía, bodeguero)."""
import math
import os

import cv2
import numpy as np

import acuarela25d as D
import acuarela as _A
import personajes as _Pj
from acuarela import (H, TINTA, W, cinta, clamp, curva, elipse, mancha_pts, rgb, rrect, tr)
from personajes import BLANCO, PIEL, ROSA, kuri
from piezas_borra import _rgba, clip_cuadro
from piezas_chile import brazo_ik, mano
from utileria import manometro, vapor

# ------------------------------------------------------------ pincel con ZOOM: la misma pieza pintada más grande (no una foto
# ampliada) para los acercamientos: los trazos engordan en proporción y la tinta sigue nítida
_Z = [1.0, 0.0, 0.0]


def _q(p):
    p = np.asarray(p, np.float32)
    return p if _Z[0] == 1.0 else ((p - (_Z[1], _Z[2])) * _Z[0] + (960, 540)).astype(np.float32)


def _med(v):
    return None if v is None else (v[0], v[1] * _Z[0], v[2] * _Z[0]) + tuple(v[3:])


def forma(im, pts, col, t, seed, tinta=5.0, sombra=None, luz=None, amp=1.3, humedo=5.0, **k):
    z = _Z[0]
    _A.forma(im, _q(pts), col, t, seed, tinta=tinta * z, sombra=_med(sombra), luz=_med(luz), amp=amp * z ** 0.6, humedo=humedo * z, **k)


def linea(im, pts, ancho=5.0, col=TINTA, seed=0, t=0.0, amp=1.3, **k):
    _A.linea(im, _q(pts), ancho * _Z[0], col, seed, t, amp * _Z[0] ** 0.6, **k)


def lavado(im, pts, col, alfa=0.8, seed=0, humedo=9.0, **k):
    _A.lavado(im, _q(pts), col, alfa, seed, humedo * _Z[0], **k)


def brillo(im, x, y, r, col, f=1.0):
    q = _q([[x, y]])[0]
    _A.brillo(im, float(q[0]), float(q[1]), r * _Z[0], col, f)


def rotulo(im, texto, x, y, px, col, t, seed=0, **k):
    q = _q([[x, y]])[0]
    _A.rotulo(im, texto, float(q[0]), float(q[1]), px * _Z[0], col, t, seed, **k)


def _ojos(im, cara, ex, ey, s, t, seed, sx=1.0):
    _Pj._ojos(im, cara, [tuple(map(float, _q([e])[0])) for e in ex], ey, s * _Z[0], t, seed, sx)


class HZ(D.Hoja):
    """Hoja pintada con zoom z alrededor de (cx, cy); en el mundo mide lo mismo que sin zoom (solo sale más nítida)."""

    def __init__(self, nombre, pintor, ax, ay, z=1.0, cx=960, cy=540, **k):
        self.z = z

        def f(im, t, *a):
            _Z[:] = [z, cx, cy]
            try:
                pintor(im, t, *a)
            finally:
                _Z[:] = [1.0, 0.0, 0.0]
        super().__init__(nombre, f, ((ax - cx) * z + 960, (ay - cy) * z + 540), **k)

    def en(self, x, y, z, esc=1.0, **k):
        return super().en(x, y, z, esc / self.z, **k)


CX = 960
VID = rgb("3f7a4d")
VID_O = rgb("234a30")
VID_C = rgb("cfe6c8")
CORCHO = rgb("d9a566")
CORCHO_O = rgb("9c6a36")
ORO = rgb("f0c04a")
ORO_O = rgb("a87a22")
SIDRA = rgb("f2c14e")
SIDRA_O = rgb("cf8f2a")
PLATA = rgb("d5dbe0")
PLATA_O = rgb("8a939c")
AZUL = rgb("5aa7ef")
HIELO = rgb("bfe4ff")
ROJO = rgb("d8402f")
GAS = rgb("a9dcf0")

P_BOT = [(36, 170), (36, 188), (47, 190), (47, 216), (38, 220)] + [(38 + 95 * (0.5 - 0.5 * math.cos(math.pi * clamp((y - 300) / 320))), y)
                                                                    for y in range(230, 640, 10)] + [(133, 640), (133, 945), (128, 966), (116, 980)]


def perfil(mete=0.0, y0=None, y1=None):
    """Silueta de la botella; mete = grosor de vidrio hacia dentro; y0/y1 recortan (nivel del líquido)."""
    q = np.array(P_BOT, np.float32)
    ys = np.linspace(q[0, 1], q[-1, 1], 120)
    hw = np.interp(ys, q[:, 1], q[:, 0]) - mete
    k = np.ones(len(ys), bool)
    if y0 is not None:
        k &= ys >= y0
    if y1 is not None:
        k &= ys <= y1
    ys, hw = ys[k], np.maximum(hw[k], 4)
    return np.vstack([np.stack([CX + hw, ys], 1), np.stack([CX - hw, ys], 1)[::-1]]).astype(np.float32)


# ------------------------------------------------------------ botella
def corcho(im, t, cara=0, dx=0.0, dy=0.0, s=1.0):
    """Corcho en forma de hongo con cara. Ancla (960, 250) = la punta del tallo."""
    p = curva([(-34, 250), (-37, 205), (-34, 178), (-56, 160), (-54, 118), (-30, 104), (30, 104), (54, 118), (56, 160), (34, 178), (37, 205),
               (34, 250)], 6, True)
    p = p * s + (CX + dx, dy)
    forma(im, p, CORCHO, t, 100, tinta=5, sombra=(CORCHO_O, 14, 6, 0.55), luz=(BLANCO, -8, 6, 0.3))
    rg = np.random.default_rng(9)
    for k in range(16):
        x, y = rg.uniform(-42, 42), rg.uniform(116, 240)
        if abs(x) < (46 if y < 165 else 28) and not (abs(x) < 32 and 118 < y < 172):
            forma(im, elipse(CX + dx + x * s, dy + y * s, 4.5 * s, 2.6 * s, rg.uniform(0, 3)), CORCHO_O, t, 110 + k, tinta=0, amp=0.4)
    tipo = ("normal", "apretados", "feliz", "susto")[cara]
    _ojos(im, tipo, [(CX + dx - 17 * s, dy + 136 * s), (CX + dx + 17 * s, dy + 136 * s)], 0, 0.72 * s, t, 130, 1.0)
    if cara == 1:
        linea(im, curva([(CX + dx - 13, dy + 159), (CX + dx - 4, dy + 155), (CX + dx + 5, dy + 159), (CX + dx + 13, dy + 155)], 4), 3.4, seed=131, t=t)
    elif cara == 3:
        forma(im, elipse(CX + dx, dy + 158, 6, 8), rgb("6a2b2b"), t, 132, tinta=2.4)
    else:
        linea(im, curva([(CX + dx - 10, dy + 154), (CX + dx, dy + 161), (CX + dx + 10, dy + 154)], 5), 3.2, seed=133, t=t)


def alambre(im, t):
    """La jaulita (morrión): chapa dorada arriba, cuatro alambres y el aro torcido al cuello. Ancla (960, 205)."""
    for d, u in ((-1, 1.0), (1, 1.0), (-1, 0.42), (1, 0.42)):
        linea(im, curva([(CX + d * 30 * u, 100), (CX + d * 62 * u, 136), (CX + d * 58 * u, 172), (CX + d * 47 * u, 205)], 7), 6, PLATA_O * 0.7, 140 + int(d * 2 + u * 9), t)
        linea(im, curva([(CX + d * 30 * u, 99), (CX + d * 62 * u, 135), (CX + d * 58 * u, 171), (CX + d * 47 * u, 204)], 7), 2.4, BLANCO, 150 + int(d * 2 + u * 9), t)
    forma(im, elipse(CX, 100, 38, 11), ORO, t, 160, tinta=4, luz=(BLANCO, 0, 4, 0.5))
    linea(im, curva([(CX - 50, 200), (CX, 212), (CX + 50, 200)], 7), 8, PLATA_O * 0.7, 161, t)
    linea(im, curva([(CX - 50, 199), (CX, 210), (CX + 50, 199)], 7), 3, BLANCO, 162, t)
    forma(im, elipse(CX + 66, 214, 14, 9, 0.5), PLATA, t, 163, tinta=3.6)
    forma(im, elipse(CX + 66, 214, 6, 3.4, 0.5), VID_O, t, 164, tinta=1.6)


def _etiqueta(im, t, y=760, seed=170):
    forma(im, rrect(CX, y, 236, 190, 10), rgb("f8edd2"), t, seed, tinta=4, sombra=(rgb("d2b887"), 12, 0, 0.6))
    forma(im, rrect(CX, y, 210, 164, 6), rgb("f8edd2"), t, seed + 1, tinta=2.2, tinta_col=ORO_O)
    rotulo(im, "FIESTA", CX, y - 34, 52, ROJO, t, seed + 2, fuente="LuckiestGuy-Regular.ttf")
    for k in range(5):
        forma(im, elipse(CX - 56 + 28 * k, y + 22 + 6 * (k % 2), 9, 9), ORO, t, seed + 3 + k, tinta=2)
    linea(im, [(CX - 70, y + 54), (CX + 70, y + 54)], 3.4, ORO_O, seed + 9, t)


def botella(im, t, con=2):
    """Botella entera. con = 0 sin tapa, 1 corcho solo, 2 corcho + alambre."""
    if con >= 1:
        corcho(im, t, 0)
    forma(im, perfil(), VID, t, 180, tinta=6, sombra=(VID_O, 34, -8, 0.62), luz=(VID_C, -14, 4, 0.30))
    lavado(im, elipse(CX, 962, 96, 14), VID_O, 0.6, 181)
    linea(im, curva([(CX - 104, 600), (CX - 112, 720), (CX - 110, 900)], 6), 10, BLANCO, 182, t, alfa=0.55)
    linea(im, curva([(CX - 26, 350), (CX - 34, 410), (CX - 66, 480)], 6), 7, BLANCO, 183, t, alfa=0.5)
    # cápsula dorada
    cap = [(CX - 49, 214), (CX + 49, 214), (CX + 46, 330), (CX + 54, 396), (CX + 28, 386), (CX, 400), (CX - 28, 386), (CX - 54, 396), (CX - 46, 330)]
    forma(im, np.array(cap, np.float32), ORO, t, 184, tinta=5, sombra=(ORO_O, 18, 0, 0.6), luz=(BLANCO, -9, 0, 0.4))
    forma(im, rrect(CX, 203, 98, 27, 9), VID, t, 185, tinta=4.5, sombra=(VID_O, 12, 0, 0.5))
    _etiqueta(im, t)
    if con >= 2:
        alambre(im, t)


def corte_atras(im, t):
    forma(im, perfil(), rgb("b9d8b4"), t, 200, tinta=0, alfa=0.72)


def corte_liquido(im, t, nivel=345):
    """El líquido dentro de la botella cortada; se mece la superficie."""
    p = perfil(15, y0=nivel)
    forma(im, p, SIDRA, t, 210, tinta=0, alfa=0.86, sombra=(SIDRA_O, 26, -10, 0.55), luz=(rgb("fff0b0"), -20, 10, 0.35))
    hw = float(np.interp(nivel, [q[1] for q in P_BOT], [q[0] for q in P_BOT])) - 15
    forma(im, elipse(CX, nivel, hw, 7), rgb("ffe39a"), t, 211, tinta=2.6)


def corte_frente(im, t):
    """Paredes de vidrio de la botella cortada (deja ver dentro) + brillo."""
    q = np.array(P_BOT, np.float32)
    ys = np.linspace(170, 980, 120)
    hw = np.interp(ys, q[:, 1], q[:, 0])
    for d in (-1, 1):
        pts = np.vstack([np.stack([CX + d * hw, ys], 1), np.stack([CX + d * np.maximum(hw - 15, 3), ys], 1)[::-1]])
        forma(im, pts, VID, t, 220 + d, tinta=4.6, sombra=(VID_O, 5 * d, 0, 0.5))
    forma(im, curva([(CX - 120, 978), (CX - 118, 950), (CX - 50, 944), (CX, 910), (CX + 50, 944), (CX + 118, 950), (CX + 120, 978)], 5, True), VID, t, 224, tinta=5)
    linea(im, curva([(CX - 96, 610), (CX - 102, 730), (CX - 100, 900)], 6), 9, BLANCO, 225, t, alfa=0.5)
    linea(im, curva([(CX + 78, 560), (CX + 92, 620), (CX + 94, 700)], 6), 5, BLANCO, 226, t, alfa=0.4)


# ------------------------------------------------------------ bichitos
def gasecito(im, t, cara=0):
    """Una bolita de gas con cara (0 tranquila, 1 apretada, 2 feliz, 3 susto). Ancla (960, 540)."""
    brillo(im, CX, 540, 74, GAS, 0.18)
    forma(im, curva([(0, -58), (40, -46), (60, -8), (48, 38), (8, 56), (-36, 46), (-60, 6), (-44, -42)], 7, True) + (CX, 540), GAS, t, 300, tinta=5,
          sombra=(AZUL * 0.75, 12, 12, 0.5), luz=(BLANCO, -12, -12, 0.6))
    _ojos(im, ("normal", "apretados", "feliz", "susto")[cara], [(CX - 19, 532), (CX + 19, 532)], 0, 0.95, t, 302, 1.0)
    if cara == 1:
        linea(im, curva([(CX - 14, 562), (CX - 5, 556), (CX + 5, 562), (CX + 14, 556)], 4), 4, seed=304, t=t)
    elif cara == 3:
        forma(im, elipse(CX, 562, 7, 10), rgb("6a2b2b"), t, 305, tinta=2.6)
    else:
        linea(im, curva([(CX - 12, 556), (CX, 565), (CX + 12, 556)], 5), 4, seed=306, t=t)


def levadura(im, t, k=0):
    """Levadura glotona: k = 0 boca cerrada masticando, 1 boca abierta, 2 eructa. Ancla (960, 540)."""
    c, o = rgb("e7c98f"), rgb("b98e4e")
    forma(im, curva([(-70, -44), (0, -92), (72, -46), (84, 24), (40, 82), (-42, 82), (-84, 22)], 7, True) + (CX, 540), c, t, 320, tinta=6,
          sombra=(o, 18, 14, 0.55), luz=(BLANCO, -14, -14, 0.45))
    forma(im, elipse(CX + 78, 486, 34, 32), c, t, 321, tinta=5, luz=(BLANCO, -6, -6, 0.4))                # yema (así se reproducen)
    _ojos(im, "feliz" if k == 0 else ("normal" if k == 1 else "apretados"), [(CX - 28, 512), (CX + 24, 512)], 0, 1.25, t, 322, 1.0)
    if k == 0:
        linea(im, curva([(CX - 24, 556), (CX, 568), (CX + 24, 556)], 5), 5, seed=324, t=t)
        for d in (-1, 1):
            lavado(im, elipse(CX + d * 50, 548, 17, 13), ROSA, 0.6, 325)
    else:
        forma(im, elipse(CX, 562, 30 if k == 1 else 17, 27 if k == 1 else 15), rgb("7a2f2f"), t, 326, tinta=4)
        if k == 1:
            forma(im, elipse(CX, 576, 16, 9), ROSA, t, 327, tinta=0)


def azucar(im, t):
    p = [(-46, -28), (4, -50), (50, -28), (50, 30), (0, 54), (-46, 30)]
    forma(im, np.array(p, np.float32) + (CX, 540), rgb("fffaf0"), t, 340, tinta=5, sombra=(rgb("cfd8e2"), 20, 6, 0.6))
    linea(im, [(CX - 46, 512), (CX, 538), (CX + 50, 512)], 3.4, seed=341, t=t)
    linea(im, [(CX, 538), (CX, 592)], 3.4, seed=342, t=t)


def burbuja(im, t):
    """Burbuja de cristal. Ancla (960, 540), radio 60."""
    forma(im, elipse(CX, 540, 60, 60), rgb("fff6d8"), t, 350, tinta=4, alfa=0.30)
    linea(im, elipse(CX, 540, 58, 58), 3.6, rgb("8a6a2c"), 351, t, cerrado=True, punta=False, alfa=0.55)
    linea(im, curva([(CX - 38, 520), (CX - 26, 500), (CX - 6, 492)], 5), 8, BLANCO, 352, t)
    brillo(im, CX + 22, 562, 16, BLANCO, 0.6)


def llanta(im, t):
    """Llanta de coche parada. Ancla (960, 840) = donde pisa."""
    forma(im, elipse(CX, 560, 280, 280), rgb("3a3b42"), t, 360, tinta=7, sombra=(rgb("1f2026"), 40, 20, 0.6), luz=(BLANCO, -16, -14, 0.16))
    for k in range(26):
        a = k / 26 * 6.283
        linea(im, [(CX + 262 * math.cos(a), 560 + 262 * math.sin(a)), (CX + 282 * math.cos(a + 0.05), 560 + 282 * math.sin(a + 0.05))], 9, TINTA, 361 + k, t)
    linea(im, elipse(CX, 560, 222, 222), 4, rgb("70727c"), 390, t, cerrado=True, punta=False)
    forma(im, elipse(CX, 560, 176, 176), PLATA, t, 391, tinta=6, sombra=(PLATA_O, 26, 18, 0.6))
    for k in range(5):
        a = k / 5 * 6.283 - math.pi / 2
        forma(im, cinta([(CX + 46 * math.cos(a), 560 + 46 * math.sin(a)), (CX + 150 * math.cos(a), 560 + 150 * math.sin(a))], 46, 62), rgb("eef2f4"), t, 392 + k,
              tinta=4.5, sombra=(PLATA_O, 8, 8, 0.5))
    forma(im, elipse(CX, 560, 48, 48), ROJO, t, 399, tinta=5, luz=(BLANCO, -8, -8, 0.4))


def mano_k(etq):
    """Manómetro con aguja: clave 0..20 → 0..1. Ancla (960, 540)."""
    return lambda im, t, k: manometro(im, CX, 540, 150, t, 1 - k / 20.0 if False else k / 20.0, 400, etq)


def pinguino(im, t, k=0):
    """Pingüino que tirita, con bufanda y termómetro. Ancla (960, 800)."""
    d = 3 * math.sin(t * 40)
    n = rgb("35405a")
    for q in (-1, 1):
        forma(im, elipse(CX + q * 46, 792, 40, 16), rgb("f0963a"), t, 420 + q, tinta=4.5)
        forma(im, curva([(CX + d + q * 88, 560), (CX + d + q * 142, 640), (CX + d + q * 108, 700), (CX + d + q * 84, 650)], 5, True), n, t, 423 + q, tinta=5)
    forma(im, curva([(CX + d, 380), (CX + d + 82, 430), (CX + d + 112, 620), (CX + d + 84, 770), (CX + d - 84, 770), (CX + d - 112, 620), (CX + d - 82, 430)], 7, True),
          n, t, 430, tinta=6, luz=(BLANCO, -10, -8, 0.2))
    forma(im, curva([(CX + d, 480), (CX + d + 54, 520), (CX + d + 78, 650), (CX + d + 50, 758), (CX + d - 50, 758), (CX + d - 78, 650), (CX + d - 54, 520)], 7, True),
          BLANCO, t, 431, tinta=4)
    for q in (-1, 1):
        forma(im, elipse(CX + d + q * 30, 452, 27, 32), BLANCO, t, 433 + q, tinta=0)
    _ojos(im, "apretados", [(CX + d - 28, 452), (CX + d + 28, 452)], 0, 1.0, t, 436, 1.0)
    forma(im, [(CX + d - 20, 474), (CX + d + 20, 474), (CX + d, 502)], rgb("f0963a"), t, 438, tinta=4)
    forma(im, curva([(CX + d - 88, 524), (CX + d, 548), (CX + d + 88, 524), (CX + d + 92, 562), (CX + d, 588), (CX + d - 92, 562)], 5, True), ROJO, t, 440, tinta=5)
    forma(im, cinta([(CX + d + 58, 566), (CX + d + 74, 660)], 40, 46), ROJO, t, 441, tinta=5)


def cucharita(im, t, k=0):
    """Cucharita de plata con cara (0 normal, 1 burlona). Cuelga con el mango hacia abajo; ancla (960, 330) = el cuello de la cuchara."""
    forma(im, cinta(curva([(CX, 330), (CX + 4, 480), (CX, 620)], 6), 18, 34), PLATA, t, 460, tinta=5, sombra=(PLATA_O, 6, 0, 0.6))
    forma(im, elipse(CX, 622, 20, 13), PLATA, t, 461, tinta=4)
    forma(im, curva([(CX, 334), (CX + 48, 288), (CX + 60, 220), (CX + 34, 160), (CX, 146), (CX - 34, 160), (CX - 60, 220), (CX - 48, 288)], 7, True), PLATA, t, 462,
          tinta=6, sombra=(PLATA_O, 14, 10, 0.55), luz=(BLANCO, -12, -10, 0.7))
    _ojos(im, "feliz" if k else "normal", [(CX - 20, 214), (CX + 20, 214)], 0, 1.0, t, 463, 1.0)
    if k:
        forma(im, curva([(CX - 22, 244), (CX + 22, 244), (CX + 12, 266), (CX - 12, 266)], 4, True), rgb("7a2f2f"), t, 465, tinta=3.4)
    else:
        linea(im, curva([(CX - 14, 246), (CX, 256), (CX + 14, 246)], 5), 4, seed=466, t=t)


def tapon(im, t):
    """Tapón hermético con palanca. Ancla (960, 260) = donde entra."""
    forma(im, rrect(CX, 236, 60, 70, 8), rgb("4a4d57"), t, 480, tinta=4.5)
    forma(im, rrect(CX, 188, 120, 56, 14), ROJO, t, 481, tinta=5.5, sombra=(ROJO * 0.6, 12, 8, 0.5), luz=(BLANCO, -8, -6, 0.4))
    for d in (-1, 1):
        forma(im, cinta(curva([(CX + d * 56, 184), (CX + d * 74, 220), (CX + d * 52, 258)], 5), 15, 15), PLATA, t, 482 + d, tinta=4)


def sable(im, t):
    """Sable horizontal. Ancla (960, 540) = el puño."""
    forma(im, curva([(CX + 40, 522), (CX + 420, 508), (CX + 740, 470), (CX + 420, 546), (CX + 40, 552)], 6, True), PLATA, t, 500, tinta=5,
          sombra=(PLATA_O, 0, -9, 0.6), luz=(BLANCO, 0, 8, 0.6))
    forma(im, rrect(CX - 24, 538, 122, 34, 12), rgb("6d3b22"), t, 501, tinta=4.5)
    linea(im, curva([(CX + 40, 500), (CX + 20, 604), (CX - 84, 566)], 7), 13, ORO_O, 502, t)
    linea(im, curva([(CX + 40, 500), (CX + 20, 602), (CX - 84, 564)], 7), 7, ORO, 503, t)


# ------------------------------------------------------------ nube, hielo, chorro
def nube(col, osc, seed):
    def f(im, t):
        rg = np.random.default_rng(seed)
        ps = [(0, 0, 150)] + [(rg.uniform(-170, 170), rg.uniform(-100, 100), rg.uniform(70, 116)) for _ in range(11)]
        for k, (x, y, r) in enumerate(ps):
            relleno = mancha_pts(CX + x, 540 + y, r, seed + k, 0.045)
            forma(im, relleno, col, t, seed + k, tinta=0, alfa=0.55, sombra=(osc, 16, 22, 0.35), luz=(BLANCO, -16, -18, 0.3), amp=2.4)
        for k, (x, y, r) in enumerate(ps[1:6]):
            linea(im, curva([(CX + x - r * 0.5, 540 + y - r * 0.4), (CX + x, 540 + y - r * 0.72), (CX + x + r * 0.5, 540 + y - r * 0.3)], 6), 4, osc, seed + 20 + k, t, alfa=0.6)
    return f


def cristal(im, t):
    """Cristalito de hielo seco. Ancla (960, 540)."""
    brillo(im, CX, 540, 70, HIELO, 0.4)
    for k in range(6):
        a = k * math.pi / 3
        q = np.array([math.cos(a), math.sin(a)])
        n = np.array([-q[1], q[0]])
        linea(im, [np.array([CX, 540]), np.array([CX, 540]) + 62 * q], 12, rgb("3f86c8"), 540 + k, t, punta=False)
        linea(im, [np.array([CX, 540]), np.array([CX, 540]) + 60 * q], 6, BLANCO, 550 + k, t, punta=False)
        for d in (-1, 1):
            linea(im, [np.array([CX, 540]) + 34 * q, np.array([CX, 540]) + 52 * q + d * 17 * n], 5, BLANCO, 560 + k + 10 * d, t)


def chorro(im, t, f=1.0):
    """Chorro supersónico hacia arriba con sus rombos de choque. Ancla (960, 900) = la boca."""
    for k in range(3):
        w0, w1 = 40 + 16 * k, 88 + 46 * k
        p = [(CX - w0, 900), (CX - w1 * 0.9, 640), (CX - w1 * (1.15 + 0.05 * math.sin(t * 30 + k)), 330), (CX - w1 * 0.7, 120),
             (CX + w1 * 0.7, 120), (CX + w1 * (1.15 + 0.05 * math.sin(t * 34 + k)), 330), (CX + w1 * 0.9, 640), (CX + w0, 900)]
        forma(im, curva(p, 6, True), (rgb("e8f7ff"), HIELO, AZUL)[k], t, 570 + k, tinta=0, alfa=0.34, amp=4)
    for k in range(5):                                                                     # rombos
        y = 836 - 132 * k + 7 * math.sin(t * 26 + k)
        w, h = 54 - 4 * k, 58 - 3 * k
        forma(im, np.array([(CX, y - h), (CX + w, y), (CX, y + h), (CX - w, y)], np.float32), BLANCO, t, 580 + k, tinta=4.2, tinta_col=rgb("2f73b8"), alfa=0.94 - 0.12 * k)
        forma(im, np.array([(CX, y - h * 0.5), (CX + w * 0.5, y), (CX, y + h * 0.5), (CX - w * 0.5, y)], np.float32), rgb("ffe49a"), t, 590 + k, tinta=0, alfa=0.9 - 0.12 * k)
        brillo(im, CX, y, 60, HIELO, 0.4)


def cuello_grande(im, t):
    """El cuello de la botella en primerísimo plano (paredes cortadas). Ancla (960, 420) = la boca."""
    for d in (-1, 1):
        p = [(CX + d * 118, 420), (CX + d * 190, 420), (CX + d * 214, 446), (CX + d * 214, 520), (CX + d * 182, 548), (CX + d * 186, 1100), (CX + d * 118, 1100)]
        forma(im, np.array(p, np.float32), VID, t, 600 + d, tinta=7, sombra=(VID_O, 16 * d, 0, 0.55), luz=(VID_C, -10 * d, 4, 0.5))
        linea(im, [(CX + d * 136, 470), (CX + d * 138, 1000)], 8, BLANCO, 604 + d, t, alfa=0.45)


# ------------------------------------------------------------ copa
P_COPA = [(74 + 12 * math.sin(math.pi * u ** 0.8) if u < 0.55 else 85 * math.cos((u - 0.55) / 0.45 * 1.44) ** 0.8, 300 + 440 * u) for u in np.linspace(0, 1, 24)]


def _copa_pts(mete=0, y0=300):
    q = np.array(P_COPA, np.float32)
    ys = np.linspace(y0, 740, 60)
    hw = np.maximum(np.interp(ys, q[:, 1], q[:, 0]) - mete, 2)
    return np.vstack([np.stack([CX + hw, ys], 1), np.stack([CX - hw, ys], 1)[::-1]]).astype(np.float32)


def copa_atras(im, t):
    forma(im, _copa_pts(), rgb("e6f1ee"), t, 620, tinta=4, alfa=0.45)
    forma(im, elipse(CX, 972, 92, 17), rgb("e6f1ee"), t, 621, tinta=5, alfa=0.8, luz=(BLANCO, 0, 5, 0.5))
    forma(im, cinta([(CX, 734), (CX, 968)], 15, 18), rgb("e6f1ee"), t, 622, tinta=4.4, alfa=0.85)


def copa_liquido(im, t):
    forma(im, _copa_pts(8, 390), SIDRA, t, 625, tinta=0, alfa=0.88, sombra=(SIDRA_O, 14, 0, 0.5), luz=(rgb("fff2b8"), -10, 6, 0.4))
    forma(im, elipse(CX, 390, 74, 11), rgb("fff3c4"), t, 626, tinta=3)


def copa_frente(im, t):
    linea(im, _copa_pts(), 5.5, seed=630, t=t, cerrado=False, punta=False)
    linea(im, elipse(CX, 300, 74, 11), 4, seed=631, t=t, cerrado=True, punta=False)
    linea(im, curva([(CX - 58, 350), (CX - 62, 460), (CX - 56, 570)], 6), 8, BLANCO, 632, t, alfa=0.75)


def fibra(im, t):
    """La fibra hueca en primerísimo plano, cortada a lo largo (tubo con bolsita de aire). Ancla (960, 540), largo ±560."""
    c, o = rgb("d8c3a0"), rgb("9a7b52")
    forma(im, rrect(CX, 540, 1160, 230, 30), c, t, 640, tinta=8, sombra=(o, 0, -34, 0.55), luz=(BLANCO, 0, 16, 0.35))
    forma(im, rrect(CX + 14, 540, 1170, 122, 24), rgb("f5d98a"), t, 641, tinta=5, sombra=(SIDRA_O, 0, 16, 0.4))
    for k in range(15):
        x = CX - 540 + 78 * k
        for y0, y1 in ((434, 470), (612, 648)):
            linea(im, [(x, y0), (x + 26, y1)], 3.6, o, 645 + k, t, alfa=0.7)
    rg = np.random.default_rng(4)
    for k in range(16):                                                                  # hilachas
        x = CX + rg.uniform(-560, 560)
        d = 1 if k % 2 else -1
        linea(im, curva([(x, 540 + d * 112), (x + rg.uniform(-30, 30), 540 + d * 150), (x + rg.uniform(-60, 60), 540 + d * rg.uniform(170, 210))], 5), 5, o, 665 + k, t)


# ------------------------------------------------------------ personas adultas
SWEATER = dict(tio=(rgb("3f7f5a"), rgb("275a3d")), tia=(rgb("b8456a"), rgb("83294a")), bodega=(rgb("8c8f9a"), rgb("5c5f6b")))


def adulto(im, x, y, s, t, quien="tio", cara="normal", boca="sonrisa", manos=None, cierra=(0.0, 0.0), codo=(1, -1), gorro=True, careta=False,
           antes=(None, None), ladea=0.0, mira=0.0, mechon=0.0, piernas=False, seed=700):
    """Adulto chibi de frente. (x, y) = centro del torso. manos = [(x, y) izquierda, (x, y) derecha] en px de la hoja (None = brazo caído);
    antes[i](im) pinta lo que sostiene la mano i entre el mitón y el pulgar. mechon 0..1 = cuánto le jalan el pelo. Devuelve cabeza."""
    col, osc = SWEATER[quien]
    piel = PIEL if quien != "bodega" else rgb("e0b088")

    def T(p, r=0.0):
        return tr(np.asarray(p, np.float32), x, y, s, r)

    if piernas:
        for d in (-1, 1):
            forma(im, T(cinta([(d * 22, 70), (d * 24, 150)], 36, 32)), rgb("4a4f6b"), t, seed + d, tinta=4.2 * s)
            forma(im, T(curva([(d * 8, 146), (d * 58, 146), (d * 62, 172), (d * 4, 172)], 5, True)), rgb("5a3a28"), t, seed + 3 + d, tinta=4.2 * s)
    torso = curva([(-50, -52), (50, -52), (66, 20), (62, 92), (-62, 92), (-66, 20)], 8, True)
    forma(im, T(torso), col, t, seed + 10, tinta=5 * s, sombra=(osc, 18 * s, 0, 0.55), luz=(BLANCO, -12 * s, 8 * s, 0.14))
    if quien == "tio":
        for k in range(2):
            linea(im, T(curva([(-62, 18 + 26 * k), (0, 28 + 26 * k), (62, 18 + 26 * k)], 7)), 8 * s, rgb("f2dfae"), seed + 11 + k, t)
        forma(im, T(curva([(-22, -52), (0, -30), (22, -52)], 4, True)), BLANCO, t, seed + 13, tinta=3 * s)
    elif quien == "tia":
        for k in range(7):
            a = math.pi * (0.12 + 0.76 * k / 6)
            forma(im, T(elipse(40 * math.cos(a), -52 + 25 * math.sin(a), 7, 7)), BLANCO, t, seed + 13 + k, tinta=2.2 * s)
    else:
        forma(im, T(rrect(0, 36, 84, 112, 12)), rgb("8a5a34"), t, seed + 13, tinta=4 * s, sombra=(rgb("5a3820"), 12 * s, 0, 0.5))
        for d in (-1, 1):
            linea(im, T([(d * 34, -18), (d * 28, -52)]), 9 * s, rgb("8a5a34"), seed + 14 + d, t)

    def cabeza():
        def C(p):
            return tr(np.asarray(p, np.float32), x + 118 * s * math.sin(ladea), y - 118 * s * math.cos(ladea) + 0 * s, s, ladea)
        if quien == "tia":
            forma(im, C(elipse(0, -74, 36, 30)), rgb("6b4632"), t, seed + 20, tinta=4.4 * s, luz=(BLANCO, -8, -6, 0.2))
            forma(im, C(elipse(0, -8, 84, 74)), rgb("6b4632"), t, seed + 21, tinta=4.6 * s)
        forma(im, C(elipse(0, 0, 74, 66)), piel, t, seed + 22, tinta=5 * s, sombra=(rgb("d9967a"), 14 * s, 0, 0.45))
        for d in (-1, 1):
            forma(im, C(elipse(d * 74, 6, 12, 16)), piel, t, seed + 23 + d, tinta=3.8 * s)
        if quien == "tio":
            for d in (-1, 1):                                                          # canas a los lados
                forma(im, C(curva([(d * 58, -46), (d * 84, -28), (d * 86, 4), (d * 66, 4), (d * 62, -20)], 5, True)), rgb("d8d3cb"), t, seed + 26 + d, tinta=3.8 * s)
            alto = 34 + 88 * mechon
            for k in range(3):                                                         # los tres pelos de arriba
                linea(im, C(curva([(-14 + 14 * k, -62), (-18 + 16 * k + 6 * (1 - mechon), -62 - alto * 0.55), (-10 + 10 * k + 16 * (1 - mechon), -62 - alto)], 6)), 6 * s,
                      rgb("8f8a84"), seed + 28 + k, t)
        elif quien == "tia":
            forma(im, C(curva([(-76, -8), (-64, -50), (-10, -68), (52, -56), (76, -10), (44, -32), (4, -42), (-36, -30)], 6, True)), rgb("6b4632"), t, seed + 26,
                  tinta=4 * s, luz=(BLANCO, -8, 8, 0.2))
            for d in (-1, 1):
                forma(im, C(elipse(d * 76, 30, 8, 10)), ORO, t, seed + 28 + d, tinta=2.6 * s)
        else:
            forma(im, C(curva([(-78, -22), (-62, -66), (0, -84), (62, -66), (78, -22), (0, -34)], 6, True)), rgb("55606e"), t, seed + 26, tinta=4.6 * s)
            forma(im, C(curva([(-6, -34), (70, -30), (104, -14), (60, -14)], 5, True)), rgb("454e5a"), t, seed + 27, tinta=4 * s)
        if gorro and quien == "tio" and mechon <= 0:
            forma(im, C([(-44, -52), (40, -56), (2, -146)]), rgb("e9b63c"), t, seed + 32, tinta=4.4 * s, sombra=(rgb("b8842a"), 10 * s, 0, 0.5))
            for k in range(3):
                forma(im, C(elipse(-14 + 14 * k, -72 - 20 * (k % 2), 7, 7)), ROJO, t, seed + 33 + k, tinta=2.2 * s)
            forma(im, C(elipse(2, -148, 11, 11)), ROJO, t, seed + 36, tinta=3 * s)
        oj = [C([(-26 + 6 * mira, -4)])[0], C([(26 + 6 * mira, -4)])[0]]
        _ojos(im, cara, oj, 0, s * 1.15, t, seed + 40, 1.0)
        for d in (-1, 1):
            lev = 11 if cara in ("susto", "abiertos") else 0
            linea(im, C(curva([(d * 42, -28 - lev), (d * 27, -35 - lev), (d * 12, -29 - lev)], 4)), 5 * s,
                  rgb("a39d95") if quien == "tio" else rgb("4b3226"), seed + 44 + d, t)
            lavado(im, C(elipse(d * 47, 20, 14, 9)), ROSA, 0.55, seed + 46 + d)
        by = 40 if quien != "tia" else 34
        if boca == "o":
            forma(im, C(elipse(0, by, 9, 12)), rgb("6a2b2b"), t, seed + 48, tinta=3 * s)
        elif boca == "abierta":
            forma(im, C(curva([(-18, by - 8), (18, by - 8), (12, by + 10), (0, by + 14), (-12, by + 10)], 5, True)), rgb("6a2b2b"), t, seed + 48, tinta=3.4 * s)
            forma(im, C(elipse(0, by + 8, 8, 4)), ROSA, t, seed + 49, tinta=0)
        elif boca == "chueca":
            linea(im, C(curva([(-14, by + 3), (-4, by - 3), (6, by + 3), (15, by - 3)], 5)), 4 * s, seed=seed + 48, t=t)
        else:
            linea(im, C(curva([(-15, by - 4), (0, by + 6), (15, by - 4)], 6)), 4 * s, seed=seed + 48, t=t)
        if quien in ("tio", "bodega"):                                                # nariz y bigote
            forma(im, C(elipse(0, 12, 13, 10)), piel * np.array([1, 0.86, 0.82], np.float32), t, seed + 50, tinta=3.2 * s)
            cb = rgb("cfc9c0") if quien == "tio" else rgb("4b3226")
            for d in (-1, 1):
                forma(im, C(curva([(0, 21), (d * 22, 17), (d * 44, 30), (d * 24, 34), (d * 4, 31)], 5, True)), cb, t, seed + 52 + d, tinta=3.4 * s)
        else:
            linea(im, C(curva([(-4, 8), (4, 14), (-3, 17)], 4)), 3 * s, seed=seed + 50, t=t)
        if careta:                                                                     # careta de alambre (s. XIX)
            forma(im, C(elipse(0, 6, 86, 76)), rgb("e8e2d0"), t, seed + 60, tinta=9 * s, alfa=0.14)
            for k in range(-4, 5):
                linea(im, C(curva([(k * 19, 6 - 74 * math.sqrt(max(0, 1 - (k * 19 / 88) ** 2))), (k * 21.5, 6), (k * 19, 6 + 74 * math.sqrt(max(0, 1 - (k * 19 / 88) ** 2)))], 5)),
                      3.4 * s, rgb("4c5058"), seed + 61 + k, t)
                yy = 6 + k * 17
                w = 84 * math.sqrt(max(0, 1 - (k * 17 / 78) ** 2))
                linea(im, C(curva([(-w, yy), (0, yy + 3), (w, yy)], 5)), 3.4 * s, rgb("4c5058"), seed + 72 + k, t)
    cabeza()
    # brazos (delante de la cabeza: así sostienen cosas a la altura de la cara)
    M = manos or (None, None)
    for i, d in enumerate((-1, 1)):
        hom = T([(d * 48, -32)])[0]
        if M[i] is None:
            obj = T([(d * 74, 52)])[0]
        else:
            obj = np.asarray(M[i], np.float32)
        E, Mu, a2 = brazo_ik(im, hom, obj, 54 * s, 50 * s, 27 * s, t, col, seed + 80 + 3 * i, codo_lado=codo[i], tinta=4.2 * s)
        mano(im, Mu[0], Mu[1], a2, 1.02 * s, t, cierra=cierra[i], lado=-d if M[i] is None else d, seed=seed + 90 + 10 * i, antes=antes[i])
    return T([(0, -118)])[0]


# ------------------------------------------------------------ rótulos, placas, tarjetas, tele
_H = {}


def _h(k, fn):
    if k not in _H:
        _H[k] = fn()
    return _H[k]


def letra(texto, px, col, seed=1):
    """Hoja con un rótulo pintado (letra clara o de color con contorno grueso de tinta)."""
    return _h(("letra", texto, px, tuple(np.round(col, 3))), lambda: D.Hoja("letra_" + texto + str(px) + str(np.round(col, 2)),
              lambda im, t: rotulo(im, texto, CX, 540, px, col, t, seed)))


def placa(lineas, px, col, fondo=BLANCO, w=None, seed=1):
    """Hoja con una placa opaca y su texto (se lee sobre cualquier fondo, §R72)."""
    lineas = [lineas] if isinstance(lineas, str) else list(lineas)
    ancho = w or int(max(len(l) for l in lineas) * px * 0.60 + px * 1.1)

    def f(im, t):
        alto = px * 1.12 * len(lineas) + px * 0.62
        forma(im, rrect(CX, 540, ancho, alto, 26), fondo, t, 800 + seed, tinta=6, sombra=(np.asarray(fondo) * 0.72, 0, -12, 0.5))
        for k, l in enumerate(lineas):
            rotulo(im, l, CX, 540 + (k - (len(lineas) - 1) / 2) * px * 1.12 + px * 0.04, px, col, t, 810 + seed + k, tinta=False)
    return _h(("placa", tuple(lineas), px, tuple(np.round(col, 3)), tuple(np.round(fondo, 3))), lambda: D.Hoja("placa_" + "|".join(lineas) + str(px) + str(np.round(fondo, 2)), f))


def tarjeta_h(idc):
    """Tarjeta de comentario (pegatinas/com_<id>.png) como hoja 3D: 1100 px de ancho."""
    def f(im, t):
        src = _rgba(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pegatinas", "com_%s.png" % idc))
        if src is None:
            rotulo(im, "FALTA com_" + idc[:6], CX, 540, 60, ROJO, t, 1)
            return
        k = 1100 / src.shape[1]
        src = cv2.resize(src, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
        h, w = src.shape[:2]
        y0, x0 = 540 - h // 2, CX - w // 2
        a = src[..., 3:4]
        im[y0:y0 + h, x0:x0 + w] = im[y0:y0 + h, x0:x0 + w] * (1 - a) + src[..., 2::-1][..., :3] * a
    return _h(("tarjeta", idc), lambda: D.Hoja("com_" + idc, f, hierve=False))


def tele_h(clave, seg_fn, col=rgb("9a6238"), credito=None):
    """Tele de madera con un clip REAL en la pantalla (hoja viva). seg_fn(t) → segundo del clip. 960×540 de pantalla."""
    def f(im, t):
        forma(im, rrect(CX, 540, 1080, 650, 46), col, t, 820, tinta=8, sombra=(col * 0.6, 0, -26, 0.5), luz=(BLANCO, 0, 12, 0.2))
        forma(im, rrect(CX, 540, 990, 566, 30), TINTA, t, 821, tinta=4)
        fr = clip_cuadro(clave, seg_fn(t), 960, 540)
        im[270:810, 480:1440] = fr
        if credito:
            rotulo(im, credito, CX, 836, 26, BLANCO, t, 822)
    return _h(("tele", clave), lambda: D.Hoja("tele_" + clave, f, viva=True, caja=(380, 180, 1540, 900)))


def foto_h(archivo, ancho=1000, credito=None):
    """Foto real enmarcada en papel. Hoja fija."""
    def f(im, t):
        src = cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fotos", archivo))[..., ::-1].astype(np.float32) / 255
        src = cv2.resize(src, (ancho, int(src.shape[0] * ancho / src.shape[1])), interpolation=cv2.INTER_AREA)
        h = src.shape[0]
        pie = 54 if credito else 0
        forma(im, rrect(CX, 540 + pie / 2, ancho + 50, h + 50 + pie, 8), rgb("fbf7ee"), t, 830, tinta=5)
        im[540 - h // 2:540 - h // 2 + h, CX - ancho // 2:CX - ancho // 2 + ancho] = src
        if credito:
            rotulo(im, credito, CX, 540 + h / 2 + 36, 30, TINTA, t, 831, tinta=False)
    return _h(("foto", archivo), lambda: D.Hoja("foto_" + archivo, f, hierve=False))


def kuri_h(cara, nombre=None):
    return _h(("kuri", cara), lambda: D.Hoja("kuri_" + cara, lambda im, t: kuri(im, CX, 540, 2.0, t, cara=cara, aura=False, brazos=(0.9, 0.9) if cara == "feliz" else (0.4, 0.4))))


def H1(nombre, f, ax=960, ay=540, z=1.0, cx=960, cy=540, **k):
    return HZ(nombre, f, ax, ay, z, cx, cy, **k)


HO = dict(
    botella=H1("botella", lambda im, t: botella(im, t, 2), 960, 980), bot_corcho=H1("bot_corcho", lambda im, t: botella(im, t, 1), 960, 980),
    bot_sin=H1("bot_sin", lambda im, t: botella(im, t, 0), 960, 980),
    # la mitad de arriba en grande (acercamientos al cuello): mismo tamaño y ancla en el mundo que la entera
    top2=H1("top2", lambda im, t: botella(im, t, 2), 960, 980, 2.4, 960, 300), top1=H1("top1", lambda im, t: botella(im, t, 1), 960, 980, 2.4, 960, 300),
    top0=H1("top0", lambda im, t: botella(im, t, 0), 960, 980, 2.4, 960, 300),
    alambre=H1("alambre", alambre, 960, 205, 3.2, 960, 155),
    c_atras=H1("c_atras", corte_atras, 960, 980), c_liq=H1("c_liq", corte_liquido, 960, 980), c_frente=H1("c_frente", corte_frente, 960, 980),
    # la botella cortada, enorme (Kuri dentro): se ve de 560 a 980
    g_atras=H1("g_atras", corte_atras, 960, 980, 2.3, 960, 760, hierve=False), g_liq=H1("g_liq", corte_liquido, 960, 980, 2.3, 960, 760, hierve=False),
    g_frente=H1("g_frente", corte_frente, 960, 980, 2.3, 960, 760),
    llanta=H1("llanta", llanta, 960, 838), azucar=H1("azucar", azucar, z=2.4), burbuja=H1("burbuja", burbuja, z=2.0),
    pinguino=H1("pinguino", pinguino, 960, 800, 1.8, 960, 590), tapon=H1("tapon", tapon, 960, 260, 2.6, 960, 215), sable=H1("sable", sable, 960, 540, 1.1, 1240, 540),
    nube_a=H1("nube_a", nube(rgb("6fb4f2"), rgb("2f6fb8"), 510), z=1.5), nube_b=H1("nube_b", nube(rgb("f3f6f8"), rgb("a9b8c4"), 520), z=1.5),
    cristal=H1("cristal", cristal, z=2.2), chorro=H1("chorro", chorro, 960, 900, viva=True, caja=(700, 60, 1220, 960)), cuello=H1("cuello", cuello_grande, 960, 420),
    copa_a=H1("copa_a", copa_atras, 960, 985, 1.4, 960, 640), copa_l=H1("copa_l", copa_liquido, 960, 985, 1.4, 960, 640),
    copa_f=H1("copa_f", copa_frente, 960, 985, 1.4, 960, 640), fibra=H1("fibra", fibra),
    **{f"corcho{k}": H1(f"corcho{k}", (lambda k: lambda im, t: corcho(im, t, k))(k), 960, 250, 3.6, 960, 177) for k in range(4)},
    **{f"gas{k}": H1(f"gas{k}", (lambda k: lambda im, t: gasecito(im, t, k))(k), z=2.6) for k in range(4)},
    **{f"lev{k}": H1(f"lev{k}", (lambda k: lambda im, t: levadura(im, t, k))(k), z=2.4) for k in range(3)},
    **{f"cuch{k}": H1(f"cuch{k}", (lambda k: lambda im, t: cucharita(im, t, k))(k), 960, 330, 1.9, 960, 385) for k in range(2)},
)
