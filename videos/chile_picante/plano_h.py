# -*- coding: utf-8 -*-
"""PLANO H (cierre f0-f3).
f0 Santaclaus: la goma azul se pone triste («duras palabras») y el calendario de 365 días con UNA sola noche encendida
(gorrito navideño encima) · f1 Héctor: la goma se voltea y brilla su lado azul · ¡GRACIAS! · la niña llora frente a la salsa
porque el vapor de la capsaicina le sube a los ojos · f2 Kuri con el montón de comentarios + la pregunta con sus opciones
(chile · leche · agua · ?) · f3 botón SUSCRÍBETE que Kuri aprieta y el amigo que apaga el chile con agua (y no se le apaga)."""
import math

import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, curva, degradado, e_back, e_out, elipse, forma, lavado, lerp, linea,
                      mancha_pts, pr, rgb, rotulo, rrect, suave, terminar)
from comun import cache, ww
from personajes import BLANCO, AMARILLO, corazon, gota, kuri, pregunta
from personajes_ia import nina
from iconos_ia import palomita, personita
from piezas_borra import tarjeta
from piezas_chile import chile_x, llamas
from piezas_picante import LECHE, ROJO_A, AZUL_A, goma_cara, vaso
from tarjetas_chile import TARJETAS
from utileria import vapor

C = "cierre"
T_INI = ww(C, 0, "santaclaus") - 0.4
tSanta, tGomaS, tPorqueria, tDuras, tAlguien, tUna, tNoche, tAno = (
    ww(C, 0, "santaclaus"), ww(C, 0, "goma"), ww(C, 0, "porqueria"), ww(C, 0, "duras"), ww(C, 0, "alguien"), ww(C, 0, "una", 1),
    ww(C, 0, "noche"), ww(C, 0, "ano"))
tHector, tAzul, tPrimaria, tGraciasH, tTarde, tHoy, tLloran, tSalsa = (
    ww(C, 1, "hector"), ww(C, 1, "azul"), ww(C, 1, "primaria"), ww(C, 1, "gracias"), ww(C, 1, "tarde"), ww(C, 1, "hoy"),
    ww(C, 1, "lloran"), ww(C, 1, "salsa"))
tTus, tLeemos, tCuentanos, tCual, tPicanteQ, tTomaste = (
    ww(C, 2, "tus"), ww(C, 2, "leemos"), ww(C, 2, "cuentanos"), ww(C, 2, "cual"), ww(C, 2, "picante"), ww(C, 2, "tomaste"))
tSi, tSuscribete, tCompartelo, tApaga, tAgua = (ww(C, 3, "si"), ww(C, 3, "suscribete"), ww(C, 3, "compartelo"), ww(C, 3, "apaga"),
                                               ww(C, 3, "agua"))
ROJO_R = rgb("d8322a")
ROJO_R_OSC = rgb("9a1e18")


def _fondo():
    im = np.empty((H, W, 3), np.float32)
    degradado(im, rgb("fbf1dc"), rgb("f1dfbd"), 0, H)
    rg = np.random.default_rng(5101)
    for k in range(9):
        lavado(im, mancha_pts(rg.uniform(0, W), rg.uniform(0, H), rg.uniform(160, 320), 5101 + k, 0.3), rgb("ecd3a6"), 0.3,
               5101 + k, humedo=14)
    return im


def _gorrito(im, x, y, s, t, seed):
    forma(im, curva([(x - 40 * s, y), (x + 40 * s, y), (x + 10 * s, y - 70 * s), (x + 50 * s, y - 60 * s)], 6, True), ROJO_A, t,
          seed, tinta=3)
    forma(im, rrect(x, y, 96 * s, 22 * s, 10 * s), BLANCO, t, seed + 1, tinta=3)
    forma(im, elipse(x + 52 * s, y - 60 * s, 13 * s, 13 * s), BLANCO, t, seed + 2, tinta=3)


