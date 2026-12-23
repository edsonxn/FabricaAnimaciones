# -*- coding: utf-8 -*-
"""Tomas G de wow_premios_viaje (Gavilán, 21-dic): P3A el pergamino que se vuelve mapa · P10A la caja de la entomóloga · P10B un mar entero por un
insecto · P4A el cartel que se vuela · P3E el morral se desenrolla · P3D el mapa que envejece · P2D tres bolas de cristal. Capas en capas_papel.js."""
import math

import numpy as np
from con_alfa import alfa
from tomas_c import GR, GU, MOD, V, W, WX, pro, riega, sitio, toma
from tomas_d import m3, pts
from tomas_f import cam_, rumbo

PAP = V + "capas_papel.js"; NPC = WX + "npc_ok/"; SW = "world/azeroth/swamposorrow/passivedoodads/"; BARCO = W + "wmo/dungeon/md_pirateship/pirateship.glb"; PUENTE = alfa("world/wmo/azeroth/collidabledoodads/swampofsorrows/bridgestranglethorn/bridgestranglethorn.glb")


def con(E, *m):
    E["modulos"] = MOD + [PAP, *m]; return E


def abs_(q):                                                                   # cámara con `y` absoluta (mar, objetos en el aire)
    return lambda t, x, z, dist, incl, giro, y: dict(t=round(t, 2), u=q(x, z)[0], v=q(x, z)[1], dist=dist, incl=incl, giro=giro, y=y)


cielo = lambda a, h, b, op, nubes=.5, nc="#fff4e0": dict(tipo="ambiente", cielo=dict(arriba=a, horizonte=h, abajo=b, nubes=nubes, nubeColor=nc, op=op))

# ======================================================================================================================
# P3A «un pergamino con un acertijo» (p3_1 desde 4 s y p3_2): sale de la cubierta de un barco Velasangre y se abre; la tinta se corre y el papel ES el
# mapa del Pantano. Debajo del puente flota otro, empapado, y su tinta dibuja el siguiente sitio
B3A = dict(barcos=0, tuercespina=2.02, pergamino=3.42, acertijo=4.36, cortello=6.36, primera=8.33, pantano=9.71, penas=10.51, debajo=11.09, puente=12.13, otro=13.81, pergamino2=14.23, mojado=14.97, acertijo2=16.63, fin=17.96)


