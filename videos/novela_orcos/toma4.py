# -*- coding: utf-8 -*-
"""Escena 4, «Ya vengo». python toma4.py <a|b|c> [alto] [sufijo]. Thralldos en (X, Z) mirando a la cámara (270 = hacia +z); toma c = de noche."""
from escenas import *; import wave
BD["valle_noche"] = dict(BD["valle"], luzSol=1.5, sol=[30, 44, 34], fondo="#141a30", amb=dict(sol=1.25, relleno=1.25, solTinte=0), cielo=dict(arriba="#0c1226", horizonte="#26345c", abajo="#141a30", nubes=0, nubeColor="#26345c"), nb=NB(.010, "#2a3a66", "#9fb8ff"), exp=1.35, luz=dict(clave=dict(color="#b8ccff", int=.95, ang=44), contra=dict(color="#8fb0ff", int=1.6, ang=205)))
S = Escena_(4, dict(a=(0, 9), b=(9, 14), c=(14, 23)), {5: .14, 6: .22, 19: .16})
with wave.open(O + "/audio/lineas/fila_3.wav") as _w: S.D[17] = _w.getnframes() / _w.getframerate()
S.V[17] = q(S.C[17] + .62); S.K[17] = "fila_3"; S.pl[17] = "DESCONOCIDO: Te dije que en el orco."
C, V, D = S.C, S.V, S.D; X, Z = -30.0, 2.0
CAEN = [q(C[i] + .10) for i in range(3)]; LETRERO = q(C[3] + .22); AUS = q(C[7] + .22); MUERDE = q(C[9] + .36); TOC = [q(C[10] + .16), q(C[15] + .55), q(C[20] + .16)]; DESPIERTA = q(C[18] + .30); CAE = q(C[21] + .10); LLEGA = q(C[16] + .85); DESMAYA = q(C[22] + 1.05)
P = dict(sabio=(X - 1.55, Z - .55), tomas=(X - 3.1, Z - 1.15), mio=(X + 1.55, Z - .75), curita=(X + 3.05, Z - 1.3)); AR = dict(thral=None, sabio="baston", tomas="daga", mio="hacha", curita=None)
DUERME = dict(sabio=(X - 3.3, Z - 2.7), tomas=(X - .9, Z - 3.3), mio=(X + 2.6, Z - 2.9), curita=(X + 4.9, Z - 2.3)); PU = (.16, 2.42, .50); GA = 1.35; LA, AT, AJ, OX = 88, .10, .05, -2.0                    # puño arriba
def gente(T): G = {k: pj(T, k, arma=a) for k, a in AR.items()}; return G
def jabali(T): return normal(T, T.actor("j", gltf=ON + "jabali.glb", esc=.92, borde=["#ffcf9a", .4], sombra=[.7, .6], ojos=dict(OJ.get("jabali", dict(p=[.8, .8, .12], r=.05)), brillo=.14, color="#dcdcd4"), centro=.45))
def resto(G, t0, t1, fuera=(), **h):
    for i, (k, p) in enumerate(P.items()):
        if k not in fuera: G[k].plano(t0, t1, p, 270, **{"clip": [(t0, "Stand", dict(desde=.7 * i))], **{n: (v(k, i) if callable(v) else v) for n, v in h.items()}})
def tieso(th, t0, t1, **h): th.plano(t0, t1, (X, Z), 285, **{"clip": [(t0, "Stand", dict(k=[[t0, .2]]))], "mR": [[t0, *PU, 1]], "Head": (0, 0, 2), "ojos": (1.05, .62, 0, .25), "Jaw": (0, 0, -8), **h})
def cae(a, t0, t1, tc, p, **h):
    "aparece cayendo de un brinco, se aplasta y rebota"
    a.plano(t0, t1, p, 270, **{"alza": [[t0, 2.6], [tc, 0, "i"], [tc + .1, 0], [tc + .22, .16, "o"], [tc + .34, 0, "i"]], "aplasta": [[t0, 1.15], [tc, 1.15], [tc + .06, .74, "o"], [tc + .2, 1.10], [tc + .36, 1]], **h})
