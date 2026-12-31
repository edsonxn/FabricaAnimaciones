# -*- coding: utf-8 -*-
"""Las tomas de la parte 1: python actos_p1.py obra escolta … → toma/<escena>.json. Segundos relativos a la escena con r(s) o amarrados a la línea ("c5", +.3): si cambia una voz, se vuelve a correr y ya."""
import sys, math
from cine_v import *
# 29-dic: relojes del cajón de Edwin (x, z, giro desde su centro), acomodados para que ni las cadenas atraviesen la madera; el séptimo es el que trae la niña y cae encima
RELOJES = ((.041, .079, 165), (-.105, .134, 120), (.031, -.170, 287), (.020, .204, 208), (-.047, -.051, 36), (.117, -.041, 91))


def suelo(lugar_, x, z):
    """altura del terreno de «colina» o «arroyo» en ese punto"""
    import lugar, numpy as np; return float(lugar.alto(lugar_)(np.array([float(x)]), np.array([float(z)]))[0])
def labios(n, q, K):
    """abre y cierra la boca sin voz: K = [[t, 0-1], …]; se escribe en la toma ya cerrada"""
    import json, numpy as np
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "toma", n + ".json"); e = json.load(open(p, encoding="utf8")); b = next(c for c in e["capas"] if c.get("id") == q and c.get("boca"))["boca"]
    b["v"] += [0.] * max(0, int((K[-1][0] - b["de"]) * b["fps"]) + 2 - len(b["v"]))
    for i in range(len(b["v"])):
        z = b["de"] + i / b["fps"]
        if K[0][0] <= z <= K[-1][0]: b["v"][i] = round(float(np.interp(z, [k[0] for k in K], [k[1] for k in K])), 3)
    json.dump(e, open(p, "w", encoding="utf8"), ensure_ascii=False)
def detras(K, dt, lado=0., lento=0.):
    """la misma ruta K [(t, x, z)] con dt segundos de retraso y `lado` yardas a la izquierda del rumbo"""
    o = []
    for i, (z, x, y) in enumerate(K):
        a, b = K[max(i - 1, 0)], K[min(i + 1, len(K) - 1)]; dx, dz = b[1] - a[1], b[2] - a[2]; l = math.hypot(dx, dz) or 1; o.append((z + dt, x + dz / l * lado, y - dx / l * lado))
    return o
def corre_a(K, z):
    """dónde va la ruta K en el segundo z"""
    import numpy as np; return tuple(float(np.interp(z, [k[0] for k in K], [k[i] for k in K])) for i in (1, 2))
MART = lambda de=None, a=None, mano="R", eje=(1, 0, 0): lleva("martillo", mano, de, a, ag=PUNO(mano, eje=eje))
def lampara(d, t0, t1, n, x=None, z=None, **k):
    """luz de cine de t0 a t1 (de corte a corte): fija en (x, z, yg=) o pegada a una cara (de=actor, corre=[frente, arriba, derecha])"""
    d.capa("lampara", x, z, int=[[t0 - .017, 0], [t0, n], [t1 - .017, n], [t1, 0]], **k)
def obra():
    d = Dir("obra", "obra", dict(edwin=1, nina=-1), yg=2.); r = lambda s: d.a + s; c = lambda l, m=0.: T[l] + m; f = lambda l, m=0.: fin(l) + m
    import sets2, actos_p2; b = sets2.cub(9, 33.5); N1, N2 = b + 2.5, b + 5.; AND = dict(zancada=2.5); CORR = dict(andar="Run", zancada=1.45)
    # rutas: rampa del andamio → segundo piso → (corte) cubierta, bajo el cañón → bajo la viga → se para → el banco → la puerta → el cajón
    A1, A2, A3 = r(0), c("c1", .85), c("c3", -.35); K1 = [(A1 - .6, 30.2, 41.6), (A2, 24.6, 40.2)]; K2 = [(A2, 9.8, 30.2), (A3, 9.5, 34.3)]; A4 = c("c5", .3); K3 = [(A3, 13.6, 34.5), (A4, 13.3, 26.6)]
    PARA = c("c7", -.1); K4 = [(A4, 13.3, 25.2), (c("c6", .2), 13.1, 22.0), (c("c6", 3.0), 12.6, 16.6), (PARA, 11.6, 11.6)]; BAN = c("c8", .9); K5 = [(c("c8", -.55), 11.6, 11.6), (BAN, 9.75, 11.7)]
    IDA = f("c9", -.6); FRE = c("c12", -.35); K6 = [(IDA, 9.75, 11.7), (IDA + .45, 9.55, 10.8), (IDA + .85, 8.7, 10.35), (IDA + 1.2, 7.7, 10.35), (FRE, 4.4, 10.6)]; SIG = c("c13", -.25); K7 = [(SIG, 4.4, 10.6), (f("c13", .25), 2.55, 10.0)]; QUI = f("c14", -.05); ENT = c("c15", -.2); K8 = [(ENT, .5, 8.2), (f("c15", .35), 4.06, 3.33)]; CAJ = f("c15", .35)
    E_ = dict(yg=1.5); DK = dict(yg=2.0); PI = dict(yg=.6)
    # martillo: al alzarlo la uña se enterraba en la hombrera; el mango se inclina arriba y vuelve a su eje antes de cada golpe (fase .10-.17 de .667 s)
    BA_, AL_ = (1, 0, -.45), (1, .5, -.55); EJ = [q for s0, n1 in ((BAN + .2, 7), (c("c9", .6), 3)) for n_ in range(n1) for p_ in [s0 + n_ * .6667] for q in [[p_, *(AL_ if n_ else BA_)], [p_ + .09, *BA_], [p_ + .18, *BA_]] + ([[p_ + .30, *AL_]] if n_ < n1 - 1 else [])]; MAZO = MART(BAN - .05, IDA, eje=BA_); MAZO["agarra"]["ejes"] = EJ
    d.gente("edwin", [(0, K1, 0, {**AND, **E_}), (A2, K2, 0, {**AND, "yg": N2, "fijo": 8.67}), (A3, K3, 0, {**AND, "yg": 2.4}), (A4, K4[:2], 0, {**AND, **DK}), (c("c6", .2), K4[1:], 0, {**AND, **DK}), (PARA, (11.6, 11.6), "nina", DK), (c("c8", -.55), K5, (8.6, 11.8), {**AND, **DK}), (BAN + .05, (9.75, 11.7), (8.4, 11.8), DK), (IDA, K6, 0, {**AND, **DK}), (FRE, (4.4, 10.6), "nina", PI), (SIG, K7, (-2, 9.4), {**AND, **PI}), (f("c13", .3), (2.55, 10.0), "nina", PI), (f("c14", .12), (2.76, 10.14), "nina", PI), (ENT, K8, (5.4, 2.8), {**AND, **PI}), (CAJ + .02, (4.06, 3.33), (5.4, 3.56), PI)],
            ve=[(r(0), (15, 32, 9)), (c("c1", .1), "nina"), (c("c1", .95), None), ("c2", "nina"), (f("c2", -.2), (9, 45, 8)), (c("c4", -.1), "nina"), (f("c4", .1), None), (c("c5", .35), "nina"), (c("c6", 1.2), (13.1, 22.5, 6)), (c("c6", 2.4), None), (c("c6", 4.0), "nina"), (PARA + .2, "nina"), (c("c7", 1.6), None), (c("c8", .2), (0, 60, 14)), (BAN, (8.5, 11.8, 2.2)), (c("c8", 6.7), "nina"), (c("c9", .3), (8.5, 11.8, 2.2)), (c("c9", 2.2), "nina"), (IDA + .3, None), ("c11", None), (FRE + .1, "nina"), (SIG, None), (f("c13", .2), "nina"), (ENT, None), (CAJ + .2, (4.66, 3.56, 1.5))],
            acc=[(r(.5), "EmotePoint", 1.1, 1.3), (BAN + .2, "WAHammerLoop", 1.0, 4.4), (c("c9", .6), "WAHammerLoop", 1.0, 1.7), (c("c9", 2.4), "EmoteBow", 1.0, 1.3)], quieto=("c2", "c4", "c6", "c8", "c9", "c11", "c13", "c15"),
            toca=[dict(mano="L", a="edwin", hueso="Head", corre=[.50, -.44, -.17], palma=.02, cierra=.5, op=[[BAN + .1, 0], [BAN + .5, 1], [BAN + 4.4, 1], [BAN + 4.8, 0], [c("c9", .45), 0], [c("c9", .8), 1], [c("c9", 2.2), 1], [c("c9", 2.6), 0]]), dict(mano="R", a="nina", hueso="HandR", corre=[.11, -.10, -.04], palma=.11, cierra=[[QUI + .24, .15], [QUI + .34, 1]], op=[[QUI - .05, 0], [QUI + .30, 1], [QUI + .62, 1], [QUI + .92, 0]]), dict(mano="R", a="edwin", hueso="Head", corre=[.40, -.36, .14], palma=.02, cierra=.5, op=[[QUI + .62, 0], [QUI + .92, 1], [ENT - .001, 1], [ENT, 0]]), dict(mano="R", a="nina", hueso="HandR", corre=[0, .06, 0], palma=.08, cierra=.6, op=[[c("c4", .7), 0], [c("c4", 1.2), 1], [c("c4", 1.4), 1], [c("c4", 1.8), 0]]), actos_p2.sobre(d, "R", [(CAJ, 4.54, 2.32, 3.55), (CAJ + .62, 4.54, 2.30, 3.55), (CAJ + .92, 4.54, 2.14, 3.55), (CAJ + 1.02, 4.54, 2.14, 3.55), (CAJ + 1.3, 4.50, 2.36, 3.50)], [[CAJ + .10, 0], [CAJ + .52, 1], [CAJ + 1.12, 1], [CAJ + 1.55, 0]], .5)],
            lleva=[MART(A4, BAN - .05), MAZO, lleva("reloj_cuelga", "R", QUI + .35, CAJ + .95, 1.1, dict(modo="cuelga", mano="R", punto=[0, -.01, 0], eje=[0, 1, 0], cara=[1, 0, 0], libra=.05), exacto=1)])
    NN = lambda K, dt=.5, l=.55, **k: (K[0][0], [(max(K[0][0], q[0]), *q[1:]) if 0 else q for q in detras(K, dt, l)], 0, {**CORR, **k})
    d.gente("nina", [NN(K1, .62, 0, **E_), NN(K2, .5, .45, yg=N2), NN(K3, .5, .6, yg=2.4), NN(K4[:2], .45, .7, **DK), (c("c6", .2), detras(K4[1:], .45, .7)[:-1] + [(PARA + .45, 11.05, 12.95)], 0, {**CORR, **DK}), (PARA + .5, (11.05, 12.95), "edwin", DK), (c("c8", -.1), [(c("c8", -.1), 11.05, 12.95), (BAN + .5, 9.35, 13.1)], "edwin", {**CORR, **DK}), (BAN + .6, (9.35, 13.1), "edwin", DK), (IDA + .35, [(IDA + .35, 9.35, 13.1), (IDA + 1.15, 7.7, 13.05), (FRE + .1, 5.55, 11.2)], "edwin", {**CORR, **DK}), (FRE + .15, (5.55, 11.2), "edwin", PI), (SIG + .55, [(SIG + .55, 5.55, 11.2), (f("c13", .55), 3.32, 10.52)], "edwin", {**CORR, **PI}), (f("c13", .6), (3.32, 10.52), "edwin", PI), (ENT, [(ENT + .5, .3, 8.6), (CAJ + .35, 3.1, 4.28)], "edwin", {**CORR, **PI}), (CAJ + .4, (3.1, 4.28), (4.9, 3.5), PI)],
            ve=[(r(0), (15, 32, 8)), (c("c1", .9), "edwin"), (A4 + .1, (13.1, 22.5, 6)), (c("c5", .1), (13.1, 22.5, 6)), (f("c5", .5), "edwin"), (PARA + .1, "edwin"), (c("c7", 1.25), (10.95, 12.55, 2.4)), (f("c7", .2), "edwin"), (CAJ, (4.66, 3.56, 1.5))], quieto=("c1", "c3", "c5", "c7", "c10", "c12", "c14"),
            toca=[dict(mano="R", a="nina", hueso="Head", corre=[.40, -.60, .24], palma=.02, apunta=[.9, .1, .1], cierra=1., dedos=dict(n=["38", "41", "ThumbR"], g=[[d.a, 80, 78, 45]]), op=[[c("c4", .1), 0], [c("c4", .1) + .45, 1], [c("c4", 1.35), 1], [c("c4", 1.35) + .4, 0]]), MANO("R", [[c("c7", -.12), 0], [c("c7", -.1), 1], [c("c8", 1.2), 1], [c("c8", 1.5), 0]], [[c("c7", -.1), .30, -.12, .16], [c("c7", .8), .30, -.04, .12], [c("c7", 1.35), .32, -.07, .10], [c("c7", 2.0), .30, -.01, .13], [c("c7", 2.7), .33, -.06, .10], [c("c7", 3.3), .30, -.03, .12]], [[d.a, .82, -.57, 0, -.57, -.82, 0]], [[d.a, 48, 42, 40]]), MANO("R", [[c("c12", -.39), 0], [c("c12", -.37), 1], [QUI + .62, 1], [QUI + .97, 0]], [[c("c12", -.37), .28, -.14, .20], [c("c12", .3), .30, -.03, .21], [c("c12", .85), .33, .01, .18], [c("c12", 1.5), .29, -.06, .21], [QUI - .2, .30, -.05, .20], [QUI + .1, .34, 0, .10]], [[d.a, .82, -.57, 0, -.57, -.82, 0]], [[d.a, 48, 42, 40]])],
            lleva=[MART(None, c("c4", 1.3)), dict(gltf=PIEZA % "reloj_cuelga", hueso="HandR", pos=[.040, -.074, -.054], plomo=90, esc=1.1, exacto=1, de=c("c7", -.1), a=c("c8", 1.2) - .017), dict(gltf=PIEZA % "reloj_cuelga", hueso="HandR", pos=[.040, -.074, -.054], plomo=90, esc=1.1, exacto=1, de=c("c12", -.37), a=QUI + .62)]); d.capa("pasa", de="nina:reloj_cuelga.glb", a="edwin:reloj_cuelga.glb", t=t(QUI + .35), dur=.27)
    # la obra sigue: cada quien con lo suyo
    tra = lambda i, x, z, m, an="WAHammerLoop", v=1., yg=2., ll=True, **k: d.gente(i, [(0, (x, z), m, dict(yg=yg))], acc=[(d.a - .5, an, v, 60)], lleva=[MART()] if ll else [], **k)
    tra("da", 9.2, 36.4, (8.1, 36.6), yg=N1); tra("db", 16.0, 32.15, (17, 33.4)); tra("dc", 15.7, 18.6, (16.8, 18.8), v=1.1); tra("de", 8.7, 37.4, (8, 37.6), yg=N2, v=.9); tra("df", 6.7, 15.0, (6.0, 13.4), v=.95)
    d.gente("dd", [(0, [(d.a - 1, 14.8, 9.4), (A3 + 1, 14.8, 30.)], 0, dict(andar="WABarrelWalk", zancada=1.9)), (A3 + 1.2, [(A4 - .5, 15.0, 15.2), (PARA, 14.7, 25.0)], 0, dict(andar="WABarrelWalk", zancada=1.9)), (PARA + .3, [(PARA + .3, 14.7, 22.3), (PARA + 9, 6.2, 22.3), (PARA + 12.5, 6.2, 17.8), (r(51), 14.4, 14.6)], 0, dict(andar="WABarrelWalk", zancada=1.9))], lleva=[dict(gltf=WX + "world/generic/human/passivedoodads/barrel/barrel01.glb", esc=.5, entre=["HandL", "HandR"], ancho=.5)] if 0 else [])
    d.gente("dg", [(0, [(d.a - 1, 18.0, 24), (A4 + 1.5, 15.9, 21.2)], (13.1, 22.5), dict(zancada=2.2)), (A4 + 1.6, (15.9, 21.2), (17.4, 21.6)), (PARA + 3, [(PARA + 3, 15.9, 21.2), (PARA + 12, 7.8, 16.4)], (6, 14), dict(zancada=2.2))], acc=[(A4 + 2, "WAHammerLoop", 1, 9)], lleva=[MART()])
    # el banco donde Edwin clava y el cajón con los otros relojes
    XC, ZC, YC = 4.64, 3.56, 1.5; d.pon("tabla_clavo", 9.22, 11.65, 3.17, 0, 1)
    d.pon("cajon", XC, ZC, YC, 90, 1, de=ENT - .4); d.pon("boca_cajon", XC, ZC, YC, 90, 1, de=ENT - .4)
    for x, z, g in RELOJES: d.pon("reloj_corto", XC + x, ZC + z, YC + .026, g, .95, de=ENT - .4)
    actos_p2.movil(d, "reloj", [(CAJ + .95, 4.62, 1.83, 3.57, -18, 0, 90), (CAJ + 1.17, XC + .014, YC + .052, ZC + .011, 71, 0, 0)], 1.05, de=CAJ + .95)      # 29-dic: lo baja casi hasta los demás y lo suelta encima (antes lo soltaba fuera del cajón y brincaba de lado)
    # ── planos
    S1 = dict(sigue=True)
    d.cam(r(0), (30.0, 6.6, 68.0), (17.0, 5.0, 36.0), 46, (31.3, 4.9, 61.5), (22.0, 3.9, 38.6), 30)
    d.v(c("c1", .85), "pm", "edwin", s=-1, ang=38, lejos=2.2, h=.7, fov=42, lado=.15, **S1)
    d.v(c("c2", .75), "pp", "edwin", s=-1, ang=26, lejos=1.75, h=.84, **S1)
    d.v(c("c3", -.35), "pm", "nina", s=-1, ang=30, lejos=1.8, h=.8, alto=.05, fov=38, **S1)
    d.v(c("c4", -.45), "pg", "edwin", s=1, ang=48, medio=0, lejos=3.4, h=.6, alto=.1, fov=40, **S1)
    d.v(c("c4", .6), "dos", "nina", "edwin", s=1, ang=72, lejos=2.7, h=.95, **S1)
    d.cam(c("c5", .3), (22.6, 6.6, 13.8), (13.6, 6.3, 23.), 60, (21.4, 5.4, 13.5), (13.7, 6.2, 22.8))
    d.v(c("c6", .2), "pm", "edwin", s=-1, ang=24, lejos=2.6, h=.74, alto=-.35, fov=44, **S1)
    d.cam(c("c6", 2.1), (8.4, 2.9, 14.2), (12.8, 3.1, 18.0), 44, (8.8, 2.8, 13.2), (12.3, 2.9, 14.4))
    d.v(c("c6", 4.0), "pp", "edwin", s=-1, ang=14, lejos=1.6, h=.87, **S1)
    d.v(c("c7", -.1), "ho", "nina", "edwin", atras=1.0, sep=1.15, alto=.45, baja=-.55, lado=.35)
    d.v(c("c7", 1.25), "ma", "nina", hueso="HandR", s=-1, ang=18, lejos=.95, alto=.2, fov=44)
    d.v(f("c7", -.8), "pp", "edwin", "nina")
    d.v(c("c8", -.55), "pg", "edwin", "nina", s=1, ang=70, lejos=4.4)
    d.cam(c("c8", 1.2), (7.9, 3.85, 9.5), (9.5, 3.3, 11.75), 38, (8.05, 3.75, 9.7), (9.5, 3.3, 11.75))
    d.cam(c("c8", 3.4), (8.45, 3.55, 10.2), (9.5, 3.35, 11.7), 36, (8.55, 3.52, 10.35), (9.5, 3.37, 11.7))
    d.v(c("c8", 5.0), "pp", "edwin", s=1, ang=14, lejos=1.15, alto=-.05)
    d.v(c("c8", 7.0), "pp", "nina", "edwin")
    d.cam(c("c9", .1), (7.9, 3.5, 13.0), (9.6, 3.62, 11.7), 38, (8.05, 3.5, 12.85), (9.6, 3.64, 11.7))
    d.cam(c("c9", 2.2), (7.7, 3.4, 9.7), (9.5, 3.05, 12.3), 42, (7.9, 3.4, 9.9), (9.5, 3.05, 12.35))
    d.v(min(IDA + .45, c("c10", -.25)), "pm", "edwin", s=-1, ang=20, lejos=2.8, h=.66, fov=42, **S1)
    d.v(c("c11", -.15), "pp", "edwin", s=1, ang=25, lejos=1.6, **S1)
    d.v(c("c12", -.35), "pp", "nina", "edwin")
    d.v(f("c12", .05), "pp", "edwin", s=1, ang=26, lejos=1.6, **S1)
    d.v(c("c13", -.15), "pg", "nina", "edwin", medio=.45, lejos=4.2, ang=66, s=1, alto=.85)
    d.cam(c("c14", -.25), (3.50, 2.64, 8.60), (3.08, 2.40, 10.42), 37, (3.46, 2.61, 8.78), (3.10, 2.42, 10.42))      # de perfil: antes el brazo de Edwin le tapaba la cara
    d.v(c("c14", .95), "pp", "edwin", "nina", ang=18, lejos=1.3)
    d.v(f("c14", .12), "dos", "nina", "edwin", s=-1, ang=68, lejos=3.0, h=.86, alto=.42, fov=42)
    d.cam(ENT, (3.1, 2.5, .9), (1.4, 1.85, 6.4), 46, (2.6, 2.3, 1.1), (3.5, 2.3, 3.5))
    d.cam(CAJ + .4, (4.25, 2.55, 4.64), (4.62, 1.52, 3.56), 31, (4.28, 2.47, 4.55), (4.62, 1.52, 3.56))
    lampara(d, f("c14", .10), ENT, .4, de="nina", corre=[.25, .30, .85], color="#ffd9b0", dist=2.2)      # 29-dic: la sombra de Edwin le partía la cara
    lampara(d, r(0), A2, 9, 25, 54, yg=12, color="#ffd9a8", dist=48); lampara(d, c("c5", .3), c("c6", .2), 7, 21, 16, yg=9.5, color="#ffd09a", dist=22); lampara(d, c("c5", .3), c("c6", .2), 8, 11, 29, yg=11, color="#a9c9ff", dist=22)
    d.capa("motas", 11, 14, t1=d.b, yg=2, radio=9, alto=5, n=70, color="#ffe2b0", tam=.016, op=.3)
    d.fin()
    # 30-dic (Ajolote): los dos faroles del fondo salían quemados justo arriba de la niña; desde el plano del reloj arden a menos de la mitad
    p = f"{A}/toma/obra.json"; e = json.load(open(p, encoding="utf8")); z = min((q["de"] for q in next(q for q in e["capas"] if q["tipo"] == "planos")["lista"]), key=lambda v: abs(v - t(c("c14", -.25))))
    for q in e["capas"]:
        if q["tipo"] == "luces_mundo": q["op"] = [[z - 9, 1], [z - .001, 1], [z, .4]]
    json.dump(e, open(p, "w", encoding="utf8"), ensure_ascii=False)
