# -*- coding: utf-8 -*-
"""Piezas nuevas de Mapped in Blocks nacidas en mc_ancient_city (31-dic-2026, R48). Misma interfaz que mg_mc: fn(dt, dur, marcas) → BGRA.
  dial(...)       la barra de 15 niveles de un sensor de sculk: cada acción enciende su número, y solo uno abre la cerradura
  horno(...)      la interfaz REAL del horno: entran pala y pizarra en su casilla y sale la señal; luego la resta 8 − 7 = 1
  archivos(...)   carpeta con los archivos .nbt del juego: cada nombre se ilumina cuando la voz lo dice, con el plano visto desde arriba
  perdida(...)    el bloque de textura faltante (morado y negro) que se arma cuadro a cuadro + su ID escrito a máquina
  notas(...)      ocho note blocks que se encienden en orden, del rojo al morado, cada uno con su nota
  codigo(...)     lista de archivos de sonido donde se subraya el nombre interno y se despega en grande
"""
import json
import os

import numpy as np
from PIL import Image, ImageDraw

from mg_mc import (AMARILLO, BLANCO, GRIS, H, VERDE, W, _m, bgra, clamp, env, grande, halo, lienzo, panel, pon, suave, textura, tx)
from mg_mc_mobs import _filo

_tx = tx


def tx(*a, **k):
    """letra recortada a su caja (la del juego trae aire arriba y descuadra las placas)."""
    im = _tx(*a, **k); b = im.getbbox()
    return im.crop((0, b[1], im.width, b[3])) if b else im

TURQUESA = (72, 226, 220)
ROJO = (255, 96, 84)


def _ic(rel, lado):
    return textura(rel).crop((0, 0, 16, 16)).resize((lado, lado), Image.NEAREST)


def _golpe(dt, t0, d=.22):
    """1 → 0 después de t0: el rebote de entrada."""
    return 1 - suave((dt - t0) / d) if dt >= t0 else 1.