def corre_cerro(T, ve, dx=-28, dz=-32, g=-45, e=1.7): cosa(T, "cerro", [[ve[0], X + dx, T.a(X + dx, Z + dz) - 2, Z + dz]], ve, e, [[ve[0], 0, g, 0]])
def cabezazo(j, t0, t1, H, x0=1.95, x1=1.38, z=.30, giro=180, **h):
    "el jabalí toma vuelo y le da a la espinilla en cada H"
    K = [[t0, X + x0, Z + z]]
    for t in H: K += [[t - .12, X + x0 + .16, Z + z, "s"], [t, X + x1, Z + z, "i"], [t + .26, X + x0, Z + z, "o"]]
    j.plano(t0, t1, [k for k in K if k[0] <= t1], giro, **h)
def a(T, D_):
    G = gente(T); th = G["thral"]; pie = dict(clip=[(C[0], "Stand", {})])
    # 0-2 · uno, dos y tres caen al grupo
    for n, k in enumerate(("tomas", "mio", "curita")):
        t0, t1 = C[n], C[n + 1]; tc = CAEN[n] + .08; x, z = P[k]; al = 2.35 if k != "curita" else 2.28; resto(G, t0, t1, (k, *{0: ("mio", "curita"), 1: ("curita",), 2: ()}[n])); th.plano(t0, t1, (X, Z), 285)
        cae(G[k], t0, t1, tc, (x, z), ojos=[[t0, 1.2, .6, 0, 0], [tc + .3, 1, .8, 0, 0]], Jaw=[[t0, 0, 0, -14], [tc + .3, 0, 0, -14], [tc + .5, 0, 0, 0]], **({} if n else dict(mR=[[t0, .3, 1.0, .5, 1], [tc + .5, .3, 1.0, .5, 1], [tc + .68, .2, 2.05, .75, 1, "o"], [tc + .86, .2, 2.05, .55, 1], [tc + 1.04, .2, 2.05, .8, 1]])))
        T.polvo(dict(t=tc, x=x, y=T.a(x, z) + .1, z=z + .1, n=14, r=.6, dur=.7, abre=1.5, sube=.4, s=n)); d = (-.5, .5, .4)[n]
        mueve(T, t0, [(t0, (x + d, 1.6, z + 4.4), (x, 1.35, z), 44), (tc, (x + d, 1.55, z + 4.1), (x, 1.3, z), 44, "l"), (tc + .12, (x + d * .8, 1.6, z + 3.1), (x, al - .55, z), 40, "o"), (t1, (x + d * .7, 1.6, z + 2.85), (x, al - .5, z), 40, "l")])
    # 3 · el letrero cae del cielo y los hace brincar
    t0, t1 = C[3], C[4]; L = LETRERO; br = lambda i: [[t0, 0], [L, 0], [L + .10, .34, "o"], [L + .22, 0, "i"]]; mira = [[t0, 0, 0, 0], [L - .06, 0, 0, 0], [L + .24, 0, 0, -8], [L + .42, 0, 0, 24, "o"]]; oj = [[t0, 1, .8, 0, 0], [L, 1.35, .45, 0, 0, "o"], [L + .42, 1.15, .7, 0, .6]]
    resto(G, t0, t1, alza=lambda k, i: br(i), Head=mira, ojos=oj); th.plano(t0, t1, (X, Z), 275, alza=br(0), Head=mira, ojos=oj); mueve(T, t0, [(t0, (X, 1.7, Z + 6.3), (X, 1.75, Z), 46), (L, (X, 1.7, Z + 6.1), (X, 1.75, Z), 46, "l"), (L + .1, (X, 1.75, Z + 6.7), (X, 2.0, Z), 50, "o"), (t1, (X, 1.75, Z + 6.4), (X, 2.0, Z), 50, "l")])
    T.polvo(*[dict(t=L + .2, x=X + 1.5 * i, y=T.a(X, Z) + .1, z=Z - .2, n=8, r=.6, dur=.6, abre=1.2, sube=.3, s=50 + i) for i in range(-2, 3)])
    # 4 · formación de héroes, a ras de suelo
    t0, t1 = C[4], C[5]; corre_cerro(T, (t0, t1)); POSE = dict(sabio=dict(mR=[[t0, .55, 1.5, .55, 1]], vuelco=(0, -6)), tomas=dict(mR=[[t0, .3, 2.1, .7, 1]]), mio=dict(mR=[[t0, .2, 2.3, .8, 1]], Jaw=(0, 0, -16)), curita=dict(mL=[[t0, .4, 1.0, -.55, 1]], mR=[[t0, .4, 1.9, .5, 1]]))
    for i, (k, p) in enumerate(P.items()): G[k].plano(t0, t1, p, [285, 292, 255, 248][i], clip=[(t0, "Stand", dict(desde=.5 * i))], ojos=(1, .62, 0, .2), Head=(0, 0, 8), **POSE[k])
    th.plano(t0, t1, (X, Z + .3), 272, clip=[(t0, "Stand", {})], mR=[[t0, .3, 1.0, .75, 1]], mL=[[t0, .3, 1.0, -.75, 1]], ojos=(1, .55, 0, .3), Head=(0, 0, 10), aplasta=[[t0, 1], [t0 + .3, 1.05]])
    mueve(T, t0, [(t0, (X + 2.7, .6, Z + 3.7), (X + .2, 1.55, Z - .3), 50), (t1, (X - 1.8, .55, Z + 3.9), (X - .1, 1.6, Z - .3), 50, "l")])
    # 5 · «Hoy, juntos…»
    t0, t1 = C[5], C[6]; v = V[5]; cH = dict(Head=lambda k, i: [[t0, 0, 0, 0], [v + .3, 0, [26, 30, -26, -30][i], 6]], ojos=(1.1, .9, 0, .2)); resto(G, t0, t1, **cH)
    th.plano(t0, t1, (X, Z), 285, clip=[(t0, "Stand", {})], mR=[[t0, .5, 1.1, .5, 1], [v + .02, .45, 1.2, .5, 1], [v + .18, *PU, 1, "o"]], mL=[[t0, .3, 1.0, -.6, 1]], Jaw=S.habla(t0, 5, a=18), Head=[[t0, 0, 0, -6], [v + .15, 0, 0, 12, "o"], [t1, 0, -8, 12]], ojos=(1, .62, 0, .4), aplasta=[[v, .95], [v + .16, 1.07, "o"], [v + .34, 1.02]])
    mueve(T, t0, [(t0, (X + 1.5, 1.25, Z + 4.0), (X, 1.65, Z), 44), (t1, (X + .75, 1.45, Z + 2.55), (X, 1.92, Z), 42, "l")])
    # 6 · «Ya vengo. Dos minutos.» (quieto)
    t0, t1 = C[6], C[7]; v = V[6]; resto(G, t0, t1, **cH); th.plano(t0, t1, (X, Z), 285, clip=[(t0, "Stand", dict(vel=.4))], mR=[[t0, *PU, 1]], mL=[[t0, .3, 1.0, -.6, 1]], Head=[[t0, 0, -8, 12], [t0 + .08, 0, -8, 12], [t0 + .2, 0, 0, -4, "o"], [v + .6, 0, 0, -4], [v + .72, 0, -16, 0, "o"]], Jaw=S.habla(t0, 6, a=11), ojos=[[t0, 1, .62, 0, .4], [t0 + .08, 1, .62, 0, .4], [t0 + .2, 1.15, .85, 0, 0, "o"], [v + .62, 1.15, .85, 0, 0], [v + .74, 1.15, .85, .55, 0, "o"]]); fija(T, t0, (X + .72, 1.72, Z + 2.35), (X + .02, 1.88, Z), 42)
    # 7 · «Ahora estás ausente»: se le apaga la mirada
    t0, t1 = C[7], C[8]; resto(G, t0, t1, **cH); u = AUS; tieso(th, t0, t1, ojos=[[t0, 1.15, .85, .55, 0], [u, 1.15, .85, .55, 0], [u + .08, 1.05, .62, 0, .25, "o"]], Head=[[t0, 0, -16, 0], [u, 0, -16, 0], [u + .1, 0, 0, 2, "o"]], Jaw=[[t0, 0, 0, 0], [u + .25, 0, 0, -8, "s"]]); mueve(T, t0, [(t0, (X + .6, 1.78, Z + 1.9), (X + .02, 1.80, Z), 40), (u, (X + .6, 1.78, Z + 1.88), (X + .02, 1.80, Z), 40, "l"), (u + .14, (X + .42, 1.82, Z + 1.45), (X + .02, 1.86, Z), 38, "o"), (t1, (X + .41, 1.82, Z + 1.40), (X + .02, 1.86, Z), 38, "l")])
    # 8 · tieso; los otros se miran
    t0, t1 = C[8], C[9]; tieso(th, t0, t1); resto(G, t0, t1, Head=lambda k, i: [[t0, 0, [26, 30, -26, -30][i], 6], [t0 + .35 + .08 * i, 0, [26, 30, -26, -30][i], 6], [t0 + .5 + .08 * i, 0, [-34, 40, 36, -38][i], 0, "o"]], ojos=(1.15, .95, 0, 0)); fija(T, t0, (X + .4, 1.6, Z + 5.5), (X, 1.5, Z), 46)
