# -*- coding: utf-8 -*-
"""Puesto 12 · mascotas que se compran y se revenden (Gavilán, 24-dic). Lo carga tomas.py (OTROS)."""
import math
import numpy as np
from tomas import V, W, CR, D, WX, SU, G_, dura, pal, pro, toma, mod, alfa, Senda
from t14 import R, curva
from t13 import local
YARLYN, CONEJO, DONNI, PAYSON, HALPA, PERRITO, CUCA, GOBLIN, NOVATO, ORCO, TIGRE, TIGREJ = [CR + f"o1_{n}.glb" for n in ("yarlyn", "conejo", "donni", "payson", "halpa", "perrito", "cucaracha", "goblin_subasta", "granjero", "orco_nv1", "tigre_joven", "tigre_joven")]
gato = lambda n: alfa(f"creatures/o1_gato_{n}.glb", piso=.01)          # los bigotes traen recorte: salían como placas blancas
CUCA = alfa("creatures/o1_cucaracha.glb")
CAJON = G_ + "human/passivedoodads/crates/crategrainempty.glb"
IF_ = "world/khazmodan/ironforge/passivedoodads/"


def cam_de(X): return lambda t, x, z, dist, incl, giro, **k: dict(t=R(t), u=X(x, z)[0], v=X(x, z)[1], dist=dist, incl=incl, giro=giro, **k)


