# -*- coding: utf-8 -*-
"""PLANO F (mitos) — ANIMACIÓN NUEVA #3: LA TINTA QUE REGRESA.
f0 el cuaderno viejo de la niña: donde estaba «asul» no hay nada… y parpadea · f1 la molécula doblada sigue ahí; tres
causas (secador = CALOR, frasco con vapor = ÁCIDO, calendario que suelta hojas = AÑOS) le mandan ondas y SE ENDEREZA: el
«asul» reaparece clarito y la hoja se pone amarilla (cuaderno viejo) · f2 tarjeta de Vicky: una gota de agua en la punta →
la tinta se escurre (¡PEOR!) → la maestra ARRANCA la hoja (se va girando) → en la hoja nueva «azul» bien escrito ✓ y Kuri
triste · f3 tarjeta de Irene: un dedo con saliva frota «asul»: se CORRE pero no se va · f4 tarjeta de Rollins: un plano en
tinta china, la hoja de afeitar raspa la raya equivocada (virutas) y la goma pule → ¡CIRUGÍA! (Kuri con gorro de quirófano)."""
import math

import cv2
import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, curva, e_back, e_in, e_out, elipse, forma, lavado, lerp, linea, mancha_pts,
                      pr, rgb, rotulo, rrect, suave, terminar, tr)
from comun import cache, ww
from personajes import BLANCO, gota, kuri
from piezas_borra import (AMARILLO_S, AZUL_OSC, AZUL_REAL, ROJO_M, VERDE, _mascara_texto, destellos, escrito, frasco,
                          hoja_cuaderno, molecula, secador, tarjeta)
from tarjetas_borra import TARJETAS
from utileria import vapor

M_ = "mitos"
T_INI = ww(M_, 0, "ahora") - 0.4
tNadie, tRegresar = ww(M_, 0, "nadie"), ww(M_, 0, "regresar")
tMolec, tCalor, tVapores, tAnos, tEndereza, tErrores, tReap, tViejos = (ww(M_, 1, "molecula"), ww(M_, 1, "calor"),
                                                                        ww(M_, 1, "vapores"), ww(M_, 1, "anos"),
                                                                        ww(M_, 1, "vuelve"), ww(M_, 1, "errores"),
                                                                        ww(M_, 1, "reaparecen"), ww(M_, 1, "cuadernos"))
tVicky, tAgua, tPeor, tMaestra, tArranco, tOrto, tTristeza, tGraciasV, tMala = (
    ww(M_, 2, "vicky"), ww(M_, 2, "agua"), ww(M_, 2, "peor"), ww(M_, 2, "maestra"), ww(M_, 2, "arranco"),
    ww(M_, 2, "ortografia"), ww(M_, 2, "tristeza"), ww(M_, 2, "gracias"), ww(M_, 2, "aprender"))
tIrene, tSaliva, tCorriera, tMueve, tColor = (ww(M_, 3, "irene"), ww(M_, 3, "saliva"), ww(M_, 3, "corriera"),
                                              ww(M_, 3, "mueve"), ww(M_, 3, "color"))
tRollins, tChina, tRaspando, tPulia, tCirugia, tMaestro = (ww(M_, 4, "rollins"), ww(M_, 4, "china"), ww(M_, 4, "raspando"),
                                                           ww(M_, 4, "pulia"), ww(M_, 4, "cirugia"), ww(M_, 4, "maestro"))
T_FIN = ww("cierre", 0, "jules")

PX = 92
L1 = "Mi perro se llama Chispas"
L2A, Y2 = "y es de color", 500
W2A = _mascara_texto(L2A, PX).shape[1]
WZ = _mascara_texto("asul", PX).shape[1]
XZ = 300 + W2A + 30 + WZ / 2
MOL = (1650, 430)
Y3 = 680                                         # renglón de Irene
SEPIA = rgb("e6cfa0")