def b(T, D_):
    G = gente(T); th = G["thral"]; j = jabali(T); VE = lambda t0, t1, H, **h: resto(G, t0, t1, Head=lambda k, i: H, **h)
    # 9 · llega el jabalí y le pega en la espinilla
    t0, t1 = C[9], C[10]; m = MUERDE; tieso(th, t0, t1, vuelco=[[t0, 0, 0], [m, 0, 0], [m + .05, 5, 0, "o"], [m + .2, 0, 0]]); resto(G, t0, t1); j.plano(t0, t1, [[t0, X + 6.4, Z + 1.0], [m, X + 1.38, Z + .3, "l"], [m + .2, X + 1.9, Z + .3, "o"]], 188, clip=[(t0, "Run", dict(vel=2.2)), (m, "Stand", dict(mez=.08))], ojos=(1.25, .75, OX, 0), aplasta=[[m - .02, 1], [m + .05, .85, "o"], [m + .2, 1]]); T.polvo(*[dict(t=t0 + .06 * i, x=X + 6.4 - .84 * i, y=T.a(X, Z) + .08, z=Z + .9, n=5, r=.4, dur=.5, abre=.8, sube=.4, s=i) for i in range(6)], dict(t=m, x=X + .4, y=T.a(X, Z) + .4, z=Z + .4, n=10, r=.4, dur=.4, abre=1.4, sube=.4)); mueve(T, t0, [(t0, (X + 4.6, .75, Z + 4.4), (X + 3.6, .8, Z), 46), (m, (X + 2.0, .7, Z + 3.9), (X + .7, .85, Z), 46, "l"), (t1, (X + 1.9, .7, Z + 3.7), (X + .65, .85, Z), 46, "l")])
    # 10 · toc
    t0, t1 = C[10], C[11]; tieso(th, t0, t1, vuelco=[[TOC[0], 0, 0], [TOC[0] + .05, 4, 0, "o"], [TOC[0] + .2, 0, 0]]); resto(G, t0, t1); cabezazo(j, t0, t1, [TOC[0]], ojos=(1.25, .75, OX, 0)); mueve(T, t0, [(t0, (X + 1.0, .55, Z + 2.3), (X + .55, .55, Z), 40), (t1, (X + .95, .55, Z + 2.2), (X + .55, .55, Z), 40, "l")])
    # 11 · los cuatro miran al jabalí, miran al orco
    t0, t1 = C[11], C[12]; a_, b_ = t0 + .25, t0 + .72; tieso(th, t0, t1); lado = dict(sabio=1, tomas=1, mio=-1, curita=-1); resto(G, t0, t1, Head=lambda k, i: [[t0, 0, 20 * lado[k], 0], [a_, 0, 20 * lado[k], 0], [a_ + .12, 0, 34 * lado[k], -26, "o"], [b_, 0, 34 * lado[k], -26], [b_ + .12, 0, 30 * lado[k], 12, "o"]], ojos=lambda k, i: [[t0, 1, .8, 0, 0], [a_ + .1, 1.15, .95, 0, -.5], [b_, 1.15, .95, 0, -.5], [b_ + .12, 1.2, .95, 0, .4, "o"]]); cabezazo(j, t0, t1, [t0 + .5, t0 + 1.05], ojos=(1.25, .75, OX, 0)); fija(T, t0, (X + .3, 1.5, Z + 6.4), (X + .1, 1.25, Z), 46)
    # 12 · el sol cruza el cielo · 13 · la sombra gira y le crece hierba
    t0, t1 = C[12], C[14]; tieso(th, t0, t1); n = int((t1 - t0) / .2)
    cabezazo(j, t0, t1, [t0 + .2 * i + .14 for i in range(n)], x0=1.7, ojos=(1.25, .8, OX, 0))
    for i, (k, p) in enumerate(P.items()): s = t0 + .22 + .12 * i; G[k].plano(t0, t1, [[t0, *p], [s, *p], [s + .16, *DUERME[k], "s"]], 270, clip=[(t0, "Stand", dict(vel=3)), (s, "Run", dict(vel=2, mez=.03)), (s + .16, "SitGround", dict(mez=.06)), (s + .62, "Sleep", dict(mez=.1))])
    mueve(T, t0, [(t0, (X + 1.2, 1.3, Z + 6.2), (X + .3, 1.3, Z - .4), 48), (C[13] - .02, (X + 1.0, 1.3, Z + 5.8), (X + .3, 1.3, Z - .4), 48, "l")]); mueve(T, C[13], [(C[13], (X + 1.9, 2.7, Z + 3.9), (X + .35, .75, Z), 46), (t1, (X + 1.5, 2.6, Z + 3.6), (X + .35, .75, Z), 46, "l")]); hierba(T, C[13] + .06, t1)
