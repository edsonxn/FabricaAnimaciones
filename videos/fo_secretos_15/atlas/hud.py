# -*- coding: utf-8 -*-
"""INTERFAZ DEL PIP-BOY sobre cada toma 3D de fo_secretos_15 (15-dic-2026, copia de la de fo_nv_enemigos del 10-dic; copia del hud de fo_mojave_despues del 3-dic: el MARCO fijo del Pip-Boy es interfaz fija, U19), adaptada de videos/_atlas_yermo/montaje.py:
marco fijo (pestañas EST · INV · DATOS · MAPA · RADIO con MAPA en escuadra, zona y año abajo, banda oscura), marcadores del
mapa anclados a las `anclas` del render, pegatinas ancladas, sellos, avisos y contadores de mg_fo, y el acabado de fósforo
(brillo, viñeta y barrido; sin encendido/apagado de CRT: la toma va dentro del video). Contrato en atlas/tomas.py.
    python videos/fo_secretos_15/atlas/hud.py [<toma> …] [--cuadros]   → atlas/final/<toma>.mp4 (o previews/hud_<toma>.jpg)
"""
import json
import math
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
        texto(d, (x, caja[1] - 22), h["sub"], fb(30, "SemiBold Condensed"), gris, a, "mm")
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
    """FICHA DE ARMA DEL PIP-BOY (20-dic, fo_secretos_15 T2 · animación nueva §R48): el panel de inventario de un arma entra de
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


# ------------------------------------------------------------------ piezas NUEVAS de fo_secretos_15 (24-dic-2026); todas sobre placa opaca (§R72)
AMBAR, ROJO = rgb("#ffc04a"), rgb("#ff5a48")


def _capa(img):
    c = Image.new("RGBA", img.size, (0, 0, 0, 0))
    return c, ImageDraw.Draw(c)


def _placa(d, caja, a, col=None, op=228, w=3):
    d.rectangle(caja, fill=tuple(FONDO) + (int(op * a),), outline=(tuple(col) + (int(255 * a),)) if col else None, width=w)


def _ico(d, n, x, y, r, col, a):
    c = tuple(col) + (int(255 * a),); w = max(3, int(r * .13))
    if n == "ojos":
        d.arc((x - r, y - r * .95, x + r, y + r * 1.15), 205, 335, fill=c, width=w); d.arc((x - r, y - r * 1.15, x + r, y + r * .95), 25, 155, fill=c, width=w)
        d.ellipse((x - r * .3, y - r * .3, x + r * .3, y + r * .3), fill=c)
    elif n == "mason":                                   # escuadra y compás
        d.line([(x - r * .62, y + r * .7), (x, y - r * .85), (x + r * .62, y + r * .7)], fill=c, width=w)
        d.line([(x - r * .8, y - r * .1), (x, y + r * .75), (x + r * .8, y - r * .1)], fill=c, width=w)
    elif n == "martillo":
        d.line([(x - r * .55, y + r * .75), (x + r * .2, y - r * .25)], fill=c, width=w + 3)
        d.polygon([(x - r * .35, y - r * .55), (x + r * .05, y - r * .9), (x + r * .85, y - r * .05), (x + r * .5, y + r * .25)], fill=c)
    elif n == "alien":
        d.polygon([(x - r * .72, y - r * .35), (x - r * .4, y - r * .85), (x + r * .4, y - r * .85), (x + r * .72, y - r * .35), (x + r * .3, y + r * .6), (x, y + r * .85), (x - r * .3, y + r * .6)], outline=c, width=w)
        for s in (-1, 1):
            d.polygon([(x + s * r * .12, y + r * .15), (x + s * r * .55, y - r * .3), (x + s * r * .5, y + r * .05)], fill=c)
    elif n == "flandes":                                 # escudo con la F
        d.line([(x - r * .65, y - r * .8), (x + r * .65, y - r * .8), (x + r * .65, y + r * .1), (x, y + r * .85), (x - r * .65, y + r * .1), (x - r * .65, y - r * .8)], fill=c, width=w)
        d.text((x, y - r * .08), "F", font=fb(int(r * 1.05)), fill=c, anchor="mm")


def prohibiciones(img, g, h, p):
    """T1: el reglamento de Anthony House se llena; cada fila cae con su icono y la raya roja la tacha."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); x, y = h["xy"]; W = 560; capa, d = _capa(img); filas = h["filas"]
    H = 84 + 92 * sum(suave((g - f[0] + .1) / .2) for f in filas)
    _placa(d, (x, y, x + W, y + H), a, ROJO, 232, 4)
    d.rectangle((x, y, x + W, y + 66), fill=ROJO + (int(255 * a),)); texto(d, (x + W / 2, y + 33), h["titulo"], fb(50), tuple(FONDO), a, "mm")
    for i, (t, ico, txt) in enumerate(filas):
        e = g - t + .1
        if e < 0:
            continue
        k = suave(e / .2); yy = y + 122 + 92 * i; xx = x + 58 - 40 * (1 - k)
        _ico(d, ico, xx, yy, 32, VERDE, a * k)
        kr = suave((e - .18) / .16)
        if kr > 0:
            d.line([(xx - 40, yy + 36), (xx - 40 + 80 * kr, yy + 36 - 72 * kr)], fill=ROJO + (int(255 * a),), width=8)
        texto(d, (xx + 62, yy), txt, fb(40), VERDE, a * k, "lm")
        if i == len(filas) - 1 and h.get("nota") and g >= h["nota"][0]:
            tn, tx = h["nota"]; kn = suave((g - tn) / .25); f = fb(32, "SemiBold Condensed"); tw = d.textlength(tx, font=f)
            _placa(d, (x + 120, y + H + 8, x + 120 + tw + 28, y + H + 54), a * kn, AMBAR, 235, 2); texto(d, (x + 134, y + H + 31), tx, f, AMBAR, a * kn, "lm")
    img.alpha_composite(capa)


