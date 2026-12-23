# -*- coding: utf-8 -*-
"""E · OJO: el corcho llega al ojo antes del parpadeo · fría, 45°, trapo y se gira la botella · suspirar, no tronar · Braulio · el sable · Miguel Ángel."""
from comun import INI, T0, ww
from utiles import *

G = "ojo"
T_INI = T0(G) + 0.05
tCara, tMen, tPar = ww(G, 0, "cara"), ww(G, 0, "menos"), ww(G, 0, "parpadear")
tF1, tFri, tInc, tNad, tMan, tTra, tGir = INI(G, 1), ww(G, 1, "fria"), ww(G, 1, "inclinada"), ww(G, 1, "nadie"), ww(G, 1, "una mano"), ww(G, 1, "trapo"), ww(G, 1, "giras")
tF2, tSus, tTro = INI(G, 2), ww(G, 2, "suspirar"), ww(G, 2, "tronar")
tF3, tBra, tAnt, tDa = INI(G, 3), ww(G, 3, "braulio"), ww(G, 3, "antes"), ww(G, 3, "si te")
tF4, tSab, tCor, tGol, tPre = INI(G, 4), ww(G, 4, "sable"), ww(G, 4, "cortan"), ww(G, 4, "golpe"), ww(G, 4, "presion")
tF5, tMig, tEsp, tFil = INI(G, 5), ww(G, 5, "miguel"), ww(G, 5, "espadas"), ww(G, 5, "filo")
L_ = A.Comedor(piso=Y0, quita=("plato",))
tio = gente("tio", "e_tio", lambda t: dict(gorro=True, cara="susto", boca="o", mira=-1.2, manos=[(800, 700 + 6 * math.sin(t * 30)), (1120, 700 + 6 * math.cos(t * 30))]))


def camara(t):
    return cam(t, [
        (T_INI, (-300, -230, -1250), (-60, -170, 0), D.F),
        (tCara, (120, -260, -1350), (0, -170, 0), D.F),
        (tMen + 0.8, (260, -230, -1180), (120, -200, 0), D.F),
        (tPar - 0.2, (120, -210, -1250), (0, -190, 0), D.F),
        (tF1 + 0.1, (-120, -220, -1300), (-40, -160, 0), D.F),
        (tInc + 0.4, (100, -230, -1330), (60, -130, 0), D.F),
        (tMan, (60, -290, -1000), (130, -200, 0), D.F),
        (tGir + 0.5, (-160, -260, -1050), (70, -130, 0), D.F),
        (tSus, (120, -320, -860), (30, -330, 0), D.F),
        (tTro + 0.5, (-60, -290, -960), (20, -300, 0), D.F),
        (tBra, (60, -200, -1300), (0, -150, 0), D.F),
        (tDa + 1.2, (-60, -200, -1200), (0, -160, 0), D.F),
        (tSab, (-260, -300, -1300), (0, -130, 0), D.F),
        (tGol - 0.2, (120, -330, -900), (170, -200, 0), D.F),
        (tPre + 0.5, (-60, -270, -1150), (130, -200, 0), D.F),
        (tMig, (60, -200, -1300), (0, -150, 0), D.F),
        (tFil + 1.0, (-60, -190, -1200), (30, -140, 0), D.F),
    ], L_, sac=22 * math.exp(-max(0, t - tGol) * 6) * (t > tGol) + 12 * math.exp(-max(0, t - tDa - 0.45) * 7) * (t > tDa + 0.45))


