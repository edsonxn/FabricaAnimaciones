# -*- coding: utf-8 -*-
"""Tomas E de wow_premios_viaje (Gavilán, 21-dic): P4E las hogueras que dibujan la runa · P4C un golpe que vale por tres · P8C el banco de las
emergencias · P2A el robot de la playa. Las llama tomas.py; segundos locales con `python palabras.py <T>`."""
import math

import numpy as np
from con_alfa import alfa
from tomas_c import GR, GU, MOD, V, W, WX, pro, riega, sitio, toma
from tomas_d import camara, m3, pts

FUEGO, GX = V + "capas_fuego.js", V + "modelos/guardia_extra.glb"

# ======================================================================================================================
# P4E «Runa del capitán de la guardia» (p4_0): de noche, los centinelas encienden sus hogueras en cadena y el reguero de brasas dibuja la runa del
# ícono; «la Horda»: el fuego aviva; «la Alianza… su gemela»: al lado se enciende la misma figura, en espejo y azul
B4E = dict(cuatro=.40, seis=1.89, runa=3.22, capitan=3.78, guardia=4.56, horda=6.10, alianza=7.22, gemela=8.36, fin=9.60)
_RUNA = [(345, 185), (300, 195), (262, 205), (225, 217), (190, 214), (165, 197), (147, 172), (130, 138), (112, 114), (88, 104), (63, 104), (98, 91), (140, 88), (180, 95), (218, 114), (246, 146), (260, 178), (262, 208), (256, 240), (248, 268), (240, 296)]


def curva(P, n=9):
    """Catmull-Rom densa que pasa por todos los puntos"""
    P = [np.array(p, float) for p in P]; Q = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; L = []
    for i in range(1, len(Q) - 2):
        for k in range(n): t = k / n; a, b, c, d = Q[i - 1:i + 3]; L.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return L + [P[-1]]


