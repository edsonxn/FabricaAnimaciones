# -*- coding: utf-8 -*-
"""Montaje de la PRUEBA del Kit Atlas 3D en Crónicas de Tamriel (2-dic-2026): une las tomas 3D (atlas/render/*.mp4), pone la
interfaz al estilo de SKYRIM (humo negro, hueso, Bahnschrift Condensed, separador con rombo: nucleo/mg_tes.py) anclada a los
puntos 3D (atlas/render/*.anclas.json), acabado de cámara (tilt-shift + gradación), sacudida y onda del Thu'um, y mezcla
voz (el Profeta) + OST oficial de Skyrim + SFX → salida/atlas_tamriel_PRUEBA.mp4 (1080p). NO se sube: es una demo.

    python videos/_atlas_tamriel/montaje.py [--audio] [--cuadros 12.5 30 ...]
--audio solo rehace la mezcla; --cuadros saca JPEG de esos segundos (revisión) sin hacer el video.

Imágenes: retratos/_fuentes.json (UESP, cada una con su página). Mapa: mapas/_fuentes.txt (UESP File:SR-map-Skyrim.jpg).
Piezas 2D (todas nuevas y locales; mg_atlas es de WoW): rot (rótulo anclado con humo), descubierto (lugar grande arriba),
contador (cifra que rueda + tachón), foto (tarjeta-foto anclada con línea punteada), med (medallón con CARA, R44),
numerales (I-X en cada tablilla), sello (tinta), cita, dovahkiin (letras que tiemblan), grito (Cielo despejado), pergamino
(se desenrolla), regla (766 m), lista (recapitulación), fin.
"""
import json
import math
import os
import subprocess
import sys
import unicodedata

import cv2
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import mg_atlas as M  # noqa: E402  (env, suave, rebote, pegar, sombra, tiltshift, gradacion)
import mg_tes as T  # noqa: E402  (fuente, separador, _texto, _ancho_track, _humo, _sello)

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
FPS, W, H = 30, 1920, 1080
SFXD = r"E:\FabricaAnimaciones\sfx_biblioteca"
OST = os.path.join(RAIZ, "videos", "tes_haces_mal", "audio", "ost")
FR = json.load(open(os.path.join(AQUI, "voz", "frases.json"), encoding="utf-8"))
LISTA = json.load(open(os.path.join(AQUI, "atlas", "tomas", "_lista.json")))
TOTAL = round(LISTA["G_cerro"][1], 2)
HUESO, SANGRE, HIELO = T.HUESO, T.SANGRE, (196, 228, 255)
ORDEN = [("A_cumbre", None), ("B_escalones", "zambullida"), ("C_pasos", "empalme"), ("D_tablillas", "empalme"),
         ("E_diorama", "zambullida"), ("F_herida", "empalme"), ("G_cerro", "empalme")]
TRAMOS = [(LISTA[n][0], LISTA[n][1], n, tr) for n, tr in ORDEN]


def w(i, palabra, extra=0.0, n=1):
    """segundo global en que la frase i dice la palabra por n-ésima vez (sin acentos ni signos)."""
    lim = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum())  # noqa: E731
    q = lim(palabra)
    exactas = [s for p, s, _ in FR[i]["palabras"] if lim(p) == q]
    parte = [s for p, s, _ in FR[i]["palabras"] if q in lim(p)]
    for lst in (exactas, parte):
        if len(lst) >= n:
            return FR[i]["inicio"] + lst[n - 1] + extra
    raise KeyError(f"frase {i}: no encuentro «{palabra}» ({n}.ª vez)")


def _abrir(nombre, caja=None):
    im = Image.open(os.path.join(AQUI, "retratos", nombre)).convert("RGBA")
    if caja:
        im = im.crop(tuple(int(c * s) for c, s in zip(caja, (im.width, im.height, im.width, im.height))))
    return im


# recortes con la CARA (R44), mirados en retratos/_hoja.jpg (rejilla de 10 %)
CARA = {"paarthurnax": _abrir("paarthurnax2.jpg", (.60, .14, .94, .48)), "alduin": _abrir("alduin.jpg", (.28, .14, .74, .60)),
        "barbas": _abrir("barbas.jpg", (.50, .08, .72, .30))}
FOTO = {"troll": _abrir("troll.jpg", (.08, .04, .92, .88)), "tablilla": _abrir("tablilla.png", (0, .0, 1, .62)),
        "herida": _abrir("herida.jpg", (0, .32, 1, .98))}


def _sin_blanco(im):
    a = np.asarray(im).astype(np.int16)
    blanco = a[..., :3].min(-1)
    al = np.clip((250 - blanco) * 8, 0, 255).astype(np.uint8)
    out = np.asarray(im).copy(); out[..., 3] = np.minimum(out[..., 3], al)
    return Image.fromarray(out).crop(Image.fromarray(out).getbbox())


PERG = _sin_blanco(_abrir("pergamino.png"))


# ------------------------------------------------------------------ piezas 2D al estilo Skyrim
def _capa():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def _humo_en(img, cx, cy, w_, h_, a):
    hm, m = T._humo(int(w_), int(h_))
    M.pegar(img, hm, cx, cy, a * .92, centro=True)


