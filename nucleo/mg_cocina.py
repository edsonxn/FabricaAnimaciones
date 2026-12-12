# -*- coding: utf-8 -*-
"""MG «COCINA» — el estilo PLANO de la goma azul (mg_estuche) llevado a la cocina (Kuriox, cocina_oculta, 11-dic-2026).
Misma tinta, papel, letreros rojos, fondos «sol», «macro» y «plano» (planos azul marino para los cortes por dentro) y la mano
rehecha el 11-dic. Objetos de cocina dibujados por código con siluetas curvas y sombreado plano, y una escena por objeto.
    import mg_cocina as K
    dict(tipo="pantalla", fn=K.fx(K.esc_microondas), de=…, a=…, marcas=[…])      # en efectos.py
Cada escena: esc(L, t, m) con m = marcas de la voz (s desde el inicio de la pantalla); devuelve dict(zoom, cx, cy, fondo).
Animaciones NUEVAS (R48): corte del microondas con las ondas por la guía y la grasa en la mica · filo del cuchillo al
microscopio que se dobla y la chaira lo endereza · perilla con termopar, corriente y válvula que se cierra sola · cajón con
humedad y etileno · triángulo de flechas → triángulo macizo (2013) · frasco con vacío y botón · desagüe del refri a la bandeja
del motor · tijeras que se desarman · olla con el tapón de sobrepresión disparado.
"""
import math

import numpy as np

from mg_docu import punto_en

from mg_estuche import (Xf, txt, ancho, tachar, letrero, rotulo, ficha, sello, flecha, titulo_grande, pop, mano, arco_pts, fx,
                        _suave, _encoge, _osc, seg, eo, eio, back, lerp, cl,
                        TINTA, PAPEL, AMARILLO, AMARILLO_CL, MARINO, MARINO_CL, AZUL, AZUL_CL, ROJO, ROSA, PIEL, MADERA,
                        GRIS, GRIS_CL, BLANCO, NEGRO, VERDE, CAFE)

INOX = (214, 218, 226)
INOX_OSC = (168, 174, 186)
CARBON = (54, 58, 68)
MICA = (228, 206, 156)
MICA_OSC = (196, 168, 112)
LLAMA = (255, 150, 40)
LLAMA_CL = (255, 214, 90)
GAS = (110, 190, 255)
SALSA = (200, 70, 40)
GRASA = (196, 128, 40)
LECHUGA = (110, 196, 80)
LECHUGA_OSC = (70, 150, 52)
PODRIDO = (150, 120, 60)
VIDRIO = (200, 230, 240)
LINEA = (226, 236, 255)          # trazo blanco azulado de los planos


def _pt(L, pts, col, w, a=255):
    L.linea(pts, col, w, a)


def _onda(p0, p1, fase, amp=14, lam=46, n=40):
    """Onda senoidal a lo largo del segmento p0→p1 (la «energía» de los planos)."""
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1 - x0, y1 - y0
    d = math.hypot(dx, dy) or 1
    nx, ny = -dy / d, dx / d
    out = []
    for i in range(n + 1):
        u = i / n
        s = amp * math.sin((u * d - fase) / lam * 2 * math.pi)
        out.append((x0 + dx * u + nx * s, y0 + dy * u + ny * s))
    return out


def _chispa(L, cx, cy, t, k, r=60, col=(255, 246, 170)):
    """Chispa eléctrica: zigzags que cambian en cada cuadro + destello."""
    rng = np.random.default_rng(int(t * 30) * 7 + k)
    L.circulo(cx, cy, r * (.6 + .4 * rng.random()), fill=AMARILLO_CL, a=150)
    for _ in range(4):
        a0 = rng.uniform(0, 2 * math.pi)
        pts, x, y = [(cx, cy)], cx, cy
        for j in range(4):
            a1 = a0 + rng.uniform(-.7, .7)
            x += math.cos(a1) * r * .35
            y += math.sin(a1) * r * .35
            pts.append((x, y))
        L.linea(pts, col, 5, 255)
        L.linea(pts, BLANCO, 2, 255)


# ------------------------------------------------------------------ objetos
def microondas(L, cx, cy, s=1.0, puerta=1.0, mica=1.0, marca=0.0, a=255):
    """Microondas de frente. puerta 0 = cerrada, 1 = abierta a la izquierda. mica 1 = en su sitio, 0 = arrancada (hueco).
    marca > 0 = anillo que late alrededor de la mica. Devuelve (X, centro de la mica en px)."""
    X = Xf(L, cx, cy, s, 0, a)
    X.rr(10, 14, 780, 460, 30, fill=NEGRO, borde=None, a=70)
    X.rr(0, 0, 780, 460, 30, fill=(236, 236, 240), borde=TINTA, bw=5)
    X.rr(0, -214, 740, 14, 7, fill=(250, 250, 252), borde=None)
    # cavidad en perspectiva
    X.poly([(-350, -180), (150, -180), (100, -140), (-300, -140)], fill=(206, 210, 220), borde=None)
    X.poly([(-350, 180), (150, 180), (100, 140), (-300, 140)], fill=(178, 182, 194), borde=None)
    X.poly([(-350, -180), (-300, -140), (-300, 140), (-350, 180)], fill=(190, 194, 206), borde=None)
    X.poly([(150, -180), (100, -140), (100, 140), (150, 180)], fill=(198, 202, 214), borde=None)
    X.poly([(-300, -140), (100, -140), (100, 140), (-300, 140)], fill=(216, 220, 230), borde=None)
    X.poly([(-350, -180), (150, -180), (150, 180), (-350, 180)], fill=None, borde=TINTA, w=4)
    X.line([(-350, -180), (-300, -140)], INOX_OSC, 2)
    X.line([(150, -180), (100, -140)], INOX_OSC, 2)
    X.line([(150, 180), (100, 140)], INOX_OSC, 2)
    X.line([(-350, 180), (-300, 140)], INOX_OSC, 2)
    # plato giratorio
    X.poly([(-100 + 175 * math.cos(q), 158 + 16 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 40)], fill=(244, 246, 250),
           borde=INOX_OSC, w=2)
    # mica en la pared derecha (u: frente→fondo, v: arriba→abajo)

    def pared(u, v):
        return (150 - 50 * u, v * (180 - 40 * u))
    quad = [pared(.18, -.42), pared(.78, -.42), pared(.78, .12), pared(.18, .12)]
    if mica > .01:
        X.poly(quad, fill=MICA, borde=TINTA, w=3, a=a * mica)
        X.line([pared(.3, -.32), pared(.62, -.30)], (246, 230, 190), 3, a * mica)
        X.line([pared(.3, -.18), pared(.5, -.17)], MICA_OSC, 2, a * mica)
    if mica < .99:
        X.poly([pared(.26, -.34), pared(.7, -.34), pared(.7, .04), pared(.26, .04)], fill=(36, 38, 46), borde=TINTA, w=3,
               a=a * (1 - mica))
    mc = X.p(*pared(.48, -.15))
    if marca > 0:
        L.circulo(mc[0], mc[1], (54 + 10 * math.sin(marca * 8)) * s, fill=None, borde=ROJO, w=7, a=a)
    # tablero
    X.rr(270, 0, 170, 400, 16, fill=CARBON, borde=TINTA, bw=4)
    X.rr(270, -140, 130, 56, 8, fill=(30, 46, 40), borde=None)
    X.txt(270, -138, "0:30", 40, (120, 255, 160), "black", "mm")
    X.circ(270, -30, 44, fill=INOX, borde=TINTA, w=3)
    X.line([(270, -30), (270 + 30 * math.cos(-1.1), -30 + 30 * math.sin(-1.1))], TINTA, 5)
    for i in range(3):
        for j in range(2):
            X.rr(240 + j * 60, 60 + i * 44, 46, 30, 8, fill=(84, 90, 104), borde=None)
    X.rr(270, 180, 110, 22, 10, fill=(84, 90, 104), borde=None)
    # puerta
    fx_ = lerp(170, -580, puerta)
    dy = 34 * puerta
    pts = [(-380, -222), (fx_, -222 - dy), (fx_, 222 + dy), (-380, 222)]
    X.poly(pts, fill=(226, 228, 234), borde=TINTA, w=5)
    k = .16

    def mezcla(p, q, r):
        return (p[0] + (q[0] - p[0]) * r, p[1] + (q[1] - p[1]) * r)
    a0, a1, a2, a3 = (mezcla(pts[0], pts[1], k), mezcla(pts[0], pts[1], 1 - k * 1.6), mezcla(pts[3], pts[2], 1 - k * 1.6),
                      mezcla(pts[3], pts[2], k))
    a0, a1 = mezcla(a0, a3, .12), mezcla(a1, a2, .12)
    a3, a2 = mezcla(a3, a0, .12 / .88), mezcla(a2, a1, .12 / .88)
    X.poly([a0, a1, a2, a3], fill=(52, 58, 72), borde=TINTA, w=3)
    for i in range(1, 9):
        for j in range(1, 6):
            u, v = i / 9, j / 6
            p = mezcla(mezcla(a0, a1, u), mezcla(a3, a2, u), v)
            X.circ(p[0], p[1], 3.2, fill=(96, 104, 122), borde=None)
    return X, mc


