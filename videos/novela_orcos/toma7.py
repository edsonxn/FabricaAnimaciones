# -*- coding: utf-8 -*-
"""Escena 7, «Yo conozco el camino». python toma7.py <a|b> [alto]. Noche; la cámara mira al sur (+z). Árbol torcido en AR_, letrero en LE, cueva en CU_ (la flecha del letrero la señala)."""
from escenas import *; import toma4; from piso_cueva import piso; import numpy as np
S = Escena_(7, dict(a=(0, 8), b=(8, 13)), {1: .10, 2: .42, 3: .25, 8: .85, 9: .45, 11: .30})
C, V, D = S.C, S.V, S.D; AX = -20.0; AR_ = (AX, 8.2); LE = (AX - .2, 2.3); CU_ = (-37.0, 9.0); FO = (-35.2, 10.4); TM = (FO[0] - .1, FO[1] + 1.45); ME = (FO[0] - 3.7, FO[1] + .2); FU = (-20, -20); Z0 = 1.4
BAJA = q(V[2] + .10); CLAVA = q(C[7] + .02); LLEGAN = q(C[7] + .62); BARRE = q(C[10] + .06); OTEA = q(C[9] + .08); VP = 2.5; PASOS = []
BD["noche7"] = dict(BD["valle_noche"], luzSol=1.5, amb=dict(sol=1.25, relleno=1.5, solTinte=0), exp=1.4, luz=dict(clave=dict(color="#c4d4ff", int=1.15, ang=44), contra=dict(color="#8fb0ff", int=1.9, ang=205)))   # se tiene que ver en un celular
AZUL_, NOC = "#9fc0ff", "#58545f"
def elenco(T, quien="stmco"):
    r = {}
    if "s" in quien: r["s"] = pj(T, "sabio", arma="baston")
    if "t" in quien: r["t"] = pj(T, "thral"); r["t"].lleva.append(dict(gltf=OC + "gorro.glb", hueso="Head", esc=1.22, pos=[.17, 2.36, 0], rot=[0, 0, 0], base=True))
    if "m" in quien: r["m"] = pj(T, "mio", arma="hacha")
    if "c" in quien: r["c"] = pj(T, "curita")
    if "o" in quien: r["o"] = to = pj(T, "tomas"); to.lleva.append(dict(gltf=OS + "hoja.glb", hueso="HandL", esc=1, en=[0, -.02, 0], centro=[.02, .10, .20], base=False)); to.bf[0] = (0, 0, 0)
    return r
def anda(a, t0, t1, x, z, giro=180, v=VP, desde=0, clip="Walk", ex=0, ez=0, **h):
    "camina derecho hacia donde mira; v en yardas por segundo"
    g = math.radians(giro); dx, dz = math.cos(g) * v, -math.sin(g) * v; N = 9; a.plano(t0, t1, [[t0 + (t1 - t0) * i / N, x + dx * (t1 - t0) * i / N, z + dz * (t1 - t0) * i / N, "l"] for i in range(N + 1)], giro, clip=[(t0, clip, dict(vel=v / 2.5 if clip == "Walk" else v / 7, desde=desde))], **h); return x + dx * (t1 - t0), z + dz * (t1 - t0)
