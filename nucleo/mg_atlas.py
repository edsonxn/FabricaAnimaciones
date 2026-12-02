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
    img.alpha_composite(capa, (int(x), int(y)))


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


def placa(w, h, borde=ORO, fondo=CAFE, op=232, radio=6, grosor=2):
    """placa café oscura con filo dorado doble (el rótulo de la referencia)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=radio, fill=fondo + (op,), outline=borde + (255,), width=grosor)
    d.rounded_rectangle((4, 4, w - 5, h - 5), radius=max(2, radio - 3), outline=(borde[0] // 2, borde[1] // 2, borde[2] // 2, 200), width=1)
    return im


# ------------------------------------------------------------------ piezas fijas de la pantalla
def insignia(img, t, texto="CLÁSICO · WOW: FOREVER", dur=1e9):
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


def sello(img, t, xy, texto="NEGADA", dur=4.0, color=(178, 30, 24), giro=-12, tam=1.0):
    """sello de tinta que se estampa: baja grande, golpea (sacudida) y queda con textura de tinta gastada."""
    a = env(t, dur, .08, .4)
    if a <= 0 or xy is None:
        return
    f = fuente("cinzel", int(52 * tam), "Black")
    tw = texto_ancho(f, texto) + int(50 * tam)
    th = int(84 * tam)
    s = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    d.rounded_rectangle((3, 3, tw - 4, th - 4), radius=8, outline=color + (255,), width=int(6 * tam))
    d.rounded_rectangle((12, 12, tw - 13, th - 13), radius=5, outline=color + (255,), width=2)
    d.text(((tw - texto_ancho(f, texto)) / 2, th / 2 - 34 * tam), texto, font=f, fill=color + (255,))
    rng = np.random.default_rng(len(texto))
    gasto = (rng.random((th, tw)) > .18).astype(np.uint8) * 255
    gasto = cv2.GaussianBlur(gasto, (0, 0), .8)
    al = np.asarray(s.getchannel("A")).astype(np.float32) * (gasto / 255.)
    s.putalpha(Image.fromarray(al.astype(np.uint8)))
    s = s.rotate(giro, resample=Image.BICUBIC, expand=True)
    k = clamp(t / .18)
    esc = 2.4 - 1.4 * k ** 2
    x, y = xy
    if 0.18 <= t < .4:
        x += math.sin(t * 90) * 4 * (1 - (t - .18) / .22)
    pegar(img, s, x, y, a * (.35 + .65 * k), esc, centro=True)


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
