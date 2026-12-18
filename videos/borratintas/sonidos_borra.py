# -*- coding: utf-8 -*-
"""SFX sintetizados del borratintas (bloques de sfx_proc.py), anclados a las MISMAS variables de tiempo que la animación
(importa las anclas de cada plano_*.py). Sonidos de este video: salón de clases, pluma que escribe, plumón que borra
(chirrido de fieltro), tapa que salta, sello de goma, papel que se rasga, gota, secador, hoja de afeitar que raspa,
goma que pule, campana de notificación, reloj, cierre del estuche y los «pops» de cada tarjeta.
Uso: python sfx_proc.py   (armar() → audio/fx.wav) · python sfx_proc.py --lista"""
import math

import numpy as np

from sfx_proc import (SR, _rng, _t, barrido, boing, bp, destello, env, glup, hp, lp, norm, osc, pop, ruido, whoosh)


def tramo(x, fade=0.5):
    n = min(int(fade * SR), len(x) // 2)
    x = x.copy()
    x[:n] *= np.linspace(0, 1, n)
    x[-n:] *= np.linspace(1, 0, n)
    return x


# ------------------------------------------------------------ camas
def salon(dur, seed=0):
    """Salón de clases: rumor de niños lejos (banda de voz modulada) + algún rechinido de silla."""
    t = _t(dur)
    x = bp(ruido(dur, seed), 250, 1800) * (0.55 + 0.45 * np.sin(2 * np.pi * 0.37 * t) * np.sin(2 * np.pi * 0.11 * t + 1))
    rg = _rng(seed + 1)
    for k in range(int(dur / 4)):
        d = rg.uniform(0.2, 0.35)
        c = np.sin(2 * np.pi * np.cumsum(barrido(rg.uniform(500, 800), rg.uniform(300, 500), d)) / SR) * env(d, 0.02, d * 0.8)
        i = int(rg.uniform(0, dur - 0.5) * SR)
        x[i:i + len(c)] += c * 0.08
    return norm(x, 0.3)


def cuarto(dur, seed=0):
    """Tono de cuarto tranquilo (escritorio): aire grave apenas audible."""
    return norm(lp(ruido(dur, seed), 260, 2), 0.18)


# ------------------------------------------------------------ eventos
def escribir(dur, seed=0):
    """Pluma sobre papel: rasgueo agudo con trazos (pulsos irregulares)."""
    t = _t(dur)
    rg = _rng(seed)
    trazos = np.clip(np.sin(2 * np.pi * (6 + 3 * np.sin(2 * np.pi * 0.7 * t)) * t + rg.uniform(0, 6)), 0, 1) ** 0.6
    x = bp(ruido(dur, seed), 2500, 9000) * (0.25 + 0.75 * trazos)
    return norm(x * env(dur, 0.03, 0.15), 0.4)


def borrar(dur, seed=0):
    """Plumón de fieltro que pasa: chirrido suave con un tono que sube y baja + roce."""
    t = _t(dur)
    f = 1700 + 400 * np.sin(2 * np.pi * 7 * t)
    x = osc(f, dur, "tri") * 0.18 * (0.5 + 0.5 * np.sin(2 * np.pi * 7 * t)) ** 2
    x += bp(ruido(dur, seed), 1200, 5000) * 0.6
    return norm(x * env(dur, 0.04, 0.2), 0.4)


def sello(seed=0):
    """Sello de goma que golpea la tira: golpe grave + chasquido."""
    d = 0.35
    x = osc(barrido(140, 60, d), d) * env(d, 0.002, 0.12)
    x[:int(0.02 * SR)] += lp(ruido(0.02, seed), 2500) * 0.8
    return norm(x, 0.6)


def rasgar(seed=0, dur=0.8):
    """Papel que se ARRANCA: crujidos que se aceleran + ráfaga."""
    x = bp(ruido(dur, seed), 900, 7000) * env(dur, 0.01, 0.4)
    rg = _rng(seed + 2)
    for k in range(40):
        i = int(dur * SR * (k / 40) ** 0.7)
        c = hp(ruido(0.008, seed + k), 2000) * rg.uniform(0.5, 1.2)
        x[i:i + len(c)] += c[:len(x) - i]
    return norm(x, 0.6)


def gota(seed=0):
    d = 0.25
    x = osc(barrido(900, 1900, d), d) * env(d, 0.002, 0.08)
    return norm(x, 0.5)


def secador(dur, seed=0):
    t = _t(dur)
    x = bp(ruido(dur, seed), 400, 4000) * 0.7 + osc(180, dur, "saw") * 0.06 * (1 + 0.1 * np.sin(2 * np.pi * 8 * t))
    return norm(tramo(x, 0.15), 0.4)


def raspar(dur, seed=0, f=11.0):
    """Raspado rítmico (hoja de afeitar / goma que pule): f = idas y vueltas por segundo."""
    t = _t(dur)
    x = bp(ruido(dur, seed), 1800, 8000) * np.abs(np.sin(np.pi * f / 2 * t)) ** 1.5
    return norm(tramo(x, 0.1), 0.45)


def campana(seed=0):
    d = 1.4
    x = sum(osc(880 * m, d) * env(d, 0.002, 0.6 / (1 + k)) / (1 + k) for k, m in enumerate((1, 2.4, 3.9, 5.2)))
    return norm(x * (1 + 0.3 * np.sin(2 * np.pi * 11 * _t(d))), 0.5)


def tic_tac(dur=1.5, seed=0):
    x = np.zeros(int(dur * SR), np.float32)
    for k in range(int(dur * 4)):
        c = bp(ruido(0.02, seed + k), 2500 if k % 2 else 1800, 7000) * env(0.02, 0.001, 0.015)
        i = int(k * 0.25 * SR)
        x[i:i + len(c)] += c[:len(x) - i]
    return norm(x, 0.4)


def cierre(dur=0.5, seed=0):
    """Cierre del estuche: dientecitos rápidos."""
    t = _t(dur)
    x = bp(ruido(dur, seed), 2000, 7000) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 70 * t)))
    return norm(x * env(dur, 0.02, 0.2), 0.4)


