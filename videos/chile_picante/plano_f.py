# -*- coding: utf-8 -*-
"""PLANO F (viaje f0-f4) — el viaje de Kuri como LÍNEA DE METRO del cuerpo (BOCA → ESTÓMAGO → ÚLTIMA PARADA).
f0 estómago: los trocitos de chile rebotan en la pared sin hacer hoyos (SIN ÚLCERAS ✓) y la bacteria es la que barrena ·
f1 hoja de SUSTOS: el concurso del Carolina Reaper y el cerebro con sus arterias que se aprietan un rato ·
f2 el esófago con su grieta (sobrio) y el anaquel de donde se retira la botana del reto (RETIRADO · 2023) ·
f3 Don Fleco: el dinero va de quien se apunta al reto, y a nosotros $0 · f4 la última parada con su candado de calor,
el chile arde ×2 (arriba y abajo) y el sello JALAPROCTITIS en la tabla del médico."""
import math

import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, cinta, curva, degradado, e_back, e_out, elipse, forma, lavado, lerp, linea,
                      mancha_pts, pr, rgb, rotulo, rrect, suave, terminar, tr)
from comun import cache, ww
from personajes import BLANCO, AMARILLO, kuri
from iconos_ia import marca_x, palomita, personita, trofeo
from piezas_borra import tarjeta
from piezas_chile import chile_x, llamas
from piezas_picante import ORO, ROJO_A, ROSA_C, ROSA_OSC, candado, cerebro
from tarjetas_chile import TARJETAS

V = "viaje"
T_INI = ww(V, 0, "kuri") - 0.25
tSigue, tPrimera, tEstomago, tBuenas, tNoCausa, tUlceras, tEsas, tBacteria = (
    ww(V, 0, "sigue"), ww(V, 0, "primera"), ww(V, 0, "estomago"), ww(V, 0, "buenas"), ww(V, 0, "no causa"), ww(V, 0, "ulceras"),
    ww(V, 0, "esas"), ww(V, 0, "bacteria"))
tPero, tBravos, tSustos, tHombre, tCarolina, tConcurso, tApretaron, tRato, tArterias = (
    ww(V, 1, "pero"), ww(V, 1, "bravos"), ww(V, 1, "sustos"), ww(V, 1, "hombre"), ww(V, 1, "carolina"), ww(V, 1, "concurso"),
    ww(V, 1, "apretaron"), ww(V, 1, "rato"), ww(V, 1, "arterias"))
tOtro, tFantasma, tRompio, tEsofago, tDosMil, tRetiro, tTiendas, tBotana = (
    ww(V, 2, "otro"), ww(V, 2, "fantasma"), ww(V, 2, "rompio"), ww(V, 2, "esofago"), ww(V, 2, "dos mil"), ww(V, 2, "retiro"),
    ww(V, 2, "tiendas"), ww(V, 2, "botana"))
tFleco, tDinero, tPues, tApuntan, tPagan, tSufrir, tNegocio, tNosotros = (
    ww(V, 3, "don fleco"), ww(V, 3, "dinero"), ww(V, 3, "pues"), ww(V, 3, "apuntan"), ww(V, 3, "pagan"), ww(V, 3, "sufrir"),
    ww(V, 3, "negocio"), ww(V, 3, "nosotros"))
tUltima, tParada4, tCerraduras4, tArde, tDosVeces, tMedicos, tNombre, tJala = (
    ww(V, 4, "ultima"), ww(V, 4, "parada"), ww(V, 4, "cerraduras"), ww(V, 4, "arde"), ww(V, 4, "dos veces"), ww(V, 4, "medicos"),
    ww(V, 4, "nombre"), ww(V, 4, "jalaproctitis"))
T_FIN = ww("gusto", 0, "y")

ROJO_R = rgb("d8322a")                                             # Carolina Reaper
ROJO_R_OSC = rgb("9a1e18")
ESTACIONES = [(170, "BOCA"), (540, "ESTÓMAGO"), (910, "ÚLTIMA PARADA")]
LX = 120                                                           # x de la línea del metro
PANEL = (1140, 545, 1400, 880)                                     # hoja blanca de los SUSTOS (cx, cy, w, h)


def _fondo():
    im = np.empty((H, W, 3), np.float32)
    degradado(im, rgb("f8d8d6"), rgb("eeb8bb"), 0, H)
    rg = np.random.default_rng(3101)
    for k in range(30):
        lavado(im, mancha_pts(rg.uniform(0, W), rg.uniform(0, H), rg.uniform(60, 160), 3101 + k, 0.3), rgb("e9a6ad"), 0.25,
               3101 + k, humedo=10)
    return im


