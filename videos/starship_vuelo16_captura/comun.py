# -*- coding: utf-8 -*-
"""Piezas comunes del vuelo 16 de Starship (copiado del vuelo 15 y adaptado) (kit LÍNEA 3D): anclas a la voz, reloj de misión, HUD con los 33 + 6 motores,
lector de clips de la retransmisión de SpaceX con capas encima, geografía de Starbase (OSM) y trayectorias ESQUEMÁTICAS.
Mundo en KM con el centro de la Tierra en el origen; los cohetes en metros × M."""
import json
import math
import os
import re
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))

import linea3d_starship as S  # noqa: E402,F401
from linea3d import (L3, R_T, TINTE, Cam, Sitio, base_de, chorro, circulo3d, clamp, cuerpo_revolucion, curva_suave,  # noqa: E402,F401
                     e_inout, e_out, etiqueta3d, globo, latlon_xyz, lerp, nrm, pr, rejilla_suelo, rnd, smooth, ancho_texto)
from motor import H, W  # noqa: E402

TL = json.load(open(os.path.join(AQUI, "timeline.json"), encoding="utf-8"))
TOTAL = TL["total"]
ESC = {e["id"]: e for e in TL["escenas"]}
M = 0.001


def _norm(s):
    s = s.lower()
    for a, b in zip("áéíóúü", "aeiouu"):
        s = s.replace(a, b)
    return re.sub(r"[^a-zñ0-9]", "", s)


def ww(esc, frase, palabra, n=0, fin=False):
    obj = [_norm(x) for x in palabra.split()]
    ws = ESC[esc]["frases"][frase]["words"]
    nw = [_norm(x["w"]) for x in ws]
    hits = [ws[i + len(obj) - 1]["e"] if fin else ws[i]["s"]
            for i in range(len(ws) - len(obj) + 1) if all(nw[i + j].startswith(obj[j]) for j in range(len(obj)))]
    if len(hits) <= n:
        raise KeyError(f"[{esc}:{frase}] no está '{palabra}' en {[x['w'] for x in ws]}")
    return hits[n]


def T0(esc):
    return ESC[esc]["t0"]


def T1(esc):
    return ESC[esc]["t1"]


def F0(esc, i):
    return ESC[esc]["frases"][i]["words"][0]["s"]


def F1(esc, i):
    return ESC[esc]["frases"][i]["words"][-1]["e"]


def ap(t, a, d=0.35):
    """Aparece en a (fundido de d s)."""
    return smooth(pr(t, a, a + d))


def vent(t, a, b, d=0.35):
    """Visible entre a y b con fundidos."""
    return smooth(pr(t, a, a + d)) * (1 - smooth(pr(t, b - d, b)))


# ------------------------------------------------------------------ reloj de misión (video -> segundos de misión)
def _A(f, *a, **k):
    """Ancla del reloj: None si la escena/frase/palabra aún no existe (el guion se escribe por tramos)."""
    try:
        return f(*a, **k)
    except (KeyError, IndexError):
        return None


def _reloj():
    """Segundo de video -> segundo de MISIÓN (tiempos oficiales de SpaceX, datos.md). Solo anclas de escenas que ya existen."""
    r = [(-1.0, -2000.0)]
    r += RELOJ_EXTRA()
    r = [(a, b) for a, b in r if a is not None]
    r.sort()
    ta = np.array([a for a, b in r])
    tm = np.array([b for a, b in r])
    keep = [0] + [i for i in range(1, len(tm)) if tm[i] > tm[i - 1]]
    ta, tm = ta[keep], tm[keep]
    for i in range(1, len(ta)):
        if ta[i] <= ta[i - 1]:
            ta[i] = ta[i - 1] + 0.04
    return ta, tm


