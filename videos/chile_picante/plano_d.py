# -*- coding: utf-8 -*-
"""PLANO D (escala) — ANIMACIÓN NUEVA #2: el MURO DE VASOS.
f0 laboratorio de 1912 en sepia: retrato real de Wilbur Scoville en camafeo; tres catadores con la lengua de fuera ·
f1 el chile rojo se vierte de vaso en vaso con agua y cubos de azúcar: el rojo se apaga vaso a vaso y los catadores pasan
de ¡! a ¿? · f2 cada vasito = mil diluciones: el jalapeño llena 8 y el Pepper X llena un MURO de 2 693 vasitos que barre la
pantalla con contador · f3 reloj que gira 3 h 30 (Ed Currie) y el Pepper X CORTADO: semillas ✗, parte blanca ✓ que brilla +
clip real del chile abierto · f4 tarjeta de Lino + «2 693 000» gigante con sus decimales; el chile se acerca: «¡MUÉRDELO!»."""
import math

import cv2
import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, curva, degradado, e_back, e_out, elipse, forma, lavado, lerp, linea,
                      mancha_pts, pr, rgb, rotulo, rrect, suave, terminar)
from comun import cache, ww
from personajes import BLANCO, exclama, pregunta
from personajes_ia import camafeo, retrato
from iconos_ia import marca_x, palomita, personita
from piezas_borra import clip_cuadro, cubo_azucar, tarjeta, tele
from piezas_chile import VERDE_J, VERDE_X, VERDE_X_OSC, chile_x, jalapeno
from piezas_picante import ORO, ROJO_A, reloj, vaso
from tarjetas_chile import TARJETAS

E = "escala"
T_INI = ww(E, 0, "y") - 0.2
tMide, tMiente, tAno, tScoville, tLenguas = (ww(E, 0, "mide"), ww(E, 0, "miente"), ww(E, 0, "mil"), ww(E, 0, "scoville"),
                                             ww(E, 0, "lenguas"))
tDisolvia, tAgua, tAzucar, tOtra, tCatadores, tNada = (ww(E, 1, "disolvia"), ww(E, 1, "agua"), ww(E, 1, "azucar"),
                                                       ww(E, 1, "otra"), ww(E, 1, "catadores"), ww(E, 1, "nada"))
tJalapeno, tOcho, tPepper, tRecord, tDos = (ww(E, 2, "jalapeno"), ww(E, 2, "ocho"), ww(E, 2, "pepper"), ww(E, 2, "record"),
                                            ww(E, 2, "dos"))
tCurrie, tArdio, tTres, tSemillas, tBlanca = (ww(E, 3, "currie"), ww(E, 3, "ardio"), ww(E, 3, "tres"), ww(E, 3, "semillas"),
                                              ww(E, 3, "blanca"))
tLino, tAhi, tDos2, tPromedio, tMuerdelo = (ww(E, 4, "lino"), ww(E, 4, "ahi"), ww(E, 4, "dos"), ww(E, 4, "promedio"),
                                            ww(E, 4, "muerdelo"))
T_FIN = ww("alarma", 0, "ahora")

SEPIA = rgb("efe0c2")
N_PX = 2693
COLS, FILAS = 86, 32


def _fondo():
    im = np.empty((H, W, 3), np.float32)
    degradado(im, rgb("f3e6cb"), rgb("e7d3ad"), 0, H)
    forma(im, rrect(W / 2, 980, W + 200, 260, 10), rgb("b98b5a"), 0.0, 1600, tinta=5, sombra=(rgb("8a6038"), 0, 30, 0.5))
    for k in range(3):                                                # repisas con frascos
        y = 210 + 0 * k
        forma(im, rrect(330 + 640 * k, 250, 420, 22, 6), rgb("9a6e44"), 0.0, 1610 + k, tinta=4)
        for j in range(4):
            x = 200 + 640 * k + 85 * j
            forma(im, rrect(x, 200, 50, 80, 12), rgb(["d9e7ea", "e8d8b0", "f0c8b8", "dfe8d0"][j]), 0.0, 1620 + 4 * k + j, tinta=3)
    rg = np.random.default_rng(1650)
    for k in range(8):
        lavado(im, mancha_pts(rg.uniform(0, W), rg.uniform(0, 800), rg.uniform(150, 320), 1650 + k, 0.3), rgb("e2cfa6"), 0.3,
               1650 + k, humedo=14)
    return im


