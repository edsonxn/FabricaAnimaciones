# -*- coding: utf-8 -*-
"""PLANO B (frases 2-3): «Pero aquí viene lo raro» → TODO SE CONGELA (el cuadro del horno se queda quieto y pierde color);
Kuri entra de un salto, mete un termómetro junto a la boca: el mercurio amaga subir y se regresa a 37 °C, «ni un solo grado»
(+0 °C); sello «¡ENGAÑO!» y el fuego se deshace en humo. «¿Quién te está engañando?» → la cámara se mete a la boca y la acuarela
se desborda a la LENGUA (papilas): una sombrita con un cerillo se asoma y se esconde; Kuri se agacha (anticipación), salta en arco
estirándose, aterriza aplastándose con salpicadura y se mete entre las papilas."""
import math

import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, cinta, curva, degradado, e_back, e_out, elipse, forma, lavado, lerp, linea,
                      mancha_pts, pr, rgb, rotulo, rrect, suave, terminar)
from comun import cache, desborde, ww
from personajes import AMARILLO, BLANCO, KURI, ROSA, destello, kuri, pregunta
from piezas_chile import NARANJA, ROJO, llamas
import plano_a as PA
from utileria import termometro, vapor

T_INI = PA.T_FIN
DESBORDE = False                     # el congelado ya es la transición
G = "gancho"
tPero, tRaro, tTu, tBoca, tNo, tQuemando = (ww(G, 2, "pero"), ww(G, 2, "raro"), ww(G, 2, "tu"), ww(G, 2, "boca"),
                                            ww(G, 2, "no"), ww(G, 2, "quemando"))
tNi, tGrado, tEs, tEngano = ww(G, 2, "no hay"), ww(G, 2, "quimica"), ww(G, 2, "es un"), ww(G, 2, "engano")
tY, tQuien, tEnganando, tKuri, tMeter, tLengua = (ww(G, 3, "y"), ww(G, 3, "quien"), ww(G, 3, "enganando"), ww(G, 3, "kuri"),
                                                 ww(G, 3, "meter"), ww(G, 3, "lengua"))
T_CONG = tPero - 0.25                # el instante que se congela
Z_CONG = PA.camara(T_CONG)
BOCA_P = PA.a_mundo((PA.BOCA[0], PA.BOCA[1] + 8), Z_CONG)
T_LENGUA = tQuien - 0.15             # la acuarela se desborda a la lengua
TERMO = (1060, 760)                  # base del termómetro
NIV37 = 0.38


def _congelado():
    return PA.cuadro_crudo(T_CONG, con_llamas=False)


def congelado():
    return cache("congelado", _congelado)


def _gris(im, k):
    g = im.mean(2, keepdims=True)
    return im * (1 - k) + (g * np.array([1.04, 1.0, 0.92], np.float32)) * k


# ------------------------------------------------------------ escena 1: el engaño
def _llamas_congeladas(im, t):
    """El fuego quieto (fase congelada); tras «engaño» se deshace en humo."""
    f = 1 - suave(pr(t, tEngano + 0.05, tEngano + 0.45))
    tq = T_CONG
    for d in (-1, 1):
        llamas(im, BOCA_P[0] + d * 70 * Z_CONG, BOCA_P[1] + 6 * Z_CONG, 1.0 * Z_CONG * (1 + 0.15 * (1 - f)), tq, n=4,
               ang=-math.pi / 2 + d * 1.42, seed=8600 + 50 * (d + 1), f=f)
    h = pr(t, tEngano + 0.05, tEngano + 1.3)
    if 0 < h < 1:                                                  # humo gris que sube y se abre
        for k in range(6):
            a = -math.pi / 2 + (k - 2.5) * 0.45
            r = (40 + 240 * e_out(h)) * Z_CONG
            x = BOCA_P[0] + math.cos(a) * r
            y = BOCA_P[1] + math.sin(a) * r * 0.8 - 80 * h
            lavado(im, mancha_pts(x, y, (50 + 70 * h) * Z_CONG, 7600 + k, irreg=0.25), rgb("a7a29b"), 0.5 * (1 - h), 7610 + k)


def _mercurio(t):
    n = NIV37
    n += 0.24 * math.sin(math.pi * pr(t, tNo - 0.1, tQuemando + 0.1)) * (1 - pr(t, tQuemando, tQuemando + 0.3))   # amaga subir
    s = pr(t, tNi, tGrado + 0.2)                                    # «no hay fuego: es química»: tiembla y se regresa
    n += 0.05 * math.sin(s * math.pi * 4) * (1 - s)
    return n