def cuchillo(X, x=0, y=0, largo=420, ang_hoja=0):
    X.poly(_suave([(x - largo * .5, y - 26), (x + largo * .25, y - 30), (x + largo * .5, y + 6), (x + largo * .2, y + 26),
                   (x - largo * .5, y + 22)], 3), fill=INOX, borde=TINTA, w=4)
    X.line([(x - largo * .45, y - 10), (x + largo * .3, y - 14)], BLANCO, 3)
    X.rr(x - largo * .5 - 90, y, 180, 50, 22, fill=(40, 34, 40), borde=TINTA, bw=4)
    for k in (-50, 0, 50):
        X.circ(x - largo * .5 - 90 + k, y, 7, fill=INOX, borde=None)


def chaira(X, x=0, y=0, largo=460):
    X.rr(x, y, largo, 34, 17, fill=INOX_OSC, borde=TINTA, bw=4)
    for i in range(int(largo // 26)):
        xx = x - largo / 2 + 18 + i * 26
        X.line([(xx, y - 14), (xx + 8, y + 14)], (140, 146, 160), 2)
    X.rr(x - largo / 2 - 80, y, 170, 54, 24, fill=(40, 34, 40), borde=TINTA, bw=4)
    X.rr(x - largo / 2 + 6, y, 22, 74, 8, fill=INOX, borde=TINTA, bw=3)


def licuadora(X, tapon=0.0, gira=0.0, liquido=(240, 200, 120)):
    """Vaso de licuadora. tapon = cuánto se ha levantado el tapón central (0 = puesto, 1 = fuera, arriba)."""
    X.poly(_suave([(-150, 230), (150, 230), (120, 330), (-120, 330)], 2), fill=CARBON, borde=TINTA, w=4)       # base
    X.circ(0, 290, 22, fill=INOX, borde=TINTA, w=3)
    X.poly([(-170, -220), (170, -220), (120, 220), (-120, 220)], fill=VIDRIO, borde=TINTA, w=4, a=X.a * .78)
    X.poly([(-150, -40), (150, -40), (124, 214), (-124, 214)], fill=liquido, borde=None, a=X.a * .9)
    for k in range(3):                                                                                       # cuchillas
        q = gira * 20 + k * 2.1
        X.line([(0, 180), (60 * math.cos(q), 180 + 14 * math.sin(q))], INOX_OSC, 6)
    X.line([(-140, -200), (-100, 190)], BLANCO, 5, X.a * .7)
    X.rr(0, -238, 380, 40, 14, fill=CARBON, borde=TINTA, bw=4)                                              # tapa
    if tapon >= 0:
        ty = -268 - 140 * tapon
        X.rr(0, ty, 96, 48, 12, fill=(70, 76, 92), borde=TINTA, bw=4)
        X.rr(0, ty - 30, 70, 18, 8, fill=(70, 76, 92), borde=TINTA, bw=3)
    if abs(tapon) > .02:
        X.rr(0, -262, 80, 20, 6, fill=(20, 22, 28), borde=None)                                             # hueco


def frasco(X, boton=0.0, llenado=(214, 60, 90), burbujas=0.0, t=0.0):
    """Frasco de mermelada con tapa; boton 0 = hundido (vacío), 1 = levantado (sello roto)."""
    X.poly(_suave([(-140, -150), (140, -150), (160, -100), (160, 210), (130, 240), (-130, 240), (-160, 210), (-160, -100)], 3),
           fill=VIDRIO, borde=TINTA, w=4, a=X.a * .8)
    X.poly(_suave([(-148, -40), (148, -40), (148, 205), (120, 230), (-120, 230), (-148, 205)], 3), fill=llenado, borde=None)
    if burbujas > 0:
        rng = np.random.default_rng(5)
        for i in range(int(18 * burbujas)):
            bx, by = rng.uniform(-120, 120), 200 - ((t * 60 + rng.uniform(0, 240)) % 240)
            X.circ(bx, by, rng.uniform(5, 11), fill=(255, 200, 210), borde=(120, 30, 50), w=2)
    X.line([(-120, -120), (-126, 190)], BLANCO, 6, X.a * .6)
    X.rr(0, 30, 220, 110, 12, fill=PAPEL, borde=TINTA, bw=3)
    X.txt(0, 30, "MERMELADA", 30, ROJO, "titulo", "mm")
    X.rr(0, -186, 320, 70, 18, fill=(214, 48, 64), borde=TINTA, bw=4)
    for i in range(9):
        X.line([(-140 + i * 35, -214), (-140 + i * 35, -160)], (170, 30, 44), 3)
    by = -222 - 16 * boton
    X.poly(_suave([(-70, -220), (-36, by), (36, by), (70, -220)], 3), fill=(236, 70, 86), borde=TINTA, w=3)


def perilla(X, giro=0.0, aprieta=0.0):
    X.circ(6, 10, 96, fill=NEGRO, borde=None, a=X.a * .3)
    X.circ(0, 0, 96 * (1 - .05 * aprieta), fill=INOX, borde=TINTA, w=5)
    X.circ(0, 0, 70 * (1 - .05 * aprieta), fill=(232, 236, 242), borde=INOX_OSC, w=3)
    q = math.radians(-90 + giro)
    X.poly([(math.cos(q + d) * r, math.sin(q + d) * r) for d, r in ((-.28, 18), (-.08, 84), (.08, 84), (.28, 18))],
           fill=CARBON, borde=TINTA, w=3)
    for k in range(5):
        a0 = math.radians(-90 + k * 40)
        X.line([(math.cos(a0) * 112, math.sin(a0) * 112), (math.cos(a0) * 128, math.sin(a0) * 128)], TINTA, 5)


def llama(L, cx, cy, h, t, a=255, k=0):
    """Llama de gas animada (corona de lenguas azul-naranja)."""
    if h <= 2:
        return
    for i in range(7):
        x = cx + (i - 3) * h * .22
        hh = h * (.75 + .25 * math.sin(t * 11 + i * 1.7 + k))
        L.poli([(x - h * .12, cy), (x + h * .04 * math.sin(t * 9 + i), cy - hh), (x + h * .12, cy)], LLAMA, a)
        L.poli([(x - h * .06, cy), (x, cy - hh * .55), (x + h * .06, cy)], LLAMA_CL, a)
        L.poli([(x - h * .08, cy), (x, cy - hh * .25), (x + h * .08, cy)], (90, 150, 255), a)


# ------------------------------------------------------------------ escenas
def esc_intro(L, t, m):
    """INTRO / GANCHO 1: el microondas abierto, la mano señala el «cartón» (¿CARTÓN?) → lo agarra para arrancarlo (m[0]) →
    sello EL ERROR MÁS CARO (m[1]) → «10 COSAS DE TU COCINA» (m[2]) → tapón, chaira y frasco (m[3]) → perilla con llama (m[4])."""
    if t < m[2] - .2:
        u = eo(cl(seg(t, 0, .7)))
        X, mc = microondas(L, 860, 560 + (1 - u) * 60, 1.25, puerta=1.0, mica=1.0, marca=t if t < m[0] else 0)
        if t < m[0]:
            ux = eo(cl(seg(t, .5, 1.2)))
            mano(L, lerp(1500, mc[0] + 4, ux), lerp(900, mc[1] + 6, ux), 1.2, 0, cierra=1.0)
            if t > 1.1:
                letrero(L, 1300, 260, "¿CARTÓN?", t, 1.1, tam=70, fondo=AMARILLO)
        else:
            tira = 26 * eo(cl(seg(t, m[0], m[0] + 1.2)))
            mano(L, mc[0] + 20 + tira, mc[1] + 14 + tira * .3, 1.2, 0)
            letrero(L, 1300, 260, "LO ARRANCAN…", t, m[0], tam=60, fondo=AMARILLO)
        if t > m[1]:
            sello(L, 960, 900, "EL ERROR MÁS CARO", t, m[1], tam=70, ang=-6)
        return dict(fondo="sol", zoom=1.0 + .06 * eo(cl(seg(t, m[1], m[1] + 1.5))))
    titulo_grande(L, 960, 190, "10 COSAS DE TU COCINA", t, m[2] - .1, tam=96, col=AMARILLO)
    if t > m[2] + .4:
        txt(L, 960, 290, "Y PARA QUÉ SIRVEN DE VERDAD", 44, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[2] + .4, m[2] + .8)),
            borde=TINTA, bw=6)
    items = [(m[3], 420, "UN TAPÓN QUE MIDE"), (m[3] + 1.6, 960, "UN PALO QUE NO AFILA"), (m[3] + 3.4, 1500, "UN BOTÓN QUE AVISA")]
    for t0, x, lab in items:
        if t > t0:
            u = pop(t, t0, .5)
            X = Xf(L, x, 600, .62 * u, 0)
            if "TAPÓN" in lab:
                licuadora(X, tapon=.5 + .5 * math.sin((t - t0) * 3) ** 2, gira=t)
            elif "PALO" in lab:
                X2 = Xf(L, x, 600, .62 * u, -30)
                chaira(X2, 0, 0, 420)
            else:
                frasco(X, boton=cl(math.sin((t - t0) * 4)), t=t)
            txt(L, x, 860, lab, 40, BLANCO, "titulo", "mm", 255 * u, borde=TINTA, bw=6)
    if t > m[4]:
        u = eo(cl(seg(t, m[4], m[4] + .6)))
        L.rect(0, 0, 1920, 1080, 0, fill=(24, 20, 30), a=200 * u)
        X = Xf(L, 960, 640, 1.6 * u, 0)
        perilla(X, giro=40, aprieta=.5 + .5 * math.sin(t * 5))
        X.rr(0, -150, 260, 30, 12, fill=CARBON, borde=TINTA, bw=4)
        llama(L, 960, 380, 130 * u, t)
        txt(L, 960, 900, "VIGILA EL FUEGO POR TI", 64, AMARILLO, "titulo", "mm", 255 * u, borde=TINTA, bw=7)
    return dict(fondo="sol")


