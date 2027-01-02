# -*- coding: utf-8 -*-
"""Kit MAZMORRAS (1-ene-2027, `wow_mazmorras_secretos`, §R48: animaciones NUEVAS de Crónicas de Warcraft para secretos de mazmorra).
Firma de mg_atajos: pieza(img, t, ..., marcas=(), dur=) sobre un lienzo RGBA 1920x1080; t y marcas RELATIVOS a la pieza.
  porton(n, nombre, sub, icono)      título del puesto: la reja de hierro sube con su cadena y deja ver el nombre; sub = entrada y niveles
  muro(foto, nombre, gatillo)        muro de piedra con antorcha o retrato: se acciona y una sección se hunde y deja ver lo escondido
  doce(llave, estatuas, premio)      doce puertas que se abren de una en una, cuatro estatuas que despiertan y la caja que aparece
  planta(carne, vaina, premios)      planta carnívora: come, mastica y escupe la vaina; gira y vuelve a empezar
  copias(foto, nombre)               una jefa que se multiplica; solo la marcada es la verdadera
  junta(a, b, fruto)                 dos piezas que se atraen, chocan y forman la tercera
  pasillo(celdas, orden)             corredor con salas: la figura pasa de largo, llega al fondo y regresa (orden de visita numerado)
  libro(mapa, paradas)               mapa real de la zona: el libro viaja de una parada a otra y cambia de color
  repisa(piezas)                     lo que puede soltar un jefe, puesto en una repisa de piedra
  estatuas(orden)                    seis estatuas vistas desde arriba que se encienden en su orden (para capturar)
  etiqueta(icono, texto)             listón de hierro con remaches y el objeto colgando de una cadenita
Cero cifras inventadas: solo las que dice el guion. Prueba: python nucleo/mg_mazmorras.py → videos/_kit_mazmorras.jpg (hoja)."""
import functools
import math

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter

import mg_atlas as A
from mg_farmeo import CREMA, ORO, ORO_C, _aj, _m, _tx

VERDE, VERDE_C, ROJO, ROJO_C = (46, 138, 58), (150, 240, 130), (196, 44, 32), (255, 120, 96)
FUEGO, MORADO, AZUL = (255, 166, 64), (168, 84, 240), (88, 176, 255)
HIERRO, HIERRO_C, NEGRO = (74, 78, 88), (150, 156, 168), (14, 14, 18)


def _friz(tam, s, ancho, minimo=24):
    while tam > minimo and A.texto_ancho(A.fuente("friz", tam), s) > ancho: tam -= 2
    return A.fuente("friz", tam)


def _lz(w, h): return Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))


def _pega(img, capa, xy, a, esc=1.0):
    A.pegar(img, A.sombra(capa, 12, .65)[0], xy[0], xy[1], alfa=a, escala=esc, centro=True)


@functools.lru_cache(maxsize=40)
def piedra(w, h, sem=1, fila=62, tono=(92, 90, 96), bloques=True):
    """muro de sillares con grano, juntas hundidas y canto claro."""
    import cv2
    w, h = int(w), int(h); r = np.random.default_rng(sem)
    g = cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 1.2) * 16 + cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 16) * 150
    b = np.ones((h, w), np.float32); m = np.zeros((h, w), np.float32)
    if bloques:
        for j, y in enumerate(range(0, h, fila)):
            x = -int(r.integers(0, 90))
            while x < w:
                a = int(r.integers(int(fila * 1.5), int(fila * 2.6))); k = float(r.uniform(.82, 1.14))
                b[y:y + fila, max(0, x):max(0, x + a)] = k
                m[y:y + 4, max(0, x):max(0, x + a)] += 34; m[y + fila - 5:y + fila, max(0, x):max(0, x + a)] -= 52; m[y:y + fila, max(0, x):max(0, x + 4)] -= 46
                x += a
    c = np.array(tono, np.float32)[None, None] * b[..., None] + (g + m)[..., None]
    return Image.fromarray(np.dstack([np.clip(c, 0, 255), np.full((h, w), 255, np.float32)]).astype(np.uint8))


def _marco(L, caja, borde=ORO, g=7):
    d = ImageDraw.Draw(L); x0, y0, x1, y1 = caja
    d.rectangle((x0, y0, x1, y1), outline=NEGRO + (255,), width=g + 6); d.rectangle((x0 + 3, y0 + 3, x1 - 3, y1 - 3), outline=tuple(borde) + (255,), width=g)


def _luz(w, h, x, y, r, col, op):
    """halo suave"""
    yy, xx = np.mgrid[0:int(h), 0:int(w)].astype(np.float32); k = np.clip(1 - np.hypot(xx - x, yy - y) / max(r, 1), 0, 1) ** 2 * 255 * op
    return Image.fromarray(np.dstack([np.full_like(k, c) for c in col] + [k]).astype(np.uint8))


def _cubre(im, w, h, arriba=.5):
    """recorta a w×h sin deformar (arriba 0 = conserva la parte de arriba)"""
    k = max(w / im.width, h / im.height); im = im.convert("RGBA").resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
    x, y = (im.width - w) // 2, int((im.height - h) * arriba); return im.crop((x, y, x + int(w), y + int(h)))


@functools.lru_cache(maxsize=80)
def _foto(clave, w, h, arriba=.12): return _cubre(Image.open(clave), w, h, arriba)


def _f(x, w, h, arriba=.12): return _foto(x, int(w), int(h), arriba) if isinstance(x, str) else _cubre(x, int(w), int(h), arriba)


def _flama(d, x, y, s, t, col=(255, 120, 20)):
    for k, c in ((1, col), (.68, (255, 186, 60)), (.36, (255, 244, 190))):
        a = math.sin(t * 13 + k * 4) * 9 * s * k; h = (86 + 10 * math.sin(t * 17 + k)) * s * k; w = 27 * s * k
        d.polygon([(x - w, y), (x - w * .9, y - h * .36), (x - w * .25 + a * .4, y - h * .62), (x + a, y - h), (x + w * .45 + a * .3, y - h * .55), (x + w, y - h * .28), (x + w * .8, y), (x, y + 13 * s * k)], fill=c + (255,))


def _antorcha(L, x, y, s, t, giro=0.0, prende=True):
    q = _lz(620 * s, 380 * s); d = ImageDraw.Draw(q); c = 310 * s
    d.polygon([(c - 17 * s, 158 * s), (c + 17 * s, 158 * s), (c + 9 * s, 330 * s), (c - 9 * s, 330 * s)], fill=(88, 56, 30, 255), outline=NEGRO + (255,))
    d.polygon([(c - 30 * s, 126 * s), (c + 30 * s, 126 * s), (c + 20 * s, 180 * s), (c - 20 * s, 180 * s)], fill=HIERRO + (255,), outline=NEGRO + (255,))
    for j in (136, 166): d.line((c - 27 * s, j * s, c + 27 * s, j * s), fill=HIERRO_C + (255,), width=max(2, int(4 * s)))
    if prende: _flama(d, c, 130 * s, s, t)
    q = q.rotate(giro, center=(c, 320 * s), resample=Image.BICUBIC)
    g = math.radians(-giro); hx, hy = x + math.sin(g) * 235 * s, y - math.cos(g) * 235 * s
    if prende: L.alpha_composite(_luz(L.width, L.height, hx, hy, 330 * s, FUEGO, .42 + .05 * math.sin(t * 11)))
    A.pegar(L, q, x - c, y - 320 * s)