def _muro():
    """Imagen (H, W, 4) con 2 693 vasitos y mapa de orden (cada píxel = índice de su vaso)."""
    img = np.zeros((H, W, 4), np.float32)
    rango = np.full((H, W), 1e9, np.float32)
    x0, y0, dx, dy = 50, 168, 21.4, 21.0
    k = 0
    orden = []
    for fila in range(FILAS):
        for col in range(COLS):
            orden.append((col + fila * 0.6, fila, col))
    orden.sort()
    for _, fila, col in orden:
        if k >= N_PX:
            break
        x, y = int(x0 + col * dx), int(y0 + fila * dy)
        cv2.rectangle(img, (int(x - dx / 2), int(y - dy / 2)), (int(x + dx / 2), int(y + dy / 2)), (0.93, 0.86, 0.72, 1.0), -1)
        pts = np.array([[x - 6, y + 8], [x + 6, y + 8], [x + 8, y - 8], [x - 8, y - 8]], np.int32)
        cv2.fillPoly(img, [np.array([[x - 5, y + 7], [x + 5, y + 7], [x + 6, y - 1], [x - 6, y - 1]], np.int32)],
                     (0.95, 0.72, 0.66, 1.0))
        cv2.polylines(img, [pts], True, (0.17, 0.13, 0.12, 1.0), 2, cv2.LINE_AA)
        cv2.rectangle(rango, (int(x - dx / 2), int(y - dy / 2)), (int(x + dx / 2), int(y + dy / 2)), float(k), -1)
        k += 1
    return img, rango


def muro():
    return cache("muro", _muro)


def _catadores(im, t, a):
    if a <= 0.01:
        return
    for k in range(3):
        x, y = 1180 + 170 * k, 760
        personita(im, x, y, 2.4 * a, t, seed=1660 + k)
        if t > tLenguas - 0.1:                                       # lengua de fuera
            forma(im, elipse(x, y + 16 * a, 12 * a, 9 * a * pr(t, tLenguas - 0.1, tLenguas + 0.2)), rgb("e5707e"), t, 1670 + k,
                  tinta=2)
        if tDisolvia < t < tOcho:
            if t < tNada - 0.1:
                exclama(im, x + 40, y - 110, 0.9, t, seed=1680 + k)
            else:
                pregunta(im, x + 40, y - 110, 0.9, t, seed=1685 + k)


def _vasos_dilucion(im, t, a):
    if a <= 0.01:
        return
    n_ok = int(clamp((t - tAgua) / 0.45, 0, 5)) + 1
    for k in range(min(n_ok, 6)):
        x = 260 + 150 * k
        rojo = 0.9 * (0.55 ** k)
        col = lerp(rgb("dfeef6"), ROJO_A, rojo)
        e = e_back(pr(t, tAgua - 0.2 + 0.45 * k, tAgua + 0.15 + 0.45 * k))
        vaso(im, x, 900, 1.0 * e * a, t, 0.72, col, seed=1700 + 7 * k)
    if t > tAzucar - 0.2:                                            # cubos de azúcar que caen
        for k in range(3):
            u = pr(t, tAzucar - 0.2 + 0.15 * k, tAzucar + 0.4 + 0.15 * k)
            if 0 < u < 1:
                cubo_azucar(im, 410 + 150 * k, lerp(500, 820, u * u), 0.9, t, seed=1720 + k, rot=u * 3)
        if t < tCatadores + 0.5:
            rotulo(im, "AGUA CON AZÚCAR", 640, 720, 70, rgb("3f6fb8"), t, 1730, esc=e_back(pr(t, tAzucar - 0.2, tAzucar + 0.1)),
                   alfa=1 - pr(t, tCatadores, tCatadores + 0.5))


