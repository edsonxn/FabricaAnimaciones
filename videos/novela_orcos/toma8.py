# -*- coding: utf-8 -*-
"""Escena 8, «Jala nada más uno». python toma8.py <a|b|c|d> [alto]. Cueva: el grupo está en x ≈ 2 y mira a −x (giro 180); los diablillos llenan x −4…−19; Thralldos se queda colgado en HG."""
from escenas import *; import random
BD["cueva"] = dict(luzSol=.5, sol=[10, 40, 16], fondo="#1d1730", amb=dict(sol=2.3, relleno=3.4, solTinte=0), cielo=dict(arriba="#1d1730", horizonte="#33264a", abajo="#1d1730", nubes=0, nubeColor="#33264a"), nb=NB(.011, "#4a3a66", "#9a7ae0"), exp=1.42, luz=dict(clave=dict(color="#ffe2c4", int=.75, ang=44), contra=dict(color="#a07aff", int=1.8, ang=205)))
S = Escena_(8, dict(a=(0, 7), b=(7, 14), c=(14, 18), d=(18, 28), e=(28, 33)), {1: .16, 2: .14, 3: .20, 4: .16, 5: .18, 6: .10, 14: .75, 24: .20, 25: .16, 26: .14, 27: .18, 29: .16, 30: .62})
C, V, D = S.C, S.V, S.D; FU = (45, 45); G = dict(t=(1.0, 1.7), s=(2.5, .3), m=(2.7, 3.1), c=(4.0, 1.9), o=(3.7, -.9)); NOM = dict(t="thral", s="sabio", m="mio", c="curita", o="tomas"); ARM = dict(t="cachiporra", s="baston", m="hacha", o="daga")
R = random.Random(5); PD = [(-4.4, 1.7), (-6.3, 2.7), (-8.2, .9)] + [(-9.9 - 2.2 * (i // 4) + R.uniform(-.4, .4), -2.4 + 2.4 * (i % 4) + 1.1 * (i // 4 % 2) + R.uniform(-.4, .4)) for i in range(17)]; ED = [.66 + .06 * R.random() for _ in PD]
HG = (-5.5, 1.6); AL = 2.7; PEGA = q(C[7] + .12); VOLT = [q(C[8] + .16), q(C[9] + .10), q(C[10] + .06)]; OLA = [q(C[11] + .06 + .95 * min(1, (-x - 4) / 15)) for x, _ in PD]; DESC = q(C[15] + .10); ESTR = (1.4, .5); VUELVE = q(C[29] + .10); POC = [q(C[32] + t) for t in (.18, .42, .66)]
V17 = dict(s=q(C[17] + .45), m=q(C[17] + 2.35), c=q(C[17] + 3.95)); KO = q(C[17] + 4.55)
ROJ = "#6a5a72"
def elenco(T, quien="tsmco"):
    r = {}
    for k in quien: r[k] = pj(T, NOM[k], arma=ARM.get(k))
    if "t" in r: r["t"].lleva.append(dict(gltf=OC + "gorro.glb", hueso="Head", esc=1.22, pos=[.17, 2.36, 0], rot=[0, 0, 0], base=True))
    if "c" in r: r["c"].lleva.append(dict(gltf=OS + "agua.glb", hueso="HandR", esc=.8, en=[0, -.02, 0], base=False)); r["c"].bf[0] = (0, 0, 0)
    if "o" in r: r["o"].oj["parpado"] = "#2f6fa8"
    return r
def diablos(T, n=20): return [normal(T, T.actor(f"d{i}", gltf=OC + "diablillo.glb", esc=ED[i], borde=["#ff9a6a", .5], sombra=[.42, .5], ojos=dict(p=[.225, 1.85, .085], r=.047, brillo=.35, color="#ffe14a"))) for i in range(n)]
def fuera(L, t0, t1): [x.plano(t0, t1, FU) for x in (L.values() if isinstance(L, dict) else L)]
def aca(I, t0, t1, giro=180, quien=None, **h):
    "los diablillos en su lugar"
    for i, d in enumerate(I):
        if quien is None or i in quien: d.plano(t0, t1, PD[i], giro(i) if callable(giro) else giro, clip=[(t0, "Stand", dict(desde=(i * .77) % 2.6))], **{n: (v(i) if callable(v) else v) for n, v in h.items()})
        else: d.plano(t0, t1, FU)
def agaz(P, t0, t1, quien="tsmco", **h):
    "el grupo agazapado"
    for i, k in enumerate("tsmco"):
        if k in P: P[k].plano(t0, t1, G[k] if k in quien else FU, 180, clip=[(t0, "Stand", dict(desde=.6 * i, vel=.8))], vuelco=(0, -7), aplasta=(.95,), **{"Head": (0, 0, 6), "ojos": (1.1, .8, 0, 0), **h})
def busto(T, t0, t1, p, y=1.62, d=2.5, dz=.45, fov=42, z=.25, dy=.12):
    x, zz = p; Y = T.a(x, zz); mueve(T, t0, [(t0, (x - d, Y + y + dy, zz + dz), (x, Y + y, zz), fov), (t1, (x - d + z, Y + y + dy, zz + dz * .9), (x, Y + y, zz), fov, "l")])
def a(T, _):
    P = elenco(T); I = diablos(T); t, s, m, c, o = (P[k] for k in "tsmco")
    # 0 · veinte, de espaldas
    t0, t1 = C[0], C[1]; aca(I, t0, t1); agaz(P, t0, t1); mueve(T, t0, [(t0, (6.0, 5.0, 2.4), (-6.0, .2, 1.4), 52), (t1, (4.2, 5.6, 2.0), (-8.6, 0, 1.2), 52, "s")])
    # 1 · «Con calma. Nada más uno.»
    t0, t1 = C[1], C[2]; v = V[1]; fuera(I, t0, t1); agaz(P, t0, t1, "smco"); t.plano(t0, t1, G["t"], 180, clip=[(t0, "Stand", dict(vel=.6))], vuelco=(0, -7), aplasta=(.95,), mL=[[t0, .42, 1.0, -.45, 1], [v, .42, 1.0, -.45, 1], [v + .2, .62, 1.18, -.42, 1, "o"], [v + .55, .62, 1.02, -.42, 1, "s"], [v + .8, .62, 1.18, -.42, 1, "s"], [v + 1.25, .62, 1.10, -.42, 1], [v + 1.45, .66, 1.52, -.52, 1, "o"]], mR=[[t0, .35, .95, .5, 1]], Jaw=S.habla(t0, 1, a=10), Head=[[t0, 0, 0, 2], [v + .3, 0, 22, 2, "s"], [v + 1.2, 0, 22, 2], [v + 1.4, 0, 0, 0, "s"]], ojos=[[t0, 1.1, .75, .4, 0], [v + 1.2, 1.1, .75, .4, 0], [v + 1.4, 1.1, .75, 0, 0, "o"]]); busto(T, t0, t1, G["t"], 1.55, 2.6)
    # 2 · «¿Todos listos?»
    t0, t1 = C[2], C[3]; v = V[2]; fuera(I, t0, t1); agaz(P, t0, t1, "smco"); t.plano(t0, t1, G["t"], 200, clip=[(t0, "Stand", dict(vel=.6))], vuelco=(0, -5), aplasta=(.95,), mL=[[t0, .42, 1.0, -.45, 1]], mR=[[t0, .35, .95, .5, 1]], Jaw=S.habla(t0, 2, a=11), Head=[[t0, 0, 0, 2], [v, 0, 0, 2], [v + .2, 0, 40, 4, "o"], [v + .9, 0, 40, 4], [v + 1.15, 0, -34, 4, "s"]], ojos=[[t0, 1.1, .75, .5, 0], [v + .9, 1.1, .75, .5, 0], [v + 1.1, 1.1, .75, -.5, 0, "s"]]); busto(T, t0, t1, G["t"], 1.55, 2.3, -.35, 40)
    # 3 · Curita se sienta
    t0, t1 = C[3], C[4]; fuera(I, t0, t1); agaz(P, t0, t1, "smo"); c.plano(t0, t1, (1.4, 1.7), 180, clip=[(t0, "SitGroundDown", dict(vel=2.4)), (t0 + .42, "SitGround", {})], l0=True, mR=[[t0, .45, 1.1, .3, 1], [t0 + .4, .42, .95, .25, 1], [V[3] + .55, .40, .98, .34, 1, "s"]], mL=[[t0, .35, .9, -.35, 1]], Jaw=S.habla(t0, 3, a=11), Head=(0, 0, 0), ojos=(1, .72, 0, .1)); Y = T.a(1.4, 1.7); mueve(T, t0, [(t0, (-1.6, Y + 1.7, 2.3), (1.4, Y + 1.5, 1.7), 44), (t0 + .4, (-1.6, Y + 1.35, 2.3), (1.4, Y + .95, 1.7), 44, "s"), (t1, (-1.4, Y + 1.35, 2.25), (1.4, Y + .95, 1.7), 44, "l")])
    # 4 · «Listo.»
    t0, t1 = C[4], C[5]; v = V[4]; fuera(I, t0, t1); agaz(P, t0, t1, "co"); m.plano(t0, t1, G["m"], 180, clip=[(t0, "Stand", {})], mL=[[t0, .3, 1.0, -.6, 1], [v - .05, .3, 1.0, -.6, 1], [v + .12, .55, 1.50, -.55, 1, "o"]], Jaw=S.habla(t0, 4, a=15), Head=[[t0, 0, 0, 0], [v + .1, 0, 0, 8, "o"], [v + .3, 0, 0, 0, "s"]], ojos=(1.2, .7, 0, 0)); busto(T, t0, t1, G["m"], 1.72, 2.6)
    # 5 · «Tengo una duda.»
    t0, t1 = C[5], C[6]; v = V[5]; fuera(I, t0, t1); agaz(P, t0, t1, "c"); o.plano(t0, t1, G["o"], 180, clip=[(t0, "Stand", {})], mL=[[t0, .35, 1.2, -.5, 1], [v - .1, .35, 1.2, -.5, 1], [v + .08, .30, 2.45, -.55, 1, "o"], [t1, .30, 2.50, -.5, 1]], Jaw=S.habla(t0, 5, a=13), Head=(0, 0, 2), ojos=(1.2, .8, 0, .15)); busto(T, t0, t1, G["o"], 1.95, 2.9, .5, 44)
    # 6 · «¡Al ataque!»
    t0, t1 = C[6], C[7]; v = V[6]; fuera(I, t0, t1); agaz(P, t0, t1, "mco"); s.plano(t0, t1, G["s"], 180, clip=[(t0, "Stand", {})], mR=[[t0, .4, 1.2, .5, 1], [v, .4, 1.2, .5, 1], [v + .15, .15, 2.3, .55, 1, "o"]], mL=[[t0, .3, 1.0, -.5, 1], [v, .3, 1.0, -.5, 1], [v + .18, .42, 1.85, -.88, 1, "o"]], Jaw=S.habla(t0, 6, a=24), Head=[[t0, 0, 0, 0], [v + .12, 0, 0, 12, "o"]], ojos=[[t0, 1.1, .7, 0, 0], [v + .1, 1.35, .5, 0, .2, "o"]], aplasta=[[v - .06, .93], [v + .1, 1.07, "o"], [v + .3, 1]])
    x, z = G["s"]; Y = T.a(x, z); mueve(T, t0, [(t0, (x - 3.0, Y + 1.7, z + .5), (x, Y + 1.5, z), 44), (v, (x - 2.9, Y + 1.7, z + .5), (x, Y + 1.5, z), 44, "l"), (v + .18, (x - 2.2, Y + 1.65, z + .35), (x, Y + 1.65, z), 40, "o"), (t1, (x - 2.0, Y + 1.65, z + .3), (x, Y + 1.65, z), 40, "l")])
def b(T, _):
    P = elenco(T); I = diablos(T); t, s, m, c, o = (P[k] for k in "tsmco"); y = lambda i: float(T.a(*PD[i]))
    # 7 · bastonazo a uno
    t0, t1 = C[7], C[8]; h = PEGA; aca(I, t0, t1, quien=(0, 1, 2)); x, z = PD[0]; I[0].plano(t0, t1, (x, z), 180, vuelco=[[t0, 0, 0], [h, 0, 0], [h + .05, 0, -26, "o"], [t1, 0, -10]], aplasta=[[h, 1], [h + .05, .74, "o"], [t1, 1.05]]); fuera({k: P[k] for k in "tmco"}, t0, t1); s.plano(t0, t1, (x + 1.5, z + .1), 180, clip=[(t0, "Attack1H", dict(vel=2.2, desde=.25))], ojos=(1.2, .6, 0, 0)); T.polvo(dict(t=h, x=x + .1, y=y(0) + 1.1, z=z, n=12, r=.45, dur=.35, abre=1.5, sube=.4, color=ROJ)); fija(T, t0, (x - .3, y(0) + 1.5, z + 3.2), (x + .4, y(0) + 1.05, z), 40)
    # 8-10 · voltea uno, luego el de atrás, y el de atrás
    for n in range(3):
        t0, t1 = C[8 + n], C[9 + n]; u = VOLT[n]; x, z = PD[n]; aca(I, t0, t1, giro=lambda i: 0 if i < n else 180); fuera(P, t0, t1); I[n].plano(t0, t1, (x, z), [[t0, 180], [u, 180], [u + .10, 0, "o"]], clip=[(t0, "Stand", {})], ojos=[[t0, 1, .8, 0, 0], [u + .08, 1, .8, 0, 0], [u + .16, 1.6, .45, 0, 0, "o"]], aplasta=[[u, 1], [u + .1, 1.12, "o"], [u + .22, 1]]); Y = y(n)
        mueve(T, t0, [(t0, (x + 2.1, Y + 1.45, z + .35), (x, Y + 1.12, z), 40), (u + .06, (x + 2.1, Y + 1.45, z + .35), (x, Y + 1.12, z), 40, "l"), (u + .16, (x + 1.35, Y + 1.32, z + .2), (x, Y + 1.15, z), 38, "o"), (t1, (x + 1.28, Y + 1.32, z + .2), (x, Y + 1.15, z), 38, "l")])
    # 11 · y así hasta el fondo
    t0, t1 = C[11], C[12]; fuera(P, t0, t1); aca(I, t0, t1, giro=lambda i: 0 if i < 3 else [[t0, 180], [OLA[i], 180], [OLA[i] + .10, 0, "o"]], ojos=lambda i: (1.45, .5, 0, 0) if i < 3 else [[t0, 1, .8, 0, 0], [OLA[i] + .06, 1, .8, 0, 0], [OLA[i] + .16, 1.6, .5, 0, 0, "o"]], alza=lambda i: None if i < 3 else [[t0, 0], [OLA[i], 0], [OLA[i] + .08, .22, "o"], [OLA[i] + .18, 0, "i"]]); mueve(T, t0, [(t0, (-1.6, 1.7, 1.9), (-7, .6, 1.6), 50), (t1, (.3, 3.5, 1.9), (-9.5, .2, 1.4), 50, "s")])
    # 12 · las cinco caras
    t0, t1 = C[12], C[13]; fuera(I, t0, t1)
    for i, (k, p) in enumerate(dict(o=(2.2, -1.3), s=(1.6, .1), t=(1.2, 1.6), m=(1.7, 3.2), c=(2.6, 4.5)).items()): P[k].plano(t0, t1, p, 180 + (i - 2) * 5, clip=[(t0, "Stand", dict(k=[[t0, .3 * i]]))], ojos=[[t0, 1.1, .7, 0, 0], [t0 + .12 + .05 * i, 1.1, .7, 0, 0], [t0 + .24 + .05 * i, 1.45, .4, 0, 0, "o"]], Jaw=[[t0, 0, 0, 0], [t0 + .3, 0, 0, -12, "o"]])
    mueve(T, t0, [(t0, (-4.0, 1.95, 1.6), (1.6, 1.75, 1.6), 46), (t0 + .4, (-2.7, 1.95, 1.6), (1.6, 1.8, 1.6), 46, "o"), (t1, (-2.6, 1.95, 1.6), (1.6, 1.8, 1.6), 46, "l")])
    # 13 · Thralldos corre
    t0, t1 = C[13], C[14]; vr = 6.0; aca(I, t0, t1, quien=(), giro=0); fuera({k: P[k] for k in "smco"}, t0, t1); x0 = 3.6; t.plano(t0, t1, [[t0, x0, 1.7], [t1, x0 - vr * (t1 - t0), 1.7, "l"]], 180, clip=[(t0, "Run", dict(vel=.95))], mR=[[t0, .15, 2.05, .6, 1]], vuelco=(0, -8), Jaw=(0, 0, -14), ojos=(1.15, .55, 0, .15), Head=(0, 0, 8)); mueve(T, t0, [(t0, (x0 - 4.1, 1.1, 2.5), (x0, 2.0, 1.7), 50), (t1, (x0 - 3.9 - vr * (t1 - t0), .95, 2.4), (x0 - vr * (t1 - t0), 1.95, 1.7), 50, "l")])
    T.polvo(*[dict(t=t0 + .14 * i, x=x0 - vr * .14 * i, y=.2, z=1.7, n=6, r=.4, dur=.5, abre=.8, sube=.4, s=i, color=ROJ) for i in range(6)])
def cuelga(t, t0, t1, giro=180, **h):
    "colgado a media carga: ni la ropa se mueve"
    t.plano(t0, t1, HG, giro, **{"clip": [(t0, "Jump", dict(k=[[t0, .25]]))], "alza": [[t0, AL], [t1, AL]], "mR": [[t0, .10, 2.35, .62, 1]], "mL": [[t0, .55, 1.75, -.75, 1]], "vuelco": (0, -14), "Jaw": (0, 0, -24), "Head": (0, 0, 14), "ojos": (1.3, .5, 0, .1), **h})
def c(T, _):
    P = elenco(T); I = diablos(T); t, s, m, c_, o = (P[k] for k in "tsmco"); Y = float(T.a(*HG)); x, z = HG
    # 14 · salta en cámara lenta
    t0, t1 = C[14], C[15]; v = V[14]; fuera({k: P[k] for k in "smco"}, t0, t1); aca(I, t0, t1, giro=0, quien=(3, 4, 5, 6, 7, 8, 9, 10), ojos=(1.4, .6, 0, .3))
    t.plano(t0, t1, [[t0, x + 3.6, z], [t1, x, z, "o"]], 180, clip=[(t0, "Jump", dict(k=[[t0, 0], [t1, .25]]))], alza=[[t0, .15], [t1, AL, "o"]], mR=[[t0, .30, 1.7, .62, 1], [t0 + .8, .10, 2.35, .62, 1, "s"]], mL=[[t0, .3, 1.2, -.6, 1], [t0 + 1.0, .55, 1.75, -.75, 1, "s"]], vuelco=[[t0, 0, -2], [t1, 0, -14]], Jaw=[[t0, 0, 0, -6], [v, 0, 0, -10], [v + .25, 0, 0, -22, "s"], [v + .5, 0, 0, -12, "s"], [v + .8, 0, 0, -24, "s"]], Head=[[t0, 0, 0, 6], [t1, 0, 0, 14]], ojos=(1.3, .5, 0, .1))
    T.polvo(dict(t=t0 + .02, x=x + 3.6, y=T.a(x + 3.6, z) + .1, z=z, n=16, r=.7, dur=1.2, abre=1.5, sube=.4, color=ROJ)); N = 12; KC = []
    for i in range(N + 1): u = i / N; w = 1 - (1 - u) ** 3; g = u * u * (3 - 2 * u); KC.append((t0 + (t1 - t0) * u, (x - 1.4 - 2.2 * g, Y + 1.0 + 2.9 * g, z + 3.4 - 1.5 * g), (x + 3.6 * (1 - w), Y + .15 + (AL - .15) * w + 1.25 + .45 * g, z), 50 - 4 * g, "l"))
    mueve(T, t0, KC)
    # 15 · «Desconectado»
    t0, t1 = C[15], C[16]; fuera({k: P[k] for k in "smco"}, t0, t1); aca(I, t0, t1, giro=0, quien=(3, 4, 5, 6, 7, 8, 9, 10), ojos=(1.4, .6, 0, .3)); cuelga(t, t0, t1); u = DESC; mueve(T, t0, [(t0, (x - 3.6, Y + 3.9, z + 1.9), (x, Y + AL + 1.7, z), 46), (u, (x - 3.6, Y + 3.9, z + 1.9), (x, Y + AL + 1.7, z), 46, "l"), (u + .14, (x - 3.2, Y + 4.5, z + 1.1), (x - .75, Y + AL + 1.62, z), 38, "o"), (t1, (x - 3.1, Y + 4.5, z + 1.05), (x - .75, Y + AL + 1.62, z), 38, "l")])
    # 16 · colgado; uno lo mira desde abajo
    t0, t1 = C[16], C[17]; fuera({k: P[k] for k in "smco"}, t0, t1); fuera(I[3:], t0, t1); cuelga(t, t0, t1)
    for i, (dx, dz, g) in enumerate(((-2.2, .3, 0), (-1.2, 2.2, 60), (.2, -2.3, 280))): I[i].plano(t0, t1, (x + dx, z + dz), g, clip=[(t0, "Stand", dict(desde=.8 * i))], Head=[[t0, 0, 0, 24], [t0 + .55 + .1 * i, 0, 0, 24], [t0 + .75 + .1 * i, 16 * (-1) ** i, 0, 24, "o"]], ojos=(1.45, .55, 0, .5))
    fija(T, t0, (x - 8.2, Y + 1.9, z + .8), (x, Y + 2.3, z + .1), 46)
    # 17 · plano sin corte: abajo pasan todos
    t0, t1 = C[17], C[18]; cuelga(t, t0, t1); K = ((x - 8.6, Y + 2.3, z), (x, Y + 2.0, z), 50); fija(T, t0, *K)
    def cruza(a, ta, tb, xx, za, zb, clip="Run", vel=1., **h):
        "a cruza de za a zb en el carril xx entre ta y tb; antes y después no está"
        zb = za + (zb - za) * (min(tb, t1) - ta) / (tb - ta); ta, tb = max(ta, t0), min(tb, t1); a.plano(t0, ta, FU) if ta > t0 else None; N = 10; a.plano(ta, tb, [[ta + (tb - ta) * i / N, xx, za + (zb - za) * i / N, "l"] for i in range(N + 1)], 270 if zb > za else 90, clip=[(ta, clip, dict(vel=vel))], **h); a.plano(tb, t1, FU) if tb < t1 - .02 else None
    z0, z1 = -4.4, 7.6
    # Viejosabio en llamas y su cola
    ta = t0 + .15; cruza(s, ta, ta + 1.75, x - 2.0, z0, z1, vel=1.0, mR=[[ta + .12 * i, .35, 1.25 + .45 * (i % 2), .85, 1, "s"] for i in range(16)], mL=[[ta + .12 * i, .35, 1.70 - .45 * (i % 2), -.85, 1, "s"] for i in range(16)], Jaw=[[ta, 0, 0, -8]] + [[V17["s"] + .12 * i, 0, 0, -26 if i % 2 else -8, "l"] for i in range(9)], ojos=(1.45, .4, 0, 0), Head=(0, 24, 8)); T.despues("fx_lumbre", actor="sabio", ve=[ta, ta + 1.75], vel=[0, (z1 - z0) / 1.75])
    for j in range(6): cruza(I[j], ta + .28 + .15 * j, ta + 2.05 + .15 * j, x - 2.0 + (.7 if j % 2 else -.5), z0, z1, vel=1.5, ojos=(1.4, .6, 0, 0))
    # Miomio junta cosas con tres encima
    tb = t0 + 1.75; Q = ((tb + .55, 4.6), (tb + 1.30, 1.6), (tb + 2.05, .9)); ti, tf = tb - .55, tb + 3.5; W = [[ti, x + 1.6, 10.9]]; m.plano(t0, ti, FU)
    for h_, zz in Q: W += [[h_ - .22, x + 1.6, zz + .5, "l"], [h_ + .12, x + 1.6, zz + .2, "l"]]
    h3 = Q[2][0]; VA = [(h3 + .58, -7.0, 1.2), (h3 + .98, -8.0, -1.4), (tf, -8.3, -4.9)]; W += [[*w, "l"] for w in VA]   # sale por delante de Tomasgarcia, sin cruzarlo ni treparse a la roca
    GW = [[ti, 90], [h3 + .12, 90], [h3 + .27, 196, "s"], [h3 + .50, 196], [h3 + .66, 112, "s"], [tf, 95]]; m.plano(ti, tf, W, GW, clip=[(ti, "Run", dict(vel=.9))], vuelco=[p for h_, _ in Q for p in ([h_ - .24, 0, -4], [h_, 0, -38, "s"], [h_ + .2, 0, -4, "s"])], mL=[p for h_, _ in Q for p in ([h_ - .24, .4, 1.0, -.5, 1], [h_, .75, .30, -.1, 1, "s"], [h_ + .2, .5, 1.2, -.4, 1, "s"])], Jaw=[[ti, 0, 0, 0]] + [[V17["m"] + .13 * i, 0, 0, -15 if i % 2 else 0, "l"] for i in range(7)], ojos=(1.25, .6, 0, -.3), Head=(0, -30, 0)); m.plano(tf, t1, FU)
    for (h_, zz), n, e in zip(Q, ("garra", "piedra", "pata"), (.9, .55, .9)): cosa(T, n, [[t0, x + 1.5, T.a(x + 1.5, zz) + .15, zz - .35]], (t0, h_), e, [[t0, 0, 50, 0]]); T.fx("resplandor", x=x + 1.5, y=T.a(x + 1.5, zz) + .4, z=zz - .3, int=[[t0, 1.2], [h_, 1.2], [h_ + .05, 0]], color="#ffd98a", dist=2.5)
    for j in range(4):   # los cuatro lo siguen por el mismo camino
        re = .42 + .17 * j; dx, dz = ((.45, .1), (-.4, .25), (.35, -.1), (-.35, .1))[j]; wp = lambda u: [float(__import__("numpy").interp(u, [w[0] for w in W], [w[i] for w in W])) for i in (1, 2)]; ui = ti + re; n_ = int((t1 - ui) / .1); I[6 + j].plano(t0, ui, FU); I[6 + j].plano(ui, t1, [[ui + .1 * n, wp(ui + .1 * n - re)[0] + dx, wp(ui + .1 * n - re)[1] + dz, "l"] for n in range(n_ + 1)], [[g_[0] + re, *g_[1:]] for g_ in GW if g_[0] + re < t1], clip=[(ui, "Run", dict(vel=1.2))], ojos=(1.4, .6, 0, 0))
    # Curita con su agua, a paso de paseo
    tc = t0 + 2.75; zc = 8.0; cruza(c_, tc, t1, x - 2.4, zc, zc - 2.9 * (t1 - tc), clip="Walk", vel=1.15, l0=True, mR=[[tc, .52, 1.40, -.08, 1]], mL=[[tc, .3, 1.1, -.35, 1]], Jaw=[[tc, 0, 0, 0]] + [[V17["c"] + .12 * i, 0, 0, -12 if i % 2 else 0, "l"] for i in range(7)], ojos=(1, .72, 0, .2), Head=(0, -26, 0))
    for j in range(5): I[10 + j].plano(t0, tc, FU); a0 = .5 + j * 1.25; I[10 + j].plano(tc, t1, [[u, x - 2.4 + 1.75 * math.cos(a0 + 1.2 * (u - tc)), zc - 2.9 * (u - tc) + 1.7 * math.sin(a0 + 1.2 * (u - tc)) + .3, "l"] for u in [tc + .15 * n for n in range(int((t1 - tc) / .15) + 1)]], 90, clip=[(tc, "AttackUnarmed", dict(vel=1.5, desde=.2 * j))], ojos=(1.4, .6, 0, 0), alza=[[tc + .1 * j + .3 * n + d_, .5 * (d_ > .1 and d_ < .2), "l"] for n in range(9) for d_ in (0, .15, .29)])
    # Tomasgarcia le gana a uno con los ojos cerrados
    zt = z - 3.7; o.plano(t0, t1, (x + .2, zt), 270, clip=[(t0, "Attack1H", dict(vel=1.6))], ojos=(1.15, .7, 0, 0, 1), Head=(0, 20, 14)); dd = I[15]; dd.plano(t0, KO, (x + .2, zt + 1.35), 90, clip=[(t0, "AttackUnarmed", dict(vel=1.2))], ojos=(1.4, .6, 0, 0)); dd.plano(KO, t1, (x + .2, zt + 1.35), 90, clip=[(KO, "Death", dict(vel=2.4))], ojos=(1.4, .3, 0, 0)); fuera(I[16:], t0, t1)
    T.polvo(*[dict(t=t0 + .15 * i, x=x - 2 + .4 * (i % 3), y=Y + .1, z=z0 + (z1 - z0) * (.15 * i - .1) / 1.75, n=6, r=.5, dur=.7, abre=1.0, sube=.5, s=i, color=ROJ) for i in range(1, 17)], dict(t=KO, x=x + .2, y=Y + .9, z=zt + 1.1, n=12, r=.4, dur=.4, abre=1.4, sube=.4, color=ROJ))
def tendido(a, t0, t1, p, g, **h):
    "muerto en el piso"
    a.plano(t0, t1, p, g, **{"clip": [(t0, "Death", dict(k=[[t0, 9.]]))], "ojos": (1.1, .6, 0, .2), **h})
# 1-ene: los orcos quedan de lado (pose Sleep quieta) para que se les vea la cara sin torcerles el cuello
MU = dict(s=((-3.6, 1.9), 15), m=((-2.6, 3.8), -25), c=((-.7, .3), 235), o=((-4.4, -.4), 175))
def muerto(P, k, t0, t1, **h):
    p, g = MU[k]; tendido(P[k], t0, t1, p, g, **{**(dict(clip=[(t0, "Sleep", dict(k=[[t0, .5]]))]) if k in "sm" else {}), **h})
def d(T, _):
    P = elenco(T); I = diablos(T); t, s, m, c_, o = (P[k] for k in "tsmco"); x, z = HG; Y = float(T.a(x, z)); pe = lambda q, k=0: float(T.a(*q)) + k
    # 18-20 · zarpazo, mordida y grito
    qs = (-3.0, 1.0); ys = pe(qs); H1, H2, H3, H4 = (q(C[n] + .14) for n in (18, 19, 20, 21))
    for n, h in ((18, H1), (19, H2)):
        t0, t1 = C[n], C[n + 1]; fuera({k: P[k] for k in "tco"}, t0, t1); fuera(I[1:], t0, t1); v_ = (s, m)[n - 18]; fuera({"_": (m, s)[n - 18]}, t0, t1)
        v_.plano(t0, t1, qs, 180, clip=[(t0, "CombatWound", dict(vel=1.4))], ojos=(1.4, .4, 0, .2), Jaw=(0, 0, -20)); I[0].plano(t0, t1, [[t0, qs[0] - 1.9, qs[1] + .2], [h, qs[0] - 1.12, qs[1] + .1, "i"], [t1, qs[0] - 1.25, qs[1] + .1]], 0, clip=[(t0, "AttackUnarmed", dict(vel=1.8, desde=.2))], alza=[[t0, .2], [h, .75 if n == 18 else .35, "o"], [t1, .4]], ojos=(1.4, .6, 0, .3))
        T.polvo(dict(t=h, x=qs[0] - .5, y=ys + (1.6 if n == 18 else 1.2), z=qs[1], n=10, r=.35, dur=.3, abre=1.4, sube=.3, color=ROJ)); fija(T, t0, *(((qs[0] - .9, ys + 1.75, qs[1] + 3.1), (qs[0] - .5, ys + 1.55, qs[1]), 40) if n == 18 else ((qs[0] - .9, ys + 1.3, qs[1] - 3.0), (qs[0] - .6, ys + 1.2, qs[1]), 38)))
    t0, t1 = C[20], C[21]; fuera({k: P[k] for k in "tmco"}, t0, t1); fuera(I, t0, t1); s.plano(t0, t1, qs, 180, clip=[(t0, "Stand", {})], mR=[[t0, .1, 2.3, .62, 1]], mL=[[t0, .1, 2.3, -.62, 1]], ojos=(1.45, .35, 0, .1), Jaw=(0, 0, -28), Head=[[t0, -8, 0, 8], [t1, 8, 0, 8]]); busto(T, t0, t1, qs, 1.78, 3.0, .35, 44)
    # 21 · se derrama el agua
    t0, t1 = C[21], C[22]; fuera({k: P[k] for k in "tsmo"}, t0, t1); fuera(I, t0, t1); c_.plano(t0, t1, qs, 180, clip=[(t0, "Stand", {})], l0=[(t0, H4)], mR=[[t0, .45, 1.45, .2, 1], [H4, .45, 1.45, .2, 1], [H4 + .1, .30, 1.8, .55, 1, "o"]], ojos=[[t0, 1, .72, 0, 0], [H4 + .02, 1, .72, 0, 0], [H4 + .1, 1.4, .4, .3, -.3, "o"]], Jaw=[[H4, 0, 0, 0], [H4 + .1, 0, 0, -14, "o"]])
    w = [qs[0] - .5, ys + 1.5, qs[1] - .2]; cosa(T, "agua", [[H4, *w], [t1, w[0] - .9, w[1] + .15, w[2] + .5, "o"]], (H4, t1), .8, [[H4, 0, 0, 0], [t1, 140, 40, 90]]); T.polvo(*[dict(t=H4 + .03 * n, x=w[0] - .2 * n, y=w[1] + .15, z=w[2] + .1 * n, n=9, r=.09, dur=.45, abre=1.1, sube=.25, s=n, color="#c4e8fb") for n in range(4)]); fija(T, t0, (qs[0] - 2.4, ys + 1.75, qs[1] - .7), (qs[0], ys + 1.6, qs[1] + .05), 42)
    # 22 · la montaña de diablillos
    t0, t1 = C[22], C[23]; fuera({k: P[k] for k in "tsmco"}, t0, t1); b = (-3.0, 1.8); yb = pe(b)
    for i, D_ in enumerate(I): n, r_, h_ = ((9, 1.6, 0) if i < 9 else (7, .95, .55) if i < 16 else (4, .38, 1.05)); a_ = 2 * math.pi * (i % 9 if i < 9 else i - 9 if i < 16 else i - 16) / n + h_; X, Z = b[0] + r_ * math.cos(a_), b[1] + r_ * math.sin(a_); D_.plano(t0, t1, (X, Z), math.degrees(math.atan2(-(b[1] - Z), b[0] - X)), clip=[(t0, "AttackUnarmed", dict(vel=1.7, desde=.13 * i))], alza=[[t0 + .09 * n_, h_ + .16 * ((n_ + i) % 2), "s"] for n_ in range(12)], ojos=(1.35, .6, 0, 0))
    T.polvo(*[dict(t=t0 + .1 * n, x=b[0] + 1.7 * math.cos(n * 2.1), y=yb + .3, z=b[1] + 1.7 * math.sin(n * 2.1), n=10, r=.6, dur=.6, abre=1.4, sube=.7, s=n, color=ROJ) for n in range(8)]); mueve(T, t0, [(t0, (b[0] - 7.0, yb + 2.3, b[1] + 2.4), (b[0], yb + 1.25, b[1]), 48), (t1, (b[0] - 6.2, yb + 2.3, b[1] + 2.2), (b[0], yb + 1.3, b[1]), 48, "l")])
    # 23 · cuatro muertos
    t0, t1 = C[23], C[24]; fuera(I, t0, t1); fuera({"t": t}, t0, t1); [muerto(P, k, t0, t1) for k in "smco"]; cosa(T, "agua", [[t0, -2.4, pe((-2.4, 1.4), .1), 1.4]], (t0, t1), .8, [[t0, 90, 0, 30]]); fija(T, t0, (-2.6, pe((-3, 1.8), 8.2), 2.1), (-2.7, pe((-3, 1.8)), 2.0), 50)
    # 24-27 · la culpa rueda, tirados
    for n, k, J in ((24, "s", None), (25, "m", None), (26, "c", None), (27, "s", None)):
        t0, t1 = C[n], C[n + 1]; v = V[n]; fuera(I, t0, t1); fuera({"t": t}, t0, t1); p, g = MU[k]
        for k2 in "smco":
            if k2 != k: muerto(P, k2, t0, t1)
        H_ = P[k]; oj = [[t0, 1.1, .6, 0, .2], [v, 1.15, .65, .5 if n < 27 else 0, .2, "o"]] if n < 27 else [[t0, 1.1, .6, 0, .2], [v - .1, 1.1, .6, 0, .2], [v + .08, 1.3, .55, -.2, .8, "o"]]; muerto(P, k, t0, t1, Jaw=S.habla(t0, n, a=16), ojos=oj, **({} if k != "s" else dict(l0=False, mR=[[t0, .02, .62, .34, 1]], HandR=(0, 0, 90))), **({} if n < 27 else dict(Head=[[t0, 0, 0, 0], [v - .1, 0, 0, 0], [v + .15, 0, 26, 10, "o"]])))
        hx, hy, hz = CABE[k]; gx, gz = CAM_[n]; fija(T, t0, (hx + gx, hy + (1.5 if k == "c" else 1.15), hz + gz), (hx + .15, hy + .18, hz), 44)
CABE = dict(s=(-4.23, -.17, 2.07), m=(-3.23, -.1, 3.51), c=(-1.25, .08, .96), o=(-4.72, -.09, .45)); CAM_ = {24: (.15, 1.75), 25: (.35, 1.7), 26: (-1.15, -.95), 27: (.45, 1.75)}
CIR = [(2.1 if i < 8 else 3.3, 2 * math.pi * (i / 8 if i < 8 else (i - 8) / 12 + .04)) for i in range(20)]
def circulo(I, t0, t1, **h):
    x, z = HG
    for i, (D_, (r_, a_)) in enumerate(zip(I, CIR)): X, Z = x + r_ * math.cos(a_), z + r_ * math.sin(a_); D_.plano(t0, t1, (X, Z), math.degrees(math.atan2(-(z - Z), x - X)), **{**dict(clip=[(t0, "Stand", dict(vel=.5, desde=.21 * i))], Head=(0, 0, 30), ojos=(1.4, .6, 0, .7)), **{n: (v(i) if callable(v) else v) for n, v in h.items()}})
CAE = q(C[31] + .34)
def e(T, _):
    P = elenco(T, "t"); I = diablos(T); t = P["t"]; x, z = HG; Y = float(T.a(x, z)); v = V[29]
    # 28 · en círculo, esperándolo
    t0, t1 = C[28], C[29]; circulo(I, t0, t1)
    cuelga(t, t0, t1); mueve(T, t0, [(t0, (x - 7.4, Y + 3.0, z + 1.3), (x, Y + 2.35, z), 56), (t1, (x - 6.9, Y + 3.5, z + 1.2), (x, Y + 2.35, z), 56, "s")])
    # 29 · vuelve la conexión y termina la frase
    t0, t1 = C[29], C[30]; circulo(I, t0, t1); cuelga(t, t0, t1, ojos=[[t0, 1.3, .5, 0, .1], [t1, 1.3, .5, 0, .1]], Jaw=[[t0, 0, 0, -24], [v, 0, 0, -24], [v + .16, 0, 0, -30, "o"], [v + .45, 0, 0, -20, "s"], [v + .7, 0, 0, -3, "s"]], vuelco=[[t0, 0, -14], [v, 0, -14], [v + .14, 0, -20, "o"], [t1, 0, -12]]); mueve(T, t0, [(t0, (x - 3.5, Y + 4.5, z + 1.1), (x - .75, Y + AL + 1.62, z), 40), (v, (x - 3.5, Y + 4.5, z + 1.1), (x - .75, Y + AL + 1.62, z), 40, "l"), (v + .14, (x - 2.9, Y + 4.5, z + .95), (x - .75, Y + AL + 1.62, z), 38, "o"), (t1, (x - 2.85, Y + 4.5, z + .95), (x - .75, Y + AL + 1.62, z), 38, "l")])
    # 30 · «¿Ganamos?»: primero su cara, luego lo que hay abajo
    t0, t1 = C[30], C[31]; v = V[30]; circulo(I, t0, t1); cuelga(t, t0, t1, Head=[[t0, 0, 0, 10], [t0 + .15, 0, 0, 10], [t0 + .45, 0, 0, -34, "s"]], Jaw=S.habla(t0, 30, a=12), vuelco=[[t0, 0, -12], [t0 + .5, 0, -20, "s"]], ojos=[[t0, 1.3, .5, 0, 0], [t0 + .4, 1.4, .45, 0, -.5, "s"]]); mueve(T, t0, [(t0, (x + 1.3, Y + AL + 4.6, z - .9), (x - .7, Y + .6, z + .2), 56), (t1, (x + 1.1, Y + AL + 5.0, z - .8), (x - .7, Y + .4, z + .2), 56, "l")])
    # 31 · cae
    t0, t1 = C[31], C[32]; h = CAE; circulo(I, t0, t1, alza=lambda i: [[t0, 0], [h, 0], [h + .1, .15 + .1 * (i % 3), "o"], [t1, 0, "i"]], ojos=(1.5, .5, 0, .3)); t.plano(t0, t1, HG, 180, clip=[(t0, "Fall", dict(vel=1.4))], alza=[[t0, AL], [t0 + .06, AL + .05, "o"], [h, 0, "i"], [t1, 0]], mR=[[t0, .1, 2.3, .7, 1]], mL=[[t0, .1, 2.3, -.7, 1]], Jaw=(0, 0, -24), ojos=(1.45, .35, 0, .3), aplasta=[[h - .02, 1.1], [h + .04, .72, "o"], [t1, 1.0]])
    T.polvo(dict(t=h, x=x, y=Y + .15, z=z, n=26, r=.9, dur=.6, abre=2.2, sube=.6, color=ROJ)); fija(T, t0, (x - 7.2, Y + 2.3, z + 1.3), (x, Y + 2.3, z), 54)
    # 32 · negro (lo pinta pinta8)
    t0, t1 = C[32], C[33]; circulo(I, t0, t1); cuelga(t, t0, t1, alza=[[t0, 0], [t1, 0]]); fija(T, t0, (x - 7.2, Y + 2.3, z + 1.3), (x, Y + 2.3, z), 54)
if __name__ == "__main__":
    SALTA[:] = [("d*", C[8], C[12]), ("thral", C[12], C[13])]          # los únicos ojos saltones de la escena (Edson, 31-dic)
    for x in (AV[0] if AV else "abcde"): S.hace(globals()[x], x, "cueva", None)
