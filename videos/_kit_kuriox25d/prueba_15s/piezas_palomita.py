# -*- coding: utf-8 -*-
"""Piezas de la prueba 2.5D (palomita): cada función PINTA una hoja con el kit acuarela, centrada en (CX, CY) del cuadro.
Las hojas se colocan en el mundo con acuarela25d.Hoja(...).en(...)."""
import math

import numpy as np

from acuarela import (H, W, TINTA, brillo, curva, elipse, forma, lavado, linea, mancha_pts, rgb, rotulo, rrect, tr)
from personajes import BLANCO, kuri

CX, CY = W / 2, H / 2
AMBAR = rgb("e3a53c")
AMBAR_OSC = rgb("a8651f")
AMBAR_LUZ = rgb("fbe3a0")
CREMA = rgb("f6ecd2")
CREMA_OSC = rgb("dcc89c")
GERMEN = rgb("f2d36b")
AGUA = rgb("7cc4ec")
AGUA_OSC = rgb("3f8fc4")
ROJO = rgb("e0574a")
METAL = rgb("5d6670")
METAL_OSC = rgb("2f353d")
PAPEL_COL = (0.95, 0.91, 0.83)


def _grano_pts(s=1.0, mitad=0):
    """Silueta de grano de maíz palomero (gota con punta abajo). mitad = -1 izquierda, 1 derecha, 0 entero."""
    ctrl = [(0, -150), (78, -128), (112, -40), (96, 60), (40, 140), (0, 158), (-40, 140), (-96, 60), (-112, -40), (-78, -128)]
    p = curva(ctrl, 10, True) * s
    return p


def grano(im, t, s=1.0, seed=0, giro=0.0):
    """Grano entero, cáscara ámbar brillante con su germen claro en la punta."""
    p = tr(_grano_pts(s), CX, CY, 1, giro)
    forma(im, p, AMBAR, t, seed, tinta=5 * s, sombra=(AMBAR_OSC, 22 * s, 26 * s, 0.6), luz=(AMBAR_LUZ, -26 * s, -34 * s, 0.55))
    g = tr(curva([(0, 40), (34, 90), (14, 138), (-14, 138), (-34, 90)], 6, True) * s, CX, CY, 1, giro)
    forma(im, g, GERMEN, t, seed + 1, tinta=3 * s, alfa=0.8)
    linea(im, tr(curva([(-50, -100), (-62, -40)], 4) * s, CX, CY, 1, giro), 7 * s, col=BLANCO, seed=seed + 2, t=t, alfa=0.7)


def cascara(im, t, lado=1, s=1.0, seed=10):
    """Media cáscara (pericarpio) vista de frente: ámbar translúcido con veta."""
    x = np.array(_grano_pts(s))
    q = x[x[:, 0] * lado >= -0.5]            # orden de la curva: el corte recto lo cierra solo
    p = q + (CX, CY)
    forma(im, p, AMBAR, t, seed, tinta=5 * s, alfa=0.92, sombra=(AMBAR_OSC, 18 * lado * s, 20 * s, 0.5),
          luz=(AMBAR_LUZ, -14 * lado * s, -30 * s, 0.5))
    for k in range(3):
        linea(im, [(CX + lado * (20 + 22 * k) * s, CY - 110 * s), (CX + lado * (30 + 24 * k) * s, CY + 100 * s)], 2.2 * s,
              col=AMBAR_OSC, seed=seed + 3 + k, t=t, alfa=0.45)


def endospermo(im, t, s=1.0, seed=20):
    """El relleno de almidón (crema) con sus granitos hexagonales."""
    p = _grano_pts(s * 0.88) + (CX, CY)
    forma(im, p, CREMA, t, seed, tinta=4 * s, sombra=(CREMA_OSC, 14 * s, 18 * s, 0.5))
    rg = np.random.default_rng(seed)
    for k in range(26):
        x, y = rg.uniform(-70, 70) * s, rg.uniform(-110, 95) * s
        if (x / (90 * s)) ** 2 + (y / (130 * s)) ** 2 > 0.8:
            continue
        a = np.linspace(0, 2 * math.pi, 7)[:-1] + rg.uniform(0, 1)
        r = rg.uniform(9, 14) * s
        linea(im, np.stack([CX + x + r * np.cos(a), CY + y + r * np.sin(a)], 1), 1.8 * s, col=CREMA_OSC * 0.8,
              seed=seed + 5 + k, t=t, cerrado=True, alfa=0.7)