def esc_microondas(L, t, m):
    """ANIMACIÓN NUEVA 1 (GANCHO) · LA MICA: de frente, la placa resalta y se abre en láminas (m[0] «es mica»); corte en plano
    azul (m[1] «túnel / magnetrón»): ondas del magnetrón por la guía que atraviesan la mica; la salsa salpica y se PEGA en la
    mica (m[2]); la mica sale volando y la grasa entra al túnel → chispas (m[3]); «¡NO LA QUITES!» + sello (m[4])."""
    if t < m[1] - .25:
        X, mc = microondas(L, 820, 560, 1.3, puerta=1.0, mica=1.0, marca=t)
        if t > m[0]:
            for k in range(3):                                   # las láminas se separan
                u = eo(cl(seg(t, m[0] + .2 + k * .25, m[0] + .9 + k * .25)))
                Xl = Xf(L, lerp(mc[0], 1450, u), lerp(mc[1], 330 + k * 130, u), 1.0, -6 + k * 5)
                Xl.rr(0, 0, 240, 150, 10, fill=MICA, borde=TINTA, bw=3, a=255 * (1 - .25 * k))
                Xl.line([(-80, -30), (60, -36)], (246, 232, 196), 3)
            letrero(L, 1450, 860, "MICA", t, m[0] + .2, sub="un mineral en láminas finas", tam=78)
        z = 1.0 + .3 * eio(cl(seg(t, 0, 1.6))) * (1 - eio(cl(seg(t, m[0], m[0] + .8))))
        return dict(fondo="sol", zoom=z, cx=.62, cy=.5)
    # ---- corte en plano azul ----
    fase = (t - m[1]) * 260
    quita = eo(cl(seg(t, m[3], m[3] + .7)))
    L.rect(260, 220, 1100, 880, 0, fill=(20, 32, 70), a=200)                    # cavidad en corte
    _pt(L, [(260, 220), (1100, 220), (1100, 420)], LINEA, 6)
    _pt(L, [(1100, 600), (1100, 880), (260, 880), (260, 220)], LINEA, 6)
    L.rect(1100, 420, 1420, 600, 0, fill=(14, 22, 52), a=230)                   # guía de ondas
    _pt(L, [(1100, 420), (1420, 420), (1420, 640)], LINEA, 5)
    _pt(L, [(1100, 600), (1340, 600), (1340, 640)], LINEA, 5)
    L.rect(1300, 640, 1560, 860, 18, fill=(60, 66, 84), borde=LINEA, w=5)          # magnetrón
    for k in range(7):
        _pt(L, [(1316 + k * 36, 668), (1316 + k * 36, 830)], (150, 160, 190), 4)
    txt(L, 1430, 900, "MAGNETRÓN", 34, LINEA, "black", "mm")
    txt(L, 1260, 380, "TÚNEL (GUÍA DE ONDAS)", 30, LINEA, "black", "mm")
    # comida
    L.poli([(440 + 170 * math.cos(q), 840 + 22 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 40)], (236, 240, 248), 255)
    L.poli(_suave([(470, 840), (490, 780), (590, 770), (610, 840)], 3), SALSA, 255)
    # ondas: magnetrón → arriba → izquierda → cavidad
    for k in range(3):
        y = 450 + k * 55
        _pt(L, _onda((1380, 640), (1380, y), fase + k * 30, 10, 40, 20), AMARILLO, 5)
        _pt(L, _onda((1380, y), (1104, y), fase + k * 30, 10, 40, 30), AMARILLO, 5)
        for r in range(3):
            rr = ((fase * .9 + r * 120 + k * 40) % 360)
            if rr > 8:
                L.arco(1100, 510, rr, 150, 210, AMARILLO, 4, 255 * (1 - rr / 360))
    # mica
    if quita < 1:
        mx = 1100 + quita * 380
        my = 510 - quita * 420
        Xm = Xf(L, mx, my, 1, quita * 160)
        Xm.rr(0, 0, 26, 200, 6, fill=MICA, borde=TINTA, bw=3)
        if t < m[3]:
            txt(L, 1180, 650, "MICA", 40, MICA, "titulo", "lm", 255 * cl(seg(t, m[1], m[1] + .5)), borde=TINTA, bw=5)
    # salpicaduras
    if t > m[2]:
        rng = np.random.default_rng(9)
        n = 9
        for i in range(n):
            t0 = m[2] + i * .35
            if t < t0:
                continue
            ty_ = rng.uniform(440, 580)
            u = cl((t - t0) / .9)
            if quita > .5 and t0 > m[3] - .5:                     # sin mica: entra al túnel
                fin = (1250 + rng.uniform(-40, 60), ty_)
            else:
                fin = (1090, ty_)
            x = lerp(560, fin[0], u)
            y = lerp(780, fin[1], u) - 260 * math.sin(math.pi * u)
            if u < 1:
                L.circulo(x, y, 9, fill=GRASA, borde=TINTA, w=2)
            elif fin[0] < 1100:
                if quita < .3:
                    L.circulo(1090, ty_, 13, fill=GRASA, borde=TINTA, w=2)
            else:
                L.circulo(fin[0], ty_, 13, fill=GRASA, borde=TINTA, w=2)
        if t < m[3]:
            txt(L, 760, 300, "LA GRASA SE QUEDA EN LA MICA", 46, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[2] + .6, m[2] + 1)),
                borde=TINTA, bw=6)
    if t > m[3] + .6:
        for k in range(3):
            if math.sin(t * 13 + k * 2.3) > -.2:
                _chispa(L, 1180 + k * 70, 470 + 50 * k, t, k, 70)
        letrero(L, 680, 330, "¡CHISPAS!", t, m[3] + .6, tam=74, fondo=AMARILLO, salida=m[4] - .1)
    if t > m[4]:
        letrero(L, 680, 330, "¡NO LA QUITES!", t, m[4], tam=80)
        sello(L, 700, 640, "ROTA O QUEMADA: SE CAMBIA", t, m[4] + 1.2, tam=48, ang=-7)
    return dict(fondo="plano")


def _filo(L, cx, cy, b, gastado=0.0):
    """Filo del cuchillo al microscopio: cuña que baja hasta y=170 + LABIO de la punta que se dobla a la derecha (b 0→1);
    gastado 1 = el labio desaparece y queda una punta roma redondeada."""
    X = Xf(L, cx, cy, 1.0, 0)
    X.poly([(-150, -330), (150, -330), (19, 172), (-19, 172)], fill=INOX, borde=TINTA, w=5)
    X.line([(-60, -320), (-10, 160)], BLANCO, 4)
    for k in range(6):                                            # rayas del afilado
        X.line([(-120 + k * 40, -300 + k * 6), (-80 + k * 40, -250 + k * 6)], INOX_OSC, 2)
    if gastado < .5:
        Xl = Xf(L, cx, cy + 168, 1.0, -78 * b)
        Xl.poly([(-19, 0), (19, 0), (6, 92), (0, 98), (-6, 92)], fill=INOX, borde=TINTA, w=5)
        Xl.rr(0, -2, 34, 10, 0, fill=INOX, borde=None)
    else:
        X.poly(_suave([(-19, 160), (19, 160), (22, 186), (0, 200), (-22, 186)], 3), fill=INOX, borde=TINTA, w=5)
        X.rr(0, 160, 34, 12, 0, fill=INOX, borde=None)


