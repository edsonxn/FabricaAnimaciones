# -*- coding: utf-8 -*-
"""Escena 2, «Aceptar sin leer». python toma2.py <a|b|c> [alto] [sufijo]. Kaltunk en (0, 0) mirando a −x; los reclutas huyen hacia −x y frenan en XF."""
from escenas import *
S = Escena_(2, dict(a=(0, 7), b=(7, 11), c=(11, 15)), {8: .35, 9: .12, 13: .2, 14: .42}); C, V, D = S.C, S.V, S.D
REC = [("thral", -3.3, .55, "maza"), ("sabio", -3.5, -.95, "baston"), ("orcon", -4.6, 1.9, "hacha"), ("orca", -4.9, .1, "espada"), ("trolon", -4.7, -2.1, "daga"), ("trola", -5.9, 1.1, "hachon")]          # los seis que no leen
TX, TZ = -2.55, 2.35                                                                            # Tomasgarcia, a un lado, con la hoja
XF = -21.0; VEL = 6.4                                                                          # donde frenan
CLIC = [q(C[2] + .24), q(C[3] + .20), q(C[4] + .20)]; HUYE = q(C[5] + .10); FRENA = q(C[10] + .14); SUSP = q(C[6] + 1.25)
def gente(T, K=REC): return {k: pj(T, k, arma=a) for k, _, _, a in K}
def quietos(G, t0, t1, fuera=(), **h):
    for i, (k, x, z, _) in enumerate(REC):
        if k in G and k not in fuera: G[k].plano(t0, t1, (x, z), math.degrees(math.atan2(z, -x)) * 1.0, clip=[(t0, "Stand", dict(desde=(i * .7) % 2.5))], Head=(0, 0, 4), ojos=(1, .8, 0, .25))
def lee(T, to, t0, t1, giro=0, boca=True, cerca=False):
    "Tomasgarcia con la hoja abierta: la izquierda la sostiene, el dedo de la derecha sigue el renglón"
    n = int((t1 - t0) / .4) + 1; R = []
    for i in range(n): a = t0 + .4 * i; R += [[a, .60, 1.52, .12, 1, "s"], [a + .33, .60, 1.50, -.12, 1, "l"]]
    to.plano(t0, t1, (TX, TZ), giro, clip=[(t0, "Stand", dict(vel=.5))], mL=[[t0, .72, 1.24, -.30, 1]], mR=[r for r in R if r[0] < t1], Head=[[t0 + .4 * i + .33 * j, 0, 7 - 14 * j, -15 + 2 * (i % 3)] for i in range(n) for j in (0, 1) if t0 + .4 * i + .33 * j < t1], Jaw=[[t0 + .11 * i, 0, 0, -9 if i % 2 else (-3 if i % 6 == 0 else 0), "l"] for i in range(int((t1 - t0) / .11))] if boca else None, ojos=[[t0 + .4 * i + .33 * j, 1, .85, .35 - .7 * j, -.05, "l"] for i in range(n) for j in (0, 1) if t0 + .4 * i + .33 * j < t1])
    g = math.radians(giro); x, z = TX + .94 * math.cos(g) - .06 * math.sin(g), TZ - .94 * math.sin(g) - .06 * math.cos(g); cosa(T, "hoja", [[t0, x, T.a(TX, TZ) + 1.36, z]], (t0, t1), 1, [[t0, 0, giro, 0]])
