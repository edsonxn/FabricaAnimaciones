# -*- coding: utf-8 -*-
"""PLANO G (gusto f0-f4) — al aire libre.
f0 la niña sufre (¿por qué?) · letrero MASOQUISMO BENIGNO · el cuerpo grita ¡PELIGRO! y la cabeza dice «no hay» ·
la montaña rusa con Kuri y un chile en el carrito · f1 SE ENTRENA: calendario de 2 semanas que se tacha con su enjuague,
la barra del ardor baja casi una cuarta parte (−24 %) y a quien come chile a diario le salen llamitas chiquitas ·
f2 el parche para el dolor · Maverick: la goma azul de exfoliante · todo cae al BOTIQUÍN ·
f3 los pájaros (clip real) · su cerradura es distinta: la llave falsa NO ENTRA · el pájaro siembra semillas que brotan ·
f4 time-lapse del chile (clip, sin el letrero) · el ratón huye y el pájaro come ✓ · la pisca en México (clip) ·
el pájaro triste: PLAN ARRUINADO."""
import math

import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, curva, degradado, e_back, e_out, elipse, forma, lavado, lerp, linea,
                      mancha_pts, pr, rgb, rotulo, rrect, suave, terminar, tr)
from comun import cache, ww
from personajes import BLANCO, kuri, pregunta, gota
from personajes_ia import nina, globo
from iconos_ia import marca_x, palomita, personita
from piezas_borra import clip_cuadro, destellos, tarjeta, tele
from piezas_chile import chile_x, llamas
from piezas_picante import ORO, ROJO_A, candado, capsaicina, cerebro, goma_cara, pajaro, raton, vaso
from tarjetas_chile import TARJETAS

G = "gusto"
T_INI = ww(G, 0, "por") - 0.6
tPorQue, tSufrir, tNombre0, tMasoquismo, tCuerpo, tPeligro, tCabeza, tNoHay, tDisfruta, tMontana = (
    ww(G, 0, "por"), ww(G, 0, "sufrir"), ww(G, 0, "tiene"), ww(G, 0, "masoquismo"), ww(G, 0, "cuerpo"), ww(G, 0, "peligro"),
    ww(G, 0, "cabeza"), ww(G, 0, "no lo"), ww(G, 0, "disfruta"), ww(G, 0, "montana"))
tEntrena, tEstudio, tSemanas, tEnjuagues, tBajaron, tCuarta, tDiario, tMenos1 = (
    ww(G, 1, "entrena"), ww(G, 1, "estudio"), ww(G, 1, "semanas"), ww(G, 1, "enjuagues"), ww(G, 1, "bajaron"),
    ww(G, 1, "cuarta"), ww(G, 1, "diario"), ww(G, 1, "menos"))
tParches, tDolor, tMaverick, tGoma2, tExfoliante, tGracias2, tRaspa, tBotiquin = (
    ww(G, 2, "parches"), ww(G, 2, "dolor"), ww(G, 2, "maverick"), ww(G, 2, "goma"), ww(G, 2, "exfoliante"), ww(G, 2, "gracias"),
    ww(G, 2, "raspa"), ww(G, 2, "botiquin"))
tAlguien3, tPajaros, tCerradura3, tLlave3, tEntra3, tComen, tSienten, tSiembran, tLados = (
    ww(G, 3, "alguien"), ww(G, 3, "pajaros"), ww(G, 3, "cerradura"), ww(G, 3, "llave"), ww(G, 3, "entra"), ww(G, 3, "comen"),
    ww(G, 3, "sienten"), ww(G, 3, "siembran"), ww(G, 3, "lados"))
tBiologos, tPicante4, tAves, tRatones, tDestruyen, tDomesticamos, tMexico, tArruinamos = (
    ww(G, 4, "biologos"), ww(G, 4, "picante"), ww(G, 4, "aves"), ww(G, 4, "ratones"), ww(G, 4, "destruyen"),
    ww(G, 4, "domesticamos"), ww(G, 4, "mexico"), ww(G, 4, "arruinamos"))
T_FIN = ww("cierre", 0, "santaclaus")

