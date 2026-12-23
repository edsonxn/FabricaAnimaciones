# -*- coding: utf-8 -*-
"""SFX sintetizados de chile_picante: el gancho (planos A-B) sale de sonidos_chile.pistas(); aquí, los planos C-H anclados a
las mismas palabras que la animación. Sonidos nuevos: candado (clac de cerradura), chispa por el nervio, sirena, palanca,
zumbador de ERROR, gorjeo, chillido de ratón, montaña rusa, vasito que aparece, tic de calendario, botón."""
import math

import numpy as np

from sfx_proc import (SR, _rng, _t, barrido, bip, boing, bp, burbuja, destello, env, glup, hp, latido, lp, norm, osc, pop,
                      ruido, signo, trago, whoosh)
from sonidos_chile import (bajon, caja_registradora, crepitar, crujido, cuerpo, ficha, fuego, moneda_clink, papel_, parque,
                           plip, salpica, sello, tachon, termo_sube, tic_tac, tramo)


def clac(seed=0):
    """Cerradura que se abre: dos clics metálicos."""
    out = np.zeros(int(0.3 * SR), np.float32)
    for k, (i0, f) in enumerate(((0.0, 3200), (0.11, 2400))):
        c = bp(ruido(0.03, seed + k), f, f * 2.2) * env(0.03, 0.001, 0.02) + osc(f / 2, 0.03) * env(0.03, 0.001, 0.02) * 0.3
        i = int(i0 * SR)
        out[i:i + len(c)] += c
    return norm(out, 0.6)


def chispa(dur=0.5, seed=0):
    """Señal eléctrica que corre: zumbido que sube con chisporroteo."""
    t = _t(dur)
    x = np.sin(2 * np.pi * np.cumsum(barrido(400, 2400, dur)) / SR) * 0.4
    x += hp(ruido(dur, seed), 3000) * (np.random.default_rng(seed).random(len(t)) > 0.97) * 0.8
    return norm(x * env(dur, 0.02, dur * 0.4), 0.45)


def sirena(dur=2.0, seed=0):
    t = _t(dur)
    f = 760 + 220 * np.sin(2 * np.pi * 1.6 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return norm(x * env(dur, 0.1, 0.4, 1.0), 0.35)


def palanca(seed=0):
    d = 0.22
    x = bp(ruido(d, seed), 600, 2400) * env(d, 0.002, 0.15) + osc(180, d) * env(d, 0.002, 0.1) * 0.6
    return norm(x, 0.6)


def zumbador(dur=0.6, seed=0):
    t = _t(dur)
    x = np.sign(np.sin(2 * np.pi * 110 * t)) * 0.5 + np.sign(np.sin(2 * np.pi * 116 * t)) * 0.5
    return norm(lp(x, 1800) * env(dur, 0.01, 0.1, 1.0), 0.4)


def gorjeo(seed=0):
    rg = _rng(seed)
    out = []
    for j in range(rg.integers(3, 6)):
        d = rg.uniform(0.06, 0.12)
        f0 = rg.uniform(2600, 4000)
        out.append(np.sin(2 * np.pi * np.cumsum(barrido(f0, f0 * rg.uniform(0.7, 1.4), d)) / SR) * env(d, 0.005, d * 0.8))
        out.append(np.zeros(int(0.04 * SR)))
    return norm(np.concatenate(out), 0.4)


def chillido(seed=0):
    d = 0.25
    x = np.sin(2 * np.pi * np.cumsum(barrido(2200, 3400, d)) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * _t(d)))
    return norm(x * env(d, 0.01, 0.2), 0.45)


def montana(dur=4.0, seed=0):
    """Traqueteo de la montaña rusa que sube y el zumbido de la bajada."""
    t = _t(dur)
    x = np.zeros(len(t), np.float32)
    for k in range(int(dur * 0.45 * 6)):
        c = bp(ruido(0.03, seed + k), 800, 3000) * env(0.03, 0.001, 0.02)
        i = int(k / 6 * SR)
        x[i:i + len(c)] += c * 0.6
    w = whoosh(dur * 0.5, seed + 99, 300, 1400)
    i = int(dur * 0.48 * SR)
    x[i:i + len(w)] += w[:len(x) - i] * 0.8
    return norm(x, 0.45)


def aparece(seed=0, f=1200):
    d = 0.09
    return norm(np.sin(2 * np.pi * np.cumsum(barrido(f, f * 1.6, d)) / SR) * env(d, 0.002, 0.07), 0.3)


