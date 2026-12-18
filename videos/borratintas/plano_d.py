# -*- coding: utf-8 -*-
"""PLANO D (puntas): el cuaderno otra vez, con el hueco donde estaba «asul».
f0 el plumón grande arriba: salta la tapa AZUL (anticipación + giro) — «¿por qué otra punta?» — y en el hueco brillan
   bolitas de azufre: la química se quedó en el papel.
f1 la pluma escribe «azul» en el hueco y la tinta se apaga detrás de la punta (¡SE APAGA!); la mano vuelve con la punta azul
   del plumón y escribe «azul» en azul oscuro: se queda (✓).
f2 la punta blanca intenta borrar lo corregido: nada (¡NO SE BORRA!) → «1 SOLA OPORTUNIDAD» como sello.
f3 tarjeta de Fernando + la lista «1.ª vez ✓ / 2.ª vez ✗» · f4 tarjeta de jdas + clip real (garabato y borrado) en la tele."""
import math

import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, curva, e_back, e_out, elipse, forma, lerp, linea, pr, rgb, rotulo, suave,
                      terminar)
from comun import ww
from personajes import kuri, pregunta
from piezas_borra import (AMARILLO_S, AZUL_OSC, AZUL_REAL, ROJO_M, VERDE, _mascara_texto, borratintas, clip_cuadro, destellos,
                          escrito, hoja_cuaderno, mano_cuaderno, tarjeta, tele)
from tarjetas_borra import TARJETAS

P = "puntas"
T_INI = ww(P, 0, "ahora") - 0.4
tOtra, tEscribir, tQuimica, tPapel = ww(P, 0, "otra"), ww(P, 0, "escribir"), ww(P, 0, "quimica"), ww(P, 0, "papel")
tEscribias, tMisma, tApagaba, tAsi, tOtra2, tTraia, tApagar = (ww(P, 1, "escribias"), ww(P, 1, "misma"), ww(P, 1, "apagaba"),
                                                               ww(P, 1, "asi"), ww(P, 1, "otra"), ww(P, 1, "traia"),
                                                               ww(P, 1, "apagar"))
tCorregias, tBorrar, tSola, tOportunidad = ww(P, 2, "corregias"), ww(P, 2, "borrar"), ww(P, 2, "sola"), ww(P, 2, "oportunidad")
tFernando, tMuchas, tAprendias, tGracias, tDos, tImposible = (ww(P, 3, "fernando"), ww(P, 3, "muchas"), ww(P, 3, "aprendias"),
                                                              ww(P, 3, "gracias"), ww(P, 3, "dos"), ww(P, 3, "imposible"))
tJdas, tTintas, tPropio, tGracias2, tVerdad = (ww(P, 4, "jdas"), ww(P, 4, "tintas"), ww(P, 4, "propio"), ww(P, 4, "gracias"),
                                               ww(P, 4, "verdad"))
T_FIN = ww("historia", 0, "y")

PX = 92
L1 = "Mi perro se llama Chispas"
L2A, Y2 = "y es de color", 500
W2A = _mascara_texto(L2A, PX).shape[1]
WZ = _mascara_texto("azul", PX).shape[1]
XZ = 300 + W2A + 30 + WZ / 2
XZ0, XZ1 = XZ - WZ / 2, XZ + WZ / 2
A1_0, A1_1 = tEscribias + 0.1, tApagaba - 0.1        # 1.er «azul» (con la misma pluma: se apaga)
A2_0, A2_1 = tTraia + 0.1, tApagar + 0.3             # 2.º «azul» con la punta azul (se queda)
B_0, B_1 = tBorrar - 0.5, tSola - 0.1                # intenta borrarlo: nada


