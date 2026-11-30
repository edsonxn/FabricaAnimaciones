# -*- coding: utf-8 -*-
"""MG «DOCUMENTAL DE NEGOCIOS» — acabado tipo CNBC con la identidad de MIL POR MINUTO (prueba 30-nov-2026).
Referencia: CNBC «Why Monster Beverage Has The Best-Performing Stock In Over 30 Years» (W8zB-YLW1Fg): fondo azul hondo con
viñeta, todo entra con rebote suave, pastillas de color con letra oscura, gráficas que se reescalan solas, transiciones que
convierten una cosa en otra (gráfica → líquido → siguiente escena), sombra suave bajo cada elemento y brillo en los acentos.
Nuestra versión: azul acero del plano de ingeniería, naranja de seguridad + amarillo, cian para líneas y conectores,
Bahnschrift (no la letra de CNBC), retícula de plano casi invisible.

Cómo se dibuja: cada cuadro se pinta a 2× (3840×2160) en `Lienzo` y se reduce (antialias); los acentos se pintan además en
una capa de brillo que se desenfoca; `componer()` pone fondo + sombra + brillo + cámara (zoom/paneo suave).
    import mg_docu as D
    L = D.Lienzo(); L.texto(960, 540, "HOLA", 80, D.BLANCO); frame = D.componer(L, t, zoom=1.03)
"""
import json
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, S, FPS = 1920, 1080, 2, 30
NARANJA, AMARILLO, ACERO = (255, 106, 26), (255, 196, 0), (15, 18, 22)
BLANCO, HUESO, GRIS = (246, 246, 240), (214, 210, 196), (140, 156, 172)
CIAN, ROJO = (120, 220, 255), (236, 64, 52)
AZUL_HONDO, AZUL, AZUL_PANEL = (5, 14, 26), (22, 56, 92), (18, 44, 74)
NARANJA_OSC = (196, 70, 10)
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FB = "C:/Windows/Fonts/bahnschrift.ttf"


# ------------------------------------------------------------------ curvas de tiempo
def cl(u):
    return max(0.0, min(1.0, u))


def seg(t, a, b):
    return cl((t - a) / (b - a)) if b > a else float(t >= a)


def eo(u):
    u = cl(u)
    return 1 - (1 - u) ** 3


def eio(u):
    u = cl(u)
    return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2


def back(u, c=1.70158):
    u = cl(u)
    return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2


def lerp(a, b, u):
    return a + (b - a) * u


def mezcla(c1, c2, u):
    return tuple(int(lerp(a, b, cl(u))) for a, b in zip(c1, c2))


# ------------------------------------------------------------------ fuentes e imágenes
_fc = {}


def F(tam, peso="Bold"):
    k = (max(1, int(tam * S)), peso)
    if k not in _fc:
        f = ImageFont.truetype(FB, k[0])
        try:
            f.set_variation_by_name(peso)
        except Exception:
            pass
        _fc[k] = f
    return _fc[k]


_ic = {}


def imagen(ruta):
    if ruta not in _ic:
        _ic[ruta] = Image.open(ruta).convert("RGBA")
    return _ic[ruta]