def hierba(T, t, t1):
    for i, (n, dx, dz, e) in enumerate(((1, -.80, .30, .20), (2, -.45, -.60, .17), (1, .34, .50, .13), (3, -1.05, -.85, .26), (2, -.20, .66, .10), (3, .75, -1.0, .19))):
        y = T.a(X + dx, Z + dz); s = t + .07 * i; T.capa("cosa", gltf=OS + f"mata{n}.glb", esc=e, pos=[[t, X + dx, y - .03, Z + dz]], rot=[[t, 0, 70 * i, 0]], ve=[[s, t1]], estira=[[s, .05, .05, .05], [s + .14, 1.15, 1.3, 1.15, "o"], [s + .24, 1, 1, 1]] if t1 - t < 2 else [[s, 1, 1, 1]])
def c(T, D_):
    G = gente(T); th = G["thral"]; j = jabali(T); de = pj(T, "orcon", arma="maza"); d2 = pj(T, "trolon", arma="espada"); hierba(T, C[14] - 1, C[23])
    def duermen(t0, t1): [G[k].plano(t0, t1, DUERME[k], [250, 285, 262, 300][i], clip=[(t0, "Sleep", dict(desde=.6 * i))], ojos=(1, .05, 0, 0), Jaw=[[t0 + .5 * n, 0, 0, -9 * (n % 2)] for n in range(int((t1 - t0) / .5) + 2)]) for i, k in enumerate(P)]
    g = math.radians(285); px, pz = X + PU[0] * math.cos(g) + PU[2] * math.sin(g), Z - PU[0] * math.sin(g) + PU[2] * math.cos(g); ga = T.actor("gallina", gltf=OC + "gallina.glb", esc=GA, borde=["#ffe6c0", .5], centro=.3); AG = PU[1] + .06
    def PJ(t0, t1, vuela=None):
        "la gallina parada en el puño; con `vuela`, salta espantada"
        if vuela is None: ga.plano(t0, t1, (px, pz), 250, alza=[[t0, AG], [t1, AG]], clip=[(t0, "Stand", {})])
        else: u = vuela; ga.plano(t0, t1, [[t0, px, pz], [u, px, pz], [u + .62, px - 3.6, pz + .4, "s"]], [[t0, 250], [u, 250], [u + .1, 190, "o"]], alza=[[t0, AG], [u, AG], [u + .25, AG + .55, "o"], [u + .75, 0, "i"], [t1, 0]], clip=[(t0, "Stand", {}), (u, "Run", dict(vel=2.6, mez=.04))])
    # 14 · noche; un pájaro en el puño
    t0, t1 = C[14], C[15]; duermen(t0, t1); tieso(th, t0, t1); PJ(t0, t1); cabezazo(j, t0, t1, [t0 + .55], ojos=(1.2, .6, OX, 0)); mueve(T, t0, [(t0, (X + 1.0, 1.7, Z + 5.4), (X + .1, 1.7, Z), 44), (t1, (X + .95, 1.7, Z + 5.1), (X + .1, 1.7, Z), 44, "l")])
    # 15 · el jabalí pega sentado, agotado
    t0, t1 = C[15], C[16]; h = TOC[1]; duermen(t0, t1); tieso(th, t0, t1, vuelco=[[h, 0, 0], [h + .05, 2, 0, "o"], [h + .2, 0, 0]]); j.plano(t0, t1, [[t0, X + 1.75, Z + .3], [h - .2, X + 1.95, Z + .3], [h, X + 1.50, Z + .3, "i"], [h + .3, X + 1.75, Z + .3]], 180, clip=[(t0, "Stand", dict(vel=.5))], vuelco=[[t0, 0, 8], [h - .2, 0, 16], [h, 0, 2, "i"], [h + .35, 0, 8]], alza=[[t0, -.06], [t1, -.06]], Head=[[t0, 0, 0, -16], [h - .2, 0, 0, 8], [h, 0, 0, -22, "i"], [t1, 0, 0, -26]], ojos=[[t0, 1.2, .5, OX, -.2], [h - .2, 1.2, .6, OX, 0], [h + .3, 1.2, .4, OX, -.3]]); T.despues("gota", actor="j", lista=[dict(t=t0 + .1, dur=1.1, der=.24, arr=1.0, fre=.9, baja=.5, r=.085)]); mueve(T, t0, [(t0, (X + 1.5, 1.0, Z + 4.5), (X + .7, 1.0, Z), 44), (t1, (X + 1.4, 1.0, Z + 4.2), (X + .7, 1.0, Z), 44, "l")])
    # 16 · llega un desconocido corriendo · 17 · «Te dije que en el orco.»
    t0, t1 = C[16], C[17]; f = LLEGA; duermen(t0, t1); tieso(th, t0, t1); PJ(t0, t1); de.plano(t0, t1, (X - 1.95, Z + .85), 200, clip=[(t0, "Stand", {})], Head=[[t0, 0, 0, 0]], ojos=(1, .6, 0, 0)); cabezazo(j, t0, t1, [], x0=1.72, x1=1.50, vuelco=(0, 7), Head=(0, 0, -24), alza=[[t0, -.06], [t1, -.06]], ojos=(1.2, .42, OX, -.1)); d2.plano(t0, t1, [[t0, X - 9.0, Z + 1.3], [f, X - 4.25, Z + 1.1, "l"], [f + .15, X - 4.0, Z + 1.1, "o"]], 0, clip=[(t0, "Run", dict(vel=1.7)), (f, "Stand", dict(mez=.06))], vuelco=[[t0, 0, -14], [f - .02, 0, -14], [f + .08, 0, 18, "o"], [f + .24, 0, 0]], Jaw=(0, 0, -10)); T.polvo(*[dict(t=t0 + .12 * i, x=X - 9 + .85 * i, y=T.a(X - 9 + .85 * i, Z + 1.2) + .08, z=Z + 1.2, n=5, r=.4, dur=.5, abre=.8, color="#58545f", sube=.4, s=i) for i in range(7)]); mueve(T, t0, [(t0, (X - 4.6, 1.7, Z + 6.6), (X - 4.6, 1.35, Z), 46), (f, (X - 1.5, 1.7, Z + 6.0), (X - 1.3, 1.4, Z), 44, "s"), (t1, (X - 1.45, 1.7, Z + 5.9), (X - 1.3, 1.4, Z), 44, "l")])
    t0, t1 = C[17], C[18]; v = V[17]; e = q(v + D[17]); duermen(t0, t1); tieso(th, t0, t1); PJ(t0, t1); cabezazo(j, t0, t1, [e + .1], x0=1.72, x1=1.50, vuelco=(0, 7), Head=(0, 0, -24), alza=[[t0, -.06], [t1, -.06]], ojos=(1.2, .42, OX, -.1))
    d2.plano(t0, t1, (X - 4.0, Z + 1.1), 0, clip=[(t0, "Stand", {})], mL=[[t0, .5, 1.3, -.7, 1], [t0 + .15, .6, 1.8, -.9, 1, "o"], [t0 + .45, .6, 1.8, -.9, 1], [t0 + .6, .3, 1.0, -.5, 1]], Head=[[t0, 0, -10, 0], [e - .5, 0, -10, 0], [e - .35, 0, -14, 14, "o"]], ojos=[[t0, 1, .8, 0, 0], [e - .35, 1, .8, 0, .3]], Jaw=[[t0, 0, 0, -10], [t0 + .5, 0, 0, 0]])
    de.plano(t0, t1, (X - 1.95, Z + .85), 200, clip=[(t0, "Stand", {})], Jaw=S.habla(t0, 17), Head=[[t0, 0, 0, 0], [v, 0, 0, 0], [v + .15, 0, 8, 6, "o"]], ojos=(1, .55, 0, 0), mL=[[t0, .3, 1.0, -.5, 1], [v + .7, .3, 1.0, -.5, 1], [v + .9, -.25, 1.45, -.72, 1, "o"], [t1, -.25, 1.45, -.72, 1]]); fija(T, t0, (X - 1.5, 1.7, Z + 6.0), (X - 1.3, 1.40, Z), 44)
    # 18 · «Ya no estás ausente»
    t0, t1 = C[18], C[19]; u = DESPIERTA; duermen(t0, t1); cabezazo(j, t0, t1, [], x0=1.95, vuelco=(0, 7), Head=(0, 0, 4), alza=[[t0, -.06], [t1, -.06]]); PJ(t0, t1, u)
    tieso(th, t0, t1, ojos=[[t0, 1.05, .62, 0, .25], [u, 1.05, .62, 0, .25], [u + .05, 1.05, .02, 0, 0], [u + .14, 1.4, 1.0, 0, 0, "o"], [u + .4, 1.1, .85, 0, 0]], aplasta=[[u, 1], [u + .1, 1.06, "o"], [u + .25, 1]], Head=[[t0, 0, 0, 2], [u, 0, 0, 2], [u + .12, 0, 0, 8, "o"], [u + .4, 0, 0, 0]]); mueve(T, t0, [(t0, (X + .7, 1.95, Z + 3.7), (X - .15, 2.1, Z), 42), (u, (X + .7, 1.95, Z + 3.6), (X - .15, 2.1, Z), 42, "l"), (u + .14, (X + .5, 1.84, Z + 1.75), (X + .02, 1.86, Z), 40, "o"), (t1, (X + .5, 1.84, Z + 1.7), (X + .02, 1.86, Z), 40, "l")])
    # 19 · «Ya. ¿De qué me perdí?»
    t0, t1 = C[19], C[20]; v = V[19]; duermen(t0, t1); cabezazo(j, t0, t1, [], x0=1.95, vuelco=(0, 7), Head=(0, 0, 4), alza=[[t0, -.06], [t1, -.06]]); th.plano(t0, t1, (X, Z), 285, clip=[(t0, "Stand", {})], mR=[[t0, *PU, 1], [v, *PU, 1], [v + .25, .35, 1.1, .55, 1, "s"]], Jaw=S.habla(t0, 19), Head=[[t0, 0, 0, 0], [v + .5, 0, 0, 0], [v + .65, 0, 30, 4, "o"], [v + 1.05, 0, 30, 4], [v + 1.2, 0, -30, 4, "o"]], ojos=[[t0, 1.1, .85, 0, 0], [v + .65, 1.15, .9, 0, 0]]); mueve(T, t0, [(t0, (X + .6, 1.7, Z + 2.9), (X, 1.7, Z), 42), (t1, (X + .5, 1.7, Z + 2.6), (X, 1.72, Z), 42, "l")])
    # 20 · toc
    t0, t1 = C[20], C[21]; h = TOC[2]; duermen(t0, t1); th.plano(t0, t1, (X, Z), 285, clip=[(t0, "Stand", dict(k=[[t0, .2]]))]); cabezazo(j, t0, t1, [h], x0=1.72, x1=1.50, vuelco=(0, 7), Head=(0, 0, -24), alza=[[t0, -.06], [t1, -.06]], ojos=(1.2, .5, OX, 0)); fija(T, t0, (X + 1.3, 1.0, Z + 4.3), (X + .65, 1.0, Z), 44)
    # 21 · se desploma tieso
    t0, t1 = C[21], C[22]; k = CAE; duermen(t0, t1); th.plano(t0, t1, (X, Z), 285, clip=[(t0, "Stand", dict(k=[[t0, .2]]))], vuelco=[[t0, 0, 0], [k, 0, 0], [k + .34, LA, 0, "i"], [k + .42, LA * .91, 0, "o"], [k + .5, LA, 0, "i"]], alza=[[t0, 0], [k + .34, AT, "i"]], ojos=[[t0, 1.3, .9, 0, 0], [k + .34, 1.3, .9, 0, 0], [k + .4, 1, .02, 0, 0]], mR=[[t0, .25, 1.0, .6, 1], [k + .3, .15, 1.9, 1.0, 1, "o"]], mL=[[t0, .25, 1.0, -.6, 1], [k + .3, .15, 1.9, -1.0, 1, "o"]]); cabezazo(j, t0, t1, [], x0=1.72, x1=1.50, vuelco=(0, 7), Head=(0, 0, -24), alza=[[t0, -.06], [t1, -.06]], ojos=[[t0, 1.2, .5, OX, 0], [k + .3, 1.5, .95, OX, .1, "o"]]); T.polvo(dict(t=k + .33, x=X - .1, y=T.a(X, Z) + .1, z=Z - 1.0, n=20, r=1.1, dur=.8, abre=1.8, color="#58545f", sube=.5)); mueve(T, t0, [(t0, (X + 3.6, 1.1, Z + 4.2), (X + .3, .95, Z - .3), 46), (t1, (X + 3.4, 1.1, Z + 4.0), (X + .3, .85, Z - .3), 46, "l")])
    # 22 · el jabalí festeja y se desmaya
    t0, t1 = C[22], C[23]; k = DESMAYA; duermen(t0, t1); th.plano(t0, t1, (X, Z), 285, clip=[(t0, "Stand", dict(k=[[t0, .2]]))], vuelco=(LA, 0), alza=[[t0, AT], [t1, AT]], ojos=(1, .02, 0, 0), mR=[[t0, .15, 1.9, 1.0, 1]], mL=[[t0, .15, 1.9, -1.0, 1]])
    j.plano(t0, t1, (X + 2.25, Z + .5), [[t0, 215], [t0 + .15, 235, "o"]], vuelco=[[t0, 0, 0], [t0 + .12, 0, 42, "o"], [t0 + .3, 0, 0, "i"], [t0 + .42, 0, 48, "o"], [t0 + .6, 0, 0, "i"], [t0 + .72, 0, 52, "o"], [k, 0, 46], [k + .24, 96, 0, "i"], [k + .32, 86, 0, "o"], [k + .4, 94, 0, "i"]], alza=[[t0, 0], [t0 + .12, .35, "o"], [t0 + .3, 0, "i"], [t0 + .42, .4, "o"], [t0 + .6, 0, "i"], [t0 + .72, .42, "o"], [k - .1, .1], [k + .24, AJ, "i"]], ojos=[[t0, 1.4, 1, OX * .6, .2], [k - .1, 1.4, 1, OX * .6, .2], [k + .05, 1.3, .1, 0, 0, "o"]], Head=[[t0, 0, 0, 12], [k, 0, 0, 12], [k + .24, 0, 0, -10]]); T.polvo(dict(t=k + .24, x=X + 2.25, y=T.a(X + 2.25, Z) + .1, z=Z + .5, n=14, r=.7, dur=.7, abre=1.4, color="#58545f", sube=.4)); fija(T, t0, (X + 2.6, 1.1, Z + 5.8), (X + 1.05, 1.15, Z), 45)
