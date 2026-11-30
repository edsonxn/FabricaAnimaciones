# -*- coding: utf-8 -*-
"""Prueba 2 (30-nov-2026): otro minuto de MG «documental de negocios», ahora con MAPAS.
1 globo que gira con rutas · 2 del mundo a México + estados por color · 3 ruta en camión sobre el relieve con odómetro ·
4 burbujas en el mapa + lupa · 5 carrera de barras · 6 pictograma de 100 latas · 7 cascada de costos con contador mecánico ·
8 documento con marcatextos y acercamiento. Datos DE EJEMPLO.
    python demo2.py | hoja | <n>
"""
import math
import os
import subprocess
import sys
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import mg_docu as D  # noqa: E402
from mg_docu import (AMARILLO, ACERO, AZUL_PANEL, BLANCO, CIAN, GRIS, HUESO, NARANJA, back, cl, eio, eo, lerp,  # noqa
                     seg)

PEG = os.path.join(RAIZ, "videos", "mpm_monster", "pegatinas")
DUR = 8.0
AZUL_RB = (70, 150, 220)
_CACHE = {}


def peg(n):
    return os.path.join(PEG, n + ".png")


def cam_a(px, py, zoom):
    """Parámetros de cámara de componer() para centrar el punto (px, py) con ese zoom."""
    cw, ch = D.W / zoom, D.H / zoom
    cx = cl((px - cw / 2) / max(1e-6, D.W - cw)) if zoom > 1.001 else .5
    cy = cl((py - ch / 2) / max(1e-6, D.H - ch)) if zoom > 1.001 else .5
    return cx, cy


def hud(Hd):
    """Capa fija encima de la cámara (títulos, tableros, leyendas)."""
    return Hd.im.convert("RGBa").resize((D.W, D.H), Image.BOX).convert("RGBA")


def mascara_mx():
    """Rejilla lon/lat de México (para pintar de naranja los puntos del globo que caen en México)."""
    if "mx" not in _CACHE:
        m = Image.new("L", (360, 200), 0)
        dm = ImageDraw.Draw(m)
        for _, rings in D.estados_mx():
            for r in rings:
                dm.polygon([((lon + 120) * 10, (34 - lat) * 10) for lon, lat in r], fill=255)
        _CACHE["mx"] = np.asarray(m)
    return _CACHE["mx"]


# =========================================================== 1 · globo que gira + rutas
def esc_globo(L, t):
    D.kicker(L, 110, 120, "DE MONTERREY AL CONTINENTE", t, .3)
    u = eio(seg(t, 0, 4.6))
    lat0, lon0 = lerp(2, 16, u), lerp(-170, -84, u)
    R = lerp(300, 395, eo(seg(t, 0, 1.4)))
    cx, cy = 960, 575
    L.circulo(cx, cy, R + 5, borde=CIAN, w=5, a=120, g=True)
    L.circulo(cx, cy, R, fill=(10, 30, 52))
    for i in range(1, 7):
        L.circulo(cx - R * .16 * i / 6, cy - R * .2 * i / 6, R * (1 - i * .13), fill=(34, 78, 120), a=16)
    # retícula del globo
    for lon in range(-180, 180, 20):
        la = np.arange(-80, 81, 4.0)
        x, y, z = D.orto(la, np.full_like(la, lon), lat0, lon0)
        tramo = []
        for xi, yi, zi in zip(x, y, z):
            if zi > 0:
                tramo.append((cx + R * xi, cy - R * yi))
            elif tramo:
                L.linea(tramo, CIAN, 1, 26, puntas=False)
                tramo = []
        L.linea(tramo, CIAN, 1, 26, puntas=False)
    for lat in range(-60, 81, 20):
        lo = np.arange(-180, 181, 4.0)
        x, y, z = D.orto(np.full_like(lo, lat), lo, lat0, lon0)
        tramo = []
        for xi, yi, zi in zip(x, y, z):
            if zi > 0:
                tramo.append((cx + R * xi, cy - R * yi))
            elif tramo:
                L.linea(tramo, CIAN, 1, 26, puntas=False)
                tramo = []
        L.linea(tramo, CIAN, 1, 26, puntas=False)
    P = D.puntos_latlon(1.4)
    x, y, z = D.orto(P[:, 0], P[:, 1], lat0, lon0)
    mx = mascara_mx()
    kmx = eo(seg(t, 1.0, 1.8))
    for (la, lo), xi, yi, zi in zip(P, x, y, z):
        if zi <= 0:
            continue
        en_mx = -120 < lo < -84 and 14 < la < 34 and mx[min(199, int((34 - la) * 10)), min(359, int((lo + 120) * 10))]
        col = D.mezcla((100, 170, 216), NARANJA, kmx) if en_mx else (100, 170, 216)
        L.circulo(cx + R * xi, cy - R * yi, 1.6 + 1.6 * zi, fill=col, a=50 + 190 * zi)
    origen = (25.67, -100.31)
    destinos = [("LOS ÁNGELES", 34.05, -118.24), ("NUEVA YORK", 40.71, -74.0), ("BOGOTÁ", 4.71, -74.07),
                ("LIMA", -12.05, -77.04), ("SÃO PAULO", -23.55, -46.63), ("MADRID", 40.42, -3.70)]
    for i, (nom, la, lo) in enumerate(destinos):
        t0 = 3.0 + i * .32
        v = eio(seg(t, t0, t0 + 1.1))
        if v <= 0:
            continue
        gc, om = D.gran_circulo(origen, (la, lo), 70)
        pts = []
        for j, (pla, plo) in enumerate(gc):
            h = 1 + .22 * om * math.sin(math.pi * j / 70)
            xx, yy, zz = D.orto(np.array([pla]), np.array([plo]), lat0, lon0)
            pts.append((cx + R * h * float(xx[0]), cy - R * h * float(yy[0]), float(zz[0])))
        vis = [(a, b) for a, b, c in pts if c > -.08]
        tr = D.parcial(vis, v)
        L.linea(tr, AMARILLO, 3.2, 240, g=True)
        if v < 1:
            L.circulo(*tr[-1], 6, fill=BLANCO, g=True)
        else:
            r = seg(t, t0 + 1.1, t0 + 1.8)
            L.circulo(*vis[-1], 6 + 26 * r, borde=AMARILLO, w=3, a=220 * (1 - r))
            L.circulo(*vis[-1], 6, fill=AMARILLO)
            ul = eo(seg(t, t0 + 1.1, t0 + 1.5))
            L.texto(vis[-1][0] + 12, vis[-1][1] - 14, nom, 22, BLANCO, "lm", 240 * ul, "SemiBold")
    ox, oy, oz = D.orto(np.array([origen[0]]), np.array([origen[1]]), lat0, lon0)
    k = back(seg(t, 2.2, 2.7))
    if oz[0] > 0 and k > .05:
        px, py = cx + R * float(ox[0]), cy - R * float(oy[0])
        L.circulo(px, py, 9 * k, fill=NARANJA, g=True)
        L.pastilla(px - 20, py + 42, "MONTERREY", 24, esc=k)
    return dict(zoom=lerp(1.0, 1.06, eio(seg(t, 3, DUR))), fuente_txt="PRUEBA 09 · Globo que gira · rutas de gran círculo")