def _manchas_viejo():
    im = np.zeros((H, W, 3), np.float32)
    rg = np.random.default_rng(81)
    for k in range(9):
        lavado(im, mancha_pts(rg.uniform(0, W), rg.uniform(0, H), rg.uniform(60, 180), 12000 + k, 0.35), rgb("b08a50"),
               0.5, 12000 + k, humedo=12)
    return im


def _envejece(im, v):
    if v <= 0.01:
        return
    im *= 1 - 0.32 * v
    im += SEPIA * 0.32 * v
    im -= cache("manchas_f", _manchas_viejo) * 0.25 * v


def _pagina_vieja(t):
    """La hoja con el dictado (lo que se arranca en f2)."""
    im = hoja_cuaderno().copy()
    viejo = 0.35 + 0.65 * suave(pr(t, tViejos - 0.3, tViejos + 0.8))
    _envejece(im, viejo * (1 - 0.6 * suave(pr(t, tVicky - 0.6, tVicky))))
    escrito(im, L1, 300 + _mascara_texto(L1, PX).shape[1] / 2, 330, PX, t, seed=9600,
            alfa=1 - pr(t, tVicky - 0.7, tVicky - 0.1))
    escrito(im, L2A, 300 + W2A / 2, Y2, PX, t, seed=9601)
    # «asul»: invisible → parpadea en «regresar» → reaparece clarito
    parpa = 0.45 * max(0.0, math.sin(math.pi * pr(t, tRegresar, tRegresar + 0.5))) + \
        0.3 * max(0.0, math.sin(math.pi * pr(t, tRegresar + 0.7, tRegresar + 1.0)))
    reap = 0.88 * suave(pr(t, tReap - 0.1, tReap + 0.7))
    a = max(parpa, reap)
    if a > 0.01:
        escrito(im, "asul", XZ, Y2, PX, t, col=AZUL_REAL, seed=9602, alfa=a)
    if t >= tAgua:                                               # agua en la punta: la tinta se escurre
        u = e_out(pr(t, tAgua, tPeor + 0.6))
        rg = np.random.default_rng(12100)
        for k in range(7):
            ang = rg.uniform(0, 2 * math.pi)
            dx, dy = math.cos(ang) * 90 * u, abs(math.sin(ang)) * 130 * u + 10
            lavado(im, mancha_pts(XZ + dx * 0.8, Y2 + dy * 0.6, 40 + 50 * u, 12110 + k, 0.4), AZUL_REAL, 0.35 * u,
                   12110 + k, humedo=8)
        lavado(im, mancha_pts(XZ, Y2 + 60 * u, 60 + 70 * u, 12120, 0.3, ry=40 + 120 * u), AZUL_REAL, 0.3 * u, 12120, humedo=10)
    return im


def _mano(im, t, punta, ang, pinta=None, cierra=0.6, seed=12500):
    """Brazo desde abajo + mitón cuya punta queda en `punta`; `pinta` dibuja lo que sostiene."""
    from personajes_ia import SUETER
    from piezas_chile import brazo_ik, mano
    S = 3.0
    d = 70 * S
    m = (punta[0] - d * math.cos(ang), punta[1] - d * math.sin(ang))
    brazo_ik(im, (1250, 1300), m, 470, 460, 80, t, SUETER, seed=seed, codo_lado=-1)
    mano(im, m[0], m[1], ang, S, t, cierra=cierra, lado=1, seed=seed + 20, antes=pinta)


def _hoja_afeitar(im, x, y, s, t, rot, seed):
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, rot)
    forma(im, T(rrect(0, 0, 160, 80, 10)), rgb("cfd6dd"), t, seed, tinta=3 * s, luz=(BLANCO, -10, -10, 0.5),
          sombra=(rgb("8a96a2"), 0, 8, 0.5))
    forma(im, T(rrect(0, 0, 110, 16, 8)), rgb("5a6470"), t, seed + 1, tinta=0)
    for d in (-1, 1):
        forma(im, T(elipse(d * 62, 0, 9, 9)), rgb("5a6470"), t, seed + 2 + d, tinta=0)
    linea(im, T([(-80, 40), (80, 40)]), 3 * s, col=BLANCO, seed=seed + 5, t=t, alfa=0.9)