def RELOJ_EXTRA():
    """Anclas video -> misión (T+ s). Los clips de la retransmisión llevan su propio T+ (planos_16.tm)."""
    r = [(_A(T0, "intento"), -1254.0), (_A(F1, "intento", 0), -1253.9), (_A(F0, "intento", 1), -20.0),
         (_A(F1, "intento", 1), 0.0), (_A(T1, "intento"), 32.0),
         (_A(F0, "segundo", 1), 136.0), (_A(F1, "segundo", 2), 137.9), (_A(F0, "segundo", 3), 140.0), (_A(T1, "segundo"), 190.0),
         (_A(F0, "motor", 0), 349.0), (_A(F0, "motor", 1), 361.0), (_A(ww, "motor", 1, "doce"), 368.0),
         (_A(F0, "motor", 3), 373.0), (_A(F1, "motor", 3), 375.5), (_A(F0, "motor", 4), 376.0), (_A(F1, "motor", 4), 390.0),
         (_A(T1, "motor"), 420.0), (_A(T1, "relevo"), 480.0),
         (_A(F0, "orbita", 0), 1550.0), (_A(F1, "orbita", 0), 1576.0), (_A(F0, "orbita", 1), 2087.0), (_A(F0, "orbita", 2), 4510.0),
         (_A(F0, "orbita", 4), 5256.0), (_A(F0, "orbita", 5), 6000.0), (_A(F1, "orbita", 5), 74312.0)]
    return r


_RT, _RM = _reloj()
assert np.all(np.diff(_RT) > 0) and np.all(np.diff(_RM) > 0), "RELOJ no monótono"


def mision(t):
    return float(np.interp(t, _RT, _RM))


EVENTOS = [(58, "MAX-Q"), (137, "MECO"), (140, "SEPARACIÓN"), (366, "ATERRIZAJE B23"), (391, "CAPTURA B23"), (488, "SECO"),
           (1556, "INSERCIÓN"), (2087, "STARLINK"), (5256, "CONTROL HAWÁI"), (25373, "CONTROL CHILE"), (74312, "CONTROL HAWÁI"),
           (77727, "SALIDA DE ÓRBITA"), (79801, "ENTRADA"), (81064, "ATERRIZAJE"), (81083, "CAPTURA S43")]


def fmt_t(m):
    signo = "T+" if m >= 0 else "T-"
    s = int(round(abs(m))) if m < 0 else int(abs(m))
    return f"{signo} {s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


# ------------------------------------------------------------------ motores
SH_ANILLO = [k for k, *_ in S.motores_sh()]          # 0 = 3 centrales, 1 = 10 interiores, 2 = 20 exteriores
FALLA = 0                                            # central que NO encendió en el aterrizaje (dibujado arriba a la derecha)
def _pos2d():
    """Posiciones (m, y hacia ABAJO) de los 33 motores tal como los pinta el tablero de SpaceX."""
    out = []
    for n, rr, a0, g in ((3, 1.05, -30.0, 120.0), (10, 2.45, 0.0, 36.0), (20, 3.85, 9.0, 18.0)):
        out += [(rr * math.cos(math.radians(a0 + g * i)), rr * math.sin(math.radians(a0 + g * i))) for i in range(n)]
    return out


POS2D = _pos2d()
RELEVO = [3, 6, 10]                                  # los 3 del anillo medio que siguieron con los 2 centrales (a ~120°)
B_FIN = "ATRAPADO"                                  # destino del B23 tras T+6:29: "ATRAPADO" | "AL MAR" (se fija tras el vuelo)
N_FIN = "ATRAPADA"                                   # destino de la S43: "ATRAPADA" | "AL MAR"


def motores_sh(m):
    """Secuencia LEÍDA del tablero de SpaceX en la retransmisión (previews/motor_hud*.jpg)."""
    medio = list(range(3, 13))
    if -3 <= m < 137:
        return list(range(33))
    if 137 <= m < 146:
        return [0, 1, 2, 3, 8]
    if 146 <= m < 158:
        return list(range(33))
    if 158 <= m < 167:
        return list(range(13))
    if 167 <= m < 180:
        return [0, 1, 2]
    if 366 <= m < 375:
        return [1, 2] + medio
    if 375 <= m < 388:
        return [1, 2] + RELEVO
    if 388 <= m < 391:
        return [1, 2]
    return []


