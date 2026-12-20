# -*- coding: utf-8 -*-
"""SFX sintetizados de la prueba del chile (14-dic; base: video del chicle) (bloques de sfx_proc.py) anclados a las mismas palabras que la animación
(importa las anclas de cada plano_*.py). Sonidos nuevos de este video: bomba que se infla, masticar, tripas, ácido que
chisporrotea, apretón de músculo, escoba, bacterias, monedas, pájaros y grillos, olla que hierve."""
import math

import numpy as np

from sfx_proc import (SR, _rng, _t, barrido, bip, boing, bp, burbuja, destello, env, glup, hp, latido, lp, norm, osc, pop,
                      ruido, signo, trago, whoosh)


def tramo(x, fade=0.5):
    n = int(fade * SR)
    x = x.copy()
    x[:n] *= np.linspace(0, 1, n)
    x[-n:] *= np.linspace(1, 0, n)
    return x


# ------------------------------------------------------------ camas
def parque(dur, seed=0):
    """Aire libre: viento suave + pájaros (gorjeos con barrido) de vez en cuando."""
    x = lp(ruido(dur, seed), 500, 2) * 0.35
    rg = _rng(seed + 1)
    for k in range(int(dur * 0.8)):
        d = rg.uniform(0.08, 0.16)
        f0 = rg.uniform(2600, 4200)
        p = osc(1, d) * 0
        for j in range(rg.integers(2, 5)):
            c = np.sin(2 * np.pi * np.cumsum(barrido(f0, f0 * rg.uniform(0.7, 1.4), d)) / SR) * env(d, 0.005, d * 0.8)
            i = int((rg.uniform(0, dur - 1) + j * d * 1.3) * SR)
            x[i:i + len(c)] += c * 0.12
    return norm(x, 0.35)


def selva(dur, seed=0):
    """Selva: grillos (pulsos agudos) + pájaros graves + rumor de hojas."""
    t = _t(dur)
    x = bp(ruido(dur, seed), 300, 1600) * 0.25
    gr = osc(4300, dur) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 28 * t))) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.7 * t)) ** 4
    x += gr * 0.06
    rg = _rng(seed + 3)
    for k in range(int(dur * 0.5)):
        d = 0.35
        f = rg.uniform(700, 1300)
        c = np.sin(2 * np.pi * np.cumsum(barrido(f, f * 1.5, d)) / SR) * env(d, 0.02, 0.3)
        i = int(rg.uniform(0, dur - 0.5) * SR)
        x[i:i + len(c)] += c * 0.12
    return norm(x, 0.35)


def cuerpo(dur, seed=0, f=48):
    """Por dentro del cuerpo: rumor grave líquido + latido lejano + gorgoteos."""
    t = _t(dur)
    x = lp(ruido(dur, seed), 180, 2) * 0.6 + osc(f, dur) * 0.15 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.3 * t))
    lt = latido(seed)
    for k in range(int(dur / 0.9)):
        i = int(k * 0.9 * SR)
        x[i:i + len(lt)] += lt[:max(0, len(x) - i)] * 0.25
    rg = _rng(seed + 5)
    for k in range(int(dur * 0.6)):
        g = tripas(seed + 10 + k, dur=rg.uniform(0.3, 0.7))
        i = int(rg.uniform(0, dur - 1) * SR)
        x[i:i + len(g)] += g * 0.25
    return norm(x, 0.35)


# ------------------------------------------------------------ eventos
def inflar(dur=1.6, seed=0):
    """Bomba de chicle que se infla: soplido filtrado que sube de tono."""
    t = _t(dur)
    f = 300 + 900 * (t / dur) ** 1.5
    x = ruido(dur, seed) * 0.6
    out = np.zeros_like(x)
    for k in range(0, len(x), 2048):
        out[k:k + 2048] = bp(x[k:k + 2048], f[k] * 0.8, f[k] * 1.4)
    return norm(out * env(dur, 0.2, dur * 0.2), 0.5)