def escolta():
    d = Dir("escolta", "arroyo", dict(marda=1, nuevo=-1, olmo=1, ines=1, fen=1, sombra=1)); r = lambda s: d.a + s; c = lambda l, m=0.: T[l] + m; f = lambda l, m=0.: fin(l) + m
    LLE = c("i11", -.2); G = [(d.a - 1, -31., -5.4), (r(4), -21.5, -5.0), (r(8), -12.6, -4.5), (r(12), -4., .1), (c("i9"), 8., 1.3), (c("i10", 2), 17., 2.0), (LLE, 26.8, 3.6)]; W = dict(zancada=2.15); FLE = f("i11", -.1); PEL = FLE + .25; ACA = c("i13", -.3); TIR = PEL + 2.42; DAR = c("i6", 1.15); FUE = PEL + 5.4      # TIR: Olmo tumba al del tejado · FUE: sale la bola de fuego de Fendrel
    def sig(dt, l):
        """su lugar en el grupo: la ruta de todos con dt segundos de retraso, y se planta donde le tocó cuando el grupo llega"""
        K = detras(G, dt, l); fin_ = (LLE, *corre_a(K, LLE)); return [k for k in K if k[0] < LLE - .05] + [fin_]
    par = lambda dt, l: corre_a(detras(G, dt, l), LLE); MA, OL, FE, IN, SO = (-.1, -1.0), (.95, -.3), (.1, .95), (.5, -.95), (1.15, .5); pM, pO, pF, pI, pS = (par(*z) for z in (MA, OL, FE, IN, SO))
    HUY = c("i12", .35); VOL = f("i13", -.25); NK = [(LLE + .1, 28.6, 3.0)]
    d.gente("nuevo", [(0, sig(0, 0), 0, W), (LLE + .05, (26.8, 3.6), (31.5, 3.4)), (c("i11", .65), (26.8, 3.6), "marda"), (HUY, [(HUY, 26.8, 3.6), (HUY + 1.2, 23.5, 7.4)], "marda", dict(andar="Run", zancada=3.2)), (PEL + 2.15, [(PEL + 2.15, 23.5, 7.4), (PEL + 3.4, 18.5, 3.4), (VOL, 4.0, 1.2)], "marda", dict(andar="Run", zancada=3.2)), (VOL + .05, (4.0, 1.2), "marda"), (VOL + 1.7, [(VOL + 1.7, 4.0, 1.2), (d.b + 1, -16, -2.5)], 0, dict(andar="Run", zancada=3.2))],
            ve=[(r(0), "olmo"), (r(2.2), (-10, 12, 2)), ("i1", "marda"), (c("i1", 2.0), "olmo"), (c("i2", .2), "olmo"), ("i4", "fen"), (c("i6", .3), "fen"), (DAR + .5, None), (c("i9", .3), "marda"), (c("i10", -.1), (60, 24, 1.5)), (c("i10", 1.8), None), (c("i10", 3.2), (60, 24, 1.5)), (c("i11", .2), (31.4, 3.4, 1.5)), (c("i11", 1.7), "marda"), (FLE + .15, (34.2, 1.2, 2.6)), (HUY, None), (VOL, dict(hacia="marda", gira=0, baja=-9)), (VOL + .95, dict(hacia="marda", gira=26, baja=-12)), (VOL + 1.6, None)],
            acc=[(c("i10", .3), "EmoteTalkSubdued", .8), (c("i11", -.15), "EmotePoint", .9, 1.15), (FLE + .1, "Cower", 1.1, .5)], quieto=("i1", "i3", "i10", "i11"), toca=[dict(mano="L", a="fen", hueso="HandR", corre=[.12, -.11, 0], palma=.04, cierra=.6, op=[[DAR - .5, 0], [DAR, 1], [DAR + .12, 1], [DAR + .5, 0]]), ALZA("nuevo", "R", [[c("i11", 2.1), 0], [c("i11", 2.65), 1], [FLE - .5, 1], [FLE - .02, .5], [FLE + .3, 0], [VOL + .1, 0], [VOL + .6, 1], [VOL + .9, 1], [VOL + 1.4, 0]], (.44, -.42, -.18)), ALZA("nuevo", "L", [[DAR + .1, 0], [DAR + .55, 1], [c("i9", .5), 1], [c("i9", 1.1), 0]], (.40, -.40, -.10))], prenda=[["Head_Item", d.b + 99]], lleva=[lleva("bolillo", "L", DAR, HUY, 1, PUNO("L", (.05, 0, 0), (.75, 0, .66), (0, 1, 0)), exacto=1)])
    d.gente("olmo", [(0, sig(*OL), 0, W), (LLE + .02, pO, (31.5, 3.4)), (FLE + .3, [(FLE + .3, *pO), (PEL + 1.2, 25.6, 6.9)], (36, 5), dict(reposo="Ready2H", zancada=2.2)), (ACA, (25.6, 6.9), "marda"), (c("i16", .8), [(c("i16", .8), 25.6, 6.9), (c("i16", 2.6), 28.8, 3.6), (c("i16", 4.6), 32.8, 3.1), (c("i16", 5.2), 34.0, 3.0)], 0, W), (c("i16", 5.21), [(c("i16", 5.21), 34.0, 3.0), (c("i16", 6.1), 35.8, 3.0)], 0, dict(W, fijo=.05))], a_quien={"i2": "nuevo", "i12": "marda"}, ve=[(r(1), (-8, -9, 4)), (c("i4"), "fen"), (c("i10"), "nuevo"), (FLE, (36.4, 5, 11)), (ACA + .2, "nuevo")], acc=[(PEL + .7, "AttackRifle", 1.0), (TIR - .55, "AttackRifle", 1.0)], quieto=("i2", "i12"), lleva=[lleva("arma_fusil", "R", FLE - .2, ACA)])
    d.gente("fen", [(0, sig(*FE), 0, W), (LLE + .02, pF, (31.5, 3.4)), (PEL, [(PEL, *pF), (PEL + .8, 25.4, 1.6)], (33.8, 2.6), dict(reposo="ReadySpellDirected")), (ACA, (25.4, 1.6), "marda"), (f("i16", .1), [(f("i16", .1), 25.4, 1.6), (d.b, 31.6, 2.7)], 0, W)], a_quien={"*": "nuevo", "i4": None, "i6": None, "i16": "ines"}, ve=[(r(0), None), (c("i4", -.3), None), (c("i6", -.2), None), (c("i9"), "marda"), (c("i10", .6), "nuevo"), (FLE, (36.4, 8, 10))], acc=[(PEL + .9, "SpellCastDirected", 1.1), (FUE - .35, "SpellCastDirected", 1.1)], quieto=("i4", "i6"), toca=[ALZA("fen", "R", [[d.a, 1], [c("i4", -.1), 1], [c("i4", .5), 0], [c("i4", 3.0), 0], [c("i4", 3.6), 1], [c("i5", -.1), 1], [c("i5", .4), 0]], (.38, -.46, -.16)), ALZA("fen", "R", [[c("i4", -.1), 0], [c("i4", .5), 1], [c("i4", 3.0), 1], [c("i4", 3.6), 0]], (.62, -.38, -.18)), ALZA("fen", "R", [[c("i5", -.1), 0], [c("i5", .4), 1], [DAR + .1, 1], [DAR + .6, 0]], (.42, -.44, -.46))], lleva=[lleva("bolillo", "R", d.a, DAR + .2, 1, PUNO("R", (.035, 0, 0), (.75, 0, .66), (0, 1, 0)), exacto=1)])
    d.gente("ines", [(0, sig(*IN), 0, W), (LLE + .02, pI, (31.5, 3.4)), (ACA, (28.4, 5.1), "marda"), (f("i15", .3), [(f("i15", .3), 28.4, 5.1), (f("i15", 1.5), 30.4, 3.6), (f("i15", 3.2), 32.8, 3.0), (f("i15", 3.75), 34.0, 2.95)], 0, W), (f("i15", 3.76), [(f("i15", 3.76), 34.0, 2.95), (f("i15", 5.6), 38.0, 2.9)], 0, dict(W, fijo=.05))], a_quien={"i5": "fen", "i15": "sombra"}, ve=[(r(1.5), (-6, 10, 5)), (c("i10"), "nuevo"), (FLE, (36.4, 2.5, 11.5))], acc=[(PEL + .5, "SpellCastOmni", 1.0), (PEL + 2.0, "SpellCastOmni", 1.0)], lleva=[lleva("arma_baston", "R", a=FLE), lleva("arma_baston", "L", FLE)],
            toca=[dict(ALZA("ines", "R", [[d.a - 1, 1], [FLE - .05, 1], [FLE, 0]], (.30, -.50, -.24)), orienta=[[d.a - 1, 1, 0, 0, 0, 0, -1]], tuerce=.6)])      # 30-dic: en la derecha (en la izquierda el brazo le cruzaba el pecho); cambia de mano en el corte de la flecha      # de bastón de caminar: dedos al frente y palma hacia ella = siempre a plomo (con solo `apunta`, la muñeca lo ladeaba y en 19.9 le cruzaba la cara a Olmo)
    d.gente("marda", [(0, sig(*MA), 0, W), (LLE + .02, pM, "nuevo"), (PEL, [(PEL, *pM), (PEL + .6, 28.4, 3.2)], "dc", dict(reposo="Ready1H", zancada=2.2)), (PEL + 2.7, [(PEL + 2.7, 28.4, 3.2), (PEL + 3.5, 27.6, 4.3)], "dc", dict(reposo="Ready1H", zancada=2.2)), (ACA, [(ACA, 27.6, 4.3), (ACA + .9, 24.4, 3.4)], "nuevo", dict(zancada=2.4)), (ACA + .95, (24.4, 3.4), "nuevo"), (f("i16", .55), [(f("i16", .55), 24.4, 3.4), (f("i16", 1.5), 25.6, 4.4), (d.b + .5, 31.0, 4.0)], 0, dict(zancada=2.2))],
            a_quien="nuevo", ve=[(r(0), (0, 0, 2)), (r(1.4), "nuevo"), ("i2", "olmo"), ("i4", "fen"), ("i9", "nuevo"), (FLE, (34.2, 1.2, 2.6)), (PEL, "dc"), (ACA, "nuevo"), (f("i16", .5), None)], acc=[(PEL + .68, "Parry1H", 1.15), (PEL + 1.0, "Attack1H", 1.3)], quieto=("i9", "i13"), lleva=[lleva("arma_espada_gryan", "R", PEL - .1, ACA + .1)])
    d.gente("sombra", [(0, sig(*SO), 0, W), (LLE + .02, pS, (31.5, 3.4)), (PEL, [(PEL, *pS), (PEL + 1.2, 28.2, 7.4)], "dd", dict(andar="Run", zancada=2.9, reposo="ReadyUnarmed")), (ACA, (23.9, .7), "marda"), (c("i16", 1.45), [(c("i16", 1.45), 23.9, .7), (c("i16", 2.7), 26.4, .7), (c("i16", 4.0), 28.6, 1.5), (c("i16", 5.7), 32.4, 2.5), (c("i16", 6.4), 34.0, 2.85)], 0, W), (c("i16", 6.41), [(c("i16", 6.41), 34.0, 2.85), (c("i16", 8.2), 38.0, 2.6)], 0, dict(W, fijo=.05))], a_quien={"i14": "marda"}, ve=[(r(2), (-20, -12, 3)), (r(9), (6, 14, 4)), (c("i10"), "nuevo"), (FLE, (36.4, 8, 10)), (c("i15", .1), "ines")], acc=[(PEL + 1.3, "Attack1H", 1.2), (PEL + 4.12, "AttackOff", 1.2), (PEL + 4.52, "Attack1HPierce", 1.15)], oculta="Main-hand|Off-hand|Shoulder", lleva=[lleva("arma_daga", "R", PEL - .1, ACA), lleva("arma_daga", "L", PEL - .1, ACA)])
    # los Defias: dos arqueros en el tejado, dos que bajan a la calle
    oc = dict(oculto=True); V_ = LLE - 1
    for i, x, z, yg in (("da", 34.7, 4.7, 10.66), ("db", 35.1, 9.4, 9.07), ("de", 35.2, 1.9, 11.65)):
        fin_ = {"da": [(TIR + .06, [(TIR + .06, x, z), (TIR + .28, 33.5, 5.05), (TIR + .72, 32.3, 5.15), (TIR + 1.36, 31.9, 5.2)], 200, dict(cae=[t(TIR + .28), yg, .12], andar="WADead02", reposo="WADead02")), (ACA, (31.9, 5.2), 200, dict(reposo="WADead02"))], "db": [(ACA, (x, z), "marda", oc)],
                "de": [(PEL + 2.3, (36.5, 2.4), "fen", oc), (PEL + 4.6, [(PEL + 4.6, 34.6, 2.8), (PEL + 4.95, 32.9, 2.7), (FUE + .28, 30.1, 1.5)], "fen", dict(andar="Run", zancada=2.8, reposo="Ready1H")), (FUE + .30, [(FUE + .30, 30.1, 1.5), (FUE + .62, 31.1, 1.7)], "fen", dict(andar="WADead01", reposo="WADead01")), (ACA, (31.2, .3), 160, dict(reposo="WADead01"))]}[i]
        d.gente(i, [(0, (x, z), "nuevo", oc), (V_, (x, z), "marda", dict(yg=yg, reposo="ReadyBow")), *fin_], ve=[(V_, "marda"), (PEL + 1.6, "olmo" if i == "da" else "marda"), (PEL + 4.8, "fen" if i == "de" else "marda")], acc=[(FLE - .55, "AttackBow", 1.0), (PEL + .65, "AttackBow", 1.0), (PEL + 1.6, "AttackBow", 1.0), *{"da": [(TIR + .07, "CombatWound", 1.3)], "db": [(PEL + 2.4, "AttackBow", 1.0)], "de": [(FUE + .30, "Death", 3.2)]}[i]], rampa=[[t(V_), t(dict(da=TIR + .06, db=ACA).get(i, PEL + 2.3)), .10, -.33]], lleva=[lleva("arco", "L", V_, PEL + 2.2 if i == "de" else ACA)] + ([lleva("arma_garrote", "R", PEL + 2.3)] if i == "de" else []))
    d.gente("dc", [(0, (33, 3.2), 0, oc), (PEL + .2, [(PEL + .2, 32.6, 3.3), (PEL + .85, 30.2, 2.5)], "marda", dict(andar="Run", zancada=2.8, reposo="Ready1H")), (PEL + 2.6, (30.4, 6.2), 100, dict(reposo="WADead01"))], ve=[(PEL, "marda")], acc=[(PEL + .47, "Attack1H", 1.2), (PEL + 1.15, "Parry1H", 1.25), (PEL + 1.43, "Death", 1.1, 0, .70, None, [[0, .70], [.32, 1.0], [.49, 1.07], [1.18, 1.999]])], lleva=[lleva("arma_garrote", "R", PEL)])
    d.gente("dd", [(0, (33, 3.2), 0, oc), (PEL, [(PEL, 27.6, 13.4), (PEL + 1.2, 29.3, 8.0)], "sombra", dict(andar="Run", zancada=2.8, reposo="Ready1H")), (PEL + 5.02, (29.3, 8.1), 40, dict(reposo="WADead02"))], ve=[(PEL, "sombra")], acc=[(PEL + 1.3, "Parry1H", 1.1), (PEL + 4.2, "Parry1H", 1.2), (PEL + 4.78, "Death", 1.2)], lleva=[lleva("arma_garrote", "R", PEL)])
    d.capa("pasa", de="fen:bolillo.glb", a="nuevo:bolillo.glb", t=t(DAR), dur=.2); d.capa("tiro", t=t(TIR), de="olmo", a="da"); d.capa("explota", 31.9, 5.2, t=t(TIR + 1.36), yg=.05, radio=.8, dir=[0, 1, 0], humo=1.1, n=12, chispas=0, fuerza=.04, seca=1); d.capa("conjuro", t=t(FUE), de="fen", a="de", vuelo=.3, carga=.55, tam=.55, fuerza=1.1)
    d.pon("flecha", 35.367, .632, 2.43, -14, 1.35, de=FLE, exacto=1)      # 10 cm dentro del poste (30-dic: flotaba 1.2 yd delante)
    for z, a, b in ((PEL + 1.40, "marda", "dc"), (PEL + 1.65, "sombra", "dd"), (PEL + 4.42, "sombra", "dd")): d.capa("chispazo", t=z, entre=[a, b], h=.66, fuerza=.17 if a == "marda" else .35, sacude=0)
    S1 = dict(sigue=True)
    d.cam(r(0), (-18.0, 1.2, -1.2), (-29.0, 1.35, -4.8), 40, (-16.5, 1.6, -.9), (-24, 1.4, -4.4))
    d.v(c("i1", -.35), "pp", "nuevo", s=-1, ang=24, lejos=1.7, **S1)
    d.v(c("i1", 2.0), "pm", "nuevo", s=1, ang=9, lejos=3.3, h=.72, fov=42, **S1)
    d.v(c("i2", -.15), "pp", "olmo", s=1, ang=30, lejos=1.7, **S1)
    d.v(c("i3", -.12), "pp", "nuevo", s=1, ang=46, lejos=1.6, **S1)
    d.v(c("i4", -.35), "pm", "fen", s=1, ang=12, lejos=2.2, **S1)
    d.v(c("i4", 2.4), "pg", "nuevo", s=-1, medio=0, ang=36, lejos=5.0, h=.55, alto=.5, fov=42, **S1)
    d.v(c("i5", -.15), "pp", "ines", s=-1, ang=20, lejos=1.6, **S1)
    d.v(c("i6", -.12), "pm", "fen", s=1, ang=14, lejos=2.0, **S1)
    d.v(c("i6", .55), "dos", "nuevo", "fen", s=-1, ang=62, lejos=2.5, h=.84, fov=38, **S1)
    d.v(c("i9", -.3), "pp", "marda", s=-1, ang=30, lejos=1.6, **S1)
    d.v(c("i10", -.3), "pm", "nuevo", s=1, ang=26, lejos=1.9, h=.8, **S1)
    d.v(c("i10", 2.05), "pg", "nuevo", s=1, medio=0, ang=28, lejos=4.6, h=.6, alto=.2, fov=42, **S1)
    d.v(f("i10", -1.3), "pp", "nuevo", s=-1, ang=8, lejos=1.3, **S1)
    d.cam(f("i10", .05), (20.4, 2.3, 7.0), (30.5, 2.1, 2.6), 44, (21.2, 2.2, 6.4), (30.5, 2.3, 2.8))
    d.v(c("i11", .9), "pp", "nuevo", s=-1, ang=32, lejos=1.5)
    d.cam(FLE - .02, (32.5, 2.75, 2.75), (35.02, 2.63, .31), 26, (32.6, 2.74, 2.65), (35.08, 2.634, .26))
    d.cam(FLE + .5, (28.2, 10.6, 2.4), (36.3, 11.4, 5.4), 46, (28.8, 10.7, 2.8), (36.3, 11.3, 5.4), 43)
    d.v(PEL + 1.02, "dos", "marda", "dc", ang=66, lejos=3.4, s=1)
    d.v(PEL + 1.95, "pm", "olmo", s=1, ang=34, lejos=2.7, h=.76, alto=-.25)
    d.cam(TIR + .14, (23.4, 1.5, 9.0), (35.6, 10.0, 5.2), 46, (23.6, 1.5, 8.9), (32.8, 2.2, 5.3))
    d.v(PEL + 4.13, "dos", "sombra", "dd", ang=60, lejos=3.0, s=-1)
    d.cam(PEL + 5.03, (23.4, 1.8, .55), (29.4, 1.25, 2.1), 42, (23.7, 1.75, .6), (30.0, 1.1, 2.0))      # sobre el hombro de Fendrel: su mano, la bola y el Defias de frente
    d.v(c("i13", -.3), "pp", "marda", s=-1, ang=24, lejos=1.7, sigue=True)
    d.cam(c("i13", 1.4), (27.0, 2.5, 5.4), (12, 1.3, 2.4), 20, (26.8, 2.4, 5.3), (4, 1.2, 1.2), 14)
    d.v(VOL + .15, "pp", "nuevo", s=1, ang=14, lejos=1.5)
    d.v(VOL + 1.75, "pg", "nuevo", s=1, medio=0, ang=152, lejos=4.6, h=.62, alto=.25, fov=40)
    d.v(c("i14", -.25), "pm", "sombra", s=-1, ang=26, lejos=1.8)
    d.v(c("i15", -.15), "pp", "ines", s=-1, ang=30, lejos=1.5)
    d.v(c("i16", -.2), "pp", "fen", s=1, ang=26, lejos=1.5)
    d.v(f("i16", -.6), "pp", "marda", s=-1, ang=30, lejos=1.6)
    d.cam(f("i16", .55), (21.6, 1.5, 4.6), (30, 1.6, 3.3), 40, (21.2, 2.0, 4.9), (30, 1.9, 3.3))
    d.cam(d.b - 1.3, (65.5, -8.5, -37.5), (76, -8.4, -45), 46, (66.6, -8.45, -38.3), (76.6, -8.5, -45.2), 44)      # lo que hay detrás de la puerta del granero: la boca de la mina bajando
    d.capa("motas", 10, 3, t1=d.b, yg=.4, radio=16, alto=4, n=90, color="#ffc98a", tam=.018, op=.35)
    d.fin(); labios("escolta", "nuevo", [[VOL + .35, 0], [VOL + .55, .75], [VOL + .95, .6], [VOL + 1.2, 0]])      # «abre la boca. La cierra. Se va.»
