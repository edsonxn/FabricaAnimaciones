# -*- coding: utf-8 -*-
"""Puesto 7 · las crías rojas de Los Humedales y la cena de la banda (Gavilán, 24-dic). Lo carga tomas.py (OTROS)."""
import math
from tomas import V, CR, D, WX, G_, dura, pal, pro, toma, mod
from t14 import R
from t13 import local
from t12 import cam_de
from t11 import salto
HUM = V + "mapas/humedales_4k.jpg"
CARM, PERD, ORCO, TROL, TAUR, MAGO = [CR + f"o1_{n}.glb" for n in ("cria_carmesi", "cria_carmesi", "orco_nv1", "trol_nv1", "tauren_nv1", "mago_humano")]
CALDERO = "/videos/wow_oro_1_30/atlas/modelos/o1_caldero_rojo.glb"      # el del juego, con paredes por dentro y caldo (caldero.py)
LLAMA = "#ff8a2a"


def camino(X, *q): return [[R(t), *X(x, z)] for t, x, z in q]


def glandula(X, x, z, t0, t1, dy, tam=.5, **k):
    """la glándula: bolsa de fuego que late (el juego solo tiene el icono; ese lo pone la 2D)"""
    u, v = X(x, z); return [dict(tipo="glandula", u=u, v=v, tam=tam, t0=R(t0), t1=R(t1), dy=dy, vuelve="la glándula del puesto 7", **k)]


