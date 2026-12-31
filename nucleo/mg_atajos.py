# -*- coding: utf-8 -*-
"""Kit ATAJOS (31-dic-2026, `wow_atajos`, §R48: animaciones NUEVAS de Crónicas de Warcraft para hablar de viajes y rutas).
Firma de mg_atlas / mg_ocultos: pieza(img, t, ..., marcas=(), dur=) sobre un lienzo RGBA 1920x1080; t y marcas RELATIVOS a la pieza.
  poste(n, nombre, para, icono)        título del puesto: poste de cruce de caminos, las tablas caen y se mecen; la del atajo apunta
  tachado(de, a, largo, corto)         el camino largo se dibuja dando vueltas, se tacha, y el atajo sale recto con su luz
  giro(puertos, saltos)                barco que da la vuelta SIEMPRE en el mismo sentido; el intento al revés rebota
  cruce(centro, zonas)                 una zona en medio y sus cuatro vecinas: cada puente de tablas se tiende en su marca
  salas(titulo, n, puerta, llave)      mazmorra vista desde arriba: la primera mitad se apaga y la puerta se abre a la mitad
  cadena(pasos)                        pasos enganchados por una cuerda con nudos: cada tarjeta se cuelga en su marca
  cargas(icono, n, horas)              cristales de carga que se gastan de uno en uno y reloj de espera
  muelles(izq, isla, der)              dos continentes con su mapa real, la isla en medio y quien cruza de un muelle al otro
  tarifa(antes, ahora, extra)          boleto de vuelo partido a la mitad y grifo que rebasa al de antes
Cero cifras inventadas: solo las que dice el guion. Prueba: python nucleo/mg_atajos.py → videos/_kit_atajos.jpg (hoja)."""
import functools
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import mg_atlas as A
from mg_farmeo import CREMA, FACCION, ORO, ORO_C, TINTA, _aj, _m, _tx, madera

VERDE, VERDE_C, ROJO, ROJO_C, LUZ, NOCHE = (46, 138, 58), (150, 240, 130), (196, 44, 32), (255, 120, 96), (255, 214, 110), (20, 24, 32)


def _lz(w, h): return Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))


def _pega(img, capa, xy, a, giro=0.0, esc=1.0):
    s, _ = A.sombra(capa, 10, .6)
    if abs(giro) > .05:
        s = s.rotate(giro, expand=True, resample=Image.BICUBIC)
    A.pegar(img, s, xy[0], xy[1], alfa=a, escala=esc, centro=True)


@functools.lru_cache(maxsize=60)
def _tabla(w, h, sem=3, flecha=0):
    """tabla de madera con canto; flecha 1 = punta a la derecha, -1 = a la izquierda, 0 = recta."""
    m = madera(int(w), int(h), sem).convert("RGBA")
    k = Image.new("L", (int(w), int(h)), 0); d = ImageDraw.Draw(k); p = int(h * .42)
    pts = [(3, 5), (w - p, 3), (w - 3, h / 2), (w - p, h - 4), (3, h - 6), (12, h / 2)] if flecha > 0 else \
        [(w - 3, 5), (p, 3), (3, h / 2), (p, h - 4), (w - 3, h - 6), (w - 12, h / 2)] if flecha < 0 else [(3, 6), (w - 4, 3), (w - 6, h - 5), (5, h - 3)]
    d.polygon(pts, fill=255); m.putalpha(k)
    b = ImageDraw.Draw(m); b.line(pts + [pts[0]], fill=(30, 17, 8, 255), width=9, joint="curve")
    b.line([(x * .985 + w * .0075, y * .93 + h * .035) for x, y in pts + [pts[0]]], fill=(202, 152, 88, 255), width=3)
    return m


def _disco(ic, lado, borde=ORO):
    """ícono redondo con aro dorado"""
    q = _lz(lado, lado); i = ic.convert("RGBA").resize((lado - 12, lado - 12), Image.LANCZOS)
    f = Image.new("RGBA", i.size, (52, 78, 112, 255)); f.alpha_composite(i)
    k = Image.new("L", i.size, 0); ImageDraw.Draw(k).ellipse((0, 0, i.width - 1, i.height - 1), fill=255); f.putalpha(k)
    q.alpha_composite(f, (6, 6)); ImageDraw.Draw(q).ellipse((3, 3, lado - 4, lado - 4), outline=tuple(borde) + (255,), width=7)
    return q


def _panel(w, h, op=244):
    return A.placa(int(w), int(h), borde=ORO, fondo=NOCHE, op=op, radio=18, grosor=5, adorno=True)


def _camino(P, n=140):
    """puntos repartidos parejo sobre una curva suave que pasa por P (Catmull-Rom)."""
    P = [P[0]] + list(P) + [P[-1]]; L = []
    for i in range(1, len(P) - 2):
        a, b, c, e = (np.array(P[i + j], float) for j in (-1, 0, 1, 2))
        for u in np.linspace(0, 1, 40, endpoint=False):
            L.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - e) * u * u + (3 * b - a - 3 * c + e) * u ** 3))
    L.append(np.array(P[-1], float)); L = np.array(L)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]; q = np.linspace(0, s[-1], n)
    return np.c_[np.interp(q, s, L[:, 0]), np.interp(q, s, L[:, 1])]


def _aspa(d, x, y, r, k, col=ROJO):
    """X que se traza en dos golpes (k 0-1)."""
    for (x0, y0, x1, y1), u in (((x - r, y - r, x + r, y + r), A.clamp(k * 2)), ((x + r, y - r, x - r, y + r), A.clamp(k * 2 - 1))):
        if u > 0:
            for c, g in (((20, 6, 4), r * .52), (col, r * .3)):
                d.line((x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u), fill=c + (255,), width=max(3, int(g)))