@functools.lru_cache(maxsize=40)
def _obj_cache(clave, lado): return Image.open(clave).convert("RGBA").resize((lado, lado), Image.LANCZOS)


def _hueco(ic, lado, borde=ORO):
    """objeto en casilla de inventario"""
    q = _lz(lado, lado); i = _obj_cache(ic, lado - 16) if isinstance(ic, str) else ic.convert("RGBA").resize((lado - 16, lado - 16), Image.LANCZOS)
    d = ImageDraw.Draw(q); d.rounded_rectangle((0, 0, lado - 1, lado - 1), 12, fill=NEGRO + (255,)); q.alpha_composite(i, (8, 8))
    d.rounded_rectangle((3, 3, lado - 4, lado - 4), 10, outline=tuple(borde) + (255,), width=6); return q


def _cadena(d, x, y0, y1, paso=22):
    y = y1
    while y > y0 - paso:
        d.ellipse((x - 7, y - 15, x + 7, y + 15), outline=NEGRO + (255,), width=8); d.ellipse((x - 6, y - 14, x + 6, y + 14), outline=HIERRO_C + (255,), width=4); y -= paso


def _panel(w, h, sem=3, borde=ORO, tono=(52, 50, 58)):
    L = piedra(w, h, sem, 58, tono).copy(); _marco(L, (0, 0, w - 1, h - 1), borde)
    d = ImageDraw.Draw(L)
    for x in (22, w - 23):
        for y in (22, h - 23): d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=ORO_C + (255,), outline=NEGRO + (255,), width=3)
    return L


def _banda(d, x0, y0, x1, y1, op=255): d.rectangle((x0, y0, x1, y1), fill=(12, 12, 16, op))


# ------------------------------------------------------------------ 1. título de cada puesto
def porton(img, t, n=1, nombre="", sub="", icono=None, dur=5.6, xy=(620, 790)):
    a = A.env(t, dur, .12, .3)
    if a <= 0: return
    W, H = 1160, 440; L = piedra(W, H, 20 + n % 5, 56, (86, 82, 84)).copy(); d = ImageDraw.Draw(L)
    X0, Y0, X1, Y1 = 64, 54, W - 64, H - 24; d.rectangle((X0 - 8, Y0 - 8, X1 + 8, Y1 + 8), fill=NEGRO + (255,)); d.rectangle((X0, Y0, X1, Y1), fill=(22, 18, 26, 255))
    L.alpha_composite(_luz(W, H, W / 2, H * .62, 480, (196, 120, 52), .5))
    v = _lz(X1 - X0, Y1 - Y0); q = ImageDraw.Draw(v); w, h = v.size
    xt = 226 if icono is not None else 190
    _tx(q, xt, h * .27, nombre, _aj(70, nombre, w - xt - 24, minimo=34), CREMA, "lm", 5)
    for j, v_ in enumerate(sub.split(" · ", 1) if sub else ()):
        _tx(q, xt, h * (.57 + .24 * j), v_.replace(" · ", "  /  "), _friz(44, v_, w - xt - 24), ORO_C if j == 0 else CREMA, "lm", 4)
    if icono is not None: v.alpha_composite(_hueco(icono, 176), (26, (h - 176) // 2))
    else: _tx(q, 96, h * .5, str(n), _aj(120, str(n), 150), ORO_C, borde=6)
    u = A.suave((t - .28) / .62); dy = -u * (h + 40) + (4 * math.sin(t * 46) * (0 < u < 1))               # la reja sube a tirones
    for x in range(18, w, 58):
        q.rectangle((x - 9, dy - 40, x + 9, h - 26 + dy), fill=HIERRO + (255,), outline=NEGRO + (255,), width=3); q.line((x - 4, dy - 40, x - 4, h - 30 + dy), fill=HIERRO_C + (255,), width=3)
        q.polygon([(x - 13, h - 30 + dy), (x + 13, h - 30 + dy), (x, h + 4 + dy)], fill=HIERRO_C + (255,), outline=NEGRO + (255,))
    for y in range(18, h - 30, 74): q.rectangle((0, y - 7 + dy, w, y + 7 + dy), fill=HIERRO + (255,), outline=NEGRO + (255,), width=3)
    L.alpha_composite(v, (X0, Y0)); _marco(L, (X0 - 10, Y0 - 10, X1 + 10, Y1 + 10), ORO, 6)
    k = A.rebote((t - .75) / .3)
    if k > 0:                                                                                                 # clave del arco con el número
        m = _lz(190, 150); z = ImageDraw.Draw(m); z.polygon([(8, 6), (182, 6), (150, 144), (40, 144)], fill=(128, 26, 18, 255), outline=NEGRO + (255,)); z.line([(8, 6), (182, 6), (150, 144), (40, 144), (8, 6)], fill=ORO + (255,), width=8, joint="curve")
        _tx(z, 95, 70, str(n), A.fuente("cinzel", 92 if n < 10 else 80, "Black"), ORO_C, borde=5)
    F = _lz(W, H + 90); F.alpha_composite(L, (0, 90))
    if k > 0: A.pegar(F, m, W / 2, 92, escala=max(.05, k), centro=True)
    _pega(img, F, xy, a)


# ------------------------------------------------------------------ 2. lo que esconde la pared
def muro(img, t, foto=None, oleo=None, nombre="", sub="", gatillo="antorcha", marcas=(), dur=8.0, xy=(960, 540), pie=""):
    """marca 0 = se acciona; marca 1 = se abre el hueco. gatillo: antorcha | retrato (el cuadro gira y detrás está el hueco)"""
    a = A.env(t, dur, .25, .3)
    if a <= 0: return
    m0, m1 = _m(marcas, 0, 1.0), _m(marcas, 1, 1.6); W, H = 1180, 820; L = piedra(W, H, 7, 74, (88, 84, 90)).copy()
    cx, cy, w, h = (700 if gatillo == "antorcha" else W / 2), 390, 480, 560; k = A.suave((t - m1) / .9)
    hoyo = Image.new("RGBA", (w, h), (10, 8, 14, 255))
    if foto is not None: hoyo.alpha_composite(ImageEnhance.Brightness(_f(foto, w, h)).enhance(.35 + .75 * k))
    sale = piedra(W, H, 7, 74, (88, 84, 90)).crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2)))
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    if gatillo == "antorcha":
        r = 5 * math.sin(t * 60) * (0 < k < 1); hoyo.paste(sale, (int(w * k * 1.02), int(r)))                 # la losa se corre tras el muro
        L.paste(hoyo, (x0, y0)); d = ImageDraw.Draw(L); d.rectangle((x0, y0, x0 + w, y0 + h), outline=(20, 18, 22, 255), width=9)
        if 0 < k < 1:
            for i in range(16): d.ellipse((x0 + (i * 71) % w - 9, y0 + h - 14 - (i * 37 + t * 220) % 60, x0 + (i * 71) % w + 9, y0 + h + 4 - (i * 37 + t * 220) % 60), fill=(150, 142, 138, 190))
        _antorcha(L, 250, 640, 1.35, t, giro=-34 * A.rebote((t - m0) / .4) if t > m0 else 0)
    else:
        L.paste(hoyo, (x0, y0)); g = max(.03, 1 - k); o = _f(oleo if oleo is not None else foto, w, h).convert("L").filter(ImageFilter.ModeFilter(7))     # el retrato, como óleo viejo
        tapa = Image.merge("RGBA", [o.point(lambda v, m=m, n=n: min(255, int(v * m + n))) for m, n in ((1.35, 34), (1.0, 20), (.62, 10))] + [Image.new("L", o.size, 255)])
        _marco(tapa, (0, 0, w - 1, h - 1), ORO, 20); L.paste(tapa.resize((max(2, int(w * g)), h)), (x0, y0)); d = ImageDraw.Draw(L)
        d.rectangle((x0 - 2, y0 - 2, x0 + w + 2, y0 + h + 2), outline=NEGRO + (255,), width=6)
        if t > m0 and k <= 0: d.rectangle((x0 - 8, y0 - 8, x0 + w + 8, y0 + h + 8), outline=ORO_C + (255,), width=6)
    d = ImageDraw.Draw(L)
    if nombre:
        e = A.clamp((t - m1 - .5) / .3)
        if e > 0:
            c = _lz(W, 130); z = ImageDraw.Draw(c); _banda(z, 0, 6, W, 124, 240); z.line((0, 8, W, 8), fill=ORO + (255,), width=4); _tx(z, W / 2, 46 if sub else 64, nombre, _aj(50, nombre, W - 80), ORO_C, borde=4)
            if sub: _tx(z, W / 2, 97, sub, A.fuente("friz", 31), CREMA, borde=3)
            A.pegar(L, c, 0, H - 130, alfa=e)
    _marco(L, (0, 0, W - 1, H - 1)); _pega(img, L, xy, a)