SUELO = 880
ROJO_R = rgb("d8322a")
ROJO_R_OSC = rgb("9a1e18")
PLANTA = (560, SUELO)


def _fondo():
    im = np.empty((H, W, 3), np.float32)
    degradado(im, rgb("cfe6f4"), rgb("f6efd9"), 0, SUELO)
    rg = np.random.default_rng(4101)
    for k in range(5):                                             # nubes
        x, y = rg.uniform(100, W - 100), rg.uniform(80, 360)
        lavado(im, mancha_pts(x, y, rg.uniform(90, 150), 4101 + k, 0.15, ry=50), BLANCO, 0.6, 4101 + k, humedo=12)
    forma(im, np.array([(-50, SUELO), (W + 50, SUELO - 20), (W + 50, H + 50), (-50, H + 50)], np.float32), rgb("8fc46a"), 0.0,
          4120, tinta=4, sombra=(rgb("5f9a44"), 0, 30, 0.4))
    return im


def _planta(im, t, x, y, s, n_chiles=4, seed=4200, alfa=1.0):
    linea(im, curva([(x, y), (x - 6 * s, y - 90 * s), (x + 4 * s, y - 170 * s)], 6), 12 * s, col=rgb("4f7a2e"), seed=seed, t=t,
          alfa=alfa)
    for k in range(5):
        a = -2.6 + 0.55 * k
        lx, ly = x + 70 * s * math.cos(a), y - 120 * s + 60 * s * math.sin(a)
        forma(im, mancha_pts(lx, ly, 46 * s, seed + 1 + k, 0.1, ry=26 * s), rgb("6aa84f"), t, seed + 1 + k, tinta=3, alfa=alfa)
    for k in range(n_chiles):
        cx, cy = x - 60 * s + 40 * s * k, y - 80 * s + 20 * s * (k % 2)
        chile_x(im, cx, cy, 0.9 * s, t, rot=1.4, seed=seed + 10 + k, col=ROJO_R, col_osc=ROJO_R_OSC)


def _brote(im, t, x, u, seed):
    if u <= 0.01:
        return
    h = 60 * e_out(u)
    linea(im, [(x, SUELO + 10), (x, SUELO + 10 - h)], 6, col=rgb("4f7a2e"), seed=seed, t=t)
    for d in (-1, 1):
        forma(im, mancha_pts(x + d * 18 * u, SUELO + 6 - h, 16 * u + 1, seed + 2 + d, 0.1, ry=8 * u + 1), rgb("6aa84f"), t,
              seed + 2 + d, tinta=2.4)


def _montana(im, t, a):
    """Montaña rusa a la derecha; Kuri y un chile en el carrito."""
    X0, X1 = 880, 1880

    def yv(x):
        u = (x - X0) / (X1 - X0)
        return 640 - 300 * math.sin(math.pi * u * 1.6) * math.exp(-0.6 * u) + 80 * u
    e = e_out(pr(t, tDisfruta - 0.6, tDisfruta))
    xs = np.linspace(X0, lerp(X0, X1, e), 60)
    if len(xs) > 2 and e > 0.02:
        for k in range(0, 60, 6):                                  # soportes
            if xs[k] < lerp(X0, X1, e):
                linea(im, [(xs[k], yv(xs[k])), (xs[k], SUELO)], 6, col=rgb("a8744a"), seed=4300 + k, t=t, alfa=a)
        pts = [(x, yv(x)) for x in xs]
        linea(im, pts, 12, col=rgb("c0392b"), seed=4310, t=t, punta=False, alfa=a)
        linea(im, [(x, y + 18) for x, y in pts], 6, col=rgb("8a2a20"), seed=4311, t=t, punta=False, alfa=a)
    if t > tMontana - 0.6:
        u = ((t - (tMontana - 0.6)) * 0.22) % 1
        cx = lerp(X0 + 30, X1 - 30, u)
        cy = yv(cx)
        d = (yv(cx + 3) - yv(cx - 3)) / 6
        rot = math.atan(d)
        bajando = d > 0.3
        kuri(im, cx - 26, cy - 70, 0.8, t, cara="feliz", rot=rot, brazos=(2.4, 2.4) if bajando else (0.6, 0.6), seed=4320)
        chile_x(im, cx + 36, cy - 56, 1.1, t, rot=-1.2 + rot, seed=4321)
        forma(im, rrect(cx, cy - 22, 150, 56, 16, rot), rgb("e8b53e"), t, 4322, tinta=4, alfa=a)