def masticar(n=4, seed=0):
    """Masticar chicle: chasquidos húmedos (ruido corto filtrado + pop grave)."""
    d = 0.22
    out = np.zeros(int(n * d * SR) + SR // 4, np.float32)
    for k in range(n):
        c = bp(ruido(0.07, seed + k), 600, 2400) * env(0.07, 0.002, 0.05) * 0.7
        p_ = pop(seed + k, 300, 160, 0.08)[:len(c)]
        c[:len(p_)] += p_ * 0.4
        i = int(k * d * SR)
        out[i:i + len(c)] += c
    return norm(out, 0.5)


def tripas(seed=0, dur=0.6):
    """Gorgoteo de tripas: burbujas graves en serie con un barrido."""
    t = _t(dur)
    f = 90 + 60 * np.sin(2 * np.pi * (3 + seed % 3) * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * 11 * t) ** 2)
    x += lp(ruido(dur, seed), 400) * 0.4
    return norm(x * env(dur, 0.05, dur * 0.6), 0.5)


def acido(dur=1.4, seed=0):
    """Chisporroteo de ácido: crepitar agudo de impulsos aleatorios."""
    x = np.zeros(int(dur * SR), np.float32)
    rg = _rng(seed)
    for k in range(int(dur * 120)):
        i = int(rg.uniform(0, dur - 0.01) * SR)
        c = hp(ruido(0.004, seed + k), 3000) * rg.uniform(0.2, 1)
        x[i:i + len(c)] += c
    return norm(x * env(dur, 0.1, 0.4), 0.45)


def apreton(seed=0, dur=0.7):
    """Apretón de músculo (peristalsis): squish grave que baja."""
    x = np.sin(2 * np.pi * np.cumsum(barrido(220, 70, dur)) / SR) * 0.5 + lp(ruido(dur, seed), 600) * 0.5
    return norm(x * env(dur, 0.08, dur * 0.7), 0.5)


def barrer(dur=1.2, seed=0):
    """Escobazo: ráfaga de ruido de cerdas (pasa de grave a agudo) + whoosh."""
    x = bp(ruido(dur, seed), 1200, 6000) * env(dur, 0.25, 0.6)
    return norm(x + whoosh(dur, seed + 1, 200, 1800)[:len(x)] * 0.5, 0.55)


def bacterias(dur=2.0, seed=0):
    """Multitud de bacterias: chirridos agudos tipo cuchicheo."""
    x = np.zeros(int(dur * SR), np.float32)
    rg = _rng(seed)
    for k in range(int(dur * 9)):
        d = rg.uniform(0.05, 0.12)
        f = rg.uniform(900, 2200)
        c = osc(f, d, "tri") * env(d, 0.005, d * 0.7) * (1 + 0.4 * osc(37, d))
        i = int(rg.uniform(0, dur - 0.15) * SR)
        x[i:i + len(c)] += c * 0.25
    return norm(x, 0.4)


def moneda_clink(seed=0):
    d = 0.6
    x = sum(osc(f, d) * env(d, 0.001, 0.5 / (1 + j)) * (0.6 / (1 + j)) for j, f in enumerate((2100, 3350, 5200, 6100)))
    return norm(x, 0.5)


def olla(dur=2.0, seed=0):
    """Olla que hierve: burbujas grandes y vapor."""
    x = hp(ruido(dur, seed), 2000) * 0.15
    rg = _rng(seed + 1)
    for k in range(int(dur * 8)):
        b = burbuja(seed + k, rg.uniform(0.6, 1.6))
        i = int(rg.uniform(0, dur - 0.2) * SR)
        x[i:i + len(b)] += b[:max(0, len(x) - i)] * 0.4
    return norm(x * env(dur, 0.2, 0.5), 0.45)


def tachon(seed=0):
    d = 0.32
    x = bp(ruido(d, seed), 1500, 5000) * env(d, 0.01, 0.25)
    p = pop(seed, 500, 200, 0.12)
    x[:len(p)] += p[:len(x)] * 0.3
    return norm(x, 0.5)


def ficha(seed=0, f=880):
    d = 0.12
    return norm(osc(f, d, "tri") * env(d, 0.002, 0.1) + osc(f * 2, d) * env(d, 0.002, 0.05) * 0.3, 0.45)


def caja_registradora(seed=0):
    """«Ding» antiguo para la caja de 1870: campanita + traqueteo."""
    d = 1.0
    x = osc(1760, d) * env(d, 0.002, 0.9) * 0.5 + osc(2637, d) * env(d, 0.002, 0.6) * 0.3
    x[:int(0.12 * SR)] += bp(ruido(0.12, seed), 800, 3000) * 0.4
    return norm(x, 0.5)


