# -*- coding: utf-8 -*-
"""Tomas de campo de wow_premios_viaje (Gavilán, 21-dic): P8B la cima de Sarilus · P7C la carrera · P7A las ocho rocas · P6B la sombra · P2C la mesa
entre orcos dormidos. Las llama tomas.py; segundos locales con `python palabras.py <T>`."""
import math

import numpy as np
from con_alfa import alfa, criatura

V = "/videos/wow_premios_viaje/atlas/"
WX = "/videos/_kit_atlas3d/wx/"
W = WX + "world/"
D = 100 * 2732 / 4096
MOD = ["/nucleo/atlas3d/capas_pro.js", V + "capas_premios.js", V + "capas_campo.js"]
GU, GR = V + "modelos/guardia_botas.glb", WX + "npc_ok/nov_grunt.glb"
lejos = lambda x, z, L, s: all((x - a) ** 2 + (z - b) ** 2 > s * s for a, b, *_ in L)


def sitio(c):
    return lambda dx, dz: [round(c[0] + dx / 100, 5), round(c[1] + dz / D, 5)]


def riega(r, n, caja, sep, alto, vale, otros=(), so=.8, vueltas=6000):
    """siembra n puntos (x, z, alto, giro) en la caja, separados entre sí y de los otros"""
    L = []
    for _ in range(vueltas):
        if len(L) >= n: break
        x, z = r.uniform(caja[0], caja[1]), r.uniform(caja[2], caja[3])
        if vale(x, z) and lejos(x, z, L, sep) and lejos(x, z, otros, so): L.append((x, z, round(float(r.uniform(*alto)), 3), int(r.integers(360))))
    return L


def pro(sol, viento, niebla, lente, bloom, color, nubes=.10, ao=.55, aoRadio=.22):
    return dict(tipo="pro", muestras=24, sombraNubes=nubes if isinstance(nubes, list) else [[0, nubes], [99, nubes]], sol=sol if isinstance(sol[0], list) else [[0, sol], [99, sol]], viento=viento, niebla=niebla, lente=lente, bloom=bloom, ao=ao, aoRadio=aoRadio, color=color)


def toma(estrella, nota, f, cam, L, fondo="#1a130b", sol=1.55, relleno=.64, tinte=.08):
    return dict(estrella=estrella, _nota=nota, ancho=1920, alto=1080, fps=30, de=0, a=f, modulos=MOD, fondo=fondo, near=.03, far=600, desenfoque=6, sombra=dict(min=4), ambientacion=dict(sol=sol, relleno=relleno, solTinte=tinte), camara=cam, capas=L)


# ======================================================================================================================
# P6B «Ni una sola pregunta» (final de p6_2 y p6_3): Krolg y el disfrazado, de perfil junto a la hoguera; al bajar la vista, la sombra que hace
# la luna sigue siendo la del humano con su vara… y la sombra se ríe
B6B = dict(suyos=.56, hombre=1.78, mira=2.64, cree=3.82, da=4.84, trabajo=5.10, ni=5.80, sola=6.68, pregunta=7.08, fin=8.47)


