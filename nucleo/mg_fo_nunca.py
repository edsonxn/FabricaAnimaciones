# -*- coding: utf-8 -*-
"""Kit Pip-Boy, 5.ª parte (1-ene-2027, `fo_nunca_20`): seis animaciones nuevas (§R48). Son OBJETOS del Yermo que cuentan el dato solos.
  medidor(antes, despues)       medidor de voz de una cabina: la aguja tartamudea con la frase cortada y luego corre suave
  llavero(llaves, vacia)        argolla que cuelga con una llave por persona; al final, la etiqueta que no trae llave
  diario(hojas, pie)            cuaderno cuya LETRA cambia con la mente de quien escribe: torpe, perfecta, deshecha
  urna(nombre, n, regla)        urna de lámina: caen papeletas, todas con el mismo nombre, y se van contando
  dial(emisoras, nueva)         dial de radio: la aguja pasa por las emisoras y en la última se prende (o se apaga) una luz nueva
  nucleos(ruta, sobra)          cuatro ranuras: entran tres núcleos, el tablero gira; la cuarta se pone roja
Todas: fn(dt, dur, marcas) → BGRA. Las marcas son segundos locales de la palabra que dispara cada paso."""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from mg_fo import _ancho, _bgra, _eo, _marca_t, fuente
from mg_fo_malvados import _papel_viejo, _suave
from mg_fo_misiones import _cabe, _entra_sale, _metal, _se, _sombra, _tornillo

FOS = (120, 255, 150)
CREMA = (238, 228, 198)
TINTA = (40, 32, 28)
ROJO = (214, 52, 38)
_ft = {}


def _mano(tam, cual="Inkfree.ttf"):
    k = (cual, int(tam))
    if k not in _ft:
        _ft[k] = ImageFont.truetype("C:/Windows/Fonts/" + cual, int(tam))
    return _ft[k]


def _b(tam):
    return fuente("b", tam, "Bold Condensed")


def _bc(s, tam, ancho):
    return _cabe(s, _b, tam, ancho)


def _chapa(w, h, semilla, base=(92, 104, 92), radio=26):
    im = _metal(w, h, base, semilla, radio)
    t = _tornillo(15, 20)
    for x, y in ((16, 16), (w - 46, 16), (16, h - 46), (w - 46, h - 46)):
        im.alpha_composite(t, (x, y))
    return im


