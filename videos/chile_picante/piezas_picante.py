# -*- coding: utf-8 -*-
"""Piezas del largo del chile (19-dic-2026, kit acuarela + vara §R75). Nuevas para este video:
    candado(...)     la «alarma de calor» (receptor TRPV1) = candado con argolla que SALTA al abrirse y foco rojo arriba
    capsaicina(...)  la molécula hecha personaje: anillo con cara + cola en zigzag que termina en LLAVE (la llave falsa)
    nervio(...)      cable amarillo de tinta con una chispa que corre (la señal) y deja estela
    cerebro(...)     cerebro de caricatura con cara y sirena encima (protocolo de incendio)
    vaso(...)        vaso de vidrio con líquido que se mece (agua, leche, refresco con burbujas)
    gotitas_aceite(...)  gotas amarillas de capsaicina que el agua solo pasea
    pajaro(...)      pájaro chibi (cuerpo, ala que aletea, pico que abre)
    raton(...)       ratón chibi (para el que sí siente el picante)
    reloj(...)       reloj de pared con manecillas que giran
"""
import math

import numpy as np

from acuarela import (TINTA, H, W, brillo, cinta, clamp, curva, e_back, e_out, elipse, forma, lavado, lerp, linea, mancha_pts,
                      pr, rgb, rotulo, rrect, suave, tr)
from personajes import AMARILLO, BLANCO, _ojos

ORO = rgb("e8b53e")
ORO_OSC = rgb("a8781e")
ROJO_A = rgb("e0453a")
NARANJA_C = rgb("f08a2c")
NERVIO = rgb("f3d77a")
NERVIO_OSC = rgb("c9a23e")
ROSA_C = rgb("f2a1b0")
ROSA_OSC = rgb("c96a7e")
AZUL_A = rgb("8fc4e8")
LECHE = rgb("fbf8f0")


# ------------------------------------------------------------ candado (alarma de calor / TRPV1)
def candado(im, x, y, s, t, abre=0.0, alarma=0.0, seed=12000, rot=0.0, col=None, alfa=1.0):
    """(x, y) = centro del cuerpo. abre 0..1 = la argolla sube y gira (con rebote si se pasa por e_back);
    alarma 0..1 = foco rojo encendido con halo."""
    col = ORO if col is None else col

    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, rot)
    # argolla en U: al abrirse SUBE y gira sobre su pata izquierda (la derecha queda libre)
    u = [(-30, -8), (-30, -40)] + [(30 * math.cos(a), -40 + 30 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 18)] + \
        [(30, -40), (30, -8)]
    sube, gira = 30 * abre, -0.55 * clamp(abre * 1.3 - 0.3)
    ca, sa = math.cos(gira), math.sin(gira)
    u = [(-30 + (px + 30) * ca - (py + 8) * sa, -8 - sube + (px + 30) * sa + (py + 8) * ca) for px, py in u]
    forma(im, T(cinta(u, 15, 15, cap=3)), rgb("b8bec8"), t, seed, tinta=3 * s, alfa=alfa, luz=(BLANCO, -3, -3, 0.35))
    forma(im, T(rrect(0, 8, 92, 74, 18)), col, t, seed + 2, tinta=4 * s, alfa=alfa, sombra=(ORO_OSC, 0, 14, 0.55),
          luz=(BLANCO, -14, -10, 0.25))
    forma(im, T(curva([(-7, 0), (0, -9), (7, 0), (4, 22), (-4, 22)], 4, True)), TINTA, t, seed + 3, tinta=0, alfa=alfa)
    # foco
    fx, fy = T([(34, -24)])[0]
    forma(im, elipse(fx, fy, 11 * s, 11 * s), lerp(rgb("7a3a3a"), ROJO_A, alarma), t, seed + 4, tinta=2.4 * s, alfa=alfa)
    if alarma > 0.01:
        parpa = 0.6 + 0.4 * math.sin(t * 18)
        brillo(im, fx, fy, 70 * s, rgb("ff5a4a"), 0.9 * alarma * parpa * alfa)