# ------------------------------------------------------------------ 3. las doce puertas
def _estatua(L, foto, x, y, w, h, vivo, t):
    """nicho con la estatua del juego: piedra gris y, al despertar, su color y una luz roja"""
    f = _f(foto, w, h, 0); g = Image.merge("RGBA", [f.convert("L").point(lambda v, k=k: min(255, int(v * k + 26))) for k in (1.02, 1.04, 1.12)] + [f.getchannel("A")])
    q = Image.blend(g, ImageEnhance.Brightness(f).enhance(1.15), vivo); dx = 5 * math.sin(t * 52 + x) * (0 < vivo < 1)
    if vivo > 0: L.alpha_composite(_luz(L.width, L.height, x, y, w * 1.05, (255, 70, 20), .55 * vivo))
    L.paste(q, (int(x - w / 2 + dx), int(y - h / 2))); _marco(L, (int(x - w / 2) - 5, int(y - h / 2) - 5, int(x + w / 2) + 5, int(y + h / 2) + 5), (226, 70, 30) if vivo > .5 else HIERRO, 6)


def doce(img, t, llave=None, premio=None, estatua=None, nombre="", marcas=(), dur=14.0, xy=(960, 540)):
    """marcas: 0 primeras tres puertas · 1 todas · 2 despiertan las estatuas · 3 aparece la caja"""
    a = A.env(t, dur, .28, .3)
    if a <= 0: return
    m = [_m(marcas, i, d) for i, d in enumerate((1.0, 4.0, 7.0, 10.0))]; W, H = 1560, 860; L = _panel(W, H, 9).copy(); d = ImageDraw.Draw(L); ab = 0
    for i in range(12):
        x, y = 130 + (i % 6) * 232, 60 + (i // 6) * 226; t0 = m[0] + i * .55 if i < 3 else m[1] + (i - 3) * .17; k = A.suave((t - t0) / .35); ab += k > .5
        d.rectangle((x - 8, y - 8, x + 148, y + 188), fill=(24, 22, 28, 255), outline=NEGRO + (255,), width=5); d.rectangle((x, y, x + 140, y + 180), fill=(255, 196, 92, 255) if k > .5 else (40, 32, 22, 255))
        if k > .05: d.ellipse((x + 34, y + 92, x + 106, y + 166), fill=(255, 232, 160, 255)); d.polygon([(x + 30, y + 166), (x + 70, y + 110), (x + 110, y + 166)], fill=(196, 140, 40, 255), outline=NEGRO + (255,))
        w = int(140 * (1 - .84 * k)); p = piedra(140, 180, 40 + i, 44, (112, 96, 70)).resize((max(6, w), 180)); L.paste(p, (x, y)); d.rectangle((x, y, x + max(6, w), y + 180), outline=ORO + (255,), width=5)
        if k < .4: d.ellipse((x + 54, y + 70, x + 86, y + 102), fill=NEGRO + (255,), outline=ORO_C + (255,), width=4); d.rectangle((x + 65, y + 88, x + 75, y + 122), fill=NEGRO + (255,))
    v = A.suave((t - m[2]) / .5)
    for x in (170, 424, W - 424, W - 170): estatua is not None and _estatua(L, estatua, x, H - 172, 214, 250, v, t)
    d = ImageDraw.Draw(L)
    k = A.rebote((t - m[3]) / .5); cx, cy = W / 2, H - 152
    if k > 0 and t > m[3]:
        L.alpha_composite(_luz(W, H, cx, cy, 330, (255, 200, 90), .6)); q = _lz(360, 250); z = ImageDraw.Draw(q); z.rounded_rectangle((4, 4, 355, 245), 14, fill=(66, 68, 78, 255), outline=ORO + (255,), width=9); z.rounded_rectangle((26, 26, 333, 223), 8, fill=(22, 20, 26, 255), outline=NEGRO + (255,), width=4)
        if premio is not None: q.alpha_composite(_hueco(premio, 172), (94, 39))
        A.pegar(L, q, cx, cy, escala=max(.05, k), centro=True)
    else:
        s = f"{int(ab)} DE 12"; d.rounded_rectangle((cx - 190, cy - 70, cx + 190, cy + 70), 16, fill=NEGRO + (255,), outline=ORO + (255,), width=6)
        if llave is not None: L.alpha_composite(_hueco(llave, 100), (int(cx - 172), int(cy - 50)))
        _tx(d, cx + 54, cy, s, _aj(56, s, 220), ORO_C if ab < 12 else VERDE_C, borde=4)
    if nombre and t > m[3] + .3: d = ImageDraw.Draw(L); f = _aj(38, nombre, 430); w = A.texto_ancho(f, nombre) / 2 + 20; d.rectangle((cx - w, H - 62, cx + w, H - 14), fill=NEGRO + (255,)); _tx(d, cx, H - 39, nombre, f, ORO_C, borde=3)
    _pega(img, L, xy, a)


# ------------------------------------------------------------------ 4. la planta con hambre
def planta(img, t, carne=None, vaina=None, premios=(), marcas=(), dur=12.0, xy=(960, 540), titulo="¡HORA DE COMER!"):
    """marcas: 0 entra la carne · 1 mastica · 2 escupe la vaina · 3 se abre la vaina (premios = [(ícono, nombre)]) · 4 otra vez (flecha de vuelta)"""
    a = A.env(t, dur, .28, .3)
    if a <= 0: return
    m = [_m(marcas, i, d) for i, d in enumerate((.8, 2.4, 4.6, 6.4, 9.4))]; W, H = 1560, 820; L = _panel(W, H, 13, tono=(40, 54, 44)).copy(); d = ImageDraw.Draw(L)
    _tx(d, W / 2, 62, titulo, _aj(50, titulo, W - 200), ORO_C, borde=4)
    L.alpha_composite(_luz(W, H, 620, 470, 420, (96, 190, 90), .35)); d = ImageDraw.Draw(L)
    d.ellipse((400, 690, 860, 780), fill=(44, 30, 20, 255), outline=NEGRO + (255,), width=5)
    for s in (-1, 1):                                                                                          # hojas
        for j in (0, 1): d.polygon([(630, 716), (630 + s * (120 + 70 * j), 620 - 50 * j), (630 + s * (236 + 30 * j), 690 - 60 * j), (630 + s * 130, 724)], fill=(40, 110 + 24 * j, 50, 255), outline=NEGRO + (255,))
    mas = m[1] <= t < m[2]; x, y = 630 + (8 * math.sin(t * 9) if mas else 10 * math.sin(t * 1.5)), 430 + (8 * math.cos(t * 14) if mas else 0)
    d.line([(630, 716), (622, 640), (x, y + 90)], fill=NEGRO + (255,), width=52, joint="curve"); d.line([(630, 716), (622, 640), (x, y + 90)], fill=(62, 142, 62, 255), width=40, joint="curve")
    abre = 14 + 22 * abs(math.sin(t * 11)) if mas else 66 if (m[0] - .5 < t < m[1] or m[2] - .1 < t < m[2] + .5) else 30 + 8 * math.sin(t * 2)
    boca = _lz(620, 620); z = ImageDraw.Draw(boca)
    for s in (-1, 1):                                                                                          # dos valvas con dientes
        v = _lz(620, 620); q = ImageDraw.Draw(v); q.pieslice((130, 130, 490, 490), 180, 360, fill=(70, 150, 66, 255), outline=NEGRO + (255,), width=8); q.pieslice((162, 190, 458, 434), 180, 360, fill=(206, 54, 92, 255))
        for i in range(8): u = 150 + i * 42; q.polygon([(u, 302), (u + 28, 302), (u + 14, 352)], fill=(250, 246, 226, 255), outline=NEGRO + (255,))
        if s < 0:
            for i, (u, w) in enumerate(((220, 200), (300, 160), (390, 210))): q.ellipse((u - 13, w - 13, u + 13, w + 13), fill=(170, 220, 96, 255))
        v = v if s < 0 else v.transpose(Image.FLIP_TOP_BOTTOM); boca.alpha_composite(v.rotate(-s * abre * .55, center=(470, 310), resample=Image.BICUBIC))
    L.alpha_composite(boca, (int(x - 310), int(y - 310))); d = ImageDraw.Draw(L)
    if carne is not None and t < m[1]:
        k = A.suave((t - m[0]) / max(.3, m[1] - m[0])); q = _hueco(carne, 150, (150, 156, 168)); A.pegar(L, q, 190 + (x - 130 - 190) * k, 360 - 120 * math.sin(k * math.pi) + 60 * k, escala=1 - .45 * k, centro=True)
    if mas:
        for i in range(3): A.pegar(L, _migaja(i), x - 210 - 26 * i, y + 60 + (t * 190 + i * 47) % 170, centro=True)
    if vaina is not None and t >= m[2]:
        k = A.suave((t - m[2]) / .6); A.pegar(L, _hueco(vaina, 190, VERDE_C), x - 120 + (1020 - x + 120) * k, y + 10 - 190 * math.sin(k * math.pi) - 130 * k, escala=.5 + .5 * k, centro=True)
    for i, (ic, s) in enumerate(premios):
        k = A.rebote((t - m[3] - i * .9) / .35)
        if t > m[3] + i * .9:
            A.pegar(L, _hueco(ic, 130, ORO) if ic is not None else _hierba(130), 1000, 530 + i * 160, escala=max(.05, k), centro=True); d = ImageDraw.Draw(L); _tx(d, 1086, 530 + i * 160, s, _aj(38, s, W - 1120), CREMA, "lm", 4)
    if t > m[4]:
        k = A.suave((t - m[4]) / .6); d = ImageDraw.Draw(L); d.arc((60, 150, 380, 690), 120, 120 + 190 * k, fill=ORO_C + (255,), width=14)
        if k > .95: u = math.radians(310); px, py = 220 + 160 * math.cos(u), 420 + 270 * math.sin(u); d.polygon([(px + 34, py + 26), (px - 30, py + 6), (px + 30, py - 40)], fill=ORO_C + (255,), outline=NEGRO + (255,))
        _tx(d, 200, 742, "SE REPITE", A.fuente("cinzel", 40, "Black"), ORO_C, borde=4)
    _pega(img, L, xy, a)


@functools.lru_cache(maxsize=4)
def _migaja(i):
    q = _lz(34, 34); ImageDraw.Draw(q).polygon([(4, 18), (14, 3), (30, 11), (26, 29), (10, 31)], fill=(160, 74, 70, 255), outline=NEGRO + (255,)); return q.rotate(i * 70)


@functools.lru_cache(maxsize=2)
def _hierba(s):
    q = Image.new("RGBA", (s, s), (38, 58, 40, 255)); d = ImageDraw.Draw(q)
    for x, h, c in ((.3, .62, (88, 170, 78)), (.5, .8, (120, 206, 96)), (.7, .58, (70, 148, 70))):
        d.line((s * .5, s * .92, s * x, s * (1 - h)), fill=c + (255,), width=7)
        for j in (.3, .55, .8): u, v = s * (.5 + (x - .5) * j), s * (.92 - (h - .08) * j); d.ellipse((u - 17, v - 8, u - 1, v + 8), fill=c + (255,)); d.ellipse((u + 1, v - 8, u + 17, v + 8), fill=c + (255,))
        d.ellipse((s * x - 11, s * (1 - h) - 11, s * x + 11, s * (1 - h) + 11), fill=(232, 150, 230, 255), outline=NEGRO + (255,), width=2)
    return _hueco(q, s)


# ------------------------------------------------------------------ 5. la que se copia a sí misma
def copias(img, t, foto=None, nombre="", marcas=(), dur=9.0, xy=(960, 520), marca="LA VERDADERA"):
    """marca 0 = se multiplica; marca 1 = se señala la buena; marca 2 = todos le pegan a una copia"""
    a = A.env(t, dur, .28, .3)
    if a <= 0: return
    m0, m1, m2 = _m(marcas, 0, 1.0), _m(marcas, 1, 2.4), _m(marcas, 2, 5.0); W, H = 1660, 620; L = _lz(W, H); w, h, real = 210, 370, 3; f = _f(foto, w, h, 0)
    k = A.suave((t - m0) / .8)
    for i in sorted(range(7), key=lambda i: -abs(i - 3)):
        if i != real and k <= 0: continue
        x, y = W / 2 + (i - 3) * 232 * k, 290 + (0 if i == real else 14 * math.sin(t * 2 + i * 1.7)); g = f
        if i != real: g = Image.blend(f, Image.merge("RGBA", [ImageChops.multiply(c, Image.new("L", f.size, v)) for c, v in zip(f.convert("L").convert("RGBA").split()[:3], (200, 130, 255))] + [f.getchannel("A")]), .62)
        c = Image.new("RGBA", (w + 22, h + 22), NEGRO + (255,)); c.paste(g, (11, 11)); _marco(c, (0, 0, w + 21, h + 21), ORO if i == real and t > m1 else MORADO, 7); A.pegar(L, c, x, y, alfa=1 if i == real else .25 + .75 * k, centro=True)
    d = ImageDraw.Draw(L); e = A.rebote((t - m1) / .3)
    if t > m1:                                                                                                  # calavera encima de la buena
        q = _lz(120, 120); z = ImageDraw.Draw(q); z.ellipse((16, 6, 104, 88), fill=(250, 246, 234, 255), outline=NEGRO + (255,), width=6); z.rectangle((38, 72, 82, 110), fill=(250, 246, 234, 255), outline=NEGRO + (255,), width=5)
        for u in (41, 79): z.ellipse((u - 14, 36, u + 14, 66), fill=NEGRO + (255,))
        z.polygon([(60, 62), (52, 76), (68, 76)], fill=NEGRO + (255,)); z.line((52, 84, 52, 108), fill=NEGRO + (255,), width=4); z.line((67, 84, 67, 108), fill=NEGRO + (255,), width=4); A.pegar(L, q, W / 2, 62, escala=max(.05, e), centro=True)
        b = _lz(460, 74); z = ImageDraw.Draw(b); z.rectangle((0, 0, 459, 73), fill=NEGRO + (255,), outline=ORO + (255,), width=5); _tx(z, 230, 36, marca, _aj(38, marca, 420), ORO_C, borde=3); A.pegar(L, b, W / 2, 540, alfa=A.clamp(e), centro=True)
    if t > m2:
        x = W / 2 + 2 * 232
        for i in range(5):
            u = ((t - m2) * 2.2 + i * .2) % 1; p = math.radians(200 + i * 35); r = 150 * (1 - u) + 30; px, py = x + math.cos(p) * r, 290 + math.sin(p) * r
            d.line((px, py, px + math.cos(p) * 62, py + math.sin(p) * 62), fill=NEGRO + (255,), width=17); d.line((px, py, px + math.cos(p) * 62, py + math.sin(p) * 62), fill=(232, 236, 244, 255), width=9)
        s = "ESA NO ES"; _tx(d, x, 530, s, A.fuente("cinzel", 42, "Black"), ROJO_C, borde=6)
    _pega(img, L, xy, a)


# ------------------------------------------------------------------ 6. dos piezas hacen una
def junta(img, t, a_=(None, ""), b=(None, ""), fruto=(None, ""), sub="", marcas=(), dur=9.0, xy=(960, 530), foto=True):
    """a_, b, fruto = (imagen, nombre); marca 0 y 1 = entran; marca 2 = chocan; marca 3 = se lee el resultado. fruto con foto=True va en cuadro grande"""
    a = A.env(t, dur, .28, .3)
    if a <= 0: return
    m = [_m(marcas, i, d) for i, d in enumerate((.3, 1.4, 3.2, 3.8))]; W, H = 1500, 700; L = _panel(W, H, 17).copy(); k = A.suave((t - m[2]) / .5) ** 2; cx, cy = W / 2, 320
    if k < 1:
        for i, (ic, s) in enumerate((a_, b)):
            e = A.rebote((t - m[i]) / .35)
            if t < m[i]: continue
            sx = -1 if i == 0 else 1; x = cx + sx * (400 - 330 * k); y = cy + 10 * math.sin(t * 2 + i * 2)
            if ic is not None: A.pegar(L, _hueco(ic, 290), x, y, escala=max(.05, e) * (1 - .25 * k), centro=True)
            if k < .1: d = ImageDraw.Draw(L); _tx(d, cx + sx * 400, 560, s, _aj(42, s, 560), CREMA, borde=4)
        if t > m[1] + .3 and k < .2:
            d = ImageDraw.Draw(L)
            for j in range(6):                                                                                # chispas que se buscan
                u = (t * 1.3 + j / 6) % 1
                for sx in (-1, 1): x = cx + sx * (240 - 210 * u); d.ellipse((x - 9, cy - 9 + 26 * math.sin(j * 2 + u * 5), x + 9, cy + 9 + 26 * math.sin(j * 2 + u * 5)), fill=FUEGO + (255,))
    if k >= .6:
        e = A.rebote((t - m[2] - .32) / .4); L.alpha_composite(_luz(W, H, cx, cy, 520, (255, 206, 110), .8 * max(0, 1 - (t - m[2] - .3) / 1.6) + .25))
        if fruto[0] is not None:
            if foto: w, h = 420, 440; q = Image.new("RGBA", (w + 24, h + 24), NEGRO + (255,)); q.paste(_f(fruto[0], w, h), (12, 12)); _marco(q, (0, 0, w + 23, h + 23), ORO, 9)
            else: q = _hueco(fruto[0], 330)
            A.pegar(L, q, cx, cy - 20, escala=max(.05, e), centro=True)
        if t > m[3]: d = ImageDraw.Draw(L); _banda(d, 10, 556, W - 10, H - 11); _tx(d, cx, 598 if sub else 624, fruto[1], _aj(56, fruto[1], W - 120), ORO_C, borde=5); sub and _tx(d, cx, 656, sub, A.fuente("friz", 32), CREMA, borde=3)
    _pega(img, L, xy, a)


# ------------------------------------------------------------------ 7. el corredor y el orden
def pasillo(img, t, salas=("", "", ""), fotos=(None, None, None), pasos=(), notas=(), marcas=(), dur=14.0, xy=(960, 540), titulo=""):
    """salas vistas desde arriba sobre un corredor; pasos = [índice de sala] en orden de visita, uno por marca; notas = letrero de cada paso (rojo si empieza con «NO»)"""
    a = A.env(t, dur, .28, .3)
    if a <= 0: return
    n = len(salas); W, H = 1640, 760; L = _panel(W, H, 23).copy(); d = ImageDraw.Draw(L); xs = [230 + (W - 460) * i / max(1, n - 1) for i in range(n)]
    if titulo: _tx(d, W / 2, 58, titulo, _aj(46, titulo, W - 200), ORO_C, borde=4)
    d.rectangle((70, 560, W - 70, 660), fill=(28, 26, 32, 255), outline=NEGRO + (255,), width=7)
    for x in range(90, W - 90, 74): d.line((x, 566, x, 654), fill=(44, 42, 50, 255), width=4)
    act = -1
    for j in range(len(pasos)):
        if t >= _m(marcas, j, 1e9): act = j
    for i, s in enumerate(salas):
        hoy = act >= 0 and pasos[act] == i; w, h = 330, 330; x0, y0 = int(xs[i] - w / 2), 118
        d.rectangle((xs[i] - 46, y0 + h - 4, xs[i] + 46, 564), fill=(28, 26, 32, 255)); q = Image.new("RGBA", (w, h), (30, 28, 36, 255))
        if fotos[i] is not None: q.alpha_composite(ImageEnhance.Brightness(_f(fotos[i], w, h)).enhance(1.05 if hoy else .62))
        else:                                                                                                 # puerta de celda dibujada
            z = ImageDraw.Draw(q); z.rectangle((0, 0, w, h), fill=(58, 48, 40, 255) if hoy else (40, 36, 36, 255)); z.pieslice((60, 36, w - 60, 300), 180, 360, fill=NEGRO + (255,)); z.rectangle((60, 166, w - 60, h), fill=NEGRO + (255,))
            for u in range(84, w - 62, 32): z.line((u, 60, u, h), fill=HIERRO_C + (255,), width=9)
            for v in (150, 236): z.line((60, v, w - 60, v), fill=HIERRO_C + (255,), width=9)
        L.paste(q, (x0, y0)); _marco(L, (x0 - 6, y0 - 6, x0 + w + 6, y0 + h + 6), ORO_C if hoy else HIERRO, 8); d = ImageDraw.Draw(L)
        _banda(d, x0, y0 + h - 58, x0 + w, y0 + h); _tx(d, xs[i], y0 + h - 30, s, _aj(32, s, w - 16, minimo=20), ORO_C if hoy else CREMA, borde=3)
    P = [(70 + 30, 610)] + [(xs[p], 610) for p in pasos]; T0 = [0] + [_m(marcas, j, 1e9) for j in range(len(pasos))]; x = P[0][0]
    for j in range(1, len(P)):
        if t >= T0[j] - .7: x = P[j - 1][0] + (P[j][0] - P[j - 1][0]) * A.suave((t - T0[j] + .7) / .7)
    for j in range(len(pasos)):                                                                              # huella numerada de cada visita
        if t >= T0[j + 1]:
            k = sum(1 for q in pasos[:j] if q == pasos[j]); px = P[j + 1][0] - 62 + 124 * k; no = j < len(notas) and notas[j].startswith("NO"); d.ellipse((px - 30, 448 - 22, px + 30, 448 + 38), fill=((178, 30, 24) if no else (40, 116, 52)) + (255,), outline=ORO_C + (255,), width=4); _tx(d, px, 455, str(j + 1), A.fuente("cinzel", 38, "Black"), (255, 255, 255), borde=3)
    d.ellipse((x - 26, 640, x + 26, 656), fill=(10, 10, 12, 255)); b = 7 * abs(math.sin(t * 9)); d.polygon([(x - 24, 648 - b), (x + 24, 648 - b), (x + 15, 598 - b), (x - 15, 598 - b)], fill=(54, 96, 176, 255), outline=NEGRO + (255,)); d.ellipse((x - 17, 568 - b, x + 17, 602 - b), fill=(240, 200, 160, 255), outline=NEGRO + (255,), width=4)
    if 0 <= act < len(notas) and notas[act]:
        s = notas[act]; no = s.startswith("NO"); _banda(d, 12, 676, W - 13, H - 13); _tx(d, W / 2, 712, s, _aj(44, s, W - 160), ROJO_C if no else VERDE_C, borde=4)
    _pega(img, L, xy, a)


# ------------------------------------------------------------------ 8. el libro que viaja por el mapa
def libro(img, t, mapa=None, recorte=(.2, .27, .9, .801), paradas=(), iconos=(None, None), cambia=1, marcas=(), dur=20.0, xy=(960, 540), titulo=""):
    """paradas = [(nombre, sub, fx, fy)] en fracciones del mapa completo; en la parada `cambia` el libro pasa del ícono 0 al 1"""
    a = A.env(t, dur, .35, .35)
    if a <= 0: return
    W, H = 1700, 860; x0, y0, x1, y1 = recorte; L = _mapa(mapa, recorte, W, H).copy(); d = ImageDraw.Draw(L)
    Q = [((fx - x0) / (x1 - x0) * W, (fy - y0) / (y1 - y0) * H) for _, _, fx, fy in paradas]; M = [_m(marcas, i, 1 + 4 * i) for i in range(len(Q))]; pos = Q[0]
    for i in range(1, len(Q)):
        u = A.suave((t - M[i] + 1.5) / 1.5); (ax, ay), (bx, by) = Q[i - 1], Q[i]; C = ((ax + bx) / 2, min(ay, by) - 150); N = 46
        pt = lambda s: ((1 - s) ** 2 * ax + 2 * s * (1 - s) * C[0] + s * s * bx, (1 - s) ** 2 * ay + 2 * s * (1 - s) * C[1] + s * s * by)
        for j in range(int(N * u)):
            if j % 2 == 0: (p, q), (r, s) = pt(j / N), pt((j + 1) / N); d.line((p, q, r, s), fill=(24, 12, 6, 255), width=15); d.line((p, q, r, s), fill=(222, 50, 34, 255), width=8)
        if u > 0: pos = pt(u)
    for i, (s, sb, _, _) in enumerate(paradas):
        k = A.rebote((t - M[i]) / .35)
        if t < M[i]: continue
        x, y = Q[i]; d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=(178, 30, 24, 255), outline=(255, 236, 190, 255), width=6); _tx(d, x, y, str(i + 1), A.fuente("cinzel", 32, "Black"), (255, 255, 255), borde=3)
        f = _aj(40, s, 520); w = max(A.texto_ancho(f, s), A.texto_ancho(A.fuente("friz", 28), sb)) + 46; q = _lz(w, 106); z = ImageDraw.Draw(q); z.rounded_rectangle((0, 0, w - 1, 105), 12, fill=(16, 14, 20, 250), outline=ORO + (255,), width=5); _tx(z, w / 2, 36, s, f, CREMA, borde=4); _tx(z, w / 2, 79, sb, A.fuente("friz", 28), ORO_C, borde=3)
        A.pegar(L, q, min(max(x, w / 2 + 20), W - w / 2 - 20), min(y + 100, H - 70), escala=max(.05, k), centro=True); d = ImageDraw.Draw(L)
    c = A.suave((t - M[cambia] - .8) / .7) if len(M) > cambia else 0; s = 150 + 50 * math.sin(c * math.pi); x, y = pos[0], pos[1] - 118 + 8 * math.sin(t * 2.4)
    L.alpha_composite(_luz(W, H, x, y, 190, AZUL if c > .5 else MORADO, .75)); q = _hueco(iconos[0], int(s), MORADO)
    if c > 0 and iconos[1] is not None: q = Image.blend(q, _tinte(_hueco(iconos[1], int(s), AZUL)), c)
    A.pegar(L, q, x, y, centro=True); d = ImageDraw.Draw(L)
    if titulo: f = _aj(44, titulo, W - 300); w = A.texto_ancho(f, titulo) / 2 + 34; d.rounded_rectangle((W / 2 - w, 16, W / 2 + w, 86), 12, fill=(16, 14, 20, 250), outline=ORO + (255,), width=5); _tx(d, W / 2, 50, titulo, f, ORO_C, borde=4)
    _marco(L, (0, 0, W - 1, H - 1), ORO, 9); _pega(img, L, xy, a)