def rot(img, t, xy, titulo, sub=None, dur=3.0, lado="arriba", linea=70, tam=40, color=HUESO, tachar=None):
    """rótulo anclado: rombo en el punto, línea que crece y el nombre espaciado sobre humo negro (como los menús del juego)."""
    a = M.env(t, dur, .3, .3)
    if a <= 0 or xy is None:
        return
    x, y = xy
    s = -1 if lado == "arriba" else 1
    L = linea * M.suave(t / .35)
    capa = _capa(); d = ImageDraw.Draw(capa)
    f, fs = T.fuente("SemiBold Condensed", tam), T.fuente("Condensed", int(tam * .56))
    tw = T._ancho_track(d, titulo, f, 4)
    sw = T._ancho_track(d, sub, fs, 2) if sub else 0
    bh = tam + (int(tam * .56) + 22 if sub else 0) + 18
    cy = y + s * (L + bh / 2 + 6)
    _humo_en(img, x, cy, max(tw, sw) + 110, bh + 40, a)
    d.line((x, y, x, y + s * L), fill=color + (int(220 * a),), width=2)
    d.polygon([(x - 8, y), (x, y - 8), (x + 8, y), (x, y + 8)], fill=(10, 8, 6, int(210 * a)), outline=color + (int(255 * a),))
    d.polygon([(x - 3, y), (x, y - 3), (x + 3, y), (x, y + 3)], fill=color + (int(255 * a),))
    ty = cy - bh / 2 + 8 + tam / 2
    k = M.suave((t - .1) / .4)
    T._texto(d, (x, ty), titulo, f, color, "mm", alfa=255 * a * k, track=4)
    if sub:
        T.separador(d, x, ty + tam / 2 + 8, max(tw, sw) / 2 + 30, alfa=200 * a * k, rombo=False)
        T._texto(d, (x, ty + tam / 2 + 22 + int(tam * .28)), sub, fs, (210, 202, 186), "mm", alfa=255 * a * k, track=2)
    if tachar is not None and t > tachar:
        u = M.suave((t - tachar) / .3)
        d.line((x - tw / 2 - 10, ty + 2, x - tw / 2 - 10 + (tw + 20) * u, ty - 4), fill=SANGRE + (int(255 * a),), width=7)
    img.alpha_composite(capa)


def descubierto(img, t, titulo, sub, dur=4.0, y=118):
    """el lugar grande arriba al centro: las letras se separan al entrar (track 1 → 9) con separador y subtítulo."""
    a = M.env(t, dur, .5, .5)
    if a <= 0:
        return
    capa = _capa(); d = ImageDraw.Draw(capa)
    f, fs = T.fuente("SemiBold Condensed", 66), T.fuente("Condensed", 30)
    tr = 1 + 8 * M.suave(t / 1.2)
    tw = T._ancho_track(d, titulo, f, tr)
    _humo_en(img, W / 2, y + 30, tw + 220, 190, a)
    T._texto(d, (W / 2, y), titulo, f, HUESO, "mm", alfa=255 * a, track=tr)
    T.separador(d, W / 2, y + 48, tw / 2 + 60, alfa=230 * a)
    T._texto(d, (W / 2, y + 82), sub, fs, (210, 202, 186), "mm", alfa=255 * a * M.suave((t - .4) / .5), track=4)
    img.alpha_composite(capa)


def _miles(v):
    return f"{int(round(v)):,}".replace(",", " ")


def contador(img, t, xy, etiqueta, claves, dur, tachon=None, color=HUESO):
    """cifra grande que rueda entre claves [(t_local, valor)]; tachon = (t_local, «7 000»): la cifra vieja queda arriba tachada."""
    a = M.env(t, dur, .3, .35)
    if a <= 0:
        return
    v = claves[0][1]
    for (ta, va), (tb, vb) in zip(claves, claves[1:]):
        if t >= ta:
            v = va + (vb - va) * M.suave((t - ta) / max(tb - ta, 1e-3)) if t < tb else vb
    x, y = xy
    k = M.rebote(t / .45)
    capa = _capa(); d = ImageDraw.Draw(capa)
    fN, fE = T.fuente("Bold Condensed", int(104 * (.7 + .3 * k))), T.fuente("SemiBold Condensed", 30)
    _humo_en(img, x, y + 10, 400, 250 if tachon else 210, a)
    T._texto(d, (x, y), _miles(v), fN, color, "mm", alfa=255 * a, track=2)
    T.separador(d, x, y + 62, 140, alfa=220 * a)
    T._texto(d, (x, y + 92), etiqueta, fE, (210, 202, 186), "mm", alfa=255 * a, track=4)
    if tachon and t >= tachon[0]:
        u = M.suave((t - tachon[0]) / .35)
        f2 = T.fuente("SemiBold Condensed", 46)
        T._texto(d, (x, y - 92), tachon[1], f2, (200, 190, 170), "mm", alfa=230 * a * u, track=2)
        tw = T._ancho_track(d, tachon[1], f2, 2)
        d.line((x - tw / 2 - 12, y - 88, x - tw / 2 - 12 + (tw + 24) * M.suave((t - tachon[0] - .2) / .3), y - 98),
               fill=SANGRE + (int(255 * a),), width=7)
    img.alpha_composite(capa)


def _punteada(d, p, q, color, a, paso=12):
    L = math.hypot(q[0] - p[0], q[1] - p[1])
    n = max(1, int(L / paso))
    for i in range(0, n, 2):
        u0, u1 = i / n, min(1, (i + 1) / n)
        d.line((p[0] + (q[0] - p[0]) * u0, p[1] + (q[1] - p[1]) * u0, p[0] + (q[0] - p[0]) * u1, p[1] + (q[1] - p[1]) * u1),
               fill=color + (int(230 * a),), width=3)


def foto(img, t, xy, imagen, titulo, pos, dur=3.0, ancho=360, giro=-3):
    """TARJETA-FOTO anclada (atlas3d_flujo §7.3): foto real con marco hueso, pie en humo y línea punteada al punto 3D."""
    a = M.env(t, dur, .3, .3)
    if a <= 0:
        return
    im = imagen.copy(); im.thumbnail((ancho, int(ancho * 1.6)))
    m, ph = 8, 54
    card = Image.new("RGBA", (im.width + 2 * m, im.height + 2 * m + ph), (14, 12, 10, 240))
    card.alpha_composite(im, (m, m))
    dc = ImageDraw.Draw(card)
    dc.rectangle((1, 1, card.width - 2, card.height - 2), outline=HUESO + (255,), width=3)
    f = T.fuente("SemiBold Condensed", 30)
    T._texto(dc, (card.width / 2, im.height + 2 * m + ph / 2), titulo, f, HUESO, "mm", track=3)
    card = card.rotate(giro, resample=Image.BICUBIC, expand=True)
    if xy is not None:
        capa = _capa(); d = ImageDraw.Draw(capa)
        u = M.suave(t / .35)
        q = (xy[0] + (pos[0] - xy[0]) * u, xy[1] + (pos[1] - xy[1]) * u)
        _punteada(d, xy, q, HUESO, a)
        d.ellipse((xy[0] - 7, xy[1] - 7, xy[0] + 7, xy[1] + 7), fill=HUESO + (int(255 * a),), outline=(20, 14, 10, int(255 * a)), width=2)
        img.alpha_composite(capa)
    s, _ = M.sombra(card, 10, .6)
    M.pegar(img, s, pos[0], pos[1], a, .6 + .4 * M.rebote(t / .45), centro=True)


