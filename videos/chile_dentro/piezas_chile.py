# -*- coding: utf-8 -*-
"""Piezas de la prueba del chile (14-dic-2026, vara de calidad §R75):
    mano(...)        mano de caricatura BIEN CONSTRUIDA: palma, 4 dedos con 3 falanges que se curvan en cascada, pulgar del
                     lado correcto; `antes=` pinta lo que sostiene ENTRE la palma y los dedos (los dedos tapan el objeto)
    brazo_ik(...)    brazo de dos huesos que LLEGA a un punto (la mano toca lo que agarra; el codo dobla hacia fuera)
    chile_x(...)     Pepper X (verde-amarillo, arrugado, colita torcida) con mordida opcional
    jalapeno(...)    jalapeño verde liso
    llamas(...)      fuego en capas (lavado naranja + núcleo amarillo + brillo + chispas)
    cocina()         fondo de cocina pintado (cacheado)
"""
import math

import numpy as np

from acuarela import (TINTA, H, W, brillo, cinta, curva, elipse, forma, lavado, linea, mancha_pts, rgb, tr)
_CACHE = {}


def cache(k, fn):
    if k not in _CACHE:
        _CACHE[k] = fn()
    return _CACHE[k]


from personajes import BLANCO, PIEL

PIEL_OSC = rgb("d9967a")
VERDE_X = rgb("b9c94a")
VERDE_X_OSC = rgb("7f8f25")
VERDE_J = rgb("3f8f3a")
VERDE_J_OSC = rgb("2a6127")
TALLO = rgb("6f8a3a")
NARANJA = rgb("f08a2c")
AMARILLO_F = rgb("ffd65a")
ROJO = rgb("e0453a")


# ------------------------------------------------------------ mano
def mano(im, x, y, ang, s, t, cierra=0.0, lado=1, seed=7000, antes=None, abre_pulgar=0.0):
    """Muñeca en (x, y); la mano apunta hacia `ang` (rad, 0 = derecha). cierra 0 = abierta, 1 = puño; los dedos se cierran
    en cascada (índice primero). lado = +1 / −1 voltea el pulgar (mano derecha/izquierda vista de frente)."""
    c, si = math.cos(ang), math.sin(ang)

    def T(p):
        p = np.asarray(p, np.float32).copy()
        p[:, 1] *= lado
        return np.stack([x + s * (p[:, 0] * c - p[:, 1] * si), y + s * (p[:, 0] * si + p[:, 1] * c)], 1).astype(np.float32)

    a_ = min(s, 2.6) * 0.8                                        # tinta fina aunque la mano sea grande
    # palma: más ancha en los nudillos que en la muñeca, nudillos en arco suave
    palma = curva([(-4, -10), (12, -14), (27, -15.5), (31, -6), (31.5, 4), (28, 14), (14, 15), (-4, 10)], 6, True)
    forma(im, T(palma), PIEL, t, seed, tinta=2.6 * a_, sombra=(PIEL_OSC, 0, 5 * lado, 0.45))
    if antes is not None:
        antes(im)
    # dedos: índice, medio, anular, meñique; 3 falanges (0.45/0.32/0.23) que se doblan en cascada hacia la palma
    base_y = (-11.2, -3.8, 3.6, 10.6)
    largo = (30, 33, 31, 24)
    ancho = (7.6, 8.0, 7.6, 6.6)
    for k in range(4):
        u = min(1.0, max(0.0, cierra * 1.3 - k * 0.1))          # índice primero
        p = np.array([29.5 + (0.8 if k in (1, 2) else 0), base_y[k]], np.float32)
        a = (k - 1.5) * 0.07
        pts = [p.copy()]
        for j, f in enumerate((0.45, 0.32, 0.23)):
            a += u * (0.95, 1.25, 1.05)[j]
            p = p + largo[k] * f * np.array([math.cos(a), math.sin(a)], np.float32)
            pts.append(p.copy())
        forma(im, T(cinta(pts, ancho[k], ancho[k] * 0.88)), PIEL, t, seed + 10 + k, tinta=2.2 * a_,
              sombra=(PIEL_OSC, 0, 2.5, 0.3))
        if u < 0.35:                                              # uña sutil, sin tinta
            q, r = pts[-1], pts[-2]
            dd = (q - r) / (np.linalg.norm(q - r) + 1e-6)
            c0 = q - dd * 3.0
            forma(im, T(elipse(c0[0], c0[1], 3.0, 2.4, math.atan2(dd[1], dd[0]))), rgb("f9e3d2"), t, seed + 20 + k,
                  tinta=0, amp=0.3)
    # pulgar: nace del costado de la palma cerca de la muñeca, dos falanges, apunta adelante-afuera; al cerrar cruza por delante
    u = min(1.0, cierra)
    b0 = np.array([4, 9], np.float32)
    a = 0.75 - 0.95 * u - 0.35 * abre_pulgar
    p1 = b0 + 15 * np.array([math.cos(a), math.sin(a)], np.float32)
    a2 = a - 0.25 - 0.9 * u
    p2 = p1 + 13 * np.array([math.cos(a2), math.sin(a2)], np.float32)
    forma(im, T(cinta([b0, p1, p2], 11.5, 7.6)), PIEL, t, seed + 30, tinta=2.3 * a_, sombra=(PIEL_OSC, 0, 2.5, 0.3))
    if cierra < 0.4:                                               # pliegue de la palma
        linea(im, T(curva([(6, 6), (14, 0), (22, -7)], 5)), 1.2 * a_, seed=seed + 40, t=t, alfa=0.45)
    return dict(palma=T([(22, 0)])[0], punta=T([(56, -4)])[0])