def poses(t):
    L = []
    # f0 · de la botella a la cara
    if t < tF1 + 0.1:
        s = 1 - e_in(pr(t, tF1 - 0.25, tF1 + 0.1))
        L += bot(t, -640, 0, 0.6 * s + 0.001, con=0, rz=38, y=Y0 - 24)
        e = ap(t, T_INI + 0.15)
        L.append(parado(tio, 520, 30, 0.62 * e * s, ry=-8, grosor=14))
        bx, by = boca(-640, 0.6, Y0 - 24, 38)
        u = pr(t, tCara - 0.8, tPar - 0.1)
        u = 0.86 * (0.25 * u + 0.75 * suave(u))
        X, Y = lerp(bx, 455, u), lerp(by, -150, u) - 130 * math.sin(math.pi * u)
        for k in range(12):                                                      # estela punteada = el camino que lleva
            v = k / 12
            if v < u:
                L.append(HO["burbuja"].en(lerp(bx, 455, v), lerp(by, -150, v) - 130 * math.sin(math.pi * v), 4, 0.13 * s, alfa=0.85, sombra=0))
        if t > tCara - 0.85:
            L.append(HO["corcho2"].en(X, Y + 40, -20, 0.66 * s, rz=70 + 420 * u, sombra=50, grosor=16))
            L += nubecitas(t, tCara - 0.8, 6, bx, by, 0, "b", vel=0.6, s=0.4, abre=180, sube=130, seed=2, alfa=0.8 * s)
        q = ap(t, tMen - 0.1, b=tPar - 0.15)
        if q > 0:
            L.append(placa(["MENOS DE 0,05 SEGUNDOS"], 96, ROJO).en(-60, -480, -50, 0.62 * q, mira=True, rz=-2, grosor=12, sombra=60, brilla=0.7))
        q = ap(t, tPar - 0.35, b=tF1 + 0.05)
        if q > 0:
            k = int(clamp((t - tPar + 0.1) * 5, 0, 3))
            L.append(U[f"ojo{k}"].en(-40, -230, -130, 0.95 * q, mira=True, rz=2 * math.sin(t * 3), grosor=16, sombra=90, brilla=0.5))
            L.append(HO["corcho3"].en(lerp(-560, -150, e_out(pr(t, tPar - 0.2, tPar + 0.5))), -210, -190, 0.95 * q, rz=80, grosor=20, sombra=60))
    # f1 y f2 · cómo se abre: fría, 45°, trapo, girar la botella; suspira
    if tF1 - 0.2 < t < tF3 + 0.1:
        s = 1 - e_in(pr(t, tF3 - 0.25, tF3 + 0.1))
        ent = e_back(pr(t, tF1 - 0.15, tF1 + 0.3), 1.2)
        inc = suave(pr(t, tInc - 0.45, tInc + 0.35)) * (1 - 0.75 * suave(pr(t, tF2 - 0.3, tF2 + 0.3)))
        rz = 45 * inc
        gir = en(t, tGir - 0.1, tF2 - 0.1)
        sus = suave(pr(t, tSus - 0.2, tSus + 1.1))
        ex, ey = math.sin(math.radians(rz)), -math.cos(math.radians(rz))
        bx, by = -150 * inc, Y0 - 34 * inc
        con = 1
        L += bot(t, bx, 0, 0.74 * ent * s + 0.001, y=by, con=con, cara=2 if t > tSus - 0.2 else 0, rz=rz, dc=(ex * 95 * sus, ey * 95 * sus, 0), cerca=t > tMan, vibra=0)
        e = ap(t, tFri - 0.3, b=tInc - 0.1)
        if e > 0:
            L.append(parado(U["hielos"], 0, -60, 0.72 * e, grosor=16))
            L.append(placa(["BIEN FRÍA"], 96, AZUL_T).en(-420, -270, -40, 0.6 * e, mira=True, rz=-3, grosor=12, sombra=60, brilla=0.7))
        e = ap(t, tInc + 0.15, b=tMan + 0.2)
        if e > 0:
            L.append(U["arco"].en(bx, Y0 - 4, 30, 0.95 * e, sombra=40, grosor=12, brilla=0.4))
        e = ap(t, tNad - 0.4, b=tMan)
        if e > 0:
            L.append(parado(tio, 620, 260, 0.42 * e, grosor=12))
            L.append(U["tache"].en(620, -130, 200, 0.62 * e, sombra=30))
        # la mano con el trapo en el corcho
        m = en(t, tMan - 0.35, None, 0.4)
        if m > 0:
            q = 720 * 0.74
            px, py = bx + ex * (q + 60 * sus) , by + ey * (q + 60 * sus)
            fuera = suave(pr(t, tSus + 0.5, tSus + 1.2))
            tt = ap(t, tTra - 0.4)
            L.append(U["manota"].en(px + 260 * (1 - m) + 330 * fuera + 40, py - 6 - 40 * fuera, -44, 0.62 * s, rz=-10, sombra=60, grosor=10))
            L.append(U["trapo"].en(px + 260 * (1 - m) + 330 * fuera, py + 4 - 40 * fuera, -30, 0.50 * tt * s, rz=rz * 0.6, sombra=50, grosor=8))
        if gir > 0:
            L.append(U["giro"].en(bx + ex * 170, by + ey * 170, -110, 0.75 * gir, rz=rz + 4 * math.sin(t * 8), sombra=40, brilla=0.5))
            L.append(placa(["GIRA LA BOTELLA"], 92, ROJO).en(-290, -330, -60, 0.5 * gir, mira=True, rz=-3, grosor=12, sombra=60, brilla=0.7))
        if t > tSus - 0.1:
            L += nubecitas(t, tSus, 6, bx + ex * 600, by + ey * 610, -20, "b", vel=0.55, s=0.32, abre=120, sube=130, seed=14, alfa=0.85 * s)
            e = ap(t, tSus - 0.05, b=tTro - 0.1)
            L.append(letra("pssst…", 170, HIELO).en(-300, -390, -60, 0.62 * e, mira=True, rz=-6 + 3 * math.sin(t * 5), sombra=50, luz=False))
        e = ap(t, tTro - 0.2, b=tF3)
        if e > 0:
            L.append(U["boom"].en(-330, -330, -40, 0.42 * e, rz=6 * math.sin(t * 9), sombra=50, luz=False))
            L.append(U["tache"].en(-330, -330, -60, 0.95 * ap(t, tTro + 0.1, b=tF3), sombra=30))
    # f3 · Braulio
    if tF3 - 0.2 < t < tF4 + 0.1:
        L += carta("braulio", t, tBra - 0.35, tF4, -290, -260)
        e = ap(t, tAnt - 0.6, b=tF4 + 0.05)
        L.append(parado(U["senal"], 480, 0, 0.72 * e, ry=-6, rz=14 * math.sin(t * 16) * math.exp(-max(0, t - tDa - 0.45) * 3) * (t > tDa + 0.45), grosor=20))
        q = ap(t, ww(G, 3, "ahora") - 0.15, b=tAnt - 0.4)
        if q > 0:
            L.append(placa(["LLEGAMOS TARDE"], 92, ROJO).en(445, -200, -90, 0.5 * q, mira=True, rz=4 + 2 * math.sin(t * 6), grosor=12, sombra=60, brilla=0.7))
        L.append(P.kuri_h("susto" if t < tAnt - 0.4 or t > tDa + 0.4 else "feliz").en(250, 40 + 12 * math.sin(t * 3), -70, 0.55 * ap(t, tBra + 0.5, b=tF4), sombra=60, brilla=0.3))
        if t > tDa - 0.1:                                                        # el corcho llega volando, pega en la señal y rebota
            u = pr(t, tDa - 0.1, tDa + 0.45); v = t - tDa - 0.45
            if v < 0:
                x, y = lerp(-1000, 440, u), lerp(-100, -190, u) - 140 * math.sin(math.pi * u)
            else:
                x, y = 440 - 330 * min(v, 1.1), min(Y0, -190 - 300 * v + 900 * v * v)
            L.append(HO["corcho3" if v < 0 else "corcho1"].en(x, y, -60, 0.72, rz=700 * u - 260 * max(0, min(v, 1.1)), sombra=40, grosor=16, alfa=1 - pr(t, tF4 - 0.2, tF4)))
    # f4 · el sable
    if tF4 - 0.2 < t < tF5 + 0.1:
        s = ap(t, tF4 - 0.15, b=tF5 + 0.05)
        rz = 58
        ex, ey = math.sin(math.radians(rz)), -math.cos(math.radians(rz))
        bx, by = -330, Y0 - 30
        g = pr(t, tGol - 0.55, tGol) ** 2
        idas = 0.5 + 0.5 * math.sin((t - tSab) * 3.2)
        d = lerp(200 + 170 * idas, 590, g) if t < tGol else 590 + 260 * e_out(pr(t, tGol, tGol + 0.4))
        roto = t > tGol
        w = t - tGol
        L += bot(t, bx, 0, 0.78 * s, y=by, con=0 if roto else 1, cara=1 if t > tSab else 0, rz=rz, piso=True)
        mx, my = boca(bx, 0.78, by, rz)
        if roto:
            x, y = mx + ex * 900 * w, my + ey * 900 * w + 420 * w * w
            L.append(HO["corcho3"].en(x, y, -20, 0.78 * s, rz=rz + 260 * w, sombra=40, grosor=14))
            L.append(U["trozo0"].en(x - 34 * ex, y - 34 * ey, -26, 0.62 * s, rz=rz + 260 * w, sombra=0, grosor=14))
            L.append(U["trozo2"].en(mx + 260 * w, my - 420 * w + 900 * w * w, -60, 0.4 * s, rz=500 * w, sombra=0, grosor=8, alfa=1 - pr(w, 0.8, 1.1)))
            L += nubecitas(t, tGol, 9, mx, my, 0, "b", vel=0.7, s=0.42, abre=330, sube=230, seed=21, alfa=0.85)
            q = ap(t, tPre - 0.5, b=tF5)
            if q > 0:
                L.append(flecha_h(HIELO, 420, 70).en((bx + mx) / 2, (by + my) / 2, -30, 0.95 * q, rz=rz - 90, sombra=30, brilla=0.6))
        f = pr(t, tGol, tGol + 0.35)
        if 0 < f < 1:
            L.append(U["boom"].en(mx, my, -60, 0.2 + 0.6 * e_out(f), alfa=1 - f ** 2, sombra=0, luz=False))
        L.append(HO["sable"].en(bx + ex * d - 560 * ex + 60 * ey * -1 * 0, by + ey * d - 560 * ey - 78, -70, 0.74 * ap(t, tSab - 0.4, b=tF5), rz=rz - 90 + 4, sombra=60, grosor=6))
        q = ap(t, tSab + 0.2, b=tF5)
        if q > 0:
            L.append(placa(["NO LO HAGAS EN CASA"], 84, ROJO).en(-60, -440, -30, 0.48 * q, mira=True, rz=-3, grosor=12, sombra=60, brilla=0.7))
        q = ap(t, tCor - 0.2, b=tPre)
        if q > 0:
            L.append(placa(["CORTA: NADA"], 84, TINTA2, seed=5).en(330, 20, -120, 0.5 * q, mira=True, rz=3, grosor=12, sombra=60, brilla=0.7))
    # f5 · Miguel Ángel
    if t > tF5 - 0.2:
        L += carta("miguel", t, tMig - 0.35, 1e9, -290, -260)
        e = ap(t, tMig + 0.5)
        L.append(U["goma_feliz"].en(430, 177, -20, 0.62 * e, piso=Y0, rz=2 * math.sin(t * 3), grosor=34))
        q = ap(t, tEsp - 0.4)
        roce = 60 * math.sin(t * 7) * (t < tFil)
        L.append(HO["sable"].en(150 + roce, 80 - 0.22 * roce, -70, 0.62 * q, rz=-12, sombra=50, grosor=6))
        if t < tFil and q > 0.9:
            for k in range(6):
                f = (t * 2.2 + k / 6) % 1
                L.append(HO["cristal"].en(470 + 170 * f * math.cos(k * 1.3), 30 - 190 * f + 200 * f * f, -110, 0.15, alfa=1 - f, sombra=0, luz=False))
        L.append(letra("¡GRACIAS!", 150, ORO).en(430, -230, -60, 0.6 * ap(t, ww(G, 5, "gracias") - 0.1), mira=True, rz=5, sombra=60, luz=False))
    return L


cuadro_crudo, cuadro = plano(L_, camara, poses)