def _f0(im, t):
    a = pr(t, T_INI, T_INI + 0.4) * (1 - pr(t, tEntrena - 0.5, tEntrena))
    if a <= 0.01:
        return
    sufre = t < tCuerpo
    nina(im, 420, 690, 2.2, t, cara="apretados" if sufre else ("susto" if t < tCabeza else "feliz"),
         boca="o" if sufre else "abierta", brazos=(0.3, 0.3), seed=4400)
    if sufre:
        for j, (gx, gy) in enumerate([(330, 360), (520, 370)]):
            u = ((t - T_INI) * 0.7 + j * 0.5) % 1
            gota(im, gx, gy + 40 * u, 0.55, t, seed=4410 + j, alfa=a)
        if t > tPorQue - 0.2:
            pregunta(im, 620, 260, 1.6 * e_back(pr(t, tPorQue - 0.2, tPorQue + 0.1)), t, seed=4412)
    if t > tMasoquismo - 0.3:                                       # letrero de madera
        e = e_back(pr(t, tMasoquismo - 0.3, tMasoquismo + 0.1))
        forma(im, rrect(960, 150, 900 * e + 1, 140 * e + 1, 24), rgb("d9a86a"), t, 4421, tinta=5, alfa=a,
              sombra=(rgb("a8744a"), 0, 14, 0.5))
        rotulo(im, "MASOQUISMO BENIGNO", 960, 150, int(74 * e) + 2, ROJO_A, t, 4422, alfa=a)
    if tCuerpo - 0.2 < t < tDisfruta:
        globo(im, 230, 330, 300, 110, "¡PELIGRO!", t, px=52, seed=4430, cola=(1, 1), alfa=a * pr(t, tCuerpo - 0.2, tCuerpo + 0.1))
    if tCabeza - 0.3 < t < tDisfruta + 0.6:
        ec = e_back(pr(t, tCabeza - 0.3, tCabeza))
        cerebro(im, 690, 470, 0.75 * ec * a + 0.01, t, cara="feliz", seed=4440)
        if t > tNoHay - 0.2:
            globo(im, 690, 300, 340, 100, "NO LO HAY", t, px=46, seed=4441, cola=(0, 1), alfa=a * pr(t, tNoHay - 0.2, tNoHay + 0.1))
    _montana(im, t, a)