# ------------------------------------------------------------------ geometría
def bezier(p0, p1, p2, p3, n=64):
    out = []
    for i in range(n + 1):
        u = i / n
        a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def cuadratica(p0, c, p1, n=64):
    return [((1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * c[0] + u * u * p1[0],
             (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * c[1] + u * u * p1[1]) for u in (i / n for i in range(n + 1))]


def _largos(pts):
    acc = [0.0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        acc.append(acc[-1] + math.hypot(x1 - x0, y1 - y0))
    return acc


def parcial(pts, u):
    """Primer tramo de la polilínea hasta la fracción u de su largo (para «dibujar» una línea)."""
    if u >= 1:
        return list(pts)
    if u <= 0 or len(pts) < 2:
        return pts[:1]
    acc = _largos(pts)
    meta = acc[-1] * u
    out = [pts[0]]
    for i in range(1, len(pts)):
        if acc[i] >= meta:
            k = (meta - acc[i - 1]) / max(1e-6, acc[i] - acc[i - 1])
            out.append((lerp(pts[i - 1][0], pts[i][0], k), lerp(pts[i - 1][1], pts[i][1], k)))
            break
        out.append(pts[i])
    return out


def punto_en(pts, u):
    return parcial(pts, cl(u))[-1]


# ------------------------------------------------------------------ lienzo 2× con capa de brillo
class Lienzo:
    def __init__(self):
        self.im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
        self.gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        self.dg = ImageDraw.Draw(self.gl)
        self.brillo = False
        self.sin_sombra = []          # capas que van encima sin sombra (líquidos a pantalla completa)

    @staticmethod
    def c(col, a=255):
        return tuple(col[:3]) + (int(max(0, min(255, a))),)

    def _p(self, pts, k=S):
        return [(x * k, y * k) for x, y in pts]

    def linea(self, pts, col, w, a=255, g=False, puntas=True):
        if len(pts) < 2:
            return
        self.d.line(self._p(pts), fill=self.c(col, a), width=max(1, int(w * S)), joint="curve")
        if puntas:
            for x, y in (pts[0], pts[-1]):
                r = w * S / 2
                self.d.ellipse((x * S - r, y * S - r, x * S + r, y * S + r), fill=self.c(col, a))
        if g:
            self.dg.line(self._p(pts, 1), fill=self.c(col, a), width=max(2, int(w * 2.2)), joint="curve")
            self.brillo = True

    def discontinua(self, pts, col, w, a=255, tramo=16, hueco=12, off=0.0):
        acc = _largos(pts)
        total, per = acc[-1], tramo + hueco
        s0 = -(off % per)
        while s0 < total:
            a0, a1 = max(0, s0), min(total, s0 + tramo)
            if a1 > a0:
                sub = parcial(pts, a1 / total)
                ini = punto_en(pts, a0 / total)
                k = [ini] + [p for p, l in zip(pts, acc) if a0 / total * total < l < a1] + [sub[-1]]
                self.linea(k, col, w, a, puntas=False)
            s0 += per

    def circulo(self, cx, cy, r, fill=None, borde=None, w=0, a=255, g=False):
        box = (S * (cx - r), S * (cy - r), S * (cx + r), S * (cy + r))
        self.d.ellipse(box, fill=self.c(fill, a) if fill else None, outline=self.c(borde, a) if borde else None,
                       width=int(w * S))
        if g:
            col = fill or borde
            self.dg.ellipse((cx - r, cy - r, cx + r, cy + r), fill=self.c(col, a) if fill else None,
                            outline=self.c(col, a) if not fill else None, width=max(2, int(w * 1.8)))
            self.brillo = True

    def arco(self, cx, cy, r, a0, a1, col, w, a=255, g=False):
        if a1 - a0 < .5:
            return
        self.d.arc((S * (cx - r), S * (cy - r), S * (cx + r), S * (cy + r)), a0, a1, fill=self.c(col, a), width=int(w * S))
        if g:
            self.dg.arc((cx - r, cy - r, cx + r, cy + r), a0, a1, fill=self.c(col, a), width=int(w * 2))
            self.brillo = True

    def rect(self, x0, y0, x1, y1, r=0, fill=None, borde=None, w=0, a=255, ab=None, g=False):
        if x1 - x0 < 1 or y1 - y0 < 1:
            return
        box = (S * x0, S * y0, S * x1, S * y1)
        self.d.rounded_rectangle(box, int(min(r, (x1 - x0) / 2, (y1 - y0) / 2) * S), fill=self.c(fill, a) if fill else None,
                                 outline=self.c(borde, a if ab is None else ab) if borde else None, width=int(w * S))
        if g:
            self.dg.rounded_rectangle((x0, y0, x1, y1), int(min(r, (x1 - x0) / 2, (y1 - y0) / 2)),
                                      fill=self.c(fill or borde, a * .6))
            self.brillo = True

    def poli(self, pts, fill, a=255):
        self.d.polygon(self._p(pts), fill=self.c(fill, a))

    def medir(self, s, tam, peso="Bold"):
        b = self.d.textbbox((0, 0), s, font=F(tam, peso))
        return (b[2] - b[0]) / S, (b[3] - b[1]) / S

    def texto(self, x, y, s, tam, col, ancla="mm", a=255, peso="Bold", track=0, g=False):
        if tam < 1 or a <= 0:
            return
        f = F(tam, peso)
        if not track:
            self.d.text((x * S, y * S), s, font=f, fill=self.c(col, a), anchor=ancla)
            if g:
                fg = ImageFont.truetype(FB, int(tam))
                try:
                    fg.set_variation_by_name(peso)
                except Exception:
                    pass
                self.dg.text((x, y), s, font=fg, fill=self.c(col, a), anchor=ancla)
                self.brillo = True
            return
        anchos = [self.medir(ch, tam, peso)[0] if ch != " " else tam * .3 for ch in s]
        total = sum(anchos) + track * (len(s) - 1)
        x0 = x - total / 2 if ancla[0] == "m" else (x - total if ancla[0] == "r" else x)
        for ch, w in zip(s, anchos):
            self.d.text((x0 * S, y * S), ch, font=f, fill=self.c(col, a), anchor="l" + ancla[1])
            x0 += w + track

    def pastilla(self, x, y, s, tam, fondo=AMARILLO, tinta=ACERO, a=255, esc=1.0, ancla="m", pad=.55, peso="Bold"):
        """Pastilla redonda con texto (las etiquetas amarillas de CNBC). ancla m/l/r sobre x."""
        if esc <= .02:
            return
        tam2 = tam * esc
        w, h = self.medir(s, tam2, peso)
        hh = tam2 * 1.5
        ww = w + tam2 * pad * 2
        x0 = x - ww / 2 if ancla == "m" else (x if ancla == "l" else x - ww)
        self.rect(x0, y - hh / 2, x0 + ww, y + hh / 2, hh / 2, fill=fondo, a=a)
        self.texto(x0 + ww / 2, y + tam2 * .04, s, tam2, tinta, "mm", a, peso)
        return ww, hh

    def pegar(self, ruta_o_img, cx, cy, h=None, w=None, a=1.0, cubrir=None, giro=0, voltear=False, desv=None):
        """Pega una imagen centrada en (cx, cy). h/w = alto/ancho en px de 1080 (contain). cubrir=(w, h) = recorta tipo cover."""
        im = imagen(ruta_o_img) if isinstance(ruta_o_img, str) else ruta_o_img
        if cubrir:
            cw, ch = cubrir
            k = max(cw / im.width, ch / im.height)
            nw, nh = im.width * k, im.height * k
            x0, y0 = max(0.0, (nw - cw) / 2), max(0.0, (nh - ch) * (.25 if nh > nw else .5))
            im = im.resize((max(1, int(cw * S)), max(1, int(ch * S))), Image.LANCZOS,
                           box=(x0 / k, y0 / k, (x0 + cw) / k, (y0 + ch) / k))
        else:
            if h and w:
                k = min(h / im.height, w / im.width)
            elif h:
                k = h / im.height
            else:
                k = w / im.width
            im = im.resize((max(1, int(im.width * k * S)), max(1, int(im.height * k * S))), Image.LANCZOS)
        if voltear:
            im = im.transpose(Image.FLIP_TOP_BOTTOM)
        if desv is not None:                 # degradado de alfa (reflejo): de desv[0] a desv[1] de arriba abajo
            g = np.linspace(desv[0], desv[1], im.height)[:, None]
            arr = np.asarray(im).copy()
            arr[..., 3] = (arr[..., 3] * g).astype(np.uint8)
            im = Image.fromarray(arr)
        if giro:
            im = im.rotate(giro, resample=Image.BICUBIC, expand=True)
        if a < 1:
            arr = np.asarray(im).copy()
            arr[..., 3] = (arr[..., 3] * max(0.0, a)).astype(np.uint8)
            im = Image.fromarray(arr)
        self.im.alpha_composite(im, (int(cx * S - im.width / 2), int(cy * S - im.height / 2)))
        return im.width / S, im.height / S

    def capa(self):
        """Capa 2× aparte (para recortar huecos: donas, máscaras) que luego se funde con fundir()."""
        im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
        return im, ImageDraw.Draw(im)

    def fundir(self, im):
        self.im.alpha_composite(im)


# ------------------------------------------------------------------ fondo, firma y composición
_FONDO = {}


def fondo():
    if "f" not in _FONDO:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W * .5) / (W * .62)) ** 2 + ((yy - H * .42) / (H * .75)) ** 2)
        k = np.clip(r, 0, 1.4)[..., None] / 1.4
        c0, c1 = np.array((24, 60, 98), np.float32), np.array(AZUL_HONDO, np.float32)
        img = c0 * (1 - k) ** 1.4 + c1 * (1 - (1 - k) ** 1.4)
        # retícula de plano de ingeniería, casi invisible
        fino = ((xx % 48) < 1.2) | ((yy % 48) < 1.2)
        grueso = ((xx % 192) < 1.6) | ((yy % 192) < 1.6)
        img += fino[..., None] * np.array((10, 22, 30)) * .35 + grueso[..., None] * np.array((14, 34, 46)) * .45
        img *= (1 - .55 * np.clip(r - .55, 0, 1) ** 1.6)[..., None]
        _FONDO["f"] = img
        rng = np.random.default_rng(7)
        _FONDO["g"] = [rng.normal(0, 2.2, (H, W, 1)).astype(np.float32) for _ in range(4)]
    return _FONDO["f"]