# ------------------------------------------------------------ pistas
def pistas():
    import sonidos_chile as SC
    import plano_c as Cc, plano_d as D, plano_e as E, plano_f as F, plano_g as G, plano_h as Hh
    from comun import TOTAL
    ev = [e for e in SC.pistas() if e[0] < Cc.T_INI]           # gancho (planos A-B) tal cual
    # la cama «cuerpo» de sonidos_chile arrancaba en la lengua: aquí solo hasta el laboratorio
    ev = [e for e in ev if len(e[1]) / SR < 60]

    def a(t, x, v=0.6, pan=0.0):
        ev.append((t, x, v, pan))

    # C — la llave falsa
    a(Cc.tCulpable - 0.05, signo(100), 0.45, 0.2)
    a(Cc.tCaps0 + 0.1, boing(101, 300, 700, 0.3), 0.5, 0.3)
    a(Cc.tLlave0, destello(102), 0.45, 0.4)
    a(Cc.T_MICRO, whoosh(0.9, 103, 1800, 200), 0.5)
    a(Cc.T_MICRO + 0.3, tramo(cuerpo(D.T_INI - Cc.T_MICRO, 104), 0.4), 0.3)
    for k in range(4):
        a(Cc.tCerraduras + 0.12 * k, aparece(105 + k, 900 + 120 * k), 0.4, -0.4 + 0.25 * k)
    a(Cc.tCuarenta, termo_sube(0.6, 110, 400, 1500), 0.45, -0.5)
    a(Cc.tAbre1, clac(111), 0.7, -0.4)
    a(Cc.tQuema, fuego(0.9, 112), 0.6, -0.4)
    a(Cc.tLlave - 0.1, destello(113), 0.4)
    a(Cc.tMete, clac(114), 0.8, -0.2)
    a(Cc.tAbre2, clac(115), 0.8, -0.2)
    a(Cc.tManda - 0.1, chispa(1.2, 116), 0.6, 0.3)
    a(Cc.tFuego - 0.05, sirena(1.6, 117), 0.5, 0.6)
    a(Cc.tFuego, fuego(1.0, 118), 0.5, 0.6)
    a(Cc.tJulius - 0.1, destello(119), 0.45)
    a(Cc.tNobel, caja_registradora(120), 0.4)
    a(Cc.tAmrit - 0.4, papel_(121), 0.45, -0.4)
    a(Cc.tMuerde, crujido(122), 0.7, 0.4)
    # D — el muro de vasos
    a(D.T_INI, whoosh(0.8, 130, 300, 1500), 0.4)
    a(D.tAno - 0.1, ficha(131, 660), 0.4)
    a(D.tScoville - 0.2, destello(132), 0.4, -0.3)
    for k in range(3):
        a(D.tLenguas + 0.1 * k, boing(133 + k, 400, 800, 0.2), 0.3, 0.2 * k)
    for k in range(6):
        a(D.tAgua + 0.45 * k, aparece(140 + k, 700 + 90 * k), 0.4, -0.5 + 0.18 * k)
    for k in range(3):
        a(D.tAzucar + 0.15 * k + 0.3, plip(150 + k, 1500), 0.35)
    a(D.tNada, bajon(153), 0.4, 0.4)
    for k in range(8):
        a(D.tOcho - 0.2 + 0.08 * k, aparece(160 + k, 1400), 0.3, -0.7)
    a(D.tPepper, tramo(termo_sube(2.6, 170, 300, 2600), 0.1), 0.5, 0.2)
    for k in range(30):
        a(D.tPepper + 0.1 * k, aparece(171 + k, 1000 + 40 * k), 0.12, (-0.5, 0.5)[k % 2])
    a(D.tRecord - 0.05, caja_registradora(205), 0.55)
    a(D.tArdio, tic_tac(2.0, 206), 0.45, 0.6)
    a(D.tSemillas - 0.1, whoosh(0.4, 207, 2000, 600), 0.4)
    a(D.tSemillas + 0.2, tachon(208), 0.45, 0.2)
    a(D.tBlanca, destello(209), 0.5, -0.2)
    a(D.tLino - 0.4, papel_(210), 0.45, -0.4)
    a(D.tPromedio, tic_tac(1.2, 211), 0.35, 0.4)
    a(D.tMuerdelo, boing(212, 300, 900, 0.4), 0.6, 0.2)
    # E — el tablero de emergencia
    a(E.tIncendio - 0.1, fuego(0.8, 220), 0.45, -0.6)
    a(E.tActiva - 0.1, chispa(0.5, 221), 0.5, -0.5)
    a(E.tActiva, tramo(sirena(E.tEntonces - E.tActiva, 222), 0.3), 0.3, -0.5)
    for k, tk in enumerate(E.T_LEV):
        a(tk - 0.2, palanca(230 + k), 0.7, -0.3 + 0.15 * k)
        a(tk, chispa(0.55, 235 + k), 0.4, 0.3)
    a(E.tEscurre + 0.4, glup(240), 0.4, 0.5)
    for k in range(4):
        a(E.tSuda + 0.3 + 0.3 * k, plip(241 + k, 1600 + 70 * k), 0.3, 0.5)
    for k in range(5):
        a(E.tLloras + 0.2 + 0.33 * k, plip(250 + k, 1100 + 80 * k), 0.3, 0.5)
    a(E.tFuego, tachon(256), 0.55, -0.6)
    a(E.tNoExiste, sello(257), 0.6, -0.6)
    for k in range(5):
        a(E.tVaso - 0.2 + 0.06 * k, aparece(260 + k, 900), 0.3, -0.5 + 0.2 * k)
    a(E.tError - 0.05, zumbador(0.7, 266), 0.7)
    a(E.tJorge - 0.4, papel_(267), 0.45, -0.4)
    a(E.tProbamos, tramo(bp(ruido(2.0, 268), 900, 3500) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * _t(2.0))), 0.1), 0.25, -0.3)
    a(E.tFunciono, bajon(269), 0.45, -0.3)
    a(E.tCaps4 - 0.3, whoosh(0.6, 270, 400, 1600), 0.4)
    a(E.tAgua4 - 0.2, salpica(271), 0.6)
    a(E.tPasea, tramo(norm(lp(ruido(1.4, 273), 900), 0.4), 0.2), 0.25)
    for k in range(12):
        a(E.tPrueba + 0.07 * k, aparece(280 + k, 1300), 0.15, (-0.6, -0.2)[k % 2])
    a(E.tLeche - 0.1, trago(295), 0.5, -0.4)
    a(E.tDiez, tic_tac(2.0, 296), 0.4, 0.1)
    a(E.tArdor + 0.3, termo_sube(0.8, 297, 1400, 500), 0.45, 0.4)
    a(E.tEntera + 0.1, ficha(298, 990), 0.4, -0.3)
    a(E.tEntera + 0.3, ficha(299, 1320), 0.4, -0.1)
    a(E.tAlcohol - 0.2, glup(300), 0.45, -0.7)
    a(E.tAlarmas6, termo_sube(2.2, 301, 1500, 600), 0.4)
    a(E.tDispara(), clac(302), 0.7)
    a(E.tDispara() + 0.1, sirena(1.6, 303), 0.35)
    # F — el viaje
    a(F.T_INI + 0.2, tramo(cuerpo(F.T_FIN - F.T_INI, 310), 0.4), 0.3)
    a(F.tSigue, whoosh(2.2, 311, 1800, 250), 0.45, -0.2)
    a(F.tEstomago, salpica(312), 0.5)
    a(F.tNoCausa, ficha(313, 1320), 0.45, 0.2)
    a(F.tEsas - 0.2, tramo(bp(ruido(2.0, 314), 2000, 5000) * 0.5, 0.2), 0.3, 0.5)
    a(F.tBacteria, crujido(315), 0.4, 0.5)
    a(F.tPero - 0.1, whoosh(0.6, 316, 300, 1600), 0.45)
    a(F.tSustos, signo(317), 0.5)
    a(F.tConcurso, caja_registradora(318), 0.35, -0.3)
    a(F.tApretaron, apreton_(319), 0.6, 0.4)
    a(F.tRompio, crujido(320), 0.45, -0.4)
    a(F.tRetiro, whoosh(0.7, 321, 600, 2400), 0.45, 0.4)
    a(F.tRetiro + 0.2, sello(322), 0.6, 0.3)
    a(F.tFleco - 0.4, papel_(323), 0.45, -0.3)
    for k in range(4):
        a(F.tPagan + 0.25 * k, moneda_clink(324 + k), 0.35, 0.1 * k)
    a(F.tNosotros, bajon(330), 0.35, 0.4)
    a(F.tUltima - 0.2, whoosh(1.0, 331, 1500, 200), 0.45, -0.3)
    a(F.tCerraduras4, aparece(332, 900), 0.5)
    a(F.tArde, clac(333), 0.6)
    a(F.tArde + 0.1, fuego(1.2, 334), 0.55)
    a(F.tDosVeces, ficha(335, 880), 0.45, -0.6)
    a(F.tMedicos, papel_(336), 0.4, 0.4)
    a(F.tJala - 0.05, sello(337), 0.9, 0.4)
    # G — el gusto
    a(G.T_INI + 0.3, tramo(parque(Hh.T_INI - G.T_INI, 340), 0.5), 0.25)
    a(G.tPorQue, signo(341), 0.45, -0.4)
    a(G.tMasoquismo - 0.2, boing(342, 300, 600, 0.3), 0.45)
    a(G.tPeligro, sirena(0.8, 343), 0.3, -0.5)
    a(G.tNoHay, destello(344), 0.35, -0.2)
    a(G.tMontana - 0.6, montana(4.5, 345), 0.5, 0.5)
    a(G.tEntrena - 0.2, whoosh(0.5, 350, 400, 1600), 0.4)
    for k in range(14):
        a(G.tSemanas + 0.25 * k, plip(351 + k, 1000 + 40 * k), 0.25, -0.3)
    a(G.tBajaron + 0.2, termo_sube(1.2, 366, 1300, 800), 0.4, 0.2)
    a(G.tDiario - 0.3, boing(367), 0.4, 0.6)
    a(G.tParches, papel_(368), 0.45, -0.3)
    a(G.tMaverick - 0.4, papel_(369), 0.4, 0.3)
    a(G.tGoma2, tramo(bp(ruido(1.6, 370), 900, 3500) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * _t(1.6))), 0.1), 0.25, -0.2)
    a(G.tExfoliante, destello(371), 0.45, -0.2)
    a(G.tRaspa, whoosh(0.8, 372, 400, 1800), 0.4, 0.3)
    a(G.tBotiquin, pop(373), 0.5, 0.4)
    for k in range(4):
        a(G.tAlguien3 + 0.6 * k, gorjeo(380 + k), 0.35, -0.5)
    a(G.tLlave3, clac(385), 0.4, 0.5)
    a(G.tEntra3, bajon(386), 0.4, 0.5)
    for k in range(6):
        a(G.tSiembran + 0.4 * k, pop(390 + k, 700, 1100, 0.1), 0.3, -0.3 + 0.15 * k)
    a(G.tBiologos - 0.3, gorjeo(397), 0.35, -0.6)
    a(G.tRatones, chillido(398), 0.5, -0.5)
    a(G.tRatones + 0.6, fuego(0.7, 399), 0.4, -0.5)
    a(G.tDestruyen, chillido(400), 0.4, -0.7)
    a(G.tAves, ficha(401, 1320), 0.35)
    a(G.tArruinamos, bajon(402), 0.45, -0.3)
    # H — el cierre
    a(Hh.tSanta - 0.4, papel_(410), 0.45, -0.4)
    a(Hh.tDuras, bajon(411), 0.3, -0.4)
    a(Hh.tNoche, destello(412), 0.5, 0.4)
    a(Hh.tHector - 0.4, papel_(413), 0.45, -0.4)
    a(Hh.tAzul, destello(414), 0.45, -0.4)
    a(Hh.tGraciasH, ficha(415, 990), 0.4)
    a(Hh.tLloran, plip(416, 1200), 0.3, 0.5)
    a(Hh.tTus, whoosh(0.5, 417, 400, 1500), 0.4)
    for k in range(6):
        a(Hh.tTus + 0.12 * k, papel_(418 + k), 0.2, -0.5)
    a(Hh.tCual, signo(425), 0.45, 0.3)
    a(Hh.tSuscribete, pop(426), 0.6, -0.3)
    a(Hh.tSuscribete + 0.15, ficha(427, 1320), 0.45, -0.2)
    a(Hh.tApaga, fuego(1.0, 428), 0.4, 0.5)
    a(Hh.tAgua, bajon(429), 0.35, 0.5)
    return [e for e in ev if e[0] < TOTAL]


def apreton_(seed=0, dur=0.7):
    from sonidos_chile import apreton
    return apreton(seed, dur)
