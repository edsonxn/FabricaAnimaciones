# -*- coding: utf-8 -*-
"""Escena 12, «El premio». python toma12.py <a|b|c|d|e> [alto]. El valle al amanecer: los cinco en LU mirando a +x (giro 0, cámara del lado +x); Zog atrás en ZO; d = título; e = la fila de la escena 3 con los pantalones puestos."""
from escenas import *; import toma8 as T8, toma11 as T11, toma5 as T5, toma7 as T7
S = Escena_(12, dict(a=(0, 8), b=(8, 14), c=(14, 21), d=(21, 22), e=(22, 25)), {4: .15, 5: .12, 7: .14, 8: .15, 9: .15, 10: .16, 12: .25, 18: .14, 24: .42}); C, V, D = S.C, S.V, S.D
FU = (45, 45); LU = dict(c=(-3.7, 3.4), s=(-3.3, 1.7), t=(-3.0, 0), m=(-3.4, -1.8), o=(-3.9, -3.5)); ZO = (-11.5, .5)
ABRE = q(C[2] + .16); CAEPEZ = q(C[6] + 1.02); PLOP = q(CAEPEZ + .42); POC = q(C[19] + .14); SORBO = q(V[24] + D[24] + .22); BR = q(C[13] + .03); JALA = q(C[23] + .12)
OJ["thralr"] = OJ["thral"]; ESC["thralr"] = ESC["thral"]
def elenco(T, quien="tsmco", z=False):
    r = T11.elenco(T, quien)
    if "t" in r: r["t"].lleva.append(dict(gltf=OC + "pez.glb", hueso="Head", esc=1.15, pos=[.05, 2.46, .0], rot=[62, 30, 18], base=True))          # l2 = el pez
    if z: r["z"] = T5.zog(T, "cachiporra")
    return r
def menos(P, t0, t1, *k): [P[i].plano(t0, t1, FU) for i in P if i not in k]
def frente(T, t0, t1, p, y=1.62, d=2.3, dz=.4, fov=40, z=.22, dy=.10): x, zz = p; Y = T.a(x, zz); mueve(T, t0, [(t0, (x + d, Y + y + dy, zz + dz), (x, Y + y, zz), fov), (t1, (x + d - z, Y + y + dy, zz + dz * .9), (x, Y + y, zz), fov, "l")])
def agua(T, a, t0, t1, n=5, s=0):
    "gotas que escurren; la capa busca al actor, así que se agrega cuando los actores ya están puestos"
    k = dict(actor=a.id if hasattr(a, "id") else a, lista=[dict(t=t0 + (t1 - t0) * i / n + .03 * s, dur=.55, der=(-.22, .20, -.08, .26, .05)[(i + s) % 5], arr=(-.05, .02, .05, -.12, 0)[(i + s) % 5], fre=.3, baja=.5, r=.045) for i in range(n)])
    if not hasattr(T, "_agua"):
        T._agua = []; f = T.arma
        def arma(): r = f(); [T.fx("gota", **q_) for q_ in T._agua]; return r
        T.arma = arma
    T._agua.append(k)
BRAZ = dict(t=dict(mR=1, mL=1))
def quieto(P, k, t0, t1, i=0, giro=0, **h):
    d = dict(clip=[(t0, "Stand", dict(desde=(i * .7) % 2.4, vel=.7))], ojos=(1.1, .75, 0, 0), Head=(0, 0, 0)); d.update(h); P[k].plano(t0, t1, LU[k], giro, **d)
