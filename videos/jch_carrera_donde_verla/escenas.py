# -*- coding: utf-8 -*-
"""Reel VERTICAL «Carrera de motos en el cañón: horarios y las mejores curvas para verla».
Cada cuadro = el 3D ya renderizado (previews/c3d/NNNNN.jpg: relieve real + satélite, `render3d_jch.py` según `plan3d.py`) +
los CLIPS REALES de la ruta (previews/clips/, `_clips.py`), que se congelan y vuelan como TARJETA hasta clavarse en su curva
del modelo 3D + rótulos por código anclados a la voz y a las anclas proyectadas (previews/c3d/anc.npy).
Datos: horarios y cifras del docstring de guion.py; km y ángulos medidos en `_geo.py` (geo/curvas.json)."""
import math
import os
import sys
from functools import lru_cache

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
import plan3d as PL  # noqa: E402
import _clips as CLP  # noqa: E402
from plan3d import T0, T1, lerp, pr, smooth, ww  # noqa: E402

W, H, FPS = 1080, 1920, 30
TL, TOTAL = PL.TL, PL.TOTAL
NF = int(round(TOTAL * FPS))
C3D = os.path.join(AQUI, "previews", "c3d")
AMA, ROJO, VERDE, BLANCO, NEGRO, GRIS = (255, 204, 0), (232, 52, 46), (40, 190, 110), (250, 248, 240), (12, 12, 14), (30, 32, 38)
NARANJA = (255, 140, 30)
CRED_3D = "Imágenes: Esri, Maxar · Relieve: SRTM · Trazo: © OpenStreetMap"
NOMBRES = ["LA HERRADURA", "LAS PALMAS", "TRÁILER QUEMADO", "SANTA ROSA", "META · LOS BURRITOS"]
KMS = ["KM 82", "KM 87", "KM 92", "KM 94", "KM 105"]
P5 = [k for k, _ in PL.PUNTOS5]
ANC5 = ["herradura_a", "palmas", "trailer", "santarosa", "meta"]

_anc = None


def anc(nom, n):
    """Ancla proyectada (x, y) en el cuadro n, o None si queda detrás de la cámara."""
    global _anc
    if _anc is None:
        _anc = np.load(os.path.join(C3D, "anc.npy"), mmap_mode="r")
    a = _anc[min(max(n, 0), NF - 1), PL.ANC_N.index(nom)]
    return (float(a[0]), float(a[1])) if a[2] > 0.5 else None


# ------------------------------------------------------------------ utilería
def e_back(u):
    u = min(max(u, 0.0), 1.0)
    return 1 + 2.70158 * (u - 1) ** 3 + 1.70158 * (u - 1) ** 2


def ap(t, a, d=0.32):
    """Aparición con rebote: 0 antes de `a`, ~1 después."""
    return 0.0 if t <= a else e_back(pr(t, a, a + d))


def op(t, a, b=None, fi=0.18, fo=0.22):
    o = smooth(pr(t, a, a + fi))
    if b is not None:
        o *= 1 - smooth(pr(t, b - fo, b))
    return o


@lru_cache(maxsize=64)
def fuente(px, var="Bold Condensed"):
    f = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", px)
    try:
        f.set_variation_by_name(var)
    except Exception:
        pass
    return f


def _sombra(im, dy=6, blur=7, fuerza=0.55):
    a = im.split()[3].filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * fuerza))
    s = Image.new("RGBA", im.size, (0, 0, 0, 0)); s.putalpha(a)
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.alpha_composite(s, (0, dy)); out.alpha_composite(im)
    return out