def p6b():
    B, f = B6B, B6B["fin"]
    C = (.5090, .7510); q = sitio(C); r = np.random.default_rng(23); AS = "world/kalimdor/ashenvale/passivedoodads/"
    sale = [[0, 1], [f - .85, 1], [f - .35, 0]]; zs = [[0, 1], [f - .85, 1], [f - .4, .01]]
    L = [dict(tipo="mapa", textura=V + "mapas/vallefresno_4k.jpg", segs=8, falda="#3a2819", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", decorado=True, u=C[0], v=q(0, -1)[1], radio=11, segs=230, tierra=WX + "tileset/ashenvale/ashenvaledirt.png", conFrente=False, escala=1.5, op=sale, caminos=[[q(-7, .4), q(-3, .15), q(0, .1), q(3, -.2), q(7, -.9)]], anchoCamino=1.5, bulto=.025, hoja="#4a4560", hoja2="#6b7550")]
    gig = riega(r, 30, (-8, 8, -10, -2.6), 1.6, (3.2, 4.6), lambda x, z: True)
    med = riega(r, 26, (-6, 6, -7, -1.7), 1.0, (1.0, 1.7), lambda x, z: abs(x) > 1.6 or z < -2.8, gig)
    baj = riega(r, 170, (-3.6, 3.6, -3, 1.5), .16, (.05, .13), lambda x, z: abs(x) > 1.35 or z < -1.0)
    pt = lambda Q: [q(x, z) + [a, g] for x, z, a, g in Q]
    L += [dict(tipo="arboles", puntos=pt(gig), alto=4.0, semilla=1, op=sale, modelos=[alfa(AS + "ashenvaletrees/ashenvaletree02.glb"), alfa(AS + "ashenvaletrees/ashenvaletree01.glb")]),
          dict(tipo="arboles", puntos=pt(med), alto=1.5, semilla=2, op=sale, modelos=[alfa(AS + f"ashenvaletrees/ashenvaletree0{k}.glb") for k in (3, 4)]),
          dict(tipo="arboles", puntos=pt(baj), alto=.1, semilla=3, op=sale, medida="mayor", modelos=[alfa(AS + "bush/ashenvaleplantstardust.glb"), alfa(AS + "ashenvaletrees/ashenvaletree05.glb")])]
    # campamento: dos tiendas al fondo y la hoguera, detrás de ellos
    FT = W + "kalimdor/winterspring/passivedoodads/furbolgtent/"
    L.append(dict(tipo="modelo", gltf=W + "azeroth/elwynn/passivedoodads/campfire/elwynncampfire.glb", u=q(0, -.62)[0], v=q(0, -.62)[1], ancho=.42, zoom=zs, mancha=.5))
    L.append(dict(tipo="farol", u=q(0, -.62)[0], v=q(0, -.62)[1], dy=.16, color="#ff9a45", int=1.1, dist=2.6, halo=.004, op=sale))
    k = dict(tipo="modelo", gltf=criatura("pv_krolg", "skin|stuff"), alto=.66, zoom=zs, t1=f - .35)
    L.append({**k, "u": q(-.52, 0)[0], "v": C[1], "mancha": .42, "ancla": "krolg", "camina": [[B["hombre"] + .05, *q(-.80, -.10)], [B["mira"] - .05, *q(-.50, 0)]],
              "anims": [[0, "Stand"], [B["hombre"] + .05, "Walk", 1.0], [B["mira"] - .05, "Ready1H", .8], [B["cree"] - .05, "EmoteTalk", 1.0], [B["da"] - .1, "SpellCastDirected", .55, False], [B["ni"], "Stand"]]})
    # el disfrazado: se ve fúrbolg, pero su sombra es la del humano (mismo sitio y mismo rumbo)
    x0 = .50; ll = [[-.4, *q(1.55, .22)], [B["suyos"] + .5, *q(x0, .04)]]
    L.append({**k, "u": ll[1][1], "v": ll[1][2], "camina": ll, "mancha": .30, "ancla": "disfrazado", "sombraSol": False, "posa": "se queda tieso para que no lo descubran: es el chiste", "anims": [[0, "Walk", 1.1], [ll[1][0], "Stand"], [B["da"] + .2, "Ready1H", .8], [B["ni"], "Stand"]]})
    L.append(dict(tipo="modelo", gltf=V + "modelos/guardia_vara.glb", u=ll[1][1], v=ll[1][2], camina=ll, alto=.52, mancha=False, soloSombra=True, posa="la sombra calca al que está tieso", zoom=zs, t1=f - .35, vuelve="la sombra del protagonista", anims=[[0, "Walk", 1.1], [ll[1][0], "Stand"], [B["ni"] + .35, "EmoteLaugh", 1.0]]))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#0f1836", horizonte="#5a78a8", abajo="#1a2036", nubes=.3, nubeColor="#a9bfe0", op=[[0, 1], [f - .9, 1], [f - .5, 0]])))
    L.append(pro([[0, [-9, 25, -34]], [f - .9, [-9, 25, -34]], [f, [-40, 40, 26]]], dict(dir=[.6, .4], fuerza=[[0, .04], [f, .04]], vel=1), dict(densidad=[[0, .034], [f - 1.0, .034], [f - .4, .004]], base=.05, alto=1.0, dia=.5, color="#7c93bd", rayo="#d4e4ff", rayos=.9, horizonte=[[0, .5], [f - 1.0, .5], [f - .5, 0]], max=60, grumos=.7, g=.6),
                 dict(obturador=.5, apertura=[[0, 3.4], [B["ni"], 4.5], [f, 6]], foco=1.0, sol=.010), dict(k=.32, umbral=.72, abre=.9), dict(exposicion=[[0, 1.28], [f - .9, 1.28], [f, 1.0]], contraste=1.05, sat=1.0, vineta=.28, grano=.010, sombras="#cfdcff", luces="#fff0dc")))
    b = lambda t, x, z, dist, incl, giro, y: dict(t=round(t, 2), u=q(x, z)[0], v=q(x, z)[1], dist=dist, incl=incl, giro=giro, y=y, sobre=y)
    cam = [b(0, .05, 0, 2.4, 27, 7, .34), b(B["hombre"], .02, 0, 2.15, 27, 4, .35), b(B["cree"], -.04, 0, 1.95, 27, 1, .36), b(B["ni"] - .1, 0, 0, 1.9, 27, -2, .35), b(B["sola"], .16, .42, 1.95, 41, -4, .10), b(f - .95, .18, .44, 1.85, 42, -5, .09),
           dict(t=f - .05, u=.507, v=.74, dist=15, incl=57, giro=0, y=0), dict(t=f, u=.507, v=.74, dist=15.4, incl=57, giro=0, y=0)]
    return toma("«ni una sola pregunta» → Krolg ve a un fúrbolg y le da trabajo; al bajar la vista, la sombra del «fúrbolg» es la de un humano con su vara, y se está riendo → principio 1", "P6B · n.º 6 Réplica de la vara de Dartol · final de p6_2 y p6_3", f, cam, L, "#0e1420", 1.5, .66, .02), \
        [[B["mira"], "placa KROLG (ancla krolg)"], [B["trabajo"], "nota de encargo entre los dos (ancla disfrazado)"], [B["sola"], "silencio; risa corta de humano (SFX)"]]


# ======================================================================================================================
# P7C «Catorce a diez» (p7_0): un guardia y un orco corren parejos por el cañón; al apretar, el guardia se dispara: cada paso igual clava un
# banderín, y cuando él lleva catorce el orco lleva diez = 40 % más rápido
B7C = dict(facciones=.66, treinta=2.08, cronometro=3.56, aprietas=5.74, corres=6.72, cuarenta=7.30, rapido=8.74, diez=9.62, fin=11.59)


def p7c():
    B, f = B7C, B7C["fin"]; C = (.3650, .5300); q = sitio(C); r = np.random.default_rng(41)
    d, p = (.88, .475), (-.475, .88); T, VN, PASO = B["aprietas"], 1.25, .60
    en = lambda s, l: q(d[0] * s + p[0] * l, d[1] * s + p[1] * l); LG, LO, tf = .30, -.30, f - .35
    L = [dict(tipo="mapa", textura=V + "mapas/inhospitas_4k.jpg", segs=8, falda="#3a2819", quema=.9, sat=.95)]
    op = [[0, 1], [f - 1.0, 1], [f - .4, 0]]; ej = lambda x, z: (x * d[0] + z * d[1], x * p[0] + z * p[1])
    L.append(dict(tipo="suelo_vivo", decorado=True, u=q(.5, 0)[0], v=C[1], radio=13, segs=230, tierra=WX + "tileset/thebadlands/badlandsdirtredlighter.png", conFrente=False, escala=1.7, op=op, caminos=[[en(s, 0) for s in (-11, -7, -3, 1, 5, 9, 12)]], anchoCamino=1.6, alza=.10, bulto=.03, hoja="#8a4a2a", hoja2="#a86a3c"))
    BL = "world/khazmodan/badlands/passivedoodads/"
    par = riega(r, 40, (-12, 12, -11, 7), 1.25, (1.5, 3.1), lambda x, z: -6.5 < ej(x, z)[1] < -1.9)
    cer = riega(r, 9, (-12, 12, -6, 9), 2.1, (.35, .75), lambda x, z: 2.0 < ej(x, z)[1] < 4.2)
    mat = riega(r, 120, (-10, 10, -7, 7), .42, (.15, .33), lambda x, z: .95 < abs(ej(x, z)[1]) < 3.4, par, .7)
    pt = lambda Q: [q(x, z) + [a, g] for x, z, a, g in Q]
    L += [dict(tipo="arboles", puntos=pt(par + cer), alto=2.0, semilla=1, op=op, modelos=[WX + BL + f"rocks/badlandsrock0{k}.glb" for k in (2, 4, 6)]),
          dict(tipo="arboles", puntos=pt(mat), alto=.18, semilla=2, op=op, modelos=[alfa(BL + f"bushes/badlandsshrub0{k}.glb") for k in (1, 2, 5, 7)] + [alfa(BL + f"cactus/badlandscactus_{k}.glb") for k in (2, 5, 9)])]
    zs = [[0, 1], [f - .95, 1], [f - .45, .01]]
    base = dict(tipo="modelo", mancha=.32, zoom=zs, t1=tf, dy=.094); L.append(dict(tipo="luz_fina"))
    sA = lambda t: VN * (t - T)
    L.append({**base, "gltf": GU, "alto": .50, "ancla": "guardia", "camina": [[-.6, *en(sA(-.6), LG)], [T, *en(0, LG)], [tf, *en(1.4 * VN * (tf - T), LG)]], "u": C[0], "v": C[1], "vuelve": "el protagonista del video", "anims": [[0, "Run", 1.0], [T, "Run", 1.45]]})
    L.append({**base, "gltf": GR, "alto": .53, "ancla": "orco", "camina": [[-.6, *en(sA(-.6), LO)], [tf, *en(VN * (tf - T), LO)]], "u": C[0], "v": C[1], "anims": [[0, "Run", 1.0]]})
    bA, bH = [], []
    for i in range(1, 15):                                                      # mismos pasos, dos relojes
        bA.append([*en(i * PASO, LG + .42), round(T + i * PASO / (1.4 * VN), 2)])
        if i <= 10: bH.append([*en(i * PASO, LO - .42), round(T + i * PASO / VN, 2)])
    L += [dict(tipo="banderines", puntos=bA, alto=.50, color="#1f4fa8", borde="#f0c75e", giro=8, op=zs), dict(tipo="banderines", puntos=bH, alto=.50, color="#a81e18", borde="#1c1412", giro=8, op=zs, vuelve="el conteo del otro corredor (14 contra 10)")]
    L.append(dict(tipo="polvo", u=en(-.05, LG)[0], v=en(-.05, LG)[1], radio=.0035, n=70, t0=T, dur=.3, tam=.34, vel=.9, sube=.5, vida=1.1, color="#e0a878", trozos=0))
    t = T + .12
    while t < f - 1.0:                                                         # la estela del que va más rápido
        s = 1.4 * VN * (t - T) - .12; L.append(dict(tipo="polvo", u=en(s, LG)[0], v=en(s, LG)[1], radio=.0014, n=16, t0=round(t, 2), dur=.14, tam=.24, vel=.35, sube=.34, vida=.95, color="#dba273", trozos=0, semilla=int(t * 50))); t += .20
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#4f8fd0", horizonte="#f6c892", abajo="#a8683c", nubes=.35, nubeColor="#fff0d8", op=[[0, 1], [f - 1.1, 1], [f - .6, 0]])))
    L.append(pro([[0, [-30, 30, -26]], [f - 1.0, [-30, 30, -26]], [f, [-40, 40, 26]]], dict(dir=[-.8, -.3], fuerza=[[0, .04], [f, .05]], vel=1.2), dict(densidad=[[0, .022], [f - 1.1, .020], [f - .4, .004]], base=.0, alto=.9, dia=1.0, color="#e0a676", rayo="#ffd9a0", rayos=.7, horizonte=[[0, .55], [f - 1.1, .55], [f - .6, 0]], max=60, grumos=.7, g=.6),
                 dict(obturador=.6, apertura=[[0, 4], [T + 1, 5], [f, 6]], foco=1.0, sol=.012), dict(k=.26, umbral=.78, abre=.8), dict(exposicion=1.06, contraste=1.07, sat=1.02, vineta=.26, grano=.010, sombras="#e2d6ea", luces="#ffe6c4")))
    def b(t, s, l, dist, incl, giro, y, izq=0):
        g = math.radians(giro); x, z = d[0] * s + p[0] * l - izq * math.cos(g), d[1] * s + p[1] * l + izq * math.sin(g)
        return dict(t=round(t, 2), u=q(x, z)[0], v=q(x, z)[1], dist=dist, incl=incl, giro=giro, y=y, sobre=y)
    cam = [b(t_, sA(t_) + .1, 0, 2.45, 27, 26, .26, .55) for t_ in (0, 1.9, 3.8)] + [b(T - .1, sA(T - .1) + .1, .1, 2.5, 27, 24, .27, .40), b(T + .9, 1.45, .1, 3.1, 31, 14, .24), b(B["cuarenta"] + .3, 2.75, 0, 4.4, 41, 6, .15), b(B["rapido"], 4.3, 0, 6.4, 50, 0, .1), b(f - 1.05, 5.1, 0, 7.6, 55, -3, .05),
           dict(t=f - .05, u=.41, v=.55, dist=19, incl=59, giro=0, y=0), dict(t=f, u=.41, v=.55, dist=19.4, incl=59, giro=0, y=0)]
    return toma("«un cuarenta por ciento más rápido» → los dos dan los mismos pasos y clavan un banderín en cada uno: cuando el guardia lleva catorce, el orco lleva diez → principio 1", "P7C · n.º 7 Cronómetro ingenioso · frase p7_0", f, cam, L, sol=1.7, relleno=.62, tinte=.12), \
        [[B["facciones"], "escudos de las dos facciones (anclas guardia y orco)"], [T, "clic del cronómetro (SFX) + ícono real (ancla guardia)"], [B["cuarenta"], "«+40 %» (ancla guardia)"], [B["diez"], "«10 s»"]]


# ======================================================================================================================
# P7A «Las ocho misiones» (p7_2): un solo sitio del mapa; ocho rocas salen en corro, una por misión; Lotwil señala y las ocho se levantan: son elementales
B7A = dict(sitio=1.68, inhospitas=3.52, ocho=5.20, lotwil=6.42, estudiar=8.36, elementales=9.14, roca=10.02, decidido=11.08, estudies=12.0, tu=12.58, fin=13.63)


def p7a():
    B, f = B7A, B7A["fin"]; C = (.2620, .4560); q = sitio(C); r = np.random.default_rng(52); BL = "world/khazmodan/badlands/passivedoodads/"
    op = [[0, 0], [2.6, 0], [3.8, 1]]
    L = [dict(tipo="mapa", textura=V + "mapas/inhospitas_4k.jpg", segs=8, falda="#3a2819", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", u=C[0], v=q(0, -.8)[1], radio=9, segs=230, tierra=WX + "tileset/thebadlands/badlandsdirt.png", conFrente=False, escala=1.5, op=op, caminos=[[q(-7, 1.6), q(-3, .7), q(-.8, .1), q(.6, .3), q(3, 1.2), q(7, 1.6)]], anchoCamino=1.3, bulto=.03, hoja="#8a4a2a", hoja2="#a86a3c")]
    ce = [[0, 0], [2.7, 0], [3.7, 1]]; pt = lambda Q: [q(x, z) + [a, g] for x, z, a, g in Q]
    par = riega(r, 24, (-8, 8, -8.5, -2.9), 1.5, (1.1, 2.6), lambda x, z: True); lad = riega(r, 6, (-7, 7, -2.5, 1.2), 1.6, (.6, 1.3), lambda x, z: abs(x) > 3.3)
    mat = riega(r, 90, (-5.5, 5.5, -4.5, 2.2), .40, (.08, .28), lambda x, z: math.hypot(x - .15, z) > 2.25, par + lad, .8)
    L += [dict(tipo="arboles", puntos=pt(par + lad), alto=1.8, semilla=1, op=ce, modelos=[WX + BL + f"rocks/badlandsrock0{k}.glb" for k in (2, 4, 6)]),
          dict(tipo="arboles", puntos=pt(mat), alto=.18, semilla=2, op=ce, modelos=[alfa(BL + f"bushes/badlandsshrub0{k}.glb") for k in (1, 2, 5, 7)] + [alfa(BL + f"cactus/badlandscactus_{k}.glb") for k in (2, 5, 9)])]
    # el campamento del enano: carro hundido y banderola de cobra detrás
    L.append(dict(tipo="modelo", gltf=WX + BL + "wagon/badlandssunkenwagon.glb", u=q(-2.3, -1.7)[0], v=q(0, -1.7)[1], alto=.70, giro=30, mancha=.9, t0=2.7, zoom=[[2.7, .01], [3.5, 1]]))
    pj, lo = (.42, .30), (-.72, -.38); ang = math.degrees(math.atan2(-(pj[1] - lo[1]), pj[0] - lo[0]))         # rumbo de Lotwil hacia el aventurero
    L.append(dict(tipo="modelo", gltf=WX + "npc_ok/pv_lotwil.glb", u=q(*lo)[0], v=q(*lo)[1], alto=.40, mancha=.32, ancla="lotwil", t0=3.0, zoom=[[3.0, .01], [3.7, 1]], giro=[[3, -75], [B["decidido"], -75], [B["decidido"] + .45, ang], [f, ang]],
                  anims=[[0, "Stand"], [B["lotwil"], "EmoteSalute", 1.0, False], [B["estudiar"] - .3, "EmoteTalk", 1.0], [B["elementales"], "EmoteCheer", 1.0], [B["decidido"], "EmoteTalk", 1.0], [B["estudies"] - .25, "EmotePoint", 1.1]]))
    L.append(dict(tipo="modelo", gltf=GU, u=q(*pj)[0], v=q(*pj)[1], alto=.50, mancha=.30, ancla="tu", t0=3.0, zoom=[[3.0, .01], [3.7, 1]], giro=[[3, ang + 180 - 22], [B["tu"], ang + 180 - 22], [B["tu"] + .30, -95], [f, -80]], vuelve="el protagonista del video",
                  anims=[[0, "Stand"], [4.0, "EmoteTalkQuestion", 1.0, False], [5.6, "Stand"], [B["lotwil"] + .4, "EmoteBow", 1.0, False], [B["estudiar"], "EmoteYes", 1.0], [B["decidido"] + .3, "Stand"], [B["tu"] - .05, "EmoteTalkQuestion", 1.2, False], [B["tu"] + .5, "Ready1H", 1.3]]))
    for i in range(8):                                                          # ocho rocas en corro alrededor de él; el lado de la cámara queda libre
        a = math.radians(52 + i * 256 / 7); x, z = .21 + 2.07 * math.sin(a), .12 + 1.62 * math.cos(a)                     # 0° = cámara: del 52° al 308°
        if math.hypot(x - lo[0], z - lo[1]) < .75: x -= .45; z -= .45
        t, tl = B["ocho"] - .10 + i * .115, B["decidido"] + .52 + i * .055; gi = math.degrees(math.atan2(-(pj[1] - z), pj[0] - x)); te = [[tt + j * .07 + (i % 3) * .05, .022 * (j % 2)] for tt in (B["elementales"], B["roca"], B["decidido"] + .2) for j in range(7)]
        L.append(dict(tipo="modelo", gltf=WX + BL + f"rocks/badlandsrock0{(1, 4, 6, 2, 6, 1, 4, 2)[i]}.glb", u=q(x, z)[0], v=q(x, z)[1], alto=.50, giro=i * 47, mancha=.6, t0=round(t, 2), t1=round(tl + .18, 2), dy=[[t, -.55], [t + .22, .06], [t + .32, 0]] + [[round(a_, 2), b_] for a_, b_ in te], zoom=[[tl, 1], [tl + .16, .02]], ancla=f"roca{i + 1}"))
        L.append(dict(tipo="polvo", u=q(x, z)[0], v=q(x, z)[1], radio=.0030, n=22, t0=round(t, 2), dur=.2, tam=.26, vel=.45, sube=.35, vida=.8, color="#d79a68", trozos=6, semilla=i + 1))
        L.append(dict(tipo="modelo", gltf=WX + "npc_ok/pv_elemental_roca.glb", u=q(x, z)[0], v=q(x, z)[1], alto=1.0, giro=round(gi, 1), mancha=.8, t0=round(tl, 2), dy=[[tl, -.95], [tl + .30, .07], [tl + .42, 0]], anims=[[tl, "AttackUnarmed" if i % 2 else "SpellCastOmni", 1.1, False], [tl + 1.1, "Walk", .8]]))
        L.append(dict(tipo="polvo", u=q(x, z)[0], v=q(x, z)[1], radio=.0045, n=34, t0=round(tl, 2), dur=.25, tam=.34, vel=.6, sube=.55, vida=.95, color="#d79a68", trozos=12, semilla=i + 20))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#4a86cc", horizonte="#f2cfa0", abajo="#a8683c", nubes=.3, nubeColor="#fff4e2", op=[[0, 0], [2.8, 0], [3.6, 1]])))
    L.append(pro([[0, [-40, 52, 30]], [2.6, [-40, 52, 30]], [4.0, [-26, 46, 22]], [f, [-26, 46, 22]]], dict(dir=[.8, -.2], fuerza=[[0, .02], [4, .05], [f, .05]], vel=1.1), dict(densidad=[[0, .003], [2.6, .003], [3.8, .013], [f, .013]], base=.0, alto=.9, dia=1.0, color="#e6b48a", rayo="#ffe6c0", rayos=.35, horizonte=[[0, 0], [2.8, 0], [3.8, .55]], max=60, grumos=.6, g=.55),
                 dict(obturador=.5, apertura=[[0, 6], [3.8, 5], [f, 5]], foco=1.0, sol=.010), dict(k=.22, umbral=.82, abre=.8), dict(exposicion=1.04, contraste=1.08, sat=1.0, vineta=.26, grano=.010, sombras="#dfe0f2", luces="#fff0d6")))
    b = lambda t, x, z, dist, incl, giro, y: dict(t=round(t, 2), u=q(x, z)[0], v=q(x, z)[1], dist=dist, incl=incl, giro=giro, y=y, sobre=y)
    cam = [dict(t=0, u=.47, v=.50, dist=74, incl=66, giro=0), dict(t=B["sitio"] - .2, u=.42, v=.49, dist=60, incl=62, giro=2), dict(t=B["inhospitas"], u=q(0, 0)[0], v=q(0, 0)[1], dist=13, incl=46, giro=-6, y=.1), b(B["ocho"] - .15, .1, -.2, 6.0, 38, -9, .15), b(B["lotwil"] - .15, -.1, -.15, 4.9, 33, -10, .2),
           b(B["lotwil"] + .6, -.25, -.12, 2.1, 27, -12, .25), b(B["estudiar"] - .3, -.22, -.12, 2.0, 27, -8, .25), b(B["elementales"] + .2, .15, -.05, 6.0, 36, 0, .20), b(B["estudies"] - .1, .18, -.02, 5.6, 34, 8, .24), b(B["tu"] + .35, .26, .08, 4.5, 32, 12, .32), b(f, .29, .12, 4.25, 31, 16, .36)]
    return toma("«ocho misiones» → ocho rocas salen en corro, una por misión; «ha decidido que los estudies tú»: Lotwil señala y las ocho rocas se levantan, eran elementales → principio 1", "P7A · n.º 7 Cronómetro ingenioso · frase p7_2", f, cam, L, sol=1.75, relleno=.64, tinte=.08), \
        [[B["ocho"], "contador 1…8 (anclas roca1…roca8, una cada 0,115 s)"], [B["lotwil"], "placa LOTWIL VERIATUS (ancla lotwil)"], [B["estudies"], "piedra que cruje (SFX) ×8"], [B["tu"], "«TÚ» (ancla tu)"]]


# ======================================================================================================================
# P8B «La cima de Sarilus» (p8_2 desde 4 s y p8_3): la cima brota del mapa, el aventurero la sube en espiral entre estandartes de la Horda; Sarilus se
# da vuelta, levanta tres elementales de agua… y el aventurero baja corriendo: «mejor ve al nivel 25»
B8B = dict(territorio=.24, horda=1.12, subir=2.08, cima=2.68, brujo=3.92, sarilus=5.02, volver=7.57, cabeza=8.27, elementales=9.77, lado=10.73, mejor=11.47, veinticinco=12.69, fin=14.02)


def p8b():
    B, f = B8B, B8B["fin"]; C = (.482, .191); q = sitio(C); r = np.random.default_rng(64); H = 2.5
    BA_ = "world/kalimdor/barrens/passivedoodads/"; rel = [[0, .0], [.35, 0], [2.0, H], [f - .85, H], [f - .1, .7]]
    pol = lambda g, R: (R * math.sin(math.radians(g)), R * math.cos(math.radians(g)))              # 0° = hacia la cámara, + = derecha
    L = [dict(tipo="mapa", textura=V + "mapas/baldios_4k.jpg", altura=V + "mapas/baldios_cima.png", relieve=rel, segs=640, suavizar=0, falda="#3a2819", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", u=C[0], v=q(0, .4)[1], radio=9.5, segs=240, tierra=WX + "tileset/barrens/barrensbasedirt.png", conFrente=False, escala=1.5, op=[[0, 0], [.6, 0], [1.9, 1], [f - 1.1, 1], [f - .4, 0]], bulto=.02, hoja="#a8822f", hoja2="#c9a344", anchoCamino=.55)]
    via = [(-72, 6.0), (-50, 4.9), (-25, 4.1), (0, 3.55), (25, 3.0), (48, 2.45), (66, 1.95), (78, 1.45), (84, 1.02)]
    XY = [pol(*w) for w in via]; L[1]["caminos"] = [[q(*w) for w in XY]]; lar = [0]
    for a, b_ in zip(XY, XY[1:]): lar.append(lar[-1] + math.dist(a, b_))
    zs = [[0, 0], [.9, 0], [1.8, 1], [f - 1.0, 1], [f - .5, 0]]; pt = lambda Q: [q(x, z) + [a, g] for x, z, a, g in Q]
    lib = lambda x, z, s: all(math.hypot(x - a, z - b_) > s for a, b_ in XY)
    arb = riega(r, 26, (-9, 9, -7, 5.0), 1.5, (1.0, 1.9), lambda x, z: math.hypot(x, z) > 4.6 and lib(x, z, .9) and not (z > 3 and abs(x) < 3.5)); mat = riega(r, 380, (-7, 7, -5, 5.5), .22, (.07, .22), lambda x, z: math.hypot(x, z) > 1.7 and lib(x, z, .34), arb, .5)
    L += [dict(tipo="arboles", puntos=pt(arb), alto=1.5, semilla=1, op=zs, modelos=[alfa(BA_ + f"trees/barrenstree0{k}.glb") for k in (1, 3, 5, 7)]), dict(tipo="arboles", puntos=pt(mat), alto=.14, semilla=2, op=zs, modelos=[alfa(BA_ + f"bushes/barrensbush0{k}.glb") for k in (1, 2, 3)])]
    OR = W + "generic/orc/passivedoodads/"
    for i, (g, R, t) in enumerate(((-38, 5.15, B["horda"] - .1), (12, 3.95, B["horda"] + .20), (57, 2.9, B["horda"] + .5))):          # territorio de la Horda: estandartes que se clavan junto al camino
        x, z = pol(g, R); L.append(dict(tipo="modelo", gltf=OR + "banners/clanbanner.glb", u=q(x, z)[0], v=q(x, z)[1], alto=.95, giro=-90 + g * .4, mancha=.35, t0=round(t, 2), t1=[4.6, 5.2, 5.4][i], dy=[[t, 1.3], [t + .20, -.02], [t + .27, .03], [t + .34, 0]], ancla=f"estandarte{i + 1}",))
        L.append(dict(tipo="polvo", u=q(x, z)[0], v=q(x, z)[1], radio=.002, n=20, t0=round(t + .2, 2), dur=.15, tam=.22, vel=.4, sube=.3, vida=.7, color="#dcb468", trozos=5, semilla=i))
    ta, tb, th = 1.55, 6.9, B["veinticinco"] - .55                                                                                      # sube · llega · huye
    su = [[round(ta + (tb - ta) * s / lar[-1], 3), *q(*w)] for s, w in zip(lar, XY)]; ba = [[round(th + (lar[-1] - s) / 2.1, 3), *q(*w)] for s, w in list(zip(lar, XY))[::-1]]
    pj = dict(tipo="modelo", gltf=GU, alto=.40, mancha=.26, u=su[-1][1], v=su[-1][2])
    L.append({**pj, "camina": su, "t0": ta, "t1": th, "zoom": [[ta, .05], [ta + .25, 1]], "vuelve": "el protagonista del video", "anims": [[ta, "Run", .95], [tb, "Stand"], [B["elementales"] + .4, "Ready1H", 1.2], [B["mejor"] + .1, "EmoteNo", 1.3, False]]})
    L.append({**pj, "camina": ba, "t0": round(th + .01, 2), "t1": f - .3, "zoom": [[f - .9, 1], [f - .45, .01]], "ancla": "tu", "vuelve": "el protagonista del video", "anims": [[th, "Run", 1.5]]})
    s0 = (-.38, -.16); mira = math.degrees(math.atan2(-(XY[-1][1] - s0[1]), XY[-1][0] - s0[0]))
    L.append(dict(tipo="modelo", gltf=WX + "npc_ok/pv_sarilus.glb", u=q(*s0)[0], v=q(*s0)[1], alto=.46, mancha=.32, ancla="sarilus", t0=1.4, t1=f - .4, zoom=[[1.4, .02], [2.1, 1], [f - .9, 1], [f - .45, .01]], giro=[[0, 150], [B["sarilus"] - .25, 150], [B["sarilus"] + .25, -62], [B["elementales"] - .7, -62], [B["elementales"] - .2, mira], [f, mira]],
                  anims=[[0, "Stand"], [B["sarilus"] + .3, "EmoteTalk", 1.0], [B["cabeza"] - .1, "EmoteNo", 1.0, False], [B["elementales"] - .35, "SpellCastOmni", .8], [B["lado"] + .5, "ChannelCastDirected", 1.0]]))
    sit = []
    for i, (x, z, t) in enumerate(((-.95, .42, B["elementales"]), (-.20, -.98, B["elementales"] + .48), (.22, .52, B["lado"]))):
        gi = math.degrees(math.atan2(-(XY[-1][1] - z), XY[-1][0] - x))
        L.append(dict(tipo="modelo", gltf=WX + "npc_ok/pv_elemental_podrido.glb", u=q(x, z)[0], v=q(x, z)[1], alto=.52, giro=round(gi, 1), mancha=.42, t0=round(t, 2), t1=f - .4, dy=[[t, -.5], [t + .30, .10], [t + .42, 0]], zoom=[[t, .4], [t + .30, 1.05], [t + .42, 1], [f - .9, 1], [f - .45, .01]], ancla=f"elemental{i + 1}", anims=[[t, "SpellCastDirected", 1.0, False], [t + .95, "Stand"]]))
        sit.append([*q(x, z), round(t - .12, 2)])
    L.append(dict(tipo="remolino", sitios=sit, radio=.26, alto=.80, dur=1.35, n=1000, tam=.030))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#4f8bc9", horizonte="#f7cf8c", abajo="#a98a4e", nubes=.4, nubeColor="#fff0d2", op=[[0, 0], [1.2, 0], [2.1, 1], [f - 1.0, 1], [f - .5, 0]])))
    L.append(pro([[0, [-40, 44, 30]], [2, [-34, 27, 14]], [f, [-34, 25, 12]]], dict(dir=[.8, .2], fuerza=[[0, .02], [2, .06], [f, .05]], vel=1.1), dict(densidad=[[0, .003], [1.2, .004], [2.4, .012], [f - 1, .012], [f, .004]], base=.0, alto=1.4, dia=1.0, color="#e8bf78", rayo="#ffe0a0", rayos=.5, horizonte=[[0, 0], [1.4, 0], [2.4, .55], [f - 1, .55], [f - .5, 0]], max=70, grumos=.6, g=.6),
                 dict(obturador=.5, apertura=[[0, 6], [4, 5], [B["cabeza"], 3.6], [B["elementales"], 5], [f, 6]], foco=1.0, sol=.013), dict(k=.26, umbral=.78, abre=.8), dict(exposicion=1.03, contraste=1.07, sat=1.0, vineta=.26, grano=.010, sombras="#dcdcf0", luces="#ffe8c0")))
    b = lambda t, x, z, dist, incl, giro, y: dict(t=round(t, 2), u=q(x, z)[0], v=q(x, z)[1], dist=dist, incl=incl, giro=giro, sobre=y)      # sin `y`: con las dos gana la absoluta y la cámara se mete en la ladera
    y1 = .25                                                                   # sobre el suelo real (el motor suma el relieve)
    cam = [dict(t=0, u=.50, v=.27, dist=40, incl=60, giro=0, y=0), b(B["horda"], -.6, 1.6, 15, 46, 14, .2), b(B["cima"], -.4, 2.2, 9.5, 35, 20, .35), b(B["brujo"], .5, 1.6, 7.4, 32, 12, .35), b(B["sarilus"] + .4, .15, .25, 4.0, 29, 2, y1), b(B["volver"] - .3, .10, .02, 2.9, 27, -5, .28),
           b(B["cabeza"] + .25, s0[0] + .10, s0[1], 1.45, 27, -12, .33), b(B["elementales"] - .3, .05, 0, 3.4, 29, -6, .26), b(B["lado"] + .3, .05, 0, 3.3, 31, 4, .26), b(B["mejor"] + .5, .25, .05, 3.5, 32, 10, .26), b(f - 1.0, .7, 1.4, 7.4, 40, 14, .2), dict(t=f, u=.49, v=.26, dist=24, incl=56, giro=4, y=0)]
    return toma("«una cima donde espera un brujo» → la cima brota del mapa y se sube en espiral; «mejor ve al nivel veinticinco»: Sarilus levanta tres elementales y el aventurero baja corriendo por donde subió → principio 1", "P8B · n.º 8 Luz de Elune · p8_2 desde 4 s y p8_3", f, cam, L, sol=1.65, relleno=.64, tinte=.10), \
        [[B["horda"], "«TERRITORIO DE LA HORDA» (ancla estandarte2)"], [B["sarilus"], "placa SARILUS FUENTEVICIOSA (ancla sarilus)"], [B["elementales"], "agua que brota (SFX) en 9,77 · 10,25 · 10,73"], [B["veinticinco"], "«NIVEL 25» (ancla tu)"]]


# ======================================================================================================================
# P2C «La mesa puesta entre orcos» (p2_5 desde 3 s): de puntillas entre orcos que duermen; la bolsa roja está en una mesa con su silla vacía; al
# cogerla, nadie se despierta: «y te la quedas»
B2C = dict(esta=.24, encima=.94, mesa=2.06, devolverla=3.60, mision=4.80, cobra=5.36, mismo=6.12, quedas=7.26, fin=8.50)


def p2c():
    B, f = B2C, B2C["fin"]; C = (.531, .252); q = sitio(C); r = np.random.default_rng(75); BS = "world/azeroth/burningsteppes/passivedoodads/"
    op = [[0, 0], [.10, 0], [.85, 1]]; zs = [[0, .01], [.15, .01], [.85, 1]]; pt = lambda Q: [q(x, z) + [a, g] for x, z, a, g in Q]
    L = [dict(tipo="mapa", textura=V + "mapas/estepas_4k.jpg", segs=8, falda="#2a1c14", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", u=C[0], v=q(0, -1)[1], radio=10, segs=230, tierra=WX + "tileset/burningstepps/burningsteppsash01.png", conFrente=False, escala=1.5, op=op, caminos=[[q(.2, 5), q(.35, 2.4), q(.1, 1.0), q(0, 0)]], anchoCamino=.9, bulto=.03, hoja="#4a3a34", hoja2="#6a4a3a")]
    roc = riega(r, 26, (-8, 8, -9, -2.7), 1.3, (1.0, 2.8), lambda x, z: True); lad = riega(r, 12, (-7, 7, -2.6, 2), 1.4, (.7, 1.6), lambda x, z: abs(x) > (4.3 if -2.4 < z < 1.8 else 3.0))
    che = riega(r, 60, (-4, 4, -2.6, 2.4), .45, (.05, .14), lambda x, z: math.hypot(x, z) > 1.2 and abs(x - .2) > .5 and not (.4 < x < 2.2 and -1.3 < z < 1.0) and not (-2.0 < x < -.4 and -.2 < z < 1.0)); che = [k for k in che if math.hypot(k[0] + 1.35, k[1] + .39) > .3]      # sin la brasa que quedaba en el aire junto a la silla
    L += [dict(tipo="arboles", puntos=pt(roc + lad), alto=1.6, semilla=1, op=op, modelos=[WX + BS + f"rocks/burningsteppesboulders0{k}.glb" for k in (1, 2, 4, 5)] + [WX + BS + "trees/ashtree02.glb"]), dict(tipo="arboles", puntos=pt(che), alto=.1, semilla=2, op=op, modelos=[WX + BS + f"rocks/lavarock0{k}.glb" for k in (1, 3, 5)])]
    m = lambda g, x, z, **k: dict(tipo="modelo", gltf=g, u=q(x, z)[0], v=q(x, z)[1], **{"zoom": zs, **k})
    for x, z, g in ((-1.45, -1.75, 40), (1.65, -1.65, 140)): L.append(m(WX + BS + "orctents/orctent.glb", x, z, alto=1.25, giro=g, mancha=1.6))
    HU = W + "generic/human/passivedoodads/"
    L.append(m(HU + "tables/inntablesmall.glb", 0, 0, alto=.24, giro=0, mancha=.55, ancla="mesa")); L.append(m(HU + "chairs/generalchairloend01.glb", -.42, -.05, alto=.33, giro=0, mancha=.28))
    tq = B["quedas"] - .55; PJ = (.30, .42)                                    # la coge
    L.append(m(V + "modelos/bolsa_roja.glb", 0, 0, ancho=.21, giro=20, mancha=False, posa="está quieta en la mesa hasta que la coge", ancla="bolsa", camina=[[tq, *q(0, 0)], [tq + .22, *q(PJ[0] - .15, PJ[1] - .02)], [tq + .50, *q(PJ[0] - .155, PJ[1] + .035)]], dy=[[0, .24], [tq, .24], [tq + .18, .36], [tq + .50, .165], [f, .165]], tumba=[[tq, 0], [tq + .5, -6]]))
    L.append(dict(tipo="farol", u=q(.12, -.10)[0], v=q(0, -.10)[1], dy=.42, color="#ffc27a", int=.9, dist=1.5, halo=.0020, op=op))
    L.append(m(WX + BS + "bonfire/orcbonfire.glb", -.98, -.80, ancho=.52, mancha=.7, oculta="Geoset2$")); L.append(dict(tipo="fogatas", fuegos=[[*q(-.98, -.80), -1]], alto=.95, charco=1.7, op=op, vuelve="lumbre de campamento, utilería; en P4E las hogueras dibujan la runa")); L.append(dict(tipo="farol", u=q(-.98, 0)[0], v=q(0, -.80)[1], dy=.25, color="#ff7a30", int=1.5, dist=3.2, halo=.005, op=op))
    for i, (x, z, g) in enumerate(((-.92, .30, 20), (1.00, -.62, 160), (1.12, .22, 200))):                                          # tres orcos dormidos en sus esteras
        L.append(m(WX + BS + f"orcsleepmats/orcsleepmat0{i + 1}.glb", x, z, ancho=.72, giro=g, mancha=.7)); L.append(m(GR, x - .24 * math.cos(math.radians(g)), z + .24 * math.sin(math.radians(g)), alto=.52, giro=g, mancha=False, dy=.03, ancla=f"orco{i + 1}", posa="duerme a pierna suelta", anims=[[-4, "Death", 1.0, False]]))
    an = [[-.5, *q(.62, 2.45)], [B["mesa"] - .1, *q(.42, .98)], [B["devolverla"] + .3, *q(*PJ)]]
    L.append(m(GU, *PJ, alto=.50, mancha=.30, ancla="tu", camina=an, giro=[[0, 98], [tq + .05, 102], [tq + .52, 282]], vuelve="el protagonista del video", anims=[[0, "Walk", .72], [an[-1][0], "Stand"], [B["mision"] - .1, "EmoteTalkQuestion", 1.0, False], [tq + .7, "EmoteYes", 1.0, False]]))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#1c1418", horizonte="#8a3a1c", abajo="#2a1a16", nubes=.6, nubeColor="#5a3428", op=[[0, 0], [.35, 0], [.9, 1]])))
    L.append(pro([[0, [-40, 44, 26]], [.9, [18, 30, -30]], [f, [18, 30, -30]]], dict(dir=[.7, -.2], fuerza=[[0, .04], [f, .04]], vel=1), dict(densidad=[[0, .004], [.3, .006], [1.0, .034], [f, .034]], base=.03, alto=1.0, dia=.6, color="#9a5c40", rayo="#ffb27a", rayos=.7, horizonte=[[0, 0], [.4, 0], [1.0, .6]], max=60, grumos=.8, g=.55),
                 dict(obturador=.5, apertura=[[0, 3.6], [f, 5]], foco=1.0, sol=.010), dict(k=.34, umbral=.70, abre=.9), dict(exposicion=[[0, 1.0], [.9, 1.24], [f, 1.24]], contraste=1.06, sat=1.0, vineta=.30, grano=.010, sombras="#d8cfe6", luces="#ffe0c0")))
    b = lambda t, x, z, dist, incl, giro, y: dict(t=round(t, 2), u=q(x, z)[0], v=q(x, z)[1], dist=dist, incl=incl, giro=giro, y=y, sobre=y)
    cam = [dict(t=0, u=.532, v=.30, dist=17, incl=56, giro=-6, y=0), b(1.05, .16, .35, 4.6, 35, -13, .16), b(B["mesa"], .12, .12, 3.4, 31, -9, .20), b(B["devolverla"], .10, .04, 2.75, 29, -3, .22), b(B["mision"], .10, .04, 2.6, 29, 3, .22), b(B["mismo"], .10, .04, 2.5, 29, 8, .22), b(f, .12, .06, 2.35, 28, 14, .23)]
    return toma("«encima de una mesa» y «te la quedas» → de puntillas entre tres orcos dormidos, la bolsa roja espera en una mesa con su silla vacía; la coge y nadie se despierta → principio 1", "P2C · n.º 2 bolsa roja de Nami · p2_5 desde 3 s", f, cam, L, "#140d0b", 1.35, .60, .06), \
        [[.6, "ronquidos (SFX) de los tres orcos"], [B["mesa"], "ícono real de la bolsa (ancla bolsa)"], [B["cobra"], "«?» de misión sobre la bolsa (ancla bolsa)"], [tq, "la bolsa pasa a su mano (SFX de botín)"]]


TOMAS_C = [("P8B", p8b), ("P7C", p7c), ("P7A", p7a), ("P6B", p6b), ("P2C", p2c)]
