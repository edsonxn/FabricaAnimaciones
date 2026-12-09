# -*- coding: utf-8 -*-
"""Oro al 60 v2 · PARTE A (0-832,5 s: gancho, regla, p15-p7 (SIN Overgear)). Plan: PLAN_EFECTOS_V2.md §7. Solo este archivo; lo importa efectos.py.
Atlas al ~30 % (9-dic): en si_no() van las tomas que SÍ se harán (gancho, regla, p14, p13, p12, p11, p8); p15 ya existe (nada encima).
Sin Atlas (relleno normal sobre el clip real): p13b 295,3-320,3 · p10 572,5-610,5 · p9 637,5-679,5 · p7 780-812.
Zona de la barra (x 0-700, y 0-130) libre desde 122,5 s. Todos los tiempos = segundos ABSOLUTOS medidos con _trabajo/anc.py."""
import math
import os

from PIL import Image, ImageDraw

import mg_atlas as A
from fx_comun import *  # noqa: F401,F403

ROJO_PNJ, VERDE_PNJ, AMAR_PNJ = (255, 48, 32), (64, 255, 64), (255, 255, 0)
BL, GR, AM, VE, RO, CI = (240, 236, 226), (170, 170, 170), (255, 209, 0), (30, 255, 0), (235, 45, 40), (120, 205, 255)
S_VERDE, S_GRIS, S_ORO = (36, 132, 48), (96, 96, 100), (176, 128, 30)
TINTA = (58, 36, 18)


def _id(nombre):
    return [k for k, v in QUIEN.items() if v == nombre][0]


def _img(src):
    """ícono de Wowhead (nombre), ruta de imagen o PIL → PIL RGBA."""
    if src is None or isinstance(src, Image.Image):
        return src
    if os.path.exists(str(src)):
        return Image.open(src).convert("RGBA")
    return pil(src)


# ------------------------------------------------------------------ atajos de piezas Atlas (tiempos ABSOLUTOS en `en`)
def pz(en, dur, pieza, _etq, **kw):
    """como pz() de fx_comun, pero deja libre el kw `nombre` de la pieza (tooltip, carta, medallón, placa…)."""
    import cv2 as _cv2
    import numpy as _np

    def fn(dt, du, m):
        im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        pieza(im, dt, dur=du, **kw)
        return _cv2.cvtColor(_np.array(im), _cv2.COLOR_RGBA2BGRA)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=.5, y=.5, sale=.01, nombre="atlas " + _etq, ver=1.0)


def dato(en, ico_, texto, xy, dur=3.0, lado="der", tam=78):
    return pz(en, dur, A.icono_dato, "dato " + texto, xy=xy, icono=_img(ico_), texto=texto, tam=tam, lado=lado)


def sello(en, texto, xy, dur=2.6, color=(178, 30, 24), giro=-10, tam=1.0):
    return pz(en, dur, A.sello, "sello " + texto, xy=xy, texto=texto, color=color, giro=giro, tam=tam)


def tip(en, ico_, nombre, lineas, x=1150, y=280, dur=4.5, calidad=(255, 255, 255)):
    return pz(en, dur, A.tooltip, "tooltip " + nombre, x=x, y=y, icono_img=_img(ico_), nombre=nombre, lineas=lineas,
               calidad=calidad)


def veredicto(en, texto, xy, dur=3.0):
    return pz(en, dur, A.placa_veredicto, "veredicto " + texto, xy=xy, texto=texto)


def placa(en, nombre, xy, sub="", dur=3.0, color=VERDE_PNJ):
    return pz(en, dur, A.placa_nombre, "placa " + nombre, xy=xy, nombre=nombre, sub=sub, color=color)


def zona(en, titulo, etiqueta, xy, dur=4.0, lado="arriba"):
    return pz(en, dur, A.rotulo_zona, "zona " + titulo, xy=xy, titulo=titulo, etiqueta=etiqueta, lado=lado)


