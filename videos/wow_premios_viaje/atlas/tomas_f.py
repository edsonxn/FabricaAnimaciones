# -*- coding: utf-8 -*-
"""Tomas F de wow_premios_viaje (Gavilán, 21-dic): P9A la meseta que no sale en el mapa · P9B tres sedas · P7B la cadena de ocho · P2B el zepelín ·
P3B de la cueva a la cascada. Capas propias en capas_viaje.js. Las llama tomas.py."""
import math

import numpy as np
from con_alfa import alfa, criatura
from tomas_c import GR, GU, MOD, V, W, WX, pro, riega, sitio, toma
from tomas_d import m3, pts

VIA = V + "capas_viaje.js"; TOR = WX + "npc_ok/pv_tauren_vigia.glb"; ROC = WX + "npc_ok/pv_soldado_roca_negra.glb"; DRA = "pv_draco_negro"


def cam_(q):                                                                   # solo `sobre` (altura sobre el suelo): vale con y sin relieve
    return lambda t, x, z, dist, incl, giro, s: dict(t=round(t, 2), u=q(x, z)[0], v=q(x, z)[1], dist=dist, incl=incl, giro=giro, sobre=s)


def con(E, *m):
    E["modulos"] = MOD + [VIA, *m]; return E


rumbo = lambda x, z, a=0, b=0: round(math.degrees(math.atan2(-(b - z), a - x)), 1)     # de (x, z) hacia (a, b)

# ======================================================================================================================
# P9A «Faltriquera de seda de araña» (p9_0 desde 4 s, p9_1 y p9_2): la bolsa cuelga de un hilo; un tirón y se la llevan hacia arriba. Abajo, los
# tauren salen de su aldea y se van sin mirar atrás. La cámara sube al norte: Cima del Trueno brota y, detrás, la meseta de las arañas
B9A = dict(faltriquera=1.02, seda=1.86, bolsa=3.48, doce=4.06, esta=5.90, mulgore=6.32, donde=7.76, tauren=8.18, dan=8.66, primeros=9.08, pasos=9.66, facil=11.24, volver=12.16, nunca=12.46, norte=13.90, cima=14.36, forever=15.44, meseta=16.82, aranas=17.48, nivel=18.14, veintiocho=18.60, fin=19.89)


