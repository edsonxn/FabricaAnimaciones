# -*- coding: utf-8 -*-
"""Kit «infografía de fábrica» (horizontal 1920x1080): formas planas redondeadas con sombra suave sobre azul noche.
Personajes: TÚ (lima), CLAUDE (coral, robot con antena-estrella) y sus AYUDANTES, LA PC (torre con ventilador que gira
según la carga). Línea del día con carriles que crecen anclados a la voz, reloj, contadores e íconos.
Se apoya en el pintor `P` de pix.py (copiado de videos/mods_ia_fusion)."""
import functools
import math

import cv2
import numpy as np

from pix import (H, W, P, _rejilla, _vineta, ancho_texto, clamp, e_back, e_out, golpe, lerp, mix, pop, pr, rnd,  # noqa: F401
                 smooth)

# ------------------------------------------------------------------ paleta
NOCHE0 = (0.060, 0.080, 0.165)
NOCHE1 = (0.026, 0.034, 0.085)
PANEL = (0.105, 0.135, 0.235)
PANEL2 = (0.150, 0.185, 0.300)
LINEA = (0.235, 0.275, 0.400)
CORAL = (0.985, 0.520, 0.360)
CORAL2 = (0.820, 0.370, 0.250)
CIAN = (0.220, 0.780, 0.950)
CIAN2 = (0.120, 0.520, 0.700)
LIMA = (0.620, 0.900, 0.360)
AMBAR = (1.000, 0.780, 0.250)
ROJO = (0.980, 0.330, 0.360)
GRIS = (0.520, 0.570, 0.690)
GRIS2 = (0.320, 0.360, 0.470)
LILA = (0.680, 0.570, 1.000)
BLANCO = (0.965, 0.965, 0.985)
CREMA = (0.980, 0.955, 0.900)
TINTA = (0.070, 0.090, 0.160)
NEGRO = (0.0, 0.0, 0.0)
TORRE = (0.170, 0.205, 0.310)

FMT = lambda n: f"{int(round(n)):,}".replace(",", " ")  # noqa: E731


def hhmm(m):
    """Minutos desde las 08:00 -> «HH:MM»."""
    m = int(round(m))
    return f"{8 + m // 60:02d}:{m % 60:02d}"


def dur(m):
    m = int(round(m))
    return f"{m // 60} h {m % 60:02d} min" if m >= 60 else f"{m} min"


# ------------------------------------------------------------------ fondo y acabado
@functools.lru_cache(maxsize=1)
def _puntos():
    gx, gy = _rejilla(W, H)
    d = np.minimum((gx % 48) - 24, 24 - (gx % 48)) ** 2 + np.minimum((gy % 48) - 24, 24 - (gy % 48)) ** 2
    m = np.clip(1.0 - (np.sqrt(np.abs(d)) - 1.2), 0, 1)
    return (m * 0.030)[..., None].astype(np.float32)


def fondo(p, t, calido=0.0):
    """Azul noche con rejilla de puntos y dos luces que derivan; `calido` 0..1 = luz de tarde (naranja abajo a la derecha)."""
    p.fondo(mix(NOCHE0, (0.110, 0.080, 0.150), calido), mix(NOCHE1, (0.070, 0.040, 0.070), calido))
    p.im += _puntos()
    p.glow(W * (0.22 + 0.05 * math.sin(t * 0.13)), H * (0.25 + 0.04 * math.cos(t * 0.11)), 880, mix(CIAN, LILA, 0.5), 0.07, 1.7)
    p.glow(W * (0.82 + 0.04 * math.cos(t * 0.17)), H * (0.70 + 0.05 * math.sin(t * 0.15)), 900, mix(CORAL, AMBAR, calido), 0.05 + 0.05 * calido, 1.7)


def acabado(im, t, golpe_=0.0, flash=0.0):
    """Brillo suave en lo claro + viñeta + temblor de cámara en los golpes."""
    ch = cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    luz = np.clip(ch - 0.70, 0, None)
    b = cv2.GaussianBlur(luz, (0, 0), 6) * 0.35 + cv2.GaussianBlur(luz, (0, 0), 22) * 0.35
    im = im + cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR)
    if golpe_ > 0.01:
        k = int(t * 30)
        dx, dy = (rnd(k, 1) - 0.5) * 34 * golpe_, (rnd(k, 2) - 0.5) * 34 * golpe_
        M = np.float32([[1 + 0.02 * golpe_, 0, dx - W * 0.01 * golpe_], [0, 1 + 0.02 * golpe_, dy - H * 0.01 * golpe_]])
        im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    im = im * (0.55 + 0.45 * _vineta())
    if flash > 0.003:
        im = im + flash
    return np.clip(im, 0, 1).astype(np.float32)


