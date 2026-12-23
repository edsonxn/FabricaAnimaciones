# -*- coding: utf-8 -*-
"""D · POP: fuera el alambre y cámara lenta · 40 y 55 km/h · Koki · 5 % de energía y chorro con rombos de choque · viaje por el cuello: de 20 a −89 °C ·
hielo seco, nube azul (fotos reales) · Fate."""
from comun import INI, T0, ww
from utiles import *

G = "pop"
T_INI = T0(G) + 0.05
tFue, tAla, tPop, tLen = ww(G, 0, "fuera"), ww(G, 0, "alambre"), ww(G, 0, "pop"), ww(G, 0, "lenta")
tF1, tCua, tFri, tCin, tTib = INI(G, 1), ww(G, 1, "cuarenta"), ww(G, 1, "fria"), ww(G, 1, "cincuenta"), ww(G, 1, "tibia")
tF2, tKok, tMun, tGrK, tPue = INI(G, 2), ww(G, 2, "koki"), ww(G, 2, "municion"), ww(G, 2, "gracias"), ww(G, 2, "puesto")
tF3, tC5, tDet, tSon, tOnd, tCoh = INI(G, 3), ww(G, 3, "cinco"), ww(G, 3, "detras"), ww(G, 3, "sonido"), ww(G, 3, "ondas"), ww(G, 3, "cohete")
tF4, tCon, tVei, tNov = INI(G, 4), ww(G, 4, "congela"), ww(G, 4, "veinte"), ww(G, 4, "noventa")
tF5, tHie, tCri, tAzu, tCie, tBlF, tBla = INI(G, 5), ww(G, 5, "hielo"), ww(G, 5, "cristales"), ww(G, 5, "azul"), ww(G, 5, "cielo"), ww(G, 5, "fria"), ww(G, 5, "blanca")
tF6, tFat, tBut, tNub, tMir = INI(G, 6), ww(G, 6, "fate"), ww(G, 6, "butaca"), ww(G, 6, "nube"), ww(G, 6, "mira")
L_ = A.Comedor(piso=Y0)


def camara(t):
    s = 34 * math.exp(-max(0, t - tPop) * 6) * (t > tPop) + 3.0 * en(t, tDet, tF4 - 0.1, 0.3)
    return cam(t, [
        (T_INI, (-120, -260, -1000), (0, -300, 0), D.F),
        (tAla, (90, -380, -620), (0, -390, 0), D.F),
        (tPop - 0.1, (-60, -330, -760), (0, -370, 0), D.F),
        (tPop + 0.9, (-420, -470, -900), (0, -440, 0), D.F),
        (tF1 - 0.3, (430, -520, -900), (0, -470, 0), D.F),
        (tCua, (-140, -270, -1400), (0, -190, 0), D.F),
        (tTib + 0.6, (180, -270, -1380), (0, -190, 0), D.F),
        (tKok, (-60, -200, -1300), (0, -150, 0), D.F),
        (tPue + 0.3, (110, -190, -1220), (30, -130, 0), D.F),
        (tC5, (-120, -200, -1300), (0, -150, 0), D.F),
        (tDet, (-60, -260, -1250), (0, -260, 0), D.F),
        (tOnd, (-300, -230, -1050), (0, -330, 0), D.F),
        (tCoh + 0.4, (260, -250, -1300), (120, -260, 0), D.F),
        (tF4 + 0.1, (60, 160, -760), (0, 60, 0), D.F),
        (tCon + 0.4, (-60, -40, -860), (40, -60, 0), D.F),
        (tNov + 0.7, (60, -200, -1000), (70, -150, 0), D.F),
        (tHie, (-160, -240, -1150), (0, -230, 0), D.F),
        (tAzu + 0.3, (120, -220, -1250), (120, -190, 0), D.F),
        (tBlF, (0, -210, -1330), (0, -170, 0), D.F),
        (tBla + 0.6, (-120, -210, -1330), (0, -170, 0), D.F),
        (tFat, (60, -200, -1300), (0, -150, 0), D.F),
        (tMir + 0.6, (-60, -200, -1180), (60, -160, 0), D.F),
    ], L_, sac=s)