def motores_nave(m):
    if 140 <= m < 488:
        return list(range(6))
    if 1556 <= m < 1576 or 77727 <= m < 77737:
        return [0]
    if 81064 <= m < 81074:
        return [0, 1, 2]
    if 81074 <= m < 81081:
        return [0, 1]
    if 81081 <= m < 81083:
        return [0]
    return []


def estado_sh(m):
    if m < -3:
        return "EN PLATAFORMA"
    for a, b, txt in ((-3, 137, "33 RAPTOR"), (137, 146, "SEPARACIÓN"), (146, 180, "QUEMA DE REGRESO"),
                      (180, 366, "CAÍDA DE COLA"), (366, 391, "QUEMA DE ATERRIZAJE")):
        if a <= m < b:
            return txt
    return B_FIN


def estado_nave(m):
    for a, b, txt in ((-1e9, 140, "EN ESPERA"), (140, 488, "6 RAPTOR"), (488, 1556, "SECO"), (1556, 1576, "QUEMA DE INSERCIÓN"),
                      (1576, 2087, "EN ÓRBITA"), (2087, 4510, "DESPLIEGUE STARLINK"), (4510, 77727, "EN ÓRBITA"),
                      (77727, 77737, "SALIDA DE ÓRBITA"), (77737, 79801, "CAYENDO"), (79801, 80947, "REENTRADA"),
                      (80947, 81064, "PLANEO DE PANZA"), (81064, 81083, "QUEMA DE ATERRIZAJE")):
        if a <= m < b:
            return txt
    return N_FIN


# ------------------------------------------------------------------ HUD
def hud_reloj(lz, m, op=1.0):
    if op <= 0.01:
        return
    cx, cy, Rr = W / 2, 952 + 1500, 1500.0
    k = 0.0196

    def ang(mm):
        d = mm - m
        return math.copysign(k * abs(d) ** 0.42, d)
    A = np.linspace(-0.62, 0.62, 160)
    pts = np.stack([cx + Rr * np.sin(A), cy - Rr * np.cos(A)], 1)
    mid = len(A) // 2
    lz.l2(pts[:mid + 1], op * 0.85, 1.4)
    lz.l2(pts[mid:], op * 0.3, 1.0)
    vis = [(mm, nom) for mm, nom in EVENTOS if abs(ang(mm)) <= 0.6]
    for ie, (mm, nom) in enumerate(vis):
        a = ang(mm)
        x, y = cx + Rr * math.sin(a), cy - Rr * math.cos(a)
        fade = op * clamp((0.6 - abs(a)) / 0.12)
        pasado = mm <= m
        lz.c2(x, y, 6.5, fade * (1.0 if pasado else 0.5), w=1.2, lleno=pasado)
        alto = 20 if ie % 2 == 0 else 44
        if ie % 2:
            lz.l2([(x, y - 9), (x, y - alto + 4)], fade * 0.35, 0.8)
        lz.texto(nom, x, y - alto, 16, "SemiBold Condensed", fade * (0.95 if pasado else 0.55), "mb", esp=0.14)
    lz.l2([(cx, cy - Rr - 12), (cx, cy - Rr + 12)], op, 1.6)
    lz.texto(fmt_t(m), cx, 1016, 40, "SemiBold Condensed", op, "mm", esp=0.08, fondo=True)


