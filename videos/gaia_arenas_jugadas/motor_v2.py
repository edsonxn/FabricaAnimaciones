# -*- coding: utf-8 -*-
"""Piezas de dibujo del montaje horizontal (V2): recorte del juego, telestrador, lupa de marcos, barra gigante de vida,
tarjetas, rondas y conversión video⇄3D. Trabaja en BGR (numpy); los letreros se hacen una vez en PIL y se guardan en caché."""
import math, os, sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
import mg_tes as T  # noqa: E402

W, H = 1920, 1080
CX0, CY0, CW, CH = 57.0, 0.0, 1754.0, 986.6          # recorte 16:9 del cuadro del juego: sin barras negras ni última fila de botones
FRIZ = "E:/FabricaAnimaciones/wowexport/fonts/frizqt__.ttf"
ICO = os.path.join(AQUI, "atlas", "iconos")
VERDE, ROJO, ORO, BLANCO, GRIS = (70, 230, 105), (255, 64, 52), (255, 206, 84), (255, 255, 255), (200, 200, 205)
FONDO = (10, 11, 14)


def bgr(c):
    return (int(c[2]), int(c[1]), int(c[0]))


def suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def pop(dt, dur=0.30):
    if dt <= 0:
        return 0.0
    u = dt / dur
    return 1.0 if u >= 1.8 else max(0.0, 1 - math.exp(-5 * u) * math.cos(8 * u))


def fnt(tam, friz=False):
    return ImageFont.truetype(FRIZ, tam) if friz else T.fuente("Bold Condensed", tam)


CACHE = {}


def cc(k, fn):
    if k not in CACHE:
        CACHE[k] = fn()
    return CACHE[k]


def _np(im):
    """PIL RGBA → (bgr float, alfa float) premultiplicable."""
    a = np.asarray(im.convert("RGBA"))
    return a[:, :, 2::-1].copy(), a[:, :, 3].copy()


def pega(img, par, cx, cy, escala=1.0, alfa=1.0):
    """Pega un letrero (de _np) centrado en (cx, cy)."""
    if escala <= 0.02 or alfa <= 0.01:
        return
    c, a = par
    if abs(escala - 1) > 2e-3:
        n = (max(1, int(c.shape[1] * escala)), max(1, int(c.shape[0] * escala)))
        it = cv2.INTER_AREA if escala < 1 else cv2.INTER_LINEAR
        c, a = cv2.resize(c, n, interpolation=it), cv2.resize(a, n, interpolation=it)
    h, w = a.shape
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(img.shape[1], x0 + w), min(img.shape[0], y0 + h)
    if X1 <= X0 or Y1 <= Y0:
        return
    cs, al = c[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0], a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0].astype(np.float32)[..., None] * (alfa / 255.0)
    reg = img[Y0:Y1, X0:X1]
    reg[:] = (reg * (1 - al) + cs * al).astype(np.uint8)


# ---------------------------------------------------------------- letreros (PIL, en caché)
def _ancho(s, f):
    return ImageDraw.Draw(Image.new("RGBA", (4, 4))).textlength(s, font=f)


def icono(nombre, tam, color, gris=False):
    def f():
        ruta = next(p for p in (os.path.join(ICO, nombre + "_x4.jpg"), os.path.join(ICO, nombre + ".jpg")) if os.path.exists(p))
        S = 2
        im = Image.open(ruta).convert("L" if gris else "RGB").convert("RGB")
        m = int(min(im.size) * 0.06)
        im = im.crop((m, m, im.size[0] - m, im.size[1] - m)).resize((tam * S, tam * S), Image.LANCZOS)
        out = Image.new("RGBA", ((tam + 12) * S, (tam + 12) * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(out)
        d.rounded_rectangle([0, 0, out.size[0] - 1, out.size[1] - 1], 16 * S, fill=(0, 0, 0, 255))
        d.rounded_rectangle([2 * S, 2 * S, out.size[0] - 1 - 2 * S, out.size[1] - 1 - 2 * S], 14 * S, fill=color + (255,))
        mk = Image.new("L", im.size, 0)
        ImageDraw.Draw(mk).rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], 10 * S, fill=255)
        out.paste(im, (6 * S, 6 * S), mk)
        return _np(out.resize((tam + 12, tam + 12), Image.LANCZOS))
    return cc(("ico", nombre, tam, color, gris), f)


