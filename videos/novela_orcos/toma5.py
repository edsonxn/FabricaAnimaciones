# -*- coding: utf-8 -*-
"""Escena 5, «Peones vagos». python toma5.py <a|b|c> [alto] [sufijo]. Zog en (X, ZZ) recargado en el tronco; el tajo en (X + 1.75, .9)."""
from escenas import *
S = Escena_(5, dict(a=(0, 8), b=(8, 15), c=(15, 23)), {2: .12, 4: .28, 5: .22, 6: .24, 7: 1.52, 11: .15, 12: .16, 13: .14, 14: .70, 20: .28})
C, V, D = S.C, S.V, S.D; X, ZZ = 1.6, -.35; TX, TZ = X + 1.85, .9; W0 = (TX - 1.32, .9)
POC = q(C[3] + .14); POC2 = q(C[21] + .14); HACHA = [q(C[8] + .2), q(C[9] + .22), q(C[11] + .55), q(C[11] + 1.55), q(C[12] + .30), q(C[12] + 1.2)]; LENA = [q(C[10] + .06 + .09 * i) for i in range(6)]
VOLTEA = q(C[7] + .55); SOPLA = q(C[17] + .28); ENTREGA = q(C[18] + .75); CAE = q(C[19] + .12); LLEGA = q(C[20] + .5); GAR = "cachiporra"; ASE = "#ecca92"
CERR = (1, .5, 0, 0, 1)
def esc(T, t0, t1, tajo=True, lena=0):
    "tronco, tajo y pila"
    cosa(T, "tocon", [[t0, X - .05, T.a(X, ZZ - 1.1) - .15, ZZ - 1.15]], (t0, t1), .36, [[t0, 0, 40, 0]], u=OC)
    if tajo: cosa(T, "tajo", [[t0, TX, T.a(TX, TZ) - .02, TZ]], (t0, t1), 1.15)
    for i in range(lena): raja(T, i, t0, t1)
def sitio(i): f = (0, 1, 2, 3, 0, 1, 2, 0, 1, 0)[i % 10]; n = (0, 0, 0, 0, 1, 1, 1, 2, 2, 3)[i % 10]; return TX + 1.5 + .30 * f + .15 * n, .10 + .21 * n, TZ - .5
def raja(T, i, t0, t1, cae=None):
    x, y, z = sitio(i); y += T.a(x, z); r = [[t0, 90, 12 * math.sin(i * 2.3), 90]]
    cosa(T, "raja", [[t0, x, y, z]] if cae is None else [[cae - .16, x - .1, y + 1.5, z + .1], [cae, x, y, z, "i"], [cae + .05, x, y + .07, z, "o"], [cae + .1, x, y, z, "i"]], (t0 if cae is None else cae - .16, t1), 1.25, r)
def leno(T, t0, H, t1):
    "el leño espera en el tajo y se parte en H"
    y = T.a(TX, TZ) + .56; cosa(T, "leno", [[t0, TX, y, TZ]], (t0, H), 1.05); g = T.a(TX, TZ) + .12
    for s in (-1, 1): cosa(T, "raja", [[H, TX + .05 * s, y + .3, TZ], [H + .16, TX + .55 * s, y + .75, TZ + .2 * s, "o"], [H + .4, TX + 1.05 * s, g, TZ + .35 * s, "i"]], (H, max(H + .42, t1)), 1.05, [[H, 0, 90 - 90 * s, 0], [H + .4, 200 * s, 90 - 90 * s, 90, "l"]])
    T.polvo(dict(t=H, x=TX, y=y + .15, z=TZ, n=12, r=.25, dur=.4, abre=1.6, sube=.5, color=ASE))
def tajea(t0, H, base=(.50, 1.20, .22)):
    "las dos manos suben el hacha y la clavan en el leño en cada H"
    R, L_, B_, F_ = [[t0, *base, 1]], [[t0, base[0] + .12, base[1] - .1, -.12, 1]], [[t0, 0, 0]], [[t0, 0, 0, 62]]; W = (.60, 1.0, .10)
    for h in H:
        a, b, d, e = max(t0 + .01, h - .34), max(t0 + .02, h - .10), h + .15, h + .42
        R += [[a, *base, 1], [b, .02, 2.45, .20, 1, "o"], [h, *W, 1, "i"], [d, *W, 1], [e, *base, 1, "s"]]; L_ += [[a, base[0] + .12, base[1] - .1, -.12, 1], [b, .06, 2.38, -.08, 1, "o"], [h, W[0] - .1, W[1] - .03, -.10, 1, "i"], [d, W[0] - .1, W[1] - .03, -.10, 1], [e, base[0] + .12, base[1] - .1, -.12, 1, "s"]]
        B_ += [[a, 0, 0], [b, 0, 9, "o"], [h, 0, -20, "i"], [d, 0, -20], [e, 0, 0]]; F_ += [[a, 0, 0, 62], [b, 0, 0, 118, "o"], [h, 0, 0, 14, "i"], [d, 0, 0, 14], [e, 0, 0, 62, "s"]]
    f = lambda K: [k for i, k in enumerate(K) if i == 0 or k[0] > K[i - 1][0] + 1e-4]; return dict(mR=f(R), mL=f(L_), vuelco=f(B_), f0=f(F_))
