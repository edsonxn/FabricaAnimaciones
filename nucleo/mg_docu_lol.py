# -*- coding: utf-8 -*-
"""Tema LoL del kit `mg_docu` (Mil por Minuto) para «Crónicas de ligoleyen» — documental POLÉMICO (prueba 30-nov-2026).

Mismo acabado que mg_docu (lienzo 2×, rebote suave, sombra suave, brillo en acentos, cámara que respira), con la identidad
de League of Legends:
  - fondo azul noche hextech con viñeta y retícula HEXAGONAL casi invisible (en vez del plano de ingeniería);
  - oro de LoL + oro claro para títulos y marcos, cian hextech para líneas/conectores, ROJO para la acusación;
  - marcos con esquina cortada y rombos en las puntas (los del cliente de LoL);
  - insignia «CL» hexagonal arriba a la derecha (en vez del logo de MPM).
Y lo que el docu polémico necesita y MPM no tenía: VIDEO REAL dentro de la animación (`Clip`), expediente, sello, balanza.

    import mg_docu_lol as LD          # al importarlo, mg_docu queda con el fondo y la insignia de LoL
    from mg_docu_lol import D         # el motor (Lienzo, componer, palabras…)
"""
import math
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import mg_docu as D
from mg_docu import W, H, S, FPS, cl, seg, eo, eio, back, lerp, mezcla  # noqa: F401

# ------------------------------------------------------------------ paleta
ORO, ORO_C, ORO_OSC = (200, 170, 110), (240, 230, 210), (120, 90, 40)
HEX, HEX_OSC = (10, 200, 185), (5, 90, 100)
ROJO, ROJO_OSC = (232, 64, 87), (120, 20, 34)
NOCHE, PANEL, PANEL2 = (1, 10, 19), (10, 28, 44), (16, 40, 60)
BLANCO, HUESO, GRIS = D.BLANCO, (214, 206, 186), (130, 144, 160)
AZUL_EQ, ROJO_EQ = (70, 165, 255), (255, 68, 82)
COND = "Bold Condensed"             # títulos en Bahnschrift condensada (lo más cercano a Beaufort que hay en Windows)

_C = {}


# ------------------------------------------------------------------ fondo e insignia (reemplazan los de mg_docu)
def _fondo_lol():
    if "f" not in _C:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W * .5) / (W * .62)) ** 2 + ((yy - H * .42) / (H * .75)) ** 2)
        k = np.clip(r, 0, 1.4)[..., None] / 1.4
        c0, c1 = np.array((14, 38, 60), np.float32), np.array(NOCHE, np.float32)
        img = c0 * (1 - k) ** 1.3 + c1 * (1 - (1 - k) ** 1.3)
        # retícula hexagonal casi invisible
        hx = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(hx)
        R = 46
        dx, dy = R * 1.5, R * math.sqrt(3)
        for i in range(-1, int(W / dx) + 2):
            for j in range(-1, int(H / dy) + 2):
                cx, cy = i * dx, j * dy + (dy / 2 if i % 2 else 0)
                pts = [(cx + R * math.cos(math.radians(60 * m)), cy + R * math.sin(math.radians(60 * m))) for m in range(7)]
                d.line(pts, fill=255, width=1)
        m = np.asarray(hx).astype(np.float32)[..., None] / 255
        img += m * np.array((12, 40, 46)) * .32
        img *= (1 - .6 * np.clip(r - .5, 0, 1) ** 1.5)[..., None]
        _C["f"] = img
        rng = np.random.default_rng(7)
        D._FONDO["g"] = [rng.normal(0, 2.0, (H, W, 1)).astype(np.float32) for _ in range(4)]
    return _C["f"]


