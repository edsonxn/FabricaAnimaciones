# -*- coding: utf-8 -*-
"""INTERFAZ DEL PIP-BOY sobre cada toma 3D de fo_misiones_crueles (15-dic-2026, copia de la de fo_nv_enemigos del 10-dic; copia del hud de fo_mojave_despues del 3-dic: el MARCO fijo del Pip-Boy es interfaz fija, U19), adaptada de videos/_atlas_yermo/montaje.py:
marco fijo (pestañas EST · INV · DATOS · MAPA · RADIO con MAPA en escuadra, zona y año abajo, banda oscura), marcadores del
mapa anclados a las `anclas` del render, pegatinas ancladas, sellos, avisos y contadores de mg_fo, y el acabado de fósforo
(brillo, viñeta y barrido; sin encendido/apagado de CRT: la toma va dentro del video). Contrato en atlas/tomas.py.
    python videos/fo_misiones_crueles/atlas/hud.py [<toma> …] [--cuadros]   → atlas/final/<toma>.mp4 (o previews/hud_<toma>.jpg)
"""
import json
import math, random
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
RAIZ = os.path.dirname(os.path.dirname(V))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import mg_fo as F  # noqa: E402

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
FPS, ANCHO, ALTO = 30, 1920, 1080
PEG = os.path.join(V, "pegatinas")
LISTA = json.load(open(os.path.join(AQUI, "tomas", "_lista.json"), encoding="utf-8"))
HUD = json.load(open(os.path.join(AQUI, "tomas", "_hud.json"), encoding="utf-8"))
VERDE, FONDO, APAGADO = F.VERDE, F.FONDO, F.APAGADO
# 15-dic (excepción a §R54): HUD y rótulos COMPARTIDOS en estilo_comun.json (lo que el visto bueno de T1 cambie, aquí)
ESTILO = json.load(open(os.path.join(AQUI, "estilo_comun.json"), encoding="utf-8"))
_EH, _ROT = ESTILO["hud"], {k: v for k, v in ESTILO["rotulos"].items() if not k.startswith("_")}
PLACA = int(_EH.get("placa", 170))
PLACA_SUB = int(_EH.get("placa_sub", 235))   # 15-dic §R72: subtítulo de marcador sobre placa casi opaca


def _rotulo(x):
    if isinstance(x, str):
        x = _ROT.get(x, x)
        return x.upper() if _EH.get("mayusculas", True) else x
    if isinstance(x, list):
        return [_rotulo(y) for y in x]
    return x


for _hs in HUD.values():
    for _h in _hs:
        for _k in ("titulo", "sub", "texto", "l1", "l2", "falso", "real", "etiqueta"):
            if _h.get(_k):
                _h[_k] = _rotulo(_h[_k])
        if _h.get("tipo") == "terminal":
            _h["lineas"] = [[l[0], _rotulo(l[1])] + list(l[2:]) for l in _h.get("lineas", [])]


def rgb(c):
    if c is None:
        return VERDE
    if isinstance(c, (list, tuple)):
        return tuple(c)
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def suave(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def env(t, dur, ent=.25, sal=.3):
    if t < 0 or t > dur:
        return 0.0
    return min(1.0, t / ent if ent else 1, (dur - t) / sal if sal else 1)


def fb(t, peso="Bold Condensed"):
    return F.fuente("b", int(round(t * _EH.get("escala_texto", 1.0))), peso)


def texto(d, xy, s, f, color, a, anc="la"):
    F._txt(d, xy, s, f, color, anc, int(255 * a))


def pega(img, arr, x, y, anc="lt", fondo=False):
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


# ------------------------------------------------------------------ piezas
def marcador(img, g, h, p):
    t0, t1 = h["t0"], h["t1"]
    if p is None or not (t0 <= g < t1):
        return
    color = rgb(h.get("color"))
    t, a = g - t0, env(g - t0, t1 - t0, .25, .3)
    x, y = p
    if not (-20 <= x <= ANCHO + 20 and 60 <= y <= 1000):       # el sujeto salió del cuadro: su rótulo no se queda huérfano
        return
    q_ = h.get("sube", 0); y -= float(np.interp(g, [k[0] for k in q_], [k[1] for k in q_])) if isinstance(q_, list) else q_      # 25-dic: `sube` también por claves (rótulo a los pies)
    #                     # 20-dic: rombo y corchetes encima del objeto, sin taparlo (T2: la Lanza en la copa)
    d = ImageDraw.Draw(img)
    s = 46 - 26 * suave(t / .35)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = x + sx * s, y + sy * s
            d.line([(cx, cy - sy * 12), (cx, cy), (cx - sx * 12, cy)], fill=color + (int(255 * a),), width=3)
    r = 7
    d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=color + (int(255 * a),))
    k = suave((t - .12) / .3)
    dy = -1 if h.get("_lado", h.get("lado", "arriba")) == "arriba" else 1
    y2 = y + dy * (26 + h.get("largo", 90) * k)
    d.line([(x, y + dy * 24), (x, y2)], fill=color + (int(220 * a),), width=2)
    if k > .3:
        f = fb(40)
        titulo, sub = h.get("titulo", ""), h.get("sub")
        tw = d.textlength(titulo, font=f)
        xt = min(max(x, tw / 2 + 40), ANCHO - tw / 2 - 40)
        yt = y2 - 26 if dy < 0 else y2 + 24
        if sub and dy < 0:
            yt -= 34
        yt = min(max(yt, ARRIBA_MIN + 30), ABAJO_MAX - (75 if sub else 30))      # nunca encima de las pestañas ni de la línea de abajo
        vis = titulo[:int(max(0, (t - .2) * 70))]
        caja = (xt - tw / 2 - 14, yt - 26, xt + tw / 2 + 14, yt + 24)
        d.rectangle(caja, fill=FONDO + (int(PLACA * a),))
        d.line([(caja[0], caja[3]), (caja[2], caja[3])], fill=color + (int(255 * a),), width=2)
        texto(d, (xt - tw / 2, yt), vis, f, color, a, "lm")
        if sub and t > .5:
            # 15-dic (§R72, revisión del director): el subtítulo iba sin placa sobre el edificio y no se leía → placa OPACA propia
            fs, a2 = fb(30, "SemiBold Condensed"), env(t - .5, t1 - t0 - .5, .25, .3) * a
            sw = d.textlength(sub, font=fs)
            d.rectangle((xt - sw / 2 - 12, yt + 46 - 21, xt + sw / 2 + 12, yt + 46 + 21), fill=FONDO + (int(PLACA_SUB * a2),))
            texto(d, (xt, yt + 46), sub, fs, color, a2, "mm")


def reticula(img, g, h):
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    t, a = g - t0, env(g - t0, t1 - t0, .3, .4)
    d = ImageDraw.Draw(img)
    cx, cy = ANCHO // 2, ALTO // 2
    R = 380 - 60 * suave(t / .6)
    for sx in (-1, 1):
        for sy in (-1, 1):
            pts = [(cx + sx * R * 1.5, cy + sy * (R - 70)), (cx + sx * R * 1.5, cy + sy * R), (cx + sx * (R * 1.5 - 70), cy + sy * R)]
            d.line([(x + 3, y + 3) for x, y in pts], fill=(0, 10, 0, int(150 * a)), width=7)
            d.line(pts, fill=VERDE + (int(255 * a),), width=7)
    for k in range(-6, 7):
        Lk = 22 if k % 3 == 0 else 10
        d.line([(cx + k * 40, cy - Lk), (cx + k * 40, cy + Lk)], fill=VERDE + (int(120 * a),), width=2)
    texto(d, (cx, cy - R - 30), h.get("texto", "VISTA CENITAL"), fb(42), VERDE, a, "mm")


def sello(img, g, h):
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    color = rgb(h.get("color", "#ffc04a"))
    l1, l2 = h["l1"], h.get("l2") or ""
    t, a = g - t0, env(g - t0, t1 - t0, .05, .3)
    f1, f2 = fb(92), fb(38, "SemiBold Condensed")
    d0 = ImageDraw.Draw(img)
    tw = max(d0.textlength(l1, font=f1), d0.textlength(l2, font=f2) if l2 else 0) + 80
    alto = 220 if l2 else 150
    lien = Image.new("RGBA", (int(tw) + 40, alto), (0, 0, 0, 0))
    d = ImageDraw.Draw(lien)
    W_, H_ = lien.size
    d.rectangle((10, 10, W_ - 10, H_ - 10), fill=tuple(FONDO) + (235,), outline=color + (255,), width=8)
    d.rectangle((24, 24, W_ - 24, H_ - 24), outline=color + (200,), width=3)
    d.text((W_ / 2, 92 if l2 else H_ / 2), l1, font=f1, fill=color + (255,), anchor="mm")
    if l2:
        d.text((W_ / 2, 166), l2, font=f2, fill=color + (255,), anchor="mm")
    k = 1.5 - .5 * suave(t / .14)
    lien = lien.rotate(h.get("giro", -8), resample=Image.BICUBIC, expand=True)
    sc = h.get("escala", 1.0)
    lien = lien.resize((max(1, int(lien.width * k * sc)), max(1, int(lien.height * k * sc))), Image.BILINEAR)
    arr = np.array(lien); arr[..., 3] = (arr[..., 3] * a * min(1, t / .06 + .2)).astype(np.uint8)
    x, y = h["xy"]
    img.alpha_composite(Image.fromarray(arr), (int(x - lien.width / 2), int(y - lien.height / 2)))


