# -*- coding: utf-8 -*-
"""PLANO E (alarma f0-f6) — ANIMACIÓN NUEVA #3: el TABLERO DE EMERGENCIA del cerebro.
f0 el cerebro grita ¡INCENDIO! y prende un tablero con 4 palancas · f1 cada palanca baja con su palabra y manda una chispa
por su cable a la cara de la niña: NARIZ (moqueo), SUDOR (frente), CARA (rubor), LÁGRIMAS (el vapor sube a la nariz y llora);
«un fuego que no existe» = las llamitas de la boca se tachan · f2 todos con su vaso de agua → ERROR · f3 Jorge: la goma azul
tallando una tinta que no se va = el vaso de agua · f4 lupa dentro de la boca: el agua solo PASEA las gotitas de aceite ·
f5 72 personas → la leche, 10 s, la barra del ardor a la mitad, ENTERA ✓ DESCREMADA ✓ · f6 el alcohol: la regla de grados,
la alarma baja de 43 a 34 °C y se dispara por debajo de TU CUERPO 37 °C."""
import math

import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, curva, degradado, e_back, e_out, elipse, forma, lavado, lerp, linea,
                      mancha_pts, pr, rgb, rotulo, rrect, suave, terminar, tr)
from comun import cache, ww
from personajes import BLANCO, gota
from personajes_ia import nina
from iconos_ia import marca_x, palomita, personita
from piezas_borra import lupa, tarjeta
from piezas_chile import llamas
from piezas_picante import AZUL_A, LECHE, ORO, ROJO_A, candado, cerebro, gotitas_aceite, goma_cara, nervio, reloj, vaso
from tarjetas_chile import TARJETAS
from utileria import vapor

A = "alarma"
T_INI = ww(A, 0, "ahora") - 0.25
tCerebro0, tIncendio, tActiva, tProtocolo = ww(A, 0, "cerebro"), ww(A, 0, "incendio"), ww(A, 0, "activa"), ww(A, 0, "protocolo")
tEscurre, tSuda, tRoja, tPicante, tNariz2, tLloras, tTodo, tFuego, tNoExiste = (
    ww(A, 1, "escurre"), ww(A, 1, "suda"), ww(A, 1, "roja"), ww(A, 1, "picante"), ww(A, 1, "nariz", 1), ww(A, 1, "lloras"),
    ww(A, 1, "todo"), ww(A, 1, "fuego"), ww(A, 1, "no existe"))
tEntonces, tTodos, tVaso, tError = ww(A, 2, "entonces"), ww(A, 2, "todos"), ww(A, 2, "vaso"), ww(A, 2, "error")
tJorge, tGoma, tProbamos, tFunciono, tGracias, tVaso3, tMismo = (
    ww(A, 3, "jorge"), ww(A, 3, "goma"), ww(A, 3, "probamos"), ww(A, 3, "funciono"), ww(A, 3, "gracias"), ww(A, 3, "vaso"),
    ww(A, 3, "mismo"))
tCaps4, tAceite, tAgua4, tLleva, tPasea, tBoca4 = (ww(A, 4, "capsaicina"), ww(A, 4, "aceite"), ww(A, 4, "agua"),
                                                   ww(A, 4, "lleva"), ww(A, 4, "pasea"), ww(A, 4, "boca"))
tPrueba, tSetenta, tLeche, tDiez, tArdor, tMitad, tEntera = (
    ww(A, 5, "prueba"), ww(A, 5, "setenta"), ww(A, 5, "leche"), ww(A, 5, "diez"), ww(A, 5, "ardor"), ww(A, 5, "mitad"),
    ww(A, 5, "no hace"))
tAlcohol, tPeor, tAlarmas6, tTreinta, tGrados, tMenos, tCuerpo = (
    ww(A, 6, "alcohol"), ww(A, 6, "peor"), ww(A, 6, "alarmas"), ww(A, 6, "treinta"), ww(A, 6, "grados"), ww(A, 6, "menos"),
    ww(A, 6, "cuerpo"))