def _insignia():
    if "logo" not in _C:
        n = 74 * 4
        im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        c = n / 2
        hexa = [(c + (n * .47) * math.cos(math.radians(60 * m - 90)), c + (n * .47) * math.sin(math.radians(60 * m - 90)))
                for m in range(6)]
        d.polygon(hexa, fill=NOCHE + (225,))
        d.line(hexa + [hexa[0]], fill=ORO + (255,), width=12)
        inner = [(c + (n * .38) * math.cos(math.radians(60 * m - 90)), c + (n * .38) * math.sin(math.radians(60 * m - 90)))
                 for m in range(6)]
        d.line(inner + [inner[0]], fill=ORO_OSC + (255,), width=5)
        f = D.F(n * .30 / S, COND)
        d.text((c, c + 6), "CL", font=f, fill=ORO_C + (255,), anchor="mm")
        _C["logo"] = im.resize((74, 74), Image.LANCZOS)
    return _C["logo"]


D.fondo = _fondo_lol           # componer() busca estos nombres en mg_docu en cada cuadro
D._logo_mpm = _insignia


# ------------------------------------------------------------------ piezas con la identidad de LoL
def marco(L, x0, y0, x1, y1, col=ORO, w=3, corte=22, fill=None, a=255, rombos=True, g=False):
    """Marco hextech: esquinas cortadas + rombos en las puntas (el borde dorado del cliente de LoL)."""
    c = corte
    pts = [(x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c)]
    if fill:
        L.poli(pts, fill, a)
    L.linea(pts + [pts[0]], col, w, a, g=g, puntas=False)
    if rombos:
        for (x, y) in ((x0 + c / 2, y0 + c / 2), (x1 - c / 2, y0 + c / 2), (x1 - c / 2, y1 - c / 2), (x0 + c / 2, y1 - c / 2)):
            r = 6
            L.poli([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], col, a)


def kicker(L, x, y, txt, t, t0, tam=30, col=ORO):
    """Rótulo de sección: rombo dorado que gira + texto que se desliza."""
    u = back(seg(t, t0, t0 + .45))
    if u > .02:
        r = 13 * u
        L.poli([(x + 6, y - r), (x + 6 + r, y), (x + 6, y + r), (x + 6 - r, y)], col, 255 * cl(u), )
    v = eo(seg(t, t0 + .15, t0 + .7))
    if v > 0:
        L.texto(x + 34 - (1 - v) * 30, y + 2, txt, tam, ORO_C, "lm", 255 * v, "Bold", track=3)
        L.linea([(x + 34, y + 26), (x + 34 + 260 * v, y + 26)], col, 2, 160 * v, puntas=False)


def pastilla(L, x, y, s, tam, fondo=ORO, tinta=NOCHE, **k):
    return L.pastilla(x, y, s, tam, fondo=fondo, tinta=tinta, **k)


def golpe(L, x, y, s, tam, t, t0, col=BLANCO, g=False, ancla="mm", a=1.0, peso=COND):
    """Palabra que cae de grande a su tamaño (golpe)."""
    u = seg(t, t0, t0 + .28)
    if u <= 0:
        return
    k = lerp(2.4, 1.0, eo(u))
    L.texto(x, y, s, tam * k, col, ancla, 255 * cl(u * 2.5) * a, peso, g=g)


def sacudida(t, t0, fuerza=10, dur=.35):
    u = seg(t, t0, t0 + dur)
    if u <= 0 or u >= 1:
        return 0.0, 0.0
    k = (1 - u) * fuerza
    return k * math.sin(t * 90), k * math.cos(t * 77)


