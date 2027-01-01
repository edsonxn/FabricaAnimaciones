# -*- coding: utf-8 -*-
"""Escena 11, «Dormido sobre el teclado». python toma11.py <a|b|c|d> [alto]. a, b: la cueva (Thralldos corre hacia −x con los ojos cerrados) · c: sale de la cueva y cruza el valle · d: la playa (set/playa.glb; agua en y = AGUA, orilla en x ≈ 9 con z = −7)."""
from escenas import *; import toma8 as T8, toma10 as T10, toma7 as T7; from toma8 import busto
S = Escena_(11, dict(a=(0, 6), b=(6, 14), c=(14, 16), d=(16, 20)), {3: .16, 4: .20, 17: .16, 18: .16}); C, V, D = S.C, S.V, S.D
FU = (45, 45); FI, YA, NOM, ARM = T10.FI, T10.YA, T8.NOM, T8.ARM; PIEL = dict(t="#3f6b1e", s="#8d8a35", m="#a08f35", c="#7fa6c4", o="#2f6fa8"); AGUA = -.674; VR = 7.
BD["alba"] = dict(luzSol=.95, sol=[60, 13, 34], fondo="#b5708a", amb=dict(sol=.9, relleno=1.0, solTinte=.45), cielo=dict(arriba="#4c4a86", horizonte="#ff9d6a", abajo="#8a5a70", nubes=0, nubeColor="#ff9d6a"), nb=NB(.0075, "#b87a92", "#ffb27a"), exp=1.16, luz=dict(clave=dict(color="#ffc49a", int=.95, ang=44), contra=dict(color="#ff9d6a", int=1.6, ang=205)))
BD["alba_p"] = dict(BD["alba"], luzSol=1.25, sol=[-40, 17, -34], amb=dict(sol=1.15, relleno=1.15, solTinte=.6), nb=NB(.011, "#d08f8c", "#ffb27a"), exp=1.06)
BD["alba_v"] = dict(BD["alba"], fondo="#a8705e", cielo=dict(arriba="#80604a", horizonte="#94704e", abajo="#80604a", nubes=0, nubeColor="#94704e"))
SALE = q(C[2] + .10); GOLPE = [q(C[i] + .17) for i in (7, 8, 9)]; ATR = q(C[11] + .20); PISA = [q(C[12] + t) for t in (.10, .25, .40, .55)]; GRANDE = q(C[13] + .12); HUND = [q(C[19] + t) for t in (1.35, 1.75, 2.15, 2.55, 2.95)]
def elenco(T, quien="tsmco", y=False):
    r = T8.elenco(T, quien)
    if "c" in r: r["c"].lleva[0]["base"] = False
    for k in r: r[k].oj["parpado"] = PIEL[k]
    if y: r["y"] = pj(T, "yarrog")
    return r
def menos(P, t0, t1, *k): [P[i].plano(t0, t1, FU) for i in P if i not in k]
def ronca(t0, t1, ab=22, cada=.9): return [[t0 + cada * i / 2, 0, 0, -ab if i % 2 else -4, "s"] for i in range(int((t1 - t0) / cada * 2) + 2)]
def dormido(t0, t1, **h):
    "corre con la cabeza colgando, los brazos sueltos hacia atrás y los ojos cerrados"
    n = int((t1 - t0) / .18) + 2; return {**dict(Head=[[t0 + .18 * i, 16 * (-1) ** i, 0, 14 if i % 2 else 30, "s"] for i in range(n)], Jaw=ronca(t0, t1), ojos=(1.2, .8, 0, 0, 1), mR=[[t0 + .18 * i, -.55, 1.15 + .22 * (i % 2), .55, 1, "s"] for i in range(n)], mL=[[t0 + .18 * i, -.55, 1.37 - .22 * (i % 2), -.55, 1, "s"] for i in range(n)], vuelco=(0, -10)), **h}
