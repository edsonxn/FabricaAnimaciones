# -*- coding: utf-8 -*-
"""PLANO G (cierre): las últimas tarjetas en el cuaderno y la pregunta en el pizarrón del salón.
f0 tarjeta de Jules: «video» con tilde → ESPAÑA ✓ / AMÉRICA ✓ → la mano pasa el borratintas y la tilde se va
f1 tarjeta de José Luis: reloj (−5 MIN), libro gris «CONOCIMIENTO GENERAL» → malas noticias (este también ~5 min) →
   buenas noticias: el cubo de azúcar brilla y el libro se tacha · f2 tarjeta de lisanarea: la goma con cara + 63 en un
   corazón · f3 (salón del gancho) la pregunta se escribe en GIS en el pizarrón, la niña levanta la mano, señal de
   prohibido · f4 Kuri aprieta SUSCRÍBETE (aplasta), campana, el estuche se abre con un «?» y la barra casi se llena."""
import math

import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, curva, e_back, e_out, elipse, forma, lavado, lerp, linea, pr, rgb, rotulo,
                      rrect, suave, terminar, tr)
from comun import desborde, ww
from personajes import BLANCO, kuri
from personajes_ia import nina
from piezas_borra import (AMARILLO_S, AZUL_OSC, AZUL_REAL, ROJO_M, VERDE, _mascara_texto, borratintas, cubo_azucar,
                          destellos, escrito, hoja_cuaderno, mano_cuaderno, tarjeta)
from plano_a import ESTUCHE, MESA, NS, NX, NY, PIZARRON, estuche, salon
from tarjetas_borra import TARJETAS

C = "cierre"
T_INI = ww(C, 0, "jules") - 0.4
tTilde, tEspana, tAmerica, tIgual, tTranq, tBorro = (ww(C, 0, "tilde"), ww(C, 0, "espana"), ww(C, 0, "america"),
                                                     ww(C, 0, "igual"), ww(C, 0, "tranquilo"), ww(C, 0, "borro"))
tJose, tCinco, tConoc, tMalas, tDura, tBuenas, tAzucar, tNoEra = (
    ww(C, 1, "jose"), ww(C, 1, "cinco"), ww(C, 1, "conocimiento"), ww(C, 1, "malas"), ww(C, 1, "dura"), ww(C, 1, "buenas"),
    ww(C, 1, "azucar"), ww(C, 1, "no era"))
tLisa, tGoma, tSesenta, tGraciasL, tNadie = (ww(C, 2, "lisanarea"), ww(C, 2, "goma"), ww(C, 2, "sesenta"),
                                             ww(C, 2, "gracias"), ww(C, 2, "nadie"))
tTus, tLeemos, tCuenta, tUsabas, tProhib = (ww(C, 3, "tus"), ww(C, 3, "leemos"), ww(C, 3, "cuentanos"), ww(C, 3, "usabas"),
                                            ww(C, 3, "prohibido"))
tGusto, tSuscr, tProximo, tFaltan, tPoquitos = (ww(C, 4, "gusto"), ww(C, 4, "suscribete"), ww(C, 4, "proximo"),
                                                ww(C, 4, "faltan"), ww(C, 4, "poquitos"))
T_SAL = tTus - 0.5                                 # del cuaderno al salón
GIS = rgb("f2f2ea")

PXV = 170
WV = _mascara_texto("video", PXV).shape[1]
XV, YV = 640, 560
XI = XV - WV / 2 + (_mascara_texto("v", PXV).shape[1] + _mascara_texto("vi", PXV).shape[1]) / 2


def reloj(im, x, y, r, t, vueltas, seed=14000):
    forma(im, elipse(x, y, r, r), BLANCO, t, seed, tinta=5, sombra=(rgb("c9c2b2"), 0, 10, 0.5))
    for k in range(12):
        a = k * math.pi / 6
        linea(im, [(x + 0.8 * r * math.cos(a), y + 0.8 * r * math.sin(a)), (x + 0.9 * r * math.cos(a), y + 0.9 * r * math.sin(a))],
              4, seed=seed + 1 + k, t=t)
    a = -math.pi / 2 + 2 * math.pi * vueltas
    linea(im, [(x, y), (x + 0.75 * r * math.cos(a), y + 0.75 * r * math.sin(a))], 8, col=ROJO_M, seed=seed + 20, t=t)
    linea(im, [(x, y), (x + 0.45 * r * math.cos(a / 12 - 1), y + 0.45 * r * math.sin(a / 12 - 1))], 10, seed=seed + 21, t=t)
    forma(im, elipse(x, y, 12, 12), TINTA, t, seed + 22, tinta=0)