# ------------------------------------------------------------------ piezas básicas
def tarjeta(p, x0, y0, x1, y1, color=PANEL, op=1.0, r=26, borde=None, w=3, sombra=1.0):
    if op <= 0.004:
        return
    if sombra:
        p.rrect(x0 + 7, y0 + 12, x1 + 7, y1 + 12, r, NEGRO, op * 0.30 * sombra)
    p.rrect(x0, y0, x1, y1, r, color, op, borde=borde, w=w)


def pill(p, txt, x, y, px, fondo_=PANEL2, color=BLANCO, op=1.0, fnt="bold", padx=0.62, pady=0.36, anchor="m"):
    if op <= 0.004:
        return
    w = ancho_texto(txt, px, fnt) + 2 * px * padx
    h = px * (1 + 2 * pady)
    x0 = x - w / 2 if anchor == "m" else (x if anchor == "l" else x - w)
    p.rrect(x0 + 4, y - h / 2 + 7, x0 + w + 4, y + h / 2 + 7, h / 2, NEGRO, op * 0.25)
    p.rrect(x0, y - h / 2, x0 + w, y + h / 2, h / 2, fondo_, op)
    p.texto(txt, x0 + w / 2, y + px * 0.04, px, color, fnt, op)


def estrella(p, x, y, r, color, op=1.0, rot=0.0, fina=0.28):
    pts = []
    for k in range(8):
        a = rot + k * math.pi / 4
        rr = r if k % 2 == 0 else r * fina
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    p.poly(pts, color, op)


def barra(p, x0, y, x1, h, color, op=1.0, fondo_=None):
    if fondo_ is not None:
        p.rrect(x0, y - h / 2, x0 + (x1 - x0) if False else x1, y + h / 2, h / 2, fondo_, op)
    if x1 - x0 > 1:
        p.rrect(x0, y - h / 2, x1, y + h / 2, min(h / 2, (x1 - x0) / 2), color, op)


def rayado(p, x0, y0, x1, y1, color, op=1.0, paso=14, w=4):
    """Bloque con rayas diagonales (tiempo de espera)."""
    if x1 - x0 < 2:
        return
    p.rrect(x0, y0, x1, y1, min(8, (y1 - y0) / 2), mix(color, NOCHE1, 0.55), op)
    with p.clip(x0, y0, x1, y1):
        h = y1 - y0
        x = x0 - h
        while x < x1:
            p.linea((x, y1), (x + h, y0), w, color, op * 0.85)
            x += paso


