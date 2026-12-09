# -*- coding: utf-8 -*-
"""Oro al 60 v2 · PARTE B (832,5-1606,25 s: p6-p1, lo que no paga, extras, cuentas, cierre). Plan: PLAN_EFECTOS_V2.md §7.
Solo este archivo; lo importa efectos.py. Tiempos en SEGUNDOS ABSOLUTOS medidos con _trabajo/anc.py (9-dic).
Atlas en esta parte (decisión del usuario, 9-dic): SOLO at_p5 y at_p3 (en si_no); NADA de Atlas después de 1124 s.
p6, p4, p2, p1, «lo que no paga», extras y cuentas van sin toma: clip real del beat debajo + MG/mapas 2D encima.
Animaciones NUEVAS de esta parte (R48), definidas aquí: _vueltas (5 vueltas cronometradas 59/70/83), _ruleta (tómbola del
botín), _ticket (ticket de caja de Zul'Farrak), _marcador (6 contra 80), _termometro (el sacerdote medido), _dona (70-80 %),
_cuenta_ze (barra de 1 200), _apaga (el tributo que se apaga), _ciclo4 (Tela lunar cada 4 días), _semanal (recompensa semanal)."""
import math
import os

import mg_atlas as A
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

from fx_comun import *  # noqa: F401,F403

Q = {1: (255, 255, 255), 2: (30, 255, 0), 3: (0, 112, 221), 4: (163, 53, 238)}   # calidad del juego (Wowhead quality)
BL, GR, AM = (255, 255, 255), (157, 157, 157), (255, 209, 0)
ROJO_T, VERDE_T, CIAN_T, MORADO = (235, 60, 50), (60, 230, 90), (120, 205, 255), (178, 92, 255)


# ------------------------------------------------------------------ atajos de piezas Atlas (tiempos relativos dentro)
def _atl(en, dur, pieza, _fx, **kw):
    """Como _atl() de fx_comun, pero sin chocar con el argumento `nombre` de tooltip/medallon/carta."""
    import cv2 as _cv2

    def fn(dt, du, m):
        im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        pieza(im, dt, dur=du, **kw)
        return _cv2.cvtColor(np.array(im), _cv2.COLOR_RGBA2BGRA)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=.5, y=.5, sale=.01, nombre="atlas " + _fx, ver=1.0)


def _dato(en, dur, xy, icono, texto, lado="der", tam=78):
    return _atl(en, dur, A.icono_dato, "dato " + texto, xy=xy, icono=pil(icono), texto=texto, lado=lado, tam=tam)


def _sello(en, dur, xy, texto, color=(178, 30, 24), giro=-10, tam=1.0):
    return _atl(en, dur, A.sello, "sello " + texto, xy=xy, texto=texto, color=color, giro=giro, tam=tam)


def _veredicto(en, dur, xy, texto):
    return _atl(en, dur, A.placa_veredicto, "veredicto " + texto, xy=xy, texto=texto)


def _tip(en, dur, x, y, icono, nombre, lineas, q=1):
    return _atl(en, dur, A.tooltip, "tooltip " + nombre, x=x, y=y, icono_img=pil(icono), nombre=nombre, lineas=lineas,
               calidad=Q[q])


def _vuela(en, dur, a, b, icono, curva=-.3, tam=86):
    return _atl(en, dur, A.vuela, "vuela " + icono, a_xy=a, b_xy=b, icono=pil(icono), curva=curva, tam=tam)


def _medallon(en, dur, xy, retrato, nombre, sub=""):
    return _atl(en, dur, A.medallon, "medallón " + nombre, xy=xy, retrato=retrato, nombre=nombre, sub=sub)


def _zona(en, dur, xy, titulo, etiqueta):
    return _atl(en, dur, A.rotulo_zona, "zona " + titulo, xy=xy, titulo=titulo, etiqueta=etiqueta)


def _bgra(im):
    return np.array(im)[..., [2, 1, 0, 3]].copy()


def _cl(x):
    return max(0.0, min(1.0, x))


def _mk(m, i, d):
    return m[i] if i < len(m) else d


# ------------------------------------------------------------------ MG NUEVAS de la parte B
def _vueltas():
    """N.º 4: cinco relojes de «1 h» que se encienden y una regla donde caen solo las cifras que dice la voz:
    media 70 (m1), la peor 59 (m2), la mejor 83 (m3); al final la franja 59-83 se ilumina."""
    W_, H_ = 1180, 400

    def fn(dt, dur, m):
        im, g = M._base(W_, H_, "CINCO VUELTAS DE UNA HORA")
        d = ImageDraw.Draw(im)
        t0 = _mk(m, 0, .3)
        x0 = g + (W_ - (5 * 70 + 4 * 46)) / 2
        for k in range(5):
            u = dt - t0 - k * .22
            x = int(x0 + k * 116)
            M._casilla(im, d, x, g + 84, 70, "inv_misc_pocketwatch_01", u)
            if u > .2:
                M._texto(d, (x + 35, g + 178), "1 h", M.fuente("sans", 24), BL, "mm", 255 * M._eo((u - .2) / .3))
        ry, rx0, rx1 = g + 290, g + 90, g + W_ - 90
        X = lambda v: rx0 + (v - 50) / 40 * (rx1 - rx0)  # noqa: E731
        a0 = 255 * M._eo((dt - t0 - 1.0) / .4)
        if a0 > 0:
            d.line([(rx0, ry), (rx1, ry)], fill=M.ORO + (int(a0),), width=4)
            for v in range(50, 91, 5):
                d.line([(X(v), ry - 8), (X(v), ry + 8)], fill=M.ORO + (int(a0 * .7),), width=2)
        if dt >= _mk(m, 3, 1e9):
            q = M._eo((dt - m[3] - .3) / .6)
            d.rounded_rectangle((X(59), ry - 14, X(59) + (X(83) - X(59)) * q, ry + 14), 7, fill=(255, 209, 0, 70))
        for i, (v, txt, col) in enumerate(((70, "MEDIA", M.ORO_T), (59, "LA PEOR", ROJO_T), (83, "LA MEJOR", VERDE_T))):
            tm = _mk(m, i + 1, 1e9)
            if dt < tm:
                continue
            u = dt - tm
            a = 255 * M._eo(u / .3)
            cx = X(v)
            caida = (1 - M._eo(u / .35)) * 40
            d.polygon([(cx, ry - 10 - caida * 0), (cx - 11, ry - 30), (cx + 11, ry - 30)], fill=tuple(col) + (int(a),))
            M._texto(d, (cx, ry - 60 - caida), str(v), M.fuente("negra", 46), col, "mm", a)
            M._texto(d, (cx, ry + 40), txt, M.fuente("sans", 24), BL, "mm", a)
        return M._salida(im, dt)
    return fn