def va(P, k, t0, t1, x, z, v=VR, giro=180, desde=0, **h): return T7.anda(P[k], t0, t1, x, z, giro, v, desde, "Run", **h)
def fe(k, i, t0): return dict(ojos=(1.15, .65, 0, .05), vuelco=(0, -9), mR=[[t0, .3, 2.7 if k == "o" else 2.3, .62, 1]] if k != "c" else None, Jaw=(0, 0, -14 if k != "c" else 0))
def flota(T, t0, h, x0, z, v):
    "los pies siguen el fondo hasta que el agua les llega al pecho; de ahí corren a esa altura y al final se hunden"
    L = []
    for i in range(41):
        u = t0 + (h - t0) * i / 40; f = float(T.a(x0 - v * (u - t0), z)); k = max(0., min(1., (u - h + .32) / .32)); L.append([u, max(f, AGUA - 1.05 - .15 * (i % 4 > 1)) - f - 1.9 * k * k, "l"])
    return L
def a(T, _):
    P = elenco(T); t, s, m, c, o = (P[k] for k in "tsmco"); Y = float(T.a(*YA)); x, z = FI["t"]
    # 0 · 5:30, los cinco cabecean
    t0, t1 = C[0], C[1]
    for i, k in enumerate("tsmco"):
        b = t0 + .10 + .13 * i; P[k].plano(t0, t1, FI[k], 180, clip=[(t0, "Stand", dict(desde=.55 * i, vel=.6))], vuelco=[[t0, 0, 0], [b + .35, 8 * (-1) ** i, -15, "i"], [b + .43, 0, 2, "o"]] if k != "t" else [[t0, 0, 0], [t1, 5, -10, "i"]], Head=[[t0, 0, 0, -4], [b + .35, 12 * (-1) ** i, 0, -44, "i"], [b + .43, 0, 0, 6, "o"], [t1, 0, 0, -6, "s"]] if k != "t" else [[t0, 0, 0, -4], [t1, 14, 0, -32, "i"]], ojos=[[t0, 1.1, .7, 0, -.1, .55], [b + .33, 1.1, .7, 0, -.2, 1], [b + .42, 1.2, .55, 0, 0, .15, "o"], [t1, 1.1, .7, 0, 0, .6, "s"]] if k != "t" else [[t0, 1.1, .7, 0, -.1, .55], [t0 + .7, 1.1, .7, 0, -.2, 1]])
    mueve(T, t0, [(t0, (-7.6, Y + 1.9, 1.4), (-2.2, Y + 1.5, 1.35), 54), (t1, (-7.2, Y + 1.9, 1.4), (-2.2, Y + 1.5, 1.35), 54, "l")])
    # 1 · la cara contra las teclas: «gggggggggggg»
    t0, t1 = C[1], C[2]; menos(P, t0, t1, "t"); t.plano(t0, t1, (x, z), 180, clip=[(t0, "Stand", dict(vel=.5))], vuelco=[[t0, 4, -10], [t0 + .55, 6, -14, "s"], [t1, 4, -10, "s"]], Head=[[t0, 24, 0, 16], [t0 + .55, 28, 0, 10, "s"], [t1, 24, 0, 18, "s"]], Jaw=ronca(t0, t1, 24, 1.1), ojos=(1.2, .8, 0, 0, 1), mR=[[t0, .25, .8, .5, 1]], mL=[[t0, .25, .8, -.5, 1]]); mueve(T, t0, [(t0, (x - 3.1, Y + 1.05, z - .5), (x - .35, Y + 1.62, z), 46), (t1, (x - 2.6, Y + 1.05, z - .4), (x - .4, Y + 1.72, z), 46, "s")])
    # 2 · sale disparado
    t0, t1 = C[2], C[3]; h = SALE; va(P, "t", t0, t1, x + (h - t0) * 9, z, 9., **dormido(t0, t1)); T.polvo(*[dict(t=h + .05 * i, x=x - .45 * i, y=Y + .15, z=z, n=9, r=.5, dur=.6, abre=1.2, sube=.5, s=i, color=T8.ROJ) for i in range(8)])
    for i, k in enumerate("smco"): P[k].plano(t0, t1, FI[k], 180, clip=[(t0, "Stand", dict(desde=.5 * i, vel=.8))], vuelco=[[h + .02, 0, 0], [h + .14 + .03 * i, 0, 12, "o"], [t1, 0, 0, "s"]], Head=[[t0, 0, 0, -10], [h + .1, 0, 0, -10], [h + .22 + .03 * i, 0, 0, 4, "o"]], ojos=[[t0, 1.1, .7, 0, 0, .6], [h + .08, 1.1, .7, 0, 0, .6], [h + .18 + .03 * i, 1.35, .45, 0, 0, 0, "o"]])
    mueve(T, t0, [(t0, (-6.3, Y + 1.5, -4.0), (-3.0, Y + 1.35, 1.6), 56), (h, (-6.3, Y + 1.5, -4.0), (-3.0, Y + 1.35, 1.6), 56, "l"), (t1, (-6.5, Y + 1.5, -4.2), (-4.6, Y + 1.35, 1.6), 60, "s")])
    # 3 · «¿Qué dijo?»
    t0, t1 = C[3], C[4]; v = V[3]; menos(P, t0, t1, "s", "o"); s.plano(t0, t1, FI["s"], 180, clip=[(t0, "Stand", dict(vel=.7))], mR=[[t0, .35, 1.0, .5, 1]], mL=[[t0, .3, 1.0, -.5, 1], [v + .1, .3, 1.0, -.5, 1], [v + .3, .50, 1.25, -.72, 1, "o"]], Jaw=S.habla(t0, 3, a=13), Head=[[t0, 0, 0, 4], [v + .1, 0, 0, 4], [v + .3, -16, 16, 4, "o"]], ojos=(1.25, .5, 0, 0)); o.plano(t0, t1, (FI["s"][0] + 1.7, FI["s"][1] + 1.3), 180, clip=[(t0, "Stand", {})], ojos=(1.15, .6, 0, 0), Head=(0, 0, -4)); busto(T, t0, t1, FI["s"], 1.62, 2.5, -.5)
    # 4 · «Creo que es la estrategia.»
    t0, t1 = C[4], C[5]; v = V[4]; menos(P, t0, t1, "m", "c"); m.plano(t0, t1, FI["m"], 180, clip=[(t0, "Stand", dict(vel=.5))], mR=[[t0, .35, 1.0, .55, 1]], mL=[[t0, .3, 1.0, -.6, 1], [v, .3, 1.0, -.6, 1], [v + .25, .34, 1.50, -.62, 1, "o"], [v + 1.0, .32, 1.44, -.60, 1, "s"], [v + 1.35, .3, 1.0, -.6, 1, "s"]], Jaw=S.habla(t0, 4, a=11), Head=[[t0, 0, 0, 0], [v + .9, 0, 0, 0], [v + 1.1, 0, 0, -10, "s"], [v + 1.35, 0, 0, 2, "s"]], ojos=(1.15, .6, 0, 0, .35)); c.plano(t0, t1, (FI["m"][0] + 1.5, FI["m"][1] - 1.5), 180, clip=[(t0, "Stand", {})], ojos=(1.1, .6, 0, 0), Head=[[t0, 0, 0, 0], [v + 1.1, 0, 0, 0], [v + 1.3, 0, 0, -9, "s"], [t1, 0, 0, 0, "s"]]); busto(T, t0, t1, FI["m"], 1.70, 2.1, .3, 40)
    # 5 · los cuatro detrás, con fe
    t0, t1 = C[5], C[6]; t.plano(t0, t1, FU); L = [("m", -1.4, 2.5), ("s", -.2, .3), ("c", 1.4, 3.1), ("o", 2.2, 1.2)]
    for i, (k, x_, z_) in enumerate(L): va(P, k, t0, t1, x_, z_, desde=.17 * i, **fe(k, i, t0))
    corren(T, t0, t1, [(x_, z_) for _, x_, z_ in L], VR); mueve(T, t0, [(t0, (-8.2, Y + .9, -.6), (-1.5, Y + 1.5, 1.7), 56), (t1, (-10.6, Y + .8, -.4), (-5.0, Y + 1.55, 1.7), 56, "l")])
