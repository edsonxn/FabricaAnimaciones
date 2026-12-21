# -*- coding: utf-8 -*-
"""Motion graphics de SNAP THEORY (§C14, NFL en inglés): pizarra HOLOGRAMA cian (ofensiva, O) + naranja (defensa, X, rutas)
sobre placas casi negras con borde de luz; letra Bahnschrift Bold Condensed (marcador de transmisión). SIN logos de la NFL ni
de equipos: solo colores y números. Cada pieza devuelve fn(dt, dur, marcas) -> BGRA a cuadro entero (x=.5, y=.5 en efectos.py);
`marcas` = tiempos relativos de palabras de la voz (anclas de secuencia_fx). Nacido en nfl_philly_special (20-dic-2026).
Piezas (todas nuevas en la fábrica):
  marcador     barra de transmisión (equipos, puntos, cuarto, reloj, down & distance); el marcador cambia en una marca
  fecha        portada de partido: evento, fecha y estadio que se escriben con barrido de luz
  tarjeta      tarjeta de jugador: número gigante de holograma + nombre + posición + dato (sin foto: §C14)
  dialogo      transcripción de banda con onda de audio: cada renglón entra con su marca y se escribe
  opciones     lecturas del jugador (1-2-3 RUN tachadas, 4 PASS encendida) una por marca
  arbol        genealogía de una jugada: nodos sobre una ruta naranja que se dibuja, uno por marca
  suma         ecuación de números de jersey que se suman a un total (anillo 127 = 30 + 88 + 9)
  contador     número grande que cuenta con su unidad                  rotulo   cintillo inferior (lower third)
  cuenta_linea fichas de jugadores en la línea que se cuentan (1…6 de 7) con la que falta en naranja
  claves       lista de claves numeradas que entran con su marca     boton    botón de suscribirse con el lema
  sello        estampa que cae (ILLEGAL?, TOUCHDOWN, RECORD)
"""
import math

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
CIAN = (41, 211, 255)
NARANJA = (255, 122, 26)
BLANCO = (245, 248, 252)
GRIS = (170, 186, 200)
FONDO = (6, 12, 20)
VERDE_PHI = (0, 76, 84)          # verde medianoche
NAVY_NE = (0, 34, 68)
FUENTE = "C:/Windows/Fonts/bahnschrift.ttf"
_CACHE = {}


def fuente(px, estilo="Bold Condensed"):
    k = (px, estilo)
    if k not in _CACHE:
        f = ImageFont.truetype(FUENTE, px)
        try:
            f.set_variation_by_name(estilo)
        except Exception:
            pass
        _CACHE[k] = f
    return _CACHE[k]


def clamp(x, a=0., b=1.):
    return a if x < a else b if x > b else x


def suave(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def env(t, dur, ent=.35, sal=.3):
    return suave(t / ent) * suave((dur - t) / sal)


def lienzo():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def bgra(im):
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGBA2BGRA)


def _m(marcas, i, por_defecto):
    return marcas[i] if marcas and i < len(marcas) else por_defecto