def p7a():
    """P7A «Las colinas respiran»: las colinas pintadas del este se hinchan como lomos dormidos y de los pliegues salen tres crías rojas; una cae y deja la Glándula; las demás se sientan a oír el cuento"""
    f, p, q = dura("P7A"), lambda a, n=1: pal("P7A", "p7_1", a, n), lambda a, n=1: pal("P7A", "p7_2", a, n)
    col, est, cam_, gri, roj, peq, per, car, esc = p("colinas"), p("del este"), p("camino"), p("grim"), p("las rojas"), p("pequeñas"), p("perdida"), p("carmes"), p("escupefuego")
    bus, gla, lla, pq2, his, mej, lis = q("lo que buscas"), q("glandula"), q("llamas"), q("pequeña"), q("su historia"), q("la mejor"), q("la lista")
    X = local(.752, .565); L = [dict(tipo="mapa", textura=HUM, relieve=0, quema=.8, sat=1.0)]
    U = lambda *a: list(X(*a))
    for i, (ru, an, al, t) in enumerate([([(-7.6, 1.6), (-3.6, .2), (.8, .6), (4.6, -.9), (8.4, -2.0)], 2.1, 1.9, col), ([(2.6, 7.0), (5.2, 5.4), (8.6, 4.6), (11.8, 3.4)], 1.9, 1.7, est), ([(-3.8, -4.0), (.2, -5.0), (4.6, -4.6), (8.0, -4.4)], 1.5, 1.4, est + .5)]):
        L.append(dict(tipo="lomo", ruta=[U(*a) for a in ru], ancho=an, mapa=HUM, alto=[[0, 0], [R(t - .1), 0], [R(t + 1.3), al]], respira=.15, periodo=3.0, espinas=15, tamEspina=.62, color="#8a4a30", semilla=3 + i, ancla=f"lomo{i + 1}"))
        L.append(dict(tipo="polvo", u=U(*ru[2])[0], v=U(*ru[2])[1], t0=R(t), n=34, radio=.05, tam=1.3, color="#c49a62"))
    # tres crías, cada una de su pliegue y con lo suyo; vuelan a la izquierda (la columna derecha es de la 2D)
    fin = f + 1; dn = gla - .55
    def cria(gl, t, de, a, b, i, ult, anims, tam=1.55, **k):
        medio = k.pop("medio", (a[0] + .5, a[1] + .35)); c1, y1 = salto(de, a, t - .35, .8, 1.5, .3, 1.7)
        c = camino(X, *c1, (t + 1.3, *medio), (t + 2.0, *b), *ult); dy = [[R(t - .6), -1.75]] + y1 + [[R(t + 2.0), 1.5]] + k.pop("baja")
        c = [[R(t - .6), *[round(c[0][n] - (c[1][n] - c[0][n]) * .02, 6) for n in (1, 2)]]] + c            # nace bajo el lomo y lo atraviesa hacia arriba
        return mod(gl, *X(*b), alto=tam, mancha=1.1, t0=R(t - .6), camina=c, dy=dy, anims=anims, ancla=f"cria{i}", vuelve="una cría por nombre", rumboSuave=.3, **k)
    oir = lambda a: [(his - .3, *a[0]), (his + .7, *a[1]), (fin, a[1][0] + .001 * (a[1][0] < -2.4) - .001 * (a[1][0] >= -2.4), a[1][1] - .001)]
    L.append(cria(PERD, per, (-3.0, .9), (-4.4, 2.3), (-4.9, 3.3), 1, oir([(-4.9, 3.32), (-4.0, 3.1)]), [[0, "Run"], [per + 1.0, "Walk"], [esc + .6, "ReadySpellOmni"], [his - .3, "Run"], [his + .8, "Stand"], [mej, "Walk"]], baja=[[R(his), 1.4], [R(his + .7), .55], [R(mej), .55], [R(mej + .3), .85], [R(mej + .6), .55]]))
    L.append(cria(CARM, car, (.6, 1.0), (.1, 2.6), (-.4, 3.0), 2, oir([(-.42, 3.02), (-1.3, 3.3)]), [[0, "Run"], [car + 1.0, "Walk"], [bus, "ReadySpellDirected"], [his - .3, "Run"], [his + .8, "Stand"], [mej + .4, "Walk"]], baja=[[R(his), 1.4], [R(his + .7), .55], [R(mej + .3), .55], [R(mej + .6), .9], [R(mej + .9), .55]]))
    L.append(cria(PERD, esc, (-2.2, .3), (-2.4, 2.0), (-2.72, 2.5), 3, [(fin, -2.727, 2.51)], [[0, "Run"], [esc + .3, "SpellCast", .75, False], [esc + 1.65, "Walk"], [dn, "Death", 1.2, False]], baja=[[R(dn), 1.5], [R(dn + .5), .02], [R(his - .75), .02], [R(his + .1), -1.7]], tam=1.8, medio=(-2.6, 2.3), golpes=[R(dn - .05)], t1=R(his + .2)))
    L.append(dict(tipo="chorro", de=U(-3.05, 2.85), a=U(-5.0, 5.7), t0=R(esc + .6), dur=.75, boca="bone_Jaw", adel=.18, dy=2.3, ancho=26, tam=1.0, vuelve="la escupefuego hace honor a su nombre"))
    L.append(dict(tipo="polvo", u=U(-2.72, 2.5)[0], v=U(-2.72, 2.5)[1], t0=R(dn + .45), n=30, radio=.012, tam=1.0, color="#d0a070"))
    L.append(dict(tipo="polvo", u=U(-2.72, 2.5)[0], v=U(-2.72, 2.5)[1], t0=R(his - .75), n=26, radio=.010, tam=1.0, color="#d0a070", vuelve="la colina se traga a la cría"))
    c, y = salto((-2.8, 2.8), (-2.3, 4.5), gla - .1, .5, 1.3, .8, .08)
    L += glandula(X, -2.3, 4.5, gla - .1, fin, y + [[R(his), .08], [R(mej), .08], [R(mej + .8), 1.5], [R(f), 1.7]], .62, ancla="glandula")
    L.append(dict(tipo="fuego", puntos=[[*U(-2.3, 4.35), .75, .05]], op=[[0, 0], [R(lla), 0], [R(lla + .3), 1], [R(his), .8], [R(his + .3), 1]], llamas=6, chispas=26, luzInt=5, haloEncima=True, vuelve="llamas pequeñas, como su nombre"))
    # el cuento: un mago se sienta junto a la glándula y las crías lo escuchan
    L.append(mod(MAGO, 0, 0, alto=2.0, mancha=1.0, ancla="cuentista", t0=R(pq2 + .2), vuelve="el mago de siempre", camina=camino(X, (pq2 + .2, -8.2, 6.4), (his + .1, -3.6, 5.5), (fin, -3.58, 5.48)), anims=[[0, "Run"], [his + .1, "EmoteTalk"], [mej - .1, "EmoteTalkExclamation"], [lis - .2, "EmoteBow", 1, False]]))
    L.append(pro(f, [[0, [38, 24, 26]], [roj, [34, 18, 22]], [f, [30, 12, 20]]], nubes=[[0, .34], [f, .2]], viento=.08, niebla=dict(color="#d8b48a", densidad=[[0, .008], [roj, .006], [f, .009]]), color=dict(exposicion=1.03, luces="#ffd9a4")))
    C = cam_de(X)
    cam = [C(0, 1.4, .6, 31, 48, -30, sobre=.4), C(col + .3, .6, .6, 26, 43, -14, sobre=.8), C(cam_, 1.6, .8, 20, 38, -9, sobre=1.0), C(gri + .4, 1.0, 1.0, 18, 36, -4, sobre=1.0), C(peq, -.8, 1.4, 14.5, 34, 3, sobre=1.1), C(per + .5, -2.0, 1.9, 12.8, 33, 6, sobre=1.2), C(car + .3, -1.2, 2.0, 12.8, 33, 3, sobre=1.2), C(esc + .6, -1.6, 2.5, 12.0, 33, -3, sobre=1.2),
           C(gla, -1.2, 3.3, 10.6, 35, -6, sobre=.8), C(pq2, -1.0, 3.8, 9.6, 34, -9, sobre=.7), C(his + .6, -1.2, 4.2, 10.8, 34, -5, sobre=.8), C(mej + .5, -1.4, 4.2, 10.2, 33, 2, sobre=.9), C(f, -1.5, 4.2, 9.6, 32, 6, sobre=1.0)]
    return toma(f, "«Están en las colinas del este» → las colinas pintadas se hinchan y respiran: eran lomos dormidos, y de los pliegues salen las tres crías rojas → principio 5", "P7A · n.º 7 crías rojas · frases p7_1 y p7_2", cam, L), \
        [[R(col), "la tierra respira"], [R(est), "segundo lomo"], [R(per - .35), "chillido de cría"], [R(car - .35), "chillido de cría"], [R(esc - .35), "chillido de cría"], [R(esc + .6), "aliento de fuego"], [R(dn), "muere la cría"], [R(gla - .1), "cae la glándula"], [R(lla), "se prende"], [R(mej), "la glándula se eleva"]]


