# -*- coding: utf-8 -*-
"""Puesto 10 · el pez deviado de los oasis de Los Baldíos (Gavilán, 24-dic). Lo carga tomas.py (OTROS)."""
import math
import numpy as np
from tomas import V, W, CR, D, WX, SU, G_, dura, pal, pro, toma, mod, alfa
from t14 import R
from t13 import local
from t12 import cam_de
from t11 import salto
BAL = V + "mapas/baldios_4k.jpg"; BA = "world/kalimdor/barrens/passivedoodads/trees/barrenstree"
KODO, ZHEV, RLAM, ECTO, DRUI, PESCA, RAPT = [CR + f"o1_{n}.glb" for n in ("kodo", "zhevra", "raptor_lamentos", "ecto_lamentos", "druida_colmillo", "tauren_pesca", "raptor_baldios")]
PEZ = CR + "o1_pez_torcido.glb"
SECOS, VERDES = [alfa(BA + f"{n}.glb") for n in ("02", "05", "08")], [alfa(BA + f"green0{n}.glb") for n in (1, 2, 3)]
TIFA = alfa("world/kalimdor/durotar/passivedoodads/bushes/durotar_cattails01.glb")
CHAR, VERDE, ESTA, CUEVA = (.4500, .2294), (.4680, .3930), (.5560, .4233), (.4625, .3570)
LILA = dict(matiz=0, sat=1.15, valor=1.15, gamma=.92)


def orilla(q, radio, t, n, alto, sem, gl=(TIFA,), libre=None):
    """juncos (o árboles) alrededor de una poza, que crecen cuando cae el agua; `libre` = (desde, hasta) en grados que se dejan sin nada"""
    r = np.random.default_rng(sem); pu = []
    for i in range(n):
        g = i * 360 / n + r.uniform(-9, 9)
        if libre and libre[0] <= g % 360 <= libre[1]: continue
        a = math.radians(g); d = radio * r.uniform(1.14, 1.34); pu.append([R(q[0] + math.cos(a) * d / 100, 5), R(q[1] + math.sin(a) * d / D, 5), R(alto * r.uniform(.75, 1.2)), int(r.uniform(0, 360))])
    return dict(tipo="arboles", semilla=sem, alto=alto, crecer=[R(t), R(t + .9)], modelos=list(gl), puntos=pu, vuelve="la orilla de cada oasis")


