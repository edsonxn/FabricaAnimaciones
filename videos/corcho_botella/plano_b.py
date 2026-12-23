# -*- coding: utf-8 -*-
"""B · DENTRO: la botella se abre en capas (vista explosionada) y el gas escondido asoma · levaduras que comen azúcar · 7 botellas de gas en una ·
10 kilos contra el corcho y su cárcel de alambre."""
from comun import INI, T0, ww
from utiles import *

G = "dentro"
T_INI = T0(G) + 0.05
tMira, tSid, tCav, tCha, tTran, tGas, tDis, tAzu, tCaf = (ww(G, 0, w) for w in ("mira", "sidra", "cava", "champan", "tranquilo", "gas", "disuelto", "azucar", "cafe"))
tDon, tLev, tAz1, tCom, tSue, tSal, tMuc, tPre, tRef = (ww(G, 1, w) for w in ("de donde", "levaduras", "azucar", "comen", "sueltan", "salida", "muchas", "presion", "refresco"))
tF2, tCin, tSie, tPur, tApr = INI(G, 2), ww(G, 2, "cinco"), ww(G, 2, "siete"), ww(G, 2, "puro"), ww(G, 2, "apretadas")
tF3, tEmp, tDie, tJau, tAdo, tCar = INI(G, 3), ww(G, 3, "empuja"), ww(G, 3, "diez"), ww(G, 3, "jaulita"), ww(G, 3, "adorno"), ww(G, 3, "carcel")
L_ = A.Comedor(piso=Y0)
RG = np.random.default_rng(12)
GASES = [(RG.uniform(-86, 86), RG.uniform(-230, 190), RG.uniform(-14, 30), RG.uniform(0.14, 0.26), RG.uniform(0, 6)) for _ in range(20)]


def camara(t):
    return cam(t, [
        (T_INI, (0, -170, -700), (0, -100, 0), D.F),
        (tMira + 0.7, (640, -330, -1080), (0, -110, 0), D.F),
        (tCha + 0.4, (760, -260, -980), (30, -110, 0), D.F),
        (tGas, (420, -170, -720), (0, -50, 0), D.F),
        (tDis, (260, -190, -900), (130, -30, 0), D.F),
        (tCaf + 0.3, (330, -210, -960), (200, -20, 0), D.F),
        (tDon + 0.5, (30, 60, -440), (0, 60, 0), D.F),
        (tSue, (-40, 50, -400), (0, 40, 0), D.F),
        (tSal, (-120, -200, -640), (0, -260, 0), D.F),
        (tMuc + 0.4, (-60, -200, -1180), (170, -130, 0), D.F),
        (tF2 - 0.2, (120, -180, -1200), (200, -120, 0), D.F),
        (tCin + 0.2, (-260, -330, -1560), (0, -100, 60), D.F),
        (tPur + 0.4, (240, -300, -1640), (0, -80, 60), D.F),
        (tApr + 0.4, (0, -170, -1150), (0, -130, 0), D.F),
        (tEmp, (-170, -330, -640), (0, -330, 0), D.F),
        (tDie + 0.8, (120, -420, -760), (0, -390, 0), D.F),
        (tJau, (240, -400, -640), (0, -360, 0), D.F),
        (tCar + 0.9, (-170, -380, -560), (10, -350, 0), D.F),
    ], L_)