def p12a():
    """P12A «Un conejo de las nieves»: los montones de nieve alrededor de Yarlyn se sacuden y eran conejos; luego 20 platas contra más de 60, con un conejo subiendo en la torre"""
    f, p = dura("P12A"), lambda *a: pal("P12A", *a)
    gra, dun, yar, ven, con, nie, caj, jue, vei, sub, forv, ses = p("p12_1", "semperambar"), p("p12_1", "dun morogh"), p("p12_1", "yarlyn"), p("p12_1", "vende"), p("p12_1", "conejo"), p("p12_1", "nieves"), p("p12_1", "cajon"), p("p12_2", "juego"), p("p12_2", "veinte"), p("p12_2", "subasta"), p("p12_2", "se vende"), p("p12_2", "sesenta")
    X = local(.6480, .5230); PELAJE = "#f4f8ff"; nevado = lambda *a, **k: {**mod(CONEJO, *a, **k), "tipo": "vuelo", "matiz": 0, "sat": .2, "valor": 1.18, "gamma": .82}      # el conejo del juego, con pelo de nieve
    L = [dict(tipo="mapa", textura=V + "mapas/dun_morogh_4k.jpg", relieve=0, quema=.8, sat=.95)]
    L.append(mod(YARLYN, 0, 0, camina=[[0, *X(-1.35, -.35)], [R(jue + .05), *X(-1.343, -.341)], [R(jue + .95), *X(-.35, -.95)], [R(jue + 1.15), *X(-.347, -.947)], [f, *X(-.340, -.938)]], alto=1.75, mancha=1.0, ancla="yarlyn", rumboSuave=.3, anims=[[0, "Stand"], [yar - .3, "EmoteWave", 1, False], [ven, "EmoteTalk"], [con - .1, "EmotePoint", 1, False], [nie + .2, "EmoteLaugh", 1, False], [caj + .6, "EmoteTalkExclamation"], [jue + .05, "Walk", 1.0], [jue + .95, "Stand"], [vei, "EmoteYes", 1, False], [sub, "EmoteTalkQuestion"], [ses - .4, "EmoteCheer", 1, False]]))
    caja = (.1, .35); L.append(mod(CAJON, *X(*caja), alto=.62, giro=18, mancha=1.1, ancla="cajon"))
    # los montones: [x, z, cuándo revienta, tamaño]
    M = [(1.35, .95, con, 1), (-2.55, .75, nie, .95), (2.35, -.35, nie + .16, 1.05), (.55, -1.35, nie + .30, .9), (-.65, 1.75, nie + .44, 1), (-2.6, -1.6, nie + .58, .9), (3.1, 1.2, forv - .2, 1), (1.7, -1.75, ses + .15, 1)]
    for i, (x, z, t, e) in enumerate(M):
        L.append(dict(tipo="monticulo", u=X(x, z)[0], v=X(x, z)[1], radio=R(.46 * e), alto=R(.52 * e), brota=R(t), tiembla=.55, semilla=3 + i, color=PELAJE, vuelve="los mismos montones de nieve"))
        if i in (0, 1): continue
        gi = (40 + i * 97) % 360 - 180
        L.append(nevado(*X(x, z), alto=R(.62 * e), giro=[[0, gi], [t + 1.2, gi], [t + 1.6, gi + 50], [f + 2, gi + 50]], mancha=.8, t0=R(t + .04), dy=[[t, -.1], [t + .16, .62], [t + .36, .06]] + [w for j in range(12) if (h0 := t + 1.5 + (1.3 + .2 * (i % 3)) * j) + .5 < f for w in ([h0, .06], [h0 + .2, .34], [h0 + .4, .06])] + [[f + 1, .06]], ancla=f"conejo{i + 1}", vuelve="los conejos de los montones", fase=i * .4,
                     anims=[[0, "Jump"], [t + .36, "Stand"]] + [w for j in range(12) if (h0 := t + 1.5 + (1.3 + .2 * (i % 3)) * j) + .5 < f for w in ([R(h0), "Jump", 1.2, False], [R(h0 + .4), "Stand"])]))
    # el primero salta al cajón; el segundo se sube a la torre
    def brinco(de, a, y0, y1, t0, dur, alto=1.0): return [[R(t0 + dur * k / 8), *X(de[0] + (a[0] - de[0]) * k / 8, de[1] + (a[1] - de[1]) * k / 8)] for k in range(9)], [[R(t0 + dur * k / 8), R(y0 + (y1 - y0) * k / 8 + alto * 4 * (k / 8) * (1 - k / 8))] for k in range(9)]
    x, z, t, _ = M[0]; ta = caj - .5; c1, y1 = brinco((x, z), caja, .05, .22, ta, .5)
    L.append(nevado(*X(*caja), alto=.66, mancha=False, t0=R(t + .04), ancla="conejo", vuelve="los conejos de los montones", camina=[[R(t), *X(x + .003, z + .001)]] + c1 + [[f + .2, *X(caja[0] - .004, caja[1] - .002)]], dy=[[t, -.1], [t + .16, .62], [t + .36, .06]] + y1 + [[f, .22]], anims=[[0, "Jump"], [t + .36, "Stand"], [ta, "Jump", 1, False], [ta + .5, "Stand"]]))
    # 20 platas y más de 60, a la misma escala
    RA = .33; h = RA * .2; A_, B_ = (1.75, .55), (2.95, .15); n20, n60 = [[vei - .85, 0], [vei + .25, 20], [f, 20]], [[forv - .15, 0], [ses + .1, 61], [ses + .3, 64], [f, 64]]
    for nom, q, c, n in (("veinte", A_, n20, 20), ("sesenta", B_, n60, 64)): L.append(dict(tipo="torre", plata=True, n=n, u=X(*q)[0], v=X(*q)[1], radio=RA, cuenta=[[R(a), b] for a, b in c], ancla=nom, vuelve="las dos torres se comparan: 20 y más de 60"))
    x, z, t, _ = M[1]; t2 = sub + .25; T0 = max(t2 - 1.5, t + .45); PA = min(.5, (forv - .85 - T0) / 3); mo = [(-2.55, .75), (-1.0, 1.3), (.6, 1.45), (2.0, 1.25)]; ca, dy = [[R(t), *X(x + .003, z + .001)]], [[t, -.1], [t + .16, .62], [t + .36, .05], [T0, .05]]
    for k in range(3): c1, y1 = brinco(mo[k], mo[k + 1], .05, .05, T0 + PA * k, PA, .45); ca += c1 if not k else c1[1:]; dy += y1[1:]
    sa = ses + .22; ca += [[R(sa - .02), *X(mo[3][0] + .012, mo[3][1] - .014)]]; c1, y1 = brinco((mo[3][0] + .013, mo[3][1] - .015), B_, .05, 64 * h, sa, .6, 1.9); ca += c1 + [[f + .2, *X(B_[0] + .003, B_[1] - .004)]]      # espera al pie de la torre y brinca a la cima con las últimas monedas (montado en ella flotaba, se hundía y las monedas lo atravesaban)
    for h0, a_ in ((forv + .35, .3), (forv + 1.55, .34), (forv + 2.35, .4)): dy += [[R(h0), .05], [R(h0 + .2), a_], [R(h0 + .4), .05]]
    dy += y1 + [[f, R(64 * h)]]
    L.append(nevado(*X(*B_), alto=.66, mancha=False, t0=R(t + .04), ancla="conejo2", rumboSuave=.3, vuelve="los conejos de los montones", camina=ca, dy=dy, anims=[[0, "Jump"], [t + .36, "Stand"], [T0, "Run", 1.0], [T0 + 3 * PA + .02, "Stand"]] + [w for h0 in (forv + .35, forv + 1.55, forv + 2.35) for w in ([R(h0), "Jump", 1.2, False], [R(h0 + .4), "Stand"])] + [[sa, "Jump", 1, False], [sa + .6, "Stand"]]))
    PIN = [alfa(IF_ + f"trees/{n}.glb") for n in ("ironforgesnowtree01", "wintertree01", "wintertree03")]
    L.append(dict(tipo="arboles", semilla=5, alto=3.4, crecer=[-2, -1], modelos=PIN, puntos=[[*X(x, z), a, g] for x, z, a, g in [(-5.2, -2.6, 4.2, 10), (-3.4, -4.4, 3.8, 80), (-.6, -4.9, 4.4, 200), (2.6, -4.8, 3.9, 300), (5.4, -3.6, 4.3, 45), (7.6, -1.2, 3.7, 150), (-7.0, .2, 3.9, 20), (4.4, -6.4, 4.0, 260)]]))
    L.append(dict(tipo="arboles", semilla=3, medida="mayor", alto=1, crecer=[-2, -1], modelos=[W + "khazmodan/ironforge/passivedoodads/fences/dunmoroghstonefence01.glb", W + "khazmodan/ironforge/passivedoodads/fences/dunmoroghstonefence02.glb"], puntos=[[*X(-3.6, -2.4), 2.6, 0], [*X(3.9, -2.5), 2.4, 10]]))
    L.append(pro(f, [[0, [-38, 42, 30]], [jue, [-30, 46, 34]], [f, [-20, 38, 34]]], nubes=[[0, .30], [f, .16]], viento=.04, niebla=dict(color="#dfe8f3", densidad=[[0, .014], [jue, .008], [f, .006]], rayo="#f4f8ff", rayos=.25), color=dict(exposicion=1.05, sombras="#cfdcf0", luces="#fff6e6", sat=1.0)))
    C = cam_de(X)
    cam = [C(0, -1.2, -1.6, 17, 44, -10), C(dun, -.8, -.8, 12.5, 38, -14, sobre=.4), C(yar + .1, -.75, -.3, 8.0, 30, -10, sobre=.8), C(con + .35, .25, .05, 7.4, 31, 0, sobre=.6), C(nie + .5, .0, -.2, 9.2, 35, 8, sobre=.3), C(caj + .2, .15, .3, 7.4, 31, 14, sobre=.5), C(jue, 1.3, .3, 8.0, 31, 14, sobre=.7),
           C(vei + .3, 3.2, .4, 8.2, 29, 6, sobre=1.0), C(sub + .5, 3.0, .5, 8.2, 28, -2, sobre=1.0), C(forv + .3, 3.7, .2, 9.0, 27, -8, sobre=1.5), C(ses + .3, 3.7, .0, 11.8, 27, -14, sobre=2.6), C(f, 3.6, .0, 11.6, 27, -17, sobre=2.7)]
    return toma(f, "«Vende un conejo de las nieves» → los montones de nieve alrededor de Yarlyn se sacuden y se ponen de pie: eran conejos → principio 6", "P12A · n.º 12 Mascotas · frases p12_1 y p12_2", cam, L), \
        [[R(con), "revienta el primer montón: era un conejo"], [R(nie), "revientan cinco más, uno tras otro"], [R(caj), "el conejo cae en el cajón"], [R(vei - .85), "20 platas se apilan (tintineo)"], [R(forv - .15), "la torre de más de 60 crece con el conejo encima"], [R(ses), "termina la torre"]]


