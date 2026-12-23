# -*- coding: utf-8 -*-
"""C · BODEGA, siglo XIX: las botellas revientan solas y el bodeguero entra con careta de alambre."""
from comun import INI, ww
from utiles import *

G = "dentro"
T_INI = INI(G, 4) - 0.45
tSig, tRev, tSol, tBod, tTra, tCar = ww(G, 4, "siglo"), ww(G, 4, "reventaban"), ww(G, 4, "solas"), ww(G, 4, "bodega"), ww(G, 4, "trabajadores"), ww(G, 4, "careta")
L_ = A.Bodega(piso=Y0)
obrero = gente("bodega", "c_bod", lambda t: dict(careta=t > tCar - 0.15, gorro=False, cara="susto" if t < tCar else "normal", boca="chueca",
                                                 manos=[(730, 470), (1190, 470)] if t < tCar - 0.1 else [(860, 330 if t < tCar + 0.25 else 640), (1060, 330 if t < tCar + 0.25 else 640)]))
BOTS = [(-330, 60, 0.52, tRev), (60, -40, 0.56, tSol + 0.1), (400, 90, 0.52, tBod + 0.25)]


def camara(t):
    s = sum(26 * math.exp(-(t - b[3]) * 6) for b in BOTS if t > b[3])
    return cam(t, [(T_INI, (-420, -420, -1500), (-60, -60, 100), D.F), (tSol, (120, -300, -1300), (0, -60, 0), D.F), (tTra, (260, -230, -1250), (-60, -120, 0), D.F),
                   (tCar + 0.5, (-120, -230, -900), (-110, -190, 0), D.F), (tCar + 2.6, (60, -240, -820), (-100, -200, 0), D.F)], L_, sac=s)


def poses(t):
    L = []
    for k, (x, z, s, tb) in enumerate(BOTS):
        if t < tb:
            L += bot(t, x, z, s, con=2, cara=1, vibra=5 * pr(t, tb - 0.8, tb) ** 2)
            continue
        u = t - tb
        if u < 0.45:
            L.append(U["boomr"].en(x, Y0 - 260, z - 20, 0.3 + 1.5 * e_out(pr(t, tb, tb + 0.35)), rz=40 * u, alfa=1 - pr(t, tb + 0.2, tb + 0.45), sombra=0, luz=False))
        rg = np.random.default_rng(30 + k)
        for j in range(12):
            vx, vy, vz = rg.uniform(-620, 620), rg.uniform(-900, -250), rg.uniform(-560, 420)
            y = Y0 - 240 + vy * u + 1300 * u * u
            cae = y >= Y0 - 8
            uu = u if not cae else (-vy + math.sqrt(vy * vy + 4 * 1300 * 232)) / 2600
            L.append(U[f"trozo{j % 5}"].en(x + vx * uu, min(y, Y0 - 6), z + vz * uu, s * rg.uniform(0.35, 0.7), rx=-80 if cae else 0, rz=rg.uniform(-300, 300) * uu, sombra=0, grosor=5))
        L += nubecitas(t, tb, 6, x, Y0 - 230, z, "b", vel=1.1, s=0.5, abre=300, sube=220, seed=40 + k, alfa=0.8)
    e = e_out(pr(t, tTra - 0.7, tTra + 0.1))
    if e > 0:
        L.append(parado(obrero, lerp(-1150, -110, e), -140, 0.62, ry=4, grosor=16))
    e = ap(t, tSig - 0.15, b=tTra)
    if e > 0:
        L.append(placa(["SIGLO XIX"], 110, TINTA2, rgb("f3e3bd")).en(-470, -400, 0, 0.72 * e, mira=True, rz=-3, grosor=12, sombra=70, brilla=0.6))
    e = ap(t, tCar + 0.2)
    if e > 0:
        L.append(placa(["CARETA", "DE ALAMBRE"], 92, TINTA2, rgb("f3e3bd")).en(195, -280, -120, 0.42 * e, mira=True, rz=3, grosor=12, sombra=70, brilla=0.6))
    return L


cuadro_crudo, cuadro = plano(L_, camara, poses, focos=lambda t: [((b[0], 0, b[1] - 80), (1.0, 0.7, 0.3), 1.6 * math.exp(-(t - b[3]) * 5), 800) for b in BOTS if t > b[3]])