def fichas_adn(img, g, h, p):
    """T1: un tubo por empleado; la barra los recorre y el último se pone en rojo."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); x, y = h["xy"]; W, H = 400, 250; capa, d = _capa(img); n = len(h["marcas"])
    _placa(d, (x, y, x + W, y + H), a, VERDE); texto(d, (x + W / 2, y + 32), h["titulo"], fb(36), VERDE, a, "mm")
    for i, tm in enumerate(h["marcas"]):
        k = suave((g - tm) / .35); cx = x + 56 + i * (W - 112) / max(1, n - 1); malo = i == n - 1 and g >= h["halla"]
        col = ROJO if malo else VERDE
        d.rounded_rectangle((cx - 15, y + 66, cx + 15, y + 168), 14, outline=col + (int(255 * a),), width=4)
        if k > 0:
            d.rounded_rectangle((cx - 9, y + 160 - 76 * k, cx + 9, y + 162), 8, fill=(200, 40, 32, int(255 * a)))
        if malo and int(g * 8) % 2 == 0:
            d.rectangle((cx - 25, y + 58, cx + 25, y + 176), outline=ROJO + (int(255 * a),), width=4)
    s = (g - h["busca"]) / max(.1, h["halla"] - h["busca"])
    if 0 < s < 1:
        xs = x + 34 + (W - 68) * s; d.rectangle((xs - 3, y + 58, xs + 3, y + 178), fill=AMBAR + (int(255 * a),))
    if g >= h["halla"]:
        texto(d, (x + W / 2, y + 214), h["sello"], fb(38), ROJO, a * suave((g - h["halla"]) / .15), "mm")
    elif s > 0:
        texto(d, (x + W / 2, y + 214), "ANALIZANDO" + "." * (int(g * 4) % 4), fb(32, "SemiBold Condensed"), VERDE, a, "mm")
    img.alpha_composite(capa)


def requisitos(img, g, h, p):
    """T2: lo que hace falta para cavar: casilla que se marca, y la que avisa del peligro."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); x, y = h["xy"]; capa, d = _capa(img)
    for i, (t, txt, ok) in enumerate(h["filas"]):
        e = g - t + .1
        if e < 0:
            continue
        k = suave(e / .2); yy = y + 92 * i; col = VERDE if ok else ROJO; tw = d.textlength(txt, font=fb(46)); x0 = x - 60 * (1 - k)
        _placa(d, (x0, yy, x0 + tw + 120, yy + 74), a * k, col); d.rectangle((x0 + 18, yy + 17, x0 + 58, yy + 57), outline=col + (int(255 * a * k),), width=4)
        kr = suave((e - .2) / .15)
        if kr > 0 and ok:
            d.line([(x0 + 24, yy + 38), (x0 + 36, yy + 50), (x0 + 36 + 24 * kr, yy + 50 - 32 * kr)], fill=col + (int(255 * a),), width=7)
        elif kr > 0 and int(g * 6) % 3:
            texto(d, (x0 + 38, yy + 37), "!", fb(48), col, a, "mm")
        texto(d, (x0 + 82, yy + 38), txt, fb(46), col, a * k, "lm")
    img.alpha_composite(capa)