def panel_sh(lz, x, y, m, op=1.0):
    """33 motores en sus 3 anillos (vista desde abajo), encendidos llenos; el que falló, con una X."""
    if op <= 0.01:
        return
    enc = set(motores_sh(m))
    lz.texto("SUPER HEAVY · B23", x, y - 70, 19, "SemiBold Condensed", op * 0.8, "lm", esp=0.2)
    lz.texto(estado_sh(m), x, y + 70, 21, "SemiBold Condensed", op, "lm", esp=0.1)
    cx = x + 52
    lz.c2(cx, y, 50, op * 0.5, w=1.0)
    for i, (mx, my) in enumerate(POS2D):
        px, py = cx + mx * 11.0, y + my * 11.0
        on = i in enc
        lz.c2(px, py, 4.2, op * (1.0 if on else 0.4), w=1.0, lleno=on)
        if FALLA is not None and i == FALLA and 366 <= m < 400:
            lz.l2([(px - 6, py - 6), (px + 6, py + 6)], op, 1.4)
            lz.l2([(px - 6, py + 6), (px + 6, py - 6)], op, 1.4)
    if m >= 400 and B_FIN == "AL MAR":
        lz.l2([(cx - 56, y - 56), (cx + 56, y + 56)], op * 0.7, 1.2)


def panel_nave(lz, x, y, m, op=1.0):
    if op <= 0.01:
        return
    enc = set(motores_nave(m))
    lz.texto("NAVE · S43", x, y - 70, 19, "SemiBold Condensed", op * 0.8, "rm", esp=0.2)
    lz.texto(estado_nave(m), x, y + 70, 21, "SemiBold Condensed", op, "rm", esp=0.1)
    cx = x - 52
    lz.c2(cx, y, 50, op * 0.5, w=1.0)
    for i in range(6):
        if i < 3:
            a = 2 * math.pi * i / 3 - math.pi / 2
            px, py, r = cx + math.cos(a) * 13, y + math.sin(a) * 13, 6.0
        else:
            a = 2 * math.pi * (i - 3) / 3 + math.pi / 3 - math.pi / 2
            px, py, r = cx + math.cos(a) * 33, y + math.sin(a) * 33, 11.0
        on = i in enc
        lz.c2(px, py, r, op * (1.0 if on else 0.4), w=1.0, lleno=on)


def hud_mision(lz, op=1.0, dia=21):
    if op <= 0.01:
        return
    lz.texto("STARSHIP  ·  VUELO 16", 64, 62, 30, "SemiBold Condensed", op, "lm", esp=0.16)
    lz.texto(f"{dia} DIC 2026  ·  STARBASE, TEXAS", 64, 96, 19, "Light Condensed", op * 0.85, "lm", esp=0.16)


def hud(lz, t, reloj=1.0, sh=1.0, nave=1.0, mis=1.0):
    m = mision(t)
    hud_mision(lz, mis)
    hud_reloj(lz, m, reloj)
    panel_sh(lz, 64, 960, m, sh * reloj)
    panel_nave(lz, W - 64, 960, m, nave * reloj)


# ------------------------------------------------------------------ video real con capas encima
from _clips import CL as _CL, CREDITO  # noqa: E402

CLIPS = {k: f"clips/{k}.mp4" for k in _CL}
_CAP = {}


def frame_clip(nombre, seg):
    """Cuadro RGB float32 0..1 a 1920x1080 del clip en el segundo `seg` (lectura secuencial con caché)."""
    if nombre not in _CAP:
        while len(_CAP) >= 2:                       # máx. 2 lectores abiertos por proceso (memoria)
            viejo = next(iter(_CAP))
            _CAP.pop(viejo)[0].release()
        cap = cv2.VideoCapture(os.path.join(AQUI, CLIPS[nombre]))
        _CAP[nombre] = [cap, cap.get(cv2.CAP_PROP_FPS) or 30.0, -10, None]
    c = _CAP[nombre]
    idx = max(0, int(round(seg * c[1])))
    if idx != c[2]:
        if not (c[2] < idx <= c[2] + 8):
            c[0].set(cv2.CAP_PROP_POS_FRAMES, idx)
            c[2] = idx - 1
        im = None
        while c[2] < idx:
            ok, im = c[0].read()
            c[2] += 1
            if not ok:
                break
        if im is not None:
            c[3] = im
    im = c[3] if c[3] is not None else np.zeros((1080, 1920, 3), np.uint8)
    if im.shape[1] != 1920:
        im = cv2.resize(im, (1920, 1080), interpolation=cv2.INTER_AREA)
    return im[..., ::-1].astype(np.float32) / 255.0


