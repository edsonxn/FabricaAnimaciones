# -*- coding: utf-8 -*-
"""J · CIERRE: el resumen en cuatro piezas · Charlie · la pregunta · SUSCRÍBETE."""
from comun import INI, T0, ww
from utiles import *

G = "cierre"
T_INI = T0(G) + 0.05
tMuc, tCor, tFri, tCuc, tNad = ww(G, 0, "mucho"), ww(G, 0, "corcho"), ww(G, 0, "frio"), ww(G, 0, "cuchara"), ww(G, 0, "no sirve")
tF1, tCha, tTat, tNo, tPer = INI(G, 1), ww(G, 1, "charlie"), ww(G, 1, "tatuajes"), ww(G, 1, "no"), ww(G, 1, "pero")
tF2, tCas, tDon, tUlt = INI(G, 2), ww(G, 2, "en tu"), ww(G, 2, "donde"), ww(G, 2, "ultimo")
tF3, tSus, tCom, tGua = INI(G, 3), ww(G, 3, "suscribete"), ww(G, 3, "compartelo"), ww(G, 3, "guarda")
L_ = A.Comedor(piso=Y0, quita=("plato",))
tia = gente("tia", "j_tia", lambda t: dict(gorro=False, cara="feliz", boca="abierta" if math.sin(t * 9) > 0 else "sonrisa",
                                           manos=[(790, 700), (1180, 470 + 26 * math.sin(t * 8))] if t < tDon + 9 else None))
tio = gente("tio", "j_tio", lambda t: dict(gorro=False, cara="feliz" if t < tDon - 0.2 else "susto", boca="sonrisa" if t < tDon - 0.2 else "o", mira=0.6,
                                           manos=[(740, 470 + 26 * math.sin(t * 8 + 2)), (1130, 700)]))


def camara(t):
    return cam(t, [
        (T_INI, (-300, -260, -1350), (-60, -130, 0), D.F), (tCuc, (260, -250, -1400), (60, -130, 0), D.F), (tCha, (60, -200, -1300), (0, -150, 0), D.F),
        (tPer + 0.8, (-70, -200, -1220), (0, -150, 0), D.F), (tCas, (120, -240, -1350), (0, -170, 0), D.F), (tUlt + 0.5, (-120, -250, -1300), (0, -180, 0), D.F),
        (tSus, (0, -230, -1200), (0, -170, 0), D.F), (tCom + 1.5, (120, -240, -1300), (20, -160, 0), D.F), (tCom + 5, (-60, -250, -1420), (0, -160, 0), D.F)], L_)