def onda_radio(img, g, h, p):
    """T3: el equipo todavía recibe; la onda se aplana y debajo se cuentan las botellas."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); x, y = h["xy"]; W = 420; x -= W // 2; capa, d = _capa(img)
    _placa(d, (x, y, x + W, y + 176), a, VERDE); texto(d, (x + 20, y + 32), h["titulo"], fb(36), VERDE, a, "lm")
    am = 38 * (1 - suave((g - h["apaga"]) / .8)) + 1.5
    pts = [(x + 20 + i * 4, y + 112 + am * math.sin(i * .31 + g * 13) * math.sin(i * .07 + g * 3)) for i in range((W - 40) // 4)]
    d.line(pts, fill=AMBAR + (int(255 * a),), width=4)
    ts, tx = h["segundo"]; k = suave((g - ts + .1) / .25)
    if k > 0:
        _placa(d, (x, y + 190, x + W, y + 270), a * k, VERDE); texto(d, (x + W - 20, y + 230), tx, fb(36), VERDE, a * k, "rm")
        for i in range(3):
            if g > ts + .12 * i:
                bx = x + 34 + 30 * i; d.rounded_rectangle((bx - 9, y + 222, bx + 9, y + 258), 4, outline=VERDE + (int(255 * a),), width=3); d.rectangle((bx - 4, y + 204, bx + 4, y + 222), outline=VERDE + (int(255 * a),), width=3)
    img.alpha_composite(capa)


def pintada(img, g, h, p):
    """T3: traducción de la pintada: cada línea se descubre de izquierda a derecha, como si la pintaran."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .35); x, y = h["xy"]
    for i, (ta, tb, txt) in enumerate(h["lineas"]):
        sig = h["lineas"][i + 1][0] if i + 1 < len(h["lineas"]) else 1e9
        if not ta - .1 <= g < sig - .1:
            continue
        capa, d = _capa(img); f = fb(76); tw = d.textlength(txt, font=f)
        _placa(d, (x - tw / 2 - 36, y - 62, x + tw / 2 + 36, y + 62), a, None, 238); d.line([(x - tw / 2 - 36, y + 62), (x + tw / 2 + 36, y + 62)], fill=ROJO + (int(255 * a),), width=5)
        texto(d, (x, y), txt, f, (245, 240, 226), a, "mm")
        k = suave((g - ta + .1) / max(.35, (tb - ta) * .8)); arr = np.array(capa); xe = int(x - tw / 2 - 36 + (tw + 72) * k)
        rng = (np.sin(np.arange(ALTO) * .9) * 10 + np.sin(np.arange(ALTO) * .23) * 14).astype(int) if k < 1 else np.full(ALTO, ANCHO)
        for yy in range(int(y) - 66, int(y) + 70):
            arr[yy, max(0, xe + rng[yy]):, 3] = 0
        img.alpha_composite(Image.fromarray(arr))


