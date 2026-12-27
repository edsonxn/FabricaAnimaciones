# -*- coding: utf-8 -*-
"""Motion graphics de FULL LOOT STORIES (§C07, Albion Online en inglés): madera oscura, hierro, pergamino, oro viejo y lacre;
letra Cinzel. Todo sobre placas opacas (§R72). Cada pieza devuelve fn(dt, dur, marcas) -> BGRA a cuadro entero (x=.5, y=.5);
`marcas` = segundos relativos de las palabras de la voz. Nacido en fls_fricks (25-dic-2026).
  letrero   lugar y fecha en una tabla de madera con remaches      cifra     número grande que cuenta, con su aclaración
  vaciado   cofres del gremio que bajan mientras se llena el del ladrón, con reloj (valores leídos de la grabación)
  carta     pergamino que se desenrolla; cada idea de la nota entra con su palabra (PARAFRASEADA, nunca cita literal)
  versiones dos expedientes enfrentados: las pistas caen en uno u otro y la balanza se inclina
  recompensa  la oferta que sube (x4, x10, x100) y el contador de devueltos que se queda en 0
  reglas    tres pasos con sello de lacre                          boton     suscripción
"""
import math

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
ORO, CREMA, ROJO, TURQ = (255, 206, 112), (255, 244, 222), (206, 58, 40), (92, 226, 214)
NEGRO, MADERA, HIERRO, TINTA, PAPEL = (16, 10, 6), (44, 30, 20), (96, 88, 80), (58, 32, 18), (232, 208, 164)
CINZEL = "C:/FabricaAnimaciones/nucleo/datos/fuentes_atlas/Cinzel.ttf"
_F, _C = {}, {}


def fu(px, peso=900):
    k = (px, peso)
    if k not in _F:
        f = ImageFont.truetype(CINZEL, px)
        f.set_variation_by_axes([peso])
        _F[k] = f
    return _F[k]


def cl(x, a=0., b=1.):
    return a if x < a else b if x > b else x


def su(x):
    x = cl(x)
    return x * x * (3 - 2 * x)


def reb(k):
    k = cl(k) - 1
    return 1 + 2.4 * k ** 3 + 1.4 * k ** 2


def env(t, dur, ent=.3, sal=.3):
    return su(t / ent) * su((dur - t) / sal)


def _m(marcas, i, d):
    return marcas[i] if marcas and i < len(marcas) and marcas[i] is not None else d


def lienzo():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def bgra(im):
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGBA2BGRA)