def esc_chaira(L, t, m):
    """ANIMACIÓN NUEVA 2 · LA CHAIRA NO AFILA: la mano pasa el cuchillo por la chaira (sol) → «¡NO AFILA!» (m[0]) → al
    microscopio (macro, m[1]) el filo se dobla con el uso → la chaira baja y lo endereza (m[2]) → filo gastado: la chaira pasa y
    no cambia nada, ✗, y entra la piedra (m[3])."""
    if t < m[1] - .25:
        q = math.sin(t * 7)
        Xc = Xf(L, 860, 500, 1.15, -28)
        chaira(Xc, 0, 0, 520)
        Xk = Xf(L, 980 + 60 * q, 560 - 40 * q, 1.15, 18 - 6 * q)
        cuchillo(Xk, 0, 0, 440)
        mano(L, 980 + 60 * q - 300, 560 - 40 * q + 90, 1.25, 0)
        if t > m[0]:
            letrero(L, 1450, 300, "¡NO AFILA!", t, m[0], tam=86)
        return dict(fondo="sol")
    # microscopio
    L.circulo(960, 540, 430, fill=(250, 248, 240), borde=TINTA, w=14)
    b = eo(cl(seg(t, m[1] + .3, m[1] + 2.0)))
    if t > m[2]:
        b *= 1 - eo(cl(seg(t, m[2] + .3, m[2] + 1.4)))
    gast = eo(cl(seg(t, m[3], m[3] + .8)))
    if gast > 0:
        b = 0
    _filo(L, 960, 480, b, gast)
    if t < m[2] and b > .3:
        txt(L, 1230, 700, "DOBLADO", 54, ROJO, "titulo", "mm", 255 * cl(seg(t, m[1] + 1.4, m[1] + 1.8)), borde=TINTA, bw=5)
    if m[2] < t < m[3]:
        ub = cl(seg(t, m[2], m[2] + 1.5))
        L.circulo(960 + 110 - 60 * eio(cl(seg(t, m[2] + .7, m[2] + 1.4))), lerp(200, 780, ub), 46, fill=INOX_OSC, borde=TINTA, w=5)
        if t > m[2] + 1.3:
            letrero(L, 1300, 820, "LA ENDEREZA", t, m[2] + 1.3, tam=60, fondo=VERDE)
    if t > m[3]:
        ub = cl(seg(t, m[3] + .6, m[3] + 1.8))
        if t < m[3] + 2:
            L.circulo(960 + 70, lerp(200, 780, ub), 46, fill=INOX_OSC, borde=TINTA, w=5)
        txt(L, 1260, 330, "GASTADO", 50, ROJO, "titulo", "mm", 255 * cl(seg(t, m[3] + .3, m[3] + .7)), borde=TINTA, bw=5)
        if t > m[3] + 2.2:
            u = pop(t, m[3] + 2.2)
            Xp = Xf(L, 1530, 820, 1.1 * u, -8)
            Xp.rr(0, 0, 300, 90, 14, fill=(96, 120, 150), borde=TINTA, bw=4)
            Xp.rr(0, -26, 300, 38, 12, fill=(150, 170, 196), borde=None)
            letrero(L, 1530, 870, "PIEDRA O AFILADOR", t, m[3] + 2.5, tam=46)
    rotulo(L, 90, 890, "detalle macroscópico", "filo del cuchillo", t, m[1])
    return dict(fondo="macro")


def esc_perilla(L, t, m):
    """ANIMACIÓN NUEVA 3 · EL TERMOPAR: corte del quemador en plano azul: chispero blanco y varilla (m[0] «dos piezas»); la
    llama calienta la varilla, sale una corriente por el cable, el imán mantiene abierta la válvula y pasa el gas (m[1]);
    contador de segundos (m[2]); se derrama la leche y la llama se apaga, la varilla se enfría (m[3]); corriente cortada,
    la válvula se cierra y el gas deja de salir: sello SE CORTA SOLO (m[4])."""
    calor = eo(cl(seg(t, m[1], m[1] + 2.0)))
    apaga = eo(cl(seg(t, m[3] + .5, m[3] + 1.2)))
    frio = eo(cl(seg(t, m[3] + 1.0, m[4] + .2)))
    temp = calor * (1 - frio)
    abierta = (t > m[1] + .8) and not (t > m[4] + .3)
    # quemador
    L.rect(560, 560, 1020, 620, 14, fill=(70, 76, 96), borde=LINEA, w=5)
    L.rect(600, 520, 980, 560, 10, fill=(90, 98, 120), borde=LINEA, w=4)
    llama(L, 790, 520, 140 * (1 - apaga), t)
    # chispero
    L.rect(1036, 470, 1062, 600, 8, fill=BLANCO, borde=TINTA, w=3)
    # termopar (rojo al calentarse)
    col = tuple(int(lerp(c0, c1, temp)) for c0, c1 in zip(INOX_OSC, (255, 70, 40)))
    L.rect(500, 440, 526, 610, 8, fill=col, borde=TINTA, w=3)
    if t > m[0]:
        txt(L, 1100, 420, "CHISPA", 40, BLANCO, "titulo", "lm", 255 * cl(seg(t, m[0], m[0] + .4)), borde=TINTA, bw=5)
        txt(L, 470, 400, "TERMOPAR", 40, AMARILLO, "titulo", "rm", 255 * cl(seg(t, m[0] + .8, m[0] + 1.2)), borde=TINTA, bw=5)
    # cable termopar → válvula
    cable = [(513, 610), (513, 760), (1300, 760), (1300, 700)]
    _pt(L, cable, LINEA, 5)
    if temp > .2 and t < m[4]:
        for k in range(10):
            u = ((t * .45 + k / 10) % 1)
            p = punto_en(cable, u)
            L.circulo(p[0], p[1], 8, fill=AMARILLO, borde=None, a=255 * temp)
    # válvula con imán
    L.rect(1200, 560, 1400, 700, 16, fill=(60, 66, 84), borde=LINEA, w=5)
    for k in range(6):
        _pt(L, [(1236 + k * 26, 590), (1236 + k * 26, 670)], (240, 170, 60) if (temp > .2 and t < m[4]) else (150, 160, 190), 6)
    txt(L, 1300, 520, "IMÁN + VÁLVULA", 30, LINEA, "black", "mm")
    # tubo de gas con partículas
    tubo = [(1700, 640), (1400, 640)]
    tubo2 = [(1200, 640), (790, 640), (790, 600)]
    _pt(L, tubo, LINEA, 22)
    _pt(L, tubo2, LINEA, 22)
    _pt(L, tubo, (20, 32, 70), 14)
    _pt(L, tubo2, (20, 32, 70), 14)
    for k in range(12):
        u = ((t * .5 + k / 12) % 1)
        x = lerp(1700, 1400, u)
        L.circulo(x, 640, 6, fill=GAS, borde=None)
    if abierta:
        for k in range(10):
            u = ((t * .5 + k / 10) % 1)
            p = punto_en(tubo2, u)
            L.circulo(p[0], p[1], 6, fill=GAS, borde=None)
    txt(L, 1560, 600, "GAS", 34, GAS, "titulo", "mm", 255, borde=TINTA, bw=4)
    # medidor de milivoltios
    L.circulo(1480, 300, 110, fill=PAPEL, borde=TINTA, w=6)
    q = math.radians(-150 + 120 * temp)
    L.linea([(1480, 300), (1480 + 86 * math.cos(q), 300 + 86 * math.sin(q))], ROJO, 6)
    txt(L, 1480, 360, f"{int(round(25 * temp))} mV", 34, TINTA, "black", "mm")
    if m[2] < t < m[3]:
        n = min(9, int((t - m[2]) * 1.6) + 1)
        letrero(L, 380, 220, f"{n} s…", t, m[2], tam=70, fondo=AMARILLO, ang=0)
    if t > m[3] and t < m[3] + 1.4:
        u = cl(seg(t, m[3], m[3] + .7))
        L.circulo(790, lerp(150, 500, u), 34, fill=BLANCO, borde=TINTA, w=4)
        txt(L, 980, 200, "LA LECHE SE DERRAMA", 46, BLANCO, "titulo", "lm", 255, borde=TINTA, bw=6)
    if t > m[4]:
        letrero(L, 790, 300, "VÁLVULA CERRADA", t, m[4] + .2, tam=60)
        sello(L, 1400, 820, "EL GAS SE CORTA SOLO", t, m[4] + 1.0, tam=60, ang=-4)
    return dict(fondo="plano", zoom=1.15, cx=.5, cy=.5)


# ------------------------------------------------------------------ más objetos
def lechuga(X, x, y, s=1.0, pudre=0.0):
    col = tuple(int(lerp(a, b, pudre)) for a, b in zip(LECHUGA, PODRIDO))
    osc = tuple(int(lerp(a, b, pudre)) for a, b in zip(LECHUGA_OSC, (110, 84, 40)))
    for k, (dx, dy, r) in enumerate([(-34, 10, 44), (34, 10, 44), (0, -18, 50), (-16, 26, 40), (20, 28, 40)]):
        X.circ(x + dx * s, y + dy * s, r * s, fill=osc if k % 2 else col, borde=TINTA, w=3)
    X.line([(x, y + 34 * s), (x, y - 30 * s)], (220, 250, 200), 3)


def manzana(X, x, y, s=1.0):
    X.poly(_suave([(x - 40 * s, y - 24 * s), (x, y - 34 * s), (x + 40 * s, y - 24 * s), (x + 44 * s, y + 18 * s),
                   (x, y + 42 * s), (x - 44 * s, y + 18 * s)], 4), fill=ROJO, borde=TINTA, w=3)
    X.line([(x, y - 30 * s), (x + 6 * s, y - 52 * s)], CAFE, 5)
    X.poly(_suave([(x + 8 * s, y - 46 * s), (x + 34 * s, y - 56 * s), (x + 22 * s, y - 38 * s)], 3), fill=VERDE, borde=TINTA, w=2)
    X.line([(x - 22 * s, y - 14 * s), (x - 28 * s, y + 4 * s)], (255, 150, 150), 4)


def etileno(L, x, y, s=1.0, a=255):
    """Molécula de etileno (C2H4): dos carbonos con doble enlace y cuatro hidrógenos."""
    for dx in (-14, 14):
        for dy in (-1, 1):
            L.linea([(x + dx * s, y), (x + dx * 1.9 * s, y + dy * 16 * s)], TINTA, 3, a)
            L.circulo(x + dx * 1.9 * s, y + dy * 16 * s, 7 * s, fill=BLANCO, borde=TINTA, w=2, a=a)
    L.linea([(x - 14 * s, y - 4 * s), (x + 14 * s, y - 4 * s)], TINTA, 3, a)
    L.linea([(x - 14 * s, y + 4 * s), (x + 14 * s, y + 4 * s)], TINTA, 3, a)
    for dx in (-14, 14):
        L.circulo(x + dx * s, y, 11 * s, fill=(70, 70, 80), borde=TINTA, w=2, a=a)


