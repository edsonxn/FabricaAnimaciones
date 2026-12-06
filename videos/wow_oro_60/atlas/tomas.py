# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D para «ORO al 60 en WoW Forever: 15 FARMEOS para tu ÉPICA» (5-dic-2026).
Escritas en SEGUNDOS GLOBALES del video, ancladas a las PALABRAS de la voz (timeline.json); `toma()` las pasa a tiempo local.
  python atlas/tomas.py                → atlas/tomas/*.json + atlas/tomas/_lista.json (ventanas globales)
  python nucleo/atlas3d/render.py videos/wow_oro_60/atlas/tomas/sil_1.json videos/wow_oro_60/atlas/render/sil_1.mp4
Papel y losa: atlas/papel/armar_sur.py (pintura Forever del continente + mapa M de Silithus registrado en el lienzo).
Tomas: sil_1 (85.00 → 167.50, Silithus: campamentos del Crepúsculo). Helpers copiados de videos/wow_bandas_9dic/atlas/tomas.py.
"""
import json
import math
import os
import re
import unicodedata

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/wow_oro_60"
WX = "/videos/_kit_atlas3d/wx"
CANDELABRO = WX + "/utileria/generalcandelabra01.glb"
W_, H_ = 1920, 1080

TL = json.load(open(os.path.join(V, "timeline.json"), encoding="utf-8"))
FR = {f["key"]: f for e in TL["escenas"] for f in e["frases"]}
RECTS = json.load(open(os.path.join(V, "mapas", "_rects.json"), encoding="utf-8"))
RZM = json.load(open(os.path.join(AQUI, "papel", "rects_zona_m.json"), encoding="utf-8"))


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def F(k):
    return FR[k]["t0"]


def E(k):
    return FR[k]["t1"]


def W(k, pal, n=0):
    """inicio de la n-ésima palabra de la frase k que empieza por `pal` (sin acentos)."""
    p = _n(pal)
    hits = [w["s"] for w in FR[k]["words"] if _n(w["w"]).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"{k}: no está «{pal}» ({FR[k]['texto'][:60]}…)")
    return hits[n]


ZONAS_LZ = json.load(open(os.path.join(AQUI, "papel", "zonas.json"), encoding="utf-8"))
if os.path.exists(os.path.join(AQUI, "papel", "zonas_m.json")):          # U14: contorno recortado a su mapa M
    ZONAS_LZ.update(json.load(open(os.path.join(AQUI, "papel", "zonas_m.json"), encoding="utf-8")))


def PAPEL(nombre, **kw):
    """fondo = MAPA M DEL CONTINENTE tal cual, plano, con la orla de verdad (orla MEDIDA de la textura, chequeo 12)."""
    fo, fb = (os.path.join(AQUI, "papel", f"{nombre}_{s}.jpg") for s in ("base_orla", "base"))
    c = dict(tipo="mapa", textura=f"{R}/atlas/papel/{nombre}_base_orla.jpg", orlaReal=True, segs=64, relieve=0,
             falda="#0d0b08", gris=.28)
    c["orla"] = round((Image.open(fo).size[0] / Image.open(fb).size[0] - 1) / 2, 4)
    c.update(kw)
    return c


def POLZ(mapa, zona):
    (x0, y0), (x1, y1) = RECTS[mapa]["rect"]
    return [[round((x - x0) / (x1 - x0), 4), round((y - y0) / (y1 - y0), 4)] for x, y in ZONAS_LZ[zona]["lienzo"]]


def _dentro(pol, u, v):
    d = False
    for i in range(len(pol)):
        (ua, va), (ub, vb) = pol[i], pol[i - 1]
        if (va > v) != (vb > v) and u < (ub - ua) * (v - va) / (vb - va) + ua:
            d = not d
    return d


def adentro(pol, p, paso=.15):
    """si el punto cae fuera del contorno, lo acerca al centro hasta que cae dentro (y avisa)."""
    cu, cv = sum(a for a, _ in pol) / len(pol), sum(b for _, b in pol) / len(pol)
    q = list(p)
    for i in range(10):
        if _dentro(pol, *q):
            if i:
                print(f"  ajuste: {p} → {[round(q[0], 4), round(q[1], 4)]} (dentro de la losa)")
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


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=t0, dur=dur, **kw)


def ZONA(mapa, zona, tramos, elev=1.6, grosor=1.0, puntos=()):
    """losa de la zona con el MAPA M de la zona (papel/<mapa>_losas.jpg): sube en cada (t_sube, t_baja)."""
    pol = _recorta01(POLZ(mapa, zona))
    for p in puntos:
        if not _dentro(pol, *p):
            print(f"  AVISO: {p} no cae dentro de la losa {zona} ({mapa})")
    E_, S_, O_ = [], [], []
    for a, b in tramos:
        E_ += [[a, 0], [a + .8, elev]]; S_ += [[a - .1, 0], [a + .35, 1]]; O_ += [[a - .1, 0], [a, 1]]
        if b is not None:
            E_ += [[b, elev], [b + .7, 0]]; S_ += [[b + .5, 1], [b + 1.1, 0]]; O_ += [[b + 1.0, 1], [b + 1.2, 0]]
    c = dict(tipo="losa", poligono=pol, textura=f"{R}/atlas/papel/{mapa}_losas.jpg", tinteK=.03, grosor=grosor,
             elev=E_, sale=S_, op=O_)
    out = [c]
    for a, _ in tramos:
        out.append(polvo(a, .9, poligono=pol, n=60, trozos=20, tam=2.0 * grosor, vel=1.8 * grosor, sube=1.5 * grosor,
                         semilla=int(a * 7) % 97))
    return out, pol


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


def flecha(de, a, t0, color, dur=1.3, ancho=1.2, arco=3.0, curva=0.0, **kw):
    return dict(tipo="flecha", de=de, a=a, t0=t0, dur=dur, color=color, ancho=ancho, arco=arco, curva=curva, **kw)


def icono_grande(nombre, lado=256):
    """ícono del juego (nucleo/datos/iconos_wow, bajado de zamimg por mg_wow.icono) ampliado para una lámina 3D."""
    dst = os.path.join(AQUI, "papel", f"ico_{nombre}.jpg")
    if not os.path.exists(dst):
        src = os.path.join(os.path.dirname(os.path.dirname(V)), "nucleo", "datos", "iconos_wow", nombre + ".jpg")
        Image.open(src).convert("RGB").resize((lado, lado), Image.LANCZOS).save(dst, quality=95)
    return f"{R}/atlas/papel/ico_{nombre}.jpg"


# ======================================================================= sil_1 · SILITHUS: los campamentos del Crepúsculo
# Toma de UBICAR + RUTA: papel original del sur de Kalimdor (plano, sin letras borradas) y SOLO la losa de Silithus con su
# mapa M (Fuerte Cenarion, Punta de Corzocelada, Campamento Barbabronce…). Sin 3D grande (0 %): no hace falta para ubicar.
# Dirección por frase (★ = improvisado de la voz):
#  «Silithus… extremo sur de Kalimdor» → cámara alta sobre el papel; la losa de Silithus sube con GLOW de arena
#  «al suroeste del cráter de Un'Goro» → flecha del cráter pintado (círculo al este) a Silithus; onda verde en el cráter
#  «un desierto amarillo» → bruma de arena que corre sobre la losa · «colmenas gigantes» → ★ sacos de huevos rosas brotan en
#    las dos colmenas del mapa M (oeste y sureste) · «campamentos del Crepúsculo» → se encienden 3 círculos morados con su
#    candelabro (campamentos A, B, D: glifos del mapa M, posición ESQUEMÁTICA)
#  «Se llega volando al puesto de vuelo del norte» → flecha de vuelo que baja del norte al Fuerte Cenarion
#  «vendedor y reparación» → faroles alrededor del Fuerte (anclas vendedor / reparacion para los íconos 2D)
#  «lo único amable en kilómetros» → ★ el desierto se apaga y solo el Fuerte queda con luz cálida; un anillo mide «kilómetros»
#  «los cultistas… viven en campamentos» → los círculos laten · HUECO 1 para clip real (cultistas)
#  «lo que llevan puesto… tu mejor negocio» → onda dorada en el campamento B
#  «tela rúnica, Túnica y Capucha» → ★ el botín cae en láminas junto al campamento B (íconos reales de Wowhead)
#  «se venden directo al vendedor» → línea dorada del campamento B al Fuerte; onda de oro en el vendedor
#  «La ruta… un campamento, luego el siguiente… vuelta en círculo» → la ruta se dibuja A → B → D → A rodeando la colmena
#    oeste; cada campamento se apaga al pasar; la cámara gira con el círculo · «el primero ya haya reaparecido» → A se enciende
#  HUECO 2 para clip real («sesenta muertes por hora… seis de oro») · «lo que vendes» → onda de oro en el Fuerte
#  «una estimación con arena dentro» → ★ ráfaga de arena que cruza la losa y entierra los campamentos
#  «los enemigos… pegan un veinte por ciento más fuerte» → los círculos morados se vuelven ROJOS y laten
#  «no ganaron fe» → se apaga el morado del culto · «ganaron daño» → ondas rojas en los tres campamentos; la cámara sale
#    al papel y la toma acaba en el mapa original opaco.
SR = "sur_kalimdor"
D_S = 100 * 2304 / 4096                     # fondo del papel sur_kalimdor (4096x2304) en unidades del kit
g0, g1 = 85.0, 167.5
(MX0, MY0), (MX1, MY1) = RZM["zonas"]["silithus"]["rect"]       # mapa M de Silithus en el lienzo (armar_sur.py)
(SX0, SY0), (SX1, SY1) = RECTS[SR]["rect"]


def M(fu, fv):
    """fracción del archivo mapas/silithus.jpg (1024x684) → u,v del papel sur_kalimdor."""
    x, y = MX0 + fu * (MX1 - MX0), MY0 + fv * (MY1 - MY0)
    return [round((x - SX0) / (SX1 - SX0), 4), round((y - SY0) / (SY1 - SY0), 4)]


def _l(x):
    return round(x - g0, 3)


def xyz(p, y):
    return [round((p[0] - .5) * 100, 2), y, round((p[1] - .5) * D_S, 2)]


def off(p, du, dv):
    """p desplazado du, dv UNIDADES del kit (x, z)."""
    return [round(p[0] + du / 100, 4), round(p[1] + dv / D_S, 4)]


# --- tiempos (palabras de la voz)
tSi, tKa, tSO, tUn, tFe = W("sil_1_0", "Silithus"), W("sil_1_0", "Kalimdor"), W("sil_1_0", "suroeste"), W("sil_1_0", "Un'Goro"), W("sil_1_0", "Feralas")
tDe, tCo, tCa, tCr = W("sil_1_0", "desierto"), W("sil_1_0", "colmenas"), W("sil_1_0", "campamentos"), W("sil_1_0", "Crepusculo")
tVo, tNo, tVe, tRe, tUn2, tKm = (W("sil_1_1", "volando"), W("sil_1_1", "norte"), W("sil_1_1", "vendedor"),
                                 W("sil_1_1", "reparacion"), W("sil_1_1", "unico"), W("sil_1_1", "kilometros"))
tFa, tCu, tCa2, tPu, tNe = (W("sil_1_2", "Farmeo"), W("sil_1_2", "cultistas"), W("sil_1_2", "campamentos"),
                            W("sil_1_2", "puesto"), W("sil_1_2", "negocio"))
tTe, tTu, tCp, tVen, tVd, tSu = (W("sil_1_3", "tela"), W("sil_1_3", "Tunica"), W("sil_1_3", "Capucha"), W("sil_1_3", "venden"),
                                 W("sil_1_3", "vendedor"), W("sil_1_3", "subasta"))
tRu, tC1, tSg, tVu, tCi, tPr, tRp, tRg = (W("sil_1_4", "ruta"), W("sil_1_4", "campamento"), W("sil_1_4", "siguiente"),
                                          W("sil_1_4", "vuelta"), W("sil_1_4", "circulo"), W("sil_1_4", "primero"),
                                          W("sil_1_4", "reaparecido"), W("sil_1_4", "regreses"))
t60, tVds, tEs, tAr = W("sil_1_5", "sesenta"), W("sil_1_5", "vendes"), W("sil_1_5", "estimacion"), W("sil_1_5", "arena")
tDi, tEn, tVt, tFu, tSe, tFe2, tDa = (W("sil_1_6", "diciembre"), W("sil_1_6", "enemigos"), W("sil_1_6", "veinte"),
                                      W("sil_1_6", "fuerte"), W("sil_1_6", "sectarios"), W("sil_1_6", "fe"), W("sil_1_6", "dano"))

# --- puntos
# Fuerte Cenarion = ícono dibujado del mapa M (px 517, 232 de 1024x684), que cae sobre el % de zona de
# videos/wow_ruta_forever/_coords_check.py (52.2, 39.9; vuelo A 50.6, 34.4).
FUERTE = M(517 / 1024, 232 / 684)
# Campamentos del Crepúsculo: la investigación NO da coordenadas → glifos de campamento sin nombre dibujados en el mapa M
# alrededor de la colmena oeste (ESQUEMÁTICOS; se avisa en el informe)
CAMP_A = M(265 / 1024, 226 / 684)
CAMP_B = M(402 / 1024, 302 / 684)
CAMP_D = M(191 / 1024, 575 / 684)
COL_O = M(225 / 1024, 410 / 684)            # colmena oeste (mancha rosa del mapa M)
COL_SE = M(640 / 1024, 560 / 684)           # colmena sureste
CRATER = [.765, .41]                        # el cráter pintado de Un'Goro (círculo al este del papel; papel, no losa)
losa, POL = ZONA(SR, "silithus", [(tSi - .3, None)], puntos=[FUERTE, CAMP_A, CAMP_B, CAMP_D, COL_O, COL_SE])
CAMP_A, CAMP_B, CAMP_D, COL_O, COL_SE = (adentro(POL, p) for p in (CAMP_A, CAMP_B, CAMP_D, COL_O, COL_SE))
# vuelta en círculo A → B → (sureste de la colmena) → D → (oeste de la colmena) → A
VUELTA = [CAMP_A, off(CAMP_A, 3.4, .6), CAMP_B, adentro(POL, M(360 / 1024, 450 / 684)), CAMP_D,
          adentro(POL, M(118 / 1024, 430 / 684)), off(CAMP_A, -2.2, 2.2), CAMP_A]
BOTIN = [off(CAMP_B, -2.9, -3.2), off(CAMP_B, 0, -3.6), off(CAMP_B, 2.9, -3.2)]      # al norte del campamento B

# --- GLOW de la losa (arena) y oscuridad del ★ «lo único amable»
OSC = [[tUn2 - .3, 0], [tUn2 + .6, .62], [tFa + .2, .62], [tFa + 1.2, 0]]
losa[0].update(brillo="#ffcf6a", brilloAncho=2.4, oscuro=OSC,
               brilloK=[[tSi - .3, 1], [tUn2 - .3, 1], [tUn2 + .6, .25], [tFa + .2, .25], [tFa + 1.2, 1], [tDa + .8, 1], [g1 - .6, .45]])
capas = [PAPEL(SR, oscuro=[[a, k * .8] for a, k in OSC])] + losa

# «Un'Goro»: onda verde en el cráter pintado; «al suroeste»: flecha del cráter a Silithus
capas += [dict(tipo="nova", u=CRATER[0], v=CRATER[1], radio=8.5, t0=tUn - .1, t1=tUn + 1.0, cada=2.0, color="#9be06a", intensidad=18),
          flecha([.735, .47], [.565, .60], tSO - .15, "#ffe08a", dur=1.2, ancho=1.1, arco=3.2, curva=-.12,
                 op=[[tDe - .2, 1], [tDe + .6, 0]])]
# «debajo de Feralas»: flecha corta que baja del norte del papel (Feralas queda al norte, fuera de cuadro) a Silithus
capas.append(flecha([.43, .14], [.45, .42], tFe - .15, "#e8d9a8", dur=1.0, ancho=.9, arco=2.4, op=[[tDe + .3, 1], [tDe + 1.0, 0]]))
# «un desierto amarillo»: bruma de arena que corre sobre la losa
capas.append(dict(tipo="niebla", n=26, poligono=POL, color="#e9d29a", tam=9, alto=1.2, deriva=[.006, .0015], semilla=21,
                  op=[[tDe - .3, 0], [tDe + .8, .32], [tVo - .5, .32], [tVo + .8, 0]]))
# ★ «colmenas gigantes»: nidadas rosas brotan en las dos colmenas del mapa M
for i, c in enumerate((COL_O, COL_SE)):
    pts = [off(c, 1.3 * math.cos(a), .9 * math.sin(a)) for a in (0, 1.25, 2.5, 3.75, 5.0)] + [c]
    capas += [dict(tipo="huevos", puntos=pts, tam=.75, color="#5b3348", vetas="#ff8fc4", semilla=30 + i, estrella=True,
                   op=[[tCo - .05 + i * .35, 0], [tCo + .05 + i * .35, 1], [tVo - .2, 1], [tVo + .4, 0]]),
              polvo(tCo - .05 + i * .35, .45, u=c[0], v=c[1], radio=.02, n=26, trozos=6, tam=1.0, vel=.9, sube=.7,
                    color="#e8cfa0", semilla=50 + i)]

# --- campamentos: círculo morado del culto + candelabro; se apagan al pasar la ruta y reaparecen
MORADO, ROJO, ORO = "#9a5cff", "#ff3a24", "#ffd27a"
CAMPS = [("A", CAMP_A, tCa - .1), ("B", CAMP_B, tCa + .25), ("D", CAMP_D, tCr)]
# la ruta (vuelta) se dibuja de tC1 a tRg - .1: cuándo pasa por cada campamento (proporcional al largo)
LARGO = [0.0]
for a, b in zip(VUELTA, VUELTA[1:]):
    LARGO.append(LARGO[-1] + math.hypot((b[0] - a[0]) * 100, (b[1] - a[1]) * D_S))
R0, RD = tC1 + .1, (tRg - .1) - (tC1 + .1)
PASA = {"A": R0 + .25, "B": R0 + RD * LARGO[2] / LARGO[-1], "D": R0 + RD * LARGO[4] / LARGO[-1]}
VUELVE = {"A": tRp - .1, "B": t60 + .1, "D": t60 + 3.0}           # B y D reaparecen dentro del hueco 2 (bajo el clip)
for k, p, t in CAMPS:
    capas += [dict(tipo="sello", u=p[0], v=p[1], radio=1.5, color=MORADO, t0=t, dur=.8, gira=4, semilla=11 + ord(k), estrella=False,
                   op=[[t - .05, 0], [t, 1], [PASA[k], 1], [PASA[k] + .35, 0]]),
              dict(tipo="sello", u=p[0], v=p[1], radio=1.5, color=MORADO, t0=VUELVE[k], dur=.6, gira=4, semilla=11 + ord(k),
                   op=[[VUELVE[k] - .05, 0], [VUELVE[k], 1], [tFe2 - .1, 1], [tFe2 + .5, 0]]),
              dict(tipo="modelo", gltf=CANDELABRO, u=p[0], v=p[1], alto=1.7, t0=t, entra="sube", giro=30),
              polvo(t, .5, u=p[0], v=p[1], radio=.012, n=18, trozos=0, tam=.8, vel=.6, sube=.6, semilla=70 + ord(k))]
    # «cultistas» y «campamentos» (sil_1_2): laten
    capas.append(dict(tipo="nova", u=p[0], v=p[1], radio=2.4, t0=tCu - .05, t1=tCa2 + 1.0, cada=2.8, color=MORADO, intensidad=14))
    # ajuste del 1-dic: el círculo del culto se vuelve ROJO («enemigos… pegan más fuerte») y late con el daño
    capas += [dict(tipo="sello", u=p[0], v=p[1], radio=1.9, color=ROJO, t0=tEn + "ABD".index(k) * .18, dur=.6, gira=9,
                   semilla=40 + ord(k)),
              dict(tipo="nova", u=p[0], v=p[1], radio=2.8, t0=tVt - .05, t1=tFu + .9, cada=1.6, color=ROJO, intensidad=18),
              dict(tipo="nova", u=p[0], v=p[1], radio=4.2, t0=tDa - .1, t1=g1, cada=1.4, color=ROJO, intensidad=26)]
    capas.append(dict(tipo="luz", color="#b070ff", xyz=xyz(p, 3.4), dist=9, decae=1.4,
                      intensidad=[[t - .1, 0], [t + .4, 14], [tEn - .1, 14], [tEn + .5, 0]]))
    capas.append(dict(tipo="luz", color="#ff4a2a", xyz=xyz(p, 3.4), dist=10, decae=1.4,
                      intensidad=[[tEn - .1, 0], [tEn + .5, 18], [tFu, 30], [tFu + .8, 20], [tDa - .1, 20], [tDa + .4, 36], [g1, 30]]))
# hueco 1 (bajo el clip): «campamentos» late cada uno en orden y «desierto» levanta arena
for i, (k, p, t) in enumerate(CAMPS):
    capas.append(dict(tipo="nova", u=p[0], v=p[1], radio=3.0, t0=tCa2 + i * .3, t1=tCa2 + i * .3 + 1.0, cada=2.0, color=MORADO,
                      intensidad=16))
capas.append(polvo(W("sil_1_2", "desierto") - .1, .8, area=[.34, .62, .52, .84], areaPol=POL, n=40, trozos=0, tam=1.5, vel=1.0,
                   sube=.4, color="#e6c98e", semilla=45))
# «La ruta»: arranca en A; cada campamento limpio suelta una onda dorada; «cuando regreses»: onda en A
capas.append(dict(tipo="nova", u=CAMP_A[0], v=CAMP_A[1], radio=2.6, t0=tRu - .05, t1=tRu + .9, cada=2.0, color=ORO, intensidad=16))
for k in ("B", "D"):
    p = dict((a, b) for a, b, _ in CAMPS)[k]
    capas.append(dict(tipo="nova", u=p[0], v=p[1], radio=2.2, t0=PASA[k], t1=PASA[k] + .9, cada=2.0, color=ORO, intensidad=16))
capas.append(dict(tipo="nova", u=CAMP_A[0], v=CAMP_A[1], radio=2.0, t0=tRg + .05, t1=tRg + .9, cada=2.0, color=ORO, intensidad=14))
# «sin pelearte… en la subasta»: sello de oro en el vendedor (vendido)
capas.append(dict(tipo="sello", u=FUERTE[0], v=FUERTE[1], radio=1.6, color=ORO, t0=tSu - .1, dur=.6, gira=-4, semilla=5,
                  op=[[tSu - .15, 0], [tSu - .1, 1], [tRu + 1.0, 1], [tRu + 1.6, 0]]))
# «primero ya haya reaparecido»: onda morada en A
capas.append(dict(tipo="nova", u=CAMP_A[0], v=CAMP_A[1], radio=3.0, t0=tRp - .1, t1=tRp + 1.0, cada=2.0, color=MORADO, intensidad=20))
# «sectarios»: laten morado por última vez antes de apagarse en «fe»
for k, p, t in CAMPS:
    capas.append(dict(tipo="nova", u=p[0], v=p[1], radio=2.2, t0=tSe - .05, t1=tSe + .9, cada=2.0, color=MORADO, intensidad=14))

# --- «volando al puesto de vuelo del norte»: flecha de vuelo que baja del norte al Fuerte Cenarion
capas += [flecha([FUERTE[0] - .03, .30], off(FUERTE, -.4, -1.4), tVo - .1, "#bfe4ff", dur=1.5, ancho=1.0, arco=4.5, curva=.15,
                 op=[[tVe - .3, 1], [tVe + .5, 0]]),
          dict(tipo="nova", u=FUERTE[0], v=FUERTE[1], radio=2.0, t0=tNo - .1, t1=tNo + .9, cada=2.0, color="#bfe4ff", intensidad=14),
          polvo(tNo - .05, .45, u=FUERTE[0], v=FUERTE[1], radio=.012, n=20, trozos=0, tam=.8, vel=.7, sube=.6, semilla=8)]
# «vendedor y reparación»: faroles alrededor del Fuerte
ANILLO = [off(FUERTE, 2.3 * math.cos(a), 2.3 * math.sin(a)) for a in [i * math.pi / 6 for i in range(13)]]
capas.append(dict(tipo="luces", ruta=ANILLO, paso=1.2, t0=tVe - .1, dur=1.3, tam=.9, op=[[tVe - .2, 1], [g1, 1]]))
# ★ «lo único amable en kilómetros»: el desierto se apaga (OSC) y solo el Fuerte queda con luz cálida; anillo de «kilómetros»
capas += [dict(tipo="luz", color="#ffd38a", xyz=xyz(FUERTE, 4.0), dist=16, decae=1.1, estrella=True,
               intensidad=[[tUn2 - .3, 0], [tUn2 + .5, 46], [tFa + .2, 46], [tFa + 1.2, 10], [g1, 10]]),
          dict(tipo="nova", u=FUERTE[0], v=FUERTE[1], radio=11, t0=tKm - .1, t1=tKm + 1.05, cada=2.0, color="#ffd38a", intensidad=16)]

# «tu mejor negocio»: onda dorada en el campamento B; «puesto»: late B
capas += [dict(tipo="nova", u=CAMP_B[0], v=CAMP_B[1], radio=2.0, t0=tPu - .05, t1=tPu + .9, cada=2.0, color=MORADO, intensidad=14),
          dict(tipo="nova", u=CAMP_B[0], v=CAMP_B[1], radio=3.2, t0=tNe - .1, t1=tNe + 1.0, cada=2.0, color=ORO, intensidad=18)]
# ★ «tela rúnica, la Túnica y la Capucha de cultista»: el botín cae en láminas junto al campamento B (íconos de Wowhead:
#  Runecloth inv_fabric_purplefire_01, Twilight Cultist Robe inv_chest_cloth_17, Twilight Cultist Cowl inv_helmet_27)
for (nom, t), p in zip((("inv_fabric_purplefire_01", tTe), ("inv_chest_cloth_17", tTu), ("inv_helmet_27", tCp)), BOTIN):
    capas += [dict(tipo="lamina", imagen=icono_grande(nom), u=p[0], v=p[1], ancho=2.3, giro=0, t0=t - .55, dur=.6, alto=7,
                   dy=.25, borde="#c9a24a", estrella=True, op=[[tSu - .2, 1], [tSu + .5, 0]]),
              polvo(t + .05, .4, u=p[0], v=p[1], radio=.012, n=16, trozos=0, tam=.7, vel=.8, sube=.4, semilla=int(t) % 97)]
# «se venden directo al vendedor»: línea dorada del campamento B al Fuerte; onda de oro en el vendedor
capas += [dict(tipo="ruta", ruta=[BOTIN[1], off(CAMP_B, 3.0, -6.5), off(FUERTE, -1.6, 1.4)], t0=tVen - .1, dur=1.1, color=ORO,
               borde="#3a2508", ancho=.3, guion=.9, hueco=.45, dy=.1, op=[[tSu, 1], [tSu + .7, 0]]),
          dict(tipo="nova", u=FUERTE[0], v=FUERTE[1], radio=2.6, t0=tVd + .1, t1=tVd + 1.1, cada=2.0, color=ORO, intensidad=18)]
# «La ruta… vuelta en círculo»: se dibuja A → B → D → A
capas.append(dict(tipo="ruta", ruta=VUELTA, t0=R0, dur=RD, color=ORO, borde="#3a2508", ancho=.34, guion=1.0, hueco=.55, dy=.12,
                  op=[[t60 - .3, 1], [t60 + .6, .55], [tAr - .4, .55], [tAr + .6, 0]]))
# «lo que vendes»: onda de oro en el vendedor
capas.append(dict(tipo="nova", u=FUERTE[0], v=FUERTE[1], radio=3.0, t0=tVds - .1, t1=tVds + 1.0, cada=2.0, color=ORO, intensidad=18))
# ★ «una estimación con arena dentro»: ráfaga de arena que cruza la losa de oeste a este y entierra los campamentos
capas += [dict(tipo="niebla", n=60, poligono=[[.25, .55], [.42, .55], [.42, 1.0], [.25, 1.0]], color="#e6c98e", tam=10, alto=1.4,
               deriva=[.045, .004], semilla=33, estrella=True,
               op=[[tAr - .5, 0], [tAr + .3, .62], [tDi - .2, .5], [tEn - .2, 0]]),
          polvo(tAr - .1, 1.2, area=[.30, .60, .58, .97], areaPol=POL, n=70, trozos=0, tam=1.8, vel=1.4, sube=.5,
                color="#e6c98e", semilla=44)]

cam = [dict(t=g0, u=.56, v=.40, dist=78, incl=60, giro=8),                     # alto sobre el papel, al norte de Silithus
       dict(t=tSi + 1.0, u=.52, v=.55, dist=68, incl=58, giro=5),               # la losa sube
       dict(t=tSO + .4, u=.60, v=.54, dist=72, incl=60, giro=10),               # cráter de Un'Goro y Silithus en cuadro
       dict(t=tFe + .2, u=.50, v=.60, dist=64, incl=61, giro=3),
       dict(t=tDe + .3, u=.47, v=.70, dist=52, incl=57, giro=-3),               # el desierto llena el cuadro
       dict(t=tCo + .5, u=.42, v=.76, dist=36, incl=52, giro=-9),               # colmena oeste
       dict(t=tCa + .6, u=.43, v=.71, dist=40, incl=54, giro=-6),               # los 3 campamentos
       dict(t=E("sil_1_0") - .2, u=.46, v=.68, dist=46, incl=56, giro=0),
       dict(t=tVo + .3, u=.50, v=.58, dist=42, incl=55, giro=6),                # la flecha de vuelo baja del norte
       dict(t=tNo + .5, u=FUERTE[0], v=FUERTE[1] + .01, dist=26, incl=50, giro=10, sobre=1.0),
       dict(t=tVe + .3, u=FUERTE[0] + .004, v=FUERTE[1] + .008, dist=20, incl=48, giro=14, sobre=1.2),   # faroles
       dict(t=tUn2 + .3, u=FUERTE[0] - .01, v=FUERTE[1] + .03, dist=32, incl=52, giro=10),           # ★ se apaga el desierto
       dict(t=tFa + .2, u=.49, v=.66, dist=44, incl=55, giro=4),
       dict(t=tCu + .4, u=.43, v=.67, dist=37, incl=54, giro=-7),               # cultistas
       dict(t=tCa2 + .3, u=.42, v=.70, dist=38, incl=55, giro=-11),             # (hueco 1: clip encima)
       dict(t=tPu + .1, u=.445, v=.68, dist=33, incl=54, giro=-6),
       dict(t=tNe + .2, u=CAMP_B[0], v=CAMP_B[1] - .01, dist=24, incl=50, giro=-2),
       dict(t=tTe + .3, u=CAMP_B[0], v=CAMP_B[1] - .03, dist=17, incl=47, giro=2, sobre=1.0),   # el botín cae
       dict(t=tCp + .6, u=CAMP_B[0] + .003, v=CAMP_B[1] - .03, dist=16, incl=47, giro=6, sobre=1.0),
       dict(t=tVen + .4, u=.49, v=.645, dist=30, incl=52, giro=8),              # línea dorada al vendedor
       dict(t=tVd + .6, u=.50, v=.64, dist=32, incl=53, giro=8),
       dict(t=tSu + .2, u=.45, v=.74, dist=46, incl=58, giro=0),                # abre a la vuelta completa
       dict(t=tRu + .3, u=.40, v=.76, dist=44, incl=60, giro=-8),
       dict(t=tSg + .2, u=.41, v=.75, dist=42, incl=60, giro=-17),              # la cámara gira con el círculo
       dict(t=tCi + .3, u=.40, v=.78, dist=42, incl=61, giro=-26),
       dict(t=tPr, u=.395, v=.76, dist=40, incl=60, giro=-22),
       dict(t=tRp + .2, u=CAMP_A[0], v=CAMP_A[1] + .02, dist=26, incl=52, giro=-15),             # A reaparece
       dict(t=tRg + .3, u=CAMP_A[0] + .005, v=CAMP_A[1] + .03, dist=28, incl=53, giro=-13),
       dict(t=t60 - .9, u=.42, v=.72, dist=40, incl=56, giro=-9),               # (hueco 2: clip encima)
       dict(t=tVds - .6, u=.45, v=.73, dist=46, incl=57, giro=-4),
       dict(t=tVds + .5, u=.47, v=.70, dist=44, incl=56, giro=0),               # «lo que vendes»
       dict(t=tEs + .1, u=.44, v=.76, dist=42, incl=58, giro=4),
       dict(t=tAr + .6, u=.44, v=.77, dist=47, incl=60, giro=6),                # ★ ráfaga de arena
       dict(t=tDi, u=.43, v=.75, dist=41, incl=57, giro=2),
       dict(t=tEn + .4, u=.42, v=.74, dist=34, incl=54, giro=-4),               # los círculos se vuelven rojos
       dict(t=tVt + .3, u=.41, v=.72, dist=30, incl=52, giro=-8),
       dict(t=tSe + .2, u=.42, v=.76, dist=38, incl=55, giro=-4),
       dict(t=tDa + .3, u=.43, v=.76, dist=44, incl=57, giro=0),                # «ganaron daño»
       dict(t=g1, u=.50, v=.66, dist=64, incl=60, giro=4)]                      # sale al papel: mapa original opaco
ESTRELLA = ["«colmenas gigantes» → nidadas rosas brotan en las dos colmenas dibujadas del mapa M → principio 1 (el sustantivo se vuelve objeto)",
            "«lo único amable en kilómetros» → el desierto se apaga y solo el Fuerte Cenarion queda con luz cálida; un anillo mide los kilómetros → principio 2",
            "«tela rúnica, Túnica y Capucha» → el botín cae en láminas con su ícono del juego junto al campamento → principio 4",
            "«una estimación con arena dentro» → una ráfaga de arena cruza la losa y entierra los campamentos → principio 2",
            "«no ganaron fe, ganaron daño» → el círculo morado del culto se apaga y queda el rojo que late → principio 7"]
toma("sil_1", g0, g1, capas, cam, sol=[-35, 72, 25], desenfoque=8, focoRango=.2, estrella=ESTRELLA,
     anclas=dict(fuerte=[*FUERTE, 3.0], vendedor=[*off(FUERTE, -1.6, 0), 3.0], reparacion=[*off(FUERTE, 1.6, 0), 3.0],
                 camp_A=[*CAMP_A, 2.4], camp_B=[*CAMP_B, 2.4], camp_D=[*CAMP_D, 2.4], botin=[*BOTIN[1], 1.6],
                 colmena=[*COL_O, 1.5], ungoro=[*CRATER, .5], silithus=[.50, .72, 2.0]),
     )
# huecos para CLIPS REALES del juego (segundos globales; no van en la toma: atlas.js no los lee)
HUECOS = {"sil_1": [[round(tCu + 1.1, 2), round(tPu + .4, 2), "cultistas del Crepúsculo en sus campamentos (Silithus)"],
                    [round(F("sil_1_5"), 2), round(tVds - .3, 2), "farmeo de cultistas en Silithus (sesenta muertes por hora)"]]}

CRIA = WX + "/creature/dragonwhelp/dragonwhelpskinblack.glb"
GRUNT = WX + "/npc/grunt.glb"

# ======================================================================= sil_3 · SILITHUS: los escorpiones Pilapiedra (desuello)
# Misma zona que sil_1 pero OTRA toma: cámara BAJA (incl 45-52) que ORBITA la arena abierta entre las colmenas (protagonistas:
# anillos rosas en las colmenas del mapa M), sin campamentos ni el recorrido alto de sil_1. Dirección por frase (★ = improvisado):
#  «escorpiones Pilapiedra» → brotan marcas ocre (los bichos) por la arena · «nivel 54 a 58» → letrero de nivel
#  «desollador… desuello 260» → ★ sello de oro con la cifra 260 estampado en el centro de la arena
#  «treinta y seis Escamas… veintisiete Cuero basto» → íconos del botín suben en dos pilas con su cifra · «nueve de oro» → ★ moneda + cifra
#  «La ruta se dibuja sola» → ★ la ruta dorada se traza SOLA y las huellas de escorpión la recorren (entre colmena y colmena)
#  «colmena y colmena» → ★ anillos rosa en las colmenas · «desollando todo lo que se mueva» → cada marca ocre pasa a oro al pasar la ruta
#  HUECO 1 («desuello 260») y HUECO 2 («desollando… tenazas») para clip real
#  «beta de Forever… una sola vez» → ★ el sello de «desollado» se estampa UNA vez; el segundo intento rebota en rojo y se apaga
#  «bolsas… vuelves al norte… vendes, reparas» → bolsas llenas, flecha de vuelo al Fuerte, sello oro, faroles
#  «lo que sigue está justo encima, en un cráter» → ★ la flecha sale hacia Un'Goro (arriba a la derecha) y su losa sube con GLOW verde
S0, S1 = 240.0, 305.0
HUECOS = {"sil_1": HUECOS["sil_1"]}


def LET(t0, t1, p, texto, sub=None, dy=3.0, px=30):
    c = dict(tipo="letrero", u=p[0], v=p[1], dy=dy, texto=texto, t0=t0, t1=t1, px=px)
    if sub:
        c["sub"] = sub
    return c


def VP(x, y):
    """píxel de la vista de losas (1280x720 del papel sur_kalimdor) → u, v del papel."""
    return [round(x / 1280, 4), round(y / 720, 4)]


losa3, POL3 = ZONA(SR, "silithus", [(S0 + .25, None)], puntos=[FUERTE])
w3 = W
tSi3, tEs3, tNiv3 = w3("sil_3_0", "Silithus"), w3("sil_3_0", "escorpiones"), w3("sil_3_0", "nivel")
tOch, tDel, tDsl, t260 = w3("sil_3_0", "ocho"), w3("sil_3_0", "desollador"), w3("sil_3_0", "desuello"), w3("sil_3_0", "doscientos")
tHor, tEsc, tVei, tCue = F("sil_3_1") + .25, w3("sil_3_1", "Escamas"), w3("sil_3_1", "veintisiete"), w3("sil_3_1", "Cuero")
tTre, tVen3, tNue = w3("sil_3_1", "treinta"), w3("sil_3_1", "Vendido"), w3("sil_3_1", "nueve")
tRu3, tEs2, tAr3, tCo3, tCo4 = (w3("sil_3_2", "ruta"), w3("sil_3_2", "escorpiones"), w3("sil_3_2", "arena"),
                                w3("sil_3_2", "colmena"), w3("sil_3_2", "colmena", 1))
tVu3, tDs3, tTen = w3("sil_3_2", "vuelta"), w3("sil_3_2", "desollando"), w3("sil_3_2", "tenazas")
tBe, tCr3, tUna, tSol, tPie, tBic, tAgr = (w3("sil_3_3", "beta"), w3("sil_3_3", "criatura"), w3("sil_3_3", "una"), w3("sil_3_3", "sola"),
                                           w3("sil_3_3", "pieles"), w3("sil_3_3", "bicho"), w3("sil_3_3", "agradece"))
tBol, tNor, tVd3, tRp3, tMp3 = (w3("sil_3_4", "bolsas"), w3("sil_3_4", "norte"), w3("sil_3_4", "vendes"), w3("sil_3_4", "reparas"),
                                w3("sil_3_4", "mapa"))
tSig, tEnc, tCra, tDin = w3("sil_3_4", "sigue"), w3("sil_3_4", "encima"), w3("sil_3_4", "crater"), w3("sil_3_4", "dinosaurios")

# colmenas = manchas rosas de la losa (leídas en la vista de losas 1280x720); ARENA = el centro abierto
HIV = {"O": VP(495, 550), "N": VP(625, 405), "E": VP(665, 495), "S": VP(705, 640)}
HIV = {k: adentro(POL3, p) for k, p in HIV.items()}
CIR3 = [VP(548, 462), VP(715, 475), VP(745, 555), VP(640, 690), VP(540, 668), VP(525, 560)]        # vuelta larga entre colmena y colmena
CIR3 = [adentro(POL3, p) for p in CIR3]
VUE3 = CIR3 + [CIR3[0]]
ARENA = adentro(POL3, VP(615, 565))
LAR = [0.0]
for a_, b_ in zip(VUE3, VUE3[1:]):
    LAR.append(LAR[-1] + math.hypot((b_[0] - a_[0]) * 100, (b_[1] - a_[1]) * D_S))
RR0, RRD = tRu3 + .15, (tTen + .6) - (tRu3 + .15)
# marcas ocre = escorpiones: 2 por tramo de la vuelta; tp = cuándo pasa la ruta por ahí
ESC3 = []
for i in range(len(CIR3)):
    a_, b_ = VUE3[i], VUE3[i + 1]
    for f in (.35, .75):
        p = [round(a_[0] + (b_[0] - a_[0]) * f, 4), round(a_[1] + (b_[1] - a_[1]) * f, 4)]
        ESC3.append((adentro(POL3, p), RR0 + RRD * (LAR[i] + (LAR[i + 1] - LAR[i]) * f) / LAR[-1]))

OCRE, ROSA = "#d98a3a", "#ff6fb2"
losa3[0].update(brillo="#ffcf6a", brilloAncho=2.4,
                brilloK=[[S0 + .25, 1], [tSig - .3, 1], [tCra + 1.5, .45], [S1, .45]])
c3 = [PAPEL(SR)] + losa3
# «escorpiones Pilapiedra»: marcas ocre brotan una a una; «nivel»: letrero
for i, (p, tp) in enumerate(ESC3):
    t = tEs3 + .05 + i * .17
    c3 += [dict(tipo="sello", u=p[0], v=p[1], radio=.8, color=OCRE, t0=t, dur=.5, gira=3, semilla=100 + i,
                op=[[t - .05, 0], [t, 1], [tp, 1], [tp + .3, 0]]),
           polvo(t, .4, u=p[0], v=p[1], radio=.008, n=10, trozos=0, tam=.6, vel=.5, sube=.4, color="#e6c98e", semilla=130 + i)]
c3.append(LET(tNiv3 - .1, tDel + .4, ARENA, "NIVEL 54 - 58", sub="escorpiones Pilapiedra", dy=3.4))
c3.append(dict(tipo="nova", u=ARENA[0], v=ARENA[1], radio=7, t0=tOch - .1, t1=tOch + .9, cada=2.0, color=OCRE, intensidad=14))
# ★ «desuello de 260»: sello oro con su cifra se estampa en el centro de la arena
c3 += [dict(tipo="sello", u=ARENA[0], v=ARENA[1], radio=2.4, color=ORO, t0=tDsl - .1, dur=.7, gira=-3, semilla=9,
            estrella=True,
            op=[[tDsl - .15, 0], [tDsl - .1, 1], [tHor + .3, 1], [tHor + 1.0, 0]]),
       LET(t260 - .1, tHor + .3, ARENA, "DESUELLO 260+", dy=3.6, px=34),
       dict(tipo="nova", u=ARENA[0], v=ARENA[1], radio=4, t0=t260 - .05, t1=t260 + .9, cada=2.0, color=ORO, intensidad=18)]
# «treinta y seis Escamas… veintisiete Cuero basto»: dos pilas de íconos suben junto a la arena
PIL_E, PIL_C = off(ARENA, -5.5, -1.5), off(ARENA, 5.5, -1.5)
c3.append(LET(tTre - .05, tVen3 + .2, PIL_E, "x 36 / h", sub="Escamas pesadas de escórpido", dy=4.4))
c3.append(LET(tVei - .05, tVen3 + .2, PIL_C, "x 27 / h", sub="Cuero basto", dy=4.4))
for j in range(4):
    c3 += [dict(tipo="lamina", imagen=icono_grande("inv_misc_monsterscales_09"), u=PIL_E[0], v=PIL_E[1], ancho=1.7, giro=j * 7 - 10,
                t0=tEsc - .2 + j * .22, dur=.5, alto=1.1 + j * .55, dy=.2, borde="#c9a24a", op=[[tVen3 + .2, 1], [tVen3 + .9, 0]]),
           polvo(tEsc - .2 + j * .22, .3, u=PIL_E[0], v=PIL_E[1], radio=.008, n=8, trozos=0, tam=.5, vel=.5, sube=.4, semilla=150 + j)]
    c3 += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_05"), u=PIL_C[0], v=PIL_C[1], ancho=1.7, giro=-j * 6 + 8,
                t0=tCue - .25 + j * .22, dur=.5, alto=1.1 + j * .55, dy=.2, borde="#c9a24a", op=[[tVen3 + .2, 1], [tVen3 + .9, 0]]),
           polvo(tCue - .25 + j * .22, .3, u=PIL_C[0], v=PIL_C[1], radio=.008, n=8, trozos=0, tam=.5, vel=.5, sube=.4, semilla=160 + j)]
# «Vendido todo… nueve de oro»: línea dorada de las pilas al Fuerte y una moneda con su cifra
c3 += [dict(tipo="ruta", ruta=[PIL_E, off(PIL_E, 2, -10), off(FUERTE, -1.4, 1.6)], t0=tVen3 - .05, dur=1.0, color=ORO, borde="#3a2508",
            ancho=.3, guion=.9, hueco=.45, dy=.1, op=[[tNue + .3, 1], [tNue + 1.0, 0]]),
       dict(tipo="nova", u=FUERTE[0], v=FUERTE[1], radio=3, t0=tVen3 + .9, t1=tVen3 + 1.9, cada=2.0, color=ORO, intensidad=18),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=FUERTE[0], v=FUERTE[1], ancho=2.0, giro=0, t0=tNue - .4, dur=.6, alto=4,
            dy=.25, borde="#c9a24a", estrella=True,
            op=[[tRu3 - .1, 1], [tRu3 + .6, 0]]),
       LET(tNue - .1, tRu3 + .3, FUERTE, "~9 de oro / h", sub="estimación, juego original", dy=6.2, px=28)]
# ★ «La ruta se dibuja sola»: la vuelta se traza y las huellas de escorpión la recorren
c3 += [dict(tipo="ruta", ruta=VUE3, t0=RR0, dur=RRD, color=ORO, borde="#3a2508", ancho=.34, guion=1.0, hueco=.55, dy=.12,
            estrella=True,
            op=[[tRu3 - .1, 1], [tBe - .2, 1], [tBe + .6, 0]]),
       dict(tipo="huellas", ruta=VUE3, t0=tEs2 - .1, dur=round(tTen - tEs2 + .3, 3), tam=.55, paso=.6, lado=.2, color="#3a2412",
            fresca=.5, dy=.08, op=[[tBe - .2, 1], [tBe + .5, 0]])]
# «arena abierta entre colmena y colmena»: bruma de arena; anillo rosa + luz en cada colmena (las protagonistas)
c3.append(dict(tipo="niebla", n=34, poligono=POL3, color="#e9d29a", tam=9, alto=1.0, deriva=[.006, .0015], semilla=61,
               op=[[tAr3 - .2, 0], [tAr3 + .7, .3], [tBe - .5, .3], [tBe + .6, 0]]))
for i, (k, tt) in enumerate((("O", tCo3), ("N", tCo3 + .3), ("S", tCo4), ("E", tCo4 + .3))):
    p = HIV[k]
    s_ = dict(tipo="sello", u=p[0], v=p[1], radio=2.9, color=ROSA, t0=tt - .05, dur=.7, gira=5, semilla=210 + i,
              op=[[tt - .1, 0], [tt - .05, 1], [tBe - .2, 1], [tBe + .6, 0]])
    if i == 0:
        s_["estrella"] = "«entre colmena y colmena» → anillo rosa en cada colmena: la ruta pasa por la arena que queda entre ellas"
    c3 += [s_,
           dict(tipo="nova", u=p[0], v=p[1], radio=4.2, t0=tt, t1=tt + 1.0, cada=2.0, color=ROSA, intensidad=18),
           dict(tipo="luz", color="#ff5fa8", xyz=xyz(p, 3.4), dist=9, decae=1.4,
                intensidad=[[tt - .1, 0], [tt + .5, 16], [tBe - .1, 16], [tBe + .6, 0]])]
# «desollando todo lo que se mueva»: cada marca ocre pasa a oro cuando la ruta la alcanza
for i, (p, tp) in enumerate(ESC3):
    c3 += [dict(tipo="sello", u=p[0], v=p[1], radio=.8, color=ORO, t0=tp, dur=.4, gira=-3, semilla=170 + i,
                op=[[tp - .05, 0], [tp, 1], [tBe + 1.0, 1], [tBe + 1.6, 0]]),
           dict(tipo="nova", u=p[0], v=p[1], radio=1.6, t0=tp, t1=tp + .6, cada=2.0, color=ORO, intensidad=12)]
# ★ «cada criatura se desuella una sola vez»: UN escorpión en el centro; el sello «desollado» se estampa una vez;
# «ni sacas dos pieles» → segundo intento rojo que rebota y se apaga; «ni el bicho te lo agradece» → onda gris
BICHO = ARENA
c3 += [dict(tipo="sello", u=BICHO[0], v=BICHO[1], radio=1.7, color=OCRE, t0=tCr3 - .1, dur=.6, gira=2, semilla=240,
            op=[[tCr3 - .15, 0], [tCr3 - .1, 1], [tAgr + .6, 1], [tAgr + 1.2, 0]]),
       LET(tBe - .05, tCr3 + .6, BICHO, "BETA DE FOREVER", sub="cada criatura, una vez", dy=4.2),
       dict(tipo="sello", u=BICHO[0], v=BICHO[1], radio=1.3, color=ORO, t0=tUna - .1, dur=.7, gira=-6, semilla=241,
            estrella=True,
            op=[[tUna - .15, 0], [tUna - .1, 1], [tAgr + .6, 1], [tAgr + 1.2, 0]]),
       dict(tipo="nova", u=BICHO[0], v=BICHO[1], radio=3, t0=tUna, t1=tUna + .9, cada=2.0, color=ORO, intensidad=18),
       LET(tSol - .2, tPie + .2, BICHO, "1 SOLA VEZ", dy=3.0, px=30),
       dict(tipo="sello", u=BICHO[0], v=BICHO[1], radio=1.9, color=ROJO, t0=tPie - .1, dur=.5, gira=9, semilla=242,
            op=[[tPie - .15, 0], [tPie - .1, 1], [tBic + .3, 1], [tBic + .8, 0]]),
       dict(tipo="nova", u=BICHO[0], v=BICHO[1], radio=3.4, t0=tPie, t1=tBic + .6, cada=1.0, color=ROJO, intensidad=22),
       dict(tipo="nova", u=BICHO[0], v=BICHO[1], radio=4.5, t0=tAgr - .1, t1=tAgr + 1.0, cada=2.0, color="#9aa0a8", intensidad=12)]
# «bolsas»: bolsa llena; «vuelves al norte»: flecha de vuelo al Fuerte; «vendes»: sello oro; «reparas»: faroles
c3 += [dict(tipo="lamina", imagen=icono_grande("inv_misc_bag_10"), u=ARENA[0], v=ARENA[1], ancho=2.6, giro=0, t0=tBol - .2, dur=.6, alto=4,
            dy=.25, borde="#c9a24a", op=[[tNor + .3, 1], [tNor + 1.0, 0]]),
       LET(tBol, tNor + .3, ARENA, "BOLSAS LLENAS", dy=7.0, px=28),
       flecha(ARENA, off(FUERTE, -.5, 1.6), tNor - .1, "#bfe4ff", dur=1.5, ancho=1.1, arco=4.5, curva=.12, op=[[tVd3 + .4, 1], [tVd3 + 1.1, 0]]),
       dict(tipo="nova", u=FUERTE[0], v=FUERTE[1], radio=2.2, t0=tNor + .3, t1=tNor + 1.2, cada=2.0, color="#bfe4ff", intensidad=14),
       dict(tipo="sello", u=FUERTE[0], v=FUERTE[1], radio=1.7, color=ORO, t0=tVd3 - .05, dur=.6, gira=-4, semilla=5,
            op=[[tVd3 - .1, 0], [tVd3 - .05, 1], [tMp3 + 1.0, 1], [tMp3 + 1.6, 0]]),
       dict(tipo="luces", ruta=ANILLO, paso=1.2, t0=tRp3 - .1, dur=1.3, tam=.9, op=[[tRp3 - .2, 1], [S1, 1]])]
# ★ «lo que sigue está justo encima, en un cráter»: flecha del Fuerte a Un'Goro (arriba a la derecha) y su losa sube con glow verde
losaU3, POLU3 = ZONA(SR, "ungoro", [(tCra - .3, None)])
losaU3[0].update(brillo="#8be05a", brilloAncho=2.6)
c3 += [flecha(off(FUERTE, 1.2, -.6), CRATER, tSig - .1, "#9be06a", dur=1.8, ancho=1.4, arco=5.5, curva=-.1,
              estrella=True,
              op=[[tCra + 1.4, 1], [tCra + 2.2, 0]]),
       dict(tipo="nova", u=CRATER[0], v=CRATER[1], radio=7, t0=tEnc - .1, t1=tEnc + 1.0, cada=2.0, color="#9be06a", intensidad=16)] + losaU3
c3.append(dict(tipo="huellas", ruta=[off(CRATER, -2, 6), off(CRATER, 0, 2), off(CRATER, 2.4, -2), off(CRATER, 0, -5)], t0=tDin - .2,
               dur=round(S1 - tDin - .5, 3), tam=1.1, paso=.9, lado=.4, color="#1d2a10", fresca=.5, dy=.08))
c3.append(polvo(tAr3, 1.0, area=[.36, .60, .60, .92], areaPol=POL3, n=50, trozos=0, tam=1.5, vel=1.0, sube=.4, color="#e6c98e", semilla=71))

cam3 = [dict(t=S0, u=.56, v=.50, dist=66, incl=58, giro=-22),
        dict(t=tSi3 + .8, u=.48, v=.74, dist=46, incl=52, giro=-32),
        dict(t=tEs3 + .5, u=ARENA[0], v=ARENA[1] + .02, dist=36, incl=48, giro=-44),               # bajo, entre las marcas ocre
        dict(t=tNiv3 + .6, u=ARENA[0] - .01, v=ARENA[1] + .03, dist=32, incl=47, giro=-58),
        dict(t=tDel + .2, u=ARENA[0], v=ARENA[1], dist=26, incl=46, giro=-70),
        dict(t=tDsl + .6, u=ARENA[0], v=ARENA[1], dist=24, incl=47, giro=-82),                     # el sello 260
        dict(t=tHor + .4, u=ARENA[0] + .01, v=ARENA[1] + .01, dist=30, incl=48, giro=-60),
        dict(t=tEsc + .3, u=ARENA[0], v=ARENA[1] - .01, dist=26, incl=46, giro=-40),               # las pilas de botín
        dict(t=tVei + .4, u=ARENA[0], v=ARENA[1] - .02, dist=28, incl=47, giro=-24),
        dict(t=tVen3 + .5, u=.52, v=.66, dist=34, incl=50, giro=-10),
        dict(t=tNue + .4, u=.51, v=.65, dist=32, incl=50, giro=0),                                 # moneda sobre el Fuerte
        dict(t=tRu3 + .3, u=.50, v=.73, dist=46, incl=50, giro=12),                                # la ruta se traza
        dict(t=tEs2 + .4, u=.49, v=.74, dist=44, incl=48, giro=36),
        dict(t=tAr3 + .3, u=.49, v=.74, dist=42, incl=47, giro=62),                                # arena abierta
        dict(t=tCo3 + .5, u=.48, v=.73, dist=40, incl=46, giro=88),                                # colmenas protagonistas
        dict(t=tVu3 + .4, u=.49, v=.74, dist=44, incl=47, giro=130),
        dict(t=tDs3 + .4, u=.49, v=.75, dist=42, incl=48, giro=170),
        dict(t=tTen + .3, u=.49, v=.74, dist=40, incl=48, giro=205),
        dict(t=tBe + .4, u=BICHO[0], v=BICHO[1] + .01, dist=26, incl=46, giro=225),                # el bicho solo, en primer plano
        dict(t=tUna + .3, u=BICHO[0], v=BICHO[1], dist=22, incl=45, giro=240),
        dict(t=tPie + .3, u=BICHO[0], v=BICHO[1], dist=22, incl=46, giro=255),
        dict(t=tAgr + .4, u=BICHO[0] + .01, v=BICHO[1] - .02, dist=28, incl=50, giro=268),
        dict(t=tBol + .5, u=.50, v=.68, dist=34, incl=52, giro=280),
        dict(t=tNor + .6, u=FUERTE[0], v=FUERTE[1] + .03, dist=28, incl=52, giro=300, sobre=1.0),
        dict(t=tRp3 + .4, u=FUERTE[0] + .004, v=FUERTE[1] + .01, dist=20, incl=48, giro=312, sobre=1.2),
        dict(t=tMp3 + .3, u=.58, v=.56, dist=50, incl=57, giro=325),                               # sube a mirar el mapa
        dict(t=tSig + .6, u=.65, v=.52, dist=58, incl=60, giro=338),
        dict(t=tCra + .6, u=.68, v=.48, dist=52, incl=58, giro=344),                               # el cráter sube
        dict(t=S1, u=.60, v=.55, dist=68, incl=60, giro=352)]                                      # sale al papel: mapa original opaco
EST3 = ["«desuello de doscientos sesenta» → sello de oro con la cifra 260 estampado en la arena → principio 1",
        "«nueve de oro la hora» → una moneda del juego cae sobre el Fuerte con su cifra → principio 4",
        "«La ruta se dibuja sola» → la vuelta dorada se traza SOLA mientras huellas de escorpión la recorren → principio 2",
        "«entre colmena y colmena» → anillo rosa en cada colmena: la ruta pasa por la arena que queda entre ellas → principio 1",
        "«una sola vez» → el sello de «desollado» se estampa UNA vez; el segundo intento rebota en rojo y se apaga → principio 7",
        "«justo encima, en un cráter» → una flecha verde sale del Fuerte hacia Un'Goro (arriba a la derecha) y su losa sube con glow → principio 3"]
toma("sil_3", S0, S1, c3, cam3, sol=[-35, 72, 25], desenfoque=8, focoRango=.2, estrella=EST3,
     anclas=dict(arena=[*ARENA, 2.0], colmena_o=[*HIV["O"], 2.0], colmena_n=[*HIV["N"], 2.0], colmena_s=[*HIV["S"], 2.0],
                 fuerte=[*FUERTE, 3.0], pila_escamas=[*PIL_E, 2.0], pila_cuero=[*PIL_C, 2.0], bicho=[*BICHO, 1.5], ungoro=[*CRATER, .5]))
HUECOS["sil_3"] = [[round(tDsl - .6, 2), round(tHor + .1, 2), "desollando escorpiones Pilapiedra (Silithus)"],
                   [round(tDs3 - .8, 2), round(tTen + 1.2, 2), "farmeo de escorpiones: desollar todo lo que se mueva (Silithus)"]]

# ======================================================================= ung_1 · CRÁTER DE UN'GORO: devilsaurios (desuello 270)
# Dirección por frase (★ = improvisado de la voz). Losa de Un'Goro con su mapa M, cámara que RODEA el volcán (no sube a vuelo de pájaro):
#  «al noreste de Silithus y al oeste de Tanaris» → la losa de Silithus asoma un momento y dos flechas fijan el cráter entre ambas
#  «selva hundida, volcán en medio» → árboles del bioma crecen fuera del volcán · ★ el volcán ARDE (luz naranja, nova, ceniza)
#  «fauna menos amable» → marcas de fauna brotan en el cráter · «devilsaurios… élites 54-56 que patrullan» → ★ 3 devilsaurios
#    (modelo del juego, recortable desplegable) en el círculo + letrero «ÉLITES 54 - 56» · «como si fuera suyo» → aro rojo de territorio
#  HUECO 1 (patrullando) · «Cuero de devilsaurio… treinta por hora… cinco de oro» → láminas de cuero + cifras
#  «ruta = círculo alrededor del volcán» → la ruta dorada se traza con el grunt (el jugador) siguiendo a los devilsaurios
#  «cuando uno cae, lo desuellas antes de que aparezca su primo» → un devilsaurio cae y suelta cuero · reaparece su primo
#  HUECO 2 (pelea y desuello) · «pegan como carretas / veinte por ciento extra» → ★ aro «+20 % DAÑO» rojo que late
#  «ángel de los espíritus» → luz azul que sube del suelo · «refugio del norte pegado a la pared de roca» → faroles, sello oro y
#    línea marrón de la pared · «un vuelo para salir» → flecha de vuelo y bolsa.
UN0, UN1 = 397.5, 470.0
UV = W
(UX0, UY0), (UX1, UY1) = RZM["zonas"]["ungoro"]["rect"]


def MU(fu, fv):
    x, y = UX0 + fu * (UX1 - UX0), UY0 + fv * (UY1 - UY0)
    return [round((x - SX0) / (SX1 - SX0), 4), round((y - SY0) / (SY1 - SY0), 4)]


tFa4, tCr4, tNE, tSi4, tOe, tTa = (UV("ung_1_0", "Farmeo"), UV("ung_1_0", "crater"), UV("ung_1_0", "noreste"), UV("ung_1_0", "Silithus"),
                                   UV("ung_1_0", "oeste"), UV("ung_1_0", "Tanaris"))
tSel, tVol, tFau = UV("ung_1_0", "selva"), UV("ung_1_0", "volcan"), UV("ung_1_0", "fauna")
tDev, tCin, tPat, tSuyo = UV("ung_1_1", "devilsaurios"), UV("ung_1_1", "cincuenta"), UV("ung_1_1", "patrullan"), UV("ung_1_1", "suyo")
tDs4, t270, tCue4, tTre4, tCin4 = (UV("ung_1_2", "desuello"), UV("ung_1_2", "doscientos"), UV("ung_1_2", "Cuero"),
                                   UV("ung_1_2", "treinta"), UV("ung_1_2", "cinco"))
tRu4, tCi4, tCam, tSig4, tCae, tDes4, tPri = (UV("ung_1_3", "ruta"), UV("ung_1_3", "circulo"), UV("ung_1_3", "caminan"),
                                              UV("ung_1_3", "sigues"), UV("ung_1_3", "cae"), UV("ung_1_3", "desuellas"),
                                              UV("ung_1_3", "primo"))
tNo4, tEli, tCar, tVei4, tAng = (UV("ung_1_4", "no"), UV("ung_1_4", "elites"), UV("ung_1_4", "carretas"), UV("ung_1_4", "veinte"),
                                 UV("ung_1_4", "angel"))
tRef, tNor4, tPar, tVue, tBol4 = (UV("ung_1_5", "refugio"), UV("ung_1_5", "norte"), UV("ung_1_5", "pared"), UV("ung_1_5", "vuelo"),
                                  UV("ung_1_5", "bolsas"))

# puntos (fracciones del mapa M de Un'Goro; volcán = centro del cráter, refugio = norte pegado a la pared)
VOLC0 = MU(.508, .484)
REFU0 = MU(.514, .185)
losaU, POLU = ZONA(SR, "ungoro", [(tFa4 - .5, None)], puntos=[VOLC0, REFU0])
VOLC, REFU = adentro(POLU, VOLC0), adentro(POLU, REFU0)
CIRC = [adentro(POLU, off(VOLC, 10.5 * math.cos(a), 10.5 * math.sin(a))) for a in [i * 2 * math.pi / 10 for i in range(10)]]
CIRC_C = CIRC + [CIRC[0]]
losaU[0].update(brillo="#8be05a", brilloAncho=2.6)
# losa de Silithus: asoma en «noreste de Silithus» y se baja en «Tanaris»
losaS4, POLS4 = ZONA(SR, "silithus", [(tNE - .2, tOe - .1)])
TAN = [.93, .60]
SILI = [.53, .72]
VERDE = "#9be06a"
OCRE4 = "#d98a3a"
FAU = [adentro(POLU, off(VOLC, 16 * math.cos(a), 14 * math.sin(a))) for a in [.5, 1.6, 2.7, 3.7, 4.8, 5.6]]

c4 = [PAPEL(SR)] + losaS4 + losaU
# «noreste de Silithus, oeste de Tanaris»: flechas Silithus → cráter → Tanaris
c4 += [flecha(SILI, off(VOLC, -9, 4), tNE - .1, "#ffd27a", dur=1.3, ancho=1.1, arco=4.0, curva=.1, op=[[tOe + .4, 1], [tOe + 1.0, 0]]),
       flecha(off(VOLC, 9, 4), TAN, tOe - .05, "#ffd27a", dur=1.3, ancho=1.1, arco=4.0, curva=-.1, op=[[tTa + .8, 1], [tTa + 1.5, 0]]),
       dict(tipo="nova", u=VOLC[0], v=VOLC[1], radio=11, t0=tCr4 - .1, t1=tCr4 + 1.0, cada=2.0, color=VERDE, intensidad=16)]
# «selva hundida»: árboles del bioma fuera del volcán y del refugio
c4.append(dict(tipo="arboles", poligono=POLU, huecos=[[[round(VOLC[0] + 5 * math.cos(a) / 100, 4), round(VOLC[1] + 5 * math.sin(a) / D_S, 4)]
                                                        for a in [i * math.pi / 6 for i in range(12)]],
                                                       [[round(REFU[0] + 3 * math.cos(a) / 100, 4), round(REFU[1] + 3 * math.sin(a) / D_S, 4)]
                                                        for a in [i * math.pi / 6 for i in range(12)]]],
               n=90, tam=.6, semilla=23, color="#4f8a3a", crecer=[tSel - .1, tSel + 1.6], op=[[tSel - .2, 0], [tSel, 1], [tDev + .3, 1], [tDev + 1.2, 0]]))
# ★ «volcán en medio»: el volcán arde
c4 += [dict(tipo="luz", color="#ff7a2a", xyz=xyz(VOLC, 3.6), dist=12, decae=1.4,
            intensidad=[[tVol - .2, 0], [tVol + .5, 26], [tPat, 26], [tPat + .8, 10], [UN1 - 4, 10], [UN1 - 1, 0]]),
       dict(tipo="nova", u=VOLC[0], v=VOLC[1], radio=3.6, t0=tVol - .05, t1=tVol + 1.4, cada=1.0, color="#ff6a2a", intensidad=26,
            estrella=True),
       polvo(tVol, 1.4, u=VOLC[0], v=VOLC[1], radio=.012, n=40, trozos=10, tam=1.2, vel=1.0, sube=1.5, color="#3a2a22", semilla=33)]
# «fauna menos amable»: marcas ocre en el cráter
for i, p in enumerate(FAU):
    t = tFau + .05 + i * .13
    c4 += [dict(tipo="sello", u=p[0], v=p[1], radio=.9, color=OCRE4, t0=t, dur=.5, gira=3, semilla=300 + i,
                op=[[t - .05, 0], [t, 1], [tDev + .4, 1], [tDev + 1.0, 0]]),
           polvo(t, .4, u=p[0], v=p[1], radio=.008, n=8, trozos=0, tam=.6, vel=.5, sube=.4, color="#c9b27a", semilla=330 + i)]
# ★ «devilsaurios… patrullan»: 3 devilsaurios (modelo del juego, npc 6498) se DESPLIEGAN del papel en el círculo del volcán
# (recortable de libro desplegable, sin nieve) y dan pasos cortos de patrulla; letrero de élites encima
DEVI = f"{R}/atlas/papel/devilsaurio.png"
DEVS = []
for k in range(3):
    p, t = CIRC[(k * 3) % 10], tDev + .3 + k * .25
    DEVS.append(dict(tipo="icono_nevado_t5sol", imagen=DEVI, u=p[0], v=p[1], alto=3.4, t0=t, t1=tCi4 + 5.5,
                     elev=[[t, 0], [t + .55, 1]], sale=[[0, 0]], op=[[t, 1], [tCi4 + 4.8, 1], [tCi4 + 5.5, 0]], dy=.03,
                     semilla=500 + k,
                     **({"estrella": "«devilsaurios… patrullan» → 3 devilsaurios del juego se despliegan del mapa en el círculo del volcán"} if k == 0 else {})))
c4 += DEVS
c4.append(LET(tCin - .1, tSuyo + .3, VOLC, "ELITES 54 - 56", sub="devilsaurios", dy=7.6, px=30))
c4.append(dict(tipo="sello", u=VOLC[0], v=VOLC[1], radio=10.5, color=ROJO, t0=tSuyo - .15, dur=.7, gira=2, semilla=71,
               op=[[tSuyo - .2, 0], [tSuyo - .15, 1], [tDs4, 1], [tDs4 + .7, 0]]))
# «Cuero de devilsaurio… treinta por hora… cinco de oro»
PIL4 = off(VOLC, 0, 14)
c4 += [dict(tipo="nova", u=VOLC[0], v=VOLC[1], radio=10.5, t0=tDs4, t1=tDs4 + 1.0, cada=2.0, color=ORO, intensidad=14),
       LET(t270 - .1, tCue4 + .5, off(VOLC, 0, -2), "DESUELLO 270+", dy=7.0, px=32)]
for j in range(4):
    c4 += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_08"), u=PIL4[0], v=PIL4[1], ancho=1.8, giro=j * 7 - 10,
                t0=tCue4 - .15 + j * .22, dur=.5, alto=1.1 + j * .55, dy=.2, borde="#c9a24a", op=[[tCin4 + .9, 1], [tCin4 + 1.6, 0]]),
           polvo(tCue4 - .15 + j * .22, .3, u=PIL4[0], v=PIL4[1], radio=.008, n=8, trozos=0, tam=.5, vel=.5, sube=.4, semilla=360 + j)]
c4 += [LET(tTre4 - .05, tCin4 + 1.3, PIL4, "x 30 / h", sub="Cuero de devilsaurio", dy=5.0),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=off(PIL4, 6, 0)[0], v=off(PIL4, 6, 0)[1], ancho=2.0, giro=0,
            t0=tCin4 - .3, dur=.6, alto=2.2, dy=.25, borde="#c9a24a", op=[[tRu4 - .1, 1], [tRu4 + .6, 0]]),
       LET(tCin4 - .1, tRu4 + .3, off(PIL4, 6, 0), "~5 de oro / h", sub="estimación, juego original", dy=5.6, px=28)]
# «la ruta es un círculo grande alrededor del volcán»: la ruta dorada se traza SOLA y el grunt (tú) la recorre tras los devilsaurios
RT0, RT1 = tRu4 + .1, tDes4 + 1.0
ruta_j = [[RT0 + i * (RT1 - RT0) / 10, *CIRC_C[i]] for i in range(11)]
c4 += [dict(tipo="ruta", ruta=CIRC_C, t0=RT0, dur=RT1 - RT0, color=ORO, borde="#3a2508", ancho=.36, guion=1.0, hueco=.55, dy=.12,
            op=[[tRu4 - .1, 1], [tPri + 1.2, 1], [tNo4 + .3, 0]]),
       dict(tipo="huellas", ruta=CIRC_C, t0=tCam - .1, dur=round(tDes4 - tCam + 1.2, 3), tam=.7, paso=.7, lado=.2, color="#3a2412",
            fresca=.5, dy=.08, op=[[tPri + 1.0, 1], [tNo4 + .3, 0]]),
       dict(tipo="modelo", gltf=GRUNT, u=ruta_j[0][1], v=ruta_j[0][2], alto=1.5, anim="Run", t0=tSig4 - .3, t1=ruta_j[-1][0],
            entra="escala", camina=[[max(tSig4 - .3, a), u, v] if i else [tSig4 - .3, u, v] for i, (a, u, v) in enumerate(ruta_j)],
            estrella=True)]
# «cuando uno cae, lo desuellas antes de que aparezca su primo»: el 2.º devilsaurio cae (ceniza roja), suelta cuero; reaparece
CAIDA = CIRC[3]
c4 += [dict(tipo="nova", u=CAIDA[0], v=CAIDA[1], radio=2.6, t0=tCae - .05, t1=tCae + .8, cada=2.0, color=ROJO, intensidad=22),
       polvo(tCae, .8, u=CAIDA[0], v=CAIDA[1], radio=.01, n=30, trozos=8, tam=1.0, vel=1.0, sube=.8, color="#7a1a10", semilla=47),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_08"), u=CAIDA[0], v=CAIDA[1], ancho=1.6, giro=-8, t0=tDes4 - .1, dur=.5,
            alto=2.6, dy=.2, borde="#c9a24a", op=[[tPri - .1, 1], [tPri + .5, 0]]),
       dict(tipo="sello", u=CAIDA[0], v=CAIDA[1], radio=1.6, color=ORO, t0=tDes4, dur=.5, gira=-4, semilla=88,
            op=[[tDes4 - .05, 0], [tDes4, 1], [tPri + .3, 1], [tPri + 1.0, 0]]),
       dict(tipo="icono_nevado_t5sol", imagen=DEVI, u=CAIDA[0], v=CAIDA[1], alto=3.4, t0=tPri, t1=tNo4 + .3,
            elev=[[tPri, 0], [tPri + .5, 1]], sale=[[0, 0]], op=[[tPri + .9, 1], [tNo4 + .3, 0]], dy=.03, semilla=520)]
# ★ «pegan como carretas / veinte por ciento extra»: aro rojo que late con «+20 % DAÑO»
c4 += [dict(tipo="sello", u=VOLC[0], v=VOLC[1], radio=10.5, color=ROJO, t0=tEli - .1, dur=.6, gira=-3, semilla=91,
            estrella=True,
            op=[[tEli - .15, 0], [tEli - .1, 1], [tAng + .2, 1], [tAng + .8, 0]]),
       dict(tipo="nova", u=VOLC[0], v=VOLC[1], radio=10.5, t0=tCar, t1=tAng + .2, cada=.8, color=ROJO, intensidad=24),
       LET(tVei4 - .1, tAng + .3, VOLC, "+20 % DAÑO", sub="mundo exterior, ajuste 1-dic", dy=7.4, px=34),
       # «ángel de los espíritus»: luz azul que sube del suelo
       dict(tipo="luz", color="#7fc8ff", xyz=xyz(off(VOLC, 7, 6), 2.8), dist=10, decae=1.4,
            intensidad=[[tAng - .2, 0], [tAng + .3, 22], [tRef - .2, 22], [tRef + .3, 0]]),
       dict(tipo="nova", u=off(VOLC, 7, 6)[0], v=off(VOLC, 7, 6)[1], radio=3.0, t0=tAng, t1=tAng + 1.1, cada=2.0, color="#7fc8ff", intensidad=20)]
# «refugio del norte, pegado a la pared de roca»: faroles + sello oro + línea de pared ★ + flecha de vuelo + bolsa
PARED = [off(REFU, -7, -1.6), off(REFU, -3, -2.2), off(REFU, 0, -2.4), off(REFU, 3, -2.2), off(REFU, 7, -1.6)]
c4 += [dict(tipo="sello", u=REFU[0], v=REFU[1], radio=1.9, color=ORO, t0=tRef - .05, dur=.6, gira=-4, semilla=12,
            op=[[tRef - .1, 0], [tRef - .05, 1], [UN1 - 2, 1], [UN1 - .6, 0]]),
       dict(tipo="nova", u=REFU[0], v=REFU[1], radio=3.0, t0=tRef, t1=tRef + 1.1, cada=2.0, color=ORO, intensidad=18),
       dict(tipo="luces", ruta=[off(REFU, 2.8 * math.cos(a), 2.2 * math.sin(a)) for a in [i * math.pi / 6 for i in range(13)]], paso=1.2,
            t0=tNor4 - .1, dur=1.3, tam=.9, op=[[tNor4 - .2, 1], [UN1, 1]]),
       dict(tipo="ruta", ruta=PARED, t0=tPar - .1, dur=1.0, color="#8a5a2a", borde="#2a1608", ancho=.5, guion=3.0, hueco=0, dy=.1,
            estrella=True,
            op=[[tPar - .15, 0], [tPar, 1], [UN1 - 2, 1], [UN1 - .6, 0]]),
       flecha(REFU, off(REFU, 9, -5), tVue - .1, "#bfe4ff", dur=1.3, ancho=1.1, arco=4.0, curva=.1, op=[[UN1 - 1.6, 1], [UN1 - .6, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_bag_10"), u=off(REFU, -5, 2)[0], v=off(REFU, -5, 2)[1], ancho=2.2, giro=0,
            t0=tBol4 - .2, dur=.6, alto=3.6, dy=.25, borde="#c9a24a", op=[[UN1 - 1.6, 1], [UN1 - .6, 0]])]
c4.append(polvo(tSel, 1.0, poligono=POLU, n=40, trozos=0, tam=1.5, vel=1.0, sube=.4, color="#c9d6a0", semilla=81))

cam4 = [dict(t=UN0, u=.70, v=.50, dist=66, incl=58, giro=18),
        dict(t=tFa4 + .6, u=.68, v=.46, dist=50, incl=54, giro=26),
        dict(t=tNE + .4, u=.62, v=.52, dist=56, incl=56, giro=34),                             # entre Silithus y el cráter
        dict(t=tTa + .4, u=.72, v=.52, dist=56, incl=56, giro=44),
        dict(t=tSel + .5, u=VOLC[0], v=VOLC[1] + .02, dist=36, incl=50, giro=70),
        dict(t=tVol + .5, u=VOLC[0], v=VOLC[1] + .01, dist=26, incl=48, giro=96),                # el volcán arde
        dict(t=tFau + .5, u=VOLC[0] - .01, v=VOLC[1] + .03, dist=34, incl=50, giro=130),
        dict(t=tDev + .5, u=VOLC[0], v=VOLC[1] + .03, dist=34, incl=50, giro=165),
        dict(t=tPat + .4, u=VOLC[0] + .01, v=VOLC[1] + .02, dist=30, incl=48, giro=200),         # patrullando
        dict(t=tSuyo + .4, u=VOLC[0], v=VOLC[1], dist=36, incl=52, giro=235),
        dict(t=tDs4 + .6, u=VOLC[0], v=VOLC[1] + .02, dist=32, incl=50, giro=255),
        dict(t=tCue4 + .5, u=PIL4[0], v=PIL4[1], dist=26, incl=48, giro=275),                  # las pilas de cuero
        dict(t=tCin4 + .5, u=PIL4[0] + .02, v=PIL4[1] - .02, dist=30, incl=50, giro=292),
        dict(t=tRu4 + .5, u=VOLC[0], v=VOLC[1], dist=36, incl=52, giro=310),                   # la ruta se traza
        dict(t=tCam + .5, u=VOLC[0], v=VOLC[1], dist=34, incl=50, giro=345),
        dict(t=tCae + .3, u=CAIDA[0], v=CAIDA[1], dist=22, incl=46, giro=380),                  # cae un devilsaurio
        dict(t=tDes4 + .3, u=CAIDA[0], v=CAIDA[1], dist=20, incl=46, giro=400),
        dict(t=tPri + .4, u=CAIDA[0] - .01, v=CAIDA[1], dist=26, incl=48, giro=420),
        dict(t=tNo4 + .5, u=VOLC[0], v=VOLC[1], dist=36, incl=50, giro=445),
        dict(t=tCar + .3, u=VOLC[0], v=VOLC[1] + .01, dist=30, incl=48, giro=470),
        dict(t=tAng + .5, u=VOLC[0] + .02, v=VOLC[1] + .03, dist=28, incl=48, giro=490),
        dict(t=tRef + .6, u=REFU[0], v=REFU[1] + .03, dist=24, incl=48, giro=515),               # al refugio del norte
        dict(t=tPar + .4, u=REFU[0], v=REFU[1] + .01, dist=20, incl=46, giro=530),
        dict(t=tBol4 + .4, u=REFU[0], v=REFU[1] + .03, dist=28, incl=52, giro=545),
        dict(t=UN1 - 2.4, u=.66, v=.46, dist=56, incl=58, giro=556),
        dict(t=UN1, u=.62, v=.52, dist=68, incl=60, giro=562)]                                 # sale al papel: mapa original opaco
EST4 = ["«un volcán en medio» → el volcán ARDE: luz naranja, onda y ceniza que sube del centro del cráter → principio 1",
        "«devilsaurios… patrullan» → 3 élites del juego se despliegan del mapa en el círculo del volcán → principio 2",
        "«tú los sigues» → el jugador (modelo del juego) recorre el círculo detrás de los devilsaurios → principio 2",
        "«veinte por ciento extra de daño» → el aro de los élites late en rojo con «+20 % DAÑO» sobre el cráter → principio 7",
        "«pegado a la pared de roca» → una línea marrón dibuja la pared de roca justo detrás del refugio → principio 3"]
toma("ung_1", UN0, UN1, c4, cam4, sol=[-35, 72, 25], desenfoque=8, focoRango=.2, estrella=EST4,
     anclas=dict(volcan=[*VOLC, 2.0], refugio=[*REFU, 2.0], cuero=[*PIL4, 2.0], crater=[*VOLC, 6.0], silithus=[*SILI, 1.0],
                 tanaris=[*TAN, 1.0], devilsaurio=[*CAIDA, 1.5]))
HUECOS["ung_1"] = [[round(tPat - .4, 2), round(tSuyo + .5, 2), "devilsaurios élite patrullando el cráter de Un'Goro"],
                   [round(tCae + .1, 2), round(tPri + .5, 2), "pelea y desuello de un devilsaurio (Un'Goro)"]]
json.dump(HUECOS, open(os.path.join(AQUI, "huecos_clip.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
for n, (a, b) in LISTA.items():
    print(f"{n:10s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")