def p9a():
    B, f = B9A, B9A["fin"]; C = (.440, .765); q = sitio(C); q1 = sitio((.331, .086)); r = np.random.default_rng(91); H = 3.0; MU = "world/kalimdor/mulgore/passivedoodads/"
    rel = [[0, 0], [15.35, 0], [16.05, 1.5], [16.9, H], [f, H]]; op = [[0, 0], [5.7, 0], [6.6, 1], [12.9, 1], [13.6, 0]]; zs = [[0, .01], [6.0, .01], [6.7, 1], [12.9, 1], [13.5, .01]]; op1 = [[0, 0], [15.4, 0], [16.7, 1], [f, 1]]
    L = [dict(tipo="mapa", textura=V + "mapas/mulgore_4k.jpg", altura=V + "mapas/mulgore_mesetas.png", relieve=rel, segs=900, suavizar=0, falda="#c4b17e", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", u=C[0], v=q(0, .3)[1], radio=6.5, segs=200, tierra=WX + "tileset/barrens/barrensbasedirt.png", conFrente=False, escala=1.5, op=op, bulto=.02, hoja="#5f7a2c", hoja2="#94a040", anchoCamino=.55, caminos=[[q(-.9, -.6), q(-.3, .55), q(1.6, 1.15), q(6, 1.9)]]),
         dict(tipo="suelo_vivo", decorado=True, u=q1(0, 0)[0], v=q1(0, .5)[1], radio=7, segs=560, pared=WX + "tileset/thebadlands/badlandsrock.png", paredTinte="#c9a184", paredEscala=.55, alza=.06, roza=.12, tierra=WX + "tileset/barrens/barrensbasedirt.png", conFrente=False, escala=1.4, op=op1, bulto=.03, hoja="#6c7f33", hoja2="#98a045", anchoCamino=.5, caminos=[[q1(3.4 * math.sin(a), 2.05 * math.cos(a)) for a in [k * math.pi / 9 for k in range(-9, 10)]]])]
    # la bolsa en su hilo
    L.append(dict(tipo="faltriquera", u=q(.72, .1)[0], v=q(0, .1)[1], alto=.82, y=[[0, 2.4], [.55, .62], [.80, .78], [1.0, .74], [5.25, .74], [5.45, .60], [5.95, 5.2]], cuerda=[[0, 9]], vaiven=1, giro=[[0, -40], [2, 20], [5.2, 200]], t1=6.0, ancla="bolsa"))
    # la aldea
    KA = W + "wmo/kalimdor/buildings/taurenhuts/taurenhuta.glb"
    for i, (x, z, g, a) in enumerate(((-1.9, -1.25, -60, 1.9), (.55, -2.0, -95, 2.1))): L.append(m3(q, KA, x, z, ancho=a, giro=g, mancha=1.2, zoom=zs, t0=5.9, t1=13.6, ancla=f"tienda{i + 1}", fondo=True))
    L.append(m3(q, W + "generic/tauren/passivedoodads/totems/taurentotem03.glb", 2.3, -1.3, alto=1.5, giro=-90, mancha=.5, zoom=zs, t0=5.9, t1=13.6, ancla="totem", fondo=True))
    for i, (x0, z0, t0) in enumerate(((-1.35, -.55, B["tauren"] - .3), (.35, -1.1, B["tauren"] + 1.05), (-1.6, -.4, B["primeros"] + .97))):
        ru = [[t0, x0, z0], [t0 + 1.0, x0 * .5 - .1, .30 + .12 * i], [t0 + 2.2, 1.0, .92 + .10 * i], [t0 + 4.2, 4.9, 1.72 + .1 * i]]
        L.append(m3(q, TOR, x0, z0, alto=.56, mancha=.34, t0=round(t0, 2), t1=13.4, zoom=[[t0, .05], [t0 + .25, 1], [12.9, 1], [13.35, .01]], fase=.31 * i, vuelve="vecinos de la misma aldea", camina=[[round(t, 2), *q(x, z)] for t, x, z in ru], anims=[[t0, "Walk", 1.15]], **(dict(ancla="tauren") if i == 0 else {})))
        for k in range(4): t = t0 + .5 + k * .75; j = min(int((t - t0) / 1.2), 2); L.append(dict(tipo="polvo", u=q(np.interp(t, [a[0] for a in ru], [a[1] for a in ru]), 0)[0], v=q(0, np.interp(t, [a[0] for a in ru], [a[2] for a in ru]))[1], radio=.0007, n=5, t0=round(t, 2), dur=.1, tam=.14, vel=.15, sube=.16, vida=.8, color="#d8c08a", trozos=0, semilla=i * 9 + k))
    arb = riega(r, 26, (-6, 6, -6, 3), 1.3, (.9, 1.7), lambda x, z: not (-3.0 < x < 3.4 and -2.9 < z) and not (z > .2 and x > 0))
    L.append(dict(tipo="arboles", puntos=pts(q, arb), alto=1.4, semilla=2, op=zs, modelos=[alfa(MU + f"trees/mullgoretree0{k}.glb") for k in (1, 2)]))
    # la meseta y sus arañas, bajando por los hilos
    ar1 = riega(r, 15, (-2.3, 2.3, -1.2, .9), .75, (.45, .85), lambda x, z: (x / 2.9) ** 2 + (z / 1.75) ** 2 < .55); L.append(dict(tipo="arboles", puntos=pts(q1, ar1), alto=.65, semilla=5, op=[[0, .01], [16.4, .01], [17.1, 1]], modelos=[alfa(MU + f"trees/mullgoretree0{k}.glb") for k in (1, 2)]))
    hi = []
    for i, (x, t0, y1) in enumerate(((-1.55, B["aranas"] - .15, 1.15), (.05, B["aranas"] + .05, .72), (1.35, B["aranas"] + .3, 1.35), (-.75, B["nivel"], 1.75), (.75, B["nivel"] + .25, 1.95))):
        z = 2.06 * math.sqrt(max(0, 1 - (x / 3.35) ** 2)); dy = [[t0, 3.0], [t0 + .55, y1 + .3], [t0 + .8, y1 + .42], [f, y1]]
        hi.append(dict(u=q1(x, z)[0], v=q1(x, z)[1], arriba=3.08, abajo=[[a, b + .16] for a, b in dy], t0=t0)); L.append(m3(q1, criatura(("pv_arana_musgo", "pv_arana_ponzona")[i % 2]), x, z, ancho=.98, giro=[[t0, -90 - 40], [f, -90 + 30 - 12 * i]], mancha=False, dy=dy, t0=round(t0, 2), fase=.4 * i, ancla=f"arana{i + 1}", anims=[[t0, "Walk", 1.5], [t0 + .8, "Stand", 1.2]]))
    L.append(dict(tipo="hebras", hilos=hi, grosor=.0085))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#3f86c8", horizonte="#f4ddb0", abajo="#8a9a58", nubes=.4, nubeColor="#fff6e2", op=[[0, 1], [12.9, 1], [13.6, .0], [15.8, 0], [16.8, 1]])))
    L.append(pro([[0, [-34, 34, 24]], [13, [-34, 30, 22]], [f, [-30, 28, 22]]], dict(dir=[.7, .2], fuerza=[[0, .04], [f, .05]], vel=1), dict(densidad=[[0, .010], [12.8, .010], [13.8, .003], [15.8, .003], [17, .010], [f, .010]], base=.0, alto=1.4, dia=1.0, color="#e8d8a8", rayo="#fff0c4", rayos=.5, horizonte=[[0, .55], [12.8, .55], [13.6, 0], [15.8, 0], [16.9, .5]], max=70, grumos=.6, g=.55),
                 dict(obturador=.55, apertura=[[0, 3.4], [5.4, 3.6], [7, 5], [14, 6], [f, 4.5]], foco=1.0, sol=.012), dict(k=.26, umbral=.80, abre=.8), dict(exposicion=1.04, contraste=1.07, sat=1.0, vineta=.26, grano=.010, sombras="#dfe4f2", luces="#fff0d0")))
    b, b1 = cam_(q), cam_(q1)
    cam = [b(0, .05, .1, 3.5, 28, -8, .92), b(B["doce"], .10, .1, 3.0, 28, 4, .95), b(5.3, .10, .1, 3.0, 29, 6, .93), b(B["mulgore"] + .5, .1, -.3, 6.6, 37, 10, .25), b(B["pasos"], .1, -.05, 5.0, 33, 4, .25), b(B["facil"], .7, .2, 5.6, 35, -8, .2), b(B["nunca"], 1.3, .3, 6.6, 38, -14, .2), dict(t=B["norte"], u=.415, v=.52, dist=21, incl=52, giro=-4, sobre=0),
           dict(t=B["cima"] + .6, u=.392, v=.31, dist=15.5, incl=58, giro=4, sobre=0), b1(B["meseta"] - .3, .2, 1.3, 9.6, 37, 12, 0), b1(B["aranas"] + .6, 0, 2.0, 6.0, 29, 6, 1.45), b1(f, 0, 2.0, 4.9, 28, -5, 1.45)]
    return con(toma("«una meseta con arañas» → la faltriquera cuelga de un hilo y alguien tira de él; los tauren se van de su aldea sin mirar atrás; al norte de Cima del Trueno brota una meseta y bajan las dueñas del hilo → principio 1", "P9A · n.º 9 Faltriquera de seda de araña · p9_0 desde 4 s a p9_2", f, cam, L, "#1a1c12", 1.7, .64, .06)), \
        [[B["doce"], "«12 casillas» (ancla bolsa)"], [B["mulgore"], "nombre de zona MULGORE"], [B["primeros"], "«NIVEL 1» (ancla tauren)"], [B["cima"], "«CIMA DEL TRUENO»"], [B["meseta"], "«NO SALE EN EL MAPA» o similar (ancla arana2)"], [B["veintiocho"], "«NIVEL 28» (ancla arana1)"]]


# ======================================================================================================================
# P9B «Tres sedas cristalinas» (p9_3 desde 4 s y p9_4): seis arañas en corro; tres sueltan hilo y tejen la bolsa, tres se dan la vuelta; al
# entregarla hay que elegir: la grande de doce o la chica de diez
B9B = dict(sueltan=.40, menos=1.22, mitad=1.78, aranas=2.50, sola=4.12, mision=4.54, entregarla=5.92, eliges=6.60, bolsa=7.98, doce=8.48, una=9.48, diez=10.06, solo=10.70, componentes=11.48, fin=13.0)


def p9b():
    B, f = B9B, B9B["fin"]; C = (.331, .086); q = sitio(C); r = np.random.default_rng(92); MU = "world/kalimdor/mulgore/passivedoodads/"; H = 3.0
    L = [dict(tipo="mapa", textura=V + "mapas/mulgore_4k.jpg", altura=V + "mapas/mulgore_mesetas.png", relieve=[[0, H], [f, H]], segs=900, suavizar=0, falda="#c8ab78", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", decorado=True, u=C[0], v=C[1], radio=7, segs=560, pared=WX + "tileset/thebadlands/badlandsrock.png", paredTinte="#c9a184", paredEscala=.55, alza=.06, roza=.12, tierra=WX + "tileset/barrens/barrensbasedirt.png", conFrente=False, escala=1.8, op=[[0, 1], [f, 1]], bulto=.02, hoja="#4f6528", hoja2="#8a9540", anchoCamino=.8, caminos=[[q(-.8, .15), q(0, .05), q(.8, .15)]])]
    ar1 = riega(r, 15, (-2.6, 2.6, -1.5, 1.5), .7, (.5, .95), lambda x, z: 1.0 > (x / 2.7) ** 2 + (z / 1.6) ** 2 > .62 and z < .4); mat = riega(r, 60, (-2.4, 2.4, -1.4, 1.5), .22, (.06, .15), lambda x, z: math.hypot(x, z * 1.3) > .75)
    BA_ = "world/kalimdor/barrens/passivedoodads/"
    L += [dict(tipo="arboles", puntos=pts(q, ar1), alto=.75, semilla=5, modelos=[alfa(MU + f"trees/mullgoretree0{k}.glb") for k in (1, 2)]), dict(tipo="arboles", puntos=pts(q, mat), alto=.10, semilla=6, medida="mayor", modelos=[alfa(BA_ + f"bushes/barrensbush0{k}.glb") for k in (1, 2)])]
    fu = []
    for i, a in enumerate((-112, -68, -24, 24, 68, 112)):
        x, z = 1.22 * math.sin(math.radians(a)), -.98 * math.cos(math.radians(a)); g = rumbo(x, z); teje = i % 2 == 0; ts = B["sueltan"] + .22 * i
        if teje: fu.append([*q(x * .99, z * .99), .15, round(ts, 2)]); tv = B["entregarla"] + .15 * i; an = [[0, "Stand", 1.1], [round(ts - .1, 2), "AttackUnarmed", 1.0], [tv, "Walk", 1.3]]
        else: tv = B["mitad"] + .16 * i; an = [[0, "Stand", 1.0], [tv, "Walk", 1.5]]
        L.append(m3(q, criatura(("pv_arana_musgo", "pv_arana_ponzona")[i % 2]), x, z, ancho=.74, mancha=.42, fase=.37 * i, ancla=f"tejedora{i + 1}", t1=round(tv + 1.9, 2), zoom=[[tv + 1.4, 1], [tv + 1.85, .05]], camina=[[tv, *q(x, z)], [tv + 1.9, *q(x * 1.95, z * 1.45)]], giro=[[0, g], [tv, g], [tv + .4, g + 180]], anims=an))
    L.append(dict(tipo="faltriquera", u=q(0, .05)[0], v=q(0, .05)[1], alto=.66, y=[[0, .16], [5.70, .16], [5.90, .012], [B["bolsa"], .012], [B["bolsa"] + .2, .10], [B["doce"], .012]], teje=[[B["sueltan"] + .3, 0], [1.6, .16], [3.2, .52], [B["mision"], .80], [5.72, 1]], fuentes=fu, giro=[[0, 0], [B["entregarla"], 300], [f, 330]], ancla="bolsa12", vuelve="la bolsa del puesto, ahora tejiéndose"))
    L.append(dict(tipo="faltriquera", u=q(-.66, .30)[0], v=q(0, .30)[1], alto=.44, color="#9a9488", cordon="#5a4a34", y=[[B["una"] - .3, .9], [B["una"], .012], [B["una"] + .12, .08], [B["una"] + .24, .012]], t0=B["una"] - .3, giro=[[0, 0], [B["solo"], 12], [B["componentes"], -10], [f, 20]], ancla="bolsa10", vuelve="la otra recompensa de la misma misión"))
    L.append(m3(q, GR, .78, .62, alto=.52, mancha=.32, ancla="tu", vuelve="el aventurero de la Horda", t0=5.75, giro=[[5.0, 160], [B["una"] - .1, 160], [B["una"] + .3, 176], [B["componentes"] + .4, 176], [f - .4, 155]], camina=[[5.75, *q(1.25, .92)], [B["eliges"], *q(.70, .58)]], anims=[[5.75, "Walk", 1.0], [B["eliges"], "Stand"], [B["bolsa"] - .15, "EmotePoint", 1.1, False], [B["una"], "Stand"], [B["solo"], "EmoteNo", 1.0, False], [B["componentes"] + .7, "EmoteYes", 1.0, False]]))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#33669c", horizonte="#f6d3a0", abajo="#7c8a50", nubes=.4, nubeColor="#ffeecc", op=[[0, 1], [f, 1]])))
    L.append(pro([28, 24, -22], dict(dir=[.7, .2], fuerza=[[0, .05], [f, .05]], vel=1), dict(densidad=[[0, .022], [f, .020]], base=.0, alto=1.0, dia=1.0, color="#e6cf9a", rayo="#ffe9b4", rayos=.8, horizonte=[[0, .6], [f, .6]], max=60, grumos=.7, g=.65),
                 dict(obturador=.5, apertura=[[0, 4.2], [4, 3.4], [f, 4]], foco=1.0, sol=.012), dict(k=.30, umbral=.78, abre=.9), dict(exposicion=1.10, contraste=1.06, sat=1.0, vineta=.28, grano=.010, sombras="#dcdcf4", luces="#ffeac4")))
    L.append(dict(tipo="contacto"))
    b = cam_(q)
    cam = [b(0, 0, -.05, 4.4, 38, -22, .15), b(B["mitad"], 0, 0, 3.7, 34, -8, .18), b(B["mision"], 0, .05, 2.5, 28, 14, .30), b(B["entregarla"], .05, .08, 2.6, 28, 20, .30), b(B["eliges"] + .3, .22, .22, 2.8, 29, 12, .28), b(B["doce"], .18, .2, 2.4, 28, 4, .29), b(B["diez"], .0, .28, 2.5, 28, -8, .27), b(f, .02, .3, 2.3, 28, -16, .27)]
    E = con(toma("«seda» y «eliges» → de seis arañas, tres sueltan hilo y entre las tres tejen la bolsa de abajo arriba; las otras tres se dan la vuelta; al final hay dos bolsas y solo te llevas una → principio 1", "P9B · n.º 9 · p9_3 desde 4 s y p9_4", f, cam, L, "#1a1c12", 1.6, .62, .10)); E["modulos"] = E.get("modulos", []) + [V + "capas_premios.js"]
    return E, \
        [[B["mitad"], "«~50 %» (ancla tejedora2)"], [B["sola"], "«1 MISIÓN»"], [B["doce"], "«12» + ícono real (ancla bolsa12)"], [B["diez"], "«10» (ancla bolsa10)"], [B["componentes"], "«SOLO COMPONENTES» (ancla bolsa10)"]]


# ======================================================================================================================
# P7B «La cadena se para en seco» (p7_3 desde 4 s y p7_4): ocho engranes = ocho misiones; al 4.º le falta el aceite y al 5.º el girocronátomo; con
# las dos piezas corre la cadena entera; sin ellas, se clava. Al otro lado, Lotwil saca del suelo al guardián
B7B = dict(aceite=-.14, escarcha=.44, alquimista=1.86, giro=3.16, pieza=5.02, ingeniero=5.58, sin=6.34, eso=6.90, cadena=7.60, para=8.26, seco=8.76, final=10.08, lotwil=10.42, invoca=11.28, guardian=12.0, nivel=12.62, cuarenta=12.97, ese=14.36, tambien=14.92, toca=15.70, ti=16.12, fin=17.13)


def p7b():
    B, f = B7B, B7B["fin"]; C = (.2580, .4500); q = sitio(C); r = np.random.default_rng(76); BL = "world/khazmodan/badlands/passivedoodads/"
    L = [dict(tipo="mapa", textura=V + "mapas/inhospitas_4k.jpg", segs=8, falda="#3a2819", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", decorado=True, u=q(1.5, 0)[0], v=q(0, -.8)[1], radio=13, segs=230, tierra=WX + "tileset/thebadlands/badlandsdirt.png", conFrente=False, escala=1.5, op=[[0, 1], [f, 1]], caminos=[[q(-9, -.5), q(-3, -.55), q(3, -.5), q(7, .3), q(11, .9)]], anchoCamino=1.8, bulto=.03, hoja="#8a4a2a", hoja2="#a86a3c")]
    par = riega(r, 34, (-11, 14, -9.5, -3.0), 1.6, (1.0, 2.9), lambda x, z: True); mat = riega(r, 110, (-7, 10, -4, 3), .42, (.07, .22), lambda x, z: abs(z + .5) > .8 and not (x > 3.6 and z < 1.8), par, .8)
    L += [dict(tipo="arboles", puntos=pts(q, par), alto=1.9, semilla=1, modelos=[WX + BL + f"rocks/badlandsrock0{k}.glb" for k in (2, 4, 6)]), dict(tipo="arboles", puntos=pts(q, mat), alto=.15, semilla=2, medida="mayor", modelos=[alfa(BL + f"bushes/badlandsshrub0{k}.glb") for k in (1, 2, 5, 6)])]
    v0, v1 = 62, 120; pa, pf = 8.02, B["para"] + .12; ar = 10.55
    pierde = [[pa - .3, 1], [pf, 0]]                                          # frenan todas a la vez
    def vel(i):
        t0 = 0 if i < 3 else (.80 if i == 3 else 3.62 + .22 * (i - 4)); K = [[0, v0 if i < 3 else 0]] + ([[t0, 0], [t0 + .25, v0]] if i > 2 else [])
        return K + [[pa - .35, v0], [pf, 0], [ar + .05 * i, 0], [ar + .4 + .05 * i, v1], [f, v1]]
    cae = lambda t, sale, vuelve: dict(y=[[t - .40, 1.5], [t, -.03], [t + .10, .05], [t + .2, 0], [sale, 0], [sale + .32, 1.3], [vuelve - .36, 1.5], [vuelve, 0]], op=[[t - .42, 0], [t - .30, 1], [sale + .16, 1], [sale + .34, 0], [vuelve - .38, 0], [vuelve - .25, 1]])
    L.append(dict(tipo="ruedas", u=q(0, 0)[0], v=q(0, -.45)[1], paso=1.165, radio=.60, textura=WX + "tileset/thebadlands/badlandsrock.png", giros=[vel(i) for i in range(8)], sale=[[[0, 1], [f, 1]] for _ in range(8)], golpe=[[pf - .02, 0], [pf + .06, 7], [pf + .16, -4], [pf + .28, 2], [pf + .4, 0]], tiembla=[[pf - .02, 0], [pf + .03, 1], [pf + .45, 0], [B["guardian"] - .5, 0], [B["guardian"], .7], [B["guardian"] + .8, 0]],
                  piezas={3: dict(tipo="aceite", **cae(.62, B["sin"] + .05, 10.12)), 4: dict(tipo="giro", **cae(3.42, B["sin"] + .22, 10.30))}, ancla="mision", decorado=True))
    for i in range(7): L.append(dict(tipo="polvo", u=q(-3.5 + 1.165 * i, 0)[0], v=q(0, -.25)[1], radio=.0018, n=10, t0=round(pf + .02 * i, 2), dur=.12, tam=.26, vel=.35, sube=.35, vida=.9, color="#dca070", trozos=5, semilla=i + 3))
    LO, GD, PJ = (4.78, .02), (6.75, -.45), (4.35, 1.30); tg = B["guardian"]
    L.append(m3(q, WX + "npc_ok/pv_lotwil.glb", *LO, alto=.42, mancha=.32, ancla="lotwil", vuelve="Lotwil, el que da la cadena", t0=10.1, giro=[[0, 250], [B["lotwil"] + .2, 250], [B["invoca"], rumbo(*LO, *GD)], [B["ese"] - .1, rumbo(*LO, *GD)], [B["tambien"], rumbo(*LO, *PJ)]], anims=[[10.1, "EmoteTalk", 1.0], [B["invoca"] - .1, "SpellCastOmni", .8], [B["guardian"] + .9, "Stand"], [B["tambien"], "EmotePoint", 1.0, False], [B["toca"] + .7, "Stand"]]))
    L.append(m3(q, WX + "npc_ok/pv_elemental_roca_mayor.glb", *GD, alto=1.75, mancha=1.3, oculta="Geoset[23]", ancla="guardian", t0=tg - .5, dy=[[tg - .5, -1.8], [tg + .45, .10], [tg + .62, 0]], giro=[[0, -110], [B["ese"] - .2, -110], [B["tambien"] + .3, rumbo(*GD, *PJ)]], anims=[[tg - .5, "SpellCastOmni", .8, False], [tg + 1.3, "Stand"], [B["toca"] - .4, "AttackUnarmed", .8, False], [f - .1, "Stand"]]))
    for i, (dt, n, tr) in enumerate(((-.45, 34, 10), (.0, 60, 16), (.45, 40, 8))): L.append(dict(tipo="polvo", u=q(GD[0], 0)[0], v=q(0, GD[1] + .2)[1], radio=.0085, n=n, t0=round(tg + dt, 2), dur=.3, tam=.55, vel=.7, sube=.8, vida=1.2, color="#d79a68", trozos=tr, tamTrozo=.06, semilla=i + 60))
    L.append(m3(q, GU, *PJ, alto=.50, mancha=.32, ancla="tu", vuelve="el protagonista del video", t0=9.6, giro=[[9.6, 20], [B["invoca"], 20], [tg + .2, rumbo(*PJ, *GD)]], camina=[[9.6, *q(2.2, 1.5)], [B["invoca"] - .1, *q(*PJ)]], anims=[[9.6, "Run", .95], [B["invoca"] - .1, "Stand"], [tg + .1, "Ready1H", 1.0], [B["tambien"], "Stand"], [B["ti"] - .1, "EmoteNo", 1.0, False]]))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#4a86cc", horizonte="#f4cc98", abajo="#a8683c", nubes=.35, nubeColor="#fff0da", op=[[0, 1], [f, 1]])))
    L.append(pro([[0, [-26, 38, 26]], [f, [-20, 34, 26]]], dict(dir=[.8, -.2], fuerza=[[0, .05], [f, .05]], vel=1.1), dict(densidad=[[0, .012], [f, .012]], base=.0, alto=1.0, dia=1.0, color="#e6b48a", rayo="#ffe6c0", rayos=.45, horizonte=[[0, .55], [f, .55]], max=60, grumos=.6, g=.55),
                 dict(obturador=.6, apertura=[[0, 4.5], [f, 5]], foco=1.0, sol=.011), dict(k=.24, umbral=.80, abre=.8), dict(exposicion=1.05, contraste=1.08, sat=1.0, vineta=.26, grano=.010, sombras="#e2dcf2", luces="#fff0d4")))
    b = cam_(q)
    cam = [b(0, -.35, -.10, 4.6, 27, -10, .42), b(B["alquimista"], -.25, -.10, 4.2, 27, 2, .42), b(B["giro"] + .3, .55, -.10, 4.0, 27, 10, .42), b(B["ingeniero"], .5, 0, 7.2, 29, 5, .25), b(B["cadena"], .35, 0, 7.6, 30, -4, .25), b(B["seco"] + .2, .3, 0, 6.0, 29, -8, .35), b(B["final"] + .3, 1.6, .1, 7.2, 31, -2, .25), b(B["invoca"], 4.95, .35, 4.6, 31, 6, .35),
           b(tg + .1, 5.8, .2, 6.9, 30, 10, 1.0), b(B["ese"], 5.75, .25, 6.1, 28, 4, .95), b(f, 5.6, .35, 5.5, 28, -8, .85)]
    return con(toma("«la cadena se para en seco» → ocho engranes de piedra, uno por misión; al cuarto y al quinto les falta el eje: el aceite y el girocronátomo. Con ellos corre entera; sin ellos se clava de golpe → principio 1", "P7B · n.º 7 · p7_3 desde 4 s y p7_4", f, cam, L, "#1c130c", 1.65, .64, .08)), \
        [[B["escarcha"], "«ACEITE DE ESCARCHA · ALQUIMIA» (lo pone Tlacuache; ancla mision4)"], [B["giro"], "«GIROCRONÁTOMO · INGENIERÍA» (ancla mision5)"], [B["seco"], "golpe seco de piedra y silencio (SFX)"], [B["cuarenta"], "«NIVEL 45» (ancla guardian)"], [B["ti"], "flecha o destello sobre el protagonista (ancla tu)"]]


# ======================================================================================================================
# P2B «Un accidente de zepelín» (p2_3 desde 4 s y p2_4): el zepelín cruza la nieve con la bolsa roja colgando de una cuerda; algo revienta, la
# cuerda se parte y la bolsa cae; el humo tapa el cuadro y al abrirse es otro continente: ceniza, dracos y orcos Roca Negra
B2B = dict(cuna=.0, ahi=.96, nami=1.48, cuenta=2.04, perdio=3.62, bolsa=4.24, roja=4.68, accidente=5.42, zepelin=6.18, donde=7.43, estepas=8.69, ardientes=9.29, otro=10.75, continente=11.01, dragones=12.65, orcos=13.69, roca=14.39, negra=15.31, fin=15.46)


def p2b():
    B, f = B2B, B2B["fin"]; q1, q2 = sitio((.613, .400)), sitio((.531, .262)); r = np.random.default_rng(29); WS, BS = "world/kalimdor/winterspring/passivedoodads/", "world/azeroth/burningsteppes/passivedoodads/"; X = B["accidente"]; cz = 7.62
    a1, a2 = [[0, 1], [cz, 1], [cz + .02, 0]], [[0, 0], [cz, 0], [cz + .02, 1]]; z1, z2 = [[0, 1], [cz, 1], [cz + .02, .001]], [[0, .001], [cz, .001], [cz + .02, 1]]
    L = [dict(tipo="mapa", textura=V + "mapas/estepas_4k.jpg", segs=8, falda="#6e3e28", quema=.9, sat=.95), dict(tipo="otra_hoja", textura=V + "mapas/cuna_invierno_4k.jpg", t1=cz, y=.02, falda="#c9d0e2"),
         dict(tipo="suelo_vivo", decorado=True, u=q1(.5, 0)[0], v=q1(0, -1)[1], radio=13, segs=200, tierra=WX + "tileset/winterspringgrove/winterspringdirt.png", conFrente=False, escala=1.3, op=a1, bulto=.02, hoja="#a9b8d4", hoja2="#e6ecf6", anchoCamino=.6, caminos=[[q1(-9, 2.2), q1(-3, 1.2), q1(1, 1.8), q1(3.5, 4), q1(4, 8)]]),
         dict(tipo="suelo_vivo", decorado=True, u=q2(0, 0)[0], v=q2(0, -1)[1], radio=13, segs=200, tierra=WX + "tileset/burningstepps/burningsteppsrock02.png", conFrente=False, escala=1.3, op=a2, bulto=.04, hoja="#4a3e39", hoja2="#6e594e", anchoCamino=.7, caminos=[[q2(-9, 2.4), q2(-2, 1.4), q2(2, 1.2), q2(9, 2.6)]])]
    pn = riega(r, 60, (-11, 12, -11, 6), 1.25, (1.1, 2.4), lambda x, z: abs(z - 1.6) > .9); rn = riega(r, 30, (-8, 9, -7, 5), 1.1, (.12, .45), lambda x, z: True, pn, .6)
    L += [dict(tipo="arboles", puntos=pts(q1, pn), alto=1.7, semilla=1, op=z1, modelos=[alfa(WS + f"winterspringtrees/winterspringtree0{k}.glb") for k in (1, 2, 3)]), dict(tipo="arboles", puntos=pts(q1, rn), alto=.3, semilla=2, op=z1, modelos=[WX + WS + f"rocks/winterspringrock0{k}.glb" for k in (1, 3, 5)])]
    pr = riega(r, 30, (-11, 11, -11, -3.4), 1.5, (1.2, 3.6), lambda x, z: math.hypot(x - 1.7, z + 1.5) > 5.0); ab = riega(r, 16, (-9, 9, -3, 4), 1.4, (.9, 1.7), lambda x, z: abs(x) > 3.4)
    L += [dict(tipo="arboles", puntos=pts(q2, pr), alto=2.2, semilla=3, op=z2, modelos=[WX + BS + f"cliffrocks/burningsteppscliffrock0{k}.glb" for k in (1, 2, 3, 4)]), dict(tipo="arboles", puntos=pts(q2, ab), alto=1.2, semilla=4, op=z2, modelos=[alfa(BS + f"trees/burningsteppestree0{k}.glb") for k in (1, 2)])]
    # el zepelín y su carga
    vu = [[0, -5.2, .2], [2.4, -2.0, -.1], [X, 1.1, .0], [6.4, 2.6, .45], [cz, 4.6, 1.5]]; alt = [[0, 2.35], [2.5, 2.15], [X, 2.25], [X + .18, 2.42], [6.4, 2.0], [cz, 1.0]]; en = lambda t, k: float(np.interp(t, [a[0] for a in vu], [a[k] for a in vu]))
    L.append(m3(q1, W + "wmo/transports/transport_zeppelin/transport_zeppelin.glb", -5.2, .2, ancho=4.2, mancha=False, ancla="zepelin", t1=cz, camina=[[t, *q1(x, z)] for t, x, z in vu], frente=90, dy=alt, tumba=[[0, 0], [X, 0], [X + .3, -9], [6.4, 7], [cz, 16]], posa="flota; se mueve entero por su ruta"))
    tc = X + .22; yb = 1.42; bo = [[0, -5.2, .2], [2.4, -2.0, -.1], [tc, en(tc, 1), en(tc, 2)], [cz, en(tc, 1) + .55, en(tc, 2) + .75]]
    L.append(dict(tipo="hebras", grosor=.012, color="#b79a6a", hilos=[dict(u=[[a[0], q1(a[1], 0)[0]] for a in vu], v=[[a[0], q1(0, a[2])[1]] for a in vu], arriba=[[a, b_ + .25] for a, b_ in alt], abajo=[[0, yb + .36], [tc, yb + .36]], t1=tc)]))
    L.append(m3(q1, V + "modelos/bolsa_roja.glb", -5.2, .2, ancho=.58, mancha=False, ancla="bolsa", t1=cz, camina=[[t, *q1(x, z)] for t, x, z in bo], dy=[[0, yb], [tc, yb], [tc + .25, yb + .10], [6.6, .95], [cz, .15]], tumba=[[0, -5], [1.2, 6], [2.6, -6], [4, 6], [tc, -4], [cz, 250]], posa="cuelga de la cuerda y luego cae"))
    CA = ("generic/passivedoodads/crate01/crate01.glb", "generic/passivedoodads/barrel/barrel01.glb", "generic/passivedoodads/furniture/containers/sack01.glb", "generic/human/passivedoodads/crates/replacecrate01.glb")
    for i in range(7):
        t0 = X + .06 + .11 * i; x0, z0 = en(t0, 1) + (-.5 + .17 * i), en(t0, 2); vx, vz = float(r.uniform(-.9, .9)), float(r.uniform(-.2, 1.0)); T = .95
        L.append(m3(q1, W + CA[i % 4], x0, z0, alto=.20 + .02 * (i % 3), mancha=False, t0=round(t0, 2), t1=cz, camina=[[t0, *q1(x0, z0)], [t0 + T, *q1(x0 + vx, z0 + vz)]], dy=[[t0 + T * k, round(2.3 + .35 * k - 2.62 * k * k, 3)] for k in (0, .2, .4, .6, .8, 1)], tumba=[[t0, 0], [t0 + T, 420 * (-1 if i % 2 else 1)]], fondo=True, vuelve="equipaje del zepelín"))
    L.append(dict(tipo="estela_humo", ruta=[[t, q1(x - .85, 0)[0], q1(0, z)[1], float(np.interp(t, [a[0] for a in alt], [a[1] for a in alt])) + 1.25] for t, x, z in vu], t0=X, t1=cz, n=80, tam=.62, fuego=.35, vida=2.2, sube=.45))
    L.append(dict(tipo="farol", vuelve="fogonazo del motor", u=q1(en(X, 1) - .8, 0)[0], v=q1(0, .1)[1], dy=3.2, color="#ff8a3a", int=5, dist=7, halo=.02, t0=X - .02, op=[[X, 1], [X + .35, .35], [cz - .1, 0]]))
    L.append(dict(tipo="humareda", op=[[6.75, 0], [7.42, 1], [7.80, 1], [B["estepas"] + .25, 0]], color="#5a5250", luz="#a89c92", sube=.7))
    # el otro continente
    WR = (1.7, -1.5)
    L.append(m3(q2, W + "wmo/transports/transport_zeppelin/transport_zeppelin.glb", *WR, ancho=4.2, giro=[[0, 32], [f, 32]], dy=[[0, -.55], [f, -.55]], tumba=[[0, 27], [f, 27]], mancha=2.2, t0=cz, ancla="restos", vuelve="el mismo zepelín, ya estrellado", posa="restos del zepelín", fondo=True))
    L.append(dict(tipo="fogatas", fuegos=[[*q2(WR[0] - .75, WR[1] + .62), -1], [*q2(WR[0] + .55, WR[1] + .78), -1]], alto=.95, lena=W + "generic/human/passivedoodads/crates/replacecrate01.glb", suave=True, charco=3.4, op=a2, vuelve="el zepelín arde")); L.append(dict(tipo="farol", vuelve="lumbre del choque", u=q2(WR[0], 0)[0], v=q2(0, WR[1] + 1.0)[1], dy=.5, color="#ff7a30", int=3.2, dist=5, halo=.006, op=a2))
    L.append(dict(tipo="humo_columna", puntos=[[*q2(WR[0] - .3, WR[1] - .1), .55, .5], [*q2(WR[0] + .8, WR[1] - .4), .42, .3]], alto=4.2, color="#2b2522", op=[[cz, 0], [cz + .02, 1], [f, 1]]))
    L.append(m3(q2, V + "modelos/bolsa_roja.glb", -.35, .1, ancho=.34, mancha=False, t0=8.0, ancla="bolsa2", vuelve="la misma bolsa, que sigue cayendo", camina=[[8.0, *q2(-.7, .9)], [10.4, *q2(-1.5, -1.1)]], dy=[[8.0, 3.6], [10.4, .02]], tumba=[[8.0, 250], [10.4, 720]], posa="cae y ahí se queda"))
    L.append(dict(tipo="polvo", u=q2(-1.5, 0)[0], v=q2(0, -1.1)[1], radio=.002, n=30, t0=10.32, dur=.15, tam=.36, vel=.5, sube=.5, vida=1.3, color="#8a7c74", trozos=0, semilla=8))
    for i, (t0, z, y, x0) in enumerate(((B["dragones"] - 1.15, -.6, 1.70, -5.5), (B["dragones"] - .65, .5, 1.25, -5.8))):
        L.append(m3(q2, criatura(DRA), x0, z, ancho=2.0, mancha=False, t0=round(t0, 2), t1=round(t0 + 3.1, 2), ancla=f"draco{i + 1}", camina=[[t0, *q2(x0, z)], [t0 + 1.5, *q2(-.2, z - .5)], [t0 + 3.2, *q2(6.4, z - 1.9)]], dy=[[t0, y + .5], [t0 + 1.4, y], [t0 + 3.2, y + 1.1]], fase=.4 * i, anims=[[t0, "Fly", 1.15]]))
    for i, (x, z) in enumerate(((-.55, 1.35), (.25, 1.62), (1.0, 1.30), (-1.25, 1.75))):
        t0 = B["orcos"] - .5 + .10 * i; L.append(m3(q2, ROC, x, z, alto=.58, mancha=.36, t0=round(t0, 2), ancla=f"roca{i + 1}", fase=.3 * i, giro=[[0, -90 + 10 * i]], camina=[[t0, *q2(x + .1, z - 1.1)], [B["roca"] - .1 + .06 * i, *q2(x, z)]], zoom=[[t0, .05], [t0 + .3, 1]], anims=[[t0, "Walk", 1.3], [B["roca"] - .1 + .06 * i, "BattleRoar" if i % 2 else "EmoteRoar", 1.0, False], [B["roca"] + 1.4, "Ready1H"]]))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#7d9ac0", horizonte="#e6e4ea", abajo="#8a94aa", nubes=.55, nubeColor="#ffffff", op=[[0, 1], [cz, 1], [cz + .02, 0]]))); L.append(dict(tipo="ambiente", cielo=dict(arriba="#2a1512", horizonte="#c8562a", abajo="#2a1c1a", nubes=.7, nubeColor="#6a3a2c", op=[[0, 0], [cz, 0], [cz + .02, 1]])))
    L.append(pro([[0, [-28, 40, 28]], [cz, [-28, 40, 28]], [cz + .05, [26, 28, 18]], [f, [26, 28, 18]]], dict(dir=[.8, .1], fuerza=[[0, .05], [f, .05]], vel=1.1), dict(densidad=[[0, .012], [cz, .012], [cz + .02, .026], [f, .026]], base=.0, alto=1.8, dia=1.0, color="#b8a8a4", rayo="#ffd2a8", rayos=.45, horizonte=[[0, .6], [f, .6]], max=80, grumos=.6, g=.55),
                 dict(obturador=.6, apertura=[[0, 6], [f, 6]], foco=1.0, sol=.011), dict(k=.30, umbral=.78, abre=.9), dict(exposicion=[[0, .98], [cz, .98], [cz + .02, 1.34], [f, 1.34]], contraste=1.07, sat=1.0, vineta=.28, grano=.010, sombras="#d6dcf2", luces="#fff0dc")))
    b1, b2 = cam_(q1), cam_(q2)
    cam = [b1(0, -3.6, .3, 11.4, 30, -14, 3.0), b1(B["cuenta"], -1.7, .1, 9.6, 27, -4, 3.0), b1(B["bolsa"], .1, .1, 8.2, 27, 8, 2.9), b1(X - .1, .95, .1, 8.6, 27, 12, 3.0), b1(6.5, 1.7, .3, 7.8, 28, 10, 2.2), b1(cz - .05, 1.75, .55, 3.2, 29, 6, .7), b2(cz + .03, -.7, .8, 4.6, 28, -12, 2.6), b2(B["estepas"] + .1, -.75, .5, 5.2, 28, -10, 1.9), b2(10.3, .1, -.5, 6.2, 30, -4, .8), b2(B["continente"] + .4, .5, -.5, 8.2, 33, 4, .7), b2(B["dragones"] + .4, .1, -.1, 7.6, 29, 6, 1.15), b2(B["roca"], .1, 1.2, 3.6, 28, 0, .35), b2(f, .1, 1.3, 3.2, 28, -5, .33)]
    return con(toma("«perdió una bolsa roja en un accidente de zepelín» → la bolsa cuelga de una cuerda bajo el zepelín; revienta el motor, se corta la cuerda y cae; el humo se abre y ya es otro continente → principio 1", "P2B · n.º 2 Bolsa roja · p2_3 desde 4 s y p2_4", f, cam, L, "#1a1412", 1.55, .62, .08)), \
        [[B["ahi"], "nombre de zona CUNA DEL INVIERNO"], [B["roja"], "ícono real de la bolsa roja (ancla bolsa)"], [X, "explosión (SFX) y silbido de caída"], [B["donde"], "«¿?» grande sobre el humo"], [B["estepas"], "nombre de zona ESTEPAS ARDIENTES"], [B["dragones"], "rugido (SFX)"], [B["roca"], "«ORCOS ROCA NEGRA» (ancla roca2)"]]


# ======================================================================================================================
# P3B «Al fondo de una cueva» y «una cascada enorme cae al mar» (p3_3 desde 4 s y p3_4): una tea entra en lo oscuro y se abren ojos por todas
# partes; la bruma blanca de la salida es la de la cascada, en el otro continente; el cofre brilla bajo el agua
B3B = dict(fondo=.96, cueva=1.72, llena=2.16, raptores=2.76, tercero=4.33, devuelve=5.13, reinos=5.79, este=6.55, costa=7.65, tierras=8.31, interior=8.93, cascada=10.41, enorme=10.95, cae=11.25, mar=12.09, cofre=13.21, fin=13.79)


def p3b():
    B, f = B3B, B3B["fin"]; q1, q2 = sitio((.311, .661)), sitio((.808, .4535)); r = np.random.default_rng(37); AR = WX + "world/lordaeron/arathi/passivedoodads/rocks/arathirock0"; AP = "world/lordaeron/aeriepeaks/passivedoodads/"; cz = 4.98; H, NV = 4.2, .34
    a1 = [[0, 1], [cz, 1], [cz + .02, 0]]; rel = [[0, 0], [8.3, 0], [10.2, H], [f, H]]; op = [[0, 0], [8.5, 0], [9.9, 1], [f, 1]]; z2 = [[0, .001], [8.9, .001], [10.1, 1]]; z1 = [[0, 1], [cz, 1], [cz + .02, .001]]
    L = [dict(tipo="mapa", textura=V + "mapas/interior_4k.jpg", altura=V + "mapas/interior_cascada.png", relieve=rel, segs=900, suavizar=0, falda="#3a2819", quema=.9, sat=.95), dict(tipo="otra_hoja", textura=V + "mapas/marjal_4k.jpg", t1=cz, y=.02),
         dict(tipo="suelo_vivo", decorado=True, u=q1(0, 0)[0], v=q1(0, 0)[1], radio=10, segs=200, tierra=WX + "tileset/duskwallowmarsh/duskwallowrock.png", conFrente=False, escala=1.5, op=a1, bulto=.05, hoja="#2c2a26", hoja2="#45403a", anchoCamino=1.6, caminos=[[q1(-6, 2.6), q1(-2, 1.2), q1(0, 0), q1(1.6, -2.4)]]),
         dict(tipo="suelo_vivo", u=q2(-2.4, 0)[0], v=q2(0, 0)[1], radio=13, segs=840, alza=.05, roza=.10, pared=WX + "tileset/aeriepeaks/aeriepeaksrockbase.png", paredEscala=.55, tierra=WX + "tileset/aeriepeaks/aeriepeaksrockymudbase.png", conFrente=False, escala=1.6, op=op, bulto=.02, hoja="#5d7a34", hoja2="#8a9a48", anchoCamino=.6, caminos=[[q2(-7, 1.5), q2(-4, 1.2), q2(-1.2, .85)]]),
         dict(tipo="mar", decorado=True, altura=V + "mapas/interior_cascada.png", relieve=rel, nivel=[[0, 0], [8.2, .0], [9.4, NV], [f, NV]], u=q2(1.4, 0)[0], v=q2(0, 0)[1], abre=[[0, 0], [8.0, 0], [9.8, 60], [10.4, 160]], segs=320, op=[[0, 1], [B["mar"] + .5, 1], [B["cofre"], .55], [f, .5]], hondo="#0f4a5a", claro="#3ea39a", cielo="#cfe0e6", espuma="#f4f6f2")]
    # la cueva: paredes de roca que solo existen donde llega la tea
    par = [(3.0 * math.sin(a) + float(r.uniform(-.3, .3)), -2.6 * math.cos(a) + float(r.uniform(-.3, .3)), float(r.uniform(1.1, 2.3)), int(r.integers(360))) for a in np.linspace(-2.05, 2.05, 24)]; col_ = riega(r, 18, (-2.6, 2.6, -2.2, 1.6), .7, (.25, .75), lambda x, z: abs(z - .1 + x * .35) > .75); col_ = [k for k in col_ if min(math.hypot(k[0] - x, k[1] - z) for x, z in ((1.25, -.85), (-1.25, -1.15), (.35, -1.65), (1.75, .55), (-1.95, -.10))) > .78]
    L += [dict(tipo="arboles", puntos=pts(q1, par), alto=1.7, semilla=1, op=z1, modelos=[AR + f"{k}.glb" for k in (1, 3, 4)]), dict(tipo="arboles", puntos=pts(q1, col_), alto=.5, semilla=2, op=z1, modelos=[AR + "4.glb"]), dict(tipo="luz_fina", margen=.05)]
    ru = [[0, -1.75, .85], [B["cueva"], -.42, .22], [B["raptores"], -.02, .02], [4.2, .0, .0]]
    L.append(m3(q1, GU, *ru[0][1:], alto=.50, mancha=.30, ancla="tu", vuelve="el protagonista del video", t1=cz, camina=[[t, *q1(x, z)] for t, x, z in ru[:3]], giro=[[0, 20], [B["raptores"], 20], [3.4, 95], [4.1, -60]], anims=[[0, "Walk", .95], [B["raptores"], "Ready1H", 1.0]]))
    L.append(dict(tipo="antorcha", sigue=[[t, *q1(x, z)] for t, x, z in ru], dx=.17, dz=.10, mano="HandR", alto=.125, inclina=38, haciaFuera=[[B["raptores"], 0], [B["raptores"] + .5, 1]], sobreMano=1.75, y=[[0, .40], [B["llena"] + .2, .40], [B["raptores"], .56], [f, .56]], int=[[0, 2.6], [B["llena"], 2.6], [B["raptores"] + .1, 5.2], [f, 5.2]], dist=4.6, op=a1, ancla="tea"))
    pares = []
    for i, (x, z, a) in enumerate(((1.25, -.85, .74), (-1.25, -1.15, .70), (.35, -1.65, .80), (1.75, .55, .66), (-1.95, -.10, .68))):
        t0 = B["cueva"] + .10 + .17 * i; g = rumbo(x, z); s = 1 if i % 2 else -1; pares += [[*q1(x * .84, z * .84 + .04), a * .78, round(t0, 2), .075], [*q1(x * 1.22 + .2 * s, z * 1.2), a * .62, round(t0 + .35, 2), .06]]
        L.append(m3(q1, WX + "npc_ok/pv_raptor_sangrecienaga.glb", x, z, alto=a, mancha=.6, giro=g, ancla=f"raptor{i + 1}", **(dict(decorado=True) if i == 3 else dict(vuelve="el quinto de la misma manada, que entra por la izquierda") if i == 4 else {}), t0=1.6 if i == 4 else 0, t1=cz, fase=.4 * i, camina=([[1.6, *q1(-2.85, -.15)]] if i == 4 else []) + [[B["raptores"] - .1, *q1(x * 1.10, z * 1.10)], [3.9 + .1 * i, *q1(x * .86, z * .86)]], anims=[[0, "Walk" if i == 4 else "Stand", 1.1], [B["raptores"] - .1, "Walk", .7], [B["raptores"] + .35 + .12 * i, "EmoteRoar" if i % 2 == 0 else "AttackUnarmed", 1.0, False], [4.4, "Stand"]]))
    L.append(dict(tipo="ojos_noche", pares=pares, color="#ffb52e", tam=.085, cabezas=[.056, .030], op=[[0, 1], [B["raptores"] - .1, 1], [B["raptores"] + .4, 0]]))
    L.append(dict(tipo="humareda", op=[[4.05, 0], [4.75, 1], [5.05, 1], [5.70, 0]], color="#b8c8d0", luz="#ffffff", sube=.35))
    # la cascada, vista desde el mar
    hR = H * .925; L.append(dict(tipo="cascada", vuelve="la misma cascada de P3C, aquí de frente y entera", u=q2(0, 0)[0], v=q2(0, 0)[1], ancho=.92, perfil=[[-7.0, hR + .10, .15], [-4.6, hR + .09, -.10], [-2.4, hR + .08, .05], [-1.15, hR + .06, 0], [-.72, hR - .02, 0], [-.42, hR - .42, 0], [-.18, hR - 1.2, 0], [.02, hR - 2.2, 0], [.16, hR - 3.1, 0], [.22, NV + .03, 0]], op=[[0, 0], [9.6, 0], [10.4, 1], [f, 1]]))
    fir = riega(r, 40, (-9, -1.5, -7, 6), 1.0, (1.1, 2.5), lambda x, z: abs(z) > 1.15); pre = riega(r, 90, (-.72, .22, -6, 6), .36, (.7, 1.35), lambda x, z: abs(z) > 1.0); roc = riega(r, 20, (.35, 1.5, -4.5, 4.5), .5, (.3, .8), lambda x, z: abs(z) > 1.25)
    L += [dict(tipo="arboles", puntos=pts(q2, fir), alto=1.8, semilla=1, op=z2, modelos=[alfa(AP + f"trees/aeriepeaksfir0{k}.glb") for k in (1, 2)]), dict(tipo="arboles", puntos=pts(q2, roc), alto=.45, semilla=3, op=z2, modelos=[AR + f"{k}.glb" for k in (1, 4)])]
    CF = (1.02, .62); L.append(m3(q2, W + "generic/activedoodads/chest02/chest02.glb", *CF, alto=.24, giro=-60, mancha=.2, t0=9.8, ancla="cofre", vuelve="el cofre de la tercera pista, bajo el agua", posa="el cofre hundido"))
    L.append(dict(tipo="farol", vuelve="brillo del cofre", u=q2(CF[0], 0)[0], v=q2(0, CF[1])[1], dy=.26, color="#ffd070", int=2.2, dist=1.3, halo=.006, t0=9.8, op=[[0, 0], [B["mar"] + .5, 0], [B["cofre"], 1], [f, 1]]))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#07090c", horizonte="#0c0e12", abajo="#0a0a0a", nubes=0, nubeColor="#101010", op=[[0, 1], [cz, 1], [cz + .02, 0]]))); L.append(dict(tipo="ambiente", cielo=dict(arriba="#4a86c4", horizonte="#e8e2c8", abajo="#6f8f8c", nubes=.45, nubeColor="#fffaf0", op=[[0, 0], [8.4, 0], [9.6, 1]])))
    L.append(pro([[0, [10, 40, -20]], [cz, [10, 40, -20]], [cz + .04, [28, 34, 22]], [f, [28, 34, 22]]], dict(dir=[.6, .1], fuerza=[[0, .02], [f, .04]], vel=1), dict(densidad=[[0, .020], [cz, .020], [cz + .02, .008], [8.6, .008], [10, .036], [f, .036]], base=.0, alto=1.6, dia=.3, color="#9fb2ba", rayo="#fff4d8", rayos=.4, horizonte=[[0, 1], [cz, 1], [cz + .02, 0], [8.4, 0], [9.8, .5]], max=80, grumos=.6, g=.5),
                 dict(obturador=.55, apertura=[[0, 4], [cz, 4], [6, 6], [f, 5]], foco=1.0, sol=.011), dict(k=.28, umbral=.78, abre=.9), dict(exposicion=[[0, .20], [B["raptores"] - .2, .20], [B["raptores"] + .4, .34], [cz - .24, .34], [cz + .12, 1.04], [f, 1.04]], contraste=1.08, sat=1.0, vineta=.30, grano=.010, sombras="#cfd8f0", luces="#ffeccc")))
    b1, b2 = cam_(q1), cam_(q2); a = lambda t, x, z, y, dist, incl, giro: dict(t=round(t, 2), u=q2(x, z)[0], v=q2(x, z)[1], dist=dist, incl=incl, giro=giro, y=y)
    cam = [b1(0, -1.2, .55, 2.7, 29, -18, .32), b1(B["cueva"], -.25, .05, 3.2, 29, -8, .34), b1(B["raptores"] + .2, 0, -.2, 4.3, 32, 4, .34), b1(4.3, .0, -.15, 3.7, 31, 12, .34), b1(cz - .02, .0, -.1, 3.4, 31, 14, .34), dict(t=cz + .03, u=.60, v=.52, dist=30, incl=56, giro=-4, y=0), dict(t=B["este"], u=.66, v=.50, dist=27, incl=53, giro=2, y=0), dict(t=B["costa"] + .2, u=.79, v=.46, dist=17, incl=46, giro=14, y=0),
           a(B["interior"] + .3, .1, .2, 1.4, 11.5, 34, 28), a(B["cascada"] + .3, .15, .2, 2.0, 8.6, 28, 33), a(B["cae"] + .2, .2, .25, 1.6, 7.6, 28, 33), a(B["mar"] + .2, .45, .35, .7, 5.4, 31, 31), a(B["cofre"], .85, .55, .30, 2.9, 38, 26), a(f, .95, .60, .25, 2.4, 41, 22)]
    return con(toma("«al fondo de una cueva llena de raptores» → la tea avanza y se van abriendo ojos; al alzarla, eran raptores. La bruma de la salida es la de una cascada en otro continente, y el cofre brilla bajo el agua → principio 1", "P3B · n.º 3 Morral de expedicionario · p3_3 desde 4 s y p3_4", f, cam, L, "#0a0b0d", 1.5, .60, .06), V + "capas_lago.js"), \
        [[.0, "nombre de zona MARJAL REVOLCAFANGO"], [B["llena"], "gruñidos en lo oscuro (SFX)"], [B["reinos"], "«REINOS DEL ESTE»"], [B["interior"], "nombre de zona TIERRAS DEL INTERIOR"], [B["cascada"], "estruendo de cascada (SFX)"], [B["cofre"], "ícono del cofre o «PISTA 3 DE 3» (ancla cofre)"]]


TOMAS_F = [("P9A", p9a), ("P9B", p9b), ("P7B", p7b), ("P2B", p2b), ("P3B", p3b)]
