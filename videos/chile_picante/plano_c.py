# -*- coding: utf-8 -*-
"""PLANO C (gancho f4 + lengua f0-f5) — ANIMACIÓN NUEVA #1: la LLAVE FALSA.
g4 la sombrita del cerillo sale de entre las papilas: es la CAPSAICINA (anillo con cara + cola que termina en llave) ·
l0 «mira de cerca»: la acuarela se desborda al MICROMUNDO: un nervio amarillo cruza el cuadro y le brotan candados = las
alarmas de calor (TRPV1) · l1 un termómetro sube a 43 °C, las ondas de calor llegan al candado 1 y su argolla SALTA (foco
rojo) · l2 la capsaicina nada en arco hasta el candado 2, mete su cola-llave (anticipación, aplasta), gira… y abre SIN calor
(el termómetro sigue en 37) · l3 la chispa corre por el nervio, la cámara la sigue y aparece el CEREBRO: sirena y «¡FUEGO!» ·
l4 retrato real de David Julius en camafeo + medalla Nobel 2021 · l5 tarjeta de Amrit + goma azul sin morder; la niña muerde
el chile «a propósito»."""
import math

import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, curva, degradado, e_back, e_out, elipse, forma, lavado, lerp, linea,
                      mancha_pts, pr, rgb, rotulo, rrect, suave, terminar)
from comun import cache, desborde, ww
from personajes import AMARILLO, BLANCO, destello, exclama, kuri
from personajes_ia import camafeo, retrato
from piezas_borra import clip_cuadro, tarjeta, tele
from piezas_chile import llamas
from piezas_picante import ORO, ROJO_A, candado, capsaicina, cerebro, nervio
from tarjetas_chile import TARJETAS
from utileria import termometro, vapor
import plano_b as PB

G, L = "gancho", "lengua"
T_INI = ww(G, 4, "culpable") - 0.35
tCulpable, tCaps0, tQuema0, tLlave0, tAlarmas0 = (ww(G, 4, "culpable"), ww(G, 4, "capsaicina"), ww(G, 4, "quema"),
                                                 ww(G, 4, "llave"), ww(G, 4, "alarmas"))
tMira, tLengua, tNervios, tCerraduras, tAlarmas, tCalor = (ww(L, 0, "mira"), ww(L, 0, "lengua"), ww(L, 0, "nervios"),
                                                           ww(L, 0, "cerraduras"), ww(L, 0, "alarmas"), ww(L, 0, "calor"))
tCada, tAbre1, tPasa, tCuarenta, tGrados, tQuema = (ww(L, 1, "cada"), ww(L, 1, "abre"), ww(L, 1, "pasa"), ww(L, 1, "cuarenta"),
                                                    ww(L, 1, "grados"), ww(L, 1, "quema"))
tCaps, tLlave, tMete, tCerradura, tAbre2, tSin = (ww(L, 2, "capsaicina"), ww(L, 2, "llave"), ww(L, 2, "mete"),
                                                  ww(L, 2, "cerradura"), ww(L, 2, "abre"), ww(L, 2, "sin"))
tNervio, tManda, tSenal, tCerebro, tFuego = (ww(L, 3, "nervio"), ww(L, 3, "manda"), ww(L, 3, "senal"), ww(L, 3, "cerebro"),
                                             ww(L, 3, "fuego"))
tDescubrio, tJulius, tNobel, tDosMil = ww(L, 4, "descubrio"), ww(L, 4, "julius"), ww(L, 4, "nobel"), ww(L, 4, "dos mil")
tAmrit, tGoma, tYaSabes, tMalo, tMuerde, tProposito = (ww(L, 5, "amrit"), ww(L, 5, "goma"), ww(L, 5, "ya sabes"),
                                                       ww(L, 5, "malo"), ww(L, 5, "muerde"), ww(L, 5, "proposito"))
T_FIN = ww("escala", 0, "y")
T_MICRO = tMira - 0.25

