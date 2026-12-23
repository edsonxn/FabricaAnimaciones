# -*- coding: utf-8 -*-
"""G · LA FIBRA POR DENTRO (micromundo): popote con bolsita de aire que se llena de gas, crece y suelta una burbuja tras otra."""
from comun import INI, ww
from utiles import *

G = "copa"
T_INI = INI(G, 1) - 0.45
tFib, tHue, tPop, tBol, tMet, tCre, tSue, tOtra, tTre = (ww(G, 1, w) for w in ("fibras", "huecas", "popote", "bolsita", "mete", "crece", "suelta", "otra", "treinta"))
FONDO = np.array([0.93, 0.72, 0.27], np.float32)
RG = np.random.default_rng(8)
LEJOS = [(RG.uniform(-1700, 1700), RG.uniform(0, 1), RG.uniform(500, 1700), RG.uniform(0.6, 1.9), RG.uniform(0, 6)) for _ in range(22)]


def _fase(t):
    """Ciclos de la bolsita acumulados: 1 cada 1,5 s y al llegar «treinta» se dispara."""
    if t < tMet:
        return 0.0
    base = (min(t, tSue) - tMet) / (tSue - tMet)                                # la primera burbuja sale justo en «suelta»
    if t > tSue:
        base += (min(t, tTre - 0.4) - tSue) / max(0.4, (tOtra - tSue))
    if t > tTre - 0.4:
        u = t - tTre + 0.4
        base += u * 1.6 + 1.7 * min(u, 1.2) ** 2 + (4.08 * max(0, u - 1.2))
    return base


def camara(t):
    c = D.camara_claves(t, [(T_INI, (-500, -160, -900), (-60, 0, 0), D.F), (tHue, (-900, -260, -1050), (-150, 0, 0), D.F), (tBol, (-150, -190, -1150), (60, -10, 0), D.F),
                            (tCre, (260, -120, -1000), (220, -30, 0), D.F), (tTre + 0.2, (100, -260, -1500), (190, -200, 0), D.F),
                            (tTre + 3.0, (330, -280, -1560), (220, -210, 0), D.F)], apertura=5.0)
    return D.Camara(c.pos + (9 * math.sin(t), 7 * math.cos(t * 0.8), 0), c.mira, c.lente, apertura=5.0)


def poses(t):
    L = []
    for (x, f, z, s, q) in LEJOS:
        y = 900 - 1900 * ((f + t * 0.07 * (1 + s * 0.3)) % 1)
        L.append(HO["burbuja"].en(x + 20 * math.sin(t + q), y, z, s, alfa=0.55, sombra=0, luz=False))
    e = ap(t, T_INI + 0.05, d=0.6)
    ry = 10 * math.sin(t * 0.6)
    L.append(HO["fibra"].en(-60, 0, 0, 1.05 * e, ry=ry, rz=-4, sombra=0, grosor=50, prof=(0, 0, 40)))
    ph = _fase(t)
    f = ph % 1 if t > tMet else 0.0
    g = math.radians(ry)

    def en_fibra(u, dz=-14):                                                    # punto a lo largo del eje de la fibra
        a = math.radians(-4)
        return -60 + u * math.cos(a) * math.cos(g), u * math.sin(a), u * -math.sin(g) * 1.0 + dz
    v = ap(t, tBol - 0.35)
    if v > 0:
        crece = 0.75 + 0.95 * (e_in(f) if t > tMet else 0)
        x, y, z = en_fibra(120 + 190 * (crece - 0.75))
        L.append(U["bolsita"].en(x, y, z, 1.0 * v * crece, ry=ry, rz=-4, sombra=0, luz=False, prof=(0, 0, 20)))
        P0 = np.array(en_fibra(600))
        if t > tMet and f > 0.72:                                                # asoma por la punta
            q = (f - 0.72) / 0.28
            L.append(HO["burbuja"].en(P0[0] + 26 * q, P0[1] - 6 * q, P0[2], 1.05 * q + 0.1, sombra=0, luz=False, prof=(0, 0, 10)))
        n = int(ph)
        for k in range(max(0, n - 40), n):                                       # las que ya se soltaron suben en hilera
            # instante en que se soltó la burbuja k + 1
            lo, hi = tMet, t
            for _ in range(14):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if _fase(m) < k + 1 else (lo, m)
            w = t - lo
            yy = 60 * w + 330 * w * w if w < 0.6 else 154.8 + 456 * (w - 0.6)
            if yy < 1500:
                L.append(HO["burbuja"].en(P0[0] + 26 + 12 * math.sin(5 * w + k), P0[1] - 6 - yy, P0[2], 1.15 * (1 + 0.25 * min(w, 2)), sombra=0, luz=False))
        for k in range(9):                                                       # el gas disuelto se mete
            u = ((t - tMet) * 0.9 + k / 9) % 1
            if t > tMet - 0.3:
                xa, ya, za = en_fibra(-560 + 0 * k)
                xb, yb, zb = en_fibra(60)
                x0, y0 = -900 + 60 * (k % 3), -300 + 75 * k
                L.append(HO["gas2" if k % 2 else "gas0"].en(lerp(lerp(x0, xa, min(1, u * 2)), xb, max(0, u * 2 - 1)), lerp(lerp(y0, ya, min(1, u * 2)), yb, max(0, u * 2 - 1)),
                                                            za - 8, 0.62 * (1 - 0.35 * u), alfa=min(1, u * 6) * min(1, (1 - u) * 6), sombra=0, prof=(0, 0, 0)))
    q = ap(t, tHue - 0.1, b=tMet - 0.1)
    if q > 0:
        L.append(placa(["HUECA, COMO", "UN POPOTE"], 100, P.CORCHO_O).en(-120, -285, -80, 0.50 * q, mira=True, rz=-3, grosor=12, sombra=60, brilla=0.8))
    q = ap(t, tBol - 0.15, b=tCre)
    if q > 0:
        L.append(placa(["BOLSITA DE AIRE"], 92, AZUL_T).en(120, 250, -80, 0.6 * q, mira=True, rz=2, grosor=12, sombra=60, brilla=0.8))
        L.append(flecha_h(HIELO, 260, 60).en(110, 130, -70, 0.55 * q, rz=-90, sombra=30, brilla=0.6))
    q = ap(t, tTre - 0.15)
    if q > 0:
        L.append(letra("30 POR SEGUNDO", 170, ROJO).en(-190, -430, -100, 0.62 * q * (1 + 0.03 * math.sin(t * 12)), mira=True, rz=-3, sombra=70, luz=False))
        L.append(P.kuri_h("susto").en(-560, 210 + 12 * math.sin(t * 3), -120, 0.72 * q, sombra=60, brilla=0.4))
    return L


def cuadro_crudo(t):
    y = np.linspace(1.06, 0.80, H, dtype=np.float32)[:, None, None]
    im = np.empty((H, W, 3), np.float32)
    im[:] = np.clip(FONDO * y, 0, 1)
    return D.componer(t, poses(t), camara(t), luz=D.Luz(amb=0.92, dif=0.16), im=im)


def cuadro(t):
    return terminar(cuadro_crudo(t), t)