def sorbo(seed=0):
    """La molécula que se dobla: «boing» que baja."""
    return boing(seed, 620, 240, 0.4)


def bajon(seed=0):
    out = []
    for f0, f1 in ((392, 370), (330, 262)):
        d = 0.35
        out.append(np.sin(2 * np.pi * np.cumsum(barrido(f0, f1, d)) / SR) * env(d, 0.02, 0.3))
    return norm(np.concatenate(out), 0.45)


# ------------------------------------------------------------ pistas
def pistas():
    import plano_a as A, plano_b as B, plano_c as C, plano_d as D, plano_e as E, plano_f as F, plano_g as G
    from comun import TOTAL
    P = []

    def ev(t, x, v=0.8, pan=0.0):
        P.append((t, x, v, pan))

    # camas
    ev(0.0, tramo(salon(B.T_INI + 1.0, 1), 0.6), 0.5)
    ev(B.T_INI, tramo(cuarto(E.T_INI - B.T_INI, 2), 1.0), 0.6)
    ev(E.T_INI, tramo(cuarto(G.T_SAL - E.T_INI, 3), 1.0), 0.5)
    ev(G.T_SAL, tramo(salon(TOTAL - G.T_SAL, 4), 0.8), 0.45)

    # A · salón: abre el estuche, saca el plumón (destello)
    ev(A.tSeguro, cierre(0.45, 10), 0.6, 0.2)
    ev(A.tBorr + 0.1, whoosh(0.4, 11, 400, 2400), 0.5)
    ev(A.tBorr + 0.2, destello(12), 0.7)

    # B · cuaderno: escribe, borra, ¡MAGIA!, tarjeta
    ev(B.T_ESC0, escribir(B.T_ESC1 - B.T_ESC0, 20), 0.55, -0.1)
    ev(B.T_BOR0, borrar(B.T_BOR1 - B.T_BOR0, 21), 0.6)
    ev(B.tMagia - 0.05, destello(22), 0.7, 0.2)
    ev(B.tNunca, pop(23, 700, 300, 0.18), 0.55)
    ev(B.tVaiper - 0.35, pop(24), 0.6, 0.4)
    ev(B.tOtra, sorbo(25), 0.6)
    ev(B.tColor, bajon(26), 0.35)

    # C · química
    ev(C.tHelice, whoosh(0.8, 30, 300, 1200), 0.35)
    ev(C.tCome, glup(31), 0.6)
    ev(C.tLuz, destello(32), 0.45, -0.4)
    ev(C.tSosa, pop(33), 0.5, 0.3)
    ev(C.tAzufre, pop(34, 1200, 700, 0.12), 0.5, 0.3)
    ev(C.tPedacito, whoosh(0.5, 35, 600, 2000), 0.5)
    ev(C.tDobla, sorbo(36), 0.7)
    ev(C.tParaguas, pop(37, 500, 250, 0.2), 0.5, 0.3)
    ev(C.tPorEso, pop(38), 0.5, -0.3)
    ev(C.tHierro, bajon(39), 0.35)

    # D · puntas
    ev(D.tOtra - 0.2, pop(40, 1100, 500, 0.15), 0.7)               # salta la tapa
    ev(D.A1_0, escribir(D.A1_1 - D.A1_0, 41), 0.55)
    ev(D.tApagaba, bajon(42), 0.35)
    ev(D.A2_0, escribir(D.A2_1 - D.A2_0, 43), 0.55)
    ev(D.B_0, borrar(D.B_1 - D.B_0, 44), 0.55)
    ev(D.tSola, sello(45), 0.7)
    ev(D.tFernando - 0.35, pop(46), 0.6, 0.4)
    ev(D.tJdas - 0.35, pop(47), 0.6, 0.4)

    # E · línea de tiempo: paneos (whoosh), sellos de año, objetos que brotan
    for (tl, _, d) in E.CAM[1:]:
        ev(tl - d, whoosh(max(0.5, d), int(tl * 10) % 97, 300, 1800 if d < 1.5 else 2600), 0.45)
    for t0 in (E.tOchoc + 0.2, E.tSeis + 0.15, E.tTreinta + 0.15, E.tDiecio + 0.3, E.tSetenta + 0.1, E.tBlitz + 0.1,
               E.tSetenta2 + 0.4, E.tOchenta + 0.15):
        ev(t0 + 0.3, sello(int(t0) % 89), 0.65)
    for t0 in (E.tAnunc - 0.1, E.tEscolares - 0.2, E.tEstuche - 0.2, E.tFrasq - 0.1, E.tCheques - 0.25, E.tKreuzer - 0.15,
               E.tTiger - 0.15, E.tBlitz - 0.15, E.tPirat - 0.15, E.tVendido - 0.3):
        ev(t0, pop(int(t0 * 7) % 91), 0.5, 0.2)
    ev(E.tMuerte, bajon(50), 0.4)
    ev(E.tNingun, boing(51, 500, 900, 0.3), 0.6)                     # el frasco rebota en el escudo
    ev(E.tVendido, destello(52), 0.5)
    ev(E.tAire, whoosh(1.4, 53, 200, 900), 0.3)
    ev(E.tAzucar - 0.1, pop(54, 600, 300, 0.12), 0.5)
    ev(E.tAzucar + 0.08, pop(55, 650, 320, 0.12), 0.5)
    ev(E.tAzucar + 0.26, pop(56, 700, 340, 0.12), 0.5)
    ev(E.tAzucar + 0.4, destello(57), 0.55)

    # F · mitos
    ev(F.tRegresar, destello(60), 0.4)
    ev(F.tCalor, secador(F.tViejos - F.tCalor, 61), 0.4, -0.5)
    ev(F.tVapores, glup(62), 0.4, -0.1)
    ev(F.tEndereza, boing(63, 300, 700, 0.4), 0.6, 0.4)
    ev(F.tReap, destello(64), 0.6)
    ev(F.tVicky - 0.35, pop(65), 0.6, 0.4)
    ev(F.tAgua - 0.05, gota(66), 0.7)
    ev(F.tArranco - 0.05, rasgar(67), 0.85)
    ev(F.tOrto - 0.4, escribir(0.9, 68), 0.5)
    ev(F.tIrene - 0.35, pop(69), 0.6, 0.4)
    ev(F.tSaliva + 0.1, raspar(F.tCorriera + 0.3 - F.tSaliva, 70, 5.0), 0.4)
    ev(F.tRollins - 0.35, pop(71), 0.6, 0.4)
    ev(F.tRaspando - 0.2, raspar(F.tPulia - F.tRaspando, 72, 10.0), 0.55)
    ev(F.tPulia - 0.2, raspar(F.tCirugia - F.tPulia, 73, 13.0), 0.4)
    ev(F.tCirugia - 0.15, pop(74, 900, 400, 0.2), 0.6)

    # G · cierre
    ev(G.T_INI + 0.2, escribir(0.7, 80), 0.5)
    ev(G.T_INI + 0.1, pop(81), 0.6, 0.4)
    ev(G.tBorro - 0.6, borrar(0.7, 82), 0.55)
    ev(G.tBorro + 0.05, destello(83), 0.45)
    ev(G.tJose - 0.35, pop(84), 0.6, 0.4)
    ev(G.tCinco - 0.3, tic_tac(1.6, 85), 0.5, -0.4)
    ev(G.tDura - 0.3, tic_tac(1.4, 86), 0.5, -0.4)
    ev(G.tNoEra - 0.1, sello(87), 0.55)
    ev(G.tAzucar - 0.3, destello(88), 0.5, 0.4)
    ev(G.tLisa - 0.35, pop(89), 0.6, 0.4)
    ev(G.tSesenta - 0.2, pop(90, 500, 900, 0.2), 0.55)
    ev(G.T_SAL, whoosh(0.8, 91, 300, 1500), 0.4)
    ev(G.tUsabas - 0.9, escribir(G.tProhib + 0.3 - G.tUsabas + 0.9, 92), 0.4, 0.3)   # gis en el pizarrón
    ev(G.tProhib - 0.1, pop(93, 400, 200, 0.2), 0.55, 0.5)
    ev(G.tSuscr - 0.05, pop(94, 800, 300, 0.12), 0.8, -0.6)
    ev(G.tSuscr + 0.1, campana(95), 0.6, -0.5)
    ev(G.tProximo - 0.3, cierre(0.5, 96), 0.6, 0.2)
    ev(G.tPoquitos - 0.2, destello(97), 0.45)
    return P