def emoji(ch, tam):
    def f():
        fe = ImageFont.truetype("C:/Windows/Fonts/seguiemj.ttf", 109)
        im = Image.new("RGBA", (220, 220), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((110, 110), ch, font=fe, embedded_color=True, anchor="mm")
        im = im.crop(im.getbbox())
        s = tam / max(im.size)
        return _np(im.resize((int(im.size[0] * s), int(im.size[1] * s)), Image.LANCZOS))
    return cc(("emo", ch, tam), f)


def grande(s, tam=110, color=BLANCO, giro=-2.0, ancho=1500):
    def f():
        t, st = tam, max(6, tam // 11)
        while _ancho(s, fnt(t)) > ancho and t > 40:
            t -= 4
        w = int(_ancho(s, fnt(t))) + 2 * st + 24
        im = Image.new("RGBA", (w, t + 2 * st + 34), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.text((w / 2 + 4, im.size[1] / 2 + 6), s, font=fnt(t), fill=(0, 0, 0, 190), anchor="mm", stroke_width=st, stroke_fill=(0, 0, 0, 190))
        d.text((w / 2, im.size[1] / 2), s, font=fnt(t), fill=color + (255,), anchor="mm", stroke_width=st, stroke_fill=(0, 0, 0, 255))
        return _np(im.rotate(giro, resample=Image.BICUBIC, expand=True) if giro else im)
    return cc(("gr", s, tam, color, giro, ancho), f)


def pildora(s, color, tam=46):
    def f():
        w = int(_ancho(s, fnt(tam))) + 48
        im = Image.new("RGBA", (w + 10, tam + 38), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([4, 4, w + 5, tam + 33], 15, fill=FONDO + (245,), outline=color + (255,), width=5)
        d.text((w / 2 + 5, tam / 2 + 18), s, font=fnt(tam), fill=BLANCO + (255,), anchor="mm")
        return _np(im)
    return cc(("pil", s, color, tam), f)


def placa_titulo(num, titulo, sub, color):
    """Placa de abajo a la izquierda (tapa el chat del juego)."""
    def f():
        w, h = 640, 150
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, w - 1, h - 1], 20, fill=FONDO + (250,), outline=color + (255,), width=5)
        x = 32
        if num:
            d.text((x, h / 2), num, font=fnt(118), fill=ORO + (255,), anchor="lm")
            x += int(_ancho(num, fnt(118))) + 26
        t = 62
        while _ancho(titulo, fnt(t)) > w - x - 26 and t > 30:
            t -= 2
        d.text((x, 56), titulo, font=fnt(t), fill=BLANCO + (255,), anchor="lm")
        t = 27
        while _ancho(sub, fnt(t, True)) > w - x - 26 and t > 16:
            t -= 1
        d.text((x, 110), sub, font=fnt(t, True), fill=GRIS + (255,), anchor="lm")
        return _np(im)
    return cc(("tit", num, titulo, sub), f)


def tarjeta(ico, titulo, lineas, color):
    """Tarjeta de diccionario: ícono real del juego + qué es, en una frase corta."""
    def f():
        w, h = 760, 108 + 52 * len(lineas) + 34
        h = max(h, 214)
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, w - 1, h - 1], 24, fill=FONDO + (250,), outline=color + (255,), width=6)
        c, a = icono(ico, 150, color)
        ic = Image.fromarray(np.dstack([c[:, :, ::-1], a]), "RGBA")
        im.alpha_composite(ic, (26, (h - ic.size[1]) // 2))
        t = 66
        while _ancho(titulo, fnt(t)) > w - 250 and t > 34:
            t -= 2
        d.text((214, 58), titulo, font=fnt(t), fill=color + (255,), anchor="lm")
        for i, l in enumerate(lineas):
            d.text((214, 118 + 52 * i), l, font=fnt(42), fill=BLANCO + (255,), anchor="lm")
        return _np(im)
    return cc(("tar", ico, titulo, tuple(lineas)), f)


# ---------------------------------------------------------------- cámara y telestrador
def vista(cx, cy, z):
    w, h = CW / z, CH / z
    x0 = float(np.clip(cx - w / 2, CX0, CX0 + CW - w))
    y0 = float(np.clip(cy - h / 2, CY0, CY0 + CH - h))
    return x0, y0, w, h


def recorta(fr, v):
    """Vista (coordenadas 1920×1080) → 1920×1080, con precisión de subpíxel (sin temblor en los acercamientos)."""
    x0, y0, w, h = v
    e = fr.shape[1] / 1920.0
    k = W / (w * e)
    M = np.array([[k, 0, -x0 * e * k], [0, k, -y0 * e * k]], np.float32)
    im = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_AREA if k < 0.9 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    if k > 1.35:
        im = cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 1.6), -0.35, 0)
    return im