T_FIN = ww("viaje", 0, "kuri")

PIZARRA = rgb("4a5568")
LEVERS = [(590, "NARIZ"), (760, "SUDOR"), (930, "CARA"), (1100, "LÁGRIMAS")]
T_LEV = [tEscurre, tSuda, tRoja, tLloras]
# puntos de la cara de la niña (coords locales de nina(): cabeza centrada en (0, -118), radio ~70)
CARA_LOC = [(6, -92), (-52, -146), (-46, -88), (-27, -104)]
CONECTOR = [(-70, -96), (-62, -150), (-72, -84), (-72, -112)]      # donde se pega la ventosa (borde izquierdo de la cabeza)
T_CHICA = tCaps4 - 0.5                                             # la niña se va a la esquina


def _fondo():
    im = np.empty((H, W, 3), np.float32)
    degradado(im, rgb("eef0f6"), rgb("dfe2ee"), 0, H)
    rg = np.random.default_rng(2101)
    for k in range(9):
        lavado(im, mancha_pts(rg.uniform(0, W), rg.uniform(0, H), rg.uniform(160, 340), 2101 + k, 0.3), rgb("d3d8ea"), 0.35,
               2101 + k, humedo=14)
    forma(im, rrect(W / 2, 1010, W + 200, 160, 10), rgb("c9cfe0"), 0.0, 2120, tinta=4)
    return im


def _nina_pose(t):
    u = suave(pr(t, T_CHICA, T_CHICA + 0.7))
    return lerp(1560, 1720, u), lerp(700, 840, u), lerp(2.7, 1.5, u)


def _T(x, y, s):
    return lambda p: tr(np.asarray(p, np.float32), x, y, s)


def _palanca(im, x, y, t, baja, prende, seed):
    forma(im, rrect(x, y + 40, 110, 60, 14), rgb("2f3746"), t, seed, tinta=3)
    a = lerp(-0.65, 0.65, baja)                                    # de arriba a abajo
    p1 = (x + 120 * math.sin(a), y + 40 - 120 * math.cos(a))
    linea(im, [(x, y + 40), p1], 14, col=rgb("b9c0cc"), seed=seed + 1, t=t)
    forma(im, elipse(p1[0], p1[1], 26, 26), ROJO_A, t, seed + 2, tinta=3, luz=(BLANCO, -6, -6, 0.4))
    col = lerp(rgb("6b7280"), rgb("ff5a4a"), prende)
    forma(im, elipse(x + 80, y - 70, 18, 18), col, t, seed + 3, tinta=2.6)
    if prende > 0.05:
        brillo(im, x + 80, y - 70, 40, rgb("ff5a4a"), 0.7 * prende * (0.75 + 0.25 * math.sin(t * 14)))


def _tablero(im, t, a, NX, NY, NS):
    if a <= 0.01:
        return
    e = e_back(pr(t, tActiva - 0.3, tActiva + 0.15))
    forma(im, rrect(845, 340, 720 * e + 1, 300 * e + 1, 26), PIZARRA, t, 2200, tinta=5, alfa=a,
          sombra=(rgb("2a303c"), 0, 20, 0.5))
    if e < 0.6:
        return
    Tn = _T(NX, NY, NS)
    for k, (x, lab) in enumerate(LEVERS):
        tk = T_LEV[k]
        baja = e_back(pr(t, tk - 0.25, tk + 0.05))
        _palanca(im, x, 330, t, baja, pr(t, tk - 0.05, tk + 0.2), 2210 + 10 * k)
        rotulo(im, lab, x, 450, 40, BLANCO, t, 2250 + k, alfa=a)
        # cable de la palanca a la ventosa de la cara
        ex, ey = Tn([CONECTOR[k]])[0]
        pts = [(x, 470), (x + 40, 560 + 20 * k), (lerp(x, ex, 0.6), 600 - 70 * k), (ex - 50, ey + 10), (ex, ey)]
        ch = pr(t, tk, tk + 0.55)
        nervio(im, pts, t, seed=2260 + 7 * k, ancho=12, chispa=ch if 0 < ch < 1 else None, alfa=a)
        forma(im, elipse(ex, ey, 14, 14), rgb("9aa3b4"), t, 2290 + k, tinta=2.4, alfa=a)