def poses(t):
    L = []
    cap = e_back(pr(t, tMira - 0.1, tMira + 0.8), 1.1) * (1 - suave(pr(t, tDis - 0.6, tDis)))
    dentro = tDon - 0.1 < t < tSal - 0.05
    f2 = tF2 - 0.1 < t < tF3 + 0.1
    aprieta = pr(t, tApr - 0.35, tApr + 0.5)
    vib = 3.0 * en(t, tEmp - 0.2, tJau + 0.2) + 3 * pulso(t, tApr + 0.1, 0.9)
    baja = suave(pr(t, tDie + 0.05, tDie + 0.3)) * (1 - suave(pr(t, tJau - 0.45, tJau - 0.1)))
    jaula = pr(t, tJau - 0.25, tJau + 0.2)
    sube = -26 * en(t, tEmp, tJau + 0.1) + 12 * baja
    con = 2 if t < tF3 - 0.1 or jaula >= 1 else 1
    cara = 1 if tEmp - 0.2 < t < tJau + 0.3 or tApr < t < tF3 else 0
    if t > tCar - 0.1:
        cara = 3
    if dentro:
        L += bot(t, 0, 0, 0.8, con=2, corte=1, cara=cara)
        L += [HO["g_atras"].en(0, Y0, 7, 0.8, sombra=0, prof=(0, 30, 25)), HO["g_liq"].en(0, Y0, 3, 0.8, sombra=0, prof=(0, 30, 15)),
              HO["g_frente"].en(0, Y0, -5, 0.8, sombra=0, prof=(0, 30, -30))]
    else:
        L += bot(t, 0, 0, 0.8, con=con, corte=1, capas=cap, cara=cara, dc=(0, sube, 0), vibra=vib, da=(0, 0, 0))
    if 0 < jaula < 1:
        L.append(HO["alambre"].en(0, Y0 - 775 * 0.8 - 300 * (1 - e_out(jaula)), -14, 0.8, rz=40 * (1 - jaula), sombra=0))
    # nombres
    for k, (tx, txt, c) in enumerate(((tSid, "SIDRA", VERDE), (tCav, "CAVA", ORO_O), (tCha, "CHAMPÁN", ROJO))):
        e = ap(t, tx - 0.1, b=tGas - 0.5)
        if e > 0:
            L.append(placa([txt], 92, c, seed=k + 1).en(-520, -300 + 150 * k, 90 - 130 * k, 0.62 * e, mira=True, rz=-3 + 2 * k, grosor=12, sombra=50, brilla=0.6))
    # gas escondido (en la capa del líquido)
    a = pr(t, tGas - 0.35, tGas + 0.5) * (1 - pr(t, tDon - 0.2, tDon + 0.2))
    if a > 0:
        for k, (x, y, z, s, f) in enumerate(GASES):
            e = e_back(clamp(a * 2.2 - k * 0.055), 1.8)
            if e > 0:
                L.append(HO["gas0" if (t * 0.7 + f) % 3 > 0.4 else "gas2"].en(dentro_de(x, Y0 - y), y + 8 * math.sin(t * 1.7 + f), (z + 50) * cap, s * e, sombra=0, alfa=0.92, prof=(0, 30, 8 + 40 * cap)))
    # azúcar en el café
    e = ap(t, tDis - 0.35, b=tDon + 0.2)
    if e > 0:
        L.append(parado(U["taza"], 420, -90, 0.72 * e, ry=-8, grosor=14))
        for k in range(2):
            c = pr(t, tAzu - 0.45 + 0.22 * k, tAzu + 0.1 + 0.22 * k)
            q = 1 - pr(t, tCaf - 0.15 + 0.1 * k, tCaf + 0.5 + 0.1 * k)
            if 0 < c and q > 0:
                L.append(HO["azucar"].en(400 + 46 * k, lerp(-430, 66, e_in(c)), -86 + (4 if c >= 1 else 0), 0.42 * (0.35 + 0.65 * q), rz=160 * (1 - c) + 20 * k, alfa=q, sombra=0))
        g = pr(t, tCaf, tCaf + 0.4)
        for k in range(5):
            if g > 0:
                L.append(HO["cristal"].en(420 + 24 * (k - 2) * g, 62 + 5 * math.sin(k * 2), -92, 0.13, alfa=(1 - pr(t, tCaf + 0.3, tCaf + 0.9)), sombra=0, luz=False))
    # ¿de dónde sale el gas? (mientras no llegan las levaduras)
    q = ap(t, tDon + 0.05, b=tLev - 0.35)
    if q > 0:
        L.append(letra("¿?", 260, ROJO).en(4, 70, -40, 0.34 * q, mira=True, rz=7 * math.sin(t * 5), sombra=30, luz=False))
        for k in range(7):
            f = (t * 0.45 + k / 7) % 1
            L.append(HO["gas0"].en(-84 + 28 * k + 5 * math.sin(t * 2 + k), 190 - 330 * f, 4, 0.13 * q, alfa=min(1, f * 6) * (1 - f), sombra=0, prof=(0, 30, 6)))
    # levaduras
    if dentro:
        mast = int((t * 5) % 2)
        for k, (x, y, z, s) in enumerate(((-58, 130, 0, 0.40), (52, 140, 10, 0.36), (2, 40, 20, 0.33))):
            e = ap(t, tLev - 0.45 + 0.14 * k)
            cara_ = 2 if t > tSue - 0.05 and (t * 2 + k * 0.7) % 2 < 0.8 else (mast if t > tCom - 0.1 else (1 if t > tAz1 - 0.5 else 0))
            if e > 0:
                L.append(HO[f"lev{cara_}"].en(x + 3 * math.sin(t * 2 + k), y + 5 * math.sin(t * 2.4 + 2 * k), z, s * e * (1 + 0.05 * math.sin(t * 16 + k) * (t > tCom)),
                                              rz=6 * math.sin(t * 1.8 + k), sombra=0, prof=(0, 30, 4 - k)))
        for k in range(6):
            c = (pr(t, tAz1 - 0.6 + 0.12 * k, tSue) * 2.2) % 1 if tAz1 - 0.6 + 0.12 * k < t < tSue else 0
            if c > 0:
                tx, ty = ((-58, 130), (52, 140), (2, 40))[k % 3]
                L.append(HO["azucar"].en(lerp(tx + 34 * (k % 2 * 2 - 1), tx, c), lerp(-150, ty + 2, c), -12, 0.25 * (1 - 0.6 * (c > 0.85)), rz=200 * c + 50 * k, sombra=0, prof=(0, 30, -3)))
        for k in range(9):
            if t > tSue - 0.1:
                f = ((t - tSue + 0.1) * 0.9 + k / 9) % 1
                if t - tSue + 0.1 > (k / 9) * 0.6:
                    x0, y0 = ((-58, 90), (52, 100), (2, 0))[k % 3]
                    yy = y0 - 400 * f
                    L.append(HO["gas2" if k % 2 else "gas0"].en(dentro_de(x0 + 12 * math.sin(6 * f + k), Y0 - yy), yy, 0, 0.17 + 0.05 * f, sombra=0, alfa=min(1, f * 6), prof=(0, 30, -4)))
    # no hay salida: el gas rebota contra el corcho
    a = en(t, tSal - 0.1, tMuc + 0.1, 0.2)
    if a > 0:
        for k in range(6):
            y = -330 + 26 * k + 16 * abs(math.sin(t * 8 + k * 1.3))
            L.append(HO["gas1"].en((k % 2 * 2 - 1) * 9, y, 4, 0.17, sombra=0, alfa=a, prof=(0, 30, -5)))
    # sidra: gas a presión
    e = ap(t, tMuc - 0.1, b=tF2 + 0.15)
    if e > 0:
        L.append(parado(U["tanque"], 440, 10, 0.62 * e, ry=-6, grosor=20))
        m = pr(t, tPre - 0.7, tPre - 0.2)
        if m > 0:
            L.append(U["manguera"].en(220, -332, -10, 1.0, alfa=m * min(1, e), sombra=30))
        for k in range(6):
            f = (t * 1.1 + k / 6) % 1
            if t > tPre - 0.2:
                L.append(HO["gas2"].en(8 * math.sin(k + 5 * f), -330 + 420 * f, 0, 0.2, sombra=0, prof=(0, 30, -5), alfa=min(1, f * 5) * (1 - f) * min(1, e)))
        q = ap(t, tPre - 0.1, b=tF2 + 0.1)
        if q > 0:
            L.append(placa(["SIDRA: GAS", "A PRESIÓN"], 84, VERDE).en(-330, -250, -60, 0.52 * q, mira=True, rz=-3, grosor=12, sombra=60, brilla=0.6))
    # 5 litros = casi 7 botellas
    if f2:
        XS = (-900, -690, -480, -270, 270, 480, 690)
        for k, x in enumerate(XS):
            e = ap(t, tSie - 0.95 + 0.12 * k)
            v = suave(clamp(aprieta * 1.7 - 0.1 * k))
            if e > 0 and v < 1:
                z = 60 + 0.18 * abs(x)
                L.append(U["bot_gas"].en(lerp(x, 0, v), lerp(Y0, -400, v) - 260 * math.sin(math.pi * v), lerp(z, 0, v), 0.5 * e * (1 - 0.85 * v), rz=120 * v * (1 if x < 0 else -1),
                                         piso=Y0 if v == 0 else None, sombra=0, grosor=10))
        e = ap(t, tCin - 0.15, b=tApr + 0.35)
        if e > 0:
            L.append(placa(["5 LITROS DE GAS"], 100, AZUL_T).en(-470, -350, -30, 0.62 * e, rz=-3, grosor=12, mira=True, sombra=60, brilla=0.7))
        e = ap(t, tSie, b=tApr)
        if e > 0:
            L.append(letra("CASI 7", 170, ORO).en(480, -240, -60, 0.8 * e, rz=5, mira=True, sombra=60, luz=False))
    if t > tApr + 0.1:
        for k, (x, y, z, s, f) in enumerate(GASES[:14]):
            if t < tJau + 0.2:
                e = ap(t, tApr + 0.1 + 0.03 * k)
                L.append(HO["gas1"].en(dentro_de(x, Y0 - y) + 2 * math.sin(t * 40 + k), y + 3 * math.sin(t * 33 + f), 0, s * 0.85 * e, sombra=0, prof=(0, 30, 5)))
    # 10 kilos: gases en el cuello + la pesa que cae y rebota sobre el corcho
    if tF3 - 0.1 < t:
        for k in range(8):
            e = ap(t, tEmp - 0.5 + 0.06 * k)
            L.append(HO["gas1"].en((k % 2 * 2 - 1) * 8, -332 + 23 * k - 5 * abs(math.sin(t * 15 + k)), 2, 0.17 * e, sombra=0, prof=(0, 30, 4)))
    c = pr(t, tDie - 0.3, tDie + 0.05)
    s = e_in(pr(t, tJau - 0.45, tJau - 0.1))
    if c > 0 and s < 1:
        reb = 16 * abs(math.sin((t - tDie) * 11)) * math.exp(-max(0, t - tDie) * 4)
        L.append(U["pesa"].en(600 * s, lerp(-1000, Y0 - 868 * 0.8 + sube, e_in(c)) - reb, 0, 0.5, rz=1.5 * math.sin(t * 60) + 60 * s, sombra=0, grosor=20, prof=(0, 30, -40)))
    e = ap(t, tCar - 0.25)
    if e > 0:
        L.append(placa(["LA CÁRCEL", "DEL CORCHO"], 92, ROJO).en(270, -400, 40, 0.5 * e, mira=True, rz=3, grosor=12, sombra=60, brilla=0.6))
    return L


cuadro_crudo, cuadro = plano(L_, camara, poses, focos=lambda t: [((0, 40, -200), (1.0, 0.8, 0.4), 0.35 * en(t, tDon, tSal), 500)])