def _f1(im, t):
    a = pr(t, tEntrena - 0.3, tEntrena + 0.1) * (1 - pr(t, tParches - 0.5, tParches))
    if a <= 0.01:
        return
    e = e_back(pr(t, tEntrena - 0.3, tEntrena + 0.1))
    rotulo(im, "SE ENTRENA", 960, 110, int(88 * e) + 2, ROJO_A, t, 4500, rot=-0.03, alfa=a)
    # calendario de 2 semanas
    cx, cy = 520, 520
    if t > tEntrena:
        ec = e_back(pr(t, tEntrena, tEntrena + 0.4))
        forma(im, rrect(cx, cy, 760 * ec + 1, 380 * ec + 1, 20), BLANCO, t, 4501, tinta=5, alfa=a)
        forma(im, rrect(cx, cy - 150 * ec, 760 * ec + 1, 80 * ec + 1, 20), ROJO_A, t, 4502, tinta=4, alfa=a)
        rotulo(im, "2 SEMANAS", cx, cy - 150 * ec, int(50 * ec) + 2, BLANCO, t, 4503, alfa=a)
        for k in range(14):
            c, f = k % 7, k // 7
            x, y = cx - 300 + 100 * c, cy - 40 + 120 * f
            forma(im, rrect(x, y, 84 * ec, 100 * ec, 10), rgb("f3eedf"), t, 4510 + k, tinta=2.4, alfa=a)
            rotulo(im, str(k + 1), x - 20, y - 26, 26, TINTA, t, 4530 + k, tinta=False, alfa=a * ec)
            u = pr(t, tSemanas + 0.25 * k, tSemanas + 0.25 * k + 0.2)
            if u > 0:
                vaso(im, x + 6, y + 40, 0.26 * e_back(u), t, 0.6, rgb("f08a2c"), seed=4550 + k, alfa=a)
    if t > tEnjuagues - 0.3:
        forma(im, rrect(cx, 800, 560, 80, 20), BLANCO, t, 4570, tinta=4, alfa=a)
        rotulo(im, "ENJUAGUES CON CAPSAICINA", cx, 800, 42, rgb("c56a26"), t, 4571,
               esc=e_back(pr(t, tEnjuagues - 0.3, tEnjuagues)), alfa=a)
    # barra del ardor
    if t > tBajaron - 0.5:
        eb = e_back(pr(t, tBajaron - 0.5, tBajaron))
        bx = 1180
        forma(im, rrect(bx, 520, 130 * eb + 1, 460 * eb + 1, 26), BLANCO, t, 4580, tinta=5, alfa=a)
        nivel = 1 - 0.24 * e_out(pr(t, tBajaron + 0.2, tCuarta + 0.4))
        hh = 420 * nivel * eb
        if hh > 4:
            forma(im, rrect(bx, 730 - hh / 2, 90 * eb, hh, 18), ROJO_A, t, 4581, tinta=0, alfa=a)
        rotulo(im, "ARDOR", bx, 250, 56, ROJO_A, t, 4582, esc=eb, alfa=a)
        if t > tCuarta - 0.2:
            rotulo(im, "−24 %", bx, 820, 72, TINTA, t, 4583, tinta=False, esc=e_back(pr(t, tCuarta - 0.2, tCuarta + 0.1)), alfa=a)
    # a diario le pica menos
    if t > tDiario - 0.5:
        ed = e_back(pr(t, tDiario - 0.5, tDiario))
        personita(im, 1620, 640, 2.6 * ed * a + 0.01, t, seed=4590)
        chile_x(im, 1740, 690, 1.6 * ed + 0.01, t, rot=-0.6, seed=4591, col=ROJO_R, col_osc=ROJO_R_OSC)
        llamas(im, 1620, 600, 0.22 * ed, t, n=2, seed=4592)
        forma(im, rrect(1640, 400, 400, 120, 20), BLANCO, t, 4593, tinta=4, alfa=a * ed)
        rotulo(im, "A DIARIO", 1640, 375, 46, TINTA, t, 4594, tinta=False, alfa=a * ed)
        rotulo(im, "PICA MENOS", 1640, 430, 46, rgb("2e8b4a"), t, 4595, alfa=a * pr(t, tMenos1 - 0.3, tMenos1))


def _botiquin(im, x, y, s, t, abre, seed, alfa=1.0):
    forma(im, rrect(x, y, 300 * s, 210 * s, 24 * s), BLANCO, t, seed, tinta=5, alfa=alfa, sombra=(rgb("c9c2b0"), 0, 16, 0.5))
    forma(im, rrect(x, y - 105 * s - 10 * s - 60 * s * abre, 310 * s, 30 * s, 12 * s, -0.25 * abre), rgb("e8e4da"), t,
          seed + 1, tinta=4, alfa=alfa)
    forma(im, rrect(x, y, 90 * s, 30 * s, 6 * s), ROJO_A, t, seed + 2, tinta=0, alfa=alfa)
    forma(im, rrect(x, y, 30 * s, 90 * s, 6 * s), ROJO_A, t, seed + 3, tinta=0, alfa=alfa)
    linea(im, curva([(x - 60 * s, y - 125 * s), (x, y - 165 * s), (x + 60 * s, y - 125 * s)], 6), 8 * s, col=rgb("9aa3b4"),
          seed=seed + 4, t=t, alfa=alfa)