def _tinte(im):
    """azul arcano sobre el mismo libro"""
    g = im.convert("L"); return Image.merge("RGBA", [g.point(lambda v: int(v * .55)), g.point(lambda v: min(255, int(v * 1.05 + 14))), g.point(lambda v: min(255, int(v * 1.5 + 46))), im.getchannel("A")])


@functools.lru_cache(maxsize=6)
def _mapa(ruta, rec, w, h):
    im = Image.open(ruta).convert("RGBA"); return im.crop(tuple(int(v * s) for v, s in zip(rec, (im.width, im.height) * 2))).resize((w, h), Image.LANCZOS)


# ------------------------------------------------------------------ 9. lo que puede soltar
def repisa(img, t, piezas=(), titulo="", marcas=(), dur=9.0, xy=(960, 560)):
    """piezas = [(ícono, línea 1, línea 2)], una por marca: caen sobre la repisa"""
    a = A.env(t, dur, .28, .3)
    if a <= 0: return
    n = len(piezas); W, H = 210 + 440 * n, 600; L = _lz(W, H); d = ImageDraw.Draw(L); paso = 440; L.paste(_panel(W, 78, 29), (0, 312)); L.paste(piedra(W - 120, 40, 30, 40, (40, 38, 46)), (60, 390))
    for i, (ic, s, sb) in enumerate(piezas):
        t0 = _m(marcas, i, .4 + 1.5 * i)
        if t < t0: continue
        k = A.clamp((t - t0) / .28); x = 105 + paso * (i + .5); y = 196 - 230 * (1 - k * k); g = 7 * math.exp(-6 * (t - t0 - .28)) * math.sin((t - t0) * 30) if k >= 1 else 8
        L.alpha_composite(_luz(W, H, x, 200, 190, (255, 200, 90), .45 * k)); A.pegar(L, _hueco(ic, 220, AZUL).rotate(g, expand=True, resample=Image.BICUBIC), x, y, alfa=k, centro=True); d = ImageDraw.Draw(L)
        e = A.clamp((t - t0 - .25) / .2)
        if e > 0: q = _lz(420, 150); z = ImageDraw.Draw(q); z.rounded_rectangle((0, 0, 419, 149), 12, fill=(16, 14, 20, 246), outline=ORO + (255,), width=4); _tx(z, 210, 50, s, _aj(38, s, 390), CREMA, borde=4); _tx(z, 210, 105, sb, _aj(30, sb, 390, "Bold", 20), VERDE_C, borde=3); A.pegar(L, q, x, 512, alfa=e, centro=True); d = ImageDraw.Draw(L)
    if titulo: F = _lz(W, H + 84); F.alpha_composite(L, (0, 84)); d = ImageDraw.Draw(F); f = _aj(44, titulo, W - 120); w = A.texto_ancho(f, titulo) / 2 + 34; d.rounded_rectangle((W / 2 - w, 4, W / 2 + w, 72), 12, fill=(16, 14, 20, 250), outline=ORO + (255,), width=5); _tx(d, W / 2, 37, titulo, f, ORO_C, borde=4); L = F
    _pega(img, L, xy, a)