# micromundo (coordenadas de MUNDO; la cámara se corre a la derecha en l3)
NERV = [(-200, 760), (300, 700), (700, 760), (1100, 690), (1500, 740), (1900, 620), (2300, 470), (2560, 330)]
CANDADOS = [(480, 640), (880, 668), (1260, 610), (1640, 650)]       # centro del cuerpo (encima del nervio)
CEREBRO = (2340, 320)
TERMO = (150, 560)
PAN = 760                                                              # cuánto se corre la cámara


def _pan(t):
    return PAN * suave(pr(t, tManda - 0.2, tCerebro + 0.3)) * (1 - suave(pr(t, tDescubrio - 0.6, tDescubrio + 0.2)) * 0.55)


def _fondo_micro():
    im = np.empty((H, W + PAN, 3), np.float32)
    degradado(im, rgb("f6c9cf"), rgb("e9a0ab"), 0, H)
    rg = np.random.default_rng(1201)
    for k in range(38):                                               # células del tejido
        x, y = rg.uniform(-60, W + PAN + 60), rg.uniform(-60, H + 60)
        r = rg.uniform(60, 130)
        lavado(im, mancha_pts(x, y, r, 1210 + k, 0.2), rgb("f9dde1"), 0.45, 1210 + k, humedo=10)
        lavado(im, mancha_pts(x + 8, y + 4, r * 0.18, 1260 + k, 0.2), rgb("d98a98"), 0.35, 1260 + k, humedo=4)
    return im


def fondo_micro(pan):
    f = cache("micro", _fondo_micro)
    x0 = int(clamp(pan, 0, PAN))
    return f[:, x0:x0 + W].copy()


def _goma(im, x, y, s, t, rot, seed):
    from acuarela import tr
    T = lambda p: tr(np.asarray(p, np.float32), x, y, s, rot)
    forma(im, T(rrect(-45, 0, 90, 70, 12)), rgb("e35d6a"), t, seed, tinta=4 * s, sombra=(rgb("b03a48"), 0, 10, 0.5))
    forma(im, T(rrect(45, 0, 90, 70, 12)), rgb("3f6fc8"), t, seed + 1, tinta=4 * s, sombra=(rgb("2a4a90"), 0, 10, 0.5))


# ------------------------------------------------------------ fase 1: en la lengua, sale la capsaicina
def escena_lengua(t):
    im = PB.fondo_lengua().copy()
    PB._papilas(im, t, y_max=PB.HUECO[1] - 10)
    hx, hy = PB.HUECO
    e = e_back(pr(t, tCulpable - 0.25, tCulpable + 0.25), 1.4)
    y = lerp(hy + 140, hy - 160, e)
    sx = 1 + 0.25 * math.sin(math.pi * pr(t, tCulpable - 0.35, tCulpable - 0.2))     # se aplasta antes de saltar
    punta = capsaicina(im, hx - 40, y, 2.0 * sx, t, rot=-0.12 + 0.08 * math.sin(t * 3), seed=1300,
                       cara="normal", boca="sonrisa")
    PB._papilas(im, t, y_min=hy - 10)
    if t > tCaps0 - 0.1:
        rotulo(im, "CAPSAICINA", hx - 40, hy - 420, 96, ROJO_A, t, 1301, rot=-0.04, esc=e_back(pr(t, tCaps0 - 0.1, tCaps0 + 0.25)))
    if t > tQuema0 - 0.1:                                             # «no quema nada»: cerillo apagado con humito
        v = pr(t, tQuema0 - 0.1, tQuema0 + 0.4)
        vapor(im, hx - 260, hy - 260, 1.0, t, n=2, seed=1302, alfa=0.8 * (1 - pr(t, tLlave0, tLlave0 + 0.4)))
    if t > tLlave0 - 0.1:                                             # la llave brilla
        destello(im, punta[0] - 20, punta[1], 1.3 * e_back(pr(t, tLlave0 - 0.1, tLlave0 + 0.2)), t, seed=1303)
        brillo(im, punta[0] - 40, punta[1], 120, rgb("fff0a0"), 0.5)
        rotulo(im, "LLAVE FALSA", punta[0] + 40, punta[1] + 110, 64, ORO, t, 1304, rot=0.06,
               esc=e_back(pr(t, tLlave0 + 0.2, tLlave0 + 0.5)))
    if t > tAlarmas0 - 0.15:                                          # tres candaditos se asoman en las papilas
        for k, (cx, cy) in enumerate(((420, 680), (1640, 880), (1820, 640))):
            ek = e_back(pr(t, tAlarmas0 - 0.15 + 0.1 * k, tAlarmas0 + 0.2 + 0.1 * k))
            candado(im, cx, cy, 1.1 * ek, t, abre=0, alarma=0.3, seed=1310 + 10 * k)
    return im


