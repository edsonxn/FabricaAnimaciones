# -*- coding: utf-8 -*-
"""H · COPA (sigue): Raúl y su escupitajo · un millón de burbujas y las cosquillas · por qué no se agita: cada burbujita es una puerta de salida."""
from comun import INI, ww
from utiles import *

G = "copa"
T_INI = INI(G, 2) - 0.45
tRau, tEsc, tExc, tMuy, tCop, tOtr = ww(G, 2, "raul"), ww(G, 2, "escupitajo"), ww(G, 2, "excelente"), ww(G, 2, "muy"), ww(G, 2, "la copa"), ww(G, 2, "otro")
tF3, tMil, tRev, tGot, tCos, tNar = INI(G, 3), ww(G, 3, "millon"), ww(G, 3, "reventar"), ww(G, 3, "gotitas"), ww(G, 3, "cosquillas"), ww(G, 3, "nariz")
tF4, tAgi, tLle, tPue, tAbr, tGol = INI(G, 4), ww(G, 4, "agitarla"), ww(G, 4, "llenas"), ww(G, 4, "puerta"), ww(G, 4, "al abrir"), ww(G, 4, "golpe")
L_ = A.Comedor(piso=Y0)
tio = gente("tio", "h_tio", lambda t: dict(gorro=False, cara="apretados" if t > tCos - 0.1 else "feliz", boca="chueca" if t > tCos - 0.1 else "sonrisa",
                                           ladea=0.10 * math.sin(t * 26) * en(t, tCos, tF4)))
RG = np.random.default_rng(3)
SAL = [(RG.uniform(-60, 60), RG.uniform(0, 1), RG.uniform(-150, 150), RG.uniform(260, 470), RG.uniform(0.7, 1.3)) for _ in range(26)]
BUR = [(RG.uniform(-95, 95), RG.uniform(-210, 190), RG.uniform(0.09, 0.2), RG.uniform(0, 6)) for _ in range(46)]


def camara(t):
    return cam(t, [
        (T_INI, (120, -200, -1300), (0, -150, 0), D.F),
        (tMuy, (-60, -200, -1240), (0, -140, 0), D.F),
        (tOtr, (90, -190, -1200), (60, -130, 0), D.F),
        (tMil, (-180, -300, -1250), (0, -190, 0), D.F),
        (tGot, (-90, -420, -760), (20, -330, 0), D.F),
        (tNar + 0.3, (110, -400, -800), (30, -350, 0), D.F),
        (tAgi, (-160, -230, -1250), (0, -150, 0), D.F),
        (tPue + 0.6, (150, -210, -900), (0, -90, 0), D.F),
        (tAbr - 0.1, (30, -260, -1150), (0, -230, 0), D.F),
        (tGol + 1.0, (-110, -330, -1420), (0, -320, 0), D.F),
    ], L_, sac=20 * math.exp(-max(0, t - tAbr - 0.1) * 5) * (t > tAbr + 0.1))