def p4e():
    B, f = B4E, B4E["fin"]; r = np.random.default_rng(46); ES = 9.6 / 282; CC = [(.6050, .5650), (.4860, .5650)]
    L = [dict(tipo="mapa", textura=V + "mapas/interior_4k.jpg", segs=8, falda="#1a1622", quema=.9, sat=.85)]
    ev = []
    for k, (c, t0, t1, col, nuc) in enumerate(((CC[0], .10, B["guardia"] - .15, "#ff5a1c", "#ffe09a"), (CC[1], B["alianza"], B["gemela"] - .12, "#2f7dff", "#d6ecff"))):
        q = sitio(c); s = -1 if k else 1; D_ = [((p[0] - 204) * ES * s, (p[1] - 190) * ES) for p in curva(_RUNA)]
        ac = [0]
        for a, b in zip(D_, D_[1:]): ac.append(ac[-1] + math.dist(a, b))
        tt = [t0 + (t1 - t0) * x / ac[-1] for x in ac]; n = 14; fu = []
        for i in range(n):
            m = min(range(len(ac)), key=lambda j: abs(ac[j] - ac[-1] * i / (n - 1))); fu.append([*q(*D_[m]), round(tt[m], 2)])
        ojo = ((200 - 204) * ES * s, (157 - 190) * ES); fu.append([*q(*ojo), round(t1 + .12, 2)])
        L.append(dict(tipo="fogatas", fuegos=fu, trazo=[[*q(*p), round(t, 3)] for p, t in zip(D_, tt)], color=col, nucleo=nuc, alto=.78, grueso=.17, lena=W + "azeroth/elwynn/passivedoodads/campfire/elwynncampfire.glb", ancla="hoguera" if not k else "gemela", semilla=3 + k, **({} if k else dict(pulso=B["horda"]))))
        for i, (u, v, t) in enumerate(fu[:-1]):                                # un centinela por hoguera: prende y se cuadra
            an = float(r.uniform(-28, 28)); dx, dz = (.50 if (i + k) % 2 else -.50), .20; x, z = (u - c[0]) * 100 + dx, (v - c[1]) * 66.7 + dz; g1 = 180 if dx > 0 else 0
            L.append(m3(q, (GU if k else GR), round(x, 3), round(z, 3), alto=.74, mancha=.4, giro=[[0, g1], [t + .55, g1], [t + .95, round(-90 + an, 1)]], fase=round(float(r.uniform(0, 1.4)), 2), **(dict(vuelve="los centinelas de la Alianza son la guardia del video", t0=round(B["alianza"] - .5 + .02 * i, 2), zoom=[[0, .01], [B["alianza"] - .5 + .02 * i, .01], [B["alianza"] - .2 + .02 * i, 1]]) if k else {}), **(dict(ancla="capitan") if (i == 7 and not k) else {}),
                        anims=[[0, "EmoteTalkExclamation" if i % 3 else "EmoteTalk", round(float(r.uniform(.8, 1.1)), 2)], [round(t - .35, 2), "AttackUnarmed", 1.0, False], [round(t + .75, 2), "EmoteShout" if i % 2 else "EmotePoint", 1.0, False], [round(t + 2.4, 2), "Ready1H", .9], [B["horda"] + .03 * i, "Attack2H" if not k else "Ready1H", .9, False]]))
        q0 = q
    fir = [(x, z, a, g) for x, z, a, g in riega(r, 70, (-24, 14, -13, 10), 1.5, (1.0, 2.0), lambda x, z: min(math.hypot((x) / 6.6, (z) / 4.9), math.hypot((x + 11.9) / 6.6, z / 4.9)) > 1.0 and z < 5.2)]
    L.append(dict(tipo="arboles", puntos=pts(sitio(CC[0]), fir), alto=1.5, semilla=1, modelos=[alfa(f"world/lordaeron/aeriepeaks/passivedoodads/trees/aerietree0{k}.glb") for k in (1, 3, 5)] + [alfa("world/lordaeron/aeriepeaks/passivedoodads/trees/aeriepeaksfir01.glb")]))
    q = sitio(CC[0])
    for i in (2, 6, 10): u, v, t = L[1]["fuegos"][i]; L.append(dict(tipo="farol", u=u, v=v, dy=.7, color="#ff7a30", int=1.6, dist=5.5, halo=.0015, op=[[0, 0], [t, 0], [t + .3, 1], [f, 1]]))
    for i in (3, 10): u, v, t = [c for c in L if c.get("ancla") == "gemela"][0]["fuegos"][i]; L.append(dict(tipo="farol", u=u, v=v, dy=.7, color="#5aa0ff", int=1.6, dist=5.5, halo=.0015, op=[[0, 0], [t, 0], [t + .3, 1], [f, 1]]))
    L.append(pro([-20, 34, -26], dict(dir=[.7, .3], fuerza=[[0, .04], [f, .04]], vel=1), dict(densidad=[[0, .006], [f, .006]], base=.0, alto=2.2, dia=.35, color="#5a6c9a", rayo="#c4d4ff", rayos=.5, horizonte=[[0, 0], [f, 0]], max=90, grumos=.8, g=.6),
                 dict(obturador=.5, apertura=[[0, 7], [f, 7]], foco=1.0, sol=.011), dict(k=.42, umbral=.62, abre=1.0), dict(exposicion=.80, contraste=1.08, sat=1.0, vineta=.34, grano=.012, sombras="#b4c4ff", luces="#ffe6c6")))
    b = camara(q)
    cam = [b(0, 4.6, 1.6, 8.6, 40, 13, .3), b(1.4, 2.4, .9, 11.2, 43, 11, .3), b(B["runa"], -.2, .9, 14.6, 50, 7, .2), b(B["guardia"] + .2, -.4, 1.0, 15.6, 54, 4, .1), b(B["horda"] + .3, -.5, .8, 15.0, 54, 1, .1), b(B["alianza"], -4.6, .6, 21.0, 56, -2, 0), b(B["gemela"], -6.0, .5, 23.4, 57, -3, 0), b(f, -6.0, .5, 22.6, 57, -4, 0)]
    E = toma("«la Runa del capitán de la guardia» → los centinelas prenden sus hogueras en cadena y las brasas dibujan la runa; «su gemela»: al lado se prende la misma figura, azul y en espejo → principio 1", "P4E · n.º 4 Runa del capitán · frase p4_0", f, cam, L, "#07080f", .95, .30, .0); E["modulos"] = MOD + [FUEGO]
    return E, [[B["runa"], "ícono real de la runa (ancla hoguera15); la ficha del puesto queda en su esquina"], [B["horda"], "escudo de la Horda (ancla hoguera13) y fuego que aviva (SFX)"], [B["alianza"], "escudo de la Alianza (ancla gemela13)"]]