def _kuri_pos(t):
    """Kuri entra de un salto (arco), se pone junto al termómetro y luego va por el fuego."""
    u = pr(t, tPero + 0.05, tRaro + 0.1)
    x = lerp(W + 140, 1330, e_out(u))
    y = lerp(260, 430, e_out(u)) - 160 * math.sin(math.pi * u)
    if t > tEs - 0.1:
        v = pr(t, tEs - 0.1, tEngano + 0.05)
        x = lerp(x, BOCA_P[0] + 300, e_back(v, 1.2))
        y = lerp(y, BOCA_P[1] - 170, e_back(v, 1.2)) - 80 * math.sin(math.pi * v)
    return x, y


def escena_engano(t):
    k = suave(pr(t, tPero - 0.15, tPero + 0.2)) * (1 - suave(pr(t, tY - 0.1, tY + 0.3)))
    im = _gris(congelado(), 0.78 * k).copy()
    _llamas_congeladas(im, t)
    if k > 0.05:                                                   # «tiempo detenido»: marco de pausa
        for d in (-1, 1):
            forma(im, rrect(1780 + d * 28, 120, 30, 90, 8), BLANCO, t, 7700 + d, tinta=3.4, alfa=k)
    # Kuri
    kx, ky = _kuri_pos(t)
    if t > tPero:
        e = e_back(pr(t, tPero, tPero + 0.35))
        cara = "susto" if tNo < t < tQuemando + 0.2 else ("apretados" if tEngano - 0.1 < t < tEngano + 0.4 else "normal")
        rot = 0.25 * math.sin(t * 14) * pr(t, tGrado - 0.2, tGrado + 0.1) * (1 - pr(t, tGrado + 0.4, tGrado + 0.6))   # niega
        kuri(im, kx, ky + 6 * math.sin(t * 3.1), 1.5 * e, t, cara=cara, rot=rot,
             brazos=(0.5, 1.6 if tBoca < t < tGrado + 0.5 else 0.5), seed=7300)
        if tRaro - 0.1 < t < tTu + 0.4:
            pregunta(im, kx + 70, ky - 170, 1.2 * e_back(pr(t, tRaro - 0.1, tRaro + 0.2)), t, seed=7310)
    # termómetro: entra desde abajo con rebote
    u = pr(t, tTu - 0.1, tBoca + 0.1)
    if u > 0 and t < tEs + 0.2:
        sale = e_out(pr(t, tEs - 0.2, tEs + 0.2))
        yb = TERMO[1] + 600 * (1 - e_back(u, 1.3)) + 700 * sale
        n = _mercurio(t)
        termometro(im, TERMO[0], yb, 2.0, t, n, seed=7320)
        y37 = yb - 170 * 2.0 * NIV37
        if t > tQuemando:
            e3 = e_back(pr(t, tQuemando, tQuemando + 0.25))
            forma(im, rrect(TERMO[0] + 200, y37, 250 * e3 + 1, 110 * e3 + 1, 24), BLANCO, t, 7323, tinta=4)
            rotulo(im, "37 °C", TERMO[0] + 200, y37, 92, rgb("e0453a"), t, 7321, esc=e3)
        if t > tSolo():
            e4 = e_back(pr(t, tSolo(), tSolo() + 0.25))
            forma(im, rrect(TERMO[0] + 200, y37 - 140, 250 * e4 + 1, 110 * e4 + 1, 24), BLANCO, t, 7324, tinta=4)
            rotulo(im, "QUÍMICA", TERMO[0] + 200, y37 - 140, 80, rgb("3f6fb8"), t, 7322, esc=e4)
        if tNo - 0.1 < t < tQuemando + 0.2:                        # la flecha del calor que «amaga»
            vapor(im, TERMO[0], yb - 350, 1.2, t, n=2, seed=7330, alfa=0.7)
    # sello «¡ENGAÑO!»
    quita = 1 - pr(t, tY - 0.05, tY + 0.35)
    if t > tEngano - 0.02 and quita > 0:
        v = pr(t, tEngano - 0.02, tEngano + 0.16)
        esc = lerp(1.8, 1.0, e_out(v))
        cx, cy = 1180, 360
        caja = rrect(cx, cy, 760 * esc, 210 * esc, 26 * esc, rot=-0.12)
        linea(im, caja, 12 * esc, col=rgb("c8322a"), seed=7340, t=t, cerrado=True, alfa=clamp(v * 2) * 0.9 * quita)
        rotulo(im, "¡ENGAÑO!", cx, cy, 150, rgb("e0453a"), t, 7341, rot=-0.12, esc=esc, alfa=clamp(v * 2) * quita)
        if v < 1:
            for j in range(10):                                    # golpe: rayitas de impacto
                a = j * 0.628
                r0, r1 = 400 * esc, 400 * esc + 90 * e_out(v)
                linea(im, [(cx + r0 * math.cos(a), cy + r0 * 0.42 * math.sin(a)),
                           (cx + r1 * math.cos(a), cy + r1 * 0.42 * math.sin(a))], 6, seed=7350 + j, t=t, alfa=1 - v)
    # sacudida del sello
    sh = math.exp(-max(0.0, t - tEngano) * 14) if t > tEngano else 0
    if sh > 0.02:
        im = np.roll(im, int(14 * sh * math.sin(t * 90)), axis=1)
    # zoom hacia la boca antes de pasar a la lengua
    z = 1 + 0.9 * suave(pr(t, tY - 0.05, T_LENGUA + 0.5))
    if z > 1.001:
        im = PA.zoom(im, BOCA_P[0], BOCA_P[1], z)
    return im


