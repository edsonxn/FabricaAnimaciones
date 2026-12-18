# -*- coding: utf-8 -*-
"""MOTION GRAPHICS de MIL POR MINUTO (canal de cómo se fabrican las marcas; primer uso `mpm_takis`, 19-nov-2026).
Interfaz = la de una PLANTA INDUSTRIAL: plano de ingeniería (cian sobre azul acero), naranja de seguridad, amarillo de peligro,
franjas negro/amarillo, letra condensada (Bahnschrift) en MAYÚSCULAS y monoespaciada para lecturas de máquina.
Fichas translúcidas: el clip sigue debajo (regla de canal de la Secuencia YT).
    import mg_planta as P
  contador_produccion(por_seg, unidad, desde)   FIRMA DEL CANAL: contador en la esquina de cuántas piezas salieron de la planta
                                    desde que empezó el video (FX con de=0 → dt = segundo del video). Cifra real ÷ segundos.
  plano(estaciones, activa, titulo) FIRMA DEL CANAL: PLANO de la línea, estación por estación; la bolsa/pieza avanza por la banda
                                    hasta la estación `activa`, que se enciende en naranja (pantalla completa, 1920×1080)
  estacion(num, total, nombre, porque)  tarjeta de ESTACIÓN 03/10 con el porqué en una línea
  cifra(valor, prefijo, unidad, titulo, decimales)  cifra GIGANTE amarilla con contorno que rueda (dinero o volumen)
  cuenta(filas, resultado, titulo)  la cuenta hecha en voz alta (÷ 365…): una fila por marca y el resultado al final
  etiqueta(texto, sub)              cinta de peligro con una palabra clave en MAYÚSCULAS («REVISADAS»)
  trivia(pregunta, opciones, correcta)  pregunta con 3 opciones A/B/C; `correcta` = índice que se enciende (None = sin respuesta)
  sellos(textos)                    octágonos negros de advertencia de la NOM-051 (México), uno por marca
  barras(titulo, filas, unidad)     barras horizontales que crecen (comparar marcas, países, años); una por marca
  ingredientes(lista, resalta)      etiqueta de ingredientes que se escribe; los índices de `resalta` se marcan en naranja
  linea_tiempo(titulo, hitos)       años sobre una banda transportadora; un hito por marca
  receta_vaso(capas) / ojo_mito() / hogares(fraccion, cifra)   N.º 42-44 (mpm_colgate): vaso que se llena por capas,
                                    el cuadrito del tubo (mito → sensor), casitas que se encienden
Probar SIEMPRE con una hoja de cuadros (`hoja()`) antes de `fx`.
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

NARANJA, AMARILLO, ACERO = (255, 106, 26), (255, 196, 0), (15, 18, 22)
BLANCO, HUESO, GRIS = (246, 246, 240), (214, 210, 196), (150, 156, 160)
CIAN, AZUL = (120, 220, 255), (14, 38, 62)
VERDE, ROJO = (120, 230, 120), (232, 60, 48)
_F = {"b": "C:/Windows/Fonts/bahnschrift.ttf", "m": "C:/Windows/Fonts/consola.ttf", "mb": "C:/Windows/Fonts/consolab.ttf",
      "i": "C:/Windows/Fonts/impact.ttf"}
_fc = {}
_D = ImageDraw.Draw(Image.new("RGBA", (8, 8)))


def fuente(estilo, tam, peso=None):
    k = (estilo, int(tam), peso)
    if k not in _fc:
        f = ImageFont.truetype(_F[estilo], int(tam))
        if estilo == "b":
            try:
                f.set_variation_by_name(peso or "Bold Condensed")
            except Exception:
                pass
        _fc[k] = f
    return _fc[k]


def _eo(u):
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


def _reb(u):
    u = max(0.0, min(1.0, u))
    c = 2.0
    return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2


def _bgra(im, alfa=1.0):
    a = np.asarray(im.convert("RGBA")).copy()
    if alfa < 1:
        a[..., 3] = (a[..., 3] * max(0.0, alfa)).astype(np.uint8)
    return a[..., [2, 1, 0, 3]]


def ajustar(s, estilo, tam, ancho, minimo=14, peso=None):
    while tam > minimo and _D.textlength(s, font=fuente(estilo, tam, peso)) > ancho:
        tam -= 2
    return fuente(estilo, tam, peso)


def _txt(d, xy, s, f, color, ancla="la", alfa=255, track=0, stroke=0, stroke_color=ACERO):
    a = int(max(0, min(255, alfa)))
    if a <= 0 or not s:
        return
    if track:
        w = sum(d.textlength(c, font=f) for c in s) + track * (len(s) - 1)
        x, y = xy
        if ancla[0] == "m":
            x -= w / 2
        elif ancla[0] == "r":
            x -= w
        for c in s:
            d.text((x, y), c, font=f, fill=color + (a,), anchor="l" + ancla[1], stroke_width=stroke,
                   stroke_fill=stroke_color + (a,))
            x += d.textlength(c, font=f) + track
        return
    d.text(xy, s, font=f, fill=color + (a,), anchor=ancla, stroke_width=stroke, stroke_fill=stroke_color + (a,))


def _num(v, decimales=0):
    """Formato de México: coma de miles, punto decimal."""
    return f"{v:,.{decimales}f}"


def _panel(w, h, M=34, alfa=.70, color=ACERO):
    """Placa de acero translúcida con sombra, filo naranja arriba y remaches en las esquinas."""
    W, H = w + 2 * M, h + 2 * M
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rounded_rectangle((M, M + 8, M + w, M + h + 8), 10, fill=(0, 0, 0, 120))
    im = sombra.filter(ImageFilter.GaussianBlur(14))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((M, M, M + w, M + h), 10, fill=color + (int(255 * alfa),), outline=(70, 76, 82, 230), width=2)
    d.rectangle((M + 10, M, M + w - 10, M + 6), fill=NARANJA + (255,))
    for x, y in ((M + 16, M + 22), (M + w - 16, M + 22), (M + 16, M + h - 16), (M + w - 16, M + h - 16)):
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(120, 126, 132, 255))
        d.ellipse((x - 2, y - 3, x + 2, y + 1), fill=(200, 204, 208, 255))
    return im, M


def _franjas(d, x0, y0, x1, y1, alfa=255, paso=34, off=0):
    """Franjas de peligro negro/amarillo a 45° dentro del rectángulo."""
    d.rectangle((x0, y0, x1, y1), fill=AMARILLO + (alfa,))
    h = y1 - y0
    x = x0 - h + (off % (2 * paso))
    while x < x1:
        pts = [(max(x0, x), y1), (min(x1, x + h), y0)]
        poly = [(x, y1), (x + h, y0), (x + h + paso, y0), (x + paso, y1)]
        poly = [(min(max(px, x0), x1), py) for px, py in poly]
        d.polygon(poly, fill=(20, 20, 20, alfa))
        x += 2 * paso


def _entrada(im, dt, dur, abre=.32, desde="izq"):
    """Entra deslizando con un rebote corto; sale con fundido."""
    u = _eo(dt / abre)
    W, H = im.size
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dx = int((-1 if desde == "izq" else 1) * 120 * (1 - u))
    out.alpha_composite(im, (dx, 0) if dx > -W and dx < W else (0, 0))
    return _bgra(out, min(u, max(0.0, (dur - dt) / .35)))


# ------------------------------------------------------------------ contador de producción (firma del canal)
def contador_produccion(por_seg, unidad="BOLSAS", titulo="SALIERON DE LA LÍNEA DESDE QUE EMPEZÓ ESTE VIDEO", desde=0.0,
                        nota=None, w=560, prefijo=""):
    """Contador fijo de esquina: piezas producidas = desde + por_seg × dt. Ponerlo con de=0, a=fin, x≈.86, y≈.10.
    `nota` = la fuente del cálculo en chiquito («estimado: 1 bolsa cada 0,4 s»)."""
    ft = fuente("b", 20, "SemiBold Condensed")
    fu = fuente("b", 26, "Bold Condensed")
    fn_ = fuente("b", 16, "Light Condensed")
    h = 118 if nota else 100

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, M=20, alfa=.62)
        d = ImageDraw.Draw(im)
        _franjas(d, M + 8, M + 12, M + 30, M + h - 10, 255, paso=9, off=int(dt * 30))
        v = desde + por_seg * dt
        s = prefijo + _num(int(v))                  # prefijo="$" para dinero (mpm_takis, 19-nov-2026)
        f = ajustar(s, "mb", 52, w - 190)
        _txt(d, (M + 48, M + 30), titulo, ajustar(titulo, "b", 20, w - 70, peso="SemiBold Condensed"), HUESO, "lm", 235)
        _txt(d, (M + 48, M + 70), s, f, AMARILLO, "lm", 255)
        _txt(d, (M + w - 18, M + 72), unidad, fu, NARANJA, "rm", 255)
        if nota:
            _txt(d, (M + 48, M + 104), nota, fn_, GRIS, "lm", 220)
        # luz de máquina que parpadea
        on = (dt * 2.4) % 1 < .5
        d.ellipse((M + w - 30, M + 18, M + w - 18, M + 30), fill=(VERDE if on else (40, 70, 40)) + (255,))
        return _bgra(im, min(_eo(dt / .5), max(0.0, (dur - dt) / .5)))
    return fn


# ------------------------------------------------------------------ PLANO de la línea (firma del canal)
def _icono(d, tipo, cx, cy, s, col, a, t):
    """Íconos de máquina dibujados a línea (estilo plano técnico)."""
    c = col + (a,)
    lw = max(2, int(s * .06))
    if tipo == "silo":
        d.rectangle((cx - s * .3, cy - s * .45, cx + s * .3, cy + s * .2), outline=c, width=lw)
        d.polygon([(cx - s * .3, cy + s * .2), (cx + s * .3, cy + s * .2), (cx, cy + s * .48)], outline=c, width=lw)
        d.arc((cx - s * .3, cy - s * .62, cx + s * .3, cy - s * .28), 180, 360, fill=c, width=lw)
    elif tipo == "olla":
        d.rounded_rectangle((cx - s * .4, cy - s * .2, cx + s * .4, cy + s * .4), 8, outline=c, width=lw)
        for k in range(3):
            yy = cy - s * .3 - ((t * 30 + k * 12) % 26)
            d.arc((cx - s * .25 + k * s * .18, yy - 8, cx - s * .1 + k * s * .18, yy + 8), 200, 340, fill=c, width=lw)
    elif tipo == "molino":
        for k in (-1, 1):
            r = s * .22
            ox = cx + k * r
            d.ellipse((ox - r, cy - r, ox + r, cy + r), outline=c, width=lw)
            ang = t * 4 * k
            d.line((ox, cy, ox + r * math.cos(ang), cy + r * math.sin(ang)), fill=c, width=lw)
    elif tipo == "laminadora":
        d.rectangle((cx - s * .45, cy + s * .1, cx + s * .45, cy + s * .18), outline=c, width=lw)
        for k in (-1, 1):
            r = s * .16
            d.ellipse((cx - r, cy + k * r * 1.05 - r - s * .05, cx + r, cy + k * r * 1.05 + r - s * .05), outline=c, width=lw)
    elif tipo == "corte":
        d.rectangle((cx - s * .45, cy + s * .15, cx + s * .45, cy + s * .23), outline=c, width=lw)
        yy = cy - s * .3 + s * .25 * abs(math.sin(t * 5))
        d.polygon([(cx - s * .18, yy - s * .15), (cx + s * .18, yy - s * .15), (cx, yy + s * .1)], outline=c, width=lw)
    elif tipo == "enrollado":
        for k in range(3):
            r = s * (.1 + k * .09)
            d.arc((cx - r, cy - r, cx + r, cy + r), 30 + t * 90, 330 + t * 90, fill=c, width=lw)
    elif tipo == "freidora":
        d.rectangle((cx - s * .45, cy - s * .05, cx + s * .45, cy + s * .35), outline=c, width=lw)
        for k in range(5):
            bx = cx - s * .35 + k * s * .17
            by = cy + s * .25 - ((t * 40 + k * 9) % (s * .28))
            d.ellipse((bx - 4, by - 4, bx + 4, by + 4), outline=c, width=2)
    elif tipo == "tambor":
        r = s * .32
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=c, width=lw)
        ang = t * 3
        for k in range(4):
            a2 = ang + k * math.pi / 2
            d.line((cx, cy, cx + r * math.cos(a2), cy + r * math.sin(a2)), fill=c, width=max(1, lw - 1))
    elif tipo == "bolsa":
        d.polygon([(cx - s * .25, cy - s * .38), (cx + s * .25, cy - s * .38), (cx + s * .3, cy + s * .38),
                   (cx - s * .3, cy + s * .38)], outline=c, width=lw)
        d.line((cx - s * .25, cy - s * .26, cx + s * .25, cy - s * .26), fill=c, width=lw)
    elif tipo == "caja":
        d.rectangle((cx - s * .35, cy - s * .2, cx + s * .35, cy + s * .35), outline=c, width=lw)
        d.line((cx - s * .35, cy - s * .2, cx - s * .2, cy - s * .38), fill=c, width=lw)
        d.line((cx + s * .35, cy - s * .2, cx + s * .5, cy - s * .38), fill=c, width=lw)
    elif tipo == "ojo":            # control de calidad
        d.ellipse((cx - s * .4, cy - s * .2, cx + s * .4, cy + s * .2), outline=c, width=lw)
        r = s * .12
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c)
        d.line((cx - s * .48, cy - s * .38 + (t * 60 % (s * .76)), cx + s * .48, cy - s * .38 + (t * 60 % (s * .76))),
               fill=NARANJA + (a,), width=2)
    elif tipo == "camion":
        d.rectangle((cx - s * .45, cy - s * .2, cx + s * .12, cy + s * .2), outline=c, width=lw)
        d.rectangle((cx + s * .12, cy - s * .05, cx + s * .4, cy + s * .2), outline=c, width=lw)
        for xx in (cx - s * .3, cx + s * .25):
            d.ellipse((xx - s * .08, cy + s * .14, xx + s * .08, cy + s * .3), outline=c, width=lw)
    # --- embotelladora (mpm_cocacola, 24-nov-2026) ---
    elif tipo == "agua":           # gota sobre capas de filtro
        d.polygon([(cx, cy - s * .45), (cx + s * .2, cy - s * .12), (cx - s * .2, cy - s * .12)], outline=c, width=lw)
        d.arc((cx - s * .2, cy - s * .3, cx + s * .2, cy + s * .02), 0, 180, fill=c, width=lw)
        for k in range(3):
            yy = cy + s * (.12 + k * .11)
            d.line((cx - s * .4, yy, cx + s * .4, yy), fill=c, width=max(1, lw - 1))
        yy = cy + s * .1 + ((t * 40) % (s * .34))
        d.ellipse((cx - 4, yy - 4, cx + 4, yy + 4), fill=c)
    elif tipo == "tanque":         # tanque de jarabe con aspas
        d.rounded_rectangle((cx - s * .3, cy - s * .4, cx + s * .3, cy + s * .38), 14, outline=c, width=lw)
        d.line((cx, cy - s * .55, cx, cy + s * .15), fill=c, width=lw)
        ang = t * 5
        for k in (-1, 1):
            d.line((cx, cy + s * .15, cx + k * s * .2 * math.cos(ang), cy + s * .15 + s * .06 * math.sin(ang)), fill=c, width=lw)
    elif tipo == "co2":            # carbonatador: burbujas que suben
        d.rounded_rectangle((cx - s * .26, cy - s * .42, cx + s * .26, cy + s * .4), 18, outline=c, width=lw)
        for k in range(6):
            bx = cx - s * .16 + (k % 3) * s * .16
            by = cy + s * .32 - ((t * 45 + k * 13) % (s * .66))
            r = 3 + (k % 2) * 3
            d.ellipse((bx - r, by - r, bx + r, by + r), outline=c, width=2)
    elif tipo == "soplado":        # preforma → botella
        d.rounded_rectangle((cx - s * .4, cy - s * .1, cx - s * .26, cy + s * .3), 6, outline=c, width=lw)
        d.line((cx - s * .2, cy + s * .1, cx - s * .06, cy + s * .1), fill=c, width=lw)
        d.polygon([(cx - s * .1, cy + s * .04), (cx - s * .02, cy + s * .1), (cx - s * .1, cy + s * .16)], fill=c)
        bw = s * (.1 + .04 * abs(math.sin(t * 3)))
        x0 = cx + s * .22
        d.line((x0 - s * .04, cy - s * .4, x0 + s * .04, cy - s * .4), fill=c, width=lw)
        d.polygon([(x0 - s * .04, cy - s * .4), (x0 - bw, cy - s * .15), (x0 - bw, cy + s * .38), (x0 + bw, cy + s * .38),
                   (x0 + bw, cy - s * .15), (x0 + s * .04, cy - s * .4)], outline=c, width=lw)
    elif tipo == "llenadora":      # carrusel rotativo de válvulas
        r = s * .36
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=c, width=lw)
        for k in range(8):
            a2 = t * 1.6 + k * math.pi / 4
            px, py = cx + r * math.cos(a2), cy + r * math.sin(a2)
            d.rectangle((px - 5, py - 9, px + 5, py + 9), outline=c, width=2)
        d.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=c)
    elif tipo == "tapa":           # cabezal que baja sobre la botella
        d.rectangle((cx - s * .1, cy - s * .02, cx + s * .1, cy + s * .42), outline=c, width=lw)
        yy = cy - s * .42 + s * .26 * abs(math.sin(t * 4))
        d.rectangle((cx - s * .18, yy, cx + s * .18, yy + s * .12), outline=c, width=lw)
        d.line((cx, cy - s * .55, cx, yy), fill=c, width=lw)
    elif tipo == "etiqueta":       # botella con banda de etiqueta que gira
        d.polygon([(cx - s * .06, cy - s * .45), (cx - s * .16, cy - s * .2), (cx - s * .16, cy + s * .42),
                   (cx + s * .16, cy + s * .42), (cx + s * .16, cy - s * .2), (cx + s * .06, cy - s * .45)], outline=c, width=lw)
        d.rectangle((cx - s * .16, cy - s * .02, cx + s * .16, cy + s * .2), fill=c)
        xx = cx - s * .16 + ((t * 30) % (s * .32))
        d.line((xx, cy - s * .02, xx, cy + s * .2), fill=AZUL + (a,), width=3)
    elif tipo == "lavadora":       # botellas bajo regaderas
        for k in (-1, 0, 1):
            bx = cx + k * s * .24
            d.rectangle((bx - s * .07, cy, bx + s * .07, cy + s * .4), outline=c, width=lw)
            for j in range(2):
                yy = cy - s * .3 + ((t * 50 + j * 14 + k * 7) % (s * .3))
                d.line((bx, yy, bx, yy + 6), fill=c, width=2)
        d.line((cx - s * .45, cy - s * .38, cx + s * .45, cy - s * .38), fill=c, width=lw)
    elif tipo == "tarima":         # tarima con cajas apiladas
        d.rectangle((cx - s * .42, cy + s * .3, cx + s * .42, cy + s * .38), outline=c, width=lw)
        for fila in range(2):
            for k in range(3 - fila):
                x0 = cx - s * .4 + k * s * .27 + fila * s * .135
                y0 = cy + s * .3 - (fila + 1) * s * .25
                d.rectangle((x0, y0, x0 + s * .25, y0 + s * .23), outline=c, width=lw)
    elif tipo == "botella":
        d.polygon([(cx - s * .06, cy - s * .45), (cx - s * .17, cy - s * .18), (cx - s * .12, cy + s * .05),
                   (cx - s * .17, cy + s * .42), (cx + s * .17, cy + s * .42), (cx + s * .12, cy + s * .05),
                   (cx + s * .17, cy - s * .18), (cx + s * .06, cy - s * .45)], outline=c, width=lw)
    # --- latas (mpm_monster, 29-nov-2026) ---
    elif tipo == "bobina":         # rollo de lámina que se desenrolla
        r = s * .3
        d.ellipse((cx - s * .3 - r, cy - r, cx - s * .3 + r, cy + r), outline=c, width=lw)
        for k in (1, 2):
            rr = r * k / 3
            d.ellipse((cx - s * .3 - rr, cy - rr, cx - s * .3 + rr, cy + rr), outline=c, width=max(1, lw - 2))
        d.line((cx - s * .3, cy + r, cx + s * .45, cy + r), fill=c, width=lw)
        xx = cx - s * .2 + ((t * 40) % (s * .6))
        d.line((xx, cy + r - 8, xx, cy + r + 8), fill=c, width=2)
    elif tipo == "prensa":         # prensa de copas: el pistón baja sobre la lámina y sale un vasito
        yy = cy - s * .42 + s * .18 * abs(math.sin(t * 4))
        d.rectangle((cx - s * .14, yy, cx + s * .14, yy + s * .14), fill=c)
        d.line((cx, cy - s * .55, cx, yy), fill=c, width=lw)
        d.line((cx - s * .45, cy, cx + s * .45, cy), fill=c, width=lw)
        d.arc((cx - s * .16, cy + s * .06, cx + s * .16, cy + s * .36), 0, 180, fill=c, width=lw)
        d.line((cx - s * .16, cy + s * .21, cx - s * .16, cy + s * .1), fill=c, width=lw)
        d.line((cx + s * .16, cy + s * .21, cx + s * .16, cy + s * .1), fill=c, width=lw)
    elif tipo == "estirado":       # copa que crece hacia arriba a través de anillos
        alto = s * (.2 + .5 * abs(math.sin(t * 2)))
        d.rounded_rectangle((cx - s * .12, cy + s * .4 - alto, cx + s * .12, cy + s * .4), 5, outline=c, width=lw)
        for k in range(3):
            yy = cy + s * (.3 - k * .2)
            ww = s * (.2 - k * .02)
            d.line((cx - ww - s * .12, yy, cx - ww, yy), fill=c, width=lw)
            d.line((cx + ww, yy, cx + ww + s * .12, yy), fill=c, width=lw)
    elif tipo == "impresion":      # tambor de tinta que gira junto a la lata
        r = s * .18
        ang = t * 4
        d.ellipse((cx - s * .32 - r, cy - r, cx - s * .32 + r, cy + r), outline=c, width=lw)
        d.line((cx - s * .32, cy, cx - s * .32 + r * math.cos(ang), cy + r * math.sin(ang)), fill=c, width=lw)
        d.rounded_rectangle((cx + s * .02, cy - s * .38, cx + s * .3, cy + s * .38), 6, outline=c, width=lw)
        hh = s * .7 * ((t * .6) % 1)
        d.rectangle((cx + s * .02, cy + s * .38 - hh, cx + s * .3, cy + s * .38), fill=c)
    elif tipo == "cuello":         # la boca de la lata se angosta
        k = .5 + .5 * math.sin(t * 3)
        top = s * (.14 - .05 * k)
        d.polygon([(cx - top, cy - s * .44), (cx - s * .16, cy - s * .26), (cx - s * .16, cy + s * .42), (cx + s * .16, cy + s * .42),
                   (cx + s * .16, cy - s * .26), (cx + top, cy - s * .44)], outline=c, width=lw)
        for sg in (-1, 1):
            d.line((cx + sg * s * .42, cy - s * .32, cx + sg * s * .24, cy - s * .32), fill=c, width=lw)
    elif tipo == "matraz":         # sabor: matraz con burbujas
        d.polygon([(cx - s * .08, cy - s * .44), (cx + s * .08, cy - s * .44), (cx + s * .08, cy - s * .14), (cx + s * .34, cy + s * .38),
                   (cx - s * .34, cy + s * .38), (cx - s * .08, cy - s * .14)], outline=c, width=lw)
        d.line((cx - s * .22, cy + s * .14, cx + s * .22, cy + s * .14), fill=c, width=max(1, lw - 1))
        for k in range(3):
            by = cy + s * .3 - ((t * 35 + k * 11) % (s * .22))
            bx = cx - s * .1 + k * s * .1
            d.ellipse((bx - 4, by - 4, bx + 4, by + 4), outline=c, width=2)
    elif tipo == "laser":          # cabezal que marca un código en la lata
        d.rectangle((cx - s * .42, cy - s * .38, cx - s * .14, cy - s * .2), outline=c, width=lw)
        d.rounded_rectangle((cx + s * .02, cy - s * .38, cx + s * .3, cy + s * .38), 6, outline=c, width=lw)
        yy = cy - s * .1 + ((t * 30) % (s * .36))
        d.line((cx - s * .14, cy - s * .29, cx + s * .02, yy), fill=NARANJA + (a,), width=3)
        for k in range(3):
            d.line((cx + s * .07, cy - s * .1 + k * s * .1, cx + s * .25, cy - s * .1 + k * s * .1), fill=c, width=2)
    elif tipo == "lata":
        d.polygon([(cx - s * .12, cy - s * .44), (cx - s * .17, cy - s * .36), (cx - s * .17, cy + s * .38), (cx - s * .12, cy + s * .44),
                   (cx + s * .12, cy + s * .44), (cx + s * .17, cy + s * .38), (cx + s * .17, cy - s * .36), (cx + s * .12, cy - s * .44)],
                  outline=c, width=lw)
    # --- íconos de «pasos» (mpm_monster, 29-nov-2026: menos texto, más visual) ---
    elif tipo == "corazon":        # corazón que late
        k = 1 + .08 * max(0.0, math.sin(t * 7)) ** 6
        r = s * .17 * k
        d.ellipse((cx - 2 * r, cy - s * .2 - r, cx, cy - s * .2 + r), fill=c)
        d.ellipse((cx, cy - s * .2 - r, cx + 2 * r, cy - s * .2 + r), fill=c)
        d.polygon([(cx - 2 * r + 1, cy - s * .14), (cx + 2 * r - 1, cy - s * .14), (cx, cy + s * .38 * k)], fill=c)
    elif tipo == "ecg":            # electrocardiograma que corre
        pts = []
        for i in range(121):
            u = i / 120
            x = cx - s * .45 + s * .9 * u
            ph = (u * 1.5 - t * .8) % 1
            y = cy
            if .40 < ph < .45:
                y -= s * .38 * (1 - abs(ph - .425) / .025)
            elif .45 <= ph < .48:
                y += s * .14 * (1 - abs(ph - .465) / .015)
            pts.append((x, y))
        d.line(pts, fill=c, width=lw)
    elif tipo == "moneda":         # moneda con $ que gira
        k = .4 + .6 * abs(math.cos(t * 1.2))
        rx = s * .34 * k
        d.ellipse((cx - rx, cy - s * .34, cx + rx, cy + s * .34), outline=c, width=lw)
        if k > .35:
            f = fuente("b", int(s * .42), "Bold")
            _txt(d, (cx, cy), "$", f, col, "mm", a)
    elif tipo == "polvo":          # montoncito de polvo blanco con cuchara
        d.polygon([(cx - s * .38, cy + s * .3), (cx, cy - s * .08), (cx + s * .38, cy + s * .3)], fill=c)
        for k in range(4):
            by = cy - s * .12 - ((t * 25 + k * 9) % (s * .3))
            bx = cx - s * .15 + k * s * .1
            d.ellipse((bx - 3, by - 3, bx + 3, by + 3), fill=c)
    elif tipo == "hoja":           # hoja vegetal (guaraná, ginseng)
        pts = []
        for i in range(25):
            u = i / 24
            pts.append((cx - s * .3 + s * .6 * u, cy + s * .3 - s * .6 * u - s * .22 * math.sin(math.pi * u)))
        for i in range(25):
            u = 1 - i / 24
            pts.append((cx - s * .3 + s * .6 * u, cy + s * .3 - s * .6 * u + s * .22 * math.sin(math.pi * u)))
        d.polygon(pts, outline=c, width=lw)
        d.line((cx - s * .4, cy + s * .4, cx + s * .22, cy - s * .22), fill=c, width=max(1, lw - 1))
    elif tipo == "nino":           # silueta de niño
        d.ellipse((cx - s * .1, cy - s * .42, cx + s * .1, cy - s * .22), fill=c)
        d.rounded_rectangle((cx - s * .13, cy - s * .18, cx + s * .13, cy + s * .14), 6, fill=c)
        d.line((cx - s * .07, cy + s * .14, cx - s * .07, cy + s * .4), fill=c, width=lw + 2)
        d.line((cx + s * .07, cy + s * .14, cx + s * .07, cy + s * .4), fill=c, width=lw + 2)
    elif tipo == "copa":           # copa de alcohol
        d.polygon([(cx - s * .24, cy - s * .4), (cx + s * .24, cy - s * .4), (cx, cy - s * .02)], outline=c, width=lw)
        d.line((cx, cy - s * .02, cx, cy + s * .32), fill=c, width=lw)
        d.line((cx - s * .18, cy + s * .34, cx + s * .18, cy + s * .34), fill=c, width=lw)
    elif tipo == "presion":        # manómetro con aguja que sube
        d.arc((cx - s * .36, cy - s * .3, cx + s * .36, cy + s * .42), 180, 360, fill=c, width=lw)
        ang = math.pi * (1 - .15 - .7 * (.5 + .5 * math.sin(t * 1.6)))
        d.line((cx, cy + s * .06, cx + s * .3 * math.cos(ang), cy + s * .06 - s * .3 * math.sin(ang)), fill=c, width=lw)
        d.ellipse((cx - 5, cy + s * .06 - 5, cx + 5, cy + s * .06 + 5), fill=c)
    # --- café soluble (mpm_nescafe, 30-nov-2026) ---
    elif tipo == "grano":          # grano de café con su surco, que se mece
        ang = math.sin(t * 2) * .25
        rx, ry = s * .22, s * .32
        pts = [(cx + rx * math.cos(u) * math.cos(ang) - ry * math.sin(u) * math.sin(ang),
                cy + rx * math.cos(u) * math.sin(ang) + ry * math.sin(u) * math.cos(ang)) for u in np.linspace(0, 2 * math.pi, 40)]
        d.polygon(pts, outline=c, width=lw)
        surco = [(cx + s * .05 * math.sin(v * 3) * math.cos(ang) - v * ry * .85 * math.sin(ang),
                  cy + s * .05 * math.sin(v * 3) * math.sin(ang) + v * ry * .85 * math.cos(ang)) for v in np.linspace(-1, 1, 16)]
        d.line(surco, fill=c, width=max(1, lw - 1))
    elif tipo == "tostador":       # tambor horizontal con flama debajo
        d.rounded_rectangle((cx - s * .36, cy - s * .26, cx + s * .36, cy + s * .14), 16, outline=c, width=lw)
        ang = t * 3
        for k in range(3):
            xx = cx - s * .24 + ((ang * 12 + k * s * .24) % (s * .48))
            d.ellipse((xx - 5, cy - s * .08 - 5, xx + 5, cy - s * .08 + 5), fill=c)
        for k in range(3):
            fx_ = cx - s * .18 + k * s * .18
            h = s * (.12 + .05 * math.sin(t * 9 + k * 2))
            d.polygon([(fx_ - s * .06, cy + s * .4), (fx_, cy + s * .4 - h - s * .1), (fx_ + s * .06, cy + s * .4)], outline=c, width=max(1, lw - 1))
    elif tipo == "columna":        # columnas de extracción: agua caliente que baja por el café molido
        for k in (-1, 1):
            x0 = cx + k * s * .17
            d.rounded_rectangle((x0 - s * .12, cy - s * .44, x0 + s * .12, cy + s * .4), 10, outline=c, width=lw)
            nivel = cy - s * .3 + ((t * 30 + (k + 1) * 20) % (s * .6))
            d.line((x0 - s * .08, nivel, x0 + s * .08, nivel), fill=c, width=max(1, lw - 1))
        d.line((cx - s * .17, cy - s * .52, cx + s * .17, cy - s * .52), fill=c, width=lw)
    elif tipo == "evaporador":     # concentrado: vapor que sale arriba
        d.rounded_rectangle((cx - s * .28, cy - s * .2, cx + s * .28, cy + s * .4), 18, outline=c, width=lw)
        for k in range(3):
            x0 = cx - s * .14 + k * s * .14
            ph = (t * 1.2 + k * .33) % 1
            y0 = cy - s * .24 - ph * s * .3
            d.arc((x0 - s * .06, y0 - s * .06, x0 + s * .06, y0 + s * .06), 90, 270, fill=col + (int(a * (1 - ph)),), width=max(1, lw - 1))
    elif tipo == "aspersion":      # torre de secado por aspersión: cono que rocía, polvo que cae
        d.polygon([(cx - s * .26, cy - s * .44), (cx + s * .26, cy - s * .44), (cx + s * .26, cy + s * .1), (cx, cy + s * .44),
                   (cx - s * .26, cy + s * .1)], outline=c, width=lw)
        for k in range(8):
            ph = (t * .9 + k / 8) % 1
            xx = cx + (k - 3.5) * s * .05 * ph * 1.6
            yy = cy - s * .36 + ph * s * .6
            d.ellipse((xx - 2.5, yy - 2.5, xx + 2.5, yy + 2.5), fill=col + (int(a * (1 - ph * .5)),))
    elif tipo == "frio":           # liofilizado: copo de nieve que gira
        ang = t * 1.2
        for k in range(6):
            a2 = ang + k * math.pi / 3
            x1, y1 = cx + s * .34 * math.cos(a2), cy + s * .34 * math.sin(a2)
            d.line((cx, cy, x1, y1), fill=c, width=lw)
            for q in (-1, 1):
                xm, ym = cx + s * .2 * math.cos(a2), cy + s * .2 * math.sin(a2)
                d.line((xm, ym, xm + s * .1 * math.cos(a2 + q * .7), ym + s * .1 * math.sin(a2 + q * .7)), fill=c, width=max(1, lw - 1))
    elif tipo == "frasco":         # frasco con tapa y etiqueta
        d.rounded_rectangle((cx - s * .22, cy - s * .26, cx + s * .22, cy + s * .42), 12, outline=c, width=lw)
        d.rectangle((cx - s * .17, cy - s * .4, cx + s * .17, cy - s * .27), outline=c, width=lw)
        d.rectangle((cx - s * .22, cy - s * .02, cx + s * .22, cy + s * .2), outline=c, width=max(1, lw - 1))
    # ---- bombón de avellana (mpm_ferrero, 10-dic-2026)
    elif tipo == "avellana":       # avellana con su copete; criba que la mide (rebota)
        yy = cy + s * .04 - abs(math.sin(t * 4)) * s * .08
        d.ellipse((cx - s * .22, yy - s * .2, cx + s * .22, yy + s * .26), outline=c, width=lw)
        d.polygon([(cx - s * .12, yy - s * .16), (cx, yy - s * .36), (cx + s * .12, yy - s * .16)], outline=c, width=lw)
        d.line((cx - s * .4, cy + s * .38, cx + s * .4, cy + s * .38), fill=c, width=lw)
        for k in range(5):
            xx = cx - s * .32 + k * s * .16
            d.line((xx, cy + s * .34, xx, cy + s * .42), fill=c, width=max(1, lw - 1))
    elif tipo == "oblea":          # hoja con medias esferas (caja de huevos) vista de lado
        d.line((cx - s * .42, cy - s * .06, cx + s * .42, cy - s * .06), fill=c, width=lw)
        for k in range(4):
            x0 = cx - s * .40 + k * s * .21
            d.arc((x0, cy - s * .22, x0 + s * .18, cy + s * .12), 0, 180, fill=c, width=lw)
        for k in range(4):
            x0 = cx - s * .40 + k * s * .21 + s * .09
            ph = (t * 1.5 + k * .25) % 1
            d.ellipse((x0 - 4, cy - s * .32 - ph * 6, x0 + 4, cy - s * .24 - ph * 6), fill=col + (int(a * .8),))
    elif tipo == "cierre":         # dos medias esferas que se juntan
        g = s * .1 * (1 + math.sin(t * 3)) / 2
        d.arc((cx - s * .24, cy - s * .24 - g, cx + s * .24, cy + s * .24 - g), 180, 360, fill=c, width=lw)
        d.arc((cx - s * .24, cy - s * .24 + g, cx + s * .24, cy + s * .24 + g), 0, 180, fill=c, width=lw)
        d.line((cx - s * .42, cy - g, cx - s * .24, cy - g), fill=c, width=lw)
        d.line((cx + s * .24, cy + g, cx + s * .42, cy + g), fill=c, width=lw)
    elif tipo == "cortina":        # bola bajo una cortina de chocolate que cae
        d.rectangle((cx - s * .36, cy - s * .44, cx + s * .36, cy - s * .32), outline=c, width=lw)
        for k in range(6):
            xx = cx - s * .28 + k * s * .112
            ph = (t * 1.4 + k * .17) % 1
            d.line((xx, cy - s * .3, xx, cy - s * .3 + s * .3 * (.5 + .5 * ph)), fill=c, width=max(1, lw - 1))
        d.ellipse((cx - s * .17, cy + s * .04, cx + s * .17, cy + s * .38), outline=c, width=lw)
    elif tipo == "dorado":         # papel que envuelve una bola: cuadrado que gira y se cierra en copete
        k = (1 + math.sin(t * 2)) / 2
        d.ellipse((cx - s * .22, cy - s * .12, cx + s * .22, cy + s * .32), outline=c, width=lw)
        for q in (-1, 1):
            d.line((cx + q * s * .22, cy + s * .1, cx + q * s * (.3 - .2 * k), cy - s * (.12 + .18 * k)), fill=c, width=lw)
        d.polygon([(cx - s * .1, cy - s * .14), (cx, cy - s * .38), (cx + s * .1, cy - s * .14)], outline=c, width=lw)
    # ---- íconos de «lo que se sabe» (mpm_ferrero, 10-dic-2026)
    elif tipo == "camara":         # cámara de fotos con flash que parpadea
        d.rounded_rectangle((cx - s * .4, cy - s * .2, cx + s * .4, cy + s * .3), 8, outline=c, width=lw)
        d.rectangle((cx - s * .14, cy - s * .3, cx + s * .1, cy - s * .2), outline=c, width=lw)
        d.ellipse((cx - s * .16, cy - s * .1, cx + s * .16, cy + s * .22), outline=c, width=lw)
        if (t * 1.2) % 1 < .15:
            d.ellipse((cx + s * .24, cy - s * .16, cx + s * .34, cy - s * .06), fill=c)
    elif tipo == "celular":        # teléfono con pantalla que se enciende
        d.rounded_rectangle((cx - s * .2, cy - s * .4, cx + s * .2, cy + s * .4), 10, outline=c, width=lw)
        k = (1 + math.sin(t * 3)) / 2
        d.rectangle((cx - s * .13, cy - s * .3, cx + s * .13, cy + s * .24), fill=col + (int(a * (.15 + .35 * k)),))
        d.ellipse((cx - 3, cy + s * .3, cx + 3, cy + s * .3 + 6), fill=c)
    elif tipo == "libreta":        # libreta de espiral con renglones que se escriben
        d.rectangle((cx - s * .28, cy - s * .38, cx + s * .28, cy + s * .4), outline=c, width=lw)
        for k in range(5):
            yy = cy - s * .38 + k * s * .18 + s * .06
            d.arc((cx - s * .36, yy - 5, cx - s * .2, yy + 5), 90, 270, fill=c, width=max(1, lw - 1))
        lleno = (t * .6) % 1
        for k in range(4):
            yy = cy - s * .2 + k * s * .15
            d.line((cx - s * .16, yy, cx - s * .16 + s * .36 * min(1, max(0, lleno * 4 - k)), yy), fill=c, width=max(1, lw - 1))
    elif tipo == "patente":        # hoja de patente con dibujo técnico y sello
        d.rectangle((cx - s * .3, cy - s * .4, cx + s * .3, cy + s * .4), outline=c, width=lw)
        d.arc((cx - s * .18, cy - s * .3, cx + s * .06, cy - s * .06), 0, 360, fill=c, width=max(1, lw - 1))
        d.line((cx + s * .06, cy - s * .18, cx + s * .2, cy - s * .18), fill=c, width=max(1, lw - 1))
        for k in range(3):
            d.line((cx - s * .2, cy + s * .02 + k * s * .1, cx + s * .2, cy + s * .02 + k * s * .1), fill=c, width=max(1, lw - 1))
        g = s * (.1 + .02 * math.sin(t * 3))
        d.ellipse((cx + s * .12 - g, cy + s * .28 - g, cx + s * .12 + g, cy + s * .28 + g), outline=c, width=lw)
    elif tipo == "personas":       # tres siluetas (plantilla de empleados)
        for k, q in enumerate((-1, 0, 1)):
            xx, yy = cx + q * s * .26, cy + (0 if q == 0 else s * .06) - abs(math.sin(t * 3 + k)) * 3
            d.ellipse((xx - s * .09, yy - s * .3, xx + s * .09, yy - s * .12), outline=c, width=lw)
            d.arc((xx - s * .15, yy - s * .08, xx + s * .15, yy + s * .4), 180, 360, fill=c, width=lw)
    elif tipo == "planta":         # fábrica de dientes de sierra con chimenea que humea
        d.rectangle((cx - s * .42, cy - s * .04, cx + s * .42, cy + s * .36), outline=c, width=lw)
        for k in range(3):
            x0 = cx - s * .42 + k * s * .28
            d.line((x0, cy - s * .04, x0 + s * .14, cy - s * .22, x0 + s * .14, cy - s * .04), fill=c, width=lw)
        d.rectangle((cx + s * .26, cy - s * .4, cx + s * .36, cy - s * .04), outline=c, width=lw)
        ph = (t * .8) % 1
        r = s * (.04 + .06 * ph)
        d.ellipse((cx + s * .31 - r, cy - s * .48 - ph * s * .14 - r, cx + s * .31 + r, cy - s * .48 - ph * s * .14 + r),
                  outline=col + (int(a * (1 - ph)),), width=max(1, lw - 1))
    # ---- pasta de dientes (mpm_colgate, 18-dic-2026)
    elif tipo == "bascula":        # báscula con plato que baja y aguja que sube
        k = (1 + math.sin(t * 2.2)) / 2
        yy = cy - s * .26 + k * s * .05
        d.line((cx - s * .3, yy, cx + s * .3, yy), fill=c, width=lw)
        d.line((cx, yy, cx, cy + s * .04), fill=c, width=lw)
        d.rectangle((cx - s * .36, cy + s * .04, cx + s * .36, cy + s * .4), outline=c, width=lw)
        a2 = math.pi * (1.15 + .5 * k)
        d.line((cx, cy + s * .3, cx + s * .2 * math.cos(a2), cy + s * .3 + s * .2 * math.sin(a2)), fill=c, width=max(1, lw - 1))
    elif tipo == "vacio":          # tanque mezclador con aspas y burbujas que SALEN por arriba (vacío)
        d.rounded_rectangle((cx - s * .3, cy - s * .26, cx + s * .3, cy + s * .4), 14, outline=c, width=lw)
        d.line((cx, cy - s * .42, cx, cy + s * .2), fill=c, width=lw)
        g = t * 3
        for q in (0, math.pi):
            d.line((cx, cy + s * .14, cx + s * .2 * math.cos(g + q), cy + s * .14 + s * .05 * math.sin(g + q)), fill=c, width=lw)
        for k in range(3):
            ph = (t * .9 + k / 3) % 1
            xx = cx + (k - 1) * s * .12
            r = s * .035
            yy = cy - s * .1 - ph * s * .44
            d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=col + (int(a * (1 - ph)),), width=max(1, lw - 1))
    elif tipo == "tubo":           # tubo de pasta: cuerpo, hombro y tapa
        d.polygon([(cx - s * .2, cy - s * .18), (cx + s * .2, cy - s * .18), (cx + s * .2, cy + s * .26), (cx + s * .24, cy + s * .4),
                   (cx - s * .24, cy + s * .4), (cx - s * .2, cy + s * .26)], outline=c, width=lw)
        d.polygon([(cx - s * .2, cy - s * .18), (cx - s * .07, cy - s * .3), (cx + s * .07, cy - s * .3), (cx + s * .2, cy - s * .18)], outline=c, width=lw)
        d.rectangle((cx - s * .08, cy - s * .42, cx + s * .08, cy - s * .3), outline=c, width=lw)
        k = (t * .8) % 1
        d.line((cx - s * .14, cy + s * (.2 - .3 * k), cx + s * .14, cy + s * (.2 - .3 * k)), fill=col + (int(a * .6),), width=max(1, lw - 1))
    elif tipo == "cuadrito":       # el cuadrito de color del tubo y el ojo eléctrico que lo lee (destella)
        d.rectangle((cx - s * .36, cy - s * .1, cx + s * .36, cy + s * .34), outline=c, width=lw)
        d.rectangle((cx + s * .2, cy + s * .2, cx + s * .32, cy + s * .3), fill=c)
        d.ellipse((cx - s * .1, cy - s * .42, cx + s * .1, cy - s * .26), outline=c, width=lw)
        if (t * 1.4) % 1 < .5:
            d.line((cx, cy - s * .26, cx + s * .26, cy + s * .22), fill=col + (int(a * .8),), width=max(1, lw - 1))
    elif tipo == "sellado":        # dos mordazas calientes que aprietan la cola del tubo
        g = s * .08 * (1 + math.sin(t * 3)) / 2
        d.rectangle((cx - s * .16, cy - s * .4, cx + s * .16, cy + s * .1), outline=c, width=lw)
        for q in (-1, 1):
            x0 = cx + q * (s * .2 + g)
            d.rectangle((min(x0, x0 + q * s * .16), cy + s * .06, max(x0, x0 + q * s * .16), cy + s * .3), outline=c, width=lw)
        for k in range(3):
            yy = cy + s * .14 + k * s * .06
            d.line((cx - s * .16, yy, cx + s * .16, yy), fill=c, width=max(1, lw - 1))
    else:                          # máquina genérica
        d.rectangle((cx - s * .38, cy - s * .3, cx + s * .38, cy + s * .3), outline=c, width=lw)
        d.line((cx - s * .38, cy, cx + s * .38, cy), fill=c, width=lw)


def plano(estaciones, activa=None, titulo="LÍNEA DE PRODUCCIÓN", sub=None, w=1920, h=1080, pieza="bolsa"):
    """Plano de la línea a pantalla completa. estaciones = [(nombre, icono)] (íconos: silo olla molino laminadora corte
    enrollado freidora tambor bolsa caja ojo camion · embotelladora: agua tanque co2 soplado llenadora tapa etiqueta lavadora
    tarima botella). `pieza` = lo que viaja por la banda: "bolsa" (rectángulo) o "botella". `activa` = índice que se enciende (la pieza viaja hasta ahí);
    None = recorrido completo de la primera a la última con las marcas de la voz (una marca por estación).
    Las estaciones van en dos filas (serpentina) si son más de 6."""
    n = len(estaciones)
    filas = 1 if n <= 6 else 2
    por_fila = math.ceil(n / filas)
    mx, top = 150, 330 if filas == 2 else 470
    paso = (w - 2 * mx) / max(1, por_fila - 1)
    alto_fila = 380
    pos = []
    for i in range(n):
        fi, k = divmod(i, por_fila)
        x = mx + (k if fi % 2 == 0 else por_fila - 1 - k) * paso
        pos.append((x, top + fi * alto_fila))
    ftit = fuente("b", 64, "Bold Condensed")
    fsub = fuente("b", 30, "Light Condensed")
    fnum = fuente("mb", 24)
    fest = [ajustar(e[0].upper(), "b", 30, paso * .92 if n > 1 else 400, peso="SemiBold Condensed") for e in estaciones]

    # fondo: papel de plano azul con rejilla (se cachea)
    fondo = Image.new("RGBA", (w, h), AZUL + (255,))
    d0 = ImageDraw.Draw(fondo)
    for x in range(0, w, 40):
        d0.line((x, 0, x, h), fill=(40, 80, 112, 255 if x % 200 == 0 else 120), width=1)
    for y in range(0, h, 40):
        d0.line((0, y, w, y), fill=(40, 80, 112, 255 if y % 200 == 0 else 120), width=1)
    d0.rectangle((24, 24, w - 24, h - 24), outline=CIAN + (160,), width=3)
    d0.rectangle((w - 520, h - 130, w - 24, h - 24), outline=CIAN + (160,), width=2)
    _txt(d0, (w - 500, h - 100), "MIL POR MINUTO · PLANO DE LÍNEA", fuente("mb", 22), CIAN, "lm", 200)
    _txt(d0, (w - 500, h - 60), "ESCALA: NINGUNA · DIBUJO DIDÁCTICO", fuente("m", 20), CIAN, "lm", 160)
    vig = Image.new("L", (w, h), 0)
    ImageDraw.Draw(vig).ellipse((-w * .2, -h * .3, w * 1.2, h * 1.3), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(160))
    sombra = Image.new("RGBA", (w, h), (0, 8, 18, 255))
    fondo = Image.composite(fondo, sombra, vig)

    def fn(dt, dur, marcas):
        im = fondo.copy()
        d = ImageDraw.Draw(im)
        ap = _eo(dt / .6)
        _txt(d, (80, 110), titulo.upper(), ftit, BLANCO, "lm", 255 * ap, track=2)
        if sub:
            _txt(d, (82, 170), sub, fsub, CIAN, "lm", 230 * _eo((dt - .3) / .4))
        # hasta dónde llega la pieza
        if activa is None:
            if marcas:
                llegado = sum(1 for m in marcas if dt >= m) - 1
            else:
                llegado = int(min(n - 1, dt / max(.1, dur * .85) * n))
            objetivo = max(0, llegado)
            t_ult = marcas[objetivo] if marcas and objetivo < len(marcas) else 0
        else:
            objetivo = activa
            t_ult = .5
        # banda (tramos entre estaciones), se dibuja de golpe con la entrada
        dibujo = _eo((dt - .1) / .9)
        tramos = n - 1
        for i in range(tramos):
            if i / max(1, tramos) > dibujo:
                break
            (x0, y0), (x1, y1) = pos[i], pos[i + 1]
            hecho = i < objetivo
            col = NARANJA if hecho else CIAN
            if abs(y0 - y1) < 1:
                d.line((x0, y0 + 95, x1, y1 + 95), fill=col + (230,), width=6)
                for xx in np.arange(min(x0, x1), max(x0, x1), 28):
                    off = (dt * 60) % 28
                    d.line((xx + off, y0 + 89, xx + off, y0 + 101), fill=col + (140,), width=2)
            else:                                   # bajada de la serpentina
                xx = x0
                d.line((xx, y0 + 95, xx + (60 if xx > w / 2 else -60), y0 + 95), fill=col + (230,), width=6)
                xb = xx + (60 if xx > w / 2 else -60)
                d.line((xb, y0 + 95, xb, y1 + 95), fill=col + (230,), width=6)
                d.line((xb, y1 + 95, x1, y1 + 95), fill=col + (230,), width=6)
        # estaciones
        for i, ((nom, ico), (x, y)) in enumerate(zip(estaciones, pos)):
            ai = 255 * _eo((dt - .15 - i * .06) / .4)
            on = i == objetivo
            pasado = i < objetivo
            col = NARANJA if on else (AMARILLO if pasado else CIAN)
            bw = 96
            if on:
                pul = 1 + .05 * math.sin(dt * 6)
                for k in range(3, 0, -1):
                    rr = bw * pul + k * 10
                    d.rounded_rectangle((x - rr, y - rr, x + rr, y + rr), 18, outline=NARANJA + (int(ai * .12 * k),), width=3)
            d.rounded_rectangle((x - bw, y - bw, x + bw, y + bw), 14, fill=(8, 22, 38, int(ai * .85)),
                                outline=col + (int(ai),), width=4 if on else 2)
            _icono(d, ico, x, y - 10, 120, col, int(ai), dt if (on or activa is None) else 0)
            _txt(d, (x - bw + 12, y - bw + 18), f"{i + 1:02d}", fnum, col, "lm", ai)
            _txt(d, (x, y + bw + 34), nom.upper(), fest[i], BLANCO if (on or pasado) else HUESO, "mm", ai, track=1)
        # la pieza que viaja (una bolsa naranja) hasta la estación objetivo
        if objetivo >= 0:
            k = _eo((dt - t_ult) / .8) if activa is None else _eo((dt - .4) / 1.4)
            if activa is None:
                desde_i = max(0, objetivo - 1)
            else:
                desde_i = 0
            xs = np.array([p[0] for p in pos[desde_i:objetivo + 1]] or [pos[0][0]])
            ys = np.array([p[1] for p in pos[desde_i:objetivo + 1]] or [pos[0][1]])
            if len(xs) > 1:
                L = np.r_[0, np.cumsum(np.hypot(np.diff(xs), np.diff(ys)))]
                s_ = k * L[-1]
                j = min(len(L) - 2, int(np.searchsorted(L, s_, side="right") - 1))
                u = (s_ - L[j]) / max(1e-6, L[j + 1] - L[j])
                px, py = xs[j] + (xs[j + 1] - xs[j]) * u, ys[j] + (ys[j + 1] - ys[j]) * u
            else:
                px, py = xs[0], ys[0]
            py += 95 - 22
            if pieza == "lata":
                py -= 6
                d.rounded_rectangle((px - 13, py - 28, px + 13, py + 28), 5, fill=(20, 20, 24, 255), outline=BLANCO + (255,), width=2)
                d.rectangle((px - 12, py - 6, px + 12, py + 8), fill=(110, 230, 40, 255))
            elif pieza == "frasco":      # mpm_nescafe: frasco de café soluble (tapa roja, etiqueta)
                py -= 6
                d.rounded_rectangle((px - 14, py - 20, px + 14, py + 28), 5, fill=(58, 34, 20, 255), outline=BLANCO + (255,), width=2)
                d.rectangle((px - 12, py - 30, px + 12, py - 20), fill=(200, 30, 36, 255), outline=BLANCO + (255,))
                d.rectangle((px - 13, py - 6, px + 13, py + 12), fill=HUESO + (255,) if "HUESO" in globals() else (214, 210, 196, 255))
            elif pieza == "bombon":      # mpm_ferrero: bombón dorado sobre su capacillo café
                py -= 4
                d.polygon([(px - 17, py + 6), (px + 17, py + 6), (px + 13, py + 22), (px - 13, py + 22)], fill=(92, 50, 26, 255))
                d.ellipse((px - 17, py - 24, px + 17, py + 10), fill=(236, 178, 52, 255), outline=BLANCO + (255,), width=2)
                d.ellipse((px - 8, py - 18, px - 1, py - 11), fill=(255, 236, 160, 255))
            elif pieza == "tubo":        # mpm_colgate: tubo blanco con banda roja, tapa al frente
                py -= 4
                d.polygon([(px - 26, py - 11), (px + 14, py - 11), (px + 22, py - 5), (px + 22, py + 5), (px + 14, py + 11),
                           (px - 26, py + 11)], fill=(236, 236, 240, 255), outline=BLANCO + (255,))
                d.rectangle((px - 26, py - 11, px - 8, py + 11), fill=(210, 30, 40, 255))
                d.rectangle((px + 22, py - 6, px + 30, py + 6), fill=(240, 240, 244, 255), outline=(150, 150, 160, 255))
            elif pieza == "grano":       # costal de grano verde
                d.rounded_rectangle((px - 16, py - 20, px + 16, py + 22), 9, fill=(150, 120, 80, 255), outline=BLANCO + (255,), width=2)
            elif pieza == "botella":
                py -= 8
                d.polygon([(px - 5, py - 30), (px - 13, py - 12), (px - 10, py), (px - 13, py + 28), (px + 13, py + 28),
                           (px + 10, py), (px + 13, py - 12), (px + 5, py - 30)], fill=NARANJA + (255,), outline=BLANCO + (255,))
                d.rectangle((px - 6, py - 36, px + 6, py - 30), fill=BLANCO + (255,))
            else:
                d.rounded_rectangle((px - 16, py - 20, px + 16, py + 20), 5, fill=NARANJA + (255,), outline=BLANCO + (255,), width=2)
        return _bgra(im, min(_eo(dt / .35), max(0.0, (dur - dt) / .35)))
    return fn


# ------------------------------------------------------------------ tarjeta de estación
def estacion(num, total, nombre, porque=None, w=980):
    fc = fuente("mb", 26)
    fnom = ajustar(nombre.upper(), "b", 92, w - 80)
    fp = ajustar(porque, "b", 34, w - 80, peso="Light Condensed") if porque else None
    h = 230 if porque else 176

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.72)
        d = ImageDraw.Draw(im)
        _franjas(d, M + 2, M + h - 18, M + w - 2, M + h - 2, 230, paso=16, off=int(dt * 40))
        cab = f"ESTACIÓN {num:02d} / {total:02d}"
        _txt(d, (M + 36, M + 40), cab[:int(max(0, dt * 50))], fc, NARANJA, "lm", 255, track=3)
        k = _eo((dt - .15) / .35)
        _txt(d, (M + 34 - 40 * (1 - k), M + 108), nombre.upper(), fnom, BLANCO, "lm", 255 * k, track=1)
        if fp:
            _txt(d, (M + 36, M + 176), porque, fp, HUESO, "lm", 235 * _eo((dt - .5) / .4))
        return _entrada(im, dt, dur)
    return fn


# ------------------------------------------------------------------ cifra gigante
def cifra(valor, prefijo="", unidad="", titulo="", decimales=0, desde=0, color=AMARILLO, w=1500, h=420, texto=None):
    """Cifra ENORME amarilla con contorno grueso que rueda hasta `valor`; `texto` fija la cadena final (p. ej. «1,100 MILLONES»)
    y entonces rueda solo la parte numérica de `valor`. Sin panel: va directo sobre el clip (con sombra)."""
    ft = fuente("b", 46, "SemiBold Condensed")
    if titulo:                                  # el título se mide CON el espaciado (track=2) y se achica si no cabe (29-nov-2026)
        tam = 46
        while tam > 26 and _D.textlength(titulo.upper(), font=ft) + 2 * len(titulo) + 60 > w - 20:
            tam -= 2
            ft = fuente("b", tam, "SemiBold Condensed")

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        k = _eo((dt - .1) / 1.1)
        v = desde + (valor - desde) * k
        s = prefijo + _num(v, decimales) + (" " + unidad if unidad else "")
        if texto and k >= 1:
            s = texto
        f = ajustar(s, "b", 230, w - 60)
        sc = _reb((dt) / .5)
        sombra = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ds = ImageDraw.Draw(sombra)
        _txt(ds, (w / 2 + 8, h * .58 + 10), s, f, (0, 0, 0), "mm", 200, stroke=14, stroke_color=(0, 0, 0))
        im.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(10)))
        _txt(d, (w / 2, h * .58), s, f, color, "mm", 255, stroke=12, stroke_color=ACERO)
        if titulo:
            ka = _eo((dt - .25) / .3)
            tw = d.textlength(titulo.upper(), font=ft) + 2 * len(titulo) + 60
            d.rectangle((w / 2 - tw / 2, 12, w / 2 + tw / 2, 78), fill=NARANJA + (int(240 * ka),))
            _txt(d, (w / 2, 45), titulo.upper(), ft, ACERO, "mm", 255 * ka, track=2)
        if abs(sc - 1) > .01:
            W, H = im.size
            p = im.resize((max(1, int(W * sc)), max(1, int(H * sc))), Image.BICUBIC)
            out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            out.alpha_composite(p.crop((max(0, (p.width - W) // 2), max(0, (p.height - H) // 2),
                                        max(0, (p.width - W) // 2) + min(W, p.width), max(0, (p.height - H) // 2) + min(H, p.height))),
                                (max(0, (W - p.width) // 2), max(0, (H - p.height) // 2)))
            im = out
        return _bgra(im, min(_eo(dt / .2), max(0.0, (dur - dt) / .3)))
    return fn


# ------------------------------------------------------------------ la cuenta en voz alta
def cuenta(filas, resultado, titulo="LA CUENTA", w=900):
    """filas = ["3,600 MILLONES AL AÑO", "÷ 365 DÍAS"]; resultado = "≈ 9.8 MILLONES AL DÍA". Una fila por marca,
    el resultado en la última marca (o al 70 %)."""
    fc = fuente("mb", 28)
    resultado = resultado.replace("≈", "~")          # Bahnschrift no trae ≈
    ff = [ajustar(s, "mb", 54, w - 100) for s in filas]
    fr = ajustar(resultado, "b", 76, w - 80)
    h = 120 + 78 * len(filas) + 120

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.74)
        d = ImageDraw.Draw(im)
        _txt(d, (M + 40, M + 50), titulo.upper(), fc, NARANJA, "lm", 255, track=3)
        for i, s in enumerate(filas):
            t0 = marcas[i] if i < len(marcas) else .3 + i * .6
            k = _eo((dt - t0) / .3)
            _txt(d, (M + w - 50 + 30 * (1 - k), M + 130 + 78 * i), s, ff[i], BLANCO, "rm", 255 * k)
        yl = M + 120 + 78 * len(filas) + 4
        t1 = marcas[len(filas)] if len(marcas) > len(filas) else max(.3 + len(filas) * .6, dur * .6)
        kl = _eo((dt - t1 + .2) / .3)
        d.line((M + w - 50 - (w - 100) * kl, yl, M + w - 50, yl), fill=AMARILLO + (255,), width=4)
        k = _reb((dt - t1) / .45)
        _txt(d, (M + w - 50, yl + 62), resultado, fr, AMARILLO, "rm", 255 * min(1, max(0, (dt - t1) / .15)))
        return _entrada(im, dt, dur, desde="der")
    return fn


# ------------------------------------------------------------------ pasos con íconos animados (reemplaza a cuenta)
def pasos(items, titulo=None, s=120, w_item=190):
    """MENOS TEXTO (usuario 25-nov-2026): fila COMPACTA de íconos animados, uno por marca de la voz, con rótulo de 1-2
    palabras. items = [("bobina", "Bobina"), ("corazon", "Presión", "x")] — tercer valor «x» = tachado (NO / prohibido).
    Va contra un borde (y≈.85), nunca al centro."""
    n = len(items)
    w = w_item * n + 40
    h = s + 96 + (44 if titulo else 0)
    fr = fuente("b", 30, "SemiBold Condensed")
    ft = fuente("b", 26, "Bold Condensed")

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, M=24, alfa=.58)
        d = ImageDraw.Draw(im)
        y0 = M + (44 if titulo else 0)
        if titulo:
            _txt(d, (M + 26, M + 30), titulo.upper(), ft, NARANJA, "lm", 255, track=2)
        for i, it in enumerate(items):
            t0 = marcas[i] if i < len(marcas) else .25 + i * .55
            k = _eo((dt - t0) / .3)
            if k <= 0:
                continue
            cx = M + 20 + w_item * (i + .5)
            cy = y0 + 18 + s / 2
            activo = i == max([j for j in range(n) if (marcas[j] if j < len(marcas) else .25 + j * .55) <= dt] or [0])
            col = AMARILLO if activo else BLANCO
            _icono(d, it[0], cx, cy + 14 * (1 - _reb((dt - t0) / .4)), s * (.8 + .2 * k), col, int(255 * k), dt - t0)
            if len(it) > 2 and it[2] == "x":
                kx = _eo((dt - t0 - .35) / .25)
                if kx > 0:
                    r = s * .46
                    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=ROJO + (int(255 * kx),), width=7)
                    d.line((cx - r * .7, cy + r * .7, cx + r * .7, cy - r * .7), fill=ROJO + (int(255 * kx),), width=7)
            _txt(d, (cx, y0 + s + 52), it[1], fr, col, "mm", 255 * k, stroke=3)
            if i < n - 1:
                t1 = marcas[i + 1] if i + 1 < len(marcas) else .25 + (i + 1) * .55
                kf = _eo((dt - t1 + .25) / .3)
                if kf > 0:
                    xa = cx + w_item * .36
                    d.line((xa, cy, xa + w_item * .28 * kf, cy), fill=NARANJA + (255,), width=4)
        return _entrada(im, dt, dur, desde="izq")
    return fn


# ------------------------------------------------------------------ cinta con palabra clave
def etiqueta(texto, sub=None, giro=-3.0):
    f = fuente("b", 96, "Bold Condensed")      # 96 y centro en y=108: el acento de la mayúscula ya no cae en la franja (29-nov-2026)
    fs = fuente("b", 34, "SemiBold Condensed")
    tw = _D.textlength(texto.upper(), font=f) + 120
    W, H = int(tw + 80), 260 if sub else 210

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        k = _eo(dt / .3)
        x1 = 40 + (tw) * k
        d.rectangle((40, 30, x1, 170), fill=AMARILLO + (255,))
        _franjas(d, 40, 30, x1, 46, 255, paso=12)
        _franjas(d, 40, 154, x1, 170, 255, paso=12)
        _txt(d, (40 + tw / 2, 108), texto.upper(), f, ACERO, "mm", 255 * _eo((dt - .15) / .2), track=3)
        if sub:
            _txt(d, (40 + tw / 2, 212), sub, fs, BLANCO, "mm", 255 * _eo((dt - .3) / .3), stroke=4)
        im = im.rotate(giro, Image.BICUBIC, expand=False)
        return _bgra(im, min(1.0, max(0.0, (dur - dt) / .3)))
    return fn


# ------------------------------------------------------------------ trivia
def trivia(pregunta, opciones, correcta=None, cabecera="TRIVIA · RESPUESTA AL FINAL DEL VIDEO", w=1180):
    """Tres opciones A/B/C que entran una por marca; con `correcta`, la opción se enciende en la última marca (o al 75 %)."""
    fc = fuente("mb", 26)
    fp = ajustar(pregunta, "b", 56, w - 80)
    fo = [ajustar(o, "b", 46, w - 210, peso="SemiBold Condensed") for o in opciones]
    h = 170 + 104 * len(opciones)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.76)
        d = ImageDraw.Draw(im)
        _txt(d, (M + 40, M + 46), cabecera, fc, NARANJA, "lm", 255, track=2)
        _txt(d, (M + 40, M + 112), pregunta, fp, BLANCO, "lm", 255 * _eo((dt - .1) / .3))
        tr = (marcas[len(opciones)] if len(marcas) > len(opciones) else dur * .75) if correcta is not None else 1e9
        for i, o in enumerate(opciones):
            t0 = marcas[i] if i < len(marcas) else .5 + i * .5
            k = _eo((dt - t0) / .3)
            y = M + 190 + 104 * i
            ok = dt >= tr and i == correcta
            mal = dt >= tr and i != correcta
            col = VERDE if ok else ((90, 96, 100) if mal else AMARILLO)
            d.rounded_rectangle((M + 40 + 60 * (1 - k), y - 40, M + w - 40, y + 40), 10,
                                fill=(30, 34, 38, int(220 * k)), outline=col + (int(255 * k),), width=4 if ok else 2)
            d.rectangle((M + 40 + 60 * (1 - k), y - 40, M + 120 + 60 * (1 - k), y + 40), fill=col + (int(255 * k),))
            _txt(d, (M + 80 + 60 * (1 - k), y), "ABC"[i], fuente("b", 50), ACERO, "mm", 255 * k)
            _txt(d, (M + 150 + 60 * (1 - k), y), o, fo[i], (130, 134, 138) if mal else BLANCO, "lm", 255 * k)
        return _entrada(im, dt, dur)
    return fn


# ------------------------------------------------------------------ sellos de advertencia (NOM-051)
def sellos(textos, w=None, pie="SECRETARÍA DE SALUD"):
    """Octágonos negros con borde blanco tipo etiquetado frontal de México («EXCESO / SODIO»); uno por marca.
    pie = la firma chica de abajo («» = sin firma; p. ej. sellos de FALSO que no son de Salud, mpm_nescafe 30-nov)."""
    n = len(textos)
    lado = 250
    W = w or (lado + 30) * n + 40
    H = lado + 60
    f1 = fuente("b", 50, "Bold Condensed")
    f2 = fuente("b", 26, "SemiBold Condensed")

    def octo(cx, cy, r):
        return [(cx + r * math.cos(math.radians(22.5 + 45 * k)), cy + r * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for i, t in enumerate(textos):
            t0 = marcas[i] if i < len(marcas) else .2 + i * .35
            k = _reb((dt - t0) / .35)
            if dt < t0:
                continue
            cx, cy = 20 + lado / 2 + 15 + i * (lado + 30), H / 2
            r = lado / 2 * k
            d.polygon(octo(cx, cy, r), fill=(255, 255, 255, 255))
            d.polygon(octo(cx, cy, r * .92), fill=(10, 10, 10, 255))
            if k > .7:
                partes = t.upper().split(" ", 1)
                _txt(d, (cx, cy - 26), partes[0], f1, BLANCO, "mm")
                if len(partes) > 1:
                    _txt(d, (cx, cy + 22), partes[1], ajustar(partes[1], "b", 34, lado * .7), BLANCO, "mm")
                if pie:
                    _txt(d, (cx, cy + 66), pie, ajustar(pie, "b", 15, lado * .6), BLANCO, "mm", 220)
        return _bgra(im, min(1.0, max(0.0, (dur - dt) / .3)))
    return fn


# ------------------------------------------------------------------ barras
def barras(titulo, filas, unidad="", w=1300, decimales=1, resalta=0):
    """filas = [(nombre, valor)]; una barra por marca; `resalta` = índice en naranja (el resto acero claro)."""
    fc = fuente("b", 44, "Bold Condensed")
    fn_ = fuente("b", 36, "SemiBold Condensed")
    fv = fuente("mb", 34)
    h = 120 + 90 * len(filas)
    vmax = max(v for _, v in filas) or 1

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.74)
        d = ImageDraw.Draw(im)
        _txt(d, (M + 40, M + 56), titulo.upper(), fc, BLANCO, "lm", 255, track=1)
        x0 = M + 320
        x1 = M + w - 40 - max(d.textlength(_num(v_, decimales) + unidad, font=fv) for _, v_ in filas) - 24
        for i, (nom, v) in enumerate(filas):
            t0 = marcas[i] if i < len(marcas) else .3 + i * .4
            k = _eo((dt - t0) / .7)
            y = M + 130 + 90 * i
            col = NARANJA if i == resalta else (170, 176, 182)
            _txt(d, (M + 300, y), nom.upper(), ajustar(nom.upper(), "b", 36, 270, peso="SemiBold Condensed"), BLANCO, "rm",
                 255 * min(1, (dt - t0 + .3) / .3))
            d.rectangle((x0, y - 26, x0 + (x1 - x0) * v / vmax * k, y + 26), fill=col + (255,))
            if k > .05:
                _txt(d, (x0 + (x1 - x0) * v / vmax * k + 14, y), _num(v * k, decimales) + unidad, fv, AMARILLO, "lm", 255 * k)
        return _entrada(im, dt, dur)
    return fn


# ------------------------------------------------------------------ ingredientes
def ingredientes(lista, resalta=(), titulo="INGREDIENTES", w=1100):
    """Etiqueta del empaque que se escribe; los índices de `resalta` se marcan con un recuadro naranja por marca."""
    fc = fuente("b", 44, "Bold Condensed")
    fi = fuente("b", 34, "SemiBold Condensed")
    # acomodar en renglones
    lineas, act = [], []
    for i, s in enumerate(lista):
        prueba = act + [(i, s)]
        texto = ", ".join(x for _, x in prueba)
        if _D.textlength(texto, font=fi) > w - 80 and act:
            lineas.append(act)
            act = [(i, s)]
        else:
            act = prueba
    if act:
        lineas.append(act)
    h = 120 + 52 * len(lineas)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.80, color=(246, 244, 236))
        d = ImageDraw.Draw(im)
        _txt(d, (M + 40, M + 56), titulo.upper(), fc, ACERO, "lm", 255)
        vis = int(max(0, (dt - .2) * 120))
        cuenta_ = 0
        for r, fila in enumerate(lineas):
            x = M + 40
            y = M + 118 + 52 * r
            for j, (i, s) in enumerate(fila):
                txt = s + ("," if (r < len(lineas) - 1 or j < len(fila) - 1) else ".")
                visibles = max(0, min(len(txt), vis - cuenta_))
                cuenta_ += len(txt) + 1
                if visibles <= 0:
                    continue
                ancho = d.textlength(txt + " ", font=fi)
                if i in resalta:
                    k_ = list(resalta).index(i)
                    t0 = marcas[k_] if k_ < len(marcas) else 1e9
                    if dt >= t0:
                        k = _eo((dt - t0) / .3)
                        d.rounded_rectangle((x - 6, y - 24, x + d.textlength(s, font=fi) + 6, y + 24), 6,
                                            outline=NARANJA + (int(255 * k),), width=4, fill=NARANJA + (int(60 * k),))
                _txt(d, (x, y), txt[:visibles], fi, ACERO, "lm", 255)
                x += ancho
        return _entrada(im, dt, dur)
    return fn


# ------------------------------------------------------------------ línea de tiempo sobre una banda
def linea_tiempo(titulo, hitos, w=1700, h=420):
    """hitos = [(año, texto)]; cada hito entra por marca como una caja sobre la banda transportadora que corre."""
    n = len(hitos)
    fc = fuente("b", 48, "Bold Condensed")
    fa = fuente("b", 64, "Bold Condensed")
    ft = [ajustar(t, "b", 28, (w - 160) / max(1, n) - 20, peso="SemiBold Condensed") for _, t in hitos]

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.72)
        d = ImageDraw.Draw(im)
        _txt(d, (M + 40, M + 56), titulo.upper(), fc, BLANCO, "lm", 255, track=1)
        yb = M + h - 90
        d.rectangle((M + 30, yb, M + w - 30, yb + 22), fill=(60, 64, 70, 255))
        off = (dt * 80) % 40
        for xx in np.arange(M + 30, M + w - 30, 40):
            d.line((xx + off, yb + 4, xx + off, yb + 18), fill=(110, 116, 122, 255), width=3)
        paso = (w - 160) / max(1, n)
        for i, (a, t) in enumerate(hitos):
            t0 = marcas[i] if i < len(marcas) else .3 + i * .5
            k = _eo((dt - t0) / .4)
            if k <= 0:
                continue
            cx = M + 80 + paso * (i + .5)
            ycaja = yb - 10 - 80 * k
            col = NARANJA if i == n - 1 else AMARILLO
            d.rectangle((cx - paso / 2 + 12, ycaja - 150, cx + paso / 2 - 12, ycaja), fill=(28, 32, 36, 235), outline=col + (255,), width=3)
            _txt(d, (cx, ycaja - 105), str(a), fa, col, "mm", 255 * k)
            _txt(d, (cx, ycaja - 40), t, ft[i], BLANCO, "mm", 255 * k)
        return _entrada(im, dt, dur)
    return fn


# ------------------------------------------------------------------ animaciones nuevas de mpm_ferrero (10-dic-2026, R48)
_MESES = ["ENE", "FEB", "MAR", "ABR", "MAY", "JUN", "JUL", "AGO", "SEP", "OCT", "NOV", "DIC"]


def calendario(reparto, altos=(9, 10, 11), pausa=(), pct_txt="6 DE CADA 10", nota=None, w=1560, h=470):
    """N.º 39 CALENDARIO: 12 meses en fila; cada mes es una caja que se LLENA de oro hasta su parte de las ventas del año
    (reparto = 12 valores en %). marcas[0] = se llenan todos; marcas[1] = los `altos` se iluminan y sale `pct_txt` sobre ellos;
    marcas[2] (si hay `pausa`) = esos meses se tachan en rojo y un termómetro sube junto a ellos («PAUSA DE VERANO»)."""
    fm = fuente("b", 34, "Bold Condensed")
    fp = fuente("b", 56, "Bold Condensed")
    fn_ = fuente("b", 26, "SemiBold Condensed")
    vmax = max(reparto) or 1
    paso = (w - 120) / 12
    cw = paso - 16
    alto_caja = h - 210

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.72)
        d = ImageDraw.Draw(im)
        t0 = marcas[0] if marcas else .3
        t1 = marcas[1] if len(marcas) > 1 else t0 + 1.4
        t2 = marcas[2] if len(marcas) > 2 else 1e9
        yb = M + h - 70
        for i in range(12):
            x0 = M + 60 + paso * i + 8
            k = _eo((dt - t0 - i * .06) / .6)
            alto = alto_caja * reparto[i] / vmax * k
            on = i in altos and dt >= t1
            col = NARANJA if on else AMARILLO
            d.rounded_rectangle((x0, yb - alto_caja, x0 + cw, yb), 8, fill=(26, 30, 34, 220), outline=(80, 86, 92, 255), width=2)
            if alto > 14:                               # < 14 px: el redondeo (6) no cabe
                d.rounded_rectangle((x0 + 5, yb - alto, x0 + cw - 5, yb - 5), 6, fill=col + (255,))
                for k2 in range(3):                     # brillo de papel dorado
                    yy = yb - alto + 10 + ((dt * 40 + k2 * 23 + i * 7) % max(12, alto - 16))
                    d.line((x0 + 12, yy, x0 + cw - 12, yy - 4), fill=(255, 240, 180, 110), width=2)
            _txt(d, (x0 + cw / 2, yb + 30), _MESES[i], fm, BLANCO if on else HUESO, "mm", 255 * _eo((dt - .1) / .4))
            if i in pausa and dt >= t2:
                kx = _eo((dt - t2 - (i - pausa[0]) * .18) / .3)
                if kx > 0:
                    pad = 10
                    d.line((x0 + pad, yb - alto_caja + pad, x0 + pad + (cw - 2 * pad) * kx, yb - alto_caja + pad + (alto_caja - 2 * pad) * kx),
                           fill=ROJO + (255,), width=9)
                    d.line((x0 + cw - pad, yb - alto_caja + pad, x0 + cw - pad - (cw - 2 * pad) * kx,
                            yb - alto_caja + pad + (alto_caja - 2 * pad) * kx), fill=ROJO + (255,), width=9)
        if altos and dt >= t1:                           # llave sobre los meses altos + la cifra
            ka = _eo((dt - t1) / .5)
            xa = M + 60 + paso * min(altos) + 8
            xb = M + 60 + paso * max(altos) + 8 + cw
            ytop = yb - alto_caja - 18
            d.line((xa, ytop, xb, ytop), fill=NARANJA + (int(255 * ka),), width=5)
            for xx in (xa, xb):
                d.line((xx, ytop, xx, ytop + 14), fill=NARANJA + (int(255 * ka),), width=5)
            _txt(d, ((xa + xb) / 2, ytop - 44), pct_txt, fp, AMARILLO, "mm", 255 * ka, stroke=3)
        if pausa and dt >= t2:                           # termómetro que sube junto a los meses tachados
            kt = _eo((dt - t2) / 1.2)
            xa = M + 60 + paso * min(pausa) + 8
            xb = M + 60 + paso * max(pausa) + 8 + cw
            ytop = yb - alto_caja - 18
            tx = (xa + xb) / 2
            d.rounded_rectangle((tx - 16, ytop - 120, tx + 16, ytop - 10), 16, fill=(240, 240, 240, 255), outline=ACERO + (255,), width=3)
            d.ellipse((tx - 28, ytop - 26, tx + 28, ytop + 30), fill=ROJO + (255,), outline=ACERO + (255,), width=3)
            d.rounded_rectangle((tx - 8, ytop - 20 - 92 * kt, tx + 8, ytop), 8, fill=ROJO + (255,))
            _txt(d, (xa - 14, ytop - 70), "PAUSA DE VERANO", fn_, ROJO, "rm", 255 * kt, track=1)
            if nota:
                _txt(d, (xa - 14, ytop - 36), nota, fn_, HUESO, "rm", 230 * kt)
        return _entrada(im, dt, dur)
    return fn


def piramide(filas=6, textos=(), w=1100, h=820):
    """N.º 40 PIRÁMIDE: bombones dorados que se APILAN uno por uno (abajo → arriba) como la pirámide de Navidad.
    textos = [(cifra, sub)] que entran con marcas[1], marcas[2]… arriba de la pirámide (la última en naranja, como sello).
    marcas[0] = empieza a apilarse."""
    fc = fuente("b", 78, "Bold Condensed")
    fs = fuente("b", 30, "SemiBold Condensed")
    r = min(52, (w - 160) / filas / 2)
    bolas = []
    for f in range(filas):
        n = filas - f
        for k in range(n):
            bolas.append((w / 2 + (k - (n - 1) / 2) * 2 * r, h - 60 - r - f * r * 1.72))

    def bola(d, x, y, a):
        d.polygon([(x - r * .86, y + r * .45), (x + r * .86, y + r * .45), (x + r * .66, y + r * 1.02), (x - r * .66, y + r * 1.02)],
                  fill=(92, 50, 26, a))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(214, 150, 40, a), outline=(120, 76, 18, a), width=3)
        d.ellipse((x - r * .82, y - r * .86, x + r * .66, y + r * .62), fill=(240, 186, 64, a))
        d.ellipse((x - r * .48, y - r * .62, x - r * .1, y - r * .26), fill=(255, 238, 170, a))
        d.line((x - r * .2, y - r * .95, x, y - r * 1.18), fill=(214, 150, 40, a), width=4)

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse((w / 2 - filas * r * 1.1, h - 70, w / 2 + filas * r * 1.1, h - 30), fill=(0, 0, 0, 120))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
        d = ImageDraw.Draw(im)
        t0 = marcas[0] if marcas else .2
        paso = min(.11, max(.04, ((marcas[1] if len(marcas) > 1 else t0 + 2.5) - t0) * .8 / len(bolas)))
        for i, (x, y) in enumerate(bolas):
            k = (dt - t0 - i * paso) / .35
            if k <= 0:
                continue
            yy = y - 90 * (1 - _reb(k))
            bola(d, x, yy, int(255 * _eo(k * 2)))
        ytxt = h - 60 - filas * r * 1.72 - 40
        for j, (cifra, sub) in enumerate(textos):
            tj = marcas[j + 1] if j + 1 < len(marcas) else t0 + 3 + j * 2
            k = _eo((dt - tj) / .4)
            if k <= 0:
                continue
            ultimo = j == len(textos) - 1
            # cada texto reemplaza al anterior (no se apilan): el anterior se desvanece cuando entra el siguiente
            tn = marcas[j + 2] if j + 2 < len(marcas) else 1e9
            k *= 1 - _eo((dt - tn) / .3)
            if k <= 0:
                continue
            _txt(d, (w / 2, ytxt - 70 + 20 * (1 - k)), cifra, fc, NARANJA if ultimo else AMARILLO, "mm", 255 * k, stroke=4)
            if sub:
                _txt(d, (w / 2, ytxt - 10), sub, fs, BLANCO, "mm", 255 * k, stroke=2, track=1)
        return _bgra(im, min(_eo(dt / .3), max(0.0, (dur - dt) / .35)))
    return fn


def patente(numero="PATENTE EP 1433384", w=1500, h=760, columnas=6):
    """N.º 41 PATENTE: el DIBUJO técnico de la patente se construye a línea sobre papel (estilo de figura de patente):
    marcas[0] FIG. 1 el molde: placa con huecos (se traza); marcas[1] FIG. 2 la hoja de barquillo de medias esferas sale del molde;
    marcas[2] FIG. 3 una segunda hoja se voltea encima y cierra las esferas (caja de huevos); los números de referencia
    10/12/14 se escriben como en una patente."""
    fn_ = fuente("m", 26)
    ff = fuente("mb", 34)
    ft = fuente("mb", 26)
    TINTA, PAPEL = (34, 30, 28), (244, 238, 224)
    x0, x1 = 170, w - 170
    paso = (x1 - x0) / columnas
    rr = paso * .38

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, w, h), fill=PAPEL + (245,))
        d.rectangle((14, 14, w - 14, h - 14), outline=TINTA + (180,), width=2)
        _txt(d, (40, 48), numero, ft, TINTA, "lm", 230)
        _txt(d, (w - 40, 48), "HOJA 1/1", ft, TINTA, "rm", 160)
        t0 = marcas[0] if marcas else .3
        t1 = marcas[1] if len(marcas) > 1 else t0 + 2.2
        t2 = marcas[2] if len(marcas) > 2 else t1 + 2.2
        fig = 3 if dt >= t2 else 2 if dt >= t1 else 1
        _txt(d, (w / 2, 48), f"FIG. {fig}", ff, TINTA, "mm", 255)
        yb = h * .56                                   # línea de la placa / hoja
        # FIG. 1: molde (placa gruesa con huecos semicirculares), se traza de izquierda a derecha
        k0 = _eo((dt - t0) / 1.4)
        xm = x0 + (x1 - x0) * k0
        sube = 160 * _eo((dt - t1) / .9) if dt >= t1 else 0          # en FIG. 2 el molde baja y la hoja queda arriba
        ym = yb + sube
        d.line((x0 - 40, ym, min(xm, x1 + 40), ym), fill=TINTA + (255,), width=3)
        d.line((x0 - 40, ym + rr + 50, min(xm, x1 + 40), ym + rr + 50), fill=TINTA + (255,), width=3)
        for i in range(columnas):
            cx = x0 + paso * (i + .5)
            if cx - rr > xm:
                break
            d.arc((cx - rr, ym - rr, cx + rr, ym + rr), 0, 180, fill=TINTA + (255,), width=3)
            for q in range(-3, 4):                    # rayado de corte del molde
                xx = cx + q * rr * .3
                d.line((xx - 8, ym + rr + 46, xx + 8, ym + rr + 6), fill=TINTA + (120,), width=1)
        if k0 > .2:
            _txt(d, (x1 + 70, ym + rr * .6), "10", fn_, TINTA, "mm", 255)
            d.line((x1 + 54, ym + rr * .6, x1 - 10, ym + rr * .4), fill=TINTA + (200,), width=2)
        # FIG. 2: hoja de barquillo de medias esferas (doble línea = espesor), queda en yb
        if dt >= t1:
            k1 = _eo((dt - t1) / .8)
            a = int(255 * k1)
            d.line((x0 - 30, yb - 6, x1 + 30, yb - 6), fill=TINTA + (a,), width=3)
            for i in range(columnas):
                cx = x0 + paso * (i + .5)
                d.arc((cx - rr + 6, yb - rr - 6 + 6, cx + rr - 6, yb + rr - 12), 0, 180, fill=TINTA + (a,), width=3)
                d.arc((cx - rr + 16, yb - rr + 4, cx + rr - 16, yb + rr - 22), 0, 180, fill=TINTA + (a,), width=2)
            _txt(d, (x0 - 80, yb - 40), "12", fn_, TINTA, "mm", a)
            d.line((x0 - 64, yb - 36, x0 - 20, yb - 10), fill=TINTA + (int(a * .8),), width=2)
        # FIG. 3: segunda hoja que gira 180° sobre la bisagra de la derecha y cierra las esferas
        if dt >= t2:
            k2 = _eo((dt - t2) / 1.3)
            ang = math.pi * (1 - k2)                   # 0 = cerrada encima
            cx_b, cy_b = x1 + 30, yb - 6
            for i in range(columnas):
                c = x0 + paso * (i + .5)
                dx = c - cx_b
                # punto de la media esfera superior (espejo) rotado alrededor de la bisagra
                pts = []
                for s_ in range(0, 181, 12):
                    th = math.radians(s_)
                    px, py = dx + (rr - 6) * math.cos(th), -(rr - 6) * math.sin(th)     # arco hacia arriba (cerrada)
                    qx = px * math.cos(ang) - py * math.sin(ang)
                    qy = px * math.sin(ang) + py * math.cos(ang)
                    pts.append((cx_b + qx, cy_b + qy))
                d.line(pts, fill=TINTA + (255,), width=3)
            lx = (x0 - 30 - cx_b)
            d.line((cx_b, cy_b, cx_b + lx * math.cos(ang), cy_b + lx * math.sin(ang)), fill=TINTA + (255,), width=3)
            if k2 > .9:
                _txt(d, (x0 + paso * .5, yb - rr - 60), "14", fn_, TINTA, "mm", 255 * _eo((dt - t2 - 1.2) / .3))
        return _bgra(im, min(_eo(dt / .35), max(0.0, (dur - dt) / .35)))
    return fn


# ------------------------------------------------------------------ animaciones 42-44 (mpm_colgate, 18-dic-2026)
def receta_vaso(capas, titulo="LA RECETA", nota=None, w=1120, h=820):
    """N.º 42 RECETA EN EL VASO: un vaso de laboratorio se LLENA por capas, una por marca de la voz; cada capa cae como un
    chorro desde arriba y se asienta con su altura proporcional al %; a la derecha, su nombre y su % (la última, en naranja).
    capas = [(nombre, pct, (r, g, b))] de abajo hacia arriba (pct puede ser None = «poquito»: capa delgada sin número)."""
    ft = fuente("b", 46, "Bold Condensed")
    fn_ = fuente("b", 34, "SemiBold Condensed")
    fp = fuente("b", 44, "Bold Condensed")
    fno = fuente("b", 24, "SemiBold Condensed")
    vx0, vx1, vy0, vy1 = 110, 520, 150, h - 90           # interior del vaso
    alto = vy1 - vy0
    _alt = lambda p: (p[0] if isinstance(p, tuple) else p) or 1.5   # pct = (alto, "texto") → rango de la fuente («20-50 %»)
    tot = sum(_alt(p) for _, p, _ in capas)
    hs = [alto * .92 * _alt(p) / tot for _, p, _ in capas]

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.74)
        d = ImageDraw.Draw(im)
        _txt(d, (M + w / 2, M + 54), titulo, ft, AMARILLO, "mm", 255 * _eo(dt / .4), stroke=2, track=2)
        X0, X1, Y0, Y1 = M + vx0, M + vx1, M + vy0, M + vy1
        y = Y1
        for i, (nom, pct, col) in enumerate(capas):
            ti = marcas[i] if i < len(marcas) else .4 + i * .9
            k = _eo((dt - ti - .35) / .55)               # la capa sube después de que el chorro llega
            hh = hs[i] * k
            if dt > ti and k < 1:                         # chorro que cae
                kc = _eo((dt - ti) / .35)
                xc = (X0 + X1) / 2 + (i % 3 - 1) * 60
                d.rounded_rectangle((xc - 16, Y0 - 90, xc + 16, Y0 - 90 + (y - hh - (Y0 - 90)) * kc), 14, fill=col + (235,))
            if hh > 2:
                d.rectangle((X0 + 6, y - hh, X1 - 6, y), fill=col + (255,))
                d.line((X0 + 6, y - hh, X1 - 6, y - hh), fill=tuple(min(255, c + 40) for c in col) + (255,), width=4)
            if k > .05:
                ultimo = i == len(capas) - 1
                ym = y - hs[i] / 2
                d.line((X1 + 14, ym, X1 + 70, ym), fill=HUESO + (int(220 * k),), width=3)
                txt = pct[1] if isinstance(pct, tuple) else (_num(pct, 0 if pct >= 10 else 1) + " %") if pct else "un poquito"
                _txt(d, (X1 + 84, ym - 18), txt, fp, NARANJA if ultimo else AMARILLO, "lm", 255 * k, stroke=2)
                _txt(d, (X1 + 84, ym + 22), nom, fn_, BLANCO, "lm", 255 * k)
            y -= hs[i] * k
        # el vaso (vidrio) encima de las capas: contorno grueso y marcas de medida
        d.line((X0, Y0 - 30, X0, Y1), fill=(220, 235, 245, 230), width=7)
        d.line((X1, Y0 - 30, X1, Y1), fill=(220, 235, 245, 230), width=7)
        d.line((X0, Y1, X1, Y1), fill=(220, 235, 245, 230), width=7)
        d.line((X1, Y0 - 30, X1 + 26, Y0 - 52), fill=(220, 235, 245, 230), width=7)
        for j in range(1, 6):
            yy = Y1 - alto * j / 6
            d.line((X0 + 8, yy, X0 + 40, yy), fill=(220, 235, 245, 170), width=3)
        d.rectangle((X0 + 14, Y0, X0 + 26, Y1 - 20), fill=(255, 255, 255, 50))
        if nota:
            _txt(d, (M + w / 2, M + h - 30), nota, fno, GRIS, "mm", 230 * _eo((dt - .4) / .4))
        return _entrada(im, dt, dur)
    return fn


def ojo_mito(colores=(("VERDE", (40, 170, 70)), ("AZUL", (40, 90, 220)), ("ROJO", (220, 40, 40)), ("NEGRO", (20, 20, 20))),
             mitos=("NATURAL", "NATURAL + MEDICINA", "NATURAL + QUÍMICOS", "PURO QUÍMICO"), verdad="PARA EL SENSOR DE LA MÁQUINA",
             w=1640, h=560):
    """N.º 43 EL CUADRITO (mito): cuatro colas de tubo con su cuadrito de color. marcas[0] = bajo cada una sale lo que dice el
    mito (tarjetas que se escriben); marcas[1] = sello rojo «FALSO» que golpea; marcas[2] = un rayo de sensor barre los cuadritos
    (cada uno destella al pasar) y las tarjetas cambian a `verdad`."""
    fm = fuente("b", 30, "Bold Condensed")
    fv = fuente("b", 40, "Bold Condensed")
    fs = fuente("i", 120)
    n = len(colores)
    paso = (w - 160) / n

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.74)
        d = ImageDraw.Draw(im)
        t0 = marcas[0] if marcas else .4
        t1 = marcas[1] if len(marcas) > 1 else t0 + 2.4
        t2 = marcas[2] if len(marcas) > 2 else t1 + 1.6
        ks = _eo((dt - t2) / 1.2) if dt > t2 else 0.0        # barrido del sensor 0..1
        for i, (nom, col) in enumerate(colores):
            cx = M + 80 + paso * (i + .5)
            k = _eo((dt - .1 - i * .12) / .4)
            # cola del tubo: engargolado con estrías + cuerpo rojo
            yt = M + 60 + 30 * (1 - k)
            d.rounded_rectangle((cx - 120, yt, cx + 120, yt + 220), 10, fill=(236, 234, 228, int(255 * k)), outline=(120, 120, 120, int(255 * k)), width=3)
            for s_ in range(6):
                d.line((cx - 112, yt + 10 + s_ * 7, cx + 112, yt + 10 + s_ * 7), fill=(160, 160, 160, int(255 * k)), width=2)
            d.rectangle((cx - 120, yt + 150, cx + 120, yt + 220), fill=(200, 24, 24, int(255 * k)))
            xq = cx + 60
            d.rectangle((xq - 26, yt + 70, xq + 26, yt + 122), fill=col + (int(255 * k),), outline=(255, 255, 255, int(200 * k)), width=2)
            xs = M + 60 + (w - 120) * ks                      # destello cuando el rayo pasa por el cuadrito
            if 0 < ks and abs(xs - xq) < 60:
                d.rectangle((xq - 40, yt + 56, xq + 40, yt + 136), outline=VERDE + (255,), width=6)
            # tarjeta: mito → verdad
            km = _eo((dt - t0 - i * .25) / .4)
            yc = M + h - 150
            if km > 0:
                es_verdad = ks > 0 and xs > xq
                d.rounded_rectangle((cx - paso / 2 + 14, yc, cx + paso / 2 - 14, yc + 96), 10,
                                    fill=((20, 60, 34) if es_verdad else (26, 30, 34)) + (int(235 * km),),
                                    outline=(VERDE if es_verdad else (80, 86, 92)) + (int(255 * km),), width=3)
                _txt(d, (cx, yc + 30), nom, fm, col if nom != "NEGRO" else HUESO, "mm", 255 * km, stroke=2)
                txt = ajustar("SENSOR" if es_verdad else mitos[i], "b", 40, paso - 50, peso="Bold Condensed")
                _txt(d, (cx, yc + 68), "SENSOR" if es_verdad else mitos[i], txt, BLANCO, "mm", 255 * km)
        if dt > t1 and ks < 1:                                 # sello FALSO
            kf = _reb((dt - t1) / .35) * (1 - _eo((dt - max(t1 + .6, t2 - .35)) / .3))   # se apaga ANTES del barrido
            if kf > 0:
                sello = Image.new("RGBA", (760, 220), (0, 0, 0, 0))
                ds_ = ImageDraw.Draw(sello)
                ds_.rounded_rectangle((8, 8, 752, 212), 18, outline=ROJO + (255,), width=12)
                _txt(ds_, (380, 116), "FALSO", fs, ROJO, "mm", 255)
                sello = sello.rotate(-9, expand=True, resample=Image.BICUBIC)
                s2 = sello.resize((max(1, int(sello.width * (1.8 - .8 * min(1, kf)))), max(1, int(sello.height * (1.8 - .8 * min(1, kf))))))
                s2 = _bgra_pil(s2, min(1.0, kf))
                im.alpha_composite(s2, (int(M + w / 2 - s2.width / 2), int(M + h / 2 - s2.height / 2 - 60)))
        if ks > 0:                                             # rayo del sensor
            xs = M + 60 + (w - 120) * ks
            d = ImageDraw.Draw(im)
            d.line((xs, M + 40, xs, M + 300), fill=ROJO + (230,), width=6)
            d.line((xs, M + 40, xs, M + 300), fill=(255, 200, 200, 255), width=2)
            if ks >= 1:
                _txt(d, (M + w / 2, M + 30), verdad, fv, VERDE, "mm", 255 * _eo((dt - t2 - 1.2) / .3), stroke=3, track=1)
        return _entrada(im, dt, dur)
    return fn


def _bgra_pil(im, alfa):
    if alfa >= 1:
        return im
    a = np.asarray(im).copy()
    a[..., 3] = (a[..., 3] * max(0.0, alfa)).astype(np.uint8)
    return Image.fromarray(a, "RGBA")


def hogares(fraccion, cifra_txt, sub=None, cols=10, filas=5, w=1500, h=760, semilla=3):
    """N.º 44 HOGARES: una cuadrícula de casitas (cols × filas) se ENCIENDE una por una en orden al azar hasta `fraccion`
    (ventanas amarillas + un tubito rojo en la puerta); con marcas[1] sale `cifra_txt` gigante y `sub` debajo.
    marcas[0] = empiezan a encenderse."""
    import random as _r
    fc = fuente("b", 110, "Bold Condensed")
    fs = fuente("b", 36, "SemiBold Condensed")
    n = cols * filas
    orden = list(range(n))
    _r.Random(semilla).shuffle(orden)
    on = set(orden[:int(round(n * fraccion))])
    rank = {c: i for i, c in enumerate(o for o in orden if o in on)}
    cw = (w - 120) / cols
    ch = (h - 300) / filas

    def casa(d, x, y, s, prendida, a):
        cuerpo = (250, 214, 90) if prendida else (70, 76, 84)
        d.polygon([(x - s * .5, y - s * .1), (x, y - s * .55), (x + s * .5, y - s * .1)], fill=((200, 40, 40) if prendida else (90, 96, 104)) + (a,))
        d.rectangle((x - s * .38, y - s * .12, x + s * .38, y + s * .42), fill=cuerpo + (a,))
        d.rectangle((x - s * .26, y + .02 * s, x - s * .08, y + s * .18), fill=(40, 44, 50, a))
        d.rectangle((x + s * .08, y + .02 * s, x + s * .26, y + s * .18), fill=(40, 44, 50, a))
        if prendida:
            d.rounded_rectangle((x - s * .07, y + s * .24, x + s * .07, y + s * .42), 3, fill=(230, 30, 30, a))

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.74)
        d = ImageDraw.Draw(im)
        t0 = marcas[0] if marcas else .3
        t1 = marcas[1] if len(marcas) > 1 else t0 + 2.2
        paso_t = min(.06, max(.012, (t1 - t0 - .3) / max(1, len(on))))
        s = min(cw, ch) * .82
        for c in range(n):
            x = M + 60 + cw * (c % cols + .5)
            y = M + 70 + ch * (c // cols + .5)
            prendida = c in on and dt >= t0 + rank[c] * paso_t
            casa(d, x, y, s, prendida, int(255 * _eo((dt - .05 * (c % cols)) / .4)))
        kc = _eo((dt - t1) / .4)
        if kc > 0:
            _txt(d, (M + w / 2, M + h - 150 + 20 * (1 - kc)), cifra_txt, fc, AMARILLO, "mm", 255 * kc, stroke=4)
            if sub:
                _txt(d, (M + w / 2, M + h - 62), sub, fs, BLANCO, "mm", 255 * kc, stroke=2, track=1)
        return _entrada(im, dt, dur)
    return fn


# ------------------------------------------------------------------ hoja de prueba
def hoja(fn, dur, marcas, salida, tiempos=None, ancho=640, fondo=(60, 70, 60)):
    tiempos = tiempos or [dur * k for k in (.1, .3, .5, .7, .9, .99)]
    cuadros = []
    for t in tiempos:
        a = fn(t, dur, marcas)
        im = Image.fromarray(a[..., [2, 1, 0, 3]], "RGBA")
        base = Image.new("RGBA", im.size, fondo + (255,))
        base.alpha_composite(im)
        r = ancho / im.width
        cuadros.append(base.convert("RGB").resize((ancho, max(1, int(im.height * r)))))
    H = sum(c.height for c in cuadros) + 6 * len(cuadros)
    out = Image.new("RGB", (ancho, H), (0, 0, 0))
    y = 0
    for c in cuadros:
        out.paste(c, (0, y))
        y += c.height + 6
    out.save(salida, quality=85)
    return salida
