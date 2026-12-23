# -*- coding: utf-8 -*-
"""I · LA CUCHARITA (cocina): el experimento de 1994 con cuatro botellas y sus manómetros · el mérito era del refri · Rhinox."""
from comun import INI, T0, ww
from utiles import *

G = "cuchara"
T_INI = T0(G) + 0.05
tCuc, tCue, tGas = ww(G, 0, "cucharita"), ww(G, 0, "cuello"), ww(G, 0, "gas")
tF1, tNov, tReg, tAbi, tPla, tAce, tTap, tDos = INI(G, 1), ww(G, 1, "noventa"), ww(G, 1, "region"), ww(G, 1, "abiertas"), ww(G, 1, "plata"), ww(G, 1, "acero"), ww(G, 1, "tapadas"), ww(G, 1, "dos dias")
tF2, tMit, tLas, tTam, tTa2, tDec = INI(G, 2), ww(G, 2, "mitad"), ww(G, 2, "las de"), ww(G, 2, "tambien"), ww(G, 2, "las tapadas"), ww(G, 2, "decima")
tF3, tNad, tRef, tFri, tDes = INI(G, 3), ww(G, 3, "no hace"), ww(G, 3, "refri"), ww(G, 3, "frio"), ww(G, 3, "despacio")
tF4, tRhi, tFra, tGra, tTpn, tCu4 = INI(G, 4), ww(G, 4, "rhinox"), ww(G, 4, "francia"), ww(G, 4, "gracias"), ww(G, 4, "tapon"), ww(G, 4, "cuchara")
L_ = A.Cocina(piso=Y0, quita=("fruta", "plato"))
XS = (-660, -225, 225, 660)


def camara(t):
    return cam(t, [
        (T_INI, (-260, -300, -1200), (0, -200, 0), D.F),
        (tCue, (60, -440, -700), (0, -390, 0), D.F),
        (tGas + 0.5, (-90, -400, -780), (0, -360, 0), D.F),
        (tF1 + 0.4, (0, -280, -1500), (0, -160, 0), D.F),
        (tPla, (-240, -260, -1380), (-60, -150, 0), D.F),
        (tTap, (230, -260, -1400), (70, -150, 0), D.F),
        (tDos + 0.6, (0, -290, -1600), (0, -170, 0), D.F),
        (tMit, (-230, -250, -1480), (-60, -170, 0), D.F),
        (tTam, (0, -240, -1540), (0, -160, 0), D.F),
        (tDec + 0.4, (170, -250, -1640), (50, -150, 0), D.F),
        (tNad, (60, -330, -1100), (0, -230, 0), D.F),
        (tRef - 0.95, (30, -330, -1060), (0, -230, 0), D.F),
        (tRef - 0.1, (360, -300, -560), (700, -250, 900), D.F),
        (tFri - 0.5, (420, -300, -500), (720, -250, 900), D.F),
        (tDes + 0.6, (60, -230, -1300), (120, -140, 0), D.F),
        (tRhi, (60, -200, -1300), (0, -150, 0), D.F),
        (tCu4 + 0.4, (-70, -200, -1220), (40, -150, 0), D.F),
    ], L_)


def cuch(t, x, z, esc, k=0, y=Y0, dy=0.0, alfa=1.0, rz=0.0):
    """Cucharita colgada en el cuello (delante del vidrio)."""
    return HO[f"cuch{k}"].en(x, y - 812 * esc - 4 + dy, z - 16, 0.55 * esc / 0.8, rz=rz, sombra=20, alfa=alfa, prof=(x, y - 200, z - 25))