def real(t, nombre, seg, lz=None, zoom=1.2, cy=0.42, cx=0.5, sat=0.75, credito=True, rotulo=None, sub=None, tmision=None):
    """Clip a pantalla completa, recortado (fuera el HUD de la retransmisión), un poco desaturado, con marco de
    transmisión y capas de `lz` (líneas y rótulos blancos) encima."""
    im = frame_clip(nombre, seg)
    hh, wc = int(1080 / zoom), int(1920 / zoom)
    y0 = int(clamp(cy * 1080 - hh / 2, 0, 1080 - hh))
    x0 = int(clamp(cx * 1920 - wc / 2, 0, 1920 - wc))
    im = cv2.resize(im[y0:y0 + hh, x0:x0 + wc], (W, H), interpolation=cv2.INTER_CUBIC)
    g = im.mean(-1, keepdims=True)
    im = g + (im - g) * sat
    im = im * 0.92
    banda = np.clip((np.arange(H, dtype=np.float32) - 105) / 90.0, 0, 1)[:, None, None]   # arriba oscuro: tapa rótulos de la retransmisión
    im = im * (0.04 + 0.96 * banda)
    if lz is None:
        lz = L3(Cam((0, -10, 0), (0, 0, 0)))
    # marco de transmisión
    for (x, y, dx, dy) in ((40, 40, 1, 1), (W - 40, 40, -1, 1), (40, H - 40, 1, -1), (W - 40, H - 40, -1, -1)):
        lz.l2([(x + dx * 46, y), (x, y), (x, y + dy * 46)], 0.85, 1.6)
    if credito:
        lz.texto("VIDEO: " + CREDITO.get(nombre, "NASA"), W - 70, 66, 18, "SemiBold Condensed", 0.8, "rm", esp=0.2)
    if tmision is not None:
        lz.texto(tmision if isinstance(tmision, str) else "RETRANSMISIÓN  ·  " + fmt_t(tmision), 70, 66, 18, "SemiBold Condensed", 0.85, "lm", esp=0.16)
    if rotulo:
        lz.texto(rotulo, 70, H - 120, 46, "Bold Condensed", 1.0, "lm", esp=0.06)
        if sub:
            lz.texto(sub, 72, H - 76, 22, "SemiBold Condensed", 0.9, "lm", esp=0.16)
    ov = lz.final(t, brillo=0.6, grano=0.0)
    a = ov.mean(-1, keepdims=True)
    sombra = cv2.GaussianBlur(a, (0, 0), 6)[..., None] if a.ndim == 3 else a
    sombra = np.clip(sombra.reshape(H, W, 1) * 2.2, 0, 1)
    out = im * (1 - 0.7 * sombra) + ov
    return _Img(np.clip(out, 0, 1))


class _Img:
    """Envoltura para que un cuadro ya compuesto se trate como un L3 en el montaje."""

    def __init__(self, img):
        self.img = img

    def final(self, t=0.0):
        return self.img


# ------------------------------------------------------------------ fotos reales como pegatinas en marco de alambre
_FOTOS = {}


def _img_foto(nombre):
    if nombre not in _FOTOS:
        im = cv2.imread(os.path.join(AQUI, "imagenes", nombre + ".jpg"))
        f = 1400.0 / max(im.shape[:2])
        if f < 1:
            im = cv2.resize(im, (int(im.shape[1] * f), int(im.shape[0] * f)), interpolation=cv2.INTER_AREA)
        _FOTOS[nombre] = im[..., ::-1].astype(np.float32) / 255.0
    return _FOTOS[nombre]


def a_img(x, t):
    if isinstance(x, np.ndarray):
        return x
    return np.asarray(x.final(t), np.float32)