KEG = "/videos/_kit_atlas3d/wx/world/generic/human/passivedoodads/deadminepowderkeg/deadminepowderkeg.glb"; HD = "/videos/_kit_atlas3d/wx/world/generic/human/passivedoodads/"; SACO = HD + "sacks/plaguedgrainsack01.glb"
PLATO = lambda mano="L", de=None, a=None, **k: lleva("plato_sopa", mano, de, a, .8, dict(modo="cuelga", mano=mano, punto=[0, .085, -.235 if mano == "L" else .235], eje=[0, 1, 0], cara=[1, 0, 0], cierra=.75, libra=.05), **k)
ALZA = lambda q, mano, op, corre=(.40, -.34, -.12), hueso="Head", apunta=None, polo=None: dict(**({"polo": [polo[0], polo[1], polo[2] if mano == "L" else -polo[2]]} if polo else {}), **({"apunta": [apunta[0], apunta[1], apunta[2] if mano == "L" else -apunta[2]]} if apunta else {}), mano=mano, a=q, hueso=hueso, corre=[corre[0], corre[1], corre[2] if mano == "L" else -corre[2]], palma=.02, cierra=.5, op=op)
def MANO(m, op, mueve, orienta, dedos, punto=(0, 0, 0), a="nina", **k):
    """la mano de la niña (igual que en actos_p2): dónde va desde la cabeza, hacia dónde apuntan dedos y palma, y cuánto se cierran (nudillo, punta, pulgar en °)"""
    return dict(mano=m, a=a, hueso="Head", corre=[0, 0, 0], mueve=mueve, palma=0, polo=[-.2, -1., -.35 if m == "L" else .35], orienta=orienta, punto=list(punto), dedos=dict(n=["36", "40", "ThumbL"] if m == "L" else ["38", "41", "ThumbR"], g=dedos), op=op, **k)
