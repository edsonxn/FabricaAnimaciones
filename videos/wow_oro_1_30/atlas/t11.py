# -*- coding: utf-8 -*-
"""Puesto 11 · los coyotes de los Páramos de Poniente (Gavilán, 24-dic). Lo carga tomas.py (OTROS)."""
import math
import numpy as np
from tomas import V, W, CR, D, WX, SU, G_, dura, pal, pro, toma, mod, alfa
from t14 import R, curva, CARNE, a_la_vista
from t13 import local
from t12 import cam_de
PON = V + "mapas/poniente_4k.jpg"; WE = W + "azeroth/westfall/passivedoodads/"
COY, LIDER, MAGO, ENANO, MILI, GRANJ = [CR + f"o1_{n}.glb" for n in ("coyote", "coyote_lider", "mago_humano", "minero_humano", "milicia", "granjero")]
ARB = [alfa(f"world/azeroth/westfall/passivedoodads/trees/westfalltree0{i}.glb") for i in (1, 2, 3)]
PIEL = WX + "world/generic/orc/passivedoodads/rugs/furrug01.glb"


def salto(de, a, t0, dur, alto, y0=.05, y1=.05, n=8):
    """arco de (x, z) a (x, z): devuelve [t, x, z] y claves de altura"""
    k = [i / n for i in range(n + 1)]
    return [[t0 + dur * s, de[0] + (a[0] - de[0]) * s, de[1] + (a[1] - de[1]) * s] for s in k], [[R(t0 + dur * s), R(y0 + (y1 - y0) * s + alto * 4 * s * (1 - s))] for s in k]


def pieza(X, i, de, a, t0, ancho=.75, **k):
    c, y = salto(de, a, t0, .42, 1.15, .5, .06); kw = dict(vuelve="lo que sueltan los coyotes"); kw.update(k)
    return mod(CARNE[i % 2], 0, 0, ancho=ancho, alto=.3, mancha=.7, t0=R(t0), camina=[[R(t), *X(x, z)] for t, x, z in c] + [[R(t0 + 30), *X(a[0] + .001, a[1])]], dy=y, **kw)


