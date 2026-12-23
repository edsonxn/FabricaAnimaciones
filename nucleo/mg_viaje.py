# -*- coding: utf-8 -*-
"""Kit VIAJE (21-dic-2026, `wow_premios_viaje`, §R48: animaciones NUEVAS de Crónicas de Warcraft).
Misma firma que mg_atlas / mg_hardcore: pieza(img, t, ..., marcas=(), dur=) sobre un lienzo RGBA 1920x1080; t y marcas RELATIVOS.
  pasaporte(img, t, icono, nombre, nivel, faccion, zonas, marcas)   libreta que se abre: a la izquierda la ficha del premio (foto,
        nivel, facción), a la derecha un sello de tinta por zona, que cae en la marca i («la voz nombra la zona i»).
  mochila(img, t, xy, n, titulo, marcas, antes)   la ventana de bolsa del juego: las n casillas brotan una a una con contador;
        antes = casillas de la bolsa normal: las de más brillan en oro y se estampa «+k» en la marca 0.
  boleto(img, t, xy, titulo, si, no, marcas)   boleto de viaje: «VE SI…» a la izquierda; en la marca 0 el talón se arranca por la
        línea punteada, gira y cae con «SÁLTATELA SI…».
  espera(img, t, xy, antes, ahora, marcas)   carátula de reloj: el sector de la espera vieja (min) se pinta entero y en la marca 0 se
        encoge hasta la nueva; la cifra baja con él.
"""
import math
import numpy as np

from PIL import Image, ImageDraw

import mg_atlas as A

ORO, ORO_C = A.ORO, A.ORO_C
TINTA = (58, 34, 18)
CREMA = (240, 228, 200)
AZUL_A, ROJO_H, MORADO = (24, 70, 150), (150, 24, 20), (96, 44, 128)
TINTAS = ((150, 28, 24), (22, 74, 140), (24, 104, 60), (112, 44, 128))
FACCION = {"alianza": ("ALIANZA", AZUL_A), "horda": ("HORDA", ROJO_H), "ambas": ("LAS DOS", MORADO)}


def _m(marcas, i, defecto):
    return marcas[i] if len(marcas) > i else defecto


def _ajusta(tipo, tam, peso, s, ancho, minimo=22):
    f = A.fuente(tipo, tam, peso)
    while A.texto_ancho(f, s) > ancho and tam > minimo:
        tam -= 2
        f = A.fuente(tipo, tam, peso)
    return f


def _centro(d, cx, y, s, f, col, borde=0, cb=(0, 0, 0, 255)):
    d.text((cx - A.texto_ancho(f, s) / 2, y), s, font=f, fill=tuple(col) + (255,), stroke_width=borde, stroke_fill=cb)


def _sello_zona(texto, sub, col, redondo):
    """sello de aduana en tinta, con huecos de tinta gastada solo en el borde (la letra queda entera)."""
    W, H = (330, 210)
    s = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    c = tuple(col) + (255,)
    caja = (6, 6, W - 7, H - 7)
    if redondo:
        d.ellipse(caja, outline=c, width=8)
        d.ellipse((22, 20, W - 23, H - 21), outline=c, width=3)
    else:
        d.rounded_rectangle(caja, 22, outline=c, width=8)
        d.rounded_rectangle((20, 20, W - 21, H - 21), 14, outline=c, width=3)
    pals, lin = texto.upper().split(), [""]
    for p in pals:
        if len(lin[-1]) + len(p) > 11 and lin[-1]:
            lin.append("")
        lin[-1] = (lin[-1] + " " + p).strip()
    lin = lin[:3]
    ancho = W - (92 if redondo else 56)
    f = _ajusta("cinzel", 40 if len(lin) < 3 else 32, "Black", max(lin, key=len), ancho)
    alto = f.size * 1.08
    y = H / 2 - alto * len(lin) / 2 - 16
    for x in lin:
        _centro(d, W / 2, y, x, f, col)
        y += alto
    _centro(d, W / 2, y + 6, sub, A.fuente("cinzel", 23, "Bold"), col)
    for k in range(26):                                    # tinta gastada, solo en el anillo de fuera
        an = k * 2.399
        x, y = W / 2 + math.cos(an) * (W / 2 - 10), H / 2 + math.sin(an) * (H / 2 - 10)
        d.ellipse((x - 3, y - 2, x + 3 + k % 3, y + 2), fill=(0, 0, 0, 0))
    return s