def _kuri_y(t):
    u1 = suave(pr(t, tSigue, tEstomago))
    u2 = suave(pr(t, tUltima - 0.2, tParada4 + 0.3))
    return lerp(lerp(ESTACIONES[0][0], ESTACIONES[1][0], u1), ESTACIONES[2][0], u2)


def _metro(im, t):
    """Línea de metro vertical del cuerpo con sus estaciones; Kuri es el vagón."""
    forma(im, rrect(LX, 540, 30, 800, 14), rgb("c0392b"), t, 3200, tinta=4)
    ky = _kuri_y(t)
    for k, (y, nom) in enumerate(ESTACIONES):
        llega = ky >= y - 6
        forma(im, elipse(LX, y, 34, 34), BLANCO if not llega else AMARILLO, t, 3210 + k, tinta=5)
        wl = 25 * len(nom) + 30
        forma(im, rrect(LX + 50 + wl / 2, y, wl, 66, 16), BLANCO, t, 3220 + k, tinta=3)
        rotulo(im, nom, LX + 50 + wl / 2, y, 46, TINTA, t, 3230 + k, tinta=False)
    # ×2: el chile arde arriba y abajo
    if t > tArde - 0.3:
        for k, y in enumerate((ESTACIONES[0][0], ESTACIONES[2][0])):
            e = e_back(pr(t, tArde - 0.3 + 0.5 * k, tArde + 0.1 + 0.5 * k))
            llamas(im, LX - 6, y - 30, 0.55 * e, t, n=3, seed=3240 + k)
        if t > tDosVeces - 0.1:
            forma(im, elipse(LX + 4, 730, 70, 54), BLANCO, t, 3245, tinta=4)
            rotulo(im, "×2", LX + 4, 730, 74, ROJO_A, t, 3246, esc=e_back(pr(t, tDosVeces - 0.1, tDosVeces + 0.2)))
    vib = 2 * math.sin(t * 20) if (tSigue < t < tEstomago or tUltima < t < tParada4 + 0.3) else 0
    kuri(im, LX + vib, ky, 0.8, t, cara="feliz" if t < tPero else ("susto" if t < tFleco else "normal"), seed=3250)


def _bacteria(im, x, y, s, t, seed=3300):
    """H. pylori: bastón curvo verde con flagelos y cara traviesa."""
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, 0.15 * math.sin(t * 3))
    for k in range(4):                                            # flagelos
        ph = t * 10 + k
        pts = [(-70, -10 + 7 * k), (-100, -14 + 7 * k + 8 * math.sin(ph)), (-130, -6 + 7 * k + 8 * math.sin(ph + 1.4)),
               (-160, -12 + 7 * k + 8 * math.sin(ph + 2.8))]
        linea(im, T(curva(pts, 6)), 3.4 * s, col=rgb("3d7a3a"), seed=seed + k, t=t)
    cuerpo = curva([(-74, -10), (-30, -34), (20, -22), (70, 6), (66, 30), (18, 6), (-30, -8), (-70, 16)], 8, True)
    forma(im, T(cuerpo), rgb("7cc46a"), t, seed + 10, tinta=4 * s, sombra=(rgb("4f8f44"), 0, 10, 0.5), luz=(BLANCO, -6, -8, 0.3))
    for d in (-1, 1):
        forma(im, T(elipse(10 + 14 * d, -10, 6, 7)), TINTA, t, seed + 12 + d, tinta=0)
    linea(im, T(curva([(0, 6), (12, 12), (26, 4)], 4)), 3 * s, seed=seed + 15, t=t)
    for d in (-1, 1):                                             # cejas traviesas
        linea(im, T([(10 + 14 * d - 8, -26 + 4 * d), (10 + 14 * d + 8, -26 - 2 * d)]), 3 * s, seed=seed + 16 + d, t=t)