# =========================================================== 2 · del mundo a México + estados por color
_rng = np.random.default_rng(5)
_VAL_EDO = {}


def valor_edo(nombre, lat):
    if nombre not in _VAL_EDO:
        _VAL_EDO[nombre] = float(np.clip(.25 + (lat - 17) / 16 * .55 + _rng.normal(0, .14), .05, .97))
    return _VAL_EDO[nombre]


def color_val(v):
    return D.mezcla((34, 74, 112), NARANJA, v / .7) if v < .7 else D.mezcla(NARANJA, AMARILLO, (v - .7) / .3)


def esc_mexico(L, t):
    z = eio(seg(t, .2, 2.6))
    k = math.exp(lerp(math.log(5.2), math.log(44), z))
    P = D.Proy(lerp(12, 23.6, z), lerp(-15, -101.5, z), k, 960, 560)
    kd = 1 - seg(t, 1.3, 2.2)
    if kd > 0:
        pts = D.puntos_latlon(1.4)
        for la, lo in pts:
            x, y = P(la, lo)
            if -10 < x < 1930 and -10 < y < 1090:
                L.circulo(x, y, 2.2 + k * .025, fill=(100, 170, 216), a=170 * kd)
    edos = D.estados_mx()
    ke = eo(seg(t, 1.2, 2.2))
    if ke > 0:
        orden = sorted(range(len(edos)), key=lambda i: -np.mean([p[1] for p in edos[i][1][0]]))
        rango = {i: r for r, i in enumerate(orden)}
        for i, (nom, rings) in enumerate(edos):
            lat_m = float(np.mean([p[1] for p in rings[0]]))
            v = valor_edo(nom, lat_m)
            uc = eo(seg(t, 3.0 + rango[i] * .075, 3.4 + rango[i] * .075))
            col = D.mezcla(AZUL_PANEL, color_val(v), uc)
            dy = 0
            if nom == "Nuevo León":
                dy = -10 * back(seg(t, 5.8, 6.3))
            for r in rings:
                pp = [(x, y + dy) for x, y in P.anillo(r)]
                if len(pp) > 2:
                    L.poli(pp, col, 240 * ke)
                    L.linea(pp + [pp[0]], CIAN if uc < .5 else (20, 30, 40), 1.3, 110 * ke, puntas=False)
        # Nuevo León resaltado
        kh = seg(t, 5.8, 6.2)
        if kh > 0:
            for nom, rings in edos:
                if nom == "Nuevo León":
                    for r in rings:
                        pp = [(x, y - 10 * back(seg(t, 5.8, 6.3))) for x, y in P.anillo(r)]
                        L.linea(pp + [pp[0]], AMARILLO, 4, 255 * kh, g=True, puntas=False)
            ax, ay = P(25.6, -99.9)
            ay -= 10
            ul = eo(seg(t, 6.0, 6.5))
            L.linea(D.parcial([(ax, ay), (ax + 90, ay - 120), (ax + 230, ay - 120)], ul), AMARILLO, 3, 255)
            L.circulo(ax, ay, 6, fill=AMARILLO, a=255 * kh)
            L.pastilla(ax + 240, ay - 120, "NUEVO LEÓN · 1.º LUGAR", 30, ancla="l", esc=back(seg(t, 6.4, 6.8)))
    # leyenda
    Hd = D.Lienzo()
    ul = eo(seg(t, 3.0, 3.6))
    if ul > 0:
        x0, y0 = 150, 900
        Hd.rect(x0 - 30, y0 - 80, x0 + 390, y0 + 60, 14, fill=AZUL_PANEL, a=200 * ul)
        Hd.texto(x0, y0 - 40, "LATAS POR HABITANTE", 22, HUESO, "lm", 230 * ul, "SemiBold", track=2)
        for j in range(60):
            Hd.rect(x0 + j * 6, y0 - 8, x0 + j * 6 + 7, y0 + 8, 0, fill=color_val(j / 59), a=255 * ul * (j / 59 <= ul))
        Hd.texto(x0, y0 + 30, "MENOS", 18, GRIS, "lm", 220 * ul, "SemiBold")
        Hd.texto(x0 + 360, y0 + 30, "MÁS", 18, GRIS, "rm", 220 * ul, "SemiBold")
    D.kicker(Hd, 110, 120, "¿DÓNDE SE TOMA MÁS?", t, 1.6)
    nx, ny = P(25.6, -99.9)
    zf = eio(seg(t, 5.6, 7.4))
    cx, cy = cam_a(lerp(960, nx + 120, zf), lerp(540, ny - 40, zf), 1 + .12 * zf)
    return dict(zoom=1 + .12 * zf, cx=cx, cy=cy, encima=hud(Hd), fuente_txt="PRUEBA 10 · Del mundo a México · estados por color · datos de ejemplo")


