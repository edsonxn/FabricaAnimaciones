# -*- coding: utf-8 -*-
"""Kit Pip-Boy, 3.ª parte (28-dic-2026, `fo_malvados_15`): ocho animaciones nuevas (§R48) con el acabado de `mg_fo.py`.
  recibo(cab, cuerpo, renglones, foto, sello)   hoja de papel de verdad (máquina de escribir, foto con clip) que se levanta de la
                                                caja, se endereza y va cobrando renglón por renglón; al final cae el sello
  identidad(nombre, campos, real, sub)          credencial cuyos datos se caen uno por uno: cada marca tacha un dato y enseña la verdad
  cerebro(frascos)                              holograma de un cerebro que se escanea; le sacan un pedazo que viaja a un frasco
  lata(marca, producto, ingredientes)           lata de conserva que GIRA hasta el reverso y va completando su lista de ingredientes
  ventilacion(mapa, rotulos)                    el gas recorre el plano REAL de una base (cuarto por cuarto) desde la ventilación
  correos(lista, remate)                        bandeja de entrada que se llena; cada mensaje empuja al anterior
  voces(trozos)                                 una frase dicha por varias voces a la vez: cada trozo con su letra, su color y su onda
  sobreviven(titulo, n, quedan, remate)         rejilla llena que se apaga cuadrito a cuadrito hasta los que quedan
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import mg_fo as F
from mg_fo import APAGADO_LEE, BLANCO, OSCURO, ROJO, VERDE, VERDE_T, _ancho, _cabecera, _crt, _eo, _foto, _marca_t, _sello, _txt, ajustar, caja, fuente
from mg_fo_secretos import _barrido, _panel

_TW = {}
AMBAR = (255, 196, 84)


def _tw(tam, neg=True):
    k = (tam, neg)
    if k not in _TW:
        _TW[k] = ImageFont.truetype("C:/Windows/Fonts/" + ("courbd.ttf" if neg else "cour.ttf"), tam)
    return _TW[k]


def _suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def _ruido(w, h, celda, semilla, octavas=3):
    rng = np.random.default_rng(semilla)
    out = np.zeros((h, w), np.float32)
    amp = 1.0
    for _ in range(octavas):
        a = rng.random((max(2, int(h / celda) + 2), max(2, int(w / celda) + 2))).astype(np.float32)
        out += amp * np.array(Image.fromarray(a).resize((w, h), Image.BICUBIC))
        amp *= .5
        celda = max(2, celda / 2)
    return (out - out.min()) / (np.ptp(out) + 1e-6)


def _papel_viejo(w, h, semilla=3):
    g, f = _ruido(w, h, 190, semilla), _ruido(w, h, 9, semilla + 1, 2)
    base = np.empty((h, w, 4), np.float32)
    base[..., :3] = np.array((229, 211, 170), np.float32) * (0.86 + .16 * g[..., None]) + (f[..., None] - .5) * 12
    yy, xx = np.mgrid[0:h, 0:w]
    borde = np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)).astype(np.float32)
    base[..., :3] *= (0.72 + .28 * np.clip((borde + 26 * g) / 60, 0, 1))[..., None]
    roto = 5 * _ruido(w, h, 26, semilla + 2)
    base[..., 3] = 255 * np.clip(borde - roto + 1, 0, 1)
    for px in (w // 3, 2 * w // 3):                                      # dobleces de haber estado guardado
        base[:, px:px + 2, :3] *= .84
        base[:, px + 2:px + 5, :3] *= 1.05
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGBA")


def _persp(im, quad, W, H):
    """Lleva `im` al cuadrilátero `quad` (SI, SD, ID, II) dentro de un lienzo W×H."""
    w, h = im.size
    A, b = [], []
    for (x, y), (u, v) in zip(quad, [(0, 0), (w, 0), (w, h), (0, h)]):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        b += [u, v]
    c = np.linalg.solve(np.array(A, float), np.array(b, float))
    return im.transform((W, H), Image.PERSPECTIVE, c, Image.BICUBIC)


# ------------------------------------------------------------------ 1 · recibo
def recibo(cab, cuerpo, renglones, foto=None, cara=(.5, .3, 1.5), sello="PAGADO", firma=None, w=1240, h=760):
    """Marcas: 0..n-1 = cada renglón (concepto, cifra) se teclea y la cifra se subraya en rojo; n = cae el sello."""
    base = _papel_viejo(w, h)
    d0 = ImageDraw.Draw(base)
    TINTA = (44, 32, 26)
    xt = 350 if foto else 70
    d0.text((xt, 58), cab, font=_tw(54), fill=TINTA + (255,), anchor="lt")
    d0.line([(xt, 124), (w - 60, 124)], fill=TINTA + (200,), width=4)
    d0.line([(xt, 132), (w - 60, 132)], fill=TINTA + (150,), width=2)
    for i, ln in enumerate(cuerpo):
        d0.text((xt, 156 + i * 54), ln, font=_tw(41), fill=TINTA + (255,), anchor="lt")
    if firma:
        d0.text((70, h - 62), firma, font=ImageFont.truetype("C:/Windows/Fonts/segoescb.ttf", 34), fill=(60, 40, 90, 255), anchor="lm")
    if foto:
        f = _foto(foto, 226, 262, cara)
        m = Image.new("RGBA", (250, 318), (236, 232, 222, 255))
        m.paste(f, (12, 12))
        som = Image.new("RGBA", (330, 400), (0, 0, 0, 0))
        ImageDraw.Draw(som).rectangle((34, 38, 292, 362), fill=(0, 0, 0, 120))
        som = som.filter(ImageFilter.GaussianBlur(9))
        som.alpha_composite(m, (36, 34))
        som = som.rotate(4, resample=Image.BICUBIC)
        base.alpha_composite(som, (4, 18))
        for k, c in ((0, (70, 74, 80)), (2, (190, 196, 204))):            # clip metálico
            d0.rounded_rectangle((158 + k, 6 + k, 186 + k, 112 + k), 14, outline=c + (255,), width=5)
            d0.rounded_rectangle((164 + k, 28 + k, 180 + k, 98 + k), 8, outline=c + (255,), width=4)
    n = len(renglones)
    y0 = h - 318 + (0 if n == 2 else -40)
    W, H = w + 260, h + 260

    def fn(dt, dur, marcas):
        pap = base.copy()
        d = ImageDraw.Draw(pap)
        for i, (con, cif) in enumerate(renglones):
            t = _marca_t(marcas, i, 1.4 + i * 1.6)
            if dt < t:
                continue
            y = y0 + i * 92
            k = (dt - t)
            pts = con + " " + "." * 60
            fcon = _tw(44)
            corte = int(k * 60)
            tot = pts
            lim = w - 70 - _ancho(cif, _tw(66)) - 30
            while _ancho(tot, fcon) > lim - 70:
                tot = tot[:-1]
            d.text((70, y), tot[:corte], font=fcon, fill=TINTA + (255,), anchor="lm")
            if k > .28:
                q = _eo((k - .28) / .22)
                d.text((w - 70, y - 2 - int(16 * (1 - q))), cif, font=_tw(66), fill=(150, 22, 18, int(255 * q)), anchor="rm")
                if k > .5:
                    r = _eo((k - .5) / .3)
                    xa = w - 74 - _ancho(cif, _tw(66))
                    d.line([(xa, y + 34), (xa + (w - 66 - xa) * r, y + 30)], fill=(178, 30, 24, 255), width=6)
        ts = _marca_t(marcas, n, dur * .8)
        if sello and dt >= ts:
            _sello(pap, sello, w * .73, h - 92, (dt - ts) / .9, color=(176, 26, 22), tam=96, giro=-7)
        u = _suave(dt / .75)
        osc = math.sin(dt * .9) * 6
        incl = 1 - u
        cx, cy = W / 2, H / 2 + 240 * incl ** 1.4
        esc = .72 + .28 * u + .018 * max(0.0, dt - .75)
        hw, hh = w / 2 * esc, h / 2 * esc
        ab = .26 + .74 * u                                                # se levanta de estar acostada
        fuga = .20 * incl + .012
        quad = [(cx - hw * (1 - fuga) + osc, cy - hh * ab), (cx + hw * (1 - fuga) + osc, cy - hh * ab + 6),
                (cx + hw * (1 + fuga * .4), cy + hh * ab), (cx - hw * (1 + fuga * .4), cy + hh * ab - 4)]
        hoja = _persp(pap, quad, W, H)
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        so = Image.new("RGBA", (W // 4, H // 4), (0, 0, 0, 0))
        so.putalpha(hoja.getchannel("A").resize((W // 4, H // 4)).point(lambda v: int(v * .62)).filter(ImageFilter.GaussianBlur(6)))
        im.alpha_composite(so.resize((W, H), Image.BILINEAR), (0, 22) if u > .9 else (0, 40))
        im.alpha_composite(hoja)
        q = min(1.0, dt / .18) * min(1.0, max(0.0, (dur - dt) / .25))
        return F._bgra(im, q)
    return fn


# ------------------------------------------------------------------ 2 · identidad
def _glitch(im, k, semilla):
    """Desgarra la imagen en franjas; k 1 → 0 mientras se compone."""
    if k <= 0:
        return im
    a = np.array(im)
    rng = np.random.default_rng(semilla)
    h = a.shape[0]
    y = 0
    while y < h:
        g = int(rng.integers(6, 34))
        a[y:y + g] = np.roll(a[y:y + g], int(rng.normal(0, 70 * k)), axis=1)
        y += g
    return Image.fromarray(a)


def identidad(nombre, campos, foto, real, sub="", cab="REGISTRO PRESIDENCIAL · ENCLAVE", cara=None, cara_real=None, sello="ES UNA MÁQUINA", w=1480, h=640):
    """`campos` = [(rótulo, mentira, verdad)]. Marca 0 = la foto se rompe y sale la verdadera; 1..n = se cae cada dato."""
    fc = fuente("b", 30, "Bold Condensed")
    A = _foto(foto, 440, 440, cara, verde=.55) if foto else None
    B = _foto(real, 440, 440, cara_real, verde=.15)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.94)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 24, M + w - 24
        _cabecera(d, x0, M + 22, x1, cab, fc, 255, _eo(dt / .45))
        t0 = _marca_t(marcas, 0, dur * .35)
        fx, fy = M + 36, M + 72
        if dt < t0:
            if A:
                im.alpha_composite(_glitch(A, max(0.0, 1 - dt / .4), 5), (fx, fy))
            else:
                r = 60 + 6 * math.sin(dt * 5)
                for j in range(5):
                    q = (dt * .55 + j / 5) % 1
                    d.ellipse((fx + 220 - 200 * q, fy + 220 - 200 * q, fx + 220 + 200 * q, fy + 220 + 200 * q), outline=VERDE + (int(210 * (1 - q)),), width=5)
                d.ellipse((fx + 220 - r, fy + 220 - r, fx + 220 + r, fy + 220 + r), fill=VERDE + (255,))
                d.text((fx + 220, fy + 220), "VOZ", font=fuente("b", 52, "Bold Condensed"), fill=OSCURO + (255,), anchor="mm")
        else:
            im.alpha_composite(_glitch(B, max(0.0, 1 - (dt - t0) / .45), int(dt * 24)), (fx, fy))
        _barrido(im, dt, fx, fy, 440, 440)
        d.rectangle((fx - 4, fy - 4, fx + 444, fy + 444), outline=(ROJO if dt >= t0 else VERDE) + (255,), width=5)
        if sub:
            _txt(d, (fx + 220, fy + 484), sub, ajustar(sub, "b", 38, 440), VERDE_T, "mm", 255 * _eo((dt - .3) / .3))
        xr = fx + 500
        ft = ajustar(nombre, "b", 66, x1 - xr - 10, peso="Bold Condensed")
        _txt(d, (xr, M + 112), nombre[:int(max(0, dt - .25) * 34)], ft, VERDE, "lm")
        n = len(campos)
        paso = 330 / max(1, n)
        for i, (rot, men, ver) in enumerate(campos):
            y = M + 208 + i * paso
            a = 255 * _eo((dt - .5 - .14 * i) / .3)
            t = _marca_t(marcas, i + 1, dur * (.5 + .15 * i))
            _txt(d, (xr, y - 6), rot, fuente("b", 40), VERDE_T, "lm", a)
            fv = ajustar(men, "b", 68, 330, peso="SemiBold Condensed")
            _txt(d, (xr + 190, y - 6), men, fv, VERDE if dt < t else APAGADO_LEE, "lm", a)
            if dt >= t:
                k = _eo((dt - t) / .28)
                an = _ancho(men, fv)
                d.line([(xr + 184, y - 2), (xr + 184 + (an + 12) * k, y - 6)], fill=ROJO + (255,), width=9)
                if k > .6:
                    fb = ajustar(ver, "b", 62, x1 - (xr + 540), peso="Bold Condensed")
                    _txt(d, (xr + 540, y - 6), ver, fb, ROJO, "lm", 255 * _eo((dt - t - .16) / .2))
            d.line([(xr, y + paso * .42), (x1 - 8, y + paso * .42)], fill=VERDE + (70,), width=2)
        ts = _marca_t(marcas, n + 1, dur * .9)
        if sello and dt >= ts:
            _sello(im, sello, xr + 430, M + h - 66, (dt - ts) / .9, tam=66, giro=-4)
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ 3 · cerebro
def _turing(w, h, semilla=11, vueltas=26):
    """Laberinto de surcos (activador-inhibidor por desenfoques): los pliegues del cerebro."""
    from scipy.ndimage import gaussian_filter as gf
    a = np.random.default_rng(semilla).random((h, w)).astype(np.float32)
    for _ in range(vueltas):
        a = np.clip(.5 + (gf(a, 3.4) - gf(a, 6.2)) * 26, 0, 1).astype(np.float32)
    return gf(a, 1.3)


def _cerebro(w=640, h=520):
    """Cerebro de perfil: silueta (lóbulos + cerebelo + tallo), surcos y volumen. Devuelve (relieve 0-1, máscara, luz)."""
    S = 2
    m = Image.new("L", (w * S, h * S), 0)
    d = ImageDraw.Draw(m)
    E = lambda x0, y0, x1, y1: d.ellipse([v * S for v in (x0, y0, x1, y1)], fill=255)
    E(40, 70, 400, 350); E(170, 40, 540, 330); E(300, 90, 604, 370); E(140, 210, 440, 400)
    ce = Image.new("L", m.size, 0)
    dc = ImageDraw.Draw(ce)
    dc.ellipse([v * S for v in (392, 318, 572, 444)], fill=255)
    dc.polygon([(v[0] * S, v[1] * S) for v in ((352, 360), (416, 352), (432, 500), (384, 506))], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(9 * S)).point(lambda v: 255 if v > 128 else 0).resize((w, h), Image.LANCZOS)
    ce = ce.filter(ImageFilter.GaussianBlur(4 * S)).point(lambda v: 255 if v > 128 else 0).resize((w, h), Image.LANCZOS)
    M, C = np.array(m, np.float32) / 255, np.array(ce, np.float32) / 255
    t = _turing(w, h)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    foli = .5 + .5 * np.sin((yy - 380 + .0022 * (xx - 480) ** 2) * .62)   # hojas del cerebelo
    rel = np.where(M > .5, t, foli)
    cis = np.abs(yy - (268 + 62 * np.sin((xx - 130) / 150))) < 5           # cisura lateral
    rel = np.where(cis & (xx > 130) & (xx < 420) & (M > .5), 0, rel)
    T = np.maximum(M, C)
    vol = np.array(Image.fromarray((T * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(46)), np.float32) / 255
    gy, gx = np.gradient(np.array(Image.fromarray((rel * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)), np.float32) / 255)
    luz = np.clip(.30 + 4.2 * (-gx * .6 - gy * .8) + 1.0 * (vol - .45) - .0011 * (yy - 210), .10, 1.3)
    return rel, T, luz


def cerebro(rotulo="TÚ", frascos=("CLIENTE 1", "CLIENTE 2", "TÚ"), cab="ESCÁNER CEREBRAL", quita="FALTA UN PEDAZO", estante="TROFEOS DE TOBAR", w=1500, h=680):
    """Marcas: 0 = el bisturí marca el pedazo y sale · 1 = llega al frasco (el estante se enciende)."""
    rel, T, luz = _cerebro()
    hh, ww = T.shape
    yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
    ang = np.arctan2(yy - 150, xx - 420)
    ped = (((xx - 420) / 92) ** 2 + ((yy - 150) / 74) ** 2 + .16 * np.sin(ang * 5) + .08 * np.sin(ang * 9 + 1) < 1) & (T > .5)
    rgb = np.zeros((hh, ww, 4), np.float32)
    col = np.array((58, 255, 92), np.float32)
    k = (.20 + .80 * rel) * luz
    rgb[..., :3] = col * np.clip(k, 0, 1)[..., None] + 255 * np.clip(k - .92, 0, .6)[..., None]
    rgb[..., 3] = 255 * T
    TODO = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGBA")
    hue = rgb.copy()
    hue[ped, :3] = hue[ped, :3] * .10 + np.array((60, 8, 4))
    HUECO = Image.fromarray(np.clip(hue, 0, 255).astype(np.uint8), "RGBA")
    pz = rgb.copy()
    pz[..., 3] *= ped
    bx = (320, 66, 520, 236)
    PIEZA = Image.fromarray(np.clip(pz, 0, 255).astype(np.uint8), "RGBA").crop(bx)
    lin = Image.fromarray((ped * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    ANILLO = np.array(lin.filter(ImageFilter.MaxFilter(9)), np.float32) - np.array(lin.filter(ImageFilter.MinFilter(5)), np.float32)
    ANG = (ang + math.pi) / (2 * math.pi)
    fc = fuente("b", 30, "Bold Condensed")

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.95)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 24, M + w - 24
        _cabecera(d, x0, M + 22, x1, cab, fc, 255, _eo(dt / .45))
        t0, t1 = _marca_t(marcas, 0, dur * .35), _marca_t(marcas, 1, dur * .7)
        ox, oy = M + 40, M + 74
        ts = t0 + .55                                                       # termina el corte y sale
        cb = (HUECO if dt >= ts else TODO)
        rev = _suave((dt - .2) / 1.0)
        yb = int(hh * rev)
        if yb > 4:
            im.alpha_composite(cb.crop((0, 0, ww, yb)), (ox, oy))
        if rev < 1:
            d.line([(ox, oy + yb), (ox + ww, oy + yb)], fill=(200, 255, 205, 255), width=4)
        else:
            _barrido(im, dt, ox, oy, ww, hh, 150)
        if t0 <= dt:                                                        # trazo del bisturí
            av = _eo((dt - t0) / .55)
            r = np.zeros((hh, ww, 4), np.uint8)
            r[..., :3] = (255, 110, 80)
            r[..., 3] = np.clip(ANILLO, 0, 255) * (ANG <= av)
            im.alpha_composite(Image.fromarray(r), (ox, oy))
        # estante
        ex, ey = M + 770, M + 500
        ae = _eo((dt - .5) / .4)
        _txt(d, (ex, M + 112), estante, ajustar(estante, "b", 48, 640, peso="Bold Condensed"), VERDE, "lm", 255 * ae)
        n = len(frascos)
        fw = 190
        cx = [ex + 100 + i * 230 for i in range(n)]
        d.rectangle((ex - 8, ey, ex + 676, ey + 14), fill=VERDE + (int(255 * ae),))
        for i, nm in enumerate(frascos):
            a = int(255 * _eo((dt - .5 - .15 * i) / .3))
            X0, X1, Y0, Y1 = cx[i] - fw / 2, cx[i] + fw / 2, ey - 250, ey - 4
            lleno = i < n - 1 or dt >= t1
            d.rounded_rectangle((X0, Y0, X1, Y1), 26, fill=(10, 58, 24, int(a * .8)))
            if lleno:
                yl = Y0 + 46 + 3 * math.sin(dt * 2.4 + i)
                d.rounded_rectangle((X0 + 8, yl, X1 - 8, Y1 - 8), 20, fill=(24, 122, 52, int(a * .85)))
            if i < n - 1:
                q = PIEZA.resize((132, 112), Image.LANCZOS).rotate(28 - 71 * i, expand=True, resample=Image.BICUBIC)
                if a > 200:
                    im.alpha_composite(q, (int(cx[i] - q.width / 2), int(ey - 128 - q.height / 2 + 5 * math.sin(dt * 1.8 + i * 2))))
            d.rounded_rectangle((X0, Y0, X1, Y1), 26, outline=VERDE + (a,), width=5)
            d.rounded_rectangle((X0 + 16, Y0 - 30, X1 - 16, Y0 + 6), 8, fill=VERDE + (a,))
            d.line([(X0 + 20, Y0 + 34), (X0 + 20, Y1 - 40)], fill=(210, 255, 214, int(a * .7)), width=6)
            _txt(d, (cx[i], ey + 50), nm, ajustar(nm, "b", 40, 214, peso="Bold Condensed"), (ROJO if i == n - 1 and lleno else VERDE_T), "mm", a)
        if dt >= ts:                                                        # el pedazo viaja
            u = _suave((dt - ts) / max(.5, t1 - ts))
            ax, ay = ox + 420, oy + 150
            bxx, byy = cx[-1], ey - 128
            px, py = ax + (bxx - ax) * u, ay + (byy - ay) * u - 150 * math.sin(math.pi * u)
            if u >= 1:
                py += 5 * math.sin(dt * 1.8)
            esc = 1.12 - .44 * u
            q = PIEZA.resize((int(PIEZA.width * esc), int(PIEZA.height * esc)), Image.LANCZOS).rotate(-150 * u, expand=True, resample=Image.BICUBIC)
            im.alpha_composite(q, (int(px - q.width / 2), int(py - q.height / 2)))
            _txt(d, (ox + 300, M + h - 40), quita, ajustar(quita, "b", 46, 560, peso="Bold Condensed"), ROJO, "mm", 255 * _eo((dt - ts) / .3))
        else:
            _txt(d, (ox + 300, M + h - 40), rotulo, fuente("b", 46, "Bold Condensed"), VERDE, "mm", 255 * _eo((dt - .8) / .3))
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ 4 · lata
def lata(marca, producto, ingredientes, cab_ing="INGREDIENTES", nota=None, H=940, R=330):
    """Lata que gira del frente al reverso. `ingredientes` = [(texto, tachado)]. Marca 0 = empieza a girar; 1..n = cada ingrediente."""
    LW, LH = 2200, 640                                                    # etiqueta desenrollada (una vuelta)
    CREMA, TINTO, NEG = (240, 226, 188), (168, 34, 26), (40, 28, 22)
    lab = Image.new("RGB", (LW, LH), CREMA)
    d0 = ImageDraw.Draw(lab)
    for y0, y1 in ((0, 92), (LH - 92, LH)):
        d0.rectangle((0, y0, LW, y1), fill=TINTO)
    d0.rectangle((0, 104, LW, 112), fill=TINTO); d0.rectangle((0, LH - 112, LW, LH - 104), fill=TINTO)
    fx = LW * .25
    fb = lambda t, p="Bold Condensed": fuente("b", t, p)
    d0.text((fx, 176), marca, font=ajustar(marca, "b", 78, 560, peso="Bold Condensed"), fill=NEG, anchor="mm")
    d0.ellipse((fx - 250, 236, fx + 250, 436), fill=TINTO)
    d0.text((fx, 336), producto, font=ajustar(producto, "b", 130, 440, peso="Bold Condensed"), fill=CREMA, anchor="mm")
    d0.text((fx, 480), "100 % DE LA COMMONWEALTH", font=fb(44), fill=NEG, anchor="mm")
    bx = LW * .75
    d0.rectangle((bx - 268, 126, bx + 268, LH - 126), fill=(252, 246, 226), outline=NEG, width=6)
    d0.text((bx, 170), cab_ing, font=fb(66), fill=NEG, anchor="mm")
    d0.rectangle((bx - 248, 206, bx + 248, 214), fill=NEG)
    suc = _ruido(LW, LH, 120, 8)[..., None]
    a0 = np.array(lab, np.float32) * (.82 + .2 * suc)
    base = Image.fromarray(np.clip(a0, 0, 255).astype(np.uint8))
    M = 60
    W = 2 * R + 2 * M
    top, bot = 120, H - 120
    he = 56                                                               # semieje vertical de las tapas
    X = np.arange(W) - W / 2 + .5
    dentro = np.abs(X) < R
    th = np.arcsin(np.clip(X / R, -1, 1))
    curva = he * np.sqrt(np.clip(1 - (X / R) ** 2, 0, 1))
    luz = np.clip(.30 + .72 * np.maximum(np.cos(th + .5), 0) ** 1.1 * (np.cos(th + .5) > 0), .16, 1.0)
    luz = np.nan_to_num(luz, nan=.16) + .30 * np.exp(-((th + .62) / .10) ** 2)
    yy = np.arange(H)[:, None]
    v = (yy - top - curva[None]) / (bot - top)                            # cada columna baja siguiendo la elipse

    def fn(dt, dur, marcas):
        L = base.copy()
        d = ImageDraw.Draw(L)
        n = len(ingredientes)
        for i, (tx, tach) in enumerate(ingredientes):
            t = _marca_t(marcas, i + 1, dur * (.45 + .16 * i))
            if dt < t:
                continue
            y = 268 + i * 82
            k = dt - t
            f = ajustar(tx, "b", 68, 470, peso="Bold Condensed")
            d.text((bx - 240, y), tx[:int(k * 26) + 1], font=f, fill=NEG if i == 0 else TINTO, anchor="lm")
            if tach is not None and dt >= _marca_t(marcas, tach, 1e9):
                q = _eo((dt - _marca_t(marcas, tach, 1e9)) / .3)
                d.line([(bx - 250, y + 4), (bx - 250 + (_ancho(tx, f) + 20) * q, y - 4)], fill=(200, 20, 14), width=11)
        t0 = _marca_t(marcas, 0, dur * .3)
        rot = .25 - .035 * _suave(1 - dt / 1.2) + .5 * _suave((dt - t0) / 1.15) + .012 * math.sin(dt * 1.3)
        T = np.asarray(L, np.float32)
        u = ((rot + th / (2 * math.pi)) % 1.0) * LW
        ui = np.clip(u.astype(int), 0, LW - 1)
        vi = np.clip((v * LH).astype(int), 0, LH - 1)
        img = np.zeros((H, W, 4), np.float32)
        ok = (v >= 0) & (v <= 1) & dentro[None]
        cuerpo = T[vi, ui[None].repeat(H, 0)] * luz[None, :, None]
        img[..., :3] = cuerpo
        img[..., 3] = 255 * ok
        for y_, g in ((0.0, 1), (1.0, 1)):                                # rebordes de metal
            b = (np.abs(v - y_) < .022) & dentro[None]
            img[b, :3] = (np.array((206, 204, 196), np.float32) * (luz[None, :, None] * 1.05 + .1)).repeat(H, 0)[b]
            img[b, 3] = 255
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGBA")
        dl = ImageDraw.Draw(im)
        cx = W / 2
        for q, c in ((1.0, (150, 148, 142)), (.95, (214, 212, 204)), (.86, (150, 148, 142)), (.84, (188, 186, 180)), (.52, (160, 158, 152)), (.505, (196, 194, 188))):
            dl.ellipse((cx - R * q, top - he * q, cx + R * q, top + he * q), fill=c + (255,))
        lienzo = Image.new("RGBA", (W + 120, H + 60), (0, 0, 0, 0))
        so = Image.new("RGBA", lienzo.size, (0, 0, 0, 0))
        ImageDraw.Draw(so).ellipse((90, bot - 6, W + 60, bot + 112), fill=(0, 0, 0, 170))
        lienzo.alpha_composite(so.filter(ImageFilter.GaussianBlur(16)))
        cae = 1 - _eo(dt / .45)
        reb = -26 * math.sin(math.pi * min(1, max(0, (dt - .38) / .22))) * (dt > .38)
        lienzo.alpha_composite(im, (60, max(0, int(20 - 0 * cae + reb))))
        if cae > 0:
            c2 = Image.new("RGBA", lienzo.size, (0, 0, 0, 0))
            c2.paste(lienzo.crop((0, int(500 * cae), lienzo.width, lienzo.height)), (0, 0))
            lienzo = c2
        return F._bgra(lienzo, min(1.0, dt / .15) * min(1.0, max(0.0, (dur - dt) / .25)))
    return fn


# ------------------------------------------------------------------ 5 · ventilación
def ventilacion(mapa, origen=(.5, .5), cab="PLATAFORMA DEL ENCLAVE · VENTILACIÓN", estados=("SELLADA", "FEV CURLING-13 EN EL AIRE"), rotulos=(), tarda=6.0, w=1560, h=760):
    """El plano real de la base; en la marca 0 el veneno sale de `origen` y llena cuarto por cuarto. `rotulos` = [(x, y, texto)] que
    se encienden en rojo cuando el gas llega a ese punto."""
    m0 = Image.open(mapa).convert("RGB")
    esc = min((w - 40) / m0.width, (h - 150) / m0.height)
    m0 = m0.resize((int(m0.width * esc), int(m0.height * esc)), Image.LANCZOS)
    a = np.asarray(m0, np.float32)
    H, W = a.shape[:2]
    piso = np.array(Image.fromarray(((a.max(2) > 26) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dist = np.hypot((xx - origen[0] * W), (yy - origen[1] * H) * 1.7) / (W * .62)
    n1, n2 = _ruido(W, H, 90, 4), _ruido(W * 2, H, 60, 9)
    llega = dist + .38 * (n1 - .5)
    llega = (llega - llega.min()) / max(1e-6, np.percentile(llega[piso > .5], 99.5) - llega.min())
    base = np.clip(a * 1.25 + 14, 0, 255)
    gris = base.mean(2, keepdims=True)
    frio = gris * np.array((.55, 1.0, .62), np.float32) * .85 + base * .25
    fc = fuente("b", 30, "Bold Condensed")

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.96)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 24, M + w - 24
        _cabecera(d, x0, M + 22, x1, cab, fc, 255, _eo(dt / .45))
        t0 = _marca_t(marcas, 0, dur * .3)
        av = max(0.0, (dt - t0) / tarda)
        fr = 1.06 * av
        g = np.clip((fr - llega) / .10, 0, 1)
        des = int(dt * 34) % W
        hum = .45 + .75 * np.roll(n2, -des, axis=1)[:, :W] * (.7 + .3 * np.sin(dt * 1.7 + n1 * 9))
        k = (g * np.clip(hum, 0, 1) * piso)[..., None]
        frente = (np.exp(-((fr - llega) / .035) ** 2) * piso * (av > 0))[..., None]
        out = frio * (1 - .82 * k) + np.array((146, 255, 40), np.float32) * .92 * k + np.array((230, 255, 120), np.float32) * .7 * frente
        lay = np.empty((H, W, 4), np.uint8)
        lay[..., :3] = np.clip(out, 0, 255)
        lay[..., 3] = 255 * np.clip(piso * 1.4, 0, 1) * _eo(dt / .5)
        ox, oy = M + (w - W) // 2, M + 56 + (h - 150 - H) // 2
        im.alpha_composite(Image.fromarray(lay), (ox, max(0, oy)))
        px, py = ox + origen[0] * W, oy + origen[1] * H
        for j in range(3):
            q = (dt * .8 + j / 3) % 1
            d.ellipse((px - 60 * q, py - 36 * q, px + 60 * q, py + 36 * q), outline=(ROJO if dt >= t0 else VERDE) + (int(255 * (1 - q)),), width=5)
        for x, y, tx in rotulos:
            li = llega[min(H - 1, int(y * H)), min(W - 1, int(x * W))]
            toca = fr > li + .03
            f = fuente("b", 46, "Bold Condensed")
            tw = _ancho(tx, f)
            X, Y = ox + x * W, oy + y * H
            al = 255 * _eo((dt - .5) / .3)
            d.rectangle((X - tw / 2 - 14, Y - 31, X + tw / 2 + 14, Y + 31), fill=((92, 14, 8) if toca else F.FONDO) + (int(al * .94),), outline=(ROJO if toca else VERDE) + (int(al),), width=3)
            d.text((X, Y), tx, font=f, fill=(BLANCO if toca else VERDE) + (int(al),), anchor="mm")
        s = estados[1] if dt >= t0 else estados[0]
        c = ROJO if dt >= t0 else VERDE
        yb = M + h - 46
        d.rectangle((x0, yb - 30, x1, yb + 30), fill=(4, 18, 8, 255), outline=c + (255,), width=3)
        d.text((x0 + 22, yb), s, font=fuente("b", 44, "Bold Condensed"), fill=c + (255,), anchor="lm")
        por = int(100 * min(1.0, (g * (piso > .5)).sum() / max(1, (piso > .5).sum()) * 1.01))
        d.text((x1 - 22, yb), f"{por} %", font=fuente("mb", 46), fill=c + (255,), anchor="rm")
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ 6 · correos
def correos(lista, usuario="JSPENCER", cab="CORREO DE LA UNIVERSIDAD", remate=None, w=1400, h=620):
    """`lista` = [(remitente, asunto)]. Uno por marca: entra desde abajo, empuja a los anteriores y late en rojo; el contador sube.
    `remate` = (remitente, asunto) que llega en la última marca, en verde."""
    todos = [(r, s, False) for r, s in lista] + ([(remate[0], remate[1], True)] if remate else [])
    fc, fr, fm = fuente("b", 30, "Bold Condensed"), fuente("b", 38), fuente("mb", 34)
    alto = 144

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.96)
        n = len(todos)
        T = [_marca_t(marcas, i, .8 + i * (dur - 2) / n) for i in range(n)]
        zona = Image.new("RGBA", (w, h - 168), (0, 0, 0, 0))
        dz = ImageDraw.Draw(zona)
        zh = zona.height
        sube = sum(_eo((dt - t) / .32) for t in T)
        for i, (rem, asu, bueno) in enumerate(todos):
            if dt < T[i]:
                continue
            y = zh - alto * (sube - i) + 6
            if y < -alto:
                continue
            k = dt - T[i]
            tem = int(7 * math.sin(k * 70) * max(0, 1 - k / .35)) if not bueno else 0
            c = VERDE if bueno else ROJO
            fo = (10, 62, 24) if bueno else (74, 14, 8)
            q = max(0.0, 1 - k / .5)
            X0, X1 = 30 + tem, w - 30 + tem
            dz.rectangle((X0, y, X1, y + alto - 14), fill=tuple(int(v + (c[j] - v) * .55 * q) for j, v in enumerate(fo)) + (255,), outline=c + (255,), width=3)
            dz.rectangle((X0, y, X0 + 12, y + alto - 14), fill=c + (255,))
            dz.text((X0 + 36, y + 32), "DE: " + rem, font=fr, fill=VERDE_T + (255,), anchor="lm")
            fa = ajustar(asu, "b", 72, w - 130, peso="Bold Condensed")
            dz.text((X0 + 36, y + 86), asu[:int(k * 46) + 1], font=fa, fill=BLANCO + (255,), anchor="lm")
        im.alpha_composite(zona, (M, M + 140))
        d = ImageDraw.Draw(im)
        x0, x1 = M + 24, M + w - 24
        _cabecera(d, x0, M + 22, x1, cab, fc, 255, _eo(dt / .45))
        _txt(d, (x0 + 14, M + 92), f"USUARIO: {usuario}", fm, VERDE, "lm", 255 * _eo((dt - .15) / .3))
        malos = sum(dt >= T[i] for i in range(len(lista)))
        ult = max([t for t in T if dt >= t], default=-9)
        lat = 1 + .22 * max(0.0, 1 - (dt - ult) / .3)
        s = f"SIN LEER: {malos}"
        d.text((x1 - 14, M + 92), s, font=fuente("b", int(44 * lat), "Bold Condensed"), fill=(ROJO if malos else VERDE) + (255,), anchor="rm")
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ 7 · varias voces
_VOZ = {  # nombre: (fuente, color, frecuencia de la onda, amplitud)
    "hombre": (("b", "Bold Condensed"), (240, 244, 232), .19, 1.0),
    "mujer": (("i", None), (255, 170, 190), .52, .62),
    "maquina": (("m", None), (92, 255, 128), 1.5, .5),
    "carne": (("c", None), (255, 122, 72), .09, 1.25),
}


def _fvoz(v, tam):
    e, p = _VOZ[v][0]
    if e == "b":
        return fuente("b", tam, p)
    return ImageFont.truetype("C:/Windows/Fonts/" + {"i": "georgiaz.ttf", "m": "consolab.ttf", "c": "impact.ttf"}[e], tam)


def voces(lineas, cab="EL MAESTRO · VOZ ORIGINAL, FALLOUT 1997", w=1640, h=440):
    """`lineas` = [[(voz, texto), …], …] con voz en _VOZ. Una línea por marca; cada trozo con su letra y su color, y en la onda la
    voz que habla manda y las otras quedan al fondo."""
    fc = fuente("b", 30, "Bold Condensed")

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.93)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 24, M + w - 24
        _cabecera(d, x0, M + 22, x1, cab, fc, 255, _eo(dt / .45), engrane=False)
        n = len(lineas)
        T = [_marca_t(marcas, i, .2 + i * (dur - .6) / n) for i in range(n)] + [dur]
        i = max([j for j in range(n) if dt >= T[j]], default=0)
        k = max(0.0, dt - T[i])
        lin = lineas[i]
        tot = sum(len(t) for _, t in lin)
        durl = min(max(.8, (T[i + 1] - T[i]) * .72), 4.2)
        vis = tot * min(1.0, k / durl)
        acc, activa = 0, lin[-1][0]
        for v, t in lin:
            if vis <= acc + len(t):
                activa = v
                break
            acc += len(t)
        ym, xs = M + 128, np.arange(x0 + 10, x1 - 10, 5)
        env = np.sin(np.pi * (xs - x0) / (x1 - x0)) ** .7
        for v in sorted(_VOZ, key=lambda q: q == activa):
            _, c, fre, am = _VOZ[v]
            A = 74 * am if v == activa else 20 * am
            y = ym + A * env * (np.sin(xs * fre * .11 + dt * (6 + 30 * fre)) * .6 + np.sin(xs * fre * .043 - dt * 9) * .55) * (.65 + .35 * math.sin(dt * 17 * (.5 + fre)))
            d.line(list(zip(xs.tolist(), y.tolist())), fill=c + (255 if v == activa else 105,), width=6 if v == activa else 3)
        tam = 96                                                            # texto en uno o dos renglones, sin partir palabras
        while True:
            trozos = [(v, p) for v, t in lin for p in t.split()]
            ren, x = [[]], 0
            for v, p in trozos:
                an = _ancho(p + " ", _fvoz(v, tam))
                if x + an > w - 80 and ren[-1]:
                    ren.append([]); x = 0
                ren[-1].append((v, p, x, an)); x += an
            if len(ren) <= 2 or tam <= 40:
                break
            tam -= 4
        y0 = M + 316 - (len(ren) - 1) * tam * .58
        c = 0
        for r, L in enumerate(ren):
            ancho = L[-1][2] + L[-1][3]
            for v, p, x, an in L:
                if vis > c:
                    q = _eo((vis - c) / 5)
                    tb = 2.4 * math.sin(dt * 31 + c) if v in ("carne", "maquina") else 0
                    d.text((M + w / 2 - ancho / 2 + x + tb, y0 + r * tam * 1.16 + 10 * (1 - q)), p, font=_fvoz(v, tam), fill=_VOZ[v][1] + (int(255 * q),), anchor="lm")
                c += len(p) + 1
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ sobreviven
def sobreviven(titulo, n=20, quedan=5, remate=None, cols=10, w=1180):
    """La rejilla al revés: arranca con los `n` cuadritos llenos y se apagan uno a uno (con un destello rojo) hasta la marca 0,
    donde solo quedan `quedan` y se escribe el `remate`."""
    import random
    fc = fuente("b", 34, "Bold Condensed")
    fr = ajustar(remate or "", "b", 40, w - 80, peso="Bold Condensed")
    lado = (w - 80) / cols
    h = int(80 + math.ceil(n / cols) * lado + (70 if remate else 30))
    orden = list(range(n)); random.Random(7).shuffle(orden)
    cae = {i: k / max(1, n - quedan) for k, i in enumerate(orden[:n - quedan])}

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, titulo.upper(), fc, 255, _eo(dt / .45), engrane=False)
        fin = _marca_t(marcas, 0, dur * .6)
        t0 = min(2.2, fin * .4)
        for i in range(n):
            u = _eo((dt - .1 - .02 * i) / .2)
            if u <= 0:
                continue
            r, c = divmod(i, cols)
            x, y = M + 40 + c * lado, M + 70 + r * lado
            t_off = t0 + cae[i] * (fin - t0) if i in cae else 1e9
            caja = (x + 5, y + 5, x + lado - 5, y + lado - 5)
            if dt < t_off:
                d.rectangle(caja, fill=VERDE + (int(255 * u),))
            else:
                k = max(0.0, 1 - (dt - t_off) / .5)
                d.rectangle(caja, fill=tuple(int(f + (r1 - f) * k) for r1, f in zip(ROJO, (12, 34, 16))) + (255,), outline=(20, 130, 40, 255), width=2)
        if remate:
            _txt(d, ((x0 + x1) / 2, M + h - 34), remate[:int(max(0, (dt - fin) * 40))], fr, VERDE, "mm", 255)
        return _crt(im, dt, dur)
    return fn
