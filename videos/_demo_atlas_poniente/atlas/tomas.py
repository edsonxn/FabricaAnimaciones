# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de la DEMO «Páramos de Poniente» (3-dic-2026; sin canal, NO se sube).
Cada toma se escribe en SEGUNDOS GLOBALES del video, anclada a las PALABRAS de la voz (voz/frases.json, narracion.py):
si cambia la voz, se vuelve a correr y todo cae en su sitio. `toma()` lo pasa a tiempo local.
Helpers copiados de videos/wow_bandas_9dic/atlas/tomas.py (2-3 dic) y adaptados a esta demo:
- FONDO (U15) = mapa M de los REINOS DEL ESTE tal cual (atlas/papel/papel.py): rects «reinos» (continente), «region»
  (Poniente + Elwynn + Ventormenta + Ocaso) y «zona» (Poniente de cerca).
- LOSAS (U14) = el mapa M de cada zona dentro de su contorno (papel/<rect>_losas.jpg; contornos en papel/zonas.json).
- Puntos: coordenadas de zona de Wowhead (x, y de 0 a 100; _investigacion.md §5) → lienzo → u,v del rect.
- Mundo real (U17, el VIAJE): GLB de wow.export (casillas 29-30 × 50-52) con `marco` = el rect del papel en coordenadas
  del juego (MARCO(rect)); utilería suelta de wow.export en wx/utileria/*.glb.
  python videos/_demo_atlas_poniente/atlas/tomas.py   → atlas/tomas/*.json + _lista.json (ventanas globales)
  python nucleo/atlas3d/chequeo.py videos/_demo_atlas_poniente/atlas/tomas --previos videos/wow_bandas_9dic/atlas/tomas ...
"""
import json
import os
import re
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/_demo_atlas_poniente"
UT = R + "/wx/utileria/"
W_, H_ = 1920, 1080

# ----------------------------------------------------------------------- voz (narracion.py → voz/frases.json)
FR = {d["i"]: d for d in json.load(open(os.path.join(V, "voz", "frases.json"), encoding="utf-8"))}


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def F(i):
    """inicio global de la frase i."""
    return FR[i]["inicio"]


def E(i):
    """fin global de la frase i."""
    return round(FR[i]["inicio"] + FR[i]["dur"], 3)


def W(i, pal, n=0):
    """inicio GLOBAL de la n-ésima palabra de la frase i que empieza por `pal` (sin acentos)."""
    p = _n(pal)
    hits = [FR[i]["inicio"] + s for w, s, e in FR[i]["palabras"] if _n(w).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"frase {i}: no está «{pal}» ({FR[i]['texto'][:60]}…)")
    return round(hits[n], 3)


# ----------------------------------------------------------------------- rects del lienzo de Wowhead Forever
RECTS = {
    "reinos": [[22200, 10600], [54200, 28600]],       # papel del continente (papel.py)
    "region": [[33200, 22100], [39600, 25700]],       # Poniente + Elwynn + Ventormenta + Ocaso + el mar
    "zona": [[34000, 23200], [38320, 25630]],         # Poniente de cerca
    "poniente": [[34480, 23360], [37840, 25600]],     # rect del mapa M de la zona (mapas/poniente_4k.jpg)
}
ZL = json.load(open(os.path.join(V, "mapas", "_zonas_lienzo.json"), encoding="utf-8"))


def ZC(x, y, zona="poniente"):
    """coordenada de zona de Wowhead (0-100) → lienzo."""
    (x0, y0), (x1, y1) = ZL["zonas"][zona]["rect"]
    return [x0 + x / 100 * (x1 - x0), y0 + y / 100 * (y1 - y0)]


# puntos medidos (_investigacion.md §5; A = PNJ/objeto exacto, B = centro del área de descubrimiento)
PTS = {
    "colina": ZC(56.2, 47.5),          # torre de la Colina del Centinela / Gryan Mantorrecio (A)
    "colina_area": ZC(55.9, 49.8),     # área (B)
    "saldean": ZC(56.0, 31.2),         # Granjero Saldean (A)
    "molsen": ZC(44.9, 36.3),          # Granja de Molsen (B)
    "campo_funesto": ZC(62.4, 61.4),   # Campo Funesto (B); Segadores de la cosecha 62.6, 60.2 (A)
    "segadores": ZC(62.6, 60.2),
    "cejade": ZC(49.4, 19.3),          # Plantación de Calabazas de Cejade (A, ropero del reloj)
    "jansen": ZC(56.6, 17.6),          # Finca de Jansen (B)
    "jango": ZC(44.7, 24.3),           # Mina de Jango (B)
    "alexston": ZC(38.2, 52.4),        # Hacienda de Alexston (B)
    "arroyo": ZC(43.4, 66.8),          # Arroyo de la Luna (A, mercader Defias)
    "entrada": ZC(42.5, 71.7),         # Ladronera Defias = entrada a las Minas de la Muerte (guías)
    "faro": ZC(30.0, 86.0),            # Faro de Poniente (A, capitán Grisillo)
    "molino_solo": ZC(40.6, 17.1),     # molino solitario de los acantilados (A, jarra del tesoro)
    "costa_oro": ZC(31.4, 41.5),       # Mina de la Costa del Oro (B)
    "villadorada": ZL["pines"]["Goldshire"],
    "ventormenta": [36556, 22568],     # centro del rect de Ventormenta (Wowhead)
}


def UV(mapa, p):
    """lienzo [x, y] (o nombre de PTS) → u,v del rect `mapa`."""
    if isinstance(p, str):
        p = PTS[p]
    (x0, y0), (x1, y1) = RECTS[mapa]
    return [round((p[0] - x0) / (x1 - x0), 4), round((p[1] - y0) / (y1 - y0), 4)]


def MARCO(mapa):
    """[Y oeste, Y este, X norte, X sur] del rect en coordenadas del juego (capa `mundo`). Sale del marco de Poniente
    [3016.67, -483.33, -9400.0, -11733.33] ↔ rect de Wowhead [[34480, 23360], [37840, 25600]] (1,041667 yardas/unidad)."""
    (x0, y0), (x1, y1) = RECTS[mapa]
    k = 3500 / 3360
    return [round(3016.67 - (x0 - 34480) * k, 2), round(3016.67 - (x1 - 34480) * k, 2),
            round(-9400 - (y0 - 23360) * k, 2), round(-9400 - (y1 - 23360) * k, 2)]


# ----------------------------------------------------------------------- papel (U15) y losas (U14)
ZONAS_LZ = json.load(open(os.path.join(AQUI, "papel", "zonas.json"), encoding="utf-8"))


def PAPEL(nombre, **kw):
    """fondo = MAPA M DEL CONTINENTE tal cual (papel/papel.py), con la orla de verdad (<rect>_base_orla.jpg → orlaReal)."""
    # 4-dic: la orla se MIDE de la textura (antes se daba por hecho .35; «reinos» trae .15 → el papel salía estirado ×1,31
    # y la losa de Elwynn caía sobre «DEL ESTE», una zona al norte de la suya). chequeo.py (12) lo da como ERROR.
    from PIL import Image
    fo, fb = (os.path.join(AQUI, "papel", f"{nombre}_{s}.jpg") for s in ("base_orla", "base"))
    c = dict(tipo="mapa", textura=f"{R}/atlas/papel/{nombre}_base_orla.jpg", orlaReal=True, segs=64, relieve=0,
             falda="#0d0b08", gris=.28)
    if os.path.exists(fo) and os.path.exists(fb):
        c["orla"] = round((Image.open(fo).size[0] / Image.open(fb).size[0] - 1) / 2, 4)
    else:
        c.update(textura=f"{R}/atlas/papel/{nombre}_base.jpg", orla=.35); c.pop("orlaReal")
    c.update(kw)
    return c


def POLZ(mapa, zona):
    (x0, y0), (x1, y1) = RECTS[mapa]
    return [[round((x - x0) / (x1 - x0), 4), round((y - y0) / (y1 - y0), 4)] for x, y in ZONAS_LZ[zona]["lienzo"]]


def _dentro(pol, u, v):
    d = False
    for i in range(len(pol)):
        (ua, va), (ub, vb) = pol[i], pol[i - 1]
        if (va > v) != (vb > v) and u < (ub - ua) * (v - va) / (vb - va) + ua:
            d = not d
    return d


def adentro(mapa, zona, p, paso=.15):
    """si el pin cae en la frontera, lo acerca al centro de la zona hasta que cae dentro."""
    pol = POLZ(mapa, zona)
    cu, cv = sum(a for a, _ in pol) / len(pol), sum(b for _, b in pol) / len(pol)
    q = list(p)
    for i in range(8):
        if _dentro(pol, *q):
            return [round(q[0], 4), round(q[1], 4)]
        q = [q[0] + (cu - q[0]) * paso, q[1] + (cv - q[1]) * paso]
    return q


def _recorta01(pol):
    """recorta el contorno al cuadro [0,1]² de su textura (Sutherland-Hodgman)."""
    for eje, lim, dentro_ in ((0, 0., lambda a, l: a >= l), (0, 1., lambda a, l: a <= l),
                              (1, 0., lambda a, l: a >= l), (1, 1., lambda a, l: a <= l)):
        out = []
        for i in range(len(pol)):
            a, c = pol[i - 1], pol[i]
            ia, ic = dentro_(a[eje], lim), dentro_(c[eje], lim)
            if ia != ic:
                k = (lim - a[eje]) / (c[eje] - a[eje])
                out.append([round(a[0] + (c[0] - a[0]) * k, 4), round(a[1] + (c[1] - a[1]) * k, 4)])
            if ic:
                out.append(c)
        pol = out
    return pol


def ZONA(mapa, zona, tramos, elev=2.0, grosor=1.2, ancla=None, puntos=()):
    """losa de la zona con su mapa M: sube en cada (t_sube, t_baja) — t_baja None = hasta el final — y se hunde al bajar.
    `puntos` = u,v que deben quedar dentro (aviso si no: la bandera no subiría con la losa)."""
    pol = _recorta01(POLZ(mapa, zona))
    for p in puntos:
        if not _dentro(pol, *p):
            print(f"  AVISO: {p} no cae dentro de la losa {zona} ({mapa})")
    E_, S_, O_ = [], [], []
    for a, b in tramos:
        E_ += [[a, 0], [a + .8, elev]]; S_ += [[a - .1, 0], [a + .35, 1]]; O_ += [[a - .1, 0], [a, 1]]
        if b is not None:
            E_ += [[b, elev], [b + .7, 0]]; S_ += [[b + .5, 1], [b + 1.1, 0]]; O_ += [[b + 1.0, 1], [b + 1.2, 0]]
    tex = f"{R}/atlas/papel/{mapa}_losas.jpg"
    c = dict(tipo="losa", poligono=pol, textura=tex, tinteK=.03, grosor=grosor, elev=E_, sale=S_, op=O_)
    if ancla:
        c["ancla"] = ancla
    out = [c]
    for a, _ in tramos:
        out.append(polvo(a, .9, poligono=pol, n=60, trozos=20, tam=2.0 * grosor, vel=1.8 * grosor, sube=1.5 * grosor,
                         semilla=int(a * 7) % 97))
    return out


# ----------------------------------------------------------------------- escritura de la toma
LISTA = {}


def toma(nombre, g0, g1, capas, camara, **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = dict(c)
        for k in ("t0", "t1", "t", "abre"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "zoom", "oscuro",
                  "pinturaK", "brilloK", "focoK", "sat", "quema", "papel", "vineta", "faroles_k"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        if c.get("camina"):
            c["camina"] = [[round(a - g0, 3), u, v] for a, u, v in c["camina"]]
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        return c
    for k in ("noche", "desenfoque"):
        if isinstance(EX.get(k), list) and EX[k] and isinstance(EX[k][0], list):
            EX[k] = [[round(a - g0, 3), b] for a, b in EX[k]]
    EX.setdefault("dofSano", True)
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=t0, dur=dur, **kw)


def bandera(t0, uv, color, emblema="ojo", alto=4.5, giro=20, ancla=None):
    c = dict(tipo="bandera", u=uv[0], v=uv[1], alto=alto, t0=t0, color=color, emblema=emblema, giro=giro,
             dy=[[t0, -alto - .2], [t0 + .7, 0]])
    if ancla:
        c["ancla"] = ancla
    return [c, polvo(t0, .5, u=uv[0], v=uv[1], radio=.006 * alto / 2.6, n=22, trozos=0, tam=.8 * alto / 2.6, vel=.6, sube=.6,
                     semilla=int(t0 * 10) % 97)]


def flecha(de, a, t0, color, dur=1.3, ancho=1.2, arco=3.0, curva=0.0, **kw):
    return dict(tipo="flecha", de=de, a=a, t0=t0, dur=dur, color=color, ancho=ancho, arco=arco, curva=curva, **kw)


def mini(nombre, uv, t0, alto=1.6, giro=0, entra="crece", **kw):
    """utilería/edificio de wow.export (wx/utileria/<nombre>.glb) que entra en el mapa."""
    return dict(tipo="modelo", gltf=UT + nombre + ".glb", u=uv[0], v=uv[1], alto=alto, giro=giro, t0=t0, entra=entra, **kw)


AZUL, ROJO, VERDE, ORO, MORADO, BRONCE = "#2f5fd0", "#c62a1e", "#2fae4a", "#d8a23f", "#8a4cff", "#b07a2a"
ROJO_DEFIAS = "#b3231b"

# ======================================================================= TOMAS (las escribe el flujo disenar-tomas-3d)

# ======================================================================= A_reinos · [0, W(1, "O") + .25] · frases 0-1
# «Al oeste del Bosque de Elwynn, a un paso de Ventormenta, están los Páramos de Poniente: el granero del reino.
#  Molinos, granjas de familia y campos hasta el mar. O eso eran.»            (después: clip 01c, la granja en ruinas)
# Papel del continente (U15) con «REINOS DEL ESTE» → retroceso que ENDEREZA (U17) → Elwynn sube en losa (U14) y la
# bandera azul de Ventormenta brota en su sitio → Poniente sube → ★ los CAMPOS DIBUJADOS del mapa M de Poniente se
# encienden en oro, uno a uno, y una flecha dorada lleva la cosecha a la capital → molinos, granjas, espantapájaros y
# pajares REALES (atlas/_utileria_real.json) entran de uno en uno donde están → la cámara se va hacia la costa con los
# últimos campos («hasta el mar») → «O…»: el oro y la flecha se apagan de golpe y Poniente se agrisa → clip.
# Campos: contorno de cada parcela rayada de mapas/poniente.jpg (cv2, rectángulo mínimo del rayado, encogido 12 %),
# en coordenadas de zona 0-100 (las mismas de Wowhead), así caen EXACTOS sobre el dibujo de la losa.
def _toma_A_reinos():
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(V)), "nucleo", "atlas3d"))
    from viaje import endereza, escalonar

    M = "reinos"
    g0, g1 = 0.0, round(W(1, "O") + .25, 3)
    tAl, tBos, tVen = W(0, "Al"), W(0, "Bosque"), W(0, "Ventormenta")
    tPar, tGra, tRei = W(0, "paramos"), W(0, "granero"), W(0, "reino")
    tMol, tGrj, tCam, tMar, tO = W(1, "Molinos"), W(1, "granjas"), W(1, "campos"), W(1, "mar"), W(1, "O")

    def zuv(x, y):                       # coordenada de zona de Poniente (0-100) → u,v del papel del continente
        return UV(M, ZC(x, y))

    def encoge(pol, k=.88):
        cx, cy = sum(a for a, _ in pol) / len(pol), sum(b for _, b in pol) / len(pol)
        return [zuv(cx + (a - cx) * k, cy + (b - cy) * k) for a, b in pol]

    # parcelas rayadas del mapa M (zona 0-100), de norte a sur. Fuera: la de la Finca de Jansen y la del Campo Funesto,
    # que cruzan el contorno de la losa en la orilla del río (el brillo se doblaría por el canto).
    CAMPOS = {
        "cejade":   [[51.25, 26.37], [47.56, 20.45], [50.41, 16.47], [54.09, 22.4]],
        "saldean":  [[53.63, 36.71], [50.8, 30.92], [54.84, 26.48], [57.67, 32.27]],
        "molsen":   [[44.32, 39.81], [41.52, 35.44], [44.82, 30.69], [47.62, 35.06]],
        "alexston": [[37.66, 47.26], [41.6, 51.6], [39.35, 55.85], [35.24, 51.5]],
    }
    # «el granero» = las dos del norte, las más cerca de la capital; «campos … hasta el mar» = Molsen y luego Alexston,
    # la granja más cercana a la costa, que se enciende justo antes de «mar»
    ENCIENDE = [("cejade", tGra), ("saldean", tGra + .14), ("molsen", tCam + .15), ("alexston", tMar - .2)]

    capas = [PAPEL(M, gris=[[g0, .28], [tO, .28], [tO + .2, .42]])]

    # ---- losas (U14): Elwynn (baja, para no tapar «DEL ESTE»; se hunde al acabar la frase 0 para que la frase 1 sea
    # solo de Poniente; la bandera y la punta de la flecha bajan con ella al papel) y Poniente, con su glow
    EL = ZONA(M, "elwynn", [(tBos, E(0) + .2)], elev=.45, grosor=.3, puntos=[UV(M, "ventormenta")])
    EL[0].update(brillo="#ffd27a", brilloAncho=.8, brilloK=[[tBos, 1], [tPar, 1], [tPar + .8, .3]])
    PO = ZONA(M, "poniente", [(tPar - .05, None)], elev=.9, grosor=.45)
    PO[0].update(brillo="#ffc65a", brilloAncho=.9, brilloK=[[tPar, 1], [tO, 1], [tO + .2, 0]],
                 gris=[[tO, 0], [tO + .2, .45]])
    capas += EL + PO

    # ---- modelos, rutas, banderas
    capas += bandera(tVen, UV(M, "ventormenta"), AZUL, emblema="leon", alto=1.5, giro=20, ancla="ventormenta")

    # ★ «granero» / «campos»: las parcelas dibujadas se encienden en oro (suma), una a una; «O…» las apaga de golpe
    for i, (n, t) in enumerate(ENCIENDE):
        r = dict(tipo="region", poligono=encoge(CAMPOS[n]), color="#ffc24a", borde="#ffe7a0", suma=True, opMax=.2,
                 segs=40, op=[[t - .05, 0], [t + .3, 1], [tO, 1], [tO + .15, 0]])
        if i == 0:
            r["estrella"] = True                   # el ★ son las cuatro parcelas (una capa por parcela)
        capas.append(r)

    # ★ «del reino»: la cosecha viaja en una flecha dorada de los campos del norte a la capital
    capas.append(flecha(zuv(53.0, 25.5), UV(M, "ventormenta"), tRei - .1, ORO, dur=1.0, ancho=.42, arco=1.5, curva=.12,
                        op=[[tO, 1], [tO + .15, 0]], estrella=True))

    # minis REALES (posición y giro de los CSV de wow.export; giro del kit = RotationY − 90)
    MOLINOS = [(40.65, 17.5, 283.0), (51.87, 33.48, 161.0), (49.9, 68.69, 188.0)]
    GRANJAS = [("westfall_human_farm_set5", 49.43, 19.14, 131.0),        # Plantación de Calabazas de Cejade
               ("westfall_humantwostory_set1", 56.02, 30.48, 52.5),      # casa de los Saldean
               ("westfall_barn_set1", 38.71, 57.75, 266.5)]              # granero de Alexston (barn_set2: mismo edificio)
    CAMPO = [("westfallhaystack02", 57.17, 20.73, 261.5, .2),
             ("westfallscarecrow", 51.2, 22.01, 25.0, .3),
             ("westfallscarecrow", 54.42, 32.57, 102.5, .3), ("westfallhaystack02", 49.26, 32.58, 200.5, .2),
             ("westfallscarecrow", 44.86, 35.26, 358.0, .3), ("westfallhaystack02", 46.5, 67.98, 340.3, .2),
             ("westfallscarecrow", 46.82, 66.88, 157.0, .3)]

    def chispa(m, r=.004):
        return polvo(m["t0"], .5, u=m["u"], v=m["v"], radio=r, n=14, trozos=0, tam=.45, vel=.45, sube=.35,
                     semilla=int(m["t0"] * 10) % 97)

    mol = escalonar([mini("westfallwindmill", zuv(x, y), 0, alto=.62, giro=g - 90, durEntra=.5)
                     for x, y, g in MOLINOS], tMol, .12)
    grj = escalonar([mini(n, zuv(x, y), 0, ancho=.42, giro=g - 90, durEntra=.55) for n, x, y, g in GRANJAS], tGrj, .12)
    cam_ = escalonar([mini(n, zuv(x, y), 0, alto=a, giro=g - 90, durEntra=.4) for n, x, y, g, a in CAMPO], tCam, .08)
    capas += mol + grj + cam_ + [chispa(m) for m in mol + grj]

    # ---- cámara: retroceso que endereza → Elwynn → Poniente → empuje suave hacia la costa
    cam = endereza(g0, (.462, .676), 27, 40, incl0=40, incl1=54, dur=.6, pasos=5)
    cam += [dict(t=tAl, u=.464, v=.680, dist=37, incl=55, giro=0),
            dict(t=tBos + .6, u=.469, v=.688, dist=32.5, incl=56, giro=0),
            dict(t=tVen + .3, u=.463, v=.693, dist=30, incl=56.5, giro=0),
            dict(t=tPar + .5, u=.449, v=.724, dist=26, incl=57, giro=0),
            dict(t=tGra, u=.444, v=.740, dist=23.5, incl=58, giro=0),
            dict(t=E(0) + .3, u=.441, v=.752, dist=21, incl=58, giro=1),
            dict(t=tGrj + .3, u=.437, v=.765, dist=18.5, incl=58, giro=3),
            dict(t=tCam + .2, u=.433, v=.772, dist=17, incl=57.5, giro=6),
            dict(t=tMar + .3, u=.427, v=.777, dist=16.2, incl=57, giro=9),
            dict(t=g1, u=.425, v=.779, dist=16, incl=57, giro=10)]

    toma("A_reinos", g0, g1, capas, cam, sol=[-40, 70, 30], focoRango=.2,
         desenfoque=[[g0, 7.5], [tPar, 7], [tMol, 6.5]],
         estrella=["«granero» → las parcelas rayadas del propio mapa M se encienden en oro, una a una, y siguen hasta la costa en «campos hasta el mar» → principio 5",
                   "«del reino» → la cosecha sale de Poniente en un arco dorado hasta Ventormenta → principio 8",
                   "«O…» → apagón: el oro y la flecha se van de golpe y Poniente se agrisa → principio 6"],
         # (el ancla «ventormenta» la pone la bandera: punta del asta)
         anclas=dict(elwynn=[.482, .694, .6], poniente=[.436, .770, 1.2],
                     granero=[*zuv(52.5, 24.0), 1.3], molinos=[*zuv(51.87, 33.48), 1.8], granjas=[*zuv(56.02, 30.48), 1.6],
                     costa=[*zuv(36.0, 52.0), 1.2]))


_toma_A_reinos()


# ======================================================================= B_granjas · las granjas de Poniente (dirigida 3-dic)
# REGLA DE ORO (2-dic): base = PAPEL de cerca (U15, el mapa M del continente tal cual) con Poniente arriba en losa con SU
# mapa M (U14), cerca, inclinado y con desenfoque; minis de wow.export en su sitio REAL (atlas/_utileria_real.json) con
# una escala común de edificios (0,04 u/yarda: así la torre no pisa las letras de la Colina) y utilería ×3; NINGÚN 3D
# grande. Dos tramos tapados por CLIPS (U13): gólems [«gólems», E(2) + .25] y granja en ruinas [F(5), «Y»(2.ª) - .1]; la
# cámara sigue viajando debajo. Dirección por frase:
#  «Hoy los bandidos ocupan la Granja de Molsen» → la losa sube; cerca e inclinados sobre Molsen brotan su espantapájaros,
#     su carro y sus dos vacas muertas (y la casa, si ya está exportada) y en «ocupan» sube el estandarte ROJO Defias en el
#     corral (ancla molsen: el mapa M no escribe «Molsen»; lo pone el rótulo 2D).
#  «y por los campos rondan gólems de la cosecha» → rondas color óxido alrededor del campo de Molsen (vigías: media 46.3,
#     37.1) y del de los Saldean (misión 9: los vigías «have taken over the fields»); la cabeza encendida es el gólem.
#     CLIP de gólems; debajo, la cámara viaja al norte.
#  «Los Cejade huyeron tan rápido…» → casa, granero, espantapájaros, vaca y almiares de la plantación brotan en su sitio y
#     ★ pisadas a la carrera salen de la casa hacia el este, rumbo a su campamento del camino (60.0, 19.4) ·
#     «…el reloj de bolsillo» → ★ el DESTELLO del juego (objeto de misión) late en el ropero, dentro de la casa (49.4, 19.35).
#  «Solo los Saldean se negaron a irse» → ★ las granjas vecinas se apagan a fantasma y SOLO la casa de los Saldean sube con
#     color, con sus molinos, espantapájaros y almiares; en «negaron» su tierra queda ceñida por un contorno de oro.
#  «Y en el centro resiste una torre de piedra: la Colina del Centinela» → ★ la torre real (guardtower_set1) sube del icono
#     de torre del propio mapa, con polvo; la cámara llega desde el sur, con las letras de la Colina delante (no las pisa).
#  «donde Gryan Mantorrecio armó la Milicia Popular» → el «!» de misión sobre la torre da paso a la placa verde del juego
#     «Gryan Mantorrecio» (cara en el medallón 2D) y ★ tres flechas doradas salen de la torre a los tres sitios de su primera
#     misión (quest 12): Granja de Molsen, Mina de Jango y Plantación de Calabazas de Cejade.
#  «La Hermandad quemó los campos y saló la tierra…» → CLIP de granja en ruinas; debajo ★ (capa nueva campos_quemados_b)
#     arde el rayado REAL de Molsen y del Campo Funesto («Only the smoking ruins remain»): al volver se ve el frente que
#     termina, brasas, humo y la costra de sal que se extiende (oro → negro → blanco, en su sitio).
#  «Y la guardia de Ventormenta se retiró: le salía demasiado caro» → peones AZULES brotan en el camino real y marchan al
#     norte hasta la salida de la zona; ★ una flecha azul sigue hasta Ventormenta, fuera de Poniente (orla oscura del
#     papel), y la cámara se aleja y sube para seguirla (ancla caro: la moneda 2D; ancla ventormenta: el rótulo 2D).


def ZB(x, y):
    """coordenada de zona de Poniente (Wowhead 0-100) → u,v del papel «zona»."""
    return UV("zona", ZC(x, y))


def _recorta_convexo_B(suj, clip):
    """Sutherland-Hodgman: la parte de `suj` (la losa, puede ser cóncava) dentro del polígono CONVEXO `clip` (un campo)."""
    s = 1 if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(clip, clip[1:] + clip[:1])) > 0 else -1

    def dentro_(p, a, b):
        return s * ((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])) >= 0

    def corte(p, q, a, b):
        den = (p[0] - q[0]) * (a[1] - b[1]) - (p[1] - q[1]) * (a[0] - b[0])
        k = ((p[0] - a[0]) * (a[1] - b[1]) - (p[1] - a[1]) * (a[0] - b[0])) / den
        return [p[0] + k * (q[0] - p[0]), p[1] + k * (q[1] - p[1])]
    out = [list(p) for p in suj]
    for a, b in zip(clip, clip[1:] + clip[:1]):
        ent, out = out, []
        for i in range(len(ent)):
            p, q = ent[i - 1], ent[i]
            if dentro_(q, a, b):
                if not dentro_(p, a, b):
                    out.append(corte(p, q, a, b))
                out.append(q)
            elif dentro_(p, a, b):
                out.append(corte(p, q, a, b))
        if not out:
            break
    return [[round(u, 4), round(v, 4)] for u, v in out]


POL_PON = _recorta01(POLZ("zona", "poniente"))         # = el contorno de la losa de ZONA()
KB = .04                                               # u/yarda de los edificios (bbox de wow.export); utilería ×3
# campos rayados del mapa M (medidos con rejilla sobre mapas/poniente.jpg; hojas en atlas/_dirigir/B_granjas/_z_*.jpg),
# recortados a la losa: la esquina este del Campo Funesto cae fuera del contorno de zonas.json
CAMPO_MOLSEN = _recorta_convexo_B(POL_PON, [ZB(45.0, 31.2), ZB(47.5, 35.0), ZB(44.4, 39.3), ZB(42.05, 35.55)])
CAMPO_FUNESTO = _recorta_convexo_B(POL_PON, [ZB(62.73, 57.24), ZB(65.0, 60.5), ZB(62.14, 64.5), ZB(59.97, 61.3)])
RONDA_MOLSEN = [ZB(48.1, 35.0), ZB(44.4, 39.95), ZB(41.45, 35.55), ZB(45.0, 30.55), ZB(48.0, 34.85)]
RONDA_SALDEAN = [ZB(57.05, 33.25), ZB(53.63, 34.75), ZB(50.9, 31.2), ZB(53.63, 27.7), ZB(56.9, 33.0)]   # sin pisar «FINCA»
TIERRA_SALDEAN = [ZB(50.9, 28.0), ZB(55.0, 27.4), ZB(57.2, 29.4), ZB(57.15, 33.6), ZB(53.8, 34.85), ZB(50.9, 34.5)]
HUELLAS_CEJADE = [ZB(50.3, 19.0), ZB(51.35, 17.55), ZB(53.6, 18.45), ZB(55.5, 19.55), ZB(56.55, 20.55)]  # rodea el campo
CAMINO_GUARDIA = [ZB(57.75, 41.0), ZB(57.75, 37.0), ZB(57.4, 33.0), ZB(57.5, 30.0), ZB(57.85, 27.5), ZB(57.75, 24.3),
                  ZB(58.8, 22.9)]                     # el camino del mapa, de la Colina a la salida NE (dentro de la losa)
TORRE, GRYAN, ROPERO = ZB(56.89, 47.18), ZB(56.2, 47.5), ZB(49.4, 19.35)
SALIDA, VENTORMENTA = ZB(58.8, 22.9), UV("zona", "ventormenta")
MOLSEN_CORRAL = ZB(47.5, 38.4)                         # corral entre carro (46.6, 37.55), casa (46.18, 39.03) y vacas
for _nm, _p in (("corral", MOLSEN_CORRAL), ("ropero", ROPERO), ("torre", TORRE), ("salida", SALIDA),
                ("huellas fin", HUELLAS_CEJADE[-1]), ("guardia inicio", CAMINO_GUARDIA[0])):
    if not _dentro(POL_PON, *_p):
        print(f"  AVISO B_granjas: {_nm} {_p} fuera de la losa de Poniente")

g0, g1 = F(2) - .35, E(5) + .3
tHoy, tBan, tOcu, tGra = W(2, "Hoy"), W(2, "bandidos"), W(2, "ocupan"), W(2, "granja")
tCam, tRon, tGol, tVuelta1 = W(2, "campos"), W(2, "rondan"), W(2, "gólems"), E(2) + .25   # CLIP gólems [tGol, tVuelta1]
tLos, tSej, tHuy, tRel = W(3, "Los"), W(3, "Sejade"), W(3, "huyeron"), W(3, "reloj")
tReg, tBer = W(3, "regalo"), W(3, "Berna")
tSolo, tSal, tNeg = W(4, "Solo"), W(4, "aldean"), W(4, "negaron")
tCen, tRes, tPie, tCnt = W(4, "centro"), W(4, "resiste"), W(4, "piedra"), W(4, "Centinela")
tGry, tArm, tPop = W(4, "Gryan"), W(4, "armó"), W(4, "popular")
tHer, tVuelta2 = F(5), W(5, "Y", 1) - .1                # CLIP granja en ruinas [tHer, tVuelta2]
tGua, tRet = W(5, "guardia"), W(5, "retiró")
tFuego = W(5, "quemó") - .15                           # 4-dic: arde A LA VISTA en «quemó» y la sal cae en «saló»
tSalB = W(5, "saló") - tFuego


def LB(t):
    """segundo GLOBAL → local, para las claves que toma() no convierte (marcha de los peones)."""
    return round(t - g0, 3)


def mB(nombre, xy, t0, alto, giro, entra="crece", **kw):
    """mini de wow.export en su coordenada REAL de zona."""
    return mini(nombre, ZB(*xy), t0, alto=alto, giro=giro, entra=entra, **kw)


FANT = [[tSolo, 1], [tSolo + .6, .35]]                # «Solo los Saldean»: las vecinas se apagan a fantasma
capas = [PAPEL("zona")]
capas += ZONA("zona", "poniente", [(g0 + .1, None)], puntos=(MOLSEN_CORRAL, ROPERO, TORRE, SALIDA))
# lo que pinta el suelo de la losa va antes que lo que se apoya en él
capas.append(dict(tipo="campos_quemados_b", t0=tFuego, dur=1.2, brasas=1.8, sal=tSalB, salDur=.9, humo=14, semilla=5,
                  campos=[dict(poligono=CAMPO_MOLSEN, ini=ZB(46.0, 37.1), retraso=0),        # desde el corral
                          dict(poligono=CAMPO_FUNESTO, ini=ZB(61.3, 59.3), retraso=.35)],    # desde la granja quemada
                  ancla="quemado", estrella=True))
capas.append(dict(tipo="region", poligono=TIERRA_SALDEAN, color=ORO, borde="#ffe08a", opMax=.16,
                  op=[[tNeg - .05, 0], [tNeg + .45, 1], [tCen + .2, 1], [tRes + .3, 0]]))
# --- Molsen (ocupada por los Defias)
capas += [mB("westfallscarecrow", (44.86, 35.26), tHoy, .45, 358,
             op=[[tSolo, 1], [tSolo + .6, .35], [tFuego, .35], [tFuego + .5, 0]]),          # arde con su campo
          mB("westfallwagon01", (46.6, 37.55), tHoy + .22, .3, 137, op=FANT),
          mB("deadcow", (48.59, 40.89), tBan + .1, .22, 249, op=FANT),
          mB("deadcow", (48.7, 40.91), tBan + .2, .22, 23, op=FANT)]
if os.path.exists(os.path.join(V, "wx", "utileria", "moonbrook_human_farm_set2.glb")):           # (preparación)
    capas.append(mB("moonbrook_human_farm_set2", (46.18, 39.03), tOcu - .1, 1.1, 306, entra="sube", op=FANT))
# --- Cejade (huyeron)
capas += [mB("westfall_human_farm_set5", (49.43, 19.14), tVuelta1 + .1, 27.6 * KB, 131, entra="sube", op=FANT),
          mB("westfall_barn_set1", (48.5, 20.33), tSej, 21.6 * KB, 137.5, entra="sube", op=FANT),
          mB("westfallscarecrow", (51.2, 22.01), tSej + .2, .45, 25, op=FANT),
          mB("deadcow", (52.09, 21.89), tSej + .3, .22, 139, op=FANT)]
capas += [mB("westfallhaystack02", xy, tSej + .35 + .1 * i, .55, g, op=FANT)
          for i, (xy, g) in enumerate((((53.1, 25.05), 293.3), ((54.05, 25.56), 17.5), ((55.08, 24.75), 24.7)))]
# --- Saldean (se quedaron)
capas += [mB("westfall_humantwostory_set1", (56.02, 30.48), tSal, 32.4 * KB, 52.5, entra="sube", hunde=4.5 * KB,
             estrella=True),                                                                # ★ solo ellos suben con color
          mB("westfallwindmill", (51.87, 33.48), tSal + .25, 23.4 * KB, 161, entra="sube"),
          mB("westfallwindmill", (52.27, 33.99), tSal + .35, 23.4 * KB, 160.5, entra="sube"),
          mB("westfallscarecrow", (54.42, 32.57), tSal + .45, .45, 102.5)]
capas += [mB("westfallhaystack02", xy, tSal + .55 + .07 * i, .55, g)
          for i, (xy, g) in enumerate((((48.47, 33.55), 284.1), ((49.05, 33.08), 89.0), ((49.86, 33.5), 96.1)))]
# --- Colina del Centinela: ★ la torre sube del icono del mapa (la planta de 27,5 yd cabe sin pisar «COLINA»)
capas += [mB("guardtower_set1", (56.89, 47.18), tRes, 46.4 * KB, 291.5, entra="sube", hunde=6 * KB, ancla="torre_mini",
             estrella=True),
          polvo(tRes, .9, u=TORRE[0], v=TORRE[1], radio=.014, n=40, trozos=14, tam=1.0, vel=1.0, sube=1.0, semilla=41)]
# --- rutas y marcas
for ronda, t in ((RONDA_MOLSEN, tCam), (RONDA_SALDEAN, tRon)):                     # gólems de patrulla
    capas.append(dict(tipo="ruta", ruta=ronda, t0=t, dur=1.5, color="#c4672a", borde="#3a1606", ancho=.2, guion=.55,
                      hueco=.35, puntaColor="rgba(255,170,80,1)", op=[[tVuelta1 - .9, 1], [tVuelta1 - .3, 0]]))
# ★ «huyeron» (4-dic): la carreta de los Cejade (la misma del juego que hay en Molsen) sale de la casa a toda prisa por el
#   borde de su campo, dejando una estela de polvo, y se queda en su campamento del camino
capas.append(mini("westfallwagon01", HUELLAS_CEJADE[0], tHuy - .05, alto=.32, entra="escala", estrella=True, op=FANT,
                  camina=[[tHuy + .1 + .38 * i, u, v] for i, (u, v) in enumerate(HUELLAS_CEJADE)]))
capas += [polvo(tHuy + .1 + .38 * i, .8, u=u, v=v, radio=.006, n=22, trozos=0, tam=.55, vel=.6, sube=.5, semilla=60 + i)
          for i, (u, v) in enumerate(HUELLAS_CEJADE[:-1])]
capas += bandera(tOcu, MOLSEN_CORRAL, ROJO_DEFIAS, emblema="", alto=2.2, giro=20, ancla="molsen")
for i, (dest, curva) in enumerate(((ZB(44.9, 36.3), .12), (ZB(44.7, 24.3), .06), (ZB(49.4, 19.3), -.1))):
    capas.append(flecha(TORRE, dest, tArm + .32 * i, ORO, dur=1.1, ancho=1.0, arco=3.2, curva=curva,
                        op=[[tHer - .35, 1], [tHer + .2, 0]], estrella=i == 0))             # ★ la Milicia sale
capas.append(dict(tipo="peones", ruta=CAMINO_GUARDIA, n=4, sep=.62, alto=.55, color=AZUL, oro=ORO, t0=tGua,
                  marcha=[[LB(tRet), 0], [LB(tRet + 1.45), 1]], op=[[tRet + 1.45, 1], [tRet + 1.95, 0]], ancla="guardia"))
capas.append(flecha(SALIDA, VENTORMENTA, tRet + 1.3, AZUL, dur=1.2, ancho=1.3, arco=5.0, curva=.04, destello=True,
                    estrella=True))                                                         # ★ se va de Poniente
# --- interfaz del juego anclada (al final: escriben profundidad y quedan nítidas)
capas += [dict(tipo="destello_b", u=ROPERO[0], v=ROPERO[1], dy=.75, alto=.8, t0=tRel, t1=tSolo + .3, ancla="reloj",
               estrella=True),
          dict(tipo="aviso_mision", u=TORRE[0], v=TORRE[1], dy=2.05, alto=.85, glifo="!", t0=tCnt, t1=tGry - .02),
          dict(tipo="aviso_mision", u=GRYAN[0], v=GRYAN[1], dy=2.0, alto=.5, glifo="placa", texto="Gryan Mantorrecio",
               t0=tGry, t1=tHer, ancla="gryan")]
cam = [dict(t=g0, u=.466, v=.405, dist=42, incl=60, giro=-22),                 # Molsen desde el suroeste
       dict(t=tGra + .8, u=.467, v=.398, dist=31, incl=54, giro=-12),          # se acerca al estandarte
       dict(t=tGol, u=.486, v=.378, dist=33, incl=53, giro=-4),                # las dos rondas
       dict(t=tVuelta1, u=.502, v=.262, dist=29, incl=52, giro=20),            # (bajo el clip) Cejade desde el sureste
       dict(t=tRel + .1, u=.499, v=.252, dist=24, incl=55, giro=12),           # la casa y el destello
       dict(t=tBer + .5, u=.503, v=.262, dist=27, incl=57, giro=6),
       dict(t=tNeg + .2, u=.515, v=.338, dist=42, incl=60, giro=-6),           # las tres granjas: solo una con color
       dict(t=tRes - .3, u=.540, v=.445, dist=36, incl=56, giro=-12),          # viaje al centro
       dict(t=tPie, u=.553, v=.497, dist=26, incl=50, giro=-4),                # la torre, las letras delante
       dict(t=tGry + .15, u=.551, v=.494, dist=23, incl=52, giro=9),           # Gryan
       dict(t=tPop + .4, u=.508, v=.372, dist=50, incl=60, giro=3),            # las tres flechas de la Milicia
       dict(t=tFuego - .1, u=.525, v=.49, dist=50, incl=57, giro=12),          # 4-dic: Molsen y Campo Funesto ARDEN a la vista
       dict(t=W(5, "para") - .1, u=.529, v=.50, dist=47, incl=57, giro=16),    # la sal; luego el clip
       dict(t=tVuelta2, u=.530, v=.505, dist=46, incl=57, giro=22),            # (bajo el clip) campos quemados
       dict(t=tRet - .1, u=.548, v=.43, dist=44, incl=56, giro=14),            # la guardia en el camino
       dict(t=tRet + 1.5, u=.572, v=.17, dist=66, incl=61, giro=6),            # se aleja: Ventormenta en la orla
       dict(t=g1, u=.577, v=.13, dist=74, incl=63, giro=4)]
toma("B_granjas", g0, g1, capas, cam, sol=[-40, 70, 30], focoRango=.2,
     desenfoque=[[g0, 7], [tGol, 8], [tVuelta1, 8.5], [tBer, 8.5], [tNeg + .2, 7], [tPie, 8.5], [tGry, 9], [tPop + .4, 7],
                 [tVuelta2, 7], [tRet + 1.5, 6], [g1, 6]],                    # global: toma() lo pasa a local
     anclas=dict(cejade=[*ZB(49.6, 19.6), 2.2], saldean=[*ZB(56.0, 31.2), 2.4], torre=[*TORRE, 2.6],
                 caro=[*SALIDA, 2.2], ventormenta=[*VENTORMENTA, 1.2], funesto=[*ZB(62.4, 61.4), 1.2]),
     estrella=["«huyeron» → la carreta de los Cejade sale de su casa a toda prisa por el borde del campo, con estela de "
               "polvo, y se queda en su campamento del camino → principio 2 (el verbo le pasa al mapa)",
               "«el reloj de bolsillo» → el destello dorado de objeto de misión del juego late en el ropero, dentro de la "
               "casa → principio 4 (la interfaz del juego como prueba)",
               "«Solo los Saldean» → las granjas vecinas se apagan a fantasma y solo la casa de los Saldean sube con color "
               "→ principio 6 (el estado cambia en su sitio)",
               "«resiste una torre» → la torre real de wow.export sube del icono de torre del propio mapa → principio 5 "
               "(lo nuevo nace de lo viejo, en su sitio)",
               "«armó la Milicia Popular» → tres flechas doradas de la torre a los tres sitios de su primera misión "
               "(Molsen, Jango, Cejade) → principio 4 (la misión del juego como prueba)",
               "«quemó los campos y saló la tierra» → el rayado real de Molsen y del Campo Funesto arde, se enfría en "
               "brasas y lo cubre una costra de sal → principio 6 (el estado cambia en su sitio)",
               "«se retiró» → la flecha azul de la guardia sale de Poniente hasta Ventormenta, en la orla oscura, y la "
               "cámara se aleja para seguirla → principio 8 (la escala se sale del cuadro)"])


# ======================================================================= C_albaniles · frases 7-10 (3-dic-2026, flujo disenar-tomas-3d)
# PAPEL("region") de ÉPOCA (el montaje lo regradúa a «antiguo» hasta W(10, "Así") - .2). Ventormenta NO tiene losa propia:
# sube como SUBLOSA con el dibujo de la ciudad del mapa M de Elwynn (papel/region_losas.jpg), rótulo «VENTORMENTA»
# entero dentro; Elwynn no sube (receta A de atlas3d_gramatica.md §1.8: la sublosa sale del papel con su halo entero).
#  · Frase 7: la Horda (grunts) arrasa la ciudad (hollín, fuego, humo) → «Hermandad de los Albañiles» = el cordel del
#    replanteo → ★ «piedra por piedra»: la muralla del frente (la que dibuja el mapa M, torres en u .51/.549/.578) se
#    levanta sillar a sillar y cada sillar borra el hollín más cercano (capa nueva `sillares_calb`) → «a la cabeza» = ancla
#    `muro` para la tarjeta con VIDEO de VanCleef (montaje).
#  · Frase 8: «terminaron» = asienta el último sillar y una luz dorada recorre el muro → «los nobles» = losa de
#    PERTENENCIA (Ventormenta azul de Ventormenta, «los de dentro») + tres banderas del león → placa de veredicto (2D) →
#    «motín… disturbios» = el muro tiembla y estallan novas rojas en la ciudad → «una piedra mató» = un sillar del remate
#    sale volando en arco y cae en la ciudad (ancla `golpe` para la tarjeta-foto de Tiffin con su cara).
#  · Frase 9: retroceso (la historia sale de la ciudad, principio 8) → ★ «sacó a los albañiles» = los sillares salen por
#    la puerta y se van dando saltos a Poniente (capa nueva `exodo_calb`; al rojo vivo desde «venganza») → «Poniente» =
#    su losa sube → «Hermandad Defias» = cada sillar se hunde dejando una onda roja y la losa se tiñe de rojo Defias
#    (PERTENENCIA: azul contra rojo). Clip encima [W(9, "Si"), E(9) + .2]: debajo baja Ventormenta y la cámara llega a Poniente.
#  · Frase 10 (mapa de HOY): casa y granero de los Cejade (posiciones del json) suben con un pulso rojo (tomadas),
#    las dos minas de oro con su vagoneta y destello dorado (Jango: boca real; Costa del Oro: PTS), gnolls Zarparrío
#    ESCALONADOS en sus zonas REALES de aparición (_investigacion.md § Gnolls Zarparrío); limpieza antes de D_viaje.
C_G0, C_G1 = F(7) - .35, E(10) + .55       # +.2 s (4-dic): funde de .3 s con D_viaje (empieza en E(10) + .25)
C_CS, C_CE = W(9, "Si"), E(9) + .2          # clip de los Defias encima (montaje.CLIPS)


def _lc(t):
    """segundo global → local de C_albaniles, para los campos que toma() no convierte (tiembla, hollin, lanza, éxodo)."""
    return round(t - C_G0, 3)


# Ventormenta: medida sobre papel/region_losas.jpg (hoja _dirigir/C_albaniles/_sw_losas.jpg): rótulo u .487-.601,
# v .075-.115; ciudad u .49-.60, v .10-.25; dentro del contorno de Elwynn (borde oeste u .475-.49).
C_VENT_POL = [[.486, .07], [.606, .068], [.612, .12], [.612, .21], [.606, .27], [.585, .288], [.55, .292], [.515, .284],
              [.494, .264], [.484, .2], [.479, .12], [.48, .1]]
C_MURO = [[.498, .226], [.511, .237], [.53, .24], [.549, .24], [.563, .25], [.578, .265]]   # muralla del frente del dibujo
C_GRUNT = "/videos/_kit_atlas3d/wx/npc_ok/grunt.glb"
C_GNOLL = "/videos/_kit_atlas3d/wx/creature/gnoll/gnoll_redridgegnollwhelpskin.glb"   # cambiar por la piel Zarparrío (preparación)
AZUL_VENT = "#2f5fb5"

tSube = C_G0 + .08
tH, tA, tDesp = W(7, "Horda"), W(7, "arrasó"), W(7, "después")
tP0, tP1, tFin = W(7, "piedra"), W(7, "piedra", 1), W(8, "terminaron") + .12
tNob, tMot, tDis = W(8, "nobles"), W(8, "motín"), W(8, "disturbios")
tPie, tMato = W(8, "piedra"), W(8, "mató")
tSaco, tVeng, tPon, tHer, tDef = W(9, "sacó"), W(9, "venganza"), W(9, "Poniente"), W(9, "Hermandad"), W(9, "Defias")
tEcho, tMin, tOro, tGno, tZar, tSuc = (W(10, "echó"), W(10, "minas"), W(10, "oro"), W(10, "Nolstar"), W(10, "Parrío"),
                                      W(10, "sucio"))
tLimp = tSuc + .4                            # limpieza de la frase 10 antes del empalme con D_viaje

c_capas = [PAPEL("region")]
# ---- Ventormenta (sublosa) — sube al abrir, se quema con la Horda, sana con el muro, azul en «nobles», baja bajo el clip
c_capas += [
    dict(tipo="losa", poligono=C_VENT_POL, textura=f"{R}/atlas/papel/region_losas.jpg", grosor=1.2, ancla="ventormenta",
         elev=[[tSube, 0], [tSube + .8, 2.0], [C_CS + 1.0, 2.0], [C_CS + 1.7, 0]],
         sale=[[tSube - .08, 0], [tSube + .35, 1], [C_CS + 1.5, 1], [C_CS + 2.1, 0]],
         op=[[tSube - .08, 0], [tSube, 1], [C_CS + 2.0, 1], [C_CS + 2.2, 0]],
         oscuro=[[tA - .05, 0], [tA + .45, .3], [tP0, .3], [tFin, 0]],
         gris=[[tA - .05, 0], [tA + .45, .4], [tP0, .4], [tFin, 0]],
         tinte=AZUL_VENT, tinteK=[[tSube, .03], [tNob - .05, .03], [tNob + .5, .3], [C_CS + .9, .3], [C_CS + 1.3, .03]]),
    polvo(tSube, .9, poligono=C_VENT_POL, n=50, trozos=16, tam=2.4, vel=2.2, sube=1.8, semilla=31),
]
# ---- la Horda arrasa: grunts escalonados alrededor de la ciudad (de cara a la cámara, en 3/4), fuego y humo
for i, (uv, g, an) in enumerate([([.503, .258], -55, "EmoteRoar"), ([.53, .272], -75, "Attack1H"), ([.565, .276], -100, "BattleRoar"),
                                 ([.598, .246], -125, "EmoteRoar"), ([.603, .16], -150, "Ready1H")]):
    c_capas.append(dict(tipo="modelo", gltf=C_GRUNT, u=uv[0], v=uv[1], alto=1.6, giro=g, anim=an, t0=round(tH + i * .1, 3),
                        t1=tDesp + .7, entra="sube", dy=[[tDesp, 0], [tDesp + .6, -1.9]]))
for i, uv in enumerate([[.52, .2], [.546, .165], [.576, .19]]):
    c_capas.append(dict(tipo="nova", u=uv[0], v=uv[1], radio=1.3, t0=round(tA + .05 + i * .15, 3), t1=tDesp + .3, cada=1.0,
                        color="#ff7a1a", intensidad=25, dy=.05))
c_capas.append(polvo(tA + .05, 1.6, area=[.495, .13, .6, .25], n=40, trozos=0, tam=2.6, vel=.5, sube=3.2, vida=2.6,
                     color="#2b2420", op=.7, semilla=41))
# ---- ★ la muralla, sillar a sillar (capa nueva), con el hollín que borra, el temblor del motín y la piedra lanzada
c_capas.append(dict(
    tipo="sillares_calb", estrella=True,
    muro=C_MURO, hiladas=3, largo=.6, alto=.32, fondo=.42, junta=.06, almenas=True,
    abre=W(7, "Hermandad") + .05, trazaDur=1.3, t0=tP0 + .12, lentos=2, paso0=round(tP1 - tP0, 3), t1=tFin,
    caida=.42, altoCaida=4.5, brilloDur=.9,
    hollin=dict(n=24, area=[.495, .125, .6, .262], radio=1.5, aparece=_lc(tA), dur=.7),
    tiembla=[[_lc(tMot - .1), 0], [_lc(tMot + .15), .05], [_lc(tPie - .3), .04], [_lc(tPie), 0]],
    lanza=dict(de=[.54, .24], a=[.53, .165], sale=_lc(tPie), llega=_lc(tMato + .02), arco=3.2, color="#ff3a22"),
    dy=[[C_CS + .6, 0], [C_CS + 1.3, -1.7]], op=[[C_CS + 1.2, 1], [C_CS + 1.4, 0]],
    ancla="muro", anclaGolpe="golpe", semilla=7))
# ---- «los nobles»: tres banderas del león de Ventormenta sobre la ciudad (lejos del rótulo), se hunden bajo el clip
for i, (uv, g) in enumerate([([.52, .186], 18), ([.548, .174], 8), ([.582, .178], -4)]):
    t0b = round(tNob + i * .12, 3)
    c_b = dict(tipo="bandera", u=uv[0], v=uv[1], alto=1.9, t0=t0b, t1=C_CS + 1.0, color=AZUL_VENT, orla=ORO, emblema="leon",
             giro=g, dy=[[t0b, -2.1], [t0b + .7, 0], [C_CS + .3, 0], [C_CS + .9, -2.2]])
    if i == 1:
        c_b["ancla"] = "nobles"
    c_capas.append(c_b)
# ---- «motín… disturbios»: novas rojas pequeñas, escalonadas por la ciudad (un solo pulso cada una)
for uv, t in [([.528, .2], tMot), ([.562, .186], tMot + .3), ([.51, .17], tMot + .62), ([.575, .212], tDis), ([.54, .205], tDis + .32)]:
    c_capas.append(dict(tipo="nova", u=uv[0], v=uv[1], radio=1.1, t0=round(t, 3), t1=round(t + 1.05, 3), cada=1.1,
                        color="#ff4a22", intensidad=18, dy=.05))
# ---- Poniente: sube en «Poniente» y se tiñe de rojo Defias en «Hermandad Defias» (losa de PERTENENCIA, tinte moderado)
C_DEST = [adentro("region", "poniente", p) for p in ([.49, .52], [.455, .535], [.505, .565], [.43, .575], [.47, .595],
                                                    [.44, .62], [.495, .625], [.415, .65], [.46, .66], [.485, .68])]
C_GNOLLS = [  # zonas REALES de aparición (WH Classic, TT npc/117, 124, 98, 1426) → (zona x, y), animación, giro
    ((51.5, 17.5), "Ready1H", -100),            # gnoll del norte (prom. 48.7, 16.3; corrido al este: ahí están la granja y el borde de la losa)
    ((29.0, 44.5), "EmoteWork", -40),           # mineros en la Costa del Oro (28.8-31.4, 44.4-51), encima del rótulo del mapa
    ((31.0, 44.8), "EmoteWork", -130),
    ((50.0, 62.0), "Attack1H", -80),            # brutos al sur de la Colina (47-53, 60-64)
    ((31.5, 69.5), "Ready1H", -60),             # brutos de la costa SO (30-33, 65-74)
    ((62.5, 74.0), "Attack1H", -110),           # capataces del SE (60-65, 70-78)
]
C_GN_UV = [adentro("region", "poniente", UV("region", ZC(x, y))) for (x, y), _, _ in C_GNOLLS]
C_JANGO = UV("region", ZC(44.68, 23.51))     # boca real de la Mina de Jango (md_goldmine_set0, _utileria_real.json)
C_COSTA = UV("region", "costa_oro")          # Mina de la Costa del Oro (PTS, área B: el ícono del mapa M está ahí)
c_pon = ZONA("region", "poniente", [(tPon - .15, None)], ancla="poniente", puntos=C_DEST + C_GN_UV + [C_JANGO, C_COSTA])
c_pon[0]["tinte"] = ROJO_DEFIAS
c_pon[0]["tinteK"] = [[tPon - .15, .03], [tHer - .05, .03], [tDef + .15, .36], [tLimp, .36], [C_G1 - .15, .08]]
c_capas += c_pon
# ---- ★ el éxodo de los albañiles: sus sillares salen por la puerta y se van dando saltos a Poniente (capa nueva)
c_capas.append(dict(
    tipo="exodo_calb", estrella=True,
    ruta=[[.549, .258], [.556, .33], [.551, .405], [.52, .44], [.496, .47]], destinos=C_DEST,
    sep=.2, tam=.5, salto=1.5, alturaSalto=.55, t0=tSaco, llega=_lc(tPon + .15), sepLlega=.06,
    rojo=_lc(tVeng - .05), hunde=_lc(tHer - .05), sepHunde=.07, radioOnda=2.6, ancla="albaniles", semilla=23))
# ---- frase 10 (HOY): «echó a los granjeros» → casa y granero de la Plantación de Calabazas de Cejade (los que huyeron en
#      la frase 3; posiciones del json) suben y laten en rojo: la granja ya es de la Hermandad
for i, (nom, (x, y), an_, g) in enumerate([("westfall_human_farm_set5", (49.43, 19.14), 1.6, 131),
                                           ("westfall_barn_set1", (48.5, 20.33), 1.3, 137.5)]):
    uv, t0g = adentro("region", "poniente", UV("region", ZC(x, y))), round(tEcho + i * .12, 3)
    c_capas += [mini(nom, uv, t0g, ancho=an_, giro=g, entra="sube", t1=tLimp + .55, dy=[[tLimp, 0], [tLimp + .5, -1.6]]),
                dict(tipo="nova", u=uv[0], v=uv[1], radio=1.8, t0=round(t0g + .35, 3), t1=round(t0g + 1.4, 3), cada=1.1,
                     color="#e0301e", intensidad=16, dy=.05),
                polvo(t0g, .5, u=uv[0], v=uv[1], radio=.008, n=18, trozos=0, tam=.9, vel=.6, sube=.6, semilla=50 + i)]
# ---- «se quedó con las minas de oro»: vagoneta en cada boca + destello dorado
for i, (uv, an) in enumerate([(C_JANGO, "jango"), (C_COSTA, "costa_oro")]):
    t0m = round(tMin + i * .12, 3)
    c_capas += [mini("caveminecar01", uv, t0m, alto=.9, giro=-60, entra="crece", t1=tLimp + .55, ancla=an,
                     dy=[[tLimp, 0], [tLimp + .5, -1.3]]),
                dict(tipo="nova", u=uv[0], v=uv[1], radio=1.6, t0=round(tOro + i * .12, 3), t1=round(tOro + i * .12 + 1.05, 3),
                     cada=1.1, color="#ffd24a", intensidad=30, dy=.05)]
# ---- «contrató a los gnolls Zarparrío»: escalonados (uno cada .1 s) en sus zonas reales
for i, (((x, y), an, g), uv) in enumerate(zip(C_GNOLLS, C_GN_UV)):
    t0n = round(tGno + i * .1, 3)
    c_gn = dict(tipo="modelo", gltf=C_GNOLL, u=uv[0], v=uv[1], alto=1.3, giro=g, anim=an, t0=t0n, t1=tLimp + .55, entra="sube",
              dy=[[tLimp, 0], [tLimp + .5, -1.6]])
    if i == 1:
        c_gn["ancla"] = "gnoll"                # minero de la Costa del Oro: placa roja «Minero Zarparrío» (montaje)
    c_capas += [c_gn, polvo(t0n, .45, u=uv[0], v=uv[1], radio=.006, n=14, trozos=0, tam=.7, vel=.5, sube=.5, semilla=60 + i)]

# ---- cámara: Ventormenta de cerca (43-48 % del cuadro) → retroceso a Ventormenta + Poniente → (bajo el clip) Poniente
#      al 51-56 %; `y` en todas las claves (con papel plano la cámara miraría a y = 0, bajo la cara de las losas)
c_cam = [dict(t=t, u=u, v=v, dist=d, incl=i, giro=g, y=y) for t, u, v, d, i, g, y in [
    (C_G0, .548, .205, 30, 55, -8, 2.4),
    (tDesp, .546, .197, 27, 56.5, -5, 3.0),
    (tP0, .545, .2, 24.5, 58, -3, 3.2),
    (tFin, .544, .198, 23.5, 59, -1, 3.3),
    (tPie, .542, .195, 22.5, 60, 0, 3.3),
    (E(8) + .45, .54, .19, 23, 60, 1, 3.3),
    (tSaco + 1.0, .515, .37, 52, 57, 4, 2.2),
    (tPon + .1, .497, .44, 56, 57, 5, 2.0),
    (C_CS, .494, .45, 55, 57.5, 5, 2.4),
    (C_CE - .3, .455, .625, 40, 60, 2, 3.3),
    (tOro, .452, .628, 38.5, 61, 1, 3.3),
    # empalme con D_viaje (4-dic, nota del crítico): MAPA = 100 en los dos rects → region = zona movida y × 4320/6400.
    # D abre en zona (.480, .598, 46, 58, 2) = region (.449, .7092, 31.05); a los .3 s, ≈ zona (.4775, .6064, 44.95)
    (C_G1 - .3, .449, .7092, 31.05, 58, 2, 3.3),
    (C_G1, .4473, .7149, 30.34, 57.6, .7, 3.3)]]

toma("C_albaniles", C_G0, C_G1, c_capas, c_cam,
     desenfoque=[[C_G0, 7], [E(8) + .45, 7.5], [tSaco + 1.0, 6.5], [C_CS, 6.5], [C_CE, 7], [C_G1 - .3, 5.5], [C_G1, 5.5]],
     focoRango=.2,
     anclas={"puerta": [.549, .258, 1.0]},
     estrella=["«piedra por piedra» → la muralla de Ventormenta se levanta sillar a sillar sobre el cordel del replanteo y "
               "borra el hollín de la Horda → principio 2",
               "«una piedra mató a la reina» → un sillar del muro recién hecho sale volando y cae en la ciudad → principio 1",
               "«sacó a los albañiles de la ciudad» → los sillares se van dando saltos a Poniente y se hunden en ella "
               "tiñéndola de rojo Defias → principio 2"])


# ======================================================================= D_viaje · frase 11 · U17 el VIAJE (3-dic)
# «Su guarida está bajo un pueblo fantasma, Arroyo de la Luna: las Minas de la Muerte.»   [F(11) - .35, W(11, "Minas") + .45]
# DOS pasadas con la MISMA cámara (y explícita en TODAS las claves: sin `y` la cámara mira a sueloSuave, que no es igual
# con y sin mundo) y la misma desenfoque; el montaje las mezcla con mg_atlas.destapa() desde el ancla «destino»:
#   D_viaje_papel (A) = papel del continente (rect «zona») + losa de Poniente con su mapa M (una pieza, con glow).
#   D_viaje (B)       = lo mismo + MUNDO REAL wx/mundo/arroyo.glb (casillas 28_52 + 29_52) + ★ remolino. En B la losa va
#                       en DOS piezas: lo de Poniente FUERA de la planta del GLB se queda (cara 1,344 ≈ el suelo real del
#                       borde, 1,15-1,45) y la pieza de DENTRO se hunde al empezar el viaje → donde la cámara ve más allá
#                       del mundo real sigue el mapa M, sin barranco ni papel desnudo.
# Frase por frase (s globales, los manda W()):
#   F(11)-.35  Poniente arriba con glow sobre el papel, cámara media (dist 46 → 40, incl 58 → 56) que deriva al SO.
#   «guarida»  brota la VAGONETA REAL de las Minas (caveminecar01) en la puerta de la mina medida en el GLB (42.8, 71.2;
#              la de las guías es 42.5, 71.7), de lado y a escala de ícono, sin tapar el rótulo impreso «ARROYO DE LA LUNA».
#   «bajo» ★A  la vagoneta se HUNDE en la losa levantando polvo y terrones; la losa baja de elev 2 a 0 (su glow se apaga):
#              la cara queda a 1,344 = el suelo real de Arroyo (1,35-1,37): las dos pasadas casan en el destino.
#   «pueblo»   viaje(): empuje que acelera hacia Arroyo de la Luna (43.4, 66.8) y baja a rasante (incl 56 → 35, ×4 al final).
#   «fantasma» ★B  en la calle vacía del pueblo REAL (entre el ayuntamiento y la posada) nace un REMOLINO DE POLVO.
#   «Arroyo»   la cámara sigue al remolino calle abajo con una órbita que frena (giro -12 → -55; desde el SO, mirando al NE:
#              medido en el DSM del GLB, ni edificios ni la copa del árbol grande lo tapan y ninguna esquina sale del mundo).
#   «Minas»    el remolino pasa junto al carro abandonado y llega a la puerta de la mina (farol + calavera del GLB, zona
#              42.8, 71.2): la mina se lo TRAGA y escupe un soplo de polvo. +.45 → niebla arena → clip de la boca de la mina.
import sys as _sys
_sys.path.insert(0, os.path.join(V, "..", "..", "nucleo", "atlas3d"))
from viaje import viaje as _viaje
from shapely.geometry import Polygon as _Pol, box as _caja

D_T0, D_T1 = F(11) - .35, W(11, "Minas") + .45
D_GUA, D_BAJ, D_PUE, D_FAN = W(11, "guarida"), W(11, "bajo"), W(11, "pueblo"), W(11, "fantasma")
D_ARR, D_MIN = W(11, "Arroyo"), W(11, "Minas")
D_ARROYO = UV("zona", PTS["arroyo"])                 # destino del viaje (mercader Defias, 43.4, 66.8)
D_PUERTA = UV("zona", ZC(42.8, 71.2))                # farol + calavera de la puerta en el GLB (westfalllamppost02)
D_PLANTA = (.30741, .56626, .54444, .77695)          # planta del GLB: Y 2133,3 → 1066,7 · X -10666,7 → -11200 (MARCO zona)
D_MUNDO = R + "/wx/mundo/arroyo.glb"


def _cara_d(t):
    """cara de la losa de Poniente (grosor 1,2): elev 2 → 0 entre «bajo» y +.6 s (claves() = suave por tramo)."""
    s = min(1., max(0., (t - D_BAJ) / .6))
    return 1.344 + 2 * (1 - s * s * (3 - 2 * s))


def _camara_d():
    """la MISMA para las dos pasadas: media → viaje (1 s) → sigue al remolino calle abajo con órbita que frena."""
    cam = [dict(t=D_T0, u=.480, v=.598, dist=46, incl=58, giro=2, y=3.30),
           dict(t=D_T0 + .72, u=.474, v=.618, dist=43.5, incl=57, giro=-1, y=3.30)]
    via = _viaje(D_PUE, D_ARROYO, (.466, .638), 40, 6.4, incl0=56, incl1=35, giro0=-4, giro1=-12, dur=1.0)
    for k in via:
        k["y"] = round(_cara_d(k["t"]) if k["t"] <= D_BAJ + .6 else 1.355, 3)
    return cam + via + [dict(t=D_ARR + .82, u=.4462, v=.6990, dist=5.9, incl=33.5, giro=-28, y=1.365),
                        dict(t=D_ARR + 1.82, u=.4448, v=.7120, dist=5.5, incl=32, giro=-44, y=1.37),
                        dict(t=D_T1, u=.4440, v=.7185, dist=5.2, incl=31, giro=-55, y=1.37)]


def _losas_d(pasada):
    """A: Poniente en una pieza. B: la pieza de FUERA de la planta del mundo se queda; la de DENTRO se hunde (sale → .002)
    en cuanto arranca el viaje, antes de que destapa() enseñe nada de B (k > 0 desde el 20 % del viaje)."""
    pol = _recorta01(POLZ("zona", "poniente"))
    base = dict(tipo="losa", textura=f"{R}/atlas/papel/zona_losas.jpg", tinteK=.03, grosor=1.2,
                elev=[[D_T0, 2], [D_BAJ, 2], [D_BAJ + .6, 0]])
    if pasada == "A":
        return [dict(base, poligono=pol)]
    P_, Q_ = _Pol(pol), _caja(*D_PLANTA)
    fuera = [[round(x, 4), round(y, 4)] for x, y in list(P_.difference(Q_).exterior.coords)[:-1]]
    dentro = [[round(x, 4), round(y, 4)] for x, y in list(P_.intersection(Q_).exterior.coords)[:-1]]
    return [dict(base, poligono=fuera),
            dict(base, poligono=dentro, sale=[[D_PUE + .08, 1], [D_PUE + .18, .002]])]


def _vagoneta_d():
    """«guarida» → brota la vagoneta real; «bajo» → se hunde en la losa (dy) y se apaga."""
    u, v = D_PUERTA           # ancho 1,6 de lado (giro 0): el rótulo impreso acaba en u .4338, la vagoneta empieza en .436
    return [mini("caveminecar01", D_PUERTA, D_GUA, ancho=1.6, giro=0, ancla="guarida",
                 dy=[[D_BAJ, 0], [D_BAJ + .55, -1.5]], op=[[D_BAJ + .38, 1], [D_BAJ + .55, 0]], t1=D_BAJ + .6),
            polvo(D_GUA, .5, u=u, v=v, radio=.012, n=24, trozos=0, tam=1.0, vel=.7, sube=.6, semilla=41),
            polvo(D_BAJ + .05, .5, u=u, v=v, radio=.014, n=34, trozos=9, tam=1.3, vel=.9, sube=.45, tamTrozo=.2,
                  colorTierra="#5a4630", semilla=43)]


def _remolino_d():
    """★ «pueblo fantasma»: calle libre medida en el DSM del GLB (ayuntamiento u ≤ .442, posada u ≥ .447; entre la casa
    de dos plantas u ≤ .443 y la copa del árbol grande u ≥ .4447), pasa junto al carro (42.7, 70.4) y entra por la puerta."""
    t_n = D_PUE + .15
    tramo = [(0, .4446, .6790), (.20, .4447, .6865), (.415, .4446, .6955), (.60, .4442, .7035),
             (.769, .4439, .7112), (.892, .4440, .7172), (1, D_PUERTA[0], D_PUERTA[1] - .001)]
    camina = [[round(t_n + f * (D_MIN - t_n), 3), u, v] for f, u, v in tramo]       # global: toma() pasa `camina` a local
    return dict(tipo="remolino_pon_d", t0=t_n, camina=camina, alto=.7, radio=.07, n=900, tam=.055, vel=7,
                color="#cdb48a", colorFalda="#d9c7a0", boca=D_PUERTA, semilla=23, estrella=True,
                traga=round(D_MIN - .05 - D_T0, 3))                                   # LOCAL: toma() no convierte `traga`


def _escena_d(pasada):
    capas = [PAPEL("zona")] + _losas_d(pasada)
    if pasada == "B":
        capas.append(dict(tipo="mundo", gltf=D_MUNDO, marco=MARCO("zona"),
                          op=[[D_PUE - .01, 0], [D_PUE, 1]], relieve=[[D_PUE + .06, .002], [D_PUE + .18, 1]]))
    capas += _vagoneta_d()
    if pasada == "B":
        capas.append(_remolino_d())
    return capas


for _nom, _pas, _est in (
        ("D_viaje_papel", "A", "«bajo» → la vagoneta real de las Minas se hunde bajo la losa levantando polvo y terrones → principio 2"),
        ("D_viaje", "B", "«pueblo fantasma» → un remolino de polvo cruza la calle vacía del pueblo real y en «Minas» la mina "
                         "se lo traga → principio 1")):
    toma(_nom, D_T0, D_T1, _escena_d(_pas), _camara_d(), estrella=_est, sol=[-50, 50, 25],
         desenfoque=[[D_T0, 5.5], [D_PUE, 5.5], [D_PUE + .75, 7.5], [D_ARR + .1, 8.5], [D_T1, 8.5]],
         anclas=dict(destino=[D_ARROYO[0], D_ARROYO[1], 0], arroyo=[.4440, .6880, 1.0],
                     entrada=[D_PUERTA[0], D_PUERTA[1], .55]))


# ======================================================================= E1_minas · [F(12) − .25, W(12, «puerta») + .3]
# «Fue la mina de oro más rica de los humanos. Hoy tiene túneles, vagonetas, goblins que trabajan para los Defias, y al
#  fondo, una puerta enorme…» (el resto de la 12 y la 13 = clips: túnel 06 y cañón 07c). Director: disenar-tomas-3d, 3-dic.
# INTERIOR sobre el mapa ORIGINAL de la Guía de mazmorras (piso 1, zamimg 1581-1; U14: nada de terreno). Toda la geometría
# está MEDIDA sobre minas_1.jpg (1022×668) en atlas/_dirigir/E1_minas/ (geometria.py + armar.py): las rutas van por el
# suelo de los túneles (Dijkstra sobre la máscara del piso, apartadas de las 2 calaveras), la losa es la PASARELA EN C de
# la Fundición Goblin (su contorno; el pozo de abajo se queda en el papel = «al fondo»), y las vetas van por los túneles
# ordenadas por distancia desde la boca. Ninguna losa ni rótulo 3D tapa «FUNDICIÓN GOBLIN», «SALA DEL MÁSTIL» ni la
# cartela (halo de 1 unidad: queda a ~.45 u del rótulo). La puerta enorme NO sale en este piso (está pasando la fundición,
# en el piso 2): la ruta BAJA al pozo y ahí revienta un fogonazo; el rótulo 2D dice «AL FONDO · la puerta…».
# Forma propia (no repite K10 ni K6a/K6a2): UN solo arco de cámara que abre con la mina ENTERA (d 76), baja al sur a la
# franja de las vagonetas y la Sala del Mástil (d 46) y vira al este para ASOMARSE al pozo de la fundición (incl 50 → 64,
# giro −20° → +7°, d 16). Nada de seguir la cabeza de la ruta, ni portal, ni piso por piso. Encuadre comprobado
# proyectando cada punto con la curva real de la cámara (encuadre_real.py).
# v2 (crítico, 3-dic, R34/U9): «goblins» se VE: la capa 2D (capa2d.py) mete una TARJETA-FOTO con la cara de un goblin de
# las Minas (Gilnid <El fundidor>, jefe de la fundición; warcraft.wiki.gg File:Gilnid.jpg) y la placa «GOBLINS AL SERVICIO
# DE LOS DEFIAS», con su línea punteada a la PASARELA de la fundición (ancla «goblins», banda oeste de la losa, .25 sobre
# su cara), de 104,3 a 106,1 s; el rótulo del oro pasa a «MINAS DE LA MUERTE» + dato (§4.1) y el clip 06b va a «trabajan».
# Sin modelo de goblin en wx/ (no se exportó): el goblin va en 2D, como pidió el crítico. Encuadre de la tarjeta comprobado
# con la maqueta de _dirigir/E1_minas/v2 (papel con la homografía de esta cámara): no tapa «FUNDICIÓN GOBLIN» ni el pozo.
E1_G0, E1_G1 = F(12) - .25, W(12, "puerta") + .3
E1_MAPA = R + "/mapas/" + ("minas_1_4k.jpg" if os.path.exists(os.path.join(V, "mapas", "minas_1_4k.jpg")) else "minas_1.jpg")
E1_ORO, E1_HOY, E1_TUN, E1_VAG = W(12, "oro"), W(12, "Hoy"), W(12, "túneles"), W(12, "vagonetas")
E1_GOB, E1_TRA, E1_DEF = W(12, "goblins"), W(12, "trabajan"), W(12, "Defias")
E1_FON, E1_PUE = W(12, "fondo"), W(12, "puerta")
# ruta de la boca (portal en espiral) a la entrada de la fundición, por la sala amarilla y la Sala del Mástil (101 u)
E1_RUTA_A = [[0.2984, 0.1347], [0.2808, 0.1324], [0.2583, 0.1366], [0.2487, 0.1542], [0.2457, 0.1856], [0.2515, 0.2275],
             [0.2513, 0.2784], [0.2469, 0.3249], [0.2495, 0.3488], [0.2586, 0.3728], [0.2932, 0.4266], [0.2991, 0.4446],
             [0.2983, 0.4775], [0.2888, 0.518], [0.2945, 0.5478], [0.3288, 0.5873], [0.3581, 0.5808], [0.4569, 0.6004],
             [0.4741, 0.6153], [0.48, 0.6332], [0.4786, 0.6542], [0.4446, 0.7111], [0.4384, 0.741], [0.4397, 0.8219],
             [0.4481, 0.8413], [0.4677, 0.8665], [0.5, 0.8937], [0.59, 0.8767], [0.6018, 0.8822], [0.6252, 0.9045],
             [0.6399, 0.9036], [0.6483, 0.8892], [0.6486, 0.8713], [0.6418, 0.8552], [0.6124, 0.8129], [0.6087, 0.761]]
# B1 = por ENCIMA de la pasarela en C (dentro de la losa, ≥ .58 u del borde); B2 = la rampa del este y el pozo (en el
# papel). Partida en dos para que ningún guion cruce el canto de la losa (flotaría).
E1_RUTA_B1 = [[0.6018, 0.7186], [0.5803, 0.6976], [0.5695, 0.6587], [0.5695, 0.6198], [0.5812, 0.5898], [0.5968, 0.5779],
              [0.6204, 0.5763], [0.637, 0.5838], [0.6497, 0.6033], [0.6566, 0.6242]]
E1_RUTA_B2 = [[0.6595, 0.6587], [0.6517, 0.6841], [0.637, 0.6991], [0.6243, 0.6826], [0.6145, 0.6617]]
E1_ANILLO = [[0.5939, 0.5659], [0.5763, 0.5808], [0.5616, 0.6063], [0.5558, 0.6362], [0.5577, 0.6766], [0.5636, 0.6961],
             [0.5841, 0.7216], [0.5959, 0.729], [0.6223, 0.729], [0.6321, 0.7171], [0.6282, 0.7066], [0.5978, 0.7006],
             [0.5822, 0.6811], [0.5744, 0.6527], [0.5773, 0.6243], [0.5832, 0.6078], [0.593, 0.5928], [0.6076, 0.5853],
             [0.6262, 0.5868], [0.6341, 0.5928], [0.6448, 0.6093], [0.6526, 0.6317], [0.6585, 0.6347], [0.6634, 0.6317],
             [0.6605, 0.6078], [0.6429, 0.5778], [0.6311, 0.5689], [0.6106, 0.5644]]
E1_POZO = [[0.5969, 0.5898], [0.5861, 0.6018], [0.5793, 0.6183], [0.5744, 0.6437], [0.5773, 0.6647], [0.5832, 0.6811],
           [0.591, 0.6931], [0.6047, 0.7021], [0.6223, 0.7036], [0.6321, 0.7096], [0.6409, 0.7006], [0.6526, 0.6781],
           [0.6566, 0.6602], [0.6556, 0.6272], [0.6507, 0.6228], [0.6487, 0.6138], [0.6262, 0.5853], [0.6086, 0.5853]]
E1_POZO_C = [0.6162, 0.6465]
# vetas [u, v, s]: s = distancia por el túnel desde la boca (0-1); fuera de rótulos y calaveras; sin la fundición
E1_VETAS = [[0.2681, 0.1317, 0.03], [0.2456, 0.1302, 0.06], [0.2476, 0.1632, 0.06], [0.2466, 0.1901, 0.08],
            [0.2564, 0.2141, 0.09], [0.2632, 0.235, 0.11], [0.2798, 0.2231, 0.12], [0.2407, 0.253, 0.12],
            [0.2779, 0.2545, 0.13], [0.2554, 0.2769, 0.14], [0.2935, 0.2425, 0.14], [0.2955, 0.2695, 0.15],
            [0.271, 0.2889, 0.15], [0.2006, 0.262, 0.16], [0.2417, 0.3159, 0.16], [0.2622, 0.3623, 0.2],
            [0.2456, 0.3907, 0.21], [0.2828, 0.3383, 0.22], [0.2886, 0.3772, 0.23], [0.2701, 0.4027, 0.23],
            [0.2896, 0.4027, 0.24], [0.2691, 0.4341, 0.25], [0.2838, 0.4296, 0.25], [0.3072, 0.4207, 0.26],
            [0.2935, 0.4656, 0.28], [0.3131, 0.4626, 0.29], [0.3297, 0.4386, 0.29], [0.3425, 0.4162, 0.3],
            [0.3023, 0.485, 0.3], [0.3474, 0.3847, 0.31], [0.2877, 0.503, 0.31], [0.362, 0.3877, 0.32],
            [0.2896, 0.5269, 0.32], [0.3728, 0.4177, 0.33], [0.3023, 0.5659, 0.35], [0.3317, 0.5913, 0.38],
            [0.3552, 0.5793, 0.41], [0.3885, 0.6452, 0.46], [0.4022, 0.6018, 0.46], [0.4305, 0.5883, 0.49],
            [0.4413, 0.6108, 0.5], [0.4481, 0.5808, 0.51], [0.4579, 0.6018, 0.52], [0.4706, 0.5704, 0.54],
            [0.4746, 0.6183, 0.54], [0.4804, 0.6497, 0.56], [0.4883, 0.6692, 0.58], [0.4432, 0.6946, 0.6],
            [0.5186, 0.5015, 0.61], [0.4393, 0.7171, 0.62], [0.4364, 0.7455, 0.64], [0.4413, 0.7725, 0.65],
            [0.4403, 0.8039, 0.68], [0.4481, 0.8368, 0.7], [0.4521, 0.8683, 0.72], [0.4354, 0.8743, 0.73],
            [0.4716, 0.8802, 0.74], [0.455, 0.8937, 0.74], [0.4922, 0.8907, 0.76], [0.5088, 0.8967, 0.77],
            [0.5245, 0.9012, 0.79], [0.5509, 0.8608, 0.81], [0.5685, 0.8638, 0.83], [0.5685, 0.8907, 0.83],
            [0.593, 0.8728, 0.85], [0.6076, 0.8877, 0.87], [0.635, 0.9162, 0.91], [0.6468, 0.8743, 0.93],
            [0.6566, 0.9222, 0.93], [0.6663, 0.8982, 0.94], [0.6243, 0.8249, 0.96], [0.6096, 0.8219, 0.97],
            [0.6213, 0.7964, 0.98], [0.6076, 0.7859, 1], [0.6213, 0.7725, 1]]
# la vagoneta que rueda: puntos 17 → 22 de la ruta A (salida de la sala amarilla → pasillo hacia la Sala del Mástil),
# segundos desde «vagonetas», repartidos por largo (11,8 u en 1 s); se para donde la cámara aún la ve
E1_RUEDA = [[.05, 0.4569, 0.6004], [.218, 0.4741, 0.6153], [.33, 0.48, 0.6332], [.447, 0.4786, 0.6542],
            [.876, 0.4446, 0.7111], [1.05, 0.4384, 0.741]]

capas = [
    dict(tipo="mapa", textura=E1_MAPA, segs=64, relieve=0, orla=.3,
         gris=[[E1_G0, .05], [E1_HOY - .1, .05], [E1_HOY + .5, .2]],
         oscuro=[[E1_G0, 0], [E1_HOY - .1, 0], [E1_HOY + .5, .1], [E1_FON, .1], [E1_PUE, .15]]),
    # «goblins»: sube SOLO la pasarela en C (U14: es el mismo mapa M, tinteK .03); el pozo se queda abajo y brilla
    dict(tipo="losa", poligono=E1_ANILLO, grosor=.6, tinteK=.03, canto="#2a1d12", brillo="#ff8a2a", brilloAncho=1.0,
         elev=[[E1_GOB - .1, 0], [E1_GOB + .7, 1.2]], sale=[[E1_GOB - .1, 0], [E1_GOB + .35, 1]],
         op=[[E1_G0, 0], [E1_GOB - .12, 0], [E1_GOB - .1, 1]],
         brilloK=[[E1_GOB, 1], [E1_TRA - .02, 1], [E1_TRA + .08, 1.9], [E1_TRA + .45, 1.1]]),
    polvo(E1_GOB - .05, .8, poligono=E1_ANILLO, n=36, tam=1.1, vel=1.0, sube=.8, trozos=5, semilla=12),
    # ★ «oro» → las vetas se encienden en ola de la boca al fondo y en «Hoy» se apagan con un último fogonazo (pr. 6)
    dict(tipo="vetas_oro_e1", vetas=E1_VETAS, t0=E1_ORO - .08, dur=1.25, t1=E1_HOY, durApaga=.45, tam=.3, brillo=1.6,
         dy=.22, semilla=31, estrella=True),
    # «túneles»: la ruta de los Defias por el suelo de los túneles, de la boca a la fundición
    dict(tipo="ruta", ruta=E1_RUTA_A, t0=E1_TUN - .08, dur=1.7, color="#c8352a", borde="#2a0a06", ancho=.34, guion=1.1,
         hueco=.7),
    # «vagonetas» (U16: utilería de las propias Minas): una parada en la cámara lateral del pasillo, una volcada en la
    # galería ciega, otra que RUEDA por la ruta (ancla «vagoneta») y la madera de Sneed en la Sala del Mástil; todas en la
    # franja que encuadra la cámara en ese momento (comprobado proyectando cada punto: encuadre_real.py)
    mini("caveminecar01", (.4902, .6737), E1_VAG + .1, alto=1.3, giro=75),
    mini("caveminecarwrecked01", (.5186, .506), E1_VAG + .2, alto=1.1, giro=35, entra="cae"),
    mini("caveminecar01", E1_RUEDA[0][1:], E1_VAG + .03, alto=1.3, entra="escala", ancla="vagoneta",
         camina=[[E1_VAG + d, u, v] for d, u, v in E1_RUEDA]),
    mini("deadminelumberpilelarge", (.4442, .8623), E1_VAG + .3, alto=1.0, giro=-20),
    # «trabajan» (U16 en la fundición): el ancla que forjan para el barco cae al pozo
    mini("deadmineanchor", (.593, .6198), E1_TRA + .04, alto=1.8, giro=-30, entra="cae"),
    polvo(E1_TRA + .5, .45, u=.593, v=.6198, radio=.008, n=16, trozos=0, tam=.7, vel=.5, sube=.4, semilla=23),
    # ★ «trabajan» → la fragua del pozo echa chispas con gravedad y una luz naranja que parpadea (pr. 2)
    dict(tipo="chispas_e1", u=E1_POZO_C[0], v=E1_POZO_C[1], radio=1.2, t0=E1_TRA - .06, t1=E1_G1, ritmo=38, vel=[3, 6],
         apertura=.35, vida=[.5, 1.1], tam=.3, luz=45, dyLuz=1.6, entra=.3, semilla=53, estrella=True),
    polvo(E1_TRA, 1.6, area=[.574, .585, .657, .71], areaPol=E1_POZO, n=18, color="#4a423a", op=.45, tam=1.6, vel=.3,
          sube=1.2, vida=2.2, semilla=29),
    # «Defias» → la ruta sigue por la pasarela; «al fondo» → baja por la rampa al pozo
    dict(tipo="ruta", ruta=E1_RUTA_B1, t0=E1_DEF - .3, dur=1.05, color="#c8352a", borde="#2a0a06", ancho=.3, guion=.9,
         hueco=.55, dy=.05),
    dict(tipo="ruta", ruta=E1_RUTA_B2, t0=E1_FON - .35, dur=.7, color="#c8352a", borde="#2a0a06", ancho=.3, guion=.9,
         hueco=.55),
    # ★ «al fondo» → los barriles de Pólvora Defias aparecen en el pozo antes de que se diga «cañonazos» (pr. 7)
    mini("deadminepowderkeg", (.5988, .6826), E1_FON - .05, alto=.7),
    mini("deadminepowderkeg", (.589, .6677), E1_FON + .05, alto=.62, giro=40),
    # «puerta» → fogonazo en el fondo del pozo (la puerta se abre a cañonazos) y corte al clip
    dict(tipo="chispas_e1", u=E1_POZO_C[0], v=E1_POZO_C[1], radio=.8, t0=E1_PUE - .02, t1=E1_PUE + .1, ritmo=900,
         vel=[6, 11], apertura=.6, vida=[.5, .9], tam=.4, luz=170, entra=.05, destello=7, color="#fff1c4",
         color2="#ff6a1a", semilla=71),
    polvo(E1_PUE, .5, u=E1_POZO_C[0], v=E1_POZO_C[1], radio=.03, n=26, color="#4a423a", tam=1.2, vel=2.2, sube=1.4,
          trozos=6, tamTrozo=.12, semilla=19),
]
cam = [
    dict(t=E1_G0, u=.455, v=.52, dist=76, incl=50, giro=-20),          # la mina ENTERA con su cartela (de la boca a la Sala)
    dict(t=E1_HOY, u=.457, v=.53, dist=70, incl=51, giro=-17),         # casi quieta mientras se lee el rótulo del oro
    dict(t=E1_VAG + .3, u=.50, v=.70, dist=46, incl=53, giro=-11),     # baja a la franja de las vagonetas y la Sala
    dict(t=E1_GOB + .61, u=.575, v=.665, dist=30, incl=56, giro=-4),   # vira al este: la fundición
    dict(t=E1_FON, u=.608, v=.655, dist=19, incl=61, giro=3),          # se asoma al pozo
    dict(t=E1_G1, u=.614, v=.655, dist=16, incl=64, giro=7),
]
# anclas de la capa 2D: «mina» = cámara lateral del túnel oeste (rótulo nombre + dato); «goblins» = banda oeste de la
# PASARELA (dentro de E1_ANILLO, .25 sobre la cara de la losa: ahí acaba la línea punteada de la tarjeta del goblin);
# «puerta» = centro del pozo (rótulo AL FONDO a su izquierda)
toma("E1_minas", E1_G0, E1_G1, capas, cam, sol=[-35, 72, -25], focoRango=.2,
     desenfoque=[[E1_G0, 7], [E1_TUN, 8], [E1_G1, 9]],
     anclas={"mina": [.3728, .4177, 1.2], "goblins": [.566, .655, .25], "puerta": [E1_POZO_C[0], E1_POZO_C[1], .5]},
     estrella=["«oro» → vetas de oro que se encienden en ola por los túneles y en «Hoy» se apagan → principio 6",
               "«trabajan» → la fragua del pozo echa chispas y luz que parpadea → principio 2",
               "«fondo» → barriles de Pólvora Defias en el pozo antes de «cañonazos» → principio 7"])


# ======================================================================= E2_cala · frases 14-15 (director E2, 3-dic)
# Ventana [F(14) - .25, E(15) + .35] sobre el MAPA DE MAZMORRA 2 (Fundición Goblin → muelle → Cala del Acorazado, U14).
# Tapada por el CLIP del barco [W(14, "construido"), E(14) + .25]: debajo la cámara solo deriva (giro -6 → +5) y la pila
# de madera de popa brota 0,5 s antes de que se vaya el clip, para verla asentarse al volver.
# Contornos medidos con cv2 sobre mapas/minas_2.jpg (1022 x 668; el _4k es el mismo dibujo x 4), en
# atlas/_dirigir/E2_cala/_poligonos.py: E2_CALA = el agua de la cala SIN la cola del túnel (la puerta del cañón queda en su
# borde oeste) y unos px por debajo del cartucho «MINAS DE LA MUERTE» y su voluta (no parte rótulos; «CALA DEL ACORAZADO»
# entero dentro); E2_BARCO = el casco dibujado (proa al norte, 18,6 u de manga, 27 de eslora).
# La PUERTA GIGANTE no está dibujada: va en ESQUEMA (capa compuerta_e2 + rótulo 2D «el mapa no la dibuja») al norte,
# delante de la proa (warcraft.wiki.gg/wiki/Deadmines: «inside the Deadmines this gate exists to the north»;
# warcraft.wiki.gg/wiki/Ironclad_Cove: la puerta enorme está hecha para que el barco salga), con la luz del ancho del
# casco y BAJA (hojas 2,4 u, pilares ≈ 3,6: con incl 64-65 no tapan las letras del cartucho, medido con
# chequeo.proyectar). Las hojas se HUNDEN para abrir (no barren el cartucho de arriba ni el barco de abajo) y vuelven a subir en
# «terminen»: el barco nunca zarpa en el juego.
E2_MZ = f"{R}/mapas/minas_2_4k.jpg" if os.path.exists(os.path.join(V, "mapas", "minas_2_4k.jpg")) else f"{R}/mapas/minas_2.jpg"
E2_CALA = [[0.3327, 0.1692], [0.3307, 0.5], [0.3356, 0.512], [0.3327, 0.5539], [0.3777, 0.6213], [0.3914, 0.7335],
           [0.4139, 0.7829], [0.4667, 0.8249], [0.5137, 0.8009], [0.5538, 0.7964], [0.6703, 0.7141], [0.7025, 0.6811],
           [0.7241, 0.6707], [0.7466, 0.6392], [0.7524, 0.5898], [0.7446, 0.5584], [0.7446, 0.506], [0.7613, 0.4581],
           [0.7603, 0.4341], [0.7505, 0.4102], [0.7505, 0.3892], [0.7622, 0.3653], [0.7622, 0.3129], [0.7564, 0.2889],
           [0.7524, 0.2006], [0.7339, 0.1557], [0.725, 0.1512], [0.3513, 0.1512]]
E2_BARCO = [[0.6037, 0.1796], [0.6184, 0.1976], [0.6409, 0.2246], [0.6605, 0.2425], [0.6791, 0.2769], [0.6898, 0.3144],
            [0.6957, 0.3743], [0.6977, 0.4341], [0.6928, 0.494], [0.681, 0.5389], [0.6654, 0.5719], [0.6409, 0.5958],
            [0.6067, 0.6018], [0.5753, 0.5958], [0.5528, 0.5719], [0.5333, 0.5389], [0.5215, 0.5015], [0.5117, 0.4491],
            [0.5137, 0.3892], [0.5205, 0.3368], [0.5333, 0.2919], [0.5528, 0.2545], [0.5753, 0.2275], [0.591, 0.2021]]
E2_P = dict(puerta_canon=[.3346, .494], tunel=[.2935, .503], barril1=[.3444, .506], barril2=[.3581, .4955],
            cajas=[.4237, .3563], madera_muelle=[.4472, .247], ancla_pasarela=[.7407, .3832], madera_popa=[.501, .5868],
            madera_proa=[.5362, .2246], cubierta=[.632, .335], proa=[.6037, .1796], compuerta=[.6037, .1587],
            rumbo=[.6037, .1497])
E2_FAJA = [[.500, .150], [.708, .150], [.708, .168], [.500, .168]]      # pie de la compuerta (polvo y espuma)


def _toma_E2_cala():
    g0, g1 = F(14) - .25, E(15) + .35
    tDe, tCa, tBa, tGu, tEn = W(14, "Detrás"), W(14, "Cala"), W(14, "barco"), W(14, "guerra"), W(14, "enorme")
    c1 = E(14) + .25                                     # fin del clip del barco (empieza en W(14, "construido"))
    tB2, tNo, tLa = W(15, "barco"), W(15, "nombre"), W(15, "La")
    tPu, tGi, tZa, tTe = W(15, "puerta"), W(15, "gigante"), W(15, "zarpe"), W(15, "terminen")
    P_ = E2_P
    capas = [
        # el mapa ORIGINAL de la mazmorra (U14), siempre opaco
        dict(tipo="mapa", textura=E2_MZ, segs=64, relieve=0, orla=.3, falda="#0d0b08", gris=.06),
        # «Detrás»: viene del clip del cañón que apunta a su propia puerta → la puerta de hierro acaba de volar
        dict(tipo="nova", u=P_["puerta_canon"][0], v=P_["puerta_canon"][1], radio=3.2, color="#ffb070", t0=g0 + .05,
             t1=g0 + 1.2, cada=1.6, intensidad=30),
        polvo(g0 + .03, 1.0, u=P_["puerta_canon"][0], v=P_["puerta_canon"][1], radio=.018, n=44, trozos=16, tam=1.1,
              vel=1.7, sube=1.0, semilla=14),
        mini("caveminecar01", P_["tunel"], g0 + .1, alto=1.3, giro=27),                       # la vagoneta del túnel
        # LOSAS (orden: losas → modelos → rutas/banderas → fichas). «Cala del Acorazado»: el agua de la cala sube con su
        # rótulo impreso entero, glow dorado
        dict(tipo="losa", poligono=E2_CALA, textura=E2_MZ, tinteK=.03, grosor=1.0,
             elev=[[tCa - .05, 0], [tCa + .75, 1.2], [tLa, 1.2], [tLa + .7, 0]],
             sale=[[tCa - .15, 0], [tCa + .3, 1], [tLa + .5, 1], [tLa + 1.1, 0]],
             op=[[tCa - .15, 0], [tCa - .05, 1], [tLa + 1.0, 1], [tLa + 1.2, 0]],
             brillo="#ffc65a", brilloAncho=2.4, ancla="cala"),
        polvo(tCa, .9, poligono=E2_CALA, n=70, trozos=22, tam=2.0, vel=1.8, sube=1.5, semilla=41),
        # «un barco de guerra enorme»: el casco DIBUJADO se despega del agua como su propia losa (elev por ENCIMA de la
        # cara de la cala, 1.2 + 1.12 = 2.32: si no, quedaría enterrado) con glow rojo; en «enorme» sube otro poco;
        # en «barco» (frase 15) el glow late una vez
        dict(tipo="losa", poligono=E2_BARCO, textura=E2_MZ, tinteK=.03, grosor=.8,
             elev=[[tBa - .05, 0], [tBa + .6, 2.6], [tEn, 2.6], [tEn + .55, 3.4], [tLa - .15, 3.4], [tLa + .55, 0]],
             sale=[[tBa - .15, 0], [tBa + .3, 1], [tLa + .35, 1], [tLa + .9, 0]],
             op=[[tBa - .15, 0], [tBa - .05, 1], [tLa + .85, 1], [tLa + 1.0, 0]],
             brilloK=[[tB2 - .05, 1], [tB2 + .2, 1.8], [tB2 + .75, 1]],
             brillo="#ff4a2a", brilloAncho=2.6, ancla="barco"),
        polvo(tBa + .1, .8, poligono=E2_BARCO, n=50, trozos=14, tam=1.6, vel=1.5, sube=1.3, semilla=17),
        # utilería de la mazmorra (U16) en los muelles y la pasarela, sin tapar salas ni rótulos; sube y baja con la cala
        mini("deadminepowderkeg", P_["barril1"], tCa + .30, alto=1.3, giro=10),             # pólvora junto a la puerta
        mini("deadminepowderkeg", P_["barril2"], tCa + .40, alto=1.2, giro=-35),
        mini("deadminecargoboxes", P_["cajas"], tCa + .50, alto=1.6, giro=80),              # carga en la pasarela oeste
        mini("deadminelumberpilelarge", P_["madera_muelle"], tCa + .60, alto=1.4, giro=-20),
        mini("deadmineanchor", P_["ancla_pasarela"], tCa + .70, alto=2.4, giro=90),         # ancla en la pasarela este
        # «en cuanto lo terminen» (adelanto): pilas de madera junto al casco, la de popa brota bajo el final del clip
        mini("deadminelumberpilelarge", P_["madera_popa"], c1 - .5, alto=1.5, giro=35, durEntra=.9),
        mini("deadminelumberpilelarge", P_["madera_proa"], c1 + .1, alto=1.3, giro=-50),
        # «de guerra»: estandarte rojo de la Hermandad clavado en la cubierta (sube con el casco)
        *bandera(tGu + .02, P_["cubierta"], ROJO_DEFIAS, emblema="ninguno", alto=4.0, giro=20),
        # «zarpe»: el rumbo del barco, de la cubierta por la proa y el paso de la compuerta hasta el borde del cartucho;
        # en «terminen» se apaga a medias (el barco nunca sale)
        dict(tipo="ruta", ruta=[[.6037, .3413], [.6037, .27], [.6037, .2], P_["proa"], P_["compuerta"], P_["rumbo"]],
             t0=tZa - .05, dur=1.05, color=ROJO_DEFIAS, borde="#3a0d08", ancho=.42, guion=1.0, hueco=.55, dy=.25,
             op=[[tTe, 1], [tTe + .6, .45]]),
        # ★ «La puerta gigante… para que zarpe… en cuanto lo terminen»
        dict(tipo="compuerta_e2", u=P_["compuerta"][0], v=P_["compuerta"][1], ancho=19.6, alto=2.4, pilar=1.8, giro=0,
             t0=tPu - .08, t1=g1, dy=[[tPu - .08, -4.2], [tPu + .5, 0]],
             zoom=[[tGi - .02, .84], [tGi + .3, 1.06], [tGi + .5, 1.0]],
             abre=tZa - .1, t=tTe + .05, ancla="puerta", semilla=141, estrella=True),
        polvo(tPu - .02, .8, poligono=E2_FAJA, n=60, trozos=10, tam=1.2, vel=1.2, sube=1.0, semilla=53),
        polvo(tZa - .05, .9, poligono=E2_FAJA, n=46, trozos=0, tam=1.0, vel=.9, sube=.7, semilla=59),
    ]
    camara = [
        dict(t=g0, u=.333, v=.494, dist=19, incl=47, giro=-62),            # en la puerta del cañón, mirando por el túnel
        dict(t=tDe - .05, u=.338, v=.492, dist=19.5, incl=47.5, giro=-60),
        dict(t=tCa + .2, u=.52, v=.452, dist=47, incl=54.5, giro=-31),     # «Detrás»: cruza la puerta y sube sobre la cala
        dict(t=tCa + .95, u=.552, v=.50, dist=54, incl=63, giro=-14),      # la cala entera (≈ 76 % del ancho), sin ver el canto del mapa
        dict(t=tBa + .05, u=.59, v=.43, dist=45, incl=60, giro=-12),       # «barco»
        dict(t=tEn + .45, u=.604, v=.41, dist=42, incl=59, giro=-6),       # «enorme»: retrocede un poco
        dict(t=c1 - .1, u=.607, v=.41, dist=37, incl=58, giro=5),          # bajo el clip: solo deriva
        dict(t=tNo - .3, u=.605, v=.40, dist=35, incl=58.5, giro=8),
        dict(t=tLa - .25, u=.605, v=.37, dist=35.5, incl=59, giro=8),
        dict(t=tGi + .1, u=.604, v=.225, dist=31, incl=64, giro=4),        # «La puerta gigante», con el cartucho arriba
        dict(t=tZa + .15, u=.604, v=.21, dist=30, incl=65, giro=1),
        dict(t=g1, u=.603, v=.215, dist=31.5, incl=65, giro=-3),
    ]
    toma("E2_cala", g0, g1, capas, camara, sol=[-35, 65, 30], desenfoque=8, focoRango=.2,
         anclas=dict(tunel=[P_["puerta_canon"][0], P_["puerta_canon"][1], 1.5], proa=[*P_["proa"], 1.0],
                     rumbo=[*P_["rumbo"], .8]),
         estrella=["«La puerta gigante… para que zarpe… en cuanto lo terminen» → la puerta de mar que el mapa no dibuja "
                   "brota en esquema delante de la proa, en «zarpe» sus dos hojas se hunden en el agua y el rumbo rojo del "
                   "barco cruza el paso; en «terminen» vuelven a subir: nunca zarpó → principio 2 (el verbo le pasa al "
                   "mapa) y principio 6 (el estado cambia en su sitio)",
                   "«un barco de guerra enorme» → el barco DIBUJADO en el mapa se despega del agua de la cala como su propia "
                   "losa con glow rojo y en «enorme» sube otro poco → principio 5 (lo nuevo nace de lo viejo, en su sitio)",
                   "«ni siquiera tiene nombre en el juego» → la placa verde de nombre del juego sale sobre el barco VACÍA "
                   "(«· · ·») y la placa de veredicto lo confirma → principio 4 (la interfaz del juego es la prueba)"])


_toma_E2_cala()


# ======================================================================= F_carta + F_regreso · frases 17-19 · la carta y el REGRESO (dirigida 3-dic; F_regreso v2)
# «Al vencerlo cae una carta sin enviar para Varos Alexton, su antiguo compañero albañil al que hicieron arquitecto de la
# ciudad para que no lo siguiera. Y cuando le llevas su cabeza a Gryan…» [CLIP torre] «Por eso Poniente está así. No la
# arrasó un dragón ni la Plaga. La arruinó una factura sin pagar.»
# La ventana del flujo [F(17) - .45, E(19) + 1.6] se parte en DOS tomas por el CLIP de la torre [W(18, "Gryan"), E(18) + .2]
# (debajo no se renderiza nada) + la pasada de papel del REGRESO (U17) para destapa():
#   F_carta         [F(17) - .45, W(18, "Gryan") + .26]  PAPEL «region» (U15) + Poniente en losa con su mapa M (U14); Elwynn
#                   sube en «Varos» (2 losas). Sin 3D grande.
#   F_regreso       [E(18) - .05, E(19) + 1.6]           sale del clip a un DIORAMA de todo Poniente (modo 1, §3.3) con la torre
#                   y los árboles reales en su sitio; REGRESO al papel (el diorama baja en «No») y ★ la factura.
#                   v2: sin mundo real (colina.glb no existe y se veía < 1 s). 3D grande ≈ 2,6 s visibles (U1: 2-14 s).
#   F_regreso_papel [E(18) - .05, FR_PAPEL_FIN]          lo mismo con el diorama PLANO (relieve 0 = el mapa M de la zona, igual
#                   que la cara de la losa): misma cámara (`y` EXPLÍCITA en todas las claves) y mismo desenfoque. El montaje
#                   mezcla destapa(F_regreso, F_regreso_papel, ancla «disuelve», k), k 0 → 1 entre el 20 y el 80 % de
#                   [FR_DIS0, FR_DIS0 + FR_DIS_DUR]: el relieve se aplana empezando por el NORESTE (borde lejano y arriba del
#                   cuadro, como el regreso de la referencia), el lado contrario a la cámara, que llega desde el SO.
# Frase por frase (s globales, los manda W()):
#  F(17)-.45   vuelta del clip de VanCleef: papel cerca e inclinado sobre la entrada de las Minas; Poniente sube con glow y
#              brotan escalonadas (U17, una cada .1 s) las minis REALES de alrededor (barril de pólvora, carreta, vaca muerta,
#              espantapájaros, molino) y la torre de la Colina sobre su ícono del mapa (U16).
#  «cae»       un sobre lacrado cae como hoja sobre la entrada (capa nueva carta_cae_f) y toca el mapa en «carta» con polvo;
#              la 2D pone la carta del objeto «Una carta sin enviar» (ancla carta).
#  «sin enviar» ★ la ruta que la carta NUNCA hizo: guiones de pergamino salen de la entrada por el camino real hacia Ventormenta
#              (rodean el final de «CENTINELA» sin pisarlo) y MUEREN en el borde NE de Poniente: un soplo y la ruta queda
#              en fantasma. La cámara sube y se va al norte en «Varos»: Elwynn sube con su losa y Ventormenta entra en cuadro.
#  «Varos Alexton» tarjeta-foto 2D de Baros con su cara y línea a Ventormenta (ancla baros) · «arquitecto» placa verde 2D.
#  «para que no lo siguiera» ★ (2.ª mitad) la ruta AZUL de Baros sale de la ciudad hacia la puerta y se para EN la puerta:
#              las dos rutas se quedan a medias, con el hueco entre ellas (los dos amigos ya no se encuentran).
#  «llevas»    la cámara baja a la Colina y sobre la torre salta el «?» dorado del juego (misión lista para entregar: el «!» de
#              B_granjas cambia de estado en su sitio, principio 6). «Gryan» → CLIP de la torre.
#  E(18)-.05   (bajo el clip) DIORAMA de Poniente arriba (relieve 1, pintura del mapa M; montaña SOLO en los cerros dibujados);
#              cámara rasante (incl 32) desde el SO junto a la torre (mini guardtower_set1 en su ícono) y los dos árboles reales.
#  E(18)+.2    sale el clip a la MISMA torre (y su árbol de otoño a la izquierda, westfalltree03): REGRESO (regreso(): sube y
#              retrocede frenando; el árbol real westfalltree01 entra por abajo y se aleja = «pasa un árbol»; órbita de 28°
#              hacia el sur, giro -44 → -16, incl 32 → 40).
#  «Poniente»  empuje lentísimo sobre el diorama entero (dist 30 → 28, la órbita se apaga en -13) · la 2D devuelve el rótulo
#              «PÁRAMOS DE PONIENTE» entrando con su primera palabra.
#  «está así»  ★ (gemela) inventario de la ruina: brotan escalonadas, en su sitio real y SOBRE el relieve, ruinas de granja,
#              vacas muertas y las lápidas del cementerio de Arroyo, cada una con un soplo de tierra.
#  «No»        vuelta rápida (§3.3 fase 5): el relieve baja en 0,7 s y los dos árboles se encogen mientras la cámara sube a
#              incl 66 y deshace el giro; la destapa aplana desde el NE. En «arrasó» la zona, ya plana, sube en losa con glow
#              (U14): mismo mapa M, sin salto.
#  «dragón» / «Plaga» íconos 2D de dato que se tachan (principio 7); la cámara sube hasta tener Ventormenta y Poniente en cuadro.
#  «arruinó»   ★ cae un rollo de papel en Ventormenta y RUEDA hasta Poniente desenrollando una FACTURA larguísima de la
#              Hermandad de los Albañiles (capa nueva factura_rollo_f; se lee desde el sur, sin cifras inventadas).
#  «sin pagar» se escribe A MANO «SIN PAGAR» en rojo sobre la factura, ya dentro de Poniente; la cámara se acerca al sello.
#  E(19)+.3    la factura, las minis y la losa se van; la cámara se retira: papel ORIGINAL limpio y opaco (U4).
import sys as _sys
_sys.path.insert(0, os.path.join(V, "..", "..", "nucleo", "atlas3d"))
from viaje import regreso as _regreso_f, escalonar as _escalonar_f


def ZR(x, y):
    """coordenada de zona de Poniente (Wowhead 0-100) → u,v del papel «region»."""
    return UV("region", ZC(x, y))


POL_PON_R = _recorta01(POLZ("region", "poniente"))      # = el contorno de la losa de ZONA("region", "poniente")
FC0, FC1 = F(17) - .45, W(18, "Gryan") + .26
FR0, FR1 = E(18) - .05, E(19) + 1.6
tCae, tCar, tSin, tEnv = W(17, "cae"), W(17, "carta"), W(17, "sin"), W(17, "enviar")
tVar, tAle, tAlb, tArq = W(17, "Varos"), W(17, "Alexton"), W(17, "albañil"), W(17, "arquitecto")
tCiu, tPar2, tSig = W(17, "ciudad"), W(17, "para", 1), W(17, "siguiera")
tLle, tCab = W(18, "llevas"), W(18, "cabeza")
tPor, tPon, tEst = W(19, "Por"), W(19, "Poniente"), W(19, "está")
tDra, tPla = W(19, "dragón"), W(19, "plaga")
tArr, tFac, tSinP = W(19, "arruinó"), W(19, "factura"), W(19, "sin")
tReg0 = E(18) + .2                                        # sale el clip de la torre: arranca el REGRESO

# puntos REALES (atlas/_utileria_real.json; giro = RotationY del CSV de wow.export, como B_granjas)
FR_TORRE = ZR(56.89, 47.18)                               # guardtower_set1: la torre de la Colina (sobre su ícono del mapa)
FC_ENTRADA = UV("region", "entrada")                      # Ladronera Defias = entrada a las Minas de la Muerte (42.5, 71.7)
FC_VENT = UV("region", "ventormenta")
# la ruta que la carta NUNCA hizo: el camino real de la entrada al borde NE de Poniente (medido sobre region_losas.jpg;
# hoja atlas/_dirigir/F_regreso/plan_640.jpg); entre v .645 y .69 se abre al ESTE para no pisar «CENTINELA» (z_colina_este.jpg)
FC_RUTA_CARTA = [[.4226, .7992], [.4255, .785], [.4282, .770], [.4363, .7556], [.4504, .7475], [.4715, .745],
                 [.4926, .7463], [.5014, .7388], [.5025, .715], [.5040, .695], [.5090, .6865], [.5130, .676],
                 [.5130, .660], [.5095, .646], [.5067, .6275], [.5039, .6088], [.5032, .5838], [.5039, .5525],
                 [.5032, .5213], [.5039, .4963], [.5050, .4870]]
# Baros: de la ciudad a la puerta que da a Elwynn (camino real) y ahí se para
FC_RUTA_BAROS = [[.530, .150], [.545, .180], [.562, .210], [.576, .237], [.5871, .260]]

for _nm, _p in (("torre", FR_TORRE), ("entrada", FC_ENTRADA), ("fin de la ruta", FC_RUTA_CARTA[-1]),
                ("rodeo E", FC_RUTA_CARTA[11]), ("rodeo E+borde", [FC_RUTA_CARTA[11][0] + .0045, FC_RUTA_CARTA[11][1]])):
    if not _dentro(POL_PON_R, *_p):
        print(f"  AVISO F_regreso: {_nm} {_p} fuera de la losa de Poniente")


def mR(nombre, xy, t0, alto, giro, entra="crece", **kw):
    """mini de wow.export en su coordenada REAL de zona (papel «region»)."""
    return mini(nombre, ZR(*xy), t0, alto=alto, giro=giro, entra=entra, **kw)


def LR(t):
    """segundo GLOBAL → LOCAL de F_regreso, para las claves que toma() no convierte (`rueda`, `sello.t`)."""
    return round(t - FR0, 3)


# ----------------------------------------------------------------------------------------------------------- F_carta
def _capas_f_carta():
    c = [PAPEL("region")]
    c += ZONA("region", "poniente", [(FC0 + .05, None)],
              puntos=(FC_ENTRADA, FR_TORRE, FC_RUTA_CARTA[-1], ZR(49.9, 68.69), ZR(46.82, 66.88)))
    c += ZONA("region", "elwynn", [(tVar, tSig + .94)], puntos=tuple(FC_RUTA_BAROS))
    minis = [mR("deadminepowderkeg", (43.14, 71.48), 0, .25, 239.5),
             mR("westfallwagon01", (42.75, 70.46), 0, .4, 158.5),
             mR("deadcow", (42.08, 70.74), 0, .3, 9.5),
             mR("westfallscarecrow", (46.82, 66.88), 0, .45, 157.0),
             mR("westfallwindmill", (49.9, 68.69), 0, .7, 188.0, entra="sube"),
             mR("guardtower_set1", (56.89, 47.18), 0, 1.5, 291.5, entra="sube", hunde=.15)]
    c += _escalonar_f(minis, FC0 + .3, paso=.1)              # U17: una cada 0,1 s
    c.append(dict(tipo="carta_cae_f", u=FC_ENTRADA[0], v=FC_ENTRADA[1], t0=tCae - .05, dur=round(tCar - tCae + .05, 3),
                  alto=5.5, tam=1.25, giro=-25, para="Baros Alexston", sub="Ventormenta", t1=tSig + .9,
                  op=[[tSig + .4, 1], [tSig + .9, 0]], ancla="carta"))
    c.append(polvo(tCar, .7, u=FC_ENTRADA[0], v=FC_ENTRADA[1], radio=.006, n=26, trozos=0, tam=.6, vel=.5, sube=.4, semilla=17))
    # ★ dos rutas que se quedan a medias
    c.append(dict(tipo="ruta", ruta=FC_RUTA_CARTA, t0=tSin, dur=round(tAlb + .05 - tSin, 3), color="#f3e6c4", borde="#4a3418",
                  ancho=.5, guion=.75, hueco=.5, puntaColor="rgba(255,244,214,1)", puntaColor2="rgba(255,214,140,0)",
                  op=[[tAlb + .1, 1], [tAlb + .6, .35], [tLle - .3, .35], [tLle, 0]], estrella=True))
    c.append(dict(tipo="nova", u=FC_RUTA_CARTA[-1][0], v=FC_RUTA_CARTA[-1][1], radio=1.6, t0=tAlb + .05, t1=tAlb + 1.1,
                  color="#f0d9a0", dy=.15))
    c.append(dict(tipo="ruta", ruta=FC_RUTA_BAROS, t0=tPar2, dur=round(tSig + .35 - tPar2, 3), color="#6f9bff", borde="#10224a",
                  ancho=.5, guion=.75, hueco=.5, puntaColor="rgba(190,214,255,1)", puntaColor2="rgba(110,150,255,0)",
                  op=[[tSig + .8, 1], [tSig + 1.25, 0]], estrella=True))
    c.append(dict(tipo="nova", u=FC_RUTA_BAROS[-1][0], v=FC_RUTA_BAROS[-1][1], radio=1.4, t0=tSig + .35, t1=tSig + 1.4,
                  color="#8fb0ff", dy=.15))
    # interfaz del juego (al final: escribe profundidad y queda nítida): misión lista para entregar sobre la torre
    c.append(dict(tipo="aviso_mision", u=FR_TORRE[0], v=FR_TORRE[1], dy=1.8, alto=.75, glifo="?", t0=tLle, t1=FC1,
                  ancla="gryan"))
    return c


FC_CAM = [dict(t=FC0, u=.434, v=.772, dist=14.5, incl=57, giro=-10),          # la entrada y Arroyo: brotan las minis
          dict(t=tCar + .04, u=.428, v=.787, dist=12, incl=55, giro=-8),      # «carta»: el sobre toca el mapa
          dict(t=tEnv, u=.430, v=.782, dist=12.6, incl=55.5, giro=-7),        # «sin enviar»: arranca la ruta (casi quieta)
          dict(t=tVar + .58, u=.505, v=.50, dist=52, incl=50, giro=-17),      # «Varos Alexton»: sube; Ventormenta entra
          dict(t=tCiu, u=.522, v=.455, dist=48, incl=51, giro=-12),           # deriva lenta (tarjeta y placa 2D)
          #                                     (4-dic: incl 50 y girada; C usa el «region» recto, incl 57-61 y giro ≈ 0)
          dict(t=tSig, u=.552, v=.31, dist=34, incl=60, giro=-4),             # «no lo siguiera»: la puerta de la ciudad
          dict(t=tLle + .1, u=.494, v=.655, dist=17, incl=55, giro=-14),      # «llevas»: baja a la torre de Gryan
          dict(t=FC1, u=.497, v=.648, dist=15.5, incl=54, giro=-15)]

toma("F_carta", FC0, FC1, _capas_f_carta(), FC_CAM,
     estrella="«sin enviar» / «para que no lo siguiera» → dos rutas punteadas que se quedan a medias: la de la carta muere en "
              "el borde de Poniente y la de Baros en la puerta de Ventormenta, con el hueco entre las dos → principio 2",
     desenfoque=[[FC0, 9], [tEnv, 8.5], [tVar + .58, 7], [tSig, 7.5], [FC1, 8.5]],
     anclas=dict(baros=[FC_VENT[0], FC_VENT[1], 1.4]))


# ----------------------------------------------------------------------------------------------------------- F_regreso
# v2 (3-dic, notas del crítico): SIN mundo real. colina.glb no existe (solo wx/mundo/arroyo.glb) y el mundo se veía
# 0,65-0,9 s (U1 pide tramos de 2-14 s). El regreso sale de un DIORAMA de todo Poniente (modo 1, §3.3): «Por eso Poniente
# está así» habla de la zona EN GENERAL (árbol de decisión n.º 4), y en el video no hay otro diorama (D_viaje y E1 usan el
# mundo real de Arroyo): la demo enseña así los DOS modos. 3D grande ≈ 2,6 s visibles (relieve > .5 de E(18)+.2 a ≈ 157,15).
tNo = W(19, "No")                                         # «No la arrasó un dragón…»: el diorama baja rápido (vuelta, §3.3 fase 5)
tLosa = W(19, "arrasó") + .04                             # la zona, ya plana, sube en losa con glow (U14) y se queda para la factura
FR_REG_DUR = 1.2
FR_REG_FIN = round(tReg0 + FR_REG_DUR, 3)                 # 155,75
FR_EMPUJE = round(tNo - .05, 3)                           # 156,80: fin del empuje lentísimo = el relieve empieza a bajar
FR_BAJA = round(tNo + .65, 3)                             # 157,50: relieve 0 (0,7 s; con suave() se nota ≈ 1 s)
FR_ARRIBA = round(tNo + .9, 3)                            # 157,75: la cámara ya está arriba (incl 66) = clave n-1 de la gemela
FR_PAPEL_FIN = round(tLosa + .8, 3)                       # 158,35: la losa termina de subir; última clave de la gemela
FR_DIS0, FR_DIS_DUR = round(tNo - .2, 3), 1.2             # destapa: k 0 → 1 entre 156,89 y 157,61 (≤ FR_ARRIBA)
FR_CAJA = [.3334, .4373, .5805, .9669]                    # contorno de Poniente en «region» ± .01 (= caja de diorama_colinas.py)
FR_DIO = R + "/atlas/diorama/poniente"  # _alt/_pin/_agua/_mont: diorama_colinas.py (montaña = SOLO los
#                                                           cerros dibujados: Daga, Jango, Colina del Centinela, Costa de Oro)
FR_TEX = R + "/atlas/papel/region_losas.jpg"               # la MISMA imagen que la cara de la losa: diorama plano = losa = mapa M
FR_DISUELVE = [.565, .47, 0]                              # NE de Poniente (arriba a la derecha del cuadro): el papel nace por el
#                                                           borde lejano y la parte de arriba, como en la referencia del regreso
FR_RUINAS = [("westfallruins01", (41.03, 47.94), .9, 359.0), ("westfallruins01", (33.96, 74.97), .9, 61.0),
             ("deadcow", (48.59, 40.89), .55, 249.1), ("deadcow", (46.28, 57.59), .55, 346.5),
             ("tombstone01", (40.07, 67.25), .45, 265.5), ("tombstone03", (40.19, 66.99), .45, 248.0),
             ("deadcow", (52.09, 21.89), .55, 139.0)]           # la del norte, la última: entra cuando la cámara ya sube
FR_FIN_OP = [[E(19) + .34, 1], [E(19) + .9, 0]]            # las minis se van mientras baja la losa
# árboles REALES junto a la torre (CSV de wow.export, casillas 29_50/29_51; v2/arboles_cerca.py): el regreso pasa junto a
# westfalltree01, que entra por abajo y se aleja (westfalltree03 es el árbol de otoño que el clip deja a la izquierda de
# la torre: v2/clip_torre_fin.jpg). Los dos son del DIORAMA: se encogen con el relieve (§3.3 fase 5) y no llegan al papel
# (el 01 está entre «COLINA» y «DEL CENTINELA» del mapa M: v2/torre_arboles_640.jpg)
FR_ARBOLES = [("westfalltree03", (55.89, 46.72), .75, 205.1), ("westfalltree01", (53.58, 50.85), .7, 89.3)]
FR_ARB_SALE = dict(zoom=[[round(tNo + .1, 3), 1], [round(tNo + .4, 3), .02]], t1=round(tNo + .4, 3))


def _capas_f_regreso(pasada):
    """«dio» = F_regreso (diorama que baja + ★ factura) · «papel» = F_regreso_papel: lo mismo con relieve 0 (el mapa M de la
    zona, plano, idéntico al diorama cuando baja: en k = 1 no hay salto), solo hasta FR_PAPEL_FIN, sin claves después."""
    papel = pasada == "papel"
    c = [PAPEL("region")]
    dio = dict(tipo="diorama", caja=FR_CAJA, poligono=POL_PON_R, textura=FR_TEX, altura=FR_DIO + "_alt.png",
               pintura=FR_DIO + "_pin.png", alto=3.6, zocalo=.55, estratos=2.6, sueloSuave=True)
    if papel:
        dio.update(relieve=0, pinturaK=0)
    else:
        dio.update(relieve=[[FR0, 1], [FR_EMPUJE, 1], [FR_BAJA, 0]],
                   pinturaK=[[FR0, 1], [FR_EMPUJE + .1, 1], [FR_BAJA - .05, 0]],
                   op=[[tLosa + .85, 1], [tLosa + .9, 0]])          # se esconde debajo de la losa ya subida (no se ve)
    c.append(dio)                                                    # orden: diorama/losa → modelos → rutas → tarjetas
    puntos = [ZR(56.89, 47.18)] + [ZR(*xy) for _, xy, _, _ in FR_RUINAS + FR_ARBOLES]
    c += ZONA("region", "poniente", [(tLosa, None if papel else E(19) + .34)], puntos=tuple(puntos))
    fin = {} if papel else dict(op=FR_FIN_OP)
    c.append(mR("guardtower_set1", (56.89, 47.18), FR0, 1.5, 291.5, entra="fija", hunde=.15, **fin))
    c += [mR(m, xy, FR0, a, g, entra="fija", **FR_ARB_SALE) for m, xy, a, g in FR_ARBOLES]   # iguales en las dos pasadas
    # «está así»: el inventario de la ruina (★ de la gemela, solo en texto: son 7 minis que comparten las dos pasadas, ninguna
    # es «la» pieza ★ y marcar una sola la daría por repetida)
    c += _escalonar_f([mR(m, xy, 0, a, g, **fin) for m, xy, a, g in FR_RUINAS], tEst, paso=.1)
    for i, (_, xy, _, _) in enumerate(FR_RUINAS):                   # un soplo de tierra en cada una (sobre el diorama)
        u, v = ZR(*xy)
        c.append(polvo(round(tEst + .1 * i, 3), .5, u=u, v=v, radio=.004, n=14, trozos=0, tam=.5, vel=.4, sube=.35,
                       semilla=40 + i))
    if papel:
        return c
    # ★ la factura: cae en Ventormenta, rueda hasta Poniente y se escribe «SIN PAGAR» (igual que la v1)
    # 4-dic (crítico, U7): ya no hace el trazo Ventormenta → Poniente del éxodo de C: rueda DENTRO de Poniente, de los
    # campos quemados del norte (zona 51, 24) a Arroyo de la Luna (44, 62), con cámara baja y girada
    FR_FAC_DE, FR_FAC_A = ZR(51, 24), ZR(44, 62)
    c.append(dict(tipo="factura_rollo_f", de=FR_FAC_DE, a=FR_FAC_A, t0=tArr, rueda=LR(tArr + .3), dur=.95, ancho=4.2,
                  radio=.62, titulo="FACTURA", emisor="Hermandad de los Albañiles", para="Para: los nobles de Ventormenta",
                  concepto="Reconstrucción de Ventormenta", subconcepto="piedra por piedra",
                  renglones=["Piedra", "Mortero", "Andamios", "Herramientas", "Jornales", "Horas extra"], pie="Pagado:",
                  sello=dict(t=LR(tSinP), texto="SIN PAGAR", color=ROJO_DEFIAS, dur=.55),
                  op=[[E(19) + .34, 1], [E(19) + .8, 0]], t1=E(19) + .84, ancla="factura", estrella=True))
    c.append(polvo(tArr + .3, .8, u=FR_FAC_DE[0], v=FR_FAC_DE[1], radio=.012, n=34, trozos=0, tam=1.0, vel=.8, sube=.6,
                   semilla=29))
    return c


def _cam_f_regreso(fin):
    """misma cámara para las dos pasadas, con `y` EXPLÍCITA en todas las claves (sin ella la cámara mira a sueloSuave, que
    cambia con el relieve). La gemela corta en FR_PAPEL_FIN, que es una clave de la principal; la destapa acaba antes de
    FR_ARRIBA (clave n-1 de la gemela), así que las dos curvas son idénticas mientras se mezclan."""
    tw = ZR(56.89, 47.18)
    reg = _regreso_f(tReg0, destino=(.462, .735), desde=(tw[0] - .0058, tw[1] - .0099), dist0=4.4, dist1=30, incl0=32,
                     incl1=40, giro0=-44, giro1=-16, dur=FR_REG_DUR, pasos=8)     # sube y retrocede pasando el árbol 01
    n = len(reg) - 1
    for i, k in enumerate(reg):
        k["y"] = round(1.2 - .3 * (1 - (1 - i / n) ** 2), 3)                     # suelo junto a la torre (≈ .57) + media torre → zona
    k0 = dict(reg[0]); k0["t"] = FR0
    cam = [k0] + reg + [
        dict(t=FR_EMPUJE, u=.462, v=.735, dist=28, incl=41, giro=-13, y=.9),       # «Poniente está así»: empuje lentísimo
        dict(t=round(tNo + .35, 3), u=.465, v=.70, dist=31, incl=51, giro=-9, y=.8),  # «No»: vuelta rápida hacia arriba
        dict(t=FR_ARRIBA, u=.47, v=.66, dist=36, incl=66, giro=-5, y=1.2),         # arriba: zona plana entera
        dict(t=FR_PAPEL_FIN, u=.48, v=.60, dist=40, incl=63, giro=-4, y=2.0),      # la losa ya subió
        dict(t=tPla + .8, u=.455, v=.62, dist=36, incl=52, giro=-14, y=2.0),       # «ni la Plaga»: Poniente entera, girada
        dict(t=tSinP - .02, u=.452, v=.64, dist=33, incl=48, giro=-20, y=2.0),     # la factura rueda de norte a sur
        dict(t=tSinP + .68, u=.437, v=.715, dist=21, incl=50, giro=-18, y=2.0),    # «sin pagar»: se acerca al sello
        dict(t=E(19) + .34, u=.438, v=.71, dist=22, incl=52, giro=-16, y=2.0),
        dict(t=FR1, u=.46, v=.60, dist=46, incl=60, giro=-6, y=.6)]                # se retira: papel limpio
    return [k for k in cam if k["t"] <= fin + 1e-6]


FR_DESENFOQUE = [[FR0, 10], [FR_REG_FIN, 9], [FR_EMPUJE, 9], [FR_ARRIBA, 6], [FR_PAPEL_FIN, 6.2], [FR1, 7]]
FR_ANCLAS = dict(disuelve=FR_DISUELVE, poniente=[.4617, .7282, 2.6], dragon=[.43, .585, 2.8], plaga=[.485, .62, 2.8])
toma("F_regreso", FR0, FR1, _capas_f_regreso("dio"), _cam_f_regreso(FR1),
     estrella="«factura sin pagar» → un rollo cae en los campos quemados del norte y rueda por Poniente hasta Arroyo de la "
              "Luna desenrollando una factura larguísima "
              "de la Hermandad de los Albañiles y encima se escribe a mano SIN PAGAR en rojo → principio 3",
     desenfoque=[list(k) for k in FR_DESENFOQUE], sol=[-40, 55, 28], anclas=FR_ANCLAS)
toma("F_regreso_papel", FR0, FR_PAPEL_FIN, _capas_f_regreso("papel"), _cam_f_regreso(FR_PAPEL_FIN),
     estrella="«está así» → el inventario de la ruina brota en su sitio real, una pieza cada 0,1 s (ruinas de granja, vacas "
              "muertas, las lápidas de Arroyo) sobre el diorama de Poniente → principio 6",
     desenfoque=[list(k) for k in FR_DESENFOQUE if k[0] <= FR_PAPEL_FIN + 1e-6], sol=[-40, 55, 28],
     anclas=dict(disuelve=FR_DISUELVE))


EVENTOS2D = {
 "_tiempos": "global",
 "B_granjas": [
  [
   16.38,
   "rótulo 2D GRANJA DE MOLSEN (ancla molsen)"
  ],
  [
   18.9,
   "CLIP gólems de la cosecha"
  ],
  [
   23.1,
   "rótulo 2D PLANTACIÓN DE CEJADE (ancla cejade)"
  ],
  [
   25.72,
   "icono 2D del reloj de bolsillo (ancla reloj)"
  ],
  [
   27.36,
   "dato 2D regalo de bodas del padre de Verna"
  ],
  [
   30.52,
   "placa 2D Los Saldean (ancla saldean)"
  ],
  [
   37.84,
   "medallón 2D con la cara de Gryan (ancla gryan)"
  ],
  [
   43.54,
   "CLIP granja en ruinas"
  ],
  [
   49.84,
   "moneda 2D demasiado caro (ancla caro)"
  ],
  [
   50.040000000000006,
   "rótulo 2D VENTORMENTA (ancla ventormenta)"
  ]
 ],
 "C_albaniles": [
  [
   55.5,
   "píldora LA PRIMERA GUERRA"
  ],
  [
   58.69,
   "píldora AÑOS DESPUÉS"
  ],
  [
   63.0,
   "tarjeta con VIDEO VanCleef"
  ],
  [
   66.7,
   "cintilla FUENTE misión Bazil Thredd"
  ],
  [
   67.3,
   "placa de veredicto «no les pagaron»"
  ],
  [
   72.25,
   "tarjeta-foto Tiffin con su cara"
  ],
  [
   80.92,
   "clip Defias"
  ],
  [
   84.52,
   "vuelta del clip: mapa de HOY + píldora HOY"
  ],
  [
   88.3,
   "ícono de dato oro x2"
  ],
  [
   90.16,
   "placa roja Minero Zarparrío"
  ]
 ],
 "D_viaje": [
  [
   94.88,
   "rótulo ARROYO DE LA LUNA"
  ],
  [
   97.15,
   "ícono MINAS DE LA MUERTE"
  ]
 ],
 "D_viaje_papel": [
  [
   94.88,
   "rótulo ARROYO DE LA LUNA"
  ],
  [
   97.15,
   "ícono MINAS DE LA MUERTE"
  ]
 ],
 "E2_cala": [
  [
   119.21,
   "CLIP del barco encima (07_cala_acorazado_barco)"
  ],
  [
   125.59,
   "placa verde de nombre del barco VACÍA («· · ·»)"
  ],
  [
   126.2,
   "veredicto «sin nombre en el juego»"
  ],
  [
   127.75,
   "rótulo PUERTA AL MAR · esquema: el mapa no la dibuja"
  ]
 ],
 "F_carta": [
  [
   139.91,
   "carta del objeto «Una carta sin enviar»"
  ],
  [
   141.07,
   "tarjeta-foto Baros Alexston con su cara y línea a Ventormenta"
  ],
  [
   144.71,
   "placa verde Baros Alexston <Arquitecto de la ciudad>"
  ]
 ],
 "F_regreso": [
  [
   155.53,
   "rótulo PÁRAMOS DE PONIENTE (entra con su primera palabra)"
  ],
  [
   158.01,
   "ícono de dato dragón"
  ],
  [
   158.39999999999998,
   "tachón sobre el dragón"
  ],
  [
   158.91,
   "ícono de dato Plaga"
  ],
  [
   159.29999999999998,
   "tachón sobre la Plaga"
  ]
 ],
 "E1_minas": [
  [
   99.25,
   "píldora ANTES DE LA PRIMERA GUERRA"
  ],
  [
   99.4,
   "cintilla FUENTE · Guía de mazmorras: Minas de la Muerte"
  ],
  [
   99.84,
   "rótulo MINAS DE LA MUERTE (ancla mina)"
  ],
  [
   101.83,
   "píldora HOY · LOS DEFIAS"
  ],
  [
   104.3,
   "tarjeta-foto GOBLINS AL SERVICIO DE LOS DEFIAS (ancla goblins)"
  ],
  [
   105.0,
   "tarjeta con VIDEO 06b: máquina goblin"
  ],
  [
   106.85,
   "rótulo AL FONDO · la puerta de la Cala (ancla puerta)"
  ]
 ]
}


# ======================================================================= lista de tomas + eventos 2D (para chequeo.py)
json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
json.dump(EVENTOS2D, open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("tomas:", ", ".join(f"{k} [{a:.2f}, {b:.2f}]" for k, (a, b) in LISTA.items()))