def zog(T, arma=None):
    a = json.load(open(O + "/npc/zog.adj.json")); z = pj(T, "zog", arma=arma); n = len(z.lleva); z.oj["parpado"] = "#8d8a35"; PZ = OJ["zog"]["p"]
    if arma: z.lleva[0].update(en=[0, -.02, 0], pos=[0, 0, 0], rot=[0, 0, 0]); z.bf[0] = (0, 0, 62)
    for i, e in enumerate((.55, .9, 1.25)): z.lleva.append(dict(gltf=OS + "chichon.glb", hueso="Head", esc=e, pos=[PZ[0] - .10, PZ[1] + .115, .03], rot=[0, 0, 12]))
    v = z.plano
    def plano(t0, t1, *q_, ch=2, **d):
        "ch = tamaño del chichón (None = sin chichón, lista = [(tamaño, desde, hasta)…])"
        for i in range(3): d[f"l{n + i}"] = [(a_, b_) for k, a_, b_ in ch if k == i] if isinstance(ch, list) else ch == i
        o = d.get("ojos") or (1, .8, 0, 0); o = [o] if isinstance(o[0], (int, float)) and len(o) < 6 else o
        def cinco(k, m): n_ = [x for x in k if not isinstance(x, str)]; return [*n_, *[0] * (m - len(n_)), *[x for x in k if isinstance(x, str)]]
        d["ojos"] = [[t0, *cinco(o[0], 5)]] if len(o) == 1 else [cinco(k, 6) for k in o]; return v(t0, t1, *q_, **d)
    z.plano = plano; return z
def ronca(t0, t1, u=.8, **h):
    N = int((t1 - t0) / u) + 2; return dict(dict(ojos=CERR, Jaw=[p for i in range(N) for p in ([t0 + u * i, 0, 0, 0], [t0 + u * (i + .5), 0, 0, -20])], aplasta=[p for i in range(N) for p in ([t0 + u * i, 1], [t0 + u * (i + .5), 1.05])], Head=[p for i in range(N) for p in ([t0 + u * i, 14, 6, -20], [t0 + u * (i + .5), 14, 6, -8])]), **h)
