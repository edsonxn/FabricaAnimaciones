# -*- coding: utf-8 -*-
"""ANIMACIONES VERTICALES de Neon Swamp Files (31-dic-2026, short del búnker 3612; §R48). Contrato de mg_neon: fn(dt, dur, marcas) → BGRA.
  codigo(cifras)       pantalla de la cerradura: cada cifra se prende con su palabra y el aviso rojo la tacha   [una por cifra, aviso]
  fotocopia()          la barra de luz de una copiadora barre a una persona y deja otra idéntica al lado         [barre, copia]
  estado(nombre)       monitor de signos: línea plana y FOUND DEAD → late y se vuelve ALIVE                       [revive]
  elige()              pantalla de «elige personaje»: tu ficha está tachada en el búnker y la otra parpadea        [tachada, duda]"""
import math
import numpy as np
from PIL import Image, ImageDraw
from mg_neon import fu, cl, eo, ajusta, bgra, sal, placa, tubo, chispazo, ROSA, TURQ, AMBAR, VERDE, ROJO, BLANCO, HUESO, NOCHE
from mg_neon_escenas import _m, _su, _luz, _persona
M = 26


def codigo(cifras="3612", w=840, h=380, aviso="DON'T"):
    n = len(cifras); L = (w - 100) / n
    def fn(dt, dur, marcas):
        b = _m(marcas, n, dur * .75); mal = dt >= b; col = ROJO if mal else VERDE; im = placa(w, h, col, 240); d = ImageDraw.Draw(im)
        sx = 9 * math.exp(-(dt - b) * 6) * math.sin(dt * 70) if mal else 0
        d.text((M + 50, M + 48), "FRAMPTON BUNKER", HUESO, fu("m", 34), "lm"); d.text((M + w - 50, M + 48), aviso if mal else "ENTER CODE", col, fu("m", 34), "rm")
        for i, c in enumerate(cifras):
            t = _m(marcas, i, .4 + i * .3); x = M + 50 + L * (i + .5) + sx; on = dt >= t; f = cl((dt - t) / .25)
            d.rounded_rectangle((x - L / 2 + 10, M + 88, x + L / 2 - 10, M + h - 34), 18, fill=(6, 22, 16, 255) if not mal else (32, 6, 14, 255), outline=(col if on else (70, 84, 92)) + (255,), width=5)
            if on:
                if f < 1: _luz(im, (x, M + 210), 190, col, 1 - f)
                tubo(im, (x, M + 214), c, fu("an", int(200 + 60 * (1 - eo(f)))), col, 1., "mm"); d = ImageDraw.Draw(im)
            elif int(dt * 3) % 2 == 0 and (i == 0 or dt >= _m(marcas, i - 1, 0)): d.rectangle((x - 34, M + 292, x + 34, M + 302), fill=VERDE + (255,))
        if mal:
            f = eo((dt - b) / .2); d.line((M + 40, M + h - 60, M + 40 + (w - 80) * f, M + h - 60 - (h - 170) * f), fill=ROJO + (255,), width=20)
        return bgra(im, sal(dt, dur, .08))
    return fn


def fotocopia(w=860, h=560):
    def fn(dt, dur, marcas):
        a, b = _m(marcas, 0, .5), _m(marcas, 1, dur * .6); im = placa(w, h, VERDE, 236); d = ImageDraw.Draw(im); by = M + h - 118; ph = 330; q = cl((dt - a) / max(.4, b - a)); s = _su((dt - b) / .55)
        cx = M + w / 2; dx = 205 * s; p = _persona(ph, (232, 238, 246)); top = by - ph
        d.rounded_rectangle((M + 44, by + 2, M + w - 44, by + 30), 10, fill=(28, 56, 50, 255), outline=VERDE + (255,), width=3)
        if s > 0:
            g = _persona(ph, (120, 255, 170)); _luz(im, (cx + dx, by - ph / 2), 230, VERDE, .5); im.alpha_composite(g, (int(cx + dx - g.width / 2), top))
        im.alpha_composite(p, (int(cx - dx - p.width / 2), top)); d = ImageDraw.Draw(im)
        if 0 < q < 1:
            y = top + ph * (1 - abs(1 - 2 * q)); _luz(im, (cx, y), 260, (170, 255, 205), .9); d = ImageDraw.Draw(im); d.rectangle((cx - 190, y - 5, cx + 190, y + 5), fill=(236, 255, 244, 255))
        if s > .6:
            for sg, t, c in ((-1, "ORIGINAL", HUESO), (1, "COPY", VERDE)): d.text((cx + sg * 205, by + 66), t, c, fu("x", 44), "mm")
        tubo(im, (cx, M + 60), "COPIES PEOPLE", ajusta("COPIES PEOPLE", "an", 74, w - 90), VERDE, chispazo(dt, .08, 4), "mm"); return bgra(im, sal(dt, dur))
    return fn


