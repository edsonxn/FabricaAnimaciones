# -*- coding: utf-8 -*-
"""Tomas Atlas de wow_premios_viaje (Gavilán).   python videos/wow_premios_viaje/atlas/tomas.py  →  tomas/<Tn>.json + tomas/_eventos2d.json

P5B «La mesa puesta» (n.º 5, frases p5_4 y p5_5): el mapa se moja y se vuelve playa; un aventurero pone la mesa en el bote roto ala por
ala y botella por botella; el mar se abomba y sale Negolash a cenar; al decir «reservación» se clava el letrero y el aventurero le hace
la reverencia. Los segundos de BEATS salen de las palabras de timeline.json; se cambian aquí y todo se recoloca."""
import json
import math
import os

import numpy as np
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from con_alfa import alfa, criatura

A = os.path.dirname(os.path.abspath(__file__))
V = "/videos/wow_premios_viaje/atlas/"
WX = "/videos/_kit_atlas3d/wx/"
W = WX + "world/"
D = 100 * 2732 / 4096
ALT = np.load(os.path.join(A, "mapas/tuercespina_relieve.npy"))
ALT_COSTA = np.load(os.path.join(A, "mapas/tuercespina_costa.npy"))   # P5A: costa oeste a mano
R = 3.0                    # unidades que vale 1.0 del relieve
MAR = .30                  # nivel del mar (0,10 del relieve)

# segundos locales de cada palabra: timeline.json (p5_4 empieza en 404,99; la vuelta al mapa cae en «Al volver», 15,4)
BEATS = dict(bote=1.9, playa=3.2, mesa=5.0, diez=6.0, vino=8.5, finvino=10.2, emboscada=11.4, reservacion=13.75, fin=17.1)


def suelo(u, v):
    h, w = ALT.shape
    return float(ALT[min(h - 1, int(v * h)), min(w - 1, int(u * w))]) * R


def uv(dx, dz, c=(.3192, .8090)):
    """desplazamiento en unidades desde el bote → u, v"""
    return [round(c[0] + dx / 100, 5), round(c[1] + dz / D, 5)]