def pt(v, x, y):
    return (x - v[0]) * W / v[2], (y - v[1]) * H / v[3]


_YY, _XX = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)


def foco(img, X, Y, R, a):
    """Oscurece todo menos el círculo (a = 0..1)."""
    d = np.sqrt((_XX * 4 - X) ** 2 + (_YY * 4 - Y) ** 2)
    m = np.clip((d - R) / (R * 0.35 + 30), 0, 1) * 0.68 * a
    m = cv2.resize(1 - m, (W, H), interpolation=cv2.INTER_LINEAR)
    img[:] = (img * m[..., None]).astype(np.uint8)


def anillo(img, X, Y, R, color, dt, t):
    r = R * (1.5 - 0.5 * suave(dt / 0.25)) * (1 + 0.03 * math.sin(t * 8))
    if dt <= 0:
        return
    cv2.circle(img, (int(X), int(Y)), int(r), (0, 0, 0), 13, cv2.LINE_AA)
    cv2.circle(img, (int(X), int(Y)), int(r), bgr(color), 7, cv2.LINE_AA)


def flecha(img, p0, p1, color, dt, curva=0.22, grosor=15, dur=0.35):
    """Flecha curva que se dibuja sola de p0 a p1, con contorno negro."""
    u = suave(dt / dur)
    if u <= 0.02:
        return
    p0, p1 = np.array(p0, float), np.array(p1, float)
    n = np.array([-(p1 - p0)[1], (p1 - p0)[0]])
    c = (p0 + p1) / 2 + n * curva
    s = np.linspace(0, u, 40)[:, None]
    P = (1 - s) ** 2 * p0 + 2 * s * (1 - s) * c + s ** 2 * p1
    q = P[-1]
    v = P[-1] - P[-4]
    v = v / (np.linalg.norm(v) + 1e-6)
    m = np.array([-v[1], v[0]])
    L = grosor * 3.4
    base = q - v * L
    cuerpo = np.vstack([P[np.linalg.norm(P - q, axis=1) > L * 0.75], base[None]]).astype(np.int32)
    punta = np.array([q, base + m * L * 0.62, base - m * L * 0.62]).astype(np.int32)
    for col, ex in ((0, 0, 0), 10), (bgr(color), 0):
        if len(cuerpo) > 1:
            cv2.polylines(img, [cuerpo], False, col, grosor + ex, cv2.LINE_AA)
        if ex:
            cv2.polylines(img, [punta], True, col, ex, cv2.LINE_AA)
        cv2.fillPoly(img, [punta], col, cv2.LINE_AA)