# ------------------------------------------------------------------ 1. título de cada puesto
def poste(img, t, n=1, nombre="", para="ambas", icono=None, sub="", dur=5.4, xy=(500, 800)):
    a = A.env(t, dur, .15, .3)
    if a <= 0:
        return
    W, H = 960, 430; L = _lz(W, H); d = ImageDraw.Draw(L); cx = 128
    sube = A.rebote(t / .32)
    y0 = H - 430 * sube
    pal = madera(54, 430, 9).convert("RGBA"); ImageDraw.Draw(pal).rectangle((0, 0, 53, 429), outline=(28, 16, 8, 255), width=7)
    A.pegar(L, pal, cx - 27, y0 + 20)
    txt, col = FACCION[para]
    for i, (s, tam, w, h, y, fl, t0, c) in enumerate(((nombre, 58, 800, 138, 122, 1, .30, CREMA), (sub or txt, 36, 610, 92, 262, 1, .52, ORO_C))):
        k = A.clamp((t - t0) / .26)
        if k <= 0:
            continue
        b = _tabla(w, h, 11 + i * 4 + n, fl).copy(); q = ImageDraw.Draw(b)
        if i == 1 and not sub:
            q.rounded_rectangle((52, 16, w - 66, h - 17), 12, fill=col + (255,), outline=(250, 240, 214, 255), width=3)
        _tx(q, (w - h * .3) / 2 + (40 if i == 0 else 0), h / 2, s, _aj(tam, s, w - (200 if i == 0 else 150), minimo=28), c, borde=5 if i == 0 else 3)
        g = 13 * math.exp(-3.2 * (t - t0)) * math.cos((t - t0) * 11) * (1 if i == 0 else -1)          # se mece y se queda quieta
        r = _lz(w * 2, h * 3); r.alpha_composite(b, (w - 40, h)); r = r.rotate(g, center=(w, h * 1.5), resample=Image.BICUBIC)
        A.pegar(L, r, cx - w + 6, y - h * 1.5 - 260 * (1 - k) ** 2, alfa=k)
        d.ellipse((cx - 11, y - 11, cx + 11, y + 11), fill=(60, 60, 66, 255), outline=(12, 12, 14, 255), width=3)
    k = A.rebote((t - .1) / .3)
    if k > 0:
        q = _lz(170, 170); e = ImageDraw.Draw(q)
        e.ellipse((5, 5, 164, 164), fill=(122, 24, 16, 255), outline=ORO + (255,), width=9); e.ellipse((17, 17, 152, 152), outline=(255, 226, 150, 255), width=2)
        _tx(e, 85, 83, str(n), A.fuente("cinzel", 92 if n < 10 else 78, "Black"), ORO_C, borde=5)
        A.pegar(L, q, cx, 122, escala=max(.05, k), centro=True)
    if icono is not None and t > .62:
        A.pegar(L, _disco(icono, 168), W - 122, 306, escala=max(.05, A.rebote((t - .62) / .3)), centro=True)
    _pega(img, L, xy, a)


# ------------------------------------------------------------------ 2. el largo se tacha, el corto brilla
def tachado(img, t, de="", a_="", largo=(), corto="", titulo="", marcas=(), dur=8.0, xy=(960, 560)):
    """marca 0 = se dibuja el camino largo; marca 1 = se tacha; marca 2 = sale el atajo."""
    a = A.env(t, dur, .28, .3)
    if a <= 0:
        return
    m0, m1, m2 = _m(marcas, 0, .4), _m(marcas, 1, dur * .45), _m(marcas, 2, dur * .55)
    W, H = 1500, 640; L = _panel(W, H).copy(); d = ImageDraw.Draw(L)
    if titulo:
        _tx(d, W / 2, 56, titulo, _aj(46, titulo, W - 160), ORO_C, borde=4)
    A0, B0 = (150, 400), (W - 150, 400)
    P = _camino([A0, (330, 235), (520, 330), (640, 190), (830, 300), (980, 170), (1160, 330), B0], 90)
    k = A.suave((t - m0) / 1.5); q = A.clamp((t - m1) / .5); n = int(len(P) * k)
    for i in range(0, n, 2):                                  # huellas del camino largo
        x, y = P[i]; c = tuple(int(v * (1 - q) + 96 * q) for v in (232, 206, 150))
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=c + (255,), outline=(20, 14, 8, 255), width=2)
    for i, s in enumerate(largo):
        j = int(((.24, .77)[i] if len(largo) == 2 else .22) * (len(P) - 1))
        if n > j:
            x, y = P[j]; f = _aj(32, s, 330, minimo=26); w = A.texto_ancho(f, s) / 2 + 18; y -= 46
            d.rounded_rectangle((x - w, y - 24, x + w, y + 24), 9, fill=(58, 44, 30, 255) if q < .5 else (52, 54, 60, 255), outline=(196, 160, 100, 255), width=2)
            _tx(d, x, y, s, f, CREMA if q < .5 else (190, 192, 198), borde=2)
    if q > 0:
        _aspa(d, W / 2 - 10, 262, 88, q)
    r = A.suave((t - m2) / .55)
    if r > 0:
        x1 = A0[0] + (B0[0] - A0[0]) * r
        for g, c in ((34, (60, 40, 8)), (24, (236, 178, 60)), (9, (255, 246, 206))):
            d.line((A0[0], A0[1], x1, A0[1]), fill=c + (255,), width=g)
        u = ((t - m2) * .8) % 1; x = A0[0] + (B0[0] - A0[0]) * u                       # luz que lo recorre
        if r >= 1:
            G = _lz(W, H); ImageDraw.Draw(G).ellipse((x - 46, A0[1] - 46, x + 46, A0[1] + 46), fill=(255, 244, 190, 230)); L.alpha_composite(G.filter(ImageFilter.GaussianBlur(16)))
            d = ImageDraw.Draw(L)
        if corto:
            f = _aj(44, corto, 900); w = A.texto_ancho(f, corto) / 2 + 30; e = A.rebote((t - m2 - .3) / .3)
            if e > 0:
                b = _lz(w * 2 + 8, 88); c = ImageDraw.Draw(b); c.rounded_rectangle((3, 3, w * 2, 82), 14, fill=VERDE + (255,), outline=(226, 255, 206, 255), width=4)
                _tx(c, w, 42, corto, f, (255, 255, 255), borde=3); A.pegar(L, b, W / 2, 540, escala=max(.05, e), centro=True)
    for (x, y), s in ((A0, de), (B0, a_)):
        d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=(178, 34, 24, 255), outline=(255, 232, 180, 255), width=6)
        _tx(d, min(max(x, 150), W - 150), y + 62, s, _aj(34, s, 270, minimo=24), CREMA, borde=4)
    _pega(img, L, (xy[0], xy[1] + 40 * (1 - A.suave(t / .3))), a)


