# -*- coding: utf-8 -*-
"""Montaje de la DEMO del Kit Atlas 3D en Radio Yermo (2-dic-2026): une las 7 tomas 3D (atlas/render/*.mp4), pone la
INTERFAZ DEL PIP-BOY anclada a los puntos 3D (atlas/render/*.anclas.json; piezas de nucleo/mg_fo.py + marcadores propios),
acabado de pantalla de fósforo (brillo, viñeta, líneas de barrido, encendido y apagado de CRT) y mezcla voz del Locutor
(modo B, con la sintonía) + OST de Fallout 3 + SFX → salida/atlas_yermo_PRUEBA.mp4 (1080p).

    python videos/_atlas_yermo/montaje.py [--audio] [--cuadros 12.5 30 ...]
--audio solo rehace la mezcla; --cuadros saca JPEG de esos segundos (revisión) sin hacer el video.
"""
import json
import math
import os
import subprocess
import sys

import cv2
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
sys.path.insert(0, AQUI)
import mg_fo as F  # noqa: E402
from linea import FR, INI, FIN, TOTAL, SINT, W as w, WE  # noqa: E402

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
FPS, ANCHO, ALTO = 30, 1920, 1080
SFXD = r"E:\FabricaAnimaciones\sfx_biblioteca"
OST = os.path.join(RAIZ, "videos", "fo_yermo_capital", "audio", "ost")
PEG = os.path.join(RAIZ, "videos", "fo_yermo_capital", "pegatinas")
IMG = os.path.join(AQUI, "img")
LST = json.load(open(os.path.join(AQUI, "atlas", "tomas", "_lista.json"), encoding="utf-8"))
B = LST["cortes"]
TOMAS = list(LST["tomas"].items())
PRIME = LST["prime"]
VERDE, VERDE_T, FONDO, ROJO, BLANCO, APAGADO = F.VERDE, F.VERDE_T, F.FONDO, F.ROJO, F.BLANCO, F.APAGADO
CIAN, RAD, ACERO, AMBAR = (88, 214, 255), (157, 255, 58), (159, 208, 255), (255, 192, 74)