def b(T, _):
    P = elenco(T, y=True); t, s, m, c, o, y = (P[k] for k in "tsmcoy"); I = [normal(T, T.actor(f"d{i}", gltf=OC + "diablillo.glb", esc=.72, borde=["#ff9a6a", .5], sombra=[.42, .5], ojos=dict(p=[.225, 1.85, .085], r=.047, brillo=.35, color="#ffe14a"))) for i in range(3)]; Y = float(T.a(*YA)); x, z = YA
    nada = lambda t0, t1, *k: ([d.plano(t0, t1, FU) for i, d in enumerate(I) if i not in k])
    # 6 · ronca y corre
    t0, t1 = C[6], C[7]; menos(P, t0, t1, "t"); nada(t0, t1); x0, x1 = 3.4, 3.4 - VR * (t1 - t0); va(P, "t", t0, t1, x0, z, **dormido(t0, t1)); corren(T, t0, t1, [(x0, z)], VR); ya, yb = float(T.a(x0, z)), float(T.a(x1, z)); mueve(T, t0, [(t0, (x0 - 3.2, ya + 1.0, z - .9), (x0, ya + 1.4, z), 44), (t1, (x1 - 2.7, yb + 1.0, z - .7), (x1, yb + 1.45, z), 44, "l")])
    # 7, 8, 9 · tres diablillos
    for n, (xi, g, cam, mira, ap, vu) in enumerate(((-9.0, 0, (-.6, 1.3, -4.0), (-.4, 1.1, 0), 50, (-3.2, 2.2, 1.7)), (-12.0, 0, (-5.6, .8, -1.2), (0, 1.2, 0), 50, (-3.4, -1.6, 2.4)), (-14.5, 180, (1.4, 3.3, 3.6), (-.6, .8, 0), 52, (-3.2, -2.4, 2.0)))):
        t0, t1 = C[7 + n], C[8 + n]; h = GOLPE[n]; menos(P, t0, t1, "t"); nada(t0, t1, n); yi = float(T.a(xi, z)); va(P, "t", t0, t1, xi + .7 + VR * (h - t0), z, desde=.2 * n, **dormido(t0, t1)); d = I[n]; px = lambda u: xi + (.5 if n == 2 else 0) * (1 - u) * 1.0
        d.plano(t0, t1, [[t0, px(0), z], [h, px(1), z, "l"], [t1, xi + vu[0], z + vu[1], "o"]], [[t0, g], [h, g], [t1, g + 500, "l"]], clip=[(t0, ("Stand", "AttackUnarmed", "Run")[n], dict(vel=1.6))], alza=[[h, 0], [h + .13, vu[2], "o"], [t1, vu[2] * .7, "i"]], vuelco=[[h, 0, 0], [t1, 90 * (-1) ** n, 120, "l"]], ojos=[[t0, 1.2, .5, 0, 0], [h, 1.2, .5, 0, 0], [h + .04, 1.45, .3, 0, 0, "o"]])
        T.polvo(dict(t=h, x=xi, y=yi + .9, z=z, n=14, r=.5, dur=.3, abre=1.9, sube=.3, color="#ffb27a")); fija(T, t0, (xi + cam[0], yi + cam[1], z + cam[2]), (xi + mira[0], yi + mira[1], z + mira[2]), ap)
    # 10 · Yarrog apenas aparece
    t0, t1 = C[10], C[11]; menos(P, t0, t1, "y"); nada(t0, t1); T.polvo(dict(t=t0, x=x, y=Y + .7, z=z, n=18, r=.6, dur=.5, abre=1.4, sube=.6, color="#5dbf62")); T10.verde(T, y, [[t0, .3], [t0 + .35, 1.2, "o"], [t1, .9], [t1 + .01, 0]], 3.0); y.plano(t0, t1, YA, 0, clip=[(t0, "Stand", {})], aplasta=[[t0, .3], [t0 + .14, 1.12, "o"], [t0 + .24, 1]], mR=[[t0, .3, 1.0, .5, 1], [t0 + .45, .2, 2.25, .75, 1, "o"]], mL=[[t0, .3, 1.0, -.5, 1], [t0 + .45, .2, 2.25, -.75, 1, "o"]], Jaw=[[t0, 0, 0, 0], [t0 + .4, 0, 0, -20, "o"]], Head=(0, 0, 6), ojos=[[t0, 1.2, .5, 0, 0], [t0 + .58, 1.2, .5, 0, 0], [t0 + .66, 1.45, .3, 0, 0, "o"]]); mueve(T, t0, [(t0, (x + 3.6, Y + .9, z - 1.0), (x, Y + 1.5, z), 46), (t1, (x + 2.6, Y + 1.0, z - .7), (x, Y + 1.7, z), 46, "s")])
    # 11 · atropellado
    t0, t1 = C[11], C[12]; h = ATR; menos(P, t0, t1, "y", "t"); nada(t0, t1); va(P, "t", t0, t1, x + .8 + VR * (h - t0), z, alza=[[t0, 0], [h, 0], [h + .13, .55, "o"], [t1, .1, "i"]], **dormido(t0, t1)); y.plano(t0, t1, [[t0, x, z], [h, x, z], [t1, x - .7, z, "o"]], 0, clip=[(t0, "Stand", {})], mR=[[t0, .2, 2.25, .75, 1]], mL=[[t0, .2, 2.25, -.75, 1]], vuelco=[[h, 0, 0], [h + .2, 0, 84, "i"]], alza=[[h, 0], [h + .2, .18, "l"]], ojos=(1.45, .3, 0, 0), Jaw=(0, 0, -22)); T.polvo(dict(t=h, x=x + .3, y=Y + 1.4, z=z, n=18, r=.6, dur=.35, abre=2.2, sube=.3, color="#ffe28a"), dict(t=h + .2, x=x - 1.2, y=Y + .15, z=z, n=16, r=1.0, dur=.6, abre=1.6, sube=.4, color=T8.ROJ)); T10.destello(T, (h, x + .3, Y + 1.5, z - .3, 2.0, "#fff3c4")); fija(T, t0, (x - .2, Y + 1.6, z - 5.0), (x - .3, Y + 1.25, z), 50)
    # 12 · los cuatro le pasan por encima
    t0, t1 = C[12], C[13]; menos(P, t0, t1, "y", "s", "m", "c", "o"); nada(t0, t1); yx = x - .9; tirado = dict(clip=[(t0, "Death", dict(k=[[t0, 9.]]))])
    y.plano(t0, t1, (yx, z), 90, aplasta=[[t0, 1]] + [r for h in PISA for r in ([h - .02, 1], [h + .03, .45, "o"], [h + .09, .5], [h + .16, 1, "s"])], ojos=(1.45, .3, 0, .2), **tirado)
    for i, k in enumerate("msco"):
        h = PISA[i]; va(P, k, t0, t1, yx + VR * (h - t0), z + (.5, -.5, .4, -.3)[i], desde=.17 * i, alza=[[t0, 0], [h - .15, 0], [h - .06, .46, "o"], [h, .30, "i"], [h + .09, .30], [h + .16, .46, "o"], [h + .28, 0, "i"]], **fe(k, i, t0))
    T.polvo(*[dict(t=h, x=yx, y=Y + .5, z=z, n=9, r=.5, dur=.3, abre=1.5, sube=.4, s=i, color="#ffd9a8") for i, h in enumerate(PISA)]); fija(T, t0, (yx - 3.6, Y + 1.25, z - 4.2), (yx + .3, Y + 1.05, z), 58)
    # 13 · 1/1
    t0, t1 = C[13], C[14]; g = GRANDE; menos(P, t0, t1, "y", "s", "m", "c", "o"); nada(t0, t1); y.plano(t0, t1, (yx, z), 90, ojos=[[t0, 1.3, .3, 0, .2], [t0 + 1.2, 1.3, .3, 0, .2], [t0 + 1.45, 1.3, .3, 0, .2, 0]], **tirado)
    for i, k in enumerate("msco"): va(P, k, t0, t1, yx - 2.4 + 1.1 * i * .8, z + (.7, -.8, 1.5, -.1)[i], v=5.5, desde=.17 * i, **fe(k, i, t0))
    T.fx("resplandor", x=yx, y=Y + 2.2, z=z, int=[[t0, 0], [g, 7, "o"], [t1 - .05, 3.5], [t1, 0]], color="#ffd76a", dist=9); T.fx("haces", lista=[dict(x=yx + .5, y=Y - .1, z=z + e, ancho=1.0, largo=8, inc=i, op=.5, a=e) for e, i in ((-.9, 10), (0, 0), (.9, -10))], color="#ffe08a", ve=[[g, t1]]); T10.destello(T, *[(g + .16 * i, yx - 1.5 - .5 * (i % 3), Y + 1.6 + .5 * ((i * 2) % 4), z + 1.9 * (-1) ** i * (.5 + .25 * (i % 3)), .8, ("#ffd76a", "#8affc0", "#ff9ad0")[i % 3]) for i in range(9)]); T.polvo(*[dict(t=g + .22 * i, x=yx - 1.5, y=Y + 2.6 + .3 * (i % 2), z=z + 1.7 * (-1) ** i, n=22, r=.15, dur=.8, abre=2.6, sube=-.2, s=i, color=("#ffd76a", "#8affc0", "#ff9ad0")[i % 3]) for i in range(6)])
    mueve(T, t0, [(t0, (yx + 3.0, Y + 1.0, z - .4), (yx - 2, Y + 1.35, z), 56), (t1, (yx + 3.5, Y + 1.25, z - .5), (yx - 2, Y + 1.4, z), 56, "s")])