def hoja(T, t0, t1, K, giro): cosa(T, "hoja", K, (t0, t1), 1, [[t0, 0, giro, 0]])
LEE = dict(mL=lambda t: [[t, .72, 1.24, -.30, 1]], mR=lambda t: [[t, .60, 1.50, .06, 1]])
def arbol(T, t0, t1): cosa(T, "arbol2", [[t0, AR_[0], T.a(*AR_) - .05, AR_[1]]], (t0, t1), 1, [[t0, 0, 0, 0]])
def letrero(T, t0, t1): cosa(T, "aviso", [[t0, LE[0], T.a(*LE), LE[1]]], (t0, t1), 1.1, [[t0, 0, 176, -5]]); T.fx("resplandor", x=LE[0] - .3, y=T.a(*LE) + 1.7, z=LE[1] - 1.3, int=[[t0 - .03, 0], [t0, 5], [t1 - .03, 5], [t1, 0]], color="#e6ecff", dist=3.2)   # la luna le pega al letrero: se lee
def cueva(T, t0, t1):
    "de aquí en adelante T.a es el piso de roca donde lo hay"
    ve = (max(0, t0 - .022), t1 - .022); y0 = T.a(*CU_) + .06; tierra = T.a; roca = piso("boca", (CU_[0], y0, CU_[1]), 180); T.a = lambda x, z: np.maximum(tierra(x, z), roca(float(x), float(z), 1.2) or -9); y = T.a(*FO); cosa(T, "boca", [[t0, CU_[0], y0, CU_[1]]], ve, 1, [[t0, 0, 180, 0]]);
    cosa(T, "mesa", [[t0, ME[0], T.a(*ME) + .08, ME[1]]], ve, .95, [[t0, 0, 90, 0]], u=OC); yt = T.a(*ME) + .08 + .71 * .95
    for n, dx, dz, e, g in (("platon", -.55, .05, .42, 20), ("platon", .55, -.1, .42, 70), ("tarro", -.95, -.45, 1.0, 0), ("tarro", .0, -.55, 1.0, 40), ("tarro", .70, -.45, 1.0, 90), ("pez", .0, .12, 1.25, 60)): cosa(T, n, [[t0, ME[0] + dx, yt, ME[1] + dz]], ve, e, [[t0, 0, g, 0]], u=OC)
    cosa(T, "fogon", [[t0, FO[0], y - .03, FO[1]]], ve, .55, [[t0, 0, 30, 0]], u=OC)
def luna(T, t0, t1, x, z): T.fx("haces", lista=[dict(x=x + d, y=T.a(x, z) - .3, z=z + e, ancho=2.4, largo=15, inc=20, op=.12, a=d) for d, e in ((-5, 3), (0, 4), (4.5, 3.4))], color=AZUL_, ve=[[t0, t1]])
def grupo(T, P, t0, t1, x0, orden, z=Z0, paso=1.75, v=VP, giro=180, **K):
    "en fila; el primero en x0"
    for i, k in enumerate(orden):
        h = {n: (f(k, i) if callable(f) else f) for n, f in K.items()}; h = {n: v_ for n, v_ in h.items() if v_ is not None}; h.setdefault("ojos", (1, .85, -.1, 0)); anda(P[k], t0, t1, x0 + paso * i, z + .35 * math.sin(i * 2.1), giro, v, desde=.37 * i, **h)
    for k in P:
        if k not in orden: P[k].plano(t0, t1, FU)
