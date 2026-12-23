# -*- coding: utf-8 -*-
"""Animaciones 2D NUEVAS de mc_pack_seed (Mapped in Blocks, 23-dic-2026; §R48).
Van aparte porque el Ajolote está ampliando nucleo/mg_mc.py: se fusionan en mg_mc.py cuando él entregue su kit.
Mismo acabado del canal: letra del juego (letra.py), texturas del jar, paneles opacos con halo (§R72).

- busqueda(...)  barra de BOINC que recorre 2^48 semillas; % y candidatos suben; al final, la ALARMA en el último 5 % y la semilla.
- embudo(...)    los filtros de la cacería: 281,474,976,710,656 → 700,000 → 1, cada piso en bloques que se estrechan.
- casilla(...)   la pantalla «Create New World»: la casilla vacía de la semilla con su texto gris, que se ilumina y se vuelve LA semilla.
- pasto(...)     cuadrícula de pasto con la textura girada según su posición: unos bloques se marcan y salen las coordenadas.
"""
import os
import sys

from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import mg_mc as MC  # noqa: E402  (solo se LEEN sus utilidades: nada de aquí cambia mg_mc.py)

W, H = MC.W, MC.H
lienzo, pon, halo, tx, env, suave, clamp, bgra, panel, placa_tx, textura, _m = (
    MC.lienzo, MC.pon, MC.halo, MC.tx, MC.env, MC.suave, MC.clamp, MC.bgra, MC.panel, MC.placa_tx, MC.textura, MC._m)
AMARILLO, BLANCO, GRIS, VERDE, ROJO, AQUA = MC.AMARILLO, MC.BLANCO, MC.GRIS, MC.VERDE, MC.ROJO, MC.AQUA


def _num(n):
    return f"{int(n):,}"


def busqueda(total=2 ** 48, titulo_="MINECRAFT@HOME · SEARCHING EVERY SEED", hallazgo=.953, semilla="3257840388504953787",
             voluntarios=3700, y=.44, ancho=1500, dur_barra=3.2, esc=4):
    """barra estilo BOINC (bloques de esmeralda que se llenan) que recorre las 2^48 semillas; el contador de revisadas y de
    voluntarios sube; marca 0 = arranca la barra; marca 1 = LA ALARMA: la barra se clava en `hallazgo`, parpadea en rojo
    «FOUND IN THE LAST 5%» y sale la semilla en oro."""
    esm, piedra = (textura(f"block/{b}.png") for b in ("emerald_block", "stone"))
    cab = placa_tx(titulo_, 5, AMARILLO)
    n = 30
    lado = ancho // n

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        t0, t_al = _m(marcas, 0, 0), _m(marcas, 1, None)
        alarma = t_al is not None and dt >= t_al
        f = clamp((dt - t0) / dur_barra) * (hallazgo if t_al is None else .9)
        if alarma:
            f = hallazgo
        fondo = panel(ancho + 80, 470)
        X0, Y0 = W / 2 - ancho / 2, H * y
        pon(im, fondo, W / 2, Y0 + 110, a)
        pon(im, cab, W / 2, Y0 - 70, a)
        llenos = f * n
        for i in range(n):
            tex = esm if i < int(llenos) else piedra
            b = tex.resize((lado - 4, lado - 4), Image.NEAREST)
            if i == int(llenos) and not alarma:                     # el bloque que se está llenando, a medias
                b = Image.blend(piedra.resize(b.size, Image.NEAREST), esm.resize(b.size, Image.NEAREST), llenos % 1)
            pon(im, b, X0 + i * lado, Y0, a, centro=False)
        col = ROJO if alarma and int(dt * 4) % 2 == 0 else BLANCO
        pon(im, halo(tx(f"{f * 100:5.1f}%", 7, col), 6, .8), W / 2 + ancho / 2 - 120, Y0 + lado + 55, a)
        pon(im, halo(tx(f"SEEDS CHECKED  {_num(total * f)}", 4, GRIS), 5, .8), X0 + 380, Y0 + lado + 55, a)
        vol = int(voluntarios * suave(clamp((dt - t0) / (dur_barra * .6))))
        pon(im, halo(tx(f"VOLUNTEERS  {_num(vol)}", 4, AQUA), 5, .8), X0 + 300, Y0 + lado + 110, a)
        if alarma:
            k = suave((dt - t_al) / .3)
            pon(im, halo(tx("FOUND IN THE LAST 5%", 6, ROJO), 7, .85), W / 2, Y0 + lado + 175, a * k)
            pon(im, halo(tx(semilla, 6, AMARILLO), 7, .85), W / 2, Y0 + lado + 245, a * suave((dt - t_al - .5) / .35))
        return bgra(im)
    return fn


