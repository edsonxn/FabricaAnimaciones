# -*- coding: utf-8 -*-
"""Kit FARMEO (24-dic-2026, `wow_oro_1_30`, §R48: animaciones NUEVAS de Crónicas de Warcraft para guías de oro).
Firma de mg_atlas / mg_viaje: pieza(img, t, ..., marcas=(), dur=) sobre un lienzo RGBA 1920x1080; t y marcas RELATIVOS a la pieza.
  letrero(n, nombre, nivel, faccion, icono)   tabla de madera colgada de cadenas: cae, se balancea y trae la regla de niveles 1-30
  circuito(puntos, por_vuelta, total)         dos puntos y un minero que va y viene; cada veta se apaga al picarla y reaparece
  sobre(encargo, paga)                        sobre lacrado: marca 0 rompe el lacre y sale el pedido; marca 1 estampa la paga
  carrera(filas)                              carriles por sitio con una moneda que rueda hasta su oro por hora (una marca por fila)
  derrite(icono, nombre, de, a)               columna de monedas que se desmorona cuando baja el precio (marca 0)
  multiplica(izq, der, veces)                 una moneda del vendedor contra la rejilla de la subasta (marca 0)
  frascos(meta, frascos)                      frascos que se llenan a su ritmo hasta la meta mientras corre el mismo reloj
  subasta(icono, nombre, precios)             etiqueta de cartón colgada de un clavo: objeto y precio por facción (una marca por precio)
  regla(tramos)                               regla de niveles 1-30: cada farmeo cae en su tramo (una marca por tramo)
Cero cifras inventadas: solo las que dice el guion. Prueba: python nucleo/mg_farmeo.py → videos/_kit_farmeo.jpg (hoja)."""
import math

import numpy as np
from PIL import Image, ImageDraw

import mg_atlas as A
import mg_oro as O

ORO, ORO_C = A.ORO, A.ORO_C
CREMA, TINTA = (244, 234, 208), (58, 34, 18)
AZUL_A, ROJO_H, MORADO = (28, 84, 176), (168, 28, 22), (108, 52, 142)
FACCION = {"alianza": ("ALIANZA", AZUL_A), "horda": ("HORDA", ROJO_H), "ambas": ("LAS DOS FACCIONES", MORADO)}


def _m(marcas, i, d):
    return marcas[i] if len(marcas) > i else d


def _aj(tam, s, ancho, peso="Black", minimo=22):
    f = A.fuente("cinzel", tam, peso)
    while A.texto_ancho(f, s) > ancho and tam > minimo:
        tam -= 2
        f = A.fuente("cinzel", tam, peso)
    return f


def _tx(d, x, y, s, f, col=CREMA, ancla="mm", borde=3, cb=(14, 8, 4)):
    d.text((x, y), s, font=f, fill=tuple(col) + (255,), anchor=ancla, stroke_width=borde, stroke_fill=tuple(cb) + (255,))


_mad = {}


def madera(w, h, semilla=5):
    """tabla de madera oscura con veta, nudos y canto claro."""
    k = (w, h, semilla)
    if k not in _mad:
        import cv2
        r = np.random.default_rng(semilla)
        v = cv2.GaussianBlur(r.normal(0, 1, (h, max(8, w // 40))).astype(np.float32), (0, 0), 1.4)
        v = cv2.resize(v, (w, h), interpolation=cv2.INTER_CUBIC)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        v = v * 26 + np.sin(yy * .55 + np.sin(xx * .006) * 5) * 5
        b = np.array([84, 52, 28], np.float32) + v[..., None] * np.array([1, .72, .48], np.float32)
        b *= (1.12 - .34 * (yy / h))[..., None]
        im = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).convert("RGBA")
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 16, fill=255)
        im.putalpha(m)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((2, 2, w - 3, h - 3), 15, outline=(34, 19, 10, 255), width=6)
        d.rounded_rectangle((8, 8, w - 9, h - 9), 11, outline=(150, 102, 56, 255), width=2)
        for x, y in ((30, 28), (w - 31, 28), (30, h - 29), (w - 31, h - 29)):
            d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(120, 116, 110, 255), outline=(30, 26, 22, 255), width=2)
            d.ellipse((x - 5, y - 6, x, y - 1), fill=(210, 206, 198, 255))
        _mad[k] = im
    return _mad[k].copy()


def _cadena(d, x0, y0, x1, y1):
    n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 20))
    for i in range(n):
        x, y = x0 + (x1 - x0) * (i + .5) / n, y0 + (y1 - y0) * (i + .5) / n
        a, b = (6, 12) if i % 2 else (3, 12)
        d.ellipse((x - a, y - b, x + a, y + b), outline=(18, 16, 14, 255), width=6)
        d.ellipse((x - a, y - b, x + a, y + b), outline=(168, 160, 146, 255), width=3)