# ------------------------------------------------------------------ íconos (tamaño base ~64 px, centrados)
def icono(p, nombre, x, y, s=1.0, color=BLANCO, op=1.0, t=0.0):
    if op <= 0.004 or s <= 0.01:
        return
    with p.grupo(x, y, s):
        if nombre == "bombilla":
            p.circ(0, -8, 20, color, op)
            p.rect(-9, 10, 9, 22, mix(color, NEGRO, 0.35), op)
            for k in range(5):
                a = math.radians(-180 + 45 * k)
                p.linea((30 * math.cos(a), -8 + 30 * math.sin(a)), (40 * math.cos(a), -8 + 40 * math.sin(a)), 5, color, op)
        elif nombre == "lapiz":
            p.poly([(-26, 20), (14, -20), (24, -10), (-16, 30)], color, op)
            p.poly([(-26, 20), (-16, 30), (-32, 36)], CREMA, op)
            p.poly([(14, -20), (20, -26), (30, -16), (24, -10)], mix(color, NEGRO, 0.4), op)
        elif nombre == "lupa":
            p.circ(-6, -6, 20, color, op, w=7)
            p.linea((9, 9), (28, 28), 9, color, op)
        elif nombre == "onda":
            for k in range(9):
                hh = 8 + 26 * abs(math.sin(k * 1.3 + t * 9))
                p.rrect(-36 + 9 * k - 3, -hh, -36 + 9 * k + 3, hh, 3, color, op)
        elif nombre == "chispas":
            estrella(p, -12, 6, 22, color, op, t * 0.8)
            estrella(p, 18, -16, 13, color, op, -t)
            estrella(p, 20, 20, 9, color, op, t * 1.3)
        elif nombre == "pelicula":
            p.rrect(-32, -24, 32, 24, 6, color, op)
            for k in range(5):
                p.rect(-26 + 12 * k, -20, -20 + 12 * k, -14, NOCHE1, op)
                p.rect(-26 + 12 * k, 14, -20 + 12 * k, 20, NOCHE1, op)
            p.poly([(-6, -8), (10, 0), (-6, 8)], NOCHE1, op)
        elif nombre == "libro":
            p.poly([(0, -18), (-34, -26), (-34, 22), (0, 30)], color, op)
            p.poly([(0, -18), (34, -26), (34, 22), (0, 30)], mix(color, BLANCO, 0.25), op)
            p.linea((0, -18), (0, 30), 3, mix(color, NEGRO, 0.4), op)
        elif nombre == "moneda":
            p.circ(0, 0, 26, color, op)
            p.circ(0, 0, 19, mix(color, NEGRO, 0.25), op, w=4)
            p.texto("$", 0, 1, 30, mix(color, NEGRO, 0.55), "black", op)
        elif nombre == "reloj":
            p.circ(0, 0, 26, color, op, w=6)
            a = t * 3.0
            p.linea((0, 0), (14 * math.sin(a), -14 * math.cos(a)), 5, color, op)
            p.linea((0, 0), (0, -18), 4, color, op)
        elif nombre == "arena":
            p.poly([(-20, -28), (20, -28), (3, 0), (20, 28), (-20, 28), (-3, 0)], color, op)
            k = (t * 0.25) % 1
            p.poly([(-14 * (1 - k), -24 + 20 * k), (14 * (1 - k), -24 + 20 * k), (0, -2)], AMBAR, op)
            p.poly([(-16 * k, 24 - 14 * k), (16 * k, 24 - 14 * k), (18, 24), (-18, 24)], AMBAR, op)
        elif nombre == "chip":
            p.rrect(-22, -22, 22, 22, 5, color, op)
            for k in range(4):
                for sx, sy, dx_, dy_ in ((-1, 0, 1, 0), (1, 0, 1, 0), (0, -1, 0, 1), (0, 1, 0, 1)):
                    o = -15 + 10 * k
                    if dx_:
                        p.linea((sx * 22, o), (sx * 31, o), 4, color, op)
                    else:
                        p.linea((o, sy * 22), (o, sy * 31), 4, color, op)
            p.rrect(-11, -11, 11, 11, 3, NOCHE1, op)
        elif nombre == "nube":
            for cx, cy, r in ((-14, 4, 16), (6, -6, 20), (22, 6, 13)):
                p.circ(cx, cy, r, color, op)
            p.rect(-14, 6, 22, 20, color, op)
        elif nombre == "check":
            p.polilinea([(-20, 0), (-6, 14), (22, -16)], 9, color, op)
        elif nombre == "chat":
            p.rrect(-30, -22, 30, 16, 12, color, op)
            p.poly([(-14, 14), (-22, 30), (0, 14)], color, op)
        elif nombre == "tijera":
            p.circ(-18, 18, 9, color, op, w=5)
            p.circ(18, 18, 9, color, op, w=5)
            p.linea((-12, 10), (14, -26), 6, color, op)
            p.linea((12, 10), (-14, -26), 6, color, op)
        elif nombre == "nota":
            p.rrect(-24, -30, 24, 30, 5, CREMA, op)
            for k in range(4):
                p.rect(-16, -18 + 11 * k, 16 - 8 * (k == 3), -14 + 11 * k, GRIS2, op)


# ------------------------------------------------------------------ personajes (origen = pies, alto ~260 a s=1)
def tu(p, x, y, s=1.0, t=0.0, op=1.0):
    if op <= 0.004 or s <= 0.01:
        return
    with p.grupo(x, y, s):
        p.elip(0, 4, 70, 12, NEGRO, op * 0.3)
        p.poly([(-62, 0), (-50, -120), (50, -120), (62, 0)], LIMA, op)
        p.rrect(-50, -140, 50, -96, 22, LIMA, op)
        p.circ(0, -182, 46, mix(LIMA, BLANCO, 0.18), op)
        b = 1 if (t % 4.1) > 0.12 else 0.2
        p.elip(-16, -186, 6, 7 * b, TINTA, op)
        p.elip(16, -186, 6, 7 * b, TINTA, op)
        p.elip(0, -164, 14, 7, TINTA, op, a0=0, a1=180, w=4)
        with p.grupo(44, -66, 1.0):                       # teléfono en la mano
            p.rrect(-16, -30, 16, 30, 6, TINTA, op)
            p.rrect(-11, -24, 11, 22, 3, mix(LIMA, BLANCO, 0.5), op)