def a(T, _):
    z = zog(T); th = garrote(pj(T, "thral", arma=GAR)); Y = T.a(X, 0); s = lambda t: [(t, "SitGround", {})]
    # 0 · Zog ronca
    t0, t1 = C[0], C[1]; esc(T, t0, t1, False); z.plano(t0, t1, (X, ZZ), 285, clip=s(t0), ch=None, **ronca(t0, t1, .7)); mueve(T, t0, [(t0, (X + 1.7, Y + .75, 3.0), (X, Y + .8, ZZ), 44), (t1, (X + .85, Y + .85, 1.75), (X, Y + .95, ZZ), 40, "s")])
    # 1 · llega Thralldos girando la cachiporra
    t0, t1 = C[1], C[2]; esc(T, t0, t1, False); f = q(t0 + .62); z.plano(t0, t1, (X, ZZ), 285, clip=s(t0), ch=None, **ronca(t0, t1)); n = int((t1 - t0) / .05) + 1
    th.plano(t0, t1, [[t0, X - 5.6, .5], [f, X - 1.2, .35, "l"], [f + .1, X - 1.05, .35, "o"]], [[t0, 0], [f, 0], [f + .15, 25, "o"]], clip=[(t0, "Run", dict(vel=1.25)), (f, "Stand", dict(mez=.06))], vuelco=[[t0, 0, -8], [f - .05, 0, -8], [f + .06, 0, 12, "o"], [f + .2, 0, 0]], mR=[[t0 + .05 * i, .15 + .3 * math.cos(i * 1.15), 2.45 + .22 * math.sin(i * 1.15), .62, 1, "l"] for i in range(n)], ojos=(1.05, .8, 0, 0)); T.polvo(*[dict(t=t0 + .1 * i, x=X - 5.6 + .7 * i, y=Y + .08, z=.4, n=5, r=.4, dur=.45, abre=.8, sube=.4, s=i) for i in range(6)])
    mueve(T, t0, [(t0, (X - 3.4, Y + 1.5, 5.3), (X - 3.4, Y + 1.45, 0), 48), (f, (X - .4, Y + 1.4, 4.3), (X - .7, Y + 1.25, 0), 44, "s"), (t1, (X - .4, Y + 1.4, 4.2), (X - .6, Y + 1.25, 0), 44, "l")])
    # 2 · «¡Despierta, peón!»
    t0, t1 = C[2], C[3]; v = V[2]; e = q(t1 - .32); esc(T, t0, t1, False); z.plano(t0, t1, (X, ZZ), 285, clip=s(t0), ch=None, **ronca(t0, t1)); th.plano(t0, t1, (X - 1.05, .35), 25, Jaw=S.habla(t0, 2, a=24), vuelco=[[t0, 0, 0], [v, 0, 0], [v + .14, 0, -16, "o"], [e, 0, -14], [t1, 0, 6, "o"]], Head=[[t0, 0, 0, 0], [v + .1, 0, -18, 6, "o"], [t1, 0, -18, 2]], ojos=(1.3, .95, 0, -.2), mR=[[t0, -.15, 1.05, .8, 1], [e, -.15, 1.05, .8, 1], [t1, -.05, 2.55, .45, 1, "o"]], mL=[[t0, .3, 1.0, -.6, 1], [v + .1, .5, 1.45, -.85, 1, "o"]], aplasta=[[v, 1], [v + .12, 1.07, "o"], [v + .4, 1.02]])
    mueve(T, t0, [(t0, (X + 1.7, Y + 1.9, 2.8), (X - .7, Y + 1.4, .2), 44), (v, (X + 1.6, Y + 1.9, 2.7), (X - .7, Y + 1.4, .2), 44, "l"), (v + .14, (X + .85, Y + 1.95, 1.95), (X - .75, Y + 1.62, .2), 46, "o"), (t1, (X + .78, Y + 1.95, 1.85), (X - .75, Y + 1.66, .2), 46, "l")])
    # 3 · POC
    t0, t1 = C[3], C[4]; h = POC; esc(T, t0, t1, False); GO = lambda t0, h: dict(mR=[[t0, -.05, 2.55, .35, 1], [h, 1.0, 1.72, .12, 1, "i"], [h + .08, .85, 2.0, .16, 1, "o"]], vuelco=[[t0, 0, 8], [h, 0, -18, "i"], [h + .1, 0, -12]])
    z.plano(t0, t1, (X, ZZ), 285, clip=s(t0), ch=[(0, h + .06, t1)], aplasta=[[t0, 1], [h - .01, 1], [h + .04, .68, "o"], [h + .13, 1.14], [h + .22, 1]], ojos=[[t0, 1, .5, 0, 0, 1], [h, 1, .5, 0, 0, 1], [h + .05, 1.6, 1, 0, 0, 0, "o"]], Head=[[t0, 14, 6, -14], [h, 14, 6, -14], [h + .05, 0, 0, -30, "o"], [h + .16, 0, 0, 6]]); th.plano(t0, t1, (X - 1.05, .35), 35, ojos=(1.1, .8, 0, -.3), **poc(t0, h, .66, .93)); fija(T, t0, (X + 1.5, Y + 1.5, 2.85), (X - .3, Y + 1.28, ZZ), 44)
    # 4 · «¡Ay! ¿Por qué me pegas?»
    t0, t1 = C[4], C[5]; v = V[4]; esc(T, t0, t1, False); z.plano(t0, t1, (X, ZZ), 278, clip=s(t0), ch=[(0, t0, t0 + .35), (1, t0 + .35, t0 + .7), (2, t0 + .7, t1)], Jaw=S.habla(t0, 4, a=20), Head=[[t0, 0, 0, 8], [v + .5, 0, 0, 8], [v + .7, 0, 30, 14, "o"], [t1, 6, 30, 14]], ojos=[[t0, 1.45, 1, 0, 0], [v + .5, 1.3, .9, 0, 0], [v + .75, 1.2, .8, 0, .4]], mR=[[t0, .5, .7, .5, 1], [v + .05, .34, 1.28, .34, 1, "o"], [t1, .34, 1.24, .32, 1]], mL=[[t0, .5, .7, -.5, 1], [v + .7, .5, .7, -.5, 1], [v + .95, .75, .95, -.45, 1, "o"]], aplasta=[[t0 + .34, 1], [t0 + .4, 1.05], [t0 + .5, 1], [t0 + .69, 1], [t0 + .75, 1.06], [t0 + .86, 1]]); mueve(T, t0, [(t0, (X + .55, Y + 1.3, 2.0), (X, Y + 1.12, ZZ), 40), (t1, (X + .45, Y + 1.3, 1.7), (X, Y + 1.14, ZZ), 40, "l")])
    # 5 · «Es la misión.»
    t0, t1 = C[5], C[6]; v = V[5]; esc(T, t0, t1, False); z.plano(t0, t1, (X, ZZ), 285, clip=s(t0), Head=(0, 40, 16), ojos=(1.1, .8, 0, .3)); th.plano(t0, t1, (X - 1.25, .15), 318, Jaw=S.habla(t0, 5), mR=[[t0, .35, 1.0, .65, 1], [v, .35, 1.0, .65, 1], [v + .16, .45, 1.5, .85, 1, "o"], [t1 - .2, .45, 1.45, .85, 1], [t1, .35, 1.05, .65, 1]], mL=[[t0, .35, 1.0, -.65, 1], [v, .35, 1.0, -.65, 1], [v + .16, .45, 1.5, -.85, 1, "o"], [t1 - .2, .45, 1.45, -.85, 1], [t1, .35, 1.05, -.65, 1]], aplasta=[[v, 1], [v + .16, 1.05, "o"], [t1 - .2, 1.04], [t1, 1]], Head=[[t0, 0, 34, -14], [v + .16, 12, 34, -14, "o"]], ojos=(1, .7, 0, -.3)); fija(T, t0, (X - .2, Y + 1.5, 4.0), (X - .55, Y + 1.3, 0), 42)
    # 6 · «¿La leíste?»
    t0, t1 = C[6], C[7]; v = V[6]; esc(T, t0, t1, False); z.plano(t0, t1, (X, ZZ), 282, clip=s(t0), Jaw=S.habla(t0, 6), Head=[[t0, 0, 24, 12], [t0 + .25, 0, 24, 12], [v + .3, 10, 34, 8, "s"]], ojos=[[t0, 1.1, .8, .3, .2, 0], [t0 + .1, 1.1, .8, .3, .2, 0], [v + .1, 1.05, .7, .3, .1, .5, "o"]]); mueve(T, t0, [(t0, (X - .5, Y + 1.25, 1.85), (X, Y + 1.12, ZZ), 38), (t1, (X - .42, Y + 1.25, 1.25), (X, Y + 1.18, ZZ), 36, "s")])
    # 7 · los dos voltean despacio a la cámara. «Nadie la lee.»
    t0, t1 = C[7], C[8]; v = V[7]; u = VOLTEA; esc(T, t0, t1, False); z.plano(t0, t1, (X, ZZ), 285, clip=s(t0), Head=[[t0, 6, 38, 10], [u, 6, 38, 10], [u + .75, 0, -8, 4, "s"]], ojos=[[t0, 1.05, .7, .3, .1, .5], [u, 1.05, .7, .3, .1, .5], [u + .75, 1.05, .7, 0, -.1, .45]]); th.plano(t0, t1, (X - 1.25, .15), 318, Head=[[t0, 0, 34, -14], [u + .1, 0, 34, -14], [u + .9, 0, -42, -2, "s"]], ojos=[[t0, 1, .7, 0, -.3], [u + .1, 1, .7, 0, -.3], [u + .9, 1.05, .7, 0, 0]], Jaw=S.habla(t0, 7, a=11), mR=[[t0, .35, 1.05, .65, 1]], mL=[[t0, .3, .95, -.6, 1]]); fija(T, t0, (X - .55, Y + 1.5, 3.7), (X - .6, Y + 1.38, 0), 42)
