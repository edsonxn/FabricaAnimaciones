# -*- coding: utf-8 -*-
"""PLANO A (gancho, frase 0): salón de clases noventero. La niña en su pupitre busca en el estuche (la mano TOCA el cierre)
y, con anticipación, levanta el BORRATINTAS en arco por encima de la cabeza: destello en capas (halo + rayos + chispas) y
rótulo «EL BORRATINTAS». El brazo es brazo_ik + mitón (piezas_chile): la mano agarra el plumón con el pulgar por delante."""
import math

import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, cinta, curva, e_back, e_out, elipse, forma, lavado, lerp, linea, mancha_pts,
                      pr, rayos, rgb, rotulo, rrect, suave, terminar)
from comun import cache, ww
from personajes import BLANCO, ROSA
from personajes_ia import SUETER, nina
from piezas_borra import AZUL_REAL, borratintas, destellos
from piezas_chile import brazo_ik, mano

T_INI = 0.0
G = "gancho"
tEscuela, tSeguro, tTuviste, tBorr = ww(G, 0, "escuela"), ww(G, 0, "seguro"), ww(G, 0, "tuviste"), ww(G, 0, "borratintas")
T_FIN = ww(G, 1, "te")

NX, NY, NS = 800, 860, 2.9
MESA = 820
SM = 0.9 * NS
HOMBRO = (NX + 40 * NS, NY - 40 * NS)
ESTUCHE = (1190, 868)
MADERA, MADERA_OSC = rgb("c98f55"), rgb("8a5a34")
PIZARRON = rgb("3f6b52")


def _salon():
    im = np.empty((H, W, 3), np.float32)
    im[:] = rgb("f3e7cf")
    lavado(im, np.array([(0, 0), (W, 0), (W, 760), (0, 790)], np.float32), rgb("ecd3a8"), 0.5, 9100, humedo=16)
    # pizarrón con gis
    forma(im, rrect(1330, 330, 980, 470, 10), PIZARRON, 0.0, 9101, tinta=5, mota=0.7, sombra=(PIZARRON * 0.7, 0, 18, 0.5))
    linea(im, [(860, 580), (1800, 580)], 14, col=MADERA, seed=9102, t=0.0, punta=False)
    rotulo(im, "Lunes 14 de octubre", 1300, 190, 46, rgb("f2f2ea"), 0.0, 9103, tinta=False, fuente="Inkfree.ttf", alfa=0.85)
    rotulo(im, "Dictado:", 1080, 290, 44, rgb("f2f2ea"), 0.0, 9104, tinta=False, fuente="Inkfree.ttf", alfa=0.85)
    for k in range(3):
        linea(im, [(1000, 370 + 50 * k), (1600 - 120 * k, 370 + 50 * k)], 4, col=rgb("dfe6df"), seed=9105 + k, t=0.0, alfa=0.35)
    # ventana con luz a la izquierda
    lavado(im, np.array([(70, 110), (420, 110), (420, 520), (70, 520)], np.float32), rgb("fff1c8"), 0.85, 9110, humedo=8)
    linea(im, [(245, 110), (245, 520)], 8, col=MADERA, seed=9111, t=0.0, punta=False)
    linea(im, [(70, 315), (420, 315)], 8, col=MADERA, seed=9112, t=0.0, punta=False)
    brillo(im, 245, 315, 330, rgb("fff0c0"), 0.3)
    # pupitre (frente): tablero + cara frontal
    lavado(im, np.array([(0, MESA), (W, MESA - 10), (W, MESA + 70), (0, MESA + 80)], np.float32), rgb("deb27a"), 0.95, 9120, humedo=8)
    lavado(im, np.array([(0, MESA + 78), (W, MESA + 68), (W, H), (0, H)], np.float32), MADERA, 0.95, 9121, humedo=10)
    for k in range(5):
        y0 = MESA + 110 + k * 40
        lavado(im, cinta(curva([(0, y0), (W * 0.4, y0 + 6), (W, y0 - 4)], 6), 4, 4), MADERA_OSC, 0.3, 9130 + k)
    return im


def salon():
    return cache("salon_a", _salon)


def estuche(im, t, abre):
    x, y = ESTUCHE
    forma(im, rrect(x, y, 300, 92, 40), rgb("e35d4a"), t, 9200, tinta=4, sombra=(rgb("a83a2e"), 0, 16, 0.5),
          luz=(BLANCO, -20, -18, 0.25))
    linea(im, curva([(x - 130, y - 30), (x, y - 40 - 10 * abre), (x + 130, y - 30)], 6), 5, seed=9201, t=t)   # cierre
    forma(im, rrect(x - 120 + 200 * abre, y - 34, 18, 26, 4), rgb("c7c9cf"), t, 9202, tinta=2.6)              # jalador
    if abre > 0.3:                                                                                           # lápices que asoman
        for k, c in enumerate((rgb("f2c93a"), rgb("5aa04a"), rgb("3a62d6"))):
            forma(im, rrect(x - 60 + 50 * k, y - 50 - 14 * k * abre, 18, 60, 6), c, t, 9210 + k, tinta=2.4)