def _efectos_cara(im, t, NX, NY, NS):
    T = _T(NX, NY, NS)
    fade = 1 - pr(t, T_CHICA - 0.6, T_CHICA)
    if fade <= 0.01:
        return
    # NARIZ: moqueo que gotea
    f0 = pr(t, tEscurre, tEscurre + 0.3) * fade
    if f0 > 0:
        u = ((t - tEscurre) * 0.7) % 1
        x, y = T([(CARA_LOC[0][0], CARA_LOC[0][1] + 22 * u)])[0]
        gota(im, x, y, 0.22 * NS * f0, t, seed=2300, alfa=f0)
    # SUDOR: gotas que resbalan por la frente
    f1 = pr(t, tSuda, tSuda + 0.3) * fade
    if f1 > 0:
        for j, (gx, gy) in enumerate([(-58, -150), (54, -152), (70, -128)]):
            u = ((t - tSuda) * 0.55 + j * 0.37) % 1
            x, y = T([(gx, gy + 34 * u)])[0]
            gota(im, x, y, 0.2 * NS * f1, t, seed=2310 + j, alfa=f1 * math.sin(math.pi * u) ** 0.4)
    # CARA: se pone roja
    f2 = pr(t, tRoja - 0.1, tRoja + 0.6) * fade
    if f2 > 0:
        lavado(im, T(elipse(0, -112, 66, 56)), ROJO_A, 0.22 * f2, 2320, humedo=6)
        for d in (-1, 1):
            lavado(im, T(elipse(d * 46, -88, 20, 12)), ROJO_A, 0.55 * f2, 2321 + d, humedo=4)
    # el picante sube a la nariz → LÁGRIMAS
    if tPicante - 0.1 < t < tLloras + 0.4:
        x, y = T([(0, -70)])[0]
        vapor(im, x, y - 10, 0.7 * NS / 2.7, t, n=3, seed=2330, alfa=0.7 * (1 - pr(t, tLloras, tLloras + 0.4)))
    f3 = pr(t, tLloras - 0.1, tLloras + 0.5) * fade
    if f3 > 0:
        for i, d in enumerate((-1, 1)):
            ox, oy = d * 27, -100
            largo = 40 * f3
            linea(im, T([(ox, oy), (ox + d * 2, oy + largo * 0.5), (ox + d * 4, oy + largo)]), 7 * NS / 2.7, col=rgb("8fd0f2"),
                  seed=2340 + i, t=t, alfa=0.85 * f3)
            u = ((t - tLloras) * 0.8 + i * 0.5) % 1
            x, y = T([(ox + d * 5, oy + largo + 10 * u)])[0]
            gota(im, x, y, 0.17 * NS * f3, t, seed=2345 + i, alfa=f3)


def _llamitas_boca(im, t, NX, NY, NS):
    """El incendio solo existe en la cabeza del cerebro: globo de pensamiento con llamas, luego tachado."""
    a = pr(t, tIncendio - 0.3, tIncendio) * (1 - pr(t, tNoExiste + 0.6, tNoExiste + 1.1))
    if a <= 0.01:
        return
    e = e_back(pr(t, tIncendio - 0.3, tIncendio + 0.1))
    for k, (bx, by, br) in enumerate([(330, 470, 14), (320, 505, 20)]):
        forma(im, elipse(bx, by, br * e, br * e), BLANCO, t, 2355 + k, tinta=3, alfa=a)
    forma(im, mancha_pts(300, 680, 150 * e + 1, 2357, 0.12, ry=120 * e + 1), BLANCO, t, 2357, tinta=4, alfa=a)
    llamas(im, 300, 760, 0.95 * e * a, t, n=5, seed=2350)
    if t > tFuego - 0.1:
        marca_x(im, 300, 690, 1.1 * e_back(pr(t, tFuego - 0.1, tFuego + 0.2)), t, seed=2351)
    if t > tNoExiste - 0.1:
        forma(im, rrect(300, 880, 340, 90, 20), BLANCO, t, 2352, tinta=4, alfa=a)
        rotulo(im, "NO EXISTE", 300, 880, 62, ROJO_A, t, 2353, esc=e_back(pr(t, tNoExiste - 0.1, tNoExiste + 0.2)), alfa=a)