def b(T, _):
    z = zog(T, "hacha"); th = pj(T, "thral", arma=GAR); Y = T.a(X, 0)
    def corta_(t0, t1, H, g=0, **h): d = tajea(t0, H); d.update(h); z.plano(t0, t1, W0, g, **d)
    # 8, 9 · dos hachazos
    t0, t1 = C[8], C[9]; h = HACHA[0]; esc(T, t0, t1); leno(T, t0, h, t1); corta_(t0, t1, [h], ojos=(1, .65, 0, -.3, .5)); th.plano(t0, t1, (X - 4, 0)); fija(T, t0, (TX + .7, Y + 1.15, TZ + 2.0), (TX - .1, Y + .85, TZ), 42)
    t0, t1 = C[9], C[10]; h = HACHA[1]; esc(T, t0, t1, lena=2); cosa(T, "cerro", [[t0, -17, T.a(0, 0), 0]], (t0, t1)); leno(T, t0, h, t1); corta_(t0, t1, [h], ojos=(1, .65, 0, -.3, .5)); th.plano(t0, t1, (X - 4, 0)); mueve(T, t0, [(t0, (TX + 1.5, Y + .4, TZ + 1.7), (TX - .7, Y + 1.35, TZ), 56), (t1, (TX + 1.3, Y + .4, TZ + 1.5), (TX - .7, Y + 1.25, TZ), 56, "l")])
    # 10 · la leña se apila sola
    t0, t1 = C[10], C[11]; esc(T, t0, t1, lena=4); [raja(T, 4 + i, t0, t1, L_) for i, L_ in enumerate(LENA)]; corta_(t0, t1, []); th.plano(t0, t1, (X - 4, 0)); sx = TX + 1.95; fija(T, t0, (sx + .5, Y + 1.7, TZ + 2.0), (sx, Y + .4, TZ - .4), 42)
    # 11 · Thralldos da la vuelta. «¿Y para qué es tanta madera?»
    t0, t1 = C[11], C[12]; cx, cz = TX - .3, TZ - .1; A0, A1 = 200, 20; n = 12; P = [(t0 + (t1 - t0) * i / n, math.radians(A0 + (A1 - A0) * i / n)) for i in range(n + 1)]
    esc(T, t0, t1, lena=10); leno(T, t0, HACHA[2], HACHA[2] + .45); leno(T, HACHA[2] + .5, HACHA[3], t1); corta_(t0, t1, HACHA[2:4], ojos=(1, .65, 0, -.3, .5)); R = 2.5; th.plano(t0, t1, [[t, cx + R * math.cos(g), cz - R * .62 * abs(math.sin(g)) - .3, "l"] for t, g in P], [[t0, 40], [q((t0 + t1) / 2), 0, "l"], [t1, -35, "l"]], clip=[(t0, "Walk", dict(vel=2.0))], Head=[[t0, 0, -20, -8], [q((t0 + t1) / 2), 0, -70, -8, "l"], [t1, 0, -84, -8, "l"]], Jaw=S.habla(t0, 11), ojos=(1.1, .85, 0, -.2), mL=[[t0, .3, 1.0, -.55, 1]]); mueve(T, t0, [(t0, (cx - 1.4, Y + 1.7, cz + 4.9), (cx - .4, Y + 1.15, cz - .3), 48), (t1, (cx + 1.9, Y + 1.7, cz + 4.7), (cx + .5, Y + 1.15, cz - .3), 48, "l")])
    # 12 · «Para hacer garrotes.» sin voltear
    t0, t1 = C[12], C[13]; H = HACHA[4:6]; esc(T, t0, t1, lena=10); leno(T, t0, H[0], H[0] + .4); leno(T, H[0] + .45, H[1], t1); corta_(t0, t1, H, Jaw=S.habla(t0, 12), ojos=(1, .65, 0, -.3, .5)); th.plano(t0, t1, (X + 3.6, -.9), 215, Head=(0, 0, -6), ojos=(1.1, .85, 0, 0)); mueve(T, t0, [(t0, (TX + .55, Y + 1.65, TZ + 2.15), (TX - .8, Y + 1.7, TZ), 40), (t1, (TX + .5, Y + 1.65, TZ + 1.95), (TX - .8, Y + 1.7, TZ), 40, "l")])
    # 13 · «¿Y para qué tantos garrotes?»
    t0, t1 = C[13], C[14]; v = V[13]; esc(T, t0, t1, lena=10); corta_(t0, t1, []); th.plano(t0, t1, (X + 3.3, -.2), 235, Jaw=S.habla(t0, 13), Head=[[t0, 0, 0, 0], [v + .5, 0, 0, -4], [v + .75, 16, 4, -4, "o"]], ojos=[[t0, 1.1, .8, 0, 0], [v + .5, 1.1, .8, 0, 0], [v + .75, 1.15, .55, 0, 0, "o"]], mR=[[t0, .4, 1.2, .55, 1], [v + .9, .4, 1.2, .55, 1], [v + 1.1, .55, 1.65, .45, 1, "o"]], mL=[[t0, .3, 1.0, -.55, 1]]); mueve(T, t0, [(t0, (X + 2.6, Y + 1.7, 2.7), (X + 3.2, Y + 1.72, -.2), 42), (t1, (X + 2.75, Y + 1.75, 1.8), (X + 3.2, Y + 1.82, -.2), 42, "l")])
    # 14 · «Para despertarme.» como si fuera obvio
    t0, t1 = C[14], C[15]; v = V[14]; esc(T, t0, t1, lena=10); corta_(t0, t1, [], 300, f0=(0, 0, 40), mR=[[t0, .42, .95, .42, 1]], mL=[[t0, .3, .9, -.5, 1]], Jaw=S.habla(t0, 14, a=11), Head=[[t0, 0, -34, 0], [t0 + .35, 0, -34, 0], [t0 + .5, 0, 26, 8, "o"], [t1, 0, 26, 8]], ojos=[[t0, 1, .7, 0, -.1, .5], [v + .88, 1, .7, 0, -.1, .5], [v + .95, 1, .7, 0, -.1, 1], [v + 1.05, 1, .7, 0, -.1, .5]]); th.plano(t0, t1, (X - 4, 0)); fija(T, t0, (W0[0] + .75, Y + 1.72, W0[1] + 2.2), (W0[0] + .05, Y + 1.75, W0[1]), 38)