def _estomago(im, t, a):
    if a <= 0.01:
        return
    e = e_back(pr(t, T_INI, T_INI + 0.6))
    cx, cy = 1080, 560
    S = 1.0 * e
    pts = curva([(-420, -260), (-160, -300), (60, -250), (260, -120), (380, 80), (300, 260), (40, 300), (-220, 210),
                 (-330, 60), (-420, -60)], 10, True)
    pts = np.asarray(pts, np.float32) * S + (cx, cy)
    forma(im, pts, ROSA_C, t, 3400, tinta=6, alfa=a, sombra=(ROSA_OSC, 0, 30, 0.55), luz=(BLANCO, -20, -30, 0.2))
    # tubo que entra (esófago) por arriba a la izquierda
    forma(im, cinta(curva([(cx - 330 * S, cy - 250 * S), (cx - 360 * S, cy - 420 * S), (cx - 330 * S, cy - 600 * S)], 6),
                    90 * S, 90 * S), ROSA_C, t, 3401, tinta=5, alfa=a)
    # jugo gástrico
    lavado(im, (np.asarray(curva([(-300, 90), (300, 90), (260, 250), (40, 280), (-200, 200)], 8, True), np.float32) * S
                + (cx, cy)), rgb("e8d25a"), 0.45 * a, 3402, humedo=6)
    # trocitos de chile que rebotan en la pared
    if t > tEstomago - 0.2:
        for k in range(5):
            u = ((t - tEstomago) * 0.6 + k * 0.21) % 1
            ang = -2.4 + 0.9 * k
            rr = 150 + 120 * abs(math.sin(math.pi * u))
            x, y = cx + rr * math.cos(ang) * S, cy + rr * 0.7 * math.sin(ang) * S
            chile_x(im, x, y, 0.8 * S, t, rot=t * 2 + k, seed=3410 + k, col=ROJO_R if k % 2 else None,
                    col_osc=ROJO_R_OSC if k % 2 else None)
    # Kuri grande baja por el tubo y se queda flotando dentro
    u = suave(pr(t, tSigue, tEstomago + 0.2))
    kx = lerp(cx - 330, cx - 120, u) if u < 1 else cx - 120
    ky = lerp(cy - 640, cy - 60, u) + 8 * math.sin(t * 2.6)
    kuri(im, kx, ky, 1.2 * a + 0.01, t, cara="feliz" if t > tBuenas - 0.2 else "normal", rot=0.2 * (1 - u),
         brazos=(2.2, 2.2) if tBuenas < t < tUlceras + 0.6 else (0.5, 0.5), seed=3440)
    if t > tNoCausa - 0.2:
        en = e_back(pr(t, tNoCausa - 0.2, tNoCausa + 0.1))
        forma(im, rrect(1080, 170, 560, 100, 24), BLANCO, t, 3420, tinta=4, alfa=a)
        rotulo(im, "SIN ÚLCERAS", 1040, 170, int(76 * en) + 2, rgb("2e8b4a"), t, 3421, alfa=a)
        palomita(im, 1300, 165, 0.6 * en, t, seed=3422)
    if t > tEsas - 0.3:
        eb = e_back(pr(t, tEsas - 0.3, tEsas + 0.1))
        bx, by = lerp(1700, 1420, e_out(pr(t, tEsas - 0.3, tBacteria))), 520
        hoyo = pr(t, tBacteria, tBacteria + 0.8)
        if hoyo > 0:
            forma(im, elipse(1395, 560, 26 * hoyo + 1, 18 * hoyo + 1), rgb("9a2a3a"), t, 3430, tinta=3, alfa=a)
        _bacteria(im, bx + 4 * math.sin(t * 30) * hoyo, by, 1.7 * eb * a + 0.01, t)
        if t > tBacteria - 0.2:
            forma(im, rrect(1520, 380, 330, 78, 20), BLANCO, t, 3431, tinta=4, alfa=a)
            rotulo(im, "H. PYLORI", 1520, 380, 54, rgb("3d7a3a"), t, 3432, esc=e_back(pr(t, tBacteria - 0.2, tBacteria + 0.1)),
                   alfa=a)


def _panel(im, t, a, titulo):
    cx, cy, w, h = PANEL
    forma(im, rrect(cx, cy, w, h, 30), rgb("fbf7ee"), t, 3500, tinta=5, alfa=a, sombra=(rgb("c99a9a"), 0, 24, 0.5))
    if titulo:
        rotulo(im, titulo, cx, cy - h / 2 + 70, 74, ROJO_A, t, 3501, alfa=a)