def pasaporte(img, t, icono=None, nombre="", nivel="", faccion="ambas", zonas=(), marcas=(), dur=10.0, xy=(960, 540), num=None,
              dato="", escala=1.0):
    a = A.env(t, dur, .25, .35)
    if a <= 0:
        return
    PW, PH = 640, 760
    abre = A.suave((t - .15) / .55)
    hoja = Image.new("RGBA", (PW * 2 + 40, PH + 40), (0, 0, 0, 0))
    d0 = ImageDraw.Draw(hoja)
    d0.rounded_rectangle((0, 0, PW * 2 + 39, PH + 39), 26, fill=(64, 22, 18, 255), outline=ORO + (255,), width=4)   # pasta
    izq, der = A.pergamino(PW, PH, semilla=11).convert("RGBA"), A.pergamino(PW, PH, semilla=12).convert("RGBA")
    d = ImageDraw.Draw(izq)
    _centro(d, PW / 2, 30, "PASAPORTE DE AZEROTH", A.fuente("cinzel", 34, "Black"), TINTA)
    d.line((60, 84, PW - 60, 84), fill=TINTA + (255,), width=3)
    d.rectangle((PW / 2 - 138, 112, PW / 2 + 138, 388), fill=(28, 18, 12, 255), outline=ORO + (255,), width=6)
    if icono is not None:
        izq.alpha_composite(icono.convert("RGBA").resize((256, 256), Image.LANCZOS), (int(PW / 2 - 128), 122))
    if num is not None:
        d.ellipse((PW / 2 - 190, 92, PW / 2 - 94, 188), fill=(150, 28, 24, 255), outline=ORO + (255,), width=5)
        _centro(d, PW / 2 - 142, 108, str(num), A.fuente("cinzel", 50, "Black"), CREMA)
    lin = A.partir(A.fuente("cinzel", 42, "Black"), nombre, PW - 90)[:2]
    y = 410
    for x in lin:
        _centro(d, PW / 2, y, x, A.fuente("cinzel", 42, "Black"), TINTA)
        y += 50
    fx, fc = FACCION[faccion]
    y = max(y + 14, 530)
    for etq, val, col in (("NIVEL", str(nivel), TINTA), ("FACCIÓN", fx, fc)) + ((("PREMIO", dato, TINTA),) if dato else ()):
        d.text((56, y + 8), etq, font=A.fuente("cinzel", 28, "Bold"), fill=(112, 78, 46, 255))
        f = _ajusta("cinzel", 42, "Black", val, PW - 300)
        d.text((240, y), val, font=f, fill=col + (255,))
        d.line((56, y + 58, PW - 56, y + 58), fill=(150, 112, 70, 255), width=2)
        y += 70
    d = ImageDraw.Draw(der)
    _centro(d, PW / 2, 30, "PARADAS", A.fuente("cinzel", 34, "Black"), TINTA)
    d.line((60, 84, PW - 60, 84), fill=TINTA + (255,), width=3)
    n = len(zonas)
    pos = {1: [(320, 410)], 2: [(300, 270), (340, 560)], 3: [(215, 225), (425, 430), (225, 625)]}.get(
        n, [(185, 230), (455, 330), (185, 480), (455, 610)])
    golpe = 0.0
    for i, z in enumerate(zonas):
        z, sub = z if isinstance(z, tuple) else (z, "VISITADA")
        dt = t - _m(marcas, i, 1.2 + i * 1.1)
        cx, cy = pos[i]
        if dt < 0:
            d.rounded_rectangle((cx - 120, cy - 70, cx + 120, cy + 70), 16, outline=(176, 146, 104, 255), width=2)
            _centro(d, cx, cy - 28, str(i + 1), A.fuente("cinzel", 44, "Bold"), (176, 146, 104))
            continue
        k = A.clamp(dt / .16)
        s = _sello_zona(z, sub, TINTAS[i % 4], i % 2 == 0).rotate((-9, 7, -5, 10)[i % 4], expand=True, resample=Image.BICUBIC)
        A.pegar(der, s, cx, cy, alfa=.35 + .65 * k, escala=2.0 - 1.0 * A.suave(k), centro=True)
        golpe = max(golpe, math.exp(-max(0, dt - .14) * 9) * (dt > .14) * 7)
    w2 = max(2, int(PW * abre))
    hoja.alpha_composite(der, (PW + 20, 20))
    if abre < 1:                                           # la tapa izquierda gira sobre el lomo
        izq2 = izq.resize((w2, PH), Image.BILINEAR)
        tapa = Image.new("RGBA", hoja.size, (0, 0, 0, 0))
        tapa.alpha_composite(hoja.crop((PW + 20, 0, PW * 2 + 40, PH + 40)), (PW + 20, 0))
        ImageDraw.Draw(tapa).rounded_rectangle((PW + 20 - w2 - 20, 0, PW + 24, PH + 39), 20, fill=(64, 22, 18, 255), outline=ORO + (255,), width=4)
        tapa.alpha_composite(izq2, (PW + 20 - w2, 20))
        hoja = tapa
    else:
        hoja.alpha_composite(izq, (20, 20))
    d0 = ImageDraw.Draw(hoja)
    d0.line((PW + 20, 14, PW + 20, PH + 26), fill=(70, 40, 24, 255), width=6)
    capa = A.sombra(hoja, 16, .6)[0]
    A.pegar(img, capa, xy[0], xy[1] + golpe + (1 - A.suave(t / .35)) * 60, a, escala=escala, centro=True)