# =========================================================== 3 · ruta en camión sobre el relieve + odómetro
RUTA = [("MONTERREY", 25.67, -100.31), ("SALTILLO", 25.42, -101.0), ("MATEHUALA", 23.65, -100.64),
        ("SAN LUIS POTOSÍ", 22.15, -100.98), ("QUERÉTARO", 20.59, -100.39), ("CDMX", 19.43, -99.13)]


def base_ruta():
    if "ruta" not in _CACHE:
        P = D.Proy(22.55, -100.4, 118, 960, 560)
        B = D.Lienzo()
        D.pegar_relieve(B, P)
        for _, rings in D.estados_mx():
            for r in rings:
                pp = P.anillo(r)
                B.linea(pp + [pp[0]], HUESO, 1.2, 60, puntas=False)
        pts = D.catmull([P(la, lo) for _, la, lo in RUTA], 18)
        acc = D._largos(pts)
        us = []
        for _, la, lo in RUTA:
            x, y = P(la, lo)
            j = min(range(len(pts)), key=lambda q: (pts[q][0] - x) ** 2 + (pts[q][1] - y) ** 2)
            us.append(acc[j] / acc[-1])
        _CACHE["ruta"] = (B.im, pts, us)
    return _CACHE["ruta"]


def esc_ruta(L, t):
    base, pts, us = base_ruta()
    L.im.alpha_composite(base)
    L.discontinua(D.parcial(pts, eo(seg(t, .3, 1.3))), BLANCO, 2.5, 120, tramo=12, hueco=10)
    u = D.eio(seg(t, 1.2, 7.0)) * .97 + .03 * seg(t, 1.2, 7.0)
    hecho = D.parcial(pts, u)
    if len(hecho) > 1:
        L.linea(hecho, ACERO, 11, 170)
        L.linea(hecho, NARANJA, 6, 255, g=True)
    for i, (nom, la, lo) in enumerate(RUTA):
        x, y = D.punto_en(pts, us[i])
        pas = u >= us[i] - .002
        k = back(seg(t, .4 + i * .12, .8 + i * .12))
        L.circulo(x, y, 9 * k, fill=AMARILLO if pas else BLANCO)
        L.circulo(x, y, 4 * k, fill=ACERO)
        if pas:
            r = seg(t, 1.2 + 5.8 * us[i], 1.9 + 5.8 * us[i]) if i else seg(t, 1.2, 1.9)
            L.circulo(x, y, 9 + 30 * r, borde=AMARILLO, w=3, a=230 * (1 - r))
        der = i % 2 == 0
        L.texto(x + (20 if der else -20), y, nom, 24, BLANCO if pas else HUESO, "lm" if der else "rm", 255 * cl(k), "SemiBold")
    tx, ty = hecho[-1]
    pul = (t * 1.5) % 1
    L.circulo(tx, ty, 26 + 24 * pul, borde=BLANCO, w=3, a=160 * (1 - pul))
    L.circulo(tx, ty, 26, fill=BLANCO, g=True)
    D.icono(L, "camion", tx, ty - 3, 38, col=NARANJA)
    zf = eio(seg(t, .6, 2.0)) * (1 - .55 * eio(seg(t, 6.9, 7.9)))
    zoom = 1 + .32 * zf
    cx, cy = cam_a(lerp(960, tx, zf), lerp(540, ty, zf), zoom)
    # tablero fijo (no se mueve con la cámara)
    Hd = D.Lienzo()
    D.kicker(Hd, 110, 120, "DE MONTERREY A LA CDMX EN CAMIÓN", t, .2)
    up = eo(seg(t, .5, 1.0))
    x0, y0 = 1300, 70
    Hd.rect(x0, y0 + (1 - up) * -20, x0 + 540, y0 + 200, 16, fill=AZUL_PANEL, borde=CIAN, w=1.5, a=225 * up, ab=90 * up)
    Hd.texto(x0 + 28, y0 + 42, "DISTANCIA", 20, CIAN, "lm", 230 * up, "SemiBold", track=3)
    Hd.texto(x0 + 512, y0 + 50, f"{910 * u:,.0f} km", 46, BLANCO, "rm", 255 * up)
    Hd.linea([(x0 + 24, y0 + 100), (x0 + 516, y0 + 100)], CIAN, 1, 70 * up, puntas=False)
    h = 10.5 * u
    Hd.texto(x0 + 28, y0 + 142, "AL VOLANTE", 20, CIAN, "lm", 230 * up, "SemiBold", track=3)
    Hd.texto(x0 + 512, y0 + 150, f"{int(h)} h {int((h % 1) * 60):02d} min", 46, AMARILLO, "rm", 255 * up)
    return dict(zoom=zoom, cx=cx, cy=cy, encima=hud(Hd), fuente_txt="PRUEBA 11 · Ruta sobre el relieve · la cámara sigue al camión · odómetro")