def poses(t):
    L = []
    if t < tF3 + 0.1:
        L += carta("raul", t, tRau - 0.35, tF3, -290, -270)
        s = 1 - e_in(pr(t, tF3 - 0.3, tF3 + 0.1))
        huye = e_back(pr(t, tCop - 0.2, tOtr + 0.2), 1.4)
        L += copa(lerp(230, 560, huye), lerp(0, 60, huye), 0.70 * s, t, rz=12 * math.sin(t * 13) * (0 < pr(t, tCop - 0.2, tOtr + 0.2) < 1))
        e = ap(t, tRau + 0.4, b=tF3)
        asco = t > tMuy
        L.append(U["goma_triste" if asco else "goma_feliz"].en(-180 + 60 * pr(t, tMuy, tCop), 177, -60, 0.55 * e, piso=Y0, rz=2 * math.sin(t * 4), grosor=32))
        c = pr(t, tEsc - 0.45, tEsc + 0.05)
        if 0 < c < 1:
            L.append(U["gotita"].en(-130, lerp(-640, 90, e_in(c)), -80, 0.75, sombra=0))
        elif c >= 1 and t < tCop:
            for k in range(5):
                L.append(U["gotita"].en(-130 + (k - 2) * 60 * pr(t, tEsc, tEsc + 0.3), 110 - 90 * math.sin(math.pi * pr(t, tEsc, tEsc + 0.5)) + 8 * k * 0, -90, 0.28 * s, rz=(k - 2) * 30, sombra=0,
                                        alfa=1 - pr(t, tExc + 0.3, tMuy)))
    if tF3 - 0.2 < t < tF4 + 0.1:
        s = ap(t, tF3 - 0.15, b=tF4 + 0.05)
        L.append(parado(tio, 250, 150, 0.74 * s, grosor=14))
        esc = 0.86 * s
        L += copa(-40, -120, esc, t, hilos=5)
        ys = Y0 - 595 * esc
        a = en(t, tRev - 0.3, tF4 + 0.1)
        for k, (x, f, vx, vy, q) in enumerate(SAL):                              # gotitas que saltan de la superficie
            u = ((t * 1.1 * q) + f) % 1
            y = ys - vy * u * 1.7 + 700 * u * u
            if a > 0 and y < ys + 5:
                L.append(U["gotita"].en(-40 + x * esc + vx * u + 150 * u * (vx > 0), y, -130 + 30 * math.sin(k), 0.15 + 0.05 * math.sin(k), rz=vx * 0.3, alfa=a * min(1, u * 9), sombra=0))
        q = ap(t, tMil - 0.35, b=tRev)
        if q > 0:
            ac = suave(pr(t, tMil + 0.4, tRev + 0.1))                     # la cámara se acerca: el letrero se recoge para no salirse
            L.append(letra("1 MILLÓN", 210, ORO).en(-415 + 95 * ac, -330 - 6 * ac, -60, (0.60 - 0.15 * ac) * q, mira=True, rz=-5, sombra=70, luz=False))
            L.append(placa(["DE BURBUJAS"], 88, TINTA2).en(-415 + 95 * ac, -215 - 22 * ac, -70, (0.55 - 0.13 * ac) * q, mira=True, rz=-3, grosor=12, sombra=60, brilla=0.7))
        q = ap(t, tCos - 0.1, b=tF4)
        if q > 0:
            L.append(letra("¡ACHÚ!" if t > tNar else "ji, ji…", 190, ROJO if t > tNar else ORO).en(330, -470, -60, 0.45 * q, mira=True, rz=7 + 4 * math.sin(t * 9), sombra=60, luz=False))
    if t > tF4 - 0.2:
        e = ap(t, tF4 - 0.15)
        ag = en(t, tAgi - 0.3, tPue - 0.2, 0.25)
        abre = t > tAbr + 0.1
        w = t - tAbr - 0.1
        rz = 17 * math.sin(t * 17) * ag
        dy = -60 * abs(math.sin(t * 17)) * ag
        L += bot(t, 0, 0, 0.8 * e, y=Y0 + dy, con=0 if abre else 1, corte=1, rz=rz, cara=1 if t > tAgi else 0, vibra=4 * en(t, tPue, tAbr + 0.1))
        g = math.radians(rz)
        n = pr(t, tLle - 0.8, tLle + 0.9)
        for k, (x, y, s, f) in enumerate(BUR):
            v = e_back(clamp(n * 2 - k / 46))
            if v > 0:
                yy = y - (260 * w * (1 + s * 3) if abre else 0)
                while yy < -230:
                    yy += 420
                h = Y0 - yy
                xx = dentro_de(x + 3 * math.sin(t * 6 + f), h)
                L.append(HO["burbuja"].en(xx * math.cos(g) + h * math.sin(g), Y0 + dy - h * math.cos(g) + xx * math.sin(g), 0, s * v * e, sombra=0, luz=False, prof=(0, 30, 5)))
        q = ap(t, tPue - 0.7, b=tAbr)
        if q > 0:
            L.append(placa(["CADA BURBUJITA:", "UNA PUERTA DE SALIDA"], 80, AZUL_T).en(-330, -230, -60, 0.45 * q, mira=True, rz=-3, grosor=12, sombra=60, brilla=0.7))
            for k in range(6):
                x, y, s, f = BUR[k * 5]
                L.append(flecha_h(ORO, 220, 60).en(dentro_de(x, Y0 - y), y - 46 - 14 * abs(math.sin(t * 6 + k)), -40, 0.24 * q, rz=-90, sombra=16, brilla=0.6))
        if abre:
            by = Y0 - 812 * 0.8
            L.append(HO["corcho3"].en(-260 * w, by - 1250 * w + 500 * w * w, 0, 0.8, rz=-500 * w, sombra=0, grosor=14))
            for k in range(26):                                                  # surtidor de espuma
                u = (w * 1.15 + k / 26) % 1
                if w > u * 0.8:
                    vx, vz = 330 * math.sin(k * 2.4), 260 * math.cos(k * 3.7)
                    y = by - 720 * u + 1150 * u * u
                    L.append(HO["nube_b"].en(vx * u, y, vz * u, 0.17 + 0.34 * u, rz=60 * k, alfa=min(1, (1 - u) * 3), sombra=0))
                    L.append(U["gotita"].en(vx * u * 1.6, y - 60 * u, vz * u - 20, 0.2, rz=vx * 0.2, alfa=min(1, (1 - u) * 4), sombra=0))
            q = ap(t, tAbr + 0.12, d=0.3)
            L.append(letra("¡FUOOO!", 230, ORO).en(-420, -430, -60, 0.62 * q, mira=True, rz=-8 + 4 * math.sin(t * 20), sombra=70, luz=False))
    return L


cuadro_crudo, cuadro = plano(L_, camara, poses)