def _f2(im, t):
    a = pr(t, tParches - 0.4, tParches) * (1 - pr(t, tAlguien3 - 0.6, tAlguien3 - 0.1))
    if a <= 0.01:
        return
    # brazo con su parche
    vuela = e_out(pr(t, tRaspa, tBotiquin))                         # el parche y la goma vuelan al botiquín
    nina(im, 560, 640, 2.4, t, cara="apretados" if t < tDolor + 0.3 else ("feliz" if t < tGoma2 or t > tExfoliante + 0.6 else "parpadeo"),
         boca="o" if t < tDolor + 0.3 else "sonrisa", brazos=(0.3, 0.3), seed=4600)
    if t < tMaverick and t > tDolor - 0.6:                          # rayitas de dolor que se apagan con el parche
        f = 1 - pr(t, tDolor, tDolor + 0.6)
        for k in range(3):
            linea(im, [(600 + 50 * k, 530), (620 + 50 * k, 500), (610 + 50 * k, 480)], 7, col=ROJO_A, seed=4601 + k, t=t, alfa=a * f)
    if t > tParches - 0.3:
        ep = e_back(pr(t, tParches - 0.3, tParches + 0.1))
        px = lerp(600, 1450, vuela)
        py = lerp(580, 600, vuela) - 160 * math.sin(math.pi * vuela)
        forma(im, rrect(px, py, 150 * ep * (1 - 0.6 * vuela) + 1, 80 * ep * (1 - 0.6 * vuela) + 1, 18, -0.4 * vuela),
              rgb("efe0c2"), t, 4610, tinta=4, alfa=a)
        if vuela < 0.2:
            rotulo(im, "CAPSAICINA", px, py, 22, rgb("c56a26"), t, 4611, tinta=False, alfa=a * ep)
        if t < tMaverick:
            rotulo(im, "PARCHES PARA EL DOLOR", 960, 120, 76, ROJO_A, t, 4612, rot=-0.02, esc=ep,
                   alfa=a * (1 - pr(t, tMaverick - 0.6, tMaverick - 0.2)))
    # Maverick: la goma azul de exfoliante
    if t > tMaverick - 0.5:
        _, idm, *_ = TARJETAS["maverick"]
        tarjeta(im, idm, 1360, 260, 760, t, tMaverick - 0.45, tAlguien3 - 0.2)
        if t > tGoma2 - 0.3:
            eg = e_back(pr(t, tGoma2 - 0.3, tGoma2))
            talla = pr(t, tGoma2, tExfoliante + 0.6)
            gx = lerp(lerp(820, 700 + 30 * math.sin(t * 9), min(1, talla * 4)), 1450, vuela)
            gy = lerp(lerp(560, 430, min(1, talla * 4)), 600, vuela) - 200 * math.sin(math.pi * vuela)
            goma_cara(im, gx, gy, (0.8 - 0.3 * vuela) * eg + 0.01, t, seed=4620)
            if t > tExfoliante - 0.2 and vuela < 0.1:
                destellos(im, 640, 420, 120, t, n=6, seed=4621, f=pr(t, tExfoliante - 0.2, tExfoliante + 0.2))
                forma(im, rrect(900, 760, 380, 80, 20), BLANCO, t, 4622, tinta=4, alfa=a)
                rotulo(im, "EXFOLIANTE", 900, 760, 54, rgb("3f6fb8"), t, 4623, alfa=a)
    if t > tRaspa - 0.6:
        eb = e_back(pr(t, tRaspa - 0.6, tRaspa - 0.2))
        _botiquin(im, 1450, 690, 1.3 * eb + 0.01, t, abre=pr(t, tRaspa - 0.2, tRaspa + 0.2) * (1 - pr(t, tBotiquin + 0.3,
                                                                                                         tBotiquin + 0.6)),
                  seed=4630, alfa=a)
        if t > tBotiquin - 0.1:
            rotulo(im, "BOTIQUÍN", 1450, 450, 64, ROJO_A, t, 4635, esc=e_back(pr(t, tBotiquin - 0.1, tBotiquin + 0.2)), alfa=a)