def _goma(im, x, y, s, t, rot, seed):
    forma(im, tr(rrect(0, 0, 150, 70, 14), x, y, s, rot), rgb("f2a0b0"), t, seed, tinta=3 * s,
          sombra=(rgb("c87080"), 0, 10, 0.5), luz=(BLANCO, -10, -14, 0.35))


def _plano_casa(im, t, raya, seed=12600):
    """Plano de delineante en tinta china (negro). `raya` 0..1 = cuánto queda de la raya equivocada."""
    x0, y0 = 300, 600
    neg = rgb("15151a")
    pts = [(x0, y0), (x0 + 560, y0), (x0 + 560, y0 + 340), (x0, y0 + 340)]
    linea(im, pts, 7, col=neg, seed=seed, t=t, cerrado=True, amp=0.3)
    linea(im, [(x0 + 260, y0), (x0 + 260, y0 + 200)], 5, col=neg, seed=seed + 1, t=t, amp=0.3)
    linea(im, [(x0 + 260, y0 + 200), (x0 + 560, y0 + 200)], 5, col=neg, seed=seed + 2, t=t, amp=0.3)
    linea(im, [(x0 + 80, y0 + 340), (x0 + 180, y0 + 340)], 9, col=rgb("f7f3ea"), seed=seed + 3, t=t, amp=0.2)   # puerta
    for k in range(3):
        linea(im, [(x0 + 340 + 50 * k, y0 + 260), (x0 + 340 + 50 * k, y0 + 320)], 3, col=neg, seed=seed + 4 + k, t=t, alfa=0.6)
    if raya > 0.02:                                       # la raya equivocada (cruza el cuarto)
        linea(im, [(x0 + 40, y0 + 60), (x0 + 520, y0 + 300)], 7, col=neg, seed=seed + 9, t=t, amp=0.3, alfa=0.95 * raya)
    return (x0 + 40, y0 + 60), (x0 + 520, y0 + 300)


