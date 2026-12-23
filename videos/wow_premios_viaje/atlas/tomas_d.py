# -*- coding: utf-8 -*-
"""Tomas D de wow_premios_viaje (Gavilán, 21-dic): P8A los cinco brazales · P3C la barrica que no debió saltar · P4B las cuatro terrazas ·
P1A la garganta y la poción. Relieves: relieves_d.py. Las llama tomas.py; segundos locales con `python palabras.py <T>`."""
import math

import numpy as np
from PIL import Image
from con_alfa import alfa, criatura
from tomas_c import GU, MOD, V, W, WX, pro, riega, sitio, toma

AGUA, NIEVE = V + "capas_lago.js", V + "capas_nieve.js"
pts = lambda q, Q: [q(x, z) + [a, g] for x, z, a, g in Q]


def camara(q):
    return lambda t, x, z, dist, incl, giro, y: dict(t=round(t, 2), u=q(x, z)[0], v=q(x, z)[1], dist=dist, incl=incl, giro=giro, y=y, sobre=y)


def m3(q, g, x, z, **k):
    return dict(tipo="modelo", gltf=g, u=q(x, z)[0], v=q(x, z)[1], **k)


# ======================================================================================================================
# P8A «Cinco brazales intactos» (p8_1): el lago de Vallefresno se llena; tres elementales de pie en el agua; los brazales se les van de las
# muñecas, suben en burbujas y se forman en fila; al decir «intactos» revientan las burbujas y relucen; los dueños se dan cuenta
B8A = dict(refugio=1.08, valle=3.06, bajar=5.12, lago=5.56, quitar=6.24, cinco=6.66, brazales=7.02, intactos=7.78, elementales=8.74, agua=9.58, fin=10.59)