def suave(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def env(t, dur, ent=.25, sal=.3):
    if t < 0 or t > dur:
        return 0.0
    return min(1.0, t / ent if ent else 1, (dur - t) / sal if sal else 1)


# ------------------------------------------------------------------ piezas 2D
def pega(img, arr, x, y, anc="lt", fondo=False):
    """compone un BGRA de mg_fo en (x, y) con ancla l/c/r + t/m/b; `fondo` = sombra verde oscura difusa detrás (avisos del
    HUD, que no traen caja y sobre el mapa claro no se leían)."""
    if arr is None or arr.shape[0] < 3:
        return
    if fondo:
        al = cv2.dilate(arr[..., 3], np.ones((31, 31), np.uint8))
        al = cv2.GaussianBlur(al, (0, 0), 14).astype(np.float32) * .78
        som = np.zeros_like(arr); som[..., :3] = FONDO[::-1]; som[..., 3] = al.astype(np.uint8)
        pega(img, som, x, y, anc)
    im = Image.fromarray(arr[..., [2, 1, 0, 3]])
    ox = {"l": 0, "c": im.width // 2, "r": im.width}[anc[0]]
    oy = {"t": 0, "m": im.height // 2, "b": im.height}[anc[1]]
    img.alpha_composite(im, (int(x - ox), int(y - oy)))


class Pieza:
    def __init__(self, t0, t1, fn, x, y, anc="lt", marcas=(), fondo=False):
        self.t0, self.t1, self.fn, self.x, self.y, self.anc, self.fondo = t0, t1, fn, x, y, anc, fondo
        self.marcas = [m - t0 for m in marcas]

    def dibuja(self, img, g):
        if self.t0 <= g < self.t1:
            pega(img, self.fn(g - self.t0, self.t1 - self.t0, self.marcas), self.x, self.y, self.anc, self.fondo)


_PEG = {}


def pegatina(nombre, titulo, tam, giro=-4.0):
    ruta = os.path.join(IMG, nombre + ".png")
    if not os.path.exists(ruta):
        ruta = os.path.join(PEG, nombre + ".png")
    return F.pegatina(ruta, titulo, tam=tam, giro=giro)


def fb(t, peso="Bold Condensed"):
    return F.fuente("b", t, peso)


def texto(d, xy, s, f, color, a, anc="la"):
    F._txt(d, xy, s, f, color, anc, int(255 * a))


def marcador(img, g, t0, t1, p, titulo, sub=None, color=VERDE, lado="arriba", largo=90, t_sub=None):
    """marcador del mapa del Pip-Boy anclado a un punto 3D: escuadras que se cierran sobre el punto, rombo, línea y rótulo."""
    if p is None or not (t0 <= g < t1):
        return
    t, a = g - t0, env(g - t0, t1 - t0, .25, .3)
    x, y = p
    d = ImageDraw.Draw(img)
    s = 46 - 26 * suave(t / .35)                                     # escuadras que se cierran
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = x + sx * s, y + sy * s
            d.line([(cx, cy - sy * 12), (cx, cy), (cx - sx * 12, cy)], fill=color + (int(255 * a),), width=3)
    r = 7
    d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=color + (int(255 * a),))
    k = suave((t - .12) / .3)
    dy = -1 if lado == "arriba" else 1
    y2 = y + dy * (26 + largo * k)
    d.line([(x, y + dy * 24), (x, y2)], fill=color + (int(220 * a),), width=2)
    if k > .3:
        f = fb(40)
        tw = d.textlength(titulo, font=f)
        xt = min(max(x, tw / 2 + 40), ANCHO - tw / 2 - 40)
        yt = y2 - 26 if lado == "arriba" else y2 + 24
        if sub:
            yt -= (34 if lado == "arriba" else 0)
        vis = titulo[:int(max(0, (t - .2) * 70))]
        caja = (xt - tw / 2 - 14, yt - 26, xt + tw / 2 + 14, yt + 24)
        d.rectangle(caja, fill=FONDO + (int(170 * a),))
        d.line([(caja[0], caja[3]), (caja[2], caja[3])], fill=color + (int(255 * a),), width=2)
        texto(d, (xt - tw / 2, yt), vis, f, color, a, "lm")
        if sub and g >= (t_sub if t_sub else t0 + .5):
            ks = env(g - (t_sub if t_sub else t0 + .5), t1 - (t_sub if t_sub else t0 + .5), .25, .3)
            fs = fb(30, "SemiBold Condensed")
            texto(d, (xt, yt + 46), sub, fs, color, ks * a, "mm")


def reticula(img, g, t0, t1):
    """«visto desde arriba»: mira cenital del Pip-Boy (cruz, escuadras grandes, VISTA CENITAL y la brújula)."""
    if not (t0 <= g < t1):
        return
    t, a = g - t0, env(g - t0, t1 - t0, .3, .4)
    d = ImageDraw.Draw(img)
    cx, cy = ANCHO // 2, ALTO // 2
    R = 380 - 60 * suave(t / .6)
    c = VERDE + (int(200 * a),)
    for sx in (-1, 1):
        for sy in (-1, 1):
            pts = [(cx + sx * R * 1.5, cy + sy * (R - 70)), (cx + sx * R * 1.5, cy + sy * R), (cx + sx * (R * 1.5 - 70), cy + sy * R)]
            d.line([(x + 3, y + 3) for x, y in pts], fill=(0, 10, 0, int(150 * a)), width=7)
            d.line(pts, fill=VERDE + (int(255 * a),), width=7)
    for k in range(-6, 7):
        L = 22 if k % 3 == 0 else 10
        d.line([(cx + k * 40, cy - L), (cx + k * 40, cy + L)], fill=VERDE + (int(120 * a),), width=2)
    d.line([(cx - 260, cy), (cx + 260, cy)], fill=VERDE + (int(120 * a),), width=1)
    d.line([(cx, cy - 160), (cx, cy + 160)], fill=VERDE + (int(120 * a),), width=1)
    texto(d, (cx, cy - R - 30), "VISTA CENITAL", fb(42), VERDE, a, "mm")
    xn, yn = cx + R * 1.5 - 30, cy - R + 30
    texto(d, (xn - 22, yn), "N", fb(34), VERDE, a, "rm")
    d.polygon([(xn, yn - 14), (xn + 11, yn + 10), (xn - 11, yn + 10)], fill=VERDE + (int(255 * a),))


def cita(img, g, t0, t1, frase, autor, y=850):
    if not (t0 <= g < t1):
        return
    t, a = g - t0, env(g - t0, t1 - t0, .3, .35)
    f, fa_ = fb(54), fb(30, "SemiBold Condensed")
    d0 = ImageDraw.Draw(img)
    tw = d0.textlength(frase, font=f)
    pw, ph = int(tw + 120), 160
    pan, M = F._panel(pw, ph, alfa=.8)
    d = ImageDraw.Draw(pan)
    vis = frase[:int(max(0, (t - .15) * 45))]
    texto(d, (M + 60, M + 58), vis, f, BLANCO, 1.0, "lm")
    texto(d, (M + pw - 40, M + 122), autor, fa_, VERDE, suave((t - .6) / .3), "rm")
    d.line([(M + 30, M + 18), (M + 30, M + ph - 18)], fill=VERDE + (255,), width=4)
    arr = np.array(pan); arr[..., 3] = (arr[..., 3] * a).astype(np.uint8)
    img.alpha_composite(Image.fromarray(arr), (int(ANCHO / 2 - pan.width / 2), int(y - pan.height / 2)))


def sello(img, g, t0, t1, linea1, linea2, color, xy, giro=-8, tachar=None):
    """sello de goma del Pip-Boy (rectángulo doble); `tachar` = (texto, t) palabra anterior que se tacha antes."""
    if not (t0 <= g < t1):
        return
    t, a = g - t0, env(g - t0, t1 - t0, .05, .3)
    f1, f2 = fb(92, "Bold Condensed"), fb(38, "SemiBold Condensed")
    d0 = ImageDraw.Draw(img)
    tw = max(d0.textlength(linea1, font=f1), d0.textlength(linea2, font=f2)) + 80
    lien = Image.new("RGBA", (int(tw) + 40, 220), (0, 0, 0, 0))
    d = ImageDraw.Draw(lien)
    W_, H_ = lien.size
    d.rectangle((10, 10, W_ - 10, H_ - 10), outline=color + (255,), width=8)
    d.rectangle((24, 24, W_ - 24, H_ - 24), outline=color + (200,), width=3)
    d.text((W_ / 2, 92), linea1, font=f1, fill=color + (255,), anchor="mm")
    d.text((W_ / 2, 166), linea2, font=f2, fill=color + (255,), anchor="mm")
    k = 1.5 - .5 * suave(t / .14)
    lien = lien.rotate(giro, resample=Image.BICUBIC, expand=True)
    lien = lien.resize((int(lien.width * k), int(lien.height * k)), Image.BILINEAR)
    arr = np.array(lien); arr[..., 3] = (arr[..., 3] * a * min(1, t / .06 + .2)).astype(np.uint8)
    img.alpha_composite(Image.fromarray(arr), (int(xy[0] - lien.width / 2), int(xy[1] - lien.height / 2)))


def barra_enemigo(img, g, t0, t1, nombre, vida):
    """nombre del enemigo en rojo con su barra (V.A.T.S.), `vida(g)` 0-1."""
    if not (t0 <= g < t1):
        return
    a = env(g - t0, t1 - t0, .25, .4)
    d = ImageDraw.Draw(img)
    cx, y = 1560, 140
    texto(d, (cx, y), nombre, fb(56), ROJO, a, "mm")
    x0, x1, by = cx - 230, cx + 230, y + 40
    d.rectangle((x0, by, x1, by + 14), fill=(70, 18, 12, int(170 * a)))
    d.rectangle((x0, by, x0 + (x1 - x0) * max(0.0, vida(g)), by + 14), fill=ROJO + (int(255 * a),))


def cable_prime(img, g, t0, t1, p, base):
    """«colgado de una grúa»: Liberty Prime cuelga de un cable con gancho que baja desde arriba y lo posa en la Ciudadela."""
    if p is None or not (t0 <= g < t1):
        return
    t = g - t0
    baja = suave((t - .6) / (t1 - t0 - 1.4))
    x = p[0] + 10 * math.sin(t * 2.3) * (1 - baja)
    ytope = -60
    yp = (p[1] - 520) + 520 * baja                                   # pies de Prime
    arr = base(t, t1 - t0, [])
    if arr.shape[0] < 3:
        return
    im = Image.fromarray(arr[..., [2, 1, 0, 3]])
    s = .82
    im = im.resize((int(im.width * s), int(im.height * s)), Image.BILINEAR)
    ycab = yp - im.height
    d = ImageDraw.Draw(img)
    a = env(t, t1 - t0, .2, .4)
    d.line([(x, ytope), (x, ycab + 18)], fill=(170, 200, 170, int(255 * a)), width=4)
    d.arc((x - 18, ycab - 6, x + 18, ycab + 30), 200, 520, fill=(200, 230, 200, int(255 * a)), width=5)
    img.alpha_composite(im, (int(x - im.width / 2), int(ycab + 12)))


def prime_camina(img, g, t0, t1, A, base):
    """Liberty Prime (recorte) camina sobre la ruta anclada r0…r20, con un bote a cada paso."""
    if not (t0 <= g < t1):
        return
    s = min(max((g - PRIME["r0"]) / (PRIME["r1"] - PRIME["r0"]), 0), 1) * 20
    i = min(int(s), 19)
    pa, pb = A(f"r{i}"), A(f"r{i + 1}")
    if pa is None or pb is None:
        return
    k = s - i
    x, y = pa[0] + (pb[0] - pa[0]) * k, pa[1] + (pb[1] - pa[1]) * k
    paso = abs(math.sin((g - PRIME["r0"]) / .45 * math.pi))
    arr = base(g - t0 + 1.0, 99, [])
    im = Image.fromarray(arr[..., [2, 1, 0, 3]])
    sc = .34
    im = im.resize((int(im.width * sc), int(im.height * sc)), Image.BILINEAR)
    a = env(g - t0, t1 - t0, .3, .4)
    arr2 = np.array(im); arr2[..., 3] = (arr2[..., 3] * a).astype(np.uint8)
    img.alpha_composite(Image.fromarray(arr2), (int(x - im.width / 2), int(y - im.height + 10 - 10 * paso)))


def vuela(img, g, t0, dur, pa, pb, base, sc=.18):
    """objeto que vuela en arco de pa a pb (la mininuke que tira Prime)."""
    if pa is None or pb is None or not (t0 <= g < t0 + dur):
        return
    k = suave((g - t0) / dur)
    x = pa[0] + (pb[0] - pa[0]) * k
    y = pa[1] + (pb[1] - pa[1]) * k - 160 * math.sin(math.pi * k)
    arr = base(.8, 99, [])
    im = Image.fromarray(arr[..., [2, 1, 0, 3]]).rotate(-360 * k, expand=True)
    im = im.resize((max(2, int(im.width * sc)), max(2, int(im.height * sc))), Image.BILINEAR)
    img.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))


