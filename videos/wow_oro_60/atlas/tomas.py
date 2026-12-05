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
json.dump(HUECOS, open(os.path.join(AQUI, "huecos_clip.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("huecos para clips:", HUECOS["sil_1"])

json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
for n, (a, b) in LISTA.items():
    print(f"{n:10s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")