def _sustos(im, t, a):
    """f1 concurso + arterias · f2 esófago + anaquel."""
    if a <= 0.01:
        return
    _panel(im, t, a, "¡SUSTOS!")
    # f1 — concurso del Carolina Reaper
    a1 = pr(t, tHombre - 0.3, tHombre) * (1 - pr(t, tOtro - 0.5, tOtro))
    if a1 > 0.01:
        forma(im, rrect(760, 820, 560, 40, 10), rgb("a8744a"), t, 3510, tinta=4, alfa=a1)        # mesa del concurso
        personita(im, 700, 650, 3.4 * e_back(pr(t, tHombre - 0.3, tHombre)) * a1 + 0.01, t, seed=3511)
        if t > tCarolina - 0.3:
            ec = e_back(pr(t, tCarolina - 0.3, tCarolina))
            chile_x(im, 920, 770, 3.0 * ec * a1 + 0.01, t, rot=-0.2, seed=3512, col=ROJO_R, col_osc=ROJO_R_OSC)
            forma(im, rrect(820, 470, 470, 78, 20), BLANCO, t, 3513, tinta=4, alfa=a1)
            rotulo(im, "CAROLINA REAPER", 820, 470, 50, ROJO_R, t, 3514, esc=ec, alfa=a1)
        if t > tConcurso - 0.3:
            trofeo(im, 560, 760, 0.9 * e_back(pr(t, tConcurso - 0.3, tConcurso)) * a1 + 0.01, t, seed=3515)
        if t > tApretaron - 0.6:                                   # el cerebro con sus arterias
            ea = e_back(pr(t, tApretaron - 0.6, tApretaron - 0.2))
            x, y = 1450, 620
            cerebro(im, x, y, 1.25 * ea * a1 + 0.01, t, cara="susto", boca="grito" if t > tApretaron else "sonrisa", seed=3520,
                    alfa=a1)
            apr = suave(pr(t, tApretaron, tApretaron + 0.5)) * (1 - suave(pr(t, tRato + 0.2, tArterias + 0.6)))
            S = 1.25 * ea
            for k, ruta in enumerate([[(-110, 40), (-60, 10), (-20, 20), (30, -20), (90, -10)],
                                      [(-80, -60), (-30, -40), (10, -70), (60, -60), (110, 20)],
                                      [(-40, 80), (0, 50), (40, 70), (90, 50)]]):
                pts = [(x + px * S, y + py * S) for px, py in ruta]
                anch = lerp(18, 5, apr) * ea
                forma(im, cinta(curva(pts, 6), anch, anch), ROJO_R, t, 3530 + k, tinta=2.4, alfa=a1)
            if t > tApretaron - 0.1:
                forma(im, rrect(1450, 880, 400, 78, 20), BLANCO, t, 3540, tinta=4, alfa=a1)
                rotulo(im, "SE APRETARON", 1450, 880, 50, ROJO_R, t, 3541, esc=e_back(pr(t, tApretaron - 0.1, tApretaron + 0.2)),
                       alfa=a1)
            if t > tRato - 0.1:
                forma(im, rrect(1450, 300, 330, 70, 20), BLANCO, t, 3542, tinta=4, alfa=a1)
                rotulo(im, "POR UN RATO", 1450, 300, 44, TINTA, t, 3543, tinta=False, alfa=a1)
    # f2 — esófago con grieta + anaquel con la botana retirada
    a2 = pr(t, tOtro - 0.3, tOtro + 0.1) * (1 - pr(t, tFleco - 0.6, tFleco - 0.2))
    if a2 > 0.01:
        ex = 640
        forma(im, rrect(ex, 600, 150, 560, 70), ROSA_C, t, 3550, tinta=5, alfa=a2, sombra=(ROSA_OSC, 22, 0, 0.5))
        forma(im, rrect(ex, 600, 60, 520, 30), rgb("d98896"), t, 3551, tinta=0, alfa=0.6 * a2)
        forma(im, rrect(ex, 960, 300, 70, 20), BLANCO, t, 3552, tinta=4, alfa=a2)
        rotulo(im, "ESÓFAGO", ex, 960, 50, TINTA, t, 3553, tinta=False, alfa=a2)
        if t > tFantasma - 0.3:
            ef = e_back(pr(t, tFantasma - 0.3, tFantasma))
            chile_x(im, 860, 360, 1.7 * ef * a2 + 0.01, t, rot=0.5, seed=3554, col=rgb("e8572c"), col_osc=rgb("a8361a"))
            forma(im, rrect(890, 230, 400, 70, 20), BLANCO, t, 3555, tinta=4, alfa=a2)
            rotulo(im, "CHILE FANTASMA", 890, 230, 46, rgb("c8401e"), t, 3556, esc=ef, alfa=a2)
        if t > tRompio - 0.1:
            g = e_out(pr(t, tRompio - 0.1, tRompio + 0.5))
            pts = [(ex - 60, 520), (ex - 20, 560), (ex - 46, 600), (ex + 4, 640), (ex - 24, 680), (ex + 30, 720)]
            n = max(2, int(len(pts) * g))
            linea(im, pts[:n], 8, col=rgb("6a1a1a"), seed=3557, t=t, alfa=a2)
        if t > tDosMil - 0.4:                                      # anaquel de la tienda
            es = e_back(pr(t, tDosMil - 0.4, tDosMil))
            sx, sy = 1420, 560
            forma(im, rrect(sx, sy + 160, 560 * es + 1, 26, 8), rgb("a8744a"), t, 3560, tinta=4, alfa=a2)
            forma(im, rrect(sx, sy - 120, 560 * es + 1, 26, 8), rgb("a8744a"), t, 3561, tinta=4, alfa=a2)
            for k in range(4):                                     # botanas normales
                forma(im, rrect(sx - 210 + 110 * k, sy - 190, 80 * es + 1, 120 * es + 1, 12),
                      rgb(["f2b84b", "7cb0e0", "e07a5f", "8fc97a"][k]), t, 3562 + k, tinta=3, alfa=a2)
            sale = e_out(pr(t, tRetiro - 0.2, tTiendas + 0.6))      # la cajita negra del reto se va
            bx = sx + 900 * sale
            forma(im, rrect(bx, sy + 85, 150 * es + 1, 120 * es + 1, 14), rgb("26262c"), t, 3570, tinta=4, alfa=a2)
            chile_x(im, bx, sy + 85, 0.9 * es + 0.01, t, seed=3571, col=ROJO_R, col_osc=ROJO_R_OSC)
            if t > tRetiro - 0.1:
                er = e_back(pr(t, tRetiro - 0.1, tRetiro + 0.2))
                forma(im, rrect(sx, sy + 300, 470 * er + 1, 110 * er + 1, 18), BLANCO, t, 3572, tinta=5, alfa=a2)
                rotulo(im, "RETIRADO · 2023", sx, sy + 300, int(58 * er) + 2, ROJO_A, t, 3573, rot=-0.04, alfa=a2)


