# -*- coding: utf-8 -*-
"""Kit Pip-Boy, 2.ª parte (24-dic-2026, `fo_secretos_15`): cinco animaciones nuevas (§R48) con el acabado de `mg_fo.py`.
  prenda(items, foto, mito, ranura)       INV > ROPA: el cursor baja por la lista y se equipa algo que no es ropa; el muñeco
                                          tacha la ranura del mito y enciende la real
  cartas(lista, cab)                      cartas escritas a mano que caen en abanico, una por marca; a la última le cae el sello
  vigilancia(camaras, cab)                muro de monitores con foto real teñida; cada marca enciende un grupo con su cuenta
  avistamientos(fotos, sello)             expediente de seguimiento: foto real + círculo rojo que se dibuja sobre la cara
  entregas(de, a, prenda_, muere, ...)    cajas que van de una banda a la otra; el rehén se apaga y las cajas SIGUEN llegando
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import mg_fo as F
from mg_fo import (APAGADO, APAGADO_LEE, BLANCO, OSCURO, ROJO, VERDE, VERDE_T, _cabecera, _crt, _eo, _foto, _marca_t,
                   _sello, _txt, ajustar, caja, fuente)


def _panel(w, h, M=36, alfa=.92):
    """Como mg_fo._panel pero OPACO de verdad: allí las líneas de barrido se dibujan con alfa 9 y PIL sustituye el alfa del
    panel en vez de mezclar, así que una de cada tres filas quedaba transparente y el fondo se colaba (§R72)."""
    alfa = max(alfa, .90)
    m = Image.new("L", (w + 2 * M, h + 2 * M), 0)
    ImageDraw.Draw(m).rectangle((M, M, M + w, M + h), fill=int(255 * alfa))
    im = Image.new("RGBA", m.size, F.FONDO + (255,))
    d = ImageDraw.Draw(im)
    for y in range(M + 3, M + h, 3):
        d.line([(M, y), (M + w, y)], fill=(8, 38, 14, 255))
    im.putalpha(m.filter(ImageFilter.GaussianBlur(6)))
    return im, M


def con_placa(fn, aire=20):
    """Pone placa oscura opaca debajo de una pieza del kit que va sin caja (`aviso`, `enemigo`): §R72 sobre cielo claro."""
    guarda = {}

    def g(dt, dur, marcas):
        a = fn(dt, dur, marcas)
        im = Image.fromarray(a[..., [2, 1, 0, 3]])
        if "bb" not in guarda:
            fin = Image.fromarray(fn(dur * .6, dur, marcas)[..., 3]).point(lambda v: 255 * (v > 190))
            guarda["bb"] = fin.getbbox() or (0, 0, im.width, im.height)
        x0, y0, x1, y1 = guarda["bb"]
        W, H = im.width + 2 * aire, im.height + 2 * aire
        k = min(1.0, max(0.0, dt / .22), max(0.0, (dur - dt) / .3))
        base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(base)
        xf = x0 + (x1 + 2 * aire - x0) * _eo(dt / .25)
        if xf > x0 + 8:
            d.rectangle((x0, y0, xf, y1 + 2 * aire), fill=F.FONDO + (int(236 * k),))
            d.rectangle((x0, y0, x0 + 6, y1 + 2 * aire), fill=VERDE + (int(255 * k),))
        base.alpha_composite(im, (aire, aire))
        return F._bgra(base, 1.0)
    return g


def _barrido(im, dt, x, y, w, h, vel=90):
    """Franja clara que baja por un monitor."""
    yy = int((dt * vel) % max(1, h - 12))
    im.alpha_composite(Image.new("RGBA", (int(w), 10), (150, 255, 160, 46)), (int(x), int(y + yy)))


def prenda(items, foto, mito="CABEZA", ranura="BRAZO", nombre=None, codigo=None, cab="INV · ROPA", w=1500, h=640):
    """`items` = [(nombre, ranura)], el último es el raro. Marcas: 0 = el cursor llega al raro y sale su foto · 1 = se tacha
    `mito` · 2 = se enciende `ranura` y cae EQUIPADO."""
    fc = fuente("b", 30, "Bold Condensed")
    fi = [ajustar(n, "b", 44, 560) for n, _ in items]
    fr = fuente("b", 28)
    im_f = _foto(foto, 430, 250)
    ran = ["CABEZA", "TORSO", "BRAZO", "PIERNAS"]

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.92)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 24, M + w - 24
        _cabecera(d, x0, M + 20, x1, cab, fc, 255, _eo(dt / .45))
        t0, t1, t2 = _marca_t(marcas, 0, 1.6), _marca_t(marcas, 1, dur * .5), _marca_t(marcas, 2, dur * .72)
        n = len(items)
        sel = min(n - 1, max(0, int((n - 1) * min(1.0, max(0.0, (dt - .5) / max(.1, t0 - .5))) + 1e-6))) if dt < t0 else n - 1
        for k, (nom, r) in enumerate(items):
            y = M + 100 + k * 74
            a = 255 * _eo((dt - .15 - .07 * k) / .25)
            if k == sel:
                d.rectangle((x0 + 6, y - 32, x0 + 640, y + 32), fill=VERDE + (int(a * .95),))
                d.rectangle((x0 + 20, y - 7, x0 + 34, y + 7), fill=OSCURO + (int(a),))
                d.text((x0 + 52, y), nom, font=fi[k], fill=OSCURO + (int(a),), anchor="lm")
            else:
                _txt(d, (x0 + 52, y), nom, fi[k], VERDE_T, "lm", a)
        # muñeco con ranuras
        cx, cy = M + 860, M + 130
        verde_a = int(255 * _eo((dt - .3) / .4))
        d.ellipse((cx - 44, cy - 44, cx + 44, cy + 44), outline=VERDE + (verde_a,), width=5)
        d.rounded_rectangle((cx - 62, cy + 56, cx + 62, cy + 230), 26, outline=VERDE + (verde_a,), width=5)
        for s in (-1, 1):
            d.rounded_rectangle((cx + s * 98 - 20, cy + 62, cx + s * 98 + 20, cy + 232), 18, outline=VERDE + (verde_a,), width=5)
            d.rounded_rectangle((cx + s * 34 - 24, cy + 240, cx + s * 34 + 24, cy + 420), 18, outline=VERDE + (verde_a,), width=5)
        if dt >= t1:                                            # la ranura del mito se tacha
            k = _eo((dt - t1) / .3)
            d.line([(cx - 70, cy - 60), (cx - 70 + 140 * k, cy - 60 + 120 * k)], fill=ROJO + (255,), width=10)
            if k > .5:
                k2 = (k - .5) * 2
                d.line([(cx + 70, cy - 60), (cx + 70 - 140 * k2, cy - 60 + 120 * k2)], fill=ROJO + (255,), width=10)
        if dt >= t2:
            late = .75 + .25 * math.sin((dt - t2) * 9)
            d.rounded_rectangle((cx + 98 - 20, cy + 62, cx + 98 + 20, cy + 232), 18, fill=(int(40 * late), int(255 * late), int(70 * late), 255))
        # foto de lo raro, sale del cursor
        if dt >= t0:
            k = _eo((dt - t0) / .4)
            fx, fy = M + 1010, M + 90
            if dt >= t2:                                        # y se engancha al brazo
                xb, yb = cx + 118, cy + 147
                d.line([(fx, fy + 125), (fx + (xb - fx) * _eo((dt - t2) / .35), fy + 125 + (yb - fy - 125) * _eo((dt - t2) / .35))],
                       fill=VERDE + (255,), width=5)
            f2 = im_f.resize((max(2, int(430 * k)), 250))
            im.alpha_composite(f2, (int(fx), int(fy)))
            d.rectangle((fx - 3, fy - 3, fx + 430 * k + 3, fy + 253), outline=VERDE + (255,), width=4)
            if nombre:
                _txt(d, (fx, fy + 290), nombre[:int((dt - t0 - .2) * 40)], fuente("b", 40, "Bold Condensed"), BLANCO, "lm")
            if codigo:
                _txt(d, (fx, fy + 332), codigo[:int(max(0, (dt - t0 - .6) * 34))], fuente("m", 28), VERDE_T, "lm")
        yb = M + h - 118
        if dt >= t1:
            _txt(d, (M + 1010, yb), f"RANURA: {mito}  ·  MITO", ajustar(f"RANURA: {mito}  ·  MITO", "b", 40, 440), ROJO, "lm", 255 * _eo((dt - t1) / .25))
        if dt >= t2:
            _txt(d, (M + 1010, yb + 50), f"RANURA: {ranura}  ·  REAL", ajustar(f"RANURA: {ranura}  ·  REAL", "b", 40, 440), VERDE, "lm", 255 * _eo((dt - t2) / .25))
            _sello(im, "EQUIPADO", M + 330, M + h - 78, (dt - t2 - .15) / .9, color=VERDE, tam=64, giro=-5)
        return _crt(im, dt, dur)
    return fn


def _papel(w, h, titulo, texto, semilla):
    """Hoja de carta vieja con la frase a mano."""
    from PIL import ImageFont
    rng = np.random.default_rng(semilla)
    base = np.zeros((h, w, 4), np.float32)
    base[..., :3] = (226, 208, 168)
    man = rng.normal(0, 1, (h // 24 + 2, w // 24 + 2))
    man = np.array(Image.fromarray(((man - man.min()) / np.ptp(man) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    yy, xx = np.mgrid[0:h, 0:w]
    borde = np.minimum(np.minimum(xx, w - xx), np.minimum(yy, h - yy)) / 60.0
    osc = 1 - .26 * man - .34 * np.clip(1 - borde, 0, 1)
    base[..., :3] *= osc[..., None]
    base[..., 3] = 255
    im = Image.fromarray(base.astype(np.uint8))
    d = ImageDraw.Draw(im)
    d.text((26, 22), titulo, font=fuente("b", 30, "Bold Condensed"), fill=(120, 40, 26, 255))
    d.line([(26, 60), (w - 26, 60)], fill=(120, 70, 40, 200), width=2)
    tam = 40
    while True:
        f = ImageFont.truetype("C:/Windows/Fonts/segoesc.ttf", tam)
        ls = F._partir(texto, f, w - 56)
        if len(ls) * tam * 1.42 < h - 150 or tam < 24:
            break
        tam -= 1
    for k, s in enumerate(ls):
        d.text((28, 78 + k * tam * 1.42), s, font=f, fill=(34, 26, 44, 255))
    d.text((w - 30, h - 62), "Burke", font=ImageFont.truetype("C:/Windows/Fonts/segoesc.ttf", 36), fill=(34, 26, 44, 255), anchor="ra")
    return im


def cartas(lista, sello="FIN", W=1640, H=640):
    """`lista` = [(título, frase)] (3-4). Cada carta cae en su marca, gira y se asienta; el sello cae sobre la última."""
    pw, ph = 390, 460
    hojas = [_papel(pw, ph, t, s, 7 + k) for k, (t, s) in enumerate(lista)]
    n = len(lista)

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for k, hj in enumerate(hojas):
            t0 = _marca_t(marcas, k, .3 + k * dur * .7 / n)
            u = (dt - t0) / .5
            if u <= 0:
                continue
            e = _eo(u)
            giro = (-5, 3, -3, 5)[k % 4] + (1 - e) * (-34 if k % 2 else 34)
            s = hj.rotate(giro, expand=True, resample=Image.BICUBIC)
            cx = W * (k + .5) / n
            cy = H / 2 + (10 if k % 2 else -10) - (1 - e) * 460 + (6 * math.sin((u - 1) * 9) * max(0, 1.6 - u) if u > 1 else 0)
            som = Image.new("RGBA", s.size, (0, 0, 0, 0))
            som.putalpha(s.getchannel("A").point(lambda v: v * 150 // 255))
            som = som.filter(ImageFilter.GaussianBlur(9))
            q = (int(cx - s.width / 2), int(cy - s.height / 2))
            for capa, (ax, ay) in ((som, (12, 16)), (s, (0, 0))):
                x, y = q[0] + ax, q[1] + ay
                cx0, cy0 = max(0, -x), max(0, -y)
                if cx0 < capa.width and cy0 < capa.height:
                    im.alpha_composite(capa.crop((cx0, cy0, min(capa.width, W - x), min(capa.height, H - y))), (max(0, x), max(0, y)))
        t_s = _marca_t(marcas, n, dur * .86)
        _sello(im, sello, W * (n - .5) / n, H * .60, (dt - t_s) / .9, tam=62, giro=-11)
        q = dur - dt
        a = min(1.0, max(0.0, q / .3))
        return F._bgra(im, a)
    return fn


def vigilancia(camaras, cab="OFICINA DE RETENCIÓN DE SINTÉTICOS · EN VIVO", total="8 PÁJAROS EN SERVICIO", w=1560, h=700):
    """`camaras` = [(lugar, cuántos, ruta, cara)]. Un monitor por lugar: ruido hasta su marca, luego la foto real teñida, la
    cuenta y un ojo rojo por cada pájaro. Al final (marca n) `total`."""
    fc = fuente("b", 30, "Bold Condensed")
    n = len(camaras)
    sep = 26
    mw = int((w - 48 - sep * (n - 1)) / n)
    mh = 400
    fotos = [_foto(r, mw, mh, c, verde=.55) for _, _, r, c in camaras]
    rng = np.random.default_rng(3)
    ruidos = [Image.fromarray(np.dstack([(rng.random((mh // 4, mw // 4)) * v).astype(np.uint8) for v in (50, 190, 60)] +
                                        [np.full((mh // 4, mw // 4), 255, np.uint8)])).resize((mw, mh), Image.NEAREST) for _ in range(4)]

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.92)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 24, M + w - 24
        _cabecera(d, x0, M + 20, x1, cab, fc, 255, _eo(dt / .45), engrane=False)
        if (dt * 1.6) % 1 < .6:
            d.ellipse((x1 - 30, M + 52, x1 - 10, M + 72), fill=ROJO + (255,))
        _txt(d, (x1 - 40, M + 62), "REC", fuente("mb", 26), ROJO, "rm")
        for k, (lug, cu, _, _) in enumerate(camaras):
            x, y = x0 + k * (mw + sep), M + 96
            t0 = _marca_t(marcas, k, .8 + k * .9)
            if dt < t0:
                im.alpha_composite(ruidos[int(dt * 18 + k) % 4], (x, y))
            else:
                u = (dt - t0) / .18
                im.alpha_composite(fotos[k], (x, y))
                if u < 1:
                    im.alpha_composite(Image.new("RGBA", (mw, mh), (220, 255, 220, int(200 * (1 - u)))), (x, y))
                _barrido(im, dt + k, x, y, mw, mh)
                d.rectangle((x, y + mh - 60, x + mw, y + mh), fill=(3, 14, 5, 225))
                for j in range(cu):                              # un ojo rojo por pájaro
                    if dt > t0 + .25 + j * .16:
                        ex, ey = x + 34 + j * 44, y + mh - 30
                        r = 11 + 2 * math.sin(dt * 7 + j)
                        d.ellipse((ex - r - 6, ey - r - 6, ex + r + 6, ey + r + 6), fill=(74, 38, 26, 255))
                        d.ellipse((ex - r, ey - r, ex + r, ey + r), fill=ROJO + (255,))
                _txt(d, (x + mw - 18, y + mh - 30), f"×{cu}", fuente("b", 46, "Bold Condensed"), BLANCO, "rm")
            d.rectangle((x - 3, y - 3, x + mw + 3, y + mh + 3), outline=VERDE + (255,), width=4)
            _txt(d, (x + mw / 2, y + mh + 40), lug if dt >= t0 else "SIN SEÑAL", ajustar(lug, "b", 40, mw - 10, peso="Bold Condensed"),
                 VERDE if dt >= t0 else APAGADO_LEE, "mm")
        t_f = _marca_t(marcas, n, dur * .8)
        if total and dt >= t_f:
            _txt(d, (M + w / 2, M + h - 52), total[:int((dt - t_f) * 40)], ajustar(total, "b", 50, w - 80, peso="Bold Condensed"), BLANCO, "mm")
        return _crt(im, dt, dur)
    return fn


def avistamientos(fotos, sello="ERA ÉL", cab="FERROCARRIL · SEGUIMIENTO DEL SUJETO: TÚ", w=1640, h=680):
    """`fotos` = [(lugar, disfraz, ruta, (cx, cy, zoom), (ox, oy, r))]: (ox, oy, r) = sitio de los lentes dentro del recorte
    (None = sin círculo: foto del lugar, no de él).
    Cada foto cae en su marca y el círculo rojo se dibuja solo; al final (marca n) el sello."""
    fc = fuente("b", 30, "Bold Condensed")
    n = len(fotos)
    sep = 22
    mw = int((w - 48 - sep * (n - 1)) / n)
    mh = 380
    ims = [_foto(r, mw, mh, c) for _, _, r, c, _ in fotos]

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.92)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 24, M + w - 24
        _cabecera(d, x0, M + 20, x1, cab, fc, 255, _eo(dt / .45))
        for k, (lug, dis, _, _, circ) in enumerate(fotos):
            t0 = _marca_t(marcas, k, .6 + k * dur * .7 / n)
            x, y = x0 + k * (mw + sep), M + 70
            if dt < t0:
                d.rectangle((x, y, x + mw, y + mh), outline=APAGADO + (255,), width=3)
                _txt(d, (x + mw / 2, y + mh / 2), "?", fuente("b", 120, "Bold Condensed"), APAGADO_LEE, "mm")
                continue
            u = _eo((dt - t0) / .28)
            z = 1 + .16 * (1 - u)
            f2 = ims[k].resize((int(mw * z), int(mh * z)))
            im.alpha_composite(f2.crop(((f2.width - mw) // 2, (f2.height - mh) // 2, (f2.width + mw) // 2, (f2.height + mh) // 2)), (x, y))
            d.rectangle((x - 3, y - 3, x + mw + 3, y + mh + 3), outline=BLANCO + (255,), width=5)
            p = _eo((dt - t0 - .35) / .45)
            if p > 0 and circ:
                ox, oy, r = circ
                cx, cy, rr = x + ox * mw, y + oy * mh, r * mw
                for g in (0, 5):
                    d.arc((cx - rr - g, cy - rr * .8 - g, cx + rr + g, cy + rr * .8 + g), -100, -100 + 372 * p, fill=ROJO + (255,), width=8)
            _txt(d, (x + mw / 2, y + mh + 36), lug, ajustar(lug, "b", 38, mw - 6, peso="Bold Condensed"), VERDE, "mm", 255 * u)
            _txt(d, (x + mw / 2, y + mh + 80), dis, ajustar(dis, "b", 32, mw - 6), BLANCO, "mm", 255 * u)
        t_s = _marca_t(marcas, n, dur * .85)
        _sello(im, sello, M + w / 2, M + h - 62, (dt - t_s) / .9, tam=78, giro=-4)
        return _crt(im, dt, dur)
    return fn


def entregas(de, a, rehen, cab="REGISTRO DE ENTREGAS", muerta="MUERTA", nota="Y LA COMIDA SIGUIÓ LLEGANDO", w=1500, h=560):
    """`de`/`a` = (nombre, ruta, cara). Cajas de comida que van de una banda a otra. Marca 0 = el rehén muere (su ficha se
    apaga) · 1 = `nota`. Las cajas no paran."""
    fc = fuente("b", 30, "Bold Condensed")
    ph = 260
    fA, fB = _foto(de[1], ph, ph, de[2]), _foto(a[1], ph, ph, a[2])

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.92)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 24, M + w - 24
        t0, t1 = _marca_t(marcas, 0, dur * .45), _marca_t(marcas, 1, dur * .7)
        _cabecera(d, x0, M + 20, x1, cab, fc, 255, _eo(dt / .45))
        y = M + 90
        for f_, x, nom in ((fA, x0 + 10, de[0]), (fB, x1 - ph - 10, a[0])):
            im.alpha_composite(f_, (int(x), y))
            d.rectangle((x - 3, y - 3, x + ph + 3, y + ph + 3), outline=VERDE + (255,), width=5)
            _txt(d, (x + ph / 2, y + ph + 34), nom, ajustar(nom, "b", 40, ph + 20, peso="Bold Condensed"), VERDE, "mm", 255 * _eo((dt - .2) / .3))
        xa, xb, yc = x0 + ph + 40, x1 - ph - 40, y + 190
        for k in range(int((xb - xa) / 34)):                    # camino punteado
            xx = xa + k * 34
            d.rectangle((xx, yc + 46, xx + 18, yc + 50), fill=VERDE_T + (200,))
        for k in range(14):                                     # cajas
            u = (dt - .5 - k * 1.1) / 2.3
            if 0 <= u <= 1:
                cx = xa + 30 + (xb - xa - 60) * u
                cy = yc + 8 - abs(math.sin(u * math.pi * 6)) * 12
                al = int(255 * min(1, u * 8, (1 - u) * 8))
                cj = Image.new("RGBA", (70, 66), (0, 0, 0, 0))
                dj = ImageDraw.Draw(cj)
                dj.rectangle((1, 1, 68, 64), fill=(150, 112, 62, al), outline=(66, 44, 20, al), width=4)
                dj.line([(1, 22), (68, 22)], fill=(66, 44, 20, al), width=3)
                dj.rectangle((21, 30, 49, 52), fill=(214, 60, 44, al))
                im.alpha_composite(cj, (int(cx - 35), int(cy - 31)))
        vivo = dt < t0
        fr = fuente("b", 46, "Bold Condensed")
        xm = (xa + xb) / 2
        col = VERDE if vivo else ROJO
        est = "VIVA" if vivo else muerta
        _txt(d, (xm, y + 28), rehen, fr, BLANCO, "mm", 255 * _eo((dt - .3) / .3))
        late = 1.0 if vivo else (1.0 if (dt - t0) > .5 or int((dt - t0) * 14) % 2 else .25)
        _txt(d, (xm, y + 82), est, fuente("b", 56, "Bold Condensed"), col, "mm", 255 * _eo((dt - .4) / .3) * late)
        pts = []                                                # pulso: late y se aplana
        for i in range(121):
            q = i / 120
            fase = (dt * 1.5 - q * 2.6) % 1
            pico = math.exp(-((fase - .5) / .035) ** 2) * 34 - math.exp(-((fase - .58) / .03) ** 2) * 18
            pts.append((xm - 190 + 380 * q, y + 134 - (pico if vivo else pico * max(0.0, 1 - (dt - t0) / .35))))
        d.line(pts, fill=col + (255,), width=4)
        if dt >= t1:
            _txt(d, (M + w / 2, M + h - 58), nota[:int((dt - t1) * 40)], ajustar(nota, "b", 54, w - 90, peso="Bold Condensed"), ROJO, "mm")
        return _crt(im, dt, dur)
    return fn
