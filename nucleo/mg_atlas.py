# -*- coding: utf-8 -*-
"""Capa 2D del kit ATLAS 3D (2-dic-2026): la interfaz que va ENCIMA de la maqueta 3D (nucleo/atlas3d).

Réplica del lenguaje de «Azeroth Mapped Out» (docs/estilo_atlas3d.md) para rediseñarlo después: rótulos café con borde oro
anclados a puntos del 3D (anclas.json del render), insignia de era arriba-izquierda, barra de capítulos con sellos de lacre
arriba-derecha, banner de capítulo abajo-izquierda, cuadro de diálogo/misión de pergamino con las fuentes del juego,
rastreador de misiones, ranura + tooltip de objeto, sello «NEGADA» que se estampa, etiqueta ESQUEMÁTICO, tablero de
sospechosos con sellos, conectores punteados con flecha, cita con mancha suave, y el acabado de cámara (tilt-shift,
viñeta, gradación cálida).

Cada pieza es una función f(img, t, ...) que dibuja sobre un PIL RGBA de 1920x1080 en el instante t (segundos desde que
la pieza entra); devuelve None. Fuera de su rango no dibuja nada. Fuentes: Cinzel (OFL, nucleo/datos/fuentes_atlas) para
rótulos; FRIZQT/MORPHEUS del cliente de WoW (exportadas con wow.export a E:/FabricaAnimaciones/wowexport/fonts, NO se
versionan) para la interfaz del juego.
"""
import math
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
F_CINZEL = os.path.join(AQUI, "datos", "fuentes_atlas", "Cinzel.ttf")
F_WOW = os.environ.get("FAB_FUENTES_WOW", r"E:\FabricaAnimaciones\wowexport\fonts")
W, H = 1920, 1080
ORO, ORO_C, CAFE, CAFE_O = (214, 172, 84), (246, 214, 140), (46, 31, 19), (28, 18, 11)
TINTA, LACRE, AMARILLO = (58, 36, 18), (150, 28, 22), (255, 209, 0)
_fc = {}


# ------------------------------------------------------------------ utilidades
# 13-dic-2026: Cinzel no trae «→» y salía un cuadro vacío en los datos de wow_16dic («100 % → 150 %»). Todo texto que se dibuje
# o se mida con una fuente sin ese glifo cambia el carácter por su suplente (» ›), en cualquier kit que use estas fuentes.
_SUPLENTES = {"\u2192": "\u00bb", "\u25b8": "\u203a"}
_cmaps = {}


def _suplir(f, s):
    if not isinstance(s, str) or not any(c in s for c in _SUPLENTES):
        return s
    ruta = getattr(f, "path", None)
    if not ruta:
        return s
    if ruta not in _cmaps:
        try:
            from fontTools.ttLib import TTFont
            _cmaps[ruta] = set(TTFont(ruta).getBestCmap())
        except Exception:
            _cmaps[ruta] = None
    cm = _cmaps[ruta]
    if cm is None:
        return s
    for c, r in _SUPLENTES.items():
        if ord(c) not in cm:
            s = s.replace(c, r)
    return s


if not getattr(ImageDraw.ImageDraw, "_suplentes", False):
    _txt0, _tbb0, _tl0 = ImageDraw.ImageDraw.text, ImageDraw.ImageDraw.textbbox, ImageDraw.ImageDraw.textlength
    _gbb0, _gl0 = ImageFont.FreeTypeFont.getbbox, ImageFont.FreeTypeFont.getlength
    ImageDraw.ImageDraw.text = lambda self, xy, text, fill=None, font=None, *a, **k: _txt0(self, xy, _suplir(font, text), fill, font, *a, **k)
    ImageDraw.ImageDraw.textbbox = lambda self, xy, text, font=None, *a, **k: _tbb0(self, xy, _suplir(font, text), font, *a, **k)
    ImageDraw.ImageDraw.textlength = lambda self, text, font=None, *a, **k: _tl0(self, _suplir(font, text), font, *a, **k)
    ImageFont.FreeTypeFont.getbbox = lambda self, text, *a, **k: _gbb0(self, _suplir(self, text), *a, **k)
    ImageFont.FreeTypeFont.getlength = lambda self, text, *a, **k: _gl0(self, _suplir(self, text), *a, **k)
    ImageDraw.ImageDraw._suplentes = True


def fuente(nombre, tam, peso="Bold"):
    k = (nombre, tam, peso)
    if k not in _fc:
        if nombre == "cinzel":
            f = ImageFont.truetype(F_CINZEL, tam)
            try:
                f.set_variation_by_name(peso)
            except Exception:
                pass
        else:
            ruta = os.path.join(F_WOW, {"friz": "frizqt__.ttf", "morpheus": "morpheus.ttf", "skurri": "skurri.ttf"}[nombre])
            f = ImageFont.truetype(ruta if os.path.exists(ruta) else "C:/Windows/Fonts/georgiab.ttf", tam)
        _fc[k] = f
    return _fc[k]


def clamp(x, a=0., b=1.):
    return max(a, min(b, x))