# ------------------------------------------------------------ la capsaicina con su cola-llave
def capsaicina(im, x, y, s, t, rot=0.0, cara="normal", seed=12100, ondula=1.0, alfa=1.0, boca="sonrisa"):
    """(x, y) = centro del anillo (la cabeza). La cola sale hacia la derecha (en coords locales) y termina en la llave:
    rot gira todo. Devuelve el punto de la punta de la llave en pantalla."""
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, rot)
    # cola en zigzag (cadena de carbonos) con un poco de ondulación
    pts = []
    for k in range(9):
        px = 46 + k * 26
        py = (12 if k % 2 else -12) + 6 * ondula * math.sin(t * 6 + k * 0.7)
        pts.append((px, py))
    linea(im, T(pts), 9 * s, col=rgb("c8462e"), seed=seed, t=t, alfa=alfa, punta=False)
    for k, p in enumerate(pts[::2]):
        forma(im, T(elipse(p[0], p[1], 7, 7)), NARANJA_C, t, seed + 10 + k, tinta=2 * s, alfa=alfa)
    # la llave al final: caña + dientes
    kx, ky = pts[-1][0] + 8, pts[-1][1]
    forma(im, T(rrect(kx + 34, ky, 70, 16, 6)), ORO, t, seed + 20, tinta=3 * s, alfa=alfa, luz=(BLANCO, 0, -4, 0.3))
    for j, (dx, h) in enumerate(((18, 16), (36, 24), (54, 12))):
        forma(im, T(rrect(kx + dx, ky + 10 + h / 2, 11, h, 3)), ORO, t, seed + 21 + j, tinta=2.4 * s, alfa=alfa)
    punta = T([(kx + 70, ky)])[0]
    # cabeza = anillo hexagonal (la parte «vainilla»)
    hexa = [(36 * math.cos(a), 36 * math.sin(a)) for a in np.linspace(math.pi / 6, math.pi / 6 + 2 * math.pi, 7)[:-1]]
    forma(im, T(curva(hexa, 3, True)), ROJO_A, t, seed + 30, tinta=4.2 * s, alfa=alfa, sombra=(rgb("a02a22"), 0, 10, 0.5),
          luz=(BLANCO, -8, -10, 0.25))
    forma(im, T(curva([(a * 0.62, b * 0.62) for a, b in hexa], 3, True)), rgb("f2765e"), t, seed + 31, tinta=1.6 * s, alfa=alfa)
    # cuernitos (los dos oxígenos del anillo) = como antenas pícaras
    for d in (-1, 1):
        linea(im, T([(-18 * d, -30), (-26 * d, -52)]), 5 * s, seed=seed + 40 + d, t=t, alfa=alfa)
        forma(im, T(elipse(-26 * d, -56, 7, 7)), rgb("6fb8e8"), t, seed + 42 + d, tinta=2 * s, alfa=alfa)
    ojos = T([(-11, -6), (11, -6)])
    _ojos(im, cara, ojos, 0, s * 0.9, t, seed + 50)
    if cara == "normal":                                  # cejas de pícaro
        for i, d in enumerate((-1, 1)):
            linea(im, T([(d * 4, -19), (d * 17, -15)]), 3.2 * s, seed=seed + 55 + i, t=t, alfa=alfa)
    if boca == "sonrisa":
        linea(im, T(curva([(-12, 10), (0, 18), (13, 8)], 6)), 3.4 * s, seed=seed + 60, t=t, alfa=alfa)
    elif boca == "abierta":
        forma(im, T(elipse(0, 13, 8, 7)), rgb("6a1a1a"), t, seed + 61, tinta=2.6 * s, alfa=alfa)
    return punta