def lupa(img, fr, v, src, dst, ancho, color, dt, fin):
    """LUPA DE MARCO: el marco real del juego sale volando de su sitio y se agranda (en vivo, no foto)."""
    u = suave(dt / 0.35) * suave(fin / 0.25)
    if u <= 0.02:
        return None
    x0, y0, x1, y1 = src
    a = pt(v, (x0 + x1) / 2, (y0 + y1) / 2)
    w0 = (x1 - x0) * W / v[2]
    w = w0 + (ancho - w0) * u
    h = w * (y1 - y0) / (x1 - x0)
    cx, cy = a[0] + (dst[0] - a[0]) * u, a[1] + (dst[1] - a[1]) * u
    X0, Y0, X1, Y1 = int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2)
    # guías desde el marco original
    for sx in (-1, 1):
        q0 = (int(a[0] + sx * w0 / 2), int(a[1]))
        cv2.line(img, q0, (int(cx + sx * w / 2), int(cy)), (0, 0, 0), 7, cv2.LINE_AA)
        cv2.line(img, q0, (int(cx + sx * w / 2), int(cy)), bgr(color), 3, cv2.LINE_AA)
    cv2.rectangle(img, (X0 - 12, Y0 - 12), (X1 + 12, Y1 + 12), (0, 0, 0), -1, cv2.LINE_AA)
    cv2.rectangle(img, (X0 - 8, Y0 - 8), (X1 + 8, Y1 + 8), bgr(color), 6, cv2.LINE_AA)
    crop = fr[int(y0):int(y1), int(x0):int(x1)]
    big = cv2.resize(crop, (max(2, X1 - X0), max(2, Y1 - Y0)), interpolation=cv2.INTER_CUBIC)
    big = cv2.addWeighted(big, 1.5, cv2.GaussianBlur(big, (0, 0), 2.2), -0.5, 0)
    xa, ya, xb, yb = max(0, X0), max(0, Y0), min(W, X0 + big.shape[1]), min(H, Y0 + big.shape[0])
    if xb > xa and yb > ya:
        img[ya:yb, xa:xb] = big[ya - Y0:yb - Y0, xa - X0:xb - X0]
    return lambda px, py: (X0 + (px - x0) * (X1 - X0) / (x1 - x0), Y0 + (py - y0) * (Y1 - Y0) / (y1 - y0))


def vida_en(datos, s):
    """Valor escalonado (como lo pinta el juego) con 0,12 s de bajada, y el rastro (valor de hace 0,5 s)."""
    ts, vs = np.array([d[0] for d in datos], float), np.array([d[1] for d in datos], float)

    def val(q):
        i = int(np.searchsorted(ts, q, "right")) - 1
        if i < 0:
            return vs[0]
        if i == 0:
            return vs[0]
        return vs[i - 1] + (vs[i] - vs[i - 1]) * suave((q - ts[i]) / 0.12)
    return val(s), max(val(s), val(s - 0.45))


def barra(img, nombre, ico, color, datos, tope, s, dt, fin, t, boton=None, y=182):
    """BARRA GIGANTE con la vida REAL leída del marco; `boton` = (estado, texto) del trinket en ese segundo."""
    u = pop(dt, 0.3) * suave(fin / 0.2)
    if u <= 0.02:
        return
    v, r = vida_en(datos, s)
    p, pr = v / tope, r / tope
    w, h, cx = 900, 74, W / 2 - (70 if boton else 0)
    y = int(y - 260 * (1 - min(1, u)))
    x0 = int(cx - w / 2 + 60)
    x1 = x0 + w - 120
    peligro = 0 < p < 0.35
    cv2.rectangle(img, (x0 - 130, y - 78), (x1 + 175, y + 58), FONDO[::-1], -1, cv2.LINE_AA)
    cv2.rectangle(img, (x0 - 130, y - 78), (x1 + 175, y + 58), bgr(color), 5, cv2.LINE_AA)
    pega(img, icono(ico, 100, color), x0 - 66, y - 10)
    c, a = cc(("nb", nombre), lambda: _np(_linea(nombre, 42, BLANCO)))
    pega(img, (c, a), x0 + c.shape[1] / 2 - 4, y - 50)
    cv2.rectangle(img, (x0, y - 24), (x1, y + h - 32), (38, 38, 44), -1)
    ww = x1 - x0
    if pr > p:
        cv2.rectangle(img, (x0, y - 24), (x0 + int(ww * pr), y + h - 32), (235, 235, 245), -1)
    if p > 0.002:
        base = np.array(ROJO if peligro else color, float)
        if peligro:
            base = base * (0.82 + 0.18 * math.sin(t * 16))
        cv2.rectangle(img, (x0, y - 24), (x0 + int(ww * p), y + h - 32), bgr(base), -1)
        cv2.rectangle(img, (x0, y - 24), (x0 + int(ww * p), y - 12), bgr(np.minimum(255, base * 1.0 + 45)), -1)
    cv2.rectangle(img, (x0, y - 24), (x1, y + h - 32), (0, 0, 0), 4, cv2.LINE_AA)
    if p <= 0.002:
        pega(img, emoji("💀", 100), x1 + 88, y - 10, escala=1 + 0.05 * math.sin(t * 9))
    else:
        txt = "%d %%" % max(1, round(p * 100))
        pega(img, cc(("pc", txt, peligro), lambda: _np(_linea(txt, 74, ROJO if peligro else BLANCO))), x1 + 88, y - 10)
    if boton:
        est, tx = boton
        bx = x1 + 175 + 82
        cv2.rectangle(img, (bx - 72, y - 78), (bx + 72, y + 58), FONDO[::-1], -1, cv2.LINE_AA)
        cv2.rectangle(img, (bx - 72, y - 78), (bx + 72, y + 58), bgr(ORO if est else (120, 120, 125)), 5, cv2.LINE_AA)
        pega(img, icono("w_inv_jewelry_trinketpvp_01", 76, ORO if est else (120, 120, 125), gris=not est), bx, y - 28)
        pega(img, cc(("bt", tx, est), lambda: _np(_linea(tx, 30, ORO if est else ROJO))), bx, y + 38)