def a(T, D_):
    k = pj(T, "kaltunk"); G = gente(T); to = pj(T, "tomas"); y = T.a(0, 0)
    # 0 · vuelo por el valle hasta Kaltunk
    t0, t1 = C[0], C[1]; quietos(G, t0, t1); lee(T, to, t0, t1, -40); k.plano(t0, t1, (0, 0), 180, mR=[[t0, .25, 1.0, .6, 1], [t1 - .7, .25, 1.0, .6, 1], [t1 - .35, .15, 1.95, 1.05, 1, "o"]], mL=[[t0, .25, 1.0, -.6, 1], [t1 - .7, .25, 1.0, -.6, 1], [t1 - .35, .15, 1.95, -1.05, 1, "o"]], Head=[[t0, 0, 0, 0], [t1 - .7, 0, 0, -6], [t1 - .35, 0, 0, 14, "o"]])
    mueve(T, t0, [(t0, (-46, 8.5, 9.0), (-20, 2.2, 0), 58), (t0 + .9, (-20, 5.2, 7.0), (-2, 1.6, 0), 52, "i"), (t1 - .35, (-7.9, 4.1, .55), (-.4, 1.35, .1), 44, "o"), (t1, (-7.6, 4.0, .5), (-.4, 1.38, .1), 43, "l")])
    # 1 · toma aire
    t0, t1 = C[1], C[2]; k.plano(t0, t1, (0, 0), 180, mR=[[t0, .15, 1.95, 1.05, 1], [t0 + .7, .1, 2.1, 1.1, 1], [t1 - .2, .75, 2.25, .35, 1, "o"]], mL=[[t0, .15, 1.95, -1.05, 1], [t0 + .7, .1, 2.1, -1.1, 1], [t1 - .2, .3, 1.1, -.55, 1, "o"]], aplasta=[[t0, 1], [t0 + .75, 1.10, "o"], [t1 - .2, 1.10], [t1, 1.04]], Head=[[t0, 0, 0, 6], [t0 + .7, 0, 0, 22, "o"], [t1 - .2, 0, 0, -4, "o"]], Jaw=[[t0, 0, 0, 0], [t0 + .35, 0, 0, -10], [t0 + .8, 0, 0, 0], [t1 - .16, 0, 0, -20, "o"]], ojos=[[t0, 1, .8, 0, .2], [t0 + .7, 1, .8, 0, .7], [t1 - .2, 1.15, .75, 0, 0, "o"]])
    mueve(T, t0, [(t0, (-2.5, 1.65, .95), (0, 1.85, 0), 40), (t0 + .75, (-2.35, 1.6, .9), (0, 1.95, 0), 40, "l"), (t1 - .15, (-2.35, 1.75, .85), (0, 2.02, 0), 42, "o"), (t1, (-2.33, 1.75, .85), (0, 2.02, 0), 42, "l")])
    # 2-4 · clic, clic, clic: tres caras que no leen
    for n, (qn, d) in enumerate((("thral", .4), ("sabio", -.45), ("trolon", .3))):
        t0, t1 = C[2 + n], C[3 + n]; cl = CLIC[n]; quietos(G, t0, t1, (qn,)); _, x, z, _a = next(r for r in REC if r[0] == qn); g = math.degrees(math.atan2(z, -x)); H = [1.72, 1.70, 2.28][n]; f = 1.0 if n < 2 else 1.25
        G[qn].plano(t0, t1, (x, z), g, Head=[[t0, 0, 0, 0], [cl - .06, 0, 0, 5], [cl + .02, 0, 0, -13, "i"], [cl + .14, 0, 0, 0, "o"]], ojos=[[t0, 1, .62, 0, 0], [cl, 1, .62, 0, 0]], Jaw=(0, 0, [-7, 0, -12][n]), aplasta=[[cl - .04, 1], [cl + .03, .95], [cl + .13, 1.02], [cl + .2, 1]])
        mueve(T, t0, [(t0, (x + 1.75 * f, H + .08, z + d), (x + .1, H - .06, z), 38), (t1, (x + 1.62 * f, H + .08, z + d * .95), (x + .1, H - .06, z), 38, "l")])
    # 5 · salen disparados
    t0, t1 = C[5], C[6]; h = HUYE; lee(T, to, t0, t1, -40); k.plano(t0, t1, (0, 0), 180, mR=[[t0, .75, 2.25, .35, 1]], mL=[[t0, .3, 1.1, -.55, 1]], Jaw=(0, 0, -20), Head=[[t0, 0, 0, -2], [h + .3, 0, 0, -2], [h + .5, 0, 0, 8, "o"]], ojos=[[t0, 1.1, .75, 0, 0], [h + .2, 1.1, .75, 0, 0], [h + .3, 1.5, .4, 0, 0, "o"]])
    for i, (n, x, z, _) in enumerate(REC):
        s = h + .035 * i; G[n].plano(t0, t1, [[t0, x, z], [s, x, z], [s + .09, x + .28, z, "o"], [t1 + .3, x - 15.5 - i * .3, z * .75, "i"]], [[t0, math.degrees(math.atan2(z, -x))], [s - .02, 0], [s + .06, 180, "o"]], clip=[(t0, "Stand", {}), (s, "Run", dict(vel=2.1, mez=.04))], vuelco=[[t0, 0, 0], [s, 0, 0], [s + .09, 0, 12, "o"], [s + .22, 0, -28, "o"]], aplasta=[[s, 1], [s + .07, .84, "o"], [s + .18, 1.12, "o"], [s + .32, 1]])
        T.polvo(dict(t=s + .1, x=x, y=T.a(x, z) + .1, z=z, n=13, r=.6, dur=.95, abre=1.4, sube=.7, s=i))
    mueve(T, t0, [(t0, (-1.5, 1.6, 7.9), (-2.3, 1.2, 0), 50), (h + .1, (-1.55, 1.6, 7.9), (-2.4, 1.2, 0), 50, "l"), (t1, (-2.2, 1.7, 8.2), (-3.2, 1.25, 0), 52, "s")])
    # 6 · Kaltunk con la boca abierta (quieto)
    t0, t1 = C[6], C[7]; u = SUSP; lee(T, to, t0, t1, -40); k.plano(t0, t1, (0, 0), 180, clip=[(t0, "Stand", dict(vel=.4))], mR=[[t0, .75, 2.25, .35, 1], [u, .75, 2.25, .35, 1], [u + .45, .70, 1.75, .42, 1, "s"]], mL=[[t0, .3, 1.1, -.55, 1]], Jaw=[[t0, 0, 0, -22], [u - .1, 0, 0, -22], [u + .3, 0, 0, -6, "s"]], ojos=[[t0, 1.4, .5, 0, 0], [t0 + .35, 1.4, .5, 0, 0], [t0 + .45, 1.4, .5, -.7, 0, "o"], [t0 + .75, 1.4, .5, -.7, 0], [t0 + .85, 1.4, .5, .7, 0, "o"], [u - .05, 1.4, .5, .7, 0], [u + .2, 1.1, .7, 0, -.6]], Head=[[t0, 0, 0, 4], [u, 0, 0, 4], [u + .45, 0, 0, -14, "s"]])
    T.polvo(*[dict(t=t0 - .2 + .25 * i, x=-2.4 - .5 * i, y=T.a(-2.4, .4) + .12, z=.6 - .4 * i, n=6, r=.7, dur=1.5, abre=1.2, sube=.5, op=.5, s=40 + i) for i in range(4)]); fija(T, t0, (-3.5, 1.62, 1.15), (0, 1.72, .12), 40)