# ------------------------------------------------------------------ 3. el barco de un solo sentido
def _barquito(d, x, y, s, vela=(236, 226, 200), espejo=1):
    p = lambda u, v: (x + u * s * espejo, y + v * s)
    d.polygon([p(-34, 4), p(34, 4), p(24, 24), p(-24, 24)], fill=(110, 66, 30, 255), outline=(26, 14, 6, 255), width=max(2, int(3 * s)))
    d.line([p(0, 4), p(0, -42)], fill=(60, 36, 16, 255), width=max(3, int(5 * s)))
    d.polygon([p(4, -40), p(32, -4), p(4, -4)], fill=vela + (255,), outline=(40, 26, 14, 255), width=2)
    d.polygon([p(-4, -34), p(-24, -4), p(-4, -4)], fill=vela + (255,), outline=(40, 26, 14, 255), width=2)


def giro(img, t, puertos=("A", "B", "C"), subs=("", "", ""), marcas=(), reves=None, dur=10.0, xy=(960, 560), titulo="SIEMPRE EN ESTE ORDEN"):
    """marcas 0-3 = el barco llega a cada puerto (la 3 = de vuelta al primero); `reves` = segundo en que alguien intenta ir al revés."""
    a = A.env(t, dur, .28, .3)
    if a <= 0:
        return
    W, H = 1360, 760; L = _panel(W, H).copy(); d = ImageDraw.Draw(L)
    _tx(d, W / 2, 56, titulo, _aj(46, titulo, W - 160), ORO_C, borde=4)
    C = [(300, 300), (1060, 300), (680, 610)]                 # tres puertos, sentido del reloj
    M = [_m(marcas, i, .6 + i * 1.6) for i in range(4)]
    for i in range(3):
        (x0, y0), (x1, y1) = C[i], C[(i + 1) % 3]; k = A.suave((t - M[i]) / max(.4, M[i + 1] - M[i]))
        P = _camino([(x0, y0), ((x0 + x1) / 2 + (0, 60, -60)[i], (y0 + y1) / 2 + (-70, 34, 34)[i]), (x1, y1)], 40)
        for j in range(4, 37, 2):
            on = j / 40 <= k; c = LUZ if on else (92, 104, 122); x, y = P[j]; r = 9 if on else 6
            d.ellipse((x - r, y - r, x + r, y + r), fill=c + (255,), outline=(12, 12, 18, 255), width=2)
        if k > .55:                                          # punta de flecha a media ruta
            x, y = P[21]; ux, uy = P[24] - P[18]; g = math.hypot(ux, uy); ux, uy = ux / g, uy / g
            d.polygon([(x + ux * 34, y + uy * 34), (x - ux * 16 - uy * 26, y - uy * 16 + ux * 26), (x - ux * 16 + uy * 26, y - uy * 16 - ux * 26)], fill=(255, 176, 40, 255), outline=(40, 20, 4, 255), width=4)
    for i, (x, y) in enumerate(C):
        on = t >= M[i]; d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=((32, 96, 160) if on else (52, 60, 74)) + (255,), outline=ORO + (255,), width=6)
        _tx(d, x, y, str(i + 1), A.fuente("cinzel", 38, "Black"), CREMA, borde=3)
        yy = y - 78 if i < 2 else y + 70
        _tx(d, x, yy, puertos[i], _aj(42, puertos[i], 420), CREMA if on else (190, 196, 206), borde=5)
        if subs[i]:
            _tx(d, x, yy - 40 if i < 2 else yy + 40, subs[i], _aj(28, subs[i], 420, minimo=24), (190, 214, 240), borde=3)
    seg = max((i for i in range(3) if t >= M[i]), default=0); k = A.suave((t - M[seg]) / max(.4, M[seg + 1] - M[seg])) if t >= M[0] else 0
    (x0, y0), (x1, y1) = C[seg], C[(seg + 1) % 3]
    P = _camino([(x0, y0), ((x0 + x1) / 2 + (0, 60, -60)[seg], (y0 + y1) / 2 + (-70, 34, 34)[seg]), (x1, y1)], 40)
    x, y = P[min(39, int(k * 39))]; y += 4 * math.sin(t * 4)
    G = _lz(W, H); ImageDraw.Draw(G).ellipse((x - 60, y - 50, x + 60, y + 50), fill=(120, 190, 255, 150)); L.alpha_composite(G.filter(ImageFilter.GaussianBlur(20))); d = ImageDraw.Draw(L)
    _barquito(d, x, y - 10, 1.5, espejo=1 if x1 >= x0 else -1)
    if reves is not None and t > reves:
        u = t - reves; z = 1 - math.exp(-5 * u); f = "AL REVÉS, NO"                  # sello al centro: no hay regreso directo
        b = _lz(430, 110); c = ImageDraw.Draw(b); c.rounded_rectangle((4, 4, 425, 105), 14, fill=(120, 18, 12, 255), outline=(255, 214, 190, 255), width=5)
        _tx(c, 215, 53, f, _aj(48, f, 380), (255, 255, 255), borde=3); A.pegar(L, b.rotate(-4, expand=True, resample=Image.BICUBIC), 680, 420, alfa=min(1, u * 6), escala=1.7 - .7 * z, centro=True)
    _pega(img, L, xy, a)


# ------------------------------------------------------------------ 4. cruce de cuatro zonas
@functools.lru_cache(maxsize=16)
def _mapa_red(ruta, w, h):
    im = Image.open(ruta).convert("RGB"); r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS); x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h)).convert("RGBA")


def _estampa(ruta, w, h, nombre, on=1.0, borde=ORO):
    """recorte del mapa real con marco y su nombre en una cinta opaca"""
    q = _lz(w, h + 26); m = _mapa_red(ruta, w, h).copy() if ruta else _lz(w, h)
    if not ruta:
        ImageDraw.Draw(m).rectangle((0, 0, w, h), fill=(30, 74, 84, 255))
    if on < 1:
        g = m.convert("L").convert("RGBA").point(lambda v: int(v * .55)); g.putalpha(255); m = Image.blend(g, m, on)
    k = Image.new("L", (w, h), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, w - 1, h - 1), 16, fill=255); m.putalpha(k); q.alpha_composite(m)
    d = ImageDraw.Draw(q); d.rounded_rectangle((2, 2, w - 3, h - 3), 16, outline=(26, 16, 8, 255), width=10); d.rounded_rectangle((5, 5, w - 6, h - 6), 14, outline=tuple(borde if on > .5 else (120, 124, 132)) + (255,), width=4)
    f = _aj(36, nombre, w - 60, minimo=24); z = A.texto_ancho(f, nombre) / 2 + 22
    d.rounded_rectangle((w / 2 - z, h - 32, w / 2 + z, h + 22), 10, fill=(24, 18, 14, 255), outline=ORO + (255,), width=3); _tx(d, w / 2, h - 5, nombre, f, CREMA, borde=3)
    return q