def embudo(pisos, titulo_=None, y0=.20, alto_piso=150, ancho_max=1500, ancho_min=150, dur_paso=.9, esc=5):
    """embudo de filtros: `pisos` = [(numero, etiqueta, bloque), …] de arriba a abajo; cada piso es una losa de bloques que se
    angosta con el logaritmo del número y aparece en su marca (marca i, o cada dur_paso). El último brilla en oro."""
    import math
    texs = [textura(f"block/{b}.png") for _, _, b in pisos]
    cab = placa_tx(titulo_, 5, AMARILLO) if titulo_ else None
    lmax = math.log10(max(p[0] for p in pisos) + 1)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        if cab:
            pon(im, cab, W / 2, H * y0 - 80, a)
        for i, (num, etq, _) in enumerate(pisos):
            ti = _m(marcas, i, i * dur_paso)
            k = suave((dt - ti) / .35)
            if k <= 0:
                continue
            fr = math.log10(num + 1) / lmax
            ancho = int(ancho_min + (ancho_max - ancho_min) * fr)
            lado = 60
            nb = max(1, ancho // lado)
            yc = H * y0 + i * (alto_piso + 20)
            X0 = W / 2 - nb * lado / 2
            b = texs[i].resize((lado - 3, lado - 3), Image.NEAREST)
            for j in range(nb):
                pon(im, b, X0 + j * lado, yc - lado / 2 + (1 - k) * -30, a * k, centro=False)
            ultimo = i == len(pisos) - 1
            pon(im, halo(tx(_num(num), 6, AMARILLO if ultimo else BLANCO), 7, .85), W / 2, yc + lado / 2 + 34, a * k)
            pon(im, halo(tx(etq, 4, GRIS if not ultimo else AMARILLO), 5, .8), W / 2, yc + lado / 2 + 84, a * k)
        return bgra(im)
    return fn


def casilla(pista="Leave blank for a random seed", etiqueta_="Seed for the World Generator", final=None, x=.5, y=.46,
            ancho=1200, esc=4, titulo_="Create New World"):
    """la pantalla de crear mundo: título, la casilla de la semilla VACÍA con su texto gris y el cursor que parpadea.
    Marca 0 = la pista gris se ilumina (zoom suave y halo amarillo); marca 1 = la pista sube y se vuelve texto BLANCO tecleado
    (ya no es pista: es la semilla) y debajo sale `final` (p. ej. «= SEED OF THE 26.4 PANORAMA») en oro."""
    cab = MC.halo(tx(titulo_, 6, BLANCO), 6, .8)
    lab = tx(etiqueta_, 5, GRIS)
    alto = 84

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        t_luz, t_es = _m(marcas, 0, None), _m(marcas, 1, None)
        fondo = panel(ancho + 140, 420, 235)
        cx, cy = W * x, H * y
        pon(im, fondo, cx, cy, a)
        pon(im, cab, cx, cy - 150, a)
        pon(im, lab, cx - ancho / 2 + lab.width / 2, cy - 84, a)
        caja = Image.new("RGBA", (ancho, alto), (0, 0, 0, 255))
        d = ImageDraw.Draw(caja)
        luz = 0. if t_luz is None else suave((dt - t_luz) / .4)
        borde = tuple(int(160 + (255 - 160) * luz) if c < 2 else int(160 * (1 - luz) + 85 * luz) for c in range(3))
        d.rectangle((0, 0, ancho - 1, alto - 1), outline=borde + (255,), width=3)
        pon(im, caja, cx, cy, a)
        es = t_es is not None and dt >= t_es
        if not es:
            col = tuple(int(g + (AMARILLO[c] - g) * luz) for c, g in enumerate(GRIS))
            p = tx(pista, 5, col, sombra=False)
            if luz > 0:
                p = halo(p, 5, .5 * luz)
            pon(im, p, cx - ancho / 2 + 18 + p.width / 2, cy, a)
            if int(dt * 2) % 2 == 0 and luz == 0:
                pon(im, tx("_", 4, BLANCO), cx - ancho / 2 + 22, cy + 4, a)
        else:
            k = clamp((dt - t_es) / 1.2)
            vis = pista[:max(1, int(len(pista) * k))]
            p = tx(vis + ("_" if int(dt * 3) % 2 == 0 else ""), 5, BLANCO)
            pon(im, p, cx - ancho / 2 + 18 + p.width / 2, cy, a)
            if final and k >= 1:
                pon(im, halo(tx(final, 6, AMARILLO), 7, .85), cx, cy + 120, a * suave((dt - t_es - 1.2) / .35))
        return bgra(im)
    return fn


def pasto(cols=12, filas=6, marcados=((3, 2), (4, 2), (8, 4)), coords="X 61.48   Y 75   Z -68.73", lado=96, y=.45,
          titulo_="EVERY BLOCK'S GRASS IS ROTATED BY ITS POSITION", semilla=7, esc=4):
    """cuadrícula de pasto (grass_block_top teñido) con cada bloque girado 0/90/180/270° según su posición (pseudo-azar fijo);
    los bloques aparecen en ola; marca 0 = se marcan los `marcados` con contorno amarillo; marca 1 = sale la coordenada."""
    import random
    top = textura("block/grass_block_top.png")
    tinte = Image.new("RGBA", top.size, (124, 189, 107, 255))
    top = Image.composite(Image.blend(top, tinte, .0), top, top.getchannel("A"))
    g = top.convert("L")
    top = Image.merge("RGBA", (g.point(lambda v: int(v * 124 / 255)), g.point(lambda v: int(v * 189 / 255)),
                               g.point(lambda v: int(v * 107 / 255)), top.getchannel("A")))
    rnd = random.Random(semilla)
    giros = [[rnd.choice((0, 90, 180, 270)) for _ in range(cols)] for _ in range(filas)]
    base = top.resize((lado - 4, lado - 4), Image.NEAREST)
    fl = Image.new("RGBA", base.size, (0, 0, 0, 0))      # flecha que deja VER el giro (el ruido del pasto no lo muestra)
    dd = ImageDraw.Draw(fl)
    m = base.width
    dd.polygon([(m * .5, m * .2), (m * .72, m * .5), (m * .58, m * .5), (m * .58, m * .8), (m * .42, m * .8), (m * .42, m * .5),
                (m * .28, m * .5)], fill=(255, 255, 255, 150))
    base.alpha_composite(fl)
    caras = {r: base.rotate(r) for r in (0, 90, 180, 270)}
    cab = placa_tx(titulo_, 4, AMARILLO)

    def fn(dt, dur, marcas):
        im = lienzo()
        a = env(dt, dur, .3, .4)
        t_mar, t_xy = _m(marcas, 0, None), _m(marcas, 1, None)
        X0 = W / 2 - cols * lado / 2
        Y0 = H * y - filas * lado / 2
        pon(im, cab, W / 2, Y0 - 60, a)
        for r in range(filas):
            for c in range(cols):
                k = suave((dt - (r + c) * .04) / .25)
                pon(im, caras[giros[r][c]], X0 + c * lado, Y0 + r * lado + (1 - k) * 20, a * k, centro=False)
        if t_mar is not None and dt >= t_mar:
            d = ImageDraw.Draw(im)
            for i, (c, r) in enumerate(marcados):
                if dt >= t_mar + i * .25:
                    x0, y0 = X0 + c * lado - 2, Y0 + r * lado - 2
                    d.rectangle((x0, y0, x0 + lado, y0 + lado), outline=AMARILLO + (int(255 * a),), width=6)
        if t_xy is not None and dt >= t_xy:
            pon(im, halo(tx(coords, 6, AMARILLO), 8, .85), W / 2, Y0 + filas * lado + 70, a * suave((dt - t_xy) / .35))
        return bgra(im)
    return fn


def f3_punto(x, y, z, version="Minecraft Beta 1.7.3", dur_cuenta=1.4, esc=5, x0=24, y0=24):
    """pantalla F3 (como MC.f3, sin tocar mg_mc) con las TRES coordenadas de un lugar real: corren de 0 a (x, y, z) desde la
    marca 0 y se quedan quietas (sin temblor: es un punto cerca del origen)."""
    import numpy as _np
    from PIL import Image as _Im
    cab = MC.tx(f"{version} (60 fps, 0 chunk updates)", esc, MC.BLANCO)

    def fn(dt, dur, marcas):
        im = MC.lienzo()
        a = MC.env(dt, dur, .15, .3)
        k = MC.suave((dt - MC._m(marcas, 0, 0)) / dur_cuenta)
        lineas = [cab] + [MC.tx(f"{n}: {v * k:,.5f}", esc, MC.BLANCO) for n, v in (("x", x), ("y", y), ("z", z))]
        p = _Im.new("RGBA", (max(l.width for l in lineas) + 24, 12 + 11 * esc * len(lineas)), (0, 0, 0, 150))
        for i, l in enumerate(lineas):
            p.alpha_composite(l, (12, 6 + i * 11 * esc))
        MC.pon(im, p, x0, y0, a, centro=False)
        return MC.bgra(im)
    return fn