def gota(L, x, y, r=12, col=AZUL_CL, a=255):
    L.poli(_suave([(x, y - r * 1.8), (x + r, y), (x, y + r), (x - r, y)], 4), col, a)
    L.linea(_suave([(x, y - r * 1.8), (x + r, y), (x, y + r), (x - r, y)], 4) + [(x, y - r * 1.8)], TINTA, 2, a)


def tijeras(L, cx, cy, s=1.0, abre=0.0, separa=0.0, ang=0.0):
    """Tijeras de cocina: dos mitades (hoja + mango con dientes entre los mangos). abre = ángulo, separa = se desarman."""
    for lado in (-1, 1):
        q = ang + lado * (6 + 26 * abre)
        X = Xf(L, cx + lado * separa * 160 * s, cy - lado * separa * 40 * s, s, q)
        X.poly(_suave([(0, -14 * lado), (330, -4 * lado), (360, 0), (330, 10 * lado), (0, 18 * lado)], 2), fill=INOX,
               borde=TINTA, w=4)
        X.line([(40, -2 * lado), (300, 2 * lado)], BLANCO, 3)
        X.poly([(150, 14 * lado), (170, 22 * lado), (190, 14 * lado)], fill=INOX_OSC, borde=TINTA, w=2)       # muesca
        X.poly(_suave([(0, -14 * lado), (-60, -30 * lado), (-90, -22 * lado), (-90, 30 * lado), (0, 22 * lado)], 2), fill=INOX,
               borde=TINTA, w=4)
        for k in range(4):                                                                                  # dientes
            X.poly([(-80 + k * 18, 6 * lado), (-71 + k * 18, -6 * lado), (-62 + k * 18, 6 * lado)], fill=INOX_OSC, borde=TINTA, w=2)
        X.poly(_suave([(-90, -26 * lado), (-200, -70 * lado), (-290, -40 * lado), (-280, 40 * lado), (-170, 40 * lado),
                       (-96, 20 * lado)], 3), fill=ROJO if lado < 0 else (40, 40, 48), borde=TINTA, w=4)
        X.poly(_suave([(-140, -18 * lado), (-200, -40 * lado), (-246, -22 * lado), (-238, 16 * lado), (-166, 14 * lado)], 3),
               fill=_osc(ROJO if lado < 0 else (40, 40, 48), 30), borde=TINTA, w=3)                       # hueco del dedo
    L.circulo(cx, cy, 12 * s, fill=INOX_OSC, borde=TINTA, w=3)


def olla(L, cx, cy, s=1.0, espuma=0.0, tapon=1.0, t=0.0):
    """Olla exprés en corte (plano azul): cuerpo, tapa, válvula arriba y tapón de goma a la derecha de la tapa."""
    X = Xf(L, cx, cy, s, 0)
    X.poly([(-300, -120), (300, -120), (290, 220), (-290, 220)], fill=(40, 52, 92), borde=LINEA, w=6)
    nivel = lerp(60, -110, espuma)
    X.poly([(-286, nivel), (286, nivel), (282, 214), (-282, 214)], fill=(130, 80, 50), borde=None)
    rng = np.random.default_rng(3)
    for i in range(26):
        X.circ(rng.uniform(-260, 260), rng.uniform(90, 200), 13, fill=(110, 60, 36), borde=TINTA, w=2)
    if espuma > .05:
        for i in range(int(40 * espuma)):
            bx = rng.uniform(-270, 270)
            by = nivel - 10 + 14 * math.sin(t * 3 + i)
            X.circ(bx, by, rng.uniform(12, 22), fill=(246, 240, 226), borde=TINTA, w=2)
    X.poly(_suave([(-330, -120), (-300, -170), (300, -170), (330, -120)], 3), fill=INOX_OSC, borde=TINTA, w=5)   # tapa
    X.rr(0, -200, 50, 60, 10, fill=INOX, borde=TINTA, bw=4)                                                    # válvula
    X.rr(0, -238, 80, 24, 10, fill=CARBON, borde=TINTA, bw=3)
    X.rr(380, 40, 60, 28, 12, fill=CARBON, borde=TINTA, bw=3)                                                 # asa
    X.rr(-380, 40, 60, 28, 12, fill=CARBON, borde=TINTA, bw=3)
    if tapon > .5:
        X.rr(170, -168, 40, 30, 10, fill=(30, 30, 34), borde=TINTA, bw=3)
    return X


def esc_licuadora(L, t, m):
    """EL TAPÓN QUE MIDE: tapón resaltado (m[0]) → sale volando y se vuelve vasito medidor de ~60 ml (m[1]) → motor andando y
    el aceite entra por el hueco (m[2]) → sopa caliente: la tapa salta con el tapón puesto (m[3]) → sin tapón el vapor sale por
    el hueco (m[4])."""
    caliente = t > m[3] - .2
    sale = eo(cl(seg(t, m[1], m[1] + .8)))
    if caliente:
        sale = 1.0 if t > m[4] else 0.0
    gira = t * (3 if (m[2] < t) else 0)
    salto = 0.0
    if caliente and t < m[4]:
        salto = max(0.0, math.sin((t - m[3]) * 9)) * 18
    X = Xf(L, 700, 560, 1.15, 0)
    tap = (-1 if t > m[4] else 0) if caliente else (sale * .3 if t < m[1] + .05 else -1)
    licuadora(X, tapon=tap, gira=gira, liquido=(232, 110, 60) if caliente else (240, 210, 140))
    if caliente and t < m[4]:
        Xt = Xf(L, 700, 560 - salto, 1.15, 0)
        Xt.rr(0, -238, 380, 40, 14, fill=CARBON, borde=TINTA, bw=4)
        Xt.rr(0, -268, 96, 48, 12, fill=(70, 76, 92), borde=TINTA, bw=4)
        if t > m[3] + .8:
            letrero(L, 1360, 300, "¡LA TAPA SALTA!", t, m[3] + .8, tam=64)
    if t < m[1]:
        if t > m[0]:
            L.circulo(700, 560 - 268 * 1.15, 70 + 6 * math.sin(t * 8), fill=None, borde=ROJO, w=7)
    elif not caliente:
        u = sale
        Xc = Xf(L, lerp(700, 1420, u), lerp(560 - 300, 520, u), lerp(1.15, 2.6, u), 180 * u)
        Xc.poly([(-48, -40), (48, -40), (40, 40), (-40, 40)], fill=(80, 86, 104), borde=TINTA, w=4, a=255 * (1 - .35 * u))
        lleno = eo(cl(seg(t, m[1] + .8, m[1] + 2.0)))
        if lleno > 0:
            Xc.poly([(-46, -38 + 0 * lleno), (46, -38), (46 - 6 * lleno, -38 + 74 * lleno), (-46 + 6 * lleno, -38 + 74 * lleno)],
                    fill=(130, 190, 255), borde=None, a=200)
        if u > .9:
            for k in range(3):
                Xc.line([(-34, 28 - k * 22), (-14, 28 - k * 22)], BLANCO, 3)
            Xc.txt(10, 6, "60", 22, BLANCO, "titulo", "lm", borde=TINTA, bw=3)
        if t > m[1] + 1.2:
            letrero(L, 1420, 800, "VASITO MEDIDOR", t, m[1] + 1.2, sub="unos 60 ml en las Oster", tam=56)
        if t > m[2]:
            ux = cl(seg(t, m[2], m[2] + .6))
            Xb = Xf(L, lerp(1100, 860, ux), 140, 1.0, -120 * ux)
            Xb.rr(0, 0, 70, 150, 16, fill=(240, 210, 60), borde=TINTA, bw=4)
            Xb.rr(0, -90, 30, 30, 6, fill=(240, 210, 60), borde=TINTA, bw=3)
            if ux >= 1:
                L.linea([(800, 150), (720, 200), (700, 270)], (240, 210, 60), 9)
            txt(L, 700, 900, "CON EL MOTOR ANDANDO", 54, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[2] + .4, m[2] + .8)),
                borde=TINTA, bw=6)
    if caliente:
        for k in range(6):                                                    # vapor
            yy = ((t * 120 + k * 60) % 360)
            x = 700 + 30 * math.sin(yy / 40 + k)
            if t > m[4]:
                L.linea([(x + 12 * math.sin(j * 1.1 + t * 6 + k), 262 - yy - j * 9) for j in range(7)], BLANCO, 6,
                        255 * (1 - yy / 360))
            else:
                L.circulo(560 + k * 50, 400 + 20 * math.sin(t * 4 + k), 16, fill=BLANCO, borde=None, a=160)
        if t > m[4]:
            letrero(L, 1360, 300, "EL VAPOR SALE POR AQUÍ", t, m[4] + .3, tam=56, fondo=VERDE)
    return dict(fondo="sol")