def zog_duerme(P, t0, t1): "al fondo, recargado en nada, dormido de pie"; r = T5.ronca(t0, t1, .9); P["z"].plano(t0, t1, ZO, 0, clip=[(t0, "Stand", dict(vel=.5))], ojos=r["ojos"], Jaw=r["Jaw"], Head=r["Head"])
HEROE = dict(mR=lambda t: [[t, -.05, 1.12, .62, 1]], mL=lambda t: [[t, -.05, 1.12, -.62, 1]])
def a(T, _):
    P = elenco(T, z=True); t = P["t"]; Y = float(T.a(-3, 0)); ks = "tsmco"
    # 0 · amanece, 7:00
    t0, t1 = C[0], C[1]; zog_duerme(P, t0, t1); [quieto(P, k, t0, t1, i, Head=(0, 0, 8), vuelco=(0, 5)) for i, k in enumerate(ks)]
    mueve(T, t0, [(t0, (8.5, 6.2, 9.5), (-8, 2.4, -2), 50), (t1, (6.0, 3.6, 5.6), (-4.5, 1.4, -.4), 50, "s")])
    # 1 · empapados y heroicos, con un pez en el gorro
    t0, t1 = C[1], C[2]; zog_duerme(P, t0, t1)
    for i, k in enumerate(ks): quieto(P, k, t0, t1, i, Head=[[t0, 0, 0, 4], [t1, 0, 0, 14, "s"]], vuelco=(0, 7), ojos=(1.1, .7, 0, .15, .2), mR=HEROE["mR"](t0) if k in "tm" else None, mL=HEROE["mL"](t0) if k in "tm" else None); agua(T, P[k], t0, t1, 5, i)
    mueve(T, t0, [(t0, (.7, Y + 1.45, 2.3), (-3.4, Y + 1.08, .1), 50), (t1, (.8, Y + 1.5, -1.3), (-3.4, Y + 1.08, -.1), 50, "s")])
    # 2 · se abre la ventana, luz en las caras
    t0, t1 = C[2], C[3]; h = ABRE; zog_duerme(P, t0, t1); LZ = lambda t: ("clave")
    for i, k in enumerate(ks): quieto(P, k, t0, t1, i, Head=[[t0, 0, 0, 6], [h, 0, 0, 6], [h + .2, 0, 0, 2, "o"]], ojos=[[t0, 1.1, .7, 0, 0, .2], [h, 1.1, .7, 0, 0, .2], [h + .14 + .02 * i, 1.42, .8, 0, .05, 0, "o"]], Jaw=[[t0, 0, 0, 0], [h, 0, 0, 0], [h + .3, 0, 0, -20, "o"]], aplasta=[[h, 1], [h + .12, 1.05, "o"], [h + .3, 1.01]])
    T.capa("estrella", lista=[dict(t=h + .05 * i, x=-1.9, y=Y + 1.2 + .25 * (i % 4), z=-1.8 + .6 * i, r=.35, dur=.5, color="#ffe9a0") for i in range(7)])
    mueve(T, t0, [(t0, (1.0, Y + 1.5, .5), (-3.2, Y + 1.55, 0), 44), (t1, (.2, Y + 1.5, .4), (-3.2, Y + 1.6, 0), 42, "s")])
    # 3 · «Pantalones rasgados» (la ventana ocupa el cuadro)
    t0, t1 = C[3], C[4]; zog_duerme(P, t0, t1); q_ = q(t0 + .75)
    for i, k in enumerate(ks): quieto(P, k, t0, t1, i, ojos=[[t0, 1.42, .8, 0, .05], [q_ + .08 * i, 1.42, .8, 0, .05], [q_ + .3 + .08 * i, 1.12, .7, 0, 0, .3, "s"]], Jaw=[[t0, 0, 0, -20], [q_ + .1 * i, 0, 0, -20], [q_ + .4 + .1 * i, 0, 0, -3, "s"]], vuelco=[[t0, 0, 3], [q_, 0, 3], [t1, 0, -5, "s"]], Head=[[t0, 0, 0, 2], [q_, 0, 0, 2], [t1, 0, 0, -8, "s"]])
    fija(T, t0, (1.6, Y + 1.7, 2.0), (-3.4, Y + 1.35, 2.0), 46)
    # 4 · «Son unos pantalones.»
    t0, t1 = C[4], C[5]; v = V[4]; menos(P, t0, t1, "t", "s", "m", "z"); zog_duerme(P, t0, t1); quieto(P, "t", t0, t1, 0, Jaw=S.habla(t0, 4, a=13), Head=[[t0, 0, 0, -12], [v - .05, 0, 0, -12], [v + .15, 0, 0, 0, "s"], [v + 1.2, 0, 0, 0], [v + 1.6, 0, 8, -6, "s"]], ojos=[[t0, 1.15, .75, 0, -.35, .15], [v, 1.15, .75, 0, -.35, .15], [v + .15, 1.15, .7, 0, 0, .1, "s"]], mR=[[t0, .3, 1.0, .5, 1]], mL=[[t0, .45, 1.0, -.4, 1], [v, .45, 1.0, -.4, 1], [v + .3, .48, 1.22, -.80, 1, "o"], [t1, .45, 1.14, -.76, 1, "s"]]); [quieto(P, k, t0, t1, 2, ojos=(1.1, .7, .35 if k == "m" else -.35, 0)) for k in "sm"]; agua(T, t, t0, t1, 6); frente(T, t0, t1, LU["t"], 1.72, 2.5, -.4, 44)
    # 5 · «Rotos.»
    t0, t1 = C[5], C[6]; menos(P, t0, t1, "c", "s"); quieto(P, "s", t0, t1, 1); quieto(P, "c", t0, t1, 3, Jaw=S.habla(t0, 5, a=12), ojos=(1.1, .6, 0, 0, .45), Head=[[t0, 0, 0, 0], [V[5] + .1, 6, 0, -3, "o"]]); agua(T, P["c"], t0, t1, 4, 2); x, z = LU["c"]; yc = T.a(x, z); mueve(T, t0, [(t0, (x + 2.6, yc + 2.0, z - .5), (x, yc + 1.95, z), 40), (V[5], (x + 2.5, yc + 2.0, z - .5), (x, yc + 1.95, z), 40, "l"), (V[5] + .12, (x + 1.7, yc + 2.05, z - .3), (x, yc + 2.0, z), 38, "o"), (t1, (x + 1.65, yc + 2.05, z - .3), (x, yc + 2.0, z), 38, "l")])
    # 6 · silencio; se cae el pez
    t0, t1 = C[6], C[7]; k_, p_ = CAEPEZ, PLOP; zog_duerme(P, t0, t1); xp, zp = LU["t"]
    for i, k in enumerate(ks): quieto(P, k, t0, t1, i, ojos=[[t0, 1.1, .75, 0, 0, .15], [p_ + .1 + .04 * i, 1.1, .75, 0, 0, .15], [p_ + .22 + .04 * i, 1.15, .75, 0 if k == "t" else (.35 if k in "mo" else -.35), -.45, .1, "o"]], Head=[[t0, 0, 0, -2], [p_ + .1, 0, 0, -2], [p_ + .3, 0, 0, -12 if k == "t" else -6, "s"]], **({"l2": [(t0, k_)]} if k == "t" else {}))
    yh, yf = Y + 2.55, float(T.a(xp + .85, zp)) + .06; cosa(T, "pez", [[k_, xp + .15, yh, zp], [k_ + .14, xp + .55, yh + .05, zp, "o"], [p_, xp + .85, yf, zp, "i"], [p_ + .12, xp + .9, yf + .28, zp + .05, "o"], [p_ + .24, xp + .95, yf, zp + .08, "i"]], (k_, t1), 1.15, [[k_, 62, 30, 18], [p_, 0, 200, 90], [p_ + .24, 0, 250, 90]], u=OC); T.polvo(dict(t=p_, x=xp + .85, y=yf, z=zp, n=7, r=.3, dur=.4, abre=.9, sube=.3)); fija(T, t0, (1.9, Y + 1.5, 0), (-3.4, Y + 1.32, 0), 52)
    # 7 · «Necesidad.»
    t0, t1 = C[7], C[8]; v = V[7]; menos(P, t0, t1, "m", "t"); quieto(P, "t", t0, t1, 0, l2=False, ojos=[[t0, 1.1, .75, 0, 0], [v + .3, 1.1, .75, 0, 0], [v + .42, 1.2, .7, .35, 0, "o"]]); quieto(P, "m", t0, t1, 2, Jaw=S.habla(t0, 7, a=15), mR=[[t0, .3, 1.0, .5, 1], [v - .05, .3, 1.0, .5, 1], [v + .12, .55, 2.45, .45, 1, "o"]], ojos=(1.25, .85, 0, .1), Head=[[t0, 0, 0, 0], [v + .1, 0, 0, 8, "o"]], aplasta=[[v, 1], [v + .12, 1.05, "o"], [v + .3, 1]]); x, z = LU["m"]; Y7 = T.a(x, z); mueve(T, t0, [(t0, (x + 3.9, Y7 + 1.9, z + .5), (x, Y7 + 1.95, z), 48), (t1, (x + 3.4, Y7 + 1.9, z + .45), (x, Y7 + 2.0, z), 48, "s")])