def moneda(d, x, y, r, giro=1.0, tipo="o"):
    c = {"o": ((250, 204, 60), (150, 98, 14)), "p": ((214, 220, 228), (92, 98, 110)), "c": ((214, 128, 70), (104, 50, 20))}[tipo]
    w = max(2.0, r * abs(giro))
    d.ellipse((x - w, y - r, x + w, y + r), fill=c[0] + (255,), outline=c[1] + (255,), width=max(2, int(r * .14)))
    if w > r * .45:
        d.ellipse((x - w * .66, y - r * .66, x + w * .66, y + r * .66), outline=c[1] + (255,), width=max(1, int(r * .08)))
        d.arc((x - w * .84, y - r * .84, x + w * .84, y + r * .84), 190, 280, fill=(255, 255, 240, 255), width=max(2, int(r * .12)))


def letrero(img, t, n=1, nombre="", nivel=(1, 30), faccion="ambas", icono=None, dur=5.0, x=470, y=800):
    if t < 0 or t > dur:
        return
    a, b = nivel
    s = f"NIVEL {a}-{b}" if b > a else f"DESDE NIVEL {a}"
    W, H = 840, 236                                         # crece si facción + nivel no caben antes del ícono (borde izquierdo fijo)
    W = max(W, int(212 + A.texto_ancho(A.fuente("cinzel", 25, "Black"), FACCION[faccion][0]) + 56
                   + A.texto_ancho(A.fuente("cinzel", 29, "Black"), s) + 14 + (178 if icono is not None else 34)))
    x += (W - 840) / 2
    cae, sube = A.clamp(t / .42), A.clamp((dur - t) / .32)
    ang = 5.5 * math.exp(-1.5 * max(0, t - .3)) * math.sin((t - .3) * 5.2) if t > .3 else -2.0
    dy = -(1 - A.rebote(cae)) * 620 - (1 - A.suave(sube)) * 640
    tab = madera(W, H, 5 + n)
    d = ImageDraw.Draw(tab)
    d.ellipse((26, 38, 186, 198), fill=(30, 16, 8, 255), outline=ORO + (255,), width=6)
    _tx(d, 106, 114, str(n), A.fuente("cinzel", 92 if n < 10 else 78, "Black"), ORO_C, borde=4)
    x1 = W - 34
    if icono is not None:
        q = 118
        tab.alpha_composite(icono.convert("RGBA").resize((q, q), Image.LANCZOS), (W - q - 40, 32))
        d.rectangle((W - q - 42, 30, W - 38, 34 + q), outline=ORO + (255,), width=4)
        x1 = W - q - 60
    _tx(d, 212, 62, nombre, _aj(46, nombre, x1 - 216), CREMA, "lm", 4)
    txt, col = FACCION[faccion]
    f = A.fuente("cinzel", 25, "Black")
    w = A.texto_ancho(f, txt) + 36
    d.rounded_rectangle((212, 100, 212 + w, 142), 10, fill=col + (255,), outline=(250, 240, 214, 255), width=2)
    _tx(d, 212 + w / 2, 121, txt, f, (255, 255, 255), borde=1)
    _tx(d, 212 + w + 20, 121, s, _aj(29, s, x1 - 212 - w - 24), ORO_C, "lm", 3)
    rx0, rx1, ry = 214, W - 44, 182                         # regla de niveles 1-30
    d.rounded_rectangle((rx0, ry - 9, rx1, ry + 9), 9, fill=(24, 14, 8, 255), outline=(150, 108, 60, 255), width=2)
    px = lambda v: rx0 + (rx1 - rx0) * (v - 1) / 29
    fin = b if b > a else 30
    k = A.suave((t - .55) / .6)
    if k > 0:
        d.rounded_rectangle((px(a), ry - 9, max(px(a) + 18, px(a) + (px(fin) - px(a)) * k), ry + 9), 9, fill=ORO + (255,), outline=(255, 244, 200, 255), width=2)
    for v in (1, 10, 20, 30):
        _tx(d, px(v), ry + 27, str(v), A.fuente("cinzel", 21, "Black"), CREMA, borde=2)
    L = Image.new("RGBA", (W + 160, H + 700), (0, 0, 0, 0))
    dl = ImageDraw.Draw(L)
    _cadena(dl, 80 + 110, 0, 80 + 110, 636)
    _cadena(dl, 80 + W - 110, 0, 80 + W - 110, 636)
    s_, m_ = A.sombra(tab, 9, .6)
    L.alpha_composite(s_, (80 - m_, 624 - m_))
    L = L.rotate(ang, resample=Image.BICUBIC, center=(L.width / 2, 0))
    A.pegar(img, L, int(x - L.width / 2), int(y - 624 - H / 2 + dy))