@lru_cache(maxsize=700)
def s_txt(txt, px, col=BLANCO, borde=7, bcol=NEGRO):
    f = fuente(px); m = 14
    l, t, r, b = f.getbbox(txt, stroke_width=borde)
    im = Image.new("RGBA", (r - l + 2 * m, b - t + 2 * m), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((m - l, m - t), txt, font=f, fill=col, stroke_width=borde, stroke_fill=bcol)
    return _sombra(im)


@lru_cache(maxsize=700)
def s_chip(txt, px, fg=NEGRO, bg=AMA, inc=0.2, alpha=255, borde=5):
    """Etiqueta en paralelogramo (aire de carreras)."""
    f = fuente(px)
    l, t, r, b = f.getbbox(txt)
    tw, th = r - l, b - t
    px_, py_ = int(px * 0.42), int(px * 0.26)
    h = th + 2 * py_; k = int(h * inc); w = tw + 2 * px_ + k; m = 16
    im = Image.new("RGBA", (w + 2 * m, h + 2 * m), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pol = [(m + k, m), (m + w, m), (m + w - k, m + h), (m, m + h)]
    d.polygon(pol, fill=bg + (alpha,))
    if borde:
        d.line(pol + [pol[0]], fill=NEGRO + (255,), width=borde, joint="curve")
    d.text((m + k // 2 + px_ - l, m + py_ - t), txt, font=f, fill=fg)
    return _sombra(im)


@lru_cache(maxsize=64)
def s_badge(txt, r, bg=AMA, fg=NEGRO):
    S = 3; R = r * S; m = 10 * S
    im = Image.new("RGBA", (2 * R + 2 * m, 2 * R + 2 * m), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([m, m, m + 2 * R, m + 2 * R], fill=bg, outline=NEGRO, width=5 * S)
    d.ellipse([m + 9 * S, m + 9 * S, m + 2 * R - 9 * S, m + 2 * R - 9 * S], outline=BLANCO, width=3 * S)
    f = fuente(int(R * 1.25))
    l, t, rr, b = f.getbbox(txt)
    d.text((m + R - (l + rr) / 2, m + R - (t + b) / 2), txt, font=f, fill=fg)
    return _sombra(im.resize((im.width // S, im.height // S), Image.LANCZOS))


@lru_cache(maxsize=16)
def s_pin(txt, r=40, bg=AMA):
    """Alfiler de mapa con número; la punta queda abajo al centro."""
    S = 3; R = r * S; m = 8 * S; hh = int(R * 3.1)
    im = Image.new("RGBA", (2 * R + 2 * m, hh + 2 * m), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); cx, cy = m + R, m + R
    for col, e in ((NEGRO, 0), (bg, 5 * S)):
        d.polygon([(cx - R * 0.86 + e, cy + R * 0.5), (cx + R * 0.86 - e, cy + R * 0.5), (cx, m + hh - e * 1.6)], fill=col)
        d.ellipse([cx - R + e, cy - R + e, cx + R - e, cy + R - e], fill=col)
    f = fuente(int(R * 1.3))
    l, t, rr, b = f.getbbox(txt)
    d.text((cx - (l + rr) / 2, cy - (t + b) / 2), txt, font=f, fill=NEGRO)
    return _sombra(im.resize((im.width // S, im.height // S), Image.LANCZOS), dy=4, blur=5)


@lru_cache(maxsize=64)
def s_panel(w, h, radio=28, col=NEGRO, alpha=205, borde=None):
    m = 14
    im = Image.new("RGBA", (w + 2 * m, h + 2 * m), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([m, m, m + w, m + h], radio, fill=col + (alpha,), outline=borde, width=4 if borde else 0)
    return _sombra(im, dy=8, blur=10, fuerza=0.45)


def pega(base, sp, x, y, esc=1.0, o=1.0, rot=0.0, an="mm"):
    if o <= 0.004 or esc <= 0.01:
        return
    if abs(esc - 1.0) > 0.004:
        sp = sp.resize((max(1, int(sp.width * esc)), max(1, int(sp.height * esc))), Image.LANCZOS if esc < 1 else Image.BICUBIC)
    if abs(rot) > 0.05:
        sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    if o < 0.996:
        sp = sp.copy(); sp.putalpha(sp.split()[3].point(lambda v: int(v * o)))
    ax = {"l": 0, "m": sp.width / 2, "r": sp.width}[an[0]]
    ay = {"t": 0, "m": sp.height / 2, "b": sp.height}[an[1]]
    x0, y0 = int(round(x - ax)), int(round(y - ay))
    sx, sy = max(0, -x0), max(0, -y0)
    ex, ey = min(sp.width, W - x0), min(sp.height, H - y0)
    if ex > sx and ey > sy:
        base.alpha_composite(sp, (x0 + sx, y0 + sy), (sx, sy, ex, ey))


def chip(base, t, a, txt, x, y, px=56, fg=NEGRO, bg=AMA, b=None, an="mm", rot=0.0, **kw):
    """Etiqueta que entra con rebote en `a` y (si hay `b`) se va en `b`."""
    if t <= a or (b is not None and t >= b):
        return
    pega(base, s_chip(txt, px, fg, bg, **kw), x, y, esc=ap(t, a) * (1 if b is None else lerp(1, 0.8, pr(t, b - 0.2, b))),
         o=op(t, a, b, fi=0.12), rot=rot, an=an)


def texto(base, t, a, txt, x, y, px=90, col=BLANCO, b=None, an="mm", rot=0.0, borde=8):
    if t <= a or (b is not None and t >= b):
        return
    pega(base, s_txt(txt, px, col, borde), x, y, esc=ap(t, a), o=op(t, a, b, fi=0.12), rot=rot, an=an)


def linea(base, p, q, col=BLANCO, w=5, o=1.0, guion=None):
    if o <= 0.02:
        return
    d = ImageDraw.Draw(base)
    if guion:
        L = math.hypot(q[0] - p[0], q[1] - p[1]); n = max(1, int(L / guion))
        for i in range(0, n, 2):
            a = (lerp(p[0], q[0], i / n), lerp(p[1], q[1], i / n)); b = (lerp(p[0], q[0], min(1, (i + 1) / n)), lerp(p[1], q[1], min(1, (i + 1) / n)))
            d.line([a, b], fill=NEGRO, width=w + 6); d.line([a, b], fill=col, width=w)
    else:
        d.line([p, q], fill=NEGRO, width=w + 6); d.line([p, q], fill=col, width=w)


def punto(base, p, r=11, col=AMA):
    d = ImageDraw.Draw(base)
    d.ellipse([p[0] - r - 4, p[1] - r - 4, p[0] + r + 4, p[1] + r + 4], fill=NEGRO)
    d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col)


def rotulo(base, t, a, n, nom, txt, dx, dy, px=52, fg=NEGRO, bg=AMA, b=None, sub=None, ymax=1150):
    """Etiqueta unida por una línea a un ancla del 3D (sigue a la cámara)."""
    if t <= a or (b is not None and t >= b):
        return
    p = anc(nom, n)
    if p is None:
        return
    o = op(t, a, b, fi=0.15)
    q = (min(max(p[0] + dx, 170), W - 170), min(max(p[1] + dy, 300), ymax))
    u = smooth(pr(t, a, a + 0.25))
    linea(base, p, (lerp(p[0], q[0], u), lerp(p[1], q[1], u)), BLANCO, 4, o)
    punto(base, p, 10, bg)
    chip(base, t, a + 0.1, txt, q[0], q[1], px, fg, bg, b=b)
    if sub:
        chip(base, t, a + 0.22, sub, q[0], q[1] + px * 1.25, int(px * 0.62), BLANCO, GRIS, b=b)


# ------------------------------------------------------------------ 3D y clips
@lru_cache(maxsize=6)
def _c3d(n):
    im = cv2.imread(os.path.join(C3D, f"{n:05d}.jpg"))
    if im is None:
        return None
    return cv2.cvtColor(im, cv2.COLOR_BGR2RGB)


def fondo3d(t):
    n = min(NF - 1, int(round(t * FPS)))
    im = _c3d(n) if PL.visible(n / FPS) else None
    return Image.fromarray(im).convert("RGBA") if im is not None else Image.new("RGBA", (W, H), (0, 0, 0, 255))


@lru_cache(maxsize=8)
def _clip(k, i):
    d = os.path.join(AQUI, "previews", "clips", k)
    nf = int(round(CLP.CL[k][2] * 30))
    im = cv2.imread(os.path.join(d, f"{min(max(i, 0), nf - 1) + 1:04d}.jpg"))
    return cv2.cvtColor(im, cv2.COLOR_BGR2RGB)


@lru_cache(maxsize=8)
def _clip_fondo(k, i):
    """El mismo cuadro, desenfocado y oscuro, llenando la pantalla vertical."""
    f = _clip(k, i)
    ch = cv2.resize(f, (96, 54), interpolation=cv2.INTER_AREA)[:, 33:63]
    g = cv2.GaussianBlur(cv2.resize(ch, (W // 4, H // 4), interpolation=cv2.INTER_CUBIC), (0, 0), 9)
    g = cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) * 0.5
    return Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert("RGBA")


@lru_cache(maxsize=4)
def _tarjeta(k, i, crop=None):
    """Cuadro del clip con marco blanco (la «foto» que se clava en el 3D)."""
    f = Image.fromarray(_clip(k, i))
    if crop:
        f = f.crop(crop)
    b = 14
    im = Image.new("RGBA", (f.width + 2 * b, f.height + 2 * b), BLANCO + (255,))
    im.paste(f, (b, b))
    return im


DOCK = (806, 660, 440)                       # dónde queda clavada la tarjeta (centro x, y, ancho)
VENT_Y = 900                                 # centro de la ventana del clip a pantalla


def clip_punto(base, k, t, n):
    """Clip real del punto: se reproduce 3 s, se congela, y el cuadro vuela como tarjeta hasta clavarse en su curva."""
    ta, tf = PL.CLIPS[k]
    i = P5.index(k)
    t_fuera = TARJ_FUERA[k]
    if t < ta or t >= t_fuera + 0.4:
        return
    fr = int((t - ta) * 30)
    if t < tf + 0.75:                         # el fondo desenfocado se desvanece y deja ver el 3D
        o = 1 - smooth(pr(t, tf, tf + 0.7))
        pega(base, _clip_fondo(k, min(fr, 89)), 0, 0, o=o, an="lt")
    if t < tf:
        pega(base, Image.fromarray(_clip(k, fr)).convert("RGBA"), 0, VENT_Y - 304, an="lt")
        d = ImageDraw.Draw(base)
        for y in (VENT_Y - 304 - 8, VENT_Y + 304):
            d.rectangle([0, y, W, y + 8], fill=AMA)
        texto(base, t, ta + 0.3, CLP.CL[k][3], 30, VENT_Y + 304 + 46, 34, BLANCO, an="lm", borde=5)
        chip(base, t, ta + 0.5, "ASÍ SE VE DESDE LA MOTO" if k != "meta" else "LOS BURRITOS DESDE EL AIRE", 540, VENT_Y - 304 - 78, 50, BLANCO, GRIS)
        texto(base, t, ta + 0.8, KMS[i], 540, 1400, 210, AMA, borde=10)
        return
    u = smooth(pr(t, tf, tf + 1.05))
    p = anc(ANC5[i], n)
    cx, cy, w = lerp(540, DOCK[0], u), lerp(VENT_Y, DOCK[1], u), lerp(1080 + 28, DOCK[2], u)
    sal = smooth(pr(t, t_fuera, t_fuera + 0.4))
    if p is not None and u > 0.25:
        o = smooth(pr(u, 0.25, 0.9)) * (1 - sal)
        linea(base, p, (cx - w * 0.3, cy + w * 0.29), BLANCO, 5, o)
        punto(base, p, 13, AMA)
    car = _tarjeta(k, 89)
    pega(base, car, cx + sal * 500, cy, esc=w / car.width, rot=-3.0 * u, o=1 - sal)
    if u > 0.9:
        texto(base, t, tf + 1.0, CLP.CL[k][3], DOCK[0] + sal * 500, DOCK[1] + 152, 26, BLANCO, b=t_fuera + 0.3, borde=4)


def barrido(base, t, tc, dur=0.5):
    """Franja diagonal negra y amarilla que cruza la pantalla; el cambio de plano va justo debajo."""
    u = pr(t, tc - dur / 2, tc + dur / 2)
    if u <= 0 or u >= 1:
        return
    an = 2100; k = 420
    x = lerp(W + k + 60, -an - 60, smooth(u))
    d = ImageDraw.Draw(base)
    d.polygon([(x, 0), (x + an, 0), (x + an - k, H), (x - k, H)], fill=NEGRO + (255,))
    for dx in (0, an - 70):
        d.polygon([(x + dx, 0), (x + dx + 70, 0), (x + dx + 70 - k, H), (x + dx - k, H)], fill=AMA + (255,))
    for dx in (110, an - 150):
        d.polygon([(x + dx, 0), (x + dx + 26, 0), (x + dx + 26 - k, H), (x + dx - k, H)], fill=AMA + (255,))


BARRIDOS = [PL.CLIPS["gancho"][1]] + [T0(k) for k in P5] + [PL.T_REGLAS_CORTE]
TARJ_FUERA = {"herradura": T1("herradura") - 0.35, "palmas": T1("palmas") - 0.35, "trailer": ww("trailer", 2, "desde") - 0.3,
              "santarosa": ww("santarosa", 1, "aqui") - 0.2, "meta": ww("meta", 1, "es") - 0.2}

# ------------------------------------------------------------------ perfil de alturas (relieve SRTM del trazo)
_ps = np.linspace(0, PL.S_FIN, 260)
_ph = np.interp(_ps, PL.RS, np.array(PL.E["ruta"]["h"]))
H_MIN, H_MAX = 1080.0, 1680.0


def _pxy(s, h, x0, y0, an, al):
    return x0 + an * s / PL.S_FIN, y0 + al - (h - H_MIN) / (H_MAX - H_MIN) * al


@lru_cache(maxsize=4)
def s_perfil(al):
    an = 900; m = 50; cab = 56; pie = 54
    im = Image.new("RGBA", (an + 2 * m, al + cab + pie), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], 26, fill=NEGRO + (200,))
    pts = [_pxy(s, h, m, cab, an, al) for s, h in zip(_ps, _ph)]
    d.polygon(pts + [(m + an, cab + al), (m, cab + al)], fill=AMA + (70,))
    d.line(pts, fill=AMA + (255,), width=6, joint="curve")
    f = fuente(30)
    d.text((m, cab + al + 10), "CASETA · KM 78", font=f, fill=(200, 200, 200))
    tw = f.getlength("MOYAHUA · KM 105")
    d.text((m + an - tw, cab + al + 10), "MOYAHUA · KM 105", font=f, fill=(200, 200, 200))
    return im


def perfil(base, t, a, b, s_m, etiqueta, y=1335, al=130, extra=None, titulo=True):
    """Perfil de alturas con el marcador «aquí» en el km del punto."""
    if t <= a or t >= b:
        return
    o = op(t, a, b)
    sp = s_perfil(al)
    x0 = 540 - sp.width // 2
    pega(base, sp, x0, y + 40 * (1 - smooth(pr(t, a, a + 0.3))), o=o, an="lt")
    if o < 0.95:
        return
    hm = float(np.interp(s_m, _ps, _ph))
    px, py = _pxy(s_m, hm, x0 + 50, y + 56, 900, al)
    d = ImageDraw.Draw(base)
    d.line([(px, y + 50), (px, y + 56 + al)], fill=BLANCO, width=4)
    punto(base, (px, py), 12 + 3 * math.sin(t * 6), ROJO)
    pega(base, s_chip(etiqueta, 34, NEGRO, AMA, borde=3), min(max(px, x0 + 140), x0 + sp.width - 140), y + 30)
    if titulo:
        pega(base, s_txt("PERFIL DE ALTURAS", 30, BLANCO, 2), x0 + sp.width - 46 if px < 540 else x0 + 46, y + 30, an="rm" if px < 540 else "lm")
    if extra:
        extra(d, x0 + 50, y + 56, 900, al)


# ------------------------------------------------------------------ iconos por código
def _ss(w, h, fn, S=3):
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    fn(ImageDraw.Draw(im), S)
    return im.resize((w, h), Image.LANCZOS)


@lru_cache(maxsize=8)
def s_marca(ok, r=58):
    def f(d, S):
        R = r * S
        d.ellipse([4 * S, 4 * S, 2 * R - 4 * S, 2 * R - 4 * S], fill=VERDE if ok else ROJO, outline=NEGRO, width=5 * S)
        w = 13 * S
        if ok:
            d.line([(R * 0.52, R * 1.02), (R * 0.88, R * 1.36), (R * 1.5, R * 0.66)], fill=BLANCO, width=w, joint="curve")
        else:
            d.line([(R * 0.62, R * 0.62), (R * 1.38, R * 1.38)], fill=BLANCO, width=w)
            d.line([(R * 1.38, R * 0.62), (R * 0.62, R * 1.38)], fill=BLANCO, width=w)
    return _sombra(_ss(2 * r, 2 * r, f))


@lru_cache(maxsize=8)
def s_icono(q, L=250):
    def f(d, S):
        c = L * S / 2
        d.rounded_rectangle([6 * S, 6 * S, L * S - 6 * S, L * S - 6 * S], 40 * S, fill=GRIS + (235,), outline=AMA, width=6 * S)
        if q == "sombrilla":
            d.pieslice([c - 88 * S, c - 96 * S, c + 88 * S, c + 80 * S], 180, 360, fill=AMA)
            for i in range(4):
                x = c - 88 * S + i * 44 * S
                d.pieslice([x, c - 22 * S, x + 44 * S, c + 8 * S], 180, 360, fill=GRIS)
            d.line([(c, c - 100 * S), (c, c + 70 * S)], fill=BLANCO, width=8 * S)
            d.arc([c - 34 * S, c + 46 * S, c, c + 92 * S], 0, 180, fill=BLANCO, width=8 * S)
        elif q == "agua":
            d.rounded_rectangle([c - 40 * S, c - 50 * S, c + 40 * S, c + 92 * S], 16 * S, fill=(90, 190, 255))
            d.rectangle([c - 22 * S, c - 78 * S, c + 22 * S, c - 46 * S], fill=(90, 190, 255))
            d.rounded_rectangle([c - 28 * S, c - 98 * S, c + 28 * S, c - 74 * S], 6 * S, fill=BLANCO)
            d.rectangle([c - 40 * S, c - 6 * S, c + 40 * S, c + 34 * S], fill=BLANCO)
            d.line([(c - 22 * S, c + 14 * S), (c - 8 * S, c + 6 * S), (c + 8 * S, c + 20 * S), (c + 22 * S, c + 12 * S)], fill=(90, 190, 255), width=6 * S)
        else:                                  # taco
            d.pieslice([c - 96 * S, c - 70 * S, c + 96 * S, c + 122 * S], 180, 360, fill=(240, 190, 90), outline=NEGRO, width=4 * S)
            for i, col in enumerate([VERDE, ROJO, VERDE, (255, 235, 150), ROJO, VERDE]):
                x = c - 74 * S + i * 27 * S
                d.ellipse([x, c - 84 * S + (i % 2) * 8 * S - abs(i - 2.5) * -9 * S, x + 30 * S, c - 54 * S + (i % 2) * 8 * S - abs(i - 2.5) * -9 * S], fill=col)
            d.pieslice([c - 96 * S, c - 50 * S, c + 96 * S, c + 142 * S], 180, 360, fill=(250, 210, 120), outline=NEGRO, width=4 * S)
            d.rectangle([c - 100 * S, c + 46 * S, c + 100 * S, c + 110 * S], fill=GRIS + (235,))
    return _sombra(_ss(L, L, f))


@lru_cache(maxsize=2)
def s_bandera(L=150):
    def f(d, S):
        d.line([(10 * S, 6 * S), (10 * S, L * S - 4 * S)], fill=NEGRO, width=10 * S)
        d.line([(10 * S, 6 * S), (10 * S, L * S - 4 * S)], fill=BLANCO, width=5 * S)
        c = 22 * S
        for j in range(4):
            for i in range(5):
                d.rectangle([14 * S + i * c, 8 * S + j * c, 14 * S + (i + 1) * c, 8 * S + (j + 1) * c], fill=NEGRO if (i + j) % 2 else BLANCO)
        d.rectangle([14 * S, 8 * S, 14 * S + 5 * c, 8 * S + 4 * c], outline=NEGRO, width=3 * S)
    return _sombra(_ss(L, L, f))


def reloj(base, cx, cy, r, hora, o=1.0, col=AMA):
    """Reloj de manecillas (hora decimal)."""
    if o <= 0.02:
        return
    S = 2
    im = Image.new("RGBA", (2 * r * S + 40, 2 * r * S + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); c = r * S + 20
    d.ellipse([c - r * S, c - r * S, c + r * S, c + r * S], fill=BLANCO, outline=NEGRO, width=7 * S)
    for i in range(12):
        a = math.radians(i * 30)
        d.line([(c + math.sin(a) * r * S * 0.8, c - math.cos(a) * r * S * 0.8), (c + math.sin(a) * r * S * 0.92, c - math.cos(a) * r * S * 0.92)],
               fill=NEGRO, width=(5 if i % 3 == 0 else 3) * S)
    am, ah = math.radians((hora % 1) * 360), math.radians((hora % 12) * 30)
    d.line([(c, c), (c + math.sin(ah) * r * S * 0.5, c - math.cos(ah) * r * S * 0.5)], fill=NEGRO, width=8 * S)
    d.line([(c, c), (c + math.sin(am) * r * S * 0.74, c - math.cos(am) * r * S * 0.74)], fill=ROJO, width=5 * S)
    d.ellipse([c - 7 * S, c - 7 * S, c + 7 * S, c + 7 * S], fill=NEGRO)
    pega(base, _sombra(im.resize((im.width // S, im.height // S), Image.LANCZOS)), cx, cy, o=o)


@lru_cache(maxsize=8)
def s_fila(hora, col, l1, l2, fg=NEGRO):
    w, h = 980, 150
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 24, fill=NEGRO + (215,))
    d.polygon([(0, 0), (330, 0), (290, h), (0, h)], fill=col)
    d.rounded_rectangle([0, 0, 60, h - 1], 24, fill=col)
    f = fuente(112)
    l, t, r, b = f.getbbox(hora)
    d.text((150 - (l + r) / 2, h / 2 - (t + b) / 2), hora, font=f, fill=fg)
    d.text((350, 18 if l2 else 44), l1, font=fuente(60), fill=BLANCO)
    if l2:
        d.text((350, 90), l2, font=fuente(40, "SemiBold Condensed"), fill=(205, 205, 205))
    return _sombra(im, dy=8, blur=10, fuerza=0.45)


@lru_cache(maxsize=8)
def s_regla(num, ok, l1, l2):
    w, h = 1000, 190
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 28, fill=NEGRO + (222,), outline=VERDE if ok else ROJO, width=6)
    im.alpha_composite(s_marca(ok, 58), (26, 24))
    d.text((176, 26), l1, font=fuente(64), fill=BLANCO)
    d.text((176, 104), l2, font=fuente(64), fill=AMA)
    f = fuente(40)
    d.text((w - 30 - f.getlength(f"{num}/3"), 16), f"{num}/3", font=f, fill=(170, 170, 170))
    return _sombra(im, dy=8, blur=10, fuerza=0.45)


def pin(base, t, a, n, i, lado=1, nombre=True, b=None, px=44, b_nombre=None):
    p = anc(ANC5[i], n)
    if p is None or t <= a or (b is not None and t >= b):
        return
    u = ap(t, a, 0.38); o = op(t, a, b, fi=0.1)
    pega(base, s_pin(str(i + 1)), p[0], p[1] - 260 * (1 - smooth(pr(t, a, a + 0.3))), esc=max(u, 0.01), o=o, an="mb")
    if nombre:
        chip(base, t, a + 0.18, NOMBRES[i] if i < 4 else "META", p[0] + lado * 56, p[1] - 86, px, BLANCO, GRIS, b=b_nombre or b, an="lm" if lado > 0 else "rm")


def cabecera(base, t, i, a, b):
    """Número + nombre del punto arriba a la izquierda, y su kilómetro cuando la voz lo dice."""
    if t <= a or t >= b:
        return
    o = op(t, a, b)
    x = -500 * (1 - smooth(pr(t, a, a + 0.35)))
    pega(base, s_panel(1010, 150, 30, NEGRO, 190), 35 + x, 236, o=o, an="lt")
    pega(base, s_badge(str(i + 1), 62), 124 + x, 324, o=o)
    pega(base, s_txt(NOMBRES[i], 92 if len(NOMBRES[i]) < 16 else 76, BLANCO, 6), 208 + x, 324, o=o, an="lm")
    tk = ww(P5[i], 0, "kilometro") if i < 4 else ww("meta", 0, "moyahua")
    chip(base, t, tk, KMS[i] if i < 4 else "KM 105 · MOYAHUA", 60, 458, 66, NEGRO, AMA, b=b, an="lm")


# ------------------------------------------------------------------ secciones
def s_gancho(base, t, n):
    g = "gancho"
    tf = PL.CLIPS[g][1]
    if t < tf:
        fr = int(t * 30)
        pega(base, _clip_fondo(g, fr), 0, 0, an="lt")
        f = Image.fromarray(_clip(g, fr)).crop((160, 0, 920, 608)).resize((1080, 864), Image.BICUBIC).convert("RGBA")
        pega(base, f, 0, 520, an="lt")
        d = ImageDraw.Draw(base)
        for y in (512, 1384):
            d.rectangle([0, y, W, y + 8], fill=AMA)
        texto(base, t, 0.15, "MAÑANA DOMINGO", 540, 300, 150, BLANCO)
        chip(base, t, 0.45, "15 DE NOVIEMBRE", 540, 430, 70)
        chip(base, t, 0.8, "CARRERA DE MOTOS EN EL CAÑÓN", 540, 1470, 62, BLANCO, ROJO)
        texto(base, t, ww(g, 0, "cien"), "100 MOTOS", 540, 1200, 190, AMA, rot=-4, borde=10)
        texto(base, t, 0.4, CLP.CL[g][3], 30, 1560, 30, BLANCO, an="lm", borde=5)
        return
    tv = ww(g, 0, "toda")
    texto(base, t, tv, "A TODA VELOCIDAD", 540, 1380, 124, BLANCO, b=ww(g, 1, "y") - 0.05, rot=-3)
    tg = ww(g, 1, "gratis")
    if tg < t < ww(g, 1, "te") + 0.3:
        b = ww(g, 1, "te") + 0.3
        pega(base, s_txt("GRATIS", 330, AMA, 14), 540, 900, esc=lerp(2.2, 1.0, smooth(pr(t, tg, tg + 0.16))) * (1 + 0.03 * math.sin(t * 14)),
             o=op(t, tg, b, fi=0.08), rot=-8)
        chip(base, t, tg + 0.25, "VERLA NO CUESTA", 540, 1120, 64, BLANCO, ROJO, b=b)
    th, tc = ww(g, 1, "hora") - 0.4, ww(g, 1, "mejores")
    if t > th:
        chip(base, t, th, "¿A QUÉ HORA?", 250, 480, 72, b=T0("que") - 0.1)
        reloj(base, 250, 330, 78, 10 + (t - th) * 0.9, op(t, th, T0("que") - 0.1))
    chip(base, t, tc, "¿Y DESDE", 850, 960, 70, BLANCO, ROJO, b=T0("que") - 0.1)        # a la derecha: los pines van por el centro
    chip(base, t, tc + 0.12, "QUÉ CURVA?", 840, 1062, 70, BLANCO, ROJO, b=T0("que") - 0.1)
    for i in range(5):
        pin(base, t, tc + i * 0.16, n, i, nombre=False, b=T0("que") - 0.05)


def s_que(base, t, n):
    q = "que"
    ta, tb = CLP.T_QUE, CLP.T_QUE + CLP.CL["que"][2]
    if ta < t < tb + 0.3:                      # el reconocimiento oficial de la ruta, en una ventana sobre el cañón
        e = ap(t, ta, 0.35) * (1 - smooth(pr(t, tb, tb + 0.3)))
        car = _tarjeta("que", int((t - ta) * 30))
        pega(base, car, 540, 930, esc=max(0.01, e * 960 / car.width), rot=-2 * (1 - e))
        texto(base, t, ta + 0.4, CLP.CL["que"][3], 78, 1236, 30, BLANCO, b=tb, an="lm", borde=5)
    tn = ww(q, 0, "cain")
    texto(base, t, tn, "CAIN ROAD RACE", 540, 330, 150, AMA, b=ww(q, 1, "el") - 0.1, borde=9)
    chip(base, t, tn + 0.35, "MÉXICO 2026", 540, 470, 62, BLANCO, GRIS, b=ww(q, 1, "el") - 0.1)
    chip(base, t, ww(q, 0, "primera"), "1.ª VEZ EN ZACATECAS", 540, 1340, 82, BLANCO, ROJO, b=ww(q, 1, "el") - 0.1)
    # de la caseta (km 78) a Moyahua (km 105)
    tk = ww(q, 1, "hasta") - 0.35
    rotulo(base, t, ww(q, 1, "caseta"), n, "caseta", "CASETA DE JESÚS MARÍA", 0, -330, 60, BLANCO, GRIS, b=tk)
    chip(base, t, ww(q, 1, "kilometro"), "KM 78", 540, 1330, 150, b=tk)
    chip(base, t, ww(q, 1, "tramo"), "EL TRAMO", 540, 330, 90, BLANCO, ROJO, b=ww(q, 2, "son") - 0.1)
    tm = ww(q, 1, "moyahua")
    rotulo(base, t, tm, n, "meta", "MOYAHUA", 0, -330, 76, BLANCO, GRIS, b=ww(q, 2, "son") - 0.1)
    chip(base, t, ww(q, 1, "ciento"), "KM 105", 540, 1330, 150, b=ww(q, 2, "son") - 0.1)
    # 27.5 km y 97 curvas
    t1, t2, tb2 = ww(q, 2, "veintisiete"), ww(q, 2, "noventa"), ww(q, 3, "los") - 0.1
    if t1 < t < tb2:
        v = 27.5 * smooth(pr(t, t1, t1 + 0.9))
        texto(base, t, t1, f"{v:.1f}", 470, 400, 300, AMA, b=tb2, an="rm", borde=12)
        texto(base, t, t1 + 0.1, "KM", 500, 440, 150, BLANCO, b=tb2, an="lm")
    if t2 < t < tb2:
        v = int(round(97 * smooth(pr(t, t2, t2 + 0.8))))
        texto(base, t, t2, str(v), 420, 1330, 300, AMA, b=tb2, an="rm", borde=12)
        texto(base, t, t2 + 0.1, "CURVAS", 450, 1370, 150, BLANCO, b=tb2, an="lm")
    # salen de uno en uno, cada 30 s, contra el reloj
    ts = ww(q, 3, "salen") - 0.3
    fin = T0("horarios") - 0.1
    chip(base, t, ww(q, 3, "pilotos"), "SALEN DE UNO EN UNO", 540, 330, 84, b=fin)
    rotulo(base, t, ts, n, "km0", "SALIDA · CASETA", -180, -250, 50, BLANCO, GRIS, b=fin)
    tc = ww(q, 3, "cada")
    if tc < t < fin:
        o = op(t, tc, fin); cx, cy, r = 300, 1330, 118
        fase = ((t - ts) / 0.95) % 1.0                      # una vuelta del cronómetro = una moto que sale
        pega(base, s_panel(930, 290, 34, NEGRO, 205), 540, cy, o=o)
        if o > 0.9:
            d = ImageDraw.Draw(base)
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GRIS, outline=BLANCO, width=6)
            d.pieslice([cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12], -90, -90 + 360 * fase, fill=AMA)
            d.ellipse([cx - r + 44, cy - r + 44, cx + r - 44, cy + r - 44], fill=NEGRO)
            pega(base, s_txt(f"{int(30 - fase * 30) or 30:02d}", 96, BLANCO, 4), cx, cy)
            pega(base, s_txt("CADA 30 SEGUNDOS", 74, AMA, 5), 470, cy - 50, an="lm")
            if t > ww(q, 3, "contra"):
                pega(base, s_txt("CONTRA EL RELOJ", 74, BLANCO, 5), 470, cy + 50, an="lm", o=op(t, ww(q, 3, "contra")))


FILAS = [("10:00", ROJO, "CONTROL VEHICULAR", "empieza en la carretera", BLANCO), ("12:00", AMA, "ARRANCA LA CARRERA", "salidas cada 30 segundos", NEGRO),
         ("1:30", VERDE, "CIRCULACIÓN NORMAL", "a más tardar · 1:30 de la tarde", NEGRO)]


def s_horarios(base, t, n):
    h = "horarios"
    tt = [ww(h, 1, "diez") - 0.25, ww(h, 2, "doce") - 0.2, ww(h, 3, "una") - 0.25]
    t4, t5 = ww(h, 4, "asi"), ww(h, 5, "y") - 0.1
    texto(base, t, ww(h, 0, "apunta"), "HORARIOS", 540, 300, 170, AMA, b=t5, borde=10)
    chip(base, t, ww(h, 0, "horarios"), "DOMINGO 15 DE NOVIEMBRE", 540, 440, 60, BLANCO, GRIS, b=t5)
    ys = [1070, 1240, 1410]
    for i, (hora, col, l1, l2, fg) in enumerate(FILAS):
        if tt[i] < t < t5 + 0.3:
            x = 540 + 1100 * (1 - smooth(pr(t, tt[i], tt[i] + 0.3))) - 1300 * smooth(pr(t, t5 - 0.05 + i * 0.06, t5 + 0.3))
            luz = 1.0
            if t > t4:                                      # «tienes que estar antes de las diez»: se queda encendida la fila de las 10
                luz = 1.0 if i == 0 else lerp(1.0, 0.35, smooth(pr(t, t4, t4 + 0.4)))
            pega(base, s_fila(hora, col, l1, l2, fg), x, ys[i], o=luz, esc=1 + (0.04 * abs(math.sin((t - t4) * 5)) if (i == 0 and t > t4) else 0))
    # reloj que va marcando la hora
    if tt[0] - 0.3 < t < t5:
        hr = 9.0 + smooth(pr(t, tt[0] - 0.3, tt[0] + 0.3)) * 1.0 + smooth(pr(t, tt[1] - 0.2, tt[1] + 0.4)) * 2.0 + smooth(pr(t, tt[2] - 0.2, tt[2] + 0.5)) * 1.5
        reloj(base, 930, 620, 92, hr, op(t, tt[0] - 0.3, t5))
    ta = ww(h, 4, "antes")
    if t4 < t < t5:
        chip(base, t, ww(h, 4, "si"), "¿VAS A VERLA?", 540, 740, 76, BLANCO, GRIS, b=t5)
        chip(base, t, ta, "LLEGA ANTES DE LAS 10:00", 540, 862, 88, b=t5)
    # si vas para Guadalajara
    tg = ww(h, 5, "guadalajara")
    fin = T0("donde") + 0.2
    if t > tg - 0.3:
        p = anc("gdl", n)
        if p is not None:
            texto(base, t, tg - 0.2, "A GUADALAJARA", min(max(p[0], 330), 750), 430, 110, BLANCO, b=fin)
            if t > tg:
                d = ImageDraw.Draw(base); x = min(max(p[0], 330), 750); o = op(t, tg, fin)
                if o > 0.9:
                    y = 350 + 12 * math.sin(t * 6)
                    d.polygon([(x - 46, y), (x + 46, y), (x, y - 70)], fill=AMA, outline=NEGRO, width=5)
        chip(base, t, ww(h, 5, "pasa"), "PASA ANTES DE LAS 10:00", 540, 1250, 80, b=fin)
        chip(base, t, ww(h, 5, "esperate"), "O DESPUÉS DE LA 1:30", 540, 1390, 80, BLANCO, VERDE, b=fin)


def s_donde(base, t, n):
    d_ = "donde"
    fin = T0("herradura") - 0.05
    texto(base, t, ww(d_, 0, "donde"), "¿DÓNDE", 50, 300, 150, AMA, b=fin, an="lm", borde=10)      # a la izquierda: el pin 5 queda arriba al centro
    texto(base, t, ww(d_, 0, "ponerte"), "PONERTE?", 50, 440, 150, AMA, b=fin, an="lm", borde=10)
    tp = ww(d_, 0, "estas")
    chip(base, t, tp, "LAS 5 CURVAS BUENAS", 40, 580, 58, BLANCO, GRIS, b=fin, an="lm")
    for i in range(5):
        pin(base, t, tp + i * 0.42 + 0.1, n, i, lado=1 if i % 2 == 0 else -1, b=fin)
    chip(base, t, ww(d_, 0, "de"), "DE SUR A NORTE", 830, 1100, 60, b=fin)


def _ang(base, t, a, n, nom, txt, sub, dx, dy, b):
    rotulo(base, t, a, n, nom, txt, dx, dy, 84, NEGRO, AMA, b=b, sub=sub, ymax=1380)


def s_herradura(base, t, n):
    k = "herradura"; fin = T1(k) - 0.15
    perfil(base, t, ww(k, 0, "arriba") - 0.2, ww(k, 1, "una") - 0.25, PL.PS["herradura_a"], "KM 82 · LA MESA")
    chip(base, t, ww(k, 1, "dos"), "2 CURVAS DE CASI 150°", 40, 585, 58, BLANCO, ROJO, b=fin, an="lm")
    _ang(base, t, ww(k, 1, "una"), n, "herradura_a", "144°", "A LA DERECHA", -150, -220, fin)
    _ang(base, t, ww(k, 1, "otra"), n, "herradura_b", "140°", "A LA IZQUIERDA", 170, 200, fin)


def s_palmas(base, t, n):
    k = "palmas"; fin = T1(k) - 0.15
    tg = ww(k, 1, "ciento") - 0.5
    perfil(base, t, ww(k, 0, "kilometro"), tg - 0.1, PL.PS["palmas"], "KM 87")
    chip(base, t, ww(k, 1, "mas"), "LA QUE MÁS GIRA DEL TRAMO", 40, 585, 54, BLANCO, ROJO, b=fin, an="lm")
    if tg < t < fin:                           # medidor de giro: llega a 153 de 180
        o = op(t, tg, fin); u = smooth(pr(t, tg + 0.2, ww(k, 1, "grados")))
        cx, cy, r = 540, 1420, 200
        pega(base, s_panel(700, 330, 36, NEGRO, 205), cx, cy - 75, o=o)
        if o > 0.9:
            d = ImageDraw.Draw(base)
            d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(90, 92, 100), width=44)
            d.arc([cx - r, cy - r, cx + r, cy + r], 180, 180 + 153 * u, fill=AMA, width=44)
            a = math.radians(180 + 153 * u)
            punto(base, (cx + math.cos(a) * (r - 22), cy + math.sin(a) * (r - 22)), 20, ROJO)
            pega(base, s_txt(f"{int(round(153 * u))}°", 150, BLANCO, 6), cx, cy - 62)
            pega(base, s_txt("0°", 34, BLANCO, 3), cx - r - 6, cy + 30); pega(base, s_txt("180° = VUELTA EN U", 34, BLANCO, 3), cx + r - 70, cy + 30)
    chip(base, t, ww(k, 1, "casi"), "CASI UNA VUELTA EN U", 540, 1120, 76, b=fin)


def s_trailer(base, t, n):
    k = "trailer"; fin = T1(k) - 0.15
    td = ww(k, 2, "desde") - 0.25
    ts = ww(k, 1, "enseguida")
    perfil(base, t, ww(k, 0, "kilometro"), ts - 0.1, PL.S_TR, "KM 92 · PLENA BAJADA")
    th = ww(k, 1, "horquilla")
    chip(base, t, th, "HORQUILLA EN PLENA BAJADA", 40, 585, 54, BLANCO, ROJO, b=ts, an="lm")
    _ang(base, t, th + 0.3, n, "trailer", "142°", "A LA DERECHA", -210, 200, ts)
    te = ww(k, 1, "dos")
    chip(base, t, ts, "+ 2 CURVAS DE 120°", 40, 585, 58, b=td, an="lm")
    pc = anc("trailer_c", n)
    if pc is not None and te < t < td:
        punto(base, pc, 10, AMA)
    _ang(base, t, te, n, "trailer_b", "117° Y 121°", "LAS DOS QUE SIGUEN", -230, -250, td)
    tq = ww(k, 2, "queda")
    if t > td:
        rotulo(base, t, tq - 0.3, n, "trailer", "3 · TRÁILER QUEMADO", -200, 90, 46, BLANCO, GRIS, b=fin)
        rotulo(base, t, tq - 0.1, n, "meta", "MOYAHUA", 170, -80, 60, BLANCO, GRIS, b=fin)
        texto(base, t, ww(k, 2, "doce") - 0.15, "12 KM", 540, 1290, 260, AMA, b=fin, borde=12)
        chip(base, t, ww(k, 2, "doce") + 0.25, "DE MOYAHUA AL TRÁILER QUEMADO", 540, 1450, 58, BLANCO, ROJO, b=fin)


def s_santarosa(base, t, n):
    k = "santarosa"; fin = T1(k) - 0.15
    ta, tc, tp = ww(k, 1, "aqui"), ww(k, 1, "casi"), ww(k, 2, "y") - 0.15
    perfil(base, t, ww(k, 0, "kilometro"), ta - 0.1, PL.S_SR, "KM 94")
    chip(base, t, ta, "AQUÍ TERMINA LA BAJADA", 40, 585, 58, BLANCO, ROJO, b=tp, an="lm")

    def extra(d, x0, y0, an, al):
        u = smooth(pr(t, tc, tc + 0.9))
        xa, ya = _pxy(5878.6, 1630.0, x0, y0, an, al); xb, yb = _pxy(PL.PS["puente"], 1143.0, x0, y0, an, al)
        d.line([(xa, ya), (xb + 40, ya)], fill=BLANCO, width=3); d.line([(xb - 30, yb), (xb + 40, yb)], fill=BLANCO, width=3)
        ym = lerp(ya, yb, u)
        d.line([(xb + 22, ya), (xb + 22, ym)], fill=ROJO, width=9)
        d.polygon([(xb + 6, ym - 4), (xb + 38, ym - 4), (xb + 22, ym + 22)], fill=ROJO)
        pega(base, s_txt("1 630 m", 44, BLANCO, 4), xa + 20, ya - 34)
        if u > 0.6:
            pega(base, s_txt("1 143 m", 44, BLANCO, 4), xb + 120, yb + 6)
    perfil(base, t, ta + 0.2, tp, PL.S_SR, "SANTA ROSA", y=1170, al=220, extra=extra, titulo=False)
    texto(base, t, tc + 0.3, "CASI 500 m DE DESNIVEL", 540, 1090, 92, AMA, b=tp, borde=8)
    rotulo(base, t, tc + 0.5, n, "cima", "LA MESA", 200, -60, 54, BLANCO, GRIS, b=tp)
    rotulo(base, t, ww(k, 2, "puente") - 0.15, n, "puente", "EL PUENTE", 150, -220, 70, b=fin)
    chip(base, t, ww(k, 2, "empieza"), "EMPIEZA LA PARTE RÁPIDA", 540, 1380, 78, NEGRO, VERDE, b=fin)


def s_meta(base, t, n):
    k = "meta"; fin = PL.T_REGLAS_CORTE
    tfin = ww(k, 0, "final")
    p = anc("meta", n)
    tj = ww(k, 1, "es") - 0.1
    if p is not None and tfin < t < fin:
        pega(base, s_bandera(170), p[0] + 6, p[1] + 4, esc=max(0.01, ap(t, tfin, 0.4)), rot=6 * math.sin(t * 5), an="lb")
    chip(base, t, tfin + 0.25, "FINAL DEL TRAMO", 40, 585, 58, BLANCO, ROJO, b=tj, an="lm")
    perfil(base, t, ww(k, 0, "en") - 0.1, tj, PL.S_FIN, "KM 105")
    if t > tj:
        q = anc("juchipila", n)
        if q is not None:
            x = min(max(q[0], 300), 780)
            texto(base, t, ww(k, 1, "juchipila") - 0.5, "A JUCHIPILA", x, 690, 110, BLANCO, b=fin)
            if op(t, tj + 0.4, fin) > 0.9:
                y = 610 + 12 * math.sin(t * 6)
                ImageDraw.Draw(base).polygon([(x - 46, y), (x + 46, y), (x, y - 70)], fill=AMA, outline=NEGRO, width=5)
        chip(base, t, ww(k, 1, "cerca") - 0.1, "LO MÁS CERCA DESDE JUCHIPILA", 540, 1380, 66, b=fin)


def s_reglas(base, t, n):
    r = "reglas"; fin = T0("llevar") - 0.1
    texto(base, t, ww(r, 0, "tres"), "3 COSAS", 540, 300, 170, AMA, b=fin, borde=10)
    chip(base, t, ww(r, 0, "pide"), "QUE PIDE LA ORGANIZACIÓN", 540, 440, 62, BLANCO, GRIS, b=fin)
    t1, t2, t3 = ww(r, 1, "una"), ww(r, 2, "dos"), ww(r, 3, "y")
    reg = [(t1, t2 - 0.1, 1, False, "NO TE PARES EN LA", "SALIDA DE LAS CURVAS"), (t2, t3 - 0.1, 2, False, "NO CRUCES LA CARRETERA", "DURANTE LA CARRERA"),
           (t3, fin, 3, True, "UBÍCATE SOLO EN", "LAS ZONAS PERMITIDAS")]
    for a, b, num, ok, l1, l2 in reg:
        if a < t < b:
            pega(base, s_regla(num, ok, l1, l2), 540, 1400 + 300 * (1 - smooth(pr(t, a, a + 0.3))), o=op(t, a, b))
    # 1 · la salida de la curva: zona roja + la moto que se va recto
    tz = ww(r, 1, "salida")
    rotulo(base, t, tz, n, "zE", "ZONA DE RIESGO", 110, -230, 60, BLANCO, ROJO, b=t2 - 0.1)
    tm = ww(r, 1, "moto") + 0.75
    a, e = anc("zA", n), anc("zE", n)
    if a and e and tm - 0.05 < t < t2 - 0.1:
        u = smooth(pr(t, tm, tm + 0.5)); o = op(t, tm - 0.05, t2 - 0.1)
        q = (lerp(a[0], e[0], u), lerp(a[1], e[1], u))
        linea(base, a, q, AMA, 8, o, guion=22)
        punto(base, q, 16, BLANCO)
        if u >= 1:
            v = (e[0] - a[0], e[1] - a[1]); L = math.hypot(*v) or 1; ux, uy = v[0] / L, v[1] / L
            d = ImageDraw.Draw(base)
            d.polygon([(e[0] + ux * 46, e[1] + uy * 46), (e[0] - uy * 30, e[1] + ux * 30), (e[0] + uy * 30, e[1] - ux * 30)], fill=AMA, outline=NEGRO, width=5)
            chip(base, t, ww(r, 1, "para"), "SE VA PARA ALLÁ", min(max(e[0], 280), 800), e[1] + 110, 62, b=t2 - 0.1)
    # 2 · no cruzar
    x1, x2, xm = anc("x1", n), anc("x2", n), anc("xm", n)
    if x1 and x2 and xm and t2 + 0.3 < t < t3 - 0.1:
        o = op(t, t2 + 0.3, t3 - 0.1)
        linea(base, x1, x2, BLANCO, 8, o, guion=18)
        tx = ww(r, 2, "cruces")
        if t > tx:
            pega(base, s_marca(False, 74), xm[0], xm[1], esc=max(0.01, ap(t, tx)) * (1 + 0.06 * math.sin(t * 9)), o=o)
    # 3 · zonas permitidas y los marshals
    tv = ww(r, 3, "va")
    if t > tv:
        k = 0
        d = ImageDraw.Draw(base)
        for i in range(50):
            a_ = tv + 0.25 + i * 0.03
            p = anc(f"m{i:02d}", n)
            if p is not None and t > a_:
                rr = 12 * ap(t, a_, 0.25)
                d.ellipse([p[0] - rr - 3, p[1] - rr - 3, p[0] + rr + 3, p[1] + rr + 3], fill=NEGRO)
                d.ellipse([p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr], fill=NARANJA)
                k += 1
        tc = ww(r, 3, "cincuenta")
        texto(base, t, tc - 0.2, f"~{min(50, k)}", 330, 1010, 200, NARANJA, b=fin, an="rm", borde=10)
        texto(base, t, tc, "MARSHALS", 360, 1030, 120, BLANCO, b=fin, an="lm")
        chip(base, t, ww(r, 3, "hazles"), "HAZLES CASO", 540, 1170, 80, b=fin)


def s_llevar(base, t, n):
    L = "llevar"; fin = T0("cierre") - 0.1
    texto(base, t, ww(L, 0, "lleva"), "LLEVA", 540, 300, 190, AMA, b=fin, borde=10)
    cosas = [("sombrilla", "SOMBRILLA", ww(L, 0, "sombrilla")), ("agua", "AGUA", ww(L, 0, "agua")), ("taco", "ALGO DE COMER", ww(L, 0, "algo"))]
    for i, (q, nom, a) in enumerate(cosas):
        x = 200 + i * 340
        if a < t < fin:
            pega(base, s_icono(q), x, 640 + 10 * math.sin(t * 2.4 + i), esc=max(0.01, ap(t, a, 0.4)), o=op(t, a, fin), rot=4 * math.sin(t * 1.7 + i * 2))
            chip(base, t, a + 0.15, nom, x, 820, 50 if i < 2 else 44, BLANCO, GRIS, b=fin)
    # de antes de las 10 a la 1:30
    tb = ww(L, 1, "desde") - 0.2
    if tb < t < fin:
        o = op(t, tb, fin); y = 1180
        pega(base, s_panel(980, 250, 34, NEGRO, 210), 540, y, o=o)
        if o > 0.9:
            d = ImageDraw.Draw(base)
            u = smooth(pr(t, ww(L, 1, "diez") - 0.2, ww(L, 1, "media") + 0.2))
            d.rounded_rectangle([110, y + 20, 970, y + 64], 22, fill=(70, 72, 80))
            d.rounded_rectangle([110, y + 20, 110 + max(44, 860 * u), y + 64], 22, fill=AMA)
            pega(base, s_txt("ANTES DE LAS 10:00", 54, BLANCO, 4), 110, y - 46, an="lm")
            pega(base, s_txt("1:30", 54, BLANCO, 4), 970, y - 46, an="rm", o=op(t, ww(L, 1, "una")))
            pega(base, s_txt("MÁS DE 3 HORAS AHÍ", 50, AMA, 4), 540, y + 98, o=op(t, ww(L, 1, "media")))
    ts = ww(L, 1, "sol") - 0.3
    if ts < t < fin:                           # el sol pega fuerte
        o = op(t, ts, fin); cx, cy = 850, 1470; e = ap(t, ts, 0.4)
        d = ImageDraw.Draw(base)
        if o > 0.9:
            for i in range(12):
                a = t * 0.9 + i * math.pi / 6; r0, r1 = 74 * e, (104 + 12 * math.sin(t * 6 + i)) * e
                d.line([(cx + math.cos(a) * r0, cy + math.sin(a) * r0), (cx + math.cos(a) * r1, cy + math.sin(a) * r1)], fill=NEGRO, width=16)
                d.line([(cx + math.cos(a) * r0, cy + math.sin(a) * r0), (cx + math.cos(a) * r1, cy + math.sin(a) * r1)], fill=AMA, width=9)
            d.ellipse([cx - 62 * e, cy - 62 * e, cx + 62 * e, cy + 62 * e], fill=AMA, outline=NEGRO, width=6)
        chip(base, t, ww(L, 1, "pega"), "EL SOL PEGA FUERTE", 400, 1470, 70, BLANCO, ROJO, b=fin)


def s_cierre(base, t, n):
    c = "cierre"
    tq, tp = ww(c, 1, "dime") - 0.1, ww(c, 1, "y") - 0.2
    texto(base, t, ww(c, 0, "nos"), "NOS VEMOS MAÑANA", 540, 290, 124, BLANCO, b=tq)
    chip(base, t, ww(c, 0, "en"), "EN LA CARRETERA", 540, 410, 76, b=tq)
    for i in range(5):
        pin(base, t, T0(c) + 0.2 + i * 0.1, n, i, lado=1 if i % 2 == 0 else -1, px=40, b_nombre=tp)
    chip(base, t, ww(c, 1, "desde"), "¿DESDE QUÉ CURVA", 540, 290, 92, b=tp)
    chip(base, t, ww(c, 1, "curva"), "LA VAS A VER?", 540, 410, 92, b=tp)
    chip(base, t, ww(c, 1, "comentarios"), "COMENTA  1 · 2 · 3 · 4 · 5", 30, 530, 48, BLANCO, GRIS, b=tp, an="lm")
    if t > tp:                                 # ficha final: fecha y los tres horarios
        texto(base, t, tp + 0.1, "DOMINGO 15 NOV", 540, 290, 136, AMA, borde=9)
        chip(base, t, tp + 0.3, "CARRERA DE MOTOS EN EL CAÑÓN", 540, 410, 58, BLANCO, ROJO)
        for i, (hora, col, l1, l2, fg) in enumerate(FILAS):
            a = tp + 0.35 + i * 0.22
            if t > a:
                pega(base, s_fila(hora, col, l1, None, fg), 540 + 1100 * (1 - smooth(pr(t, a, a + 0.3))), 1060 + i * 165)
        ts = ww(c, 1, "pasale")
        if t > ts:
            pega(base, s_chip("COMPÁRTELO", 80), 540, 895, esc=ap(t, ts) * (1 + 0.04 * math.sin(t * 7)), o=op(t, ts))


SECC = [("gancho", s_gancho), ("que", s_que), ("horarios", s_horarios), ("donde", s_donde), ("herradura", s_herradura), ("palmas", s_palmas),
        ("trailer", s_trailer), ("santarosa", s_santarosa), ("meta", s_meta), ("reglas", s_reglas), ("llevar", s_llevar), ("cierre", s_cierre)]


def cuadro(t):
    n = min(NF - 1, int(round(t * FPS)))
    base = fondo3d(t)
    sec = max((i for i, (k, _) in enumerate(SECC) if t >= T0(k)), default=0)
    if SECC[sec][0] == "meta" and t >= PL.T_REGLAS_CORTE:
        sec += 1
    k = SECC[sec][0]
    if k in P5:
        clip_punto(base, k, t, n)
        i = P5.index(k)
        cabecera(base, t, i, T0(k) + 0.3, (T0(P5[i + 1]) if i < 4 else PL.T_REGLAS_CORTE) - 0.02)
    SECC[sec][1](base, t, n)
    if PL.visible(n / FPS) and t > PL.CLIPS["gancho"][1]:
        pega(base, s_txt(CRED_3D, 24, (235, 235, 235), 3), 24, 1556, an="lm", o=0.9)
    for tc in BARRIDOS:
        barrido(base, t, tc)
    img = np.asarray(base.convert("RGB"), dtype=np.float32) / 255.0
    img *= smooth(pr(t, 0.0, 0.35))
    img *= 1.0 - smooth(pr(t, TOTAL - 0.5, TOTAL - 0.03))
    return img


def eventos_sfx():
    v = [(tc - 0.2, "whoosh", 0.55, 0.0) for tc in BARRIDOS]
    g, q, h = "gancho", "que", "horarios"
    v += [(0.15, "impacto", 0.6, 0.0), (ww(g, 0, "cien"), "sello", 0.6, 0.0), (ww(g, 1, "gratis"), "sello", 0.8, 0.0),
          (ww(g, 1, "hora") - 0.4, "pop", 0.5, 0.2), (ww(g, 1, "mejores"), "pop", 0.5, -0.2)]
    v += [(ww(g, 1, "mejores") + i * 0.16, "pin", 0.4, -0.4 + i * 0.2) for i in range(5)]
    v += [(CLP.T_QUE, "whoosh", 0.4, 0.0), (ww(q, 0, "cain"), "impacto", 0.5, 0.0), (ww(q, 0, "primera"), "pop", 0.5, 0.0),
          (ww(q, 1, "tramo") - 0.6, "zoom_whoosh", 0.5, 0.0), (ww(q, 1, "kilometro"), "sello", 0.5, 0.0),
          (ww(q, 1, "hasta") - 0.5, "zoom_whoosh", 0.55, 0.0), (ww(q, 1, "ciento"), "sello", 0.5, 0.0),
          (ww(q, 2, "veintisiete"), "tick", 0.5, -0.2), (ww(q, 2, "veintisiete") + 0.9, "ding", 0.45, 0.0),
          (ww(q, 2, "noventa"), "tick", 0.5, 0.2), (ww(q, 2, "noventa") + 0.8, "ding", 0.45, 0.0),
          (ww(q, 3, "salen") - 0.9, "zoom_whoosh", 0.5, 0.0)]
    v += [(ww(q, 3, "salen") - 0.3 + i * 0.95, "tick", 0.45, 0.0) for i in range(5)]
    v += [(ww(h, 0, "apunta"), "impacto", 0.5, 0.0), (ww(h, 1, "diez") - 0.25, "sello", 0.6, -0.2), (ww(h, 2, "doce") - 0.2, "sello", 0.6, 0.0),
          (ww(h, 3, "una") - 0.25, "sello", 0.6, 0.2), (ww(h, 4, "antes"), "ding", 0.55, 0.0), (ww(h, 5, "y") - 0.2, "zoom_whoosh", 0.5, 0.0),
          (ww(h, 5, "pasa"), "pop", 0.5, -0.2), (ww(h, 5, "esperate"), "pop", 0.5, 0.2),
          (T0("donde") + 0.2, "zoom_whoosh", 0.5, 0.0), (ww("donde", 0, "donde"), "impacto", 0.5, 0.0)]
    v += [(ww("donde", 0, "estas") + i * 0.42 + 0.1, "pin", 0.5, -0.4 + i * 0.2) for i in range(5)]
    for k in P5:
        tf = PL.CLIPS[k][1]
        v += [(T0(k) + 0.3, "pop", 0.45, -0.3), (tf, "obturador", 0.6, 0.0), (tf + 0.15, "whoosh", 0.5, 0.3), (tf + 1.05, "pin", 0.6, 0.3)]
    v += [(ww("herradura", 1, "una"), "pop", 0.5, -0.3), (ww("herradura", 1, "otra"), "pop", 0.5, 0.3),
          (ww("palmas", 1, "ciento") - 0.3, "tick", 0.5, 0.0), (ww("palmas", 1, "grados"), "ding", 0.5, 0.0), (ww("palmas", 1, "casi"), "pop", 0.5, 0.0),
          (ww("trailer", 1, "horquilla"), "pop", 0.5, 0.0), (ww("trailer", 1, "dos"), "pop", 0.5, 0.3), (ww("trailer", 1, "dos") + 0.3, "pop", 0.5, -0.3),
          (ww("trailer", 2, "desde"), "zoom_whoosh", 0.5, 0.0), (ww("trailer", 2, "doce") - 0.15, "sello", 0.6, 0.0),
          (ww("santarosa", 1, "casi") - 0.2, "zoom_whoosh", 0.5, 0.0), (ww("santarosa", 1, "casi") + 0.3, "sello", 0.55, 0.0),
          (ww("santarosa", 2, "puente") - 0.4, "zoom_whoosh", 0.45, 0.0), (ww("santarosa", 2, "empieza"), "pop", 0.5, 0.0),
          (ww("meta", 0, "final"), "ding", 0.55, 0.0), (ww("meta", 1, "es") - 0.1, "zoom_whoosh", 0.45, 0.0)]
    r = "reglas"
    v += [(ww(r, 0, "tres"), "impacto", 0.55, 0.0), (ww(r, 1, "una"), "pop", 0.5, 0.0), (ww(r, 1, "salida"), "error", 0.4, 0.0),
          (ww(r, 1, "moto") + 0.75, "whoosh", 0.5, 0.3), (ww(r, 2, "dos"), "pop", 0.5, 0.0), (ww(r, 2, "cruces"), "error", 0.45, 0.0),
          (ww(r, 3, "y"), "pop", 0.5, 0.0), (ww(r, 3, "zonas") - 0.3, "zoom_whoosh", 0.45, 0.0), (ww(r, 3, "hazles"), "ding", 0.5, 0.0)]
    v += [(ww(r, 3, "va") + 0.25 + i * 0.15, "tick", 0.3, -0.5 + i * 0.1) for i in range(10)]
    L = "llevar"
    v += [(ww(L, 0, "lleva"), "impacto", 0.5, 0.0), (ww(L, 0, "sombrilla"), "pop", 0.5, -0.4), (ww(L, 0, "agua"), "pop", 0.5, 0.0),
          (ww(L, 0, "algo"), "pop", 0.5, 0.4), (ww(L, 1, "sol") - 0.3, "brillo", 0.45, 0.3)]
    c = "cierre"
    v += [(ww(c, 0, "nos"), "impacto", 0.45, 0.0), (ww(c, 1, "desde"), "pop", 0.5, 0.0), (ww(c, 1, "y") - 0.1, "whoosh", 0.5, 0.0),
          (ww(c, 1, "pasale"), "ding", 0.55, 0.0)]
    v += [(ww(c, 1, "y") + 0.15 + i * 0.22, "sello", 0.45, -0.2 + i * 0.2) for i in range(3)]
    return sorted(v)


try:
    from escena_base import Escena  # noqa: E402

    class Mundo(Escena):
        def preparar(self):
            for t, nom, vol, pan in eventos_sfx():
                if self.t0 <= t < self.t1 or (self.idx == 0 and t < self.t0):
                    self.ev(t, nom, vol, pan)

        def render(self, lz, t):
            return cuadro(t)

    CLASES = {e["id"]: Mundo for e in TL["escenas"]}
except Exception:                                    # fuera del motor (hojas de prueba)
    CLASES = {}
