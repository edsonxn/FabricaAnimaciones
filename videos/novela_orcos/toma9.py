# -*- coding: utf-8 -*-
"""Escena 9, «La última y me voy». python toma9.py <a|b|c> [alto]. Mundo gris de los fantasmas: corren hacia −x (giro 180) y entran a la cueva de la 7. Cada vuelta van más jorobados (n = 0…3); Tomasgarcia, feliz."""
from escenas import *; import toma7 as T7
S = Escena_(9, dict(a=(0, 8), b=(8, 16), c=(16, 22)), {1: .10, 2: .10, 4: .12, 10: .12, 18: .10, 19: .10, 21: .34})
V5 = q(S.C[5] + .10); C, V, D = S.C, S.V, S.D; FU = (45, 45); Z0 = 1.4; VR = 5.4; FO = T7.FO; NOM = dict(t="thral", s="sabio", m="mio", c="curita", o="tomas"); ORD = "stmoc"
BD["gris"] = dict(BD["valle_noche"], luzSol=1.05, amb=dict(sol=1.05, relleno=1.25, solTinte=0), nb=NB(.016, "#6a7484", "#c8d4e8"), fondo="#59636f", cielo=dict(arriba="#39424e", horizonte="#7a8594", abajo="#59636f", nubes=0, nubeColor="#7a8594"))
def elenco(T, quien="stmoc"):
    r = {}
    for k in quien: r[k] = x = pj(T, NOM[k], fantasma=dict(color="#c4e2ff", opac=.93, brillo=.55)); x.k["sombra"] = None
    if "t" in r: r["t"].lleva.append(dict(gltf=OC + "gorro.glb", hueso="Head", esc=1.22, pos=[.17, 2.36, 0], rot=[0, 0, 0], base=True))
    if "o" in r: r["o"].oj["parpado"] = "#7fa6c4"
    return r
VU = lambda k, n: (0, -4) if k == "o" else (0, (-6, -15, -22, -27)[n])                       # cada vuelta más doblados
CA = lambda k, n: (0, 0, 10) if k == "o" else (0, 0, (2, -6, -16, -24)[n])
OJ_ = lambda k, n: (1.15, .85, 0, .1) if k == "o" else (1.1, (.8, .65, .5, .4)[n], 0, -.1)
BR = lambda k, n, t0, s: None if n < 2 or k == "o" else [[t0, .30, (.8, .55)[n - 2], .42 * s, 1]]          # los brazos ya les cuelgan
def corre(P, k, t0, t1, x, z, n, v=VR, giro=180, desde=0, **h):
    d = dict(vuelco=VU(k, n), Head=CA(k, n), ojos=OJ_(k, n), mR=BR(k, n, t0, 1), mL=BR(k, n, t0, -1)); d.update(h); return T7.anda(P[k], t0, t1, x, z, giro, v, desde, "Run", **{a: b for a, b in d.items() if b is not None})
def bola(P, t0, t1, x, n, z=Z0, menos="", v=VR, **K):
    "los cinco en bola; el primero en x"
    for i, k in enumerate(ORD):
        if k in P and k not in menos: corre(P, k, t0, t1, x + 1.55 * i, z + (.0, 1.0, -.7, .9, -.2)[i], n, v, desde=.23 * i, **{a: (f(k) if callable(f) else f) for a, f in K.items()})