def foto(base, t, nombre, cx, cy, ancho, t0, t1, rotulo=None, sub=None, estilo=0, asp=None, foco=(0.5, 0.5), ancla=None, sat=0.8):
    """Pega la foto `imagenes/<nombre>.jpg` centrada en (cx, cy), `ancho` px, visible entre t0 y t1, con marco de alambre,
    rótulo y una entrada distinta por `estilo` (0 barrido de arriba abajo, 1 zoom desde el ancla, 2 deslizar, 3 apertura
    desde el centro con mira). `asp` = ancho/alto del recorte (None = el de la foto); `foco` = centro del recorte (0..1)."""
    img = a_img(base, t)
    if t < t0 - 0.01 or t > t1 + 0.01:
        return img
    src = _img_foto(nombre)
    hs, ws = src.shape[:2]
    asp = asp or ws / hs
    # recorte con el aspecto pedido y deriva lenta (zoom 1 → 1,06)
    z = 1.0 + 0.06 * pr(t, t0, t1)
    if ws / hs > asp:
        ch, cw = hs / z, hs * asp / z
    else:
        cw, ch = ws / z, ws / asp / z
    x0 = int(clamp(foco[0] * ws - cw / 2, 0, ws - cw))
    y0 = int(clamp(foco[1] * hs - ch / 2, 0, hs - ch))
    w = int(ancho)
    h = int(ancho / asp)
    sub_im = cv2.resize(src[y0:y0 + int(ch), x0:x0 + int(cw)], (w, h), interpolation=cv2.INTER_AREA)
    g = sub_im.mean(-1, keepdims=True)
    sub_im = (g + (sub_im - g) * sat) * 0.95
    k_in = e_out(pr(t, t0, t0 + 0.55))
    k_out = 1 - smooth(pr(t, t1 - 0.35, t1))
    dx = dy = 0.0
    esc = 1.0
    if estilo == 1:
        esc = lerp(0.55, 1.0, k_in)
        if ancla is not None:
            dx, dy = (ancla[0] - cx) * (1 - k_in), (ancla[1] - cy) * (1 - k_in)
    elif estilo == 2:
        dx = 160 * (1 - k_in)
    if esc != 1.0:
        sub_im = cv2.resize(sub_im, (max(2, int(w * esc)), max(2, int(h * esc))), interpolation=cv2.INTER_AREA)
    hh, ww_ = sub_im.shape[:2]
    X0, Y0 = int(cx + dx - ww_ / 2), int(cy + dy - hh / 2)
    mask = np.ones((hh, ww_, 1), np.float32)
    if estilo == 0:                                     # barrido de arriba abajo
        lim = k_in * (hh + 20)
        mask *= np.clip((lim - np.arange(hh, dtype=np.float32)) / 20.0, 0, 1)[:, None, None]
    elif estilo == 3:                                   # se abre desde el centro
        half = k_in * (ww_ / 2 + 20)
        dd = np.abs(np.arange(ww_, dtype=np.float32) - ww_ / 2)
        mask *= np.clip((half - dd) / 20.0, 0, 1)[None, :, None]
    else:
        mask *= k_in
    mask *= k_out
    xa, ya, xb, yb = max(0, X0), max(0, Y0), min(W, X0 + ww_), min(H, Y0 + hh)
    if xb > xa and yb > ya:
        m = mask[ya - Y0:yb - Y0, xa - X0:xb - X0]
        p = sub_im[ya - Y0:yb - Y0, xa - X0:xb - X0]
        img = img.copy()
        img[ya:yb, xa:xb] = img[ya:yb, xa:xb] * (1 - m * 0.97) + p * m
    # marco, rótulo y guía (líneas blancas)
    lz = L3(Cam((0, -10, 0), (0, 0, 0)))
    op = min(k_in * 1.4, 1.0) * k_out
    xL, yT, xR, yB = X0 - 6, Y0 - 6, X0 + ww_ + 6, Y0 + hh + 6
    L = 34
    if estilo in (0, 2):
        for (x, y, sx, sy) in ((xL, yT, 1, 1), (xR, yT, -1, 1), (xL, yB, 1, -1), (xR, yB, -1, -1)):
            lz.l2([(x + sx * L, y), (x, y), (x, y + sy * L)], op, 1.8)
        lz.l2([(xL, yT), (xR, yT), (xR, yB), (xL, yB)], op * 0.3, 0.8, cerrada=True)
    elif estilo == 1:
        lz.l2([(xL, yT), (xR, yT), (xR, yB), (xL, yB)], op * 0.9, 1.4, cerrada=True)
        lz.l2([(xL, yT), (xL, yT - 22), (xL + 150, yT - 22), (xL + 164, yT)], op * 0.9, 1.4)
    else:
        lz.l2([(xL, yT), (xR, yT), (xR, yB), (xL, yB)], op * 0.5, 1.0, cerrada=True)
        mx, my = (xL + xR) / 2, (yT + yB) / 2
        for (a1, b1, a2, b2) in ((xL - 18, my, xL + 14, my), (xR - 14, my, xR + 18, my), (mx, yT - 18, mx, yT + 14), (mx, yB - 14, mx, yB + 18)):
            lz.l2([(a1, b1), (a2, b2)], op, 1.6)
    if estilo == 0 and k_in < 1:                        # línea de barrido
        ys = Y0 + k_in * hh
        lz.l2([(xL - 10, ys), (xR + 10, ys)], op * (1 - k_in) * 1.5, 2.0)
    if rotulo:
        ty = yB + 34
        lz.texto(rotulo, xL, ty, 34, "Bold Condensed", op, "lm", esp=0.06, fondo=True)
        if sub:
            lz.texto(sub, xL + 2, ty + 32, 18, "SemiBold Condensed", op * 0.9, "lm", esp=0.16, fondo=True)
    if ancla is not None:
        ax, ay = ancla
        bx = xL if ax < xL else (xR if ax > xR else ax)
        by = yT if ay < yT else (yB if ay > yB else ay)
        lz.l2([(bx, by), (ax, ay)], op * 0.7, 1.0)
        lz.c2(ax, ay, 6, op, w=1.4)
    ov = lz.final(t, brillo=0.6, grano=0.0)
    a = ov.mean(-1, keepdims=True)
    sombra = np.clip(cv2.GaussianBlur(a, (0, 0), 5).reshape(H, W, 1) * 2.0, 0, 1)
    return np.clip(img * (1 - 0.6 * sombra) + ov, 0, 1)