def _cuaderno(im, t):
    pts = np.array([(260, MESA + 20), (700, MESA + 10), (740, MESA + 64), (230, MESA + 74)], np.float32)
    forma(im, pts, rgb("fbf8ef"), t, 9300, tinta=3.6)
    for k in range(3):
        linea(im, [(300 + 4 * k, MESA + 32 + 12 * k), (660 - 4 * k, MESA + 28 + 12 * k)], 3, col=rgb("2f4fb8"), seed=9301 + k, t=t,
              alfa=0.6)


L1, L2 = 170, 165                    # brazo de largo FIJO (§R75: la mano y el brazo no cambian de tamaño)
R_GIRO = 333                         # casi estirado: al girar desde el hombro el codo no salta de lado
TH0, TH1 = 0.35, -1.0                # ángulo del brazo: de «sacar a la derecha» a «arriba, junto a la cabeza»
CLAVES = [   # (t, muñeca, ángulo, cierre, arco) — fase baja: va al estuche y saca el plumón hacia la derecha
    (0.0, (1080, 880), -0.15, 0.25, 0),
    (tTuviste - 0.15, (1095, 898), -0.1, 0.2, 0),                  # anticipación: baja antes de ir al estuche
    (tTuviste + 0.35, (1120, 840), -0.05, 0.75, 30),               # agarra dentro del estuche
    (tBorr - 0.22, (HOMBRO[0] + R_GIRO * math.cos(TH0), HOMBRO[1] + R_GIRO * math.sin(TH0)), TH0 - 0.2, 0.8, 0),   # lo saca
]


def _pose(t):
    """(muñeca, ángulo de la mano, cierre, codo)."""
    if t >= CLAVES[-1][0]:                                         # giro desde el hombro con e_back, luego se mece
        u = pr(t, CLAVES[-1][0], tBorr + 0.32)
        th = lerp(TH0, TH1, e_back(u, 1.3)) + 0.04 * math.sin((t - tBorr) * 2.3) * pr(t, tBorr + 0.3, tBorr + 0.8)
        return (HOMBRO[0] + R_GIRO * math.cos(th), HOMBRO[1] + R_GIRO * math.sin(th)), th - 0.2, 0.8, 1
    for a, b in zip(CLAVES, CLAVES[1:]):
        if a[0] <= t <= b[0]:
            u = pr(t, a[0], b[0])
            e = suave(u)
            x = lerp(a[1][0], b[1][0], e)
            y = lerp(a[1][1], b[1][1], e) - b[4] * math.sin(math.pi * clamp(u))
            return (x, y), lerp(a[2], b[2], e), lerp(a[3], b[3], e), -1
    return CLAVES[0][1], CLAVES[0][2], CLAVES[0][3], -1


def cuadro_crudo(t):
    im = salon().copy()
    arriba = t > tBorr
    cara = "feliz" if arriba else ("parpadeo" if t % 3.3 < 0.12 else "normal")
    mira = 0.9 if tTuviste - 0.3 < t < tBorr else 0.0
    nina(im, NX, NY, NS, t, rot=-0.04 * math.sin(math.pi * pr(t, tBorr - 0.25, tBorr + 0.5)), cara=cara,
         boca="abierta" if tBorr < t < tBorr + 0.6 else "sonrisa", brazos=(0.25, 0.15), codos=(0.2, 0.1), seed=100, mira=mira)
    im[MESA - 6:] = salon()[MESA - 6:]
    _cuaderno(im, t)
    estuche(im, t, suave(pr(t, tSeguro, tTuviste + 0.2)))
    (mx, my), ang, cie, codo = _pose(t)
    brazo_ik(im, HOMBRO, (mx, my), L1, L2, 17 * NS, t, SUETER, seed=9400, codo_lado=codo)
    con = t > tBorr - 0.25                     # el plumón sale del estuche cuando la mano sube

    def sost(im2, mx=mx, my=my, ang=ang):
        if not con:
            return
        c = (mx + 26 * SM * math.cos(ang), my + 26 * SM * math.sin(ang))
        borratintas(im2, c[0], c[1], 1.35, t, rot=ang + math.pi / 2 - 0.2, seed=9410, sombra=False)
    mano(im, mx, my, ang, SM, t, cierra=cie, lado=1, seed=9420, antes=sost)
    # destello en capas cuando lo levanta
    v = pr(t, tBorr + 0.1, tBorr + 0.7)
    if v > 0:
        c = (mx + 26 * SM * math.cos(ang), my + 26 * SM * math.sin(ang))
        f = math.exp(-max(0.0, t - tBorr - 0.25) * 1.6)
        brillo(im, c[0], c[1], 260, rgb("fff3b0"), 0.45 * f + 0.1)
        rayos(im, c[0], c[1], [k * math.pi / 6 + t * 0.4 for k in range(12)], 300 * e_out(v), 30, rgb("fff3b0"), 0.22 * f + 0.05)
        destellos(im, c[0], c[1], 220, t, n=9, seed=9430, f=0.4 + 0.6 * f)
        rotulo(im, "EL BORRATINTAS", 1560, 600, 92, AZUL_REAL, t, 9440, rot=-0.06, esc=e_back(pr(t, tBorr + 0.15, tBorr + 0.55)))
    return im


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