def c(T, _):
    P = elenco(T); CU = T7.CU_; t0, t1 = C[14], C[15]; T7.cueva(T, C[14], C[16]); xs, zs = CU[0] + 1.0, CU[1] - .2; ORD = [("t", 3.2, 0), ("m", .6, .5), ("s", -.6, -.6), ("c", -1.9, .3), ("o", -3.0, -.3)]
    # 14 · sale de la cueva sin detenerse
    ZI = CU[1] + 2.0
    for i, (k, d, dz) in enumerate(ORD): va(P, k, t0, t1, CU[0] + .1 + .35 * dz, ZI + 1.05 * (3.2 - d), giro=90, desde=.17 * i, **(dormido(t0, t1) if k == "t" else fe(k, i, t0)))
    T.polvo(*[dict(t=t0 + .13 * j, x=CU[0] + .1, y=float(T.a(CU[0], ZI - VR * .13 * j)) + .1, z=ZI - VR * .13 * j, n=8, r=.4, dur=.5, abre=1.0, sube=.5, s=j) for j in range(7)]); Y = float(T.a(CU[0], CU[1] - 5)); mueve(T, t0, [(t0, (CU[0] - 1.6, Y + 1.0, CU[1] - 7.6), (CU[0] + .2, Y + 1.7, CU[1]), 50), (t1, (CU[0] - 1.9, Y + 1.0, CU[1] - 8.6), (CU[0] + .1, Y + 1.5, CU[1] - 2), 50, "l")])
    # 15 · desierto, de lado
    t0, t1 = C[15], C[16]; X = -28.0; z = 5.4
    for i, (k, d, dz) in enumerate(ORD): va(P, k, t0, t1, X + 1.35 * d, z + dz, giro=0, desde=.17 * i, **(dormido(t0, t1) if k == "t" else fe(k, i, t0)))
    corren(T, t0, t1, [(X + 1.35 * d, z + dz) for _, d, dz in ORD], VR, 1); Y = float(T.a(X, z)); mueve(T, t0, [(t0, (X + 1.5, Y + .8, z - 8.0), (X + 1.5, Y + 1.9, z), 58), (t1, (X + 5.0, Y + .8, z - 8.0), (X + 5.0, Y + 1.9, z), 58, "l")])