def tachon(img, g, h):
    """EL ALIAS TACHADO (T9 Nipton: «Un tal señor Fox… El señor Fox era Vulpes Inculta»): placa con el nombre que se usó
    (`falso`, con su `sub`); en `tacha` una raya ROJA la cruza de izquierda a derecha con un temblor de rotulador, la placa
    se apaga a gris y debajo se escribe letra a letra el nombre real (`real`, en `color`). xy = centro de la placa."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    t, a = g - t0, env(g - t0, t1 - t0, .25, .3)
    color = rgb(h.get("color", "#c0302a"))
    tacha = h.get("tacha", t0 + 1.0) - t0
    k = suave((t - tacha) / .45)
    x, y = h.get("xy", (960, 300))
    d = ImageDraw.Draw(img)
    f = fb(78)
    falso = h["falso"]
    tw = d.textlength(falso, font=f)
    caja = (x - tw / 2 - 30, y - 58, x + tw / 2 + 30, y + 58)
    d.rectangle(caja, fill=FONDO + (int(200 * a),))
    gris = tuple(int(c0 + (150 - c0) * k) for c0 in rgb("#ffc04a"))
    d.line([(caja[0], caja[3]), (caja[2], caja[3])], fill=gris + (int(255 * a),), width=3)
    texto(d, (x, y - 6), falso, f, gris, a, "mm")
    if h.get("sub"):
        texto(d, (x, caja[1] - 22), h["sub"], fb(36, "SemiBold Condensed"), gris, a, "mm")
    if t >= tacha:
        xe = caja[0] - 10 + (caja[2] - caja[0] + 20) * k
        pts = [(caja[0] - 10 + i * 18, y - 6 + 5 * math.sin(i * 1.7 + g * 9)) for i in range(int((xe - caja[0] + 10) / 18) + 1)]
        if len(pts) > 1:
            d.line(pts, fill=rgb("#c0302a") + (int(255 * a),), width=11, joint="curve")
        kr = (t - tacha - .35) / .9
        if kr > 0:
            real = h["real"]
            vis = real[:int(len(real) * min(1, kr)) + 1]
            f2 = fb(92)
            rw = d.textlength(real, font=f2)
            caja2 = (x - rw / 2 - 30, caja[3] + 22, x + rw / 2 + 30, caja[3] + 142)
            d.rectangle(caja2, fill=FONDO + (int(215 * a),))
            d.line([(caja2[0], caja2[3]), (caja2[2], caja2[3])], fill=color + (int(255 * a),), width=4)
            texto(d, (x - rw / 2, (caja2[1] + caja2[3]) / 2), vis, f2, color, a, "lm")


_FN = {}


def pieza(img, g, h, p):
    """pegatina / aviso / contador de mg_fo, con su fn(dt, dur, marcas) → BGRA."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    k = id(h)
    if k not in _FN:
        if h["tipo"] == "pegatina":
            _FN[k] = F.pegatina(os.path.join(PEG, h["slug"] + ".png"), h.get("titulo"), tam=h.get("tam", 260), giro=h.get("giro", -4.0))
        elif h["tipo"] == "aviso":
            _FN[k] = F.aviso(h["texto"], h.get("sub"))
        elif h["tipo"] == "contador":
            _FN[k] = F.contador(h["a"], h.get("unidad", ""), h["etiqueta"], desde=h.get("de", 0))
    marcas = [m - t0 for m in h.get("marcas", [])]
    arr = _FN[k](g - t0, t1 - t0, marcas)
    if h["tipo"] == "pegatina" and p is not None and "xy" not in h:
        pega(img, arr, p[0], p[1] - 30, "cb")
    else:
        x, y = h.get("xy", (ANCHO / 2, ALTO * .2))
        pega(img, arr, x, y, h.get("anc", "cm"), fondo=h["tipo"] == "aviso")


