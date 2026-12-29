# -*- coding: utf-8 -*-
"""Kit Pip-Boy, 4.ª parte (29-dic-2026, `fo_misiones_crueles`): seis animaciones nuevas (§R48). Son OBJETOS del Yermo, no paneles.
  etiqueta(nombre, precio, final)        etiqueta de precio de cartón que cuelga de un hilo y se mece; el precio se tacha y cae el nuevo
  menu(portada, platos, remate)          carta de restaurante que se ABRE (la tapa gira sobre su lomo) y va sumando renglones con precio
  palanca(a, b, titulo)                  tablero industrial: la palanca salta de un lado a otro y solo puede haber UN lado encendido
  placa(vieja, nueva, hereda)            placa de metal grabada: se le van los tornillos, cae, y atornillan la nueva; abajo, lo heredado
  borrado(titulo, etapas)                terminal blanca del Instituto que teclea su plan y luego se come sus propios renglones
  relicario(izq, der, grabado)           relicario de oro que se abre con bisagra: dos retratos que deberían ser la misma persona
Todas: fn(dt, dur, marcas) → BGRA. Las marcas son segundos locales de la palabra que dispara cada paso."""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import mg_fo as F
from mg_fo import _ancho, _bgra, _eo, _foto, _marca_t, _sello, caja, fuente
from mg_fo_malvados import _papel_viejo, _persp, _ruido, _suave, _tw

SERIF = "C:/Windows/Fonts/georgiab.ttf"
SERIF_N = "C:/Windows/Fonts/georgia.ttf"
_ts = {}


def _se(tam, neg=True):
    k = (int(tam), neg)
    if k not in _ts:
        _ts[k] = ImageFont.truetype(SERIF if neg else SERIF_N, int(tam))
    return _ts[k]


def _cabe(s, hacer, tam, ancho, minimo=20):
    while tam > minimo and _ancho(s, hacer(tam)) > ancho:
        tam -= 2
    return hacer(tam)


