# -*- coding: utf-8 -*-
"""MG NUEVOS de «15 DESAPARECIDOS de Skyrim que NUNCA fuiste a buscar» (Crónicas de Tamriel, 31-dic-2026; R48). Misma letra y papel de mg_tes.
  caso      FIRMA: cartel SE BUSCA clavado, que se balancea y recibe el sello de cómo terminó el caso (uno por puesto)
  hilo      alfileres con la foto sobre el MAPA ORIGINAL y el hilo rojo entre quien pregunta y quien falta (se tensa, o se rompe)
  anios     pared de la mina rayada: una raya por año hasta la cuenta real
  diario    la última fecha de un diario y la regla de las cuatro eras: el marcador retrocede los años que se equivocó
  gatillo   dos partidas, dos pulsos: en una no le hablas y sigue viva; en la otra la saludas y la línea se apaga
  tablero   los quince carteles juntos con su sello (cuadro para captura)
Todas devuelven fn(dt, dur, marcas) → BGRA, como el resto del kit.
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import mg_tes as T
from mg_tes import BLANCO, HUESO, ORO, SANGRE, _ancho_track, _cabe, _cara, _eo, _hoja_papel, _humo, _partir, _pop, _remate, _salida, _texto, fuente

TINTA, ROJO = (44, 28, 16), (150, 24, 18)
VERDE = (34, 104, 48)
_c = {}


def _foto(ruta, w, h, foco):
    """ruta None = nadie sabe qué cara tiene: silueta con «?». Foto rectangular w×h encuadrada en la cara; foco = (cx, cy, zoom). Recortes sin fondo: sobre tostado."""
    k = ("foto", ruta, w, h, foco)
    if k not in _c and not ruta:
        f = Image.new("RGBA", (w, h), (150, 124, 88, 255))
        d = ImageDraw.Draw(f)
        d.ellipse((w * .5 - h * .2, h * .14, w * .5 + h * .2, h * .6), fill=(58, 42, 30, 255))
        d.ellipse((w * .5 - h * .42, h * .62, w * .5 + h * .42, h * 1.5), fill=(58, 42, 30, 255))
        d.text((w * .5, h * .38), "?", font=fuente("Bold Condensed", int(h * .38)), fill=(240, 226, 196, 255), anchor="mm")
        _c[k] = f
    if k not in _c:
        im = Image.open(ruta).convert("RGBA")
        cx, cy, z = foco
        esc = max(w / im.width, h / im.height) if z >= 1 else min(w / im.width, h / im.height)
        esc *= max(1.0, z)
        lw, lh = w / esc, h / esc
        x0, y0 = min(max(0, cx * im.width - lw / 2), max(0, im.width - lw)), min(max(0, cy * im.height - lh / 2), max(0, im.height - lh))
        if z < 1:
            x0, y0 = (im.width - lw) / 2, (im.height - lh) / 2
        c = im.crop((int(x0), int(y0), int(x0 + lw), int(y0 + lh))).resize((w, h), Image.LANCZOS)
        rgb = np.asarray(c, np.float32).copy()
        vis = rgb[..., 3] > 60
        lum = rgb[..., :3][vis].mean() if vis.any() else 100
        if lum < 92:                                            # capturas oscuras: subir medios tonos
            rgb[..., :3] = 255 * (rgb[..., :3] / 255) ** (math.log(92 / 255) / math.log(max(lum, 10) / 255))
        c = Image.fromarray(rgb.clip(0, 255).astype(np.uint8), "RGBA")
        f = Image.new("RGBA", (w, h), (122, 100, 74, 255))
        f.alpha_composite(c)
        _c[k] = f
    return _c[k]


def _sombra(im, r=14, dx=8, dy=14, k=.6):
    P = 3 * r
    out = Image.new("RGBA", (im.width + 2 * P, im.height + 2 * P), (0, 0, 0, 0))
    a = Image.new("L", out.size, 0)
    a.paste(im.getchannel("A"), (P + dx, P + dy))
    out.putalpha(a.filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * k)))
    out.alpha_composite(im, (P, P))
    return out, P


def _clavo(d, x, y, r=13):
    d.ellipse((x - r + 3, y - r + 5, x + r + 3, y + r + 5), fill=(20, 10, 4, 120))
    d.ellipse((x - r, y - r, x + r, y + r), fill=(70, 66, 62, 255), outline=(24, 20, 18, 255), width=3)
    d.ellipse((x - r * .5, y - r * .6, x + r * .1, y), fill=(176, 172, 164, 255))


def _tinta(im, cx, cy, texto, u, color, giro, tam, ancho=None):
    """Sello de tinta sobre papel: cae desde grande, letra SIN sombra (es tinta), con fondo claro para que se lea sobre la foto."""
    if u <= 0:
        return
    tmp = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
    f = _cabe(tmp, texto, "Bold Condensed", tam, ancho or 9999, 3)
    tw, th = int(_ancho_track(tmp, texto, f, 3)) + 52, f.size + 32
    s = Image.new("RGBA", (tw + 16, th + 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    d.rounded_rectangle((8, 8, tw + 8, th + 8), 8, fill=(238, 222, 190, 244), outline=color + (255,), width=8)
    d.rounded_rectangle((20, 20, tw - 4, th - 4), 4, outline=color + (200,), width=2)
    x = 8 + (tw - _ancho_track(tmp, texto, f, 3)) / 2
    for c in texto:
        d.text((x, 8 + th / 2 + 1), c, font=f, fill=color + (255,), anchor="lm")
        x += tmp.textlength(c, font=f) + 3
    k = 1 + 1.5 * (1 - _eo(u / .55))
    s = s.rotate(giro, resample=Image.BICUBIC, expand=True)
    s = s.resize((max(2, int(s.width * k)), max(2, int(s.height * k))), Image.BILINEAR)
    if u < .3:
        a = np.array(s)
        a[..., 3] = (a[..., 3] * u / .3).astype(np.uint8)
        s = Image.fromarray(a)
    im.alpha_composite(s, (max(0, int(cx - s.width / 2)), max(0, int(cy - s.height / 2))))


# ------------------------------------------------------------------ FIRMA: el cartel de cada desaparecido
def caso(numero, nombre, ruta, falta, busca, sello, i_sello=0, foco=(.5, .35, 1.0), color=ROJO, ancho=590):
    """SE BUSCA: cartel clavado con foto, dónde falta y quién pregunta por él; se balancea del clavo y, en la marca, cae el sello."""
    fw, fh, alto = ancho - 92, 318, 880

    def base():
        k = ("caso", numero, nombre, ruta)
        if k not in _c:
            im = _hoja_papel(ancho, alto, 60 + numero)
            d = ImageDraw.Draw(im)
            d.text((ancho / 2, 88), "SE BUSCA", font=fuente("Bold Condensed", 104), fill=ROJO + (255,), anchor="mm")
            d.line((48, 144, ancho - 48, 144), fill=TINTA + (255,), width=4)
            d.text((58, 172), f"CASO {numero}", font=fuente("Bold Condensed", 38), fill=TINTA + (255,), anchor="lm")
            d.text((ancho - 58, 172), "SKYRIM", font=fuente("Bold Condensed", 38), fill=TINTA + (255,), anchor="rm")
            im.alpha_composite(_foto(ruta, fw, fh, foco), (46, 200))
            d.rectangle((44, 198, 46 + fw + 2, 200 + fh + 2), outline=TINTA + (255,), width=5)
            d.text((ancho / 2, 570), nombre.upper(), font=_cabe(d, nombre.upper(), "Bold Condensed", 82, ancho - 90), fill=TINTA + (255,), anchor="mm")
            y = 632
            for et, tx in (("FALTA EN", falta), ("PREGUNTA", busca)):
                d.text((54, y), et, font=fuente("Bold Condensed", 32), fill=ROJO + (255,), anchor="lm")
                d.text((182, y), tx, font=_cabe(d, tx, "SemiBold Condensed", 42, ancho - 182 - 46), fill=TINTA + (255,), anchor="lm")
                y += 52
            _c[k] = im
        return _c[k].copy()

    def fn(dt, dur, marcas):
        im = base()
        mk = list(marcas) + [99] * 4
        t = dt - mk[i_sello]
        if t > 0:
            _tinta(im, ancho / 2, 786, sello, t / .32, color, -4, 74, ancho - 110)
        _clavo(ImageDraw.Draw(im), ancho / 2, 26)
        im, P = _sombra(im)
        ang = 13 * math.exp(-2.4 * dt) * math.cos(6.2 * dt) + .7 * math.sin(dt * 1.5)          # cuelga del clavo
        if 0 < t < .8:
            ang += 3.2 * math.exp(-6 * t) * math.sin(30 * t)
        im = im.rotate(ang, resample=Image.BICUBIC, center=(P + ancho / 2, P + 26))
        return _salida(im, dt, pop=False)
    return fn


# ------------------------------------------------------------------ el hilo rojo sobre el mapa original
def _mapa(ruta, caja, w, h):
    k = ("mapa", ruta, caja, w, h)
    if k not in _c:
        im = Image.open(ruta).convert("RGB")
        W, H = im.size
        u0, v0, u1 = caja
        lw = (u1 - u0) * W
        lh = lw * h / w
        x0, y0 = u0 * W, min(max(0, v0 * H), H - lh)
        c = im.crop((int(x0), int(y0), int(x0 + lw), int(y0 + lh))).resize((w, h), Image.LANCZOS).convert("RGBA")
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        q = np.clip(np.minimum(np.minimum(xx, w - xx), np.minimum(yy, h - yy)) / 90, 0, 1)
        a = np.asarray(c, np.float32).copy()
        a[..., :3] *= (.62 + .38 * q)[..., None]
        _c[k] = (Image.fromarray(a.astype(np.uint8), "RGBA"), (x0 / W, y0 / H, lw / W, lh / H))
    return _c[k]


def hilo(titulo, mapa, caja, alfileres, hilos, remate=None, ancho=1640, alto=800, D=196):
    """alfileres = [(ruta|None, nombre, (u, v), foco, marca, estado|None, (dx, dy))]; None = nadie sabe qué cara tiene: silueta con «?».
    hilos = [(a, b, marca, marca_rota|None, rótulo|None)]; el rótulo va en su placa a la mitad. caja = (u0, v0, u1) del mapa."""
    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, alto + 104 + (70 if remate else 0), titulo)
        base, (cu, cv, lu, lv) = _mapa(mapa, caja, ancho - 60, alto)
        X, Y = M + 30, M + 104
        im.alpha_composite(base, (X, Y))
        d = ImageDraw.Draw(im)
        d.rectangle((X - 3, Y - 3, X + ancho - 57, Y + alto + 3), outline=ORO + (255,), width=5)
        P = []
        for ruta, nom, (u, v), foco, i, est, (dx, dy) in alfileres:
            px, py = X + (u - cu) / lu * (ancho - 60), Y + (v - cv) / lv * alto
            P.append((px, py, px + dx, py + dy))
        for a, b, i, rota, rot in hilos:
            t = dt - mk[i]
            if t <= 0:
                continue
            u = _eo(t / .9)
            (x0, y0), (x1, y1) = P[a][2:], P[b][2:]
            tr = dt - mk[rota] if rota is not None else -1
            panza = 70 * (1 - .75 * _eo((t - .7) / .5)) + (6 * math.sin(16 * t) * math.exp(-3 * t))
            pts = []
            for q in range(61):
                w = q / 60
                if w > u:
                    break
                yy = y0 + (y1 - y0) * w + panza * 4 * w * (1 - w)
                pts.append((x0 + (x1 - x0) * w, yy))
            if tr > 0:                                         # se rompe al centro y las puntas caen
                n, g = len(pts) // 2, 260 * _eo(tr / .7)
                la = [(x + (n - q) * 0, y + g * (q / n) ** 2) for q, (x, y) in enumerate(pts[:n])]
                lb = [(x, y + g * ((len(pts) - 1 - n - q) / n) ** 2) for q, (x, y) in enumerate(pts[n:])]
                tramos = [[(x0 + (x - x0) * (1 - .35 * _eo(tr / .7)), y) for x, y in la], [(x1 + (x - x1) * (1 - .35 * _eo(tr / .7)), y) for x, y in lb]]
            else:
                tramos = [pts]
            for tr_ in tramos:
                if len(tr_) > 1:
                    tr_ = [(x, min(y, Y + alto - 12)) for x, y in tr_]
                    d.line([(x + 4, y + 9) for x, y in tr_], fill=(0, 0, 0, 130), width=12, joint="curve")
                    d.line(tr_, fill=(120, 10, 10, 255), width=12, joint="curve")
                    d.line([(x - 1, y - 2) for x, y in tr_], fill=(232, 44, 36, 255), width=6, joint="curve")
            if rot and u >= 1:
                s = _pop(t - .9, .35)
                f = fuente("Bold Condensed", max(8, int(46 * s)))
                tw = _ancho_track(d, rot, f, 2) / 2 + 26
                cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 20
                if s > .1:
                    d.rounded_rectangle((cx - tw, cy - 38 * s, cx + tw, cy + 38 * s), 10, fill=(18, 14, 12, 255), outline=(232, 44, 36, 255), width=4)
                    _texto(d, (cx, cy), rot, f, HUESO, "mm", track=2)
        for (ruta, nom, uv, foco, i, est, _), (px, py, x, y) in zip(alfileres, P):
            t = dt - mk[i]
            if t <= 0:
                continue
            s = _pop(t, .4)
            d.line((px, py, x, y), fill=(20, 12, 8, 255), width=7)
            d.ellipse((px - 12, py - 12, px + 12, py + 12), fill=(232, 44, 36, 255), outline=(20, 12, 8, 255), width=4)
            R = D * s / 2
            if R < 8:
                continue
            if ruta:
                c = _cara(ruta, D, foco).resize((max(2, int(2 * R)),) * 2, Image.BILINEAR)
                im.alpha_composite(c, (int(x - R), int(y - R)))
            else:
                k = .5 + .5 * math.sin(dt * 5)
                d.ellipse((x - R - 18 * k, y - R - 18 * k, x + R + 18 * k, y + R + 18 * k), outline=(232, 44, 36, 255), width=5)
                d.ellipse((x - R, y - R, x + R, y + R), fill=(34, 28, 26, 255))
                d.text((x, y), "?", font=fuente("Bold Condensed", max(8, int(150 * s))), fill=HUESO + (255,), anchor="mm")
            d.ellipse((x - R - 5, y - R - 5, x + R + 5, y + R + 5), outline=HUESO + (255,), width=7)
            f = fuente("Bold Condensed", 46)
            tw = _ancho_track(d, nom.upper(), f, 2) / 2 + 22
            ey = y + D / 2 + 30
            d.rounded_rectangle((x - tw, ey - 32, x + tw, ey + 32), 9, fill=(18, 14, 12, 255), outline=HUESO + (255,), width=3)
            _texto(d, (x, ey), nom.upper(), f, BLANCO, "mm", track=2)
            if est and dt > mk[est[1]]:
                k = _pop(dt - mk[est[1]], .35)
                fe = fuente("Bold Condensed", max(8, int(42 * k)))
                tw = _ancho_track(d, est[0], fe, 2) / 2 + 20
                d.rounded_rectangle((x - tw, ey + 36, x + tw, ey + 92), 9, fill=(150, 24, 18, 255), outline=HUESO + (255,), width=3)
                _texto(d, (x, ey + 64), est[0], fe, BLANCO, "mm", track=2)
        _remate(d, M, ancho, alto + 174, remate, dt, mk, tam=56)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ una raya por año
def anios(titulo, n, i_cuenta=0, i_fin=1, tarda=3.6, sub="AÑOS ESPERANDO", remate=None, ancho=1560):
    """Pared de la mina: las rayas se graban de cinco en cinco, cada vez más rápido, y el contador llega a la cifra real."""
    h = 660 + (80 if remate else 0)
    grupos = math.ceil(n / 5)
    cols = 13
    gx, gy = 72, 118

    def pared(w, hh):
        k = ("pared", w, hh)
        if k not in _c:
            rng = np.random.default_rng(9)
            g = np.zeros((hh, w), np.float32)
            for p, am in ((90, 34), (34, 20), (12, 12), (4, 9)):
                g += np.asarray(Image.fromarray((rng.random((hh // p + 2, w // p + 2)) * 255).astype(np.uint8)).resize((w, hh), Image.BICUBIC), np.float32) / 255 * am
            gyv, gxv = np.gradient(g)
            luz = np.clip(58 + g * .5 + (gxv + gyv) * 5, 20, 150)
            a = np.dstack([luz * 1.02, luz * .94, luz * .84, np.full_like(luz, 255)]).astype(np.uint8)
            _c[k] = Image.fromarray(a, "RGBA")
        return _c[k]

    def raya(d, x0, y0, x1, y1, u):
        x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        d.line((x0 + 4, y0 + 3, x + 4, y + 3), fill=(16, 12, 10, 255), width=9)
        d.line((x0, y0, x, y), fill=(236, 226, 204, 255), width=7)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        im, M = _humo(ancho, h, titulo)
        pw, ph = 1010, 512
        px, py = M + 40, M + 112
        im.alpha_composite(pared(pw, ph), (px, py))
        d = ImageDraw.Draw(im)
        d.rectangle((px - 3, py - 3, px + pw + 2, py + ph + 2), outline=ORO + (255,), width=5)
        u = max(0.0, min(1.0, (dt - mk[i_cuenta]) / tarda))
        v = n * u ** 2.1 if u < 1 else n
        if dt >= mk[i_fin]:
            v = n
        rng = np.random.default_rng(3)
        for g in range(grupos):
            jx, jy = rng.uniform(-5, 5, 2)
            x, y = px + 42 + (g % cols) * gx + jx, py + 34 + (g // cols) * (gy + 44) + jy
            for q in range(5):
                k = g * 5 + q
                if k >= n or v <= k:
                    break
                w = min(1.0, (v - k) * 1.0)
                if q < 4:
                    raya(d, x + q * 13, y, x + q * 13 + rng.uniform(-2, 2), y + gy - 10, w)
                else:
                    raya(d, x - 9, y + gy - 30, x + 50, y + 16, w)
        s = 1 + (.16 * math.exp(-5 * (dt - mk[i_fin])) if dt > mk[i_fin] else 0)
        cx = M + 40 + pw + (ancho - 80 - pw) / 2 + 14
        _texto(d, (cx, M + 316), str(int(v)), fuente("Bold Condensed", int(250 * s)), ORO, "mm")
        for q, ln in enumerate(sub.split("\n")):
            _texto(d, (cx, M + 470 + 66 * q), ln, fuente("Bold Condensed", 60), HUESO, "mm", track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ el diario que se equivoca de era
ERAS = [("1.ª ERA", 2920), ("2.ª ERA", 896), ("3.ª ERA", 433), ("4.ª ERA", 200)]


def diario(titulo, primera, ultima, i_1=0, i_2=1, i_cuenta=2, ancho=1620):
    """Dos entradas de su diario y, debajo, la regla de las cuatro eras a ESCALA REAL: el marcador sale de la fecha buena y se va para
    atrás hasta la que escribió, contando los años. primera/ultima = (rótulo, texto de la fecha, era 1-4, año)."""
    tot = sum(x for _, x in ERAS)
    ab = lambda e, a: sum(x for _, x in ERAS[:e - 1]) + a  # noqa: E731
    A, B = ab(*primera[2:]), ab(*ultima[2:])
    h = 760

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        im, M = _humo(ancho, h, titulo)
        hw, hh = 720, 300
        for q, (dato, i) in enumerate(((primera, i_1), (ultima, i_2))):
            t = dt - mk[i]
            if t <= 0:
                continue
            hoja = _hoja_papel(hw, hh, 80 + q)
            dh = ImageDraw.Draw(hoja)
            dh.text((46, 62), dato[0].upper(), font=fuente("Bold Condensed", 44), fill=ROJO + (255,), anchor="lm")
            f = T._mano(76)
            s = dato[1]
            m = max(1, int(len(s) * min(1.0, t / .9)))
            while dh.textlength(s, font=f) > hw - 90:
                f = T._mano(f.size - 4)
            dh.text((46, 160), s[:m], font=f, fill=TINTA + (255,), anchor="lm")
            if q and t > 1.0:
                u = _eo((t - 1.0) / .4)
                dh.ellipse((24, 104, 24 + (hw - 60) * u, 222), outline=(196, 24, 18, 255), width=8)
            for r in range(2):
                dh.line((46, 238 + r * 26, hw - 60 - 130 * r, 238 + r * 26), fill=(150, 120, 84, 255), width=4)
            hs, P = _sombra(hoja.rotate(1.6 if q else -1.6, resample=Image.BICUBIC, expand=True), 10)
            im.alpha_composite(hs, (int(M + 60 + q * (hw + 60) - P), int(M + 118 - P + 40 * (1 - _eo(t / .35)))))
        d = ImageDraw.Draw(im)
        x0, w, y = M + 90, ancho - 180, M + 590
        ac, cols = 0, [(116, 82, 44), (150, 108, 58), (186, 138, 76), (222, 178, 100)]
        for (nom, L), c in zip(ERAS, cols):
            a, b = x0 + w * ac / tot, x0 + w * (ac + L) / tot
            d.rectangle((a, y - 30, b, y + 30), fill=c + (255,), outline=(18, 14, 12, 255), width=4)
            f = _cabe(d, nom, "Bold Condensed", 46, b - a - 10, 0, 30)
            if d.textlength(nom, font=f) < b - a - 6:
                d.text(((a + b) / 2, y), nom, font=f, fill=(20, 14, 8, 255), anchor="mm")
            else:
                d.text(((a + b) / 2, y - 56), nom, font=fuente("Bold Condensed", 40), fill=HUESO + (255,), anchor="mm")
            ac += L
        if dt > mk[i_1]:
            u = _eo((dt - mk[i_cuenta]) / 1.7) if dt > mk[i_cuenta] else 0
            p = A + (B - A) * u
            xa, xp = x0 + w * A / tot, x0 + w * p / tot
            if u > 0:
                d.rectangle((min(xa, xp), y + 38, max(xa, xp), y + 52), fill=(232, 44, 36, 255))
            for x, c in ((xa, HUESO), (xp, (232, 44, 36))):
                d.polygon([(x, y + 32), (x - 22, y + 74), (x + 22, y + 74)], fill=c + (255,), outline=(18, 14, 12, 255))
            if u > 0:
                an = int(abs(A - p))
                _texto(d, ((x0 + w * (A + B) / 2 / tot), y + 116), f"{an:,}".replace(",", " ") + " AÑOS ATRÁS", fuente("Bold Condensed", 84), T.SANGRE_LETRA, "mm", track=2)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ dos partidas, dos pulsos
def gatillo(titulo, ruta, foco, arriba, abajo, i_a=0, i_vive=1, i_b=2, i_sale=3, i_muere=4, saludo="«Hola»", ancho=1660):
    """arriba/abajo = (rótulo, veredicto). La línea de arriba late siempre; la de abajo late hasta que la saludas, sales, y se queda plana."""
    h = 780

    def pulso(x, fase):
        z = (x / 210 + fase) % 1
        for c, a, s in ((.30, .12, .03), (.42, -.18, .012), (.47, 1.0, .014), (.53, -.34, .014), (.70, .2, .035)):
            z_ = a * math.exp(-((z - c) / s) ** 2 / 2)
            if abs(z_) > .004:
                return z_
        return 0.0

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 8
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        for q, ((rot, ver), i0) in enumerate(((arriba, i_a), (abajo, i_b))):
            t = dt - mk[i0]
            if t <= 0:
                continue
            y = M + 292 + q * 336
            muerta = q == 1 and dt > mk[i_muere]
            tm = dt - mk[i_muere]
            col = (232, 60, 48) if muerta else (112, 214, 104)
            D = 210
            im.alpha_composite(T._gris(_cara(ruta, D, foco), _eo(tm / .8) if muerta else 0), (int(M + 46), int(y - D / 2)))
            d.ellipse((M + 41, y - D / 2 - 5, M + 51 + D, y + D / 2 + 5), outline=col + (255,), width=8)
            _texto(d, (M + 300, y - 116), rot, fuente("Bold Condensed", 54), HUESO, "lm", track=2)
            x0, x1 = M + 300, M + ancho - 420
            d.rounded_rectangle((x0 - 8, y - 78, x1 + 8, y + 98), 10, fill=(16, 20, 18, 255), outline=(96, 92, 80, 255), width=3)
            cab = x0 + (x1 - x0) * min(1.0, t / 1.2)
            xm = x0 + (x1 - x0) * .56
            pts = []
            for x in range(int(x0), int(cab), 3):
                v = pulso(x - x0, -dt * 1.15)
                if muerta and x > xm + (1 - _eo(tm / .5)) * (x1 - xm):
                    v = 0
                pts.append((x, y + 24 - 84 * v))
            if len(pts) > 1:
                if muerta:
                    izq, der = [p for p in pts if p[0] <= xm], [p for p in pts if p[0] > xm]
                    if len(izq) > 1:
                        d.line(izq, fill=(112, 214, 104, 255), width=7, joint="curve")
                    if len(der) > 1:
                        d.line(der, fill=col + (255,), width=8, joint="curve")
                else:
                    d.line(pts, fill=col + (255,), width=7, joint="curve")
            if q == 1:
                s = _pop(t - .5, .35)                                   # el globo de tu saludo
                if s > .1:
                    f = fuente("Bold Condensed", max(8, int(56 * s)))
                    bx = x0 + 210
                    tw = d.textlength(saludo, font=f) / 2 + 26
                    d.rounded_rectangle((bx - tw, y - 66, bx + tw, y + 10), 20, fill=(244, 238, 222, 255), outline=(30, 24, 20, 255), width=4)
                    d.polygon([(bx - 18, y + 8), (bx + 14, y + 8), (bx - 26, y + 40)], fill=(244, 238, 222, 255))
                    d.text((bx, y - 28), saludo, font=f, fill=(24, 18, 14, 255), anchor="mm")
                ts = dt - mk[i_sale]
                if ts > 0:                                              # la puerta por la que te vas
                    k = _eo(ts / .4)
                    d.line((xm, y - 78, xm, y - 78 + 176 * k), fill=ORO + (255,), width=6)
                    f = fuente("Bold Condensed", 40)
                    tw = d.textlength("TE VAS", font=f) / 2 + 16
                    d.rounded_rectangle((xm - tw, y + 58, xm + tw, y + 108), 8, fill=ORO + (255,))
                    d.text((xm, y + 83), "TE VAS", font=f, fill=(24, 18, 12, 255), anchor="mm")
            ti = dt - mk[i_vive if q == 0 else i_muere]
            if ti > 0:
                s = _pop(ti, .35)
                f = _cabe(d, ver, "Bold Condensed", 84, 370, 2)
                _texto(d, (M + ancho - 206, y + 8), ver, fuente("Bold Condensed", max(8, int(f.size * s))), T.SANGRE_LETRA if q else (128, 226, 116), "mm", track=2)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ el tablero de los quince
def tablero(titulo, filas, i_sellos=0, ancho=1820):
    """filas = [(número, ruta, foco, nombre, lugar, sello, color)] del 15 al 1: carteles chicos clavados en la madera del tablón; en la marca
    caen los sellos en ráfaga."""
    cols, cw, ch = 5, 352, 292
    h = 104 + ch * math.ceil(len(filas) / cols) + 14

    def madera(w, hh):
        k = ("madera", w, hh)
        if k not in _c:
            rng = np.random.default_rng(21)
            a = np.zeros((hh, w, 3), np.float32)
            y = 0
            while y < hh:
                t = int(rng.integers(118, 158))
                veta = np.asarray(Image.fromarray((rng.random((max(2, t // 5), 7)) * 255).astype(np.uint8)).resize((w, t), Image.BICUBIC), np.float32) / 255
                tono = np.array((74, 50, 32), np.float32) * rng.uniform(.82, 1.14)
                b = tono[None, None] * (.72 + .5 * veta[..., None])
                b[:4] *= .3
                a[y:y + t] = b[:min(t, hh - y)]
                y += t
            m = Image.new("L", (w, hh), 0)
            ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, hh - 1), 16, fill=255)
            im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
            im.putalpha(m)
            _c[k] = im
        return _c[k]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        M = 16
        im = Image.new("RGBA", (ancho + 2 * M, h + 2 * M), (0, 0, 0, 0))
        im.alpha_composite(madera(ancho, h), (M, M))
        d = ImageDraw.Draw(im)
        _texto(d, (M + ancho / 2, M + 54), titulo.upper(), _cabe(d, titulo.upper(), "Bold Condensed", 72, ancho - 120, 4), HUESO, "mm", track=4)
        rng = np.random.default_rng(4)
        for q, (n, ruta, foco, nom, lug, sello, col) in enumerate(filas):
            giro = float(rng.uniform(-2.2, 2.2))
            t = dt - .08 - q * .05
            if t <= 0:
                continue
            w, hh = cw - 22, ch - 18
            p = _hoja_papel(w, hh, 100 + q)
            dp = ImageDraw.Draw(p)
            p.alpha_composite(_foto(ruta, 138, 124, foco), (20, 22))
            dp.rectangle((18, 20, 159, 147), outline=TINTA + (255,), width=4)
            dp.text((w - 26, 54), str(n), font=fuente("Bold Condensed", 72), fill=ROJO + (255,), anchor="rm")
            for j, ln in enumerate(_partir(dp, lug, fuente("SemiBold Condensed", 32), w - 190)[:2]):
                dp.text((172, 104 + 32 * j), ln, font=fuente("SemiBold Condensed", 32), fill=TINTA + (255,), anchor="lm")
            dp.text((w / 2, 174), nom.upper(), font=_cabe(dp, nom.upper(), "Bold Condensed", 46, w - 44), fill=TINTA + (255,), anchor="mm")
            ts = dt - mk[i_sellos] - q * .06
            if ts > 0:
                _tinta(p, w * .5, 228, sello, ts / .26, col, 0, 36, w - 80)
            _clavo(dp, w / 2, 14, 9)
            p = p.rotate(giro, resample=Image.BICUBIC, expand=True)
            u = _eo(t / .22)
            if u < 1:
                a = np.array(p)
                a[..., 3] = (a[..., 3] * u).astype(np.uint8)
                p = Image.fromarray(a)
            im.alpha_composite(p, (int(M + 32 + (q % cols) * cw), int(M + 96 + (q // cols) * ch - 26 * (1 - u))))
        return _salida(im, dt, pop=False)
    return fn