def tSolo():
    return ww(G, 2, "quimica")


# ------------------------------------------------------------ escena 2: la lengua
def _fondo_lengua():
    im = np.empty((H, W, 3), np.float32)
    degradado(im, rgb("5a1a24"), rgb("8a2a34"), 0, H * 0.6)
    lavado(im, mancha_pts(W / 2, 130, 600, 7400, irreg=0.1, ry=200), rgb("3a0e16"), 0.6, 7401, humedo=12)   # fondo de la garganta
    forma(im, curva([(W / 2 - 40, 0), (W / 2 + 40, 0), (W / 2 + 34, 170), (W / 2, 220), (W / 2 - 34, 170)], 6, True),
          rgb("d0606a"), 0.0, 7402, tinta=4)                                                               # campanilla
    for k in range(9):                                             # dientes de arriba
        x = 140 + k * 205
        forma(im, rrect(x, 40, 170, 150, 50), rgb("fbf5e8"), 0.0, 7410 + k, tinta=4, sombra=(rgb("e3dccb"), 0, 18, 0.5))
    lengua = curva([(-60, H * 0.5), (W * 0.25, H * 0.40), (W * 0.5, H * 0.37), (W * 0.75, H * 0.40), (W + 60, H * 0.5),
                    (W + 60, H + 60), (-60, H + 60)], 8, True)
    forma(im, lengua, rgb("ec8f98"), 0.0, 7420, tinta=5, sombra=(rgb("c96a74"), 0, 40, 0.5), luz=(BLANCO, 0, -30, 0.18))
    linea(im, curva([(W / 2, H * 0.44), (W / 2 + 8, H * 0.7), (W / 2 - 4, H)], 6), 5, seed=7421, alfa=0.5)   # surco central
    return im


def fondo_lengua():
    return cache("lengua", _fondo_lengua)


PAPILAS = []
_rg = np.random.default_rng(7430)
for _ in range(70):
    _x, _y = _rg.uniform(0, W), _rg.uniform(H * 0.45, H + 20)
    PAPILAS.append((_x, _y, 10 + 22 * (_y - H * 0.4) / (H * 0.6)))
PAPILAS.sort(key=lambda p: p[1])
HUECO = (900, 780)                   # entre estas papilas se esconde la sombrita y se mete Kuri


def _papilas(im, t, y_min=0, y_max=H + 100):
    for k, (x, y, r) in enumerate(PAPILAS):
        if y_min <= y < y_max and math.hypot(x - HUECO[0], (y - HUECO[1]) * 1.6) > 70:
            forma(im, elipse(x, y, r, r * 0.62), rgb("f29aa4") if k % 5 else rgb("e5707e"), t, 7440 + k, tinta=1.4, sombra=(rgb("c96a74"), 0, r * 0.35, 0.5), luz=(BLANCO, -r * 0.3, -r * 0.3, 0.2), amp=0.5)


def _sombrita(im, t):
    """La que te engaña: se asoma con un cerillo (ojos amarillos) y se esconde."""
    asoma = e_back(pr(t, tQuien + 0.05, tQuien + 0.4)) * (1 - e_out(pr(t, tEnganando + 0.45, tEnganando + 0.75)))
    if asoma <= 0.01:
        ojos = 0.6 * (1 if (t % 1.3) < 1.15 else 0) * pr(t, tLengua + 0.3, tLengua + 0.6)   # al final solo brillan los ojos
        if ojos > 0:
            for d in (-1, 1):
                brillo(im, HUECO[0] + 80 + d * 22, HUECO[1] + 20, 12, AMARILLO, 1.6 * ojos)
        return
    S = 1.7
    x, y = HUECO[0] + 80, HUECO[1] + 20 + 110 * (1 - asoma)
    forma(im, curva([(-40, 40), (-36, -22), (0, -48), (36, -22), (40, 40)], 6, True) * S + np.array([x, y], np.float32),
          rgb("3a2448"), t, 7460, tinta=3.4)
    for d in (-1, 1):
        forma(im, elipse(x + d * 14 * S, y - 14 * S, 8 * S, 10 * S), AMARILLO, t, 7461 + d, tinta=0)
        brillo(im, x + d * 14 * S, y - 14 * S, 12 * S, AMARILLO, 0.6)
    cx, cy = x + 56 * S, y - 46 * S                                 # cerillo encendido
    linea(im, [(x + 30 * S, y - 6 * S), (cx, cy)], 8, col=rgb("e9d2a0"), seed=7465, t=t)
    forma(im, elipse(cx, cy, 8, 9), rgb("c8322a"), t, 7467, tinta=2)
    llamas(im, cx, cy - 4, 0.55, t, n=3, seed=7466)
    _papilas(im, t, y_min=HUECO[1] + 30, y_max=HUECO[1] + 200)       # papilas delante: se asoma DETRÁS de ellas