def _sombra(im, dx=0, dy=20, radio=16, alfa=.6):
    """Sombra suave calculada a un cuarto de tamaño; devuelve lienzo nuevo con sombra + imagen."""
    W, H = im.size
    m = im.getchannel("A").resize((W // 4, H // 4)).point(lambda v: int(v * alfa)).filter(ImageFilter.GaussianBlur(radio / 4))
    s = Image.new("RGBA", (W // 4, H // 4), (0, 0, 0, 0))
    s.putalpha(m)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(s.resize((W, H), Image.BILINEAR), (max(0, dx), max(0, dy)))
    out.alpha_composite(im)
    return out


def _entra_sale(dt, dur, a=.18, b=.26):
    return min(1.0, max(0.0, dt / a)) * min(1.0, max(0.0, (dur - dt) / b))


def _metal(w, h, base=(118, 122, 120), semilla=5, radio=18):
    """Chapa cepillada con óxido en las orillas y bisel."""
    raya = np.random.default_rng(semilla).random((h, max(2, w // 60))).astype(np.float32)
    raya = np.array(Image.fromarray(raya).resize((w, h), Image.BICUBIC))
    man = _ruido(w, h, 120, semilla + 1)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    borde = np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy))
    luz = .80 + .30 * (1 - yy / h) + (raya - .5) * .14
    rgb = np.array(base, np.float32)[None, None] * luz[..., None]
    ox = np.clip((man - .52) * 3.2, 0, 1) * np.clip(1 - borde / 130, 0, 1)
    rgb = rgb * (1 - ox[..., None]) + np.array((112, 62, 34), np.float32) * (.6 + .5 * raya[..., None]) * ox[..., None]
    rgb += (np.clip(1 - borde / 7, 0, 1) * np.where(yy < h / 2, 60, -60))[..., None]
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), radio * 2, fill=255)
    im.putalpha(m.resize((w, h), Image.LANCZOS))
    return im


def _tornillo(r=17, ang=0.0):
    s = 4
    im = Image.new("RGBA", (r * 2 * s, r * 2 * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    R = r * s
    for k in range(R, 0, -2):
        v = int(92 + 110 * (1 - k / R))
        d.ellipse((R - k, R - k, R + k, R + k), fill=(v, v, v - 6, 255))
    c, n = math.cos(ang), math.sin(ang)
    for a, b in ((c, n), (-n, c)):
        d.line([(R - a * R * .7, R - b * R * .7), (R + a * R * .7, R + b * R * .7)], fill=(30, 30, 28, 255), width=int(R * .24))
    return im.resize((r * 2, r * 2), Image.LANCZOS)


def _grabado(d, xy, s, f, ancla="mm", hondo=(34, 36, 34)):
    """Letra hundida en metal: luz abajo, sombra arriba."""
    x, y = xy
    d.text((x, y + 2.5), s, font=f, fill=(214, 218, 212, 210), anchor=ancla)
    d.text((x, y), s, font=f, fill=hondo + (255,), anchor=ancla)


# ------------------------------------------------------------------ 1 · etiqueta
def etiqueta(nombre, precio, final="GRATIS", unidad="CHAPAS", w=600, h=720):
    """Marcas: 0 = se escribe el precio · 1 = se tacha y cae el sello final."""
    base = _papel_viejo(w, h, 21)
    m = Image.new("L", (w * 2, h * 2), 0)
    dm = ImageDraw.Draw(m)
    dm.polygon([(2 * 130, 0), (2 * (w - 130), 0), (2 * w - 1, 2 * 150), (2 * w - 1, 2 * h - 1), (0, 2 * h - 1), (0, 2 * 150)], fill=255)
    dm.ellipse((w - 52, 2 * 62 - 52, w + 52, 2 * 62 + 52), fill=0)
    base.putalpha(Image.fromarray(np.minimum(np.array(m.resize((w, h), Image.LANCZOS)), np.array(base.getchannel("A")))))
    d = ImageDraw.Draw(base)
    d.ellipse((w / 2 - 44, 62 - 44, w / 2 + 44, 62 + 44), outline=(150, 40, 30, 255), width=13)
    d.rectangle((34, 172, w - 34, h - 34), outline=(120, 40, 32, 255), width=5)
    d.text((w / 2, 226), nombre, font=_cabe(nombre, _se, 74, w - 110), fill=(44, 30, 24, 255), anchor="mm")
    d.line([(74, 280), (w - 74, 280)], fill=(120, 40, 32, 255), width=3)
    W, H = w + 420, h + 260
    px, py = W / 2, 26                                                     # clavo del que cuelga

    def fn(dt, dur, marcas):
        t0, t1 = _marca_t(marcas, 0, .7), _marca_t(marcas, 1, dur * .6)
        c = base.copy()
        dc = ImageDraw.Draw(c)
        k = dt - t0
        if k > 0:
            q = _eo(k / .22)
            f = _cabe(precio, _se, 176, w - 120)
            dc.text((w / 2, 372), precio, font=f, fill=(150, 24, 18, int(255 * q)), anchor="mm")
            dc.text((w / 2, 486), unidad, font=_se(46), fill=(44, 30, 24, int(255 * q)), anchor="mm")
        k2 = dt - t1
        if k2 > 0:
            r = _eo(k2 / .20)
            dc.line([(60, 430), (60 + (w - 120) * r, 430 - 110 * r)], fill=(20, 18, 18, 255), width=15)
            _sello(c, final, w / 2, 604, (k2 - .25) / .9, color=(24, 108, 44), tam=96, giro=-5)
        ang = 15 * math.exp(-dt * .9) * math.cos(dt * 4.1) + 1.2 * math.sin(dt * 1.3)
        if k2 > .25:
            ang += 5 * math.exp(-(k2 - .25) * 3) * math.sin((k2 - .25) * 13)
        baja = 1 - _suave(dt / .35)
        lz = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        lz.alpha_composite(c, (int(px - w / 2), 150))
        ImageDraw.Draw(lz).line([(px, py), (px, 150 + 62 - 34)], fill=(198, 182, 140, 255), width=7)
        lz = lz.rotate(ang, resample=Image.BICUBIC, center=(px, py))
        ImageDraw.Draw(lz).ellipse((px - 13, py - 13, px + 13, py + 13), fill=(170, 172, 168, 255), outline=(40, 40, 40, 255), width=3)
        out = _sombra(lz, 14, 18)
        if baja > .001:
            o = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            o.paste(out, (0, int(-H * .5 * baja)))
            out = o
        return _bgra(out, _entra_sale(dt, dur))
    return fn


# ------------------------------------------------------------------ 2 · menu
def menu(portada, cab, platos, remate=None, w=700, h=860):
    """Marcas: 0 = se abre la carta · 1..n = cada renglón con su precio."""
    tapa = Image.fromarray((np.array((74, 14, 20), np.float32)[None, None] * (.72 + .5 * _ruido(w, h, 14, 8, 2)[..., None])).clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(tapa)
    ORO = (222, 184, 104, 255)
    for k in (26, 38):
        d.rounded_rectangle((k, k, w - k, h - k), 16, outline=ORO, width=4 if k == 26 else 2)
    cx = w / 2
    d.arc((cx - 96, 210, cx + 96, 402), 180, 360, fill=ORO, width=8)       # campana de plata del plato
    d.line([(cx - 122, 306), (cx + 122, 306)], fill=ORO, width=9)
    d.ellipse((cx - 12, 192, cx + 12, 216), fill=ORO)
    f, ls, il = None, portada.split("\n"), 84
    for i, s in enumerate(ls):
        d.text((cx, 440 + i * il), s, font=_cabe(s, _se, 74, w - 130), fill=ORO, anchor="mm")
    hoja = _papel_viejo(w, h, 33)
    dh = ImageDraw.Draw(hoja)
    T = (46, 26, 24)
    dh.rounded_rectangle((28, 28, w - 28, h - 28), 12, outline=(132, 40, 36, 255), width=4)
    dh.text((cx, 104), cab, font=_cabe(cab, _se, 58, w - 120), fill=(132, 26, 26, 255), anchor="mm")
    dh.line([(90, 156), (w - 90, 156)], fill=(132, 40, 36, 255), width=3)
    W, H = w * 2 + 120, h + 160
    x0, y0 = W // 2, 70                                                    # lomo = centro del lienzo

    def fn(dt, dur, marcas):
        ta = _marca_t(marcas, 0, .5)
        u = _suave((dt - ta) / .75)
        p = hoja.copy()
        dp = ImageDraw.Draw(p)
        paso = 170
        for i, (con, cif) in enumerate(platos):
            k = dt - _marca_t(marcas, i + 1, ta + 1 + i)
            if k <= 0:
                continue
            q = _eo(k / .3)
            y = 250 + i * paso
            ult = i == len(platos) - 1
            if ult:
                dp.rounded_rectangle((54, y - 62, 54 + (w - 108) * q, y + 74), 12, fill=(132, 26, 26, 235))
            col = (250, 236, 206) if ult else T
            dp.text((78, y - 8 + 14 * (1 - q)), con, font=_cabe(con, _se, 56, w - 330), fill=col + (int(255 * q),), anchor="lm")
            dp.text((w - 78, y - 8 + 14 * (1 - q)), cif, font=_se(78), fill=(col if ult else (150, 22, 18)) + (int(255 * q),), anchor="rm")
            dp.text((w - 78, y + 46), "chapas", font=_se(28, False), fill=col + (int(230 * q),), anchor="rm")
        if remate and dt > dur * .75:
            dp.text((cx, h - 70), remate, font=_se(34, False), fill=T + (255,), anchor="mm")
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        im.alpha_composite(p, (x0, y0))
        ang = math.pi * u                                                  # 0 = cerrada sobre la hoja; π = abierta a la izquierda
        c, s = math.cos(ang), math.sin(ang)
        fx = x0 + w * c
        fuga = 58 * s
        if abs(c) > .03:
            if c > 0:
                q4 = [(x0, y0), (fx, y0 - fuga), (fx, y0 + h + fuga), (x0, y0 + h)]
                cara = tapa
            else:                                                          # el dorso: forro crema de la tapa
                q4 = [(fx, y0 - fuga), (x0, y0), (x0, y0 + h), (fx, y0 + h + fuga)]
                cara = dorso
            t = _persp(cara, q4, W, H)
            som = Image.new("RGBA", (W, H), (0, 0, 0, int(120 * s)))
            som.putalpha(Image.fromarray((np.array(t.getchannel("A")).astype(np.float32) * .45 * s).astype(np.uint8)))
            im.alpha_composite(t)
            im.alpha_composite(som)
        # cerrada se ve centrada; al abrir se corre para que quepa el pliego
        dx = int(-w / 2 * (1 - u))
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        o.paste(im, (dx, int(34 * (1 - _eo(dt / .4)))))
        return _bgra(_sombra(o, 0, 20), _entra_sale(dt, dur))

    dorso = _papel_viejo(w, h, 34)
    dd = ImageDraw.Draw(dorso)
    dd.rounded_rectangle((28, 28, w - 28, h - 28), 12, outline=(132, 40, 36, 255), width=4)
    dd.arc((cx - 150, 260, cx + 150, 560), 180, 360, fill=(132, 40, 36, 255), width=10)
    dd.line([(cx - 190, 410), (cx + 190, 410)], fill=(132, 40, 36, 255), width=11)
    dd.ellipse((cx - 17, 232, cx + 17, 266), fill=(132, 40, 36, 255))
    return fn


# ------------------------------------------------------------------ 3 · palanca
def _icono(cual, t, enc):
    """240×240: «espiga» (cosecha) o «gente» (familia)."""
    im = Image.new("RGBA", (480, 480), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = ((236, 200, 92) if cual == "espiga" else (250, 226, 180)) if enc else (92, 96, 92)
    c = c + (255,)
    if cual == "espiga":
        for j, x in enumerate((110, 240, 370)):
            inc = 14 * math.sin(t * 1.6 + j) if enc else 34
            top = (x + inc, 70 if enc else 130)
            d.line([(x, 450), (x + inc * .4, 260), top], fill=c, width=13)
            for k in range(5):
                y = top[1] + 14 + k * 34
                xx = x + inc * (1 - k / 7)
                for s in (-1, 1):
                    d.ellipse((xx + s * 25 - 18, y - 20, xx + s * 25 + 18, y + 24), fill=c)
    else:
        for x, e in ((130, 1.0), (350, .94), (240, .62)):
            y = 450 - 330 * e
            r = 50 * e
            d.ellipse((x - r, y, x + r, y + 2 * r), fill=c)
            d.rounded_rectangle((x - 74 * e, y + 2 * r + 10, x + 74 * e, 450), int(46 * e), fill=c)
    return im.resize((240, 240), Image.LANCZOS)


def palanca(a, b, titulo="ENERGÍA DEL REFUGIO 34", nota="SOLO ALCANZA PARA UNO", w=1360, h=700):
    """a, b = (rótulo, icono). Marcas: 0 = la palanca cae hacia `a` · 1 = salta hacia `b` · 2 = nota."""
    base = _metal(w, h, (96, 104, 98), 12, 26)
    d = ImageDraw.Draw(base)
    ft = _cabe(titulo, lambda t: fuente("b", t, "Bold Condensed"), 60, w - 260)
    d.rounded_rectangle((w / 2 - _ancho(titulo, ft) / 2 - 34, 22, w / 2 + _ancho(titulo, ft) / 2 + 34, 102), 10, fill=(20, 22, 20, 255), outline=(170, 176, 168, 255), width=3)
    d.text((w / 2, 63), titulo, font=ft, fill=(255, 214, 92, 255), anchor="mm")
    for x in range(-60, w + 60, 60):                                       # franja de peligro
        d.polygon([(x, h - 34), (x + 30, h - 34), (x + 8, h - 8), (x - 22, h - 8)], fill=(214, 172, 44, 255))
    for s in (0, 1):
        x = 70 + s * (w - 70 * 2 - 400)
        d.rounded_rectangle((x - 8, 122, x + 408, 602), 18, fill=(30, 32, 30, 255))
        d.rounded_rectangle((x - 8, 122, x + 408, 602), 18, outline=(170, 176, 168, 255), width=4)
    d.rounded_rectangle((w / 2 - 26, 210, w / 2 + 26, 560), 24, fill=(14, 15, 14, 255), outline=(60, 64, 60, 255), width=5)
    torn = _tornillo(16, .5)
    for x, y in ((24, 20), (w - 56, 20), (24, h - 76), (w - 56, h - 76)):
        base.alpha_composite(torn, (x, y))
    M = 60

    def lado(p, x, rot, ico, enc, dt):
        n = 1.0 if enc else 0.0
        pan = Image.new("RGBA", (400, 464), (24, 26, 24, 255))
        if n:
            yy, xx = np.mgrid[0:464, 0:400].astype(np.float32)
            g = np.clip(1 - np.hypot((xx - 200) / 260, (yy - 190) / 280), 0, 1)
            g *= .94 + .06 * math.sin(dt * 31)
            col = np.zeros((464, 400, 4), np.uint8)
            col[..., 0], col[..., 1], col[..., 2] = 24 + 190 * g, 26 + 120 * g, 24 + 26 * g
            col[..., 3] = 255
            pan = Image.fromarray(col, "RGBA")
        pan.alpha_composite(_icono(ico, dt, enc), (80, 62))
        dp = ImageDraw.Draw(pan)
        f = _cabe(rot, lambda t: fuente("b", t, "Bold Condensed"), 58, 360)
        dp.text((203, 383), rot, font=f, fill=(0, 0, 0, 200), anchor="mm")
        dp.text((200, 380), rot, font=f, fill=(255, 244, 214, 255) if enc else (150, 154, 150, 255), anchor="mm")
        est = "ENCENDIDO" if enc else "SIN LUZ"
        dp.text((200, 430), est, font=fuente("b", 32, "SemiBold Condensed"), fill=(150, 255, 150, 255) if enc else (244, 120, 96, 255), anchor="mm")
        p.alpha_composite(pan, (int(x), 130))

    def fn(dt, dur, marcas):
        t0, t1 = _marca_t(marcas, 0, dur * .3), _marca_t(marcas, 1, dur * .6)
        p = base.copy()
        en_a, en_b = t0 + .12 <= dt < t1 + .10, dt >= t1 + .14
        lado(p, 70, a[0], a[1], en_a, dt)
        lado(p, w - 470, b[0], b[1], en_b, dt)
        ang = 0.0                                                          # -1 = izquierda, 1 = derecha
        if dt >= t0:
            ang = -_eo((dt - t0) / .16)
        if dt >= t1:
            ang = -1 + 2 * _eo((dt - t1) / .20)
        x0, y0 = w / 2, 500
        th = ang * math.radians(38)
        x1, y1 = x0 + math.sin(th) * 268, y0 - math.cos(th) * 268
        dp = ImageDraw.Draw(p)
        dp.line([(x0 + 10, y0 + 12), (x1 + 14, y1 + 18)], fill=(0, 0, 0, 255), width=30)
        dp.line([(x0, y0), (x1, y1)], fill=(150, 154, 150, 255), width=28)
        dp.line([(x0 - 5, y0), (x1 - 5, y1)], fill=(222, 226, 220, 255), width=8)
        dp.ellipse((x0 - 40, y0 - 40, x0 + 40, y0 + 40), fill=(70, 74, 70, 255), outline=(190, 194, 188, 255), width=5)
        for k in range(46, 0, -2):
            dp.ellipse((x1 - k - (46 - k) * .3, y1 - k - (46 - k) * .3, x1 + k - (46 - k) * .3, y1 + k - (46 - k) * .3), fill=(150 + (46 - k) * 2, 22 + (46 - k), 18 + (46 - k), 255))
        tn = _marca_t(marcas, 2, dur * .8)
        if nota and dt >= tn:
            _sello(p, nota, w / 2, 636, (dt - tn) / .9, color=(255, 214, 92), tam=54, giro=0)
        im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
        g = sum(9 * math.exp(-(dt - t) * 11) * math.sin((dt - t) * 70) for t in (t0, t1) if dt >= t)      # golpe de la palanca
        sube = 1 - _eo(dt / .35)
        im.alpha_composite(p, (max(0, int(M + g)), min(2 * M, int(M + 58 * sube))))
        return _bgra(_sombra(im, 0, 16), _entra_sale(dt, dur))
    return fn


# ------------------------------------------------------------------ 4 · placa
def placa(vieja, nueva, hereda=(), w=1080, h=300):
    """vieja/nueva = (renglón chico, nombre). Marcas: 0 = se cae la vieja · 1 = atornillan la nueva · 2.. = cada cosa heredada."""
    def una(cab, nom, base, sem):
        im = _metal(w, h, base, sem, 20)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((22, 22, w - 22, h - 22), 12, outline=(40, 42, 40, 200), width=3)
        _grabado(d, (w / 2, 66), cab, fuente("b", 44, "SemiBold Condensed"))
        _grabado(d, (w / 2, 190), nom, _cabe(nom, lambda t: fuente("b", t, "Bold Condensed"), 124, w - 150))
        return im
    A, B = una(*vieja, (126, 124, 116), 4), una(*nueva, (164, 148, 108), 9)
    pts = [(36, 36), (w - 36, 36), (36, h - 36), (w - 36, h - 36)]
    W, H = w + 200, h + 560
    x0, y0 = 100, 70

    def fn(dt, dur, marcas):
        t0, t1 = _marca_t(marcas, 0, dur * .35), _marca_t(marcas, 1, dur * .55)
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        # hueco de la pared donde estuvo la placa
        d.rounded_rectangle((x0 - 14, y0 - 14, x0 + w + 14, y0 + h + 14), 24, fill=(26, 28, 27, 250), outline=(84, 88, 84, 255), width=4)
        for x, y in pts:
            d.ellipse((x0 + x - 9, y0 + y - 9, x0 + x + 9, y0 + y + 9), fill=(6, 6, 6, 255))
        # vieja: los tornillos giran y saltan medio segundo antes; se queda colgando de uno y cae
        k = dt - t0
        if k < 1.1:
            p = A.copy()
            for i, (x, y) in enumerate(pts):
                s = dt - (t0 - .62 + i * .13)
                if s < .13:
                    p.alpha_composite(_tornillo(17, .5 + max(0, s) * 40), (x - 17, y - 17))
            if k <= 0:
                im.alpha_composite(p, (x0, y0))
            else:
                g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                g.alpha_composite(p, (x0, y0))
                ang = -13 * _eo(k / .22) - 60 * max(0, k - .26) ** 1.5
                g = g.rotate(ang, resample=Image.BICUBIC, center=(x0 + 36, y0 + 36), translate=(0, int(2600 * max(0, k - .26) ** 2)))
                im.alpha_composite(g)
        # nueva: entra de golpe hacia la pared
        k = dt - t1
        if k > 0:
            e = 1 + .5 * (1 - _eo(k / .2))
            p = B.copy()
            for i, (x, y) in enumerate(pts):
                s = k - .18 - i * .08
                if s > 0:
                    p.alpha_composite(_tornillo(17, 6 * (1 - _eo(s / .3))), (x - 17, y - 17))
            if e > 1.002:
                q = p.resize((int(w * e), int(h * e)), Image.BICUBIC)
                qx, qy = int(x0 + w / 2 - q.width / 2), int(y0 + h / 2 - q.height / 2)
                caj = (max(0, -qx), max(0, -qy), min(q.width, W - qx), min(q.height, H - qy))
                im.alpha_composite(q.crop(caj), (max(0, qx), max(0, qy)))
            else:
                im.alpha_composite(p, (x0, y0))
        n = len(hereda)
        for i, s in enumerate(hereda):                                     # etiquetas estampadas que caen bajo la placa
            k = dt - _marca_t(marcas, 2 + i, t1 + .8 + i * .6)
            if k <= 0:
                continue
            aw = (w - 30 * (n - 1)) // n
            c = _metal(aw, 118, (74, 84, 76), 30 + i, 14)
            _f = _cabe(s, lambda t: fuente("b", t, "Bold Condensed"), 52, aw - 60)
            ImageDraw.Draw(c).text((aw / 2 + 2, 62), s, font=_f, fill=(0, 0, 0, 230), anchor="mm")
            ImageDraw.Draw(c).text((aw / 2, 59), s, font=_f, fill=(250, 240, 206, 255), anchor="mm")
            q = _eo(k / .28)
            c.putalpha(c.getchannel("A").point(lambda v: int(v * min(1, k / .12))))
            im.alpha_composite(c, (int(x0 + i * (aw + 30)), int(y0 + h + 44 + 60 * (1 - q))))
        return _bgra(_sombra(im, 0, 16), _entra_sale(dt, dur))
    return fn


# ------------------------------------------------------------------ 5 · borrado
def borrado(titulo, etapas, w=1460, h=560):
    """etapas = [(rótulo, texto), …]. Marcas: 0..n-1 = se teclea cada etapa · n = el barrido se come todo lo de arriba."""
    M = 50
    base = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
    d = ImageDraw.Draw(base)
    d.rounded_rectangle((M - 16, M - 16, M + w + 16, M + h + 16), 40, fill=(206, 212, 214, 255), outline=(120, 128, 132, 255), width=4)
    d.rounded_rectangle((M, M, M + w, M + h), 26, fill=(240, 246, 248, 255), outline=(150, 176, 188, 255), width=3)
    AZ, TI = (18, 104, 140), (24, 34, 40)
    d.rounded_rectangle((M, M, M + w, M + 92), 26, fill=AZ + (255,))
    d.rectangle((M, M + 50, M + w, M + 92), fill=AZ + (255,))
    d.text((M + 40, M + 46), titulo, font=_cabe(titulo, lambda t: fuente("b", t, "SemiBold Condensed"), 48, w - 200), fill=(255, 255, 255, 255), anchor="lm")
    for k in range(3):
        d.ellipse((M + w - 140 + k * 36, M + 36, M + w - 120 + k * 36, M + 56), fill=(190, 232, 246, 255))
    filas, y = [], M + 128
    for i, (rot, tx) in enumerate(etapas):
        f, ls, il = caja(tx, "b", 62, w - 400, 3, 1.2, 40, "SemiBold Condensed")
        filas.append((y, rot, f, ls, il))
        y += max(96, il * len(ls)) + 44

    def fn(dt, dur, marcas):
        n = len(etapas)
        tb = _marca_t(marcas, n, dur * .75)
        im = base.copy()
        cap = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(cap)
        for i, (yy, rot, f, ls, il) in enumerate(filas):
            k = dt - _marca_t(marcas, i, .5 + i * dur * .3)
            if k <= 0:
                continue
            ult = i == n - 1
            q = _eo(k / .2)
            dc.rounded_rectangle((M + 36, yy, M + 36 + 220 * q, yy + 70), 14, fill=((190, 34, 26) if ult else AZ) + (255,))
            if q > .9:
                dc.text((M + 146, yy + 35), rot, font=fuente("b", 42, "Bold Condensed"), fill=(255, 255, 255, 255), anchor="mm")
            vis = int((k - .1) * 48)
            for j, s in enumerate(ls):
                if vis > 0:
                    dc.text((M + 292, yy + 34 + j * il), s[:vis], font=f, fill=((150, 22, 16) if ult else TI) + (255,), anchor="lm")
                vis -= len(s)
        k = dt - tb
        if k > 0 and n > 1:                                                # barrido: de derecha a izquierda, hecho polvo de píxeles
            y1 = int(filas[-1][0] - 20)
            a = np.array(cap)
            xs = np.arange(a.shape[1], dtype=np.float32)
            fr = M + w - (w + 160) * _suave(k / 1.15)
            gr = np.random.default_rng(7).random((a.shape[0] // 6 + 1, a.shape[1] // 6 + 1)).repeat(6, 0).repeat(6, 1)[:a.shape[0], :a.shape[1]]
            queda = np.clip((fr - xs)[None] / 130 + gr, 0, 1) > .98
            a[:y1, :, 3] = a[:y1, :, 3] * queda[:y1]
            cap = Image.fromarray(a)
            im.alpha_composite(cap)
            if M < fr < M + w:
                b = Image.new("RGBA", (26, y1 - M - 100), (60, 190, 236, 190))
                im.alpha_composite(b, (int(fr), M + 100))
        else:
            im.alpha_composite(cap)
        u = _eo(dt / .32)
        if u < 1:
            p = im.resize((max(2, int(im.width * (.86 + .14 * u))),) * 1 + (max(2, int(im.height * (.86 + .14 * u))),), Image.BICUBIC)
            o = Image.new("RGBA", im.size, (0, 0, 0, 0))
            o.alpha_composite(p, ((im.width - p.width) // 2, (im.height - p.height) // 2))
            im = o
        return _bgra(_sombra(im, 0, 12), _entra_sale(dt, dur))
    return fn


# ------------------------------------------------------------------ 6 · relicario
def _oro(w, h, semilla=2):
    """Óvalo de oro viejo con volumen."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx, ny = (xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)
    r = np.hypot(nx, ny)
    luz = np.clip(.62 - .34 * nx * .6 - .46 * ny, .2, 1.25) + .5 * np.exp(-((nx + .36) ** 2 + (ny + .44) ** 2) * 9)
    aro = np.exp(-((r - .93) / .035) ** 2)
    luz = luz * (1 - .35 * np.clip((r - .80) / .1, 0, 1)) + aro * .5
    luz *= .86 + .22 * _ruido(w, h, 60, semilla)
    rgb = np.array((206, 158, 70), np.float32)[None, None] * luz[..., None]
    al = np.clip((1 - r) * w * .25, 0, 1) * 255
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 255), al]).astype(np.uint8), "RGBA")


def _media(foto, cara, w, h, frio):
    """Interior de una mitad: aro de oro + retrato oval."""
    im = _oro(w, h, 6)
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).ellipse((72, 80, w * 2 - 72, h * 2 - 80), fill=255)
    m = m.resize((w, h), Image.LANCZOS)
    f = _foto(foto, w, h, cara) if foto else Image.new("RGBA", (w, h), (40, 36, 34, 255))
    f = Image.alpha_composite(Image.new("RGBA", (w, h), (30, 28, 28, 255)), f)
    if frio:                                                               # la de abajo, en sepia apagado
        g = np.array(f.convert("L")).astype(np.float32)[..., None] / 255
        f = Image.fromarray((g * np.array((206, 186, 156), np.float32)).astype(np.uint8)).convert("RGBA")
    im.paste(f, (0, 0), m)
    ImageDraw.Draw(im).ellipse((36, 40, w - 36, h - 40), outline=(96, 66, 24, 255), width=5)
    return im


def relicario(izq, der, grabado="A", w=520, h=640):
    """izq/der = (foto, cara, rótulo, sub). Marcas: 0 = se abre · 1 = rótulo izquierdo · 2 = rótulo derecho."""
    tapa = _oro(w, h)
    d = ImageDraw.Draw(tapa)
    for k in range(18):                                                    # greca grabada alrededor
        a = k / 18 * 2 * math.pi
        x, y = w / 2 + math.cos(a) * w * .36, h / 2 + math.sin(a) * h * .37
        d.ellipse((x - 9, y - 9, x + 9, y + 9), outline=(108, 72, 24, 255), width=4)
    f = _se(210)
    d.text((w / 2 + 3, h / 2 + 4), grabado, font=f, fill=(255, 226, 150, 255), anchor="mm")
    d.text((w / 2, h / 2), grabado, font=f, fill=(104, 70, 24, 255), anchor="mm")
    I, D = _media(izq[0], izq[1], w, h, True), _media(der[0], der[1], w, h, False)
    W, H = w * 2 + 200, h + 330
    x0, y0 = W // 2, 90

    def rot(im, cx, k, t, s, col):
        if k <= 0:
            return
        q = _eo(k / .28)
        f1 = _cabe(t, lambda z: fuente("b", z, "Bold Condensed"), 58, w - 10)
        f2 = _cabe(s, lambda z: fuente("b", z, "SemiBold Condensed"), 38, w - 10)
        an = max(_ancho(t, f1), _ancho(s, f2)) + 56
        c = Image.new("RGBA", (int(an), 126), (0, 0, 0, 0))
        dc = ImageDraw.Draw(c)
        dc.rounded_rectangle((0, 0, an - 1, 125), 14, fill=(16, 14, 12, 242), outline=col + (255,), width=4)
        dc.text((an / 2, 42), t, font=f1, fill=(255, 244, 218, 255), anchor="mm")
        dc.text((an / 2, 94), s, font=f2, fill=col + (255,), anchor="mm")
        c.putalpha(c.getchannel("A").point(lambda v: int(v * q)))
        im.alpha_composite(c, (int(cx - an / 2), int(y0 + h + 14 + 30 * (1 - q))))

    def fn(dt, dur, marcas):
        ta = _marca_t(marcas, 0, .9)
        u = _suave((dt - ta) / .8)
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        di = ImageDraw.Draw(im)
        for k in range(9):                                                 # cadena
            a = k * 21
            di.ellipse((x0 + w / 2 - 12 + 5 * math.sin(k), y0 - 24 - a, x0 + w / 2 + 12 + 5 * math.sin(k), y0 + 4 - a), outline=(214, 170, 84, 255), width=6)
        im.alpha_composite(D, (x0, y0))
        c, s = math.cos(math.pi * u), math.sin(math.pi * u)
        fx, fu = x0 + w * c, 46 * s
        if abs(c) > .03:
            q4 = [(x0, y0), (fx, y0 - fu), (fx, y0 + h + fu), (x0, y0 + h)] if c > 0 else [(fx, y0 - fu), (x0, y0), (x0, y0 + h), (fx, y0 + h + fu)]
            im.alpha_composite(_persp(tapa if c > 0 else I, q4, W, H))
        if u > .5:
            for y in (y0 + h * .40, y0 + h * .56):                         # bisagra
                di.rounded_rectangle((x0 - 9, y, x0 + 9, y + 40), 7, fill=(150, 108, 44, 255), outline=(70, 46, 16, 255), width=2)
        rot(im, x0 - w / 2, dt - _marca_t(marcas, 1, ta + 1.2), izq[2], izq[3], (222, 196, 150))
        rot(im, x0 + w / 2, dt - _marca_t(marcas, 2, ta + 2.2), der[2], der[3], (120, 214, 246))
        dx = int(-w / 2 * (1 - u))
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        o.paste(im, (dx, int(30 * (1 - _eo(dt / .4)) + 5 * math.sin(dt * 1.4))))
        return _bgra(_sombra(o, 0, 18), _entra_sale(dt, dur))
    return fn
