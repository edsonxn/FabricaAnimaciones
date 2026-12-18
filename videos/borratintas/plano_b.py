# -*- coding: utf-8 -*-
"""PLANO B (gancho, frases 1-4): el cuaderno visto desde arriba. La mano (mitón + pulgar, brazo IK desde abajo) escribe con la
pluma «y es de color asul», se da cuenta (¡!), sale del cuadro y vuelve con el BORRATINTAS: talla en zigzag y la palabra se
apaga con chispas («como magia») + clip real del borrado en polaroid. Kuri entra con la LUPA: dentro, la palabra sigue ahí,
gris, hecha de moléculas dobladas («¡SIGUE AHÍ!»). Tarjeta de @el_vaiper → «la respuesta primero»: una molécula azul y plana
se dobla y se queda sin color."""
import math

import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, curva, e_back, e_out, elipse, forma, lavado, lerp, linea, pr, rgb, rotulo,
                      suave, terminar)
from comun import ww
from tarjetas_borra import TARJETAS
from personajes import exclama, kuri
from personajes_ia import SUETER, pegar
from piezas_borra import (AZUL_REAL, AZUL_TINTA, ROJO_M, _mascara_texto, borratintas, clip_cuadro, destellos, escrito,
                          hoja_cuaderno, lupa, molecula, pluma, tarjeta)
from piezas_chile import brazo_ik, mano

G = "gancho"
T_INI = ww(G, 1, "te") - 0.6
tEquiv, tPluma = ww(G, 1, "equivocabas"), ww(G, 1, "pluma")
tPasabas, tBlanca, tAzul, tDesap, tMagia = (ww(G, 1, "pasabas"), ww(G, 1, "blanca"), ww(G, 1, "azul"), ww(G, 1, "desaparecia"),
                                            ww(G, 1, "magia"))
tNoticia, tNunca, tSigue, tViejos, tInvisible = (ww(G, 2, "noticia"), ww(G, 2, "nunca"), ww(G, 2, "sigue"), ww(G, 2, "viejos"),
                                                 ww(G, 2, "invisible"))
tVaiper, tRespuesta = ww(G, 3, "vaiper"), ww(G, 3, "respuesta")
tQuita, tForma, tMoleculas, tOtra, tColor = (ww(G, 4, "quita"), ww(G, 4, "forma"), ww(G, 4, "moleculas"), ww(G, 4, "otra"),
                                             ww(G, 4, "color"))
T_FIN = ww("quimica", 0, "mira")

PX = 92
L1 = ("Mi perro se llama Chispas", 330)
L2A, L2B, Y2 = "y es de color", "asul", 500
SM, SP = 3.2, 1.3                     # escala del mitón y del plumón/pluma
HOMBRO = (1150, 1260)
W2A = _mascara_texto(L2A, PX).shape[1]
W2B = _mascara_texto(L2B, PX).shape[1]
X2A = 300 + W2A / 2
X2B = 300 + W2A + 30 + W2B / 2
X2B0, X2B1 = X2B - W2B / 2, X2B + W2B / 2
T_ESC0, T_ESC1 = T_INI + 0.45, tPluma + 0.15         # la pluma escribe la línea 2 mientras dice «te equivocabas con la pluma»
T_SALE, T_VUELVE = tPasabas - 0.1, tBlanca + 0.05     # cambia la pluma por el borratintas fuera de cuadro
T_BOR0, T_BOR1 = tBlanca + 0.2, tDesap + 0.4         # tallado
LUPA = (X2B + 40, Y2 + 40, 250)


def _punta_escribe(t):
    """Punta de la pluma sobre la línea 2 (sigue la escritura con rulitos)."""
    u = pr(t, T_ESC0, T_ESC1)
    x = lerp(300, X2B1, u)
    y = Y2 + 18 + 10 * math.sin(t * 38) * (0 < u < 1)
    return (x, y), u


def _muneca_para(p, ang, largo):
    d = 26 * SM + largo
    return (p[0] - d * math.cos(ang), p[1] - d * math.sin(ang))


