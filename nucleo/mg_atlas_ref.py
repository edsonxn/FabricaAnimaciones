# -*- coding: utf-8 -*-
"""Piezas 2D del Kit Atlas sacadas de la referencia «Forsaken Kingdom» (Azeroth Mapped Out, youtu.be/IA6dEQpchy8, 0-25 s).
13-dic-2026. Complementan a mg_atlas.py (mismas fuentes, colores y ayudas); cuando se prueben en un video, pasan a mg_atlas.

  titulo_zona     título de zona centrado arriba, serif blanca con sombra, sin placa («Tirisfal Glades / Ruins of Lordaeron»)
  tarjeta_clip    tarjeta con CLIP, nombre encima del clip y línea punteada hasta un ancla 3D (Naxxramas, Sylvanas)
  medallon_lugar  medallón redondo con aro de color que gira y brilla + placa negra a la derecha («THE UNDERCITY»)
  fila_retratos   fila de retratos que entran uno a uno + hueco punteado con «+» que se tacha en rojo + leyenda
  cita_placa      placa chica «NOMBRE / cargo» y debajo la cita entre comillas, abajo al centro

Cada función pinta sobre `img` (PIL RGBA 1920x1080) en el instante `t` (segundos desde que nace la pieza).
"""
import math

from PIL import Image, ImageDraw, ImageFilter, ImageOps

from mg_atlas import (ORO, ORO_C, CAFE_O, W, H, env, suave, rebote, pegar, sombra, fuente, texto_ancho, _abrir,
                      _retrato_circulo)

BLANCO = (250, 246, 236)
VERDE_PESTE = (120, 255, 90)
ROJO_TACHA = (214, 38, 30)


def _texto_sombra(capa, xy, s, f, color=BLANCO, alfa=1.0, r=3, op=.85):
    """texto con sombra suave (sin contorno grueso), como los rótulos de la referencia."""
    sm = Image.new("RGBA", capa.size, (0, 0, 0, 0))
    ImageDraw.Draw(sm).text((xy[0] + 1, xy[1] + 2), s, font=f, fill=(0, 0, 0, int(255 * op * alfa)))
    capa.alpha_composite(sm.filter(ImageFilter.GaussianBlur(r)))
    ImageDraw.Draw(capa).text(xy, s, font=f, fill=color + (int(255 * alfa),))


def titulo_zona(img, t, titulo, sub="", dur=3.0, y=104, letra="friz"):
    """Título de zona centrado arriba, como el aviso de zona del juego (FRIZQT, mayúsculas y minúsculas; 13-dic: calcado de
    IA6dEQpchy8 3,5-5,0 s). Entra con fundido + 6 px de subida en 0,4 s; sale con fundido en 0,5 s."""
    a = env(t, dur, .4, .5)
    if a <= 0:
        return
    if letra == "friz":
        fT, fS = fuente("friz", 64), fuente("friz", 40)
    else:
        fT, fS = fuente("cinzel", 50, "Bold"), fuente("cinzel", 30, "Regular")
    capa = Image.new("RGBA", (W, 190), (0, 0, 0, 0))
    dy = (1 - suave(t / .4)) * 6
    _texto_sombra(capa, ((W - texto_ancho(fT, titulo)) / 2, 8 + dy), titulo, fT, alfa=1.0, r=5)
    if sub:
        _texto_sombra(capa, ((W - texto_ancho(fS, sub)) / 2, 86 + dy), sub, fS, color=(236, 232, 222), r=4)
    pegar(img, capa, 0, y, a)


def _punteada(capa, p0, p1, k, alfa, color=ORO_C, guion=11, hueco=7, ancho=3):
    """línea punteada recta de p0 a p1 dibujada hasta la fracción k, con filo oscuro debajo (se lee sobre cualquier fondo)."""
    d = ImageDraw.Draw(capa)
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0)
    if L < 1:
        return
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    s, fin = 0.0, L * k
    while s < fin:
        e = min(s + guion, fin)
        a_, b_ = (x0 + ux * s, y0 + uy * s), (x0 + ux * e, y0 + uy * e)
        d.line((a_, b_), fill=(12, 8, 4, int(230 * alfa)), width=ancho + 3)
        d.line((a_, b_), fill=color + (int(255 * alfa),), width=ancho)
        s += guion + hueco
    if k > .97:
        d.ellipse((x1 - 6, y1 - 6, x1 + 6, y1 + 6), fill=color + (int(255 * alfa),), outline=(12, 8, 4, int(255 * alfa)), width=2)