def _ruleta(items):
    """N.º 4: «el botín es una tómbola cara». Rueda de 4 casillas con el ícono de cada objeto; en la marca k (k ≥ 1) gira y se
    detiene en el objeto k-1, que pasa a la lista de la derecha con su nombre (color de calidad) y su precio."""
    W_, H_ = 1040, 580
    n = len(items)

    def rueda(r):
        w = Image.new("RGBA", (2 * r + 8, 2 * r + 8), (0, 0, 0, 0))
        d = ImageDraw.Draw(w)
        c = r + 4
        for k in range(n):
            a0 = -90 - 180 / n + k * 360 / n
            d.pieslice((4, 4, 2 * r + 4, 2 * r + 4), a0, a0 + 360 / n, fill=((28, 36, 84, 255) if k % 2 else (60, 44, 18, 255)),
                       outline=M.ORO + (255,), width=3)
            am = math.radians(a0 + 180 / n)
            ic = M.icono(items[k][0], 76)
            ic = ic.rotate(-(a0 + 180 / n + 90), expand=True, resample=Image.BICUBIC)
            w.alpha_composite(ic, (int(c + .6 * r * math.cos(am) - ic.width / 2), int(c + .6 * r * math.sin(am) - ic.height / 2)))
        d.ellipse((c - 40, c - 40, c + 40, c + 40), fill=(18, 14, 10, 255), outline=M.ORO + (255,), width=4)
        d.ellipse((4, 4, 2 * r + 4, 2 * r + 4), outline=M.ORO_T + (255,), width=5)
        return w

    cache = {}

    def fn(dt, dur, m):
        im, g = M._base(W_, H_, "LA TÓMBOLA DEL BOTÍN")
        d = ImageDraw.Draw(im)
        r = 205
        if "w" not in cache:
            cache["w"] = rueda(r)
        t0 = _mk(m, 0, .3)
        paradas = [m[k + 1] for k in range(n) if k + 1 < len(m)]
        ang = 30 * max(0.0, dt - t0)                         # gira despacio hasta la primera parada
        objetivo = lambda k: k * 360 / n                     # noqa: E731  giro (antihorario de PIL) con la casilla k arriba
        for k, tp in enumerate(paradas):
            if dt >= tp:
                ini = 30 * (tp - t0) if k == 0 else objetivo(k - 1)
                fin = objetivo(k) + 360 * (1 + (k % 2) + (1 if k == 0 else 0))
                ang = ini + (fin - ini) * M._eo((dt - tp) / 1.0)
        w = cache["w"].rotate(ang, resample=Image.BICUBIC)
        cx, cy = g + 270, g + 330
        im.alpha_composite(w, (int(cx - w.width / 2), int(cy - w.height / 2)))
        d = ImageDraw.Draw(im)
        d.polygon([(cx, cy - r + 26), (cx - 22, cy - r - 22), (cx + 22, cy - r - 22)], fill=M.ORO_T + (255,), outline=(30, 18, 6, 255))
        for k, tp in enumerate(paradas):
            u = dt - tp - .9
            if u <= 0:
                continue
            a = 255 * M._eo(u / .3)
            y = g + 104 + k * 112
            x = g + 540
            M._casilla(im, d, x, y, 68, items[k][0], u)
            f = M.fuente("sans", 23)
            pal, lin, cur = items[k][1].split(), [], ""
            for p in pal:
                if d.textlength(cur + " " + p if cur else p, font=f) > 400:
                    lin.append(cur)
                    cur = p
                else:
                    cur = cur + " " + p if cur else p
            lin.append(cur)
            for j, l in enumerate(lin[:2]):
                M._texto(d, (x + 84, y + 4 + j * 27), l, f, Q[items[k][3]], "la", a)
            M._texto(d, (x + 84, y + 10 + 27 * min(2, len(lin))), items[k][2], M.fuente("negra", 26), M.ORO_T, "la", a)
        return M._salida(im, dt)
    return fn


