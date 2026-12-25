# -*- coding: utf-8 -*-
"""Puesto 9 · los sobres (suministros perdidos) (Gavilán, 24-dic). Lo carga tomas.py (OTROS). Texturas: hojas_t9.py"""
import math
import numpy as np
from tomas import V, W, CR, D, WX, G_, dura, pal, pro, toma, mod, alfa
from t14 import R
from t13 import local
from t12 import cam_de
from t11 import salto
KAL, LIBRO = V + "mapas/kalimdor_4k.jpg", V + "mapas/libro_dos_zonas.jpg"
TROL, ORCO, TAUR, GOBL, MILI, KODO, CENT, JABA, ARPI, MAKR = [CR + f"o1_{n}.glb" for n in ("trol_nv1", "orco_nv1", "tauren_nv1", "goblin_subasta", "milicia", "kodo", "centauro", "jabaespin", "arpia", "makrura")]
ESPADA = CR + "o1_espada_plana.glb"; YUNQUE = W + "azeroth/elwynn/passivedoodads/anvil/anvil.glb"
CAJA, ROLLO = G_ + "human/passivedoodads/crates/crategrainopen.glb", G_ + "human/passivedoodads/scrolls/scrolla02.glb"


def vuelo_de(X, de, a, t0, dur, alto, y0, y1, fin):
    c, y = salto(de, a, t0, dur, alto, y0, y1); return dict(camina=[[R(t), *X(x, z)] for t, x, z in c] + [[R(fin), *X(a[0] + .0005, a[1])]], dy=y)