# ------------------------------------------------------------------ 10. las seis estatuas en su orden
def estatuas(img, t, orden=("SUR", "NORTE", "SUROESTE", "SURESTE", "NOROESTE", "NORESTE"), marcas=(), dur=10.0, xy=(960, 540), titulo="EL ORDEN"):
    a = A.env(t, dur, .28, .3)
    if a <= 0: return
    W, H = 1500, 840; L = _panel(W, H, 37, tono=(44, 56, 52)).copy(); d = ImageDraw.Draw(L); cx, cy, R = 440, 420, 280; C = dict(SUR=90, NORTE=270, SUROESTE=145, SURESTE=35, NOROESTE=215, NORESTE=325)
    d.ellipse((cx - R - 80, cy - R - 80, cx + R + 80, cy + R + 80), fill=(70, 78, 70, 255), outline=NEGRO + (255,), width=8); d.ellipse((cx - R + 64, cy - R + 64, cx + R - 64, cy + R - 64), fill=(14, 40, 34, 255), outline=(150, 130, 80, 255), width=8)
    for r in (60, 110, 160): q = r + 12 * math.sin(t * 2 + r); d.ellipse((cx - q, cy - q, cx + q, cy + q), outline=(40, 110, 86, 255), width=4)
    _tx(d, cx, cy, "FOSO", A.fuente("cinzel", 46, "Black"), (150, 214, 180), borde=4)
    for i, s in enumerate(orden):
        on = t >= _m(marcas, i, .5 + .4 * i); u = math.radians(C[s]); x, y = cx + R * math.cos(u), cy + R * math.sin(u)
        if on: L.alpha_composite(_luz(W, H, x, y, 120, (90, 255, 120), .7)); d = ImageDraw.Draw(L)
        d.ellipse((x - 48, y - 48, x + 48, y + 48), fill=(40, 46, 44, 255) if not on else (22, 104, 44, 255), outline=(ORO_C if on else HIERRO) + (255,), width=7)
        if on: _tx(d, x, y - 2, str(i + 1), A.fuente("cinzel", 56, "Black"), (255, 255, 255), borde=5)
        else: d.line([(x - 16, y + 22), (x + 12, y + 10), (x - 12, y - 4), (x + 12, y - 20)], fill=HIERRO_C + (255,), width=9, joint="curve")
        yy = 196 + i * 102; d.rounded_rectangle((890, yy - 42, W - 60, yy + 42), 12, fill=(16, 14, 20, 250), outline=(ORO if on else HIERRO) + (255,), width=5)
        if on: _tx(d, 944, yy, str(i + 1), A.fuente("cinzel", 50, "Black"), VERDE_C, borde=4); _tx(d, 1000, yy, s, _aj(48, s, 410), CREMA, "lm", 4)
    _tx(d, 1165, 88, titulo, _aj(54, titulo, 520), ORO_C, borde=5); _pega(img, L, xy, a)