# ---------------------------------------------------------------- 1 · MEDIDOR DE VOZ
def medidor(antes=("TRAVIS, ANTES", "S-si me... están e-escuchando..."), despues=("TRAVIS, AHORA", "Voz de galán, para siempre"), w=1120, h=640):
    """Marcas: 0 = empieza a hablar nervioso · 1 = cambia la voz."""
    caja = _chapa(w, h, 31)
    d = ImageDraw.Draw(caja)
    x0, y0, x1, y1 = 70, 60, w - 70, 430
    d.rounded_rectangle((x0 - 10, y0 - 10, x1 + 10, y1 + 10), 20, fill=(26, 28, 26, 255))
    d.rounded_rectangle((x0, y0, x1, y1), 14, fill=(240, 226, 176, 255))
    cx, cy, R = w / 2, y1 + 170, 440
    a0, a1 = math.radians(214), math.radians(326)
    pt = lambda a, r: (cx + r * math.cos(a), cy + r * math.sin(a))
    for i in range(41):
        a = a0 + (a1 - a0) * i / 40
        rojo = i > 29
        d.line([pt(a, R), pt(a, R - (34 if i % 5 == 0 else 18))], fill=(ROJO if rojo else TINTA) + (255,), width=6 if i % 5 == 0 else 3)
    d.arc((cx - R, cy - R, cx + R, cy + R), 214, 326, fill=TINTA + (255,), width=5)
    for i, s in ((3, "MIEDO"), (20, "VOZ"), (37, "GALÁN")):
        q = pt(a0 + (a1 - a0) * i / 40, R + 34)
        d.text(q, s, font=_b(40), fill=TINTA + (255,), anchor="mm")
    luz = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(luz).polygon([(x0 + 60, y0), (x0 + 260, y0), (x0 + 90, y1), (x0 - 0, y1), (x0, y0 + 60)], fill=(255, 255, 255, 26))

    def fn(dt, dur, marcas):
        t0, t1 = _marca_t(marcas, 0, .4), _marca_t(marcas, 1, dur * .55)
        im = caja.copy()
        dd = ImageDraw.Draw(im)
        nervio = dt < t1
        if dt < t0:
            v = .06
        elif nervio:
            k = dt - t0
            corte = 1.0 if math.sin(k * 7.3) + math.sin(k * 11.9) > -.2 else .12          # se corta a media palabra
            v = .10 + corte * (.17 + .13 * math.sin(k * 31) + .08 * math.sin(k * 53))
        else:
            k = dt - t1
            v = .25 + .62 * _suave(k / .9) + .05 * math.sin(k * 3.1)
        a = a0 + (a1 - a0) * max(0, min(1, v))
        m = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
        dm = ImageDraw.Draw(m)
        p, q = pt(a, R - 24), pt(a, 120)
        dm.line([(p[0] - x0 + 7, p[1] - y0 + 9), (q[0] - x0 + 7, q[1] - y0 + 9)], fill=(0, 0, 0, 70), width=8)
        dm.line([(p[0] - x0, p[1] - y0), (q[0] - x0, q[1] - y0)], fill=(170, 26, 20, 255), width=8)
        im.alpha_composite(m, (x0, y0))
        im.alpha_composite(luz)
        nom, fr = antes if nervio else despues
        dd.rounded_rectangle((70, 462, w - 70, h - 46), 12, fill=(12, 20, 14, 255), outline=(50, 70, 52, 255), width=4)
        dd.text((100, 496), nom, font=_b(36), fill=(255, 190, 90, 255), anchor="lm")
        n = len(fr) if not nervio else int(max(0, dt - t0) / max(.6, t1 - t0) * 1.25 * len(fr))
        k2 = 1 if nervio else _eo((dt - t1) / .3)
        dx = 3 * math.sin(dt * 47) if nervio and dt > t0 else 0
        dd.text((100 + dx, 552), fr[:n], font=_bc(fr, 50, w - 220), fill=FOS + (int(255 * k2),), anchor="lm")
        on = (not nervio) or (math.sin(dt * 23) > 0 and dt > t0)
        dd.ellipse((w - 128, 478, w - 100, 506), fill=(ROJO if on else (70, 26, 22)) + (255,))
        return _bgra(_sombra(im, 0, 16), _entra_sale(dt, dur))
    return fn