def destello(fr, g, t, color=(255, 240, 210), pico=.55, dur=.35):
    if t <= g < t + dur:
        k = pico * (1 - (g - t) / dur) ** 2
        capa = np.zeros_like(fr); capa[:] = color[::-1]
        return cv2.addWeighted(fr, 1 - k, capa, k, 0)
    return fr


def boton_suscribir(img, g, t0, t1, t_pulsa):
    if not (t0 <= g < t1):
        return
    a = env(g - t0, t1 - t0, .25, .3)
    d = ImageDraw.Draw(img)
    f = fb(48)
    s = "SUSCRIBIRSE"
    tw = d.textlength(s, font=f)
    cx, cy = ANCHO // 2, 545
    x0, x1 = cx - tw / 2 - 50, cx + tw / 2 + 50
    on = g >= t_pulsa
    if on:
        d.rectangle((x0, cy - 40, x1, cy + 40), fill=VERDE + (int(235 * a),))
        d.text((cx, cy), s, font=f, fill=F.OSCURO + (int(255 * a),), anchor="mm")
    else:
        d.rectangle((x0, cy - 40, x1, cy + 40), outline=VERDE + (int(255 * a),), width=4)
        texto(d, (cx, cy), s, f, VERDE, a, "mm")
    if (g * 2.4) % 1 < .6:                                       # cursor ▶ parpadeando (dibujado: Bahnschrift no lo trae)
        d.polygon([(x0 - 44, cy - 14), (x0 - 20, cy), (x0 - 44, cy + 14)], fill=VERDE + (int(255 * a),))