def poses(t):
    L = []
    if t < tF1 + 0.3:
        s = 1 - e_in(pr(t, tF1 - 0.1, tF1 + 0.3))
        L += bot(t, 0, 0, 0.8 * s + 0.001, con=0)
        c = e_back(pr(t, tCuc - 0.4, tCue + 0.1), 1.3)
        L.append(cuch(t, 260 * (1 - c), 0, 0.8 * s + 0.001, k=1 if t > tGas else 0, dy=-330 * (1 - c), rz=40 * (1 - c)))
        for k in range(8):                                                       # el gas se escapa igual, muerto de risa
            f = (t * 0.7 + k / 8) % 1
            a = en(t, tGas - 0.6)
            L.append(HO["gas2"].en((k % 2 * 2 - 1) * (30 + 150 * f) + 20 * math.sin(6 * f + k), Y0 - 812 * 0.8 - 330 * f, -20 + 40 * (k % 3), (0.2 + 0.22 * f) * s, alfa=a * min(1, f * 8) * (1 - f ** 3), sombra=0))
    if tF1 - 0.2 < t < tF3 + 0.2:
        s = 1 - e_in(pr(t, tF3 - 0.1, tF3 + 0.2))
        esp = pr(t, tDos - 0.5, tDos + 0.5)
        baja = (e_out(pr(t, tMit - 0.7, tMit)), e_out(pr(t, tTam - 0.2, tTam + 0.6)), e_out(pr(t, tTam - 0.05, tTam + 0.75)), e_out(pr(t, tTa2 + 0.2, tDec)))
        meta = (0.5, 0.5, 0.5, 0.9)
        for k, x in enumerate(XS):
            ta = (tAbi, tPla, tAce, tTap)[k]
            e = ap(t, tF1 + 0.1 + 0.12 * k) * s
            if e <= 0:
                continue
            L += bot(t, x, 0, 0.56 * e, con=0)
            y0 = Y0 - 812 * 0.56
            c = e_back(pr(t, ta - 0.45, ta + 0.05), 1.4)
            if k in (1, 2) and c > 0:
                L.append(cuch(t, x, 0, 0.56 * e, k=1 if t > tTam else 0, dy=-260 * (1 - c), alfa=min(1, c * 3)))
            if k == 3 and c > 0:
                L.append(U["tapon"].en(x, y0 + 14 - 260 * (1 - c), -16, 0.56 * e, sombra=0, alfa=min(1, c * 3), prof=(x, Y0 - 200, -25)) if "tapon" in U else
                         HO["tapon"].en(x, y0 + 14 - 260 * (1 - c), -16, 0.56 * e, sombra=0, alfa=min(1, c * 3), prof=(x, Y0 - 200, -25)))
            q = ap(t, ta - 0.1)
            L.append(placa([("ABIERTA", "PLATA", "ACERO", "TAPADA")[k]], 88, TINTA2, seed=k).en(x, Y0 + 14, -150, 0.42 * q * s, mira=True, grosor=8, sombra=30, brilla=0.7))
            m = ap(t, tDos - 0.6 + 0.1 * k) * s
            if m > 0:
                v = lerp(1.0, meta[k], baja[k])
                L.append(mano_h("GAS", 19 * v + 0.4 * math.sin(t * 9 + k)).en(x + 165, -90, -60, 0.72 * m, mira=True, grosor=12, sombra=40, brilla=0.6))
                w = ap(t, (tMit - 0.1, tTam + 0.3, tTam + 0.45, tDec - 0.1)[k]) * s
                if w > 0:
                    L.append(letra(("−50 %", "−50 %", "−50 %", "−10 %")[k], 190, ROJO if k < 3 else rgb("5fd07a")).en(x + 60, -420, -60, 0.45 * w, mira=True, rz=-4 + 3 * k, sombra=60, luz=False))
            if t > tDos and k < 3:                                               # gas que se va
                for j in range(3):
                    f = (t * 0.55 + j / 3 + k * 0.17) % 1
                    L.append(HO["gas2"].en(x + 34 * math.sin(5 * f + j), y0 - 170 * f, -10, 0.17 * s, alfa=(1 - f) * min(1, f * 6), sombra=0))
        e = ap(t, tNov - 0.5, b=tAbi + 0.3)
        if e > 0:
            L.append(placa(["CHAMPAÑA, 1994"], 110, TINTA2, rgb("f3e3bd")).en(0, -460, -30, 0.66 * e, mira=True, rz=-2, grosor=12, sombra=70, brilla=0.6))
        e = ap(t, tDos - 1.0, b=tMit - 0.2)
        if e > 0:
            u = (t - tDos + 0.45) / 0.4
            k = int(clamp(u + 1, 0, 2))
            L.append(U[f"cal{k}"].en(0, -430, -100, 0.62 * e, mira=True, rx=50 * math.sin(math.pi * ((u + 1) % 1)) * (0 < u + 1 < 2), grosor=12, sombra=70, brilla=0.6))
    if tF3 - 0.2 < t < tF4 + 0.1:
        s = ap(t, tF3 - 0.15, b=tF4 + 0.05)
        v = suave(pr(t, tRef - 0.8, tRef - 0.1))
        c = 1 - v
        if c > 0:
            L += bot(t, 0, 0, 0.72 * s * c + 0.001, con=0)
            L.append(cuch(t, 0, 0, 0.72 * s * c + 0.001, k=0))
            q = ap(t, tNad - 0.1, b=tRef - 0.6)
            L.append(letra("NO HACE NADA", 210, ROJO).en(0, -90, -190, 0.62 * q, mira=True, rz=-9, sombra=60, luz=False))
        if v > 0:
            q = ap(t, tRef - 0.2, b=tF4)
            z = ap(t, tRef - 0.1, b=tFri - 0.4)
            L.append(placa(["EL REFRI", "HACÍA TODO"], 96, AZUL_T).en(260, -430, 800, 0.72 * z, mira=True, rz=-3, grosor=12, sombra=60, brilla=0.7))
            L.append(U["escarcha"].en(700, -260, 640, 1.5 * q, sombra=0, luz=False))
            for k, (x, nom, col, vel, n) in enumerate(((-250, "FRÍA", AZUL_T, 45, 3), (170, "TIBIA", ROJO, 210, 12))):
                e = ap(t, tFri - 0.6 + 0.25 * k, b=tF4)
                if e > 0:
                    L += copa(x, -40, 0.72 * e, t, hilos=0)
                    for h in range(3):
                        for p in burbujas(t, n, x + (h - 1) * 24, Y0 - 300 * 0.72, -50 - h, 205, seed=h + 5 * k, vel=vel, s=0.1):
                            p["prof"] = (x, 10, -52)
                            L.append(p)
                    L.append(placa([nom], 88, col, seed=8 + k).en(x, Y0 - 85, -190, 0.45 * e, mira=True, grosor=8, sombra=30, brilla=0.7))
            q = ap(t, tDes - 0.3, b=tF4)
            L.append(placa(["EL FRÍO", "GUARDA EL GAS"], 88, AZUL_T).en(-60, -380, -60, 0.55 * q, mira=True, rz=-3, grosor=12, sombra=60, brilla=0.7))
    if t > tF4 - 0.2:
        L += carta("rhinox", t, tRhi - 0.35, 1e9, -290, -270)
        e = ap(t, tRhi + 0.45)
        br = 14 * abs(math.sin(t * 6)) * (t > tFra)
        L.append(U["goma_feliz"].en(330, 177 - br, -30, 0.62 * e, piso=Y0, grosor=34, rz=2 * math.sin(t * 6)))
        c = pr(t, tFra - 0.5, tFra)
        if c > 0:
            L.append(U["napoleon"].en(290, lerp(-700, 62, e_in(c)) - br, -50, 0.42, rz=-4 + 2 * math.sin(t * 6), sombra=20, grosor=12))
        q = ap(t, tTpn - 0.35)
        if q > 0:
            L.append(HO["tapon"].en(620, 30 + 10 * math.sin(t * 3), -40, 1.5 * q, rz=8 * math.sin(t * 2.2), sombra=80, grosor=20))
        q = ap(t, tCu4 - 0.3)
        if q > 0:
            L.append(HO["cuch0"].en(40, 60, -60, 0.6 * q, rz=-12, sombra=60, grosor=10))
            L.append(U["tache"].en(40, 60, -90, 0.6 * ap(t, tCu4), sombra=30))
    return L


cuadro_crudo, cuadro = plano(L_, camara, poses, focos=lambda t: [((900, -200, 700), (0.4, 0.7, 1.0), 0.9 * en(t, tRef - 0.3, tF4, 0.4), 900)])