def brazo_ik(im, hombro, objetivo, l1, l2, ancho, t, col_manga, seed=7100, codo_lado=1, tinta=3.6):
    """Dos huesos que llegan a `objetivo` (si no alcanza, se estira hacia él). Devuelve (codo, muñeca, ángulo antebrazo)."""
    S = np.asarray(hombro, np.float32)
    P = np.asarray(objetivo, np.float32)
    d = P - S
    L = float(np.linalg.norm(d)) + 1e-6
    L = min(L, l1 + l2 - 1e-3)
    base = math.atan2(d[1], d[0])
    ca = (l1 * l1 + L * L - l2 * l2) / (2 * l1 * L)
    a1 = base + codo_lado * math.acos(max(-1.0, min(1.0, ca)))
    E = S + l1 * np.array([math.cos(a1), math.sin(a1)], np.float32)
    a2 = math.atan2(P[1] - E[1], P[0] - E[0])
    M = E + l2 * np.array([math.cos(a2), math.sin(a2)], np.float32)
    forma(im, cinta([S, E], ancho * 1.25, ancho * 1.1), col_manga, t, seed, tinta=tinta)
    forma(im, cinta([E - (M - E) * 0.05, M], ancho * 0.95, ancho * 0.85), PIEL, t, seed + 1, tinta=tinta * 0.95)
    return E, M, a2


# ------------------------------------------------------------ chiles
def chile_x(im, x, y, s, t, rot=0.0, mordida=0.0, seed=7200, brillo_f=0.0):
    """Pepper X: cuerpo verde-amarillo arrugado con nudos y colita torcida. mordida 0..1 = falta un pedazo de la punta."""
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, rot)

    if brillo_f > 0:
        brillo(im, x, y, 90 * s, rgb("ff9a3c"), 0.35 * brillo_f)
    punta = 46 - 16 * mordida
    pts = [(-30, -6), (-20, -16), (-8, -12), (4, -18), (16, -12), (28, -14), (punta, -4), (punta - 2, 6), (30, 12),
           (16, 9), (4, 16), (-8, 11), (-20, 15), (-31, 6)]
    forma(im, T(curva(pts, 6, True)), VERDE_X, t, seed, tinta=3.6 * s, sombra=(VERDE_X_OSC, 0, 8, 0.55),
          luz=(BLANCO, -4, -6, 0.28))
    for k, xx in enumerate((-12, 0, 12, 24)):                      # arrugas
        if xx < punta - 8:
            linea(im, T(curva([(xx, -10), (xx + 3, -2), (xx - 1, 6)], 5)), 1.8 * s, seed=seed + 5 + k, t=t, alfa=0.6)
    if mordida > 0.05:                                             # mordida: borde con dientes y carne clara
        bx = punta - 2
        forma(im, T(curva([(bx, -8), (bx - 5, -4), (bx - 1, 0), (bx - 6, 4), (bx - 1, 8)], 4, True)), rgb("f3eab0"), t,
              seed + 12, tinta=1.6 * s)
        for k in range(3):
            brillo(im, *T([(bx - 4, -4 + 4 * k)])[0], 3 * s, rgb("fff3a0"), 0.6)
    # cáliz y colita torcida
    forma(im, T(curva([(-34, -8), (-28, -14), (-24, -4), (-28, 10), (-35, 6)], 5, True)), TALLO, t, seed + 20, tinta=3 * s)
    forma(im, T(cinta(curva([(-32, -2), (-44, -10), (-50, -24), (-44, -34)], 5), 6, 4)), TALLO, t, seed + 21, tinta=2.6 * s)


def jalapeno(im, x, y, s, t, rot=0.0, seed=7300):
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, rot)
    forma(im, T(curva([(-30, -10), (0, -14), (30, -10), (44, 0), (30, 10), (0, 14), (-30, 10), (-34, 0)], 6, True)), VERDE_J,
          t, seed, tinta=3.6 * s, sombra=(VERDE_J_OSC, 0, 8, 0.55), luz=(BLANCO, -4, -6, 0.35))
    forma(im, T(cinta(curva([(-34, 0), (-46, -6), (-50, -16)], 4), 6, 4)), TALLO, t, seed + 1, tinta=2.6 * s)