def cartas(img, g, h, p):
    """T4: el buzón del hijo: el contador gira y se queda en cero."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); capa, d = _capa(img); x, y = h.get("xy") or ((p[0], p[1] - 190) if p else (960, 420)); f = fb(44); tw = d.textlength(h["titulo"], font=f); W = tw + 270
    x = min(max(x, W / 2 + 60), ANCHO - W / 2 - 60); y = min(max(y, 190), 860); x0 = x - W / 2
    _placa(d, (x0, y - 60, x0 + W, y + 60), a, AMBAR)
    ex, ey = x0 + 74, y; c = AMBAR + (int(255 * a),)
    d.rectangle((ex - 42, ey - 28, ex + 42, ey + 28), outline=c, width=4); d.line([(ex - 42, ey - 28), (ex, ey + 6), (ex + 42, ey - 28)], fill=c, width=4)
    texto(d, (x0 + 140, y), h["titulo"], f, VERDE, a, "lm")
    n = 0 if g >= h["sella"] else int(g * 17) % 10
    texto(d, (x0 + W - 56, y), str(n), F.fuente("mb", 74), ROJO if g >= h["sella"] else AMBAR, a, "mm")
    if g >= h["sella"]:
        r = 46 + 60 * (1 - suave((g - h["sella"]) / .16)); d.ellipse((x0 + W - 56 - r, y - r, x0 + W - 56 + r, y + r), outline=ROJO + (int(255 * a),), width=6)
    img.alpha_composite(capa)


def vats_s15(img, g, h, p):
    """T4: V.A.T.S. sobre el músico: cajas por parte del cuerpo; la elegida se enciende."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1 or p is None:
        return
    a = env(g - t0, t1 - t0, .15, .2); capa, d = _capa(img); x, y = p; esc = 1.9
    for i, (dx, dy, pct) in enumerate(h["partes"]):
        k = suave((g - t0 - .08 * i) / .2)
        if k <= 0:
            continue
        el = i == 0 and g >= h["elige"]; col = AMBAR if el else VERDE; cx, cy = x + dx * esc, y + dy * esc
        d.line([(x + dx * .5, y + dy * .6), (cx, cy)], fill=col + (int(200 * a * k),), width=2)
        w = 62 * (1.5 - .5 * k); _placa(d, (cx - w, cy - 32, cx + w, cy + 32), a * k, col, 225, 6 if el else 3); texto(d, (cx, cy), pct + "%", fb(44), col, a * k, "mm")
    f = fb(48); tw = d.textlength(h["titulo"], font=f)
    _placa(d, (960 - tw / 2 - 28, 880, 960 + tw / 2 + 28, 960), a, VERDE); texto(d, (960, 920), h["titulo"], f, VERDE, a, "mm")
    _placa(d, (90, 110, 290, 178), a, VERDE); texto(d, (190, 144), "V.A.T.S.", fb(46), VERDE, a, "mm")
    img.alpha_composite(capa)