def a(T, _):
    P = elenco(T); s, th, m, cu, to = (P[k] for k in "stmco"); y = T.a(-10, Z0); [arbol(T, C[i], C[j]) for i, j in ((0, 1), (4, 8))]
    # 0 · los cinco caminan de noche
    t0, t1 = C[0], C[1]; x0 = -13.0; grupo(T, P, t0, t1, x0, "smcto", mR=lambda k, i: [[t0, .55, 1.25, .5, 1]] if k == "s" else LEE["mR"](t0) if k == "o" else None, mL=lambda k, i: LEE["mL"](t0) if k == "o" else None, l0=lambda k, i: None if k == "c" else True, Head=lambda k, i: (0, 0, -16) if k == "o" else (0, 8, 2)); luna(T, t0, t1, -12, 5)
    mueve(T, t0, [(t0, (-6.5, 4.4, -8.6), (-10.6, 1.3, 2), 50), (t1, (-9.6, 3.6, -7.6), (-13.0, 1.4, 2), 50, "l")])
    # 1 · Tomasgarcia, hoja en mano
    t0, t1 = C[1], C[2]; x0 = -9.0; d = VP * .8 * (t1 - t0); v = V[1]; n = int((t1 - t0) / .4) + 1
    anda(to, t0, t1, x0, Z0, 172, VP * .8, l0=True, mL=LEE["mL"](t0), mR=[[t0, .70, 1.22, .14, 1]], Head=[[t0, 0, 0, -15], [v + D[1] - .25, 0, 0, -13], [v + D[1], 0, -8, 3, "s"]], Jaw=S.habla(t0, 1, a=14), ojos=[[t0, 1.1, .8, 0, -.35], [v + D[1] - .25, 1.1, .8, 0, -.35], [v + D[1], 1.2, .8, -.3, 0]])
    pass
    anda(cu, t0, t1, x0 + 2.0, Z0 + .9, 180, VP * .8, Head=(0, 6, 0)); anda(m, t0, t1, x0 + 3.4, Z0 - .2, 180, VP * .8, desde=.5); [P[k].plano(t0, t1, FU) for k in "st"]; luna(T, t0, t1, x0 - 2, 6)
    mueve(T, t0, [(t0, (x0 - 2.9, 1.85, Z0 - 1.9), (x0 - .15, 1.62, Z0), 42), (t1, (x0 - 2.7 - d, 1.85, Z0 - 2.2), (x0 - .15 - d, 1.66, Z0 - .25), 42, "l")])
    # 2 · Viejosabio le baja la hoja
    t0, t1 = C[2], C[3]; x0 = -13.0; b = BAJA; sx, sz = x0 - 1.9, Z0 + .22; Hy = [[t0, 1.36], [b, 1.36], [b + .30, .98, "s"]]
    to.plano(t0, t1, (x0, Z0), 180, l0=True, f0=[[t0, 0, 62, 0]], clip=[(t0, "Stand", dict(vel=.6))], mL=[[t0, .72, 1.24, -.30, 1], [b, .72, 1.24, -.30, 1], [b + .30, .66, .90, -.30, 1, "s"]], mR=[[t0, .12, .95, .48, 1]], Head=[[t0, 0, 0, -14], [b + .1, 0, 0, -14], [b + .4, 0, 0, 6, "o"]], ojos=[[t0, 1.1, .8, 0, -.35], [b + .1, 1.1, .8, 0, -.35], [b + .4, 1.25, .75, 0, .15, "o"]])
    s.plano(t0, t1, (sx, sz), 0, clip=[(t0, "Stand", dict(vel=.6, desde=.4))], mL=[[t0, .45, 1.2, -.45, 1], [b - .12, .98, 1.62, -.06, 1, "s"], [b + .30, .98, 1.28, -.06, 1, "s"]], Jaw=S.habla(t0, 2, a=14), Head=[[t0, 0, 0, 2], [b + .3, 0, 0, -3], [V[2] + D[2], 0, 6, 4, "s"]], ojos=(1, .7, 0, .15)); [P[k].plano(t0, t1, FU) for k in "tmc"]; luna(T, t0, t1, x0, 7)
    mueve(T, t0, [(t0, (x0 - 1.0, 1.75, Z0 - 3.5), (x0 - 1.0, 1.52, Z0), 42), (t1, (x0 - 1.1, 1.75, Z0 - 3.2), (x0 - 1.1, 1.55, Z0), 42, "l")])
    # 3 · camina como rey
    t0, t1 = C[3], C[4]; x0 = -6.0; vk = 1.9; d = vk * (t1 - t0); v = V[3]
    anda(s, t0, t1, x0, Z0, 180, vk, vuelco=(0, 7), mR=[[t0, .72, 1.25, .62, 1]], mL=[[t0, .25, 1.0, -.62, 1], [v + .25, .25, 1.0, -.62, 1], [v + .5, .60, 1.55, -.62, 1, "o"], [v + 1.1, .50, 1.5, -.95, 1, "s"], [v + 1.5, .18, 1.42, -.22, 1, "s"]], Jaw=S.habla(t0, 3, a=15), Head=[[t0, 0, 0, 10], [v + 1.0, 0, 12, 12, "s"], [t1, 0, -8, 12, "s"]], ojos=(1, .6, 0, .2))
    for i, (k, dx, dz) in enumerate((("m", 2.3, .9), ("t", 2.5, -1.0), ("c", 4.0, .5), ("o", 4.2, -.9))): anda(P[k], t0, t1, x0 + dx, Z0 + dz, 180, vk, desde=.4 * i, Head=(0, 0, 0), ojos=(1.05, .85, 0, 0))
    luna(T, t0, t1, x0 - 1, 6); mueve(T, t0, [(t0, (x0 - 3.7, 2.15, Z0 - 2.0), (x0 + .4, 1.35, Z0 + .3), 44), (t1, (x0 - 3.3 - d, 2.1, Z0 - 2.2), (x0 + .3 - d, 1.40, Z0 + .3), 44, "l")])
    # 4-6 · tres veces el mismo árbol, el mismo encuadre
    AC = ((AX + .6, 2.1, -7.6), (AX + .6, 2.35, 6), 46)
    t0, t1 = C[4], C[5]; grupo(T, P, t0, t1, AX - 2.4, "smcto", v=2.6, mR=lambda k, i: [[t0, .6, 1.95, .45, 1]] if k == "s" else None, Head=lambda k, i: (0, 0, 6) if k == "s" else (0, 0, 0)); fija(T, t0, *AC)
    t0, t1 = C[5], C[6]; grupo(T, P, t0, t1, AX - 2.6, "smcto", v=2.2, vuelco=lambda k, i: (0, 4) if k == "s" else (0, -9 - 2 * i), mR=lambda k, i: [[t0, .6, 1.95, .45, 1]] if k == "s" else [[t0, .30, .72, .42, 1]], mL=lambda k, i: None if k == "s" else [[t0, .30, .72, -.42, 1]], Head=lambda k, i: (0, 0, 6) if k == "s" else (0, 34, -4) if k == "o" else (0, 0, -16), ojos=lambda k, i: (1, .8, 0, 0) if k in "so" else (1, .8, 0, 0, .45)); fija(T, t0, *AC)
    t0, t1 = C[6], C[7]; grupo(T, P, t0, t1, AX - 2.2, "smct", v=5.2, clip="Run", mR=lambda k, i: [[t0, .6, 1.95, .45, 1]] if k == "s" else None, Head=lambda k, i: (0, 0, 4)); fija(T, t0, *AC); T.polvo(*[dict(t=t0 + .13 * j, x=AX - 2 + 1.75 * i - 5.2 * .13 * j, y=y + .08, z=Z0, n=4, r=.35, dur=.5, abre=.7, sube=.4, s=7 * i + j, color=NOC) for i in range(4) for j in range(5)])
    # 7 · el mismo árbol, ya con letrero; llegan y frenan
    t0, t1 = C[7], C[8]; letrero(T, t0, t1); L = LLEGAN; to.plano(t0, t1, FU)
    for i, k in enumerate("smct"): xf = AX + 2.3 + 1.6 * i; z = Z0 - .5 + .35 * math.sin(i * 2.1); P[k].plano(t0, t1, [[t0, xf + 5.2 * (L - t0), z], [L, xf, z, "l"]], 180, clip=[(t0, "Run", dict(vel=.8, desde=.3 * i)), (L, "Stand", dict(mez=.08))], vuelco=[[t0, 0, -5], [L, 0, -5], [L + .08, 0, 9, "o"], [L + .28, 0, 0]], ojos=[[t0, 1, .8, 0, 0], [L, 1, .8, 0, 0], [L + .1, 1.35, .5, -.2, 0, "o"]])
    fija(T, t0, *AC)