def d(T, _):
    P = elenco(T); T.capa("llano", yg=AGUA, color="#a9dbe0", brillo=.72, ondas=11); ZP = -7.0; ORD = [("t", 0, 0), ("m", 2.6, .7), ("s", 4.0, -.7), ("c", 5.6, .4), ("o", 7.0, -.4)]
    # 16 · la playa, desde atrás
    t0, t1 = C[16], C[17]; X = 21.0
    for i, (k, d_, dz) in enumerate(ORD): va(P, k, t0, t1, X + d_, ZP + dz, desde=.17 * i, **(dormido(t0, t1) if k == "t" else fe(k, i, t0)))
    corren(T, t0, t1, [(X + d_, ZP + dz) for _, d_, dz in ORD], VR); mueve(T, t0, [(t0, (31.0, 13.5, ZP - 2.2), (14, 1.2, ZP), 54), (t1, (28.0, 12.0, ZP - 2.0), (10, .2, ZP), 54, "l")])
    # 17, 18 · «¿A dónde vamos?» · «Él sabe.»
    for n, k, X, dz, al in ((17, "o", 21.0, -.7, 2.05), (18, "s", 14.0, .7, 1.62)):
        t0, t1 = C[n], C[n + 1]; v = V[n]; o_ = "c" if k == "o" else "m"; menos(P, t0, t1, k, o_); va(P, k, t0, t1, X, ZP, 5.2, **dict(Jaw=S.habla(t0, n, a=13), vuelco=(0, -5), ojos=[[t0, 1.2, .5, 0, 0], [v + .7, 1.2, .5, 0, 0], [v + .85, 1.2, .5, .5 if k == "o" else 0, 0, "o"]] if k == "o" else (1.2, .75, 0, .25), Head=[[t0, 0, 0, 10], [v + .1, 0, 0, 10], [v + .35, 0, -44, 12, "o"]] if k == "o" else [[t0, 0, 0, 2], [v + .2, 0, -22, 14, "s"]])); va(P, o_, t0, t1, X + (4.6 if k == "o" else 2.3), ZP - (1.1 if k == "o" else 2.3), 5.2, desde=.3, ojos=(1.1, .6, 0, 0)); N = 8; K = []
        for j in range(N + 1): u = j / N; xj = X - 5.2 * (t1 - t0) * u; yj = float(np.mean([T.a(xj + e, ZP) for e in (-1, 0, 1)])); K.append((t0 + (t1 - t0) * u, *(((xj - 3.0 + .3 * u, yj + al + .55, ZP - 1.5), (xj, yj + al - .42, ZP), 44) if k == "o" else ((xj - 2.5 + .3 * u, yj + al + .70, ZP + 1.9), (xj + .3, yj + al - .14, ZP - .35), 42)), "l"))   # el 18 desde el otro lado: con la misma cámara parecía que uno se convertía en el otro
        mueve(T, t0, K)
    # 19 · al mar, uno por uno
    t0, t1 = C[19], C[20]; VX = 5.4; XH = -5.0
    for i, k in enumerate("tmsco"):
        h = HUND[i]; x0 = XH + VX * (h - t0); z = ZP + (0, .6, -.6, .4, -.3)[i]; e = dormido(t0, t1) if k == "t" else {**fe(k, i, t0), "Jaw": (0, 0, 0)}; e.pop("vuelco", None)
        if k == "o": e["mR"] = [[t0, .3, 1.2, .6, 1], [h - .6, .3, 1.2, .6, 1], [h - .3, .1, 2.9, .4, 1, "o"]]; e["Head"] = [[t0, 0, 0, 2], [h - .9, 0, 0, 2], [h - .65, 0, -30, 6, "o"]]
        va(P, k, t0, t1, x0, z, VX, desde=.17 * i, vuelco=(0, 0), alza=flota(T, t0, h, x0, z, VX), **({"l1": [(t0, h)]} if k == "t" else {}), **e); xo = 8.6; to = t0 + (x0 - xo) / VX
        T.polvo(*[dict(t=u, x=x0 - VX * (u - t0) - .4, y=AGUA + .15, z=z, n=16, r=.14, dur=.42, abre=.95, sube=.75, s=j + 9 * i, color="#bfe6f5") for j, u in enumerate([t0 + .13 * n_ for n_ in range(26)]) if max(t0, to) <= u < h], dict(t=h - .05, x=XH, y=AGUA + .1, z=z, n=46, r=.17, dur=.62, abre=1.25, sube=1.25, s=90 + i, color="#d8f2fb"))
    h = HUND[0]; cosa(T, "gorro", [[h, XH, AGUA - .35, ZP], [h + .25, XH - .1, AGUA + .12, ZP, "o"]] + [[h + .25 + .4 * n_, XH - .1 - .12 * n_, AGUA + (.02 if n_ % 2 else .12), ZP + .05 * n_, "s"] for n_ in range(1, 7)], (h, t1), 1.9, [[h, 0, 0, 0], [h + .8, 7, 40, 6, "s"], [h + 1.6, -6, 80, -5, "s"], [h + 2.4, 6, 120, 6, "s"]], u=OC)
    mueve(T, t0, [(t0, (4.6, 1.7, ZP - 6.2), (.2, .1, ZP + .3), 50), (t0 + 2.4, (-.9, .75, ZP - 4.2), (-5.0, -.2, ZP + .1), 46, "s"), (t1, (-1.6, .55, ZP - 3.6), (-5.4, -.35, ZP + .1), 42, "l")])
if __name__ == "__main__":
    SALTA[:] = [("yarrog", C[10] + .58, C[12])]          # los únicos ojos saltones de la escena (Edson, 31-dic)
    for x in (AV[0] if AV else "abcd"): S.hace(globals()[x], x, dict(c="valle", d="playa").get(x, "cueva"), None, luz=dict(c="alba_v", d="alba_p").get(x))