def cruce(img, t, centro=("", None), zonas=(), marcas=(), dur=9.0, xy=(960, 540), llega=None):
    """zonas = 4 × (nombre, mapa); marcas 0-3 = se tiende el puente a cada una; llega = (texto, segundo) barco que entra por abajo."""
    a = A.env(t, dur, .28, .3)
    if a <= 0:
        return
    L = _lz(1720, 960); d = ImageDraw.Draw(L); cx, cy = 860, 450
    Q = [(310, 210), (1410, 210), (310, 700), (1410, 700)]
    for i, (s, r) in enumerate(zonas):
        m = _m(marcas, i, .5 + i * .8); k = A.suave((t - m) / .5); x, y = Q[i]
        if k > 0:
            N = 13; x0, y0, x1, y1 = cx, cy, x, y; g = math.degrees(math.atan2(y1 - y0, x1 - x0))
            for j in range(int(N * k) + 1):                    # tablas del puente, una por una
                u = (j + .5) / N; px, py = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
                b = _tabla(30, 84, 3 + j % 4).rotate(-g, expand=True, resample=Image.BICUBIC); A.pegar(L, b, px, py, centro=True)
    for i, (s, r) in enumerate(zonas):
        m = _m(marcas, i, .5 + i * .8); on = A.suave((t - m - .3) / .35)
        A.pegar(L, _estampa(r, 440, 270, s, on), Q[i][0], Q[i][1], alfa=A.suave((t - .1 - i * .06) / .25), escala=.92 + .08 * A.rebote((t - m - .3) / .3), centro=True)
    G = _lz(1720, 960); p = 150 + 12 * math.sin(t * 4); ImageDraw.Draw(G).ellipse((cx - p - 130, cy - p, cx + p + 130, cy + p), fill=(120, 226, 200, 170)); G = G.filter(ImageFilter.GaussianBlur(40)); G.alpha_composite(L); L = G
    A.pegar(L, _estampa(centro[1], 470, 280, centro[0], 1, LUZ), cx, cy, escala=max(.05, A.rebote(t / .35)), centro=True)
    if llega and t > llega[1]:
        k = A.suave((t - llega[1]) / 1.2); d = ImageDraw.Draw(L); y = 950 - 250 * k
        for j in range(8):
            d.arc((cx - 60, 640 + j * 40, cx + 60, 670 + j * 40), 10, 170, fill=(120, 200, 255, 220), width=5)
        _barquito(d, cx, y, 2.0)
        f = _aj(40, llega[0], 500); w = A.texto_ancho(f, llega[0]) / 2 + 26; d.rounded_rectangle((cx - w, 868, cx + w, 928), 12, fill=(24, 60, 96, 255), outline=(170, 220, 255, 255), width=4); _tx(d, cx, 898, llega[0], f, (255, 255, 255), borde=3)
    _pega(img, L, xy, a)


# ------------------------------------------------------------------ 5. la mazmorra desde arriba
def salas(img, t, titulo="", n=8, puerta=4, llave=None, jefe="", entrada="ENTRADA", atras="PUERTA DE ATRÁS", marcas=(), dur=8.0, xy=(960, 560), modo="puerta"):
    """marca 0 = entra la llave (o el portal) y se abre la sala `puerta`; marca 1 = se apagan las salas de antes; marca 2 = la luz llega al jefe."""
    a = A.env(t, dur, .28, .3)
    if a <= 0:
        return
    m0, m1, m2 = _m(marcas, 0, .8), _m(marcas, 1, dur * .4), _m(marcas, 2, dur * .7)
    W, H = 1640, 620; L = _panel(W, H).copy(); d = ImageDraw.Draw(L)
    _tx(d, W / 2, 56, titulo, _aj(46, titulo, W - 200), ORO_C, borde=4)
    w = (W - 150) / n; S = []
    for i in range(n):
        x = 75 + w * i; y = 306 + (-58 if i % 2 else 52); S.append((x + w / 2, y))
    ab, off, luz = A.suave((t - m0) / .5), A.suave((t - m1) / .6), A.clamp((t - m2) / 1.0)
    col = lambda i: (np.array((74, 66, 60)) * (1 - .62 * (off if i < puerta else 0)) + np.array((96, 56, 0)) * (A.clamp((luz * (n - puerta) - (i - puerta))) if i >= puerta else 0)).astype(int)
    for i in range(n - 1):
        (x0, y0), (x1, y1) = S[i], S[i + 1]; c = tuple(int(v * .8) for v in col(i))
        for g, k in ((58, (14, 12, 12)), (42, c)):
            d.line((x0, y0, x1, y1), fill=tuple(k) + (255,), width=g)
    for i, (x, y) in enumerate(S):
        r = w * .36 if i < n - 1 else w * .45; c = tuple(int(v) for v in np.clip(col(i), 0, 255))
        d.rounded_rectangle((x - r, y - 66, x + r, y + 66), 16, fill=c + (255,), outline=(14, 12, 12, 255), width=9)
        d.rounded_rectangle((x - r + 9, y - 57, x + r - 9, y + 57), 10, outline=tuple(min(255, int(v * 1.6) + 20) for v in c) + (255,), width=3)
        if i < puerta and off > .3:
            _aspa(d, x, y, 28, (t - m1 - .12 * i) / .35)
    x, y = S[-1]; _tx(d, x, y, "JEFE", A.fuente("cinzel", 34, "Black"), ORO_C, borde=4)
    if jefe:
        _tx(d, min(x, W - 210), y + (-98 if y < 340 else 102), jefe, _aj(34, jefe, 340, minimo=26), CREMA, borde=4)
    _tx(d, S[0][0] + 40, S[0][1] + 100, entrada, _aj(32, entrada, 260), (206, 208, 214) if off > .5 else CREMA, borde=4)
    x, y = S[puerta]; sy = 1 if puerta % 2 == 0 else -1                      # por dónde entra el atajo
    ye = y + 66 * sy; yb = ye + 94 * sy
    if modo == "puerta":
        d.line((x, yb, x, ye), fill=(236, 178, 60, 255), width=int(4 + 30 * ab))
        for s in (-1, 1):                                                   # dos hojas que se abren
            z = 44 * (1 - ab) + 8; d.rectangle(sorted_box(x + s * 44, ye - 14, x + s * (44 - z), ye + 14), fill=(120, 74, 34, 255), outline=(255, 214, 130, 255), width=3)
    else:
        for j in range(5):                                                  # portal que gira
            r = (62 - j * 11) * ab; d.arc((x - r, y - r * .9, x + r, y + r * .9), t * 260 + j * 60, t * 260 + j * 60 + 250, fill=((120, 255, 170), (190, 255, 220))[j % 2] + (255,), width=8)
    if llave is not None:
        k = A.clamp((t - m0 + .55) / .5); A.pegar(L, _disco(llave, 118), x, yb + 40 * sy * (1 - k) + 14 * sy, alfa=A.suave((t - .2) / .3), escala=1 + .12 * math.sin(min(1, ab) * math.pi), centro=True)
        d = ImageDraw.Draw(L); xl = x + 78
        _tx(d, xl, yb + 14 * sy, atras, _aj(38, atras, 460), LUZ, "lm", 4)
    _pega(img, L, (xy[0], xy[1] + 40 * (1 - A.suave(t / .3))), a)