def _logo_mpm():
    if "logo" not in _FONDO:
        im = imagen(os.path.join(RAIZ, "videos", "mpm_monster", "pegatinas", "logo_mpm.png")).resize((74, 74), Image.LANCZOS)
        m = Image.new("L", (74 * 4, 74 * 4), 0)
        ImageDraw.Draw(m).ellipse((0, 0, 74 * 4 - 1, 74 * 4 - 1), fill=215)
        im.putalpha(m.resize((74, 74), Image.LANCZOS))
        _FONDO["logo"] = im
    return _FONDO["logo"]


def componer(L, t, zoom=1.0, cx=.5, cy=.5, fuente_txt=None, logo=True, encima=None):
    """Fondo + sombra suave + brillo + capa principal (con cámara) → RGB 1920×1080 (bytes)."""
    base = fondo() + _FONDO["g"][int(t * FPS) % 4]
    cw, ch = W * S / zoom, H * S / zoom
    x0, y0 = (W * S - cw) * cx, (H * S - ch) * cy
    ov = L.im.convert("RGBa").resize((W, H), Image.BOX, box=(x0, y0, x0 + cw, y0 + ch)).convert("RGBA")
    arr = np.asarray(ov).astype(np.float32)
    a = arr[..., 3:4] / 255
    # sombra (desenfoque del alfa, corrida hacia abajo)
    sh = np.asarray(ov.getchannel("A").filter(ImageFilter.GaussianBlur(12))).astype(np.float32)[..., None] / 255
    sh = np.roll(sh, 9, axis=0) * .55
    base = base * (1 - sh)
    if L.brillo:
        gz = L.gl.crop((x0 / S, y0 / S, (x0 + cw) / S, (y0 + ch) / S)).resize((W, H), Image.BILINEAR)
        g1 = np.asarray(gz.filter(ImageFilter.GaussianBlur(16))).astype(np.float32)
        g2 = np.asarray(gz.filter(ImageFilter.GaussianBlur(5))).astype(np.float32)
        base = base + (g1[..., :3] * g1[..., 3:4] / 255) * .9 + (g2[..., :3] * g2[..., 3:4] / 255) * .35
    base = base * (1 - a) + arr[..., :3] * a
    out = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")
    if encima is not None:                       # capas sin cámara ni sombra (líquido a pantalla completa)
        out.paste(encima.resize((W, H), Image.BOX) if encima.width != W else encima, (0, 0),
                  (encima.resize((W, H), Image.BOX) if encima.width != W else encima))
    if logo or fuente_txt:
        dd = ImageDraw.Draw(out, "RGBA")
        if logo:
            lg = _logo_mpm()
            out.paste(lg, (W - 74 - 46, 40), lg)
        if fuente_txt:
            f = ImageFont.truetype(FB, 19)
            f.set_variation_by_name("Regular")
            dd.text((52, H - 40), fuente_txt, font=f, fill=GRIS + (210,), anchor="ls")
    return out.tobytes()


# ------------------------------------------------------------------ piezas reutilizables
def palabras(L, x, y, txt, tam, t, t0, col=BLANCO, paso=.07, peso="Bold", ancla="m", dur=.45):
    """Título que entra palabra por palabra subiendo (centrado o a la izquierda)."""
    ws = txt.split(" ")
    anchos = [L.medir(w_, tam, peso)[0] for w_ in ws]
    esp = tam * .28
    total = sum(anchos) + esp * (len(ws) - 1)
    xx = x - total / 2 if ancla == "m" else x
    for i, (w_, aw) in enumerate(zip(ws, anchos)):
        u = eo(seg(t, t0 + i * paso, t0 + i * paso + dur))
        if u > 0:
            L.texto(xx, y + (1 - u) * tam * .6, w_, tam, col, "ls", 255 * u, peso)
        xx += aw + esp


def kicker(L, x, y, txt, t, t0, tam=30, col=NARANJA):
    """Rótulo de sección arriba a la izquierda: barra naranja que crece + texto que se desliza."""
    u = eo(seg(t, t0, t0 + .5))
    L.rect(x, y - 22, x + 8, y + 22, 2, fill=col, a=255 * u)
    v = eo(seg(t, t0 + .15, t0 + .7))
    if v > 0:
        L.texto(x + 26 - (1 - v) * 30, y + 2, txt, tam, BLANCO, "lm", 255 * v, "Bold", track=2)