def mochila(img, t, xy=(1330, 540), n=14, titulo="Morral", marcas=(), dur=7.0, antes=None, icono=None, cols=4, paso=.09, ref="bolsa normal"):
    a = A.env(t, dur, .25, .3)
    if a <= 0:
        return
    L, G = 104, 12
    fil = math.ceil(n / cols)
    W, H = cols * (L + G) + G + 56, fil * (L + G) + G + 218
    p = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(p)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 24, fill=(46, 34, 26, 255), outline=(150, 116, 70, 255), width=6)
    d.rounded_rectangle((10, 10, W - 11, H - 11), 18, outline=(90, 66, 42, 255), width=3)
    if icono is not None:
        p.alpha_composite(icono.convert("RGBA").resize((76, 76), Image.LANCZOS), (24, 22))
        d.ellipse((18, 16, 106, 104), outline=ORO + (255,), width=6)
    f = _ajusta("cinzel", 36, "Black", titulo, W - 150)
    d.text((120, 60 - f.size * .68), titulo, font=f, fill=(255, 226, 130, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))
    vis = 0
    m0 = _m(marcas, 0, .5 + n * paso + .5)
    for i in range(n):
        r, c = divmod(i, cols)
        x, y = 28 + G + c * (L + G), 118 + r * (L + G)
        dt = t - .45 - i * paso
        extra = antes is not None and i >= antes
        d.rounded_rectangle((x, y, x + L, y + L), 10, fill=(18, 13, 10, 255), outline=(70, 52, 36, 255), width=3)
        if dt <= 0:
            continue
        vis += 1
        k = A.rebote(A.clamp(dt / .28))
        h = L / 2 * k
        cx, cy = x + L / 2, y + L / 2
        luz = extra and t > m0
        d.rounded_rectangle((cx - h, cy - h, cx + h, cy + h), 10, fill=(112, 78, 22, 255) if luz else (66, 52, 42, 255),
                            outline=(255, 214, 90, 255) if luz else (168, 136, 92, 255), width=6 if luz else 4)
    s = f"{vis} CASILLAS"
    f = _ajusta("cinzel", 46, "Black", s, W - 50)
    _centro(d, W / 2, H - 84, s, f, (255, 246, 220), 3)
    A.pegar(img, A.sombra(p, 14, .6)[0], xy[0], xy[1] + (1 - A.suave(t / .3)) * 50, a, centro=True)
    if antes is not None and t > m0:
        k = A.clamp((t - m0) / .18)
        tx = f"+{n - antes}"
        q = Image.new("RGBA", (330, 200), (0, 0, 0, 0))
        dq = ImageDraw.Draw(q)
        dq.rounded_rectangle((4, 4, 325, 195), 26, fill=(150, 28, 24, 255), outline=ORO + (255,), width=7)
        _centro(dq, 165, 14, tx, A.fuente("cinzel", 92, "Black"), CREMA, 3)
        _centro(dq, 165, 132, "que una de " + str(antes), _ajusta("cinzel", 32, "Bold", "que una de " + str(antes), 290), CREMA)
        A.pegar(img, q.rotate(7, expand=True, resample=Image.BICUBIC), xy[0] - W / 2 - 130, xy[1] + H / 2 - 130, a * k, 1.7 - .7 * A.suave(k), centro=True)