def poses(t):
    L = []
    if t < tF1 + 0.2:
        S = 1 - e_in(pr(t, tF1 - 0.15, tF1 + 0.2))
        for k, (x, tk, nom, col) in enumerate(((-640, tMuc, "GAS", AZUL_T), (-215, tCor, "CORCHO", P.CORCHO_O), (215, tFri, "FRÍO", AZUL_T), (640, tCuc, "NADA", ROJO))):
            e = ap(t, tk - 0.3) * S
            if e <= 0:
                continue
            if k == 0:
                L.append(parado(U["bot_gas"], x, 0, 0.55 * e, grosor=14))
                for j in range(5):
                    f = (t * 0.6 + j / 5) % 1
                    L.append(HO["gas2"].en(x + (j % 2 * 2 - 1) * (80 + 30 * f), 120 - 330 * f, -40, 0.3 * S, alfa=min(1, f * 6) * (1 - f), sombra=0))
            elif k == 1:
                L += bot(t, x, 0, 0.55 * e, con=2, cara=1, vibra=2)
            elif k == 2:
                L.append(parado(HO["pinguino"], x, 0, 0.85 * e, grosor=16))
            else:
                L.append(HO["cuch0"].en(x, -60 + 8 * math.sin(t * 3), 0, 0.72 * e, rz=6 * math.sin(t * 2), sombra=70, grosor=12))
                q = ap(t, tNad - 0.2) * S
                L.append(U["tache"].en(x, -20, -60, 0.72 * q, sombra=30))
            L.append(placa([nom], 92, col, seed=k).en(x, Y0 + 14, -170, 0.45 * e, mira=True, grosor=8, sombra=30, brilla=0.7))
    if tF1 - 0.2 < t < tF2 + 0.1:
        L += carta("charlie", t, tCha - 0.35, tF2, -290, -270)
        e = ap(t, tCha + 0.4, b=tF2)
        n = t > tNo - 0.1
        L.append(U["goma_triste" if n else "goma_feliz"].en(430 + 50 * math.sin(t * 9) * (tTat - 0.6 < t < tNo), 177, -30, 0.62 * e, piso=Y0, rz=3 * math.sin(t * 9), grosor=34))
        q = ap(t, tNo - 0.1, d=0.25, b=tPer + 0.4, k=2.6)
        L.append(letra("NO", 330, ROJO).en(430, -190, -90, 0.72 * q, mira=True, rz=-7, sombra=60, luz=False))
        q = ap(t, tPer + 0.35, b=tF2)
        L.append(letra("¡GRACIAS!", 150, ORO).en(430, -190, -60, 0.6 * q, mira=True, rz=5, sombra=60, luz=False))
    if tF2 - 0.2 < t < tF3 + 0.1:
        s = ap(t, tF2 - 0.15, b=tF3 + 0.05)
        L.append(parado(tia, -560, 40, 0.60 * s, ry=6, grosor=14))
        L.append(parado(tio, 560, 40, 0.60 * s, ry=-6, grosor=14))
        L += bot(t, 0, 60, 0.60 * s, con=0)
        q = ap(t, tCas - 0.1, b=tDon - 0.1)
        L.append(HO["cuch1"].en(0, Y0 - 812 * 0.60 - 4, 40, 0.42 * ap(t, tCas), sombra=20))
        L.append(placa(["¿EN TU CASA PONÍAN", "LA CUCHARITA?"], 90, ROJO).en(0, -520, -60, 0.58 * q, mira=True, rz=-2, grosor=12, sombra=70, brilla=0.7))
        q = ap(t, tDon - 0.1, b=tF3)
        L.append(placa(["¿DÓNDE ACABÓ", "EL ÚLTIMO CORCHO?"], 90, AZUL_T).en(0, -520, -60, 0.58 * q, mira=True, rz=2, grosor=12, sombra=70, brilla=0.7))
        u = pr(t, tDon - 0.1, tUlt)                                              # el corcho rebota y acaba en la cabeza del tío
        if u > 0:
            L.append(HO["corcho3" if u < 1 else "corcho2"].en(lerp(0, 560, u), lerp(-260, -298, u) - 240 * math.sin(math.pi * u) - (10 * abs(math.sin(t * 7)) if u >= 1 else 0), 10, 0.62 * s,
                                                              rz=720 * u, sombra=30, grosor=14))
    if t > tF3 - 0.2:
        e = ap(t, tF3 - 0.15)
        ap_ = pulso(t, tSus + 0.05, 0.5)
        sube = suave(pr(t, tCom - 0.3, tCom + 0.4))
        L.append(U["boton"].en(0, lerp(-190, -330, sube), 0, 0.86 * e * (1 - 0.10 * ap_), rz=1.5 * math.sin(t * 2), grosor=40, sombra=90, brilla=0.6))
        L.append(P.kuri_h("feliz").en(330 - 60 * sube, lerp(60, -60, sube) - 120 * ap_, -110, 0.8 * e, rz=8 * math.sin(t * 3), sombra=60, brilla=0.35))
        q = ap(t, tCom - 0.2)
        L += bot(t, -330, 30, 0.52 * q + 0.001, con=2, cara=2 if t > tCom else 0)
        L.append(HO["cuch0" if t < tGua else "cuch1"].en(-560, 30, -20, 0.55 * q, rz=-8 + 10 * math.sin(t * 3), sombra=60, grosor=10))
        L += copa(80, -20, 0.5 * q + 0.001, t)
        for k in range(12):
            f = (t * 0.25 + k / 12) % 1
            L.append(HO["burbuja"].en(-800 + 145 * k, 300 - 1000 * f, -200 + 60 * (k % 4), 0.3 + 0.1 * (k % 3), alfa=0.7 * e * min(1, f * 6), sombra=0, luz=False))
    return L


cuadro_crudo, cuadro = plano(L_, camara, poses)
