# -*- coding: utf-8 -*-
"""MOTION GRAPHICS de la COMPARATIVA Ocarina of Time N64 / remake de Switch 2 (Crónicas del gaming; primer uso
`oot_remake_cambios`, 26-oct-2026). Misma regla que mg_majora (22-oct: todo TRANSLÚCIDO con la interfaz del juego, nunca
carteles opacos): reutiliza sus primitivas (el cuadro de diálogo de N64, que es el mismo motor de Ocarina; el humo negro; el
filete) y añade lo propio de un video «antes / ahora»:
    import mg_oot as O
  marco(w, h, año, consola)          marco translúcido para una VENTANA de video del original (FX `video` con ancho): hueco
                                     transparente de w×h, filo con los 4 colores del logo de N64 y la píldora «NINTENDO 64 / 1998»
  etiqueta(texto, sub, color)        píldora pequeña para marcar el cuadro grande («SWITCH 2 / 2026»)
  contador(antes, despues, titulo)   el contador de rupias del HUD: «99» -> en la marca 0 rueda hasta «200» y se pone verde
  linea_tiempo(hitos)                1998 -> 2011 -> 2026: un hito por marca, con su imagen real (consola, logo)
  partitura(notas, titulo)           el pentagrama de la ocarina con los botones A (azul) y C (amarillo), una nota por golpe;
                                     en la marca 1 se apaga y aparece la onda del MICRÓFONO (tararear)
  sticks()                           N64: un stick / Switch 2: dos sticks; el derecho gira 360° alrededor de Link
  balance(si, no)                    lo confirmado (✓ verde) y lo que no (? gris), un renglón por marca
  --- oot_borro (11-dic-2026, §R48) ---
  medallas(items)                    las 6 medallas (modelo real N64) apagadas; la marca k enciende la k con su HECHIZO
                                     funcionando (llamas/copos/remolino/rayos/sombra/hada) + botón C; marca n: todas a gris
  texto_beta(jp, es, quien)          diálogo de N64 con el texto japonés de 1997 tecleado + traducción con *resaltado*
  cartucho(juego, hallazgo)          el cartucho de pruebas por dentro: barra de memoria, el espacio sobrante se escanea → OoT
  tienda(items, precio, cartera)     estante con artículos girando, precio en rojo, cartera; «¿Comprar? Sí» → NO TE ALCANZA, ×N
  piedras(piedras, medallas)         piedras espirituales que se apagan, la Puerta del Tiempo se cierra, medallas las recargan
  sello(...)                         + BORRADO / SOBREVIVIÓ / VOLVIÓ EN EL REMAKE
  --- navi_secretos (18-dic-2026, §R48) ---
  kokiri_lejos(ninos)                hadas sobre el bosque a oscuras; al acercarse aparece cada Kokiri; el último sin hada (Link)
  navi_nombre()                      «SISTEMA DE NAVEGACIÓN DE HADAS» tecleado → N-A-V-I saltan y forman NAVI; boceto de niña
                                     hada → bola de luz con alas
  fijar_colores(items)               Navi vuela a cada objetivo, se tiñe de su color del código (RGB) con corchetes de fijar;
                                     al final el jefe y el Keese unidos por «=» (MISMO AMARILLO)
  audicion()                         casillas «ACTOR ?» con su onda; la elegida se enciende, se voltean (N64 · 1998) y dos
                                     ondas 1998/2026 se encima
  --- zelda_pelicula (19-dic-2026, §R48) ---
  calendario(fechas, nota)           hojas de calendario que caen; la anterior se tacha y se hace a un lado; la última con
                                     círculo a mano y nota («DÍA DEL NIÑO EN MÉXICO»)
  taquilla(items, incognita)         barras de taquilla con cifra que rueda; la incógnita sube punteada con «?» y la vara
  lista_fans(items, activo, veredictos)  preguntas de los fans con casillas; el renglón activo se ilumina y recibe su veredicto
                                     (CUMPLIÓ ✓ / NO ✕ / EN EL AIRE ?)
  tira_cine(intentos, final)         tira de película que corre; cada intento llega al centro y le cae su sello (NO/BROMA/FALSO)
Probar SIEMPRE con una hoja de cuadros (marcas simuladas) antes de `fx`.
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import mg_majora as M

_eo, _reb, _bgra = M._eo, M._reb, M._bgra
fuente, ajustar, _txt, _humo, _filete = M.fuente, M.ajustar, M._txt, M._humo, M._filete
BLANCO, CREMA, AMARILLO, GRIS, VERDE = M.BLANCO, M.CREMA, M.AMARILLO, M.GRIS, M.VERDE
# los cuatro colores del logo de Nintendo 64 y el rojo de Switch
N64 = [(230, 50, 45), (250, 196, 30), (40, 160, 70), (40, 90, 200)]
ROJO_SW, AZUL_A, AMARILLO_C = (230, 0, 18), (70, 110, 240), (250, 200, 40)


def _vacio():
    return np.zeros((2, 2, 4), np.uint8)


def _pildora(texto, sub=None, color=N64, alto=58):
    """Píldora negra translúcida: puntitos de color + TEXTO + /sub."""
    f = fuente("d", 30)
    fs = fuente("d", 24)
    w = int(M._ancho(texto, f) + (M._ancho(" / " + sub, fs) if sub else 0) + 40 + 22 * (len(color) if isinstance(color, list) else 1))
    im = Image.new("RGBA", (w + 8, alto + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w + 4, alto + 4), alto // 2, fill=(8, 6, 16, 200))
    cols = color if isinstance(color, list) else [color]
    x = 26
    for c in cols:
        d.ellipse((x - 7, alto / 2 + 4 - 7, x + 7, alto / 2 + 4 + 7), fill=tuple(c) + (255,))
        x += 20
    x += 8
    _txt(d, (x, alto / 2 + 5), texto, f, BLANCO, "lm")
    if sub:
        _txt(d, (x + M._ancho(texto, f), alto / 2 + 6), " / " + sub, fs, GRIS, "lm")
    return im


# ------------------------------------------------------------------ ventana del original
def marco(w, h, año="1998", consola="NINTENDO 64", color=None):
    """Marco para la ventana del ORIGINAL (FX `video` con ancho=w en px y el mismo x, y): sombra difusa por fuera, filo con los
    cuatro colores de N64 que se dibuja al entrar, esquinas redondas y la píldora «NINTENDO 64 / 1998» encima."""
    color = color or N64
    M_ = 40
    W, H = w + 2 * M_, h + 2 * M_ + 50
    oy = 50                                     # sitio para la píldora
    sombra = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sombra).rounded_rectangle((M_ - 6, oy + M_ - 6, M_ + w + 6, oy + M_ + h + 6), 22, fill=170)
    sombra = sombra.filter(ImageFilter.GaussianBlur(14))
    hueco = Image.new("L", (W, H), 0)
    ImageDraw.Draw(hueco).rounded_rectangle((M_, oy + M_, M_ + w, oy + M_ + h), 16, fill=255)
    base = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    base.putalpha(Image.fromarray(np.clip(np.array(sombra).astype(int) - np.array(hueco).astype(int) * 2, 0, 255).astype(np.uint8)))
    pil = _pildora(consola, año, color if isinstance(color, list) else [color])
    per = 2 * (w + h)

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        u = _eo(dt / .7)
        # filo de colores que recorre el borde (cada lado de un color)
        lados = [((M_, oy + M_), (M_ + w, oy + M_)), ((M_ + w, oy + M_), (M_ + w, oy + M_ + h)),
                 ((M_ + w, oy + M_ + h), (M_, oy + M_ + h)), ((M_, oy + M_ + h), (M_, oy + M_))]
        largo = u * per
        for k, ((x0, y0), (x1, y1)) in enumerate(lados):
            L = abs(x1 - x0) + abs(y1 - y0)
            if largo <= 0:
                break
            p = min(1.0, largo / L)
            d.line([(x0, y0), (x0 + (x1 - x0) * p, y0 + (y1 - y0) * p)], fill=tuple(color[k % len(color)]) + (235,), width=5)
            largo -= L
        a = _eo((dt - .25) / .4)
        if a > 0:
            p2 = M._alfa(pil, a)
            im.alpha_composite(p2, (M_ + 10, max(0, oy + M_ - pil.height // 2 - 26)))
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .35))
    return fn


def etiqueta(texto="SWITCH 2", sub="2026", color=ROJO_SW):
    pil = _pildora(texto, sub, [color])

    def fn(dt, dur, marcas):
        k = _reb(dt / .45)
        im = pil.resize((max(2, int(pil.width * k)), max(2, int(pil.height * k))), Image.BICUBIC)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


# ------------------------------------------------------------------ contador de rupias
def contador(antes=99, despues=200, titulo="Bolsa inicial", rupia=None, sub_antes="Nintendo 64", sub_despues="Switch 2"):
    """El contador del HUD con la rupia verde: muestra `antes` con su consola; en la marca 0 el número rueda hasta `despues`,
    se pone verde (como la bolsa llena del juego) y cambia la consola."""
    w, h = 760, 300
    base, Mg = _humo(w, h, alfa=.6)
    icono = None
    if rupia and os.path.exists(rupia):
        icono = Image.open(rupia).convert("RGBA")
        icono.thumbnail((150, 150))
    fn_num = fuente("d", 128)
    ft, fs = fuente("d", 34), M.fuente("si", 28)

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        cx = Mg + w / 2
        _txt(d, (cx, Mg + 40), titulo.upper(), ft, AMARILLO, "mm", 255 * _eo(dt / .3), track=1)
        _filete(d, Mg + 90, Mg + w - 90, Mg + 74, 255 * _eo(dt / .4))
        t0 = marcas[0] if marcas else dur * .5
        u = _eo((dt - t0) / 1.1)
        n = int(round(antes + (despues - antes) * u))
        col = tuple(int(BLANCO[i] + (VERDE[i] - BLANCO[i]) * u) for i in range(3))
        if icono:
            ang = 8 * math.sin(dt * 2.4)
            ic = icono.rotate(ang, resample=Image.BICUBIC, expand=True)
            im.alpha_composite(ic, (int(Mg + 120 - ic.width / 2), int(Mg + 175 - ic.height / 2)))
        x = Mg + 230
        s = f"{n}"
        if 0 < u < 1:                                # rueda: el número vibra un poco
            x += 3 * math.sin(dt * 60)
        _txt(d, (x, Mg + 172), s, fn_num, col, "lm", 255, borde=3)
        sub = sub_despues if u >= .5 else sub_antes
        _txt(d, (Mg + w - 40, Mg + h - 30), sub, fs, GRIS, "rm", 230)
        k = _reb(dt / .45)
        if k < .999:
            im = M.G._escala(im, k)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


# ------------------------------------------------------------------ línea de tiempo
def linea_tiempo(hitos, titulo="Ocarina of Time", w=1640):
    """hitos = [(año, texto, ruta_imagen o None)]; marca k = aparece el hito k (con rebote). Una línea fina que crece."""
    n = len(hitos)
    h = 380
    base, Mg = _humo(w, h, alfa=.55)
    ims = []
    for _, _, r in hitos:
        if r and os.path.exists(r):
            x = Image.open(r).convert("RGBA")
            x.thumbnail((170, 110))
            ims.append(x)
        else:
            ims.append(None)
    fa, ftx, ft = fuente("s", 46), fuente("d", 26), fuente("d", 30)

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        _txt(d, (Mg + w / 2, Mg + 36), titulo.upper(), ft, AMARILLO, "mm", 255 * _eo(dt / .3), track=2)
        y = Mg + 200
        x0, x1 = Mg + 110, Mg + w - 110
        mk = list(marcas) + [dur] * (n - len(marcas))
        ult = max([k for k in range(n) if dt >= mk[k] - .05] or [-1])
        xf = x0 + (x1 - x0) * (max(0, ult) / max(1, n - 1)) * _eo((dt - (mk[ult] if ult >= 0 else 0)) / .5) if ult >= 0 else x0
        d.line([(x0, y), (max(x0, xf), y)], fill=AMARILLO + (200,), width=4)
        for k, (año, texto, _) in enumerate(hitos):
            u = (dt - mk[k]) / .45
            if u <= 0:
                continue
            x = x0 + (x1 - x0) * k / max(1, n - 1)
            s = _reb(u)
            r = 12 * s
            col = N64[k % 4]
            d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(col) + (255,), outline=BLANCO + (255,), width=3)
            a = 255 * _eo(u)
            _txt(d, (x, y + 52), año, fa, BLANCO, "mm", a)
            for j, ln in enumerate(M._partir(texto, ftx, 300)[:2]):
                _txt(d, (x, y + 98 + j * 30), ln, ftx, CREMA, "mm", a)
            if ims[k] is not None:
                ic = ims[k]
                k2 = max(.05, s)
                ic2 = ic.resize((max(2, int(ic.width * k2)), max(2, int(ic.height * k2))), Image.BICUBIC)
                im.alpha_composite(M._alfa(ic2, _eo(u)), (int(x - ic2.width / 2), int(y - 30 - ic2.height)))
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ partitura de la ocarina
_FLECHA = {"^": 0, ">": 90, "v": 180, "<": 270}


def _boton(d, x, y, n, a):
    """Nota de la ocarina como en N64: A = círculo azul con «A»; C = círculo amarillo con flecha."""
    r = 26
    if n == "A":
        d.ellipse((x - r, y - r, x + r, y + r), fill=AZUL_A + (int(a),), outline=BLANCO + (int(a),), width=3)
        _txt(d, (x, y + 1), "A", fuente("d", 30), BLANCO, "mm", a)
        return
    d.ellipse((x - r, y - r, x + r, y + r), fill=AMARILLO_C + (int(a),), outline=BLANCO + (int(a),), width=3)
    ang = math.radians(_FLECHA[n])
    pts = [(0, -14), (12, 8), (-12, 8)]
    pts = [(x + px * math.cos(ang) - py * math.sin(ang), y + px * math.sin(ang) + py * math.cos(ang)) for px, py in pts]
    d.polygon(pts, fill=(60, 40, 0, int(a)))


def partitura(notas, titulo="Canción de Epona", nota_s=.32, w=1180):
    """Pentagrama translúcido con las notas (A, ^, <, >, v) que aparecen una a una desde la marca 0; en la marca 1 se apaga
    y en su lugar late la ONDA del micrófono (tararear) con «Switch 2: tararea al micrófono»."""
    h = 330
    base, Mg = _humo(w, h, alfa=.58)
    ft, fs = fuente("d", 32), fuente("si", 28)
    alturas = {"A": 4, "v": 3, ">": 2, "<": 1, "^": 0}         # posición en el pentagrama (como en el juego)

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        t0 = marcas[0] if marcas else .4
        t1 = marcas[1] if len(marcas) > 1 else dur
        _txt(d, (Mg + w / 2, Mg + 38), titulo.upper(), ft, AMARILLO, "mm", 255 * _eo(dt / .3), track=1)
        y0, paso = Mg + 110, 34
        apaga = 1 - _eo((dt - t1) / .5)
        for k in range(5):
            d.line([(Mg + 60, y0 + k * paso), (Mg + w - 60, y0 + k * paso)], fill=CREMA + (int(130 * apaga),), width=2)
        for k, n in enumerate(notas):
            u = (dt - t0 - k * nota_s) / .25
            if u <= 0:
                continue
            x = Mg + 140 + k * (w - 260) / max(1, len(notas) - 1)
            y = y0 + alturas[n] * paso
            _boton(d, x, y - 10 * (1 - _eo(u)), n, 255 * _eo(u) * apaga)
        if apaga < 1:                                       # la onda del micrófono
            b = _eo((dt - t1) / .5)
            cx, cy = Mg + w / 2, y0 + 2 * paso
            for i in range(-36, 37):
                amp = (40 + 30 * math.sin(i * .7 + dt * 9)) * math.exp(-(i / 22) ** 2) * (.6 + .4 * math.sin(dt * 5 + i))
                x = cx + i * 13
                d.line([(x, cy - amp), (x, cy + amp)], fill=(120, 200, 255, int(230 * b)), width=7)
            _txt(d, (Mg + w / 2, Mg + h - 34), "Switch 2: tararea al micrófono", fs, CREMA, "mm", 255 * b)
        else:
            _txt(d, (Mg + w / 2, Mg + h - 34), "Nintendo 64: botón A y botones C", fs, GRIS, "mm", 230 * _eo((dt - t0) / .4))
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ sticks
def _stick(d, x, y, r, a, flecha=0.0, col=(200, 200, 205)):
    d.ellipse((x - r, y - r, x + r, y + r), outline=col + (int(a),), width=5)
    d.ellipse((x - r * .55, y - r * .55, x + r * .55, y + r * .55), fill=(70, 70, 78, int(a)), outline=col + (int(a),), width=3)
    if flecha:                                     # arco que gira: la cámara libre
        ang0 = (flecha * 240) % 360
        d.arc((x - r - 26, y - r - 26, x + r + 26, y + r + 26), ang0, ang0 + 300, fill=(120, 200, 255, int(a)), width=6)
        t = math.radians(ang0 + 300)
        px, py = x + (r + 26) * math.cos(t), y + (r + 26) * math.sin(t)
        d.ellipse((px - 9, py - 9, px + 9, py + 9), fill=(120, 200, 255, int(a)))


def sticks(w=1240):
    """Dos paneles: «Nintendo 64: un stick» (mueve a Link; cámara con Z) y, desde la marca 0, «Switch 2: dos sticks» con el
    derecho girando 360° (la cámara libre)."""
    h = 360
    base, Mg = _humo(w, h, alfa=.58)
    ft, fs = fuente("d", 32), fuente("si", 26)

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        t0 = marcas[0] if marcas else dur * .45
        cx1, cx2, cy = Mg + w * .27, Mg + w * .73, Mg + 175
        a1 = 255 * _eo(dt / .4)
        _txt(d, (cx1, Mg + 40), "NINTENDO 64", ft, AMARILLO, "mm", a1, track=1)
        _stick(d, cx1, cy, 62, a1)
        _txt(d, (cx1, Mg + h - 40), "Un stick: mueve a Link / cámara con Z", fs, CREMA, "mm", a1)
        u = _eo((dt - t0) / .45)
        if u > 0:
            a2 = 255 * u
            _txt(d, (cx2, Mg + 40), "SWITCH 2", ft, (255, 90, 90), "mm", a2, track=1)
            _stick(d, cx2 - 85, cy, 52, a2)
            _stick(d, cx2 + 85, cy, 52, a2, flecha=max(.001, dt - t0))
            _txt(d, (cx2, Mg + h - 40), "Dos sticks: la cámara es tuya", fs, CREMA, "mm", a2)
            d.line([(Mg + w / 2, Mg + 80), (Mg + w / 2, Mg + h - 80)], fill=CREMA + (int(90 * u),), width=2)
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ balance final
def balance(si, no, w=1280, titulos=("SIN CONFIRMAR", "CONFIRMADO"), cruz=False):
    """Dos columnas: CONFIRMADO (✓ verde) y SIN CONFIRMAR (? gris). Marca k = renglón k (primero los de `si`, luego `no`).
    `titulos` cambia los encabezados (p. ej. ("SE QUITÓ", "SE AÑADIÓ")) y `cruz=True` pone ✕ roja en vez de ? gris."""
    filas = max(len(si), len(no))
    h = 120 + 58 * filas + 40
    base, Mg = _humo(w, h, alfa=.6)
    ft, fr = fuente("d", 34), fuente("d", 30)

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        cx1, cx2 = Mg + w * .27, Mg + w * .73
        _txt(d, (cx1, Mg + 44), titulos[0], ft, (255, 90, 90) if cruz else GRIS, "mm", a0, track=1)
        _txt(d, (cx2, Mg + 44), titulos[1], ft, VERDE, "mm", a0, track=1)
        _filete(d, Mg + 60, Mg + w - 60, Mg + 86, a0)
        todos = [(0, t) for t in no] + [(1, t) for t in si]
        mk = list(marcas) + [dur] * (len(todos) - len(marcas))
        cuenta = [0, 0]
        for k, (lado, t) in enumerate(todos):
            u = (dt - mk[k]) / .35
            fila = cuenta[lado]
            cuenta[lado] += 1
            if u <= 0:
                continue
            a = 255 * _eo(u)
            x = (cx1 if lado == 0 else cx2) - w * .21
            y = Mg + 124 + fila * 58 + 12 * (1 - _eo(u))
            if lado:
                d.line([(x, y), (x + 10, y + 12), (x + 30, y - 14)], fill=VERDE + (int(a),), width=6)
            elif cruz:
                d.line([(x + 2, y - 12), (x + 26, y + 12)], fill=(255, 80, 80, int(a)), width=6)
                d.line([(x + 2, y + 12), (x + 26, y - 12)], fill=(255, 80, 80, int(a)), width=6)
            else:
                _txt(d, (x + 14, y), "?", fr, GRIS, "mm", a)
            _txt(d, (x + 48, y), t, fr, BLANCO if lado else CREMA, "lm", a)
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn


# ================================================================== MG de «lo que ELIMINÓ el remake» (oot_remake_eliminado, 7-nov-2026)
ROJO_X = (255, 70, 70)


def _cruz(d, x, y, r, a, ancho=7):
    d.line([(x - r, y - r), (x + r, y + r)], fill=ROJO_X + (int(a),), width=ancho)
    d.line([(x - r, y + r), (x + r, y - r)], fill=ROJO_X + (int(a),), width=ancho)


def lista_negra(items, titulo="Eliminado del remake", w=900):
    """Lista que se va TACHANDO: el renglón k aparece en la marca k y, 0,45 s después, una raya roja lo cruza y sale la ✕.
    items = [(texto, ruta_icono o None)]. Para el gancho: «una granja de rupias, Master Quest, glitches…»."""
    n = len(items)
    h = 110 + 74 * n + 30
    base, Mg = _humo(w, h, alfa=.6)
    ft, fr = fuente("d", 34), fuente("d", 36)
    icos = []
    for _, r in items:
        ic = None
        if r and os.path.exists(r):
            ic = Image.open(r).convert("RGBA")
            ic.thumbnail((60, 60))
        icos.append(ic)

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        _txt(d, (Mg + w / 2, Mg + 42), titulo.upper(), ft, (255, 110, 110), "mm", a0, track=2)
        _filete(d, Mg + 70, Mg + w - 70, Mg + 80, a0)
        mk = list(marcas) + [dur] * (n - len(marcas))
        for k, (texto, _) in enumerate(items):
            u = (dt - mk[k]) / .3
            if u <= 0:
                continue
            a = 255 * _eo(u)
            y = Mg + 128 + k * 74
            x = Mg + 70 + 30 * (1 - _eo(u))
            if icos[k] is not None:
                im.alpha_composite(M._alfa(icos[k], _eo(u)), (int(x), int(y - icos[k].height / 2)))
            xt = x + 80
            _txt(d, (xt, y), texto, fr, BLANCO, "lm", a)
            v = _eo((dt - mk[k] - .45) / .35)
            if v > 0:
                L = M._ancho(texto, fr)
                d.line([(xt - 8, y + 2), (xt - 8 + (L + 16) * v, y + 2)], fill=ROJO_X + (235,), width=6)
                _cruz(d, Mg + w - 70, y, 15 * _reb(v), 255 * v)
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn


def ranuras(nombres=("Tú", "Tu hermano", "Tu primo"), w=1000):
    """El «Please select a file» de N64 con tres ranuras (una por nombre, entran escalonadas); en la marca 0 las dos de abajo
    se tachan y se caen, y la primera se vuelve «PARTIDA ÚNICA / guardado automático» con el rojo de Switch."""
    h = 430
    base, Mg = _humo(w, h, alfa=.6)
    ft, fr, fs = fuente("d", 34), fuente("d", 34), fuente("si", 26)

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        t0 = marcas[0] if marcas else dur * .55
        c = _eo((dt - t0) / .6)
        a0 = 255 * _eo(dt / .3)
        tit = "PLEASE SELECT A FILE" if c < .5 else "PARTIDA ÚNICA"
        _txt(d, (Mg + w / 2, Mg + 42), tit, ft, AMARILLO if c < .5 else (255, 110, 110), "mm", a0 * abs(1 - 2 * c) if .2 < c < .8 else a0, track=2)
        for k, nom in enumerate(nombres):
            u = _eo((dt - .25 - k * .3) / .35)
            if u <= 0:
                continue
            y = Mg + 120 + k * 92
            caida = 0 if k == 0 else 160 * _eo((dt - t0 - .5 - .15 * k) / .5)
            af = 255 * u * (1 if k == 0 else 1 - _eo((dt - t0 - .7 - .15 * k) / .4))
            if af <= 1:
                continue
            x0, x1 = Mg + 120, Mg + w - 120
            col = (40, 90, 200) if k > 0 or c < .5 else ROJO_SW
            d.rounded_rectangle((x0, y + caida - 32, x1, y + caida + 32), 14, fill=col + (int(af * .55),),
                                outline=CREMA + (int(af),), width=3)
            etiqueta_ = f"FILE {k + 1}" if (k > 0 or c < .5) else "SWITCH 2"
            _txt(d, (x0 + 26, y + caida), etiqueta_, fr, BLANCO, "lm", af)
            texto = nom if (k > 0 or c < .5) else "Guardado automático"
            _txt(d, (x1 - 26, y + caida), texto, fr, CREMA, "rm", af)
            if k > 0:
                v = _eo((dt - t0 - .1 * k) / .35)
                if v > 0:
                    d.line([(x0 + 10, y + caida), (x0 + 10 + (x1 - x0 - 20) * v, y + caida)], fill=ROJO_X + (int(af),), width=6)
        _txt(d, (Mg + w / 2, Mg + h - 36), "Nintendo 64: 3 archivos" if c < .5 else "Switch 2: una sola ranura", fs, GRIS, "mm", a0)
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn


def _gota(d, x, y, r, col, a, hueca=False):
    pts = [(x, y - 1.9 * r)] + [(x + r * math.cos(math.radians(a_)), y + r * math.sin(math.radians(a_))) for a_ in range(-20, 201, 10)]
    if hueca:
        d.line(pts + [pts[0]], fill=GRIS + (int(a),), width=4, joint="curve")
    else:
        d.polygon(pts, fill=tuple(col) + (int(a),), outline=BLANCO + (int(a * .8),))
        d.ellipse((x - r * .45, y - r * .2, x - r * .1, y + r * .3), fill=(255, 255, 255, int(a * .35)))


def sangre(pasos, titulo="La sangre de Ganondorf", w=1500):
    """Una gota por versión, de izquierda a derecha, en la marca k: pasos = [(año, versión, color RGB o None)]; None = gota
    HUECA tachada con «NO ESTÁ» (la escena eliminada)."""
    n = len(pasos)
    h = 400
    base, Mg = _humo(w, h, alfa=.58)
    ft, fa, fv = fuente("d", 34), fuente("s", 44), fuente("d", 28)

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        _txt(d, (Mg + w / 2, Mg + 40), titulo.upper(), ft, AMARILLO, "mm", 255 * _eo(dt / .3), track=2)
        mk = list(marcas) + [dur] * (n - len(marcas))
        for k, (año, ver, col) in enumerate(pasos):
            u = (dt - mk[k]) / .4
            if u <= 0:
                continue
            x = Mg + 150 + k * (w - 300) / max(1, n - 1)
            y = Mg + 185
            s = _reb(u)
            a = 255 * _eo(u)
            _gota(d, x, y + 20 * (1 - _eo(u)), 46 * max(.1, s), col or GRIS, a, hueca=col is None)
            if col is None:
                _cruz(d, x, y - 20, 34 * _eo(u), a)
                _txt(d, (x, y + 72), "NO ESTÁ", fv, ROJO_X, "mm", a, track=1)
            _txt(d, (x, y + 118), año, fa, BLANCO, "mm", a)
            _txt(d, (x, y + 160), ver, fv, CREMA, "mm", a)
            if k:
                xa = Mg + 150 + (k - .5) * (w - 300) / max(1, n - 1)
                s_ = 14
                d.polygon([(xa - s_ * .6, y - 20 - s_), (xa - s_ * .6, y - 20 + s_), (xa + s_ * .8, y - 20)], fill=VERDE + (int(a * .8),))
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn


def ofrendas(items, rupia=None, titulo="Ofrenda a las Grandes Hadas", antes="Antes: gratis", w=1500):
    """Tres fuentes con su precio: la tarjeta k entra en la marca k y su número rueda de 0 al precio (con la rupia).
    items = [(lugar, precio)]. Arriba, «Antes: gratis» tachado."""
    n = len(items)
    h = 400
    base, Mg = _humo(w, h, alfa=.58)
    ft, fn_, fl, fs = fuente("d", 34), fuente("d", 92), fuente("d", 28), fuente("si", 28)
    ic = None
    if rupia and os.path.exists(rupia):
        ic = Image.open(rupia).convert("RGBA")
        ic.thumbnail((70, 70))

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        _txt(d, (Mg + w / 2, Mg + 40), titulo.upper(), ft, AMARILLO, "mm", a0, track=2)
        _txt(d, (Mg + w / 2, Mg + 86), antes, fs, GRIS, "mm", a0)
        L = M._ancho(antes, fs)
        v = _eo((dt - .5) / .4)
        d.line([(Mg + w / 2 - L / 2 - 6, Mg + 88), (Mg + w / 2 - L / 2 - 6 + (L + 12) * v, Mg + 88)], fill=ROJO_X + (int(a0),), width=4)
        mk = list(marcas) + [dur] * (n - len(marcas))
        for k, (lugar, precio) in enumerate(items):
            u = (dt - mk[k]) / .4
            if u <= 0:
                continue
            a = 255 * _eo(u)
            cx = Mg + w * (k + .5) / n
            cy = Mg + 230
            q = _eo((dt - mk[k]) / 1.0)
            num = int(round(precio * q))
            s = _reb(u)
            col = (255, 110, 110) if precio >= 500 and q >= 1 else BLANCO
            x = cx + (20 if ic else 0)
            _txt(d, (x, cy), str(num), fn_, col, "mm", a, borde=3)
            if ic:
                ic2 = ic.resize((max(2, int(ic.width * s)), max(2, int(ic.height * s))), Image.BICUBIC)
                im.alpha_composite(M._alfa(ic2, _eo(u)), (int(x - M._ancho(str(precio), fn_) / 2 - 20 - ic2.width), int(cy - ic2.height / 2)))
            _txt(d, (cx, cy + 92), lugar, fl, CREMA, "mm", a)
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ mitos: sello del veredicto (oot_mitos_reales, 26-nov-2026)
SELLOS = {"REAL": (70, 205, 95), "A MEDIAS": (250, 190, 40), "FALSO": (235, 55, 50),
          # oot_borro (11-dic-2026)
          "BORRADO": (235, 55, 50), "SOBREVIVIÓ": (250, 190, 40), "VOLVIÓ EN EL REMAKE": (80, 175, 255)}


def sello(veredicto="REAL", sub=None, giro=-9.0, ancho=620):
    """Sello de tinta que CAE con golpe (escala 1,7 -> 1 con rebote y temblor): doble filo redondeado, VEREDICTO en grande y una
    línea `sub` debajo («Versiones 1.0 y 1.1»). Tinta con poros (máscara de ruido fija) y sombra suave; sin caja opaca."""
    col = SELLOS.get(veredicto.upper(), BLANCO)
    f = fuente("d", 118 if len(veredicto) <= 5 else (92 if len(veredicto) <= 10 else 66))
    fs = fuente("d", 34)
    tw = M._ancho(veredicto.upper(), f)
    w = max(ancho, int(tw + 4 * len(veredicto) + 150))   # 11-dic: cuenta el espaciado (track=4)
    h = 250 if sub else 190
    P = 40
    tinta = Image.new("RGBA", (w + 2 * P, h + 2 * P), (0, 0, 0, 0))
    d = ImageDraw.Draw(tinta)
    d.rounded_rectangle((P, P, P + w, P + h), 26, outline=col + (255,), width=11)
    d.rounded_rectangle((P + 20, P + 20, P + w - 20, P + h - 20), 16, outline=col + (255,), width=4)
    _txt(d, (P + w / 2, P + (96 if sub else h / 2)), veredicto.upper(), f, col, "mm", 255, track=4)
    if sub:
        d.line((P + 70, P + 168, P + w - 70, P + 168), fill=col + (200,), width=3)
        _txt(d, (P + w / 2, P + 204), sub, fs, col, "mm", 255, track=1)
    rng = np.random.default_rng(7)                          # poros de la tinta: siempre los mismos
    a = np.asarray(tinta).copy()
    ruido = rng.random(a.shape[:2])
    a[..., 3] = (a[..., 3] * np.where(ruido < .16, .35, 1.0)).astype(np.uint8)
    tinta = Image.fromarray(a, "RGBA").rotate(giro, resample=Image.BICUBIC, expand=True)
    sombra = Image.new("RGBA", tinta.size, (0, 0, 0, 0))
    sombra.putalpha(tinta.getchannel("A").point(lambda v: int(v * .55)))
    sombra = sombra.filter(ImageFilter.GaussianBlur(10))
    base = Image.new("RGBA", (tinta.width + 24, tinta.height + 24), (0, 0, 0, 0))
    base.alpha_composite(sombra, (14, 16))
    base.alpha_composite(tinta, (4, 4))

    def fn(dt, dur, marcas):
        u = dt / .32
        k = 1.7 - .7 * _eo(min(1, u)) if u < 1 else 1 + .05 * math.exp(-(dt - .32) * 9) * math.cos((dt - .32) * 40)
        im = base.resize((max(2, int(base.width * k)), max(2, int(base.height * k))), Image.BICUBIC)
        if .32 < dt < .6:                                   # temblor del golpe
            off = int(6 * math.sin(dt * 90) * (1 - (dt - .32) / .28))
            c = Image.new("RGBA", im.size, (0, 0, 0, 0))
            c.alpha_composite(im, (off, 0))
            im = c
        return _bgra(im, min(_eo(dt / .12), (dur - dt) / .35))
    return fn


# ------------------------------------------------------------------ votación de voz (oot_mitos_reales, 26-nov-2026)
def votacion(opciones=("VOZ NUEVA", "LA DE ANTES"), titulo="¿Con qué voz seguimos?", remate="VOTA EN LOS COMENTARIOS", w=1200):
    """Dos casillas translúcidas lado a lado con su onda de voz; la marca k enciende la opción k (amarillo, la onda se mueve);
    la marca len(opciones) saca el `remate` latiendo abajo."""
    n = len(opciones)
    h = 380
    base, Mg = _humo(w, h, alfa=.6)
    ft, fo = fuente("d", 34), fuente("d", 44)

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        _txt(d, (Mg + w / 2, Mg + 42), titulo.upper(), ft, AMARILLO, "mm", 255 * _eo(dt / .3), track=2)
        _filete(d, Mg + 120, Mg + w - 120, Mg + 78, 255 * _eo(dt / .4))
        mk = list(marcas)
        for k, op in enumerate(opciones):
            on = len(mk) > k and dt >= mk[k]
            cx = Mg + w * (k + .5) / n
            cy = Mg + 175
            a = 255 * _eo(dt / .4)
            col = AMARILLO if on else CREMA
            d.rounded_rectangle((cx - 255, cy - 62, cx + 255, cy + 62), 22, outline=col + (int(a * (1 if on else .5)),),
                                width=5 if on else 3, fill=(0, 0, 0, 70))
            _txt(d, (cx + 40, cy), op, fo, col, "mm", a, track=2)
            for b in range(5):                              # onda de voz: se mueve solo si está encendida
                amp = (10 + 22 * abs(math.sin(dt * 7 + b * 1.3))) if on else 8
                x = cx - 228 + b * 15
                d.rounded_rectangle((x, cy - amp, x + 8, cy + amp), 4, fill=col + (int(a),))
        if len(mk) > n and dt >= mk[n]:
            u = _eo((dt - mk[n]) / .4)
            p = 1 + .05 * math.sin((dt - mk[n]) * 6)
            fp = fuente("d", int(40 * p))
            _txt(d, (Mg + w / 2, Mg + h - 50), remate, fp, VERDE, "mm", 255 * u, track=2, borde=2)
        k_ = _reb(dt / .45)
        if k_ < .999:
            im = M.G._escala(im, k_)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


# ================================================================== oot_borro (11-dic-2026): animaciones NUEVAS (§R48)
# medallas · texto_beta · cartucho · tienda · piedras  (+ sello con BORRADO / SOBREVIVIÓ / VOLVIÓ EN EL REMAKE)
from PIL import ImageEnhance, ImageFont

_ICO, _GLOW = {}, {}


def _icono(ruta, lado):
    """PNG real recortado a su contenido y escalado a `lado` (lado mayor). Cacheado."""
    k = (ruta, int(lado))
    if k not in _ICO:
        im = Image.open(ruta).convert("RGBA")
        bb = im.getchannel("A").getbbox()
        if bb:
            im = im.crop(bb)
        s = lado / max(im.size)
        _ICO[k] = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    return _ICO[k]


def _apagar(im, k):
    """k = 0 tal cual; k = 1 gris y oscuro (la piedra/medalla sin poder)."""
    if k <= 0.01:
        return im
    g = ImageEnhance.Brightness(im.convert("LA").convert("RGBA")).enhance(.5)
    g.putalpha(im.getchannel("A"))
    return Image.blend(im, g, min(1.0, k))


def _color_medio(im):
    a = np.asarray(im.convert("RGBA")).reshape(-1, 4).astype(float)
    m = a[a[:, 3] > 128][:, :3]
    c = m.mean(0) if len(m) else np.array([255.0, 255.0, 255.0])
    c = c + (c - c.mean()) * .6                              # un poco más saturado para el halo
    return tuple(int(v) for v in np.clip(c * 1.15, 0, 255))


def _halo(r, col):
    r = int(r)
    k = (r, tuple(col))
    if k not in _GLOW:
        n = 2 * r
        y, x = np.mgrid[0:n, 0:n]
        dd = np.sqrt((x - r) ** 2 + (y - r) ** 2) / max(1, r)
        arr = np.zeros((n, n, 4), np.uint8)
        arr[..., :3] = col
        arr[..., 3] = (np.clip(1 - dd, 0, 1) ** 2 * 255).astype(np.uint8)
        _GLOW[k] = Image.fromarray(arr, "RGBA")
    return _GLOW[k]


def _pega(base, im, cx, cy, alfa=1.0, esc=1.0):
    """alpha_composite centrado en (cx, cy) con alfa y escala; recorta lo que se salga por arriba/izquierda."""
    if alfa <= 0.004:
        return
    if abs(esc - 1) > .01:
        im = im.resize((max(1, int(im.width * esc)), max(1, int(im.height * esc))), Image.BICUBIC)
    if alfa < .996:
        im = im.copy()
        im.putalpha(im.getchannel("A").point(lambda v, a=max(0.0, alfa): int(v * a)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    if x < 0 or y < 0:
        im = im.crop((max(0, -x), max(0, -y), im.width, im.height))
        x, y = max(0, x), max(0, y)
    if x < base.width and y < base.height and im.width > 0 and im.height > 0:
        base.alpha_composite(im, (x, y))


def _claro(c, k=.5):
    return tuple(int(v + (255 - v) * k) for v in c)


def _miles(n):
    return f"{int(n):,}".replace(",", " ")


def _efecto(d, capa, tipo, cx, cy, r, t, col, a):
    """El hechizo FUNCIONANDO alrededor de la medalla (t = s desde que se encendió)."""
    if a <= 1:
        return
    rng = np.random.default_rng(3)
    if tipo == "llamas":                                     # fuego que sube
        for i in range(16):
            ph = (t * .9 + i / 16) % 1
            x = cx + (rng.random() - .5) * r * 1.5 + math.sin(t * 5 + i) * 6
            y = cy + r * .7 - ph * r * 2.2
            s = (1 - ph) * r * .2 + 3
            d.ellipse((x - s, y - s, x + s, y + s), fill=(255, int(210 - 160 * ph), 40, int(a * (1 - ph) * .9)))
    elif tipo == "copos":                                    # hielo: copos que se abren en corona
        rr = r * (.95 + .55 * _eo(t / .8))
        for i in range(10):
            ang = i * 2 * math.pi / 10 + t * .4
            x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
            s = 10
            for q in (0, math.pi / 3, 2 * math.pi / 3):
                d.line((x - s * math.cos(q), y - s * math.sin(q), x + s * math.cos(q), y + s * math.sin(q)),
                       fill=(225, 245, 255, int(a)), width=3)
    elif tipo == "remolino":                                 # viento: arcos que giran
        for k in range(3):
            rr = r * (.85 + .3 * k)
            ini = (t * 260 + k * 120) % 360
            d.arc((cx - rr, cy - rr, cx + rr, cy + rr), ini, ini + 100, fill=col + (int(a * (.9 - .2 * k)),), width=6)
    elif tipo == "rayos":                                    # luz: rayos que laten
        for i in range(12):
            ang = i * math.pi / 6 + t * .3
            l0, l1 = r * .95, r * (1.25 + .3 * math.sin(t * 4 + i))
            d.line((cx + l0 * math.cos(ang), cy + l0 * math.sin(ang), cx + l1 * math.cos(ang), cy + l1 * math.sin(ang)),
                   fill=(255, 245, 170, int(a * .9)), width=5)
    elif tipo == "sombra":                                   # sombra: ondas moradas que se tragan la luz
        for k in range(3):
            ph = (t * .7 + k / 3) % 1
            rr = r * (.9 + ph)
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(130, 60, 200, int(a * (1 - ph))), width=7)
    elif tipo == "hada":                                     # espíritu: te vuelves Navi (un hada que la rodea)
        ang = t * 3.0
        x, y = cx + r * 1.15 * math.cos(ang), cy + r * .6 * math.sin(ang) - r * .25
        _pega(capa, _halo(30, (190, 230, 255)), x, y, a / 255)
        aw = 10 + 5 * abs(math.sin(t * 28))
        d.ellipse((x - aw - 7, y - 9, x - 2, y + 3), fill=(225, 242, 255, int(a * .7)))
        d.ellipse((x + 2, y - 9, x + aw + 7, y + 3), fill=(225, 242, 255, int(a * .7)))
        d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(255, 255, 255, int(a)))


def medallas(items, titulo="1997: las medallas eran hechizos", remate="HOY: UN ADORNO EN EL MENÚ", w=1640, h=600):
    """items = [(ruta_png, NOMBRE, efecto, tipo)], tipo ∈ llamas / copos / remolino / rayos / sombra / hada.
    Las medallas (modelo REAL de N64) esperan apagadas en fila; la marca k ENCIENDE la k: rebota, halo de su color, su hechizo
    funcionando alrededor, la «C» amarilla de botón C (se equipaba como un arma) y su nombre + efecto debajo.
    Marca len(items): todas pierden el color y sale `remate` en rojo, tachado (lo que quedó en el juego final)."""
    n = len(items)
    base, Mg = _humo(w, h, alfa=.6)
    lado = min(170, int(w / n * .62))
    ims = [_icono(it[0], lado) for it in items]
    cols = [_color_medio(i) for i in ims]
    ft, fnm, fe, fc, fr = fuente("d", 36), fuente("d", 36), fuente("d", 25), fuente("d", 30), fuente("d", 46)
    lineas = [M._partir(it[2], fe, w / n - 24) if it[2] else [] for it in items]

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", base.size, (0, 0, 0, 0))   # capa aparte: ImageDraw REEMPLAZA el alfa
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .35)
        _txt(d, (Mg + w / 2, Mg + 46), titulo.upper(), ft, AMARILLO, "mm", a0, track=2)
        _filete(d, Mg + 160, Mg + w - 160, Mg + 84, a0)
        mk = list(marcas)
        fin = len(mk) > n and dt >= mk[n]
        uf = _eo((dt - mk[n]) / .6) if fin else 0.0
        cy = Mg + 255
        for k, (ruta, nom, efe, tipo) in enumerate(items):
            cx = Mg + w * (k + .5) / n
            on = len(mk) > k and dt >= mk[k]
            t = dt - mk[k] if on else 0.0
            if on and uf < 1:
                _pega(im, _halo(int(lado * .95), cols[k]), cx, cy, .8 * _eo(t / .3) * (1 - uf) * (.8 + .2 * math.sin(t * 5)))
                _efecto(d, im, tipo, cx, cy, lado * .55, t, cols[k], 255 * _eo(t / .3) * (1 - uf))
            esc = _reb(t / .45) if on else .86
            apag = max((1 - _eo(t / .25)) if on else 1.0, uf)
            _pega(im, _apagar(ims[k], apag), cx, cy, (a0 / 255) * (.55 + .45 * (1 - apag)), esc)
            if on:
                ua = 255 * _eo((t - .15) / .35)
                bx, by = cx + lado * .42, cy - lado * .42
                d.ellipse((bx - 22, by - 22, bx + 22, by + 22), fill=AMARILLO_C + (int(ua * (1 - uf)),))
                _txt(d, (bx, by + 1), "C", fc, (60, 40, 0), "mm", ua * (1 - uf))
                _txt(d, (cx, cy + lado * .62 + 26), nom.upper(), fnm, GRIS if uf > .5 else _claro(cols[k]), "mm", ua, track=2, borde=2)
                y = cy + lado * .62 + 68
                for ln in lineas[k]:
                    _txt(d, (cx, y), ln, fe, CREMA, "mm", ua * (1 - .5 * uf))
                    y += 31
        if fin:
            yy = Mg + h - 50
            _txt(d, (Mg + w / 2, yy), remate, fr, (235, 70, 60), "mm", 255 * uf, track=2, borde=2)
            tw = M._ancho(remate, fr) + 4 * len(remate)
            u2 = _eo((dt - mk[n] - .5) / .4)
            if u2 > 0:
                x0 = Mg + w / 2 - tw / 2 - 20
                d.line((x0, yy + 4, x0 + (tw + 40) * u2, yy - 4), fill=(235, 70, 60, 230), width=6)
        im = Image.alpha_composite(base, im)
        k_ = _reb(dt / .45)
        if k_ < .999:
            im = M.G._escala(im, k_)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


def texto_beta(jp, es, quien=None, etiqueta="TEXTO DE 1997", w=1300, vel_jp=13, vel_es=36):
    """La caja de diálogo de N64 con el texto ORIGINAL de la beta: el japonés se teclea carácter a carácter (MS Gothic, crema,
    cursor que parpadea) con la etiqueta roja `etiqueta` que titila como cinta vieja y el nombre de `quien` en su pestaña;
    en la marca 0 (o al terminar de teclear) baja un filete y se teclea la TRADUCCIÓN con *resaltado* amarillo; al final, la
    flecha verde de «siguiente». `jp` / `es` = str o lista de líneas."""
    jp = [jp] if isinstance(jp, str) else list(jp)
    es = [es] if isinstance(es, str) else list(es)
    fj = ImageFont.truetype("C:/Windows/Fonts/msgothic.ttc", 46)
    fe, fq, fl = fuente("d", 40), fuente("d", 30), fuente("d", 24)
    lh = 64
    top = 60 + (34 if quien else 0)
    h = top + lh * len(jp) + 50 + lh * len(es) + 34
    base, Mg = _humo(w, h, alfa=.74)
    njp = sum(len(s) for s in jp)
    fin_jp = .3 + njp / vel_jp

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", base.size, (0, 0, 0, 0))   # capa aparte: ImageDraw REEMPLAZA el alfa
        d = ImageDraw.Draw(im)
        if quien:
            pw = M._ancho(quien.upper(), fq) + 56
            d.rounded_rectangle((Mg + 34, Mg + 16, Mg + 34 + pw, Mg + 62), 22, fill=(40, 30, 70, 220))
            _txt(d, (Mg + 34 + pw / 2, Mg + 40), quien.upper(), fq, AMARILLO, "mm", 255, track=2)
        fl_a = 200 + 55 * math.sin(dt * 23) * math.sin(dt * 7.3)
        lw = M._ancho(etiqueta, fl) + 40
        d.rounded_rectangle((Mg + w - 34 - lw, Mg + 20, Mg + w - 34, Mg + 56), 8, outline=(235, 70, 60, int(fl_a)), width=3)
        _txt(d, (Mg + w - 34 - lw / 2, Mg + 39), etiqueta, fl, (235, 90, 80), "mm", fl_a, track=1)
        y = Mg + top + lh / 2
        resto = int(max(0.0, dt - .3) * vel_jp)
        cur = None
        for ln in jp:
            vis = ln[:max(0, resto)]
            if vis:
                d.text((Mg + 52 + 2, y + 3), vis, font=fj, fill=(0, 0, 0, 140), anchor="lm")
                d.text((Mg + 52, y), vis, font=fj, fill=CREMA + (255,), anchor="lm")
            if 0 <= resto < len(ln) and cur is None:
                cur = (Mg + 52 + d.textlength(vis, font=fj) + 6, y)
            resto -= len(ln)
            y += lh
        if cur and int(dt * 3) % 2 == 0:
            d.rectangle((cur[0], cur[1] - 22, cur[0] + 20, cur[1] + 22), fill=CREMA + (220,))
        mk = list(marcas)
        t_es = mk[0] if mk else fin_jp + .4
        if dt >= t_es:
            u = _eo((dt - t_es) / .3)
            _filete(d, Mg + 60, Mg + w - 60, y + 6, 255 * u)
            y += 50
            hasta = (dt - t_es - .2) * vel_es
            for ln in es:
                M._rica(d, Mg + 52, y, ln, fe, BLANCO, AMARILLO, 255 * u, hasta=hasta)
                hasta -= len(ln.replace("*", ""))
                y += lh
            if hasta > 0:
                M._flecha(d, Mg + w - 50, Mg + h - 30, dt)
        im = Image.alpha_composite(base, im)
        k_ = _reb(dt / .4)
        if k_ < .999:
            im = M.G._escala(im, k_)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


def cartucho(juego="F-ZERO X", hallazgo="OCARINA OF TIME", sub="FINALES DE 1997", chips=("MAPAS", "DIBUJOS", "TEXTOS"),
             fecha="ENERO 2021", w=1560, h=560):
    """El cartucho de pruebas POR DENTRO: a la izquierda un cartucho gris de N64 con su etiqueta (`juego`), unido a su
    memoria, una barra cuyo primer tramo se llena con el juego (naranja) y el resto queda «ESPACIO QUE SOBRABA» con rayas.
    Marca 0: un escáner barre lo que sobraba; los bytes (hex que corre) se ordenan en verde y aparece `hallazgo` / `sub`.
    Marcas 1..: salen las fichas `chips` desde el tramo verde con un salto. Píldora `fecha` arriba. Esquema, sin cifras."""
    base, Mg = _humo(w, h, alfa=.6)
    fb = ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", 40)
    fh = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 22)
    fg, fs, fc, fe = fuente("d", 50), fuente("d", 28), fuente("d", 32), fuente("d", 26)
    pf = _pildora(fecha, color=[AMARILLO])
    # cartucho (silueta de N64): cuerpo gris, muescas arriba, etiqueta con degradado
    cw, ch = 300, 230
    cart = Image.new("RGBA", (cw + 20, ch + 20), (0, 0, 0, 0))
    dc = ImageDraw.Draw(cart)
    dc.rounded_rectangle((10, 30, 10 + cw, 10 + ch), 18, fill=(120, 122, 130, 255), outline=(70, 72, 80, 255), width=4)
    dc.rounded_rectangle((40, 10, 10 + cw - 30, 60), 12, fill=(120, 122, 130, 255), outline=(70, 72, 80, 255), width=4)
    for i in range(6):
        dc.line((60 + i * 38, 22, 60 + i * 38, 48), fill=(90, 92, 100, 255), width=6)
    lab = Image.new("RGBA", (cw - 60, ch - 100), (0, 0, 0, 0))
    g = np.zeros((lab.height, lab.width, 4), np.uint8)
    u = np.linspace(0, 1, lab.width)[None, :, None]
    g[..., :3] = ((1 - u) * np.array([250, 140, 30]) + u * np.array([200, 30, 40])).astype(np.uint8)
    g[..., 3] = 255
    lab = Image.fromarray(g, "RGBA")
    mm = Image.new("L", lab.size, 0)
    ImageDraw.Draw(mm).rounded_rectangle((0, 0, lab.width - 1, lab.height - 1), 10, fill=255)
    lab.putalpha(mm)
    dl = ImageDraw.Draw(lab)
    dl.text((lab.width / 2 + 2, lab.height / 2 + 3), juego, font=fb, fill=(0, 0, 0, 150), anchor="mm")
    dl.text((lab.width / 2, lab.height / 2), juego, font=fb, fill=(255, 255, 255, 255), anchor="mm")
    cart.alpha_composite(lab, (40, 80))
    bx0, bx1, by, bh = Mg + 470, Mg + w - 50, Mg + 250, 96
    corte = bx0 + (bx1 - bx0) * .46
    rng = np.random.default_rng(11)

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", base.size, (0, 0, 0, 0))   # capa aparte: ImageDraw REEMPLAZA el alfa
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .35)
        im.alpha_composite(pf, (int(Mg + 30), int(Mg + 18)))
        _pega(im, cart, Mg + 220, by + 10, a0, .9 + .1 * _reb(dt / .45))
        for x in range(int(Mg + 370), int(bx0 - 10), 18):              # cable de datos
            d.line((x, by, x + 9, by), fill=CREMA + (int(200 * a0),), width=4)
        d.rounded_rectangle((bx0, by - bh / 2, bx1, by + bh / 2), 14, outline=CREMA + (int(230 * a0),), width=4, fill=(0, 0, 0, 90))
        uj = _eo((dt - .3) / .7)
        if uj > 0:
            d.rounded_rectangle((bx0 + 6, by - bh / 2 + 6, bx0 + 6 + (corte - bx0 - 6) * uj, by + bh / 2 - 6), 10,
                                fill=(245, 140, 35, 235))
            _txt(d, ((bx0 + corte) / 2, by), juego, fc, BLANCO, "mm", 255 * uj, track=2, borde=2)
        mk = list(marcas)
        t0 = mk[0] if mk else 10 ** 9
        barr = _eo((dt - t0) / .9) if dt >= t0 else 0.0
        zx0, zx1 = corte + 6, bx1 - 6
        zona = Image.new("RGBA", (int(zx1 - zx0), int(bh - 12)), (0, 0, 0, 0))
        dz = ImageDraw.Draw(zona)
        for i in range(-zona.height, zona.width, 22):                  # rayas del espacio que sobraba
            dz.line((i, zona.height, i + zona.height, 0), fill=(150, 150, 160, int(110 * a0)), width=6)
        xs = zona.width * barr
        if barr > 0:
            dz.rectangle((0, 0, xs, zona.height), fill=(30, 150, 70, 235))
            if barr < 1 or dt - t0 < 1.4:                                # bytes corriendo
                ah = 255 * (1 - _eo((dt - t0 - .9) / .5))
                r2 = np.random.default_rng(int(dt * 14))
                for fila in range(3):
                    s = "".join("0123456789ABCDEF"[v] for v in r2.integers(0, 16, 60))
                    dz.text((6 - (dt * 90 % 40), 8 + fila * 26), " ".join(s[i:i + 2] for i in range(0, 60, 2)),
                            font=fh, fill=(170, 255, 190, int(ah)))
            dz.line((xs, 0, xs, zona.height), fill=(220, 255, 230, 255 if barr < 1 else 0), width=5)
        im.alpha_composite(zona, (int(zx0), int(by - bh / 2 + 6)))
        if barr <= 0:
            _txt(d, ((corte + bx1) / 2, by), "ESPACIO QUE SOBRABA", fs, CREMA, "mm", 220 * a0, track=2, borde=2)
        else:
            ug = _eo((dt - t0 - .9) / .45)
            p = 1 + .04 * math.sin((dt - t0) * 5)
            _txt(d, ((corte + bx1) / 2, by), hallazgo, fuente("d", int(46 * p)), BLANCO, "mm", 255 * ug, track=2, borde=3)
            _txt(d, ((corte + bx1) / 2, by + bh / 2 + 34), sub, fs, VERDE, "mm", 255 * ug, track=3)
        for k, c in enumerate(chips):
            if len(mk) > k + 1 and dt >= mk[k + 1]:
                t = dt - mk[k + 1]
                cx = corte + (bx1 - corte) * (k + .5) / len(chips)
                cy = by + bh / 2 + 110 - 30 * math.sin(math.pi * min(1, t / .4)) * (1 - _eo(t / .6))
                pw = M._ancho(c, fe) + 60
                q = _reb(t / .4)
                dd = ImageDraw.Draw(im)
                dd.rounded_rectangle((cx - pw / 2 * q, cy - 26 * q, cx + pw / 2 * q, cy + 26 * q), 24,
                                     fill=(20, 80, 40, 220), outline=VERDE + (255,), width=3)
                _txt(dd, (cx, cy), c, fe, BLANCO, "mm", 255 * _eo(t / .25), track=2)
        im = Image.alpha_composite(base, im)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


def tienda(items, precio=10000, cartera=500, rupia=None, icono_cartera=None, titulo="La tienda de Ingo", w=1560, h=690,
           pregunta="¿Comprar?", no_alcanza="NO TE ALCANZA"):
    """items = [(ruta_png, NOMBRE)]. El estante de una tienda de Ocarina: cada artículo (modelo real) gira despacio sobre su
    peana, con su etiqueta de precio en ROJO (`rupia` = ícono). A la derecha la cartera (ícono real) con su contador verde.
    Marca 0: la flecha amarilla de la tienda salta al primer artículo y se abre la caja «¿Comprar? ▸ Sí / No».
    Marca 1: «Sí» → el contador tiembla en rojo y cae «NO TE ALCANZA». Marca 2: barras precio contra cartera y «×N»."""
    base, Mg = _humo(w, h, alfa=.6)
    ft, fn_, fp, fd, fbig, fx = fuente("d", 36), fuente("d", 30), fuente("d", 40), fuente("d", 34), fuente("d", 60), fuente("d", 64)
    lado = 200
    ims = [_icono(r, lado) for r, _ in items]
    ru = _icono(rupia, 44) if rupia else None
    ic = _icono(icono_cartera, 130) if icono_cartera else None
    n = len(items)
    xs = [Mg + 140 + (w - 560) * (k + .5) / n for k in range(n)]
    cy = Mg + 280
    wx = Mg + w - 210

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", base.size, (0, 0, 0, 0))   # capa aparte: ImageDraw REEMPLAZA el alfa
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .35)
        _txt(d, (Mg + (w - 420) / 2 + 20, Mg + 44), titulo.upper(), ft, AMARILLO, "mm", 255 * a0, track=2)
        _filete(d, Mg + 80, Mg + w - 460, Mg + 80, 255 * a0)
        mk = list(marcas)
        t1 = (dt - mk[1]) if len(mk) > 1 and dt >= mk[1] else None
        t2 = (dt - mk[2]) if len(mk) > 2 and dt >= mk[2] else None
        for k, (r, nom) in enumerate(items):
            x = xs[k]
            d.ellipse((x - 120, cy + 95, x + 120, cy + 125), fill=(255, 240, 200, int(60 * a0)))       # peana
            gx = .35 + .65 * abs(math.cos(dt * 1.3 + k * 1.1))                                       # giro despacio
            sp = ims[k].resize((max(2, int(ims[k].width * gx)), ims[k].height), Image.BICUBIC)
            _pega(im, sp, x, cy, a0)
            _txt(d, (x, cy + 152), nom.upper(), fn_, CREMA, "mm", 255 * a0, track=2)
            ptxt = _miles(precio)
            pw = M._ancho(ptxt, fp) + (54 if ru else 0)
            if ru:
                _pega(im, ru, x - pw / 2 + 20, cy + 202, a0)
            _txt(d, (x + (27 if ru else 0), cy + 202), ptxt, fp, (240, 70, 60), "mm", 255 * a0, borde=2)
        # cartera
        if ic:
            _pega(im, ic, wx, cy - 30, a0)
        sh = 0
        colc = VERDE
        if t1 is not None and t1 < .7:
            sh = 10 * math.sin(t1 * 60) * (1 - t1 / .7)
            colc = (240, 70, 60)
        elif t1 is not None:
            colc = (240, 70, 60) if int(t1 * 3) % 2 == 0 and t1 < 2 else VERDE
        _txt(d, (wx + sh, cy + 85), _miles(cartera), fbig, colc, "mm", 255 * a0, borde=3)
        _txt(d, (wx, cy + 140), "CARTERA MÁS GRANDE", fuente("d", 22), GRIS, "mm", 255 * a0, track=1)
        # marca 0: flecha + caja de compra
        if mk and dt >= mk[0] and t2 is None:
            t0 = dt - mk[0]
            ax, ay = xs[0], cy - 125 - 10 * abs(math.sin(t0 * 6))
            d.polygon([(ax - 18, ay - 22), (ax + 18, ay - 22), (ax, ay + 6)], fill=AMARILLO + (int(255 * _eo(t0 / .2)),))
            ub = _eo(t0 / .3)
            bx0, bx1, by0 = Mg + 120, Mg + w - 480, Mg + h - 120
            d.rounded_rectangle((bx0, by0, bx1, by0 + 86), 20, fill=(10, 8, 24, int(210 * ub)))
            _txt(d, (bx0 + 40, by0 + 43), f"{pregunta}  {items[0][1]}, {_miles(precio)}", fd, BLANCO, "lm", 255 * ub)
            ox = bx1 - 240
            si = t1 is not None
            _txt(d, (ox + 30, by0 + 43), "Sí", fd, AMARILLO if si or int(t0 * 2) % 2 == 0 else BLANCO, "lm", 255 * ub)
            _txt(d, (ox + 140, by0 + 43), "No", fd, BLANCO, "lm", 255 * ub)
            d.polygon([(ox, by0 + 31), (ox + 18, by0 + 43), (ox, by0 + 55)], fill=VERDE + (int(255 * ub),))
            if si:
                q = _reb(t1 / .35)
                fq = fuente("d", max(8, int(58 * q)))
                nx, ny = Mg + (w - 420) / 2 + 20, cy - 150
                nw = (M._ancho(no_alcanza, fuente("d", 58)) + 3 * len(no_alcanza)) / 2 + 40
                d.rounded_rectangle((nx - nw * q, ny - 44 * q, nx + nw * q, ny + 44 * q), 24,
                                    fill=(20, 6, 10, int(225 * _eo(t1 / .15))), outline=(240, 70, 60, int(255 * _eo(t1 / .15))), width=4)
                _txt(d, (nx, ny), no_alcanza, fq, (240, 70, 60), "mm", 255 * _eo(t1 / .15), track=3, borde=3)
        if t2 is not None:                                  # barras: precio contra cartera
            u = _eo(t2 / .7)
            x0, x1 = Mg + 120, Mg + w - 520
            y0 = Mg + h - 125
            d.rounded_rectangle((x0, y0, x0 + (x1 - x0) * u, y0 + 38), 10, fill=(240, 70, 60, 230))
            _txt(d, (x0 + 12, y0 + 19), _miles(precio), fuente("d", 28), BLANCO, "lm", 255 * u)
            ww = (x1 - x0) * cartera / precio
            d.rounded_rectangle((x0, y0 + 56, x0 + max(10, ww * u), y0 + 94), 10, fill=VERDE + (230,))
            _txt(d, (x0 + max(10, ww) + 16, y0 + 75), _miles(cartera), fuente("d", 28), VERDE, "lm", 255 * u)
            _txt(d, (x1 + 70, y0 + 48), f"×{precio // cartera}", fx, AMARILLO, "mm", 255 * _eo((t2 - .5) / .3), borde=3)
        im = Image.alpha_composite(base, im)
        k_ = _reb(dt / .45)
        if k_ < .999:
            im = M.G._escala(im, k_)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


def piedras(piedras_png, medallas_png, titulo="El plan de 1997", w=1400, h=700, cerrada="LA PUERTA NO SE ABRE",
            abierta="LA PUERTA SE ABRE"):
    """Las tres piedras espirituales (modelo REAL) en su altar, brillando, delante de la Puerta del Tiempo abierta.
    Marca 0: pierden el brillo (gris, halo fuera) y las dos hojas de la puerta se cierran con temblor + `cerrada` en rojo.
    Marcas 1-3: la medalla k cae desde arriba sobre la piedra k: destello y la piedra recupera su color.
    Marca 4: la puerta se abre con rayos de luz y `abierta` en verde."""
    base, Mg = _humo(w, h, alfa=.6)
    ft, fm = fuente("d", 36), fuente("d", 40)
    lp, lm = 150, 96
    pi = [_icono(r, lp) for r in piedras_png]
    me = [_icono(r, lm) for r in medallas_png]
    cp = [_color_medio(i) for i in pi]
    cx0 = Mg + w / 2
    dy0, dh, dw = Mg + 100, 300, 440                         # vano de la puerta
    py = Mg + 500
    luz = Image.new("RGBA", (dw, dh), (0, 0, 0, 0))           # luz del otro lado: más fuerte al centro
    yy_, xx_ = np.mgrid[0:dh, 0:dw]
    dd_ = np.sqrt(((xx_ - dw / 2) / (dw / 2)) ** 2 + ((yy_ - dh * .55) / (dh * .7)) ** 2)
    la_ = np.zeros((dh, dw, 4), np.uint8)
    la_[..., :3] = (255, 240, 195)
    la_[..., 3] = (np.clip(1.15 - dd_, .25, 1) * 210).astype(np.uint8)
    luz = Image.fromarray(la_, "RGBA")
    pxs = [cx0 - 330, cx0, cx0 + 330]
    hoja_ = Image.new("RGBA", (dw // 2, dh), (0, 0, 0, 0))
    dh_ = ImageDraw.Draw(hoja_)
    dh_.rectangle((0, 0, dw // 2 - 1, dh - 1), fill=(118, 108, 92, 245), outline=(70, 62, 52, 255), width=4)
    for yy in range(40, dh, 58):
        dh_.line((12, yy, dw // 2 - 12, yy), fill=(90, 82, 70, 255), width=3)

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", base.size, (0, 0, 0, 0))   # capa aparte: ImageDraw REEMPLAZA el alfa
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .35)
        _txt(d, (cx0, Mg + 44), titulo.upper(), ft, AMARILLO, "mm", 255 * a0, track=2)
        mk = list(marcas)
        T = [dt - m if dt >= m else None for m in mk]
        T += [None] * (5 - len(T))
        # vano: luz detrás si está abierta
        ab = 1.0
        if T[0] is not None:
            ab = 1 - _eo(T[0] / .6)
        if T[4] is not None:
            ab = _eo(T[4] / .9)
        _pega(im, luz, cx0, dy0 + dh / 2, ab * a0)
        if T[4] is not None:
            for i in range(9):                              # rayos que salen del vano hacia el altar
                ang = -math.pi / 2 + (i - 4) * .2
                L = 230 * _eo(T[4] / .9)
                x0_, y0_ = cx0 + (i - 4) * 30, dy0 + dh - 10
                d.line((x0_, y0_, x0_ + L * math.cos(ang) * .9, y0_ - L * math.sin(ang) * .5),
                       fill=(255, 245, 200, int(90 * ab)), width=12)
        off = (dw / 2) * ab
        sh = 0
        if T[0] is not None and .55 < T[0] < .9:
            sh = 6 * math.sin(T[0] * 80)
        for lado in (-1, 1):
            hx = cx0 + lado * (dw / 4 + off) + sh
            _pega(im, hoja_ if lado < 0 else hoja_.transpose(Image.FLIP_LEFT_RIGHT), hx, dy0 + dh / 2, a0 * (1 - ab) ** 2)
        d.rectangle((cx0 - dw / 2 - 18, dy0 - 18, cx0 + dw / 2 + 18, dy0 + dh), outline=(200, 190, 160, int(230 * a0)), width=8)
        d.rounded_rectangle((cx0 - 480, py + 70, cx0 + 480, py + 100), 12, fill=(220, 210, 180, int(120 * a0)))   # altar
        for k in range(3):
            apag = 0.0
            if T[0] is not None:
                apag = _eo(T[0] / .6)
            tk = T[k + 1]
            if tk is not None:
                apag = 1 - _eo((tk - .5) / .4)
            if apag < .9:
                _pega(im, _halo(int(lp * .85), cp[k]), pxs[k], py, .75 * (1 - apag) * a0)
            _pega(im, _apagar(pi[k], apag), pxs[k], py, a0)
            if tk is not None and tk < 1.2:                 # la medalla cae y se funde en la piedra
                u = _eo(tk / .5)
                my = Mg + 60 + (py - Mg - 60) * u
                _pega(im, me[k], pxs[k], my, 1 - _eo((tk - .5) / .5), 1 - .4 * _eo((tk - .5) / .5))
                if tk > .5:
                    _pega(im, _halo(int(lp * 1.3), (255, 255, 230)), pxs[k], py, 1 - _eo((tk - .5) / .6))
        if T[0] is not None and T[4] is None:
            _txt(d, (cx0, Mg + h - 40), cerrada, fm, (235, 70, 60), "mm", 255 * _eo((T[0] - .6) / .3), track=3, borde=3)
        if T[4] is not None:
            _txt(d, (cx0, Mg + h - 40), abierta, fm, VERDE, "mm", 255 * _eo((T[4] - .4) / .3), track=3, borde=3)
        im = Image.alpha_composite(base, im)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


# ================================================================== navi_secretos (18-dic-2026): animaciones NUEVAS (§R48)
def _navi(capa, d, x, y, t, col=(190, 230, 255), esc=1.0, a=255):
    """Navi dibujada como en el juego: bola de luz (blanca por dentro, `col` por fuera) con cuatro alas que aletean y un halo."""
    if a <= 2:
        return
    _pega(capa, _halo(int(46 * esc), col), x, y, a / 255)
    aw = (16 + 7 * abs(math.sin(t * 26))) * esc
    for sx in (-1, 1):
        for dy, k in ((-1, 1.0), (1, .7)):
            x0 = x + sx * 4 * esc
            x1 = x + sx * (aw * k + 6 * esc)
            y0, y1 = y + dy * 2 * esc, y + dy * (12 * k) * esc
            d.ellipse((min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)), fill=_claro(col, .55) + (int(a * .65),))
    r = 9 * esc
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(a)))


def kokiri_lejos(ninos, titulo="El truco del Bosque Kokiri", sin_hada="LINK", w=1560, h=620, etiqueta="LÍMITE DE LA N64"):
    """El truco de distancia de la N64: una fila de HADAS sobre el bosque a oscuras (lo único que se ve de lejos). Marca 0: la
    cámara «se acerca» y bajo cada hada aparece su niño Kokiri (PNG real), uno tras otro. El último hueco no tiene hada: sale
    `sin_hada` con un «?» y, en la marca 1, la etiqueta roja «SIN HADA» = así nació la historia. `ninos` = [(png, NOMBRE)];
    el último de la lista es el que NO tiene hada (Link)."""
    n = len(ninos)
    base, Mg = _humo(w, h, alfa=.62)
    lado = min(250, int(w / n * .72))
    ims = [_icono(p, lado) for p, _ in ninos]
    ft, fn_, fl = fuente("d", 36), fuente("d", 28), fuente("d", 26)
    cols = [(190, 230, 255), (255, 200, 230), (200, 255, 200), (255, 240, 170), (210, 200, 255), (255, 220, 190)]

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", base.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .35)
        _txt(d, (Mg + w / 2, Mg + 44), titulo.upper(), ft, AMARILLO, "mm", a0, track=2)
        _filete(d, Mg + 160, Mg + w - 160, Mg + 80, a0)
        lw = M._ancho(etiqueta, fl) + 40
        fl_a = 210 + 45 * math.sin(dt * 9)
        d.rounded_rectangle((Mg + w - 30 - lw, Mg + 104, Mg + w - 30, Mg + 140), 8, outline=(235, 70, 60, int(fl_a * a0 / 255)), width=3)
        _txt(d, (Mg + w - 30 - lw / 2, Mg + 123), etiqueta, fl, (235, 90, 80), "mm", fl_a * a0 / 255, track=1)
        mk = list(marcas)
        cerca = mk[0] if mk else 1e9
        fin = len(mk) > 1 and dt >= mk[1]
        piso = Mg + h - 70
        for k, (p, nom) in enumerate(ninos):
            cx = Mg + w * (k + .5) / n
            ultimo = k == n - 1
            hy = piso - lado - 40 + 8 * math.sin(dt * 2.2 + k)
            if not ultimo:                                   # el hada: lo único que se ve de lejos
                _navi(im, d, cx + 10 * math.sin(dt * 1.7 + k * 2), hy, dt + k, cols[k % len(cols)], 1.6, a0)
            u = _eo((dt - cerca - k * .35) / .5)            # al acercarse aparece el niño, de uno en uno
            if u > 0:
                _pega(im, ims[k], cx, piso - lado / 2 + 10, u, .9 + .1 * u)
                _txt(d, (cx, piso + 30), nom.upper(), fn_, CREMA if not ultimo else AMARILLO, "mm", 255 * u, track=2, borde=2)
            if ultimo:
                q = .5 + .5 * math.sin(dt * 5)
                _txt(d, (cx, hy), "?", fuente("d", 70), GRIS, "mm", a0 * (.6 + .4 * q), borde=2)
                if fin:
                    uf = _eo((dt - mk[1]) / .4)
                    _txt(d, (cx, hy + 60), "SIN HADA", fuente("d", 40), (235, 70, 60), "mm", 255 * uf, track=2, borde=3)
        im = Image.alpha_composite(base, im)
        k_ = _reb(dt / .45)
        if k_ < .999:
            im = M.G._escala(im, k_)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


def navi_nombre(largo="SISTEMA DE NAVEGACIÓN DE HADAS", letras=(11, 12, 13, 18), corto="NAVI", w=1500, h=560,
                quiso="QUERÍA: UNA NIÑA HADA", dio="LA N64 LE DIO: UNA BOLA DE LUZ CON ALAS"):
    """El nombre técnico se TECLEA; en la marca 0 las letras de `letras` (índices dentro de `largo`) se iluminan, saltan y se
    juntan en `corto` mientras el resto se desvanece. Marca 1: a la izquierda el boceto de la «niña hada» (línea punteada) se
    encoge y se convierte, a la derecha, en Navi como bola de luz con alas (con sus dos rótulos)."""
    base, Mg = _humo(w, h, alfa=.62)
    fL, fC, fr = fuente("d", 52), fuente("d", 150), fuente("d", 30)
    xs = []
    x = 0.0
    for ch in largo:                                        # posición de cada letra (con track)
        xs.append(x)
        x += M._ancho(ch, fL) + 6
    tw = x
    x0 = Mg + (w - tw) / 2
    yL = Mg + 120
    cw = [M._ancho(c, fC) + 10 for c in corto]
    cx0 = Mg + w / 2 - sum(cw) / 2

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", base.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        mk = list(marcas)
        t0 = mk[0] if mk else 1e9
        t1 = mk[1] if len(mk) > 1 else 1e9
        vis = int(max(0, dt - .2) * 22)
        u = _eo((dt - t0) / .8)
        sube = _eo((dt - t1) / .5)
        for i, ch in enumerate(largo[:vis]):
            if i in letras:
                j = list(letras).index(i)
                xa, ya = x0 + xs[i], yL
                xb, yb = cx0 + sum(cw[:j]), Mg + 270
                xx = xa + (xb - xa) * u
                yy = ya + (yb - ya) * u - 60 * math.sin(math.pi * u)
                f = fuente("d", int(52 + (150 - 52) * u))
                yy -= 150 * .6 * sube
                _txt(d, (xx, yy), ch if u < .5 else corto[j], f, _claro(AMARILLO, .2 * (1 - u)), "lm", 255, borde=3)
            else:
                _txt(d, (x0 + xs[i], yL), ch, fL, CREMA, "lm", 255 * (1 - .9 * u), borde=2)
        if vis < len(largo) and int(dt * 3) % 2 == 0:
            d.rectangle((x0 + (xs[vis] if vis < len(xs) else tw), yL - 26, x0 + (xs[vis] if vis < len(xs) else tw) + 18, yL + 26),
                        fill=CREMA + (200,))
        if sube > 0:                                        # boceto de niña hada -> bola de luz con alas
            ys = Mg + h - 150
            xa, xb = Mg + w * .28, Mg + w * .72
            k = _eo((dt - t1 - .6) / .9)
            ab = 255 * sube * (1 - .7 * k)
            S = 2.0                                         # boceto de niña hada (línea punteada), a escala
            px, py, r = xa, ys - 90, 22 * S
            for q in range(0, 360, 20):
                d.arc((px - r, py - r, px + r, py + r), q, q + 10, fill=CREMA + (int(ab),), width=4)
            d.line((xa - 40 * S, ys + 50, xa, ys - 90 + r, xa + 40 * S, ys + 50, xa - 40 * S, ys + 50), fill=CREMA + (int(ab),), width=4)
            for sx in (-1, 1):
                e0, e1 = sorted((xa + sx * 26 * S, xa + sx * 72 * S))
                d.ellipse((e0, ys - 56, e1, ys + 4), outline=CREMA + (int(ab),), width=3)
            _txt(d, (xa, ys + 92), quiso, fr, CREMA, "mm", ab, track=1, borde=2)
            if k > 0:
                xx = xa + (xb - xa) * k
                _navi(im, d, xx, ys - 40, dt, (150, 200, 255), 2.6, 255 * k)
                _txt(d, (xb, ys + 92), dio, fr, AMARILLO, "mm", 255 * _eo((dt - t1 - 1.4) / .4), track=1, borde=2)
        im = Image.alpha_composite(base, im)
        k_ = _reb(dt / .45)
        if k_ < .999:
            im = M.G._escala(im, k_)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


def fijar_colores(items, titulo="Los colores de Navi, en el código", remate="MISMO AMARILLO", w=1620, h=620):
    """La tabla REAL del código: `items` = [(png, NOMBRE, CATEGORÍA, (r, g, b))]. La marca k: Navi vuela hasta el objetivo k, se
    TIÑE de su color, salen los cuatro corchetes de fijar girando y debajo la categoría + «R G B». Marca len(items): los que
    comparten color (los dos amarillos: jefe y Keese) se unen con un «=» y sale `remate`."""
    n = len(items)
    base, Mg = _humo(w, h, alfa=.6)
    lado = min(190, int(w / n * .6))
    ims = [_icono(it[0], lado) for it in items]
    ft, fnm, fc, fr = fuente("d", 36), fuente("d", 32), fuente("d", 24), fuente("d", 48)

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", base.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .35)
        _txt(d, (Mg + w / 2, Mg + 44), titulo.upper(), ft, AMARILLO, "mm", a0, track=2)
        _filete(d, Mg + 160, Mg + w - 160, Mg + 80, a0)
        mk = list(marcas)
        cy = Mg + 260
        activo = max([k for k in range(n) if len(mk) > k and dt >= mk[k]], default=-1)
        for k, (p, nom, cat, rgb) in enumerate(items):
            cx = Mg + w * (k + .5) / n
            on = len(mk) > k and dt >= mk[k]
            t = dt - mk[k] if on else 0
            _pega(im, ims[k], cx, cy, (a0 / 255) * (1 if on else .45), _reb(t / .4) if on else .9)
            if on:
                ua = _eo(t / .35)
                r = lado * .62 + 10 * math.sin(t * 4)
                for q in range(4):                          # corchetes de fijar que giran
                    ang = t * 1.6 + q * math.pi / 2
                    bx, by = cx + r * math.cos(ang), cy + r * math.sin(ang)
                    d.line((bx, by, bx - 22 * math.cos(ang + .6), by - 22 * math.sin(ang + .6)), fill=tuple(rgb) + (int(240 * ua),), width=6)
                    d.line((bx, by, bx - 22 * math.cos(ang - .6), by - 22 * math.sin(ang - .6)), fill=tuple(rgb) + (int(240 * ua),), width=6)
                _txt(d, (cx, cy + lado * .62 + 40), nom.upper(), fnm, _claro(tuple(rgb), .35), "mm", 255 * ua, track=1, borde=2)
                _txt(d, (cx, cy + lado * .62 + 80), cat.upper(), fc, CREMA, "mm", 255 * ua, track=1)
                _txt(d, (cx, cy + lado * .62 + 112), "R %d  G %d  B %d" % tuple(rgb), fc, GRIS, "mm", 255 * ua, track=1)
        if activo >= 0:                                     # Navi revolotea encima del último fijado, con su color
            k = activo
            t = dt - mk[k]
            cx = Mg + w * (k + .5) / n
            px = Mg + w * (max(0, k - 1) + .5) / n if k else Mg + 60
            u = _eo(t / .6)
            _navi(im, d, px + (cx - px) * u, cy - lado * .75 - 30 * math.sin(math.pi * u) + 6 * math.sin(dt * 5), dt,
                  tuple(items[k][3]), 1.2, a0)
        if len(mk) > n and dt >= mk[n]:
            u = _eo((dt - mk[n]) / .5)
            am = [k for k, it in enumerate(items) if tuple(it[3]) == tuple(items[0][3])]
            if len(am) >= 2:
                xa, xb = Mg + w * (am[0] + .5) / n, Mg + w * (am[1] + .5) / n
                yy = cy - lado * .5 - 40
                d.line((xa, yy, xa + (xb - xa) * u, yy), fill=tuple(items[0][3]) + (230,), width=6)
                _txt(d, ((xa + xb) / 2, yy - 4), "=", fuente("d", 90), tuple(items[0][3]), "mm", 255 * u, borde=3)
            _txt(d, (Mg + w / 2, Mg + h - 44), remate, fr, tuple(items[0][3]), "mm", 255 * u, track=3, borde=3)
        im = Image.alpha_composite(base, im)
        k_ = _reb(dt / .45)
        if k_ < .999:
            im = M.G._escala(im, k_)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


def audicion(n=4, elegido=2, titulo="Audición a ciegas", rotulo="N64 · 1998", remate="NADIE LO VIO VENIR",
             w=1500, h=600, anos=("1998", "2026")):
    """Audición A CIEGAS: `n` casillas boca abajo («ACTOR ?») con su onda de voz que late. Marca 0: la `elegido` se enciende
    (palomita verde). Marca 1: TODAS se voltean (giro en X) y la elegida enseña `rotulo` en amarillo. Marca 2: abajo, dos ondas
    (1998 y 2026) que se acercan hasta encimarse = la misma voz; sale `remate`."""
    base, Mg = _humo(w, h, alfa=.62)
    ft, fa, fr, fy = fuente("d", 36), fuente("d", 34), fuente("d", 44), fuente("d", 26)
    cw, ch = min(280, int(w / n * .78)), 170

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", base.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .35)
        _txt(d, (Mg + w / 2, Mg + 44), titulo.upper(), ft, AMARILLO, "mm", a0, track=2)
        _filete(d, Mg + 160, Mg + w - 160, Mg + 80, a0)
        mk = list(marcas)
        t0 = mk[0] if mk else 1e9
        t1 = mk[1] if len(mk) > 1 else 1e9
        t2 = mk[2] if len(mk) > 2 else 1e9
        cy = Mg + 215
        for k in range(n):
            cx = Mg + w * (k + .5) / n
            sel = k == elegido and dt >= t0
            g = min(1.0, max(0.0, (dt - t1 - k * .12) / .45))  # 0..1 giro
            sx = abs(math.cos(math.pi * g))
            cara = g > .5
            col = AMARILLO if sel else CREMA
            ww = cw * max(.04, sx)
            d.rounded_rectangle((cx - ww / 2, cy - ch / 2, cx + ww / 2, cy + ch / 2), 18, fill=(10, 8, 20, 170),
                                outline=col + (int(a0 * (1 if sel else .6)),), width=5 if sel else 3)
            if sx > .3:
                if not cara:
                    _txt(d, (cx, cy - 40), "ACTOR ?", fa, col, "mm", a0 * sx, track=2)
                    for b in range(7):
                        amp = 6 + (18 * abs(math.sin(dt * 6 + b * 1.1 + k)) if sel else 8 * abs(math.sin(dt * 2 + b + k)))
                        x = cx - 60 + b * 20
                        d.rounded_rectangle((x, cy + 30 - amp, x + 9, cy + 30 + amp), 4, fill=col + (int(a0 * sx),))
                else:
                    if k == elegido:
                        _txt(d, (cx, cy), rotulo, fa, AMARILLO, "mm", 255 * sx, track=2, borde=2)
                    else:
                        _txt(d, (cx, cy), "NUEVO", fa, GRIS, "mm", 200 * sx, track=2)
            if sel and not cara:
                bx, by = cx + cw / 2 - 18, cy - ch / 2 + 18
                d.ellipse((bx - 20, by - 20, bx + 20, by + 20), fill=VERDE + (int(255 * _eo((dt - t0) / .3)),))
                d.line((bx - 9, by, bx - 2, by + 8, bx + 10, by - 8), fill=(255, 255, 255, 255), width=4)
        if dt >= t2:
            u = _eo((dt - t2) / 1.2)
            yy = Mg + h - 140
            sep = 70 * (1 - u)
            for j, (an, col) in enumerate(zip(anos, ((120, 200, 255), AMARILLO))):
                y = yy - sep + 2 * sep * j
                pts = []
                for i in range(90):
                    x = Mg + 200 + i * (w - 400) / 89
                    env = math.sin(math.pi * i / 89)
                    v = env * 34 * (math.sin(i * .55 + dt * 4) * .6 + math.sin(i * 1.7 + 1.3) * .4)
                    pts.append((x, y + v))
                d.line(pts, fill=col + (int(220 * min(1, (dt - t2) / .4)),), width=4)
                _txt(d, (Mg + 150, y), an, fy, col, "mm", 255 * min(1, (dt - t2) / .4), track=1, borde=2)
            if u > .9:
                _txt(d, (Mg + w / 2, Mg + h - 50), remate, fr, AMARILLO, "mm", 255 * _eo((dt - t2 - 1.1) / .4), track=3, borde=3)
        im = Image.alpha_composite(base, im)
        k_ = _reb(dt / .45)
        if k_ < .999:
            im = M.G._escala(im, k_)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


# ================================================================== zelda_pelicula (19-dic-2026, §R48)
SELLOS.update({"CUMPLIÓ": (70, 205, 95), "NO": (235, 55, 50), "EN EL AIRE": (250, 190, 40),
               "FIEL": (70, 205, 95), "CAMBIÓ": (250, 190, 40), "NUEVO": (80, 175, 255)})
_MESES = {"ENE": 1, "FEB": 2, "MAR": 3, "ABR": 4, "MAY": 5, "JUN": 6, "JUL": 7, "AGO": 8, "SEP": 9, "OCT": 10, "NOV": 11, "DIC": 12}


def calendario(fechas=(("26", "MAR", "2027"), ("7", "MAY", "2027"), ("30", "ABR", "2027")), nota="DÍA DEL NIÑO EN MÉXICO",
               titulo="Estreno en cines", w=1400, h=600):
    """Hojas de calendario que se ARRANCAN: la marca k trae la fecha k (la hoja cae desde arriba con rebote); la anterior se
    tacha con ✕ roja y se corre a la izquierda, chica y gris. La última se queda grande con un círculo amarillo dibujado a
    mano alrededor del día y `nota` debajo. Sin marcas: todas seguidas cada 1,2 s."""
    base, Mg = _humo(w, h, alfa=.6)
    ft, fd, fm, fa, fn_ = fuente("d", 36), fuente("d", 150), fuente("d", 52), fuente("d", 30), fuente("d", 34)

    def hoja(d, cx, cy, esc, f, a, tachada, circulo):
        ww, hh = 300 * esc, 330 * esc
        x0, y0 = cx - ww / 2, cy - hh / 2
        d.rounded_rectangle((x0, y0, x0 + ww, y0 + hh), int(22 * esc), fill=(245, 238, 220, int(a * .92)))
        d.rounded_rectangle((x0, y0, x0 + ww, y0 + 78 * esc), int(22 * esc), fill=(200, 40, 40, int(a)))
        d.rectangle((x0, y0 + 50 * esc, x0 + ww, y0 + 78 * esc), fill=(200, 40, 40, int(a)))
        for r in (.3, .7):                                   # argollas
            d.ellipse((x0 + ww * r - 9 * esc, y0 - 12 * esc, x0 + ww * r + 9 * esc, y0 + 12 * esc), fill=(60, 60, 70, int(a)))
        _txt(d, (cx, y0 + 40 * esc), f[1], fuente("d", int(46 * esc)), BLANCO, "mm", a, track=3)
        _txt(d, (cx, y0 + 190 * esc), f[0], fuente("d", int(150 * esc)), (40, 30, 30), "mm", a)
        _txt(d, (cx, y0 + 296 * esc), f[2], fuente("d", int(34 * esc)), (120, 100, 90), "mm", a, track=2)
        if tachada > 0:
            _cruz(d, cx, y0 + 190 * esc, 95 * esc * _eo(tachada), a, ancho=max(5, int(14 * esc)))
        if circulo > 0:                                      # círculo a mano: elipse que se va cerrando, algo torcida
            n = int(80 * _eo(circulo)) + 2
            pts = [(cx + 125 * esc * math.cos(-1.9 + 6.6 * i / 80) * (1 + .04 * math.sin(i * .3)),
                    y0 + 190 * esc + 92 * esc * math.sin(-1.9 + 6.6 * i / 80)) for i in range(n)]
            d.line(pts, fill=AMARILLO + (int(a),), width=max(4, int(9 * esc)))

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        _txt(d, (Mg + w / 2, Mg + 40), titulo.upper(), ft, AMARILLO, "mm", a0, track=2)
        _filete(d, Mg + 200, Mg + w - 200, Mg + 74, a0)
        mk = list(marcas) + [.3 + 1.2 * i for i in range(len(marcas), len(fechas))]
        n = len(fechas)
        for k, f in enumerate(fechas):
            u = (dt - mk[k]) / .45
            if u <= 0:
                continue
            sig = mk[k + 1] if k + 1 < n else 1e9
            v = _eo(min(1, max(0, (dt - sig) / .5)))         # 0 = al frente, 1 = ya se fue a un lado
            ultimo = k == n - 1
            cxf, cyf = Mg + w * .62, Mg + h * .56
            cxl, cyl = Mg + 140 + k * 190, Mg + h * .56
            cx, cy = cxf + (cxl - cxf) * v, cyf + (cyl - cyf) * v - (1 - _reb(min(1, u))) * 160
            esc = 1.15 - .62 * v
            tach = min(1, max(0, (dt - sig) / .35)) if not ultimo else 0
            circ = min(1, max(0, (dt - mk[k] - .7) / .8)) if ultimo else 0
            hoja(d, cx, cy, esc, f, 255 * _eo(min(1, u)) * (1 - .35 * v), tach, circ)
            if ultimo and circ >= 1 and nota:
                _txt(d, (cxf, Mg + h - 46), nota, fn_, AMARILLO, "mm", 255 * _eo((dt - mk[k] - 1.5) / .4), track=2, borde=3)
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn


def taquilla(items=(("Super Mario Bros.", "2023", 1360), ("Super Mario Galaxy", "2026", 1013)), incognita=("ZELDA", "2027"),
             titulo="Taquilla mundial (millones de dólares)", rupia=None, w=1500, h=640):
    """Barras de TAQUILLA que suben como el contador de rupias: la marca k levanta la barra k mientras su cifra rueda de 0
    a su valor; luego la barra de `incognita` sube hasta la altura de la mayor con un «?» que late y una línea punteada =
    la vara. `rupia` (PNG) gira encima de cada barra si se da."""
    base, Mg = _humo(w, h, alfa=.6)
    ft, fv, fn_, fq = fuente("d", 34), fuente("d", 54), fuente("d", 30), fuente("d", 120)
    todos = list(items) + [(incognita[0], incognita[1], None)]
    vmax = max(v for _, _, v in items)
    ico = Image.open(rupia).convert("RGBA") if rupia else None
    if ico:
        ico.thumbnail((54, 54))

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        _txt(d, (Mg + w / 2, Mg + 40), titulo.upper(), ft, AMARILLO, "mm", a0, track=2)
        _filete(d, Mg + 140, Mg + w - 140, Mg + 74, a0)
        mk = list(marcas) + [.4 + 1.4 * i for i in range(len(marcas), len(todos))]
        piso, techo = Mg + h - 110, Mg + 150
        bw = min(240, (w - 300) / len(todos) * .6)
        for k, (nom, ano, val) in enumerate(todos):
            u = (dt - mk[k]) / 1.1
            if u <= 0:
                continue
            cx = Mg + 150 + (w - 300) * (k + .5) / len(todos)
            alt = (piso - techo) * ((val if val else vmax) / vmax) * _eo(min(1, u))
            q = val is None
            col = (80, 175, 255) if q else (VERDE if k == 0 else (60, 180, 110))
            alfa = 255 * _eo(min(1, u * 3))
            if q:                                            # barra fantasma con puntos
                for yy in range(int(piso), int(piso - alt), -16):
                    d.rectangle((cx - bw / 2, yy - 8, cx + bw / 2, yy), fill=col + (int(alfa * .55),))
                lat = .75 + .25 * math.sin(dt * 5)
                _txt(d, (cx, piso - alt / 2), "?", fq, BLANCO, "mm", alfa * lat, borde=4)
                for x in range(int(Mg + 120), int(Mg + w - 120), 28):   # la vara: línea punteada a la altura de la mayor
                    d.line((x, techo, x + 14, techo), fill=AMARILLO + (int(alfa * .8),), width=3)
            else:
                d.rounded_rectangle((cx - bw / 2, piso - alt, cx + bw / 2, piso), 10, fill=col + (int(alfa * .9),))
                cifra = int(val * _eo(min(1, u)))
                _txt(d, (cx, piso - alt - 38), f"{cifra:,}".replace(",", " "), fv, BLANCO, "mm", alfa, borde=3)
                if ico and u >= 1:
                    g = abs(math.cos(dt * 3 + k))
                    r = ico.resize((max(2, int(ico.width * g)), ico.height))
                    im.alpha_composite(r, (int(cx - r.width / 2), int(piso - alt - 110)))
            _txt(d, (cx, piso + 32), nom, fn_, BLANCO if not q else (150, 205, 255), "mm", alfa, borde=2)
            _txt(d, (cx, piso + 66), ano, fn_, GRIS, "mm", alfa)
        d.line((Mg + 100, piso, Mg + w - 100, piso), fill=CREMA + (int(a0),), width=3)
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn


def lista_fans(items, activo=None, veredictos=None, titulo="Lo que piden los fans", w=1120):
    """Pergamino de PREGUNTAS de los fans con casillas vacías. Renglón `activo` = lupa: se ilumina, crece y los demás se
    apagan. `veredictos` = {i: "CUMPLIÓ"|"NO"|"EN EL AIRE"}: en la marca 0 el veredicto del renglón activo CAE en su casilla
    (mini sello con golpe); los ya contestados se ven con su marca chica desde el inicio."""
    veredictos = veredictos or {}
    filas = len(items)
    h = 130 + 76 * filas + 30
    base, Mg = _humo(w, h, alfa=.62)
    ft, fr, fs = fuente("d", 36), fuente("d", 34), fuente("d", 24)

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        _txt(d, (Mg + w / 2, Mg + 44), titulo.upper(), ft, AMARILLO, "mm", a0, track=2)
        _filete(d, Mg + 80, Mg + w - 80, Mg + 82, a0)
        t0 = marcas[0] if marcas else 1e9
        for k, t in enumerate(items):
            u = _eo((dt - .15 - k * .18) / .35)
            if u <= 0:
                continue
            y = Mg + 140 + k * 76
            act = k == activo
            alfa = 255 * u * (1 if act or activo is None else .45)
            if act:
                d.rounded_rectangle((Mg + 30, y - 32, Mg + w - 30, y + 32), 14, fill=(250, 196, 30, int(40 * u)),
                                    outline=AMARILLO + (int(200 * u),), width=3)
            bx = Mg + 80
            d.rounded_rectangle((bx - 22, y - 22, bx + 22, y + 22), 6, outline=CREMA + (int(alfa),), width=4)
            v = veredictos.get(k)
            if v:
                col = SELLOS.get(v, BLANCO)
                ya = not act
                g = 1.0 if ya else _eo((dt - t0) / .3)
                if g > 0:
                    k_ = 1 if ya else (1.8 - .8 * g)
                    if v == "CUMPLIÓ":
                        d.line([(bx - 14 * k_, y), (bx - 3 * k_, y + 12 * k_), (bx + 18 * k_, y - 16 * k_)],
                               fill=col + (int(255 * g),), width=7)
                    elif v == "NO":
                        _cruz(d, bx, y, 15 * k_, 255 * g, ancho=7)
                    else:
                        _txt(d, (bx, y), "?", fr, col, "mm", 255 * g)
                    if act and g >= 1:
                        _txt(d, (Mg + w - 60, y), v, fuente("d", 30), col, "rm", 255 * _eo((dt - t0 - .3) / .3), borde=2)
            _txt(d, (bx + 46, y), t, fr, BLANCO if act else CREMA, "lm", alfa)
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn


def tira_cine(intentos, final=("2027", "LA PELÍCULA", "SÍ"), titulo="40 años de intentos", w=1640, h=560):
    """Tira de PELÍCULA que corre de derecha a izquierda (perforaciones arriba y abajo): cada fotograma es un intento con su
    año, qué fue y un rótulo; en la marca k el fotograma k llega al centro y le cae su sello rojo (NO / BROMA / FALSO…).
    El último fotograma (`final`) se ilumina en verde con su sello. intentos = [(año, texto, sello), …]."""
    todos = list(intentos) + [final]
    base, Mg = _humo(w, h, alfa=.58)
    ft, fa, fx, fs = fuente("d", 34), fuente("d", 62), fuente("d", 28), fuente("d", 40)
    fw, fh, paso = 330, 250, 380

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        _txt(d, (Mg + w / 2, Mg + 38), titulo.upper(), ft, AMARILLO, "mm", a0, track=2)
        mk = list(marcas) + [.5 + 1.3 * i for i in range(len(marcas), len(todos))]
        # posición de la tira: el fotograma k al centro entre su marca y la siguiente
        pos = sum(_eo(min(1, max(0, (dt - mk[k] + .45) / .45))) for k in range(1, len(todos)))
        cy = Mg + h / 2 + 20
        x0 = Mg + w / 2 - pos * paso
        y1, y2 = cy - fh / 2 - 36, cy + fh / 2 + 36
        d.rectangle((Mg, y1, Mg + w, y2), fill=(14, 12, 18, int(a0 * .85)))
        off = (x0 % 40)
        for x in range(int(Mg - 40 + off), int(Mg + w), 40):        # perforaciones
            for yy in (y1 + 10, y2 - 26):
                d.rounded_rectangle((x, yy, x + 20, yy + 16), 3, fill=(225, 215, 190, int(a0 * .8)))
        for k, (ano, txt, sel) in enumerate(todos):
            cx = x0 + k * paso
            if cx < Mg - fw or cx > Mg + w + fw:
                continue
            ult = k == len(todos) - 1
            lleg = dt >= mk[k]
            col = (70, 205, 95) if ult else (235, 55, 50)
            d.rectangle((cx - fw / 2, cy - fh / 2, cx + fw / 2, cy + fh / 2),
                        fill=(40, 60, 40, 220) if (ult and lleg) else (34, 30, 40, 220),
                        outline=(CREMA if not lleg else col) + (int(a0),), width=3)
            _txt(d, (cx, cy - 60), ano, fa, AMARILLO, "mm", a0, borde=2)
            for j, ln in enumerate(M._partir(txt, fx, fw - 40)[:3]):
                _txt(d, (cx, cy + 6 + j * 32), ln, fx, BLANCO, "mm", a0)
            if lleg:
                g = _eo((dt - mk[k] - .15) / .25)
                k_ = 1.8 - .8 * g
                fsz = fuente("d", int(40 * k_))
                if g > 0:
                    _txt(d, (cx + fw * .22, cy + fh / 2 - 34), sel, fsz, col, "mm", 255 * g, track=3, borde=3)
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn


# ================================================================== zelda_pelicula, parte del Direct (22-dic-2026, §R48)
def _foto(ruta, w, h, foco=(.5, .5, 1.0), gris=False):
    """Recorte w×h de una foto centrado en `foco` = (cx, cy, zoom) relativos (zoom 1 = llena el cuadro)."""
    from PIL import ImageOps
    im = ImageOps.exif_transpose(Image.open(ruta)).convert("RGB")
    cx, cy, z = foco
    esc = max(w / im.width, h / im.height) * z
    im = im.resize((max(w, int(im.width * esc)), max(h, int(im.height * esc))), Image.LANCZOS)
    x0 = int(min(max(0, cx * im.width - w / 2), im.width - w))
    y0 = int(min(max(0, cy * im.height - h / 2), im.height - h))
    im = im.crop((x0, y0, x0 + w, y0 + h))
    if gris:
        im = ImageEnhance.Color(im).enhance(0.0)
    return im.convert("RGBA")


def comparador(ruta, etiqueta="EN EL TRÁILER", nota="ASÍ EN EL JUEGO", veredicto="FIEL", sub=None, w=820, foco=(.5, .5, 1.0),
               lado="izq"):
    """Fotograma del TRÁILER en marco de cine (borde crema, pestaña `etiqueta`) que entra deslizándose con rebote desde su
    `lado`; en la marca 0 se dibuja una flecha curva que sale del marco hacia el centro de la pantalla con `nota` (= el clip
    del juego que corre de fondo); en la marca 1 (o 0,9 s después) le cae el sello `veredicto` en la esquina con golpe."""
    h = int(w * 9 / 16)
    P = 60
    foto = _foto(ruta, w, h, foco)
    col = SELLOS.get(veredicto.upper(), BLANCO)
    W, H = w + 2 * P + 640, h + 2 * P + 170
    fe, fn_, fs = fuente("d", 30), fuente("d", 36), fuente("d", 54 if len(veredicto) <= 6 else 40)
    der = lado == "der"
    fx0 = (W - w - P) if der else P                           # x del marco dentro del lienzo

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        u = min(1, dt / .5)
        dx = int((1 - _reb(u)) * (W * .55) * (1 if der else -1))
        a = 255 * _eo(u)
        x0, y0 = fx0 + dx, P + 40
        sombra = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
        ImageDraw.Draw(sombra).rectangle((20, 20, w + 20, h + 20), fill=(0, 0, 0, int(a * .55)))
        im.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(12)), (x0 - 12, y0 - 6))
        d.rectangle((x0 - 10, y0 - 10, x0 + w + 10, y0 + h + 10), fill=CREMA + (int(a),))
        fo = foto.copy()
        fo.putalpha(int(a))
        im.alpha_composite(fo, (x0, y0))
        tw = M._ancho(etiqueta, fe) + 40
        d.rectangle((x0 - 10, y0 - 52, x0 - 10 + tw, y0 - 10), fill=(20, 18, 24, int(a * .92)))
        _txt(d, (x0 + 10, y0 - 31), etiqueta, fe, AMARILLO, "lm", a, track=2)
        m0 = marcas[0] if marcas else 1.0
        g = _eo((dt - m0) / .6)
        if g > 0:                                              # flecha curva hacia el clip del fondo
            sx = x0 + (0 if der else w) + (-14 if der else 14)
            sy = y0 + h * .55
            ex = sx + (-260 if der else 260)
            ey = y0 + h + 70
            pts = []
            for i in range(int(40 * g) + 1):
                t = i / 40
                bx = (1 - t) ** 2 * sx + 2 * (1 - t) * t * (ex + (-40 if der else 40)) + t * t * ex
                by = (1 - t) ** 2 * sy + 2 * (1 - t) * t * (sy - 10) + t * t * ey
                pts.append((bx, by))
            if len(pts) > 1:
                d.line(pts, fill=AMARILLO + (255,), width=7)
            if g >= 1:
                _txt(d, (ex, ey + 34), nota, fn_, BLANCO, "mm",
                     255 * _eo((dt - m0 - .6) / .3), track=2, borde=4)
        m1 = marcas[1] if len(marcas) > 1 else m0 + .9
        s = (dt - m1) / .3
        if s > 0:                                              # sello con golpe en la esquina
            k = 1.7 - .7 * _eo(min(1, s)) if s < 1 else 1.0
            sw = int((M._ancho(veredicto.upper(), fs) + 70) * k)
            sh = int(96 * k)
            ti = Image.new("RGBA", (sw + 20, sh + 20), (0, 0, 0, 0))
            td = ImageDraw.Draw(ti)
            td.rounded_rectangle((10, 10, 10 + sw, 10 + sh), int(16 * k), fill=(10, 10, 14, 170), outline=col + (255,),
                                 width=max(4, int(8 * k)))
            _txt(td, (10 + sw / 2, 10 + sh / 2), veredicto.upper(), fuente("d", int(fs.size * k)), col, "mm", 255, track=3)
            ti = ti.rotate(-8, resample=Image.BICUBIC, expand=True)
            cx, cy = (x0 + 60 if der else x0 + w - 60), (y0 + h - 30 if der else y0 + 20)
            im.alpha_composite(ti, (int(cx - ti.width / 2), int(cy - ti.height / 2)))
            if sub and s >= 1:
                fsub = fuente("d", 34)
                g2 = _eo((dt - m1 - .3) / .3)
                yy = cy + (62 if not der else -64)
                sw2 = M._ancho(sub, fsub) + 36
                d.rounded_rectangle((cx - sw2 / 2, yy - 24, cx + sw2 / 2, yy + 24), 10, fill=(10, 10, 14, int(200 * g2)))
                _txt(d, (cx, yy), sub, fsub, col, "mm", 255 * g2, borde=2)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .4))
    return fn


def trifuerza_tres(personajes, titulo="La Trifuerza de la película", w=1500, h=900):
    """La TRIFUERZA se arma con los tres personajes: personajes = [(ruta, foco, virtud, nombre, pos)] con pos en
    "izq" | "arriba" | "der" (triángulo de abajo-izquierda, de arriba, de abajo-derecha). En la marca k el triángulo k entra
    girando desde fuera y encaja con destello; dentro, la cara del personaje en un medallón y debajo VIRTUD · NOMBRE.
    Con los tres puestos, la Trifuerza late en dorado."""
    base, Mg = _humo(w, h, alfa=.6)
    ft, fv, fnm = fuente("d", 36), fuente("d", 40), fuente("d", 36)
    L = 380                                                  # lado de cada triángulo
    alt = L * math.sqrt(3) / 2
    cx0, cy0 = Mg + w / 2, Mg + 120 + 2 * alt                 # base de la Trifuerza
    centros = {"arriba": (cx0, cy0 - 2 * alt + alt * 2 / 3), "izq": (cx0 - L / 2, cy0 - alt / 3),
               "der": (cx0 + L / 2, cy0 - alt / 3)}
    R = 96
    caras = []
    for ruta, foco, virtud, nombre, pos in personajes:
        c = _foto(ruta, 2 * R, 2 * R, foco)
        mk = Image.new("L", (2 * R, 2 * R), 0)
        ImageDraw.Draw(mk).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=255)
        c.putalpha(mk)
        caras.append((c, virtud, nombre, pos))
    ORO = (250, 200, 60)

    def tri(cx, cy, esc, giro):
        pts = []
        for ang in (-90, 30, 150):
            a = math.radians(ang + giro)
            pts.append((cx + L / math.sqrt(3) * esc * math.cos(a), cy + L / math.sqrt(3) * esc * math.sin(a)))
        return pts

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        _txt(d, (Mg + w / 2, Mg + 42), titulo.upper(), ft, AMARILLO, "mm", a0, track=2)
        _filete(d, Mg + 220, Mg + w - 220, Mg + 76, a0)
        mk = list(marcas) + [.4 + 1.3 * i for i in range(len(marcas), len(caras))]
        todos = dt >= mk[-1] + .6 if len(mk) >= len(caras) else False
        lat = (.5 + .5 * math.sin((dt - mk[-1]) * 4)) if todos else 0
        for k, (cara, virtud, nombre, pos) in enumerate(caras):
            u = (dt - mk[k]) / .55
            if u <= 0:
                for p in [tri(*centros[pos], 1.0, 0)]:            # hueco punteado donde va a caer
                    d.polygon(p, outline=CREMA + (int(a0 * .35),))
                continue
            e = _eo(min(1, u))
            cx, cy = centros[pos]
            ox = {"izq": -520, "der": 520, "arriba": 0}[pos] * (1 - e)
            oy = {"izq": 60, "der": 60, "arriba": -380}[pos] * (1 - e)
            giro = (1 - e) * (-120 if pos == "izq" else 120)
            brillo = int(60 * lat)
            col = (min(255, ORO[0] + brillo), min(255, ORO[1] + brillo), min(255, ORO[2] + brillo))
            d.polygon(tri(cx + ox, cy + oy, 1.0, giro), fill=col + (int(235 * e),), outline=(255, 240, 180, int(255 * e)))
            if u >= 1:
                fl = max(0, 1 - (dt - mk[k] - .55) / .35)           # destello al encajar
                if fl > 0:
                    d.polygon(tri(cx, cy, 1.0 + .25 * (1 - fl), 0), outline=(255, 255, 230, int(255 * fl)))
                g = _eo((dt - mk[k] - .5) / .4)
                c = cara.copy()
                c.putalpha(c.getchannel("A").point(lambda v: int(v * g)))
                yy = cy + 26
                d.ellipse((cx - R - 6, yy - R - 6, cx + R + 6, yy + R + 6), fill=(40, 30, 10, int(230 * g)))
                im.alpha_composite(c, (int(cx - R), int(yy - R)))
                tx = cx + {"izq": -L * .62, "der": L * .62, "arriba": 0}[pos]
                ty = cy + {"izq": 190, "der": 190, "arriba": -alt * .62}[pos]
                anc = {"izq": "rm", "der": "lm", "arriba": "mm"}[pos]
                if pos == "arriba":
                    tx += L * .95
                    anc = "lm"
                    ty = cy
                _txt(d, (tx, ty - 20), virtud.upper(), fv, AMARILLO, anc, 255 * g, track=3, borde=3)
                _txt(d, (tx, ty + 20), nombre, fnm, BLANCO, anc, 255 * g, borde=3)
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn


def reparto(cartas, titulo="Reparto nuevo", w=1640, h=640):
    """CARTAS del reparto que se VOLTEAN: cartas = [(ruta, foco, actor, papel, extra, memoria)]. Boca abajo muestran el dorso
    (rombo de la Trifuerza); en la marca k la carta k gira (escala X 1→0→1), se ve la foto y abajo ACTOR / como PAPEL /
    `extra`. `memoria`=True: foto en gris, filete fino y `extra` (p. ej. «1947 – 2026») en crema, sin color ni golpe."""
    base, Mg = _humo(w, h, alfa=.6)
    ft, fa, fp, fx = fuente("d", 36), fuente("d", 32), fuente("d", 28), fuente("d", 24)
    n = len(cartas)
    cw, chh = 300, 400
    fotos = [_foto(r, cw - 24, 260, fo, gris=mem) for r, fo, _, _, _, mem in cartas]
    dorso = Image.new("RGBA", (cw, chh), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dorso)
    dd.rounded_rectangle((0, 0, cw - 1, chh - 1), 18, fill=(28, 40, 70, 245), outline=(250, 200, 60, 255), width=5)
    for r in (110, 80):
        dd.polygon([(cw / 2, chh / 2 - r), (cw / 2 + r * .9, chh / 2 + r * .6), (cw / 2 - r * .9, chh / 2 + r * .6)],
                   outline=(250, 200, 60, 220))
    dd.polygon([(cw / 2, chh / 2 - 60), (cw / 2 + 52, chh / 2 + 30), (cw / 2 - 52, chh / 2 + 30)], fill=(250, 200, 60, 230))

    def cara(k):
        r, fo, actor, papel, extra, mem = cartas[k]
        c = Image.new("RGBA", (cw, chh), (0, 0, 0, 0))
        cd = ImageDraw.Draw(c)
        borde = (225, 220, 205, 255) if mem else (250, 200, 60, 255)
        cd.rounded_rectangle((0, 0, cw - 1, chh - 1), 18, fill=(18, 18, 24, 245), outline=borde, width=3 if mem else 5)
        c.alpha_composite(fotos[k], (12, 12))
        _txt(cd, (cw / 2, 300), actor, fa if M._ancho(actor, fa) < cw - 20 else fp, BLANCO, "mm", 255, borde=2)
        _txt(cd, (cw / 2, 338), "como " + papel, fp, CREMA if mem else AMARILLO, "mm", 255)
        if extra:
            _txt(cd, (cw / 2, 374), extra, fx, CREMA if mem else GRIS, "mm", 255)
        return c
    caras = [cara(k) for k in range(n)]

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        _txt(d, (Mg + w / 2, Mg + 40), titulo.upper(), ft, AMARILLO, "mm", a0, track=2)
        _filete(d, Mg + 260, Mg + w - 260, Mg + 74, a0)
        mk = list(marcas) + [.5 + 1.1 * i for i in range(len(marcas), n)]
        paso = (w - 120) / n
        for k in range(n):
            cx = Mg + 60 + paso * (k + .5)
            cy = Mg + 110 + chh / 2
            ent = _eo((dt - .1 - k * .12) / .35)
            if ent <= 0:
                continue
            u = (dt - mk[k]) / .5
            if u <= 0:
                img, sx = dorso, 1.0
            elif u < 1:
                sx = abs(math.cos(math.pi * u))
                img = dorso if u < .5 else caras[k]
            else:
                img, sx = caras[k], 1.0
            mem = cartas[k][5]
            lift = 0 if mem else (-18 * math.sin(math.pi * min(1, max(0, u))) if 0 < u < 1 else 0)
            ww = max(2, int(cw * sx))
            r = img.resize((ww, chh), Image.BICUBIC)
            r.putalpha(r.getchannel("A").point(lambda v: int(v * ent)))
            im.alpha_composite(r, (int(cx - ww / 2), int(cy - chh / 2 + lift + (1 - ent) * 60)))
        return _bgra(im, min(_eo(dt / .25), (dur - dt) / .4))
    return fn