def b(T, D_):
    G = gente(T); X0 = XF + VEL * (FRENA - C[7]); off = dict(thral=0, sabio=.25, orcon=2.3, orca=3.0, trolon=4.1, trola=5.0); zz = dict(thral=.8, sabio=-.8, orcon=.9, orca=-.3, trolon=.6, trola=-.6); ps = lambda n, t: X0 + off[n] - VEL * (t - C[7])
    corre = lambda n, t0, t1, **h: G[n].plano(t0, t1, [[t0, ps(n, t0), zz[n]], [t1, ps(n, t1), zz[n], "l"]], 180, clip=[(t0, "Run", dict(vel=1.25, desde=.13 * list(off).index(n)))], **{"vuelco": [[t0, 0, -12]], **h})
    # 7 · pies
    t0, t1 = C[7], C[8]; [corre(n, t0, t1) for n in G]; corren(T, t0, t1, [(ps(n, t0), zz[n]) for n in G], VEL); xa, xb = ps("thral", t0) + 1.6, ps("thral", t1) + 1.6; mueve(T, t0, [(t0, (xa - .6, .34, 3.3), (xa, .42, 0), 46), (t1, (xb - .8, .34, 3.3), (xb + .3, .42, 0), 46, "l")])
    # 8 · «¿A dónde vamos?»
    t0, t1 = C[8], C[9]; v = V[8]; [corre(n, t0, t1, **({} if n != "thral" else dict(Jaw=S.habla(t0, 8), Head=[[t0, 0, 0, 0], [v + .35, 0, 0, 0], [v + .5, 0, -38, 4, "o"]], ojos=[[t0, 1, .8, 0, 0], [v + .5, 1.1, .8, 0, 0]]))) for n in G]; corren(T, t0, t1, [(ps(n, t0), zz[n]) for n in G], VEL, n0=100); xa, xb = ps("thral", t0), ps("thral", t1); mueve(T, t0, [(t0, (xa - 2.9, 1.5, 2.6), (xa + .1, 1.4, .3), 42), (t1, (xb - 2.6, 1.5, 2.3), (xb + .1, 1.42, .3), 41, "l")])
    # 9 · «No sé. Yo te sigo a ti.»
    t0, t1 = C[9], C[10]; v = V[9]; w = v + D[9] * .42
    for n in G:
        h = {}
        if n == "sabio": h = dict(Jaw=S.habla(t0, 9), Head=[[t0, 0, 0, 0], [v - .05, 0, 34, 0, "o"], [w, 0, 34, 0], [w + .12, 0, 44, -6, "o"]], ojos=[[t0, 1, .8, 0, 0], [v, 1, .8, 0, 0]], mL=[[t0, .3, 1.0, -.45, 0], [w - .02, .3, 1.0, -.45, 0], [w + .12, .55, 1.30, -.66, 1, "o"], [t1 - .25, .55, 1.30, -.66, 1], [t1, .3, 1.0, -.45, 0]])
        if n == "thral": h = dict(Head=[[t0, 0, -38, 4], [w + .3, 0, -38, 4], [w + .5, 0, 0, 6, "o"]], ojos=[[t0, 1.1, .8, 0, 0], [w + .5, 1.1, .8, 0, 0], [w + .62, 1.5, .45, 0, 0, "o"]], Jaw=[[t0, 0, 0, 0], [w + .62, 0, 0, 0], [w + .75, 0, 0, -10, "o"]])
        corre(n, t0, t1, **h)
    corren(T, t0, t1, [(ps(n, t0), zz[n]) for n in G], VEL, n0=200); xa, xb = ps("sabio", t0), ps("sabio", t1); mueve(T, t0, [(t0, (xa - 4.0, 1.65, -.15), (xa, 1.45, .0), 40), (t1, (xb - 3.6, 1.65, -.15), (xb, 1.5, .0), 39, "l")])
    # 10 · frenón y choque en fila
    t0, t1 = C[10], C[11]; f = FRENA; fin = {n: XF + .72 * i for i, n in enumerate(off)}
    for i, n in enumerate(G):
        s = f + .055 * i; x0 = ps(n, t0); G[n].plano(t0, t1, [[t0, x0, zz[n]], [s, fin[n] - (.25 if i == 0 else 0), zz[n] * .35, "l"], [s + .09, fin[n] - .34, zz[n] * .3, "o"], [s + .25, fin[n], zz[n] * .3, "s"]], 180, clip=[(t0, "Run", dict(vel=1.4)), (s, "Stand", dict(mez=.05))], vuelco=[[t0, 0, -14], [s - .02, 0, -14], [s + .07, 0, 24 if i == 0 else -30, "o"], [s + .25, 0, 6, "s"], [s + .38, 0, 0]], aplasta=[[s, 1], [s + .06, .82, "o"], [s + .18, 1.1], [s + .3, 1]], Head=[[s, 0, 0, 0], [s + .07, 0, 0, -24, "o"], [s + .24, 0, 0, 8], [s + .36, 0, 0, 0]], ojos=[[t0, 1, .8, 0, 0], [s, 1, .8, 0, 0], [s + .05, 1.5, .4, 0, 0, "o"]])
        T.polvo(dict(t=s, x=fin[n] - .3, y=T.a(fin[n], 0) + .1, z=.2, n=12, r=.6, dur=.7, abre=1.4, sube=.5, s=300 + i))
    mueve(T, t0, [(t0, (XF + 1.0, 1.35, 6.6), (XF + 3.2, 1.15, 0), 48), (f, (XF + .5, 1.3, 6.2), (XF + 1.6, 1.15, 0), 46, "l"), (t1, (XF + .5, 1.3, 5.9), (XF + 1.6, 1.15, 0), 46, "l")])
