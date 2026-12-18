# -*- coding: utf-8 -*-
"""PLANO C (química) — ANIMACIÓN NUEVA #1: la molécula de la tinta en acuarela.
f0 la hélice de tres aspas (con una hélice de juguete al lado que gira igual) · f1 la luz blanca se abre en colores: la
molécula se «come» todos menos el azul, que rebota al ojo · f2 el plumón por dentro: sosa + bolitas de azufre + medidor de pH ·
f3 una bolita de azufre vuela en arco (anticipación, aplasta al pegarse) al carbono central y la molécula SE DOBLA
(paraguas que se cierra al lado) · f4 la luz ya pasa entera, el azul se apaga; sigue pegada a las fibras del papel ·
f5 tres frascos (azul ✓, azul-negra de hierro ✗, negra ✗) + clip real donde una tinta se borra y las otras no."""
import math

import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, cinta, curva, e_back, e_out, elipse, forma, lavado, lerp, linea, mancha_pts,
                      pr, rgb, rotulo, rrect, suave, terminar)
from comun import cache, ww
from personajes import BLANCO, gota, kuri
from piezas_borra import (AMARILLO_S, AZUL_REAL, ROJO_M, borratintas, clip_cuadro, frasco, molecula, rayo_luz, tele)
from utileria import manometro

Q = "quimica"
T_INI = ww(Q, 0, "mira") - 0.5
tCerca, tTinta, tPlana, tHelice = ww(Q, 0, "cerca"), ww(Q, 0, "tinta"), ww(Q, 0, "plana"), ww(Q, 0, "helice")
tCome, tLuz, tMenos, tVes = ww(Q, 1, "come"), ww(Q, 1, "luz"), ww(Q, 1, "menos"), ww(Q, 1, "ves")
tLleva, tSosa, tAzufre, tDition, tAlcal = (ww(Q, 2, "lleva"), ww(Q, 2, "sosa"), ww(Q, 2, "azufre"), ww(Q, 2, "ditionito"),
                                           ww(Q, 2, "alcalino"))
tPedacito, tCentro, tDobla, tDeja, tParaguas = (ww(Q, 3, "pedacito"), ww(Q, 3, "centro"), ww(Q, 3, "dobla"), ww(Q, 3, "deja"),
                                                ww(Q, 3, "paraguas"))
tDoblada, tPasar, tTiene, tSigue, tPapel = (ww(Q, 4, "doblada"), ww(Q, 4, "pasar"), ww(Q, 4, "tiene"), ww(Q, 4, "sigue"),
                                            ww(Q, 4, "papel"))
tPorEso, tAzulNegra, tHierro, tNegra, tTallar = (ww(Q, 5, "por"), ww(Q, 5, "azul negra"), ww(Q, 5, "hierro"), ww(Q, 5, "negra", 1),
                                                 ww(Q, 5, "tallar"))
T_FIN = ww("puntas", 0, "ahora")

MX, MY = 900, 520                     # molécula
SOL = (170, 170)
OJO = (1650, 210)
COLORES = [rgb("e0453a"), rgb("f08a2c"), rgb("f2c93a"), rgb("5aa04a"), AZUL_REAL]


def _fondo():
    im = np.empty((H, W, 3), np.float32)
    im[:] = rgb("eef1f6")
    rg = np.random.default_rng(31)
    for k in range(10):                               # manchas húmedas de fondo
        lavado(im, mancha_pts(rg.uniform(0, W), rg.uniform(0, H), rg.uniform(220, 420), 9800 + k, 0.28),
               rgb("cdd9ec"), 0.25, 9800 + k, humedo=16)
    return im


def _fibras(im, t, a):
    """Fibras del papel (abajo) — la molécula se queda pegada a ellas."""
    if a <= 0.01:
        return
    rg = np.random.default_rng(77)
    for k in range(14):
        y0 = 860 + rg.uniform(-40, 160)
        x0 = rg.uniform(-200, W)
        pts = curva([(x0, y0), (x0 + 300, y0 + rg.uniform(-40, 40)), (x0 + 700, y0 + rg.uniform(-60, 60))], 8)
        linea(im, pts, rg.uniform(16, 30), col=rgb("e9dcc0"), seed=9810 + k, t=t, alfa=0.9 * a)