def _panel(w, h, titulo=""):
    p = A.placa(w, h, fondo=(26, 17, 10), op=240, radio=16, grosor=4, adorno=True)
    if titulo:
        _tx(ImageDraw.Draw(p), w / 2, 48, titulo, _aj(42, titulo, w - 70), ORO_C, borde=3)
    return p


def circuito(img, t, marcas=(), dur=9.0, xy=(1380, 520), titulo="DOS PUNTOS, CUATRO VETAS", puntos=("COLINA DE VILLADORADA", "EMBARCADERO DE JEROD"),
             icono=None, vuelta=3.0):
    a = A.env(t, dur, .3, .3)
    if a <= 0:
        return
    W, H = 900, 560
    p = _panel(W, H, titulo)
    d = ImageDraw.Draw(p)
    c0, c1 = (225, 300), (675, 300)
    q = [(450 + 300 * math.cos(z), 300 + 118 * math.sin(z)) for z in np.linspace(0, 2 * math.pi, 90)]
    for i in range(0, 90, 3):
        d.line((*q[i], *q[(i + 1) % 90]), fill=(214, 176, 98, 255), width=6)
    m0, m1 = _m(marcas, 0, .8), _m(marcas, 1, 2.2)
    fase = max(0.0, t - m1) / vuelta                         # 0 = colina (izquierda), .5 = embarcadero
    for i, (cx, cy) in enumerate((c0, c1)):
        vis = A.rebote((t - (m0, m1)[i]) / .35)
        if t < (m0, m1)[i]:
            continue
        for j, (ox, oy) in enumerate(((-62, -46), (62, 40))):
            llega = i * .5 + (.02 if j == 0 else -.02)
            f_ = (fase - llega) % 1.0
            viva = fase < llega or f_ > .62                  # picada: apagada hasta que reaparece
            r = 46 * vis
            x, y = cx + ox, cy + oy
            col = (206, 116, 58) if viva else (70, 60, 54)
            d.regular_polygon((x, y, max(2, r)), 6, rotation=12 + 20 * j, fill=col + (255,), outline=(30, 18, 10, 255))
            if viva:
                d.polygon([(x - r * .5, y - r * .1), (x - r * .1, y - r * .55), (x + r * .3, y - r * .2), (x, y + r * .1)], fill=(248, 178, 112, 255))
                if fase > llega:                             # destello al reaparecer
                    b = A.clamp((f_ - .62) / .2)
                    d.ellipse((x - r - 40 * b, y - r - 40 * b, x + r + 40 * b, y + r + 40 * b), outline=(255, 220, 140, int(255 * (1 - b))), width=5)
            else:
                d.arc((x - r - 10, y - r - 10, x + r + 10, y + r + 10), -90, -90 + 360 * f_ / .62, fill=ORO + (255,), width=8)
        _tx(d, cx, 474, puntos[i], _aj(27, puntos[i], 390), CREMA, borde=3)
        _tx(d, cx, 512, "2 vetas", A.fuente("cinzel", 26, "Black"), ORO_C, borde=3)
    if t > m1:
        z = math.pi + 2 * math.pi * fase
        x, y = 450 + 300 * math.cos(z), 300 + 118 * math.sin(z)
        if icono is not None:
            ic = icono.convert("RGBA").resize((84, 84), Image.LANCZOS)
            d.ellipse((x - 54, y - 54, x + 54, y + 54), fill=(20, 12, 6, 255), outline=ORO_C + (255,), width=5)
            m = Image.new("L", (84, 84), 0)
            ImageDraw.Draw(m).ellipse((0, 0, 83, 83), fill=255)
            p.paste(ic, (int(x - 42), int(y - 42)), m)
    A.pegar(img, p, *xy, alfa=a, escala=.92 + .08 * A.suave(t / .3), centro=True)