def liquido(t, u, modo="entra", col=NARANJA, col2=NARANJA_OSC, n=9, semilla=3):
    """Transición de LÍQUIDO (como la garra verde de CNBC, en naranja). Capa 1920×1080 aparte (va encima, sin sombra).
    modo «entra»: cae desde arriba con lenguas hasta cubrir todo (u 0→1). «sale»: el líquido sigue cayendo y se va por abajo."""
    im = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(semilla)
    cxs = np.linspace(-60, W + 60, n) + rng.uniform(-60, 60, n)
    ws = rng.uniform(150, 260, n)
    dl = rng.uniform(0, .22, n)
    largo = rng.uniform(180, 420, n)
    xs = np.arange(0, W + 9, 8)
    for capa, (cc, adel) in enumerate(((col2, .07), (col, 0.0))):
        uu = cl(u + adel)
        if modo == "entra":
            base = lerp(-160, H + 260, eio(uu))
            ys = np.full(xs.shape, base, np.float32)
            for j in range(n):
                z = np.clip(np.abs(xs - cxs[j]) / (ws[j] * .5), 0, 1)
                lj = largo[j] * math.sin(math.pi * cl(uu * 1.25 - dl[j]))
                ys = np.maximum(ys, base + lj * (np.cos(np.pi * z) + 1) / 2 * (z < 1))
            pts = [(0, -10)] + [(x, y) for x, y in zip(xs, ys)] + [(W, -10)]
        else:
            base = lerp(-60, H + 520, eio(uu))
            ys = np.full(xs.shape, base, np.float32)
            for j in range(n):
                z = np.clip(np.abs(xs - cxs[j]) / (ws[j] * .5), 0, 1)
                lj = largo[j] * math.sin(math.pi * cl(uu * 1.1 + dl[j] * .5)) * 1.1
                ys = np.minimum(ys, base - lj * (np.cos(np.pi * z) + 1) / 2 * (z < 1))
            pts = [(0, H + 10)] + [(x, y) for x, y in zip(xs, ys)] + [(W, H + 10)]
        d.polygon([(x * 2, y * 2) for x, y in pts], fill=tuple(cc) + (255,))
        if capa == 1:                         # brillo del borde del líquido
            d.line([(x * 2, y * 2 + (6 if modo == "entra" else -6)) for x, y in pts[1:-1]],
                   fill=(255, 190, 120, 90), width=6)
    return im


# ------------------------------------------------------------------ íconos simples (blanco sobre nodo)
def icono(L, tipo, cx, cy, s, col=BLANCO, a=255):
    k = s / 100
    if tipo == "fabrica":
        pts = [(-42, 36), (-42, -6), (-20, -22), (-20, -6), (2, -22), (2, -6), (24, -22), (24, -40), (38, -40), (38, 36)]
        L.poli([(cx + x * k, cy + y * k) for x, y in pts], col, a)
        for i in range(3):
            L.rect(cx + (-32 + i * 22) * k, cy + 8 * k, cx + (-20 + i * 22) * k, cy + 22 * k, 1, fill=AZUL_PANEL, a=a)
    elif tipo == "camion":
        L.rect(cx - 44 * k, cy - 26 * k, cx + 10 * k, cy + 16 * k, 3 * k, fill=col, a=a)
        L.poli([(cx + 14 * k, cy - 14 * k), (cx + 32 * k, cy - 14 * k), (cx + 44 * k, cy + 2 * k), (cx + 44 * k, cy + 16 * k),
                (cx + 14 * k, cy + 16 * k)], col, a)
        for x in (-28, 28):
            L.circulo(cx + x * k, cy + 22 * k, 10 * k, fill=col, a=a)
            L.circulo(cx + x * k, cy + 22 * k, 4 * k, fill=AZUL_PANEL, a=a)
    elif tipo == "tienda":
        L.rect(cx - 36 * k, cy - 6 * k, cx + 36 * k, cy + 36 * k, 2, fill=col, a=a)
        for i in range(4):
            x0 = cx - 40 * k + i * 20 * k
            L.poli([(x0, cy - 30 * k), (x0 + 20 * k, cy - 30 * k), (x0 + 20 * k, cy - 8 * k), (x0, cy - 8 * k)],
                   NARANJA if i % 2 == 0 else col, a)
        L.rect(cx - 10 * k, cy + 10 * k, cx + 10 * k, cy + 36 * k, 1, fill=AZUL_PANEL, a=a)


# ------------------------------------------------------------------ mapa de puntos del mundo
def puntos_mundo(paso=11, x0=60, y0=215, ancho=1800, lat_n=80, lat_s=-58):
    """Mapa del mundo hecho de puntos (Natural Earth 50 m), equirectangular. Devuelve (lista de (x, y), proyección)."""
    cache = os.path.join(RAIZ, "nucleo", "datos", f"mundo_puntos_{paso}.json")
    alto = ancho * (lat_n - lat_s) / 360

    def proy(lat, lon):
        return x0 + (lon + 180) / 360 * ancho, y0 + (lat_n - lat) / (lat_n - lat_s) * alto
    if os.path.exists(cache):
        return [tuple(p) for p in json.load(open(cache))], proy
    gj = json.load(open(os.path.join(RAIZ, "videos", "historia_china", "datos", "ne_50m_admin_0_countries.geojson"),
                        encoding="utf-8"))
    m = Image.new("L", (int(ancho), int(alto)), 0)
    dm = ImageDraw.Draw(m)
    for f in gj["features"]:
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for p in polys:
            ring = p[0]
            dm.polygon([((lon + 180) / 360 * ancho, (lat_n - lat) / (lat_n - lat_s) * alto) for lon, lat in ring], fill=255)
    arr = np.asarray(m)
    pts = []
    for yy in np.arange(paso / 2, alto, paso):
        for xx in np.arange(paso / 2, ancho, paso):
            if arr[int(yy), int(xx)]:
                pts.append((round(x0 + xx, 1), round(y0 + yy, 1)))
    json.dump(pts, open(cache, "w"))
    return pts, proy


