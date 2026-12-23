# -*- coding: utf-8 -*-
"""A · GANCHO: tres veces la presión de una llanta, corcho y alambre · el corcho sale y el cuello se hiela (récord antártico) · se rebobina y
Kuri se mete · la cucharita le toma el pelo al tío."""
from comun import INI, ww
from utiles import *

G = "gancho"
T_INI = 0.0
tPres, tLlan, tCor, tAla = ww(G, 0, "presion"), ww(G, 0, "llanta"), ww(G, 0, "corcho"), ww(G, 0, "alambre")
tSale, tPar, tGas, tEnf, tRec = ww(G, 1, "sale"), ww(G, 1, "parpadeo"), ww(G, 1, "gas"), ww(G, 1, "enfria"), ww(G, 1, "record")
tQue, tKuri, tMet = INI(G, 2), ww(G, 2, "kuri"), ww(G, 2, "meter")
tF3, tCuc, tTom, tPelo = INI(G, 3), ww(G, 3, "cucharita"), ww(G, 3, "tomandote"), ww(G, 3, "pelo")
L_ = A.Comedor(piso=Y0)
tio = gente("tio", "a_tio", lambda t: dict(gorro=False, mechon=e_back(pr(t, tTom, tTom + 0.35), 2) * (0.9 + 0.1 * math.sin(t * 20)) if t > tTom else 0.0,
                                            cara="susto" if t > tTom else "normal", boca="o" if t > tTom else "sonrisa",
                                            manos=[(760, 330 + 20 * math.sin(t * 14)), (1160, 330 + 20 * math.cos(t * 14))] if t > tPelo else None))


def camara(t):
    return cam(t, [
        (0.0, (-420, -330, -1180), (-160, -150, 0), D.F),
        (tPres, (-120, -190, -1330), (-60, -150, 0), D.F),
        (tLlan + 0.4, (170, -200, -1420), (70, -120, 0), D.F),
        (tCor - 0.1, (-60, -400, -600), (-150, -370, 0), D.F),
        (tAla + 0.9, (-330, -480, -520), (-150, -385, 0), D.F),
        (tSale - 0.15, (-60, -300, -1020), (0, -330, 0), D.F),
        (tEnf, (120, -260, -1300), (130, -220, 0), D.F),
        (tRec + 1.4, (260, -230, -1240), (190, -170, 0), D.F),
        (tKuri, (-170, -230, -1300), (-60, -200, 0), D.F),
        (tMet + 0.55, (0, -210, -640), (0, -260, 0), D.F),
        (tCuc, (150, -300, -1250), (190, -250, 0), D.F),
        (tPelo + 0.9, (330, -330, -1050), (300, -290, 0), D.F),
    ], L_, sac=22 * math.exp(-max(0, t - tSale) * 6) * (t > tSale))