def b(T, _):
    P = elenco(T); s, th, m, cu, to = (P[k] for k in "stmco"); y = T.a(AX, Z0); X = LE[0]; arbol(T, C[8], C[11]); letrero(T, C[8], C[11])
    PO = dict(m=(X + 4.5, 1.2), c=(X + 5.7, 2.3), t=(X + 2.9, -.2)); fila = lambda t0, t1, quien="mct", **h: [P[k].plano(t0, t1, PO[k], 170, clip=[(t0, "Stand", dict(desde=.6 * i))], **h) for i, k in enumerate(quien)]
    # 8 · Viejosabio lee el letrero
    t0, t1 = C[8], C[9]; v = V[8]; SP = (X + 1.85, 1.45); to.plano(t0, t1, FU); th.plano(t0, t1, FU); fila(t0, t1, "mc", Head=(0, 0, 2))
    s.plano(t0, t1, SP, 158, clip=[(t0, "Stand", dict(vel=.5))], mR=[[t0, .45, 1.2, .55, 1]], mL=[[t0, .3, 1.0, -.5, 1], [v - .35, .3, 1.0, -.5, 1], [v - .1, .56, 1.34, -.06, 1, "s"]], vuelco=[[t0, 0, -4], [t0 + .35, 0, -12, "s"], [v - .2, 0, -12], [v, 0, 3, "s"]], Head=[[t0, 0, 10, -2], [t0 + .55, 0, -6, -4, "l"], [v - .15, 0, -6, -4], [v + .05, 0, 14, 8, "s"]], ojos=[[t0, 1.1, .7, .5, 0], [t0 + .55, 1.1, .7, -.5, 0, "l"], [t0 + .6, 1.1, .7, .5, 0], [v - .15, 1.1, .7, -.3, 0, "l"], [v + .05, 1, .62, .3, .1]], Jaw=S.habla(t0, 8, a=12))
    mueve(T, t0, [(t0, (X + .7, 1.85, -2.5), (X + .8, 1.52, 2), 42), (t1, (X + .75, 1.85, -2.2), (X + .85, 1.55, 2), 42, "l")])
    # 9 · «¿Y el novato?»
    t0, t1 = C[9], C[10]; o_ = OTEA; TP = PO["t"]; to.plano(t0, t1, FU); s.plano(t0, t1, SP, 158, Head=(0, 0, 0)); fila(t0, t1, "mc", Head=(0, 0, 2))
    th.plano(t0, t1, TP, 100, clip=[(t0, "Stand", {})], Head=[[t0, 0, 0, 0], [o_, 0, 0, 0], [o_ + .16, 0, 38, 0, "o"], [o_ + .30, 0, 38, 0], [o_ + .5, 0, -30, 0, "s"]], ojos=[[t0, 1.1, .8, 0, 0], [o_, 1.1, .8, .5, 0], [o_ + .30, 1.1, .8, .5, 0], [o_ + .42, 1.15, .75, -.5, 0]], Jaw=S.habla(t0, 9, a=14), mR=[[t0, .3, 1.0, .5, 1], [V[9], .3, 1.0, .5, 1], [V[9] + .2, .45, 1.35, .72, 1, "o"]], mL=[[t0, .3, 1.0, -.5, 1], [V[9], .3, 1.0, -.5, 1], [V[9] + .2, .45, 1.35, -.72, 1, "o"]])
    K9 = ((TP[0] + .25, 2.05, TP[1] - 2.9), (TP[0], 1.86, TP[1]), 42); fija(T, t0, *K9)
    # 10 · barrido: la cueva encendida estaba justo atrás
    t0, t1 = C[10], C[11]; r = BARRE; s.plano(t0, t1, SP, 215, Head=(0, 0, 0)); fila(t0, t1, "mc", Head=(0, 18, 0)); th.plano(t0, t1, TP, 150, Head=(0, 24, 0)); cueva(T, C[10], C[13]); cocina(T, to, t0, t1)
    mueve(T, t0, [(t0, *K9), (r, *K9, "l"), (r + .26, (FO[0] + .9, 2.7, -4.6), (FO[0] - .9, 1.7, FO[1] + 1), 46, "s"), (t1, (FO[0] + .5, 2.6, -2.6), (FO[0] - .9, 1.65, FO[1] + 1), 44, "l")])
    # 11 · «¿Quieren jabalí?»
    t0, t1 = C[11], C[12]; [P[k].plano(t0, t1, FU) for k in "stmc"]; cocina(T, to, t0, t1, habla=True); mueve(T, t0, [(t0, (FO[0] - 1.0, 2.0, FO[1] - 3.9), (FO[0] - .9, 1.35, FO[1] + 1.2), 44), (t1, (FO[0] - .95, 1.95, FO[1] - 3.4), (FO[0] - .85, 1.4, FO[1] + 1.2), 44, "l")])
    # 12 · entran en fila, sin verlo a los ojos
    t0, t1 = C[12], C[13]; cocina(T, to, t0, t1, sigue=True); vv = 1.9; PX = FO[0] - 1.75
    for i, k in enumerate("smct"):
        z0 = FO[1] - 1.7 - 1.45 * i; Hd = dict(s=(0, -34, 20), m=(0, -30, -16), c=(0, -40, 2), t=(0, -24, -22))[k]
        anda(P[k], t0, t1, PX + .1 * math.sin(i * 2.), z0, 270, vv, desde=.4 * i, Head=Hd, ojos=dict(s=(1, .7, -.4, .5), m=(1, .8, -.3, -.4), c=(1.1, .8, -.5, .1), t=(1, .8, -.2, -.4))[k], **(dict(mR=[[t0, .5, 1.2, .5, 1]], Jaw=(0, 0, -5)) if k == "s" else {}))
    mueve(T, t0, [(t0, (FO[0] - 1.1, 2.25, FO[1] + 5.6), (FO[0] - 1.0, 1.35, FO[1] - .5), 50), (t1, (FO[0] - .9, 2.2, FO[1] + 6.0), (FO[0] - .9, 1.35, FO[1] - .5), 50, "l")])