# =========================================================== 4 · burbujas en el mapa + lupa
CIUDADES = [("CDMX", 19.43, -99.13, 14), ("MONTERREY", 25.67, -100.31, 9), ("GUADALAJARA", 20.67, -103.35, 7),
            ("PUEBLA", 19.04, -98.2, 5), ("LEÓN", 21.12, -101.68, 5), ("TOLUCA", 19.28, -99.66, 4),
            ("TIJUANA", 32.51, -117.04, 4), ("VERACRUZ", 19.17, -96.13, 4), ("QUERÉTARO", 20.59, -100.39, 4),
            ("MÉRIDA", 20.97, -89.62, 3), ("HERMOSILLO", 29.07, -110.96, 3), ("CULIACÁN", 24.8, -107.39, 3),
            ("CHIHUAHUA", 28.63, -106.07, 3), ("S. L. POTOSÍ", 22.15, -100.98, 3)]
PMX = D.Proy(23.8, -102.2, 38, 800, 560)


def base_burbujas():
    if "burb" not in _CACHE:
        B = D.Lienzo()
        for _, rings in D.estados_mx():
            for r in rings:
                pp = PMX.anillo(r)
                if len(pp) > 2:
                    B.poli(pp, AZUL_PANEL, 245)
                    B.linea(pp + [pp[0]], CIAN, 1.2, 80, puntas=False)
        rng = np.random.default_rng(9)
        cx, cy = PMX(19.43, -99.13)
        _CACHE["burb_plantas"] = [(cx + rng.normal(0, 9), cy + rng.normal(0, 7)) for _ in range(14)]
        _CACHE["burb"] = B.im
    return _CACHE["burb"]


def esc_burbujas(L, t):
    base = base_burbujas()
    ub = eo(seg(t, 0, .6))
    if ub >= 1:
        L.im.alpha_composite(base)
    else:
        arr = np.asarray(base).copy()
        arr[..., 3] = (arr[..., 3] * ub).astype(np.uint8)
        L.im.alpha_composite(Image.fromarray(arr))
    D.kicker(L, 110, 120, "PLANTAS EMBOTELLADORAS", t, .2)
    for i, (nom, la, lo, v) in enumerate(CIUDADES):
        x, y = PMX(la, lo)
        k = back(seg(t, .6 + i * .1, 1.1 + i * .1))
        if k <= .02:
            continue
        r = 9 * math.sqrt(v) * k
        apaga = 1 - .88 * seg(t, 4.0, 4.6) * (nom in ("CDMX", "TOLUCA", "PUEBLA"))
        L.circulo(x, y, r, fill=NARANJA, a=150 * apaga)
        L.circulo(x, y, r, borde=BLANCO, w=2, a=230 * apaga)
        if v >= 5:
            L.texto(x, y + 1, str(v), 22 if v < 10 else 26, BLANCO, "mm", 255 * cl(k) * apaga)
    for x, y in _CACHE["burb_plantas"]:
        L.circulo(x, y, 1.8, fill=AMARILLO, a=255 * seg(t, 4.0, 4.6), g=True)
    # top 3 con conectores al panel
    for j, (nom, la, lo, v) in enumerate(CIUDADES[:3]):
        x, y = PMX(la, lo)
        y_c = 380 + j * 130
        uc = eio(seg(t, 2.4 + j * .25, 3.2 + j * .25))
        c = D.bezier((x + 9 * math.sqrt(v), y), (x + 300, y), (1460 - 260, y_c), (1460, y_c))
        L.linea(D.parcial(c, uc), CIAN, 2.5, 200)
        k = back(seg(t, 3.0 + j * .25, 3.5 + j * .25))
        if k > .05:
            L.rect(1460, y_c - 46 * k, 1460 + 380 * k, y_c + 46 * k, 14, fill=AZUL_PANEL, borde=CIAN, w=1.5, ab=120)
            L.texto(1490, y_c, f"{j + 1}.", 34, AMARILLO, "lm", 255 * cl(k))
            L.texto(1540, y_c, nom, 32, BLANCO, "lm", 255 * cl(k))
            L.texto(1460 + 360 * k, y_c, f"{v}", 40, NARANJA, "rm", 255 * cl(k))
    # lupa sobre el Valle de México
    ul = eio(seg(t, 4.3, 5.3))
    if ul > 0:
        dx, dy = PMX(19.43, -99.13)
        lx, ly = lerp(1250, dx + 6, ul), lerp(1150, dy + 4, ul)
        rl, zl = 150, 3.2
        src = rl / zl
        crop = L.im.crop((int((lx - src) * D.S), int((ly - src) * D.S), int((lx + src) * D.S), int((ly + src) * D.S)))
        crop = crop.resize((int(2 * rl * D.S), int(2 * rl * D.S)), Image.LANCZOS)
        fondo = Image.new("RGBA", crop.size, (16, 40, 66, 255))
        fondo.alpha_composite(crop)
        m = Image.new("L", crop.size, 0)
        ImageDraw.Draw(m).ellipse((0, 0, crop.width - 1, crop.height - 1), fill=255)
        fondo.putalpha(m)
        hx, hy = lx + rl * .72, ly + rl * .72
        L.linea([(hx, hy), (hx + 110, hy + 110)], (40, 46, 52), 26)
        L.linea([(hx, hy), (hx + 110, hy + 110)], NARANJA, 16)
        L.im.alpha_composite(fondo, (int((lx - rl) * D.S), int((ly - rl) * D.S)))
        L.circulo(lx, ly, rl, borde=BLANCO, w=9, g=True)
        L.pastilla(lx, ly - rl - 44, "VALLE DE MÉXICO · 14 PLANTAS", 28, esc=back(seg(t, 5.3, 5.8)))
    return dict(zoom=lerp(1.0, 1.05, eio(seg(t, 0, DUR))), fuente_txt="PRUEBA 12 · Burbujas en el mapa · conectores · lupa · datos de ejemplo")