def sorted_box(x0, y0, x1, y1): return (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))


# ------------------------------------------------------------------ 6. pasos colgados de una cuerda
def cadena(img, t, titulo="", pasos=(), marcas=(), dur=9.0, xy=(960, 540), alto=520):
    """pasos = [(ícono | None, texto, sub)]; cada tarjeta se cuelga de la cuerda en su marca y la cuerda cede con su peso."""
    a = A.env(t, dur, .28, .3)
    if a <= 0:
        return
    n = len(pasos); W, H = 1780, alto + 90; L = _lz(W, H); w = min(410, (W - 60) / n - 24)
    X = [W / 2 + (i - (n - 1) / 2) * (w + 24) for i in range(n)]; K = [A.clamp((t - _m(marcas, i, .4 + i)) / .35) for i in range(n)]
    d = ImageDraw.Draw(L)
    if titulo:
        f = _aj(44, titulo, 900); z = A.texto_ancho(f, titulo) / 2 + 40; d.rounded_rectangle((W / 2 - z, 4, W / 2 + z, 74), 14, fill=(24, 18, 14, 255), outline=ORO + (255,), width=4); _tx(d, W / 2, 39, titulo, f, ORO_C, borde=4)
    cu = [(x, 112 + 14 * math.sin(x / W * math.pi) + sum(16 * k * math.exp(-((x - X[i]) / 90) ** 2) for i, k in enumerate(K))) for x in np.linspace(6, W - 6, 120)]
    d.line(cu, fill=(44, 28, 12, 255), width=16, joint="curve"); d.line(cu, fill=(190, 148, 86, 255), width=9, joint="curve")
    for i, (ic, s, sub) in enumerate(pasos):
        k = K[i]
        if k <= 0:
            continue
        t0 = _m(marcas, i, .4 + i); h = alto - 110; c = A.pergamino(int(w), int(h), 3 + i).convert("RGBA"); e = ImageDraw.Draw(c)
        e.rectangle((3, 3, w - 4, h - 4), outline=(84, 54, 22, 255), width=5); y = 40
        if ic is not None:
            lad = int(min(190, h * .5)); c.alpha_composite(_disco(ic, lad), (int(w / 2 - lad / 2), 34)); y = 34 + lad
        f = _aj(38, max(A.partir(A.fuente("cinzel", 36, "Black"), s, w - 40), key=len), w - 36, minimo=26); R = A.partir(f, s, w - 36)
        y += (h - y - 30 - (34 if sub else 0) - len(R) * (f.size + 6)) / 2 + f.size / 2
        for r in R:
            e.text((w / 2, y), r, font=f, fill=TINTA + (255,), anchor="mm"); y += f.size + 6
        if sub:
            g = _aj(28, sub, w - 30, minimo=22); e.rectangle((8, h - 56, w - 9, h - 9), fill=(122, 24, 16, 255)); _tx(e, w / 2, h - 33, sub, g, (255, 255, 255), borde=2)
        z = 9 * math.exp(-2.6 * (t - t0)) * math.cos((t - t0) * 9); r = _lz(w + 120, h * 2 + 80); r.alpha_composite(c, (60, int(h) + 40)); r = r.rotate(z, center=((w + 120) / 2, h + 24), resample=Image.BICUBIC)
        A.pegar(L, r, X[i] - (w + 120) / 2, 128 - h - 40 + 14 - 60 * (1 - k), alfa=k)
        d = ImageDraw.Draw(L); d.rectangle((X[i] - 13, 116, X[i] + 13, 176), fill=(150, 98, 46, 255), outline=(40, 24, 8, 255), width=4)     # pinza
        if n > 1:
            d.ellipse((X[i] - w / 2 - 8, 146, X[i] - w / 2 + 52, 206), fill=(122, 24, 16, 255), outline=ORO + (255,), width=5); _tx(d, X[i] - w / 2 + 22, 175, str(i + 1), A.fuente("cinzel", 36, "Black"), CREMA, borde=2)
    _pega(img, L, xy, a)