# ------------------------------------------------------------ fuego en capas (§R75: efectos con varias capas)
def llamas(im, x, y, s, t, n=5, ang=-math.pi / 2, seed=7400, f=1.0):
    """Lengua de fuego que sale de (x, y) hacia `ang`: lavado naranja exterior, núcleo amarillo, brillo y chispas."""
    if f <= 0.01:
        return
    brillo(im, x + math.cos(ang) * 60 * s, y + math.sin(ang) * 60 * s, 110 * s * f, rgb("ff8a2a"), 0.45 * f)
    rg = np.random.default_rng(seed)
    for k in range(n):
        off = (k - (n - 1) / 2) / max(1, (n - 1) / 2)              # -1..1
        a = ang + off * 0.55 + 0.10 * math.sin(t * 7 + k * 1.7)
        L = (150 + 40 * math.sin(t * 11 + k * 2.3)) * s * f * (1.0 - 0.38 * abs(off))
        w = 46 * s * f * (1.0 - 0.3 * abs(off))
        perp = np.array([-math.sin(a), math.cos(a)])
        dirv = np.array([math.cos(a), math.sin(a)])
        q = np.array([x, y]) + perp * off * 22 * s
        ond = lambda u_, fase: perp * 16 * s * f * math.sin(t * 12 + k * 2.1 + fase) * u_
        izq = [q + perp * w * 0.5, q + dirv * L * 0.3 + perp * w * 0.55 + ond(0.3, 0), q + dirv * L * 0.62 + perp * w * 0.28 + ond(0.6, 1)]
        der = [q + dirv * L * 0.62 - perp * w * 0.28 + ond(0.6, 1), q + dirv * L * 0.3 - perp * w * 0.55 + ond(0.3, 0), q - perp * w * 0.5]
        tip = q + dirv * L + ond(1.0, 2)
        lavado(im, curva(izq + [tip] + der + [q - dirv * 10 * s], 6, True), ROJO, 0.38, seed + k, humedo=7, t=t, amp=1.0)
        izq2 = [q + perp * w * 0.36, q + dirv * L * 0.3 + perp * w * 0.38 + ond(0.3, 0), q + dirv * L * 0.55 + perp * w * 0.16 + ond(0.55, 1)]
        der2 = [q + dirv * L * 0.55 - perp * w * 0.16 + ond(0.55, 1), q + dirv * L * 0.3 - perp * w * 0.38 + ond(0.3, 0), q - perp * w * 0.36]
        lavado(im, curva(izq2 + [q + dirv * L * 0.85 + ond(0.85, 2)] + der2, 6, True), NARANJA, 0.85, seed + 10 + k, humedo=5)
        core = [q + perp * w * 0.18, q + dirv * L * 0.25 + perp * w * 0.2 + ond(0.25, 0), q + dirv * L * 0.5 + ond(0.5, 1),
                q + dirv * L * 0.25 - perp * w * 0.2 + ond(0.25, 0), q - perp * w * 0.18]
        lavado(im, curva(core, 6, True), AMARILLO_F, 0.95, seed + 20 + k, humedo=3)
    for k in range(int(7 * f)):                                    # chispas que suben en arco y se apagan
        ph = (t * 1.6 + rg.random()) % 1.0
        a = ang + rg.normal(0, 0.5)
        r = ph * 190 * s
        cx = x + math.cos(a) * r + 30 * s * math.sin(ph * 6 + k)
        cy = y + math.sin(a) * r - 40 * s * ph * ph
        brillo(im, cx, cy, 6 * s * (1 - ph), AMARILLO_F, 1.2 * (1 - ph))


# ------------------------------------------------------------ fondo
def _cocina():
    im = np.empty((H, W, 3), np.float32)
    im[:] = rgb("f6ecd9")
    lavado(im, np.array([(0, 0), (W, 0), (W, H * 0.62), (0, H * 0.66)], np.float32), rgb("f4d9b4"), 0.55, 9100, humedo=14)
    # azulejos de talavera suaves
    for i in range(0, W, 120):
        for j in range(60, int(H * 0.58), 120):
            lavado(im, mancha_pts(i + 60, j, 44, 9200 + i + j, irreg=0.08), rgb("bcd6e8"), 0.35, 9300 + i * 3 + j, humedo=5)
            lavado(im, elipse(i + 60, j, 12, 12), rgb("4b78b8"), 0.3, 9400 + i + j)
    # ventana con luz
    lavado(im, np.array([(1380, 120), (1760, 120), (1760, 480), (1380, 480)], np.float32), rgb("fff1c8"), 0.85, 9500, humedo=8)
    brillo(im, 1570, 300, 260, rgb("fff0c0"), 0.35)
    # mesa de madera (frente)
    lavado(im, np.array([(0, H * 0.74), (W, H * 0.72), (W, H), (0, H)], np.float32), rgb("c98f55"), 0.95, 9600, humedo=10)
    for k in range(6):
        y0 = H * 0.78 + k * 42
        lavado(im, cinta(curva([(0, y0), (W * 0.4, y0 + 6), (W, y0 - 4)], 6), 5, 5), rgb("8a5a34"), 0.35, 9700 + k)
    return im


def cocina():
    return cache("cocina", _cocina)
