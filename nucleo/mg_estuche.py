# -*- coding: utf-8 -*-
"""MG «ESTUCHE» — el estilo PLANO del video de la goma azul de Kuriox (BXen_8Px3-4, Remotion, jul-2026) rehecho por código
(utiles_escolares, 8-dic-2026). Calcado de sus cuadros: escritorio de madera visto desde arriba, hoja de papel crema con sombra
suave, objetos planos con contorno oscuro, mano de caricatura con manga azul, fondo amarillo con rayos o con retícula ondulada
blanca («DETALLE MACROSCÓPICO»), fichas azul marino con borde azul y letreros rojos «¡NO …!».
Base de dibujo: el Lienzo 2× de `mg_docu` (antialias); aquí van el fondo, la composición, la tipografía (Luckiest Guy +
Montserrat), el transformador de figuras con giro (`Xf`), los 12 íconos de útiles (`util`) y una escena por útil (`esc_*`).
    import mg_estuche as E
    dict(tipo="pantalla", fn=E.fx(E.esc_lapiz), de=…, a=…, marcas=[…])      # en efectos.py
Cada escena: esc(L, t, m) con m = marcas de la voz en s desde el inicio de la pantalla; devuelve dict(zoom, cx, cy, fondo).
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import mg_docu as D
from mg_docu import Lienzo, seg, eo, eio, back, lerp, cl, parcial, punto_en

W, H, S, FPS = 1920, 1080, 2, 30
# ---- paleta (muestreada de la goma) ----
TINTA = (38, 34, 48)
PAPEL = (250, 246, 236)
PAPEL_SOMBRA = (226, 218, 200)
AMARILLO = (250, 196, 38)
AMARILLO_CL = (255, 214, 84)
MARINO = (24, 36, 78)
MARINO_CL = (40, 60, 120)
AZUL = (46, 98, 232)
AZUL_CL = (96, 150, 255)
ROJO = (232, 58, 70)
ROSA = (240, 92, 112)
PIEL = (255, 204, 158)
PIEL_OSC = (226, 160, 112)
MADERA = (118, 74, 42)
MADERA_CL = (146, 96, 56)
VERDE_PIZ = (38, 92, 70)
GRIS = (150, 156, 170)
GRIS_CL = (206, 210, 220)
BLANCO = (255, 255, 255)
NEGRO = (24, 24, 30)
VERDE = (52, 178, 104)
CAFE = (164, 104, 52)

_FU = os.path.join(os.path.expanduser("~"), "AppData", "Local", "Microsoft", "Windows", "Fonts")
FUENTES = {
    "titulo": os.path.join(_FU, "LuckiestGuy-Regular.ttf"),
    "black": os.path.join(_FU, "Montserrat-Black.ttf"),
    "xbold": os.path.join(_FU, "Montserrat-ExtraBold.ttf"),
    "bold": os.path.join(_FU, "Montserrat-Bold.ttf"),
    "mano": "C:/Windows/Fonts/segoesc.ttf",
    "maquina": "C:/Windows/Fonts/courbd.ttf",
}
_FC = {}


def fuente(nombre, tam):
    k = (nombre, int(tam))
    if k not in _FC:
        ruta = FUENTES.get(nombre, FUENTES["bold"])
        if not os.path.exists(ruta):
            ruta = "C:/Windows/Fonts/arialbd.ttf"
        _FC[k] = ImageFont.truetype(ruta, max(1, int(tam)))
    return _FC[k]


# ------------------------------------------------------------------ texto con contorno
def txt(L, x, y, s, tam, col=TINTA, f="black", ancla="mm", a=255, borde=None, bw=0, track=0):
    """Texto en coordenadas 1080p; borde = color del contorno (bw en px de 1080)."""
    if a <= 0 or tam < 2:
        return
    if 6 < tam < 34:                       # nada menor a ~30 px en 1080p (chicle: se veía diminuto)
        tam = min(34.0, tam * 1.35)
    fo = fuente(f, tam * S)
    kw = dict(font=fo, fill=Lienzo.c(col, a), anchor=ancla)
    if borde is not None and bw:
        kw.update(stroke_width=int(bw * S), stroke_fill=Lienzo.c(borde, a))
    if not track:
        L.d.text((x * S, y * S), s, **kw)
        return
    anchos = [L.d.textlength(ch, font=fo) / S + track for ch in s]
    total = sum(anchos) - track
    x0 = x - total / 2 if ancla[0] == "m" else (x - total if ancla[0] == "r" else x)
    for ch, w in zip(s, anchos):
        L.d.text((x0 * S, y * S), ch, **dict(kw, anchor="l" + ancla[1]))
        x0 += w


def ancho(L, s, tam, f="black"):
    return L.d.textlength(s, font=fuente(f, tam * S)) / S


# ------------------------------------------------------------------ transformador con giro y escala
class Xf:
    """Dibuja en coordenadas locales (unidades arbitrarias) con centro (cx, cy), escala s (px de 1080 por unidad) y giro (grados)."""

    def __init__(self, L, cx, cy, s=1.0, ang=0.0, a=255):
        self.L, self.cx, self.cy, self.s, self.a = L, cx, cy, s, a
        r = math.radians(ang)
        self.co, self.si = math.cos(r), math.sin(r)

    def p(self, x, y):
        x, y = x * self.s, y * self.s
        return (self.cx + x * self.co - y * self.si, self.cy + x * self.si + y * self.co)

    def ps(self, pts):
        return [self.p(x, y) for x, y in pts]

    def poly(self, pts, fill=None, borde=TINTA, w=3.0, a=None):
        a = self.a if a is None else a
        g = self.ps(pts)
        if fill is not None:
            self.L.poli(g, fill, a)
        if borde is not None and w > 0:
            self.L.linea(g + [g[0]], borde, w, a)

    def rr(self, x, y, w, h, r=0, fill=None, borde=TINTA, bw=3.0, a=None):
        self.poly(D.rect_redondo(x, y, w, h, min(r, w / 2 - .001, h / 2 - .001), n=8) if r > 0 else
                  [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)],
                  fill, borde, bw, a)

    def circ(self, x, y, r, fill=None, borde=TINTA, w=3.0, a=None):
        a = self.a if a is None else a
        cx, cy = self.p(x, y)
        self.L.circulo(cx, cy, r * self.s, fill=fill, borde=borde if (borde is not None and w > 0) else None, w=w, a=a)

    def line(self, pts, col=TINTA, w=3.0, a=None):
        self.L.linea(self.ps(pts), col, w, self.a if a is None else a)

    def txt(self, x, y, s, tam, col=TINTA, f="black", ancla="mm", a=None, borde=None, bw=0):
        px, py = self.p(x, y)
        txt(self.L, px, py, s, tam * self.s, col, f, ancla, self.a if a is None else a, borde, bw * self.s)


def arco_pts(cx, cy, r, a0, a1, n=24):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
            for i in range(n + 1)]


# ------------------------------------------------------------------ fondos
_BG = {}


def _ruido(k):
    if "r" not in _BG:
        rng = np.random.default_rng(11)
        _BG["r"] = [rng.normal(0, 1.6, (H, W, 1)).astype(np.float32) for _ in range(4)]
    return _BG["r"][k % 4]


def fondo(tipo="mesa"):
    if tipo in _BG:
        return _BG[tipo]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    rv = np.sqrt(((xx - W * .5) / (W * .7)) ** 2 + ((yy - H * .5) / (H * .8)) ** 2)
    if tipo == "mesa":                      # escritorio de madera visto desde arriba (vetas horizontales)
        rng = np.random.default_rng(3)
        veta = np.zeros_like(yy)
        for _ in range(26):
            y0, amp, fr, gr = rng.uniform(0, H), rng.uniform(4, 22), rng.uniform(.002, .006), rng.uniform(2, 7)
            d = np.abs(yy - (y0 + amp * np.sin(xx * fr + rng.uniform(0, 6))))
            veta += np.exp(-(d / gr) ** 2) * rng.uniform(.3, 1)
        tabla = ((yy // 270) % 2).astype(np.float32)
        c0 = np.array(MADERA_CL, np.float32)
        img = c0 * (1 - .06 * tabla[..., None]) - veta[..., None] * np.array((22, 16, 10), np.float32)
        juntas = (np.abs((yy % 270) - 0) < 2.2).astype(np.float32)
        img -= juntas[..., None] * 34
        img *= (1 - .45 * np.clip(rv - .45, 0, 1) ** 1.3)[..., None]
    elif tipo == "sol":                     # amarillo con rayos (portadilla de la goma)
        ang = np.arctan2(yy - H * .45, xx - W * .5)
        rayo = (np.sin(ang * 16) > 0).astype(np.float32)
        img = np.array(AMARILLO, np.float32) * (1 - rayo[..., None]) + np.array(AMARILLO_CL, np.float32) * rayo[..., None]
        img *= (1 - .18 * np.clip(rv - .5, 0, 1))[..., None]
    elif tipo == "macro":                   # amarillo con retícula ondulada blanca («DETALLE MACROSCÓPICO»)
        img = np.zeros((H, W, 3), np.float32) + np.array(AMARILLO, np.float32)
        gx = np.abs(((xx + 18 * np.sin(yy / 90)) % 240) - 120)
        gy = np.abs(((yy + 18 * np.sin(xx / 110)) % 240) - 120)
        lin = np.clip(1 - np.minimum(120 - gx, 120 - gy) / 3.0, 0, 1)
        img = img * (1 - .35 * lin[..., None]) + 255 * .35 * lin[..., None]
        img *= (1 - .15 * np.clip(rv - .5, 0, 1))[..., None]
    elif tipo == "plano":                   # azul marino con retícula (planos, patentes, fichas)
        k = np.clip(rv, 0, 1.3)[..., None] / 1.3
        img = np.array(MARINO_CL, np.float32) * (1 - k) + np.array((12, 18, 44), np.float32) * k
        fino = ((xx % 40) < 1.3) | ((yy % 40) < 1.3)
        grueso = ((xx % 200) < 2) | ((yy % 200) < 2)
        img += fino[..., None] * 9 + grueso[..., None] * 16
    else:                                    # liso de color
        img = np.zeros((H, W, 3), np.float32) + np.array(tipo if isinstance(tipo, tuple) else AMARILLO, np.float32)
    _BG[tipo] = img
    return img


def componer(L, t, zoom=1.0, cx=.5, cy=.5, fondo_tipo="mesa", sombra=1.0):
    base = fondo(fondo_tipo) + _ruido(int(t * FPS))
    cw, ch = W * S / zoom, H * S / zoom
    x0, y0 = (W * S - cw) * cx, (H * S - ch) * cy
    ov = L.im.convert("RGBa").resize((W, H), Image.BOX, box=(x0, y0, x0 + cw, y0 + ch)).convert("RGBA")
    arr = np.asarray(ov).astype(np.float32)
    a = arr[..., 3:4] / 255
    if sombra:
        sh = np.asarray(ov.getchannel("A").filter(ImageFilter.GaussianBlur(10))).astype(np.float32)[..., None] / 255
        sh = np.roll(np.roll(sh, 10, axis=0), 6, axis=1) * .42 * sombra
        base = base * (1 - sh)
    base = base * (1 - a) + arr[..., :3] * a
    return np.clip(base, 0, 255).astype(np.uint8)


_N_FX = [0]
# 8-dic: cámara que respira. `verificar` del MASTER de utiles_escolares dio 341 s de cuadro quieto (57 tramos, hasta 18 s)
# porque cada escena terminaba su entrada y se quedaba fija. Cada escena se acerca despacio (≤ 5 %, menos si es corta)
# hacia un punto que va cambiando de una escena a la siguiente, para que el recorrido no se repita.
_DERIVA = [(.5, .46), (.43, .5), (.57, .52), (.5, .54), (.45, .47), (.55, .48)]


def fx(esc):
    """Escena → FX de pantalla completa del motor SECUENCIA: fn(dt, dur, marcas) -> BGRA."""
    k = _N_FX[0]
    _N_FX[0] += 1
    tx, ty = _DERIVA[k % len(_DERIVA)]

    def fn(dt, dur, marcas):
        L = Lienzo()
        r = esc(L, dt, list(marcas) + [dur + 99] * 8) or {}
        u = cl(dt / max(dur, .1))
        u = u * u * (3 - 2 * u)
        amp = .05 * min(1.0, dur / 6.0) * u
        z = r.get("zoom", 1.0) * (1 + amp)
        cx = cl(r.get("cx", .5) + (tx - .5) * u)
        cy = cl(r.get("cy", .5) + (ty - .5) * u)
        rgb = componer(L, dt, z, cx, cy, r.get("fondo", "mesa"), r.get("sombra", 1.0))
        return np.dstack([rgb[..., ::-1], np.full((H, W), 255, np.uint8)])
    return fn


# ------------------------------------------------------------------ piezas del estilo
def pop(t, t0, d=.45):
    """Escala con rebote 0→1 (back)."""
    return max(0.0, back(cl(seg(t, t0, t0 + d)))) if t > t0 else 0.0


def hoja(L, cx, cy, w, h, ang=0.0, rayada=False, a=255, margen=False, col=PAPEL):
    X = Xf(L, cx, cy, 1, ang, a)
    X.rr(0, 0, w, h, 6, fill=col, borde=None)
    if rayada:
        for i in range(1, int(h // 44)):
            y = -h / 2 + i * 44 + 20
            X.line([(-w / 2 + 14, y), (w / 2 - 14, y)], (186, 206, 236), 2, a * .9)
    if margen:
        X.line([(-w / 2 + 90, -h / 2 + 6), (-w / 2 + 90, h / 2 - 6)], (236, 150, 160), 2.5, a)
    return X


def _suave(pts, n=6):
    """Curva cerrada Catmull-Rom por los puntos (para siluetas orgánicas: dedos, palma, manga)."""
    out, k = [], len(pts)
    for i in range(k):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % k], pts[(i + 2) % k]
        for j in range(n):
            t = j / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(.5 * ((2 * p1[c]) + (-p0[c] + p2[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t2
                                   + (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * t3) for c in (0, 1)))
    return out


def _encoge(pts, k=.88, dx=-4, dy=-6):
    """La silueta encogida hacia su centro y corrida arriba-izquierda: la luz del sombreado plano, siempre DENTRO del contorno."""
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    return [(cx + (x - cx) * k + dx, cy + (y - cy) * k + dy) for x, y in pts]


def _osc(col, k=40):
    return tuple(max(0, c - k) for c in col)


def _dedo(X, x, y, w, h, sombra=PIEL_OSC, pliegue=True):
    """Dedo doblado visto de frente: cápsula con banda de sombra abajo (sombreado plano), brillo y pliegue del nudillo."""
    r = h / 2
    X.rr(x, y, w, h, r, fill=sombra, borde=None)
    X.rr(x + 2, y - h * .14, w - 8, h * .7, r * .7, fill=PIEL, borde=None)
    X.rr(x, y, w, h, r, fill=None, borde=TINTA, bw=4)
    X.line([(x - w * .18, y - h * .30), (x + w * .06, y - h * .30)], (255, 226, 196), 3)     # brillo
    if pliegue:
        X.line(arco_pts(x - w * .5 + r * 1.15, y, r * .55, 120, 240, 8), PIEL_OSC, 3)       # pliegue del nudillo


def mano(L, x, y, esc=1.0, ang=0.0, a=255, manga=AZUL, cierra=0.0):
    """Mano de caricatura con manga. Con ang=0 el brazo sale hacia abajo-derecha.
    cierra < .5 → PUÑO que agarra: (x, y) es el hueco del puño (el objeto se dibuja ANTES y queda bajo los dedos).
    cierra ≥ .5 → mano que SEÑALA/APRIETA: (x, y) es la yema del índice.
    11-dic-2026: rehecha (la de utiles_escolares eran bloques y círculos, heredada del video viejo; el usuario la pidió bien
    dibujada): silueta con curvas, dedos con sombreado plano, uña, nudillos, muñeca y manga con puño y pliegues."""
    X = Xf(L, x, y, esc * .62, ang - 32, a)
    mc = _osc(manga, 45)

    def brazo(y0):
        X.poly(_suave([(-34, y0), (78, y0), (92, y0 + 210), (-46, y0 + 210)], 4), fill=manga, borde=TINTA, w=4)
        X.line([(-10, y0 + 70), (18, y0 + 150)], mc, 4)                               # pliegues de la tela
        X.line([(52, y0 + 60), (60, y0 + 120)], mc, 4)
        X.rr(22, y0 + 6, 132, 40, 14, fill=mc, borde=TINTA, bw=4)                       # puño de la manga

    if cierra < .5:
        X.poly(_suave([(-2, 40), (44, 40), (48, 112), (-6, 112)], 4), fill=PIEL_OSC, borde=TINTA, w=4)   # muñeca
        brazo(100)
        palma = [(-30, -58), (40, -66), (84, -40), (90, 20), (70, 62), (20, 78), (-26, 62)]
        X.poly(_suave(palma), fill=PIEL_OSC, borde=None)
        X.poly(_suave(_encoge(palma)), fill=PIEL, borde=None)
        X.poly(_suave(palma), fill=None, borde=TINTA, w=4)
        X.line(arco_pts(58, 30, 26, 200, 290, 8), PIEL_OSC, 3)                         # tendón del dorso
        for i, (dy, w_, h_) in enumerate([(-38, 84, 32), (-8, 86, 32), (22, 80, 30), (50, 66, 26)]):
            _dedo(X, -28 + i * 3, dy, w_, h_)
        pul = [(74, -24), (66, -58), (26, -78), (-26, -80), (-50, -66), (-42, -52), (-8, -54), (30, -46), (48, -20)]
        X.poly(_suave(pul), fill=PIEL, borde=TINTA, w=4)                                # pulgar sobre el índice
        X.line([(40, -64), (62, -40)], PIEL_OSC, 3)
        X.rr(-30, -68, 26, 16, 7, fill=(255, 226, 214), borde=TINTA, bw=3)              # uña
    else:
        X.poly(_suave([(10, 190), (60, 190), (64, 262), (6, 262)], 4), fill=PIEL_OSC, borde=TINTA, w=4)
        brazo(250)
        palma = [(-44, 100), (40, 98), (84, 136), (84, 204), (56, 232), (0, 238), (-40, 214)]
        X.poly(_suave(palma), fill=PIEL_OSC, borde=None)
        X.poly(_suave(_encoge(palma)), fill=PIEL, borde=None)
        X.poly(_suave(palma), fill=None, borde=TINTA, w=4)
        X.rr(-22, 62, 40, 128, 20, fill=PIEL_OSC, borde=None)                             # índice estirado, en el BORDE
        X.rr(-26, 58, 28, 120, 14, fill=PIEL, borde=None)                                # de la mano (☝; centrado se
        X.rr(-22, 62, 40, 128, 20, fill=None, borde=TINTA, bw=4)                          # leía como seña grosera)
        X.rr(-22, 14, 24, 20, 9, fill=(255, 226, 214), borde=TINTA, bw=3)                 # uña
        X.line(arco_pts(-22, 76, 12, 200, 340, 8), PIEL_OSC, 3)                          # pliegues del índice
        X.line(arco_pts(-22, 104, 12, 200, 340, 8), PIEL_OSC, 3)
        for i, (dy, w_, h_) in enumerate([(134, 92, 32), (164, 88, 30), (192, 72, 26)]):
            _dedo(X, 14 + i * 2, dy, w_, h_)
        pul = [(84, 150), (70, 116), (40, 112), (18, 128), (24, 142), (46, 140), (60, 170)]
        X.poly(_suave(pul), fill=PIEL, borde=TINTA, w=4)                                # pulgar cruzado
    return X


def letrero(L, cx, cy, texto, t, t0, sub=None, tam=64, fondo=ROJO, tinta=BLANCO, ang=-3.0, salida=None):
    """Letrero «¡NO …!» de la goma: caja roja redondeada con contorno oscuro que entra con rebote."""
    u = pop(t, t0, .5)
    if salida is not None:
        u *= 1 - eo(cl(seg(t, salida, salida + .3)))
    if u <= .01:
        return
    w = ancho(L, texto, tam, "titulo") + tam * 1.0
    hh = tam * 1.45 + (tam * .62 if sub else 0)
    X = Xf(L, cx, cy, u, ang)
    X.rr(6, 8, w, hh, 18, fill=NEGRO, borde=None, a=120)
    X.rr(0, 0, w, hh, 18, fill=fondo, borde=TINTA, bw=5)
    X.txt(0, -(tam * .3 if sub else 0) + tam * .06, texto, tam, tinta, "titulo", "mm", borde=TINTA, bw=4)
    if sub:
        X.txt(0, tam * .52, sub, tam * .36, tinta, "black", "mm")


def rotulo(L, x, y, sup, titulo, t, t0, col=MARINO, tam=46):
    """«DETALLE MACROSCÓPICO / ESTRUCTURA DE …» abajo a la izquierda (letra pequeña espaciada + título)."""
    u = eo(cl(seg(t, t0, t0 + .5)))
    if u <= 0:
        return
    txt(L, x + (1 - u) * -30, y - tam * 1.05, sup.upper(), tam * .36, col, "black", "ls", 255 * u, track=3)
    txt(L, x + (1 - u) * -50, y, titulo.upper(), tam, col, "black", "ls", 255 * u)


def ficha(L, x, y, w, titulo, filas, t, t0, paso=.25):
    """Ficha azul marino con borde azul (la de «ESTADO DEL PROCESO»): titulo + filas [(texto, valor)]."""
    u = eo(cl(seg(t, t0, t0 + .4)))
    if u <= 0:
        return
    h = 92 + 52 * len(filas)
    L.rect(x, y + (1 - u) * 30, x + w, y + h + (1 - u) * 30, 16, fill=MARINO, borde=AZUL, w=4, a=240 * u)
    yy = y + (1 - u) * 30
    txt(L, x + 28, yy + 44, titulo.upper(), 30, BLANCO, "black", "ls", 255 * u)
    for i, (k, v) in enumerate(filas):
        ui = eo(cl(seg(t, t0 + .3 + i * paso, t0 + .6 + i * paso)))
        txt(L, x + 28, yy + 96 + i * 52, k.upper(), 22, GRIS_CL, "xbold", "ls", 255 * ui)
        txt(L, x + w - 28, yy + 96 + i * 52, v, 30, AMARILLO, "black", "rs", 255 * ui)


def tachar(L, x0, y0, x1, y1, u, col=ROJO, w=12):
    if u <= 0:
        return
    L.linea([(x0, y0), (lerp(x0, x1, u), lerp(y0, y1, u))], col, w)


def sello(L, cx, cy, texto, t, t0, col=ROJO, tam=54, ang=-12):
    """Sello de goma que cae (escala 1.6 → 1) con doble marco."""
    u = cl(seg(t, t0, t0 + .28))
    if u <= 0:
        return
    k = 1.6 - .6 * eo(u)
    w = ancho(L, texto, tam, "titulo") + tam * .9
    X = Xf(L, cx, cy, k, ang, 255 * u)
    X.rr(0, 0, w, tam * 1.5, 10, fill=None, borde=col, bw=7)
    X.rr(0, 0, w - 18, tam * 1.5 - 18, 6, fill=None, borde=col, bw=3)
    X.txt(0, tam * .06, texto, tam, col, "titulo", "mm")


def flecha(L, p0, p1, u, col=TINTA, w=6, cabeza=26, curva=0.0):
    if u <= 0:
        return
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    nx, ny = -(p1[1] - p0[1]), p1[0] - p0[0]
    c = (mx + nx * curva, my + ny * curva)
    pts = D.cuadratica(p0, c, p1, 40)
    sub = parcial(pts, u)
    L.linea(sub, col, w)
    if len(sub) > 2:
        (ax, ay), (bx, by) = sub[-3], sub[-1]
        an = math.atan2(by - ay, bx - ax)
        for s_ in (1, -1):
            L.linea([(bx, by), (bx - cabeza * math.cos(an + s_ * .5), by - cabeza * math.sin(an + s_ * .5))], col, w)


def titulo_grande(L, cx, cy, s, t, t0, tam=96, col=BLANCO, borde=TINTA):
    u = pop(t, t0, .5)
    if u > .01:
        X = Xf(L, cx, cy, u, 0)
        X.txt(0, 0, s, tam, col, "titulo", "mm", borde=borde, bw=7)


# ------------------------------------------------------------------ los 12 útiles (íconos planos; unidad ≈ 1 px a esc=1)
def util(L, nombre, cx, cy, esc=1.0, ang=0.0, a=255, **kw):
    X = Xf(L, cx, cy, esc, ang, a)
    f = _UTILES[nombre]
    f(X, **kw)
    return X


def _lapiz(X, col=AMARILLO, largo=420, banda=None, goma=True, punta=True):
    h = 46
    x0, x1 = -largo / 2, largo / 2
    if punta:
        X.poly([(x1 - 70, -h / 2), (x1, 0), (x1 - 70, h / 2)], fill=(236, 200, 150))      # madera
        X.poly([(x1 - 24, -h / 2 * 24 / 70), (x1, 0), (x1 - 24, h / 2 * 24 / 70)], fill=(70, 70, 80))   # grafito
    X.rr((x0 + x1 - 70) / 2 + 20, 0, largo - 110, h, 4, fill=col)
    X.line([(x0 + 40, -h / 6), (x1 - 72, -h / 6)], tuple(min(255, c + 26) for c in col), 4)
    X.line([(x0 + 40, h / 6), (x1 - 72, h / 6)], tuple(max(0, c - 30) for c in col), 4)
    if banda:
        X.rr(x1 - 130, 0, 20, h, 0, fill=banda)
    if goma:
        X.rr(x0 + 32, 0, 30, h + 4, 3, fill=GRIS_CL)                                       # virola
        X.line([(x0 + 24, -h / 2), (x0 + 24, h / 2)], GRIS, 2)
        X.line([(x0 + 40, -h / 2), (x0 + 40, h / 2)], GRIS, 2)
        X.rr(x0 + 4, 0, 30, h - 4, 10, fill=ROSA)


def _goma_disco(X, cepillo=True):
    if cepillo:
        X.rr(150, 0, 170, 34, 10, fill=(70, 120, 90))
        for i in range(9):
            X.line([(236, -14 + i * 3.5), (270, -18 + i * 4.5)], (40, 40, 40), 3)
    X.circ(0, 0, 100, fill=(238, 150, 160))
    X.circ(0, 0, 84, fill=None, borde=(214, 120, 132), w=3)
    X.circ(0, 0, 22, fill=GRIS_CL)
    X.circ(0, 0, 9, fill=GRIS)


def _pan(X):
    X.poly(D.rect_redondo(0, 10, 220, 170, 30, n=8)[:] , fill=CAFE)
    X.circ(-60, -50, 62, fill=CAFE, borde=None)
    X.circ(60, -50, 62, fill=CAFE, borde=None)
    X.poly(D.rect_redondo(0, 16, 186, 140, 22, n=8), fill=(250, 226, 170), borde=None)
    X.circ(-48, -38, 46, fill=(250, 226, 170), borde=None)
    X.circ(48, -38, 46, fill=(250, 226, 170), borde=None)
    for x, y in ((-40, 10), (20, 30), (50, -20), (-10, -40), (-60, 50), (40, 70)):
        X.circ(x, y, 5, fill=(220, 190, 130), borde=None)


def _borratintas(X):
    X.rr(0, 0, 360, 40, 18, fill=BLANCO)
    X.poly([(180, -16), (226, 0), (180, 16)], fill=GRIS_CL)
    X.rr(-190, 0, 40, 30, 10, fill=AZUL)
    X.rr(40, 0, 120, 40, 0, fill=AZUL_CL, borde=None)
    X.txt(40, 2, "INK", 22, BLANCO, "black")


def _bic(X, tapa=True, agujero=True):
    X.rr(0, 0, 400, 40, 8, fill=(214, 232, 246))
    X.line([(-190, 0), (150, 0)], AZUL, 6)                                  # cartucho de tinta
    X.poly([(200, -14), (250, 0), (200, 14)], fill=GRIS_CL)
    X.rr(-200, 0, 20, 30, 4, fill=AZUL)
    if agujero:
        X.circ(-40, -8, 5, fill=NEGRO, borde=None)
    if tapa:
        X.rr(150, 0, 140, 46, 10, fill=AZUL)
        X.rr(120, -34, 90, 16, 6, fill=AZUL)
        X.circ(214, 0, 7, fill=NEGRO, borde=None)


def _gis(X):
    X.rr(0, 0, 300, 56, 26, fill=(246, 246, 242))
    X.line([(-110, -10), (90, -10)], (226, 226, 222), 5)
    X.circ(150, 0, 18, fill=(236, 236, 230), borde=None)


def _pizarron(X, col=VERDE_PIZ, texto="2+2=4"):
    X.rr(0, 0, 400, 260, 10, fill=MADERA)
    X.rr(0, -6, 360, 210, 4, fill=col)
    X.rr(0, 118, 300, 14, 4, fill=MADERA_CL)
    if texto:
        X.txt(-60, -20, texto, 46, (236, 236, 230), "mano", "mm")


def _crayon(X, col=ROJO):
    X.poly([(150, -22), (196, 0), (150, 22)], fill=col)
    X.rr(0, 0, 300, 46, 8, fill=col)
    X.rr(10, 0, 190, 46, 0, fill=tuple(max(0, c - 40) for c in col))
    X.line([(-80, -22), (-80, 22)], AMARILLO, 4)
    X.line([(96, -22), (96, 22)], AMARILLO, 4)


def _pupitre(X, tintero=True):
    X.rr(0, -60, 380, 40, 6, fill=MADERA_CL)
    X.rr(0, 40, 340, 160, 6, fill=MADERA, borde=TINTA)
    X.line([(-150, 120), (-150, 170)], TINTA, 10)
    X.line([(150, 120), (150, 170)], TINTA, 10)
    if tintero:
        X.circ(140, -60, 16, fill=NEGRO, borde=None)


def _corrector(X):
    X.rr(0, 30, 130, 150, 26, fill=BLANCO)
    X.rr(0, -64, 90, 52, 10, fill=ROJO)
    X.rr(0, 40, 90, 60, 8, fill=(230, 236, 246))
    X.txt(0, 40, "LP", 30, AZUL, "black")


def gem_pts(esc=1.0, n=14):
    """Trazo del clip «Gem» (doble óvalo) de arriba-adentro hacia afuera; unidades ≈ 1 = ancho del clip."""
    p = [(0.22, 1.0), (0.22, 2.7)]
    p += arco_pts(0.51, 2.7, 0.29, 180, 0, n)[1:]
    p += [(0.80, 0.5)]
    p += arco_pts(0.40, 0.5, 0.40, 0, -180, n)[1:]
    p += [(0.0, 3.0)]
    p += arco_pts(0.46, 3.0, 0.46, 180, 0, n)[1:]
    p += [(0.92, 1.25)]
    return [((x - .46) * esc, (y - 1.75) * esc) for x, y in p]


def vaaler_pts(esc=1.0, n=10):
    """El sujetapapeles de la patente de Vaaler (1901): un solo lazo, rectangular, sin el segundo óvalo."""
    p = [(0.15, 0.7), (0.15, 3.1)]
    p += arco_pts(0.45, 3.1, 0.30, 180, 0, n)[1:]
    p += [(0.75, 0.4), (0.45, 0.4)]
    return [((x - .45) * esc, (y - 1.75) * esc) for x, y in p]


def _clip(X, u=1.0, col=GRIS, w=9, tam=120, forma="gem"):
    pts = gem_pts(tam) if forma == "gem" else vaaler_pts(tam)
    sub = parcial(pts, u) if u < 1 else pts
    X.line(sub, TINTA, w + 6)
    X.line(sub, col, w)
    X.line(sub, tuple(min(255, c + 60) for c in col), max(2, w * .3))


def _estuche(X, abre=0.0):
    X.rr(0, 0, 520, 220, 70, fill=MARINO)
    X.rr(0, -100 - 40 * abre, 500, 30 * (1 + abre), 14, fill=MARINO_CL)
    X.line([(-230, -100), (230, -100)], AMARILLO, 5)
    X.rr(200, -100, 40, 26, 8, fill=AMARILLO)


_UTILES = dict(lapiz=_lapiz, goma_disco=_goma_disco, pan=_pan, borratintas=_borratintas, bic=_bic, gis=_gis, pizarron=_pizarron,
               crayon=_crayon, pupitre=_pupitre, corrector=_corrector, clip=_clip, estuche=_estuche)

DOCE = [("lapiz", "LÁPIZ", {}), ("goma_disco", "GOMA REDONDA", {}), ("pan", "MIGAJÓN", {}), ("borratintas", "BORRATINTAS", {}),
        ("bic", "BOLÍGRAFO", {}), ("lapiz", "LÁPIZ AMARILLO", dict(banda=(40, 40, 40))), ("gis", "TIZA O GIS", {}),
        ("pizarron", "PIZARRÓN", {}), ("crayon", "CRAYOLA", {}), ("pupitre", "PUPITRE", {}), ("corrector", "CORRECTOR", {}),
        ("clip", "CLIP", {})]
_ESC12 = dict(lapiz=.72, goma_disco=.95, pan=.85, borratintas=.75, bic=.7, gis=.85, pizarron=.62, crayon=.85, pupitre=.6,
              corrector=.95, clip=1.0)


# ================================================================== ESCENAS (una por útil)
def esc_estuche(L, t, m):
    """ANIMACIÓN NUEVA 1 · EL ESTUCHE QUE SE REPARTE: el estuche se abre y los 12 útiles salen volando a su casilla; luego
    cada promesa del gancho se enciende (m[1..4] = lápiz, bolígrafo, corrector, clip). m[0] = se abre."""
    abre = eio(cl(seg(t, m[0], m[0] + .6)))
    sale = 1 - eo(cl(seg(t, m[0] + .4, m[0] + 1.0)))
    if sale > .01:
        util(L, "estuche", 960, 560, 1.0 * (.6 + .4 * sale), 0, 255 * sale, abre=abre)
    cols, x0, y0, dx, dy = 4, 300, 270, 440, 290
    focos = {0: m[1], 4: m[2], 10: m[3], 11: m[4]}
    for i, (nom, etq, kw) in enumerate(DOCE):
        ti = m[0] + .5 + i * .12
        u = eo(cl(seg(t, ti, ti + .55)))
        if u <= 0:
            continue
        gx, gy = x0 + (i % cols) * dx, y0 + (i // cols) * dy
        x, y = lerp(960, gx, u), lerp(560, gy, u)
        tf = focos.get(i)
        foco = pop(t, tf, .5) if tf is not None and t > tf else 0
        apaga = .35 if (t > m[1] and tf is None) else 1.0
        e = _ESC12.get(nom, .5) * (u * (1 + .35 * foco))
        if nom == "clip":
            util(L, nom, x, y - 10, 1.0, 90, 255 * apaga, u=1.0, tam=95 * u * (1 + .35 * foco))
        else:
            util(L, nom, x, y - 10, e, -8 if nom in ("lapiz", "bic", "borratintas", "crayon") else 0, 255 * apaga, **kw)
        txt(L, x, y + 112, etq, 30, BLANCO, "black", "mm", 255 * u * apaga, borde=TINTA, bw=3)
        if foco > .01:
            letrero(L, x + 120, y - 90, {0: "¡SIN PLOMO!", 4: "¡SALVAVIDAS!", 10: "¡MILLONARIA!", 11: "¡NO LO INVENTÓ!"}[i],
                    t, tf + .15, tam=38, ang=-6)
    titulo_grande(L, 960, 90, "EL ESTUCHE COMPLETO", t, m[0] + .2, tam=78, col=AMARILLO)
    return dict(fondo="mesa", zoom=1.0 + .02 * eio(cl(t / 40)))


def esc_lapiz(L, t, m):
    """El corte del lápiz: «MINA DE PLOMO» (m[0]) → se abre en dos y es GRAFITO + ARCILLA (m[1]); m[2] = arcilla/pintura."""
    abre = eio(cl(seg(t, m[1], m[1] + .8)))
    X = Xf(L, 960, 520, 2.2, -4)
    # mitad de abajo (con el corazón)
    X.rr(-30, 12 + 30 * abre, 330, 23, 0, fill=(236, 200, 150))
    X.rr(-30, 12 + 30 * abre, 330, 8, 0, fill=(60, 60, 70), borde=None)
    util(L, "lapiz", *X.p(0, 0 - 60 * abre), 2.2 * (1 - .0 * abre), -4, 255 * (1 - .75 * abre))
    if abre > 0:
        X.rr(-30, 12 + 30 * abre, 330, 10, 3, fill=(64, 64, 74))
    u0 = pop(t, m[0], .4)
    if u0 > 0 and t < m[1] + .8:
        txt(L, 960, 300, "MINA DE PLOMO", 64 * u0, BLANCO, "titulo", "mm", 255, borde=TINTA, bw=6)
    if t > m[1] + .2:
        tachar(L, 700, 300, 1220, 300, eo(cl(seg(t, m[1] + .2, m[1] + .5))))
        txt(L, 960, 300, "MINA DE PLOMO", 64, BLANCO, "titulo", "mm", 255 * (1 - cl(seg(t, m[1] + .6, m[1] + 1))), borde=TINTA, bw=6)
        letrero(L, 960, 790, "¡NO ES PLOMO!", t, m[1] + .5, sub="NI UNO SOLO, NUNCA", tam=72)
    if t > m[2]:
        ficha(L, 1290, 150, 520, "Composición real", [("grafito (carbono)", "≈ 70 %"), ("arcilla", "≈ 30 %"), ("plomo", "0 %")],
              t, m[2], .3)
    rotulo(L, 90, 1010, "detalle macroscópico", "el corazón del lápiz", t, .3)
    return dict(fondo="macro", zoom=1.0 + .03 * eio(cl(t / 20)))


def esc_linea_tiempo(L, t, m, hitos=None):
    """ANIMACIÓN NUEVA 2 · LÍNEA DE TIEMPO QUE DIBUJA EL PROPIO LÁPIZ: un lápiz recorre la hoja trazando la línea y en cada
    marca de la voz planta un hito con su dibujito. hitos = [(año, texto, dibujo)]; m[i] = cuándo llega al hito i."""
    hitos = hitos or [("~1550", "BORROWDALE: «PLOMO NEGRO»", "mina"), ("SIGLO XVII", "MOLDES DE BALAS DE CAÑÓN", "bala"),
                      ("1779", "¡ES CARBONO!", "atomo"), ("1789", "«GRAFITO» = ESCRIBIR", "griego")]
    hoja(L, 960, 560, 1640, 760, -1.5, rayada=True, margen=True)
    xs = [470 + i * (1040 / max(1, len(hitos) - 1)) for i in range(len(hitos))]
    y = 600
    # avance del lápiz: entre hitos según las marcas
    tiempos = [m[i] for i in range(len(hitos))]
    xp = xs[0] - 160
    for i, ti in enumerate(tiempos):
        if t >= ti:
            xp = xs[i]
            if i + 1 < len(tiempos):
                xp = lerp(xs[i], xs[i + 1], eio(cl(seg(t, tiempos[i + 1] - .9, tiempos[i + 1]))))
    if t < tiempos[0]:
        xp = lerp(xs[0] - 160, xs[0], eio(cl(seg(t, tiempos[0] - .8, tiempos[0]))))
    L.linea([(xs[0] - 160, y), (xp, y)], TINTA, 7)
    for i, (anio, texto, dib) in enumerate(hitos):
        u = pop(t, tiempos[i], .45)
        if u <= 0:
            continue
        x = xs[i]
        L.circulo(x, y, 16 * u, fill=ROJO, borde=TINTA, w=4)
        arriba = i % 2 == 0
        yt = y - 200 if arriba else y + 190
        txt(L, x, yt - 52, anio, 46 * u, ROJO, "titulo", "mm", borde=TINTA, bw=0)
        txt(L, x, yt + 4, texto, 30 * u, TINTA, "black", "mm")
        _dibujito(L, dib, x, yt + (90 if arriba else -120) + (0 if arriba else 0), u, t)
    util(L, "lapiz", xp + 150, y - 70, .7, 205, 255)
    return dict(fondo="mesa", zoom=1.0 + .02 * eio(cl(t / 30)))


def _dibujito(L, dib, x, y, u, t):
    X = Xf(L, x, y, u, 0)
    if dib == "mina":
        X.poly([(-90, 40), (-40, -40), (10, 0), (50, -50), (100, 40)], fill=(120, 150, 110))
        X.rr(0, 20, 50, 44, 22, fill=NEGRO)
        X.line([(-10, 42), (10, 42)], AMARILLO, 3)
    elif dib == "bala":
        X.circ(-30, 10, 30, fill=NEGRO)
        X.rr(50, 10, 80, 70, 8, fill=(60, 60, 70))
        X.circ(50, 10, 22, fill=(30, 30, 36), borde=None)
    elif dib == "atomo":
        for k in range(3):
            pts = [(70 * math.cos(a) * math.cos(k * 1.05) - 24 * math.sin(a) * math.sin(k * 1.05),
                    70 * math.cos(a) * math.sin(k * 1.05) + 24 * math.sin(a) * math.cos(k * 1.05)) for a in np.linspace(0, 6.3, 40)]
            X.line(pts, AZUL, 3)
        X.circ(0, 0, 18, fill=NEGRO)
        X.txt(0, 1, "C", 22, BLANCO, "black")
    elif dib == "griego":
        X.txt(0, 0, "γράφειν", 48, TINTA, "mano")
    elif dib == "goma":
        util(L, "goma_disco", x, y, .4 * u, 0, cepillo=False)
    elif dib == "azufre":
        for k in range(6):
            X.circ(-50 + k * 20, (k % 2) * 16, 12, fill=AMARILLO)


def _hex_capa(L, cx, cy, r, filas, cols, col, a, ang=0.0, w=3.0):
    """Capa de grafeno vista desde arriba (panal de hexágonos) con nodos."""
    X = Xf(L, cx, cy, 1, ang, a)
    for i in range(filas):
        for j in range(cols):
            x = (j - cols / 2) * r * 1.73 + (i % 2) * r * .866
            y = (i - filas / 2) * r * 1.5
            pts = [(x + r * math.cos(math.radians(30 + 60 * k)), y + r * math.sin(math.radians(30 + 60 * k))) for k in range(7)]
            X.line(pts, col, w)


def esc_grafito(L, t, m):
    """GRAFITO = capas de carbono que se deslizan (m[0]) · primo del DIAMANTE (m[1]) · la pintura de afuera sí llevaba plomo (m[2])."""
    desl = eio(cl(seg(t, m[0], m[0] + 1.2))) * 60 * math.sin(max(0, t - m[0]) * 1.4)
    for k in range(4):
        _hex_capa(L, 560 + desl * (1 if k % 2 else -1) * (k + 1) / 3, 300 + k * 90, 34, 3, 9, [AZUL, AZUL_CL][k % 2], 230, 0, 4)
    txt(L, 560, 690, "GRAFITO: CAPAS DE CARBONO", 34, TINTA, "black")
    txt(L, 560, 734, "se deslizan y dejan la marca en el papel", 24, MARINO, "bold")
    u = pop(t, m[1], .5)
    if u > 0:
        X = Xf(L, 1380, 420, u * 1.1, 0)
        pts = [(0, -150), (120, -40), (0, 170), (-120, -40)]
        X.poly(pts, fill=(200, 236, 255))
        X.poly([(0, -150), (120, -40), (0, -40)], fill=(236, 250, 255))
        X.line([(-120, -40), (120, -40)], TINTA, 3)
        X.line([(0, -150), (0, 170)], (150, 200, 230), 2)
        txt(L, 1380, 650, "PRIMO: EL DIAMANTE", 34 * u, TINTA, "black")
        txt(L, 1380, 694, "también es carbono puro", 24 * u, MARINO, "bold")
    if t > m[2]:
        u2 = pop(t, m[2], .5)
        X = Xf(L, 1380, 880, u2, -6)
        util(L, "lapiz", 1380, 880, .9 * u2, -6, banda=None)
        L.circulo(1520, 860, 46 * u2, fill=None, borde=ROJO, w=6)
        txt(L, 1150, 960, "PINTURA VIEJA DE AFUERA: AQUÍ SÍ HABÍA PLOMO", 26 * u2, ROJO, "black", "mm", borde=BLANCO, bw=3)
    rotulo(L, 90, 1010, "detalle macroscópico", "plomo no: carbono", t, .3)
    return dict(fondo="macro")


def esc_goma_maquina(L, t, m):
    """ANIMACIÓN NUEVA 3 · CORRIGE UNA SOLA LETRA: hoja en el rodillo con «ESCRIVIR», la goma de disco entra (m[0]), su filo
    borra solo la V (m[1]) y se teclea la B; el cepillo barre las migas fuera (m[2]); acercamiento al remache (m[3])."""
    hoja(L, 960, 640, 1100, 760, 0, col=PAPEL)
    L.rect(330, 220, 1590, 300, 30, fill=(50, 50, 60), borde=TINTA, w=4)                  # rodillo
    L.rect(300, 236, 340, 284, 10, fill=GRIS)
    L.rect(1580, 236, 1620, 284, 10, fill=GRIS)
    palabra, xs0, yl = "ESCRIVIR", 590, 480
    borra = cl(seg(t, m[1], m[1] + 1.1))
    for i, ch in enumerate(palabra):
        x = xs0 + i * 100
        if i == 5:
            a = 255 * (1 - borra)
            if a > 2:
                txt(L, x, yl, "V", 120, (30, 30, 50), "maquina", "mm", a)
            if t > m[1] + 1.4:
                txt(L, x, yl, "B", 120, (30, 30, 50), "maquina", "mm", 255 * cl(seg(t, m[1] + 1.4, m[1] + 1.5)))
        else:
            txt(L, x, yl, ch, 120, (30, 30, 50), "maquina", "mm")
    # migas
    if t > m[1]:
        barre = eio(cl(seg(t, m[2], m[2] + 1.0)))
        rng = np.random.default_rng(4)
        for k in range(14):
            dx, dy = rng.uniform(-50, 50), rng.uniform(30, 90)
            x = xs0 + 5 * 100 + dx + barre * (700 + k * 20)
            L.circulo(x, yl + dy, rng.uniform(3, 7), fill=(230, 130, 150), a=255 * (1 - barre))
    # la goma de disco
    if t < m[1]:
        gx = lerp(1900, xs0 + 5 * 100 + 40, eio(cl(seg(t, m[0], m[0] + .9))))
        gy, ga = yl - 10, 30
    else:
        gx = xs0 + 5 * 100 + 40 + 24 * math.sin((t - m[1]) * 20) * (1 - cl(seg(t, m[1] + 1.0, m[1] + 1.2)))
        gy, ga = yl - 10, 30
        if t > m[1] + 1.2:
            gx = lerp(gx, 1500, eio(cl(seg(t, m[1] + 1.2, m[1] + 1.8))))
            ga = lerp(30, 0, eio(cl(seg(t, m[1] + 1.2, m[1] + 1.8))))
    if t > m[2]:                                     # gira para barrer con el cepillo
        ga = lerp(ga, 180, eio(cl(seg(t, m[2] - .3, m[2] + .2))))
        gx = lerp(gx, xs0 + 5 * 100 - 250 + 700 * eio(cl(seg(t, m[2], m[2] + 1.0))), cl(seg(t, m[2] - .3, m[2])))
    util(L, "goma_disco", gx, gy - 140, 1.1, ga)
    if t > m[0]:
        letrero(L, 1460, 860, "¡ERA PARA LA MÁQUINA!", t, m[0] + .4, tam=54, salida=m[3] - .2)
    z = 1.0
    if t > m[3]:
        u = eio(cl(seg(t, m[3], m[3] + .9)))
        z = 1 + 1.4 * u
        txt(L, gx, gy - 140 + 150, "REMACHE", 40, BLANCO, "titulo", "mm", 255 * u, borde=TINTA, bw=4)
        return dict(fondo="mesa", zoom=z, cx=lerp(.5, cl(gx / W), u), cy=lerp(.5, cl((gy - 140) / H), u))
    return dict(fondo="mesa", zoom=z)


def esc_pan(L, t, m):
    """ANIMACIÓN NUEVA 4 · EL TERMÓMETRO DEL CAUCHO: migajón que borra (m[0]) → se vuelve cubo de caucho «RUBBER» (m[1]) →
    con calor se derrite y con frío se raja (m[2]) → azufre (Goodyear 1839) y queda estable (m[3])."""
    hoja(L, 700, 560, 880, 640, -3, rayada=True)
    # garabato de lápiz que se borra
    borra = cl(seg(t, m[0], m[0] + 1.6))
    pts = [(420 + k * 14, 520 + 40 * math.sin(k * .9) + (k % 3) * 8) for k in range(36)]
    L.linea(pts, (90, 90, 100), 5, 255 * (1 - borra))
    # la mano con el migajón (antes de convertirse en caucho)
    fase_pan = t < m[1]
    if fase_pan:
        bx = 600 + 180 * math.sin(max(0, t - m[0]) * 7) * (1 if borra < 1 else 0)
        L.circulo(bx, 540, 44, fill=(250, 226, 170), borde=TINTA, w=3)
        mano(L, bx + 30, 560, 1.1, 0)
        txt(L, 700, 160, "MIGAJÓN DE PAN", 60, BLANCO, "titulo", "mm", 255 * cl(seg(t, 0, .4)), borde=TINTA, bw=6)
    else:
        u = eo(cl(seg(t, m[1], m[1] + .6)))
        cx, cy = lerp(600, 1380, u), lerp(540, 520, u)
        tam = lerp(88, 230, u)
        calor = eio(cl(seg(t, m[2], m[2] + 1.2))) * (1 - cl(seg(t, m[3], m[3] + .8)))
        frio = eio(cl(seg(t, m[2] + 1.6, m[2] + 2.6))) * (1 - cl(seg(t, m[3], m[3] + .8)))
        col = (196, 150, 96) if t < m[3] else (lerp(196, 120, 1), 0, 0)
        col = (196, 150, 96)
        X = Xf(L, cx, cy, 1, 0)
        if calor > 0:                                   # se derrite: gotas
            for k in range(5):
                X.rr(-tam / 2 + 20 + k * (tam - 40) / 4, tam / 2 + 40 * calor * (1 + k % 2), 28, 70 * calor, 14, fill=col)
        X.rr(0, 0, tam, tam * (1 - .15 * calor), 22 * (1 + calor), fill=col)
        if frio > 0:                                    # se raja
            X.line([(-tam * .3, -tam / 2), (-tam * .1, -tam * .1), (-tam * .25, tam * .1), (0, tam / 2)], TINTA, 5 * frio)
            X.line([(tam * .2, -tam / 2), (tam * .1, 0)], TINTA, 4 * frio)
        txt(L, cx, cy - tam / 2 - 60, "RUBBER", 70 * u, BLANCO, "titulo", "mm", borde=TINTA, bw=6)
        txt(L, cx, cy - tam / 2 - 14, "= «LA QUE FROTA»", 28 * u, TINTA, "black")
        if t > m[2]:
            # termómetro
            th = cl(seg(t, m[2], m[2] + 1.2)) - cl(seg(t, m[2] + 1.6, m[2] + 2.6))
            L.rect(1680, 300, 1730, 760, 25, fill=BLANCO, borde=TINTA, w=4)
            L.circulo(1705, 790, 46, fill=ROJO if th > .2 else AZUL, borde=TINTA, w=4)
            nivel = 520 - 200 * th
            L.rect(1692, nivel, 1718, 770, 12, fill=ROJO if th > .2 else AZUL)
            et = "CALOR: PEGAJOSO" if (t < m[2] + 1.5) else "FRÍO: DURO COMO PIEDRA"
            if t < m[3]:
                txt(L, 1380, 840, et, 40, BLANCO, "titulo", "mm", borde=TINTA, bw=5)
        if t > m[3]:
            u3 = cl(seg(t, m[3], m[3] + 1.0))
            rng = np.random.default_rng(9)
            for k in range(16):
                x0, y0 = rng.uniform(1100, 1660), rng.uniform(220, 860)
                L.circulo(lerp(x0, cx + rng.uniform(-80, 80), u3), lerp(y0, cy + rng.uniform(-80, 80), u3), 12 * (1 - u3 * .7),
                          fill=AMARILLO, borde=TINTA, w=2)
            letrero(L, 1380, 860, "AZUFRE + CALOR = ESTABLE", t, m[3] + .8, sub="GOODYEAR, 1839", tam=46)
    return dict(fondo="mesa")


def esc_lija(L, t, m):
    """Burla a drakonolus: lija sobre la mesa con una mancha → la mancha se va (m[0]) → y la mesa también (m[1])."""
    mancha = 1 - cl(seg(t, m[0], m[0] + 1.0))
    hoyo = eo(cl(seg(t, m[1], m[1] + .5)))
    if mancha > 0:
        L.circulo(960, 560, 130, fill=(92, 56, 30), a=200 * mancha)
        L.circulo(1040, 610, 60, fill=(92, 56, 30), a=200 * mancha)
    if hoyo > 0:
        X = Xf(L, 980, 580, hoyo, 0)
        pts = [(170 * math.cos(a) * (1 + .18 * math.sin(a * 5)), 120 * math.sin(a) * (1 + .18 * math.cos(a * 7)))
               for a in np.linspace(0, 6.28, 40)]
        X.poly(pts, fill=(20, 14, 10), borde=(70, 40, 20), w=8)
        for k in range(8):
            a = k * .8
            X.line([(180 * math.cos(a), 130 * math.sin(a)), (230 * math.cos(a + .1), 170 * math.sin(a + .1))], (200, 160, 110), 6)
    vaiven = 130 * math.sin(t * 8) if t < m[1] else 0
    X = Xf(L, 960 + vaiven, 560 - 160 * hoyo, 1, -10)
    X.rr(0, 0, 360, 200, 14, fill=(190, 150, 90))
    for k in range(60):
        X.circ(-160 + (k * 53) % 320, -80 + (k * 29) % 160, 3, fill=(140, 100, 60), borde=None)
    X.rr(0, -110, 300, 40, 10, fill=AZUL)
    txt(L, 960, 140, "LIJA", 70, BLANCO, "titulo", "mm", borde=TINTA, bw=6)
    if t > m[1]:
        letrero(L, 960, 900, "¡LA MESA TAMBIÉN!", t, m[1] + .3, tam=72)
    return dict(fondo="mesa", zoom=1.0 + .25 * hoyo)


def esc_borratintas(L, t, m):
    """ANIMACIÓN NUEVA 5 · LA TINTA QUE SIGUE AHÍ: la punta blanca pasa sobre «Querida maestra» (m[0]) y las letras quedan
    como fantasma punteado; macro de la molécula (m[1]) que al llegar el sulfito (m[2]) se tuerce y se vuelve transparente;
    la otra punta escribe encima con otra tinta (m[3])."""
    hoja(L, 560, 560, 860, 720, -2, rayada=True, margen=True)
    pal = "Querida maestra"
    pasa = cl(seg(t, m[0], m[0] + 1.6))
    x0, y0 = 220, 470
    for i, ch in enumerate(pal):
        x = x0 + i * 42
        borrado = cl((pasa * len(pal) - i) / 1.5)
        txt(L, x, y0, ch, 64, (40, 70, 200), "mano", "mm", 255 * (1 - .9 * borrado))
        if borrado > .5:
            txt(L, x, y0, ch, 64, (150, 170, 230), "mano", "mm", 70)
    if 0 < pasa < 1:
        util(L, "borratintas", x0 + pasa * 42 * len(pal) + 150, y0 - 40, 1.0, -28)
    if pasa >= 1:
        txt(L, 560, 580, "SIGUE AHÍ… INVISIBLE", 44, ROJO, "titulo", "mm", 255 * cl(seg(t, m[0] + 1.7, m[0] + 2.0)), borde=TINTA, bw=3)
    if t > m[3]:
        ue = cl(seg(t, m[3], m[3] + 1.4))
        s = "Querido profe"
        n = int(len(s) * ue)
        txt(L, 220, 680, s[:n], 64, (20, 20, 60), "mano", "ls")
    # macro de la molécula
    u = pop(t, m[1], .5)
    if u > 0:
        cx, cy = 1400, 470
        L.circulo(cx, cy, 300 * u, fill=AMARILLO_CL, borde=TINTA, w=6)
        tuerce = eio(cl(seg(t, m[2] + .3, m[2] + 1.2)))
        colm = tuple(int(lerp(c, 236, tuerce)) for c in (40, 80, 220))
        for k in range(3):
            a = math.radians(-90 + k * 120)
            rx, ry = cx + 150 * u * math.cos(a), cy + 150 * u * math.sin(a)
            L.linea([(cx, cy), (rx, ry)], TINTA, 6)
            X = Xf(L, rx, ry, u * (1 - .45 * tuerce * (k != 0)), math.degrees(a) + 30 + 40 * tuerce * k)
            X.poly([(70 * math.cos(math.radians(60 * j)), 70 * math.sin(math.radians(60 * j))) for j in range(6)],
                   fill=colm, borde=TINTA, w=4)
        L.circulo(cx, cy, 22 * u, fill=NEGRO)
        txt(L, cx, cy + 340 * u, "AZUL" if tuerce < .5 else "TRANSPARENTE", 46 * u, MARINO, "titulo", "mm")
        if t > m[2]:
            u2 = eo(cl(seg(t, m[2], m[2] + .8)))
            sx, sy = lerp(1840, cx + 60, u2), lerp(160, cy - 40, u2)
            L.circulo(sx, sy, 54, fill=AMARILLO, borde=TINTA, w=4)
            txt(L, sx, sy, "SO₃", 34, TINTA, "black")
            txt(L, sx, sy + 82, "SULFITO", 26, TINTA, "black", "mm", 255 * (1 - u2 * .0))
    rotulo(L, 90, 1010, "detalle molecular", "el colorante de la tinta azul", t, m[1])
    return dict(fondo="mesa")


def esc_bic(L, t, m):
    """ANIMACIÓN NUEVA 6 · LOS DOS AGUJEROS: tapa gigante con el aire pasando por su agujero (m[0]); ficha de la norma (m[1]);
    agujero del cuerpo con la presión igualada (m[2]); en el avión, sin agujero gotea (m[3]); mordidas + sello (m[4])."""
    fase2 = t > m[2] - .3
    if not fase2:
        X = Xf(L, 760, 540, 3.0, 0)
        X.rr(0, 0, 340, 120, 30, fill=AZUL)
        X.rr(-40, -86, 220, 44, 16, fill=AZUL)
        X.circ(130, 0, 18, fill=NEGRO, borde=None)
        if t > m[0]:
            off = (t - m[0]) * 220
            for k in range(3):
                pts = [(x, 540 + (k - 1) * 22 + 10 * math.sin((x + off) / 40)) for x in np.linspace(1050, 1450, 30)]
                L.discontinua([(1600 - (p[0] - 1050), p[1]) for p in pts][::-1], AZUL_CL, 8, 255, 30, 20, off)
            txt(L, 1520, 420, "PASA EL AIRE", 56, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[0], m[0] + .4)), borde=TINTA, bw=6)
        if t > m[1]:
            ficha(L, 1250, 680, 560, "Norma internacional", [("tapas de bolígrafo", "ISO 11540"), ("con paso de aire", "SÍ")],
                  t, m[1], .3)
        return dict(fondo="sol", zoom=1.0 + .04 * eio(cl(t / 10)))
    u = eo(cl(seg(t, m[2] - .3, m[2] + .5)))
    util(L, "bic", 960, 520, 3.2 * u, 0, tapa=False)
    L.circulo(960 - 40 * 3.2, 520 - 8 * 3.2, 46 * u, fill=None, borde=ROJO, w=6)
    if t > m[2] + .3:
        for k in range(2):
            s_ = 1 if k else -1
            flecha(L, (838, 520 - 8 * 3.2 + s_ * 160), (838, 520 - 8 * 3.2 + s_ * 50), cl(seg(t, m[2] + .3, m[2] + .8)), AZUL, 8)
        txt(L, 960, 230, "PRESIÓN DENTRO = PRESIÓN FUERA", 52, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[2] + .5, m[2] + .9)),
            borde=TINTA, bw=6)
    if t > m[3] and t < m[4]:
        u3 = pop(t, m[3], .5)
        X = Xf(L, 1560, 820, u3, -10)
        X.poly([(-140, 0), (120, -14), (150, 0), (120, 14)], fill=BLANCO)
        X.poly([(-20, 0), (40, -80), (60, -80), (30, 0)], fill=GRIS_CL)
        X.poly([(-20, 0), (40, 80), (60, 80), (30, 0)], fill=GRIS_CL)
        for k in range(3):
            yy = (t - m[3]) * 120 % 90
            L.circulo(1200 + k * 30, 700 + yy + k * 20, 12, fill=AZUL, borde=TINTA, w=2)
        txt(L, 1560, 960, "SIN AGUJERO: GOTEA", 40, BLANCO, "titulo", "mm", 255 * u3, borde=TINTA, bw=5)
    if t > m[4]:
        u4 = pop(t, m[4], .5)
        X = Xf(L, 960, 760, 2.0 * u4, 0)
        X.rr(0, 0, 160, 56, 12, fill=AZUL)
        for k in range(5):
            X.poly([(-60 + k * 30, -28), (-48 + k * 30, -12), (-36 + k * 30, -28)], fill=(20, 40, 120), borde=None)
        sello(L, 1330, 880, "DISPOSITIVO DE SEGURIDAD", t, m[4] + .5, tam=58)
    return dict(fondo="sol")


def esc_amarillo(L, t, m):
    """ANIMACIÓN NUEVA 7 · EL AMARILLO CONTAGIOSO: el lápiz de lujo de 1890 brilla (m[0]); dos teorías con sello «SIN PRUEBA»
    (m[1]); una fila de lápices de colores se vuelve amarilla uno a uno (m[2]); el lápiz barato «disfrazado de lujo» (m[3])."""
    if t < m[2]:
        u = pop(t, m[0], .5)
        util(L, "lapiz", 960, 330, 1.8 * u, -6, banda=(30, 30, 30))
        X = Xf(L, 960 + 300 * u, 280, u, 0)
        X.poly([(0, -40), (24, 0), (0, 40), (-24, 0)], fill=(220, 250, 255))
        txt(L, 960, 490, "KOH-I-NOOR · 1890 · LÁPIZ DE LUJO", 44 * u, TINTA, "titulo", "mm")
        if t > m[1]:
            for k, (tt, col) in enumerate((("¿AUSTRIA?", ((30, 30, 30), AMARILLO)), ("¿CHINA?", ((200, 40, 40), AMARILLO)))):
                uk = pop(t, m[1] + k * 1.2, .5)
                x = 640 + k * 640
                L.rect(x - 220, 640, x + 220, 960, 18, fill=PAPEL, borde=TINTA, w=4, a=255 * min(1, uk * 2))
                if uk > 0:
                    L.rect(x - 160, 690, x + 160, 760, 6, fill=col[0])
                    L.rect(x - 160, 760, x + 160, 830, 6, fill=col[1])
                    txt(L, x, 890, tt, 52 * uk, TINTA, "titulo")
                    sello(L, x + 60, 760, "SIN PRUEBA", t, m[1] + k * 1.2 + .6, tam=40)
        return dict(fondo="sol")
    cols = [ROJO, AZUL, VERDE, (140, 80, 200), (240, 130, 40), (60, 60, 70), (230, 90, 170), (40, 170, 190)]
    for i, c in enumerate(cols):
        ui = eio(cl(seg(t, m[2] + .3 + i * .25, m[2] + .6 + i * .25)))
        col = tuple(int(lerp(a, b, ui)) for a, b in zip(c, AMARILLO))
        util(L, "lapiz", 340 + i * 177, 560, .95, 90, 255, col=col)
    txt(L, 960, 170, "TODOS COPIARON EL AMARILLO", 64, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[2], m[2] + .4)), borde=TINTA, bw=6)
    if t > m[3]:
        u = pop(t, m[3], .5)
        X = Xf(L, 340 + 7 * 177, 300, u, 0)
        X.rr(0, -40, 120, 90, 6, fill=NEGRO)
        X.rr(0, 6, 180, 20, 6, fill=NEGRO)
        X.circ(30, 200, 34, fill=None, borde=AMARILLO, w=6)
        letrero(L, 1300, 920, "DISFRAZADO DE LUJO", t, m[3] + .3, tam=56)
    return dict(fondo="sol")


def esc_gis(L, t, m):
    """ANIMACIÓN NUEVA 8 · EL MICROSCOPIO QUE DESMIENTE: algas en el ocular = tiza de verdad (m[0]); el palito del salón (m[1])
    abierto por dentro es YESO (m[2]); la palabra «gis» ← gypsum = yeso (m[3]); marcador México 1 – Mundo 0 (m[4])."""
    u0 = pop(t, m[0], .5)
    if u0 > 0 and t < m[1] + .5:
        cx, cy = 960, 520
        L.circulo(cx, cy, 380 * u0, fill=(214, 236, 230), borde=TINTA, w=10)
        rng = np.random.default_rng(5)
        for k in range(14):
            x, y = cx + rng.uniform(-260, 260) * u0, cy + rng.uniform(-260, 260) * u0
            r = rng.uniform(26, 46) * u0
            dr = 5 * math.sin(t * 1.5 + k)
            for j in range(10):
                a = j * .628 + t * .2
                L.circulo(x + (r * .7) * math.cos(a), y + dr + (r * .7) * math.sin(a), r * .38, fill=(246, 246, 240), borde=GRIS, w=2)
            L.circulo(x, y + dr, r * .35, fill=(226, 230, 226), borde=GRIS, w=2)
        rotulo(L, 90, 1010, "al microscopio", "tiza de verdad: algas marinas", t, m[0])
        return dict(fondo="macro")
    util(L, "pizarron", 960, 470, 2.4, 0)
    ab = eio(cl(seg(t, m[2], m[2] + .8)))
    gx, gy = 960, 860
    if ab <= 0:
        util(L, "gis", gx, gy, 1.4, -8)
    else:
        X = Xf(L, gx, gy, 1.4, -8)
        X.rr(-90 - 40 * ab, 0, 150, 56, 26, fill=(246, 246, 242))
        X.rr(90 + 40 * ab, 0, 150, 56, 26, fill=(246, 246, 242))
        for k in range(9):
            X.poly([(-30 + k * 7, -24), (-24 + k * 7, 0), (-30 + k * 7, 24), (-36 + k * 7, 0)], fill=(220, 226, 236), w=2)
        letrero(L, 1460, 820, "¡ES YESO!", t, m[2] + .4, sub="EL DE LA TABLAROCA", tam=60)
    if t > m[3]:
        u = eo(cl(seg(t, m[3], m[3] + .6)))
        L.rect(380, 220, 1540, 620, 20, fill=VERDE_PIZ, a=255 * u)
        for k, (pal, x) in enumerate((("GIS", 560), ("GYPSUM", 960), ("YESO", 1360))):
            uk = eo(cl(seg(t, m[3] + .3 + k * .5, m[3] + .7 + k * .5)))
            txt(L, x, 420, pal, 92, (240, 240, 232), "titulo", "mm", 255 * uk)
            if k < 2:
                txt(L, x + 200, 420, "←" if k == 0 else "=", 70, AMARILLO, "titulo", "mm", 255 * uk)
        txt(L, 960, 540, "DEL LATÍN «GYPSUM»: YESO", 32, AMARILLO, "black", "mm", 255 * cl(seg(t, m[3] + 1.6, m[3] + 2)))
    if t > m[4]:
        letrero(L, 960, 980, "MÉXICO 1 · MUNDO 0", t, m[4] + .2, tam=58, fondo=VERDE)
    return dict(fondo="mesa")


def esc_pizarron(L, t, m):
    """ANIMACIÓN NUEVA 9 · LAS TRES ETIQUETAS QUE MIENTEN: roca de pizarra (m[0]) → «BLACKBOARD» negro (m[1]) → pasa a verde (m[2])
    con medidor de reflejo (m[3]) → burla a Teresa: tres etiquetas tachadas en cadena (m[4])."""
    if t < m[1]:
        u = pop(t, min(.15, m[0]), .5)                 # 9-dic: la roca entra al abrir (antes: mesa vacía 4 s)
        X = Xf(L, 960, 540, u, -4)
        for k in range(5):
            X.poly([(-300 + k * 12, -100 + k * 46), (300 + k * 10, -130 + k * 46), (310 + k * 10, -90 + k * 46), (-290 + k * 12, -60 + k * 46)],
                   fill=(70 + k * 8, 76 + k * 8, 90 + k * 8))
        txt(L, 960, 300, "PIZARRA: UNA ROCA", 70 * pop(t, m[0], .5), BLANCO, "titulo", "mm", borde=TINTA, bw=6)
        return dict(fondo="mesa")
    verde = eio(cl(seg(t, m[2], m[2] + 1.0)))
    col = tuple(int(lerp(a, b, verde)) for a, b in zip((30, 30, 34), VERDE_PIZ))
    util(L, "pizarron", 960, 470, 3.2, 0, col=col, texto=None if t > m[4] else "2+2=4")
    if t < m[4]:
        txt(L, 960, 130, "BLACKBOARD = TABLERO NEGRO" if verde < .5 else "…PERO ES VERDE", 58, BLANCO, "titulo", "mm", borde=TINTA, bw=6)
        if t > m[3]:
            u = eo(cl(seg(t, m[3], m[3] + .6)))
            L.circulo(760, 380, 120 * (1 - verde * .7) * u, fill=BLANCO, a=110)
            ficha(L, 1350, 760, 480, "Reflejo de la luz", [("negro brillante", "ALTO"), ("verde mate", "BAJO")], t, m[3], .3)
    if t > m[4]:
        for k, (a_, b_) in enumerate((("TABLERO NEGRO", "es verde"), ("PIZARRA", "ya no es roca"), ("TIZA", "es yeso"))):
            tk = m[4] + k * 1.3
            uk = pop(t, tk, .4)
            y = 300 + k * 150
            txt(L, 900, y, a_, 66 * uk, (240, 240, 232), "titulo", "rm")
            tachar(L, 900 - ancho(L, a_, 66, "titulo") - 10, y, 910, y, eo(cl(seg(t, tk + .4, tk + .7))))
            txt(L, 960, y, b_, 52 * uk, AMARILLO, "mano", "lm", 255 * cl(seg(t, tk + .6, tk + .9)))
    return dict(fondo="mesa")


def esc_crayola(L, t, m):
    """ANIMACIÓN NUEVA 10 · LA PALABRA QUE SE ARMA: CRAIE (tiza) + OLA (aceitosa) se juntan en CRAYOLA (m[0], m[1]); «TIZA ACEITOSA»
    (m[2]); el crayón dice TIZA, se tacha y queda CERA DE PARAFINA (m[3]); burla tierna a las gomas mordidas (m[4])."""
    junta = eio(cl(seg(t, m[1] + .3, m[1] + 1.1)))
    u0 = pop(t, m[0], .5)
    if u0 > 0:
        txt(L, lerp(560, 760, junta), 330, "CRAIE", 120 * u0, BLANCO, "titulo", "mm", borde=TINTA, bw=8)
        txt(L, lerp(560, 760, junta), 420, "(tiza, en francés)", 30 * u0 * (1 - junta), TINTA, "black")
    u1 = pop(t, m[1], .5)
    if u1 > 0:
        txt(L, lerp(1360, 1140, junta), 330, "OLA", 120 * u1, AMARILLO, "titulo", "mm", borde=TINTA, bw=8)
        txt(L, lerp(1360, 1140, junta), 420, "(de oleaginosa: aceitosa)", 30 * u1 * (1 - junta), TINTA, "black")
    if t > m[2]:
        letrero(L, 960, 520, "= TIZA ACEITOSA", t, m[2], tam=64, fondo=AZUL)
    cols = [ROJO, AZUL, VERDE, AMARILLO, (140, 80, 200), (240, 130, 40), (60, 40, 30), NEGRO]
    for i, c in enumerate(cols):
        ui = pop(t, .2 + i * .1, .4)
        util(L, "crayon", 250 + i * 205, 880, .62 * ui, -70, col=c)
    if t > m[3]:
        L.rect(560, 600, 1360, 740, 20, fill=BLANCO, borde=TINTA, w=4)
        txt(L, 760, 670, "TIZA", 64, ROJO, "titulo", "mm")
        tachar(L, 680, 670, 840, 670, eo(cl(seg(t, m[3] + .3, m[3] + .6))), TINTA, 10)
        txt(L, 1100, 670, "CERA DE PARAFINA", 44, TINTA, "titulo", "mm", 255 * cl(seg(t, m[3] + .6, m[3] + 1.0)))
    if t > m[4]:
        u = pop(t, m[4], .5)
        X = Xf(L, 1640, 240, 1.2 * u, 12)
        X.rr(0, 0, 220, 110, 24, fill=(255, 160, 190))
        X.circ(100, -50, 34, fill=None, borde=None)
        L.circulo(*X.p(110, -40), 34 * u, fill=(250, 196, 38))
        txt(L, 1640, 340, "OLOR A FRESA = MORDIDA", 30 * u, TINTA, "black")
    return dict(fondo="sol", zoom=1.0 + .02 * eio(cl(t / 20)))


def esc_pupitre(L, t, m):
    """ANIMACIÓN NUEVA 11 · EL AGUJERO DEL PUPITRE: el tintero baja al agujero (m[0]); la plumilla moja y escribe (m[1]); llega
    el bolígrafo y el tintero desaparece (m[2]); la trenza de la niña de adelante (m[3])."""
    L.rect(260, 160, 1660, 960, 24, fill=MADERA_CL, borde=TINTA, w=6)
    for k in range(9):
        L.linea([(280, 220 + k * 84), (1640, 230 + k * 84 + 10 * math.sin(k))], MADERA, 3)
    hx, hy = 1420, 300
    L.circulo(hx, hy, 66, fill=(40, 26, 16), borde=TINTA, w=5)
    tint = eo(cl(seg(t, m[0], m[0] + .8))) * (1 - eo(cl(seg(t, m[2] + .4, m[2] + 1.0))))
    if tint > 0:
        L.circulo(hx, hy - 260 * (1 - tint), 62 * tint, fill=(170, 200, 220), borde=TINTA, w=4)
        L.circulo(hx, hy - 260 * (1 - tint), 40 * tint, fill=(20, 30, 90))
    hoja(L, 760, 600, 720, 520, -4, rayada=True)
    if t > m[1] and t < m[2] + .6:
        moja = (t - m[1]) % 2.4
        if moja < .8:
            px, py = lerp(900, hx - 20, eio(cl(moja / .4))), lerp(560, hy - 10, eio(cl(moja / .4)))
        else:
            px, py = 560 + (moja - .8) * 220, 560
        util(L, "lapiz", px + 180, py - 60, .8, 200, col=(30, 30, 40), goma=False)
        n = int(cl((t - m[1]) / 4) * 14)
        txt(L, 470, 560, "Dictado, 1899"[:n], 50, (20, 30, 90), "mano", "ls")
    if t > m[2]:
        u = pop(t, m[2], .5)
        util(L, "bic", 760, 820, 1.2 * u, -6)
        txt(L, 760, 900, "BOLÍGRAFO · AÑOS 40-50", 34 * u, BLANCO, "titulo", "mm", borde=TINTA, bw=4)
    if t > m[3]:
        u = eo(cl(seg(t, m[3], m[3] + 1.0)))
        pts = [(hx + 300 - 300 * u * (k / 12), 120 + k * 16) for k in range(13)]
        for k, (x, y) in enumerate(pts):
            L.circulo(x, y, 22 - k * .6, fill=AMARILLO if k < 11 or u < .9 else (30, 40, 120), borde=TINTA, w=3)
        txt(L, 1400, 560, "LA TRENZA", 50 * u, BLANCO, "titulo", "mm", borde=TINTA, bw=5)
    return dict(fondo="mesa")


def esc_liquid_paper(L, t, m):
    """ANIMACIÓN NUEVA 12 · PINTAR ENCIMA Y FACTURAR: carta a máquina con un error que el pincel tapa de blanco (m[0]) y se
    reescribe; los frasquitos se multiplican con «MISTAKE OUT 1956» (m[1]) → «LIQUID PAPER 1958» (m[2]); contador hasta
    47,5 millones de dólares (m[3]); su hijo, guitarra de The Monkees (m[4])."""
    if t < m[1]:
        hoja(L, 760, 560, 900, 760, -2, rayada=False)
        for k, s in enumerate(("Dallas, Texas", "", "Estimado gerente:", "Le escribo para", "confirmar el")):
            txt(L, 380, 300 + k * 70, s, 40, (40, 40, 60), "maquina", "ls")
        xe = 380 + ancho(L, "confirmar el ", 40, "maquina")
        txt(L, xe, 580, "presupeusto", 40, (40, 40, 60), "maquina", "ls")
        tapa = cl(seg(t, m[0], m[0] + 1.0))
        we = ancho(L, "presupeusto", 40, "maquina") + 10
        L.rect(xe - 5, 548, xe - 5 + we * tapa, 592, 6, fill=(252, 252, 250))
        if t > m[0] + 1.4:
            txt(L, xe, 580, "presupuesto", 40, (40, 40, 60), "maquina", "ls", 255 * cl(seg(t, m[0] + 1.4, m[0] + 1.6)))
        bx = xe - 5 + we * tapa
        util(L, "corrector", 1400, 600, 1.6, 8)
        if 0 < tapa < 1:
            L.linea([(bx, 570), (bx + 120, 450)], CAFE, 10)
            L.circulo(bx, 570, 14, fill=BLANCO, borde=TINTA, w=3)
        if t > m[0]:
            letrero(L, 1400, 300, "LOS PINTORES PINTAN ENCIMA", t, m[0] - .5, tam=44, fondo=AZUL)
        return dict(fondo="mesa")
    if t < m[3]:
        n = int(1 + cl(seg(t, m[1], m[1] + 2.5)) * 23)
        for i in range(n):
            util(L, "corrector", 330 + (i % 8) * 180, 330 + (i // 8) * 230, .9, 0)
        nombre = "MISTAKE OUT · 1956" if t < m[2] else "LIQUID PAPER · 1958"
        letrero(L, 960, 980, nombre, t, m[1] if t < m[2] else m[2], tam=60, fondo=ROJO if t < m[2] else AZUL)
        return dict(fondo="sol")
    v = 47.5 * eo(cl(seg(t, m[3], m[3] + 2.0)))
    txt(L, 960, 420, f"US$ {v:,.1f} MILLONES".replace(",", "X").replace(".", ",").replace("X", "."), 120, VERDE, "titulo", "mm",
        borde=TINTA, bw=8)
    txt(L, 960, 540, "GILLETTE LA COMPRA · 1979", 48, BLANCO, "titulo", "mm", borde=TINTA, bw=5)
    if t > m[4]:
        u = pop(t, m[4], .6)
        X = Xf(L, 960, 800, 1.2 * u, -20)
        X.circ(-80, 0, 90, fill=(200, 80, 40))
        X.circ(10, 0, 70, fill=(200, 80, 40))
        X.circ(-40, 0, 26, fill=NEGRO)
        X.rr(180, 0, 300, 30, 6, fill=MADERA)
        X.rr(350, 0, 60, 44, 8, fill=MADERA_CL)
        txt(L, 960, 990, "SU HIJO: MICHAEL NESMITH · THE MONKEES", 42 * u, BLANCO, "titulo", "mm", borde=TINTA, bw=5)
    return dict(fondo="sol")


def esc_clip(L, t, m):
    """ANIMACIÓN NUEVA 13 · EL ALAMBRE QUE SE DOBLA SOLO + EL MONUMENTO EQUIVOCADO: el clip Gem se traza dobla a dobla (m[0]);
    el monumento de Sandvika junto a una persona para la escala (m[1]); plano de la patente de Vaaler 1901 contra el Gem «sin
    patente» (m[2]); la solapa noruega con el clip (m[3]); el monumento se superpone al Gem: sello «¡ES UN GEM!» (m[4])."""
    if t < m[1]:
        u = cl(seg(t, m[0], m[0] + 2.4))
        util(L, "clip", 960, 540, 1, 0, u=u, tam=220, w=16)
        txt(L, 960, 1000, "EL CLIP DE TODA LA VIDA", 54, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[0], m[0] + .4)), borde=TINTA, bw=6)
        return dict(fondo="plano")
    if t < m[2]:
        u = pop(t, m[1], .6)
        util(L, "clip", 760, 600, 1, 0, u=1.0, tam=150 * u, w=22)
        X = Xf(L, 1080, 920, u, 0)                               # persona de 1,75 m
        X.circ(0, -150, 18, fill=TINTA)
        X.line([(0, -130), (0, -60)], TINTA, 10)
        X.line([(0, -60), (-14, 0)], TINTA, 9)
        X.line([(0, -60), (14, 0)], TINTA, 9)
        X.line([(-24, -110), (24, -110)], TINTA, 8)
        L.linea([(540, 940), (1400, 940)], BLANCO, 4)
        flecha(L, (500, 940), (500, 270), cl(seg(t, m[1] + .4, m[1] + 1.0)), AMARILLO, 6)
        txt(L, 450, 600, "≈ 7 m", 56, AMARILLO, "titulo", "rm", 255 * cl(seg(t, m[1] + .8, m[1] + 1.1)))
        txt(L, 1350, 200, "SANDVIKA, NORUEGA · 1989", 46, BLANCO, "titulo", "mm", 255 * u, borde=TINTA, bw=5)
        return dict(fondo="plano")
    if t < m[3]:
        for k, (forma, tt, sub, col) in enumerate((("vaaler", "PATENTE DE VAALER · 1901", "un solo lazo: sujetaba peor", ROJO),
                                                   ("gem", "CLIP «GEM» · GRAN BRETAÑA", "sin patente: nadie sabe quién", VERDE))):
            uk = cl(seg(t, m[2] + k * 1.0, m[2] + k * 1.0 + 1.6))
            x = 600 + k * 720
            L.rect(x - 300, 170, x + 300, 900, 10, fill=None, borde=(150, 180, 230), w=3, a=255 * min(1, uk * 3))
            util(L, "clip", x, 500, 1, 0, u=uk, tam=150, col=(220, 230, 255), w=10, forma=forma)
            txt(L, x, 800, tt, 34, BLANCO, "black", "mm", 255 * min(1, uk * 2))
            txt(L, x, 850, sub, 26, col, "bold", "mm", 255 * cl(seg(t, m[2] + k + 1.4, m[2] + k + 1.8)))
        return dict(fondo="plano")
    if t < m[4]:
        u = pop(t, m[3], .6)
        X = Xf(L, 960, 560, 1.0, 0)
        X.poly([(-420, 520), (-300, -380), (-60, -460), (0, -200), (60, -460), (300, -380), (420, 520)], fill=(46, 50, 64))
        X.poly([(-60, -460), (0, -200), (60, -460), (0, -500)], fill=BLANCO)
        X.poly([(-200, -380), (-60, -460), (0, -200), (-120, 200)], fill=(60, 66, 84))
        util(L, "clip", 760, 340, 1, -10, u=1.0, tam=46 * u, w=8)
        txt(L, 960, 980, "1940-1945 · UN CLIP EN LA SOLAPA = «ESTAMOS UNIDOS»", 40, BLANCO, "titulo", "mm", 255 * u, borde=TINTA, bw=5)
        return dict(fondo="mesa")
    u = cl(seg(t, m[4], m[4] + 1.2))
    util(L, "clip", 960, 540, 1, 0, u=1.0, tam=200, w=26, col=(120, 126, 140))
    util(L, "clip", 960, 540, 1, 0, u=u, tam=200, col=AMARILLO, w=10)
    sello(L, 1400, 760, "¡ES UN GEM!", t, m[4] + 1.3, tam=70)
    txt(L, 960, 90, "EL MONUMENTO… TIENE LA FORMA DEL QUE NO INVENTÓ", 46, BLANCO, "titulo", "mm", 255 * cl(seg(t, m[4], m[4] + .5)),
        borde=TINTA, bw=5)
    return dict(fondo="plano")


# ================================================================== ESCENAS DE ENLACE (huecos de la capa, 8-dic-2026)
def _goma2(X, x=0, y=0):
    """La goma de dos colores: mitad roja (lápiz) y mitad azul (tinta)."""
    X.rr(x - 62, y, 124, 92, 16, fill=ROJO)
    X.rr(x + 62, y, 124, 92, 16, fill=AZUL)
    X.line([(x, y - 46), (x, y + 46)], TINTA, 3)


def _rasgadura(L, cx, cy, r, u, semilla=3):
    if u <= 0:
        return
    rng = np.random.default_rng(semilla)
    fase = rng.uniform(0, 6)
    pts = []
    for k, a in enumerate(np.linspace(0, 6.283, 34, endpoint=False)):
        rr = r * u * (1 + .22 * math.sin(a * 7 + fase) + (.16 if k % 2 else -.06))
        pts.append((cx + 1.5 * rr * math.cos(a), cy + rr * math.sin(a)))
    L.poli(pts, MADERA, 255)
    L.linea(pts + pts[:1], PAPEL_SOMBRA, 6)
    for k in range(0, 34, 3):
        x, y = pts[k]
        L.linea([(x, y), (x + rng.uniform(-14, 14), y + rng.uniform(-14, 14))], GRIS_CL, 4)


def _burbuja(L, x, y, esc, a=255, semilla=0, col=BLANCO):
    """Comentario sin texto: globo con renglones garabateados (nunca se inventa lo que dice nadie)."""
    X = Xf(L, x, y, esc, (semilla % 5 - 2) * 3, a)
    X.rr(0, 0, 260, 120, 22, fill=col)
    X.poly([(-80, 58), (-110, 96), (-40, 58)], fill=col)
    X.circ(-96, -30, 20, fill=(150 + semilla * 23 % 100, 120, 220 - semilla * 31 % 120), borde=TINTA, w=2)
    for j in range(3):
        X.line([(-62, -34 + j * 28), (90 - (j * 37 + semilla * 13) % 70, -34 + j * 28)], GRIS, 7)


def esc_gancho(L, t, m):
    """ANIMACIÓN NUEVA 14 · LA GOMA QUE ROMPE LA HOJA: la goma de dos colores llega a una tarea escrita en tinta; «pensaste que
    lo azul borraba tinta» (m[0]) y frota; la tinta no se va y la hoja se rompe: «¡LIJABA EL PAPEL!» (m[1]); llueven globos de
    comentarios (m[2])."""
    hoja(L, 960, 590, 980, 640, -2, rayada=True, margen=True)
    roto = eo(cl(seg(t, m[0] + 1.2, m[1] + .2)))
    pal = "Mi tarea en tinta"
    txt(L, 960, 520, pal, 76, (34, 64, 200), "mano", "mm", 255 * (1 - .15 * roto))
    _rasgadura(L, 1010, 530, 70, roto)
    llega = eo(cl(seg(t, .1, .9)))
    frota = 150 * math.sin((t - m[0]) * 9) if m[0] < t < m[1] + .3 else 0
    gx, gy = lerp(1700, 1010, llega) + frota, lerp(250, 450, llega) - 30 * roto
    X = Xf(L, gx, gy, 1.25, -14)
    _goma2(X)
    mano(L, gx + 150, gy + 70, .9, 0)
    titulo_grande(L, 960, 120, "LA GOMA DE DOS COLORES", t, .3, tam=80, col=AMARILLO)
    if m[0] < t < m[1]:
        u = pop(t, m[0], .45)
        X = Xf(L, 470, 300, u, -4)
        X.rr(0, 0, 520, 96, 30, fill=AZUL, borde=TINTA, bw=4)
        X.txt(0, 4, "LO AZUL BORRA TINTA", 42, BLANCO, "titulo", "mm")
    if t > m[1]:
        letrero(L, 960, 880, "¡LIJABA EL PAPEL!", t, m[1], tam=76)
    if t > m[2]:
        for k in range(11):
            tk = m[2] + k * .28
            u = eo(cl(seg(t, tk, tk + .7)))
            if u <= 0:
                continue
            x = [210, 1700, 330, 1580, 160, 1760, 450, 1460, 260, 1650, 980][k]
            y = [300, 330, 520, 560, 760, 790, 940, 960, 1000, 1010, 980][k]
            _burbuja(L, x, lerp(-120, y, back(u)), .8, 255, k)
    return dict(fondo="mesa", zoom=1.0 + .08 * roto, cy=.52)


def esc_suscribe(L, t, m):
    """ANIMACIÓN NUEVA 15 · EL BOTÓN QUE ABRE LAS COSAS: botón de suscripción que la mano aprieta (m[0]); los útiles se ponen en
    fila y una lupa pasa por encima viéndolos por dentro (m[1], m[2])."""
    u = pop(t, .1, .5)
    pres = cl(seg(t, m[0] + .6, m[0] + .8)) * (1 - cl(seg(t, m[0] + .9, m[0] + 1.1)))
    hecho = t > m[0] + .9
    X = Xf(L, 960, 330, u * (1 - .08 * pres), 0)
    X.rr(8, 10, 640, 150, 40, fill=NEGRO, borde=None, a=110)
    X.rr(0, 0, 640, 150, 40, fill=GRIS if hecho else ROJO, borde=TINTA, bw=6)
    X.txt(0, 6, "SUSCRITO" if hecho else "SUSCRÍBETE", 72, BLANCO, "titulo", "mm", borde=TINTA, bw=5)
    if t > m[0]:
        ux = eo(cl(seg(t, m[0], m[0] + .6)))
        mano(L, lerp(1500, 1180, ux), lerp(700, 380, ux) + 14 * pres, 1.0, 0, cierra=1.0)
    if hecho:
        sw = math.sin((t - m[0]) * 18) * 18 * (1 - cl(seg(t, m[0] + .9, m[0] + 2.2)))
        X = Xf(L, 1360, 260, 1.0, sw)
        X.poly([(-44, 30), (-34, -20), (0, -50), (34, -20), (44, 30)], fill=AMARILLO)
        X.circ(0, 40, 12, fill=AMARILLO)
    txt(L, 960, 470, "KURIOX", 54, MARINO, "titulo", "mm", 255 * u)
    fila = [("lapiz", .62, -8, {}), ("bic", .62, -8, {}), ("goma_disco", .8, 0, {}), ("gis", .8, -8, {}), ("crayon", .8, -70, {})]
    for i, (n, e, ang, kw) in enumerate(fila):
        ui = pop(t, m[1] - .2 + i * .15, .45)
        if ui > 0:
            util(L, n, 360 + i * 300, 800, e * ui, ang, **kw)
    if t > m[1]:
        lx = lerp(260, 1660, eio(cl(seg(t, m[1] + .5, m[2] + 1.5))))
        L.circulo(lx, 790, 150, fill=(255, 255, 255), borde=None, a=60)
        L.circulo(lx, 790, 150, fill=None, borde=TINTA, w=14)
        L.linea([(lx + 106, 896), (lx + 210, 1000)], TINTA, 26)
        for k in range(5):
            a = t * 2 + k * 1.26
            L.circulo(lx + 70 * math.cos(a), 790 + 70 * math.sin(a), 10, fill=AMARILLO, borde=TINTA, w=2)
    if t > m[2]:
        letrero(L, 1420, 560, "¿QUÉ TIENE DENTRO?", t, m[2], tam=50, fondo=AZUL, ang=4)
    return dict(fondo="sol")


def esc_capitulo(L, t, m, pieza="lapiz", titulo="", sub=None, kw=None, esc=1.6, ang=-8, entrada="cae", fondo="sol", col=AMARILLO):
    """PORTADILLA de cada útil (como las de la goma): el útil entra (cae · gira · desliza · crece), el título rebota (m[0]) y la
    frase en letra de mano (m[1]). La entrada y el fondo cambian en cada una."""
    kw = kw or {}
    u = eo(cl(seg(t, .05, .75)))
    x, y, a_, e = 960, 600, ang, esc
    if entrada == "cae":
        y = lerp(-300, 600, back(u))
    elif entrada == "gira":
        a_, e = ang + 360 * (1 - u), esc * u
    elif entrada == "desliza":
        x = lerp(-400, 960, back(u))
    else:
        e = esc * back(u)
    flota = 10 * math.sin(t * 2.2)
    if u > 0:
        L.circulo(960, 650, 230 * u, fill=BLANCO, borde=None, a=90)
        if pieza == "clip":
            util(L, "clip", x, y + flota, 1.0, 90, u=1.0, tam=120 * e)
        else:
            util(L, pieza, x, y + flota, e, a_, **kw)
    if titulo:
        titulo_grande(L, 960, 200, titulo, t, m[0], tam=88, col=col)
    if sub and t > m[1]:
        X = Xf(L, 960, 930, pop(t, m[1], .45), -2)
        X.rr(0, 0, ancho(L, sub, 46, "mano") + 80, 90, 20, fill=PAPEL)
        X.txt(0, 2, sub, 46, TINTA, "mano", "mm")
    return dict(fondo=fondo, zoom=1.0 + .05 * eio(cl(t / 8)))


def cap(**kw):
    """Fábrica de portadillas para efectos.py: E.fx(E.cap(pieza=…, titulo=…, sub=…, entrada=…, fondo=…))."""
    return lambda L, t, m: esc_capitulo(L, t, m, **kw)


def esc_solapa(L, t, m):
    """ANIMACIÓN NUEVA 16 · EL CLIP EN LA SOLAPA: Noruega ocupada (m[0]); el clip se prende en la solapa (m[1]); «estamos unidos» (m[2]);
    el sello de que te podía costar caro (m[3]); la bandera ondea detrás y el clip se vuelve orgullo nacional (m[4])."""
    ban = eio(cl(seg(t, m[4], m[4] + 1.0)))
    if ban > 0:
        ond = lambda x, y: (x, y + 18 * math.sin(x / 140 + t * 3) * ban)
        for k in range(24):
            x0, x1 = k * 80, k * 80 + 82
            L.poli([ond(x0, 0), ond(x1, 0), ond(x1, 1080), ond(x0, 1080)], (186, 12, 47), 255 * ban)
        for (x0, y0, x1, y1, c) in ((560, 0, 860, 1080, BLANCO), (0, 400, 1920, 680, BLANCO), (620, 0, 800, 1080, (0, 32, 91)),
                                    (0, 460, 1920, 620, (0, 32, 91))):
            L.poli([ond(x0, y0), ond(x1, y0), ond(x1, y1), ond(x0, y1)], c, 255 * ban)
    sx = 960
    L.poli([(sx - 520, 1080), (sx - 520, 140), (sx - 120, 140), (sx - 40, 620), (sx - 140, 1080)], (44, 48, 66), 255)
    L.poli([(sx + 520, 1080), (sx + 520, 140), (sx + 120, 140), (sx + 40, 620), (sx + 140, 1080)], (44, 48, 66), 255)
    L.poli([(sx - 120, 140), (sx + 120, 140), (sx + 40, 620), (sx - 40, 620)], PAPEL, 255)
    L.poli([(sx - 400, 140), (sx - 120, 140), (sx - 260, 520), (sx - 470, 330)], (62, 66, 88), 255)
    L.poli([(sx + 400, 140), (sx + 120, 140), (sx + 260, 520), (sx + 470, 330)], (62, 66, 88), 255)
    up = eo(cl(seg(t, m[1], m[1] + .7)))
    if up > 0:
        util(L, "clip", lerp(sx - 330, sx - 300, up), lerp(-200, 380, back(up)), 1.0, 70, u=1.0, tam=150, col=(214, 218, 228))
    if t > m[0]:
        ficha(L, 1180, 700, 600, "Noruega, 1940-1945", [("país", "OCUPADO"), ("protesta", "EN SILENCIO")], t, m[0], .5)
    if t > m[2]:
        letrero(L, 560, 900, "«ESTAMOS UNIDOS»", t, m[2], tam=56, fondo=AZUL, ang=3)
    if t > m[3]:
        sello(L, 1480, 330, "TE PODÍAN ARRESTAR", t, m[3] + .2, tam=46)
    if t > m[4]:
        letrero(L, 960, 90, "¿EL CLIP ERA NORUEGO?", t, m[4] + .8, tam=64)
    return dict(fondo="plano", zoom=1.0 + .06 * eio(cl(seg(t, m[1], m[1] + 3))))


def esc_cierre(L, t, m):
    """ANIMACIÓN NUEVA 17 · EL ESTUCHE SE CIERRA CON SUS SECRETOS: los 5 útiles regresan al estuche, cada uno con su etiqueta
    (m[0..4]); se guardan y sale el globo «¿cuál usaste mal?» (m[5]); campanita y botón (m[6]); «nos vemos» (m[7])."""
    items = [("lapiz", "SIN PLOMO", .62, -8, {}), ("pan", "ANTES ERA PAN", .7, 0, {}), ("bic", "AGUJEROS SALVAVIDAS", .62, -8, {}),
             ("gis", "ES YESO", .8, -8, {}), ("clip", "MONUMENTO EQUIVOCADO", 1.0, 90, {})]
    guarda = eio(cl(seg(t, m[5] - .2, m[5] + .8)))
    util(L, "estuche", 960, lerp(980, 700, guarda), 1.1 + .3 * guarda, 0, abre=1 - guarda)
    for i, (n, etq, e, ang, kw) in enumerate(items):
        ui = pop(t, m[i], .5)
        if ui <= 0:
            continue
        x, y = 260 + i * 350, 430
        x, y = lerp(x, 960, guarda), lerp(y, 700, guarda)
        s = ui * (1 - .9 * guarda)
        if s <= .02:
            continue
        if n == "clip":
            util(L, "clip", x, y, 1.0, 90, u=1.0, tam=150 * s)
        else:
            util(L, n, x, y, 1.5 * e * s, ang, **kw)
        if guarda < .3:
            X = Xf(L, x, y + (150 if i % 2 == 0 else 250), ui * (1 - guarda / .3), (i % 2 * 2 - 1) * 4)
            X.rr(0, 0, ancho(L, etq, 28, "black") + 40, 58, 14, fill=ROJO if i % 2 else AZUL)
            X.txt(0, 2, etq, 28, BLANCO, "black", "mm")
    if t < m[5]:
        titulo_grande(L, 960, 130, "LO QUE TU ESTUCHE ESCONDÍA", t, m[0] - .3, tam=72, col=AMARILLO)
    else:
        u = pop(t, m[5] + .4, .5)
        X = Xf(L, 960, 300, u, -2)
        X.rr(8, 10, 1080, 190, 40, fill=NEGRO, borde=None, a=100)
        X.rr(0, 0, 1080, 190, 40, fill=BLANCO, borde=TINTA, bw=6)
        X.poly([(-120, 94), (-170, 170), (-40, 94)], fill=BLANCO)
        X.txt(0, -6, "¿CUÁL USASTE MAL?", 92, ROJO, "titulo", "mm", borde=TINTA, bw=4)
        X.txt(0, 62, "cuéntanos en los comentarios", 32, TINTA, "mano", "mm")
    if t > m[6]:
        u = pop(t, m[6], .5)
        hecho = t > m[6] + 1.4
        X = Xf(L, 1530, 960, u, 0)
        X.rr(0, 0, 440, 100, 30, fill=GRIS if hecho else ROJO, borde=TINTA, bw=5)
        X.txt(0, 4, "SUSCRITO" if hecho else "SUSCRÍBETE", 50, BLANCO, "titulo", "mm", borde=TINTA, bw=4)
        sw = math.sin((t - m[6]) * 16) * 20 * (1 - cl(seg(t, m[6] + 1.4, m[6] + 2.6))) if hecho else 0
        X = Xf(L, 1800, 960, u, sw)
        X.poly([(-36, 26), (-28, -16), (0, -42), (28, -16), (36, 26)], fill=AMARILLO)
        X.circ(0, 34, 10, fill=AMARILLO)
        if not hecho:
            ux = eo(cl(seg(t, m[6] + .4, m[6] + 1.1)))
            mano(L, lerp(1900, 1660, ux), lerp(1180, 990, ux), .8, 0, cierra=1.0)
    if t > m[7]:
        titulo_grande(L, 560, 960, "¡NOS VEMOS!", t, m[7], tam=84, col=AMARILLO)
    return dict(fondo="mesa", zoom=1.0 + .04 * eio(cl(t / 30)))


ESCENAS = dict(estuche=esc_estuche, lapiz=esc_lapiz, linea_tiempo=esc_linea_tiempo, grafito=esc_grafito, goma_maquina=esc_goma_maquina,
               pan=esc_pan, lija=esc_lija, borratintas=esc_borratintas, bic=esc_bic, amarillo=esc_amarillo, gis=esc_gis,
               pizarron=esc_pizarron, crayola=esc_crayola, pupitre=esc_pupitre, liquid_paper=esc_liquid_paper, clip=esc_clip,
               gancho=esc_gancho, suscribe=esc_suscribe, solapa=esc_solapa, cierre=esc_cierre)


if __name__ == "__main__":                 # hoja de prueba: cada escena en 3 momentos con marcas cada 2 s
    import sys
    sal = sys.argv[1] if len(sys.argv) > 1 else "previews_estuche.jpg"
    nombres = sys.argv[2].split(",") if len(sys.argv) > 2 else list(ESCENAS)
    marcas = [1, 3, 5.5, 8, 10.5, 13]
    momentos = [2.5, 7.5, 15]
    tiles = []
    for n in nombres:
        f = fx(ESCENAS[n])
        for tt in momentos:
            im = Image.fromarray(f(tt, 18, marcas)[..., [2, 1, 0]]).resize((480, 270), Image.LANCZOS)
            ImageDraw.Draw(im).text((8, 6), f"{n} t={tt}", fill=(255, 0, 0))
            tiles.append(im)
    filas = math.ceil(len(tiles) / 6)
    hojaim = Image.new("RGB", (480 * 6, 270 * filas))
    for i, im in enumerate(tiles):
        hojaim.paste(im, ((i % 6) * 480, (i // 6) * 270))
    hojaim.save(sal, quality=85)
    print("hoja", sal, len(tiles))