def parche(x):
    "b: el sol cruza el cielo entre 12 y 14 · c: luna"
    al = int(sys.argv[1]) if len(sys.argv) > 1 else 1080; su = sys.argv[2] if len(sys.argv) > 2 else ("_p" if al < 1080 else ""); f = f"{O}/toma/e4{x}{su}.json"; d = json.load(open(f, encoding="utf-8")); p = next(k for k in d["capas"] if k["tipo"] == "pro")
    if x == "b":
        t0, t1 = C[12], C[14]; n = 12; A = [(t0 + (t1 - t0) * i / n, math.radians(28 + 134 * i / n)) for i in range(n + 1)]; p["sol"] = [[0, d["sol"]], [t0 - .02, d["sol"], "h"]] + [[round(t, 3), [round(-70 * math.cos(a), 2), round(70 * math.sin(a) * .8 + 6, 2), 34], "l"] for t, a in A]; d["noche"] = [[0, 0], [t0 + .5, 0], [t1, .75, "i"]]
    else: d["noche"] = [[0, .8]]
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False)
if __name__ == "__main__":
    SALTA[:] = [("thral", DESPIERTA, DESPIERTA + .7)]          # los únicos ojos saltones de la escena (Edson, 31-dic)
    for x in AV[0]:
        S.hace(globals()[x], x, luz="valle_noche" if x == "c" else None)
        if x in "bc": parche(x)