def suave(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def rebote(x):
    """0→1 con un pequeño sobrepaso (entrada «pop»)."""
    x = clamp(x)
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2 if x < 1 else 1.0


def env(t, dur, ent=.35, sal=.3):
    """opacidad de una pieza que vive de 0 a dur."""
    if t < 0 or t > dur:
        return 0.
    return suave(t / ent) * suave((dur - t) / sal)


def pegar(img, capa, x, y, alfa=1.0, escala=1.0, centro=False):
    if alfa <= 0.01:
        return
    if escala != 1.0:
        capa = capa.resize((max(1, int(capa.width * escala)), max(1, int(capa.height * escala))), Image.LANCZOS)
    if centro:
        x, y = x - capa.width // 2, y - capa.height // 2
    if alfa < 1:
        a = capa.getchannel("A").point(lambda v: int(v * alfa))
        capa = capa.copy(); capa.putalpha(a)
    x, y = int(x), int(y)
    if -x >= capa.width or -y >= capa.height:
        return
    if x < 0 or y < 0:                                   # se sale por arriba o la izquierda: recortar
        capa = capa.crop((max(0, -x), max(0, -y), capa.width, capa.height)); x, y = max(0, x), max(0, y)
    if capa.width < 1 or capa.height < 1 or x >= img.width or y >= img.height:
        return
    img.alpha_composite(capa, (x, y))


def sombra(capa, r=10, op=.55, dx=0, dy=6):
    """capa con su sombra suave debajo (lienzo más grande; devuelve (lienzo, desplazamiento))."""
    m = r * 3
    out = Image.new("RGBA", (capa.width + 2 * m, capa.height + 2 * m), (0, 0, 0, 0))
    a = capa.getchannel("A").point(lambda v: int(v * op))
    s = Image.new("RGBA", capa.size, (0, 0, 0, 255)); s.putalpha(a)
    out.alpha_composite(s, (m + dx, m + dy))
    out = out.filter(ImageFilter.GaussianBlur(r))
    out.alpha_composite(capa, (m, m))
    return out, m


def texto_ancho(f, s):
    b = f.getbbox(s)
    return b[2] - b[0]


def partir(f, s, ancho):
    out, linea = [], ""
    for p in s.split():
        prueba = (linea + " " + p).strip()
        if texto_ancho(f, prueba) <= ancho:
            linea = prueba
        else:
            out.append(linea); linea = p
    if linea:
        out.append(linea)
    return out


_perg = {}


def pergamino(w, h, semilla=1, oscuro=0.0):
    """textura de pergamino (crema con manchas y bordes tostados) w×h, RGBA con esquinas algo comidas."""
    k = (w, h, semilla, oscuro)
    if k in _perg:
        return _perg[k].copy()
    r = np.random.default_rng(semilla)
    base = np.zeros((h, w, 3), np.float32) + np.array([226, 205, 160], np.float32)
    ruido = cv2.GaussianBlur(r.normal(0, 1, (h // 4 + 1, w // 4 + 1)).astype(np.float32), (0, 0), 3)
    ruido = cv2.resize(ruido, (w, h)) * 14
    fino = cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), .8) * 5
    base += (ruido + fino)[..., None]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.minimum.reduce([xx, yy, w - 1 - xx, h - 1 - yy]) / max(8, min(w, h) * .18)
    tost = 1 - np.clip(d, 0, 1) ** .6
    base = base * (1 - tost[..., None] * .45) + np.array([120, 72, 30], np.float32) * tost[..., None] * .25
    base *= (1 - oscuro)
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    # borde irregular
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((2, 2, w - 3, h - 3), radius=6, fill=255)
    borde = r.normal(0, 1, (h, w)).astype(np.float32)
    borde = cv2.GaussianBlur(borde, (0, 0), 2)
    mm = np.asarray(m).astype(np.float32) / 255
    mm = cv2.GaussianBlur(mm, (0, 0), 2.2) + borde * .08
    im.putalpha(Image.fromarray((np.clip((mm - .45) * 6, 0, 1) * 255).astype(np.uint8)))
    _perg[k] = im
    return im.copy()


def placa(w, h, borde=ORO, fondo=CAFE, op=232, radio=6, grosor=2, adorno=False):
    """[Neon 21-dic-2026] Placa forjada AAA con degradado vertical obsidiana-bronce, bisel cálido superior y remaches opcionales."""
    w, h = max(12, int(w)), max(12, int(h))
    # Degradado vertical sutil (arriba algo más cálido, abajo más profundo)
    yy = np.linspace(0.0, 1.0, h, dtype=np.float32)[:, None]
    r0, g0, b0 = fondo[:3]
    top_c = np.array([min(255, r0 + 18), min(255, g0 + 14), min(255, b0 + 10)], dtype=np.float32)
    bot_c = np.array([max(0, r0 - 10), max(0, g0 - 8), max(0, b0 - 6)], dtype=np.float32)
    grad = top_c * (1.0 - yy) + bot_c * yy
    arr = np.empty((h, w, 4), dtype=np.uint8)
    arr[..., :3] = np.clip(grad, 0, 255).astype(np.uint8)[:, None, :]
    arr[..., 3] = op
    # Máscara redondeada
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=radio, fill=255)
    im = Image.fromarray(arr, "RGBA")
    im.putalpha(Image.fromarray((np.asarray(mask, dtype=np.float32) * (op / 255.0)).astype(np.uint8)))
    d = ImageDraw.Draw(im)
    # Filete exterior + bisel interior luminoso arriba + sombra abajo
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=radio, outline=borde + (255,), width=grosor)
    d.rounded_rectangle((3, 3, w - 4, h - 4), radius=max(2, radio - 2), outline=(borde[0] // 2, borde[1] // 2, borde[2] // 2, 185), width=1)
    d.line((radio + 2, 2, w - radio - 3, 2), fill=(min(255, borde[0] + 45), min(255, borde[1] + 45), min(255, borde[2] + 35), 205), width=1)
    d.line((radio + 2, h - 3, w - radio - 3, h - 3), fill=(0, 0, 0, 150), width=1)
    if adorno and w >= 48 and h >= 32:
        riv = (min(255, borde[0] + 35), min(255, borde[1] + 35), min(255, borde[2] + 25), 240)
        for rx, ry in ((7, 7), (w - 8, 7), (7, h - 8), (w - 8, h - 8)):
            d.ellipse((rx - 2, ry - 2, rx + 2, ry + 2), fill=riv, outline=(25, 16, 8, 220))
    return im


def resolver_colisiones(cajas, fijas=(), limites=(24, 24, W - 24, H - 24), pad=10, iters=18):
    """[Neon 21-dic-2026] Separa cajas 2D ancladas [cx, cy, w, h] entre sí y de cajas fijas (x0,y0,x1,y1) sin salir de cuadro."""
    pos = [[float(c[0]), float(c[1]), float(c[2]), float(c[3])] for c in cajas]
    lx0, ly0, lx1, ly1 = limites
    for _ in range(iters):
        movio = False
        # 1) Empujar fuera de zonas fijas (sellos/títulos)
        for p in pos:
            hw, hh = p[2] / 2 + pad, p[3] / 2 + pad
            for fx0, fy0, fx1, fy1 in fijas:
                ox = min(p[0] + hw, fx1) - max(p[0] - hw, fx0)
                oy = min(p[1] + hh, fy1) - max(p[1] - hh, fy0)
                if ox > 0 and oy > 0:
                    fcx, fcy = (fx0 + fx1) / 2, (fy0 + fy1) / 2
                    if oy <= ox:
                        p[1] += (oy + 2) if p[1] >= fcy else -(oy + 2)
                    else:
                        p[0] += (ox + 2) if p[0] >= fcx else -(ox + 2)
                    movio = True
        # 2) Separar pares de placas ancladas entre sí
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                a, b = pos[i], pos[j]
                dx, dy = b[0] - a[0], b[1] - a[1]
                ox = (a[2] + b[2]) / 2 + pad - abs(dx)
                oy = (a[3] + b[3]) / 2 + pad - abs(dy)
                if ox > 0 and oy > 0:
                    if oy <= ox * 1.15:
                        s = 1.0 if dy >= 0 else -1.0
                        a[1] -= s * (oy * .52 + 1)
                        b[1] += s * (oy * .52 + 1)
                    else:
                        s = 1.0 if dx >= 0 else -1.0
                        a[0] -= s * (ox * .52 + 1)
                        b[0] += s * (ox * .52 + 1)
                    movio = True
        # 3) Clamping limpio a márgenes de pantalla
        for p in pos:
            p[0] = clamp(p[0], lx0 + p[2] / 2, lx1 - p[2] / 2)
            p[1] = clamp(p[1], ly0 + p[3] / 2, ly1 - p[3] / 2)
        if not movio:
            break
    return [(p[0], p[1]) for p in pos]


def placa_dato(img, t, xy, icono, valor, dur=1e9, ancla_xy=None, destacar=False, proporcion=None, sub="", color_acento=None, solo=None):
    """[Neon 21-dic-2026] Placa cartográfica AAA anclada al 3D con línea guía, marco metálico, sombra real y barra de proporción.
    solo='linea' o solo='placa' permite dibujar primero todas las líneas y luego todas las placas (cero puntos tapando texto)."""
    k = suave(t / .30) if dur > 1e6 else env(t, dur, .28, .32)
    if k <= 0 or xy is None:
        return
    acento = color_acento or ((225, 62, 42) if destacar else ORO)
    borde = (242, 198, 92) if destacar else ORO
    fondo = (34, 15, 13) if destacar else (24, 19, 14)
    f = fuente("cinzel", 32 if destacar else 27, "Black")
    fs = fuente("friz", 17) if sub else None
    ico_tam = 40 if destacar else 34
    tw = texto_ancho(f, valor)
    sw = texto_ancho(fs, sub) if sub else 0
    w = int(max(tw, sw) + ico_tam + 34)
    h = (64 if sub else 56) if destacar else (58 if sub else 48)
    cx, cy = float(xy[0]), float(xy[1])
    # Línea guía fina con halo oscuro y punto brillante en el ancla 3D real
    if ancla_xy is not None and solo != "placa":
        ax, ay = float(ancla_xy[0]), float(ancla_xy[1])
        dist = math.hypot(cx - ax, cy - ay)
        if dist > 18:
            ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
            do = ImageDraw.Draw(ov)
            ey = cy + h / 2 - 2 if ay > cy else cy - h / 2 + 2
            do.line((ax, ay, cx, ey), fill=(0, 0, 0, int(190 * k)), width=5)
            do.line((ax, ay, cx, ey), fill=acento + (int(235 * k),), width=2)
            # [Neon 21-dic-2026] Ronda 2: pin de anclaje con arandela metálica de latón y micro-sombra
            r_dot = 7 if destacar else 6
            do.ellipse((ax - r_dot - 3, ay - r_dot - 1, ax + r_dot + 3, ay + r_dot + 5), fill=(0, 0, 0, int(155 * k)))
            do.ellipse((ax - r_dot - 2, ay - r_dot - 2, ax + r_dot + 2, ay + r_dot + 2), fill=(68, 52, 26, int(240 * k)),
                       outline=(226, 188, 106, int(245 * k)), width=2)
            do.ellipse((ax - r_dot + 2, ay - r_dot + 2, ax + r_dot - 2, ay + r_dot - 2), fill=acento + (int(255 * k),))
            img.alpha_composite(ov)
    if solo == "linea":
        return
    pl = placa(w, h, borde=borde, fondo=fondo, op=238, radio=7, grosor=2, adorno=True)
    d = ImageDraw.Draw(pl)
    if destacar:
        d.rectangle((2, 4, 6, h - 5), fill=acento + (255,))
    # Caja de ícono enmarcada
    ix, iy = 10, (h - ico_tam) // 2 - (2 if proporcion is not None else 0)
    if icono is not None:
        ic = _abrir(icono).resize((ico_tam, ico_tam), Image.LANCZOS)
        d.rounded_rectangle((ix - 2, iy - 2, ix + ico_tam + 1, iy + ico_tam + 1), radius=4,
                            fill=(12, 9, 7, 255), outline=borde + (220,), width=1)
        pl.alpha_composite(ic, (ix, iy))
    tx = ix + ico_tam + 12
    ty = (7 if sub else (h - (36 if destacar else 31)) // 2 - 2)
    col_txt = (255, 238, 182, 255) if destacar else (246, 224, 168, 255)
    d.text((tx, ty), valor, font=f, fill=col_txt, stroke_width=2, stroke_fill=(0, 0, 0, 255))
    if sub:
        d.text((tx, ty + (32 if destacar else 27)), sub, font=fs, fill=(215, 198, 168, 245), stroke_width=1, stroke_fill=(0, 0, 0, 230))
    if proporcion is not None:
        bw = w - 16
        bf = max(4, int(bw * clamp(proporcion)))
        by = h - 7
        d.rectangle((8, by, 8 + bw, by + 3), fill=(0, 0, 0, 175))
        d.rectangle((8, by, 8 + bf, by + 3), fill=acento + (245,))
    sh, mg = sombra(pl, r=10, op=.68, dx=0, dy=6)
    esc = .84 + .16 * rebote(min(1.0, t / .32)) if t < .5 else 1.0
    pegar(img, sh, cx, cy, k, esc, centro=True)


def titulo_epico(img, t, titulo, sub="", dur=4.5, pos="arriba"):
    """[Neon 21-dic-2026] Ronda 3: Cartela heráldica forjada con barrido metálico dorado (apertura o cierre de escena)."""
    a = env(t, dur, .45, .55)
    if a <= 0:
        return
    f1 = fuente("cinzel", 34, "Black")
    f2 = fuente("friz", 18) if sub else None
    w = int(max(texto_ancho(f1, titulo), texto_ancho(f2, sub) if sub else 0) + 116)
    h = 92 if sub else 66
    p = placa(w, h, borde=(226, 186, 102), fondo=(20, 16, 13), op=236, radio=8, grosor=2, adorno=True)
    d = ImageDraw.Draw(p)
    # Barrido metálico (sheen) discreto sobre la placa forjada
    sh_p = (t % 3.6) / 1.3
    if 0.0 < sh_p < 1.0:
        sx = int(-40 + sh_p * (w + 80))
        ov_s = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ds = ImageDraw.Draw(ov_s)
        ds.polygon([(sx - 22, 2), (sx + 10, 2), (sx - 18, h - 2), (sx - 50, h - 2)], fill=(255, 240, 195, 26))
        p.alpha_composite(ov_s)
        d = ImageDraw.Draw(p)
    # Filete horizontal dorado con rombo central
    tw1 = texto_ancho(f1, titulo)
    d.text(((w - tw1) / 2, 11 if sub else 15), titulo, font=f1, fill=(250, 232, 186, 255), stroke_width=2, stroke_fill=(0, 0, 0, 245))
    if sub:
        ly = 53
        d.line((36, ly, w // 2 - 12, ly), fill=(196, 158, 86, 185), width=1)
        d.line((w // 2 + 12, ly, w - 36, ly), fill=(196, 158, 86, 185), width=1)
        d.polygon([(w // 2, ly - 5), (w // 2 + 6, ly), (w // 2, ly + 5), (w // 2 - 6, ly)], fill=(230, 190, 108, 240))
        tw2 = texto_ancho(f2, sub)
        d.text(((w - tw2) / 2, 62), sub, font=f2, fill=(214, 198, 166, 240), stroke_width=1, stroke_fill=(0, 0, 0, 220))
    sh, mg = sombra(p, r=14, op=.72, dx=0, dy=8)
    dy_ent = (1 - suave(t / .45)) * (-22 if pos == "arriba" else 22)
    cy = (78 if pos == "arriba" else H - 84) + dy_ent
    pegar(img, sh, W // 2, cy, a, 1.0, centro=True)


def marcador_tactico(img, t, xy, titulo, sub="", faccion="alianza", ancla_xy=None, dur=1e9, solo=None):
    """[Neon 21-dic-2026] Ronda 3: Marcador táctico heráldico anclado al 3D con franja de facción (Alianza/Horda/Arcano/Neutral)."""
    k = suave(t / .30) if dur > 1e6 else env(t, dur, .28, .35)
    if k <= 0 or xy is None:
        return
    pal = {
        "alianza": ((48, 118, 212), (222, 184, 96), (17, 23, 34)),
        "horda":   ((196, 52, 40),  (212, 158, 88), (30, 15, 13)),
        "arcano":  ((156, 98, 228), (198, 176, 232), (22, 16, 34)),
        "neutral": ((208, 168, 86), (218, 182, 106), (24, 19, 14)),
    }
    acento, borde, fondo = pal.get(faccion, pal["neutral"])
    f1 = fuente("cinzel", 22, "Black")
    f2 = fuente("friz", 15) if sub else None
    w = int(max(texto_ancho(f1, titulo), texto_ancho(f2, sub) if sub else 0) + 46)
    h = 56 if sub else 42
    cx, cy = float(xy[0]), float(xy[1])
    if ancla_xy is not None and solo != "placa":
        ax, ay = float(ancla_xy[0]), float(ancla_xy[1])
        if math.hypot(cx - ax, cy - ay) > 16:
            ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
            do = ImageDraw.Draw(ov)
            ey = cy + h / 2 - 2 if ay > cy else cy - h / 2 + 2
            do.line((ax, ay, cx, ey), fill=(0, 0, 0, int(185 * k)), width=5)
            do.line((ax, ay, cx, ey), fill=acento + (int(235 * k),), width=2)
            r_dot = 6
            do.ellipse((ax - r_dot - 3, ay - r_dot - 1, ax + r_dot + 3, ay + r_dot + 5), fill=(0, 0, 0, int(150 * k)))
            do.ellipse((ax - r_dot - 2, ay - r_dot - 2, ax + r_dot + 2, ay + r_dot + 2), fill=(58, 46, 26, int(240 * k)),
                       outline=borde + (int(245 * k),), width=2)
            do.ellipse((ax - r_dot + 2, ay - r_dot + 2, ax + r_dot - 2, ay + r_dot - 2), fill=acento + (int(255 * k),))
            img.alpha_composite(ov)
    if solo == "linea":
        return
    pl = placa(w, h, borde=borde, fondo=fondo, op=236, radio=6, grosor=2, adorno=True)
    d = ImageDraw.Draw(pl)
    d.rectangle((2, 4, 8, h - 5), fill=acento + (255,))
    # Pequeño rombo heráldico a la izquierda
    d.polygon([(19, h // 2 - 5), (24, h // 2), (19, h // 2 + 5), (14, h // 2)], fill=acento + (255,), outline=borde + (240,))
    d.text((32, 7 if sub else 9), titulo, font=f1, fill=(248, 234, 198, 255), stroke_width=2, stroke_fill=(0, 0, 0, 240))
    if sub:
        d.text((32, 32), sub, font=f2, fill=(210, 196, 172, 240), stroke_width=1, stroke_fill=(0, 0, 0, 220))
    sh, mg = sombra(pl, r=10, op=.66, dx=0, dy=6)
    esc = .86 + .14 * rebote(min(1.0, t / .30)) if t < .45 else 1.0
    pegar(img, sh, cx, cy, k, esc, centro=True)


# ------------------------------------------------------------------ piezas fijas de la pantalla
def insignia(img, t, texto="HOY · WOW: FOREVER", dur=1e9):
    """arriba-izquierda: «• HOY WOW: FOREVER» → píldora café con punto rojo que late."""
    a = env(t, dur, .5, .4)
    if a <= 0:
        return
    f = fuente("cinzel", 19, "Bold")
    w = texto_ancho(f, texto) + 58
    p = placa(w, 38, radio=19, op=215)
    d = ImageDraw.Draw(p)
    lat = .75 + .25 * math.sin(t * 4)
    d.ellipse((14, 13, 26, 25), fill=(int(220 * lat), 40, 30, 255))
    d.text((36, 8), texto, font=f, fill=ORO_C + (255,))
    x = 34 - (1 - suave(t / .5)) * 60
    pegar(img, p, x, 30, a)


def capitulos(img, t, n, activo, t_cambio=None, dur=1e9, nombres=None):
    """arriba-derecha: tira de pergamino con n sellos de lacre (I, II, III…); el activo brilla; al cambiar se estampa."""
    a = env(t, dur, .5, .4)
    if a <= 0:
        return
    w, h = 64 * n + 50, 58
    p = pergamino(w, h, 7)
    d = ImageDraw.Draw(p)
    romanos = ["I", "II", "III", "IV", "V", "VI", "VII"]
    for i in range(n):
        cx, cy = 34 + i * 64, h // 2
        on = i + 1 <= activo
        es = 1.0
        if t_cambio is not None and i + 1 == activo:
            k = clamp((t - t_cambio) / .35)
            es = 1.55 - .55 * suave(k) if t >= t_cambio else 1.0
            on = t >= t_cambio or i + 1 < activo
        r = 19 * es
        col = LACRE if on else (120, 96, 80)
        d.ellipse((cx - r - 2, cy - r + 1, cx + r + 2, cy + r + 3), fill=(40, 10, 8, 120))
        for k in range(10):                                    # borde de lacre ondulado
            ang = k / 10 * 6.283
            d.ellipse((cx + math.cos(ang) * r * .82 - r * .3, cy + math.sin(ang) * r * .82 - r * .3,
                       cx + math.cos(ang) * r * .82 + r * .3, cy + math.sin(ang) * r * .82 + r * .3), fill=col + (255,))
        d.ellipse((cx - r * .85, cy - r * .85, cx + r * .85, cy + r * .85), fill=col + (255,))
        d.ellipse((cx - r * .62, cy - r * .62, cx + r * .62, cy + r * .62), outline=(min(255, col[0] + 50), col[1] + 20, col[2] + 15, 255), width=2)
        f = fuente("cinzel", int(15 * es), "Black")
        s = romanos[i]
        d.text((cx - texto_ancho(f, s) / 2, cy - 11 * es), s, font=f, fill=(255, 225, 200, 255) if on else (200, 180, 160, 255))
        if i + 1 == activo and on:
            d.line((cx - 16, h - 6, cx + 16, h - 6), fill=ORO + (255,), width=3)
    x = W - w - 34 + (1 - suave(t / .5)) * 80
    pegar(img, p, x, 22, a)


def banner(img, t, numero, titulo, sub="", dur=4.0):
    """abajo-izquierda: «CAPÍTULO II» + título grande; entra barriendo desde la izquierda."""
    a = env(t, dur, .45, .5)
    if a <= 0:
        return
    f1, f2, f3 = fuente("cinzel", 20, "Bold"), fuente("cinzel", 46, "Black"), fuente("friz", 22)
    w = max(texto_ancho(f2, titulo), texto_ancho(f3, sub)) + 90
    h = 132 if sub else 104
    p = placa(w, h, op=225)
    d = ImageDraw.Draw(p)
    d.text((44, 14), f"CAPÍTULO {numero}", font=f1, fill=ORO + (255,))
    d.line((44, 44, 44 + texto_ancho(f1, f"CAPÍTULO {numero}"), 44), fill=ORO + (180,), width=1)
    d.text((42, 48), titulo, font=f2, fill=(250, 236, 205, 255))
    if sub:
        d.text((46, 100), sub, font=f3, fill=(214, 196, 160, 255))
    # sello de lacre a la izquierda
    d.ellipse((10, h // 2 - 14, 34, h // 2 + 10), fill=LACRE + (255,))
    k = suave(t / .45)
    corte = int(w * k)
    p = p.crop((0, 0, max(1, corte), h))
    s, m = sombra(p, 8, .5)
    pegar(img, s, 40 - m, H - h - 60 - m, a)


def rotulo(img, t, xy, titulo, sub="", dur=4.0, lado="arriba", color=ORO, visible=True, linea=70):
    """rótulo anclado a un punto del 3D: placa café con filo dorado, MAYÚSCULAS + subtítulo, línea guía y punto."""
    a = env(t, dur, .3, .3) * (1 if visible else 0)
    if a <= 0 or xy is None:
        return
    f1, f2 = fuente("cinzel", 27, "Black"), fuente("friz", 19)
    tw = max(texto_ancho(f1, titulo), texto_ancho(f2, sub) if sub else 0) + 40
    th = 70 if sub else 46
    p = placa(tw, th, borde=color, op=228)
    d = ImageDraw.Draw(p)
    d.text(((tw - texto_ancho(f1, titulo)) / 2, 7), titulo, font=f1, fill=(252, 240, 214, 255))
    if sub:
        d.text(((tw - texto_ancho(f2, sub)) / 2, 41), sub, font=f2, fill=(222, 204, 170, 255))
    x, y = xy
    k = rebote(t / .35)
    largo = linea * suave(t / .3)
    dl = ImageDraw.Draw(img)
    if lado == "arriba":
        x0, y0 = x, y - largo
        bx, by = x - tw / 2, y0 - th
    elif lado == "abajo":
        x0, y0 = x, y + largo
        bx, by = x - tw / 2, y0
    elif lado == "der":
        x0, y0 = x + largo, y
        bx, by = x0, y - th / 2
    else:
        x0, y0 = x - largo, y
        bx, by = x0 - tw, y - th / 2
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dc = ImageDraw.Draw(capa)
    dc.line((x, y, x0, y0), fill=color + (int(230 * a),), width=2)
    dc.ellipse((x - 6, y - 6, x + 6, y + 6), fill=color + (int(255 * a),), outline=CAFE_O + (int(255 * a),), width=2)
    img.alpha_composite(capa)
    s, m = sombra(p, 7, .55)
    sc = .6 + .4 * k
    cx, cy = bx + tw / 2, by + th / 2
    pegar(img, s, cx - (s.width * sc) / 2, cy - (s.height * sc) / 2, a, sc)
    del dl


def dialogo(img, t, nombre, texto, dur=8.0, x=1180, y=190, ancho=600, titulo_izq="", icono=None):
    """cuadro de diálogo/misión del juego: pergamino, nombre en MORPHEUS, texto FRIZ que se escribe solo, botones."""
    a = env(t, dur, .35, .35)
    if a <= 0:
        return
    fN, fT, fB = fuente("morpheus", 40), fuente("friz", 25), fuente("friz", 19)
    lineas = partir(fT, texto, ancho - 80)
    h = 150 + len(lineas) * 36 + 70
    p = pergamino(ancho, h, 3)
    d = ImageDraw.Draw(p)
    d.text((40, 30), nombre, font=fN, fill=TINTA + (255,))
    d.line((40, 82, ancho - 40, 82), fill=(120, 80, 40, 200), width=2)
    if titulo_izq:
        d.text((40, 90), titulo_izq, font=fB, fill=(110, 70, 30, 255))
    total = sum(len(l) for l in lineas)
    vis = int(total * clamp((t - .4) / max(.8, len(texto) * .028)))
    yy = 118
    for l in lineas:
        n = clamp(vis, 0, len(l))
        d.text((40, yy), l[:int(n)], font=fT, fill=(24, 14, 6, 255))
        vis -= len(l)
        yy += 36
    # botones
    for i, b in enumerate(["Aceptar", "Rechazar"]):
        bx = 40 if i == 0 else ancho - 40 - 150
        by = h - 58
        d.rounded_rectangle((bx, by, bx + 150, by + 38), radius=6, fill=(120, 18, 14, 255), outline=(230, 180, 70, 255), width=2)
        d.text((bx + (150 - texto_ancho(fB, b)) / 2, by + 8), b, font=fB, fill=(255, 214, 90, 255))
    marco = Image.new("RGBA", (ancho + 16, h + 16), (0, 0, 0, 0))
    ImageDraw.Draw(marco).rounded_rectangle((0, 0, ancho + 15, h + 15), radius=10, fill=(52, 34, 18, 255), outline=ORO + (255,), width=3)
    marco.alpha_composite(p, (8, 8))
    s, m = sombra(marco, 12, .6)
    k = rebote(t / .4)
    pegar(img, s, x - m + (1 - k) * 0, y - m + (1 - k) * 40, a)


def rastreador(img, t, titulo, objetivos, dur=1e9, x=1450, y=300):
    """rastreador de misiones del juego (derecha): título amarillo y objetivos blancos; cada objetivo (texto, t_entra,
    t_hecho) aparece en su momento y al cumplirse se vuelve gris con palomita."""
    a = env(t, dur, .4, .4)
    if a <= 0:
        return
    fT, fO = fuente("friz", 26), fuente("friz", 22)
    capa = Image.new("RGBA", (440, 60 + 40 * len(objetivos)), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    # fondo apenas oscuro, como el del juego
    fondo = Image.new("RGBA", capa.size, (0, 0, 0, 0))
    ImageDraw.Draw(fondo).rounded_rectangle((0, 0, capa.width - 1, capa.height - 1), radius=8, fill=(0, 0, 0, 110))
    capa.alpha_composite(fondo.filter(ImageFilter.GaussianBlur(4)))
    for dx, dy in ((2, 2),):
        d.text((14 + dx, 10 + dy), titulo, font=fT, fill=(0, 0, 0, 220))
    d.text((14, 10), titulo, font=fT, fill=AMARILLO + (255,))
    yy = 52
    for txt, te, th in objetivos:
        k = suave((t - te) / .35)
        if k <= 0:
            continue
        hecho = th is not None and t >= th
        col = (150, 150, 150) if hecho else (255, 255, 255)
        s = "   " + txt if hecho else "- " + txt
        d.text((22 + 2, yy + 2), s, font=fO, fill=(0, 0, 0, int(200 * k)))
        d.text((22 + (1 - k) * 30, yy), s, font=fO, fill=col + (int(255 * k),))
        if hecho:                                           # palomita dibujada (FRIZ no trae el glifo)
            d.line((22, yy + 13, 28, yy + 20, 38, yy + 5), fill=(60, 220, 60, 255), width=3)
        if hecho:
            kk = suave((t - th) / .3)
            x0 = 22 + texto_ancho(fO, "   ")
            d.line((x0, yy + 14, x0 + (texto_ancho(fO, txt) + 6) * kk, yy + 14), fill=(200, 60, 50, 230), width=2)
        yy += 40
    pegar(img, capa, x + (1 - suave(t / .4)) * 120, y, a)


def tooltip(img, t, x, y, icono_img, nombre, lineas, dur=5.0, calidad=(255, 255, 255)):
    """ranura de mochila con el ícono + tooltip del juego (fondo azul noche, filo plateado). lineas = [(texto, color)]."""
    a = env(t, dur, .3, .3)
    if a <= 0:
        return
    fN, fL = fuente("friz", 26), fuente("friz", 21)
    ancho = max([texto_ancho(fN, nombre)] + [texto_ancho(fL, s) for s, _ in lineas]) + 40
    alto = 54 + 32 * len(lineas)
    tip = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    d = ImageDraw.Draw(tip)
    d.rounded_rectangle((0, 0, ancho - 1, alto - 1), radius=7, fill=(8, 10, 28, 238), outline=(170, 170, 180, 255), width=2)
    d.text((18, 12), nombre, font=fN, fill=calidad + (255,))
    yy = 50
    for s, c in lineas:
        d.text((18, yy), s, font=fL, fill=c + (255,))
        yy += 32
    ranura = Image.new("RGBA", (92, 92), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ranura)
    dr.rounded_rectangle((0, 0, 91, 91), radius=8, fill=(20, 16, 12, 255), outline=(120, 110, 90, 255), width=3)
    if icono_img is not None:
        ranura.alpha_composite(icono_img.resize((78, 78), Image.LANCZOS).convert("RGBA"), (7, 7))
    k = rebote(t / .35)
    s, m = sombra(ranura, 6, .6)
    pegar(img, s, x - m, y - m, a, .7 + .3 * k)
    kk = suave((t - .25) / .3)
    if kk > 0:
        s2, m2 = sombra(tip, 8, .6)
        pegar(img, s2, x + 108 - m2, y - 10 - m2 + (1 - kk) * 14, a * kk)


def _legible(color, lum_min=.62):
    """aclara un color hasta que se lea sobre placa oscura (luminancia relativa ≥ lum_min); gris/rojo/verde oscuros se perdían."""
    c = np.array(color[:3], dtype=np.float32)
    for _ in range(12):
        if (.2126 * c[0] + .7152 * c[1] + .0722 * c[2]) / 255 >= lum_min:
            break
        c = c + (255 - c) * .18
    return tuple(int(v) for v in c)


def sello(img, t, xy, texto="NEGADA", dur=4.0, color=(178, 30, 24), giro=-12, tam=1.0):
    """[Neon 21-dic-2026] Blasón/sello forjado AAA (adiós rosa pastel): placa oscura teñida del color del sello con degradado radial,
    marco doble saturado + filete dorado, remaches, texto marfil/oro de máximo contraste (§R72) y sombra proyectada."""
    a = env(t, dur, .08, .4)
    if a <= 0 or xy is None:
        return
    f = fuente("cinzel", int(52 * tam), "Black")
    tw = int(texto_ancho(f, texto) + 84 * tam)
    th = int(96 * tam)
    r0, g0, b0 = color[:3]
    # Borde saturado (nunca blanqueado a rosa chicle) + fondo obsidiana teñido con el color heráldico
    borde_vivo = (min(255, int(r0 * 1.18 + 18)), min(255, int(g0 * 1.12 + 10)), min(255, int(b0 * 1.10 + 10)))
    fondo_c = (max(14, int(r0 * .18)), max(10, int(g0 * .15)), max(10, int(b0 * .14)))
    # Fondo con degradado radial sutil para volumen físico
    yy, xx = np.mgrid[0:th, 0:tw].astype(np.float32)
    dist = np.hypot((xx - tw / 2) / max(tw * .55, 1), (yy - th / 2) / max(th * .65, 1))
    fall = np.clip(1.0 - dist * .75, 0.25, 1.0)[..., None]
    arr = np.empty((th, tw, 4), dtype=np.uint8)
    base_rgb = np.array([fondo_c[0] + r0 * .14, fondo_c[1] + g0 * .10, fondo_c[2] + b0 * .10], dtype=np.float32)
    arr[..., :3] = np.clip(base_rgb * fall, 8, 255).astype(np.uint8)
    arr[..., 3] = 242
    mask = Image.new("L", (tw, th), 0)
    ImageDraw.Draw(mask).rounded_rectangle((2, 2, tw - 3, th - 3), radius=10, fill=255)
    s = Image.fromarray(arr, "RGBA")
    s.putalpha(Image.fromarray((np.asarray(mask, dtype=np.float32) * (242.0 / 255.0)).astype(np.uint8)))
    d = ImageDraw.Draw(s)
    d.rounded_rectangle((2, 2, tw - 3, th - 3), radius=10, outline=borde_vivo + (255,), width=max(3, int(5 * tam)))
    d.rounded_rectangle((10, 10, tw - 11, th - 11), radius=6, outline=(228, 190, 104, 215), width=2)
    d.line((18, 4, tw - 19, 4), fill=(255, 224, 150, 170), width=1)
    # Remaches romboidales a izquierda y derecha
    rm = max(4, int(5 * tam))
    for rx in (int(22 * tam), tw - int(22 * tam)):
        cy = th // 2
        d.polygon([(rx, cy - rm), (rx + rm, cy), (rx, cy + rm), (rx - rm, cy)], fill=(238, 198, 108, 245), outline=(30, 18, 8, 230))
    # Texto marfil-oro cálido de altísimo contraste sobre fondo oscuro (nunca rosa pastel)
    txt_col = (255, 242, 212, 255) if (r0 > 130 and g0 < 90) else (255, 232, 164, 255)
    d.text(((tw - texto_ancho(f, texto)) / 2, th / 2 - 36 * tam), texto, font=f, fill=txt_col,
           stroke_width=max(2, int(3 * tam)), stroke_fill=(8, 5, 4, 255))
    # [Neon 21-dic-2026] Ronda 2: barrido de brillo metálico (sheen) que cruza una sola vez tras estampar
    if 0.22 <= t <= 0.88:
        sp = (t - 0.22) / 0.66
        sx = int(-tw * 0.25 + sp * tw * 1.5)
        bw = max(24, int(tw * 0.14))
        gl = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        gd = ImageDraw.Draw(gl)
        sh_a = int(78 * math.sin(sp * math.pi))
        gd.polygon([(sx - bw, 0), (sx, 0), (sx - int(th * .45), th), (sx - bw - int(th * .45), th)],
                   fill=(255, 238, 195, sh_a))
        gl_a = np.minimum(np.asarray(gl)[..., 3], np.asarray(s)[..., 3])
        gl.putalpha(Image.fromarray(gl_a))
        s = Image.alpha_composite(s, gl)
    s = s.rotate(giro, resample=Image.BICUBIC, expand=True)
    s, _ = sombra(s, r=12, op=.72, dx=0, dy=8)
    k = clamp(t / .18)
    esc = 2.2 - 1.2 * k ** 2
    x, y = xy
    if 0.18 <= t < .4:
        x += math.sin(t * 90) * 4 * (1 - (t - .18) / .22)
    pegar(img, s, x, y, a * (.55 + .45 * k), esc, centro=True)


def esquematico(img, t, titulo, sub, dur=1e9):
    """etiqueta de corte esquemático: título + subtítulo arriba-izquierda y píldora «ESQUEMÁTICO» arriba-derecha."""
    a = env(t, dur, .4, .4)
    if a <= 0:
        return
    f1, f2 = fuente("cinzel", 30, "Black"), fuente("friz", 20)
    tw = max(texto_ancho(f1, titulo), texto_ancho(f2, sub)) + 40
    p = placa(tw, 76, op=220)
    d = ImageDraw.Draw(p)
    d.text((20, 8), titulo, font=f1, fill=(250, 236, 205, 255))
    d.text((22, 46), sub, font=f2, fill=(214, 196, 160, 255))
    pegar(img, p, 34, 30, a)
    f3 = fuente("cinzel", 24, "Black")
    s = "ESQUEMÁTICO"
    q = pergamino(texto_ancho(f3, s) + 70, 50, 11)
    dq = ImageDraw.Draw(q)
    dq.ellipse((18, 18, 32, 32), fill=(140, 90, 200, 255))
    dq.text((44, 10), s, font=f3, fill=TINTA + (255,))
    pegar(img, q, W - q.width - 34, 34, a)


def conector(img, t, a_xy, b_xy, texto="", dur=4.0, color=(190, 150, 255), curva=.25):
    """línea punteada curva con flecha que se dibuja de A a B y un letrero en medio (los «conectores» de la referencia)."""
    al = env(t, dur, .2, .35)
    if al <= 0 or a_xy is None or b_xy is None:
        return
    (x0, y0), (x1, y1) = a_xy, b_xy
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    nx, ny = -(y1 - y0), (x1 - x0)
    cx, cy = mx + nx * curva, my + ny * curva
    k = suave(t / .8)
    pts = []
    for i in range(61):
        u = i / 60 * k
        pts.append(((1 - u) ** 2 * x0 + 2 * (1 - u) * u * cx + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * cy + u * u * y1))
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    for i in range(0, len(pts) - 1, 2):
        d.line((pts[i], pts[i + 1]), fill=(20, 8, 30, int(200 * al)), width=7)
        d.line((pts[i], pts[i + 1]), fill=color + (int(255 * al),), width=4)
    if k > .95:
        (xa, ya), (xb, yb) = pts[-4], pts[-1]
        ang = math.atan2(yb - ya, xb - xa)
        pa = [(xb + math.cos(ang) * 6, yb + math.sin(ang) * 6),
              (xb + math.cos(ang + 2.5) * 22, yb + math.sin(ang + 2.5) * 22),
              (xb + math.cos(ang - 2.5) * 22, yb + math.sin(ang - 2.5) * 22)]
        d.polygon(pa, fill=color + (int(255 * al),), outline=(20, 8, 30, int(255 * al)))
    img.alpha_composite(capa)
    if texto and k > .5:
        f = fuente("cinzel", 22, "Black")
        p = placa(texto_ancho(f, texto) + 30, 40, borde=color, op=230)
        ImageDraw.Draw(p).text((15, 6), texto, font=f, fill=(245, 235, 255, 255))
        px, py = pts[30] if len(pts) > 30 else pts[-1]
        pegar(img, p, px, py, al * suave((t - .4) / .3), centro=True)


def cita(img, t, texto, autor, dur=5.0):
    """cita centrada sobre mancha oscura suave (cortinilla de la referencia)."""
    a = env(t, dur, .4, .4)
    if a <= 0:
        return
    f1, f2 = fuente("morpheus", 64), fuente("cinzel", 26, "Bold")
    lineas = partir(f1, texto, 1200)
    mancha = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(mancha).ellipse((W / 2 - 760, H / 2 - 260, W / 2 + 760, H / 2 + 260), fill=(10, 6, 4, 200))
    mancha = mancha.filter(ImageFilter.GaussianBlur(70))
    pegar(img, mancha, 0, 0, a)
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    yy = H / 2 - len(lineas) * 40 - 20
    for l in lineas:
        d.text(((W - texto_ancho(f1, l)) / 2 + 3, yy + 3), l, font=f1, fill=(0, 0, 0, 200))
        d.text(((W - texto_ancho(f1, l)) / 2, yy), l, font=f1, fill=(250, 232, 190, 255))
        yy += 80
    s = "— " + autor
    d.text(((W - texto_ancho(f2, s)) / 2, yy + 14), s, font=f2, fill=ORO + (255,))
    pegar(img, capa, 0, (1 - suave(t / .5)) * 16, a)


def tablero(img, t, titulo, cartas, dur=6.0):
    """tablero de sospechosos: marco de madera, placa con el título y cartas de pergamino con retrato que entran una a una;
    cartas = [(retrato PIL o None, nombre, sub, t_entra, sello_texto o None, t_sello)]."""
    a = env(t, dur, .4, .4)
    if a <= 0:
        return
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    d.rectangle((0, 0, W, H), fill=(12, 14, 24, 215))
    x0, y0, x1, y1 = 260, 150, W - 260, H - 130
    d.rounded_rectangle((x0, y0, x1, y1), radius=8, fill=(58, 38, 22, 255), outline=(30, 18, 10, 255), width=8)
    d.rounded_rectangle((x0 + 18, y0 + 18, x1 - 18, y1 - 18), radius=4, fill=(44, 28, 16, 255), outline=(90, 62, 36, 255), width=2)
    for cx, cy in ((x0 + 14, y0 + 14), (x1 - 14, y0 + 14), (x0 + 14, y1 - 14), (x1 - 14, y1 - 14)):
        d.rectangle((cx - 10, cy - 10, cx + 10, cy + 10), fill=(200, 160, 70, 255))
    f = fuente("cinzel", 30, "Black")
    pw = texto_ancho(f, titulo) + 70
    d.rounded_rectangle((W / 2 - pw / 2, y0 - 24, W / 2 + pw / 2, y0 + 30), radius=6, fill=(210, 168, 80, 255), outline=(90, 60, 20, 255), width=3)
    d.text((W / 2 - texto_ancho(f, titulo) / 2, y0 - 18), titulo, font=f, fill=(48, 28, 10, 255))
    pegar(img, capa, 0, 0, a)
    n = len(cartas)
    cw, ch = 250, 390
    gap = (x1 - x0 - 80 - n * cw) / max(1, n - 1)
    fN, fS, fQ = fuente("cinzel", 25, "Black"), fuente("friz", 17), fuente("cinzel", 17, "Bold")
    for i, (ret, nombre, sub, te, sel, ts) in enumerate(cartas):
        k = rebote((t - te) / .4)
        if t < te:
            continue
        c = pergamino(cw, ch, 20 + i)
        dc = ImageDraw.Draw(c)
        lab = f"AMENAZA {['I', 'II', 'III', 'IV', 'V'][i]}"
        dc.text(((cw - texto_ancho(fQ, lab)) / 2, 14), lab, font=fQ, fill=(110, 30, 20, 255))
        dc.rectangle((22, 44, cw - 22, 250), fill=(30, 26, 30, 255), outline=(90, 60, 30, 255), width=3)
        if ret is not None:
            r = ret.copy(); r.thumbnail((cw - 50, 200), Image.LANCZOS)
            c.alpha_composite(r, ((cw - r.width) // 2, 48 + (200 - r.height) // 2))
        else:
            fq = fuente("cinzel", 110, "Black")
            dc.text(((cw - texto_ancho(fq, "?")) / 2, 70), "?", font=fq, fill=(160, 40, 30, 255))
        for j, l in enumerate(partir(fN, nombre, cw - 30)):
            dc.text(((cw - texto_ancho(fN, l)) / 2, 262 + j * 30), l, font=fN, fill=(40, 22, 8, 255))
        dc.text(((cw - texto_ancho(fS, sub)) / 2, ch - 40), sub, font=fS, fill=(90, 60, 30, 255))
        s, m = sombra(c.rotate([-2, 1.5, -1, 2.5][i % 4], expand=True, resample=Image.BICUBIC), 8, .6)
        cx = x0 + 40 + i * (cw + gap) + cw / 2
        cy = (y0 + y1) / 2 + 10
        pegar(img, s, cx, cy + (1 - k) * 60, a * clamp((t - te) / .2), .85 + .15 * k, centro=True)
        if sel and t >= ts:
            sello(img, t - ts, (cx, cy - 40), sel, dur=99, tam=.72, giro=-16)


# ------------------------------------------------------------------ interfaz del juego, segunda tanda (2-dic-2026, v2 de la prueba)
def _palabras(f, texto, ancho):
    """reparte el texto en renglones: [(palabra, x, renglón)], para escribir y resaltar palabra por palabra."""
    out, x, r, esp = [], 0, 0, texto_ancho(f, "a a") - texto_ancho(f, "aa")
    for p in texto.split():
        w = texto_ancho(f, p)
        if x and x + w > ancho:
            x, r = 0, r + 1
        out.append((p, x, r)); x += w + esp
    return out, r + 1


def _resaltados(pals, frases):
    """[(índices de palabras, t0)] de cada frase a resaltar (comparación sin signos ni mayúsculas)."""
    import re
    lim = lambda s: re.sub(r"[^\wáéíóúñü]", "", s.lower())
    seq = [lim(p) for p, _, _ in pals]
    res = []
    for fr, t0 in frases:
        obj = [lim(x) for x in fr.split() if lim(x)]
        for i in range(len(seq) - len(obj) + 1):
            if seq[i:i + len(obj)] == obj:
                res.append((list(range(i, i + len(obj))), t0)); break
    return res


def _retrato_circulo(ret, d, anillo=ORO, fondo=(30, 22, 16)):
    """retrato recortado en círculo con doble anillo dorado y remaches (medallón del PNJ); recorte desde ARRIBA (§R44)."""
    m = 10
    out = Image.new("RGBA", (d + 2 * m, d + 2 * m), (0, 0, 0, 0))
    dr = ImageDraw.Draw(out)
    dr.ellipse((m - 7, m - 7, m + d + 7, m + d + 7), fill=(24, 14, 8, 255))
    cara = Image.new("RGBA", (d, d), fondo + (255,))
    if ret is not None:
        r = ret.convert("RGBA")
        esc = d / min(r.width, r.height)
        r = r.resize((max(1, int(r.width * esc)), max(1, int(r.height * esc))), Image.LANCZOS)
        cara.alpha_composite(r, ((d - r.width) // 2, 0))
    mk = Image.new("L", (d, d), 0); ImageDraw.Draw(mk).ellipse((0, 0, d - 1, d - 1), fill=255)
    out.paste(cara, (m, m), mk)
    dr.ellipse((m - 4, m - 4, m + d + 4, m + d + 4), outline=anillo + (255,), width=5)
    dr.ellipse((m + 3, m + 3, m + d - 3, m + d - 3), outline=(anillo[0] // 2, anillo[1] // 2, anillo[2] // 3, 220), width=2)
    for ang in (45, 135, 225, 315):
        cx = m + d / 2 + math.cos(math.radians(ang)) * (d / 2 + 1); cy = m + d / 2 + math.sin(math.radians(ang)) * (d / 2 + 1)
        dr.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=ORO_C + (255,), outline=CAFE_O + (255,))
    return out


def _boton(ancho, texto, pulsado=0.0, color=(128, 20, 14)):
    """botón rojo del juego (Aceptar / Rechazar); pulsado 0..1 lo hunde y lo enciende."""
    f = fuente("friz", 20)
    b = Image.new("RGBA", (ancho, 46), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    h = int(3 * pulsado)
    col = tuple(int(c + (min(255, c * 1.5) - c) * pulsado) for c in color)
    d.rounded_rectangle((0, h, ancho - 1, 42 + h), radius=6, fill=col + (255,), outline=(240, 196, 80, 255), width=2)
    d.rectangle((6, 4 + h, ancho - 7, 14 + h), fill=(255, 255, 255, int(30 + 60 * pulsado)))
    d.text(((ancho - texto_ancho(f, texto)) / 2, 9 + h), texto, font=f, fill=(255, 214, 90, 255))
    return b


def mision(img, t, titulo, texto, retrato=None, dur=8.0, x=1180, y=140, ancho=620, sub="", resaltar=(), boton=None,
           objetivo=""):
    """MARCO DE MISIÓN del juego: medallón del PNJ en la esquina, título MORPHEUS, texto FRIZ que se escribe palabra por
    palabra, marcador amarillo que barre las frases clave en su momento (resaltar=[(frase, t)]), «Objetivos» y botones
    Aceptar / Rechazar; boton=("Aceptar"|"Rechazar", t) lo pulsa."""
    a = env(t, dur, .35, .35)
    if a <= 0:
        return
    fN, fT, fS = fuente("morpheus", 42), fuente("friz", 24), fuente("friz", 19)
    pals, nren = _palabras(fT, texto, ancho - 84)
    alto_obj = 84 if objetivo else 0
    h = 140 + nren * 34 + alto_obj + 20
    p = pergamino(ancho, h, 5)
    d = ImageDraw.Draw(p)
    d.text((150, 30), titulo, font=fN, fill=TINTA + (255,))
    if sub:
        d.text((152, 80), sub, font=fS, fill=(118, 74, 34, 255))
    d.line((40, 116, ancho - 40, 116), fill=(120, 80, 40, 190), width=2)
    vis = len(pals) * clamp((t - .35) / max(.8, len(pals) * .06))
    marc = Image.new("RGBA", p.size, (0, 0, 0, 0)); dm = ImageDraw.Draw(marc)
    for idx, t0 in _resaltados(pals, resaltar):
        hasta = clamp((t - t0) / (.1 * len(idx) + .2)) * len(idx)
        for j, i in enumerate(idx):
            parte = clamp(hasta - j)
            if parte <= 0:
                break
            w_, x_, r_ = texto_ancho(fT, pals[i][0]), pals[i][1], pals[i][2]
            x0, y0 = 42 + x_ - 4, 130 + r_ * 34 + 1
            dm.rounded_rectangle((x0, y0, x0 + (w_ + 12) * parte, y0 + 30), radius=4, fill=(255, 212, 50, 150))
    p.alpha_composite(marc)
    for i, (w_, x_, r_) in enumerate(pals):
        if i >= vis:
            break
        d.text((42 + x_, 130 + r_ * 34), w_, font=fT, fill=(30, 18, 8, 255))
    if objetivo:
        yy = 138 + nren * 34
        d.text((42, yy + 4), "Objetivos", font=fuente("morpheus", 30), fill=TINTA + (255,))
        d.text((44, yy + 44), objetivo, font=fS, fill=(40, 26, 12, 255))
    marco = Image.new("RGBA", (ancho + 16, h + 16 + 62), (0, 0, 0, 0))
    dmar = ImageDraw.Draw(marco)
    dmar.rounded_rectangle((0, 0, ancho + 15, h + 15), radius=10, fill=(52, 34, 18, 255), outline=ORO + (255,), width=3)
    marco.alpha_composite(p, (8, 8))
    dmar.rounded_rectangle((0, h + 4, ancho + 15, h + 16 + 60), radius=6, fill=(34, 22, 12, 255), outline=ORO + (255,), width=2)
    for i, b in enumerate(["Aceptar", "Rechazar"]):
        pul = suave((t - boton[1]) / .15) if boton and boton[0] == b and t >= boton[1] else 0
        bx = 26 if i == 0 else ancho - 26 - 170
        marco.alpha_composite(_boton(170, b, pul), (bx, h + 18))
    lienzo = Image.new("RGBA", (marco.width + 40, marco.height + 40), (0, 0, 0, 0))
    lienzo.alpha_composite(marco, (40, 40))
    lienzo.alpha_composite(_retrato_circulo(retrato, 124), (0, 0))
    s, m = sombra(lienzo, 12, .6)
    k = rebote(t / .4)
    pegar(img, s, x - 40 - m, y - 40 - m + (1 - k) * 50, a)


def carta(img, t, icono, nombre, texto, x=1160, y=560, dur=6.0, resaltar=(), tipo="Objeto de misión",
          inicia="Esto inicia una misión", calidad=(255, 255, 255)):
    """CARTA como objeto del juego: ranura con el ícono + tooltip azul noche: nombre, «Objeto de misión», «Esto inicia
    una misión» en amarillo y el texto entre comillas con las frases clave que se encienden (resaltar=[(frase, t)])."""
    a = env(t, dur, .3, .35)
    if a <= 0:
        return
    fN, fL, fQ = fuente("friz", 27), fuente("friz", 21), fuente("friz", 22)
    ancho = 500
    pals, nren = _palabras(fQ, "«" + texto + "»", ancho - 40)
    alto = 124 + nren * 30 + 16
    tip = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    d = ImageDraw.Draw(tip)
    d.rounded_rectangle((0, 0, ancho - 1, alto - 1), radius=7, fill=(8, 10, 28, 240), outline=(176, 176, 188, 255), width=2)
    d.text((18, 12), nombre, font=fN, fill=calidad + (255,))
    d.text((18, 50), tipo, font=fL, fill=(255, 255, 255, 255))
    d.text((18, 80), inicia, font=fL, fill=AMARILLO + (255,))
    brillo = {}
    for idx, t0 in _resaltados(pals, resaltar):
        for j, i in enumerate(idx):
            brillo[i] = clamp((t - t0 - j * .08) / .25)
    for i, (w_, x_, r_) in enumerate(pals):
        k = brillo.get(i, 0)
        if k > 0:
            d.rounded_rectangle((18 + x_ - 3, 117 + r_ * 30, 18 + x_ + texto_ancho(fQ, w_) + 3, 117 + r_ * 30 + 28), radius=3,
                                fill=(255, 190, 40, int(80 * k)))
        col = (255, int(209 + 46 * k), int(230 * k))
        d.text((18 + x_, 118 + r_ * 30), w_, font=fQ, fill=col + (255,))
    ranura = Image.new("RGBA", (96, 96), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ranura)
    dr.rounded_rectangle((0, 0, 95, 95), radius=8, fill=(20, 16, 12, 255), outline=(120, 110, 90, 255), width=3)
    if icono is not None:
        ranura.alpha_composite(icono.convert("RGBA").resize((80, 80), Image.LANCZOS), (8, 8))
    k = rebote(t / .35)
    s, m = sombra(ranura, 6, .6)
    pegar(img, s, x + 48, y + 48, a, .7 + .3 * k, centro=True)
    kk = suave((t - .22) / .3)
    if kk > 0:
        s2, m2 = sombra(tip, 8, .6)
        pegar(img, s2, x + 112 - m2, y - 10 - m2 + (1 - kk) * 14, a * kk)


def vuela(img, t, a_xy, b_xy, icono, dur=1.4, curva=-.3, tam=86):
    """un ícono (la carta) vuela de A a B en arco con estela de chispas y al llegar da un golpecito y se va."""
    if a_xy is None or b_xy is None or t < 0 or t > dur + .5:
        return
    (x0, y0), (x1, y1) = a_xy, b_xy
    mx, my = (x0 + x1) / 2 - (y1 - y0) * curva, (y0 + y1) / 2 + (x1 - x0) * curva
    bez = lambda u: ((1 - u) ** 2 * x0 + 2 * (1 - u) * u * mx + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * my + u * u * y1)
    u = suave(t / dur)
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    for i in range(16):
        uu = u - i * .022
        if uu <= 0:
            break
        px, py = bez(uu)
        r = 10 * (1 - i / 16)
        d.ellipse((px - r, py - r, px + r, py + r), fill=(255, 220, 120, int(170 * (1 - i / 16))))
    img.alpha_composite(capa.filter(ImageFilter.GaussianBlur(2.5)))
    px, py = bez(u)
    golpe = 1 + .25 * math.sin(clamp((t - dur) / .3) * math.pi) if t > dur else 1
    marco = Image.new("RGBA", (tam + 10, tam + 10), (0, 0, 0, 0))
    ImageDraw.Draw(marco).rounded_rectangle((0, 0, tam + 9, tam + 9), radius=8, fill=(20, 16, 12, 255), outline=ORO + (255,), width=3)
    marco.alpha_composite(icono.convert("RGBA").resize((tam, tam), Image.LANCZOS), (5, 5))
    marco = marco.rotate(math.sin(t * 7) * 10 * (1 - u), expand=True, resample=Image.BICUBIC)
    al = 1 - clamp((t - dur - .25) / .25)
    s, m = sombra(marco, 6, .6)
    pegar(img, s, px, py, al, golpe * (.8 + .2 * math.sin(u * math.pi)), centro=True)


def medallon(img, t, xy, retrato, nombre, sub="", dur=4.0, lado="arriba", color=ORO, linea=60, d=124):
    """MEDALLÓN de PNJ anclado al 3D: retrato redondo (se ve la CARA) con anillo y placa de nombre debajo."""
    a = env(t, dur, .3, .3)
    if a <= 0 or xy is None:
        return
    med = _retrato_circulo(retrato, d, anillo=color)
    fN, fS = fuente("morpheus", 34), fuente("friz", 19)
    pw = max(texto_ancho(fN, nombre), texto_ancho(fS, sub) if sub else 0) + 44
    ph = 76 if sub else 52
    pl = placa(pw, ph, borde=color, op=236)
    dp = ImageDraw.Draw(pl)
    dp.text(((pw - texto_ancho(fN, nombre)) / 2, 4), nombre, font=fN, fill=(252, 236, 200, 255))
    if sub:
        dp.text(((pw - texto_ancho(fS, sub)) / 2, 46), sub, font=fS, fill=(214, 196, 160, 255))
    W_ = max(med.width, pw)
    pieza = Image.new("RGBA", (W_, med.height + ph - 14), (0, 0, 0, 0))
    pieza.alpha_composite(pl, ((W_ - pw) // 2, med.height - 14))
    pieza.alpha_composite(med, ((W_ - med.width) // 2, 0))
    x, y = xy
    largo = linea * suave(t / .3)
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
    y0 = y - largo if lado == "arriba" else y + largo
    dc.line((x, y, x, y0), fill=color + (int(230 * a),), width=2)
    dc.ellipse((x - 6, y - 6, x + 6, y + 6), fill=color + (int(255 * a),), outline=CAFE_O + (int(255 * a),), width=2)
    img.alpha_composite(capa)
    k = rebote(t / .4)
    s, m = sombra(pieza, 8, .6)
    cy = y0 - pieza.height / 2 if lado == "arriba" else y0 + pieza.height / 2
    pegar(img, s, x, cy, a, .55 + .45 * k, centro=True)


def tarjeta_capitulo(img, t, numero, titulo, sub="", dur=4.0, x=48, y=None):
    """TARJETA DE CAPÍTULO de pergamino abajo-izquierda: «CAPÍTULO I» en lacre, título MORPHEUS y sello de cera;
    se desenrolla de arriba abajo y queda apenas ladeada."""
    a = env(t, dur, .45, .45)
    if a <= 0:
        return
    f1, f2, f3 = fuente("cinzel", 22, "Black"), fuente("morpheus", 58), fuente("friz", 21)
    w = max(texto_ancho(f2, titulo), texto_ancho(f3, sub) if sub else 0) + 120
    h = 170 if sub else 138
    p = pergamino(w, h, 9)
    d = ImageDraw.Draw(p)
    lab = f"CAPÍTULO {numero}"
    d.text((76, 18), lab, font=f1, fill=LACRE + (255,))
    d.line((76, 50, 76 + texto_ancho(f1, lab), 50), fill=LACRE + (170,), width=2)
    d.text((74, 54), titulo, font=f2, fill=TINTA + (255,))
    if sub:
        d.text((78, 126), sub, font=f3, fill=(100, 64, 30, 255))
    cx, cy = 38, 42
    for kk in range(12):
        ang = kk / 12 * 6.283
        d.ellipse((cx + math.cos(ang) * 17 - 7, cy + math.sin(ang) * 17 - 7, cx + math.cos(ang) * 17 + 7, cy + math.sin(ang) * 17 + 7),
                  fill=LACRE + (255,))
    d.ellipse((cx - 19, cy - 19, cx + 19, cy + 19), fill=LACRE + (255,))
    d.ellipse((cx - 13, cy - 13, cx + 13, cy + 13), outline=(110, 16, 12, 255), width=2)
    fr = fuente("cinzel", 16, "Black")
    d.text((cx - texto_ancho(fr, str(numero)) / 2, cy - 11), str(numero), font=fr, fill=(255, 225, 200, 255))
    k = suave(t / .5)
    p = p.crop((0, 0, w, max(2, int(h * k))))
    p = p.rotate(-1.4, expand=True, resample=Image.BICUBIC)
    s, m = sombra(p, 9, .55)
    y = H - h - 70 if y is None else y
    pegar(img, s, x - m, y - m + (1 - k) * 24, a)


ROMANOS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]


def rastreador_capitulos(img, t, nombres, activo, t_cambio=0.0, dur=1e9, x=None, y=34):
    """RASTREADOR DE CAPÍTULOS con guiones (arriba-derecha): una raya por capítulo; la activa se alarga en oro con su
    nombre debajo, las hechas en oro apagado, las que faltan en gris. t_cambio = cuándo pasó al capítulo «activo»."""
    a = env(t, dur, .4, .4)
    if a <= 0:
        return
    n = len(nombres)
    corto, largo, sep = 34, 120, 12
    f = fuente("cinzel", 19, "Bold")
    k = suave((t - t_cambio) / .5) if t_cambio else 1.0
    anchos = []
    for i in range(n):
        if i + 1 == activo:
            anchos.append(corto + (largo - corto) * k)
        elif i + 2 == activo and t_cambio:
            anchos.append(corto + (largo - corto) * (1 - k))
        else:
            anchos.append(corto)
    total = sum(anchos) + sep * (n - 1)
    if x is None:                                   # que quepa el nombre más largo debajo de su raya
        x = W - 44 - max(corto * (n - 1) + largo + sep * (n - 1),
                         max(sum([corto] * i) + sep * i + texto_ancho(f, f"{ROMANOS[i]} · {nombres[i]}") for i in range(n)))
    capa = Image.new("RGBA", (int(corto * (n - 1) + largo + sep * n) + 260, 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    xx = 20
    for i in range(n):
        col = (170, 136, 66, 255) if i + 1 < activo else ORO_C + (255,) if i + 1 == activo else (130, 124, 116, 200)
        d.rounded_rectangle((xx + 2, 14, xx + anchos[i] + 2, 22), radius=4, fill=(0, 0, 0, 120))
        d.rounded_rectangle((xx, 12, xx + anchos[i], 20), radius=4, fill=col)
        if i + 1 == activo:
            s = f"{ROMANOS[i]} · {nombres[i]}"
            d.text((xx + 2, 32), s, font=f, fill=(0, 0, 0, int(200 * k)))
            d.text((xx, 30), s, font=f, fill=ORO_C + (int(255 * k),))
        xx += anchos[i] + sep
    pegar(img, capa, x - 20, y, a)


def rotulo_zona(img, t, xy, titulo, etiqueta, dur=4.0, color=ORO, color_etiqueta=(168, 28, 22), t_etiqueta=.5,
                lado="arriba", linea=70):
    """RÓTULO DE ZONA con etiqueta roja («NO AYUDARÁ») que se estampa medio segundo después."""
    rotulo(img, t, xy, titulo, "", dur=dur, lado=lado, color=color, linea=linea)
    a = env(t - t_etiqueta, dur - t_etiqueta, .15, .3)
    if a <= 0 or xy is None:
        return
    f = fuente("cinzel", 21, "Black")
    tw, th = texto_ancho(f, etiqueta) + 34, 38
    p = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    dp = ImageDraw.Draw(p)
    dp.rounded_rectangle((0, 0, tw - 1, th - 1), radius=5, fill=color_etiqueta + (245,), outline=(255, 200, 160, 255), width=2)
    dp.text((17, 5), etiqueta, font=f, fill=(255, 240, 225, 255))
    p = p.rotate(-3, expand=True, resample=Image.BICUBIC)
    x, y = xy
    yy = y - linea + 16 if lado == "arriba" else y + linea + 70
    k = clamp((t - t_etiqueta) / .16)
    s, m = sombra(p, 5, .6)
    pegar(img, s, x, yy, a, 1.8 - .8 * k ** 2, centro=True)


def cartel_busca(img, t, xy, retrato, nombre, recompensa="", dur=5.0, ancho=300):
    """cartel de «SE BUSCA» clavado junto a un punto: entra columpiándose desde el clavo y se queda quieto; retrato sepia."""
    a = env(t, dur, .3, .4)
    if a <= 0 or xy is None:
        return
    fT, fN, fR = fuente("morpheus", 56), fuente("cinzel", 26, "Black"), fuente("friz", 19)
    h = int(ancho * 1.42)
    p = pergamino(ancho, h, 13, oscuro=.05)
    d = ImageDraw.Draw(p)
    d.text(((ancho - texto_ancho(fT, "SE BUSCA")) / 2, 22), "SE BUSCA", font=fT, fill=(70, 22, 10, 255))
    rx0, ry0, rx1, ry1 = 34, 94, ancho - 34, 94 + int((ancho - 68) * .9)
    d.rectangle((rx0, ry0, rx1, ry1), fill=(40, 30, 24, 255), outline=(90, 60, 30, 255), width=3)
    if retrato is not None:
        r = retrato.convert("RGBA")
        esc = (rx1 - rx0 - 8) / r.width
        r = r.resize((int(r.width * esc), int(r.height * esc)), Image.LANCZOS).crop((0, 0, rx1 - rx0 - 8, ry1 - ry0 - 8))
        g = np.asarray(r.convert("L")).astype(np.float32)[..., None] * np.array([1.0, .86, .66])
        sep = Image.fromarray(g.clip(0, 255).astype(np.uint8)).convert("RGBA")
        sep.putalpha(r.getchannel("A"))
        fondo = Image.new("RGBA", sep.size, (52, 40, 30, 255)); fondo.alpha_composite(sep)
        p.alpha_composite(fondo, (rx0 + 4, ry0 + 4))
    for i, l in enumerate(partir(fN, nombre.upper(), ancho - 40)):
        d.text(((ancho - texto_ancho(fN, l)) / 2, ry1 + 12 + i * 30), l, font=fN, fill=(40, 22, 8, 255))
    if recompensa:
        d.text(((ancho - texto_ancho(fR, recompensa)) / 2, h - 46), recompensa, font=fR, fill=(110, 40, 18, 255))
    d.ellipse((ancho / 2 - 9, 4, ancho / 2 + 9, 22), fill=(120, 110, 100, 255), outline=(40, 30, 20, 255), width=2)
    ang = 14 * math.exp(-t * 2.6) * math.cos(t * 9)
    p = p.rotate(ang, expand=True, resample=Image.BICUBIC, center=(ancho / 2, 12))
    s, m = sombra(p, 9, .6)
    x, y = xy
    k = suave(t / .3)
    pegar(img, s, x - s.width / 2, y - s.height - 20 - (1 - k) * 60, a)


# ------------------------------------------------------------------ acabado de cámara
def tiltshift(fr, fuerza=.8, centro=.55, banda=.34):
    """desenfoque de maqueta arriba y abajo (bordes) — fr BGR uint8 de OpenCV."""
    h, w = fr.shape[:2]
    peq = cv2.resize(fr, (w // 3, h // 3), interpolation=cv2.INTER_AREA)
    bl = cv2.resize(cv2.GaussianBlur(peq, (0, 0), 4 * fuerza), (w, h), interpolation=cv2.INTER_LINEAR)
    y = (np.arange(h, dtype=np.float32) / h - centro) / banda
    m = np.clip(np.abs(y) - .55, 0, 1) ** 1.2
    m = np.clip(m * 1.6 * fuerza, 0, 1)[:, None, None]
    return (fr * (1 - m) + bl * m).astype(np.uint8)


def gradacion(fr, calor=.06, vineta=.38):
    """viñeta suave + un punto de calidez (la referencia tira a ámbar)."""
    h, w = fr.shape[:2]
    k = _vin.get((w, h))
    if k is None:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
        k = _vin[(w, h)] = (1 - np.clip(r - .55, 0, 1) ** 1.6 * vineta)[..., None].astype(np.float32)
    f = fr.astype(np.float32) * k
    f[..., 2] *= 1 + calor; f[..., 0] *= 1 - calor * .6
    return np.clip(f, 0, 255).astype(np.uint8)


_vin = {}


# ================================================================== U17 (3-dic-2026): la segunda referencia (p1TG7lQpB7s)
# «mira las transiciones que hacen y formas de presentar, especialmente cómo muestran el mapa y luego cómo viaja a la escena
# del cementerio» (docs/estilo_atlas3d.md U17). Medido cuadro a cuadro en videos/_demo_atlas_poniente/referencia/.
# Además, los REQUISITOS de §7.4 que faltaban: tarjeta_foto, placa_nombre (verde del juego) y la etiqueta de época + FUENTE,
# y Anclas (la lectura de <toma>.anclas.json fuera del motor SECUENCIA; fx_anclas para efectos.py está en atlas3d_flujo §7.2).

def _abrir(im):
    if im is None:
        return None
    if isinstance(im, str):
        return Image.open(im).convert("RGBA")
    if isinstance(im, np.ndarray):                       # BGR(A) de OpenCV
        if im.shape[2] == 4:
            return Image.fromarray(im[..., [2, 1, 0, 3]])
        return Image.fromarray(np.ascontiguousarray(im[..., ::-1])).convert("RGBA")
    return im.convert("RGBA")


class Anclas:
    """anclas.json de render.py → P(t, id) = (x, y) en píxeles 1920x1080 o None (fuera o tapada). t = segundo de la toma."""

    def __init__(self, ruta):
        import json as _j
        A = _j.load(open(ruta, encoding="utf-8"))
        self.an, self.fps = A["anclas"], A.get("fps", 30)

    def P(self, t, i, margen=0):
        k = min(max(int(round(t * self.fps)), 0), len(self.an) - 1)
        v = self.an[k].get(i)
        if not v or not v[2]:
            return None
        if -margen <= v[0] < W + margen and -margen <= v[1] < H + margen:
            return (v[0], v[1])
        return None


def tarjeta_foto(img, t, xy, foto, titulo, sub="HOY · WOW: FOREVER", caja=(1330, 90), ancho=440, dur=4.0, giro=-2.0):
    """TARJETA-FOTO de la referencia: captura con marco crema, sombra, girada 1-3°, pie NOMBRE / sub, y una línea guía
    punteada que se dibuja en ~0,4 s desde la esquina de abajo más cercana hasta el lugar (xy; None = sin línea)."""
    from PIL import ImageOps
    a = env(t, dur, .3, .3)
    if a <= 0:
        return
    f = ImageOps.fit(_abrir(foto), (ancho, int(ancho * .6)))
    fT, fS = fuente("cinzel", 26, "Black"), fuente("friz", 18)
    m = Image.new("RGBA", (ancho + 16, f.height + 16 + (70 if sub else 44)), (238, 228, 205, 255))
    m.alpha_composite(f, (8, 8)); d = ImageDraw.Draw(m)
    d.text((12, f.height + 14), titulo.upper(), font=fT, fill=CAFE_O + (255,))
    if sub:
        d.text((12, f.height + 46), sub, font=fS, fill=(150, 112, 50, 255))
    m = m.rotate(giro, expand=True, resample=Image.BICUBIC)
    s, mg = sombra(m, 8, .55)
    x0, y0 = caja
    if xy is not None:
        ex, ey = (x0 if xy[0] < x0 + m.width / 2 else x0 + m.width), y0 + m.height
        k, n = suave((t - .25) / .4), 40
        capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
        for i in range(0, int(n * k), 2):
            dc.line(((ex + (xy[0] - ex) * i / n, ey + (xy[1] - ey) * i / n),
                     (ex + (xy[0] - ex) * (i + 1) / n, ey + (xy[1] - ey) * (i + 1) / n)), fill=(24, 16, 10, int(220 * a)), width=3)
        if k > .98:
            dc.ellipse((xy[0] - 6, xy[1] - 6, xy[0] + 6, xy[1] + 6), fill=ORO + (int(255 * a),), outline=CAFE_O + (int(255 * a),), width=2)
        img.alpha_composite(capa)
    pegar(img, s, x0 - mg, y0 - mg + (1 - suave(t / .35)) * 18, a)


VERDE_PNJ, AMARILLO_PNJ, ROJO_PNJ = (64, 255, 64), (255, 255, 0), (255, 48, 32)


def placa_nombre(img, t, xy, nombre, sub="", dur=3.0, color=VERDE_PNJ, alto=0):
    """PLACA DE NOMBRE del juego sobre una mini: nombre en FRIZQT con contorno negro (verde = amistoso, amarillo = neutral,
    rojo = hostil) y, si hay, la línea «<Milicia de Poniente>» debajo, más chica. Se apaga sola a los ~3 s (U17)."""
    a = env(t, dur, .2, .35)
    if a <= 0 or xy is None:
        return
    f1, f2 = fuente("friz", 30), fuente("friz", 22)
    w = max(texto_ancho(f1, nombre), texto_ancho(f2, sub) if sub else 0) + 16
    h = 40 + (30 if sub else 0)
    p = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.text(((w - texto_ancho(f1, nombre)) / 2, 2), nombre, font=f1, fill=color + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 255))
    if sub:
        d.text(((w - texto_ancho(f2, sub)) / 2, 38), sub, font=f2, fill=color + (255,), stroke_width=2, stroke_fill=(0, 0, 0, 255))
    k = rebote(t / .25)
    pegar(img, p, xy[0], xy[1] - alto - h / 2, a, .7 + .3 * k, centro=True)


def pildora_epoca(img, t, texto, color="naranja", dur=1e9, x=34, y=30):
    """ETIQUETA DE ÉPOCA en píldora arriba a la izquierda (U17): punto naranja (pasado) o cian (hoy) + texto. Al cambiar de
    época se llama otra con su propio t: entra deslizando desde la izquierda en 0,3 s."""
    a = env(t, dur, .3, .3)
    if a <= 0:
        return
    col = {"naranja": (255, 140, 40), "cian": (70, 220, 255), "rojo": (220, 40, 30)}.get(color, color)
    f = fuente("cinzel", 20, "Bold")
    w = texto_ancho(f, texto) + 60
    p = Image.new("RGBA", (w, 40), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle((0, 0, w - 1, 39), radius=20, fill=(14, 12, 10, 205), outline=col + (200,), width=2)
    lat = .8 + .2 * math.sin(t * 4)
    d.ellipse((15, 13, 29, 27), fill=tuple(int(c * lat) for c in col) + (255,))
    d.text((38, 8), texto, font=f, fill=(244, 236, 220, 255))
    pegar(img, p, x - (1 - suave(t / .3)) * 70, y, a)


def cintilla_fuente(img, t, texto, mini=None, dur=4.0, x=34, y=H - 92):
    """CINTILLA DE FUENTE abajo a la izquierda (U17): miniatura de la captura + «FUENTE · …» en versalitas; sube 0,3 s."""
    a = env(t, dur, .3, .3)
    if a <= 0:
        return
    f = fuente("cinzel", 18, "Bold")
    mi = None
    if mini is not None:
        from PIL import ImageOps
        mi = ImageOps.fit(_abrir(mini), (84, 48))
    w = texto_ancho(f, texto) + (124 if mi else 36)
    p = Image.new("RGBA", (w, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rectangle((0, 0, w - 1, 59), fill=(14, 12, 10, 200))
    d.rectangle((0, 0, 4, 59), fill=ORO + (255,))
    if mi:
        p.alpha_composite(mi, (14, 6)); d.rectangle((13, 5, 98, 54), outline=ORO + (180,), width=1)
    d.text(((112 if mi else 20), 18), texto, font=f, fill=(236, 226, 204, 255))
    pegar(img, p, x, y + (1 - suave(t / .3)) * 30, a)


def tarjeta_video(img, t, cuadro, titulo, sub="", dur=5.0, x=48, y=48, ancho=None):
    """TARJETA CON VIDEO DENTRO (U17): el cuadro del clip (PIL/BGR) en una tarjeta arriba a la izquierda (~40 % del ancho)
    con filo dorado, título en versalitas con serifa y subtítulo dorado. Entra en 0,35 s (sube 20 px), sale en 0,15 s.
    `cuadro` es el del instante t: quien llama saca el cuadro del clip con su propio reloj."""
    a = env(t, dur, .35, .15)
    if a <= 0 or cuadro is None:
        return
    from PIL import ImageOps
    ancho = int(ancho or W * .4)
    fr = ImageOps.fit(_abrir(cuadro), (ancho, int(ancho * 9 / 16)))
    fT, fS = fuente("cinzel", 30, "Black"), fuente("cinzel", 20, "Bold")
    pie = 54 + (30 if sub else 0)
    c = Image.new("RGBA", (ancho + 12, fr.height + 12 + pie), (16, 13, 10, 236))
    c.alpha_composite(fr, (6, 6)); d = ImageDraw.Draw(c)
    d.rectangle((0, 0, c.width - 1, c.height - 1), outline=ORO + (255,), width=3)
    d.rectangle((5, 5, ancho + 6, fr.height + 6), outline=(120, 92, 40, 255), width=1)
    d.text((18, fr.height + 16), titulo.upper(), font=fT, fill=(250, 240, 220, 255))
    if sub:
        d.text((18, fr.height + 54), sub, font=fS, fill=ORO + (255,))
    s, m = sombra(c, 10, .6)
    pegar(img, s, x - m, y - m + (1 - suave(t / .35)) * 20, a)


def placa_veredicto(img, t, xy, texto, dur=3.5, ancho=None):
    """PLACA DE VEREDICTO (U17, losas de pertenencia): caja casi negra, texto en minúscula y franja roja a la izquierda;
    xy = centro de la placa (anclado a la losa «de fuera»). Entra con un empujón de 0,2 s."""
    a = env(t, dur, .2, .3)
    if a <= 0 or xy is None:
        return
    f = fuente("cinzel", 24, "Bold")
    tx = texto.lower()
    w = int(ancho or texto_ancho(f, tx) + 52)
    p = Image.new("RGBA", (w, 50), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rectangle((0, 0, w - 1, 49), fill=(10, 9, 8, 222))
    d.rectangle((0, 0, 7, 49), fill=(196, 30, 24, 255))
    d.text((24, 10), tx, font=f, fill=(240, 232, 218, 255))
    pegar(img, p, xy[0] + (1 - suave(t / .2)) * 26, xy[1], a, centro=True)


def icono_dato(img, t, xy, icono, texto, dur=3.0, tam=78, lado="der"):
    """ÍCONO DE DATO (U17): el ícono crece de 0 a su tamaño en 0,1 s y el texto le sigue 0,1 s después."""
    a = env(t, dur, .1, .3)
    if a <= 0 or xy is None:
        return
    ic = _abrir(icono).resize((tam, tam), Image.LANCZOS)
    k = suave(t / .1)
    pegar(img, ic, xy[0], xy[1], a, max(.05, k), centro=True)
    at = a * suave((t - .1) / .25)
    if at > .01:
        f = fuente("cinzel", 30, "Black")
        # 13-dic-2026 (RGC §R72): placa oscura opaca detrás del texto; solo con contorno se perdía sobre clips cargados
        p = Image.new("RGBA", (texto_ancho(f, texto) + 34, 52), (0, 0, 0, 0))
        dp = ImageDraw.Draw(p)
        dp.rounded_rectangle((0, 0, p.width - 1, p.height - 1), radius=9, fill=(16, 12, 9, 228), outline=ORO + (230,), width=2)
        dp.text((17, 6), texto, font=f, fill=(255, 244, 214, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))
        dx = tam * .6 + 6 if lado == "der" else -(tam * .6 + 6 + p.width)
        pegar(img, p, xy[0] + dx - (1 - suave((t - .1) / .25)) * 14 * (1 if lado == "der" else -1), xy[1] - 26, at)


def comparador(img, t, antes, despues, etiquetas=("ANTES", "DESPUÉS"), caja=(560, 150, 1300, 732), sostener=2.0):
    """COMPARADOR antes/después (U17): el panel entra deslizando (0,5 s), el divisor se queda en 85 % `sostener` s, barre
    a 20 % en 1 s, se queda 1 s y el panel sale deslizando (0,3 s). Duración total = .5 + sostener + 1 + 1 + .3."""
    from PIL import ImageOps
    x0, y0, x1, y1 = caja
    w, h = x1 - x0, y1 - y0
    T1 = .5 + sostener; T2 = T1 + 1.0; T3 = T2 + 1.0; T4 = T3 + .3
    if t < 0 or t > T4:
        return
    A, B = ImageOps.fit(_abrir(antes), (w, h)), ImageOps.fit(_abrir(despues), (w, h))
    pos = .85 if t < T1 else .85 - .65 * suave((t - T1) / 1.0) if t < T2 else .2
    cx = int(w * pos)
    pan = A.copy(); pan.paste(B.crop((cx, 0, w, h)), (cx, 0))
    d = ImageDraw.Draw(pan)
    d.line((cx, 0, cx, h), fill=(255, 246, 220, 255), width=4)
    d.ellipse((cx - 16, h / 2 - 16, cx + 16, h / 2 + 16), fill=(20, 16, 12, 230), outline=ORO + (255,), width=3)
    d.polygon([(cx - 4, h / 2 - 7), (cx - 11, h / 2), (cx - 4, h / 2 + 7)], fill=ORO + (255,))
    d.polygon([(cx + 4, h / 2 - 7), (cx + 11, h / 2), (cx + 4, h / 2 + 7)], fill=ORO + (255,))
    f = fuente("cinzel", 22, "Black")
    for txt, xx, vis in ((etiquetas[0], 16, cx > 140), (etiquetas[1], w - texto_ancho(f, etiquetas[1]) - 16, cx < w - 160)):
        if vis:
            d.text((xx, 14), txt, font=f, fill=(255, 246, 226, 255), stroke_width=3, stroke_fill=(10, 8, 6, 255))
    d.rectangle((0, 0, w - 1, h - 1), outline=ORO + (255,), width=3)
    s, m = sombra(pan, 12, .6)
    if t < .5:
        dx = (1 - suave(t / .5)) * (W - x0 + 40)
    elif t > T3:
        dx = suave((t - T3) / .3) * (W - x0 + 40)
    else:
        dx = 0
    pegar(img, s, x0 - m + dx, y0 - m, 1.0)


# ------------------------------------------------------------------ U17: transiciones sobre cuadros (BGR uint8 de OpenCV)
_ruido = {}


def _ruido_bajo(w, h, semilla=0, escala=24):
    """ruido suave (0-1) de baja frecuencia, fijo por semilla: el borde orgánico de la máscara y la textura de la niebla."""
    k = (w, h, semilla, escala)
    if k not in _ruido:
        r = np.random.default_rng(semilla).random((max(2, h // escala), max(2, w // escala))).astype(np.float32)
        r = cv2.resize(r, (w, h), interpolation=cv2.INTER_CUBIC)
        r = cv2.GaussianBlur(r, (0, 0), escala * .35)
        _ruido[k] = (r - r.min()) / max(1e-6, r.max() - r.min())
    return _ruido[k]


def destapa(fr_a, fr_b, xy, k, suave_=.22, organico=.35, semilla=3):
    """VIAJE (U17): fr_b (la capa 3D: mundo real o diorama, misma cámara) NACE sobre fr_a (el papel) con una máscara
    radial SUAVE que sale del destino xy y crece hasta cubrir el cuadro con k 0→1. `suave_` = ancho del borde (fracción de
    la diagonal), `organico` = cuánto ondula el borde (ruido fijo, no parpadea). Para el REGRESO: destapa(fr_3d, fr_papel,
    xy_del_lado_contrario, k) = la capa 3D se disuelve empezando por el lado contrario."""
    h, w = fr_a.shape[:2]
    if k <= 0:
        return fr_a
    if k >= 1:
        return fr_b
    x, y = xy if xy is not None else (w / 2, h / 2)
    diag = math.hypot(w, h)
    rmax = max(math.hypot(x - cx, y - cy) for cx in (0, w) for cy in (0, h)) / diag + suave_ + organico * suave_
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / diag
    d = d + (_ruido_bajo(w, h, semilla) - .5) * organico * suave_ * 2
    r = (k ** 1.6) * rmax                         # arranca lento (nace) y luego se extiende
    m = np.clip((r - d) / suave_, 0, 1)
    m = (m * m * (3 - 2 * m))[..., None]
    return (fr_a.astype(np.float32) * (1 - m) + fr_b.astype(np.float32) * m).astype(np.uint8)


def niebla_corte(fr, k, semilla=7, color=(238, 240, 242)):
    """BANCO DE NIEBLA (U17) que tapa el corte mapa→clip: casi blanco, con textura suave que deriva; k 0→1 a lo largo de
    los ~0,1-0,2 s que dura (el corte va en k = .5, donde la niebla es casi opaca)."""
    if k <= 0 or k >= 1:
        return fr
    h, w = fr.shape[:2]
    a = math.sin(math.pi * k) ** .6 * .96
    n = _ruido_bajo(w + 200, h, semilla, 60)[:, int(200 * k):int(200 * k) + w]
    al = np.clip(a * (.78 + .44 * n), 0, 1)[..., None]
    base = cv2.GaussianBlur(fr, (0, 0), 6 * a + .1)
    col = np.array(color[::-1], np.float32)[None, None, :] * (.94 + .1 * n[..., None])
    return (base.astype(np.float32) * (1 - al) + col * al).clip(0, 255).astype(np.uint8)


def funde(fr_a, fr_b, k):
    """CORTE-FUNDIDO de 0,3 s entre cámaras en una pausa de la voz (U17)."""
    k = suave(k)
    return cv2.addWeighted(fr_a, 1 - k, fr_b, k, 0)


def regradua(fr, k, estilo="antiguo"):
    """MAPA DE ÉPOCA (U17): regradúa la textura en 0,25 s sin mover nada. estilo = 'antiguo' (sepia apagado, otra época),
    'frio' (azulado, presente sombrío) o 'noche'. k 0→1."""
    if k <= 0:
        return fr
    k = suave(k)
    f = fr.astype(np.float32)
    g = f.mean(axis=2, keepdims=True)
    if estilo == "antiguo":
        o = g * np.array([.72, .9, 1.12], np.float32)[None, None] * .92 + 10
    elif estilo == "frio":
        o = (f * .55 + g * .45) * np.array([1.12, .98, .86], np.float32)[None, None]
    else:
        o = (f * .4 + g * .6) * np.array([1.05, .8, .62], np.float32)[None, None] * .7
    return np.clip(f * (1 - k) + o * k, 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ piezas de la referencia Plaguelands (8-dic-2026, P12-P18)
def epocas(img, t, tramos, dur=1e9, x=34, y=30):
    """P12 · INSIGNIA CON CAMBIO DE ÉPOCA: tramos = [(t0, texto, color), ...] (t relativo a la pieza; color «cian» = hoy,
    «naranja» = pasado/juego original). La píldora activa cede a la siguiente con fundido de 0,3 s (sale y entra la nueva)."""
    for k, (t0, texto, color) in enumerate(tramos):
        t1 = tramos[k + 1][0] if k + 1 < len(tramos) else dur
        if t0 - .01 <= t <= t1 + .01:
            pildora_epoca(img, t - t0, texto, color, dur=t1 - t0, x=x, y=y)


def linea_tiempo(img, t, marcas, pasos, dur=1e9, x=None, y=92, ancho=560, titulo="", color=(70, 220, 255)):
    """P13 · LÍNEA DE TIEMPO arriba a la derecha: eje fino con `marcas` (etiquetas cortas: años, etapas o números de farmeo)
    y un punto de color que se desliza con easeInOut (0,7 s) a la marca que cuenta la voz. pasos = [(t_i, índice), ...]
    (t relativo a la pieza). Las marcas ya visitadas quedan doradas; las que faltan, grises."""
    a = env(t, dur, .4, .4)
    if a <= 0 or not marcas:
        return
    n = len(marcas)
    x = W - ancho - 90 if x is None else x
    f = fuente("cinzel", 19 if n <= 10 else 16, "Bold")
    fT = fuente("cinzel", 15, "Bold")
    h = 74 if titulo else 56
    p = Image.new("RGBA", (ancho + 40, h), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle((0, 0, ancho + 39, h - 1), radius=10, fill=(14, 12, 10, 170))
    y0 = h - 30
    if titulo:
        d.text((20, 6), titulo, font=fT, fill=ORO + (230,))
    x0, x1 = 26, ancho + 14
    d.line((x0, y0, x1, y0), fill=(150, 140, 120, 200), width=2)
    # posición del punto: interpolar entre pasos con easeInOut de 0,7 s
    pos, visto = None, -1
    for k, (ti, idx) in enumerate(pasos):
        if t >= ti:
            ant = pasos[k - 1][1] if k else idx
            u = suave((t - ti) / .7)
            pos = ant + (idx - ant) * u
            visto = max(visto, idx if u > .95 else ant)
    for i, m in enumerate(marcas):
        cx = x0 + (x1 - x0) * (i / max(1, n - 1))
        on = i <= visto
        d.line((cx, y0 - 6, cx, y0 + 6), fill=(ORO if on else (120, 112, 98)) + (255,), width=2)
        tw = texto_ancho(f, m)
        d.text((cx - tw / 2, y0 + 8), m, font=f, fill=(ORO_C if on else (150, 142, 128)) + (255,))
    if pos is not None:
        cx = x0 + (x1 - x0) * (pos / max(1, n - 1))
        d.line((x0, y0, cx, y0), fill=color + (255,), width=3)
        hal = Image.new("RGBA", p.size, (0, 0, 0, 0)); ImageDraw.Draw(hal).ellipse((cx - 16, y0 - 16, cx + 16, y0 + 16), fill=color + (150,))
        p.alpha_composite(hal.filter(ImageFilter.GaussianBlur(6)))
        d = ImageDraw.Draw(p)
        lat = .85 + .15 * math.sin(t * 5)
        r = 8 * lat
        d.ellipse((cx - r, y0 - r, cx + r, y0 + r), fill=color + (255,), outline=(255, 255, 255, 255), width=2)
    pegar(img, p, x + (1 - suave(t / .4)) * 60, y, a)


AMARILLO = (255, 209, 0)


def mision_aceptada(img, t, pregunta, sub="", dur=4.0, y=150, titulo="MISIÓN ACEPTADA"):
    """P14 · «MISIÓN ACEPTADA» con la tipografía del juego (FRIZQT) en dorado con contorno oscuro, una línea de luz que barre
    el rótulo al entrar, y debajo la pregunta (Cinzel) y el subtítulo. Centrado arriba. Va con el SFX de aceptar misión."""
    a = env(t, dur, .25, .35)
    if a <= 0:
        return
    f1, f2, f3 = fuente("friz", 54), fuente("cinzel", 40, "Black"), fuente("friz", 26)
    w = int(max(texto_ancho(f1, titulo), texto_ancho(f2, pregunta), texto_ancho(f3, sub) if sub else 0) + 120)
    h = 96 + 58 + (40 if sub else 0)
    p = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    fondo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(fondo).rounded_rectangle((20, 20, w - 20, h - 8), radius=18, fill=(0, 0, 0, 150))
    p.alpha_composite(fondo.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(p)
    tw = texto_ancho(f1, titulo)
    d.text(((w - tw) / 2, 14), titulo, font=f1, fill=AMARILLO + (255,), stroke_width=3, stroke_fill=(30, 16, 4, 255))
    k = suave((t - .05) / .55)                                       # barrido de luz sobre el rótulo
    if 0 < k < 1:
        bx = (w - tw) / 2 - 60 + (tw + 120) * k
        luz = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(luz).polygon([(bx - 26, 10), (bx + 8, 10), (bx - 14, 88), (bx - 48, 88)], fill=(255, 250, 220, 170))
        luz = luz.filter(ImageFilter.GaussianBlur(5))
        msk = Image.new("L", (w, h), 0)
        ImageDraw.Draw(msk).text(((w - tw) / 2, 14), titulo, font=f1, fill=255, stroke_width=3)
        luz.putalpha(Image.fromarray((np.array(luz.getchannel("A")) * (np.array(msk) / 255.)).astype(np.uint8)))
        p.alpha_composite(luz)
    a2 = suave((t - .35) / .35)
    capa2 = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d2 = ImageDraw.Draw(capa2)
    d2.line((w / 2 - 180, 88, w / 2 + 180, 88), fill=ORO + (200,), width=2)
    d2.text(((w - texto_ancho(f2, pregunta)) / 2, 96), pregunta, font=f2, fill=(250, 240, 220, 255), stroke_width=2, stroke_fill=(0, 0, 0, 200))
    if sub:
        d2.text(((w - texto_ancho(f3, sub)) / 2, 148), sub, font=f3, fill=(230, 210, 170, 255), stroke_width=2, stroke_fill=(0, 0, 0, 200))
    pegar(p, capa2, 0, (1 - a2) * 12, a2)
    pegar(img, p, (W - w) / 2, y, a, escala=1.0 + .06 * (1 - rebote(t / .3)) if t < .3 else 1.0)


def rotulo_vecina(img, t, xy, texto, dur=4.0, visible=True):
    """P17 · RÓTULO DE ZONA VECINA: placa negra pequeña, versalitas grises, SIN dato ni línea guía (ubica lo que rodea a la
    zona en foco sin competir con ella). xy = centro (ancla del 3D)."""
    a = env(t, dur, .35, .3) * (1 if visible else 0)
    if a <= 0 or xy is None:
        return
    f = fuente("cinzel", 17, "Bold")
    s = texto.upper()
    w = texto_ancho(f, s) + 26
    p = Image.new("RGBA", (w, 32), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle((0, 0, w - 1, 31), radius=4, fill=(10, 10, 10, 200), outline=(90, 90, 90, 160), width=1)
    d.text((13, 6), s, font=f, fill=(196, 196, 190, 255))
    pegar(img, p, xy[0] - w / 2, xy[1] - 16, a)


def enlace(img, t, a_xy, b_xy, ret_a, ret_b, rol_a, nom_a, rol_b, nom_b, dur=5.0, t_b=.6, d=112):
    """P18 · MEDALLONES ENLAZADOS: el medallón A entra; en t_b aparece B y una línea punteada con flecha se dibuja de A a B
    en 0,5 s. Etiquetas «ROL · NOMBRE» (rol en dorado pequeño)."""
    medallon(img, t, a_xy, ret_a, nom_a.upper(), rol_a.upper(), dur=dur, d=d)
    if t >= t_b:
        medallon(img, t - t_b, b_xy, ret_b, nom_b.upper(), rol_b.upper(), dur=dur - t_b, d=d)
        conector(img, t - t_b, a_xy, b_xy, "", dur=dur - t_b)