def p10a():
    """P10A «Tres oasis»: tres gotas cuelgan sobre la tierra seca y caen una por una con su nombre; en Aguaverde salta un pez torcido y de las cuevas baja la mancha que lo hizo"""
    f, p, q_ = dura("P10A"), lambda a, n=1: pal("P10A", "p10_1", a, n), lambda a, n=1: pal("P10A", "p10_2", a, n)
    seca, kal, tres, oas, c1, c2, c3 = p("mas seca"), p("kalimdor"), p("tres"), p("oasis"), p("las charcas"), p("oasis aguaverde"), p("oasis estancado")
    agu, nada, pez, deb, exi, corr, pes, llen, mons, cue, lam = q_("aguas"), q_("nada"), q_("un pez"), q_("deberia"), q_("existir"), q_("lo corrompio"), q_("pesadilla"), q_("lleno"), q_("monstruos"), q_("las cuevas"), q_("lamentos")
    XC, XV, XE, XU = local(*CHAR), local(*VERDE), local(*ESTA), local(*CUEVA); L = [dict(tipo="mapa", textura=BAL, relieve=0, quema=.8, sat=.98)]
    k = dict(cuelga=R(tres - .1), vuelve="las tres gotas son los tres oasis"); RV = 2.15; gv = c2 + .75
    g1, g3 = c1 + .55, c3 + .75
    L.append(dict(tipo="poza", u=CHAR[0], v=CHAR[1], radio=1.35, hondo=.8, gota=R(g1), abre=[[R(g1), 0], [R(g1 + .55), 1.06], [R(g1 + .8), 1]], ancla="charcas", t1=R(agu + 1.2), **k))
    splash = R(exi + .12)
    L.append(dict(tipo="poza", u=VERDE[0], v=VERDE[1], radio=RV, hondo=1.0, gota=R(gv), abre=[[R(gv), 0], [R(gv + .6), 1.06], [R(gv + .9), 1]], turbia=[[0, 0], [R(pes - .1), 0], [R(llen + .3), 1], [f, 1]], color="#3f9f86", ondas=[[R(deb - .15), *XV(-1.0, .55)], [splash, *XV(1.0, .5), 1.3]], ancla="aguaverde", **k))
    es = dict(tipo="poza", u=ESTA[0], v=ESTA[1], radio=1.45, hondo=.8, gota=R(g3), abre=[[R(g3), 0], [R(g3 + .55), 1.06], [R(g3 + .8), 1]], color="#4d8f7a", ancla="estancado", **k)
    L += [{**es, "ancla": "estancado0", "t0": R(tres - .15), "t1": R(c1 - .1)}, {**es, "t0": R(c3 - .3), "t1": R(agu + .35)}]          # solo mientras la cámara la ve
    L += [orilla(CHAR, 1.35, g1 + .3, 16, .75, 3), orilla(VERDE, RV, gv + .3, 22, .85, 4, libre=(35, 145)), orilla(ESTA, 1.45, g3 + .3, 16, .75, 5)]
    for q, d, t, s in ((CHAR, 2.6, g1, 6), (VERDE, 3.7, gv, 7), (ESTA, 2.7, g3, 8)): L.append(dict(tipo="arboles", semilla=s, alto=2.6, crecer=[R(t + .45), R(t + 1.3)], modelos=VERDES, puntos=[[R(q[0] + math.cos(a) * d / 100, 5), R(q[1] + math.sin(a) * d / D, 5), al, int(a * 70)] for a, al in ((3.5, 2.6), (4.3, 3.0), (5.9, 2.5))], vuelve="la orilla de cada oasis"))
    # antes del agua: un kodo que camina y una cebra que rasca el suelo seco
    L.append(mod(KODO, 0, 0, alto=2.2, mancha=1.6, ancla="kodo", t1=R(c1 + .9), camina=[[0, *XC(6.8, 5.0)], [c1 + 1.0, *XC(2.9, 3.6)]], anims=[[0, "Walk", 1.0]]))
    L.append(dict(tipo="arboles", semilla=2, alto=3.2, crecer=[-2, -1], modelos=SECOS, puntos=[[.500, .262, 3.4, 20], [.424, .300, 3.2, 120], [.520, .365, 3.3, 200], [.590, .350, 3.1, 300], [.432, .425, 3.3, 60], [.515, .455, 3.0, 150], [.600, .470, 3.4, 10], [.405, .220, 3.1, 90]]))
    # el pez: da la vuelta bajo el agua y salta torcido
    an = lambda t: -2.6 + 1.25 * (t - agu); cir = [[R(t), *XV(1.15 * math.cos(an(t)), .72 * math.sin(an(t)))] for t in np.arange(agu - .3, deb - .3, .12)]
    u0, v0 = cir[-1][1:]; de = ((u0 - VERDE[0]) * 100, (v0 - VERDE[1]) * D); a, y = salto(de, (1.0, .5), deb - .15, exi + .15 - deb + .15, 1.65, -.3, -.3)
    des = [[R(t), *XV(1.0 * math.cos(b), .55 * math.sin(b))] for t in np.arange(exi + .45, f + .2, .15) for b in [.4 + 1.7 * (t - exi)]]
    pz = dict(tipo="vuelo", gltf=PEZ, u=VERDE[0], v=VERDE[1], ancho=1.25, alto=.4, mancha=False, vuelve="el pez de los oasis", **LILA)
    L.append({**pz, "ancla": "pez", "t0": R(agu - .3), "t1": R(exi + .15), "camina": cir + [[R(t), *XV(x, z)] for t, x, z in a], "dy": [[0, -.34], [R(deb - .2), -.34]] + y, "tumba": [[0, 0], [R(deb - .15), 38], [R(exi + .1), -48]]})
    L.append({**pz, "t0": R(exi + .3), "camina": des, "dy": -.30})
    L.append(dict(tipo="polvo", u=XV(1.0, .5)[0], v=XV(1.0, .5)[1], t0=splash, n=26, radio=.004, tam=.5, color="#bfe6df"))
    # la pesadilla: de la boca de las cuevas a la poza, y luego alrededor
    va = [CUEVA, XU(-.35, .55), XU(.25, 1.0), XV(-.1, -RV * 1.0)]
    L.append(dict(tipo="venas", ruta=[list(q) for q in va], ancho=.34, ramas=8, largoRama=.8, hasta=[[0, 0], [R(corr - .1), 0], [R(pes + .1), 1], [f, 1]], ancla="venas"))
    for i, (x, z) in enumerate([(-3.4, .5), (3.3, .1), (-2.0, 2.0)]): L.append(dict(tipo="venas", ruta=[list(CUEVA), list(XU(x * .45, z * .3 + .25)), list(XU(x, z))], ancho=.24, ramas=7, largoRama=.7, semilla=20 + i, hasta=[[0, 0], [R(llen - .3 + .15 * i), 0], [R(mons + .5 + .15 * i), 1], [f, 1]], vuelve="la mancha sale de las cuevas"))
    for i, (gl, x, z, al, gi, an_) in enumerate([(RLAM, -1.7, .55, 1.35, -60, "EmoteRoar"), (alfa("creatures/o1_ecto_lamentos.glb", solo="slimeskin"), 1.45, .45, 1.15, -100, "AttackUnarmed"), (DRUI, .15, -.35, 1.75, -88, "EmoteRoar"), (alfa("creatures/o1_ecto_lamentos.glb", solo="slimeskin"), -.75, 1.35, .95, -80, "AttackUnarmed"), (RLAM, 2.9, .95, 1.3, -125, "AttackUnarmed")]):
        t = llen + .05 + .22 * i; L.append(mod(gl, *XU(x, z), alto=al, giro=gi, mancha=.9, t0=R(t), entra="sube", ancla=f"monstruo{i + 1}", vuelve="los monstruos de las cuevas", fase=i * .3, anims=[[0, "Stand"], [cue - .3 + .25 * i, an_, 1, False], [lam + .55 + .1 * i, "Stand"]]))
        L.append(dict(tipo="polvo", u=XU(x, z)[0], v=XU(x, z)[1], t0=R(t), n=16, radio=.005, tam=.6, color="#6b4a86"))
    L.append(dict(tipo="luz", xyz=[(CUEVA[0] - .5) * 100, 1.2, (CUEVA[1] - .5) * D + .6], color="#a45cff", dist=8, intensidad=[[0, 0], [R(corr - .2), 0], [R(corr + .4), 5], [R(llen), 7], [f, 7]]))
    L.append(pro(f, [[0, [-30, 52, 30]], [pes, [-34, 40, 30]], [f, [-42, 24, 30]]], nubes=[[0, .05], [corr, .10], [mons, .34]], viento=.05, niebla=dict(color="#f0c877", densidad=[[0, .007], [c1, .004], [corr, .004], [f, .008]]), color=dict(exposicion=1.04)))
    C, CV, CE, CU = cam_de(XC), cam_de(XV), cam_de(XE), cam_de(XU)
    cam = [dict(t=0, u=.478, v=.300, dist=17, incl=40, giro=-8, sobre=.6), dict(t=R(kal), u=.476, v=.315, dist=21, incl=43, giro=-4, sobre=.8), dict(t=R(oas + .3), u=.500, v=.352, dist=28, incl=46, giro=0, sobre=.6), C(c1 + .35, .3, .3, 12.5, 38, -10, sobre=1.0), C(g1 + .75, .2, .2, 9.4, 35, -6, sobre=.5),
           CV(c2 + .55, .1, .2, 12.5, 39, 4, sobre=1.0), CV(gv + .7, .1, .1, 10.0, 36, 8, sobre=.5), CE(c3 + .5, -.2, .2, 12.0, 38, -6, sobre=1.0), CE(g3 + .6, -.2, .1, 9.8, 36, -8, sobre=.5), CV(nada, .2, .3, 8.4, 40, -4, sobre=.1), CV(deb - .2, .1, .3, 7.0, 34, -10, sobre=.4), CV(exi + .4, .2, .2, 7.4, 34, -6, sobre=.4),
           CV(corr + .2, -.1, -1.0, 9.0, 37, 4, sobre=.3), CU(llen, .1, .9, 9.6, 37, 6, sobre=.6), CU(cue, .2, .5, 8.6, 33, -4, sobre=.9), CU(f, .2, .5, 8.0, 32, -12, sobre=.9)]
    return toma(f, "«Hay tres oasis» → tres gotas cuelgan sobre la tierra más seca de Kalimdor y cada nombre deja caer la suya; de las cuevas baja la mancha que tuerce al pez → principio 5", "P10A · n.º 10 Pez deviado · frases p10_1 y p10_2", cam, L), \
        [[R(tres - .1), "aparecen tres gotas colgadas"], [R(g1), "cae la primera: Las Charcas"], [R(gv), "cae la segunda: Aguaverde"], [R(g3), "cae la tercera: Estancado"], [R(deb - .15), "el pez salta del agua"], [splash, "chapuzón"], [R(corr - .1), "la mancha baja de las cuevas (zumbido grave)"], [R(llen + .05), "salen los monstruos (gruñidos)"]]