def fogonazo(img, g, h, p):
    """T4: te disparan A TI: el cuadro se enciende en cada tiro y tu barra de salud se vacía."""
    t0 = h["tiros"][0] - .15
    if not t0 <= g < h["t1"]:
        return
    for t in h["tiros"]:
        e = g - t
        if 0 <= e < .16:
            img.alpha_composite(Image.new("RGBA", img.size, (255, 236, 190, int(150 * (1 - e / .16)))))
    a = env(g - t0, h["t1"] - t0, .1, .2); capa, d = _capa(img); W = 520; x, y = 960 - W / 2, 876
    e = g - h["cae"]
    if e > 0:                                              # los bordes en rojo
        m = np.clip(1 - np.minimum.outer(np.minimum(np.arange(ALTO), ALTO - 1 - np.arange(ALTO)), np.full(ANCHO, 9999)) / 200, 0, 1); n = np.clip(1 - np.minimum(np.arange(ANCHO), ANCHO - 1 - np.arange(ANCHO)) / 260, 0, 1)[None, :]
        al = (np.maximum(m, n) ** 1.6 * 170 * a).astype(np.uint8); r = np.zeros((ALTO, ANCHO, 4), np.uint8); r[..., 0] = 190; r[..., 1] = 14; r[..., 2] = 8; r[..., 3] = al; img.alpha_composite(Image.fromarray(r))
    _placa(d, (x - 24, y, x + W + 24, y + 104), a, ROJO if e > 0 else VERDE); texto(d, (960, y + 32), h["texto"], fb(38), ROJO if e > 0 else VERDE, a, "mm")
    v = 1 - .35 * suave((g - h["tiros"][0]) / .15) - .65 * suave(e / .2)
    d.rectangle((x, y + 60, x + W, y + 86), outline=VERDE + (int(255 * a),), width=3); d.rectangle((x + 4, y + 64, x + 4 + max(0, (W - 8) * v), y + 82), fill=(ROJO if v < .7 else VERDE) + (int(255 * a),))
    img.alpha_composite(capa)


def botin(img, g, h, p):
    """T5: lo que te llevas de la casa, renglón por renglón."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .15, .25); x, y = h["xy"]; capa, d = _capa(img)
    for i, (t, txt, n) in enumerate(h["filas"]):
        k = suave((g - t) / .18)
        if k <= 0:
            continue
        yy = y + 70 * i; xx = x + 80 * (1 - k); _placa(d, (xx, yy, xx + 400, yy + 60), a * k, None, 232); d.rectangle((xx, yy, xx + 8, yy + 60), fill=VERDE + (int(255 * a * k),))
        texto(d, (xx + 28, yy + 31), "+ " + txt, fb(40), VERDE, a * k, "lm")
    img.alpha_composite(capa)


def traduce(img, g, h, p):
    """T5: el rótulo del mapa se reescribe letra a letra del inglés al español."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); capa, d = _capa(img); x, y = h.get("xy", (960, 250)); f = fb(86); A_, B_ = h["ingles"], h["espanol"]; n = max(len(A_), len(B_))
    k = min(1, max(0, (g - h["t_esp"]) / .9)); c = int(k * (n + 1)); esp = g >= h["t_esp"]; ki = min(1, max(0, (g - h["t_ing"]) / .6))
    if k <= 0:
        s = A_[:int(len(A_) * ki + .999)] if ki > 0 else ""
    elif k >= 1:
        s = B_
    else:
        rev = "".join("#%&/$X?"[(int(g * 30) + i * 3) % 7] for i in range(2)); s = B_[:c] + (rev if c < n else "") + A_[c + 2:]
    tw = max(d.textlength(A_, font=f) * (1 - k) + d.textlength(B_, font=f) * k, 300); col = AMBAR if esp else VERDE
    _placa(d, (x - tw / 2 - 44, y - 66, x + tw / 2 + 44, y + 66), a, col, 236, 4); texto(d, (x, y), s, f, col, a, "mm")
    for i, (e, on) in enumerate((("INGLÉS", not esp), ("ESPAÑOL", esp))):
        bx = x - 178 + 186 * i; _placa(d, (bx, y - 128, bx + 170, y - 76), a, VERDE if on else APAGADO, 240)
        if on:
            d.rectangle((bx + 4, y - 124, bx + 166, y - 80), fill=VERDE + (int(255 * a),))
        texto(d, (bx + 85, y - 101), e, fb(34), tuple(FONDO) if on else APAGADO, a, "mm")
    if p is not None:
        d.line([(x, y + 68), (p[0], max(y + 90, p[1] - 14))], fill=col + (int(220 * a),), width=3)
    tn, tx = h["nota"]
    if g >= tn:
        kn = suave((g - tn) / .25); f2 = fb(42, "SemiBold Condensed"); w = d.textlength(tx, font=f2); x = h.get("nota_x", x); _placa(d, (x - w / 2 - 24, 880, x + w / 2 + 24, 948), a * kn, AMBAR, 236); texto(d, (x, 914), tx, f2, AMBAR, a * kn, "mm")
    img.alpha_composite(capa)