def p9a():
    """P9A «El pedido que nunca llegó»: cuatro enemigos caen y sueltan sobres; el grande se abre y deja un hueco con forma de espada; el que la pidió llora, el artesano duerme, y tú llenas el hueco"""
    f, p, q = dura("P9A"), lambda a, n=1: pal("P9A", "p9_1", a, n), lambda a, n=1: pal("P9A", "p9_2", a, n)
    ene, todo, mapa, abre, den, ped, alg, lug, mun, enc, art, nun, lle = p("enemigos"), p("por todo"), p("el mapa"), p("lo abres"), p("dentro"), p("un pedido"), p("alguien"), p("algun lugar"), p("mundo"), p("encargo"), p("artesano"), p("nunca"), p("llego")
    tu, fab, com, sub, lle2 = q("tu"), q("fabricas"), q("lo compras"), q("subasta"), q("se lo llevas")
    O = (.530, .640); X = local(*O); L = [dict(tipo="mapa", textura=KAL, relieve=0, quema=.8, sat=1.0)]
    cae = mapa + .12
    # los que caen: uno en cada punta del continente, y cada uno suelta su sobre
    for i, (gl, x, z, al, gi, t) in enumerate([(CENT, -6.6, -2.2, 2.6, -50, .05), (JABA, 4.4, -6.4, 2.3, -120, ene), (ARPI, -3.4, -11.6, 2.6, -80, todo - .35), (MAKR, 7.6, -13.4, 2.4, -110, todo + .35)]):
        L.append(mod(gl, *X(x, z), alto=al, giro=gi, mancha=1.4, ancla=f"enemigo{i + 1}", vuelve="los cuatro que sueltan sobre", t1=R(den if i < 2 else cae + .35), anims=[[0, "Stand"], [max(0, t - .02), "Death", 1.25, False]]))
        L.append(dict(tipo="sobre", u=X(x + 1.9, z + 1.0)[0], v=X(x + 1.9, z + 1.0)[1], ancho=1.7, giro=18 - 14 * i, t0=R(t + .35), t1=R(den if i < 2 else cae + .35), op=[[R((den if i < 2 else cae + .35) - .3), 1], [R(den if i < 2 else cae + .35), 0]], vuela=[[R(t + .35), .4], [R(t + .6), 2.0], [R(t + .9), 0]], cabeceo=[[R(t + .35), -1.2], [R(t + .9), 0]], alabeo=[[R(t + .35), .9], [R(t + .9), 0]], vuelve="un sobre por enemigo", ancla=f"sobre{i + 1}"))
        L.append(dict(tipo="polvo", u=X(x, z)[0], v=X(x, z)[1], t0=R(t + .55), n=18, radio=.010, tam=.8, color="#d6b27a"))
    # el sobre grande: cae, se rompe el lacre y la hoja se tiende hacia arriba del mapa
    AN, HA, HB = 4.2, 3.7, 4.86; za = -AN * .33; zc = za - HB * (1 - (440 + 1500) / 2 / 1840)          # zc = centro del hueco
    L.append(dict(tipo="sobre", u=O[0], v=O[1], ancho=AN, cae=R(cae), rompe=R(abre + .02), saca=[[R(abre + .5), 0], [R(ped - .05), 1], [f, 1]], hoja=V + "medios/pedido.jpg", hojaAncho=HA, hojaAlto=HB, ancla="sobre"))
    L.append(dict(tipo="polvo", u=O[0], v=O[1], t0=R(cae), n=60, radio=.030, tam=1.5, color="#d6b27a"))
    # quien lo pidió y quien lo iba a hacer
    L.append(mod(TROL, *X(-3.15, zc - .5), vuelve="el trol de siempre, ahora de cliente", alto=2.05, giro=-48, mancha=1.0, t0=R(alg - .05), entra="sube", ancla="cliente", anims=[[0, "EmoteWave"], [lug, "EmoteTalkQuestion"], [enc - .1, "EmotePoint", 1, False], [art, "Stand"], [nun - .1, "EmoteNo"], [lle, "EmoteCry"], [lle2 + .45, "EmoteCheer"]]))
    yu = (3.75, zc + 1.0)
    L.append(mod(YUNQUE, *X(*yu), alto=.72, giro=90, mancha=.8, t0=R(enc + .1), entra="cae", ancla="yunque"))
    L.append(mod(ORCO, *X(3.35, zc - .9), vuelve="un orco, ahora de artesano", alto=2.0, giro=-110, mancha=1.0, t0=R(art - .35), entra="sube", ancla="artesano", anims=[[0, "EmoteYes"], [art + .35, "EmoteTalkSubdued"], [nun - .25, "SleepDown", 1.2, False], [nun + .75, "Sleep"]]))
    L.append(dict(tipo="luz", xyz=[(O[0] - .5) * 100, 1.1, (O[1] - .5) * D + zc], color="#ffcf6a", dist=5, intensidad=[[0, 0], [R(enc - .2), 0], [R(enc + .3), 9], [R(art), 2], [R(lle2 + .5), 2], [R(lle2 + .75), 16], [f, 6]]))
    # tú: llegas y lo fabricas…
    L.append(mod(TAUR, 0, 0, vuelve="el tauren del gancho = tú", alto=2.2, mancha=1.2, ancla="tu", t0=R(tu - .75), camina=[[R(tu - .75), *X(6.6, zc + 3.6)], [R(tu + .1), *X(4.75, zc + 1.75)], [f + 1, *X(4.75 - .002, zc + 1.748)]], anims=[[0, "Run", 1.2], [tu + .1, "Attack1H", 1.25, False], [tu + .95, "Attack1H", 1.25, False], [com - .1, "EmoteTalk"], [lle2 - .1, "EmotePoint", 1, False], [lle2 + .8, "EmoteFlex"]]))
    for t in (tu + .5, tu + 1.35): L.append(dict(tipo="polvo", u=X(*yu)[0], v=X(*yu)[1], t0=R(t), dur=.12, n=14, radio=.004, tam=.35, vida=.5, sube=2.2, vel=2.4, color="#ffb347", trozos=16, tamTrozo=.03, colorTierra="#ffd27a"))
    ly = lle2 + .55
    esp = dict(tipo="vuelo", gltf=ESPADA, u=X(0, zc)[0], v=X(0, zc)[1], ancho=2.78, alto=.3, centrar=True, mancha=False, matiz=0, sat=1, valor=1.12, gamma=.92)
    L.append({**esp, "u": X(yu[0] - .3, yu[1])[0], "v": X(yu[0] - .3, yu[1])[1], "giro": 200, "dy": .78, "t0": R(fab + .15), "t1": R(lle2 - .05), "entra": "crece", "ancla": "espada"})
    t1 = lle2 - .05; arco = [(yu[0] - .3, yu[1]), (2.6, zc + 1.75), (1.5, zc + 2.1), (.65, zc + 1.95), (.16, zc + 1.2), (0, zc + .5), (0, zc)]; ks = [i / 6 for i in range(7)]      # llega de abajo hacia arriba: entra ya derecha en su hueco
    L.append({**esp, "t0": R(t1), "t1": f + 1, "camina": [[R(t1 + .6 * k), *X(x, z)] for k, (x, z) in zip(ks, arco)] + [[f + 1, *X(0, zc - .0005)]], "dy": [[R(t1 + .6 * k), R(.78 + (.15 - .78) * k + 1.7 * 4 * k * (1 - k))] for k in ks], "ancla": "espada_llega", "vuelve": "la misma espada, en el aire"})
    L.append(dict(tipo="polvo", u=X(0, zc)[0], v=X(0, zc)[1], t0=R(ly), n=40, radio=.010, tam=.6, color="#ffdf9a"))
    # …o la compras: el goblin de la subasta con su mercancía
    gx, gz = -4.3, za + 1.3
    L.append(mod(CAJA, *X(gx + 1.35, gz + .35), ancho=1.15, alto=.7, giro=14, mancha=.8, t0=R(com - .2), entra="cae", ancla="mostrador"))
    L.append(mod(GOBL, *X(gx, gz), alto=1.55, giro=-55, mancha=.9, t0=R(com - .1), entra="sube", ancla="subasta", anims=[[0, "EmoteTalkExclamation"], [sub, "EmotePoint", 1, False], [sub + 1.0, "EmoteTalk"], [lle2 + .5, "EmoteApplaud"]]))
    L.append({**esp, "u": X(gx + 1.35, gz + .35)[0], "v": X(gx + 1.35, gz + .35)[1], "ancho": 1.7, "giro": 200, "dy": .78, "t0": R(com + .1), "entra": "cae", "t1": f + 1, "ancla": "espada2", "vuelve": "la misma espada, a la venta"})
    L.append(pro(f, [[0, [-34, 50, 22]], [ped, [-30, 34, 26]], [f, [-26, 30, 28]]], nubes=[[0, .22], [abre, .12]], viento=.03, niebla=dict(color="#e8cf9c", densidad=.004), color=dict(exposicion=1.05, luces="#ffe6b8")))
    C = cam_de(X)
    cam = [C(0, -.8, -3.6, 23, 47, -8, sobre=.6), C(todo + .3, 1.0, -6.0, 24, 48, 2, sobre=.8), C(cae + .1, .4, -3.6, 20, 46, 5, sobre=.8), C(abre + .1, .0, .2, 9.4, 42, 3, sobre=.3), C(ped - .1, .0, zc + .7, 11.4, 47, -3, sobre=.3), C(lug, -.6, zc + .5, 10.6, 43, -8, sobre=.7), C(art, .5, zc + .5, 11.2, 43, 4, sobre=.7), C(lle + .3, .2, zc + .4, 11.6, 43, 0, sobre=.7),
           C(fab, 1.5, zc + 1.2, 10.6, 40, 10, sobre=.8), C(sub, -.3, zc + 1.5, 12.6, 42, -2, sobre=.7), C(ly, -.5, zc + .8, 11.4, 45, -6, sobre=.5), C(f, -.5, zc + 1.1, 11.6, 45, -9, sobre=.5)]
    return toma(f, "«Encargó algo y nunca le llegó» → la hoja del sobre trae un hueco con forma de espada: el cliente llora, el artesano duerme, y la que tú fabricas o compras cae justo ahí → principio 6", "P9A · n.º 9 Sobres · frases p9_1 y p9_2", cam, L), \
        [[.05, "cae el primer enemigo"], [R(ene), "cae el segundo"], [R(todo - .35), "cae el tercero"], [R(todo + .35), "cae el cuarto"], [R(cae), "el sobre grande pega en el papel"], [R(abre + .02), "crac del lacre"], [R(abre + .5), "papel que se desdobla"], [R(alg - .05), "aparece el cliente"], [R(nun + .3), "ronquido del artesano"], [R(tu + .5), "martillazo"], [R(tu + 1.35), "martillazo"], [R(com - .1), "campanilla de la subasta"], [R(ly), "la espada encaja en el hueco"]]