def p10c():
    """P10C «Mira hacia atrás»: la cámara solo ve el agua; en el reflejo, detrás del pescador, se asoma un raptor. Al subir, ya son tres"""
    f, p = dura("P10C"), lambda a, n=1: pal("P10C", "p10_9", a, n)
    nadie, mira, atr, vez, cua, bal, viv, rap = p("casi nadie"), p("mira"), p("atras"), p("de vez"), p("en cuando"), p("los baldios"), p("viven"), p("los raptores")
    X = local(*ESTA); L = [dict(tipo="mapa", textura=BAL, relieve=0, quema=.8, sat=.98)]; RP = 2.0
    huye = R(rap + .25)
    L.append(dict(tipo="poza", u=ESTA[0], v=ESTA[1], radio=RP, hondo=.9, espejo=True, color="#4d8f7a", ondas=[[.15, *X(-.25, .35), .5], [R(nadie + .1), *X(-.25, .35), .5], [R(cua + .3), *X(-.25, .35), .45]], ancla="agua", vuelve="el mismo Oasis Estancado"))
    L += [orilla(ESTA, RP, -3, 20, .8, 5, libre=(225, 315)), dict(tipo="arboles", semilla=8, alto=2.8, crecer=[-2, -1], modelos=VERDES, puntos=[[*X(-4.4, -2.6), 3.0, 20], [*X(5.2, -2.2), 2.8, 90], [*X(-3.4, 3.4), 2.7, 200], [*X(.8, -6.4), 3.1, 10]], vuelve="los mismos árboles del oasis")]
    pi = (-.25, -2.35)
    L.append(mod(PESCA, 0, 0, alto=2.05, mancha=1.1, ancla="pescador", rumboSuave=.3, camina=[[0, *X(*pi)], [huye, *X(pi[0], pi[1] + .002)], [f + .5, *X(pi[0] + 3.4, pi[1] + .8)]], giro=-90, anims=[[0, "FishingLoop"], [vez, "Stand"], [rap - .15, "EmoteStunNoSheathe", 1, False], [huye, "Run", 1.3]]))
    L[-1].pop("giro")
    L[-1]["camina"][0] = [0, *X(pi[0], pi[1] - .002)]                                 # mira al agua (y a cámara)
    L.append(dict(tipo="en_mano", gltf=CR + "o1_cana_pescar.glb", largo=2.2, ve=[[0, 1], [huye - .1, 1], [huye, 0]]))
    L.append(mod(WX + "world/goober/g_fishingbobber.glb", *X(-.25, .35), alto=.30, dy=[[0, -.10], [nadie, -.10], [nadie + .1, -.2], [nadie + .3, -.09], [cua, -.10], [cua + .3, -.17], [cua + .5, -.10]], mancha=False, ancla="corcho"))
    # el raptor: pasito a pasito por detrás
    rp = mod(RAPT, 0, 0, alto=2.25, mancha=1.3, ancla="raptor", rumboSuave=.3, camina=[[0, *X(2.6, -6.8)], [mira + .1, *X(1.05, -4.7)], [cua + .2, *X(.62, -3.95)], [rap - .1, *X(.60, -3.90)], [rap + .3, *X(.58, -3.6)], [f + .5, *X(1.6, -2.9)]], anims=[[0, "Walk", .7], [mira + .1, "Walk", .45], [cua + .2, "Stand"], [rap - .1, "EmoteRoar", 1, False], [huye + .35, "Run", 1.0]])
    L += [{**rp, "t1": R(cua + .1), "decorado": True, "ancla": "reflejo"}, {**rp, "t0": R(cua + .1)}]              # decorado: hasta «en cuando» está fuera de cuadro A PROPÓSITO, solo lo ve el agua
    for i, (x, z, t, gi) in enumerate([(-2.9, -4.1, viv - .35, -58), (3.1, -4.3, viv + .05, -118)]):
        L.append(mod(alfa(BA + "green02.glb"), *X(x + (1.15 if x > 0 else -1.0), z - 1.1), alto=1.7, giro=40 * i, mancha=.8, decorado=True, vuelve="los mismos árboles del oasis")); L.append(mod(RAPT, 0, 0, alto=2.0, mancha=1.1, t0=R(viv - .9), ancla=f"raptor{i + 2}", vuelve="los demás raptores", fase=.6 * i, camina=[[R(viv - .9), *X(6.6 if x > 0 else -6.4, z + .9)], [R(t), *X(x * 1.16, z + .35)], [f + .5, *X(x * .95, z + .1)]], anims=[[0, "Walk", .9], [t + .1, "Stand"], [rap + .15 * i, "EmoteRoar", 1, False]]))
    L.append(pro(f, [[0, [40, 18, -14]], [f, [42, 15, -10]]], nubes=.10, viento=.03, niebla=dict(color="#f2b26b", densidad=.006, rayos=[[0, .35], [f, .45]]), color=dict(exposicion=1.06, luces="#ffd8a0")))
    C = cam_de(X)
    cam = [C(0, .0, .30, 5.6, 34, 2, sobre=-.5), C(nadie + .2, .05, .28, 5.3, 33, 0, sobre=-.5), C(atr, .15, .20, 5.0, 32, -2, sobre=-.45), C(vez + .1, .15, .10, 5.2, 32, -3, sobre=-.35), C(cua + .45, .2, -2.3, 8.4, 29, -6, sobre=.9), C(viv + .2, .1, -2.9, 10.4, 30, 2, sobre=.9), C(rap, .2, -2.9, 9.4, 28, 8, sobre=1.0), C(f, .7, -2.7, 9.2, 28, 11, sobre=1.0)]
    return toma(f, "«Mira hacia atrás de vez en cuando» → solo se ve el agua: en el reflejo, detrás del pescador, se asoma el raptor antes de que la cámara suba → principio 7", "P10C · n.º 10 Pez deviado · frase p10_9", cam, L), \
        [[.1, "agua quieta, corcho"], [R(mira), "una ramita que cruje"], [R(cua + .2), "respiración de raptor"], [R(rap - .1), "rugido"], [huye, "el tauren sale corriendo"]]


TOMAS = [("P10A", p10a), ("P10C", p10c)]
