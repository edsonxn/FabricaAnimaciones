# -*- coding: utf-8 -*-
"""F · COPA: los hilitos de burbujas no nacen del vidrio, nacen de una pelusa (la cámara baja hasta ella)."""
from comun import INI, T0, ww
from utiles import *

G = "copa"
T_INI = T0(G) + 0.05
tVes, tVid, tNac, tPel = ww(G, 0, "ves"), ww(G, 0, "vidrio"), ww(G, 0, "nacen", 1), ww(G, 0, "pelusa")
L_ = A.Comedor(piso=Y0)


def camara(t):
    return cam(t, [(T_INI, (-260, -260, -1300), (0, -150, 0), D.F), (tVes + 0.5, (90, -230, -900), (0, -190, 0), D.F), (tVid + 0.4, (-60, -200, -640), (0, -150, 0), D.F),
                   (tPel, (20, -90, -380), (0, -95, 0), D.F), (tPel + 1.6, (6, -92, -165), (4, -94, 0), D.F)], L_)


def poses(t):
    L = bot(t, -470, 160, 0.68, con=0)
    e = 1.0
    x, y = 0, Y0
    L += [HO["copa_a"].en(x, y, 0, e, piso=y, prof=(0, 30, 30)), HO["copa_l"].en(x, y, -4, e, sombra=0, prof=(0, 30, 20))]
    b = en(t, tVes - 0.9, None, 0.8)
    for h, (dx, y0, n) in enumerate(((0, -92, 13), (-33, -170, 9), (36, -210, 8))):
        for p in burbujas(t, n, dx, y0, -6, 360 + y0 - 10, seed=h, vel=120, s=0.095, alfa=0.95 * b):
            p["prof"] = (0, 30, 10)
            L.append(p)
    q = pr(t, tNac - 0.9, tNac - 0.2)
    if q > 0:
        L.append(U["pelo"].en(4, -88, -7, 0.115 * e_back(q), rz=6 * math.sin(t * 2), sombra=0, prof=(0, 30, 6)))
    L.append(HO["copa_f"].en(x, y, -8, e, sombra=0, prof=(0, 30, -20)))
    a = ap(t, tVid - 0.5, b=tNac - 0.1)
    if a > 0:
        L.append(U["tache"].en(130, -120, -60, 0.24 * a, sombra=20))
        L.append(placa(["¿DEL VIDRIO?"], 84, AZUL_T).en(230, -200, -40, 0.32 * a, mira=True, rz=3, grosor=8, sombra=30, brilla=0.7))
    return L


cuadro_crudo, cuadro = plano(L_, camara, poses)