# ------------------------------------------------------------------ 7. tres cargas y a esperar
def cargas(img, t, icono=None, nombre="", n=3, horas=4, marcas=(), dur=8.0, xy=(1380, 520), pie="ENTRE UN USO Y OTRO"):
    """marca 0 = se encienden las cargas; marca 1 = se gasta una y corre la espera de `horas`."""
    a = A.env(t, dur, .28, .3)
    if a <= 0:
        return
    m0, m1 = _m(marcas, 0, .5), _m(marcas, 1, dur * .45); W, H = 880, 700; L = _panel(W, H).copy(); d = ImageDraw.Draw(L)
    if icono is not None:
        A.pegar(L, _disco(icono, 150), 118, 122, escala=max(.05, A.rebote((t - .1) / .3)), centro=True)
    R = A.partir(_aj(42, nombre, 1180), nombre, 600)[:2]; f = _aj(42, max(R, key=len) if R else "", 600)
    for i, s in enumerate(R):
        _tx(d, 226, 122 + (i - (len(R) - 1) / 2) * 52, s, f, CREMA, "lm", 4)
    g = t - m1 - .1
    for i in range(n):
        x, y = W / 2 + (i - (n - 1) / 2) * 190, 326; on = A.rebote((t - m0 - .16 * i) / .3) * (1 - (A.clamp(g / .35) if i == n - 1 else 0))
        P = [(x, y - 84), (x + 46, y - 34), (x + 34, y + 60), (x, y + 84), (x - 34, y + 60), (x - 46, y - 34)]
        if on > .05:
            G = _lz(W, H); r = 84 + 8 * math.sin(t * 5 + i); ImageDraw.Draw(G).ellipse((x - r, y - r, x + r, y + r), fill=(80, 190, 255, int(150 * min(1, on)))); L.alpha_composite(G.filter(ImageFilter.GaussianBlur(24))); d = ImageDraw.Draw(L)
        c = tuple(int(u + (v - u) * min(1, on)) for u, v in zip((58, 62, 72), (64, 168, 240)))
        d.polygon(P, fill=c + (255,)); d.polygon([P[0], P[1], (x, y), P[5]], fill=tuple(min(255, int(v * 1.35)) for v in c) + (255,)); d.polygon([P[5], (x, y), P[3], P[4]], fill=tuple(int(v * .78) for v in c) + (255,))
        d.line(P + [P[0]], fill=(12, 16, 26, 255), width=6, joint="curve")
        if i == n - 1 and 0 < g < .7:
            for j in range(12):
                an = j * math.tau / 12; r = 60 + 190 * g; d.line((x + r * math.cos(an), y + r * math.sin(an), x + (r + 26) * math.cos(an), y + (r + 26) * math.sin(an)), fill=(190, 236, 255, int(255 * (1 - g / .7))), width=6)
    if t < m1:
        s = f"{n} CARGAS"; _tx(d, W / 2, 520, s, A.fuente("cinzel", 70, "Black"), (170, 224, 255), borde=5)
    else:
        k = A.clamp(g / max(1.2, min(3, dur - m1 - .6))); x, y = 200, 556
        d.ellipse((x - 88, y - 88, x + 88, y + 88), fill=(238, 226, 196, 255), outline=ORO + (255,), width=9)
        d.pieslice((x - 74, y - 74, x + 74, y + 74), -90, -90 + 360 * horas / 12 * k, fill=(226, 150, 40, 255))
        for i in range(12):
            q = math.tau * i / 12; d.line((x + 64 * math.sin(q), y - 64 * math.cos(q), x + 76 * math.sin(q), y - 76 * math.cos(q)), fill=TINTA + (255,), width=5)
        for q, l, w in ((math.tau * horas / 12 * k, 42, 11), (math.tau * horas * k, 62, 7)):
            d.line((x, y, x + l * math.sin(q), y - l * math.cos(q)), fill=(40, 24, 10, 255), width=w)
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(122, 24, 16, 255))
        s = f"{max(1, math.ceil(horas * k))} HORAS" if horas * k > 1 else "1 HORA"; _tx(d, 320, 534, s, A.fuente("cinzel", 74, "Black"), LUZ, "lm", 5); _tx(d, 322, 602, pie, _aj(32, pie, W - 370), CREMA, "lm", 3)
    _pega(img, L, xy, a)


# ------------------------------------------------------------------ 8. la isla que es un pasillo
def _barco_volador(d, x, y, s, m=1):
    p = lambda u, v: (x + u * s * m, y + v * s)
    d.ellipse((x - 52 * s, y - 62 * s, x + 52 * s, y - 14 * s), fill=(214, 226, 240, 255), outline=(30, 34, 48, 255), width=max(2, int(4 * s)))
    d.arc((x - 34 * s, y - 62 * s, x + 34 * s, y - 14 * s), 90, 270, fill=(120, 150, 190, 255), width=max(2, int(3 * s)))
    for u in (-28, 28):
        d.line([p(u, -18), p(u * .9, 8)], fill=(40, 30, 20, 255), width=max(2, int(3 * s)))
    d.polygon([p(-40, 6), p(46, 2), p(30, 28), p(-28, 28)], fill=(150, 98, 46, 255), outline=(30, 16, 6, 255), width=max(2, int(4 * s)))