def dial(acciones, buena=None, titulo_="SCULK SENSOR", y=.44):
    """acciones = [(número, "NOMBRE", icono)], una por marca. `buena` = el número que abre: se queda en turquesa y sella OPEN."""
    n, lado, sep = 15, 92, 8
    ancho = n * lado + (n - 1) * sep + 90
    P = panel(ancho, 470, 242)
    t = tx(titulo_, 8, TURQUESA); P.alpha_composite(t, ((ancho - t.width) // 2, 26))
    off, on = _ic("block/deepslate_top.png", lado), _ic("block/sculk.png", lado)
    nums = [tx(str(i + 1), 6, (215, 215, 215)) for i in range(n)]
    iconos = [_ic(a[2], 112) for a in acciones]
    noms = [tx(a[1], 10, BLANCO) for a in acciones]
    abre = _filo(tx("OPEN", 12, VERDE))

    def fn(dt, dur, marcas):
        im = lienzo(); a = env(dt, dur, .22, .3); p = P.copy(); d = ImageDraw.Draw(p)
        act = max((i for i in range(len(acciones)) if dt >= _m(marcas, i, .4 + 1.5 * i)), default=-1)
        for i in range(n):
            x = 45 + i * (lado + sep); hit = act >= 0 and i + 1 == acciones[act][0]
            p.paste(on if hit else off, (x, 300))
            if hit:
                g = _golpe(dt, _m(marcas, act, .4 + 1.5 * act)); c = AMARILLO if acciones[act][0] != buena else TURQUESA
                for k in range(6): d.rectangle((x - 3 - k, 297 - k, x + lado + 2 + k, 302 + lado + k), outline=c + (255,))
                r = int(24 + 60 * g)                                             # la onda que llega a ese nivel
                d.rectangle((x + lado // 2 - r, 300 + lado // 2 - r, x + lado // 2 + r, 300 + lado // 2 + r), outline=c + (int(255 * g),), width=5)
            q = nums[i]; p.alpha_composite(q, (x + (lado - q.width) // 2, 408))
        if act >= 0:
            t0 = _m(marcas, act, .4 + 1.5 * act); g = _golpe(dt, t0); nom = noms[act]
            tot = 112 + 26 + nom.width; x0 = (ancho - tot) // 2
            p.alpha_composite(iconos[act], (x0, int(136 - 26 * g))); p.alpha_composite(nom, (x0 + 138, 160))
        pon(im, p, W / 2, H * y, a)
        if act >= 0 and acciones[act][0] == buena:
            t0 = _m(marcas, act, .4 + 1.5 * act) + .45
            if dt > t0:
                s = 1 + 1.2 * _golpe(dt, t0, .18); o = abre.resize((int(abre.width * s), int(abre.height * s)), Image.NEAREST)
                pon(im, o, W / 2 + ancho / 2 - 190, H * y - 215, a * clamp((dt - t0) / .08))
        return bgra(im)
    return fn


def horno(x=.5, y=.42, esc=6, resta=True):
    """marcas: 0 pala · 1 pizarra (cuenta a 24) · 2 señal 7 · 3 resta · 4 queda 1. La interfaz es la textura del juego."""
    gui = grande(textura("gui/container/furnace.png").crop((0, 0, 176, 82)), esc)
    t = tx("Furnace", esc, (64, 64, 64), sombra=False); gui.alpha_composite(t, ((gui.width - t.width) // 2, 5 * esc))
    pala, piz = _ic("item/wooden_shovel.png", 16 * esc), _ic("block/deepslate.png", 14 * esc)
    seis = tx("SIGNAL", 7, (225, 225, 225)); siete = _filo(tx("7", 20, ROJO))
    igual = [_filo(tx(s, 17, c)) for s, c in (("8", TURQUESA), ("-", BLANCO), ("7", ROJO), ("=", BLANCO), ("1", VERDE))]

    def fn(dt, dur, marcas):
        im = lienzo(); a = env(dt, dur, .22, .3); g = gui.copy()
        t0, t1, t2, t3, t4 = (_m(marcas, i, p) for i, p in enumerate((.6, 1.6, 4., 6., 7.5)))
        if dt >= t0: g.alpha_composite(pala, (56 * esc, int(53 * esc - 60 * _golpe(dt, t0))))
        if dt >= t1:
            g.alpha_composite(piz, (117 * esc, int(36 * esc - 60 * _golpe(dt, t1))))
            q = tx(str(max(1, int(round(24 * suave((dt - t1) / .7))))), esc, BLANCO); g.alpha_composite(q, (133 * esc - q.width, 45 * esc))
        gx, gy = W * x, H * y; pon(im, g, gx, gy, a)
        d = ImageDraw.Draw(im)
        d.rectangle((gx - g.width / 2 - 4, gy - g.height / 2 - 4, gx + g.width / 2 + 3, gy + g.height / 2 + 3), outline=(0, 0, 0, int(255 * a)), width=5)
        if dt >= t2 and (dt < t3 or not resta):
            b = panel(560, 190, 244); b.alpha_composite(seis, (44, (190 - seis.height) // 2)); b.alpha_composite(siete, (400, (190 - siete.height) // 2))
            pon(im, b, gx, gy + g.height / 2 + 128 + 40 * _golpe(dt, t2), a * clamp((dt - t2) / .12))
        elif resta and dt >= t3:
            b = panel(860, 210, 246); xs = (95, 260, 425, 590, 755)
            for i, s in enumerate(igual):
                ti = t3 + .22 * i if i < 3 else t4 + .15 * (i - 3)
                if dt >= ti: pon(b, s, xs[i], 105 - 40 * _golpe(dt, ti, .16), clamp((dt - ti) / .08))
            pon(im, b, gx, gy + g.height / 2 + 138, a)
        return bgra(im)
    return fn


def _planta(clave, lado, datos):
    """plano visto desde arriba con el color medio de cada bloque (de los .nbt reales; se hornea en planos.json)."""
    m = np.array(datos[clave], np.uint8); im = Image.fromarray(m, "RGBA"); k = max(1, lado // max(im.size))
    return grande(im, k)


def archivos(nombres, planos, ruta="structure/ancient_city/structures", x=.5, y=.46):
    """nombres = [archivo sin extensión], una marca por nombre. `planos` = planos.json del video."""
    datos = json.load(open(planos, encoding="utf-8")); fila = 104; ancho = 1500
    P = panel(ancho, 130 + fila * len(nombres) + 24, 246); d0 = ImageDraw.Draw(P)
    d0.rectangle((6, 6, ancho - 7, 92), fill=(44, 46, 58, 255)); P.alpha_composite(tx(ruta, 6, (225, 225, 225)), (36, 28))
    T = [tx(n + ".nbt", 9, (170, 172, 184)) for n in nombres]; B = [tx(n + ".nbt", 9, BLANCO) for n in nombres]
    pl = [_planta(n, 430, datos) for n in nombres]; hoja = _ic("item/map.png", 72); xp = 1190; T_ALTO = 63

    def fn(dt, dur, marcas):
        im = lienzo(); a = env(dt, dur, .22, .3); p = P.copy(); d = ImageDraw.Draw(p)
        act = max((i for i in range(len(nombres)) if dt >= _m(marcas, i, .5 + .8 * i)), default=-1)
        for i in range(len(nombres)):
            yy = 116 + i * fila; k = suave((dt - .05 * i) / .2)
            if i == act: d.rectangle((14, yy - 6, 900, yy + fila - 14), fill=(28, 104, 112, 255), outline=TURQUESA + (255,), width=4)
            q = B[i] if i == act else T[i]; pon(p, hoja, 34, yy + 6, k, False); pon(p, q, 130, yy + (fila - 20 - T_ALTO) // 2, k, False)
        if act >= 0:
            t0 = _m(marcas, act, .5 + .8 * act); m = pl[act]; r = suave((dt - t0) / .35)
            m2 = m.crop((0, 0, m.width, max(1, int(m.height * r)))); p.alpha_composite(m2, (xp - m.width // 2, max(100, 104 + (p.height - 118 - m.height) // 2)))
        pon(im, p, W * x, H * y, a); return bgra(im)
    return fn


def perdida(id_="mysterious_frame", x=.5, y=.40, lado=460):
    """marcas: 0 aparece el bloque · 1 se escribe el ID."""
    c = 8; q = lado // c
    pre = tx("minecraft:", 9, GRIS)

    def fn(dt, dur, marcas):
        im = lienzo(); a = env(dt, dur, .1, .3); t0, t1 = _m(marcas, 0, 0.), _m(marcas, 1, 2.)
        b = Image.new("RGBA", (q * c + 20, q * c + 20), (0, 0, 0, 255)); d = ImageDraw.Draw(b)
        orden = np.random.default_rng(4).permutation(c * c); ve = int(clamp((dt - t0) / .7) * c * c)
        for k in orden[:ve]:
            i, j = int(k % c), int(k // c); col = (248, 0, 248, 255) if (i // 4 + j // 4) % 2 else (0, 0, 0, 255)
            d.rectangle((10 + i * q, 10 + j * q, 9 + (i + 1) * q, 9 + (j + 1) * q), fill=col)
        d.rectangle((0, 0, b.width - 1, b.height - 1), outline=(235, 235, 235, 255), width=6)
        if ve: pon(im, b, W * x, H * y, a)
        if dt >= t1:
            n = int(clamp((dt - t1) / .8) * len(id_)); s = tx(id_[:n] + ("_" if int(dt * 3) % 2 and n < len(id_) else ""), 13, BLANCO) if n else None
            full = tx(id_, 13, BLANCO).width; cw = max(full, pre.width) + 90; pl = panel(cw, 236, 246)
            pl.alpha_composite(pre, (45, 30))
            if s: pl.alpha_composite(s, (45, 116))
            pon(im, pl, W * x, H * y + lado / 2 + 150, a * clamp((dt - t1) / .1))
        return bgra(im)
    return fn


ARCO = [(232, 60, 60), (240, 140, 46), (245, 214, 66), (110, 214, 74), (66, 210, 196), (72, 134, 240), (110, 84, 226), (186, 78, 222)]


def notas(y=.80, lado=150, paso=.24, titulo_=None):
    """ocho note blocks; marcas[0] = primera nota. Cada uno salta y suelta su nota de color."""
    nb = _ic("block/note_block.png", lado); no = textura("particle/note.png")
    np_ = np.asarray(no.crop((0, 0, no.width, no.width)).resize((96, 96), Image.NEAREST)).copy()
    N = []
    for c in ARCO:
        k = np_.astype(np.float32).copy(); k[..., :3] = np.array(c); N.append(_filo(Image.fromarray(k.astype(np.uint8), "RGBA"), 3, 5))
    et = halo(tx(titulo_, 9, BLANCO)) if titulo_ else None
    sep = 26; x0 = (W - 8 * lado - 7 * sep) // 2

    def fn(dt, dur, marcas):
        im = lienzo(); d = ImageDraw.Draw(im); a = env(dt, dur, .2, .3); t0 = _m(marcas, 0, .5)
        for i, c in enumerate(ARCO):
            ti = t0 + i * paso; xx = x0 + i * (lado + sep); yy = H * y - lado / 2; on = dt >= ti
            salta = 30 * abs(np.sin(clamp((dt - ti) / .24) * np.pi)) if on else 0
            pon(im, nb, xx, yy - salta, a, False)
            col = c if on else (70, 70, 76)
            d.rectangle((xx - 5, yy - salta - 5, xx + lado + 4, yy - salta + lado + 4), outline=(0, 0, 0, int(255 * a)), width=5)
            d.rectangle((xx, yy + lado + 12, xx + lado, yy + lado + 34), fill=col + (int(255 * a),), outline=(0, 0, 0, int(255 * a)), width=4)
            if on:
                u = clamp((dt - ti) / 1.5)
                if u < 1: pon(im, N[i], xx + lado / 2, yy - 60 - 90 * u, a * suave((1 - u) / .35))
        if et: pon(im, et, W / 2, H * y - lado / 2 - 230, a)
        return bgra(im)
    return fn


def codigo(archivos_, trozo, grande_, titulo_, x=.5, y=.42):
    """archivos_ = renglones con el texto real; `trozo` = lo que se subraya (marca 0); `grande_` = el nombre que se despega (marca 1)."""
    esc = 6
    while max(tx(s, esc).width for s in archivos_) > 1560: esc -= 1
    ancho = max(tx(s, esc).width for s in archivos_) + 110; fila = 84
    P = panel(ancho, 120 + fila * len(archivos_) + 16, 246); t = tx(titulo_, 6, TURQUESA); P.alpha_composite(t, (50, 32))
    R = [tx(s, esc, (205, 207, 216)) for s in archivos_]; Z = tx(trozo, esc, AMARILLO); G = _filo(tx(grande_, 17, AMARILLO))
    xs = [tx(s.split(trozo)[0], esc).width if trozo in s else None for s in archivos_]

    def fn(dt, dur, marcas):
        im = lienzo(); a = env(dt, dur, .2, .3); p = P.copy(); d = ImageDraw.Draw(p); t0, t1 = _m(marcas, 0, 2.), _m(marcas, 1, 3.5)
        for i, r in enumerate(R):
            k = suave((dt - .12 * i) / .2); yy = 118 + i * fila; pon(p, r, 50, yy, k, False)
            if xs[i] is not None and dt >= t0:
                w = int(Z.width * suave((dt - t0 - .08 * i) / .3)); d.rectangle((48 + xs[i], yy - 8, 52 + xs[i] + w, yy + 58), fill=(96, 74, 0, 255))
                if w > 2: p.alpha_composite(Z.crop((0, 0, w, Z.height)), (50 + xs[i], yy))
        pon(im, p, W * x, H * y, a)
        if dt >= t1:
            s = 1 + .5 * _golpe(dt, t1); g = G.resize((int(G.width * s), int(G.height * s)), Image.NEAREST)
            b = panel(G.width + 120, G.height + 60, 248); pon(im, b, W * x, H * y + P.height / 2 + 120, a * clamp((dt - t1) / .1)); pon(im, g, W * x, H * y + P.height / 2 + 120, a * clamp((dt - t1) / .1))
        return bgra(im)
    return fn