def p9b():
    """P9B «Un libro con las dos zonas»: la hoja escrita se enrolla y descubre Los Baldíos; luego la otra, Crestagrana. Tres cajas y tres libranzas se juntan en el lomo y a cambio cae un sobre nuevo"""
    f, p, q = dura("P9B"), lambda a, n=1: pal("P9B", "p9_7", a, n), lambda a, n=1: pal("P9B", "p9_8", a, n)
    dos, ayu, hor, dok, cru, ali, mar, tre, cre = p("dos misiones"), p("ayudan"), p("la horda"), p("dokimi"), p("el cruce"), p("la alianza"), p("marcy"), p("tres caminos"), p("crestagrana")
    pid, tcj, sum_, ent, lib, dev, sob, nue, pre = q("te piden"), q("tres cajas"), q("suministros"), q("entregar"), q("libranzas"), q("devuelven"), q("un sobre"), q("nuevo"), q("premio")
    L = [dict(tipo="mapa", textura=LIBRO, relieve=0, quema=.5, sat=1.0)]; pag = V + "medios/pagina_escrita.jpg"
    CR_, TC = (.268, .412), (.700, .598); XH, XA, XL = local(*CR_), local(*TC), local(.5, .575)
    L.append(dict(tipo="envoltura", caja=[.026, .040, .488, .960], textura=pag, va=[[0, 0], [R(hor - .05), 0], [R(dok + .1), 1]], rollo=.40))
    L.append(dict(tipo="envoltura", caja=[.513, .040, .975, .960], textura=pag, va=[[0, 0], [R(ali - .05), 0], [R(mar + .1), 1]], rollo=.40, vuelve="la otra página del mismo libro"))
    # las dos misiones: un «!» en cada página
    for i, (P, t, t2) in enumerate(((XH, dos, dok + .5), (XA, dos + .35, mar + .5))):
        sg = dict(tipo="signo", u=P(0, 0)[0], v=P(0, 0)[1], dy=[[0, .3], [R(t2 - .4), .3], [R(t2 + .1), 2.6]], alto=1.75, glifo="!", color="#ffd21e", fase=i * .7, vuelve="una misión por facción", ancla=("dokimi", "marcy")[i], zoom=[[0, 5.0], [R(hor - .2), 5.0], [R(dok + .1), 1]])
        L += [{**sg, "t0": R(t), "t1": R(ali + .1)}] if i == 0 else [{**sg, "t0": R(t), "t1": R(hor + .3), "ancla": "marcy0"}, {**sg, "t0": R(mar - .3), "t1": R(tcj - .5)}]
    # El Cruce: un orco de guardia, su tienda y el kodo de carga; Tres Caminos: un miliciano y el poste de los caminos
    L.append(mod(ORCO, *XH(-.1, .1), t1=R(ali + .1), vuelve="el guardia de El Cruce", alto=2.3, giro=-70, mancha=1.1, t0=R(dok + .15), entra="sube", ancla="horda", anims=[[0, "EmoteWave"], [cru, "EmoteTalk"], [cru + 1.1, "EmotePoint", 1, False], [ali + .3, "Stand"], [ali + 1.5, "EmoteYes"], [pid, "EmoteTalk"], [ent, "EmoteShout"], [nue, "EmoteCheer"]]))
    L.append(mod(alfa("world/azeroth/burningsteppes/passivedoodads/orctents/orctent.glb"), *XH(-3.5, -1.7), alto=2.9, giro=-40, mancha=2.2, t0=R(cru - .2), t1=R(ali + .1), entra="crece"))
    L.append(mod(KODO, 0, 0, alto=2.5, mancha=1.8, t0=R(dok + .3), t1=R(ali + .1), ancla="kodo", entra="sube", camina=[[R(dok + .3), *XH(5.2, 3.4)], [R(cru + .7), *XH(3.0, 1.5)], [f + 1, *XH(2.998, 1.498)]], anims=[[0, "Walk", 1.1], [cru + .7, "EmoteEat"]]))
    L.append(mod(MILI, *XA(.1, .1), t1=R(tcj - .5), vuelve="el guardia de Tres Caminos", alto=2.2, giro=-110, mancha=1.1, t0=R(mar + .15), entra="sube", ancla="alianza", anims=[[0, "EmoteWave"], [tre, "EmoteTalk"], [cre, "EmotePoint", 1, False], [pid, "EmoteTalk"], [tcj + .4, "EmoteYes"], [lib, "EmoteBow", 1, False], [nue, "EmoteCheer"]]))
    L.append(mod(alfa("world/generic/human/passivedoodads/signposts/humansignpost01.glb"), *XA(2.0, -.9), alto=2.5, giro=-60, mancha=.8, t0=R(tre - .1), t1=R(tcj - .5), entra="cae", ancla="poste"))
    L.append(dict(tipo="polvo", u=XA(2.0, -.9)[0], v=XA(2.0, -.9)[1], t0=R(tre + .2), n=22, radio=.007, tam=.8, color="#d9b980"))
    # tres cajas: salen de las dos páginas, brincan al lomo y en el aire se les llena la carga
    sale = [(XH, 1.6, 1.2), (XA, -1.8, 1.3), (XH, .6, 2.6)]; pone = [(-2.6, .2), (0, .75), (2.6, .2)]
    for i, ((P, x, z), (a, b)) in enumerate(zip(sale, pone)):
        o = P(x, z); de = ((o[0] - .5) * 100, (o[1] - .575) * D); t = tcj - .35 + .42 * i; k = dict(t0=R(t - .25), vuelve="las tres cajas")
        L.append(mod(CAJA, 0, 0, ancho=1.75, alto=1.05, mancha=1.2, ancla=f"caja{i + 1}", **k, **vuelo_de(XL, de, (a, b), t, .55, 2.6, 0, 0, f + 1)))
        L[-1]["u"], L[-1]["v"] = XL(a, b); L.append(dict(tipo="polvo", u=XL(a, b)[0], v=XL(a, b)[1], t0=R(t + .55), n=24, radio=.010, tam=.8, color="#d9b980"))
        for j in range(3):                                                       # suministros: rollos de tela que caen dentro
            ts = sum_ - .25 + .16 * i + .13 * j; dx, dz = (j - 1) * .36, (.12 if j % 2 else -.14)
            c, y = salto((a + dx * 2, b - 3.4), (a + dx, b + dz), ts, .42, 1.1, 2.4, .92)
            L.append(dict(tipo="vuelo", gltf=G_ + "human/passivedoodads/cloth/clothboltblue.glb", u=0, v=0, matiz=(0, .36, -.30)[i], sat=(1, .95, .9)[i], valor=1, gamma=1, ancho=1.0, mancha=False, t0=R(ts), camina=[[R(t_), *XL(x_, z_)] for t_, x_, z_ in c] + [[f + 1, *XL(a + dx + .01, b + dz + .001)]], dy=y, vuelve="los suministros de cada caja"))
            L[-1]["u"], L[-1]["v"] = XL(a, b)
        tl = lib - .75 + .3 * i
        L.append(mod(ROLLO, 0, 0, ancho=1.45, alto=.26, mancha=False, t0=R(tl), ancla=f"libranza{i + 1}", vuelve="las tres libranzas", **vuelo_de(XL, (a * 2.4, -7.5), (a, b), tl, .6, 1.4, 2.6, 1.10, f + 1)))
        L[-1]["u"], L[-1]["v"] = XL(a, b)
    L.append(dict(tipo="sobre", u=XL(0, 4.1)[0], v=XL(0, 4.1)[1], ancho=3.6, giro=-6, cae=R(sob + .1), t0=R(sob - .6), ancla="sobre", vuelve="el sobre nuevo es otro sobre como los de P9A"))
    L.append(dict(tipo="polvo", u=XL(0, 4.1)[0], v=XL(0, 4.1)[1], t0=R(sob + .1), n=50, radio=.024, tam=1.2, color="#e6cf9a"))
    L.append(dict(tipo="luz", xyz=[0, 1.6, (.575 - .5) * D + 4.1], color="#ffcf6a", dist=7, intensidad=[[0, 0], [R(sob), 0], [R(nue), 12], [f, 6]]))
    L.append(pro(f, [[0, [30, 40, 26]], [f, [24, 36, 32]]], nubes=0, viento=0, niebla=dict(color="#e9c88d", densidad=.003), color=dict(exposicion=1.04, luces="#ffe0a8")))
    CH, CA, CL = cam_de(XH), cam_de(XA), cam_de(XL)
    cam = [CL(0, -1.0, -3.0, 76, 56, -4, sobre=0), CL(ayu + .2, -2, -3.0, 68, 54, -2, sobre=0), CH(dok - .3, 2.2, .4, 19, 46, -6, sobre=.8), CH(cru + .4, .9, .4, 12.0, 38, -10, sobre=1.0), CH(ali - .35, 1.5, .4, 12.6, 38, -6, sobre=1.0),
           CA(mar - .2, -1.6, .2, 18, 46, 6, sobre=.8), CA(tre + .3, .5, .1, 12.0, 38, 10, sobre=1.0), CA(cre + .7, .4, .1, 12.0, 37, 13, sobre=1.0), CL(tcj - .1, -.3, .6, 19, 45, 2, sobre=.8), CL(sum_ + .4, .0, .7, 12.6, 42, 0, sobre=.8), CL(lib, .0, .5, 12.0, 41, -5, sobre=.9), CL(dev, .0, 1.4, 12.4, 43, -4, sobre=.8), CL(nue, .0, 2.3, 11.6, 44, 3, sobre=.6), CL(f, .0, 2.3, 11.0, 44, 5, sobre=.6)]
    return toma(f, "«En la Horda… En la Alianza» → las dos zonas son las dos páginas de un libro: cada hoja se enrolla y descubre la suya, y las cajas se juntan en el lomo → principio 3", "P9B · n.º 9 Sobres · frases p9_7 y p9_8", cam, L), \
        [[R(dos), "aparece un «!»"], [R(dos + .35), "aparece el otro «!»"], [R(hor), "la hoja se enrolla"], [R(dok + .15), "saluda el orco"], [R(ali), "la otra hoja se enrolla"], [R(tre - .1), "se clava el poste"], [R(tcj + .2), "cae la primera caja"], [R(tcj + .62), "cae la segunda"], [R(tcj + 1.04), "cae la tercera"], [R(lib - .15), "primera libranza"], [R(lib + .15), "segunda"], [R(lib + .45), "tercera"], [R(sob + .1), "cae el sobre"]]


TOMAS = [("P9A", p9a), ("P9B", p9b)]
