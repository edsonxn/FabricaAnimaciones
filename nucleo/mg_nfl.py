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
def marcador(eq1, p1, eq2, p2, cuarto, reloj, down, p1_nuevo=None, col1=VERDE_PHI, col2=NAVY_NE, y=.89, x=None, compacto=False,
             pulso_en=None, dim_rango=None, down_nuevo=None, reloj_nuevo=None, t_cambio=None):
    """[Neon 21-dic-2026] Ronda 5: Scorebug broadcast continuo (sin parpadeos en freeze), wipe mecánico 0.14s en TD (15→21) + pulso verde-oro."""
    hgt = 70 if compacto else 90
    ORO = (255, 206, 68)
    ESMERALDA = (0, 230, 168)
    bw = 138 if compacto else 220
    nw = 74 if compacto else 110

    def bloque(eq, col, acento):
        b = Image.new("RGBA", (bw, hgt), col + (255,))
        d = ImageDraw.Draw(b)
        d.rectangle((0, 0, 8, hgt), fill=acento + (255,))
        d.rectangle((0, hgt - 4, bw, hgt), fill=acento + (235,))
        t = texto(eq, 42 if compacto else 54, BLANCO, contorno=2)
        b.alpha_composite(t, (22 if compacto else 28, (hgt - t.height) // 2 - 1))
        return b

    b1, b2 = bloque(eq1, col1, CIAN), bloque(eq2, col2, NARANJA)
    info = texto(f"{cuarto}  {reloj}", 34 if compacto else 46, BLANCO, contorno=1)
    info2 = texto(f"{cuarto}  {reloj_nuevo}", 34 if compacto else 46, BLANCO, contorno=1) if reloj_nuevo else info
    dn = texto(down, 32 if compacto else 44, (14, 18, 24), "Bold Condensed")
    dn2 = texto(down_nuevo, 32 if compacto else 44, (14, 18, 24), "Bold Condensed") if down_nuevo else dn
    dn_w = max(dn.width, dn2.width) + (30 if compacto else 44)
    info_w = max(info.width, info2.width)
    pad = 22 if compacto else 36
    ancho = bw * 2 + nw * 2 + info_w + dn_w + pad * 2 + 24
    x0 = int(W * x - ancho / 2) if x is not None else (W - ancho) // 2

    def num(v, color=BLANCO):
        return texto(str(v), 50 if compacto else 66, color, contorno=2)

    n1_old, n1_new = num(p1, BLANCO), num(p1_nuevo if p1_nuevo is not None else p1, ORO)
    n2_im = num(p2)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .16, .18)
        if dim_rango is not None:
            d0, d1 = dim_rango
            k_in = suave((dt - d0) / .18)
            k_out = 1.0 - suave((dt - d1) / .18)
            a *= 1.0 - .48 * min(k_in, k_out)
        sube = (1 - suave(dt / .20)) * (-28 if y < .5 else 45)
        yy = H * y - hgt / 2 + sube
        base = Image.new("RGBA", (ancho, hgt), (6, 10, 17, 252))
        d = ImageDraw.Draw(base)
        t_flip = t_cambio if t_cambio is not None else _m(marcas, 0, None)
        u_w = clamp((dt - t_flip) / .14) if (p1_nuevo is not None and t_flip is not None and dt >= t_flip) else 0.0
        flipped = u_w >= .5
        # Pulso energético verde-oro en el TD (0.0..0.95s tras t_flip)
        p_td = math.sin(clamp((dt - t_flip) / .90) * math.pi) if (t_flip is not None and 0.0 <= dt - t_flip < .90) else 0.0
        borde_c = ESMERALDA if flipped else CIAN
        d.rectangle((0, 0, ancho - 1, 3), fill=(ESMERALDA if flipped else (185, 232, 255)) + (245,))
        d.rectangle((0, 0, ancho - 1, hgt - 1), outline=borde_c + (235,), width=2)
        base.alpha_composite(b1, (0, 0))
        d.rectangle((bw, 0, bw + nw, hgt), fill=((18, 52, 38, 255) if flipped else (12, 18, 28, 255)))
        # Wipe mecánico limpio (nunca texto aplastado)
        if 0.0 < u_w < 1.0:
            dy_s = int(hgt * suave(u_w))
            slot = Image.new("RGBA", (nw, hgt), (0, 0, 0, 0))
            slot.alpha_composite(n1_old, ((nw - n1_old.width) // 2, (hgt - n1_old.height) // 2 - dy_s))
            slot.alpha_composite(n1_new, ((nw - n1_new.width) // 2, (hgt - n1_new.height) // 2 + hgt - dy_s))
            base.alpha_composite(slot, (bw, 0))
        else:
            n1_cur = n1_new if flipped else n1_old
            base.alpha_composite(n1_cur, (bw + (nw - n1_cur.width) // 2, (hgt - n1_cur.height) // 2))
        x2 = bw + nw
        base.alpha_composite(b2, (x2, 0))
        d.rectangle((x2 + bw, 0, x2 + bw + nw, hgt), fill=(12, 18, 28, 255))
        base.alpha_composite(n2_im, (x2 + bw + (nw - n2_im.width) // 2, (hgt - n2_im.height) // 2))
        xi = x2 + bw + nw + pad
        info_cur = info2 if flipped else info
        base.alpha_composite(info_cur, (xi + (info_w - info_cur.width) // 2, (hgt - info_cur.height) // 2))
        px_dn = xi + info_w + pad
        p_snap = math.sin((dt - pulso_en) / .65 * math.pi) if (pulso_en is not None and 0.0 <= dt - pulso_en < .65) else 0.0
        col_pill = ESMERALDA if flipped else tuple(min(255, int(c + 55 * p_snap)) for c in ORO)
        d.rounded_rectangle((px_dn, 10, px_dn + dn_w, hgt - 10), 7, fill=col_pill + (255,))
        if p_snap > .05 or p_td > .05:
            p_k = max(p_snap, p_td)
            d.rounded_rectangle((px_dn - 3, 7, px_dn + dn_w + 3, hgt - 7), 9, outline=(255, 245, 200, int(240 * p_k)), width=3)
        dn_cur = dn2 if flipped else dn
        base.alpha_composite(dn_cur, (px_dn + (dn_w - dn_cur.width) // 2, (hgt - dn_cur.height) // 2 - 1))
        # [Neon 21-dic-2026] Ronda 6: Light sweep metálico translúcido (alpha <= 42, compuesto en capa aparte para JAMÁS tapar la N de NE)
        if p_td > .02 and t_flip is not None:
            sw_x = int(((dt - t_flip) / .70) * (ancho + 140) - 70)
            sw_im = Image.new("RGBA", (ancho, hgt), (0, 0, 0, 0))
            ImageDraw.Draw(sw_im).polygon([(sw_x, 0), (sw_x + 56, 0), (sw_x + 18, hgt), (sw_x - 38, hgt)], fill=(255, 250, 224, int(44 * p_td)))
            base.alpha_composite(sw_im)
        pon(im, brillo(base, ESMERALDA if flipped else CIAN, 10, .62 if p_td > .1 else (.50 if (flipped or p_snap > .1) else .40)), x0 - 20, yy - 20, a, centro=False)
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
    sangria = max(250, max(q.width for q, _, _ in filas) + 40)      # 22-dic: «PATRICK CHUNG · NE» se encimaba con su frase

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
                pon(im, texto(frase[:n], f_frase), x0 + sangria, yy - 8, a, centro=False)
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
    lem = texto(lema, 46, BLANCO, "SemiBold Condensed")
    lem_pl = placa(lem.width + 50, lem.height + 26, CIAN, alfa=235)      # §R72: el lema sobre el pasto no se leía

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        tp = _m(marcas, 0, 1.2)
        k = 1.0
        if 0 <= dt - tp < .25:
            k = 1 - .12 * math.sin((dt - tp) / .25 * math.pi)
        p = on if dt < tp + .12 else off
        pon(im, escala(p, k * (.8 + .2 * suave(dt / .3))), W / 2, H * y, a)
        pon(im, lem_pl, W / 2, H * y + 100, a * suave((dt - .4) / .3))
        pon(im, lem, W / 2, H * y + 100, a * suave((dt - .4) / .3))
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


# ------------------------------------------------------------------------------------------------------------------ [Neon 21-dic-2026] telemetria + banner_jugada + scan_freeze
def telemetria(etiqueta, linea1, linea2, color=CIAN, acento=(255, 206, 68), x=.038, y=.065):
    """[Neon 21-dic-2026] Ronda 2: HUD táctico animado por fases (Next Gen Stats) con barras de telemetría vivas."""
    t_et = texto(etiqueta.upper(), 28, (10, 16, 22), "Bold Condensed")
    t1 = texto(linea1, 38, BLANCO, "Bold Condensed")
    t2 = texto(linea2, 32, acento, "SemiBold Condensed")
    t3 = texto("SEPARATION: 4.5 YDS  |  PROB: 94%", 28, (0, 240, 181), "Bold Condensed")
    w = max(t1.width, t2.width, t3.width, t_et.width + 80) + 64
    h = 196

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .14, .14)
        if a <= .01:
            return bgra(im)
        box = Image.new("RGBA", (w, h), (4, 9, 18, 248))
        d = ImageDraw.Draw(box)
        d.rectangle((0, 0, 8, h), fill=color + (255,))
        d.rectangle((0, 0, w - 1, h - 1), outline=color + (215,), width=2)
        d.rectangle((10, 4, w - 5, h - 5), outline=(255, 255, 255, 36), width=1)
        d.rounded_rectangle((22, 14, 22 + t_et.width + 26, 48), 5, fill=color + (255,))
        box.alpha_composite(t_et, (35, 17))
        pulso = int(140 + 115 * abs(math.sin(dt * 7.0)))
        d.ellipse((w - 34, 22, w - 18, 38), fill=(255, 92, 38, pulso))
        # [Neon 21-dic-2026] Ronda 6: Typewriter ágil (<= 0.65 s total para estar 100 % completo y legible mucho antes de t=19.2s)
        pon(box, barrido(t1, (dt - .05) / .24, color), 26, 60, 1.0, centro=False)
        if dt > .22:
            pon(box, barrido(t2, (dt - .22) / .24, acento), 26, 106, 1.0, centro=False)
        if dt > .38:
            pon(box, barrido(t3, (dt - .38) / .26, (0, 240, 181)), 26, 146, 1.0, centro=False)
        # barra de progreso animada abajo
        prog = clamp((dt - .1) / max(dur - .4, .5))
        d.line((22, h - 12, w - 22, h - 12), fill=color + (55,), width=4)
        d.line((22, h - 12, int(22 + (w - 44) * prog), h - 12), fill=acento + (255,), width=5)
        off = (1 - suave(dt / .20)) * -60
        pon(im, brillo(box, color, 8, .44), W * x + off - 16, H * y - 16, a, centro=False)
        return bgra(im)
    return fn


def scan_freeze(color=CIAN, salida=False):
    """[Neon 21-dic-2026] Ronda 6: Pulso radial óptico + esquinas de visor + snap-back dinámico al salir (CERO línea horizontal cortante)."""
    def fn(dt, dur, marcas):
        im = lienzo()
        u = clamp(dt / max(dur, .05))
        k = math.sin(u * math.pi)
        al = int(220 * k)
        if al > 4:
            capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(capa)
            # Pulso radial óptico limpio (sin barra horizontal tipo tearing)
            rr = int((1.0 - u if salida else u) * W * .55) + 40
            d.ellipse((W // 2 - rr, H // 2 - int(rr * .56), W // 2 + rr, H // 2 + int(rr * .56)),
                      outline=color + (int(al * .55),), width=10)
            capa = capa.filter(ImageFilter.GaussianBlur(8))
            d2 = ImageDraw.Draw(capa)
            # Esquinas de visor táctico
            L = 68
            for cx, cy, sx, sy in ((36, 36, 1, 1), (W - 36, 36, -1, 1), (36, H - 36, 1, -1), (W - 36, H - 36, -1, -1)):
                d2.line((cx, cy, cx + sx * L, cy), fill=color + (al,), width=4)
                d2.line((cx, cy, cx, cy + sy * L), fill=color + (al,), width=4)
            # Snap-back radial con acento cromático en los bordes al salir del freeze
            if salida:
                for idx in range(6):
                    ly = int(H * (0.14 + idx * 0.14))
                    lw = int(130 * k)
                    d2.rectangle((0, ly, lw, ly + 3), fill=(255, 218, 110, int(al * .60)))
                    d2.rectangle((W - lw, ly, W, ly + 3), fill=(0, 240, 181, int(al * .60)))
            im.alpha_composite(capa)
        return bgra(im)
    return fn


def flare_td(cx=.50, cy=.52, color=(255, 214, 92)):
    """[Neon 21-dic-2026] Ronda 5: Destello anamórfico de cine 100% suave (cero líneas duras; racha cónica difuminada + ghosts ópticos)."""
    def fn(dt, dur, marcas):
        im = lienzo()
        u = clamp(dt / max(dur, .05))
        k = math.sin(u * math.pi) ** 1.6
        if k <= .02:
            return bgra(im)
        capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        x0, y0 = int(W * cx), int(H * cy)
        hw = int(W * (.30 + .16 * u))
        # Racha anamórfica cónica que se afina suavemente hacia 0 en los extremos (sin cortes ni línea dura post-blur)
        d.polygon([(x0 - hw, y0), (x0, y0 - 14), (x0 + hw, y0), (x0, y0 + 14)], fill=color + (int(135 * k),))
        d.polygon([(x0 - int(hw * .72), y0), (x0, y0 - 6), (x0 + int(hw * .72), y0), (x0, y0 + 6)], fill=(0, 240, 181, int(165 * k)))
        r0 = int(48 * (1.0 - .30 * u))
        d.ellipse((x0 - r0, y0 - r0, x0 + r0, y0 + r0), fill=(255, 250, 224, int(130 * k)))
        # Ghosts ópticos anamórficos suaves a ambos lados
        for ox, rad, gcol in ((-260, 22, (41, 211, 255)), (280, 18, (255, 214, 92))):
            d.ellipse((x0 + ox - rad, y0 - rad, x0 + ox + rad, y0 + rad), fill=gcol + (int(70 * k),))
        capa = capa.filter(ImageFilter.GaussianBlur(18))
        im.alpha_composite(capa)
        return bgra(im)
    return fn


def banner_jugada(titulo, subtitulo, color=(0, 230, 168), acento=(255, 206, 68), x=.042, y=.79):
    """[Neon 21-dic-2026] Ronda 6: Banner broadcast con telemetría EXCLUSIVA (cero duplicación con el scoreboard superior) + light sweep translúcido."""
    t_tit = texto(titulo.upper(), 82, BLANCO, "Bold Condensed", contorno=2)
    t_sub = texto(subtitulo.upper(), 32, acento, "SemiBold Condensed")
    t_stat1 = texto("1 YD TD PASS", 33, (10, 18, 22), "Bold Condensed")
    t_stat2 = texto("CATCH PROB: 94%", 26, (10, 18, 22), "Bold Condensed")
    pill_w = max(t_stat1.width, t_stat2.width) + 40
    w = max(t_tit.width + pill_w + 56, t_sub.width + 40) + 96
    h = 158

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .15, .18)
        if a <= .01:
            return bgra(im)
        box = Image.new("RGBA", (w, h), (5, 12, 20, 250))
        d = ImageDraw.Draw(box)
        pulso_b = int(205 + 50 * abs(math.sin(dt * 6.0)))
        d.polygon([(0, 0), (24, 0), (10, h), (0, h)], fill=color + (255,))
        d.polygon([(24, 0), (33, 0), (19, h), (10, h)], fill=acento + (255,))
        d.rectangle((0, 0, w - 1, 3), fill=acento + (pulso_b,))
        d.rectangle((0, h - 4, w - 1, h - 1), fill=color + (pulso_b,))
        box.alpha_composite(t_tit, (48, 16))
        box.alpha_composite(t_sub, (50, 108))
        bx = w - pill_w - 22
        if dt > .16:
            f_sc = suave((dt - .16) / .16)
            d.rounded_rectangle((bx, 22, w - 22, 74), 7, fill=color + (int(255 * f_sc),))
            pon(box, t_stat1, bx + (pill_w - t_stat1.width) // 2, 22 + (52 - t_stat1.height) // 2, f_sc, centro=False)
        if dt > .55:
            f_td = suave((dt - .55) / .16)
            d.rounded_rectangle((bx, 84, w - 22, 122), 6, fill=acento + (int(255 * f_td),))
            pon(box, t_stat2, bx + (pill_w - t_stat2.width) // 2, 84 + (38 - t_stat2.height) // 2, f_td, centro=False)
        # Light sweep metálico translúcido en capa aparte (nunca tapa letras)
        sh_x = int(((dt * 0.68) % 1.25 - 0.14) * w)
        sw = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(sw).polygon([(sh_x, 0), (sh_x + 68, 0), (sh_x + 22, h), (sh_x - 46, h)], fill=(255, 252, 232, 34))
        box.alpha_composite(sw)
        f_bar = suave(dt / .22)
        pieza = barrido(brillo(box, color, 10, .58), f_bar, acento)
        pon(im, pieza, W * x - 20, H * y - 20, a, centro=False)
        return bgra(im)
    return fn