# ================================================================== MAPAS (kit 2, 30-nov-2026)
_GEO = {}


def _mascara_tierra(ancho=1440):
    """Tierra del mundo en equirectangular (ancho × ancho/2), 255 = tierra. Natural Earth 50 m. En caché."""
    ruta = os.path.join(RAIZ, "nucleo", "datos", f"mundo_tierra_{ancho}.npy")
    if os.path.exists(ruta):
        return np.load(ruta)
    k = ancho / 360
    gj = json.load(open(os.path.join(RAIZ, "videos", "historia_china", "datos", "ne_50m_admin_0_countries.geojson"),
                        encoding="utf-8"))
    m = Image.new("L", (ancho, ancho // 2), 0)
    dm = ImageDraw.Draw(m)
    for f in gj["features"]:
        g = f["geometry"]
        for p in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
            dm.polygon([((lon + 180) * k, (90 - lat) * k) for lon, lat in p[0]], fill=255)
    arr = np.asarray(m).copy()
    np.save(ruta, arr)
    return arr


def puntos_latlon(paso=1.4):
    """Puntos de tierra repartidos parejo sobre la esfera (para el GLOBO): array (n, 2) de (lat, lon)."""
    k = ("ll", paso)
    if k not in _GEO:
        m = _mascara_tierra()
        f = m.shape[1] / 360
        pts = []
        for lat in np.arange(-58 + paso / 2, 84, paso):
            dl = paso / max(.2, math.cos(math.radians(lat)))
            for lon in np.arange(-180 + dl / 2, 180, dl):
                if m[min(m.shape[0] - 1, int((90 - lat) * f)), int((lon + 180) * f) % m.shape[1]]:
                    pts.append((lat, lon))
        _GEO[k] = np.array(pts, np.float32)
    return _GEO[k]


def orto(lat, lon, lat0, lon0):
    """Proyección ortográfica (globo visto desde lat0, lon0). Devuelve x, y (unidad = radio) y z (>0 = cara visible)."""
    f, l = np.radians(lat), np.radians(lon)
    f0, l0 = math.radians(lat0), math.radians(lon0)
    x = np.cos(f) * np.sin(l - l0)
    y = math.cos(f0) * np.sin(f) - math.sin(f0) * np.cos(f) * np.cos(l - l0)
    z = math.sin(f0) * np.sin(f) + math.cos(f0) * np.cos(f) * np.cos(l - l0)
    return x, y, z


def gran_circulo(a, b, n=80):
    """Puntos (lat, lon) del arco de gran círculo entre a=(lat, lon) y b."""
    def v(p):
        f, l = math.radians(p[0]), math.radians(p[1])
        return np.array((math.cos(f) * math.cos(l), math.cos(f) * math.sin(l), math.sin(f)))
    va, vb = v(a), v(b)
    om = math.acos(max(-1, min(1, float(va @ vb))))
    out = []
    for i in range(n + 1):
        u = i / n
        p = (math.sin((1 - u) * om) * va + math.sin(u * om) * vb) / max(1e-6, math.sin(om))
        out.append((math.degrees(math.asin(max(-1, min(1, p[2])))), math.degrees(math.atan2(p[1], p[0]))))
    return out, om


def estados_mx():
    """[(nombre, [anillos de (lon, lat)])] de los 32 estados (Natural Earth admin-1)."""
    if "edos" not in _GEO:
        gj = json.load(open(os.path.join(RAIZ, "videos", "historia_aztecas", "datos", "estados_mx.geojson"), encoding="utf-8"))
        out = []
        for f in gj["features"]:
            g = f["geometry"]
            polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
            nombre = f["properties"].get("name") or "?"
            out.append((nombre, [p[0] for p in polys]))
        _GEO["edos"] = out
    return _GEO["edos"]


class Proy:
    """Proyección plana lineal en lon/lat (equirectangular corregida por coseno): centro (lat_c, lon_c), k px por grado."""
    def __init__(self, lat_c, lon_c, k, cx=960, cy=540):
        self.lat_c, self.lon_c, self.k, self.cx, self.cy = lat_c, lon_c, k, cx, cy
        self.kx = k * math.cos(math.radians(lat_c))

    def __call__(self, lat, lon):
        return self.cx + (lon - self.lon_c) * self.kx, self.cy - (lat - self.lat_c) * self.k

    def anillo(self, ring):
        return [self(lat, lon) for lon, lat in ring]


def relieve_mx_rgba():
    """Relieve de México sombreado en la paleta del canal (azules acero + luz), mar transparente. RGBA en la malla lon/lat
    de relieve_mx.npz (fila 0 = latitud 14°, se voltea para que arriba sea norte). Devuelve (imagen, lat_s, lon_o, paso)."""
    if "rel" not in _GEO:
        d = np.load(os.path.join(RAIZ, "nucleo", "datos", "relieve_mx.npz"))
        alt = d["alt"].astype(np.float32)[::-1]
        lat_n = float(d["lat0"]) + (alt.shape[0] - 1) * float(d["paso"])
        gy, gx = np.gradient(alt)
        luz = np.clip(.62 + (-gx * .7 + gy * .7) * .004, 0, 1.25)
        h = np.clip(alt / 3200, 0, 1)
        bajo, alto = np.array((26, 64, 104), np.float32), np.array((92, 150, 196), np.float32)
        col = bajo * (1 - h[..., None]) + alto * h[..., None]
        col = col * luz[..., None]
        a = np.where(alt > 0, 255, 0).astype(np.uint8)
        rgba = np.dstack([np.clip(col, 0, 255).astype(np.uint8), a])
        _GEO["rel"] = (Image.fromarray(rgba, "RGBA"), lat_n, float(d["lon0"]), float(d["paso"]))
    return _GEO["rel"]


def pegar_relieve(L, P, a=1.0):
    """Pega el relieve de México en el lienzo según la proyección P (Proy)."""
    im, lat_n, lon_o, paso = relieve_mx_rgba()
    x0, y0 = P(lat_n, lon_o)
    x1, y1 = P(lat_n - im.height * paso, lon_o + im.width * paso)
    # sólo la parte visible
    vx0, vy0, vx1, vy1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if vx1 <= vx0 or vy1 <= vy0:
        return
    sx, sy = im.width / (x1 - x0), im.height / (y1 - y0)
    box = ((vx0 - x0) * sx, (vy0 - y0) * sy, (vx1 - x0) * sx, (vy1 - y0) * sy)
    sub = im.resize((int((vx1 - vx0) * S), int((vy1 - vy0) * S)), Image.BILINEAR, box=box)
    if a < 1:
        arr = np.asarray(sub).copy()
        arr[..., 3] = (arr[..., 3] * a).astype(np.uint8)
        sub = Image.fromarray(arr)
    L.im.alpha_composite(sub, (int(vx0 * S), int(vy0 * S)))


def catmull(pts, n=16):
    """Curva suave que pasa por todos los puntos."""
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for j in range(n):
            u = j / n
            out.append(tuple(.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * u + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * u * u +
                                   (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * u ** 3) for k in (0, 1)))
    out.append(pts[-1])
    return out


# ================================================================== FORMAS QUE SE TRANSFORMAN (kit 3, 30-nov-2026)
def remuestrear(pts, n=160):
    """Contorno cerrado → n puntos repartidos por igual a lo largo (para transformar una forma en otra)."""
    p = list(pts) + [pts[0]]
    acc = _largos(p)
    out = []
    for i in range(n):
        out.append(punto_en(p, i / n))
    # empezar por el punto más alto-izquierdo para que la transformación no gire
    j = min(range(n), key=lambda q: (out[q][1] * 3 + out[q][0]))
    return out[j:] + out[:j]


def transformar(a, b, u):
    """Mezcla dos contornos remuestreados (mismo n)."""
    return [(lerp(p[0], q[0], u), lerp(p[1], q[1], u)) for p, q in zip(a, b)]


def rect_redondo(cx, cy, w, h, r, n=10):
    """Contorno de un rectángulo redondeado (lista de puntos)."""
    pts = []
    for (x, y, a0) in ((cx + w / 2 - r, cy - h / 2 + r, -90), (cx + w / 2 - r, cy + h / 2 - r, 0),
                       (cx - w / 2 + r, cy + h / 2 - r, 90), (cx - w / 2 + r, cy - h / 2 + r, 180)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    return pts


def circulo_pts(cx, cy, r, n=64):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


# ================================================================== LÍNEA DE PRODUCCIÓN 2D (kit 4, 30-nov-2026)
ACERO_C, ACERO_M, ACERO_O = (88, 116, 146), (52, 76, 104), (30, 46, 66)
VERDE_OK = (90, 220, 140)


def maquina(L, x0, y0, x1, y1, nombre=None, t=0.0, a=255, luz=True, franja=True, r=10):
    """Carcasa de máquina en acero del canal: cuerpo, filo de luz arriba, franja de seguridad y foco de estado."""
    L.rect(x0, y0, x1, y1, r, fill=ACERO_M, a=a)
    L.rect(x0, y0, x1, y0 + min(14, (y1 - y0) * .15), r, fill=ACERO_C, a=a)
    L.rect(x0 + 4, y1 - 10, x1 - 4, y1, 3, fill=ACERO_O, a=a)
    if franja and x1 - x0 > 60:
        yy = y1 - 26
        L.rect(x0 + 8, yy - 8, x1 - 8, yy + 8, 2, fill=AMARILLO, a=a)
        for xx in np.arange(x0 + 8, x1 - 16, 22):
            L.poli([(xx, yy + 8), (xx + 10, yy - 8), (xx + 18, yy - 8), (xx + 8, yy + 8)], ACERO, a)
    if luz:
        on = (int(t * 2.2 + x0) % 2) == 0
        L.circulo(x1 - 22, y0 + 30, 7, fill=VERDE_OK if on else (40, 80, 60), a=a, g=on)
    if nombre:
        L.rect(x0 + 14, y0 + 20, x0 + 22 + L.medir(nombre, 18, "SemiBold")[0] + 10, y0 + 44, 4, fill=ACERO_O, a=a)
        L.texto(x0 + 23, y0 + 33, nombre, 18, HUESO, "lm", a, "SemiBold")


def banda(L, x0, x1, y, t, vel=140, alto=16, a=255, patas=True):
    """Banda transportadora de perfil: cinta oscura con marcas que avanzan, rodillos que giran y patas."""
    L.rect(x0, y, x1, y + alto, alto / 2, fill=(22, 30, 40), a=a)
    off = (t * vel) % 40
    for xx in np.arange(x0 + off, x1 - 4, 40):
        L.linea([(xx, y + 3), (xx, y + alto - 3)], (70, 90, 112), 2, a, puntas=False)
    for xx in np.arange(x0 + alto / 2, x1, 70):
        L.circulo(xx, y + alto / 2, alto * .32, fill=ACERO_C, a=a)
        ang = t * vel / (alto * .32) * .5
        L.linea([(xx - alto * .3 * math.cos(ang), y + alto / 2 - alto * .3 * math.sin(ang)),
                 (xx + alto * .3 * math.cos(ang), y + alto / 2 + alto * .3 * math.sin(ang))], ACERO_O, 2, a, puntas=False)
    if patas:
        for xx in np.arange(x0 + 30, x1 - 20, 220):
            L.rect(xx, y + alto, xx + 10, y + alto + 90, 2, fill=ACERO_O, a=a)


def chispas(L, x, y, t, n=14, largo=60, col=AMARILLO, semilla=0, a=255):
    """Ráfaga de chispas (cambia en cada cuadro)."""
    rng = np.random.default_rng(int(t * FPS) * 7 + semilla)
    for _ in range(n):
        ang = rng.uniform(-math.pi, 0) if rng.random() < .7 else rng.uniform(0, math.pi)
        r0, r1 = rng.uniform(4, 16), rng.uniform(.4, 1) * largo
        L.linea([(x + r0 * math.cos(ang), y + r0 * math.sin(ang)), (x + r1 * math.cos(ang), y + r1 * math.sin(ang))],
                col if rng.random() < .7 else BLANCO, rng.uniform(1.5, 3), a, g=True, puntas=False)
    L.circulo(x, y, 10, fill=BLANCO, a=a, g=True)


def brazo(L, bx, by, a1, a2, l1=150, l2=130, col=NARANJA, a=255, ancho=30):
    """Brazo robótico de 2 tramos (ángulos en grados, 0 = derecha, positivo hacia abajo). Devuelve la punta."""
    r1, r2 = math.radians(a1), math.radians(a1 + a2)
    cx, cy = bx + l1 * math.cos(r1), by + l1 * math.sin(r1)
    tx, ty = cx + l2 * math.cos(r2), cy + l2 * math.sin(r2)
    L.rect(bx - 46, by + 10, bx + 46, by + 40, 6, fill=ACERO_O, a=a)
    L.rect(bx - 30, by - 10, bx + 30, by + 14, 6, fill=ACERO_M, a=a)
    L.linea([(bx, by), (cx, cy)], col, ancho, a)
    L.linea([(cx, cy), (tx, ty)], mezcla(col, BLANCO, .2), ancho * .75, a)
    for (px, py, rr) in ((bx, by, ancho * .75), (cx, cy, ancho * .62)):
        L.circulo(px, py, rr, fill=ACERO_C, a=a)
        L.circulo(px, py, rr * .4, fill=ACERO_O, a=a)
    L.circulo(tx, ty, ancho * .35, fill=ACERO_O, a=a)
    return tx, ty


def burbujas(L, x0, x1, y0, y1, t, n=24, r=6, col=BLANCO, a=160, semilla=1, vel=80):
    """Burbujas que suben dentro de un recipiente (agua, aceite)."""
    rng = np.random.default_rng(semilla)
    xs, fases, rs = rng.uniform(x0, x1, n), rng.uniform(0, 1, n), rng.uniform(.4, 1, n)
    h = y1 - y0
    for x, f, rr in zip(xs, fases, rs):
        u = (f + t * vel / h) % 1
        L.circulo(x + 6 * math.sin(t * 4 + f * 9), y1 - u * h, r * rr, borde=col, w=1.6, a=a * (1 - u))


def contador_piezas(L, x, y, n, etiqueta="PIEZAS", col=NARANJA, a=255):
    """Contador de producción del canal (firma de Mil por Minuto)."""
    s = f"{int(n):,}".replace(",", " ")
    w = max(250, L.medir(s, 52)[0] + 60)
    L.rect(x - w, y, x, y + 104, 14, fill=AZUL_PANEL, borde=CIAN, w=1.5, a=225 * a / 255, ab=90 * a / 255)
    L.texto(x - w + 26, y + 28, etiqueta, 18, CIAN, "lm", a, "SemiBold", track=3)
    L.texto(x - 24, y + 70, s, 52, col, "rm", a)


# ------------------------------------------------------------------ adaptador al motor SECUENCIA (mpm_nescafe, 30-nov-2026)
def fx(esc, logo=True):
    """Convierte una escena del kit en un FX del motor secuencia: esc(L, t, marcas) -> dict(zoom, cx, cy, fuente_txt, encima)
    (o None). Devuelve fn(dt, dur, marcas) -> BGRA a cuadro entero, para `tipo="pantalla"` en efectos.py."""
    def fn(dt, dur, marcas):
        L = Lienzo()
        r = esc(L, dt, marcas) or {}
        b = componer(L, dt, logo=logo, **r)
        rgb = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        return np.dstack([rgb[..., ::-1], np.full((H, W), 255, np.uint8)])
    return fn


# ------------------------------------------------------------------ R48 · animaciones nuevas de mpm_nescafe (30-nov-2026)
def ticket(L, t, renglones, total, cx=960, y0=150, ancho=820, t0=.2, paso=.45, titulo="SUPERMERCADO", pie=None):
    """35 · TICKET de compra que se imprime renglón por renglón (sale de una ranura, con borde dentado) y al final el TOTAL
    golpea con una pastilla amarilla. renglones = [(texto, importe)]; total = (texto, importe)."""
    n = len(renglones) + 3
    alto_tot = 120 + n * 78 + 70
    u = eo(seg(t, t0, t0 + paso * (n + 1)))
    vis = alto_tot * u                                  # cuánto papel ha salido
    x0, x1 = cx - ancho / 2, cx + ancho / 2
    # ranura de la impresora
    L.rect(x0 - 40, y0 - 34, x1 + 40, y0 + 6, 12, fill=ACERO, borde=GRIS, w=1.5)
    L.rect(x0 - 10, y0 - 8, x1 + 10, y0 + 2, 3, fill=(2, 4, 8))
    if vis < 4:
        return
    y1 = y0 + vis
    L.rect(x0, y0, x1, y1, 0, fill=(244, 240, 228))
    dz = 14                                             # borde dentado
    pts = [(x0, y1)]
    k = 0
    xx = x0
    while xx < x1:
        pts += [(xx + dz / 2, y1 + (dz * .7 if k % 2 == 0 else 0))]
        xx += dz / 2
        k += 1
    pts += [(x1, y1)]
    L.poli(pts + [(x1, y1 - 2), (x0, y1 - 2)], (244, 240, 228))
    tinta = (40, 38, 36)

    def renglon(i, izq, der, tam=42, col=tinta, peso="SemiBold"):
        yy = y0 + 70 + i * 78
        if yy + 20 < y1:
            L.texto(x0 + 40, yy, izq, tam, col, "lm", 255, peso)
            if der:
                L.texto(x1 - 40, yy, der, tam, col, "rm", 255, peso)
    renglon(0, titulo, None, 46, tinta, "Bold")
    L.discontinua([(x0 + 30, y0 + 126), (x1 - 30, y0 + 126)], tinta, 2, 200) if vis > 110 else None
    for i, (a_, b_) in enumerate(renglones):
        renglon(i + 1.2, a_, b_)
    yt = y0 + 70 + (len(renglones) + 1.6) * 78
    if yt < y1:
        L.discontinua([(x0 + 30, yt - 40), (x1 - 30, yt - 40)], tinta, 2, 200)
        L.texto(x0 + 40, yt, total[0], 50, tinta, "lm", 255, "Bold")
        tg = t0 + paso * (n + 1)
        g = back(seg(t, tg, tg + .45))
        if g > 0:
            L.pastilla(x1 - 40, yt, total[1], 54, esc=g, ancla="r")
    if pie and t > t0 + paso * (n + 1.5):
        a = 255 * eo(seg(t, t0 + paso * (n + 1.5), t0 + paso * (n + 2.2)))
        L.texto(cx, y1 + 60, pie, 30, HUESO, "mm", a, "SemiBold")


def balanza(L, t, izq, der, cx=960, cy=560, t0=.2, inclina=None, titulo=None):
    """36 · BALANZA de platillos que se inclina hacia el lado que pesa más. izq/der = dict(valor="$43", texto="1 kg de
    grano", peso=43, icono=ruta|None). Los platillos bajan con rebote; `inclina` fuerza el ángulo final (grados)."""
    u = back(seg(t, t0, t0 + .6))
    L.rect(cx - 16, cy - 230, cx + 16, cy + 250, 6, fill=ACERO, borde=GRIS, w=1.5, a=255 * u)   # poste
    L.rect(cx - 170, cy + 236, cx + 170, cy + 268, 10, fill=ACERO, borde=GRIS, w=1.5, a=255 * u)  # base
    L.circulo(cx, cy - 232, 22, fill=NARANJA, a=255 * u, g=True)
    pi_, pd_ = float(izq.get("peso", 1)), float(der.get("peso", 1))
    ang_fin = inclina if inclina is not None else max(-16, min(16, (pd_ - pi_) / max(pi_, pd_) * 16))
    v = seg(t, t0 + .9, t0 + 2.2)
    osc = math.exp(-4 * v) * math.cos(v * 14) if v > 0 else 1
    ang = math.radians(ang_fin * (1 - osc) if v > 0 else 0)
    brazo = 420
    px = [cx - brazo * math.cos(ang), cx + brazo * math.cos(ang)]
    py = [cy - 232 - brazo * math.sin(ang), cy - 232 + brazo * math.sin(ang)]
    L.linea([(px[0], py[0]), (px[1], py[1])], HUESO, 10, 255 * u)
    for k, lado in enumerate((izq, der)):
        x, y = px[k], py[k]
        L.linea([(x, y), (x - 120, y + 200)], GRIS, 3, 255 * u)
        L.linea([(x, y), (x + 120, y + 200)], GRIS, 3, 255 * u)
        L.rect(x - 160, y + 196, x + 160, y + 214, 9, fill=HUESO, a=255 * u)
        w_ = eo(seg(t, t0 + .5 + k * .25, t0 + 1.1 + k * .25))
        if lado.get("icono") and w_ > 0:
            L.pegar(lado["icono"], x, y + 120, h=150, a=w_)
        if w_ > 0:
            L.pastilla(x, y + 270, lado["valor"], 54, esc=back(w_), fondo=AMARILLO if k else NARANJA, tinta=ACERO)
            L.texto(x, y + 340, lado["texto"], 30, BLANCO, "mm", 255 * w_, "SemiBold")
    if titulo:
        palabras(L, cx, 110, titulo, 56, t, t0)


def embudo(L, t, etapas, cx=960, y0=210, ancho0=1180, ancho1=260, alto=640, t0=.2, paso=.7, titulo=None, unidad="kg"):
    """37 · EMBUDO DE MERMA: cada franja es una etapa (nombre, cantidad) que se angosta en proporción a lo que queda;
    las cantidades cuentan hacia abajo y cae «polvo» por la boca. etapas = [("Cereza", 10.0), ("Pergamino", 2.4), …]."""
    n = len(etapas)
    h = alto / n
    vmax = max(v for _, v in etapas)
    for i, (nom, val) in enumerate(etapas):
        u = eo(seg(t, t0 + i * paso, t0 + i * paso + .55))
        if u <= 0:
            continue
        wa = ancho1 + (ancho0 - ancho1) * (etapas[i][1] / vmax) ** .55
        wb = ancho1 + (ancho0 - ancho1) * (etapas[min(i + 1, n - 1)][1] / vmax) ** .55 if i < n - 1 else ancho1 * .8
        ya, yb = y0 + i * h, y0 + (i + 1) * h - 10
        col = mezcla((150, 92, 52), (70, 40, 22), i / max(1, n - 1))
        L.poli([(cx - wa / 2 * u, ya), (cx + wa / 2 * u, ya), (cx + wb / 2 * u, yb), (cx - wb / 2 * u, yb)], col, 255)
        L.linea([(cx - wa / 2 * u, ya), (cx + wa / 2 * u, ya)], AMARILLO if i == n - 1 else HUESO, 2, 200)
        cuenta = val * eo(seg(t, t0 + i * paso + .1, t0 + i * paso + .7))
        txt = (f"{cuenta:.1f}" if val < 100 else f"{cuenta:,.0f}").replace(".0", "") + f" {unidad}"
        L.texto(cx, (ya + yb) / 2, txt, 46, AMARILLO if i == n - 1 else BLANCO, "mm", 255 * u, "Bold", g=i == n - 1)
        L.texto(cx - wa / 2 * u - 30, (ya + yb) / 2, nom.upper(), 30, HUESO, "rm", 255 * u, "SemiBold", track=2)
    tb = t0 + n * paso
    if t > tb:                                          # polvo que cae por la boca
        for k in range(18):
            ph = ((t - tb) * .8 + k / 18) % 1
            x = cx + math.sin(k * 7.3) * ancho1 * .25
            y = y0 + alto + ph * 160
            L.circulo(x, y, 4, fill=(120, 72, 40), a=255 * (1 - ph))
    if titulo:
        palabras(L, cx, 130, titulo, 52, t, t0)