# ------------------------------------------------------------ fase 2: micromundo
def _abre1(t):
    a = e_back(pr(t, tPasa, tPasa + 0.35), 2.2)
    return a * (1 - suave(pr(t, tQuema + 0.6, tQuema + 1.1)))


def _abre2(t):
    return e_back(pr(t, tAbre2 - 0.05, tAbre2 + 0.3), 2.2)


def _caps_pos(t):
    """Posición de la capsaicina (anillo) y cuánto se aplasta: entra por la izquierda en arco y mete la llave."""
    cx, cy = CANDADOS[1]
    llega = (cx - 428, cy + 26)                                       # anillo tal que la PUNTA de la llave quede en el ojo
    if t < tCaps - 0.4:
        return None
    u = pr(t, tCaps - 0.4, tMete)
    x0, y0 = -200, 330
    ant = math.sin(math.pi * pr(t, tMete - 0.25, tMete)) * 30        # retrocede antes de meterla
    x = lerp(x0, llega[0], e_out(u)) - ant
    y = lerp(y0, llega[1], u) - 220 * math.sin(math.pi * u)
    empuja = e_back(pr(t, tMete, tMete + 0.3), 2.0) * 24
    return x + empuja, y, 1.0 + 0.12 * math.sin(math.pi * pr(t, tMete, tMete + 0.3))