def _nina(im, t):
    NX, NY, NS = _nina_pose(t)
    if t < tActiva:
        cara, boca = "susto", "abierta"
    elif t < tError - 0.1:
        cara, boca = ("apretados" if t > tRoja else "susto"), "abierta"
    elif t < tError + 0.8:
        cara, boca = "susto", "o"
    elif t < T_CHICA:
        cara, boca = "normal", "duda"
    elif tAlarmas6 < t < tCuerpo + 1.0:
        cara, boca = "susto", "abierta"
    else:
        cara, boca = "normal", "sonrisa"
    sostiene = False

    def delante(im_, manos):
        if sostiene:
            mx, my = manos[1]
            vaso(im_, mx, my + 34 * NS / 2.7, 0.55 * NS / 2.7 * e_back(pr(t, tVaso - 0.3, tVaso)), t, 0.7, AZUL_A, seed=2360)
    brazos = (0.25, 0.9) if sostiene else (0.25, 0.25)
    codos = (0.2, -1.6) if sostiene else (0.2, 0.2)
    nina(im, NX, NY, NS, t, cara=cara, boca=boca, brazos=brazos, codos=codos, seed=100, delante=delante)
    return NX, NY, NS


def cuadro_crudo(t):
    im = cache("fondo_e", _fondo).copy()
    NX, NY, NS = _nina_pose(t)
    # f0: cerebro con sirena + ¡INCENDIO!
    a01 = 1 - pr(t, tEntonces - 0.6, tEntonces)
    if a01 > 0:
        e = e_back(pr(t, T_INI, T_INI + 0.45))
        cerebro(im, 300, 330, 1.15 * e * a01 + 0.01, t, alarma=pr(t, tActiva - 0.2, tActiva + 0.2), cara="susto", boca="grito",
                seed=2400, alfa=a01)
        if t > tIncendio - 0.2:
            rotulo(im, "¡INCENDIO!", 320, 120, 84, ROJO_A, t, 2401, rot=-0.04, esc=e_back(pr(t, tIncendio - 0.2, tIncendio + 0.1)),
                   alfa=a01 * (1 - pr(t, tProtocolo, tProtocolo + 0.4)))
        if t > tProtocolo - 0.2:
            rotulo(im, "PROTOCOLO DE EMERGENCIA", 860, 120, 74, ROJO_A, t, 2402, rot=-0.02,
                   esc=e_back(pr(t, tProtocolo - 0.2, tProtocolo + 0.15)), alfa=a01)
        if t > tActiva - 0.3:                                        # cable del cerebro al tablero
            nervio(im, [(400, 360), (440, 380), (490, 350)], t, seed=2403, ancho=14,
                   chispa=pr(t, tActiva, tActiva + 0.4) if t < tActiva + 0.4 else None, alfa=a01)
    _tablero(im, t, a01, NX, NY, NS)
    # f2: todos con su vaso de agua → ERROR
    a2 = pr(t, tTodos - 0.3, tTodos) * (1 - pr(t, tJorge - 0.4, tJorge))
    if a2 > 0:
        for k in range(5):
            x = 200 + 170 * k
            e = e_back(pr(t, tTodos - 0.3 + 0.1 * k, tTodos + 0.1 * k))
            personita(im, x, 760, 2.2 * e * a2 + 0.01, t, seed=2420 + k)
            if t > tVaso - 0.2:
                vaso(im, x + 62, 880, 0.42 * e_back(pr(t, tVaso - 0.2 + 0.06 * k, tVaso + 0.1 + 0.06 * k)), t, 0.7, AZUL_A,
                     seed=2430 + k)
        if t > tError - 0.1:
            ee = e_back(pr(t, tError - 0.1, tError + 0.2))
            lavado(im, rrect(W / 2, H / 2, W, H, 0), ROJO_A, 0.12 * (1 - pr(t, tError, tError + 0.5)), 2440, humedo=2)
            marca_x(im, 560, 520, 1.8 * ee, t, seed=2441)
            rotulo(im, "ERROR", 560, 520, int(170 * ee) + 2, ROJO_A, t, 2442, rot=-0.06)
    # f3: Jorge + la goma azul que no borra = el vaso de agua
    if tJorge - 0.5 < t < tCaps4 + 0.3:
        _, idj, *_ = TARJETAS["jorge"]
        tarjeta(im, idj, 560, 290, 760, t, tJorge - 0.45, tCaps4 + 0.2)
        a3 = pr(t, tGoma - 0.3, tGoma) * (1 - pr(t, tCaps4 - 0.3, tCaps4 + 0.1))
        if a3 > 0:
            # tinta que no se va
            linea(im, curva([(320, 760), (380, 720), (450, 790), (520, 720), (590, 790), (660, 730)], 10), 12,
                  col=rgb("2f4fb8"), seed=2450, t=t, alfa=a3)
            talla = pr(t, tProbamos - 0.2, tFunciono + 0.3)
            gx = 490 + (160 * math.sin(t * 9) if 0 < talla < 1 else 0)
            goma_cara(im, gx, 700, 1.15 * e_back(pr(t, tGoma - 0.3, tGoma)) * a3 + 0.01, t, seed=2451,
                      cara="triste" if t > tFunciono else "feliz")
            if t > tFunciono - 0.1:
                forma(im, rrect(490, 880, 340, 84, 20), BLANCO, t, 2452, tinta=4, alfa=a3)
                rotulo(im, "NO BORRA", 490, 880, 58, ROJO_A, t, 2453, esc=e_back(pr(t, tFunciono - 0.1, tFunciono + 0.2)), alfa=a3)
            if t > tVaso3 - 0.3:
                ev = e_back(pr(t, tVaso3 - 0.3, tVaso3))
                rotulo(im, "=", 790, 760, int(120 * ev) + 2, TINTA, t, 2454, tinta=False, alfa=a3)
                vaso(im, 960, 880, 1.0 * ev, t, 0.7, AZUL_A, seed=2455)
                if t > tMismo - 0.2:
                    marca_x(im, 960, 780, 0.8 * e_back(pr(t, tMismo - 0.2, tMismo + 0.1)), t, seed=2456)
    # f4: lupa dentro de la boca: el agua solo pasea el aceite
    a4 = pr(t, tCaps4 - 0.3, tCaps4 + 0.1) * (1 - pr(t, tPrueba - 0.5, tPrueba))
    if a4 > 0.01:
        r = 380 * e_back(pr(t, tCaps4 - 0.3, tCaps4 + 0.2))

        def dentro(sub):
            degradado(sub, rgb("f3b6bf"), rgb("e48f9c"), 0, H)
            rg = np.random.default_rng(2470)
            for k in range(60):
                x, y = rg.uniform(440, 1200), rg.uniform(160, 920)
                forma(sub, elipse(x, y, 16, 11), rgb("f6c6cc"), t, 2471 + k, tinta=1.6)
            if t > tAgua4 - 0.3:                                     # la ola de agua que cruza
                u = pr(t, tAgua4 - 0.3, tBoca4 + 0.5)
                ox = lerp(300, 1350, u)
                pts = [(ox - 420, 150), (ox, 150), (ox + 60, 540), (ox, 930), (ox - 420, 930)]
                lavado(sub, np.array(pts, np.float32), AZUL_A, 0.42, 2480, humedo=10, t=t, amp=6)
            gotitas_aceite(sub, 820, 540, 110, t, n=16, seed=2490, esparce=e_out(pr(t, tLleva, tBoca4 + 0.3)))
        lupa(im, 820, 540, max(r, 2), t, dentro, seed=2495, mango=(1, 0.8))
        if t > tAceite - 0.2:
            rotulo(im, "COMO ACEITE", 820, 110, 80, ORO, t, 2496, rot=-0.03, esc=e_back(pr(t, tAceite - 0.2, tAceite + 0.1)), alfa=a4)
        if t > tPasea - 0.2:
            forma(im, rrect(500, 1000, 440, 90, 20), BLANCO, t, 2497, tinta=4, alfa=a4)
            rotulo(im, "SOLO LA PASEA", 500, 1000, 60, rgb("3f6fb8"), t, 2498, esc=e_back(pr(t, tPasea - 0.2, tPasea + 0.1)),
                   alfa=a4)
    # f5: 72 personas · leche · 10 s · ardor a la mitad · entera y descremada
    a5 = pr(t, tPrueba - 0.4, tPrueba) * (1 - pr(t, tAlcohol - 0.5, tAlcohol))
    if a5 > 0.01:
        ag = 1 - pr(t, tLeche - 0.4, tLeche)
        if ag > 0:
            for k in range(72):
                c, f = k % 12, k // 12
                ek = e_back(pr(t, tPrueba + 0.012 * k, tPrueba + 0.25 + 0.012 * k))
                if ek > 0.01:
                    personita(im, 160 + 70 * c, 250 + 80 * f, 0.72 * ek, t, seed=2500 + k)
            if t > tSetenta - 0.2:
                rotulo(im, "72 PERSONAS", 520, 130, 84, ROJO_A, t, 2580, esc=e_back(pr(t, tSetenta - 0.2, tSetenta + 0.1)),
                       alfa=ag * a5)
        if t > tLeche - 0.3:
            el = e_back(pr(t, tLeche - 0.3, tLeche))
            sp = suave(pr(t, tEntera - 0.3, tEntera + 0.3))           # se parte en dos: entera y descremada
            for j, lab in enumerate(("ENTERA", "DESCREMADA")):
                if j == 1 and sp < 0.02:
                    continue
                x = lerp(480, 330 if j == 0 else 650, sp)
                vaso(im, x, 900, lerp(1.8, 1.35, sp) * el, t, 0.8, LECHE, seed=2590 + 5 * j, alfa=a5)
                if sp > 0.3:
                    forma(im, rrect(x, 540, 300, 74, 18), BLANCO, t, 2600 + j, tinta=4, alfa=a5)
                    rotulo(im, lab, x, 540, 44, TINTA, t, 2602 + j, tinta=False, alfa=a5)
                    palomita(im, x + 120, 450, 0.7 * e_back(pr(t, tEntera + 0.1 + 0.2 * j, tEntera + 0.4 + 0.2 * j)), t,
                             seed=2604 + j)
            if sp < 0.3:
                rotulo(im, "LECHE", 480, 500, 84, rgb("3f6fb8"), t, 2606, esc=el, alfa=a5 * (1 - sp / 0.3))
        if t > tDiez - 0.3:
            er = e_back(pr(t, tDiez - 0.3, tDiez))
            reloj(im, 1010, 330, 130 * er + 1, t, 2 * math.pi * pr(t, tDiez, tDiez + 2.0), seed=2610, alfa=a5)
            rotulo(im, "10 s", 1010, 530, 84, ROJO_A, t, 2611, esc=er, alfa=a5)
        if t > tArdor - 0.4:
            eb = e_back(pr(t, tArdor - 0.4, tArdor))
            forma(im, rrect(1330, 560, 130 * eb + 1, 460 * eb + 1, 26), BLANCO, t, 2620, tinta=5, alfa=a5)
            nivel = 1 - 0.5 * e_out(pr(t, tArdor + 0.3, tMitad + 0.3))
            hh = 420 * nivel * eb
            if hh > 4:
                forma(im, rrect(1330, 770 - hh / 2, 90 * eb, hh, 18), ROJO_A, t, 2621, tinta=0, alfa=a5)
            linea(im, [(1255, 560), (1405, 560)], 5, col=TINTA, seed=2622, t=t, alfa=0.6 * a5)
            rotulo(im, "ARDOR", 1330, 280, 56, ROJO_A, t, 2623, esc=eb, alfa=a5)
            if t > tMitad - 0.1:
                rotulo(im, "LA MITAD", 1330, 860, 62, TINTA, t, 2624, tinta=False, esc=e_back(pr(t, tMitad - 0.1, tMitad + 0.2)),
                       alfa=a5)
    # f6: el alcohol baja el umbral de la alarma por debajo de tu cuerpo
    a6 = pr(t, tAlcohol - 0.4, tAlcohol)
    if a6 > 0.01:
        vaso(im, 250, 900, 1.5 * e_back(pr(t, tAlcohol - 0.4, tAlcohol)), t, 0.65, rgb("e2a640"), seed=2700, burbujas=True)
        rotulo(im, "ALCOHOL", 250, 560, 66, rgb("a8781e"), t, 2701, esc=e_back(pr(t, tAlcohol - 0.4, tAlcohol)), alfa=a6)
        X0, X1, Y = 560, 1500, 720

        def xg(g):
            return X0 + (g - 30) / 15 * (X1 - X0)
        forma(im, rrect((X0 + X1) / 2, Y, X1 - X0 + 80, 26, 12), BLANCO, t, 2710, tinta=4, alfa=a6)
        for g in range(30, 46):
            big = g in (30, 34, 37, 43, 45)
            linea(im, [(xg(g), Y - 13), (xg(g), Y - 13 - (34 if big else 18))], 4 if big else 3, seed=2711 + g, t=t, alfa=a6)
            if g in (30, 43, 45):
                rotulo(im, f"{g}", xg(g), Y + 60, 40, TINTA, t, 2730 + g, tinta=False, alfa=a6)
        # tu cuerpo 37 °C
        x37 = xg(37)
        for k in range(6):
            linea(im, [(x37, Y + 30 + 34 * k), (x37, Y + 48 + 34 * k)], 5, col=rgb("3f6fb8"), seed=2760 + k, t=t, alfa=a6)
        if t > tMenos - 0.2:
            em = e_back(pr(t, tMenos - 0.2, tMenos + 0.1))
            forma(im, rrect(x37, 960, 400, 80, 20), BLANCO, t, 2770, tinta=4, alfa=a6)
            rotulo(im, "TU CUERPO 37 °C", x37, 960, int(52 * em) + 2, rgb("3f6fb8"), t, 2771)
        else:
            rotulo(im, "37", x37, Y + 60, 40, rgb("3f6fb8"), t, 2772, tinta=False, alfa=a6)
        # la alarma baja de 43 a 34
        g = lerp(43, 34, e_out(pr(t, tAlarmas6, tCuatro + 0.2)))
        xa = xg(g)
        dispara = pr(t, tDispara(), tDispara() + 0.3)
        linea(im, [(xa, Y - 60), (xa, Y - 20)], 6, col=ROJO_A, seed=2780, t=t, alfa=a6)
        candado(im, xa, Y - 170, 1.15 * e_back(pr(t, tAlcohol, tAlcohol + 0.4)), t, abre=dispara, alarma=dispara, seed=2781)
        rotulo(im, f"{int(round(g))} °C", xa, Y - 330, 64, ROJO_A, t, 2790, alfa=a6)
        if dispara > 0:
            lavado(im, rrect(W / 2, H / 2, W, H, 0), ROJO_A, 0.07 * (0.5 + 0.5 * math.sin(t * 12)) * dispara, 2791, humedo=2)
    _nina(im, t)
    _efectos_cara(im, t, NX, NY, NS)
    _llamitas_boca(im, t, NX, NY, NS)
    return im


tCuatro = ww(A, 6, "cuatro")


def tDispara():
    """Cuando la alarma pasa por debajo de 37 °C."""
    a, b = tAlarmas6, tCuatro + 0.2
    for k in range(200):
        u = k / 199
        if lerp(43, 34, e_out(u)) < 37:
            return lerp(a, b, u)
    return b


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