def p7b():
    """P7B «La cena de la banda»: la banda llega corriendo al caldero, la glándula lo prende, el primero que prueba escupe fuego y todos comen; al final aterriza una cría chiquita y todos la señalan: ella paga"""
    f, p, q = dura("P7B"), lambda a, n=1: pal("P7B", "p7_4", a, n), lambda a, n=1: pal("P7B", "p7_5", a, n)
    gen, lle, ban, gla, pic, aji, ali, dra, jug, ses, com, ant, jef = p("la gente"), p("llego"), p("las bandas"), p("la glandula"), p("picante"), p("aji"), p("aliento"), p("dragon"), p("jugadores"), p("sesenta"), p("lo comen"), p("antes"), p("jefe")
    una, niv, vei, pag, cen, bnd, ent = q("una cria"), q("de nivel"), q("veinticinco"), q("pagando"), q("la cena"), q("una banda"), q("entera")
    X = local(.752, .765); L = [dict(tipo="mapa", textura=HUM, relieve=0, quema=.8, sat=1.0)]; fin = f + 1; U = lambda *a: list(X(*a))
    L.append(mod(CALDERO, *X(0, 0), alto=2.0, mancha=2.6, posa="hierve: late con zoom desde que cae la glándula", ancla="caldero", dy=.35, zoom=[[0, 1], [R(gla + .5), 1]] + [[R(gla + .5 + .35 * i), 1 + (.045 if i % 2 else -.01)] for i in range(1, int((f - gla) / .35) + 2)]))
    L.append(dict(tipo="fuego", puntos=[[*U(0, .1), 1.5, 0]], op=[[0, .35], [R(gla + .4), .45], [R(gla + .7), 1], [R(una - .3), 1], [R(una + .4), .55], [R(pag), .55], [R(cen), 1]], llamas=10, chispas=50, luzInt=11, luzDist=4.5, haloEncima=True))
    c, y = salto((.6, 2.5), (0, 0), gla - .1, .6, 2.6, 1.3, 2.1)
    g = glandula(X, 0, 0, gla - .1, gla + .52, y, .62, ancla="glandula")[0]; g["ruta"] = [[R(t), *X(a, b)] for t, a, b in c]; L.append(g)
    for i, (t, n) in enumerate([(gla + .5, 60), (pic, 34), (aji, 50), (com, 34), (cen, 60)]): L.append(dict(tipo="polvo", u=U(0, 0)[0], v=U(0, 0)[1], dy=2.2, t0=R(t), dur=.5, n=n, radio=.008, tam=.8, vida=1.1, sube=2.2, color=LLAMA, semilla=20 + i, vuelve="el caldero hierve"))
    # la banda: doce que llegan de todos lados y dejan abierto el frente
    gente = [(ORCO, 2.25), (TROL, 2.35), (TAUR, 2.6), (ORCO, 2.2), (TROL, 2.3), (TAUR, 2.55)]
    for i in range(12):
        fila = i % 2; an = math.radians(-172 + i * (164 / 11)); ra = 3.5 + 1.9 * fila; gl, al = gente[(i * 5 + fila) % 6]
        a = (ra * math.cos(an), ra * math.sin(an) * .86); de = (2.9 * a[0], 2.4 * a[1]); t = lle - .75 + .06 * ((i * 7) % 12)
        com_ = com - .1 + .05 * ((i * 5) % 7); an_ = [[0, "Run", 1.15], [t + 1.0, "EmoteTalk"], [gla + .5, "EmoteLaugh"], [aji - .2, "Stand"], [ali + .3, "EmoteApplaud"], [jug, "EmoteTalk"], [com_, "EmoteEat"], [jef - .1, "BattleRoar" if gl is not TAUR else "EmoteRoar"], [una - .5, "Stand"], [vei + .2, "EmoteTalkQuestion"], [pag + .04 * (i % 5), "EmotePoint", 1, False], [bnd + .05 * (i % 6), "EmoteCheer"]]
        L.append(mod(gl, *X(*a), alto=al, mancha=1.0, t0=R(t), camina=camino(X, (t, *de), (t + 1.0, *a), (fin, a[0] * .999, a[1] * .999)), anims=an_, fase=.31 * i, ancla=f"banda{i + 1}", vuelve="la banda entera"))
    # el catador: prueba el Ají y echa fuego hacia la derecha
    L.append(mod(ORCO, 0, 0, alto=2.4, mancha=1.0, ancla="catador", t0=R(gla + .9), t1=R(jug + 1.0), vuelve="el que prueba primero", camina=camino(X, (gla + .9, 7.5, 5.0), (pic + .5, 1.9, 1.9), (ali - .1, 1.88, 1.88), (ali + .05, 2.0, 1.92), (dra + .8, 2.02, 1.925), (jug + 1.0, 8.0, 4.8)), anims=[[0, "Run", 1.2], [pic + .5, "EmoteEat"], [ali - .05, "BattleRoar", .7, False], [dra + .8, "Run", 1.3]]))
    L.append(dict(tipo="chorro", de=U(2.45, 2.0), a=U(6.6, 3.2), t0=R(ali + .05), dur=1.05, boca="bone_Jaw", adel=.12, dy=1.95, ancho=28, barrido=9, tam=1.25, n=130, luz=18, vuelve="el aliento del que lo comió"))
    # la que paga: una cría chiquita aterriza al frente, sola
    L.append(mod(CARM, 0, 0, alto=1.0, mancha=.8, ancla="cria", t0=R(una - .5), vuelve="la que paga la cena", camina=camino(X, (una - .5, 6.4, 6.6), (vei, .9, 3.3), (vei + .3, .85, 2.9), (fin, .849, 2.88)), dy=[[R(una - .5), 3.2], [R(vei), .5], [R(pag - .1), .4], [R(pag + .2), .15], [R(cen + .2), .45], [R(f), .3]], anims=[[0, "Run"], [vei, "Stand"], [pag, "CombatCritical", 1, False], [cen + .1, "ReadySpellOmni"]]))
    L.append(dict(tipo="polvo", u=U(.9, 3.0)[0], v=U(.9, 3.0)[1], t0=R(vei), n=18, radio=.006, tam=.7, color="#c8a878"))
    L += [dict(tipo="polvo", u=U(.85, 2.2)[0], v=U(.85, 2.2)[1], t0=R(t), n=26, radio=.004, tam=.5, vida=.9, sube=2.6, color="#ffd24a", semilla=40 + i, vuelve="se le va el oro") for i, t in enumerate((pag + .2, cen, ent))]
    L.append(pro(f, [[0, [26, 18, 18]], [f, [20, -16, 16]]], nubes=[[0, .3], [f, .4]], viento=.07, niebla=dict(color="#a8754e", densidad=.008), color=dict(exposicion=.96, luces="#ffc98a", vineta=.34)))
    C = cam_de(X)
    cam = [C(0, -1.6, .2, 17, 46, 8, sobre=.8), C(lle, -1.7, .2, 14.5, 38, 4, sobre=1.0), C(gla - .1, -1.7, .4, 12.4, 33, -2, sobre=1.2), C(pic, -1.3, .5, 10.8, 31, -6, sobre=1.4), C(ali, -.4, .9, 11.6, 31, -10, sobre=1.3), C(dra + .5, -.2, 1.0, 12.4, 32, -13, sobre=1.2), C(com, -1.3, .2, 14.0, 34, -6, sobre=1.1), C(jef, -1.5, .1, 14.4, 35, 0, sobre=1.1),
           C(una, -.6, .9, 13.2, 33, 7, sobre=1.0), C(vei + .1, -.5, 1.6, 10.6, 31, 11, sobre=.9), C(pag, -.5, 1.4, 10.0, 31, 13, sobre=1.0), C(f, -1.0, .5, 14.6, 36, 17, sobre=1.0)]
    return toma(f, "«Lo que hace picante el Ají aliento de dragón» → la glándula prende el caldero, el primero que prueba escupe fuego, doce comen a la vez y luego señalan a la cría que paga → principio 2", "P7B · n.º 7 el Ají aliento de dragón · frases p7_4 y p7_5", cam, L), \
        [[R(lle - .75), "carrera de la banda"], [R(gla + .5), "la glándula cae y hierve"], [R(ali), "aliento de fuego"], [R(com), "todos comen"], [R(jef - .1), "grito de batalla"], [R(vei), "aterriza la cría"], [R(pag), "todos la señalan"], [R(pag + .2), "monedas"], [R(bnd), "festejo"]]


TOMAS = [("P7A", p7a), ("P7B", p7b)]