def cargado(g, de, a, hueso="SpineUp", pos=(.42, -.12, 0), rot=(0, 0, 0), esc=.8): return dict(gltf=g, hueso=hueso, pos=list(pos), rot=list(rot), esc=esc, de=t(de), a=t(a))
def sopa():
    d = Dir("sopa", "colina", dict(hope=1, marda=-1)); r = lambda s: d.a + s; c = lambda l, m=0.: T[l] + m; f = lambda l, m=0.: fin(l) + m
    OL = (19., -13.5); HO = (18.02, -13.35); MA = (20.25, -13.65); LL = c("a1", -.35); PAS = c("a5", -.29); PAN = c("a7", -.2); SER = f("a8", .1); DA = f("a9", 1.35); SIR = f("a9", .1); FSI = c("a10", -.3); MD = (18.70, -14.32); W = dict(zancada=2.1); FI = [(21.7 + i * 1.25, -13.45 + .16 * (-1) ** i) for i in range(7)]
    d.gente("hope", [(0, HO, OL), (f("a2", -.12), [(f("a2", -.12), *HO), (c("a3", .3), 17.75, -12.35)], (16.6, -12.6), W), (c("a3", 1.0), [(c("a3", 1.0), 17.75, -12.35), (c("a4", .2), *HO)], OL, W), (c("a5", 2.0), HO, (18.82, -12.40)), (c("a6", -.3), HO, OL), (FSI, HO, MD)], a_quien="marda", papel="hope_b",
            ve=[(r(0), OL), (r(1.5), "pb"), ("a1", OL), (c("a2", .1), "marda"), (f("a2", -.05), (16.6, -12.6, .9)), (c("a3", 1.1), "marda"), (c("a4", 1.5), OL), (c("a4", 2.6), "marda"), (c("a5", 2.0), "pg"), (c("a5", 4.0), OL), (c("a6", .2), "marda"), (c("a7", .2), OL), (c("a8", -.2), "marda"), (SER, OL), (DA, "marda"), (f("a10", .8), (24, -9, 1.6))],
            acc=[(r(-.5), "CookingLoop", 1, 5.6), (c("a3", -.1), "EmoteUseStanding", 1.1), (c("a4", .3), "CookingLoop", 1, 1.6), (c("a5", .2), "CookingLoop", 1, 1.8), (c("a6", .3), "CookingLoop", 1.1, f("a8", .1) - c("a6", .3)), (SER, "CookingLoop", .8, DA - SER)], quieto=True,
            toca=[ALZA("hope", "L", [[c("a5", 1.3), 0], [c("a5", 1.8), .75], [c("a5", 2.3), .75], [c("a5", 2.7), 1], [c("a5", 3.32), 1], [c("a5", 3.75), 0]], (.56, -.38, -.16)), ALZA("hope", "L", [[SER - .3, 0], [SER + .1, 1], [DA + .35, 1], [DA + .36, 0]], (.34, -.36, -.23)), ALZA("hope", "L", [[FSI - .02, 0], [FSI, .7], [FSI + .28, 1], [FSI + .80, 1], [FSI + 1.2, 0]], (.56, -.38, -.16))],
            lleva=[lleva("cucharon", "R", None, SIR), lleva("cucharon", "R", SIR, FSI, 1., dict(modo="apoya", mano="R", en=[.42, 1.52, .34], inclina=[0, -98], punto=[0, 0, 0], eje=[1, 0, 0], cara=[0, -1, 0], gira=125), nombre="cuch_sirve"), PLATO("L", c("a5", 1.86), c("a5", 3.25)), PLATO("L", SIR - .04, FSI + .72, nombre="plato_hope")])
    d.gente("marda", [(0, [(r(-.5), 34.0, -11.0), (r(1.8), 30.4, -13.4)], (20, -13.5), W), (r(2.6), MA, "hope"), (PAS, (20.5, -15.1), (21.6, -11.0)), (c("a5", 2.4), [(c("a5", 2.4), 20.5, -15.1), (c("a5", 3.7), 21.3, -14.6)], "hope", W), (c("a6", -.2), (21.3, -14.6), "hope"), (PAN, [(PAN, 21.3, -14.6), (PAN + 1.3, 19.6, -15.0)], "hope", W), (c("a8", -.3), (19.6, -15.0), "hope"), (SER, [(SER, 19.6, -15.0), (SER + 1.0, *MD)], "hope", W), (f("a10", -.2), [(f("a10", -.2), *MD), (f("a10", .45), 19.75, -14.45), (d.b + .5, 25.0, -9.2)], 0, W)], papel="mayor", a_quien="hope",
            ve=[(r(0), (20, -13, 1.5)), (r(2.6), (19, -13.5, .8)), ("a1", "hope"), (c("a4", 2.6), (20.6, -14.6, .7)), (c("a5", .5), "hope"), (c("a5", 2.6), (21, -14, .5)), (c("a5", 4.0), "hope"), (c("a7", 1.0), "hope"), (SER + .4, (19.1, -13.7, .95)), (c("a10", .2), "hope"), (f("a10"), None)],
            acc=[(c("a3", .1), "EmoteTalk", .85), (c("a5", 1.0), "EmoteTalkSubdued", .85), (c("a5", 3.9), "EmoteTalk", .85), (c("a7", 1.2), "EmoteTalk", .85), (c("a9", .05), "EmoteNo", 1.0)], quieto=("a1", "a3", "a5", "a7", "a9"), toca=[dict(mano="L", a="hope", hueso="HandL", corre=[-.03, -.08, .46], palma=0, cierra=.75, op=[[FSI - .02, 0], [FSI, .25], [FSI + .34, 1], [FSI + .84, 1], [FSI + 1.24, 0]]), ALZA("marda", "L", [[FSI + .84, 0], [FSI + 1.24, 1], [d.b, 1]], (.34, -.42, -.23)), *[dict(ALZA("marda", m, [[c("a9", -.345), 0], [c("a9", -.32), 1], [FSI - .015, 1], [FSI - .003, 0]], (.02, -.78, -.27)), cierra=.35) for m in "LR"]], lleva=[PLATO("L", FSI + .72)])      # 28-dic: toma la orilla de enfrente con la izquierda; las dos lo sostienen .38 s y luego Hope suelta
    d.pon("cucharon", 18.635, -13.186, suelo("colina", OL[0] + .105, OL[1] + .042) + 1.069, 0, 1, de=FSI); g, h = math.radians(-21.3) / 2, math.radians(30) / 2; d.ad[-1]["q"] = [math.sin(h) * math.sin(g), math.sin(h) * math.cos(g), math.cos(h) * math.sin(g), math.cos(h) * math.cos(g)]      # Hope lo deja recargado en el borde, igual que en sopa2 (antes se esfumaba en el corte)
    # 27-dic (Tlacuache: la fila parecía estampada con el mismo sello): cada quien espera a su modo — uno con el plato vacío contra el pecho, uno de manos juntas platicando con el de atrás, uno que se soba la nuca, uno con el plato colgando y viendo al grifo
    quedo = lambda k, m, co, t0=-1., t1=99.: ALZA(k, m, [[r(t0), 0], [r(t0 + .5), 1], [r(t1), 1], [r(t1 + .6), 0]], co)
    ESP = dict(pa=(.8, [(r(0), "hope"), (r(4), (20.6, -14.6, .7)), (r(6.5), "marda"), (r(15), "hope"), (c("a7", .3), "marda")], ([PLATO("L", None)], [quedo("pa", "L", (.30, -.34, -.16))]), lambda x, z: (x - 3, z - .3)),
        pd=(1.15, [(r(0), "pe"), (r(5.2), "hope"), (r(9), "pe"), (r(17), "marda"), (r(24), "pe")], ([], [quedo("pd", "R", (.30, -.50, .02)), quedo("pd", "L", (.32, -.46, -.02))]), lambda x, z: (x - 2, z + 1.6)),
        pe=(.9, [(r(0), "pd"), (r(3), (27, -6, 1.2)), (r(7), "pd"), (r(14), "hope"), (c("a7", .3), "marda")], ([], [ALZA("pe", "R", [[r(1.0), 0], [r(1.6), 1], [r(4.6), 1], [r(5.3), 0], [r(19), 0], [r(19.6), 1], [r(22.5), 1], [r(23.2), 0]], (.02, .02, .10))]), lambda x, z: (x - 2, z - .9)),
        pf=(1.05, [(r(0), (14, -6, 2.)), (r(8), "hope"), (r(13), (28, -9, 1.2)), (r(20), "hope")], ([PLATO("R", None)], [quedo("pf", "R", (.20, -.62, .16))]), lambda x, z: (x - 2, z + 1.)))
    for i, k in enumerate(("pb", "pa", "pg", "pd", "pe", "pf")):
        x, z = FI[i]; x2, z2 = FI[max(i - 1, 0)]
        if k == "pb": d.gente(k, [(0, (20.2, -13.5), "hope"), (r(2.6), [(r(2.6), 22.6, -11.6), (r(7.2), 25.9, -10.3)], 0, W), (r(7.3), (25.9, -10.3), (21, -13), dict(reposo="WAStandEat"))], ve=[(r(0), OL)], lleva=[PLATO("L", r(.4))], toca=[ALZA(k, "L", [[r(0), 0], [r(.4), 1], [r(8), 1], [r(8.4), 0]], (.34, -.42, -.23))])
        elif k == "pg": d.gente(k, [(0, FI[1], "hope"), (c("a4", .5), [(c("a4", .5), *FI[1]), (c("a5", 1.7), 18.82, -12.40)], "hope", W), (c("a5", 3.9), [(c("a5", 3.9), 18.82, -12.40), (c("a7"), 24.5, -7.5)], 0, W)], ve=[(r(0), "hope")], acc=[(c("a5", 3.74), "EmoteYes", 1)], lleva=[PLATO("L", c("a5", 3.25))], toca=[dict(mano="L", a="hope", hueso="HandL", corre=[.0, -.06, .475], palma=0, cierra=.75, op=[[c("a5", 2.35), 0], [c("a5", 2.85), 1], [c("a5", 3.35), 1], [c("a5", 3.72), 0]]), ALZA(k, "L", [[c("a5", 3.35), 0], [c("a5", 3.72), 1], [c("a7", 2), 1]], (.34, -.42, -.23))])
        else: ES, VE, LL_, GI = ESP[k]; d.gente(k, [(0, (x + .9, z), GI(x, z), dict(velRep=ES)), (c("a5", 3.4) + i * .22, [(c("a5", 3.4) + i * .22, x + .9, z), (c("a5", 4.3) + i * .22, x + .1, z)], GI(x, z), dict(W, velRep=ES))], ve=VE, lleva=LL_[0], toca=LL_[1], acc=[(r(2.5 + i * 1.7), ("EmoteCry", "EmoteTalkSubdued", "EmoteYes")[i % 3], .8)])
    S1 = dict(sigue=True)
    d.cam(r(0), (13.6, 2.7, -8.4), (22.5, 1.0, -13.4), 44, (14.6, 2.4, -9.2), (22.5, 1.1, -13.2))
    d.cam(r(1.5), (19.0, 2.02, -14.12), (19.78, 1.42, -13.45), 40, (19.1, 1.96, -14.02), (19.78, 1.42, -13.45))
    d.v(r(2.6), "pg", "marda", "hope", s=1, ang=68, lejos=4.0)
    d.v(c("a1", -.25), "pp", "marda", "hope")
    d.v(c("a2", -.15), "pp", "hope", "marda", ang=22, lejos=1.7)
    d.v(c("a3", -.15), "pm", "marda", "hope", ang=30)
    d.v(c("a4", -.15), "pp", "hope", "marda", ang=26)
    d.cam(c("a4", 2.1), (18.7, 1.25, -15.1), (20.2, .95, -13.7), 34, (18.85, .95, -15.0), (20.2, .62, -13.7))
    d.v(c("a5", -.25), "pg", "marda", s=1, medio=0, ang=38, lejos=3.1, h=.52, alto=.1, fov=40)
    d.v(c("a5", 1.9), "dos", "hope", "pg", s=1, ang=46, lejos=2.7)
    d.v(c("a5", 3.8), "pm", "marda", "hope")
    d.v(c("a6", -.2), "pp", "hope", "marda")
    d.v(c("a7", -.25), "pg", "marda", "hope", s=-1, ang=58, lejos=4.0, sigue=True)
    d.v(c("a7", 1.5), "pp", "marda", "hope", s=-1)
    d.v(f("a7", .25), "ma", "hope", hueso="HandR", s=1, ang=40, lejos=1.05, alto=.3)
    d.v(c("a8", -.25), "pp", "hope", "marda", ang=16, lejos=1.3)
    d.v(c("a9", -.3), "pp", "marda", "hope", s=-1, ang=18, lejos=1.45, sigue=True)
    d.cam(SIR, (18.98, 1.92, -14.2), (18.47, 1.38, -13.42), 40, (18.88, 1.88, -14.06), (18.47, 1.37, -13.42)); d.capa("sirve", t=t(SIR + .12), dur=1.15, plato="plato_hope", cucharon="cuch_sirve")
    d.v(c("a10", -.3), "dos", "hope", "marda", s=1, ang=62, lejos=3.2)
    d.v(c("a10", 1.0), "pp", "hope", "marda", ang=14, lejos=1.3)
    d.cam(f("a10", .5), (15.4, 2.5, -15.6), (21.5, 1.2, -12.4), 42, (14.6, 2.9, -16.2), (21.5, 1.4, -12.2))
    d.capa("motas", 19, -13, t1=d.b, yg=.3, radio=8, alto=4, n=50, color="#ffe9c0", tam=.014, op=.3)
    ox, oz = OL[0] + .105, OL[1] + .042; d.capa("fogata", ox, oz, yg=suelo("colina", ox, oz) + .05, color="#ffb468", alto=.62, int=1.1, dist=6, brasas=14, sombra=False); d.capa("vapor", ox, oz, yg=suelo("colina", ox, oz) + .99, alto=1.25, ancho=.34, n=20, op=.17, viento=[.25, .12]); d.capa("vapor", ox + .35, oz - .1, yg=suelo("colina", ox, oz) + .25, alto=2.6, ancho=.22, n=14, op=.10, color="#8d8780", vel=.16, viento=[.7, .3])
    # los grifos del maestro de vuelo, vivos y posados en su percha: alas plegadas, desfasados, uno se sacude mientras el otro mira a la fila
    d.gente("ga", [(0, (29.21, -32.96), (12, -14), dict(yg=2.1))], acc=[(r(4.5), "Settle", 1.0), (c("a4", 1.0), "MountSpecial", .9), (c("a8"), "Settle", 1.0)]); d.gente("gb", [(0, (22.61, -32.67), (34, -12), dict(yg=2.0))], acc=[(r(1.0), "MountSpecial", .85), (c("a3", 1.0), "Settle", .9), (c("a7", .5), "MountSpecial", .9), (c("a10"), "Settle", 1.0)])
    d.fin()