def libro(im, x, y, s, t, seed=14100):
    forma(im, rrect(x, y, 300 * s, 380 * s, 14 * s), rgb("8f96a0"), t, seed, tinta=4 * s, sombra=(rgb("5f6670"), 12, 12, 0.5))
    forma(im, rrect(x + 130 * s, y, 26 * s, 380 * s, 6 * s), rgb("6f7680"), t, seed + 1, tinta=0)
    rotulo(im, "CONOCIMIENTO", x - 10 * s, y - 40 * s, int(34 * s), BLANCO, t, seed + 2)
    rotulo(im, "GENERAL", x - 10 * s, y + 10 * s, int(40 * s), BLANCO, t, seed + 3)


def corazon(im, x, y, s, t, col, seed):
    pts = curva([(0, 50), (-60, -6), (-52, -46), (-18, -52), (0, -24), (18, -52), (52, -46), (60, -6)], 8, True)
    forma(im, tr(pts, x, y, s), col, t, seed, tinta=4 * min(s, 2), luz=(BLANCO, -14, -14, 0.3))


def goma_cara(im, x, y, s, t, seed=14200):
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, -0.08 + 0.06 * math.sin(t * 2.5))
    forma(im, T(rrect(0, 0, 200, 110, 22)), rgb("f2a0b0"), t, seed, tinta=4 * s, sombra=(rgb("c87080"), 0, 14, 0.5),
          luz=(BLANCO, -14, -20, 0.35))
    forma(im, T(rrect(50, 0, 100, 110, 4)), rgb("4f7ad0"), t, seed + 1, tinta=0, alfa=0.85)
    for d in (-1, 1):
        forma(im, T(elipse(-50 + d * 26, -10, 9, 11)), TINTA, t, seed + 2 + d, tinta=0)
        forma(im, T(elipse(-50 + d * 40, 16, 12, 7)), rgb("e86a80"), t, seed + 5 + d, tinta=0, alfa=0.6)
    linea(im, T(curva([(-64, 18), (-50, 30), (-36, 18)], 4)), 4 * s, seed=seed + 8, t=t)


def _cuaderno_g(t):
    im = hoja_cuaderno().copy()
    # f0 · Jules: «video» + tilde que se va con el borratintas
    if t < tJose:
        a = 1 - pr(t, tJose - 0.6, tJose)
        escrito(im, "video", XV, YV, PXV, t, escrito_=pr(t, T_INI + 0.2, T_INI + 0.9), seed=14300, alfa=a)
        til = (1 - suave(pr(t, tBorro - 0.5, tBorro + 0.1))) * clamp(pr(t, T_INI + 0.9, T_INI + 1.1)) * a
        if til > 0.01:
            linea(im, [(XI - 6, YV - 0.62 * PXV), (XI + 30, YV - 0.86 * PXV)], 13, col=rgb("2f4fb8"), seed=14301, t=t, alfa=til)
        if tTilde - 0.1 < t < tEspana:
            linea(im, elipse(XI + 12, YV - 0.74 * PXV, 60, 46), 6, col=ROJO_M, seed=14302, t=t, cerrado=True,
                  alfa=e_out(pr(t, tTilde - 0.1, tTilde + 0.3)))
    return im