def vacio():
    return L3(Cam((0, -10, 0), (0, 0, 0)))


def bloque(lz, x, y, titulo, sub, op, px=64, anchor="lm"):
    if op <= 0.01:
        return
    lz.texto(titulo, x, y, px, "Bold Condensed", op, anchor, esp=0.05)
    if sub:
        lz.texto(sub, x + (4 if anchor[0] == "l" else 0), y + px * 0.62 + 18, 24, "SemiBold Condensed", op * 0.9, anchor, esp=0.16)


# ------------------------------------------------------------------ geografía de Starbase (OSM)
SB = Sitio(25.99705, -97.15807)              # torre de la plataforma orbital 2 (OSM «Starbase Integration Tower 2»)
AZ = 97.0                                    # rumbo esquemático del ascenso (este-sureste, sobre el golfo)
SA, CA = math.sin(math.radians(AZ)), math.cos(math.radians(AZ))
DH = nrm(SA * SB.E + CA * SB.N)              # dirección horizontal del ascenso


def _costa():
    d = json.load(open(os.path.join(AQUI, "datos", "osm_costa.json"), encoding="utf-8"))
    out = []
    for e in d["elements"]:
        g = e.get("geometry")
        if g and len(g) >= 3:
            ll = np.array([[p["lat"], p["lon"]] for p in g])
            out.append(SB.a_mundo(*SB.latlon_a_en(ll[:, 0], ll[:, 1]), 0.0))
    return out