def germen(im, t, s=1.0, seed=30):
    g = curva([(0, 40), (38, 92), (16, 142), (-16, 142), (-38, 92)], 6, True) * s + (CX, CY)
    forma(im, g, GERMEN, t, seed, tinta=4 * s, sombra=(rgb("c99a2a"), 8 * s, 10 * s, 0.5))


def gota_agua(im, t, s=1.0, seed=40):
    p = curva([(0, -34), (20, 4), (0, 24), (-20, 4)], 6, True) * s + (CX, CY)
    forma(im, p, AGUA, t, seed, tinta=3.2 * s, alfa=0.9, sombra=(AGUA_OSC, 6 * s, 8 * s, 0.6), amp=0.5)
    brillo(im, CX - 6 * s, CY - 8 * s, 6 * s, BLANCO, 0.9)


def vapor_bola(im, t, s=1.0, seed=50):
    p = mancha_pts(CX, CY, 34 * s, seed, irreg=0.22)
    forma(im, p, rgb("fffdf6"), t, seed, tinta=2.2 * s, alfa=0.88, mota=0.15, tinta_col=rgb("8a8070"))
    linea(im, curva([(CX - 14 * s, CY - 6 * s), (CX, CY - 16 * s), (CX + 12 * s, CY - 4 * s)], 4), 2.4 * s, seed=seed + 1, t=t,
          alfa=0.5)


def _silueta_palomita(s, seed):
    import cv2
    lob = [(0, 0, 150), (-120, -40, 110), (110, -60, 115), (-60, -140, 100), (70, -150, 95), (-130, 70, 90), (120, 80, 95),
           (0, 120, 100)]
    m = np.zeros((H, W), np.uint8)
    for k, (x, y, r) in enumerate(lob):
        q = np.round(mancha_pts(CX + x * s, CY + y * s, r * s, seed + k, irreg=0.16)).astype(np.int32)
        cv2.fillPoly(m, [q], 255)
    c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(c, key=len)[:, 0, :].astype(np.float32)
    return c[:: max(1, len(c) // 160)], lob


def palomita(im, t, s=1.0, seed=60):
    """La palomita reventada: UNA silueta de espuma con un solo contorno; los lóbulos van como sombra y pliegues por dentro."""
    sil, lob = _silueta_palomita(s, seed)
    forma(im, sil, rgb("fffaf0"), t, seed, tinta=5 * s, sombra=(rgb("e6d3a4"), 22 * s, 30 * s, 0.75),
          luz=(BLANCO, -14 * s, -18 * s, 0.45))
    for k, (x, y, r) in enumerate(lob[1:]):
        a0 = math.atan2(y, x) + math.pi * 0.55
        a = np.linspace(a0, a0 + 1.4, 6)
        linea(im, np.stack([CX + (x + 0.75 * r * np.cos(a)) * s, CY + (y + 0.75 * r * np.sin(a)) * s], 1), 3.2 * s,
              seed=seed + 30 + k, t=t, alfa=0.55)
        lavado(im, mancha_pts(CX + (x + 0.3 * r) * s, CY + (y + 0.35 * r) * s, 0.5 * r * s, seed + 40 + k), rgb("ead9b0"), 0.35,
               seed + 40 + k, humedo=6)
    for k, (x, y, rt) in enumerate([(-34, 150, 0.4), (30, 160, -0.6)]):
        forma(im, tr(curva([(0, -16), (22, 0), (0, 14), (-18, 0)], 5, True), CX + x * s, CY + y * s, s, rt), AMBAR, t,
              seed + 20 + k, tinta=2.6 * s)


def olla(im, t, seed=70):
    """Fondo: el interior de una olla (pared de metal en acuarela) con el brillo del fuego abajo."""
    lavado(im, mancha_pts(CX, CY + 80, 900, seed, irreg=0.05, ry=470), METAL, 0.85, seed, humedo=16)
    lavado(im, mancha_pts(CX, CY + 300, 860, seed + 1, irreg=0.06, ry=260), METAL_OSC, 0.55, seed + 1, humedo=18)
    for k in range(5):
        linea(im, curva([(CX - 760 + 40 * k, CY - 380 + 120 * k), (CX, CY - 330 + 130 * k), (CX + 760 - 40 * k, CY - 380 + 120 * k)], 6),
              3.0, col=METAL_OSC, seed=seed + 5 + k, t=t, alfa=0.35)


def borde_olla(im, t, seed=80):
    """Labio delantero de la olla (tapa lo de abajo y da el primer plano)."""
    p = np.vstack([curva([(CX - 1100, CY + 260), (CX, CY + 420), (CX + 1100, CY + 260)], 10), [[CX + 1100, H + 200], [CX - 1100, H + 200]]])
    forma(im, p, rgb("7b8590"), t, seed, tinta=6, sombra=(METAL_OSC, 0, -40, 0.6), luz=(BLANCO, 0, 30, 0.3))


def fondo_cocina(im, t, seed=90):
    """Lejos: azulejo y pared cálida, pintados flojos (se ven con bruma y desenfoque)."""
    lavado(im, np.array([[0, 0], [W, 0], [W, H], [0, H]], np.float32), rgb("e8c79a"), 0.55, seed, humedo=0)
    for i in range(9):
        for j in range(5):
            lavado(im, rrect(110 + 220 * i, 110 + 220 * j, 196, 196, 26), rgb("9fc7c9") if (i + j) % 2 else rgb("f1e2c4"), 0.6,
                   seed + i * 7 + j, humedo=6)
    brillo(im, CX, H + 60, 700, rgb("ffb45a"), 0.35)


def sarten(im, t, seed=130):
    """Suelo: el fondo de la sartén, un disco de metal pintado (la hoja se acuesta con rx = -90)."""
    forma(im, elipse(CX, CY, 520, 520), rgb("6f7882"), t, seed, tinta=7, sombra=(METAL_OSC, 0, 60, 0.5), luz=(BLANCO, 0, -80, 0.18))
    for k in range(6):
        r = 120 + 70 * k
        linea(im, elipse(CX, CY, r, r, n=80), 2.2, col=METAL_OSC, seed=seed + 1 + k, t=t, cerrado=True, alfa=0.25)
    lavado(im, mancha_pts(CX + 120, CY - 140, 210, seed + 9), rgb("c9b38a"), 0.35, seed + 9)


def llama_luz(im, t, seed=100):
    """Resplandor del fuego bajo la olla: luz que suma (no tapa)."""
    brillo(im, CX, CY + 250, 420, rgb("ff9a3c"), 0.55)
    brillo(im, CX, CY + 300, 200, rgb("ffd36b"), 0.5)


def pastel(im, t, k, seed=110):
    """Disco de datos: el grano entero (crema) con su rebanada de agua 14 % (Gökmen 2004). k = 0..10 rebanada que crece."""
    r = 170
    forma(im, elipse(CX, CY, r, r), CREMA, t, seed, tinta=5, sombra=(CREMA_OSC, 14, 16, 0.5))
    u = 0.14 * k / 10
    if u > 0.004:
        a = np.linspace(-math.pi / 2, -math.pi / 2 + 2 * math.pi * u, 24)
        p = np.vstack([[CX, CY], np.stack([CX + r * np.cos(a), CY + r * np.sin(a)], 1)])
        forma(im, p, AGUA, t, seed + 1, tinta=4)
    rotulo(im, "14 %", CX, CY + 2, 92, AGUA_OSC * 0.9, t, seed + 2)
    rotulo(im, "AGUA", CX, CY + r + 64, 64, AGUA_OSC * 0.9, t, seed + 3)


def termometro(im, t, k, seed=120):
    """Termómetro grande (k = 0..12 → nivel) con «180 °C» al llegar (Virot y Ponomarenko 2015)."""
    s = 2.2
    x, y = CX, CY + 160
    forma(im, rrect(x, y - 90 * s, 44 * s, 200 * s, 22 * s), BLANCO, t, seed, tinta=4 * s, sombra=(CREMA_OSC, 8, 10, 0.5))
    forma(im, elipse(x, y + 20 * s, 34 * s, 34 * s), ROJO, t, seed + 1, tinta=4 * s)
    h = 170 * s * (k / 12)
    if h > 4:
        forma(im, rrect(x, y - h / 2, 18 * s, h + 10 * s, 9 * s), ROJO, t, seed + 2, tinta=0)
    for j in range(5):
        linea(im, [(x + 10 * s, y - 40 * s - 30 * s * j), (x + 22 * s, y - 40 * s - 30 * s * j)], 2.4 * s, seed=seed + 3 + j, t=t)
    if k >= 12:
        rotulo(im, "180 °C", x, y - 232 * s, 96, ROJO, t, seed + 9)


def letrero(texto, px, col, seed):
    def p(im, t):
        rotulo(im, texto, CX, CY, px, col, t, seed)
    return p


def kuri_hoja(caras):
    """Kuri en hoja propia; k = índice de cara."""
    def p(im, t, k):
        kuri(im, CX, CY, 1.6, t, cara=caras[k], brazos=(0.9, 0.2) if k == 1 else (0.5, 0.5), luz=1.0)
    return p