# ------------------------------------------------------------ nervio con señal
def nervio(im, pts, t, seed=12200, ancho=34, chispa=None, estela=0.25, alfa=1.0, col=None):
    """Cable de nervio por los puntos de control `pts`; chispa = u 0..1 (posición de la señal). Devuelve la curva."""
    c = curva(pts, 14)
    col = NERVIO if col is None else col
    forma(im, cinta(c, ancho, ancho * 0.85), col, t, seed, tinta=3.4, alfa=alfa, sombra=(NERVIO_OSC, 0, ancho * 0.35, 0.55),
          luz=(BLANCO, 0, -ancho * 0.25, 0.25))
    linea(im, c, 3, col=NERVIO_OSC, seed=seed + 1, t=t, alfa=0.5 * alfa)
    if chispa is not None and 0 <= chispa <= 1.05:
        L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))])
        for k in range(8):                                # estela que se apaga
            u = chispa - estela * k / 8
            if not 0 <= u <= 1:
                continue
            i = int(np.searchsorted(L, u * L[-1]))
            i = min(i, len(c) - 1)
            px, py = c[i]
            f = (1 - k / 8)
            brillo(im, px, py, ancho * (1.6 - 0.1 * k), rgb("fff2a0"), 0.9 * f * alfa)
            if k == 0:
                forma(im, elipse(px, py, ancho * 0.42, ancho * 0.42), rgb("fffbe0"), t, seed + 5, tinta=0, alfa=alfa)
                for j in range(5):                       # chispitas
                    a = t * 9 + j * 1.3
                    r = ancho * (0.7 + 0.5 * ((t * 7 + j * 0.37) % 1))
                    linea(im, [(px + 0.4 * r * math.cos(a), py + 0.4 * r * math.sin(a)),
                               (px + r * math.cos(a), py + r * math.sin(a))], 3, col=rgb("ffd65a"), seed=seed + 10 + j,
                          t=t, alfa=alfa)
    return c


# ------------------------------------------------------------ cerebro
def cerebro(im, x, y, s, t, alarma=0.0, cara="normal", seed=12300, boca="sonrisa", alfa=1.0):
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s)
    cuerpo = mancha_pts(0, 0, 120, seed, irreg=0.06, ry=95)
    forma(im, T(cuerpo), ROSA_C, t, seed, tinta=5 * s, alfa=alfa, sombra=(ROSA_OSC, 0, 22, 0.55), luz=(BLANCO, -20, -26, 0.22))
    rg = np.random.default_rng(seed)
    for k in range(9):                                     # pliegues
        a = rg.uniform(0, 2 * math.pi)
        r = rg.uniform(20, 85)
        cx, cy = r * math.cos(a), r * math.sin(a) * 0.75
        linea(im, T(curva([(cx - 22, cy), (cx - 6, cy - 14), (cx + 8, cy + 6), (cx + 24, cy - 6)], 6)), 3.6 * s,
              col=ROSA_OSC, seed=seed + 1 + k, t=t, alfa=0.8 * alfa)
    linea(im, T([(0, -92), (0, 30)]), 3.4 * s, col=ROSA_OSC, seed=seed + 20, t=t, alfa=0.7 * alfa)   # mitades
    _ojos(im, cara, T([(-30, 20), (30, 20)]), 0, s * 1.2, t, seed + 30)
    if boca == "sonrisa":
        linea(im, T(curva([(-16, 52), (0, 60), (16, 52)], 6)), 4 * s, seed=seed + 40, t=t, alfa=alfa)
    elif boca == "grito":
        forma(im, T(elipse(0, 60, 18, 15 + 3 * math.sin(t * 20))), rgb("6a1a1a"), t, seed + 41, tinta=3 * s, alfa=alfa)
    if alarma > 0.01:                                     # sirena encima
        sx, sy = T([(0, -112)])[0]
        forma(im, rrect(sx, sy + 6, 70 * s, 22 * s, 6 * s), rgb("5a5a66"), t, seed + 50, tinta=3 * s, alfa=alfa)
        forma(im, elipse(sx, sy - 18 * s, 30 * s, 28 * s), ROJO_A, t, seed + 51, tinta=3 * s, alfa=alfa)
        giro = t * 9
        for d in (0, math.pi):
            a = giro + d
            if math.cos(a) > -0.2:
                L = 260 * s
                p = [(sx, sy - 18 * s), (sx + L * math.cos(a - 0.18), sy - 18 * s + 0.5 * L * math.sin(a - 0.18)),
                     (sx + L * math.cos(a + 0.18), sy - 18 * s + 0.5 * L * math.sin(a + 0.18))]
                lavado(im, np.array(p, np.float32), rgb("ff6a50"), 0.35 * alarma * max(0.0, math.cos(a) + 0.2) * alfa,
                       seed + 52, humedo=3)
        brillo(im, sx, sy - 18 * s, 90 * s, rgb("ff5a4a"), (0.6 + 0.4 * math.sin(t * 18)) * alarma * alfa)


