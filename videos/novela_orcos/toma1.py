# -*- coding: utf-8 -*-
"""Escena 1 «El nombre»: un orco de vanilla en calzones en la pantalla de creación. 13 planos; con cada rechazo se le cae un pedazo de la pose. python toma1.py [alto] [sufijo] → toma/e1<sufijo>.json
Lo que dicen los letreros y el tecleo va encima, en post_1.py, con estos mismos tiempos."""
import json, sys
from base_o import *
D = [1.5, 2.6, 1.2, 2.7, 1.1, 1.6, .9, 2.3, .9, 2.7, 1.0, 2.3, 2.9, 2.9, 1.5, 3.1]; COR = [0.]
for d in D: COR.append(q(COR[-1] + d))
FIN = COR[-1]; C = COR; Q = lambda i: (C[i], C[i + 1])
VDUR = json.load(open(O + "/audio/guia/dur1.json")); VOZ = {"g1": C[1] + .22, "g2": C[3] + .16, "g3": C[12] + 1.62, "g5": C[13] + .72, "g4": C[14] + .34}; VDUR["g5"] = VDUR["g1"]; LEY = VDUR["ley"] + .1
CAE = q(.62); GIROS = [q(C[2] + x) for x in (.02, .38, .74)]                 # cae en el escenario · tres poses del giro
# tecleo: (instante, lo escrito) y los tres rechazos
def teclea(t, a, b, paso): return [(q(t + i * paso), b[:n]) for i, n in enumerate(range(a, len(b) + 1))]
TEC = teclea(C[4] + .10, 1, "Thrall", .1) + [(q(C[7] + .06), "Thrall2")] + [(q(C[9] + .05), "Thrall"), (q(C[9] + .2), "Thralll")] + [(q(C[11] + .02), "Thral"), *teclea(C[11] + .14, 6, "Thralld", .16), *[(q(C[11] + .46 + i * .17), "Thralldos"[:8 + i]) for i in range(2)]]
ERR = [(q(C[5] + .05), C[6], "Ese nombre no está disponible"), (q(C[7] + .36), C[8], "Los nombres solo pueden contener letras"), (q(C[9] + .48), C[10], "No puedes usar la misma letra tres veces seguidas")]
ACEPTA = q(C[11] + 1.0); CREADO = (q(C[11] + 1.1), C[12], "Personaje creado")
CAEB = [q(C[6] + .2), q(C[8] + .2)]; DOBLA = q(C[10] + .14); VOLTEA = (C[12] + .35, C[12] + 1.35)
def habla(t0, k, a=20, pre=()):
    "la quijada sigue el volumen de la voz guía"
    import wave; w = wave.open(f"{O}/audio/guia/{k}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels())[:, 0] / 32768.; n = w.getframerate() // 15; v = [float(np.sqrt((x[i:i + n] ** 2).mean())) for i in range(0, len(x), n)]; m = max(v); K = [[t0, 0, 0, 0]] + [[VOZ[k] + i / 15, 0, 0, -a * min(1, 1.25 * u / m), "l"] for i, u in enumerate(v)] + [[VOZ[k] + len(v) / 15 + .06, 0, 0, 0]]; return [z for z in K if z[0] >= t0 - 1e-6]
CAE2 = q(C[13] + .42); CAEB3 = q(C[14] + .98)                                 # cae el segundo orco igualito · y también a él se le cae el brazo
CLON = [(-1.75, -.05, CAE2, "Thralltres")] + [(x, z, q(C[15] + .28 + .2 * i), n) for i, (x, z, n) in enumerate(((1.75, -.05, "Thrallcuatro"), (-3.15, .35, "Thrallcinco"), (3.1, .9, "Thrallseis"), (-4.4, .7, "Thrallsiete"), (4.4, 1.1, "Thrallocho")))]; TODOS = q(C[15] + 2.05)   # y a todos a la vez
CAMS = {}
def camara(t, i):
    K = CAMS[i] if i in CAMS else CAMS[str(i)]; f = {"l": lambda u: u, "s": lambda u: u * u * (3 - 2 * u), "o": lambda u: 1 - (1 - u) ** 3}
    for a, b in zip(K, K[1:]):
        if t <= b[0]: u = f[b[4] if len(b) > 4 else "s"](max(0, (t - a[0]) / (b[0] - a[0]))); m = lambda p, r: np.array(p) + (np.array(r) - np.array(p)) * u; return m(a[1], b[1]), m(a[2], b[2]), a[3] + (b[3] - a[3]) * u
    return np.array(K[-1][1]), np.array(K[-1][2]), K[-1][3]
def pantalla(t, i, p):
    "dónde cae un punto del escenario en la pantalla (1920x1080)"
    c, m, f = camara(t, i); z = m - c; z /= np.linalg.norm(z); x = np.cross(z, [0, 1, 0]); x /= np.linalg.norm(x); y = np.cross(x, z); v = np.array(p) - c; k = 540 / math.tan(math.radians(f / 2)) / (v @ z); return 960 + (v @ x) * k, 540 - (v @ y) * k
F0 = 270                                                                      # de frente a la cámara
R_CIELO, R_CAE = [.02, 2.75, .42, 1], [.16, .72, .62, 1]; L_FLEX, L_CAE = [.10, 2.08, -.62, 1], [.16, .72, -.62, 1]
CIERRA = []                                                                   # (t, cuánto dura cerrado): parpadeos
def ojos(i):
    "párpados: la pose quieta del juego caía justo en un parpadeo y el orco salía sin ojos; aquí van abiertos y se cierran cuando toca"
    K = [[C[i], 0]] + [z for t, d in CIERRA if C[i] <= t < C[i + 1] for z in ([t, 0], [t + .034, 1, "l"], [t + d, 1], [t + d + .04, 0, "l"])]; return dict(tam_26=K, tam_27=[[C[i], 0]])
def panza(b, p, z): return dict(tam_SpineLow=(b, 1, b * .97), tam_SpineUp=(p / b, 1, p / (b * .97)), tam_Panza=z)
SUME, SUELTA = panza(.9, 1.10, (.72, 1, .85)), panza(1.12, .95, (2.15, 1.22, 1.45))   # aguanta la panza… y ya no la aguanta (hueso propio: exp/panza.py)
def sesale(t0, k, a=SUME, b=SUELTA):
    m = lambda n, u: [p + (q_ - p) * u for p, q_ in zip(a[n], b[n])]
    return {n: [[t0, *a[n]], [k, *a[n]], [k + .06, *m(n, 1.35), "l"], [k + .15, *m(n, .75)], [k + .25, *m(n, 1.15)], [k + .35, *m(n, .95)], [k + .44, *b[n]]] for n in a}
ERGUIDO = dict(SpineLow=(0, 0, 12), SpineUp=(0, 0, 12), Head=(0, 0, 4)); TIESO = lambda t: [(t, "Stand", dict(k=[[t, .1]]))]
def mal(t, a, b, h0=-.0):
    "un brazo que se cae: tres cuadros, rebota y se queda colgando"
    m = [(p + r) / 2 for p, r in zip(a, b)]; m[0] += .5; m[2] *= 1.35
    return lambda t0: [[t0, *a], [t - .07, a[0], a[1] + .05, *a[2:]], [t + .035, *m[:3], 1, "l"], [t + .1, b[0] + .1, b[1] - .06, b[2], 1, "l"], [t + .2, b[0] + .26, b[1] + .10, b[2] * 1.12, 1], [t + .32, b[0] - .12, *b[1:]], [t + .46, *b]]
CIERRA += [(C[1] + .12, .09)] + [z for e in ERR for z in ((e[0] + .34, .08), (e[0] + .56, .08), (e[0] + 1.5, .1))] + [(C[11] + .9, .1), (VOZ["g3"] - .75, .1), (VOZ["g3"] + .78, .22), (C[13] + .2, .08), (CAE2 + .62, .1), (VOZ["g5"] + 1.5, .1), (VOZ["g4"] + .75, .2), (TODOS + .55, .2)]
def arma():
    T = Toma("creacion", 0., FIN); o = pj(T, "roko"); CL = [pj(T, "roko", f"roko_{i}") for i in range(len(CLON))]; y = T.a(0, 0)
    def P(i, giro=F0, pos=(0, 0), o=o, **k):
        "Head se escribe respecto al horizonte: aquí se le descuenta lo que ya inclina la espalda"
        k = {**dict(clip=TIESO(C[i])), **ERGUIDO, **ojos(i), **(SUME if i < 8 or o is not CL[0].T.act["roko"] else SUELTA), **k}; k = {n: [[C[i], *v]] if n.startswith("tam_") and not isinstance(v[0], (list, tuple)) else v for n, v in k.items()}; z = lambda v, t: v[2] if not isinstance(v[0], (list, tuple)) else kv([[a[0], a[3], *([a[4]] if len(a) > 4 else [])] for a in v], t); H = k["Head"]; H = [[C[i], *H]] if not isinstance(H[0], (list, tuple)) else H
        ts = sorted({a[0] for v in (k["SpineLow"], k["SpineUp"]) if isinstance(v[0], (list, tuple)) for a in v} - {a[0] for a in H}); H = sorted([list(a) for a in H] + [[t, *[kv([[a[0], a[j], *([a[4]] if len(a) > 4 else [])] for a in H], t) for j in (1, 2, 3)], "l"] for t in ts], key=lambda a: a[0]); k["Head"] = [[a[0], a[1], a[2], a[3] - .9 * (z(k["SpineLow"], a[0]) + z(k["SpineUp"], a[0])), *a[4:]] for a in H]; o.plano(*Q(i), pos, giro, **k)
    def cam(i, *K): CAMS[i] = [(t, (x, y + a, z), (mx, y + b, mz), f, *c) for t, (x, a, z), (mx, b, mz), f, *c in K]; mueve(T, C[i], CAMS[i])
    # 0 · negro, se prende la creación, cae de golpe en pose
    t0, t1 = Q(0); k = CAE
    P(0, alza=[[t0, 6.5], [k - .26, 6.5], [k, 0, "i"], [t1, 0]], clip=[(t0, "Fall", {}), (k, "Stand", dict(k=[[k, .1]], mez=.03))], aplasta=[[t0, 1.22], [k - .02, 1.22], [k + .035, .62, "l"], [k + .14, 1.14, "o"], [k + .26, .97], [k + .36, 1]], mR=[[t0, -.1, 2.5, .8, 1], [k, -.1, 2.5, .8, 1], [k + .05, .5, .5, .9, 1, "l"], [k + .18, *R_CIELO, "o"]], mL=[[t0, -.1, 2.5, -.8, 1], [k, -.1, 2.5, -.8, 1], [k + .05, .5, .5, -.9, 1, "l"], [k + .22, *L_FLEX, "o"]], Head=[[t0, 0, 0, -14], [k + .05, 0, 0, -30, "l"], [k + .2, 0, 0, 14, "o"], [k + .4, 0, 0, 5]])
    cam(0, (t0, (0, 1.5, 7.6), (0, 1.6, 0), 40), (k, (0, 1.5, 7.3), (0, 1.55, 0), 40, "l"), (k + .1, (0, .9, 5.0), (0, 1.55, 0), 40, "o"), (t1, (0, .85, 4.75), (0, 1.55, 0), 40, "l"))
    T.polvo(dict(t=k, x=0, y=y + .12, z=.2, n=34, r=1.3, dur=.9, abre=3.2, sube=.5), dict(t=k, x=0, y=y + .1, z=.9, n=14, r=.7, dur=.7, abre=2.6, sube=.4))
    # 1 · colmillos: «Soy un guerrero de la Horda.»
    t0, t1 = Q(1); v = VOZ["g1"]; e = v + VDUR["g1"]
    P(1, Head=[[t0, 0, 0, -8], [v - .04, 0, 0, -10], [v + .1, 0, 0, 10, "o"], [v + .75, 8, 0, 6], [v + .9, -10, 0, 9, "o"], [e - .75, -6, 0, 4], [e - .6, 0, 0, 14, "o"], [t1, 0, 0, 12]], Jaw=habla(t0, "g1", 24), mR=R_CIELO, mL=L_FLEX, SpineUp=[[t0, 0, 0, 6], [v + .1, 0, 0, 16, "o"], [e - .75, 0, 0, 10], [e - .6, 0, 0, 20, "o"]])
    cam(1, (t0, (.6, 2.1, 3.1), (0, 2.1, .1), 34), (v + .06, (.5, 2.08, 2.2), (0, 2.12, .1), 34, "o"), (e - .72, (.4, 2.05, 1.95), (0, 2.13, .1), 34, "l"), (e - .58, (.2, 1.95, 1.3), (0, 2.16, .1), 38, "o"), (t1, (.18, 1.95, 1.2), (0, 2.16, .1), 38, "l"))
    # 2 · bíceps, giro completo en tres poses
    t0, t1 = Q(2); a, b, c = GIROS; f = lambda *K: [[t0, *K[0]]] + [z for g, u, w in ((b, K[0], K[1]), (c, K[1], K[2])) for z in ([g - .02, *u], [g + .09, *w, "o"])]
    P(2, giro=[[t0, F0 - 30], [a + .1, F0, "o"], [b - .02, F0 + 4], [b + .1, F0 + 200, "o"], [c - .02, F0 + 204], [c + .1, F0 + 360, "o"], [t1, F0 + 362]], mR=f([.10, 2.12, .66, 1], [-.12, 2.2, .72, 1], [.55, 1.15, .1, 1]), mL=f([.10, 2.12, -.66, 1], [-.12, 2.2, -.72, 1], [.10, 2.2, -.62, 1]), aplasta=[z for g in GIROS for z in ([g, 1], [g + .05, .86, "l"], [g + .14, 1.07, "o"], [g + .22, 1])], SpineUp=f((0, 0, 14), (0, 0, 6), (0, 24, 16)), Head=f((0, 0, 6), (0, 34, 4), (0, -14, 8)))
    cam(2, (t0, (-1.5, .75, 3.7), (0, 1.55, 0), 40), (b - .02, (-.9, .75, 3.6), (0, 1.55, 0), 40, "l"), (b + .1, (.4, 1.0, 3.0), (0, 1.5, 0), 40, "o"), (c - .02, (.7, 1.0, 2.95), (0, 1.5, 0), 40, "l"), (c + .1, (1.5, .6, 2.9), (0, 1.5, 0), 42, "o"), (t1, (1.7, .55, 2.85), (0, 1.5, 0), 42, "l"))
    # 3 · mano al cielo: «Y mi nombre será leyenda.»
    t0, t1 = Q(3); v = VOZ["g2"]; e = v + VDUR["g2"]; g = v + LEY
    P(3, mR=[[t0, .7, 1.2, .3, 1], [g - .14, .6, 1.05, .3, 1], [g, *R_CIELO, "o"], [t1, *R_CIELO]], mL=[[t0, .3, 1.0, -.55, 1], [g - .1, .3, .95, -.55, 1], [g + .06, *L_FLEX, "o"]], vuelco=[[t0, 0, -4], [g - .14, 0, -9], [g + .03, 0, 7, "o"], [t1, 0, 5]], aplasta=[[g - .14, .93], [g + .02, 1.1, "o"], [g + .16, 1]], Jaw=habla(t0, "g2", 22), Head=[[t0, 0, 0, -6], [g - .14, 0, 0, -12], [g + .04, 0, 0, 20, "o"], [t1, 0, 0, 16]])
    cam(3, (t0, (.9, 1.5, 3.3), (0, 1.55, 0), 40), (g - .1, (.7, 1.3, 3.0), (0, 1.55, 0), 40, "l"), (g + .06, (.45, .38, 2.5), (0, 1.9, 0), 48, "o"), (t1, (.4, .3, 2.35), (0, 2.0, 0), 48, "l"))
    # tecleo y rechazos: el orco detrás de los letreros, con la pose que le quede
    def tecla(i, mR, mL, cab, err=None, ap=1., **k):
        t0, t1 = Q(i); H = [[t0, *cab]] + [z for t, _ in TEC if t0 <= t < t1 for z in ([t, cab[0], cab[1], cab[2]], [t + .05, cab[0], cab[1], cab[2] - 5, "o"], [t + .1, *cab])]; A = [[t0, 1]]; V = [[t0, 0, 0]]; cx = [(t0, (0, 1.75, 3.5), (0, 1.5, 0), 40), (t1, (0, 1.75, 3.25), (0, 1.52, 0), 40, "l")]
        if err: H = [z for z in H if z[0] < err - .03] + [[err - .01, *cab], [err + .05, 0, 0, 40, "l"], [err + .3, 4, 0, -4]] + [[err + .5 + .16 * j, 3 * (-1) ** j, 0, -10] for j in range(4)]; A += [[err, 1], [err + .04, .8, "l"], [err + .15, 1.1], [err + .26, 1]]; V += [[err, 0, 0], [err + .05, 0, 20, "l"], [err + .2, 0, -6], [err + .34, 0, 0]]; cx = [cx[0], (err - .02, (0, 1.75, 3.45), (0, 1.5, 0), 40, "l"), (err + .07, (0, 1.75, 2.9), (0, 1.62, 0), 40, "o"), (t1, (0, 1.75, 2.75), (0, 1.64, 0), 40, "l")]
        P(i, mR=mR, mL=mL, Head=H, aplasta=A, vuelco=V, **k); cam(i, *[(c[0], (c[1][0], c[1][1] - (.24 if i == 5 else .34), c[1][2]), (c[2][0], c[2][1] - (.24 if i == 5 else .34), c[2][2]), *c[3:]) for c in cx])
    tecla(4, R_CIELO, L_FLEX, (0, 0, -8)); tecla(5, R_CIELO, L_FLEX, (0, 0, -8), ERR[0][0])
    # 6 · se le cae un brazo
    t0, t1 = Q(6); k = CAEB[0]; P(6, mR=mal(k, R_CIELO, R_CAE)(t0), mL=L_FLEX, Head=[[t0, 0, 0, 6], [k + .1, 0, 0, 6], [k + .22, 12, 26, -8, "o"], [t1, 12, 26, -10]], vuelco=[[t0, 0, 0], [k, 0, 0], [k + .1, 7, 0, "o"], [t1, 5, 0]], aplasta=[[k + .06, 1], [k + .12, .95], [k + .26, 1]])
    cam(6, (t0, (-.35, 1.75, 2.5), (-.15, 1.75, 0), 40), (k, (-.35, 1.7, 2.4), (-.15, 1.7, 0), 40, "l"), (k + .12, (-.4, 1.55, 2.6), (-.2, 1.5, 0), 42, "o"), (t1, (-.42, 1.55, 2.5), (-.2, 1.52, 0), 42, "l"))
    tecla(7, R_CAE, L_FLEX, (6, 0, -10), ERR[1][0], SpineUp=(0, 0, 4))
    # 8 · se le cae el otro, y con él el pecho
    t0, t1 = Q(8); k = CAEB[1]; P(8, mR=R_CAE, mL=mal(k, L_FLEX, L_CAE)(t0), SpineLow=[[t0, 0, 0, 10], [k + .16, 0, 0, 10], [k + .28, 0, 0, -6, "o"]], SpineUp=[[t0, 0, 0, 8], [k + .16, 0, 0, 12], [k + .28, 0, 0, -10, "o"]], Head=[[t0, 0, 0, 4], [k + .1, 0, -24, -4, "o"], [k + .4, 0, 0, -14], [t1, 0, 0, -16]], aplasta=[[k + .16, 1.05], [k + .24, .86, "o"], [k + .36, 1.02], [k + .5, .96]], **sesale(t0, k + .17), giro=F0 + 34)
    cam(8, (t0, (.5, 1.5, 3.3), (.05, 1.5, 0), 42), (k, (.45, 1.45, 3.15), (.05, 1.5, 0), 42, "l"), (k + .12, (.4, 1.3, 2.7), (.05, 1.42, 0), 42, "o"), (t1, (.35, 1.3, 2.5), (.05, 1.42, 0), 42, "l"))
    tecla(9, R_CAE, L_CAE, (0, 0, -14), ERR[2][0], SpineLow=(0, 0, -6), SpineUp=(0, 0, -10))
    # 10 · ya está encorvado
    t0, t1 = Q(10); k = DOBLA; P(10, mR=[[t0, *R_CAE], [k, *R_CAE], [k + .1, .75, .42, .4, 1, "o"], [k + .3, .55, .36, .42, 1], [t1, .62, .36, .4, 1]], mL=[[t0, *L_CAE], [k, *L_CAE], [k + .1, .75, .42, -.4, 1, "o"], [k + .34, .55, .36, -.42, 1], [t1, .62, .36, -.4, 1]], SpineLow=[[t0, 0, 0, -6], [k, 0, 0, -4], [k + .1, 0, 0, -44, "o"], [k + .24, 0, 0, -32], [k + .36, 0, 0, -36]], SpineUp=[[t0, 0, 0, -10], [k, 0, 0, -8], [k + .12, 0, 0, -46, "o"], [k + .28, 0, 0, -32], [k + .4, 0, 0, -36]], Head=[[t0, 0, 0, -14], [k + .14, 0, 0, -34, "o"], [k + .4, 0, 0, -22]], aplasta=[[k, .97], [k + .08, .84, "o"], [k + .2, .95], [k + .32, .91]])
    cam(10, (t0, (0, 1.3, 5.4), (0, 1.35, 0), 40), (t1, (0, 1.3, 5.0), (0, 1.3, 0), 40, "l"))
    ENC = dict(mR=[.62, .36, .4, 1], mL=[.62, .36, -.4, 1], SpineLow=(0, 0, -36), SpineUp=(0, 0, -36))
    # 11 · teclea despacito: «Thralldos», «Personaje creado»
    t0, t1 = Q(11); H = [[t0, 0, 0, 10]] + [z for t, _ in TEC if t >= t0 for z in ([t, 0, 0, 10], [t + .05, 0, 0, 4, "o"], [t + .12, 0, 0, 10])] + [[ACEPTA, 0, 0, 10], [CREADO[0] + .06, 0, 0, 24, "o"], [t1, 0, 0, 20]]; P(11, **ENC, Head=H, aplasta=.93); cam(11, (t0, (0, .97, 3.0), (0, .72, 0), 40), (t1, (0, .93, 2.7), (0, .72, 0), 40, "l"))
    # 12 · voltea despacio a la cámara: «Dos.»
    t0, t1 = Q(12); a, b = VOLTEA; v = VOZ["g3"]
    P(12, giro=F0 + 62, **{**ENC, "SpineLow": (0, 0, -18), "SpineUp": (0, 0, -14)}, Head=[[t0, 0, 0, 14], [a, 0, 0, 14], [b, 0, -60, 4], [v - .03, 0, -60, 4], [v + .06, 0, -60, -3, "o"], [v + .3, 0, -60, 4], [t1, 0, -60, 4]], Jaw=habla(t0, "g3", 18), aplasta=.95)
    cam(12, (t0, (.6, 1.5, 2.4), (.54, 1.47, .3), 36), (v - .15, (.53, 1.49, 1.55), (.52, 1.48, .3), 40, "s"), (v + .12, (.50, 1.50, 1.16), (.49, 1.49, .3), 44, "o"), (t1, (.50, 1.50, 1.13), (.49, 1.49, .3), 44))
    # 13 · le cae al lado otro igualito, con el mismo discurso
    def heroe(o, i, x, z, k, t0, **h):
        "cae del cielo en la misma pose"
        P(i, o=o, pos=(x, z), alza=[[t0, 7.5], [k - .24, 7.5], [k, 0, "i"], [C[i + 1], 0]], aplasta=[[t0, 1.2], [k - .02, 1.2], [k + .035, .62, "l"], [k + .14, 1.14, "o"], [k + .26, .97], [k + .36, 1]], **{**dict(mR=[[t0, -.1, 2.5, .8, 1], [k, -.1, 2.5, .8, 1], [k + .05, .5, .5, .9, 1, "l"], [k + .18, *R_CIELO, "o"]], mL=[[t0, -.1, 2.5, -.8, 1], [k, -.1, 2.5, -.8, 1], [k + .05, .5, .5, -.9, 1, "l"], [k + .22, *L_FLEX, "o"]], Head=[[t0, 0, 0, -14], [k + .2, 0, 0, 10, "o"], [k + .4, 0, 0, 3]]), **h})
        T.polvo(dict(t=k, x=x, y=T.a(x, z) + .12, z=z + .2, n=22, r=1.0, dur=.8, abre=2.8, sube=.5))
    BAJO = dict(mR=R_CAE, mL=L_CAE, SpineLow=(0, 0, -8), SpineUp=(0, 0, -14)); t0, t1 = Q(13); k = CAE2; x, z, *_ = CLON[0]; v = VOZ["g5"]; e = v + VDUR["g5"]
    P(13, **BAJO, Head=[[t0, 0, 0, 0], [k, 0, 0, 0], [k + .06, 0, 0, -16, "l"], [k + .3, 0, 0, 0], [k + .55, 0, -62, 6, "s"], [e - .5, 0, -62, 6], [e - .2, 0, -40, 2], [t1, 0, 0, -4]], alza=[[t0, 0], [k + .01, 0], [k + .1, .28, "o"], [k + .2, 0, "i"], [t1, 0]])
    heroe(CL[0], 13, x, z, k, t0, Jaw=habla(t0, "g5", 24))
    cam(13, (t0, (.1, 1.5, 4.0), (-.05, 1.35, 0), 40), (k - .02, (.1, 1.5, 3.9), (-.05, 1.35, 0), 40, "l"), (k + .12, (-.8, 1.2, 4.7), (-.85, 1.5, 0), 40, "o"), (t1, (-.8, 1.2, 4.35), (-.85, 1.5, 0), 40, "l"))
    # 14 · «Tres.» y al otro también se le cae el brazo
    t0, t1 = Q(14); v = VOZ["g4"]; k = CAEB3; P(14, **BAJO, Head=[[t0, 0, 0, -2], [v - .04, 0, 0, -2], [v + .06, 0, 0, -9, "o"], [v + .3, 0, 0, -2], [t1, 0, 0, -2]], Jaw=habla(t0, "g4", 18))
    P(14, o=CL[0], pos=(x, z), mR=mal(k, R_CIELO, R_CAE)(t0), mL=L_FLEX, Head=[[t0, 0, 0, 3], [k + .1, 0, 0, 3], [k + .2, 0, 34, -10, "o"]])
    cam(14, (t0, (-.25, 1.75, 3.3), (-.62, 1.7, 0), 38), (t1, (-.25, 1.75, 3.0), (-.62, 1.7, 0), 38, "l"))
    # 15 · y llueven: la zona inicial entera se llama Thrall
    t0, t1 = Q(15); w = TODOS; P(15, **BAJO, Head=[[t0, 0, 0, 2]] + [z for i, (cx, _, k, _) in enumerate(CLON[1:]) for z in ([k, 0, 0, 2 if not i else 4], [k + .08, 0, 38 if cx > 0 else -38, 4, "o"])] + [[w - .25, 0, 38, 4], [w - .05, 0, 0, 0]], alza=[[t0, 0]] + [z for _, _, k, _ in CLON[1:] for z in ([k, 0, "i"], [k + .07, .16, "o"])] + [[CLON[-1][2] + .2, 0, "i"], [t1, 0]])
    P(15, o=CL[0], pos=(x, z), mR=R_CAE, mL=mal(w, L_FLEX, L_CAE)(t0), Head=(0, 34, -8), **sesale(t0, w + .1))
    for i, (x, z, k, _) in enumerate(CLON[1:], 1):
        h = sesale(t0, w + .1); j = w + .015 * i
        heroe(CL[i], 15, x, z, k, t0, **h, mR=[[t0, -.1, 2.5, .8, 1], [k, -.1, 2.5, .8, 1], [k + .05, .5, .5, .9, 1, "l"], [k + .18, *R_CIELO, "o"], *mal(j, R_CIELO, R_CAE)(k + .3)[1:]], mL=[[t0, -.1, 2.5, -.8, 1], [k, -.1, 2.5, -.8, 1], [k + .05, .5, .5, -.9, 1, "l"], [k + .22, *L_FLEX, "o"], *mal(j, L_FLEX, L_CAE)(k + .3)[1:]])
    cam(15, (t0, (-.3, 1.3, 4.6), (-.4, 1.5, 0), 40), (t0 + .25, (-.25, 1.3, 4.9), (-.35, 1.5, 0), 40, "l"), (CLON[-1][2] + .1, (0, 1.6, 9.7), (0, 1.6, -.4), 40, "s"), (t1, (0, 1.6, 9.4), (0, 1.6, -.4), 40, "l"))
    json.dump(dict(cams=CAMS, nom=[["Thralldos", 0, y + 2.75, 0, 0]] + [[n, x, T.a(x, z) + 2.75, z, k] for x, z, k, n in CLON]), open(f"{O}/toma/e1_cams.json", "w"))
    cierra(T, "e1", COR[:-1], [2, 4, 2, 2, 4, 4, 3, 4, 2.5, 4, 1.5, 4, 6, 2, 3, 1.2])
if __name__ == "__main__":
    arma(); import sys as _s; f = f"{O}/toma/e1{_s.argv[2] if len(_s.argv) > 2 else ('_p' if len(_s.argv) > 1 and int(_s.argv[1]) < 1080 else '')}.json"; d = open(f, encoding="utf-8").read(); assert "npc/roko.glb" in d; open(f, "w", encoding="utf-8").write(d.replace("npc/roko.glb", "npc/roko_panza.glb"))   # el orco con hueso «Panza» es solo de esta escena