# ------------------------------------------------------------------ MG propias de este video (dib(im, dt, du, m), m relativas)
def _fila_ico(src, lado):
    if isinstance(src, tuple) and src and src[0] == "color":      # gema de color (leyenda del mapa)
        g = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
        d = ImageDraw.Draw(g)
        c = src[1]
        d.ellipse((2, 2, lado - 3, lado - 3), fill=c + (255,), outline=(30, 20, 10, 255), width=3)
        d.ellipse((lado * .22, lado * .16, lado * .52, lado * .42), fill=(255, 255, 255, 110))
        return g
    im = _img(src)
    if im is None:
        return None
    im = im.copy()
    im.thumbnail((lado, lado), Image.LANCZOS)
    m = Image.new("RGBA", (lado + 6, lado + 6), (20, 16, 12, 255))
    m.alpha_composite(im, (3 + (lado - im.width) // 2, 3 + (lado - im.height) // 2))
    ImageDraw.Draw(m).rectangle((0, 0, lado + 5, lado + 5), outline=A.ORO + (255,), width=2)
    return m


def panel(titulo, filas, x, y, ancho=640, fondo="placa", alto_fila=70, sellos=(), borde=A.ORO):
    """Panel con título que aparece en t=0 y una FILA por marca: filas = [(ícono|("color",rgb)|ruta|None, texto, color,
    extras=[íconos], dt_extras)], fila k en m[k]; sellos = [(texto, i_marca, color, fila)] que se estampan sobre su fila."""
    fT, fR = A.fuente("cinzel", 30, "Black"), A.fuente("friz", 26)
    ih = alto_fila - 14
    h = 78 + len(filas) * alto_fila + 16
    if fondo == "pergamino":
        base = A.pergamino(ancho, h, 7)
        ctit, ctx = TINTA, None
    else:
        base = A.placa(ancho, h, borde=borde, op=226)
        ctit, ctx = (252, 240, 214), None
    d = ImageDraw.Draw(base)
    d.text(((ancho - A.texto_ancho(fT, titulo)) / 2, 18), titulo, font=fT, fill=ctit + (255,))
    d.line((30, 64, ancho - 30, 64), fill=(A.ORO if fondo == "placa" else (120, 80, 40)) + (200,), width=2)
    icos = [_fila_ico(f[0], ih) if f[0] is not None else None for f in filas]
    extras = [[_fila_ico(e, 46) for e in (f[3] if len(f) > 3 else [])] for f in filas]

    def dib(im, dt, du, m):
        a = A.env(dt, du, .35, .35)
        if a <= 0:
            return
        c = base.copy()
        dc = ImageDraw.Draw(c)
        for k, f in enumerate(filas):
            tk = m[k] if k < len(m) else .4 + k
            u = dt - tk
            if u < 0:
                continue
            kk = A.suave(u / .3)
            yy = 78 + k * alto_fila
            xx = 26 + (1 - kk) * 24
            col = f[2] if fondo == "placa" else TINTA
            if icos[k] is not None:
                ic = icos[k].copy()
                ic.putalpha(ic.getchannel("A").point(lambda v: int(v * kk)))
                c.alpha_composite(ic, (int(xx), int(yy + (alto_fila - ic.height) / 2 - 4)))
                tx = xx + ih + 22
            else:
                tx = xx
            dc.text((tx, yy + alto_fila / 2 - 20), f[1], font=fR, fill=col + (int(255 * kk),),
                    stroke_width=2 if fondo == "placa" else 0, stroke_fill=(0, 0, 0, int(200 * kk)))
            if extras[k]:
                te = tk + (f[4] if len(f) > 4 else 1.0)
                if dt >= te:
                    ke = A.rebote((dt - te) / .3)
                    ex0 = tx + A.texto_ancho(fR, f[1]) + 20
                    for j, e in enumerate(extras[k]):
                        if dt - te < j * .12:
                            continue
                        es = e.resize((max(1, int(e.width * ke)), max(1, int(e.height * ke))))
                        c.alpha_composite(es, (int(ex0 + j * 56 + (e.width - es.width) / 2), int(yy + (alto_fila - es.height) / 2 - 4)))
        s, mg_ = A.sombra(c, 9, .55)
        A.pegar(im, s, x - mg_, y - mg_ + (1 - A.suave(dt / .35)) * 18, a)
        for texto, i_m, color, fila in sellos:
            if i_m < len(m) and dt >= m[i_m]:
                A.sello(im, dt - m[i_m], (x + ancho * .84, y + 78 + fila * alto_fila + alto_fila / 2), texto,
                        dur=du - m[i_m], color=color, giro=-8, tam=.62)
    return dib


def barras(titulo, filas, x, y, ancho=780, escala=60.0):
    """Barras de oro por hora: filas = [(etiqueta, lo|None, hi, texto, color)], fila k en m[k]; lo=None = sin barra (solo texto).
    La barra pinta el RANGO lo-hi sobre 0..escala y crece en 0,6 s."""
    fT, fE, fV = A.fuente("cinzel", 30, "Black"), A.fuente("friz", 24), A.fuente("cinzel", 26, "Black")
    fila_h = 84
    h = 80 + len(filas) * fila_h + 14
    base = A.placa(ancho, h, op=226)
    ImageDraw.Draw(base).text(((ancho - A.texto_ancho(fT, titulo)) / 2, 18), titulo, font=fT, fill=(252, 240, 214, 255))
    x0b, x1b = 30, ancho - 30

    def dib(im, dt, du, m):
        a = A.env(dt, du, .35, .35)
        if a <= 0:
            return
        c = base.copy()
        d = ImageDraw.Draw(c)
        for k, (et, lo, hi, tx, col) in enumerate(filas):
            u = dt - (m[k] if k < len(m) else .4 + k)
            if u < 0:
                continue
            kk = A.suave(u / .3)
            yy = 74 + k * fila_h
            d.text((x0b, yy), et, font=fE, fill=(230, 220, 200, int(255 * kk)))
            yb = yy + 36
            d.rounded_rectangle((x0b, yb, x1b, yb + 26), radius=8, fill=(14, 10, 8, int(220 * kk)), outline=(90, 70, 40, int(255 * kk)))
            if lo is None:
                d.text((x0b + 14, yb - 2), tx, font=fV, fill=col + (int(255 * kk),))
                continue
            g = A.suave(u / .6)
            xa = x0b + (x1b - x0b) * lo / escala
            xb = x0b + (x1b - x0b) * (lo + (hi - lo) * g) / escala
            if lo > 0:
                d.rounded_rectangle((x0b, yb + 9, xa, yb + 17), radius=4, fill=col + (int(70 * kk),))
            d.rounded_rectangle((xa, yb, max(xa + 10, xb), yb + 26), radius=8, fill=col + (int(255 * kk),))
            tw = A.texto_ancho(fV, tx)
            xt = min(max(xb + 12, x0b), x1b - tw)
            ytx = yb - 36 if xt < x0b + A.texto_ancho(fE, et) + 20 and xb + 12 + tw > x1b else yb - 34
            d.text((xt, ytx), tx, font=fV, fill=col + (int(255 * kk * g),), stroke_width=2, stroke_fill=(0, 0, 0, int(220 * kk)))
        s, mg_ = A.sombra(c, 9, .55)
        A.pegar(im, s, x - mg_, y - mg_ + (1 - A.suave(dt / .35)) * 18, a)
    return dib


def columnas(titulo, cols, cx, base_y, alto_max=420, sep=330):
    """Columnas de monedas que se apilan: cols = [(etiqueta, fracción 0-1, texto, color)], columna k en m[k]."""
    fT, fE, fV = A.fuente("cinzel", 34, "Black"), A.fuente("friz", 26), A.fuente("cinzel", 40, "Black")
    n = len(cols)
    xs = [cx + (i - (n - 1) / 2) * sep for i in range(n)]
    pt = A.placa(A.texto_ancho(fT, titulo) + 60, 62, op=230)
    ImageDraw.Draw(pt).text((30, 10), titulo, font=fT, fill=(252, 240, 214, 255))

    def dib(im, dt, du, m):
        a = A.env(dt, du, .35, .35)
        if a <= 0:
            return
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        d.rectangle((xs[0] - 170, base_y - alto_max - 150, xs[-1] + 170, base_y + 70), fill=(8, 6, 4, 120))
        for k, (et, fr, tx, col) in enumerate(cols):
            u = dt - (m[k] if k < len(m) else .4 + k)
            if u < 0:
                continue
            g = A.suave(u / .9)
            n_mon = int(alto_max * fr / 16 * g)
            for j in range(n_mon):
                yy = base_y - j * 16
                osc = tuple(int(v * .55) for v in col)
                d.ellipse((xs[k] - 70, yy - 12, xs[k] + 70, yy + 12), fill=osc + (255,))
                d.ellipse((xs[k] - 70, yy - 18, xs[k] + 70, yy + 6), fill=col + (255,), outline=osc + (255,), width=2)
            top = base_y - n_mon * 16 - 40
            kt = A.suave((u - .5) / .3)
            if kt > 0:
                w = A.texto_ancho(fV, tx)
                d.text((xs[k] - w / 2, top - 30), tx, font=fV, fill=col + (int(255 * kt),), stroke_width=3,
                       stroke_fill=(0, 0, 0, int(230 * kt)))
            ke = A.suave(u / .3)
            w = A.texto_ancho(fE, et)
            d.text((xs[k] - w / 2, base_y + 26), et, font=fE, fill=(240, 232, 214, int(255 * ke)), stroke_width=2,
                   stroke_fill=(0, 0, 0, int(220 * ke)))
        im.alpha_composite(capa)
        A.pegar(im, pt, cx - pt.width / 2, base_y - alto_max - 140, a)
    return dib


def regalo(cx, cy):
    """«Lo único navideño»: título; m0 = sale el regalo (tiembla); m1 = se abre y salta la escama con «16 de plata»."""
    fT, fV = A.fuente("cinzel", 34, "Black"), A.fuente("cinzel", 40, "Black")
    caja = _fila_ico("inv_holiday_christmas_present_01", 150)
    esc = _fila_ico("inv_misc_monsterscales_03", 130)
    tt = "LO ÚNICO NAVIDEÑO"
    pt = A.placa(A.texto_ancho(fT, tt) + 60, 62, op=230)
    ImageDraw.Draw(pt).text((30, 10), tt, font=fT, fill=(252, 240, 214, 255))

    def dib(im, dt, du, m):
        a = A.env(dt, du, .3, .35)
        if a <= 0:
            return
        A.pegar(im, pt, cx - pt.width / 2, cy - 190, a)
        t0, t1 = m[0], m[1]
        if t0 <= dt < t1 + .35:
            k = A.rebote((dt - t0) / .35)
            ang = math.sin((dt - t0) * 26) * (6 + 10 * A.clamp((dt - t0) / (t1 - t0)))
            c = caja.rotate(ang, expand=True, resample=Image.BICUBIC)
            al = a * (1 - A.clamp((dt - t1) / .35))
            A.pegar(im, c, cx, cy + 40, al, .6 + .4 * k, centro=True)
        if dt >= t1:
            u = dt - t1
            k = A.rebote(u / .4)
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            d = ImageDraw.Draw(capa)
            for i in range(14):
                ang = i / 14 * 6.283
                r = 60 + 120 * A.suave(u / .5)
                d.ellipse((cx + math.cos(ang) * r - 5, cy + 40 + math.sin(ang) * r - 5, cx + math.cos(ang) * r + 5,
                           cy + 40 + math.sin(ang) * r + 5), fill=(255, 225, 140, int(200 * (1 - A.clamp(u / .7)))))
            im.alpha_composite(capa)
            A.pegar(im, esc, cx, cy + 40 - 30 * A.suave(u / .4), a, .5 + .5 * k, centro=True)
            kt = A.suave((u - .3) / .3)
            if kt > 0:
                p = Image.new("RGBA", (420, 60), (0, 0, 0, 0))
                s = "16 de plata"
                ImageDraw.Draw(p).text(((420 - A.texto_ancho(fV, s)) / 2, 4), s, font=fV, fill=(220, 220, 230, 255),
                                       stroke_width=3, stroke_fill=(0, 0, 0, 255))
                A.pegar(im, p, cx - 210, cy + 130, a * kt)
    return dib


def pila(ico_, texto, cx, base_y, n=55, lado=46):
    """Pila que crece: n íconos caen uno tras otro (2,2 s) en un montón triangular y sale `texto` debajo."""
    ic = _fila_ico(ico_, lado)
    fV = A.fuente("cinzel", 36, "Black")
    pos, fila, k = [], 0, 0
    ancho_fila = 11
    while k < n:
        for j in range(max(1, ancho_fila - fila)):
            if k >= n:
                break
            pos.append((cx + (j - (ancho_fila - fila - 1) / 2) * (lado + 4), base_y - fila * (lado - 6)))
            k += 1
        fila += 1

    def dib(im, dt, du, m):
        a = A.env(dt, du, .25, .35)
        if a <= 0:
            return
        for i, (px, py) in enumerate(pos):
            ti = i / n * 2.2
            if dt < ti:
                break
            u = A.suave((dt - ti) / .25)
            A.pegar(im, ic, px - ic.width / 2, py - 260 * (1 - u) - ic.height / 2, a * u)
        kt = A.suave((dt - .4) / .3)
        if kt > 0:
            p = Image.new("RGBA", (A.texto_ancho(fV, texto) + 30, 56), (0, 0, 0, 0))
            ImageDraw.Draw(p).text((15, 4), texto, font=fV, fill=AM + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 255))
            A.pegar(im, p, cx - p.width / 2, base_y + 40, a * kt)
    return dib


def niveles(x0=200, x1=1720, y=960):
    """Regla de niveles 1-60: m0 se dibuja · m1 Krol'dok 40-45 + tú en 60 + «15 NIVELES O MÁS» · m2 lo que pide Orlis 20-40 ·
    m3 la puerta del 40 late con «A UN SUSPIRO»."""
    fN, fE, fB = A.fuente("friz", 22), A.fuente("cinzel", 24, "Black"), A.fuente("cinzel", 30, "Black")
    X = lambda lv: x0 + (x1 - x0) * (lv - 1) / 59.0

    def txt(d, xy, s, f, col, al, ancla="mm"):
        d.text(xy, s, font=f, fill=col + (int(255 * al),), anchor=ancla, stroke_width=3, stroke_fill=(0, 0, 0, int(230 * al)))

    def dib(im, dt, du, m):
        a = A.env(dt, du, .3, .4)
        if a <= 0:
            return
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        d.rounded_rectangle((x0 - 40, y - 290, x1 + 40, y + 70), radius=18, fill=(8, 6, 4, int(205 * a)))
        g = A.suave(dt / .7)
        d.rounded_rectangle((x0, y - 8, x0 + (x1 - x0) * g, y + 8), radius=8, fill=(70, 56, 36, int(255 * a)),
                            outline=A.ORO + (int(255 * a),), width=2)
        for lv in (1, 10, 20, 30, 40, 50, 60):
            if X(lv) <= x0 + (x1 - x0) * g + 1:
                d.line((X(lv), y - 14, X(lv), y + 14), fill=A.ORO_C + (int(255 * a),), width=3)
                txt(d, (X(lv), y + 36), str(lv), fN, BL, a)
        if len(m) > 1 and dt >= m[1]:
            u = A.suave((dt - m[1]) / .4)
            d.rounded_rectangle((X(40), y - 16, X(45), y + 16), radius=6, fill=AM + (int(240 * u * a),))
            txt(d, ((X(40) + X(45)) / 2, y - 44), "KROL'DOK 40-45", fE, AM, u * a)
            d.ellipse((X(60) - 14, y - 14, X(60) + 14, y + 14), fill=VE + (int(255 * u * a),), outline=(0, 0, 0, int(255 * u * a)), width=2)
            txt(d, (X(60) - 10, y - 44), "TÚ: 60", fE, VE, u * a, "rm")
            k2 = A.suave((dt - m[1] - .4) / .5)
            if k2 > 0:
                yb = y - 100
                d.line((X(45), yb, X(45) + (X(60) - X(45)) * k2, yb), fill=BL + (int(255 * a),), width=4)
                d.line((X(45), yb - 12, X(45), yb + 12), fill=BL + (int(255 * a),), width=4)
                if k2 >= 1:
                    d.line((X(60), yb - 12, X(60), yb + 12), fill=BL + (int(255 * a),), width=4)
                txt(d, ((X(45) + X(60)) / 2, yb - 30), "15 NIVELES O MÁS", fB, BL, k2 * a)
        if len(m) > 2 and dt >= m[2]:
            u = A.suave((dt - m[2]) / .5)
            d.rounded_rectangle((X(20), y - 12, X(20) + (X(40) - X(20)) * u, y + 12), radius=6, fill=CI + (int(220 * a),))
            txt(d, ((X(20) + X(40)) / 2, y - 120), "LO QUE PIDE ORLIS: 20-40", fB, CI, u * a)
        if len(m) > 3 and dt >= m[3]:
            u = dt - m[3]
            r = 18 + 10 * abs(math.sin(u * 5))
            d.ellipse((X(40) - r, y - r, X(40) + r, y + r), outline=AM + (int(255 * a),), width=5)
            txt(d, (X(40), y - 170), "A UN SUSPIRO", fB, AM, A.suave(u / .3) * a)
        im.alpha_composite(capa)
    return dib


def par_medallones(a_xy, ret_a, nom_a, sub_a, b_xy, ret_b, nom_b, sub_b, texto):
    """m0 medallón A · m1 medallón B · m2 conector A→B con `texto`."""
    def dib(im, dt, du, m):
        A.medallon(im, dt - m[0], a_xy, ret_a, nom_a, sub_a, dur=du - m[0], lado="arriba", linea=50)
        A.medallon(im, dt - m[1], b_xy, ret_b, nom_b, sub_b, dur=du - m[1], lado="arriba", linea=50)
        A.conector(im, dt - m[2], (a_xy[0] + 110, a_xy[1] - 120), (b_xy[0] - 110, b_xy[1] - 120), texto, dur=du - m[2],
                   color=A.ORO_C, curva=-.18)
    return dib


def trio_datos(items, x, y0, paso=92):
    """items = [(ícono, texto)], el k-ésimo en m[k], apilados hacia abajo."""
    ims = [_img(i) for i, _ in items]

    def dib(im, dt, du, m):
        for k, (_, tx) in enumerate(items):
            A.icono_dato(im, dt - m[k], (x, y0 + k * paso), ims[k], tx, dur=du - m[k], tam=72)
    return dib


def contraste(a_xy, ico_a, tx_a, b_xy, ico_b, tx_b, texto):
    """dos datos en los extremos (m0, m1) y un conector entre ellos con `texto` (m2)."""
    ia, ib = _img(ico_a), _img(ico_b)

    def dib(im, dt, du, m):
        A.icono_dato(im, dt - m[0], a_xy, ia, tx_a, dur=du - m[0], tam=84)
        A.icono_dato(im, dt - m[1], b_xy, ib, tx_b, dur=du - m[1], tam=84, lado="izq")
        A.conector(im, dt - m[2], (a_xy[0] + 60, a_xy[1] - 50), (b_xy[0] - 60, b_xy[1] - 50), texto, dur=du - m[2],
                   color=A.ORO_C, curva=-.12)
    return dib


# ================================================================== GANCHO 0-45 (toma at_gancho pendiente → respaldo)
GANCHO = si_no("at_gancho", [
    rotA(0.45, "1 200 de oro", "correr a velocidad épica", dur=4.9, y=.30),
    E.ficha_e("CORRER A VELOCIDAD ÉPICA", ["ico:ability_mount_ridinghorse", "o_montura_epica"], 5.85, 10.95,
              [6.08, 8.98, 10.0], cuentas=[1000, 200], total=1200, etiquetas=["Equitación", "Montura"], y=.58),
    tip(14.3, "inv_misc_organ_01", "Mollejas de buitre", [("Destripadores negros", AM), ("Tierras Devastadas", GR)],
        x=1180, y=330, dur=5.0),
    atlm(19.6, 12.3, columnas("ORO POR HORA", [("Guía pasada · N.º 1", .41, "≈ 41", (196, 120, 70)),
                                               ("Hoy · el más flojo", .41, "≈ 41", (232, 186, 60)),
                                               ("Hoy · el N.º 1", .92, "MÁS DEL DOBLE", (60, 210, 80))], 960, 900),
         "columnas oro por hora (guía pasada vs hoy)", marcas=[19.92, 24.83, 30.35]),
    dato(32.3, "achievement_level_60", "15 FARMEOS · NIVEL 60", (760, 250), dur=2.8),
    atlm(35.2, 3.0, contraste((420, 820), "inv_misc_coin_03", "N.º 15", (1500, 820), "inv_misc_coin_02", "N.º 1",
                              "del que menos paga al que más"), "de menos a más", marcas=[35.2, 36.4, 35.7]),
    pv(38.34, ico("inv_misc_map_01"), "Su zona", dur=4.6, x=.14, y=.66, tam=250),
    pv(39.7, ico("classicon_warrior"), "Su clase", dur=3.3, x=.36, y=.66, tam=250),
    pv(40.55, ico("trade_herbalism"), "O su profesión", dur=2.45, x=.58, y=.66, tam=250),
    pv(41.8, ico("inv_misc_coin_02"), "Y su cifra", dur=1.2, x=.80, y=.66, tam=250),
])

# ================================================================== 45-65 (sin toma)
INTRO = [
    dato(44.65, "inv_misc_pocketwatch_01", "MEDIDO EN FOREVER", (380, 800), dur=2.6),
    dato(46.65, "inv_misc_book_09", "RANGOS DE LAS GUÍAS", (1180, 800), dur=2.5),
    rotA(49.3, "La subasta se mueve", "cada semana", dur=3.2, y=.84),
    pv(55.9, "paladin", "Paladín", dur=6.0, x=.20, y=.50, tam=300),
    pv(56.6, "brujo", "Brujo", dur=5.3, x=.80, y=.50, tam=300),
    dato(59.85, "ability_mount_charger", "Corcel de guerra", (180, 900), dur=2.0),
    dato(60.2, "ability_mount_dreadsteed", "Corcel nefasto", (1320, 900), dur=1.75),
    veredicto(62.05, "los demás: a farmear", (960, 880), dur=2.6),
]

# ================================================================== REGLA 65-103 (toma at_regla pendiente → respaldo)
REGLA = si_no("at_regla", [
    atlm(66.3, 14.4, panel("CÓMO LEER EL MAPA", [
        (("color", (232, 186, 60)), "Dorado · paga hoy", (255, 220, 120)),
        (("color", (150, 150, 150)), "Gris · ya no paga", (205, 205, 205)),
        (("color", (210, 40, 30)), "Rojo · peligro", (255, 110, 90)),
        (("color", (60, 200, 80)), "Verde · recolección", (130, 240, 140),
         ["trade_herbalism", "trade_mining", "inv_misc_pelt_wolf_01"], 2.4)], 1180, 230, ancho=660),
         "leyenda de colores del mapa", marcas=[68.87, 71.73, 74.77, 76.19]),
    rotA(81.0, "Dos reglas de Forever", "cambian todas las cuentas", dur=3.6, y=.30),
    tip(86.2, "ability_warrior_innerrage", "Regla 1 · mundo exterior", [("Los enemigos pegan +20 %", RO)], x=1150, y=300,
        dur=8.9),
    tip(92.5, "spell_shadow_sealofkings", "Mazmorras de nivel 50+", [("Los enemigos pegan +10 %", (255, 140, 60))],
        x=1150, y=470, dur=2.6),
    sello(96.8, "MEDIDO ANTES DEL AJUSTE", (1240, 360), dur=2.4, color=S_GRIS, tam=.8),
    veredicto(99.25, "hoy puede ir más lento", (1380, 760), dur=2.4),
])

# ================================================================== 103-122,5: cinco entradas + requisitos
REQUISITOS = [
    mg(M.sellos("5 ENTRADAS POR HORA", 5, remate="EL JUEGO YA LO PENSÓ"), 103.2, 112.9, [103.3, 103.98, 106.4, 110.1],
       "sellos 5 entradas por hora"),
    pv(114.85, ico("classicon_rogue"), "Pícaro", dur=6.3, x=.12, y=.64, tam=240),
    pv(115.0, ico("classicon_druid"), "Druida", dur=6.15, x=.31, y=.64, tam=240),
    pv(115.15, ico("classicon_warrior"), "Guerrero", dur=6.0, x=.50, y=.64, tam=240),
    pv(115.3, ico("classicon_priest"), "Sacerdote", dur=5.85, x=.69, y=.64, tam=240),
    pv(115.45, ico("classicon_warlock"), "Brujo", dur=5.7, x=.88, y=.64, tam=240),
    sello(119.1, "HAY REQUISITOS", (1330, 330), dur=2.4, tam=.85),
]

# ================================================================== P14 177,5-212,5 (toma at_p14 → respaldo)
P14 = si_no("at_p14", [
    mapa("estepas", [(88, 40, "Escórpido Colafuego", "Estepas Ardientes · nivel 56-57", "ico:ability_hunter_pet_scorpid")],
         177.9, 185.6, [179.6], None),
    dato(185.75, "inv_misc_pelt_wolf_01", "DESUELLO 285", (300, 820), dur=3.4),
    tip(190.0, "inv_misc_monsterscales_03", "Escama de escórpido gruesa", [("≈ 16 de plata", BL)], x=1150, y=250, dur=9.8),
    tip(194.5, "spell_shadow_lifedrain", "Sangre de escórpido resplandeciente", [("25-35 de plata", BL)], x=1150, y=420,
        dur=5.3),
    dato(201.6, "inv_misc_coin_04", "≈ 36 DE PLATA POR ESCORPIÓN", (330, 780), dur=4.4),   # 9-dic: 36 de plata por muerte (Pixel & Profit), no 36 s
    rot(206.4, "27-41 de oro por hora", sello="↓", dur=5.2),
])

# ================================================================== 212,5-242,5: Frander
FRANDER = [
    com(211.9, _id("Frander"), dur=5.4),
    sello(217.5, "SIN RENOS", (1450, 330), dur=3.2, color=RO),
    placa(218.7, "Escórpido Colafuego", (1450, 480), sub="nivel 56-57", dur=2.3, color=ROJO_PNJ),
    atlm(221.1, 7.6, regalo(1380, 560), "regalo navideño: escamas de 16 de plata", marcas=[223.95, 225.75]),
    dato(230.8, F("o_desuello"), "DESUELLO ALTO", (1180, 820), dur=3.6),
    placa(232.55, "Estepas Ardientes", (960, 300), sub="de paso, por otra cosa", dur=2.6, color=AMAR_PNJ),
    rotA(236.65, "Volvemos a las Estepas", "más adelante", dur=2.6, y=.22),
    pv(238.85, npcR(143), "Otra presa…", dur=3.0, x=.80, y=.56, tam=330),
]

# ================================================================== P13 242,5-272,4 (toma at_p13 → respaldo)
P13 = si_no("at_p13", [
    dato(246.3, "trade_herbalism", "HERBORISTERÍA 300", (330, 820), dur=3.0),
    pz(249.3, 5.6, lambda im, t, dur: (A.rotulo(im, t, (420, 760), "FRONDAVIL", "", dur=dur),
                                         A.rotulo(im, t - 1.3, (960, 760), "PESTE DEL ESTE", "", dur=dur - 1.3),
                                         A.rotulo(im, t - 3.95, (1500, 760), "MONTE HYJAL", "", dur=dur - 3.95)),
        "tres zonas de hierbas"),
    atlm(256.9, 15.3, barras("HIERBAS · ORO POR HORA", [
        ("Medición en Forever", 30, 50, "30-50", (232, 186, 60)),
        ("Frondavil", 40, 50, "40-50", (90, 220, 110)),
        ("Peste del Este", 38, 40, "≈ 40 · sin un solo loto", (90, 220, 110)),
        ("Monte Hyjal", None, 0, "vuelta mala: 11 de oro en 20 min", (255, 110, 90))], 1080, 210, ancho=780),
         "barras hierbas por zona", marcas=[257.58, 260.08, 263.8, 267.62]),
])

# ================================================================== 272,4-295,3: Julián
JULIAN = [
    com(272.6, _id("Julián Rivera"), dur=5.6),
    atlm(274.9, 9.3, panel("RECOLECCIÓN Y OFICIOS", [
        ("trade_herbalism", "Recolección", (120, 220, 120)),
        ("trade_fishing", "Pesca", (120, 200, 255)),
        ("inv_misc_bandage_14", "Primeros auxilios", (255, 255, 255)),
        ("inv_misc_food_15", "Cocina", (255, 200, 120))], 1200, 230, ancho=560, fondo="pergamino",
        sellos=[("GASTOS CUBIERTOS", 4, S_VERDE, 3)]),
         "profesiones de Julián", marcas=[275.7, 276.56, 277.34, 278.8, 280.74]),
    sello(282.1, "BIEN JUGADO", (560, 700), dur=2.3, color=S_VERDE),
    pv(286.5, npcR(4527), "La Horda", dur=3.0, x=.22, y=.52, tam=340),
    tip(288.9, "inv_misc_herb_plaguebloom", "Flor de plaga", [("Crece igual para las dos facciones", VE)], x=1100, y=300,
        dur=3.3),
    pz(292.3, 1.6, A.vuela, "la flor de plaga se va", a_xy=(1190, 345), b_xy=(1860, 120), icono=pil("inv_misc_herb_plaguebloom"),
        curva=-.25),
]

# ================================================================== P13b 295,3-320,3 (SIN Atlas: relleno sobre el clip)
P13B = [
    pv(297.0, ico("inv_misc_herb_blacklotus"), "Loto negro", dur=4.2, x=.20, y=.56, tam=330),
    dato(298.55, "inv_misc_coin_06", "13-14 DE ORO CADA UNO", (760, 820), dur=3.0),
    sello(303.1, "SOLO EN FOREVER", (560, 300), dur=2.6, color=S_ORO),
    atlm(305.8, 4.05, panel("LOTO DE LA MUERTE", [(None, "La flor que el original no tenía", AM), (None, "≈ 8 de oro", BL)],
                            30, 650, ancho=600, alto_fila=100), "loto de la muerte (tapa la cámara del clip 036)",
         marcas=[306.4, 307.9]),
    atlm(309.9, 10.4, panel("RELLENO CON DIGNIDAD", [
        ("inv_misc_herb_dreamfoil", "Hojasueño · 50 de plata", BL),
        ("inv_misc_herb_plaguebloom", "Flor de plaga · 23 de plata", BL),
        ("inv_misc_herb_mountainsilversage", "Salviargenta de montaña · 16", BL)], 30, 650, ancho=620, borde=(90, 200, 100)),
         "relleno con dignidad (hierbas baratas)", marcas=[312.74, 314.76, 317.44]),
]

# ================================================================== 320,3-335: no te cases con una zona
ZONAS = [
    rot(321.2, "No te cases con una sola zona", dur=2.7),
    mapa("frondavil", [(65, 55, "Monte Hyjal", "vuelta mala", "ico:trade_herbalism"),
                       (45, 42, "Frondavil", "cambias y sigues", "ico:inv_misc_herb_plaguebloom")], 323.9, 330.1,
         [324.47, 326.85], None),
    veredicto(328.45, "la hierba no espera", (1420, 900), dur=3.6),
    sello(330.6, "LOS DEMÁS TAMPOCO", (1420, 760), dur=1.8, tam=.75),
]

# ================================================================== P12 412,5-460,5 (toma at_p12 → respaldo)
P12 = si_no("at_p12", [
    dato(415.5, "trade_fishing", "PESCA · AZSHARA", (360, 820), dur=4.0),   # 9-dic: la voz ya no dice nivel 56-58 (era la Peste)
    sello(422.9, "AQUÍ NO MATAS A NADIE", (1300, 300), dur=2.4, color=S_VERDE, tam=.8),
    pv(424.6, ico("inv_fishingpole_01"), "La caña, en los bancos", dur=3.8, x=.14, y=.42, tam=300),
    tip(430.4, "inv_misc_orb_01", "Globo de agua", [("De vez en cuando", GR)], x=1150, y=280, dur=4.6),
    tip(431.8, "spell_nature_acid_01", "Esencia de agua", [("Entre pescado y pescado", GR)], x=1150, y=450, dur=3.2),
    atlm(435.3, 18.6, panel("ESENCIA DE AGUA", [
        ("inv_misc_coin_06", "Medido: ≈ 50 de oro por hora", (255, 220, 120)),
        ("spell_nature_acid_01", "La esencia entonces: ≈ 8 de oro", GR),
        ("spell_nature_acid_01", "La esencia hoy: 5,60 a 6 de oro", BL),
        ("inv_misc_coin_02", "La misma hora hoy: 35-45", VE)], 1160, 260, ancho=700, borde=(120, 190, 255)),
         "esencia de agua antes y hoy", marcas=[435.47, 440.99, 444.28, 451.4]),
    veredicto(455.0, "el farmeo más tranquilo de la lista", (960, 900), dur=5.4),
])

# ================================================================== 460,5-495: Pasku
PASKU = [
    pz(461.55, 3.2, A.cartel_busca, "cartel se busca la paciencia", xy=(1560, 900), retrato=pil("inv_misc_pocketwatch_01"),
        nombre="La paciencia", recompensa="el único enemigo", ancho=280),
    com(464.8, _id("Pasku"), dur=5.6),
    mg(M.chat([("Guía pasada: la molleja, a 2 de oro", (200, 200, 200)),
               ("Los primeros 2 días: más de 6 cada una", (255, 209, 0))], "/precio molleja"),
       470.4, 478.8, [470.5, 472.8, 476.79], "chat precio de la molleja", x=.73, y=.62),
    sello(479.95, "TIENES RAZÓN", (1380, 420), dur=2.8, color=S_VERDE),
    dato(483.8, "spell_nature_acid_01", "TAMBIÉN VALÍA MÁS AL PRINCIPIO", (520, 820), dur=2.7),
    pz(486.55, 6.6, A.cita, "cita cobra el que llega primero",
        texto="En la subasta cobra el que llega primero; el que llega con la guía en la mano cobra lo que queda.",
        autor="Crónicas de Warcraft"),
]

# ================================================================== P11 495-540 (toma at_p11 → respaldo)
P11 = si_no("at_p11", [
    zona(496.9, "MARAUDON · DESOLACE", "NIVEL 60, EN SOLITARIO", (960, 640), dur=4.2),
    sello(505.3, "EL PELIGRO ERES TÚ", (960, 420), dur=2.4),
    dato(508.1, "achievement_dungeon_gloryofthehero", "DIRECTO A LOS ÚLTIMOS JEFES", (360, 820), dur=3.8),
    tip(512.3, "inv_staff_16", "Cetro de Celebras", [("Abre el atajo hacia el final", AM), ("Sin él, la vuelta no sale a cuenta", GR)],
        x=1120, y=300, dur=7.0),
    atlm(520.6, 5.0, trio_datos([("classicon_priest", "Sacerdote de las Sombras"), ("classicon_warlock", "Brujo"),
                                 ("classicon_hunter", "Cazador")], 220, 560), "clases de Maraudon",
         marcas=[520.75, 522.51, 524.25]),
    tip(526.1, "inv_misc_gem_ruby_02", "Rubí estrella", [("≈ 56 de plata", BL)], x=1150, y=280, dur=4.2),
    dato(531.9, "inv_misc_coin_02", "AZUL NIVEL 54: MEJOR AL VENDEDOR", (360, 840), dur=3.6),
    rot(537.6, "≈ 45 de oro por hora", dur=2.8),
])

# ================================================================== 540-572,5: Serolf
SEROLF = [
    dato(540.6, "trade_mining", "+ HIERBAS Y MINERALES: 50-55", (1060, 840), dur=5.0),
    com(546.2, _id("Serolf"), dur=5.8),
    atlm(551.4, 9.2, panel("LA LISTA DE SEROLF", [
        (os.path.join(D, "caras", "gordok_tributo_cofre.jpg"), "1 · Tributo de La Masacre Norte", (255, 255, 255)),
        ("inv_misc_coin_06", "2 · Princesa de Maraudon: ≈ 50/h", (255, 255, 255))], 1060, 260, ancho=820,
        fondo="pergamino", alto_fila=104, sellos=[("COMPLICADO", 1, (160, 30, 24), 0)]),
         "la lista de Serolf", marcas=[551.85, 554.35, 556.35]),
    sello(562.4, "COINCIDE CASI AL ORO", (1340, 440), dur=2.6, color=S_ORO),
    pz(566.2, 5.6, A.rastreador, "pendiente el tributo", titulo="PENDIENTE",
        objetivos=[("El tributo de La Masacre Norte", .1, None), ("Se cuenta al final del video", .9, None)], x=1440, y=320),
]

# ================================================================== P10 572,5-610,5 (SIN Atlas: relleno sobre el clip)
P10 = [
    mapa("estepas", [(88, 40, "Estepas Ardientes, otra vez", "aquí estaban los escórpidos del N.º 14",
                      "ico:ability_hunter_pet_scorpid")], 573.0, 577.4, [574.2], None),
    pv(577.5, npcR(143), "Dragauro negro", dur=5.4, x=.22, y=.54, tam=340),
    placa(579.0, "Verminte negro", (1380, 420), sub="nivel 50-58", dur=3.6, color=ROJO_PNJ),
    dato(583.3, "inv_misc_pelt_wolf_01", "OTRA VEZ, DESUELLO", (1180, 820), dur=2.9),
    tip(587.5, "inv_misc_monsterscales_07", "Dragontina negra", [("Escama", GR), ("Se vende entre 21 y 32 de plata", BL)],
        x=1150, y=250, dur=6.0),
    atlm(593.8, 4.6, pila("inv_misc_monsterscales_07", "≈ 675 AL DÍA EN LA SUBASTA", 520, 830), "pila 675 al día"),
    sello(599.7, "SIEMPRE HAY QUIEN COMPRE", (1360, 330), dur=2.2, color=S_VERDE, tam=.75),
    sello(601.8, "LO MALO: EL PRECIO", (1360, 480), dur=3.0, tam=.85),
    rot(605.2, "Guías: 40-55 de oro por hora", sello="antes", dur=5.4),
]

# ================================================================== 610,5-637,5
DUDOSO = [
    dato(612.1, "inv_misc_monsterscales_07", "LA ESCAMA, A LA BAJA", (330, 820), dur=3.6),
    sello(617.3, "BASTANTE MENOS", (960, 420), dur=1.9),
    pt(625.7, "o_desuello", "Desuello alto", dur=3.1),
    veredicto(619.0, "el más dudoso de toda la lista", (1380, 860), dur=5.4),
    atlm(628.9, 6.1, par_medallones((560, 700), npc(143), "Dragauro negro", "N.º 10", (1360, 700),
                                    pil("ability_hunter_pet_scorpid"), "Escórpido Colafuego", "N.º 14", "MISMA VUELTA"),
         "dragauro y escórpido en la misma vuelta", marcas=[629.03, 630.45, 631.99]),
]

# ================================================================== P9 637,5-679,5 (SIN Atlas: relleno sobre el clip)
P9 = [
    zona(638.9, "KROL'DOK", "NO ESTABA EN 2004", (960, 900), dur=5.0),
    pv(644.2, npcR(415), "Mazmorra de ogros · 40-45", dur=5.8, x=.50, y=.70, tam=360),
    atlm(650.3, 8.0, trio_datos([("classicon_warrior", "GUERRERO · NIVEL 60"), ("ability_warrior_innerrage", "FURIA"),
                                 ("ability_warrior_defensivestance", "O PROTECCIÓN")], 1240, 300, paso=96),
         "guerrero furia o protección", marcas=[650.4, 653.64, 654.52]),
    pv(658.9, ico("inv_misc_bag_10"), "Las bolsas pesadas", dur=2.6, x=.18, y=.58, tam=260),
    tip(662.0, "inv_chest_plate04", "Piezas de placa", [("Se ligan al equiparse", BL), ("A la subasta", VE)], x=1150, y=260,
        dur=7.0, calidad=(30, 255, 0)),
    tip(666.3, "inv_misc_coin_01", "Todo lo demás", [("Directo al vendedor", GR)], x=1150, y=470, dur=2.7),
    rot(670.6, "45-55 de oro por hora", sello="rango", dur=3.6),
    sello(676.2, "SIN CRONÓMETRO", (1380, 420), dur=3.2, color=S_GRIS),
]

# ================================================================== 679,5-710: Orlis
ORLIS = [
    atlm(680.5, 19.2, niveles(), "regla de niveles Krol'dok y Orlis", marcas=[680.5, 681.64, 690.53, 695.19]),
    veredicto(684.5, "sin equipo de banda: paciencia", (1380, 330), dur=4.0),
    com(688.9, _id("Orlis"), dur=5.6),
    pz(702.0, 4.9, A.mision_aceptada, "pedido anotado 20-40", pregunta="Farmeos del 20 al 40", sub="queda anotado",
        titulo="PEDIDO ANOTADO", y=560),
]

# ================================================================== P8 710-748 (toma at_p8 → respaldo)
P8 = si_no("at_p8", [
    zona(712.2, "PROFUNDIDADES DE ROCA NEGRA", "ROBAR BOLSILLOS", (960, 520), dur=3.8),
    dato(715.4, "classicon_rogue", "PÍCARO · NIVEL 60", (1240, 840), dur=2.6),
    pz(718.0, 9.2, A.mision, "pelear lo mínimo", titulo="Pelear lo mínimo",
        texto="Entra en sigilo, vacía el bolsillo de cada enano que se deje y lucha solo cuando no quede otra.",
        resaltar=[("sigilo", 2.9), ("bolsillo", 4.6), ("no quede otra", 8.3)], x=1180, y=200),
    pz(729.3, 1.6, A.vuela, "rubí estrella del bolsillo", a_xy=(500, 900), b_xy=(1250, 330), icono=pil("inv_misc_gem_ruby_02")),
    tip(732.6, "inv_misc_key_03", "Llave del arca de reliquias", [("Abre las arcas de la mazmorra", AM)], x=1150, y=280,
        dur=5.4),
    atlm(738.3, 9.6, barras("ROBAR BOLSILLOS · ORO POR HORA", [
        ("Sin las arcas", 45, 55, "45-55", (220, 210, 190)),
        ("Con las arcas en la ruta", 70, 100, "70-100", (90, 220, 110))], 1060, 640, ancho=780, escala=100.0),
         "barras con y sin arcas", marcas=[740.43, 745.67]),
])

# ================================================================== 748-780: Obatalá
OBATALA = [
    com(748.2, _id("Obatalá"), dur=7.6),
    dato(757.6, "spell_holy_borrowedtime", "20 AÑOS POR DIVERSIÓN", (520, 820), dur=3.0),
    sello(760.5, "SABE JUGAR", (1400, 420), dur=2.4, color=S_VERDE),
    tip(763.1, "inv_misc_coin_02", "Cobrar", [("Lo único que faltaba aprender", AM), ("Maestro: un pícaro con dedos largos", GR)],
        x=1100, y=560, dur=5.8),
    placa(770.4, "Profundidades de Roca Negra", (960, 300), sub="no salgas todavía", dur=3.2, color=AMAR_PNJ),
    pv(776.9, ico("inv_misc_questionmark"), "Otra clase…", dur=3.0, x=.80, y=.55, tam=260),
]

# ================================================================== P7 780-812 (SIN Atlas: relleno sobre el clip)
P7 = [
    pz(781.8, 3.3, A.medallon, "medallón roca negra otra vez", xy=(960, 820), retrato=pil("classicon_rogue"),
        nombre="Roca Negra, otra vez", sub="el pícaro ya pasó", lado="arriba"),
    pv(785.3, ico("ability_druid_catform"), "Druida feral", dur=3.6, x=.20, y=.56, tam=300),
    pz(787.3, 7.8, A.rastreador, "ruta de cinco jefes", titulo="RUTA DE CINCO JEFES",
        objetivos=[("Jefe 1", .15, 2.8), ("Jefe 2", .3, 3.4), ("Jefe 3", .45, 4.0), ("Jefe 4", .6, 4.6), ("Jefe 5", .75, 5.3)],
        x=1440, y=260),
    sello(792.4, "SIN LIMPIAR LO DE EN MEDIO", (700, 420), dur=2.5, tam=.8),
    atlm(795.3, 4.0, contraste((520, 860), "classicon_rogue", "EL PÍCARO ROBA", (1500, 860), "ability_druid_catform",
                               "EL DRUIDA DERRIBA", "N.º 8 → N.º 7"), "pícaro roba, druida derriba",
         marcas=[795.37, 796.99, 797.4]),
    atlm(800.9, 9.7, columnas("DRUIDA FERAL · ORO POR HORA", [("Con Encantamiento", .80, "50-60", (60, 210, 80)),
                                                              ("Sin él", .53, "35-40", (170, 170, 175))], 960, 860,
                              alto_max=380, sep=420),
         "columnas con y sin Encantamiento", marcas=[801.99, 807.57]),
]

# ================================================================== 812-832,5: desencantar + la lista
FINAL7 = [
    mg(M.desencanta("inv_pants_leather_09", "botín verde",
                    [("inv_enchant_dustillusion", "Polvo de ilusión"), ("inv_enchant_shardbrilliantlarge", "Fragmento luminoso grande")],
                    "el vendedor paga barato", "vale más en la subasta", "DESENCANTAR"),
       812.0, 821.0, [812.3, 815.29, 816.87, 818.8], "desencanta botín verde"),
    mg(M.escalafon("LA LISTA", 15, 7, "ability_druid_catform", "sin Encantamiento", "con Encantamiento", arriba=4),
       821.09, 830.6, [821.4, 824.31, 827.45], "escalafón druida con y sin Encantamiento", x=.66, y=.52),
]

FX_A = (GANCHO + INTRO + REGLA + REQUISITOS + P14 + FRANDER + P13 + JULIAN + P13B + ZONAS + P12 + PASKU + P11 + SEROLF
        + P10 + DUDOSO + P9 + ORLIS + P8 + OBATALA + P7 + FINAL7)