def p8a():
    B, f = B8A, B8A["fin"]; C = (.487, .705); q = sitio(C); r = np.random.default_rng(81); H, N = 1.15, .34; AS = "world/kalimdor/ashenvale/passivedoodads/"
    rel = [[0, 0], [.7, 0], [2.3, H], [f - .9, H], [f - .1, 0]]; el = lambda x, z: math.hypot(x / 4.1, z / 2.35)
    op = [[0, 0], [.9, 0], [2.3, 1], [f - 1.0, 1], [f - .45, 0]]; zs = [[0, .01], [1.0, .01], [2.2, 1], [f - .95, 1], [f - .45, .01]]
    L = [dict(tipo="mapa", textura=V + "mapas/vallefresno_4k.jpg", altura=V + "mapas/vallefresno_lago.png", relieve=rel, segs=640, suavizar=0, falda="#3a2819", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", u=C[0], v=q(0, 0)[1], radio=10, segs=240, tierra=WX + "tileset/ashenvale/ashenvaledirt.png", conFrente=False, escala=1.5, op=op, bulto=.02, hoja="#4f6a48", hoja2="#7a6a8e", anchoCamino=.6, caminos=[[q(1.2, -6), q(.9, -4), q(.6, -2.6)]]),
         dict(tipo="mar", altura=V + "mapas/vallefresno_lago.png", relieve=rel, nivel=[[0, 0], [1.0, .0], [2.6, N], [f - .95, N], [f - .3, .01]], u=C[0], v=C[1], radio=14, segs=260, oleaje=.35, abre=[[0, 0], [1.2, 0], [3.0, 6.4], [f - 1.0, 6.4], [f - .45, 0]],
              hondo="#123a4c", claro="#3f8f8c", cielo="#c9b8e0", espuma="#eef2ee")]
    arb = riega(r, 46, (-10, 10, -8.5, 5), 1.35, (1.9, 3.3), lambda x, z: el(x, z) > 1.45 and not (z > 1.5 and abs(x) < 4.6) and abs(x - .9) > .8)
    mat = riega(r, 170, (-7, 7, -5.5, 4.2), .30, (.08, .22), lambda x, z: 1.13 < el(x, z) < 2.0 and not (z > 0 and abs(x) < 1.6), arb, .45); roc = riega(r, 22, (-6, 6, -4, 3.6), .7, (.14, .42), lambda x, z: 1.0 < el(x, z) < 1.22 and not (z > 0 and abs(x) < 1.5))
    L += [dict(tipo="arboles", puntos=pts(q, arb), alto=2.6, semilla=1, op=zs, modelos=[alfa(AS + f"ashenvaletrees/ashenvaletree0{k}.glb") for k in (1, 2, 3, 4)]),
          dict(tipo="arboles", puntos=pts(q, mat), alto=.15, semilla=2, op=zs, medida="mayor", modelos=[alfa(AS + "bush/ashenvaleplantstardust.glb"), alfa(AS + "ashenvaletrees/ashenvaletree05.glb")]),
          dict(tipo="arboles", puntos=pts(q, roc), alto=.3, semilla=3, op=zs, modelos=[WX + f"world/kalimdor/ashenvale/passivedoodads/ashenvalerocks/ashenvalerock0{k}.glb" for k in (3,)])]
    # los dueños: con el agua a media pierna; dos llevan dos brazales y el de en medio, uno
    sit, fila = [], [(-.86, .62), (-.43, .70), (0, .73), (.43, .70), (.86, .62)]
    for i, (x, z, gi) in enumerate(((-1.15, -.42, -72), (0, -.85, -90), (1.15, -.42, -108))):
        ts = B["elementales"] + .12 * i
        base = dict(alto=.95, mancha=False, giro=gi, camina=[[1.6 + .2 * i, *q(x * 1.45, z - .55)], [B["bajar"] + .1 * i, *q(x, z)]], dy=[[0, N - .27]], zoom=zs, t1=f - .4,
                    anims=[[0, "Walk", .8], [B["bajar"] + .1 * i, "Stand"], [B["quitar"] + .1 * i, "ReadySpellDirected", 1.0], [ts, "AttackUnarmed", 1.0]])
        nb, tq = (2, 1, 2)[i], round(B["cinco"] - .28 + .13 * (0, 2, 3)[i] + .12, 2)      # al salir la burbuja, el brazal deja de verse en su muñeca
        L.append(m3(q, V + f"modelos/elemental_b{nb}.glb", x, z, **{**base, "t1": tq}, ancla=f"elemental{i + 1}")); L.append(m3(q, V + "modelos/elemental_b0.glb", x, z, **base, t0=round(tq + .001, 3), vuelve="el mismo elemental, ya sin brazales"))
    for i, (x, z) in enumerate(((-1.55, -.20), (-.82, -.14), (.40, -.52), (.82, -.14), (1.55, -.20))): sit.append([*q(x, z), round(B["cinco"] - .28 + .13 * i, 2)])
    L.append(dict(tipo="brazales", sitios=sit, fila=[q(*w) for w in fila], y=N, desde=.16, sube=.42, radio=.135, mimbre=True, gemas=True, sombra=False, brillo=B["intactos"], t1=f - .55, ancla="brazal"))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#4a4f8c", horizonte="#e3b8c8", abajo="#4a4668", nubes=.4, nubeColor="#f4dcec", op=[[0, 0], [1.2, 0], [2.4, 1], [f - 1.0, 1], [f - .5, 0]])))
    L.append(pro([[0, [-40, 44, 30]], [2.2, [-22, 25, -20]], [f - 1, [-22, 25, -20]], [f, [-40, 40, 26]]], dict(dir=[.7, .3], fuerza=[[0, .02], [2.4, .05], [f, .04]], vel=1), dict(densidad=[[0, .003], [1.2, .005], [2.6, .022], [f - 1, .022], [f - .3, .004]], base=.2, alto=.8, dia=1.0, color="#b9a8d8", rayo="#ffe2d0", rayos=.8, horizonte=[[0, 0], [1.4, 0], [2.6, .55], [f - 1, .55], [f - .5, 0]], max=70, grumos=.7, g=.6),
                 dict(obturador=.5, apertura=[[0, 6], [4, 5], [B["cinco"], 4], [f, 6]], foco=1.0, sol=.011), dict(k=.32, umbral=.74, abre=.9), dict(exposicion=1.12, contraste=1.06, sat=1.02, vineta=.28, grano=.010, sombras="#d2d2f2", luces="#ffeedd")))
    b = camara(q)
    cam = [dict(t=0, u=.50, v=.62, dist=36, incl=60, giro=0, y=0), b(B["refugio"] + .5, .6, -1.4, 19, 52, 8, .1), b(B["valle"], .4, -.6, 12.5, 42, 14, .1), b(B["bajar"], .5, .3, 7.2, 33, 10, .15), b(B["quitar"], .10, .0, 3.6, 28, 3, .55),
           b(B["brazales"] + .3, .02, .20, 3.0, 27, -3, .60), b(B["intactos"] + .35, -.03, .25, 3.0, 27, -6, .60), b(B["elementales"] + .4, -.05, .05, 3.15, 28, -18, .62), b(f - 1.0, 0, .05, 3.2, 30, -28, .60), dict(t=f, u=.49, v=.66, dist=22, incl=57, giro=0, y=0)]
    E = toma("«cinco brazales intactos» → a tres elementales se les van los brazales de las muñecas en burbujas; se forman en fila sobre el lago, revientan las burbujas y relucen → principio 1", "P8A · n.º 8 Luz de Elune · frase p8_1", f, cam, L, "#1a1622", 1.6, .66, .05); E["modulos"] = MOD + [AGUA]
    return E, [[B["refugio"], "«REFUGIO BRISA DE PLATA» (mapa: el edificio al norte del lago, u .500 v .660)"], [B["cinco"], "burbuja que sube (SFX) ×5 en " + ", ".join(str(s[2]) for s in sit)], [B["intactos"], "burbujas que revientan (SFX) y «×5» (ancla brazal3)"], [B["elementales"], "gruñido de agua (SFX)"]]


# ======================================================================================================================
# P3C «No saltes por la cascada» (p3_5): una barrica baja por el río, se asoma, cae tardando demasiado y se hace astillas justo en «caída»
B3C = dict(consejo=.12, no=1.16, saltes=1.84, cascada=2.78, juego=4.0, atajo=5.32, cuenta=6.46, caida=7.32, fin=8.69)


def p3c():
    B, f = B3C, B3C["fin"]; C = (.808, .4535); q = sitio(C); r = np.random.default_rng(35); H = 4.2; AP = "world/lordaeron/aeriepeaks/passivedoodads/"; NV = .16
    rel = [[0, 0], [.15, 0], [1.25, H], [f - .72, H], [f - .1, 0]]; op = [[0, 0], [.4, 0], [1.3, 1], [f - .75, 1], [f - .35, 0]]; zs = [[0, .01], [.6, .01], [1.35, 1], [f - .98, 1], [f - .70, .01]]
    L = [dict(tipo="mapa", textura=V + "mapas/interior_4k.jpg", altura=V + "mapas/interior_cascada.png", relieve=rel, segs=900, suavizar=0, falda="#3a2819", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", u=q(-2.4, 0)[0], v=C[1], radio=13, segs=840, alza=.05, roza=.10, pared=WX + "tileset/aeriepeaks/aeriepeaksrockbase.png", paredEscala=.55, tierra=WX + "tileset/aeriepeaks/aeriepeaksrockymudbase.png", conFrente=False, escala=1.6, op=op, bulto=.02, hoja="#5d7a34", hoja2="#8a9a48", anchoCamino=.6, caminos=[[q(-7, 1.5), q(-4, 1.2), q(-1.2, .85)]]),
         dict(tipo="mar", altura=V + "mapas/interior_cascada.png", relieve=rel, nivel=[[0, 0], [.4, 0], [1.4, NV], [f - .9, NV], [f - .3, .01]], u=q(1.2, 0)[0], v=C[1], abre=[[0, 0], [.5, 0], [1.6, 40], [1.8, 160], [f - 1.0, 160], [f - .9, 14], [f - .70, 0]], segs=320, hondo="#0f4a5a", claro="#3ea39a", cielo="#cfe0e6", espuma="#f4f6f2")]
    hR = H * .925                                                              # altura del río sobre la meseta
    L.append(dict(tipo="cascada", u=C[0], v=C[1], ancho=.92, perfil=[[-7.0, hR + .10, .15], [-4.6, hR + .09, -.10], [-2.4, hR + .08, .05], [-1.15, hR + .06, 0], [-.72, hR - .02, 0], [-.42, hR - .42, 0], [-.18, hR - 1.2, 0], [.02, hR - 2.2, 0], [.16, hR - 3.1, 0], [.22, NV + .03, 0]], op=[[0, 0], [1.0, 0], [1.5, 1], [f - .98, 1], [f - .74, 0]]))
    fir = riega(r, 46, (-9, -1.5, -7, 6), 1.0, (1.1, 2.5), lambda x, z: abs(z) > 1.15 and not (z > .7 and x > -4.0)); mat = riega(r, 130, (-8, -1.25, -5, 4), .30, (.07, .20), lambda x, z: abs(z) > .72, fir, .35)
    roc = riega(r, 26, (.25, 1.6, -4.5, 4.5), .45, (.25, .8), lambda x, z: abs(z) > .85 and x < 1.1 + .1 * abs(z)); bor = riega(r, 18, (-6.5, -1.3, -.85, .85), .55, (.10, .22), lambda x, z: abs(z) > .52); par = riega(r, 90, (-.72, .22, -6, 6), .36, (.7, 1.35), lambda x, z: abs(z) > 1.0)
    L += [dict(tipo="arboles", puntos=pts(q, fir), alto=1.8, semilla=1, op=zs, modelos=[alfa(AP + f"trees/aeriepeaksfir0{k}.glb") for k in (1, 2)] + [alfa(AP + f"trees/aerietree0{k}.glb") for k in (1, 3)]), dict(tipo="arboles", puntos=pts(q, mat), alto=.14, semilla=2, op=zs, modelos=[alfa(AP + f"bushes/aeriepeaksbush0{k}.glb") for k in (1, 2)]),
          dict(tipo="arboles", puntos=pts(q, roc + bor), alto=.4, semilla=3, op=zs, modelos=[WX + f"world/lordaeron/arathi/passivedoodads/rocks/arathirock0{k}.glb" for k in (1, 4)])]      # la pared: roca triplanar del suelo vivo (`pared`); las rocas pegadas parecían lápidas
    tl, tr = B["atajo"], B["caida"] - .10                                            # el labio · el golpe
    yl, dy = hR + .10, hR + .10 - (NV + .02); cae = [[round(tl + (tr - tl) * k, 3), round(-.72 + .13 * min(1, k * 7) + .98 * k ** .55, 3), round(yl - dy * k ** 1.9, 3), 0] for k in (.0, .12, .25, .4, .55, .7, .85, 1)]
    L.append(dict(tipo="despenada", gltf=W + "generic/passivedoodads/barrel/barrel01.glb", alto=.34, u=C[0], v=C[1], t0=.9, rompe=tr, nivel=NV + .03, op=[[0, 0], [.9, 0], [1.4, 1], [7.6, 1], [7.95, 0]], ancla="barrica",
                  camino=[[0, -4.6, hR + .13, -.06], [B["saltes"], -2.7, hR + .13, .04], [B["cascada"], -1.75, hR + .12, 0], [B["juego"], -.98, hR + .11, 0], [tl - .35, -.84, hR + .13, 0]] + cae,
                  giros=[[[0, 1.45], [f, 1.45]], [[0, .2], [B["juego"], .9], [tl, 1.0], [tr, 1.6]], [[0, 0], [B["saltes"], .12], [B["cascada"], -.10], [B["juego"], .10], [tl - .3, -.16], [tl, -.35], [tr, -8.6]]]))
    PJ = (-1.10, .78)
    L.append(m3(q, GU, *PJ, alto=.44, mancha=.28, giro=[[0, 0], [B["atajo"] - .1, 60], [tl + .5, 20], [f, 0]], t1=f - .4, zoom=zs, ancla="tu", vuelve="el protagonista del video", posa="se asoma al borde y mira caer la barrica", anims=[[0, "Stand"], [B["no"] - .05, "EmoteNo", 1.0, False], [B["cascada"] + .1, "Stand"], [tl - .5, "EmotePoint", .9, False], [tl + 1.0, "Stand"], [tr + .05, "EmoteNo", 1.1, False]]))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#4a86c4", horizonte="#e8e2c8", abajo="#6f8f8c", nubes=.45, nubeColor="#fffaf0", op=[[0, 0], [.7, 0], [1.4, 1], [f - .95, 1], [f - .5, 0]])))
    L.append(pro([[0, [-40, 44, 30]], [1.3, [26, 30, 20]], [f - .9, [26, 30, 20]], [f, [-40, 40, 26]]], dict(dir=[.8, .1], fuerza=[[0, .02], [1.4, .05], [f, .04]], vel=1.1), dict(densidad=[[0, .003], [.8, .004], [1.6, .010], [f - 1, .010], [f - .3, .004]], base=.0, alto=1.6, dia=1.0, color="#cfe0e4", rayo="#fff4d8", rayos=.4, horizonte=[[0, 0], [.8, 0], [1.6, .5], [f - 1, .5], [f - .5, 0]], max=80, grumos=.6, g=.5),
                 dict(obturador=.6, apertura=[[0, 6], [4, 5], [tr, 5], [f, 6]], foco=1.0, sol=.012), dict(k=.26, umbral=.80, abre=.8), dict(exposicion=1.04, contraste=1.06, sat=1.02, vineta=.24, grano=.010, sombras="#d6e2f2", luces="#fff2d6")))
    a = lambda t, x, z, y, dist, incl, giro: dict(t=round(t, 2), u=q(x, z)[0], v=q(x, z)[1], dist=dist, incl=incl, giro=giro, y=y)        # y absoluta: hay un precipicio
    cam = [dict(t=0, u=.79, v=.46, dist=26, incl=58, giro=4, y=0), a(B["no"] + .2, -1.9, .3, hR, 7.4, 44, 14), a(B["saltes"] + .2, -1.35, .35, hR + .15, 4.4, 34, 20), a(B["cascada"] + .5, -.7, .2, hR - .3, 5.0, 29, 30), a(B["juego"] + .3, -.85, .25, hR + .05, 3.3, 30, 32), a(tl, -.65, .1, hR + .05, 3.1, 36, 33),
           a(tl + .75, -.35, 0, hR - .75, 3.7, 40, 32), a(tl + 1.4, -.05, 0, hR - 2.2, 4.0, 36, 31), a(tr, .25, 0, .45, 4.0, 31, 30), a(f - .85, .3, .05, .4, 4.3, 33, 28), dict(t=f, u=.80, v=.46, dist=24, incl=57, giro=6, y=0)]
    E = toma("«lo cuenta como caída» → una barrica baja por el río, se atora en el labio de la cascada, cae tardando demasiado y se hace astillas justo en «caída» → principio 1", "P3C · n.º 3 · frase p3_5", f, cam, L, "#141a1c", 1.6, .66, .06); E["modulos"] = MOD + [AGUA]
    return E, [[B["no"], "«NO SALTES» (ancla tu)"], [tl, "silbido de caída (SFX)"], [tr, "golpe y astillas (SFX) + daño de caída en rojo (ancla barrica)"]]


# ======================================================================================================================
# P4B «Jintha'Alor» (p4_3): cuatro terrazas, veinte trols de un tipo en cada una; cada terraza se da vuelta a mirar; abajo llega un grupo de cinco
B4B = dict(subir=1.50, jintha=2.40, ciudad=3.44, terrazas=4.0, trols=4.82, matar=6.28, ochenta=6.88, veinte=7.60, cada=8.66, hace=10.16, grupo=10.84, fin=12.0)


def p4b():
    B, f = B4B, B4B["fin"]; C = (.630, .745); q = sitio(C); r = np.random.default_rng(48); H = 4 * .72; TR = W + "generic/troll/passivedoodads/"; AP = "world/lordaeron/aeriepeaks/passivedoodads/"
    rel = [[0, 0], [.5, 0], [2.9, H], [f, H]]; op = [[0, 0], [.7, 0], [2.6, 1], [f, 1]]
    L = [dict(tipo="mapa", textura=V + "mapas/interior_4k.jpg", altura=V + "mapas/interior_jintha.png", relieve=rel, segs=900, suavizar=0, falda="#3a2819", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", u=C[0], v=q(0, -.6)[1], radio=9.5, segs=640, alza=.06, roza=.12, pared=WX + "tileset/winterspringgrove/winterspringrock.png", paredTinte="#e2d8cc", paredEscala=.42, tierra=WX + "tileset/winterspringgrove/winterspringrock.png", conFrente=False, escala=1.4, op=op, bulto=.012, hoja="#4a5a30", hoja2="#6c7038", anchoCamino=1.7, caminos=[[q(0, 7), q(0, 4), q(0, 0), q(0, -5)]] + [[q(-3.4, 1.45 - 1.9 * i), q(3.4, 1.45 - 1.9 * i)] for i in range(4)])]
    borde = lambda i: 2.4 - 1.9 * i                                            # la orilla sur de la terraza i (0-3)
    zt = lambda i: [[0, .01], [1.5 + .30 * i, .01], [2.0 + .30 * i, 1.06], [2.15 + .30 * i, 1]]
    for i in range(4):
        for s in (-1, 1):
            L.append(m3(q, TR + "skultikis/skulltiki.glb", s * 3.45, borde(i) - .30, alto=.78, giro=-90, zoom=zt(i), mancha=.35)); L.append(dict(tipo="farol", u=q(s * .82, 0)[0], v=q(0, borde(i) - .20)[1], dy=.30, color="#ff8f3a", int=1.2, dist=2.8, halo=.0040, op=[[0, 0], [B["terrazas"] - .3 + .2 * i, 0], [B["terrazas"] + .1 + .2 * i, 1], [f, 1]]))
    L.append(dict(tipo="fogatas", relieve=True, suave=True, charco=1.7, lenaOculta="B4$|B7$", alto=.50, lena=W + "azeroth/elwynn/passivedoodads/campfire/elwynncampfire.glb", fuegos=[[*q(s * .82, borde(i) - .26), round(B["terrazas"] - .25 + .2 * i, 2)] for i in range(4) for s in (-1, 1)], op=op, semilla=8, vuelve="hogueras que flanquean la escalera"))
    L.append(m3(q, TR + "arch/troll_arch_01.glb", 0, 2.75, ancho=1.7, giro=-90, zoom=zt(0), mancha=.9, oculta="Geoset[67]$")); L.append(m3(q, TR + "arch/troll_arch_02.glb", 0, -5.0, ancho=2.0, giro=-90, zoom=zt(3), mancha=.9, ancla="cima"))
    fir = riega(r, 50, (-10, 10, -10, 6.5), 1.15, (1.2, 2.6), lambda x, z: abs(x) > 4.7 or z < -8.2); mat = riega(r, 90, (-6, 6, 2.7, 6), .4, (.08, .2), lambda x, z: abs(x) > .8, fir, .5)
    L += [dict(tipo="arboles", puntos=pts(q, fir), alto=1.8, semilla=1, op=op, modelos=[alfa(AP + f"trees/aerietree0{k}.glb") for k in (1, 3, 5)] + [alfa(AP + "trees/aeriepeaksfir01.glb")]), dict(tipo="arboles", puntos=pts(q, mat), alto=.14, semilla=2, op=op, modelos=[alfa(AP + f"bushes/aeriepeaksbush0{k}.glb") for k in (1, 2)])]
    tipos = ("rabioso", "cazador_sombras", "bebesangre", "comealmas")
    for i, tp in enumerate(tipos):                                              # de abajo arriba; miran hacia dentro y se dan vuelta terraza por terraza
        tv = B["trols"] + .38 * i; tg = B["veinte"] + .32 * i
        for k in range(20):
            lado, col_, fi = (-1 if k % 2 else 1), (k // 2) % 5, k // 10
            x = lado * (1.05 + .50 * col_ + .20 * fi) + float(r.uniform(-.05, .05)); z = borde(i) - .52 - .52 * fi + float(r.uniform(-.06, .06)); d = float(r.uniform(0, .22)); g0 = 90 + float(r.uniform(-50, 50)); g1 = -90 + (x * 7)
            L.append(m3(q, WX + f"npc_ok/pv_{tp}_vilrama.glb", round(x, 3), round(z, 3), alto=round(.54 * float(r.uniform(.95, 1.06)), 3), mancha=.30, giro=[[0, round(g0, 1)], [round(tv + d, 2), round(g0, 1)], [round(tv + d + .34, 2), round(g1, 1)]], fase=round(float(r.uniform(0, 2)), 2),
                        zoom=[[0, .01], [1.9 + .30 * i + d, .01], [2.3 + .30 * i + d, 1]], anims=[[0, ("EmoteTalk", "Attack1H", "EmoteTalkExclamation", "SpellCastOmni")[(k + i) % 4], round(float(r.uniform(.75, 1.0)), 2)], [round(tv + d, 2), "Ready1H", round(float(r.uniform(.8, 1.1)), 2)], [round(tg + d, 2), "BattleRoar" if (k + i) % 3 else "EmoteRoar", 1.0, False], [round(tg + d + 1.7, 2), "Ready1H", 1.0]], **(dict(ancla=f"terraza{i + 1}") if k == 0 else {}), **(dict(fondo=True) if fi else {})))
    for j, (x, z) in enumerate(((0, 3.75), (-.42, 4.02), (.42, 4.02), (-.80, 4.28), (.80, 4.28))):      # el grupo: cinco, y tan chiquitos
        L.append(m3(q, WX + "npc_ok/" + ("nov_grunt", "trol_explorador_fustamusgo", "grunt_pelea", "pv_tauren_vigia", "trol_ejecutor_furiarena")[j] + ".glb", x, z, alto=(.50, .54, .50, .60, .54)[j], mancha=.32, giro=90, camina=[[B["cada"] + .3, *q(x * 1.2, z + 1.2)], [B["hace"] + .1 + .05 * j, *q(x, z)]], t0=B["cada"] + .3, zoom=[[B["cada"] + .3, .05], [B["cada"] + .6, 1]], fase=.17 * j, vuelve="el grupo de cinco de la Horda", anims=[[0, "Run", 1.05], [B["hace"] + .1 + .05 * j, "Ready1H", 1.0]], **(dict(ancla="grupo") if j == 0 else {})))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#1c2748", horizonte="#d98a5a", abajo="#3a3448", nubes=.5, nubeColor="#e8a888", op=[[0, 0], [1.4, 0], [3.0, 1], [f, 1]])))
    L.append(pro([[0, [-40, 44, 30]], [2.6, [-30, 20, 14]], [f, [-30, 18, 12]]], dict(dir=[.7, .3], fuerza=[[0, .02], [2.6, .05], [f, .05]], vel=1), dict(densidad=[[0, .003], [1.4, .004], [3.0, .016], [f, .016]], base=.0, alto=2.0, dia=.8, color="#a88a90", rayo="#ffc08a", rayos=.7, horizonte=[[0, 0], [1.6, 0], [3.2, .55], [f, .55]], max=70, grumos=.7, g=.6),
                 dict(obturador=.5, apertura=[[0, 6], [4, 5], [f, 5]], foco=1.0, sol=.012), dict(k=.34, umbral=.72, abre=.9), dict(exposicion=[[0, 1.02], [3, 1.16], [f, 1.16]], contraste=1.07, sat=1.0, vineta=.28, grano=.010, sombras="#ccd2f2", luces="#ffe0bc")))
    b = lambda t, z, y, dist, incl, giro, x=0: dict(t=round(t, 2), u=q(x, z)[0], v=q(x, z)[1], dist=dist, incl=incl, giro=giro, y=y)
    h = lambda i: H * i / 4                                                    # altura de la terraza i (1-4)
    cam = [dict(t=0, u=.62, v=.71, dist=34, incl=60, giro=0, y=0), b(B["subir"], 1.6, .2, 15, 46, -8), b(B["jintha"] + .3, 1.9, .9, 8.0, 31, -12), b(B["terrazas"], 1.6, h(1) + .3, 5.6, 28, -10), b(B["trols"] + .2, 1.3, h(1) + .35, 5.0, 28, -4, .2), b(B["trols"] + .9, .1, h(2) + .2, 5.4, 29, 3, .1), b(B["matar"] - .1, -1.6, h(3) + .1, 5.8, 30, 8, -.1), b(B["ochenta"] + .1, -2.4, h(3) + .3, 6.6, 32, 10),
           b(B["veinte"] + .35, -.3, h(2) + .1, 12.6, 38, 8), b(B["cada"] + .5, .1, h(2) - .1, 12.6, 38, 3), b(B["hace"] - .1, 1.3, h(1), 10.4, 35, -6), b(B["grupo"] + .2, 1.9, h(1), 9.4, 33, -17), b(f, 1.9, h(1), 9.2, 33, -19)]
    return toma("«ochenta, veinte de cada tipo» → cuatro terrazas suben del mapa con veinte trols de un tipo en cada una; se dan vuelta a mirar terraza por terraza y abajo llega un grupo de cinco → principio 1", "P4B · n.º 4 Runa del capitán · frase p4_3", f, cam, L, "#140f16", 1.55, .60, .10), \
        [[B["jintha"], "«JINTHA'ALOR» (ancla cima)"], [B["ochenta"], "contador 80"], [B["veinte"], "«20 rabiosos» (ancla terraza1), «20 cazadores de las Sombras» (terraza2, +.32), «20 bebesangres» (terraza3, +.64), «20 comealmas» (terraza4, +.96)"], [B["grupo"], "«GRUPO DE 5» (ancla grupo)"]]


# ======================================================================================================================
# P1A «La garganta y la poción» (p1_1 y casi todo p1_2): de la Cuna se levanta la garganta con sus demonios; él bebe, se vuelve transparente y les
# pasa entre las patas; los demonios olfatean un paso tarde; el precio cae del cielo: la quimera que pasa y cinco plumas de búho
B1A = dict(hyjal=.28, sur=1.84, cuna=2.28, garganta=4.18, demonios=5.38, elite=6.16, sesenta=7.19, evie=9.86, pocion=11.88, pasar=12.60, entre=12.98, ellos=13.24, cinco=15.86, quimera=16.96, plumas=17.78, buho=18.92, fin=19.03)


def p1a():
    B, f = B1A, B1A["fin"]; C = (.590, .845); q = sitio(C); r = np.random.default_rng(19); H = 2.9; WS = "world/kalimdor/winterspring/passivedoodads/"; TS = WX + "tileset/winterspringgrove/"
    rel = [[0, 0], [2.0, 0], [4.3, H], [f, H]]; op = [[0, 0], [2.2, 0], [4.0, 1], [f, 1]]; eje = lambda z: .35 * math.sin(z * .55); ap = lambda t: [[0, .01], [t, .01], [t + .5, 1.05], [t + .62, 1]]
    L = [dict(tipo="mapa", textura=V + "mapas/cuna_invierno_4k.jpg", altura=V + "mapas/cuna_garganta.png", relieve=rel, segs=640, suavizar=0, falda="#3a2819", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", u=C[0], v=C[1], radio=9.5, segs=300, tierra=TS + "winterspringsnowsolid.png", conFrente=False, escala=1.7, op=op, bulto=.03, hoja="#a9bdd6", hoja2="#d8e4f2", anchoCamino=.9, caminos=[[q(eje(z), z) for z in (-8, -5, -2.5, 0, 2.5, 5, 8)]])]
    dpared = lambda x, z: abs(x - eje(z))
    Image.MAX_IMAGE_PIXELS = None; AL = np.asarray(Image.open("C:/FabricaAnimaciones" + V + "mapas/cuna_garganta.png")).astype(float); AL = AL / AL.max() * H
    piso = lambda x, z: float(AL[int(q(x, z)[1] * AL.shape[0]), int(q(x, z)[0] * AL.shape[1])]); llano = lambda x, z: max(k := [piso(x + a, z + b) for a in (-.3, 0, .3) for b in (-.3, 0, .3)]) - min(k) < .22      # en la ladera las rocas anchas quedaban en el aire
    arb = riega(r, 34, (-9, 9, -9, 7), 1.35, (1.5, 2.9), lambda x, z: dpared(x, z) > 3.3 and not (z > 2.5 and abs(x) < 5)); roc = riega(r, 40, (-4, 4, -7, 4), .62, (.25, .70), lambda x, z: 1.35 < dpared(x, z) < 2.4 and llano(x, z)); che = riega(r, 40, (-1.6, 1.6, -6, 4), .5, (.05, .14), lambda x, z: .75 < dpared(x, z) < 1.4 and z < 1.2)
    L += [dict(tipo="arboles", puntos=pts(q, arb), alto=2.2, semilla=1, op=op, modelos=[alfa(WS + f"winterspringtrees/winterspringtree0{k}.glb") for k in (1, 2, 3)] + [alfa(WS + "trees/newwinterspringtree01.glb")]), dict(tipo="arboles", puntos=pts(q, roc + che), alto=.5, semilla=2, op=op, modelos=[WX + WS + f"rocks/winterspringrock0{k}.glb" for k in (4, 5)]), dict(tipo="luz_fina", margen=.05)]
    # los demonios patrullan; cuando él ya pasó, cada uno se da vuelta hacia donde estuvo
    t0, zi, zf = B["pasar"] - .15, -3.05, 2.2; tp = lambda z: t0 + (z - zi) / (zf - zi) * (B["cinco"] - .1 - t0)
    DM = [("demonio_hederine", -.62, -1.85, .84), ("demonio_hederine", .72, -.95, .88), ("manaacechador_hederine", -.58, -.10, .40), ("demonio_hederine", -.68, .85, .86), ("manaacechador_hederine", .70, .65, .42), ("demonio_hederine", .74, 1.35, .84)]
    for i, (n, x, z, al) in enumerate(DM):
        x += eje(z); sg = 1 if x < eje(z) else -1; ta = B["demonios"] - .75 + .16 * i; tx = tp(z) + .42; g0 = 0 if sg > 0 else 180; g2 = -90 - sg * 14
        an = [[0, "Walk", .9], [tx, "AttackUnarmed" if n[0] == "m" else "Stand", .9, n[0] != "m"], [tx + 1.3, "Walk", .8], [B["quimera"] + .1 * i, "Stand", 1.0]]
        L.append(m3(q, WX + f"npc_ok/pv_{n}.glb", x, z, alto=al, mancha=al * .75, zoom=ap(ta), ancla=f"demonio{i + 1}", giro=[[0, g0], [tx - .1, g0], [tx + .3, g2], [f, g2]] if i % 2 else [[0, -90], [tx - .1, -90], [tx + .3, g2 + sg * 40], [tx + .9, g2]],
                    camina=[[ta, *q(x - sg * .16, z - .10)], [B["evie"], *q(x, z)], [B["pocion"], *q(x - sg * .10, z + .04)]], anims=an))
    zs = [[0, .01], [8.35, .01], [8.75, 1]]; tb = B["pocion"] + .28; cam_ = [[8.35, *q(eje(-4.7), -4.7)], [B["evie"] - .4, *q(eje(zi), zi)], [t0, *q(eje(zi), zi)]] + [[round(tp(z), 2), *q(eje(z) + .10 * math.sin(z * 2.2), z)] for z in (-2.2, -1.4, -.5, .3, 1.2, zf)]
    pj = m3(q, V + "modelos/guardia_extra.glb", eje(zi), zi, alto=.42, mancha=.27, camina=cam_, giro=-90)
    L.append({**pj, "t0": 8.35, "t1": tb, "zoom": zs, "ancla": "tu", "vuelve": "el protagonista del video", "anims": [[0, "Run", 1.0], [B["evie"] - .4, "Stand"], [B["pocion"] - .75, "WAStandDrink", 1.3]]})
    L.append({**pj, "t0": tb, "vuelve": "el mismo, ya transparente", "mancha": .24, "sombraSol": False, "ancla": "invisible", "espectral": dict(color="#6fb4ea", borde="#a9dcff", int=.62, op=.70), "anims": [[0, "Stand"], [t0, "Run", 1.0], [B["cinco"] - .1, "Stand"], [B["buho"] - .1, "EmoteNo", 1.0, False]]})
    PB = (eje(zi) + .24, zi + .20); MB = (eje(zi) - .075, zi + .075); L.append(dict(tipo="pocion", sigue=[[0, *q(*PB)], [B["pocion"] - .55, *q(*PB)], [B["pocion"] - .12, *q(*MB)]], alto=.10, mano=["HandR", round(B["pocion"] - .50, 2), round(B["pocion"] - .22, 2)], y=[[0, 0], [B["pocion"] - .55, 0], [B["pocion"] - .12, .285]], tumba=[[B["pocion"] - .40, 0], [B["pocion"] - .05, -105]], zoom=[[0, .01], [B["evie"] + .1, .01], [B["evie"] + .4, 1.15], [B["evie"] + .55, 1], [tb - .16, 1], [tb, .01]], ancla="pocion"))
    L.append(dict(tipo="velado", color="#3f8fff", borde="#12409c", op=[.80, .96], propia=1.8)); L.append(dict(tipo="remolino", sitios=[[*q(eje(zi), zi), round(tb - .30, 2)]], radio=.16, alto=.52, dur=.95, n=700, tam=.018, color="#9fe8d8"))
    zq = .75; L.append(m3(q, WX + "npc_ok/pv_quimera.glb", 0, zq, alto=.72, mancha=.6, giro=-24, ancla="quimera", t0=B["cinco"] - .3, t1=B["plumas"] + .15, zoom=[[0, 1]], camina=[[B["cinco"] - .3, *q(-3.0, zq - 1.2)], [B["cinco"] + .5, *q(-1.2, zq - .5)], [B["quimera"] + .3, *q(.9, zq + .4)], [B["plumas"] + .15, *q(3.2, zq + 1.4)]], dy=[[B["cinco"] - .3, 1.1], [B["cinco"] + .5, .40], [B["quimera"] + .3, .36], [B["plumas"] + .15, 1.5]], anims=[[0, "Run", 1.0]]))
    L.append(dict(tipo="plumas", sitios=[[*q(eje(zf) + x, zf + z), round(B["plumas"] - 1.0 + .22 * i, 2)] for i, (x, z) in enumerate(((-.62, .26), (.40, .42), (-.22, .55), (.72, .18), (.10, .30)))], alto=1.5, dur=1.55, largo=.27, piso=.05, ancla="pluma"))
    L.append(dict(tipo="nevada", u=C[0], v=C[1], ancho=9, alto=4.4, hondo=10, n=1500, tam=.024, op=[[0, 0], [3.4, 0], [4.6, .85], [f, .85]], viento=[.35, .18]))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#2c4a80", horizonte="#b9cfe8", abajo="#5a6e94", nubes=.5, nubeColor="#e6f0ff", op=[[0, 0], [2.8, 0], [4.4, 1], [f, 1]])))
    L.append(pro([[0, [-40, 44, 30]], [4.0, [-20, 30, -24]], [f, [-20, 30, -24]]], dict(dir=[.9, .3], fuerza=[[0, .02], [4, .06], [f, .06]], vel=1.2), dict(densidad=[[0, .003], [2.6, .004], [4.6, .024], [f, .024]], base=.05, alto=1.1, dia=.8, color="#a9c2e4", rayo="#e8f2ff", rayos=.8, horizonte=[[0, 0], [2.8, 0], [4.6, .6], [f, .6]], max=70, grumos=.8, g=.6),
                 dict(obturador=.5, apertura=[[0, 6], [6, 5], [B["evie"], 3.8], [B["pasar"], 5], [f, 4.5]], foco=1.0, sol=.010), dict(k=.30, umbral=.80, abre=.8), dict(exposicion=[[0, 1.02], [4.4, .90], [f, .90]], contraste=1.07, sat=.98, vineta=.28, grano=.010, sombras="#c6d6ff", luces="#f6f2ff")))
    b = camara(q); s_ = lambda t: zi + (zf - zi) * (t - t0) / (B["cinco"] - .1 - t0)
    cam = [dict(t=0, u=.55, v=.62, dist=52, incl=62, giro=0, y=0), dict(t=B["sur"], u=.585, v=.80, dist=26, incl=58, giro=0, y=0), b(B["garganta"], .1, .3, 12.5, 42, 9, .3), b(B["demonios"] + .1, .1, .35, 5.6, 29, 5, .42), b(B["elite"] + .2, eje(1) - .35, 1.0, 3.2, 27, -8, .46), b(8.0, eje(0), -.1, 3.6, 27, -14, .42),
           b(B["evie"], eje(zi) + .05, zi + .05, 2.3, 27, -8, .28), b(B["pocion"] - .2, eje(zi) + .05, zi, 1.75, 27, 3, .30), b(t0 + .1, eje(zi), zi + .15, 2.1, 28, 9, .30)] + \
          [b(tp(z), eje(z) * .8, z + .15, 2.7, 30, g, .32) for z, g in ((-1.2, 10), (.4, 4), (1.7, -3))] + [b(B["cinco"] + .5, .10, 1.2, 5.3, 27, -8, 1.12), b(B["quimera"] + .2, .25, 1.3, 5.2, 27, -10, 1.10), b(B["plumas"] + .4, eje(zf) + .05, zf + .15, 2.5, 30, -5, .26), b(f, eje(zf) + .05, zf + .18, 2.2, 31, -2, .22)]
    E = toma("«una poción para pasar entre ellos» → bebe, se vuelve transparente y cruza la garganta entre las patas de los demonios, que se dan vuelta un paso tarde; el precio llega del cielo: la quimera y cinco plumas → principio 1", "P1A · n.º 1 Morral postal de Hyjal · p1_1 y p1_2 (suelta 4 s antes)", f, cam, L, "#10151f", 1.5, .66, .02); E["modulos"] = MOD + [NIEVE, V + "capas_viaje.js"]
    return E, [[B["hyjal"], "«MONTE HYJAL ↓ al sur» sobre el mapa"], [B["elite"], "«ÉLITE · NIVEL 60» (ancla demonio4)"], [B["evie"], "tarjeta EVIE WHIRLBREW, 60.8, 37.8 (no hay modelo suyo: la botella lleva el momento; ancla pocion)"], [B["pasar"], "pasos en la nieve (SFX)"], [B["cinco"], "«5 pieles de quimera» (ancla quimera)"], [B["plumas"], "«5 plumas de búho» (ancla pluma2)"]]


TOMAS_D = [("P8A", p8a), ("P3C", p3c), ("P4B", p4b), ("P1A", p1a)]