def esc_verduras(L, t, m):
    """ANIMACIÓN NUEVA 4 · EL CAJÓN: palanquita resaltada (m[0]); HUMEDAD (m[1]); cerrada: gotas que se quedan y la lechuga
    fresca (m[2]); abierta: la manzana suelta etileno que sale (m[3]); manzana con lechuga: el etileno la echa a perder (m[4]);
    resumen HOJAS cerrado / FRUTA abierto (m[5])."""
    juntos = m[4] < t < m[5]
    for i, (cx, abierto, cosa) in enumerate([(560, 0.0, "lechuga"), (1360, 1.0, "manzana")]):
        if juntos:
            break
        ab = abierto * eo(cl(seg(t, m[3], m[3] + .6))) if i == 1 else 0.0
        X = Xf(L, cx, 600, 1.0, 0)
        X.rr(0, 0, 640, 380, 26, fill=VIDRIO, borde=TINTA, bw=5, a=200)
        X.rr(0, -220, 640, 60, 18, fill=GRIS_CL, borde=TINTA, bw=4)
        X.rr(-120 + 120 * ab, -220, 150, 30, 12, fill=CARBON, borde=TINTA, bw=3)          # palanquita
        for k in range(4):
            X.rr(110 + k * 40, -220, 20, 34, 6, fill=(30, 34, 44) if ab > .5 else (120, 126, 140), borde=None)
        if cosa == "lechuga":
            lechuga(X, -60, 40, 1.6)
            lechuga(X, 140, 60, 1.3)
            if t > m[2]:
                for k in range(8):
                    gx = -260 + k * 70
                    gy = -140 + 30 * math.sin(t * 3 + k)
                    gota(L, cx + gx, 600 + gy, 10, a=255 * cl(seg(t, m[2], m[2] + .5)))
                txt(L, cx, 870, "CERRADA: HUMEDAD ALTA", 44, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[2], m[2] + .5)), borde=TINTA, bw=6)
        else:
            manzana(X, -80, 60, 1.6)
            manzana(X, 110, 80, 1.4)
            if t > m[3]:
                for k in range(7):
                    u = ((t * .35 + k / 7) % 1)
                    ex = cx + lerp(-60, 170, u) + 30 * math.sin(k * 2 + t * 2)
                    ey = lerp(540, 300, u)
                    etileno(L, ex, ey, 1.0, 255 * (1 - u) * cl(seg(t, m[3], m[3] + .5)))
                txt(L, cx, 870, "ABIERTA: SALE EL ETILENO", 44, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[3], m[3] + .5)),
                    borde=TINTA, bw=6)
    if m[0] < t < m[2] and not juntos:
        L.circulo(560 - 120, 600 - 220, 90 + 8 * math.sin(t * 8), fill=None, borde=ROJO, w=7)
        if t > m[1]:
            letrero(L, 960, 200, "CONTROLA LA HUMEDAD", t, m[1], tam=64)
    if juntos:
        X = Xf(L, 960, 580, 1.25, 0)
        X.rr(0, 0, 640, 380, 26, fill=VIDRIO, borde=TINTA, bw=5, a=200)
        pud = eo(cl(seg(t, m[4] + 1.0, m[4] + 3.0)))
        lechuga(X, -110, 40, 1.6, pud)
        manzana(X, 150, 60, 1.6)
        for k in range(9):
            u = ((t * .3 + k / 9) % 1)
            etileno(L, 960 + lerp(180, -240, u) * 1.0, 560 + 80 * math.sin(k + t * 2), 1.0, 200)
        letrero(L, 960, 190, "EL ETILENO LA MADURA", t, m[4] + .4, tam=60)
        if pud > .9:
            sello(L, 1450, 860, "LECHUGA ECHADA A PERDER", t, m[4] + 3.0, tam=48)
    if t > m[5]:
        L.rect(0, 0, 1920, 1080, 0, fill=(24, 20, 30), a=150 * cl(seg(t, m[5], m[5] + .4)))
        u1, u2 = pop(t, m[5] + .2), pop(t, m[5] + .6)
        if u1 > .01:
            lechuga(Xf(L, 560, 420, u1, 0), 0, 0, 2.0)
        if u2 > .01:
            manzana(Xf(L, 1360, 420, u2, 0), 0, 0, 2.0)
        letrero(L, 560, 640, "HOJAS: CERRADO", t, m[5] + .2, tam=70, fondo=VERDE, ang=-4)
        letrero(L, 1360, 640, "FRUTA: ABIERTO", t, m[5] + .6, tam=70, fondo=ROJO, ang=3)
    return dict(fondo="sol")


def _flechas_triangulo(L, cx, cy, r, u_flechas=1.0, u_macizo=0.0, num="5", sigla="PP", col=TINTA):
    vs = [(cx + r * math.cos(math.radians(-90 + 120 * k)), cy + r * math.sin(math.radians(-90 + 120 * k))) for k in range(3)]
    if u_flechas > 0:
        for k in range(3):
            p0, p1 = vs[k], vs[(k + 1) % 3]
            a0 = (lerp(p0[0], p1[0], .16), lerp(p0[1], p1[1], .16))
            a1 = (lerp(p0[0], p1[0], .80), lerp(p0[1], p1[1], .80))
            flecha(L, a0, a1, 1.0, col, max(1, int(r * .09)), int(r * .22))
    if u_macizo > 0:
        L.linea(vs + [vs[0]], col, max(2, int(r * .1)), 255 * u_macizo)
    txt(L, cx, cy + r * .12, num, r * .62, col, "titulo", "mm")
    if sigla:
        txt(L, cx, cy + r * 1.0, sigla, r * .34, col, "black", "mm")


def esc_triangulo(L, t, m):
    """ANIMACIÓN NUEVA 5 · EL TRIÁNGULO: fondo del táper con su triángulo (m[0]) → «¿RECICLABLE?» tachado (m[1]) → los 7
    códigos de plástico con el 1 (botellas) y el 5 (tápers) resaltados (m[2]) → «sirve para separar» (m[3]) → 2013: las flechas
    se vuelven triángulo macizo (m[4])."""
    if t < m[2] - .2:
        u = eo(cl(seg(t, 0, .8)))
        X = Xf(L, 960, 600, lerp(.55, .9, u), lerp(-25, 0, u))
        X.rr(0, 0, 900, 620, 90, fill=(236, 244, 250), borde=TINTA, bw=6, a=230)
        X.rr(0, 0, 820, 540, 76, fill=None, borde=(180, 196, 210), bw=4)
        _flechas_triangulo(L, 960, 580, 140 * u, 1.0, 0.0, "5", "PP")
        if t > m[1]:
            letrero(L, 960, 150, "¿RECICLABLE?", t, m[1], tam=80, fondo=AMARILLO)
            if t > m[1] + .9:
                w = ancho(L, "¿RECICLABLE?", 80, "titulo") + 90
                tachar(L, 960 - w / 2, 120, 960 + w / 2, 180, eo(cl(seg(t, m[1] + .9, m[1] + 1.3))))
        return dict(fondo="sol")
    if t < m[4] - .2:
        datos = [("1", "PET", "botellas"), ("2", "HDPE", "garrafas"), ("3", "PVC", "tubos"), ("4", "LDPE", "bolsas"),
                 ("5", "PP", "tápers"), ("6", "PS", "unicel"), ("7", "OTROS", "mezclas")]
        for i, (n, sg, uso) in enumerate(datos):
            u = pop(t, m[2] + i * .15, .4)
            x = 250 + i * 236
            dest = n in ("1", "5")
            Xc = Xf(L, x, 470, u * (1.12 if dest and t > m[2] + 1.8 else 1.0), 0)
            Xc.rr(0, 0, 200, 300, 22, fill=AMARILLO if dest and t > m[2] + 1.8 else PAPEL, borde=TINTA, bw=4)
            if u > .5:
                _flechas_triangulo(L, x, 430, 62 * u, 1.0, 0.0, n, sg)
                txt(L, x, 580, uso.upper(), 22, TINTA, "black", "mm")
        txt(L, 960, 190, "QUÉ PLÁSTICO ES", 70, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[2], m[2] + .4)), borde=TINTA, bw=7)
        if t > m[3]:
            letrero(L, 960, 820, "SIRVE PARA SEPARAR", t, m[3], sub="no promete que alguien lo recicle", tam=60, fondo=MARINO)
        return dict(fondo="sol")
    u = eo(cl(seg(t, m[4] + .6, m[4] + 1.6)))
    _flechas_triangulo(L, 620, 560, 190, 1.0, 0.0, "5", "ANTES")
    flecha(L, (860, 560), (1060, 560), cl(seg(t, m[4] + .3, m[4] + .7)), BLANCO, 12, 40)
    if u > 0:
        _flechas_triangulo(L, 1300, 560, 190, 0.0, u, "5", "DESDE 2013")
    if t > m[4] + 1.6:
        sello(L, 960, 880, "PARA QUE NADIE LO CONFUNDA", t, m[4] + 1.6, tam=54, ang=-5)
    return dict(fondo="sol")