def _salon_g(t):
    im = salon().copy()
    lavado(im, rrect(1330, 330, 940, 420, 10), PIZARRON, 0.97, 14400, humedo=4)        # pizarrón recién borrado
    for k in range(3):
        lavado(im, rrect(1330, 220 + 110 * k, 900, 40, 18), rgb("5a7f69"), 0.25, 14401 + k, humedo=10)
    u1 = pr(t, tUsabas - 0.9, tUsabas + 1.4)
    u2 = pr(t, tUsabas + 1.5, tProhib + 0.3)
    escrito(im, "¿Tú usabas borratintas", 1385, 270, 70, t, escrito_=u1, col=GIS, seed=14410)
    escrito(im, "o estaba prohibido?", 1400, 375, 70, t, escrito_=u2, col=GIS, seed=14411)
    if t >= tProhib - 0.1:                                                         # señal de prohibido
        e = e_back(pr(t, tProhib - 0.1, tProhib + 0.25))
        borratintas(im, 1730, 500, 0.45 * e, t, rot=-0.5, seed=14420, sombra=False)
        linea(im, elipse(1730, 500, 78 * e, 78 * e), 14, col=ROJO_M, seed=14421, t=t, cerrado=True)
        linea(im, [(1730 - 54 * e, 500 - 54 * e), (1730 + 54 * e, 500 + 54 * e)], 14, col=ROJO_M, seed=14422, t=t)
    cara = "feliz" if t > tGusto else "normal"
    sube = suave(pr(t, tUsabas - 0.4, tUsabas + 0.1)) * (1 - suave(pr(t, tGusto - 0.3, tGusto + 0.2)))
    saluda = 0.3 * math.sin(t * 7) * (t > tSuscr + 0.4)
    nina(im, NX, NY, NS, t, cara=cara, boca="abierta" if tUsabas < t < tUsabas + 0.5 else "sonrisa",
         brazos=(0.25, 0.15 + 2.25 * sube + (2.0 + saluda) * (t > tSuscr + 0.4)), codos=(0.2, 0.1), seed=100, mira=0.4)
    im[MESA - 6:] = salon()[MESA - 6:]
    abre = suave(pr(t, tProximo - 0.3, tProximo + 0.4))
    estuche(im, t, abre)
    if abre > 0.3:
        brillo(im, ESTUCHE[0], ESTUCHE[1] - 150, 160, rgb("fff3b0"), 0.4 * abre)
        rotulo(im, "?", ESTUCHE[0], ESTUCHE[1] - 160 - 10 * math.sin(t * 4), 150, AMARILLO_S, t, 14430,
               esc=e_back(pr(t, tProximo, tProximo + 0.4)))
    return im