def escena_lengua(t):
    im = fondo_lengua().copy()
    _papilas(im, t, y_max=HUECO[1] - 10)
    _sombrita(im, t)
    # Kuri: entra grande arriba, se agacha (anticipación), salta en arco estirándose, aterriza aplastado y se mete
    t0, t1, t2 = tKuri - 0.1, tMeter - 0.12, tLengua + 0.05
    if t > t0:
        if t < t1:                                                 # entra y se agacha
            u = pr(t, t0, t0 + 0.35)
            x, y = lerp(W + 150, 1500, e_out(u)), 330
            ag = math.sin(math.pi * pr(t, t1 - 0.3, t1))           # aplastar antes de saltar
            s, sx, rot = 1.4, 1 + 0.25 * ag, 0.0
            y += 26 * ag
        elif t < t2:                                               # vuelo: estirado a lo largo de la velocidad
            u = pr(t, t1, t2)
            x = lerp(1500, HUECO[0], u)
            y = lerp(330, HUECO[1] - 40, u) - 300 * math.sin(math.pi * u)
            s = lerp(1.4, 1.0, u)
            sx = 0.78
            vx, vy = HUECO[0] - 1500, (HUECO[1] - 370) - 300 * math.pi * math.cos(math.pi * u)
            rot = math.atan2(vy, vx) - math.pi / 2 if False else lerp(-0.6, 0.5, u)
        else:                                                      # aterriza aplastado, rebota y se hunde
            v = t - t2
            x, y = HUECO[0], HUECO[1] - 40 + 140 * suave(pr(t, t2 + 0.35, t2 + 1.0))
            s = 1.0 * (1 - suave(pr(t, t2 + 0.35, t2 + 1.0)))
            sx = 1 + 0.45 * math.exp(-v * 7) * math.cos(v * 26)
            rot = 0.0
        if s > 0.05:
            kuri(im, x, y, s, t, cara="feliz" if t < t2 else "apretados", rot=rot, sx=sx, brazos=(1.8, 1.8) if t1 < t < t2 else (0.5, 0.5),
                 seed=7300)
    _papilas(im, t, y_min=HUECO[1] - 10)                          # la fila de delante lo tapa: se mete entre las papilas
    if t > t2:                                                     # salpicadura de saliva y anillos
        v = pr(t, t2, t2 + 0.8)
        for j in range(3):
            w = clamp(v * 1.6 - j * 0.25)
            if 0 < w < 1:
                linea(im, elipse(HUECO[0], HUECO[1] + 10, 60 + 260 * w, 20 + 80 * w), 6 * (1 - w), col=BLANCO, seed=7480 + j,
                      t=t, cerrado=True, alfa=0.8 * (1 - w))
        for j in range(9):
            a = -math.pi / 2 + (j - 4) * 0.33
            if v < 1:
                x = HUECO[0] + math.cos(a) * 260 * v
                y = HUECO[1] + math.sin(a) * 200 * v + 380 * v * v
                forma(im, elipse(x, y, 9, 11), rgb("e8f7fb"), t, 7490 + j, tinta=2, alfa=1 - v)
        if v < 0.6:
            destello(im, HUECO[0] + 70, HUECO[1] - 60, 0.9, t, seed=7499)
    if tQuien < t < tEnganando + 0.6:
        rotulo(im, "¿QUIÉN?", 1380, 470, 96, AMARILLO, t, 7500, rot=0.08, esc=e_back(pr(t, tQuien, tQuien + 0.3)))
    return im


def cuadro_crudo(t):
    if t < T_LENGUA:
        return escena_engano(t)
    u = pr(t, T_LENGUA, T_LENGUA + 0.7)
    if u < 1:
        return desborde(escena_engano(t), escena_lengua(t), u, BOCA_P[0], BOCA_P[1])
    return escena_lengua(t)


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