def _f0(im, t):
    a = pr(t, T_INI, T_INI + 0.4) * (1 - pr(t, tHector - 0.5, tHector - 0.1))
    if a <= 0.01:
        return
    _, ids, *_ = TARJETAS["santa"]
    tarjeta(im, ids, 560, 280, 760, t, tSanta - 0.45, tHector - 0.2)
    eg = e_back(pr(t, tGomaS - 0.3, tGomaS))
    triste = t > tDuras - 0.2
    goma_cara(im, 520, 700, 1.6 * eg * a + 0.01, t, seed=5200, cara="triste" if triste else "feliz")
    if triste:
        u = ((t - tDuras) * 0.8) % 1
        gota(im, 470, 720 + 30 * u, 0.5, t, seed=5201, alfa=a)
    # calendario de 365 días con una sola noche
    if t > tAlguien - 0.5:
        ec = e_back(pr(t, tAlguien - 0.5, tAlguien))
        cx, cy = 1380, 560
        forma(im, rrect(cx, cy, 760 * ec + 1, 560 * ec + 1, 22), BLANCO, t, 5210, tinta=5, alfa=a)
        cols, paso = 25, 26
        x0, y0 = cx - (cols - 1) * paso / 2, cy - 200
        aparece = e_out(pr(t, tAlguien, tUna + 0.2))
        n = int(365 * aparece)
        for k in range(n):
            c, f = k % cols, k // cols
            x, y = x0 + c * paso, y0 + f * paso
            lit = k == 358                                          # 24 de diciembre
            col = ROJO_A if (lit and t > tNoche - 0.2) else rgb("e3ddd0")
            forma(im, rrect(x, y, 20, 20, 4), col, t, 5220 + k, tinta=1.2 if not lit else 2.4, alfa=a, amp=0.4)
            if lit and t > tNoche - 0.2:
                brillo(im, x, y, 40, AMARILLO, 0.6 * pr(t, tNoche - 0.2, tNoche + 0.2))
                _gorrito(im, x + 4, y - 14, 0.5 * e_back(pr(t, tNoche - 0.2, tNoche + 0.1)), t, 5600)
        if t > tAno - 0.2:
            forma(im, rrect(cx, 940, 520, 96, 22), BLANCO, t, 5610, tinta=4, alfa=a)
            rotulo(im, "1 NOCHE DE 365", cx, 940, 62, ROJO_A, t, 5611, esc=e_back(pr(t, tAno - 0.2, tAno + 0.1)), alfa=a)