def _helice(im, x, y, r, t, ang, a):
    if a <= 0.01:
        return
    for k in range(3):
        b = ang + k * 2 * math.pi / 3
        p = [(x, y), (x + r * math.cos(b - 0.25), y + r * math.sin(b - 0.25)), (x + r * 1.05 * math.cos(b + 0.15),
                                                                                y + r * 1.05 * math.sin(b + 0.15))]
        forma(im, curva(p, 5, True), rgb("e35d4a"), t, 9820 + k, tinta=3.4, alfa=a)
    forma(im, elipse(x, y, 16, 16), rgb("f2c93a"), t, 9825, tinta=3, alfa=a)


def _paraguas(im, x, y, s, t, cierra, a):
    """Paraguas visto de lado: la tela se cierra (las varillas bajan y la tela se junta al mango)."""
    if a <= 0.01:
        return
    c = suave(cierra)
    w = 150 * s * (1 - 0.82 * c)
    top = (x, y - 120 * s)
    tela = [top, (x + w, y - 40 * s + 70 * s * c), (x + w * 0.5, y - 50 * s + 60 * s * c), (x, y - 40 * s + 60 * s * c),
            (x - w * 0.5, y - 50 * s + 60 * s * c), (x - w, y - 40 * s + 70 * s * c)]
    linea(im, [top, (x, y + 160 * s)], 7 * s, seed=9830, t=t, alfa=a)
    linea(im, curva([(x, y + 160 * s), (x + 30 * s, y + 190 * s), (x + 50 * s, y + 160 * s)], 5), 7 * s, seed=9831, t=t, alfa=a)
    forma(im, curva(tela, 6, True), rgb("5b6fb5"), t, 9832, tinta=4 * s, alfa=a, sombra=(rgb("3d4c85"), 0, 12, 0.5))