def _fleco(im, t):
    if not tFleco - 0.6 < t < tUltima + 0.2:
        return
    a = pr(t, tFleco - 0.6, tFleco - 0.2) * (1 - pr(t, tUltima - 0.4, tUltima))
    _panel(im, t, a, "")
    _, idf, *_ = TARJETAS["fleco"]
    tarjeta(im, idf, 860, 300, 760, t, tFleco - 0.45, tUltima - 0.1)
    if t > tApuntan - 0.4:
        e = e_back(pr(t, tApuntan - 0.4, tApuntan))
        personita(im, 640, 700, 2.4 * e * a + 0.01, t, seed=3600)
        bx = 1080
        forma(im, rrect(bx, 760, 190 * e + 1, 160 * e + 1, 16), rgb("26262c"), t, 3601, tinta=4, alfa=a)
        rotulo(im, "RETO", bx, 690, 40, BLANCO, t, 3602, alfa=a * e)
        chile_x(im, bx, 780, 1.1 * e + 0.01, t, seed=3603, col=ROJO_R, col_osc=ROJO_R_OSC)
        if t > tPagan - 0.2:                                       # monedas que van de la persona a la caja
            for k in range(4):
                u = ((t - tPagan) * 0.9 + k * 0.25) % 1
                x = lerp(700, bx - 40, u)
                y = 640 - 120 * math.sin(math.pi * u)
                forma(im, elipse(x, y, 22, 22), ORO, t, 3610 + k, tinta=3, alfa=a)
                rotulo(im, "$", x, y + 2, 26, rgb("8a5a14"), t, 3615 + k, tinta=False, alfa=a)
            forma(im, rrect(860, 520, 430, 76, 20), BLANCO, t, 3620, tinta=4, alfa=a)
            rotulo(im, "PAGAN POR SUFRIR", 860, 520, 46, ROJO_A, t, 3621, esc=e_back(pr(t, tPagan - 0.2, tPagan + 0.1)), alfa=a)
    if t > tNegocio - 0.3:
        e = e_back(pr(t, tNegocio - 0.3, tNegocio))
        kuri(im, 1500, 700, 1.4 * e * a + 0.01, t, cara="feliz", brazos=(2.2, 2.2), seed=3630)
        forma(im, rrect(1500, 920, 380, 90, 22), BLANCO, t, 3631, tinta=4, alfa=a)
        rotulo(im, "NOSOTROS: $0", 1500, 920, int(54 * e) + 2, rgb("2e8b4a"), t, 3632, alfa=a)