def claude(p, x, y, s=1.0, t=0.0, op=1.0, color=CORAL, gorro=None, ojos=1.0):
    """Robot de Claude: cabeza con pantalla, ojos que parpadean, antena con estrella que titila. `gorro` = color de banda (ayudantes)."""
    if op <= 0.004 or s <= 0.01:
        return
    with p.grupo(x, y + 3 * math.sin(t * 2.2), s):
        p.elip(0, 4 - 3 * math.sin(t * 2.2), 64, 11, NEGRO, op * 0.3)
        p.rrect(-48, -112, 48, -6, 22, mix(color, NEGRO, 0.18), op)          # cuerpo
        p.rrect(-28, -88, 28, -40, 10, mix(color, BLANCO, 0.25), op)         # pecho
        p.circ(0, -64, 9, mix(color, NEGRO, 0.35), op)
        for sx in (-1, 1):                                                   # brazos
            a = 0.25 * math.sin(t * 2.6 + sx)
            p.linea((sx * 48, -92), (sx * (64 + 6 * a), -56 + 10 * a), 14, mix(color, NEGRO, 0.18), op)
        p.rrect(-66, -222, 66, -116, 30, color, op)                          # cabeza
        p.rrect(-50, -204, 50, -134, 20, TINTA, op)                          # pantalla
        b = 1 if (t % 3.7) > 0.13 else 0.15
        for sx in (-1, 1):
            p.rrect(sx * 22 - 9, -172 - 13 * b * ojos, sx * 22 + 9, -172 + 13 * b * ojos, 8, BLANCO, op)
        p.linea((0, -222), (0, -250), 6, mix(color, NEGRO, 0.2), op)          # antena
        estrella(p, 0, -262, 17 + 2 * math.sin(t * 5), AMBAR if gorro is None else gorro, op, t * 0.6)
        if gorro is not None:
            p.rect(-66, -150, 66, -136, gorro, op)


def pc(p, x, y, s=1.0, t=0.0, op=1.0, carga=0.3, roja=0.0):
    """Torre con ventilador que gira según `carga` (0..1); LED de cian a naranja; `roja` = alarma (fallo)."""
    if op <= 0.004 or s <= 0.01:
        return
    led = mix(mix(CIAN, AMBAR, clamp(carga * 1.4 - 0.4)), ROJO, roja)
    with p.grupo(x, y, s):
        p.elip(0, 4, 92, 12, NEGRO, op * 0.3)
        p.rrect(-78, -300, 78, 0, 18, mix(TORRE, ROJO, 0.35 * roja), op)
        p.rrect(-78, -300, 78, 0, 18, None, op, borde=led, w=4)
        p.rrect(-58, -276, 58, -236, 10, NOCHE1, op)                        # cara: dos LEDs-ojo
        b = 1 if (t % 4.3) > 0.12 else 0.2
        for sx in (-1, 1):
            p.rrect(sx * 22 - 8, -256 - 7 * b, sx * 22 + 8, -256 + 7 * b, 6, led, op)
        cx, cy, r = 0, -150, 54
        p.circ(cx, cy, r + 8, NOCHE1, op)
        ang = t * (2 + 26 * carga)
        for k in range(5):                                                   # aspas
            a = ang + k * 2 * math.pi / 5
            pts = [(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a)), (cx + r * 0.8 * math.cos(a + 0.55), cy + r * 0.8 * math.sin(a + 0.55))]
            p.poly(pts, mix(GRIS, led, 0.35), op)
        p.circ(cx, cy, 12, led, op)
        for k in range(4):                                                   # rejillas
            p.rrect(-50, -70 + 14 * k, 50, -64 + 14 * k, 3, NOCHE1, op)
        if carga > 0.55:                                                     # ondas de calor
            for k in range(3):
                u = (t * 0.8 + k / 3) % 1
                pts = [(-36 + 36 * k + 7 * math.sin(v * 0.35 + t * 5 + k), -310 - v - 30 * u) for v in range(0, 60, 6)]
                p.polilinea(pts, 4, AMBAR, op * (carga - 0.55) * 2 * (1 - u) * 0.8)


def etiqueta_nombre(p, txt, x, y, color, op=1.0, px=34):
    pill(p, txt, x, y, px, color, TINTA, op, "black", padx=0.7, pady=0.32)


# ------------------------------------------------------------------ contador grande
def contador(p, valor, x, y, px, color=BLANCO, op=1.0, sufijo="", prefijo="", anchor="mm", fnt="black"):
    p.texto(f"{prefijo}{FMT(valor)}{sufijo}", x, y, px, color, fnt, op, anchor=anchor, sombra=0.5)