def poses(t):
    L = []
    c = suave(pr(t, tSale - 1.0, tSale - 0.2))
    bx = lerp(-160, 0, c)
    fuera = t > tSale and t < tQue + 0.45
    u = pr(t, tSale, tSale + 0.7)
    if t > tQue - 0.1:                                                        # rebobina: el corcho regresa
        u = 1 - e_in(pr(t, tQue - 0.1, tQue + 0.45))
    d = (-150 * u, -760 * e_out(u), 0) if fuera else (0, 0, 0)
    con = 2 if t < tSale - 0.55 or t > tQue + 0.5 else 1
    vib = 2.2 * en(t, tCor - 0.2, tAla + 1.4) + 4 * en(t, tSale - 0.5, tSale, 0.3)
    cer = tCor - 0.5 < t < tSale - 0.6
    mete = suave(pr(t, tMet - 0.05, tMet + 0.55)) * (t < tF3 - 0.3)
    if t < tF3 + 0.4 or True:
        L += bot(t, bx, 0, 0.8, con=con if not (t > tF3 - 0.2) else 0, cara=1 if t > tCor - 0.3 and not fuera else (3 if fuera else 0), cerca=cer, dc=d, rc=-300 * u, vibra=vib)
    # llanta que entra rodando + los dos manómetros
    r = e_out(pr(t, tLlan - 0.7, tLlan + 0.2)) * (1 - e_in(pr(t, tCor - 0.75, tCor - 0.2)))
    if r > 0:
        x = lerp(1250, 430, r)
        L.append(HO["llanta"].en(x, Y0 - 146, 60, 0.52, rz=(x - 430) * 0.4, sombra=60, grosor=40))
    sal = 1 - e_in(pr(t, tCor - 1.15, tCor - 0.65))
    m = ap(t, tPres - 0.55) * sal
    if m > 0:
        k = 18 * e_back(pr(t, tPres - 0.2, tPres + 0.5), 1.2) + 0.7 * math.sin(t * 23)
        L.append(mano_h("BOTELLA", k).en(-520, -210, -40, 0.72 * m, mira=True, rz=2 * math.sin(t * 2), grosor=16, sombra=60, brilla=0.5))
    m = ap(t, tLlan - 0.05) * sal
    if m > 0:
        L.append(mano_h("LLANTA", 6 * e_out(pr(t, tLlan, tLlan + 0.5))).en(430, -270, -40, 0.6 * m, mira=True, grosor=16, sombra=60, brilla=0.5))
    m = ap(t, tLlan + 0.35) * sal
    if m > 0:
        L.append(letra("×3", 260, ROJO).en(120, -330, -160, 0.62 * m, rz=-8 + 3 * math.sin(t * 5), mira=True, sombra=60, luz=False))
    # corcho fuera: destello, nube azul, pingüino antártico
    f = pr(t, tSale, tSale + 0.4)
    if 0 < f < 1:
        L.append(U["boom"].en(0, -430, 40, 0.25 + 0.8 * e_out(f), rz=30 * f, alfa=1 - f ** 2, sombra=0, luz=False))
    if tSale < t < tQue + 0.3:
        L += nubecitas(t, tSale, 9, 0, -440, 0, "a", vel=0.42, s=0.62, abre=300, sube=190, seed=3, alfa=(1 - pr(t, tQue - 0.2, tQue + 0.2)) * 0.95)
        L += nubecitas(t, tPar, 7, 0, -440, 0, "a", vel=0.4, s=0.5, abre=240, sube=140, seed=5, alfa=(1 - pr(t, tQue - 0.2, tQue + 0.2)) * 0.95)
    p = ap(t, tEnf + 0.1, b=tQue + 0.35)
    if p > 0:
        L.append(parado(HO["pinguino"], 480, -30, 0.92 * p, ry=-10, grosor=18))
        L.append(U["escarcha"].en(0, -260, -40, 0.62 * p, sombra=0, luz=False))
    p = ap(t, tRec - 0.1, b=tQue + 0.3)
    if p > 0:
        L.append(placa(["RÉCORD: −89 °C"], 92, AZUL_T).en(430, -330, -60, 0.62 * p, mira=True, rz=-3, grosor=12, sombra=60, brilla=0.7))
    # Kuri se mete por el cuello (se encoge al entrar)
    if tQue + 0.1 < t < tMet + 0.62:
        e = e_back(pr(t, tQue + 0.1, tKuri), 1.4)
        x, y = lerp(-1100, -330, e), lerp(-420, -250, e) + 14 * math.sin(t * 3)
        x, y = lerp(x, 0, mete), lerp(y, -400, mete) - 230 * math.sin(math.pi * mete)
        L.append(P.kuri_h("feliz" if t > tKuri else "normal").en(x, y, -60 + 70 * (mete > 0.8), lerp(0.62, 0.05, mete ** 1.5), rz=360 * mete, sombra=60, brilla=0.35))
    # la cucharita y el tío
    if t > tF3 - 0.35:
        g = ap(t, tF3 - 0.3)
        L.append(parado(tio, 440, 60, 0.60 * g, ry=-6, grosor=14))
        v = e_back(pr(t, tTom - 0.25, tTom + 0.25), 1.3)
        q = ap(t, tCuc - 0.35)
        bx_, by_ = 0, Y0 - 812 * 0.8
        alto = 36 * abs(math.sin(t * 9)) * v
        L.append(HO["cuch1" if t > tCuc + 0.6 else "cuch0"].en(lerp(bx_, 446, v), lerp(by_ - 10, -455 - alto * 0.4, v) - 170 * math.sin(math.pi * v) * (v < 1), -20 if v > 0 else 6,
                                                               0.55 * q, rz=8 * math.sin(t * 6) * v, sombra=20))
    return L


cuadro_crudo, cuadro = plano(L_, camara, poses, focos=lambda t: [((0, -430, -100), (0.35, 0.6, 1.0), 0.9 * en(t, tSale, tQue, 0.3), 620)])