def estado(nombre="DR. MERLE", w=880, h=300):
    X = np.linspace(0, 1, 300)
    def fn(dt, dur, marcas):
        a = _m(marcas, 0, dur * .4); v = dt >= a; col = VERDE if v else ROJO; im = placa(w, h, col, 240); d = ImageDraw.Draw(im)
        d.text((M + 40, M + 58), nombre, BLANCO, fu("an", 72), "lm"); t = "ALIVE" if v else "FOUND DEAD"; tubo(im, (M + w - 40, M + 58), t, fu("an", 72), col, chispazo(dt, a if v else 0, 6), "rm"); d = ImageDraw.Draw(im)
        for i in range(1, 12): d.line((M + i * w / 12, M + 116, M + i * w / 12, M + h - 16), fill=(44, 52, 74, 255), width=2)
        f = (dt * .55) % 1; u = (X * 3 + 0) % 1; lat = np.exp(-((u - .5) / .022) ** 2) * 78 - np.exp(-((u - .56) / .02) ** 2) * 40 + np.exp(-((u - .72) / .05) ** 2) * 14
        k = cl((dt - a) / .3) if v else 0; Y = M + 212 - lat * k; vis = cl(1.0) ; xs = M + 20 + X * (w - 40); c = int(f * 299)
        P = list(zip(xs, Y)); hu = 16
        if c > 1: d.line(P[:c], fill=col + (255,), width=7, joint="curve")
        if c + hu < 298: d.line(P[c + hu:], fill=tuple(int(q * .62) for q in col) + (255,), width=6, joint="curve")
        _luz(im, P[c], 44, col, 1.); return bgra(im, sal(dt, dur, .12))
    return fn


def elige(w=900, h=560):
    def fn(dt, dur, marcas):
        a, b = _m(marcas, 0, .5), _m(marcas, 1, dur * .5); im = placa(w, h, ROSA, 240); d = ImageDraw.Draw(im); tw = (w - 120) / 2
        tubo(im, (M + w / 2, M + 62), "WHO ARE YOU PLAYING AS?", ajusta("WHO ARE YOU PLAYING AS?", "an", 74, w - 80), ROSA, chispazo(dt, .05, 3), "mm"); d = ImageDraw.Draw(im)
        for i, (t, c) in enumerate((("YOU · IN THE BUNKER", ROJO), ("YOU · RIGHT NOW", TURQ))):
            x0 = M + 40 + i * (tw + 40); y0, y1 = M + 108, M + h - 30; sel = (dt >= b) == bool(i); pul = .5 + .5 * math.sin(dt * 9)
            d.rounded_rectangle((x0, y0, x0 + tw, y1), 20, fill=(16, 16, 34, 255), outline=(c if sel else (86, 88, 112)) + (255,), width=int(5 + 5 * pul * sel))
            p = _persona(300, (232, 238, 246) if i else (150, 150, 168)); im.alpha_composite(p, (int(x0 + tw / 2 - p.width / 2), int(y0 + 18))); d = ImageDraw.Draw(im)
            d.text((x0 + tw / 2, y1 - 36), t, c, ajusta(t, "x", 36, tw - 24), "mm")
            if i == 0 and dt >= a:
                f = eo((dt - a) / .22); g = eo((dt - a - .12) / .22); q = 34
                d.line((x0 + q, y0 + q, x0 + q + (tw - 2 * q) * f, y0 + q + 270 * f), fill=ROJO + (255,), width=16)
                if g > 0: d.line((x0 + tw - q, y0 + q, x0 + tw - q - (tw - 2 * q) * g, y0 + q + 270 * g), fill=ROJO + (255,), width=16)
            if i and dt >= b: tubo(im, (x0 + tw / 2, y0 + 160), "?", fu("an", int(230 + 16 * pul)), TURQ, chispazo(dt, b, 8), "mm"); d = ImageDraw.Draw(im)
        return bgra(im, sal(dt, dur))
    return fn