def p11a():
    """P11A «Están por todo el norte»: en el trigo solo se ven surcos, como aletas; de cada uno brinca un coyote, los viajeros lo tumban sin frenar y la carne se queda en el camino"""
    f, p = dura("P11A"), lambda a, n=1: pal("P11A", "p11_1", a, n)
    nor, jus, ent, elw, todo, mat, cam_, otra, casi, mira, suel = p("norte"), p("justo"), p("entrar"), p("elwynn"), p("todo el mundo"), p("los mata"), p("de camino"), p("otra cosa"), p("casi nadie"), p("mira"), p("sueltan")
    X = local(.583, .240); CAM = _cam11a(X, f, nor, ent, elw, todo, mat, cam_, casi, mira, suel); L = [dict(tipo="mapa", textura=PON, relieve=0, quema=.8, sat=1.0)]
    S = curva([(.652, .158), (.632, .168), (.6255, .1745), (.612, .188), (.592, .205), (.579, .233), (.577, .275), (.580, .305), (.583, .340), (.585, .380)])
    cerca = lambda x, z: min(range(int(S.largo * 10)), key=lambda i: math.hypot((S.pt(i / 10)[0] - X(x, z)[0]) * 100, (S.pt(i / 10)[1] - X(x, z)[1]) * D)) / 10
    # los tres coyotes del trigo: salen al paso donde el viajero va a estar
    sA, sB, sC = cerca(1.3, -2.5), cerca(-.45, .0), cerca(-.4, 3.3)
    pos = lambda s, l=0: tuple(((q := S.pt(s, l))[0] * 100 - X(0, 0)[0] * 100, (q[1] - X(0, 0)[1]) * D))
    golpes = [(mat + .1, sA, 1), (mat + .32, sB, 1), (mat + .78, sC, 1)]           # cuándo, dónde, de qué lado sale
    # cuatro trigales, entre los caminos pintados: oeste, norte (junto al puente), suroeste (la Finca) y sureste
    CAMPOS = [[(-1.7, -1.7), (-1.45, 1.0), (-4, 1.4), (-7.8, 2.0), (-8.4, -1.6), (-4.5, -2.8)], [(-2.7, -2.3), (-.3, -2.7), (1.4, -3.9), (2.4, -5.4), (-2.6, -5.6)], [(-1.45, 3.1), (-1.0, 5.2), (-1.2, 7.4), (-7.4, 7.6), (-7.8, 4.3), (-4, 3.4)], [(.85, 1.5), (.75, 3.4), (.95, 6.6), (6.8, 7.0), (7.4, 2.0), (3.6, 1.7)]]
    
    # aletas: rutas que serpentean dentro de cada campo
    def aleta(x0, z0, x1, z1, t0, t1, a=.55, w=2.1): return [[R(t), *X(x0 + (x1 - x0) * s + a * math.sin(w * t + x0) * .5, z0 + (z1 - z0) * s + a * math.cos(w * t + z0))] for t in np.arange(t0, t1 + .01, .2) for s in [(t - t0) / (t1 - t0)]]
    RU = [[aleta(-7.0, 1.0, -2.0, .2, 0, golpes[1][0] - .1), aleta(-7.4, -1.0, -2.6, -.9, 0, 4.4), aleta(-2.8, .5, -7.0, -.4, .2, 4.6)], [aleta(-2.0, -4.8, 1.0, -3.7, .6, golpes[0][0] - .1), aleta(-.1, -3.35, -2.3, -2.9, 0, 5.0)], [aleta(-6.8, 6.4, -1.7, 3.8, 0, golpes[2][0] - .15), aleta(-2.2, 6.6, -6.4, 4.6, 0, 5.2)], [aleta(6.4, 5.2, 1.6, 2.6, 0, 4.8), aleta(1.8, 5.8, 5.6, 2.8, 4.6, 9.4)]]
    for k, (q, ru) in enumerate(zip(CAMPOS, RU)): L.append(dict(tipo="trigal", poligono=[list(X(*a)) for a in q], n=(2300, 1100, 2400, 2700)[k], alto=.78, semilla=5 + k, pasan=ru, radio=.62, viento=.11, vuelve="los trigales del norte de Poniente"))
    rutas = [w for ru in RU for w in ru]
    # lo que hace la aleta: un coyote del que casi solo se ven orejas y lomo
    for i, ru in enumerate(rutas):
        k = {0: 1, 3: 0, 5: 2}.get(i); c = mod(COY, 0, 0, alto=.92, mancha=False, camina=ru, t0=ru[0][0], t1=ru[-1][0], anims=[[0, "Run", .95]], fase=i * .4, vuelve="los coyotes del trigo", **(dict(ancla="coyote") if i == 0 else {})); L += a_la_vista(c, CAM, corto=.6)
        if k is None: continue
        t, s, l = golpes[k]; a = pos(s, .85 * l); u0, v0 = ru[-1][1:]; b = ((u0 - X(0, 0)[0]) * 100, (v0 - X(0, 0)[1]) * D); cc, yy = salto(b, a, ru[-1][0], t + .12 - ru[-1][0] + .25, .8, 0, 0); fin = cc[-1][0]
        L.append(mod(COY, 0, 0, alto=.98, mancha=.9, t0=ru[-1][0], camina=[[R(q), *X(x, z)] for q, x, z in cc] + [[f + 1, *X(a[0] + .004, a[1] + .003)]], dy=yy, anims=[[0, "Jump"], [fin - .12, "Death", 1.25, False]], ancla=f"caido{k + 1}", vuelve="los coyotes del trigo"))
        L.append(pieza(X, k, a, pos(s + .85, .42 * l), fin + .15, ancho=.82, ancla=f"carne{k + 1}")); L.append(dict(tipo="polvo", u=X(*a)[0], v=X(*a)[1], t0=R(fin), n=22, radio=.006, tam=.7, color="#c9a561")); L.append(dict(tipo="dardo", de=[*X(a[0] * .55 + b[0] * .45, a[1] * .55 + b[1] * .45), 1.0], a=[*X(a[0] * .7 + b[0] * .3, a[1] * .7 + b[1] * .3), .95], t0=R(t + .02), dur=.08, radio=.13, color="#fff0c0", vuelve="el chispazo del golpe"))
    # los viajeros: pasan por el camino uno detrás de otro; pegan sin frenar
    vel = 4.1; ENT = ent - .55
    def viaja(gl, s_en, t_en, l, alto, gol, **k):
        ts = np.arange(max(0, t_en - s_en / vel), f + .3, .2); an = [[0, "Run", 1.05]]
        for g in gol: an += [[R(g - .2), "Attack1H", 1.5, False], [R(g + .38), "Run", 1.05]]
        return mod(gl, 0, 0, alto=alto, mancha=1.0, t0=R(ts[0]), camina=[[R(t), *S.pt(s_en + (t - t_en) * vel, l)] for t in ts if s_en + (t - t_en) * vel < S.largo - .2], anims=an, **k)
    for q in (viaja(MILI, sA - .5, golpes[0][0], -.15, 1.75, [golpes[0][0]], ancla="viajero1"), viaja(ENANO, sB - .45, golpes[1][0], -.15, 1.35, [golpes[1][0]], ancla="viajero2", vuelve="el enano de siempre, ahora de paso"), viaja(MAGO, sC - .5, golpes[2][0], -.15, 1.75, [golpes[2][0]], ancla="viajero3")): q["t1"] = f + 1; L += a_la_vista(q, CAM)
    for j, (gl, al, t_, l) in enumerate([(GRANJ, 1.75, casi - .3, -.45), (MILI, 1.75, mira + .1, -.35)]): q = viaja(gl, sC, t_, l, al, [], fase=.3 * j, vuelve="siguen pasando viajeros"); q["t1"] = f + 1; L += a_la_vista(q, CAM)
    L.append(dict(tipo="arboles", semilla=5, alto=3.6, crecer=[-2, -1], modelos=ARB, puntos=[[*X(x, z), a, g] for x, z, a, g in [(-3.0, -5.6, 3.6, 10), (7.6, -4.0, 3.8, 90), (-9.0, .6, 3.5, 200), (8.6, 2.2, 3.4, 300), (2.0, -7.6, 3.9, 40)]]))
    L.append(dict(tipo="arboles", semilla=3, medida="mayor", alto=1, crecer=[-2, -1], modelos=[WE + "westfallfence/westfallfence.glb"], puntos=[[*X(x, z), 1.9, g] for x, z, g in [(1.25, 2.2, 88), (1.20, 4.3, 92), (-2.0, 2.95, 10)]]))
    L.append(mod(WE + "scarecrow/westfallscarecrow.glb", *X(-3.4, .2), alto=2.2, giro=-70, mancha=1.0, t1=R(ent + .3))); L.append(mod(alfa("world/azeroth/westfall/buildings/windmill/westfallwindmill.glb"), *X(-4.6, -6.6), alto=6.5, giro=-50, mancha=2.0, t1=R(ent + .2)))
    L.append(pro(f, [[0, [-54, 20, 26]], [f, [-58, 13, 22]]], nubes=.12, viento=.10, niebla=dict(color="#f0b871", densidad=[[0, .006], [f, .010]], rayos=[[0, .35], [f, .55]]), color=dict(exposicion=1.04, luces="#ffdca6")))
    return toma(f, "«Están por todo el norte» → en el trigo solo se ven surcos que avanzan como aletas; de cada uno brinca un coyote, y los viajeros pasan de largo sobre la carne → principio 1", "P11A · n.º 11 Coyotes · frase p11_1", CAM, L), \
        [[.1, "trigo que se abre (siseo), siete surcos"], *[[R(t), "salta un coyote del trigo y cae de un golpe"] for t, _, _ in golpes], [R(casi - .3), "pasos de largo sobre la carne"]]