# ------------------------------------------------------------ pistas
def crujido(seed=0):
    """Mordida a un chile: chasquido seco + crujido de fibras (varios clics filtrados)."""
    d = 0.35
    x = np.zeros(int(d * SR), np.float32)
    rg = _rng(seed)
    for k in range(9):
        c = hp(ruido(0.025, seed + k), 1800) * env(0.025, 0.001, 0.02)
        i = int((0.01 + 0.03 * k + rg.uniform(0, 0.01)) * SR)
        x[i:i + len(c)] += c * (1.0 - 0.08 * k)
    p_ = pop(seed, 420, 180, 0.09)
    x[:len(p_)] += p_ * 0.5
    return norm(x, 0.8)


def fuego(dur=1.2, seed=0):
    """Llamarada: soplo grave que crece + chisporroteo."""
    t = _t(dur)
    x = lp(ruido(dur, seed), 900, 2) * env(dur, 0.08, dur * 0.7, 2.0)
    rg = _rng(seed + 1)
    for k in range(int(dur * 25)):
        c = hp(ruido(0.008, seed + 10 + k), 2500) * env(0.008, 0.0005, 0.006)
        i = int(rg.uniform(0, dur - 0.01) * SR)
        x[i:i + len(c)] += c * rg.uniform(0.2, 0.6)
    return norm(x, 0.7)


def crepitar(dur, seed=0):
    rg = _rng(seed)
    x = lp(ruido(dur, seed), 400, 2) * 0.25
    for k in range(int(dur * 30)):
        c = hp(ruido(0.006, seed + 20 + k), 3000) * env(0.006, 0.0005, 0.005)
        i = int(rg.uniform(0, dur - 0.01) * SR)
        x[i:i + len(c)] += c * rg.uniform(0.1, 0.5)
    return norm(x, 0.4)


def plip(seed=0, f=1300):
    d = 0.09
    return norm(osc(1, d) * 0 + np.sin(2 * np.pi * np.cumsum(barrido(f, f * 1.8, d)) / SR) * env(d, 0.002, 0.07), 0.4)


def zumbido_horno(dur, seed=0):
    t = _t(dur)
    x = osc(60, dur) * 0.4 + osc(120, dur) * 0.2 + lp(ruido(dur, seed), 250) * 0.4
    return norm(x * env(dur, 0.3, 0.4, 1.0), 0.45)


def congelar(seed=0):
    """Todo se detiene: cinta que frena (barrido que cae) + golpe sordo."""
    d = 0.6
    x = np.sin(2 * np.pi * np.cumsum(barrido(700, 60, d)) / SR) * env(d, 0.005, 0.5)
    x = x + bp(ruido(d, seed), 300, 1500) * env(d, 0.005, 0.3) * 0.3
    return norm(x, 0.6)


def termo_sube(dur=0.6, seed=0, f0=500, f1=1400):
    t = _t(dur)
    x = np.sin(2 * np.pi * np.cumsum(barrido(f0, f1, dur)) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 18 * t)) * env(dur, 0.02, 0.1)
    return norm(x, 0.35)


def sello(seed=0):
    d = 0.45
    x = lp(ruido(d, seed), 300, 2) * env(d, 0.001, 0.35) + osc(70, d) * env(d, 0.001, 0.3) * 0.8
    return norm(x, 0.9)


def salpica(seed=0):
    d = 0.5
    x = bp(ruido(d, seed), 800, 4000) * env(d, 0.003, 0.4)
    for k in range(4):
        b = burbuja(seed + k)
        i = int((0.05 + 0.07 * k) * SR)
        x[i:i + len(b)] += b[:max(0, len(x) - i)] * 0.4
    return norm(x, 0.7)