# ---------------------------------------------------------------- 2 · LLAVERO
def _llave(color, dientes, tam=210):
    s = 2
    im = Image.new("RGBA", (110 * s, tam * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    osc = tuple(int(c * .55) for c in color)
    for off, c in ((5, osc), (0, color)):
        o = off * s
        d.ellipse((15 * s + o, 0 + o, 95 * s + o, 80 * s + o), fill=c + (255,))
        d.rectangle((47 * s + o, 70 * s + o, 63 * s + o, (tam - 8) * s + o), fill=c + (255,))
        for i, l in enumerate(dientes):
            y = tam - 30 - i * 24
            d.rectangle((63 * s + o, (y - 7) * s + o, (63 + l) * s + o, (y + 7) * s + o), fill=c + (255,))
    d.ellipse((38 * s, 20 * s, 72 * s, 54 * s), fill=(0, 0, 0, 0))
    d.line([(51 * s, 84 * s), (51 * s, (tam - 14) * s)], fill=tuple(min(255, int(c * 1.35)) for c in color) + (255,), width=3 * s)
    return im.resize((110, tam), Image.LANCZOS)


def llavero(llaves=(("TED", "Strayer"), ("DUKOV", ""), ("DAVE", "")), vacia=("TENPENNY", "sin llave"), remate="LO QUE QUERÍA ERAN LAS LLAVES", w=1420, h=760):
    """Marcas: 0 = la etiqueta vacía (el que sí odia) · 1..n = cada llave · última = el remate."""
    col = ((206, 164, 78), (176, 180, 182), (190, 112, 66), (206, 164, 78))
    n = len(llaves)
    K = [_llave(col[i % 4], [(26, 14, 22), (14, 26, 18, 24), (22, 22, 12)][i % 3]) for i in range(n)]
    P0 = _papel_viejo(250, 128, 8)

    def placa(a, b, tacha=False):
        p = P0.copy()
        d = ImageDraw.Draw(p)
        d.rectangle((8, 8, 241, 119), outline=(ROJO if tacha else (120, 90, 40)) + (255,), width=4)
        d.text((125, 64 if not b else 48), a, font=_bc(a, 50, 210), fill=TINTA + (255,), anchor="mm")
        if b:
            d.text((125, 92), b, font=_bc(b, 34, 210), fill=((170, 26, 20) if tacha else (90, 66, 40)) + (255,), anchor="mm")
        return p
    placas = [placa(*vacia, tacha=True)] + [placa(*x) for x in llaves]

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        q = _eo(dt / .4)
        cy = int(-260 + 260 * q)
        d.arc((70, cy - 250, w - 70, cy + 250), 0, 180, fill=(60, 62, 62, 255), width=26)
        d.arc((74, cy - 250, w - 74, cy + 244), 0, 180, fill=(196, 200, 200, 255), width=12)
        for i in range(n + 1):
            t = _marca_t(marcas, i, .8 + i * 1.4)
            k = (dt - t) / .35
            if k <= 0:
                continue
            u = (i + .5) / (n + 1)
            x = 70 + (w - 140) * u
            y = cy + 247 * math.sqrt(max(0, 1 - ((x - w / 2) / (w / 2 - 70)) ** 2))
            ang = (10 * math.exp(-(dt - t) * 1.5) * math.cos((dt - t) * 6)) + 1.4 * math.sin(dt * 1.6 + i)
            pz = Image.new("RGBA", (300, 400), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pz)
            dp.line([(150, 0), (150, 62)], fill=(206, 190, 150, 255), width=5)
            if i:
                pz.alpha_composite(K[i - 1], (95, 26))
                pz.alpha_composite(placas[i], (25, 246))
            else:
                pz.alpha_composite(placas[0], (25, 60))
            pz = pz.rotate(ang, resample=Image.BICUBIC, center=(150, 0))
            im.alpha_composite(pz, (int(x - 150), max(0, int(y - 4 - 120 * (1 - _eo(k))))))
        tr = _marca_t(marcas, n + 1, dur * .8)
        if dt > tr:
            k = _eo((dt - tr) / .3)
            f = _bc(remate, 60, w - 200)
            tw = _ancho(remate, f) + 80
            d.rounded_rectangle((w / 2 - tw / 2 * k, h - 104, w / 2 + tw / 2 * k, h - 16), 12, fill=(16, 22, 16, 255), outline=(255, 190, 90, 255), width=4)
            if k > .8:
                d.text((w / 2, h - 60), remate, font=f, fill=(255, 214, 130, 255), anchor="mm")
        return _bgra(_sombra(im, 10, 16), _entra_sale(dt, dur))
    return fn


# ---------------------------------------------------------------- 3 · DIARIO CUYA LETRA CAMBIA
def _torpe(d, s, x, y, tam, color, sem, fuerza, n):
    r = random.Random(sem)
    for c in s[:n]:
        f = _mano(tam * (1 + r.uniform(-.16, .16) * fuerza))
        d.text((x, y + r.uniform(-9, 9) * fuerza), c, font=f, fill=color, anchor="ls", stroke_width=2 if tam < 100 else 4, stroke_fill=color)
        x += _ancho(c, f) * (1 + r.uniform(0, .18) * fuerza) if c != " " else tam * .32


def _parte(s, f, ancho):
    L, a = [], ""
    for p in s.split():
        if a and _ancho(a + " " + p, f) > ancho:
            L.append(a)
            a = p
        else:
            a = (a + " " + p).strip()
    return L + [a]


def diario(hojas, pie="CONTADO POR RADIO YERMO", w=900, h=800):
    """hojas = [(rótulo, texto, modo)], modo 0 torpe · 1 culta · 2 deshecha. Una hoja por marca; cada hoja nueva tapa la anterior girando sobre el lomo."""
    base = _papel_viejo(w, h, 44)
    d0 = ImageDraw.Draw(base)
    for y in range(190, h - 90, 78):
        d0.line([(60, y), (w - 50, y)], fill=(90, 110, 140, 90), width=3)
    d0.line([(120, 30), (120, h - 30)], fill=(180, 60, 50, 120), width=3)
    for y in range(70, h - 40, 110):
        d0.ellipse((26, y, 58, y + 32), fill=(20, 18, 16, 255))

    def hoja(i, av):
        rot, tx, modo = hojas[i]
        im = base.copy()
        d = ImageDraw.Draw(im)
        d.text((146, 96), rot, font=_b(54), fill=(150, 34, 26, 255), anchor="lm")
        if modo == 1:
            f = _mano(58, "segoesc.ttf")
            L = _parte(tx, f, w - 230)
        else:
            tam = 88 if modo == 0 else 190
            L = _parte(tx, _mano(tam * 1.1), w - 260)
        tot = int(av * sum(len(x) for x in L))
        y = 262 if modo != 2 else 420
        for j, x in enumerate(L):
            n = max(0, min(len(x), tot))
            tot -= len(x)
            if modo == 1:
                d.text((146, y), x[:n], font=f, fill=(24, 36, 84, 255), anchor="ls", stroke_width=1, stroke_fill=(24, 36, 84, 255))
            else:
                _torpe(d, x, 150, y, tam, (TINTA if modo == 0 else (110, 24, 18)) + (255,), 7 * i + j, 1.0 if modo == 0 else 2.6, n)
            y += 78 if modo == 1 else 104 if modo == 0 else 156
        d.text((w - 50, h - 44), pie, font=_b(26), fill=(96, 72, 48, 255), anchor="rm")
        return im

    def fn(dt, dur, marcas):
        ts = [_marca_t(marcas, i, i * dur / len(hojas)) for i in range(len(hojas))]
        i = max([j for j, t in enumerate(ts) if dt >= t] or [0])
        fin = ts[i + 1] if i + 1 < len(ts) else dur
        av = min(1, max(0, dt - ts[i] - .25) / max(.5, min(2.6, (fin - ts[i]) * .6)))
        k = _suave((dt - ts[i]) / .4) if i else 1
        im = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
        for o in (18, 9):
            im.alpha_composite(base, (20 + o, 20 + o))
        im.alpha_composite(hoja(i, av if k >= 1 else 0), (20, 20))
        if k < 1:
            v = hoja(i - 1, 1)
            an = max(4, int(w * math.cos(k * math.pi / 2)))
            v = v.resize((an, h), Image.BILINEAR)
            osc = Image.new("RGBA", v.size, (0, 0, 0, int(120 * k)))
            osc.putalpha(Image.fromarray(np.minimum(np.array(osc.getchannel("A")), np.array(v.getchannel("A")))))
            v.alpha_composite(osc)
            im.alpha_composite(v, (20, 20))
        im = im.rotate(-2.2 + .5 * math.sin(dt * .8), resample=Image.BICUBIC, expand=False)
        return _bgra(_sombra(im, 8, 14), _entra_sale(dt, dur))
    return fn


# ---------------------------------------------------------------- 4 · URNA
def urna(nombre="DAVE", n=7, rotulo="ELECCIONES LIBRES", sello="SIEMPRE GANA DAVE", w=1180, h=800):
    """Marcas: 0 = empiezan a caer · 1 = el sello · 2 (opcional) = alguien saca las papeletas de la urna."""
    bw, bh = 620, 420
    bx, by = 90, h - bh - 40
    cuerpo = _chapa(bw, bh, 12, (74, 92, 120), 16)
    d = ImageDraw.Draw(cuerpo)
    d.rectangle((70, 120, bw - 70, 330), fill=(232, 222, 190, 255), outline=(40, 40, 46, 255), width=5)
    d.text((bw / 2, 190), rotulo, font=_bc(rotulo, 58, bw - 180), fill=TINTA + (255,), anchor="mm")
    d.text((bw / 2, 270), "REPÚBLICA DE " + nombre, font=_bc("REPÚBLICA DE " + nombre, 54, bw - 180), fill=(160, 30, 24, 255), anchor="mm")
    tapa = _metal(bw + 50, 56, (92, 112, 142), 9, 12)
    ImageDraw.Draw(tapa).rounded_rectangle((bw / 2 - 105, 17, bw / 2 + 155, 38), 9, fill=(10, 12, 16, 255))
    pap = Image.new("RGBA", (230, 150), (0, 0, 0, 0))
    dp = ImageDraw.Draw(pap)
    dp.rectangle((0, 0, 229, 149), fill=(244, 238, 220, 255), outline=(110, 96, 70, 255), width=4)
    dp.rectangle((20, 54, 62, 96), outline=TINTA + (255,), width=5)
    dp.line([(26, 72), (40, 90), (70, 44)], fill=(170, 26, 20, 255), width=9)
    dp.text((144, 76), nombre, font=_bc(nombre, 62, 130), fill=TINTA + (255,), anchor="mm")

    def fn(dt, dur, marcas):
        t0, t1, t2 = _marca_t(marcas, 0, .4), _marca_t(marcas, 1, dur * .6), _marca_t(marcas, 2, 1e9)
        paso = max(.28, min(.8, (t1 - t0) / (n + .5)))
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        dentro = 0
        for i in range(n):
            k = (dt - t0 - i * paso) / .62
            if k >= 1:
                dentro += 1
            elif k > 0:
                y = -150 + (by - 60 + 150) * k ** 1.7
                p = pap.rotate((1 - k) * (22 if i % 2 else -18), resample=Image.BICUBIC, expand=True)
                corte = int(max(0, min(p.height, by - y)))
                if corte:
                    im.alpha_composite(p.crop((0, 0, p.width, corte)), (int(bx + bw / 2 - p.width / 2 + (1 - k) * (70 if i % 2 else -70)), max(0, int(y)))) if y >= 0 else \
                        im.alpha_composite(p.crop((0, int(-y), p.width, max(int(-y) + 1, corte))), (int(bx + bw / 2 - p.width / 2), 0))
        fuera = 0
        if dt > t2:
            for i in range(n):
                k = (dt - t2 - i * .12) / .7
                if k > 0:
                    fuera += 1
                if 0 < k < 1:
                    p = pap.rotate(-40 * k, resample=Image.BICUBIC, expand=True)
                    im.alpha_composite(p, (int(bx + bw / 2 - 110 + 420 * k), int(max(0, by - 90 - 260 * math.sin(k * math.pi)))))
        gol = 5 * math.exp(-((dt - t0) % paso) * 9) if t0 + .6 < dt < t0 + n * paso + .5 else 0
        im.alpha_composite(cuerpo, (bx, int(by + gol)))
        im.alpha_composite(tapa, (bx - 25, int(by - 22 + gol)))
        d = ImageDraw.Draw(im)
        X = bx + bw + 60
        d.rounded_rectangle((X, by + 20, w - 20, by + 330), 16, fill=(14, 20, 16, 255), outline=(70, 96, 74, 255), width=5)
        xm = (X + w - 20) / 2
        d.text((xm, by + 66), nombre, font=_b(62), fill=(255, 210, 120, 255), anchor="mm")
        v = max(0, dentro - fuera)
        d.text((xm, by + 162), str(v), font=fuente("mb", 124), fill=(FOS if not fuera else (255, 96, 74)) + (255,), anchor="mm")
        d.line([(X + 26, by + 240), (w - 46, by + 240)], fill=(70, 96, 74, 255), width=3)
        d.text((xm, by + 284), "LOS DEMÁS: 0" if not fuera else "PAPELETAS FUERA", font=_bc("PAPELETAS FUERA", 44, w - X - 60), fill=(200, 214, 200, 255), anchor="mm")
        if t1 < dt < t2:
            k = _eo((dt - t1) / .22)
            f = _bc(sello, 84, bw - 60)
            tw = int(_ancho(sello, f) + 70)
            b = Image.new("RGBA", (tw, 124), (250, 240, 212, 255))
            db = ImageDraw.Draw(b)
            db.rectangle((8, 8, tw - 9, 115), outline=(190, 28, 22, 255), width=6)
            db.text((tw / 2, 62), sello, font=f, fill=(190, 28, 22, 255), anchor="mm")
            z = 1 + .6 * (1 - k)
            b = b.resize((int(tw * z), int(124 * z)), Image.BILINEAR).rotate(6, resample=Image.BICUBIC, expand=True)
            b.putalpha(b.getchannel("A").point(lambda v: int(v * k)))
            im.alpha_composite(b, (max(0, int(bx + bw / 2 - b.width / 2)), max(0, int(by + 300 - b.height / 2))) if by + 300 + b.height / 2 <= h else (max(0, int(bx + bw / 2 - b.width / 2)), h - b.height))
        return _bgra(_sombra(im, 8, 14), _entra_sale(dt, dur))
    return fn


# ---------------------------------------------------------------- 5 · DIAL
def dial(emisoras, nueva, sub=("UNA SEÑORA SOLA, TOCANDO EL VIOLÍN",), apaga=False, w=1320, h=600):
    """emisoras = [(nombre, posición 0-1)], nueva = (nombre, posición). Marcas: 0 = la aguja camina · 1 = llega a la nueva y se prende · 2 = se apaga (si `apaga`)."""
    caja = _chapa(w, h, 55, (104, 74, 46), 40)
    d = ImageDraw.Draw(caja)
    x0, x1, y0, y1 = 80, w - 80, 70, 330
    d.rounded_rectangle((x0 - 14, y0 - 14, x1 + 14, y1 + 14), 24, fill=(30, 22, 16, 255))
    for i in range(7):
        y = 400 + i * 22
        d.rounded_rectangle((x0, y, x1 - 320, y + 10), 5, fill=(34, 24, 18, 255))
    px = lambda u: x0 + 60 + (x1 - x0 - 120) * u

    def perilla(im, ang, cx, cy, r=82):
        k = Image.new("RGBA", (r * 2, r * 2), (0, 0, 0, 0))
        dk = ImageDraw.Draw(k)
        dk.ellipse((0, 0, r * 2 - 1, r * 2 - 1), fill=(38, 30, 26, 255), outline=(190, 160, 110, 255), width=6)
        dk.ellipse((22, 22, r * 2 - 23, r * 2 - 23), fill=(66, 52, 42, 255))
        dk.rounded_rectangle((r - 6, 12, r + 6, 62), 5, fill=(244, 226, 180, 255))
        im.alpha_composite(k.rotate(ang, resample=Image.BICUBIC), (int(cx - r), int(cy - r)))

    def fn(dt, dur, marcas):
        t0, t1, t2 = _marca_t(marcas, 0, .5), _marca_t(marcas, 1, dur * .45), _marca_t(marcas, 2, 1e9)
        u = emisoras[0][1] + (nueva[1] - emisoras[0][1]) * _suave((dt - t0) / max(.6, t1 - t0))
        on = _eo((dt - t1) / .5) if dt > t1 else 0
        if apaga and dt > t2:
            k = dt - t2
            on *= 0 if k > .7 else (1 if math.sin(k * 40) > 0 else .2)
        im = caja.copy()
        vid = Image.new("RGBA", (x1 - x0, y1 - y0), (250, 206, 120, 255))
        g = np.linspace(1.0, .72, y1 - y0)[:, None, None]
        a = np.array(vid).astype(np.float32)
        a[..., :3] *= g * (.80 + .20 * on)
        im.paste(Image.fromarray(a.clip(0, 255).astype(np.uint8)), (x0, y0))
        dd = ImageDraw.Draw(im)
        for i in range(61):
            X = px(i / 60)
            dd.line([(X, 176), (X, 176 + (40 if i % 5 == 0 else 22))], fill=TINTA + (255,), width=5 if i % 5 == 0 else 3)
        for nom, p in emisoras:
            dd.text((px(p), 128), nom, font=_bc(nom, 46, 290), fill=(74, 50, 30, 255), anchor="mm")
        nx = px(nueva[1])
        nom = nueva[0] if dt > t1 and not (apaga and dt > t2 + .7) else ""
        if nom:
            f = _bc(nom, 62, 380)
            tw = _ancho(nom, f) / 2 + 22
            dd.rounded_rectangle((nx - tw, 234, nx + tw, 312), 12, fill=(150, 26, 20, int(255 * on)))
            dd.text((nx, 273), nom, font=f, fill=(255, 240, 210, int(255 * on)), anchor="mm")
        elif apaga and dt > t2 + .7:
            dd.text((nx, 273), "SIN SEÑAL", font=_b(54), fill=(120, 30, 24, 255), anchor="mm")
        dd.line([(px(u), y0 + 8), (px(u), y1 - 8)], fill=(190, 24, 18, 255), width=8)
        perilla(im, -260 * u, w - 190, 462)
        dd.ellipse((w - 356, 442, w - 316, 482), fill=(int(80 + 175 * on), int(30 + 190 * on), 40, 255), outline=(20, 16, 12, 255), width=4)
        s = sub[0]
        k = (dt - t1 - .4) / .4
        out = Image.new("RGBA", (w, h + 110), (0, 0, 0, 0))
        out.alpha_composite(im)
        if k > 0:
            do = ImageDraw.Draw(out)
            s = sub[1] if apaga and dt > t2 and len(sub) > 1 else s
            f = _bc(s, 50, w - 160)
            tw = _ancho(s, f) / 2 + 34
            do.rounded_rectangle((w / 2 - tw, h + 18, w / 2 + tw, h + 94), 12, fill=(16, 22, 16, int(255 * _eo(k))))
            do.text((w / 2, h + 56), s, font=f, fill=(255, 224, 150, int(255 * _eo(k))), anchor="mm")
        return _bgra(_sombra(out, 0, 14), _entra_sale(dt, dur))
    return fn


# ---------------------------------------------------------------- 6 · CUATRO NÚCLEOS
def nucleos(ruta, rotulos=("FUNCIONÓ", "NO SE BAJA NADIE"), w=1440, h=660):
    """Marcas: 0 = entran los tres · 1 = gira y sale el rótulo bueno · 2 = la cuarta ranura parpadea · 3 = entra el cuarto y todo se va a rojo."""
    nuc = Image.open(ruta).convert("RGBA")
    nuc = nuc.crop(nuc.getbbox()).rotate(90, expand=True)
    nuc.thumbnail((150, 260), Image.LANCZOS)
    panel = _chapa(w, h, 71, (120, 58, 48), 30)
    d = ImageDraw.Draw(panel)
    R = [(90 + i * 205, 130) for i in range(4)]
    for i, (x, y) in enumerate(R):
        d.rounded_rectangle((x, y, x + 176, y + 320), 26, fill=(18, 16, 16, 255), outline=(206, 196, 176, 255), width=7)
        d.text((x + 88, y - 42), str(i + 1), font=_b(64), fill=CREMA + (255,), anchor="mm")
    gx, gy, gr = w - 290, 300, 190
    d.ellipse((gx - gr - 14, gy - gr - 14, gx + gr + 14, gy + gr + 14), fill=(24, 22, 22, 255))
    d.ellipse((gx - gr, gy - gr, gx + gr, gy + gr), fill=(238, 226, 190, 255))
    d.pieslice((gx - gr + 10, gy - gr + 10, gx + gr - 10, gy + gr - 10), -30, 45, fill=(214, 62, 44, 255))
    d.ellipse((gx - gr + 60, gy - gr + 60, gx + gr - 60, gy + gr - 60), fill=(238, 226, 190, 255))
    d.text((gx, gy + 104), "VUELTAS", font=_b(40), fill=TINTA + (255,), anchor="mm")

    def fn(dt, dur, marcas):
        t0, t1, t2, t3 = (_marca_t(marcas, i, x) for i, x in enumerate((.5, 2.2, dur * .6, dur * .75)))
        im = panel.copy()
        dd = ImageDraw.Draw(im)
        for i, (x, y) in enumerate(R):
            t = t0 + i * .42 if i < 3 else t3
            k = (dt - t) / .28
            if k > 0:
                yy = y + 30 - int(200 * (1 - _eo(k)))
                c = nuc if yy >= y + 8 else nuc.crop((0, y + 8 - yy, nuc.width, nuc.height))
                im.alpha_composite(c, (int(x + 88 - nuc.width / 2), max(yy, y + 8)))
            on = k > .9
            col = (ROJO if i == 3 else FOS) if on else ((255, 170, 60) if i == 3 and dt > t2 and math.sin(dt * 12) > 0 else (52, 46, 44))
            dd.ellipse((x + 72, y + 338, x + 104, y + 370), fill=col + (255,), outline=(16, 14, 14, 255), width=4)
        if dt > t3:
            v = .62 + .36 * _suave((dt - t3) / .8) + .015 * math.sin(dt * 40)
        else:
            v = .55 * _suave((dt - t0 - .8) / 1.4) + (.02 * math.sin(dt * 9) if dt > t0 + 1 else 0)
        a = math.radians(-225 + 270 * v)
        dd.line([(gx, gy), (gx + (gr - 30) * math.cos(a), gy + (gr - 30) * math.sin(a))], fill=(30, 24, 22, 255), width=12)
        dd.ellipse((gx - 20, gy - 20, gx + 20, gy + 20), fill=(30, 24, 22, 255))
        dd.rounded_rectangle((90, h - 128, w - 90, h - 36), 14, fill=(14, 12, 12, 255))
        tx, c = ("", FOS)
        if dt > t3 + .5:
            tx, c = rotulos[1], (255, 96, 74)
        elif dt > t2:
            tx, c = "RANURA 4: VACÍA", (255, 190, 90)
        elif dt > t1:
            tx, c = rotulos[0], FOS
        if tx:
            dd.text((w / 2, h - 82), tx, font=_bc(tx, 66, w - 260), fill=c + (255,), anchor="mm")
        out = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
        amp = (7 if dt > t3 else 2.5 if dt > t0 + 1 else 0)
        out.alpha_composite(im, (int(20 + amp * math.sin(dt * 37)), int(20 + amp * math.cos(dt * 31))))
        return _bgra(_sombra(out, 6, 14), _entra_sale(dt, dur))
    return fn