def cocina(T, to, t0, t1, habla=False, sigue=False):
    "atiza la lumbre; al hablar levanta un platón de jabalí y ya no lo baja: lo ofrece a cada uno que pasa"
    v = V[11]; p, g = ((FO[0] + .75, FO[1] + 1.55), 165) if sigue else (TM, 90); a_ = math.radians(g); n = int((t1 - t0) / .25) + 2; F = lambda k, h, l: (p[0] + k * math.cos(a_) + l * math.sin(a_), p[1] - k * math.sin(a_) + l * math.cos(a_))
    AT_ = lambda l, hasta: [[t0 + .25 * i, .62 + (.05 if i % 2 else -.05), 1.16, l + .10 * math.cos(i * math.pi / 2), 1, "s"] for i in range(n) if t0 + .25 * i < hasta]; y = float(T.a(*p))
    if habla: ini = v - .32; m = lambda s_: ([*AT_(.2, ini)] if s_ > 0 else [[t0, .3, 1.0, -.5, 1], [ini - .1, .3, 1.0, -.5, 1]]) + [[ini, .70, 1.0, .27 * s_, 1, "s"], [v + .05, .66, 1.30, .27 * s_, 1, "o"]]; K = [[ini, 1.0, .74], [v + .05, 1.30, .70, "o"]]
    elif sigue: m = lambda s_: [[t0, .66, 1.30, .27 * s_, 1]]; K = [[t0, 1.30, .70]]
    else: m = lambda s_: AT_(.2, t1) if s_ > 0 else [[t0, .3, 1.0, -.5, 1]]; K = []
    if K: cosa(T, "platon", [[t, F(k, 0, 0)[0], y + h, F(k, 0, 0)[1], *c] for t, h, k, *c in K], (K[0][0], t1), .46, [[t0, 0, g, 0]], u=OC)
    H = [[t0, 0, 0, -14], [v - .2, 0, 0, -14], [v, 0, 0, 5, "o"]] if habla else ([[t0, 0, 20, 0]] + [q_ for i in range(4) for q_ in ([t0 + .1 + .82 * i, 0, 22, 0, "s"], [t0 + .72 + .82 * i, 0, -26, 0, "l"]) if q_[0] < t1] if sigue else (0, 0, -12)); oj = [[t0, 1.1, .8, 0, -.4], [v - .2, 1.1, .8, 0, -.4], [v, 1.25, .75, 0, 0, "o"]] if habla else (1.15, .8, 0, 0) if sigue else (1.1, .8, 0, -.4)
    to.plano(t0, t1, p, g, clip=[(t0, "Stand", dict(vel=.7))], mR=m(1), mL=m(-1), Head=H, ojos=oj, **(dict(Jaw=S.habla(t0, 11, a=15)) if habla else {}))