def asamblea():
    d = Dir("asamblea", "cubierta", dict(mam=1, edwin=1, nuevo=-1, nina=-1, verde=-1, tomas=-1), yg=2.); r = lambda s: d.a + s; c = lambda l, m=0.: T[l] + m; f = lambda l, m=0.: fin(l) + m
    import sets2; Q = sets2.cub; W = dict(zancada=2.2); MT = (9.2, 13.2); CJ = (13.0, 13.7); y = Q(*MT); yc = Q(*CJ); BR = (9.6, 11.2); SUB = f("b3", -.35); BAJ = c("b8", -.7); MZ = c("b17", -.45); NU = (10.7, 17.1); EN = lambda z: d.a + (round((z - d.a) * 30) - .5) / 30 + .001; X1 = EN(c("b20", .7)); X2 = EN(c("b20", 2.7)); CHI = lambda gira, baja: dict(hacia="nina", gira=gira, baja=baja)      # X1-X2: su «Nada, chaparra» con la barbilla arriba y la cámara a la altura de ella: agachado se le veía furioso (30-dic, Ajolote)
    d.pon(HD + "tables/inntable.glb", *MT, y, 90, 1.15); d.pon(HD + "crates/stormwindcrate01.glb", *CJ, yc - .02, 8, .62); d.pon("/videos/novela_vancleef/exp/crudo/cauldron.glb", 5.7, 14.6, Q(5.7, 14.6), 30, .62); d.pon(KEG, 7.5, 16.2, Q(7.5, 16.2), 40, 1.05); [d.pon("plato_sopa", x, z, y + 1.19, g, .85) for x, z, g in ((8.3, 13.6, 0), (10.2, 12.9, 80))]; d.pon("pan", 9.1, 13.3, y + 1.19, 30, .8, tinte=[.76, 1.1, .36])
    d.gente("mam", [(0, (8.4, 11.2), (9, 18)), (c("b1", -2.3), [(c("b1", -2.3), 8.4, 11.2), (c("b1", -.45), *BR)], "nuevo", dict(zancada=2.6)), (c("b1", -.4), BR, "nuevo"), (c("b12", -1.7), [(c("b12", -1.7), *BR), (c("b12", -.4), 8.0, 11.2)], "nuevo", dict(zancada=2.6)), (c("b12", -.35), (8.0, 11.2), (8.6, 18)), (c("b16", -1.8), [(c("b16", -1.8), 8.0, 11.2), (c("b16", -.4), 9.2, 11.3)], "nuevo", dict(zancada=2.6)), (c("b16", -.35), (9.2, 11.3), (10, 18))], a_quien={"*": "nuevo", "b13": "edwin"},
            ve=[(r(0), (9, 12.6, 3.4)), (r(3.2), (10, 19, 2.8)), (c("b1", .4), (9.6, 13, 3.6)), (c("b1", 1.2), "nuevo"), (SUB, "edwin"), (c("b7", .4), "nuevo"), (c("b12", -.1), (8.6, 13, 3.6)), (f("b12", .15), (5.7, 14.4, 2.4)), ("b15", "tomas"), (c("b16", -.2), (9.4, 12.8, 3.5)), (c("b16", 1.8), "nuevo"), (MZ + .3, "nina"), ("b20", "nuevo")],
            quieto=("b1", "b16"), acc=[(c("b16", 2.2), "EmoteNo", .7)], toca=[ALZA("mam", "L", [[r(0), 1], [SUB, 1], [SUB + .5, 0], [c("b12", -.6), 0], [c("b12", -.1), 1], [c("b14"), 1], [c("b14", .5), 0], [c("b16", -.6), 0], [c("b16", -.1), 1], [c("b16", 2.0), 1], [c("b16", 2.7), 0]], (.66, -.46, -.34))], lleva=[lleva("lista", "L", esc=1.7, ag=dict(modo="pinza", mano="L"))])
    EB = [(BAJ, *CJ), (BAJ + .7, 12.5, 15.3)]; E10 = c("b10", -.2); MIR = (11.65, 16.35)
    d.gente("edwin", [(0, (15.8, 11.9), "mam"), (c("b2"), [(c("b2"), 15.8, 11.9), (SUB, 13.1, 12.6)], CJ, W), (SUB - .9, CJ, (11.5, 20), dict(fijo=yc + .75)), (BAJ, CJ, "nuevo", dict(fijo=yc + .75)), (BAJ + .05, [(BAJ + .05, *CJ), (BAJ + .14, CJ[0] + .08 * (12.92 - CJ[0]), CJ[1] + .08 * (14.85 - CJ[1])), (BAJ + .42, 12.92, 14.85)], "nuevo", dict(cae=[t(BAJ + .27), yc + .75, yc], zancada=2.2)), (BAJ + .43, [(BAJ + .43, 12.92, 14.85), (BAJ + 1.0, 12.6, 15.0)], "nuevo", W), (E10, [(E10, 12.6, 15.0), (E10 + 1.2, *MIR)], "nuevo", W), (E10 + 1.25, MIR, "nuevo"), (c("b12"), MIR, "mam"), (c("b14", -1.1), MIR, "nuevo"), (c("b16", -.2), MIR, "mam"), (MZ + .5, MIR, "nina"), (f("b18", .02), [(f("b18", .02), *MIR), (f("b18", 1.4), 13.3, 14.9)], (16.5, 12.5), dict(zancada=1.9))], a_quien={"*": "nuevo", "b18": "nina"},
            ve=[(r(0), "mam"), (c("b2", .2), "nuevo"), (SUB, (13, 13.7, 2.6)), (SUB + .6, (9, 20, 3)), (c("b4", 1.2), (15, 22, 3)), ("b5", (11, 21, 3)), (f("b6", .2), (13, 19, 2.6)), ("b7", "nuevo"), (c("b7", 2.0), (15.5, 18.5, 2.4)), (BAJ - .5, "nuevo"), ("b11", "verde"), ("b12", "mam"), ("b14", (13, 23, 3)), ("b15", "tomas"), ("b16", "mam"), (c("b16", 2.4), "nuevo"), (MZ + .2, "nina"), (f("b18", .4), (16.5, 12.5, 3)), (c("b20", 2.4), "nuevo")], acc=[(c("b4", .1), "EmoteTalkQuestion", .8), (c("b6", 2.1), "EmoteYes", .8), (c("b6", -.05), "EmoteTalk", 1.0), (c("b10", 1.6), "EmoteTalk", .85), (c("b18", .05), "EmoteTalk", .9)], quieto=("b4", "b6", "b8", "b10", "b18"))
    d.gente("nuevo", [(0, NU, "mam", dict(reposo="WAStandEat")), (c("b2", -.3), NU, "mam"), (SUB, NU, "edwin"), (c("b11"), NU, "verde"), (f("b11"), NU, "edwin"), (c("b12", .4), NU, "mam"), (c("b14", -.4), [(c("b14", -.4), *NU), (f("b14", .1), 9.7, 18.0)], (14, 25), W), (c("b16", -.3), (9.7, 18.0), "mam"), (MZ + .6, (9.7, 18.0), "nina"), (c("b20", -.5), (9.7, 17.6), "nina", dict(reposo="KneelLoop"))], a_quien={"b2": "mam", "b7": "edwin", "b9": "edwin", "b14": "mam", "b20": "nina"},
            ve=[(r(0), "mam"), (SUB, "edwin"), ("b11", "verde"), (f("b11", .3), "edwin"), ("b12", "mam"), (c("b14", -.2), (15, 25, 3)), ("b15", "tomas"), (c("b16", .2), "mam"), (c("b16", 1.9), (9.9, 17, 2.4)), (MZ + .3, "nina"), (c("b18"), "edwin"), (c("b19"), "nina"), (c("b20", .15), (9.55, 16.0, 3.0)), (c("b20", .45), (10.6, 16.3, 3.0)), (X1, CHI(0, -16)), (c("b20", 1.35), CHI(16, -5)), (c("b20", 2.1), CHI(0, -15)), (X2, "nina"), (f("b20", .8), (9.9, 16.9, 2.2)), (f("b20", 2.1), "nina")], acc=[(c("b7", .1), "EmoteTalkQuestion", .75), (c("b14", .1), "EmoteTalkQuestion", .8)], quieto=("b2", "b7", "b9", "b20"),
            toca=[ALZA("nuevo", "L", [[r(0), 1], [c("b2", -.3), 1], [c("b2", .1), 1], [c("b14", -.5), 1], [c("b14", -.1), 0]], (.46, -.62, -.16)), ALZA("nuevo", "R", [[c("b16", -.6), 0], [c("b16", -.2), 1], [c("b17", .5), 1], [c("b18", -.3), 0]], (.40, -.42, -.12)), ALZA("nuevo", "R", [[c("b20", .15), 0], [X1 - .002, .9], [X1, 0]], (.46, -.46, -.20)), ALZA("nuevo", "R", [[X2 - .002, 0], [X2, .9], [c("b20", 2.8), 1], [f("b20", .7), 1], [f("b20", 1.6), 0]], (.42, -.36, -.06))], joroba=[[c("b19", .6), 0], [c("b20", .3), 5], [X1 - .002, 7], [X1, -5], [c("b20", 1.5), -2], [X2 - .002, -5], [X2, 3], [f("b20", .6), 5], [f("b20", 1.6), 15], [f("b20", 2.7), 11], [f("b20", 3.6), 13]], lleva=[PLATO("L", None, c("b14", -.4)), lleva("cucharon", "R", c("b16", -.4), c("b18", -.2), .62)])
    d.gente("nina", [(0, (9.35, 14.45), (10, 20), dict(reposo="WASit01", fijo=1.76)), (MZ, [(MZ, 9.5, 15.2), (MZ + .7, 10.0, 16.1)], "nuevo", dict(andar="Run", zancada=1.45)), (MZ + 1.05, (10.0, 16.1), "nuevo")], a_quien={"b17": "nuevo", "b19": "nuevo"}, ve=[(r(0), (9, 11.4, 3.2)), (r(3.4), (11, 17, 2.4)), ("b2", "nuevo"), (SUB, "edwin"), ("b16", "nuevo"), ("b18", "edwin"), ("b19", "nuevo"), (f("b20", -.9), (9.8, 16.8, 2.7)), (f("b20", .5), "nuevo"), (f("b20", 1.6), (9.9, 16.9, 2.5)), (f("b20", 2.6), "nuevo")], quieto=True, joroba=[[c("b19", -.3), 0], [c("b19", .3), 7], [c("b20", .4), 5], [c("b20", 1.6), 1], [f("b20", -.6), 6], [f("b20", .8), 4], [f("b20", 2.2), 10], [f("b20", 3.4), 8]])
    d.gente("verde", [(0, (7.5, 16.2), (10.5, 14), dict(fijo=Q(7.5, 16.2) + .6)), (c("b7"), (7.5, 16.2), "edwin", dict(fijo=Q(7.5, 16.2) + .6))], a_quien="edwin", ve=[(r(0), "mam"), (SUB, "edwin"), ("b12", (5.7, 14.4, 2.4))], acc=[(r(-.5), "EmoteEat", 1), (c("b5"), "EmoteLaugh", 1)], quieto=("b11",))
    d.gente("tomas", [(0, (14.6, 25.0), "mam", dict(reposo="WAStandEat")), (c("b15", -.3), (14.6, 25.0), "nuevo"), (f("b15", .6), (14.6, 25.0), "mam", dict(reposo="WAStandEat"))], a_quien="nuevo", ve=[(r(0), "mam"), (c("b15", -.4), "nuevo")], acc=[(c("b15", -.05), "EmoteWave", 1.0)], quieto=True, toca=[ALZA("tomas", "L", [[c("b15", -.7), 0], [c("b15", -.3), 1], [f("b15", .3), 1], [f("b15", .8), 0]], (.46, -.62, -.16))], lleva=[PLATO("L")])
    if os.path.exists(A + "/npc/cocinitas.glb"): d.gente("cocinitas", [(0, (6.3, 13.7), (9, 17)), (c("b12", 1.0), (6.3, 13.7), "mam")], ve=[(r(0), "mam")], acc=[(f("b12", -.1), "Jump", 1.1), (f("b12", .5), "Attack1H", 1.2), (f("b13", .1), "Attack1H", 1.0)], lleva=[lleva("cucharon", "R", esc=.7)])
    d.pon("plato_sopa", 11.0, 17.45, Q(11.0, 17.45) + .01, 20, .8, de=c("b14", -.35)); SE = ((7.3, 18.8), (12.7, 17.3), (14.3, 18.0), (8.7, 19.9), (11.6, 19.4), (13.3, 20.3), (7.3, 21.2), (15.8, 19.5), (10.2, 21.6), (16.6, 16.4)); PA = ((7.2, 23.5), (8.7, 23.8), (10.9, 24.4), (16.4, 22.6), (17.8, 20.2)); GR = c("b5", .02); CAL = f("b14", .15); ACA = f("b15", .15)
    for i, (x, z) in enumerate(SE + PA):
        SUBE_ = dict(zip("abcdefg", (1.4, 1.4, 2.5, 1.4, 1.4, 1.4, 2.5))); PAR_ = GR - 1.05 + (0, -.14, -.04, .05, -.09)[i // 2 % 5]      # acaban de pararse antes del corte de 13.15 (30-dic); se paran y se sientan con su animación, sin brinco
        s_ = i < len(SE); k = "b" if i == 8 else "abcdefg"[(i * 3 + (i > 6)) % 7]; m = "SitGround" if s_ else "WAStandEat"
        d.gente(f"g{i}", [(0, (x, z), (10.4, 12.5), dict(reposo=m)), (PAR_ + .3, (x, z), (13, 13.7), dict(reposo="Stand")), (f("b6", .5) + .16 * i, (x, z), (12, 14), dict(reposo=m))] if not s_ or i % 2 else [(0, (x, z), (10.4, 12.5), dict(reposo=m))], papel="d" + k, ve=[(r(0), "mam"), (SUB + .1 * (i % 5), "edwin"), (f("b6", .4), ("edwin", (x, z - .6, 2.6))[i % 2]), ("b7", "nuevo"), ("b8", "edwin"), ("b12", "mam"), (CAL, ((14.6, 25, 3.6), (x + .6, z - 1, 2.3))[i % 2]), (c("b15", .1), "tomas"), (ACA + .4, (x, z - .7, 2.2)), ("b16", "mam"), (c("b16", 2.2), "nuevo"), (MZ, "nina")],
                acc=[(PAR_, "SitGroundUp", SUBE_[k]), (f("b6", .5) + .16 * i - .02, "SitGroundDown", SUBE_[k])] * (s_ and i % 2) + [(GR + .04 * (i % 4), ("EmoteCheer", "EmoteShout", "EmoteCheer")[i % 3], 1.0)] * (not s_ or i % 2) + [(c("b6", -.1), "EmoteCheer", 1.0)] * (not s_), toca=[ALZA(f"g{i}", "L", [[r(0), 1]], (.46, -.62, -.16))] * (not s_), lleva=[PLATO("L")] if not s_ else [], prenda=[["Head_Item", d.b + 99]] if i == 4 else [])
        if s_: px, pz = {1: (13.4, 16.95), 3: (8.98, 18.78), 5: (12.85, 19.18), 7: (15.2, 18.42), 9: (15.85, 15.35)}.get(i, (x + (10.4 - x) * .09, z - .62)); d.pon("plato_sopa", px, pz, Q(px, pz) + .01, 40 * i, .8)      # los que se paran dejan el plato lejos de sus botas (30-dic)
    d.cam(r(0), (15.8, 6.6, 27.4), (10.6, 2.6, 15.5), 44, (15.2, 5.6, 25.6), (10.4, 2.7, 14.6))
    d.cam(r(2.55), (8.95, y + .50, 16.6), (9.4, y + .66, 14.45), 30, (9.1, y + .52, 16.2), (9.4, y + .68, 14.45))
    d.v(c("b1", -.3), "pm", "mam", s=-1, ang=24, lejos=3.6, h=.70, alto=-.1, fov=40)
    d.v(c("b2", -.15), "pp", "nuevo", "mam", ang=24)
    d.v(c("b3", -.15), "pp", "mam", s=-1, ang=8, lejos=2.7, h=.74, alto=-.25)
    d.cam(SUB - .1, (11.8, yc + 1.3, 18.0), (13.0, yc + 1.5, 13.5), 40, (11.95, yc + 1.3, 17.5), (13.0, yc + 1.6, 13.6))
    d.cam(c("b4", .8), (14.8, 3.5, 24.2), (12.4, 3.2, 14.0), 36, (14.4, 3.4, 23.0), (12.6, 3.3, 14.0))
    d.cam(c("b5", -.1), (13.4, 5.3, 12.0), (11.4, 2.7, 19.4), 48, (13.1, 5.0, 12.6), (11.4, 2.8, 19.8))
    d.v(c("b5", 2.0), "pm", "g3", s=1, ang=24, lejos=2.6, h=.75, fov=40)
    d.v(c("b6", -.1), "pp", "edwin", s=-1, ang=30, lejos=1.8, alto=-.25)
    d.v(f("b6", .2), "pm", "g1", s=-1, ang=30, lejos=2.7, h=.62, alto=.3, fov=44)
    d.v(c("b7", -.3), "pm", "nuevo", "edwin")
    d.v(c("b7", 2.1), "ho", "edwin", "nuevo", sep=.6, atras=1.2)
    d.v(c("b8", -.2), "pg", "edwin", "nuevo", s=1, ang=52, lejos=4.6)
    d.v(c("b9", -.15), "pp", "nuevo", "edwin", ang=16, lejos=1.35)
    d.v(c("b10", -.25), "pm", "edwin", s=1, ang=22, lejos=2.5, h=.76, sigue=True)
    d.cam(c("b10", 1.9), (12.0, yc + 1.8, 19.0), (11.35, yc + 1.4, 16.6), 42, (11.92, yc + 1.75, 18.75), (11.35, yc + 1.45, 16.6))
    d.v(c("b11", -.25), "pp", "verde", s=-1, ang=22, lejos=1.6, alto=-.25)
    d.v(c("b11", 1.8), "ho", "edwin", "nuevo", sep=.5)
    d.v(f("b11", .15), "pp", "nuevo", "edwin", ang=20)
    d.v(c("b12", -.35), "pm", "mam", s=-1, ang=22, lejos=3.0, h=.78, alto=-.5, sigue=True)
    if os.path.exists(A + "/npc/cocinitas.glb"): d.v(f("b12", -.1), "pm", "cocinitas", s=1, ang=22, lejos=2.2)
    d.v(c("b13", -.2), "pp", "mam", s=-1, ang=10, lejos=2.8, h=.64, alto=-.15)
    d.v(c("b14", -.3), "pm", "nuevo", s=1, ang=26, lejos=2.4, sigue=True)
    d.cam(f("b14", .1), (16.6, 2.95, 15.2), (11.4, 2.75, 19.2), 40, (15.6, 2.95, 14.6), (10.2, 2.75, 19.2))
    d.v(c("b15", -.15), "pm", "tomas", s=-1, ang=18, lejos=3.2, h=.76, alto=.12)
    d.cam(f("b15", .15), (6.0, 3.0, 16.6), (11.4, 3.2, 20.0), 40, (6.4, 3.0, 17.2), (11.8, 3.2, 20.4))
    d.v(c("b16", -.25), "pp", "mam", s=-1, ang=26, lejos=2.9, h=.74, alto=-.3, sigue=True)
    d.v(c("b16", 1.9), "pm", "nuevo", s=-1, ang=20, lejos=2.0, h=.8)
    d.v(f("b16", .5), "ma", "nuevo", hueso="HandR", s=1, ang=34, lejos=1.0, alto=.22)
    d.v(MZ, "pg", "nina", s=1, medio=0, ang=22, lejos=2.0, h=.7, fov=40, sigue=True)
    d.v(c("b18", -.2), "pp", "edwin", "nina", ang=22, lejos=1.6)
    d.v(c("b19", -.2), "pp", "nina", "nuevo", s=1, ang=40)
    d.v(f("b19", .15), "dos", "nuevo", "nina", s=-1, ang=54, lejos=3.0, h=.62)
    d.v(c("b20", .7), "pp", "nuevo", "nina", s=-1, ang=20, lejos=1.28, h=.85, alto=-.24)
    d.v(c("b20", 2.7), "pp", "nina", "nuevo", s=1, ang=34, lejos=1.35)
    d.cam(f("b20", .3), (12.7, 3.5, 18.8), (9.7, 2.65, 16.92), 42, (12.4, 3.4, 18.45), (9.7, 2.6, 16.92))
    d.capa("motas", 11, 17, t1=d.b, yg=2, radio=8, alto=4, n=60, color="#ffc98a", tam=.016, op=.35)
    d.fin()
def cien():
    d = Dir("cien", "bodega", dict(nuevo=1, nina=-1)); r = lambda s: d.a + s; c = lambda l, m=0.: T[l] + m; f = lambda l, m=0.: fin(l) + m
    W = dict(zancada=2.1); CB = dict(zancada=1.9); CO = dict(andar="Run", zancada=1.45); CAE = r(1.15); RUE = r(2.5); X = -3.2; NI = (-2.95, -2.75); PIL = (2.1, -3.65); N0 = dict(fijo=0); BAJ = c("d1", .3); TOM = c("d4", .1); PAR = c("d6", -.1); DEJ = c("d6", 1.48); VA = c("d8", 2.1); ASI = c("d8", 5.0); SEN = (-1.2, -2.42); FRE_ = (-1.62, -2.44); NS = (-2.3, -2.55); PN = (-1.5, -1.4)
    d.capa("dados", id="barril", lista=[dict(gltf=PIEZA % "barril_rueda", r=.27, t0=CAE, t1=RUE, va=[list(d.e.uv(X, 3.6)), list(d.e.uv(-3.0, -2.2))], q=[0, 0, .7071, .7071], yg=1.2, brinca=.35, fase=.4)])
    d.gente("nuevo", [(0, [(d.a - 1.2, X, -.9), (CAE, X, 3.0)], 0, dict(yg=1.2, **CB)), (CAE + .02, (X, 3.0), (X, -4), dict(yg=1.2)), (BAJ, [(BAJ, X, 3.0), (BAJ + 1.5, X + .1, -.8), (c("d2", 1.9), -1.7, -3.6), (c("d3", .5), .6, -4.3), (TOM, *PIL)], (2.9, -3.7), dict(yg=.8, **W)), (TOM + .02, PIL, (2.9, -3.7), N0), (TOM + .9, [(TOM + .9, *PIL), (c("d5", .3), .9, -1.7), (PAR, *PN)], "nina", dict(CB, **N0)), (PAR + .02, PN, "nina", N0), (VA, [(VA, *PN), (VA + .9, -1.95, -1.8), (VA + 1.6, *FRE_)], "nina", dict(W, **N0)), (VA + 1.65, FRE_, "nina", N0), (ASI, SEN, "nina", dict(reposo="SitChairMed", **N0))], a_quien="nina",
            ve=[(r(0), None), (CAE + .1, (X, -2, .3)), ("d1", "nina"), (c("d3", .3), (2.9, -3.9, 1.2)), (c("d4", .4), "nina"), (c("d5", .4), "nina"), (c("d6", .9), (-1.6, -.2, 3.2)), (c("d6", 1.7), "nina"), (c("d7", .4), (-1.95, -1.8, 1.05)), (c("d8", .2), "nina"), (c("d8", 3.6), (-1.65, -2.4, .9)), (c("d8", 5.6), "nina"), (c("d8", 7.0), (-2, 0, 4.6)), (c("d8", 8.6), "nina"), (c("d10", .4), (-1.65, -2.45, .8)), (c("d11", 1.0), "nina"), (f("d11", .3), (-1.62, -3.05, .25)), (c("d12", .3), "nina"), (c("d13", -.5), (-1.65, -2.5, .9)), (c("d13", .2), "nina")],
            acc=[(CAE, "CombatWound", 1.1), (TOM + .15, "EmoteUseStanding", 1.2), (c("d6", .3), "EmoteTalkSubdued", .8), (c("d8", .2), "EmoteTalk", .8)], quieto=True,
            toca=[*[ALZA("nuevo", m, [[d.a - 1, 1], [CAE, 1], [CAE + .15, 0], [TOM + .35, 0], [TOM + .6, 1], [DEJ, 1], [DEJ + .3, 0]], (.36, -.06, -.27), "SpineUp", [.85, .1, .5]) for m in "LR"], ALZA("nuevo", "R", [[c("d7", -.3), 0], [c("d7", .3), 1], [c("d7", .975), 1], [c("d7", .99), 0]], (.46, -.36, -.21)), ALZA("nuevo", "L", [[c("d7", -.2), 0], [c("d7", .4), 1], [c("d7", .975), 1], [c("d7", .99), 0]], (.44, -.44, -.21)), ALZA("nuevo", "R", [[c("d8", 3.3), 0], [c("d8", 3.8), 1], [c("d8", 4.7), 1], [ASI, 0], [ASI + .6, .9], [f("d11", .2), .9], [f("d11", .7), 0]], (.46, -.42, -.12)), ALZA("nuevo", "L", [[c("d10", -.1), 0], [c("d10", .3), 1], [f("d11", .1), 1], [f("d11", .6), 0]], (.12, -.62, .22))],
            lleva=[dict(cargado(KEG, d.a - 2, CAE), plomo=0, corre=[.44, -.30, 0]), dict(cargado(KEG, TOM + .5, DEJ), plomo=0, corre=[.44, -.30, 0], exacto=1)])
    d.gente("nina", [(0, (-1.2, -4.6), (X, 2)), (CAE + .1, [(CAE + .1, -1.2, -4.6), (RUE - .1, *NI)], (X, 2), CO), (RUE, NI, "nuevo"), (c("d3", .1), [(c("d3", .1), *NI), (c("d3", .7), -1.4, -4.3), (c("d4", .1), .6, -4.6)], "nuevo", dict(CO, arranca=.25, **N0)), (c("d4", .12), (.6, -4.6), "nuevo", N0), (c("d5", -.1), [(c("d5", -.1), .6, -4.6), (c("d5", .8), -1.5, -4.2), (PAR + .2, -2.55, -2.3)], "nuevo", dict(CO, **N0)), (PAR + .25, (-2.55, -2.3), "nuevo", N0), (VA + .5, [(VA + .5, -2.55, -2.3), (VA + 1.0, *NS)], "nuevo", dict(andar="Walk", zancada=1.2, **N0)), (VA + 1.05, NS, "nuevo", N0), (c("d10", .3), [(c("d10", .3), *NS), (c("d10", .9), -1.78, -2.49)], "nuevo", dict(andar="Walk", zancada=1.2, **N0)), (c("d10", .95), (-1.78, -2.49), "nuevo", N0)], a_quien="nuevo",
            ve=[(r(0), "nuevo"), (CAE + .2, (X, -1, .3)), ("d1", "nuevo"), (c("d7", -.7), (-1.95, -1.8, 1.05)), (c("d7", .6), "nuevo"), (c("d8", 3.7), (-1.65, -2.4, .9)), (c("d8", 5.2), "nuevo"), (c("d10", .9), (-1.65, -2.45, .8)), (c("d11", 1.5), "nuevo"), (f("d11", .2), (-1.62, -3.05, .25)), (c("d12", -.5), (-1.75, -2.6, .9)), (c("d12", .5), "nuevo")], quieto=True,
            toca=[dict(mano="R", a="nuevo", hueso="HandR", corre=[0, .02, 0], palma=.03, cierra=.55, op=[[c("d10", .7), 0], [c("d10", 1.2), 1], [f("d11", .2), 1], [f("d11", .5), 0]]), MANO("R", [[f("d11", .4), 0], [c("d12", -.25), 1], [d.b, 1]], [[f("d11", .4), .28, -.05, .05], [c("d12", 1.6), .28, -.05, .05], [c("d12", 2.2), .25, -.11, .03]], [[d.a, .82, -.57, 0, -.57, -.82, 0]], [[d.a, 48, 42, 40]])], lleva=[dict(gltf=PIEZA % "reloj_cuelga", hueso="HandR", pos=[.040, -.074, -.054], plomo=90, esc=1.1, exacto=1, de=c("d12", -.2258))])
    d.pon(SACO, -1.55, -3.15, 0, 40, .75); d.pon("reloj", -1.55, -3.03, .176, 160, 1.0, a=c("d12", -.2258), exacto=1); d.pon(KEG, -1.75, -.95, 0, 70, .8, de=DEJ, suelto=1)      # carga el barril hasta el corte a la niña y lo deja mientras la vemos a ella
    S1 = dict(sigue=True)
    d.cam(r(0), (-1.0, 1.1, -4.2), (-3.2, 1.8, 1.2), 46, (-1.2, 1.0, -4.0), (-3.2, 2.2, 2.4))
    d.cam(CAE + .05, (-.6, 1.5, -2.7), (-3.1, .9, .3), 46, (-.95, 1.35, -2.6), (-3.0, .45, -1.7))
    d.v(c("d1", -.25), "pm", "nina", s=-1, ang=26, lejos=2.0, h=.7)
    d.v(c("d2", -.35), "pm", "nuevo", s=1, ang=24, lejos=1.9, h=.90, **S1)
    d.v(c("d3", -.15), "pg", "nina", s=1, medio=0, ang=30, lejos=3.0, h=.8, **S1)
    d.v(c("d4", -.15), "pm", "nuevo", "nina", s=1, sigue=True)
    d.v(c("d5", -.2), "pm", "nuevo", s=-1, ang=30, lejos=2.8, h=.7, fov=42, **S1)
    d.v(c("d6", -.2), "pp", "nuevo", "nina")
    d.v(c("d6", 1.5), "pp", "nina", "nuevo")
    d.v(c("d7", -.3), "ma", "nuevo", hueso="HandR", s=1, ang=24, lejos=.85, alto=.35)
    d.v(c("d7", 1.0), "pp", "nina", "nuevo", ang=16, lejos=1.3)
    d.v(c("d8", -.15), "pp", "nuevo", "nina", ang=20)
    d.cam(c("d8", 2.0), (.9, 1.75, 1.2), (-1.6, 1.0, -2.1), 40, (.5, 1.55, .5), (-1.7, 1.0, -2.3))
    d.v(c("d8", 3.7), "ma", "nuevo", hueso="HandR", s=1, ang=30, lejos=.9, alto=.32)
    d.v(c("d8", 4.6), "pm", "nuevo", "nina", s=1, ang=58, lejos=2.7, h=.62)
    d.v(ASI + 1.05, "pp", "nuevo", "nina", s=1, ang=22, lejos=1.5)
    d.v(c("d8", 7.0), "pm", "nina", "nuevo", ang=50)
    d.v(c("d8", 8.4), "pp", "nuevo", "nina", s=1, ang=14, lejos=1.3)
    d.v(c("d9", -.2), "pp", "nina", "nuevo", ang=46)
    d.v(c("d10", -.2), "dos", "nuevo", "nina", s=1, ang=64, lejos=3.0, h=.6)
    d.v(c("d10", 1.5), "ma", "nina", hueso="HandR", s=-1, ang=70, lejos=.85, alto=.3)
    d.v(c("d11", .9), "pp", "nina", "nuevo", ang=48)
    d.v(c("d11", 1.9), "pp", "nuevo", "nina", ang=18)
    d.cam(f("d11", .1), (-1.95, .80, -3.72), (-1.64, .22, -3.05), 34, (-1.86, .66, -3.56), (-1.64, .21, -3.04))
    d.v(c("d12", -.2), "ma", "nina", hueso="HandR", s=-1, ang=62, lejos=1.25, alto=-.12, fov=38)
    d.v(c("d12", .9), "pp", "nina", "nuevo", ang=50, lejos=1.75, h=.74, fov=38)
    d.v(c("d13", -.7), "pp", "nuevo", "nina", ang=48, lejos=1.8, h=.72, fov=38)
    d.v(f("d13", -.15), "dos", "nuevo", "nina", s=1, ang=70, lejos=3.4, h=.6)
    for z0, z1 in ((c("d7", 1.0), c("d8", -.15)), (c("d8", 7.0), c("d8", 8.4)), (c("d9", -.2), c("d10", -.2)), (c("d11", .9), c("d11", 1.9)), (c("d12", .9), c("d13", -.7))): lampara(d, z0, z1, 1.6, de="nina", corre=[.62, .3, .6], color="#ffc790", dist=2.2)
    d.capa("motas", -1, -1, t1=d.b, yg=.2, radio=5, alto=4, n=60, color="#ffdca8", tam=.014, op=.4)
    d.fin()
def despedida():
    comun1.LUGAR["bodega_d"] = dict(comun1.LUGAR["bodega"], g="bodega_d"); d = Dir("despedida", "bodega_d", dict(nuevo=1, nina=-1)); r = lambda s: d.a + s; c = lambda l, m=0.: T[l] + m; f = lambda l, m=0.: fin(l) + m
    W = dict(zancada=2.0); X = -3.45; PN = (-2.75, -.42); P1 = (X, 1.5); P2 = (-2.35, -2.35); BA = c("g2", -.3); DEJ = f("g3", .4); PAR = c("g6", -.5); HIN = f("g7", -.4); OID = f("g7", .5); ALZ = c("g9", -.5); IR = f("g9", -.05); NI = lambda gira, baja: dict(hacia="nina", gira=gira, baja=baja); COB = "/videos/novela_vancleef/set/cobija_atada.glb"; CAR = c("g9", 2.6)      # el costal se lo echa mientras la vemos a ella
    d.gente("nuevo", [(0, [(d.a - .8, X, 6.6), (r(2.3), *P1)], 0, dict(yg=2.0, **W)), (r(2.32), P1, "nina", dict(yg=1.0)), (BA, [(BA, *P1), (BA + 1.0, X - .1, -.7), (c("g3", -.1), *P2)], "nina", dict(yg=.8, **W)), (c("g3", -.08), P2, "nina"), (DEJ - .40, P2, (-3.42, -2.95), dict(reposo="KneelLoop")), (c("g4", .3), P2, "nina", dict(reposo="KneelLoop")), (PAR, [(PAR, *P2), (PAR + .9, -2.95, -1.75)], "nina", W), (PAR + .95, (-2.95, -1.75), "nina"), (HIN, (-3.13, -1.0), (-2.60, -.52), dict(reposo="KneelLoop")), (ALZ, (-3.12, -1.5), "nina"), (IR, [(IR, -3.12, -1.5), (IR + .9, -2.2, -2.9), (d.b + .6, -1.2, -7.0)], 0, W)], a_quien="nina",
            ve=[(r(0), (X, 0, 1.6)), (r(2.2), "nina"), (c("g2", .2), (-2, -6, 1.4)), (c("g2", 1.1), "nina"), (DEJ, (-3.4, -2.95, .3)), (c("g4", .35), NI(0, -16)), (c("g4", 1.1), NI(9, -20)), (c("g4", 1.9), NI(-4, -14)), (c("g4", 2.7), (-3.35, -2.9, .4)), (c("g4", 3.9), NI(-6, -14)), (c("g4", 4.9), NI(7, -20)), (c("g4", 5.6), NI(0, -15)), (c("g6", -.3), NI(0, -14)), (c("g6", .7), NI(10, -12)), (c("g6", 1.5), NI(0, -17)), (c("g6", 2.3), NI(-7, -20)), (HIN - .3, NI(0, -14)), (HIN - .029, NI(0, -8)), (ALZ, NI(0, -8)), (ALZ + .3, NI(0, -14)), (c("g9", 1.0), NI(6, -18)), (c("g9", 2.55), NI(0, -14)), (c("g9", 3.3), NI(-6, -18)), (IR + .6, None)], quieto=True, cierraDedos=True,
            toca=[ALZA("nuevo", "R", [[c("g6", -.3), 0], [c("g6", .3), 1], [f("g6"), 1], [f("g6", .5), 0]], (.34, -.50, -.20)), ALZA("nuevo", "L", [[c("g6", -.3), 0], [c("g6", .3), 1], [f("g6"), 1], [f("g6", .5), 0]], (.34, -.50, -.20)), ALZA("nuevo", "R", [[c("g9", .1), 0], [c("g9", .5), 1], [c("g9", .75), 1], [c("g9", 1.38), 0]], (.62, -.24, -.20)), *(dict(ALZA("nuevo", "R", q, (.092, .267, -.288), "Chest", (-1, .3, .12), (1, -2, -.2)), cierra=1) for q in ([[r(-1), 1], [DEJ - .08, 1], [DEJ - .06, 0]], [[CAR - .1, 0], [CAR - .02, 1]]))], joroba=[[c("g4", .3), 0], [c("g4", 1.2), 7], [c("g4", 2.1), 2], [c("g4", 3.1), 11], [c("g4", 4.0), 5], [c("g4", 4.8), 9], [c("g4", 5.9), 2], [HIN - .032, 7], [HIN - .029, -20], [ALZ - .1, -20], [ALZ + .3, 0]],
            lleva=[cargado(COB, z0, z1, "SpineUp", (-.14, -.02, -.05), (100.5, -22.6, 100.9), .8) for z0, z1 in ((d.a - 2, DEJ), (CAR, d.b + 9))])
    d.pon(COB, -3.42, -2.95, 0, 30, .8, de=DEJ, a=CAR)
    d.gente("nina", [(0, PN, (-2.6, -5), dict(reposo="WASit01")), (BA + .9, PN, "nuevo", dict(reposo="WASit01")), (c("g7", -.6), (-2.62, -.66), "nuevo")], a_quien={"*": "nuevo", "g8": None}, ve=[(r(0), (-2.6, -4, .4)), (r(1.3), "nuevo"), (c("g4", 2.8), (-2.8, -3, .3)), (c("g4", 4.6), "nuevo"), (c("g6", .4), (-2.9, -1.4, .9)), (c("g6", 2.2), "nuevo"), (HIN - .5, (-4.0, -.53, .65)), (ALZ + .1, "nuevo"), (IR + .4, "nuevo")], quieto=True)
    d.cam(r(0), (-1.5, .75, -3.6), (-3.1, 1.5, 1.2), 44, (-1.7, .8, -3.3), (-3.1, 1.2, .4))
    d.v(r(1.45), "pp", "nina", s=-1, ang=28, lejos=1.5)
    d.v(c("g1", -.05), "ho", "nuevo", "nina", s=-1, atras=1.0, sep=.6, fov=40) if 0 else d.v(c("g1", .5), "pm", "nuevo", s=1, ang=18, lejos=2.2, h=.85, alto=-.7)
    d.v(c("g2", -.1), "pg", "nuevo", s=-1, medio=0, ang=62, lejos=3.4, h=.6, fov=42, sigue=True)
    d.v(c("g3", -.2), "pp", "nina", "nuevo", ang=20)
    d.v(f("g3", .35), "pg", "nuevo", "nina", s=1, ang=60, lejos=3.8, h=.5)
    d.v(c("g4", .5), "pp", "nuevo", "nina", s=1, ang=24, lejos=1.6, h=.85, alto=-.22)
    d.v(c("g4", 2.6), "ma", "nuevo", hueso="HandR", s=1, ang=50, lejos=1.2, alto=.3)
    d.v(c("g4", 4.4), "pp", "nuevo", "nina", s=1, ang=14, lejos=1.35, h=.85, alto=-.20)
    d.v(c("g4", 6.0), "pp", "nina", "nuevo", ang=18)
    d.v(c("g5", -.2), "pp", "nina", "nuevo", ang=52, lejos=1.2)
    d.v(c("g6", -.4), "pm", "nuevo", s=1, ang=22, lejos=1.95, h=.8, alto=-.14, fov=38, sigue=True)
    d.v(c("g6", 1.5), "pp", "nuevo", "nina", s=1, ang=18, h=.85, alto=-.24)
    d.v(c("g7", -.6), "pp", "nina", "nuevo", ang=56)
    d.cam(HIN, (-4.34, 1.40, 1.28), (-2.80, 1.02, -.82), 38, (-4.22, 1.38, 1.12), (-2.80, 1.04, -.82))
    d.cam(c("g8", -.05), (-3.58, 1.32, .16), (-2.78, 1.20, -.80), 33, (-3.52, 1.31, .08), (-2.78, 1.20, -.80))      # desde el lado del oído: se ve la cara de ella y que él se lo dice ahí
    d.v(c("g9", -.45), "pm", "nuevo", "nina", s=1, h=.8, alto=-.28)
    d.v(c("g9", 1.4), "pp", "nina", "nuevo", ang=60)
    d.v(c("g9", 2.6), "pp", "nuevo", "nina", s=1, ang=16, lejos=1.4, h=.85, alto=-.20)
    d.cam(f("g9", .1), (-3.7, 1.75, 1.3), (-2.0, .8, -4.0), 44, (-3.75, 1.95, 1.6), (-1.8, .8, -5.0))
    for z0, z1 in ((c("g7", -.6), HIN), (c("g9", 1.4), c("g9", 2.6))): lampara(d, z0, z1, 1.9, de="nina", corre=[1.0, .2, .5], color="#ffbf80", dist=3.)
    d.capa("motas", -2, -2, t1=d.b, yg=.2, radio=5, alto=4, n=40, color="#a9c4ff", tam=.013, op=.35)
    d.fin(dict(clave=dict(color=VELA, int=1.5, ang=44), contra=dict(color=LUNA, int=2.6, ang=205)), luzSol=.32, exp=2.2, cielo=dict(arriba="#16203a", horizonte="#34405f", abajo="#1a2338", nubes=False))
def carta():
    d = Dir("carta", "camarote", dict(edwin=1, mam=-1, nuevo=-1), yg=.6); r = lambda s: d.a + s; c = lambda l, m=0.: T[l] + m; f = lambda l, m=0.: fin(l) + m; W = dict(zancada=2.1)
    # mesa (x 3-4.2, z -2.5..-1.4, tabla en y 1.49) · silla (2.6, -2.0) · portilla (6, -3.6) · cajones (4.64, 3.56, 1.5) · litera (-4.95, 1.46, 4.45) · puerta (.4, 6.6)
    import actos_p2; actos_p2.mampara(d, [[d.a - 1, -98]])      # la puerta, abierta hacia cubierta
    SI = (2.62, -2.02); PAP = (3.06, -2.445); VEN = (5.0, -3.45); LADO = (3.45, -.88); CAJ = (3.95, 3.33); PTA = (.40, 6.35); MB = (1.36, -2.80)
    PIE = c("f2", 2.2); LLE = c("f2", 4.3); VUE = f("f6", .1); SEL = c("f7", .1); COG = c("f8", -.1); IDA = f("f8", .05); DEP = IDA + 1.5; CAE = DEP + .17; TOC = f("f9", .1); VA = c("q2", 1.0); ACE = (1.7, 4.15); OJO = f("q4", .25); SAL = f("q5", .25)
    d.gente("edwin", [(0, SI, (4, -2.1), dict(reposo="SitChairMed", fijo=.53)), (PIE, [(PIE, 2.35, -2.75), (PIE + .5, 3.0, -3.2), (LLE, *VEN)], (7, -3.6), W), (LLE + .05, VEN, (7, -3.6)), (c("f6", -.1), VEN, (-1, 1.5)), (VUE, [(VUE, *VEN), (VUE + .4, 5.56, -2.45), (VUE + .87, 5.54, -1.25)], (3.4, -3), dict(zancada=2.3)), (c("f7", -.05), [(c("f7", -.05), 4.45, -.86), (SEL + .4, *LADO)], (3.4, -3), dict(zancada=2.)), (SEL + .45, LADO, (3.4, -3)), (COG, LADO, (2.71, -1.55)), (IDA, [(IDA, *LADO), (DEP - .05, *CAJ)], (5.4, 3.56), dict(zancada=2.6)), (DEP, CAJ, (5.4, 3.56)), (c("q1", -.2), CAJ, PTA), (VA, [(VA, *CAJ), (c("q2", 4.4), *ACE)], PTA, dict(zancada=1.7)), (c("q2", 4.5), ACE, PTA), (c("q3", -.1), [(c("q3", -.1), *ACE), (f("q3", .1), .2, 2.6)], (-1, 0), W), (f("q3", .15), (.2, 2.6), (-1, -3)), (f("q4", 1.0), (.2, 2.6), PTA), (SAL, [(SAL, .2, 2.6), (SAL + 1.8, -2.9, 3.7)], (-5, 4.4), dict(zancada=1.7)), (SAL + 1.85, (-2.9, 3.7), (-5, 4.6))], a_quien={"*": "mam", "f6": "mam", "f8": None, "q1": "nuevo", "q3": "nuevo", "q5": "nuevo"},
            ve=[(r(0), (3.12, -2.36, 1.5)), (f("f1", -.5), "mam"), (c("f2", 1.2), (3.6, -2.2, 1.7)), (PIE - .55, (6.2, -3.6, 2.1)), (LLE, (6.4, -3.6, 2.0)), (c("f6", .1), (6.4, -3.6, 2.0)), (c("f6", 1.0), (-4.9, 4.6, 1.8)), (VUE, (3.4, -2.2, 1.5)), ("f7", "mam"), (SEL + .5, (3.45, -1.62, 1.5)), (COG, (1.9, -1.35, 2.6)), (IDA, None), (DEP - .5, (4.64, 3.56, 1.5)), ("q1", "nuevo"), (c("q2", .3), "nuevo"), (c("q3", .3), (-1, -2, 2)), (c("q4", -.1), (-1, -3, 1.6)), (OJO + .3, (-4.9, 4.6, 1.8)), (c("q5", -.35), "nuevo"), (SAL + .2, (-4.9, 4.6, 1.8))],
            acc=[(LLE - .30, "EmoteTalk", .9), (c("q3", .2), "EmoteTalkSubdued", .9)], quieto=("f2", "f6", "f8", "q3", "q5"), joroba=[[c("f2", -.1), 0], [c("f2", .5), 6], [c("f2", 1.1), 1], [c("f2", 1.7), 7], [PIE, 0]],
            toca=[dict(mano="R", a="edwin", hueso="Head", corre=[.44 - .012 * (i // 3), -.55, -.02 - .05 * (i % 3)], palma=.02, cierra=.6, apunta=[.7, -.45, -.4], op=[[x, 0 if i else 1], [x + .28, 1], [x + .56, 0]]) for i, x in enumerate(r(.28 * j) for j in range(-1, int((f("f1") - d.a) / .28)))] + [ALZA("edwin", "R", [[COG - .02, 0], [COG, 1], [IDA, 1], [IDA + .4, 0]], (.46, -.40, -.08), apunta=(.6, .75, 0)), ALZA("edwin", "R", [[DEP - .45, 0], [DEP, 1], [CAE + .16, 1], [CAE + .6, 0]], (.50, -.64, -.20), apunta=(.6, -.8, 0)), ALZA("edwin", "R", [[c("q5", .1), 0], [c("q5", .55), 1], [c("q5", 1.25), 1], [c("q5", 1.75), 0]], (.60, -.34, -.20))],
            lleva=[lleva("pluma", "R", None, PIE, 1., dict(modo="puno", mano="R", punto=[0, .05, 0], eje=[-.35, 1, 0], cara=[0, 0, 1])), lleva("sobre", "R", COG, DEP - .1, 1.15, dict(modo="pinza", mano="R", eje=[0, 0, -1], cara=[0, -1, 0], punto=[0, 0, .05], tumba=.1)), lleva("sobre", "R", DEP - .1, CAE, 1.15, dict(modo="pinza", mano="R", punto=[-.05, 0, 0], tumba=2.2), exacto=1)])
    d.gente("mam", [(0, MB, PAP), (PIE, (1.15, -1.15), VEN), (LLE - .25, MB, VEN), (VUE + .1, [(VUE + .1, *MB), (VUE + .5, 1.12, -2.1), (VUE + .95, 1.15, -1.15), (SEL + .45, 1.72, -.65)], LADO, dict(zancada=2.6)), (SEL + .5, (1.72, -.65), LADO), (c("f9", -.1), [(c("f9", -.1), 1.72, -.65), (f("f9"), 2.5, .9)], CAJ, dict(zancada=2.4)), (f("f9", .05), (2.5, .9), CAJ), (c("q1"), (2.5, .9), PTA)], a_quien={"*": "edwin"},
            ve=[(r(0), (3.12, -2.36, 1.5)), (c("f1", .5), "edwin"), (c("f1", 2.4), (3.12, -2.36, 1.5)), ("f2", "edwin"), (c("f6", 1.1), (-4.9, 4.6, 1.8)), ("f7", "edwin"), (TOC, PTA + (2.7,)), ("q2", "nuevo"), ("q3", "edwin"), ("q4", "nuevo"), ("q5", "edwin"), (SAL + .3, (-4.9, 4.6, 1.8))],
            acc=[(c("f1", 1.9), "EmotePoint", .9, 1.5), (c("f7", -.1), "EmoteYes", 1.0), (c("f9", .1), "EmoteTalk", .9), (f("q5", -.2), "EmoteNo", .8)], quieto=("f1", "f7", "f9"))
    d.gente("nuevo", [(0, (.7, 9.5), 0, dict(oculto=True)), (TOC - .4, [(TOC - .4, .75, 8.9), (TOC + .5, *PTA)], CAJ, dict(zancada=2.0, yg=1.2)), (TOC + .55, PTA, "edwin", dict(yg=1.2)), (c("q2", 4.2), [(c("q2", 4.2), *PTA), (c("q2", 5.0), .75, 6.3)], "edwin", dict(zancada=1.3, yg=1.2)), (c("q2", 5.05), (.75, 6.3), "edwin", dict(yg=1.2)), (SAL + .25, [(SAL + .25, .75, 6.3), (SAL + 2.4, 1.2, 10.4)], 0, dict(zancada=1.8, yg=1.2))], a_quien={"*": "edwin"},
            ve=[(TOC, "edwin"), (c("q2", 3.0), (.3, 5.6, 1.3)), (c("q2", 4.4), "edwin"), (c("q2", 6.4), (.2, 5.4, 1.3)), (c("q2", 7.6), "edwin"), (c("q4", .9), (.5, 5.2, 1.25)), ("q5", "edwin"), (SAL, None)], acc=[(c("q2", .1), "EmoteTalkSubdued", .85), (c("q2", 2.8), "EmoteBeg", .8, 1.4), (c("q2", 5.2), "EmoteTalk", .8), (c("q2", 7.0), "EmoteTalkSubdued", .9), (c("q4", .1), "EmoteNo", .8), (f("q5", -.1), "EmoteYes", .8)], quieto=("q2", "q4"))
    # ── utilería
    d.pon("carta", PAP[0], PAP[1], 1.492, 90, .78, a=VUE + .8); d.pon("sobre", LADO[0], -1.60, 1.505, 0, 1.15, de=SEL - .05, a=COG); d.pon("bulto", -4.95, 4.45, 1.46, 0, 1, a=OJO - .02, suelto=1); d.pon("bulto_ojos", -4.95, 4.45, 1.46, 0, 1, de=OJO - .02, a=SAL + .9, suelto=1); d.pon("bulto", -4.95, 4.45, 1.46, 0, 1, de=SAL + .9, suelto=1)
    d.pon("cajon", 4.64, 3.56, 1.5, 90, 1); d.pon("boca_cajon", 4.64, 3.56, 1.5, 90, 1); [d.pon("reloj_corto", 4.64 + x, 3.56 + z, 1.526, g, .95) for x, z, g in RELOJES]; d.pon("reloj", 4.654, 3.571, 1.552, 71, 1.05); [actos_p2.movil(d, "sobre", [(CAE + .27 * q, 4.66 - .02 * q, 2.0 - .328 * q * q, 3.53 + .04 * q, 8 + 70 * q, 0, 12 * (1 - q)) for q in (0, .2, .4, .6, .8, 1)] + [(d.b, 4.64, 1.672, 3.57, 78, 0, 0)], 1.15, de=CAE)]      # Edwin no alcanza el fondo del cajón: lo suelta desde arriba y cae sobre los relojes
    # ── planos
    d.pon("portilla_noche_ob", 6.53, -3.95, 1.05, 0, 1, de=LLE - .25, a=c("f6", -.1)); d.pon("portilla_noche", 6.53, -3.95, 1.05, 0, 1, de=c("f6", -.1), a=c("f6", 1.05))
    S1 = dict(sigue=True); LIT = (-4.75, 1.72, 4.6)
    d.cam(r(0), (4.75, 2.65, -.55), (2.3, 2.0, -2.4), 40, (4.5, 2.55, -.85), (2.3, 2.02, -2.35))
    d.cam(c("f1", -.1), (4.1, 2.35, -3.2), (2.2, 2.05, -2.5), 42, (3.95, 2.33, -3.12), (2.2, 2.05, -2.5))
    d.cam(c("f1", 1.95), (2.90, 2.16, -2.49), (3.05, 1.5, -2.465), 27, (2.92, 2.09, -2.485), (3.05, 1.5, -2.465))
    d.cam(c("f1", 3.35), (3.5, 2.15, -3.1), (2.3, 2.05, -2.55), 34, (3.4, 2.15, -3.05), (2.3, 2.05, -2.55))
    d.capa("lampara", None, None, int=[q for a, z, n in ((c("q1", -.02), c("q2", -.15), .45), (c("q2", 1.9), c("q2", 5.0), .5), (f("q2", -.1), f("q3", .15), .7), (SAL + .15, SAL + 1.5, .5)) for q in ([a - .017, 0], [a, n], [z - .017, n], [z, 0])], de="edwin", corre=[.9, .25, .5], color="#ffc790", dist=2.6); lampara(d, c("q2", 1.9), c("q2", 5.0), .9, de="mam", corre=[.9, .35, .6], color="#ffc790", dist=3.4)      # caras que salían negras
    lampara(d, d.a - 1, d.b, 5, de="mam", corre=[-.9, 1.6, .2], color="#b4c6ff", dist=3.2)
    d.cam(c("f2", -.15), (3.75, 2.42, -3.05), (2.62, 2.0, -2.02), 34, (3.62, 2.38, -2.98), (2.62, 2.02, -2.02))
    d.v(PIE, "pm", "edwin", s=-1, ang=26, lejos=2.1, h=.8, **S1)
    d.capa("lampara", None, None, int=[[PIE + .28, 0], [PIE + .48, .7], [LLE - .267, .7], [LLE - .25, 0]], de="edwin", corre=[.9, .25, .5], color="#ffc790", dist=2.6)      # al dejar la mesa se le apagaba la cara
    d.cam(LLE - .25, (4.1, 2.2, -2.2), (5.09, 2.107, -3.10), 40, (4.35, 2.2, -2.5), (5.35, 2.096, -3.293))      # mismo encuadre; se mira a 1.35 yd para que el foco caiga en él y no en el batiente
    d.v(c("f6", -.1), "pp", "edwin", s=1, ang=24, lejos=1.4)
    d.cam(c("f6", 1.05), (.6, 2.4, 1.2), (-4.7, 1.55, 4.2), 34, (.1, 2.3, 1.5), (-4.8, 1.55, 4.25))
    d.cam(f("f6", .1), (4.0, 2.3, 1.6), (3.6, 1.75, -2.0), 44, (3.9, 2.3, 1.1), (3.2, 1.8, -1.6))
    d.cam(c("f7", -.05), (3.5, 2.4, 1.7), (1.95, 2.35, -1.2), 40, (3.4, 2.4, 1.5), (1.95, 2.4, -1.1))
    d.cam(c("f8", -.05) - .033, (2.75, 2.2, -2.95), (3.55, 2.24, -1.0), 29, (2.85, 2.2, -2.75), (3.55, 2.26, -1.0))
    d.cam(IDA + .07, (.9, 2.5, 2.9), (1.95, 2.68, .3), 38, (.95, 2.5, 2.8), (2.5, 2.68, .8))
    lampara(d, IDA + .06, DEP - .06, 1.6, de="mam", corre=[.9, .35, .6], color="#ffc790", dist=3.4)      # su plano: la cara quedaba negra
    lampara(d, DEP - .05, c("q1", -.02), .22, 4.35, 4.16, yg=2.5, color="#ffc790", dist=2.8)
    d.cam(DEP - .05, (4.25, 2.6, 4.63), (4.62, 1.55, 3.54), 35, (4.28, 2.5, 4.55), (4.62, 1.55, 3.54))
    d.cam(f("q1", -.45), (3.1, 2.5, 1.7), (.75, 2.1, 6.4), 42, (2.95, 2.5, 2.1), (.7, 2.1, 6.4))
    d.v(c("q1", -.02), "pp", "edwin", "nuevo", s=1, ang=26)
    d.v(c("q2", -.15), "pm", "nuevo", "edwin", s=-1, ang=22, lejos=2.0)
    d.v(c("q2", 1.9), "pm", "edwin", s=1, ang=22, lejos=2.0, h=.78, **S1)
    d.cam(c("q2", 5.0), (-.2, 1.75, 3.0), (-4.85, 1.6, 4.4), 30, (-.7, 1.75, 3.2), (-4.85, 1.62, 4.45))
    d.v(c("q2", 6.4), "pp", "nuevo", "edwin", s=-1, ang=14, lejos=1.25)
    d.v(f("q2", -.1), "pm", "edwin", s=1, ang=28, lejos=2.0, h=.8, **S1)
    d.v(f("q3", .15), "pp", "nuevo", "edwin", s=-1, ang=20, lejos=1.3)
    d.v(c("q4", 1.3), "pp", "edwin", s=-1, ang=28, lejos=1.35)
    d.cam(OJO, (-3.7, 1.86, 4.93), (-4.85, 1.74, 4.98), 28, (-3.85, 1.85, 4.94), (-4.85, 1.74, 4.99))
    d.v(c("q5", -.3), "pp", "edwin", "nuevo", s=1, ang=20, lejos=1.35)
    d.v(c("q5", 1.35), "pm", "nuevo", "edwin", s=-1, ang=20, lejos=1.9)
    d.cam(SAL + .15, (-3.3, 2.0, 5.55), (.3, 1.9, 3.7), 44, (-3.5, 2.0, 5.6), (-1.6, 1.9, 3.8))
    d.cam(SAL + 1.5, (-2.2, 2.35, 2.1), (-4.5, 1.6, 4.3), 40, (-2.45, 2.25, 2.4), (-4.7, 1.6, 4.4))
    d.fin()
def encargo():
    d = Dir("encargo", "torre", dict(gryan=1, marda=-1, olmo=-1, sombra=1, ines=-1, fen=1), yg=.1); r = lambda s: d.a + s; c = lambda l, m=0.: T[l] + m; f = lambda l, m=0.: fin(l) + m; W = dict(zancada=1.9)
    # mesa x -.4..3.4, z 0..2, tabla en y 1.08 · calzas x 0 · jubón x 1.3 · bastón x 2.2-2.7 · candelabro (2.95, .1) · Gryan del lado -z, los cinco del lado +z · puerta hacia +x
    GR = (1.2, -1.1); MA = (1.75, 3.2); OL = (3.15, 3.0); SO = (-.55, 2.95); IN = (4.35, 1.5); FE = (-1.75, 1.2); DAD = c("h10", 1.7); QUI = c("h11", .95); FIN = f("h16", 2.0); LUZ = (3.5, 3.4)
    d.gente("gryan", [(0, (-2.6, -4.2), (2, 2)), (c("h2", .3), [(c("h2", .3), -2.6, -4.2), (c("h3", 1.6), *GR)], "olmo", W), (c("h3", 1.65), GR, "olmo"), (c("h5", .7), GR, (1.3, 1)), (c("h7", .2), [(c("h7", .2), *GR), (c("h7", 1.5), .1, -1.1)], "sombra", W), (c("h7", 1.55), (.1, -1.1), "sombra"), (c("h8", .1), (.1, -1.1), "ines"), (c("h10", 3.0), [(c("h10", 3.0), .1, -1.1), (c("h11", 1.2), 1.9, -1.1)], "marda", W), (c("h11", 1.25), (1.9, -1.1), "marda")], a_quien={"*": "marda", "h3": "olmo", "h7": "sombra", "h9": "ines"},
            ve=[(r(0), (2, 3, 1.2)), (c("h3", 3.2), "ines"), (c("h3", 4.6), "olmo"), (f("h5", .1), (1.3, 1., 1.2)), ("h6", "sombra"), (c("h7", 3.6), (0, 1., 1.15)), ("h8", "ines"), (f("h9", .2), "ines"), ("h10", (1.4, .8, 1.1)), ("h13", "marda")], acc=[(c("h3", .3), "EmoteTalkSubdued", .9), (c("h3", 2.1), "EmoteTalkQuestion", .85), (c("h7", .3), "EmoteNo", .8), (c("h7", 3.0), "EmoteTalk", .8), (c("h9", .1), "EmoteTalkSubdued", .8), (c("h14", .05), "EmoteYes", .8)], quieto=("h3", "h7", "h9", "h14", "h16"), toca=[ALZA("gryan", "R", [[f("h5", .05), 0], [f("h5", .5), 1], [f("h5", 1.1), 1], [f("h5", 1.6), 0]], (.56, -.52, -.10))])
    HJ = dict(papel=[.24, 0.320, U + "set/hoja_mision.jpeg"], entre=["HandL", "HandR"], ancho=.24)
    d.gente("marda", [(0, [(d.a - .5, .3, 3.9), (c("h1", -.5), 1.4, 3.35)], (1.6, 0), dict(zancada=1.5)), (c("h1", -.45), (1.4, 3.35), GR), (c("h5", .2), (1.4, 3.35), (1.3, 1)), (c("h7", 1.5), [(c("h7", 1.5), 1.4, 3.35), (c("h7", 3.0), *MA)], (2, 0), W), (c("h7", 3.05), MA, (2, 0)), (c("h11", .3), [(c("h11", .3), *MA), (c("h11", 1.1), 1.75, 3.95)], (1.75, 0), W), (c("h11", 1.15), (1.75, 3.95), (1.75, 0)), (c("h12", -.1), [(c("h12", -.1), 1.75, 3.95), (c("h12", .3), 2.35, 4.15), (c("h12", .8), 3.2, 4.1), (c("h12", 1.35), *LUZ)], (2.95, .1), W), (c("h12", 1.4), LUZ, (2.95, .1)), (c("h13", .3), [(c("h13", .3), *LUZ), (c("h13", 1.7), 1.95, 2.75)], "gryan", W), (c("h13", 1.75), (1.95, 2.75), "gryan"), (FIN - 1.2, (1.95, 2.62), "gryan"), (FIN + .8, [(FIN + .8, 1.95, 2.62), (d.b + .4, 6.6, 3.0)], 0, W)], a_quien={"*": "gryan"},
            ve=[(r(0), "hoja"), (c("h1", 2.2), "gryan"), ("h2", "olmo"), ("h3", "gryan"), ("h4", "olmo"), (f("h5", .3), (1.3, 1, 1.1)), (c("h7", 1.6), "hoja"), (f("h12", -.6), "hoja"), (c("h13", .5), "gryan"), (FIN - .8, (1.9, 1.6, 1.1)), (FIN + .5, None)] if 0 else [(r(0), (1.4, 2.6, 1.25)), (c("h1", 2.0), "gryan"), ("h2", "olmo"), ("h3", "gryan"), ("h4", "olmo"), (f("h5", .3), (1.3, 1, 1.1)), (c("h7", 1.6), (1.95, 2.3, 1.25)), (c("h9", .2), "gryan"), (f("h9", .3), (1.95, 2.3, 1.25)), (c("h12", 1.2), (3.25, 2.4, 1.25)), (c("h13", .5), "gryan"), (FIN, (1.9, 1.7, 1.1)), (FIN + .55, None)],
            acc=[(c("h13", 1.5), "EmoteTalk", .8), ], quieto=("h1", "h13", "h15"), toca=[ALZA("marda", m, [[d.a - 1, 1], [FIN - .3, 1], [FIN - .05, 0]], (.46, -.36, -.12)) for m in "LR"] + [ALZA("marda", m, [[c("h13", .1), 0], [c("h13", .5), 1], [c("h13", 1.5), 1], [c("h13", 2.0), 0]], (.33, -.40, -.11)) for m in "LR"] + [ALZA("marda", m, [[FIN - .6, 0], [FIN - .05, 1], [FIN + .2, 1], [FIN + .75, 0]], (.76, -.68, -.13)) for m in "LR"], lleva=[dict(HJ, de=-1, a=FIN)])
    d.gente("olmo", [(0, (3.6, 4.4), (1.4, 3)), (c("h1", .4), [(c("h1", .4), 3.6, 4.4), (c("h2", -.1), *OL)], "marda", W), (c("h2"), OL, "marda"), (c("h3"), OL, "gryan"), (c("h10", 2.4), [(c("h10", 2.4), *OL), (c("h10", 3.4), 4.6, 3.1)], (1.4, 1), W), (c("h10", 3.45), (4.6, 3.1), "gryan"), (FIN - .3, [(FIN - .3, 4.6, 3.1), (d.b, 9.5, 1.8)], 0, W)], a_quien={"*": "gryan", "h2": "marda"},
            ve=[(r(0), "marda"), (c("h4", 1.6), "marda"), (f("h5", .3), (2.4, 1, 1.1)), ("h6", "sombra"), ("h7", "gryan"), ("h9", "gryan"), ("h10", "sombra"), (DAD, (1.6, .9, 1.1)), ("h11", "ines"), ("h12", "sombra"), ("h13", "marda"), ("h14", "gryan"), ("h15", "marda"), (FIN - .3, None)], acc=[(c("h2", .8), "EmoteTalkQuestion", .9), (c("h4", .1), "EmoteTalk", .9), (c("h4", 1.9), "EmoteTalkSubdued", 1.), (c("h12", 1.7), "EmoteLaugh", .9)], quieto=("h2", "h4"))
    d.gente("sombra", [(0, SO, (1.4, 1)), (c("h3", 4.5), [(c("h3", 4.5), *SO), (c("h4", 1.5), -.5, 2.74)], (0, .8), dict(W, fijo=0)), (c("h4", 1.6), (-.5, 2.74), (0, .8), dict(fijo=0)), (c("h5", -.3), (-.5, 2.74), "gryan", dict(fijo=0)), (c("h8", .2), [(c("h8", .2), -.5, 2.74), (c("h9", .6), .75, 2.85)], (1.4, .6), dict(W, fijo=0)), (c("h9", .7), (.75, 2.85), (1.4, .6), dict(fijo=0)), (c("h11", .1), (.75, 2.85), "ines", dict(fijo=0)), (FIN + .1, [(FIN + .1, .75, 2.85), (d.b + .2, 6.4, 3.9)], 0, W)], a_quien={"*": "gryan", "h10": "ines", "h12": "ines"},
            ve=[(r(0), "marda"), (c("h3", .5), "gryan"), (c("h3", 4.6), (0, 1, 1.15)), ("h5", "gryan"), (f("h5", .5), (1.2, 1, 1.1)), (c("h6", -.1), "gryan"), (c("h7", 3.8), (0, 1, 1.15)), ("h8", "ines"), (c("h10", .1), "ines"), (c("h10", 1.1), (1.4, .9, 1.1)), (c("h10", 2.8), "ines"), ("h13", "marda"), ("h14", "gryan"), ("h16", "gryan"), (FIN + .1, None)], acc=[(c("h5", -.05), "EmoteTalk", .9, 1.0), (c("h6", .1), "EmoteTalkSubdued", .9), (c("h10", .1), "EmoteTalk", .9), (DAD - .45, "AttackUnarmed", .8), (c("h10", 2.9), "EmoteTalkQuestion", .9), (c("h12", .05), "EmoteNo", .9), (c("h12", 1.4), "EmoteTalkExclamation", .8)], quieto=("h5", "h6", "h10", "h12"))
    d.gente("ines", [(0, (4.9, .2), (1.4, 1)), (c("h3", 2.2), [(c("h3", 2.2), 4.9, .2), (c("h3", 3.6), *IN)], (1.4, 1), W), (c("h3", 3.7), IN, "gryan"), (c("h10", 3.2), [(c("h10", 3.2), *IN), (c("h10", 3.2) + (QUI - c("h10", 3.2)) * .45, 3.7, 2.2), (QUI - .1, 2.8, 2.78)], (1.5, .9), W), (QUI, (2.8, 2.78), "sombra"), (c("h12", .35), [(c("h12", .35), 2.8, 2.78), (c("h12", .9), 3.65, 2.65), (c("h12", 1.6), *IN)], "marda", W), (c("h12", 1.65), IN, "marda"), (FIN - .1, [(FIN - .1, *IN), (d.b, 8.6, .9)], 0, W)], a_quien={"*": "gryan", "h11": "sombra"},
            ve=[(r(0), "marda"), (f("h5", .4), (2.2, 1, 1.1)), ("h6", "sombra"), ("h7", "gryan"), (f("h7", .1), (0, 1, 1.15)), (c("h8", .2), "gryan"), (c("h9", .3), "gryan"), (f("h9", .6), (0, 1, 1.15)), ("h10", "sombra"), (DAD, (1.5, .9, 1.1)), ("h11", "sombra"), ("h13", "marda"), ("h14", "gryan"), ("h15", "marda"), ("h16", "gryan"), (FIN - .1, None)], acc=[(QUI + .1, "EmoteUseStanding", 1.1, .8)], quieto=("h8", "h11"), toca=[ALZA("ines", "R", [[c("h8", .05), 0], [c("h8", .5), 1], [c("h8", 1.1), 1], [c("h8", 1.6), 0]], (.58, -.46, -.10))])
    d.gente("fen", [(0, FE, (1.4, 1)), (c("h4", .5), [(c("h4", .5), *FE), (c("h4", 2.2), -1.4, -.1)], (1, 1), W), (c("h4", 2.3), (-1.4, -.1), "gryan"), (c("h9", .8), [(c("h9", .8), -1.4, -.1), (c("h10", .8), -1.2, 1.5)], (1.4, .8), W), (c("h10", .9), (-1.2, 1.5), (1.4, .8)), (FIN + .3, [(FIN + .3, -1.2, 1.5), (FIN + 1.2, -1.0, 2.9), (d.b + .5, 4.5, 3.6)], 0, W)], ve=[(r(0), "marda"), ("h3", "gryan"), ("h4", "olmo"), ("h5", "sombra"), (f("h5", .4), (.2, 1, 1.1)), ("h7", "gryan"), ("h8", "ines"), ("h9", "gryan"), ("h10", "sombra"), (DAD, (1.5, .9, 1.1)), ("h11", "ines"), ("h12", "sombra"), ("h13", "marda"), ("h14", "gryan"), (FIN + .3, None)], acc=[(DAD + 1.3, "EmoteCheer", .9), (c("h12", .9), "EmoteLaugh", .9)])
    # ── los dados ruedan en la mesa entre el jubón y el bastón; Inés los tapa y se los guarda
    from dado import cuaternion, UNI, DEC; UV = d.e.uv
    dd = lambda n, cara, t0, t1, a, b, giro, fase: dict(gltf=PIEZA % f"dado_{n}", r=.075, t0=t0, t1=t1, va=[list(UV(*a)), list(UV(*b))], q=cuaternion(cara, giro), yg=1.15, brinca=.12, fase=fase)
    d.capa("dados", id="dados", lista=[dd("dec", DEC.index("90"), DAD, DAD + 1.0, (.85, 1.75), (1.72, .72), 200, 0), dd("uni", UNI.index("8"), DAD + .06, DAD + 1.2, (.95, 1.8), (2.0, .95), 160, .7)])
    d.pon("hoja_mision", 1.93, 1.72, 1.085, 4, 1, de=FIN)
    # ── planos
    S1 = dict(sigue=True)
    d.cam(r(0), (-2.9, 2.75, 5.3), (1.6, 1.35, .8), 46, (-2.2, 2.4, 4.9), (1.6, 1.35, 1.0))
    d.v(r(1.9), "hoja", "marda", grueso=.19)
    d.v(c("h1", -.1), "pp", "marda", s=-1, ang=30, lejos=1.55)
    d.v(c("h1", 1.5), "pm", "marda", "gryan", ang=14, lejos=2.1, h=.82)
    d.v(c("h2", -.2), "pp", "olmo", "marda", s=1, ang=26, lejos=1.6)
    d.v(c("h3", -.15), "pm", "gryan", s=1, ang=26, lejos=2.4, h=.78, **S1)
    d.cam(c("h3", 1.5), (2.15, 1.95, 1.5), (1.05, 1.78, -1.1), 34, (1.95, 1.9, 1.1), (1.1, 1.8, -1.1))
    d.v(c("h3", 4.1), "pp", "ines", s=1, ang=24, lejos=1.5)
    d.v(c("h3", 5.2), "pp", "gryan", "olmo", ang=18)
    d.v(c("h4", -.15), "pp", "olmo", "gryan", s=-1, ang=24, lejos=1.6)
    d.v(c("h4", 1.7), "pp", "marda", "olmo", s=1, ang=26)
    d.v(c("h5", -.4), "pp", "sombra", "gryan", s=-1, ang=22)
    d.cam(f("h5", .1), (1.1, 1.95, 2.35), (.1, 1.1, .9), 44, (1.9, 1.95, 2.35), (2.4, 1.1, .9))
    d.cam(c("h6", -.15), (2.5, 2.45, -3.1), (.75, 1.45, 2.2), 50, (2.35, 2.4, -2.8), (.6, 1.45, 2.2))
    d.v(c("h7", -.15), "pm", "gryan", s=1, ang=24, lejos=2.0, **S1)
    d.cam(c("h7", 1.9), (.55, 2.2, 2.75), (.15, 1.42, -.6), 44, (.5, 2.12, 2.45), (.12, 1.45, -.6))
    d.v(c("h7", 3.6), "pp", "gryan", "sombra", s=1, ang=18)
    d.v(c("h8", -.15), "pp", "ines", "gryan", s=1, ang=24)
    d.cam(f("h8", -.35), (1.15, 2.05, 1.85), (.12, 1.08, .93), 36, (.95, 1.95, 1.65), (.12, 1.08, .93))
    d.v(c("h9", -.15), "pp", "gryan", "ines", s=-1, ang=16, lejos=1.3)
    d.v(f("h9", .25), "pp", "ines", "gryan", s=1, ang=14, lejos=1.25)
    d.v(c("h10", -.2), "pm", "sombra", s=1, ang=26, lejos=2.0, h=.8)
    d.cam(DAD - .15, (2.85, 1.62, 1.75), (1.45, 1.1, 1.0), 40, (2.6, 1.55, 1.55), (1.8, 1.12, .85))
    d.v(c("h10", 3.1), "pp", "sombra", "ines", s=1, ang=20)
    d.cam(c("h11", -.15), (1.55, 1.85, 1.5), (3.5, 1.72, 2.1), 36, (1.65, 1.85, 1.35), (2.7, 1.72, 2.55))
    d.cam(c("h11", 1.4), (1.75, 2.2, -.9), (1.65, 1.55, 2.6), 38, (1.75, 2.1, -.6), (1.65, 1.6, 2.6))
    d.v(c("h12", -.1), "pp", "sombra", "ines", s=1, ang=18)
    for z0, z1 in ((c("h2", -.2), c("h3", -.2)), (c("h4", -.15), c("h4", 1.7)), (c("h12", 1.7), c("h13", -.1))): lampara(d, z0, z1, 2.4, de="olmo", corre=[1.2, .2, .35], color="#ffd0a0", dist=3.)
    d.cam(c("h12", 1.7), (3.2, 1.85, .95), (4.6, 1.42, 3.05), 44, (3.3, 1.8, 1.15), (4.6, 1.42, 3.05))
    d.v(f("h12", -.75), "hoja", "marda", cual=-1, grueso=.25)
    d.v(c("h13", -.15), "pm", "marda", s=-1, ang=20, lejos=2.0, h=.82, **S1)
    d.v(c("h13", 1.75), "pp", "marda", "gryan", ang=18, lejos=1.35)
    d.v(c("h14", -.2), "pp", "gryan", "marda", s=1, ang=20)
    d.v(c("h15", -.25), "pp", "marda", "gryan", ang=12, lejos=1.2)
    d.v(c("h16", -.35), "pp", "gryan", "marda", s=1, ang=12, lejos=1.25)
    d.v(f("h16", .5), "pp", "marda", "gryan", ang=9, lejos=1.12)
    d.cam(FIN - .1, (1.98, 2.35, 2.75), (1.93, 1.09, 1.60), 30, (1.95, 2.0, 2.25), (1.93, 1.09, 1.61))
    d.fin()
if __name__ == "__main__":
    import lente
    for q in sys.argv[1:]: globals()[q](); lente.fija(q); lente.revisa(q)