def esc_frasco(L, t, m):
    """ANIMACIÓN NUEVA 6 · EL BOTÓN DEL FRASCO: botón resaltado (m[0]) → corte: poco aire adentro, mucho afuera, el botón jalado
    hacia abajo (m[1]) → la comida echa gas, el aire de adentro aumenta y el botón SUBE con «¡CLIC!» (m[2]) → sello NO TE LO
    COMAS (m[3])."""
    gasea = eo(cl(seg(t, m[2], m[2] + 1.8)))
    boton = eo(cl(seg(t, m[2] + 1.6, m[2] + 1.9)))
    X = Xf(L, 960, 600, 1.4, 0)
    frasco(X, boton=boton, burbujas=gasea, t=t)
    if t > m[0] and t < m[1]:
        L.circulo(960, 600 - 225 * 1.4, 90 + 8 * math.sin(t * 8), fill=None, borde=ROJO, w=7)
    if t > m[1]:
        rng = np.random.default_rng(int(t * 6))
        for k in range(40):                                    # aire de afuera
            x = rng.uniform(80, 1840)
            y = rng.uniform(80, 1000)
            if abs(x - 960) < 260 and 260 < y < 960:
                continue
            L.circulo(x, y, 8, fill=BLANCO, borde=TINTA, w=2, a=200)
        n_in = 4 + int(14 * gasea)
        for k in range(n_in):                                  # aire de adentro (en el hueco bajo la tapa)
            L.circulo(820 + (k * 47) % 280, 380 + (k * 29) % 60 + 6 * math.sin(t * 6 + k), 8, fill=BLANCO, borde=TINTA, w=2)
        if t < m[2] + 1.6:
            for dx in (-60, 60):
                flecha(L, (960 + dx, 160), (960 + dx, 250), 1.0, AZUL, 8, 26)
            txt(L, 1420, 380, "MENOS AIRE ADENTRO", 46, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[1] + .3, m[1] + .7)), borde=TINTA, bw=6)
            txt(L, 1420, 440, "→ EL BOTÓN SE HUNDE", 38, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[1] + .6, m[1] + 1)), borde=TINTA, bw=5)
    if t > m[2] + 1.7:
        letrero(L, 1400, 260, "¡CLIC!", t, m[2] + 1.7, tam=90, fondo=AMARILLO, ang=6)
    if t > m[3]:
        sello(L, 1460, 700, "NO TE LO COMAS", t, m[3], tam=70, ang=-6)
    return dict(fondo="sol")


def esc_agujero(L, t, m):
    """ANIMACIÓN NUEVA 7 · EL DESAGÜE: corte lateral del refri en plano azul: agujero resaltado DESAGÜE (m[0]) → gotitas en la
    pared de atrás (m[1]) → bajan por el agujero y el tubo hasta la bandeja sobre el motor (m[2]) → el calor del motor las
    evapora: SE SECA SOLO (m[3]) → agujero tapado: charco bajo los cajones (m[4])."""
    tapado = t > m[4]
    L.rect(500, 120, 1260, 960, 20, fill=(28, 40, 80), borde=LINEA, w=6)
    L.rect(540, 160, 1180, 760, 10, fill=(20, 30, 64), borde=LINEA, w=4)
    for y in (330, 500):
        _pt(L, [(560, y), (1160, y)], LINEA, 4)
    L.rect(580, 620, 1140, 750, 14, fill=(60, 100, 150), borde=LINEA, w=4, a=200)        # cajón
    txt(L, 860, 690, "CAJONES", 30, LINEA, "black", "mm")
    _pt(L, [(1180, 160), (1180, 760)], (140, 200, 255), 8)                                # pared fría
    L.circulo(1180, 600, 14, fill=(10, 14, 30), borde=LINEA, w=4)                          # agujero
    tubo = [(1194, 600), (1230, 640), (1230, 900), (1170, 930)]
    _pt(L, tubo, LINEA, 10)
    L.rect(1040, 960, 1460, 1060, 16, fill=(70, 76, 96), borde=LINEA, w=5)                # motor
    txt(L, 1250, 1010, "MOTOR (CALIENTE)", 30, LINEA, "black", "mm")
    L.rect(1060, 920, 1300, 958, 8, fill=(40, 52, 92), borde=LINEA, w=4)                  # bandeja
    if t > m[0] and t < m[1] + 1:
        L.circulo(1180, 600, 50 + 6 * math.sin(t * 8), fill=None, borde=ROJO, w=7)
        txt(L, 1330, 560, "DESAGÜE", 50, AMARILLO, "titulo", "lm", 255 * cl(seg(t, m[0], m[0] + .4)), borde=TINTA, bw=6)
    if t > m[1]:
        for k in range(6):
            y = 200 + ((t - m[1]) * 90 + k * 70) % 400
            gota(L, 1168, y, 10)
    if t > m[2] and not tapado:
        for k in range(5):
            u = ((t - m[2]) * .4 + k / 5) % 1
            p = punto_en(tubo, u)
            gota(L, p[0], p[1], 9)
        L.rect(1066, 936, 1294, 954, 6, fill=AZUL_CL, a=220)
        txt(L, 1560, 880, "BANDEJA SOBRE EL MOTOR", 34, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[2] + .8, m[2] + 1.2)), borde=TINTA, bw=5)
    if t > m[3] and not tapado:
        for k in range(5):
            yy = ((t * 60 + k * 30) % 150)
            x = 1100 + k * 40 + 8 * math.sin(yy / 20 + k)
            L.linea([(x, 920 - yy), (x + 8, 905 - yy), (x - 4, 890 - yy)], BLANCO, 5, 255 * (1 - yy / 150))
        letrero(L, 760, 880, "SE SECA SOLO", t, m[3] + .5, tam=64, fondo=VERDE)
    if tapado:
        L.circulo(1180, 600, 18, fill=CAFE, borde=TINTA, w=3)
        lago = eo(cl(seg(t, m[4] + .5, m[4] + 2.5)))
        L.rect(560, 752 - 30 * lago, 1170, 756, 6, fill=AZUL_CL, a=230)
        letrero(L, 860, 300, "¡EL CHARCO!", t, m[4] + 1.2, tam=70)
    return dict(fondo="plano", zoom=1.08, cx=.55, cy=.6)


def esc_tijeras(L, t, m):
    """ANIMACIÓN NUEVA 8 · LA BOQUITA DE LAS TIJERAS: dientes entre los mangos resaltados (m[0]) → abre una tapa de rosca que
    gira y parte una nuez (m[1]) → la muesca de la hoja con un huesito (m[2]) → se separan en dos para lavarlas (m[3])."""
    separa = eo(cl(seg(t, m[3] + .4, m[3] + 1.2)))
    abre = .5 + .5 * eo(cl(seg(t, m[3], m[3] + .4))) if t > m[3] else .15 + .1 * math.sin(t * 2)
    tijeras(L, 1060, 560, 1.4, abre, separa, 0)
    piv = (1060 - 100 * 1.4, 560)
    if m[0] < t < m[1]:
        L.circulo(piv[0], piv[1], 80 + 8 * math.sin(t * 8), fill=None, borde=ROJO, w=7)
    if m[1] < t < m[2]:
        ph = (t - m[1])
        if ph < 2.2:
            X = Xf(L, piv[0], piv[1], 1.0, ph * 120)
            X.circ(0, 0, 58, fill=(214, 48, 64), borde=TINTA, w=4)
            for k in range(10):
                q = k * math.pi / 5
                X.line([(52 * math.cos(q), 52 * math.sin(q)), (60 * math.cos(q), 60 * math.sin(q))], TINTA, 4)
            letrero(L, 960, 180, "ABRE FRASCOS", t, m[1] + .2, tam=60, fondo=AMARILLO)
        else:
            sp = eo(cl(seg(ph, 2.6, 3.0))) * 40
            for lado in (-1, 1):
                Xn = Xf(L, piv[0] + lado * sp, piv[1] + lado * sp * .3, 1.0, lado * sp)
                Xn.poly(_suave([(0, -50), (lado * 46, -30), (lado * 50, 30), (0, 50)], 3), fill=CAFE, borde=TINTA, w=3)
                Xn.line([(lado * 20, -30), (lado * 30, 0), (lado * 18, 30)], _osc(CAFE, 50), 3)
            letrero(L, 960, 180, "PARTE NUECES", t, m[1] + 2.4, tam=60, fondo=AMARILLO)
    if m[2] < t < m[3]:
        mx = 1060 + 170 * 1.4
        L.circulo(mx, 560 + 26, 60, fill=None, borde=ROJO, w=6)
        Xb = Xf(L, mx, 560 + 30, 1.0, 20)
        Xb.rr(0, 0, 150, 24, 12, fill=PAPEL, borde=TINTA, bw=3)
        Xb.circ(-75, -10, 16, fill=PAPEL, borde=TINTA, w=3)
        Xb.circ(-75, 10, 16, fill=PAPEL, borde=TINTA, w=3)
        letrero(L, 960, 180, "MUESCA PARA HUESITOS", t, m[2] + .2, tam=56, fondo=AMARILLO)
    if t > m[3] + 1.0:
        letrero(L, 960, 900, "SE DESARMAN PARA LAVARLAS", t, m[3] + 1.0, tam=58, fondo=VERDE)
    return dict(fondo="sol")