def p5b():
    B = BEATS
    c0 = (.3192, .8090)
    L = [dict(tipo="mapa", textura=V + "mapas/tuercespina_4k.jpg", altura=V + "mapas/tuercespina_relieve_rotulo.png", segs=700, falda="#3a2819", quema=.9, sat=.95, suavizar=0,
              relieve=[[0, 0], [1.5, 0], [3.3, R], [B["fin"] - 1.5, R], [B["fin"] - .5, 0]])]
    dentro = [[0, 0], [1.9, 0], [3.0, 1], [B["fin"] - 2.0, 1], [B["fin"] - 1.0, 0]]
    L.append(dict(tipo="suelo_vivo", u=c0[0] - .012, v=c0[1] - .012, radio=10.5, segs=230, tierra=WX + "tileset/tanaris/tanarissandbase01.png", conFrente=False, escala=1.5, op=dentro,
                  caminos=[[uv(-6.5, 1.2), uv(-3.2, .9), uv(-1.4, .4), uv(0, 0), uv(.6, -1.2), uv(1.0, -2.6), uv(2.0, -3.9)]], anchoCamino=1.9, bulto=.018, hoja="#a8864f", hoja2="#cdab6d"))
    L.append(dict(tipo="mar", altura=V + "mapas/tuercespina_relieve_rotulo.png", relieve=[[0, 0], [1.5, 0], [3.3, R], [B["fin"] - 1.5, R], [B["fin"] - .5, 0]],
                  nivel=[[0, 0], [1.5, .02], [3.3, MAR], [B["emboscada"] - 1.6, MAR], [B["emboscada"] - .7, MAR - .05], [B["emboscada"] + .2, MAR + .03], [B["emboscada"] + 1.6, MAR], [B["fin"] - 1.6, MAR], [B["fin"] - .5, .02]],
                  u=c0[0] + .004, v=c0[1], abre=[[0, 0], [1.4, .0], [3.4, 60], [3.6, 160], [B["fin"] - 1.75, 160], [B["fin"] - 1.5, 32], [B["fin"] - .9, 0]], segs=320,
                  hondo="#0c4354", claro="#3aa59b", cielo="#e0b391", espuma="#f6f0e2",
                  bulto=dict(sigue=CAMINO_NEGO(B), radio=.95, lomo=[[B["emboscada"] - 1.5, 0], [B["emboscada"] - .15, .55], [B["emboscada"] + .35, .10], [B["emboscada"] + 1.2, 0]],
                             estela=[[B["emboscada"] - 1.4, 0], [B["emboscada"] - .2, .55], [B["emboscada"] + .3, 1.25], [B["reservacion"] - .4, .8], [B["reservacion"] + 1.2, .35], [B["fin"], .2]])))
    # selva y palmeras: crecen mientras baja la cámara; nada en el pasillo de la cámara ni en la punta
    r = np.random.default_rng(12)
    pal, mata, selva = [], [], []
    libre = lambda p, L_, s: all(((p[0] - q[0]) * 100) ** 2 + ((p[1] - q[1]) * D) ** 2 > s * s for q in L_)
    for _ in range(9000):
        p = (r.uniform(.245, .338), r.uniform(.735, .832))
        h = suelo(*p)
        d = math.hypot((p[0] - c0[0]) * 100, (p[1] - c0[1]) * D)
        if h < .52 or d < 1.9:
            continue
        if h < .85 and len(pal) < 46 and libre(p, pal, 1.05 if d > 4 else .8):
            pal.append([round(p[0], 5), round(p[1], 5), round(r.uniform(1.0, 1.75), 2), int(r.integers(360))])
        elif h > .72 and len(selva) < 190 and libre(p, selva, .85) and libre(p, pal, .5) and d > 3.4:
            selva.append([round(p[0], 5), round(p[1], 5), round(r.uniform(1.3, 2.4), 2), int(r.integers(360))])
    for _ in range(9000):
        p = (c0[0] + r.normal(-.02, .03), c0[1] + r.normal(-.03, .04))
        if .50 < suelo(*p) < 1.6 and len(mata) < 330 and math.hypot((p[0] - c0[0]) * 100, (p[1] - c0[1]) * D) > 1.5 and not ((p[1] - c0[1]) * D > -.75 and (p[0] - c0[0]) * 100 > -3.2) and libre(p, mata, .22):
            mata.append([round(p[0], 5), round(p[1], 5), round(r.uniform(.12, .34), 2), int(r.integers(360))])
    def cuesta(p):                                                     # desnivel bajo el tronco: en una ladera, la palmera recta deja ver el hueco
        h = [suelo(p[0] + a / 100, p[1] + b / D) for a in (-.16, 0, .16) for b in (-.16, 0, .16)]
        return max(h) - min(h)
    pal = [p for p in pal if cuesta(p) < .11 and math.hypot((p[0] - c0[0]) * 100, (p[1] - c0[1]) * D) > 2.5]
    selva = [p for p in selva if cuesta(p) < .16]
    sale = [[0, 1], [B["fin"] - 1.8, 1], [B["fin"] - 1.0, 0]]
    T = "world/azeroth/stranglethorn/passivedoodads/"
    L.append(dict(tipo="arboles", puntos=pal, alto=1.5, semilla=3, crecer=[2.0, 3.6], op=sale, modelos=[alfa(f"world/kalimdor/durotar/passivedoodads/trees/durotarpalm0{i}_noanim.glb") for i in (1, 2, 3)]))
    L.append(dict(tipo="arboles", puntos=selva, alto=1.8, semilla=4, crecer=[3.5, 4.5], op=sale, modelos=[alfa(T + "trees/stranglethorntree01/stranglethorntree01.glb"), alfa(T + "trees/stranglethorntree04/stranglethorntree04.glb")]))
    L.append(dict(tipo="arboles", puntos=mata, alto=.25, semilla=5, crecer=[2.4, 3.8], op=sale, modelos=[alfa(T + f"detail/stranglethornfern0{i}.glb") for i in (1, 3, 4)] + [alfa(T + "detail/stranglethornplant02.glb")]))
    # ---------------------------------------------------------------- el bote y la mesa
    g = 8                                                            # rumbo del bote (proa al oeste, popa hacia el gigante)
    cs, sn = math.cos(math.radians(g)), math.sin(math.radians(g))
    rot = lambda x, z: (x * cs + z * sn, -x * sn + z * cs)
    piso = suelo(*c0)
    k = 1.95 / 9.5                                                   # escala del bote
    BORDA = .27                                                      # alto de la mesa sobre la arena
    ZF = B["fin"] - 1.62                                               # la mesa se va toda junta y rápido: encogida de a poco se desarmaba en el aire
    vive = dict(t0=1.75, t1=ZF + .10)
    ent = [[1.75, .01], [2.45, 1], [ZF, 1], [ZF + .09, .01]]
    L.append(dict(tipo="modelo", gltf=V + "modelos/bote_roto.glb", u=c0[0], v=c0[1], ancho=1.95, giro=g, nivel=-.25, zoom=ent, mancha=.80, manchaForma=[1.0, .42], ancla="bote", **vive))
    for i in (-1, 0, 1):
        x, z = rot(.05, i * .135)
        L.append(dict(tipo="modelo", gltf=W + "azeroth/redridge/passivedoodads/dockpieces/redridgedocksplank01.glb", u=uv(x, z)[0], v=uv(x, z)[1], ancho=1.22 + .05 * i * i, giro=g + i * .9, estiraY=.9, mancha=False,
                      dy=BORDA + piso - suelo(*uv(x, z)) - .036, zoom=ent, **vive))
    mesa = lambda x, z: (uv(*rot(x + .05, z)), BORDA + piso - suelo(*uv(*rot(x + .05, z))))
    H = W + "generic/human/passivedoodads/"
    p, dy = mesa(-.02, 0)
    L.append(dict(tipo="modelo", gltf=H + "candelabras/generalcandelabra01.glb", u=p[0], v=p[1], alto=.30, giro=g + 90, dy=dy, mancha=False, zoom=ent, oculta="_B4$", **vive))
    L.append(dict(tipo="farol", u=p[0], v=p[1], dy=dy + .33, color="#ffb45e", int=.55, dist=1.5, halo=.0022, t0=B["mesa"], op=[[0, 1], [B["fin"] - 2.0, 1], [B["fin"] - 1.6, 0]]))
    # el camarero: aventurero al pie de la proa, mirando a la mesa
    G = uv(-.98, .40)
    mira = 14
    L.append(dict(tipo="modelo", gltf=V + "modelos/guardia_botas.glb", u=G[0], v=G[1], alto=.46, giro=[[0, mira], [B["finvino"] + .2, mira], [B["finvino"] + .7, mira + 6]], mancha=.24, manchaNegra=True, dy=.022, zoom=ent, ancla="aventurero",
                  anims=[[2.3, "Stand"], [B["diez"] - .6, "EmoteTalkExclamation", 1.35], [B["vino"] - .2, "EmotePoint", 1.1], [B["finvino"] + .1, "Stand"], [B["emboscada"], "CombatWound", .8, False], [B["emboscada"] + .9, "Stand"], [B["reservacion"] - .35, "EmoteBow", .9, False], [B["reservacion"] + 1.9, "Stand"]], **vive))
    # diez alas y cinco botellas: salen de su mano y caen una por una
    eventos = []
    mano, T_ = uv(-.84, .37), .42

    def sirve(gltf, sitios, giros, **kw):
        pz = []
        for (x, z, t), gi in zip(sitios, giros):
            (u1, v1), h = mesa(x, z)
            pz.append(dict(t=round(t, 3), u=u1, v=v1, y=round(h + suelo(u1, v1), 4), giro=gi))
            eventos.append(round(t + T_, 2))
        L.append(dict(tipo="sirve", gltf=gltf, mano=[*mano, round(piso + .27, 3)], arco=.20, vuelo=T_, piezas=pz, sombra=1.0, t1=ZF + .10, zoom=[[ZF, 1], [ZF + .09, .01]], **kw))
    paso = (B["vino"] - .25 - B["diez"]) / 10
    sirve(H + "food&utensils/turkeyleg.glb", [(-.37 + .195 * (i // 2) + (.03 if i % 2 else 0), (-.135 if i % 2 else .135), B["diez"] + paso * i - .2) for i in range(10)],
          [[70, 110, 82, 98, 64, 120, 76, 104, 92, 80][i] * (-1 if i % 2 else 1) + g for i in range(10)], ancho=.17)
    paso = (B["finvino"] - .2 - B["vino"]) / 5
    sirve(H + "bottles/bottle01.glb", [(x, .03 if i % 2 else -.02, B["vino"] + paso * i - .1) for i, x in enumerate((-.40, -.27, -.14, .13, .30))], [40 * i for i in range(5)], alto=.17)
    # ---------------------------------------------------------------- Negolash
    te = B["emboscada"]; ZN = B["fin"] - 2.28                             # se hunde por donde salió, de cuerpo entero (encogerlo lo volvía muñeco)
    cam = CAMINO_NEGO(B)
    hondo = lambda q: -suelo(q[1], q[2])
    L.append(dict(tipo="modelo", gltf=criatura("pv_negolash"), camina=cam, alto=2.35, oculta="EyeGlow", ancla="negolash", t0=te - .6, t1=B["fin"] - 1.35, mancha=False,
                  dy=[[te - .6, -2.7], [te - .1, -2.15], [te + .75, -.10], [B["reservacion"], .06], [ZN, .02], [ZN + .55, -2.8]],
                  anims=[[te - .6, "SpellCastOmni", .8], [te + 1.0, "Walk", 1.0], [B["reservacion"] - .55, "Stand"]]))
    q = cam[0]
    golpes = [dict(u=q[1], v=q[2], t0=te - .12, n=2600, radio=.72, alto=2.3, dur=2.6, tam=.021, bruma=26, opBruma=.15), dict(u=q[1], v=q[2], t0=te + .22, n=1300, radio=.95, alto=1.1, dur=2.2, tam=.018, bruma=10, opBruma=.15)]
    for i, tp in enumerate(PISADAS(B)):                                  # cada paso levanta agua
        s = (tp - cam[1][0]) / (cam[-2][0] - cam[1][0])
        a, b = cam[1], cam[-2]
        golpes.append(dict(u=a[1] + (b[1] - a[1]) * s - .004, v=a[2] + (b[2] - a[2]) * s + (.005 if i % 2 else -.005), t0=tp, n=420, radio=.22, alto=.55, dur=1.5, tam=.016, bruma=5))
    q = cam[-1]; golpes += [dict(u=q[1], v=q[2], t0=ZN + .10, n=2200, radio=.70, alto=1.9, dur=1.5, tam=.021, bruma=22, opBruma=.15), dict(u=q[1], v=q[2], t0=ZN + .42, n=1200, radio=.55, alto=1.4, dur=1.3, tam=.019, bruma=10, opBruma=.15)]
    L.append(dict(tipo="salpica", y=MAR, t0=te - .12, golpes=golpes))
    L.append(dict(tipo="escurre", sigue=cam, y=MAR, alto=[[te, .6], [te + .8, 2.0]], ancho=.62, n=520, t0=te, t1=te + 4.2, op=[[te, 0], [te + .4, 1], [te + 1.6, .8], [te + 4.0, 0]]))
    # el remate: el letrero se clava en «reservación»
    lt = uv(-.80, -.50)
    L.append(dict(tipo="letrero_playa", u=lt[0], v=lt[1], ancho=1.15, alto=.56, poste=.50, giro=-22, ladea=-3, t0=B["reservacion"] - .2, t1=ZF + .10, sombra=.8, zoom=[[ZF, 1], [ZF + .09, .01]], ancla="letrero",
                  lineas=[["RESERVADO", .27, 168, "#ffe07a"], ["NEGOLASH", .76, 150, "#fff4dc"]]))
    # restos de la playa
    con = [[*uv(-1.9, .75), .16, 40], [*uv(-.55, .72), .10, 120], [*uv(.35, .62), .09, 10], [*uv(-2.5, .2), .13, 200], [*uv(-1.75, -.55), .11, 300]]
    L.append(dict(tipo="arboles", medida="mayor", alto=.12, semilla=6, crecer=[2.8, 3.6], op=sale, puntos=con[:3], modelos=[W + "kalimdor/azshara/passivedoodads/starfish/starfish02.glb"]))
    L.append(dict(tipo="arboles", medida="mayor", alto=.12, semilla=7, crecer=[2.8, 3.6], op=sale, puntos=con[3:], modelos=[W + "kalimdor/azshara/passivedoodads/seashells/azsharashell03.glb"]))
    L.append(dict(tipo="arboles", medida="mayor", alto=1.6, semilla=8, crecer=[2.6, 3.6], op=sale, puntos=[[*uv(-3.6, -.35), 1.5, 25]], modelos=[alfa("world/kalimdor/durotar/passivedoodads/trees/durotarpalmfallen02.glb")]))
    # cómo se llega: de Bahía del Botín a la playa
    L.append(dict(tipo="ruta", ruta=[[.2915, .7605], [.3035, .7645], [.3145, .7765], [.318, .789], [.3185, .802]], t0=.3, dur=1.7, guion=.9, hueco=.55, ancho=.26, color="#b3261e", op=[[0, 1], [2.2, 1], [2.8, 0]]))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#3f6796", horizonte="#f0b98a", abajo="#b98a6a", nubes=.55, nubeColor="#ffd9b0", op=[[0, 0], [2.6, 0], [3.5, 1], [B["fin"] - 1.6, 1], [B["fin"] - 1.2, 0]])))
    L.append(dict(tipo="aves", u=c0[0] + .03, v=c0[1] - .05, radio=3.2, alto=3.0, n=9, tam=.20, color="#efe9dc", ala="#c9c6bd", t0=3.0, op=[[3.0, 0], [3.6, 1], [te - .3, 1], [te + .6, 0]], semilla=4))
    f = B["fin"]
    L.append(dict(tipo="pro", muestras=24, sombraNubes=[[0, .35], [3, .3], [4, .12], [f, .3]],
                  sol=[[0, [-46, 62, 22]], [2.2, [-46, 58, 24]], [4.4, [-56, 27, 32]], [f - 2.0, [-58, 24, 32]], [f - .5, [-46, 62, 22]]],
                  viento=dict(dir=[-.9, .25], fuerza=[[0, .03], [3, .07], [te - .3, .07], [te + .2, .30], [te + 1.8, .09], [f, .05]], vel=1.5),
                  niebla=dict(densidad=[[0, .006], [2.6, .010], [4.2, .026], [f - 2, .024], [f - .6, .006]], base=.3, alto=1.5, dia=1.0, color="#b7a591", rayo="#ffcf9a", rayos=[[0, .25], [4, .55], [f - 2, .55], [f, .25]],
                              horizonte=[[0, 0], [2.8, 0], [4.0, .55], [f - 2, .55], [f - 1.2, 0]], max=70, grumos=.7, g=.55),
                  lente=dict(obturador=.5, apertura=[[0, 6], [3, 6.5], [4.6, 5], [te, 4], [f - 2, 4], [f, 6]], foco=1.0, sol=.016),
                  bloom=dict(k=.30, umbral=.74, abre=.8), ao=.55, aoRadio=.35,
                  color=dict(exposicion=[[0, 1.0], [3.6, 1.06], [f - 2, 1.06], [f, 1.0]], contraste=[[0, 1.02], [4.4, 1.10], [f - 2, 1.10], [f, 1.02]], sat=1.0, vineta=.28, grano=.010, sombras="#dfe9f7", luces="#fff1da")))
    c = lambda t, dx, dz, dist, incl, giro, y=None, **kw: dict(t=round(t, 2), u=uv(dx, dz)[0], v=uv(dx, dz)[1], dist=dist, incl=incl, giro=giro, **({"y": y} if y is not None else {}), **kw)
    cam3 = [dict(t=0, u=.335, v=.66, dist=62, incl=72, giro=0), dict(t=1.4, u=.322, v=.765, dist=36, incl=62, giro=-3),
            c(3.1, -.4, -.5, 13, 34, -14, .35), c(4.5, -.25, 0, 5.2, 21, -22, .45), c(5.9, -.27, .08, 2.35, 24, -29, .53), c(B["finvino"] - 1.3, -.17, .05, 2.1, 20, -16, .55),
            c(te - .1, .80, -.1, 4.7, 9, -21, .74), c(te + 1.2, 1.15, -.15, 6.0, 4, -25, 1.12), c(B["reservacion"] - .3, .76, -.15, 5.6, 5, -24, 1.02), c(B["reservacion"] + .9, .66, -.15, 5.2, 6, -22, 1.0),
            dict(t=f - .9, u=.318, v=.80, dist=26, incl=50, giro=-8, y=0), dict(t=f, u=.305, v=.735, dist=48, incl=70, giro=0, y=0)]
    E = dict(estrella="«ponerle la mesa» y «reservación» → un aventurero sirve diez alas y cinco vinos en el bote roto; el mar se abomba, sale el gigante a cenar y le clavan un letrero de RESERVADO → principio 1",
             _nota="P5B · n.º 5 Brújula de Smotts · frases p5_4 y p5_5", ancho=1920, alto=1080, fps=30, de=0, a=f, modulos=["/nucleo/atlas3d/capas_pro.js", V + "capas_premios.js"],
             fondo="#1a130b", near=.05, far=600, desenfoque=6, sombra=dict(min=5), ambientacion=dict(sol=1.5, relleno=.66, solTinte=.10), camara=cam3, capas=L)
    return E, eventos


def CAMINO_NEGO(B):
    te = B["emboscada"]
    return [[te - .7, *uv(3.05, -.75)], [te + .95, *uv(3.0, -.73)], [B["reservacion"] - .5, *uv(2.50, -.55)], [B["reservacion"] - .49, *uv(2.495, -.549)]]


def PISADAS(B):
    te = B["emboscada"]
    a, b = te + 1.15, B["reservacion"] - .6
    return [round(a + (b - a) * i / 2, 2) for i in range(3)]


# ======================================================================================================================
# P5A «El fajín» (p5_2 y p5_3): el «!» de misión se cae (nadie te la da) · Mok'rash cae en su islote · su fajín se desenrolla sobre el
# mar y la tela es la ruta hasta Bahía del Botín · la punta se levanta y señala al sur, donde vive el otro gigante
BA = dict(personaje=.74, fajin=2.64, suelta=4.12, mokrash=5.54, costa=7.22, capitan=10.50, bahia=12.46, alfanje=14.80, otro=16.28, fin=16.1)


def p5a():
    B, f = BA, BA["fin"]
    suelo = lambda u, v: float(ALT_COSTA[min(ALT_COSTA.shape[0] - 1, int(v * ALT_COSTA.shape[0])), min(ALT_COSTA.shape[1] - 1, int(u * ALT_COSTA.shape[1]))]) * R
    P0, TW = (.2315, .7115), (.2715, .7450)                     # islote de Mok'rash · centro de la ensenada
    L = []
    rel = [[0, 0], [1.3, 0], [2.9, R], [f - 1.5, R], [f - .35, 0]]
    niv = [[0, 0], [1.3, .02], [2.9, MAR], [f - 1.5, MAR], [f - .35, .02]]
    L.append(dict(tipo="mapa", textura=V + "mapas/tuercespina_4k.jpg", altura=V + "mapas/tuercespina_costa.png", segs=1100, falda="#3a2819", quema=.9, sat=.95, suavizar=0, relieve=rel))
    L.append(dict(tipo="mar", altura=V + "mapas/tuercespina_costa.png", relieve=rel, nivel=niv, u=.250, v=.728, abre=[[0, 0], [1.6, 0], [2.7, 60], [2.9, 160], [f - 1.7, 160], [f - 1.5, 45], [f - .85, 0]], segs=320, oleaje=.45,
                  hondo="#0f5563", claro="#46b3a4", cielo="#cfe3ea", espuma="#fbf8ee", bulto=dict(sigue=[[0, .3275, .845], [f, .3275, .845]], radio=.8, lomo=[[0, 0]], estela=[[0, 0]])))
    L.append(dict(tipo="suelo_vivo", u=.250, v=.724, radio=11.5, segs=300, tierra=WX + "tileset/tanaris/tanarissandbase01.png", conFrente=False, escala=1.5, op=[[0, 0], [1.7, 0], [2.8, 1], [f - 1.7, 1], [f - .9, 0]],
                  caminos=[[(.226, .705), (.2325, .708), (.2365, .7035)], [(.2325, .708), (.2315, .721)], [(.2565, .698), (.260, .708), (.2585, .716), (.262, .727), (.275, .729), (.290, .741), (.292, .762), (.277, .767), (.262, .768), (.246, .762), (.2405, .780), (.250, .806)]], anchoCamino=1.0, bulto=.018, hoja="#4f6a2c", hoja2="#7d8a3e"))
    # el «!» que se cae: no hay personaje que la dé
    L.append(dict(tipo="signo_cae", u=.262, v=.700, alto=3.0, t0=.15, cae=B["personaje"] + .15, giro=0))
    # selva alrededor de la bahía y palmeras del islote
    r = np.random.default_rng(21)
    libre = lambda p, L_, s: all(((p[0] - q[0]) * 100) ** 2 + ((p[1] - q[1]) * D) ** 2 > s * s for q in L_)
    pal, selva, mata = [], [], []
    for _ in range(14000):
        p = (r.uniform(.236, .335), r.uniform(.655, .832)); h = suelo(*p)
        if h < .52 or math.hypot((p[0] - TW[0]) * 100, (p[1] - TW[1]) * D) < 1.6:
            continue
        if h < .80 and len(pal) < 60 and libre(p, pal, .95):
            pal.append([round(p[0], 5), round(p[1], 5), round(r.uniform(.55, .95), 2), int(r.integers(360))])
        elif h > .66 and len(selva) < 260 and libre(p, selva, .66) and libre(p, pal, .4):
            selva.append([round(p[0], 5), round(p[1], 5), round(r.uniform(.7, 1.35), 2), int(r.integers(360))])
    for a, d_, al in ((.5, .62, .62), (1.1, .66, .50), (2.5, .60, .56), (3.3, .55, .44)):
        pal.append([round(P0[0] + math.cos(a) * d_ / 100, 5), round(P0[1] - math.sin(a) * d_ / D, 5), al, int(a * 90)])
    for _ in range(26):
        a, d_ = r.uniform(.2, 3.3), r.uniform(.45, .72); mata.append([round(P0[0] + math.cos(a) * d_ / 100, 5), round(P0[1] - math.sin(a) * d_ / D, 5), round(r.uniform(.07, .15), 2), int(r.integers(360))])
    T = "world/azeroth/stranglethorn/passivedoodads/"
    sale = [[0, 1], [f - 1.4, 1], [f - .8, 0]]
    L.append(dict(tipo="arboles", puntos=pal, alto=.8, semilla=3, crecer=[1.8, 3.1], op=sale, modelos=[alfa(f"world/kalimdor/durotar/passivedoodads/trees/durotarpalm0{i}_noanim.glb") for i in (1, 3)]))
    L.append(dict(tipo="arboles", puntos=selva, alto=1.0, semilla=4, crecer=[1.8, 3.1], op=sale, modelos=[alfa(T + "trees/stranglethorntree01/stranglethorntree01.glb"), alfa(T + "trees/stranglethorntree04/stranglethorntree04.glb")]))
    L.append(dict(tipo="arboles", puntos=mata, alto=.12, semilla=5, crecer=[2.0, 3.2], op=sale, modelos=[alfa(T + f"detail/stranglethornfern0{i}.glb") for i in (1, 3, 4)]))
    # Mok'rash y los dos que lo derriban
    zo = [[1.9, .01], [2.8, 1], [f - 1.4, 1], [f - .75, .01]]
    L.append(dict(tipo="modelo", gltf=criatura("pv_mokrash"), u=P0[0], v=P0[1], alto=1.25, giro=-62, oculta="EyeGlow|bubble|Geoset3$", mancha=.5, zoom=zo, ancla="mokrash", t0=1.9, t1=f - .7,
                  anims=[[1.9, "Stand"], [2.35, "AttackUnarmed", 1.1], [B["suelta"] - .45, "Death", .95, False]]))
    for g_, dx, dz, gi, an in ((WX + "npc_ok/trol_explorador_fustamusgo.glb", -.44, .80, 62, "EmoteCheer"), (WX + "npc_ok/grunt_pelea.glb", -.70, .36, 30, "EmoteCheer")):
        q = uv(dx, dz, P0)
        L.append(dict(tipo="modelo", gltf=g_, u=q[0], v=q[1], alto=.27, giro=gi, mancha=.2, zoom=zo, t0=1.9, t1=f - .7, anims=[[1.9, "Ready1H"], [2.3, "Attack1H", 1.25], [B["suelta"] - .1, "Ready1H"], [B["mokrash"] - .1, an]]))
    L.append(dict(tipo="polvo", u=P0[0], v=P0[1], radio=.0045, n=34, t0=round(B["suelta"] + .35, 2), dur=.25, tam=.55, vel=.45, sube=.30, vida=1.3, color="#dccba6", trozos=16, tamTrozo=.035, semilla=8))
    # Bahía del Botín y un barco pirata fondeado
    zt = lambda t0, d: [[t0, .01], [t0 + d, 1], [f - 1.4, 1], [f - .75, .01]]
    q = TW
    L.append(dict(tipo="modelo", gltf=W + "wmo/azeroth/buildings/stranglethorn_bootybay/bootybay.glb", u=q[0], v=q[1], ancho=4.6, giro=180, nivel=-39, oculta="tunnel|entrance|docks14$|exterior03", dy=[[0, MAR + .03 - suelo(*q)]], mancha=False, zoom=zt(9.1, 1.0), ancla="bahia", t0=9.1, t1=f - .7))
    b_ = (.2400, .7440)
    L.append(dict(tipo="modelo", gltf=W + "wmo/dungeon/md_pirateship/pirateship.glb", u=b_[0], v=b_[1], ancho=1.15, giro=28, nivel=0, dy=[[t, round(MAR - suelo(*b_) + .07 + .02 * math.sin(t * 1.3), 3)] for t in np.arange(2.5, f + .4, .4).round(2).tolist()], mancha=False, zoom=zt(7.9, .8), t0=7.9, t1=f - .7))
    ts = round(B["bahia"] + .1, 2)
    L.append(dict(tipo="salva", u=b_[0], v=b_[1], y=round(MAR + .16, 3), rumbo=-62, t0=ts, tam=.6, op=.3, n=18, tiros=[[ts, .0012, .0022], [ts + .22, .0, .0026], [ts + .44, -.0012, .0030]]))
    # el fajín: sale de su cintura, cruza el mar y al llegar señala al sur
    ruta = [[P0[0] + .0010, P0[1] + .0020, .34], [P0[0] + .0055, P0[1] + .0062, .06], [.2430, .7270, 0], [.2495, .7355, 0], [.2575, .7365, .06], [.2625, .7400, .22], [.2640, .7480, .30], [.2650, .7600, .28], [.2700, .7760, .22], [.2790, .7930, .12]]
    acc = [0]
    for a, b in zip(ruta, ruta[1:]):
        acc.append(acc[-1] + math.hypot((b[0] - a[0]) * 100, (b[1] - a[1]) * D))
    fr = lambda i: round(acc[i] / acc[-1], 3)
    L.append(dict(tipo="tela_ruta", ruta=ruta, ancho=.40, grosor=.17, letra="S", nivel=niv, alza=.075, t0=B["suelta"], ancla="fajin",
                  avance=[[B["suelta"], 0], [B["suelta"] + .9, fr(1)], [B["mokrash"] + 1.0, fr(2)], [B["capitan"], fr(4)], [B["bahia"] - .1, fr(5)], [B["alfanje"] - .3, fr(6)], [f - .5, .97], [f, 1]],
                  vuelo=[[0, 0], [f, 0]]))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#3f7fb8", horizonte="#cfe2e6", abajo="#8fb3ba", nubes=.5, nubeColor="#ffffff", op=[[0, 0], [2.2, 0], [3.0, 1], [f - 1.6, 1], [f - .9, 0]])))
    L.append(dict(tipo="pro", muestras=24, sombraNubes=[[0, .35], [3, .22], [f, .3]], sol=[[0, [-46, 62, 22]], [2.4, [-40, 58, 34]], [f, [-46, 62, 22]]],
                  viento=dict(dir=[.8, .3], fuerza=[[0, .03], [3, .06], [B["alfanje"] - .5, .16], [f, .05]], vel=1.4),
                  niebla=dict(densidad=[[0, .006], [2.9, .013], [f - 1.6, .013], [f - .5, .006]], base=.3, alto=1.4, dia=1.0, color="#bfd0d2", rayo="#fff0cf", rayos=.25, horizonte=[[0, 0], [2.4, 0], [3.2, .5], [f - 1.7, .5], [f - 1.0, 0]], max=70, grumos=.6, g=.5),
                  lente=dict(obturador=.5, apertura=[[0, 6], [2.6, 6.5], [3.6, 5], [f - 1.6, 6], [f, 6]], foco=1.0, sol=.014), bloom=dict(k=.24, umbral=.80, abre=.8), ao=.55, aoRadio=.35,
                  color=dict(exposicion=1.0, contraste=[[0, 1.02], [3.4, 1.08], [f - 1.6, 1.08], [f, 1.02]], sat=1.02, vineta=.24, grano=.010, sombras="#dce9f5", luces="#fff6e4")))
    cam = [dict(t=0, u=.268, v=.715, dist=27, incl=66, giro=0, y=0), dict(t=1.3, u=.258, v=.714, dist=20, incl=58, giro=-3, y=0), dict(t=3.1, u=.2335, v=.7105, dist=4.3, incl=26, giro=-24, y=.80), dict(t=5.2, u=.2342, v=.7125, dist=3.7, incl=30, giro=-15, y=.72),
           dict(t=7.4, u=.2395, v=.7215, dist=4.4, incl=30, giro=-4, y=.45), dict(t=B["capitan"], u=.2560, v=.7350, dist=5.6, incl=28, giro=9, y=.55), dict(t=B["bahia"] - .1, u=.2660, v=.7440, dist=5.8, incl=31, giro=14, y=.55), dict(t=B["alfanje"] - .5, u=.2655, v=.7480, dist=5.7, incl=33, giro=2, y=.5),
           dict(t=f - .35, u=.276, v=.772, dist=20, incl=60, giro=0, y=0), dict(t=f, u=.279, v=.775, dist=21.5, incl=64, giro=0, y=0)]
    E = dict(estrella="«fajín» y «Bahía del Botín» → cae Mok'rash en su islote y su fajín se desenrolla sobre el mar: la tela es la ruta hasta la ciudad, y la punta señala al sur, donde está el otro gigante → principio 1",
             _nota="P5A · n.º 5 Brújula de Smotts · frases p5_2 y p5_3", ancho=1920, alto=1080, fps=30, de=0, a=f, modulos=["/nucleo/atlas3d/capas_pro.js", V + "capas_premios.js"],
             fondo="#1a130b", near=.05, far=600, desenfoque=6, sombra=dict(min=5), ambientacion=dict(sol=1.55, relleno=.68, solTinte=.05), camara=cam, capas=L)
    ev = [[B["mokrash"], "placa MOK'RASH · élite 50 (ancla mokrash)"], [B["costa"], "rótulo «Costa oeste · Vega de Tuercespina»"], [B["capitan"] + .5, "tarjeta Capitán Smotts (clip o tarjeta: no hay modelo)"], [B["bahia"], "rótulo BAHÍA DEL BOTÍN (ancla bahia)"], [B["alfanje"], "ícono real del Alfanje del capitán junto a la punta (ancla fajin)"]]
    return E, ev


# ======================================================================================================================
# P5C «La brújula» (p5_0 desde «la Brújula de Smotts»): la tapa se abre sobre la selva · la aguja gira y se clava · la cámara atraviesa el
# cristal hasta el cofre que se abre entre la maleza · «cada tres minutos»: la sombra barre la esfera y la tapa se cierra
BC = dict(brujula=.10, smotts=.90, usas=1.80, libre=2.70, senala=3.70, cofre=4.30, cercano=5.60, cada=6.30, minutos=7.30, fin=8.8)


def p5c():
    B, f = BC, BC["fin"]
    C, K, Y = (.3090, .5335), (.3180, .5050), 4.3                 # centro de la brújula · cofre · altura de la brújula
    yk = suelo(*K)
    th = math.degrees(math.atan2((C[1] - K[1]) * D, (K[0] - C[0]) * 100))
    def ve(t):                                                    # rumbo en la esfera hacia donde se VE el cofre desde la cámara en t (la brújula flota: el rumbo del mapa no coincide en pantalla)
        a = np.array([C[0] + .002, C[1] - .004, 7.2, 63, Y - .3]); b = np.array([K[0], K[1], 2.3, 33, yk + .16]); a0 = np.array([C[0] - .0185, C[1] + .008, 10, 66, Y])
        k = (t - 3.7) / 1.35 if t > 3.7 else (3.7 - t) / 1.0; m = a + ((b if t > 3.7 else a0) - a) * k * k * (3 - 2 * k); i_ = math.radians(m[3])
        cx, cy, cz = (m[0] - .5) * 100, m[4] + m[2] * math.sin(i_), (m[1] - .5) * D + m[2] * math.cos(i_); qx, qy, qz = (K[0] - .5) * 100, yk + .2, (K[1] - .5) * D; s = (cy - Y) / (cy - qy)
        return round(math.degrees(math.atan2((C[1] - .5) * D - (cz + (qz - cz) * s), cx + (qx - cx) * s - (C[0] - .5) * 100)), 1)
    rel = [[0, 0], [1.7, 0], [3.0, R], [B["cada"] + .1, R], [B["cada"] + 1.1, 0]]
    L = [dict(tipo="mapa", textura=V + "mapas/tuercespina_4k.jpg", altura=V + "mapas/tuercespina_relieve.png", segs=700, falda="#3a2819", quema=.9, sat=.95, suavizar=0, relieve=rel)]
    r = np.random.default_rng(33)
    dist = lambda p, q: math.hypot((p[0] - q[0]) * 100, (p[1] - q[1]) * D)
    selva, alta, mata = [], [], []
    for _ in range(26000):
        p = (r.uniform(.268, .368), r.uniform(.425, .585)); dx, dz = (p[0] - K[0]) * 100, (p[1] - K[1]) * D
        if suelo(*p) < .55 or dist(p, K) < .62 or (-.2 < dz < 4.2 and abs(dx) < 1.05 + .12 * dz):
            continue
        g = [round(p[0], 5), round(p[1], 5)]
        if dz < -.8 and len(alta) < 90 and all(dist(p, q) > .95 for q in alta):
            alta.append(g + [round(r.uniform(1.2, 1.9), 2), int(r.integers(360))])
        elif len(selva) < 330 and all(dist(p, q) > .62 for q in selva) and all(dist(p, q) > .45 for q in alta):
            selva.append(g + [round(r.uniform(.65, 1.25), 2), int(r.integers(360))])
    for _ in range(4000):
        a, d_ = r.uniform(0, 6.283), abs(r.normal(.62, .55)); p = (K[0] + math.cos(a) * d_ / 100, K[1] + math.sin(a) * d_ / D)
        if d_ < .42 or (math.sin(a) > .2 and d_ < 2.4 and abs(math.cos(a) * d_) < .55) or len(mata) >= 190 or any(dist(p, q) < .10 for q in mata):
            continue
        mata.append([round(p[0], 5), round(p[1], 5), round(r.uniform(.10, .24), 2), int(r.integers(360))])
    T = "world/azeroth/stranglethorn/passivedoodads/"
    sale = [[0, 1], [B["cada"], 1], [B["cada"] + .6, 0]]
    L.append(dict(tipo="arboles", puntos=alta, alto=1.5, semilla=3, crecer=[3.5, 4.5], op=sale, modelos=[alfa(T + "trees/stranglethorntree01/stranglethorntree01.glb")]))
    pal = [p for i, p in enumerate(selva) if i % 2]; selva = [p for i, p in enumerate(selva) if not i % 2]      # desde arriba las copas de la selva son hexágonos: crecen cuando la cámara ya baja; antes, palmeras
    L.append(dict(tipo="arboles", puntos=[[u, v, round(a * .95, 2), g] for u, v, a, g in pal], alto=1.0, semilla=9, crecer=[2.0, 3.3], op=sale, modelos=[alfa(f"world/kalimdor/durotar/passivedoodads/trees/durotarpalm0{i}_noanim.glb") for i in (1, 3)]))
    L.append(dict(tipo="arboles", puntos=selva, alto=1.0, semilla=4, crecer=[3.5, 4.5], op=sale, modelos=[alfa(T + "trees/stranglethorntree04/stranglethorntree04.glb"), alfa(T + "trees/stranglethorntree01/stranglethorntree01.glb")]))
    L.append(dict(tipo="arboles", puntos=mata, alto=.18, semilla=5, crecer=[2.2, 3.4], op=sale, modelos=[alfa(T + f"detail/stranglethornfern0{i}.glb") for i in (1, 3, 4)]))
    L.append(dict(tipo="modelo", gltf=V + "modelos/cofre_dos_caras.glb", u=K[0], v=K[1], alto=.44, giro=-78, mancha=.28, ancla="cofre", t0=2.9, t1=B["cada"] + .7, zoom=[[2.9, .01], [3.5, 1], [B["cada"], 1], [B["cada"] + .6, .01]],
                  anims=[[2.9, "Closed"], [B["cofre"] + .35, "Open", 1.0, False]]))
    L.append(dict(tipo="brillo_cofre", u=K[0], v=K[1], y=round(yk, 3), t0=B["cofre"] + .6, t1=B["cada"] + .3, fuerza=2.6, oro=dict(largo=.52, fondo=.29, y=.20, alto=.09, giro=-78, t1=B["cada"] + .45)))
    L.append(dict(tipo="brujula", u=C[0], v=C[1], y=[[0, Y]], radio=2.4, t0=0, t1=f + .1, ancla="brujula",
                  tapa=[[0, 0], [B["smotts"] - .1, 0], [B["usas"], 1], [f - .75, 1], [f - .1, 0]],
                  aguja=[[0, 250], [1.2, 250], [2.3, -190], [3.2, ve(3.2) + 38], [B["senala"] - .1, ve(3.6) - 11], [B["senala"] + .12, ve(3.8) + 4], [B["senala"] + .3, ve(4.0)], [4.15, ve(4.15)], [4.3, ve(4.3)]],
                  barre=[[0, 0], [B["cada"] + .15, 0], [B["cada"] + .3, 1], [f - .7, .12], [f - .5, 0]]))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#3f7fb8", horizonte="#d7e3d2", abajo="#6f8b62", nubes=.4, nubeColor="#ffffff", op=[[0, 0], [3.0, 0], [3.9, 1], [B["cada"], 1], [B["cada"] + .5, 0]])))
    L.append(dict(tipo="pro", muestras=24, sombraNubes=[[0, .22], [f, .22]], sol=[[0, [-34, 66, 30]], [f, [-34, 66, 30]]],
                  viento=dict(dir=[.7, .4], fuerza=[[0, .03], [3, .07], [f, .04]], vel=1.3),
                  niebla=dict(densidad=[[0, .003], [3.0, .004], [4.3, .016], [B["cada"], .014], [B["cada"] + .7, .003]], base=1.0, alto=1.2, dia=1.0, color="#c6d3b4", rayo="#fff0c4", rayos=.45, horizonte=[[0, 0], [3.4, 0], [4.2, .5], [B["cada"], .5], [B["cada"] + .5, 0]], max=70, grumos=.6, g=.5),
                  lente=dict(obturador=.5, apertura=[[0, 5], [3.4, 6], [4.6, 4.5], [B["cada"], 5], [B["cada"] + 1, 5], [f, 5]], foco=1.0, sol=.014), bloom=dict(k=.26, umbral=.78, abre=.8), ao=.55, aoRadio=.3,
                  color=dict(exposicion=1.0, contraste=1.06, sat=1.02, vineta=.26, grano=.010, sombras="#dcebe6", luces="#fff4dc")))
    # hasta 2,75 s la ficha del puesto ocupa abajo a la izquierda (x 54-1250, y 780-1000): la brújula va arriba a la derecha
    cam = [dict(t=0, u=C[0] - .0200, v=C[1] + .0088, dist=10.6, incl=70, giro=-6, y=Y), dict(t=2.7, u=C[0] - .0185, v=C[1] + .0080, dist=10.0, incl=66, giro=-2, y=Y), dict(t=B["senala"], u=C[0] + .002, v=C[1] - .004, dist=7.2, incl=63, giro=0, y=Y - .3),
           dict(t=5.05, u=K[0], v=K[1], dist=2.3, incl=33, giro=3, y=round(yk + .16, 3)), dict(t=B["cada"] - .1, u=K[0], v=K[1], dist=1.95, incl=31, giro=9, y=round(yk + .16, 3)),
           dict(t=7.45, u=C[0], v=C[1] - .001, dist=8.2, incl=68, giro=2, y=Y), dict(t=f, u=C[0], v=C[1], dist=9.4, incl=73, giro=0, y=Y)]
    E = dict(estrella="«te señala el cofre más cercano» → la tapa se abre sobre la selva, la aguja se clava y la cámara atraviesa el cristal hasta el cofre que se abre entre la maleza; «cada tres minutos»: la sombra barre la esfera → principio 1",
             _nota="P5C · n.º 5 Brújula de Smotts · frase p5_0 desde el segundo 3", ancho=1920, alto=1080, fps=30, de=0, a=f, modulos=["/nucleo/atlas3d/capas_pro.js", V + "capas_premios.js"],
             fondo="#1a130b", near=.05, far=600, desenfoque=5, sombra=dict(min=5), ambientacion=dict(sol=1.55, relleno=.70, solTinte=.05), camara=cam, capas=L)
    ev = [[B["libre"], "etiqueta «Solo al aire libre»"], [B["cada"], "contador «3 min» (barrido de la esfera)"]]
    return E, ev


# ======================================================================================================================
# P6D «La vara de Dartol» (p6_0): travelling lateral a su paso por el camino de Vallefresno · los troncos en primer término tapan el lente:
# pasa detrás del tercero y sale fúrbolg, pasa detrás del cuarto («tres minutos») y sale persona. Sin corte
B6D = dict(alianza=1.5, nivel=3.0, replica=4.4, vara=5.2, convierte=8.0, furbolg=8.7, minutos=10.1, fin=12.8)


def p6d():
    B, f = B6D, B6D["fin"]
    C, VEL, T0 = (.4300, .5640), .62, -.4
    pos = lambda t: -3.9 + VEL * (t - T0)                          # x del caminante (unidades desde C)
    q = lambda dx, dz: uv(dx, dz, C)
    TA, TB, T4 = B["furbolg"] - .22, 11.12, 12.1                  # se transforma · vuelve · deja de andar
    r = np.random.default_rng(61)
    L = [dict(tipo="mapa", textura=V + "mapas/vallefresno_4k.jpg", segs=8, falda="#3a2819", quema=.9, sat=.95)]
    dentro = [[0, 1], [f - 1.15, 1], [f - .45, 0]]
    L.append(dict(tipo="suelo_vivo", decorado=True, u=q(-1.2, 0)[0], v=C[1] - .012, radio=12, segs=230, tierra=WX + "tileset/ashenvale/ashenvaleferns.png", conFrente=False, escala=1.6, op=dentro,
                  caminos=[[q(-11, .5), q(-6, .10), q(-2, 0), q(2, .05), q(6, -.15), q(11, -.7)]], anchoCamino=.75, bulto=.06, hoja="#5d4a6b", hoja2="#7c8a55"))
    # bosque: árboles gigantes al fondo, medianos en medio, helechos en la orilla del camino
    AS = "world/kalimdor/ashenvale/passivedoodads/"
    gig, med, bajo = [], [], []
    far = lambda x, z, L_, s: all((x - a) ** 2 + (z - b) ** 2 > s * s for a, b, *_ in L_)
    for _ in range(9000):
        x, z = r.uniform(-9, 9), r.uniform(-10.5, -.75)
        if z < -2.1 and len(gig) < 34 and far(x, z, gig, 1.75):
            gig.append((x, z, r.uniform(3.4, 4.8), int(r.integers(360))))
        elif len(med) < 46 and far(x, z, med, 1.05) and far(x, z, gig, .8) and not (-1.4 < x < .2 and z > -1.9):
            med.append((x, z, r.uniform(1.1, 1.9), int(r.integers(360))))
    for _ in range(5000):
        x, z = r.uniform(-6, 6), r.uniform(-2.6, 1.7)
        if abs(z) > .36 and len(bajo) < 230 and far(x, z, bajo, .15):
            bajo.append((x, z, r.uniform(.06, .17) * (.75 if z > 0 else 1.15), int(r.integers(360))))
    pt = lambda L_: [q(x, z) + [round(a, 2), g] for x, z, a, g in L_]
    sale = [[0, 1], [f - 1.15, 1], [f - .6, 0]]
    L.append(dict(tipo="arboles", puntos=pt(gig), alto=4.0, semilla=1, op=sale, modelos=[alfa(AS + "ashenvaletrees/ashenvaletree01.glb"), alfa(AS + "ashenvaletrees/ashenvaletree02.glb")]))
    L.append(dict(tipo="arboles", puntos=pt(med), alto=1.5, semilla=2, op=sale, modelos=[alfa(AS + f"ashenvaletrees/ashenvaletree0{k}.glb") for k in (3, 4)]))
    L.append(dict(tipo="arboles", puntos=pt(bajo), alto=.12, semilla=3, op=sale, medida="mayor", modelos=[alfa(AS + "bush/ashenvaleplantstardust.glb"), alfa(AS + "ashenvaletrees/ashenvaletree05.glb")]))
    # troncos en primer término: solo el tronco (la copa queda fuera de cuadro y taparía la cámara)
    tr = [(pos(t), 1.34, a, g) for t, a, g in ((.35, 4.4, 300), (3.35, 3.9, 20), (6.0, 4.3, 140), (TA, 4.9, 75), (TB, 4.3, 215))]
    L += [dict(tipo="modelo", gltf=alfa(AS + "ashenvaletrees/ashenvaletree01.glb"), oculta="Geoset[1234]", u=q(x, z)[0], v=q(x, z)[1], alto=a, dy=.30, giro=g, mancha=False, t1=round(f - .6, 2), zoom=[[0, 1], [f - 1.15, 1], [f - .62, .01]], fondo=True, decorado=True) for x, z, a, g in tr]      # subidos .30: el corte de la copa queda fuera de cuadro y el pie también
    # santuario de los elfos de la noche: pasa por detrás cuando la voz dice «la réplica de la vara»
    L.append(dict(tipo="modelo", gltf=alfa(AS + "shrines/dryadshrine01.glb"), u=q(pos(5.0), -1.35)[0], v=q(0, -1.35)[1], alto=.95, giro=-90, mancha=.7, t0=2.0, t1=f - .7, zoom=[[2.0, 1], [f - 1.5, 1], [f - .8, .01]]))
    L.append(dict(tipo="luz_luna", u=q(pos(5.0), 0)[0], v=q(0, -.95)[1], y=.10, t0=4.4, t1=8.4, alto=1.1, fuerza=4))      # la luz de luna del santuario se enciende a su paso
    # el caminante: la misma ruta y el mismo paso para las dos formas; el cambio cae con el tronco delante
    ruta = [[T0, *q(pos(T0), 0)], [T4, *q(pos(T4), 0)]]
    guard = dict(tipo="modelo", gltf=V + "modelos/guardia_vara.glb", u=ruta[0][1], v=ruta[0][2], alto=.50, camina=ruta, mancha=.30)
    L.append({**guard, "t0": 0, "t1": round(TA, 2), "anims": [[0, "Walk", 1.0]], "ancla": "vara", "vuelve": "el protagonista del video"})
    L.append(dict(tipo="modelo", gltf=criatura("pv_krolg", "skin|stuff"), u=ruta[0][1], v=ruta[0][2], alto=.66, camina=ruta, mancha=.42, t0=round(TA + .01, 2), t1=round(TB, 2), anims=[[0, "Walk", .95]], ancla="furbolg"))
    L.append({**guard, "t0": round(TB + .01, 2), "t1": f - .45, "anims": [[0, "Walk", 1.0], [T4, "Stand"]], "zoom": [[TB, 1], [f - 1.05, 1], [f - .5, .01]], "vuelve": "vuelve a ser persona"})
    # las hojas que levanta la magia al salir de detrás del tronco
    for t_, co in ((TA - .05, "#b9e08a"), (TB - .05, "#cdb6ee")):
        L.append(dict(tipo="polvo", u=q(pos(t_), 0)[0], v=q(0, -.05)[1], radio=.0022, n=18, t0=round(t_, 2), dur=.18, tam=.24, vel=.30, sube=.42, vida=.9, color=co, trozos=0, semilla=int(t_ * 10)))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#5a4f86", horizonte="#d6b7c9", abajo="#4b4560", nubes=.35, nubeColor="#f3dfe8", op=[[0, 1], [f - 1.6, 1], [f - 1.0, 0]])))
    L.append(dict(tipo="pro", muestras=24, sombraNubes=[[0, .10], [f - 2, .10], [f, .25]], sol=[[0, [-46, 30, -14]], [f - 1.5, [-46, 30, -14]], [f, [-40, 40, 26]]],
                  viento=dict(dir=[.8, .2], fuerza=[[0, .03], [2, .05], [TA, .09], [f, .04]], vel=1.1),
                  niebla=dict(densidad=[[0, .040], [f - 1.7, .040], [f - .7, .004]], base=.05, alto=1.1, dia=.85, color="#a796c4", rayo="#ffdcb8", rayos=.9, horizonte=[[0, .6], [f - 1.7, .6], [f - 1.1, 0]], max=60, grumos=.75, g=.6),
                  lente=dict(obturador=.5, apertura=[[0, 5], [f - 1.6, 5], [f, 6]], foco=1.0, sol=.016), bloom=dict(k=.30, umbral=.76, abre=.9), ao=.55, aoRadio=.25,
                  color=dict(exposicion=1.03, contraste=1.07, sat=1.03, vineta=.28, grano=.010, sombras="#d9d3f2", luces="#ffe9d2")))
    # claves colineales = la curva de la cámara va a velocidad constante, pegada al caminante
    cam = [dict(t=t, u=q(pos(t), 0)[0], v=C[1], dist=2.95, incl=27, giro=0, y=.28) for t in (0, 2.0, 4.0, 6.0, 8.0, 9.8, 11.55)] + [dict(t=f - .2, u=.440, v=.560, dist=15.5, incl=58, giro=0, y=0), dict(t=f, u=.441, v=.560, dist=17, incl=60, giro=0, y=0)]
    E = dict(estrella="«te convierte en fúrbolg» → alguien camina por el bosque con la vara, pasa detrás de un tronco y sale fúrbolg; «tres minutos»: detrás del siguiente sale persona; sin corte → principio 1",
             _nota="P6D · n.º 6 Réplica de la vara de Dartol · frase p6_0", ancho=1920, alto=1080, fps=30, de=0, a=f, modulos=["/nucleo/atlas3d/capas_pro.js", V + "capas_premios.js"],
             fondo="#1a130b", near=.05, far=600, desenfoque=6, sombra=dict(min=5), ambientacion=dict(sol=1.6, relleno=.62, solTinte=.12), camara=cam, capas=L)
    ev = [[B["furbolg"], "cuenta atrás 3:00 sobre el fúrbolg (ancla furbolg), llega a 0:00 en %.1f" % TB]]
    return E, ev


# ======================================================================================================================
# P6A «Once pasos» (p6_1 desde «al final» y el arranque de p6_2): once pisadas de bota se imprimen en la tierra del bosque · «a mitad de
# camino» la sexta se vuelve zarpa · la cámara se levanta y ahí está Raene Correlobo, que entrega la vara original
B6A = dict(once=1.5, bosque=3.4, mitad=4.95, mejor=6.0, raene=7.15, entrega=8.35, vara=9.0, fin=10.3)


def p6a():
    B, f = B6A, B6A["fin"]
    C = (.4700, .6050)
    q = lambda dx, dz: uv(dx, dz, C)
    r = np.random.default_rng(77)
    eje = lambda z: .16 * math.sin(z * .9)                                # el sendero serpentea
    L = [dict(tipo="mapa", textura=V + "mapas/vallefresno_4k.jpg", segs=8, falda="#3a2819", quema=.9, sat=.95)]
    L.append(dict(tipo="suelo_vivo", decorado=True, u=C[0], v=q(0, -2)[1], radio=12, segs=230, tierra=WX + "tileset/ashenvale/ashenvalemossbase.png", conFrente=False, escala=1.3, op=[[0, 1], [f - 1.0, 1], [f - .35, 0]],
                  caminos=[[q(eje(z), z) for z in (6, 4, 3, 2, 1, 0, -1, -2, -3, -4.5, -8)]], anchoCamino=.62, bulto=.035, hoja="#3f4a5c", hoja2="#5a6a4a"))
    AS = "world/kalimdor/ashenvale/passivedoodads/"
    gig, med, bajo = [], [], []
    far = lambda x, z, L_, s_: all((x - a) ** 2 + (z - b) ** 2 > s_ * s_ for a, b, *_ in L_)
    for _ in range(9000):
        x, z = r.uniform(-8, 8), r.uniform(-11, 1.2)
        fuera = abs(x - eje(z))
        if fuera > 1.7 and z < -.6 and len(gig) < 36 and far(x, z, gig, 1.7):
            gig.append((x, z, r.uniform(3.4, 4.8), int(r.integers(360))))
        elif fuera > .95 and len(med) < 44 and far(x, z, med, 1.0) and far(x, z, gig, .8) and (z < -1.4 or fuera > 1.6):
            med.append((x, z, r.uniform(1.0, 1.8), int(r.integers(360))))
    for _ in range(6000):
        x, z = r.uniform(-4, 4), r.uniform(-6, 2.6)
        if abs(x - eje(z)) > .36 + .05 * abs(z) and len(bajo) < 260 and far(x, z, bajo, .14):
            bajo.append((x, z, r.uniform(.06, .16), int(r.integers(360))))
    pt = lambda L_: [q(x, z) + [round(a, 2), g] for x, z, a, g in L_]
    sale = [[0, 1], [f - 1.05, 1], [f - .5, 0]]
    L.append(dict(tipo="arboles", puntos=pt(gig), alto=4.0, semilla=1, op=sale, modelos=[alfa(AS + "ashenvaletrees/ashenvaletree02.glb"), alfa(AS + "ashenvaletrees/ashenvaletree01.glb")]))
    L.append(dict(tipo="arboles", puntos=pt(med), alto=1.5, semilla=2, op=sale, modelos=[alfa(AS + f"ashenvaletrees/ashenvaletree0{k}.glb") for k in (4, 3)]))
    L.append(dict(tipo="arboles", puntos=pt(bajo), alto=.12, semilla=3, op=sale, medida="mayor", modelos=[alfa(AS + "ashenvaletrees/ashenvaletree05.glb"), alfa(AS + "bush/ashenvaleplantstardust.glb")]))
    # once pisadas: la 6.ª queda en el centro (z = 0)
    pas = []
    for k in range(11):
        z = 1.75 - .35 * k; gi = -math.degrees(math.atan(.144 * math.cos(z * .9)))
        pas.append([*q(eje(z) + (.065 if k % 2 else -.065), z), round(gi + (5 if k % 2 else -5), 1)])
    L.append(dict(tipo="once_huellas", puntos=pas, t0=.55, cada=.12, largo=.22, dy=.016, cambia=dict(i=5, t=B["mitad"], escala=1.75), borde="rgba(232,240,206,.62)", op=sale))
    # Raene y el aventurero, de tres cuartos; la vara pasa de uno a otro
    zr = -2.75; xr = eje(zr); tv = B["entrega"]
    sal = [[f - 1.0, 1], [f - .5, .01]]
    ra = dict(tipo="modelo", u=q(xr + .25, zr)[0], v=q(0, zr)[1], alto=.57, giro=208, mancha=.32); td = round(tv + .12, 3)
    L.append({**ra, "gltf": V + "modelos/raene_vara.glb", "ancla": "raene", "t0": 6.5, "t1": td, "anims": [[6.5, "Stand"]]})                         # la trae ella en la mano…
    L.append({**ra, "gltf": WX + "npc_ok/pv_raene.glb", "t0": round(td + .001, 3), "t1": f - .45, "zoom": sal, "vuelve": "la misma Raene, con la mano libre", "anims": [[td, "EmotePoint", 1.0], [B["vara"] + .5, "Stand"]]})
    pj = dict(tipo="modelo", u=q(xr - .25, zr)[0], v=q(0, zr + .06)[1], alto=.50, giro=-14, mancha=.30, vuelve="el protagonista del video")
    L.append({**pj, "gltf": V + "modelos/guardia_botas.glb", "t0": 6.5, "t1": round(td + .30, 3), "anims": [[6.5, "Stand"], [tv - .25, "EmotePoint", 1.0]]})
    L.append({**pj, "gltf": V + "modelos/guardia_vara.glb", "t0": round(td + .301, 3), "t1": f - .45, "zoom": sal, "anims": [[tv, "Stand"]]})      # …y en tres décimas está en la de él
    va = [[td + .30 * k / 8, *q(xr + .15 - .27 * k / 8, zr + .10)] for k in range(9)]
    L.append(dict(tipo="modelo", gltf=V + "modelos/vara_dartol.glb", u=va[0][1], v=va[0][2], alto=.44, giro=0, camina=[[round(a, 3), u, v] for a, u, v in va], mancha=False, ancla="vara", t0=td, t1=round(td + .30, 3), dy=[[td, .10], [td + .15, .14], [td + .30, .10]]))
    for t_, du, n_ in ((td + .24, .16, 70),):        # nace en la mano de ella con un destello, y otro cuando él la agarra
        k_v = 1; L.append(dict(tipo="polvo", u=q(xr + .13 - .24 * k_v, 0)[0], v=q(0, zr + .12)[1], y=.30, radio=.0012, n=n_, t0=round(t_, 2), dur=du, tam=.075, vel=.35, sube=.30, vida=.55, color="#9dffd0", trozos=0, semilla=int(t_ * 10)))
        L.append(dict(tipo="farol", u=q(xr + .13 - .24 * k_v, 0)[0], v=q(0, zr + .16)[1], dy=.42, color="#8dffc8", int=2.6, dist=1.4, halo=.0032, op=[[0, 0], [round(t_ - .04, 2), 0], [round(t_ + .06, 2), 1], [round(t_ + .5, 2), 0]], vuelve="destello de la vara"))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#101a3a", horizonte="#5f7fae", abajo="#1c2438", nubes=.3, nubeColor="#a9bfe0", op=[[0, 1], [f - 1.1, 1], [f - .6, 0]])))
    L.append(dict(tipo="pro", muestras=24, sombraNubes=[[0, .10], [f - 1.2, .10], [f, .25]], sol=[[0, [30, 44, -26]], [f - 1.0, [30, 44, -26]], [f, [-40, 40, 26]]],
                  viento=dict(dir=[-.6, .4], fuerza=[[0, .04], [B["mitad"], .10], [B["mitad"] + 1.2, .05], [f, .04]], vel=1.0),
                  niebla=dict(densidad=[[0, .042], [f - 1.2, .042], [f - .5, .004]], base=.05, alto=.9, dia=.55, color="#7f9cc8", rayo="#cfe2ff", rayos=.8, horizonte=[[0, .55], [f - 1.2, .55], [f - .7, 0]], max=60, grumos=.8, g=.6),
                  lente=dict(obturador=.5, apertura=[[0, 4.5], [f - 1.0, 4.5], [f, 6]], foco=1.0, sol=.014), bloom=dict(k=.32, umbral=.72, abre=.9), ao=.55, aoRadio=.2,
                  color=dict(exposicion=[[0, 1.16], [f - 1.0, 1.16], [f, 1.0]], contraste=1.06, sat=1.0, vineta=.28, grano=.010, sombras="#cfdcff", luces="#f2f4ff")))
    k_ = lambda t, z, dist, incl, giro, y, dx=0: dict(t=round(t, 2), u=q(eje(z) + dx, z)[0], v=q(0, z)[1], dist=dist, incl=incl, giro=giro, y=y)
    cam = [k_(0, 1.1, 2.2, 36, -10, .05), k_(B["once"] - .2, .02, 4.6, 47, -5, .05), k_(B["bosque"] - .9, 0, 4.4, 47, -2, .05), k_(B["bosque"] + .3, -.15, 2.6, 40, 4, .06), k_(B["mitad"] - .1, 0, .92, 47, 12, .04), k_(B["mejor"] + .1, 0, .84, 44, 15, .05), k_(B["raene"] + .1, zr, 1.85, 26, 6, .30), k_(B["vara"] + .15, zr, 1.55, 27, 1, .31),
           dict(t=f - .1, u=.452, v=.585, dist=15, incl=57, giro=0, y=0), dict(t=f, u=.451, v=.584, dist=15.8, incl=58, giro=0, y=0)]
    E = dict(estrella="«once pasos» → once pisadas de bota se imprimen por el bosque; «a mitad de camino» la sexta se vuelve zarpa, y al levantar la vista está Raene con la vara → principio 1",
             _nota="P6A · n.º 6 Réplica de la vara de Dartol · frases p6_1 (desde 4,7 s) y p6_2 (hasta «la vara original»)", ancho=1920, alto=1080, fps=30, de=0, a=f, modulos=["/nucleo/atlas3d/capas_pro.js", V + "capas_premios.js"],
             fondo="#0e1420", near=.03, far=600, desenfoque=6, sombra=dict(min=4), ambientacion=dict(sol=1.35, relleno=.60, solTinte=.02), camara=cam, capas=L)
    ev = [[B["once"], "contador 1…11 (una pisada cada 0,12 s desde %.2f; a «once» ya están todas)" % .55], [B["raene"], "placa RAENE CORRELOBO · Astranaar (ancla raene)"], [B["entrega"], "ícono real de la vara (ancla vara)"]]
    return E, ev


# ======================================================================================================================
# P6C «con forma de oso» (p6_5): el fúrbolg cruza Vallefresno de punta a punta · en «termina contigo» la hoja del mapa se enrolla detrás de él y
# descubre Elwynn, donde la puerta de Ventormenta se levanta como un libro desplegable · entra andando entre dos guardias que dicen que sí
B6C = dict(cruza=2.0, punta=3.84, termina=3.98, contigo=4.9, entrando=5.42, ventormenta=6.08, forma=6.92, oso=7.66, fin=8.38)


def p6c():
    B, f = B6C, B6C["fin"]
    G, TH, K_, ALZA = (.3225, .4850), math.radians(-70), .10, 1.0        # la puerta mira al sureste, como en el mapa; 1 yarda = 0,1; tablero a 1,0
    def q(lx, lz):                                                        # yardas del modelo → u,v
        return uv(K_ * (math.cos(TH) * lx + math.sin(TH) * lz), K_ * (-math.sin(TH) * lx + math.cos(TH) * lz), G)
    L = [dict(tipo="mapa", textura=V + "mapas/elwynn_4k.jpg", altura=V + "mapas/elwynn_relieve.png", relieve=[[0, 0], [B["termina"] + .30, 0], [B["contigo"] + .2, 4.6]], suavizar=1.2, segs=420, falda="#3a2819", quema=.9, sat=.95),
         dict(tipo="pliego", textura=V + "mapas/vallefresno_4k.jpg", frente=[[0, 60], [B["punta"] - .15, 52], [B["contigo"] - .25, -58]], radio=1.9, t1=B["contigo"] + .05)]
    via = [(.925, .335), (.885, .47), (.80, .525), (.735, .60), (.675, .705), (.60, .635), (.555, .565), (.47, .575), (.385, .555), (.325, .475), (.262, .455), (.250, .375), (.272, .255)]
    lar = [0]
    for a, b in zip(via, via[1:]): lar.append(lar[-1] + math.hypot((b[0] - a[0]) * 100, (b[1] - a[1]) * 66.7))
    t_a, t_b = .15, B["punta"] - .1; sv = lambda k: k * k * (3 - 2 * k)
    def en_(s):                                                          # punto de la ruta a la distancia s
        i = max(1, next((i for i, a in enumerate(lar) if a >= s), len(lar) - 1)); k = (s - lar[i - 1]) / (lar[i] - lar[i - 1]); return [round(a + (b - a) * k, 5) for a, b in zip(via[i - 1], via[i])]
    L.append(dict(tipo="modelo", gltf=criatura("pv_krolg", "skin|stuff"), camina=[[round(t_a + (t_b - t_a) * k / 60, 3), *en_(lar[-1] * min(1, sv(k / 60) + .004))] for k in range(61)], alto=3.5, mancha=.9, t0=0, t1=B["punta"] + .42, anims=[[0, "Run", 1.15]], ancla="furbolg", vuelve="el jugador disfrazado"))
    L.append(dict(tipo="ruta", ruta=[list(p) for p in via], t0=t_a, dur=t_b - t_a, guion=1.0, hueco=.6, ancho=.42, color="#2f6b3a", punta=False, op=[[0, 1], [B["punta"], 1], [B["punta"] + .25, 0]]))
    # la puerta sube cuando el rollo ya pasó por encima
    sube = B["termina"] + .42
    L.append(dict(tipo="modelo", gltf=V + "modelos/puerta_ventormenta.glb", u=G[0], v=G[1], escala=K_, giro=-70, nivel=0, dy=[[sube, -6.0], [sube + .42, ALZA + .12], [sube + .60, ALZA]], mancha=False, ancla="puerta", t0=sube))
    ES = W + "generic/human/passivedoodads/statues/"
    for n_, lx, lz in (("turalyon", -21.4, -.4), ("khadgar", 15.7, 13.9), ("alleria", 15.7, -14.4), ("danath", 54.0, 13.9), ("kurdran", 54.0, -14.4)):      # Valle de los Héroes: las cinco estatuas del juego en sus pedestales
        L.append(dict(tipo="modelo", gltf=ES + f"statue{n_}.glb", u=q(lx, lz)[0], v=q(lx, lz)[1], escala=K_, giro=-70, mancha=False, t0=sube, fondo=True, decorado=True, dy=[[sube, -5.7], [sube + .42, ALZA + .42], [sube + .60, ALZA + .30]]))
    L.append(dict(tipo="pilares", puntos=[q(lx, lz) for lx, lz in ((15.7, 13.9), (15.7, -14.4), (54.0, 13.9), (54.0, -14.4))], radio=.47, alto=1.7, giro=-70, t0=sube, textura=V + "texturas/muro_ventormenta.png", y=[[sube, -5.65], [sube + .42, ALZA + .47], [sube + .60, ALZA + .35]]))
    tg = B["forma"] + .25; va = [[B["contigo"] - .1, *q(34, .3)], [tg, *q(21, 0)]]          # se para entre los guardias y voltea a cámara en «con forma de oso»
    L.append(dict(tipo="modelo", gltf=criatura("pv_krolg", "skin|stuff"), camina=va, alto=.60, mancha=.5, dy=ALZA, t0=B["contigo"] - .1, giro=[[0, 110], [tg - .1, 110], [tg + .35, 238], [f, 243]], anims=[[0, "Walk", 1.3], [tg, "Stand"], [B["oso"] - .05, "EmoteTalk", 1.0]], ancla="oso", vuelve="el jugador disfrazado"))
    for lado, dt in ((-1, 0), (1, .22)):                                  # los guardias, de frente al que llega; asienten uno tras otro
        L.append(dict(tipo="modelo", gltf=V + "modelos/guardia_botas.glb", u=q(16.5, lado * 5.2)[0], v=q(16.5, lado * 5.2)[1], giro=-70 + lado * 14, alto=.44, mancha=.34, dy=ALZA, t0=sube + .62,
                      anims=[[0, "Stand"], [B["ventormenta"] + dt, "EmoteTalkQuestion", 1.0, False], [B["forma"] + .25 + dt, "EmoteYes", 1.0]], vuelve="guardia de la puerta"))
    L.append(dict(tipo="polvo", u=G[0], v=G[1], t0=sube + .2, n=90, radio=3.2, color="#cdb48a"))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#4f86c4", horizonte="#f3d9b0", abajo="#a98f6c", nubes=.5, nubeColor="#fff3de", op=[[0, 0], [B["contigo"] - .3, 0], [B["contigo"] + .25, 1]])))
    L.append(dict(tipo="pro", muestras=24, sombraNubes=[[0, .30], [4.6, .15]], sol=[[0, [-40, 52, 30]], [4.4, [-40, 44, 34]], [f, [-42, 36, 36]]],
                  viento=dict(dir=[-.8, .2], fuerza=[[0, .03], [3.9, .10], [5, .05]], vel=1.1),
                  niebla=dict(densidad=[[0, .003], [4.5, .004], [5.3, .016], [f, .016]], base=.0, alto=1.3, dia=1.0, color="#cdbfa6", rayo="#ffe2b0", rayos=[[0, .1], [5.3, .45]], horizonte=[[0, 0], [4.7, 0], [5.4, .5]], max=60, grumos=.6, g=.55),
                  lente=dict(obturador=.5, apertura=[[0, 7], [4.8, 6], [5.5, 5]], foco=1.0, sol=.014), bloom=dict(k=.26, umbral=.78, abre=.8), ao=.5, aoRadio=.2,
                  color=dict(exposicion=1.02, contraste=1.06, sat=1.0, vineta=.26, grano=.010, sombras="#dfe9f7", luces="#fff1da")))
    b_ = lambda t, lx, lz, dist, incl, giro, y: dict(t=round(t, 2), u=q(lx, lz)[0], v=q(lx, lz)[1], dist=dist, incl=incl, giro=giro, y=y, sobre=y)      # `sobre` = lo mismo que `y`: el motor usa `y`, el chequeo lee `sobre`
    cam = [dict(t=0, u=.72, v=.50, dist=50, incl=58, giro=5), dict(t=B["cruza"], u=.585, v=.565, dist=44, incl=54, giro=2), dict(t=B["punta"], u=.300, v=.355, dist=31, incl=48, giro=0),
           dict(t=B["contigo"] - .25, u=.322, v=.47, dist=22, incl=36, giro=9, y=1.0, sobre=1.0), b_(B["entrando"] + .1, 24, 0, 5.6, 21, 22, ALZA + .62), b_(B["forma"], 20, .2, 4.3, 16, 15, ALZA + .66), b_(f, 19, .2, 3.3, 13, 11, ALZA + .58)]
    E = dict(estrella="«lo cruza de punta a punta» y «contigo entrando en Ventormenta con forma de oso» → el fúrbolg cruza Vallefresno corriendo, la hoja se enrolla tras él, la puerta sube como libro desplegable y los guardias asienten → principio 1",
             _nota="P6C · n.º 6 Réplica de la vara de Dartol · frase p6_5", ancho=1920, alto=1080, fps=30, de=0, a=f, modulos=["/nucleo/atlas3d/capas_pro.js", V + "capas_premios.js"],
             fondo="#1a130b", near=.04, far=600, desenfoque=6, sombra=dict(min=5), ambientacion=dict(sol=1.45, relleno=.66, solTinte=.06), camara=cam, capas=L)
    return E, [[B["cruza"], "la ruta se dibuja con él"], [B["termina"], "papel que se enrolla (SFX)"], [round(sube, 2), "la puerta sube (SFX piedra)"], [B["ventormenta"], "VENTORMENTA (ancla puerta)"], [B["oso"], "«forma de oso» (ancla oso)"]]


def gira_quieto(c):
    """El motor ignora `giro` en todo modelo con `camina` (se queda con el rumbo del tramo, aun parado). Aquí `giro` en claves vale ANTES de salir y DESPUÉS de llegar:
    se agregan tramos de una milésima de paso, ocho por cuadro mientras gira, que solo cambian el rumbo."""
    K, g = c["camina"], c["giro"]; D_ = 66.7; e = 5e-5
    rum = lambda a, b: math.degrees(math.atan2((b[1] - a[1]) * 100, (b[2] - a[2]) * D_)) - 90
    cl = lambda t: float(np.interp(t, [k[0] for k in g], [k[1] for k in g])); su = lambda s: (lambda x: x * x * (3 - 2 * x))(min(max(s, 0), 1)); corto = lambda a, b, s: a + ((b - a + 180) % 360 - 180) * s
    paso = lambda p, t, a, s=1: [round(t, 4), p[1] + s * e * math.cos(math.radians(a)) / 100, p[2] - s * e * math.sin(math.radians(a)) / D_]
    ini, fin = K[0][0], K[-1][0]; r0, r1 = rum(K[0], K[1]), rum(K[-2], K[-1]); post, pre = [], []
    def tramos(a, b, ang):
        T, ult, t = [], None, a
        while t < b - 1e-6:
            n = min(t + 1 / 240, b); x = ang(n)          # a pasos de un cuadro el desenfoque mezclaba dos poses y salía silueta doble
            if T and abs(x - T[-1][1]) < .3: T[-1][0] = n
            else: T.append([n, x])
            t = n
        return T
    p = K[-1]
    for t, a in tramos(fin, max(g[-1][0], fin) + .36, lambda t: corto(r1, cl(t), su((t - fin) / .35))): p = paso(p, t, a); post.append(p)
    if ini > .05:
        T = tramos(0, ini, lambda t: corto(cl(t), r0, su((t - ini + .3) / .3))); p = K[0]
        for i in range(len(T) - 1, -1, -1): p = paso(p, T[i - 1][0] if i else 0, T[i][1], -1); pre.insert(0, p)
    c["camina"] = pre + K + post


SUELO = {"P9B": 2.95, "P8B": 2.4, "P2A": .8}      # altura del claro donde pasa la toma


def main():
    import subprocess, sys
    import reparto
    os.makedirs(os.path.join(A, "tomas"), exist_ok=True)
    seg = reparto.segundos()
    E, ev = p5b()
    Ea, eva = p5a()
    Ec, evc = p5c()
    Ed, evd = p6d()
    Ea6, eva6 = p6a()
    Ec6, evc6 = p6c()
    B = BEATS
    ev2 = {"_tiempos": "local", "P6D": evd, "P6A": eva6, "P6C": evc6, "P5C": evc, "P5A": eva, "P5B": [[B["diez"], "contador ×1…×10 Alas de águila ratonera a la parrilla (suma en " + ", ".join(map(str, ev[:10])) + ")"], [B["vino"], "contador ×1…×5 Vino de vid de jungla (suma en " + ", ".join(map(str, ev[10:])) + ")"],
                                                    [round(B["emboscada"] + 1.2, 2), "placa NEGOLASH · élite 52 (ancla negolash)"]]}
    lista = {}
    import tomas_b, tomas_c, tomas_d, tomas_e, tomas_f, tomas_g
    extra = []
    for n, fn in tomas_b.TOMAS_B + tomas_c.TOMAS_C + tomas_d.TOMAS_D + tomas_e.TOMAS_E + tomas_f.TOMAS_F + tomas_g.TOMAS_G:
        X, ev_ = fn()
        ev2[n] = ev_
        extra.append((n, X))
    for n, X in extra + list((("P6D", Ed), ("P6A", Ea6), ("P6C", Ec6), ("P5C", Ec), ("P5A", Ea), ("P5B", E))):
        for c in X["capas"]:                                          # terrones del polvo: chicos y del color de su suelo (los de fábrica son bolas negras vistos de cerca)
            if c["tipo"] == "polvo" and c.get("trozos"): c.setdefault("tamTrozo", .035); c.setdefault("colorTierra", "#%02x%02x%02x" % tuple(int(int(c["color"][k:k + 2], 16) * .62) for k in (1, 3, 5)))
        for c in X["capas"]:                                          # el brillo de los ojos tapa el iris (ojos en blanco)
            if c["tipo"] == "modelo" and any(k in c["gltf"] for k in ("pv_lotwil", "nov_grunt", "pv_primigenia_cuernorroto")): c["oculta"] = (c["oculta"] + "|" if c.get("oculta") else "") + "EyeGlow"
        for c in X["capas"]:                                          # que el suelo se entere de que el relieve creció (con 4 puntos no lo ve y asoma el mapa estirado)
            if c["tipo"] == "suelo_vivo": c.setdefault("vigila", 160)
        for c in X["capas"]:
            if c["tipo"] == "modelo" and isinstance(c.get("giro"), list) and len(c.get("camina") or []) > 1: gira_quieto(c)
        if n in SUELO: X["sombra"] = dict(X["sombra"], min=max(X["sombra"].get("min", 6), 7), suelo=SUELO[n])       # la caja de sombra se mide con el suelo de verdad: con relieve alto se cortaba
        sue = [c for c in X["capas"] if c["tipo"] == "suelo_vivo"]; plano = not any(c["tipo"] == "mapa" and c.get("altura") for c in X["capas"])      # los pies no se hunden en el suelo vivo: en mapa plano se baja el suelo; con relieve se sube al personaje
        if plano:
            for c in sue: c.setdefault("alza", .006)
        elif sue:
            for c in X["capas"]:
                if c["tipo"] == "modelo" and "dy" not in c and c.get("u") is not None: c["dy"] = round(max(s.get("alza", .03) for s in sue) - .004, 3)
        if any(c["tipo"] in ("pocion", "banderines", "pilares", "luz_fina") for c in X["capas"]) and V + "capas_viaje.js" not in X["modulos"]: X["modulos"] = X["modulos"] + [V + "capas_viaje.js"]
        if any(c["tipo"] == "fogatas" for c in X["capas"]) and V + "capas_fuego.js" not in X["modulos"]: X["modulos"] = X["modulos"] + [V + "capas_fuego.js"]
        if V + "capas_premios.js" in X["modulos"]: X["capas"].append(dict(tipo="contacto"))        # la sombra nace en los pies
        json.dump(X, open(os.path.join(A, "tomas", n + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        lista[n] = [round(seg[n][0], 2), round(seg[n][0] + X["a"], 2)]
        print(n, len(X["capas"]), "capas", X["a"], "s · en el video", lista[n], "· reparto pide", round(seg[n][1] - seg[n][0], 1), "s")
    json.dump(lista, open(os.path.join(A, "tomas/_lista.json"), "w", encoding="utf-8"), indent=1)
    json.dump(ev2, open(os.path.join(A, "tomas/_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