def boleto(img, t, xy=(960, 800), titulo="", si="", no="", marcas=(), dur=7.0):
    a = A.env(t, dur, .25, .3)
    if a <= 0:
        return
    W1, W2, H = 800, 560, 250
    m0 = _m(marcas, 0, dur * .5)

    def papel(w, h, semilla, muesca):
        p = A.pergamino(w, h, semilla=semilla).convert("RGBA")
        d = ImageDraw.Draw(p)
        for y in range(8, h, 26):                           # perforado
            d.ellipse((muesca - 8, y - 8, muesca + 8, y + 8), fill=(0, 0, 0, 0))
        return p, d
    p1, d1 = papel(W1, H, 21, W1 - 1)
    p2, d2 = papel(W2, H, 22, 0)
    d1.rectangle((0, 0, W1 - 12, 56), fill=(24, 74, 60, 255))
    d1.text((30, 8), "VALE EL VIAJE SI…", font=A.fuente("cinzel", 32, "Black"), fill=CREMA + (255,))
    d2.rectangle((12, 0, W2, 56), fill=(150, 28, 24, 255))
    d2.text((36, 8), "SÁLTATELA SI…", font=A.fuente("cinzel", 32, "Black"), fill=CREMA + (255,))
    for d, s, x, w in ((d1, si, 30, W1 - 70), (d2, no, 36, W2 - 66)):
        tam = 46
        while tam > 28 and len(A.partir(A.fuente("cinzel", tam, "Bold"), s, w)) * tam * 1.2 > H - 76:
            tam -= 2
        f = A.fuente("cinzel", tam, "Bold")
        ls = A.partir(f, s, w)
        y = 56 + (H - 56 - len(ls) * tam * 1.2) / 2 - 4
        for x_ in ls:
            d.text((x, y), x_, font=f, fill=TINTA + (255,))
            y += tam * 1.2
    ent = (1 - A.suave(t / .4)) * 700
    x0 = xy[0] - (W1 + W2) / 2 - ent
    dt = t - m0
    k = A.suave(dt / .55) if dt > 0 else 0
    A.pegar(img, A.sombra(p1, 12, .55)[0], x0 + W1 / 2, xy[1], a, centro=True)
    tir = math.sin(min(1, max(0, (dt + .25) / .25)) * math.pi) * 5 if -.25 < dt < 0 else 0
    q = A.sombra(p2, 12, .55)[0].rotate(-6 * k + tir * .3, expand=True, resample=Image.BICUBIC)
    A.pegar(img, q, x0 + W1 + W2 / 2 + 34 * k + tir, xy[1] + 26 * k, a, centro=True)


def espera(img, t, xy=(1400, 520), antes=30, ahora=6, marcas=(), dur=8.0, r=250, etq=("EN EL JUEGO ORIGINAL", "EN FOREVER")):
    a = A.env(t, dur, .3, .3)
    if a <= 0:
        return
    m0 = _m(marcas, 0, dur * .45)
    k = A.suave((t - m0) / 1.0)
    v = antes * A.suave((t - .3) / .8) if t < m0 else antes + (ahora - antes) * k
    S = r * 2 + 90
    p = Image.new("RGBA", (S, S + 150), (0, 0, 0, 0))
    d = ImageDraw.Draw(p)
    c = S / 2
    d.ellipse((c - r - 26, c - r - 26, c + r + 26, c + r + 26), fill=(120, 84, 34, 255), outline=(58, 36, 14, 255), width=6)
    d.ellipse((c - r, c - r, c + r, c + r), fill=(244, 234, 208, 255), outline=(58, 36, 14, 255), width=5)
    col = (190, 44, 34) if k < .5 else (34, 128, 66)
    if v > .05:
        d.pieslice((c - r + 16, c - r + 16, c + r - 16, c + r - 16), -90, -90 + v * 6, fill=col + (255,))
    for i in range(60):
        an = math.radians(i * 6 - 90)
        r1 = r - (34 if i % 5 == 0 else 18)
        d.line((c + math.cos(an) * r1, c + math.sin(an) * r1, c + math.cos(an) * (r - 6), c + math.sin(an) * (r - 6)),
               fill=(58, 36, 14, 255), width=7 if i % 5 == 0 else 3)
    an = math.radians(v * 6 - 90)
    d.line((c, c, c + math.cos(an) * (r - 44), c + math.sin(an) * (r - 44)), fill=(30, 18, 8, 255), width=12)
    R = 92
    d.ellipse((c - R, c - R, c + R, c + R), fill=(30, 18, 8, 255), outline=ORO + (255,), width=6)
    _centro(d, c, c - 66, str(int(round(v))), A.fuente("cinzel", 78, "Black"), CREMA)
    _centro(d, c, c + 26, "MIN", A.fuente("cinzel", 32, "Bold"), ORO_C)
    s = etq[0] if k < .5 else etq[1]
    f = _ajusta("cinzel", 38, "Black", s, S - 50)
    d.rounded_rectangle((8, S + 30, S - 9, S + 110), 12, fill=(16, 12, 10, 255), outline=col + (255,), width=6)
    _centro(d, c, S + 68 - f.size * .68, s, f, CREMA)
    A.pegar(img, A.sombra(p, 14, .6)[0], xy[0], xy[1], a, escala=.85 + .15 * A.suave(t / .3), centro=True)


