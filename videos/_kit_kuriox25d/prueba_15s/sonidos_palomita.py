# -*- coding: utf-8 -*-
"""SFX sintetizados de la prueba 2.5D (palomita), anclados a las mismas palabras que plano_p.py. Nuevos: chisporroteo de
sartén, tictac de granos que brincan, bisagra de cartón, plip de agua, siseo de vapor que sube, ¡POP! grave con cola."""
import math

import numpy as np

from sfx_proc import SR, _rng, _t, barrido, bip, boing, bp, burbuja, destello, env, hp, lp, norm, osc, pop, ruido, whoosh


def tramo(x, fade=0.3):
    n = int(fade * SR)
    x = x.copy()
    x[:n] *= np.linspace(0, 1, n)
    x[-n:] *= np.linspace(1, 0, n)
    return x


def sarten(dur, seed=0, sube=0.0):
    """Chisporroteo de aceite: clics de ruido filtrado al azar, más densos si `sube`."""
    n = int(dur * SR)
    x = lp(ruido(dur, seed), 2500) * 0.08
    rg = _rng(seed + 1)
    for k in range(int(dur * 28)):
        i = rg.integers(0, n - 800)
        dens = 1 + sube * i / n
        if rg.random() > 0.65 * dens:
            continue
        c = hp(ruido(0.012, seed + k), 2500) * env(0.012, 0.0005, 0.01) * rg.uniform(0.3, 1)
        x[i:i + len(c)] += c
    return x


def tic(seed=0):
    return hp(ruido(0.03, seed), 1800) * env(0.03, 0.001, 0.025) * 0.8 + osc(2400, 0.03) * env(0.03, 0.001, 0.02) * 0.2


def bisagra(seed=0, dur=0.45):
    f = barrido(380, 260, dur)
    tri = np.sign(np.sin(2 * math.pi * np.cumsum(f) / SR)) * 0.3
    return bp(tri + 0.4 * ruido(dur, seed), 300, 2400) * env(dur, 0.02, dur * 0.9) * (1 + 0.4 * np.sin(_t(dur) * 60))


def plip(seed=0, f=1500):
    b = burbuja(seed, 0.7) * 0.8
    c = osc(f, 0.06) * env(0.06, 0.001, 0.05) * 0.25
    b[:len(c)] += c[:len(b)]
    return b


def siseo(dur, seed=0):
    x = bp(ruido(dur, seed), 3000, 9000) * np.linspace(0.2, 1, int(dur * SR)) ** 1.5
    return x * env(dur, 0.05, dur * 0.95, 1.5)


def gran_pop(seed=0):
    d = 0.9
    t = _t(d)
    golpe = lp(ruido(d, seed), 900) * np.exp(-t * 18) * 1.4
    cuerpo = np.sin(2 * math.pi * np.cumsum(barrido(180, 55, d)) / SR) * np.exp(-t * 6) * 0.9
    chas = hp(ruido(d, seed + 1), 1500) * np.exp(-t * 30) * 0.7
    return norm(golpe + cuerpo + chas, 0.95)


def pistas():
    import plano_p as Q
    from comun import TOTAL
    ev = []

    def a(t, x, v=0.6, pan=0.0):
        ev.append((t, x, v, pan))

    a(0, tramo(sarten(Q.tAbramos + 0.6, 1)), 0.5)                         # sartén caliente (multiplano)
    for k, t in enumerate(np.arange(0.25, Q.tAbramos, 0.31)):
        a(float(t), tic(10 + k), 0.25 + 0.1 * (k % 3), ((k * 0.37) % 1.4) - 0.7)
    for k, tr in enumerate(sorted(Q.REVIENTAN.values())):
        a(tr, pop(20 + k, 1100 - 120 * k, 380), 0.55, (-0.6, 0.5, 0.3)[k % 3])
    a(Q.tPalomita - 0.1, bip(30, 1500), 0.3, 0.3)                            # «?»
    a(Q.tAbramos - 0.15, whoosh(0.7, 31, 250, 1800), 0.45, 0.4)               # la cámara orbita
    a(Q.tAbramos + 0.2, bisagra(32), 0.55, -0.3)                             # se abre la cáscara
    a(Q.tAbramos + 0.15, bip(33, 1100, 0.06), 0.35, -0.6)                    # llega Kuri
    a(Q.tCascara - 0.05, boing(34, 420, 640, 0.22), 0.35, -0.3)              # rótulo
    for k in range(5):
        a(Q.tAgua - 0.1 + 0.08 * k + 0.12, plip(40 + k, 1300 + 140 * k), 0.4, -0.2 + 0.1 * k)
    a(Q.tCatorce - 0.25, whoosh(0.4, 50, 600, 2400), 0.35, 0.6)              # el disco se voltea
    a(Q.tCatorce + 0.15, destello(51), 0.3, 0.6)
    a(Q.t180 - 0.3, tramo(sarten(Q.tRev2 - Q.t180 + 0.3, 60, sube=2.5), 0.2), 0.6)   # el fuego sube
    a(Q.t180 - 0.2, np.sin(2 * math.pi * np.cumsum(barrido(300, 1400, 0.9)) / SR) * env(0.9, 0.05, 0.8) * 0.25, 0.45, 0.6)
    a(Q.tVapor - 0.4, siseo(Q.tRev2 - Q.tVapor + 0.4, 61), 0.4)
    for k in range(5):
        a(Q.tVapor - 0.3 + 0.07 * k, burbuja(70 + k, 1.3), 0.3, -0.2)
    a(Q.tRev2 - 0.05, gran_pop(80), 1.0)
    a(Q.tRev2, whoosh(0.5, 81, 1800, 300), 0.45, -0.7)
    a(Q.tRev2 + 0.03, whoosh(0.5, 82, 1700, 320), 0.45, 0.7)
    a(Q.tRev2 + 0.2, boing(83, 300, 520, 0.35), 0.45, -0.6)                  # Kuri se asusta
    a(Q.tEspuma - 0.05, boing(84, 260, 180, 0.4), 0.5)                       # la espuma se asienta
    a(Q.tEspuma + 0.3, destello(85), 0.3, 0.2)
    for k, fp in enumerate(Q.FONDO_POP):                                      # palomitas del fondo (lejos = más quedito)
        a(fp[3], pop(90 + k, 1000 + 90 * k, 360), 0.32, max(-0.8, min(0.8, fp[0] / 1200)))
    return [e for e in ev if e[0] < TOTAL]