def brisa(T, t0, t1, x): T.fx("aire", x=x, y=1.6, z=2, radio=9, alto=3.5, motas=46, color="#dfeaff", tam=.05, op=.5, viento=[1.6, 0], ve=[[t0, t1]])
def primer(T, P, t0, t1, k, n, voz=None, d=2.5, y=1.6, dz=-1.0, fov=42, x0=-4., ab=14, atras=True, sin="", fov2=None, **h):
    "corre pegado a la cámara, que retrocede con él"
    dx = -VR * (t1 - t0); corre(P, k, t0, t1, x0, Z0, n, **{**(dict(Jaw=S.habla(t0, voz, a=ab)) if voz is not None else {}), **h}); b = 0
    for q_ in P:
        if q_ == k: continue
        if q_ in sin: P[q_].plano(t0, t1, FU); continue
        if atras: corre(P, q_, t0, t1, x0 + 2.3 + 1.3 * (b // 2), Z0 + (1.15 if b % 2 else -1.0) + .2 * (b // 2), n, desde=.27 * b + .1)
        else: P[q_].plano(t0, t1, FU)
        b += 1
    Y = T.a(x0, Z0); ad = {0: .15, 1: .45, 2: .75, 3: .9}[n] * (k != "o"); mueve(T, t0, [(t0, (x0 - d - ad, Y + y + .15, Z0 + dz), (x0 - ad, Y + y, Z0), fov), (t1, (x0 - d - ad + .3 + dx, Y + y + .15, Z0 + dz * .9), (x0 - ad + dx, Y + y, Z0), fov2 or fov, "l")])
def entran(T, P, t0, t1, n, xc=.5):
    "de espaldas, a la cueva"
    for i, k in enumerate(ORD): corre(P, k, t0, t1, FO[0] - 1.3 + .75 * (i % 4), 5.2 - 1.15 * i, n, 7.5, 270, .2 * i)
    y = T.a(FO[0], 0); fija(T, t0, (FO[0] + xc, y + 2.3, -3.4), (FO[0] - .3, y + 1.35, 6), 50)
def cuevas(T, *ns):
    "la boca de la 7 en cada entrada; el piso no se apila"
    b = T.a
    for n in ns: T.a = b; T7.cueva(T, C[n], C[n + 1])
def negro(T, P, t0, t1): fuera(P, t0, t1); fija(T, t0, (-8, 3, -6), (-8, 1, 2), 46)
def fuera(P, t0, t1): [x.plano(t0, t1, FU) for x in P.values()]
def lejos(T, P, t0, t1, n, cam, x0): bola(P, t0, t1, x0, n); mueve(T, t0, [(t0, *cam), (t1, (cam[0][0] - VR * (t1 - t0) * .8, *cam[0][1:]), (cam[1][0] - VR * (t1 - t0) * .8, *cam[1][1:]), cam[2], "l")])
def a(T, _):
    P = elenco(T); cuevas(T, 6); [brisa(T, C[i], C[i + 1], x) for i, x in ((0, -8), (1, -10), (4, -10), (5, -10))]
    t0, t1 = C[0], C[1]; lejos(T, P, t0, t1, 0, ((-7.2, 2.5, -7.4), (-7.4, 1.25, 2), 50), -9.3)
    t0, t1 = C[1], C[2]; primer(T, P, t0, t1, "s", 0, 1, y=1.7, Head=[[t0, 0, 0, 12], [V[1] + .3, 0, 0, 12], [V[1] + .7, 0, -15, 15, "s"], [t1, 0, -15, 15]])
    t0, t1 = C[2], C[3]; primer(T, P, t0, t1, "c", 0, 2, y=2.0, dz=1.0, Head=(0, 12, 2), ojos=(1, .55, 0, .1))
    t0, t1 = C[3], C[4]; lejos(T, P, t0, t1, 0, ((-10.3, 4.2, -7.2), (-10.6, 1.7, 3), 46), -11.0)
    t0, t1 = C[4], C[5]; v = V[4]; primer(T, P, t0, t1, "t", 0, 4, y=1.85, d=2.9, mL=[[t0, .35, 1.1, -.55, 1], [v, .35, 1.1, -.55, 1], [v + .2, .48, 1.95, -.62, 1, "o"], [v + 1.5, .48, 1.9, -.62, 1], [v + 1.8, .35, 1.1, -.55, 1, "s"]])
    t0, t1 = C[5], C[6]; x0 = -4.; todos = lambda k: [[t0, 0, 0, 0]] + [[V5 + .13 * i, 0, 0, -16 if i % 2 else 0, "l"] for i in range(7)]
    for i, k in enumerate("sotmc"): corre(P, k, t0, t1, x0 + (.5, .2, 0, .2, .5)[i], Z0 + 1.32 * (i - 2), 0, desde=.2 * i, Jaw=todos(k), mL=[[t0, .3, 1.2, -.5, 1], [V5 + .15, .15, 2.35, -.55, 1, "o"]], Head=(0, 0, 8))
    mueve(T, t0, [(t0, (x0 - 5.6, 1.75, Z0), (x0, 1.65, Z0), 50), (t1, (x0 - 5.0 - VR * (t1 - t0), 1.75, Z0), (x0 - VR * (t1 - t0), 1.7, Z0), 48, "l")])
    entran(T, P, C[6], C[7], 0); negro(T, P, C[7], C[8])
def b(T, _):
    P = elenco(T); cuevas(T, 11, 14); [brisa(T, C[i], C[i + 1], x) for i, x in ((8, -8), (10, -10), (13, -8))]
    t0, t1 = C[8], C[9]; lejos(T, P, t0, t1, 1, ((-7.2, 2.5, -7.4), (-7.4, 1.25, 2), 50), -9.3)
    t0, t1 = C[9], C[10]; lejos(T, P, t0, t1, 1, ((-10.3, 4.2, -7.2), (-10.6, 1.7, 3), 49), -12.9)
    t0, t1 = C[10], C[11]; v = V[10]; primer(T, P, t0, t1, "t", 1, 10, y=1.75, d=2.9, vuelco=(0, -10), Head=[[t0, 0, 0, 4], [v + .4, 8, 0, 12, "s"], [t1, -6, 0, 6, "s"]], ojos=[[t0, 1.1, .6, 0, 0], [v + .2, 1.2, .55, 0, .1, "s"]])
    entran(T, P, C[11], C[12], 1); negro(T, P, C[12], C[13])
    t0, t1 = C[13], C[14]; lejos(T, P, t0, t1, 2, ((-7.2, 2.5, -7.4), (-7.4, 1.25, 2), 50), -9.3)
    entran(T, P, C[14], C[15], 2); negro(T, P, C[15], C[16])
def c(T, _):
    P = elenco(T); [brisa(T, C[i], C[i + 1], x) for i, x in ((16, -8), (18, -10), (19, -8), (20, -8), (21, -12))]
    t0, t1 = C[16], C[17]; lejos(T, P, t0, t1, 3, ((-7.2, 2.5, -7.4), (-7.4, 1.25, 2), 50), -9.3)
    t0, t1 = C[17], C[18]; lejos(T, P, t0, t1, 3, ((-10.3, 4.2, -7.2), (-10.6, 1.7, 3), 49), -12.9)
    t0, t1 = C[18], C[19]; primer(T, P, t0, t1, "m", 3, 18, y=1.35, d=2.9, vuelco=(0, -22), Head=[[t0, 0, 0, -14], [V[18] - .05, 0, 0, -14], [V[18] + .2, 0, 0, 10, "s"], [t1, 0, 0, 4]])
    t0, t1 = C[19], C[20]; primer(T, P, t0, t1, "c", 3, 19, y=1.65, d=2.6, dz=1.0, vuelco=(0, -20), Head=(0, 8, 10), sin="to")
    t0, t1 = C[20], C[21]; [corre(P, k, t0, t1, -4. + (1.1, .5, 0, .4, 1.3)[i], Z0 + 1.45 * (i - 2), 2, desde=.23 * i, vuelco=(0, -4 if k == "o" else -14), Head=(0, -4 * (i - 2), 6)) for i, k in enumerate("sotmc")]; mueve(T, t0, [(t0, (-9.6, 1.35, Z0 - 1.5), (-3.6, 1.35, Z0 - .1), 50), (t1, (-9.0 - VR * (t1 - t0), 1.35, Z0 - 1.3), (-3.6 - VR * (t1 - t0), 1.35, Z0 - .1), 50, "l")])
    # 21 · «No me vean así. Ustedes también.»
    t0, t1 = C[21], C[22]; v = V[21]; primer(T, P, t0, t1, "t", 2, 21, y=1.72, d=2.35, dz=-.35, fov=44, fov2=37, vuelco=[[t0, 0, -24], [t0 + .28, 0, -5, "s"]], Head=[[t0, 0, 0, -16], [t0 + .1, 0, 0, -16], [t0 + .32, 0, -9, 8, "o"], [v + 1.45, 0, -9, 8], [v + 1.6, 0, -9, 3, "o"], [v + 1.85, 0, -9, 11, "s"], [t1, 0, -9, 10]], ojos=[[t0, 1.1, .5, 0, -.3], [t0 + .12, 1.1, .5, 0, -.3], [t0 + .3, 1.25, .6, 0, 0, "o"], [v + 1.5, 1.25, .6, 0, 0], [v + 1.62, 1.35, .5, 0, 0, "o"]], mR=[[t0, .30, .8, .42, 1], [t1, .30, .8, .42, 1]], mL=[[t0, .3, .8, -.42, 1]])
if __name__ == "__main__":
    SALTA[:] = []          # los únicos ojos saltones de la escena (Edson, 31-dic)
    for x in (AV[0] if AV else "abc"): S.hace(globals()[x], x, "valle", luz="gris")