def ficha(img, t, icono, num, nombre, nivel, faccion="ambas", dur=5.0, x=54, y=792):
    """etiqueta de equipaje con cordel (título de cada parada, abajo a la izquierda; va también sobre las tomas Atlas)."""
    a = A.env(t, dur, .2, .3)
    if a <= 0:
        return
    H = 204
    f1 = _ajusta("cinzel", 50, "Black", nombre, 860)
    W = int(max(A.texto_ancho(f1, nombre), 520) + 372)
    p = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(0, H * .28), (62, 0), (W, 0), (W, H), (62, H), (0, H * .72)], fill=255)
    p.paste(A.pergamino(W, H, semilla=31).convert("RGBA"), (0, 0), m)
    d = ImageDraw.Draw(p)
    d.line([(0, H * .28), (62, 0), (W - 1, 0), (W - 1, H - 1), (62, H - 1), (0, H * .72), (0, H * .28)], fill=(92, 58, 28, 255), width=6)
    d.ellipse((22, H / 2 - 17, 56, H / 2 + 17), fill=(0, 0, 0, 0), outline=(120, 84, 34, 255), width=7)
    d.rounded_rectangle((78, 26, 230, 178), 10, fill=(28, 18, 12, 255), outline=ORO + (255,), width=6)
    p.alpha_composite(icono.convert("RGBA").resize((140, 140), Image.LANCZOS), (84, 32))
    d.ellipse((190, 6, 278, 94), fill=(150, 28, 24, 255), outline=ORO + (255,), width=5)
    fn = _ajusta("cinzel", 46, "Black", str(num), 66)
    _centro(d, 234, 50 - fn.size * .68, str(num), fn, CREMA)
    d.text((296, 26), nombre, font=f1, fill=TINTA + (255,))
    fx, fc = FACCION[faccion]
    f2 = A.fuente("cinzel", 34, "Black")
    s = f"NIVEL {nivel}"
    d.text((258, 116), s, font=f2, fill=TINTA + (255,))
    x2 = 258 + A.texto_ancho(f2, s) + 26
    w2 = A.texto_ancho(f2, fx) + 36
    d.rounded_rectangle((x2, 112, x2 + w2, 166), 10, fill=fc + (255,))
    d.text((x2 + 18, 116), fx, font=f2, fill=CREMA + (255,))
    osc = math.sin(t * 9) * 5 * math.exp(-t * 2.2)             # cuelga del cordel y se aquieta
    q = A.sombra(p, 12, .6)[0].rotate(osc, expand=True, resample=Image.BICUBIC)
    A.pegar(img, q, x + W / 2 - (1 - A.suave(t / .32)) * 760, y + H / 2, a, centro=True)