def _f1(im, t):
    a = pr(t, tHector - 0.4, tHector) * (1 - pr(t, tTus - 0.5, tTus - 0.1))
    if a <= 0.01:
        return
    _, idh, *_ = TARJETAS["hector"]
    tarjeta(im, idh, 560, 280, 760, t, tHector - 0.45, tTus - 0.2)
    # la goma se voltea y brilla el lado azul
    goma_cara(im, 460, 680, 1.6 * a + 0.01, t, seed=5300)
    if t > tAzul - 0.1:
        f = pr(t, tAzul - 0.1, tAzul + 0.3) * (1 - pr(t, tHoy - 0.4, tHoy))
        brillo(im, 540, 680, 120, rgb("7fa8ff"), 0.6 * f)
        forma(im, rrect(560, 880, 420, 84, 20), BLANCO, t, 5301, tinta=4, alfa=a * f)
        rotulo(im, "LADO AZUL = TINTA", 560, 880, 46, rgb("3f6fb8"), t, 5302, alfa=a * f)
    if tGraciasH - 0.2 < t < tHoy:
        e = e_back(pr(t, tGraciasH - 0.2, tGraciasH + 0.1))
        corazon(im, 880, 640, 2.6 * e, t, seed=5303, col=ROJO_A)
        rotulo(im, "¡GRACIAS!", 880, 480, int(80 * e) + 2, ROJO_A, t, 5304, rot=-0.04)
        if t > tTarde - 0.2:
            rotulo(im, "NUNCA ES TARDE", 880, 800, 50, TINTA, t, 5305, tinta=False, esc=e_back(pr(t, tTarde - 0.2, tTarde + 0.1)))
    # la niña frente a la salsa: el vapor le sube a los ojos
    if t > tHoy - 0.5:
        en = e_back(pr(t, tHoy - 0.5, tHoy))
        llora = t > tLloran - 0.2
        nina(im, 1420, 700, 2.4 * en + 0.01, t, cara="apretados" if llora else "normal", boca="o" if llora else "sonrisa",
             brazos=(0.3, 0.3), seed=5310)
        forma(im, elipse(1420, 900, 200 * en + 1, 60 * en + 1), rgb("c0392b"), t, 5320, tinta=5, sombra=(ROJO_R_OSC, 0, 14, 0.5))
        forma(im, elipse(1420, 885, 160 * en + 1, 34 * en + 1), rgb("e8572c"), t, 5321, tinta=2)
        vapor(im, 1420, 840, 1.2 * en, t, n=4, seed=5322, alfa=0.8)
        if llora:
            for i, d in enumerate((-1, 1)):
                x, y = 1420 + d * 27 * 2.4, 700 - 100 * 2.4
                u = ((t - tLloran) * 0.8 + i * 0.5) % 1
                gota(im, x + d * 8, y + 30 + 40 * u, 0.4, t, seed=5330 + i)
        if t > tSalsa - 0.2:
            forma(im, rrect(1420, 1010, 300, 76, 20), BLANCO, t, 5340, tinta=4)
            rotulo(im, "LA SALSA", 1420, 1010, 50, ROJO_A, t, 5341, esc=e_back(pr(t, tSalsa - 0.2, tSalsa + 0.1)))


def _f2(im, t):
    a = pr(t, tTus - 0.4, tTus) * (1 - pr(t, tSi - 0.4, tSi))
    if a <= 0.01:
        return
    # Kuri con el montón de comentarios
    e = e_back(pr(t, tTus - 0.4, tTus))
    for k in range(6):
        u = pr(t, tTus + 0.12 * k, tTus + 0.3 + 0.12 * k)
        forma(im, rrect(360 + 6 * k, 880 - 40 * k, 360 * e_back(u) + 1, 60, 10, 0.05 * (k % 2 - 0.5)),
              rgb(["2a2a2e", "33333a", "2a2a2e", "3a3a40", "2a2a2e", "33333a"][k]), t, 5400 + k, tinta=3, alfa=a)
        for j in range(3):
            linea(im, [(240 + 6 * k, 870 - 40 * k + 8 * j - 8), (440 + 6 * k - 30 * j, 870 - 40 * k + 8 * j - 8)], 3,
                  col=rgb("bdbdc4"), seed=5410 + 3 * k + j, t=t, alfa=a * u)
    kuri(im, 380, 500 + 8 * math.sin(t * 2.5), 1.5 * e * a + 0.01, t, cara="feliz", brazos=(1.2, 1.2), seed=5420)
    if t > tLeemos - 0.2:
        rotulo(im, "¡LOS LEEMOS TODOS!", 420, 150, 70, ROJO_A, t, 5421, rot=-0.03, esc=e_back(pr(t, tLeemos - 0.2, tLeemos + 0.1)),
               alfa=a)
    # la pregunta
    if t > tCual - 0.4:
        eq = e_back(pr(t, tCual - 0.4, tCual))
        cx, cy = 1260, 420
        forma(im, rrect(cx, cy, 1040 * eq + 1, 300 * eq + 1, 30), BLANCO, t, 5430, tinta=5, alfa=a,
              sombra=(rgb("d8c8a0"), 0, 20, 0.5))
        rotulo(im, "¿EL CHILE MÁS PICANTE", cx, cy - 60, int(64 * eq) + 2, ROJO_A, t, 5431, alfa=a)
        rotulo(im, "QUE TE HAS COMIDO?", cx, cy + 30, int(64 * eq) + 2, ROJO_A, t, 5432, alfa=a)
        chile_x(im, cx - 380, cy + 110, 1.6 * eq, t, rot=-0.3, seed=5433, col=ROJO_R, col_osc=ROJO_R_OSC)
    if t > tTomaste - 0.4:
        et = e_back(pr(t, tTomaste - 0.4, tTomaste))
        for k, (liq, lab) in enumerate(((LECHE, "LECHE"), (AZUL_A, "AGUA"), (None, "¿...?"))):
            x = 960 + 300 * k
            ek = e_back(pr(t, tTomaste - 0.4 + 0.15 * k, tTomaste + 0.15 * k))
            if liq is not None:
                vaso(im, x, 900, 0.9 * ek, t, 0.75, liq, seed=5440 + 5 * k)
            else:
                pregunta(im, x, 800, 1.4 * ek, t, seed=5450)
            rotulo(im, lab, x, 960, 44, TINTA, t, 5455 + k, tinta=False, esc=ek, alfa=a)
        rotulo(im, "¿Y QUÉ TOMASTE?", 1260, 690, 56, rgb("3f6fb8"), t, 5460, esc=et, alfa=a)