def p12b():
    """P12B «Y no es la única»: tres sitios del mapamundi. En Elwynn algo camina bajo el papel y es un gato; de Entrañas se desbordan las cucarachas; en Cima del Trueno los perritos se asoman por turnos"""
    f, p = dura("P12B"), lambda a, n=1: pal("P12B", "p12_4", a, n)
    unica, elw, don, gat, ent, jer, cuc, cima, hal, per, prad = p("unica"), p("elwynn"), p("donni"), p("gatos"), p("entranas"), p("jeremiah"), p("cucarachas"), p("cima"), p("halpa"), p("perritos"), p("pradera")
    MU = V + "mapas/mundo_4k.jpg"; TI = SU + "elwynn/elwynndirtmud.png"
    XE, XU, XT = local(.7330, .6330), local(.7120, .2560), local(.2100, .5300)
    L = [dict(tipo="mapa", textura=MU, relieve=0, quema=.7, sat=1.0)]
    def hoyo(q, sale, radio, sem, n=7, **k): return dict(tipo="papel_roto", u=q[0], v=q[1], radio=radio, picos=n, semilla=sem, mapa=MU, tierra=TI, abomba=[[0, 0], [sale - .4, 0], [sale - .05, .8], [sale + .1, 0]], abre=[[0, 0], [sale - .06, 0], [sale + .3, 1], [f, 1]], t0=R(sale - .5), vuelve="el papel del mapa se rompe como en Elwynn", **k)
    # Elwynn: el bulto da la vuelta alrededor de Donni y sale por donde nadie mira
    L.append(mod(DONNI, *XE(-.5, -.7), alto=1.8, giro=-75, mancha=1.0, t1=R(ent + .25), ancla="donni", anims=[[0, "Stand"], [elw - .2, "EmoteTalkQuestion"], [don, "EmoteBow", 1, False], [gat - .1, "EmotePoint", 1, False], [gat + 1.1, "EmoteLaugh", 1, False]]))
    ru = [(-1.0, 3.0, -2.4), (.3, 1.7, .1), (unica + .4, .3, 1.35), (elw, -1.6, 1.2), (elw + .55, -2.3, .1), (don + .45, -1.0, 1.0), (gat - .15, .95, .85)]
    L.append(dict(tipo="bulto", mapa=MU, radio=1.35, alto=[[0, .62], [gat - .15, .62], [gat + .05, 0]], ruta=[[R(t), *XE(x, z)] for t, x, z in ru]))
    sal = XE(.95, .85); L.append(hoyo(sal, gat, .62, 4, ancla="hoyogato", t1=R(ent + .25)))
    for i, (n, ta, q, gi) in enumerate([("naranja", gat + .30, (1.75, 1.15), 0), ("siames", gat + .48, (.35, 1.6), 0), ("negro", gat + .66, (1.9, .2), 0)]):
        t1 = ta + .55; L.append(mod(gato(n), 0, 0, alto=.78, mancha=.9, t0=R(ta), t1=R(ent + .25), ancla=f"gato{i + 1}", vuelve="los gatos de Donni", camina=[[R(ta), *sal], [R(t1), *XE(*q)], [R(t1 + 9), *XE(q[0] + .01, q[1] + .03)]], dy=[[ta, -.5], [ta + .22, .35], [ta + .42, 0], [f, 0]], anims=[[0, "Run", 1.1], [t1, "SitGroundDown", 1.5, False], [t1 + .7, "SitGround"]]))
    # Entrañas: del agujero se desborda una alfombra de cucarachas
    L.append(mod(PAYSON, *XU(-.75, -.45), alto=1.8, giro=-70, mancha=1.0, t0=R(ent - .3), t1=R(cima + .05), ancla="payson", anims=[[0, "Stand"], [jer - .1, "EmoteBow", 1, False], [jer + .9, "EmoteTalk"], [cuc - .05, "EmotePoint", 1, False], [cuc + 1.0, "EmoteLaugh", 1, False]]))
    ho = XU(.75, .65); L.append(hoyo(ho, cuc - .1, .55, 9, n=6, t1=R(cima + .05)))
    r = np.random.default_rng(12)
    for i in range(11):
        a = i * 2.399 + r.uniform(-.1, .1); ta = cuc + .02 + i * .11; d = 2.0 + .16 * i; k = [(R(ta + 1.7 * s), .75 + math.cos(a + .5 * math.sin(3 * s + i)) * d * s, .65 + math.sin(a + .5 * math.sin(3 * s + i)) * d * s * .8) for s in np.linspace(0, 1, 7)]
        L.append(mod(CUCA, 0, 0, alto=R(r.uniform(.10, .14)), mancha=False, dy=.03, t0=R(ta), t1=R(cima + .05), vuelve="la misma plaga", fase=i * .2, camina=[[t, *XU(x, z)] for t, x, z in k], anims=[[0, "Walk", 2.2]], **(dict(ancla="cucaracha") if i == 3 else {})))
    # Cima del Trueno: cuatro hoyitos y los perritos por turnos
    L.append(mod(HALPA, *XT(-1.15, -.55), alto=2.1, giro=-62, mancha=1.1, t0=R(cima + .35), ancla="halpa", anims=[[0, "Stand"], [hal, "EmoteWave", 1, False], [per - .1, "EmotePoint", 1, False], [prad + .1, "EmoteLaugh", 1, False]]))
    for i, (x, z) in enumerate([(.45, .75), (1.55, .1), (1.75, 1.35), (.4, -.75)]):
        t0 = per - .1 + .17 * i; q = XT(x, z); L.append(hoyo(q, t0, .34, 20 + i, n=5)); y = [[t0, -.75]]; t = t0 + .08
        for j in range(5): y += [[t, -.75], [t + .13, .12], [t + .62, .12], [t + .75, -.75]]; t += (.95, 1.15, .85, 1.05)[(i + j) % 4]
        L.append(mod(PERRITO, *q, alto=.62, giro=-90 + 22 * (i - 1.5), mancha=False, dy=[[R(a), b] for a, b in y], t0=R(t0), ancla=f"perrito{i + 1}", vuelve="los perritos se asoman por turnos", anims=[[0, "Stand"]], fase=i * .5))
    L.append(pro(f, [[0, [-34, 40, 28]], [ent, [30, 40, 30]], [cima, [34, 34, 24]], [f, [40, 36, 30]]], nubes=.12, viento=.05, niebla=dict(color="#d9c39a", densidad=.003), color=dict(exposicion=1.05)))
    CE, CU, CT = cam_de(XE), cam_de(XU), cam_de(XT)
    cam = [CE(0, .4, .6, 11.5, 38, 10, sobre=.5), CE(elw, -.4, .5, 8.8, 31, 4, sobre=.7), CE(gat - .1, .3, .5, 7.8, 30, -4, sobre=.7), CE(ent - .1, .5, .4, 8.4, 31, -8, sobre=.6), CU(jer - .1, -.1, .2, 8.0, 26, -20, sobre=.8), CU(cuc + .3, .4, .5, 7.8, 28, -14, sobre=.5), CU(cima - .35, .4, .6, 9.8, 38, -2, sobre=.4),
           dict(t=R(cima + .45), u=.46, v=.40, dist=30, incl=50, giro=6), CT(hal + .1, -.1, .2, 9.0, 32, 10, sobre=.8), CT(per + .6, .45, .25, 7.4, 31, 4, sobre=.6), CT(f, .5, .3, 7.0, 32, -6, sobre=.55)]
    return toma(f, "«Donni Anthania vende gatos» → un bulto camina debajo del papel del mapa y al rasgarlo resulta ser un gato; en Entrañas se desbordan las cucarachas y en Cima del Trueno los perritos se asoman por turnos → principio 6", "P12B · n.º 12 Mascotas · frase p12_4", cam, L), \
        [[.1, "algo camina bajo el papel (papel que cruje)"], [R(gat), "se rasga y sale el gato (maullido)"], [R(cuc - .1), "se desborda la plaga (patitas)"], [R(per - .1), "se asoman los perritos (chillidos cortos)"]]