def pistas():
    import plano_a as A, plano_b as B
    from comun import TOTAL
    ev = []

    def a(t, x, v=0.6, pan=0.0):
        ev.append((t, x, v, pan))

    # cocina: ambiente suave hasta que arde
    a(0, tramo(parque(A.tArde, 1)), 0.25)
    # gancho
    a(A.tImagina - 0.1, whoosh(0.45, 2, 300, 1400), 0.35, 0.3)
    a(A.tChile + 0.02, crujido(3), 0.95)
    a(A.tChile + 0.35, masticar(6, 4), 0.55)
    a(A.tPicante + 0.1, destello(5), 0.45, 0.3)
    a(A.tUno - 0.1, papel_(6), 0.5, 0.5)
    a(A.tUno + 0.25, ficha(7, 660), 0.4, 0.3)
    a(A.tCientos - 0.1, termo_sube(0.6, 8, 300, 1800), 0.6, 0.6)
    a(A.tVeces - 0.05, tachon(9), 0.6, 0.5)
    a(A.tJalapeno, boing(10, 500, 300, 0.25), 0.45, 0.3)
    a(A.tJalapeno + 0.55, papel_(11), 0.4, 0.5)
    # reacción
    a(A.tArde - 0.1, fuego(1.4, 12), 0.95)
    a(A.tArde + 0.3, tramo(crepitar(B.T_INI - A.tArde, 13), 0.3), 0.35)
    a(A.tArde - 0.2, whoosh(0.4, 14, 2000, 400), 0.5, 0.6)          # el chile sale volando
    for k in range(7):
        a(A.tLloran + 0.1 + k * 0.33, plip(20 + k, 1100 + 90 * k), 0.35, (-0.6, 0.6)[k % 2])
    a(A.tEscurre, glup(30), 0.4)
    for k in range(5):
        a(A.tSudas + 0.1 + k * 0.28, plip(40 + k, 1700 + 60 * k), 0.3, (0.5, -0.5)[k % 2])
    a(A.tComo - 0.2, tramo(zumbido_horno(B.T_INI - A.tComo + 0.3, 50), 0.3), 0.5)
    a(A.tHorno - 0.1, ficha(51, 1320), 0.5)                          # «¡ding!» de horno
    # el engaño
    a(B.tPero - 0.05, congelar(60), 0.8)
    a(B.tPero + 0.05, boing(61), 0.5, 0.6)
    a(B.tPero + 0.2, bip(62), 0.5, 0.6)
    a(B.tRaro, signo(63), 0.5, 0.6)
    a(B.tTu - 0.1, whoosh(0.5, 64, 1800, 500), 0.4, 0.3)
    a(B.tNo - 0.05, termo_sube(0.5, 65, 500, 1300), 0.5, 0.3)
    a(B.tQuemando, termo_sube(0.45, 66, 1300, 400), 0.5, 0.3)
    a(B.tQuemando + 0.05, ficha(67, 880), 0.45, 0.4)
    a(B.tSolo(), termo_sube(0.25, 68, 700, 760), 0.4, 0.3)
    a(B.tSolo() + 0.2, ficha(69, 990), 0.4, 0.4)
    a(B.tEngano - 0.02, sello(70), 0.95)
    a(B.tEngano + 0.1, whoosh(0.8, 71, 600, 200), 0.35)               # el fuego se apaga en humo
    # la lengua
    a(B.tY, whoosh(0.9, 80, 200, 1800), 0.5)
    a(B.T_LENGUA + 0.3, tramo(cuerpo(TOTAL - B.T_LENGUA, 81), 0.4), 0.35)
    a(B.tQuien + 0.05, signo(82), 0.45, 0.2)
    a(B.tEnganando + 0.45, whoosh(0.3, 83, 1500, 600), 0.3, 0.2)
    a(B.tKuri - 0.05, bip(84), 0.5, 0.5)
    a(B.tMeter - 0.15, boing(85, 300, 700, 0.35), 0.6, 0.3)
    a(B.tLengua + 0.05, salpica(86), 0.8)
    a(B.tLengua + 0.5, glup(87), 0.5)
    return ev


def barrido_cinta(dur=1.5, seed=0):
    """Rastro de la bolita en el mapa / cinta métrica que se desenrolla: tiza suave."""
    x = bp(ruido(dur, seed), 2000, 6000) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * _t(dur)))
    return norm(x * env(dur, 0.05, 0.3), 0.3)


def bajon(seed=0):
    """«Wah-wah» de fracaso: dos notas que bajan."""
    out = []
    for f0, f1 in ((392, 370), (330, 262)):
        d = 0.35
        out.append(osc(1, d) * 0 + np.sin(2 * np.pi * np.cumsum(barrido(f0, f1, d)) / SR) * env(d, 0.02, 0.3))
    return norm(np.concatenate(out), 0.45)


def tic_tac(dur=1.5, seed=0):
    x = np.zeros(int(dur * SR), np.float32)
    for k in range(int(dur * 4)):
        c = bp(ruido(0.02, seed + k), 2500 if k % 2 else 1800, 7000) * env(0.02, 0.001, 0.015)
        i = int(k * 0.25 * SR)
        x[i:i + len(c)] += c
    return norm(x, 0.4)


def papel_(seed=0):
    d = 0.5
    return norm(bp(ruido(d, seed), 1000, 7000) * env(d, 0.05, 0.4) * (0.5 + 0.5 * np.sin(2 * np.pi * 14 * _t(d))), 0.4)