def _mano(im, t):
    """Mano con lo que toca en cada momento; entra y sale por abajo entre una herramienta y otra."""
    def baja(p, u):                                   # u 0 = en su lugar, 1 = fuera de cuadro (abajo a la derecha)
        return (p[0] + 260 * u, p[1] + 760 * u * u)
    if t < tEscribias - 0.6 or t > tSola + 0.6:
        return
    if t < tAsi + 0.2:                                # pluma: escribe el 1.er «azul»
        u = pr(t, A1_0, A1_1)
        p = (lerp(XZ0, XZ1, u), Y2 + 18 + 10 * math.sin(t * 38) * (0 < u < 1))
        entra = 1 - suave(pr(t, tEscribias - 0.6, tEscribias))
        sale = suave(pr(t, tAsi - 0.3, tAsi + 0.2))
        mano_cuaderno(im, t, baja(p, max(entra, sale)), "pluma", seed=9510)
        return
    if t < tCorregias:                                # punta azul: escribe el 2.º «azul»
        u = pr(t, A2_0, A2_1)
        p = (lerp(XZ0, XZ1, u), Y2 + 18 + 10 * math.sin(t * 38) * (0 < u < 1))
        entra = 1 - suave(pr(t, tOtra2 - 0.2, tTraia + 0.1))
        sale = suave(pr(t, tCorregias - 0.5, tCorregias))
        mano_cuaderno(im, t, baja(p, max(entra, sale)), "escribe", seed=9510)
        return
    # punta blanca: talla lo corregido y no pasa nada
    u = pr(t, B_0, B_1)
    zig = 0.5 + 0.5 * math.sin((t - B_0) * 15)
    p = (lerp(XZ0, XZ1, zig), Y2 + 26 + 14 * math.sin((t - B_0) * 30))
    entra = 1 - suave(pr(t, tCorregias, B_0))
    sale = suave(pr(t, tSola + 0.1, tSola + 0.6))
    mano_cuaderno(im, t, baja(p, max(entra, sale)), "borra", seed=9510)