def _f3f4(im, t):
    a = pr(t, tAlguien3 - 0.4, tAlguien3) * (1 - pr(t, T_FIN - 0.6, T_FIN))
    if a <= 0.01:
        return
    _planta(im, t, PLANTA[0], PLANTA[1], 1.6, seed=4700, alfa=a)
    # el pájaro: llega, come, vuela sembrando; en f4 vuelve a comer y al final se pone triste
    llega = e_out(pr(t, tAlguien3, tPajaros))
    if t < tComen:
        bx, by = lerp(-100, 760, llega), lerp(300, 560, llega)
        ale = 1 - llega
    elif t < tSiembran:
        bx, by, ale = 760, 560, 0.0
    elif t < tBiologos:
        u = pr(t, tSiembran - 0.3, tLados + 0.6)
        bx, by, ale = lerp(760, 1900, u), 420 - 60 * math.sin(math.pi * u), 1.0
    else:
        u = e_out(pr(t, tBiologos, tAves))
        bx, by, ale = lerp(-120, 760, u), lerp(300, 560, u), 1 - u
    come = tComen < t < tSiembran or tAves < t < tArruinamos
    pajaro(im, bx, by, 1.4, t, aleteo=ale, pico=(0.5 + 0.5 * math.sin(t * 10)) if come else 0.0,
           cara="triste" if t > tArruinamos - 0.1 else ("feliz" if come else "normal"), seed=4710)
    # semillas que caen y brotan
    if t > tSiembran - 0.3:
        for k in range(6):
            sx = 960 + 160 * k
            tk = lerp(tSiembran, tLados + 0.6, (sx - 760) / 1140)
            u = pr(t, tk, tk + 0.45)
            if 0 < u < 1:
                forma(im, elipse(sx, lerp(420, SUELO, u * u), 9, 7), rgb("f2e6b0"), t, 4720 + k, tinta=2)
            _brote(im, t, sx, pr(t, tk + 0.45, tk + 1.3) * a, 4730 + 5 * k)
    # clip real de pájaros
    if tPajaros - 0.4 < t < tCerradura3 + 0.2:
        e = e_back(pr(t, tPajaros - 0.4, tPajaros)) * (1 - pr(t, tCerradura3 - 0.2, tCerradura3 + 0.2))
        tele(im, clip_cuadro("jfcmICVwggI", 4 + (t - tPajaros) * 0.8, 480, 270), 1420, 420, 0.95 * e, t, seed=4740)
    # la cerradura distinta: la llave falsa no entra
    if tCerradura3 - 0.3 < t < tComen + 0.2:
        a3 = pr(t, tCerradura3 - 0.3, tCerradura3) * (1 - pr(t, tComen - 0.2, tComen + 0.2))
        x, y = 1450, 480
        candado(im, x, y, 2.2 * a3 + 0.01, t, col=rgb("7cb0e0"), seed=4750)
        forma(im, rrect(x, y - 270, 520, 80, 20), BLANCO, t, 4751, tinta=4, alfa=a3)
        rotulo(im, "CERRADURA DE PÁJARO", x, y - 270, 42, rgb("3f6fb8"), t, 4752, tinta=False, alfa=a3)
        if t > tLlave3 - 0.3:
            rebote = abs(math.sin((t - tLlave3) * 6)) * 40
            capsaicina(im, x - 480 - rebote, y + 40, 1.45, t, cara="triste" if t > tEntra3 else "normal", seed=4753,
                       alfa=a3)
        if t > tEntra3 - 0.1:
            marca_x(im, x - 60, y + 20, 0.8 * e_back(pr(t, tEntra3 - 0.1, tEntra3 + 0.2)), t, seed=4754)
            forma(im, rrect(x, y + 260, 300, 80, 20), BLANCO, t, 4755, tinta=4, alfa=a3)
            rotulo(im, "NO ENTRA", x, y + 260, 56, ROJO_A, t, 4756, alfa=a3)
    if tSienten - 0.2 < t < tSiembran:
        forma(im, rrect(1100, 300, 420, 80, 20), BLANCO, t, 4760, tinta=4)
        rotulo(im, "NO SIENTE NADA", 1100, 300, 50, rgb("2e8b4a"), t, 4761, esc=e_back(pr(t, tSienten - 0.2, tSienten + 0.1)))
    # f4: time-lapse del chile + el ratón que huye + la pisca en México
    if t > tBiologos - 0.4:
        e4 = e_back(pr(t, tBiologos - 0.4, tBiologos))
        if t < tDomesticamos - 0.2:
            fr = clip_cuadro("jeZgUVF-o-Q", 40 + (t - tBiologos) * 6.0, 800, 450)[:360, :640]
        else:
            fr = clip_cuadro("JHD-zTaU32g", 2 + (t - tDomesticamos) * 0.9, 640, 360)
        tele(im, fr if fr.shape[0] == 270 else _reduce(fr), 1420, 380, 0.95 * e4 * a, t, seed=4770)
        if t < tDomesticamos - 0.2:
            if t > tPicante4 - 0.2:
                forma(im, rrect(1420, 120, 520, 76, 20), BLANCO, t, 4771, tinta=4, alfa=a * pr(t, tPicante4 - 0.2, tPicante4))
            rotulo(im, "SE VOLVIÓ PICANTE", 1420, 120, 50, ROJO_R, t, 4772, esc=e_back(pr(t, tPicante4 - 0.2, tPicante4 + 0.1)),
                   alfa=a * pr(t, tPicante4 - 0.2, tPicante4))
        else:
            em = e_back(pr(t, tMexico - 0.2, tMexico + 0.1))
            forma(im, rrect(1420, 110, 420 * em + 1, 90 * em + 1, 20), BLANCO, t, 4777, tinta=4, alfa=a)
            for k, c in enumerate(("2e8b4a", "fbf7ee", "d8322a")):  # listón de colores
                forma(im, rrect(1300 + 120 * k, 168, 120 * em + 1, 22 * em + 1, 4), rgb(c), t, 4773 + k, tinta=2.4, alfa=a)
            rotulo(im, "MÉXICO", 1420, 110, int(66 * em) + 2, rgb("2e8b4a"), t, 4776, alfa=a * pr(t, tMexico - 0.2, tMexico))
        if t > tRatones - 0.4:                                     # el ratón huye del picante
            u = pr(t, tRatones - 0.4, tDestruyen + 1.2)
            huye = pr(t, tRatones + 0.4, tDestruyen + 1.2)
            rx = lerp(-120, 420, e_out(min(1.0, u * 2.2))) - 900 * huye * huye
            raton(im, rx, SUELO - 20, 1.3, t, cara="susto" if huye > 0 else "normal", sx=-1 if huye > 0 else 1,
                  carrera=1.0 if (u < 0.45 or huye > 0) else 0.0, seed=4780)
            if 0 < huye < 0.6:
                llamas(im, rx + 60, SUELO - 70, 0.5, t, n=3, seed=4781)
            if t > tDestruyen - 0.2 and huye < 0.9:
                forma(im, rrect(400, 700, 460, 76, 20), BLANCO, t, 4782, tinta=4, alfa=a)
                rotulo(im, "DESTRUYE SEMILLAS", 400, 700, 42, ROJO_A, t, 4783, alfa=a)
        if tAves - 0.1 < t < tDomesticamos:
            palomita(im, 860, 420, 0.7 * e_back(pr(t, tAves - 0.1, tAves + 0.2)), t, seed=4785)
        if t > tArruinamos - 0.2:
            forma(im, rrect(760, 330, 560, 100, 22), BLANCO, t, 4790, tinta=5, alfa=a)
            rotulo(im, "¡PLAN ARRUINADO!", 760, 330, 62, ROJO_A, t, 4791, rot=-0.04,
                   esc=e_back(pr(t, tArruinamos - 0.2, tArruinamos + 0.1)), alfa=a)


def _reduce(fr):
    import cv2
    return cv2.resize(fr, (480, 270), interpolation=cv2.INTER_AREA)


def cuadro_crudo(t):
    im = cache("fondo_g", _fondo).copy()
    _f0(im, t)
    _f1(im, t)
    _f2(im, t)
    _f3f4(im, t)
    return im


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
