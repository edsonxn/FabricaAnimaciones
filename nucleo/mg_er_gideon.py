# -*- coding: utf-8 -*-
"""ANIMACIONES NUEVAS de er_gideon_atrocidades (Runa Caída, 31-dic-2026; §R48). Hermano de nucleo/mg_er.py: usa sus letras, su panel y su
oro. Módulo aparte porque mg_er.py ya pasa de 10 mil líneas.
  interruptor_inutil(filas)       tres hechizos y dos palancas por fila: la de «Se lo contaste» sube y baja y no pasa nada; la de «Lo venciste»
                                  prende el hechizo; al final la otra se descuelga: no tenía cable
  dia_que_lo_supo(paradas)        camino de tu partida; la ficha «Se enteró» vaga en la niebla sin encajar; «Te lo contó» cae y se clava
  frasco_marioneta(...)           el frasco no lo dice, Seluvis tampoco; al decir él la palabra bajan hilos y cuelga la marioneta
  tarifa_informes(filas)          libro de cuentas: lo que le diste, lo que te pagó, sello PAGADO; la última casilla se queda en blanco
  ojos_omnisciente(...)           sus ojos encuentran a tres; el cuarto queda en la niebla hasta que llega TU hilo
Marcas = segundos relativos (nucleo/secuencia_fx.py). Prueba sin GPU: videos/er_gideon_atrocidades/_hoja_efectos.py
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from mg_er import (AMBAR, GRIS, ORO, ORO_OSC, PERGAMINO, _ajustar, _bgra, _con_alfa, _cruceta, _eo, _filete, _halo, _icono, _palomita, _pon,
                   _remate, _sello_txt, _spr, _texto, _titulo_mg, fuente)

SANGRE, CLARO = (214, 58, 44), (246, 236, 208)


def _panel(w, h):
    """Panel OPACO (§R72) con filete: el clip de abajo no se transparenta."""
    M = 50
    im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((M - 6, M - 6, M + w + 6, M + h + 6), 30, fill=255)
    f = Image.new("RGBA", im.size, (11, 10, 8, 255))
    f.putalpha(m.filter(ImageFilter.GaussianBlur(10)))
    im.alpha_composite(f)
    ImageDraw.Draw(im).rounded_rectangle((M + 10, M + 10, M + w - 10, M + h - 10), 20, outline=ORO_OSC + (150,), width=2)
    return im, M


def _mk(marcas, defecto, n):
    m = [float(x) for x in marcas] if marcas else list(defecto)
    return m + [999.0] * (n - len(m))


def _cara(ruta, r, foco=(.5, .3), zoom=1.0):
    """Medallón redondo con la cara; `foco` = centro (0-1) del recorte."""
    i = Image.open(ruta).convert("RGBA")
    f = Image.new("RGBA", i.size, (24, 21, 17, 255))
    f.alpha_composite(i)
    lado = int(min(i.size) / zoom)
    x = int(max(0, min(i.width - lado, foco[0] * i.width - lado / 2)))
    y = int(max(0, min(i.height - lado, foco[1] * i.height - lado / 2)))
    c = f.crop((x, y, x + lado, y + lado)).resize((2 * r, 2 * r), Image.LANCZOS)
    m = Image.new("L", (4 * r, 4 * r), 0)
    ImageDraw.Draw(m).ellipse((4, 4, 4 * r - 5, 4 * r - 5), fill=255)
    c.putalpha(m.resize((2 * r, 2 * r), Image.LANCZOS))
    return c


def _aro(d, x, y, r, color, a, ancho=4):
    d.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), outline=tuple(color) + (int(a),), width=ancho)


# ------------------------------------------------------------------ 1 · los hechizos dependen de a quién mataste
def interruptor_inutil(filas, titulo="De dónde salen sus hechizos", rotulos=("Lo venciste", "Se lo contaste", "Te lo lanza"),
                       remate="La segunda ni siquiera tenía cable", w=1640, h=800):
    """filas = [(foto, nombre, foco, zoom)]. Marcas: 0-2 entra cada fila · 3 la 2.ª palanca sube y baja sin efecto · 4 baja la 1.ª y prende el
    hechizo · 5 la 2.ª se descuelga + remate."""
    cs = [_cara(f[0], 68, *(f[2:4])) for f in filas]
    cols = [(255, 128, 40), (232, 62, 58), (190, 24, 40)]

    def palanca(im, x, y, pos, vivo, a, cae=0.0):
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((x - 40, y - 62, x + 40, y + 62), 12, fill=(38, 34, 28, int(a)), outline=ORO_OSC + (int(a),), width=3)
        d.rounded_rectangle((x - 9, y - 44, x + 9, y + 44), 8, fill=(6, 5, 4, int(a)))
        if cae < 1:
            s = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
            e = ImageDraw.Draw(s)
            col = (250, 206, 110) if vivo else (150, 142, 126)
            yy = 75 + (-34 + 68 * pos)
            e.line((75, 75, 75, yy), fill=(120, 112, 98, 255), width=12)
            e.ellipse((51, yy - 24, 99, yy + 24), fill=col + (255,), outline=(20, 16, 12, 255), width=3)
            e.ellipse((60, yy - 17, 76, yy - 3), fill=(255, 250, 232, 170))
            s = _spr(s, 1, -150 * cae, a / 255 * (1 - max(0, cae - .6) / .4))
            _pon(im, s, x + 26 * cae, y + 330 * cae * cae)

    def fn(dt, dur, marcas):
        mk = _mk(marcas, [.4, 1.0, 1.6, 2.6, 6.0, 9.0], 6)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _titulo_mg(d, M, w, titulo, a0)
        xa, xb, xh = M + 720, M + 1030, M + 1400
        for x, t, k in ((xa, rotulos[0], ORO), (xb, rotulos[1], GRIS), (xh, rotulos[2], PERGAMINO)):
            _texto(d, (x, M + 126), t, fuente("b", 44), k if k != GRIS else (206, 198, 180), "mm", a0)
        for i, f in enumerate(filas):
            u = _eo((dt - mk[i]) / .5)
            if u <= 0:
                continue
            y, a = M + 244 + i * 164, 255 * u
            d = ImageDraw.Draw(im)
            on = _eo((dt - mk[4] - .32 * i) / .35)
            # cable de la primera palanca hasta el hechizo, por debajo de la segunda
            pts = [(xa + 40, y + 30), (xa + 90, y + 74), (xb, y + 78), (xh - 130, y + 74), (xh - 62, y + 14)]
            d.line(pts, fill=(74, 66, 52, int(a)), width=9, joint="curve")
            if on > 0:
                L = [math.dist(pts[k], pts[k + 1]) for k in range(4)]
                rest = sum(L) * on
                for k in range(4):
                    if rest <= 0:
                        break
                    q = min(1, rest / L[k])
                    p1 = tuple(pts[k][j] + (pts[k + 1][j] - pts[k][j]) * q for j in (0, 1))
                    d.line([pts[k], p1], fill=(255, 206, 110, 255), width=5)
                    rest -= L[k]
            cx = M + 130 - 60 * (1 - u)
            _pon(im, _con_alfa(cs[i], a), cx, y)
            d = ImageDraw.Draw(im)
            _aro(d, cx, y, 68, ORO, a)
            _texto(d, (cx + 108, y), f[1], fuente("b", 58), PERGAMINO, "lm", a)
            # 2.ª palanca: sube y baja en balde
            q = dt - mk[3] - .15 * i
            sube = .5 - .5 * math.cos(q * 4.2) if 0 < q and dt < mk[4] else 0.0
            cae = 0 if dt < mk[5] else min(1.0, (dt - mk[5] - .12 * i) / .75) if dt > mk[5] + .12 * i else 0
            palanca(im, xa, y, on, on > .5, a)
            palanca(im, xb, y, sube, False, a, max(0.0, cae))
            # hechizo
            v = on * (.88 + .12 * math.sin(dt * 11 + i))
            if on > 0:
                _halo(im, xh, y, 170, cols[i], 235 * v)
            d = ImageDraw.Draw(im)
            for k in range(9):                                        # lengua de fuego / sangre
                an = k * 2 * math.pi / 9 + dt * (.7 if on else 0)
                r0, r1 = 22, 36 + (26 + 8 * math.sin(dt * 9 + k * 2)) * on
                d.line((xh + math.cos(an) * r0, y + math.sin(an) * r0, xh + math.cos(an) * r1, y + math.sin(an) * r1),
                       fill=(cols[i] if on > .3 else (86, 80, 70)) + (int(a),), width=8)
            d.ellipse((xh - 24, y - 24, xh + 24, y + 24), fill=((255, 236, 190) if on > .5 else (58, 54, 48)) + (int(a),))
        _remate(im, (M + w / 2, M + h - 58), remate, 56, _eo((dt - mk[5] - .5) / .5), CLARO)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ 2 · no se sabe cuándo se enteró; sí cuándo te lo dijo
def dia_que_lo_supo(paradas, titulo="Los Dedos estaban rotos", suelta="Se enteró", clavada="Te lo contó", remate="Hasta ese día no te lo dijo",
                    w=1640, h=780):
    """paradas = [(foto, nombre, foco, zoom)], la última es donde te lo dijo. Marcas: 0 se dibuja el camino · 1 la ficha suelta se va ANTES del camino
    · 2 se va a la mitad · 3 cae «Te lo contó» en la última parada · 4 remate."""
    n = len(paradas)
    cs = [_cara(p[0], 88, *(p[2:4])) for p in paradas]

    def ficha(im, x, y, txt, col, a, ang=0, esc=1.0, duda=False):
        f = fuente("b", 50)
        tw = int(ImageDraw.Draw(im).textlength(txt, font=f)) + 64
        s = Image.new("RGBA", (tw, 128), (0, 0, 0, 0))
        e = ImageDraw.Draw(s)
        e.rounded_rectangle((3, 3, tw - 4, 88), 16, fill=(col if not duda else (62, 66, 76)) + (255,), outline=(250, 236, 200, 255) if not duda else (176, 182, 196, 255), width=3)
        e.polygon([(tw / 2 - 18, 87), (tw / 2 + 18, 87), (tw / 2, 124)], fill=(col if not duda else (62, 66, 76)) + (255,))
        e.text((tw / 2, 45), txt, font=f, fill=(22, 16, 8, 255) if not duda else (240, 242, 248, 255), anchor="mm")
        _pon(im, _spr(s, esc, ang, a / 255), x, y)

    def fn(dt, dur, marcas):
        mk = _mk(marcas, [.3, 2.0, 4.0, 6.5, 9.0], 5)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _titulo_mg(d, M, w, titulo, a0)
        x0, x1, y = M + 330, M + w - 190, M + 430
        X = [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]
        Y = [y + (26 if i % 2 else -6) for i in range(n)]
        av = max(0.0, min(1.0, (dt - mk[0]) / 1.3)) * (n - 1)
        for i in range(n - 1):
            q = max(0, min(1, av - i))
            for k in range(int(16 * q)):
                t = (k + .5) / 16
                px, py = X[i] + (X[i + 1] - X[i]) * t, Y[i] + (Y[i + 1] - Y[i]) * t + 10 * math.sin(t * math.pi * 2)
                if abs(px - X[i]) > 98 and abs(px - X[i + 1]) > 98:
                    d.ellipse((px - 6, py - 6, px + 6, py + 6), fill=ORO + (230,))
        # antes de conocerte: un tramo de niebla a la izquierda
        d.line((M + 60, y, x0 - 110, y), fill=(96, 102, 116, int(a0 * .7)), width=4)
        _texto(d, (M + 146, y - 34), "Antes de ti", fuente("i", 42), (196, 200, 210), "mm", a0)
        for i, p in enumerate(paradas):
            u = _eo((av - i + .35) / .35) if i else _eo((dt - mk[0]) / .4)
            if u <= 0:
                continue
            fin = i == n - 1 and dt > mk[3]
            if fin:
                _halo(im, X[i], Y[i], 210, AMBAR, 150)
            _pon(im, _con_alfa(cs[i], 255 * u), X[i], Y[i])
            d = ImageDraw.Draw(im)
            _aro(d, X[i], Y[i], 88, AMBAR if fin else ORO, 255 * u, 6 if fin else 4)
            f, ls = _ajustar(d, p[1], "b", 44, 280, 2, 32)
            for k, s in enumerate(ls):
                _texto(d, (X[i], Y[i] + 128 + k * 44), s, f, PERGAMINO, "mm", 255 * u)
        # niebla + ficha que no encaja en ninguna parte
        pos = [(X[0] + X[1]) / 2, M + 236, (X[1] + X[2]) / 2]
        u1, u2 = _eo((dt - mk[1]) / .9), _eo((dt - mk[2]) / .9)
        fx = pos[0] + (pos[1] - pos[0]) * u1
        fx = fx + (pos[2] - fx) * u2 + 90 * math.sin(dt * 1.15) * (1 if u2 >= 1 else .25)
        fy = M + 236 + 12 * math.sin(dt * 2.1)
        ap = _eo((dt - mk[0] - .9) / .5)
        for k in range(5):
            _halo(im, fx + 74 * math.cos(dt * .6 + k * 1.3), fy + 20 * math.sin(dt * .8 + k * 2), 135, (150, 160, 180), 74 * ap)
        ficha(im, fx, fy, suelta + "…  ¿?", (90, 96, 110), 255 * ap, 5 * math.sin(dt * 1.7), duda=True)
        # la que sí se sabe: cae a plomo y se clava
        q = (dt - mk[3]) / .34
        if q > 0:
            k = min(1, q) ** 2
            golpe = math.exp(-max(0, dt - mk[3] - .34) * 7) if q >= 1 else 0
            ficha(im, X[-1] - 6, (M + 30) + (Y[-1] - 158 - M - 30) * k, clavada, (246, 190, 92), 255, 0, 1 + .12 * golpe)
        _remate(im, (M + w / 2, M + h - 46), remate, 54, _eo((dt - mk[4]) / .5), CLARO)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ 3 · la palabra que se le escapó
def frasco_marioneta(frasco, marioneta, caras, titulo="¿Qué hace la poción?", dice=("No lo dice", "Tampoco", "Marioneta"),
                     quien=("El frasco", "Seluvis", "Gideon"), remate="Lo sabía cuando dijo que no se metía", w=1640, h=780):
    """caras = (foto Seluvis, foto Gideon) con foco y zoom. Marcas: 0-2 cada respuesta (la 2.ª... la 3.ª desata los hilos) · 3 remate."""
    ic, mu = _icono(frasco, 520), _icono(marioneta, 430)
    cs = [_cara(c[0], 62, *c[1:3]) for c in caras]

    def fn(dt, dur, marcas):
        mk = _mk(marcas, [.6, 1.6, 3.0, 5.0], 4)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _titulo_mg(d, M, w, titulo, a0)
        u3 = _eo((dt - mk[2]) / .8)
        # frasco: late cuando él dice la palabra
        fx, fy = M + 290, M + 420
        _halo(im, fx, fy + 30, 300, (92, 150, 214), 110 + 70 * u3 * (.6 + .4 * math.sin(dt * 5)))
        gol = math.exp(-max(0, dt - mk[2]) * 4) if dt > mk[2] else 0
        _pon(im, _spr(ic, 1 + .05 * gol, 2.2 * math.sin(dt * 1.6) + 6 * gol * math.sin(dt * 40), a0 / 255), fx, fy)
        # tres renglones
        for i in range(3):
            u = _eo((dt - mk[i]) / .45)
            if u <= 0:
                continue
            y, x = M + 210 + i * 158, M + 560 + 50 * (1 - u)
            d = ImageDraw.Draw(im)
            vivo = i == 2
            d.rounded_rectangle((x, y - 66, x + 560, y + 66), 16, fill=((52, 38, 16) if vivo else (28, 26, 22)) + (int(255 * u),),
                                outline=(AMBAR if vivo else ORO_OSC) + (int(255 * u),), width=4 if vivo else 2)
            if i == 0:
                _pon(im, _spr(ic, .22, 0, u), x + 74, y)
            else:
                _pon(im, _con_alfa(cs[i - 1], 255 * u), x + 74, y)
                _aro(ImageDraw.Draw(im), x + 74, y, 62, AMBAR if vivo else ORO_OSC, 255 * u, 3)
            d = ImageDraw.Draw(im)
            _texto(d, (x + 158, y - 26), quien[i], fuente("r", 40), PERGAMINO, "lm", 255 * u)
            _texto(d, (x + 158, y + 24), dice[i], fuente("b", 56), (255, 206, 120) if vivo else (206, 198, 180), "lm", 255 * u)
        # hilos y marioneta
        if u3 > 0:
            cx, cy = M + 1390, M + 440 + 420 * (1 - _eo((dt - mk[2]) / 1.1)) * 0
            bal = 9 * math.sin(dt * 1.9)
            baja = _eo((dt - mk[2]) / 1.0)
            yb = M + 170 - 90 * (1 - baja)
            sp = _spr(mu, 1, bal * .35, baja)
            my = cy + 40 - 260 * (1 - baja)
            _halo(im, cx, my, 260, (120, 170, 240), 130 * baja)
            d = ImageDraw.Draw(im)
            for k, dx in enumerate((-120, -46, 46, 120)):
                d.line((cx + dx * 1.05 + bal, yb, cx + dx * .82 - bal * .5, my - 150 + abs(dx) * .75), fill=(236, 226, 200, int(230 * baja)), width=3)
            d.line((cx - 150 + bal, yb, cx + 150 + bal, yb), fill=(150, 116, 66, int(255 * baja)), width=16)
            d.line((cx + bal, yb - 44, cx + bal, yb + 26), fill=(150, 116, 66, int(255 * baja)), width=16)
            _pon(im, sp, cx - bal * .5, my + 40)
        _remate(im, (M + w / 2, M + h - 52), remate, 56, _eo((dt - mk[3]) / .5), CLARO)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ 4 · el libro de pagos del despacho
def tarifa_informes(filas, titulo="El libro de cuentas de Gideon", cab=("Tú le llevaste", "Él te pagó con"), sello="PAGADO",
                    pregunta="¿Para qué lo quería?", blanco="En blanco", w=1640, h=790):
    """filas = [(icono o foto, lo que diste, icono, lo que te dio)]. Marcas: una por fila · luego la casilla vacía."""
    ics = [(_icono(f[0], 118), _icono(f[2], 128)) for f in filas]
    n = len(filas)

    def fn(dt, dur, marcas):
        mk = _mk(marcas, [.5, 1.7, 3.2, 6.0], n + 1)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        d.rounded_rectangle((M + 40, M + 104, M + w - 40, M + h - 120), 10, fill=(226, 212, 178, int(a0)), outline=(120, 92, 48, int(a0)), width=5)
        _titulo_mg(d, M, w, titulo, a0)
        xm = M + w / 2 + 10
        tin = (54, 36, 20)
        for x, t in ((M + 90, cab[0]), (xm + 40, cab[1])):
            _texto(d, (x, M + 146), t, fuente("i", 46), (120, 44, 30), "lm", a0, sombra=False)
        d.line((M + 60, M + 180, M + w - 60, M + 180), fill=(120, 92, 48, int(a0)), width=3)
        d.line((xm, M + 116, xm, M + h - 132), fill=(120, 92, 48, int(a0 * .8)), width=3)
        for i, f in enumerate(filas):
            u = _eo((dt - mk[i]) / .45)
            y = M + 256 + i * 148
            if i:
                d.line((M + 60, y - 74, M + w - 60, y - 74), fill=(160, 132, 88, int(a0 * .7)), width=2)
            if u <= 0:
                continue
            u2 = _eo((dt - mk[i] - .45) / .45)
            _pon(im, _spr(ics[i][0], 1, 0, u), M + 140 - 90 * (1 - u), y)
            if u2 > 0:
                _pon(im, _spr(ics[i][1], .8 + .2 * u2, 0, u2), xm + 100 + 60 * (1 - u2), y)
            d = ImageDraw.Draw(im)
            for txt, x, uu, an in ((f[1], M + 222, u, 520), (f[3], xm + 182, u2, 330)):
                fu, ls = _ajustar(d, txt, "b", 50, an, 2, 34)
                for k, s in enumerate(ls):
                    _texto(d, (x, y + (k - (len(ls) - 1) / 2) * 50), s, fu, tin, "lm", 255 * uu, sombra=False)
            q = (dt - mk[i] - .95) / .16
            if q > 0:
                _sello_txt(im, M + w - 176, y, sello, fuente("b", 38), (168, 34, 26), 240 * min(1, q), -9 + 5 * i, 1 + .7 * max(0, 1 - q))
        v = _eo((dt - mk[n]) / .5)
        if v > 0:
            y = M + h - 62
            d = ImageDraw.Draw(im)
            _texto(d, (M + w / 2 - 40, y), pregunta, fuente("b", 56), CLARO, "rm", 255 * v)
            lat = .6 + .4 * math.sin(dt * 5)
            d.rounded_rectangle((M + w / 2, y - 42, M + w / 2 + 420, y + 42), 10, fill=(40, 14, 12, int(255 * v)),
                                outline=SANGRE + (int(255 * v * lat),), width=5)
            _texto(d, (M + w / 2 + 210, y), blanco, fuente("i", 50), (255, 176, 160), "mm", 255 * v)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ 5 · todos sus ojos, y no daba con él
def ojos_omnisciente(centro, fotos, titulo="Los que le faltaban a Gideon", sabe="Localizado", falta="Nadie lo encuentra", tu="Tú sí", w=1640, h=860):
    """fotos = [(foto, nombre, foco, zoom)]; la última es la que no encuentra. Marcas: 0..n-1 = cada nombre · n = llega TU hilo."""
    n = len(fotos)
    cs = [_cara(f[0], 104, *(f[2:4])) for f in fotos]
    yel = _icono(centro, 250)

    def ojo(d, x, y, s, ab, col, a, mira=0.0):
        pts = [(x + s * math.cos(t), y - s * .55 * ab * math.sin(t)) for t in np.linspace(0, math.pi, 14)]
        pts += [(x - s * math.cos(t), y + s * .55 * ab * math.sin(t)) for t in np.linspace(0, math.pi, 14)]
        d.polygon(pts, fill=(18, 15, 11, int(a)), outline=tuple(col) + (int(a),))
        d.line(pts + pts[:1], fill=tuple(col) + (int(a),), width=4)
        if ab > .3:
            r = s * .33
            d.ellipse((x - r + mira * s * .4, y - r, x + r + mira * s * .4, y + r), fill=tuple(col) + (int(a),))
            d.ellipse((x - r * .45 + mira * s * .4, y - r * .45, x + r * .45 + mira * s * .4, y + r * .45), fill=(10, 8, 6, int(a)))

    def fn(dt, dur, marcas):
        mk = _mk(marcas, [.6, 1.4, 2.2, 3.6, 8.0], n + 1)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _titulo_mg(d, M, w, titulo, a0)
        gx, gy = M + w / 2, M + 232
        X = [M + 220 + (w - 440) * i / (n - 1) for i in range(n)]
        Y = M + 520
        ult = _eo((dt - mk[n]) / .8)
        for i in range(n):                                            # miradas
            u = _eo((dt - mk[i]) / .55)
            if u <= 0:
                continue
            d = ImageDraw.Draw(im)
            if i < n - 1:
                ex, ey = X[i], Y - 112
                d.line((gx, gy + 40, gx + (ex - gx) * u, gy + 40 + (ey - gy - 40) * u), fill=ORO + (235,), width=5)
            else:                                                     # la mirada que tantea en la niebla
                for k in range(4):
                    fase = dt * 1.5 + k * 1.7
                    ex, ey = X[i] + 190 * math.sin(fase), Y - 90 + 70 * math.cos(fase * .8)
                    L = .62 + .2 * math.sin(fase * 1.3)
                    for s in range(14):
                        t0, t1 = s / 14 * L, (s + .55) / 14 * L
                        d.line((gx + (ex - gx) * t0, gy + 40 + (ey - gy - 40) * t0, gx + (ex - gx) * t1, gy + 40 + (ey - gy - 40) * t1),
                               fill=(170, 160, 136, int(200 * u * (1 - ult))), width=3)
        for i, f in enumerate(fotos):
            u = _eo((dt - mk[i]) / .5)
            u = max(u, .0)
            es = i == n - 1
            vis = u if not es else u * (.0 + ult)
            if es and ult > 0:
                _halo(im, X[i], Y, 260, AMBAR, 170 * ult)
            if u <= 0:
                d = ImageDraw.Draw(im)
                _aro(d, X[i], Y, 104, (92, 82, 62), a0, 3)
                continue
            if es and ult < 1:
                for k in range(5):
                    _halo(im, X[i] + 50 * math.cos(dt * .7 + k * 1.26), Y + 40 * math.sin(dt * .9 + k * 1.26), 130, (168, 176, 192), 95 * u * (1 - ult))
                _texto(ImageDraw.Draw(im), (X[i], Y), "?", fuente("b", 150), (240, 242, 248), "mm", 255 * u * (1 - ult))
            _pon(im, _con_alfa(cs[i], 255 * vis), X[i], Y)
            d = ImageDraw.Draw(im)
            _aro(d, X[i], Y, 104, AMBAR if es and ult > .5 else ORO if not es else (170, 176, 190), 255 * u, 5)
            if not es:
                ojo(d, X[i], Y - 112, 44 * u, u, ORO, 255 * u)
            _texto(d, (X[i], Y + 146), f[1], fuente("b", 54), PERGAMINO, "mm", 255 * u)
            _texto(d, (X[i], Y + 192), sabe if not es else (falta if ult < .5 else ""), fuente("i", 42), ORO if not es else (232, 170, 150), "mm", 255 * u)
        # Gideon y sus ojos
        _halo(im, gx, gy, 230, ORO, 80)
        _pon(im, _spr(yel, 1, 1.6 * math.sin(dt * 1.1), a0 / 255), gx, gy)
        d = ImageDraw.Draw(im)
        for k in range(6):
            s = -1 if k % 2 else 1
            x, y = gx + s * (160 + 86 * (k // 2)), gy - 20 + 44 * math.sin(k * 1.9)
            par = 0.12 if (dt * .9 + k * .37) % 2.6 < .13 else 1
            ojo(d, x, y, 30, par, (222, 190, 120), a0, .7 * math.sin(dt * 1.6 + k))
        if ult > 0:                                                   # tu hilo, desde abajo
            x0, y0 = M + w / 2 + 40, M + h - 66
            xm = (X[-1] + X[-2]) / 2 - 6                             # sube por el hueco entre los dos letreros
            B = [(x0 + 70, y0), (xm + 30, y0 + 6), (xm - 30, Y + 30), (X[-1] - 106, Y)]
            pts = []
            for k in range(41):
                t = k / 40 * ult
                c = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)
                pts.append(tuple(sum(c[j] * B[j][e] for j in range(4)) + (3 * math.sin(t * 9 + dt * 3) * (1 - t) if e else 0) for e in (0, 1)))
            d.line(pts, fill=(255, 206, 110, 255), width=8, joint="curve")
            _remate(im, (x0 - 30, y0 - 4), tu, 78, ult, (255, 220, 140))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn
