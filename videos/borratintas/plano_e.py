# -*- coding: utf-8 -*-
"""PLANO E (historia) — ANIMACIÓN NUEVA #2: la LÍNEA DE TIEMPO en una tira de papel que la cámara recorre.
La tira cruza la pantalla; cada año que nombra la voz se SELLA en rojo y su objeto brota encima (entrada elástica):
f0 1876 anuncio de periódico «TINTENTOD» + calavera («la muerte de la tinta») · f1 1906 escolares · ~1930 estuche Pelikan
de dos frasquitos · f2 la cámara REGRESA a 1918: cheque con escudo; el frasco quitatintas rebota · f3 salto largo (la tira
se rompe: 40 años) a 1972: Kreuzer TINTEN-KILLER, plumón con cejas de malo y calavera · f4 Tintentiger (rayas), Tintenblitz
1974 (rayo), Super-Pirat 1977 (parche) + trofeo · f5 el plumón seco: el aire (O₂) apaga las bolitas de azufre → finales
de los 80: caen cubos de azúcar y el azufre vuelve a brillar.
Fuentes de cada año: docstring de guion.py."""
import math

import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, curva, e_back, e_out, elipse, forma, lavado, lerp, linea, mancha_pts, pr,
                      rgb, rotulo, rrect, suave, terminar, tr)
from comun import cache, ww
from iconos_ia import personita, trofeo
from personajes import BLANCO, kuri
from piezas_borra import (AMARILLO_S, AZUL_OSC, AZUL_REAL, BLANCO_P, GRIS_P, ROJO_M, borratintas, cheque, cubo_azucar,
                          destellos, frasco)
from utileria import calavera, molecula_o2

Hs = "historia"
T_INI = ww(Hs, 0, "y") - 0.4
tViejo, tOchoc, tAnunc, tTintentod, tMuerte = (ww(Hs, 0, "viejo"), ww(Hs, 0, "ochocientos"), ww(Hs, 0, "anunciaba"),
                                               ww(Hs, 0, "tintentod"), ww(Hs, 0, "muerte"))
tSeis, tEscolares, tTreinta, tEstuche, tFrasq = (ww(Hs, 1, "seis"), ww(Hs, 1, "escolares"), ww(Hs, 1, "treinta"),
                                                 ww(Hs, 1, "estuche"), ww(Hs, 1, "frasquitos"))
tDiecio, tCheques, tNingun = ww(Hs, 2, "dieciocho"), ww(Hs, 2, "cheques"), ww(Hs, 2, "ningun")
tPlumon, tSetenta, tPelikan, tKreuzer, tKiller, tAsesino = (ww(Hs, 3, "plumon"), ww(Hs, 3, "setenta"), ww(Hs, 3, "pelikan"),
                                                            ww(Hs, 3, "kreuzer"), ww(Hs, 3, "tintenkiller"),
                                                            ww(Hs, 3, "asesino"))
tContesto, tTiger, tBlitz, tSetenta2, tPirat, tVendido = (ww(Hs, 4, "contesto"), ww(Hs, 4, "tintentiger"),
                                                          ww(Hs, 4, "tintenblitz"), ww(Hs, 4, "setenta"),
                                                          ww(Hs, 4, "superpirat"), ww(Hs, 4, "vendido"))
tSeco, tCulpa, tAzufre, tAire, tOchenta, tAzucar = (ww(Hs, 5, "seco"), ww(Hs, 5, "culpa"), ww(Hs, 5, "azufre"),
                                                    ww(Hs, 5, "aire"), ww(Hs, 5, "ochenta"), ww(Hs, 5, "azucar"))
T_FIN = ww("mitos", 0, "ahora")

# ------------------------------------------------------------ la tira: años → x del mundo (1936-1966 comprimido = tira rota)
K1, K2 = 70.0, 110.0
CORTE0, CORTE1, HUECO = 1936, 1966, 300.0
TIRA_Y = 700


def SX(anio):
    if anio <= CORTE0:
        return (anio - 1870) * K1
    if anio < CORTE1:
        return (CORTE0 - 1870) * K1 + HUECO * (anio - CORTE0) / (CORTE1 - CORTE0)
    return (CORTE0 - 1870) * K1 + HUECO + (anio - CORTE1) * K2


# cámara: (tiempo en que llega, x del mundo al centro de la pantalla, duración del paneo)
CAM = [(T_INI, SX(1876) + 160, 0.0),
       (tSeis + 0.5, SX(1906), 1.1),
       (tTreinta + 0.5, SX(1930), 1.1),
       (tDiecio + 0.4, SX(1918) + 60, 1.0),
       (tSetenta + 0.6, SX(1972) + 120, 1.8),
       (tBlitz + 0.3, SX(1974) + 60, 0.8),
       (tSetenta2 + 0.6, SX(1976) + 40, 0.9),
       (tSeco + 0.6, SX(1988), 1.4)]


def cam_x(t):
    x = CAM[0][1]
    for (tl, xl, d) in CAM[1:]:
        if t >= tl - d:
            u = pr(t, tl - d, tl)
            x = lerp(x, xl, suave(u) + 0.04 * math.sin(math.pi * u) * (u > 0.7))   # se pasa un pelín y asienta
    return x


def _fondo():
    im = np.empty((H, W, 3), np.float32)
    im[:] = rgb("f3ecdf")
    rg = np.random.default_rng(55)
    for k in range(12):
        lavado(im, mancha_pts(rg.uniform(0, W), rg.uniform(0, H), rg.uniform(200, 420), 9900 + k, 0.3),
               rgb("e4d6bd"), 0.28, 9900 + k, humedo=16)
    return im


def _tira(im, t, cx):
    """La tira de papel con marcas de año; entre 1936 y 1966 está rota (40 años de un salto)."""
    def X(a):
        return SX(a) - cx + W / 2
    a0, a1 = X(CORTE0 + 3), X(CORTE1 - 3)
    segs = [(-80, a0), (a1, W + 80)] if a0 < W + 80 and a1 > -80 else [(-80, W + 80)]
    for k, (x0, x1) in enumerate(segs):
        x0, x1 = max(x0, -80), min(x1, W + 80)
        if x1 - x0 < 10:
            continue
        pts = np.array([(x0, TIRA_Y - 40), (x1, TIRA_Y - 40)] + [(x1 + 8 * ((j % 2) * 2 - 1), TIRA_Y - 40 + 16 * j)
                                                              for j in range(1, 5)] +
                       [(x1, TIRA_Y + 40), (x0, TIRA_Y + 40)] + [(x0 + 8 * ((j % 2) * 2 - 1), TIRA_Y + 40 - 16 * j)
                                                                 for j in range(1, 5)], np.float32)
        forma(im, pts, rgb("fbf5e6"), t, 9950 + k, tinta=3.4, sombra=(rgb("d8c7a6"), 0, 10, 0.55))
    if -200 < (a0 + a1) / 2 < W + 200:                                  # el hueco: «· · ·  40 AÑOS  · · ·»
        m = (a0 + a1) / 2
        for j in range(3):
            forma(im, elipse(m - 60 + 60 * j, TIRA_Y, 7, 7), TINTA, t, 9960 + j, tinta=0)
        rotulo(im, "40 AÑOS", m, TIRA_Y - 70, 40, rgb("8a6a4a"), t, 9964, tinta=False, fuente="Inkfree.ttf")
    for a in range(1870, 1995):
        if CORTE0 + 3 < a < CORTE1 - 3:
            continue
        x = X(a)
        if not -40 < x < W + 40:
            continue
        dec = a % 10 == 0
        linea(im, [(x, TIRA_Y + 40), (x, TIRA_Y + (8 if dec else 24))], 4 if dec else 2.2, seed=9970 + a, t=t, alfa=0.8)
        if dec:
            rotulo(im, str(a), x, TIRA_Y - 14, 30, rgb("6a5a4a"), t, 9980 + a, tinta=False, fuente="Inkfree.ttf")


def _sello(im, t, anio, cx, t0, texto=None):
    """El año que nombra la voz se SELLA en rojo sobre la tira (cae desde arriba, aplasta y rebota)."""
    if t < t0:
        return
    x = SX(anio) - cx + W / 2
    if not -300 < x < W + 300:
        return
    u = pr(t, t0, t0 + 0.35)
    y = TIRA_Y + 4 - 160 * (1 - e_out(u)) * (u < 1)
    aplasta = 1 + 0.25 * math.sin(math.pi * pr(t, t0 + 0.25, t0 + 0.5))
    if u >= 1:
        brillo(im, x, y, 120, rgb("ff8a6a"), 0.22 * (1 - pr(t, t0 + 0.35, t0 + 1.2)))
    forma(im, rrect(x, y, 170 * aplasta if texto is None else 330 * aplasta, 76 / aplasta, 14), ROJO_M, t, 9990 + anio % 97,
          tinta=3.6, alfa=0.92)
    rotulo(im, texto or str(anio), x, y, 54 if texto is None else 40, BLANCO, t, 9991 + anio % 97, tinta=False)


def _cuelga(im, x, y0, t, seed):
    """Hilito con chincheta del objeto a su año en la tira."""
    linea(im, [(x, y0), (x, TIRA_Y - 44)], 3, col=rgb("8a6a4a"), seed=seed, t=t, alfa=0.7)
    forma(im, elipse(x, TIRA_Y - 46, 11, 11), ROJO_M, t, seed + 1, tinta=2.6)


def _pop(t, t0, d=0.42):
    return e_back(pr(t, t0, t0 + d), 1.9)


def plumon(im, x, y, s, t, cuerpo, tapa, deco, seed, mira=0.0):
    """Plumón parado con cara: deco = 'malo' (cejas en V) · 'tigre' (rayas + orejas) · 'rayo' · 'pirata' (parche + pañuelo)."""
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s)
    bob = 4 * math.sin(t * 3 + seed)
    y = y + bob
    lavado(im, elipse(x + 10 * s, y + 140 * s, 60 * s, 10 * s), rgb("6a5a4a"), 0.25, seed, humedo=6)
    forma(im, T(curva([(-12, 118), (0, 146), (12, 118)], 4, True)), BLANCO_P, t, seed + 1, tinta=2.4 * s)
    forma(im, T(rrect(0, 0, 70, 236, 22)), cuerpo, t, seed + 2, tinta=3.6 * s, sombra=(cuerpo * 0.7, 10, 0, 0.5),
          luz=(BLANCO, -10, -10, 0.3))
    forma(im, T(rrect(0, -126, 78, 64, 16)), tapa, t, seed + 3, tinta=3.6 * s, sombra=(tapa * 0.7, 10, 0, 0.5))
    if deco == "tigre":
        for k in range(4):
            yy = -60 + 40 * k
            forma(im, T(curva([(-35, yy), (-6, yy + 8), (-35, yy + 18)], 4, True)), TINTA, t, seed + 10 + k, tinta=0)
            forma(im, T(curva([(35, yy + 4), (6, yy + 12), (35, yy + 22)], 4, True)), TINTA, t, seed + 20 + k, tinta=0)
        for d in (-1, 1):
            forma(im, T(curva([(d * 22, -150), (d * 36, -184), (d * 42, -146)], 4, True)), tapa, t, seed + 30 + d,
                  tinta=3 * s)
    if deco == "rayo":
        forma(im, T([(8, -70), (-22, 10), (2, 10), (-12, 90), (24, -10), (0, -10), (16, -70)]), AMARILLO_S, t, seed + 12,
              tinta=3 * s)
        brillo(im, *T([(0, 10)])[0], 120 * s, rgb("ffe27a"), 0.25 + 0.1 * math.sin(t * 9))
    if deco == "pirata":
        forma(im, T(curva([(-40, -150), (40, -150), (44, -112), (-44, -112)], 3, True)), ROJO_M, t, seed + 14, tinta=3 * s)
        for k in range(4):
            forma(im, T(elipse(-24 + 16 * k, -132, 4, 4)), BLANCO, t, seed + 40 + k, tinta=0)
        forma(im, T(curva([(40, -130), (64, -150), (60, -112)], 3, True)), ROJO_M, t, seed + 15, tinta=2.6 * s)
    # cara (en el cuerpo, arriba): ojos que miran hacia `mira`
    oy = -66 if deco != "rayo" else -96
    for d in (-1, 1):
        if deco == "pirata" and d < 0:
            forma(im, T(elipse(-16, oy, 15, 13)), TINTA, t, seed + 50, tinta=0)
            linea(im, T([(-34, oy - 20), (34, oy - 30)]), 3 * s, seed=seed + 51, t=t)
            continue
        forma(im, T(elipse(d * 16, oy, 13, 15)), BLANCO, t, seed + 52 + d, tinta=2.4 * s)
        forma(im, T(elipse(d * 16 + 5 * mira, oy + 3, 6, 7)), TINTA, t, seed + 55 + d, tinta=0)
    if deco in ("malo", "tigre", "pirata"):
        for d in (-1, 1):
            linea(im, T([(d * 30, oy - 26), (d * 6, oy - 14)]), 5 * s, seed=seed + 60 + d, t=t)
    linea(im, T(curva([(-12, oy + 30), (0, oy + 24 + (8 if deco == "malo" else -6)), (12, oy + 30)], 4)), 3.6 * s,
          seed=seed + 63, t=t)


def _anuncio(im, x, y, e, t):
    """Anuncio de periódico de 1876: TINTENTOD + grabado de la calavera con la gota de tinta."""
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, e, -0.04)
    forma(im, T(rrect(0, 0, 440, 360, 6)), rgb("efe2bf"), t, 10010, tinta=3.4 * e, sombra=(rgb("c9b58a"), 8, 10, 0.55),
          mota=0.9)
    for k in range(2):
        linea(im, T([(-200, -130 + 250 * k), (200, -130 + 250 * k)]), 2.6 * e, seed=10011 + k, t=t, alfa=0.7)
    for k in range(5):
        linea(im, T([(-190, 128 + 10 * (k % 2)), (-190 + 380 * (0.5 + 0.1 * k), 128 + 10 * (k % 2))]), 1.4 * e,
              seed=10015 + k, t=t, alfa=0.4)
    if e > 0.2:
        rotulo(im, "TINTENTOD", *T([(0, -165)])[0], int(62 * e), ROJO_M, t, 10020, rot=-0.04, alfa=clamp(e))
        rotulo(im, "Alemania · 1876", *T([(0, -108)])[0], int(26 * e), rgb("5a4a3a"), t, 10021, tinta=False,
               fuente="Inkfree.ttf", rot=-0.04)


def _azufre(im, x, y, t, apagado, seed):
    """Bolitas de azufre junto a la punta: amarillas brillantes → grises cuando el aire las echa a perder."""
    col = AMARILLO_S * (1 - apagado) + rgb("9a958a") * apagado
    rg = np.random.default_rng(seed)
    for k in range(7):
        dx, dy = rg.uniform(-95, 95), rg.uniform(-55, 55)
        r = rg.uniform(20, 30)
        xx, yy = x + dx + 4 * math.sin(t * 4 + k), y + dy + 4 * math.cos(t * 3.4 + k)
        if apagado < 0.5:
            brillo(im, xx, yy, r * 2.6, rgb("ffe27a"), 0.25 * (1 - apagado * 2))
        forma(im, elipse(xx, yy, r, r), col, t, seed + k, tinta=2.6)
        if apagado < 0.6:
            rotulo(im, "S", xx, yy, int(r * 1.2), TINTA, t, seed + 20 + k, tinta=False, alfa=1 - apagado)


def cuadro_crudo(t):
    im = cache("fondo_e", _fondo).copy()
    cx = cam_x(t)

    def X(a, dx=0.0):
        return SX(a) + dx - cx + W / 2

    def visible(x, m=500):
        return -m < x < W + m

    # líneas de velocidad en los paneos largos (dirección de la cámara)
    v = (cam_x(t + 0.04) - cam_x(t - 0.04)) / 0.08
    if abs(v) > 700:
        a = clamp((abs(v) - 700) / 2500)
        rg = np.random.default_rng(int(t * 24))
        for k in range(9):
            yy = rg.uniform(120, 1000)
            x0 = rg.uniform(0, W)
            linea(im, [(x0, yy), (x0 - math.copysign(rg.uniform(200, 500), v), yy)], rg.uniform(3, 7), col=rgb("b8a68a"),
                  seed=10100 + k, t=t, alfa=0.6 * a, seco=0)

    _tira(im, t, cx)

    # f0 · 1876
    x = X(1876)
    if visible(x) and t >= tAnunc - 0.1:
        e = _pop(t, tAnunc - 0.1)
        _cuelga(im, x, 580, t, 10200)
        _anuncio(im, x, 400, e, t)
        if t >= tTintentod - 0.3:
            k = _pop(t, tTintentod - 0.3)
            calavera(im, x, 430, 1.5 * k, t, seed=10210)
            gy = 470 + 60 * ((t * 0.8) % 1)                                         # gota de tinta que cae y se apaga
            forma(im, elipse(x, gy, 10 * k, 13 * k), AZUL_REAL * (1 - pr(t, tMuerte, tMuerte + 1)) + rgb("cfd6dd") *
                  pr(t, tMuerte, tMuerte + 1), t, 10211, tinta=2)
        if t >= tMuerte - 0.15:
            rotulo(im, "«LA MUERTE DE LA TINTA»", x, 830, 58, ROJO_M, t, 10220,
                   esc=e_back(pr(t, tMuerte - 0.15, tMuerte + 0.2)), alfa=1 - pr(t, tSeis - 0.4, tSeis))
    _sello(im, t, 1876, cx, tOchoc + 0.2)
    if tViejo - 0.3 <= t < tAnunc + 0.4:                                    # los abuelos (pelo blanco + bastón) se quedan chiquitos
        for k, dx in enumerate((-110, 110)):
            e = _pop(t, tViejo - 0.3 + 0.15 * k) * (1 - suave(pr(t, tAnunc - 0.3, tAnunc + 0.2)))
            if e > 0.02:
                ax, ay = 1380 + dx, 430 + 8 * math.sin(t * 2 + k)
                personita(im, ax, ay, 3.0 * e, t, seed=2 + 3 * k)
                forma(im, elipse(ax, ay - 46 * e, 66 * e, 30 * e), rgb("e8e8e8"), t, 10240 + k, tinta=2.6)
                for d in (-1, 1):                                            # lentes y ojos
                    linea(im, elipse(ax + d * 26 * e, ay + 2 * e, 18 * e, 15 * e), 3.4 * e, seed=10250 + k * 3 + d, t=t,
                          cerrado=True)
                    forma(im, elipse(ax + d * 26 * e, ay + 3 * e, 5 * e, 6 * e), TINTA, t, 10256 + k * 3 + d, tinta=0)
                linea(im, curva([(ax - 12 * e, ay + 34 * e), (ax, ay + 42 * e), (ax + 12 * e, ay + 34 * e)], 4), 3 * e,
                      seed=10262 + k, t=t)
                linea(im, curva([(ax + 70 * e, ay + 10 * e), (ax + 74 * e, ay + 170 * e)], 3), 6 * e, col=rgb("7a4a2a"),
                      seed=10245 + k, t=t)
                linea(im, curva([(ax + 50 * e, ay + 14 * e), (ax + 66 * e, ay - 6 * e), (ax + 80 * e, ay + 12 * e)], 4), 6 * e,
                      col=rgb("7a4a2a"), seed=10248 + k, t=t)
    if tViejo - 0.2 <= t < tAnunc + 0.4:
        rotulo(im, "MÁS VIEJO QUE TUS ABUELOS", 960, 120, 70, AZUL_REAL, t, 10230, esc=e_back(pr(t, tViejo - 0.2, tViejo + 0.15)),
               alfa=1 - pr(t, tAnunc, tAnunc + 0.4))

    # f1 · 1906 escolares · ~1930 estuche de dos frasquitos
    x = X(1906)
    if visible(x) and t >= tEscolares - 0.2:
        for k, dx in enumerate((-150, 0, 150)):
            e = _pop(t, tEscolares - 0.2 + 0.12 * k)
            if e > 0.02:
                personita(im, x + dx, 470 + 30 * (1 - e), 2.3 * e, t, seed=k * 2 + 1)
                frasco(im, x + dx + 52, 560, 0.42 * e, t, rgb("dfe6ea"), seed=10300 + 10 * k)
        _cuelga(im, x, 600, t, 10340)
    _sello(im, t, 1906, cx, tSeis + 0.15)
    x = X(1930)
    if visible(x) and t >= tEstuche - 0.2:
        e = _pop(t, tEstuche - 0.2)
        forma(im, rrect(x, 520, 400 * e, 180 * e, 16), rgb("7a3a2a"), t, 10400, tinta=3.6, sombra=(rgb("4a2218"), 0, 12, 0.5))
        abre = suave(pr(t, tFrasq - 0.5, tFrasq))
        forma(im, tr(rrect(0, -150 * abre, 400, 60, 14), x, 410 - 40 * abre, e, -0.5 * abre), rgb("8e4632"), t, 10401,
              tinta=3.4)
        rotulo(im, "PELIKAN", x, 410 - 40 * abre - 150 * abre * e, int(40 * e), AMARILLO_S, t, 10402, rot=-0.5 * abre)
        for k, d in enumerate((-1, 1)):
            f = _pop(t, tFrasq - 0.1 + 0.15 * k)
            if f > 0.02:
                frasco(im, x + d * 85, 500 - 60 * (1 - f), 1.05 * f, t, rgb("e3ebef") if k == 0 else rgb("f1e7c6"),
                       etiqueta=str(k + 1), seed=10410 + 10 * k)
        _cuelga(im, x, 610, t, 10430)
    _sello(im, t, 1930, cx, tTreinta + 0.15, "HACIA 1930")

    # f2 · 1918: cheque con escudo; el frasco quitatintas rebota
    x = X(1918)
    if visible(x) and t >= tCheques - 0.25:
        e = _pop(t, tCheques - 0.25)
        cheque(im, x + 40, 450, 1.25 * e, t, rot=-0.05, seed=10500, escudo=pr(t, tNingun - 0.4, tNingun))
        u = pr(t, tNingun - 0.9, tNingun)
        w = pr(t, tNingun, tNingun + 0.9)
        if 0 < u and w < 1:
            fx = lerp(x + 520, x + 260, e_out(u)) + 360 * e_out(w)
            fy = 380 - 120 * math.sin(math.pi * u) * (w == 0) - 200 * math.sin(math.pi * w * 0.9)
            frasco(im, fx, fy, 0.9, t, rgb("e3ebef"), etiqueta="QUITA", seed=10510)
        if t >= tNingun:
            destellos(im, x + 210, 440, 70, t, n=6, seed=10520, f=1 - pr(t, tNingun, tNingun + 0.6), col=AMARILLO_S)
            rotulo(im, "IMBORRABLE", x + 40, 210, 64, rgb("2f6a2a"), t, 10530, esc=e_back(pr(t, tNingun, tNingun + 0.3)),
                   rot=-0.05)
        _cuelga(im, x + 40, 560, t, 10540)
    _sello(im, t, 1918, cx, tDiecio + 0.3)

    # f3 · 1972: Kreuzer TINTEN-KILLER
    x = X(1972)
    if visible(x) and t >= tPelikan - 0.2 and t < tKreuzer + 0.2:
        rotulo(im, "¿PELIKAN?", x + 60, 280, 76, AZUL_REAL, t, 10600, esc=e_back(pr(t, tPelikan - 0.2, tPelikan + 0.1)))
        tach = e_out(pr(t, tPelikan + 0.5, tPelikan + 0.8))
        if tach > 0:
            linea(im, [(x - 140, 300), (x - 140 + 400 * tach, 260)], 14, col=ROJO_M, seed=10601, t=t)
    if visible(x) and t >= tKreuzer - 0.15:
        e = _pop(t, tKreuzer - 0.15)
        _cuelga(im, x, 600, t, 10610)
        plumon(im, x, 400, 1.35 * e, t, rgb("2b2b33"), rgb("c8302a"), "malo", 10620, mira=1)
        rotulo(im, "KREUZER", x, 140, 62, AMARILLO_S, t, 10630, esc=e_back(pr(t, tKreuzer - 0.15, tKreuzer + 0.2)),
               alfa=1 - pr(t, tContesto - 0.4, tContesto))
        if t >= tKiller - 0.2:
            rotulo(im, "TINTEN-KILLER", x, 215, 54, ROJO_M, t, 10631, esc=e_back(pr(t, tKiller - 0.2, tKiller + 0.15)),
                   alfa=1 - pr(t, tContesto - 0.4, tContesto))
        if t >= tAsesino - 0.2:
            k = _pop(t, tAsesino - 0.2)
            calavera(im, x - 150, 300, 1.0 * k, t, seed=10640)
            rotulo(im, "= ASESINO DE TINTA", x, 830, 54, ROJO_M, t, 10641, esc=k,
                   alfa=1 - pr(t, tContesto + 0.3, tContesto + 0.7))
    _sello(im, t, 1972, cx, tSetenta + 0.1)

    # f4 · Pelikan contesta: Tintentiger (1972, abajo de la tira) → Tintenblitz 1974 → Super-Pirat 1977 + trofeo
    if t >= tContesto - 0.2 and t < tBlitz + 0.6:
        rotulo(im, "PELIKAN CONTESTA:", 960, 110, 64, AZUL_REAL, t, 10700, esc=e_back(pr(t, tContesto - 0.2, tContesto + 0.1)),
               alfa=1 - pr(t, tBlitz + 0.2, tBlitz + 0.6))
    x = X(1972, 200)
    if visible(x) and t >= tTiger - 0.15:
        e = _pop(t, tTiger - 0.15)
        linea(im, [(x, TIRA_Y + 44), (x, 800)], 3, col=rgb("8a6a4a"), seed=10710, t=t, alfa=0.7)
        plumon(im, x, 930, 0.62 * e, t, rgb("f08a2c"), rgb("f08a2c"), "tigre", 10720, mira=-1)
        rotulo(im, "TINTENTIGER", x + 250, 930, 48, rgb("f08a2c"), t, 10730, esc=e)
    x = X(1974)
    if visible(x) and t >= tBlitz - 0.15:
        e = _pop(t, tBlitz - 0.15)
        _cuelga(im, x, 600, t, 10740)
        plumon(im, x, 400, 1.2 * e, t, AZUL_REAL, rgb("e8b53e"), "rayo", 10750, mira=1)
        rotulo(im, "TINTENBLITZ", x, 150, 58, AZUL_REAL, t, 10760, esc=e, alfa=1 - pr(t, tPirat - 0.4, tPirat))
    _sello(im, t, 1974, cx, tBlitz + 0.1)
    x = X(1977)
    if visible(x) and t >= tPirat - 0.15:
        e = _pop(t, tPirat - 0.15)
        _cuelga(im, x, 600, t, 10770)
        plumon(im, x, 400, 1.3 * e, t, rgb("2f4a8a"), rgb("2b2b33"), "pirata", 10780, mira=-1)
        rotulo(im, "SUPER-PIRAT", x, 140, 58, ROJO_M, t, 10790, esc=e)
        if t >= tVendido - 0.3:
            k = _pop(t, tVendido - 0.3)
            trofeo(im, x + 300, 470, 1.0 * k, t, seed=10800)
            rotulo(im, "EL MÁS VENDIDO", x + 300, 830, 56, AMARILLO_S, t, 10801, esc=k, alfa=1 - pr(t, tSeco - 0.6, tSeco))
            rotulo(im, "DE ALEMANIA", x + 300, 895, 48, AMARILLO_S, t, 10802, esc=k, alfa=1 - pr(t, tSeco - 0.6, tSeco))
    _sello(im, t, 1977, cx, tSetenta2 + 0.4)

    # f5 · el plumón seco: el aire echa a perder el azufre → finales de los 80: azúcar
    x = X(1988)
    if visible(x, 700) and t >= tSeco - 0.6:
        e = _pop(t, tSeco - 0.6, 0.5)
        y = 300
        tapa = 1 - e_back(pr(t, tSeco - 0.1, tSeco + 0.35))
        p = borratintas(im, x + 40, y, 2.3 * e, t, rot=0.0, tapa_b=tapa, tapa_a=1.0, seed=10900)
        px_, py_ = p["borra"]
        apagado = suave(pr(t, tAire, tAire + 1.6)) * (1 - suave(pr(t, tAzucar + 0.3, tAzucar + 1.0)))
        if t >= tAzufre - 0.2:
            _azufre(im, px_ - 40, py_ + 150, t, apagado, 10910)
            rotulo(im, "AZUFRE", px_ - 40, py_ + 260, 52, AMARILLO_S, t, 10930, esc=_pop(t, tAzufre - 0.2))
        if t >= tAire - 0.5:                                                 # moléculas de O₂ que llegan flotando
            huye = suave(pr(t, tAzucar + 0.2, tAzucar + 1.0))
            for k in range(3):
                u = e_out(pr(t, tAire - 0.5 + 0.25 * k, tAire + 0.8 + 0.25 * k))
                ox = lerp(-150 + 380 * k, px_ + 60 + 110 * k, u) - 500 * huye
                oy = lerp(-120, py_ + 90 + 40 * math.sin(k * 2), u) + 10 * math.sin(t * 3 + k) - 200 * huye
                molecula_o2(im, ox, oy, 0.9, t, seed=10940 + 10 * k)
            if apagado > 0.3:
                rotulo(im, "+ AIRE = SECO", px_ + 380, py_ + 170, 56, rgb("a8b0b8"), t, 10970, esc=e_back(pr(t, tAire + 0.6, tAire + 0.9)),
                       alfa=1 - pr(t, tAzucar - 0.4, tAzucar))
        if t >= tAzucar - 0.5:                                               # caen los cubos de azúcar (aplastan al tocar)
            for k in range(3):
                u = pr(t, tAzucar - 0.5 + 0.18 * k, tAzucar - 0.1 + 0.18 * k)
                yy = lerp(-100, py_ + 120 + 10 * k, u * u)
                rot = 0.3 * k + 2 * u
                cubo_azucar(im, px_ + 140 + 120 * k, yy, 1.3 * (1 + 0.15 * math.sin(math.pi * pr(t, tAzucar - 0.1 + 0.18 * k,
                                                                                                tAzucar + 0.2 + 0.18 * k))),
                            t, seed=10980 + 10 * k, rot=rot)
            rotulo(im, "+ AZÚCAR", px_ + 640, py_ + 150, 70, AZUL_REAL, t, 10990, esc=e_back(pr(t, tAzucar, tAzucar + 0.3)))
            destellos(im, px_ - 40, py_ + 150, 120, t, n=8, seed=10995, f=pr(t, tAzucar + 0.3, tAzucar + 0.8), col=AMARILLO_S)
    if tCulpa - 0.2 <= t < tAire + 0.2:
        rotulo(im, "NO ERA TU CULPA", 960, 110, 76, VERDE_C, t, 11000, esc=e_back(pr(t, tCulpa - 0.2, tCulpa + 0.15)),
               alfa=1 - pr(t, tAire - 0.2, tAire + 0.2))
    _sello(im, t, 1988, cx, tOchenta + 0.15, "FINALES DE LOS 80")

    # Kuri, el guía, abajo a la izquierda: reacciona
    if T_INI + 0.3 < t:
        cara = "normal"
        if tMuerte - 0.1 < t < tMuerte + 1.8 or tAsesino < t < tAsesino + 1.5:
            cara = "susto"
        elif tVendido < t < tVendido + 1.6 or tCulpa < t < tCulpa + 1.8 or t > tAzucar + 0.3:
            cara = "feliz"
        e = e_back(pr(t, T_INI + 0.3, T_INI + 0.8))
        kuri(im, 170, 900 + 8 * math.sin(t * 2.2), 1.15 * e, t, cara=cara, rot=0.08 * math.sin(t * 1.3),
             brazos=(0.5 + 0.6 * (cara == "feliz"), 0.5 + 0.6 * (cara == "feliz")), seed=11100)
    return im


VERDE_C = rgb("3f8a3a")


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