def cuadro_crudo(t):
    im = cache("fondo_c", _fondo).copy()
    pegada = pr(t, tSigue - 0.3, tSigue + 0.5)
    _fibras(im, t, pegada)
    # --- el azufre: aparece en f2 dentro del plumón; en f3 una bolita vuela al centro
    pegado = t > tCentro
    d = pr(t, tDobla - 0.15, tDobla + 0.7) if t < tPorEso else 1.0
    col = 1 - pr(t, tTiene - 0.6, tTiene + 0.2)
    sale = e_out(pr(t, tPorEso - 0.4, tPorEso + 0.3))
    mx, my = lerp(MX, 560, sale), lerp(MY, 330, sale) + 120 * pegada * (1 - sale)
    ms = lerp(1.25, 0.6, sale)
    s_pos = None
    if tPedacito - 0.3 < t < tCentro:                                       # vuelo en arco (anticipación: retrocede antes)
        u = pr(t, tPedacito, tCentro)
        ant = math.sin(math.pi * pr(t, tPedacito - 0.3, tPedacito)) * 40
        x0, y0 = 1530 + ant, 640
        s_pos = (lerp(x0, mx, e_out(u)), lerp(y0, my - 180 * ms, u) - 260 * math.sin(math.pi * u))
    elif pegado:
        c_y = my - 70 * ms * suave(d)
        s_pos = (mx, c_y - 60 * ms)
    info = molecula(im, mx, my, ms, t, doblez=d, color=col, seed=9840, sulfito=s_pos if (s_pos and t >= tCentro) else None)
    if s_pos is not None and t < tCentro:
        aplasta = 1.0
        forma(im, elipse(s_pos[0], s_pos[1], 34 * aplasta, 34 / aplasta), AMARILLO_S, t, 9850, tinta=3.6,
              sombra=(rgb("b98a24"), 0, 8, 0.5))
        rotulo(im, "S", s_pos[0], s_pos[1] + 2, 34, rgb("6a4a10"), t, 9851, tinta=False)
    if tCentro - 0.05 < t < tCentro + 0.5:                                  # golpe al pegarse: anillo de onda + chispas
        v = pr(t, tCentro - 0.05, tCentro + 0.5)
        cx, cy = info["centro"]
        linea(im, [(cx + (40 + 160 * v) * math.cos(a), cy + (40 + 160 * v) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40)],
              8 * (1 - v) + 1, col=AMARILLO_S, seed=9852, t=t, alfa=1 - v, seco=0, punta=False)
        brillo(im, cx, cy, 160, rgb("fff3b0"), 0.6 * (1 - v))
    if t > tPlana - 0.2 and t < tLuz:
        rotulo(im, "PLANA", mx, my + 290 * ms, 70, AZUL_REAL, t, 9860, esc=e_back(pr(t, tPlana - 0.2, tPlana + 0.2)))
    # --- la hélice de juguete al lado
    a_h = pr(t, tHelice - 0.3, tHelice + 0.1) * (1 - pr(t, tCome - 0.5, tCome - 0.1))
    _helice(im, 1520, 520, 170, t, t * 0.9, a_h)
    # --- la luz (f1 y f4)
    luz = pr(t, tCome - 0.8, tCome - 0.3) * (1 - pr(t, tLleva - 0.6, tLleva - 0.1))
    luz2 = pr(t, tDoblada - 0.2, tPasar) * (1 - pr(t, tSigue + 0.3, tSigue + 0.8))
    if luz > 0 or luz2 > 0:
        forma(im, elipse(*SOL, 70, 70), rgb("ffd65a"), t, 9870, tinta=4)
        brillo(im, SOL[0], SOL[1], 200, rgb("fff0b0"), 0.5)
        for k, c in enumerate(COLORES):                                      # el haz se abre en colores
            off = (k - 2) * 26
            llega = (mx - 120 + off, my - 120 + off * 0.6)
            rayo_luz(im, SOL[0] + 50, SOL[1] + 40 + off * 0.3, *llega, t, c, ancho=10, f=max(luz, luz2), seed=9871 + k)
            if luz > 0 and k < 4:                                             # se los come…
                v = pr(t, tCome, tMenos)
                if v > 0:
                    brillo(im, mx, my, 90, c, 0.25 * (1 - v) * luz)
            if luz2 > 0:                                                       # …o ahora pasan de largo
                rayo_luz(im, llega[0] + 240, llega[1] + 240, llega[0] + 560 + 30 * k, llega[1] + 420, t, c, ancho=10,
                         f=luz2 * pr(t, tPasar - 0.2, tPasar + 0.4), seed=9880 + k)
        if luz > 0:
            v = pr(t, tMenos, tMenos + 0.6)
            if v > 0:                                                          # solo el azul rebota al ojo
                rayo_luz(im, mx + 60, my - 100, lerp(mx + 60, OJO[0] - 60, v), lerp(my - 100, OJO[1] + 20, v), t, AZUL_REAL,
                         ancho=14, f=luz, seed=9890)
            kuri(im, OJO[0] + 40, OJO[1], 1.3, t, cara="feliz" if t > tVes else "normal", seed=9891,
                 brazos=(0.5, 0.5 + 0.8 * pr(t, tVes, tVes + 0.3)))
            if t > tCome:
                rotulo(im, "¡ÑAM!", mx - 260, my - 230, 64, ROJO_M, t, 9892, rot=-0.12, esc=e_back(pr(t, tCome, tCome + 0.25)),
                       alfa=1 - pr(t, tMenos + 0.4, tMenos + 0.8))
            if t > tVes - 0.1:
                rotulo(im, "AZUL", OJO[0] - 40, OJO[1] + 170, 70, AZUL_REAL, t, 9893, esc=e_back(pr(t, tVes - 0.1, tVes + 0.2)))
    # --- f2: el plumón por dentro (cuerpo transparente con el líquido y las bolitas de azufre) + medidor de pH
    p2 = pr(t, tLleva - 0.4, tLleva + 0.2) * (1 - pr(t, tDeja - 0.2, tDeja + 0.4))
    if p2 > 0:
        bx, by = 1480, 700
        e = e_back(pr(t, tLleva - 0.4, tLleva + 0.2))
        borratintas(im, bx, by, 2.3 * e, t, rot=-0.08, tapa_b=1, tapa_a=1, seed=9900)
        lavado(im, rrect(bx, by - 8, 420 * e, 40 * e, 14, -0.08), rgb("dbe9f4"), 0.7 * p2, 9901, humedo=5)
        rg = np.random.default_rng(5)
        for k in range(9):
            if t < tAzufre - 0.1:
                break
            ax = bx - 200 * e + k * 48 * e
            ay = by - 8 + 10 * math.sin(t * 3 + k)
            a = pr(t, tAzufre - 0.1 + 0.04 * k, tAzufre + 0.2 + 0.04 * k)
            forma(im, elipse(ax, ay, 10 * a * e, 10 * a * e), AMARILLO_S, t, 9910 + k, tinta=2, alfa=p2)
        if t > tSosa - 0.1:
            rotulo(im, "SOSA", bx - 170, by - 150, 58, rgb("e8e4f0"), t, 9920, esc=e_back(pr(t, tSosa - 0.1, tSosa + 0.2)), alfa=p2)
        if t > tDition - 0.1:
            rotulo(im, "DITIONITO (AZUFRE)", bx + 60, by + 150, 50, rgb("b98a24"), t, 9921,
                   esc=e_back(pr(t, tDition - 0.1, tDition + 0.2)), alfa=p2)
        if t > tAlcal - 0.2:
            v = pr(t, tAlcal - 0.2, tAlcal + 0.6)
            manometro(im, 1640, 300, 110 * e_back(pr(t, tAlcal - 0.2, tAlcal + 0.1)), t, 0.2 + 0.55 * e_out(v), seed=9930,
                      etiqueta="pH 9-10")
    # --- f3: el paraguas que se cierra junto a la molécula
    a_p = pr(t, tParaguas - 0.4, tParaguas) * (1 - pr(t, tDoblada + 0.2, tDoblada + 0.6))
    _paraguas(im, 1500, 520, 1.6, t, pr(t, tParaguas - 0.1, tParaguas + 0.7), a_p)
    if t > tDobla - 0.1 and t < tDoblada + 0.4:
        rotulo(im, "¡SE DOBLA!", mx, my + 330, 76, ROJO_M, t, 9940, rot=0.04, esc=e_back(pr(t, tDobla - 0.1, tDobla + 0.25)),
               alfa=1 - pr(t, tDoblada, tDoblada + 0.4))
    if t > tTiene - 0.1 and t < tPorEso:
        rotulo(im, "SIN COLOR", mx + 30, my - 330, 80, rgb("c8ccd6"), t, 9941, esc=e_back(pr(t, tTiene - 0.1, tTiene + 0.25)),
               alfa=1 - pr(t, tSigue + 0.4, tSigue + 0.8))
    if t > tPapel - 0.2 and t < tPorEso + 0.2:
        rotulo(im, "…PERO SIGUE AHÍ", mx + 420, 980, 60, ROJO_M, t, 9942, rot=-0.03, esc=e_back(pr(t, tPapel - 0.2, tPapel + 0.15)),
               alfa=1 - pr(t, tPorEso - 0.1, tPorEso + 0.2))
    # --- f5: tres tintas y un clip real (unas se borran, otras no)
    if t > tPorEso - 0.3:
        fr = [(rgb("3a62d6"), "AZUL", tPorEso + 0.3, 0.0, 1.0), (rgb("2b3460"), "AZUL NEGRA", tAzulNegra, 1.0, 0.0),
              (rgb("1e1e22"), "NEGRA", tNegra, 1.0, 0.0)]
        for k, (c, et, ta, tach, pal) in enumerate(fr):
            e = e_back(pr(t, tPorEso - 0.3 + 0.12 * k, tPorEso + 0.1 + 0.12 * k))
            fx = 260 + 230 * k
            frasco(im, fx, 820 + 10 * math.sin(t * 2 + k), 1.5 * e, t, c, et, seed=9950 + 10 * k,
                   tachado=pr(t, ta, ta + 0.3) * tach, palomita=pr(t, ta, ta + 0.3) * pal)
        if t > tHierro - 0.1:
            rotulo(im, "(de hierro)", 490, 640, 40, TINTA, t, 9980, tinta=False, alfa=pr(t, tHierro - 0.1, tHierro + 0.2))
        e = e_back(pr(t, tPorEso, tPorEso + 0.5))
        fr_c = clip_cuadro("_EEIbcE9wpc", 398.0 + (t - tPorEso) * 0.6, 640, 360)
        tele(im, fr_c, 1360, 540, 1.05 * e, t, seed=9990)
        if t > tTallar - 0.2:                                                 # gotas de sudor de tanto tallar
            for k in range(3):
                gota(im, 1700 + 30 * k, 250 + 40 * ((t * 1.5 + k * 0.33) % 1), 1.2, t, seed=9995 + k)
            rotulo(im, "¡NI MODO!", 1360, 920, 64, ROJO_M, t, 9999, rot=-0.05, esc=e_back(pr(t, tTallar - 0.2, tTallar + 0.1)))
    return im


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