def sobre(img, t, marcas=(), dur=9.0, xy=(1400, 520), encargo="Se necesita: Llave de plata", pagas=(("OFICIAL", "1o"), ("EXPERTO", "2o 50p"))):
    a = A.env(t, dur, .3, .3)
    if a <= 0:
        return
    W, H = 760, 460
    m0, m1 = _m(marcas, 0, 1.5), _m(marcas, 1, 3.5)
    L = Image.new("RGBA", (W + 120, H + 420), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    ox, oy = 60, 380
    abre, sale = A.suave((t - m0 - .15) / .35), A.suave((t - m0 - .4) / .6)
    d.rounded_rectangle((ox, oy, ox + W, oy + H - 20), 14, fill=(150, 112, 66, 255), outline=(66, 42, 20, 255), width=5)     # fondo
    if abre > 0:                                             # solapa abierta hacia arriba
        d.polygon([(ox + 4, oy + 6), (ox + W - 4, oy + 6), (ox + W / 2, oy + 6 - 190 * abre)], fill=(176, 134, 82, 255), outline=(66, 42, 20, 255))
    if sale > 0:                                             # el pedido
        ph = 400
        pg = A.pergamino(W - 110, ph, semilla=21)
        dp = ImageDraw.Draw(pg)
        _tx(dp, (W - 110) / 2, 48, "ENCARGO DE ARTESANO", _aj(38, "ENCARGO DE ARTESANO", W - 190), TINTA, borde=0)
        dp.line((50, 82, W - 160, 82), fill=TINTA + (255,), width=3)
        for i, lin in enumerate(A.partir(A.fuente("cinzel", 46, "Black"), encargo, W - 220)[:3]):
            _tx(dp, (W - 110) / 2, 130 + 54 * i, lin, A.fuente("cinzel", 46, "Black"), (120, 30, 20), borde=0)
        L.alpha_composite(pg, (ox + 55, int(oy + 60 - 330 * sale)))
    d.polygon([(ox, oy + 8), (ox + W / 2, oy + 240), (ox, oy + H - 20)], fill=(188, 146, 92, 255), outline=(96, 62, 30, 255))
    d.polygon([(ox + W, oy + 8), (ox + W / 2, oy + 240), (ox + W, oy + H - 20)], fill=(188, 146, 92, 255), outline=(96, 62, 30, 255))
    d.polygon([(ox, oy + H - 20), (ox + W / 2, oy + 170), (ox + W, oy + H - 20)], fill=(204, 162, 106, 255), outline=(96, 62, 30, 255))
    if abre < 1:                                             # solapa cerrada
        d.polygon([(ox + 2, oy + 4), (ox + W - 2, oy + 4), (ox + W / 2, oy + 250 * (1 - abre) + 6)], fill=(214, 172, 114, 255), outline=(96, 62, 30, 255))
    k = A.clamp((t - m0) / .5)
    for lado in (-1, 1):                                     # lacre: se parte en dos y cae
        if k >= 1:
            break
        cx, cy = ox + W / 2 + lado * 90 * k, oy + 236 + 260 * k * k
        lac = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
        dc = ImageDraw.Draw(lac)
        dc.ellipse((12, 12, 138, 138), fill=(156, 24, 22, 255), outline=(92, 8, 10, 255), width=6)
        dc.ellipse((32, 32, 118, 118), outline=(206, 60, 50, 255), width=5)
        _tx(dc, 75, 76, "W", A.fuente("cinzel", 60, "Black"), (226, 96, 80), borde=2, cb=(92, 8, 10))
        if k > 0:
            dc.rectangle((75 if lado < 0 else 0, 0, 150 if lado < 0 else 74, 150), fill=(0, 0, 0, 0))
        elif lado > 0:
            continue
        A.pegar(L, lac.rotate(-lado * 70 * k, resample=Image.BICUBIC), cx, cy, alfa=1 - k ** 3, centro=True)
    for i, (rango, paga) in enumerate(pagas):                # la paga, cada una en su marca
        dt = t - (m1 if i == 0 else _m(marcas, 2, m1 + 1.4))
        if dt < 0:
            continue
        pl = A.placa(330, 128, fondo=(30, 18, 8), op=250, radio=12, grosor=4)
        dq = ImageDraw.Draw(pl)
        _tx(dq, 165, 34, rango, A.fuente("cinzel", 30, "Black"), ORO_C, borde=2)
        O.precio(pl, 165, 84, paga, 50, "m")
        A.pegar(L, pl, ox + W / 2 + (-185 if i == 0 else 185), oy + H - 110, escala=1 + .5 * (1 - A.suave(dt / .2)), alfa=A.clamp(dt / .15), centro=True)
    A.pegar(img, L, xy[0], xy[1] - 60, alfa=a, escala=.86, centro=True)


def carrera(img, t, filas=(), marcas=(), dur=12.0, xy=(960, 560), titulo="UNA HORA EN CADA SITIO", tope=4.0):
    """filas = [(ícono PIL o None, sitio, «3o 9p», valor en oro)]; la fila mayor brilla al llegar."""
    a = A.env(t, dur, .3, .3)
    if a <= 0:
        return
    W, H = 1500, 116 + 116 * len(filas)
    p = _panel(W, H, titulo)
    d = ImageDraw.Draw(p)
    mejor = max(range(len(filas)), key=lambda i: filas[i][3])
    x0, x1 = 560, W - 300
    for i, (ic, sitio, txt, val) in enumerate(filas):
        y = 146 + 116 * i
        dt = t - _m(marcas, i, .6 + .9 * i)
        d.rounded_rectangle((x0 - 20, y - 14, W - 40, y + 14), 14, fill=(12, 7, 4, 255), outline=(110, 78, 42, 255), width=2)
        if ic is not None:
            p.alpha_composite(ic.convert("RGBA").resize((82, 82), Image.LANCZOS), (34, y - 41))
            d.rectangle((32, y - 43, 118, y + 43), outline=ORO + (255,), width=3)
        _tx(d, 134, y, sitio, _aj(34, sitio, x0 - 172), CREMA if dt >= 0 else (166, 150, 124), "lm", 3)
        if dt < 0:
            continue
        k = A.suave(dt / 1.1)
        xm = x0 + (x1 - x0) * k * val / tope
        gana = i == mejor and k >= 1
        d.rounded_rectangle((x0 - 20, y - 14, xm, y + 14), 14, fill=(ORO if i == mejor else (190, 132, 56)) + (255,))
        if gana:
            g = math.exp(-2.4 * max(0, dt - 1.1))
            d.ellipse((xm - 40 - 60 * g, y - 40 - 60 * g, xm + 40 + 60 * g, y + 40 + 60 * g), outline=(255, 236, 160, int(80 + 175 * g)), width=6)
        moneda(d, xm, y, 36, math.cos(k * 5 * math.pi) if k < 1 else 1.0)
        if k > .75:
            O.precio(p, xm + 54, y, txt, 44, "l", color=(255, 226, 120) if i == mejor else (255, 255, 255))
    A.pegar(img, p, *xy, alfa=a, escala=.94 + .06 * A.suave(t / .3), centro=True)


def derrite(img, t, icono=None, nombre="", de="3p 50c", a="40c", fechas=("ANTES", "DOS DÍAS DESPUÉS"), n=14, k_fin=2, marcas=(), dur=8.0, xy=(1420, 520), tipo="p"):
    """columna de n monedas; en la marca 0 se desmorona hasta k_fin."""
    v = A.env(t, dur, .3, .3)
    if v <= 0:
        return
    W, H = 760, 760
    p = _panel(W, H, nombre)
    d = ImageDraw.Draw(p)
    if icono is not None:
        p.alpha_composite(icono.convert("RGBA").resize((150, 150), Image.LANCZOS), (56, 110))
        d.rectangle((54, 108, 208, 262), outline=ORO + (255,), width=5)
    m0 = _m(marcas, 0, 3.0)
    base = 676
    d.rounded_rectangle((430, base + 8, 700, base + 30), 8, fill=(110, 72, 36, 255), outline=(30, 16, 8, 255), width=3)
    r = np.random.default_rng(4)
    for i in range(n):
        ent = A.suave((t - .3 - i * .05) / .2)
        if ent <= 0:
            continue
        x, y = 565 + (r.random() - .5) * 14, base - 12 - i * 38
        vx, vy = (r.random() - .5) * 700, -200 - r.random() * 260
        if i >= k_fin and t > m0:
            s = max(0.0, t - m0 - (n - 1 - i) * .05)
            x, y = x + vx * s, y + vy * s + 1500 * s * s
        if y > H + 40 or not 30 < x < W - 30:
            continue
        y -= (1 - ent) * 140
        c = {"o": ((250, 204, 60), (150, 98, 14)), "p": ((214, 220, 228), (92, 98, 110)), "c": ((214, 128, 70), (104, 50, 20))}[tipo]
        d.rounded_rectangle((x - 92, y - 18, x + 92, y + 18), 17, fill=c[1] + (255,), outline=(26, 18, 10, 255), width=3)
        d.rounded_rectangle((x - 90, y - 16, x + 90, y + 4), 14, fill=c[0] + (255,))
        for q in range(-72, 80, 18):
            d.line((x + q, y + 5, x + q, y + 14), fill=(40, 34, 30, 255), width=3)
    ya = t >= m0
    for j, (rot, pr, act) in enumerate(((fechas[0], de, True), (fechas[1], a, ya))):
        y = 350 + 170 * j
        if not act:
            continue
        e = A.suave((t - (.4 if j == 0 else m0 + .35)) / .25)
        if e <= 0:
            continue
        _tx(d, 44, y - 40, rot, _aj(28, rot, 330), ORO_C, "lm", 3)
        O.precio(p, 44 - int(30 * (1 - e)), y + 18, pr, 58, "l", 255, (255, 120, 96) if j else (255, 255, 255))
        if j == 0 and ya:
            d.line((40, y + 20, 40 + 290 * A.suave((t - m0) / .3), y + 20), fill=(220, 40, 30, 255), width=8)
    A.pegar(img, p, *xy, alfa=v, escala=.94 + .06 * A.suave(t / .3), centro=True)


def multiplica(img, t, icono=None, nombre="", izq=("VENDEDOR", "10c"), der=("SUBASTA", "5p 30c"), veces=50, marcas=(), dur=8.0, xy=(960, 560)):
    v = A.env(t, dur, .3, .3)
    if v <= 0:
        return
    W, H = 1300, 640
    p = _panel(W, H, nombre)
    d = ImageDraw.Draw(p)
    m0 = _m(marcas, 0, 2.6)
    d.line((400, 100, 400, H - 40), fill=(140, 100, 54, 255), width=4)
    _tx(d, 200, 118, izq[0], A.fuente("cinzel", 36, "Black"), CREMA)
    if icono is not None:
        p.alpha_composite(icono.convert("RGBA").resize((120, 120), Image.LANCZOS), (140, 158))
        d.rectangle((138, 156, 262, 280), outline=ORO + (255,), width=4)
    moneda(d, 200, 392, 66, tipo="c")
    O.precio(p, 200, 520, izq[1], 62, "m")
    _tx(d, 850, 118, der[0], A.fuente("cinzel", 36, "Black"), CREMA)
    if t >= m0:
        n = int(veces * A.suave((t - m0) / 1.3))
        for i in range(n):
            cx, cy = 480 + 81 * (i % 10) + 4, 194 + 66 * (i // 10)
            e = A.rebote((t - m0 - 1.3 * i / veces * .8) / .22)
            moneda(d, cx, cy, max(4, 27 * e), tipo="c")
        O.precio(p, 660, 574, der[1], 62, "m")
        dt = t - m0 - 1.35
        if dt > 0:
            pl = A.placa(300, 116, fondo=(34, 104, 42), op=255, radio=14, grosor=4)
            _tx(ImageDraw.Draw(pl), 150, 58, f"×{veces}", A.fuente("cinzel", 78, "Black"), (255, 255, 255), borde=4)
            A.pegar(p, pl.rotate(-5, expand=True, resample=Image.BICUBIC), 1080, 566, escala=1 + .7 * (1 - A.suave(dt / .18)), alfa=A.clamp(dt / .12), centro=True)
    A.pegar(img, p, *xy, alfa=v, escala=.94 + .06 * A.suave(t / .3), centro=True)


def frascos(img, t, meta=100, filas=(("COBRE", 2.05, None), ("RETHBAN", 8.52, None)), marcas=(), dur=10.0, xy=(960, 560), titulo="100 DE ORO PARA LA MONTURA"):
    """filas = [(rótulo, oro por hora, ícono)]; el MISMO reloj corre para todos: se ve quién llena antes. marca i = se anuncia el frasco i."""
    v = A.env(t, dur, .3, .3)
    if v <= 0:
        return
    W, H = 1360, 700
    p = _panel(W, H, titulo)
    d = ImageDraw.Draw(p)
    n = len(filas)
    ini = _m(marcas, 0, .8)
    tot = max(meta / f[1] for f in filas)
    fin = max(_m(marcas, n, ini + 6.0), ini + 2)
    horas = tot * A.clamp((t - ini) / (fin - ini)) ** 1.5
    for i, (rot, ph, ic) in enumerate(filas):
        cx = W * (i + 1) / (n + 1)
        x0, x1, y0, y1 = cx - 150, cx + 150, 150, 520
        q = A.clamp(horas * ph / meta)
        d.rounded_rectangle((x0, y0, x1, y1), 46, fill=(30, 36, 46, 255))
        ys = y1 - 14 - (y1 - y0 - 40) * q
        if q > 0:
            r = np.random.default_rng(30 + i)
            capas = int((y1 - 14 - ys) / 24) + 1
            for c in range(capas):
                yy = y1 - 30 - c * 24
                if yy < ys - 6:
                    break
                for j in range(8):
                    moneda(d, x0 + 30 + j * 34 + (r.random() - .5) * 14 + (8 if c % 2 else 0), yy + (r.random() - .5) * 8, 20, .75 + .25 * r.random())
        d.rounded_rectangle((x0, y0, x1, y1), 46, outline=(196, 218, 234, 255), width=8)
        d.rounded_rectangle((x0 + 40, y0 - 30, x1 - 40, y0 + 8), 10, fill=(118, 78, 42, 255), outline=(40, 22, 10, 255), width=4)
        d.line((x0 + 26, y0 + 50, x0 + 26, y1 - 90), fill=(240, 250, 255, 150), width=9)
        if ic is not None:
            p.alpha_composite(ic.convert("RGBA").resize((84, 84), Image.LANCZOS), (int(x0 - 110), y0 + 20))
            d.rectangle((x0 - 112, y0 + 18, x0 - 24, y0 + 106), outline=ORO + (255,), width=3)
        _tx(d, cx, 560, rot, _aj(34, rot, 420), CREMA)
        h = min(horas, meta / ph)
        lleno = q >= 1
        s = f"{h:.0f} horas"
        _tx(d, cx, 622, s, A.fuente("cinzel", 58 if lleno else 48, "Black"), (255, 226, 110) if lleno else (255, 255, 255), borde=4)
    A.pegar(img, p, *xy, alfa=v, escala=.94 + .06 * A.suave(t / .3), centro=True)


def subasta(img, t, icono=None, nombre="", precios=(("alianza", "5p 30c"),), sub="", marcas=(), dur=5.0, xy=(1500, 440), giro=-3.0):
    """precios = [(facción | «texto libre», precio)]; cada renglón cae en su marca."""
    a = A.env(t, dur, .22, .25)
    if a <= 0:
        return
    W, H = 620, 236 + 92 * len(precios) + (46 if sub else 0)
    c = A.pergamino(W, H, semilla=31).convert("RGBA")
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((4, 4, W - 5, H - 5), 16, outline=(104, 62, 26, 255), width=7)
    d.ellipse((W / 2 - 17, 18, W / 2 + 17, 52), fill=(40, 24, 12, 255), outline=(150, 104, 52, 255), width=5)
    if icono is not None:
        d.rectangle((32, 66, 178, 212), fill=(20, 12, 6, 255), outline=ORO + (255,), width=6)
        c.alpha_composite(icono.convert("RGBA").resize((134, 134), Image.LANCZOS), (38, 72))
    x = 200 if icono is not None else 36
    f = A.fuente("cinzel", 42, "Black")
    lin = A.partir(f, nombre, W - x - 28)[:3]
    if len(lin) > 2 or any(A.texto_ancho(f, z) > W - x - 24 for z in lin):
        f = A.fuente("cinzel", 34, "Black"); lin = A.partir(f, nombre, W - x - 28)[:3]
    for i, z in enumerate(lin):
        _tx(d, x, 140 + (i - (len(lin) - 1) / 2) * f.size * 1.1, z, f, TINTA, "lm", 0)
    for i, (quien, pr) in enumerate(precios):
        dt = t - _m(marcas, i, .45 + .5 * i)
        if dt < 0:
            continue
        y = 272 + 92 * i + int(26 * (1 - A.suave(dt / .2)))
        txt, col = FACCION.get(quien, (quien, (74, 46, 22)))
        d.rounded_rectangle((26, y - 40, W - 27, y + 40), 12, fill=(38, 23, 12, 255), outline=ORO + (255,), width=3)
        g = _aj(30, txt, 270)
        w = A.texto_ancho(g, txt) + 32
        d.rounded_rectangle((38, y - 28, 38 + w, y + 28), 10, fill=col + (255,))
        _tx(d, 38 + w / 2, y, txt, g, (255, 255, 255), borde=1)
        O.precio(c, W - 44, y, pr, 48, "r")
    if sub:
        _tx(d, W / 2, H - 34, sub, _aj(29, sub, W - 60), (120, 30, 18), borde=0)
    s_, m_ = A.sombra(c, 9, .55)
    ang = giro + 7 * math.exp(-2.4 * t) * math.sin(t * 7)
    L = s_.rotate(ang, expand=True, resample=Image.BICUBIC)
    A.pegar(img, L, int(xy[0]), int(xy[1] - 160 * (1 - A.rebote(t / .35))), alfa=a, centro=True)


def regla(img, t, tramos=(), marcas=(), dur=12.0, xy=(960, 600), titulo="UNO POR TRAMO"):
    """tramos = [(nivel0, nivel1, [(ícono, texto), ...])]; cada tramo se pinta y sus farmeos caen en su marca."""
    v = A.env(t, dur, .3, .3)
    if v <= 0:
        return
    W, H = 1700, 640
    p = _panel(W, H, titulo)
    d = ImageDraw.Draw(p)
    x0, x1, y = 90, W - 90, 520
    px = lambda n: x0 + (x1 - x0) * (n - 1) / 29
    d.rounded_rectangle((x0 - 16, y - 22, x1 + 16, y + 22), 18, fill=(204, 164, 96, 255), outline=(60, 36, 16, 255), width=5)
    cols = ((206, 116, 58), (64, 128, 190), (196, 60, 48))
    for i, (a, b, items) in enumerate(tramos):
        dt = t - _m(marcas, i, .8 + 2 * i)
        if dt < 0:
            continue
        k = A.suave(dt / .5)
        d.rounded_rectangle((px(a), y - 16, px(a) + (px(b) - px(a)) * k, y + 16), 12, fill=cols[i % 3] + (255,))
        an = px(b) - px(a)
        for j, (ic, txt) in enumerate(items):
            e = dt - .25 - .35 * j
            if e < 0:
                continue
            cx = px(a) + an * (j + .5) / len(items)
            cy = 250 - (1 - A.rebote(e / .35)) * 300
            q = 118
            d.line((cx, cy + q / 2, cx, y - 18), fill=cols[i % 3] + (255,), width=6)
            if ic is not None:
                p.alpha_composite(ic.convert("RGBA").resize((q, q), Image.LANCZOS), (int(cx - q / 2), max(0, int(cy - q / 2)))) if cy > q / 2 else None
                d.rectangle((cx - q / 2 - 2, cy - q / 2 - 2, cx + q / 2 + 2, cy + q / 2 + 2), outline=ORO + (255,), width=5)
            an_t = an / len(items) - 14
            lin = A.partir(A.fuente("cinzel", 26, "Black"), txt, an_t)[:2]
            pl = A.placa(int(min(an_t, max(A.texto_ancho(A.fuente("cinzel", 26, "Black"), s) for s in lin) + 26)), 14 + 32 * len(lin), op=255, radio=8)
            dq = ImageDraw.Draw(pl)
            for u, s in enumerate(lin):
                _tx(dq, pl.width / 2, 22 + 32 * u, s, _aj(26, s, an_t - 10), CREMA, borde=2)
            A.pegar(p, pl, int(cx), int(cy + q / 2 + 50), alfa=A.clamp(e / .3), centro=True)
    for n in range(1, 31):
        g = n in (1, 10, 20, 30)
        d.line((px(n), y + 22, px(n), y + (44 if g else 34)), fill=CREMA + (255,), width=5 if g else 3)
        if g:
            _tx(d, px(n), y + 68, str(n), A.fuente("cinzel", 36, "Black"), CREMA)
    A.pegar(img, p, *xy, alfa=v, escala=.94 + .06 * A.suave(t / .3), centro=True)


if __name__ == "__main__":
    import os
    import mg_wow as M
    ic = lambda n: M.icono(n, 128)
    pr = [("letrero", dict(n=13, nombre="Circuito del cobre", nivel=(1, 12), faccion="alianza", icono=ic("inv_ore_copper_01")), (.5, 3)),
          ("circuito", dict(icono=ic("inv_pick_02")), (3.4, 6)), ("sobre", {}, (1.7, 6)),
          ("carrera", dict(filas=[(ic("inv_feather_04"), "Pájaros de la costa", "1o 62p", 1.62), (ic("inv_misc_head_murloc_01"), "Múrlocs del faro", "1o 73p", 1.73), (ic("inv_misc_pelt_wolf_01"), "Dentosangres", "1o 88p", 1.88),
                                  (ic("inv_misc_bandana_03"), "Gnolls del sur", "2o 45p", 2.45), (ic("inv_ore_tin_01"), "La mina", "3o 96p", 3.96)]), (3.3, 8)),
          ("derrite", dict(icono=ic("inv_misc_food_16"), nombre="CARNE DE JABALÍ"), (3.4, 6)),
          ("multiplica", dict(icono=ic("inv_misc_food_16"), nombre="CARNE DE COYOTE"), (3.4, 6)),
          ("frascos", dict(filas=(("CIRCUITO DEL COBRE", 2.05, ic("inv_ore_copper_01")), ("CAVERNAS DE RETHBAN", 8.52, ic("inv_ore_tin_01")))), (4, 9)),
          ("subasta", dict(icono=ic("inv_misc_food_16"), nombre="Carne de coyote", precios=(("alianza", "5p 30c"), ("horda", "18p 60c")), sub="precio del 24 de diciembre"), (.6, 3)),
          ("regla", dict(tramos=[(1, 10, [(ic("inv_ore_copper_01"), "Cobre"), (ic("inv_misc_food_16"), "Jabalíes")]), (10, 20, [(ic("inv_ore_tin_01"), "Mina de Poniente"), (ic("inv_misc_fish_02"), "Oasis")]),
                                 (20, 30, [(ic("inv_fabric_silk_01"), "Durnholde"), (ic("inv_ore_tin_01"), "Bael Modan"), (ic("inv_pick_02"), "Rethban")])]), (3, 9))]
    celdas = []
    for nom, kw, ts in pr:
        for tt in ts:
            im = Image.new("RGBA", (1920, 1080), (72, 96, 70, 255))
            globals()[nom](im, tt, dur=20.0, **kw)
            celdas.append(im.convert("RGB").resize((640, 360), Image.LANCZOS))
    hoja = Image.new("RGB", (640 * 4, 360 * 5))
    for i, c in enumerate(celdas):
        hoja.paste(c, (640 * (i % 4), 360 * (i // 4)))
    sal = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "videos", "_kit_farmeo.jpg")
    hoja.save(sal, quality=88)
    print(sal)