# ======================================================================================================================
# P4C «Se multiplican por tres» (p4_1): sobre pura piedra, su golpe hace retroceder a uno; llega el bosque —hierba y pinos brotan en ola— y el
# mismo golpe tumba a tres
B4C = dict(golpe=.22, ataque=1.44, bosque=3.20, pradera=4.16, numeros=5.20, multi=6.04, tres=7.00, fin=8.29)


def p4c():
    B, f = B4C, B4C["fin"]; C = (.6600, .5000); q = sitio(C); r = np.random.default_rng(33); AP = "world/lordaeron/aeriepeaks/passivedoodads/"; TX = WX + "tileset/aeriepeaks/"
    L = [dict(tipo="mapa", textura=V + "mapas/interior_4k.jpg", segs=8, falda="#3a2819", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", u=C[0], v=q(0, -.6)[1], radio=11, segs=220, tierra=TX + "aeriepeaksgravelneedlesbase.png", conFrente=False, escala=1.5, bulto=.02, hoja="#6a5f4c", hoja2="#857a64", anchoCamino=.2, caminos=[[q(-9, 6), q(-8, 6)]]),
         dict(tipo="suelo_vivo", u=C[0], v=q(0, -.6)[1], radio=11, segs=230, tierra=TX + "aeriepeaksgrasshighlight.png", conFrente=True, escala=1.5, bulto=.03, hoja="#5f8a2e", hoja2="#8fb044", anchoCamino=.2, caminos=[[q(-9, 6), q(-8, 6)]])]
    pin = riega(r, 40, (-9, 9, -9, -2.2), 1.15, (1.5, 3.1), lambda x, z: True) + riega(r, 10, (-7, 7, -2.0, 1.5), 1.6, (1.1, 1.9), lambda x, z: abs(x) > 3.0)
    mat = riega(r, 240, (-5, 5, -4, 2.4), .27, (.06, .20), lambda x, z: math.hypot(x, z) > .55 and not (-1.0 < x < 1.9 and -.55 < z < .75))
    L += [dict(tipo="arboles", puntos=pts(q, pin), alto=2.2, semilla=1, modelos=[alfa(AP + f"trees/aerietree0{k}.glb") for k in (1, 3, 5)] + [alfa(AP + f"trees/aeriepeaksfir0{k}.glb") for k in (1, 2)]), dict(tipo="arboles", puntos=pts(q, mat), alto=.13, semilla=2, modelos=[alfa(AP + f"bushes/aeriepeaksbush0{k}.glb") for k in (1, 2)])]
    for i, (x, z, a, g) in enumerate(((-1.25, -1.5, .7, 30), (1.75, -1.9, .9, 140), (1.05, -1.25, .30, 70), (-.75, -1.05, .22, 200), (.3, -2.6, .7, 300))): L.append(m3(q, WX + "world/lordaeron/arathi/passivedoodads/rocks/arathirock0%d.glb" % (1, 3, 1, 2, 4)[i], x, z, alto=a, giro=g, mancha=a * 1.6, hunde=a * .22, fondo=True))
    h1, h2 = B["ataque"], B["tres"]                                            # el golpe que vale uno · el que vale tres
    L.append(m3(q, GR, -.55, 0, alto=.62, mancha=.42, ancla="orco", giro=0, camina=[[-.4, *q(-1.5, .12)], [B["golpe"] + .35, *q(-.421, 0)], [B["multi"], *q(-.42, 0)], [B["multi"] + .35, *q(-.34, 0)]],
                anims=[[0, "Run", 1.0], [B["golpe"] + .35, "Ready2H", 1.0], [h1 - .52, "Attack1H", 1.0, False], [h1 + .75, "Ready1H", 1.0], [B["pradera"], "EmoteLaugh", 1.0, False], [B["numeros"] + .2, "Ready2H", 1.1], [h2 - .62, "Attack2H", 1.0, False], [h2 + .85, "Ready1H", 1.0]]))
    T = [("rabioso", .30, 0, 0), ("bebesangre", .62, -.40, 1), ("comealmas", .88, .50, 2)]
    for n, x, z, i in T:
        mo = lambda t0, t1, cam, an, atras=False, **k: L.append(m3(q, WX + f"npc_ok/pv_{n}_vilrama.glb", x, z, alto=.64, mancha=.42, giro=180, camina=[[t, *q(a_, b_)] for t, a_, b_ in cam], anims=an, vuelve="el mismo trol de la pelea", **({} if t0 is None else dict(t0=round(t0, 3))), **({} if t1 is None else dict(t1=round(t1, 3))), **(dict(frente=90) if atras else {}), **k))      # `atras`: retrocede sin dar la espalda
        if i == 0:
            mo(None, h1, [[-1, x + .002, 0], [h1, x, 0]], [[0, "Ready1H", 1.0]])
            mo(h1 + .001, B["bosque"], [[h1, x, 0], [h1 + .30, x + .55, 0]], [[h1, "Hover", 1.0, False], [h1 + .35, "Ready1H", 1.0]], True)
            mo(B["bosque"] + .001, h2, [[B["bosque"], x + .55, 0], [B["pradera"] + .8, x, 0]], [[B["bosque"], "Walk", 1.0], [B["pradera"] + .8, "Attack1H", .9]])
        else: mo(B["pradera"] + .1 * i, h2, [[B["pradera"] + .1 * i, x + 3.6, z * 2.2], [B["numeros"] + .15 * i, x, z]], [[B["pradera"] + .1 * i, "Run", 1.0], [B["numeros"] + .15 * i, "Attack1H", .9]])
        mo(h2 + .001, None, [[h2, x, z], [h2 + .42, x + (1.05, .95, .70)[i], z * 1.15]], [[h2, "Death", 1.5, False]], True, ancla=f"trol{i + 1}")
        L.append(dict(tipo="polvo", u=q(x, z)[0], v=q(x, z)[1], radio=.0026, n=34, t0=h2, dur=.2, tam=.26, vel=.8, sube=.45, vida=.9, color="#b9c98a", trozos=10, semilla=i))
    L.append(dict(tipo="polvo", u=q(.25, 0)[0], v=q(0, 0)[1], radio=.0014, n=16, t0=h1, dur=.15, tam=.20, vel=.45, sube=.3, vida=.7, color="#c0b294", trozos=4))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#4a8ac8", horizonte="#dfeccf", abajo="#5f7a4c", nubes=.45, nubeColor="#ffffff", op=[[0, 1], [f, 1]])))
    P = pro([-26, 26, 14], dict(dir=[.8, .2], fuerza=[[0, .05], [f, .06]], vel=1.1), dict(densidad=[[0, .014], [f, .014]], base=.0, alto=1.2, dia=1.0, color="#cfe0b8", rayo="#fff2c0", rayos=.6, horizonte=[[0, .5], [f, .5]], max=70, grumos=.6, g=.6), dict(obturador=.55, apertura=[[0, 5], [f, 5]], foco=1.0, sol=.012), dict(k=.26, umbral=.80, abre=.8), dict(exposicion=1.05, contraste=1.06, sat=1.03, vineta=.24, grano=.010, sombras="#d6e4ee", luces="#fff0cc"))
    P.update(brota=True, frente=dict(desde=q(-9, 0), hasta=q(9, 0), ancho=1.6, ruido=.9, sol="#ffffff", solK=1, cielo="#ffffff", cieloK=1, avance=[[0, -.6], [B["bosque"] - .45, -.35], [B["pradera"] + .5, 1.6], [f, 2.4]])); L.append(P)
    b = camara(q)
    cam = [b(0, -.5, .1, 2.85, 30, -30, .34), b(h1, .0, .05, 2.65, 28, -13, .32), b(B["bosque"] - .3, .05, 0, 2.9, 28, -5, .34), b(B["bosque"] + .7, .1, -.3, 5.2, 33, 3, .5), b(B["numeros"], .2, 0, 4.3, 32, 9, .36), b(h2 - .1, .3, .05, 3.0, 29, 16, .30), b(h2 + .35, .55, .05, 3.2, 30, 18, .28), b(f, .6, .05, 3.35, 31, 20, .28)]
    return toma("«se multiplican por tres» → sobre piedra su golpe hace retroceder a uno; hierba y pinos brotan en ola y el mismo golpe tumba a tres → principio 1", "P4C · n.º 4 Runa del capitán · frase p4_1", f, cam, L, "#1a1c12", 1.6, .64, .06), \
        [[B["golpe"], "«GOLPE» (ancla orco)"], [h1, "«PODER DE ATAQUE» (ancla orco) y golpe (SFX)"], [B["bosque"], "«BOSQUE»"], [B["pradera"], "«PRADERA»"], [h2, "«×3» (ancla trol1), tres golpes en uno (SFX)"]]


# ======================================================================================================================
# P8C «En el banco, como todo el mundo» (p8_5): del dibujo de Ventormenta sale un anaquel con cientos de pociones guardadas «para una emergencia»;
# la cámara lo recorre, llega la tuya y ocupa su hueco; al abrir el plano, todas dicen lo mismo
B8C = dict(guardarla=1.28, emergencia=2.16, llegar=3.78, sesenta=4.18, banco=5.30, todo=6.16, mundo=6.76, fin=7.40)


def p8c():
    B, f = B8C, B8C["fin"]; C = (.2300, .4150); q = sitio(C); AN, NF, HF = 12.6, 5, .52
    L = [dict(tipo="mapa", textura=V + "mapas/elwynn_4k.jpg", segs=8, falda="#3a2819", quema=.9, sat=.95),
         dict(tipo="alacena", decorado=True, u=C[0], v=C[1], ancho=AN, filas=NF, porFila=44, altoFila=HF, sube=[[0, -3.6], [.15, -3.6], [1.15, .06], [1.3, 0], [f, 0]], etiqueta=["PARA UNA", "EMERGENCIA"], nueva=dict(x=1.72, fila=2, t=B["llegar"] - .1, dur=B["banco"] - B["llegar"] + .1, desde=[.6, 1.55, 1.7]), ancla="tuya", anclaTodo="anaquel")]
    for i, x in enumerate((-4.2, 0, 4.2)): L.append(dict(tipo="polvo", u=q(x, .4)[0], v=q(0, .4)[1], radio=.012, n=40, t0=.35 + .1 * i, dur=.6, tam=.5, vel=.5, sube=.35, vida=1.3, color="#d9b988", trozos=6, semilla=i))
    L.append(dict(tipo="farol", decorado=True, u=q(-2.6, 1.5)[0], v=q(0, 1.5)[1], dy=1.9, color="#ffb866", int=1.5, dist=6.5, halo=.0010, op=[[0, 0], [.9, 0], [1.4, 1], [f, 1]])); L.append(dict(tipo="farol", decorado=True, u=q(3.4, 1.6)[0], v=q(0, 1.6)[1], dy=1.9, color="#ffb866", int=1.4, dist=6.5, halo=.0010, op=[[0, 0], [.9, 0], [1.4, 1], [f, 1]]))
    L.append(pro([[0, [-30, 40, 34]], [1.6, [-26, 30, 34]], [f, [-26, 30, 34]]], dict(dir=[.6, .3], fuerza=[[0, 0], [f, 0]], vel=1), dict(densidad=[[0, .003], [f, .004]], base=.0, alto=2.5, dia=.7, color="#c9a878", rayo="#ffd9a0", rayos=.6, horizonte=[[0, 0], [f, 0]], max=60, grumos=.6, g=.6), dict(obturador=.5, apertura=[[0, 6], [1.8, 4.2], [B["banco"], 4.0], [f, 6]], foco=1.0, sol=.013), dict(k=.32, umbral=.74, abre=.9), dict(exposicion=[[0, 1.0], [1.5, .94], [f, .96]], contraste=1.08, sat=1.0, vineta=.32, grano=.010, sombras="#d8d0ee", luces="#ffe4b8")))
    b = camara(q)
    cam = [b(0, 0, 1.6, 15, 52, 6, .4), b(1.0, -3.4, .4, 7.0, 36, 13, 1.1), b(B["emergencia"] - .2, -2.7, .2, 2.7, 27, 9, 1.42), b(B["llegar"] - .2, -.4, .2, 2.5, 27, 2, 1.40), b(B["sesenta"] + .5, 1.45, .25, 2.7, 27, 2, 1.45), b(B["banco"] + .15, 1.72, .2, 2.0, 27, 7, 1.36), b(B["todo"] - .1, 1.70, .2, 2.05, 27, 9, 1.36), b(B["mundo"] + .1, .2, .5, 11.5, 34, -5, 1.2), b(f, 0, .5, 12.6, 35, -5, 1.2)]
    E = toma("«en el banco, como todo el mundo» → del dibujo de Ventormenta sale un anaquel con cientos de pociones etiquetadas «para una emergencia»; la tuya ocupa su hueco → principio 1", "P8C · n.º 8 Luz de Elune · frase p8_5", f, cam, L, "#17100a", 1.35, .55, .08); E["modulos"] = MOD + [FUEGO]
    return E, [[B["emergencia"], "nada: la etiqueta ya lo dice en 3D"], [B["sesenta"], "«NIVEL 60» (ancla tuya)"], [B["banco"], "vidrio que se posa en madera (SFX)"]]


# ======================================================================================================================
# P2A «El robot de la playa» (p2_1 desde 4 s y p2_2): lo desentierran, señala el mar; se nadan hasta la plataforma; con el acelerante sale la
# estela; el que se desvió se cansa y se hunde
B2A = dict(ayudas=1.06, manda=2.20, mar=2.64, nado=3.82, plataforma=5.08, petrolifera=5.46, dan=7.75, nadar=8.39, rapido=8.97, usalo=9.91, desvies=11.61, mar2=13.25, cansancio=14.07, mata=15.17, fin=16.72)


def p2a():
    B, f = B2A, B2A["fin"]; C = (.5830, .9300); q = sitio(C); r = np.random.default_rng(22); H, N, FL = 1.6, .36, .13; TN = "world/kalimdor/tanaris/passivedoodads/"
    rel = [[0, H], [f - .85, H], [f - .1, 0]]; op = [[0, 1], [f - .95, 1], [f - .45, 0]]; zs = [[0, 1], [f - .9, 1], [f - .45, .01]]
    L = [dict(tipo="mapa", textura=V + "mapas/tanaris_4k.jpg", altura=V + "mapas/tanaris_playa.png", relieve=rel, segs=900, suavizar=0, falda="#3a2819", quema=0, sat=.95),
         dict(tipo="suelo_vivo", u=q(-1.2, -1)[0], v=q(0, -1.4)[1], radio=7, segs=240, tierra=WX + "tileset/tanaris/tanarissandbase01.png", conFrente=False, escala=1.6, op=op, bulto=.015, hoja="#e0c48c", hoja2="#ecd6a4", anchoCamino=.4, caminos=[[q(-3.2, -2.6), q(-1.9, -1.4), q(-.9, -.7)]]),
         dict(tipo="mar", decorado=True, altura=V + "mapas/tanaris_playa.png", relieve=rel, nivel=[[0, N], [f - .9, N], [f - .3, .01]], u=q(.6, 3.2)[0], v=q(0, 3.2)[1], abre=[[0, 160], [f - 1.0, 160], [f - .8, 34], [f - .5, 0]], segs=340, oleaje=.75, hondo="#0b4f68", claro="#4fc3b8", cielo="#f2e6c8", espuma="#fbf8ee",
              bulto=dict(cierra=2.4, sigue=[[0, *q(-.2, .3)]], radio=.30, lomo=[[0, 0], [f, 0]], estela=[[0, 0], [B["nado"], 0], [B["nado"] + .4, .28], [B["usalo"], .28], [B["usalo"] + .25, 1.0], [B["desvies"] + 1.2, .8], [B["mar2"], .1]]))]
    MC = (-1.15, -.80)
    L.append(m3(q, WX + "npc_ok/pv_mecha.glb", *MC, alto=1.35, nivel=0, oculta="Geoset[57]$", mancha=1.2, ancla="robot", dy=[[0, -.66], [.35, -.66], [.55, -.58], [.80, -.58], [B["ayudas"], -.40], [B["ayudas"] + .15, -.44], [f, -.44]], zoom=zs, giro=[[0, -38], [B["ayudas"] + .2, -38], [B["manda"], -62], [f, -62]],
                anims=[[0, "Stand", .5], [B["ayudas"] - .3, "AttackUnarmed", .7, False], [B["manda"] - .35, "AttackUnarmed", .45, False], [B["nado"], "Stand", .7], [5.4, "AttackUnarmed", .5, False], [7.6, "Walk", .4], [f - 1, "Stand", .6]]))
    for i, t in enumerate((.35, .85, B["ayudas"])): L.append(dict(tipo="polvo", u=q(MC[0] + .3, 0)[0], v=q(0, MC[1] + .35)[1], radio=.0040, n=26, t0=t, dur=.25, tam=.26, vel=.55, sube=.4, vida=.9, color="#ecd3a0", trozos=8, semilla=i))
    # el que nada: pala, corre al agua, nada, y con el acelerante sale disparado
    PL = (-1.5, 7.2); en = [[0, -.12, -.12], [B["manda"] + .5, -.12, -.12], [B["nado"] - .15, -.02, .62], [B["usalo"], .30, 3.55], [B["desvies"] + .3, .52, 5.75], [B["mar2"], .60, 6.35], [f, .60, 6.42]]
    tr = lambda K, a, b: [[t, *q(x, z)] for t, x, z in K if a <= t <= b]; tw = B["nado"] - .15; base = dict(alto=.46, zoom=zs, t1=f - .4)
    L.append(m3(q, GX, -.12, -.12, **{**base, "t1": tw}, mancha=.3, giro=175, camina=tr(en, 0, tw), ancla="tu", vuelve="el protagonista del video", anims=[[0, "WAShovelLoop", 1.2], [B["ayudas"] + .1, "EmoteTalk", 1.0], [B["manda"] + .5, "Run", 1.0]]))
    L.append(m3(q, GX, -.02, .62, **base, mancha=False, t0=tw + .01, camina=tr(en, tw, f), sombraSol=False, dy=[[tw, .02], [4.1, FL], [B["mar2"], FL], [B["mar2"] + .3, .04], [f, .04]], ancla="nadador", vuelve="el protagonista del video", anims=[[0, "Swim", 1.0], [B["usalo"], "Swim", 2.1], [B["desvies"] + .4, "Swim", 1.0], [B["mar2"], "SwimIdle", 1.0]])); L[2]["bulto"]["sigue"] = [[0, *q(-.02, .62)]] + tr(en, tw, f)
    de = [[0, .30, -.72], [B["nado"] - .1, .30, -.72], [4.75, -.35, .72], [5.6, -.62, 1.75], [B["usalo"], -.62, 2.9], [B["desvies"], 1.55, 4.1], [B["mar2"], 2.55, 4.75], [B["cansancio"], 2.72, 4.85], [f, 2.75, 4.87]]          # el que se desvía
    L.append(m3(q, V + "modelos/guardia_extra.glb", .30, -.72, **{**base, "t1": 4.75}, mancha=.3, fase=.6, camina=tr(de, 0, 4.75), giro=150, vuelve="un compañero de viaje", anims=[[0, "Stand"], [B["nado"] - .1, "Run", 1.0]]))      # en la arena, con su sombra
    L.append(m3(q, V + "modelos/guardia_extra.glb", -.35, .72, **{**base, "t1": B["mata"] + 1.0}, mancha=False, sombraSol=False, t0=4.76, camina=tr(de, 4.75, f), ancla="desviado", vuelve="un compañero de viaje", dy=[[4.75, .02], [5.0, FL], [B["mar2"], FL], [B["mar2"] + .3, .04], [B["cansancio"], .04], [B["cansancio"] + .5, .15], [B["mata"] - .2, .10], [B["mata"] + .7, -.36]],
                anims=[[0, "Swim", 1.0], [B["desvies"] + .6, "Swim", .6], [B["mar2"], "SwimIdle", .7], [B["cansancio"], "Drown", 1.0, False]]))
    L.append(dict(tipo="ahoga", u=q(*de[-1][1:])[0], v=q(*de[-1][1:])[1], y=N, t0=B["mata"] - .1, t1=f - .85, radio=.55, segs=1.5)); L.append(dict(tipo="polvo", u=q(*PL)[0], v=q(*PL)[1], radio=.001, n=1, t0=99, dur=.1, tam=.01))
    L.pop()
    L.append(m3(q, W + "wmo/azeroth/buildings/oilplatform/oilplatformsmall.glb", *PL, ancho=3.0, nivel=-14, dy=[[0, N]], mancha=False, giro=24, zoom=zs, ancla="plataforma", fondo=True, decorado=True, t0=4.3, t1=8.45))
    roc = riega(r, 16, (-5, -.6, -4.5, -.5), .9, (.15, .5), lambda x, z: math.hypot(x - MC[0], z - MC[1]) > 1.2 and x + z < -1.6 and not (abs(x + 1.9) < .8 and z > -2)); L.append(dict(tipo="arboles", puntos=pts(q, roc), alto=.3, semilla=2, op=op, modelos=[WX + "world/khazmodan/badlands/passivedoodads/rocks/badlandsrock0%d.glb" % k for k in (2, 4)]))
    L.append(dict(tipo="arboles", puntos=pts(q, riega(r, 9, (-6, -1, -5, -1.6), 1.1, (.4, .9), lambda x, z: x + z < -3.4)), alto=.6, semilla=3, op=op, modelos=CACTUS))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#3f94d6", horizonte="#fbf0d0", abajo="#5fb4b8", nubes=.3, nubeColor="#fffdf4", op=[[0, 1], [f - .95, 1], [f - .5, 0]])))
    L.append(pro([[0, [-24, 40, 18]], [f - 1, [-24, 40, 18]], [f, [-40, 40, 26]]], dict(dir=[.7, .3], fuerza=[[0, .03], [f, .03]], vel=1), dict(densidad=[[0, .006], [f, .005]], base=.0, alto=1.6, dia=1.0, color="#f2e2b8", rayo="#fff4d0", rayos=.4, horizonte=[[0, .5], [f - 1, .5], [f - .5, 0]], max=90, grumos=.5, g=.5), dict(obturador=.55, apertura=[[0, 5], [f, 6]], foco=1.0, sol=.011), dict(k=.28, umbral=.82, abre=.8), dict(exposicion=1.08, contraste=1.05, sat=1.03, vineta=.22, grano=.009, sombras="#cfe6f2", luces="#fff2d0")))
    b_ = camara(q); b = lambda *k: {i: j for i, j in b_(*k).items() if i != "y"}      # solo `sobre`: la playa tiene relieve
    cam = [b(0, -.85, -.45, 3.0, 29, -20, .42), b(B["ayudas"] + .1, -.90, -.55, 2.9, 28, -14, .46), b(B["mar"], -.75, -.2, 3.4, 30, -4, .42), b(B["nado"] + .2, -.15, .75, 3.0, 31, 6, .42), b(4.55, -.05, 2.2, 5.6, 34, 13, .45), b(B["plataforma"] + .12, -.65, 4.8, 10.0, 36, 20, .7), b(B["petrolifera"] + .5, -.7, 5.0, 10.6, 36, 21, .7), b(7.2, -.75, 4.9, 10.0, 36, 24, .6), b(B["nadar"], .15, 2.9, 3.7, 33, 12, .42), b(B["usalo"], .25, 3.6, 3.2, 32, 5, .42),
           b(B["desvies"], .75, 5.1, 4.8, 35, -4, .42), b(B["desvies"] + .9, 1.7, 5.0, 4.6, 36, -10, .42), b(B["cansancio"], 2.66, 4.86, 2.0, 30, -16, .38), b(B["mata"] + .3, 2.74, 4.88, 1.75, 31, -20, .36), b(f - .75, 2.72, 4.86, 2.2, 36, -18, .32), dict(t=f, u=.585, v=.79, dist=20, incl=57, giro=0, y=0)]
    E = toma("«en ese mar, el cansancio también mata» → el robot medio enterrado señala el mar; se nada hasta la plataforma; con el acelerante sale estela, y el que se desvía se cansa y se hunde → principio 1", "P2A · n.º 2 Bolsa roja · p2_1 desde 4 s y p2_2", f, cam, L, "#1a1f1e", 1.7, .66, .08); E["modulos"] = E.get("modulos", MOD) + [FUEGO]
    return E, \
        [[B["ayudas"], "arena y fierro (SFX) ; «EL ROBOT DE LA PLAYA» (ancla robot)"], [B["petrolifera"], "«PLATAFORMA PETROLÍFERA» (ancla plataforma)"], [B["nadar"], "ícono del acelerante (ancla nadador)"], [B["usalo"], "chorro de agua (SFX)"], [B["desvies"], "«SIN DESVÍOS» (ancla desviado)"], [B["cansancio"], "barra de cansancio que se vacía (ancla desviado)"], [B["mata"], "burbujas (SFX)"]]


import glob, os
CACTUS = [alfa("world/kalimdor/tanaris/passivedoodads/cacti/" + os.path.basename(x)) for x in sorted(glob.glob("E:/FabricaAnimaciones/wowexport/world/kalimdor/tanaris/passivedoodads/cacti/*.glb"))[:4]]
TOMAS_E = [("P4E", p4e), ("P4C", p4c), ("P8C", p8c), ("P2A", p2a)]