COSTA_SB = _costa()


def mapa_sb(lz, op=1.0):
    lz.lineas(COSTA_SB, op * 0.9, 1.2)


# ------------------------------------------------------------------ trayectorias esquemáticas (s km de recorrido, h km)
ASC = curva_suave([(0, 0, 0), (10, 0, 0.2), (20, 0.05, 1.0), (30, 0.3, 2.6), (45, 1.3, 6.5), (58, 3.0, 11), (80, 7, 20),
                   (110, 18, 38), (139, 35, 65), (160, 52, 85), (200, 100, 120), (260, 210, 150), (330, 430, 170),
                   (420, 900, 185), (489, 1400, 190), (600, 2250, 195), (1500, 9000, 200), (1590, 9700, 275)], paso=0.25, suav=10)
BOO = curva_suave([(0, 0, 0), (10, 0, 0.2), (20, 0.05, 1.0), (30, 0.3, 2.6), (45, 1.3, 6.5), (58, 3.0, 11), (80, 7, 20),
                   (110, 18, 38), (139, 35, 65), (146, 40, 70), (160, 47, 80), (182, 50, 92), (220, 46, 102), (260, 38, 100),
                   (300, 28, 84), (340, 17, 55), (370, 9, 22), (380, 6.5, 10), (390, 6.8, 3.5), (400, 8.0, 0.4),
                   (900, 8.0, 0.0)], paso=0.25, suav=6)


def p_asc(m):
    s, h = ASC(min(max(m, 0.0), 1590.0))
    return SB.gran_circulo(AZ, s, h)


def p_boo(m):
    if m < 0:
        return SB.P.copy()
    s, h = BOO(min(m, 900.0))
    return SB.gran_circulo(AZ, s, h)


def prog(f, m, dm=0.5):
    return nrm(f(m + dm) - f(m - dm))


def marco(p):
    u = nrm(p)
    e = nrm(np.cross([0, 0, 1.0], u))
    return e, np.cross(u, e), u


def trayecto(lz, f, m0, m1, op=1.0, w=1.4, guion=None, n=240):
    if m1 <= m0:
        return
    P = np.array([f(x) for x in np.linspace(m0, m1, n)])
    lz.linea(P, op, w, guion=guion)


def slerp(a, b, u):
    a, b = nrm(a), nrm(b)
    d = clamp(float(a @ b), -1, 1)
    om = math.acos(d)
    if om < 1e-5:
        return a
    return nrm((math.sin((1 - u) * om) * a + math.sin(u * om) * b) / math.sin(om))


def oculto_tierra(c, P):
    d = P - c
    L2 = np.sum(d * d, -1)
    s = np.clip(-(d @ c) / np.maximum(L2, 1e-9), 0, 1)
    q = c + d * s[:, None]
    return ((np.linalg.norm(q, axis=-1) < R_T - 1) & (s < 0.999)).astype(float)


# ------------------------------------------------------------------ órbita (inclinación 30,5°, ~277 km, periodo ~90 min)
INC = math.radians(30.5)
R_ORB = R_T + 277.0
PERIODO = 5403.0
W_T = 2 * math.pi / 86164.0
U0 = math.pi - math.asin(math.sin(math.radians(SB.lat if hasattr(SB, "lat") else 25.997)) / math.sin(INC))


def orbita_eci(m, raan=None):
    """Posición en un marco fijo a la Tierra (km). La Tierra gira debajo: ground track que se corre al oeste."""
    raan = math.radians(-97.16) - math.atan2(math.cos(INC) * math.sin(U0), math.cos(U0)) if raan is None else raan
    u = U0 + 2 * math.pi * (m - 600.0) / PERIODO
    x, y, z = math.cos(u), math.sin(u) * math.cos(INC), math.sin(u) * math.sin(INC)
    lon = raan - W_T * (m - 600.0)
    c, s = math.cos(lon), math.sin(lon)
    return np.array([x * c - y * s, x * s + y * c, z]) * R_ORB
