# -*- coding: utf-8 -*-
"""Animaciones 2D NUEVAS de mc_mobs_secretos (Mapped in Blocks, 27-dic-2026; §R48): la primera LISTA del canal.
Mismo acabado de mg_mc (letra y texturas del juego, placas opacas §R72). Cada una DEMUESTRA el dato, no lo cuenta.

- puesto(n, nombre, huevo, total)   número del puesto construido en bloques + 13 casillas con los huevos de los mobs ya salidos
- onda(filas, ...)                  el ARCHIVO de sonido real del juego como onda de bloques; la cabeza lectora corre con el audio
                                    (velocidad real: al 70 % la onda se estira) y varias filas se comparan
- receta(piezas, resultado, ...)    mesa de crafteo del juego: cada ingrediente de un sonido cae en su casilla con la voz
- traduce(texto, ...)               renglón en el alfabeto de la mesa de encantamientos que se traduce letra por letra
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import mg_mc as MC  # noqa: E402

W, H = MC.W, MC.H
lienzo, pon, halo, tx, env, suave, clamp, bgra, panel, placa_tx, textura, _m, _bloque, _tinte = (
    MC.lienzo, MC.pon, MC.halo, MC.tx, MC.env, MC.suave, MC.clamp, MC.bgra, MC.panel, MC.placa_tx, MC.textura, MC._m, MC._bloque, MC._tinte)
AMARILLO, BLANCO, GRIS, VERDE, ROJO, AQUA = MC.AMARILLO, MC.BLANCO, MC.GRIS, MC.VERDE, MC.ROJO, MC.AQUA
SONIDOS = os.path.join(MC.L.MC, "sounds")


def _ranura(lado):
    im = Image.new("RGBA", (lado, lado), (139, 139, 139, 255))
    d, b = ImageDraw.Draw(im), max(3, lado // 18)
    d.rectangle((0, 0, lado, b), fill=(55, 55, 55, 255)); d.rectangle((0, 0, b, lado), fill=(55, 55, 55, 255))
    d.rectangle((0, lado - b, lado, lado), fill=(255, 255, 255, 255)); d.rectangle((lado - b, 0, lado, lado), fill=(255, 255, 255, 255))
    return im


def _icono(ic, lado):
    im = ic if isinstance(ic, Image.Image) else textura(ic).crop((0, 0, 16, 16))
    return im.resize((lado, lado), Image.NEAREST)


def _en_bloques(texto, lado, bloque):
    """texto con la letra del juego, cada píxel = un bloque con canto (como MC.cifra)."""
    tb, can = _bloque(bloque, lado), max(3, lado // 3)
    m = np.asarray(tx(texto, 1, BLANCO, sombra=False).getchannel("A")) > 99
    h, w = m.shape
    cara = Image.new("RGBA", (w * lado + can, h * lado + can), (0, 0, 0, 0))
    for j, i in zip(*np.nonzero(m)):
        cara.paste(tb, (int(i) * lado, int(j) * lado))
    sal, canto = Image.new("RGBA", cara.size, (0, 0, 0, 0)), _tinte(cara, .42)
    for k in range(can, 0, -1):
        sal.alpha_composite(canto.crop((0, 0, cara.width - k, cara.height - k)), (k, k))
    sal.alpha_composite(cara)
    return sal


def _filo(im, claro=6, oscuro=8):
    """borde blanco y, por fuera, negro alrededor de una silueta."""
    m = claro + oscuro + 2
    b = Image.new("RGBA", (im.width + 2 * m, im.height + 2 * m), (0, 0, 0, 0))
    al = Image.new("L", b.size, 0)
    al.paste(im.getchannel("A").point(lambda v: 255 if v > 200 else 0), (m, m))
    ng = al.filter(ImageFilter.MaxFilter(2 * (claro + oscuro) + 1))
    bl = al.filter(ImageFilter.MaxFilter(2 * claro + 1))
    b.paste((12, 12, 12, 255), (0, 0), ng)
    b.paste((245, 245, 245, 255), (0, 0), bl)
    b.alpha_composite(im, (m, m))
    return b


def puesto(n, nombre, orden, bloque="gold_block", total=13, y=.70):
    """cabecera de cada puesto. `orden` = huevos del puesto `total` al 1 (item/<mob>_spawn_egg.png). El número cae en bloques, el
    nombre se abre a su lado y, abajo, la fila de casillas: las ya contadas con su huevo, la de ahora entra y las que faltan con «?»."""
    num = _filo(_en_bloques(str(n), 26, bloque))              # filo claro: sculk, deepslate o jungla no se pierden sobre el clip (R72)
    nom = tx(nombre.upper(), 13, BLANCO)
    caja = panel(nom.width + 90, max(190, nom.height + 70), 238)
    caja.alpha_composite(nom, (48, (caja.height - nom.height) // 2 + 6))
    lado = 88
    vacia, act = _ranura(lado), total - n
    huevos = [_icono(f"item/{o}_spawn_egg.png", lado - 24) for o in orden]
    q = tx("?", 6, (90, 90, 90), sombra=False)
    x0 = (W - total * lado) // 2

    def fn(dt, dur, marcas):
        im = lienzo()
        a = clamp(dt / .1) * suave((dur - dt) / .3)
        cae = clamp(dt / .24)
        dy = -(1 - cae * cae) * 500 + (abs(np.sin(clamp((dt - .24) / .2) * np.pi)) * -22 if cae >= 1 else 0)
        px, cy = 110, H * y
        ab = suave((dt - .22) / .32)
        if ab > 0:
            c = caja.crop((int(caja.width * (1 - ab)), 0, caja.width, caja.height))
            pon(im, c, px + num.width + 26, cy - caja.height / 2, a, False)
        pon(im, num, px, cy - num.height / 2 + dy, a, False)
        k = suave((dt - .1) / .3)
        for i in range(total):
            xx, yy = x0 + i * lado, H - (lado + 34) * k
            pon(im, vacia, xx, yy, a, False)
            if i < act or (i == act and dt > .45):
                s = 1 + (.7 * (1 - suave((dt - .45) / .22)) if i == act else 0)
                e = huevos[i] if s < 1.01 else huevos[i].resize((int(huevos[i].width * s),) * 2, Image.NEAREST)
                pon(im, e, xx + lado / 2, yy + lado / 2, a)
            else:
                pon(im, q, xx + lado / 2, yy + lado / 2, a)
        if dt > .45:                                             # marco de selección de la barra de objetos sobre el puesto actual
            d = ImageDraw.Draw(im)
            xx, yy = x0 + act * lado, H - lado - 34
            for w_ in range(7):
                d.rectangle((xx - w_, yy - w_, xx + lado + w_, yy + lado + w_), outline=(255, 255, 255, int(255 * a)))
        return bgra(im)
    return fn


def _onda(rel, cols):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(SONIDOS, rel), "-ac", "1", "-ar", "22050", "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    n = max(1, len(x) // cols)
    e = np.array([np.sqrt((x[i * n:(i + 1) * n] ** 2).mean()) for i in range(cols)])
    return (e / (e.max() + 1e-9)) ** .7, len(x) / 22050


def onda(filas, y=.70, alto_b=5, lado=22, seg_ancho=None, titulo_=None):
    """filas = [(archivo relativo a sounds/, velocidad, etiqueta, bloque)], 1-3. marcas[i] = segundo en que ese archivo EMPIEZA a
    sonar. Una columna de bloques = un pedacito del audio real; a menos velocidad la misma onda ocupa más columnas (a escala)."""
    util = 1500
    durs = []
    for rel, vel, *_ in filas:
        durs.append(_onda(rel, 8)[1] / vel)
    esc_s = seg_ancho or max(durs)
    F = []
    for (rel, vel, et, blo), d in zip(filas, durs):
        c = max(6, int(util * d / esc_s / lado))
        F.append((_onda(rel, c)[0], d, tx(et, 6, BLANCO), tx(os.path.basename(rel), 5, GRIS),
                  tx(f"SPEED {round(vel * 100)}%", 6, AMARILLO if vel < 1 else VERDE), _bloque(blo, lado), _tinte(_bloque("stone", lado), .55)))
    alto_f = (2 * alto_b + 3) * lado + 78
    cab = tx(titulo_, 7, AMARILLO) if titulo_ else None
    P = panel(util + 100, alto_f * len(F) + 30 + (74 if cab else 0), 240)
    if cab:
        P.alpha_composite(cab, ((P.width - cab.width) // 2, 20))

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .18, .3)
        p = P.copy()
        for i, (e, d, et, ar, ve, b, gris) in enumerate(F):
            t0 = _m(marcas, i, .2 + i * 1.6)
            if dt < t0 - .25 and i:
                continue
            y0 = 22 + (74 if cab else 0) + i * alto_f
            pon(p, et, 50, y0, 1, False)
            pon(p, ar, 50 + et.width + 34, y0 + 6, 1, False)
            pon(p, ve, P.width - 50 - ve.width, y0, 1, False)
            cy = y0 + 62 + (alto_b + 1) * lado
            u = clamp((dt - t0) / d)
            for j, v in enumerate(e):
                h = int(round(v * alto_b))
                suena = dt >= t0 and j < u * len(e) + .5
                viva = suena and u < 1 and j > u * len(e) - 2
                for k in range(-h - (1 if viva and h < alto_b else 0), h + 1 + (1 if viva and h < alto_b else 0)):
                    p.paste(b if suena else gris, (50 + j * lado, cy + k * lado))
            if 0 < u < 1:
                xx = 50 + int(u * len(e) * lado)
                ImageDraw.Draw(p).rectangle((xx, y0 + 58, xx + 6, cy + (alto_b + 1) * lado), fill=(255, 255, 255, 255))
        pon(im, p, W / 2, min(H * y, H - P.height / 2 - 24), a)            # nunca se sale por abajo
        return bgra(im)
    return fn


def receta(piezas, resultado, nombre, titulo_="Crafting", x=.5, y=.47, esc=6):
    """la mesa de crafteo: piezas = [(casilla 0-8, icono, etiqueta)], una por marca; la última marca = sale el resultado."""
    s = 18 * esc
    an, al = int(9.6 * s), int(4.75 * s)
    P = Image.new("RGBA", (an, al), (198, 198, 198, 255))
    d = ImageDraw.Draw(P)
    d.rectangle((0, 0, an - 1, al - 1), outline=(0, 0, 0, 255), width=esc)
    d.rectangle((esc, esc, an - esc, 2 * esc), fill=(255, 255, 255, 255)); d.rectangle((esc, esc, 2 * esc, al - esc), fill=(255, 255, 255, 255))
    d.rectangle((esc, al - 2 * esc, an - esc, al - esc), fill=(85, 85, 85, 255)); d.rectangle((an - 2 * esc, esc, an - esc, al - esc), fill=(85, 85, 85, 255))
    P.alpha_composite(tx(titulo_, esc, (63, 63, 63), sombra=False), (int(.6 * s), int(.32 * s)))
    ran = _ranura(s)
    pos = [(int(.6 * s) + (i % 3) * s, int(1.05 * s) + (i // 3) * s) for i in range(9)]
    for p in pos:
        P.alpha_composite(ran, p)
    fx_, fy = int(4.2 * s), int(2.55 * s)                         # flecha del juego
    d.rectangle((fx_, fy - esc, fx_ + int(.95 * s), fy + esc), fill=(139, 139, 139, 255))
    d.polygon([(fx_ + int(.8 * s), fy - int(.4 * s)), (fx_ + int(1.35 * s), fy), (fx_ + int(.8 * s), fy + int(.4 * s))], fill=(139, 139, 139, 255))
    gran = _ranura(int(1.9 * s)); rx, ry = int(6.35 * s), int(1.6 * s)
    P.alpha_composite(gran, (rx, ry))
    icos = [(c, _icono(ic, 14 * esc), placa_tx(et, esc, BLANCO)) for c, ic, et in piezas]
    res, nom = _icono(resultado, int(1.45 * s)), placa_tx(nombre, esc + 1, AMARILLO)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .25, .3)
        p = P.copy()
        ult = None
        for i, (c, ic, et) in enumerate(icos):
            t = dt - _m(marcas, i, .4 + i)
            if t < 0:
                continue
            k = 1 + .8 * (1 - suave(t / .2))
            q = ic if k < 1.01 else ic.resize((int(ic.width * k),) * 2, Image.NEAREST)
            pon(p, q, pos[c][0] + s / 2, pos[c][1] + s / 2, clamp(t / .1))
            ult = (et, t)
        tr = dt - _m(marcas, len(icos), 1e9)
        if tr >= 0:
            k = 1 + .5 * (1 - suave(tr / .25))
            pon(p, res.resize((int(res.width * k),) * 2, Image.NEAREST), rx + gran.width / 2, ry + gran.height / 2, clamp(tr / .1))
        pon(im, p, W * x, H * y, a)
        if tr >= 0:
            pon(im, nom, W * x, H * y + al / 2 + 62, a * suave(tr / .25))
        elif ult:
            pon(im, ult[0], W * x, H * y + al / 2 + 62, a * suave(ult[1] / .18))
        return bgra(im)
    return fn


def _sga(c, esc, color):
    """glifo del alfabeto de la mesa de encantamientos (font/ascii_sga.png, 16×16 celdas de 8 px)."""
    im = Image.open(os.path.join(MC.TEX, "font", "ascii_sga.png")).convert("RGBA")
    k = im.width // 16
    o = ord(c.lower())
    g = im.crop(((o % 16) * k, (o // 16) * k, (o % 16 + 1) * k, (o // 16 + 1) * k))
    t = Image.new("RGBA", g.size, color + (255,)); t.putalpha(g.getchannel("A"))
    return t.resize((8 * esc, 8 * esc), Image.NEAREST)


def traduce(renglones, titulo_=None, pie=None, y=.45, esc=11, dur_letras=2.6):
    """el renglón escondido: primero TODO en el alfabeto de encantamientos; desde marcas[0] cada letra se voltea a su traducción."""
    paso = 7 * esc
    letras = [(c, i, j) for j, r in enumerate(renglones) for i, c in enumerate(r)]
    n = sum(c != " " for c, *_ in letras)
    gl = {c: (_sga(c, esc, (190, 130, 255)) if c.isalpha() else tx(c, esc, (190, 130, 255), False), tx(c, esc, AMARILLO)) for c, *_ in letras if c != " "}
    an = max(max(len(r) for r in renglones) * paso, tx(titulo_, 6).width if titulo_ else 0) + 140
    P = panel(an, len(renglones) * 12 * esc + (110 if titulo_ else 40) + 50, 242)
    if titulo_:
        t = tx(titulo_, 6, GRIS); P.alpha_composite(t, ((an - t.width) // 2, 28))
    pp = placa_tx(pie, 6, BLANCO) if pie else None
    y0 = 110 if titulo_ else 50

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .25, .3)
        p, t0, q = P.copy(), _m(marcas, 0, 1.5), 0
        for c, i, j in letras:
            if c == " ":
                continue
            v = clamp((dt - t0 - dur_letras * q / n) / .22)       # 0 = glifo · .5 = de canto · 1 = letra
            q += 1
            g = gl[c][0] if v < .5 else gl[c][1]
            w = max(1, int(g.width * abs(1 - 2 * v)))
            x0 = (an - len(renglones[j]) * paso) / 2
            pon(p, g if w == g.width else g.resize((w, g.height), Image.NEAREST), x0 + (i + .5) * paso, y0 + j * 12 * esc + 4 * esc)
        pon(im, p, W / 2, H * y, a)
        if pp:
            pon(im, pp, W / 2, H * y + P.height / 2 + 50, a * suave((dt - t0 - dur_letras) / .3))
        return bgra(im)
    return fn


if __name__ == "__main__":                                        # hoja de prueba sobre un clip: python nucleo/mg_mc_mobs.py <fondo.jpg> <salida.jpg>
    fondo = Image.open(sys.argv[1]).convert("RGBA").resize((W, H))
    ORD = ["phantom", "creeper", "strider", "zombie", "parrot", "iron_golem", "ghast", "creaking", "rabbit", "warden", "ravager", "axolotl", "enderman"]
    pr = [(puesto(9, "The Parrot", ORD), 2, 4, []), (puesto(13, "The Phantom", ORD), 2, 4, []),
          (onda([("mob/pillager/death1.ogg", 1, "PILLAGER", "white_concrete"), ("mob/pillager/death1.ogg", .7, "PILLAGER, SLOWED", "red_concrete")],
                titulo_="SAME FILE"), 2.4, 6, [.2, 1.6]),
          (onda([("mob/ghast/affectionate_scream.ogg", 1, "GHAST", "pink_concrete")]), .7, 3, [.2]),
          (receta([(0, "block/oak_leaves.png", "DEAD LEAVES"), (1, "item/stick.png", "TWIGS"), (4, "item/bone.png", "TEETH")],
                  "item/creaking_spawn_egg.png", "THE CREAKING"), 5, 8, [.4, 1, 2, 4]),
          (traduce(["THE AXOLOTLS", "ARE NOT WHAT", "THEY SEEM"], "MINECRAFT LAUNCHER - PATCH NOTES"), 2.9, 7, [1.5])]
    S = Image.new("RGB", (1280, 360 * 3))
    for i, (f, t, d_, m) in enumerate(pr):
        c = fondo.copy(); c.alpha_composite(Image.fromarray(f(t, d_, m)[..., [2, 1, 0, 3]]))
        S.paste(c.convert("RGB").resize((640, 360)), (i % 2 * 640, i // 2 * 360))
    S.save(sys.argv[2], quality=90)