def tarjeta_clip(img, t, cuadro, titulo, sub="", dur=5.0, x=48, y=110, ancho=560, ancla=None, ent=.45, sal=.35):
    """Tarjeta con el CLIP: filo dorado fino, degradado oscuro abajo con el nombre (serif, mayúsculas y minúsculas) y el
    subtítulo dorado; entra con fundido + escala .92→1; la línea punteada sale del borde más cercano al ancla y llega a
    ella en 0,45 s (`ancla` = (x, y) en pantalla o None). `cuadro` = cuadro del clip en el instante t (PIL/BGR)."""
    a = env(t, dur, ent, sal)
    if a <= 0 or cuadro is None:
        return
    alto = int(ancho * 9 / 16)
    fr = ImageOps.fit(_abrir(cuadro), (ancho, alto), Image.LANCZOS)
    deg = Image.new("L", (1, alto), 0)
    for yy in range(alto):
        deg.putpixel((0, yy), int(215 * suave((yy / alto - .55) / .45)))
    negro = Image.new("RGBA", (ancho, alto), (8, 6, 4, 255)); negro.putalpha(deg.resize((ancho, alto)))
    fr.alpha_composite(negro)
    fT, fS = fuente("cinzel", 34, "Black"), fuente("cinzel", 19, "Black")
    _texto_sombra(fr, (20, alto - (88 if sub else 58)), titulo, fT, color=(252, 244, 226), r=3)
    if sub:
        _texto_sombra(fr, (21, alto - 42), sub.upper(), fS, color=(236, 186, 74), r=2)
    c = Image.new("RGBA", (ancho + 8, alto + 8), (0, 0, 0, 0))
    c.alpha_composite(fr, (4, 4))
    d = ImageDraw.Draw(c)
    d.rectangle((1, 1, c.width - 2, c.height - 2), outline=(214, 172, 84, 255), width=3)
    d.rectangle((4, 4, c.width - 5, c.height - 5), outline=(90, 66, 28, 200), width=1)
    k = suave(t / ent)
    esc = .92 + .08 * k
    if ancla is not None:
        cx, cy = x + c.width * esc / 2, y + c.height * esc / 2
        bx = x + c.width * esc if ancla[0] > cx else x
        by = min(max(ancla[1], y + 30), y + c.height * esc - 30)
        capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
        _punteada(capa, (bx, by), ancla, suave((t - .25) / .45), a)
        img.alpha_composite(capa)
    s, m = sombra(c, 12, .65, 0, 8)
    pegar(img, s, x + c.width * (1 - esc) / 2 - m * esc, y + c.height * (1 - esc) / 2 - m * esc, a, esc)