# ------------------------------------------------------------------ LÍNEA DEL DÍA (carriles)
X0, X1 = 300.0, 1840.0
M0, M1 = 0.0, 540.0                 # 08:00 .. 17:00
CARRIL = {"tu": 902.0, "claude": 944.0, "ayudantes": 990.0, "pc": 1036.0}
ALTO = {"tu": 22.0, "claude": 26.0, "ayudantes": 6.0, "pc": 26.0}
SUBFILA = {"investiga": 0, "pegatinas": 1, "animaciones": 2, "clips": 3, "efectos": 4}


def xm(m):
    return X0 + (X1 - X0) * (m - M0) / (M1 - M0)


def panel_dia(p, t, segs, reloj_m, op=1.0, resalta=(), dy=0.0, puntos_tu=(), op_reloj=1.0):
    """Panel inferior: horas, 4 carriles y segmentos que crecen. `segs` = dicts con lane, a, b (minutos), color, estilo,
    ta, tb (segundos del video en que crece de a a b), sub (subfila de ayudantes). `resalta` = nombre de seg que late."""
    if op <= 0.004:
        return
    with p.grupo(0, dy):
        tarjeta(p, 36, 846, 1884, 1066, PANEL, op * 0.96, r=28)
        for h in range(10):                                         # horas
            x = xm(h * 60)
            p.linea((x, 872), (x, 1056), 2, LINEA, op * 0.55)
            p.texto(f"{8 + h:02d}", x, 862, 20, GRIS, "semi", op)
        etiquetas = (("tu", "TÚ", LIMA), ("claude", "CLAUDE", CORAL), ("ayudantes", "AYUDANTES", mix(CORAL, AMBAR, 0.5)), ("pc", "LA PC", CIAN))
        for k, txt, col in etiquetas:
            y = CARRIL[k]
            p.circ(70, y, 9, col, op)
            p.texto(txt, 90, y + 1, 22, col, "black", op, anchor="lm")
            if k != "ayudantes":
                p.rrect(X0, y - ALTO[k] / 2, X1, y + ALTO[k] / 2, ALTO[k] / 2, NOCHE1, op * 0.6)
        for f in range(5):
            y = CARRIL["ayudantes"] - 18 + 9 * f
            p.rrect(X0, y - 3, X1, y + 3, 3, NOCHE1, op * 0.6)
        for s in segs:
            u = smooth(pr(t, s["ta"], s["tb"]))
            if u <= 0:
                continue
            b = lerp(s["a"], s["b"], u)
            x0, x1 = xm(s["a"]), max(xm(b), xm(s["a"]) + 4)
            if s["lane"] == "ayudantes":
                y, hh = CARRIL["ayudantes"] - 18 + 9 * SUBFILA[s["sub"]], 7
            else:
                y, hh = CARRIL[s["lane"]], ALTO[s["lane"]]
            late = 0.0
            if s.get("id") in resalta:
                late = 0.5 + 0.5 * math.sin(t * 7)
                p.rrect(x0 - 6, y - hh / 2 - 6, x1 + 6, y + hh / 2 + 6, hh / 2 + 6, None, op * late, borde=BLANCO, w=3)
            if s.get("estilo") == "rayado":
                rayado(p, x0, y - hh / 2, x1, y + hh / 2, s["color"], op)
            else:
                p.rrect(x0, y - hh / 2, x1, y + hh / 2, min(hh / 2, (x1 - x0) / 2), s["color"], op)
            if s.get("txt") and u > 0.6 and x1 - x0 > ancho_texto(s["txt"], 17, "bold") + 14:
                p.texto(s["txt"], (x0 + x1) / 2, y + 1, 17, TINTA, "bold", op * smooth(pr(u, 0.6, 1)))
        for (m, ta) in puntos_tu:                                   # tus mensajes
            k = pop(t, ta)
            if k > 0:
                p.circ(xm(m), CARRIL["tu"], 13 * k, LIMA, op)
                icono(p, "chat", xm(m), CARRIL["tu"] - 1, 0.28 * k, TINTA, op)
        if reloj_m is not None and op_reloj > 0.004:                # cursor «ahora»
            x = xm(reloj_m)
            p.linea((x, 878), (x, 1058), 3, BLANCO, op * op_reloj * 0.8)
            pill(p, hhmm(reloj_m), x, 832, 26, BLANCO, TINTA, op * op_reloj, "black", padx=0.45, pady=0.22)