def b(T, _):
    P = elenco(T, z=True); Y = float(T.a(-3, 0)); SP = dict(l2=False); ks = "tsmco"; qt = lambda k, *a_, **h: quieto(P, k, *a_, **({**h, **SP} if k == "t" else h))
    def pescado(t0, t1): cosa(T, "pez", [[t0, LU["t"][0] + .95, float(T.a(LU["t"][0] + .95, 0)) + .06, LU["t"][1] + .08]], (t0, t1), 1.15, [[t0, 0, 250, 90]], u=OC)
    # 8 · «Bueno. Me voy a dormir.»: se estira
    t0, t1 = C[8], C[9]; v = V[8]; zog_duerme(P, t0, t1); pescado(t0, t1); [qt(k, t0, t1, i + 1, ojos=(1.1, .7, (.35 if k in "mo" else -.35), 0, .2), Head=(0, 18 if k in "mo" else -18, 0)) for i, k in enumerate("smco")]
    qt("t", t0, t1, 0, clip=[(t0, "Stand", dict(vel=.6))], Jaw=S.habla(t0, 8, a=14), mR=[[t0, .3, 1.0, .5, 1], [v + 1.0, .3, 1.0, .5, 1], [v + 1.7, .15, 2.12, .98, 1, "s"], [v + 2.3, .12, 2.16, 1.0, 1], [v + 2.75, .3, 1.0, .55, 1, "s"]], mL=[[t0, .3, 1.0, -.5, 1], [v + 1.0, .3, 1.0, -.5, 1], [v + 1.7, .15, 2.12, -.98, 1, "s"], [v + 2.3, .12, 2.16, -1.0, 1], [v + 2.75, .3, 1.0, -.55, 1, "s"]], vuelco=[[t0, 0, 0], [v + 1.0, 0, 0], [v + 1.75, 0, 10, "s"], [v + 2.3, 0, 10], [v + 2.75, 0, 0, "s"]], Head=[[t0, 0, 0, -8], [v + .5, 0, 0, 0, "s"], [v + 1.7, 0, 0, 14, "s"], [v + 2.3, 0, 0, 14], [v + 2.8, 0, 0, 0, "s"]], ojos=[[t0, 1.1, .7, 0, -.2, .2], [v + 1.2, 1.1, .7, 0, 0, .3], [v + 1.7, 1.1, .7, 0, 0, 1, "s"], [v + 2.3, 1.1, .7, 0, 0, 1], [v + 2.75, 1.1, .7, 0, 0, .35, "s"]], aplasta=[[v + 1.0, 1], [v + 1.8, 1.07, "s"], [v + 2.4, 1.07], [v + 2.8, 1, "s"]])
    mueve(T, t0, [(t0, (.7, Y + 1.7, .5), (-3.0, Y + 1.5, 0), 46), (v + .9, (.6, Y + 1.7, .5), (-3.0, Y + 1.5, 0), 46, "l"), (v + 1.7, (1.0, Y + 1.6, .4), (-3.0, Y + 1.62, 0), 48, "s"), (t1, (.9, Y + 1.6, .4), (-3.0, Y + 1.55, 0), 48, "l")])
    # 9 · «Yo también.»
    t0, t1 = C[9], C[10]; menos(P, t0, t1, "c", "s"); qt("s", t0, t1, 1); qt("c", t0, t1, 3, Jaw=S.habla(t0, 9, a=12), ojos=(1.1, .6, -.2, 0, .5), Head=[[t0, 0, -10, 0], [V[9] + .15, 0, -10, -7, "s"], [V[9] + .5, 0, -10, 0, "s"]]); frente(T, t0, t1, LU["c"], 1.98, 2.2, -.4, 38)
    # 10 · «Buenas noches.»
    t0, t1 = C[10], C[11]; v = V[10]; menos(P, t0, t1, "s", "c"); qt("c", t0, t1, 3, Head=(0, -14, 0)); qt("s", t0, t1, 1, Jaw=S.habla(t0, 10, a=13), mL=[[t0, .3, 1.0, -.5, 1], [v, .3, 1.0, -.5, 1], [v + .25, .35, 1.75, -.6, 1, "o"], [v + .5, .35, 1.75, -.78, 1, "s"], [v + .75, .35, 1.75, -.6, 1, "s"], [t1, .3, 1.3, -.55, 1, "s"]], ojos=(1.15, .6, 0, 0, .25), Head=[[t0, 0, 0, 0], [v + .3, 0, 0, -8, "s"], [v + .8, 0, 0, 0, "s"]]); frente(T, t0, t1, LU["s"], 1.68, 2.4, .4, 42)
    # 11 · nadie se mueve; se miran de reojo
    t0, t1 = C[11], C[12]; zog_duerme(P, t0, t1); pescado(t0, t1); M_ = dict(t=(0, .38, -.38, 0), s=(-.38, 0, .38, -.38), m=(.38, .38, 0, .38), c=(-.38, -.38, 0, -.38), o=(0, .38, .38, 0))
    for i, k in enumerate(ks): qt(k, t0, t1, i, clip=[(t0, "Stand", dict(k=[[t0, .4 + .3 * i]]))], ojos=[x for n_, o_ in enumerate(M_[k]) for x in ([t0 + .42 * n_ + .05 * i, 1.15, .7, o_, 0, .12, "o"], [t0 + .42 * n_ + .05 * i + .32, 1.15, .7, o_, 0, .12])], Head=[x for n_, o_ in enumerate(M_[k]) for x in ([t0 + .42 * n_ + .05 * i + (.12 if n_ else 0), 0, 95 * o_, 2, "o"], [t0 + .42 * n_ + .05 * i + .40, 0, 95 * o_, 2])])
    fija(T, t0, (1.9, Y + 1.5, 0), (-3.4, Y + 1.32, 0), 52)
    # 12 · «Aquí dice que hay otra.»
    t0, t1 = C[12], C[13]; v = V[12]; menos(P, t0, t1, "o", "m"); qt("m", t0, t1, 2, ojos=[[t0, 1.15, .7, 0, 0], [v + .5, 1.15, .7, 0, 0], [v + .65, 1.4, .8, -.38, 0, "o"]]); leyendo(T, P["o"], t0, t1, LU["o"], 0, habla=S.habla(t0, 12, a=14), mira=v + .85); x, z = LU["o"]; Y12 = T.a(x, z); mueve(T, t0, [(t0, (x + 3.9, Y12 + 2.0, z + .9), (x + .2, Y12 + 1.65, z - .05), 42), (t1, (x + 3.4, Y12 + 2.0, z + .85), (x + .2, Y12 + 1.72, z - .05), 40, "s")])
    # 13 · los cuatro ya no están
    t0, t1 = C[13], C[14]; h = BR; zog_duerme(P, t0, t1); pescado(t0, t1); leyendo(T, P["o"], t0, t1, LU["o"], 0)
    for i, k in enumerate("tsmc"): x, z = LU[k]; qt(k, t0, h, i, vuelco=(0, 12)); P[k].plano(h, t1, [[h, x, z], [h + .22, x + 1.0, z + 9, "i"], [h + .23, *FU, "l"]], 270, clip=[(h, "Run", dict(vel=2.2))], vuelco=(0, -16), **(SP if k == "t" else {}))
    T.polvo(*[dict(t=h + .04 * j, x=LU[k][0] + .1 * j, y=float(T.a(*LU[k])) + .1 + .35 * j, z=LU[k][1] + .35 * j, n=10, r=.45, dur=.95, abre=1.0, sube=.5, s=j + 7 * i) for i, k in enumerate("tsmc") for j in range(4)]); fija(T, t0, (3.2, Y + 1.5, -.8), (-3.4, Y + 1.25, -.8), 52)