def _aro(d, color, fase, brillo=1.0):
    """aro luminoso de d px: anillo de color con halo + 3 arcos que giran (fase en vueltas)."""
    m = 26
    im = Image.new("RGBA", (d + 2 * m, d + 2 * m), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.ellipse((m - 6, m - 6, m + d + 6, m + d + 6), outline=color + (int(200 * brillo),), width=9)
    halo = im.filter(ImageFilter.GaussianBlur(10))
    im = Image.alpha_composite(halo, halo)
    dr = ImageDraw.Draw(im)
    dr.ellipse((m - 3, m - 3, m + d + 3, m + d + 3), outline=color + (255,), width=4)
    for i in range(3):
        a0 = fase * 360 + i * 120
        dr.arc((m - 11, m - 11, m + d + 11, m + d + 11), a0, a0 + 55, fill=(230, 255, 220, int(235 * brillo)), width=3)
    return im, m


def medallon_lugar(img, t, xy, retrato, titulo, sub="", dur=6.0, d=118, color=VERDE_PESTE, placa_t=.35, salida=None):
    """Medallón redondo sobre el lugar con aro de color que gira y late; a su derecha una placa negra translúcida con el
    título en versalitas y el subtítulo. `salida` = (t0, t1): el medallón se encoge y se va en ese tramo (sin la placa)."""
    a = env(t, dur, .35, .35)
    if a <= 0 or xy is None:
        return
    esc = rebote(t / .45)
    if salida and t > salida[0]:
        esc *= 1 - .65 * suave((t - salida[0]) / (salida[1] - salida[0]))
    med = _retrato_circulo(retrato, d, anillo=(48, 70, 44))
    aro, ma = _aro(d + 20, color, t * .35, .8 + .2 * math.sin(t * 4.0))
    pieza = Image.new("RGBA", aro.size, (0, 0, 0, 0))
    pieza.alpha_composite(aro)
    pieza.alpha_composite(med, ((aro.width - med.width) // 2, (aro.height - med.height) // 2))
    x, y = xy
    pegar(img, pieza, x, y, a, esc, centro=True)
    if titulo and not (salida and t > salida[0]):
        ap = a * suave((t - placa_t) / .35)
        fT, fS = fuente("cinzel", 34, "Black"), fuente("friz", 22)
        pw = max(texto_ancho(fT, titulo.upper()), texto_ancho(fS, sub) if sub else 0) + 36
        ph = 92 if sub else 58
        pl = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        ImageDraw.Draw(pl).rounded_rectangle((0, 0, pw - 1, ph - 1), radius=4, fill=(14, 11, 9, 214))
        ImageDraw.Draw(pl).text((18, 8), titulo.upper(), font=fT, fill=BLANCO + (255,))
        if sub:
            ImageDraw.Draw(pl).text((18, 54), sub, font=fS, fill=(236, 230, 216, 255))
        dx = (1 - suave((t - placa_t) / .35)) * -14
        pegar(img, pl, x + d * .5 + 22 + dx, y - ph / 2 - 6, ap)


def _hueco(d, alfa, k_tacha, color=ROJO_TACHA):
    """círculo punteado blanco con «+» en el centro y, si k_tacha > 0, la raya roja diagonal que lo tacha."""
    m = 18
    im = Image.new("RGBA", (d + 2 * m, d + 2 * m), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    for i in range(0, 360, 18):
        dr.arc((m, m, m + d, m + d), i, i + 10, fill=(0, 0, 0, int(160 * alfa)), width=6)
        dr.arc((m, m, m + d, m + d), i, i + 10, fill=(246, 240, 226, int(255 * alfa)), width=3)
    c = m + d / 2
    for (p, q) in (((c - 12, c), (c + 12, c)), ((c, c - 12), (c, c + 12))):
        dr.line((p, q), fill=(0, 0, 0, int(150 * alfa)), width=6)
        dr.line((p, q), fill=(246, 240, 226, int(255 * alfa)), width=3)
    if k_tacha > 0:
        p0, p1 = (m - 10, m + d + 6), (m + d + 14, m - 14)
        pe = (p0[0] + (p1[0] - p0[0]) * k_tacha, p0[1] + (p1[1] - p0[1]) * k_tacha)
        dr.line((p0, pe), fill=(40, 0, 0, int(200 * alfa)), width=10)
        dr.line((p0, pe), fill=color + (int(255 * alfa),), width=6)
    return im, m


def fila_retratos(img, t, centro, retratos, leyenda="", dur=6.0, d=78, paso=94, cada=.16, t_hueco=None, t_tacha=None,
                  t_leyenda=None):
    """Fila de retratos redondos con aro dorado que entran uno a uno (pop, `cada` s entre uno y otro), luego el hueco
    punteado con «+», la raya roja que lo tacha y la leyenda debajo (versalitas blancas con sombra)."""
    a = env(t, dur, .25, .35)
    if a <= 0:
        return
    n = len(retratos)
    t_hueco = n * cada + .2 if t_hueco is None else t_hueco
    t_tacha = t_hueco + .6 if t_tacha is None else t_tacha
    t_leyenda = t_tacha + .25 if t_leyenda is None else t_leyenda
    x0 = centro[0] - n * paso / 2
    cy = centro[1]
    for i, r in enumerate(retratos):
        k = (t - i * cada) / .3
        if k <= 0:
            continue
        med = _retrato_circulo(r, d)
        pegar(img, med, x0 + i * paso, cy, a * suave(k * 2), rebote(k), centro=True)
    if t > t_hueco:
        hu, _ = _hueco(d - 10, 1.0, suave((t - t_tacha) / .25) if t > t_tacha else 0)
        pegar(img, hu, x0 + n * paso, cy, a * suave((t - t_hueco) / .3), rebote((t - t_hueco) / .35), centro=True)
    if leyenda and t > t_leyenda:
        f = fuente("cinzel", 40, "Black")
        capa = Image.new("RGBA", (texto_ancho(f, leyenda) + 40, 80), (0, 0, 0, 0))
        _texto_sombra(capa, (20, 10), leyenda, f, r=4, op=.95)
        pegar(img, capa, x0 + n * paso / 2, cy + d / 2 + 52, a * suave((t - t_leyenda) / .35), centro=True)


def cita_placa(img, t, nombre, cargo, cita, dur=4.0, y=780):
    """Abajo al centro: placa chica oscura «NOMBRE / cargo» y debajo la cita entre comillas en versalitas blancas."""
    a = env(t, dur, .35, .35)
    if a <= 0:
        return
    fN, fC, fQ = fuente("cinzel", 24, "Black"), fuente("cinzel", 13, "Bold"), fuente("cinzel", 36, "Bold")
    pw = max(texto_ancho(fN, nombre.upper()), texto_ancho(fC, cargo.upper())) + 34
    pl = Image.new("RGBA", (pw, 54), (0, 0, 0, 0))
    dp = ImageDraw.Draw(pl)
    dp.rounded_rectangle((0, 0, pw - 1, 53), radius=3, fill=(18, 13, 10, 226), outline=(120, 92, 44, 255), width=1)
    dp.text(((pw - texto_ancho(fN, nombre.upper())) / 2, 4), nombre.upper(), font=fN, fill=(246, 226, 180, 255))
    dp.text(((pw - texto_ancho(fC, cargo.upper())) / 2, 34), cargo.upper(), font=fC, fill=(200, 176, 128, 255))
    pegar(img, pl, (W - pw) / 2, y, a)
    q = "“" + cita + "”"
    capa = Image.new("RGBA", (texto_ancho(fQ, q) + 40, 70), (0, 0, 0, 0))
    _texto_sombra(capa, (20, 8), q, fQ, r=4, op=.95)
    pegar(img, capa, (W - capa.width) / 2, y + 62 + (1 - suave((t - .2) / .4)) * 8, a * suave((t - .2) / .4))