def texto(s, px, color=CREMA, borde=None, col_borde=NEGRO):
    """Texto con contorno grueso y sombra, en su propia imagen (con caché)."""
    k = ("t", s, px, color, borde, col_borde)
    if k not in _C:
        f, b = fu(px), max(4, px // 13) if borde is None else borde
        x0, y0, x1, y1 = f.getbbox(s, stroke_width=b)
        im = Image.new("RGBA", (x1 - x0 + 24, y1 - y0 + 24), (0, 0, 0, 0))
        if b:
            so = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(so).text((12 - x0, 16 - y0), s, font=f, fill=(0, 0, 0, 210), stroke_width=b, stroke_fill=(0, 0, 0, 210))
            im = so.filter(ImageFilter.GaussianBlur(5))
        ImageDraw.Draw(im).text((12 - x0, 12 - y0), s, font=f, fill=color, stroke_width=b, stroke_fill=col_borde)
        _C[k] = im
    return _C[k]


def pon(base, p, cx, cy, a=1., esc=1., giro=0., izq=False):
    if a <= .01 or esc <= .02:
        return
    if abs(esc - 1) > .004:
        p = p.resize((max(1, int(p.width * esc)), max(1, int(p.height * esc))), Image.BICUBIC)
    if abs(giro) > .05:
        p = p.rotate(giro, Image.BICUBIC, expand=True)
    if a < .995:
        p = p.copy()
        p.putalpha(p.getchannel("A").point(lambda v: int(v * a)))
    x, y = int(cx if izq else cx - p.width / 2), int(cy - p.height / 2)
    sx, sy = max(0, -x), max(0, -y)
    if sx < p.width and sy < p.height and x < W and y < H:
        base.alpha_composite(p, (max(0, x), max(0, y)), (sx, sy))


def tabla(w, h, borde=ORO):
    """Placa de madera casi negra con vetas, marco de hierro y remaches."""
    k = ("tabla", w, h, borde)
    if k not in _C:
        r = np.random.default_rng(w * 7 + h)
        v = cv2.GaussianBlur(r.normal(0, 1, (h, max(8, w // 24))).astype(np.float32), (0, 0), 1.2)
        v = cv2.resize(v, (w, h), interpolation=cv2.INTER_CUBIC)
        a = np.clip(np.array(MADERA, np.float32) * (.82 + .16 * v[..., None]), 0, 255).astype(np.uint8)
        im = Image.fromarray(a).convert("RGBA")
        d = ImageDraw.Draw(im)
        for y in range(h // 3, h - 20, max(60, h // 3)):
            d.line((0, y, w, y), fill=(18, 11, 7, 255), width=3)
        d.rectangle((0, 0, w - 1, h - 1), outline=(*HIERRO, 255), width=9)
        d.rectangle((9, 9, w - 10, h - 10), outline=(*borde, 255), width=3)
        for x in (16, w - 17):
            for y in (16, h - 17):
                d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(168, 156, 140, 255), outline=(*NEGRO, 255), width=2)
        o = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
        ImageDraw.Draw(o).rectangle((30, 38, w + 30, h + 42), fill=(0, 0, 0, 190))
        o = o.filter(ImageFilter.GaussianBlur(13))
        o.alpha_composite(im, (30, 30))
        _C[k] = o
    return _C[k]


def papel(w, h, semilla=3):
    k = ("papel", w, h, semilla)
    if k not in _C:
        r = np.random.default_rng(semilla)
        n = cv2.resize(r.normal(0, 1, (h // 40 + 2, w // 40 + 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
        g = r.normal(0, 1, (h, w)).astype(np.float32)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        b = np.minimum(np.minimum(xx, w - xx), np.minimum(yy, h - yy))
        q = np.clip(b / 70, 0, 1)[..., None]
        a = np.array(PAPEL, np.float32) * (.72 + .28 * q) + (n * 6 + g * 2)[..., None]
        borde = cv2.resize(r.normal(0, 1, (h // 14 + 2, w // 14 + 2)).astype(np.float32), (w, h)) * 5
        al = np.clip((b + borde - 8) * 60, 0, 255)
        im = Image.fromarray(np.dstack([np.clip(a, 0, 255), al]).astype(np.uint8))
        _C[k] = im
    return _C[k]


def lacre(t, color=ROJO, letra=""):
    k = ("lacre", t, color, letra)
    if k not in _C:
        im = Image.new("RGBA", (t * 2, t * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        pts = [(t + math.cos(a) * t * (.86 + .09 * math.sin(a * 5 + 1) + .05 * math.sin(a * 9)),
                t + math.sin(a) * t * (.86 + .09 * math.sin(a * 5 + 1) + .05 * math.sin(a * 9))) for a in np.linspace(0, 6.283, 70)]
        osc = tuple(int(c * .5) for c in color)
        d.polygon(pts, fill=(*color, 255), outline=(*osc, 255))
        d.ellipse((t * .42, t * .42, t * 1.58, t * 1.58), outline=(*osc, 255), width=max(3, t // 14))
        if letra:
            d.text((t, t), letra, font=fu(int(t * .9)), fill=(*CREMA, 255), anchor="mm", stroke_width=3, stroke_fill=(*osc, 255))
        _C[k] = im
    return _C[k]


# ------------------------------------------------------------------------------------------------------------------ piezas
def crece(marcas, n, t, base=.6, paso=1., seg=.35):
    """Cuántos renglones hay ya a la vista (con decimales): los paneles crecen con cada dato y nunca salen vacíos (26-dic, v2)."""
    return sum(su((t - _m(marcas, i, base + i * paso) + .12) / seg) for i in range(n))


def tabla_alto(w, h, hmax, borde=ORO):
    """La tabla de alto hmax recortada a h: se quita madera del centro, el marco queda entero."""
    p, h = tabla(w, hmax, borde), int(h)
    if h >= hmax:
        return p
    arr, ab = (h + 60) // 2, h + 60 - (h + 60) // 2
    o = Image.new("RGBA", (p.width, h + 60), (0, 0, 0, 0))
    o.paste(p.crop((0, 0, p.width, arr)), (0, 0))
    o.paste(p.crop((0, p.height - ab, p.width, p.height)), (0, arr))
    return o


def letrero(linea1, linea2=None, x=.5, y=.86, px=70, color=ORO):
    def fn(t, dur, marcas=None):
        im, a = lienzo(), env(t, dur, .2, .3)
        t1 = texto(linea1, px, color)
        t2 = texto(linea2, int(px * .56)) if linea2 else None
        w = max(t1.width, t2.width if t2 else 0) + 90
        h = int(px * (2.35 if t2 else 1.6)) + 20
        cx, cy = cl(x * W, w / 2 + 40, W - w / 2 - 40), y * H + 40 * (1 - reb(t / .35))
        pon(im, tabla(w, h), cx, cy, a)
        pon(im, t1, cx, cy - (px * .42 if t2 else 0), a * su((t + .06) / .16))
        if t2:
            pon(im, t2, cx, cy + px * .52, a * su((t - .02) / .18))
        return bgra(im)
    return fn


def cifra(valor, aclara, sufijo="", x=.5, y=.5, px=170, cuenta=1.3, color=ORO, desde=0):
    def fn(t, dur, marcas=None):
        im, a = lienzo(), env(t, dur, .18, .3)
        k = 1 - (1 - cl(t / cuenta)) ** 3
        s = f"{int(round(desde + (valor - desde) * k)):,}{sufijo}"
        final = texto(f"{valor:,}{sufijo}", px, color)
        b = texto(aclara, int(px * .3))
        w, h = max(final.width, b.width) + 110, int(px * 1.95) + 30
        cx, cy = cl(x * W, w / 2 + 40, W - w / 2 - 40), y * H
        pon(im, tabla(w, h), cx, cy, a, .9 + .1 * reb(t / .3))
        _C.pop(("t", s, px, color, None, NEGRO), None) if s != f"{valor:,}{sufijo}" else None
        pon(im, texto(s, px, color), cx, cy - px * .26, a, 1 + .06 * math.exp(-((t - cuenta) / .09) ** 2))
        pon(im, b, cx, cy + px * .62, a)
        return bgra(im)
    return fn


def vaciado(cofres, total, segundos, y=.17):
    """cofres = [(nombre, antes_en_miles_de_millones, después)]; una marca por cofre y la última para el total. Franja arriba:
    la grabación (y su «Est. Market Value») se ve entera debajo."""
    def fn(t, dur, marcas=None):
        im, a = lienzo(), env(t, dur, .25, .3)
        kt = su((t - _m(marcas, len(cofres), dur - 1.8)) / .3)
        w, h0 = 1800, 262
        h, arriba = h0 + 74 * kt, y * H - h0 / 2
        cx = W / 2
        pon(im, tabla_alto(w, h, h0 + 74), cx, arriba + h / 2, a)
        d = ImageDraw.Draw(im)
        salio, x0, paso, A = 0., cx - w / 2 + 50, 300, int(255 * a)
        for i, (n, v0, v1) in enumerate(cofres):
            k = su((t - _m(marcas, i, .5 + i * 1.2)) / .85)
            v = v0 + (v1 - v0) * k
            salio += v0 - v
            x = x0 + i * paso
            pz = 30
            while fu(pz).getlength(n) > 255:
                pz -= 1
            pon(im, texto(n, pz, CREMA), x + 132, arriba + 46, a)
            d.rectangle((x, arriba + 78, x + 264, arriba + 142), fill=(14, 9, 6, A), outline=(*HIERRO, A), width=4)
            an = int(256 * v / max(c[1] for c in cofres))
            if an > 3:
                d.rectangle((x + 4, arriba + 82, x + 4 + an, arriba + 138), fill=(*(ORO if k < .02 else (226, 150, 62)), A))
            s = f"{v:.2f} B" if v >= .995 else (f"{v * 1000:.0f} M" if v > .0005 else "EMPTY")
            pon(im, texto(s, 50, (255, 104, 78) if s == "EMPTY" and k > .9 else ORO), x + 132, arriba + 194, a)
        tot = sum(c[1] - c[2] for c in cofres)
        bx, by, bw, bh = x0 + 4 * paso + 40, arriba + 66, 460, 160
        d.line((bx - 34, arriba + 40, bx - 34, arriba + 224), fill=(*HIERRO, A), width=4)
        pon(im, texto("NUMBERED TABS", 32, TURQ), bx + bw / 2, arriba + 40, a)
        d.rectangle((bx, by, bx + bw, by + bh), fill=(14, 9, 6, A), outline=(*TURQ, A), width=5)
        lleno = int((bw - 12) * cl(salio / tot))
        if lleno > 2:
            d.rectangle((bx + 6, by + 6, bx + 6 + lleno, by + bh - 6), fill=(176, 118, 40, A))
        pon(im, texto(f"{min(salio, tot):.2f} B", 88, CREMA), bx + bw / 2, by + bh / 2, a)
        pon(im, texto(f"{total} IN ABOUT {segundos} SECONDS", 48, ORO), cx, arriba + h0 + 22, a * kt, .8 + .2 * reb(kt))
        return bgra(im)
    return fn


def carta(ideas, titulo="THE NOTE", pie="PARAPHRASED FROM PUBLIC REPORTS", x=.70, y=.5):
    """ideas = [texto corto] (una marca cada una); se desenrolla y cada idea se tiñe de tinta. Última línea = `destaca` si empieza con *."""
    def fn(t, dur, marcas=None):
        im, a = lienzo(), env(t, dur, .15, .3)
        w, h = 800, 200 + 118 * len(ideas)
        hh = int(200 + 118 * max(.0, crece(marcas, len(ideas), t, .8, .9, .45)) * 1.)
        entero = papel(w, h)
        p = entero.crop((0, 0, w, hh)).copy()                      # se desenrolla: borde de arriba fijo y el de abajo baja con cada idea
        pb = min(90, hh // 2)
        p.paste(entero.crop((0, h - pb, w, h)), (0, hh - pb))
        lim = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(p)
        d.text((w / 2, 74), titulo, font=fu(54), fill=(*TINTA, 255), anchor="mm")
        d.line((120, 118, w - 120, 118), fill=(*TINTA, 255), width=3)
        for i, s in enumerate(ideas):
            k = cl((t - _m(marcas, i, .8 + i * .9)) / .55)
            if k <= 0:
                continue
            fuerte = s.startswith("*")
            s = s.lstrip("*")
            px = 42
            while fu(px).getlength(s) > w - 130:
                px -= 2
            q = Image.new("RGBA", (w, 80), (0, 0, 0, 0))
            ImageDraw.Draw(q).text((w / 2, 40), s, font=fu(px), fill=(*((150, 26, 16) if fuerte else TINTA), 255), anchor="mm")
            q = q.crop((0, 0, int(w * k), 80))
            lim.alpha_composite(q, (0, 150 + i * 112))
        p.alpha_composite(lim.crop((0, 0, w, hh)))
        ImageDraw.Draw(p).text((w / 2, hh - 42), pie, font=fu(26), fill=(*TINTA, 255), anchor="mm")
        so = Image.new("RGBA", (w + 80, hh + 80), (0, 0, 0, 0))
        ImageDraw.Draw(so).rectangle((46, 52, w + 40, hh + 46), fill=(0, 0, 0, 180))
        so = so.filter(ImageFilter.GaussianBlur(16))
        so.alpha_composite(p, (40, 40))
        pon(im, so, x * W, y * H - h / 2 + hh / 2, a, 1, .8 * math.sin(t * .7))
        return bgra(im)
    return fn


def versiones(izq, der, pistas, y=.5):
    """izq/der = título de cada versión; pistas = [(lado 0|1|2=ambos, texto)], una marca por pista. La viga se inclina con el peso."""
    def fn(t, dur, marcas=None):
        im, a = lienzo(), env(t, dur, .25, .3)
        cx, cy = W / 2, y * H
        peso, col = [0., 0.], [[], []]
        for i, (lado, s) in enumerate(pistas):
            k = su((t - _m(marcas, i, .7 + i * 1.0)) / .4)
            for l in ((0, 1) if lado == 2 else (lado,)):
                peso[l] += k
                col[l].append((s, k, len(col[l])))
        ang = cl((peso[1] - peso[0]) * 2.2, -6, 6)
        viga = Image.new("RGBA", (1240, 64), (0, 0, 0, 0))
        dv = ImageDraw.Draw(viga)
        dv.rounded_rectangle((0, 16, 1239, 48), 12, fill=(150, 112, 58, 255), outline=(*NEGRO, 255), width=5)
        dv.ellipse((590, 2, 650, 62), fill=(*ORO, 255), outline=(*NEGRO, 255), width=5)
        yv = cy - 440
        for l, (tit, c) in enumerate(((izq, TURQ), (der, (255, 128, 92)))):
            s = -1 if l == 0 else 1
            px, py = cx + s * 440, yv + s * math.sin(math.radians(ang)) * 540
            d = ImageDraw.Draw(im)
            for q in (-150, 150):
                d.line((cx + s * 520, py, px + q * 1.8, py + 130), fill=(*NEGRO, int(255 * a)), width=15)
                d.line((cx + s * 520, py, px + q * 1.8, py + 130), fill=(*ORO, int(255 * a)), width=7)
            hq = 150 + 104 * max(.0, sum(su((k - .0) / .6) for _, k, _ in col[l]))
            hm = 170 + 104 * max(1, sum(1 for q in pistas if q[0] in (l, 2)))
            pon(im, tabla_alto(760, min(hq + 20, hm), hm, c), px, py + 130 + min(hq + 20, hm) / 2, a)
            pon(im, texto(tit, 56, c), px, py + 130 + 72, a)
            for tx, k, j in col[l]:
                pz = 37
                while fu(pz).getlength(tx) > 610:
                    pz -= 1
                yy = py + 130 + 178 + j * 104 - 60 * (1 - reb(k))
                q = papel(680, 84, 11 + j).copy()
                ImageDraw.Draw(q).text((340, 42), tx, font=fu(pz), fill=(*TINTA, 255), anchor="mm")
                pon(im, q, px, yy, a * k, 1, (j % 2 * 2 - 1) * 1.1)
        pon(im, viga, cx, yv, a, 1, -ang)
        return bgra(im)
    return fn


def recompensa(base, escalones, y=.80, moneda=4.2):
    """base = (rótulo, valor) del equipo prestado: 1 moneda; escalones = [(veces, «8 M»)…], una marca cada uno; última marca = 0 devueltos.
    Una moneda = un equipo: las torres van a escala real y la de x100 se sale del marco."""
    def fn(t, dur, marcas=None):
        im, a = lienzo(), env(t, dur, .25, .3)
        A, n = int(255 * a), len(escalones)
        v = crece(marcas, n, t)
        anchos = [430] + [330] * n
        w = int(430 + 330 * v)
        cx, h = W / 2, 270
        cy = y * H
        im_t = tabla(430 + 330 * n, h)
        izq, der = (w + 60) // 2, w + 60 - (w + 60) // 2          # el marco se abre a lo ancho
        t2 = Image.new("RGBA", (w + 60, im_t.height), (0, 0, 0, 0))
        t2.paste(im_t.crop((0, 0, izq, im_t.height)), (0, 0))
        t2.paste(im_t.crop((im_t.width - der, 0, im_t.width, im_t.height)), (izq, 0))
        pon(im, t2, cx, cy, a)
        d, piso, x = ImageDraw.Draw(im), cy + 34, cx - w / 2
        for i, (veces, mul, plata) in enumerate([(1, base[0], base[1])] + [(m, f"×{m}", p) for m, p in escalones]):
            t0 = -1 if i == 0 else _m(marcas, i - 1, .6 + i - 1)
            k = cl((t - t0) / (.45 if veces < 50 else .9))
            xc = x + anchos[i] / 2
            x += anchos[i]
            if k <= 0:
                continue
            alto = max(6, veces * moneda * (1 - (1 - k) ** 3))
            paso = max(moneda, 4.2)
            m = max(1, int(round(alto / paso)))
            for q in range(m):
                yq, ult = piso - q * paso, q == m - 1
                d.ellipse((xc - 74, yq - 20, xc + 74, yq + 20), fill=(*(ORO if ult else (206, 150, 58)), A), outline=(112, 70, 22, A) if (q % 3 == 0 or ult) else None, width=2)
            pon(im, texto(mul, 40 if i == 0 else 66, CREMA if i == 0 else ORO), xc, piso - m * paso - (42 if i == 0 else 60), a * su(k * 3))
            pon(im, texto(plata, 40), xc, cy + 88, a * su(k * 3))
        t0 = _m(marcas, n, dur - 1.5)
        if t >= t0:
            k = cl((t - t0) / .3)
            pon(im, tabla(1080, 200, ROJO), cx - 190, H * .40, a * su(k * 2), 1.5 - .5 * reb(k))
            pon(im, texto("SETS RETURNED: 0", 92, (255, 128, 98)), cx - 190, H * .40, a * su(k * 2), 1.5 - .5 * reb(k))
        return bgra(im)
    return fn


def reglas(items, titulo, x=.27, y=.5):
    def fn(t, dur, marcas=None):
        im, a = lienzo(), env(t, dur, .25, .3)
        h = 170 + 120 * len(items)
        y0 = y * H - h / 2
        hv = 138 + (h - 138) / len(items) * crece(marcas, len(items), t)
        pon(im, tabla_alto(840, hv, h), x * W, y0 + hv / 2, a)
        pon(im, texto(titulo, 50, ORO), x * W, y0 + 72, a)
        for i, s in enumerate(items):
            k = cl((t - _m(marcas, i, .6 + i)) / .3)
            pon(im, lacre(42, letra=str(i + 1)), x * W - 345, y0 + 180 + i * 116, a * su(k * 2), 1.7 - .7 * reb(k))
            pz = 44
            while fu(pz).getlength(s) > 600:
                pz -= 1
            pon(im, texto(s, pz), x * W - 285, y0 + 180 + i * 116, a * su((k - .3) * 2), izq=True)
        return bgra(im)
    return fn


def boton(lema="True stories. Total losses.", y=.80):
    def fn(t, dur, marcas=None):
        im, a = lienzo(), env(t, dur, .25, .35)
        p = 1 - .06 * math.exp(-((t - _m(marcas, 0, 1.0)) / .1) ** 2)
        pon(im, tabla(820, 210, ROJO), W / 2, y * H, a, p)
        pon(im, texto("SUBSCRIBE", 92, CREMA), W / 2, y * H - 32, a, p)
        pon(im, texto(lema, 34, ORO), W / 2, y * H + 54, a, p)
        return bgra(im)
    return fn


if __name__ == "__main__":       # hoja de revisión: python nucleo/mg_fls.py <fondo.jpg|-> <salida.jpg>
    import sys
    pz = [(letrero("SEPTEMBER 2020", "Fricks · newbie-friendly guild"), 1.5, 4, []),
          (cifra(1000000000, "SILVER · THE GUILD MASTER'S COUNT", "+"), 2.5, 4, []),
          (vaciado([("PIPE HITTERZZZ", 3.62, .33), ("ZVZ ARMOUR", 1.11, 0), ("ZVZ WEAPONS", 1.51, 0), ("REFINED MATERIALS", 3.49, .12)], "OVER 9 BILLION", 65), 5.6, 6.2, [.4, 1.4, 2.2, 3, 4.6]),
          (carta(["I enjoyed this guild", "Robbing it was always the plan", "Your alliance has enemies", "*“many rats in the alliance”", "Please remove my permissions"]), 5.5, 7, [.8, 1.7, 2.6, 3.4, 4.3]),
          (versiones("THE PATIENT SPY", "THE SORE LOSER", [(0, "Won the officer vote"), (0, "Said it was the plan"), (1, "Lost a war mammoth"), (1, "Shut out of big fights"), (1, "Quit for five days")]), 6, 7, [.5, 1.2, 2.2, 3.2, 4.2]),
          (recompensa(("ONE SET", "2 M"), [(4, "8 M"), (10, "20 M"), (100, "200 M")]), 5.5, 7, [.6, 1.6, 2.6, 4.2]),
          (reglas(["Take a set", "Use it", "Bring it back"], "THE HONOR CHEST"), 4, 5, [.6, 1.4, 2.2]), (boton(), 1.5, 4, [])]
    f = Image.open(sys.argv[1]).convert("RGBA").resize((W, H)) if sys.argv[1] != "-" else Image.new("RGBA", (W, H), (120, 110, 90, 255))
    o = Image.new("RGB", (W, H * 2))
    for i, (fn, t, dur, m) in enumerate(pz):
        q = f.copy()
        q.alpha_composite(Image.fromarray(cv2.cvtColor(fn(t, dur, m), cv2.COLOR_BGRA2RGBA)))
        o.paste(q.convert("RGB").resize((W // 2, H // 2), Image.LANCZOS), (i % 2 * W // 2, i // 2 * H // 2))
    o.save(sys.argv[2], quality=88)