# ------------------------------------------------------------------ 11. listón con objeto colgando
def etiqueta(img, t, icono=None, texto="", dur=3.6, xy=(470, 880), color=None, tam=1.0):
    a = A.env(t, dur, .14, .28)
    if a <= 0: return
    f = _aj(int(54 * tam), texto, 1060, minimo=34); w = A.texto_ancho(f, texto) + (190 if icono is not None else 84); k = A.suave(t / .3); L = _lz(w, 200); ww = max(60, int(w * k))
    b = piedra(w, 88, 51, 88, color or (50, 52, 62), False).copy(); _marco(b, (0, 0, w - 1, 87), ORO, 5); z = ImageDraw.Draw(b)
    for x in (18, w - 19): z.ellipse((x - 7, 37, x + 7, 51), fill=ORO_C + (255,), outline=NEGRO + (255,), width=2)
    _tx(z, (w + (116 if icono is not None else 0)) / 2, 43, texto, f, CREMA, borde=4); L.paste(b.crop((0, 0, ww, 88)), (0, 50))
    if icono is not None: g = 15 * math.exp(-2.6 * t) * math.cos(t * 9); A.pegar(L, _hueco(icono, 128).rotate(g, expand=True, resample=Image.BICUBIC), 84, 94, centro=True)
    _pega(img, L, (min(max(xy[0], w / 2 + 40), 1880 - w / 2), xy[1]), a)