def _mano(im, t):
    ang = -2.25 + 0.06 * math.sin(t * 1.3)
    if t < T_SALE:                                                          # escribe con la pluma
        p, u = _punta_escribe(t)
        if t > T_ESC1:                                                      # se detiene: ¡ups! (levanta un poco)
            p = (p[0] + 10, p[1] - 30 * e_out(pr(t, T_ESC1, T_ESC1 + 0.3)))
        lev = suave(pr(t, T_SALE - 0.45, T_SALE))
        p = (p[0] + 200 * lev, p[1] + 700 * lev * lev)                     # sale hacia abajo acelerando
        m = _muneca_para(p, ang, 146 * SP)
        brazo_ik(im, HOMBRO, m, 460, 450, 80, t, SUETER, seed=9500, codo_lado=-1)

        def sost(im2, m=m):
            c = (m[0] + 26 * SM * math.cos(ang), m[1] + 26 * SM * math.sin(ang))
            pluma(im2, c[0], c[1], SP, t, rot=ang, seed=9510)
        mano(im, m[0], m[1], ang, SM, t, cierra=0.75, lado=1, seed=9520, antes=sost)
        return
    # vuelve con el borratintas (la punta blanca va por delante: el plumón va al revés, rot = ang + π)
    v = suave(pr(t, T_VUELVE - 0.4, T_VUELVE + 0.2))
    if t < T_BOR0:
        p = (lerp(X2B + 260, X2B0, v), lerp(1300, Y2 + 30, e_back(v, 1.2)))
    elif t < T_BOR1:                                                        # tallado en zigzag que avanza
        u = pr(t, T_BOR0, T_BOR1)
        zig = 0.5 + 0.5 * math.sin((t - T_BOR0) * 15)
        x = lerp(X2B0, X2B0 + (X2B1 - X2B0) * min(1, u * 1.15), zig)
        p = (x, Y2 + 26 + 14 * math.sin((t - T_BOR0) * 30))
    else:                                                                   # se aparta y se queda quieta abajo
        w = suave(pr(t, T_BOR1, T_BOR1 + 0.6))
        p = (lerp(X2B1, 1260, w), lerp(Y2 + 26, 860, w) + 6 * math.sin(t * 2))
        sale = suave(pr(t, tNoticia - 0.2, tNoticia + 0.5))
        p = (p[0] + 300 * sale, p[1] + 500 * sale * sale)
    m = _muneca_para(p, ang, 150 * SP)
    brazo_ik(im, HOMBRO, m, 460, 450, 80, t, SUETER, seed=9500, codo_lado=-1)

    def sost(im2, m=m):
        c = (m[0] + 26 * SM * math.cos(ang), m[1] + 26 * SM * math.sin(ang))
        borratintas(im2, c[0], c[1], SP, t, rot=ang + math.pi, tapa_b=0.0, tapa_a=1.0, seed=9530, sombra=False)
    mano(im, m[0], m[1], ang, SM, t, cierra=0.75, lado=1, seed=9520, antes=sost)


def _borrado(t):
    """Fracción de «asul» que ya no tiene color."""
    return clamp(pr(t, T_BOR0, T_BOR1) * 1.15)