def sello(L, cx, cy, txt, t, t0, tam=96, col=ROJO, giro=-12):
    """Sello de goma que cae con golpe (¿CULPABLE?, ELIMINADO, FALSO…): rectángulo doble + texto, ligeramente girado."""
    u = seg(t, t0, t0 + .22)
    if u <= 0:
        return
    k = lerp(2.2, 1.0, eo(u))
    tw, th = L.medir(txt, tam * k, COND)
    capa = D.Lienzo()
    x0, y0, x1, y1 = cx - tw / 2 - 34 * k, cy - th / 2 - 30 * k, cx + tw / 2 + 34 * k, cy + th / 2 + 34 * k
    capa.rect(x0, y0, x1, y1, 10, borde=col, w=8 * k)
    capa.rect(x0 + 14 * k, y0 + 14 * k, x1 - 14 * k, y1 - 14 * k, 6, borde=col, w=3 * k)
    capa.texto(cx, cy + 4, txt, tam * k, col, "mm", 255, COND)
    im = capa.im.rotate(giro, resample=Image.BICUBIC, center=(cx * S, cy * S))
    arr = np.asarray(im).copy()
    rng = np.random.default_rng(int(cx + cy))          # tinta gastada: huecos al azar
    ruido = rng.random(arr.shape[:2]) > .12
    arr[..., 3] = (arr[..., 3] * ruido * (.92 * cl(u * 3))).astype(np.uint8)
    L.im.alpha_composite(Image.fromarray(arr))
    if u < 1:
        L.dg.ellipse((cx - 200, cy - 80, cx + 200, cy + 80), fill=col + (int(120 * (1 - u)),))
        L.brillo = True


# ------------------------------------------------------------------ video real dentro de la animación
class Clip:
    """Lee cuadros de un MP4 (VOD, video de YouTube) en orden; `cuadro(t)` → Image RGBA del segundo `ini + t*vel`.
    Lectura secuencial con caché (el render pide los cuadros en orden); si se pide uno anterior, vuelve a buscar."""

    def __init__(self, ruta, ini=0.0, vel=1.0, ancho=1920):
        self.ruta, self.ini, self.vel, self.ancho = ruta, ini, vel, ancho
        self.cap, self.n, self.img, self.fps = None, -1, None, 30.0

    def cuadro(self, t, congelar=None):
        """congelar = segundo (de la escena) en que el video se queda en pausa."""
        if congelar is not None:
            t = min(t, congelar)
        if self.cap is None:
            self.cap = cv2.VideoCapture(self.ruta)
            self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 30.0
        n = int(round((self.ini + t * self.vel) * self.fps))
        if self.img is None or n < self.n or n > self.n + 90:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, n)
            self.n = n - 1
        while self.n < n:
            ok, fr = self.cap.read()
            if not ok:
                break
            self.n += 1
            self.img = fr
        fr = cv2.cvtColor(self.img, cv2.COLOR_BGR2RGB)
        im = Image.fromarray(fr)
        if im.width != self.ancho:
            im = im.resize((self.ancho, int(im.height * self.ancho / im.width)), Image.BILINEAR)
        return im.convert("RGBA")


def tratar(im, sat=1.0, luz=1.0, tinte=None, k=0.0):
    """Grado de color del clip: saturación, luz y tinte (p. ej. azul noche para que no choque con el kit)."""
    arr = np.asarray(im).astype(np.float32)
    rgb = arr[..., :3]
    gris = rgb.mean(axis=2, keepdims=True)
    rgb = gris + (rgb - gris) * sat
    rgb *= luz
    if tinte is not None and k > 0:
        rgb = rgb * (1 - k) + np.array(tinte, np.float32) * (rgb.mean(axis=2, keepdims=True) / 255) * 2.2 * k
    arr[..., :3] = np.clip(rgb, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGBA")


def pantalla_clip(L, im, cx, cy, w, a=1.0, borde=ORO, corte=26):
    """Pega un cuadro de video recortado con la forma del marco hextech (esquinas cortadas) + marco dorado."""
    h = w * 9 / 16
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    v = im.resize((max(1, int(w * S)), max(1, int(h * S))), Image.BILINEAR)
    m = Image.new("L", v.size, 0)
    c = corte * S
    ww, hh = v.size
    ImageDraw.Draw(m).polygon([(c, 0), (ww - c, 0), (ww, c), (ww, hh - c), (ww - c, hh), (c, hh), (0, hh - c), (0, c)],
                              fill=int(255 * a))
    v.putalpha(m)
    L.im.alpha_composite(v, (int(x0 * S), int(y0 * S)))
    marco(L, x0, y0, x1, y1, borde, 3, corte, a=255 * a)
    return x0, y0, x1, y1
