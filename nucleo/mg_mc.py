# -*- coding: utf-8 -*-
"""Motion graphics con la INTERFAZ DE MINECRAFT para Mapped in Blocks (§C22): letra bitmap del juego
(nucleo/atlas3d/minecraft/letra.py) y sprites de textures/gui. Cada pieza devuelve fn(dt, dur, marcas) -> BGRA a cuadro
entero (x=.5, y=.5 en efectos.py); `marcas` = tiempos relativos de las palabras de la voz (ancla de secuencia_fx).
Nacido en mc_herobrine (15-dic-2026). Piezas:
  titulo      como /title (grande + subtítulo)                 toast      aviso de logro que entra por la derecha
  ahora_suena barra «Now Playing» arcoíris sobre la hotbar      chat       renglones del chat que suben (abajo izq.)
  libro       el libro del juego con un texto que se escribe    foro       hilo de foro en panel del menú (+ tachón/borrado)
  cara8       la cara 8×8 de la piel; los píxeles de los ojos se vuelven blancos uno a uno
  changelog   lista de versiones: cada «Removed Herobrine» entra con su marca y un contador sube
  contador    número grande que cuenta              sello      estampa que cae (HOAX, LOST MEDIA)
  linea_tiempo fechas sobre una regla de bloques     cartel     cita escrita en un cartel de madera
  etiqueta    nametag flotante                       boton      botón del menú que se ilumina y se pulsa
  revuelto    texto revuelto que se ordena letra a letra (v2)   encuesta   barras de bloques que se llenan a su %
  redactado   FAQ oficial con la respuesta tapada por una barra negra y el sello REDACTED
"""
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "atlas3d", "minecraft"))
import letra as L  # noqa: E402

W, H = 1920, 1080
TEX = os.path.join(L.MC, "textures")
AMARILLO, BLANCO, GRIS, VERDE, ROJO, AQUA = L.AMARILLO, L.BLANCO, L.GRIS, L.VERDE, L.ROJO, L.AQUA
OSCURO = (63, 63, 63)


def clamp(x, a=0., b=1.):
    return a if x < a else b if x > b else x