def c(T, D_):
    k = pj(T, "kaltunk"); G = gente(T); to = pj(T, "tomas"); P = dict(thral=(XF, .55), sabio=(XF + .15, -.75), orcon=(XF - 1.7, 1.7), orca=(XF - 2.0, .2), trolon=(XF - 1.5, -2.1), trola=(XF - 3.0, 1.0))
    def miran(t0, t1, fuera=()): [G[n].plano(t0, t1, P[n], [0, 0, 6, 0, -5, 3][i], clip=[(t0, "Stand", dict(desde=.6 * i))], ojos=(1, .8, 0, 0)) for i, n in enumerate(P) if n not in fuera]
    espera = lambda t0, t1, **h: k.plano(t0, t1, (0, 0), 180, **{"Head": (0, -34, -8), "ojos": (1.05, .8, 0, -.2), **h})
    # 11 · a lo lejos, Tomasgarcia sigue leyendo (por encima de los hombros)
    t0, t1 = C[11], C[12]; miran(t0, t1); espera(t0, t1); lee(T, to, t0, t1, -40, boca=False); mueve(T, t0, [(t0, (XF - 3.2, 2.35, -.35), (0, 1.25, .75), 30), (t0 + .35, (XF - 3.2, 2.35, -.35), (0, 1.25, .75), 30, "l"), (t0 + .55, (XF - 2.6, 2.3, -.25), (-1.2, 1.35, 1.1), 15, "o"), (t1, (XF - 2.5, 2.3, -.25), (-1.2, 1.35, 1.1), 14.5, "l")])
    # 12 · mueve los labios
    t0, t1 = C[12], C[13]; espera(t0, t1, mR=[[t0, .3, 1.0, .6, 1]]); lee(T, to, t0, t1, -40); mueve(T, t0, [(t0, (TX + 1.75, 1.72, TZ + 2.0), (TX + .30, 1.62, TZ + .24), 38), (t1, (TX + 1.6, 1.72, TZ + 1.85), (TX + .30, 1.66, TZ + .24), 37, "l")])
    # 13 · «¿Qué hace?»
    t0, t1 = C[13], C[14]; v = V[13]; miran(t0, t1, ("thral",)); G["thral"].plano(t0, t1, P["thral"], 0, Jaw=S.habla(t0, 13), Head=[[t0, 0, 0, 0], [v - .1, 0, 0, 0], [v + .05, 0, 0, -10, "o"], [t1 - .3, 0, 0, -10], [t1 - .15, 0, 30, -4, "o"]], ojos=[[t0, 1, .8, 0, 0], [v - .1, 1, .8, 0, 0], [v + .05, .72, .9, 0, 0, "o"]], vuelco=[[v - .1, 0, 0], [v + .1, 0, -9, "o"]]); x, z = P["thral"]; mueve(T, t0, [(t0, (x + 2.3, 1.72, z + .85), (x, 1.62, z), 38), (t1, (x + 2.0, 1.72, z + .7), (x, 1.64, z), 37, "l")])
    # 14 · «Está leyendo.» (los dos, con lástima)
    t0, t1 = C[14], C[15]; v = V[14]; miran(t0, t1, ("thral", "sabio")); e = q(v + D[14] + .06); G["thral"].plano(t0, t1, P["thral"], 0, Head=[[t0, 0, 30, -4], [e, 0, 30, -4], [e + .14, 0, 0, -8, "o"], [t1, 10, 0, -8]], ojos=[[t0, 1, .8, 0, 0], [e + .14, 1.15, .95, 0, 0]]); G["sabio"].plano(t0, t1, P["sabio"], 0, Jaw=S.habla(t0, 14, a=12), Head=[[t0, 0, 0, -6], [v, 0, -14, -6], [v + D[14] * .6, 0, -14, 2], [e, 0, 0, -10], [t1, -10, 0, -10]], ojos=[[t0, 1, .8, 0, -.2], [e, 1.1, .95, 0, -.2]], mL=[[t0, .3, 1.0, -.4, 0], [e - .1, .3, 1.0, -.4, 0], [e + .1, .42, 1.45, -.02, 1, "o"]]); fija(T, t0, (XF + 3.05, 1.72, -.1), (XF, 1.55, -.1), 42)
if __name__ == "__main__":
    SALTA[:] = [("kaltunk", HUYE + .28, C[6] + .5)]          # los únicos ojos saltones de la escena (Edson, 31-dic)
    [S.hace(globals()[x], x) for x in AV[0]]