# ------------------------------------------------------------------ piezas de fo_nv_enemigos (10-dic): YA USADAS en el canal → NO se reusan
# como ★ en este video (U19/§R58); solo el marco fijo, marcador, zona y año son interfaz fija. Las nuevas van al final del archivo.
def terminal(img, g, h):
    """TERMINAL que teclea (T1: «si tú le lanzas misiles nucleares»): caja RobCo con cabecera; cada línea (t, texto) se
    escribe letra a letra (22 letras/s) con cursor que parpadea; `rojo` = índice de la línea que se enciende en ámbar al
    terminar (la orden). xy = esquina sup. izq.; t0/t1 = entra (se despliega de arriba abajo) / sale."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    a = env(g - t0, t1 - t0, .25, .3)
    x, y = h.get("xy", (120, 200)); W = h.get("ancho", 620); lin = h["lineas"]; H = 76 + 54 * len(lin)
    hh = int(H * suave((g - t0) / .25))
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    d.rectangle((x, y, x + W, y + hh), fill=tuple(FONDO) + (int(225 * a),), outline=VERDE + (int(255 * a),), width=3)
    if hh > 60:
        texto(d, (x + 22, y + 34), h.get("titulo", "ROBCO TERMLINK"), fb(30), VERDE, a, "lm")
        d.line([(x + 14, y + 60), (x + W - 14, y + 60)], fill=VERDE + (int(180 * a),), width=2)
    f = F.fuente("mb", 36)
    for i, (tl, txt) in enumerate(lin):
        yy = y + 96 + 54 * i
        if g < tl or yy > y + hh - 10:
            continue
        n = min(len(txt), int((g - tl) * 22))
        lleno = n == len(txt)
        col = rgb(h.get("color_orden", "#ffc04a")) if (i == h.get("rojo", -1) and lleno) else VERDE
        texto(d, (x + 26, yy), txt[:n], f, col, a, "lm")
        ultimo = all(g < lin[j][0] for j in range(i + 1, len(lin)))
        if ultimo and (not lleno or int(g * 2.5) % 2 == 0):
            cx = x + 26 + d.textlength(txt[:n], font=f) + 6
            d.rectangle((cx, yy - 18, cx + 18, yy + 18), fill=col + (int(230 * a),))
    img.alpha_composite(capa)


def espejismo(img, g, h, p):
    """EL OSO QUE SE MULTIPLICA (T1: «se multiplica cuando le disparas… no todo lo que ves de ese oso es real»): la
    pegatina real con su nombre; en cada t de `divide` sale una COPIA que se aparta hacia un lado (fantasma naranja,
    translúcida, temblando); en `duda` las copias tiemblan fuerte y se deshacen en 1 s: queda una. Anclada como pegatina."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1) or p is None:
        return
    k = id(h)
    if k not in _FN:
        _FN[k] = F.pegatina(os.path.join(PEG, h["slug"] + ".png"), h.get("titulo"), tam=h.get("tam", 260), giro=h.get("giro", -4.0))
        _FN[(k, "c")] = F.pegatina(os.path.join(PEG, h["slug"] + ".png"), None, tam=h.get("tam", 260), giro=0.0)
    arr = _FN[k](g - t0, t1 - t0, [])
    cop = _FN[(k, "c")](max(.6, g - t0), t1 - t0, [])
    duda = h.get("duda", 1e9); se_va = suave((g - duda) / 1.0)
    offs = [(-1, -.15), (1, -.05), (-.6, .35), (.7, .4)]
    for i, td in enumerate(h.get("divide", [])):
        e = g - td
        if e < 0 or se_va >= 1:
            continue
        ox, oy = offs[i % len(offs)]
        s = suave(e / .45); tiembla = (3 + 22 * se_va) * math.sin(g * 37 + i * 2.1)
        dx = ox * cop.shape[1] * .62 * s + tiembla; dy = oy * cop.shape[0] * .45 * s + tiembla * .5
        c = cop.copy().astype(np.float32)
        c[..., :3] = c[..., :3] * .55 + np.array([40, 140, 255], np.float32) * .45        # BGR: naranja fantasma
        c[..., 3] *= .62 * s * (1 - se_va)
        if se_va > 0:                                                                     # se deshace en tiras
            filas = (np.arange(c.shape[0]) // 6) % 2 == 0
            c[filas, :, 3] *= 1 - se_va
            c = np.roll(c, int(30 * se_va * math.sin(g * 23 + i)), axis=1)
        pega(img, c.clip(0, 255).astype(np.uint8), p[0] + dx, p[1] - 30 + dy, "cb")
    pega(img, arr, p[0], p[1] - 30, "cb")


def interferencia(fr, g, h):
    """INTERFERENCIA del Pip-Boy (T1: el mapa cambia del Mojave a Zion como al viajar a un DLC): ruido de estática, rodillo
    horizontal y una franja que barre, en `dur` s centrados en `t` (el cambio de mapa ocurre en el pico)."""
    e = (g - h["t"]) / (h.get("dur", .6) / 2)
    if abs(e) >= 1:
        return fr
    k = 1 - abs(e)
    rng = np.random.default_rng(int(g * 1000))
    ruido = rng.integers(0, 255, (ALTO // 4, ANCHO // 4), dtype=np.uint8)
    ruido = cv2.resize(ruido, (ANCHO, ALTO), interpolation=cv2.INTER_NEAREST).astype(np.float32)[..., None]
    verde = np.array([70, 255, 40], np.float32) / 255
    out = fr.astype(np.float32)
    out = np.roll(out, int(140 * k * math.sin(g * 31)), axis=0)
    out = out * (1 - .75 * k) + ruido * verde * .9 * k
    y = int((g * 2400) % ALTO); out[max(0, y - 40):y + 40] *= 1.6
    return np.clip(out, 0, 255).astype(np.uint8)


def misiones(img, g, h):
    """BÚSQUEDA EN LAS MISIONES DEL PIP-BOY (T2: «unas cuevas que no pertenecen a ninguna misión»): panel DATOS · MISIONES
    con renglones tapados que una barra de búsqueda recorre; en `nada` la barra se queda vacía, sale el lugar buscado y el
    sello «SIN MISIÓN» en ámbar. xy = esquina sup. izq.; t0/t1 = entra / sale."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    a = env(g - t0, t1 - t0, .25, .3)
    x, y = h.get("xy", (110, 180)); W, H = h.get("ancho", 600), 430
    hh = int(H * suave((g - t0) / .3))
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    d.rectangle((x, y, x + W, y + hh), fill=tuple(FONDO) + (int(225 * a),), outline=VERDE + (int(255 * a),), width=3)
    if hh > 70:
        texto(d, (x + 22, y + 34), "DATOS · MISIONES", fb(30), VERDE, a, "lm")
        d.line([(x + 14, y + 60), (x + W - 14, y + 60)], fill=VERDE + (int(180 * a),), width=2)
    nada = h["nada"]; filas = 6
    barrido = (g - t0 - .3) * 9 if g < nada else None
    for i in range(filas):
        yy = y + 92 + 44 * i
        if yy > y + hh - 20:
            break
        largo = (.45 + .4 * ((i * 37) % 11) / 11) * (W - 80)
        on = barrido is not None and int(barrido) % filas == i and barrido > 0
        d.rectangle((x + 30, yy - 12, x + 30 + largo, yy + 12), fill=(VERDE if on else APAGADO) + (int((200 if on else 120) * a),))
    if g >= nada:
        k = suave((g - nada) / .3)
        yb = y + H - 72
        texto(d, (x + 30, yb - 6), h.get("lugar", "")[:int((g - nada) * 40)], fb(34), VERDE, a, "lm")
        if g >= nada + .45:
            e = g - nada - .45; sc = 1.6 - .6 * suave(e / .15)
            f = fb(int(54 * sc)); txt = h.get("sello", "SIN MISIÓN"); col = rgb(h.get("color", "#ffc04a"))
            tw = d.textlength(txt, font=f); cx, cy = x + W - 40 - tw / 2, yb - 70
            d.rectangle((cx - tw / 2 - 16, cy - 36 * sc, cx + tw / 2 + 16, cy + 36 * sc), outline=col + (int(255 * a * k),), width=5)
            texto(d, (cx, cy), txt, f, col, a * k, "mm")
    img.alpha_composite(capa)


def ficha_vats(img, g, h, p):
    """FICHA V.A.T.S. (T2: «Nivel dieciocho, trescientos puntos de vida y setenta de daño por golpe»): corchetes de mira que
    se cierran sobre el ancla, el nombre arriba y una barra por dato que se llena contando en su marca (`datos` = [(t,
    etiqueta, valor, tope)]); en `golpe` la ficha da un sacudón y salta el daño en ámbar."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1) or p is None:
        return
    a = env(g - t0, t1 - t0, .2, .3)
    golpe = h.get("golpe", 1e9); eg = g - golpe
    sac = 14 * math.sin(eg * 60) * math.exp(-eg * 6) if eg > 0 else 0
    x, y = p[0] + sac, p[1]
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    S = 230 - 90 * suave((g - t0) / .35); Sy = S * 1.3
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = x + sx * S * .8, y + sy * Sy
            d.line([(cx, cy - sy * 34), (cx, cy), (cx - sx * 34, cy)], fill=VERDE + (int(255 * a),), width=5)
    texto(d, (x, y - Sy - 34), h.get("titulo", ""), fb(40), VERDE, a, "mm")
    xb = min(x + S * .8 + 50, ANCHO - 470); yb = max(y - 90, 170)              # nunca sobre las pestañas del Pip-Boy
    for i, (td, etq, val, tope) in enumerate(h.get("datos", [])):
        if g < td:
            continue
        k = suave((g - td) / .7); yy = yb + 72 * i
        texto(d, (xb, yy), etq, fb(30, "SemiBold Condensed"), VERDE, a, "lm")
        num = str(int(round(val * k)))
        texto(d, (xb + 400, yy), num, F.fuente("mb", 36), VERDE, a, "rm")
        d.rectangle((xb, yy + 22, xb + 400, yy + 34), outline=VERDE + (int(160 * a),), width=2)
        d.rectangle((xb + 2, yy + 24, xb + 2 + 396 * k * min(1, val / tope), yy + 32), fill=VERDE + (int(235 * a),))
    if eg > 0:
        k = suave(eg / .2) * (1 - suave((eg - 1.2) / .4))
        texto(d, (x + 40, y - 40 - 50 * suave(eg / .6)), h.get("dano", "-70"), fb(int(70 + 20 * math.exp(-eg * 5))), rgb("#ffc04a"), a * k, "mm")
    img.alpha_composite(capa)


def ficha_arma(img, g, h):
    """FICHA DE ARMA DEL PIP-BOY (20-dic, fo_misiones_crueles T2 · animación nueva §R48): el panel de inventario de un arma entra de
    lado; sus filas (`filas` = [(t, etiqueta, valor, color|None)]) se escriben en su marca y la barra CND se vacía según `cnd`
    ([[t, 0-1], …]); en `rompe` la barra parpadea en rojo, el panel da un sacudón y se estampa «ROTA». xy = esquina sup. izq."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    a = env(g - t0, t1 - t0, .3, .3)
    x0, y0 = h.get("xy", (1290, 200)); W = h.get("ancho", 560)
    er = g - h.get("rompe", 1e9)
    sac = 12 * math.sin(er * 55) * math.exp(-er * 5) if er > 0 else 0
    x = x0 + (1 - suave((g - t0) / .4)) * 140 + sac; y = y0
    filas = h.get("filas", [])
    H = 110 + 64 * len(filas) + 80
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    d.rectangle((x, y, x + W, y + H), fill=tuple(FONDO) + (int(190 * a),), outline=VERDE + (int(200 * a),), width=3)
    texto(d, (x + 24, y + 44), h.get("titulo", ""), fb(44), VERDE, a, "lm")
    d.line([(x + 20, y + 82), (x + W - 20, y + 82)], fill=VERDE + (int(160 * a),), width=2)
    for i, (tf, etq, val, col) in enumerate(filas):
        if g < tf:
            continue
        k = suave((g - tf) / .35); yy = y + 120 + 64 * i
        c_ = rgb(col) if col else VERDE
        texto(d, (x + 24, yy), etq, fb(32, "SemiBold Condensed"), VERDE, a * k, "lm")
        texto(d, (x + W - 24, yy), str(val)[:max(1, int(len(str(val)) * k + .999))], fb(36), c_, a * k, "rm")
    # barra de condición (CND)
    yc = y + H - 46
    fr = max(0.0, min(1.0, float(np.interp(g, [k_[0] for k_ in h.get("cnd", [[t0, 1]])], [k_[1] for k_ in h.get("cnd", [[t0, 1]])]))))
    roto = er > 0
    col = rgb("#ff4a3a") if (roto and int(er * 8) % 2 == 0) or fr < .2 else VERDE
    texto(d, (x + 24, yc), "CND", fb(30, "SemiBold Condensed"), VERDE, a, "lm")
    d.rectangle((x + 100, yc - 12, x + W - 24, yc + 12), outline=VERDE + (int(170 * a),), width=2)
    d.rectangle((x + 103, yc - 9, x + 103 + (W - 130) * fr, yc + 9), fill=col + (int(235 * a),))
    if roto:
        k = suave(er / .2); sc = 1.5 - .5 * k
        f = fb(int(70 * sc)); txt = h.get("sello", "ROTA"); cr = rgb("#ff4a3a")
        tw = d.textlength(txt, font=f); cx, cy = x + W / 2, y + H / 2 + 10
        d.rectangle((cx - tw / 2 - 18, cy - 44 * sc, cx + tw / 2 + 18, cy + 44 * sc), outline=cr + (int(255 * a * k),), width=6)
        texto(d, (cx, cy), txt, f, cr, a * k, "mm")
    img.alpha_composite(capa)


def brujula(img, g, h):
    """BRÚJULA DEL HUD DE NEW VEGAS (T3: «al suroeste de la Base Nellis»): barra con N · NE · E · SE · S · SO · O · NO que
    gira de `de` a `a` grados entre t_giro y t_giro+.8; el rumbo `marca` se enciende en ámbar al llegar. xy = centro."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    a = env(g - t0, t1 - t0, .25, .3)
    x, y = h.get("xy", (ANCHO / 2, 900)); W = h.get("ancho", 760)
    k = suave((g - h.get("t_giro", t0)) / .8); rumbo = h.get("de", 0) + (h.get("a", 225) - h.get("de", 0)) * k
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    d.rectangle((x - W / 2 - 10, y - 46, x + W / 2 + 10, y + 34), fill=tuple(FONDO) + (int(170 * a),))
    d.line([(x - W / 2, y + 20), (x + W / 2, y + 20)], fill=VERDE + (int(220 * a),), width=3)
    nom = ["N", "NE", "E", "SE", "S", "SO", "O", "NO"]
    for i in range(-24, 25):
        ang = (int(rumbo // 15) + i) * 15; dx = (ang - rumbo) * W / 200
        if abs(dx) > W / 2:
            continue
        al = a * (1 - (abs(dx) / (W / 2)) ** 3)
        if ang % 45 == 0:
            nm = nom[(ang // 45) % 8]; on = nm == h.get("marca") and k > .95
            texto(d, (x + dx, y - 10), nm, fb(40 if on else 34), rgb("#ffc04a") if on else VERDE, al, "mm")
        else:
            d.line([(x + dx, y + 8), (x + dx, y + 20)], fill=VERDE + (int(200 * al),), width=2)
    d.polygon([(x, y + 26), (x - 12, y + 44), (x + 12, y + 44)], fill=VERDE + (int(255 * a),))
    img.alpha_composite(capa)


def explorado(img, g, h):
    """BARRA «EXPLORADO» (T3: «casi nadie lo recorre entero»): se llena rápido y se ATASCA en `tope` %, parpadea y aparece
    la nota `nota`. xy = esquina sup. izq."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    a = env(g - t0, t1 - t0, .25, .3)
    x, y = h.get("xy", (110, 760)); W = h.get("ancho", 560); tope = h.get("tope", 23)
    e = g - t0; k = tope * (1 - (1 - min(1, e / .9)) ** 3)
    atasco = e > .95; parp = atasco and int(g * 6) % 2 == 0
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    d.rectangle((x, y, x + W, y + 120), fill=tuple(FONDO) + (int(200 * a),), outline=VERDE + (int(230 * a),), width=3)
    texto(d, (x + 20, y + 30), h.get("titulo", "EXPLORADO"), fb(32), VERDE, a, "lm")
    texto(d, (x + W - 20, y + 30), f"{int(k)} %", F.fuente("mb", 36), rgb("#ffc04a") if parp else VERDE, a, "rm")
    d.rectangle((x + 20, y + 62, x + W - 20, y + 92), outline=VERDE + (int(180 * a),), width=2)
    d.rectangle((x + 23, y + 65, x + 23 + (W - 46) * k / 100, y + 89), fill=VERDE + (int(240 * a),))
    if atasco and h.get("nota"):
        texto(d, (x + 20, y + 150), h["nota"][:int((e - .95) * 40)], fb(30, "SemiBold Condensed"), VERDE, a, "lm")
    img.alpha_composite(capa)


def mezcla(img, g, h, p):
    """MEZCLA (T3: «mezcla de resplandeciente y segador»): dos fichas de texto entran desde los lados hacia el ancla en
    `t_a` y `t_b`, chocan en t_b+.5 con destello y queda una sola en ámbar con `resultado`."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1) or p is None:
        return
    a = env(g - t0, t1 - t0, .2, .3)
    x, y = p[0], p[1] - h.get("sobre", 120)
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    f = fb(40); choque = h["t_b"] + .5; ec = g - choque
    for lado, tt, txt in ((-1, h["t_a"], h["a"]), (1, h["t_b"], h["b"])):
        if g < tt or ec > .15:
            continue
        e = suave((g - tt) / .45); junta = 1 - suave((ec + .5) / .5)
        dx = lado * (230 + 330 * (1 - e)) * junta
        tw = d.textlength(txt, font=f)
        cx = x + dx
        d.rectangle((cx - tw / 2 - 16, y - 30, cx + tw / 2 + 16, y + 30), fill=tuple(FONDO) + (int(200 * a),), outline=VERDE + (int(255 * a),), width=3)
        texto(d, (cx, y), txt, f, VERDE, a, "mm")
    if ec > 0:
        k = suave(ec / .25); col = rgb(h.get("color", "#ffb347")); txt = h.get("resultado", "")
        tw = d.textlength(txt, font=fb(46))
        d.rectangle((x - tw / 2 - 20, y - 36, x + tw / 2 + 20, y + 36), fill=tuple(FONDO) + (int(220 * a),), outline=col + (int(255 * a * k),), width=4)
        texto(d, (x, y), txt, fb(46), col, a * k, "mm")
        if ec < .3:
            r_ = 40 + 300 * ec
            d.ellipse((x - r_, y - r_ * .5, x + r_, y + r_ * .5), outline=col + (int(255 * (1 - ec / .3) * a),), width=6)
    img.alpha_composite(capa)


def cota(img, g, h, an):
    """COTA (T5: «a pocos minutos de la Franja»): línea de medida entre dos anclas (`de`, `a`) que se dibuja desde `de` con
    topes en los extremos y la etiqueta en medio sobre una caja; el tramo es punteado como una regla."""
    t0, t1 = h["t0"], h["t1"]
    p, q = an(h["de"]), an(h["a"])
    if not (t0 <= g < t1) or p is None or q is None:
        return
    a = env(g - t0, t1 - t0, .2, .3); k = suave((g - t0) / .7)
    x0, y0 = p; x1, y1 = x0 + (q[0] - x0) * k, y0 + (q[1] - y0) * k
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    L = math.hypot(x1 - x0, y1 - y0); n = int(L // 22)
    for i in range(n):
        if i % 2 == 0:
            e0, e1 = i / max(1, n), (i + 1) / max(1, n)
            d.line([(x0 + (x1 - x0) * e0, y0 + (y1 - y0) * e0), (x0 + (x1 - x0) * e1, y0 + (y1 - y0) * e1)], fill=VERDE + (int(255 * a),), width=5)
    ang = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(ang) * 22, math.cos(ang) * 22
    for (x, y) in ((x0, y0), (x1, y1)) if k > .98 else ((x0, y0),):
        d.line([(x - nx, y - ny), (x + nx, y + ny)], fill=VERDE + (int(255 * a),), width=5)
    if k > .6:
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - 40; txt = h.get("texto", ""); f = fb(38)
        tw = d.textlength(txt, font=f); al = a * suave((k - .6) / .3)
        d.rectangle((mx - tw / 2 - 16, my - 28, mx + tw / 2 + 16, my + 28), fill=tuple(FONDO) + (int(210 * al),), outline=VERDE + (int(255 * al),), width=3)
        texto(d, (mx, my), txt, f, rgb(h.get("color", "#ffc04a")), al, "mm")
    img.alpha_composite(capa)


def quemadura(img, g, h):
    """QUEMADURA (T5: «un aliento de fuego que te sigue quemando cinco segundos»): icono de llama dentro de un anillo que se
    vacía como un reloj en `dur` s mientras cuenta de `seg` a 0; la cifra late en naranja. xy = centro."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    a = env(g - t0, t1 - t0, .2, .3)
    x, y = h.get("xy", (1600, 360)); R_ = 120; seg = h.get("seg", 5); dur = h.get("dur", 2.5)
    k = min(1, max(0, (g - t0 - .3) / dur)); quedan = seg * (1 - k)
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa); col = rgb("#ffb347")
    d.ellipse((x - R_ - 20, y - R_ - 20, x + R_ + 20, y + R_ + 20), fill=tuple(FONDO) + (int(190 * a),))
    d.arc((x - R_, y - R_, x + R_, y + R_), -90, -90 + 360 * (1 - k), fill=col + (int(255 * a),), width=14)
    fl = [(x, y - 70), (x + 34, y - 10), (x + 22, y + 30), (x, y + 12), (x - 22, y + 30), (x - 34, y - 10)]
    tem = 4 * math.sin(g * 30)
    d.polygon([(px + tem * (py < y), py) for px, py in fl], fill=col + (int(220 * a),))
    texto(d, (x, y + 72), f"{quedan:.1f} s", F.fuente("mb", 40), col, a * (.75 + .25 * math.sin(g * 12)), "mm")
    texto(d, (x, y - R_ - 46), h.get("titulo", "QUEMADURA"), fb(36), col, a, "mm")
    img.alpha_composite(capa)


def sin_icono(img, g, h, p):
    """EL HUECO DEL MARCADOR (T6: «que no aparece en tu Pip-Boy. Ni marcador, ni nombre.»): sobre el ancla, un rombo PUNTEADO
    vacío donde iría el icono, con un «?» que parpadea; al lado una lista que se va tachando: `filas` = [(t, texto)] —
    cada una aparece en su t con una X ámbar."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1) or p is None:
        return
    a = env(g - t0, t1 - t0, .2, .3); x, y = p
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    r_ = 46 * (1.4 - .4 * suave((g - t0) / .3))
    rombo = [(x, y - r_), (x + r_, y), (x, y + r_), (x - r_, y), (x, y - r_)]
    for (ax, ay), (bx, by) in zip(rombo, rombo[1:]):
        for i in range(0, 8, 2):
            e0, e1 = i / 8, (i + 1) / 8
            d.line([(ax + (bx - ax) * e0, ay + (by - ay) * e0), (ax + (bx - ax) * e1, ay + (by - ay) * e1)], fill=VERDE + (int(255 * a),), width=4)
    if int(g * 3) % 2 == 0:
        texto(d, (x, y), "?", fb(52), VERDE, a, "mm")
    xb, yb = min(x + 90, ANCHO - 430), y - 70
    n_ = sum(g >= f_[0] for f_ in h.get("filas", []))
    if n_:                                                 # 24-dic §R72: placa opaca
        d.rectangle((xb - 24, yb - 38, xb + 330, yb + 66 * n_ - 28), fill=tuple(FONDO) + (int(230 * a),))
    for i, (tf, txt) in enumerate(h.get("filas", [])):
        if g < tf:
            continue
        e = g - tf; yy = yb + 66 * i; f = fb(40)
        texto(d, (xb, yy), txt, f, VERDE, a * suave(e / .2), "lm")
        if e > .25:
            k = suave((e - .25) / .2); tw = d.textlength(txt, font=f)
            d.line([(xb - 6, yy), (xb - 6 + (tw + 12) * k, yy)], fill=rgb("#ffc04a") + (int(255 * a),), width=5)
            cx = xb + tw + 40
            if k > .9:
                d.line([(cx - 14, yy - 14), (cx + 14, yy + 14)], fill=rgb("#ffc04a") + (int(255 * a),), width=6)
                d.line([(cx + 14, yy - 14), (cx - 14, yy + 14)], fill=rgb("#ffc04a") + (int(255 * a),), width=6)
    img.alpha_composite(capa)


# ------------------------------------------------------------------ piezas NUEVAS de fo_misiones_crueles (28-dic-2026); todas sobre placa opaca (§R72)
AMBAR, ROJO, PAPEL = rgb("#ffc04a"), rgb("#ff5a48"), (232, 221, 184)
ACIDO_ = rgb("#c8e04a")


def _capa(img):
    c = Image.new("RGBA", img.size, (0, 0, 0, 0))
    return c, ImageDraw.Draw(c)


def _placa(d, caja, a, col=None, op=232, w=3):
    d.rectangle(caja, fill=tuple(FONDO) + (int(op * a),), outline=(tuple(col) + (int(255 * a),)) if col else None, width=w)


def _estampa(img, tx, cx, cy, tam, col, e, giro=-9):
    """sello de goma que cae de golpe: grande → su tamaño, con un latigazo."""
    if e < 0:
        return
    k = suave(e / .13); f = fb(tam); w = ImageDraw.Draw(img).textlength(tx, font=f)
    L = Image.new("RGBA", (int(w) + 70, int(tam * 1.55)), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle((4, 4, L.width - 5, L.height - 5), fill=tuple(FONDO) + (238,), outline=tuple(col) + (255,), width=8); d.text((L.width / 2, L.height / 2), tx, font=f, fill=tuple(col) + (255,), anchor="mm")
    s = 1.7 - .7 * k; L = L.rotate(giro, resample=Image.BICUBIC, expand=True)
    if s != 1:
        L = L.resize((int(L.width * s), int(L.height * s)), Image.BILINEAR)
    b = np.array(L); b[..., 3] = (b[..., 3] * min(1, .25 + e / .1)).astype(np.uint8)
    img.alpha_composite(Image.fromarray(b), (max(0, int(cx - L.width / 2)), max(0, int(cy - L.height / 2))))


def recibo(img, g, h, p):
    """T1: el recibo de compra de la Legión, renglón por renglón (papel del holodisco): concepto … chapas; el total rueda solo."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .22, .3); x, y = h["xy"]; W = 620; capa, d = _capa(img); F_ = h["filas"]; e0 = suave((g - t0) / .35)
    H = 150 + 92 * len(F_) + 96; Hv = 110 + (H - 110) * e0
    d.rectangle((x, y, x + W, y + Hv), fill=(22, 26, 14, int(244 * a)), outline=PAPEL + (int(255 * a),), width=4)
    for i in range(0, W, 26):                                              # borde dentado del papel
        d.polygon([(x + i, y + Hv), (x + i + 13, y + Hv + 15), (x + i + 26, y + Hv)], fill=(22, 26, 14, int(244 * a)), outline=PAPEL + (int(255 * a),))
    texto(d, (x + W / 2, y + 44), h["titulo"], fb(50), PAPEL, a, "mm"); texto(d, (x + W / 2, y + 92), h["sub"], fb(36, "SemiBold Condensed"), PAPEL, a, "mm")
    d.line([(x + 26, y + 120), (x + W - 26, y + 120)], fill=PAPEL + (int(255 * a),), width=3); tot = 0
    for i, (t, txt, n) in enumerate(F_):
        k = suave((g - t + .08) / .22); tot += n * suave((g - t) / .45); yy = y + 170 + 92 * i
        if k <= 0:
            continue
        col = AMBAR if i == h.get("clave") else PAPEL
        texto(d, (x + 34, yy), txt[:int(len(txt) * k + .999)], fb(42), col, a, "lm"); texto(d, (x + W - 34, yy), (("+ " if i else "") + f"{n:,}".replace(",", " ")), fb(54), col, a * k, "rm")
    if e0 > .95:
        yy = y + H - 52; d.line([(x + 26, yy - 40), (x + W - 26, yy - 40)], fill=PAPEL + (int(255 * a),), width=3)
        texto(d, (x + 34, yy), "TOTAL EN CHAPAS", fb(40), VERDE, a, "lm"); texto(d, (x + W - 34, yy), f"{int(round(tot)):,}".replace(",", " "), fb(60), VERDE, a, "rm")
    img.alpha_composite(capa)
    if h.get("sello"):
        ts, tx = h["sello"]; _estampa(img, tx, x + W / 2, y + H * .56, 66, ROJO, g - ts)


def competencia(img, g, h, p):
    """T2: el libro de cuentas de Alice: cada competidor se quema de izquierda a derecha y queda en CENIZAS."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .22, .3); x, y = h["xy"]; W = 560; capa, d = _capa(img); F_ = h["filas"]; H = 84 + 96 * len(F_)
    _placa(d, (x, y, x + W, y + H), a, VERDE, 236, 4); d.rectangle((x, y, x + W, y + 66), fill=VERDE + (int(255 * a),)); texto(d, (x + W / 2, y + 34), h["titulo"], fb(46), tuple(FONDO), a, "mm")
    for i, (te, tq, n) in enumerate(F_):
        k = suave((g - te + .05) / .2); yy = y + 122 + 96 * i
        if k <= 0:
            continue
        q = suave((g - tq) / .55) if tq else 0; f = fb(46); tw = d.textlength(n, font=f)
        texto(d, (x + 30, yy), n, f, tuple(int(c0 + (120 - c0) * q) for c0 in VERDE), a * k, "lm")
        if q > 0:
            xe = x + 24 + (tw + 12) * q; d.line([(x + 24, yy + 2), (xe, yy + 2)], fill=ROJO + (int(255 * a),), width=9)
            if q < 1:
                for j in range(5):
                    r = 9 + 8 * math.sin(g * 31 + j * 2.1); d.ellipse((xe - r + 7 * math.sin(j * 5 + g * 9), yy - r - 7 * j, xe + r + 7 * math.sin(j * 5 + g * 9), yy + r - 7 * j), fill=((255, 190 - 26 * j, 60, int(235 * a))))
            kc = suave((g - tq - .4) / .2)
            if kc > 0:
                d.rectangle((x + W - 176, yy - 30, x + W - 22, yy + 30), fill=ROJO + (int(255 * a * kc),)); texto(d, (x + W - 99, yy + 1), "CENIZAS", fb(38), tuple(FONDO), a * kc, "mm")
    img.alpha_composite(capa)


def contrato(img, g, h, p):
    """T2: el encargo: qué se compra, a quién y en qué estado está (el estado se teclea al final)."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); x, y = h["xy"]; W = 590; capa, d = _capa(img); F_ = h["filas"]
    _placa(d, (x, y, x + W, y + 90 + 104 * len(F_)), a, AMBAR, 236, 4); texto(d, (x + 28, y + 44), h["titulo"], fb(46), AMBAR, a, "lm"); d.line([(x + 24, y + 80), (x + W - 24, y + 80)], fill=AMBAR + (int(255 * a),), width=3)
    for i, (t, q, v, c) in enumerate(F_):
        e = g - t
        if e < 0:
            continue
        yy = y + 90 + 104 * i; texto(d, (x + 28, yy + 24), q, fb(34, "SemiBold Condensed"), VERDE, a, "lm"); texto(d, (x + 28, yy + 66), v[:int(e * 28) + 1], fb(50), ROJO if c else PAPEL, a, "lm")
    img.alpha_composite(capa)


def expediente(img, g, h, p):
    """T3: dos fichas, EL ESPÍA y QUIEN LO BUSCA; al decir «Es él» la segunda se desliza y encaja sobre la primera, y se teclea el nombre."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .22, .3); x, y = h["xy"]; W, H = 400, 232; capa, d = _capa(img); kj = suave((g - h["junta"]) / .35); ka = suave((g - h.get("entra2", t0)) / .25)
    def fic(xx, yy, tit, val, col, q):
        _placa(d, (xx, yy, xx + W, yy + H), a * q, col, 242, 4); d.rectangle((xx, yy, xx + W, yy + 58), fill=col + (int(255 * a * q),)); texto(d, (xx + W / 2, yy + 30), tit, fb(38), tuple(FONDO), a * q, "mm")
        cx, cy = xx + 76, yy + 142; c = col + (int(255 * a * q),); d.ellipse((cx - 26, cy - 52, cx + 26, cy + 2), fill=c); d.pieslice((cx - 48, cy + 6, cx + 48, cy + 110), 180, 360, fill=c)
        texto(d, (xx + 146, yy + 128), val, fb(52), col, a * q, "lm")
    fic(x, y, "EL ESPÍA", "¿?" if kj < .9 else "", ROJO, 1)
    if ka > 0:
        fic(x, y + (H + 26) * (1 - kj) + 60 * (1 - ka), "QUIEN LO BUSCA" if kj < .9 else "EL ESPÍA", "CURTIS" if kj < .9 else "", AMBAR if kj < .9 else ROJO, ka)
    if kj >= .9:
        texto(d, (x + 146, y + 104), "CURTIS", fb(44), PAPEL, a, "lm"); e = g - h["nombre"][0]
        if e > 0:
            texto(d, (x + 146, y + 170), h["nombre"][1][:int(e * 16) + 1], fb(70), ROJO, a, "lm")
    img.alpha_composite(capa)


def reloj(img, g, h, p):
    """T3: el reloj del Pip-Boy pasa de las 23:58 a la hora en que alguien sube a la torre."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .15, .3); k = suave((g - t0 - .15) / max(.3, h["llega"] - t0)); m = int(h["de"] + (h["a"] - h["de"]) * k) % 1440; x, y = h["xy"]; capa, d = _capa(img)
    _placa(d, (x, y, x + 330, y + 128), a, AMBAR if m < 720 else VERDE, 238, 4); dos = ":" if int(g * 3) % 2 or k < 1 else " "
    f = fb(104); col = AMBAR if m < 720 else VERDE; texto(d, (x + 148, y + 66), f"{m // 60:02d}", f, col, a, "rm"); texto(d, (x + 165, y + 58), dos, f, col, a, "mm"); texto(d, (x + 182, y + 66), f"{m % 60:02d}", f, col, a, "lm")
    img.alpha_composite(capa)


def nomina(img, g, h, p):
    """T4: lo que César le lleva pagado a Nero: cada mes se apila una columna de monedas."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); x, y = h["xy"]; W, H = 540, 300; capa, d = _capa(img); _placa(d, (x, y, x + W, y + H), a, AMBAR, 236, 4); texto(d, (x + 26, y + 40), h["titulo"], fb(42), AMBAR, a, "lm"); n = len(h["marcas"])
    for i, tm in enumerate(h["marcas"]):
        cx = x + 62 + i * (W - 124) / (n - 1); texto(d, (cx, y + H - 26), f"MES {i + 1}", fb(26, "SemiBold Condensed"), VERDE, a, "mm")
        for j in range(3 + i):
            k = suave((g - tm - .04 * j) / .14)
            if k > 0:
                yy = y + H - 62 - 21 * j - 40 * (1 - k); d.ellipse((cx - 32, yy - 11, cx + 32, yy + 11), fill=(150, 104, 30, int(255 * a * k)), outline=AMBAR + (int(255 * a * k),), width=3)
    img.alpha_composite(capa)


def cuenta_gas(img, g, h, p):
    """T4: la explicación de Clanden: lo que NO hace falta se tacha y lo que sí se enciende; al final, la respuesta."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); x, y = h["xy"]; W = 500; capa, d = _capa(img)
    for i, (t, tx, si) in enumerate(h["filas"]):
        k = suave((g - t + .06) / .2); yy = y + 88 * i
        if k <= 0:
            continue
        col = ACIDO_ if si else APAGADO; col = (190, 190, 180) if not si else col; xx = x + 60 * (1 - k)
        _placa(d, (xx, yy, xx + W, yy + 72), a * k, col, 238); cx, cy = xx + 40, yy + 36; c = col + (int(255 * a * k),)
        if si:
            d.line([(cx - 16, cy), (cx - 4, cy + 14), (cx + 18, cy - 14)], fill=c, width=8)
        else:
            d.line([(cx - 14, cy - 14), (cx + 14, cy + 14)], fill=ROJO + (int(255 * a * k),), width=8); d.line([(cx + 14, cy - 14), (cx - 14, cy + 14)], fill=ROJO + (int(255 * a * k),), width=8)
        texto(d, (xx + 82, yy + 37), tx, fb(44), col, a * k, "lm")
        if not si:
            kr = suave((g - t - .3) / .25); tw = d.textlength(tx, font=fb(44)); d.line([(xx + 78, yy + 38), (xx + 78 + (tw + 10) * kr, yy + 38)], fill=ROJO + (int(255 * a * k),), width=6)
    img.alpha_composite(capa)


def dialogo(img, g, h, p):
    """T4/T5: la caja de respuestas de New Vegas: las opciones aparecen, el cursor baja y se elige una (con su habilidad)."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); O = h["opciones"]; W = h.get("ancho", 1100); x, y = 960 - W / 2, h.get("y", 978 - 78 * len(O) - 20); capa, d = _capa(img); _placa(d, (x, y, x + W, y + 78 * len(O) + 18), a, AMBAR, 240, 3)
    sel = h["elige"]; ts = h["t_elige"]; cur = min(sel, max(0, int((g - t0 - .35) / .28))) if g > t0 + .35 else 0
    for i, tx in enumerate(O):
        yy = y + 9 + 78 * i; on = i == cur
        if on:
            pul = 1 if g < ts or int((g - ts) * 12) % 2 or g > ts + .4 else .35; d.rectangle((x + 10, yy + 4, x + W - 10, yy + 74), fill=AMBAR + (int((255 if g >= ts else 70) * a * pul),), outline=AMBAR + (int(255 * a),), width=3)
        texto(d, (x + 34, yy + 40), tx, fb(44), tuple(FONDO) if on and g >= ts else AMBAR, a, "lm")
    img.alpha_composite(capa)


def cuenta_quince(img, g, h, p):
    """T5: los quince: una muesca por cada uno, en grupos de cinco como las de una celda, y el número al lado."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); x, y = h["xy"]; T = h["marcas"]; n = sum(g >= t for t in T); capa, d = _capa(img); _placa(d, (x, y, x + 560, y + 196), a, ROJO, 238, 4)
    texto(d, (x + 26, y + 34), h["titulo"], fb(36), VERDE, a, "lm")
    for i in range(n):
        gr, j = divmod(i, 5); x0 = x + 34 + 122 * gr; k = suave((g - T[i]) / .1); c = ROJO + (int(255 * a),)
        if j < 4:
            d.line([(x0 + 22 * j, y + 74), (x0 + 22 * j, y + 74 + 92 * k)], fill=c, width=9)
        else:
            d.line([(x0 - 14, y + 156), (x0 - 14 + 94 * k, y + 156 - 70 * k)], fill=c, width=9)
    texto(d, (x + 474, y + 116), str(n), fb(122), ROJO, a, "mm"); img.alpha_composite(capa)


def uno_de_diez(img, g, h, p):
    """T5: diez cascos en fila; el cursor los recorre y se queda en el que toca."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); x, y = h["xy"]; W = 800; capa, d = _capa(img); _placa(d, (x, y, x + W, y + 178), a, AMBAR, 238, 4); texto(d, (x + W / 2, y + 36), h["titulo"], fb(44), AMBAR, a, "mm")
    k = (g - h["corre"]) / max(.2, h["cae"] - h["corre"]); cual = h.get("cual", 9); cur = cual if k >= 1 else int(k * (20 + cual + .5)) % 10 if k > 0 else -1
    for i in range(10):
        cx = x + 62 + i * (W - 124) / 9; cy = y + 116; fin = k >= 1 and i == cual; col = ROJO if fin or i == cur else VERDE; c = col + (int(255 * a),)
        d.pieslice((cx - 27, cy - 32, cx + 27, cy + 26), 180, 360, fill=c); d.rectangle((cx - 27, cy - 4, cx - 13, cy + 32), fill=c); d.rectangle((cx + 13, cy - 4, cx + 27, cy + 32), fill=c); d.rectangle((cx - 4, cy - 48, cx + 4, cy - 28), fill=c)
        if fin:
            r = 44 + 4 * math.sin(g * 9); d.rectangle((cx - r, cy - 58, cx + r, cy + 44), outline=c, width=5)
    img.alpha_composite(capa)


def abasto(img, g, h, p):
    """T5: lo que hay detrás de la presa: agua, comida y soldados se vacían conforme la línea se alarga."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); x, y = h["xy"]; W = 500; capa, d = _capa(img); F_ = h["filas"]; _placa(d, (x, y, x + W, y + 78 + 78 * len(F_)), a, AMBAR, 236, 4); texto(d, (x + 26, y + 38), h["titulo"], fb(42), AMBAR, a, "lm")
    for i, (t, tx) in enumerate(F_):
        yy = y + 106 + 78 * i; v = 1 - .9 * suave((g - t) / h.get("dura", 1.3)); col = VERDE if v > .5 else AMBAR if v > .25 else ROJO
        texto(d, (x + 26, yy), tx, fb(40), col, a, "lm"); d.rectangle((x + 210, yy - 19, x + W - 26, yy + 19), outline=col + (int(255 * a),), width=3); d.rectangle((x + 216, yy - 13, x + 216 + (W - 248) * v, yy + 13), fill=col + (int(255 * a),))
    img.alpha_composite(capa)


def sella(img, g, h, p):
    """sello suelto (T1/T2/T5)."""
    if h["t0"] <= g < h["t1"]:
        _estampa(img, h["texto"], *h["xy"], h.get("tam", 84), rgb(h.get("color", "#ff5a48")), g - h["t0"], h.get("giro", -6))


def hueso(img, g, h, p):
    """T1 (gancho): placa de collar en forma de hueso, colgada de su argolla: entra meciéndose y se queda quieta. titulo grande, sub chico."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1): return
    t, a = g - t0, env(g - t0, t1 - t0, .12, .3); f, fs = fb(74), fb(38, "SemiBold Condensed"); d0 = ImageDraw.Draw(img); W = int(max(d0.textlength(h["titulo"], font=f), 300) + 130); H = 176; R_ = 58
    C = Image.new("RGBA", (W + 120, H + 150), (0, 0, 0, 0)); d = ImageDraw.Draw(C); x0, y0 = 60, 120
    def forma(m, col):
        for cx in (x0 + 24, x0 + W - 24):
            for cy in (y0 + R_ - 12, y0 + H - R_ + 12): d.ellipse((cx - R_ + m, cy - R_ + m, cx + R_ - m, cy + R_ - m), fill=col)
        d.rounded_rectangle((x0 + 20 + m, y0 + 14 + m, x0 + W - 20 - m, y0 + H - 14 - m), 20, fill=col)
    forma(0, (20, 16, 10, 255)); forma(5, (214, 170, 84, 255)); forma(11, (58, 44, 22, 255))
    xm = x0 + W / 2; d.ellipse((xm - 30, y0 - 44, xm + 30, y0 + 16), outline=(20, 16, 10, 255), width=15); d.ellipse((xm - 27, y0 - 41, xm + 27, y0 + 13), outline=(224, 214, 190, 255), width=8)
    if h.get("sub"): d.text((xm, y0 + 48), h["sub"], font=fs, fill=(240, 206, 130, 255), anchor="mm")
    d.text((xm, y0 + 108), h["titulo"], font=f, fill=(255, 240, 206, 255), anchor="mm")
    an = 16 * math.exp(-t * 2.6) * math.cos(t * 8.5); Z = C.rotate(an, Image.BICUBIC, center=(xm, y0 - 30)); ar = np.array(Z); ar[..., 3] = (ar[..., 3] * a).astype(np.uint8); x, y = h["xy"]
    img.alpha_composite(Image.fromarray(ar), (int(x - C.width / 2), int(y - 30 - 260 * (1 - suave(t / .28)) ** 2 + 30)) if y - 260 * (1 - suave(t / .28)) ** 2 > 0 else (int(x - C.width / 2), 0))


def nota_pip(img, g, h, p):
    """T1: el aviso de misión del Pip-Boy: renglón que se teclea y, en t_exp, la barra de experiencia que se llena (sin cifra: no hay dato)."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1): return
    t, a = g - t0, env(g - t0, t1 - t0, .15, .3); d = ImageDraw.Draw(img); f, fs = fb(56), fb(34, "SemiBold Condensed"); x, y = h["xy"]; W = int(d.textlength(h["titulo"], font=f) + 150); k = suave(t / .12)
    d.rectangle((x, y, x + W * k, y + 190), fill=tuple(FONDO) + (int(236 * a),)); d.rectangle((x, y, x + 9, y + 190), fill=VERDE + (int(255 * a),))
    if k < .98: return
    d.polygon([(x + 58, y + 44), (x + 82, y + 68), (x + 58, y + 92), (x + 34, y + 68)], outline=VERDE + (int(255 * a),), width=5); d.ellipse((x + 51, y + 61, x + 65, y + 75), fill=VERDE + (int(255 * a),))
    texto(d, (x + 108, y + 38), h["sub"], fs, rgb("#ffc04a"), a, "lm"); texto(d, (x + 108, y + 88), h["titulo"][:int(max(0, t - .08) * 80)], f, VERDE, a, "lm")
    e = suave((g - h["t_exp"]) / .7); texto(d, (x + 34, y + 150), "EXPERIENCIA", fs, VERDE, a if g > h["t_exp"] - .3 else a * .4, "lm"); xb = x + 220
    d.rectangle((xb, y + 138, x + W - 30, y + 162), outline=VERDE + (int(255 * a),), width=3); d.rectangle((xb + 5, y + 143, xb + 5 + (x + W - 40 - xb) * (.42 + .4 * e), y + 157), fill=VERDE + (int(235 * a),))


def _rotulo_placa(img, tx, cx, cy, tam, col, a, k=1.0):
    d = ImageDraw.Draw(img); f = fb(tam); w = d.textlength(tx, font=f) / 2 + 26; h2 = tam * .72
    d.rectangle((cx - w * k, cy - h2, cx + w * k, cy + h2), fill=tuple(FONDO) + (int(238 * a),), outline=tuple(col) + (int(255 * a),), width=4)
    if k > .95: texto(d, (cx, cy), tx, f, col, a, "mm")
    return w


def dos_iguales(img, g, h, p):
    """T2: la misma etiqueta para los dos (t0 y t2) con el signo = en medio; en t_no la segunda se tacha de un trazo y tiembla."""
    t0, t1, t2, tn = h["t0"], h["t1"], h["t2"], h["t_no"]
    if not (t0 <= g < t1): return
    a = env(g - t0, t1 - t0, .12, .2); (x1, y1), (x2, y2) = h["xy"], h["xy2"]
    _rotulo_placa(img, h["l1"], x1, y1, 58, VERDE, a, suave((g - t0) / .22))
    if g < t2: return
    b = a * min(1, (g - t2) / .12); tiem = 9 * math.exp(-max(0, g - tn) * 6) * math.sin((g - tn) * 60) if g > tn else 0; w = _rotulo_placa(img, h["l2"], x2 + tiem, y2, 58, ROJO if g > tn else VERDE, b, suave((g - t2) / .22))
    d = ImageDraw.Draw(img); cx = (x1 + x2) / 2
    if g < tn:
        for s in (-13, 13): d.rounded_rectangle((cx - 34, y1 + s - 6, cx + 34, y1 + s + 6), 6, fill=VERDE + (int(255 * b),), outline=tuple(FONDO) + (int(255 * b),), width=2)
    else:
        k = suave((g - tn) / .16); d.line([(x2 - w - 18, y2 + 30), (x2 - w - 18 + (2 * w + 36) * k, y2 + 30 - 60 * k)], fill=ROJO + (int(255 * b),), width=13)


def diagnostico(img, g, h, p):
    """T2: la hoja de Chris, a mano: renglón 1 con su palomita; renglón 2 (su conclusión) subrayado dos veces."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1): return
    k = suave((g - t0) / .3); a = env(g - t0, t1 - t0, .15, .25); x, y = h["xy"]; W, H = 540, 236; L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); f = fb(52, "SemiBold Condensed"); ti = (38, 34, 26)
    d.rectangle((0, 0, W - 1, H - 1), fill=PAPEL + (255,), outline=(60, 50, 30, 255), width=4)
    for i in range(3): d.line([(24, 82 + 70 * i), (W - 24, 82 + 70 * i)], fill=(150, 136, 96, 255), width=2)
    d.line([(74, 8), (74, H - 8)], fill=(190, 96, 78, 255), width=3)
    for i, (t, s) in enumerate(h["filas"]):
        if g < t: continue
        yy = 56 + 82 * i; n = int((g - t) * 34); d.text((92, yy), s[:n], font=f, fill=ti + (255,), anchor="lm")
        if n >= len(s):
            e = g - t - len(s) / 34
            if i == 0: d.line([(22, yy), (36, yy + 16), (60, yy - 20)], fill=(60, 120, 50, 255), width=8, joint="curve")
            else:
                w = d.textlength(s, font=f)
                for j in range(2): q = suave((e - .14 * j) / .16); d.line([(92, yy + 33 + 11 * j), (92 + w * q, yy + 30 + 11 * j)], fill=(178, 44, 34, 255), width=5) if q > 0 else None
    L = L.rotate(-3 + 6 * (1 - k), Image.BICUBIC, expand=True); z = np.array(L); z[..., 3] = (z[..., 3] * a).astype(np.uint8); img.alpha_composite(Image.fromarray(z), (int(x + 420 * (1 - k)) if x + 420 * (1 - k) < ANCHO else ANCHO - 1, int(y)))


def santoral(img, g, h, p):
    """T2: letrero de altar: listón oscuro con filete dorado que se abre del centro y la palabra que entra letra por letra, con dos rayitas a los lados."""
    t0, t1, ts = h["t0"], h["t1"], h["t_s"]
    if not (t0 <= g < t1): return
    a = env(g - t0, t1 - t0, .1, .2); x, y = h["xy"]; f = fb(104); d = ImageDraw.Draw(img); sep = 26; tx = h["texto"]; an = [d.textlength(q, font=f) for q in tx]; w = (sum(an) + sep * (len(tx) - 1)) / 2 + 70; k = suave((g - t0) / .3); oro = (255, 208, 112)
    d.rectangle((x - w * k, y - 74, x + w * k, y + 74), fill=(24, 16, 6, int(240 * a)))
    for s in (-1, 1): d.line([(x - w * k, y + 74 * s), (x + w * k, y + 74 * s)], fill=oro + (int(255 * a),), width=6); d.line([(x - w * k + 16, y + 62 * s), (x + w * k - 16, y + 62 * s)], fill=oro + (int(170 * a),), width=2) if k > .5 else None
    cx = x - w + 70
    for i, q in enumerate(tx):
        e = g - ts - .05 * i
        if e > 0: d.text((cx + an[i] / 2, y - 26 * (1 - suave(e / .16))), q, font=f, fill=oro + (int(255 * a * min(1, e / .1)),), anchor="mm", stroke_width=2, stroke_fill=(24, 16, 6, 255))
        cx += an[i] + sep


def receta(img, g, h, p):
    """T4: hoja de recetario del doctor: «Rp.», la cantidad y, en t_b, la acotación entre paréntesis escrita abajo y subrayada."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1): return
    k = suave((g - t0) / .3); a = env(g - t0, t1 - t0, .12, .2); x, y = h["xy"]; W, H = 560, 400; L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); ti = (30, 44, 74, 255); f1, f2 = fb(74), fb(56, "SemiBold Condensed")
    d.rounded_rectangle((0, 0, W - 1, H - 1), 8, fill=(236, 230, 208, 255), outline=(60, 50, 30, 255), width=4); d.rectangle((0, 0, W, 66), fill=(52, 92, 74, 255)); d.text((28, 34), "DR. HENRY", font=fb(42), fill=(240, 236, 218, 255), anchor="lm")
    d.rectangle((W - 70, 26, W - 26, 40), fill=(240, 236, 218, 255)); d.rectangle((W - 55, 11, W - 41, 55), fill=(240, 236, 218, 255)); d.text((30, 116), "PARA: REX", font=fb(40, "SemiBold Condensed"), fill=(96, 88, 66, 255), anchor="lm"); d.line([(28, 146), (W - 28, 146)], fill=(150, 140, 110, 255), width=2)
    if g > h["t_a"]: d.text((36, 212), "1 CEREBRO"[:int((g - h["t_a"]) * 26) + 1], font=f1, fill=ti, anchor="lm")
    if g > h["t_b"]:
        s = "(de otro perro)"; n = int((g - h["t_b"]) * 30) + 1; d.text((36, 306), s[:n], font=f2, fill=(164, 38, 30, 255), anchor="lm"); q = suave((g - h["t_b"] - .5) / .2)
        if q > 0: d.line([(36, 348), (36 + d.textlength(s, font=f2) * q, 344)], fill=(164, 38, 30, 255), width=6)
    L = L.rotate(3 - 9 * (1 - k), Image.BICUBIC, expand=True); z = np.array(L); z[..., 3] = (z[..., 3] * a).astype(np.uint8); img.alpha_composite(Image.fromarray(z), (int(x), int(y + 60 * (1 - k))))


def dos_reyes(img, g, h, p):
    """T4: dos placas de collar con el MISMO nombre, colgadas de una argolla; en t_c la primera se apaga y la otra se queda encendida."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1): return
    x, y = h["xy"]; a = env(g - t0, t1 - t0, .12, .25); d = ImageDraw.Draw(img); of = suave((g - h["t_c"]) / .4)
    for i, (t, sub) in enumerate(((t0, "EL PERRO"), (h["t_b"], "EL DUEÑO DEL OTRO"))):
        if g < t: continue
        k = suave((g - t) / .25); b = a * min(1, (g - t) / .12); bal = 10 * math.exp(-(g - t) * 3) * math.sin((g - t) * 11); cy = y + 215 * i - 40 * (1 - k); cx = x + bal; ap = of if i == 0 else 0; oro = tuple(int(u + (w - u) * ap) for u, w in zip((255, 200, 92), (104, 100, 90))); al = int(255 * b)
        d.ellipse((cx - 17, cy - 104, cx + 17, cy - 70), outline=oro + (al,), width=6); d.rounded_rectangle((cx - 230, cy - 76, cx + 230, cy + 76), 40, fill=(20, 16, 8, int(240 * b)), outline=oro + (al,), width=6)
        d.text((cx, cy - 20), "REY", font=fb(84), fill=oro + (al,), anchor="mm"); d.text((cx, cy + 44), sub, font=fb(36, "SemiBold Condensed"), fill=((236, 230, 210) if not ap else tuple(int(236 - 110 * ap) for _ in range(3))) + (al,), anchor="mm")


def acta(img, g, h, p):
    """T5: acta de la seguridad del Strip: cada renglón (etiqueta + nombre) entra con golpe de máquina y el último se rodea en rojo."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1): return
    a = env(g - t0, t1 - t0, .1, .2); x, y = h["xy"]; k = suave((g - t0) / .22); d = ImageDraw.Draw(img); W, H = 590, 96 + 130 * len(h["filas"]); al = int(255 * a); az = (120, 196, 255)
    d.rectangle((x, y, x + W, y + H * k), fill=(8, 14, 24, int(242 * a)), outline=az + (al,), width=4)
    if k < .98: return
    d.rectangle((x + 4, y + 4, x + W - 4, y + 66), fill=(26, 56, 92, al)); d.text((x + 24, y + 36), "SEGURIDAD DEL STRIP", font=fb(42), fill=(232, 242, 255, al), anchor="lm")
    for i, (t, et, no) in enumerate(h["filas"]):
        if g < t: continue
        e = suave((g - t) / .14); yy = y + 104 + 130 * i; d.text((x + 28, yy), et, font=fb(38, "SemiBold Condensed"), fill=az + (al,), anchor="lm"); d.text((x + 28 + 26 * (1 - e), yy + 52), no, font=fb(66), fill=(255, 250, 236, int(al * e)), anchor="lm")
        q = suave((g - t - .45) / .35)
        if i == len(h["filas"]) - 1 and q > 0: w = d.textlength(no, font=fb(66)); d.arc((x + 6, yy + 12, x + 56 + w, yy + 94), -100, -100 + 380 * q, fill=ROJO + (al,), width=7)


def nombres(img, g, h, p):
    """T6: tres láminas de identificación con su nombre; en t_q (una tras otra) un raspón las cruza y las letras se van en virutas; queda la lámina en blanco."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1): return
    a = env(g - t0, t1 - t0, .12, .2); f = fb(54); rng = random.Random(5)
    for i, ((x, y), tx) in enumerate(zip(h["xys"], h["textos"])):
        k = suave((g - t0 - .08 * i) / .22); w = f.getlength(tx) / 2 + 40; al = int(255 * a * k); d = ImageDraw.Draw(img); y = y - 24 * (1 - k); q = suave((g - h["t_q"] - .16 * i) / .42)
        d.rounded_rectangle((x - w, y - 46, x + w, y + 46), 16, fill=(26, 28, 26, int(242 * a * k)), outline=(206, 210, 196, al), width=4); d.ellipse((x - w + 12, y - 7, x - w + 26, y + 7), fill=(206, 210, 196, al))
        xc = x - w + 30 + (2 * w - 40) * q; T = Image.new("RGBA", (int(2 * w), 92), (0, 0, 0, 0)); ImageDraw.Draw(T).text((w + 6, 46), tx, font=f, fill=(244, 240, 222, al), anchor="mm")
        z = np.array(T); z[:, :max(0, int(xc - x + w)), 3] = z[:, :max(0, int(xc - x + w)), 3] // 9 if q > 0 else z[:, :max(0, int(xc - x + w)), 3]; img.alpha_composite(Image.fromarray(z), (int(x - w), int(y - 46)))
        if 0 < q < 1:
            d = ImageDraw.Draw(img); d.line([(xc - 10, y + 40), (xc + 14, y - 40)], fill=(255, 120, 90, al), width=7)
            for _ in range(9): u = rng.random(); d.line([(xc - 60 * u, y + 90 * u - 20 + 30 * rng.random()), (xc - 60 * u + 12, y + 90 * u - 12 + 30 * rng.random())], fill=(236, 228, 200, int(al * (1 - u))), width=4)


def apuesta(img, g, h, p):
    """T5: la cuenta de Walter: dos renglones (Heck / su hijo) y, en «yo gano», la paloma cae en los DOS."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1): return
    a = env(g - t0, t1 - t0, .12, .15); x, y = h["xy"]; d = ImageDraw.Draw(img); al = int(255 * a)
    for i, (t, tx) in enumerate(((h["t_a"], "Heck"), (h["t_b"], "Su hijo"))):
        k = suave((g - t + .1) / .2)
        if k <= 0: continue
        yy = y + 118 * i; xx = x + 40 * (1 - k); d.rounded_rectangle((xx, yy, xx + 440, yy + 100), 10, fill=(36, 14, 14, int(240 * a * k)), outline=(255, 176, 92, int(al * k)), width=4); d.text((xx + 112, yy + 52), tx, font=fb(62), fill=(255, 246, 226, int(al * k)), anchor="lm")
        d.rectangle((xx + 26, yy + 24, xx + 78, yy + 76), outline=(255, 176, 92, int(al * k)), width=5); q = suave((g - h["t_c"] - .14 * i) / .18)
        if q > 0:
            P = [(xx + 32, yy + 50), (xx + 50, yy + 70), (xx + 92, yy + 12)]; m = min(1, q * 2); d.line([P[0], (P[0][0] + 18 * m, P[0][1] + 20 * m)], fill=(126, 255, 142, al), width=11)
            if q > .5: m = q * 2 - 1; d.line([P[1], (P[1][0] + 42 * m, P[1][1] - 58 * m)], fill=(126, 255, 142, al), width=11)


NUEVAS = {f.__name__: f for f in (apuesta, nombres, acta, receta, dos_reyes, dos_iguales, diagnostico, santoral, recibo, competencia, contrato, expediente, reloj, nomina, cuenta_gas, dialogo, cuenta_quince, uno_de_diez, abasto, sella, hueso, nota_pip)}


PEST = ["EST", "INV", "DATOS", "MAPA", "RADIO"]
_BANDA = None


def marco(img, g, zona, anio):
    global _BANDA
    if _BANDA is None:
        y = np.arange(ALTO)
        al = np.maximum(np.clip(1 - y / 120, 0, 1), np.clip(1 - (ALTO - y) / 110, 0, 1)) ** 1.3 * 205 * .85
        im = np.zeros((ALTO, ANCHO, 4), np.uint8); im[..., :3] = FONDO; im[..., 3] = al[:, None].astype(np.uint8)
        _BANDA = Image.fromarray(im)
    a = .85
    img.alpha_composite(_BANDA)
    d = ImageDraw.Draw(img)
    f = fb(32)
    x0, x1, y = 70, ANCHO - 70, 52
    xs = [ANCHO / 2 + (k - 2) * 170 for k in range(5)]
    for k, p in enumerate(PEST):
        on = p == "MAPA"; w_ = d.textlength(p, font=f) / 2 + 16
        d.rectangle((xs[k] - w_, y - 24, xs[k] + w_, y + 24), fill=FONDO + (200,))      # 31-dic (revisor, §R72): placa oscura: sobre el cielo claro no se leían
        texto(d, (xs[k], y), p, f, VERDE if on else APAGADO, a, "mm")
        if on:
            tw = d.textlength(p, font=f) / 2 + 12
            d.line([(xs[k] - tw, y + 22), (xs[k] - tw, y - 18), (xs[k] - tw + 9, y - 18)], fill=VERDE + (int(255 * a),), width=2)
            d.line([(xs[k] + tw, y + 22), (xs[k] + tw, y - 18), (xs[k] + tw - 9, y - 18)], fill=VERDE + (int(255 * a),), width=2)
    d.line([(x0, y + 22), (xs[0] - 60, y + 22)], fill=VERDE + (int(200 * a),), width=2)
    d.line([(xs[-1] + 60, y + 22), (x1, y + 22)], fill=VERDE + (int(200 * a),), width=2)
    yb = ALTO - 50
    d.line([(x0, yb - 26), (x1, yb - 26)], fill=VERDE + (int(160 * a),), width=2)
    if zona: d.rectangle((x0 - 4, yb - 20, x0 + 24 + d.textlength(zona, font=fb(30)), yb + 21), fill=FONDO + (215,)); texto(d, (x0 + 10, yb), zona, fb(30), VERDE, a, "lm")
    if anio: d.rectangle((x1 - 24 - d.textlength(f"AÑO {anio}", font=F.fuente("mb", 32)), yb - 20, x1 + 4, yb + 21), fill=FONDO + (215,))
    if anio: texto(d, (x1 - 10, yb), f"AÑO {anio}", F.fuente("mb", 32), VERDE, a, "rm")


_Y = np.arange(ALTO)
LINEAS = np.where(_Y % 3 == 0, .9, 1.0).astype(np.float32)[:, None, None]
_yy, _xx = np.mgrid[0:ALTO, 0:ANCHO]
VIN = (1 - .42 * np.clip(((_xx - ANCHO / 2) / (ANCHO * .62)) ** 2 + ((_yy - ALTO / 2) / (ALTO * .66)) ** 2, 0, 1) ** 1.4).astype(np.float32)[..., None]
del _yy, _xx


def acabado_3d(fr):
    p = cv2.resize(fr, (ANCHO // 4, ALTO // 4), interpolation=cv2.INTER_AREA).astype(np.float32)
    br = cv2.GaussianBlur(np.clip(p - 150, 0, 255), (0, 0), 6)
    br = cv2.resize(br, (ANCHO, ALTO), interpolation=cv2.INTER_LINEAR)
    return np.clip(fr.astype(np.float32) + br * .55, 0, 255).astype(np.uint8)


def cuadro(fr, an, g, hud):
    fr = acabado_3d(fr)
    img = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert("RGBA")
    zona, anio = "MOJAVE", 2281
    for h in hud:
        if h["tipo"] == "zona" and g >= h["t"]:
            zona = h["texto"]
        elif h["tipo"] == "anio" and g >= h["t"]:
            anio = h["valor"]
    marco(img, g, zona, anio)

    def A(i):
        v = an.get(i) if i else None
        return (v[0], v[1]) if v and v[2] else None
    for h in hud:
        tp = h["tipo"]
        if tp == "marcador":
            marcador(img, g, h, A(h.get("ancla")))
        elif tp == "reticula":
            reticula(img, g, h)
        elif tp == "sello":
            sello(img, g, h)
        elif tp in ("pegatina", "aviso", "contador"):
            pieza(img, g, h, A(h.get("ancla")))
        elif tp == "terminal":
            terminal(img, g, h)
        elif tp == "espejismo":
            espejismo(img, g, h, A(h.get("ancla")))
        elif tp == "misiones":
            misiones(img, g, h)
        elif tp == "ficha_vats":
            ficha_vats(img, g, h, A(h.get("ancla")))
        elif tp == "brujula":
            brujula(img, g, h)
        elif tp == "ficha_arma":
            ficha_arma(img, g, h)
        elif tp == "explorado":
            explorado(img, g, h)
        elif tp == "mezcla":
            mezcla(img, g, h, A(h.get("ancla")))
        elif tp == "cota":
            cota(img, g, h, A)
        elif tp == "quemadura":
            quemadura(img, g, h)
        elif tp == "tachon":
            tachon(img, g, h)
        elif tp == "sin_icono":
            sin_icono(img, g, h, A(h.get("ancla")))
        elif tp in NUEVAS:
            NUEVAS[tp](img, g, h, A(h.get("ancla")))
    out = cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)
    for h in hud:
        if h["tipo"] == "interferencia":
            out = interferencia(out, g, h)
    out = out.astype(np.float32)
    return np.clip(out * VIN * LINEAS * (1 + .012 * math.sin(g * 47)), 0, 255).astype(np.uint8)


ARRIBA_MIN, ABAJO_MAX = 92, 988      # zona libre entre las pestañas (y ≈ 52) y la línea de abajo del marco (y ≈ 1004)


def lado_seguro(hud, an, g0):
    """un marcador cuyo rótulo se saldría por arriba (o por abajo) del marco en ALGÚN cuadro de su tramo se dibuja del otro
    lado durante todo el tramo (no salta a mitad); si no cabe de ningún lado, se queda como lo pidió la dirección."""
    for h in hud:
        if h["tipo"] != "marcador" or not h.get("ancla"):
            continue
        q_ = h.get("sube", 0); baja = lambda k: float(np.interp(g0 + k / FPS, [p[0] for p in q_], [p[1] for p in q_])) if isinstance(q_, list) else q_      # 28-dic: cuenta el `sube` del rótulo, como marcador()
        ys = [an[k][h["ancla"]][1] - baja(k) for k in range(max(0, int((h["t0"] - g0) * FPS)), min(len(an), int((h["t1"] - g0) * FPS) + 1))
              if an[k].get(h["ancla"]) and an[k][h["ancla"]][2]]
        if not ys:
            continue
        L_, sub = h.get("largo", 90), 1 if h.get("sub") else 0
        # 28-dic (T1): Jeannie se pasaba 0.4 s y el cambio de lado le tapaba la cara 3 s. Se tolera hasta el 30 % de los cuadros
        # (el rótulo se topa contra el marco); el cambio solo si no cabe de verdad.
        fuera = lambda f: sum(map(f, ys)) / len(ys)
        cabe_arriba = fuera(lambda y: y - 26 - L_ - 52 - 34 * sub < ARRIBA_MIN) <= .30
        cabe_abajo = fuera(lambda y: y + 26 + L_ + 48 + 62 * sub > ABAJO_MAX) <= .30
        quiere = h.get("lado", "arriba")
        if quiere == "arriba" and not cabe_arriba and cabe_abajo:
            h["_lado"] = "abajo"
        elif quiere == "abajo" and not cabe_abajo and cabe_arriba:
            h["_lado"] = "arriba"
        if "_lado" in h:
            print(f"  marcador «{h.get('titulo')}»: {quiere} -> {h['_lado']} (no cabía en el marco)")


def hacer(n, solo_cuadros=False):
    g0, g1 = LISTA[n]
    base = os.path.join(AQUI, "render", n)
    an = json.load(open(base + ".anclas.json"))["anclas"]
    cap = cv2.VideoCapture(base + ".mp4")
    hud = HUD.get(n, [])
    lado_seguro(hud, an, g0)
    if solo_cuadros:
        os.makedirs(os.path.join(V, "previews"), exist_ok=True)
        tot = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        hoja = []
        for k in np.linspace(0, tot - 1, 8).astype(int):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(k)); ok, fr = cap.read()
            if ok:
                hoja.append(cv2.resize(cuadro(fr, an[min(k, len(an) - 1)], g0 + k / FPS, hud), (480, 270)))
        filas = [np.hstack(hoja[i:i + 4]) for i in range(0, len(hoja), 4)]
        cv2.imwrite(os.path.join(V, "previews", f"hud_{n}.jpg"), np.vstack(filas), [cv2.IMWRITE_JPEG_QUALITY, 80])
        return
    os.makedirs(os.path.join(AQUI, "final"), exist_ok=True)
    dst = os.path.join(AQUI, "final", n + ".mp4")
    tmp = dst[:-4] + ".tmp.mp4"         # se escribe aparte y se cambia al final: quien lea la toma nunca ve una a medias
    pr = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{ANCHO}x{ALTO}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", tmp],
                          stdin=subprocess.PIPE)
    k = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        pr.stdin.write(cuadro(fr, an[min(k, len(an) - 1)], g0 + k / FPS, hud).tobytes())
        k += 1
    pr.stdin.close(); pr.wait()
    if pr.returncode == 0:
        os.replace(tmp, dst)
    print(f"{n}: {k} cuadros → {dst}" if pr.returncode == 0 else f"{n}: ffmpeg falló ({pr.returncode}); {dst} sin tocar")


if __name__ == "__main__":
    nombres = [a for a in sys.argv[1:] if not a.startswith("--")] or list(LISTA)
    for n in nombres:
        if os.path.exists(os.path.join(AQUI, "render", n + ".mp4")):
            hacer(n, "--cuadros" in sys.argv)
        else:
            print("falta el render de", n)