def cuadro_crudo(t):
    im = cache("fondo_d", _fondo).copy()
    # f0-f1: Scoville + catadores + vasos
    a01 = 1 - pr(t, tJalapeno - 0.5, tJalapeno - 0.1)
    if a01 > 0:
        if t < tScoville:
            chile_x(im, 960, 560, 2.2 * e_back(pr(t, T_INI + 0.1, T_INI + 0.5)) * (1 - pr(t, tScoville - 0.3, tScoville)), t,
                    rot=0.3, seed=1740)
        if t > tMiente - 0.2 and t < tScoville:
            rotulo(im, "¿CUÁNTO MIENTE?", 960, 300, 90, ROJO_A, t, 1741, esc=e_back(pr(t, tMiente - 0.2, tMiente + 0.1)))
        if t > tAno - 0.2:
            img = retrato("scoville", 280, 340, sepia=True)
            camafeo(im, img, 420 if t > tDisolvia - 0.3 else 760, 380, 1.1 * e_back(pr(t, tScoville - 0.3, tScoville)) * a01, t,
                    nombre="WILBUR SCOVILLE", seed=1750)
            rotulo(im, "1912", 760 if t < tDisolvia - 0.3 else 420, 120, 96, rgb("8a5a2a"), t, 1751,
                   esc=e_back(pr(t, tAno - 0.2, tAno + 0.15)) * a01)
        _catadores(im, t, e_back(pr(t, tLenguas - 0.4, tLenguas)) * a01)
        _vasos_dilucion(im, t, e_back(pr(t, tDisolvia - 0.3, tDisolvia)) * a01)
    # f2: jalapeño 8 vasitos vs muro del Pepper X
    a2 = pr(t, tJalapeno - 0.4, tJalapeno) * (1 - pr(t, tCurrie - 0.4, tCurrie))
    if a2 > 0:
        lavado(im, np.array([(0, 0), (W, 0), (W, H), (0, H)], np.float32), SEPIA, 0.5 * a2, 1760, humedo=2)
        jalapeno(im, 200, 950, 2.3 * e_back(pr(t, tJalapeno - 0.4, tJalapeno)), t, rot=0.4, seed=1761)
        n8 = int(clamp((t - tOcho + 0.2) / 0.08, 0, 8))
        for k in range(n8):
            vaso(im, 400 + 62 * k, 990, 0.46, t, 0.6, rgb("f1b6a8"), seed=1762 + k)
        if t > tOcho - 0.1:
            rotulo(im, "8 000", 620, 880, 84, VERDE_J, t, 1771, esc=e_back(pr(t, tOcho - 0.1, tOcho + 0.2)))
        if t > tPepper - 0.3:
            img, rango = muro()
            n = N_PX * e_out(pr(t, tPepper, tDos + 1.8))
            m = (rango < n).astype(np.float32)[..., None] * img[..., 3:4] * a2
            im *= 1 - m
            im += img[..., :3] * m
            chile_x(im, 1700, 950, 1.3 * e_back(pr(t, tPepper - 0.3, tPepper)), t, rot=-0.3, seed=1772)
            cifra = int(n) * 1000
            forma(im, rrect(1250, 960, 620, 130, 24), BLANCO, t, 1773, tinta=4, alfa=a2)
            rotulo(im, f"{cifra:,}".replace(",", " "), 1250, 960, 96, ROJO_A, t, 1774, alfa=a2)
            if t > tRecord - 0.1:
                rotulo(im, "RÉCORD MUNDIAL", 1250, 840, 58, ORO, t, 1775, esc=e_back(pr(t, tRecord - 0.1, tRecord + 0.2)), alfa=a2)
        av = a2 * pr(t, tOcho, tOcho + 0.4)
        if av > 0:
            forma(im, rrect(960, 82, 760, 96, 24), BLANCO, t, 1777, tinta=4, alfa=av)
            rotulo(im, "1 VASITO = 1 000 VECES", 960, 82, 62, TINTA, t, 1776, tinta=False, alfa=av)
    # f3: reloj de Currie + el chile cortado
    a3 = pr(t, tCurrie - 0.4, tCurrie) * (1 - pr(t, tLino - 0.5, tLino - 0.1))
    if a3 > 0:
        corte = suave(pr(t, tSemillas - 0.6, tSemillas))
        if corte < 0.98:
            chile_x(im, 700, 560, 3.6 * (1 - 0.2 * corte), t, rot=0.1, seed=1780, brillo_f=pr(t, tArdio, tArdio + 0.4))
        if corte > 0.02:
            _corte_chile(im, 700, 560, 1.0 * corte, t, pr(t, tBlanca - 0.2, tBlanca + 0.3))
        if t > tArdio - 0.3:
            ang = 2 * math.pi * 3.5 * e_out(pr(t, tArdio, tTres + 0.8))
            reloj(im, 1500, 360, 150 * e_back(pr(t, tArdio - 0.3, tArdio)), t, ang, seed=1790)
            if t > tTres - 0.1:
                rotulo(im, "3 h 30 min", 1500, 580, 80, ROJO_A, t, 1791, esc=e_back(pr(t, tTres - 0.1, tTres + 0.2)))
            forma(im, rrect(1500, 140, 380, 86, 22), BLANCO, t, 1794, tinta=4, alfa=a3)
            rotulo(im, "ED CURRIE", 1500, 140, 62, TINTA, t, 1792, tinta=False, alfa=a3)
        if t > tBlanca - 0.3:
            fr = clip_cuadro("SCecAMygMBA", 299.5 + (t - tBlanca) * 0.6, 480, 270)
            tele(im, fr, 1500, 830, 0.95 * e_back(pr(t, tBlanca - 0.3, tBlanca)), t, seed=1793)
    # f4: Lino
    if t > tLino - 0.5:
        _, idl, *_ = TARJETAS["lino"]
        tarjeta(im, idl, 520, 330, 760, t, tLino - 0.45, T_FIN + 0.3)
        if t > tAhi - 0.2:
            e = e_back(pr(t, tAhi - 0.2, tAhi + 0.2))
            forma(im, rrect(1380, 360, 820 * e + 1, 210 * e + 1, 30), BLANCO, t, 1800, tinta=5)
            rotulo(im, "2 693 000", 1380, 330, int(120 * e) + 2, ROJO_A, t, 1801)
            dec = int(clamp((t - tPromedio) / 0.12, 0, 9)) if t > tPromedio else 0
            rotulo(im, "SHU" + (" ,0" + "0" * dec if dec else ""), 1380, 430, 54, TINTA, t, 1802, tinta=False)
        if t > tMuerdelo - 0.3:
            v = e_out(pr(t, tMuerdelo - 0.3, tMuerdelo + 0.5))
            chile_x(im, lerp(1400, 1050, v), lerp(820, 640, v), lerp(1.2, 4.6, v), t, rot=-0.4 + 0.3 * v, seed=1810)
            rotulo(im, "¡MUÉRDELO!", 1440, 960, 100, ROJO_A, t, 1811, rot=-0.05, esc=e_back(pr(t, tMuerdelo, tMuerdelo + 0.2)))
    return im


