# -*- coding: utf-8 -*-
"""Prueba 30-nov-2026: 1 minuto de MG «documental de negocios» (acabado tipo CNBC) con la identidad de Mil por Minuto.
8 escenas distintas de 8 s, unidas con transiciones. Datos DE EJEMPLO (es una prueba de estilo, no va a ningún video).
    python demo.py              → escenas/escena_N.mp4 en paralelo + demo_mg_docu.mp4
    python demo.py hoja         → hoja de cuadros (previews) sin render
    python demo.py 3            → solo la escena 3
"""
import math
import os
import subprocess
import sys
from multiprocessing import Pool

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import mg_docu as D  # noqa: E402
from mg_docu import (AMARILLO, ACERO, AZUL_PANEL, BLANCO, CIAN, GRIS, HUESO, NARANJA, ROJO, back, cl, eio, eo,  # noqa
                     lerp, seg)

PEG = os.path.join(RAIZ, "videos", "mpm_monster", "pegatinas")
DUR = 8.0


def peg(n):
    return os.path.join(PEG, n + ".png")


# =========================================================== 1 · gráfica de línea que se reescala sola
_rng = np.random.default_rng(11)
_N = 361
_ruido = np.cumsum(_rng.normal(0, .045, _N))
_ruido -= np.linspace(0, _ruido[-1], _N)
_logv = np.linspace(0, math.log(2000), _N) ** 1.0 + _ruido
_logv[180:215] -= np.sin(np.linspace(0, math.pi, 35)) * .55          # caída tipo 2008
_logv = _logv - _logv[0]
_logv = _logv / _logv[-1] * math.log(2000)
VAL = 1000 * np.exp(_logv)
PCT = (VAL / 1000 - 1) * 100


def esc_linea(L, t):
    X0, X1, Y0, Y1 = 230, 1690, 330, 900
    p = eio(seg(t, .7, 5.9))
    idx = max(1, int(p * (_N - 1)))
    m = PCT[:idx + 1].max()
    top = max(2500.0, m * 1.22)
    # retícula que se reescala: cada nivel aparece/desaparece según cuántas líneas caben
    for paso in (500, 1000, 2500, 5000, 10000, 25000, 50000):
        n_l = top / paso
        wgt = cl(1 - abs(math.log(n_l / 4.5)) / .9)
        if wgt <= .02:
            continue
        v = paso
        while v < top:
            y = Y1 - v / top * (Y1 - Y0)
            L.linea([(X0, y), (X1, y)], CIAN, 1.2, 38 * wgt, puntas=False)
            L.texto(X0 - 18, y, f"{v:,.0f} %", 22, GRIS, "rm", 230 * wgt, "SemiBold")
            v += paso
    ua = eo(seg(t, .2, .8))
    L.linea([(X0, Y1), (X0 + (X1 - X0) * ua, Y1)], HUESO, 2.5, 200, puntas=False)
    for i, an in enumerate(range(1994, 2025, 5)):
        x = X0 + (an - 1994) / 30 * (X1 - X0)
        u = eo(seg(t, .3 + i * .06, .7 + i * .06))
        L.texto(x, Y1 + 36 + (1 - u) * 14, str(an), 24, HUESO, "mm", 220 * u, "SemiBold")
        L.linea([(x, Y1), (x, Y1 + 10)], HUESO, 2, 180 * u, puntas=False)
    xs = X0 + np.arange(idx + 1) / (_N - 1) * (X1 - X0)
    ys = Y1 - PCT[:idx + 1] / top * (Y1 - Y0)
    pts = list(zip(xs.tolist(), ys.tolist()))
    # área con degradado bajo la línea
    capa, dc = L.capa()
    dc.polygon([(x * D.S, y * D.S) for x, y in pts + [(pts[-1][0], Y1), (X0, Y1)]], fill=(255, 255, 255, 255))
    grad = np.zeros((D.H * D.S, 1), np.float32)
    yy = np.arange(D.H * D.S) / D.S
    grad[:, 0] = np.clip((Y1 - yy) / (Y1 - Y0), 0, 1) ** 1.3 * 110
    arr = np.asarray(capa).copy()
    arr[..., 0], arr[..., 1], arr[..., 2] = NARANJA
    arr[..., 3] = (arr[..., 3].astype(np.float32) / 255 * grad).astype(np.uint8)
    L.fundir(D.Image.fromarray(arr))
    L.linea(pts, NARANJA, 5, 255, g=True)
    tx, ty = pts[-1]
    pul = (t * 1.4) % 1
    L.circulo(tx, ty, 10 + 26 * pul, borde=NARANJA, w=3, a=200 * (1 - pul))
    L.circulo(tx, ty, 10, fill=BLANCO, g=True)
    L.pastilla(tx, ty - 52, "MONSTER", 24, esc=back(seg(t, .9, 1.4)))
    L.poli([(tx - 9, ty - 52 + 17), (tx + 9, ty - 52 + 17), (tx, ty - 24)], AMARILLO, 255 * cl(seg(t, 1.1, 1.3)))
    # cifra que rueda arriba
    v = VAL[idx]
    fin = seg(t, 5.9, 6.4)
    col = D.mezcla(BLANCO, AMARILLO, fin)
    u0 = eo(seg(t, .2, .8))
    L.texto(960, 200 + (1 - u0) * 30, f"${v:,.0f}", 112, col, "mm", 255 * u0, "Bold", g=fin > 0)
    L.texto(960, 270, "EN ACCIONES, INVERTIDOS EN 1994" if fin < .5 else "LO QUE VALEN 30 AÑOS DESPUÉS", 26, HUESO, "mm",
            230 * u0 * (1 - abs(math.sin(math.pi * fin)) * .9), "SemiBold")
    L.pastilla(tx - 150, ty + 70, "×2,000", 40, fondo=NARANJA, tinta=BLANCO, esc=back(seg(t, 6.2, 6.7)))
    return dict(zoom=lerp(1.0, 1.07, eio(seg(t, 0, DUR))), cx=lerp(.5, .62, eio(seg(t, 1, DUR))), cy=lerp(.5, .42, eio(seg(t, 1, DUR))),
                fuente_txt="PRUEBA 01 · Gráfica que se reescala sola · datos de ejemplo")


# =========================================================== 2 · logos tachados + líquido
def esc_tachados(L, t):
    D.palabras(L, 960, 250, "NINGÚN GIGANTE LE GANÓ", 74, t, .2)
    logos = [("tccc_logo", "COCA-COLA"), ("kof_logo", "FEMSA"), ("arca_logo", "ARCA CONTINENTAL")]
    for i, (lg, nom) in enumerate(logos):
        cx, cy, r = 560 + i * 400, 560, 132
        t0 = .6 + i * .18
        k = back(seg(t, t0, t0 + .55))
        ts = 2.3 + i * .38
        golpe = math.sin(math.pi * seg(t, ts + .35, ts + .65)) * .07
        rr = r * k * (1 - golpe)
        if rr <= 1:
            continue
        L.circulo(cx, cy, rr, fill=BLANCO)
        L.pegar(peg(lg), cx, cy, h=rr * 1.2, w=rr * 1.62)
        u = eo(seg(t, ts, ts + .4))
        L.arco(cx, cy, rr + 4, -90, -90 + 360 * u, ROJO, 14, g=True)
        v = eo(seg(t, ts + .3, ts + .55))
        if v > 0:
            a0, a1 = (cx - rr * .72, cy - rr * .72), (cx + rr * .72, cy + rr * .72)
            L.linea([a0, (lerp(a0[0], a1[0], v), lerp(a0[1], a1[1], v))], ROJO, 14, g=True)
        un = eo(seg(t, t0 + .3, t0 + .8))
        L.texto(cx, cy + r + 58 + (1 - un) * 16, nom, 28, HUESO, "mm", 230 * un, "SemiBold", track=1)
    enc = None
    if t > 5.6:
        enc = D.liquido(t, seg(t, 5.6, 7.95), "entra")
    return dict(zoom=lerp(1.0, 1.05, eio(seg(t, 0, DUR))), encima=enc,
                fuente_txt="PRUEBA 02 · Logos que se tachan + transición de líquido")


# =========================================================== 3 · archivo: fotos sobre un riel con años
def esc_archivo(L, t):
    hitos = [("rodney_sacks", "1992", "Sacks y Schlosberg compran Hansen's"),
             ("monster_lata", "2002", "Nace la lata negra"),
             ("corona_sede", "2012", "Hansen's pasa a llamarse Monster")]
    paso = 900
    # cámara que viaja de foto en foto (con pausas)
    def tramo(a, b):
        return eio(seg(t, a, b))
    ox = -paso * (tramo(2.6, 3.5) + tramo(4.9, 5.8))
    D.kicker(L, 110, 130, "DE JUGO NATURAL A MONSTER", t, .9)
    ry = 830
    xr0, xr1 = 120 + ox, 560 + 2 * paso + 500 + ox
    L.discontinua([(xr0, ry), (lerp(xr0, xr1, eo(seg(t, .8, 2.0)) * .45 + .55 * tramo(.8, 5.8)), ry)], CIAN, 3, 150,
                  tramo=18, hueco=12, off=t * 40)
    for k, (img, anio, txt) in enumerate(hitos):
        cx = 760 + k * paso + ox
        centro = 1 - min(1, abs(cx - 760) / 800)
        t0 = 1.0 if k == 0 else (3.0 if k == 1 else 5.3)
        u = back(seg(t, t0, t0 + .6))
        if u <= .02:
            continue
        cw, ch = 740 * (.9 + .1 * u), 470 * (.9 + .1 * u)
        cy = 455 + (1 - u) * 40
        activo = centro > .7
        L.rect(cx - cw / 2 - 8, cy - ch / 2 - 8, cx + cw / 2 + 8, cy + ch / 2 + 8, 8,
               fill=AMARILLO if activo else (150, 160, 170), a=255 * cl(u))
        if img == "monster_lata":
            L.rect(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2, 4, fill=(30, 72, 110), a=255 * cl(u))
            L.pegar(peg(img), cx, cy + 6, h=ch * .92, a=cl(u), giro=-8)
        else:
            L.pegar(peg(img), cx, cy, cubrir=(cw, ch), a=cl(u))
        # degradado inferior + rótulo dentro de la foto
        for j in range(12):
            L.rect(cx - cw / 2, cy + ch / 2 - 120 + j * 10, cx + cw / 2, cy + ch / 2 - 110 + j * 10, 0, fill=(5, 12, 22),
                   a=(14 + j * 13) * cl(u))
        ut = eo(seg(t, t0 + .45, t0 + .9))
        L.texto(cx - cw / 2 + 28, cy + ch / 2 - 32, txt, 38, BLANCO, "ls", 255 * ut, "Bold")
        # conector foto → riel, nodo y año que se escribe
        uc = eo(seg(t, t0 + .2, t0 + .6))
        L.linea([(cx, cy + ch / 2 + 10), (cx, lerp(cy + ch / 2 + 10, ry - 16, uc))], CIAN, 3, 200)
        if uc > .9:
            pul = (t * 1.2 + k * .3) % 1
            L.circulo(cx, ry, 14 + 20 * pul, borde=AMARILLO, w=3, a=(1 - pul) * 200 * activo)
            L.circulo(cx, ry, 14, fill=AMARILLO if activo else (150, 160, 170), g=activo)
            L.circulo(cx, ry, 6, fill=ACERO)
        nch = int(4 * seg(t, t0 + .5, t0 + 1.1) + .999)
        if nch:
            L.pastilla(cx, ry + 66, anio[:nch] + " " * (4 - nch), 34, fondo=AMARILLO if activo else (150, 160, 170),
                       esc=back(seg(t, t0 + .45, t0 + .75)))
    enc = D.liquido(t, seg(t, 0, .95), "sale") if t < .95 else None
    return dict(zoom=1.03, encima=enc, fuente_txt="PRUEBA 03 · Fotos de archivo sobre un riel · años que se escriben")


# =========================================================== 4 · intercambio de latas entre dos cajas
def esc_intercambio(L, t):
    cajas = [(230, 300, 870, 850, "tccc_logo"), (1050, 300, 1690, 850, "monster_logo")]
    for i, (x0, y0, x1, y1, lg) in enumerate(cajas):
        u = eo(seg(t, .2 + i * .15, 1.0 + i * .15))
        per = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
        L.discontinua(D.parcial(per, u), CIAN, 3, 150, tramo=14, hueco=10, off=t * 30)
        k = back(seg(t, .5 + i * .15, 1.0 + i * .15))
        if k > .05:
            if lg == "tccc_logo":
                L.rect((x0 + x1) / 2 - 170 * k, y0 - 50 * k, (x0 + x1) / 2 + 170 * k, y0 + 50 * k, 50 * k, fill=BLANCO)
                L.pegar(peg(lg), (x0 + x1) / 2, y0, h=78 * k, w=300 * k)
            else:
                L.circulo((x0 + x1) / 2, y0, 62 * k, fill=(10, 12, 14))
                L.pegar(peg(lg), (x0 + x1) / 2, y0, h=96 * k)
    # (nombre, x inicial, x final, momento de salto)
    latas = [("burn_lata", 420, 1560, 3.25), ("nos_lata", 680, 1380, 3.05), ("hansens_lata", 1230, 550, 2.85),
             ("monster_lata", 1510, 1200, 3.45)]
    piso = 800
    for i, (n, xa, xb, ts) in enumerate(latas):
        ent = back(seg(t, .9 + i * .16, 1.45 + i * .16))
        if ent <= .02:
            continue

        def pos(tt):
            u = eio(seg(tt, ts, ts + 1.1))
            alto = -(260 if abs(xb - xa) > 500 else 120) * math.sin(math.pi * u)
            return lerp(xa, xb, u), alto
        x, dy = pos(t)
        h = 300 * min(1, ent)
        cy = piso - h / 2 + dy + (1 - ent) * 60
        if 0 < seg(t, ts, ts + 1.1) < 1:            # estela
            for g in (3, 2, 1):
                xg, dyg = pos(t - g * .05)
                L.pegar(peg(n), xg, piso - h / 2 + dyg, h=h, a=.12 * (4 - g))
        L.pegar(peg(n), x, piso + h / 2 + 4, h=h, a=.22 * cl(ent), voltear=True, desv=(.9, 0))
        L.pegar(peg(n), x, cy, h=h, a=cl(ent))
    # ícono de intercambio entre las cajas
    k = back(seg(t, 2.3, 2.8)) * (1 - .15 * math.sin(math.pi * seg(t, 2.85, 4.5)))
    if k > .05:
        L.circulo(960, 575, 46 * k, fill=NARANJA, g=True)
        L.arco(960, 575, 26 * k, 200, 340, BLANCO, 6)
        L.arco(960, 575, 26 * k, 20, 160, BLANCO, 6)
        L.poli([(960 + 26 * k + 9 * k, 575 - 4 * k), (960 + 26 * k - 9 * k, 575 - 4 * k), (960 + 26 * k, 575 + 10 * k)], BLANCO)
        L.poli([(960 - 26 * k - 9 * k, 575 + 4 * k), (960 - 26 * k + 9 * k, 575 + 4 * k), (960 - 26 * k, 575 - 10 * k)], BLANCO)
    L.pastilla(960, 950, "2015 · EL GRAN INTERCAMBIO", 34, esc=back(seg(t, 4.7, 5.2)))
    return dict(zoom=lerp(1.0, 1.04, eio(seg(t, 0, DUR))), fuente_txt="PRUEBA 04 · Latas que cambian de dueño")