def _cam11a(X, f, nor, ent, elw, todo, mat, cam_, casi, mira, suel):
    C = cam_de(X)
    return [C(0, -1.4, .9, 12.5, 40, -12, sobre=.3), C(nor + .2, -2.0, 1.0, 9.8, 35, -8, sobre=.3), C(ent - .2, 1.4, -1.6, 9.8, 38, 0, sobre=.4), C(elw + .5, 2.0, -2.2, 8.8, 38, 4, sobre=.6), C(mat - .1, .7, -1.4, 7.8, 34, 4, sobre=.7), C(cam_ + .3, -.5, 1.2, 8.0, 32, -4, sobre=.6), C(casi, -.6, 2.9, 6.2, 31, -10, sobre=.5), C(suel, -.6, 3.5, 5.0, 30, -14, sobre=.35), C(f, -.6, 3.6, 4.8, 30, -16, sobre=.35)]


def p11b():
    """P11B «Los Coyotes líderes»: el líder aúlla y el aullido dobla el trigo en ondas; dos le contestan. Cae él y suelta un montón; los otros, uno por cabeza. Y el cuero se apila aparte"""
    f, p, q_ = dura("P11B"), lambda a, n=1: pal("P11B", "p11_4", a, n), lambda a, n=1: pal("P11B", "p11_5", a, n)
    pri, coy, lid, que, mas, dej, dem, mata_, paso, des, cue, apa, es_ = p("ve primero"), p("coyotes"), p("lideres"), p("que son"), p("mas carne"), p("dejan"), p("a los demas"), p("matalos"), p("de paso"), q_("desuello"), q_("el cuero"), q_("aparte"), q_("es de los")
    X = local(.4700, .4250); L = [dict(tipo="mapa", textura=PON, relieve=0, quema=.8, sat=.95)]
    T0 = [(-3.4, -1.7), (-1.2, -2.3), (3.0, -2.1), (6.8, -1.6), (8.4, 1.0), (7.0, -6.4), (0, -7.4), (-7.2, -6.0), (-7.6, -.6)]
    aul = lid - .15; res = [(que - .15, (-4.6, -4.2)), (que + .25, (5.6, -4.4))]
    L.append(dict(tipo="trigal", poligono=[list(X(*a)) for a in T0], n=5200, alto=.80, semilla=9, claros=[[*X(-4.6, -4.2), .9], [*X(5.6, -4.4), .9]], ondas=[[R(aul), *X(1.6, -1.6), 5.5, 10, 1.0]] + [[R(t), *X(*q), 5.0, 7, .8] for t, q in res], viento=.07, vuelve="los trigales de Poniente, ahora de noche"))
    ml, lz = (-1.75, .65), (1.55, -.75)                                                 # el mago y el líder
    ca = R(mas - .30); C1, C2 = (.35, 1.1), (.7, -.1)                                  # cuándo cae el líder; dónde
    t1, t2, t3 = R(ca - .28), R(mata_ - .45), R(paso - .30)                            # los tres hechizos
    L.append(mod(MAGO, 0, 0, alto=1.8, mancha=1.0, ancla="mago", rumboSuave=.3, camina=[[0, *X(ml[0] - .5, ml[1])], [pri, *X(*ml)], [t2 + .15, *X(ml[0] + .004, ml[1] + .001)], [t2 + .45, *X(ml[0] + .006, ml[1] + .010)], [des - 1.25, *X(ml[0] + .008, ml[1] + .018)], [des - .35, *X(-.62, -.62)], [des - .1, *X(-.612, -.613)], [f + 1, *X(-.604, -.606)]],
                 anims=[[0, "Walk", .8], [pri, "ReadySpellDirected"], [t1 - .5, "MagSpellCastBothFront", 1.1, False], *([[t1 + .5, "ReadySpellDirected"]] if t1 + .8 < t2 - .4 else []), [t2 - .4, "MagSpellCastBothFront", 1.3, False], [t3 - .35, "MagSpellCastBothFront", 1.3, False], [des - 1.25, "Walk", 1.2], [des - .3, "KneelStart", 1, False], [des + .35, "KneelLoop"], [apa + .75, "KneelEnd", 1, False], [es_ + .3, "EmoteFlex", 1, False]]))
    # el líder: sale del trigo, aúlla y embiste
    L.append(mod(LIDER, 0, 0, alto=1.38, mancha=1.2, ancla="lider", t0=R(coy - .75), camina=[[R(coy - .75), *X(2.6, -2.5)], [lid - .5, *X(*lz)], [que + .15, *X(lz[0] - .004, lz[1] + .002)], [ca - .12, *X(.55, .35)], [f + 1, *X(.548, .351)]],
                 tumba=[[0, 0], [lid - .45, 0], [aul, -26], [aul + .75, -24], [aul + 1.0, 0], [f, 0]], anims=[[0, "Walk", 1.1], [lid - .5, "CreatureSpecial", 1, False], [que + .15, "Run", 1.2], [ca - .05, "Death", 1.2, False]]))
    for i, (t, q) in enumerate(res): L += [mod(WE + f"rocks/westfallboulder0{i + 1}.glb", *X(*q), ancho=(1.75, 2.6)[i], giro=40 + 90 * i, estiraY=(.62, .75)[i], mancha=1.4) | dict(tipo="vuelo", matiz=.0, sat=.35, valor=.55, gamma=1.0), mod(LIDER, *X(*q), alto=1.15, dy=[[0, (.74, .79)[i]], [R(dem - .1), (.74, .79)[i]], [R(dem + .35), -1.3]], giro=(-35, -150)[i], mancha=False, ancla=f"contesta{i + 1}", vuelve="los otros líderes contestan", tumba=[[0, 0], [t - .3, 0], [t, -26], [t + .8, -24], [t + 1.1, 0], [f, 0]], anims=[[0, "Stand"], [t - .3, "CreatureSpecial", 1, False], [t + 1.1, "Stand"]], t1=R(dem + .5))]
    L += [dict(tipo="dardo", de=[*X(-1.3, .6), 1.2], a=[*X(.6, .3), .7], t0=t1, dur=.26, radio=.30, color="#ffb050", vuelve="el hechizo del que farmea"), dict(tipo="polvo", u=X(.55, .35)[0], v=X(.55, .35)[1], t0=R(ca + .2), n=30, radio=.008, tam=.8, color="#c9a561")]
    # el botín del líder: cinco piezas; el de los demás, una cada uno
    for i, (x, z) in enumerate([(1.35, 1.05), (1.75, .55), (1.05, 1.35), (1.65, 1.25), (1.30, .70)]): L.append(pieza(X, i, (.55, .35), (x, z), mas + .02 + .12 * i, ancho=.80, ancla=f"carne{i + 1}"))
    for i, (t, d0, d1) in enumerate([(t2, (3.4, 2.2), (1.7, 2.05)), (t3, (-2.6, 3.4), (-.75, 2.5))]):
        L.append(mod(COY, 0, 0, alto=.92, mancha=.9, t0=R(dem - .25 + .5 * i), ancla=f"chico{i + 1}", camina=[[R(dem - .25 + .5 * i), *X(*d0)], [R(t + .2), *X(*d1)], [f + 1, *X(d1[0] + (d1[0] - d0[0]) * .001, d1[1] + (d1[1] - d0[1]) * .001)]], anims=[[0, "Run", 1.1], [t + .2, "Death", 1.3, False]], vuelve="los demás coyotes"))
        L += [dict(tipo="dardo", de=[*X(*((-1.25, .85), (-1.55, 1.15))[i]), 1.15], a=[*X(*d1), .5], t0=t, dur=.22, radio=.20, color="#ffb050", vuelve="el hechizo del que farmea"), pieza(X, i, d1, (d1[0] + .55, d1[1] - .25), t + .45, ancho=.72, ancla=f"suelta{i + 1}")]
    # desuello: la piel se despega y se dobla en su propia pila
    for i, (t, d) in enumerate([(cue - .15, (.55, .35)), (apa - .05, (1.7, 2.05)), (apa + .35, (-.75, 2.5))]):
        c, y = salto(d, (-2.05, 1.95), t, .5, .75, .35, .05 + .13 * i); L.append(mod(PIEL, 0, 0, ancho=1.25, alto=.2, mancha=.9 if not i else False, t0=R(t), camina=[[R(a), *X(x, z)] for a, x, z in c] + [[f + 1, *X(-2.051, 1.95)]], dy=y, ancla=f"cuero{i + 1}", vuelve="los cueros se apilan aparte"))
    L.append(dict(tipo="arboles", semilla=5, alto=3.6, crecer=[-2, -1], modelos=ARB, puntos=[[*X(x, z), a, g] for x, z, a, g in [(-8.6, -3.4, 3.8, 10), (9.4, -3.0, 3.6, 90), (-1.6, -9.0, 4.0, 200), (4.0, -8.6, 3.7, 300)]]))
    L.append(dict(tipo="luz", xyz=[(X(0, 0)[0] - .5) * 100 - 2.6, 1.6, (X(0, 0)[1] - .5) * D + .4], color="#ff8a30", dist=5, intensidad=[[0, .5], [f, .7]])); L.append(mod(alfa("world/azeroth/elwynn/passivedoodads/campfire/elwynncampfire.glb"), *X(-2.9, -.2), ancho=1.0, mancha=1.1)); L.append(dict(tipo="fuego", puntos=[[*X(-2.9, -.2), .7, .3]], humo=False, luz=.10, haloEncima=True))
    L.append(pro(f, [[0, [36, 34, 26]], [f, [40, 38, 28]]], nubes=.25, viento=.06, niebla=dict(color="#7d8fb8", densidad=[[0, .006], [f, .005]], rayos=.2, rayo="#c8d6ff"), color=dict(exposicion=.92, sombras="#a9bdea", luces="#e9ecff", sat=.96)))
    C = cam_de(X)
    cam = [C(0, -.6, .2, 9.4, 32, -12, sobre=.8), C(coy, 1.0, -.6, 8.0, 30, 2, sobre=.8), C(aul + .3, 1.2, -.9, 7.2, 29, 6, sobre=.9), C(que + .45, .9, -1.8, 12.5, 32, 2, sobre=.8), C(max(ca - .1, que + .8), .2, .3, 7.4, 29, -6, sobre=.7), C(dej, 1.0, .8, 6.0, 31, -10, sobre=.4), C(dem + .4, .5, 1.3, 8.4, 34, -4, sobre=.5), C(paso + .2, .3, 1.6, 7.8, 34, 4, sobre=.4), C(des, .1, 1.1, 6.6, 31, 8, sobre=.5), C(apa + .2, -.8, 1.5, 6.6, 33, 4, sobre=.4), C(es_ + .5, -.5, 1.4, 7.2, 33, -2, sobre=.6), C(f, -.4, 1.3, 7.6, 33, -6, sobre=.6)]
    return toma(f, "«Ve primero por los Coyotes líderes» → el líder aúlla y el aullido dobla el trigo en ondas; en las rocas del fondo contestan otros dos → principio 6", "P11B · n.º 11 Coyotes · frases p11_4 y p11_5", cam, L), \
        [[R(aul), "aullido largo; el trigo se dobla"], [R(res[0][0]), "contesta el primero"], [R(res[1][0]), "contesta el segundo"], [t1, "hechizo al líder"], [R(mas + .02), "caen cinco piezas de carne"], [t2, "hechizo, cae el segundo"], [t3, "hechizo, cae el tercero"], [R(cue - .15), "cuchillo y cuero (rasgado)"], [R(apa - .05), "los cueros caen en su pila"]]