def c(T, _):
    z = zog(T, "daga"); th = pj(T, "thral", arma=GAR); mi = garrote(pj(T, "mio", arma=GAR)); Y = T.a(X, 0); F = Fila(T, 40, armas=GAR); W1 = (X + .2, 2.2)
    gx = lambda t0, t1, K, r=((0, 0, 0, 0),): cosa(T, GAR, K, (t0, t1), 1.0, r, u=OC)
    # 15 · talla · 16 · lija · 17 · sopla
    fr = lambda d, y, l, g=278: (W1[0] + d * math.cos(math.radians(g)) + l * math.sin(math.radians(g)), Y + y, W1[1] - d * math.sin(math.radians(g)) + l * math.cos(math.radians(g)))
    for i, (p, u, dx) in enumerate(((15, .13, .22), (16, .09, .16))):
        t0, t1 = C[p], C[p + 1]; esc(T, t0, t1, lena=10); n = int((t1 - t0) / u) + 1; gx(t0, t1, [[t0, *fr(.66, 1.42, -.25)]], [[t0, 0, 98, 8]])
        z.plano(t0, t1, W1, 278, ojos=(1.05, .7, 0, -.6, .42), Head=(0, 0, -20), l0=i == 0, mL=[[t0, .60, 1.38, -.42, 1]], mR=[[t0 + u * k, .66, 1.52, .05 + dx * (k % 2), 1, "l"] for k in range(n + 1)]); T.polvo(*[dict(t=t0 + u * k, x=fr(.7, 1.45, .1)[0], y=Y + 1.42, z=fr(.7, 1.45, .1)[2], n=5, r=.10, dur=.35, abre=1.4, sube=.1, s=k + 20 * i, color=ASE) for k in range(n)]); fija(T, t0, (W1[0] + (.5, -.55)[i], Y + 1.8, W1[1] + 2.15), (W1[0] + .02, Y + 1.66, W1[1] + .3), (36, 34)[i])
    t0, t1 = C[17], C[18]; h = SOPLA; esc(T, t0, t1, lena=10); gx(t0, t1, [[t0, *fr(.66, 1.50, -.25)]], [[t0, 0, 98, 8]]); z.plano(t0, t1, W1, 278, l0=False, mL=[[t0, .60, 1.44, -.42, 1]], mR=[[t0, .60, 1.44, .42, 1]], Head=[[t0, 0, 0, -10], [h - .08, 0, 0, 6, "o"], [h, 0, 0, -16, "o"]], Jaw=[[t0, 0, 0, 0], [h - .05, 0, 0, -8], [t1, 0, 0, -8]], ojos=[[t0, 1.05, .7, 0, -.5, .4], [h - .1, 1.1, .8, 0, -.4, .2], [h, 1.05, .5, 0, 0, 1]], aplasta=[[t0, 1], [h - .06, 1.05, "o"], [h + .05, .97], [h + .3, 1]]); p = fr(.85, 1.6, .05); T.polvo(*[dict(t=h + .03 * k, x=p[0], y=p[1], z=p[2] + .1 * k, n=12, r=.22, dur=.6, abre=1.8, sube=.25, s=60 + k, color=ASE) for k in range(4)]); fija(T, t0, (W1[0] + .85, Y + 1.75, W1[1] + 2.3), (W1[0], Y + 1.68, W1[1] + .1), 40)
    # 18 · se lo entrega, conmovido
    t0, t1 = C[18], C[19]; e = ENTREGA; esc(T, t0, t1, lena=10); a_ = W1; b_ = (W1[0] - 2.15, W1[1]); ZG = W1[1] + .25; z.plano(t0, t1, a_, 180, l0=False, mR=[[t0, .45, 1.2, .3, 1], [e, .92, 1.16, .3, 1, "s"], [e + .3, .92, 1.16, .3, 1], [e + .55, .3, 1.5, .22, 1]], mL=[[t0, .45, 1.2, -.3, 1], [e, .92, 1.16, -.3, 1, "s"], [e + .3, .92, 1.16, -.3, 1], [e + .55, .3, 1.5, -.22, 1]], Head=[[t0, 0, 0, -12], [e, 8, 14, 2, "s"]], ojos=[[t0, 1.3, .9, 0, -.3], [e, 1.5, .95, OXZ, .2, "s"]]); th.plano(t0, t1, b_, 0, l0=False, mR=[[t0, .3, 1.0, .5, 1], [e, .85, 1.14, .3, 1, "s"], [e + .3, .60, 1.22, .3, 1]], mL=[[t0, .3, 1.0, -.5, 1], [e, .85, 1.14, -.3, 1, "s"], [e + .3, .60, 1.22, -.3, 1]], Head=[[t0, 0, 0, 0], [e + .3, 0, 0, -20], [e + .6, 0, -10, 4]], ojos=(1.2, .9, -.9, 0)); gx(t0, t1, [[t0, a_[0] - .70, Y + 1.46, W1[1] + .12], [e, a_[0] - 1.10, Y + 1.52, W1[1] + .12, "s"], [e + .12, a_[0] - 1.10, Y + 1.52, W1[1] + .12], [e + .3, b_[0] + .66, Y + 1.56, W1[1] + .12, "s"]], [[t0, 0, 12, 0]]); mueve(T, t0, [(t0, (W1[0] - .75, Y + 1.6, 5.9), (W1[0] - 1.05, Y + 1.4, 2.2), 42), (t1, (W1[0] - .8, Y + 1.6, 5.4), (W1[0] - 1.05, Y + 1.45, 2.2), 42, "l")])
    # 19 · se cae dormido como tabla
    t0, t1 = C[19], C[20]; k = CAE; esc(T, t0, t1, lena=10); DOR = dict(clip=[(t0, "Stand", dict(k=[[t0, .2]]))], l0=False, mR=[[t0, .12, .9, .42, 1]], mL=[[t0, .12, .9, -.42, 1]]); z.plano(t0, t1, W1, 180, vuelco=[[t0, 0, 0], [k, 0, 0], [k + .3, 0, 88, "i"], [k + .37, 0, 82, "o"], [k + .45, 0, 88, "i"]], alza=[[t0, 0], [k + .3, .27, "i"]], ojos=[[t0, 1.3, .9, 0, 0, .1], [k - .12, 1.3, .9, 0, 0, .35], [k, 1, .5, 0, 0, 1]], Jaw=[[k + .4, 0, 0, 0], [t1, 0, 0, -20]], **DOR); th.plano(t0, t1, b_, 0, l0=False, mR=[[t0, .55, 1.4, .3, 1]], mL=[[t0, .55, 1.4, -.3, 1]], Head=[[t0, 0, -10, 0], [k + .3, 0, -10, -26]], ojos=(1.25, .9, -.6, -.3)); gx(t0, t1, [[t0, b_[0] + .42, Y + 1.62, W1[1] + .05]], [[t0, 0, 12, 0]]); T.polvo(dict(t=k + .3, x=W1[0] + 1.0, y=Y + .1, z=W1[1], n=18, r=1.0, dur=.7, abre=1.8, sube=.5)); fija(T, t0, (W1[0] + .1, Y + .8, 6.1), (W1[0] + .1, Y + .95, 2.2), 48)
    # 20 · «¿Ya le pegaste? A mí también me lo piden.»
    t0, t1 = C[20], C[21]; v = V[20]; f = LLEGA; e = q(t1 - .3); M_ = (W1[0] + 1.75, 2.6); T_ = (W1[0] - .1, .7); AC = dict(clip=[(t0, "Stand", dict(k=[[t0, .2]]))], l0=False, mR=[[t0, .12, .9, .42, 1]], mL=[[t0, .12, .9, -.42, 1]], vuelco=(0, 88), alza=[[t0, .27], [t1, .27]]); esc(T, t0, t1, lena=10); r = ronca(t0, t1); r.pop("Head"); r.pop("aplasta"); z.plano(t0, t1, W1, 180, **AC, **r)
    th.plano(t0, t1, T_, 285, mL=[[t0, .3, 1.0, -.5, 1]], Head=[[t0, 0, 0, -10], [f, 0, 0, -10], [f + .2, 0, 24, 0, "o"], [v + 1.4, 0, 24, 0], [v + 1.7, 0, 24, -10]], ojos=(1.1, .85, .2, 0)); mi.plano(t0, t1, [[t0, M_[0] - 7, M_[1] - .6], [f, M_[0] - 3.4, M_[1] - .7, "l"], [f + .12, M_[0] - 3.2, M_[1] - .7, "o"]], [[t0, 0], [f + .1, 0], [f + .25, -12, "o"]], clip=[(t0, "Run", dict(vel=1.6)), (f, "Stand", dict(mez=.08))], vuelco=[[t0, 0, -8], [f - .04, 0, -8], [f + .08, 0, 12, "o"], [f + .22, 0, 0], [e, 0, 0], [t1, 0, 6, "o"]], Jaw=S.habla(t0, 20), Head=[[t0, 0, 0, 0], [f + .2, 0, 10, 0], [v + 1.2, 0, 10, 0], [v + 1.4, 0, 4, -14, "o"]], ojos=(1.1, .8, 0, 0), mR=[[t0, .2, 1.0, .72, 1], [v + 1.2, .2, 1.0, .72, 1], [v + 1.4, .3, 1.45, .85, 1, "o"], [e, .3, 1.45, .85, 1], [t1, -.05, 2.55, .45, 1, "o"]], mL=[[t0, .3, 1.0, -.6, 1], [v + .2, .3, 1.0, -.6, 1], [v + .4, .8, 1.15, -.4, 1, "o"], [v + 1.2, .8, 1.15, -.4, 1], [v + 1.5, .3, 1.35, -.2, 1, "o"]])
    mueve(T, t0, [(t0, (W1[0] - 1.2, Y + 1.6, 7.0), (W1[0] - 1.4, Y + 1.25, 1.8), 46), (f + .2, (W1[0] - .1, Y + 1.6, 6.8), (W1[0] - .1, Y + 1.2, 1.8), 46, "s"), (t1, (W1[0] - .1, Y + 1.6, 6.2), (W1[0] - .1, Y + 1.25, 1.8), 44, "l")])
    # 21 · POC
    t0, t1 = C[21], C[22]; h = POC2; esc(T, t0, t1, lena=10); AC = dict(AC, clip=[(t0, "Stand", dict(k=[[t0, .2]]))], mR=[[t0, .12, .9, .42, 1]], mL=[[t0, .12, .9, -.42, 1]], alza=[[t0, .27], [t1, .27]]); HX = W1[0] + 2.2; z.plano(t0, t1, W1, 180, aplasta=[[h - .01, 1], [h + .05, .86, "o"], [h + .18, 1.04], [h + .26, 1]], ojos=[[t0, 1, .5, 0, 0, 1], [h, 1, .5, 0, 0, 1], [h + .05, 1.6, 1, 0, 0, 0, "o"]], **AC); th.plano(t0, t1, T_, 285); mi.plano(t0, t1, (HX - .1, W1[1] + 1.15), 90, **poc(t0, h, .62, .70, a=27, b=-14, reb=.07)); fija(T, t0, (HX + 2.6, Y + 1.0, W1[1] - .5), (HX - .3, Y + .85, W1[1] + .5), 50)
    # 22 · la fila de cuarenta, todos con cachiporra
    t0, t1 = C[22], C[23]; esc(T, t0, t1, lena=10); AC = dict(AC, clip=[(t0, "Stand", dict(k=[[t0, .2]]))], mR=[[t0, .12, .9, .42, 1]], mL=[[t0, .12, .9, -.42, 1]], alza=[[t0, .27], [t1, .27]]); z.plano(t0, t1, W1, 180, ojos=(1.5, 1, 0, 0), **AC); th.plano(t0, t1, T_, 200, ojos=(1.3, .9, 0, 0), Head=(0, 0, 4)); mi.plano(t0, t1, (W1[0] + .7, 3.5), 100, mR=[[t0, .4, 1.8, .7, 1]]); F.plano(t0, t1, mR=lambda i: [[t0 + .3 * n + (i * .37) % .3, .35, 1.25 + .5 * (n % 2), .6, 1] for n in range(int((t1 - t0) / .3) + 2)]); mueve(T, t0, [(t0, (W1[0] + 4.0, Y + 1.5, 4.6), (W1[0] - .6, Y + .9, 1.6), 46), (t0 + .25, (W1[0] + 4.2, Y + 1.7, 4.8), (W1[0] - 1.0, Y + .9, 1.4), 46, "l"), (t0 + 1.25, (W1[0] + 7.4, Y + 4.8, 8.2), (W1[0] - 9, Y + .5, 0), 46, "s"), (t1, (W1[0] + 7.8, Y + 5.1, 8.5), (W1[0] - 9.6, Y + .5, 0), 46, "l")])
OXZ = 0
if __name__ == "__main__":
    SALTA[:] = [("zog", POC, POC + .6)]          # los únicos ojos saltones de la escena (Edson, 31-dic)
    for x in AV[0]: S.hace(globals()[x], x)