# =========================================================== 5 · carrera de barras
MARCAS = [("MONSTER", NARANJA, "monster_lata", [2.0, 2.2, 2.5, 2.7, 3.0, 3.3, 3.7, 4.1, 4.6, 5.5, 6.3, 7.1, 7.5]),
          ("RED BULL", AZUL_RB, None, [4.2, 4.5, 4.8, 5.0, 5.3, 5.6, 5.9, 6.1, 6.3, 6.6, 6.9, 7.0, 7.2]),
          ("CELSIUS", AMARILLO, None, [.05, .07, .1, .15, .2, .3, .4, .5, .7, 1.0, 1.6, 2.6, 3.4]),
          ("BANG", (190, 90, 210), "bang_lata", [0, 0, .05, .1, .3, .6, 1.0, 1.5, 1.7, 1.2, .8, .5, .4]),
          ("NOS", (60, 200, 160), "nos_lata", [.6, .7, .75, .8, .85, .9, .9, .95, 1.0, 1.0, 1.05, 1.1, 1.1]),
          ("ROCKSTAR", (200, 205, 210), None, [1.2, 1.3, 1.35, 1.4, 1.45, 1.5, 1.5, 1.4, 1.3, 1.2, 1.1, 1.0, .9])]


def _val(i, anio):
    s = MARCAS[i][3]
    p = cl((anio - 2012) / 12) * 12
    j = min(11, int(p))
    return lerp(s[j], s[j + 1], p - j)


def _rangos(anio):
    vals = [_val(i, anio) for i in range(len(MARCAS))]
    orden = sorted(range(len(MARCAS)), key=lambda i: -vals[i])
    return {i: r for r, i in enumerate(orden)}, vals


def esc_carrera(L, t):
    D.kicker(L, 110, 120, "VENTAS DE ENERGÉTICAS · MILES DE MILLONES DE DÓLARES", t, .1)
    anio = 2012 + 12 * seg(t, .9, 6.9)
    _, vals = _rangos(anio)
    pos = np.zeros(len(MARCAS))
    for q in range(8):                               # posición suavizada (las barras se rebasan sin saltar)
        rg, _ = _rangos(2012 + 12 * seg(t - q * .05, .9, 6.9))
        for i in rg:
            pos[i] += rg[i] / 8
    vmax = max(vals) * 1.12
    X0, X1 = 360, 1500
    for paso in (1, 2):
        wgt = cl(1 - abs(math.log(vmax / paso / 4.5)) / .8)
        v = paso
        while v < vmax and wgt > .02:
            x = X0 + v / vmax * (X1 - X0)
            L.linea([(x, 250), (x, 930)], CIAN, 1, 40 * wgt, puntas=False)
            L.texto(x, 228, f"{v:g}", 20, GRIS, "mm", 220 * wgt, "SemiBold")
            v += paso
    for i, (nom, col, img, _) in enumerate(MARCAS):
        y = 300 + pos[i] * 108
        k = eo(seg(t, .3 + i * .08, .8 + i * .08))
        w = (X1 - X0) * vals[i] / vmax * k
        L.rect(X0, y - 34, X0 + max(8, w), y + 34, 10, fill=col, a=235)
        L.texto(X0 - 22, y, nom, 30, BLANCO, "rm", 255 * k)
        ex = X0 + max(8, w)
        L.circulo(ex, y, 40, fill=(14, 30, 48), a=255 * k)
        L.circulo(ex, y, 40, borde=col, w=4, a=255 * k)
        if img:
            L.pegar(peg(img), ex, y, h=62, a=k)
        else:
            L.texto(ex, y + 1, nom[0], 34, col, "mm", 255 * k)
        L.texto(ex + 54, y, f"{vals[i]:.1f}", 32, BLANCO, "lm", 255 * k)
    ua = eo(seg(t, .5, 1.0))
    L.texto(1840, 940, f"{int(anio)}", 190, BLANCO, "rs", 80 * ua)
    return dict(zoom=1.0, fuente_txt="PRUEBA 13 · Carrera de barras · se rebasan · eje que se reescala · datos de ejemplo")