def _corte_chile(im, x, y, s, t, brilla):
    """Pepper X cortado a lo largo: cáscara, carne, PARTE BLANCA (placenta) que brilla y semillas marcadas con ✗."""
    from acuarela import tr
    T = lambda p: tr(np.asarray(p, np.float32), x, y, 3.4 * s, 0.1)
    CAS = [(-100, -36), (-50, -48), (10, -46), (60, -38), (100, -18), (128, 10), (118, 26), (80, 30), (30, 40), (-30, 42),
           (-80, 36), (-108, 10)]
    linea(im, T([(-104, -4), (-128, -16), (-140, -40)]), 30 * s, col=rgb("4f7a2e"), seed=1819, t=t)   # tallo
    forma(im, T(curva(CAS, 8, True)), VERDE_X, t, 1820, tinta=5, sombra=(VERDE_X_OSC, 0, 14, 0.5))
    forma(im, T(curva([(x * 0.86 - 2, y * 0.74) for x, y in CAS], 8, True)), rgb("f3f0c8"), t, 1821, tinta=2.4)
    plac = curva([(-90, -6), (-64, -16), (-34, -10), (-24, 0), (-34, 12), (-64, 16), (-90, 8)], 7, True)
    forma(im, T(plac), lerp(rgb("fbf8ee"), rgb("ffd8a0"), brilla), t, 1822, tinta=2.6)
    px, py = T([(-58, 0)])[0]
    if brilla > 0:
        brillo(im, px, py, 160 * s, rgb("ffb060"), 0.8 * brilla)
        rotulo(im, "PARTE BLANCA", px, py - 240 * s, 62, ROJO_A, t, 1823, esc=e_back(brilla))
        palomita(im, px + 230 * s, py - 240 * s, 1.0, t, seed=1824)
    for k in range(6):
        sx, sy = T([(-8 + 14 * k, -6 + 12 * (k % 2))])[0]
        forma(im, elipse(sx, sy, 16 * s, 12 * s), rgb("f2e6b0"), t, 1830 + k, tinta=2)
    if t > tSemillas - 0.2:
        sx, sy = T([(30, 34)])[0]
        rotulo(im, "SEMILLAS", sx + 60, sy + 120 * s, 58, TINTA, t, 1840, tinta=False, esc=e_back(pr(t, tSemillas - 0.2, tSemillas + 0.1)))
        marca_x(im, sx + 250, sy + 120 * s, 0.9, t, seed=1841)


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
