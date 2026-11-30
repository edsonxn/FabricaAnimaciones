# -*- coding: utf-8 -*-
"""Prueba 3 (30-nov-2026): las 10 ideas de dinamismo, con el acabado de mg_docu. Datos DE EJEMPLO.
17 VS en pantalla dividida · 18 cortina antes/ahora · 19 foto en capas (2.5D) · 20 línea de tiempo que corre ·
21 formas que se transforman · 22 tipografía cinética · 23 anillos de progreso · 24 terminal de bolsa ·
25 plano de la planta desde arriba · 26 mapa de flujos.
    python demo3.py | hoja [n,m] | <n> | unir
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from comun import AQUI, RAIZ, Kit, D  # noqa: F401
from mg_docu import (AMARILLO, ACERO, AZUL_PANEL, BLANCO, CIAN, GRIS, HUESO, NARANJA, ROJO, back, cl, eio, eo, lerp,  # noqa
                     mezcla, seg)

PEG = os.path.join(RAIZ, "videos", "mpm_monster", "pegatinas")
DUR = 7.0
AZUL_RB = (70, 150, 220)
VERDE = (90, 220, 140)
_C = {}


def peg(n):
    return os.path.join(PEG, n + ".png")


def cam_a(px, py, zoom):
    cw, ch = D.W / zoom, D.H / zoom
    cx = cl((px - cw / 2) / max(1e-6, D.W - cw)) if zoom > 1.001 else .5
    cy = cl((py - ch / 2) / max(1e-6, D.H - ch)) if zoom > 1.001 else .5
    return cx, cy


def hud(Hd):
    return Hd.im.convert("RGBa").resize((D.W, D.H), Image.BOX).convert("RGBA")


def sacudida(t, t0, fuerza=10, dur=.35):
    u = seg(t, t0, t0 + dur)
    if u <= 0 or u >= 1:
        return 0.0, 0.0
    k = (1 - u) * fuerza
    return k * math.sin(t * 90), k * math.cos(t * 77)


# =========================================================== 17 · VS en pantalla dividida
FILAS_VS = [("VENTAS 2024 · MIL MDD", 7.5, .4, "{:.1f}"), ("CAFEÍNA · MG POR LATA", 160, 300, "{:.0f}"),
            ("PRECIO EN MÉXICO · $", 35, 45, "{:.0f}")]


def esc_vs(L, t):
    u = eo(seg(t, 0, .6))
    L.poli([(-1100 * (1 - u), 0), (1010 - 1100 * (1 - u), 0), (910 - 1100 * (1 - u), 1080), (-1100 * (1 - u), 1080)], NARANJA, 46)
    L.poli([(1010 + 1100 * (1 - u), 0), (1920 + 1100 * (1 - u), 0), (1920 + 1100 * (1 - u), 1080), (910 + 1100 * (1 - u), 1080)],
           (190, 90, 210), 46)
    if u > .9:
        L.linea([(1010, 0), (910, 1080)], BLANCO, 4, 220, g=True)
    k1, k2 = eo(seg(t, .3, 1.0)), eo(seg(t, .45, 1.15))
    L.pegar(peg("monster_lata"), 470 - 700 * (1 - k1), 430, h=430, giro=-6)
    L.pegar(peg("bang_lata"), 1450 + 700 * (1 - k2), 430, h=430, giro=6)
    L.texto(470, 160, "MONSTER", 64, BLANCO, "mm", 255 * k1)
    L.texto(1450, 160, "BANG", 64, BLANCO, "mm", 255 * k2)
    kv = back(seg(t, 1.1, 1.45), 2.6)
    if kv > .02:
        L.circulo(960, 430, 92 * kv, fill=ACERO, borde=AMARILLO, w=6, g=True)
        L.texto(960, 434, "VS", 84 * kv, AMARILLO)
    for j, (nom, a, b, fmt) in enumerate(FILAS_VS):
        y = 735 + j * 100
        uj = eo(seg(t, 2.0 + j * .5, 2.6 + j * .5))
        if uj <= 0:
            continue
        m = max(a, b)
        L.texto(960, y - 30, nom, 20, HUESO, "mm", 230 * uj, "SemiBold", track=2)
        wa, wb = 560 * a / m * uj, 560 * b / m * uj
        gana_a = a > b if j != 2 else a < b
        L.rect(940 - wa, y - 12, 940, y + 14, 6, fill=NARANJA, a=255 if gana_a else 150, g=gana_a and uj > .95)
        L.rect(980, y - 12, 980 + wb, y + 14, 6, fill=(190, 90, 210), a=150 if gana_a else 255, g=(not gana_a) and uj > .95)
        L.texto(940 - wa - 16, y + 1, fmt.format(a * uj), 34, BLANCO, "rm", 255 * uj)
        L.texto(980 + wb + 16, y + 1, fmt.format(b * uj), 34, BLANCO, "lm", 255 * uj)
    dx, dy = sacudida(t, 1.2, 14)
    return dict(zoom=1.03, cx=.5 + dx / 400, cy=.5 + dy / 300, fuente_txt="PRUEBA 17 · VS en pantalla dividida · datos de ejemplo")


# =========================================================== 18 · cortina antes / ahora
CX0, CY0, CX1, CY1 = 300, 190, 1620, 930


def _lado(L, fondo, lata, nom, anio, tinta, izq):
    L.rect(CX0, CY0, CX1, CY1, 18, fill=fondo)
    for i in range(12):                                    # rayas de fondo
        xa = CX0 + 40 + i * 110
        if xa + 300 > CX1 - 30:
            break
        L.linea([(xa, CY1 - 20), (xa + 300, CY0 + 20)], mezcla(fondo, tinta, .1), 30, 255, puntas=False)
    L.pegar(peg(lata), 960, 540, h=560)
    x, an = (CX0 + 60, "ls") if izq else (CX1 - 60, "rs")
    L.texto(x, CY1 - 110, anio, 96, tinta, an, 230)
    L.texto(x, CY1 - 50, nom, 44, tinta, an, 230)


def esc_cortina(L, t):
    D.kicker(L, 110, 120, "DE HANSEN'S A MONSTER", t, .1)
    ue = eo(seg(t, 0, .6))
    if "cort" not in _C:
        A, B = D.Lienzo(), D.Lienzo()
        _lado(A, (238, 226, 200), "hansens_lata", "HANSEN'S", "1935", (120, 70, 30), True)
        _lado(B, (16, 22, 18), "monster_lata", "MONSTER", "2002", (120, 230, 90), False)
        _C["cort"] = (A.im, B.im)
    A, B = _C["cort"]
    sx = 1620
    for (t0, t1, a, b) in ((.8, 2.1, 1620, 520), (2.5, 3.7, 520, 1400), (4.1, 5.1, 1400, 960)):
        if t >= t0:
            sx = lerp(a, b, eio(seg(t, t0, t1)))
    S = D.S
    capa = A.copy()
    capa.paste(B.crop((int(sx * S), 0, B.width, B.height)), (int(sx * S), 0))
    if ue < 1:
        arr = np.asarray(capa).copy()
        arr[..., 3] = (arr[..., 3] * ue).astype(np.uint8)
        capa = Image.fromarray(arr)
    L.im.alpha_composite(capa)
    if ue > .5 and sx < 1615:
        L.linea([(sx, CY0), (sx, CY1)], BLANCO, 5, 255, g=True, puntas=False)
        L.circulo(sx, 560, 36, fill=BLANCO, g=True)
        L.poli([(sx - 8, 548), (sx - 20, 560), (sx - 8, 572)], ACERO)
        L.poli([(sx + 8, 548), (sx + 20, 560), (sx + 8, 572)], ACERO)
    L.pastilla(CX0 + 90, CY0 + 50, "ANTES", 28, esc=back(seg(t, .5, .9)))
    L.pastilla(CX1 - 90, CY0 + 50, "AHORA", 28, fondo=NARANJA, tinta=BLANCO, esc=back(seg(t, 1.2, 1.6)))
    return dict(zoom=lerp(1.0, 1.04, eio(seg(t, 0, DUR))), fuente_txt="PRUEBA 18 · Cortina antes / ahora · se arrastra entre dos imágenes")


# =========================================================== 19 · foto en capas (2.5D)
def _tarjeta(ruta, borde=18):
    im = D.imagen(ruta).convert("RGBA")
    k = 700 / im.height
    im = im.resize((int(im.width * k), 700), Image.LANCZOS)
    c = Image.new("RGBA", (im.width + 2 * borde, im.height + 2 * borde + 60), (246, 244, 236, 255))
    c.alpha_composite(im, (borde, borde))
    return c


def esc_capas(L, t):
    u = eio(seg(t, 0, DUR))
    if "fondo19" not in _C:
        f = D.imagen(peg("corona_sede")).convert("RGB").resize((1150, 830), Image.LANCZOS).filter(ImageFilter.GaussianBlur(6))
        arr = (np.asarray(f).astype(np.float32) * np.array((.3, .38, .5))).clip(0, 255).astype(np.uint8)
        _C["fondo19"] = Image.fromarray(arr).convert("RGBA")
        _C["tarj19"] = _tarjeta(peg("rodney_sacks"))
    L.pegar(_C["fondo19"], 960 - 90 * u, 540, cubrir=(2160, 1220), a=eo(seg(t, 0, .6)))
    k = eo(seg(t, .3, 1.1))
    L.pegar(_C["tarj19"], 1240 - 260 * u + 300 * (1 - k), 520, h=600, giro=-4, a=k)
    L.pastilla(1240 - 260 * u, 880, "RODNEY SACKS · DIRECTOR", 30, esc=back(seg(t, 1.6, 2.0)))
    kl = eo(seg(t, .8, 1.6))
    L.pegar(peg("monster_lata"), 440 - 300 * u - 400 * (1 - kl), 640, h=820, giro=9, a=kl)
    D.palabras(L, 140, 200, "EL HOMBRE DETRÁS DE LA LATA", 54, t, 2.2, ancla="l")
    return dict(zoom=lerp(1.0, 1.08, u), cx=.55, fuente_txt="PRUEBA 19 · Foto en capas · cada capa se mueve a su velocidad (2.5D)")


# =========================================================== 20 · línea de tiempo que corre
HITOS = [(1935, "HANSEN'S VENDE JUGOS", "hansens_lata"), (1990, "SACKS Y SCHLOSBERG LA COMPRAN", "rodney_sacks"),
         (2002, "NACE MONSTER", "monster_lata"), (2012, "LLEGA MONSTER ULTRA", "monster_ultra"),
         (2015, "ENTRA COCA-COLA", "tccc_logo"), (2024, "7,500 MILLONES DE DÓLARES", None)]
PASO_T = 430


def esc_tiempo(L, t):
    off = lerp(-560, (len(HITOS) - 1) * PASO_T + 400 - 960, eio(seg(t, .5, 6.3)))
    y = 560
    L.linea([(0, y), (1920, y)], CIAN, 3, 150 * eo(seg(t, 0, .5)), puntas=False)
    for xx in np.arange(-(off % 43), 1920, 43):
        L.linea([(xx, y - 6), (xx, y + 6)], CIAN, 1.5, 90, puntas=False)
    for i, (anio, txt, img) in enumerate(HITOS):
        xs = 400 + i * PASO_T - off
        if xs < -300 or xs > 2200:
            continue
        a = cl((1180 - xs) / 220)
        k = back(a)
        arriba = i % 2 == 0
        L.circulo(xs, y, 14 + 4 * k, fill=NARANJA if a > .5 else AZUL_PANEL, borde=BLANCO, w=3, g=a > .5)
        if k <= .03:
            continue
        yc = y - 250 if arriba else y + 250
        L.linea([(xs, y + (-18 if arriba else 18)), (xs, yc + (110 if arriba else -110) * k)], CIAN, 2, 200 * cl(k))
        L.rect(xs - 170 * k, yc - 110 * k, xs + 170 * k, yc + 110 * k, 16, fill=AZUL_PANEL, borde=CIAN, w=1.5, ab=120)
        if k > .5:
            if img:
                L.pegar(peg(img), xs - 95, yc, h=170 * k, w=120)
                L.texto(xs + 70, yc - 40, str(anio), 46, AMARILLO, "mm", 255 * cl(k))
                pal = txt.split(" ")
                mit = (len(pal) + 1) // 2
                L.texto(xs + 70, yc + 14, " ".join(pal[:mit]), 21, BLANCO, "mm", 255 * cl(k), "SemiBold")
                L.texto(xs + 70, yc + 42, " ".join(pal[mit:]), 21, BLANCO, "mm", 255 * cl(k), "SemiBold")
            else:
                L.texto(xs, yc - 40, str(anio), 46, AMARILLO, "mm", 255 * cl(k))
                L.texto(xs, yc + 20, "7,500 MDD", 52, NARANJA, "mm", 255 * cl(k), g=True)
                L.texto(xs, yc + 66, "EN VENTAS", 20, HUESO, "mm", 255 * cl(k), "SemiBold")
    Hd = D.Lienzo()
    Hd.linea([(960, 330), (960, 790)], BLANCO, 2, 70, puntas=False)
    Hd.poli([(948, 322), (972, 322), (960, 338)], BLANCO, 200)
    anio = lerp(1935, 2024, cl((off + 560) / ((len(HITOS) - 1) * PASO_T)))
    Hd.texto(1850, 1000, f"{int(anio)}", 150, BLANCO, "rs", 70)
    D.kicker(Hd, 110, 120, "90 AÑOS EN 6 SEGUNDOS", t, .1)
    return dict(zoom=1.0, encima=hud(Hd), fuente_txt="PRUEBA 20 · Línea de tiempo que corre · la cámara viaja por los años")


# =========================================================== 21 · formas que se transforman
def _formas():
    if "formas" not in _C:
        cx, cy = 960, 500
        camion = [(-270, -130), (70, -130), (70, -60), (170, -60), (250, 20), (250, 130), (-270, 130)]
        casa = [(-210, 150), (-210, -40), (0, -210), (210, -40), (210, 150)]
        _C["formas"] = [D.remuestrear(D.rect_redondo(cx, cy, 210, 400, 34)),
                        D.remuestrear(D.rect_redondo(cx, cy, 540, 250, 20)),
                        D.remuestrear([(cx + x, cy + y) for x, y in camion]),
                        D.remuestrear([(cx + x, cy + y) for x, y in casa]),
                        D.remuestrear(D.circulo_pts(cx, cy, 200, 120))]
    return _C["formas"]


NOMBRES_F = ["LA LATA", "EL DINERO", "EL CAMIÓN", "LA TIENDA", "LA GANANCIA"]


def _detalle(L, i, a):
    if a <= .02:
        return
    cx, cy = 960, 500
    if i == 0:
        for yy in (cy - 150, cy + 150):
            L.linea([(cx - 95, yy), (cx + 95, yy)], ACERO, 6, a, puntas=False)
        L.texto(cx, cy, "M", 150, ACERO, "mm", a)
    elif i == 1:
        L.rect(cx - 240, cy - 100, cx + 240, cy + 100, 10, borde=ACERO, w=5, a=a)
        L.circulo(cx, cy, 70, borde=ACERO, w=6, a=a)
        L.texto(cx, cy + 4, "$", 90, ACERO, "mm", a)
    elif i == 2:
        for x in (-170, 140):
            L.circulo(cx + x, cy + 140, 50, fill=ACERO, a=a)
            L.circulo(cx + x, cy + 140, 20, fill=HUESO, a=a)
        L.rect(cx + 100, cy - 40, cx + 170, cy + 10, 6, fill=ACERO, a=a)
    elif i == 3:
        L.rect(cx - 50, cy + 30, cx + 50, cy + 150, 6, fill=ACERO, a=a)
        L.rect(cx - 170, cy - 20, cx - 90, cy + 50, 6, fill=ACERO, a=a)
        L.rect(cx + 90, cy - 20, cx + 170, cy + 50, 6, fill=ACERO, a=a)
    else:
        L.circulo(cx, cy, 160, borde=ACERO, w=6, a=a)
        L.texto(cx, cy + 6, "$", 210, ACERO, "mm", a)


def esc_morph(L, t):
    D.kicker(L, 110, 120, "EL VIAJE DE TU DINERO", t, .1)
    F = _formas()
    ciclo = 1.3
    p = cl((t - .4) / ciclo)
    i = min(4, int(p * 0 + (t - .4) // ciclo)) if t > .4 else 0
    i = max(0, min(4, i))
    loc = ((t - .4) % ciclo) / ciclo if t > .4 else 0
    if i < 4 and loc > .55:
        u = eio((loc - .55) / .45)
        forma = D.transformar(F[i], F[i + 1], u)
        det_a, det_b = 255 * (1 - cl(u * 3)), 255 * cl(u * 3 - 2)
    else:
        u, forma, det_a, det_b = 0, F[i], 255, 0
    ent = back(seg(t, 0, .5))
    forma = [(960 + (x - 960) * ent, 500 + (y - 500) * ent) for x, y in forma]
    L.poli(forma, NARANJA)
    L.linea(forma + [forma[0]], AMARILLO, 4, 255, g=True, puntas=False)
    if ent > .95:
        _detalle(L, i, det_a)
        if i < 4:
            _detalle(L, i + 1, det_b)
    for j, nom in enumerate(NOMBRES_F):
        actual = j == (i + 1 if u > .5 else i)
        L.circulo(760 + j * 100, 900, 12 if actual else 8, fill=AMARILLO if actual else GRIS, g=actual)
        if j < 4:
            L.linea([(774 + j * 100, 900), (846 + j * 100, 900)], GRIS, 2, 120, puntas=False)
    nom = NOMBRES_F[i + 1 if u > .5 else i]
    L.texto(960, 800, nom, 64, BLANCO, "mm", 255 * ent)
    return dict(zoom=lerp(1.0, 1.05, eio(seg(t, 0, DUR))), fuente_txt="PRUEBA 21 · Formas que se transforman · un objeto se vuelve el siguiente")


# =========================================================== 22 · tipografía cinética
def golpe(L, x, y, s, tam, t, t0, col=BLANCO, g=False, ancla="mm", a=1.0):
    u = seg(t, t0, t0 + .28)
    if u <= 0:
        return
    k = lerp(2.4, 1.0, eo(u))
    L.texto(x, y, s, tam * k, col, ancla, 255 * cl(u * 2.5) * a, g=g)


def esc_cinetica(L, t):
    sale = eio(seg(t, 3.5, 4.1))
    dy = -260 * sale
    a1 = 1 - sale
    if a1 > 0:
        ws = [("CADA", HUESO), ("SEGUNDO", BLANCO), ("SE VENDEN", HUESO)]
        an = [L.medir(w_, 64)[0] for w_, _ in ws]
        x = 960 - (sum(an) + 40 * 2) / 2
        for j, ((w_, col), aw) in enumerate(zip(ws, an)):
            golpe(L, x + aw / 2, 300 + dy, w_, 64, t, .2 + j * .25, col, a=a1)
            x += aw + 40
        if t > 1.1:
            n = int(190 * eo(seg(t, 1.1, 2.3)))
            golpe(L, 960, 580 + dy, f"{n}", 330, t, 1.1, AMARILLO, g=True, a=a1)
        golpe(L, 960, 800 + dy, "LATAS", 120, t, 2.4, NARANJA, g=True, a=a1)
        if t > 2.7:
            w = 520 * eo(seg(t, 2.7, 3.1))
            L.rect(960 - w / 2, 868 + dy, 960 + w / 2, 880 + dy, 6, fill=NARANJA, a=255 * a1, g=True)
    if t > 3.8:
        golpe(L, 960, 330, "AL DÍA SON", 64, t, 3.9, HUESO)
        txt = "16 MILLONES"
        f_w = [L.medir(ch, 190)[0] if ch != " " else 50 for ch in txt]
        x = 960 - sum(f_w) / 2
        for j, (ch, w) in enumerate(zip(txt, f_w)):
            u = back(seg(t, 4.3 + j * .06, 4.75 + j * .06))
            if u > 0:
                L.texto(x + w / 2, 560 - (1 - u) * 260, ch, 190, BLANCO, "mm", 255 * cl(u * 2))
            x += w
        golpe(L, 960, 760, "DE LATAS", 90, t, 5.3, NARANJA, g=True)
    dx, dy2 = sacudida(t, 1.15, 12)
    ex, ey = sacudida(t, 5.35, 8)
    return dict(zoom=1.04, cx=.5 + (dx + ex) / 400, cy=.5 + (dy2 + ey) / 300,
                fuente_txt="PRUEBA 22 · Tipografía cinética · las palabras golpean al ritmo de la voz · datos de ejemplo")


# =========================================================== 23 · anillos de progreso
ANILLOS = [("CAFEÍNA", 160, 400, "mg", CIAN), ("AZÚCAR", 54, 50, "g", NARANJA), ("CALORÍAS", 210, 2000, "kcal", AMARILLO)]


def esc_anillos(L, t):
    D.palabras(L, 960, 170, "UNA LATA GRANDE CONTRA TU LÍMITE DEL DÍA", 52, t, .1)
    for j, (nom, v, lim, uni, col) in enumerate(ANILLOS):
        cx, cy, r = 420 + j * 540, 560, 175
        k = back(seg(t, .4 + j * .15, .9 + j * .15))
        if k <= .02:
            continue
        rr = r * k
        L.circulo(cx, cy, rr, borde=(40, 66, 96), w=34)
        p = v / lim * eio(seg(t, 1.2 + j * .5, 3.2 + j * .5))
        L.arco(cx, cy, rr, -90, -90 + 360 * min(1, p), col, 34, g=True)
        if p > 1:
            L.arco(cx, cy, rr, -90, -90 + 360 * (p - 1), ROJO, 34, g=True)
            L.circulo(cx + rr * math.cos(math.radians(-90 + 360 * (p - 1))), cy + rr * math.sin(math.radians(-90 + 360 * (p - 1))),
                      20, fill=ROJO, g=True)
        L.texto(cx, cy - 10, f"{p * 100:.0f}%", 84 * k, BLANCO)
        L.texto(cx, cy + 56, f"{v * min(1, p / max(1e-6, v / lim)):.0f} {uni} de {lim}", 22 * k, HUESO, "mm", 255, "SemiBold")
        L.texto(cx, cy + r + 70, nom, 40, col, "mm", 255 * cl(k))
    pulso = seg(t, 5.0, 5.4)
    if pulso > 0:
        L.circulo(960, 560, 175 + 40 * pulso, borde=ROJO, w=4, a=255 * (1 - pulso))
        L.pastilla(960, 330, "SE PASA DEL LÍMITE", 30, fondo=ROJO, tinta=BLANCO, esc=back(seg(t, 5.1, 5.5)))
    return dict(zoom=lerp(1.0, 1.04, eio(seg(t, 0, DUR))), fuente_txt="PRUEBA 23 · Anillos de progreso · datos de ejemplo")


# =========================================================== 24 · terminal de bolsa
def _velas():
    if "velas" not in _C:
        rng = np.random.default_rng(11)
        p, out = 20.0, []
        for i in range(70):
            o = p
            c = max(5, o * (1 + rng.normal(.012, .045)))
            h, l = max(o, c) * (1 + abs(rng.normal(0, .02))), min(o, c) * (1 - abs(rng.normal(0, .02)))
            out.append((o, h, l, c, rng.uniform(.3, 1)))
            p = c
        _C["velas"] = out
    return _C["velas"]


def esc_bolsa(L, t):
    V = _velas()
    up = eo(seg(t, 0, .5))
    X0, X1, Y0, Y1 = 150, 1770, 180, 900
    L.rect(X0, Y0, X1, Y1, 16, fill=(8, 18, 30), borde=CIAN, w=1.5, a=240 * up, ab=110 * up)
    L.rect(X0, Y0, X1, Y0 + 70, 16, fill=(14, 32, 52), a=255 * up)
    n = int(1 + 69 * eio(seg(t, .5, 5.2)))
    vis = V[:n]
    hi = max(v[1] for v in vis) * 1.08
    lo = min(v[2] for v in V[:max(1, n)]) * .9
    _C["esc"] = _C.get("esc", hi) if t > .05 else hi
    gx0, gx1, gy0, gy1 = X0 + 40, X1 - 160, Y0 + 100, Y1 - 120
    for q in range(5):
        yy = gy0 + q * (gy1 - gy0) / 4
        L.linea([(gx0, yy), (gx1, yy)], CIAN, 1, 30, puntas=False)
        L.texto(gx1 + 20, yy, f"{lerp(hi, lo, q / 4):.0f}", 20, GRIS, "lm", 220, "SemiBold")

    def Y(v):
        return gy1 - (v - lo) / (hi - lo) * (gy1 - gy0)
    paso = (gx1 - gx0) / 70
    for i, (o, h, l, c, vol) in enumerate(vis):
        x = gx0 + (i + .5) * paso
        col = VERDE if c >= o else ROJO
        L.linea([(x, Y(h)), (x, Y(l))], col, 2, 230, puntas=False)
        L.rect(x - paso * .32, min(Y(o), Y(c)), x + paso * .32, max(Y(o), Y(c)) + 1, 2, fill=col)
        L.rect(x - paso * .32, Y1 - 30 - 60 * vol, x + paso * .32, Y1 - 30, 1, fill=col, a=90)
    c = vis[-1][3]
    L.discontinua([(gx0, Y(c)), (gx1, Y(c))], AMARILLO, 1.5, 200, tramo=8, hueco=6)
    L.pastilla(gx1 + 70, Y(c), f"{c:.1f}", 22, ancla="m")
    L.texto(X0 + 30, Y0 + 36, "MNST · NASDAQ", 30, BLANCO, "lm", 255 * up)
    ch = (c / V[0][0] - 1) * 100
    L.texto(X0 + 330, Y0 + 36, f"{c:,.2f}", 30, AMARILLO, "lm", 255 * up)
    L.texto(X0 + 500, Y0 + 36, f"+{ch:,.0f}%", 30, VERDE, "lm", 255 * up)
    L.circulo(X1 - 40, Y0 + 36, 8, fill=ROJO if int(t * 2) % 2 else (90, 30, 30))
    L.texto(X1 - 56, Y0 + 36, "EN VIVO", 18, HUESO, "rm", 255 * up, "SemiBold", track=2)
    ka = back(seg(t, 5.4, 5.9))
    if ka > .05:
        x = gx0 + (69.5) * paso
        L.linea([(x, Y(c) - 14), (x - 160, Y(c) + 140)], AMARILLO, 3)
        L.pastilla(x - 160, Y(c) + 170, "MÁXIMO HISTÓRICO", 34, esc=ka)
    # cinta de cotizaciones abajo
    Hd = D.Lienzo()
    Hd.rect(0, 960, 1920, 1010, 0, fill=(10, 22, 36), a=240)
    cinta = "   MNST +2.4%   KO +0.3%   PEP -0.8%   CELH +5.1%   KDP +0.6%   RBULL (PRIVADA)   " * 3
    Hd.texto(1920 - (t * 160) % 1500, 986, cinta, 24, HUESO, "lm", 230, "SemiBold")
    return dict(zoom=lerp(1.0, 1.05, eio(seg(t, 0, DUR))), encima=hud(Hd),
                fuente_txt="PRUEBA 24 · Terminal de bolsa · velas que se van formando · datos de ejemplo")


# =========================================================== 25 · plano de la planta desde arriba
RUTA_P = [(330, 400), (640, 400), (760, 290), (880, 400), (1090, 400), (1170, 400), (1520, 400), (1640, 400), (1640, 720),
          (1560, 720), (720, 720)]
ZONAS = [("RECIBO DE LATAS", 220, 300, 470, 500), ("TAPADORA", 1010, 340, 1120, 460), ("PASTEURIZADOR", 1170, 320, 1520, 480),
         ("EMPAQUE", 1260, 630, 1560, 820), ("BODEGA", 260, 600, 720, 860)]


def esc_plano(L, t):
    up = eo(seg(t, 0, .8))
    L.rect(180, 220, 1740, 900, 4, borde=HUESO, w=6, a=230 * up)
    for x in np.arange(180, 1740, 60):
        L.linea([(x, 220), (x, 900)], CIAN, 1, 18 * up, puntas=False)
    for i, (nom, x0, y0, x1, y1) in enumerate(ZONAS):
        k = eo(seg(t, .3 + i * .12, .8 + i * .12))
        L.rect(x0, y0, x1, y1, 8, fill=AZUL_PANEL, a=200 * k)
        L.discontinua([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], CIAN, 2, 200 * k, tramo=10, hueco=7)
        L.texto((x0 + x1) / 2, y0 + 22, nom, 18, HUESO, "mm", 255 * k, "SemiBold", track=2)
    for q in range(6):                                  # tarimas en bodega
        L.rect(300 + q * 66, 760, 352 + q * 66, 830, 4, fill=(120, 90, 60), a=230 * eo(seg(t, 1.2, 1.6)))
    for q in range(6):                                  # ondas del pasteurizador
        xs = np.linspace(1190, 1500, 40)
        L.linea([(x, 360 + q * 18 + 5 * math.sin(x / 20 - t * 4)) for x in xs], CIAN, 1.5, 90, puntas=False)
    # banda (vista de arriba)
    ub = eo(seg(t, .8, 1.8))
    tr = D.parcial(RUTA_P, ub)
    L.linea(tr, (26, 36, 48), 26, 255, puntas=False)
    L.discontinua(tr, (70, 90, 112), 2, 255, tramo=6, hueco=14, off=-t * 120)
    # llenadora giratoria
    kf = back(seg(t, .9, 1.4))
    ang = t * 2.2
    L.circulo(760, 400, 120 * kf, fill=(30, 48, 70), borde=CIAN, w=3)
    for j in range(16):
        a = ang + j * math.pi / 8
        L.circulo(760 + 95 * kf * math.cos(a), 400 + 95 * kf * math.sin(a), 12 * kf, fill=NARANJA if math.sin(a) > -.2 else GRIS)
    L.texto(760, 400, "LLENADORA", 18 * kf, HUESO, "mm", 255, "SemiBold")
    # latas en movimiento
    if ub >= 1:
        largo = D._largos(RUTA_P)[-1]
        for q in range(60):
            u = ((q * 52 + t * 190) % largo) / largo
            x, y = D.punto_en(RUTA_P, u)
            llena = u > .3
            L.circulo(x, y, 9, fill=NARANJA if llena else None, borde=BLANCO if not llena else AMARILLO, w=2)
    Hd = D.Lienzo()
    D.kicker(Hd, 110, 120, "PLANO DE LA PLANTA · ESQUEMA", t, .1)
    D.contador_piezas(Hd, 1800, 940, 2000 * max(0, t - 1.8) / 60 * 60, "LATAS", a=255 * eo(seg(t, 1.6, 2.0)))
    z = eio(seg(t, 2.6, 4.0)) * (1 - eio(seg(t, 5.2, 6.4)))
    zoom = 1 + .7 * z
    cx, cy = cam_a(lerp(960, 820, z), lerp(560, 400, z), zoom)
    return dict(zoom=zoom, cx=cx, cy=cy, encima=hud(Hd), fuente_txt="PRUEBA 25 · Plano de la planta desde arriba · el producto corre por la banda")


# =========================================================== 26 · mapa de flujos
PF = D.Proy(23.8, -102.2, 40, 900, 570)
PLANTAS = [("MONTERREY", 25.67, -100.31), ("TOLUCA", 19.28, -99.66), ("GUADALAJARA", 20.67, -103.35)]


def _base_flujos():
    if "flujos" not in _C:
        B = D.Lienzo()
        dest = []
        for nom, rings in D.estados_mx():
            for r in rings:
                pp = PF.anillo(r)
                if len(pp) > 2:
                    B.poli(pp, AZUL_PANEL, 245)
                    B.linea(pp + [pp[0]], CIAN, 1.2, 70, puntas=False)
            big = max(rings, key=len)
            dest.append((float(np.mean([p[1] for p in big])), float(np.mean([p[0] for p in big]))))
        rutas = []
        for la, lo in dest:
            j = min(range(3), key=lambda q: (PLANTAS[q][1] - la) ** 2 + (PLANTAS[q][2] - lo) ** 2)
            a, b = PF(PLANTAS[j][1], PLANTAS[j][2]), PF(la, lo)
            if math.hypot(b[0] - a[0], b[1] - a[1]) < 30:
                continue
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            nx, ny = -(b[1] - a[1]) * .25, (b[0] - a[0]) * .25
            rutas.append(D.cuadratica(a, (mx + nx, my + ny), b, 40))
        _C["flujos"] = (B.im, rutas)
    return _C["flujos"]


def esc_flujos(L, t):
    base, rutas = _base_flujos()
    ub = eo(seg(t, 0, .6))
    if ub < 1:
        arr = np.asarray(base).copy()
        arr[..., 3] = (arr[..., 3] * ub).astype(np.uint8)
        L.im.alpha_composite(Image.fromarray(arr))
    else:
        L.im.alpha_composite(base)
    ur = eio(seg(t, .9, 2.2))
    for i, r in enumerate(rutas):
        L.linea(D.parcial(r, ur), CIAN, 1.5, 70, puntas=False)
        if ur >= 1:
            for q in range(3):
                for cola in range(4):
                    u = ((t - 2.2) * .45 + q / 3 + i * .137 - cola * .012) % 1
                    x, y = D.punto_en(r, u)
                    L.circulo(x, y, 4.5 - cola, fill=AMARILLO if cola == 0 else NARANJA, a=255 - cola * 55)
            x, y = r[-1]
            L.circulo(x, y, 4 + 2 * math.sin(t * 5 + i), fill=BLANCO, a=200)
    for j, (nom, la, lo) in enumerate(PLANTAS):
        x, y = PF(la, lo)
        k = back(seg(t, .4 + j * .15, .8 + j * .15))
        pul = (t * 1.2 + j * .3) % 1
        L.circulo(x, y, 18 + 30 * pul, borde=NARANJA, w=3, a=200 * (1 - pul) * cl(k))
        L.circulo(x, y, 16 * k, fill=NARANJA, g=True)
        D.icono(L, "fabrica", x, y, 22 * k, col=BLANCO)
        L.pastilla(x + (30 if j != 2 else -30), y - 34, nom, 22, ancla="l" if j != 2 else "r", esc=back(seg(t, .7 + j * .15, 1.1 + j * .15)))
    Hd = D.Lienzo()
    D.kicker(Hd, 110, 120, "ASÍ SE REPARTE CADA DÍA", t, .1)
    D.contador_piezas(Hd, 1800, 900, 1400 * eo(seg(t, 2.2, 6.8)), "CAMIONES HOY", a=255 * eo(seg(t, 2.0, 2.4)))
    return dict(zoom=lerp(1.0, 1.06, eio(seg(t, 0, DUR))), encima=hud(Hd),
                fuente_txt="PRUEBA 26 · Mapa de flujos · cientos de envíos a la vez · datos de ejemplo")


ESCENAS = [esc_vs, esc_cortina, esc_capas, esc_tiempo, esc_morph, esc_cinetica, esc_anillos, esc_bolsa, esc_plano, esc_flujos]
TRANS = ["smoothleft", "wiperight", "zoomin", "slideup", "circleopen", "smoothdown", "radial", "smoothleft", "fadeblack"]
KIT = Kit("demo3", ESCENAS, TRANS, dur=DUR)

if __name__ == "__main__":
    KIT.main(sys.argv)