def leyendo(T, a_, t0, t1, p, giro=0, habla=None, mira=None, clip=None, paso=None):
    "Tomasgarcia con la hoja abierta frente a él"
    n = int((t1 - t0) / .4) + 2; R = [r for i in range(n) for r in ([t0 + .4 * i, .60, 1.52, .12, 1, "s"], [t0 + .4 * i + .33, .60, 1.50, -.12, 1, "l"])]; H_ = [[t0 + .4 * i + .33 * j, 0, 7 - 14 * j, -14] for i in range(n) for j in (0, 1)]; E_ = [[t0 + .4 * i + .33 * j, 1.05, .8, .35 - .7 * j, -.3, "l"] for i in range(n) for j in (0, 1)]; K = p if paso else [[t0, *p]]
    if mira: H_ = [h for h in H_ if h[0] < mira - .1] + [[mira, 0, 0, 2, "o"]]; E_ = [e for e in E_ if e[0] < mira - .1] + [[mira, 1.15, .75, 0, 0, "o"]]
    a_.plano(t0, t1, K if paso else p, giro, l0=False, clip=clip or [(t0, "Stand", dict(vel=.5))], mL=[[t0, .72, 1.24, -.30, 1]], mR=R, Head=H_, ojos=E_, Jaw=habla); g = math.radians(giro); de = lambda x, z: (x + .94 * math.cos(g) - .06 * math.sin(g), T.a(x, z) + 1.36, z - .94 * math.sin(g) - .06 * math.cos(g)); cosa(T, "hoja", [[k[0], *de(k[1], k[2]), *k[3:]] for k in K], (t0, t1), 1, [[t0, 0, giro, 0]])