def cuadro_crudo(t):
    im = hoja_cuaderno().copy()
    escrito(im, L1, 300 + _mascara_texto(L1, PX).shape[1] / 2, 330, PX, t, seed=9600,
            alfa=1 - pr(t, tFernando - 0.7, tFernando - 0.1))
    escrito(im, L2A, 300 + W2A / 2, Y2, PX, t, seed=9601)
    # f0: el plumón grande arriba; la tapa azul salta
    a0 = e_back(pr(t, T_INI, T_INI + 0.5)) * (1 - suave(pr(t, tEscribias - 0.6, tEscribias - 0.1)))
    if a0 > 0.01:
        tapa = 1 - e_out(pr(t, tOtra - 0.05, tOtra + 0.35))
        tapa = tapa + 0.06 * math.sin(math.pi * pr(t, tOtra - 0.25, tOtra - 0.05))           # anticipación: se aprieta
        borratintas(im, 1180, 170 - 300 * (1 - a0), 2.0, t, rot=0.06, tapa_b=1.0, tapa_a=clamp(tapa), seed=9700)
        if t > tOtra:
            pregunta(im, 1560, 120, 1.4 * e_back(pr(t, tOtra, tOtra + 0.3)), t, seed=9701)
            rotulo(im, "¿OTRA PUNTA?", 600, 720, 76, AZUL_REAL, t, 9702, esc=e_back(pr(t, tOtra, tOtra + 0.3)),
                   alfa=1 - pr(t, tQuimica, tQuimica + 0.3))
    # la química que se quedó: bolitas de azufre que brillan en el hueco (f0-f1)
    q = pr(t, tQuimica - 0.1, tQuimica + 0.4) * (1 - pr(t, tCorregias, tCorregias + 0.5))
    if q > 0:
        for k in range(7):
            x = XZ0 + 10 + k * (WZ - 20) / 6
            y = Y2 + 6 * math.sin(t * 3 + k * 1.3)
            forma(im, elipse(x, y + 40, 8 * q, 8 * q), AMARILLO_S, t, 9710 + k, tinta=1.6, alfa=0.7 * q)
            brillo(im, x, y + 40, 22, AMARILLO_S, 0.22 * q)
        if t > tPapel - 0.1 and t < tEscribias:
            rotulo(im, "LA QUÍMICA SIGUE AQUÍ", 600, 720, 58, rgb("b98a24"), t, 9720,
                   esc=e_back(pr(t, tPapel - 0.1, tPapel + 0.2)))
    # 1.er «azul»: se escribe y se apaga detrás de la punta
    u1 = pr(t, A1_0, A1_1)
    if u1 > 0 and t < tTraia + 0.1:
        apaga = clamp(pr(t, A1_0 + 1.3, A1_1 + 0.9))
        escrito(im, "azul", XZ, Y2, PX, t, escrito_=u1, borrado=(0.0, apaga) if apaga > 0 else None, seed=9730)
        if t > tApagaba - 0.2:
            rotulo(im, "¡SE APAGA!", 600, 720, 80, ROJO_M, t, 9731, rot=0.05, esc=e_back(pr(t, tApagaba - 0.2, tApagaba + 0.1)),
                   alfa=1 - pr(t, tTraia - 0.2, tTraia + 0.1))
            destellos(im, XZ, Y2, 90, t, n=5, seed=9732, f=1 - pr(t, tApagaba + 0.4, tTraia))
    # 2.º «azul» con la punta azul: se queda
    u2 = pr(t, A2_0, A2_1)
    if u2 > 0:
        escrito(im, "azul", XZ, Y2, PX, t, escrito_=u2, col=AZUL_OSC, seed=9740)
        if t > tApagar - 0.1:
            v = pr(t, tApagar - 0.1, tApagar + 0.3)
            linea(im, [(XZ1 + 30, Y2 - 10), (XZ1 + 60, Y2 + 30 * e_out(v)), (XZ1 + 60 + 70 * e_out(v), Y2 - 50 * e_out(v))], 14,
                  col=VERDE, seed=9741, t=t)
            rotulo(im, "TINTA QUE NO SE BORRA", 640, 720, 60, AZUL_REAL, t, 9742, esc=e_back(v),
                   alfa=1 - pr(t, tCorregias, tCorregias + 0.3))
    if t > tBorrar - 0.1 and t < tFernando:
        rotulo(im, "¡NO SE BORRA!", 600, 720, 80, ROJO_M, t, 9750, rot=-0.05, esc=e_back(pr(t, tBorrar - 0.1, tBorrar + 0.2)),
               alfa=1 - pr(t, tSola, tSola + 0.3))
    if t > tSola - 0.2 and t < tFernando + 0.2:                      # el sello: «1 SOLA OPORTUNIDAD»
        v = pr(t, tSola - 0.2, tSola + 0.15)
        esc = lerp(2.2, 1.0, e_out(v))
        forma(im, elipse(1340, 740, 230 * esc, 150 * esc, rot=-0.15), rgb("f6e2df"), t, 9760, tinta=6, alfa=clamp(v * 3))
        rotulo(im, "1 SOLA", 1340, 700, int(84 * esc), ROJO_M, t, 9761, rot=-0.15, alfa=clamp(v * 3))
        rotulo(im, "OPORTUNIDAD", 1340, 790, int(54 * esc), ROJO_M, t, 9762, rot=-0.15, alfa=clamp(v * 3))
    _mano(im, t)
    # f3: Fernando
    _, idf, *_ = TARJETAS["fernando"]
    tarjeta(im, idf, 1330, 230, 740, t, tFernando - 0.35, tJdas - 0.4)
    if tMuchas - 0.2 < t < tJdas - 0.3:
        a = pr(t, tMuchas - 0.2, tMuchas + 0.2) * (1 - pr(t, tJdas - 0.7, tJdas - 0.3))
        forma(im, np.array([(1060, 560), (1660, 550), (1670, 860), (1050, 870)], np.float32), rgb("fffdf6"), t, 9770, tinta=4, alfa=a)
        rotulo(im, "1.ª vez", 1250, 630, 56, TINTA, t, 9771, tinta=False, fuente="Inkfree.ttf", alfa=a)
        rotulo(im, "2.ª vez", 1250, 770, 56, TINTA, t, 9772, tinta=False, fuente="Inkfree.ttf", alfa=a)
        if t > tAprendias - 0.1:
            v = e_out(pr(t, tAprendias - 0.1, tAprendias + 0.25))
            linea(im, [(1460, 630), (1490, 660 * 1 + 0 * v), (1490 + 60 * v, 590)], 12, col=VERDE, seed=9773, t=t, alfa=a)
        if t > tDos - 0.1:
            v = e_out(pr(t, tDos - 0.1, tDos + 0.25))
            for d in (-1, 1):
                linea(im, [(1490 - 34 * v, 770 - 34 * v * d), (1490 + 34 * v, 770 + 34 * v * d)], 12, col=ROJO_M, seed=9775 + d, t=t,
                      alfa=a)
        kuri(im, 1760, 900, 1.3, t, cara="feliz" if t > tGracias else "normal", seed=9780, brazos=(0.5, 1.3 if t > tGracias else 0.5))
    # f4: jdas + clip real del borrado
    _, idj, *_ = TARJETAS["jdas"]
    tarjeta(im, idj, 1330, 230, 740, t, tJdas - 0.35, T_FIN + 0.5)
    e = e_back(pr(t, tTintas - 0.3, tTintas + 0.2))
    if e > 0.01:
        fr = clip_cuadro("kN8sCj93VVc", 58.0 + (t - tTintas) * 1.0, 560, 315)
        tele(im, fr, 1320, 720, 0.95 * e, t, seed=9790)
        if t > tVerdad - 0.3:
            rotulo(im, "TINTA + SU BORRADOR", 1320, 1010, 50, AZUL_OSC, t, 9791, esc=e_back(pr(t, tVerdad - 0.3, tVerdad)))
    return im


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