# =========================================================== 6 · pictograma: de cada 100 latas
CATS = [(38, "MONSTER", NARANJA), (35, "RED BULL", AZUL_RB), (12, "CELSIUS", AMARILLO), (15, "OTRAS", (120, 136, 156))]


def lata(L, cx, cy, s, col, a=255):
    L.rect(cx - 15 * s, cy - 22 * s, cx + 15 * s, cy + 24 * s, 6 * s, fill=col, a=a)
    L.rect(cx - 13 * s, cy - 27 * s, cx + 13 * s, cy - 19 * s, 3 * s, fill=D.mezcla(col, BLANCO, .45), a=a)
    L.rect(cx - 9 * s, cy - 14 * s, cx - 4 * s, cy + 16 * s, 2 * s, fill=BLANCO, a=a * .22)


def esc_waffle(L, t):
    D.palabras(L, 960, 150, "DE CADA 100 LATAS QUE SE VENDEN…", 58, t, .1)
    gx0, gy0, cw, ch = 330, 250, 58, 66
    cat_de = []
    for n, *_ in CATS:
        cat_de += [len(cat_de) and cat_de[-1] + 0 or 0] * 0
    idx_cat = []
    for c, (n, _, _) in enumerate(CATS):
        idx_cat += [c] * n
    brinca = seg(t, 5.6, 6.0)
    for q in range(100):
        r, c = divmod(q, 10)
        x, y = gx0 + c * cw + cw / 2, gy0 + r * ch + ch / 2
        k = back(seg(t, .4 + (r + c) * .03, .8 + (r + c) * .03))
        if k <= .02:
            continue
        cat = idx_cat[q]
        n_prev = sum(CATS[j][0] for j in range(cat))
        tf = 1.9 + cat * .8 + (q - n_prev) * .012
        uf = eo(seg(t, tf, tf + .25))
        pop = 1 + .18 * math.sin(math.pi * seg(t, tf, tf + .3))
        col = D.mezcla((52, 72, 94), CATS[cat][2], uf)
        a = 255
        dy = 0
        if brinca > 0:
            if cat == 0:
                dy = -14 * abs(math.sin(math.pi * cl((t - 5.6 - (r + c) * .02) * 2.2)))
            else:
                a = 255 * (1 - .62 * brinca)
        lata(L, x, y + dy, .95 * k * pop, col, a)
    for c, (n, nom, col) in enumerate(CATS):
        tf = 1.9 + c * .8
        u = eo(seg(t, tf, tf + .5))
        if u <= 0:
            continue
        y = 330 + c * 150
        cuenta = int(round(n * eo(seg(t, tf, tf + n * .012 + .25))))
        a = 255 * u * (1 - .55 * brinca * (c > 0))
        L.texto(1040 + (1 - u) * 40, y, f"{cuenta}", 110, col, "lm", a, g=(c == 0 and brinca > 0))
        L.texto(1250 + (1 - u) * 40, y - 18, nom, 40, BLANCO, "lm", a)
        L.texto(1250 + (1 - u) * 40, y + 26, "DE CADA 100", 22, HUESO, "lm", a * .9, "SemiBold", track=2)
    return dict(zoom=lerp(1.0, 1.04, eio(seg(t, 0, DUR))), fuente_txt="PRUEBA 14 · Pictograma de 100 latas · datos de ejemplo")


# =========================================================== 7 · cascada de costos + contador mecánico
COSTOS = [("ALUMINIO", 5.2), ("BEBIDA", 3.1), ("FÁBRICA", 2.4), ("TRANSPORTE", 2.8), ("PUBLICIDAD", 4.5),
          ("TIENDA", 8.0), ("IMPUESTOS", 5.6), ("GANANCIA", 3.4)]


