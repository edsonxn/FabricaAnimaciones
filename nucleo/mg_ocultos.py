# -*- coding: utf-8 -*-
"""Kit PREMIOS OCULTOS (31-dic-2026, `wow_premios_ocultos`, §R48: animaciones NUEVAS de Crónicas de Warcraft para listas de escondites).
Firma de mg_atlas / mg_farmeo: pieza(img, t, ..., marcas=(), dur=) sobre un lienzo RGBA 1920x1080; t y marcas RELATIVOS a la pieza.
  trampilla(n, nombre, nivel, faccion, icono)  título del puesto: dos losas de piedra se separan y el premio brilla en el hueco
  brujula(sitio, coords)                       brújula de latón: la aguja busca y se clava; las coordenadas ruedan hasta su número
  nota(opciones, elige)                        símbolo en el suelo + mensajes a elegir: la mano salta a cada uno en su marca
  mitad(ciudades, destino)                     tres ciudades goblin llenan su frasco y la mitad cae al de Vista Eterna
  enfria(icono, tramos, usos)                  reloj de arena circular: tramo que sirve / tramo de espera, con los usos que quedan
  envio(icono, golpes, remate)                 guía de paquetería: cada golpe acerca la caja y al final cae el sello ENTREGADO
  compras(titulo, renglones)                   lista de la compra escrita a mano: cada renglón se apunta en su marca
  paso(zona, porcentaje, icono)                huellas que se alargan al entrar en su zona y vuelven a lo normal al salir
Cero cifras inventadas: solo las que dice el guion. Prueba: python nucleo/mg_ocultos.py → videos/_kit_ocultos.jpg (hoja)."""
import functools
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import mg_atlas as A
from mg_farmeo import AZUL_A, CREMA, FACCION, MORADO, ORO, ORO_C, ROJO_H, TINTA, _aj, _m, _tx  # noqa: F401

VERDE, VERDE_C, LUZ = (52, 140, 60), (150, 240, 130), (255, 214, 110)


def _lz(w, h): return Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))


@functools.lru_cache(maxsize=40)
def _halo(r, col, fuerza=1.0):
    """resplandor redondo (radio r) que se apaga hacia afuera."""
    y, x = np.mgrid[-r:r, -r:r].astype(np.float32)
    k = np.clip(1 - np.hypot(x, y) / r, 0, 1) ** 1.8 * 255 * fuerza
    a = np.zeros((2 * r, 2 * r, 4), np.uint8)
    a[..., :3] = col
    a[..., 3] = np.clip(k, 0, 255)
    return Image.fromarray(a)