def disco(img, g, h, p):
    """T5: no cupo en el disco: la barra se llena y a Ulises le cae el corte."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); capa, d = _capa(img); x, y = h["xy"]; W = 470; k = min(1, .55 + .45 * suave((g - t0) / max(.3, h["lleno"] - t0))); lleno = g >= h["lleno"]; col = ROJO if lleno else VERDE
    _placa(d, (x, y, x + W, y + 150), a, col); texto(d, (x + 24, y + 38), h["titulo"], fb(38), VERDE, a, "lm")
    d.rectangle((x + 24, y + 78, x + W - 24, y + 118), outline=col + (int(255 * a),), width=3)
    n = int(16 * k)
    for i in range(n):
        xx = x + 30 + i * (W - 60) / 16; d.rectangle((xx, y + 84, xx + (W - 60) / 16 - 5, y + 112), fill=col + (int(255 * a),))
    if lleno:
        ks = suave((g - h["lleno"]) / .12); f = fb(int(52 * (1.5 - .5 * ks))); w = d.textlength(h["sello"], font=f); cx = x + W / 2
        cx = min(cx, ANCHO - w / 2 - 60); _placa(d, (cx - w / 2 - 20, y + 172, cx + w / 2 + 20, y + 250), a * ks, ROJO, 238, 5); texto(d, (cx, y + 211), h["sello"], f, ROJO, a * ks, "mm")
    img.alpha_composite(capa)


def contaminacion(img, g, h, p):
    """T6: cuánto del Mojave está cubierto; al decir «nadie sabe» el origen sale desconocido."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .2, .3); capa, d = _capa(img); x, y = h["xy"]; W = 460; K = h["claves"]; v = float(np.interp(g, [q[0] for q in K], [q[1] for q in K]))
    _placa(d, (x, y, x + W, y + 176), a, ROJO); texto(d, (x + 24, y + 40), h["titulo"], fb(44), ROJO, a, "lm")
    for i in range(10):
        for j in range(3):
            on = (i * 3 + (i * 7 + j * 5) % 3) / 30 * 100 < v; xx, yy = x + W - 24 - (i + 1) * (W - 48) / 10, y + 76 + 30 * j
            d.rectangle((xx + 3, yy, xx + (W - 48) / 10 - 3, yy + 24), fill=(ROJO + (int(255 * a),)) if on else None, outline=ROJO + (int(120 * a),), width=2)
    tn, tx = h["nota"]
    if g >= tn:
        k = suave((g - tn) / .2); vis = tx[:int((g - tn) * 26) + 1]; _placa(d, (x, y + 190, x + W, y + 254), a * k, AMBAR, 236); texto(d, (x + 24, y + 222), vis, fb(38), AMBAR, a * k, "lm")
    img.alpha_composite(capa)