def p3a():
    B, f = B3A, B3A["fin"]; C1, C2 = (.306, .880), (.229, .483); q1, q2 = sitio(C1), sitio(C2); r = np.random.default_rng(31); cz = 9.50; H, NV = 1.15, .62; N1 = .30
    rel = [[0, 0], [9.7, 0], [10.9, H], [f, H]]; op = [[0, 0], [9.9, 0], [10.9, 1], [f, 1]]; z2 = [[0, .001], [10.1, .001], [11.0, 1]]; a1 = [[0, 1], [cz, 1], [cz + .02, 0]]
    L = [dict(tipo="mapa", textura=V + "mapas/pantano_4k.jpg", altura=V + "mapas/pantano_canal.png", relieve=rel, segs=900, suavizar=0, falda="#2a2a1c", quema=.9, sat=.95), dict(tipo="otra_hoja", textura=V + "mapas/tuercespina_4k.jpg", t1=cz, y=.02),
         dict(tipo="mar", decorado=True, altura=V + "mapas/tuercespina_costa.png", relieve=.9, nivel=N1, u=C1[0], v=C1[1], abre=[[0, 160], [cz, 160], [cz + .02, 0]], segs=320, op=a1, oleaje=.8, hondo="#0b4a60", claro="#45b5ad", cielo="#f6d9b0", espuma="#fbf6ea"),
         dict(tipo="suelo_vivo", decorado=True, u=C2[0], v=C2[1], radio=9, segs=420, tierra=WX + "tileset/swampofsorrows/swampsorrowsmuckdark03.png", conFrente=False, escala=1.5, op=op, bulto=.02, hoja="#3f4f26", hoja2="#66703a", anchoCamino=.9, caminos=[[q2(-8, .6), q2(-5.5, .15), q2(-3.2, 0)], [q2(3.2, 0), q2(6, -.3), q2(8.5, .4)]]),
         dict(tipo="mar", decorado=True, vuelve="el agua del canal, no la del mar", altura=V + "mapas/pantano_canal.png", relieve=rel, nivel=[[0, 0], [9.9, 0], [10.9, NV], [f, NV]], u=C2[0], v=C2[1], abre=[[0, 0], [10.0, 0], [10.9, 13]], segs=320, oleaje=.35, op=op, hondo="#1c2f22", claro="#5c7a4a", cielo="#aebf9c", espuma="#dfe6cf")]
    s = 8 / 96.3; g = math.radians(14); cub = 1.21                               # cubierta principal, medida en el modelo
    def en(px, pz): x, z = (px + 2) * s, pz * s; return (round(x * math.cos(g) + z * math.sin(g), 3), round(-x * math.sin(g) + z * math.cos(g), 3))
    mece = [[t, .7 * math.sin(t * 1.1)] for t in np.arange(0, cz + .3, .7)]
    for i, (x, z, a, gi) in enumerate(((0, 0, 8.0, 14), (-6.6, -4.6, 7.4, 28))): L.append(m3(q1, BARCO, x, z, ancho=a, giro=gi, dy=-.60, mancha=False, sombraSol=True, t1=cz, tumba=[[round(float(t), 2), round(v, 2)] for t, v in mece], ancla=f"barco{i + 1}", fondo=True, decorado=i == 1))
    for n, px, pz, gi, an in (("pv_pirata_capitan", -3, 2, -70, "EmoteTalk"), ("pv_pirata_marinero", -11, 4, -30, "EmoteCheer"), ("pv_pirata_espadachin", 7, 3, -120, "EmoteRoar")):
        L.append(m3(q1, NPC + n + ".glb", *en(px, pz), alto=.27, giro=gi, dy=cub, mancha=False, t1=cz, fondo=True, decorado=True, ancla=n[10:], anims=[[0, "Stand"], [.35 + .1 * abs(px), an, 1.0, False], [3.1, "Stand"]]))
    pz1, yp = 1.35, 1.95; A1 = 1.50; x0, z0 = en(-3, 4)
    L.append(dict(tipo="rollo_tinta", ancho=A1, alto=1.0554, absoluta=True, t0=B["pergamino"] - .55, t1=cz, sigue=[[B["pergamino"] - .5, *q1(x0, z0)], [B["pergamino"] + .15, *q1(-.05, pz1)]], y=[[B["pergamino"] - .5, cub + .2], [B["pergamino"] + .15, yp]], zoom=[[B["pergamino"] - .55, .12], [B["pergamino"] + .15, 1]], abre=[[B["pergamino"] - .1, .03], [B["acertijo"] - .05, 1]],
                  incl=[[B["pergamino"] - .5, 0], [B["pergamino"] + .15, 34]], giro=[[B["pergamino"] - .5, 40], [B["pergamino"] + .15, 0]], onda=[[B["acertijo"], 1], [8.4, .7], [cz - .1, 0]], moja=[[8.05, 0], [9.20, 1]], ancla="pergamino",
                  cara=dict(titulo="El enigma de Cortello", renglones=["Primera pista", "Pantano de las Penas,", "debajo de un puente"], tam=.092, y0=.37, salto=.125, firma="Cortello"), otra=dict(mapa=V + "mapas/pantano_4k.jpg", caja=[0, 0, 1, 1], crudo=True)))
    # el Pantano: el puente, la barca y el segundo pergamino
    L.append(m3(q2, PUENTE, 0, 0, ancho=6.6, giro=0, dy=[[9.9, -3], [10.9, .245]], mancha=False, t0=9.95, ancla="puente", fondo=True, decorado=True))
    tr = riega(r, 34, (-9, 9, -9, 5), 1.25, (1.6, 3.4), lambda x, z: abs(x) > 3.1 and abs(z) > 1.4); ma = riega(r, 130, (-6, 6, -7, 6), .42, (.12, .42), lambda x, z: abs(x) > 2.25 and abs(z - .1) > .9)
    L += [dict(tipo="arboles", puntos=pts(q2, tr), alto=2.3, semilla=1, op=z2, modelos=[WX + SW + f"treelogs/{k}.glb" for k in ("swamptreebroken01", "swamptreebroken02", "swamptreeburned01")] + [alfa("world/azeroth/stranglethorn/passivedoodads/trees/stranglethorntree04/stranglethorntree04.glb")]), dict(tipo="arboles", puntos=pts(q2, ma), alto=.26, semilla=2, op=z2, modelos=[alfa(SW + f"plants/{k}.glb") for k in ("swampplant03", "swampplant04", "swampplant05", "swampsorrowplant01")])]
    li = [(-1.3, 1.5), (-1.55, 2.3), (1.45, 1.9), (1.2, 2.8), (-1.15, -1.9), (1.5, -2.4), (-.9, 3.3)]
    L += [m3(q2, alfa(SW + f"plants/swampofsorrowlilypad0{1 + i % 2}.glb"), x, z, ancho=.34, giro=40 * i, dy=NV - .02, mancha=False, t0=10.9, zoom=z2, fondo=True, decorado=True) for i, (x, z) in enumerate(li)]      # `arboles` no lleva dy: quedaban bajo el agua
    BT = [[11.0, -.78, -3.4], [12.6, -.86, -1.3], [13.7, -.86, .10], [14.5, -.74, .85], [f, -.66, 1.05]]
    L.append(m3(q2, WX + SW + "swampboats/swampboat01.glb", *BT[0][1:], ancho=1.25, t0=10.9, decorado=True, oculta="Geoset4$", posa="la barca avanza con quien rema", frente=180, dy=NV - .24, mancha=False, zoom=z2, ancla="barca", camina=[[t, *q2(x, z)] for t, x, z in BT]))
    L.append(m3(q2, GU, *BT[0][1:], alto=.44, t0=10.9, decorado=True, giro=[[11, -90], [13.9, -90], [14.6, -28]], dy=NV + .025, mancha=False, zoom=z2, vuelve="el protagonista del video", ancla="tu", camina=[[t, *q2(x, z)] for t, x, z in BT], anims=[[0, "Stand"], [B["otro"], "EmotePoint", 1.0, False], [B["mojado"] + .3, "EmoteTalkQuestion", 1.0, False]]))
    A2 = 1.05; L.append(dict(tipo="rollo_tinta", vuelve="el segundo, empapado", ancho=A2, alto=A2 * .7036, absoluta=True, t0=11.0, sigue=[[11, *q2(.80, -.35)], [B["puente"], *q2(.78, .10)], [B["otro"], *q2(.34, 1.45)], [f, *q2(.32, 1.60)]], y=[[0, NV + .075], [13.6, NV + .085], [15.0, NV + .20], [f, NV + .20]], incl=[[13.6, 3], [15.0, 11], [f, 11]], giro=[[11, 22], [B["otro"], 8], [f, 0]], onda=[[11, 1.2], [f, .8]], abre=[[12.85, .30], [B["otro"], 1]], moja=[[B["mojado"] - .1, .02], [B["acertijo2"] + .55, 1]], ancla="pergamino2",
                  cara=dict(titulo="El enigma de Cortello", renglones=["Segunda pista"], tam=.12, y0=.46), otra=dict(mapa=V + "mapas/marjal_pergamino.jpg", caja=[.15, .48, .52, .85], titulo="Segunda pista", tamTitulo=.10, yTitulo=.13, marca=[.311, .661])))
    L.append(dict(tipo="farol", u=q2(.4, 0)[0], v=q2(0, .2)[1], dy=1.15, color="#ffcf8a", int=1.4, dist=2.6, halo=.004, decorado=True, op=[[0, 0], [10.8, 0], [11.6, 1]]))
    L += [cielo("#3f77b4", "#f6d2a0", "#5a8e98", a1), cielo("#53655a", "#c3cfa6", "#3b4636", [[0, 0], [9.9, 0], [11.0, 1]], .7, "#dfe6c8")]
    L.append(pro([[0, [-42, 40, 28]], [cz, [-42, 40, 28]], [cz + .04, [-26, 46, 30]], [f, [-24, 34, 34]]], dict(dir=[.8, .1], fuerza=[[0, .05], [f, .03]], vel=1), dict(densidad=[[0, .006], [cz, .006], [cz + .02, .002], [9.9, .003], [11.1, .032], [f, .028]], base=.0, alto=1.4, dia=.9, color="#aebc94", rayo="#fff0c0", rayos=[[0, .3], [cz, .3], [11, .9]], horizonte=[[0, .5], [cz, .5], [cz + .02, 0], [9.9, 0], [11.1, .7]], max=70, grumos=.8, g=.55),
                 dict(obturador=.5, apertura=[[0, 6], [B["pergamino"], 4.5], [cz, 7], [B["debajo"], 5], [B["otro"], 4], [f, 4]], foco=1.0, sol=.012), dict(k=.28, umbral=.78, abre=.85), dict(exposicion=[[0, 1.04], [cz, 1.02], [11, 1.06], [f, 1.10]], contraste=1.07, sat=1.0, vineta=.28, grano=.010, sombras="#d2dcf0", luces="#fff0d0")))
    a, b = abs_(q1), abs_(q2); k = 1 / (A1 / 100 * .89)                          # mapa pintado en el papel → mapa de verdad, mismo encuadre
    cam = [a(0, -1.6, -.6, 11.5, 30, -16, 1.2), a(B["tuercespina"], -.4, .1, 6.6, 29, -6, 1.45), a(B["pergamino"] + .1, -.05, .75, 4.6, 29, 3, 1.75), a(B["acertijo"] + .3, -.03, pz1, 2.75, 31, 2, yp), a(B["cortello"], .10, pz1 + .12, 2.25, 33, -3, yp - .07), a(B["primera"], .0, pz1, 2.3, 35, 0, yp), a(cz - .02, 0, pz1, .98, 38, 0, yp),
           dict(t=cz + .02, u=.5, v=.5, dist=round(.98 * k, 2), incl=72, giro=0, y=0), dict(t=B["pantano"] + .25, u=.40, v=.49, dist=48, incl=62, giro=-2, y=0), b(B["debajo"] - .1, .2, .6, 11.0, 35, -12, 1.0), b(B["puente"] - .1, .2, .7, 5.6, 27, -7, .95), b(B["otro"] - .1, .10, 1.2, 3.2, 30, 5, .72), b(B["mojado"], .22, 1.42, 1.85, 44, 5, .70), b(B["acertijo2"], .30, 1.52, 1.45, 54, 2, .68), b(f, .31, 1.56, 1.30, 58, 0, .68)]
    return con(toma("«un pergamino con un acertijo» → se abre sobre la cubierta del barco, la tinta se corre y el papel se vuelve el mapa del Pantano, sin corte; debajo del puente flota otro, empapado, y su tinta dibuja el siguiente → principio 1", "P3A · n.º 3 Morral de expedicionario · p3_1 desde 4 s y p3_2", f, cam, L, "#1a1712", 1.5, .62, .06), V + "capas_viaje.js"), \
        [[.1, "«PIRATAS VELASANGRE» (ancla barco1)"], [B["pergamino"], "papel que se abre (SFX)"], [B["primera"], "tinta que se corre (SFX de agua)"], [B["pantano"], "nombre de zona PANTANO DE LAS PENAS"], [B["pergamino2"], "agua y papel mojado (SFX)"]]


# ======================================================================================================================
# P10A «una no-muerta que colecciona bichos» (p10_1 y p10_2, suelta 4 s antes): la caja de la entomóloga se abre en el pantano; cada hueco vacío se
# enciende y su fondo es el mapa del sitio donde vive el bicho. Dos se llenan; el tercero se queda esperando
B10A = dict(pantano=.20, amaryllis=1.86, colecciona=5.14, bichos=5.78, obra=7.86, equipo=10.44, tres=12.0, tarantula=13.84, vega=14.72, gorgojo=16.58, arathi=18.32, fin=18.46)