def muelles(img, t, izq=("", "", None), isla=("", None), der=("", "", None), marcas=(), dur=12.0, xy=(960, 540), figura=None, etq=("MUELLE ESTE", "MUELLE OESTE"), regreso=None):
    """izq/der = (lugar, continente, mapa real); isla = (nombre, mapa). marca 0 = sale el barco 1; 1 = baja en la isla;
    2 = cruza el pueblo a pie; 3 = sube al barco 2 y llega. regreso = segundo en que se dibuja la flecha de vuelta."""
    a = A.env(t, dur, .28, .3)
    if a <= 0:
        return
    M = [_m(marcas, i, .6 + 2 * i) for i in range(4)]; W, H = 1840, 860; L = _lz(W, H)
    Xi, Xc, Xd, Y = 250, W / 2, W - 250, 520
    for x, (s, c, r), t0 in ((Xi, izq, .05), (Xd, der, .15)):
        k = A.suave((t - t0) / .3); on = 1.0 if (x == Xi or t > M[3]) else .55
        A.pegar(L, _estampa(r, 470, 340, s, on), x, Y + 40 * (1 - k), alfa=k, centro=True)
        d = ImageDraw.Draw(L); f = _aj(36, c, 460); w = A.texto_ancho(f, c) / 2 + 24
        if k >= 1:
            d.rounded_rectangle((x - w, Y + 214, x + w, Y + 272), 12, fill=((24, 60, 96) if x == Xi else (120, 44, 20)) + (255,), outline=(255, 236, 200, 255), width=3); _tx(d, x, Y + 243, c, f, (255, 255, 255), borde=3)
    k = A.rebote((t - .2) / .35); fl = 8 * math.sin(t * 1.6); yi = 250 + fl
    if k > 0:
        G = _lz(W, H); g = ImageDraw.Draw(G)
        for j, (u, r) in enumerate(((-190, 80), (-70, 110), (70, 104), (190, 78))):
            g.ellipse((Xc + u - r * 1.5, yi + 170 - r * .4, Xc + u + r * 1.5, yi + 170 + r * .55), fill=(236, 242, 250, 235))
        L.alpha_composite(G.filter(ImageFilter.GaussianBlur(9)))
        A.pegar(L, _estampa(isla[1], 560, 340, isla[0], 1, LUZ), Xc, yi, escala=max(.05, k), centro=True)
    d = ImageDraw.Draw(L); xE, xO = Xc + 196, Xc - 196                      # el muelle este queda a la derecha del mapa, el oeste a la izquierda
    lado = (xO, xE) if etq[0].endswith("OESTE") else (xE, xO)
    yp = yi + 60
    A1 = _camino([(Xi + 60, Y - 190), (Xi + 260, 150), (lado[0], yp)], 60); A2 = _camino([(lado[1], yp), (Xd - 260, 150), (Xd - 60, Y - 190)], 60)
    if lado[0] > lado[1]:                                                  # los vuelos se cruzan: el 1 pasa por arriba y el 2 por abajo
        A1 = _camino([(Xi + 40, Y - 190), (Xi + 210, 110), (Xc, 30), (lado[0], yp)], 60); A2 = _camino([(lado[1], yp), (Xc - 60, Y + 90), (Xc + 330, Y + 60), (Xd - 246, Y - 20)], 60)
    for P, u, c in ((A1, A.clamp((t - M[0]) / max(.6, M[1] - M[0])), (120, 200, 255)), (A2, A.clamp((t - M[3]) / 1.7), (255, 170, 80))):
        for j in range(0, int(60 * u), 2):
            x, y = P[j]; d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=c + (255,), outline=(12, 14, 20, 255), width=2)
        if 0 < u < 1:
            x, y = P[min(59, int(u * 59))]; _barco_volador(d, x, y, 1.25, 1 if P[-1][0] > P[0][0] else -1)
    w2 = A.clamp((t - M[2]) / max(.8, M[3] - M[2] - .2))
    if t > M[1]:
        for x, s in zip(lado, etq):
            f = _aj(28, s, 250, minimo=24); w = A.texto_ancho(f, s) / 2 + 14; d.rounded_rectangle((x - w, yp + 26, x + w, yp + 70), 9, fill=(24, 18, 14, 255), outline=LUZ + (255,), width=2); _tx(d, x, yp + 48, s, f, LUZ, borde=2)
            d.ellipse((x - 15, yp - 15, x + 15, yp + 15), fill=(178, 34, 24, 255), outline=(255, 232, 180, 255), width=5)
    if w2 > 0:
        for j in range(int(14 * w2)):                                      # huellas de un muelle al otro
            u = (j + 1) / 15; x = lado[0] + (lado[1] - lado[0]) * u; y = yp + (7 if j % 2 else -7)
            d.ellipse((x - 10, y - 5, x + 10, y + 5), fill=(255, 246, 206, 255), outline=(30, 18, 6, 255), width=2)
    if figura is not None and M[1] < t < M[3] + .25:
        x = lado[0] + (lado[1] - lado[0]) * A.suave(w2); y = yp - 62 - abs(math.sin(w2 * 26)) * 10 * (0 < w2 < 1); A.pegar(L, _disco(figura, 104, LUZ), x, y, centro=True)
    if regreso is not None and t > regreso:
        k = A.suave((t - regreso) / .6); s = "TAMBIÉN DE REGRESO"; f = _aj(44, s, 560); w = A.texto_ancho(f, s) / 2 + 34; y = 796
        d = ImageDraw.Draw(L); d.rounded_rectangle((Xc - w * k, y - 40, Xc + w * k, y + 40), 16, fill=VERDE + (255,), outline=(226, 255, 206, 255), width=4)
        if k > .95:
            _tx(d, Xc, y, s, f, (255, 255, 255), borde=3)
    _pega(img, L, xy, a)


# ------------------------------------------------------------------ 9. mitad de precio y más rápido
def _grifo(d, x, y, s, t, col):
    al = 26 * math.sin(t * 12) * s                                         # aleteo
    d.polygon([(x - 6 * s, y - 4 * s), (x - 44 * s, y - 34 * s - al), (x + 26 * s, y - 6 * s)], fill=tuple(int(v * .8) for v in col) + (255,), outline=(20, 14, 8, 255), width=3)
    d.ellipse((x - 40 * s, y - 12 * s, x + 34 * s, y + 18 * s), fill=col + (255,), outline=(20, 14, 8, 255), width=3)
    d.ellipse((x + 22 * s, y - 28 * s, x + 54 * s, y + 4 * s), fill=(246, 240, 226, 255), outline=(20, 14, 8, 255), width=3)
    d.polygon([(x + 50 * s, y - 18 * s), (x + 74 * s, y - 8 * s), (x + 50 * s, y - 2 * s)], fill=(240, 176, 40, 255), outline=(20, 14, 8, 255), width=3)
    d.line((x - 38 * s, y + 4 * s, x - 66 * s, y - 6 * s), fill=(20, 14, 8, 255), width=int(8 * s))
    d.polygon([(x + 6 * s, y - 2 * s), (x - 26 * s, y - 40 * s + al), (x + 30 * s, y + 4 * s)], fill=tuple(min(255, int(v * 1.12)) for v in col) + (255,), outline=(20, 14, 8, 255), width=3)