def c(T, _):
    P = elenco(T, "o", z=True); o, z_ = P["o"], P["z"]; Y = float(T.a(-3, 0)); pz = lambda t0, t1: cosa(T, "pez", [[t0, LU["t"][0] + .95, float(T.a(LU["t"][0] + .95, 0)) + .06, .08]], (t0, t1), 1.15, [[t0, 0, 250, 90]], u=OC); K9 = ((3.2, Y + 1.5, -.8), (-3.4, Y + 1.25, -.8), 52)
    # 14 · Tomasgarcia se va detrás, leyendo
    t0, t1 = C[14], C[15]; pz(t0, t1); zog_duerme(P, t0, t1); x, z = LU["o"]; W = 3.4; tf = q(C[15] + .7) + .24; leyendo(T, o, t0, tf, [[t0 + (tf - t0) * i / 9, x + .6, z + W * (tf - t0) * i / 9, "l"] if i else [t0, x + .6, z] for i in range(10)], 270, clip=[(t0, "Walk", dict(vel=W / 2.5))], paso=1); fija(T, t0, *K9)
    # 15 · queda Zog
    t0, t1 = C[15], C[16]; pz(t0, t1); d = q(t0 + .7); o.plano(d + .24, t1, FU); r = T5.ronca(t0, d, .9); z_.plano(t0, t1, ZO, 0, clip=[(t0, "Stand", dict(vel=.5))], Jaw=[k for k in r["Jaw"] if k[0] < d] + [[d + .1, 0, 0, 0]], Head=[k for k in r["Head"] if k[0] < d] + [[d + .12, 0, 0, 4, "o"], [d + .5, 0, 0, 0]], ojos=[[t0, 1, .5, 0, 0, 1], [d, 1, .5, 0, 0, 1], [d + .08, 1.35, .6, 0, 0, 0, "o"]]); mueve(T, t0, [(t0, *K9), (d, *K9, "l"), (d + .3, (-6.2, Y + 1.6, .1), (ZO[0], Y + 1.45, ZO[1]), 44, "s"), (t1, (-6.5, Y + 1.6, .1), (ZO[0], Y + 1.45, ZO[1]), 44, "l")])
    # 16 · camina hacia la cámara, garrote en mano
    t0, t1 = C[16], C[17]; o.plano(t0, t1, FU); v = 3.2; x0 = ZO[0] + 1.0; n = 6; z_.plano(t0, t1, [[t0 + (t1 - t0) * i / n, x0 + v * (t1 - t0) * i / n, ZO[1], "l"] for i in range(n + 1)], 0, clip=[(t0, "Walk", dict(vel=v / 2.5))], Head=(0, 0, -6), ojos=(1.15, .55, 0, .25, .25), mR=[[t0, .35, 1.55, .62, 1], [t0 + .3, .42, 1.75, .6, 1, "s"], [t0 + .6, .35, 1.55, .62, 1, "s"], [t0 + .9, .42, 1.75, .6, 1, "s"], [t1, .38, 1.6, .62, 1]]); xc = x0 + v * (t1 - t0) + 1.1; mueve(T, t0, [(t0, (xc, Y + 1.25, ZO[1] + .1), (x0, Y + 1.2, ZO[1]), 50), (t1, (xc + .4, Y + 1.5, ZO[1] + .1), (x0 + v * (t1 - t0), Y + 1.55, ZO[1]), 56, "s")])
    # 17 · la cara pegada a la pantalla; sonríe
    XZ = (ZO[0] + 5, ZO[1]); t0, t1 = C[17], C[18]; YZ = float(T.a(*XZ)); o.plano(t0, t1, FU); e = q(t0 + .45); z_.plano(t0, t1, XZ, 0, clip=[(t0, "Stand", dict(vel=.5))], vuelco=[[t0, 0, 4], [e, 0, -12, "s"], [t1, 0, -13]], Head=[[t0, 0, 0, 0], [e, 0, 0, 10, "s"], [e + .5, 0, 0, 10], [e + .8, 14, 0, 10, "s"]], Jaw=[[t0, 0, 0, 0], [e + .5, 0, 0, 0], [e + .8, 0, 0, -12, "s"]], ojos=[[t0, 1.15, .6, 0, 0, .3], [e + .1, 1.2, .6, 0, 0, .1, "s"], [e + .5, 1.2, .6, 0, 0, .1], [e + .8, 1.35, .75, 0, 0, 0, "s"]], mR=[[t0, .3, 1.0, .5, 1]]); mueve(T, t0, [(t0, (XZ[0] + 2.0, YZ + 1.72, XZ[1] + .05), (XZ[0], YZ + 1.62, XZ[1]), 44), (e, (XZ[0] + 1.55, YZ + 1.66, XZ[1] + .04), (XZ[0] + .3, YZ + 1.62, XZ[1]), 46, "s"), (t1, (XZ[0] + 1.45, YZ + 1.66, XZ[1] + .04), (XZ[0] + .3, YZ + 1.62, XZ[1]), 46, "l")])
    # 18 · «¡Despierta, peón!»
    t0, t1 = C[18], C[19]; v = V[18]; o.plano(t0, t1, FU); z_.plano(t0, t1, XZ, 0, clip=[(t0, "Stand", dict(vel=.6))], Jaw=S.habla(t0, 18, a=24), vuelco=[[t0, 0, -8], [v, 0, -4], [v + .15, 0, -14, "o"], [t1 - .3, 0, -12], [t1, 0, 8, "s"]], Head=[[t0, 0, 0, 8], [v + .1, 0, 0, 12, "o"], [t1, 0, 0, 4]], ojos=(1.35, .8, 0, 0), mR=[[t0, .3, 1.1, .6, 1], [v + .3, .3, 1.1, .6, 1], [v + .9, .15, 2.22, .86, 1, "s"], [t1, .10, 2.28, .84, 1, "s"]], aplasta=[[v, 1], [v + .12, 1.06, "o"], [v + .4, 1.02]]); mueve(T, t0, [(t0, (XZ[0] + 2.3, YZ + 1.75, XZ[1] + .3), (XZ[0], YZ + 1.66, XZ[1] - .05), 46), (t1, (XZ[0] + 3.5, YZ + 1.75, XZ[1] - .1), (XZ[0], YZ + 2.0, XZ[1] - .15), 52, "s")])
    # 19 · POC contra la pantalla
    t0, t1 = C[19], C[20]; h = POC; o.plano(t0, t1, FU); z_.plano(t0, t1, XZ, 0, clip=[(t0, "Stand", dict(vel=.5))], Jaw=(0, 0, -20), ojos=(1.4, .85, 0, 0), Head=(0, 0, 6), vuelco=[[t0, 0, 10], [h, 0, -18, "i"], [h + .1, 0, -16]], mR=[[t0, .10, 2.28, .84, 1], [h, 1.05, 1.62, .06, 1, "i"], [h + .1, 1.0, 1.66, .08, 1]]); fija(T, t0, (XZ[0] + 1.95, YZ + 1.70, XZ[1] + .2), (XZ[0], YZ + 1.72, XZ[1] - .05), 50)
    # 20 · negro
    t0, t1 = C[20], C[21]; P["o"].plano(t0, t1, FU); z_.plano(t0, t1, FU); fija(T, t0, (XZ[0] + 1.95, YZ + 1.70, XZ[1] + .2), (XZ[0], YZ + 1.72, XZ[1] - .05), 50)