# ------------------------------------------------------------ vaso
def vaso(im, x, y, s, t, nivel=0.75, liquido=None, seed=12400, burbujas=False, alfa=1.0, rot=0.0):
    """(x, y) = centro de la base. liquido = color (None = vacío)."""
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, rot)
    w0, w1, h = 60, 74, 190
    if liquido is not None and nivel > 0.02:
        hl = h * nivel
        ola = 4 * math.sin(t * 3)
        top = -hl
        wt = lerp(w0, w1, nivel)
        pts = [(-w0 + 6, -6), (w0 - 6, -6), (wt - 6, top + ola), (-(wt - 6), top - ola)]
        forma(im, T(pts), liquido, t, seed, tinta=0, alfa=0.92 * alfa, luz=(BLANCO, -12, 0, 0.18))
        if burbujas:
            for k in range(7):
                u = (t * 0.7 + k * 0.143) % 1
                bx = -40 + 80 * ((k * 0.61) % 1)
                forma(im, T(elipse(bx, -8 - u * (hl - 12), 5, 5)), BLANCO, t, seed + 10 + k, tinta=1.2 * s, alfa=0.8 * alfa)
    cuerpo = [(-w0, 0), (w0, 0), (w1, -h), (-w1, -h)]
    lavado(im, T(cuerpo), AZUL_A, 0.18 * alfa, seed + 1, humedo=4)
    linea(im, T(cuerpo + [cuerpo[0]]), 4.2 * s, seed=seed + 2, t=t, alfa=alfa)
    linea(im, T([(-w1 + 16, -h + 20), (-w0 + 14, -30)]), 6 * s, col=BLANCO, seed=seed + 3, t=t, alfa=0.6 * alfa)


def gotitas_aceite(im, cx, cy, r, t, n=10, seed=12500, esparce=0.0, alfa=1.0):
    """Gotas amarillas brillantes (capsaicina): con esparce 0..1 se reparten por un área más grande, sin desaparecer."""
    rg = np.random.default_rng(seed)
    for k in range(n):
        a = rg.uniform(0, 2 * math.pi)
        d = rg.uniform(0.1, 1.0) * r * (1 + 3.2 * esparce)
        x = cx + d * math.cos(a + 0.6 * esparce * math.sin(t + k)) * 1.6
        y = cy + d * math.sin(a) * 0.6
        rr = rg.uniform(10, 20)
        forma(im, elipse(x, y, rr, rr * 0.8), rgb("f6c93a"), t, seed + k, tinta=2.2, alfa=alfa, luz=(BLANCO, -4, -4, 0.5))


# ------------------------------------------------------------ animales
def pajaro(im, x, y, s, t, seed=12600, col=None, aleteo=0.0, pico=0.0, sx=1.0, cara="normal", rot=0.0):
    col = rgb("e8783a") if col is None else col

    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, rot, sx)
    forma(im, T(elipse(0, 0, 52, 44)), col, t, seed, tinta=4 * s, sombra=(col * 0.7, 0, 12, 0.5), luz=(BLANCO, -10, -10, 0.2))
    forma(im, T(elipse(10, 12, 30, 22)), rgb("fbe3b8"), t, seed + 1, tinta=0)
    forma(im, T([(-48, -4), (-86, -20), (-80, 8)]), col * 0.8, t, seed + 2, tinta=3 * s)              # cola
    a = math.sin(t * 22) * aleteo
    ala = [(-6, -6), (-30 - 10 * a, -40 - 30 * a), (-42, 0)]
    forma(im, T(curva(ala, 5, True)), col * 0.82, t, seed + 3, tinta=3 * s)
    # pico (abre)
    ab = 10 * pico
    forma(im, T([(44, -10), (74, -4 - ab * 0.3), (46, 2)]), rgb("f2c23a"), t, seed + 4, tinta=2.6 * s)
    forma(im, T([(46, 2), (70, 6 + ab), (44, 10)]), rgb("e0a82a"), t, seed + 5, tinta=2.6 * s)
    _ojos(im, cara, T([(26, -14)]), 0, s * 0.8, t, seed + 6)
    for d in (-8, 10):                                                                               # patitas
        linea(im, T([(d, 40), (d, 58), (d + 8, 62)]), 3 * s, col=rgb("e0a82a"), seed=seed + 8 + d, t=t)


