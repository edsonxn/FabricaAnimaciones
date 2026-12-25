# -*- coding: utf-8 -*-
"""Puesto 13 · lo que quedaba del cobre en Elwynn: los lobos que muerden y la carreta de hierbas (Gavilán, 24-dic). Lo carga tomas.py (OTROS)."""
import math
import numpy as np
from tomas import SU, V, W, CR, D, WX, NODO, dura, pal, pro, toma, mod, mata, alfa
from t14 import CARNE, R, a_la_vista
ELW = V + "mapas/elwynn_4k.jpg"
LOBO, MAGO, MINERO, GRANJERO = [CR + f"o1_{n}.glb" for n in ("lobo_joven", "mago_humano", "minero_humano", "granjero")]
T_ = "world/azeroth/elwynn/passivedoodads/trees/"
ARBOL = [alfa(T_ + f"elwynntree{n}.glb") for n in ("canopy01", "canopy03", "mid01")]
PICO = CR + "o1_pico.glb"
def local(cx, cy): return lambda x, z: (R(cx + x / 100, 5), R(cy + z / D, 5))


def vuelta(X, q, de, a, t0, t1, n=9, fin=None):
    """parado en q, gira del rumbo `de` al rumbo `a` por el lado corto, en n pasitos (con `camina` el rumbo es el del tramo: de un tramo a otro brincaría en un cuadro)"""
    g0, g1 = math.atan2(de[1], de[0]), math.atan2(a[1], a[0]); d = (g1 - g0 + math.pi) % (2 * math.pi) - math.pi; x, z = q; r = [[round(t0, 3), *X(x, z)]]
    for k in range(1, n + 1): g = g0 + d * k / n; x += .004 * math.cos(g); z += .004 * math.sin(g); r.append([round(t0 + (t1 - t0) * k / n, 3), *(round(w, 7) for w in X(x, z))])
    if fin: r.append([round(fin, 3), *(round(w, 7) for w in X(x + .02 * math.cos(g1), z + .02 * math.sin(g1)))])      # y ahí se queda, mirando a `a`
    return r


