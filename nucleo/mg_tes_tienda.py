# -*- coding: utf-8 -*-
"""MG NUEVOS de «20 OBJETOS de Skyrim que NUNCA debes vender» (Crónicas de Tamriel, 1-ene-2027; R48). Misma letra y papel de mg_tes.
  etiqueta  FIRMA (una por puesto): etiqueta de precio colgada de su cordel; en la marca se voltea y atrás dice para qué servía o quién lo esperaba
  fragua    los ingredientes giran sobre el brasero, caen al centro y del fogonazo sale el resultado
  animales  retratos de las bestias que el juego cuenta como animal: a cada una le cae su chapa en la oreja
  tercio    un montón de monedas que se parte en tres: dos partes se apagan y la que queda es lo mismo que pagaste
  cajas     pared de cajas fuertes que se abren en ola con su colgante; el contador multiplica
  recompra  una cuerda de precios: lo que te dieron y lo que te cobran por devolvértelo, con las rebajas tachadas
  recibo    el ticket largo con los veinte objetos, que sale de la ranura (cuadro para captura)
Todas devuelven fn(dt, dur, marcas) → BGRA, como el resto del kit.
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import mg_tes as T
from mg_tes import HUESO, ORO, SANGRE, _ancho_track, _cabe, _cara, _eo, _hoja_papel, _humo, _libre, _num, _pega, _pop, _remate, _salida, _texto, fuente
from mg_tes_casos import ROJO, TINTA, VERDE, _foto, _sombra, _tinta

_c = {}


def _objeto(ruta, w, h, foco=None):
    """Objeto recortado (transparente) o, si la imagen trae fondo, foto encuadrada."""
    k = ("obj", ruta, w, h, foco)
    if k not in _c:
        im = Image.open(ruta).convert("RGBA")
        if foco is None and (np.asarray(im)[..., 3] < 10).mean() > .1:
            _c[k] = _libre(ruta, w, h)
        else:
            _c[k] = _foto(ruta, w, h, foco or (.5, .5, 1.0))
    return _c[k]


def _moneda(d, x, y, r, a=255, apagada=False):
    c, b = ((96, 92, 86), (52, 50, 47)) if apagada else ((226, 184, 84), (120, 78, 20))
    d.ellipse((x - r, y - r * .62 + 5, x + r, y + r * .62 + 5), fill=b + (a,))
    d.ellipse((x - r, y - r * .62, x + r, y + r * .62), fill=c + (a,), outline=b + (a,), width=3)
    d.ellipse((x - r * .6, y - r * .36, x + r * .6, y + r * .36), outline=b + (a,), width=2)


# ------------------------------------------------------------------ FIRMA: la etiqueta de precio
def etiqueta(numero, nombre, ruta, paga, atras, quien, sello="NO SE VENDE", i_voltea=0, foco=None, color=ROJO, ancho=560):
    """paga = lo que vale en la tienda («1 moneda»); atras = (rótulo, texto) del reverso; quien = (ruta, foco) del retrato de atrás o None."""
    alto = 760

    def papel(cara):
        k = ("et", numero, nombre, cara)
        if k in _c:
            return _c[k]
        im = _hoja_papel(ancho, alto, 200 + numero + cara)
        m = Image.new("L", (ancho, alto), 0)
        ImageDraw.Draw(m).polygon([(130, 8), (ancho - 130, 8), (ancho - 10, 128), (ancho - 10, alto - 10), (10, alto - 10), (10, 128)], fill=255)
        ImageDraw.Draw(m).ellipse((ancho / 2 - 20, 36, ancho / 2 + 20, 76), fill=0)
        im.putalpha(Image.fromarray(np.minimum(np.asarray(im.getchannel("A")), np.asarray(m))))
        d = ImageDraw.Draw(im)
        d.ellipse((ancho / 2 - 30, 26, ancho / 2 + 30, 86), outline=(120, 84, 40, 255), width=9)
        cx = ancho / 2
        if cara == 0:
            d.text((cx, 128), f"OBJETO {numero}" if numero else "GRATIS", font=fuente("Bold Condensed", 40), fill=ROJO + (255,), anchor="mm")
            o = _objeto(ruta, ancho - 120, 290, foco)
            im.alpha_composite(o, (int(cx - o.width / 2), int(306 - o.height / 2)))
            f = _cabe(d, nombre.upper(), "Bold Condensed", 66, ancho - 70)
            d.text((cx, 502), nombre.upper(), font=f, fill=TINTA + (255,), anchor="mm")
            d.line((50, 548, ancho - 50, 548), fill=TINTA + (255,), width=4)
            d.text((cx, 582), "VALE", font=fuente("Bold Condensed", 36), fill=ROJO + (255,), anchor="mm")
            d.text((cx, 656), paga.upper(), font=_cabe(d, paga.upper(), "Bold Condensed", 92, ancho - 70), fill=TINTA + (255,), anchor="mm")
        else:
            rot, tx = atras
            d.text((cx, 128), rot.upper(), font=_cabe(d, rot.upper(), "Bold Condensed", 46, ancho - 150), fill=ROJO + (255,), anchor="mm")
            y = 172
            if quien and quien[1] is None:                      # otro objeto, sin foto
                o = _objeto(quien[0], ancho - 140, 280, None)
                im.alpha_composite(o, (int(cx - o.width / 2), int(y + 145 - o.height / 2)))
            elif quien:
                im.alpha_composite(_foto(quien[0], ancho - 130, 290, quien[1]), (65, y))
                d.rectangle((63, y - 2, ancho - 63, y + 292), outline=TINTA + (255,), width=5)
            else:
                o = _objeto(ruta, ancho - 140, 280, foco)
                im.alpha_composite(o, (int(cx - o.width / 2), int(y + 145 - o.height / 2)))
            lin = T._partir(d, tx.upper(), fuente("Bold Condensed", 52), ancho - 80)
            for q, l in enumerate(lin[:2]):
                d.text((cx, 510 + q * 54), l, font=fuente("Bold Condensed", 52), fill=TINTA + (255,), anchor="mm")
        _c[k] = im
        return im

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        t = dt - mk[i_voltea]
        u = max(0.0, min(1.0, t / .5))
        u = u * u * (3 - 2 * u)
        ang = math.pi * u
        atr = u >= .5
        im = papel(1 if atr else 0).copy()
        if atr and t > .75:
            _tinta(im, ancho / 2, 664, sello, (t - .75) / .3, color, -5, 66, ancho - 120)
        ax = abs(math.cos(ang))
        if 0 < u < 1:                                                 # volteo sobre el eje vertical, con sombra de canto
            a = np.asarray(im, np.float32).copy()
            a[..., :3] *= .55 + .45 * ax
            w = max(6, int(ancho * ax))
            r = Image.fromarray(a.astype(np.uint8), "RGBA").resize((w, alto), Image.BILINEAR)
            im = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
            im.alpha_composite(r, ((ancho - w) // 2, 0))
        im, P = _sombra(im)
        L = Image.new("RGBA", (im.width, im.height + 90), (0, 0, 0, 0))
        L.alpha_composite(im, (0, 90))
        d = ImageDraw.Draw(L)
        cx, y1 = P + ancho / 2, P + 90 + 56
        for dx, c, w in ((3, (40, 26, 12), 9), (0, (196, 160, 104), 6)):                          # cordel
            d.line([(cx - 34 + dx, 0), (cx - 6 + dx, y1)], fill=c + (255,), width=w)
            d.line([(cx + 34 + dx, 0), (cx + 6 + dx, y1)], fill=c + (255,), width=w)
        g = 12 * math.exp(-2.3 * dt) * math.cos(6.0 * dt) + .8 * math.sin(dt * 1.4)
        if t > 0:
            g += 4 * math.exp(-3 * t) * math.sin(9 * t)
        L = L.rotate(g, resample=Image.BICUBIC, center=(cx, 4))
        return _salida(L, dt, pop=False)
    return fn


# ------------------------------------------------------------------ la fragua de los atronachs
def fragua(titulo, ingredientes, resultado, i_funde, remate=None, ancho=1560):
    """ingredientes = [(ruta, nombre, marca)]; resultado = (ruta, nombre, foco|None). Giran sobre el brasero y en i_funde caen al centro."""
    alto = 760
    n = len(ingredientes)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 8
        h = 104 + alto + (76 if remate else 0)
        im, M = _humo(ancho, h, titulo)
        cx, cy = M + ancho / 2, M + 104 + alto * .50
        tf = dt - mk[i_funde]
        u = _eo(tf / .8) if tf > 0 else 0.0
        fulg = math.exp(-2.2 * (tf - .6)) if tf > .6 else 0.0
        d = ImageDraw.Draw(im)
        # brasero: aro de piedra visto en escorzo y brasas que respiran
        cal = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(cal)
        b = .55 + .12 * math.sin(dt * 5) + .7 * u + fulg
        for r, c in ((250, (120, 30, 8)), (180, (210, 74, 14)), (110, (255, 168, 54))):
            r *= 1 + .5 * fulg
            dc.ellipse((cx - r, cy - r * .5, cx + r, cy + r * .5), fill=c + (int(min(235, 130 * b)),))
        im.alpha_composite(cal.filter(ImageFilter.GaussianBlur(26)))
        d = ImageDraw.Draw(im)
        for q in range(24):
            g = q * math.tau / 24 + dt * .10
            x, y = cx + 330 * math.cos(g), cy + 168 * math.sin(g)
            k = .55 + .45 * math.sin(g)
            d.polygon([(x - 34, y - 13), (x + 30, y - 16), (x + 36, y + 14), (x - 30, y + 18)], fill=(int(70 + 46 * k), int(62 + 40 * k), int(54 + 34 * k), 255), outline=(20, 16, 12, 255))
        rng = np.random.default_rng(7)
        for q in range(34):                                            # chispas que suben
            v, f0, x0 = rng.uniform(.5, 1.2), rng.uniform(0, 1), rng.uniform(-170, 170)
            p = (dt * v + f0) % 1
            r = (1 - p) * 5 * (1 + fulg)
            x, y = cx + x0 * (1 - .3 * p) + 14 * math.sin(6 * p + q), cy - p * (270 + 120 * fulg)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, int(210 - 120 * p), 60, int(255 * (1 - p))))
        orden = []
        for q, (ruta, nom, i) in enumerate(ingredientes):
            t = dt - mk[i]
            if t <= 0 or u >= 1:
                continue
            g = -math.pi / 2 + (q + .5) * math.tau / n + .22 * math.sin(dt * .5) + 2.6 * u * u
            R = 1 - u
            orden.append((math.sin(g) * R, q, t, g, R))
        for _, q, t, g, R in sorted(orden):
            ruta, nom, i = ingredientes[q]
            s = _pop(t, .4) * (1 - .6 * u)
            x, y = cx + 540 * R * math.cos(g), cy + 196 * R * math.sin(g) - 24 - 10 * math.sin(dt * 2 + q)
            o = _objeto(ruta, 236, 200)
            o = o.resize((max(2, int(o.width * s)), max(2, int(o.height * s))), Image.BILINEAR)
            im.alpha_composite(o, (int(x - o.width / 2), int(y - o.height / 2)))
            if u < .1:
                d = ImageDraw.Draw(im)
                f = fuente("Bold Condensed", 42)
                tw = d.textlength(nom.upper(), font=f) / 2 + 16
                d.rounded_rectangle((x - tw, y + 108, x + tw, y + 160), 8, fill=(14, 11, 9, 255), outline=ORO + (255,), width=2)
                d.text((x, y + 135), nom.upper(), font=f, fill=HUESO + (255,), anchor="mm")
        if tf > .6:
            s = _pop(tf - .6, .5)
            o = _objeto(resultado[0], 620, 430, resultado[2] if len(resultado) > 2 else None)
            o = o.resize((max(2, int(o.width * s)), max(2, int(o.height * s))), Image.BILINEAR)
            im.alpha_composite(o, (int(cx - o.width / 2), int(cy - 70 - o.height / 2 - 8 * math.sin(dt * 2))))
            d = ImageDraw.Draw(im)
            if s > .2:
                f = fuente("Bold Condensed", max(8, int(62 * min(1, s))))
                tw = d.textlength(resultado[1].upper(), font=f) / 2 + 28
                d.rounded_rectangle((cx - tw, cy + 212, cx + tw, cy + 292), 10, fill=(14, 11, 9, 255), outline=ORO + (255,), width=3)
                d.text((cx, cy + 253), resultado[1].upper(), font=f, fill=ORO + (255,), anchor="mm")
        _remate(ImageDraw.Draw(im), M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ ¿qué es un animal?
def animales(titulo, bestias, remate=None, ancho=1760, chapa="ANIMAL"):
    """bestias = [(ruta, nombre, foco, marca)]: fichas de guardabosques; en su marca cae la chapa."""
    n, alto = len(bestias), 560
    cw = (ancho - 60) / n

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        h = 104 + alto + (80 if remate else 0)
        im, M = _humo(ancho, h, titulo)
        for q, (ruta, nom, foco, i) in enumerate(bestias):
            ta = dt - .12 * q
            if ta <= 0:
                continue
            t = dt - mk[i]
            w, hh = int(cw - 22), alto - 30
            p = _hoja_papel(w, hh, 300 + q)
            d = ImageDraw.Draw(p)
            p.alpha_composite(_foto(ruta, w - 48, 336, foco), (24, 26))
            d.rectangle((22, 24, w - 23, 364), outline=TINTA + (255,), width=5)
            d.text((w / 2, 408), nom.upper(), font=_cabe(d, nom.upper(), "Bold Condensed", 52, w - 40), fill=TINTA + (255,), anchor="mm")
            if t > 0:
                _tinta(p, w / 2, 474, chapa, t / .28, VERDE, -4, 58, w - 60)
            else:
                d.text((w / 2, 474), "¿?", font=fuente("Bold Condensed", 62), fill=ROJO + (255,), anchor="mm")
            g = (-1.6, 1.2, -.8, 1.8, -1.2)[q % 5] + (3 * math.exp(-6 * t) * math.sin(26 * t) if t > 0 else 0)
            p = p.rotate(g, resample=Image.BICUBIC, expand=True)
            y = M + 104 + 10 + 120 * (1 - _eo(ta / .4))
            _pega(im, p, int(M + 30 + q * cw + 11 - (p.width - w) / 2), int(y - (p.height - hh) / 2), _eo(ta / .3))
        _remate(ImageDraw.Draw(im), M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ la tercera parte
def tercio(titulo, objeto, pagaste, vale, i_vale=1, i_tercio=2, i_igual=3, remate=None, ancho=1640):
    """Columna de lo que pagaste (pagaste monedas) y, al lado, lo que vale repartido en tres columnas: dos se apagan."""
    alto = 620
    fil = 10

    def columna(d, x, y0, n, t, apagada=False):
        for k in range(n):
            tk = t - k * .03
            if tk <= 0:
                continue
            y = y0 - k * 24 - 90 * (1 - _eo(tk / .25))
            _moneda(d, x, y, 62, int(255 * _eo(tk / .15)), apagada)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        h = 104 + alto + (80 if remate else 0)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        y0 = M + 104 + 430
        xa = M + 210
        columna(d, xa, y0, fil, dt - mk[0])
        t = dt - mk[0]
        if t > 0:
            _texto(d, (xa, y0 + 84), "PAGASTE", fuente("Bold Condensed", 44), HUESO, "mm", 255 * _eo(t / .3), 2)
            _texto(d, (xa, y0 + 146), _num(pagaste), fuente("Bold Condensed", 84), ORO, "mm", 255 * _eo(t / .3))
        o = _objeto(objeto, 300, 330)
        im.alpha_composite(o, (int(M + 520 - o.width / 2), int(y0 - 130 - o.height / 2 + 6 * math.sin(dt * 2))))
        d = ImageDraw.Draw(im)
        xs = [M + ancho - 800 + q * 250 for q in range(3)]
        tv, tt, ti = dt - mk[i_vale], dt - mk[i_tercio], dt - mk[i_igual]
        if tv > 0:
            for q, x in enumerate(xs):
                columna(d, x, y0, fil, tv - q * .15, apagada=tt > 0 and q > 0)
            if tt <= 0:
                _texto(d, (xs[1], y0 + 84), "VALE", fuente("Bold Condensed", 44), HUESO, "mm", 255 * _eo(tv / .3), 2)
                _texto(d, (xs[1], y0 + 146), _num(vale), fuente("Bold Condensed", 84), ORO, "mm", 255 * _eo(tv / .3))
            else:
                _texto(d, (xs[0], y0 + 84), "TE PAGAN", fuente("Bold Condensed", 44), HUESO, "mm", 255, 2)
                _texto(d, (xs[0], y0 + 146), _num(vale / 3), fuente("Bold Condensed", 84), ORO, "mm")
                _texto(d, ((xs[1] + xs[2]) / 2, y0 + 84), "SE LO QUEDA", fuente("Bold Condensed", 44), T.SANGRE_LETRA, "mm", 255, 2)
                _texto(d, ((xs[1] + xs[2]) / 2, y0 + 146), "EL MERCADER", fuente("Bold Condensed", 60), T.SANGRE_LETRA, "mm")
        if ti > 0:                                                    # la línea que une las dos columnas iguales
            u = _eo(ti / .5)
            yy = y0 - (fil - 1) * 24 - 62
            d.line((xa, yy, xa + (xs[0] - xa) * u, yy), fill=ORO + (255,), width=7)
            for x in (xa, xs[0]) if u >= 1 else (xa,):
                d.line((x - 60, yy, x + 60, yy), fill=ORO + (255,), width=12)
        _remate(d, M, ancho, h, remate, dt, mk, ORO)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ treinta y tres cajas fuertes
def _amuleto(ruta, w, h):
    """Un colgante es casi todo cadena: se toma solo la mitad de abajo, donde está la pieza."""
    im = Image.open(ruta).convert("RGBA")
    bb = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
    im = im.crop(bb)
    im = im.crop((0, int(im.height * .55), im.width, im.height))
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox())
    e = min(w / im.width, h / im.height)
    return im.resize((max(2, int(im.width * e)), max(2, int(im.height * e))), Image.LANCZOS)


def cajas(titulo, n, colgante, precio, i_abre=0, i_suma=1, remate=None, cols=11, ancho=1700):
    filas = math.ceil(n / cols)
    cw = (ancho - 60) / cols
    ch = 168

    def caja(w, h, abre):
        k = ("caja", w, h, int(abre * 12))
        if k not in _c:
            S = 2
            im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            d.rounded_rectangle((4, 4, w * S - 4, h * S - 4), 16, fill=(34, 32, 32, 255), outline=(120, 112, 100, 255), width=8)
            d.rectangle((26, 26, w * S - 26, h * S - 26), fill=(86, 66, 44, 255))
            if abre > .5:
                o = _amuleto(colgante, (w - 30) * S, (h - 30) * S)
                im.alpha_composite(o, (w * S // 2 - o.width // 2, h * S // 2 - o.height // 2))
            d = ImageDraw.Draw(im)
            pw = (w * S - 52) * (1 - abre * .84)                       # la puerta se abre hacia la izquierda
            d.polygon([(26, 26), (26 + pw, 26 - 12 * abre), (26 + pw, h * S - 26 + 12 * abre), (26, h * S - 26)], fill=(84, 78, 72, 255), outline=(150, 140, 124, 255))
            if abre < .5:
                r = 30 * (1 - abre)
                cx, cy = 26 + pw * .62, h * S / 2
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(150, 122, 70, 255), outline=(40, 30, 16, 255), width=5)
                for g in (0, 2.09, 4.19):
                    d.line((cx, cy, cx + r * 1.3 * math.cos(g + abre * 6), cy + r * 1.3 * math.sin(g + abre * 6)), fill=(40, 30, 16, 255), width=8)
            _c[k] = im.resize((w, h), Image.LANCZOS)
        return _c[k]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        h = 104 + filas * ch + 170 + (74 if remate else 0)
        im, M = _humo(ancho, h, titulo)
        t, ts = dt - mk[i_abre], dt - mk[i_suma]
        ab = 0
        for q in range(n):
            f, c = divmod(q, cols)
            a = _eo((t - (c + f * 1.5) * .07) / .35)
            ab += a > .5
            im.alpha_composite(caja(int(cw - 12), ch - 12, a), (int(M + 30 + c * cw + 6), int(M + 104 + f * ch)))
        d = ImageDraw.Draw(im)
        y = M + 104 + filas * ch + 84
        v = int(n * _eo(ts / 1.3)) if ts > 0 else 0
        if ts > 0:
            s = f"{v} × {precio} ="
            _texto(d, (M + ancho / 2 - 20, y), s, fuente("Bold Condensed", 78), HUESO, "rm", 255 * _eo(ts / .2))
            _texto(d, (M + ancho / 2 + 20, y), _num(v * precio), fuente("Bold Condensed", 124), ORO, "lm", 255 * _eo(ts / .2))
        elif ab:
            _texto(d, (M + ancho / 2, y), f"{ab} CAJAS FUERTES", fuente("Bold Condensed", 84), HUESO, "mm", track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ vender por dos mil, recomprar por cuatro mil
def recompra(titulo, retrato, foco, objeto, vendes, precios, remate=None, ancho=1700):
    """vendes = (rótulo, cifra, marca); precios = [(rótulo, cifra, marca)] de arriba abajo: cada uno tacha al anterior y abajo sale tu saldo."""
    alto = 130 + 140 * len(precios) + 130

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 8
        h = 104 + alto + (76 if remate else 0)
        im, M = _humo(ancho, h, titulo)
        D = 330
        r = _cara(retrato, D, foco)
        im.alpha_composite(r, (M + 60, M + 130))
        d = ImageDraw.Draw(im)
        d.ellipse((M + 56, M + 126, M + 64 + D, M + 134 + D), outline=ORO + (255,), width=7)
        o = _objeto(objeto, 400, 190)
        im.alpha_composite(o, (int(M + 60 + D / 2 - o.width / 2), M + 130 + D + 20))
        d = ImageDraw.Draw(im)
        x0, x1 = M + 500, M + ancho - 60
        y = M + 170
        act = None
        t = dt - mk[vendes[2]]
        if t > 0:
            u = _eo(t / .35)
            d.rounded_rectangle((x0, y - 54, x1, y + 54), 12, fill=(22, 44, 26, 255), outline=(120, 196, 128, 255), width=3)
            _texto(d, (x0 + 34, y), vendes[0].upper(), fuente("Bold Condensed", 52), HUESO, "lm", 255 * u)
            _texto(d, (x1 - 34, y), "+" + _num(vendes[1] * u), fuente("Bold Condensed", 86), (150, 226, 156), "rm", 255 * u)
        for q, (rot, v, i) in enumerate(precios):
            t = dt - mk[i]
            if t <= 0:
                break
            act, ta = v, t
            yy = y + 140 * (q + 1)
            u = _eo(t / .35)
            sig = dt - mk[precios[q + 1][2]] if q + 1 < len(precios) else -1
            col = T.SANGRE_LETRA if sig <= 0 else (150, 140, 132)
            d.rounded_rectangle((x0, yy - 54, x1, yy + 54), 12, fill=(44, 18, 16, 255), outline=col + (255,), width=3)
            _texto(d, (x0 + 34, yy), rot.upper(), _cabe(d, rot.upper(), "Bold Condensed", 52, x1 - x0 - 380), HUESO, "lm", 255 * u)
            _texto(d, (x1 - 34, yy), "-" + _num(v), fuente("Bold Condensed", 86), col, "rm", 255 * u)
            if sig > 0:
                lw = d.textlength("-" + _num(v), font=fuente("Bold Condensed", 86))
                d.line((x1 - 34 - lw - 14, yy + 6, x1 - 34 - lw - 14 + (lw + 28) * _eo(sig / .25), yy - 8), fill=SANGRE + (255,), width=12)
        if act is not None:
            yy = y + 140 * (len(precios) + 1) - 4
            s = vendes[1] - act
            _texto(d, (x0 + 34, yy), "TU SALDO", fuente("Bold Condensed", 56), HUESO, "lm", 255 * _eo(ta / .4), 3)
            _texto(d, (x1 - 34, yy), ("-" if s < 0 else "") + _num(abs(s)), fuente("Bold Condensed", max(8, int(112 * _pop(ta, .4)))),
                   T.SANGRE_LETRA if s < 0 else ORO, "rm")
        _remate(d, M, ancho, h, remate, dt, mk, ORO)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ el recibo de los veinte
def recibo(titulo, filas, i_sello=0, sello="TIENDA CERRADA", ancho=1760):
    """filas = [(número, ruta, nombre, precio, foco|None)]: ticket apaisado en 4 columnas × 5; sale de la ranura y en la marca cae el sello."""
    cols, rows = 4, math.ceil(len(filas) / 4)
    cw, ch = (ancho - 70) / cols, 148
    alto = 128 + rows * ch + 30

    def base():
        k = ("recibo", titulo, len(filas))
        if k not in _c:
            im = _hoja_papel(ancho, alto, 77)
            d = ImageDraw.Draw(im)
            d.text((ancho / 2, 66), titulo.upper(), font=_cabe(d, titulo.upper(), "Bold Condensed", 78, ancho - 120), fill=ROJO + (255,), anchor="mm")
            for x in range(40, ancho - 40, 26):
                d.line((x, 116, x + 14, 116), fill=TINTA + (255,), width=4)
            for q, (n, ruta, nom, precio, foco) in enumerate(filas):
                c, f = divmod(q, rows)
                x, y = int(35 + c * cw), int(128 + f * ch)
                d.rounded_rectangle((x + 6, y + 6, x + 126, y + ch - 14), 8, fill=(122, 98, 70, 255), outline=TINTA + (255,), width=3)
                o = _objeto(ruta, 106, ch - 34, foco)
                im.alpha_composite(o, (int(x + 66 - o.width / 2), int(y + (ch - 8) / 2 - o.height / 2)))
                d.text((x + 140, y + 34), str(n), font=fuente("Bold Condensed", 46), fill=ROJO + (255,), anchor="lm")
                d.text((x + cw - 18, y + 34), precio, font=fuente("Bold Condensed", 44), fill=TINTA + (255,), anchor="rm")
                fo = fuente("Bold Condensed", 38)
                for r, l in enumerate(T._partir(d, nom, fo, cw - 160)[:2]):
                    d.text((x + 140, y + 74 + r * 36), l, font=fo, fill=TINTA + (255,), anchor="lm")
            _c[k] = im
        return _c[k]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 3
        im = base().copy()
        t = dt - mk[i_sello]
        if t > 0:
            _tinta(im, ancho / 2, alto * .55, sello, t / .32, ROJO, -7, 150, ancho - 300)
        v = max(.04, _eo(dt / 1.1))                                     # sale de la ranura a tirones
        v = v if v >= 1 else min(1.0, math.floor(v * 14 + 1) / 14)
        corte = max(8, int(alto * v))
        L = Image.new("RGBA", (ancho + 80, alto + 80), (0, 0, 0, 0))
        L.alpha_composite(im.crop((0, alto - corte, ancho, alto)), (40, 46))
        d = ImageDraw.Draw(L)
        d.rounded_rectangle((6, 14, ancho + 74, 62), 14, fill=(58, 42, 28, 255), outline=(20, 14, 8, 255), width=5)
        d.rectangle((40, 40, ancho + 40, 50), fill=(12, 8, 6, 255))
        return _salida(L, max(dt, .36), pop=False)
    return fn
