# -*- coding: utf-8 -*-
"""Prueba de 10 s de las CAPAS PRO del Kit Atlas 3D (21-dic-2026): «La noche que se quedó» · Bosque del Ocaso → Villa Oscura.

    python videos/_kit_pro/tomas.py            # relieve + tomas/ocaso.json

Dirección: el mapa original de día → una noche con muro de sombra lo cruza de este a oeste y, por donde pasa, el papel se
vuelve bosque → los faroles de Villa Oscura se encienden justo cuando les llega → la cámara baja y entra al pueblo por el
camino del sur, con la luna metiéndose entre los árboles.
"""
import json
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, RAIZ)
KIT = "/videos/_kit_atlas3d"
WX = KIT + "/wx/world/"
OCA = WX + "azeroth/duskwood/passivedoodads/"
CASA = WX + "wmo/azeroth/buildings/ocaso_glb/duskwood_%s_set0.glb"
MW, MH = 2351.0, 1568.0          # los puntos se tomaron sobre el mapa a 2351×1568
DUR = 10.0


def q(x, y):
    return [round(x / MW, 4), round(y / MH, 4)]


# ------------------------------------------------------------------ relieve sacado del propio dibujo (cordilleras del mapa)
def relieve():
    mapa = Image.open(os.path.join(RAIZ, "videos/_kit_atlas3d/mapas/zonas4k/ocaso.jpg")).convert("L").resize((1024, 683), Image.LANCZOS)
    k = 1024 / MW
    m = Image.new("L", mapa.size, 0)
    d = ImageDraw.Draw(m)
    esc = lambda ps: [(x * k, y * k) for x, y in ps]
    d.ellipse(esc([(850, 335), (1400, 920)]), fill=215)                                    # anillo de la Arboleda del Crepúsculo
    d.ellipse(esc([(985, 450), (1270, 800)]), fill=25)
    d.polygon(esc([(1800, 340), (2200, 300), (2230, 430), (2170, 700), (2200, 1240), (2010, 1230), (2010, 920), (2070, 560), (1880, 480)]), fill=215)
    d.polygon(esc([(560, 1270), (850, 1215), (1010, 1240), (1290, 1260), (1690, 1250), (1810, 1150), (2200, 1190), (2190, 1400), (1400, 1410), (560, 1330)]), fill=215)
    d.line(esc([(1690, 480), (1665, 640), (1650, 760), (1610, 880)]), fill=105, width=20)   # el escalón al oeste de Villa Oscura
    base = np.asarray(m.filter(ImageFilter.GaussianBlur(15)), float) / 255
    luz = np.asarray(mapa, float) / 255
    det = np.asarray(mapa.filter(ImageFilter.GaussianBlur(5)), float) / 255 - np.asarray(mapa.filter(ImageFilter.GaussianBlur(26)), float) / 255
    alt = base ** 1.15 * np.clip(.72 + det * 3.2, .25, 1.3)
    rng = np.random.default_rng(4)
    lom = np.asarray(Image.fromarray((rng.random((14, 21)) * 255).astype("uint8")).resize(mapa.size, Image.BICUBIC), float) / 255
    alt = np.clip(alt * .78 + lom * .045, 0, 1)
    out = Image.fromarray((alt * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(2.2))
    out.save(os.path.join(AQUI, "ocaso_relieve.png"))


CAMINO_N = [q(2220, 180), q(2060, 300), q(1840, 322), q(1742, 362), q(1712, 440), q(1722, 512), q(1702, 580), q(1748, 660), q(1754, 728)]
CAMINO_E = [q(1754, 728), q(1830, 715), q(1940, 692), q(2030, 632)]
CAMINO_S = [q(1754, 728), q(1756, 790), q(1756, 868), q(1720, 920), q(1560, 942), q(1450, 972), q(1380, 1040), q(1280, 1085), q(1200, 1050), q(1040, 1040)]


PASILLO = [q(1756, 868), q(1766, 960), q(1812, 1150)]      # por aquí baja la cámara: sin árboles encima


def lejos_de(p, lineas, r):
    x, y = p[0] * 100, p[1] * 66.7
    for ln in lineas:
        for a, b in zip(ln, ln[1:]):
            ax, ay, bx, by = a[0] * 100, a[1] * 66.7, b[0] * 100, b[1] * 66.7
            t = max(0, min(1, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / max((bx - ax) ** 2 + (by - ay) ** 2, 1e-6)))
            if (x - ax - t * (bx - ax)) ** 2 + (y - ay - t * (by - ay)) ** 2 < r * r:
                return False
    return True


# casas de Villa Oscura: (modelo, u, v, lado mayor, giro)
CASAS = [("townhall_nowall", *q(1802, 652), 5.0, 222), ("inn", *q(1690, 690), 4.6, 80), ("blacksmith", *q(1846, 768), 3.6, -80),
         ("humantwostory", *q(1692, 780), 3.3, 95), ("human_farm", *q(1862, 846), 3.2, 85), ("stable", *q(1668, 862), 3.2, 80),
         ("humantwostory", *q(1716, 598), 3.0, 30)]


def dentro(p, pol):
    x, y = p
    c = False
    for (x1, y1), (x2, y2) in zip(pol, pol[1:] + pol[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


ZONA = [q(*p) for p in [(300, 420), (640, 410), (900, 270), (1230, 180), (1650, 250), (1960, 260), (1760, 330), (1960, 520), (2040, 560), (2000, 900),
                        (1980, 1230), (1800, 1120), (1690, 1230), (1000, 1220), (520, 1240), (330, 1110), (230, 1000), (200, 640), (170, 500)]]


def bosque(semilla=5):
    """bosque denso con claros: caminos, casas y campos; más apretado alrededor de Villa Oscura (lo que ve la cámara baja)."""
    r = random.Random(semilla)
    im = Image.open(os.path.join(AQUI, "ocaso_relieve.png"))
    caminos = [CAMINO_N, CAMINO_E, CAMINO_S]
    pts, cerca = [], []

    def cabe(p, sep, hc):
        if not lejos_de(p, caminos, hc) or any((p[0] - c[1]) ** 2 * 1e4 + ((p[1] - c[2]) * 66.7) ** 2 < (c[3] * .5 + 1.15) ** 2 for c in CASAS):
            return False
        if not lejos_de(p, [PASILLO], 4.6):
            return False
        return all((p[0] - o[0]) ** 2 * 1e4 + ((p[1] - o[1]) * 66.7) ** 2 > sep * sep for o in pts)

    for _ in range(9000):                                         # alrededor del pueblo
        p = (r.uniform(.655, .845), r.uniform(.30, .64))
        if dentro(p, ZONA) and len(cerca) < 330 and cabe(p, 1.0, 1.75):
            a = r.uniform(2.3, 3.7)
            pts.append((*p, a)); cerca.append(p)
    for _ in range(26000):                                        # el resto de la zona: más bajo y suelto (se ve desde arriba)
        p = (r.uniform(.07, .87), r.uniform(.11, .80))
        if .655 < p[0] < .845 and .30 < p[1] < .64 or not dentro(p, ZONA):
            continue
        if im.getpixel((int(p[0] * 1023), int(p[1] * 682))) > 60 and r.random() < .8:
            continue
        if len(pts) < 1500 and cabe(p, 1.15, 1.1):
            pts.append((*p, r.uniform(1.5, 2.5)))
    return [[round(u, 4), round(v, 4), round(a, 2), r.randrange(360)] for u, v, a in pts]


def capas():
    arb = bosque()
    r = random.Random(8)
    caminos = [CAMINO_N, CAMINO_E, CAMINO_S]
    mata = []
    while len(mata) < 620:
        p = (r.uniform(.69, .80), r.uniform(.40, .61))
        if lejos_de(p, caminos, .95) and all((p[0] - c[1]) ** 2 * 1e4 + ((p[1] - c[2]) * 66.7) ** 2 > (c[3] * .42) ** 2 for c in CASAS):
            mata.append([round(p[0], 4), round(p[1], 4), round(r.uniform(.16, .42), 2), r.randrange(360)])
    L = [dict(tipo="mapa", textura=KIT + "/mapas/zonas4k/ocaso.jpg", altura="/videos/_kit_pro/ocaso_relieve.png", segs=300, falda="#3a2819", quema=.9, gris=.10, sat=.86,
              relieve=[[0, 0], [.9, 0], [3.2, 6.4]], suavizar=1.5)]
    L.append(dict(tipo="suelo_vivo", u=.7465, v=.50, radio=17, segs=170, tierra=KIT + "/wx/tileset/duskwood/duskwooddirt.png",
                  caminos=[CAMINO_N[3:], CAMINO_E[:3], CAMINO_S[:5]], anchoCamino=.82, hoja="#2f3320", hoja2="#6a4f27"))
    L.append(dict(tipo="arboles", puntos=arb, alto=2.6, semilla=3, modelos=[OCA + "trees/duskwoodtree06.glb",
                  OCA + "spooklesstrees/duskwoodtreespookless01.glb"], pesos=[3, 2]))
    L.append(dict(tipo="arboles", puntos=mata, alto=.45, semilla=4, modelos=[OCA + "bush/duskwoodbush07.glb",      # 01/03/06 = pirámides opacas
                  OCA + "detail/duskwoodthornbush01/duskwoodthornbush01.glb"], pesos=[4, 2]))
    # utilería plantada (brota con el bosque)
    L.append(dict(tipo="arboles", medida="mayor", alto=1.0, semilla=6, modelos=[OCA + "duskwoodhaywagon/duskwoodhaywagon.glb"], puntos=[[*q(1722, 836), 1.35, 25]]))
    for k, (n, u, v, an, g) in enumerate(CASAS):
        L.append(dict(tipo="modelo", gltf=CASA % n, u=u, v=v, ancho=an, giro=g, t0=2.75 + .07 * k, ancla="villa" if n == "townhall_nowall" else None, mancha=0, oculta="housesmoke"))
    # faroles del camino: poste del juego + luz que se enciende sola cuando llega la noche
    F = [(1738, 742, 1), (1771, 770, 0), (1739, 806, 1), (1786, 706, 0)]
    L.append(dict(tipo="arboles", semilla=2, alto=1.35, oculta="_B4$", modelos=[WX + "generic/human/passivedoodads/lampposts/duskwoodlamppost.glb"],
                  puntos=[[*q(x, y), 1.35, -90 if izq else 90] for x, y, izq in F]))
    for i, (x, y, izq) in enumerate(F):
        L.append(dict(tipo="farol", u=q(x + (6 if izq else -6), y)[0], v=q(x, y)[1], dy=.86, haloEn=[*q(x + (1.5 if izq else -1.5), y), .88], color="#ffa94d", int=3.6, dist=6, halo=.012, retraso=13 + .6 * i, op=[[0, 1], [7, 1], [9.5, .75]]))
    # luz de las casas (sale por puertas y ventanas)
    for (x, y, dy, it) in [(1790, 700, 1.2, 5), (1716, 700, .9, 4.5), (1806, 776, .9, 5), (1718, 784, .8, 4)]:
        L.append(dict(tipo="farol", u=q(x, y)[0], v=q(x, y)[1], dy=dy, color="#ff8f3a", int=it, dist=6, halo=.003, retraso=11, op=[[0, 1], [7, 1], [9.5, .72]]))
    L.append(dict(tipo="ambiente", cielo=dict(arriba="#070b18", horizonte="#22315a", abajo="#0a0d16", nubes=.42, nubeColor="#33446e",
                  astro=dict(dir=[-.27, .215, -.92], color="#dbe6ff", tam=.11, int=.95),
                  op=[[0, 0], [3.4, 0], [4.6, 1]])))
    L.append(dict(tipo="aves", u=.752, v=.43, radio=5.5, alto=6.2, n=16, tam=.42, color="#0a0a10", ala="#12121a", t0=3.0, op=[[3.0, 0], [3.8, 1], [10, 1]], semilla=5))
    L.append(dict(tipo="pro", muestras=48, brota=True, ventanas="wnd_ext|duskwoodlantern", ventanaK=2.2, sombraNubes=[[0, .42], [4, .42], [6, .15]],
                  sol=[[0, [-46, 58, 22]], [2.4, [-46, 58, 10]], [5.4, [-20, 19, -61]]],
                  frente=dict(desde=[1.10, .42], hasta=[-.15, .58], avance=[[.5, 0], [6.6, 1]], ancho=10, ruido=7.5, solK=.55, cieloK=.42, sol="#7f9be6", cielo="#5575b8",
                              muro=[[.5, 0], [.9, .4], [4.4, .3], [5.6, 0]], muroAlto=3.0, muroAncho=8, muroColor="#0d0b1c"),
                  viento=dict(dir=[-.9, .3], fuerza=[[0, .05], [2.4, .05], [3.6, .16], [5.2, .10], [10, .07]], vel=1.5),
                  niebla=dict(densidad=[[0, .012], [2.2, .02], [4.8, .046], [7, .032], [10, .026]], base=.2, alto=1.25, dia=.2, color="#cdbf9d", colorNoche="#131e3c",
                              rayo="#ffe2b0", rayoNoche="#7f9ff0", rayos=[[0, .25], [4, .6], [6.5, .9], [10, .9]], horizonte=[[0, 0], [3.6, 0], [4.6, .95]], max=80, grumos=.85, g=.6),
                  lente=dict(obturador=.5, apertura=[[0, 6], [3, 7], [6, 6], [10, 4.5]], foco=1.0, sol=.016),
                  bloom=dict(k=.38, umbral=.62, abre=.85), ao=.62, aoRadio=.55,
                  color=dict(exposicion=[[0, 1.0], [3.9, 1.95], [5.0, 1.85], [6, 1.35], [7.5, 1.06], [10, .98]], contraste=[[0, 1.02], [4, 1.05], [6, 1.16], [8, 1.24]], sat=.98, vineta=.32, grano=.011, sombras="#e3ecff", luces="#fff6e6"),
                  fundido=[[0, 0], [.35, 1], [9.75, 1], [10, .0]]))
    return L


def main():
    relieve()
    E = dict(estrella="«la noche que se quedó» → la noche cruza el mapa y a su paso brota el bosque y se encienden los faroles → principio 4", _nota="Prueba de las capas PRO (docs/atlas3d_capas.md §13)", ancho=1920, alto=1080, fps=30, de=0, a=DUR, modulos=["/nucleo/atlas3d/capas_pro.js"],
             fondo="#0b0d12", near=.2, far=600, desenfoque=6, sombra=dict(min=9), ambientacion=dict(sol=1.55, relleno=.62, solTinte=.10),
             camara=[dict(t=0, u=.50, v=.50, dist=88, incl=74, giro=0), dict(t=1.7, u=.525, v=.495, dist=82, incl=68, giro=1),
                     dict(t=3.7, u=.675, v=.485, dist=48, incl=42, giro=6), dict(t=5.7, u=.7455, v=.478, dist=19, incl=16, giro=8, y=1.3),
                     dict(t=7.6, u=.7480, v=.462, dist=12.4, incl=2.0, giro=4, y=2.2), dict(t=10, u=.7495, v=.452, dist=9.6, incl=-6.5, giro=.5, y=2.95)],
             capas=capas())
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(E, open(os.path.join(AQUI, "tomas", "ocaso.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({"_tiempos": "local", "ocaso": [[7.2, "aviso de zona VILLA OSCURA (montaje.py)"]]}, open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print("ocaso.json", len(E["capas"]), "capas")


if __name__ == "__main__":
    main()