def _ultima(im, t):
    a = pr(t, tParada4 - 0.2, tParada4 + 0.3)
    if a <= 0.01:
        return
    # puerta de SALIDA (discreta) con su candado de calor
    e = e_back(pr(t, tParada4 - 0.2, tParada4 + 0.3))
    forma(im, rrect(820, 600, 380 * e + 1, 560 * e + 1, 30), rgb("e9d3a8"), t, 3700, tinta=5, alfa=a,
          sombra=(rgb("b89a6a"), 20, 0, 0.5))
    forma(im, rrect(820, 300, 300 * e + 1, 80 * e + 1, 14), rgb("2e8b4a"), t, 3701, tinta=4, alfa=a)
    rotulo(im, "SALIDA", 820, 300, int(52 * e) + 2, BLANCO, t, 3702, alfa=a)
    if t > tCerraduras4 - 0.3:
        ec = e_back(pr(t, tCerraduras4 - 0.3, tCerraduras4))
        abre = pr(t, tArde - 0.2, tArde + 0.2)
        candado(im, 820, 640, 1.4 * ec, t, abre=abre, alarma=abre, seed=3710)
        if abre > 0.5:
            llamas(im, 700, 860, 0.6 * abre, t, n=3, seed=3711)
            llamas(im, 940, 860, 0.6 * abre, t, n=3, seed=3712)
    kuri(im, 480, 640 + 8 * math.sin(t * 2.6), 1.2 * e * a + 0.01, t, cara="susto" if t < tMedicos else "feliz", seed=3740)
    # tabla del médico con el sello
    if t > tMedicos - 0.3:
        em = e_back(pr(t, tMedicos - 0.3, tMedicos + 0.1))
        cx, cy = 1460, 600
        forma(im, rrect(cx, cy, 520 * em + 1, 640 * em + 1, 24), rgb("a8744a"), t, 3720, tinta=5)
        forma(im, rrect(cx, cy + 20, 440 * em + 1, 560 * em + 1, 10), BLANCO, t, 3721, tinta=3)
        forma(im, rrect(cx, cy - 300 * em, 160 * em + 1, 50 * em + 1, 12), rgb("9aa3b4"), t, 3722, tinta=3)
        for k in range(5):
            linea(im, [(cx - 180, cy - 180 + 70 * k), (cx + 180 - 60 * (k % 2), cy - 180 + 70 * k)], 5, col=rgb("b9c0cc"),
                  seed=3723 + k, t=t, alfa=em)
        if t > tJala - 0.25:
            u = pr(t, tJala - 0.25, tJala + 0.05)
            s = lerp(2.2, 1.0, e_out(u))
            alf = clamp(u * 3)
            linea(im, list(np.asarray(rrect(cx, cy + 40, 470 * s, 120 * s, 16), np.float32)), 8 * s, col=ROJO_A, seed=3731, t=t,
                  cerrado=True, alfa=alf)
            rotulo(im, "JALAPROCTITIS", cx, cy + 40, int(62 * s), ROJO_A, t, 3732, rot=-0.08, alfa=alf)
            if u > 0.95:
                lavado(im, elipse(cx, cy + 40, 300, 90), ROJO_A, 0.08 * (1 - pr(t, tJala + 0.05, tJala + 0.6)), 3733)


def cuadro_crudo(t):
    im = cache("fondo_f", _fondo).copy()
    a0 = 1 - pr(t, tPero - 0.4, tPero + 0.1)
    _estomago(im, t, a0)
    a12 = pr(t, tPero - 0.3, tPero + 0.2) * (1 - pr(t, tFleco - 0.6, tFleco - 0.2))
    if a12 > 0.01:
        _sustos(im, t, a12)
        if tPero - 0.3 < t < tHombre:
            rotulo(im, "CHILES MÁS BRAVOS", 1140, 560, 80, ROJO_R, t, 3800, esc=e_back(pr(t, tBravos - 0.2, tBravos + 0.1)),
                   alfa=1 - pr(t, tHombre - 0.4, tHombre))
    _fleco(im, t)
    _ultima(im, t)
    _metro(im, t)
    return im


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