def odometro(L, x, y, valor, tam=64):
    """Contador mecánico: cada dígito rueda en su casilla ($ 00.00)."""
    v100 = max(0.0, valor) * 100
    dig = 4
    tw, th = tam * .78, tam * 1.3
    L.texto(x - 22, y, "$", tam, AMARILLO, "rm")
    for p in range(dig - 1, -1, -1):
        col_i = dig - 1 - p
        xx = x + col_i * (tw + 8) + (16 if col_i >= 2 else 0)
        L.rect(xx, y - th / 2, xx + tw, y + th / 2, 8, fill=(12, 24, 38))
        base = 10 ** p
        d = int(v100 // base) % 10
        frac = v100 - math.floor(v100) if p == 0 else max(0.0, (v100 % base) - (base - 1))
        tile = Image.new("RGBA", (int(tw * D.S), int(th * D.S)), (0, 0, 0, 0))
        dt = ImageDraw.Draw(tile)
        f = D.F(tam, "Bold")
        for k_, dd in ((0, d), (1, (d + 1) % 10)):
            yy = (th / 2 + (k_ - frac) * th) * D.S
            dt.text((tw / 2 * D.S, yy), str(dd), font=f, fill=BLANCO + (255,), anchor="mm")
        L.im.alpha_composite(tile, (int(xx * D.S), int((y - th / 2) * D.S)))
        L.linea([(xx, y), (xx + tw, y)], ACERO, 2, 200, puntas=False)
        if col_i == 1:
            L.circulo(xx + tw + 12, y + th * .32, 4, fill=BLANCO)


def esc_cascada(L, t):
    D.palabras(L, 700, 150, "¿A DÓNDE VAN TUS $35?", 64, t, .1)
    base_y, esc_, x0, paso, ancho = 940, 17, 190, 172, 124
    cum = 0.0
    total_vis = 0.0
    tienda_pulso = seg(t, 5.9, 6.4)
    for i, (nom, v) in enumerate(COSTOS):
        t0 = .7 + i * .42
        k = back(seg(t, t0, t0 + .5))
        x = x0 + i * paso
        if k > .02:
            y_top = base_y - (cum + v) * esc_
            y_bot = base_y - cum * esc_
            caida = (1 - k) * -140
            col = AMARILLO if nom == "GANANCIA" else (AZUL_RB if nom != "TIENDA" else D.mezcla(AZUL_RB, NARANJA, tienda_pulso))
            L.rect(x, y_top + caida, x + ancho, y_bot + caida, 6, fill=col, a=255 * cl(k), g=(nom == "TIENDA" and tienda_pulso > 0))
            L.texto(x + ancho / 2, y_top + caida - 26, f"${v:.1f}", 28, BLANCO, "mm", 255 * cl(k))
            L.texto(x + ancho / 2, base_y + 34, nom, 20, HUESO, "mm", 255 * cl(k), "SemiBold")
            total_vis += v * eo(seg(t, t0, t0 + .45))
            if i < len(COSTOS) - 1:
                uc = eo(seg(t, t0 + .35, t0 + .6))
                L.discontinua([(x + ancho, y_top), (x + ancho + (paso - ancho) * uc, y_top)], HUESO, 2, 180, tramo=6, hueco=5)
        cum += v
    # barra total
    xt = x0 + len(COSTOS) * paso
    kt = eio(seg(t, 4.3, 5.1))
    if kt > 0:
        L.rect(xt, base_y - 35 * esc_ * kt, xt + ancho, base_y, 6, fill=NARANJA, g=True)
        L.texto(xt + ancho / 2, base_y - 35 * esc_ * kt - 28, "$35", 34, NARANJA, "mm", 255)
        L.texto(xt + ancho / 2, base_y + 34, "PRECIO", 20, BLANCO, "mm", 255, "SemiBold")
    L.linea([(x0 - 30, base_y), (xt + ancho + 30, base_y)], HUESO, 2, 200 * eo(seg(t, .2, .8)), puntas=False)
    uo = eo(seg(t, .3, .9))
    if uo > 0:
        L.rect(1410, 90, 1850, 260, 18, fill=AZUL_PANEL, borde=CIAN, w=1.5, a=230 * uo, ab=90 * uo)
        L.texto(1440, 122, "VAS SUMANDO", 20, CIAN, "lm", 230 * uo, "SemiBold", track=3)
        odometro(L, 1530, 195, total_vis, 58)
    L.pastilla(1050, 290, "LA TIENDA SE QUEDA MÁS QUE MONSTER", 30, esc=back(seg(t, 6.2, 6.7)))
    return dict(zoom=lerp(1.0, 1.05, eio(seg(t, 0, DUR))), cx=.5, cy=.55,
                fuente_txt="PRUEBA 15 · Cascada de costos · contador mecánico · datos de ejemplo")


# =========================================================== 8 · documento con marcatextos
DOC_CLAVE = ["La compañía no es dueña de plantas de llenado.", "Contrata a embotelladores externos que fabrican",
             "la mayoría de sus bebidas con sus recetas."]


def esc_documento(L, t):
    Lp = D.Lienzo()
    px0, py0, px1, py1 = 560, 90, 1360, 1150
    Lp.rect(px0, py0, px1, py1, 6, fill=(242, 238, 228))
    Lp.texto(px0 + 56, py0 + 70, "REPORTE ANUAL 2025", 40, (30, 32, 36), "lm")
    Lp.texto(px0 + 56, py0 + 112, "Formulario 10-K · Parte I · Negocio", 22, (110, 110, 110), "lm", 255, "Regular")
    Lp.linea([(px0 + 56, py0 + 140), (px1 - 56, py0 + 140)], (40, 40, 40), 2, 255, puntas=False)
    rng = np.random.default_rng(4)
    y = py0 + 190
    for j in range(5):
        w_ = 680 - (rng.integers(0, 220) if j == 4 else rng.integers(0, 40))
        Lp.rect(px0 + 56, y, px0 + 56 + w_, y + 13, 6, fill=(196, 192, 184))
        y += 34
    y += 24
    lin_y = []
    for j, s in enumerate(DOC_CLAVE):
        lin_y.append(y + 10)
        w_ = Lp.medir(s, 30, "Regular")[0]
        h_ = seg(t, 2.5 + j * .55, 3.0 + j * .55)
        if h_ > 0:
            Lp.rect(px0 + 50, y - 10, px0 + 62 + w_ * eio(h_), y + 32, 4, fill=(255, 214, 40), a=200)
        Lp.texto(px0 + 56, y + 10, s, 30, (34, 36, 40), "lm", 255, "Regular")
        y += 46
    y += 24
    for j in range(10):
        w_ = 680 - (rng.integers(0, 260) if j % 4 == 3 else rng.integers(0, 40))
        Lp.rect(px0 + 56, y, px0 + 56 + w_, y + 13, 6, fill=(196, 192, 184))
        y += 34
    ang = lerp(-12, -3, eo(seg(t, 0, 1.4)))
    oy = 900 * (1 - eo(seg(t, 0, 1.2)))
    rot = Lp.im.rotate(ang, resample=Image.BICUBIC)
    L.im.alpha_composite(rot, (0, int(oy * D.S)))

    def rp(x, y_):                 # punto del papel → pantalla (tras girar y subir)
        a = math.radians(ang)
        dx, dy = x - 960, y_ - 540
        return 960 + dx * math.cos(a) + dy * math.sin(a), 540 - dx * math.sin(a) + dy * math.cos(a) + oy
    fx, fy = rp(px0 + 56 + 330, lin_y[1])
    # globo con la conclusión, unido al renglón subrayado
    k = back(seg(t, 4.3, 4.8))
    if k > .05:
        ex, ey = rp(px0 + 56 + 640, lin_y[0] - 6)
        cx_, cy_ = fx + 300, fy - 250
        L.linea(D.parcial([(ex, ey), (cx_ - 20, cy_ + 40)], eo(seg(t, 4.2, 4.5))), NARANJA, 4, 255)
        L.rect(cx_ - 230 * k, cy_ - 70 * k, cx_ + 230 * k, cy_ + 70 * k, 16, fill=NARANJA, g=True)
        L.texto(cx_, cy_ - 20 * k, "MONSTER NO TIENE", 34 * k, BLANCO)
        L.texto(cx_, cy_ + 24 * k, "FÁBRICAS DE LLENADO", 34 * k, BLANCO)
    zi = eio(seg(t, 1.5, 2.7)) - .45 * eio(seg(t, 5.8, 7.2))
    zoom = 1 + .85 * zi
    cx, cy = cam_a(lerp(960, fx + 120, zi), lerp(540, fy - 90, zi), zoom)
    return dict(zoom=zoom, cx=cx, cy=cy, fuente_txt="PRUEBA 16 · Documento · acercamiento · marcatextos · texto de ejemplo")


ESCENAS = [esc_globo, esc_mexico, esc_ruta, esc_burbujas, esc_carrera, esc_waffle, esc_cascada, esc_documento]
TRANS = ["zoomin", "smoothleft", "radial", "slideup", "wipeleft", "smoothdown", "circleclose"]
TX = .6


def cuadro(i, t):
    L = D.Lienzo()
    cam = ESCENAS[i](L, t)
    return D.componer(L, t, **cam)


def render(i):
    os.makedirs(os.path.join(AQUI, "escenas2"), exist_ok=True)
    out = os.path.join(AQUI, "escenas2", f"escena_{i + 1}.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{D.W}x{D.H}", "-r", str(D.FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", out],
                         stdin=subprocess.PIPE)
    for f in range(int(DUR * D.FPS)):
        p.stdin.write(cuadro(i, f / D.FPS))
    p.stdin.close()
    p.wait()
    return out


def hoja(sel=None):
    tiempos = [1.0, 2.5, 4.0, 5.5, 7.0]
    idx = sel or range(len(ESCENAS))
    filas = [[Image.frombytes("RGB", (D.W, D.H), cuadro(i, tt)).resize((384, 216)) for tt in tiempos] for i in idx]
    hh = Image.new("RGB", (384 * len(tiempos), 216 * len(filas)))
    for r, fila in enumerate(filas):
        for c, im in enumerate(fila):
            hh.paste(im, (c * 384, r * 216))
    hh.save(os.path.join(AQUI, "hoja2.jpg"), quality=88)
    print("hoja2.jpg")


def unir(rutas):
    args, fc, prev = [], [], "[v0]"
    for i, r in enumerate(rutas):
        args += ["-i", r]
        fc.append(f"[{i}:v]setpts=PTS-STARTPTS,fps={D.FPS},settb=AVTB[v{i}]")
    largo = DUR
    for i in range(1, len(rutas)):
        tr = TRANS[i - 1]
        fc.append(f"{prev}[v{i}]xfade=transition={tr}:duration={TX}:offset={largo - TX:.3f}[x{i}]")
        largo += DUR - TX
        prev = f"[x{i}]"
    salida = os.path.join(AQUI, "demo2_mudo.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", ";".join(fc), "-map", prev, "-c:v", "libx264",
                    "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", salida], check=True)
    return salida


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "hoja":
        hoja([int(x) - 1 for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else None)
    elif arg.isdigit():
        print(render(int(arg) - 1))
    elif arg == "unir":
        print(unir([os.path.join(AQUI, "escenas2", f"escena_{i}.mp4") for i in range(1, 9)]))
    else:
        with Pool(8) as pool:
            rutas = pool.map(render, range(len(ESCENAS)))
        print(unir(rutas))