def raton(im, x, y, s, t, seed=12700, cara="normal", sx=1.0, carrera=0.0):
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, 0.0, sx)
    gris = rgb("a9a3a6")
    bote = abs(math.sin(t * 18)) * 8 * carrera
    linea(im, T(curva([(-50, 10 - bote), (-90, -10), (-120, 14)], 6)), 4 * s, col=rgb("d88a96"), seed=seed, t=t)   # cola
    forma(im, T(elipse(0, -bote, 56, 34)), gris, t, seed + 1, tinta=4 * s, sombra=(gris * 0.7, 0, 10, 0.5))
    for d in (-1, 1):
        forma(im, T(elipse(34 + 6 * d, -34 - bote, 16, 16)), gris, t, seed + 2 + d, tinta=3 * s)
        forma(im, T(elipse(34 + 6 * d, -34 - bote, 9, 9)), rgb("f2a1b0"), t, seed + 4 + d, tinta=0)
    forma(im, T(elipse(54, -4 - bote, 8, 7)), rgb("e87a8a"), t, seed + 6, tinta=2 * s)
    _ojos(im, cara, T([(36, -14 - bote)]), 0, s * 0.7, t, seed + 7)


def reloj(im, x, y, r, t, ang_min, seed=12800, alfa=1.0):
    forma(im, elipse(x, y, r, r), BLANCO, t, seed, tinta=5, alfa=alfa, sombra=(rgb("d8d0c0"), 0, r * 0.15, 0.5))
    for k in range(12):
        a = k * math.pi / 6
        linea(im, [(x + 0.8 * r * math.cos(a), y + 0.8 * r * math.sin(a)), (x + 0.9 * r * math.cos(a), y + 0.9 * r * math.sin(a))],
              3, seed=seed + 1 + k, t=t, alfa=alfa)
    linea(im, [(x, y), (x + 0.75 * r * math.sin(ang_min), y - 0.75 * r * math.cos(ang_min))], 5, col=ROJO_A, seed=seed + 20, t=t,
          alfa=alfa)
    linea(im, [(x, y), (x + 0.5 * r * math.sin(ang_min / 12), y - 0.5 * r * math.cos(ang_min / 12))], 7, seed=seed + 21, t=t,
          alfa=alfa)


# ------------------------------------------------------------ goma azul (la de borratintas, con cara)
def goma_cara(im, x, y, s, t, seed=14200, rot=0.0, cara="feliz"):
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, rot - 0.08 + 0.06 * math.sin(t * 2.5))
    forma(im, T(rrect(0, 0, 200, 110, 22)), rgb("f2a0b0"), t, seed, tinta=4 * s, sombra=(rgb("c87080"), 0, 14, 0.5),
          luz=(BLANCO, -14, -20, 0.35))
    forma(im, T(rrect(50, 0, 100, 110, 4)), rgb("4f7ad0"), t, seed + 1, tinta=0, alfa=0.85)
    for d in (-1, 1):
        forma(im, T(elipse(-50 + d * 26, -10, 9, 11)), TINTA, t, seed + 2 + d, tinta=0)
        forma(im, T(elipse(-50 + d * 40, 16, 12, 7)), rgb("e86a80"), t, seed + 5 + d, tinta=0, alfa=0.6)
    if cara == "feliz":
        linea(im, T(curva([(-64, 18), (-50, 30), (-36, 18)], 4)), 4 * s, seed=seed + 8, t=t)
    else:
        linea(im, T(curva([(-64, 28), (-50, 18), (-36, 28)], 4)), 4 * s, seed=seed + 8, t=t)