def cuadro_crudo(t):
    if t < tArranco + 1.2:
        pag = _pagina_vieja(t)
    else:
        pag = None
    # la hoja nueva (debajo): al principio no se ve; tras el arrancón es la página
    if t >= tArranco - 0.3:
        im = hoja_cuaderno().copy()
        _envejece(im, 0.12)
        zz = [(0, -20)] + [(48 + 26 * (k % 2), -20 + 45 * k) for k in range(26)] + [(0, H + 20)]   # tira rasgada del margen
        forma(im, np.array(zz, np.float32), rgb("efe8d6"), t, 12700, tinta=2.6, sombra=(rgb("cfc4a8"), 6, 0, 0.5))
        if pag is not None:
            u = pr(t, tArranco - 0.05, tArranco + 0.9)
            pre = math.sin(math.pi * pr(t, tArranco - 0.35, tArranco - 0.05))       # anticipación: se levanta un poco
            ang = 2.0 * pre + 32 * e_in(u)
            M = cv2.getRotationMatrix2D((W * 0.9, H * 0.1), ang, 1 + 0.08 * pre - 0.1 * u)
            M[0, 2] += -2300 * e_in(u)
            M[1, 2] += -700 * e_in(u) - 18 * pre
            top = cv2.warpAffine(pag, M, (W, H), flags=cv2.INTER_LINEAR)
            msk = cv2.warpAffine(np.ones((H, W), np.float32), M, (W, H), flags=cv2.INTER_LINEAR)[..., None]
            sh = cv2.GaussianBlur(msk[..., 0], (0, 0), 18)[..., None]
            im *= 1 - 0.35 * sh * (u > 0)
            im = im * (1 - msk) + top * msk
    else:
        im = pag

    # f0 · «lo que nadie te dijo»
    if tNadie - 0.3 <= t < tMolec:
        rotulo(im, "LO QUE NADIE TE DIJO", 960, 110, 72, AZUL_REAL, t, 12800, esc=e_back(pr(t, tNadie - 0.3, tNadie)),
               alfa=1 - pr(t, tMolec - 0.4, tMolec))
    if tRegresar - 0.15 <= t < tMolec + 0.8:
        rotulo(im, "¡PUEDE REGRESAR!", XZ + 40, Y2 + 150, 74, ROJO_M, t, 12801, rot=-0.04,
               esc=e_back(pr(t, tRegresar - 0.15, tRegresar + 0.2)), alfa=1 - pr(t, tMolec + 0.3, tMolec + 0.8))

    # f1 · la molécula doblada + tres causas que la enderezan
    if tMolec - 0.3 <= t < tVicky - 0.2:
        sale = 1 - suave(pr(t, tVicky - 0.8, tVicky - 0.2))
        e = e_back(pr(t, tMolec - 0.3, tMolec + 0.2)) * sale
        der = suave(pr(t, tEndereza, tEndereza + 0.9))
        sac = 10 * math.sin(math.pi * pr(t, tEndereza - 0.25, tEndereza)) * (der == 0)      # se sacude antes
        molecula(im, MOL[0] + sac, MOL[1], 0.8 * e, t, doblez=1 - der, color=der, seed=12900)
        if der > 0.05:
            destellos(im, MOL[0], MOL[1], 160, t, n=8, seed=12910, f=1 - pr(t, tEndereza + 0.6, tEndereza + 1.4), col=AZUL_REAL)
        rotulo(im, "SIGUE AHÍ" if der < 0.5 else "¡SE ENDEREZA!", MOL[0], MOL[1] + 210, 56, AZUL_REAL if der > 0.5 else
               rgb("8a8f9a"), t, 12920, esc=e)
        causas = [(tCalor, 420, "CALOR"), (tVapores, 830, "ÁCIDO"), (tAnos, 1230, "AÑOS")]
        for k, (tc, cx, nombre) in enumerate(causas):
            if t < tc - 0.3:
                continue
            c = e_back(pr(t, tc - 0.3, tc + 0.1)) * sale
            cy = 860
            if k == 0:
                secador(im, cx - 40, cy, 0.8 * c, t, rot=-0.35, encendido=clamp(pr(t, tc, tc + 0.3)) * (t < tViejos), seed=12930)
            elif k == 1:
                frasco(im, cx, cy, 1.1 * c, t, rgb("c8e86a"), etiqueta="ÁCIDO", seed=12940)
                vapor(im, cx, cy - 70 * c, 1.1 * c, t, n=3, seed=12945)
            else:
                forma(im, rrect(cx, cy, 170 * c, 170 * c, 12), BLANCO, t, 12950, tinta=3.4, sombra=(rgb("c9c2b2"), 0, 8, 0.5))
                forma(im, rrect(cx, cy - 64 * c, 170 * c, 44 * c, 10), ROJO_M, t, 12951, tinta=3)
                rotulo(im, "1999", cx, cy + 16 * c, int(54 * c), TINTA, t, 12952, tinta=False)
                for j in range(4):                                       # hojas del calendario que vuelan
                    f = ((t - tc) * 0.9 + j / 4) % 1
                    if t > tc:
                        forma(im, tr(rrect(0, 0, 70, 70, 6), cx + 40 + 260 * f, cy - 30 - 300 * f + 40 * math.sin(f * 7 + j),
                                     1.0, f * 6 + j), BLANCO, t, 12960 + j, tinta=2.4, alfa=1 - f)
            rotulo(im, nombre, cx, cy + 150, 52, ROJO_M if k == 0 else (rgb("6aa84f") if k == 1 else AZUL_REAL), t, 12970 + k,
                   esc=c)
            if tc < t < tEndereza + 0.8:                                 # onda de cada causa hacia la molécula
                for j in range(2):
                    f = ((t - tc) * 0.8 + j / 2) % 1
                    px = lerp(cx, MOL[0], f)
                    py = lerp(cy - 120, MOL[1] + 60, f) - 120 * math.sin(math.pi * f)
                    brillo(im, px, py, 40, rgb("ffb060") if k == 0 else (rgb("b8e86a") if k == 1 else rgb("9ab8e8")),
                           0.5 * (1 - f))
    if tReap - 0.1 <= t < tVicky - 0.3:
        destellos(im, XZ, Y2, 110, t, n=7, seed=12980, f=1 - pr(t, tReap + 0.4, tReap + 1.4), col=AZUL_REAL)
        rotulo(im, "TUS ERRORES REGRESAN", 960, 110, 70, ROJO_M, t, 12981, esc=e_back(pr(t, tErrores - 0.2, tErrores + 0.15)),
               alfa=1 - pr(t, tVicky - 0.8, tVicky - 0.3))

    # f2 · Vicky: agua en la punta → ¡PEOR! → la maestra arranca la hoja → «azul» bien escrito, con tristeza
    _, idv, *_ = TARJETAS["vicky"]
    tarjeta(im, idv, 1380, 230, 760, t, tVicky - 0.35, tIrene - 0.3)
    if tAgua - 0.6 <= t < tAgua + 0.1:
        u = pr(t, tAgua - 0.6, tAgua)
        gota(im, XZ, lerp(-60, Y2 - 30, u * u), 1.4, t, seed=13000)
    if tAgua <= t < tAgua + 0.5:
        for k in range(5):
            a = -math.pi * (0.15 + 0.7 * k / 4)
            f = pr(t, tAgua, tAgua + 0.5)
            gota(im, XZ + math.cos(a) * 110 * f, Y2 - 20 + math.sin(a) * 90 * f + 60 * f * f, 0.5, t, seed=13010 + k,
                 alfa=1 - f)
    if tPeor - 0.15 <= t < tArranco:
        rotulo(im, "¡PEOR!", XZ, Y2 + 260, 90, ROJO_M, t, 13020, rot=0.06, esc=e_back(pr(t, tPeor - 0.15, tPeor + 0.2)))
    if tMaestra - 0.2 <= t < tArranco + 0.8:
        rotulo(im, "¡RAAAS!", 520, 820, 100, ROJO_M, t, 13030, rot=-0.12,
               esc=e_back(pr(t, tArranco - 0.05, tArranco + 0.2)), alfa=1 - pr(t, tArranco + 0.4, tArranco + 0.8))
    if tOrto - 0.4 <= t < tIrene - 0.2:
        u = pr(t, tOrto - 0.4, tOrto + 0.5)
        escrito(im, L2A + " azul", 300 + _mascara_texto(L2A + " azul", PX).shape[1] / 2, Y2, PX, t, escrito_=u, seed=13040,
                alfa=1 - pr(t, tIrene - 0.6, tIrene - 0.2))
        if t > tOrto + 0.5:
            p = e_out(pr(t, tOrto + 0.5, tOrto + 0.9))
            x1 = 300 + _mascara_texto(L2A + " azul", PX).shape[1] + 60
            linea(im, [(x1, Y2), (x1 + 30 * p, Y2 + 34 * p), (x1 + 30 + 60 * p, Y2 + 34 - 70 * p)], 12, col=VERDE, seed=13041,
                  t=t, alfa=1 - pr(t, tIrene - 0.6, tIrene - 0.2))
            rotulo(im, "ORTOGRAFÍA +1", 640, 820, 70, VERDE, t, 13042, esc=e_back(pr(t, tOrto - 0.1, tOrto + 0.2)),
                   alfa=1 - pr(t, tMala - 0.3, tMala))
    if tMala - 0.2 <= t < tIrene - 0.2:
        rotulo(im, "APRENDER A LA MALA", 640, 820, 66, ROJO_M, t, 13043, esc=e_back(pr(t, tMala - 0.2, tMala + 0.1)),
               alfa=1 - pr(t, tIrene - 0.6, tIrene - 0.2))

    # f3 · Irene: un dedo con saliva frota «asul» → se corre, no se borra
    _, idi, *_ = TARJETAS["irene"]
    tarjeta(im, idi, 1380, 230, 760, t, tIrene - 0.35, tRollins - 0.3)
    if tIrene - 0.1 <= t < tRollins - 0.2:
        a = e_back(pr(t, tIrene - 0.1, tIrene + 0.3)) * (1 - pr(t, tRollins - 0.6, tRollins - 0.2))
        x3 = 300 + _mascara_texto("asul", PX).shape[1] / 2
        sm = suave(pr(t, tSaliva + 0.2, tCorriera + 0.4))
        escrito(im, "asul", x3, Y3, PX, t, col=AZUL_REAL, seed=13100, alfa=a * (1 - 0.45 * sm))
        if sm > 0:
            for k in range(6):
                lavado(im, mancha_pts(x3 - 60 + 60 * sm * k / 1.5, Y3 + 6 + 8 * math.sin(k), 46 + 20 * sm, 13110 + k, 0.4,
                                      ry=26 + 10 * sm), AZUL_REAL, 0.28 * sm * a, 13110 + k, humedo=8)
        if tSaliva - 0.6 <= t < tCorriera + 0.9:                          # el dedo (mitón) va, frota y se va
            ent = suave(pr(t, tSaliva - 0.6, tSaliva)) * (1 - suave(pr(t, tCorriera + 0.4, tCorriera + 0.9)))
            fr = math.sin((t - tSaliva) * 16) * (tSaliva < t < tCorriera + 0.3)
            punta = (x3 + 60 * fr + 30 * sm * 6, Y3 + 20 + 500 * (1 - ent))
            _mano(im, t, punta, -1.9, cierra=0.2, seed=13120)
            if tSaliva - 0.2 < t < tSaliva + 0.6:
                gota(im, punta[0] - 10, punta[1] - 20, 0.5, t, seed=13130, alfa=1 - pr(t, tSaliva + 0.2, tSaliva + 0.6))
        if t >= tCorriera - 0.1:
            rotulo(im, "SE CORRE…", 1060, Y3 - 10, 66, AZUL_REAL, t, 13140, esc=e_back(pr(t, tCorriera - 0.1, tCorriera + 0.2)),
                   alfa=a)
        if t >= tColor - 0.9:
            rotulo(im, "PERO NO SE BORRA", 1060, Y3 + 80, 60, ROJO_M, t, 13141, esc=e_back(pr(t, tColor - 0.9, tColor - 0.6)),
                   alfa=a)

    # f4 · Rollins: plano en tinta china, la hoja de afeitar raspa y la goma pule → ¡CIRUGÍA!
    _, idr, *_ = TARJETAS["rollins"]
    tarjeta(im, idr, 1380, 230, 760, t, tRollins - 0.35, T_FIN + 0.6)
    if t >= tChina - 0.4:
        a = e_back(pr(t, tChina - 0.4, tChina))
        if a > 0.95:
            r_ = 1 - 0.85 * suave(pr(t, tRaspando + 0.3, tPulia)) - 0.15 * suave(pr(t, tPulia, tPulia + 1.0))
            p0, p1 = _plano_casa(im, t, r_)
            if t < tRaspando + 0.2:
                linea(im, curva([(p0[0] + 200, p0[1] + 40), (p0[0] + 260, p0[1] + 150), (p0[0] + 300, p0[1] + 80),
                                 (p0[0] + 220, p0[1] + 20)], 8, True), 5, col=ROJO_M, seed=13200, t=t, alfa=0.8)
            if tRaspando - 0.5 < t < tPulia - 0.2:                         # hoja de afeitar en la mano, va y viene
                f = 0.5 + 0.5 * math.sin((t - tRaspando) * 10)
                q = (lerp(p0[0], p1[0], f), lerp(p0[1], p1[1], f))
                ent = suave(pr(t, tRaspando - 0.5, tRaspando)) * (1 - suave(pr(t, tPulia - 0.6, tPulia - 0.2)))
                q = (q[0], q[1] + 600 * (1 - ent))
                _mano(im, t, q, -2.0, pinta=lambda im2: _hoja_afeitar(im2, q[0] + 30, q[1] + 40, 0.9, t, -0.45, 13210),
                      seed=13220)
                rg = np.random.default_rng(int(t * 12))
                for k in range(6):                                      # virutas de papel
                    vx, vy = q[0] + rg.uniform(-60, 60), q[1] + rg.uniform(-10, 60)
                    linea(im, curva([(vx, vy), (vx + 8, vy - 8), (vx + 14, vy)], 3), 2.4, col=rgb("d8d0c0"), seed=13230 + k,
                          t=t, alfa=0.9)
            if tPulia - 0.3 < t < tCirugia - 0.1:                           # la goma pule
                f = 0.5 + 0.5 * math.sin((t - tPulia) * 13)
                q = (lerp(p0[0], p1[0], 0.2 + 0.6 * f), lerp(p0[1], p1[1], 0.2 + 0.6 * f))
                ent = suave(pr(t, tPulia - 0.3, tPulia + 0.1)) * (1 - suave(pr(t, tCirugia - 0.6, tCirugia - 0.1)))
                q = (q[0], q[1] + 600 * (1 - ent))
                _mano(im, t, q, -2.0, pinta=lambda im2: _goma(im2, q[0] + 20, q[1] + 30, 0.9, t, -0.4, 13240), seed=13250)
        rotulo(im, "TINTA CHINA", 580, 555, 56, rgb("c8ccd6"), t, 13260, esc=a,
               alfa=1 - pr(t, tRaspando - 0.3, tRaspando))
    if t >= tCirugia - 0.2:
        e = e_back(pr(t, tCirugia - 0.2, tCirugia + 0.15))
        rotulo(im, "¡CIRUGÍA!", 1060, 560, 110, ROJO_M, t, 13270, rot=-0.06, esc=e)
        forma(im, rrect(1380, 470, 60 * e, 20 * e, 4), ROJO_M, t, 13271, tinta=2.6)
        forma(im, rrect(1380, 470, 20 * e, 60 * e, 4), ROJO_M, t, 13272, tinta=2.6)

    # Kuri abajo a la derecha (reacciona); en el quirófano lleva gorro verde
    if t > T_INI + 0.2:
        cara = "normal"
        if tRegresar - 0.1 < t < tRegresar + 1.4 or tReap < t < tReap + 1.6:
            cara = "susto"
        elif tTristeza - 0.2 < t < tTristeza + 1.6:
            cara = "triste"
        elif tGraciasV < t < tGraciasV + 1.4 or t > tMaestro - 0.1 or tOrto < t < tOrto + 1:
            cara = "feliz"
        kx, ky = 1760, 900 + 8 * math.sin(t * 2.2)
        rot = 0.08 * math.sin(t * 1.3) + (0.35 * math.sin(math.pi * pr(t, tMaestro, tMaestro + 0.9)))  # reverencia
        kuri(im, kx, ky, 1.25, t, cara=cara, rot=rot, seed=13300,
             brazos=(0.5, 1.4) if cara == "feliz" else (0.4, 0.4))
        if cara == "triste":
            gota(im, kx - 26, ky + 10 + 30 * ((t * 1.5) % 1), 0.35, t, seed=13310)
        if t > tCirugia - 0.2:
            g = e_back(pr(t, tCirugia - 0.2, tCirugia + 0.2))
            forma(im, tr(elipse(0, -96, 54, 22), kx, ky, 1.25 * g, rot), rgb("5fb38a"), t, 13320, tinta=3)
    return im


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