@functools.lru_cache(maxsize=24)
def _piedra(w, h, semilla=3):
    """losa gris azulada con grano, grietas y canto biselado."""
    import cv2
    r = np.random.default_rng(semilla)
    g = cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 1.0) * 16
    m = cv2.resize(cv2.GaussianBlur(r.normal(0, 1, (h // 12 + 2, w // 12 + 2)).astype(np.float32), (0, 0), 1.2), (w, h), interpolation=cv2.INTER_CUBIC) * 22
    b = np.array([92, 96, 106], np.float32) + (g + m)[..., None]
    b *= (1.16 - .42 * np.linspace(0, 1, h, dtype=np.float32))[:, None, None]
    im = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    for _ in range(max(2, w // 170)):                       # grietas: línea oscura + filo claro
        x, y, p = r.uniform(.1, .9) * w, r.choice((0, h)), []
        s = 1 if y == 0 else -1
        for _ in range(int(r.integers(4, 8))):
            p.append((x, y)); x += r.normal(0, 13); y += s * r.uniform(8, 20)
        d.line([(a + 1, c + 2) for a, c in p], fill=(168, 172, 182, 150), width=2)
        d.line(p, fill=(28, 30, 36, 255), width=3)
    q = Image.new("L", (w, h), 0)
    ImageDraw.Draw(q).rounded_rectangle((0, 0, w - 1, h - 1), 12, fill=255)
    im.putalpha(q)
    d.rounded_rectangle((2, 2, w - 3, h - 3), 11, outline=(26, 28, 34, 255), width=5)
    d.line((14, 8, w - 14, 8), fill=(190, 194, 204, 255), width=3)
    d.line((14, h - 9, w - 14, h - 9), fill=(40, 42, 50, 255), width=3)
    return im


def _icono(ic, lado, borde=5):
    q = _lz(lado, lado)
    q.alpha_composite(ic.convert("RGBA").resize((lado - 2 * borde, lado - 2 * borde), Image.LANCZOS), (borde, borde))
    ImageDraw.Draw(q).rectangle((borde // 2, borde // 2, lado - 1 - borde // 2, lado - 1 - borde // 2), outline=ORO + (255,), width=borde)
    return q


def _sale(img, capa, xy, a, giro=0.0, esc=1.0, op=.6):
    s, _ = A.sombra(capa, 10, op)
    if abs(giro) > .05:
        s = s.rotate(giro, expand=True, resample=Image.BICUBIC)
    A.pegar(img, s, xy[0], xy[1], alfa=a, escala=esc, centro=True)


# ------------------------------------------------------------------ 1. título del puesto
def trampilla(img, t, n=1, nombre="", nivel=1, faccion="ambas", icono=None, dur=5.2, xy=(480, 830), etiqueta=None):
    a = A.env(t, dur, .16, .3)
    if a <= 0:
        return
    W, H = 860, 300
    L = _lz(W, H)
    abre = A.suave((t - .42) / .55) * (1 - A.suave((t - dur + .55) / .4))
    # nicho oscuro con luz que sale del premio
    d = ImageDraw.Draw(L)
    d.rounded_rectangle((12, 12, W - 13, H - 13), 16, fill=(16, 12, 14, 255), outline=(70, 58, 40, 255), width=6)
    cx, cy = 168, 150
    if abre > 0:
        p = .82 + .18 * math.sin(t * 5)
        g = _halo(260, LUZ, .85)
        k = _lz(W, H); k.alpha_composite(g.crop((max(0, 260 - cx), 260 - cy, 260 - cx + W, 260 - cy + H)).crop((0, 0, min(W, 520), H)), (0, 0))
        k.putalpha(k.getchannel("A").point(lambda v: int(v * abre * p)))
        L.alpha_composite(k)
        for i in range(10):                                  # chispas que suben desde el premio
            f = (t * .5 + i * .37) % 1
            x, y = cx + 110 * math.sin(i * 2.4 + t), cy + 95 - 200 * f
            r = 4 * (1 - f) + 1
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 236, 170, int(230 * (1 - f) * abre)))
        if icono is not None:
            ic = _icono(icono, 178)
            A.pegar(L, ic, cx, cy, escala=.7 + .3 * A.rebote((t - .5) / .45), centro=True)
        x0 = 292
        _tx(d, x0, 82, nombre, _aj(50, nombre, W - x0 - 34), CREMA, "lm", 4)
        txt, col = FACCION[faccion]
        f = A.fuente("cinzel", 27, "Black"); w = A.texto_ancho(f, txt) + 36
        d.rounded_rectangle((x0, 128, x0 + w, 174), 10, fill=col + (255,), outline=(250, 240, 214, 255), width=2)
        _tx(d, x0 + w / 2, 151, txt, f, (255, 255, 255), borde=1)
        s = etiqueta or f"DESDE EL NIVEL {nivel}"
        _tx(d, x0, 222, s, _aj(38, s, W - x0 - 34), ORO_C, "lm", 4)
    # dos losas: se corren a los lados y dejan ver el hueco
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle((12, 12, W - 13, H - 13), 16, fill=255)
    if abre < 1:
        T_ = _lz(W, H)
        iz, de = _piedra(W // 2, H - 24, 3 + n), _piedra(W // 2, H - 24, 40 + n)
        mv = int((W / 2 + 6) * abre)
        tiembla = int(3 * math.sin(t * 70)) if .25 < t < .5 else 0
        A.pegar(T_, iz, -mv + tiembla, 12); A.pegar(T_, de, W // 2 + mv + tiembla, 12)
        T_.putalpha(Image.composite(T_.getchannel("A"), Image.new("L", (W, H), 0), m))
        L.alpha_composite(T_)
        if abre < .5:
            q = _lz(190, 190); dq = ImageDraw.Draw(q)
            dq.ellipse((5, 5, 184, 184), fill=(30, 26, 28, 255), outline=ORO + (255,), width=8)
            _tx(dq, 95, 93, str(n), A.fuente("cinzel", 108 if n < 10 else 88, "Black"), ORO_C, borde=5)
            A.pegar(L, q, W // 2 + tiembla, H // 2, alfa=1 - abre * 2, escala=.6 + .4 * A.rebote(t / .3), centro=True)
    d = ImageDraw.Draw(L)
    d.rounded_rectangle((8, 8, W - 9, H - 9), 18, outline=(36, 28, 20, 255), width=10)
    d.rounded_rectangle((13, 13, W - 14, H - 14), 14, outline=ORO + (255,), width=3)
    if abre >= .5:                                          # el número queda en la esquina, sobre el marco
        q = _lz(96, 96); dq = ImageDraw.Draw(q)
        dq.ellipse((4, 4, 91, 91), fill=(30, 26, 28, 255), outline=ORO + (255,), width=6)
        _tx(dq, 48, 47, str(n), A.fuente("cinzel", 54 if n < 10 else 44, "Black"), ORO_C, borde=3)
        M_ = _lz(W + 60, H + 60); M_.alpha_composite(L, (40, 40))
        A.pegar(M_, q, 52, 52, escala=A.rebote((t - .75) / .3), centro=True); L = M_
    _sale(img, L, (xy[0], xy[1] + 60 * (1 - A.rebote(t / .3))), a)


# ------------------------------------------------------------------ 2. coordenadas
def _rueda(d, x, y, s, f, t, col):
    """texto cuyas cifras giran y se clavan de izquierda a derecha."""
    for i, c in enumerate(s):
        if c.isdigit() and t < .35 + .07 * i:
            c = str((int(c) + int(t * 26) + i * 3) % 10)
        _tx(d, x, y, c, f, col, "lm", 4)
        x += d.textlength(c if not c.isdigit() else "0", font=f)
    return x


def brujula(img, t, sitio="", coords="", sub="", dur=5.0, xy=(1420, 850), rumbo=35):
    a = A.env(t, dur, .25, .3)
    if a <= 0:
        return
    fz = A.fuente("cinzel", 60, "Black")
    while A.texto_ancho(fz, coords) > 760 and fz.size > 30:
        fz = A.fuente("cinzel", fz.size - 2, "Black")
    fs = _aj(34, sitio, 780, minimo=26)
    an = sum(A.texto_ancho(fz, "0" if c.isdigit() else c) for c in coords)   # la rueda pinta cada cifra con el ancho del 0
    W = int(max(an, A.texto_ancho(fz, coords), A.texto_ancho(fs, sitio), 300) + 300); H = 214
    L = _lz(W, H)
    b = A.placa(W - 96, 158, borde=ORO, fondo=(22, 26, 34), op=246, radio=16, grosor=4, adorno=True)
    ab = A.suave((t - .12) / .3)                            # la placa sale de detrás de la brújula
    b = b.crop((0, 0, max(2, int(b.width * ab)), b.height)); L.alpha_composite(b, (96, 28))
    if ab >= .98:
        d = ImageDraw.Draw(L)
        _tx(d, 226, 66, sitio, fs, CREMA, "lm", 3)
        _rueda(d, 226, 128 if not sub else 120, coords, fz, t - .4, LUZ)
        if sub:
            _tx(d, 226, 164, sub, _aj(24, sub, W - 260, minimo=20), (206, 214, 226), "lm", 2)
    c = _lz(214, 214); d = ImageDraw.Draw(c); o = 107
    d.ellipse((3, 3, 210, 210), fill=(96, 66, 24, 255), outline=(40, 26, 10, 255), width=4)
    d.ellipse((11, 11, 202, 202), outline=(236, 196, 104, 255), width=5)
    d.ellipse((22, 22, 191, 191), fill=(238, 226, 196, 255), outline=(70, 46, 18, 255), width=4)
    for i in range(32):
        g = math.tau * i / 32; r0 = 66 if i % 4 == 0 else 74
        d.line((o + r0 * math.sin(g), o - r0 * math.cos(g), o + 80 * math.sin(g), o - 80 * math.cos(g)), fill=(70, 46, 18, 255), width=4 if i % 4 == 0 else 2)
    for s, g in (("N", 0), ("E", 90), ("S", 180), ("O", 270)):
        _tx(d, o + 50 * math.sin(math.radians(g)), o - 50 * math.cos(math.radians(g)), s, A.fuente("cinzel", 25, "Black"), (110, 30, 20) if s == "N" else TINTA, borde=0)
    g = math.radians(rumbo + 420 * math.exp(-2.6 * t) * math.cos(t * 6.5))
    s, k = math.sin(g), math.cos(g)
    P = lambda u, v: (o + u * k + v * s, o + u * s - v * k)
    d.polygon([P(-11, 0), P(0, 72), P(0, 0)], fill=(214, 44, 32, 255)); d.polygon([P(11, 0), P(0, 72), P(0, 0)], fill=(150, 22, 16, 255))
    d.polygon([P(-11, 0), P(0, -72), P(0, 0)], fill=(70, 76, 90, 255)); d.polygon([P(11, 0), P(0, -72), P(0, 0)], fill=(36, 40, 50, 255))
    d.ellipse((o - 10, o - 10, o + 10, o + 10), fill=(236, 196, 104, 255), outline=(60, 40, 14, 255), width=3)
    d.arc((30, 30, 183, 183), 200, 262, fill=(255, 255, 255, 200), width=5)
    A.pegar(L, c, 107, 107, escala=A.rebote(t / .3), centro=True)
    _sale(img, L, xy, a)


# ------------------------------------------------------------------ 3. nota en el suelo
def nota(img, t, opciones=(), marcas=(), dur=9.0, xy=(1380, 520), titulo="ELIGE TU MENSAJE", simbolo=None):
    a = A.env(t, dur, .3, .3)
    if a <= 0:
        return
    W, H = 860, 190 + 108 * len(opciones)
    L = _lz(W, H)
    pg = A.pergamino(W, H, semilla=77).convert("RGBA"); L.alpha_composite(pg)
    d = ImageDraw.Draw(L)
    d.rounded_rectangle((6, 6, W - 7, H - 7), 14, outline=(104, 62, 26, 255), width=7)
    if simbolo is not None:
        L.alpha_composite(_icono(simbolo, 104), (34, 30))
    _tx(d, 164 if simbolo is not None else 40, 82, titulo, _aj(46, titulo, W - 210), TINTA, "lm", 0)
    d.line((34, 148, W - 34, 148), fill=(104, 62, 26, 255), width=4)
    vis = [i for i in range(len(opciones)) if t >= _m(marcas, i, .5 + i)]
    act = vis[-1] if vis else -1
    for i, o in enumerate(opciones):
        y = 218 + 108 * i; on = i == act
        dt = t - _m(marcas, i, .5 + i)
        k = A.suave(dt / .2) if i in vis else 0
        fo = (38, 23, 12) if not on else (30, 74, 116)
        x0 = 40 - int(8 * k) if on else 40
        d.rounded_rectangle((x0, y - 44, W - x0, y + 44), 14, fill=fo + (255,), outline=(LUZ if on else (120, 84, 44)) + (255,), width=6 if on else 3)
        if i in vis:
            _tx(d, 112, y, o, _aj(38, o, W - 170), (255, 246, 214) if on else (206, 190, 160), "lm", 3)
        else:
            _tx(d, 112, y, "· · ·", A.fuente("cinzel", 38, "Black"), (150, 128, 98), "lm", 2)
        d.ellipse((62, y - 14, 90, y + 14), fill=(LUZ if on else (74, 48, 24)) + (255,), outline=(240, 226, 196, 255), width=3)
    _sale(img, L, (xy[0], xy[1] + 40 * (1 - A.rebote(t / .4))), a, giro=1.6)
    if act >= 0:                                            # el mensaje elegido arde en el suelo, debajo del papel
        dt = t - _m(marcas, act, .5 + act)
        if dt < .5:
            A.pegar(img, _halo(300, LUZ, .7), xy[0], xy[1] - H // 2 + 218 + 108 * act, alfa=(1 - dt / .5) * a, centro=True)


# ------------------------------------------------------------------ 4. la mitad para Vista Eterna
def _frasco(d, x, y, w, h, k, col, t, i=0):
    d.rounded_rectangle((x - w / 2, y, x + w / 2, y + h), 20, fill=(20, 26, 34, 255), outline=(196, 210, 224, 255), width=5)
    k = A.clamp(k)
    if k > .01:
        y0 = y + h - 8 - (h - 22) * k
        d.rounded_rectangle((x - w / 2 + 8, y0, x + w / 2 - 8, y + h - 8), 13, fill=col + (255,))
        n = 14; p = [(x - w / 2 + 8 + (w - 16) * j / n, y0 + 4 * math.sin(t * 5 + j * .9 + i)) for j in range(n + 1)]
        cl = tuple(min(255, c + 70) for c in col)
        d.line(p, fill=cl + (255,), width=6)
        for j in range(3):
            f = (t * .6 + j * .34 + i * .2) % 1; yy = y + h - 16 - (h - 30) * k * f; xx = x + w * .26 * math.sin(j * 2.2 + t)
            d.ellipse((xx - 4, yy - 4, xx + 4, yy + 4), outline=cl + (230,), width=2)
    d.line((x - w / 2 + 16, y + 18, x - w / 2 + 16, y + h - 26), fill=(255, 255, 255, 90), width=6)
    d.rounded_rectangle((x - w * .36, y - 22, x + w * .36, y + 6), 8, fill=(120, 80, 42, 255), outline=(60, 36, 16, 255), width=3)


def mitad(img, t, ciudades=("BAHÍA DEL BOTÍN", "GADGETZAN", "TRINQUETE"), destino="VISTA ETERNA", marcas=(), dur=10.0, xy=(960, 540)):
    """marcas 0-2 = cada ciudad; marca 3 = la mitad pasa a Vista Eterna."""
    a = A.env(t, dur, .3, .3)
    if a <= 0:
        return
    W, H = 1180, 760
    L = A.placa(W, H, fondo=(18, 24, 34), op=246, radio=20, grosor=5, adorno=True); d = ImageDraw.Draw(L)
    cae = _m(marcas, 3, 4.0); kc = A.suave((t - cae) / 1.4)
    cols = ((206, 74, 40), (222, 160, 44), (70, 150, 84)); xs = (220, 590, 960)
    for i, (c, x) in enumerate(zip(ciudades, xs)):
        k = A.suave((t - _m(marcas, i, .4 + .8 * i)) / .9)
        _tx(d, x, 52, c, _aj(33, c, 330), CREMA if k > 0 else (150, 152, 160), borde=3)
        _frasco(d, x, 104, 150, 220, .86 * k, cols[i], t, i)
        if kc > 0:                                          # el chorro: la mitad baja, la ciudad no pierde nada
            x1, y1 = 590 + (x - 590) * .16, 500
            for j in range(16):
                f = (t * 1.1 + j / 16) % 1
                if f > kc * 1.2:
                    continue
                px = x + (x1 - x) * f; py = 334 + (y1 - 334) * f ** 1.5; r = 9 - 3 * f
                d.ellipse((px - r, py - r, px + r, py + r), fill=cols[i] + (255,), outline=(255, 240, 200, 255), width=2)
            _tx(d, x + (74 if x <= 590 else -74), 362, "½", A.fuente("cinzel", 52, "Black"), LUZ, borde=4)
    _frasco(d, 590, 500, 420, 170, .5 * kc, (76, 148, 214), t, 5)
    _tx(d, 590, 712, destino, A.fuente("cinzel", 46, "Black"), ORO_C if kc > 0 else (150, 152, 160), borde=4)
    _sale(img, L, (xy[0], xy[1] + 50 * (1 - A.rebote(t / .4))), a)


# ------------------------------------------------------------------ 5. sirve / espera
def enfria(img, t, icono=None, sirve=("SIRVE", "10 min", 10), espera=("ESPERA", "30 min", 30), usos=0, marcas=(), dur=7.0, xy=(1430, 500)):
    """marca 0 = corre lo que dura; marca 1 = corre la espera. Los arcos guardan la proporción real entre los dos tiempos."""
    a = A.env(t, dur, .25, .3)
    if a <= 0:
        return
    W, H = 680, 640
    L = A.placa(W, H, fondo=(20, 22, 30), op=246, radio=22, grosor=5, adorno=True); d = ImageDraw.Draw(L)
    cx, cy, R = W / 2, 268, 206
    tot = sirve[2] + espera[2]; g1 = 360 * sirve[2] / tot
    k1, k2 = A.suave((t - _m(marcas, 0, .5)) / 1.1), A.suave((t - _m(marcas, 1, 2.2)) / 1.6)
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(12, 13, 18, 255), outline=(92, 78, 50, 255), width=4)
    B = (cx - R + 9, cy - R + 9, cx + R - 9, cy + R - 9)
    if k1 > 0:
        d.arc(B, -90, -90 + g1 * k1, fill=(92, 208, 92, 255), width=38)
    if k2 > 0:
        d.arc(B, -90 + g1, -90 + g1 + (360 - g1) * k2, fill=(206, 62, 44, 255), width=38)
    for i in range(int(tot // 5 if tot >= 20 else tot)):          # muescas
        n = tot // 5 if tot >= 20 else tot; g = math.tau * i / n
        d.line((cx + (R - 46) * math.sin(g), cy - (R - 46) * math.cos(g), cx + (R - 4) * math.sin(g), cy - (R - 4) * math.cos(g)), fill=(12, 13, 18, 255), width=4)
    if icono is not None:
        ic = _icono(icono, 208)
        if k2 > 0 and k2 < 1:                               # en espera, el ícono se apaga como en la barra del juego
            v = Image.new("RGBA", ic.size, (0, 0, 0, 0)); ImageDraw.Draw(v).pieslice((-90, -90, 298, 298), -90 + 360 * k2, 270, fill=(0, 0, 0, 175)); ic.alpha_composite(v)
        A.pegar(L, ic, cx, cy, escala=1 + .05 * math.sin(t * 6) * (k1 if k2 == 0 else 0), centro=True)
    for x, (q, s, _), col, k in ((W * .27, sirve, (150, 240, 130), k1), (W * .73, espera, (255, 150, 126), k2)):
        if k > 0:
            _tx(d, x, 518, q, _aj(29, q, 300), (226, 228, 236), borde=2); _tx(d, x, 572, s, A.fuente("cinzel", 52, "Black"), col, borde=4)
    _sale(img, L, (xy[0], xy[1] + 40 * (1 - A.rebote(t / .35))), a)
    if usos:                                                # los usos, como cuentas colgadas arriba
        for i in range(usos):
            x = xy[0] + (i - (usos - 1) / 2) * 74; y = xy[1] + H / 2 + 46
            q = _lz(64, 64); dq = ImageDraw.Draw(q)
            dq.ellipse((3, 3, 60, 60), fill=(222, 160, 44, 255), outline=(40, 26, 10, 255), width=5); dq.arc((13, 13, 50, 50), 190, 280, fill=(255, 246, 210, 255), width=5)
            A.pegar(img, q, x, y, alfa=a, escala=A.rebote((t - .3 - .1 * i) / .25), centro=True)


# ------------------------------------------------------------------ 6. robot de entregas
def envio(img, t, icono=None, golpes=8, hechos=(), remate="467 DE FUEGO", marca=4.0, dur=9.0, xy=(960, 800), titulo="ROBOT DE ENTREGAS", corto=None):
    """hechos = segundos de cada golpe (si faltan, se reparten hasta `marca`); en `marca` cae el sello."""
    a = A.env(t, dur, .25, .3)
    if a <= 0:
        return
    W, H = 1240, 330
    L = Image.new("RGBA", (W, H), (236, 226, 204, 255)); d = ImageDraw.Draw(L)
    d.rectangle((0, 0, W, 78), fill=(178, 60, 30, 255)); d.rectangle((3, 3, W - 4, H - 4), outline=(70, 40, 20, 255), width=7)
    _tx(d, 34, 40, titulo, _aj(44, titulo, 700), (255, 246, 220), "lm", 3)
    r = np.random.default_rng(9); x = W - 330                # código de barras
    while x < W - 40:
        w = int(r.integers(3, 10)); d.rectangle((x, 16, x + w, 62), fill=(255, 246, 220, 255)); x += w + int(r.integers(3, 8))
    x0, x1, y = 120, W - 210, 196
    d.rounded_rectangle((x0, y - 8, x1, y + 8), 8, fill=(150, 130, 100, 255))
    H_ = list(hechos) or [.6 + (marca - .9) * i / golpes for i in range(golpes)]
    n = sum(t >= h for h in H_)
    ult = max([h for h in H_ if t >= h], default=-9)
    av = (n - 1 + A.suave((t - ult) / .22)) / golpes if n else 0
    xc = x0 + (x1 - x0) * av
    d.rounded_rectangle((x0, y - 8, max(x0 + 10, xc), y + 8), 8, fill=(206, 84, 40, 255))
    for i in range(golpes):
        px = x0 + (x1 - x0) * (i + 1) / golpes; on = i < n
        d.ellipse((px - 19, y - 19, px + 19, y + 19), fill=((206, 84, 40) if on else (226, 214, 188)) + (255,), outline=(70, 40, 20, 255), width=4)
        _tx(d, px, y + 48, str(i + 1), A.fuente("cinzel", 27, "Black"), TINTA, borde=0)
    d.ellipse((W - 168, y - 62, W - 44, y + 62), outline=(168, 28, 22, 255), width=10); d.ellipse((W - 132, y - 26, W - 80, y + 26), fill=(168, 28, 22, 255))
    if corto:
        _tx(d, x0, 296, corto, _aj(28, corto, 900), (120, 40, 20), "lm", 0)
    if icono is not None:
        ic = _icono(icono, 92); br = -16 * abs(math.sin((t - ult) * 14)) * math.exp(-(t - ult) * 6)
        A.pegar(L, ic, xc, y - 14 + br, centro=True)
    ang = 5 * math.exp(-3 * t) * math.sin(t * 9)
    _sale(img, L, (xy[0], xy[1] + 260 * (1 - A.rebote(t / .4))), a, giro=ang)
    k = (t - marca) / .22
    if k > 0:
        A.pegar(img, _halo(330, (255, 120, 40), .9), xy[0] + 40, xy[1] + 20, alfa=a * max(0, 1 - (t - marca) / .8), centro=True)
        A.sello(img, t - marca, (xy[0] + 40, xy[1] + 20), remate, dur=max(.5, dur - marca), color=(178, 30, 24), giro=-5, tam=1.25)


# ------------------------------------------------------------------ 7. lista del chef
def compras(img, t, titulo="COMPRAS", renglones=(), marcas=(), tacha=(), dur=9.0, xy=(1430, 500), firma="Skonk, chef"):
    """renglones = [(ícono | None, texto, lugar)]; marcas = cuándo se apunta cada uno; tacha = cuándo se cumple."""
    a = A.env(t, dur, .3, .3)
    if a <= 0:
        return
    W, H = 780, 250 + 150 * len(renglones)
    L = _lz(W, H); L.alpha_composite(A.pergamino(W, H, semilla=52).convert("RGBA")); d = ImageDraw.Draw(L)
    for cx, cy, r in ((W - 120, 90, 46), (90, H - 100, 34)):  # manchas de grasa: es un ogro
        q = _halo(r * 2, (120, 74, 26), .55); L.alpha_composite(q, (int(cx - 2 * r) if cx + 2 * r <= W else W - 4 * r, max(0, int(cy - 2 * r))))
    fm = lambda s, tam, w: _mano(s, tam, w)
    d.text((44, 40), titulo, font=fm(titulo, 74, W - 100), fill=(96, 28, 14, 255))
    d.line((44, 134, W - 60, 128), fill=(96, 28, 14, 255), width=5)
    for i, (ic, s, lug) in enumerate(renglones):
        m = _m(marcas, i, .6 + 1.2 * i)
        if t < m:
            continue
        y = 164 + 150 * i; k = A.clamp((t - m) / .55); x = 44
        if ic is not None:
            A.pegar(L, _icono(ic, 116), x + 58, y + 58, escala=A.rebote((t - m) / .28), centro=True); x += 142
        f = fm(s, 54, W - x - 40); w = d.textlength(s, font=f)
        r_ = _lz(W, 80); ImageDraw.Draw(r_).text((x, 2), s, font=f, fill=(48, 26, 12, 255))
        L.alpha_composite(r_.crop((0, 0, int(x + w * k + 4), 80)), (0, y))
        if k >= 1 and lug:
            _tx(d, x + 2, y + 88, lug, _aj(30, lug, W - x - 40), (24, 74, 46), "lm", 0)
        tc = _m(tacha, i, 1e9)
        if t >= tc:
            u = A.suave((t - tc) / .3); d.line((x - 6, y + 40, x - 6 + (w + 16) * u, y + 30), fill=(178, 30, 24, 255), width=8)
    d.text((W - 60, H - 40), firma, font=fm(firma, 46, 360), fill=(96, 28, 14, 255), anchor="rs")
    _sale(img, L, (xy[0], xy[1] - 90 * (1 - A.rebote(t / .4))), a, giro=-2.4 + 5 * math.exp(-2.4 * t) * math.sin(t * 7))
    dq = _lz(60, 60); ImageDraw.Draw(dq).ellipse((8, 8, 52, 52), fill=(168, 28, 22, 255), outline=(80, 10, 8, 255), width=4); ImageDraw.Draw(dq).ellipse((18, 16, 30, 28), fill=(255, 170, 150, 255))
    A.pegar(img, dq, xy[0], xy[1] - H // 2 + 26, alfa=a, centro=True)


def _mano(s, tam, ancho):
    f = A.fuente("morpheus", tam)
    while f.getlength(s) > ancho and tam > 26:
        tam -= 2; f = A.fuente("morpheus", tam)
    return f


# ------------------------------------------------------------------ 8. correr más, pero solo ahí
def paso(img, t, zona="", mas="+3 %", icono=None, entra=1.0, sale=None, dur=8.0, xy=(960, 850), fuera="FUERA, NADA"):
    """el camino pasa por una zona iluminada: dentro las huellas se alargan; fuera vuelven a lo normal."""
    a = A.env(t, dur, .3, .3)
    if a <= 0:
        return
    W, H = 1320, 270
    L = A.placa(W, H, fondo=(30, 24, 18), op=246, radio=20, grosor=5, adorno=True); d = ImageDraw.Draw(L)
    z0, z1, y = 380, 980, 164; sale = sale if sale is not None else dur * .72
    en = A.suave((t - entra) / .4)
    d.rounded_rectangle((z0, 22, z1, H - 22), 16, fill=(int(34 + 14 * en), int(40 + 62 * en), int(28 + 22 * en), 255), outline=((150, 230, 120) if en > .5 else (104, 96, 70)) + (255,), width=5)
    _tx(d, (z0 + z1) / 2, 56, zona, _aj(36, zona, z1 - z0 - 40), (255, 250, 226), borde=3)
    fx = A.fuente("cinzel", 28, "Black")
    _tx(d, 205, 56, fuera, _aj(28, fuera, 300), (190, 180, 160), borde=2); _tx(d, 1150, 56, fuera, _aj(28, fuera, 300), (190, 180, 160), borde=2)
    # posición del que camina: normal → rápida dentro → normal
    p = 60 + (z0 - 60) * A.clamp(t / entra) if t < entra else z0 + (z1 - z0) * A.clamp((t - entra) / max(.1, sale - entra)) if t < sale else z1 + (W - 80 - z1) * A.clamp((t - sale) / max(.1, dur - sale))
    x, i = 60.0, 0
    while x < p - 40:
        den = z0 < x < z1; c = (170, 246, 140) if den else (214, 196, 160); yy = y + (15 if i % 2 else -15); q = 1.25 if den else 1.0
        d.ellipse((x - 15 * q, yy - 8, x + 9 * q, yy + 8), fill=c + (255,)); d.ellipse((x + 11 * q, yy - 6, x + 21 * q, yy + 6), fill=c + (255,))
        x += 62 if den else 44; i += 1
    if icono is not None:
        A.pegar(L, _icono(icono, 104), p, y - 2 - 7 * abs(math.sin(t * 9)), centro=True)
    if en > 0:
        q = _lz(300, 90); _tx(ImageDraw.Draw(q), 150, 45, mas, A.fuente("cinzel", 60, "Black"), VERDE_C, borde=5)
        A.pegar(L, q, (z0 + z1) / 2, H - 62, escala=A.rebote((t - entra) / .3), centro=True)
    _sale(img, L, (xy[0], xy[1] + 120 * (1 - A.rebote(t / .35))), a)


if __name__ == "__main__":
    import os
    import mg_wow as M
    ic = lambda n: M.icono(n, 128)
    P = "inv_misc_"
    pr = [("trampilla", dict(n=10, nombre="Silbato de lobo", nivel=19, icono=ic(P + "bone_01")), (.3, .7, 3)),
          ("brujula", dict(sitio="Lord Condar · Loch Modan", coords="77.7, 74.9 · 74.7, 66.9"), (.5, 3)),
          ("nota", dict(opciones=("Trampa mortal adelante", "Secreto cerca", "Buen sitio para acampar", "(mentira)"), simbolo=ic(P + "rune_01")), (3.0,)),
          ("mitad", {}, (2.2, 6)), ("enfria", dict(icono=ic(P + "bone_01"), usos=5), (1.2, 5)),
          ("envio", dict(icono=ic(P + "gear_01"), corto="EN LA NIEVE, LA MITAD DE GOLPES"), (2.6, 5)),
          ("compras", dict(titulo="COMPRAS PARA LA CENA", renglones=((ic(P + "food_16"), "anca de grifo salvaje", "LADERAS DE TRABALOMAS"), (ic(P + "dust_02"), "mezcla de especias", "UN BARCO HUNDIDO")), tacha=(5, 6)), (2.6, 6)),
          ("paso", dict(zona="MARJAL REVOLCAFANGO", icono=ic("inv_jewelry_ring_03")), (2.4, 7.2))]
    cel = []
    for nom, kw, ts in pr:
        for tt in ts:
            im = Image.new("RGBA", (1920, 1080), (96, 120, 84, 255)); globals()[nom](im, tt, **{"dur": 12.0 if nom != "paso" else 9.0, **kw}); cel.append(im.convert("RGB").resize((640, 360), Image.LANCZOS))
    hoja = Image.new("RGB", (640 * 4, 360 * -(-len(cel) // 4)))
    for i, c in enumerate(cel):
        hoja.paste(c, (640 * (i % 4), 360 * (i // 4)))
    sal = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "videos", "_kit_ocultos.jpg"); hoja.save(sal, quality=88); print(sal, len(cel))