def parche(x):
    "la noche y la lumbre: van sobre la toma ya cerrada"
    f = f"{O}/toma/e7{x}{sys.argv[2] if len(sys.argv) > 2 else ('_p' if len(sys.argv) > 1 and int(sys.argv[1]) < 1080 else '')}.json"; d = json.load(open(f, encoding="utf-8")); d["noche"] = [[0, .56], [C[12] - .034, .56], [C[12] - .03, .85]]      # desde adentro de la cueva, el valle se ve a oscuras
    if x == "b":
        m = next(c for c in d["capas"] if c["tipo"] == "mundo")["marco"]; T = T_[0]; u, v = (FO[0] - m[0]) / (m[1] - m[0]), (FO[1] - m[2]) / (m[3] - m[2]); d["capas"].append(dict(tipo="fogata", u=u, v=v, yg=float(T.a(*FO)) + .25, alto=1.0, int=1.3, dist=13, color="#ffa050", op=[[0, 0], [C[10] - .02, 0], [C[10], 1]], sombra=False)); d["capas"].append(dict(tipo="fogata", u=(FO[0] + 1.2 - m[0]) / (m[1] - m[0]), v=(FO[1] + 5 - m[2]) / (m[3] - m[2]), yg=float(T.a(*FO)) + 1.0, alto=.01, brasas=0, int=1.5, dist=12, color="#ff9040", op=[[0, 0], [C[10] - .02, 0], [C[10], 1]], sombra=False))
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False)
T_ = []
if __name__ == "__main__":
    SALTA[:] = [("sabio", C[8], C[8] + .55)]          # los únicos ojos saltones de la escena (Edson, 31-dic)
    for x in (AV[0] if AV else "ab"):
        g = globals()[x]; S.hace(lambda T, c, g=g: (T_.clear(), T_.append(T), g(T, c)), x, luz="noche7"); parche(x)