def p13b():
    """P13B «Los lobos muerden, y las piedras no»: el mago caza un lobo y termina corriendo en círculos con dos colgados del pantalón; al minero, los lobos se le sientan a mirar"""
    f, p = dura("P13B"), lambda a, n=1: pal("P13B", "p13_6", a, n)
    lob, este, carne, uno, hora, mitad, lob2, mue, pie, no = p("los lobos"), p("este"), p("la carne"), p("uno"), p("hora"), p("mitad"), p("los lobos", 2), p("muerden"), p("piedras"), p("piedras") + .6
    X = local(.8050, .7850); H = lambda x, z, y: [*X(x, z), y]
    L = [dict(tipo="mapa", textura=ELW, relieve=0, quema=.9, sat=1.0)]
    # 1 · la caza: el mago detrás del lobo, que cae
    tm = R(este + .55)
    L.append(mod(LOBO, 0, 0, alto=1.25, mancha=1.2, ancla="lobo1", camina=[[0, *X(-4.6, -.5)], [tm, *X(.5, .05)], [tm + .3, *X(.95, .1)], [f, *X(.96, .1)]], anims=[[0, "Run", 1.15], [tm, "Death", 1.3, False]]))
    L.append(dict(tipo="dardo", de=H(-1.5, .1, 1.3), a=H(.5, .05, .7), t0=R(tm - .3), dur=.3, radio=.26, color="#ff9a3c"))
    L.append(dict(tipo="polvo", u=X(.8, .1)[0], v=X(.8, .1)[1], t0=tm, n=34, radio=.008, tam=.9, color="#b9a266"))
    L.append(mod(CARNE[0], *X(.55, 1.15), ancho=1.0, giro=30, t0=R(carne - .1), entra="cae", mancha=.9, ancla="carne"))
    L.append(dict(tipo="moneda", u=X(-1.2, 1.6)[0], v=X(-1.2, 1.6)[1], t0=R(uno - .1), radio=.5, ancla="uno", vuelve="las monedas son la cuenta del puesto"))
    # 2 · el mago: caza, cobra y corre en círculos con dos detrás
    c0, r0, w = (-1.3, -1.7), 1.8, 2.9
    giro_ = lambda t, d=0: X(c0[0] + r0 * math.cos(-math.pi / 4 + w * (t - d) - w * (mue + .55)), c0[1] + r0 * .8 * math.sin(-math.pi / 4 + w * (t - d) - w * (mue + .55)))
    ini = R(mue + .55); ts = np.arange(ini, f + .15, .12)
    L.append(mod(MAGO, 0, 0, alto=1.75, mancha=1.0, ancla="mago", camina=[[0, *X(-7.3, -.2)], [tm - .75, *X(-1.95, .05)], [tm - .3, *X(-1.9, .05)], [mue - .42, *X(-1.899, .05)], [mue + .05, *X(-1.1, -1.1)], [ini, *giro_(ini)]] + [[R(t), *giro_(t)] for t in ts[1:]],
                 anims=[[0, "Run", 1.15], [tm - .75, "MagSpellCastBothFront", 1.1, False], [tm + .5, "EmoteTalkExclamation"], [uno, "EmoteTalkQuestion", 1, False], [mitad - .5, "EmoteTalkSubdued"], [mue - .42, "Run", 1.5]]))
    for k, (de, q, d) in enumerate([((-6.3, -2.1), (-3.8, -.35), .72), ((-5.6, 2.2), (-4.0, 1.5), 1.30)]):
        ll = mue - .1 + .22 * k
        L.append(mod(LOBO, 0, 0, alto=(1.25, 1.15)[k], mancha=1.2, ancla=f"muerde{k + 1}", vuelve="la manada del mismo bosque", t0=R(lob2 - .9 + .35 * k), camina=[[R(lob2 - .9 + .35 * k), *X(*de)], [R(ll), *X(*q)], [R(ini + d), *giro_(ini)]] + [[R(t + d), *giro_(t)] for t in ts[1:] if t + d < f + .2],
                     anims=[[0, "Run", 1.25], [ll - .15, "AttackUnarmed", 1.2, False], [ini + d - .2, "Run", 1.45]]))
    # 3 · el minero, a lo suyo, y dos lobos que se le sientan
    mx = 5.0
    vq = X(mx + 1.35, -.35); L.append(dict(tipo="papel_roto", u=vq[0], v=vq[1], radio=1.05, picos=7, semilla=6, mapa=ELW, tierra=SU + "elwynn/elwynndirtmud02.png", abomba=[[0, 0], [hora - .05, 0], [hora + .4, 1], [hora + .6, 0]], abre=[[0, 0], [hora + .4, 0], [hora + .8, 1], [f, 1]], t0=R(hora - .1), t1=f + 1, vuelve="el mismo hoyo de donde salen las vetas"))
    L.append(mod(NODO + "copper_miningnode_01.glb", *vq, ancho=1.55, nivel=0, giro=40, mancha=False, t0=R(hora + .3), dy=[[0, -1.4], [hora + .4, -1.4], [hora + .75, .12], [hora + .9, 0]], ancla="veta", vuelve="la veta de cobre del puesto"))
    L.append(mod(MINERO, 0, 0, alto=1.7, mancha=1.0, t0=R(hora - .62), ancla="minero", vuelve="el minero del puesto", camina=[[R(hora - .62), *X(mx + 1.85, .52)], *vuelta(X, (mx, -.1), (-1.85, -.62), (1, -.2), hora + .2, hora + .52), [f + 1, *X(mx + .03, -.106)]], anims=[[0, "Walk", 1.5], [hora + .5, "Attack1H", 1.15], [no + .25, "EmoteWave", 1, False]]))
    L.append(dict(tipo="en_mano", gltf=PICO, largo=1.05, t0=R(hora - .62)))
    for k in (0, 1): L.append(dict(tipo="moneda", u=X(4.25 + 1.12 * k, 1.55 + .12 * k)[0], v=X(0, 1.55 + .12 * k)[1], t0=R(mitad - .25 + .28 * k), radio=.5, ancla=f"dos{k + 1}", vuelve="las monedas son la cuenta del puesto"))
    for k, (de, q) in enumerate([((3.4, -4.9), (4.1, -2.45)), ((1.2, -4.9), (2.75, -1.05))]):
        t1 = pie - .55 + .3 * k; m = (mx, -.1); dx, dz = m[0] - q[0], m[1] - q[1]; q2 = (q[0] + dx * .003, q[1] + dz * .003)
        L.append(mod(LOBO, 0, 0, alto=(1.2, 1.3)[k], mancha=1.1, ancla=f"sentado{k + 1}", vuelve="la manada del mismo bosque", t0=R(mue - .35), camina=[[R(mue - .35), *X(*de)], *vuelta(X, q, (q[0] - de[0], q[1] - de[1]), (dx, dz), t1, t1 + .3, fin=f + .5)], anims=[[0, "Run", 1.1], [t1, "SitGroundDown", 1.4, False], [t1 + .8, "SitGround"]]))
    L.append(dict(tipo="arboles", semilla=5, alto=3.2, crecer=[-2, -1], modelos=ARBOL, puntos=[[*X(x, z), a, g] for x, z, a, g in [(-7.6, -3.4, 3.8, 10), (-5.2, -4.6, 3.5, 80), (-2.4, -5.0, 3.9, 200), (.6, -5.2, 3.4, 300), (6.4, -6.0, 3.7, 45), (9.6, -3.8, 3.6, 150), (10.4, .6, 3.3, 20), (-8.4, .4, 3.5, 260), (3.6, -6.2, 3.2, 90)]]))
    L.append(dict(tipo="arboles", semilla=9, alto=.5, crecer=[-2, -1], modelos=[mata("peacebloom01"), mata("silverleaf01")], puntos=[[*X(x, z), .55, g] for x, z, g in [(-3.4, 2.3, 10), (2.4, 2.6, 80), (8.0, 1.6, 200), (2.6, -1.9, 120), (-4.4, -1.8, 40)]]))
    L.append(pro(f, [[0, [44, 40, 24]], [f, [34, 30, 30]]], nubes=.22, viento=.07, niebla=dict(color="#cfd9a8", densidad=[[0, .008], [f, .005]], rayos=[[0, .45], [f, .3]]), color=dict(exposicion=1.04)))
    C = lambda t, x, z, dist, incl, giro, **k: dict(t=R(t), u=X(x, z)[0], v=X(x, z)[1], dist=dist, incl=incl, giro=giro, **k)
    cam = [C(0, -3.4, -.1, 11.5, 34, -14, sobre=.7), C(tm - .1, -.6, .1, 9.2, 29, -8, sobre=.8), C(uno + .1, -.6, .7, 8.2, 30, -2, sobre=.6), C(mitad - .6, 1.3, .5, 10.0, 30, 4, sobre=.6), C(mitad + .4, 2.6, .4, 10.8, 31, 9, sobre=.6), C(mue, .4, .1, 10.6, 30, 14, sobre=.7), C(pie - .2, 1.2, -.4, 12.4, 32, 8, sobre=.7), C(f, 1.9, -.5, 12.0, 30, 0, sobre=.8)]
    return toma(f, "«Y los lobos muerden, y las piedras no» → el mago corre en círculos con dos lobos detrás y a la derecha otros dos se le sientan a mirar al minero, que sigue picando → principio 7", "P13B · n.º 13 Cobre · frase p13_6", cam, L), \
        [[R(tm - .3), "hechizo de fuego y cae un lobo"], [R(carne - .1), "cae la carne"], [R(uno - .1), "cae UNA moneda"], [R(mitad - .25), "caen DOS junto al minero"], [R(mue - .1), "dos lobos muerden (gruñido, tela rota)"], [R(pie), "pico contra la piedra, tranquilo"]]