def d(T, _):
    # 21 · el valle despierta; título
    F = Fila(T); t0, t1 = C[21], C[22]; F.plano(t0, t1); mueve(T, t0, [(t0, (13, 8.5, 9), (-14, 2.6, -3), 48), (t1, (9.5, 7.0, 8.2), (-14, 2.2, -3), 48, "l")])
def e(T, _):
    XT = RUTA(40)[0]; XS = RUTA(41)[0]; F = Fila(T); th = pj(T, "thralr", arma="maza"); th.lleva.append(dict(gltf=OC + "gorro.glb", hueso="Head", esc=1.22, pos=[.17, 2.36, 0], rot=[0, 0, 0], base=True)); cu = pj(T, "curita", jarra=True); CX, CZ = XT + .9, 1.75; sienta = lambda t: [(t, "SitGround", {})]; Y = float(T.a(XT, 0))
    # 22 · la fila de cuarenta, de la cabeza a la cola
    t0, t1 = C[22], C[23]; F.plano(t0, t1); th.plano(t0, t1, (XT, 0), 0); cu.plano(t0, t1, (CX, CZ), 300, clip=sienta(t0)); mueve(T, t0, [(t0, (6.5, 3.2, 5.6), (-1.5, .9, 0), 50), (t0 + .25, (4.5, 4.6, 6.6), (-6, .6, 0), 50, "i"), (t1, (XT + 7, 4.0, 6.4), (XT + 1, .6, 0), 46, "s")])
    # 23 · de los pantalones rotos al gorro
    t0, t1 = C[23], C[24]; j = JALA; F.plano(t0, t1, range(32, 40)); cu.plano(t0, t1, (CX + 30, CZ), 300, clip=sienta(t0)); th.plano(t0, t1, (XT, 0), -48, clip=[(t0, "Stand", {})], mR=[[t0, .14, 1.0, .66, 1]], mL=[[t0, .14, 1.02, -.66, 1]], vuelco=[[t0, 0, 0], [j + .1, 0, 0], [j + .3, 0, 8, "o"]], Head=(0, 0, 8), ojos=(1.1, .8, 0, .2)); mueve(T, t0, [(t0, (XT + 1.5, Y + .75, 1.75), (XT, Y + .78, 0), 42), (t0 + .5, (XT + 1.45, Y + .8, 1.7), (XT, Y + .82, 0), 42, "l"), (t0 + .9, (XT + 1.6, Y + 1.85, 1.95), (XT, Y + 1.82, 0), 44, "s"), (t1, (XT + 1.6, Y + 1.85, 1.95), (XT, Y + 1.84, 0), 44, "l")])
    # 24 · «¿Es la fila del jabalí?» Curita, sorbo
    t0, t1 = C[24], C[25]; v = V[24]; s = SORBO; F.plano(t0, t1, range(32, 40)); th.plano(t0, t1, (XT, 0), -40, clip=[(t0, "Stand", {})], Jaw=S.habla(t0, 24, a=14), Head=[[t0, 0, 0, 0], [v, 0, 0, 0], [v + .15, 0, 0, -10, "o"]], ojos=(1.1, .8, .1, -.2), mL=[[t0, .3, 1.0, -.5, 1], [v, .3, 1.0, -.5, 1], [v + .2, .50, 1.38, -.50, 1, "o"], [v + 1.4, .48, 1.32, -.50, 1], [v + 1.75, .3, 1.0, -.45, 1, "s"]], mR=[[t0, .12, 1.0, .5, 1]])
    cu.plano(t0, t1, (CX, CZ), [[t0, 200], [s - .1, 200]], clip=sienta(t0), mR=[[t0, .55, .62, .22, 1], [s - .08, .50, .66, .20, 1], [s, .30, 1.10, .06, 1, "o"], [t1, .28, 1.13, .05, 1]], f0=[[t0, 0, 0, 0], [s - .06, 0, 0, 0], [s + .04, 0, 0, 46, "o"], [t1, 0, 0, 70]], Head=[[t0, 0, 0, 4], [s, 0, 0, 14, "o"], [t1, 0, 0, 24]], ojos=[[t0, 1.1, .7, 0, .1, .3], [s, 1.1, .7, 0, .2, .3], [t1, 1.1, .7, 0, .3, .3]]); fija(T, t0, (XT - 1.3, Y + 1.5, 4.9), (XT + .25, Y + 1.12, .6), 42)
if __name__ == "__main__":
    SALTA[:] = [("zog", V[18], C[19])]          # los únicos ojos saltones de la escena (Edson, 31-dic)
    for x in AV[0]: S.hace(globals()[x], x, luz=None if x == "e" else "alba_v")