def cuadro_crudo(t):
    if t < T_SAL:
        im = _cuaderno_g(t)
    elif t < T_SAL + 0.8:
        im = desborde(_cuaderno_g(t), _salon_g(t), pr(t, T_SAL, T_SAL + 0.8), W / 2, H / 2)
    else:
        im = _salon_g(t)

    # ---- f0 Jules
    _, idj, *_ = TARJETAS["jules"]
    tarjeta(im, idj, 1380, 230, 760, t, T_INI + 0.1, tJose - 0.3)
    if tEspana - 0.15 <= t < tTranq:
        al = 1 - pr(t, tTranq - 0.4, tTranq)
        for k, (tk, x, txt, col) in enumerate([(tEspana, 420, "EN ESPAÑA", ROJO_M), (tAmerica, 960, "EN AMÉRICA", AZUL_REAL)]):
            if t >= tk - 0.15:
                e = e_back(pr(t, tk - 0.15, tk + 0.2))
                rotulo(im, txt, x, 800, 62, col, t, 14500 + k, esc=e, alfa=al)
                p = e_out(pr(t, tk + 0.3, tk + 0.7))
                if p > 0:
                    x1 = x + 200
                    linea(im, [(x1, 800), (x1 + 24 * p, 828 * 1), (x1 + 24 + 50 * p, 828 - 60 * p)], 12, col=VERDE,
                          seed=14510 + k, t=t, alfa=al)
        if t >= tIgual - 0.2:
            rotulo(im, "= IGUAL DE CORRECTO", 690, 910, 56, VERDE, t, 14520, esc=e_back(pr(t, tIgual - 0.2, tIgual + 0.1)),
                   alfa=al)
    if tBorro - 1.0 <= t < tJose - 0.2:                        # la mano pasa la punta blanca por la tilde
        u = pr(t, tBorro - 0.6, tBorro + 0.1)
        p = (XI - 30 + 80 * u + 8 * math.sin(t * 30) * (0 < u < 1), YV - 0.74 * PXV)
        ent = suave(pr(t, tBorro - 1.0, tBorro - 0.6)) * (1 - suave(pr(t, tBorro + 0.5, tBorro + 1.0)))
        mano_cuaderno(im, t, (p[0] + 200 * (1 - ent), p[1] + 700 * (1 - ent) ** 2), "borra", seed=14530)
        if t > tBorro:
            destellos(im, XI + 12, YV - 0.74 * PXV, 90, t, n=6, seed=14540, f=1 - pr(t, tBorro, tBorro + 0.8))

    # ---- f1 José Luis
    _, idl, *_ = TARJETAS["joseluis"]
    tarjeta(im, idl, 1380, 230, 760, t, tJose - 0.35, tLisa - 0.3)
    if tCinco - 0.3 <= t < tLisa - 0.2:
        al = 1 - pr(t, tLisa - 0.6, tLisa - 0.2)
        e = e_back(pr(t, tCinco - 0.3, tCinco + 0.1))
        vu = 0.4 * pr(t, tCinco, tCinco + 1.2) + 0.5 * pr(t, tDura - 0.3, tDura + 1.0)
        reloj(im, 420, 560, 150 * e, t, vu)
        txt = "−5 MIN" if t < tDura - 0.3 else "ESTE: ~5 MIN"
        rotulo(im, txt, 420, 780, 62, ROJO_M, t, 14600 + (t >= tDura - 0.3), alfa=al,
               esc=e_back(pr(t, tCinco, tCinco + 0.3)) if t < tDura - 0.3 else e_back(pr(t, tDura - 0.3, tDura)))
        if t >= tConoc - 0.2:
            k = e_back(pr(t, tConoc - 0.2, tConoc + 0.2))
            libro(im, 900, 620, 0.95 * k, t)
            if t >= tNoEra - 0.1:
                x_ = e_out(pr(t, tNoEra - 0.1, tNoEra + 0.3))
                for d in (-1, 1):
                    linea(im, [(900 - 150, 620 - 170 * d), (900 - 150 + 300 * x_, 620 - 170 * d + 340 * d * x_)], 16,
                          col=ROJO_M, seed=14610 + d, t=t)
        if tMalas - 0.15 <= t < tBuenas - 0.1:
            rotulo(im, "MALAS NOTICIAS", 700, 940, 64, ROJO_M, t, 14620, esc=e_back(pr(t, tMalas - 0.15, tMalas + 0.15)))
        if t >= tBuenas - 0.15:
            rotulo(im, "BUENAS NOTICIAS", 700, 940, 64, VERDE, t, 14621, esc=e_back(pr(t, tBuenas - 0.15, tBuenas + 0.15)),
                   alfa=al)
        if t >= tAzucar - 0.3:
            k = e_back(pr(t, tAzucar - 0.3, tAzucar + 0.1))
            brillo(im, 1300, 660, 200 * k, rgb("fff3b0"), 0.5)
            cubo_azucar(im, 1300, 660, 2.2 * k, t, seed=14630, rot=0.15 * math.sin(t * 2))
            destellos(im, 1300, 660, 170, t, n=8, seed=14631, f=0.8 * al)

    # ---- f2 lisanarea
    _, ids, *_ = TARJETAS["lisa"]
    tarjeta(im, ids, 1380, 230, 760, t, tLisa - 0.35, T_SAL + 0.4)
    if tGoma - 0.3 <= t < T_SAL + 0.3:
        e = e_back(pr(t, tGoma - 0.3, tGoma + 0.1))
        goma_cara(im, 460, 600, 1.8 * e, t)
        if t >= tSesenta - 0.2:
            k = e_back(pr(t, tSesenta - 0.2, tSesenta + 0.2)) * (1 + 0.05 * math.sin(t * 8))
            corazon(im, 940, 600, 2.4 * k, t, ROJO_M, 14700)
            rotulo(im, "63", 940, 585, int(96 * k), BLANCO, t, 14701)
        if t >= tNadie - 0.2:
            rotulo(im, "NADIE ES DEMASIADO GRANDE", 760, 900, 62, AZUL_REAL, t, 14710, esc=e_back(pr(t, tNadie - 0.2, tNadie + 0.1)))

    # ---- f3/f4 en el salón: Kuri (lee los comentarios, luego aprieta SUSCRÍBETE)
    if t >= T_SAL + 0.4:
        for k in range(5):                                                # globos de comentarios
            tb = tLeemos - 0.4 + 0.15 * k
            if t < tb:
                continue
            e = e_back(pr(t, tb, tb + 0.3)) * (1 - suave(pr(t, tCuenta + 1.2, tCuenta + 1.7)))
            if e < 0.02:
                continue
            bx, by = 110 + 85 * k, 150 + 60 * (k % 2) + 6 * math.sin(t * 3 + k)
            forma(im, rrect(bx, by, 150 * e, 80 * e, 18), BLANCO, t, 14800 + k, tinta=3.4)
            for j in range(2):
                linea(im, [(bx - 50 * e, by - 12 * e + 22 * j * e), (bx + (40 - 30 * j) * e, by - 12 * e + 22 * j * e)], 4,
                      seed=14810 + k * 2 + j, t=t, alfa=0.7)
        # botón SUSCRÍBETE + barra
        BX, BY = 250, 230
        if t >= tGusto - 0.3:
            e = e_back(pr(t, tGusto - 0.3, tGusto + 0.1))
            ap = math.sin(math.pi * pr(t, tSuscr - 0.05, tSuscr + 0.25))
            hecho = t > tSuscr + 0.1
            forma(im, rrect(BX, BY + 8 * ap, 400 * e * (1 + 0.08 * ap), 120 * e * (1 - 0.15 * ap), 26), rgb("9a9a9a") if hecho
                  else ROJO_M, t, 14900, tinta=4.4, sombra=(rgb("5a5a5a") if hecho else rgb("8a2a22"), 0, 14 * (1 - ap), 0.6))
            rotulo(im, "SUSCRITO" if hecho else "SUSCRÍBETE", BX, BY + 8 * ap, int(56 * e), BLANCO, t, 14901)
            if hecho:
                g = math.sin((t - tSuscr) * 18) * math.exp(-(t - tSuscr) * 1.5)          # la campana se sacude
                cxb, cyb = BX + 260, BY - 10
                forma(im, tr(curva([(-34, 30), (-28, -20), (0, -40), (28, -20), (34, 30)], 6, True), cxb, cyb, 1.0, 0.5 * g),
                      AMARILLO_S, t, 14910, tinta=3.6)
                forma(im, elipse(cxb + 30 * g, cyb + 40, 9, 9), AMARILLO_S, t, 14911, tinta=2.6)
                destellos(im, BX, BY, 200, t, n=8, seed=14912, f=1 - pr(t, tSuscr + 0.1, tSuscr + 0.9))
            if t >= tFaltan - 0.6:                                        # barra «nos faltan muy poquitos» (sin cifras)
                f = 0.86 + 0.09 * suave(pr(t, tFaltan, tPoquitos + 0.4))
                b = e_back(pr(t, tFaltan - 0.6, tFaltan - 0.2))
                forma(im, rrect(BX, BY + 130, 440 * b, 40 * b, 18), BLANCO, t, 14920, tinta=3.4)
                forma(im, rrect(BX - 220 * b + 220 * b * f, BY + 130, 440 * b * f - 8, 28 * b, 14), ROJO_M, t, 14921, tinta=0)
                rotulo(im, "¡CASI!", BX, BY + 200, 54, ROJO_M, t, 14922, esc=e_back(pr(t, tPoquitos - 0.2, tPoquitos + 0.1)))
        # Kuri: lee los globos y luego vuela a apretar el botón
        u = pr(t, tSuscr - 0.5, tSuscr - 0.05)
        kx = lerp(300, BX - 40, e_out(u)) if t < tSuscr + 0.3 else lerp(BX - 40, 300, suave(pr(t, tSuscr + 0.3, tSuscr + 1.0)))
        ky = lerp(560, BY + 120, e_out(u)) if t < tSuscr + 0.3 else lerp(BY + 120, 620, suave(pr(t, tSuscr + 0.3, tSuscr + 1.0)))
        ky += 8 * math.sin(t * 2.2)
        cara = "feliz" if t > tSuscr else "normal"
        kuri(im, kx, ky, 1.1, t, cara=cara, rot=-0.25 * math.sin(math.pi * u), seed=14950,
             brazos=(0.5, 2.0 if tSuscr - 0.3 < t < tSuscr + 0.3 else 0.6))
    elif t < T_SAL:
        cara = "feliz" if (tGraciasL < t or tBuenas < t < tBuenas + 1.5) else ("susto" if tMalas < t < tMalas + 1.4 else "normal")
        kuri(im, 1760, 900 + 8 * math.sin(t * 2.2), 1.25, t, cara=cara, rot=0.08 * math.sin(t * 1.3), seed=14960,
             brazos=(0.5, 1.4) if cara == "feliz" else (0.4, 0.4))
        if t > tGraciasL:
            for k in range(3):                                            # corazoncitos que suben
                f = ((t - tGraciasL) * 0.7 + k / 3) % 1
                corazon(im, 1720 + 40 * k + 20 * math.sin(f * 6 + k), 820 - 260 * f, 0.35, t, ROJO_M, 14970 + k)
    return im


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