def p11d():
    """P11D «De una en una, o por montones de veinte»: el cocinero cacha una pieza con la mano, luego otra; con el montón de veinte desaparece y tiene que asomarse a brincos"""
    f, p = dura("P11D"), lambda a, n=1: pal("P11D", "p11_6", a, n)
    pid, sub, coc, ven, cua, una, una2, mon, vei = p("la piden"), p("subir"), p("cocina"), p("se vende"), p("cualquier"), p("una"), p("en una"), p("montones"), p("veinte")
    una2 = pal("P11D", "p11_6", "una en una") + .42; X = local(.5480, .5550); L = [dict(tipo="mapa", textura=PON, relieve=0, quema=.8, sat=1.0)]
    MESA = WE + "westfalltable/westfalltable.glb"; tope = .83; me = (.15, .45)
    L.append(mod(MESA, *X(*me), ancho=2.2, giro=0, mancha=1.4, ancla="mesa"))
    brincos = [mon + .75, mon + 1.23]
    dy = [[0, 0], [mon + .7, 0]] + [w for b in brincos if b + .47 < f for w in ([R(b), 0], [R(b + .22), .5], [R(b + .46), 0])] + [[f + 1, 0]]
    L.append(mod(GRANJ, *X(.15, -1.12), alto=1.72, giro=-90, dy=dy, mancha=1.0, ancla="cocinero", anims=[[0, "EmoteTalkSubdued"], [pid - .1, "EmoteTalkQuestion", 1, False], [coc + .1, "EmoteYes", 1, False], [ven, "EmoteTalk"], [una - .35, "EmoteUseStanding", 1, False], [una2 + .3, "EmoteApplaud"], [mon + .15, "Cower"], [mon + .75, "Jump"], [vei + 1.0, "Stand"]]))
    # la olla que sube de nivel: cada pieza que entra le saca una llamarada
    ol = (2.75, -.55); L += [mod(alfa("world/azeroth/elwynn/passivedoodads/campfire/elwynncampfire.glb"), *X(*ol), ancho=1.3, mancha=1.3), dict(tipo="fuego", puntos=[[*X(*ol), .7, .3]], luz=.08, humo=False, haloEncima=True), mod("/videos/wow_oro_1_30/atlas/modelos/o1_caldero_guiso.glb", *X(*ol), dy=.35, ancho=1.15, mancha=False, ancla="olla"), dict(tipo="haz_nivel", u=X(*ol)[0], v=X(*ol)[1], radio=.55, sube=[[sub - .1, 0], [coc, 1.7], [coc + .5, 2.0]], op=[[sub - .1, 1], [coc + .6, 1], [ven, 0]]),
          dict(tipo="luz", xyz=[(X(*ol)[0] - .5) * 100, 1.7, (X(*ol)[1] - .5) * D + .6], color="#ff8a30", dist=7, intensidad=[[0, .3], [coc, .9], [ven, .35], [f, .35]])]
    c, y = salto((-1.4, 1.3), ol, pid - .15, sub - pid + .1, 1.7, .9, .75); L.append(mod(CARNE[0], 0, 0, ancho=.75, alto=.3, mancha=False, t0=R(pid - .15), t1=R(sub), camina=[[R(a), *X(b, d)] for a, b, d in c], dy=y, vuelve="la carne de los coyotes"))
    # el que vende: avienta una, otra, y luego empuja el montón
    L.append(mod(MAGO, *X(-1.85, 1.15), alto=1.78, giro=[[0, 22], [f, 30]], mancha=1.0, ancla="vendedor", anims=[[0, "Stand"], [pid - .45, "EmoteWave", 1.2, False], [coc + .3, "EmoteTalk"], [cua, "EmoteTalkQuestion"], [una - .55, "EmoteWave", 1.2, False], [una2 - .35, "EmoteWave", 1.2, False], [mon - .3, "EmotePoint", 1, False], [vei + .1, "EmoteLaugh", 1, False]]))
    for i, t in enumerate((una - .25, una2 - .1)): c, y = salto((-1.4, 1.3), (-.55 + .75 * i, .30), t, .42, 1.2, .9, tope); L.append(mod(CARNE[i], 0, 0, ancho=.78, alto=.3, mancha=.5, t0=R(t), camina=[[R(a), *X(b, d)] for a, b, d in c] + [[f + 1, *X(-.549 + .75 * i, .30)]], dy=y, ancla=f"pieza{i + 1}", vuelve="la carne de los coyotes"))
    L.append(dict(tipo="monton", gltfs=CARNE, n=20, u=X(.15, .42)[0], v=X(.15, .42)[1], radio=.80, cerro=.78, alto=.86, dy=tope, t0=R(mon - .05), t1=R(vei + .15), ancla="monton", vuelve="el montón de veinte"))
    L += [mod(alfa("world/azeroth/westfall/buildings/shed/westfallshed.glb"), *X(-.9, -5.2), ancho=5.2, giro=-90, mancha=2.4), mod(WE + "barrel/westfallbarrel01.glb", *X(-2.0, -.9), alto=.95, giro=30, mancha=.8), mod(WE + "crate/westfallcrate.glb", *X(-2.9, -1.6), ancho=1.0, giro=14, mancha=1.0), mod(WE + "haywagon/westfallhaywagon.glb", *X(5.7, -3.2), ancho=3.6, giro=62, mancha=2.0)]
    L.append(dict(tipo="arboles", semilla=5, alto=3.4, crecer=[-2, -1], modelos=ARB, puntos=[[*X(x, z), a, g] for x, z, a, g in [(-5.6, -3.4, 3.6, 10), (3.6, -6.0, 3.8, 90), (8.0, -5.0, 3.5, 200)]]))
    L.append(pro(f, [[0, [44, 30, 34]], [f, [48, 34, 34]]], nubes=.10, viento=.04, niebla=dict(color="#f3cf95", densidad=.005), color=dict(exposicion=1.04, luces="#ffe2b4")))
    C = cam_de(X)
    cam = [C(0, .2, .1, 8.4, 31, 12, sobre=.9), C(pid + .1, .4, .1, 7.6, 30, 8, sobre=.9), C(coc, 1.1, .0, 7.0, 30, 0, sobre=1.0), C(cua, .0, .2, 6.8, 29, -6, sobre=1.0), C(una2, -.35, .3, 6.2, 28, -10, sobre=1.1), C(mon + .4, .1, .3, 6.6, 28, -2, sobre=1.3), C(vei + .3, .1, .3, 7.0, 28, 6, sobre=1.4), C(f, .1, .3, 7.2, 28, 9, sobre=1.4)]
    return toma(f, "«De una en una, o por montones de veinte» → el cocinero cacha una pieza y luego otra; le cae el montón de veinte, desaparece detrás y se asoma a brincos → principio 7", "P11D · n.º 11 Coyotes · frase p11_6", cam, L), \
        [[R(pid - .15), "la carne vuela a la olla"], [R(sub), "chapuzón y campanada de habilidad"], [R(una - .25), "una pieza en la mesa"], [R(una2 - .1), "otra pieza"], [R(mon - .05), "cae el montón de veinte (golpes blandos seguidos)"], [R(brincos[0]), "el cocinero se asoma a brincos"]]


TOMAS = [("P11A", p11a), ("P11B", p11b), ("P11D", p11d)]
