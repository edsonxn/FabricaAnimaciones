# -*- coding: utf-8 -*-
"""Puesto 8 · los remolinos de Poniente y su Polvo mágico (Gavilán, 24-dic). Lo carga tomas.py (OTROS)."""
import math
import numpy as np
from tomas import V, W, CR, D, WX, G_, dura, pal, pro, toma, mod, alfa
from t14 import R
from t13 import local
from t12 import cam_de
from t11 import salto, PON, WE
MAGO, GRANJ, ORCO, TROL, LOBO, CABA, DIAB = [CR + f"o1_{n}.glb" for n in ("mago_humano", "granjero", "orco_nv1", "trol_nv1", "lobo_epico", "caballo_epico", "diablo_polvo")]
CERCA, ESPAN, HENO = WE + "westfallfence/westfallfence.glb", WE + "scarecrow/westfallscarecrow.glb", None
SACO = G_ + "passivedoodads/furniture/containers/sack01.glb"
ARENA = "#cfae72"


def camino(X, *q): return [[R(t), *X(x, z)] for t, x, z in q]
def remolino(X, q, alto, radio, t1, i=0, n=420, paja=160, **k): m = q[len(q) // 2]; k.setdefault("vuelve", "los remolinos del puesto 8"); return dict(tipo="tolvanera", u=X(*m[1:])[0], v=X(*m[1:])[1], ruta=camino(X, *q), alto=alto, radio=radio, n=n, paja=paja, t0=R(q[0][0]), t1=R(t1), color=ARENA, semilla=6 + i, **k)


def p8a():
    """P8A «Lo que se lleva el remolino»: se come el trigo, la cerca y el espantapájaros; el mago lo esquiva dos veces, y a la tercera no: suelta el Polvo mágico. Luego diez remolinos iguales, y solo unos cuantos sueltan algo"""
    f, p, q = dura("P8A"), lambda a, n=1: pal("P8A", "p8_1", a, n), lambda a, n=1: pal("P8A", "p8_2", a, n)
    rem, gir, sol, cam_, tri, vis, cien, seg, esq, cien2 = p("remolinos"), p("giran"), p("solos"), p("los campos"), p("trigo"), p("los has visto"), p("cien veces"), p("seguro"), p("esquivaste"), p("cien veces", 2)
    enc, pol, mag, pap, sue, cua, diez, far, jur, men = q("encima"), q("polvo"), q("magico"), q("sobre el papel"), q("lo sueltan"), q("cuatro"), q("diez"), q("quien"), q("jura"), q("menos")
    X, Y = local(.392, .517), local(.366, .632); L = [dict(tipo="mapa", textura=PON, relieve=0, quema=.8, sat=.98)]
    muere = enc + .25
    ru = [(-.6, -5.2, -1.9), (gir, -3.6, -.9), (cam_, -1.4, .4), (tri + .4, .2, .9), (vis + .4, 1.0, 2.6), (cien + .1, 1.9, 2.0), (seg, 2.35, .55), (esq + .1, 3.3, -.3), (cien2 + .5, 3.4, 1.3), (enc - 1.2, 2.2, 2.5), (enc - .5, 1.0, 1.9), (muere + .5, .7, 1.8)]
    campo = [(-4.1, -.5), (-1.2, -3.6), (.75, -1.3), (2.4, 1.0), (1.1, 1.9), (-.7, 3.4), (-2.4, 2.0)]
    L.append(dict(tipo="trigal", poligono=[list(X(*a)) for a in campo], n=3600, alto=.82, semilla=8, viento=.12, arranca=[dict(ruta=camino(X, *ru[:6]), radio=.85)], pasan=[camino(X, *ru[:6])], radio=1.5, vuelve="trigo otra vez, pero aquí lo arrancan"))
    piezas = [(CERCA, cam_ - .1, 1.5, .55, 1.45, .3, (-.9, .2)), (ESPAN, tri, 1.5, .72, 1.1, 2.4, (.3, 1.2)), (CERCA, vis + .3, 1.4, .38, 1.5, 4.3, (.6, 1.95)), (alfa("world/azeroth/westfall/passivedoodads/detail/westfallcabbage.glb"), sol, .55, .30, 1.2, 1.2, (-2.6, -.4))]
    CAEN = [((-1.5, 3.0), 80), ((2.5, 3.0), 84), ((-.7, .2), -76), ((.1, 3.4), 0)]      # dónde queda cada pieza y cuánto se tumba: el propio remolino las suelta (antes eran otros modelos y brincaban en 10,32)
    L.append(remolino(X, ru, 3.7, .95, muere, ancla="remolino", n=560, paja=260, op=.46, objetos=[dict(gltf=g, t=R(t), tam=ta, h=h, r=ra, fase=fa, de=list(X(*de)), suelta=R(muere), en=list(X(*a)), tumba=tu, tarda=.55) for (g, t, ta, h, ra, fa, de), (a, tu) in zip(piezas, CAEN)]))
    for g, t, ta, h, ra, fa, de in piezas[:3]:                 # antes de volar, cada cosa está en su sitio; al morir el remolino, todo cae
        L.append(mod(g, *X(*de), alto=1.0 if g is CERCA else 1.6, giro=30 * fa, mancha=.7, t1=R(t), vuelve="lo que se va a llevar"))
    cen = (.75, 1.85)
    for a, _ in CAEN[:3]:
        L.append(dict(tipo="polvo", u=X(*a)[0], v=X(*a)[1], t0=R(muere + .5), n=16, radio=.006, tam=.8, color=ARENA))
    # el mago: baja por el camino, lo esquiva, lo esquiva otra vez, y se harta
    L.append(mod(MAGO, 0, 0, alto=1.9, mancha=.9, ancla="mago", t0=R(tri + .5), vuelve="el mago de siempre", rumboSuave=.3, camina=camino(X, (tri + .5, 3.6, -4.2), (seg - .25, 3.7, -1.3), (seg + .15, 5.2, -1.3), (esq - .1, 5.2, -1.1), (esq + .35, 5.9, -.2), (cien2 + .55, 5.6, 1.3), (enc - .75, 4.1, 3.2), (enc + 9, 4.09, 3.196)),
                 anims=[[0, "Run", 1.1], [seg - .25, "Jump", 1.2, False], [seg + .3, "EmoteNo"], [esq - .1, "Run", 1.2], [cien2 - .35, "Jump", 1.2, False], [cien2 + .3, "Run", 1.0], [enc - .75, "MagSpellCastBothFront", 1.1, False], [enc + .8, "EmoteCheer"], [pap + .4, "Stand"]]))
    L.append(dict(tipo="dardo", de=[*X(3.7, 3.0), 1.15], a=[*X(cen[0], cen[1]), 1.3], t0=R(enc - .15), dur=.36, radio=.20, color="#7fd4ff", vuelve="la escarcha del mago"))
    L.append(dict(tipo="polvo", u=X(*cen)[0], v=X(*cen)[1], t0=R(muere), n=36, radio=.015, tam=1.25, color=ARENA))
    s1, s2 = salto(cen, (1.25, 2.9), muere + .1, .55, .4, 2.2, 0), salto((1.251, 2.9), (4.0, 3.2), pap - .15, .45, .7, 0, .8)      # el botín: cae, y el mago lo jala a su bolsa
    L.append(mod(SACO, 0, 0, alto=.50, mancha=.6, t0=R(muere + .1), ancla="polvo_magico", camina=camino(X, *[(t, x, z) for t, x, z in s1[0] + s2[0]]), dy=s1[1] + s2[1], brillo="#3f8fff", brilloK=.2, t1=R(pap + .30), zoom=[[R(muere + .1), .06], [R(muere + .34), 1], [R(pap + .08), 1], [R(pap + .30), .12]]))
    L[-1]["u"], L[-1]["v"] = X(1.25, 2.9)
    L.append(dict(tipo="luz", xyz=[(X(1.25, 2.9)[0] - .5) * 100, .9, (X(1.25, 2.9)[1] - .5) * D], color="#6fc0ff", dist=5, intensidad=[[0, 0], [R(pol), 0], [R(mag), 16], [R(pap + .4), 8], [R(pap + .7), 0]]))
    # sobre el papel: diez remolinos en dos filas; cuatro sueltan… y al final dos de los cuatro se borran
    su, nn = [1, 3, 5, 9], 0
    for i in range(10):
        x, z = -3.7 + 1.72 * (i % 5) + (.5 if i > 4 else 0), (-1.2 if i < 5 else 1.0); t0 = pap - .15 + .07 * i; k = su.index(i) if i in su else None; mu = sue + .15 + .36 * k if k is not None else f + 1
        L.append(remolino(Y, [(t0, x, z), (t0 + 3, x + .12, z + .08), (f + 1, x - .06, z)], 2.15, .42, mu + .3, i, n=170, paja=46, op=.85, vuelve="diez iguales: la cuenta de la voz", ancla=f"r{i + 1}"))
        if k is None: continue
        L.append(dict(tipo="polvo", u=Y(x, z)[0], v=Y(x, z)[1], t0=R(mu), n=16, radio=.004, tam=.6, color=ARENA))
        fin = men + .05 + .3 * (k == 3) if k in (1, 3) else f + 1
        L.append(mod(SACO, *Y(x + .1, z + .25), alto=.42, mancha=.5, t0=R(mu + .05), t1=R(fin + .18), op=[[0, 1], [R(fin), 1], [R(fin + .18), 0]], manchaOp=True, entra="cae", brillo="#3f8fff", brilloK=.2, ancla=f"suelta{k + 1}", vuelve="el Polvo mágico que sueltan"))
        if fin < f: L.append(dict(tipo="polvo", u=Y(x, z)[0], v=Y(x, z)[1], t0=R(fin), n=14, radio=.003, tam=.5, color="#8fc8ff"))
    L.append(mod(GRANJ, 0, 0, alto=1.85, mancha=.9, ancla="farmeador", t0=R(far - .25), camina=camino(Y, (far - .25, -5.4, 4.5), (jur - .05, -2.5, 3.3), (f + 1, -2.49, 3.298)), anims=[[0, "Walk", 1.4], [jur - .05, "EmoteNo"], [men, "EmoteTalkSubdued"]]))
    L.append(pro(f, [[0, [44, 26, 22]], [enc, [40, 22, 26]], [f, [36, 30, 24]]], nubes=[[0, .26], [f, .14]], viento=.09, niebla=dict(color="#e0b878", densidad=.005), color=dict(exposicion=1.03, luces="#ffe2ae")))
    C, CY = cam_de(X), cam_de(Y)
    cam = [C(0, -1.6, -1.0, 11.2, 34, 26, sobre=1.0), C(sol, -1.2, -.1, 9.6, 32, 14, sobre=1.0), C(tri + .2, 1.0, .8, 9.4, 31, -1, sobre=1.0), C(cien, 2.4, .8, 10.0, 32, -9, sobre=1.0), C(esq, 3.7, .2, 9.6, 31, -14, sobre=1.0), C(cien2 + .1, 3.9, 1.5, 9.8, 32, -10, sobre=.9), C(enc, 3.5, 2.2, 9.2, 32, -5, sobre=.8), C(mag + .3, 3.1, 2.6, 7.4, 34, -2, sobre=.5),
           CY(pap + .5, 1.2, .3, 13.0, 41, 4, sobre=.4), CY(cua, 1.0, .3, 12.0, 39, 0, sobre=.4), CY(diez + .5, .8, .5, 11.6, 38, -4, sobre=.4), CY(jur, .3, 1.1, 11.2, 36, -8, sobre=.5), CY(f, .2, 1.1, 10.6, 35, -10, sobre=.5)]
    return toma(f, "«Seguro que los esquivaste cien veces» → el remolino se lleva trigo, cerca y espantapájaros mientras el mago lo esquiva dos veces; luego diez en fila y se cuenta cuántos sueltan → principio 4", "P8A · n.º 8 Polvo mágico · frases p8_1 y p8_2", cam, L), \
        [[0, "viento de remolino"], [R(cam_ - .1), "madera que se arranca"], [R(tri), "se va el espantapájaros"], [R(seg - .25), "brinco del mago"], [R(cien2 - .35), "segundo brinco"], [R(enc - .15), "proyectil de escarcha"], [R(muere), "el remolino revienta"], [R(muere + .5), "cae todo lo que traía"]] + [[R(sue + .15 + .36 * k), f"suelta {k + 1} de 4"] for k in range(4)] + [[R(men), "se borra uno"], [R(men + .35), "se borra otro"]]


def jinete(X, mont, ab, dy, quien, aq, ruta, i, k=1.12, tinte=None, anims=None, monta=None, **m):
    """jinete de verdad: la montura corre y quien la monta va sentado a la altura del lomo, con la misma ruta (medido con mide_huesos.py)"""
    q = camino(X, *ruta); c = dict(camina=q, t0=R(ruta[0][0]), t1=R(ruta[-1][0]), fase=.23 * i, vuelve="los tres jinetes", rumboSuave=.3, **m)
    a = mod(mont, *X(*ruta[-1][1:]), alto=R(ab * k), mancha=1.5, ancla=f"jinete{i + 1}", anims=anims or [[0, "Run", 1.35]], **c)
    if tinte: a.update(tipo="vuelo", **tinte)
    return [a, mod(quien, *X(*ruta[-1][1:]), alto=R(aq * k), dy=R(dy * k), mancha=False, anims=monta or [[0, "Mount"]], **c)]


def p8b():
    """P8B «Tres épicos para un remolino»: cinco remolinos al oeste de la Colina y tres por el sur; el mago vacía un punto y se queda solo; después, tres jinetes de nivel 60 chocan persiguiendo al mismo"""
    f, p, q = dura("P8B"), lambda a, n=1: pal("P8B", "p8_6", a, n), lambda a, n=1: pal("P8B", "p8_7", a, n)
    gru, cen, oes, col, ctl, otr, sul, sur, uno, pun, bas, mov = p("un grupo"), p("el centro"), p("al oeste"), p("la colina"), p("centinela"), p("otros"), p("sueltos"), p("el sur"), p("un solo"), p("punto"), p("basta"), p("moverse")
    ver, rar, jug, niv, ses, mon, epi, per, rem, niv2, die = q("vas a ver"), q("muy raro"), q("jugadores"), q("de nivel"), q("sesenta"), q("montura"), q("epica"), q("persiguiendo"), q("remolinos"), q("de nivel", 2), q("dieciocho")
    X, S = local(.478, .505), local(.585, .682); L = [dict(tipo="mapa", textura=PON, relieve=0, quema=.8, sat=.98)]
    ofi = [(-2.6, -1.4), (.3, -2.5), (2.6, -.6), (-1.4, 1.5), (3.0, 2.2)]; orden = [3, 0, 1, 4, 2]; mu = {k: uno - .55 + .42 * j for j, k in enumerate(orden)}
    for i, (x, z) in enumerate(ofi):
        t0 = gru - .35 + .17 * i; a = i * 1.9; r = [(t0 + .6 * k, x + .7 * math.sin(a + k * .8), z + .5 * math.cos(a * 1.3 + k * .7)) for k in range(1 + int((mu[i] + .6 - t0) / .6))]
        L.append(remolino(X, r, 2.7, .62, mu[i] + .35, i, n=200, paja=70, op=.72, vuelve="el grupo del oeste", ancla=f"oeste{i + 1}")); x, z = r[-1][1:]
        L.append(dict(tipo="polvo", u=X(x, z)[0], v=X(x, z)[1], t0=R(mu[i]), n=20, radio=.008, tam=.9, color=ARENA)); ofi[i] = (x, z)
    for i, ((u, v), t) in enumerate(zip([(.452, .640), (.512, .690), (.588, .682)], (otr, sul + .1, sur))):
        P = local(u, v); L.append(remolino(P, [(t + .8 * k, .6 * math.sin(k * 1.1 + i), .45 * math.cos(k * .9 + i)) for k in range(4)], 3.4, .8, uno + .45, 10 + i, n=190, paja=60, op=.74, vuelve="los sueltos del sur", ancla=f"sur{i + 1}"))
    # el mago vacía el punto (se voltea a cada uno antes de lanzar) y se queda sin nada que matar
    pm, mira_ = [.9, .35], []
    for k in orden:
        dx, dz = ofi[k][0] - pm[0], ofi[k][1] - pm[1]; q_ = math.hypot(dx, dz); mira_.append((mu[k] - .40, *pm)); pm = [pm[0] + .03 * dx / q_, pm[1] + .03 * dz / q_]; mira_.append((mu[k] - .14, *pm))
    L.append(mod(MAGO, 0, 0, alto=2.1, mancha=1.0, ancla="mago", t0=R(ctl), t1=R(mov + 1.5), vuelve="el mago de siempre", camina=camino(X, (ctl, 5.6, 2.2), (mu[orden[0]] - .62, .9, .35), *mira_, (mov - .25, pm[0] + .02, pm[1] + .02), (mov + 1.5, 2.0, 7.4)), anims=[[0, "Run", 1.15], *[[R(mu[k] - .42), "MagSpellCastBothFront", 2.6, False] for k in orden], [bas - .1, "EmoteTalkQuestion"], [mov - .25, "Run", 1.2]]))
    for j, k in enumerate(orden): L.append(dict(tipo="dardo", de=[*X(.8, .3), 1.2], a=[*X(*ofi[k]), 1.1], t0=R(mu[k] - .28), dur=.28, radio=.17, color="#7fd4ff", vuelve="un hechizo por remolino"))
    # el raro: un remolino chiquito que huye, y tres jinetes detrás
    ch = die - .05
    hu = [(ver - .6, -7.2, -1.2), (rar, -3.2, .2), (jug, .2, -.8), (ses, 1.8, .7), (mon, 0, 1.6), (epi + .1, -2.2, .4), (per + .3, -1.0, -1.1), (rem, 1.2, -.7), (niv2, 1.0, .5), (ch, .2, .55), (ch + .2, .2, .55), (f - .05, 1.5, 2.7), (f + 1, 2.2, 4.0)]
    L.append(remolino(S, hu, 2.3, .55, f + 2, 20, n=320, paja=110, op=.6, ancla="perseguido", objetos=[]))
    L += jinete(S, LOBO, 2.02, 1.40, ORCO, 2.36, [(jug - 1.35, -9.8, -.6), (ses - .1, -1.6, -.9), (mon - .29, 1.4, -.075), (mon - .09, 2.2, .0), (mon + .07, 2.55, -.35), (mon + .24, 2.2, -.8), (epi + .09, .2, -.95), (per + .26, -3.4, -1.5), (per + .5, -4.45, -1.35), (rem - .26, -4.75, -.85), (rem - .1, -4.6, -.6), (ch - .1, -2.15, .5), (f + 1, -2.14, .5)], 0, anims=[[0, "Run", 1.35], [ch - .1, "CombatCritical", 1, False]], monta=[[0, "Mount"]])
    L += jinete(S, CABA, 2.67, 1.93, MAGO, 2.11, [(jug - .55, -9.4, 1.25), (ses + .3, -2.4, .9), (mon + .3, 1.6, 1.9), (epi + .3, 3.8, .2), (per + .4, 4.4, -1.6), (rem, 4.6, -1.2), (ch - .1, 3.05, .55), (f + 1, 3.04, .552)], 1, anims=[[0, "Run", 1.35], [ch - .1, "CombatCritical", 1, False]])
    L += jinete(S, LOBO, 2.02, 1.40, TROL, 2.30, [(jug - .5, -11.3, -2.0), (ses + .6, -3.0, -2.2), (mon + .5, 1.2, -2.6), (epi + .4, 2.6, -3.4), (rem, .9, -5.0), (ch - .1, .35, -2.5), (f + 1, .35, -2.49)], 2, tinte=dict(matiz=0, sat=.25, valor=1.15, gamma=.9), anims=[[0, "Run", 1.35], [ch - .1, "CombatCritical", 1, False]])
    L.append(dict(tipo="polvo", u=S(.2, .2)[0], v=S(.2, .2)[1], t0=R(ch - .05), n=34, radio=.012, tam=1.0, color=ARENA))
    L.append(pro(f, [[0, [40, 46, 20]], [mov, [40, 26, 24]], [f, [44, 18, 22]]], nubes=[[0, .16], [f, .24]], viento=.09, niebla=dict(color="#e2b26c", densidad=[[0, .003], [ver, .007], [f, .009]]), color=dict(exposicion=1.03, luces="#ffdba0")))
    C, CS = cam_de(X), cam_de(S)
    cam = [C(0, 2.6, .4, 22, 50, 4, sobre=.6), C(oes, 2.6, .2, 19, 46, 0, sobre=.8), C(ctl + .1, 3.0, .6, 17.5, 43, -4, sobre=.9), C(otr + .1, 3.8, 6.6, 28, 50, 1, sobre=.6), C(sur + .55, 4.2, 7.0, 27, 49, 3, sobre=.6), C(uno + .5, .7, .4, 12.0, 37, 8, sobre=.9), C(bas + .2, .7, .3, 9.6, 33, 11, sobre=1.0), C(mov + .1, 1.0, 1.4, 11.0, 35, 6, sobre=.9),
           CS(ver, -3.6, -.4, 13.0, 33, -8, sobre=.9), CS(rar + .2, -1.9, .0, 11.0, 30, -10, sobre=1.0), CS(ses, -.6, .1, 12.0, 29, -5, sobre=1.1), CS(epi, .4, .1, 12.4, 29, 3, sobre=1.1), CS(rem, .4, -.4, 12.0, 30, 7, sobre=1.0), CS(ch, .3, .0, 10.6, 31, 9, sobre=1.0), CS(f, .5, .5, 10.2, 32, 11, sobre=.9)]
    return toma(f, "«Jugadores de nivel sesenta, con montura épica, persiguiendo remolinos» → el mago vacía un punto y se queda solo; en el sur, tres jinetes chocan por el mismo remolino y se les escapa en medio → principio 7", "P8B · n.º 8 Polvo mágico · frases p8_6 y p8_7", cam, L), \
        [[0, "viento"], [R(otr), "nace un remolino al sur"], [R(sul + .1), "otro"], [R(sur), "otro"]] + [[R(mu[k]), "revienta un remolino"] for k in orden] + [[R(mov - .25), "carrera"], [R(jug - 1.35), "galope y aullido de lobo"], [R(ch - .05), "choque de los tres"], [R(ch + .35), "el remolino se va"]]


TOMAS = [("P8A", p8a), ("P8B", p8b)]