def _medallon(ret, d_):
    m = 12
    out = Image.new("RGBA", (d_ + 2 * m, d_ + 2 * m), (0, 0, 0, 0))
    dr = ImageDraw.Draw(out)
    dr.ellipse((m - 8, m - 8, m + d_ + 8, m + d_ + 8), fill=(8, 7, 6, 255))
    r = ret.copy(); esc = d_ / min(r.width, r.height)
    r = r.resize((max(1, int(r.width * esc)), max(1, int(r.height * esc))), Image.LANCZOS)
    cara = Image.new("RGBA", (d_, d_), (20, 18, 16, 255)); cara.alpha_composite(r, ((d_ - r.width) // 2, 0))
    mk = Image.new("L", (d_, d_), 0); ImageDraw.Draw(mk).ellipse((0, 0, d_ - 1, d_ - 1), fill=255)
    out.paste(cara, (m, m), mk)
    dr.ellipse((m - 5, m - 5, m + d_ + 5, m + d_ + 5), outline=HUESO + (255,), width=4)
    dr.ellipse((m + 4, m + 4, m + d_ - 4, m + d_ - 4), outline=(150, 140, 120, 200), width=1)
    for ang in (0, 90, 180, 270):
        cx = m + d_ / 2 + math.cos(math.radians(ang)) * (d_ / 2 + 1); cy = m + d_ / 2 + math.sin(math.radians(ang)) * (d_ / 2 + 1)
        dr.polygon([(cx - 8, cy), (cx, cy - 8), (cx + 8, cy), (cx, cy + 8)], fill=(10, 8, 6, 255), outline=HUESO + (255,))
    return out


_medc = {}


def med(img, t, xy, clave, nombre, sub="", dur=3.0, pos=(1500, 300), d_=150, chupa=None):
    """MEDALLÓN con la CARA (R44) en `pos`, con línea punteada a su punto 3D; chupa = t local en que el sello se lo traga
    (se encoge y vuela hasta el punto)."""
    a = M.env(t, dur, .3, .3)
    if a <= 0:
        return
    if clave not in _medc:
        _medc[clave] = _medallon(CARA[clave], d_)
    md = _medc[clave]
    cx, cy = pos
    esc = .55 + .45 * M.rebote(t / .4)
    if chupa is not None and t > chupa and xy is not None:
        u = M.suave((t - chupa) / .6)
        esc *= 1 - .9 * u; cx, cy = cx + (xy[0] - cx) * u, cy + (xy[1] - cy) * u; a *= 1 - .8 * u
    if xy is not None:
        capa = _capa(); d = ImageDraw.Draw(capa)
        u = M.suave(t / .35)
        _punteada(d, xy, (xy[0] + (cx - xy[0]) * u, xy[1] + (cy - xy[1]) * u), HUESO, a)
        d.polygon([(xy[0] - 8, xy[1]), (xy[0], xy[1] - 8), (xy[0] + 8, xy[1]), (xy[0], xy[1] + 8)], fill=(10, 8, 6, int(210 * a)),
                  outline=HUESO + (int(255 * a),))
        img.alpha_composite(capa)
    sh, _ = M.sombra(md, 10, .65)
    M.pegar(img, sh, cx, cy, a, esc, centro=True)
    if a > .02 and esc > .5:
        capa = _capa(); d = ImageDraw.Draw(capa)
        f, fs = T.fuente("SemiBold Condensed", 36), T.fuente("Condensed", 22)
        ny = cy + md.height / 2 * esc - 4
        tw = max(T._ancho_track(d, nombre, f, 4), T._ancho_track(d, sub, fs, 2) if sub else 0)
        _humo_en(img, cx, ny + 26, tw + 90, 92 if sub else 64, a)
        T._texto(d, (cx, ny + 14), nombre, f, HUESO, "mm", alfa=255 * a, track=4)
        if sub:
            T._texto(d, (cx, ny + 46), sub, fs, (210, 202, 186), "mm", alfa=255 * a, track=2)
        img.alpha_composite(capa)


def numerales(img, g, anclas, tiempos, fin):
    """los números romanos I-X sobre cada tablilla, uno por farol que se enciende."""
    rom = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
    capa = _capa(); d = ImageDraw.Draw(capa)
    f = T.fuente("Bold Condensed", 34)
    for i, (xy, t0) in enumerate(zip(anclas, tiempos)):
        t = g - t0
        a = M.env(t, fin - t0, .2, .4)
        if a <= 0 or xy is None:
            continue
        k = M.rebote(t / .35)
        x, y = xy[0], xy[1] - 34 - 14 * k
        d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=(8, 8, 10, int(170 * a)), outline=HIELO + (int(220 * a),), width=2)
        T._texto(d, (x, y + 1), rom[i], f, (236, 244, 255), "mm", alfa=255 * a)
    img.alpha_composite(capa)


def sello(img, t, xy, texto, dur=2.0, color=SANGRE, giro=-10, tam=58):
    a = M.env(t, dur, .05, .35)
    if a <= 0:
        return
    capa = _capa()
    T._sello(capa, xy[0], xy[1], texto, t, color=color, giro=giro, tam=tam)
    if a < 1:
        arr = np.asarray(capa).copy(); arr[..., 3] = (arr[..., 3] * a).astype(np.uint8); capa = Image.fromarray(arr)
    img.alpha_composite(capa)


def cita(img, t, lineas, dur, y=900):
    """frase en dos tiempos [(t_local, texto)] abajo al centro, entre comillas, sobre humo."""
    a = M.env(t, dur, .4, .5)
    if a <= 0:
        return
    capa = _capa(); d = ImageDraw.Draw(capa)
    f = T.fuente("Light Condensed", 48)
    ancho = max(T._ancho_track(d, s, f, 2) for _, s in lineas)
    _humo_en(img, W / 2, y + 34 * (len(lineas) - 1), ancho + 160, 70 + 68 * len(lineas), a)
    for i, (tl, s) in enumerate(lineas):
        k = M.suave((t - tl) / .5)
        T._texto(d, (W / 2, y + i * 66 + 8 * (1 - k)), s, f, HUESO, "mm", alfa=255 * a * k, track=2)
    img.alpha_composite(capa)


def dovahkiin(img, t, dur=1.9):
    """«DOVAHKIIN» susurrado: letras azul hielo que tiemblan con la tierra (UESP, Greybeards)."""
    a = M.env(t, dur, .15, .5)
    if a <= 0:
        return
    capa = _capa(); d = ImageDraw.Draw(capa)
    f = T.fuente("Bold Condensed", 120)
    s = "DOVAHKIIN"
    tr = 6 + 6 * M.suave(t / 1.2)
    CX = 1390                                   # a la derecha del pico (el diorama ocupa el centro-izquierda)
    x0 = CX - (d.textlength(s, font=f) + tr * (len(s) - 1)) / 2
    amp = 5 * math.exp(-1.8 * max(t, 0))
    rng = np.random.default_rng(int(t * 30))
    for i, c in enumerate(s):
        dx, dy = rng.normal(0, amp, 2)
        x = x0 + d.textlength(s[:i], font=f) + tr * i      # con interletraje (sin huecos raros entre O y V)
        d.text((x + dx, 200 + dy), c, font=f, fill=HIELO + (int(240 * a),), anchor="lm")
    halo = capa.filter(ImageFilter.GaussianBlur(14))
    img.alpha_composite(halo); img.alpha_composite(capa)
    c2 = _capa(); d2 = ImageDraw.Draw(c2)
    T._texto(d2, (1390, 290), "SUSURRAN LOS BARBAS GRISES", T.fuente("Condensed", 30), (220, 230, 240), "mm",
             alfa=230 * a * M.suave((t - .3) / .4), track=5)
    img.alpha_composite(c2)


def grito(img, t, nombre, sub, dur=2.2, y=250):
    """nombre del grito grande, con resplandor que estalla al entrar (Cielo despejado: UESP, Throat of the World)."""
    a = M.env(t, dur, .1, .5)
    if a <= 0:
        return
    capa = _capa(); d = ImageDraw.Draw(capa)
    f = T.fuente("Bold Condensed", 92)
    tr = 4 + 14 * M.suave(t / .6)
    T._texto(d, (W / 2, y), nombre, f, (244, 250, 255), "mm", alfa=255 * a, track=tr)
    T.separador(d, W / 2, y + 62, 330, alfa=230 * a, color=HIELO)
    T._texto(d, (W / 2, y + 96), sub, T.fuente("Condensed", 28), (220, 232, 244), "mm", alfa=230 * a, track=5)
    halo = capa.filter(ImageFilter.GaussianBlur(10 + 30 * (1 - M.suave(t / .5))))
    img.alpha_composite(halo); img.alpha_composite(capa)


def pergamino(img, t, dur, cx=W / 2, cy=250, ancho=880):
    """el Pergamino Antiguo (ícono del juego, UESP) se desenrolla desde el centro con brillo, y su nombre debajo."""
    a = M.env(t, dur, .2, .4)
    if a <= 0:
        return
    p = PERG.copy(); p = p.resize((ancho, max(1, int(ancho * PERG.height / PERG.width))), Image.LANCZOS)
    u = .08 + .92 * M.suave(t / .9)
    vis = int(p.width * u)
    rec = p.crop(((p.width - vis) // 2, 0, (p.width + vis) // 2, p.height))
    halo = Image.new("RGBA", (rec.width + 80, rec.height + 80), (0, 0, 0, 0))
    halo.alpha_composite(rec, (40, 40)); halo = halo.filter(ImageFilter.GaussianBlur(18))
    arr = np.asarray(halo).copy(); arr[..., :3] = np.array([255, 230, 160]); halo = Image.fromarray(arr)
    M.pegar(img, halo, cx, cy, a * .8, centro=True)
    M.pegar(img, rec, cx, cy, a, centro=True)
    capa = _capa(); d = ImageDraw.Draw(capa)
    k = M.suave((t - .5) / .4)
    _humo_en(img, cx, cy + 92, 520, 80, a * k)
    T._texto(d, (cx, cy + 92), "PERGAMINO ANTIGUO", T.fuente("SemiBold Condensed", 40), HUESO, "mm", alfa=255 * a * k, track=6)
    img.alpha_composite(capa)


def regla(img, t, base, cima, dur, x_off=-110):
    """regla vertical del pie del macizo a su cima con la cifra que sube 0 → 766 m (dato del juego)."""
    a = M.env(t, dur, .3, .4)
    if a <= 0 or base is None or cima is None:
        return
    capa = _capa(); d = ImageDraw.Draw(capa)
    x = min(base[0], cima[0]) + x_off
    yb, yc = base[1], cima[1] - 6
    alto = max(60, yb - yc)
    yc = yb - alto
    u = M.suave(t / 1.1)
    yt = yb - alto * u
    d.line((x, yb, x, yt), fill=(12, 8, 6, int(200 * a)), width=9)
    d.line((x, yb, x, yt), fill=HUESO + (int(255 * a),), width=5)
    for i in range(11):
        yy = yb - alto * i / 10
        if yy >= yt - 1:
            L = 22 if i % 5 == 0 else 12
            d.line((x - L, yy, x, yy), fill=HUESO + (int(230 * a),), width=3 if i % 5 == 0 else 2)
    _punteada(d, (base[0], yb), (x, yb), HUESO, a * .8)
    _punteada(d, (cima[0], cima[1]), (x, yt), HUESO, a * .8 * u)
    f = T.fuente("Bold Condensed", 64)
    _humo_en(img, x - 150, yt, 270, 120, a)
    T._texto(d, (x - 150, yt - 10), f"{int(round(766 * u))} m", f, HUESO, "mm", alfa=255 * a, track=2)
    T._texto(d, (x - 150, yt + 34), "SOBRE EL MAR", T.fuente("Condensed", 24), (210, 202, 186), "mm", alfa=255 * a, track=4)
    img.alpha_composite(capa)


def ficha(img, t, dur, x=1530, y=760):
    """«archivos del juego»: ficha de datos con la altura de la cumbre (Creation Kit, según UESP)."""
    a = M.env(t, dur, .3, .4)
    if a <= 0:
        return
    capa = _capa(); d = ImageDraw.Draw(capa)
    _humo_en(img, x, y, 560, 230, a)
    T._texto(d, (x, y - 70), "ARCHIVOS DEL JUEGO", T.fuente("SemiBold Condensed", 34), HUESO, "mm", alfa=255 * a, track=5)
    T.separador(d, x, y - 40, 200, alfa=220 * a)
    filas = [("LUGAR", "GARGANTA DEL MUNDO"), ("PUNTO", "CUMBRE"), ("ALTURA", "766,5 m")]
    for i, (k, v) in enumerate(filas):
        u = M.suave((t - .25 - i * .25) / .3)
        fy = y - 6 + i * 40
        T._texto(d, (x - 230, fy), k, T.fuente("Condensed", 26), (170, 162, 146), "lm", alfa=255 * a * u, track=3)
        T._texto(d, (x + 230, fy), v, T.fuente("SemiBold Condensed", 30), HUESO if i < 2 else (255, 236, 190), "rm",
                 alfa=255 * a * u, track=2)
    img.alpha_composite(capa)


def lista(img, t, filas, dur, x=330, y=330):
    """recapitulación como menú del juego: cifra grande + concepto, una por palabra de la voz [(t_local, cifra, texto)]."""
    a = M.env(t, dur, .3, .4)
    if a <= 0:
        return
    capa = _capa(); d = ImageDraw.Draw(capa)
    _humo_en(img, x, y + 100, 520, 140 + 110 * len(filas), a)
    for i, (tl, num, txt) in enumerate(filas):
        u = M.suave((t - tl) / .35)
        if u <= 0:
            continue
        fy = y + i * 110 + 12 * (1 - u)
        T._texto(d, (x - 120, fy), num, T.fuente("Bold Condensed", 84), HUESO, "rm", alfa=255 * a * u, track=1)
        T._texto(d, (x - 96, fy + 4), txt, T.fuente("SemiBold Condensed", 38), (220, 212, 196), "lm", alfa=255 * a * u, track=4)
        if i < len(filas) - 1:
            T.separador(d, x, fy + 56, 200, alfa=160 * a * u, rombo=False)
    img.alpha_composite(capa)


def insignia(img, g):
    a = M.env(g - .5, TOTAL - 3.8, .6, .5)
    if a <= 0:
        return
    capa = _capa(); d = ImageDraw.Draw(capa)
    T._texto(d, (60, 58), "CRÓNICAS DE TAMRIEL", T.fuente("SemiBold Condensed", 28), HUESO, "lm", alfa=235 * a, track=5)
    T.separador(d, 60 + 150, 84, 150, alfa=160 * a, rombo=False)
    T._texto(d, (60, 106), "SKYRIM · KIT ATLAS 3D", T.fuente("Condensed", 22), (200, 192, 176), "lm", alfa=200 * a, track=4)
    T._texto(d, (60, H - 40), "Mapa original y datos: UESP (SR-map-Skyrim)", T.fuente("Condensed", 20), (200, 192, 176), "lm",
             alfa=140 * a, track=1)
    img.alpha_composite(capa)


def fin(img, t):
    a = M.env(t, TOTAL, .7, .01)
    if a <= 0:
        return
    capa = Image.new("RGBA", (W, H), (6, 6, 8, int(200 * a)))
    d = ImageDraw.Draw(capa)
    f1 = T.fuente("SemiBold Condensed", 84)
    T._texto(d, (W / 2, 470), "LA GARGANTA DEL MUNDO", f1, HUESO, "mm", alfa=255 * a, track=8)
    T.separador(d, W / 2, 530, 420, alfa=230 * a)
    T._texto(d, (W / 2, 578), "CRÓNICAS DE TAMRIEL · KIT ATLAS 3D · PRUEBA", T.fuente("Condensed", 30), (210, 202, 186), "mm",
             alfa=240 * a, track=6)
    img.alpha_composite(capa)


# ------------------------------------------------------------------ guion visual (segundos globales)
T_TIE = w(6, "tiembla")
T_VOZ = w(7, "voz")


def capa2d(img, g, A):
    insignia(img, g)
    # ---- A · la montaña sagrada
    cita(img, g - w(0, "respiró", -.1), [(0, "«POR ELLA RESPIRÓ EL CIELO…»"), (w(0, "nacieron") - w(0, "respiró"), "…Y ASÍ NACIERON LOS HOMBRES»")],
         dur=w(0, "Garganta") - w(0, "respiró", -.1) - .2)
    descubierto(img, g - w(0, "Garganta", -.15), "GARGANTA DEL MUNDO", "LA MONTAÑA SAGRADA DE SKYRIM",
                dur=w(1, "Carrera") - w(0, "Garganta", -.15) - .3)
    rot(img, g - w(1, "Carrera", -.1), A("carrera"), "CARRERA BLANCA", "LA MONTAÑA, AL SURESTE", dur=2.4, lado="arriba", tam=34)
    rot(img, g - w(1, "alta", -.15), A("cumbre"), "LA MÁS ALTA DE SKYRIM", None, dur=w(1, "Desde") - w(1, "alta", -.15), lado="arriba",
        linea=40, tam=38)
    fA = LISTA["A_cumbre"][1] - .2
    rot(img, g - w(1, "Soledad", -.05), A("soledad"), "SOLEDAD", None, dur=fA - w(1, "Soledad", -.05), lado="abajo", linea=30, tam=34)
    rot(img, g - w(1, "Ventalia", -.05), A("ventalia"), "VENTALIA", None, dur=fA - w(1, "Ventalia", -.05), lado="abajo", linea=30, tam=34)
    for k, (an, nom) in enumerate((("carrera", "CARRERA BLANCA"), ("amanecer", "AMANECER"), ("hibernalia", "HIBERNALIA"))):
        rot(img, g - w(1, "Medio", .1 + .25 * k), A(an), nom, None, dur=fA - w(1, "Medio", .1 + .25 * k), lado="abajo", linea=24, tam=26,
            color=(220, 212, 196))
    # ---- B · los 7000 escalones
    rot(img, g - w(2, "Ivarstead", -.1), A("ivarstead"), "IVARSTEAD", "AQUÍ EMPIEZA LA SUBIDA", dur=w(2, "7") - w(2, "Ivarstead", -.1) + .3,
        lado="arriba", linea=50, tam=38)
    t7 = w(2, "7", -.1)
    contador(img, g - t7, (1560, 330), "ESCALONES", [(0, 7000), (w(3, "juego", .3) - t7, 7000), (w(3, "732") - t7 + .2, 732)],
             dur=LISTA["B_escalones"][1] - t7 - .1, tachon=(w(3, "732") - t7 + .25, "7 000"))
    rot(img, g - w(3, "juran", -.1), (1560, 520), "SEGÚN EL PUEBLO", None, dur=w(3, "juego") - w(3, "juran", -.1), lado="abajo", linea=8, tam=28)
    rot(img, g - w(3, "juego", -.05), (1560, 520), "LOS QUE SE VEN EN EL JUEGO", None, dur=LISTA["B_escalones"][1] - w(3, "juego", -.05) - .1,
        lado="abajo", linea=8, tam=28)
    # ---- C · 7000 pasos = Carrera Blanca
    tP = w(4, "7000", -.05)
    tPla = w(4, "plaza")
    contador(img, g - tP, (1560, 330), "PASOS", [(0, 0), (tPla + .2 - tP, 7000)], dur=LISTA["C_pasos"][1] - tP - .1)
    rot(img, g - w(4, "Alto", -.1), A("hrothgar"), "ALTO HROTHGAR", "SALIDA", dur=2.2, lado="arriba", linea=40, tam=32)
    rot(img, g - w(4, "cima", -.25), A("cima"), "CIMA", None, dur=1.9, lado="arriba", linea=30, tam=40, tachar=.35)
    rot(img, g - (tPla + .15), A("carrera"), "PLAZA DE CARRERA BLANCA", "LLEGADA", dur=LISTA["C_pasos"][1] - tPla - .2, lado="arriba",
        linea=40, tam=34)
    # ---- D · diez tablillas y un troll
    tD, tG = w(5, "diez"), w(5, "grabadas")
    tiempos = [tD + (tG + .6 - tD) * i / 9 for i in range(10)]
    numerales(img, g, [A(f"t{i}") for i in range(10)], tiempos, LISTA["D_tablillas"][1] - .1)
    foto(img, g - (tG - .1), A("t4"), FOTO["tablilla"], "TABLILLA GRABADA", (330, 560), dur=w(5, "troll") - tG - .1, ancho=250, giro=3)
    tT = w(5, "troll", -.1)
    foto(img, g - tT, A("troll"), FOTO["troll"], "TROLL DE ESCARCHA", (1500, 520), dur=LISTA["D_tablillas"][1] - tT - .1, ancho=380)
    sello(img, g - w(5, "ninguna", -.4), (1500, 760), "TABLILLAS LEÍDAS: 0 / 10", dur=LISTA["D_tablillas"][1] - w(5, "ninguna", -.4) - .1,
          tam=40, giro=-8)
    # ---- E · Barbas Grises, el Thu'um y Paarthurnax
    rot(img, g - w(6, "Alto", -.1), A("hrothgar"), "ALTO HROTHGAR", None, dur=w(6, "Barbas") - w(6, "Alto", -.1), lado="arriba", linea=50, tam=36)
    med(img, g - w(6, "Barbas", -.2), A("hrothgar"), "barbas", "LOS BARBAS GRISES", "CASI NUNCA HABLAN", dur=T_TIE - w(6, "Barbas", -.2) - .2,
        pos=(1520, 360))
    dovahkiin(img, g - T_TIE)
    rot(img, g - w(7, "ventisca", -.15), A("cumbre"), "VENTISCA", "SOLO SE ABRE CON LA VOZ", dur=T_VOZ - w(7, "ventisca", -.15),
        lado="arriba", linea=60, tam=38, color=(230, 240, 250))
    grito(img, g - (T_VOZ - .05), "CIELO DESPEJADO", "EL GRITO QUE ABRE EL PASO", dur=w(7, "Paarthurnax") - T_VOZ - .4)
    tPa = w(7, "Paarthurnax", -.25)
    med(img, g - tPa, A("cumbre"), "paarthurnax", "PAARTHURNAX", "MAESTRO DE LOS BARBAS GRISES", dur=LISTA["E_diorama"][1] - tPa - .1,
        pos=(1440, 330), d_=180)
    sello(img, g - w(7, "dragón", -.1), (1440, 620), "UN DRAGÓN.", dur=LISTA["E_diorama"][1] - w(7, "dragón", -.1) - .1, tam=56, giro=-7)
    # ---- F · la herida del tiempo
    rot(img, g - w(8, "antiguos", -.1), A("heroes"), "LOS ANTIGUOS NÓRDICOS", "GORMLAITH · HAKON · FELLDIR", dur=w(8, "Alduin") - w(8, "antiguos", -.1),
        lado="arriba", linea=60, tam=36)
    tAl = w(8, "Alduin", -.25)
    med(img, g - tAl, A("cumbre"), "alduin", "ALDUIN", "EL DEVORADOR DE MUNDOS", dur=w(8, "futuro") - tAl + .8, pos=(1460, 320),
        d_=170, chupa=w(8, "futuro") - tAl)
    pergamino(img, g - w(8, "pergamino", -.2), dur=w(8, "herida") - w(8, "pergamino", -.2))
    tH = w(8, "herida", -.15)
    foto(img, g - tH, A("cumbre"), FOTO["herida"], "LA HERIDA DEL TIEMPO", (1440, 330), dur=LISTA["F_herida"][1] - tH - .1, ancho=460, giro=2)
    # ---- G · 766 metros, recapitulación y cierre
    ficha(img, g - w(9, "archivos", -.1), dur=w(10, "10") - w(9, "archivos", -.1) - .2)
    regla(img, g - w(9, "766", -.2), A("pie"), A("tope"), dur=w(10, "10") - w(9, "766", -.2) - .2)
    t10 = w(10, "10", -.1)
    lista(img, g - t10, [(0, "10", "TABLILLAS"), (w(10, "700") - t10, "700", "ESCALONES"), (w(10, "dragón") - t10, "1", "DRAGÓN QUE TE INVITA A MEDITAR")],
          dur=w(10, "Nada") - t10 + .2, x=380, y=330)
    sello(img, g - w(10, "cerro", -.05), (W / 2, H / 2 + 120), "CERRO DE 700 M", dur=FR[10]["inicio"] + FR[10]["dur"] - w(10, "cerro", -.05) + .3,
          tam=70, giro=-9)
    fin(img, g - (FR[10]["inicio"] + FR[10]["dur"] + .25))


# ------------------------------------------------------------------ video
class Tramo:
    def __init__(self, desde, hasta, nombre, trans):
        self.desde, self.hasta, self.nombre, self.trans = desde, hasta, nombre, trans
        self.cap = cv2.VideoCapture(os.path.join(AQUI, "atlas", "render", nombre + ".mp4"))
        self.an = json.load(open(os.path.join(AQUI, "atlas", "render", nombre + ".anclas.json")))["anclas"]
        self.i = -1
        self.fr = None

    def cuadro(self, g):
        k = int(round((g - self.desde) * FPS))
        k = max(0, min(k, len(self.an) - 1))
        while self.i < k:
            ok, f = self.cap.read()
            if not ok:
                break
            self.fr = f; self.i += 1
        return self.fr, self.an[min(k, len(self.an) - 1)]


def zoom_blur(fr, k):
    if k <= 0:
        return fr
    s = 1 + .35 * k
    h, w_ = fr.shape[:2]
    m = cv2.getRotationMatrix2D((w_ / 2, h / 2), 0, s)
    z = cv2.warpAffine(fr, m, (w_, h), borderMode=cv2.BORDER_REFLECT)
    return cv2.GaussianBlur(z, (0, 0), 1 + 14 * k)


_YY, _XX = np.mgrid[0:H, 0:W].astype(np.float32)


def thuum(fr, t, centro, fuerza=1.0):
    """★ onda del Thu'um (2D): anillo de desplazamiento radial que sale del punto + sacudida que se apaga (t local)."""
    if t < 0 or t > 1.8:
        return fr
    cx, cy = centro if centro else (W / 2, H / 2)
    dx, dy = _XX - cx, _YY - cy
    r = np.sqrt(dx * dx + dy * dy) + 1e-3
    out = fr
    for k, retraso in enumerate((0, .25)):
        tt = t - retraso
        if 0 <= tt <= 1.3:
            R = 1500 * tt
            amp = 16 * fuerza * (1 - tt / 1.3)
            desp = amp * np.exp(-((r - R) / 70) ** 2) * np.sin((r - R) / 18)
            out = cv2.remap(out, _XX - dx / r * desp, _YY - dy / r * desp, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    a = 14 * fuerza * math.exp(-2.2 * t)
    sx, sy = a * math.sin(t * 61), a * math.cos(t * 47)
    m = np.float32([[1.03, 0, -W * .015 + sx], [0, 1.03, -H * .015 + sy]])
    return cv2.warpAffine(out, m, (W, H), borderMode=cv2.BORDER_REFLECT)


def componer(g, tramos, ultimo):
    tr = next(t for t in tramos if t.desde <= g < t.hasta + 1e-6)
    fr, an = tr.cuadro(g)

    def A(i):
        v = an.get(i)
        return (v[0], v[1]) if v and v[2] else None
    cerca = tr.nombre not in ("A_cumbre", "G_cerro")
    fr = M.gradacion(M.tiltshift(fr, .7 if cerca else .45), calor=.035)
    dentro = g - tr.desde
    Tt = .6 if tr.trans == "empalme" else .45
    if dentro < Tt and tr.trans and ultimo.get("prev") is not None:
        k = M.suave(dentro / Tt)
        if tr.trans == "empalme":
            fr = cv2.addWeighted(ultimo["prev"], 1 - k, fr, k, 0)
        else:
            a = zoom_blur(ultimo["prev"], .6 + .4 * k)
            b = zoom_blur(fr, (1 - k) * .7) if k < 1 else fr
            fr = cv2.addWeighted(a, 1 - k, b, k, 0)
    else:
        ultimo["prev"] = fr
    if tr.nombre == "E_diorama":
        fr = thuum(fr, g - T_TIE, A("hrothgar"))
        fr = thuum(fr, g - T_VOZ, A("cumbre"), fuerza=.55)
    img = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert("RGBA")
    capa2d(img, g, A)
    return cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)


def video(destino):
    tramos = [Tramo(*t) for t in TRAMOS]
    p = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-framerate", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", destino],
                         stdin=subprocess.PIPE)
    ultimo = {}
    n = int(TOTAL * FPS)
    for i in range(n):
        p.stdin.write(componer(i / FPS, tramos, ultimo).tobytes())
        if i % 300 == 0:
            print(f"  {i}/{n}", flush=True)
    p.stdin.close(); p.wait()


# ------------------------------------------------------------------ audio
SR = 48000


def cargar(ruta):
    import librosa
    y, _ = librosa.load(ruta, sr=SR, mono=False)
    if y.ndim == 1:
        y = np.stack([y, y])
    return y.astype(np.float32)


def sin_silencio(y, umbral=.01):
    e = np.abs(y).max(0)
    i = int(np.argmax(e > umbral * e.max()))
    return y[:, i:]


def audio(destino):
    n = int(TOTAL * SR)
    t = np.arange(n) / SR
    voz = np.zeros((2, n), np.float32)
    for f in FR:
        y = cargar(os.path.join(AQUI, "voz", f"f{f['i']:02d}.wav"))
        a = int(f["inicio"] * SR); voz[:, a:a + y.shape[1]] += y[:, :n - a]
    voz *= 10 ** (-1 / 20) / (np.abs(voz).max() + 1e-6)

    def largo(m):
        return m[:, :n] if m.shape[1] >= n else np.pad(m, ((0, 0), (0, n - m.shape[1])))
    # OST oficial de Skyrim (sin canto: _canto.json): Distant Horizons para el viaje y Peace of Akatosh desde que sube el diorama
    m1 = largo(sin_silencio(cargar(os.path.join(OST, "distant_horizons.wav"))))
    m2 = sin_silencio(cargar(os.path.join(OST, "peace_of_akatosh.wav")))
    c = LISTA["E_diorama"][0] - .8
    m2 = largo(np.pad(m2, ((0, 0), (int(c * SR), 0))))
    k2 = np.clip((t - c) / 2.5, 0, 1)
    mus = m1 / (np.abs(m1).max() + 1e-6) * (1 - k2) + m2 / (np.abs(m2).max() + 1e-6) * k2
    env = np.convolve(np.abs(voz).mean(0), np.ones(int(.25 * SR)) / int(.25 * SR), mode="same")
    duck = 1 - .55 * np.clip(env / (env.max() * .08 + 1e-6), 0, 1)
    mus *= .50 * duck * np.clip(t / 1.5, 0, 1) * np.clip((TOTAL - t) / 3.0, 0, 1)
    sfx = np.zeros((2, n), np.float32)

    def pon(nombre, tg, vol=.5, dur=None):
        ruta = os.path.join(SFXD, nombre + ".mp3")
        if not os.path.exists(ruta):
            print("  falta SFX", nombre); return
        y = cargar(ruta)
        if dur:
            m_ = min(y.shape[1], int(dur * SR))
            y = y[:, :m_] * np.clip((dur - np.arange(m_) / SR) / .4, 0, 1)
        a = int(tg * SR)
        if a >= n or a < 0:
            return
        sfx[:, a:a + y.shape[1]] += (y[:, :n - a] / (np.abs(y).max() + 1e-6)) * vol
    # A
    pon("wow_tres_noches__nieve", w(0, "respiró", -.3), .45, dur=3.4)                # el cielo «respira» sobre la montaña
    pon("terror_ben_drowned__piedra", w(0, "Garganta", -.1), .42)                    # sube el macizo
    pon("tequisquiapan__whoosh_1", w(1, "Carrera", -.1), .32)                        # flecha desde Carrera Blanca
    pon("terror_ben_drowned__piedra", w(1, "alta", -.1), .3)                         # la losa se estira
    for k, p_ in enumerate(("Soledad", "Ventalia", "Medio")):
        pon("duo_promo_60__whoosh_a", w(1, p_, -.15), .24)                           # miradas
    pon("duo_promo_60__whoosh_a", LISTA["B_escalones"][0] - .15, .3)                 # zambullida
    # B
    pon("guason_fumado__llegada", w(2, "Ivarstead", -.1), .22)
    pon("historia_aztecas__pasos_1", w(2, "toman"), .4, dur=2.6)
    pon("duo_promo_60__boton", w(2, "7", -.1), .4)
    pon("tes_misiones_nunca__sello", w(3, "732") + .25, .5)
    # C
    pon("wow_tres_noches__pasos_nieve", w(4, "7000"), .95, dur=w(4, "plaza") - w(4, "7000") + .4)   # «caminas siete mil pasos»
    pon("terror_ben_drowned__piedra", w(4, "cima"), .3)
    pon("tequisquiapan__sello_2", w(4, "plaza") + .2, .45)
    # D
    pon("ramses_ii__tablilla_arcilla", w(5, "diez"), .4)
    for k in range(0, 10, 2):
        pon("historia_aztecas__piedra", w(5, "diez") + (w(5, "grabadas") + .6 - w(5, "diez")) * k / 9, .16)
    pon("agotado_cortisol__villano", w(5, "troll", -.1), .32)
    pon("tes_misiones_nunca__sello", w(5, "ninguna", -.4) + .05, .5)
    # E
    pon("duo_promo_60__whoosh_a", LISTA["E_diorama"][0] - .15, .3)
    pon("caxcan_mixton__derrumbe", LISTA["E_diorama"][0] + .5, .4, dur=4.4)          # sube el diorama
    pon("tes_pierdes_siempre__trueno", T_TIE - .05, .6)                              # «tiembla la tierra»
    pon("tes_cosas_nunca__fus", T_TIE, .42)
    pon("duo_promo_60__whoosh_a", w(7, "más") + .4, .3)                              # baja el diorama
    pon("wow_tres_noches__nieve", w(7, "ventisca", -.6), 1.1, dur=T_VOZ - w(7, "ventisca", -.6) + .6)    # la ventisca
    pon("tes_cosas_nunca__fus", T_VOZ - .05, .55)                                    # «se abre con la Voz»
    pon("er_radagon_atrocidades__campana", w(7, "Paarthurnax", -.25), .28)
    pon("tes_misiones_nunca__sello", w(7, "dragón"), .45)
    # F
    for k in range(3):
        pon("guason_fumado__llegada", w(8, "antiguos") + k * .28, .18)
    pon("wow_tres_noches__portal", w(8, "futuro", -.2), .35, dur=2.0)
    pon("wow_estofado_poniente__pergamino", w(8, "pergamino", -.2), .45)
    # G
    pon("duo_promo_60__whoosh_a", w(9, "766", -.2), .25)
    for p_ in (("10", 1), ("700", 1), ("dragón", 1)):
        pon("duo_promo_60__tarjeta", w(10, p_[0], -.1, p_[1]), .3)
    pon("mods_ia_fusion__sello", w(10, "cerro", -.05), .55)
    pon("er_radagon_atrocidades__campana", FR[10]["inicio"] + FR[10]["dur"] + .25, .4)
    mezcla = voz + mus + sfx
    k = max(1.0, np.abs(mezcla).max() / .97)
    mezcla /= k
    sf.write(destino, mezcla.T, SR)
    if os.environ.get("FAB_PISTAS"):              # verificación: pistas sueltas (misma escala que la mezcla)
        for nom, x in (("voz", voz), ("musica", mus), ("sfx", sfx)):
            sf.write(destino.replace(".wav", f"_{nom}.wav"), (x / k).T, SR)


if __name__ == "__main__":
    a = sys.argv[1:]
    sal = os.path.join(AQUI, "salida"); os.makedirs(sal, exist_ok=True)
    if "--cuadros" in a:
        ts = [float(x) for x in a[a.index("--cuadros") + 1:]]
        tramos = [Tramo(*t) for t in TRAMOS]
        os.makedirs(os.path.join(AQUI, "atlas", "rev_montaje"), exist_ok=True)
        for g in ts:
            for tr in tramos:
                tr.cap.set(cv2.CAP_PROP_POS_FRAMES, 0); tr.i = -1
            fr = componer(g, tramos, {})
            cv2.imwrite(os.path.join(AQUI, "atlas", "rev_montaje", f"m_{g:05.1f}.jpg"), fr)
        sys.exit()
    wav = os.path.join(sal, "mezcla.wav")
    audio(wav)
    print("audio listo", flush=True)
    if "--audio" not in a:
        video(os.path.join(sal, "_video.mp4"))
    final = os.path.join(sal, "atlas_tamriel_PRUEBA.mp4")
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", os.path.join(sal, "_video.mp4"), "-i", wav, "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "256k", "-shortest", "-movflags", "+faststart", final], check=True)
    print("PRUEBA:", final)