def _linea(s, tam, color):
    w = int(_ancho(s, fnt(tam))) + 16
    im = Image.new("RGBA", (w, tam + 18), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((w / 2, im.size[1] / 2), s, font=fnt(tam), fill=color + (255,), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 255))
    return im


def rondas(img, filas, dt, resultado, x=W / 2, y=560, paso=0.16):
    """Las seis rondas: los dos compañeros de cada una (ícono de clase) y, si `resultado`, si se ganó o se perdió."""
    n, an, al = len(filas), 262, 330
    for i, (c1, c2, gano) in enumerate(filas):
        e = pop(dt - paso * i, 0.3)
        if e <= 0.02:
            continue

        def f(i=i, c1=c1, c2=c2, gano=gano):
            col = (VERDE if gano else ROJO) if resultado else (120, 122, 130)
            im = Image.new("RGBA", (an, al), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            d.rounded_rectangle([2, 2, an - 3, al - 3], 22, fill=FONDO + (250,), outline=col + (255,), width=6)
            d.text((an / 2, 42), "RONDA %d" % (i + 1), font=fnt(44), fill=BLANCO + (255,), anchor="mm")
            for k, ic in enumerate((c1, c2)):
                c, a = icono(ic, 92, VERDE)
                im.alpha_composite(Image.fromarray(np.dstack([c[:, :, ::-1], a]), "RGBA"), (22 + k * 114, 82))
            if resultado:
                d.text((an / 2, 256), "GANADA" if gano else "PERDIDA", font=fnt(54), fill=col + (255,), anchor="mm")
            else:
                d.text((an / 2, 238), "GAIA +", font=fnt(38), fill=VERDE + (255,), anchor="mm")
                d.text((an / 2, 284), "OTROS DOS", font=fnt(38), fill=BLANCO + (255,), anchor="mm")
            return _np(im)
        pega(img, cc(("rd", i, resultado), f), x + (i - (n - 1) / 2) * (an + 22), y, escala=min(e, 1.12))


def convertir(win_v, win3, p, color=ORO):
    """Conversión video⇄3D: una línea de luz recorre el cuadro y deja la arena 3D detrás; bordes en alambre junto a la línea."""
    if p >= 0.999:
        return win3
    if p <= 0.001:
        return win_v
    yl = int(p * (H + 200) - 100)
    gv = cv2.cvtColor(cv2.cvtColor(win_v, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    win = cv2.addWeighted(win_v, 1 - 0.6 * p, gv, 0.6 * p, 0)
    if yl > 0:
        win[:min(yl, H)] = win3[:min(yl, H)]
    a, b = max(0, yl - 90), min(H, yl + 90)
    if b > a:
        ed = cv2.dilate(cv2.Canny(cv2.cvtColor(win_v[a:b], cv2.COLOR_BGR2GRAY), 60, 160), np.ones((2, 2), np.uint8))
        peso = (1 - np.abs(np.arange(a, b) - yl) / 90.0)[:, None, None]
        capa = np.zeros((b - a, W, 3), np.float32)
        capa[ed > 0] = bgr(color)
        brillo = np.exp(-((np.arange(a, b) - yl) / 14.0) ** 2)[:, None, None] * np.array(bgr(color), np.float32) * 1.3
        win[a:b] = np.clip(win[a:b] + capa * peso * 0.9 + brillo, 0, 255).astype(np.uint8)
    return win