def p12c():
    """P12C «Se queda el quince por ciento»: de una hilera de 20 monedas, tres brincan al bolsillo del goblin; y al novato, en la selva, lo miran unos ojos"""
    f, p = dura("P12C"), lambda a, n=1: pal("P12C", "p12_6", a, n)
    man, otra, neu, bah, pag, casa, que, qui, cam_, exc, tig = p("mandarlas"), p("otra"), p("neutral"), p("bahia"), p("se pagan"), p("esa casa"), p("se queda"), p("quince"), p("el camino"), p("excursion"), p("tigres")
    TU = V + "mapas/tuercespina_4k.jpg"; X = local(.3000, .7230)
    L = [dict(tipo="mapa", textura=TU, relieve=0, quema=.8, sat=1.0)]
    JAULA = W + "azeroth/stranglethorn/activedoodads/cages/cage01.glb"; Ba, Ta = (-2.3, .35), (2.3, .35)
    # el mostrador: dos cajones y un tablón de por medio; Alianza a la izquierda, Horda a la derecha
    for k, x in enumerate((-1.28, 0, 1.28)): L.append(mod(G_ + "human/passivedoodads/crates/replacecrate01.glb", *X(x, .55), alto=.70, giro=(93, 87, 95)[k], mancha=1.2, vuelve="el mostrador", **(dict(ancla="mostrador") if k == 1 else {})))
    TOPE = .70
    L.append(mod(GOBLIN, *X(0, -.45), alto=1.75, giro=-90, mancha=1.0, ancla="goblin", anims=[[0, "EmoteTalk"], [neu, "EmoteBow", 1, False], [pag, "EmoteTalkExclamation"], [que - .1, "EmotePoint", 1, False], [qui + .3, "EmoteLaugh", 1, False]]))
    L.append(mod(NOVATO, 0, 0, alto=1.75, mancha=1.0, ancla="novato", rumboSuave=.3, camina=[[0, *X(-2.45, .45)], [cam_ - 1.2, *X(-2.44, .447)], [cam_ - .4, *X(-1.6, -1.6)], [cam_ + .2, *X(.05, -3.3)], [cam_ + .75, *X(.16, -4.2)], [exc + .2, *X(.65, -6.0)], [tig + .1, *X(1.05, -6.9)], [f + .2, *X(2.1, -8.4)]],
                 anims=[[0, "EmoteTalkQuestion"], [otra + .2, "EmoteWave", 1, False], [bah, "EmoteTalk"], [qui, "EmoteTalkQuestion"], [cam_ - 1.2, "Run", 1.0], [cam_ + .2, "Walk", 1.1], [tig + .1, "Run", 1.35]]))
    L.append(mod(ORCO, *X(2.45, .45), alto=1.9, giro=165, mancha=1.05, t1=R(cam_ + .6), ancla="orco", anims=[[0, "Stand"], [otra + .4, "EmoteCheer", 1, False], [bah - .2, "EmoteYes", 1, False], [pag + .3, "EmoteTalk"]]))
    # la jaula con el gato cruza el mostrador de un bando al otro
    ya = [[0, TOPE], [man, TOPE], [man + .28, TOPE + .5], [man + .55, TOPE], [otra + .05, TOPE], [otra + .3, TOPE + .45], [otra + .55, TOPE], [f, TOPE]]; ca = [[0, -1.13], [man, -1.12], [man + .55, -.02], [otra + .05, 0], [otra + .55, 1.12], [f, 1.121]]
    L.append(mod(JAULA, 0, 0, alto=.94, centrar=True, mancha=False, dy=ya, camina=[[R(t), *X(x, .52)] for t, x in ca], t1=R(cam_ + .6), ancla="jaula"))
    L.append(mod(gato("rex"), 0, 0, alto=.40, mancha=False, dy=[[a, b + .10] for a, b in ya], camina=[[R(t), *X(x + .10, .52)] for t, x in ca], t1=R(cam_ + .6), ancla="gato", vuelve="la mascota que se revende", anims=[[0, "Stand"]]))
    # 20 monedas; tres (15 %) se van con el goblin
    RA = .26; h = RA * .2; Q, GO = (-.62, .62), (.34, .42)
    L.append(dict(tipo="torre", n=20, u=X(*Q)[0], v=X(*Q)[1], dy=TOPE, radio=RA, cuenta=[[R(pag - .1), 0], [R(casa - .3), 20], *[w for k in range(3) for w in ([round(que + .15 + .17 * k - .002, 3), 20 - k], [round(que + .15 + .17 * k, 3), 19 - k])], [f, 17]], ancla="paga", vuelve="la paga: 20 monedas, y tres se van"))
    for k in range(3):
        t0 = que + .15 + .17 * k; a, b = (Q[0], Q[1], TOPE + (19 - k) * h), (GO[0], GO[1], TOPE + k * h)
        L.append(dict(tipo="vuelo_moneda", de=[*X(a[0], a[1]), a[2]], a=[*X(b[0], b[1]), b[2]], t0=R(t0), dur=.42, alto=.9, radio=RA, t1=R(cam_ + .6), vuelve="las tres del goblin", **(dict(ancla="comision") if k == 0 else {})))
    # la selva: hojas a los lados del camino, y entre ellas, ojos
    DE = "world/azeroth/stranglethorn/passivedoodads/detail/"
    HOJ = [alfa(DE + f"{n}.glb") for n in ("stranglethornfern01", "stranglethornfern04", "stranglethornplant02", "stranglethornplant04")]; ALTO = [alfa(DE + f"{n}.glb") for n in ("strangleplant07", "strangleplant09")]
    r = np.random.default_rng(7); C_ = curva([(.2987, .7230), (.3050, .7215), (.3072, .7100), (.3052, .6900), (.3015, .6730), (.3012, .6600), (.3035, .6430), (.3070, .6300), (.3200, .6020), (.3320, .5800)]); pu = []
    for i in range(60): s = 3.2 + i / 59 * (C_.largo - 3.2); l = (1.65 + r.uniform(0, 1.7)) * (1 if i % 2 else -1); pu.append([*C_.pt(s, l), R(r.uniform(1.0, 1.9)), int(r.uniform(0, 360))])
    L.append(dict(tipo="arboles", semilla=5, alto=1.4, crecer=[-2, -1], modelos=HOJ, puntos=pu[::1]))
    L.append(dict(tipo="arboles", semilla=6, alto=2.6, crecer=[-2, -1], modelos=ALTO, puntos=[[*C_.pt(3.4 + 1.05 * i, (2.4 + .5 * (i % 3)) * (1 if i % 2 else -1)), R(2.4 + .3 * (i % 3)), 70 * i % 360] for i in range(12)]))
    pas = [[R(cam_ + .3), *X(.16, -4.2)], [exc + .2, *X(.65, -6.0)], [f, *X(2.1, -8.4)]]
    pares = [(-1.0, -6.3, .75, exc - .1), (2.75, -7.0, .9, exc + .2), (-.35, -8.0, .65, exc + .45), (2.5, -5.5, .7, exc + .6), (1.0, -9.3, .8, tig - .05), (-1.7, -7.2, 1.0, tig + .1)]
    L.append(dict(tipo="ojos_selva", pares=[[*X(x, z), y, R(t)] for x, z, y, t in pares], mira=pas, tam=.30))
    L.append(mod(TIGRE, 0, 0, alto=1.3, mancha=1.2, t0=R(tig - .1), ancla="tigre", rumboSuave=.3, camina=[[R(tig - .1), *X(-1.9, -4.7)], [R(tig + .45), *X(-.2, -5.0)], [f + .2, *X(1.3, -6.7)]], anims=[[0, "Run", 1.0]]))
    L.append(pro(f, [[0, [-36, 44, 30]], [cam_ - .6, [-34, 40, 28]], [exc, [-40, 16, 24]], [f, [-42, 12, 22]]], nubes=.2, viento=.08, niebla=dict(color="#b9c48a", densidad=[[0, .004], [cam_ - .5, .005], [exc, .020], [f, .026]], rayos=[[0, .2], [exc, .6]]), color=dict(exposicion=1.03)))
    C = cam_de(X)
    cam = [C(0, -.6, .5, 8.0, 31, 14, sobre=.8), C(otra + .4, .5, .4, 7.4, 30, 6, sobre=.8), C(neu + .3, 0, .2, 7.0, 28, 0, sobre=1.0), C(bah + .3, 0, -.5, 10.5, 37, -6, sobre=.7), C(pag + .5, -.3, .4, 6.6, 29, -8, sobre=.9), C(qui + .2, .1, .2, 5.6, 28, 2, sobre=1.0), C(qui + .75, .1, -.1, 6.4, 30, 5, sobre=.9),
           C(cam_ + .3, .3, -4.4, 8.6, 33, 4, sobre=.7), C(exc, .5, -6.0, 7.4, 28, -4, sobre=.8), C(tig + .1, .8, -6.4, 7.2, 27, -10, sobre=.8), C(f, 1.2, -7.2, 7.8, 28, -14, sobre=.8)]
    return toma(f, "«El camino a nivel bajo es una excursión con tigres» → entre las hojas de la selva se abren unos ojos, y luego otros, y luego el tigre → principio 7", "P12C · n.º 12 Mascotas · frase p12_6", cam, L), \
        [[R(man), "la jaula pasa al goblin"], [R(otra + .05), "y del goblin a la Horda"], [R(pag - .1), "caen 20 monedas"], [R(que + .15), "tres se van con el goblin (tintineo, risita)"], [R(exc - .1), "se abren los primeros ojos (silencio de selva)"], [R(tig - .1), "sale el tigre (rugido)"]]


TOMAS = [("P12A", p12a), ("P12B", p12b), ("P12C", p12c)]