def esc_olla(L, t, m):
    """ANIMACIÓN NUEVA 9 · LA SEGUNDA SALIDA: corte de la olla exprés en plano azul: la válvula de arriba silba (m[0]) →
    el taponcito de goma resaltado (m[1]) → la espuma de los frijoles sube y TAPA la válvula; el manómetro sube (m[2]) → el
    tapón sale disparado y el vapor escapa por ahí (m[3]) → ficha: se cambia junto con la goma (m[4])."""
    espuma = eo(cl(seg(t, m[2], m[2] + 1.8)))
    dispara = t > m[3] + .6
    X = olla(L, 900, 600, 1.2, espuma, 0.0 if dispara else 1.0, t)
    tapada = espuma > .9
    if not tapada:                                                     # vapor normal por la válvula
        for k in range(4):
            yy = ((t * 110 + k * 40) % 160)
            x = 900 + 10 * math.sin(yy / 18 + k)
            L.linea([(x, 300 - yy), (x + 10, 285 - yy), (x - 6, 270 - yy)], BLANCO, 6, 255 * (1 - yy / 160))
    if m[0] < t < m[1]:
        txt(L, 1040, 280, "VÁLVULA", 44, BLANCO, "titulo", "lm", 255 * cl(seg(t, m[0], m[0] + .4)), borde=TINTA, bw=6)
    if m[1] < t < m[2]:
        L.circulo(900 + 170 * 1.2, 600 - 168 * 1.2, 46 + 6 * math.sin(t * 8), fill=None, borde=ROJO, w=7)
        txt(L, 1180, 330, "TAPÓN DE GOMA", 44, AMARILLO, "titulo", "lm", 255 * cl(seg(t, m[1], m[1] + .4)), borde=TINTA, bw=6)
    if tapada and not dispara:
        L.linea([(870, 330), (930, 390)], ROJO, 12)
        L.linea([(930, 330), (870, 390)], ROJO, 12)
        txt(L, 960, 150, "LA ESPUMA TAPA LA VÁLVULA", 50, BLANCO, "titulo", "mm", 255, borde=TINTA, bw=6)
    # manómetro
    pres = espuma * (0 if dispara else 1)
    L.circulo(1600, 330, 110, fill=PAPEL, borde=TINTA, w=6)
    q = math.radians(-210 + 240 * pres + 6 * math.sin(t * 20) * pres)
    L.linea([(1600, 330), (1600 + 86 * math.cos(q), 330 + 86 * math.sin(q))], ROJO, 6)
    txt(L, 1600, 475, "PRESIÓN", 34, BLANCO, "titulo", "mm", borde=TINTA, bw=4)
    if dispara:
        u = cl(seg(t, m[3] + .6, m[3] + 1.4))
        px, py = lerp(900 + 170 * 1.2, 1300, u), 600 - 168 * 1.2 - 700 * u + 200 * u * u
        Xp = Xf(L, px, py, 1.2, u * 720)
        Xp.rr(0, 0, 40, 30, 10, fill=(30, 30, 34), borde=TINTA, bw=3)
        for k in range(3):
            L.linea([(px - 60 - k * 20, py + 20 + k * 10), (px - 20 - k * 20, py + 10 + k * 10)], BLANCO, 4, 200)
        for k in range(6):                                             # chorro de vapor
            yy = ((t * 160 + k * 30) % 200)
            x0 = 900 + 170 * 1.2
            L.linea([(x0 + yy * .6, 400 - yy), (x0 + 12 + yy * .6, 385 - yy), (x0 + yy * .6 - 6, 370 - yy)], BLANCO, 7,
                    255 * (1 - yy / 200))
        letrero(L, 600, 200, "¡SALIDA DE EMERGENCIA!", t, m[3] + 1.0, tam=60, fondo=AMARILLO)
    if t > m[4]:
        ficha(L, 1180, 700, 640, "Lo que pide el fabricante", [("Tapón de goma", "SE CAMBIA"), ("¿Cuándo?", "CON LA GOMA")],
              t, m[4], .3)
    return dict(fondo="plano")


def esc_suscribe(L, t, m):
    """ANIMACIÓN NUEVA 10 · EL IMÁN DEL REFRI: la puerta del refrigerador llena de imanes; el botón SUSCRÍBETE es un imán más y
    la mano lo aprieta (m[0]); seis imanes con lo que falta (triángulo, frasco, agujero, tijeras, olla) y la perilla con su
    llama al final, que late (m[1])."""
    u = pop(t, .05, .5)
    # puerta del refri
    X = Xf(L, 960, 560, u, 0)
    X.rr(10, 14, 1160, 1040, 50, fill=NEGRO, borde=None, a=90)
    X.rr(0, 0, 1160, 1040, 50, fill=(236, 240, 246), borde=TINTA, bw=7)
    X.rr(530, -120, 40, 360, 16, fill=INOX_OSC, borde=TINTA, bw=5)
    pres = cl(seg(t, m[0] + .6, m[0] + .8)) * (1 - cl(seg(t, m[0] + .9, m[0] + 1.1)))
    hecho = t > m[0] + .9
    # imán-botón con su sombra (los imanes se ven pegados: ligera inclinación)
    B = Xf(L, 900, 330, u * (1 - .06 * pres), -3)
    B.rr(8, 12, 600, 150, 36, fill=NEGRO, borde=None, a=110)
    B.rr(0, 0, 600, 150, 36, fill=GRIS if hecho else ROJO, borde=TINTA, bw=6)
    B.txt(0, 6, "SUSCRITO" if hecho else "SUSCRÍBETE", 70, BLANCO, "titulo", "mm", borde=TINTA, bw=5)
    txt(L, 900, 450, "KURIOX", 50, MARINO, "titulo", "mm", 255 * u)
    if t > m[0]:
        ux = eo(cl(seg(t, m[0], m[0] + .6)))
        mano(L, lerp(1560, 1200, ux), lerp(720, 380, ux) + 14 * pres, 1.0, 0, cierra=1.0)
    # seis imanes con lo que falta
    xs = [560, 720, 880, 1040, 1200, 1400]
    for i, x in enumerate(xs):
        ui = pop(t, m[1] - .3 + i * .16, .45)
        if ui <= 0:
            continue
        y = 760 + (14 if i % 2 else -10)
        ult = i == 5
        r = 74 if not ult else 96
        late = 1 + (.06 * math.sin((t - m[1]) * 7) if ult and t > m[1] + 1.2 else 0)
        I = Xf(L, x, y, ui * late, (-6, 5, -3, 7, -4, 0)[i])
        I.circ(6, 8, r, fill=NEGRO, borde=None, a=90)
        I.circ(0, 0, r, fill=(AMARILLO, BLANCO, MARINO_CL, AZUL_CL, ROSA, ROJO)[i], borde=TINTA, w=5)
        if i == 0:
            I.poly([(-34, 26), (0, -34), (34, 26)], fill=None, borde=TINTA, w=7)
            I.txt(0, 10, "5", 34, TINTA, "titulo", "mm")
        elif i == 1:
            frasco(Xf(L, x, y, ui * .22, 0), 0)
        elif i == 2:
            I.circ(0, 0, 18, fill=MARINO, borde=TINTA, w=4)
            I.poly([(-6, 30), (6, 30), (0, 48)], fill=GAS)
        elif i == 3:
            tijeras(L, x, y, ui * .22, .3, 0, -30)
        elif i == 4:
            I.rr(0, 12, 84, 50, 10, fill=INOX, borde=TINTA, bw=4)
            I.rr(0, -20, 100, 12, 6, fill=INOX_OSC, borde=TINTA, bw=3)
            I.circ(0, -34, 8, fill=CARBON)
        else:
            perilla(Xf(L, x, y + 8, ui * .42, 0), giro=.15 * math.sin(t * 2))
            llama(L, x, y - 70, 70 * ui, t)
    if t > m[1] + .9:
        letrero(L, 980, 890, "FALTAN SEIS", t, m[1] + .9, tam=52, fondo=AZUL, ang=-2)
    return dict(fondo="sol")


def esc_resumen(L, t, m):
    """ANIMACIÓN NUEVA 11 · EL RESUMEN DEL CIERRE: cuatro tarjetas que caen una por frase: un cartón que es MINERAL (m[0]), un palo
    que NO AFILA (m[1]), un triángulo que NO RECICLA (m[2]) y una perilla que VIGILA EL FUEGO (m[3])."""
    xs = (300, 740, 1180, 1620)
    labs = (("CARTÓN", "ES MINERAL"), ("PALO", "NO AFILA"), ("TRIÁNGULO", "NO RECICLA"), ("PERILLA", "VIGILA EL FUEGO"))
    txt(L, 960, 150, "LO QUE TENÍAS EN TU COCINA", 64, BLANCO, "titulo", "mm", 255 * pop(t, .1, .5), borde=TINTA, bw=6)
    for i, x in enumerate(xs):
        u = pop(t, m[i] - .1, .55)
        if u <= 0:
            continue
        y = lerp(-300, 560, back(u)) if u < 1 else 560 + 8 * math.sin(t * 2 + i)
        C = Xf(L, x, y, 1.0, (-4, 3, -2, 5)[i])
        C.rr(10, 14, 380, 520, 30, fill=NEGRO, borde=None, a=100)
        C.rr(0, 0, 380, 520, 30, fill=PAPEL, borde=TINTA, bw=6)
        C.txt(0, -210, labs[i][0], 44, MARINO, "titulo", "mm")
        if i == 0:
            for k in range(4):
                C.rr(-k * 8, -20 + k * 10, 200, 150, 10, fill=(MICA, MICA_OSC)[k % 2], borde=TINTA, bw=4)
        elif i == 1:
            chaira(Xf(L, x + 20, y - 10, .5, -40))
        elif i == 2:
            C.poly([(-90, 60), (0, -90), (90, 60)], fill=None, borde=TINTA, w=12)
            C.txt(0, 20, "5", 80, TINTA, "titulo", "mm")
        else:
            perilla(Xf(L, x, y + 20, .8, 0), giro=.1 * math.sin(t * 2))
            llama(L, x, y - 90, 80, t)
        if t > m[i] + .5:
            letrero(L, x, y + 180, labs[i][1], t, m[i] + .5, tam=36 if i < 3 else 30, fondo=(ROJO, ROJO, ROJO, VERDE)[i], ang=0)
    return dict(fondo="sol")