if __name__ == "__main__":
    import os
    R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "videos"); P = os.path.join(R, "wow_mazmorras_secretos", "pegatinas"); AZ = os.path.join(R, "_kit_atlas3d", "mapas", "zonas4k", "argenteos.jpg")
    p = lambda s: os.path.join(P, s + ".png") if os.path.exists(os.path.join(P, s + ".png")) else None
    K = [("porton", porton, dict(n=19, nombre="Cuevas de los Lamentos", sub="Los Baldíos 46, 36 · niveles 15 a 24", icono=p("fragmento_r")), 3), ("porton sube", porton, dict(n=5, nombre="Stratholme", sub="Tierras de la Peste del Este 26, 10", icono=p("baron")), .62),
         ("muro", muro, dict(foto=p("ribalimpia"), nombre="Alto inquisidor Ribalimpia", sub="jefe oculto de la Catedral", marcas=(1, 1.5)), 3.4), ("muro abre", muro, dict(foto=p("ribalimpia"), marcas=(1, 1.5)), 1.95), ("retrato", muro, dict(foto=p("llave_arca"), oleo=p("doomgrip"), gatillo="retrato", nombre="Trae la llave del arca grande", marcas=(1, 2)), 2.3),
         ("doce", doce, dict(llave=p("llave_arca"), premio=p("corazon"), estatua=p("constructo"), nombre="El corazón de la montaña", marcas=(.5, 2, 5, 8)), 2.7), ("doce fin", doce, dict(llave=p("llave_arca"), premio=p("corazon"), estatua=p("constructo"), nombre="El corazón de la montaña", marcas=(.5, 2, 5, 8)), 9.5),
         ("planta come", planta, dict(carne=p("carne"), vaina=p("vaina"), premios=((None, "HIERBAS"), (p("retono"), "UNA MASCOTA"))), 1.7), ("planta", planta, dict(carne=p("carne"), vaina=p("vaina"), premios=((None, "HIERBAS DE NIVEL ALTO"), (p("retono"), "CON SUERTE, UNA MASCOTA"))), 11),
         ("copias", copias, dict(foto=p("jandice"), nombre="Jandice"), 6), ("junta", junta, dict(a_=(p("cabeza_abominable"), "Una cabeza"), b=(p("faranell"), "Un cuerpo"), fruto=(p("garithos"), "Othmar Garithos"), sub="gran mariscal, Warcraft III"), 2.2), ("junta fin", junta, dict(a_=(p("cabeza_abominable"), "x"), b=(p("faranell"), "y"), fruto=(p("garithos"), "Othmar Garithos"), sub="gran mariscal, Warcraft III"), 5),
         ("pasillo", pasillo, dict(salas=("El interrogador", "La prisión", "Mampostero Connery"), pasos=(0, 2, 0, 2), notas=("NO LO MATES TODAVÍA", "HABLA CON ÉL", "AHORA SÍ: LA LLAVE", "LIBRE"), marcas=(1, 3, 5, 7), titulo="ALCAZ, EN ORDEN"), 5.5),
         ("libro", libro, dict(mapa=AZ, paradas=(("Castillo de Colmillo Oscuro", "44, 68", .445, .68), ("Molino Ámbar", "63, 64", .634, .643), ("Cloacas de Dalaran", "69, 46", .693, .456)), iconos=(p("tomo"), p("tomo_dalaran")), marcas=(.5, 3, 6)), 8),
         ("repisa", repisa, dict(piezas=((p("escudo_lyn"), "Un escudo", "nivel 28"), (p("guantes_lyn"), "Guantes de cuero", "+9 de agilidad"), (p("daga_lyn"), "Una daga", "para hechizos")), titulo="LO QUE PUEDE SOLTAR LYN"), 6),
         ("estatuas", estatuas, {}, 2.3), ("etiqueta", etiqueta, dict(icono=p("llave_krol"), texto="TU LLAVE, TU ATAJO", xy=(960, 540)), 1.6)]
    C = 3; H = Image.new("RGB", (C * 640, (len(K) + C - 1) // C * 382), (30, 30, 30)); q = ImageDraw.Draw(H)
    for i, (s, f, k, t) in enumerate(K):
        im = Image.new("RGBA", (1920, 1080), (96, 116, 104, 255)); f(im, t, **k); H.paste(im.convert("RGB").resize((640, 360), Image.LANCZOS), (i % C * 640, i // C * 382 + 20)); q.text((i % C * 640 + 4, i // C * 382 + 4), s, fill="yellow")
    H.save(os.path.join(R, "_kit_mazmorras.jpg"), quality=88); print("ok", len(K))