def tarjeta_final(img, g, t0, t1):
    if not (t0 <= g < t1):
        return
    t, a = g - t0, env(g - t0, t1 - t0, .4, .2)
    pan, M = F._panel(980, 260, alfa=.82)
    d = ImageDraw.Draw(pan)
    F._cabecera(d, M + 20, M + 18, M + 960, "TRANSMISIÓN TERMINADA", fb(30), 255, suave(t / .5))
    d.text((M + 490, M + 128), "RADIO YERMO", font=fb(112), fill=VERDE + (255,), anchor="mm")
    d.text((M + 490, M + 214), "KIT ATLAS 3D · PRUEBA", font=fb(34, "SemiBold Condensed"), fill=VERDE_T + (255,), anchor="mm")
    arr = np.array(pan); arr[..., 3] = (arr[..., 3] * a).astype(np.uint8)
    img.alpha_composite(Image.fromarray(arr), (int(ANCHO / 2 - pan.width / 2), 300 - pan.height // 2 + 40))


# ------------------------------------------------------------------ marco del Pip-Boy (fijo)
PEST = ["EST", "INV", "DATOS", "MAPA", "RADIO"]
_BANDA = {}


def _banda(a):
    """degradado verde muy oscuro arriba y abajo, detrás de las pestañas y la línea de zona."""
    k = round(a, 2)
    if k not in _BANDA:
        al = np.zeros(ALTO, np.float32)
        y = np.arange(ALTO)
        al = np.maximum(np.clip(1 - y / 120, 0, 1), np.clip(1 - (ALTO - y) / 110, 0, 1)) ** 1.3 * 205 * k
        im = np.zeros((ALTO, ANCHO, 4), np.uint8)
        im[..., :3] = FONDO
        im[..., 3] = al[:, None].astype(np.uint8)
        _BANDA[k] = Image.fromarray(im)
    return _BANDA[k]
T_MAPA = w(0, "mapa")
T_2287 = w(12, "Diez")


def marco(img, g):
    a = .85 * suave((g - 1.0) / .6) * (1 - suave((g - (TOTAL - .9)) / .3))
    if a <= 0:
        return
    img.alpha_composite(_banda(a))
    d = ImageDraw.Draw(img)
    f = fb(32)
    x0, x1, y = 70, ANCHO - 70, 52
    paso = 170
    xs = [ANCHO / 2 + (k - 2) * paso for k in range(5)]
    act = "MAPA" if g >= T_MAPA else "RADIO"
    for k, p in enumerate(PEST):
        on = p == act
        texto(d, (xs[k], y), p, f, VERDE if on else APAGADO, a, "mm")
        if on:
            tw = d.textlength(p, font=f) / 2 + 12
            d.line([(xs[k] - tw, y + 22), (xs[k] - tw, y - 18), (xs[k] - tw + 9, y - 18)], fill=VERDE + (int(255 * a),), width=2)
            d.line([(xs[k] + tw, y + 22), (xs[k] + tw, y - 18), (xs[k] + tw - 9, y - 18)], fill=VERDE + (int(255 * a),), width=2)
    d.line([(x0, y + 22), (xs[0] - 60, y + 22)], fill=VERDE + (int(200 * a),), width=2)
    d.line([(xs[-1] + 60, y + 22), (x1, y + 22)], fill=VERDE + (int(200 * a),), width=2)
    # abajo: zona y año (el año rueda a 2287 con Deacon)
    yb = ALTO - 50
    d.line([(x0, yb - 26), (x1, yb - 26)], fill=VERDE + (int(160 * a),), width=2)
    texto(d, (x0 + 10, yb), "YERMO CAPITAL" if g < T_2287 else "YERMO CAPITAL  ›  COMMONWEALTH", fb(30), VERDE, a, "lm")
    anio = 2277 if g < T_2287 else 2277 + int(round(10 * suave((g - T_2287) / 1.0)))
    texto(d, (x1 - 10, yb), f"AÑO {anio}", F.fuente("mb", 32), VERDE, a, "rm")


# ------------------------------------------------------------------ guion visual (segundos globales)
FICHA_EP = F.ficha("EMIL PAGLIARULO", [("Fallout 3", "Diseñador principal")], cab="DATOS · ORIGEN", w=700)
P_RADIO = F.radio(["Radio Yermo"], activa=0, texto="Sintonizando el Yermo Capital…", w=1100, h=420)
P_TERM1 = F.terminal(["> ABRIR ORIGEN_FALLOUT3.TXT", "TODO EMPEZÓ CON *UN MAPA*"], titulo="ROBCO INDUSTRIES (TM) TERMLINK", w=980)
P_ANIOS1 = F.anios([(2077, "Caen las bombas"), (2277, "Fallout 3")], titulo="REGISTRO DEL YERMO", foco=1, w=1100)
P_ANIOS2 = F.anios([(2277, "Yermo Capital"), (2287, "Boston · Fallout 4")], titulo="REGISTRO DEL YERMO", foco=1, w=1100)
P_BOTIN = F.botin("Cauce del Potomac", ["Chatarra", "Agua irradiada"], elegido=0, w=560)
P_EXPORTA = F.terminal(["> CONSULTAR EXPORTACIONES", "[X] AGUA PURIFICADA", "[X] TECNOLOGÍA DECENTE",
                        "[X] SECTA SUICIDA QUE ADORA", "    LA RADIACIÓN"], titulo="YERMO CAPITAL · EXPORTA", w=900)
G_PRIME = pegatina("c14_prime", None, 520, giro=0)
G_NUKE = pegatina("c7_mininuke", None, 300, giro=0)

PIEZAS = [
    Pieza(.25, INI[0] + 3.4, P_RADIO, ANCHO / 2, ALTO / 2, "cm"),
    Pieza(FIN[0] + .5, FIN[1] + .7, P_TERM1, 70, 150, "lt", marcas=[FIN[0] + .5, w(1, "nacio")]),
    Pieza(INI[2] - .05, w(2, "visto") - .1, FICHA_EP, 70, 150, "lt"),
    Pieza(w(2, "Monumento") + .2, w(2, "Cuenca") + .6, pegatina("c4_jefferson", "MONUMENTO A JEFFERSON", 330, -4), 1560, 560, "cm"),
    Pieza(INI[3] + .05, w(3, "Yermo") + .5, P_ANIOS1, ANCHO / 2, 210, "ct", marcas=[INI[3] + .3, w(3, "bombas") + .2]),
    Pieza(w(3, "Yermo"), w(3, "Yermo") + 2.8, F.aviso("Ubicación descubierta", sub="YERMO CAPITAL", icono="ok"), 70, 150, "lt", fondo=True),
    Pieza(w(3, "chatarra") - .2, w(3, "mirelurks") - .1, P_BOTIN, 1850, 170, "rt", marcas=[w(3, "chatarra") - .1, w(3, "chatarra") + .4]),
    Pieza(w(3, "mirelurks") - .1, INI[4] + 1.2, pegatina("mirelurk", "MIRELURK", 300, 5), 1600, 600, "cm"),
    Pieza(w(4, "igual") - .1, FIN[4] + .9, F.aviso("Agua irradiada", sub="Cuenca Tidal", icono="rad"), 70, 150, "lt", fondo=True),
    Pieza(w(5, "James") - .1, w(5, "purificador") - .2, pegatina("james", "JAMES", 300, -5), 260, 560, "cm"),
    Pieza(w(5, "Catherine") - .1, w(5, "purificador") - .2, pegatina("catherine", "CATHERINE", 330, 4), 600, 610, "cm"),
    Pieza(w(5, "purificador") - .1, w(5, "millones") + .1, pegatina("c4_pureza", "EL PURIFICADOR", 360, -3), 1560, 560, "cm"),
    Pieza(w(5, "millones") - .15, FIN[5] + .5, F.contador(1000000, "+ GAL", "DE UNA SOLA VEZ"), 1850, 170, "rt"),
    Pieza(w(6, "Hermandad") - .1, w(6, "Liberty") - .2, F.aviso("Hermandad del Acero", sub="La Ciudadela", icono="ok"), 70, 150, "lt", fondo=True),
    Pieza(w(8, "encendio") + .05, w(8, "limpia") + .4, F.aviso("Proyecto Pureza: EN MARCHA", icono="ok"), 70, 150, "lt", fondo=True),
    Pieza(w(10, "Lyons") - .15, w(10, "repartir") + 2.2, pegatina("c1_owyn", "ELDER LYONS", 320, -4), 1580, 600, "cm"),
    Pieza(w(11, "abasto") - .4, w(11, "Bigsley") - .3, F.aviso("SIN EXISTENCIAS", sub="Aqua Pura · todo el Yermo la pide", icono="rad"),
          1850, 610, "rt", fondo=True),
    Pieza(w(11, "Bigsley") - .2, FIN[11] + .7, pegatina("c4_bigsley", "ESCRIBA BIGSLEY", 340, 4), 330, 640, "cm"),
    Pieza(INI[12] + .05, w(12, "Deacon") - .1, P_ANIOS2, ANCHO / 2, 210, "ct", marcas=[INI[12] + .3, w(12, "despues")]),
    Pieza(w(12, "Deacon") - .15, w(12, "porque") - .1, pegatina("c4_deacon", "DEACON", 340, -4), 1580, 600, "cm"),
    Pieza(INI[13] + .05, INI[14] - .2, P_EXPORTA, 1850, 170, "rt",
          marcas=[INI[13] + .1, w(13, "agua"), w(13, "tecnologia"), w(13, "secta"), w(13, "adora")]),
    Pieza(w(13, "secta") + .3, INI[14] - .3, pegatina("c9_cromwell", "HIJOS DEL ÁTOMO", 300, 5), 330, 640, "cm"),
]
DESTINOS = [("rivet_city", "RIVET CITY"), ("megaton", "MEGATÓN"), ("big_town", "BIG TOWN"), ("arefu", "AREFU"),
            ("canterbury", "CANTERBURY COMMONS"), ("tenpenny", "TORRE TENPENNY")]
AQUA = pegatina("c4_acuapura", None, 120, giro=0)


def vida_enclave(g):
    v = 1.0
    for k, t in enumerate(PRIME["bombas"]):
        v -= .27 * suave((g - t) / .5)
    v -= .19 * suave((g - w(7, "monumento")) / .6)
    v -= .1 * suave((g - w(7, "aplastando")) / .8)
    return max(0.0, v)


def capa2d(img, g, A):
    marco(img, g)
    for p in PIEZAS:
        p.dibuja(img, g)
    # T1
    reticula(img, g, w(2, "visto") - .05, w(2, "Monumento") + .3)
    marcador(img, g, w(2, "Monumento"), w(2, "Cuenca") + .8, A("jefferson"), "MONUMENTO A JEFFERSON", lado="abajo")
    marcador(img, g, w(2, "Cuenca"), B[1] + .3, A("cuenca"), "CUENCA TIDAL", color=CIAN)
    cita(img, g, w(2, "tratar") - .4, B[1] + .25, "«Tiene que tratar del agua»", "EMIL PAGLIARULO · ENTREVISTA EN EDGE, 2026")
    # T2
    marcador(img, g, w(3, "Potomac"), w(3, "charcos") - .05, A("charco1"), "RÍO POTOMAC", sub="CAUCE SECO", t_sub=w(3, "cauce"))
    for k, n in enumerate(("charco0", "charco1", "charco3")):
        marcador(img, g, w(3, "charcos") + .2 * k, w(3, "chatarra") + .3, A(n), "RAD", color=RAD, largo=40)
    marcador(img, g, w(4, "encerrada"), B[2] + .3, A("cuenca"), "CUENCA TIDAL", sub="LA ÚLTIMA AGUA", color=RAD, t_sub=w(4, "aqui"))
    # T3
    marcador(img, g, w(5, "Proyecto") - .05, w(5, "millones") - .2, A("pureza"), "PROYECTO PUREZA", color=CIAN, largo=60)
    # T4
    barra_enemigo(img, g, w(6, "enclave") - .1, w(7, "monumento") + 1.2, "ENCLAVE", vida_enclave)
    marcador(img, g, w(6, "enclave") - .1, w(6, "Hermandad") - .3, A("jefferson"), "EL PURIFICADOR", sub="EN MANOS DEL ENCLAVE",
             color=ROJO, t_sub=w(6, "enclave") + .2)
    marcador(img, g, w(6, "Ciudadela") - .1, FIN[6] + .6, A("ciudadela"), "LA CIUDADELA", color=ACERO, lado="abajo", largo=60)
    cable_prime(img, g, w(6, "Liberty") - .1, INI[7] + .25, A("ciudadela"), G_PRIME)
    prime_camina(img, g, INI[7] + .25, w(7, "monumento") + 1.0, A, G_PRIME)
    for k, t in enumerate(PRIME["bombas"]):
        s = (t - .45 - PRIME["r0"]) / (PRIME["r1"] - PRIME["r0"]) * 20
        vuela(img, g, t - .45, .45, A(f"r{min(20, int(s))}"), A(f"bomba{k}"), G_NUKE)
    marcador(img, g, w(7, "monumento"), B[4] + .3, A("jefferson"), "MONUMENTO A JEFFERSON", color=ACERO, lado="abajo")
    # T5
    marcador(img, g, w(8, "cuenca") - .05, w(9, "puente") + 1.0, A("cuenca"), "CUENCA TIDAL", sub="LIMPIA", color=CIAN,
             t_sub=w(8, "limpia"))
    marcador(img, g, w(9, "puente") - .1, B[5] + .3, A("puente"), "EL PUENTE", color=ACERO, lado="abajo", largo=50)
    marcador(img, g, w(9, "rio") - .1, B[5] + .3, A("rio"), "RÍO POTOMAC", sub="IGUAL DE RADIACTIVO", color=RAD, t_sub=w(9, "radiactivo"))
    # T6
    for i, (k, nombre) in enumerate(DESTINOS):
        ta = w(10, "repartir") + i * .42 + 1.15
        p = A(k)
        if p is not None and ta <= g < B[6] + .3:
            pega(img, AQUA(g - ta, B[6] + .3 - ta, []), p[0], p[1] - 18, "cb")
        marcador(img, g, ta, B[6] + .3, p, nombre, color=CIAN, largo=70 + 18 * (i % 3), lado="abajo" if i % 2 else "arriba")
    sello(img, g, w(10, "gratis"), w(11, "vendiendola") - .05, "GRATIS", "ORDEN DEL ELDER LYONS", CIAN, (1480, 440), giro=-6)
    sello(img, g, w(11, "vendiendola"), B[6] + .3, "SE VENDE", "CONTRA LAS ÓRDENES", AMBAR, (1480, 440), giro=7)
    # T7
    marcador(img, g, w(12, "Boston") - .1, w(12, "porque") - .2, A("boston"), "BOSTON  ›", sub="COMMONWEALTH · FALLOUT 4", lado="abajo")
    cita(img, g, w(12, "porque") - .3, INI[13] - .1, "«Extraño el Yermo Capital. Allá sí te puedes tomar el agua»", "DEACON · FALLOUT 4")
    marcador(img, g, w(13, "agua") - .05, w(13, "secta"), A("cuenca"), "AGUA PURIFICADA", color=CIAN)
    marcador(img, g, w(13, "tecnologia") - .05, w(13, "secta") + .6, A("ciudadela"), "TECNOLOGÍA DECENTE", color=ACERO, lado="abajo")
    marcador(img, g, w(13, "secta") - .05, INI[14] - .2, A("megaton"), "MEGATÓN", sub="LA SECTA DEL ÁTOMO", color=RAD, lado="abajo")
    tarjeta_final(img, g, w(14, "Esto") - .1, TOTAL - .75)
    boton_suscribir(img, g, w(14, "Suscribete") - .25, TOTAL - .75, w(14, "Suscribete") + .35)
    marcador(img, g, w(14, "bebe") - .05, TOTAL - .75, A("cuenca"), "BEBE DE AQUÍ", color=CIAN, largo=50)
    marcador(img, g, w(14, "no") - .05, TOTAL - .75, A("rio"), "DE AQUÍ NO", color=RAD, lado="abajo", largo=50)


# ------------------------------------------------------------------ video
class Tramo:
    def __init__(self, nombre, g0, g1):
        self.nombre, self.g0, self.g1 = nombre, g0, g1
        base = os.path.join(AQUI, "atlas", "render", nombre)
        self.cap = cv2.VideoCapture(base + ".mp4")
        self.an = json.load(open(base + ".anclas.json"))["anclas"]
        self.i, self.fr = -1, None

    def cuadro(self, g):
        k = max(0, min(int(round((g - self.g0) * FPS)), len(self.an) - 1))
        if k < self.i:                                           # (solo en --cuadros) volver atrás
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, k); self.i = k - 1
        while self.i < k:
            ok, f = self.cap.read()
            if not ok:
                break
            self.fr = f; self.i += 1
        return self.fr, self.an[k]


_Y = np.arange(ALTO)
LINEAS = np.where(_Y % 3 == 0, .9, 1.0).astype(np.float32)[:, None, None]
_yy, _xx = np.mgrid[0:ALTO, 0:ANCHO]
VIN = (1 - .42 * np.clip(((_xx - ANCHO / 2) / (ANCHO * .62)) ** 2 + ((_yy - ALTO / 2) / (ALTO * .66)) ** 2, 0, 1) ** 1.4).astype(np.float32)[..., None]
del _yy, _xx
GLITCH = (B[3], B[5])                                            # cortes con interferencia del Pip-Boy


def acabado_3d(fr):
    """brillo de fósforo (bloom) sobre el render 3D."""
    p = cv2.resize(fr, (ANCHO // 4, ALTO // 4), interpolation=cv2.INTER_AREA).astype(np.float32)
    br = np.clip(p - 150, 0, 255)
    br = cv2.GaussianBlur(br, (0, 0), 6)
    br = cv2.resize(br, (ANCHO, ALTO), interpolation=cv2.INTER_LINEAR)
    return np.clip(fr.astype(np.float32) + br * .55, 0, 255).astype(np.uint8)


def pantalla(fr, g):
    """viñeta, líneas de barrido, parpadeo leve, encendido/apagado de CRT."""
    f = fr.astype(np.float32) * VIN * LINEAS * (1 + .012 * math.sin(g * 47))
    out = np.clip(f, 0, 255).astype(np.uint8)
    if g < .9:                                                   # encendido: línea → pantalla
        k = suave(g / .9)
        h = max(2, int(ALTO * k))
        p = cv2.resize(out, (ANCHO, h))
        out = np.zeros_like(out); y0 = (ALTO - h) // 2; out[y0:y0 + h] = p
        if k < .4:
            out = cv2.addWeighted(out, 1, np.full_like(out, (60, 255, 90)), .25 * (1 - k / .4), 0)
    q = TOTAL - g
    if q < .7:                                                   # apagado: se aplasta a una línea y a un punto
        k = suave(q / .7)
        h = max(2, int(ALTO * k ** 2))
        wv = max(4, int(ANCHO * min(1, k * 3)))
        p = cv2.resize(out, (wv, h))
        out = np.zeros_like(out); y0, x0 = (ALTO - h) // 2, (ANCHO - wv) // 2; out[y0:y0 + h, x0:x0 + wv] = p
    return out


def interferencia(fr, k):
    """corte con interferencia: franjas desplazadas y ruido (k 0-1-0)."""
    if k <= 0:
        return fr
    out = fr.copy()
    rr = np.random.default_rng(int(k * 1000))
    for _ in range(int(6 + 10 * k)):
        y = rr.integers(0, ALTO - 40); h = rr.integers(6, 40); dx = int(rr.integers(-80, 80) * k)
        out[y:y + h] = np.roll(out[y:y + h], dx, axis=1)
    ruido = rr.integers(0, 60, (ALTO // 4, ANCHO // 4, 1), dtype=np.uint8)
    ruido = cv2.resize(np.repeat(ruido, 3, 2), (ANCHO, ALTO), interpolation=cv2.INTER_NEAREST)
    return cv2.addWeighted(out, 1, ruido, .5 * k, 0)


def componer(g, tramos):
    k = max(i for i in range(len(TOMAS)) if B[i] <= g + 1e-9) if g >= 0 else 0
    k = min(k, len(TOMAS) - 1)
    fr, an = tramos[k].cuadro(g)
    if k > 0 and g < B[k] + .3:                                  # fundido con la toma anterior (las dos tienen .4 s de más)
        fp, ap = tramos[k - 1].cuadro(g)
        a = suave((g - (B[k] - .3)) / .6)
        fr = cv2.addWeighted(fp, 1 - a, fr, a, 0)
        if a < .5:
            an = ap
    elif k + 1 < len(TOMAS) and g >= B[k + 1] - .3:
        fn_, an_n = tramos[k + 1].cuadro(g)
        a = suave((g - (B[k + 1] - .3)) / .6)
        fr = cv2.addWeighted(fr, 1 - a, fn_, a, 0)
        if a >= .5:
            an = an_n
    fr = acabado_3d(fr)
    for tg in GLITCH:
        if abs(g - tg) < .22:
            fr = interferencia(fr, 1 - abs(g - tg) / .22)
    for t in PRIME["bombas"]:
        fr = destello(fr, g, t, (255, 220, 170), .5, .3)
    fr = destello(fr, g, w(8, "encendio"), (230, 255, 250), .7, .5)
    img = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert("RGBA")

    def A(i):
        v = an.get(i)
        return (v[0], v[1]) if v and v[2] else None
    capa2d(img, g, A)
    out = cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)
    return pantalla(out, g)


def tramos_nuevos():
    return [Tramo(n, a, b) for n, (a, b) in TOMAS]


def video(destino):
    tramos = tramos_nuevos()
    p = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{ANCHO}x{ALTO}", "-framerate",
                          str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", destino],
                         stdin=subprocess.PIPE)
    n = int(TOTAL * FPS)
    for i in range(n):
        g = i / FPS
        # los tramos se leen en orden: el de la toma k+1 empieza a leerse en su fundido
        p.stdin.write(componer(g, tramos).tobytes())
        if i % 300 == 0:
            print(f"  {i}/{n}", flush=True)
    p.stdin.close(); p.wait()


# ------------------------------------------------------------------ audio
SR = 48000


_CARGA = {}


def cargar(ruta):
    """audio estéreo a 48 kHz (cada archivo se lee una sola vez)."""
    if ruta not in _CARGA:
        import librosa
        y, _ = librosa.load(ruta, sr=SR, mono=False)
        if y.ndim == 1:
            y = np.stack([y, y])
        _CARGA[ruta] = y.astype(np.float32)
    return _CARGA[ruta].copy()


def audio(destino):
    import fx_radio
    n = int(TOTAL * SR)
    t = np.arange(n) / SR
    voz = np.zeros((2, n), np.float32)
    for f in FR:
        i = f["i"]
        y = cargar(os.path.join(AQUI, "voz", f"f{i:02d}.wav"))
        a = int(INI[i] * SR); voz[:, a:a + y.shape[1]] += y[:, :n - a]
        if f["filtro"].endswith("+sint"):                         # estática de sintonía antes (modo B)
            s = np.asarray(fx_radio.sintonia(SR), np.float32)
            s = s if s.ndim == 1 else s.mean(0)
            b = max(0, a - len(s) - int(.05 * SR))
            voz[:, b:b + len(s)] += s[None, :n - b] * .55
    voz *= 10 ** (-1 / 20) / (np.abs(voz).max() + 1e-6)

    def largo(m, desde=0.0):
        m = m[:, int(desde * SR):]
        return m[:, :n] if m.shape[1] >= n else np.pad(m, ((0, 0), (0, n - m.shape[1])))
    # OST de Fallout 3: vagar por el Yermo → combate (Liberty Prime) → tema principal al cierre; cruces de 1.5 s
    m1 = largo(cargar(os.path.join(OST, "fo3_wandering_the_wastes.wav")), 2.0)
    m2 = np.roll(largo(cargar(os.path.join(OST, "fo3_behemoth.wav"))), int((B[3] - .8) * SR), axis=1)
    m3 = np.roll(largo(cargar(os.path.join(OST, "fo3_main_title.wav"))), int((B[5] - .8) * SR), axis=1)
    k2 = np.clip((t - (B[3] - .8)) / 1.5, 0, 1); k3 = np.clip((t - (B[5] - .8)) / 1.5, 0, 1)
    mus = m1 * (1 - k2) + m2 * k2 * (1 - k3) + m3 * k3
    mus /= np.abs(mus).max() + 1e-6
    envv = np.convolve(np.abs(voz).mean(0), np.ones(int(.25 * SR)) / int(.25 * SR), mode="same")
    duck = 1 - .55 * np.clip(envv / (envv.max() * .08 + 1e-6), 0, 1)
    mus *= .30 * duck * np.clip((t - .9) / 1.5, 0, 1) * np.clip((TOTAL - t) / 2.0, 0, 1)
    sfx = np.zeros((2, n), np.float32)

    def pon(nombre, tg, vol=.5, dur=None, vel=1.0):
        y = cargar(os.path.join(SFXD, nombre + ".mp3"))
        if vel != 1.0:
            import librosa
            y = np.stack([librosa.resample(c, orig_sr=SR, target_sr=int(SR / vel)) for c in y])
        if dur:
            m = min(y.shape[1], int(dur * SR))
            y = y[:, :m] * np.clip((dur - np.arange(m) / SR) / .3, 0, 1)
        a = int(tg * SR)
        if a >= n or a < 0:
            return
        sfx[:, a:a + y.shape[1]] += (y[:, :n - a] / (np.abs(y).max() + 1e-6)) * vol
    pon("fo_refugios_25__ruido_blanco", 0.0, .16, dur=1.0)                  # encendido del Pip-Boy
    pon("fo_nunca_f4__pipboy", T_MAPA - .1, .45)                              # pestaña MAPA
    pon("fo_nunca_f4__terminal", FIN[0] + .5, .3, dur=2.4)
    pon("fo_nunca_f4__pipboy", w(2, "visto"), .35)                            # vista cenital
    pon("terror_ben_drowned__piedra", w(2, "Monumento") + .1, .35)
    pon("terror_ben_drowned__piedra", w(2, "Cuenca") + .05, .4)
    pon("estres_cuerpo__agua", w(2, "tratar"), .3)
    pon("fo_nunca_f4__lugar_descubierto", w(3, "Yermo") - .05, .5)
    pon("tequisquiapan__whoosh_1", w(3, "Potomac") - .1, .3)
    pon("caxcan_mixton__derrumbe", w(3, "cauce"), .22, dur=1.6)               # polvo del cauce seco
    pon("fo_nunca_f4__geiger", w(3, "charcos"), .5, dur=2.4)                  # charcos radiactivos
    pon("fo_nunca_f4__pipboy", w(3, "chatarra") - .2, .3)
    pon("terror_ben_drowned__piedra", w(4, "encerrada"), .4)
    pon("fo_nunca_f4__geiger", w(4, "igual"), .55, dur=2.2)
    pon("caxcan_mixton__derrumbe", INI[5] + .1, .4, dur=4.5)                  # sube la maqueta
    pon("robotaller_mes1__encendido", w(5, "purificador") - .1, .45)
    pon("fo_nunca_f4__terminal", w(5, "millones") - .15, .25, dur=1.2)
    pon("duo_promo_60__whoosh_a", FIN[5] - 1.0, .35)                          # vuelve al papel
    pon("fo_nunca_f4__vats", w(6, "enclave") - .1, .45)
    pon("tes_misiones_nunca__cadena", w(6, "Liberty") + .2, .35)              # la grúa
    pon("duo_promo_60__grua", w(6, "colgado"), .3, vel=.6)
    pon("got_joffrey__impacto", w(6, "grua") + .9, .5)                        # lo posan
    for k, tp in enumerate(PRIME["pasos"]):                                    # pasos del robot
        if tp < w(7, "monumento") + .3:
            pon("euphoria_robots__paso", tp, .12 + .04 * (k % 2), vel=.7)
    for k, tb in enumerate(PRIME["bombas"]):                                   # las bombas caen SOBRE la voz (1:14):
        pon("tequisquiapan__whoosh_2", tb - .45, .16)                          # bajas, cortas y con graves recortados
        pon("cod_mandela3__cod_nuke", tb, .24 - .03 * k, dur=1.3)
    pon("fo_nunca_f4__mision_completada", w(8, "encendio"), .45)
    pon("robotaller_mes1__brillo", w(8, "purificador"), .4)
    pon("duo30_lienzo__agua", w(8, "limpia") - .1, .4)
    pon("historia_aguascalientes__crece_1", w(8, "plantas"), .35)
    pon("fo_nunca_f4__geiger", w(9, "rio"), .5, dur=2.4)
    for i in range(6):
        pon("tequisquiapan__whoosh_1", w(10, "repartir") + i * .42, .18)
    pon("tequisquiapan__sello_2", w(10, "gratis") + .05, .5)
    pon("fo_nunca_f4__pipboy", w(11, "abasto") - .4, .3)
    pon("tes_misiones_nunca__sello", w(11, "vendiendola") + .02, .55)
    for i in range(6):
        pon("tequisquiapan__whoosh_2", w(11, "vendiendola") + i * .14, .14)
    pon("hera_dart_crater__whoosh_2", w(12, "Boston") - .2, .4)
    pon("fo_nunca_f4__terminal", INI[13] + .1, .3, dur=7.0)
    pon("fo_nunca_f4__geiger", w(13, "secta"), .45, dur=2.0)
    pon("fo_nunca_f4__logro", w(14, "Suscribete") + .3, .45)
    pon("fo_refugios_25__ruido_blanco", TOTAL - .75, .2, dur=.7)
    for tg in GLITCH:
        pon("secreto_ia__estatica", tg - .2, .25, dur=.5)
    # SFX debajo del Locutor (revisión del usuario, 2-dic: en 1:14 las bombas tapaban la voz): se agachan 9 dB mientras
    # habla y se recortan los graves que chocan con su voz
    from scipy.signal import butter, sosfiltfilt
    sfx = sfx * (1 - .65 * np.clip(envv / (envv.max() * .08 + 1e-6), 0, 1))
    hp = butter(2, 140, "highpass", fs=SR, output="sos")
    sfx = sosfiltfilt(hp, sfx, axis=1).astype(np.float32)
    mezcla = voz + mus + sfx
    k = max(1.0, np.abs(mezcla).max() / .97)
    if os.environ.get("FAB_PISTAS"):                                     # pistas sueltas para medir voz vs. resto
        for nom, x in (("voz", voz), ("mus", mus), ("sfx", sfx)):
            sf.write(destino.replace(".wav", f"_{nom}.wav"), (x / k).T, SR)
    mezcla /= k
    sf.write(destino, mezcla.T, SR)


if __name__ == "__main__":
    a = sys.argv[1:]
    sal = os.path.join(AQUI, "salida"); os.makedirs(sal, exist_ok=True)
    if "--cuadros" in a:
        ts = [float(x) for x in a[a.index("--cuadros") + 1:]]
        tramos = tramos_nuevos()
        os.makedirs(os.path.join(AQUI, "atlas", "rev_montaje"), exist_ok=True)
        for g in ts:
            cv2.imwrite(os.path.join(AQUI, "atlas", "rev_montaje", f"m_{g:06.2f}.jpg"), componer(g, tramos))
        sys.exit()
    wav = os.path.join(sal, "mezcla.wav")
    audio(wav)
    print("audio listo", flush=True)
    if "--audio" not in a:
        video(os.path.join(sal, "_video.mp4"))
    dst = os.path.join(sal, "atlas_yermo_PRUEBA.mp4")
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", os.path.join(sal, "_video.mp4"), "-i", wav, "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "256k", "-shortest", "-movflags", "+faststart", dst], check=True)
    print("MASTER:", dst)