def poses(t):
    L = []
    # f0 · la botella, el alambre que se desenrosca, el corcho en cámara lenta
    if t < tF1 + 0.1:
        g = suave(pr(t, tFue, tAla)); v = e_in(pr(t, tAla - 0.05, tAla + 0.65))
        con = 2 if v < 1 else 1
        r = pr(t, tPop, tPop + 0.35)                                            # el golpe a velocidad real…
        lento = pr(t, tPop + 0.75, tF1)                                         # …y se repite despacio
        sale = r if t < tPop + 0.75 else 0
        dy = -900 * e_out(sale) if t < tPop + 0.75 else -30 - 270 * lento
        fuera = t >= tPop
        s = 1 - e_in(pr(t, tF1 - 0.25, tF1 + 0.1))
        L += bot(t, 0, 0, 0.8 * s + 0.001, con=con, cerca=True, cara=3 if fuera else (1 if t > tAla else 0), vibra=3.5 * en(t, tAla + 0.2, tPop, 0.25),
                 da=(420 * v, -90 * math.sin(g * 3.14) - 420 * v, -120 * v), ra=-190 * g - 260 * v,
                 dc=(20 * lento * fuera, dy if fuera else 0, 0), rc=(40 * lento if t > tPop + 0.75 else -200 * r) if fuera else 0)
        if t > tPop + 0.75:
            for k in range(14):                                                  # corona de nube que se abre lento, como en la foto real
                a = k / 14 * 6.283
                e = e_out(clamp(lento * 1.15))
                L.append(HO["nube_a"].en(math.cos(a) * 330 * e, -415 - 20 * e + 34 * math.sin(a * 3), math.sin(a) * 240 * e, 0.16 + 0.27 * e, rz=40 * math.sin(k), alfa=0.85 * s, sombra=0, luz=False))
            for k in range(5):
                L.append(HO["nube_a"].en(8 * math.sin(k), -420 - 40 * k * lento * 1.2, 2 + k, 0.14 + 0.1 * lento, alfa=0.8 * s, sombra=0, luz=False))
        f = pr(t, tPop, tPop + 0.5)
        if 0 < f < 1:
            L.append(U["boom"].en(0, -430, -30, 0.3 + 1.1 * e_out(f), rz=25 * f, alfa=1 - f ** 3, sombra=0, luz=False))
        e = ap(t, tPop - 0.02, d=0.25, b=tPop + 0.95, k=2.6)
        if e > 0:
            L.append(letra("¡POP!", 250, ROJO).en(-205, -430, -120, 0.62 * e, rz=-9 + 4 * math.sin(t * 22), mira=True, sombra=60, luz=False))
        e = ap(t, tLen - 0.35, b=tF1 + 0.1)
        if e > 0:
            L.append(placa(["CÁMARA LENTA"], 84, TINTA2).en(-185, -640, -330, 0.36 * e, rz=-3, mira=True, grosor=12, sombra=60, brilla=0.7))
    # f1 · fría contra tibia: el corcho sube según su velocidad
    if tF1 - 0.2 < t < tF2 + 0.15:
        for k, (x, ta, tk, v, txt, col, nom) in enumerate(((-360, tCua, tFri, 40, "40 KM/H", AZUL_T, "FRÍA"), (360, tCin, tTib, 55, "55 KM/H", ROJO, "TIBIA"))):
            e = ap(t, tF1 - 0.1 + 0.12 * k, b=tF2 + 0.1)
            if e <= 0:
                continue
            sal = t > ta - 0.12
            u = e_out(pr(t, ta - 0.12, ta + 0.9))
            alto = 6.6 * v * u + 8 * math.sin(t * 3 + k)
            L += bot(t, x, 0, 0.52 * e, con=1, cara=2 if sal else 1, vibra=0 if sal else 2, dc=(0, -alto if sal else 0, 0), rc=14 * math.sin(t * 5) if sal else 0)
            if k == 0:
                L.append(parado(U["hielos"], x, -60, 0.52 * e, grosor=14))
            if sal:
                y0 = Y0 - 812 * 0.52
                L.append(HO["chorro"].en(x, y0, 3, 0.20 + 0.0045 * v * u, alfa=0.75 * e, sombra=0, luz=False))
                q = ap(t, ta - 0.05, b=tF2)
                L.append(placa([txt], 100, col, seed=k).en(x + (-215 if k == 0 else 215), -330, -70, 0.62 * q, mira=True, rz=-3 + 6 * k, grosor=12, sombra=60, brilla=0.7))
            q = ap(t, tk - 0.2, b=tF2)
            if q > 0:
                L.append(placa([nom], 84, col, seed=3 + k).en(x, 150, -170, 0.52 * q, mira=True, grosor=10, sombra=40, brilla=0.7))
    # f2 · Koki: la goma como munición pierde el puesto contra el corcho
    if tF2 - 0.2 < t < tF3 + 0.1:
        L += carta("koki", t, tKok - 0.35, tF3, -300, -260)
        e = ap(t, tKok + 0.6, b=tF3)
        tiro = pr(t, tMun - 0.25, tMun + 0.45)
        emp = suave(pr(t, tPue - 0.5, tPue))
        x = lerp(-520, 380, tiro) + 330 * emp
        y = 120 - 330 * math.sin(math.pi * tiro) * (tiro < 1) - 60 * math.sin(math.pi * emp)
        L.append(U["goma_susto" if 0 < tiro < 1 else ("goma_triste" if emp > 0.1 else "goma_feliz")].en(x, y + 53, -60, 0.40 * e, rz=720 * e_out(tiro) + 25 * emp, piso=Y0 if tiro in (0, 1) else None,
                                                                                                           sombra=0, grosor=26))
        q = pr(t, tPue - 0.75, tPue - 0.25)
        if q > 0:
            L.append(HO["corcho2"].en(lerp(-1000, 330, e_out(q)), Y0 - 40 * abs(math.sin(t * 7)) * (q < 1 or t > tPue), -40, 1.35 * e, rz=lerp(-200, 0, e_out(q)), piso=Y0, grosor=26))
            z = ap(t, tPue - 0.1, b=tF3)
            if z > 0:
                L.append(placa(["MUNICIÓN", "OFICIAL"], 90, ROJO).en(330, -130, -30, 0.5 * z, mira=True, rz=4, grosor=12, sombra=60, brilla=0.7))
    # f3 · 5 % para el corcho; atrás sale el chorro supersónico
    if tF3 - 0.1 < t < tF4 + 0.1:
        e = ap(t, tF3 + 0.25, b=tDet - 0.05)
        if e > 0:
            L.append(U["pastel5"].en(-60, -110, 0, 0.92 * e, ry=lerp(70, 0, min(1, e)) + 6 * math.sin(t * 2), grosor=26, sombra=90, brilla=0.4))
            q = ap(t, tC5 - 0.1, b=tDet - 0.05)
            L.append(HO["corcho2"].en(110, -430, -40, 0.75 * q, rz=16 + 5 * math.sin(t * 6), sombra=40, grosor=16))
            L.append(placa(["CORCHO: 5 %"], 92, P.CORCHO_O).en(380, -350, -60, 0.62 * q, mira=True, rz=3, grosor=12, sombra=60, brilla=0.7))
        e = ap(t, tDet - 0.3, b=tF4 + 0.1)
        if e > 0:
            u = e_out(pr(t, tDet, tDet + 0.5))
            L += bot(t, 0, 0, 0.55 * e, con=0, vibra=2.5)
            if u > 0:
                L.append(HO["corcho3"].en(30, -290 - 420 * u, 0, 0.55 * e, rz=30 * u + 10 * math.sin(t * 9), sombra=0))
                L.append(HO["chorro"].en(0, Y0 - 812 * 0.55 + 6, 4, 0.62 * u * e, sombra=0, luz=False, alfa=0.95))
                L += nubecitas(t, tDet, 6, 0, -230, 0, "a", vel=0.5, s=0.45, abre=300, sube=90, seed=8, alfa=0.7)
            q = ap(t, tSon - 0.35, b=tCoh - 0.2)
            if q > 0:
                L.append(placa(["MÁS RÁPIDO", "QUE EL SONIDO"], 88, AZUL_T).en(-400, -330, -40, 0.55 * q, mira=True, rz=-3, grosor=12, sombra=60, brilla=0.7))
            q = ap(t, tOnd - 0.1, b=tF4)
            if q > 0:
                L.append(placa(["ONDAS DE CHOQUE"], 84, AZUL_T, seed=4).en(300, -470 if t < tCoh - 0.3 else -560, -30, 0.5 * q, mira=True, rz=3, grosor=12, sombra=60, brilla=0.7))
                L.append(flecha_h(ORO, 300, 54).en(155, -400, -30, 0.45 * q, rz=172, sombra=30))
            q = ap(t, tCoh - 0.3, b=tF4)
            if q > 0:
                L.append(U["cohete"].en(440, -120 + 14 * math.sin(t * 3), 60, 0.72 * q, rz=6, sombra=70, grosor=20))
    # f4 · viaje por el cuello: el gas sale apretado, se estira y se congela
    if tF4 - 0.15 < t < tF5 + 0.1:
        e = en(t, tF4 - 0.15, tF5 + 0.1, 0.3)
        L.append(HO["cuello"].en(0, -60, 0, 0.8, alfa=e, sombra=90, grosor=30))
        frio = suave(pr(t, tVei + 0.1, tNov + 0.1))
        for k in range(16):
            f = (t * 0.62 + k / 16) % 1
            y = 420 - 900 * f
            abre = e_out(clamp((-60 - y) / 420))                                 # ya pasó la boca: se estira
            x = ((k * 7) % 5 - 2) * lerp(26, 150, abre) + 6 * math.sin(t * 9 + k)
            fr = abre > 0.12 and t > tCon - 0.4
            L.append(HO["gas3" if fr else "gas1"].en(x, y, 10 + (k % 3) * 8 - 90 * abre, lerp(0.30, 0.78, abre), alfa=e * min(1, f * 8) * (1 - f ** 5), sombra=0))
            if fr:
                L.append(HO["cristal"].en(x + 30, y - 34, -4 - 90 * abre, 0.34 * abre, rz=40 * t + 30 * k, alfa=e * (1 - f ** 4), sombra=0, luz=False))
        q = ap(t, tVei - 0.5, b=tF5 + 0.05)
        if q > 0:
            k = int(round(24 * frio))
            L.append(U[f"termo{k}"].en(400, 190, -90, 0.52 * q, rz=1.5 * math.sin(t * 30) * frio, grosor=14, sombra=70, brilla=0.5))
            n = int(round(lerp(20, -89, frio) / 6) * 6) if 0.02 < frio < 0.98 else (20 if frio < 0.5 else -89)
            L.append(letra((f"{n} °C").replace("-", "−"), 200, ROJO if n > 4 else HIELO).en(250 if n > 4 else 235, -330, -120, 0.50 * q * (1 + 0.15 * pulso(t, tNov, 0.5)), mira=True, sombra=50, luz=False))
        q = ap(t, tCon - 0.1, b=tF5)
        if q > 0:
            L.append(P.kuri_h("susto").en(-400, -160 + 5 * math.sin(t * 40), -60, 0.55 * q, rz=4 * math.sin(t * 37), sombra=60, brilla=0.3))
    # f5 · hielo seco, nube azul como el cielo, nube blanca (fotos reales)
    if tF5 - 0.1 < t < tF6 + 0.1:
        s = 1 - e_in(pr(t, tF6 - 0.25, tF6 + 0.1))
        bl = suave(pr(t, tBlF - 0.1, tBla + 0.1))
        L += bot(t, 0, 40, 0.62 * s + 0.001, con=0)
        for k in range(16):
            a, f = k * 2.4, 0.5 + 0.5 * math.sin(t * 0.7 + k)
            r = 60 + 14 * k
            x, y, z = math.cos(a) * r * 1.05, -350 - 9 * k + 18 * f, math.sin(a) * r * 0.7
            for c, al in (("a", 1 - bl), ("b", bl)):
                if al > 0.01:
                    L.append(HO["nube_" + c].en(x, y, z, (0.32 + 0.12 * f) * s, rz=30 * math.sin(k + t * 0.3), alfa=0.85 * al * en(t, tF5, None, 0.5), sombra=0, luz=False))
        for k in range(18):
            e = ap(t, tHie - 0.2 + 0.05 * k, b=tCie)
            if e > 0:
                a = k * 1.9 + t * 0.5
                L.append(HO["cristal"].en(math.cos(a) * (120 + 17 * k), -330 + 150 * math.sin(k * 1.7) + 12 * math.sin(t * 2 + k), -120 + 90 * math.sin(a), (0.34 if t < tCri else 0.22) * e, rz=60 * t + k * 20, sombra=0, luz=False))
        q = ap(t, tHie - 0.1, b=tAzu - 0.05)
        if q > 0:
            L.append(placa(["HIELO SECO"], 96, AZUL_T).en(-430, -330, -60, 0.6 * q, mira=True, rz=-3, grosor=12, sombra=60, brilla=0.7))
        q = ap(t, tAzu - 0.2, b=tF6 + 0.05)
        if q > 0:
            L.append(foto("g_tibia.png")[0].en(450, -190, -60, 0.62 * q, mira=True, ry=lerp(90, -4, min(1, q)), grosor=12, sombra=80, brilla=0.8))
            L.append(placa(["TIBIA: AZUL"], 84, AZUL_T, seed=6).en(450, 170, -110, 0.5 * q, mira=True, rz=-2, grosor=10, sombra=40, brilla=0.7))
        q = ap(t, tCie - 0.35, b=tBlF - 0.25)
        if q > 0:
            L.append(U["cielo"].en(-430, -270, -60, 0.62 * q, mira=True, rz=-4 + math.sin(t * 2), grosor=12, sombra=80, brilla=0.7))
        q = ap(t, tBlF - 0.2, b=tF6 + 0.05)
        if q > 0:
            L.append(foto("g_fria.png")[0].en(-450, -190, -60, 0.62 * q, mira=True, ry=lerp(-90, 4, min(1, q)), grosor=12, sombra=80, brilla=0.8))
            L.append(placa(["FRÍA: BLANCA"], 84, TINTA2, seed=7).en(-450, 170, -110, 0.5 * q, mira=True, rz=2, grosor=10, sombra=40, brilla=0.7))
    # f6 · Fate y la butaca roja; la secuencia REAL de cámara rápida
    if t > tF6 - 0.2:
        L += carta("fate", t, tFat - 0.35, tNub - 0.1, -290, -260)
        q = ap(t, tFat + 0.3, b=tBut - 0.1)
        if q > 0:                                                               # Kuri busca la butaca
            L.append(P.kuri_h("normal").en(430 + 130 * math.sin(t * 2.4), -60 + 14 * math.sin(t * 4), -40, 0.6 * q, rz=10 * math.sin(t * 2.4), sombra=60, brilla=0.3))
            L.append(letra("¿?", 170, ORO).en(560, -290, -60, 0.6 * q, mira=True, rz=8 * math.sin(t * 5), sombra=50, luz=False))
        e = ap(t, tBut - 0.35)
        x = lerp(330, 560, suave(pr(t, tNub - 0.4, tNub)))
        L.append(parado(U["butaca"], x, 20, 0.62 * e, ry=-10, grosor=30))
        L.append(P.kuri_h("feliz").en(x - 4, 10, -14, 0.42 * ap(t, tBut + 0.5), rz=4 * math.sin(t * 3), sombra=20, brilla=0.25))
        q = ap(t, tNub - 0.3)
        if q > 0:
            fs = foto([f"tibia{k}.png" for k in range(6)], ancho=700)
            u = (t - tNub) * 6
            k = int(clamp(u if u < 8 else (u - 8) % 9, 0, 5))
            L.append(fs[k].en(-230, -190, -60, 0.72 * q, mira=True, ry=3 * math.sin(t), rz=-1.5, grosor=14, sombra=90, brilla=0.85))
    return L


cuadro_crudo, cuadro = plano(L_, camara, poses, focos=lambda t: [((0, -430, -100), (0.35, 0.6, 1.0), 0.9 * en(t, tPop, tF1, 0.2) + 0.8 * en(t, tCon, tF6, 0.4), 700)],
                             luz=lambda t: dict(amb=lerp(0.80, 0.62, en(t, tF4, tF5, 0.4))))