def texto(s, px, color=BLANCO, estilo="Bold Condensed", contorno=0):
    f = fuente(px, estilo)
    x0, y0, x1, y1 = f.getbbox(s)
    pad = 4 + contorno
    im = Image.new("RGBA", (x1 - x0 + 2 * pad, y1 - y0 + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((pad - x0, pad - y0), s, font=f, fill=color + (255,), stroke_width=contorno, stroke_fill=(0, 0, 0, 255))
    return im


def brillo(pieza, color=CIAN, r=10, k=.85):
    """halo de luz del color dado detrás de la pieza (efecto holograma)."""
    a = pieza.split()[3].filter(ImageFilter.GaussianBlur(r))
    g = Image.new("RGBA", (pieza.width + 4 * r, pieza.height + 4 * r), (0, 0, 0, 0))
    capa = Image.new("RGBA", pieza.size, color + (0,))
    capa.putalpha(a.point(lambda v: int(v * k)))
    g.alpha_composite(capa, (2 * r, 2 * r))
    g.alpha_composite(pieza, (2 * r, 2 * r))
    return g


def placa(w, h, borde=CIAN, alfa=228, radio=14, grueso=3):
    """placa opaca casi negra con borde de luz (§R72: todo se lee sobre cualquier fondo)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radio, fill=FONDO + (alfa,))
    # rejilla tenue de pizarra
    for x in range(0, w, 28):
        d.line((x, 0, x, h), fill=borde + (7,))
    d.rounded_rectangle((0, 0, w - 1, h - 1), radio, outline=borde + (255,), width=grueso)
    return brillo(im, borde, 8, .55)


def pon(base, pieza, x, y, a=1.0, centro=True):
    if a <= .003 or pieza is None:
        return
    if a < .999:
        p = pieza.copy()
        p.putalpha(p.split()[3].point(lambda v: int(v * a)))
    else:
        p = pieza
    if centro:
        x, y = x - p.width / 2, y - p.height / 2
    base.alpha_composite(p, (int(round(x)), int(round(y))))


def escala(p, k):
    if abs(k - 1) < .002:
        return p
    return p.resize((max(1, int(p.width * k)), max(1, int(p.height * k))), Image.LANCZOS)


def barrido(pieza, f, color=CIAN):
    """revela la pieza de izquierda a derecha con una línea de luz en el borde (f 0→1)."""
    f = clamp(f)
    if f >= .999:
        return pieza
    w = int(pieza.width * f)
    out = Image.new("RGBA", pieza.size, (0, 0, 0, 0))
    if w > 0:
        out.alpha_composite(pieza.crop((0, 0, w, pieza.height)), (0, 0))
        d = ImageDraw.Draw(out)
        d.rectangle((max(0, w - 3), 0, w, pieza.height), fill=color + (255,))
    return out


# ------------------------------------------------------------------------------------------------------------------ marcador
def marcador(eq1, p1, eq2, p2, cuarto, reloj, down, p1_nuevo=None, col1=VERDE_PHI, col2=NAVY_NE, y=.89):
    """barra de transmisión abajo al centro. Con p1_nuevo, el puntaje de eq1 voltea (flip) en la marca 0 y brilla."""
    hgt = 86

    def bloque(eq, p, col):
        b = Image.new("RGBA", (250, hgt), col + (245,))
        d = ImageDraw.Draw(b)
        d.rectangle((0, hgt - 6, 250, hgt), fill=BLANCO + (255,))
        t = texto(eq, 52)
        b.alpha_composite(t, (18, (hgt - t.height) // 2 - 2))
        return b

    b1, b2 = bloque(eq1, p1, col1), bloque(eq2, p2, col2)
    info = texto(f"{cuarto}   {reloj}", 46, GRIS)
    dn = texto(down, 46, NARANJA)
    ancho = 250 * 2 + 120 * 2 + info.width + dn.width + 110
    x0 = (W - ancho) // 2

    def num(v, color=BLANCO):
        return texto(str(v), 64, color)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .45, .4)
        sube = (1 - suave(dt / .45)) * 60
        yy = H * y - hgt / 2 + sube
        base = Image.new("RGBA", (ancho, hgt), FONDO + (235,))
        d = ImageDraw.Draw(base)
        d.rectangle((0, 0, ancho - 1, hgt - 1), outline=CIAN + (255,), width=2)
        base.alpha_composite(b1, (0, 0))
        # puntaje eq1 (con flip)
        t_flip = _m(marcas, 0, None)
        v1 = p1
        k_flip = 1.0
        if p1_nuevo is not None and t_flip is not None and dt >= t_flip:
            u = clamp((dt - t_flip) / .5)
            k_flip = abs(math.cos(u * math.pi))
            v1 = p1 if u < .5 else p1_nuevo
        n1 = num(v1, NARANJA if (p1_nuevo is not None and v1 == p1_nuevo) else BLANCO)
        n1 = n1.resize((n1.width, max(1, int(n1.height * k_flip))))
        base.alpha_composite(n1, (250 + (120 - n1.width) // 2, (hgt - n1.height) // 2))
        base.alpha_composite(b2, (370, 0))
        n2 = num(p2)
        base.alpha_composite(n2, (620 + (120 - n2.width) // 2, (hgt - n2.height) // 2))
        base.alpha_composite(info, (760, (hgt - info.height) // 2))
        d.line((760 + info.width + 30, 14, 760 + info.width + 30, hgt - 14), fill=CIAN + (200,), width=2)
        base.alpha_composite(dn, (760 + info.width + 60, (hgt - dn.height) // 2))
        pon(im, brillo(base, CIAN, 8, .45), x0 - 16, yy - 16, a, centro=False)
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------------------------ fecha
def fecha(lineas, y=.5):
    """portada de partido: renglones (texto, px, color) que se revelan con barrido de luz, uno tras otro."""
    piezas = [brillo(texto(t, px, c), c if c != BLANCO else CIAN, 10, .5) for t, px, c in lineas]
    ancho = max(p.width for p in piezas) + 120
    alto = sum(p.height for p in piezas) + 70
    fondo = placa(ancho, alto)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .45)
        pon(im, fondo, W / 2, H * y, a * .96)
        yy = H * y - alto / 2 + 35
        for i, p in enumerate(piezas):
            f = (dt - .25 - .35 * i) / .55
            pon(im, barrido(p, f), W / 2, yy + p.height / 2, a)
            yy += p.height
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------------------------ tarjeta
def tarjeta(numero, nombre, posicion, dato=None, color=CIAN, equipo="PHI", x=.80, y=.40):
    """tarjeta de jugador: número de jersey gigante en holograma que se arma con líneas de barrido, nombre, posición y dato."""
    w, h = 440, 520
    base = placa(w, h, color)
    num = brillo(texto(str(numero), 260, color), color, 16, .9)
    nom = texto(nombre.upper(), 54)
    pos = texto(f"{equipo} · {posicion}", 36, GRIS, "SemiBold Condensed")
    dat = texto(dato, 34, NARANJA if color == CIAN else CIAN, "SemiBold Condensed") if dato else None

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .35)
        cx, cy = W * x + (1 - suave(dt / .4)) * 140, H * y
        pon(im, base, cx, cy, a)
        # número que se arma por renglones (escáner)
        f = suave((dt - .15) / .6)
        n = num.crop((0, 0, num.width, max(1, int(num.height * f))))
        pon(im, n, cx - num.width / 2, cy - h / 2 + 10, a, centro=False)
        ty = cy + 70
        pon(im, nom, cx, ty, a * suave((dt - .45) / .3))
        pon(im, pos, cx, ty + 58, a * suave((dt - .55) / .3))
        if dat:
            pon(im, dat, cx, ty + 112, a * suave((dt - .7) / .3))
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------------------------ dialogo
def dialogo(renglones, y=.70):
    """transcripción de banda: [(quien, frase, color)]; cada renglón entra con su marca, se escribe letra a letra y una onda de
    audio late mientras se escribe."""
    ancho = 1280
    filas = []
    for quien, frase, col in renglones:
        filas.append((texto(quien.upper(), 48, col), frase, col))
    alto = 90 + 110 * len(filas)
    fondo = placa(ancho, alto)
    f_frase = 64

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        cy = H * y
        pon(im, fondo, W / 2, cy, a)
        x0 = W / 2 - ancho / 2 + 50
        yy = cy - alto / 2 + 45
        for i, (q, frase, col) in enumerate(filas):
            t0 = _m(marcas, i, .3 + 1.6 * i)
            u = dt - t0
            if u < 0:
                break
            pon(im, q, x0, yy, a, centro=False)
            n = int(len(frase) * clamp(u / max(.6, len(frase) * .045)))
            if n > 0:
                pon(im, texto(frase[:n], f_frase), x0 + 250, yy - 8, a, centro=False)
            # onda
            d = ImageDraw.Draw(im)
            escribiendo = n < len(frase)
            for k in range(14):
                amp = (8 + 22 * abs(math.sin(dt * 9 + k * 1.3))) if escribiendo else 4
                xx = x0 + 1030 + k * 12
                d.line((xx, yy + 26 - amp, xx, yy + 26 + amp), fill=col + (int(230 * a),), width=5)
            yy += 110
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------------------------ opciones
def opciones(items, y=.42, x=.24):
    """lecturas: [(texto, ok)] una por marca; las ok=False se tachan en naranja, la ok=True se enciende en cian con palomita."""
    ancho, fila = 520, 104
    alto = 60 + fila * len(items)
    fondo = placa(ancho, alto)
    tit = texto("BURTON'S READS", 60, CIAN, contorno=3)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        cx, cy = W * x, H * y
        pon(im, fondo, cx, cy, a)
        pon(im, tit, cx, cy - alto / 2 - 44, a)
        yy = cy - alto / 2 + 30
        for i, (s, ok) in enumerate(items):
            t0 = _m(marcas, i, .3 + .9 * i)
            u = dt - t0
            if u < 0:
                break
            col = CIAN if ok else BLANCO
            p = texto(f"{i + 1}.  {s}", 66, col)
            if ok:
                p = brillo(p, CIAN, 12, .9 * suave(u / .4))
            pon(im, p, cx - ancho / 2 + 40, yy, a * suave(u / .25), centro=False)
            d = ImageDraw.Draw(im)
            if not ok and u > .35:
                f = suave((u - .35) / .3)
                x1 = cx - ancho / 2 + 40
                d.line((x1, yy + 46, x1 + (p.width + 10) * f, yy + 46), fill=NARANJA + (int(255 * a),), width=9)
            if ok and u > .3:
                f = suave((u - .3) / .35)
                bx, by = cx + ancho / 2 - 90, yy + 40
                pts = [(bx, by), (bx + 18, by + 22), (bx + 58, by - 26)]
                seg = pts[:2] if f < .4 else pts
                d.line(seg, fill=CIAN + (int(255 * a),), width=12, joint="curve")
            yy += fila
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------------------------ arbol
def arbol(nodos, y=.52, k=1.0, solo_arriba=False):
    """(k = escala de las tarjetas; solo_arriba = todas sobre la ruta, para bajarla al pie del cuadro y dejar libre el 3D)
    genealogía de una jugada: nodos [(año, lugar, apodo)] sobre una ruta naranja que se dibuja de izquierda a derecha; cada
    nodo se enciende con su marca. El último es el destino (cian, más grande)."""
    kc = k
    n = len(nodos)
    xs = [W * (.1 + .8 * i / max(1, n - 1)) for i in range(n)]
    cartas = []
    for i, (anio, lugar, apodo) in enumerate(nodos):
        fin = i == n - 1
        col = CIAN if fin else NARANJA
        t1, t2, t3 = texto(anio, 68, col), texto(lugar.upper(), 42), texto(f"\u201c{apodo}\u201d", 40, GRIS, "SemiBold Condensed")
        w = max(t1.width, t2.width, t3.width) + 40
        c = placa(w, t1.height + t2.height + t3.height + 40, col)
        c.alpha_composite(t1, ((c.width - t1.width) // 2, 22))
        c.alpha_composite(t2, ((c.width - t2.width) // 2, 22 + t1.height + 2))
        c.alpha_composite(t3, ((c.width - t3.width) // 2, 22 + t1.height + t2.height + 6))
        cartas.append(c)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        d = ImageDraw.Draw(im)
        cy = H * y
        ult = max([i for i in range(n) if dt >= _m(marcas, i, .3 + 1.2 * i)] or [-1])
        # ruta hasta el último nodo activo (+ avance hacia el siguiente)
        if ult >= 0:
            xf = xs[ult]
            if ult + 1 < n:
                t_sig = _m(marcas, ult + 1, .3 + 1.2 * (ult + 1))
                t_act = _m(marcas, ult, .3 + 1.2 * ult)
                xf = xs[ult] + (xs[ult + 1] - xs[ult]) * .35 * suave((dt - t_act) / max(.5, t_sig - t_act))
            for k in range(int(xs[0]), int(xf), 26):
                d.line((k, cy, min(k + 14, xf), cy), fill=NARANJA + (int(240 * a),), width=7)
        for i, c in enumerate(cartas):
            t0 = _m(marcas, i, .3 + 1.2 * i)
            u = dt - t0
            if u < 0:
                continue
            r = 18 if i < n - 1 else 26
            col = CIAN if i == n - 1 else NARANJA
            d.ellipse((xs[i] - r, cy - r, xs[i] + r, cy + r), fill=col + (int(255 * a),), outline=BLANCO + (int(255 * a),), width=3)
            arriba = solo_arriba or i % 2 == 0
            kk = (.8 + .2 * suave(u / .3)) * kc
            pon(im, escala(c, kk), xs[i], cy + (-c.height * kc / 2 - 46 * kc if arriba else c.height * kc / 2 + 46 * kc), a * suave(u / .3))
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------------------------ suma
def suma(partes, total, etiqueta, y=.5, total_primero=False):
    """(total_primero: el «= total» y su etiqueta están desde el inicio y las partes se llenan después, para cuando la voz
    dice el total ANTES de desglosarlo.)
    ecuación de jersey: partes [(numero, nombre)] entran una por marca con '+', y en la marca final cae '= total' brillando."""
    bloques = []
    for num, nom in partes:
        t1, t2 = brillo(texto(str(num), 150, CIAN), CIAN, 14, .8), texto(nom.upper(), 40, GRIS)
        b = Image.new("RGBA", (max(t1.width, t2.width), t1.height + t2.height), (0, 0, 0, 0))
        b.alpha_composite(t1, ((b.width - t1.width) // 2, 0))
        b.alpha_composite(t2, ((b.width - t2.width) // 2, t1.height - 10))
        bloques.append(b)
    mas = texto("+", 120, NARANJA)
    igual = texto("=", 120, NARANJA)
    tot = brillo(texto(str(total), 190, NARANJA), NARANJA, 18, .9)
    et = texto(etiqueta.upper(), 44)
    ancho = sum(b.width for b in bloques) + mas.width * (len(bloques) - 1) + igual.width + tot.width + 60 * (2 * len(bloques) + 1)
    fondo = placa(int(ancho + 80), 380)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        cy = H * y
        pon(im, fondo, W / 2, cy, a * .95)
        x = W / 2 - ancho / 2
        for i, b in enumerate(bloques):
            u = dt - _m(marcas, i, .3 + .7 * i)
            if u >= 0:
                pon(im, escala(b, .7 + .3 * suave(u / .3)), x + b.width / 2, cy - 10, a * suave(u / .25))
            x += b.width + 60
            if i < len(bloques) - 1:
                if u >= 0:
                    pon(im, mas, x + mas.width / 2, cy - 30, a * suave(u / .25))
                x += mas.width + 60
        u = dt - (.3 if total_primero else _m(marcas, len(bloques), .3 + .7 * len(bloques)))
        if u >= 0:
            pon(im, igual, x + igual.width / 2, cy - 30, a * suave(u / .25))
            x += igual.width + 60
            caida = (1 - suave(u / .35)) * -120
            pon(im, tot, x + tot.width / 2, cy - 25 + caida, a * suave(u / .2))
            pon(im, et, W / 2, cy + 150, a * suave((u - .3) / .3))
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------------------------ contador
def contador(valor, unidad, prefijo="", x=.5, y=.45, px=210, dur_cuenta=1.4, color=CIAN, sub=None):
    """número grande que cuenta de 0 a valor (con comas) + unidad debajo y, opcional, un sub-renglón que entra en la marca 0."""
    u_im = texto(unidad.upper(), 56, contorno=3)
    s_im = texto(sub, 46, NARANJA, "SemiBold Condensed", contorno=3) if sub else None
    # placa opaca bajo la unidad y el sub-renglón (§R72: sobre pasto claro o niebla no se leían)
    _pw = max(u_im.width, s_im.width if s_im is not None else 0) + 70
    _ph = u_im.height + (s_im.height + 30 if s_im is not None else 0) + 34
    _pl = placa(_pw, _ph, color, alfa=235)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .25, .4)
        v = int(round(valor * suave(dt / dur_cuenta)))
        n = brillo(texto(f"{prefijo}{v:,}", px, color, contorno=2), color, 16, .8)
        pon(im, _pl, W * x, H * y + n.height / 2 + 20 + (_ph - u_im.height) / 2 - 12, a * suave((dt - .3) / .3))
        pon(im, n, W * x, H * y, a)
        pon(im, u_im, W * x, H * y + n.height / 2 + 20, a * suave((dt - .3) / .3))
        if s_im is not None:
            t0 = _m(marcas, 0, dur_cuenta + .3)
            pon(im, s_im, W * x, H * y + n.height / 2 + 90, a * suave((dt - t0) / .3))
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------------------------ rotulo
def rotulo(linea1, linea2=None, color=CIAN, x=.06, y=.80):
    """cintillo inferior izquierdo: barra de color que crece y el texto que se revela tras ella."""
    t1 = texto(linea1.upper(), 74)
    t2 = texto(linea2, 50, GRIS, "SemiBold Condensed") if linea2 else None
    ancho = max(t1.width, t2.width if t2 else 0) + 60
    alto = t1.height + (t2.height if t2 else 0) + 34
    fondo = placa(ancho, alto, color, radio=6)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .2, .35)
        f = suave(dt / .45)
        x0, y0 = W * x, H * y
        pon(im, barrido(fondo, f, color), x0, y0, a, centro=False)
        pon(im, barrido(t1, (dt - .2) / .4, color), x0 + 30, y0 + 14, a, centro=False)
        if t2:
            pon(im, t2, x0 + 30, y0 + 14 + t1.height, a * suave((dt - .45) / .3), centro=False)
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------------------------ cuenta_linea
def cuenta_linea(n_en_linea, necesarios=7, y=.22, etiqueta="ON THE LINE"):
    """fichas de jugador (círculos O) que se encienden una a una; la ficha que falta parpadea naranja con «?»."""
    r = 52
    gap = 40
    total_w = necesarios * 2 * r + (necesarios - 1) * gap
    titulo = texto(f"NFL RULE: {necesarios} {etiqueta}", 48, GRIS)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        d = ImageDraw.Draw(im)
        cy = H * y
        pon(im, titulo, W / 2, cy - r - 50, a)
        x = W / 2 - total_w / 2 + r
        dur_cuenta = max(1.5, _m(marcas, 0, 2.5))
        for i in range(necesarios):
            t_i = .3 + dur_cuenta * i / necesarios
            u = dt - t_i
            if i < n_en_linea:
                if u >= 0:
                    al = int(255 * a * suave(u / .2))
                    d.ellipse((x - r, cy - r, x + r, cy + r), outline=CIAN + (al,), width=8, fill=FONDO + (int(al * .85),))
                    t = texto(str(i + 1), 56, CIAN)
                    pon(im, t, x, cy, a * suave(u / .2))
            elif u >= 0:
                parp = .55 + .45 * math.sin(dt * 8)
                al = int(255 * a * parp)
                d.ellipse((x - r, cy - r, x + r, cy + r), outline=NARANJA + (al,), width=8)
                pon(im, texto("?", 64, NARANJA), x, cy, a * parp)
            x += 2 * r + gap
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------------------------ claves
def claves(items, titulo_=None, x=.30, y=.50):
    """lista de claves numeradas grandes que entran con su marca (la nueva brilla, las anteriores se atenúan)."""
    filas = [texto(s, 60) for s in items]
    nums = [brillo(texto(str(i + 1), 110, NARANJA), NARANJA, 12, .8) for i in range(len(items))]
    tit = texto(titulo_.upper(), 84, CIAN, contorno=4) if titulo_ else None
    alto = 150 * len(items)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        x0, yy = W * x - 300, H * y - alto / 2
        if tit:
            pt = placa(tit.width + 60, tit.height + 30, CIAN)
            pon(im, pt, x0 - 30, yy - 150, a, centro=False)
            pon(im, tit, x0, yy - 135, a, centro=False)
        activos = [i for i in range(len(items)) if dt >= _m(marcas, i, .3 + 1.5 * i)]
        for i in activos:
            u = dt - _m(marcas, i, .3 + 1.5 * i)
            atenua = .8 if i != activos[-1] else 1.0
            fondo = placa(filas[i].width + 220, 128, NARANJA if i == activos[-1] else CIAN)
            dx = (1 - suave(u / .35)) * -80
            pon(im, fondo, x0 + dx, yy + i * 150, a * atenua * suave(u / .3), centro=False)
            pon(im, nums[i], x0 + 30 + dx, yy + i * 150 - 6, a * atenua * suave(u / .3), centro=False)
            pon(im, filas[i], x0 + 160 + dx, yy + i * 150 + 30, a * atenua * suave(u / .3), centro=False)
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------------------------ carpeta
def carpeta(etiqueta="TRICK PLAYS", jugada="PHILLY SPECIAL", x=.5, y=.5):
    """(20-dic, nueva) carpeta de jugadas del coach: entra cerrada (manila con pestaña y etiqueta), la tapa se abre girando
    y dentro se DIBUJA la jugada: O de ataque, X de defensa, la ruta del balón en naranja con su punta de flecha."""
    MANILA, MANILA_OSC, PAPEL, TINTA = (214, 180, 120), (176, 142, 88), (246, 244, 236), (34, 42, 58)
    cw, ch = 760, 520

    def tapa():
        im = Image.new("RGBA", (cw, ch + 50), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((40, 0, 300, 70), 14, fill=MANILA_OSC + (255,))
        d.rounded_rectangle((0, 40, cw, ch + 40), 18, fill=MANILA + (255,), outline=MANILA_OSC + (255,), width=4)
        et = texto(etiqueta, 62, TINTA)
        lab = Image.new("RGBA", (et.width + 60, et.height + 34), PAPEL + (255,))
        ImageDraw.Draw(lab).rectangle((0, 0, lab.width - 1, lab.height - 1), outline=TINTA + (255,), width=3)
        lab.alpha_composite(et, (30, 17))
        im.alpha_composite(lab, ((cw - lab.width) // 2, 40 + (ch - lab.height) // 2))
        return im
    TAPA = tapa()
    O = [(.30, .62), (.38, .62), (.46, .62), (.54, .62), (.62, .62), (.46, .74), (.58, .80), (.76, .62)]
    X = [(.30, .48), (.40, .46), (.50, .46), (.60, .46), (.70, .48), (.46, .34)]
    RUTA = [(.58, .80), (.40, .78), (.30, .70), (.22, .52), (.24, .30)]          # pitch → reversa → pase al QB en la end zone
    tit = texto(jugada, 54, NARANJA)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        cx, cy = W * x, H * y
        entra = suave(dt / .35)
        base = Image.new("RGBA", (cw, ch + 50), (0, 0, 0, 0))
        dB = ImageDraw.Draw(base)
        dB.rounded_rectangle((0, 40, cw, ch + 40), 18, fill=MANILA_OSC + (255,))
        dB.rounded_rectangle((26, 58, cw - 26, ch + 24), 8, fill=PAPEL + (255,))
        u = dt - .7                                                     # la hoja se dibuja tras abrir
        if u > 0:
            base.alpha_composite(tit, ((cw - tit.width) // 2, 74))
            for i, (px, py) in enumerate(O):
                if u > .08 * i:
                    X0, Y0 = px * cw, py * ch + 40
                    dB.ellipse((X0 - 17, Y0 - 17, X0 + 17, Y0 + 17), outline=TINTA + (255,), width=5)
            for i, (px, py) in enumerate(X):
                if u > .3 + .08 * i:
                    X0, Y0 = px * cw, py * ch + 40
                    dB.line((X0 - 15, Y0 - 15, X0 + 15, Y0 + 15), fill=TINTA + (255,), width=6)
                    dB.line((X0 - 15, Y0 + 15, X0 + 15, Y0 - 15), fill=TINTA + (255,), width=6)
            k = clamp((u - .8) / 1.4) * (len(RUTA) - 1)
            pts = [(p[0] * cw, p[1] * ch + 40) for p in RUTA]
            for i in range(int(k)):
                dB.line(pts[i] + pts[i + 1], fill=NARANJA + (255,), width=8)
            if k < len(RUTA) - 1 and k > 0:
                i = int(k); f_ = k - i
                q = (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f_, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f_)
                dB.line(pts[i] + q, fill=NARANJA + (255,), width=8)
            if k >= len(RUTA) - 1:
                (x1, y1), (x2, y2) = pts[-2], pts[-1]
                import math
                ang = math.atan2(y2 - y1, x2 - x1)
                for s_ in (2.6, -2.6):
                    dB.line((x2, y2, x2 + 30 * math.cos(ang + s_), y2 + 30 * math.sin(ang + s_)), fill=NARANJA + (255,), width=8)
        pon(im, escala(base, (.85 + .15 * entra) * 1.3), cx, cy + (1 - entra) * 60, a * entra)
        g = clamp((dt - .35) / .45)                                     # la tapa gira sobre el lomo izquierdo
        if g < 1:
            ancho = max(2, int(cw * (1 - suave(g))))
            t = TAPA.resize((ancho, TAPA.height), Image.LANCZOS)
            k_ = (.85 + .15 * entra) * 1.3
            t = escala(t, k_)
            pon(im, t, cx - cw * k_ / 2 + t.width / 2, cy + (1 - entra) * 60, a * entra)
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------------------------ boton
def boton(texto_boton="SUBSCRIBE", lema="Every play, rebuilt in 3D", y=.72):
    """botón de suscribirse que entra, se pulsa en la marca 0 (cambia a gris «SUBSCRIBED») y el lema debajo."""
    def b(s, col, col_t):
        t = texto(s, 64, col_t)
        p = Image.new("RGBA", (t.width + 90, t.height + 40), (0, 0, 0, 0))
        ImageDraw.Draw(p).rounded_rectangle((0, 0, p.width - 1, p.height - 1), p.height // 2, fill=col + (255,))
        p.alpha_composite(t, (45, 20))
        return p
    on, off = brillo(b(texto_boton, NARANJA, BLANCO), NARANJA, 14, .8), b("SUBSCRIBED", (60, 66, 74), GRIS)
    lem = texto(lema, 46, CIAN, "SemiBold Condensed")

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        tp = _m(marcas, 0, 1.2)
        k = 1.0
        if 0 <= dt - tp < .25:
            k = 1 - .12 * math.sin((dt - tp) / .25 * math.pi)
        p = on if dt < tp + .12 else off
        pon(im, escala(p, k * (.8 + .2 * suave(dt / .3))), W / 2, H * y, a)
        pon(im, lem, W / 2, H * y + 95, a * suave((dt - .4) / .3))
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------------------------ sello
def sello(palabra, color=NARANJA, x=.5, y=.5, ang=-8, px=170):
    """estampa que cae girada con un golpe de escala y se queda (TOUCHDOWN, ILLEGAL?, RECORD)."""
    t = texto(palabra, px, color)
    p = Image.new("RGBA", (t.width + 60, t.height + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(p)
    d.rounded_rectangle((4, 4, p.width - 5, p.height - 5), 12, outline=color + (255,), width=10, fill=FONDO + (200,))
    p.alpha_composite(t, (30, 20))
    p = brillo(p, color, 14, .7).rotate(ang, expand=True, resample=Image.BICUBIC)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .08, .35)
        k = 1 + 1.2 * (1 - suave(dt / .22))
        pon(im, escala(p, k), W * x, H * y, a)
        return bgra(im)
    return fn