def _ticket(lineas):
    """N.º 2: ticket de caja térmico que se imprime renglón por renglón con la medición de Zul'Farrak.
    lineas = [(i_marca, izq, der, estilo)]; estilo: "cab" (cabecera), "fila", "raya", "total", "nota"."""
    W_ = 560
    try:
        from PIL import ImageFont
        fmono = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 26)
        fmonob = ImageFont.truetype("C:/Windows/Fonts/consolab.ttf", 30)
        fbig = ImageFont.truetype("C:/Windows/Fonts/consolab.ttf", 40)
    except OSError:
        fmono = fmonob = fbig = M.fuente("sans", 26)
    alto = {"cab": 40, "fila": 40, "raya": 26, "total": 64, "nota": 36}

    def fn(dt, dur, m):
        vis = [(i, iz, de, es) for (i, iz, de, es) in lineas if dt >= _mk(m, i, 1e9)]
        h = 70 + sum(alto[l[3]] for l in vis) + 40
        p = Image.new("RGBA", (W_, h + 30), (0, 0, 0, 0))
        d = ImageDraw.Draw(p)
        zz = [(0, h)] + [(x, h + (14 if (x // 20) % 2 else 0)) for x in range(0, W_ + 1, 20)] + [(W_, h)]
        d.rectangle((0, 0, W_ - 1, h), fill=(246, 243, 232, 255))
        d.polygon(zz, fill=(246, 243, 232, 255))
        for k in range(0, h, 3):                               # grano del papel térmico
            d.line([(0, k), (W_, k)], fill=(225, 220, 205, 40))
        tinta = (38, 34, 40, 255)
        y = 30
        for (i, iz, de, es) in vis:
            u = dt - m[i]
            q = _cl(u / .35)                                   # el renglón «se imprime» de izquierda a derecha
            capa = Image.new("RGBA", (W_, alto[es]), (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            if es == "cab":
                dc.text((W_ / 2, 4), iz, font=fmonob, fill=tinta, anchor="ma")
            elif es == "raya":
                dc.text((W_ / 2, 0), "-" * 34, font=fmono, fill=(90, 86, 90, 255), anchor="ma")
            elif es == "total":
                dc.rectangle((24, 4, W_ - 24, alto[es] - 6), outline=tinta, width=3)
                dc.text((40, 12), iz, font=fmonob, fill=tinta)
                dc.text((W_ - 40, 8), de, font=fbig, fill=(150, 20, 20, 255), anchor="ra")
            elif es == "nota":
                dc.text((W_ / 2, 4), iz, font=fmono, fill=(90, 86, 90, 255), anchor="ma")
            else:
                dc.text((34, 6), iz, font=fmono, fill=tinta)
                if de:
                    dc.text((W_ - 34, 6), de, font=fmonob, fill=tinta, anchor="ra")
            msk = Image.new("L", capa.size, 0)
            ImageDraw.Draw(msk).rectangle((0, 0, int(W_ * q), alto[es]), fill=255)
            capa.putalpha(Image.fromarray((np.array(capa.getchannel("A")) * (np.array(msk) / 255.)).astype(np.uint8)))
            p.alpha_composite(capa, (0, y))
            y += alto[es]
        p = p.rotate(-2, expand=True, resample=Image.BICUBIC)
        s = Image.new("RGBA", (p.width + 40, p.height + 40), (0, 0, 0, 0))
        sh = Image.new("RGBA", s.size, (0, 0, 0, 0))
        sh.paste((0, 0, 0, 150), (20, 26), p.getchannel("A"))
        s.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        s.alpha_composite(p, (20, 14))
        lienzo = Image.new("RGBA", (s.width, 900), (0, 0, 0, 0))   # alto fijo: el ticket crece hacia abajo sin moverse
        lienzo.alpha_composite(s, (0, 0))
        return M._salida(lienzo, dt)
    return fn


def _marcador():
    """Joel: la guía pasada «6 de oro con suerte» contra «≈ 80 por hora» del N.º 2 (el número sube)."""
    W_, H_ = 1040, 300

    def fn(dt, dur, m):
        im, g = M._base(W_, H_, "TRAGEDIA CON FINAL FELIZ")
        d = ImageDraw.Draw(im)
        for i, (cx, arriba, cifra, abajo, col) in enumerate(((g + 260, "GUÍA PASADA", 6, "de oro, con suerte", ROJO_T),
                                                             (g + W_ - 260, "ESTA LISTA · N.º 2", 80, "de oro por hora", VERDE_T))):
            tm = _mk(m, i, .4 + i)
            if dt < tm:
                continue
            u = dt - tm
            a = 255 * M._eo(u / .3)
            M._texto(d, (cx, g + 104), arriba, M.fuente("sans", 26), M.GRIS if i == 0 else M.ORO_T, "mm", a)
            v = cifra if i == 0 else int(round(cifra * M._eo(u / 1.2)))
            M._texto(d, (cx, g + 170), ("≈ " if i else "") + str(v), M.fuente("negra", 76), col, "mm", a)
            M._texto(d, (cx, g + 240), abajo, M.fuente("sans", 25), BL, "mm", a)
        aa = int(255 * M._eo((dt - _mk(m, 1, 1.4)) / .3))
        if aa > 0:                                         # flecha dibujada (la fuente negra no trae «→»)
            cx, cy = g + W_ / 2, g + 170
            d.polygon([(cx - 60, cy - 12), (cx + 14, cy - 12), (cx + 14, cy - 30), (cx + 60, cy), (cx + 14, cy + 30),
                       (cx + 14, cy + 12), (cx - 60, cy + 12)], fill=M.ORO + (aa,))
        return M._salida(im, dt)
    return fn


def _termometro():
    """N.º 1: termómetro del sacerdote. Solo las cifras de la voz: 60 (nunca bajó), 70 (lo normal), 100 (mejores horas),
    90 (con un libro épico) y la franja honesta 70-100."""
    W_, H_ = 700, 680
    marcas_ = [(60, "NUNCA BAJÓ DE", ROJO_T), (70, "LO NORMAL, AL MENOS", BL), (100, "EN SUS MEJORES HORAS", VERDE_T),
               (90, "CON UN LIBRO ÉPICO", MORADO)]

    def fn(dt, dur, m):
        im, g = M._base(W_, H_, "EL SACERDOTE, MEDIDO")
        d = ImageDraw.Draw(im)
        tx, yb, yt = g + 150, g + 560, g + 130
        Y = lambda v: yb - (v - 50) / 55 * (yb - yt)       # noqa: E731
        d.rounded_rectangle((tx - 26, yt - 20, tx + 26, yb + 10), 26, fill=(10, 10, 20, 255), outline=M.ORO + (255,), width=3)
        d.ellipse((tx - 44, yb - 20, tx + 44, yb + 68), fill=(10, 10, 20, 255), outline=M.ORO + (255,), width=3)
        tope = 50
        for i, (v, _, _) in enumerate(marcas_):
            tm = _mk(m, i, 1e9)
            if dt >= tm:
                tope = max(tope, 50 + (v - 50) * M._eo((dt - tm) / .8) if v >= tope else tope)
        d.ellipse((tx - 34, yb - 10, tx + 34, yb + 58), fill=(200, 40, 30, 255))
        d.rounded_rectangle((tx - 15, Y(tope), tx + 15, yb + 20), 12, fill=(200, 40, 30, 255))
        if dt >= _mk(m, 4, 1e9):
            q = M._eo((dt - m[4]) / .5)
            d.rounded_rectangle((tx - 40, Y(100) - 6, tx + 40, Y(70) + 6), 12, outline=M.ORO_T + (int(255 * q),), width=6)
            M._texto(d, (g + W_ / 2 + 40, g + 640), "LA CIFRA HONESTA: 70 A 100", M.fuente("negra", 32), M.ORO_T, "mm", 255 * q)
        for i, (v, txt, col) in enumerate(marcas_):
            tm = _mk(m, i, 1e9)
            if dt < tm:
                continue
            u = dt - tm
            a = 255 * M._eo(u / .3)
            y = Y(v)
            d.line([(tx + 30, y), (tx + 30 + 60 * M._eo(u / .3), y)], fill=tuple(col) + (int(a),), width=4)
            M._texto(d, (tx + 104, y - 22), txt, M.fuente("sans", 22), M.GRIS if col == BL else col, "lm", a)
            M._texto(d, (tx + 104, y + 12), f"{v} de oro/h", M.fuente("negra", 36), col, "lm", a)
        return M._salida(im, dt)
    return fn


def _dona():
    """N.º 1: «entre el 70 y el 80 % de todo su oro salió de esta sola ruta»: dona que se llena a 70 % (oro) y 70-80 % rayado."""
    W_, H_ = 760, 600

    def fn(dt, dur, m):
        im, g = M._base(W_, H_, "TODO SU ORO EN FOREVER")
        d = ImageDraw.Draw(im)
        cx, cy, ro, ri = g + W_ / 2, g + 300, 190, 118
        d.ellipse((cx - ro, cy - ro, cx + ro, cy + ro), fill=(30, 34, 60, 255))
        t0 = _mk(m, 0, .3)
        q1 = .70 * M._eo((dt - t0) / 1.2)
        q2 = .10 * M._eo((dt - t0 - 1.2) / .6)
        if q1 > 0:
            d.pieslice((cx - ro, cy - ro, cx + ro, cy + ro), -90, -90 + 360 * q1, fill=(226, 172, 40, 255))
        if q2 > 0:
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            dc.pieslice((cx - ro, cy - ro, cx + ro, cy + ro), -90 + 360 * .70, -90 + 360 * (.70 + q2), fill=(255, 225, 120, 255))
            for k in range(-600, 600, 16):
                dc.line([(cx + k, cy - ro), (cx + k + 2 * ro, cy + ro)], fill=(160, 110, 20, 255), width=5)
            msk = Image.new("L", im.size, 0)
            ImageDraw.Draw(msk).pieslice((cx - ro, cy - ro, cx + ro, cy + ro), -90 + 360 * .70, -90 + 360 * (.70 + q2), fill=255)
            capa.putalpha(msk)
            im.alpha_composite(capa)
            d = ImageDraw.Draw(im)
        d.ellipse((cx - ri, cy - ri, cx + ri, cy + ri), fill=(14, 18, 42, 255), outline=M.ORO + (255,), width=3)
        d.ellipse((cx - ro, cy - ro, cx + ro, cy + ro), outline=M.ORO + (255,), width=3)
        a = 255 * M._eo((dt - t0 - .3) / .4)
        M._texto(d, (cx, cy - 6), "70-80 %", M.fuente("negra", 50), M.ORO_T, "mm", a)
        M._texto(d, (cx, cy + 44), "de su oro", M.fuente("sans", 22), BL, "mm", a)
        if dt >= _mk(m, 1, 1e9):
            M._texto(d, (cx, g + 548), "salió de esta sola ruta", M.fuente("sans", 30), VERDE_T, "mm", 255 * M._eo((dt - m[1]) / .3))
        return M._salida(im, dt)
    return fn


def _cuenta_ze():
    """Zé: barra de 1 200 de oro: 100 ≈ 1 hora (m1), los otros 1 100 ≈ 11 horas (m2), «¡ÁNIMO!» (m3)."""
    W_, H_ = 1240, 300

    def fn(dt, dur, m):
        im, g = M._base(W_, H_, "LA CUENTA DE ZÉ")
        d = ImageDraw.Draw(im)
        x0, x1, y0, y1 = g + 60, g + W_ - 60, g + 120, g + 168
        X = lambda v: x0 + v / 1200 * (x1 - x0)            # noqa: E731
        d.rounded_rectangle((x0 - 4, y0 - 4, x1 + 4, y1 + 4), 10, fill=(6, 8, 20, 255), outline=M.ORO + (255,), width=3)
        M._texto(d, (x1, y0 - 30), "1 200 DE ORO", M.fuente("negra", 28), M.ORO_T, "rm", 255)
        if dt >= _mk(m, 1, 1e9):
            q = M._eo((dt - m[1]) / .6)
            d.rectangle((x0, y0, x0 + (X(100) - x0) * q, y1), fill=(226, 172, 40, 255))
            M._texto(d, (x0, y1 + 40), "100 ≈ 1 hora", M.fuente("negra", 30), M.ORO_T, "lm", 255 * M._eo((dt - m[1]) / .3))
        if dt >= _mk(m, 2, 1e9):
            q = M._eo((dt - m[2]) / 2.0)
            d.rectangle((X(100), y0, X(100) + (x1 - X(100)) * q, y1), fill=(70, 160, 230, 255))
            M._texto(d, (X(650), y1 + 40), "los otros 1 100 ≈ 11 horas más", M.fuente("negra", 30), CIAN_T, "mm",
                     255 * M._eo((dt - m[2]) / .3))
        if dt >= _mk(m, 3, 1e9):
            M._sello(im, "¡ÁNIMO!", X(1090), y1 + 44, dt - m[3], M.VERDE, 34, ang=-7)
        return M._salida(im, dt)
    return fn


def _apaga(ruta, titulo, sub, lineas, sello):
    """«Lo que ya no paga»: tarjeta de pergamino con la CARA; marca 0 entra · marca 1 «CAMBIÓ DOS VECES» · marcas 2.. las
    líneas · última marca: la foto se queda en gris y cae el sello rojo."""
    W_, H_ = 540, 830
    foto = Image.open(ruta).convert("RGBA")
    lado = min(foto.size)
    foto = foto.crop(((foto.width - lado) // 2, 0, (foto.width - lado) // 2 + lado, lado)).resize((300, 300), Image.LANCZOS)
    gris = ImageOps.grayscale(foto).convert("RGBA")
    base = A.pergamino(W_, H_, 3)
    f1, f2, f3 = A.fuente("morpheus", 50), A.fuente("friz", 24), A.fuente("friz", 22)
    n = len(lineas)

    def fn(dt, dur, m):
        p = base.copy()
        d = ImageDraw.Draw(p)
        k = _cl((dt - _mk(m, 2 + n, 1e9)) / .8)
        f = Image.blend(foto, gris, k)
        msk = Image.new("L", f.size, 0)
        ImageDraw.Draw(msk).ellipse((0, 0, 299, 299), fill=255)
        p.paste(f, ((W_ - 300) // 2, 34), msk)
        d.ellipse(((W_ - 300) // 2 - 4, 30, (W_ + 300) // 2 + 4, 338), outline=A.ORO + (255,), width=6)
        d.text((W_ / 2, 350), titulo, font=f1, fill=A.TINTA + (255,), anchor="ma")
        d.text((W_ / 2, 410), sub, font=f2, fill=(118, 74, 34, 255), anchor="ma")
        if dt >= _mk(m, 1, 1e9):
            a = int(255 * _cl((dt - m[1]) / .3))
            d.rounded_rectangle((60, 452, W_ - 60, 494), 6, fill=(150, 28, 22, a))
            d.text((W_ / 2, 457), "CAMBIÓ DOS VECES", font=A.fuente("cinzel", 26, "Black"), fill=(255, 240, 225, a), anchor="ma")
        y = 512
        for i, l in enumerate(lineas):
            if dt < _mk(m, 2 + i, 1e9):
                break
            a = int(255 * _cl((dt - m[2 + i]) / .35))
            for j, r in enumerate(A.partir(f3, l, W_ - 90)):
                d.text((44, y), r, font=f3, fill=(40, 26, 12, a))
                y += 30
            y += 12
        lienzo = Image.new("RGBA", (W_ + 40, H_ + 40), (0, 0, 0, 0))
        sh = Image.new("RGBA", lienzo.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((26, 30, W_ + 14, H_ + 18), fill=(0, 0, 0, 170))
        lienzo.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        lienzo.alpha_composite(p, (20, 14))
        if k > 0:
            M._sello(lienzo, sello, W_ / 2 + 20, H_ - 34, dt - m[2 + n], M.ROJO, 30, ang=-6)
        return M._salida(lienzo, dt)
    return fn


def _ciclo4():
    """Tela lunar: un anillo de cuatro días que se llena; marca 1 «casi 50 de oro» con la Tela lunar; marca 2 «sin matar a nadie»."""
    W_, H_ = 460, 560

    def fn(dt, dur, m):
        im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse((20, 20, W_ - 20, W_ - 20), fill=(8, 10, 26, 215))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
        d = ImageDraw.Draw(im)
        cx, cy, r = W_ / 2, W_ / 2, 170
        t0 = _mk(m, 0, .3)
        q = M._eo((dt - t0) / 1.6)
        for k in range(4):
            a0 = -90 + k * 90 + 4
            d.arc((cx - r, cy - r, cx + r, cy + r), a0, a0 + 82, fill=(60, 64, 90, 255), width=30)
            lleno = _cl(q * 4 - k)
            if lleno > 0:
                d.arc((cx - r, cy - r, cx + r, cy + r), a0, a0 + 82 * lleno, fill=(150, 190, 255, 255), width=30)
            am = math.radians(a0 + 41)
            M._texto(d, (cx + (r + 1) * math.cos(am), cy + (r + 1) * math.sin(am)), f"DÍA {k + 1}", M.fuente("sans", 17), BL,
                     "mm", 255 * _cl(q * 4 - k))
        M._texto(d, (cx, cy - 40), "CADA", M.fuente("sans", 26), M.GRIS, "mm", 255)
        M._texto(d, (cx, cy + 12), "4 DÍAS", M.fuente("negra", 56), (190, 215, 255), "mm", 255)
        if dt >= _mk(m, 1, 1e9):
            u = dt - m[1]
            ImageDraw.Draw(im).rounded_rectangle((40, H_ - 116, W_ - 40, H_ - 4), 18, fill=(8, 10, 26, 215))
            d = ImageDraw.Draw(im)
            M._pegar(im, M.icono("inv_fabric_moonrag_01", 64), cx - 150, H_ - 78, M._pop(u, .3))
            M._texto(d, (cx + 30, H_ - 78), "casi 50 de oro", M.fuente("negra", 34), M.ORO_T, "mm", 255 * M._eo(u / .3))
        if dt >= _mk(m, 2, 1e9):
            M._texto(d, (cx, H_ - 26), "sin matar a nadie", M.fuente("sans", 26), VERDE_T, "mm", 255 * M._eo((dt - m[2]) / .3))
        return M._salida(im, dt)
    return fn


def _semanal():
    """Recompensa semanal de La Masacre: un objeto · 10 / 20 / 40 / hasta 100 de oro al vendedor · «lo normal» = 20-40."""
    W_, H_ = 1120, 360
    vals = [10, 20, 40, 100]

    def fn(dt, dur, m):
        im, g = M._base(W_, H_, "RECOMPENSA SEMANAL · LA MASACRE")
        d = ImageDraw.Draw(im)
        t0 = _mk(m, 0, .3)
        M._casilla(im, d, g + 70, g + 120, 96, "inv_box_02", dt - t0)
        if dt > t0 + .2:
            M._texto(d, (g + 118, g + 250), "un objeto", M.fuente("sans", 22), BL, "mm", 255 * M._eo((dt - t0 - .2) / .3))
            aa = int(255 * M._eo((dt - t0 - .2) / .3))
            d.polygon([(g + 190, g + 160), (g + 226, g + 160), (g + 226, g + 146), (g + 256, g + 168), (g + 226, g + 190),
                       (g + 226, g + 176), (g + 190, g + 176)], fill=M.ORO + (aa,))
        xs = [g + 330 + k * 190 for k in range(4)]
        for k, v in enumerate(vals):
            tm = _mk(m, k + 1, 1e9)
            if dt < tm:
                continue
            u = dt - tm
            s = M._pop(u, .3)
            rr = (50 if v < 100 else 62) * s
            cx, cy = xs[k], g + 168
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(200, 150, 30, 255), outline=(255, 230, 140, 255), width=4)
            d.ellipse((cx - rr * .78, cy - rr * .78, cx + rr * .78, cy + rr * .78), outline=(140, 96, 10, 255), width=2)
            M._texto(d, (cx, cy), str(v), M.fuente("negra", int(40 * max(s, .1))), (60, 36, 4), "mm", 255)
            if v == 100:
                M._texto(d, (cx, cy + 82), "hasta 100", M.fuente("sans", 22), M.GRIS, "mm", 255 * M._eo(u / .3))
        if dt >= _mk(m, 1, 1e9):
            M._texto(d, (g + 330 + 285, g + 262), "de oro al vendedor", M.fuente("sans", 24), BL, "mm", 255 * M._eo((dt - m[1]) / .3))
        if dt >= _mk(m, 5, 1e9):
            q = M._eo((dt - m[5]) / .5)
            xa, xb = xs[1] - 60, xs[2] + 60
            d.rounded_rectangle((xa, g + 104, xa + (xb - xa) * q, g + 232), 18, outline=VERDE_T + (255,), width=5)
            M._texto(d, ((xa + xb) / 2, g + 306), "LO NORMAL: ENTRE 20 Y 40", M.fuente("negra", 30), VERDE_T, "mm", 255 * q)
        return M._salida(im, dt)
    return fn


def _postal(en, dur, mapa_, punto, rotulo, sub):
    """«Guarda este mapa»: el mapa M de la zona recortado como postal, con su pin, que entra, se queda y baja a guardarse."""
    im0 = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mapas", mapa_ + ".jpg")).convert("RGBA")
    W0, H0 = im0.size
    cw, ch = int(W0 * .52), int(H0 * .52)
    cx, cy = int(W0 * punto[0] / 100), int(H0 * punto[1] / 100)
    x0, y0 = max(0, min(W0 - cw, cx - cw // 2)), max(0, min(H0 - ch, cy - ch // 2))
    rec = im0.crop((x0, y0, x0 + cw, y0 + ch)).resize((620, int(620 * ch / cw)), Image.LANCZOS)
    px, py = (cx - x0) * 620 / cw, (cy - y0) * rec.height / ch
    card = Image.new("RGBA", (rec.width + 36, rec.height + 120), (244, 236, 214, 255))
    card.alpha_composite(rec, (18, 18))
    d = ImageDraw.Draw(card)
    d.rectangle((18, 18, 18 + rec.width, 18 + rec.height), outline=(120, 86, 40, 255), width=3)
    d.ellipse((18 + px - 16, 18 + py - 16, 18 + px + 16, 18 + py + 16), fill=(190, 30, 24, 255), outline=(255, 240, 220, 255), width=4)
    d.text((card.width / 2, rec.height + 34), rotulo, font=A.fuente("morpheus", 44), fill=(40, 26, 12, 255), anchor="ma")
    d.text((card.width / 2, rec.height + 84), sub, font=A.fuente("friz", 24), fill=(118, 74, 34, 255), anchor="ma")
    card = card.rotate(4, expand=True, resample=Image.BICUBIC)
    sm, _ = A.sombra(card, 12, .6)

    def dib(im, dt, du, m):
        a = A.env(dt, du, .35, .25)
        baja = A.suave((dt - (du - .9)) / .9) * 420
        A.pegar(im, sm, 1250, 520 + baja, alfa=a, escala=.92 - .25 * A.suave((dt - (du - .9)) / .9), centro=True)
    return atlm(en, dur, dib, "postal guarda este mapa")


# ================================================================== FX_B (orden cronológico)
FX_B = [
    # ---------------------------------------------------------------- N.º 6 · La Masacre Este con brujo (832,5-866,5; sin toma)
    mapa("feralas", [(44, 37, "La Masacre Este", "con brujo", "ico:classicon_warlock")], 833.0, 838.6, [834.5],
         "N.º 6 · LA MASACRE ESTE", "Feralas", estilo="oro"),
    rotA(838.9, "EL NEGOCIO ES DOBLE", "Tela vil + libros de clase", dur=2.4),
    pv(841.4, ico("inv_fabric_felrag"), "Tela vil · 65 a 90 de plata la pieza", dur=4.6, x=.80, y=.52, tam=300),
    _tip(849.6, 7.6, 1180, 330, "inv_misc_book_09", "Libros de clase azules", [("Entre 50 y 100 de oro", BL)], q=3),
    _tip(853.5, 3.8, 1180, 520, "inv_misc_book_11", "Libros de clase morados", [("Entre 200 y 300 de oro", BL)], q=4),
    _dato(859.7, 3.6, (300, 820), "classicon_warlock", "COMO MÍNIMO ≈ 50 DE ORO POR HORA"),
    _vuela(863.9, 1.6, (1760, 140), (1400, 640), "inv_misc_book_11"),
    _sello(865.4, 2.0, (1400, 640), "+ LIBRO MORADO", color=(120, 40, 170), giro=-8, tam=.8),

    # ---------------------------------------------------------------- crítica de Krein (866,5-899)
    com(868.2, "Ugxv5jERITGKwPYTWVl4AaABAg", dur=9.4, x=.30, y=.34),
    mg(M.consola("TRES MESES, BIEN CONTADOS", [("Tres meses jugando", "TAMBIÉN SE PIERDEN", M.ROJO, 0),
                                              ("Brujo sin su rotación", "TARDA EL DOBLE", M.ORO_T, 1),
                                              ("Esa diferencia", "LA PAGA SU BOLSA", M.ROJO, 2)], ancho=1300),
       878.3, 890.9, [879.0, 883.2, 887.4], "consola Krein: tres meses", y=.64),
    _dato(891.2, 5.7, (1130, 300), "inv_misc_pocketwatch_01", "CADA HORA PERDIDA = 50 DE ORO"),
    _sello(897.1, 2.2, (1350, 560), "SIN FACTURA"),
    _postal(899.4, 7.0, "feralas", (44, 37), "Guarda este mapa", "La Masacre Este vuelve en el N.º 1"),
]

# ---------------------------------------------------------------- N.º 5 · torio enriquecido (TOMA at_p5; respaldo)
FX_B += si_no("at_p5", [
    _dato(912.9, 4.6, (1180, 300), "trade_mining", "MINERÍA 275 · NIVEL 57-60"),
    _atl(921.6, 3.4, A.rotulo, "rótulo valle de los hongos", xy=(560, 560), titulo="EL VALLE DE LOS HONGOS", sub="al oeste"),
    _atl(924.2, 3.2, A.rotulo, "rótulo claro venenoso", xy=(1380, 560), titulo="EL CLARO VENENOSO", sub="al este"),
    _tip(936.3, 4.2, 1180, 330, "inv_ore_thorium_02", "Mena de torio", [("≈ 15 de plata", BL)], q=1),
    _tip(940.6, 5.4, 1180, 500, "inv_misc_gem_topaz_01", "Cristal Arcano", [("Entre 14 y 15 de oro", BL)], q=2),
    rot(947.6, "Sin minería ≈ 40 · con minería, de 70 a 100", dur=7.0),
    _veredicto(955.9, 3.2, (960, 760), "nos quedamos con 70: la cifra prudente"),
])

FX_B += [
    # ---------------------------------------------------------------- Artemisa: manual de supervivencia (957,5-992,5)
    com(960.0, "UgzXzWw_upWC6DggDkF4AaABAg", dur=5.0, x=.28, y=.40),
    _atl(964.0, 20.0, A.mision, "misión manual de supervivencia", titulo="Manual de supervivencia", sub="tres consejos de Artemisa",
        texto="Uno: no malvendas en la subasta. Dos: las criaturas reaparecen a los cinco minutos; la ruta se planea en "
              "círculo. Tres: la facción contraria te va a buscar pelea, y los de tu facción con mejor equipo te van a ganar "
              "los enemigos.",
        retrato=pil("trade_mining"), x=1180, y=150, ancho=640,
        resaltar=[("no malvendas", 1.5), ("cinco minutos", 6.2), ("en círculo", 9.1), ("buscar pelea", 12.8),
                  ("ganar los enemigos", 17.0)], boton=("Aceptar", 18.9)),
    _atl(987.1, 4.8, A.cita, "cita la veta", texto="La veta no se defiende; la gente sí.", autor="Crónicas de Warcraft"),

    # ---------------------------------------------------------------- N.º 4 · Gigantes Machacahielo (992,5-1072,5; sin toma)
    mapa("cuna_invierno", [(61, 37, "Vista Eterna", "la puerta del pueblo", "ico:inv_misc_coin_02"),
                           (62, 69, "Gigantes Machacahielo", "al sur del pueblo", "ico:spell_nature_earthquake")],
         993.0, 1006.3, [997.2, 1001.4], "N.º 4 · CUNA DEL INVIERNO", estilo="madera"),
    mg(_vueltas(), 1006.7, 1020.3, [1009.4, 1013.45, 1016.5, 1018.95], "cinco vueltas cronometradas 59/70/83", y=.68),
    mg(_ruleta([("inv_misc_bag_08", "Mochila de viajero", "≈ 19 de oro", 2),
                ("inv_misc_gem_topaz_01", "Cristal Arcano", "≈ 14 de oro", 2),
                ("inv_scroll_06", "Receta: poción de Protección contra la Escarcha superior", "≈ 6 de oro con 20 de plata", 2),
                ("inv_misc_gem_sapphire_02", "Zafiro azul", "entre 4 y 4,5 de oro", 2)]),
       1020.6, 1040.7, [1021.4, 1022.7, 1026.2, 1029.0, 1035.9], "tómbola del botín del gigante", x=.70, y=.54),
    mg(M.pizarra_caidas("inv_stone_01", "E'ko de los Machacahielo", 100, [14, 37, 58, 79, 96], "4 o 5 de cada 100",
                        "≈ 3 de oro", ("cadena de misión", 2)),
       1042.6, 1055.4, [1042.9, 1044.9, 1048.6, 1052.6], "pizarra de caídas del E'ko"),
    _dato(1055.8, 4.0, (330, 300), "inv_ore_thorium_02", "VETAS DE TORIO ENRIQUECIDO"),
    _vuela(1059.9, 2.0, (330, 300), (1500, 470), "inv_misc_gem_topaz_01", curva=.25),
    _sello(1062.9, 3.4, (1400, 520), "70 · MEDIDO", color=(30, 120, 40), giro=-9),
    _veredicto(1066.6, 4.0, (960, 880), "de aquí para arriba: 70 o más"),
]

# ---------------------------------------------------------------- N.º 3 · Zul'Mashar (TOMA at_p3, opcional; respaldo)
FX_B += si_no("at_p3", [
    mapa("peste_este", [(69, 19, "Zul'Mashar", "trolls Fustamusgo · nivel 57-59", "ico:inv_misc_head_troll_01")], 1073.0, 1084.6,
         [1074.0], "N.º 3 · ZUL'MASHAR", "Tierras de la Peste del Este", estilo="oro"),
    _dato(1091.7, 3.0, (1300, 300), "inv_misc_herb_blacklotus", "LOTO NEGRO"),
    _dato(1092.5, 2.6, (1300, 390), "inv_ore_thorium_02", "TORIO"),
    _dato(1093.3, 2.2, (1300, 480), "inv_misc_herb_plaguebloom", "FLOR DE PLAGA"),
    _tip(1097.4, 3.4, 1180, 330, "inv_fabric_purplefire_01", "Paño rúnico", [("Menos de 5 de plata", BL)], q=1),
    _tip(1101.0, 4.2, 1180, 330, "spell_nature_astralrecalgroup", "Mojo potente", [("Entre 39 y 45 de plata", BL)], q=1),
    _dato(1105.5, 3.6, (330, 840), "inv_misc_ticket_darkmoon_01", "CARTAS DE LA LUNA NEGRA"),
    rot(1111.9, "Medido en Forever: ≈ 80 de oro por hora", dur=3.8),
    _dato(1116.3, 3.6, (1180, 300), "inv_misc_food_64", "CASI 100 CON COMIDA Y BUFOS"),
    _sello(1120.0, 2.6, (1350, 520), "150 · CON ÉPICA", color=(120, 40, 170), tam=.8),
])

FX_B += [
    # ---------------------------------------------------------------- Zul'Mashar: dos trolls + Max (1122,5-1157,5)
    _medallon(1126.6, 4.0, (1330, 780), npc(10434), "Caníbal Fustamusgo", "te lanza un maleficio"),
    _medallon(1130.3, 4.4, (1660, 780), pil("ability_rogue_sprint"), "Explorador Fustamusgo", "corre por sus amigos"),
    _dato(1136.6, 3.2, (330, 840), "spell_nature_polymorph", "AQUÍ HACE FALTA CONTROL DE MASAS"),
    _vuela(1139.6, 1.3, (1400, 760), (1880, 420), "ability_rogue_sprint", curva=-.2, tam=70),
    _vuela(1141.3, 1.5, (1880, 380), (1420, 700), "inv_misc_head_troll_01", curva=.25, tam=70),
    _vuela(1141.55, 1.5, (1880, 380), (1520, 760), "inv_misc_head_troll_01", curva=.3, tam=70),
    _vuela(1141.8, 1.5, (1880, 380), (1620, 700), "inv_misc_head_troll_01", curva=.35, tam=70),
    com(1143.5, "Ugx6_5FJdQtbK7XuqC54AaABAg", dur=6.0, x=.30, y=.34),
    _zona(1147.8, 4.4, (1400, 720), "ZUL'MASHAR", "DESDE EL NIVEL 57"),
    _veredicto(1152.3, 3.0, (1400, 880), "un farmeo de tu talla"),

    # ---------------------------------------------------------------- N.º 2 · Zul'Farrak (1157,5-1247,5; sin toma)
    pv(1158.5, ico("achievement_zone_tanaris_01"), "Zul'Farrak · Tanaris", dur=4.0, x=.80, y=.55, tam=320),
    _dato(1161.4, 4.6, (330, 300), "classicon_rogue", "PÍCARO"),
    _dato(1162.2, 3.8, (330, 390), "trade_engraving", "+ ENCANTAMIENTO"),
    rot(1164.5, "Mazmorra de nivel 44 a 54 · tú en nivel 60, en solitario", dur=4.3),
    _tip(1171.8, 4.8, 1180, 330, "inv_hammer_19", "Marra de Zul'Farrak", [("Se consigue en las Tierras del Interior", BL)], q=2),
    atlm(1176.7, 4.6, lambda im, dt, du, m: (
        A.rotulo(im, dt, (470, 640), "TIERRAS DEL INTERIOR", "1 · la selva: la Marra", dur=du),
        A.conector(im, dt - .4, (520, 650), (1380, 650), "ANTES DEL DESIERTO", dur=du - .4, color=(240, 200, 110)),
        A.rotulo(im, dt - 1.0, (1440, 640), "ZUL'FARRAK", "2 · el desierto: la mazmorra", dur=du - 1.0)),
        "excursión a la selva antes del desierto"),
    _dato(1183.5, 3.0, (330, 300), "inv_enchant_disenchant", "LO QUE SUELTAN SE DESENCANTA"),
    _tip(1186.9, 2.7, 1180, 330, "inv_enchant_shardradientlarge", "Fragmento radiante grande", [("El premio de la ruta", AM)], q=3),
    mg(_ticket([(0, "ZUL'FARRAK · PÍCARO", "", "cab"), (0, "", "", "raya"),
                (1, "Medición: 1 h 10 min", "103,30", "fila"), (1, "", "", "raya"),
                (2, "26 × Fragmento radiante", "66,30", "fila"), (2, "    grande", "", "fila"),
                (3, "Vendedor", "35,70", "fila"), (4, "Tela", "1,30", "fila"), (4, "", "", "raya"),
                (5, "POR HORA", "≈ 88", "total"), (6, "tope: 5 entradas por hora", "", "nota")]),
       1189.6, 1214.2, [1189.7, 1192.3, 1197.3, 1202.8, 1205.5, 1208.5, 1211.2], "ticket de caja de Zul'Farrak (de oro)",
       x=.76, y=.56),
    mg(M.tachones("LA MISMA HORA EN ZUL'FARRAK", "inv_enchant_shardradientlarge", "Fragmento radiante grande",
                  ("2,55 de oro", "1,69 de oro"), ("≈ 88 de oro", "≈ 80 de oro"), "con el precio de hoy", "SIGUE EN EL N.º 2"),
       1214.4, 1226.3, [1215.8, 1219.1, 1222.6, 1224.1], "tachones del fragmento"),
    com(1226.7, "UgwH1KJ47xKoYfNUsZd4AaABAg", dur=6.2, x=.30, y=.32),
    mg(_marcador(), 1233.3, 1241.6, [1233.8, 1239.3], "marcador Joel 6 contra 80", y=.70),
    _sello(1241.4, 3.0, (960, 520), "SUERTE OPCIONAL", color=(30, 120, 40), giro=-8, tam=.9),

    # ---------------------------------------------------------------- N.º 1 · La Masacre Este con sacerdote (1247,5-1337,5; sin toma)
    mapa("feralas", [(44, 37, "La Masacre Este", "N.º 1 · sacerdote de las Sombras", "ico:classicon_priest")], 1248.0, 1254.4,
         [1249.5], "N.º 1 · OTRA VEZ LA MASACRE", estilo="madera"),
    rot(1254.6, "La misma mazmorra del N.º 6: otra clase, otra cifra", dur=4.4),
    mg(_termometro(), 1260.2, 1280.4, [1263.5, 1266.97, 1269.6, 1272.1, 1277.1], "termómetro del sacerdote", x=.78, y=.50),
    mg(_dona(), 1280.6, 1290.6, [1282.3, 1288.9], "dona 70-80 % de su oro", x=.26, y=.55),
    _veredicto(1293.0, 2.8, (520, 880), "menos de 3 de oro: no se vende"),
    _tip(1295.8, 5.4, 1180, 330, "inv_enchant_shardbrilliantlarge", "Fragmento luminoso grande",
         [("Se desencanta lo que vale menos de 3 de oro", GR), ("≈ 2,90 de oro", BL)], q=3),
    pv(1302.6, ico("inv_misc_book_09"), "Libros de clase", dur=4.4, x=.14, y=.58, tam=240),
    pv(1304.1, ico("inv_box_02"), "Cofres", dur=2.9, x=.29, y=.62, tam=240),
    _atl(1307.0, 6.3, A.carta, "carta As de Elementales", icono=pil("inv_misc_ticket_tarot_elemental_01"), nombre="As de Elementales",
        texto="Vale entre 79 y 91 de oro.", tipo="Carta de la Luna Negra", inicia="Si tienes mucha suerte", x=1160, y=480,
        resaltar=[("79 y 91 de oro", 3.4)], calidad=Q[3]),
    pv(1314.4, ico("inv_ore_thorium_02"), "Torio enriquecido · ruta opcional", dur=4.8, x=.80, y=.42, tam=300),
    com(1320.3, "UgyKAtV0IIpv3ABrYnB4AaABAg", dur=5.4, x=.30, y=.32),
    mg(_cuenta_ze(), 1325.8, 1335.0, [1325.9, 1327.6, 1330.5, 1333.4], "la cuenta de Zé 100 + 1 100", y=.72),

    # ---------------------------------------------------------------- lo que ya no paga (1337,5-1440; sin toma)
    rotA(1338.1, "ANTES DE CERRAR", "lo que ya no paga", dur=3.6),
    mg(_apaga(os.path.join(D, "caras", "gordok.png"), "El tributo", "La Masacre Norte",
              ["1 · Los bufos del tributo ya no aguantan la muerte.",
               "2 · El botín ligado de los jefes, cofre del tributo incluido, solo es para quien estuvo en la muerte del jefe."],
              "EN SOLITARIO, YA NO SALE"),
       1346.6, 1369.6, [1346.7, 1351.8, 1353.4, 1357.5, 1365.2], "el tributo que se apaga", x=.79, y=.52),
    pv(1370.4, "devilsaurio", "Demosaurios de Un'Goro", dur=4.6, x=.20, y=.58, tam=380),
    _tip(1372.9, 4.8, 1180, 330, "inv_misc_pelt_03", "Cuero de demosaurio",
         [("Antes: 1 de oro con 70 por pieza", GR), ("Hoy: 61 de plata", ROJO_T)], q=1),
    _veredicto(1378.2, 3.6, (960, 880), "hoy: una caminata con dinosaurios"),
    _dato(1382.5, 3.8, (1250, 300), "inv_fabric_purplefire_01", "PAÑO RÚNICO SOLO: < 5 DE PLATA"),
    _dato(1387.0, 4.0, (1250, 400), "inv_misc_groupneedmore", "MAZMORRAS EN GRUPO: ≈ 24 DE ORO/H"),
    mapa("peste_este", [(84, 84, "La Mano de Tyr", "en grupo de 5: ≈ 1 de oro por hora cada uno", "ico:spell_holy_sealofwrath")],
         1392.0, 1398.2, [1392.6], "LA MANO DE TYR", "Tierras de la Peste del Este"),
    _dato(1398.3, 4.6, (1250, 330), "inv_scroll_03", "1 FÓRMULA CADA 75 A 130 HORAS"),
    mg(M.cementerio("LO QUE YA NO PAGA", [("spell_nature_strengthofearthtotem02", "Elementales de Silithus", ["≈ 1 de oro por hora"]),
                                          ("inv_misc_herb_03", "Atriplex salvaje", ["2 de plata"]),
                                          ("inv_misc_monsterhead_01", "Pargo de fuego", ["30 de cobre la pieza"])],
                    ("inv_misc_monsterhead_01", 400000, "pargos para la montura épica")),
       1404.17, 1421.0, [1404.4, 1408.8, 1412.7, 1417.3], "cementerio de lo que no paga"),
    com(1422.2, "Ugy5C7_BC1Fg-UXhpi14AaABAg", dur=3.1, x=.30, y=.30),
    mg(M.censurado("LA CRÍTICA DE VALENTINE", [("inv_misc_map_01", "¿Dónde?"), ("inv_misc_questionmark", "¿En qué?"),
                                               ("inv_misc_coin_02", "¿Con qué cifra?")], "SIN DATOS", ancho=1400),
       1425.3, 1432.6, [1425.65, 1426.71, 1427.97, 1430.4], "censurado Valentine", y=.55),
    _tip(1432.8, 4.6, 1180, 330, "inv_misc_monsterhead_01", "Pargo de fuego",
         [("Precio de venta: 30 de cobre", BL), ("y eso siendo generosos", GR)], q=1),

    # ---------------------------------------------------------------- extras: oro que suma (1440-1500; sin toma)
    rotA(1440.6, "ORO QUE SUMA", "no se farmea por hora", dur=3.0),
    _tip(1444.1, 4.6, 1200, 640, "inv_fabric_moonrag_01", "Tela lunar", [("Se vende entre 45 y 53 de oro", BL)], q=1),
    mg(M.gema("TELA LUNAR", [("trade_tailoring", "Sastrería 230"), ("inv_scroll_03", "Receta · Vista Eterna"),
                             ("inv_fabric_felrag", "2 Telas viles")], ("inv_fabric_moonrag_01", "Tela lunar"),
              destino=("spell_nature_starfall", "pozo lunar", "cada 4 días")),
       1449.0, 1462.3, [1449.6, 1452.0, 1454.9, 1457.4, 1458.2], "gema Tela lunar"),
    mg(_ciclo4(), 1462.5, 1467.3, [1462.6, 1464.3, 1465.5], "ciclo de 4 días de la Tela lunar", x=.80, y=.45),
    _dato(1467.4, 3.8, (1560, 480), "inv_fabric_moonrag_01", "DESTINO DE LA TELA VIL", lado="izq"),
    _vuela(1467.8, 1.6, (320, 820), (1560, 480), "inv_fabric_felrag"),
    _tip(1471.5, 4.6, 1180, 560, "inv_misc_stonetablet_05", "Barra de arcanita",
         [("Entre 29 y 32 de oro", BL), ("La transmuta el alquimista", AM)], q=2),
    pt(1475.7, "o_prof_alquimia", "Alquimia", dur=2.4),
    mg(_semanal(), 1478.3, 1490.6, [1480.7, 1483.35, 1484.0, 1484.83, 1486.16, 1488.4], "recompensa semanal 10/20/40/100",
       y=.66),
    _veredicto(1492.4, 5.4, (960, 880), "oro por semana, en la mazmorra que ya farmeas"),

    # ---------------------------------------------------------------- la cuenta final (1500-1560; sin toma)
    rotA(1502.2, "1 200 DE ORO", "equitación de oficial + montura", dur=4.4, y=.30),
    pv(1504.8, "o_equitacion", "Equitación de oficial", dur=2.8, x=.18, y=.58, tam=300),
    mg(M.reputacion("REPUTACIÓN CON TU CIUDAD", ("inv_banner_01", "Tu ciudad"),
                    premio=("ability_mount_ridinghorse", "Equitación", "≈ 900 de oro"), meta=2, lleno=.5, pregunta="",
                    sello=None, pasos=("barra", "meta", "premio")),
       1507.8, 1517.2, [1508.0, 1508.9, 1512.3], "reputación Honorable 900 + 180"),
    _veredicto(1515.5, 1.9, (960, 900), "+ la montura: ≈ 180 de oro"),
    pv(1517.4, "montura_paladin", "Paladín: misión de montura épica", dur=4.8, x=.36, y=.42, tam=260, marco="naipe"),
    pv(1517.9, "montura_brujo", "Brujo: misión de montura épica", dur=4.3, x=.64, y=.42, tam=260, marco="naipe"),
    _tip(1524.1, 3.8, 1180, 330, "ability_mount_ridinghorse", "Montura racial épica", [("Se liga al recogerla", BL)], q=4),
    _veredicto(1527.8, 2.5, (960, 880), "no hay atajo en la subasta"),
    mg(M.relojes_arena("LA CUENTA FINAL", [("N.º 1 a 100 por hora", 12, M.ORO_T), ("a 70 por hora", 17, M.CIAN),
                                            ("guía pasada, 41 por hora", 29, (200, 120, 90))],
                       meta="1 200 de oro", cinta="MENOS DE LA MITAD DEL TIEMPO"),
       1530.42, 1547.9, [1530.72, 1533.8, 1536.76, 1542.9, 1545.8], "relojes de arena"),
    rotA(1548.4, "CAMBIA SIN PERDER", "si una ruta se llena de gente", dur=3.6, y=.22),
    _dato(1552.2, 6.0, (700, 440), "classicon_priest", "LA MASACRE"),
    _dato(1553.7, 4.5, (700, 540), "inv_misc_head_troll_01", "ZUL'MASHAR"),
    _dato(1554.9, 3.3, (700, 640), "spell_nature_earthquake", "LOS GIGANTES"),
    _veredicto(1556.3, 2.6, (960, 880), "la cuenta casi no cambia"),

    # ---------------------------------------------------------------- cierre (1560-1606)
    mapa("mundo_ruta", [(18, 46, "Kalimdor", None, "kalimdor"),
                        (86, 66, "Reinos del Este", None, "ico:achievement_zone_easternkingdoms_01")],
         1560.4, 1566.3, [1561.5, 1562.0], "15 FARMEOS · 2 CONTINENTES"),
    pv(1563.6, "o_montura_epica", "Una montura épica al final", dur=2.7, x=.50, y=.62, tam=300),
    com(1566.6, "UgyuivCUoUL9RjwKpi14AaABAg", dur=5.8, x=.30, y=.34),
    _atl(1572.3, 4.8, A.carta, "carta guía de puntos de legado", icono=pil("inv_misc_note_01"), nombre="Guía de puntos de legado",
        texto="Para experiencia y profesiones.", tipo="Pedido de Delnardo", inicia="Queda anotada", x=1180, y=760,
        resaltar=[("experiencia y profesiones", 1.0)]),
    _atl(1577.1, 6.3, A.mision_aceptada, "todos los comentarios se leen", pregunta="¿Cuál te rinde más en Forever?",
        sub="cuéntalo con tu cifra real", titulo="TODOS LOS COMENTARIOS SE LEEN", y=560),
    pv(1588.9, ico("inv_shirt_guildtabard_01"), "Tu hermandad", dur=3.0, x=.80, y=.58, tam=260),
    _vuela(1593.6, 1.6, (300, 760), (1500, 560), "inv_misc_map_01"),
    _veredicto(1596.8, 2.1, (960, 880), "y La Masacre, para ti solo"),
    pv(1599.0, "logo_wow_forever", "Nos vemos en Azeroth", dur=5.6, x=.50, y=.45, tam=520),
]