def _f3(im, t):
    a = pr(t, tSi - 0.3, tSi + 0.1)
    if a <= 0.01:
        return
    # botón SUSCRÍBETE que Kuri aprieta
    aprieta = pr(t, tSuscribete - 0.1, tSuscribete + 0.15) * (1 - pr(t, tSuscribete + 0.25, tSuscribete + 0.5))
    e = e_back(pr(t, tSi - 0.3, tSi + 0.1))
    bs = (1 - 0.1 * aprieta) * e
    forma(im, rrect(620, 420, 620 * bs + 1, 150 * bs + 1, 40), ROJO_A, t, 5500, tinta=5, sombra=(rgb("9a2020"), 0, 18, 0.6))
    rotulo(im, "SUSCRÍBETE", 620, 420, int(84 * bs) + 2, BLANCO, t, 5501)
    if t > tSuscribete + 0.15:
        palomita(im, 1010, 400, 0.8 * e_back(pr(t, tSuscribete + 0.15, tSuscribete + 0.4)), t, seed=5502)
    kx = lerp(380, 560, suave(pr(t, tSuscribete - 0.5, tSuscribete - 0.1)))
    kuri(im, kx, 650 - 60 * aprieta, 1.3 * e + 0.01, t, cara="feliz", brazos=(2.3, 2.3) if aprieta > 0 else (0.6, 0.6), seed=5503)
    # el amigo que apaga el chile con agua (y no se le apaga)
    if t > tCompartelo - 0.4:
        ec = e_back(pr(t, tCompartelo - 0.4, tCompartelo))
        personita(im, 1420, 600, 3.6 * ec + 0.01, t, seed=5510)
        vaso(im, 1580, 800, 0.8 * ec, t, 0.6 - 0.3 * pr(t, tApaga, tAgua + 0.6), AZUL_A, seed=5511)
        if t > tApaga - 0.2:
            llamas(im, 1420, 560, 0.6 * e_back(pr(t, tApaga - 0.2, tApaga + 0.2)), t, n=4, seed=5512)
        forma(im, rrect(1420, 230, 560, 90, 22), BLANCO, t, 5513, tinta=4)
        rotulo(im, "COMPÁRTELO CON ÉL", 1420, 230, int(56 * ec) + 2, rgb("3f6fb8"), t, 5514)
        if t > tAgua - 0.1:
            forma(im, rrect(1420, 960, 520, 84, 20), BLANCO, t, 5515, tinta=4)
            rotulo(im, "AGUA = NO SIRVE", 1420, 960, 54, ROJO_A, t, 5516, esc=e_back(pr(t, tAgua - 0.1, tAgua + 0.2)))


def cuadro_crudo(t):
    im = cache("fondo_h", _fondo).copy()
    _f0(im, t)
    _f1(im, t)
    _f2(im, t)
    _f3(im, t)
    return im


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