# =========================================================== 5 · red de conectores: planta → embotelladores → tiendas
def esc_red(L, t):
    D.kicker(L, 110, 120, "CÓMO LLEGA A TU TIENDA", t, .1)
    P = (330, 560)
    mids = [(930, 300), (930, 560), (930, 820)]
    tiendas = [(1530, 175 + i * 153) for i in range(6)]
    curvas1 = [D.bezier((P[0] + 100, P[1]), (P[0] + 330, P[1]), (m[0] - 330, m[1]), (m[0] - 66, m[1])) for m in mids]
    curvas2 = []
    for j, s_ in enumerate(tiendas):
        m = mids[min(2, j // 2)]
        curvas2.append(D.bezier((m[0] + 66, m[1]), (m[0] + 260, m[1]), (s_[0] - 260, s_[1]), (s_[0] - 46, s_[1])))
    for i, c in enumerate(curvas1):
        u = eio(seg(t, .9 + i * .12, 1.9 + i * .12))
        L.linea(D.parcial(c, u), CIAN, 3, 120)
        if u >= 1:
            L.discontinua(c, AMARILLO, 3, 160, tramo=10, hueco=26, off=-t * 90)
    for j, c in enumerate(curvas2):
        u = eio(seg(t, 2.3 + j * .08, 3.2 + j * .08))
        L.linea(D.parcial(c, u), CIAN, 2.5, 110)
        if u >= 1:
            L.discontinua(c, AMARILLO, 2.5, 140, tramo=8, hueco=24, off=-t * 90)
    # paquetes que viajan
    for i, c in enumerate(curvas1):
        if t > 2.0:
            for q in range(3):
                u = ((t - 2.0) * .45 + q / 3 + i * .11) % 1
                x, y = D.punto_en(c, u)
                L.circulo(x, y, 7, fill=AMARILLO, g=True)
    for j, c in enumerate(curvas2):
        if t > 3.3:
            for q in range(2):
                u = ((t - 3.3) * .5 + q / 2 + j * .17) % 1
                x, y = D.punto_en(c, u)
                L.circulo(x, y, 5.5, fill=AMARILLO, g=True)
    # nodos
    k = back(seg(t, .3, .9))
    for q in range(2):
        pul = ((t - .9) * .8 + q * .5) % 1
        if t > .9:
            L.circulo(*P, 100 + 70 * pul, borde=NARANJA, w=3, a=150 * (1 - pul))
    L.circulo(*P, 100 * k, fill=NARANJA, g=True)
    D.icono(L, "fabrica", P[0], P[1] - 8, 130 * k)
    L.texto(P[0], P[1] + 150, "PLANTA", 30, BLANCO, "mm", 255 * cl(k), track=3)
    for i, m in enumerate(mids):
        k = back(seg(t, 1.7 + i * .12, 2.2 + i * .12))
        if k > .05:
            L.circulo(*m, 64 * k, fill=AZUL_PANEL)
            L.circulo(*m, 64 * k, borde=CIAN, w=4, g=True)
            D.icono(L, "camion", m[0], m[1] - 4, 92 * k)
        L.texto(m[0], m[1] + 96, "EMBOTELLADOR", 22, HUESO, "mm", 230 * cl(k), "SemiBold", track=2)
    for j, s_ in enumerate(tiendas):
        k = back(seg(t, 3.0 + j * .08, 3.5 + j * .08))
        if k > .05:
            L.circulo(*s_, 46 * k, fill=AZUL_PANEL)
            L.circulo(*s_, 46 * k, borde=AMARILLO, w=3)
            D.icono(L, "tienda", s_[0], s_[1] - 2, 66 * k)
            L.texto(s_[0] + 72, s_[1], ["OXXO", "7-ELEVEN", "WALMART", "SORIANA", "TIENDITA", "GASOLINERA"][j], 26, BLANCO,
                    "lm", 255 * cl(k), "SemiBold")
    L.pastilla(330, 800, "+130 PAÍSES", 34, fondo=NARANJA, tinta=BLANCO, esc=back(seg(t, 5.2, 5.7)))
    return dict(zoom=lerp(1.0, 1.05, eio(seg(t, 0, DUR))), cx=.5, cy=.48,
                fuente_txt="PRUEBA 05 · Conectores que se dibujan · paquetes que viajan")


# =========================================================== 6 · mapa de puntos con rutas
_PTS = None


def esc_mapa(L, t):
    global _PTS
    if _PTS is None:
        _PTS = D.puntos_mundo()
    pts, proy = _PTS
    D.kicker(L, 110, 120, "DÓNDE SE HACE Y A DÓNDE VA", t, .1)
    for x, y in pts:
        u = seg(t, .15 + (x / D.W) * .9, .55 + (x / D.W) * .9)
        if u > 0:
            L.circulo(x, y, 2.7, fill=(96, 170, 214), a=150 * u)
    origenes = [("CORONA, EE.UU.", 33.88, -117.57, 1.2), ("ATHY, IRLANDA", 52.99, -6.98, 1.5)]
    rutas = [(0, "CDMX", 19.43, -99.13), (0, "SÃO PAULO", -23.55, -46.63), (0, "TOKIO", 35.68, 139.69),
             (1, "MADRID", 40.42, -3.70), (1, "DUBÁI", 25.2, 55.27), (1, "JOHANNESBURGO", -26.2, 28.05)]
    for i, (o, nom, la, lo) in enumerate(rutas):
        _, ola, olo, _ = origenes[o]
        a, b = proy(ola, olo), proy(la, lo)
        dist = math.hypot(b[0] - a[0], b[1] - a[1])
        c = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - dist * .38)
        curva = D.cuadratica(a, c, b, 80)
        t0 = 2.0 + i * .35
        u = eio(seg(t, t0, t0 + 1.2))
        if u <= 0:
            continue
        L.linea(D.parcial(curva, u), NARANJA, 3.5, 230, g=True)
        if u < 1:
            x, y = D.punto_en(curva, u)
            L.circulo(x, y, 7, fill=BLANCO, g=True)
        else:
            r = seg(t, t0 + 1.2, t0 + 2.0)
            L.circulo(*b, 8 + 34 * r, borde=AMARILLO, w=3, a=220 * (1 - r))
            L.circulo(*b, 7, fill=AMARILLO, g=True)
            ul = eo(seg(t, t0 + 1.2, t0 + 1.6))
            L.texto(b[0] + 14, b[1] - 18, nom, 27, BLANCO, "lm", 240 * ul, "SemiBold")
    for nom, la, lo, t0 in origenes:
        x, y = proy(la, lo)
        k = back(seg(t, t0, t0 + .5))
        if k <= .05:
            continue
        L.poli([(x - 13 * k, y - 34 * k), (x + 13 * k, y - 34 * k), (x, y)], NARANJA)
        L.circulo(x, y - 40 * k, 18 * k, fill=NARANJA, g=True)
        L.circulo(x, y - 40 * k, 7 * k, fill=BLANCO)
        L.pastilla(x, y - 92 * k, nom, 24, esc=k)
    return dict(zoom=lerp(1.0, 1.1, eio(seg(t, 0, DUR))), cx=.42, cy=.42,
                fuente_txt="PRUEBA 06 · Mapa de puntos · rutas que salen de las plantas")


# =========================================================== 7 · dona con conectores a sus rótulos
def esc_dona(L, t):
    D.palabras(L, 960, 150, "¿QUIÉN MANDA EN LAS ENERGÉTICAS?", 60, t, .1)
    datos = [("MONSTER", 37.9, NARANJA), ("RED BULL", 34.6, (70, 150, 220)), ("CELSIUS", 11.5, AMARILLO),
             ("OTRAS", 16.0, (98, 116, 136))]
    cx, cy, ro, ri = 960, 590, 290, 168
    total = eio(seg(t, .5, 2.6)) * 360
    pop = back(seg(t, 3.7, 4.2)) - .6 * eio(seg(t, 6.6, 7.4))
    capa, dc = L.capa()
    ang = -90.0
    medios = []
    for i, (nom, v, col) in enumerate(datos):
        a_ini = ang
        a_fin = ang + v / 100 * 360
        ang = a_fin
        vis_fin = min(a_fin, -90 + total)
        medios.append((a_ini, a_fin))
        if vis_fin <= a_ini:
            continue
        off = 24 * max(0.0, pop) if i == 0 else 0
        am = math.radians((a_ini + a_fin) / 2)
        ox, oy = math.cos(am) * off, math.sin(am) * off
        rr = ro + (10 * max(0.0, pop) if i == 0 else 0)
        dc.pieslice(((cx + ox - rr) * D.S, (cy + oy - rr) * D.S, (cx + ox + rr) * D.S, (cy + oy + rr) * D.S), a_ini, vis_fin,
                    fill=col + (255,))
    # hueco y separaciones transparentes
    dc.ellipse(((cx - ri) * D.S, (cy - ri) * D.S, (cx + ri) * D.S, (cy + ri) * D.S), fill=(0, 0, 0, 0))
    for a_ini, _ in medios:
        r_ = math.radians(a_ini)
        dc.line([((cx + math.cos(r_) * (ri - 4)) * D.S, (cy + math.sin(r_) * (ri - 4)) * D.S),
                 ((cx + math.cos(r_) * (ro + 40)) * D.S, (cy + math.sin(r_) * (ro + 40)) * D.S)], fill=(0, 0, 0, 0), width=7 * D.S)
    L.fundir(capa)
    # anillo decorativo que gira
    L.discontinua([(cx + math.cos(math.radians(a + t * 12)) * (ri - 22), cy + math.sin(math.radians(a + t * 12)) * (ri - 22))
                   for a in range(0, 361, 6)], CIAN, 2, 90 * cl(seg(t, 1, 1.6)), tramo=8, hueco=10)
    uc = eo(seg(t, 1.6, 2.4))
    L.texto(cx, cy - 26, "MERCADO", 26, HUESO, "mm", 230 * uc, "SemiBold", track=3)
    L.texto(cx, cy + 22, "EE.UU.", 58, BLANCO, "mm", 255 * uc)
    # rótulos con conector en codo
    for i, ((nom, v, col), (a_ini, a_fin)) in enumerate(zip(datos, medios)):
        tl = 1.2 + i * .45
        u = eo(seg(t, tl, tl + .5))
        if u <= 0:
            continue
        am = math.radians((a_ini + a_fin) / 2)
        der = math.cos(am) >= 0
        off = 24 * max(0.0, pop) if i == 0 else 0
        p0 = (cx + math.cos(am) * (ro + 8 + off), cy + math.sin(am) * (ro + 8 + off))
        p1 = (cx + math.cos(am) * (ro + 60 + off), cy + math.sin(am) * (ro + 60 + off))
        p2 = (p1[0] + (110 if der else -110), p1[1])
        L.linea(D.parcial([p0, p1, p2], u), col, 3, 230)
        L.circulo(*p0, 5, fill=col)
        ut = eo(seg(t, tl + .3, tl + .8))
        if ut > 0:
            n = v * eo(seg(t, tl + .3, tl + 1.3))
            x = p2[0] + (16 if der else -16)
            L.texto(x, p2[1] - 22, f"{n:.1f} %", 54, col, "lm" if der else "rm", 255 * ut, g=(i == 0))
            L.texto(x, p2[1] + 22, nom, 24, HUESO, "lm" if der else "rm", 230 * ut, "SemiBold", track=2)
    return dict(zoom=lerp(1.02, 1.0, eio(seg(t, 0, DUR))), fuente_txt="PRUEBA 07 · Dona con rótulos en codo · datos de ejemplo")


# =========================================================== 8 · tabla que se arma fila por fila
def esc_tabla(L, t):
    D.palabras(L, 960, 165, "LAS ACCIONES QUE MÁS SUBIERON · 1994-2024", 52, t, .1, paso=.05)
    filas = [("Monster Beverage", 200509), ("Nvidia", 71598), ("Apple", 55912), ("Cooper Cos.", 48925),
             ("Ross Stores", 32736), ("Fair Isaac", 31934)]
    X0, X1, Y0 = 250, 1610, 235
    up = eo(seg(t, .2, .8))
    L.rect(X0, Y0 + (1 - up) * 30, X1, 900 + (1 - up) * 30, 18, fill=AZUL_PANEL, borde=CIAN, w=1.5, a=200 * up, ab=70 * up)
    hy = 290
    for txt, x, an in (("#", 300, "mm"), ("EMPRESA", 360, "lm"), ("CRECIMIENTO", 900, "lm"), ("SUBIDA", 1560, "rm")):
        L.texto(x, hy, txt, 22, CIAN, an, 220 * up, "SemiBold", track=3 if an != "mm" else 0)
    L.linea([(X0 + 20, hy + 26), (X1 - 20, hy + 26)], CIAN, 1.5, 80 * up, puntas=False)
    barrido = eio(seg(t, 3.7, 4.4))
    for i, (nom, v) in enumerate(filas):
        t0 = .7 + i * .13
        u = eo(seg(t, t0, t0 + .5))
        if u <= 0:
            continue
        y = 375 + i * 88 + (1 - u) * 36
        if i == 0 and barrido > 0:
            L.rect(X0 + 14, y - 38, lerp(X0 + 14, X1 - 14, barrido), y + 38, 10, fill=AMARILLO, g=True)
        tinta = ACERO if (i == 0 and barrido > .55) else BLANCO
        sub = ACERO if (i == 0 and barrido > .55) else HUESO
        L.texto(300, y, str(i + 1), 34, sub, "mm", 255 * u)
        L.texto(360, y, nom, 36, tinta, "lm", 255 * u, "Bold" if i == 0 else "SemiBold")
        ub = eo(seg(t, t0 + .3, t0 + 1.5))
        wb = 360 * (v / filas[0][1]) * ub
        L.rect(900, y - 9, 900 + max(4, wb), y + 9, 9, fill=(ACERO if (i == 0 and barrido > .55) else NARANJA) if i == 0 else CIAN,
               a=255 * u if i == 0 else 160 * u)
        L.texto(1560, y, f"{v * ub:,.0f} %", 38, tinta, "rm", 255 * u)
        if i < 5:
            L.linea([(X0 + 20, y + 44), (X1 - 20, y + 44)], CIAN, 1, 40 * u, puntas=False)
    k = back(seg(t, 4.6, 5.1), 2.4)
    if k > .05:
        cx, cy = 1700, 340
        L.circulo(cx, cy, 104 * k, fill=NARANJA, g=True)
        L.circulo(cx, cy, 88 * k, borde=BLANCO, w=3)
        L.texto(cx, cy - 10 * k, "×2,000", 48 * k, BLANCO)
        L.texto(cx, cy + 36 * k, "EN 30 AÑOS", 20 * k, BLANCO, "mm", 255, "SemiBold")
    return dict(zoom=lerp(1.0, 1.04, eio(seg(t, 0, DUR))), cx=.55, cy=.4,
                fuente_txt="PRUEBA 08 · Tabla que se arma · fila destacada · datos de ejemplo (CNBC/FactSet)")


ESCENAS = [esc_linea, esc_tachados, esc_archivo, esc_intercambio, esc_red, esc_mapa, esc_dona, esc_tabla]
# transición ffmpeg entre la escena i y la i+1 (None = corte: la 2→3 ya trae el líquido dentro)
TRANS = ["smoothleft", None, "circleopen", "slideup", "smoothright", "fadeblack", "smoothleft"]
TX = .6


def cuadro(i, t):
    L = D.Lienzo()
    cam = ESCENAS[i](L, t)
    return D.componer(L, t, **cam)


def render(i):
    os.makedirs(os.path.join(AQUI, "escenas"), exist_ok=True)
    out = os.path.join(AQUI, "escenas", f"escena_{i + 1}.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{D.W}x{D.H}", "-r", str(D.FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", out],
                         stdin=subprocess.PIPE)
    for f in range(int(DUR * D.FPS)):
        p.stdin.write(cuadro(i, f / D.FPS))
    p.stdin.close()
    p.wait()
    return out


def hoja():
    from PIL import Image
    tiempos = [1.0, 2.5, 4.0, 5.5, 7.0]
    filas = []
    for i in range(len(ESCENAS)):
        fila = [Image.frombytes("RGB", (D.W, D.H), cuadro(i, tt)).resize((384, 216)) for tt in tiempos]
        filas.append(fila)
    hh = Image.new("RGB", (384 * len(tiempos), 216 * len(filas)))
    for r, fila in enumerate(filas):
        for c, im in enumerate(fila):
            hh.paste(im, (c * 384, r * 216))
    hh.save(os.path.join(AQUI, "hoja.jpg"), quality=88)
    print("hoja.jpg")


def unir(rutas):
    args, fc, prev = [], [], "[v0]"
    for i, r in enumerate(rutas):
        args += ["-i", r]
        fc.append(f"[{i}:v]setpts=PTS-STARTPTS,fps={D.FPS},settb=AVTB[v{i}]")
    largo = DUR
    for i in range(1, len(rutas)):
        tr = TRANS[i - 1]
        if tr is None:
            fc.append(f"{prev}[v{i}]concat=n=2:v=1,settb=AVTB[x{i}]")
            largo += DUR
        else:
            fc.append(f"{prev}[v{i}]xfade=transition={tr}:duration={TX}:offset={largo - TX:.3f}[x{i}]")
            largo += DUR - TX
        prev = f"[x{i}]"
    salida = os.path.join(AQUI, "demo_mg_docu_mudo.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", ";".join(fc), "-map", prev, "-c:v", "libx264",
                    "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", salida], check=True)
    return salida


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "hoja":
        hoja()
    elif arg.isdigit():
        print(render(int(arg) - 1))
    else:
        with Pool(8) as pool:
            rutas = pool.map(render, range(len(ESCENAS)))
        print(unir(rutas))