def cuadro_crudo(t):
    im = hoja_cuaderno().copy()
    escrito(im, L1[0], 300 + _mascara_texto(L1[0], PX).shape[1] / 2, L1[1], PX, t, seed=9600)
    # línea 2: «y es de color» + «asul» (se escribe de corrido)
    _, u = _punta_escribe(t)
    tot = X2B1 - 300
    ua = clamp((u * tot) / W2A)
    ub = clamp((u * tot - W2A - 30) / W2B)
    escrito(im, L2A, X2A, Y2, PX, t, escrito_=ua, seed=9601)
    fb = _borrado(t)
    escrito(im, L2B, X2B, Y2, PX, t, escrito_=ub, borrado=(0.0, fb) if fb > 0 else None, seed=9602)
    if T_ESC1 < t < T_SALE + 0.3:                                       # ¡ups!
        exclama(im, X2B1 + 60, Y2 - 120, 1.4 * e_back(pr(t, T_ESC1, T_ESC1 + 0.3)), t, seed=9610, col=ROJO_M)
        linea(im, curva([(X2B0 - 20, Y2 + 50), (X2B, Y2 + 70), (X2B1 + 20, Y2 + 46)], 6), 6, col=ROJO_M, seed=9611, t=t,
              alfa=0.8 * pr(t, T_ESC1, T_ESC1 + 0.3))
    if T_BOR0 < t < tNunca:                                             # chispas de «magia» donde se apaga la tinta
        destellos(im, X2B0 + (X2B1 - X2B0) * fb, Y2, 110, t, n=7, seed=9620, f=0.5 + 0.5 * pr(t, tMagia - 0.3, tMagia))
        if t > tMagia - 0.1:
            rotulo(im, "¡MAGIA!", X2B1 + 260, Y2 - 10, 84, AZUL_REAL, t, 9621, rot=-0.08, esc=e_back(pr(t, tMagia - 0.1, tMagia + 0.25)),
                   alfa=1 - pr(t, tNunca - 0.4, tNunca))
    _mano(im, t)
    # clip real del borrado (polaroid) mientras dice «como magia» … «noticia»
    a = pr(t, tMagia - 0.3, tMagia + 0.2) * (1 - pr(t, tNunca - 0.2, tNunca + 0.2))
    if a > 0:
        fr = clip_cuadro("_EEIbcE9wpc", 344.0 + (t - tMagia + 0.3) * 0.9, 560, 315)
        pegar(im, fr, 1440, 760, e_back(pr(t, tMagia - 0.3, tMagia + 0.2)) * (1 - 0.3 * pr(t, tNunca - 0.2, tNunca + 0.2)),
              rot=0.05, alfa=clamp(a * 2), t=t, seed=9630)
        rotulo(im, "BORRATINTAS DE VERDAD", 1440, 1010, 36, TINTA, t, 9631, tinta=False, alfa=clamp(a * 2))
    # Kuri con la LUPA: la palabra sigue ahí
    k = suave(pr(t, tNoticia - 0.2, tNoticia + 0.6))
    if k > 0:
        lx, ly, lr = LUPA
        r = lr * e_back(pr(t, tSigue - 0.35, tSigue + 0.2))
        if r > 4:
            def dentro(sub):
                sub[:] = hoja_cuaderno()                                  # aumentada: la palabra en grande, gris
                escrito(sub, L2B, lx, ly - 30, int(PX * 2.1), t, seed=9640, col=np.array([0.55, 0.58, 0.68], np.float32))
                for j in range(3):
                    molecula(sub, lx - 120 + 120 * j, ly + 110 + 14 * math.sin(j * 2.1), 0.38, t, doblez=1.0,
                             color=0.0, seed=9650 + 9 * j, gira=False)
            lupa(im, lx, ly, r, t, dentro, seed=9660, mango=(1, 1))
            if t > tSigue:
                rotulo(im, "¡SIGUE AHÍ!", lx - lr - 230, ly + 170, 80, ROJO_M, t, 9661, rot=0.05, esc=e_back(pr(t, tSigue, tSigue + 0.3)),
                       alfa=1 - pr(t, tVaiper - 0.5, tVaiper - 0.1))
            if t > tInvisible - 0.1:
                rotulo(im, "INVISIBLE", lx - lr - 230, ly + 270, 60, rgb("c8ccd6"), t, 9662, esc=e_back(pr(t, tInvisible - 0.1, tInvisible + 0.2)),
                       alfa=0.9 * (1 - pr(t, tVaiper - 0.5, tVaiper - 0.1)))
        kx = lerp(2150, LUPA[0] + LUPA[2] + 170, e_back(k, 1.2)) + 10 * math.sin(t * 2.3)
        ky = LUPA[1] + 130 + 14 * math.sin(t * 1.9)
        cara = "susto" if tNunca < t < tSigue else ("feliz" if t > tInvisible else "normal")
        kuri(im, kx, ky, 1.7, t, cara=cara, rot=-0.15 * (1 - k), brazos=(0.4, 1.4 if tSigue < t < tVaiper else 0.5), seed=9670)
    if t > tNunca - 0.1:
        rotulo(im, "NUNCA BORRÓ NADA", 1000, 120, 78, ROJO_M, t, 9680, rot=-0.03, esc=e_back(pr(t, tNunca - 0.1, tNunca + 0.25)),
               alfa=1 - pr(t, tVaiper - 0.6, tVaiper - 0.2))
    # tarjeta de @el_vaiper y «la respuesta primero»
    _, idc, *_ = TARJETAS["vaiper"]
    tarjeta(im, idc, 1380, 230, 760, t, tVaiper - 0.35, tQuita - 0.1)
    if tRespuesta - 0.1 < t < tQuita + 0.2:
        rotulo(im, "RESPUESTA PRIMERO", 1380, 470, 64, AZUL_REAL, t, 9690, rot=-0.04, esc=e_back(pr(t, tRespuesta - 0.1, tRespuesta + 0.2)),
               alfa=1 - pr(t, tQuita - 0.1, tQuita + 0.2))
    # la respuesta: molécula azul y plana que se dobla y se queda sin color
    m = e_back(pr(t, tForma - 0.4, tForma + 0.1))
    if m > 0.01:
        d = pr(t, tOtra - 0.1, tOtra + 0.9)
        cx, cy = 1500, 330
        molecula(im, cx, cy + 40 * d, 1.1 * m, t, doblez=d, color=1 - pr(t, tOtra + 0.3, tColor + 0.2), seed=9700)
        if t > tMoleculas:
            rotulo(im, "AZUL", cx, 110, 70, AZUL_REAL, t, 9701, esc=e_back(pr(t, tMoleculas, tMoleculas + 0.25)),
                   alfa=1 - pr(t, tOtra, tOtra + 0.3))
        if t > tColor - 0.1:
            rotulo(im, "SIN COLOR", cx, 110, 76, rgb("c8ccd6"), t, 9702, rot=0.04, esc=e_back(pr(t, tColor - 0.1, tColor + 0.25)))
    return im


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