def tarifa(img, t, icono=None, marcas=(), dur=8.0, xy=(960, 560), extra=.20, titulo="VOLADOR FRECUENTE"):
    """marca 0 = el boleto se parte a la mitad; marca 1 = los dos grifos salen a la vez (el rápido avanza 1+extra)."""
    a = A.env(t, dur, .28, .3)
    if a <= 0:
        return
    m0, m1 = _m(marcas, 0, 1.0), _m(marcas, 1, dur * .4); W, H = 1560, 720; L = _panel(W, H).copy(); d = ImageDraw.Draw(L)
    if icono is not None:
        A.pegar(L, _disco(icono, 116), 104, 88, centro=True)
    _tx(d, 186, 86, titulo, _aj(48, titulo, 760), ORO_C, "lm", 4)
    b = _lz(620, 190); c = ImageDraw.Draw(b)                               # boleto
    c.rounded_rectangle((4, 4, 615, 185), 16, fill=(240, 226, 190, 255), outline=(96, 62, 24, 255), width=6)
    for y in range(16, 184, 22):
        c.ellipse((303, y, 315, y + 12), fill=(96, 62, 24, 255))
    for x0 in (0, 1):
        c.text((158 + 306 * x0, 70), "MEDIO", font=A.fuente("cinzel", 52, "Black"), fill=TINTA + (255,), anchor="mm"); c.text((158 + 306 * x0, 126), "PASAJE", font=A.fuente("cinzel", 42, "Black"), fill=(122, 24, 16, 255), anchor="mm")
    k = A.suave((t - m0) / .5); x0 = W / 2 - 310; y0 = 168
    A.pegar(L, b.crop((0, 0, 309, 190)), x0 - 40 * k, y0)
    de = b.crop((309, 0, 620, 190))
    if k > 0:
        de = de.rotate(-16 * k, expand=True, resample=Image.BICUBIC)
    A.pegar(L, de, x0 + 309 + 70 * k, y0 + 70 * k * k, alfa=1 - k)
    d = ImageDraw.Draw(L)
    if k > .6:
        s = "−50 %"; e = A.rebote((t - m0 - .3) / .3); q = _lz(300, 120); z = ImageDraw.Draw(q); z.rounded_rectangle((4, 4, 295, 115), 18, fill=VERDE + (255,), outline=(226, 255, 206, 255), width=5); f = A.fuente("cinzel", 66, "Black")
        z.rectangle((40, 55, 72, 65), fill=(255, 255, 255, 255)); _tx(z, 168, 58, "50 %", _aj(66, "50 %", 190), (255, 255, 255), borde=3); A.pegar(L, q, 210, 262, escala=max(.05, e), centro=True)
    X0, X1 = 330, W - 120; g = A.clamp((t - m1) / max(1.6, min(3.4, dur - m1 - .5)))
    for y, s, v, col in ((452, "ANTES", 1 / (1 + extra), (150, 132, 108)), (590, "AHORA", 1.0, (226, 150, 52))):
        d.rounded_rectangle((X0 - 20, y - 50, X1 + 20, y + 50), 24, fill=(12, 16, 24, 255), outline=(92, 104, 122, 255), width=3)
        _tx(d, 178, y, s, A.fuente("cinzel", 42, "Black"), CREMA if s == "ANTES" else LUZ, borde=4)
        x = X0 + 60 + (X1 - X0 - 130) * v * g
        for j in range(int(X0), int(x) - 70, 34):
            d.line((j, y + 22, j + 16, y + 22), fill=(col if s == "AHORA" else (110, 112, 118)) + (255,), width=6)
        _grifo(d, x, y, 1.0, t * v + (0 if s == "AHORA" else .3), col)
    if g > .5:
        s = f"+{int(extra * 100)} % DE VELOCIDAD"; _tx(d, W / 2 + 60, 678, s, _aj(42, s, 800), VERDE_C, borde=4)
    _pega(img, L, (xy[0], xy[1] + 40 * (1 - A.suave(t / .3))), a)


if __name__ == "__main__":
    import os
    R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "videos"); P = os.path.join(R, "wow_atajos", "pegatinas"); Z = os.path.join(R, "_kit_atlas3d", "mapas", "zonas4k")
    ic = lambda s: Image.open(os.path.join(P, s + ".png")).convert("RGBA") if os.path.exists(os.path.join(P, s + ".png")) else Image.new("RGBA", (200, 200), (90, 120, 160, 255))
    z = lambda s: os.path.join(Z, s + ".jpg")
    isla = os.path.join(R, "wow_atajos", "pegatinas", "_orig", "zephras_mapa.png"); isla = isla if os.path.exists(isla) else None
    L = [("poste", poste, dict(n=12, nombre="Volador frecuente", para="ambas", icono=ic("volador"), dur=5), 3.0),
         ("poste corto", poste, dict(n=4, nombre="Transpondedor goblin", para="horda", icono=ic("transpondedor"), dur=5), .62),
         ("tachado", tachado, dict(de="Humedales", a_="Costasur", largo=("Humedales a pie", "Arathi a pie"), corto="UNA PARADA EN BARCO", titulo="DE MENETHIL A COSTASUR", marcas=(.4, 2.4, 3.2), dur=7), 5.5),
         ("giro", giro, dict(puertos=("Menethil", "Costasur", "Auberdine"), subs=("", "", "otro continente"), marcas=(.5, 1.6, 2.8, 4.2), reves=4.6, dur=8), 5.6),
         ("cruce", cruce, dict(centro=("Claros del Río", None), zonas=(("Crestagrana", z("crestagrana")), ("Tierras Inhóspitas", z("inhospitas")), ("Pantano de las Penas", z("pantano")), ("Estepas Ardientes", z("estepas"))), marcas=(.6, 1.6, 2.6, 3.6), llega=("BARCO DESDE TANARIS", 4.2), dur=8), 5.9),
         ("salas", salas, dict(titulo="GNOMEREGAN", llave=ic("llave_taller"), marcas=(.8, 2, 3.2), dur=7), 4.6),
         ("cadena", cadena, dict(titulo="CÓMO SE CONSIGUE", pasos=((ic("nogg"), "Nogg", "ORGRIMMAR"), (ic("sovik"), "Sovik", "JUNTO A NOGG"), (ic("scooty"), "Scooty", "BAHÍA DEL BOTÍN"), (ic("transpondedor"), "El aparato", "ES TUYO")), marcas=(.3, 1.2, 2.2, 3.2), dur=7), 5.0),
         ("cargas", cargas, dict(icono=ic("gadgetzan"), nombre="Transportador de campo para tontos", marcas=(.5, 2.0), dur=7), 4.6),
         ("muelles viaje", muelles, dict(izq=("Dalaran", "REINOS DEL ESTE", z("alterac")), isla=("Isla Zephras", isla), der=("Mulgore", "KALIMDOR", z("mulgore")), figura=ic("scooty"), marcas=(.5, 2, 3, 5), dur=11), 4.0),
         ("muelles fin", muelles, dict(izq=("Dalaran", "REINOS DEL ESTE", z("alterac")), isla=("Isla Zephras", isla), der=("Mulgore", "KALIMDOR", z("mulgore")), figura=ic("scooty"), marcas=(.5, 2, 3, 5), regreso=7.2, dur=11), 9.0),
         ("tarifa", tarifa, dict(icono=ic("volador"), marcas=(.8, 2.0), dur=7), 6.0),
         ("salas portal", salas, dict(titulo="MARAUDON", llave=ic("cetro"), atras="PORTAL DEL CETRO", jefe="Princesa Theradras", puerta=5, marcas=(.8, 2, 3.2), dur=7, modo="portal"), 4.8)]
    C = 3; H = Image.new("RGB", (C * 640, (len(L) + C - 1) // C * 382), (30, 30, 30)); q = ImageDraw.Draw(H)
    for i, (s, f, k, t) in enumerate(L):
        im = Image.new("RGBA", (1920, 1080), (96, 116, 104, 255)); f(im, t, **k); H.paste(im.convert("RGB").resize((640, 360), Image.LANCZOS), (i % C * 640, i // C * 382 + 20)); q.text((i % C * 640 + 6, i // C * 382 + 4), f"{s} t={t}", fill="yellow")
    H.save(os.path.join(R, "_kit_atajos.jpg"), quality=88); print("ok", len(L))