def suave(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def env(t, dur, ent=.35, sal=.3):
    if t < 0 or t > dur:
        return 0.
    return suave(t / ent) * suave((dur - t) / sal)


def halo(pieza, r=6, k=.75):
    """contorno oscuro difuso detrás de la letra: se lee sobre cualquier fondo (§R72)."""
    m = 2 * r
    o = Image.new("RGBA", (pieza.width + 2 * m, pieza.height + 2 * m), (0, 0, 0, 0))
    o.paste(pieza, (m, m))
    a = o.getchannel("A").filter(ImageFilter.MaxFilter(2 * (r // 2) + 1)).filter(ImageFilter.GaussianBlur(r))
    s = Image.new("RGBA", o.size, (0, 0, 0, 0))
    s.putalpha(a.point(lambda v: int(v * k)))
    s.alpha_composite(o)
    return s


def tx(s, esc=4, color=BLANCO, sombra=True):
    return L.texto(s, esc, color, sombra)


def textura(rel):
    return Image.open(os.path.join(TEX, *rel.split("/"))).convert("RGBA")


def grande(im, esc):
    return im.resize((im.width * esc, im.height * esc), Image.NEAREST)


def lienzo():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def pon(base, pieza, x, y, a=1.0, centro=True):
    if a <= .01:
        return
    if a < 1:
        pieza = pieza.copy()
        pieza.putalpha(pieza.getchannel("A").point(lambda v: int(v * a)))
    if centro:
        x, y = x - pieza.width / 2, y - pieza.height / 2
    base.alpha_composite(pieza, (int(round(x)), int(round(y))))


def bgra(im):
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGBA2BGRA)


def panel(w, h, alfa=225):
    """panel oscuro con marco de 2 px como los menús del juego (opaco: se lee sobre el clip)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w - 1, h - 1), fill=(12, 12, 16, alfa), outline=(0, 0, 0, 255), width=3)
    d.rectangle((3, 3, w - 4, h - 4), outline=(85, 85, 95, 255), width=3)
    return im


def _m(marcas, i, por_defecto):
    return marcas[i] if marcas and i < len(marcas) else por_defecto


def cara_herobrine(lado=16, blanco=1.0):
    """cara de la piel de Steve (64×64 → 8×8) con los ojos en blanco (Herobrine)."""
    c = textura("entity/player/wide/steve.png").crop((8, 8, 16, 16)).copy()
    if blanco > 0:
        for x, y in ((1, 4), (2, 4), (5, 4), (6, 4)):
            r, g, b, a = c.getpixel((x, y))
            k = blanco
            c.putpixel((x, y), (int(r + (255 - r) * k), int(g + (255 - g) * k), int(b + (255 - b) * k), 255))
    return c.resize((lado, lado), Image.NEAREST)


# ------------------------------------------------------------------------------------------------ piezas
def titulo(grande_, chico=None, y=.26, color=BLANCO, color2=(235, 235, 235), esc=8):
    """como /title: fundido 0,5 s, se queda y se va en 0,8 s. El subtítulo va claro sobre placa opaca (§R72, 15-dic:
    gris fino sobre follaje no se leía)."""
    g = halo(tx(grande_, esc, color), 10, .6)
    s = None
    if chico:
        t = tx(chico, max(4, esc // 2), color2)
        s = Image.new("RGBA", (t.width + 24, t.height + 12), (0, 0, 0, 215))
        s.alpha_composite(t, (12, 6))

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .5, .8)
        k = 1 + .06 * (1 - suave(dt / .5))
        gg = g.resize((int(g.width * k), int(g.height * k)), Image.NEAREST) if k > 1.001 else g
        pon(im, gg, W / 2, H * y, a)
        if s:
            pon(im, s, W / 2, H * y + g.height / 2 + 30, a * suave((dt - .35) / .4))
        return bgra(im)
    return fn


def placa_tx(texto, esc=5, color=BLANCO):
    """rótulo con placa negra opaca (§R72): se lee sobre cualquier clip."""
    t = tx(texto, esc, color)
    p = Image.new("RGBA", (t.width + 6 * esc, t.height + 3 * esc), (0, 0, 0, 215))
    p.alpha_composite(t, (3 * esc, int(1.5 * esc)))
    return p

def toast(linea1, linea2, icono=None, color1=AMARILLO, esc=4):
    """aviso de logro del juego (toast) que entra por la derecha, arriba."""
    base = grande(textura("gui/sprites/toast/advancement.png"), esc)
    t1, t2 = tx(linea1, esc, color1), tx(linea2, esc, BLANCO)
    falta = 30 * esc + max(t1.width, t2.width) + 8 * esc - base.width
    if falta > 0:                       # 15-dic: texto largo = toast más ancho (estira el centro), nunca cortado
        m = base.width // 2
        mid = base.crop((m - esc, 0, m + esc, base.height)).resize((falta + 2 * esc, base.height), Image.NEAREST)
        nb = Image.new("RGBA", (base.width + falta, base.height))
        nb.alpha_composite(base.crop((0, 0, m, base.height)), (0, 0))
        nb.alpha_composite(mid, (m - esc, 0))
        nb.alpha_composite(base.crop((m, 0, base.width, base.height)), (m + falta, 0))
        base = nb
    ic = icono if isinstance(icono, Image.Image) else (textura(icono).crop((0, 0, 16, 16)) if icono else cara_herobrine(16))
    base.alpha_composite(ic.resize((16 * esc, 16 * esc), Image.NEAREST), (8 * esc, 8 * esc))
    base.alpha_composite(t1, (30 * esc, 4 * esc))
    base.alpha_composite(t2, (30 * esc, 15 * esc))

    def fn(dt, dur, marcas):
        im = lienzo()
        k = suave(dt / .45) * suave((dur - dt) / .45)
        im.alpha_composite(base, (int(W - (base.width + 30) * k), 40))
        return bgra(im)
    return fn


def ahora_suena(texto, esc=4):
    """la barra «Now Playing: …» del tocadiscos: arcoíris que corre, encima de la hotbar."""
    hot = grande(textura("gui/sprites/hud/hotbar.png"), esc)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .6)
        pon(im, hot, W / 2, H - hot.height / 2 - 20, a * .9)
        h = (dt * 1.5) % 1
        rgb = cv2.cvtColor(np.uint8([[[int(h * 179), 120, 255]]]), cv2.COLOR_HSV2RGB)[0, 0]   # claro: se lee (§R72)
        t = tx(texto, esc + 1, tuple(int(v) for v in rgb))
        placa = Image.new("RGBA", (t.width + 12 * esc, t.height + 4 * esc), (0, 0, 0, 200))     # placa opaca
        placa.alpha_composite(t, (6 * esc, 2 * esc))
        pon(im, placa, W / 2, H - hot.height - 70, a)
        return bgra(im)
    return fn


def chat(lineas, esc=4, x=40, abajo=230):
    """chat del juego: cada renglón entra en su marca (o cada 1,2 s), caja negra translúcida firme."""
    piezas = []
    for s in lineas:
        t = tx(s, esc)
        c = Image.new("RGBA", (max(t.width + 8 * esc, 1), t.height + 2 * esc), (0, 0, 0, 215))
        c.alpha_composite(t, (4 * esc, esc))
        piezas.append(c)

    def fn(dt, dur, marcas):
        im = lienzo()
        vivos = [(p, _m(marcas, i, i * 1.2)) for i, p in enumerate(piezas)]
        vivos = [(p, t0) for p, t0 in vivos if dt >= t0]
        y = H - abajo
        a = suave((dur - dt) / .4)
        for p, t0 in reversed(vivos):
            sube = (1 - suave((dt - t0) / .18)) * p.height
            pon(im, p, x, y - p.height + sube, a * suave((dt - t0) / .15), centro=False)
            y -= p.height
        return bgra(im)
    return fn


def libro(texto, autor=None, esc=5, x=.5):
    """el libro del juego (gui/book.png) con el texto que se escribe letra a letra; firma abajo."""
    pag = grande(textura("gui/book.png").crop((20, 1, 166, 181)), esc)
    renglones, cur = [], ""
    for p in texto.split():
        if L.ancho((cur + " " + p).strip()) > 112:
            renglones.append(cur)
            cur = p
        else:
            cur = (cur + " " + p).strip()
    renglones.append(cur)
    total = sum(len(r) for r in renglones)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .35, .4)
        hoja = pag.copy()
        n = int(total * clamp((dt - .4) / max(.6, min(dur * .55, total * .045))))
        y = 16 * esc
        for r in renglones:
            if n <= 0:
                break
            hoja.alpha_composite(tx(r[:n], esc, (0, 0, 0), sombra=False), (16 * esc, y))
            n -= len(r)
            y += 9 * esc
        if autor and dt > .4 + total * .045:
            f = tx(autor, esc, (60, 60, 60), sombra=False)
            hoja.alpha_composite(f, (hoja.width - f.width - 18 * esc, hoja.height - 26 * esc))
        dy = (1 - suave(dt / .4)) * 120
        pon(im, hoja, W * x, H / 2 + dy, a)
        return bgra(im)
    return fn


def foro(titulo_hilo, autor, fecha, texto, tacha=None, borra=None, sello_=None, x=.5, y=.5, esc=4):
    """hilo de foro en un panel del menú: título amarillo, autor y fecha grises, cuerpo blanco. `tacha` (s relativo) = raya
    roja que lo cruza; `borra` = el hilo se deshace en filas; `sello_` = (texto, color) que cae en `tacha`."""
    lin = [(titulo_hilo, AMARILLO, esc + 1), (f"{autor}  ·  {fecha}", GRIS, esc)]
    cur = ""
    for p in texto.split():
        if L.ancho((cur + " " + p).strip()) > 200:
            lin.append((cur, BLANCO, esc))
            cur = p
        else:
            cur = (cur + " " + p).strip()
    if cur:
        lin.append((cur, BLANCO, esc))
    piezas = [tx(s, e, c) for s, c, e in lin]
    w = max(p.width for p in piezas) + 60
    h = sum(p.height + 10 for p in piezas) + 50
    base = panel(w, h)
    yy = 24
    for i, p in enumerate(piezas):
        base.alpha_composite(p, (30, yy))
        yy += p.height + (18 if i == 1 else 10)
        if i == 1:
            ImageDraw.Draw(base).line((30, yy - 10, w - 30, yy - 10), fill=(85, 85, 95, 255), width=3)
    se = halo(tx(sello_[0], 10, sello_[1]), 8, .7) if sello_ else None

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .35)
        p = base
        if tacha is not None and dt > tacha:
            p = base.copy()
            k = suave((dt - tacha) / .35)
            ImageDraw.Draw(p).line((20, h * .55, 20 + (w - 40) * k, h * .45), fill=(255, 60, 60, 255), width=10)
        if borra is not None and dt > borra:
            p = p.copy()
            k = clamp((dt - borra) / .7)
            d = ImageDraw.Draw(p)
            filas = int(h / 12 * k)
            for r in range(filas):
                d.rectangle((0, r * 12, w, r * 12 + 11), fill=(0, 0, 0, 0))
        pon(im, p, W * x, H * y + (1 - suave(dt / .3)) * 60, a)
        if se and tacha is not None and dt > tacha + .2:
            k = suave((dt - tacha - .2) / .2)
            s2 = se.rotate(-12, expand=True, resample=Image.NEAREST)
            esc_ = 1.6 - .6 * k
            s2 = s2.resize((int(s2.width * esc_), int(s2.height * esc_)), Image.NEAREST)
            pon(im, s2, W * x + w * .18, H * y, a * k)
        return bgra(im)
    return fn


def cara8(x=.5, y=.48, lado=560, titulo_=None):
    """la cara 8×8 de la piel en rejilla: aparece pixel a pixel; en la marca 0 los 4 píxeles de los ojos se vuelven blancos."""
    base = textura("entity/player/wide/steve.png").crop((8, 8, 16, 16))
    celda = lado // 8
    orden = sorted(((i, j) for i in range(8) for j in range(8)), key=lambda q: (q[0] + q[1], q[0]))
    ojos = ((1, 4), (2, 4), (5, 4), (6, 4))
    tt = placa_tx(titulo_, 5, AMARILLO) if titulo_ else None

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .2, .4)
        t_ojos = _m(marcas, 0, dur * .5)
        g = Image.new("RGBA", (lado + 16, lado + 16), (0, 0, 0, 220))
        d = ImageDraw.Draw(g)
        for k, (i, j) in enumerate(orden):
            if dt < .02 * k:
                continue
            r, gg, b, _ = base.getpixel((i, j))
            if (i, j) in ojos:
                kk = suave((dt - t_ojos - ojos.index((i, j)) * .12) / .15)
                r, gg, b = (int(r + (255 - r) * kk), int(gg + (255 - gg) * kk), int(b + (255 - b) * kk))
            d.rectangle((8 + i * celda, 8 + j * celda, 8 + (i + 1) * celda - 3, 8 + (j + 1) * celda - 3), fill=(r, gg, b, 255))
        pon(im, g, W * x, H * y, a)
        if tt:
            pon(im, tt, W * x, H * y + lado / 2 + 50, a * suave((dt - t_ojos) / .3))
        return bgra(im)
    return fn


def changelog(entradas, contador_de=0, x=.33, y=.5, esc=4, titulo_="CHANGELOG", contador=True):
    """entradas = [(versión, «Removed Herobrine»)…]; cada una entra en su marca (o cada 1,4 s); se queda la lista y el
    contador grande de la derecha suma 1 con cada «Removed Herobrine»."""
    col = max(300, 30 + max(tx(v, esc).width for v, _ in entradas) + 40)   # 15-dic: «1.RV April Fools» se encimaba
    w = max(1040, col + max(tx("- " + l, esc).width for _, l in entradas) + 40)
    cab = tx(titulo_, esc + 1, AMARILLO)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        vivos = [(i, e) for i, e in enumerate(entradas) if dt >= _m(marcas, i, i * 1.4)]
        vis = vivos[-6:]
        h = 120 + 72 * max(1, len(vis))
        p = panel(w, h)
        p.alpha_composite(cab, (30, 22))
        for k, (i, (ver, linea)) in enumerate(vis):
            t0 = _m(marcas, i, i * 1.4)
            yy = 100 + k * 72
            p.alpha_composite(tx(ver, esc, GRIS), (30, yy))
            s = tx("- " + linea, esc, BLANCO if linea.lower() != "removed herobrine" else (255, 255, 255))
            q = suave((dt - t0) / .25)
            s.putalpha(s.getchannel("A").point(lambda v: int(v * q)))
            p.alpha_composite(s, (col, yy))
        pon(im, p, W * x, H * y, a)
        n = contador_de + len(vivos)
        if vivos and contador:                       # contador=False cuando otra pieza (cuenta_marcas) ya cuenta
            t_ult = _m(marcas, vivos[-1][0], 0)
            bump = 1 + .25 * (1 - suave((dt - t_ult) / .25))
            c = halo(tx(str(n), 22, ROJO), 12, .75)
            c = c.resize((int(c.width * bump), int(c.height * bump)), Image.NEAREST)
            pon(im, c, W * .76, H * y - 30, a)
            e = halo(tx("TIMES REMOVED", 4, BLANCO), 6, .7)
            pon(im, e, W * .76, H * y + 150, a)
        return bgra(im)
    return fn


def contador(desde, hasta, etiqueta_=None, x=.5, y=.42, esc=22, color=AMARILLO, dur_cuenta=1.6):
    et = halo(tx(etiqueta_, 5, BLANCO), 7, .7) if etiqueta_ else None

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .25, .4)
        t0 = _m(marcas, 0, 0)
        n = int(round(desde + (hasta - desde) * suave((dt - t0) / dur_cuenta)))
        c = halo(tx(str(n), esc, color), 12, .75)
        pon(im, c, W * x, H * y, a)
        if et:
            pon(im, et, W * x, H * y + c.height / 2 + 30, a)
        return bgra(im)
    return fn


def cuenta_marcas(etiqueta_, x=.86, y=.30, esc=14, color=ROJO, inicio=0):
    """marcador fijo que suma 1 en cada marca de la voz (con salto); etiqueta debajo."""
    et = halo(tx(etiqueta_, 4, BLANCO), 6, .75)
    et1 = halo(tx(etiqueta_.replace("TIMES", "TIME"), 4, BLANCO), 6, .75)   # «1 TIME REMOVED»

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        pas = [m for m in marcas if m <= dt]
        n = inicio + len(pas)
        e_ = et1 if n == 1 else et
        bump = 1 + .35 * (1 - suave((dt - pas[-1]) / .3)) if pas else 1
        c = halo(tx(str(n), esc, color), 10, .8)
        c = c.resize((int(c.width * bump), int(c.height * bump)), Image.NEAREST)
        pon(im, c, W * x, H * y, a)
        pon(im, e_, W * x, H * y + 14 * esc * .5 + 40, a)
        return bgra(im)
    return fn


def sello(texto, color=ROJO, x=.5, y=.5, esc=14, giro=-10):
    s = halo(tx(texto, esc, color), 10, .8).rotate(giro, expand=True, resample=Image.NEAREST)

    def fn(dt, dur, marcas):
        im = lienzo()
        k = suave(dt / .18)
        e = 1.8 - .8 * k
        p = s.resize((int(s.width * e), int(s.height * e)), Image.NEAREST)
        pon(im, p, W * x, H * y, k * suave((dur - dt) / .35))
        return bgra(im)
    return fn


def linea_tiempo(puntos, x0=.12, x1=.88, y=.62, esc=3, titulo_=None):
    """regla de bloques de piedra con fechas: puntos = [(posición 0-1, fecha, texto, color)], cada una en su marca."""
    bloque = grande(textura("block/stone.png").crop((0, 0, 16, 16)), 3)
    tt = placa_tx(titulo_, 5, AMARILLO) if titulo_ else None

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        n = int((W * (x1 - x0)) / bloque.width)
        k = suave(dt / .6)
        fondo = Image.new("RGBA", (int(W * (x1 - x0) + 120), 570), (0, 0, 0, int(200 * a)))   # placa: se lee sobre cualquier clip (§R72)
        im.alpha_composite(fondo, (int(W * x0 - 60), int(H * y - 360)))
        for i in range(int(n * k)):
            pon(im, bloque, W * x0 + i * bloque.width, H * y, a, centro=False)
        if tt:
            pon(im, tt, W / 2, H * y - 300, a)
        for i, (pos, fecha, texto, col) in enumerate(puntos):
            t0 = _m(marcas, i, .6 + i * 1.2)
            q = suave((dt - t0) / .3)
            if q <= 0:
                continue
            px = W * (x0 + (x1 - x0) * pos)
            d = ImageDraw.Draw(im)
            d.rectangle((px - 6, H * y - 70 * q, px + 6, H * y), fill=col + (int(255 * a),))
            f = halo(tx(fecha, esc + 1, col), 6, .75)
            pon(im, f, px, H * y - 100 - f.height / 2, a * q)
            s = halo(tx(texto, esc + 1, BLANCO), 6, .75)
            pon(im, s, px, H * y + bloque.height + 40 + (i % 2) * 50, a * q)     # renglones alternos: no se pisan
        return bgra(im)
    return fn


def cartel(lineas, madera="oak", x=.5, y=.45, esc=18, tinta=(0, 0, 0)):
    """cita en un cartel de madera del juego (textura entity/signs/<madera>.png, cara frontal 24×12)."""
    t = textura(f"entity/signs/{madera}.png").crop((2, 2, 26, 14))
    base = t.resize((24 * esc * 4 // 3, 12 * esc * 4 // 3), Image.NEAREST)
    palo = textura(f"entity/signs/{madera}.png").crop((0, 16, 2, 30)).resize((2 * esc, 14 * esc), Image.NEAREST)
    textos = [tx(s, max(2, esc // 3), tinta, sombra=tinta != (0, 0, 0)) for s in lineas]

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        c = Image.new("RGBA", (base.width, base.height + palo.height), (0, 0, 0, 0))
        c.alpha_composite(palo, (base.width // 2 - palo.width // 2, base.height))
        c.alpha_composite(base, (0, 0))
        n = int(sum(len(s) for s in lineas) * clamp((dt - .3) / 1.4))
        yy = base.height / 2 - sum(q.height for q in textos) / 2
        for s, q in zip(lineas, textos):
            if n <= 0:
                break
            m = min(len(s), n)
            r = tx(s[:m], max(2, esc // 3), tinta, sombra=tinta != (0, 0, 0))
            c.alpha_composite(r, (int(base.width / 2 - q.width / 2), int(yy)))
            yy += q.height
            n -= len(s)
        g = (1 - suave(dt / .35)) * -8
        c = c.rotate(g, expand=True, resample=Image.NEAREST)
        pon(im, c, W * x, H * y, a)
        return bgra(im)
    return fn


def etiqueta(texto, x=.5, y=.3, esc=5, opaco=120):
    """nametag del juego: caja negra translúcida con el nombre blanco, aparece con un pop."""
    t = tx(texto, esc, BLANCO, sombra=False)
    c = Image.new("RGBA", (t.width + 4 * esc, t.height + esc), (0, 0, 0, opaco))
    c.alpha_composite(t, (2 * esc, 0))

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .15, .3)
        e = 1 + .2 * (1 - suave(dt / .2))
        pon(im, c.resize((int(c.width * e), int(c.height * e)), Image.NEAREST), W * x, H * y, a)
        return bgra(im)
    return fn


def boton(texto, x=.5, y=.62, ancho=200, esc=5, t_luz=.6, t_clic=1.2):
    """botón del menú (widget/button): se ilumina al pasar el cursor y se hunde al pulsar."""
    def hacer(nombre):
        b = textura(f"gui/sprites/widget/{nombre}.png")
        izq, der = b.crop((0, 0, 3, b.height)), b.crop((b.width - 3, 0, b.width, b.height))
        cen = b.crop((3, 0, b.width - 3, b.height)).resize((ancho - 6, b.height), Image.NEAREST)
        o = Image.new("RGBA", (ancho, b.height), (0, 0, 0, 0))
        o.paste(izq, (0, 0)), o.paste(cen, (3, 0)), o.paste(der, (ancho - 3, 0))
        return grande(o, esc)
    nb, nl = hacer("button"), hacer("button_highlighted")
    t = tx(texto, esc, BLANCO)
    ta = tx(texto, esc, AMARILLO)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        luz = dt >= _m(marcas, 0, t_luz)
        clic = _m(marcas, 1, t_clic) <= dt < _m(marcas, 1, t_clic) + .25
        b = (nl if luz else nb).copy()
        b.alpha_composite(ta if luz else t, (b.width // 2 - t.width // 2, b.height // 2 - t.height // 2 + (esc if clic else 0)))
        pon(im, b, W * x, H * y + (esc if clic else 0), a)
        return bgra(im)
    return fn


def captura(fondo, ojos=True, x=.5, y=.5, ancho=1100, marco=12):
    """una captura del juego como foto (marco blanco que cae); `ojos` = dos píxeles blancos en la esquina."""
    f = Image.open(fondo).convert("RGBA") if isinstance(fondo, str) else fondo
    f = f.resize((ancho, int(ancho * f.height / f.width)), Image.LANCZOS)
    if ojos:
        d = ImageDraw.Draw(f)
        e = max(6, ancho // 110)
        for dx in (0, e * 3):
            d.rectangle((ancho * .12 + dx, f.height * .72, ancho * .12 + dx + e, f.height * .72 + e), fill=(255, 255, 255, 255))
    o = Image.new("RGBA", (f.width + 2 * marco, f.height + 2 * marco), (235, 235, 235, 255))
    o.alpha_composite(f, (marco, marco))

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        g = (1 - suave(dt / .45)) * 9 - 2
        p = o.rotate(g, expand=True, resample=Image.BICUBIC)
        pon(im, p, W * x, H * y - (1 - suave(dt / .45)) * 80, a)
        return bgra(im)
    return fn


# ------------------------------------------------------------------------------------------------ v2 (15-dic noche, §R48)
def revuelto(revuelto_, claro, x=.5, y=.40, esc=9, color=ROJO, titulo_=None):
    """texto REVUELTO que se ordena letra a letra en `claro` (la creepypasta «Wake Up» escondida en la web «Him»):
    cada letra baraja caracteres al azar y se fija de izquierda a derecha entre marcas[0] y marcas[0] + 1,4 s."""
    import random as _r
    letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    n = max(len(revuelto_), len(claro))
    revuelto_, claro = revuelto_.ljust(n), claro.ljust(n)
    tt = placa_tx(titulo_, 5, (235, 235, 235)) if titulo_ else None

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        t0 = _m(marcas, 0, .6)
        R = _r.Random(int(dt * 14))
        s = ""
        for i in range(n):
            fija = t0 + 1.4 * i / max(1, n - 1)
            if dt >= fija:
                s += claro[i]
            elif dt >= t0 - .5 and revuelto_[i] != " ":
                s += R.choice(letras)
            else:
                s += revuelto_[i]
        lleno = dt >= t0 + 1.4
        t = tx(s, esc, color if lleno else BLANCO)
        pl = Image.new("RGBA", (t.width + 8 * esc, t.height + 4 * esc), (0, 0, 0, 215))
        pl.alpha_composite(t, (4 * esc, 2 * esc))
        k = 1 + .08 * (1 - suave((dt - t0 - 1.4) / .3)) if lleno else 1
        if k > 1.001:
            pl = pl.resize((int(pl.width * k), int(pl.height * k)), Image.NEAREST)
        pon(im, pl, W * x, H * y, a)
        if tt:
            pon(im, tt, W * x, H * y - pl.height / 2 - 34, a)
        return bgra(im)
    return fn


def encuesta(pregunta, opciones, x=.5, y=.46, esc=4, ancho=980, dur_barra=1.4):
    """encuesta con la interfaz del juego: panel de menú, cada opción = barra de bloques (verde/roja) que se llena hasta su
    % en la marca de la voz; el % cuenta a la par. opciones = [(texto, pct, color)]."""
    q = tx(pregunta, esc + 1, AMARILLO)
    alto = 90 + q.height + len(opciones) * 110
    base = panel(ancho, alto)
    base.alpha_composite(q, ((ancho - q.width) // 2, 34))
    bl = {c: grande(textura(f"block/{c}.png").crop((0, 0, 16, 16)), 2) for c in ("lime_concrete", "red_concrete")}

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        p = base.copy()
        for i, (txt, pct, col) in enumerate(opciones):
            yy = 60 + q.height + i * 110
            et_ = tx(txt, esc)
            p.alpha_composite(et_, (40, yy))
            k = suave((dt - _m(marcas, i, .6 + i * .5)) / dur_barra)
            lleno = int((ancho - 300) * pct / 100 * k)
            b = bl["lime_concrete" if col == VERDE else "red_concrete"]
            for xx in range(0, lleno, b.width):
                trozo = b.crop((0, 0, min(b.width, lleno - xx), b.height))
                p.alpha_composite(trozo, (40 + xx, yy + et_.height + 8))
            n = tx(f"{pct * k:.1f}%", esc, col)
            p.alpha_composite(n, (ancho - 40 - n.width, yy + et_.height + 8))
        pon(im, p, W * x, H * y, a)
        return bgra(im)
    return fn


def redactado(pregunta, respuesta, tapa="REDACTED", x=.5, y=.44, esc=4, ancho=1100):
    """pregunta de una FAQ oficial; la respuesta llega tapada por una barra negra que se cierra de izquierda a derecha y
    estampa `tapa` (marcas[0] = la barra, marcas[1] = el sello)."""
    q = tx(pregunta, esc + 1, AMARILLO)
    r = tx(respuesta, esc)
    alto = q.height + r.height + 150
    base = panel(ancho, alto)
    base.alpha_composite(tx("FAQ", esc, GRIS), (40, 28))
    base.alpha_composite(q, (40, 28 + 40))
    yr = 28 + 40 + q.height + 40
    sel = halo(tx(tapa, esc + 4, ROJO), 6, .8).rotate(-4, expand=True, resample=Image.NEAREST)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        p = base.copy()
        p.alpha_composite(r, (40, yr))
        k = suave((dt - _m(marcas, 0, .8)) / .5)
        if k > 0:
            d = ImageDraw.Draw(p)
            d.rectangle((34, yr - 8, 34 + int((ancho - 68) * k), yr + r.height + 8), fill=(0, 0, 0, 255))
        ks = suave((dt - _m(marcas, 1, 1.5)) / .18)
        if ks > 0:
            e = 1.6 - .6 * ks
            ss = sel.resize((int(sel.width * e), int(sel.height * e)), Image.NEAREST)
            pon(p, ss, ancho / 2, yr + r.height / 2, ks)
        pon(im, p, W * x, H * y, a)
        return bgra(im)
    return fn


if __name__ == "__main__":                                  # hoja de prueba: python nucleo/mg_mc.py
    prueba = [("titulo", titulo("HEROBRINE", "1 forum post · 2010"), 1.5, 3),
              ("toast", toast("Advancement Made!", "White Eyes"), 1.0, 3), ("libro", libro("Someone made a story about "
               "your brother. Herobrine.", "- a fan"), 2.5, 4), ("cara8", cara8(titulo_="WHITE EYES"), 2.4, 3.2),
              ("changelog", changelog([("Beta 1.6.6", "Removed Herobrine"), ("Beta 1.7", "Removed Herobrine")]), 2.4, 4),
              ("foro", foro("He's real", "Copeland", "Aug 30, 2010", "Skip to the last 2 minutes. He's real.", tacha=1.2,
                            sello_=("HOAX", ROJO)), 1.8, 3), ("cartel", cartel(["Well,", "who knows?"]), 2.0, 3),
              ("boton", boton("Subscribe"), 1.0, 3), ("linea", linea_tiempo([(.2, "AUG 13", "Alpha 1.1.0", AQUA),
                                                                             (.7, "AUG 19", "the story", AMARILLO)]), 3, 4),
              ("ahora", ahora_suena("Now Playing: C418 - 13"), 1.0, 3), ("chat", chat(["<Notch> there's no white eyed creepy",
                                                                                     "<Notch> mob like that"]), 2.0, 3),
              ("revuelto", revuelto("KAWE PU", "WAKE UP", titulo_="him.html"), 2.4, 3.2),
              ("encuesta", encuesta("Is Herobrine real?", [("Yes", 63.7, VERDE), ("No", 36.3, ROJO)]), 2.6, 3.2),
              ("redactado", redactado("Is Herobrine in this game too?", "Herobrine is not in Minecraft Earth."), 2.2, 3)]
    hoja = Image.new("RGB", (4 * 480, ((len(prueba) + 3) // 4) * 270), (60, 90, 60))
    for i, (n, fn, t, d) in enumerate(prueba):
        c = Image.new("RGBA", (W, H), (70, 110, 70, 255))
        b = Image.fromarray(cv2.cvtColor(fn(t, d, []), cv2.COLOR_BGRA2RGBA))
        c.alpha_composite(b)
        hoja.paste(c.convert("RGB").resize((480, 270)), ((i % 4) * 480, (i // 4) * 270))
    out = os.path.join(os.path.dirname(AQUI), "videos", "mc_herobrine", "previews", "_mg_mc.jpg")
    hoja.save(out, quality=85)
    print(out)


# ================================================================================================ mc_farlands (19-dic-2026)
# Piezas nuevas (§R48): f3 (pantalla de depuración con coordenadas que corren y TIEMBLAN), splash (texto amarillo del menú
# que late junto al logo), viaje (barra de 12,5 M de bloques: Steve + Wolfie avanzan y los hitos del temblor se encienden),
# bits (entero de 32 bits en bloques: se llena y se ATORA en el techo), args_java (campo de argumentos de Java que se escribe).
def _cara_steve(lado):
    return textura("entity/player/wide/steve.png").crop((8, 8, 16, 16)).resize((lado, lado), Image.NEAREST)


def _cara_lobo(lado):
    return textura("entity/wolf/wolf_tame.png").crop((4, 4, 10, 10)).resize((lado, lado), Image.NEAREST)


def _num(n):
    return f"{int(n):,}"


def f3(x_de, x_a, z=0.0, version="Minecraft Beta 1.7.3", dur_cuenta=2.5, temblor_desde=4096, esc=5, x0=24, y0=24):
    """pantalla F3 de la Beta (arriba a la izq.): la X corre de x_de a x_a en dur_cuenta (desde la marca 0) y el texto
    TIEMBLA a saltos con amplitud que se dobla con la distancia (como el jitter real: leve a 4 096, un bloque a 8 388 608)."""
    cab = tx(f"{version} (60 fps, 0 chunk updates)", esc, BLANCO)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .15, .3)
        t0 = _m(marcas, 0, 0)
        xv = x_de + (x_a - x_de) * suave((dt - t0) / dur_cuenta)
        lineas = [cab, tx(f"x: {xv:,.5f}", esc, BLANCO), tx("y: 72.62000", esc, BLANCO), tx(f"z: {z:,.5f}", esc, BLANCO)]
        p = Image.new("RGBA", (max(l.width for l in lineas) + 24, 12 + 11 * esc * len(lineas)), (0, 0, 0, 150))
        for i, l in enumerate(lineas):
            p.alpha_composite(l, (12, 6 + i * 11 * esc))
        amp = 0
        if abs(xv) > temblor_desde:
            amp = min(24, max(0, (np.log2(abs(xv)) - np.log2(temblor_desde)) * 2.2))
        q = int(dt * 12)                                   # salta 12 veces por segundo, a saltos (no suave)
        rng = np.random.default_rng(q)
        dx, dy = (rng.integers(-1, 2, 2) * amp).tolist() if amp else (0, 0)
        pon(im, p, x0 + dx, y0 + dy, a, centro=False)
        return bgra(im)
    return fn


def splash(texto, x=.5, y=.34, logo=True, esc=7):
    """el menú principal: logo MINECRAFT y el texto amarillo de bienvenida girado −20° que LATE (como el juego)."""
    lg = textura("gui/title/minecraft.png")
    lg = lg.resize((lg.width * 7 // 8, lg.height * 7 // 8), Image.NEAREST)
    s0 = halo(tx(texto, esc, AMARILLO), 6, .8).rotate(20, expand=True, resample=Image.NEAREST)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        cx, cy = W * x, H * y
        if logo:
            pon(im, halo(lg, 10, .6) if False else lg, cx, cy, a)
        t0 = _m(marcas, 0, .35)
        e = (1.8 - abs(np.sin((dt - t0) * 2 * np.pi)) * .1) / 1.8 * suave((dt - t0) / .2) * 1.15
        if e > .02:
            p = s0.resize((max(1, int(s0.width * e)), max(1, int(s0.height * e))), Image.NEAREST)
            px = min(cx + lg.width * .36, W - p.width / 2 - 30)     # 19-dic: un splash largo no se sale del cuadro
            pon(im, p, px, min(cy + lg.height * .42, H - p.height / 2 - 30), a)
        return bgra(im)
    return fn


def viaje(hitos, total=12550821, titulo_="FAR LANDS OR BUST", y=.70, x0=.08, x1=.92, esc=4, dur_paso=.8, inicio=0):
    """barra de bloques de pasto de 0 a `total`; Steve + Wolfie avanzan hito por hito (uno por marca de la voz); cada hito =
    (bloques, «etiqueta»); al pasar se enciende su bandera. El muro de las Far Lands (piedra con hoyos) espera al final."""
    pasto, piedra = textura("block/grass_block_side.png"), textura("block/stone.png")
    lado = 40
    caras = (_cara_steve(84), _cara_lobo(70))
    cab = placa_tx(titulo_, 5, AMARILLO)
    muro = Image.new("RGBA", (lado * 2, lado * 5))
    rng = np.random.default_rng(7)
    for i in range(2):
        for j in range(5):
            muro.alpha_composite(piedra.resize((lado, lado), Image.NEAREST), (i * lado, j * lado))
            if rng.random() < .35:
                ImageDraw.Draw(muro).rectangle((i * lado + 8, j * lado + 10, i * lado + 30, j * lado + 28), fill=(10, 10, 14, 255))

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        X0, X1, Y = W * x0, W * x1, H * y
        n = int((X1 - X0) // lado)
        for i in range(n):
            pon(im, pasto.resize((lado, lado), Image.NEAREST), X0 + i * lado, Y, a, centro=False)
        pon(im, muro, X1 + 4, Y - muro.height + lado, a, centro=False)
        pon(im, cab, (X0 + X1) / 2, Y - 250, a)
        # avance: interpola entre hitos según las marcas
        pos, k = inicio, 0
        for i, (b, _) in enumerate(hitos):
            tm = _m(marcas, i, .6 + i * 1.2)
            if dt >= tm:
                pos_prev = hitos[i - 1][0] if i else inicio
                pos = pos_prev + (b - pos_prev) * suave((dt - tm) / dur_paso)
                k = i + 1
        fx_ = X0 + (X1 - X0) * pos / total
        for i, (b, et) in enumerate(hitos):
            hx = X0 + (X1 - X0) * b / total
            on = i < k
            d = ImageDraw.Draw(im)
            d.rectangle((hx - 3, Y - 70, hx + 3, Y), fill=(255, 255, 85, int(255 * a)) if on else (90, 90, 90, int(200 * a)))
            if on:
                e_ = placa_tx(et, 4, AMARILLO)
                pon(im, e_, hx, Y + lado + 30 + (i % 2) * 44, a * suave((dt - _m(marcas, i, 0)) / .3))
        salto = abs(np.sin(dt * 9)) * 6
        pon(im, caras[1], fx_ - 80, Y - 40 - salto, a)
        pon(im, caras[0], fx_, Y - 50 - abs(np.sin(dt * 9 + 1.3)) * 6, a)
        cnt = halo(tx(_num(pos) + " blocks", 5, BLANCO), 6, .8)
        pon(im, cnt, (X0 + X1) / 2, Y - 170, a)
        return bgra(im)
    return fn


def bits(n=32, y=.46, titulo_="32-BIT WHOLE NUMBER", dur_llenar=2.6, esc=4):
    """el entero de 32 bits en bloques: el número sube y los bits se encienden (oro = 1, piedra = 0); al llegar a
    2,147,483,647 los 31 bits quedan en oro, el número se ATORA y parpadea en rojo «MAX» (desde la marca 1)."""
    oro, piedra, rojo = (textura(f"block/{b}.png") for b in ("gold_block", "stone", "redstone_block"))
    lado = 48
    cab = placa_tx(titulo_, 5, AMARILLO)
    tope = 2 ** 31 - 1

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        t0, t_max = _m(marcas, 0, 0), _m(marcas, 1, None)
        f = suave((dt - t0) / dur_llenar)
        v = int(tope * f ** 3) if f < 1 else tope
        ancho = n * lado
        X0 = W / 2 - ancho / 2
        for i in range(n):
            bit = (v >> (n - 1 - i)) & 1 if i else 0                   # el primero = signo (siempre 0)
            tex = rojo if i == 0 else (oro if bit else piedra)
            pon(im, tex.resize((lado - 4, lado - 4), Image.NEAREST), X0 + i * lado, H * y, a, centro=False)
        pon(im, cab, W / 2, H * y - 70, a)
        roj = t_max is not None and dt >= t_max
        col = ROJO if roj and int(dt * 4) % 2 == 0 else BLANCO
        num = halo(tx(_num(v), 9, col), 8, .8)
        pon(im, num, W / 2, H * y + lado + 90, a)
        if roj:
            s = halo(tx("MAX - IT STOPS GROWING", 5, ROJO), 6, .8)
            pon(im, s, W / 2, H * y + lado + 180, a * suave((dt - t_max) / .25))
        return bgra(im)
    return fn


def args_java(texto, titulo_="JVM ARGUMENTS", resalta="ENABLE_FARLANDS", x=.5, y=.40, esc=4, cps=28):
    """campo de texto del lanzador: los argumentos de Java se escriben letra a letra (desde la marca 0) con cursor; al
    terminar, la palabra `resalta` se pone amarilla."""
    cab = tx(titulo_, esc + 1, AMARILLO)
    w = max(1100, tx(texto, esc).width + 80)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        t0 = _m(marcas, 0, .3)
        k = int(clamp((dt - t0) * cps, 0, len(texto)))
        p = panel(w, 190)
        p.alpha_composite(cab, (30, 22))
        campo = Image.new("RGBA", (w - 60, 70), (0, 0, 0, 255))
        ImageDraw.Draw(campo).rectangle((0, 0, w - 61, 69), outline=(160, 160, 160, 255), width=3)
        hecho = k >= len(texto)
        if hecho and resalta in texto:
            i = texto.index(resalta)
            partes = [(texto[:i], BLANCO), (resalta, AMARILLO), (texto[i + len(resalta):], BLANCO)]
        else:
            partes = [(texto[:k], BLANCO)]
        xx = 16
        for s, c in partes:
            if s:
                t = tx(s, esc, c)
                campo.alpha_composite(t, (xx, 22))
                xx += t.width
        if int(dt * 2.5) % 2 == 0:
            campo.alpha_composite(tx("_", esc, BLANCO), (xx + 2, 22))
        p.alpha_composite(campo, (30, 90))
        pon(im, p, W * x, H * y, a)
        return bgra(im)
    return fn


# =========================================================================== EDICIÓN GRANDE [Ajolote, 23-dic-2026]
# Los datos se leían en monitor y no en celular: toast y subtítulos van a esc 4 = 9 px en la hoja de 640×360. Estas piezas son
# la versión para el dato que IMPORTA del beat; las de arriba no cambian. Doc y cuándo usar cada una: estilo_atlas3d.md §11.5.
def _bloque(nombre, lado):
    t = textura(f"block/{nombre}.png").crop((0, 0, 16, 16)).convert("RGBA")
    return t.resize((lado, lado), Image.NEAREST)


def _tinte(im, k):
    a = np.asarray(im).astype(np.float32).copy()
    a[..., :3] = np.clip(a[..., :3] * k, 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def rotulo(grande_, chico=None, icono="item/writable_book.png", x=.045, y=.70, esc=9, color=BLANCO, color2=AMARILLO, max_ancho=.80):
    """el dato del beat en grande: casilla del inventario con su objeto (cae y rebota) y placa opaca que se abre desde ella.
    y = centro; .70 deja libre la barra de objetos del clip. Si el texto no cabe en `max_ancho`, baja la letra sola."""
    while esc > 5 and tx(grande_, esc).width > W * max_ancho - 220:
        esc -= 1
    g = tx(grande_, esc, color)
    s = tx(chico, max(5, round(esc * .62)), color2) if chico else None
    alto = max(184, g.height + (s.height + 8 if s else 0) + 40)
    ancho = max(g.width, s.width if s else 0) + 70
    base = panel(ancho, alto, 238)
    y0 = (alto - g.height - (s.height + 4 if s else 0)) // 2
    base.alpha_composite(g, (34, y0))
    if s:
        base.alpha_composite(s, (34, y0 + g.height + 4))
    ranura = Image.new("RGBA", (alto, alto), (139, 139, 139, 255))        # colores de la casilla del juego
    d = ImageDraw.Draw(ranura)
    b = max(8, alto // 18)
    d.rectangle((0, 0, alto, b), fill=(55, 55, 55, 255)); d.rectangle((0, 0, b, alto), fill=(55, 55, 55, 255))
    d.rectangle((0, alto - b, alto, alto), fill=(255, 255, 255, 255)); d.rectangle((alto - b, 0, alto, alto), fill=(255, 255, 255, 255))
    ic = icono if isinstance(icono, Image.Image) else textura(icono).crop((0, 0, 16, 16))
    k = (alto - 4 * b) // 16
    ic = ic.resize((16 * k, 16 * k), Image.NEAREST)
    m = (alto - ic.width) // 2

    def fn(dt, dur, marcas):
        im = lienzo()
        a = clamp(dt / .12) * suave((dur - dt) / .3)
        px, py = int(W * x), int(H * y - alto / 2)
        abre = suave((dt - .12) / .34)
        if abre > 0:
            pon(im, base.crop((int(ancho * (1 - abre)), 0, ancho, alto)), px + alto - 3, py, a, False)
        r = ranura.copy()
        q = clamp(dt / .26)
        cae = (1 - q * q) * alto + (abs(np.sin(clamp((dt - .26) / .2) * np.pi)) * 14 if q >= 1 else 0)
        capa = Image.new("RGBA", r.size, (0, 0, 0, 0))
        capa.paste(ic, (m, int(m - cae)))
        r.alpha_composite(capa)
        pon(im, r, px, py, a, False)
        return bgra(im)
    return fn


def cifra(hasta, etiqueta_=None, desde=0, bloque="gold_block", x=.5, y=.40, lado=26, dur_cuenta=1.3, prefijo="", sufijo="", max_ancho=.86):
    """la cifra del video construida con bloques (textura del juego, canto y sombra): cuenta hasta `hasta` y cada dígito que se
    queda fijo cae a su sitio. 1 o 2 por video. marcas[0] = cuándo empieza a contar. Prefijo y sufijo solo ASCII."""
    final = f"{prefijo}{int(hasta):,}{sufijo}"
    while L.ancho(final) * lado > W * max_ancho:
        lado -= 1
    tb, can = _bloque(bloque, lado), max(3, lado // 3)
    luz = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
    ImageDraw.Draw(luz).rectangle((0, 0, lado - 1, max(1, lado // 12)), fill=(255, 255, 255, 80))
    tb = Image.alpha_composite(tb, luz)
    cache = {}

    def glifo(c):
        if c not in cache:
            m = np.asarray(tx(c, 1, BLANCO, sombra=False).getchannel("A")) > 99
            h, w = m.shape
            cara = Image.new("RGBA", (w * lado + can, h * lado + can), (0, 0, 0, 0))
            for j in range(h):
                for i in range(w):
                    if m[j, i]:
                        cara.paste(tb, (i * lado, j * lado))
            sal = Image.new("RGBA", cara.size, (0, 0, 0, 0))
            canto = _tinte(cara, .42)
            for k in range(can, 0, -1):
                sal.alpha_composite(canto.crop((0, 0, cara.width - k, cara.height - k)), (k, k))
            sal.alpha_composite(cara)
            cache[c] = sal
        return cache[c]
    et = placa_tx(etiqueta_, 8, BLANCO) if etiqueta_ else None
    total = L.ancho(final) * lado
    alto = glifo("0").height

    def fn(dt, dur, marcas):
        im = lienzo()
        a = clamp(dt / .15) * suave((dur - dt) / .3)
        t0 = _m(marcas, 0, 0)
        p = clamp((dt - t0) / dur_cuenta)
        n = int(round(desde + (hasta - desde) * (1 - (1 - p) ** 3)))
        num = f"{n:,}".rjust(len(f"{int(hasta):,}"))
        s = prefijo + num + sufijo
        sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        xx, piezas = W * x - total / 2, []
        for i, c in enumerate(s):
            w = L.ancho(final[i]) * lado
            if c != " ":
                fijo = t0 + dur_cuenta * (.55 + .45 * (i + 1) / len(s))
                salto = -46 * (1 - clamp((dt - fijo) / .16)) if dt >= fijo and dt - fijo < .16 else 0
                piezas.append((glifo(c), int(xx), int(H * y - alto / 2 + salto)))
            xx += w
        for g, gx, gy in piezas:
            o = Image.new("RGBA", g.size, (0, 0, 0, 0))
            o.putalpha(g.getchannel("A").point(lambda v: int(v * .62)))
            sombra.alpha_composite(o, (max(0, gx + 10), max(0, gy + 14)))
        im = sombra
        for g, gx, gy in piezas:
            im.alpha_composite(g, (max(0, gx), max(0, gy)))
        if et:
            k = suave((dt - t0 - .15) / .3)
            pon(im, et, W * x, H * y + alto / 2 + 62, k)
        if a < 1:
            im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        return bgra(im)
    return fn


def escala(filas, titulo_=None, unidad="", y=.5, dur_paso=.9, ancho=1560):
    """comparación A ESCALA REAL con barras de bloques: filas = [(nombre, valor, bloque)], 2-4. La barra más larga = el valor
    mayor y las demás en su proporción exacta (nunca se redondea a favor). marcas[i] = la palabra que nombra la fila i."""
    mayor = max(f[1] for f in filas)
    alto_f, lado = 176, 64
    P = panel(ancho, 70 + (88 if titulo_ else 0) + alto_f * len(filas), 240)
    y0 = 40
    if titulo_:
        t = tx(titulo_, 8, AMARILLO)
        P.alpha_composite(t, ((ancho - t.width) // 2, 20)); y0 = 124
    vals = [tx(f"{f[1]:,}{' ' + unidad if unidad else ''}", 7, AMARILLO) for f in filas]
    noms = [tx(f[0], 7, BLANCO) for f in filas]
    util = ancho - 90
    barras = []
    for f in filas:
        b = _bloque(f[2], lado)
        tira = Image.new("RGBA", (util, lado))
        for i in range(0, util, lado):
            tira.paste(b, (i, 0))
        barras.append(tira)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .2, .3)
        p = P.copy()
        for i, f in enumerate(filas):
            t0 = _m(marcas, i, .3 + i * dur_paso)
            if dt < t0:
                continue
            k = 1 - (1 - clamp((dt - t0) / dur_paso)) ** 3
            yy = y0 + i * alto_f
            pon(p, noms[i], 45, yy, clamp((dt - t0) / .15), False)
            v = vals[i] if k > .995 else tx(f"{int(f[1] * k):,}{' ' + unidad if unidad else ''}", 7, AMARILLO)
            pon(p, v, ancho - 45 - v.width, yy, 1, False)
            w = max(3, int(round(util * f[1] / mayor * k)))
            p.paste((215, 215, 225, 255), (41, yy + 76, 49 + w, yy + 84 + lado))      # filo claro: la obsidiana no se pierde en la placa
            p.paste(barras[i].crop((0, 0, w, lado)), (45, yy + 80))
        pon(im, p, W / 2, H * y, a)
        return bgra(im)
    return fn


def corte(bloques=("dirt", "stone", "deepslate"), semilla=3):
    """TRANSICIÓN: una pared de bloques cae por columnas, tapa la pantalla justo a la mitad de su duración y sigue de largo.
    El cambio de plano (clip ↔ Atlas) va en el centro: de = corte − .4, a = corte + .4. Va encima de todo."""
    lado, nx = 120, W // 120
    r = np.random.default_rng(semilla)
    tb = [[_tinte(_bloque(b, lado), k) for k in (.80, .90, 1.0)] for b in bloques]
    pasto = _bloque("grass_block_side", lado)
    extra = 3
    tiras = []
    for i in range(nx):
        n = H // lado + 2 * extra
        t = Image.new("RGBA", (lado, n * lado), (0, 0, 0, 0))
        arr, aba = int(r.integers(0, extra + 1)), int(r.integers(0, extra + 1))
        for j in range(arr, n - aba):
            fr = clamp((j - arr) / (n - aba - arr)) * len(bloques) + r.uniform(-.35, .35)
            b = pasto if j == arr and bloques[0] == "dirt" else tb[int(clamp(fr, 0, len(bloques) - 1))][int(r.integers(0, 3))]
            t.paste(b, (0, j * lado))
        tiras.append(t)
    des = r.uniform(0, 1, nx)

    def fn(dt, dur, marcas):
        im = lienzo()
        for i, t in enumerate(tiras):
            q = dt / dur * 2 - 1                                    # −1 entra · 0 tapa todo · 1 ya salió
            d = .30 * des[i]
            u = (clamp((q + 1) / (1 - .12 - d) - 0) - 1) if q < 0 else clamp((q - .12 - d * .6) / (1 - .12 - d * .6))
            off = -(-u) ** 1.6 if u < 0 else u ** 1.8
            yy = int(-extra * lado + off * (H + 2 * extra * lado))
            sup = max(0, -yy)
            if sup < t.height and yy < H:
                im.paste(t.crop((0, sup, lado, min(t.height, sup + H - max(yy, 0)))), (i * lado, max(yy, 0)))
        return bgra(im)
    return fn