def sellos(img, t, zonas, marcas=(), dur=6.0, titulo="PASAPORTE COMPLETO", paso=.16, xy=(960, 540)):
    """las dos hojas del pasaporte llenas: un sello por zona, en ráfaga; en la marca 0 empieza la ráfaga."""
    a = A.env(t, dur, .25, .35)
    if a <= 0:
        return
    W, H = 1560, 860
    p = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(p)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 26, fill=(64, 22, 18, 255), outline=ORO + (255,), width=5)
    p.alpha_composite(A.pergamino(W // 2 - 24, H - 40, semilla=41).convert("RGBA"), (20, 20))
    p.alpha_composite(A.pergamino(W // 2 - 24, H - 40, semilla=42).convert("RGBA"), (W // 2 + 4, 20))
    m0, g = _m(marcas, 0, .5), 0.0
    n = 0
    for i, z in enumerate(zonas):
        dt = t - m0 - i * paso
        if dt < 0:
            break
        n += 1
        pag, j = divmod(i, 7)                              # 7 por hoja: 2+2+2+1, ninguno sobre el lomo
        r, c = divmod(j, 2)
        cx = (208 if pag == 0 else 208 + W / 2) + c * 350 + (175 if r == 3 else 0) + (-8 if r % 2 else 8)
        cy = 206 + r * 176 + (c * 14 - 7)
        k = A.clamp(dt / .14)
        s = _sello_zona(z, "VISITADA", TINTAS[(i * 3 + r) % 4], (i + r) % 2 == 0).rotate((-6, 5, -4, 6)[(c + r) % 4], expand=True, resample=Image.BICUBIC)
        A.pegar(p, s, cx, cy, .4 + .6 * k, 1.75 - .93 * A.suave(k), centro=True)
        g = max(g, math.exp(-max(0, dt - .12) * 12) * (dt > .12) * 5)
    d.rounded_rectangle((W / 2 - 330, 26, W / 2 + 330, 104), 14, fill=(150, 28, 24, 255), outline=ORO + (255,), width=5)
    _centro(d, W / 2, 38, f"{titulo} · {n}", _ajusta("cinzel", 40, "Black", f"{titulo} · 14", 620), CREMA)
    A.pegar(img, A.sombra(p, 16, .6)[0], xy[0], xy[1] + g + (1 - A.suave(t / .3)) * 60, a, centro=True)


def premio(img, t, xy, icono, texto, sub="", dur=4.0, lado=270):
    """el objeto GRANDE en su marco dorado con el nombre en placa opaca, legible a 640x360 (los rótulos de peg_anim no lo eran)."""
    a = A.env(t, dur, .2, .3)
    if a <= 0:
        return
    f, f2 = A.fuente("cinzel", 44, "Black"), A.fuente("cinzel", 34, "Bold")
    W = int(max(A.texto_ancho(f, texto), A.texto_ancho(f2, sub) if sub else 0, lado) + 64)
    ht = 122 if sub else 76
    p = Image.new("RGBA", (W, lado + 34 + ht), (0, 0, 0, 0))
    d = ImageDraw.Draw(p)
    x0 = (W - lado) / 2
    d.rounded_rectangle((x0, 0, x0 + lado, lado), 22, fill=(24, 16, 10, 255), outline=ORO + (255,), width=10)
    p.alpha_composite(icono.convert("RGBA").resize((lado - 28, lado - 28), Image.LANCZOS), (int(x0 + 14), 14))
    br = (t * .55) % 2.2                                       # brillo que cruza el marco
    if br < 1:
        g = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
        q = br * (lado + 120) - 60
        ImageDraw.Draw(g).polygon([(q - 26, 0), (q + 26, 0), (q - 34, lado), (q - 86, lado)], fill=(255, 250, 220, 70))
        p.alpha_composite(g, (int(x0), 0))
    d.rounded_rectangle((0, lado + 22, W - 1, lado + 22 + ht), 12, fill=(16, 12, 10, 255), outline=ORO + (255,), width=5)
    _centro(d, W / 2, lado + 32, texto, f, CREMA)
    if sub:
        _centro(d, W / 2, lado + 88, sub, f2, ORO_C)
    k = A.rebote(A.clamp(t / .4))
    x = min(max(xy[0], W / 2 + 30), 1890 - W / 2)
    A.pegar(img, A.sombra(p, 13, .6)[0], x, xy[1] + math.sin(t * 1.7) * 5, a, .5 + .5 * k, centro=True)


def retrato(img, t, xy, figura, nombre, sub="", dur=5.0, lado=400, corte=.74, fondo=((26, 58, 84), (10, 20, 38))):
    """personaje que da la misión: marco dorado y la figura SALE del marco por arriba y a los lados (cuernos, orejas, hombros).
    figura = PNG transparente mirando a cámara; corte = fracción de alto que se usa (cabeza y hombros); xy = centro del marco."""
    a = A.env(t, dur, .2, .3)
    if a <= 0:
        return
    f, f2 = A.fuente("cinzel", 50, "Black"), A.fuente("cinzel", 34, "Bold")
    fig = figura.convert("RGBA")
    fig = fig.crop((0, 0, fig.width, int(fig.height * corte)))
    fig = fig.crop(fig.getbbox())
    h = int(lado * 1.16)
    fig = fig.resize((int(fig.width * h / fig.height), h), Image.LANCZOS)
    ht = 128 if sub else 82
    W = int(max(fig.width, lado, A.texto_ancho(f, nombre) + 70, A.texto_ancho(f2, sub) + 70 if sub else 0) + 40)
    top = h - lado
    p = Image.new("RGBA", (W, h + 20 + ht), (0, 0, 0, 0))
    d = ImageDraw.Draw(p)
    x0 = (W - lado) // 2
    g = Image.new("RGBA", (1, lado))
    for y in range(lado):
        q = y / lado
        g.putpixel((0, y), tuple(int(m + (n - m) * q) for m, n in zip(*fondo)) + (255,))
    m = Image.new("L", (lado, lado), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, lado - 1, lado - 1), 24, fill=255)
    p.paste(g.resize((lado, lado)), (x0, top), m)
    d.rounded_rectangle((x0, top, x0 + lado, top + lado), 24, outline=ORO + (255,), width=10)
    al = np.asarray(fig.split()[3])[: int(h * .45)]            # se centra por la CABEZA, no por la oreja larga
    masa = al.sum(0).astype(np.float64)
    cx = int((masa * np.arange(len(masa))).sum() / max(masa.sum(), 1))
    k = A.rebote(A.clamp((t - .12) / .45))                     # la figura sube después del marco
    fx = min(max(W // 2 - cx, W - fig.width - 4 if fig.width > W else 0), max(W - fig.width, 0))
    capa = Image.new("RGBA", p.size, (0, 0, 0, 0))
    capa.alpha_composite(fig, (fx, int((1 - k) * 70) if k < 1 else 0))
    capa.paste((0, 0, 0, 0), (0, h - 5, W, p.height))          # nunca asoma por debajo del marco
    p.alpha_composite(capa)
    d = ImageDraw.Draw(p)
    d.rounded_rectangle((8, h + 4, W - 9, h + 4 + ht), 12, fill=(16, 12, 10, 255), outline=ORO + (255,), width=5)
    _centro(d, W / 2, h + 12, nombre, f, CREMA)
    if sub:
        _centro(d, W / 2, h + 76, sub, f2, ORO_C)
    k0 = A.rebote(A.clamp(t / .4))
    A.pegar(img, A.sombra(p, 13, .6)[0], xy[0], xy[1] + math.sin(t * 1.7) * 5, a, .5 + .5 * k0, centro=True)


def renglon(img, t, xy, icono, texto, dur=4.0):
    """dato en una línea: ícono + placa opaca de 44 px; xy = esquina izquierda, centro vertical."""
    a = A.env(t, dur, .2, .3)
    if a <= 0:
        return
    f = A.fuente("cinzel", 44, "Black")
    W = int(A.texto_ancho(f, texto) + 164)
    p = Image.new("RGBA", (W, 108), (0, 0, 0, 0))
    d = ImageDraw.Draw(p)
    d.rounded_rectangle((52, 12, W - 1, 96), 12, fill=(16, 12, 10, 255), outline=ORO + (255,), width=4)
    d.rounded_rectangle((0, 0, 107, 107), 14, fill=(24, 16, 10, 255), outline=ORO + (255,), width=6)
    p.alpha_composite(icono.convert("RGBA").resize((92, 92), Image.LANCZOS), (8, 8))
    d.text((130, 26), texto, font=f, fill=CREMA + (255,))
    x = min(xy[0], 1880 - W)
    A.pegar(img, A.sombra(p, 10, .6)[0], x + W / 2 - (1 - A.suave(t / .3)) * 220, xy[1], a, centro=True)


# ------------------------------------------------------------------ capa 2D sobre las tomas Atlas (22-dic): siguen un ancla del 3D
def etiqueta(img, t, xy, texto, sub="", icono=None, dur=3.0, lado="arriba", color=ORO, linea=70, tam=40):
    """Etiqueta de equipaje opaca atada con un cordel a un punto del 3D: se descuelga, se mece y se asienta. Nunca sale del cuadro.
    lado: arriba | abajo | der | izq | fijo (sin cordel, centrada en xy)."""
    a = A.env(t, dur, .18, .28)
    if a <= 0 or xy is None:
        return
    f1, f2 = A.fuente("cinzel", tam, "Black"), A.fuente("friz", max(32, int(tam * .7)))
    ic = 84 if icono is not None else 0
    w = int(max(A.texto_ancho(f1, texto), A.texto_ancho(f2, sub) if sub else 0) + 52 + (ic + 14 if ic else 0))
    h = max(int(tam * 1.55) + (int(tam * .95) if sub else 0), ic + 20 if ic else 0)
    p = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 10, fill=(16, 12, 10, 255), outline=color + (255,), width=4)
    x0 = 26
    if ic:
        p.alpha_composite(icono.convert("RGBA").resize((ic, ic), Image.LANCZOS), (10, (h - ic) // 2)); x0 = 10 + ic + 18
    y0 = (h - int(tam * 1.25) - (int(tam * .9) if sub else 0)) / 2 - 2
    d.text((x0, y0), texto, font=f1, fill=CREMA + (255,))
    if sub:
        d.text((x0, y0 + tam * 1.28), sub, font=f2, fill=(232, 214, 176, 255))
    k, x, y = A.rebote(min(t / .32, 1)), xy[0], xy[1]
    n = linea * A.suave(t / .25)
    cx, cy = {"arriba": (x, y - n - h / 2), "abajo": (x, y + n + h / 2), "der": (x + n + w / 2, y), "izq": (x - n - w / 2, y)}.get(lado, (x, y))
    cx, cy = min(max(cx, w / 2 + 24), 1896 - w / 2), min(max(cy, h / 2 + 24), 1056 - h / 2)
    if lado != "fijo":
        c = Image.new("RGBA", img.size, (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
        px, py = min(max(x, cx - w / 2), cx + w / 2), min(max(y, cy - h / 2), cy + h / 2)
        dc.line((x, y, px, py), fill=(12, 9, 7, int(255 * a)), width=8); dc.line((x, y, px, py), fill=color + (int(255 * a),), width=4)
        dc.ellipse((x - 9, y - 9, x + 9, y + 9), fill=color + (int(255 * a),), outline=(12, 9, 7, int(255 * a)), width=3)
        img.alpha_composite(c)
    giro = 7 * math.exp(-3.2 * t) * math.cos(9 * t) if lado in ("arriba", "abajo") else 0
    q = p.rotate(giro, expand=True, resample=Image.BICUBIC) if abs(giro) > .15 else p
    esc = .6 + .4 * k
    A.pegar(img, A.sombra(q, 9, .6)[0], cx, cy, a, esc, centro=True)


def zona(img, t, texto, sub="", dur=3.0, y=150, x=960):
    """Nombre de zona como al entrar en el juego: letras doradas grandes arriba, con contorno negro; se abre desde el centro."""
    a = A.env(t, dur, .35, .5)
    if a <= 0:
        return
    f, f2 = A.fuente("friz", 84), A.fuente("friz", 40)
    w = int(max(A.texto_ancho(f, texto), A.texto_ancho(f2, sub) if sub else 0) + 60)
    p = Image.new("RGBA", (w, 176), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.text(((w - A.texto_ancho(f, texto)) / 2, 8), texto, font=f, fill=(255, 209, 60, 255), stroke_width=7, stroke_fill=(10, 7, 4, 255))
    if sub:
        d.text(((w - A.texto_ancho(f2, sub)) / 2, 116), sub, font=f2, fill=(255, 244, 214, 255), stroke_width=5, stroke_fill=(10, 7, 4, 255))
    m = int(w / 2 * A.suave(t / .4))
    if m < 2:
        return
    q = p.crop((w // 2 - m, 0, w // 2 + m, 176))
    A.pegar(img, A.sombra(q, 12, .7)[0], x, y, a, 1.0, centro=True)


def cuenta(img, t, xy, sumas, texto, icono=None, total=None, dur=5.0):
    """Contador que brinca con cada pieza que cae en el 3D: sumas = segundos relativos de cada una."""
    a = A.env(t, dur, .18, .3)
    if a <= 0:
        return
    n = sum(1 for s in sumas if s <= t); ult = max([s for s in sumas if s <= t], default=-9)
    total = total or len(sumas); golpe = math.exp(-9 * (t - ult))
    f, ft = A.fuente("cinzel", 96, "Black"), A.fuente("cinzel", 44, "Black")
    izq = 128 if icono is not None else 0
    w = int(izq + max(190, 0) + A.texto_ancho(ft, texto) + 62); h = 132
    p = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 14, fill=(16, 12, 10, 255), outline=ORO + (255,), width=5)
    if icono is not None:
        p.alpha_composite(icono.convert("RGBA").resize((104, 104), Image.LANCZOS), (14, 14))
    s = str(n)
    d.text((izq + 100 - A.texto_ancho(f, s) / 2, 2), s, font=f, fill=(255, 209, 60, 255) if n >= total else CREMA + (255,))
    d.text((izq + 190, 38), texto, font=ft, fill=CREMA + (255,))
    A.pegar(img, A.sombra(p, 10, .6)[0], min(xy[0], 1880 - w * .53), xy[1], a, 1 + .06 * golpe, centro=True)


def reloj(img, t, xy, de, a_, corre, texto="", dur=4.0):
    """Cuenta atrás m:ss de `de` a `a_` segundos en `corre` segundos."""
    v = de + (a_ - de) * A.clamp(t / corre)
    etiqueta(img, t, xy, f"{int(v) // 60}:{int(v) % 60:02d}", texto, dur=dur, lado="fijo", tam=72, color=(214, 60, 44) if v < de * .2 else ORO)


def barra(img, t, xy, texto, vacia=(0., 2.), dur=3.0, color=(70, 150, 230)):
    """Barra del juego (cansancio) que se vacía y parpadea en rojo al final."""
    a = A.env(t, dur, .18, .3)
    if a <= 0 or xy is None:
        return
    k = 1 - A.clamp((t - vacia[0]) / max(.01, vacia[1] - vacia[0])); f = A.fuente("friz", 38)
    if k < .3 and int(t * 8) % 2:
        color = (220, 40, 30)
    p = Image.new("RGBA", (560, 74), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle((0, 0, 559, 73), 10, fill=(12, 10, 10, 255), outline=ORO + (255,), width=5)
    if k > .01:
        d.rectangle((10, 10, 10 + int(539 * k), 63), fill=color + (255,))
    d.text(((560 - A.texto_ancho(f, texto)) / 2, 12), texto, font=f, fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
    x, y = min(max(xy[0], 310), 1610), min(max(xy[1], 70), 1000)
    A.pegar(img, A.sombra(p, 9, .6)[0], x, y, a, 1.0, centro=True)