def sin_dano(img, g, h, p):
    """T6: cada bala que atraviesa al fantasma suelta un cero."""
    if p is None or not h["t0"] <= g < h["t1"]:
        return
    capa, d = _capa(img)
    for i, t in enumerate(h["golpes"]):
        e = g - t
        if 0 <= e < .8:
            x, y = p[0] + (-130, 110, -100, 150)[i % 4], p[1] + 70 - 110 * suave(e / .8); a = min(1, (.8 - e) / .3); r = 40
            d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(FONDO) + (int(225 * a),), outline=APAGADO + (int(255 * a),), width=3); texto(d, (x, y), h["texto"], fb(60), (235, 235, 225), a, "mm")
    a = env(g - h["t0"], h["t1"] - h["t0"], .2, .3); f = fb(46); tx = "SIN DAÑO"; w = d.textlength(tx, font=f)
    _placa(d, (960 - w / 2 - 30, 880, 960 + w / 2 + 30, 956), a, AMBAR); texto(d, (960, 918), tx, f, AMBAR, a, "mm")
    img.alpha_composite(capa)


def retirada(img, g, h, p):
    """T6: las dos fuerzas se van, cada una por su lado."""
    t0, t1 = h["t0"], h["t1"]
    if not t0 <= g < t1:
        return
    a = env(g - t0, t1 - t0, .15, .25); capa, d = _capa(img); y = 880; ks = suave((g - h["se"] + .1) / .4)
    for s, (t, n) in ((-1, h["izq"]), (1, h["der"])):
        k = suave((g - t + .1) / .2)
        if k <= 0:
            continue
        cx = 960 + s * (300 + 330 * ks); w = d.textlength(n, font=fb(54)); col = AMBAR if s < 0 else ROJO
        _placa(d, (cx - w / 2 - 34, y - 44, cx + w / 2 + 34, y + 44), a * k, col); texto(d, (cx, y), n, fb(54), col, a * k, "mm")
        for i in range(3):
            xx = cx + s * (w / 2 + 60 + 28 * i); q = a * k * (.35 + .65 * ((g * 3 - i * .33) % 1))
            d.line([(xx, y - 24), (xx + s * 18, y), (xx, y + 24)], fill=col + (int(255 * q),), width=8)
    img.alpha_composite(capa)


NUEVAS = {f.__name__: f for f in (prohibiciones, fichas_adn, requisitos, onda_radio, pintada, cartas, vats_s15, fogonazo, botin, traduce, disco, contaminacion, sin_dano, retirada)}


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
        on = p == "MAPA"
        texto(d, (xs[k], y), p, f, VERDE if on else APAGADO, a, "mm")
        if on:
            tw = d.textlength(p, font=f) / 2 + 12
            d.line([(xs[k] - tw, y + 22), (xs[k] - tw, y - 18), (xs[k] - tw + 9, y - 18)], fill=VERDE + (int(255 * a),), width=2)
            d.line([(xs[k] + tw, y + 22), (xs[k] + tw, y - 18), (xs[k] + tw - 9, y - 18)], fill=VERDE + (int(255 * a),), width=2)
    d.line([(x0, y + 22), (xs[0] - 60, y + 22)], fill=VERDE + (int(200 * a),), width=2)
    d.line([(xs[-1] + 60, y + 22), (x1, y + 22)], fill=VERDE + (int(200 * a),), width=2)
    yb = ALTO - 50
    d.line([(x0, yb - 26), (x1, yb - 26)], fill=VERDE + (int(160 * a),), width=2)
    texto(d, (x0 + 10, yb), zona, fb(30), VERDE, a, "lm")
    texto(d, (x1 - 10, yb), f"AÑO {anio}", F.fuente("mb", 32), VERDE, a, "rm")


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
        ys = [an[k][h["ancla"]][1] for k in range(max(0, int((h["t0"] - g0) * FPS)), min(len(an), int((h["t1"] - g0) * FPS) + 1))
              if an[k].get(h["ancla"]) and an[k][h["ancla"]][2]]
        if not ys:
            continue
        L_, sub = h.get("largo", 90), 1 if h.get("sub") else 0
        cabe_arriba = min(ys) - 26 - L_ - 52 - 34 * sub >= ARRIBA_MIN
        cabe_abajo = max(ys) + 26 + L_ + 48 + 62 * sub <= ABAJO_MAX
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