def p13c():
    """P13C «Los precios se fueron al suelo»: a la carreta le cae el doble de hierbas, y otra vez el doble, hasta que se desploma; el del cobre pasa con su piedra al hombro"""
    f, p = dura("P13C"), lambda a, n=1: pal("P13C", "p13_7", a, n)
    cob, hie, bli, dup, hi2, pla, pre, fue, sue = p("cobre"), p("hierbas"), p("blizzard"), p("duplico"), p("hierbas", 2), p("planta"), p("precios"), p("se fueron"), p("suelo")
    X = local(.8480, .7440); cae = R(sue - .22); K = 1.75 / 2.57
    MATAS = [mata(n) for n in ("peacebloom01", "silverleaf01", "snakeroot", "magebloom01")]
    L = [dict(tipo="mapa", textura=ELW, relieve=0, quema=.9, sat=1.0)]
    WF = W + "azeroth/westfall/passivedoodads/"
    tiem = [[0, 0], [dup + .3, 0], [dup + .45, 2.2], [dup + .7, -1.4], [dup + 1.0, 0], [pre - .2, 0]] + [[R(pre + .16 * i), (-1) ** i * (1.0 + .35 * i)] for i in range(1, 8)] + [[cae, 5]]
    L.append(mod(WF + "westfallwagon/westfallwagon01.glb", *X(0, 0), alto=1.75, giro=0, tumba=tiem, dy=[[0, 0], [hi2, 0], [pre, -.10], [cae, -.22]], mancha=False, ancla="carreta", t1=cae))
    L.append(mod(WF + "brokencart/brokencart.glb", *X(0, 0), alto=R(1.85 * K), giro=0, mancha=False, ancla="rota", t0=cae, hunde=.12))
    for i, (x, z, n) in enumerate([(-2.2, .9, 26), (0, 1.4, 30), (2.2, .8, 26)]): L.append(dict(tipo="polvo", u=X(x, z)[0], v=X(x, z)[1], t0=R(cae - .02), n=n, radio=.022, tam=1.1, color="#c2a878"))
    piso = 1.02 * K
    def pila(n, a, b, cerro, sem, sube): return dict(tipo="monton", gltfs=MATAS, n=n, u=X(-.05, 0)[0], v=X(0, 0)[1], radio=.80, largo=1.62, cerro=cerro, alto=.62, dy=R(piso + sube), t0=R(a), t1=R(b), semilla=sem, suelta=cae, riega=1.5, vuelve="la misma carga: se duplica")
    L += [pila(16, -1.4, -.6, .45, 8, 0), pila(16, dup - .05, dup + .55, .75, 21, .25), pila(32, hi2 - .05, pla + .2, 1.35, 33, .45), pila(64, pla + .5, fue + .1, 2.0, 47, .7)]
    # cada planta da el doble: junto a cada mata del camino brota su copia
    pl = [(-3.1, 1.9, 0), (-1.7, 2.35, 1), (3.2, -1.9, 2), (-3.6, -1.7, 3), (4.3, 3.0, 0)]
    for k in range(4):
        q = [(x, z) for x, z, m in pl if m == k]
        L.append(dict(tipo="arboles", semilla=k, alto=.8, crecer=[-2, -1], modelos=[MATAS[k]], puntos=[[*X(x, z), .85, 40 * k] for x, z in q], vuelve="las hierbas del camino"))
        L.append(dict(tipo="arboles", semilla=9 + k, alto=.8, crecer=[R(pla - .35 + .12 * k), R(pla + .05 + .12 * k)], modelos=[MATAS[k]], puntos=[[*X(x + .72, z + .12), .85, 40 * k + 90] for x, z in q], vuelve="su copia: el doble por planta"))
    # el del cobre, con su piedra al hombro
    ruta_ = [[0, *X(4.3, 2.0)], [hie - .1, *X(2.55, 1.75)], [pre + .1, *X(2.50, 1.72)], [cae - .1, *X(1.75, 2.35)], [cae + .55, *X(1.70, 2.38)], [f + .3, *X(-.2, 2.75)]]
    L.append(mod(MINERO, 0, 0, alto=1.7, mancha=1.0, ancla="minero", vuelve="el minero del puesto", camina=[[R(a), b, c] for a, b, c in ruta_], anims=[[0, "Walk", 1.0], [hie - .1, "Stand"], [bli, "EmoteTalkQuestion", 1, False], [hi2 + .4, "EmoteNo", 1, False], [pre + .1, "Walk", 1.0], [cae - .1, "StandWound", 1, False], [cae + .55, "Walk", 1.0]]))
    L.append(mod(NODO + "copper_miningnode_01.glb", 0, 0, ancho=.60, mancha=False, ancla="piedra", vuelve="la piedra de cobre del puesto", dy=1.20, camina=[[R(a), R(b + .0010, 5), R(c + .0012, 5)] for a, b, c in ruta_]))
    L.append(mod(GRANJERO, *X(-3.0, .55), alto=1.75, giro=[[0, 12], [cae, 12], [cae + .4, 20]], mancha=1.0, ancla="herbolario", anims=[[0, "EmoteTalk"], [dup, "EmoteCheer", 1, False], [hi2 + .3, "EmoteApplaud"], [pre, "EmoteTalkQuestion"], [cae, "EmoteCry"]]))
    L.append(dict(tipo="arboles", semilla=5, alto=3.2, crecer=[-2, -1], modelos=ARBOL, puntos=[[*X(x, z), a, g] for x, z, a, g in [(-7.0, -4.2, 3.7, 30), (-3.6, -5.4, 3.4, 110), (1.2, -5.8, 3.8, 220), (5.4, -4.6, 3.5, 310), (8.8, -2.4, 3.3, 65), (-9.0, -.6, 3.6, 170)]]))
    L.append(mod(W + "azeroth/westfall/passivedoodads/barrel/westfallbarrel01.glb", *X(-3.7, -.4), alto=.8, giro=30, mancha=.8))
    L.append(pro(f, [[0, [-30, 44, 30]], [f, [-40, 30, 28]]], nubes=.25, viento=.06, niebla=dict(color="#e2d6a8", densidad=[[0, .004], [cae, .006], [f, .012]], rayos=[[0, .3], [f, .5]]), color=dict(exposicion=1.05, luces="#fff0c8")))
    C = lambda t, x, z, dist, incl, giro, **k: dict(t=R(t), u=X(x, z)[0], v=X(x, z)[1], dist=dist, incl=incl, giro=giro, **k)
    cam = [C(0, 2.7, 1.4, 7.6, 28, 24, sobre=1.0), C(cob + .3, 2.5, 1.3, 7.2, 28, 21, sobre=1.0), C(hie + .3, .6, .5, 8.4, 30, 12, sobre=1.0), C(dup + .5, .1, .3, 8.8, 30, 2, sobre=1.4), C(pla + .2, -.2, .7, 10.4, 36, 8, sobre=1.4), C(pre + .4, .2, .3, 9.4, 33, 4, sobre=1.6), C(cae + .3, .0, .8, 9.8, 34, -3, sobre=.8), C(f, -.1, 1.1, 9.0, 34, -10, sobre=.6)]
    return toma(f, "«Los precios se fueron al suelo» → la carreta que recibía el doble de hierbas cada vez se desploma y las riega por el camino → principio 1", "P13C · n.º 13 Cobre · frase p13_7", cam, L), \
        [[R(dup), "cae el doble de hierbas y la carreta rechina"], [R(hi2), "otra vez el doble"], [R(pla), "junto a cada planta brota su copia"], [R(pre), "la carreta tiembla (madera que cruje)"], [cae, "se parte la carreta"]]


TOMAS = [("P13B", p13b), ("P13C", p13c)]