def p10a():
    B, f = B10A, B10A["fin"]; C = (.251, .542); q = sitio(C); r = np.random.default_rng(101); op = [[0, 0], [.9, 0], [2.2, 1], [f, 1]]; zs = [[0, .001], [1.1, .001], [2.2, 1]]; WC = 3.0; HC = WC * .13; e = WC * .022; pw = (WC - 2 * e) / 3; hx = lambda i: -WC / 2 + e + pw * (i + .5); zh = -WC * .46 * .085; piso = e + .012
    L = [dict(tipo="mapa", textura=V + "mapas/pantano_4k.jpg", segs=8, falda="#2a2a1c", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", u=C[0], v=C[1], radio=9, segs=260, tierra=WX + "tileset/swampofsorrows/swampsorrowsroot01.png", conFrente=False, escala=1.5, op=op, bulto=.03, hoja="#41522a", hoja2="#6d7a3a", anchoCamino=1.5, caminos=[[q(-7, 2.5), q(-3, 1.1), q(0, .3), q(3, .9), q(7, 3)]])]
    lej = lambda x, z: math.hypot(x / 1.35, z) > 2.0 and (abs(x) > 2.4 or z < -5.5)
    tr = riega(r, 30, (-9, 9, -9, -2.2), 1.2, (1.6, 3.6), lej); ma = riega(r, 170, (-6, 6, -5, 3.4), .38, (.12, .46), lambda x, z: math.hypot(x / 1.5, z) > 1.25 and not (z > 1.0 and abs(x) < 2)); ma = [k for k in ma if not (1.0 < k[0] < 2.7 and -.1 < k[1] < 1.7) and math.hypot(k[0] + 1.9, k[1] - .45) > .5]; ho = riega(r, 26, (-4.5, 4.5, -3.4, 1.8), .55, (.10, .34), lambda x, z: abs(x) > 2.15 or abs(z) > 1.30)
    L += [dict(tipo="arboles", puntos=pts(q, tr), alto=2.4, semilla=1, op=zs, modelos=[WX + SW + f"treelogs/{k}.glb" for k in ("swamptreeburned02",)] + [alfa("world/azeroth/stranglethorn/passivedoodads/trees/stranglethorntree04/stranglethorntree04.glb")]), dict(tipo="arboles", puntos=pts(q, ma), alto=.28, semilla=2, op=zs, modelos=[alfa(SW + f"plants/{k}.glb") for k in ("swampplant03", "swampplant04", "swampplant05", "swampsorrowplant02")]),
          dict(tipo="arboles", puntos=pts(q, ho), alto=.2, semilla=3, op=zs, modelos=[W + "azeroth/duskwood/passivedoodads/detail/duskwoodmushroom01/duskwoodmushroom01.glb", W + "kalimdor/felwood/passivedoodads/felwoodmushrooms/felwoodmushroom01.glb"])]
    HU = W + "azeroth/swamposorrow/passivedoodads/treehuts/losttreehuts01.glb"; L.append(m3(q, HU, -4.6, -4.4, alto=4.2, giro=-70, mancha=1.6, zoom=zs, fondo=True, decorado=True))
    Z = lambda x0, y0, x1, y1: [x0, y0, x1, y1]
    L.append(dict(tipo="caja_bichos", u=C[0], v=C[1], ancho=WC, zoom=[[0, .001], [2.5, .001], [3.25, 1.06], [3.45, 1]], tapa=[[0, 0], [B["colecciona"] - .15, 0], [B["bichos"] + .35, 1.06], [B["bichos"] + .7, 1]], titulo="Colección de Amaryllis Webb", ancla="caja",
                  huecos=[dict(mapa=V + "mapas/tuercespina_4k.jpg", caja=Z(.20, .15, .60, .55), rotulo="Tarántula", t=B["tres"] - .1, clava=B["tarantula"] + .75), dict(mapa=V + "mapas/arathi_4k.jpg", caja=Z(.30, .30, .70, .70), rotulo="Gorgojo", t=B["tres"] + .22, clava=B["gorgojo"] + .75), dict(mapa=V + "mapas/desolace_4k.jpg", caja=Z(.33, .39, .73, .79), rotulo="Recolector de carne", t=B["tres"] + .54)]))
    # los bichos de alrededor salen corriendo cuando se abre la tapa
    TA, GO, RE = (NPC + f"pv_{k}.glb" for k in ("tarantula", "gorgojo", "recolector")); tb = B["bichos"]
    for i, (m, x, z, dx, dz, a) in enumerate(((TA, 1.68, .66, 3.6, 1.3, .17), (GO, -.70, .95, -3.0, 1.5, .13), (GO, .15, 1.12, 2.6, 1.9, .12), (TA, -1.88, .48, -3.9, .5, .15), (RE, 1.80, -.15, 3.9, -.3, .12), (GO, -1.25, 1.08, -3.2, 1.1, .11), (RE, .55, 1.20, -2.4, 1.9, .11))):
        t0 = 3.0 + .13 * i; ts = tb + .05 + .07 * i; L.append(m3(q, m, x * 1.25, z * 1.06, alto=a, mancha=a, giro=rumbo(x * 1.25, z * 1.06), t0=t0, t1=ts + 2.3, vuelve="bichos del pantano, no los tres del encargo", camina=[[t0, *q(x * 1.25, z * 1.06)], [t0 + 1.1, *q(x, z)], [ts, *q(x, z)], [ts + 2.3, *q(dx, dz)]], anims=[[0, "Walk", 1.4], [t0 + 1.1, "Stand"], [ts, "Run", 1.8]]))
    for i, (m, t, a, x0, z0, g) in enumerate(((TA, B["tarantula"], .20, -2.9, 1.3, -60), (GO, B["gorgojo"], .22, .1, 2.2, -120))):   # entran solos, saltan el borde y se acomodan en su hueco
        x, z = hx(i), zh + .06; L.append(m3(q, m, x0, z0, alto=a, mancha=a * .9, giro=[[t - .3, rumbo(x0, z0, x, z)], [t + .55, rumbo(x0, z0, x, z)], [t + .80, g]], t0=t - .9, ancla=("tarantula", "gorgojo")[i], camina=[[t - .9, *q(x0, z0)], [t + .15, *q(x0 + (x - x0) * .62, z0 + (z - z0) * .62)], [t + .60, *q(x, z)]], dy=[[t + .10, 0], [t + .38, HC + .30], [t + .60, piso]], anims=[[0, "Run", 1.5], [t + .60, "Stand"], [t + 1.3, "AttackUnarmed", .8, False], [t + 2.3, "Stand"]]))
    # el equipo: lupa y red de campo sobre el lodo, junto a la caja
    L.append(dict(tipo="equipo_campo", decorado=True, u=q(1.95, .75)[0], v=q(0, .75)[1], ancho=.95, giro=-24, t0=B["equipo"] - .1, t1=14.35, zoom=[[0, .001], [B["equipo"] - .05, .001], [B["equipo"] + .35, 1.1], [B["equipo"] + .5, 1]], ancla="equipo"))
    L.append(dict(tipo="farol", u=q(0, 0)[0], v=q(0, .25)[1], dy=1.05, color="#ffe2a0", int=1.5, op=[[0, 0], [B["bichos"], 0], [B["bichos"] + .5, 1], [f, 1]], dist=3.0, halo=.0001, decorado=True)); L.append(dict(tipo="farol", vuelve="ventana de la choza", u=q(-4.4, 0)[0], v=q(0, -3.6)[1], dy=2.3, color="#ffb45a", int=1.8, dist=3.4, halo=.007, decorado=True, op=op))
    L.append(cielo("#46584e", "#bccb98", "#36422f", [[0, 0], [1.2, 0], [2.6, 1]], .7, "#dbe4c0"))
    L.append(pro([[0, [-30, 48, 26]], [2.2, [-34, 36, 22]], [f, [-34, 36, 22]]], dict(dir=[.7, .2], fuerza=[[0, .02], [f, .05]], vel=1), dict(densidad=[[0, .003], [1.2, .004], [2.6, .030], [f, .026]], base=.0, alto=1.2, dia=.85, color="#a3b488", rayo="#fff0b4", rayos=.9, horizonte=[[0, 0], [1.2, 0], [2.6, .65]], max=60, grumos=.8, g=.55),
                 dict(obturador=.5, apertura=[[0, 6], [3, 4.5], [B["tres"], 4], [f, 4]], foco=1.0, sol=.012), dict(k=.30, umbral=.78, abre=.85), dict(exposicion=[[0, 1.02], [2.6, 1.12], [f, 1.12]], contraste=1.06, sat=1.02, vineta=.28, grano=.010, sombras="#cfe0dc", luces="#fff2cc")))
    b = abs_(q); cam = [dict(t=0, u=.40, v=.53, dist=27, incl=60, giro=0, y=0), b(1.7, -.3, -.2, 9.0, 36, -10, .5), b(3.6, 0, .05, 5.0, 30, -4, .40), b(B["colecciona"] - .1, 0, .05, 3.9, 29, 3, .38), b(B["bichos"] + .6, 0, .05, 4.5, 34, 6, .42), b(B["obra"] + .2, 0, -.10, 3.5, 30, 2, .72), b(9.4, .1, 0, 3.7, 34, -3, .55), b(B["equipo"] + .3, 1.15, .32, 2.9, 38, -8, .22), b(B["tres"] + .5, .05, .05, 3.6, 52, -2, .20), b(13.3, -.35, .12, 3.4, 47, -5, .2), b(B["tarantula"] + .7, hx(0) + .12, .12, 2.1, 40, -9, .18), b(B["vega"] + .7, hx(0) + .10, .10, 1.75, 46, -6, .16), b(B["gorgojo"] - .3, -.25, .25, 2.7, 42, 2, .2), b(B["gorgojo"] + .7, hx(1) + .12, .12, 2.0, 41, 5, .18), b(f, hx(1) + .42, .08, 2.5, 47, 3, .16)]
    return con(toma("«colecciona bichos» → la caja de la entomóloga se abre en el lodo; los tres huecos vacíos se encienden y su fondo es el mapa de donde vive cada bicho; dos entran solos a su lugar y el tercero se queda esperando → principio 1", "P10A · n.º 10 mascota · p10_1 y p10_2 (suelta 4 s antes)", f, cam, L, "#171a12", 1.45, .62, .05)), \
        [[B["pantano"], "nombre de zona PANTANO DE LAS PENAS"], [B["amaryllis"], "nombre AMARYLLIS WEBB (tarjeta con su foto)"], [B["bichos"], "patitas que corren (SFX)"], [B["equipo"], "«EQUIPO DE ENTOMOLOGÍA» (ancla equipo)"], [B["vega"], "«VEGA DE TUERCESPINA» (ancla caja1)"], [B["arathi"], "«TIERRAS ALTAS DE ARATHI» (ancla caja2)"]]


# ======================================================================================================================
# P10B «cruzas el mar entero para cazar un insecto» (p10_3 y p10_4): el barco cruza del mapa de un continente al otro; en un páramo enorme lleno de
# huesos hay un bicho diminuto. Luego se va contigo: te pegan y él mira
B10B = dict(desolace=0, otro=1.18, cruzas=2.70, mar=3.46, insecto=5.22, cambio=6.63, bichos=7.93, contigo=8.67, pega=9.85, cura=10.73, nada=12.45, mascota=14.39, honesta=15.19, fin=17.13)


def p10b():
    B, f = B10B, B10B["fin"]; C = (.158, .560); q = sitio(C); r = np.random.default_rng(102); op = [[0, 0], [4.35, 0], [4.95, 1], [f, 1]]; zs = [[0, .001], [4.4, .001], [4.95, 1]]; DE = "world/kalimdor/desolace/passivedoodads/"; tm = 4.75
    L = [dict(tipo="mapa", textura=V + "mapas/mundo_4k.jpg", segs=8, falda="#2a1c14", quema=.9, sat=.95),
         dict(tipo="mar", decorado=True, altura=V + "mapas/mundo_costas.png", relieve=1.0, nivel=[[0, .30], [4.3, .30], [4.8, .0]], u=.50, v=.70, abre=[[0, 22], [1.0, 120], [4.4, 120], [4.8, 0]], segs=360, oleaje=.55, hondo="#1f5468", claro="#6fa39c", cielo="#e6dcc0", espuma="#f6f0e0", op=[[0, .0], [.5, .85], [4.4, .85], [4.8, 0]]),
         dict(tipo="suelo_vivo", u=C[0], v=C[1], radio=13, segs=300, tierra=WX + "tileset/desolace/desolacesand01.png", conFrente=False, escala=1.7, op=op, bulto=.03, hoja="#8a8676", hoja2="#a8a28c", anchoCamino=1.1, caminos=[[q(-9, 3), q(-4, 1.2), q(0, .2), q(4, 1), q(9, -1)]])]
    # el barco cruza de la Bahía del Botín a la costa de Kalimdor
    RU = [[0, .690, .806], [1.18, .648, .806], [2.70, .545, .797], [3.46, .455, .775], [4.05, .385, .738], [4.45, .347, .690], [4.8, .336, .640]]; RB = lambda i: rumbo(*[v for k in (RU[i], RU[i + 1]) for v in (k[1] * 100, k[2] * 66.7)])
    L.append(dict(tipo="modelo", gltf=BARCO, u=RU[0][1], v=RU[0][2], ancho=3.3, dy=.30 - .37, frente=90, mancha=False, ancla="barco", vuelve="el barco de viaje, no los de los piratas", t1=4.9, zoom=[[0, 1], [4.4, 1], [4.85, .01]], camina=RU, tumba=[[k * .55, 2.2 * (-1) ** k] for k in range(10)]))
    L.append(dict(tipo="ruta", ruta=[[u, v] for _, u, v in RU], t0=0, dur=4.4, guion=.9, hueco=.55, ancho=.24, punta=False, color="#b3261e", dy=.05, op=[[0, 1], [4.3, 1], [4.7, 0]]))
    # Desolace: huesos de kodo hasta donde alcanza la vista
    hu = [(-3.4, -2.6, 1.9, 20), (2.9, -3.4, 2.3, 140), (-6.4, -5.0, 2.8, 70), (6.3, -5.6, 2.9, 200), (.3, -7.2, 3.0, 10), (4.6, .4, 1.5, 260), (-4.9, 1.0, 1.4, 310)]
    for i, (x, z, a, g) in enumerate(hu): L.append(m3(q, WX + DE + f"kodogravebones/kodograve{i + 1:02d}.glb", x, z, ancho=a * 1.5, giro=g, mancha=a * .6, t0=4.35, zoom=zs, fondo=True, decorado=True))
    ro = riega(r, 26, (-11, 11, -11, 3), 1.4, (.3, 1.5), lambda x, z: math.hypot(x, z) > 3.2 and lejos_(x, z, hu)); pi = riega(r, 120, (-6, 6, -5, 3), .4, (.03, .12), lambda x, z: math.hypot(x, z) > .5 and abs(z) > .25)
    L += [dict(tipo="arboles", puntos=pts(q, ro), alto=1, semilla=1, op=zs, modelos=[WX + DE + f"rocks/desolacerock0{k}.glb" for k in (1, 2, 3, 4)]), dict(tipo="arboles", puntos=pts(q, pi), alto=.07, semilla=2, op=zs, modelos=[WX + DE + f"rocks/desolacerock0{k}.glb" for k in (1, 3)])]
    RE = NPC + "pv_recolector.glb"; tc = B["cambio"]
    ti = [[tc - .3, .78, .70], [tc + 1.0, .16, .14]]                              # tú llegas corriendo y el bicho te sigue
    L.append(m3(q, GU, *ti[0][1:], alto=.50, mancha=.3, t0=tc - .35, vuelve="el protagonista del video", ancla="tu", camina=[[tc - .35, *q(2.6, 1.5)], [tc + .75, *q(.55, .20)], [B["contigo"] - .1, *q(.55, .20)], [B["contigo"] + .85, *q(-.35, .10)]], giro=[[B["contigo"] + .8, 180], [B["pega"] - .15, 180], [B["nada"] + .9, 180], [B["mascota"] - .3, -62]],
                anims=[[0, "Run", 1.0], [tc + .75, "EmoteTalkQuestion", 1.0, False], [B["contigo"] - .1, "Walk", 1.0], [B["contigo"] + .85, "Ready1H"], [B["pega"] + .1, "Attack1H", 1.1, False], [B["cura"] - .1, "CombatWound", 1.0, False], [11.35, "CombatCritical", 1.0, False], [B["nada"] - .1, "KneelStart", 1.0, False], [B["nada"] + .6, "KneelLoop"], [B["mascota"] - .5, "KneelEnd", 1.0, False], [B["mascota"] + .2, "EmoteLaugh", .9, False], [B["honesta"] + .9, "EmoteYes", 1.0, False]]))
    L.append(m3(q, GR, -1.02, .10, alto=.55, mancha=.33, t0=B["contigo"] - .3, ancla="orco", camina=[[B["contigo"] - .3, *q(-2.5, -.35)], [B["pega"] - .25, *q(-.92, .10)], [B["nada"] + .3, *q(-.90, .10)], [B["nada"] + 1.5, *q(-3.6, -.7)]], giro=[[B["contigo"], 0], [B["nada"] + .2, 0], [B["nada"] + .5, 172]], t1=B["nada"] + 1.5,
                anims=[[0, "Run", 1.0], [B["pega"] - .25, "Ready1H"], [B["pega"] + .45, "Attack1H", 1.2, False], [B["cura"] + .15, "Attack1H", 1.2, False], [11.3, "Attack1H", 1.1, False], [B["nada"] - .3, "EmoteLaugh", 1.2, False], [B["nada"] + .35, "Run", 1.0]]))
    L.append(m3(q, RE, 0, 0, alto=.15, mancha=.13, t0=4.4, ancla="bicho", posa="el chiste: él no hace nada", giro=[[0, -70], [B["contigo"], -70], [B["contigo"] + .15, 175], [B["contigo"] + 1.0, 175], [B["contigo"] + 1.25, -80], [B["mascota"], -80], [B["honesta"], -100]], camina=[[4.4, *q(0, 0)], [B["contigo"] + .15, *q(0, 0)], [B["contigo"] + 1.0, *q(-.32, .52)], [f, *q(-.32, .52)]], anims=[[0, "Stand"], [B["contigo"] + .1, "Walk", 1.6], [B["contigo"] + 1.0, "Stand", .8]]))
    for t, x in ((B["pega"] + .5, -.60), (B["cura"] + .22, -.40), (11.40, -.42)): L.append(dict(tipo="polvo", u=q(x, .12)[0], v=q(0, .12)[1], radio=.0012, n=22, t0=round(t, 2), dur=.12, tam=.16, vel=.6, sube=.5, vida=.7, color="#d8cfb4", trozos=0))
    L += [cielo("#7d93a8", "#ead9b4", "#8a8472", [[0, 1], [f, 1]], .6, "#f4ecd8")]
    L.append(pro([[0, [-40, 44, 26]], [4.4, [-40, 44, 26]], [5.0, [-44, 24, 20]], [B["nada"], [-46, 20, 18]], [f, [-48, 13, 14]]], dict(dir=[.9, -.1], fuerza=[[0, .03], [4.8, .08], [f, .06]], vel=1.3), dict(densidad=[[0, .003], [4.3, .004], [4.9, .026], [f, .024]], base=.0, alto=1.6, dia=1.0, color="#c4b797", rayo="#ffe6b0", rayos=.7, horizonte=[[0, .3], [4.3, .3], [5, .7]], max=80, grumos=.7, g=.55),
                 dict(obturador=.6, apertura=[[0, 6], [4.8, 5], [B["insecto"] + .6, 3.4], [B["pega"], 4.5], [f, 4]], foco=1.0, sol=.013), dict(k=.28, umbral=.80, abre=.85), dict(exposicion=[[0, 1.02], [f, 1.06]], contraste=1.07, sat=[[0, 1.0], [5, .94], [f, 1.02]], vineta=.28, grano=.010, sombras="#d0daee", luces="#fff0d0")))
    m = lambda t, u, v, d, i, g: dict(t=t, u=u, v=v, dist=d, incl=i, giro=g, y=.3); b = abs_(q)
    cam = [m(0, .690, .785, 11, 34, -26), m(1.18, .643, .792, 9.5, 31, -20), m(2.70, .540, .768, 11, 32, -10), m(3.46, .450, .745, 15, 40, -4), m(4.10, .355, .690, 19, 47, 0), b(tm, 0, .5, 13, 38, 6, .5), b(B["insecto"] - .05, 0, .10, 4.4, 29, 2, .25), b(B["insecto"] + .7, 0, .03, .95, 27, -8, .09), b(tc, .10, .05, 1.05, 27, -4, .12), b(tc + .9, .25, .10, 2.2, 29, 6, .22), b(B["contigo"] + .3, .05, .20, 2.3, 30, 10, .22), b(B["pega"], -.45, .25, 2.05, 28, 4, .24), b(B["cura"] + .4, -.42, .30, 1.85, 27, -4, .22), b(B["nada"], -.36, .38, 1.55, 28, -7, .18), b(B["mascota"], -.33, .36, 1.35, 28, -3, .19), b(B["honesta"] + .5, -.33, .32, 1.55, 27, 4, .22), b(f, -.33, .20, 2.5, 27, 8, .32)]
    return con(toma("«cruzas el mar entero para cazar un insecto» → el barco cruza de un continente a otro sobre el mapa y, en un páramo de huesos gigantes, lo que hay es un bicho del tamaño de tu bota; luego te pegan y él mira → principio 1", "P10B · n.º 10 mascota · p10_3 y p10_4", f, cam, L, "#17150f", 1.5, .62, .06), V + "capas_viaje.js"), \
        [[.0, "«DESOLACE» al llegar (4.9)"], [B["mar"], "olas y velas (SFX)"], [B["insecto"], "flecha 2D pequeña al bicho (ancla bicho)"], [B["pega"], "«0 DAÑO» y en 10.73 «0 CURACIÓN» sobre el bicho (ancla bicho)"], [B["honesta"], "nombre de la mascota (ancla bicho)"]]


lejos_ = lambda x, z, L: all((x - a) ** 2 + (z - b) ** 2 > (k * .95) ** 2 for a, b, k, _ in L)

# ======================================================================================================================
# P4A «a la entrada hay un cartel» (p4_2 desde 4 s): el viento de la costa arranca el SE BUSCA de su tablón y se lo lleva a la cara de quien lo puso
B4A = dict(poblado=.34, entrada=2.86, cartel=3.74, busca=4.82, capitan=5.20, fin=7.43)


def p4a():
    B, f = B4A, B4A["fin"]; C = (.790, .790); q = sitio(C); r = np.random.default_rng(41); H, NV = .8, .22; op = [[0, 0], [.35, 0], [1.3, 1], [f, 1]]; rel = [[0, 0], [.3, 0], [1.3, H], [f, H]]; zs = [[0, .001], [.5, .001], [1.4, 1]]; AP = "world/lordaeron/aeriepeaks/passivedoodads/"; TH = W + "wmo/kalimdor/buildings/trollhut/"
    L = [dict(tipo="mapa", textura=V + "mapas/interior_4k.jpg", altura=V + "mapas/interior_playa.png", relieve=rel, segs=700, suavizar=0, falda="#3a2819", quema=.9, sat=.95),
         dict(tipo="suelo_vivo", u=C[0], v=C[1], radio=10, segs=320, tierra=WX + "tileset/aeriepeaks/aeriepeaksrockymudbase.png", conFrente=False, escala=1.6, op=op, bulto=.02, hoja="#5d7a34", hoja2="#8a9a48", anchoCamino=1.0, caminos=[[q(-9, 2.6), q(-4, 1.5), q(-1.2, .6), q(-.6, -1.2), q(-.9, -5)]]),
         dict(tipo="mar", decorado=True, altura=V + "mapas/interior_playa.png", relieve=rel, nivel=[[0, 0], [.3, 0], [1.2, NV]], u=q(4, 0)[0], v=C[1], abre=[[0, 0], [.4, 0], [1.5, 160]], segs=320, op=op, hondo="#0f4a5a", claro="#48aca2", cielo="#f0dcb8", espuma="#f8f4ea")]
    for i, (n, x, z, a, g) in enumerate((("trollhut01", -3.0, -2.6, 2.5, -70), ("trollhutsmall01", .9, -3.3, 2.1, -110), ("trollhut01", -1.0, -5.6, 2.7, -88), ("trollhutsmall01", -5.4, -.6, 2.1, -40))): L.append(m3(q, TH + n + ".glb", x, z, alto=a, giro=g, mancha=1.1, zoom=zs, fondo=True, decorado=i > 1))
    fir = riega(r, 34, (-10, -1.5, -9, 6), 1.2, (1.5, 3.2), lambda x, z: x < -6.6 or z < -7.2 or z > 3.6); ma = riega(r, 120, (-8, 1.6, -6, 4), .42, (.10, .34), lambda x, z: math.hypot(x + .3, z - .5) > .9 and abs(x + .9) > .55 and min(math.hypot(x + 2.05, z - .75), math.hypot(x - .40, z - .85)) > .55); ro = riega(r, 14, (1.6, 3.6, -7, 6), .8, (.2, .6), lambda x, z: abs(z) > 1.2)
    AR = WX + "world/lordaeron/arathi/passivedoodads/rocks/arathirock0"
    L += [dict(tipo="arboles", puntos=pts(q, fir), alto=2.2, semilla=1, op=zs, modelos=[alfa(AP + f"trees/aeriepeaksfir0{k}.glb") for k in (1, 2)]), dict(tipo="arboles", puntos=pts(q, ma), alto=.2, semilla=2, op=zs, modelos=[V + f"modelos/alfa/{k}.glb" for k in ("aeriepeaksbush01", "aeriepeaksbush02", "arathiplant03")]), dict(tipo="arboles", puntos=pts(q, ro), alto=.4, semilla=3, op=zs, modelos=[AR + f"{k}.glb" for k in (1, 4)])]
    TR = W + "generic/troll/passivedoodads/"
    for x in (-1.75, .15): L.append(m3(q, TR + "skultikis/skulltiki.glb", x, .35, alto=.85, giro=-90, zoom=zs, mancha=.35, fondo=True))
    EX = [NPC + "pv_primigenia_cuernorroto.glb"] * 2      # vecinas del pueblo amigo: los Vilrama son los enemigos de P4B
    for i, (x, z, g, an) in enumerate(((-2.05, .75, -60, "Stand"), (.40, .85, -120, "Stand"))): L.append(m3(q, EX[i], x, z, alto=.60, giro=g, mancha=.3, zoom=zs, fase=.9 * i, ancla=f"guardia{i + 1}", decorado=True, posa="de guardia en la entrada", vuelve="vecinas del mismo pueblo", anims=[[0, an]]))
    PX = (-1.55, -1.55); L.append(m3(q, NPC + "pv_primigenia_cuernorroto.glb", *PX, alto=.60, giro=[[0, -62], [f, -62]], mancha=.32, zoom=zs, ancla="primigenia", camina=[[2.6, *q(-1.75, -2.4)], [B["busca"], *q(-1.10, -.55)]], anims=[[0, "Walk", .9], [B["busca"], "Stand"], [B["capitan"] + .75, "EmoteTalkExclamation", 1.0, False]]))
    ta = B["busca"] + .02; L.append(dict(tipo="cartel_vuela", u=q(-.62, .95)[0], v=q(0, .95)[1], giro=-10, alto=.62, base=.26, arranca=ta, zoom=zs, titulo="SE BUSCA", texto=["Capitán", "de la guardia"], ancla="cartel", incl=[[ta, 0], [ta + .5, -35], [6.6, -18]], ruta=[[ta, *q(-.60, 1.40), H + .66], [ta + .55, *q(-.15, 1.62), H + 1.15], [ta + 1.15, *q(.62, .95), H + 1.22], [ta + 1.9, *q(1.45, -.35), H + 1.45], [f, *q(2.0, -.85), H + 1.68]]))
    L.append(dict(tipo="aves", vuelve="gaviotas de otra costa", decorado=True, u=q(3.2, 0)[0], v=q(0, -3)[1], radio=2.8, alto=2.4, n=7, tam=.17, color="#efe9dc", ala="#c9c6bd", t0=1.2, op=[[1.2, 0], [1.9, 1]], semilla=4))
    for x in (-1.75, .15): L.append(dict(tipo="farol", vuelve="lumbre de los tótems", u=q(x, 0)[0], v=q(0, .55)[1], dy=.55, color="#ff9a48", int=1.0, dist=2.0, halo=.003, decorado=True, op=op))
    L.append(cielo("#3f7ab8", "#f8d6a2", "#6a8f92", [[0, 0], [.4, 0], [1.4, 1]], .5))
    L.append(pro([[0, [40, 44, 20]], [1.4, [44, 27, 20]], [f, [46, 24, 18]]], dict(dir=[.95, -.3], fuerza=[[0, .03], [3.6, .06], [ta, .30], [f, .16]], vel=1.6), dict(densidad=[[0, .003], [.4, .004], [1.5, .018], [f, .018]], base=.0, alto=1.5, dia=1.0, color="#c9bfa4", rayo="#ffe0a8", rayos=.7, horizonte=[[0, 0], [.4, 0], [1.5, .55]], max=80, grumos=.7, g=.55),
                 dict(obturador=.55, apertura=[[0, 6], [2.6, 5], [B["cartel"], 3.8], [f, 4.5]], foco=1.0, sol=.013), dict(k=.30, umbral=.78, abre=.85), dict(exposicion=[[0, 1.02], [1.4, 1.08], [f, 1.08]], contraste=1.07, sat=1.0, vineta=.28, grano=.010, sombras="#d0dcf2", luces="#fff0d0")))
    b = cam_(q); a = abs_(q); cam = [dict(t=0, u=.70, v=.74, dist=22, incl=54, giro=0, y=0), a(1.4, -.8, -1.4, 9.4, 33, -20, 1.4), a(B["entrada"], -.75, .1, 5.0, 28, -10, 1.35), a(B["cartel"] + .1, -.62, .90, 2.15, 27, -5, 1.38), a(B["busca"] - .1, -.62, .92, 1.85, 27, -7, 1.40), a(ta + .7, -.35, .65, 2.7, 27, -2, 1.60), a(ta + 1.35, .30, .10, 3.0, 27, 8, 1.80), a(ta + 1.9, 1.05, -.30, 2.9, 28, 13, 2.15), a(f, 1.75, -.80, 2.7, 28, 16, 2.38)]
    return con(toma("«a la entrada hay un cartel: se busca» → el viento de la costa se lo arranca al tablón y el papel pasa volando frente a quien lo mandó clavar, hacia el mar → principio 1", "P4A · n.º 4 · p4_2 (entra a los 4 s)", f, cam, L, "#17150f", 1.5, .60, .06)), \
        [[B["poblado"], "nombre de zona POBLADO SAÑADIENTE"], [B["cartel"], "papel que aletea (SFX)"], [ta, "arrancón de papel y viento (SFX)"]]


# ======================================================================================================================
# P3E «el mejor viaje de toda la lista» (p3_0): el morral se desenrolla sobre el mundo, catorce bolsillos; de cuatro asoma el sitio al que te manda
B3E = dict(numero=0, dos=1.34, morral=3.24, catorce=4.82, casillas=5.38, mejor=6.98, viaje=7.36, lista=8.82, fin=9.98)


def p3e():
    B, f = B3E, B3E["fin"]; C = (.52, .56); q = sitio(C); LA, AN = 8.6, 3.0; X0 = -LA / 2; abren = {2: 6.72, 5: 7.12, 8: 7.52, 11: 7.92}
    L = [dict(tipo="mapa", textura=V + "mapas/mundo_4k.jpg", segs=8, falda="#2a1c14", quema=.9, sat=.95), dict(tipo="morral", decorado=True, u=q(X0, 0)[0], v=C[1], largo=LA, ancho=AN, rollo=.17, zoom=[[0, .001], [.05, .001], [.55, 1]], y=[[0, 3.2], [.10, 3.2], [.70, .02], [.84, .12], [.98, .02]], abre=[[0, .05], [1.25, .05], [3.55, 1]], enciende=B["catorce"] - .35, paso=.062, abren={str(k): v for k, v in abren.items()}, ancla="bolsillo")]
    pb = lambda i: (X0 + LA * ((i >> 1) + .72) / 7.45, (.25 if i % 2 else -.23) * AN - .30); sale = lambda t: dict(t0=t - .02, zoom=[[t, .02], [t + .45, 1.10], [t + .62, 1]], dy=[[t, .05], [t + .45, .50], [t + .62, .30]])
    k = list(abren.items())
    L.append(m3(q, BARCO, *pb(k[0][0]), ancho=1.45, giro=35, mancha=False, ancla="barcos", vuelve="maqueta de la primera pista", posa="maqueta que asoma del bolsillo", **sale(k[0][1]))); L.append(m3(q, PUENTE, *pb(k[1][0]), ancho=1.45, giro=-24, mancha=False, ancla="puente", vuelve="maqueta de la segunda pista", posa="maqueta que asoma del bolsillo", **sale(k[1][1])))
    AR = WX + "world/lordaeron/arathi/passivedoodads/rocks/arathirock0"; x, z = pb(k[2][0])
    for i, (dx, dz, a, g) in enumerate(((-.40, -.12, .74, 20), (.40, -.14, .82, 200), (0, -.36, .95, 90))): L.append(m3(q, AR + f"{(1, 3, 4)[i]}.glb", x + dx, z + dz, alto=a, giro=g, mancha=False, fondo=True, **sale(k[2][1])))
    L.append(m3(q, NPC + "pv_raptor_sangrecienaga.glb", x, z + .16, alto=.52, giro=-78, mancha=False, ancla="cueva", vuelve="maqueta de la tercera pista", anims=[[0, "Stand"], [k[2][1] + .5, "EmoteRoar", 1.0, False], [k[2][1] + 1.9, "Stand"]], **sale(k[2][1])))
    x, z = pb(k[3][0]); L.append(dict(tipo="salto_agua", rocas=[AR + "7.glb", AR + "8.glb", AR + "4.glb"], u=q(x, 0)[0], v=q(0, z)[1], alto=1.05, giro=-12, ancla="cascada", zoom=sale(k[3][1])["zoom"], y=sale(k[3][1])["dy"]))
    for i, t in abren.items(): x, z = pb(i); L.append(dict(tipo="farol", vuelve="luz del bolsillo abierto", u=q(x, 0)[0], v=q(0, z)[1], dy=.30, color="#ffd48a", int=1.5, dist=1.7, halo=.003, op=[[t, 0], [t + .35, 1], [f, 1]]))
    L.append(dict(tipo="polvo", u=q(X0 + .1, 0)[0], v=C[1], radio=.008, n=130, t0=.70, dur=.25, tam=.20, vel=1.0, sube=.4, vida=1.1, color="#e6d2a4", trozos=0)); L.append(dict(tipo="polvo", u=q(X0 + LA, 0)[0], v=C[1], radio=.006, n=90, t0=3.5, dur=.2, tam=.18, vel=.9, sube=.4, vida=1.0, color="#e6d2a4", trozos=0))
    L.append(cielo("#5a4a3a", "#f0c88c", "#6a4a2c", [[0, 1], [f, 1]], .4))
    L.append(pro([[0, [-46, 34, 24]], [f, [-50, 26, 26]]], dict(dir=[.8, .1], fuerza=.03, vel=1), dict(densidad=[[0, .006], [f, .010]], base=.0, alto=1.2, dia=1.0, color="#d8b888", rayo="#ffdca0", rayos=.7, horizonte=.5, max=60, grumos=.7, g=.55), dict(obturador=.55, apertura=[[0, 5], [B["morral"], 4], [B["mejor"], 3.8], [f, 5.5]], foco=1.0, sol=.013), dict(k=.30, umbral=.80, abre=.85), dict(exposicion=1.06, contraste=1.07, sat=1.02, vineta=.30, grano=.010, sombras="#dcd6ee", luces="#ffecc8")))
    # hasta 5,75 s la ficha del puesto tapa la franja de abajo a la izquierda: el cuero va en la mitad de arriba
    b = abs_(q); cam = [b(0, X0 + 1.4, 1.35, 7.4, 37, -12, .15), b(B["dos"], X0 + 1.7, 1.15, 5.4, 32, -14, .10), b(2.5, -.6, 1.25, 5.0, 31, -10, .10), b(B["morral"] + .4, .6, 1.3, 6.2, 36, -3, .05), b(B["catorce"], .2, 1.45, 9.4, 46, 0, .0), b(B["casillas"] + .35, .1, 1.30, 9.2, 47, 2, .0), b(abren[2] + .25, pb(2)[0] + .5, -.35, 3.6, 31, -11, .42), b(abren[5] + .35, pb(5)[0] + .5, .2, 3.7, 31, -5, .42), b(abren[8] + .30, pb(8)[0] + .35, -.2, 3.7, 31, 5, .45), b(abren[11] + .45, pb(11)[0] - .1, .2, 3.9, 32, 10, .48), b(B["lista"] + .35, .25, .15, 9.0, 40, 5, .2), b(f, .25, .15, 9.5, 42, 3, .2)]
    return con(toma("«el mejor viaje de toda la lista» → el morral se desenrolla de golpe sobre el mapa del mundo, se cuentan catorce bolsillos y de cuatro asoma el sitio al que te manda: los barcos, el puente, la cueva y la cascada → principio 1", "P3E · n.º 3 Morral de expedicionario · p3_0", f, cam, L, "#1a130b", 1.5, .60, .07)), \
        [[.7, "golpe de cuero (SFX)"], [1.3, "cuero que se desenrolla (SFX)"], [B["catorce"], "catorce broches, uno por uno (SFX)"], [B["casillas"], "«14» sobre el morral (después de la ficha)"]]


# ======================================================================================================================
# P3D «un mapa del tesoro que te acompaña quince niveles» (p3_6 desde 3 s): caminas sobre tu propio mapa mientras pasan los días; el papel se dobla,
# se mancha y se le comen las orillas, y la X sigue en su sitio
B3D = dict(cincuenta=.82, mapa=2.66, tesoro=3.08, quince=4.44, fin=6.40)


def p3d():
    B, f = B3D, B3D["fin"]; C = (.60, .44); q = sitio(C); A = 6.4; AL = A * .7036; caja = [.55, .30, .95, .70]; tr = [[.600, .585], [.640, .520], [.690, .545], [.735, .480], [.775, .500], [.808, .4535]]
    en = lambda u, v: (((u - caja[0]) / (caja[2] - caja[0]) - .5) * A * .89, ((v - caja[1]) / (caja[3] - caja[1]) - .5) * (AL - A * .11))
    P = [en(*p) for p in tr]; T = [.35, 1.55, 2.66, 3.65, 4.65, 5.55]
    L = [dict(tipo="mapa", textura=V + "mapas/mundo_4k.jpg", segs=8, falda="#2a1c14", quema=.9, sat=.95),
         dict(tipo="rollo_tinta", vuelve="el mapa del tesoro, ya no el acertijo", u=C[0], v=C[1], ancho=A, alto=AL, rollo=.12, y=.03, abre=[[0, .55], [.55, 1]], vieja=[[0, .0], [B["mapa"], .10], [B["quince"], .45], [5.6, 1]], ancla="mapa", cara=dict(mapa=V + "mapas/interior_4k.jpg", caja=caja, trazo=tr, marca=tr[-1]))]
    L.append(m3(q, GU, *P[0], alto=.56, mancha=.3, dy=.05, vuelve="el protagonista del video", ancla="tu", camina=[[t, *q(*p)] for t, p in zip(T, P)], anims=[[0, "Walk", 1.05], [T[-1], "EmoteShout", 1.0, False]]))
    L.append(cielo("#4a5a78", "#f0cf98", "#6a5030", [[0, 1], [f, 1]], .4))
    dia = []                                                                     # los días pasan: el sol da vueltas y las sombras barren el papel
    for i in range(13):
        a = math.radians(200 - 140 * ((i % 4) / 3)); dia.append([round(.0 + i * (f - .5) / 12, 2), [round(46 * math.cos(a), 1), [16, 42, 42, 16][i % 4], round(20 + 10 * math.sin(a), 1)]])
    L.append(pro(dia, dict(dir=[.8, .1], fuerza=.03, vel=1), dict(densidad=.006, base=.0, alto=1.2, dia=1.0, color="#d8c094", rayo="#ffe0a8", rayos=.6, horizonte=.4, max=60, grumos=.7, g=.55), dict(obturador=.5, apertura=[[0, 5], [f, 4.5]], foco=1.0, sol=.012), dict(k=.26, umbral=.82, abre=.8), dict(exposicion=1.04, contraste=1.06, sat=1.0, vineta=.30, grano=.010, sombras="#d6d8f0", luces="#ffecc8"), nubes=.25))
    b = abs_(q); cam = [b(0, P[0][0] + .5, P[0][1] - .2, 2.9, 38, -14, .2), b(B["cincuenta"], P[0][0] + .6, P[0][1] - .3, 3.3, 34, -10, .25), b(B["mapa"], P[2][0] + .1, P[2][1] - .1, 4.2, 42, -4, .2), b(B["quince"], (P[3][0] + P[4][0]) / 2, P[4][1] + .1, 3.3, 40, 3, .2), b(5.4, P[5][0] - .45, P[5][1] + .25, 2.8, 38, 9, .2), b(f, P[5][0] - .75, P[5][1] + .45, 4.4, 47, 12, .1)]
    return con(toma("«un mapa del tesoro que te acompaña quince niveles» → caminas encima de tu propio mapa mientras los días pasan en segundos: el papel se dobla, se mancha y se le comen las orillas, y la X sigue ahí → principio 1", "P3D · n.º 3 Morral de expedicionario · p3_6 (entra a los 3 s)", f, cam, L, "#1a130b", 1.5, .62, .07)), \
        [[B["cincuenta"], "«NIVEL 35 → 51» arriba, sube con la voz"], [B["tesoro"], "papel que cruje (SFX)"], [5.55, "la X del tesoro (ancla mapa)"]]


# ======================================================================================================================
# P2D «una historia sin ningún sentido hasta el final» (p2_0): tres bolas de cristal, una con un robot en la arena, otra con un zepelín en la nieve y la
# última con una mesa entre cenizas; se nublan las tres y solo la última se aclara, con la bolsa roja dentro
B2D = dict(numero=0, cincuenta=1.32, bolsa=4.56, roja=5.10, dieciseis=5.62, historia=7.92, sentido=9.08, final=10.18, fin=11.35)


def p2d():
    B, f = B2D, B2D["fin"]; C = (.50, .52); q = sitio(C); R = .95; xs = (-2.7, 0, 2.7); pi = R * .76; zf = [[0, 0], [B["sentido"] - .9, 0], [B["sentido"], 1], [f, 1]]; BR = V + "modelos/bolsa_roja.glb"; HU = W + "generic/human/passivedoodads/"
    L = [dict(tipo="mapa", textura=V + "mapas/mundo_4k.jpg", segs=8, falda="#2a1c14", quema=.9, sat=.95)]
    for i, (s, ci, n, co, nb) in enumerate((("tileset/tanaris/tanarissandbase01.png", "#f0c878", 160, "#f0d49a", "#e8c88a"), ("tileset/winterspringgrove/winterspringsnowsolid.png", "#9cc4ee", 420, "#ffffff", "#d4e2ff"), ("tileset/burningstepps/burningsteppsash01.png", "#c8603a", 260, "#ffb27a", "#c89a90"))):
        L.append(dict(tipo="bola", decorado=True, u=q(xs[i], 0)[0], v=C[1], radio=R, suelo=WX + s, cielo=ci, copos=n, color=co, niebla2=nb, semilla=3 + i, tam=(.022, .034, .024)[i], ancla=f"bola{i + 1}", niebla=zf if i < 2 else [[0, 0], [B["historia"] - .1, 0], [B["sentido"], 1], [B["final"] - .25, 1], [B["final"] + .35, 0]]))
        L.append(dict(tipo="farol", vuelve="luz de cada bola", u=q(xs[i], 0)[0], v=q(0, .35)[1], dy=pi + .62, color=("#ffd08a", "#bcd8ff", "#ff8a4a")[i], int=1.3, dist=1.7, decorado=True, halo=.0001))
    L.append(m3(q, NPC + "pv_mecha.glb", xs[0], .05, alto=.80, dy=pi, giro=[[0, -120], [2.2, -70]], mancha=.35, ancla="robot", decorado=True, fondo=True, vuelve="el robot de Tanaris, dentro de la bola", anims=[[0, "Stand"], [1.5, "Walk", 1.0], [3.6, "Stand"]]))
    L.append(m3(q, W + "wmo/transports/transport_zeppelin/transport_zeppelin.glb", 0, 0, ancho=1.05, dy=[[0, pi + .32], [2, pi + .44], [4, pi + .34], [6, pi + .44], [f, pi + .34]], giro=[[0, 20], [f, 150]], mancha=False, ancla="zepelin", vuelve="el zepelín de Vista Eterna, dentro de la bola", posa="flota y gira dentro de la bola"))
    L.append(m3(q, HU + "tables/inntablesmall.glb", xs[2], .05, alto=.36, dy=pi, giro=14, mancha=.4, ancla="mesa", vuelve="la mesa de las Estepas, dentro de la bola", posa="es una mesa"))
    BS = "world/khazmodan/burningsteppes/passivedoodads/rocks/burningsteppesboulders0"
    # la bolsa: cae sobre el mapa cuando la voz la nombra, y se mete en la última bola
    yb = pi + .37; tj = B["historia"] - .15
    L.append(m3(q, BR, .95, 1.55, ancho=.92, mancha=.4, giro=[[4.2, -30], [5.2, 24], [tj, 24], [tj + .7, 60]], t0=B["bolsa"] - .35, t1=B["sentido"] + .1, ancla="bolsa", posa="descansa en el mapa mientras se cuentan sus casillas", camina=[[tj, *q(.95, 1.55)], [tj + .75, *q(xs[2], .05)]], dy=[[B["bolsa"] - .35, 3.0], [B["roja"] - .25, 0], [B["roja"] - .05, .14], [B["roja"] + .12, 0], [tj, 0], [tj + .40, 2.5], [tj + .75, yb]], zoom=[[tj + .10, 1], [tj + .75, .34]]))
    L.append(m3(q, BR, xs[2], .05, ancho=.31, dy=yb, giro=60, mancha=False, t0=B["sentido"] + .1, ancla="bolsa_final", vuelve="la misma bolsa, ya en su mesa", posa="queda sobre la mesa"))
    L.append(dict(tipo="polvo", u=q(.95, 0)[0], v=q(0, 1.55)[1], radio=.004, n=60, t0=B["roja"] - .25, dur=.2, tam=.28, vel=.8, sube=.35, vida=.9, color="#e6d2a4", trozos=0)); L.append(dict(tipo="farol", vuelve="brillo de la bolsa", u=q(xs[2], 0)[0], v=q(0, .3)[1], dy=yb + .25, color="#ff5a40", int=2.4, dist=1.3, halo=.003, decorado=True, op=[[0, 0], [B["final"] - .1, 0], [B["final"] + .4, 1]]))
    L.append(cielo("#2a2438", "#c08a5a", "#4a3222", [[0, 1], [f, 1]], .5, "#e8c8a0"))
    L.append(pro([[0, [-40, 34, 26]], [f, [-44, 28, 24]]], dict(dir=[.8, .1], fuerza=.02, vel=1), dict(densidad=.014, base=.0, alto=1.4, dia=.8, color="#a88a70", rayo="#ffd8a0", rayos=.7, horizonte=.5, max=60, grumos=.7, g=.55), dict(obturador=.5, apertura=[[0, 4.5], [B["bolsa"], 4.5], [B["final"], 3.8], [f, 3.8]], foco=1.0, sol=.012), dict(k=.32, umbral=.76, abre=.9), dict(exposicion=[[0, 1.02], [B["sentido"], .92], [B["final"], 1.05]], contraste=1.07, sat=1.03, vineta=.32, grano=.010, sombras="#d6d2f0", luces="#ffeccc")))
    # la ficha del puesto (hasta 5,75 s) tapa abajo a la izquierda: cada bola pasa por la mitad de arriba
    b = abs_(q); cam = [b(0, -1.2, .7, 9.5, 33, -14, .55), b(1.5, xs[0] + .35, .35, 4.1, 27, -11, .72), b(2.5, xs[0] + .45, .35, 3.9, 27, -7, .86), b(3.6, xs[1] + .25, .35, 4.5, 27, 0, 1.0), b(B["bolsa"] - .1, 1.1, .9, 6.0, 28, 5, .98), b(B["dieciseis"] + .3, 1.15, 1.0, 5.8, 28, 8, .95), b(7.4, 1.35, .9, 5.7, 28, 4, .95), b(tj + .85, 1.7, .5, 5.8, 29, 2, .95), b(B["sentido"] + .1, .4, .3, 8.0, 29, 0, .95), b(B["final"], xs[2] - .5, .3, 4.6, 28, 5, .98), b(f, xs[2], .15, 2.7, 27, 9, 1.05)]
    return con(toma("«una historia sin ningún sentido hasta el final» → tres bolas de cristal: un robot en la arena, un zepelín en la nieve y una mesa entre cenizas; la bolsa roja salta a la última, las tres se nublan y solo esa se aclara → principio 1", "P2D · n.º 2 bolsa roja · p2_0", f, cam, L, "#130e10", 1.4, .58, .07)), \
        [[B["roja"], "golpe suave de bolsa (SFX)"], [B["dieciseis"], "«16 CASILLAS» arriba a la derecha (ancla bolsa)"], [B["historia"], "salto con brillo (SFX)"], [B["sentido"], "remolino de niebla (SFX)"], [B["final"], "campanita (SFX)"]]


TOMAS_G = [("P3A", p3a), ("P10A", p10a), ("P10B", p10b), ("P4A", p4a), ("P3E", p3e), ("P3D", p3d), ("P2D", p2d)]