def escena_micro(t):
    pan = _pan(t)
    im = fondo_micro(pan)
    ox = -pan

    def P(p):
        return (p[0] + ox, p[1])
    # el nervio entra pintándose
    crece = e_out(pr(t, T_MICRO + 0.3, tNervios + 0.4))
    chispa = None
    if tManda - 0.1 < t < tFuego + 0.6:
        chispa = 0.2 + 0.85 * e_out(pr(t, tManda - 0.1, tCerebro))
    if crece > 0:
        pts = [P(p) for p in NERV]
        npts = max(2, int(round(len(pts) * crece)))
        nervio(im, pts[:npts], t, seed=1400, ancho=40, chispa=chispa if npts == len(pts) else None)
    if T_MICRO + 0.2 < t < tCerraduras + 0.4:                         # dónde estamos (para que no arranque vacío)
        rotulo(im, "DENTRO DE TU LENGUA", 960, 300, 92, ROJO_A, t, 1405, rot=-0.025,
               esc=e_back(pr(t, T_MICRO + 0.2, T_MICRO + 0.55)), alfa=1 - pr(t, tCerraduras, tCerraduras + 0.4))
    # candados
    a1, a2 = _abre1(t), _abre2(t)
    for k, (cx, cy) in enumerate(CANDADOS):
        ek = e_back(pr(t, tCerraduras - 0.15 + 0.12 * k, tCerraduras + 0.2 + 0.12 * k))
        if ek <= 0.01:
            continue
        abre = a1 if k == 0 else (a2 if k == 1 else 0.0)
        alarma = abre if k < 2 else 0.0
        x, y = P((cx, cy))
        linea(im, [(x, y + 40), (x, y + 70)], 8, seed=1410 + k, t=t)              # tallo pegado al nervio
        candado(im, x, y, 1.5 * ek, t, abre=abre, alarma=alarma, seed=1420 + 10 * k)
    if tAlarmas - 0.1 < t < tCada + 0.3:
        x, y = P(CANDADOS[0])
        rotulo(im, "ALARMAS DE CALOR", 960, 240, 84, ROJO_A, t, 1460, rot=-0.03, esc=e_back(pr(t, tAlarmas - 0.1, tAlarmas + 0.2)),
               alfa=1 - pr(t, tCada, tCada + 0.3))
        rotulo(im, "TRPV1", x, y + 150, 46, TINTA, t, 1461, tinta=False, alfa=pr(t, tAlarmas, tAlarmas + 0.3))
    # f1: termómetro + calor de verdad sobre el candado 1
    tm = pr(t, tCada - 0.3, tCada + 0.1) * (1 - pr(t, tNervio - 0.2, tNervio + 0.2))
    if tm > 0:
        nivel = 0.38 + 0.36 * e_out(pr(t, tAbre1, tCuarenta)) * (1 - pr(t, tQuema + 0.4, tQuema + 1.0))
        x, y = P(TERMO)
        termometro(im, x, y + 120, 1.6 * e_back(tm), t, nivel, seed=1470)
        if t > tCuarenta - 0.1:
            caliente = 1 - pr(t, tQuema + 0.4, tQuema + 1.0)
            forma(im, rrect(x + 160, y - 120, 230, 100, 22), BLANCO, t, 1471, tinta=4)
            rotulo(im, "43 °C" if caliente > 0.5 else "37 °C", x + 160, y - 120, 80, ROJO_A if caliente > 0.5 else rgb("3f6fb8"),
                   t, 1472, esc=e_back(pr(t, tCuarenta - 0.1, tCuarenta + 0.2)))
        if tAbre1 - 0.2 < t < tQuema + 0.6:                          # ondas de calor que viajan al candado 1
            cx, cy = P(CANDADOS[0])
            for j in range(3):
                u = ((t - tAbre1) * 1.2 + j / 3) % 1
                xx = lerp(x + 40, cx - 60, u)
                linea(im, curva([(xx - 10, cy - 60), (xx + 10, cy - 20), (xx - 10, cy + 20), (xx + 10, cy + 60)], 6), 7,
                      col=rgb("f08a2c"), seed=1480 + j, t=t, alfa=0.9 * math.sin(math.pi * u))
        if tQuema - 0.1 < t < tQuema + 0.8:
            cx, cy = P(CANDADOS[0])
            llamas(im, cx, cy - 120, 0.9 * (1 - pr(t, tQuema + 0.4, tQuema + 0.8)), t, n=4, seed=1490)
    # f2: la capsaicina con su llave
    cp = _caps_pos(t)
    if cp is not None and t < tDescubrio + 0.2:
        x, y, sx = cp
        x, y = P((x, y))
        gira = 0.25 * e_out(pr(t, tCerradura, tAbre2))               # gira la llave
        capsaicina(im, x, y, 1.35 * sx, t, rot=gira * 0.2, seed=1500, cara="feliz" if t > tAbre2 else "normal",
                   ondula=0.3 if t > tMete else 1.0)
        if t > tLlave - 0.1 and t < tMete + 0.2:
            rotulo(im, "LLAVE FALSA", x + 200, y - 120, 58, ORO, t, 1501, esc=e_back(pr(t, tLlave - 0.1, tLlave + 0.2)))
    if tMete - 0.05 < t < tMete + 0.4:                               # golpe al entrar
        cx, cy = P(CANDADOS[1])
        v = pr(t, tMete - 0.05, tMete + 0.4)
        linea(im, elipse(cx, cy + 10, 30 + 140 * v, 30 + 140 * v), 7 * (1 - v) + 1, col=AMARILLO, seed=1510, t=t,
              cerrado=True, alfa=1 - v)
    if tSin - 0.1 < t < tNervio + 0.3:
        x, y = P(TERMO)
        forma(im, rrect(x + 160, y + 300, 300, 100, 22), BLANCO, t, 1520, tinta=4)
        rotulo(im, "SIN CALOR", x + 160, y + 300, 66, rgb("3f6fb8"), t, 1521, esc=e_back(pr(t, tSin - 0.1, tSin + 0.2)),
               alfa=1 - pr(t, tNervio, tNervio + 0.3))
    # f3: el cerebro
    eb = e_back(pr(t, tCerebro - 0.3, tCerebro + 0.1))
    if eb > 0.01 and t < tDescubrio + 0.4:
        x, y = P(CEREBRO)
        susto = t > tFuego - 0.15
        cerebro(im, x, y + 40, 1.6 * eb, t, alarma=pr(t, tFuego - 0.3, tFuego), cara="susto" if susto else "normal",
                boca="grito" if susto else "sonrisa", seed=1530)
        if t > tFuego - 0.1:
            llamas(im, x - 330, y + 330, 1.4, t, n=6, seed=1531)
            rotulo(im, "¡FUEGO!", x - 470, y - 60, 130, ROJO_A, t, 1532, rot=-0.08,
                   esc=e_back(pr(t, tFuego - 0.1, tFuego + 0.15)) * (1 + 0.04 * math.sin(t * 30)))
            exclama(im, x + 230, y - 150, 1.6, t, seed=1533)
    # f4: Julius + Nobel
    j = pr(t, tJulius - 0.35, tJulius + 0.1) * (1 - pr(t, tAmrit - 0.4, tAmrit))
    if j > 0:
        img = retrato("julius", 300, 360)
        camafeo(im, img, 1340, 470, 1.25 * e_back(j), t, nombre="DAVID JULIUS", seed=1540)
        if t > tNobel - 0.2:
            en = e_back(pr(t, tNobel - 0.2, tNobel + 0.15))
            mx, my = 1720, 760
            linea(im, [(mx - 40, my - 200 * en), (mx, my - 80 * en), (mx + 40, my - 200 * en)], 18, col=rgb("3f6fb8"),
                  seed=1541, t=t, punta=False)
            forma(im, elipse(mx, my, 110 * en, 110 * en), ORO, t, 1542, tinta=5, sombra=(rgb("a8781e"), 0, 18, 0.55),
                  luz=(BLANCO, -20, -24, 0.35))
            rotulo(im, "NOBEL", mx, my - 22, int(46 * en) + 2, rgb("7a5212"), t, 1543, tinta=False)
            rotulo(im, "2021", mx, my + 30, int(52 * en) + 2, rgb("7a5212"), t, 1544, tinta=False)
            destello(im, mx + 80, my - 80, 1.2, t, seed=1545)
    # f5: Amrit
    if t > tAmrit - 0.4:
        _, ida, *_ = TARJETAS["amrit"]
        tarjeta(im, ida, 560, 330, 760, t, tAmrit - 0.35, T_FIN + 0.4)
        eg = e_back(pr(t, tGoma - 0.2, tGoma + 0.15)) * (1 - pr(t, tMalo - 0.2, tMalo + 0.1))
        if eg > 0.01:
            _goma(im, 1450, 520, 1.7 * eg, t, -0.12, 1550)
            if t > tYaSabes - 0.2:
                rotulo(im, "SIN MORDER", 1450, 700, 70, rgb("3f6fc8"), t, 1551, esc=e_back(pr(t, tYaSabes - 0.2, tYaSabes + 0.1)))
        en = e_back(pr(t, tMalo - 0.2, tMalo + 0.2))
        if en > 0.01:                                               # clip real: el chile más bravo, abierto con guantes
            fr = clip_cuadro("SCecAMygMBA", 296.0 + (t - tMalo) * 0.8, 560, 315)
            tele(im, fr, 1440, 560, 1.0 * en, t, seed=1560)
            capsaicina(im, 1180, 900, 1.1 * en, t, rot=-0.2, seed=1561, cara="feliz", boca="abierta")
            if t > tProposito - 0.15:
                rotulo(im, "¡A PROPÓSITO!", 1440, 170, 84, ROJO_A, t, 1562, rot=0.05,
                       esc=e_back(pr(t, tProposito - 0.15, tProposito + 0.15)))
    # Kuri con linterna mira todo (abajo a la derecha del cuadro)
    if T_MICRO < t < tCerebro:
        kuri(im, 1760, 930, 1.05, t, cara="susto" if tAbre1 + 0.1 < t < tCuarenta + 0.6 or t > tAbre2 else "normal", seed=1570,
             brazos=(0.5, 1.6 if t > tAbre2 else 0.5))
    return im


def cuadro_crudo(t):
    if t < T_MICRO:
        return escena_lengua(t)
    u = pr(t, T_MICRO, T_MICRO + 0.8)
    if u < 1:
        return desborde(escena_lengua(t), escena_micro(t), u, PB.HUECO[0], PB.HUECO[1])
    return escena_micro(t)


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
