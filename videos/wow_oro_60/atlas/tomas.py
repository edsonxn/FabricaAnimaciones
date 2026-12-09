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
ESC = {e["id"]: (e["inicio"] if "inicio" in e else e["t0"], e["fin"] if "fin" in e else e["t1"]) for e in TL["escenas"]}   # 8-dic: bordes de toma = bordes de escena (no a mano)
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
        if c.get("anims"):
            c["anims"] = [[round(x[0] - g0, 3), *x[1:]] for x in c["anims"]]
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
g0, g1 = ESC["sil_1"][0], ESC["sil_1"][1]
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
S0, S1 = ESC["sil_3"][0], ESC["sil_3"][1]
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
UN0, UN1 = ESC["ung_1"][0], ESC["ung_1"][1]
UV = W
(UX0, UY0), (UX1, UY1) = RZM["zonas"]["ungoro"]["rect"]


def MU(fu, fv):
    x, y = UX0 + fu * (UX1 - UX0), UY0 + fv * (UY1 - UY0)
    return [round((x - SX0) / (SX1 - SX0), 4), round((y - SY0) / (SY1 - SY0), 4)]


tFa4, tCr4, tNE, tSi4, tOe, tTa = (UV("ung_1_0", "Farmeo"), UV("ung_1_0", "crater"), UV("ung_1_0", "noreste"), UV("ung_1_0", "Silithus"),
                                   UV("ung_1_0", "oeste"), UV("ung_1_0", "Tanaris"))
tSel, tVol, tFau = UV("ung_1_0", "selva"), UV("ung_1_0", "volcan"), UV("ung_1_0", "fauna")
tDev, tCin, tPat, tSuyo = UV("ung_1_1", "demosaurios"), UV("ung_1_1", "cincuenta"), UV("ung_1_1", "patrullan"), UV("ung_1_1", "suyo")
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
c4.append(LET(tCin - .1, tSuyo + .3, VOLC, "ÉLITES 54 - 56", sub="demosaurios", dy=7.6, px=30))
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
c4 += [LET(tTre4 - .05, tCin4 + 1.3, PIL4, "x 30 / h", sub="Cuero de demosaurio", dy=5.0),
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

# ======================================================================= fer_1 · FERALAS: La Masacre (Eldre'Thalas), brujos 55-57
# Papel oeste_kalimdor (costa oeste con mar rayado) + losa de Feralas con su mapa M. Dirección por frase (★ = improvisado de la voz):
#  «Feralas está en la costa oeste de Kalimdor, al norte de Silithus y sur de Desolace» → la cámara ENTRA DESDE EL MAR (bajo, de oeste a
#    este), olas de luz azul besan la costa y la losa de Feralas sube; letreros DESOLACE (norte) y flecha al sur hacia Silithus
#  «bosque húmedo, árboles enormes» → el bosque del bioma crece en la losa + bruma húmeda · «en medio de todo, La Masacre» → onda dorada
#  «las ruinas de la antigua ciudad élfica, partida en tres alas» → ★ un aro dorado se PARTE en tres arcos de color (Este, Oeste, Norte),
#    cada uno con su letrero y su farol · «cada ala… llenarte o vaciarte la bolsa» → monedas y bolsa vacía latiendo
#  «Farmeo 5: La Masacre Este para brujos» → la cámara baja al ala Este, el aro Este brilla en púrpura de brujo
#  HUECO 1 (brujo limpiando) · «sátiros e imps» → sátiros e imps del juego se despliegan del mapa en el ala Este
#  «17 telas viles y 200+ runicas por hora, ~27 de oro» → láminas de tela cayendo en pilas con su cifra + monedas
#  «no convierte al brujo en la mejor clase… caso de clase… no medido» → ★ la cifra «27» se tacha y queda «SIN MEDIR EN FOREVER»
#  «vuelas al puesto de tu facción en Feralas» → dos vuelos: Mojache (Horda, rojo) y Plumaluna (Alianza, azul) · «caminas hasta las ruinas»
#    → las dos rutas se trazan hacia La Masacre y el grunt camina la de la Horda · HUECO 2 (entrada a las ruinas)
#  «tope de cinco mazmorras por hora» → cinco sellos en fila «5 / h» · «cada reinicio cuenta» → La Masacre late; la cámara sale al papel.
FR0, FR1 = ESC["fer_1"][0], ESC["fer_1"][1] - .5
(FX0, FY0), (FX1, FY1) = RZM["zonas"]["feralas"]["rect"]
(OX0, OY0), (OX1, OY1) = RECTS["oeste_kalimdor"]["rect"]


def MF(fu, fv):
    """fracción (x/100, y/100) del mapa M de Feralas → u,v del papel oeste_kalimdor."""
    x, y = FX0 + fu * (FX1 - FX0), FY0 + fv * (FY1 - FY0)
    return [round((x - OX0) / (OX1 - OX0), 4), round((y - OY0) / (OY1 - OY0), 4)]


f_fer, f_cos, f_oes, f_kal = (W("fer_1_0", "Feralas"), W("fer_1_0", "costa"), W("fer_1_0", "oeste"), W("fer_1_0", "Kalimdor"))
f_nor, f_sil, f_sur, f_des = W("fer_1_0", "norte"), W("fer_1_0", "Silithus"), W("fer_1_0", "sur"), W("fer_1_0", "Desolace")
f_bos, f_arb, f_eno, f_mas = W("fer_1_0", "bosque"), W("fer_1_0", "arboles"), W("fer_1_0", "enormes"), W("fer_1_0", "masacre")
f_ruin, f_eld, f_tres, f_este, f_oeste, f_norte, f_bols = (W("fer_1_1", "ruinas"), W("fer_1_1", "Eldre'Thalas"), W("fer_1_1", "tres"),
                                                          W("fer_1_1", "este"), W("fer_1_1", "oeste"), W("fer_1_1", "norte"), W("fer_1_1", "bolsa"))
f_cada, f_llen = W("fer_1_1", "cada"), W("fer_1_1", "llenarte")
f_farm, f_mas2, f_este2, f_bru, f_orig = (W("fer_1_2", "Farmeo"), W("fer_1_2", "Masacre"), W("fer_1_2", "Este"), W("fer_1_2", "brujos"),
                                          W("fer_1_2", "original"))
f_55, f_limp, f_sat, f_imp = W("fer_1_2", "cincuenta"), W("fer_1_2", "limpiaba"), W("fer_1_2", "satiros"), W("fer_1_2", "imps")
f_17, f_viles, f_200, f_run, f_hora, f_27, f_oro, f_vend = (W("fer_1_3", "diecisiete"), W("fer_1_3", "viles"), W("fer_1_3", "doscientos"),
                                                            W("fer_1_3", "runicas"), W("fer_1_3", "hora"), W("fer_1_3", "veintisiete"),
                                                            W("fer_1_3", "oro"), W("fer_1_3", "vendes"))
f_27b, f_mej, f_caso, f_area, f_for, f_med = (W("fer_1_4", "veintisiete"), W("fer_1_4", "mejor"), W("fer_1_4", "caso"), W("fer_1_4", "area"),
                                              W("fer_1_4", "Forever"), W("fer_1_4", "medido"))
f_vue, f_pue, f_fac, f_fer2, f_cam, f_rui2, f_cin, f_maz, f_rei = (W("fer_1_5", "vuelas"), W("fer_1_5", "puesto"), W("fer_1_5", "faccion"),
                                                                  W("fer_1_5", "Feralas"), W("fer_1_5", "caminas"), W("fer_1_5", "ruinas"),
                                                                  W("fer_1_5", "cinco"), W("fer_1_5", "mazmorras"), W("fer_1_5", "reinicio"))

MASA0, MOJA0, PLUM0 = MF(.620, .333), MF(.752, .438), MF(.311, .446)
losaF, POLF = ZONA("oeste_kalimdor", "feralas", [(f_fer - .4, None)], puntos=[MASA0, MOJA0, PLUM0])
MASA, MOJA, PLUM = (adentro(POLF, p) for p in (MASA0, MOJA0, PLUM0))
losaF[0].update(brillo="#7fe0a0", brilloAncho=2.4)
ALA_E, ALA_O, ALA_N = off(MASA, 4.2, 1.2), off(MASA, -4.2, 1.2), off(MASA, 0, -4.4)
COSTA = [.17, .62]                                       # costa oeste de Feralas (papel)
MAR = [.05, .62]
VERDE_F, AZUL_F, MORADO_F = "#7fe0a0", "#6ab8ff", "#b46aff"

cf = [PAPEL("oeste_kalimdor")] + losaF
# «costa oeste de Kalimdor»: olas de luz azul que llegan a la costa desde el mar (la cámara entra por ahí)
for i in range(3):
    t = f_cos - .4 + i * .55
    cf += [dict(tipo="nova", u=MAR[0] + .05 * i, v=MAR[1] + .06 * (i - 1), radio=9 + 2 * i, t0=t, t1=t + 1.8, cada=2.0, color=AZUL_F, intensidad=12)]
cf += [LET(f_cos - .1, f_oes + 1.6, COSTA, "COSTA OESTE", sub="Kalimdor", dy=6.0, px=30),
       dict(tipo="luz", color="#9ad0ff", xyz=xyz(COSTA, 3.0), dist=22, decae=1.2,
            intensidad=[[f_fer - .4, 0], [f_cos + .2, 16], [f_sil, 16], [f_sil + 1.0, 0]])]
# «norte de Silithus, sur de Desolace»: letrero arriba (Desolace) y flecha que baja a Silithus
DESO, SILI_F = [.42, .22], [.46, .985]
cf += [LET(f_des - .3, f_bos - .3, DESO, "DESOLACE", sub="al norte", dy=4.6, px=26),
       flecha(MASA, off(SILI_F, 0, -1.0), f_sil - .3, "#ffd27a", dur=1.3, ancho=1.0, arco=3.0, curva=.1, op=[[f_bos - .1, 1], [f_bos + .6, 0]]),
       LET(f_sil - .2, f_bos - .3, off(SILI_F, 0, -2.5), "SILITHUS", sub="al sur", dy=4.2, px=26)]
# «bosque húmedo, árboles enormes»: el bioma crece en la losa (sin tapar La Masacre) + bruma húmeda
HUE = [[round(MASA[0] + 5.6 * math.cos(a) / 100, 4), round(MASA[1] + 5.6 * math.sin(a) / D_S, 4)] for a in [i * math.pi / 6 for i in range(12)]]
cf += [dict(tipo="arboles", poligono=POLF, huecos=[HUE], n=130, tam=.75, semilla=31, color="#2f7a3a", crecer=[f_bos - .1, f_eno + 1.0],
            op=[[f_bos - .2, 0], [f_bos, 1], [f_este - .4, 1], [f_este + .8, .55], [FR1 - 3, .55], [FR1 - 1, 0]]),
       dict(tipo="niebla", n=22, poligono=POLF, color="#bfe4d0", tam=10, alto=2.0, deriva=[.0015, -.001], semilla=9,
            op=[[f_bos, 0], [f_arb, .4], [f_este - .6, .4], [f_este + .6, 0]]),
       polvo(f_bos, 1.4, poligono=POLF, n=50, trozos=0, tam=1.6, vel=.8, sube=.5, color="#cfe8d4", semilla=211)]
# «en medio de todo, La Masacre»: onda dorada + sello
cf += [dict(tipo="nova", u=MASA[0], v=MASA[1], radio=9, t0=f_mas - .1, t1=f_mas + 1.3, cada=2.0, color=ORO, intensidad=18),
       dict(tipo="sello", u=MASA[0], v=MASA[1], radio=6.4, color=ORO, t0=f_mas - .1, dur=.7, gira=3, semilla=17,
            op=[[f_mas - .15, 0], [f_mas - .1, 1], [f_tres + .5, 1], [f_tres + 1.1, 0]]),
       LET(f_mas, f_ruin + 2.0, MASA, "LA MASACRE", sub="Eldre'Thalas", dy=7.0, px=32)]
# ★ «partida en tres alas»: el aro se PARTE en tres arcos (E morado, O verde, N azul) con su letrero y farol
cf.append(dict(tipo="sello", u=MASA[0], v=MASA[1], radio=6.4, color=ORO, t0=f_tres - .15, dur=.5, gira=-2, semilla=18,
               estrella=True,
               op=[[f_tres - .2, 0], [f_tres - .15, 1], [f_este - .1, 1], [f_este + .3, 0]]))
for ala, col, t, nom, sem in ((ALA_E, MORADO_F, f_este, "ALA ESTE", 41), (ALA_O, VERDE_F, f_oeste, "ALA OESTE", 42), (ALA_N, AZUL_F, f_norte, "ALA NORTE", 43)):
    cf += [dict(tipo="sello", u=ala[0], v=ala[1], radio=2.5, color=col, t0=t - .1, dur=.6, gira=3, semilla=sem,
                op=[[t - .15, 0], [t - .1, 1], [FR1 - 4, 1], [FR1 - 2, 0]]),
           dict(tipo="nova", u=ala[0], v=ala[1], radio=4.0, t0=t - .05, t1=t + 1.2, cada=2.0, color=col, intensidad=18),
           dict(tipo="modelo", gltf=CANDELABRO, u=ala[0], v=ala[1], alto=2.2, t0=t, t1=FR1 - 3, dy=0, entra="escala", mancha=False),
           LET(t - .05, t + 1.9, ala, nom, dy=4.6, px=26)]
# «llenarte o vaciarte la bolsa»: monedas que brotan y una bolsa que late
cf += [dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=ALA_E[0], v=ALA_E[1], ancho=1.8, giro=0, t0=f_llen - .1, dur=.5,
            alto=3.6, dy=.2, borde="#c9a24a", op=[[f_llen - .15, 0], [f_llen, 1], [f_farm - .1, 1], [f_farm + .4, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_bag_10"), u=ALA_O[0], v=ALA_O[1], ancho=2.0, giro=-6, t0=f_bols - .5, dur=.5,
            alto=3.6, dy=.2, borde="#c9a24a", op=[[f_bols - .55, 0], [f_bols - .5, 1], [f_farm - .1, 1], [f_farm + .4, 0]]),
       polvo(f_llen, .6, u=ALA_E[0], v=ALA_E[1], radio=.008, n=14, trozos=0, tam=.6, vel=.6, sube=.5, color=ORO, semilla=221)]
# «Farmeo 5: La Masacre Este para brujos»: el ala Este late en púrpura de brujo
cf += [dict(tipo="luz", color=MORADO_F, xyz=xyz(ALA_E, 3.0), dist=12, decae=1.3,
            intensidad=[[f_este2 - .2, 0], [f_este2 + .4, 22], [f_orig, 22], [f_limp + 3.2, 12], [f_cin - .5, 12], [f_cin + .3, 0]]),
       dict(tipo="nova", u=ALA_E[0], v=ALA_E[1], radio=5.0, t0=f_este2, t1=f_bru + 1.6, cada=1.0, color=MORADO_F, intensidad=22),
       LET(f_bru - .1, f_55 - .1, ALA_E, "BRUJO", sub="La Masacre Este", dy=6.6, px=30),
       LET(f_orig, f_55 - .1, off(ALA_E, 0, 3), "JUEGO ORIGINAL", dy=5.0, px=24),
       LET(f_55 - .05, f_limp + 1.2, ALA_E, "NIVEL 55 - 57", sub="limpia sátiros e imps", dy=6.6, px=30),
       dict(tipo="nova", u=ALA_E[0], v=ALA_E[1], radio=3.0, t0=f_orig + .2, t1=f_orig + 1.0, cada=2.0, color=MORADO_F, intensidad=26),
       dict(tipo="nova", u=ALA_E[0], v=ALA_E[1], radio=3.0, t0=f_limp, t1=f_limp + 1.0, cada=2.0, color=MORADO_F, intensidad=26)]
# ★ «satiros e imps»: sátiros e imps del juego se despliegan del mapa en el ala Este
PSAT = [off(ALA_E, -2.4, 1.6), off(ALA_E, 2.2, 2.0), off(ALA_E, 0.6, -2.4)]
PIMP = [off(ALA_E, 3.6, -.4), off(ALA_E, -3.6, -1.2)]
for k, p in enumerate(PSAT):
    t = f_sat + .05 + k * .18
    cf.append(dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/satiro.png", u=p[0], v=p[1], alto=3.4, t0=t, t1=f_cin - .2,
                   elev=[[t, 0], [t + .55, 1]], sale=[[0, 0]], op=[[t, 1], [f_cin - .8, 1], [f_cin - .2, 0]], dy=.03, semilla=600 + k,
                   **({"estrella": True} if k == 0 else {})))
for k, p in enumerate(PIMP):
    t = f_imp + .05 + k * .18
    cf.append(dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/imp.png", u=p[0], v=p[1], alto=2.6, t0=t, t1=f_cin - .2,
                   elev=[[t, 0], [t + .55, 1]], sale=[[0, 0]], op=[[t, 1], [f_cin - .8, 1], [f_cin - .2, 0]], dy=.03, semilla=620 + k))
cf.append(polvo(f_sat, .7, u=ALA_E[0], v=ALA_E[1], radio=.012, n=30, trozos=8, tam=1.0, vel=1.0, sube=.8, color="#6a2a8a", semilla=231))
# «17 telas viles, 200+ rúnicas, ~27 de oro»: láminas de tela cayendo en dos pilas + monedas
PIL_V, PIL_R = off(ALA_E, -2.2, 6.4), off(ALA_E, 2.4, 6.4)
for j in range(4):
    cf += [dict(tipo="lamina", imagen=icono_grande("inv_fabric_felcloth_ebon"), u=PIL_V[0], v=PIL_V[1], ancho=1.7, giro=j * 6 - 9,
                t0=f_17 - .1 + j * .2, dur=.5, alto=1.0 + j * .5, dy=.2, borde="#8a5acc", op=[[f_run + .2, 1], [f_run + .9, 0]]),
           polvo(f_17 - .1 + j * .2, .3, u=PIL_V[0], v=PIL_V[1], radio=.007, n=8, trozos=0, tam=.5, vel=.5, sube=.4, color="#b490e0", semilla=240 + j)]
    cf += [dict(tipo="lamina", imagen=icono_grande("inv_fabric_purplefire_01"), u=PIL_R[0], v=PIL_R[1], ancho=1.7, giro=j * 6 - 9,
                t0=f_200 - .1 + j * .12, dur=.5, alto=1.0 + j * .5, dy=.2, borde="#c9a24a", op=[[f_oro + .8, 1], [f_oro + 1.4, 0]]),
           polvo(f_200 - .1 + j * .12, .3, u=PIL_R[0], v=PIL_R[1], radio=.007, n=8, trozos=0, tam=.5, vel=.5, sube=.4, color="#e0b0a0", semilla=250 + j)]
cf += [LET(f_17 - .1, f_200 + .4, PIL_V, "x 17 / h", sub="Tela vil", dy=5.6, px=28),
       LET(f_200 - .05, f_oro + 1.0, PIL_R, "200+ / h", sub="Tela rúnica", dy=5.6, px=28),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=off(ALA_E, 0, 10)[0], v=off(ALA_E, 0, 10)[1], ancho=2.0, giro=0,
            t0=f_27 - .1, dur=.6, alto=2.4, dy=.25, borde="#c9a24a", op=[[f_27b + 1.6, 1], [f_27b + 2.2, 0]]),
       LET(f_27 - .1, f_27b + 1.6, off(ALA_E, 0, 10), "~27 de oro / h", sub="estimación, juego original", dy=5.8, px=28)]
cf += [dict(tipo="nova", u=PIL_R[0], v=PIL_R[1], radio=3.0, t0=f_oro - .1, t1=f_oro + .9, cada=2.0, color=ORO, intensidad=22),
       flecha(PIL_R, off(ALA_E, 0, 10), f_vend - .1, "#ffd27a", dur=1.2, ancho=1.0, arco=3.0, curva=.1, op=[[f_27b + .3, 1], [f_27b + 1.0, 0]]),
       dict(tipo="sello", u=off(ALA_E, 0, 10)[0], v=off(ALA_E, 0, 10)[1], radio=1.8, color=ROJO, t0=f_27b - .1, dur=.5, gira=3, semilla=62,
            op=[[f_27b - .15, 0], [f_27b - .1, 1], [f_27b + 1.2, 1], [f_27b + 1.8, 0]]),
       LET(f_27b + 1.3, f_mej + .9, ALA_E, "¿LA MEJOR CLASE?", dy=7.2, px=28),
       dict(tipo="nova", u=ALA_E[0], v=ALA_E[1], radio=4.0, t0=f_27b + 1.5, t1=f_27b + 2.3, cada=2.0, color=ROJO, intensidad=20)]
# ★ «no convierte al brujo en la mejor clase… no medido en Forever»: el sello dorado se tacha en rojo y queda «SIN MEDIR»
cf += [dict(tipo="sello", u=ALA_E[0], v=ALA_E[1], radio=3.6, color=ROJO, t0=f_mej - .1, dur=.6, gira=-3, semilla=61,
            estrella=True,
            op=[[f_mej - .15, 0], [f_mej - .1, 1], [f_vue - .6, 1], [f_vue + .2, 0]]),
       LET(f_caso - .1, f_for - .1, ALA_E, "CASO DE CLASE", sub="cualquier clase con daño de área", dy=7.2, px=28),
       LET(f_for, f_vue - .2, ALA_E, "SIN MEDIR EN FOREVER", dy=7.2, px=28)]
# «vuelas al puesto de tu facción en Feralas, caminas hasta las ruinas»: Mojache (Horda) y Plumaluna (Alianza)
cf += [dict(tipo="sello", u=MOJA[0], v=MOJA[1], radio=1.9, color=ROJO, t0=f_pue - .1, dur=.6, gira=3, semilla=71,
            op=[[f_pue - .15, 0], [f_pue - .1, 1], [FR1 - 3, 1], [FR1 - 1.4, 0]]),
       dict(tipo="sello", u=PLUM[0], v=PLUM[1], radio=1.9, color=AZUL_F, t0=f_pue - .1, dur=.6, gira=-3, semilla=72,
            op=[[f_pue - .15, 0], [f_pue - .1, 1], [FR1 - 3, 1], [FR1 - 1.4, 0]]),
       dict(tipo="nova", u=MOJA[0], v=MOJA[1], radio=3.4, t0=f_fac - .1, t1=f_fac + 1.1, cada=2.0, color=ROJO, intensidad=16),
       dict(tipo="nova", u=PLUM[0], v=PLUM[1], radio=3.4, t0=f_fac - .1, t1=f_fac + 1.1, cada=2.0, color=AZUL_F, intensidad=16),
       flecha([.02, .45], PLUM, f_vue - .1, "#bfe4ff", dur=1.3, ancho=1.0, arco=4.0, curva=.1, op=[[f_cam + .4, 1], [f_cam + 1.0, 0]]),
       flecha([.98, .55], MOJA, f_vue - .1, "#ffb0a0", dur=1.3, ancho=1.0, arco=4.0, curva=-.1, op=[[f_cam + .4, 1], [f_cam + 1.0, 0]]),
       LET(f_pue, f_fer2 + 1.2, MOJA, "MOJACHE", sub="Horda", dy=4.4, px=24),
       LET(f_pue, f_fer2 + 1.2, PLUM, "PLUMALUNA", sub="Alianza", dy=4.4, px=24)]
RU_H = [MOJA, adentro(POLF, off(MOJA, -3, -3.5)), adentro(POLF, off(MASA, 5.5, 5)), ALA_E]
RU_A = [PLUM, adentro(POLF, off(PLUM, 3.5, -3)), adentro(POLF, off(MASA, -5.5, 5)), ALA_O]
CAM_T = f_cam - .05
cf += [dict(tipo="ruta", ruta=RU_H, t0=CAM_T, dur=2.4, color=ROJO, borde="#3a0a08", ancho=.34, guion=1.0, hueco=.55, dy=.12,
            op=[[CAM_T - .05, 1], [FR1 - 3, 1], [FR1 - 1.4, 0]]),
       dict(tipo="ruta", ruta=RU_A, t0=CAM_T, dur=2.4, color=AZUL_F, borde="#0a1a3a", ancho=.34, guion=1.0, hueco=.55, dy=.12,
            op=[[CAM_T - .05, 1], [FR1 - 3, 1], [FR1 - 1.4, 0]]),
       dict(tipo="huellas", ruta=RU_H, t0=CAM_T + .2, dur=2.6, tam=.7, paso=.7, lado=.2, color="#3a2412", fresca=.5, dy=.08,
            op=[[CAM_T, 1], [f_cin - .2, 1], [f_cin + .6, 0]]),
       dict(tipo="modelo", gltf=GRUNT, u=RU_H[0][0], v=RU_H[0][1], alto=1.5, anim="Run", t0=CAM_T, t1=CAM_T + 2.6, entra="escala",
            camina=[[CAM_T + i * 2.4 / 3, u, v] for i, (u, v) in enumerate(RU_H)])]
# «tope de cinco mazmorras por hora»: cinco sellos en fila «5 / h» + «cada reinicio cuenta»
FILA = [off(MASA, -6 + 3 * i, 9.5) for i in range(5)]
for i, p in enumerate(FILA):
    t = f_cin + i * .22
    cf += [dict(tipo="sello", u=p[0], v=p[1], radio=1.05, color=ORO, t0=t, dur=.5, gira=3, semilla=700 + i,
                op=[[t - .05, 0], [t, 1], [FR1 - 1.8, 1], [FR1 - .6, 0]]),
           polvo(t, .35, u=p[0], v=p[1], radio=.006, n=8, trozos=0, tam=.5, vel=.5, sube=.4, color=ORO, semilla=720 + i)]
cf += [LET(f_cin - .1, f_rei + .2, off(MASA, 0, 9.5), "TOPE: 5 MAZMORRAS / HORA", dy=4.6, px=26),
       dict(tipo="nova", u=MASA[0], v=MASA[1], radio=7.0, t0=f_rei, t1=FR1 - 1.2, cada=.9, color=ORO, intensidad=20)]

tFin = FR1
camf = [dict(t=FR0, u=.02, v=.60, dist=46, incl=62, giro=84),                                    # EN EL MAR, mirando al este
        dict(t=f_cos + .4, u=.10, v=.60, dist=38, incl=58, giro=92),                            # entra por la costa
        dict(t=f_kal + .6, u=.20, v=.56, dist=44, incl=56, giro=100),
        dict(t=f_des + 1.0, u=.34, v=.46, dist=52, incl=58, giro=112),                          # sube a ver Silithus / Desolace
        dict(t=f_bos + .8, u=.40, v=.55, dist=36, incl=52, giro=130),                           # bosque
        dict(t=f_mas + .6, u=MASA[0] - .04, v=MASA[1] + .04, dist=26, incl=50, giro=150),      # La Masacre
        dict(t=f_tres + .3, u=MASA[0], v=MASA[1] + .01, dist=22, incl=52, giro=168),            # tres alas
        dict(t=f_llen + .2, u=MASA[0] - .01, v=MASA[1] + .02, dist=24, incl=48, giro=190),
        dict(t=f_este2 + .5, u=ALA_E[0], v=ALA_E[1] + .02, dist=18, incl=44, giro=214),         # ala Este
        dict(t=f_sat + .5, u=ALA_E[0] + .005, v=ALA_E[1] + .03, dist=16, incl=42, giro=236),
        dict(t=f_17 + .4, u=off(ALA_E, 0, 3.5)[0], v=off(ALA_E, 0, 3.5)[1], dist=20, incl=48, giro=252),   # las pilas
        dict(t=f_27 + .5, u=off(ALA_E, 0, 5)[0], v=off(ALA_E, 0, 5)[1], dist=24, incl=52, giro=268),
        dict(t=f_mej + .5, u=ALA_E[0], v=ALA_E[1] + .02, dist=20, incl=48, giro=282),
        dict(t=f_pue + .3, u=MASA[0] + .02, v=MASA[1] + .04, dist=40, incl=56, giro=292),       # los dos puestos
        dict(t=f_cam + .7, u=MASA[0] + .02, v=MASA[1] + .06, dist=34, incl=54, giro=302),
        dict(t=f_cin + .4, u=MASA[0], v=MASA[1] + .06, dist=24, incl=48, giro=316),
        dict(t=f_rei + .4, u=MASA[0], v=MASA[1] + .04, dist=26, incl=50, giro=328),
        dict(t=FR1 - 2.4, u=.52, v=.50, dist=54, incl=58, giro=338),
        dict(t=FR1, u=.50, v=.56, dist=66, incl=60, giro=344)]                                    # sale al papel
EST_F = ["«partida en tres alas» → el aro de La Masacre se parte en tres sellos de color: Este, Oeste y Norte, cada uno con su farol → principio 2 (el sustantivo se vuelve objeto)",
         "«sátiros e imps» → 3 sátiros y 2 imps del juego (Wildspawn) se despliegan del mapa en el ala Este → principio 2",
         "«no lo ha medido nadie» → el aro del brujo se tacha en rojo y el letrero pasa a «SIN MEDIR EN FOREVER» → principio 7"]
toma("fer_1", FR0, FR1, cf, camf, sol=[-35, 72, 25], desenfoque=8, focoRango=.2, estrella=EST_F,
     anclas=dict(feralas=[*MASA, 4.0], masacre=[*MASA, 2.0], mojache=[*MOJA, 1.0], plumaluna=[*PLUM, 1.0], ala_este=[*ALA_E, 1.5]))
HUECOS["fer_1"] = [[round(f_limp - .2, 2), round(f_limp + 3.4, 2), "brujo limpiando sátiros e imps con daño de área en La Masacre Este (Eldre'Thalas)"],
                   [round(f_rui2 + .1, 2), round(f_rui2 + 3.6, 2), "grupo entrando a las ruinas de Eldre'Thalas (La Masacre), Feralas"]]
json.dump(HUECOS, open(os.path.join(AQUI, "huecos_clip.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ======================================================================= tue_1 · LA MISIÓN DE PIX XIZZIX: Feralas → Baldíos → Trinquete → barco → Bahía del Botín
# Papel mundo_sur (Kalimdor + mar + Reinos del Este, sur) y TRES losas (Feralas, Baldíos, Vega de Tuercespina): es el ALEJAMIENTO LARGO
# de la serie (la cámara cruza el mar), sin el orbitar de las otras tomas. Dirección por frase (★ = improvisado de la voz):
#  «misión semanal de La Masacre… empieza al otro lado del mar» → la cámara arranca sobre Feralas (La Masacre late) y SE ALEJA hasta
#    ver Kalimdor + mar + Reinos del Este; ★ olas de luz azul recorren el mar entre los dos continentes
#  «Pix Xizzix, Bahía del Botín, extremo sur de la Vega de Tuercespina» → la losa de Tuercespina sube en el otro continente; Pix (npc
#    real 121329) se despliega del mapa con su letrero «PIX XIZZIX» · «puerto goblin» → faroles en la bahía
#  «la ruta: Feralas → Baldíos → Trinquete → barco → Bahía» → la ruta dorada se TRAZA tramo por tramo con la voz (vuelo, camino, mar);
#    ★ el barco = un marinero del juego navega la ruta de mar dejando una estela de olas
#  «hablas con Pix, aceptas, vuelves por el mismo camino» → la misión (pergamino) se estampa; la ruta de regreso en azul
#  «logística goblin» → sello goblin (engranaje) · «limpiar las tres alas de La Masacre en grupo de cinco» → la cámara salta a Feralas:
#    tres sellos (E/O/N) y cinco sellos de grupo
#  «Bolsa Undermine… pepita, gema, collar, anillo» → la bolsa del juego se abre y suelta sus 4 objetos (íconos reales) uno por uno
#  «todo se vende, una vez por semana» → monedas y un calendario de 7 puntos que se enciende uno · ★ «el reinicio semanal se la lleva» →
#    el pergamino de Pix se rompe en ceniza roja y Pix se da la vuelta sin despedirse.
TU0, TU1 = ESC["tue_1"][0] - .5, ESC["tue_1"][1] - 1.0
MS = "mundo_sur"
(MSX0, MSY0), (MSX1, MSY1) = RECTS[MS]["rect"]


def PM(zona, fu, fv):
    """fracción (x/100, y/100) del mapa M de la zona → u,v del papel mundo_sur."""
    (a, b), (c, d) = RZM["zonas"][zona]["rect"]
    x, y = a + fu * (c - a), b + fv * (d - b)
    return [round((x - MSX0) / (MSX1 - MSX0), 4), round((y - MSY0) / (MSY1 - MSY0), 4)]


u_far, u_far2, u_for, u_mis, u_sem, u_mas, u_cur, u_emp, u_fer, u_otro, u_mar = (
    W("tue_1_0", "Farmeo"), W("tue_1_0", "nuevo"), W("tue_1_0", "Forever"), W("tue_1_0", "mision"), W("tue_1_0", "semanal"),
    W("tue_1_0", "masacre"), W("tue_1_0", "curioso"), W("tue_1_0", "empieza"), W("tue_1_0", "Feralas"), W("tue_1_0", "otro"),
    W("tue_1_0", "mar"))
u_pix, u_bah, u_bot, u_pue, u_gob, u_ext, u_veg, u_tue, u_rei, u_est = (
    W("tue_1_1", "Pix"), W("tue_1_1", "bahia"), W("tue_1_1", "Botin"), W("tue_1_1", "puerto"), W("tue_1_1", "goblin"),
    W("tue_1_1", "extremo"), W("tue_1_1", "Vega"), W("tue_1_1", "Tuercespina"), W("tue_1_1", "reinos"), W("tue_1_1", "este"))
u_rut, u_fe3, u_vue, u_bal, u_baj, u_pu3, u_tri, u_tom, u_bar, u_cru, u_mar3, u_bah3, u_bot3 = (
    W("tue_1_2", "ruta"), W("tue_1_2", "Feralas"), W("tue_1_2", "vuelas"), W("tue_1_2", "Baldios"), W("tue_1_2", "bajas"),
    W("tue_1_2", "puerto"), W("tue_1_2", "Trinquete"), W("tue_1_2", "tomas"), W("tue_1_2", "barco"), W("tue_1_2", "cruza"),
    W("tue_1_2", "mar"), W("tue_1_2", "bahia"), W("tue_1_2", "Botin"))
u_hab, u_pix4, u_ace, u_mis4, u_vuel, u_mism, u_via, u_reg, u_bien, u_log = (
    W("tue_1_3", "hablas"), W("tue_1_3", "Pix"), W("tue_1_3", "aceptas"), W("tue_1_3", "mision"), W("tue_1_3", "vuelves"),
    W("tue_1_3", "mismo"), W("tue_1_3", "viaje"), W("tue_1_3", "regreso"), W("tue_1_3", "bienvenido"), W("tue_1_3", "logistica"))
u_tar, u_lim, u_alas, u_mas5, u_gru, u_cin = (W("tue_1_4", "tarea"), W("tue_1_4", "limpiar"), W("tue_1_4", "alas"),
                                              W("tue_1_4", "masacre"), W("tue_1_4", "grupo"), W("tue_1_4", "cinco"))
u_rec, u_bol, u_und, u_pep, u_gem, u_col, u_ani = (W("tue_1_5", "recompensa"), W("tue_1_5", "bolsa"), W("tue_1_5", "undermine"),
                                                   W("tue_1_5", "pepita"), W("tue_1_5", "gema"), W("tue_1_5", "collar"),
                                                   W("tue_1_5", "anillo"))
u_ven, u_cif, u_oro6, u_vez, u_sem6, u_sin, u_nor = (W("tue_1_6", "vende"), W("tue_1_6", "cifra"), W("tue_1_6", "oro"),
                                                     W("tue_1_6", "vez"), W("tue_1_6", "semana"), W("tue_1_6", "quitarle"),
                                                     W("tue_1_6", "normal"))
u_avi, u_mis7, u_ter, u_bor, u_rei7, u_ace7, u_dej, u_rei8, u_lle, u_pix7, u_des = (
    W("tue_1_7", "aviso"), W("tue_1_7", "misiones"), W("tue_1_7", "termines"), W("tue_1_7", "borran"), W("tue_1_7", "reinicio"),
    W("tue_1_7", "aceptas"), W("tue_1_7", "dejas"), W("tue_1_7", "reinicio", 1), W("tue_1_7", "lleva"), W("tue_1_7", "Pix", 1),
    W("tue_1_7", "despide"))

MASA_T, MOJA_T = PM("feralas", .620, .333), PM("feralas", .752, .438)
CRUCE0, TRINQ0, BOTIN0 = PM("baldios", .521, .306), PM("baldios", .622, .379), PM("tuercespina", .272, .756)
losaTF, POLTF = ZONA(MS, "feralas", [(u_far - .3, None)], puntos=[MASA_T, MOJA_T])
losaTB, POLTB = ZONA(MS, "baldios", [(u_bal - .6, u_bar + .5)], puntos=[CRUCE0, TRINQ0])
losaTT, POLTT = ZONA(MS, "tuercespina", [(u_pix - .6, None)], puntos=[BOTIN0])
MASA_T, MOJA_T = adentro(POLTF, MASA_T), adentro(POLTF, MOJA_T)
CRUCE, TRINQ, BOTIN = adentro(POLTB, CRUCE0), adentro(POLTB, TRINQ0), adentro(POLTT, BOTIN0)
losaTF[0].update(brillo="#7fe0a0", brilloAncho=2.4)
losaTB[0].update(brillo="#e0c070", brilloAncho=2.4)
losaTT[0].update(brillo="#ffb04a", brilloAncho=2.4)
AZ_T, OR_T = "#6ab8ff", ORO
# ruta de mar: Trinquete → alta mar → Bahía del Botín (por el mar entre los continentes)
MAR_R = [TRINQ, [.31, .34], [.40, .48], [.52, .60], [.64, .72], [.74, .80], [.79, .85], BOTIN]
PIX_P = off(BOTIN, -1.0, -3.0)

ct = [PAPEL(MS)] + losaTF + losaTB + losaTT
# «empieza al otro lado del mar»: La Masacre late en Feralas; ★ olas de luz azul cruzan el mar de un continente al otro
ct += [dict(tipo="nova", u=MASA_T[0], v=MASA_T[1], radio=4.0, t0=u_mas - .1, t1=u_mas + 1.4, cada=1.2, color=OR_T, intensidad=18),
       dict(tipo="sello", u=MASA_T[0], v=MASA_T[1], radio=2.6, color=OR_T, t0=u_mas - .1, dur=.6, gira=3, semilla=17,
            op=[[u_mas - .15, 0], [u_mas - .1, 1], [u_bah + .4, 1], [u_bah + 1.1, 0]]),
       LET(u_mas, u_fer + 1.6, MASA_T, "LA MASACRE", sub="Feralas", dy=5.2, px=28),
       LET(u_emp, u_otro + .4, off(MASA_T, 8, 4), "EMPIEZA AQUI", dy=4.6, px=26)]
for i in range(5):
    t = u_otro - .2 + i * .5
    p = [round(.26 + .09 * i, 3), round(.34 + .09 * i, 3)]
    ct.append(dict(tipo="nova", u=p[0], v=p[1], radio=6.5, t0=t, t1=t + 1.4, cada=2.0, color=AZ_T, intensidad=14,
                   **({"estrella": True} if i == 0 else {})))
ct.append(LET(u_mar - .2, u_pix - .5, [.50, .56], "EL MAR", sub="al otro lado: Reinos del Este", dy=5.0, px=26))
# «Pix Xizzix, Bahía del Botín… extremo sur de la Vega de Tuercespina»: Pix se despliega del mapa; faroles del puerto
ct += [dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/pix.png", u=PIX_P[0], v=PIX_P[1], alto=3.6, t0=u_pix, t1=u_dej + 3.0,
            elev=[[u_pix, 0], [u_pix + .55, 1]], sale=[[0, 0]], op=[[u_pix, 1], [u_des + .6, 1], [u_des + 1.3, 0]], dy=.03, semilla=800),
       LET(u_pix - .05, u_bah + 1.8, PIX_P, "PIX XIZZIX", sub="Bahía del Botín", dy=6.0, px=28),
       dict(tipo="sello", u=BOTIN[0], v=BOTIN[1], radio=1.5, color=OR_T, t0=u_bah - .1, dur=.6, gira=-4, semilla=12,
            op=[[u_bah - .15, 0], [u_bah - .1, 1], [TU1 - 3, 1], [TU1 - 1.4, 0]]),
       dict(tipo="nova", u=BOTIN[0], v=BOTIN[1], radio=3.2, t0=u_bah, t1=u_bah + 1.2, cada=2.0, color=OR_T, intensidad=18),
       dict(tipo="luces", ruta=[off(BOTIN, 2.4 * math.cos(a), 1.8 * math.sin(a)) for a in [i * math.pi / 6 for i in range(13)]], paso=1.0,
            t0=u_pue - .1, dur=1.3, tam=.8, op=[[u_pue - .2, 1], [u_rut - .3, 1], [u_rut + .4, 0]]),
       LET(u_ext, u_tue + 1.4, off(BOTIN, 0, 5.2), "VEGA DE TUERCESPINA", sub="extremo sur", dy=4.0, px=24),
       LET(u_rei, u_est + 1.2, [.80, .70], "REINOS DEL ESTE", dy=5.0, px=26)]
# «la ruta»: tramo por tramo con la voz. Vuelo Feralas → Baldíos · camino → Trinquete · barco → Bahía
T_V, T_C, T_B = u_vue - .1, u_baj - .1, u_tom - .1
ct += [flecha(MOJA_T, CRUCE, T_V, "#ffd27a", dur=1.4, ancho=1.1, arco=5.0, curva=.1, op=[[u_baj + .4, 1], [u_baj + 1.2, 0]]),
       dict(tipo="sello", u=CRUCE[0], v=CRUCE[1], radio=1.5, color=OR_T, t0=u_bal - .1, dur=.5, gira=3, semilla=21,
            op=[[u_bal - .15, 0], [u_bal - .1, 1], [u_vuel + 1.0, 1], [u_vuel + 1.8, 0]]),
       LET(u_bal, u_pu3 + .4, CRUCE, "BALDIOS", sub="El Cruce", dy=4.4, px=24),
       dict(tipo="ruta", ruta=[CRUCE, adentro(POLTB, off(CRUCE, 1.6, 1.4)), TRINQ], t0=T_C, dur=1.0, color=OR_T, borde="#3a2508", ancho=.30,
            guion=1.0, hueco=.55, dy=.12, op=[[T_C - .05, 1], [u_vuel + 1.0, 1], [u_vuel + 1.8, 0]]),
       dict(tipo="sello", u=TRINQ[0], v=TRINQ[1], radio=1.5, color=OR_T, t0=u_tri - .1, dur=.5, gira=-3, semilla=22,
            op=[[u_tri - .15, 0], [u_tri - .1, 1], [u_vuel + 1.0, 1], [u_vuel + 1.8, 0]]),
       LET(u_pu3, u_bar + 1.0, TRINQ, "TRINQUETE", sub="puerto", dy=4.4, px=24),
       dict(tipo="ruta", ruta=MAR_R, t0=T_B, dur=u_bah3 - T_B + .9, color="#8ad0ff", borde="#0a2a4a", ancho=.34, guion=1.0, hueco=.6, dy=.12,
            op=[[T_B - .05, 1], [u_vuel + 1.0, 1], [u_vuel + 1.8, 0]]),
       dict(tipo="huellas", ruta=MAR_R, t0=T_B + .1, dur=round(u_bah3 - T_B + .9, 3), tam=.9, paso=.9, lado=0, color="#e8f4ff", fresca=.8, dy=.1,
            op=[[T_B, 1], [u_vuel + 1.0, 1], [u_vuel + 1.8, 0]]),
       LET(u_tom, u_bar + 1.8, [.48, .55], "BARCO", sub="Trinquete → Bahía del Botín", dy=5.0, px=26)]
# ★ el barco: un marinero del juego salta de ola en ola por la ruta de mar (cada parada dura lo que tarda la voz en cruzarla)
NM = len(MAR_R)
for i, (a_, b_) in enumerate(MAR_R):
    ta = T_B + .3 + i * (u_bah3 + .6 - T_B - .3) / (NM - 1)
    tb = ta + (u_bah3 + .6 - T_B - .3) / (NM - 1) + .15
    ct.append(dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/marinero.png", u=a_, v=b_, alto=3.0, t0=ta, t1=tb,
                   elev=[[ta, 0], [ta + .35, 1]], sale=[[0, 0]], op=[[ta, 1], [tb - .2, 1], [tb, 0]], dy=.03, semilla=801 + i,
                   **({"estrella": True} if i == 0 else {})))
    ct.append(dict(tipo="nova", u=a_, v=b_, radio=2.6, t0=ta, t1=ta + .9, cada=2.0, color="#8ad0ff", intensidad=14))
# «hablas con Pix, aceptas la misión»: pergamino que se estampa · «vuelves por el mismo camino»: ruta de regreso en azul
PERG = off(PIX_P, 3.4, 0)
ct += [dict(tipo="nova", u=PIX_P[0], v=PIX_P[1], radio=2.6, t0=u_hab, t1=u_hab + 1.0, cada=2.0, color=OR_T, intensidad=16),
       dict(tipo="lamina", imagen=icono_grande("inv_scroll_03"), u=PERG[0], v=PERG[1], ancho=2.0, giro=-6, t0=u_ace - .1, dur=.5, alto=3.4,
            dy=.2, borde="#c9a24a", op=[[u_ace - .15, 0], [u_ace - .1, 1], [u_bol - .3, 1], [u_bol + .3, 0]]),
       LET(u_ace, u_mis4 + 1.2, PERG, "MISION ACEPTADA", dy=5.6, px=26),
       dict(tipo="ruta", ruta=list(reversed(MAR_R)), t0=u_vuel - .1, dur=2.4, color="#6ab8ff", borde="#0a1a3a", ancho=.30, guion=1.0, hueco=.55,
            dy=.1, op=[[u_vuel - .15, 1], [u_alas, 1], [u_alas + .6, 0]]),
       flecha(BOTIN, TRINQ, u_mism, "#bfe4ff", dur=1.6, ancho=1.0, arco=6.0, curva=.1, op=[[u_via + 1.0, 1], [u_via + 1.8, 0]]),
       LET(u_via, u_reg + 1.2, [.52, .60], "VIAJE DE VUELTA", dy=4.6, px=24),
       dict(tipo="sello", u=BOTIN[0], v=BOTIN[1], radio=3.2, color="#6ad06a", t0=u_log - .05, dur=.7, gira=-3, semilla=33,
            op=[[u_log - .1, 0], [u_log - .05, 1], [u_tar + .2, 1], [u_tar + .9, 0]]),
       LET(u_log, u_tar + .6, BOTIN, "LOGISTICA GOBLIN", dy=6.4, px=28)]
# «limpiar las tres alas de La Masacre en grupo de cinco»: tres sellos (E/O/N) + cinco sellos de grupo
ALAS_T = [off(MASA_T, 1.8, .5), off(MASA_T, -1.8, .5), off(MASA_T, 0, -1.8)]
for i, (p, col) in enumerate(zip(ALAS_T, ("#b46aff", "#7fe0a0", "#6ab8ff"))):
    t = u_alas - .1 + i * .3
    ct += [dict(tipo="sello", u=p[0], v=p[1], radio=1.2, color=col, t0=t, dur=.5, gira=3, semilla=40 + i,
                op=[[t - .05, 0], [t, 1], [u_rec - .2, 1], [u_rec + .5, 0]]),
           dict(tipo="nova", u=p[0], v=p[1], radio=2.0, t0=t, t1=t + 1.0, cada=2.0, color=col, intensidad=18)]
for i in range(5):
    p = off(MASA_T, -3.6 + 1.8 * i, 4.2)
    t = u_gru - .1 + i * .08
    ct.append(dict(tipo="sello", u=p[0], v=p[1], radio=.55, color=OR_T, t0=t, dur=.4, gira=3, semilla=50 + i,
                   op=[[t - .05, 0], [t, 1], [u_rec - .2, 1], [u_rec + .5, 0]]))
ct.append(LET(u_lim, u_cin + 1.0, MASA_T, "3 ALAS · GRUPO DE 5", sub="La Masacre", dy=5.4, px=26))
# «Bolsa Undermine… pepita, gema, collar, anillo»: la bolsa del juego suelta sus 4 objetos uno por uno
BOLSA = off(BOTIN, -1.0, -6.5)
OBJ = [("inv_ore_gold_01", "PEPITA DE ORO", u_pep, "#e0b84a"), ("inv_misc_gem_crystal_01", "GEMA DE CUARZO", u_gem, "#bfe4ff"),
       ("inv_jewelry_necklace_04", "COLLAR DE PLATA", u_col, "#d0d8e0"), ("inv_jewelry_ring_03", "ANILLO DE ORO", u_ani, "#e0b84a")]
ct += [dict(tipo="lamina", imagen=icono_grande("inv_misc_bag_10"), u=BOLSA[0], v=BOLSA[1], ancho=2.6, giro=0, t0=u_bol - .2, dur=.6, alto=3.8,
            dy=.25, borde="#c9a24a", op=[[u_bol - .25, 0], [u_bol - .2, 1], [u_ven + 2.6, 1], [u_ven + 3.2, 0]]),
       LET(u_bol - .1, u_und + 1.6, BOLSA, "BOLSA UNDERMINE", dy=7.2, px=28),
       dict(tipo="nova", u=BOLSA[0], v=BOLSA[1], radio=3.0, t0=u_und, t1=u_und + 1.2, cada=2.0, color=OR_T, intensidad=20)]
for i, (ico, nom, t, col) in enumerate(OBJ):
    p = off(BOLSA, -4.2 + 2.8 * i, 3.0)
    ct += [dict(tipo="lamina", imagen=icono_grande(ico), u=p[0], v=p[1], ancho=1.7, giro=i * 5 - 8, t0=t - .1, dur=.5, alto=2.8 + (i % 2) * .6,
                dy=.2, borde=col, op=[[t - .15, 0], [t - .1, 1], [u_ven + 2.6, 1], [u_ven + 3.2, 0]]),
           polvo(t - .1, .4, u=p[0], v=p[1], radio=.007, n=10, trozos=0, tam=.5, vel=.5, sube=.4, color=col, semilla=860 + i),
           LET(t - .05, t + 1.5, p, nom, dy=5.0 + (i % 2) * .8, px=22)]
# «todo se vende… una vez por semana»: monedas y calendario de 7 puntos que se encienden uno a uno
CAL = off(BOLSA, 0, 7.0)
ct.append(dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=CAL[0], v=CAL[1], ancho=2.0, giro=0, t0=u_ven - .1, dur=.5, alto=2.6,
               dy=.25, borde="#c9a24a", op=[[u_ven - .15, 0], [u_ven - .1, 1], [u_avi - .3, 1], [u_avi + .3, 0]]))
for i in range(7):
    p = off(CAL, -4.5 + 1.5 * i, 2.4)
    t = u_oro6 + i * .17
    col = ROJO if i == 6 else OR_T
    ct.append(dict(tipo="sello", u=p[0], v=p[1], radio=.5, color=col, t0=t, dur=.35, gira=3, semilla=900 + i,
                   op=[[t - .05, 0], [t, 1], [u_avi - .3, 1], [u_avi + .3, 0]]))
ct += [LET(u_cif, u_sin + .8, CAL, "1 VEZ POR SEMANA", sub="sin cifra fija", dy=5.6, px=26),
       LET(u_sin, u_nor + 1.0, off(CAL, 0, 5), "SIN QUITARLE NADA AL FARMEO", dy=4.2, px=22)]
# ★ «el reinicio semanal se la lleva… Pix ni se despide»: el pergamino de Pix se rompe en ceniza roja y Pix se desvanece
PERG2 = off(PIX_P, 3.4, 1.0)
ct += [dict(tipo="lamina", imagen=icono_grande("inv_scroll_03"), u=PERG2[0], v=PERG2[1], ancho=2.0, giro=-6, t0=u_mis7 - .1, dur=.5, alto=3.2,
            dy=.2, borde="#c9a24a", op=[[u_mis7 - .15, 0], [u_mis7 - .1, 1], [u_rei8 + 1.0, 1], [u_rei8 + 1.6, 0]]),
       LET(u_ter, u_bor + 1.2, PERG2, "SIN TERMINAR", dy=5.6, px=26),
       dict(tipo="nova", u=PERG2[0], v=PERG2[1], radio=3.4, t0=u_rei7, t1=u_rei7 + 1.2, cada=.9, color=ROJO, intensidad=24,
            estrella=True),
       dict(tipo="sello", u=BOTIN[0], v=BOTIN[1], radio=4.2, color=ROJO, t0=u_rei7 - .1, dur=.6, gira=-3, semilla=95,
            op=[[u_rei7 - .15, 0], [u_rei7 - .1, 1], [u_lle + 1.2, 1], [u_lle + 1.8, 0]]),
       LET(u_rei7 - .05, u_ace7 + .6, BOTIN, "REINICIO SEMANAL", dy=7.0, px=30),
       polvo(u_lle - .3, 1.3, u=PERG2[0], v=PERG2[1], radio=.012, n=50, trozos=12, tam=1.2, vel=1.2, sube=1.0, color="#7a1a10", semilla=91),
       LET(u_lle, u_des + .6, off(PERG2, 0, 3), "SE LA LLEVA", dy=5.0, px=26)]

camt = [dict(t=TU0, u=MASA_T[0] + .02, v=MASA_T[1] - .01, dist=30, incl=56, giro=270),                 # sobre Feralas
        dict(t=u_mas + .5, u=MASA_T[0] + .03, v=MASA_T[1], dist=26, incl=50, giro=262),
        dict(t=u_emp + .3, u=MASA_T[0] + .08, v=MASA_T[1] + .02, dist=34, incl=54, giro=256),
        dict(t=u_mar + .8, u=.44, v=.56, dist=60, incl=66, giro=248),                                  # alejamiento: se ven los dos continentes
        dict(t=u_pix + .6, u=.64, v=.68, dist=50, incl=62, giro=240),
        dict(t=u_bah + .7, u=BOTIN[0] - .02, v=BOTIN[1] - .03, dist=26, incl=50, giro=232),            # Pix en la bahía
        dict(t=u_ext + .5, u=BOTIN[0] - .04, v=BOTIN[1] - .06, dist=34, incl=52, giro=228),
        dict(t=u_est + .8, u=.54, v=.58, dist=62, incl=68, giro=222),                                  # todo el sur: Kalimdor y Reinos del Este
        dict(t=u_rut + .3, u=.26, v=.42, dist=62, incl=56, giro=214),                                   # arranca la ruta
        dict(t=u_vue + .6, u=.22, v=.36, dist=44, incl=54, giro=206),                                   # vuelo a Baldíos
        dict(t=u_pu3 + .4, u=TRINQ[0] + .04, v=TRINQ[1] + .04, dist=40, incl=54, giro=198),
        dict(t=u_bar + .6, u=.46, v=.54, dist=54, incl=62, giro=190),                                   # barco cruzando el mar
        dict(t=u_bah3 + .6, u=.66, v=.72, dist=44, incl=54, giro=182),
        dict(t=u_hab + .5, u=BOTIN[0] - .02, v=BOTIN[1] - .04, dist=22, incl=48, giro=174),            # hablas con Pix
        dict(t=u_vuel + .8, u=.54, v=.58, dist=58, incl=66, giro=166),
        dict(t=u_log + .4, u=.42, v=.52, dist=60, incl=66, giro=160),
        dict(t=u_tar + .6, u=MASA_T[0] + .03, v=MASA_T[1] + .02, dist=30, incl=52, giro=152),          # salto a Feralas
        dict(t=u_alas + .5, u=MASA_T[0] + .01, v=MASA_T[1] + .03, dist=22, incl=50, giro=146),
        dict(t=u_rec + .5, u=BOLSA[0] + .03, v=BOLSA[1] - .02, dist=62, incl=56, giro=138),            # viaja de vuelta a la bahía
        dict(t=u_und + .5, u=BOLSA[0], v=BOLSA[1] - .01, dist=22, incl=50, giro=130),                  # la bolsa
        dict(t=u_col + .3, u=BOLSA[0] + .01, v=BOLSA[1], dist=20, incl=48, giro=124),
        dict(t=u_ven + .6, u=CAL[0], v=CAL[1], dist=24, incl=50, giro=118),
        dict(t=u_vez + .5, u=CAL[0], v=CAL[1] - .01, dist=22, incl=48, giro=112),
        dict(t=u_avi + .6, u=PERG2[0], v=PERG2[1] + .01, dist=20, incl=46, giro=106),              # el aviso
        dict(t=u_rei7 + .5, u=BOTIN[0], v=BOTIN[1] - .02, dist=24, incl=48, giro=100),
        dict(t=u_lle + .5, u=PERG2[0], v=PERG2[1], dist=22, incl=48, giro=96),
        dict(t=TU1 - 2.6, u=.50, v=.56, dist=58, incl=64, giro=92),
        dict(t=TU1, u=.50, v=.56, dist=60, incl=66, giro=90)]                                          # sale al papel
EST_T = ["«al otro lado del mar» → olas de luz azul cruzan el mar de Kalimdor a los Reinos del Este mientras la cámara se aleja → principio 2",
         "«tomas el barco» → un marinero del juego navega la ruta de mar dejando estela de olas, de Trinquete a Bahía del Botín → principio 2",
         "«el reinicio se la lleva» → el pergamino de Pix se rompe en ceniza roja bajo un aro de «REINICIO SEMANAL» → principio 7"]
toma("tue_1", TU0, TU1, ct, camt, sol=[-35, 72, 25], desenfoque=8, focoRango=.2, estrella=EST_T,
     anclas=dict(masacre=[*MASA_T, 1.0], pix=[*PIX_P, 1.5], botin=[*BOTIN, 1.5], trinquete=[*TRINQ, 1.0], bolsa=[*BOLSA, 1.5]))
HUECOS["tue_1"] = [[round(u_hab - .2, 2), round(u_hab + 3.6, 2), "hablar con Pix Xizzix en Bahía del Botín y aceptar la misión semanal"],
                   [round(u_bar + .1, 2), round(u_bar + 3.9, 2), "el barco de Trinquete a Bahía del Botín cruzando el mar"]]
json.dump(HUECOS, open(os.path.join(AQUI, "huecos_clip.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ======================================================================= cuna_1 · CUNA DEL INVIERNO: sables de escarcha y osos Dientepiedra (nivel 56-60, desuello 280+)
# Papel cuna_norte (la esquina noreste de Kalimdor, mapa M del continente) + losa de Cuna del Invierno. Dirección por frase (★ = improvisado de la voz):
#  «Volvemos a Kalimdor, arriba del todo… norte nevado… esquina noreste, justo encima de Frondavil» → la cámara DESCIENDE desde muy alto
#    sobre el borde norte del continente, con NIEVE cayendo en todo el papel; la losa de Cuna del Invierno sube con glow azul hielo;
#    letreros KALIMDOR / NORESTE y, arriba, FRONDAVIL con flecha hacia la losa («encima de»)
#  «Vista Eterna, pueblo goblin en medio de la nieve» → vuelo (flecha) hasta Vista Eterna, sello + faroles + nova
#  ★ «caminando por el túnel de los furbolgs desde Frondavil» → boca de cueva con gorros de nieve en el túnel de Frondavil y una fila de
#    zarpas de furbolg que baja por el valle hasta Vista Eterna (el túnel se enciende en azul)
#  HUECO 1 (Vista Eterna volando) · «Farmeo 7: sables de escarcha y osos Dientepiedra, 56-60» → sables y osos del juego salen del mapa; sellos 56-60
#  «desuello 280+» → tijera/cuero: lámina de cuero que se desuella · «Cuero de sable, ~21/h, ~30 cuero basto, ~9 de oro» → láminas + cifras
#  «osos… cuero de oso de guerra… ~7 de oro/h, sin medir en Forever» → mismas láminas con cifras más bajas; sello «SIN MEDIR»
#  ★ «vuelta larga por los valles nevados… desollando… vuelves al pueblo cada vez que se llenan las bolsas» → ruta que rodea Vista Eterna
#    mientras la cámara ORBITA una vuelta entera; en cada parada se desuella una pieza de cuero y la bolsa del pueblo va llenándose
CU0, CU1 = ESC["cuna_1"][0], ESC["cuna_1"][1] - .5
(CX0, CY0), (CX1, CY1) = RZM["zonas"]["cuna_invierno"]["rect"]
(PX0, PY0), (PX1, PY1) = RECTS["cuna_norte"]["rect"]


def MC(fu, fv):
    """fracción (x/100, y/100) del mapa M de Cuna del Invierno → u,v del papel cuna_norte."""
    x, y = CX0 + fu * (CX1 - CX0), CY0 + fv * (CY1 - CY0)
    return [round((x - PX0) / (PX1 - PX0), 4), round((y - PY0) / (PY1 - PY0), 4)]


c_vol, c_kal, c_arr, c_cuna, c_inv, c_nor, c_nev, c_con, c_esq, c_noreste, c_enc, c_fron = (
    W("cuna_1_0", "Volvemos"), W("cuna_1_0", "Kalimdor"), W("cuna_1_0", "arriba"), W("cuna_1_0", "Cuna"), W("cuna_1_0", "Invierno"),
    W("cuna_1_0", "norte"), W("cuna_1_0", "nevado"), W("cuna_1_0", "continente"), W("cuna_1_0", "esquina"), W("cuna_1_0", "noreste"),
    W("cuna_1_0", "encima"), W("cuna_1_0", "Frondavil"))
c_lle, c_vola, c_vista, c_pueb, c_gob, c_nie, c_cam, c_tun, c_fur, c_desde, c_caminar, c_miren, c_raro = (
    W("cuna_1_1", "llega"), W("cuna_1_1", "volando"), W("cuna_1_1", "Vista"), W("cuna_1_1", "pueblo"), W("cuna_1_1", "goblin"),
    W("cuna_1_1", "nieve"), W("cuna_1_1", "caminando"), W("cuna_1_1", "tunel"), W("cuna_1_1", "furbolgs"), W("cuna_1_1", "desde"),
    W("cuna_1_1", "caminar"), W("cuna_1_1", "miren"), W("cuna_1_1", "raro"))
c_farm, c_siete, c_sabl, c_esc, c_osos, c_dien, c_niv, c_56, c_60, c_desu, c_200, c_80 = (
    W("cuna_1_2", "Farmeo"), W("cuna_1_2", "siete"), W("cuna_1_2", "sables"), W("cuna_1_2", "escarcha"), W("cuna_1_2", "osos"),
    W("cuna_1_2", "Dientepiedra"), W("cuna_1_2", "nivel"), W("cuna_1_2", "cincuenta"), W("cuna_1_2", "sesenta"), W("cuna_1_2", "desuello"),
    W("cuna_1_2", "doscientos"), W("cuna_1_2", "ochenta"))
d_sab, d_cue, d_21, d_hor, d_ori, d_30, d_cb, d_bas, d_ven, d_9, d_oro = (
    W("cuna_1_3", "sables"), W("cuna_1_3", "Cuero"), W("cuna_1_3", "veintiuno"), W("cuna_1_3", "hora"), W("cuna_1_3", "original"),
    W("cuna_1_3", "treintena"), W("cuna_1_3", "Cuero", 1), W("cuna_1_3", "basto"), W("cuna_1_3", "Vendido"), W("cuna_1_3", "nueve"),
    W("cuna_1_3", "oro"))
e_osos, e_cue, e_gue, e_bas, e_alg, e_7, e_oro, e_hor, e_med, e_for = (
    W("cuna_1_4", "osos"), W("cuna_1_4", "Cuero"), W("cuna_1_4", "guerra"), W("cuna_1_4", "basto"), W("cuna_1_4", "Algo"),
    W("cuna_1_4", "siete"), W("cuna_1_4", "oro"), W("cuna_1_4", "hora"), W("cuna_1_4", "medir"), W("cuna_1_4", "Forever"))
g_ruta, g_vuelta, g_larga, g_valles, g_nev, g_alr, g_vista, g_desol, g_vuelves, g_pueblo, g_bolsas, g_llen = (
    W("cuna_1_5", "ruta"), W("cuna_1_5", "vuelta"), W("cuna_1_5", "larga"), W("cuna_1_5", "valles"), W("cuna_1_5", "nevados"),
    W("cuna_1_5", "alrededor"), W("cuna_1_5", "Vista"), W("cuna_1_5", "desollando"), W("cuna_1_5", "vuelves"), W("cuna_1_5", "pueblo"),
    W("cuna_1_5", "bolsas"), W("cuna_1_5", "llenan"))

VE0, EF0, TU0_, SAB0, OSO0 = MC(.612, .382), MC(.512, .271), MC(.685, .061), MC(.40, .36), MC(.66, .60)
losaC, POLC = ZONA("cuna_norte", "cuna_invierno", [(c_cuna - .4, None)], puntos=[VE0, EF0, TU0_, SAB0, OSO0])
VE, EF, TUN, SAB, OSO = (adentro(POLC, p) for p in (VE0, EF0, TU0_, SAB0, OSO0))
losaC[0].update(brillo="#9fd8ff", brilloAncho=2.4)
HIELO, AZUL_C, CUERO = "#bfe6ff", "#6ab8ff", "#c98a4a"
FRON = [TUN[0] + .02, 0.03]                                  # Frondavil queda fuera (al norte) de la losa: solo letrero
TURUTA = [TUN, adentro(POLC, off(TUN, -3.2, 5.5)), adentro(POLC, off(VE, 3.0, -9.0)), adentro(POLC, off(VE, 1.2, -3.0)), VE]
AREA = [[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0]]

cc = [PAPEL("cuna_norte")] + losaC
# NIEVE: copos sobre todo el papel desde el primer segundo (nieve en el norte) y más densa sobre la losa
cc += [dict(tipo="nieve", poligono=AREA, n=380, tam=.7, alto=12, vel=2.2, deriva=.6, color="#ffffff", t0=CU0, t1=CU1 - .8, opMax=.8, semilla=33),
       dict(tipo="nieve", poligono=POLC, n=420, tam=.55, alto=9, vel=2.0, deriva=.5, color="#ffffff", t0=c_cuna - .2, t1=CU1 - .8, opMax=.9, semilla=34)]
# «Volvemos a Kalimdor, arriba del todo»: letrero del continente + nova azul en el borde norte
cc += [LET(c_vol + .1, c_arr + 1.2, [.5, .62], "KALIMDOR", sub="arriba del todo", dy=6.0, px=34),
       dict(tipo="nova", u=.5, v=.14, radio=14, t0=c_arr, t1=c_arr + 1.6, cada=2.0, color=HIELO, intensidad=12),
       dict(tipo="luz", color="#aad8ff", xyz=xyz([.5, .35], 6.0), dist=40, decae=1.1,
            intensidad=[[CU0, 0], [c_kal + .2, 14], [c_noreste + 1.5, 14], [c_enc + .5, 6]])]
# «Cuna del Invierno, el norte nevado»: sello helado en el centro de la losa + letrero
CEN = MC(.50, .50)
cc += [dict(tipo="sello", u=CEN[0], v=CEN[1], radio=12, color=HIELO, t0=c_cuna - .1, dur=.8, gira=2, semilla=81,
            op=[[c_cuna - .15, 0], [c_cuna - .1, 1], [c_nor + .6, 1], [c_nor + 1.3, 0]]),
       dict(tipo="nova", u=CEN[0], v=CEN[1], radio=16, t0=c_cuna, t1=c_inv + 1.2, cada=2.0, color=AZUL_C, intensidad=16),
       LET(c_cuna - .1, c_nev + 1.2, CEN, "CUNA DEL INVIERNO", sub="Winterspring", dy=8.0, px=34)]
# «esquina noreste del continente»: flecha del continente a la esquina + letrero
NE = [.90, .06]
cc += [flecha([.52, .55], NE, c_esq - .1, "#bfe4ff", dur=1.4, ancho=1.0, arco=4.0, curva=.1, op=[[c_noreste + .8, 1], [c_noreste + 1.6, 0]]),
       LET(c_esq + .1, c_enc - .2, NE, "ESQUINA NORESTE", dy=4.4, px=26)]
# «justo encima de Frondavil»: letrero al norte de la losa + flecha hacia el túnel
cc += [LET(c_enc - .1, c_vista - .4 + 1.5, FRON, "FRONDAVIL", sub="justo debajo", dy=3.6, px=28),
       flecha(FRON, TUN, c_enc + .1, "#ffd27a", dur=1.1, ancho=1.0, arco=2.0, curva=.1, op=[[c_fron + 1.0, 1], [c_fron + 1.6, 0]]),
       dict(tipo="nova", u=FRON[0], v=FRON[1] + .01, radio=4.0, t0=c_fron - .1, t1=c_fron + 1.2, cada=2.0, color=HIELO, intensidad=18)]
# «Se llega volando a Vista Eterna, pueblo goblin»: flecha de vuelo del borde a Vista Eterna + sello + faroles + nova
cc += [flecha([.30, .10], VE, c_lle - .1, "#fff0b0", dur=1.6, ancho=1.2, arco=6.0, curva=-.12, op=[[c_vista + 1.0, 1], [c_vista + 1.8, 0]]),
       dict(tipo="sello", u=VE[0], v=VE[1], radio=2.6, color=ORO, t0=c_vista - .1, dur=.6, gira=3, semilla=91,
            op=[[c_vista - .15, 0], [c_vista - .1, 1], [CU1 - 8, 1], [CU1 - 6, 0]]),
       dict(tipo="nova", u=VE[0], v=VE[1], radio=4.6, t0=c_vista, t1=c_pueb + .8, cada=2.0, color=ORO, intensidad=20),
       dict(tipo="modelo", gltf=CANDELABRO, u=off(VE, -2.0, 1.4)[0], v=off(VE, -2.0, 1.4)[1], alto=1.8, t0=c_pueb, t1=CU1 - 4, dy=0,
            entra="escala", mancha=False),
       dict(tipo="modelo", gltf=CANDELABRO, u=off(VE, 2.0, 1.4)[0], v=off(VE, 2.0, 1.4)[1], alto=1.8, t0=c_gob, t1=CU1 - 4, dy=0,
            entra="escala", mancha=False),
       LET(c_vista - .1, c_nie + 1.4, VE, "VISTA ETERNA", sub="pueblo goblin", dy=5.6, px=30),
       polvo(c_gob, 1.2, u=VE[0], v=VE[1], radio=.01, n=24, trozos=0, tam=.9, vel=.6, sube=.6, color="#ffffff", semilla=261)]
# ★ «caminando por el túnel de los furbolgs desde Frondavil»: boca de cueva con nieve + zarpas de furbolg hasta el pueblo
cc += [dict(tipo="cueva", t0=c_tun - .4, color="#8fd0ff", op=[[c_miren + .6, 1], [c_raro + .8, 0]],
            boca=dict(u=TUN[0], v=TUN[1], dt=0, dur=.7, ancho=1.3, giro=170, roca="#5f6b7c", semilla=7), estrella=True),
       dict(tipo="zarpas", ruta=TURUTA, t0=c_fur - .1, dur=3.6, tam=.9, paso=1.0, color="#1a1a22", op=[[c_fur - .15, 1], [c_raro + 3.0, 1], [c_raro + 3.8, 0]]),
       LET(c_tun - .2, c_desde + 1.0, TUN, "TÚNEL DE LOS FURBOLGS", dy=5.2, px=26),
       LET(c_caminar - .1, c_raro + 1.0, off(TURUTA[2], 0, 0), "¿CAMINAR? SÍ, GRACIAS", dy=4.0, px=24),
       dict(tipo="nova", u=TUN[0], v=TUN[1], radio=3.2, t0=c_fur, t1=c_fur + 1.0, cada=2.0, color="#8fd0ff", intensidad=22)]
# «Farmeo número siete: sables de escarcha y osos Dientepiedra, nivel 56 a 60»
cc += [LET(c_farm - .1, c_sabl - .1, CEN, "FARMEO 7", sub="Cuna del Invierno", dy=8.0, px=34),
       dict(tipo="nova", u=SAB[0], v=SAB[1], radio=5.0, t0=c_sabl - .1, t1=c_sabl + 1.4, cada=2.0, color=AZUL_C, intensidad=20),
       LET(c_sabl - .1, c_osos - .2, SAB, "SABLES DE ESCARCHA", dy=5.0, px=26),
       dict(tipo="nova", u=OSO[0], v=OSO[1], radio=5.0, t0=c_osos - .1, t1=c_osos + 1.4, cada=2.0, color=ROJO, intensidad=18),
       LET(c_osos - .1, c_niv + .6, OSO, "OSOS DIENTEPIEDRA", dy=5.0, px=26),
       dict(tipo="sello", u=SAB[0], v=SAB[1], radio=2.6, color=AZUL_C, t0=c_niv - .1, dur=.6, gira=3, semilla=101,
            op=[[c_niv - .15, 0], [c_niv - .1, 1], [c_desu - .2, 1], [c_desu + .4, 0]]),
       dict(tipo="sello", u=OSO[0], v=OSO[1], radio=2.6, color=ROJO, t0=c_niv - .1, dur=.6, gira=-3, semilla=102,
            op=[[c_niv - .15, 0], [c_niv - .1, 1], [c_desu - .2, 1], [c_desu + .4, 0]]),
       LET(c_niv, c_desu - .2, off(SAB, 0, 4.5), "NIVEL 56 - 60", dy=6.0, px=30),
       dict(tipo="nova", u=OSO[0], v=OSO[1], radio=3.0, t0=c_60 - .3, t1=c_60 + .7, cada=2.0, color=ORO, intensidad=22)]
# los animales del juego (stand-in: sable de escarcha ×2, Ice Claw Bear ×2): salen del mapa
PSAB = [SAB, off(SAB, 3.0, 2.2), off(SAB, -2.6, 2.6)]
POSO = [OSO, off(OSO, -3.2, 2.0)]
for k, p in enumerate(PSAB):
    t = c_sabl + .1 + k * .2
    cc.append(dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/{'sable' if k % 2 == 0 else 'sable2'}.png", u=p[0], v=p[1], alto=3.4, t0=t, t1=CU1 - 10,
                   elev=[[t, 0], [t + .55, 1]], sale=[[0, 0]], op=[[t, 1], [CU1 - 12, 1], [CU1 - 10, 0]], dy=.03, semilla=800 + k))
for k, p in enumerate(POSO):
    t = c_osos + .1 + k * .2
    cc.append(dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/oso.png", u=p[0], v=p[1], alto=3.6, t0=t, t1=CU1 - 10,
                   elev=[[t, 0], [t + .55, 1]], sale=[[0, 0]], op=[[t, 1], [CU1 - 12, 1], [CU1 - 10, 0]], dy=.03, semilla=820 + k))
# «desuello de doscientos ochenta en adelante»: lámina de cuero que se desuella (crece) + cifra
DES = off(SAB, 0, -4.2)
cc += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_08"), u=DES[0], v=DES[1], ancho=2.0, giro=-6, t0=c_desu - .1, dur=.5,
            alto=3.4, dy=.2, borde="#c9a24a", op=[[c_desu - .15, 0], [c_desu, 1], [d_sab - .2, 1], [d_sab + .4, 0]]),
       LET(c_200 - .1, d_sab - .2, DES, "DESUELLO 280+", dy=6.4, px=30),
       dict(tipo="nova", u=DES[0], v=DES[1], radio=3.0, t0=c_200, t1=c_80 + .8, cada=2.0, color=CUERO, intensidad=20)]
# «Cuero de sable de escarcha ~21/h + una treintena de cuero basto, vendido ~9 de oro»
L_SAB, L_BAS = off(SAB, -3.4, 6.4), off(SAB, 3.4, 6.4)
for j in range(4):
    cc += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_05"), u=L_SAB[0], v=L_SAB[1], ancho=1.7, giro=j * 6 - 9,
                t0=d_cue - .1 + j * .2, dur=.5, alto=1.0 + j * .5, dy=.2, borde="#8ac0ff", op=[[d_ven - .2, 1], [d_ven + .5, 0]]),
           polvo(d_cue - .1 + j * .2, .3, u=L_SAB[0], v=L_SAB[1], radio=.007, n=8, trozos=0, tam=.5, vel=.5, sube=.4, color="#cfe8ff", semilla=270 + j)]
    cc += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_03"), u=L_BAS[0], v=L_BAS[1], ancho=1.7, giro=j * 6 - 9,
                t0=d_cb - .1 + j * .12, dur=.5, alto=1.0 + j * .5, dy=.2, borde="#c9a24a", op=[[d_ven - .2, 1], [d_ven + .5, 0]]),
           polvo(d_cb - .1 + j * .12, .3, u=L_BAS[0], v=L_BAS[1], radio=.007, n=8, trozos=0, tam=.5, vel=.5, sube=.4, color="#e0c8a0", semilla=280 + j)]
GAN = off(SAB, 0, 11)
cc += [LET(d_cue - .1, d_21 + 1.2, L_SAB, "CUERO DE SABLE", sub="de escarcha", dy=5.6, px=26),
       LET(d_21 - .05, d_ori + 1.0, L_SAB, "~21 / h", sub="juego original", dy=6.8, px=30),
       LET(d_30 - .1, d_ven - .1, L_BAS, "~30 CUERO BASTO", dy=5.6, px=26),
       flecha(L_BAS, GAN, d_ven - .1, "#ffd27a", dur=1.2, ancho=1.0, arco=3.0, curva=.1, op=[[d_9 + 1.0, 1], [d_9 + 1.6, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=GAN[0], v=GAN[1], ancho=2.0, giro=0, t0=d_9 - .1, dur=.6, alto=2.4, dy=.25,
            borde="#c9a24a", op=[[d_oro + 1.4, 1], [d_oro + 2.0, 0]]),
       LET(d_9 - .1, d_oro + 1.4, GAN, "~9 de oro", sub="vendido", dy=5.8, px=30),
       dict(tipo="nova", u=GAN[0], v=GAN[1], radio=3.0, t0=d_oro - .1, t1=d_oro + .9, cada=2.0, color=ORO, intensidad=22)]
# «Los osos dan cuero de oso de guerra y bastante cuero basto. ~7 de oro la hora, sin medir en Forever»
G_OSO, G_ORO = off(OSO, -3.4, 6.4), off(OSO, 3.4, 6.4)
for j in range(3):
    cc += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_08"), u=G_OSO[0], v=G_OSO[1], ancho=1.7, giro=j * 6 - 9,
                t0=e_cue - .1 + j * .2, dur=.5, alto=1.0 + j * .5, dy=.2, borde="#c98a4a", op=[[e_alg - .2, 1], [e_alg + .5, 0]]),
           polvo(e_cue - .1 + j * .2, .3, u=G_OSO[0], v=G_OSO[1], radio=.007, n=8, trozos=0, tam=.5, vel=.5, sube=.4, color="#e0b890", semilla=290 + j)]
cc += [LET(e_cue - .1, e_bas + 1.0, G_OSO, "CUERO DE OSO", sub="de guerra", dy=5.6, px=26),
       LET(e_bas - .1, e_alg + .2, G_ORO, "+ CUERO BASTO", dy=5.6, px=26),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_01"), u=G_ORO[0], v=G_ORO[1], ancho=1.8, giro=0, t0=e_7 - .1, dur=.6, alto=2.2, dy=.25,
            borde="#c9a24a", op=[[e_hor + 1.0, 1], [e_hor + 1.6, 0]]),
       LET(e_7 - .1, e_hor + 1.0, G_ORO, "~7 de oro / h", sub="estimación", dy=6.6, px=30),
       dict(tipo="sello", u=OSO[0], v=OSO[1], radio=3.4, color=ROJO, t0=e_med - .1, dur=.6, gira=-3, semilla=111,
            op=[[e_med - .15, 0], [e_med - .1, 1], [g_ruta - .6, 1], [g_ruta + .2, 0]]),
       LET(e_med - .1, g_ruta - .3, OSO, "SIN MEDIR EN FOREVER", dy=7.0, px=28),
       dict(tipo="nova", u=OSO[0], v=OSO[1], radio=4.0, t0=e_med + .3, t1=e_med + 1.2, cada=2.0, color=ROJO, intensidad=22)]
# ★ «una vuelta larga por los valles nevados alrededor de Vista Eterna, desollando… vuelves al pueblo cada vez que se llenan las bolsas»
VUE = [VE, off(VE, 7, -6), off(VE, -1, -11), off(VE, -9, -9), off(VE, -9, -1), off(VE, -3, 8), off(VE, 1, 18), off(VE, 2, 8), VE]
T_V = g_vuelta - .1
DUR_V = g_vuelves - g_vuelta + .1
cc += [dict(tipo="ruta", ruta=VUE, t0=T_V, dur=DUR_V, color="#7fd0ff", borde="#0a2038", ancho=.36, guion=1.0, hueco=.55, dy=.12, estrella=True,
            op=[[T_V - .05, 1], [CU1 - 3, 1], [CU1 - 1.4, 0]]),
       dict(tipo="huellas", ruta=VUE, t0=T_V + .2, dur=DUR_V, tam=.7, paso=.7, lado=.2, color="#3a2f26", fresca=.5, dy=.08,
            op=[[T_V, 1], [CU1 - 3, 1], [CU1 - 2, 0]]),
       dict(tipo="modelo", gltf=GRUNT, u=VUE[0][0], v=VUE[0][1], alto=1.5, anim="Run", t0=T_V, t1=T_V + DUR_V + .3, entra="escala",
            camina=[[T_V + i * DUR_V / (len(VUE) - 1), u, v] for i, (u, v) in enumerate(VUE)]),
       LET(g_ruta - .1, g_valles + .6, VE, "LA RUTA", sub="vuelta larga", dy=7.0, px=30),
       LET(g_valles - .1, g_alr + .6, VUE[4], "VALLES NEVADOS", dy=4.6, px=26)]
PARAD = [VUE[2], VUE[4], VUE[6]]
tpar = [g_desol - .2, g_desol + 1.5, g_desol + 3.1]
for k, (p, t) in enumerate(zip(PARAD, tpar)):
    cc += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_08" if k % 2 else "inv_misc_leatherscrap_05"), u=p[0], v=p[1], ancho=1.6, giro=k * 8 - 8,
                t0=t, dur=.5, alto=2.4, dy=.2, borde="#c9a24a", op=[[t + 1.2, 1], [t + 1.8, 0]]),
           dict(tipo="nova", u=p[0], v=p[1], radio=2.6, t0=t, t1=t + .9, cada=2.0, color=CUERO, intensidad=22),
           polvo(t, .4, u=p[0], v=p[1], radio=.007, n=10, trozos=0, tam=.5, vel=.5, sube=.4, color="#f0d8b0", semilla=300 + k)]
cc += [LET(g_desol - .1, g_vuelves - .2, PARAD[0], "DESOLLANDO", dy=4.4, px=26)]
# el pueblo recibe: bolsa que va llenándose (3 láminas crecientes) + letrero
BOL = off(VE, 0, -4.2)
cc += [dict(tipo="lamina", imagen=icono_grande("inv_misc_bag_10"), u=BOL[0], v=BOL[1], ancho=1.6 + .5 * j, giro=-4 + 4 * j, t0=t, dur=.5,
            alto=2.6 + .6 * j, dy=.22, borde="#c9a24a", **({"estrella": True} if j == 2 else {}), op=[[t + 1.3, 1], [t + 1.8, 0]] if j < 2 else [[CU1 - 3, 1], [CU1 - 1.4, 0]])
       for j, t in enumerate((g_desol + .3, g_desol + 1.9, g_bolsas - .4))]
cc += [LET(g_vuelves - .1, g_bolsas + 1.2, VE, "VUELVES AL PUEBLO", dy=6.0, px=28),
       LET(g_bolsas - .1, CU1 - 1.0, BOL, "BOLSAS LLENAS", sub="y a repetir", dy=5.0, px=26),
       dict(tipo="nova", u=VE[0], v=VE[1], radio=5.0, t0=g_vuelves, t1=CU1 - 1.6, cada=1.1, color=ORO, intensidad=20)]

tFin = CU1
camc = [dict(t=CU0, u=.52, v=.82, dist=72, incl=64, giro=8),                                     # desde muy alto, sobre el sur del papel
        dict(t=c_kal + .3, u=.50, v=.62, dist=66, incl=62, giro=14),
        dict(t=c_arr + .8, u=.50, v=.40, dist=56, incl=60, giro=22),                              # sube hacia el norte
        dict(t=c_cuna + .6, u=CEN[0], v=CEN[1], dist=44, incl=56, giro=34),                       # Cuna del Invierno
        dict(t=c_nev + .5, u=CEN[0] + .04, v=CEN[1] - .06, dist=40, incl=54, giro=44),
        dict(t=c_esq + .5, u=.74, v=.20, dist=38, incl=52, giro=58),                              # esquina noreste
        dict(t=c_fron + .4, u=TUN[0], v=TUN[1] + .03, dist=28, incl=50, giro=24),                 # sobre Frondavil
        dict(t=c_lle + .6, u=.54, v=.22, dist=30, incl=48, giro=-6),                              # vuelo
        dict(t=c_vista + .8, u=VE[0], v=VE[1] + .03, dist=20, incl=44, giro=-24),                 # Vista Eterna
        dict(t=c_nie + .6, u=VE[0] - .01, v=VE[1] + .02, dist=18, incl=42, giro=-40),
        dict(t=c_tun + .5, u=TUN[0] - .01, v=TUN[1] + .05, dist=22, incl=46, giro=-18),            # túnel
        dict(t=c_fur + 1.4, u=TURUTA[2][0], v=TURUTA[2][1], dist=24, incl=48, giro=10),            # zarpas
        dict(t=c_raro + .8, u=VE[0], v=VE[1] - .02, dist=22, incl=46, giro=30),
        dict(t=c_farm + .5, u=SAB[0] + .06, v=SAB[1] + .05, dist=38, incl=54, giro=52),            # farmeo
        dict(t=c_sabl + .6, u=SAB[0], v=SAB[1] + .02, dist=18, incl=44, giro=74),
        dict(t=c_osos + .6, u=OSO[0] - .02, v=OSO[1] - .01, dist=22, incl=48, giro=98),
        dict(t=c_desu + .6, u=DES[0], v=DES[1] + .03, dist=20, incl=46, giro=122),
        dict(t=d_cue + .8, u=SAB[0], v=SAB[1] + .07, dist=22, incl=48, giro=146),
        dict(t=d_9 + .6, u=GAN[0], v=GAN[1], dist=24, incl=50, giro=166),
        dict(t=e_cue + .8, u=OSO[0], v=OSO[1] + .06, dist=24, incl=50, giro=190),
        dict(t=e_med + .6, u=OSO[0], v=OSO[1], dist=26, incl=52, giro=206),
        dict(t=g_ruta + .2, u=VE[0] - .03, v=VE[1] + .06, dist=34, incl=56, giro=224),             # empieza la ORBITA completa alrededor de la ruta
        dict(t=g_valles + .6, u=VE[0] - .04, v=VE[1] + .06, dist=32, incl=54, giro=262),
        dict(t=g_desol + 1.0, u=VE[0] - .04, v=VE[1] + .06, dist=30, incl=52, giro=312),
        dict(t=g_desol + 2.6, u=VE[0] - .04, v=VE[1] + .06, dist=30, incl=52, giro=360),
        dict(t=g_vuelves + .6, u=VE[0], v=VE[1] + .02, dist=24, incl=48, giro=396),
        dict(t=CU1 - 2.0, u=.52, v=.46, dist=44, incl=56, giro=410),
        dict(t=CU1, u=.50, v=.50, dist=58, incl=60, giro=418)]
EST_C = ["«el túnel de los furbolgs desde Frondavil» → una boca de cueva con gorros de nieve brota en el túnel y una fila de zarpas de furbolg baja por el valle hasta Vista Eterna → principio 2 (el sustantivo se vuelve objeto)",
         "«una vuelta larga por los valles nevados» → la ruta rodea Vista Eterna y la cámara ORBITA una vuelta entera siguiendo al jugador, que desuella una pieza de cuero en cada parada → principio 4",
         "«vuelves al pueblo cada vez que se llenan las bolsas» → la bolsa de Vista Eterna crece en tres láminas, una por viaje → principio 7"]
toma("cuna_1", CU0, CU1, cc, camc, sol=[-35, 72, 25], desenfoque=8, focoRango=.2, estrella=EST_C,
     anclas=dict(cuna=[*CEN, 4.0], vista_eterna=[*VE, 2.0], tunel=[*TUN, 1.5], sables=[*SAB, 1.5], osos=[*OSO, 1.5]))
HUECOS["cuna_1"] = [[round(c_vista - .1, 2), round(c_vista + 3.5, 2), "volar a Vista Eterna (pueblo goblin) en Cuna del Invierno, nieve cayendo"],
                    [round(c_sabl - .3, 2), round(c_sabl + 3.7, 2), "jugador desollando sables de escarcha en Cuna del Invierno"]]
json.dump(HUECOS, open(os.path.join(AQUI, "huecos_clip.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ======================================================================= cuna_3 · CUNA DEL INVIERNO: furbolgs Winterfall (farmeo 8) y la Tela lunar de Vista Eterna (farmeo 9)
# Papel cuna_norte + losa de Cuna del Invierno, como cuna_1, pero con OTRA forma: cámara BAJA y LATERAL que viaja en travelling de
# oeste a este (sin descenso desde lo alto ni órbita), nieve SOLO sobre la losa, y la acción en los poblados furbolgs y dentro de
# Vista Eterna. Dirección por frase (★ = improvisado de la voz):
#  «la misma nieve» → copos solo sobre la losa · «furbolgs Winterfall» → un chamán Winterfall se despliega de pie en cada uno de los
#    3 poblados (Frostfire al oeste, campamento al sur del lago, poblado Winterfall junto a Vista Eterna; posiciones APROXIMADAS a
#    los íconos del mapa M: Frostfire Springs / Winterfall Post / Winterfall Village según las guías clásicas)
#  «Sueltan Firewater y E'ko» → brillo de botín en el poblado + láminas con los íconos del juego (inv_potion_92, inv_stone_01)
#  «grupos de banda las buscan» → fila de peones que marcha hacia el poblado Winterfall
#  [853,1-865,6 lo tapa el MG FURBOLG de efectos.py: debajo sigue la subasta y el «mira el precio» en un tooltip del juego]
#  «poblados repartidos» → se encienden los 3 · ★ «ruta de uno a otro y volver a Vista Eterna… como un cartero con garrote» → la ruta
#    se traza como reparto de correo: en cada poblado cae un SOBRE lacrado con su destinatario, al llegar a Vista Eterna se lacra el
#    envío y en «garrote» cae un mazo del juego que lo sella de un golpe
#  «Farmeo 9… sin salir del pueblo» → la cámara entra a Vista Eterna · «Qia o Evie Whirlbrew» → las dos goblins se despliegan de pie
#    (cada una en su sitio) · «patrón de Tela lunar… Costura 230» → tooltip del juego + lámina de la Tela lunar
#  [890,7-902,5 lo tapa el MG LUNAR: debajo, 2 Telas viles → 1 Tela lunar, cuatro marcas de día y «sin confirmar»] → sale al papel
Q0, Q1 = ESC["cuna_3"][0], ESC["cuna_3"][1]
a_farm, a_misma, a_nieve, a_furb, a_wint, a_suel, a_fw, a_eko, a_grup, a_banda, a_busc = (
    W("cuna_3_0", "Farmeo"), W("cuna_3_0", "misma"), W("cuna_3_0", "nieve"), W("cuna_3_0", "furbolgs"), W("cuna_3_0", "Nevada"),
    W("cuna_3_0", "Sueltan"), W("cuna_3_0", "Aguardiente"), W("cuna_3_0", "E'ko"), W("cuna_3_0", "grupos"), W("cuna_3_0", "banda"),
    W("cuna_3_0", "buscar"))
b_sub, b_fw, b_oro, b_eko, b_med, b_bandas, b_mira, b_precio, b_vender = (
    W("cuna_3_1", "subasta"), W("cuna_3_1", "Aguardiente"), W("cuna_3_1", "oro"), W("cuna_3_1", "E'ko"), W("cuna_3_1", "medio"),
    W("cuna_3_1", "bandas"), W("cuna_3_1", "mira"), W("cuna_3_1", "precio"), W("cuna_3_1", "vender"))
c_pob, c_rep, c_ruta, c_uno, c_otro, c_volv, c_vista, c_vend, c_cart, c_garr = (
    W("cuna_3_2", "poblados"), W("cuna_3_2", "repartidos"), W("cuna_3_2", "ruta"), W("cuna_3_2", "uno"), W("cuna_3_2", "otro"),
    W("cuna_3_2", "volver"), W("cuna_3_2", "Vista"), W("cuna_3_2", "vender"), W("cuna_3_2", "cartero"), W("cuna_3_2", "garrote"))
d_farm, d_salir, d_pueb, d_prof, d_vista, d_qia, d_evie, d_vend, d_patr, d_tela, d_costu, d_230 = (
    W("cuna_3_3", "Farmeo"), W("cuna_3_3", "salir"), W("cuna_3_3", "pueblo"), W("cuna_3_3", "profesiones"), W("cuna_3_3", "Vista"),
    W("cuna_3_3", "Qia"), W("cuna_3_3", "Evie"), W("cuna_3_3", "venden"), W("cuna_3_3", "patron"), W("cuna_3_3", "Tela"),
    W("cuna_3_3", "Costura"), W("cuna_3_3", "doscientos"))
e_telas, e_viles, e_tela, e_esp, e_cuat, e_dias, e_orig, e_forv, e_conf = (
    W("cuna_3_4", "Telas"), W("cuna_3_4", "viles"), W("cuna_3_4", "Tela"), W("cuna_3_4", "espera"), W("cuna_3_4", "cuatro"),
    W("cuna_3_4", "dias"), W("cuna_3_4", "original"), W("cuna_3_4", "Forever"), W("cuna_3_4", "confirmada"))

# poblados furbolgs (APROXIMADOS a los íconos de cabañas del mapa M) y Vista Eterna (la misma que cuna_1)
PO0, PS0, PW0, VE30 = MC(.312, .362), MC(.566, .445), MC(.700, .372), MC(.612, .382)
losaQ, POLQ = ZONA("cuna_norte", "cuna_invierno", [(Q0 + .3, Q1 - 1.6)], puntos=[PO0, PS0, PW0, VE30])
PO, PS, PW, VE3 = (adentro(POLQ, p) for p in (PO0, PS0, PW0, VE30))
losaQ[0].update(brillo="#9fd8ff", brilloAncho=2.4)
HIELO, LUNA, VERDE_F = "#bfe6ff", "#d8ccff", "#9fe07a"
POBS = [("FROSTFIRE", PO), ("CAMPAMENTO", PS), ("POBLADO NEVADA", PW)]

qq = [PAPEL("cuna_norte")] + losaQ
# «la misma nieve» (esta vez solo cae sobre la losa: la cámara baja la ve de lado, en vez de la cortina de cuna_1)
qq += [dict(tipo="nieve", poligono=POLQ, n=520, tam=.5, alto=7, vel=1.6, deriva=.9, color="#ffffff", t0=a_misma - .2, t1=Q1 - 1.8, opMax=.85, semilla=61),
       LET(a_farm - .1, a_furb - .3, off(PO, 6, -4), "CUNA DEL INVIERNO", sub="la misma nieve", dy=4.0, px=30),
       dict(tipo="luz", color="#aad8ff", xyz=xyz(PS, 6.0), dist=44, decae=1.1, intensidad=[[Q0, 0], [a_nieve, 12], [Q1 - 2, 12], [Q1, 4]])]
# «furbolgs Winterfall»: un chamán de pie en cada poblado (uno tras otro, de oeste a este) + onda
for k, (nom, p) in enumerate(POBS):
    t = a_furb + k * .3
    qq += [dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/shaman.png", u=p[0], v=p[1], alto=3.0, t0=t, t1=d_salir + .1,
                elev=[[t, 0], [t + .55, 1], [d_farm + .6, 1], [d_salir, 0]], sale=[[t, 0], [t + .7, .6]], hunde=.18, op=[[t, 1], [d_farm + .8, 1], [d_salir, 0]], dy=.03, semilla=840 + k),
           dict(tipo="nova", u=p[0], v=p[1], radio=3.2, t0=t, t1=t + 1.0, cada=2.0, color=HIELO, intensidad=20)]
qq += [LET(a_wint - .1, a_suel + 1.0, off(PW, 0, 0), "FURBOLGS NEVADA", dy=6.2, px=30)]
# «Sueltan Firewater y E'ko»: brillo de botín en el poblado Winterfall y las dos láminas con su nombre
BOT = off(PW, -2.4, 2.2)
L_FW, L_EKO = off(PW, -3.6, -3.0), off(PW, 3.0, -3.4)
qq += [dict(tipo="botin_t2c", u=BOT[0], v=BOT[1], t0=a_suel - .1, t1=b_sub, tam=.4, motas=12, semilla=88),
       dict(tipo="lamina", imagen=icono_grande("inv_potion_92"), u=L_FW[0], v=L_FW[1], ancho=1.9, giro=-6, t0=a_fw - .1, dur=.5,
            alto=3.0, dy=.2, borde="#c9a24a", op=[[a_fw - .15, 0], [a_fw, 1], [b_oro + .4, 1], [b_oro + 1.0, 0]]),
       LET(a_fw - .1, a_eko - .2, L_FW, "AGUARDIENTE", sub="Nevada", dy=5.4, px=26),
       dict(tipo="lamina", imagen=icono_grande("inv_stone_01"), u=L_EKO[0], v=L_EKO[1], ancho=1.9, giro=6, t0=a_eko - .1, dur=.5,
            alto=3.0, dy=.2, borde="#c9a24a", op=[[a_eko - .15, 0], [a_eko, 1], [b_med + .4, 1], [b_med + 1.0, 0]]),
       LET(a_eko - .1, a_grup + .2, L_EKO, "E'KO", sub="Nevada", dy=5.4, px=26)]
# «grupos de banda las buscan»: fila de peones que marcha por el camino hasta el poblado Winterfall
CAM_B = [off(VE3, -3.0, 6.0), off(VE3, 1.0, 4.0), off(PW, -2.0, 3.0), off(PW, -.6, 1.2)]
qq += [dict(tipo="peones", ruta=CAM_B, n=5, sep=1.1, alto=1.3, t0=a_grup - .1, marcha=[[a_grup - Q0, 0], [b_sub + 1.2 - Q0, 1]],
            op=[[a_grup - .1, 1], [b_bandas + 1.0, 1], [b_bandas + 1.6, 0]]),
       LET(a_banda - .1, b_sub - .3, CAM_B[1], "GRUPOS DE BANDA", sub="las buscan", dy=4.6, px=26)]
# [bajo el MG FURBOLG] «en la subasta… menos de 1 oro… E'ko, menos de medio… mira el precio antes de vender»
SUB = off(VE3, 0, -3.6)
qq += [dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=SUB[0], v=SUB[1], ancho=2.0, giro=0, t0=b_sub - .1, dur=.6, alto=2.6, dy=.25,
            borde="#c9a24a", op=[[b_sub - .15, 0], [b_sub, 1], [b_vender + .6, 1], [b_vender + 1.2, 0]]),
       LET(b_sub - .1, b_oro - .2, SUB, "SUBASTA", dy=5.4, px=28),
       LET(b_oro - .1, b_eko - .2, L_FW, "< 1 ORO", sub="Aguardiente", dy=5.6, px=30),
       LET(b_eko - .1, b_bandas - .2, L_EKO, "< ½ ORO", sub="E'ko", dy=5.6, px=30),
       dict(tipo="nova", u=CAM_B[2][0], v=CAM_B[2][1], radio=3.0, t0=b_bandas - .1, t1=b_bandas + 1.0, cada=2.0, color=ORO, intensidad=18),
       dict(tipo="tooltip", u=SUB[0], v=SUB[1], dy=2.8, alto=2.6, titulo="Aguardiente Nevada",
            lineas=[["Precio en subasta: varía", "#ffffff"], ["Míralo antes de vender", "#ffd100"]], tacha=-1,
            t0=b_mira - .1, t=b_vender, t1=c_pob - .2),
       dict(tipo="nova", u=SUB[0], v=SUB[1], radio=3.0, t0=b_vender - .1, t1=b_vender + .9, cada=2.0, color=ORO, intensidad=22)]
# «Los poblados están repartidos por la zona»: se encienden los tres con su letrero
for k, (nom, p) in enumerate(POBS):
    t = c_pob + k * .35
    qq += [dict(tipo="sello", u=p[0], v=p[1], radio=2.4, color=HIELO, t0=t, dur=.6, gira=3 - 6 * (k % 2), semilla=150 + k,
                op=[[t - .05, 0], [t, 1], [c_cart, 1], [c_cart + .6, 0]]),
           LET(t, c_ruta - .2, p, nom, sub="poblado furbolg" if k < 2 else None, dy=5.2, px=24)]
qq += [LET(c_rep - .1, c_ruta - .2, off(PS, 0, 6.0), "REPARTIDOS", sub="por toda la zona", dy=4.0, px=26)]
# ★ «una ruta de uno a otro y volver a Vista Eterna… como un cartero con garrote»: reparto de correo
RUTA_C = [PO, adentro(POLQ, off(PO, 6.0, 3.6)), PS, adentro(POLQ, off(PS, 4.0, -2.6)), PW, adentro(POLQ, off(PW, -2.4, -1.4)), VE3]
TR, DR = c_ruta - .1, c_vista - c_ruta + .2
qq += [dict(tipo="ruta", ruta=RUTA_C, t0=TR, dur=DR, color="#ffe9b0", borde="#3a2410", ancho=.22, guion=.55, hueco=.4, dy=.12, estrella=True,
            op=[[TR - .05, 1], [d_salir, 1], [d_salir + .8, 0]]),
       LET(c_ruta - .1, c_otro + .4, RUTA_C[1], "LA RUTA", sub="de poblado en poblado", dy=4.4, px=26)]
PARA = [("Frostfire", PO, c_ruta + .05), ("Campamento", PS, c_uno + .05), ("Poblado Nevada", PW, c_otro + .25)]
for k, (nom, p, t) in enumerate(PARA):
    qq += [dict(tipo="carta_cae_f", u=p[0] + .012, v=p[1] + .03, t0=t, dur=.6, alto=4.5, tam=1.1, giro=-12 + 12 * k, para=nom,
                sub="reparto de botín", semilla=170 + k, t1=d_salir, dy=.1, estrella=True)]
qq += [dict(tipo="lacre_t8", u=VE3[0] + .012, v=VE3[1] - .02, t0=c_vend - .4, gotas=[c_vend - .3 - Q0, c_vend - .1 - Q0, c_vend + .1 - Q0],
            sella=c_garr - Q0, radio=.8, t1=d_salir + 1.0, semilla=181),
       LET(c_volv - .1, c_vend + .9, VE3, "VUELTA A VISTA ETERNA", sub="a vender", dy=5.6, px=28),
       dict(tipo="lamina", imagen=icono_grande("inv_hammer_05"), u=VE3[0] + .02, v=VE3[1] - .005, ancho=2.0, giro=-28, t0=c_garr - .15, dur=.35,
            alto=2.6, dy=.3, borde="#c9a24a", estrella=True, op=[[c_garr - .2, 0], [c_garr - .1, 1], [d_farm + 1.2, 1], [d_farm + 1.8, 0]]),
       polvo(c_garr, .7, u=VE3[0], v=VE3[1], radio=.012, n=28, trozos=6, tam=.8, vel=1.0, sube=.8, color="#ffffff", semilla=191),
       dict(tipo="nova", u=VE3[0], v=VE3[1], radio=4.0, t0=c_garr, t1=c_garr + 1.0, cada=2.0, color=ORO, intensidad=24),
       LET(c_cart - .1, d_farm - .2, off(VE3, 0, -4.4), "CARTERO CON GARROTE", dy=5.4, px=28)]
# «Farmeo 9… sin salir del pueblo… profesiones» → dentro de Vista Eterna: faroles y onda
qq += [LET(d_salir - .1, d_qia - .2, off(VE3, -.6, -.6), "SIN SALIR DEL PUEBLO", sub="Vista Eterna", dy=2.2, px=28),
       dict(tipo="lamina", imagen=icono_grande("trade_tailoring"), u=off(VE3, .8, 1.8)[0], v=off(VE3, .8, 1.8)[1], ancho=1.8, giro=0,
            t0=d_prof - .1, dur=.5, alto=2.0, dy=.2, borde="#c9a24a", op=[[d_prof - .15, 0], [d_prof, 1], [d_qia, 1], [d_qia + .6, 0]]),
       LET(d_prof - .1, d_qia - .2, off(VE3, .8, 1.8), "PROFESIONES", sub="Costura", dy=2.4, px=24),
       dict(tipo="nova", u=VE3[0], v=VE3[1], radio=3.6, t0=d_salir, t1=d_pueb + 1.0, cada=2.0, color=HIELO, intensidad=18),
       dict(tipo="luces", ruta=[off(VE3, 2.2 * math.cos(a), 1.6 * math.sin(a)) for a in [i * math.pi / 4 for i in range(9)]], paso=1.6,
            t0=d_prof - .1, dur=1.2, tam=1.0, op=[[d_prof - .1, 1], [Q1 - 2.2, 1], [Q1 - 1.4, 0]])]
# «Qia o Evie Whirlbrew»: las dos goblins de pie, cada una en su sitio, con su nombre
QIA, EVIE = off(VE3, -2.6, 2.2), off(VE3, 2.2, 2.6)
for k, (img, p, t, nom, sub) in enumerate([("qia", QIA, d_qia, "QIA", "Vista Eterna"), ("evie", EVIE, d_evie, "EVIE WHIRLBREW", "Vista Eterna")]):
    qq += [dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/{img}.png", u=p[0], v=p[1], alto=2.8, t0=t - .1, t1=Q1 - 1.4,
                elev=[[t - .1, 0], [t + .45, 1]], sale=[[t, 0], [t + .6, .5]], hunde=.12, op=[[t - .1, 1], [Q1 - 2.2, 1], [Q1 - 1.4, 0]],
                dy=.03, semilla=860 + k),
           LET(t - .05, e_telas - .3, p, nom, sub=sub, dy=4.0, px=24)]
# «venden el patrón de Tela lunar… Costura 230»: tooltip del juego y la Tela lunar
PAT = off(VE3, 6.4, -.6)
qq += [dict(tipo="tooltip", u=PAT[0], v=PAT[1], dy=1.6, alto=2.6, titulo="Patrón: Tela lunar",
            lineas=[["Requiere Costura (230)", "#ffffff"], ["2 Tela vil → 1 Tela lunar", "#1eff00"], ["Vendedor: Qia / Evie Whirlbrew", "#ffd100"]],
            tacha=-1, t0=d_patr - .1, t=e_esp, t1=e_telas - .1),
       dict(tipo="lamina", imagen=icono_grande("inv_fabric_moonrag_01"), u=off(PAT, -1.4, 2.6)[0], v=off(PAT, -1.4, 2.6)[1], ancho=1.8, giro=8,
            t0=d_tela - .1, dur=.5, alto=2.4, dy=.2, borde="#b8a8ff", op=[[d_tela - .15, 0], [d_tela, 1], [e_telas - .2, 1], [e_telas + .3, 0]]),
       dict(tipo="nova", u=PAT[0], v=PAT[1], radio=3.0, t0=d_costu - .1, t1=d_230 + 1.0, cada=2.0, color=LUNA, intensidad=20)]
# [bajo el MG LUNAR] «Con dos Telas viles haces una Tela lunar… espera de cuatro días… sin confirmar en Forever»
FV1, FV2, MOON = off(VE3, -2.4, -3.4), off(VE3, -.4, -4.4), off(VE3, 2.6, -3.6)
qq += [dict(tipo="lamina", imagen=icono_grande("inv_fabric_felrag"), u=FV1[0], v=FV1[1], ancho=1.6, giro=-8, t0=e_telas - .1, dur=.5, alto=2.2, dy=.2,
            borde="#7fd04a", op=[[e_telas - .15, 0], [e_telas, 1], [e_tela + .2, 1], [e_tela + .6, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_fabric_felrag"), u=FV2[0], v=FV2[1], ancho=1.6, giro=6, t0=e_viles - .1, dur=.5, alto=2.2, dy=.2,
            borde="#7fd04a", op=[[e_viles - .15, 0], [e_viles, 1], [e_tela + .2, 1], [e_tela + .6, 0]]),
       flecha(FV2, MOON, e_tela - .3, LUNA, dur=.8, ancho=.9, arco=2.0, curva=.1, op=[[e_esp + .5, 1], [e_esp + 1.2, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_fabric_moonrag_01"), u=MOON[0], v=MOON[1], ancho=2.0, giro=0, t0=e_tela, dur=.5, alto=2.8, dy=.25,
            borde="#b8a8ff", op=[[e_tela - .05, 0], [e_tela + .1, 1], [Q1 - 2.4, 1], [Q1 - 1.6, 0]])]
for k in range(4):                                                  # «cuatro días»: cuatro marcas de día que se encienden
    p, t = off(MOON, -3.0 + 2.0 * k, 3.0), e_esp + .1 + k * .55
    qq += [dict(tipo="sello", u=p[0], v=p[1], radio=.9, color=LUNA, t0=t, dur=.5, gira=2, semilla=210 + k,
                op=[[t - .05, 0], [t, 1], [e_forv, 1], [e_forv + .5, 0]])]
qq += [LET(e_cuat - .1, e_forv - .2, off(MOON, 0, 3.0), "4 DÍAS DE ESPERA", sub="juego original", dy=4.0, px=26),
       dict(tipo="sello", u=MOON[0], v=MOON[1], radio=2.6, color=ROJO, t0=e_forv - .1, dur=.6, gira=-3, semilla=221,
            op=[[e_forv - .15, 0], [e_forv - .1, 1], [Q1 - 2.4, 1], [Q1 - 1.6, 0]]),
       LET(e_forv - .1, Q1 - 1.8, MOON, "SIN CONFIRMAR EN FOREVER", dy=5.6, px=26),
       dict(tipo="nova", u=MOON[0], v=MOON[1], radio=3.4, t0=e_conf - .1, t1=e_conf + 1.0, cada=2.0, color=ROJO, intensidad=20)]

# cámara BAJA y LATERAL: mira al norte (las letras del mapa se leen) y se DESLIZA de oeste a este en travelling, como un
# carro de cine pegado a los valles; el giro apenas cambia (-10 → 16): nunca desciende desde lo alto ni orbita (cuna_1 sí)
MID = [(PO[0] + PW[0]) / 2, (PO[1] + PW[1]) / 2]
camq = [dict(t=Q0, u=PO[0] + .03, v=PO[1] + .03, dist=36, incl=50, giro=-10),
        dict(t=a_nieve + .2, u=PO[0] + .04, v=PO[1] + .03, dist=32, incl=48, giro=-8),
        dict(t=a_wint + .4, u=MID[0], v=MID[1] + .04, dist=42, incl=52, giro=-4),           # los tres poblados en fila
        dict(t=a_fw + .3, u=PW[0] - .01, v=PW[1] + .02, dist=26, incl=48, giro=0),         # Firewater y E'ko
        dict(t=a_grup + .5, u=CAM_B[1][0], v=CAM_B[1][1], dist=28, incl=48, giro=2),         # los peones por el camino
        dict(t=b_sub + .5, u=SUB[0], v=SUB[1] + .03, dist=28, incl=50, giro=4),
        dict(t=b_mira + .4, u=SUB[0], v=SUB[1] + .02, dist=26, incl=48, giro=2),
        dict(t=c_pob + .6, u=MID[0], v=MID[1] + .04, dist=44, incl=54, giro=-6),           # poblados repartidos
        dict(t=c_ruta + .3, u=PO[0] + .03, v=PO[1] + .03, dist=32, incl=48, giro=-8),      # travelling lateral siguiendo la ruta
        dict(t=c_otro + .2, u=PS[0], v=PS[1] + .03, dist=32, incl=48, giro=-4),
        dict(t=c_volv + .3, u=PW[0] - .02, v=PW[1] + .03, dist=30, incl=48, giro=2),
        dict(t=c_vend + .2, u=VE3[0], v=VE3[1] + .03, dist=26, incl=47, giro=6),
        dict(t=c_garr + .4, u=VE3[0], v=VE3[1] + .02, dist=22, incl=46, giro=8),
        dict(t=d_salir + .4, u=VE3[0], v=VE3[1] + .01, dist=30, incl=50, giro=10),
        dict(t=d_qia + .3, u=QIA[0] + .01, v=QIA[1], dist=17, incl=46, giro=12),
        dict(t=d_evie + .5, u=EVIE[0] - .01, v=EVIE[1], dist=17, incl=46, giro=14),
        dict(t=d_patr + .5, u=off(VE3, 3.4, 0)[0], v=VE3[1] + .02, dist=28, incl=48, giro=14),
        dict(t=e_telas + .4, u=FV2[0], v=FV2[1] + .03, dist=24, incl=48, giro=15),
        dict(t=e_esp + .6, u=MOON[0], v=MOON[1] + .04, dist=26, incl=50, giro=16),
        dict(t=e_forv + .4, u=MOON[0], v=MOON[1] + .03, dist=26, incl=50, giro=16),
        dict(t=Q1 - 1.6, u=.56, v=.46, dist=46, incl=56, giro=12),                           # sale al papel
        dict(t=Q1, u=.54, v=.48, dist=54, incl=58, giro=10)]
EST_Q = ["«como un cartero con garrote» → la ruta de poblado en poblado se traza como un reparto de correo: en cada poblado cae un sobre lacrado con su destinatario, en Vista Eterna se lacra el envío y en «garrote» cae un mazo del juego que lo sella de un golpe → principio 2 (la metáfora se vuelve objeto)",
         "«los furbolgs Winterfall» → un chamán Winterfall se despliega de pie en cada uno de los tres poblados, uno tras otro de oeste a este, mientras la cámara baja los recorre en travelling lateral → principio 1"]
toma("cuna_3", Q0, Q1, qq, camq, sol=[40, 64, -30], desenfoque=8, focoRango=.2, estrella=EST_Q,
     anclas=dict(poblado_winterfall=[*PW, 2.0], frostfire=[*PO, 1.5], campamento=[*PS, 1.5], vista_eterna=[*VE3, 2.0],
                 qia=[*QIA, 3.0], evie=[*EVIE, 3.0], patron=[*PAT, 3.0]))
HUECOS["cuna_3"] = [[round(a_furb - .1, 2), round(a_eko + .6, 2), "furbolgs Winterfall en su poblado de Cuna del Invierno (nieve)"],
                    [round(d_farm, 2), round(d_prof - .1, 2), "Vista Eterna por dentro: el pueblo goblin y sus vendedores"]]
json.dump(HUECOS, open(os.path.join(AQUI, "huecos_clip.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ======================================================================= peste_1 · TIERRAS DE LA PESTE DEL ESTE: llegar, la Capilla y Zul'Mashar (farmeo 10)
# Papel peste_norte (mapa M del norte de los Reinos del Este, plano) + losa de la Peste del Este con su mapa M (Stratholme,
# Zul'Mashar, Mano de Tyr…). Forma PROPIA: la cámara arranca SOBRE EL MAR del oeste mirando al este (giro −70: la tierra
# aparece al frente como desde el barco), la Peste «se enferma» al llegar (P7: el papel se desatura y la losa sube con
# glow verde y niebla verde, P6) y el único 3D grande es el DIORAMA de la zona (§3.3, con la textura de la losa: §3.3.2) al
# entrar a Zul'Mashar, con órbita en sentido CONTRARIO a cuna_1 (20 → −16) y centrada en el borde norte. Dirección por frase:
#  «cruzamos el mar» → ruta punteada por el mar desde el borde oeste; el papel pierde color al tocar tierra (P7)
#  «Tierras de la Peste del Este» → la losa sube con glow verde enfermizo y niebla verde (P6)
#  «esquina noreste» → sello en la esquina NE de la losa · «encima de las Tierras del Interior» → flecha que sube del
#    Interior (sello) a la Peste
#  «Desde Kalimdor… barco o zepelín de tu facción» → dos rutas por el mar: AZUL con el estandarte de la Alianza (al sur, hacia
#    Menethil) y ROJA con el de la Horda (a Tirisfal) · «vuelas hasta la Capilla» → dos vuelos con grifo y wyvern que caen en
#    la Capilla · «se vende y se repara» → moneda y martillo del juego
#  «Farmeo diez: el campamento de Zul'Mashar» → BRASA en Zul'Mashar, la losa se hunde y la zona sube en DIORAMA (niebla verde,
#    árboles secos) · «Mossflayer Shadowhunter… Cannibal» → los dos trols se despliegan de pie con su nombre · «ocho enemigos» →
#    seis más alrededor del poblado (8) y el diorama baja
#  «siete de cada diez sueltan tela rúnica» → diez marcas, siete se encienden + Tela rúnica · «casi tres de plata» → moneda +
#    flecha al vendedor de la Capilla
#  ★ «Ocho trols, una vuelta, y otra vez» → ocho cráneos en corro y la ruta de farmeo se dibuja DOS veces sobre el mismo bucle
#    (la segunda en oro, más rápida)
#  «no te acerques todavía a Tyr's Hand, al sureste» → sello rojo con columna en Tyr's Hand y flecha roja cortada ·
#    «fama de punto de oro» → halo dorado y monedas · «la fama no paga» → el halo se apaga a gris y las monedas caen
# Posiciones APROXIMADAS: Zul'Mashar, Capilla y Tyr's Hand medidas a ojo sobre los íconos del mapa M de la losa (Capilla sin
# rótulo en ese mapa); Tierras del Interior, Tirisfal y la costa de Menethil, a ojo sobre el papel.
P0, P1 = ESC["peste_1"][0], ESC["peste_1"][1]
(MX0, MY0), (MX1, MY1) = RZM["zonas"]["peste_este"]["rect"]
(NX0, NY0), (NX1, NY1) = RECTS["peste_norte"]["rect"]


def MP(fu, fv):
    """fracción del mapa M de la Peste del Este → u,v del papel peste_norte."""
    x, y = MX0 + fu * (MX1 - MX0), MY0 + fv * (MY1 - MY0)
    return [round((x - NX0) / (NX1 - NX0), 4), round((y - NY0) / (NY1 - NY0), 4)]


p_mar, p_pes, p_esq, p_nor, p_rei, p_enc, p_int = (
    W("peste_1_0", "mar"), W("peste_1_0", "Peste"), W("peste_1_0", "esquina"), W("peste_1_0", "noreste"), W("peste_1_0", "Reinos"),
    W("peste_1_0", "encima"), W("peste_1_0", "Interior"))
q_kal, q_bar, q_zep, q_rei, q_vue, q_cap, q_luz, q_ven, q_rep = (
    W("peste_1_1", "Kalimdor"), W("peste_1_1", "barco"), W("peste_1_1", "zepelin"), W("peste_1_1", "Reinos"), W("peste_1_1", "vuelas"),
    W("peste_1_1", "Capilla"), W("peste_1_1", "Luz"), W("peste_1_1", "vende"), W("peste_1_1", "repara"))
r_farm, r_camp, r_zul, r_pob, r_trol, r_nor, r_sha, r_can, r_niv, r_nue = (
    W("peste_1_2", "Farmeo"), W("peste_1_2", "campamento"), W("peste_1_2", "Zul"), W("peste_1_2", "poblado"), W("peste_1_2", "trol"),
    W("peste_1_2", "norte"), W("peste_1_2", "Cazasombras"), W("peste_1_2", "Can"), W("peste_1_2", "nivel"), W("peste_1_2", "nueve"))
s_och, s_sie, s_tel, s_run, s_mue, s_tre, s_pla, s_ven, s_och2, s_tro, s_vue, s_otr, s_vez = (
    W("peste_1_3", "ocho"), W("peste_1_3", "siete"), W("peste_1_3", "tela"), W("peste_1_3", "runica"), W("peste_1_3", "muerte"),
    W("peste_1_3", "tres"), W("peste_1_3", "plata"), W("peste_1_3", "vendedor"), W("peste_1_3", "ocho", 1), W("peste_1_3", "trols"),
    W("peste_1_3", "vuelta"), W("peste_1_3", "otra"), W("peste_1_3", "vez"))
u_acer, u_tyr, u_sur, u_fama, u_oro, u_fama2, u_paga = (
    W("peste_1_4", "acerques"), W("peste_1_4", "Mano"), W("peste_1_4", "sureste"), W("peste_1_4", "fama"), W("peste_1_4", "oro"),
    W("peste_1_4", "fama", 1), W("peste_1_4", "paga"))

ZM0, CAP0, TYR0, NE0 = MP(.725, .14), MP(.815, .585), MP(.87, .80), MP(.80, .26)
VERDE_P, NIEBLA_P, AZUL_A, ROJO_H = "#9be06a", "#8fbf6a", "#5aa8ff", "#ff4a32"
t0D, tVD, t1D = r_camp, r_pob, s_och + .6                          # diorama: «campamento» → «poblado» → «ocho enemigos»
L_ = lambda t: round(t - P0, 3)                                     # para las claves que toma() no pasa a local
losaP, POLP = ZONA("peste_norte", "peste_este", [(p_pes - .1, t0D - 1.6), (t1D + 1.2, P1 - 1.6)], puntos=[ZM0, CAP0, TYR0, NE0])
ZM, CAP, TYR, NE = (adentro(POLP, p) for p in (ZM0, CAP0, TYR0, NE0))
losaP[0].update(brillo=VERDE_P, brilloAncho=2.6, tinte="#b4d68a", tinteK=.22, gris=.18)
INT, TIR, MENE = [.655, .64], [.375, .41], [.40, .955]              # Tierras del Interior, Tirisfal, costa de Menethil (a ojo)
MAR_O = [.06, .58]

pp = [PAPEL("peste_norte", gris=[[P0, .28], [t0D - .7, .28], [t0D - .3, 0], [t1D + 1.3, 0], [t1D + 2.1, .28]],
            sat=[[P0, 1], [p_mar, 1], [p_pes + .4, .6], [t0D - .7, .6], [t0D - .3, 1], [t1D + 1.3, 1], [t1D + 2.1, .6], [P1 - 1.6, .6], [P1, .85]])]
pp += losaP
# «cruzamos el mar» → ruta punteada por el mar del oeste hasta la costa de Tirisfal
RUTA_M = [MAR_O, [.16, .52], [.27, .46], [.33, .44]]
pp += [dict(tipo="ruta", ruta=RUTA_M, t0=P0 + .3, dur=p_pes - P0 - .2, color="#e9f4ff", borde="#1c2a3a", ancho=.26, guion=.7, hueco=.5, dy=.12,
            op=[[P0 + .2, 1], [p_rei, 1], [p_rei + .8, 0]]),
       LET(P0 + .4, p_pes - .3, [.17, .52], "CRUZAMOS EL MAR", sub="de Kalimdor a los Reinos del Este", dy=3.6, px=28)]
# «Tierras de la Peste del Este» → (la losa sube con glow verde) + niebla verde sobre la losa (P6) + luz verdosa
pp += [dict(tipo="niebla", n=44, poligono=POLP, color=NIEBLA_P, tam=6, alto=1.4, deriva=[.0025, .001], semilla=77,
            op=[[p_pes, 0], [p_pes + 1.6, .3], [t0D - 1.6, .3], [t0D, .34], [t1D + 1.0, .34], [t1D + 2.0, .26], [P1 - 1.8, .26], [P1 - .6, 0]]),
       dict(tipo="luz", color="#b6ff8a", xyz=xyz(MP(.5, .45), 7.0), dist=40, decae=1.2, intensidad=[[P0, 0], [p_pes + .3, 0], [p_pes + 1.5, 10], [P1 - 1.6, 10], [P1, 0]])]
# «esquina noreste» → sello en la esquina NE · «encima de las Tierras del Interior» → sello en el Interior y flecha que sube
pp += [dict(tipo="sello", u=NE[0], v=NE[1], radio=2.2, color=VERDE_P, t0=p_esq - .05, dur=.6, gira=3, semilla=301,
            op=[[p_esq - .1, 0], [p_esq, 1], [q_kal, 1], [q_kal + .6, 0]]),
       LET(p_nor - .1, p_enc - .2, NE, "ESQUINA NORESTE", sub="de los Reinos del Este", dy=4.2, px=26),
       dict(tipo="sello", u=INT[0], v=INT[1], radio=3.0, color="#e9d29a", t0=p_enc - .05, dur=.6, gira=-3, semilla=302,
            op=[[p_enc - .1, 0], [p_enc, 1], [q_bar, 1], [q_bar + .6, 0]]),
       flecha(INT, MP(.42, .9), p_enc + .1, VERDE_P, dur=1.0, ancho=1.1, arco=2.2, curva=.05, op=[[q_bar, 1], [q_bar + .6, 0]]),
       LET(p_int - .2, q_bar - .2, INT, "TIERRAS DEL INTERIOR", sub="la Peste queda encima", dy=3.8, px=26)]
# «Desde Kalimdor… barco o zepelín de tu facción» → dos rutas por el mar con el estandarte de cada facción
RUTA_A = [[.03, .80], [.14, .86], [.28, .93], MENE]
RUTA_H = [[.03, .30], [.15, .30], [.27, .36], TIR]
pp += [LET(q_kal - .1, q_bar - .2, [.07, .55], "DESDE KALIMDOR", dy=3.4, px=28),
       dict(tipo="ruta", ruta=RUTA_A, t0=q_bar - .1, dur=1.6, color=AZUL_A, borde="#0c1a30", ancho=.3, guion=.8, hueco=.5, dy=.12,
            op=[[q_bar - .1, 1], [q_vue + 1.4, 1], [q_vue + 2.0, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_bannerpvp_02"), u=RUTA_A[1][0], v=RUTA_A[1][1], ancho=2.8, giro=-6, t0=q_bar - .1, dur=.5,
            alto=2.6, dy=.2, borde=AZUL_A, op=[[q_bar - .15, 0], [q_bar, 1], [q_vue + 1.2, 1], [q_vue + 1.8, 0]]),
       LET(q_bar - .05, q_vue - .1, RUTA_A[1], "BARCO", sub="Alianza", dy=4.6, px=26),
       dict(tipo="ruta", ruta=RUTA_H, t0=q_zep - .1, dur=1.6, color=ROJO_H, borde="#300c0a", ancho=.3, guion=.8, hueco=.5, dy=.12,
            op=[[q_zep - .1, 1], [q_vue + 1.4, 1], [q_vue + 2.0, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_bannerpvp_01"), u=RUTA_H[1][0], v=RUTA_H[1][1], ancho=2.8, giro=6, t0=q_zep - .1, dur=.5,
            alto=2.6, dy=.2, borde=ROJO_H, op=[[q_zep - .15, 0], [q_zep, 1], [q_vue + 1.2, 1], [q_vue + 1.8, 0]]),
       LET(q_zep - .05, q_vue - .1, RUTA_H[1], "ZEPELÍN", sub="Horda", dy=4.6, px=26),
       dict(tipo="nova", u=MENE[0], v=MENE[1], radio=2.6, t0=q_rei - .1, t1=q_rei + 1.0, cada=2.0, color=AZUL_A, intensidad=18),
       dict(tipo="nova", u=TIR[0], v=TIR[1], radio=2.6, t0=q_rei, t1=q_rei + 1.1, cada=2.0, color=ROJO_H, intensidad=18)]
# «luego vuelas hasta la Capilla de la Esperanza de la Luz» → dos vuelos (grifo y wyvern) que caen en la Capilla
V_A, V_H = [(MENE[0] + CAP[0]) / 2 - .02, (MENE[1] + CAP[1]) / 2 + .04], [(TIR[0] + CAP[0]) / 2, (TIR[1] + CAP[1]) / 2 - .06]
pp += [flecha(MENE, CAP, q_vue - .1, AZUL_A, dur=1.4, ancho=.5, arco=4.0, curva=-.08, op=[[q_ven, 1], [q_ven + .6, 0]]),
       flecha(TIR, CAP, q_vue + .1, ROJO_H, dur=1.4, ancho=.5, arco=4.0, curva=.08, op=[[q_ven, 1], [q_ven + .6, 0]]),
       dict(tipo="lamina", imagen=icono_grande("ability_mount_gryphon_01"), u=V_A[0], v=V_A[1], ancho=1.8, giro=-8, t0=q_vue, dur=.5,
            alto=3.2, dy=.2, borde=AZUL_A, op=[[q_vue - .05, 0], [q_vue + .1, 1], [q_luz, 1], [q_luz + .6, 0]]),
       dict(tipo="lamina", imagen=icono_grande("ability_mount_wyvern_01"), u=V_H[0], v=V_H[1], ancho=1.8, giro=8, t0=q_vue + .2, dur=.5,
            alto=3.2, dy=.2, borde=ROJO_H, op=[[q_vue + .15, 0], [q_vue + .3, 1], [q_luz, 1], [q_luz + .6, 0]]),
       dict(tipo="sello", u=CAP[0], v=CAP[1], radio=2.0, color="#ffe9a0", t0=q_cap - .05, dur=.6, gira=2, haz=5, semilla=311,
            op=[[q_cap - .1, 0], [q_cap, 1], [r_farm + .4, 1], [r_farm + 1.0, 0]]),
       dict(tipo="nova", u=CAP[0], v=CAP[1], radio=3.4, t0=q_cap, t1=q_luz + 1.0, cada=1.4, color="#ffe9a0", intensidad=22),
       LET(q_cap - .1, r_farm - .2, CAP, "CAPILLA DE LA ESPERANZA", sub="de la Luz", dy=5.2, px=26)]
# «donde se vende y se repara» → moneda y martillo del juego junto a la Capilla
VEN, REP = off(CAP, -3.2, 2.6), off(CAP, 3.0, 2.8)
pp += [dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_03"), u=VEN[0], v=VEN[1], ancho=1.7, giro=-6, t0=q_ven - .1, dur=.5,
            alto=2.4, dy=.2, borde="#c9a24a", op=[[q_ven - .15, 0], [q_ven, 1], [r_farm + .4, 1], [r_farm + 1.0, 0]]),
       LET(q_ven - .05, r_farm - .2, VEN, "VENDER", dy=3.8, px=24),
       dict(tipo="lamina", imagen=icono_grande("trade_blacksmithing"), u=REP[0], v=REP[1], ancho=1.7, giro=6, t0=q_rep - .1, dur=.5,
            alto=2.4, dy=.2, borde="#c9a24a", op=[[q_rep - .15, 0], [q_rep, 1], [r_farm + .4, 1], [r_farm + 1.0, 0]]),
       LET(q_rep - .05, r_farm - .2, REP, "REPARAR", dy=3.8, px=24)]
# «Farmeo diez: el campamento de Zul'Mashar» → BRASA en Zul'Mashar; la losa se hunde y la zona sube en DIORAMA (§3.3.2)
pp += [dict(tipo="brasa", u=ZM[0], v=ZM[1], dy=.9, tam=2.4, luz=28,
            int=[[L_(r_farm), 0], [L_(r_farm + .5), .15], [L_(t0D - .6), .5], [L_(t0D), 1.6], [L_(t0D + 1.0), .7], [L_(t0D + 2.4), .2], [L_(tVD + 1.0), 0]]),
       dict(tipo="ambiente",
            niebla=dict(color="#6f9a5a", densidad=[[L_(t0D - .5), 0], [L_(t0D + 1.5), .011], [L_(t1D + .3), .011], [L_(t1D + 1.2), 0]]),
            relleno=dict(arriba="#a8e080", abajo="#1a2410", int=[[L_(t0D - .5), 0], [L_(t0D + 1.5), .35], [L_(t1D + .3), .35], [L_(t1D + 1.2), 0]])),
       dict(tipo="diorama", caja=[.5843, .2363, .8262, .5230], poligono=POLP, textura=f"{R}/atlas/papel/peste_norte_losas.jpg",
            altura=f"{R}/atlas/papel/peste_dio_alt.png", pintura=f"{R}/atlas/papel/peste_dio_pin.png", aguaMapa=f"{R}/atlas/papel/peste_dio_agua.png",
            alto=2.8, zocalo=.6, estratos=1.6, roca="#5e4638", agua="#4f6a3a", sueloSuave=True, tinte="#cfe0b0",
            arboles=dict(n=360, tam=.38, semilla=23, coniferas=.25, color="#4a3d36", color2="#665a36"),
            relieve=[[t0D, 0], [t0D + .5, .35], [t0D + 1.5, .55], [tVD + .5, 1], [t1D + .3, 1], [t1D + 1.0, 0]],
            pinturaK=[[t0D, 0], [t0D + 1.5, .2], [tVD + .5, 1], [t1D + .3, 1], [t1D + .9, 0]],
            op=[[t0D - .45, 0], [t0D - .4, 1], [t1D + 1.1, 1], [t1D + 1.15, 0]]),
       polvo(t0D, 1.4, area=[.5843, .2363, .8262, .5230], areaPol=POLP, n=90, trozos=30, tam=2.0, vel=1.8, sube=1.8, color="#b8c8a0", semilla=17)]
pp += [LET(r_pob - .1, r_sha - .3, off(ZM, 0, -1.0), "POBLADO TROL", sub="al norte de la zona", dy=4.6, px=28)]
# «Mossflayer Shadowhunter y Mossflayer Cannibal» → los dos trols de pie, cada uno en su sitio · «ocho enemigos» → seis más
RC = off(ZM, -1.5, 2.2)                                             # centro del corro (el borde norte de la losa corta al este)
TROLS = [(adentro(POLP, off(RC, -2.0, -.4)), "trol_sombra", r_sha - .1), (adentro(POLP, off(RC, 2.0, -.2)), "trol_canibal", r_can - .1)]
ANILLO = [adentro(POLP, off(RC, 4.0 * math.cos(a), 2.3 * math.sin(a))) for a in [math.radians(x) for x in (200, 250, 300, 340, 20, 140)]]
for k, p in enumerate(ANILLO):
    TROLS.append((p, "trol_sombra" if k % 2 else "trol_canibal", s_och - .1 + k * .12))
for k, (p, img, t) in enumerate(TROLS):
    pp += [dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/{img}.png", u=p[0], v=p[1], alto=2.6 if k < 2 else 2.0, t0=t, t1=t1D + 1.0,
                elev=[[t, 0], [t + .45, 1], [t1D + .2, 1], [t1D + .8, 0]], op=[[t, 1], [t1D + .5, 1], [t1D + .9, 0]], dy=.03, semilla=900 + k)]
pp += [LET(r_sha - .05, r_niv - .2, TROLS[0][0], "CAZASOMBRAS FUSTAMUSGO", dy=3.8, px=24),
       LET(r_can - .05, r_niv + 1.4, TROLS[1][0], "CANÍBAL FUSTAMUSGO", dy=3.8, px=24),
       LET(r_niv - .1, s_och - .2, off(RC, 0, 3.4), "NIVEL 57-59", dy=2.6, px=30),
       LET(s_och - .05, t1D + .5, off(RC, 0, 3.4), "8 ENEMIGOS", dy=2.6, px=30)]
# «siete de cada diez sueltan tela rúnica» → diez marcas, siete se encienden + la Tela rúnica del juego
MARC = [off(ZM, -4.5 + k, 5.6) for k in range(10)]
for k, p in enumerate(MARC):
    t = s_sie + .05 + k * .1
    pp += [dict(tipo="sello", u=p[0], v=p[1], radio=.42, color="#c08aff" if k < 7 else "#7a7a7a", t0=t, dur=.4, gira=2, semilla=320 + k,
                op=[[t - .05, 0], [t, 1 if k < 7 else .45], [s_ven, 1 if k < 7 else .45], [s_ven + .6, 0]])]
RUNA = adentro(POLP, off(ZM, 2.0, 8.6))
pp += [LET(s_sie - .05, s_mue - .2, off(ZM, 0, 5.6), "7 DE CADA 10", dy=2.2, px=28),
       dict(tipo="lamina", imagen=icono_grande("inv_fabric_purplefire_01"), u=RUNA[0], v=RUNA[1], ancho=1.9, giro=6, t0=s_tel - .1, dur=.5,
            alto=2.6, dy=.2, borde="#c08aff", op=[[s_tel - .15, 0], [s_tel, 1], [s_ven + .4, 1], [s_ven + 1.0, 0]])]
# «cada muerte deja casi tres de plata con el vendedor» → moneda de plata y flecha al vendedor de la Capilla
PLATA = adentro(POLP, off(ZM, -5.0, 8.6))
pp += [dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_03"), u=PLATA[0], v=PLATA[1], ancho=1.8, giro=-6, t0=s_tre - .1, dur=.5,
            alto=2.6, dy=.2, borde="#c9c9d0", op=[[s_tre - .15, 0], [s_tre, 1], [s_och2, 1], [s_och2 + .6, 0]]),
       LET(s_pla - .1, s_och2 - .2, PLATA, "~3 DE PLATA", sub="por muerte", dy=4.0, px=28),
       flecha(ZM, CAP, s_ven - .1, "#e0e0ea", dur=1.1, ancho=.9, arco=3.0, curva=.1, op=[[s_och2, 1], [s_och2 + .6, 0]]),
       dict(tipo="nova", u=CAP[0], v=CAP[1], radio=3.0, t0=s_ven + .8, t1=s_ven + 1.8, cada=2.0, color="#e0e0ea", intensidad=18)]
# ★ «Ocho trols, una vuelta, y otra vez» → ocho cráneos en corro y la ruta de farmeo se dibuja DOS veces sobre el mismo bucle
CORRO = [adentro(POLP, off(RC, 3.6 * math.cos(a), 2.2 * math.sin(a) + .2)) for a in [math.radians(-90 + 45 * k) for k in range(8)]]
for k, p in enumerate(CORRO):
    t = s_och2 + k * .06
    pp += [dict(tipo="sello", u=p[0], v=p[1], radio=.6, color=ROJO, t0=t, dur=.4, gira=-2, semilla=340 + k,
                op=[[t - .05, 0], [t, 1], [u_acer, 1], [u_acer + .6, 0]])]
pp += [dict(tipo="lamina", imagen=icono_grande("inv_misc_bone_humanskull_01"), u=RC[0], v=RC[1], ancho=1.6, giro=0,
            t0=s_tro - .1, dur=.4, alto=2.2, dy=.2, borde=ROJO, op=[[s_tro - .15, 0], [s_tro, 1], [u_acer, 1], [u_acer + .6, 0]]),
       LET(s_tro - .05, s_vue - .2, RC, "8 TROLS", dy=3.8, px=30)]
BUCLE = CORRO + [CORRO[0]]
pp += [dict(tipo="ruta", ruta=BUCLE, t0=s_vue - .1, dur=s_otr - s_vue, color="#f4e6c0", borde="#3a2410", ancho=.22, guion=.55, hueco=.4, dy=.12,
            estrella=True, op=[[s_vue - .1, 1], [u_acer + .2, 1], [u_acer + .8, 0]]),
       LET(s_vue - .05, s_otr - .1, off(RC, 0, 4.2), "UNA VUELTA", dy=3.4, px=26),
       dict(tipo="ruta", ruta=BUCLE, t0=s_otr - .05, dur=.9, color=ORO, borde="#3a2508", ancho=.3, guion=1.0, hueco=.4, dy=.16,
            estrella=True, op=[[s_otr - .05, 1], [u_acer + .2, 1], [u_acer + .8, 0]]),
       LET(s_otr - .05, u_acer - .1, off(RC, 0, 4.2), "Y OTRA VEZ", dy=3.4, px=28),
       dict(tipo="nova", u=RC[0], v=RC[1], radio=4.4, t0=s_vez + .2, t1=s_vez + 1.0, cada=2.0, color=ORO, intensidad=20)]
# «no te acerques todavía a Tyr's Hand, al sureste» → sello rojo con columna y flecha roja cortada desde Zul'Mashar
pp += [dict(tipo="sello", u=TYR[0], v=TYR[1], radio=2.4, color=ROJO, t0=u_tyr - .05, dur=.6, gira=-3, haz=4, semilla=351,
            op=[[u_tyr - .1, 0], [u_tyr, 1], [u_fama - .1, 1], [u_fama + .3, 0]]),
       LET(u_tyr - .1, u_fama2 - .2, TYR, "MANO DE TYR", sub="al sureste", dy=5.2, px=28),
       flecha(ZM, off(TYR, -2.0, -3.0), u_sur - .1, ROJO, dur=1.0, ancho=1.0, arco=2.4, curva=-.1, op=[[u_fama, 1], [u_fama + .6, 0]]),
       dict(tipo="nova", u=TYR[0], v=TYR[1], radio=3.4, t0=u_acer, t1=u_sur + 1.0, cada=1.2, color=ROJO, intensidad=22)]
# «fama de punto de oro» → halo dorado y monedas sobre Tyr's Hand · «la fama no paga» → el halo se apaga a gris
M1, M2, M3 = off(TYR, -2.6, -2.2), off(TYR, 0, -3.4), off(TYR, 2.6, -2.2)
pp += [dict(tipo="sello", u=TYR[0], v=TYR[1], radio=3.0, color=ORO, t0=u_fama - .05, dur=.6, gira=2, haz=6, semilla=352,
            op=[[u_fama - .1, 0], [u_fama, 1], [u_paga - .1, 1], [u_paga + .5, 0]]),
       dict(tipo="sello", u=TYR[0], v=TYR[1], radio=3.0, color="#8a8a8a", t0=u_paga - .1, dur=.5, gira=.5, semilla=353,
            op=[[u_paga - .15, 0], [u_paga + .4, .9], [P1 - 1.6, .9], [P1 - .9, 0]]),
       LET(u_fama - .05, u_fama2 - .2, off(TYR, -2.0, 3.0), "FAMA DE PUNTO DE ORO", dy=3.0, px=26)]
for k, (p, t) in enumerate([(M1, u_oro - .1), (M2, u_oro + .1), (M3, u_oro + .3)]):
    pp += [dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_01"), u=p[0], v=p[1], ancho=1.5, giro=-8 + 8 * k, t0=t, dur=.5,
                alto=2.6, dy=.2, borde="#c9a24a", op=[[t - .05, 0], [t + .1, 1], [u_paga - .1, 1], [u_paga + .5, 0]])]
pp += [polvo(u_paga, .8, u=TYR[0], v=TYR[1], radio=.02, n=30, trozos=8, tam=.8, vel=.8, sube=.5, color="#9a9a9a", semilla=361)]

# cámara: ARRANCA SOBRE EL MAR del oeste mirando al este (giro −70, como desde la cubierta), gira hacia el norte mientras la
# Peste enferma, abre a todo el norte para las dos rutas de facción, sigue el vuelo a la Capilla, baja a la brasa y orbita el
# diorama en sentido NEGATIVO (20 → −16), vuelve al mapa, recorre el corro de trols y termina cayendo al sureste, en Tyr's Hand
MIDZ = MP(.5, .5)
camp = [dict(t=P0, u=.12, v=.54, dist=34, incl=46, giro=-72),
        dict(t=p_mar + .4, u=.20, v=.50, dist=36, incl=46, giro=-66),
        dict(t=p_pes + .6, u=.42, v=.42, dist=56, incl=52, giro=-46),                       # la tierra aparece; la Peste sube
        dict(t=p_nor + .2, u=MIDZ[0], v=MIDZ[1], dist=50, incl=52, giro=-30),
        dict(t=p_enc + .3, u=(MIDZ[0] + INT[0]) / 2, v=(MIDZ[1] + INT[1]) / 2 + .02, dist=50, incl=54, giro=-22),
        dict(t=q_kal + .3, u=.36, v=.58, dist=70, incl=58, giro=-18),                        # abre: las dos rutas de facción
        dict(t=q_zep + .8, u=.30, v=.60, dist=74, incl=58, giro=-14),
        dict(t=q_vue + .6, u=.56, v=.56, dist=64, incl=56, giro=-10),                        # el vuelo cruza
        dict(t=q_cap + .4, u=CAP[0], v=CAP[1] + .03, dist=34, incl=52, giro=-6),
        dict(t=q_rep + .4, u=CAP[0], v=CAP[1] + .02, dist=30, incl=50, giro=-2),
        dict(t=r_farm + .5, u=ZM[0], v=ZM[1] + .04, dist=34, incl=56, giro=20),            # a la brasa
        dict(t=t0D, u=ZM[0], v=ZM[1] + .05, dist=33, incl=54, giro=18),
        dict(t=t0D + 1.5, u=RC[0], v=RC[1], dist=28, incl=44, giro=-4),             # diorama: incl < 45 con relieve > .5
        dict(t=tVD + .5, u=RC[0], v=RC[1] - .01, dist=25, incl=40, giro=-12),
        dict(t=r_can + .4, u=RC[0], v=RC[1] - .01, dist=24, incl=40, giro=-14),
        dict(t=t1D + .3, u=RC[0], v=RC[1], dist=25, incl=40, giro=-16),
        dict(t=t1D + 1.0, u=ZM[0], v=ZM[1] + .05, dist=30, incl=66, giro=4),               # vuelta rápida al mapa
        dict(t=s_tel + .3, u=ZM[0], v=ZM[1] + .07, dist=34, incl=60, giro=6),
        dict(t=s_pla + .3, u=ZM[0] - .01, v=ZM[1] + .06, dist=34, incl=58, giro=8),
        dict(t=s_tro + .3, u=RC[0], v=RC[1] + .01, dist=28, incl=56, giro=10),             # el corro de trols
        dict(t=s_vez + .4, u=RC[0], v=RC[1] + .01, dist=27, incl=58, giro=12),
        dict(t=u_tyr + .3, u=(ZM[0] + TYR[0]) / 2, v=(ZM[1] + TYR[1]) / 2 + .03, dist=44, incl=54, giro=18),
        dict(t=u_fama + .3, u=TYR[0], v=TYR[1] + .03, dist=30, incl=50, giro=22),          # cae al sureste
        dict(t=u_paga + .4, u=TYR[0], v=TYR[1] + .02, dist=28, incl=50, giro=24),
        dict(t=P1 - 1.4, u=MIDZ[0], v=MIDZ[1] + .02, dist=50, incl=56, giro=16),             # sale al papel
        dict(t=P1, u=.60, v=.50, dist=60, incl=58, giro=12)]
EST_P = ["«Ocho trols, una vuelta, y otra vez» → ocho cráneos en corro alrededor de Zul'Mashar y la ruta de farmeo se dibuja DOS veces sobre el mismo bucle (la segunda en oro y más rápida) → principio 2 (la frase se vuelve gesto)",
         "«cruzamos el mar» → la cámara arranca SOBRE EL MAR del oeste mirando al este, como desde la cubierta, y el papel pierde color al tocar la Peste (P7) → principio 1"]
toma("peste_1", P0, P1, pp, camp, sol=[-30, 58, 40], desenfoque=[[P0, 7], [t0D + 1.5, 9], [t1D + .3, 9], [t1D + 1.0, 7], [P1, 7]],
     focoRango=.2, estrella=EST_P,
     anclas=dict(zul_mashar=[*ZM, 2.0], capilla=[*CAP, 2.0], tyrs_hand=[*TYR, 2.0], interior=[*INT, 1.0], tirisfal=[*TIR, 1.0]))
HUECOS["peste_1"] = [[round(q_zep + .1, 2), round(q_vue + .2, 2), "barco o zepelín de facción cruzando a los Reinos del Este (viaje real)"],
                     [round(t1D + 1.1, 2), round(s_och2 - .2, 2), "trols Mossflayer en Zul'Mashar: farmear y soltar tela rúnica"],
                     [round(u_fama - .2, 2), round(u_fama2 - .4, 2), "Tyr's Hand en la Peste del Este (la ciudad escarlata)"]]
# ======================================================================= strat_1 · STRATHOLME (farmeo 12): tres tomas, un solo mapa por toma
# strat_1a: papel peste_norte, la losa de la Peste vuelve a subir y la cámara viaja AL NORTE de la zona hasta Stratholme.
#   ★ «la ciudad que Arthas purgó» → la ciudad del mapa M ARDE (fuego, chispas y humo en 5 puntos) mientras la cámara baja.
# strat_1b: el mapa ORIGINAL de la Guía de mazmorras, sus DOS pisos lado a lado (2017-1 vivo | 2017-2 muerto), como una mesa.
#   «dos mitades» → una costura dorada parte el mapa · «el lado vivo» → la mitad izquierda sube con glow cálido · «el lado
#   muerto» → la derecha sube con glow verde y niebla · «Orbes rectos del lado vivo» → el lado muerto se apaga y baja ·
#   «grupo de cinco» → los 5 íconos de clase en la puerta · «Cruzada Escarlata» → estandartes escarlata en las plazas ·
#   «una vuelta por hora» → el bucle por las calles hasta el Trono Carmesí · «Orbe… diecisiete telas… cuatro de oro» → botín ·
#   «con jefes» → los cráneos del mapa se encienden rojos · ★ «el botín de Jarien y Sothos ahora va al grupo» → el COFRE del
#   juego en el Trono Carmesí reparte cinco rutas a los cinco íconos; «Antes… el que abría el cofre» → una sola ruta, al
#   pícaro; «el pícaro» → una X roja la tacha y vuelven las cinco · «Timmy y Ramstein» → sus plazas en cada mitad, REAPARECEN ·
#   ★ «tope: cinco entradas por hora, antes eran diez» → el reloj del juego con un anillo de diez marcas: cinco de oro y
#   cinco fantasmas grises que se apagan.
# strat_1c: de vuelta al papel: «sales de la Capilla, subes al norte hasta las puertas» → la ruta por el camino; «para
#   reparar, de vuelta a la Capilla» → la ruta de regreso con el martillo · ★ «no tiene herrero amable» → martillo TACHADO.
S0, S1 = ESC["strat_1"][0], ESC["strat_1"][1]
a_nor, a_pes, a_str, a_ciu, a_art, a_hoy = (W("strat_1_0", "norte"), W("strat_1_0", "Peste"), W("strat_1_0", "Stratholme"),
                                            W("strat_1_0", "ciudad"), W("strat_1_0", "Arthas"), W("strat_1_0", "Hoy"))
b_dos, b_mit, b_viv, b_mue = W("strat_1_0", "dos"), W("strat_1_0", "mitades"), W("strat_1_0", "vivo"), W("strat_1_0", "muerto")
c_farm, c_orb, c_viv, c_gru, c_cin, c_cru, c_niv, c_ses = (W("strat_1_1", "Farmeo"), W("strat_1_1", "Orbes"), W("strat_1_1", "vivo"),
    W("strat_1_1", "grupo"), W("strat_1_1", "cinco"), W("strat_1_1", "Cruzada"), W("strat_1_1", "nivel"), W("strat_1_1", "sesenta"))
d_vue, d_hor, d_orb, d_die, d_tel, d_cua, d_oro, d_mod, d_jef = (W("strat_1_2", "vuelta"), W("strat_1_2", "hora"), W("strat_1_2", "Orbe"),
    W("strat_1_2", "diecisiete"), W("strat_1_2", "telas"), W("strat_1_2", "cuatro"), W("strat_1_2", "oro"), W("strat_1_2", "Modesto"),
    W("strat_1_2", "jefes"))
e_nov, e_dic, e_bot, e_jar, e_aho, e_gru, e_ant, e_abr, e_cof, e_cas, e_pic = (W("strat_1_3", "novedad"), W("strat_1_3", "diciembre"),
    W("strat_1_3", "botin"), W("strat_1_3", "Jarien"), W("strat_1_3", "ahora"), W("strat_1_3", "grupo"), W("strat_1_3", "Antes"),
    W("strat_1_3", "abria"), W("strat_1_3", "cofre"), W("strat_1_3", "casualmente"), W("strat_1_3", "picaro"))
f_tim, f_ram, f_vol, f_apa, f_rec, f_tope, f_cin, f_hor, f_ant, f_die = (W("strat_1_4", "Timmy"), W("strat_1_4", "Ramstein"),
    W("strat_1_4", "volvian"), W("strat_1_4", "aparecer"), W("strat_1_4", "recuerda"), W("strat_1_4", "tope"), W("strat_1_4", "cinco"),
    W("strat_1_4", "hora"), W("strat_1_4", "antes"), W("strat_1_4", "diez"))
g_par, g_sal, g_cap, g_nor, g_pue, g_rep, g_vue, g_cap2, g_str, g_her, g_ama = (W("strat_1_5", "Para"), W("strat_1_5", "sales"),
    W("strat_1_5", "Capilla"), W("strat_1_5", "norte"), W("strat_1_5", "puertas"), W("strat_1_5", "reparar"), W("strat_1_5", "vuelta"),
    W("strat_1_5", "Capilla", 1), W("strat_1_5", "Stratholme"), W("strat_1_5", "herrero"), W("strat_1_5", "amable"))
SA1, SB1 = a_hoy - .05, g_par - .05                                  # cortes: 1a → 1b en «Hoy» · 1b → 1c en «Para llegar»
STR0, PUE0 = MP(.30, .10), MP(.31, .18)                              # Stratholme y sus puertas en el mapa M (a ojo sobre el ícono)
CAMI0 = [CAP0, MP(.66, .52), MP(.58, .30), MP(.45, .27), MP(.33, .22), PUE0]   # camino de la Capilla a las puertas (a ojo)

# --------------------------------------------------------------- strat_1a · al norte, la ciudad que arde
L_ = lambda t: round(t - S0, 3)
losaA, POLA = ZONA("peste_norte", "peste_este", [(a_pes - .1, None)], puntos=[STR0, PUE0])
STR, PUE = adentro(POLA, STR0), adentro(POLA, PUE0)
losaA[0].update(brillo=VERDE_P, brilloAncho=2.4, tinte="#b4d68a", tinteK=.2, gris=.15)
pa = [PAPEL("peste_norte", gris=.28, sat=[[S0, .85], [a_pes + .4, .6], [SA1, .6]])] + losaA
pa += [dict(tipo="niebla", n=36, poligono=POLA, color=NIEBLA_P, tam=6, alto=1.4, deriva=[.0025, .001], semilla=81,
            op=[[a_pes, 0], [a_pes + 1.4, .26], [SA1, .26]]),
       dict(tipo="sello", u=STR[0], v=STR[1], radio=2.4, color="#ff9a4a", t0=a_str - .05, dur=.6, gira=3, haz=5, semilla=401,
            op=[[a_str - .1, 0], [a_str, 1], [SA1, 1]]),
       LET(a_str - .05, SA1 + .2, STR, "STRATHOLME", sub="la ciudad que Arthas purgó", dy=5.0, px=30),
       flecha(MP(.5, .55), off(STR, 1.2, 2.2), a_nor - .05, "#e9d29a", dur=1.2, ancho=1.0, arco=2.6, curva=-.06,
              op=[[a_str + .6, 1], [a_str + 1.2, 0]])]
# ★ «la ciudad que Arthas purgó» → la ciudad del mapa M arde: fuego, chispas y humo en 5 puntos del casco
FUE = [off(STR, -1.4, -.6), off(STR, .9, -1.0), off(STR, .2, .7), off(STR, -.6, 1.6), off(STR, 1.7, .9)]
pa += [dict(tipo="fuego", puntos=[[p[0], p[1], .8 if k % 2 else 1.0, .2] for k, p in enumerate(FUE)], llamas=7, chispas=26,
            humo=4, luzInt=5, viento=[.4, -.2], semilla=47, op=[[a_ciu - .2, 0], [a_art - .1, 1], [SA1, 1]]),
       polvo(a_art, .7, u=STR[0], v=STR[1], radio=.02, n=30, trozos=8, tam=.8, vel=.8, sube=.9, color="#3a2a22", semilla=403)]
cama = [dict(t=S0, u=.60, v=.50, dist=60, incl=58, giro=12),
        dict(t=a_nor + .3, u=(MIDZ[0] + STR[0]) / 2, v=(MIDZ[1] + STR[1]) / 2, dist=50, incl=56, giro=8),
        dict(t=a_str + .2, u=STR[0], v=STR[1] + .04, dist=30, incl=56, giro=2),
        dict(t=a_art + .2, u=STR[0], v=STR[1] + .02, dist=24, incl=62, giro=-2),
        dict(t=SA1, u=STR[0], v=STR[1] + .01, dist=18, incl=70, giro=0)]
toma("strat_1a", S0, SA1, pa, cama, sol=[-30, 58, 40], desenfoque=[[S0, 7], [SA1, 8]], focoRango=.2,
     estrella=["«la ciudad que Arthas purgó» → la ciudad del mapa M ARDE (fuego, chispas y humo en 5 puntos) mientras la cámara baja sobre ella → principio 2 (el verbo le pasa al mapa)"],
     anclas=dict(stratholme=[*STR, 2.0]))

# --------------------------------------------------------------- strat_1b · la mazmorra: los dos pisos de la guía, lado a lado
MAZ = f"{R}/mapas/mazmorras"
DB = 100 * 2672 / 8176                                                # fondo del mapa doble (8176x2672) en unidades


def offB(p, du, dv):
    return [round(p[0] + du / 100, 4), round(p[1] + dv / DB, 4)]


def RECT(u0, v0, u1, v1):
    return [[u0, v0], [u1, v0], [u1, v1], [u0, v1]]


VIVO, MUERTO = RECT(.015, .03, .485, .97), RECT(.515, .03, .985, .97)
ENT, ENT_M = [.33, .89], [.825, .90]
CRUZ, MERC, REY, TRONO, TESO, DEG = [.17, .21], [.29, .21], [.335, .50], [.10, .81], [.04, .50], [.715, .19]
TIMMY = [.245, .175]
JEFES = [[.30, .32], [.367, .195], [.148, .40], [.135, .73], TIMMY, [.10, .81]]
tVi, tMu = b_viv - .05, b_mue - .05
WARM, VERDE_M = "#ffcf7a", "#8fe07a"
gb0 = SA1
pb = [dict(tipo="mapa", textura=f"{MAZ}/strat_doble_4k.jpg", segs=64, relieve=0, orla=.3, falda="#0d0b08",
           gris=[[gb0, .08], [tVi - .3, .08], [tVi + .2, .3], [c_orb + .6, .3], [e_nov, .3], [e_nov + .6, .12], [SB1, .12]])]
# «dos mitades» → costura dorada que parte el mapa en dos
pb += [dict(tipo="ruta", ruta=[[.5, .04], [.5, .96]], t0=b_dos - .1, dur=.7, color=ORO, borde="#3a2508", ancho=.45, guion=1.2, hueco=.35,
            dy=.14, punta=False, op=[[b_dos - .1, 1], [c_farm, 1], [c_farm + .6, 0]]),
       LET(b_mit - .1, tVi - .1, [.5, .5], "DOS MITADES", dy=3.6, px=34)]
# «el lado vivo» / «el lado muerto» → cada mitad sube en su losa (glow cálido / verde con niebla)
pb += [dict(tipo="losa", poligono=VIVO, textura=f"{MAZ}/strat_doble_4k.jpg", tinteK=.03, grosor=1.0, brillo=WARM, brilloAncho=2.6,
            elev=[[tVi, 0], [tVi + .8, 1.4], [SB1, 1.4]], sale=[[tVi - .1, 0], [tVi + .35, 1]], op=[[tVi - .1, 0], [tVi, 1]]),
       polvo(tVi, .9, poligono=VIVO, n=60, trozos=20, tam=2.0, vel=1.8, sube=1.5, semilla=411),
       LET(b_viv - .05, c_farm - .1, [.25, .60], "LADO VIVO", sub="la Cruzada Escarlata", dy=4.0, px=32),
       dict(tipo="losa", poligono=MUERTO, textura=f"{MAZ}/strat_doble_4k.jpg", tinteK=.03, grosor=1.0, brillo=VERDE_M, brilloAncho=2.6,
            gris=[[c_orb + .2, 0], [c_viv, .6]],
            elev=[[tMu, 0], [tMu + .8, 1.4], [c_viv - .2, 1.4], [c_viv + .6, 0]], sale=[[tMu - .1, 0], [tMu + .35, 1], [c_viv + .3, 1], [c_viv + .9, 0]],
            op=[[tMu - .1, 0], [tMu, 1], [c_viv + .8, 1], [c_viv + 1.0, 0]]),
       polvo(tMu, .9, poligono=MUERTO, n=60, trozos=20, tam=2.0, vel=1.8, sube=1.5, color="#a8c8a0", semilla=412),
       dict(tipo="niebla", n=40, poligono=MUERTO, color="#8fbf6a", tam=6, alto=1.4, deriva=[.002, .001], semilla=413,
            op=[[tMu, 0], [tMu + 1.0, .34], [c_orb, .34], [c_viv + .4, 0]]),
       LET(b_mue - .05, c_farm - .1, [.75, .60], "LADO MUERTO", sub="los no-muertos", dy=4.0, px=32)]
# «Farmeo número doce: los Orbes rectos del lado vivo» → sello en la puerta del lado vivo + el Orbe recto del juego
ORBE = [.42, .66]
pb += [dict(tipo="sello", u=ENT[0], v=ENT[1], radio=2.2, color=ORO, t0=c_farm - .05, dur=.6, gira=3, haz=5, semilla=421,
            op=[[c_farm - .1, 0], [c_farm, 1], [c_cru, 1], [c_cru + .5, 0]]),
       LET(c_farm - .05, c_orb - .1, offB(ENT, 0, -4.0), "FARMEO 12", dy=3.2, px=36),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_gem_pearl_03"), u=ORBE[0], v=ORBE[1], ancho=2.2, giro=-6, t0=c_orb - .1, dur=.5,
            alto=3.0, dy=.2, borde="#9fd8ff", op=[[c_orb - .15, 0], [c_orb, 1], [c_cru - .1, 1], [c_cru + .4, 0]]),
       LET(c_orb - .05, c_cru - .2, ORBE, "ORBES RECTOS", sub="del lado vivo", dy=4.6, px=28)]
# «en grupo de cinco» → los cinco íconos de clase en la puerta (se quedan hasta el reparto del cofre)
CLASES = ["classicon_warrior", "classicon_priest", "classicon_mage", "classicon_paladin", "classicon_rogue"]
GRUPO = [[.255 + .04 * k, .72] for k in range(5)]
ROGUE = GRUPO[4]
for k, (ico, p) in enumerate(zip(CLASES, GRUPO)):
    t = c_gru - .05 + k * .1
    pb += [dict(tipo="lamina", imagen=icono_grande(ico), u=p[0], v=p[1], ancho=1.9, giro=-8 + 4 * k, t0=t, dur=.45, alto=2.4, dy=.2,
                borde="#e9d29a", op=[[t - .05, 0], [t + .1, 1], [d_vue - .2, 1], [d_vue + .2, .0], [e_bot - .2, 0], [e_bot + .2, 1],
                                     [f_tim - .3, 1], [f_tim + .2, 0]])]
pb += [LET(c_cin - .05, c_cru - .2, offB(GRUPO[2], 0, -3.0), "GRUPO DE 5", dy=3.0, px=30)]
# «contra la Cruzada Escarlata de nivel 57 a 60» → estandartes escarlata en las plazas del lado vivo
for k, p in enumerate([CRUZ, MERC, REY, [.22, .45]]):
    t = c_cru + k * .15
    pb += [dict(tipo="bandera", u=p[0], v=p[1], alto=3.2, t0=t, t1=d_mod - .2, color="#b0141c", orla="#f0e6d0", emblema="leon", giro=-10 + 7 * k)]
pb += [LET(c_cru - .05, d_vue - .2, [.26, .36], "CRUZADA ESCARLATA", sub="nivel 57-60", dy=4.4, px=28)]
# «una vuelta por hora» → el bucle por las calles: puerta → Plaza del Rey → Mercado → Cruzados → pasillo del oeste → Trono
VUELTA = [ENT, [.33, .74], [.33, .60], REY, [.31, .40], [.30, .32], [.30, .24], MERC, [.23, .22], CRUZ, [.155, .28], [.148, .38],
          [.125, .47], [.11, .58], [.12, .68], [.135, .73], TRONO]
pb += [dict(tipo="ruta", ruta=VUELTA, t0=d_vue - .1, dur=d_orb - d_vue + .2, color="#f4e6c0", borde="#3a2410", ancho=.32, guion=.6, hueco=.4,
            dy=.14, op=[[d_vue - .1, 1], [d_mod - .2, 1], [d_mod + .2, 0]]),
       LET(d_vue - .05, d_orb - .1, [.20, .62], "1 VUELTA POR HORA", sub="en el juego original", dy=3.6, px=28)]
# «algo más de un Orbe recto… diecisiete telas rúnicas… cuatro de oro la hora» → el botín, en fila sobre el papel vacío
for k, (ico, t, txt, brd) in enumerate([("inv_misc_gem_pearl_03", d_orb, "1+ ORBE", "#9fd8ff"),
                                         ("inv_fabric_purplefire_01", d_die, "17 TELAS", "#c08aff"),
                                         ("inv_misc_coin_01", d_cua, "~4 DE ORO/H", "#e0b850")]):
    p = [.205 + .05 * k, .58]
    pb += [dict(tipo="lamina", imagen=icono_grande(ico), u=p[0], v=p[1], ancho=2.0, giro=-6 + 6 * k, t0=t - .1, dur=.5, alto=2.6, dy=.2,
                borde=brd, op=[[t - .15, 0], [t, 1], [d_mod - .1, 1], [d_mod + .3, 0]]),
           LET(t - .05, d_mod - .1, p, txt, dy=4.0, px=26)]
# «Modesto, pero con jefes» → los cráneos de jefe del mapa se encienden rojos
for k, p in enumerate(JEFES):
    t = d_jef - .1 + k * .07
    pb += [dict(tipo="sello", u=p[0], v=p[1], radio=1.0, color=ROJO, t0=t, dur=.4, gira=-2, haz=3, semilla=430 + k,
                op=[[t - .05, 0], [t, 1], [e_jar - .3, 1], [e_jar + .2, 0]])]
pb += [LET(d_jef - .05, e_nov - .2, [.24, .30], "CON JEFES", dy=3.4, px=30)]
# «novedad del primero de diciembre» → letrero
pb += [LET(e_nov - .05, e_aho - .1, [.25, .14], "NOVEDAD · 1 DE DICIEMBRE", dy=3.8, px=30)]
# ★ «el botín de Jarien y Sothos ahora va al grupo» → el COFRE del juego en el Trono Carmesí reparte a los cinco
COFRE = offB(TRONO, 1.2, -.6)
pb += [dict(tipo="modelo", gltf=WX + "/world/generic/activedoodads/chest01/chest01.glb", u=COFRE[0], v=COFRE[1], alto=1.6, giro=30,
            t0=e_bot - .1, t1=f_tim + .3),
       polvo(e_bot - .1, .6, u=COFRE[0], v=COFRE[1], radio=.015, n=24, trozos=6, tam=.6, vel=.7, sube=.6, color="#e0c080", semilla=441),
       dict(tipo="sello", u=COFRE[0], v=COFRE[1], radio=1.8, color="#c08aff", t0=e_jar - .05, dur=.6, gira=2, haz=4, semilla=442,
            op=[[e_jar - .1, 0], [e_jar, 1], [f_tim - .3, 1], [f_tim + .2, 0]]),
       LET(e_jar - .05, e_ant - .1, offB(TRONO, 0, -3.0), "JARIEN Y SOTHOS", sub="su cofre, en el Trono Carmesí", dy=4.2, px=28)]
for k, p in enumerate(GRUPO):                                        # «ahora va al grupo» → cinco rutas a los cinco
    pb += [flecha(COFRE, p, e_aho + k * .08, ORO, dur=.9, ancho=.55, arco=1.8, curva=.02 * (k - 2), op=[[e_ant - .1, 1], [e_ant + .3, 0]])]
    t = e_pic + .5 + k * .06                                         # … y vuelven tras tachar al pícaro
    pb += [flecha(COFRE, p, t, ORO, dur=.6, ancho=.55, arco=1.8, curva=.02 * (k - 2), op=[[f_tim - .3, 1], [f_tim + .1, 0]])]
pb += [LET(e_aho - .05, e_ant - .1, offB(GRUPO[2], 0, -3.2), "AHORA: AL GRUPO", dy=3.2, px=30),
       flecha(COFRE, ROGUE, e_abr - .1, "#e0e0ea", dur=1.0, ancho=.7, arco=1.8, curva=-.04, op=[[e_pic + .3, 1], [e_pic + .6, 0]]),
       LET(e_ant - .05, e_pic - .1, offB(GRUPO[2], 0, -3.2), "ANTES: EL QUE ABRÍA EL COFRE", dy=3.2, px=28),
       LET(e_cas - .05, e_pic + 1.0, offB(ROGUE, 1.0, 2.6), "«CASUALMENTE» EL PÍCARO", dy=2.6, px=26)]
X1, X2, X3, X4 = offB(ROGUE, -1.4, -1.4), offB(ROGUE, 1.4, 1.4), offB(ROGUE, -1.4, 1.4), offB(ROGUE, 1.4, -1.4)
for k, (a, b) in enumerate([(X1, X2), (X3, X4)]):                    # «el pícaro» → X roja encima del ícono
    pb += [dict(tipo="ruta", ruta=[a, b], t0=e_pic + .05 + k * .15, dur=.25, color=ROJO, borde="#2a0a06", ancho=.5, guion=3, hueco=.01,
                dy=2.8, punta=False, op=[[e_pic, 1], [f_tim - .3, 1], [f_tim + .1, 0]])]
# «Timmy y Ramstein, que no volvían a aparecer» → sus plazas, una en cada mitad: REAPARECEN
for k, (p, nom) in enumerate([(TIMMY, "TIMMY EL CRUEL"), (DEG, "RAMSTEIN EL GLOTÓN")]):
    t = (f_tim, f_ram)[k]
    pb += [dict(tipo="sello", u=p[0], v=p[1], radio=2.2, color=ROJO, t0=t - .05, dur=.6, gira=3 - 6 * k, haz=5, semilla=450 + k,
                op=[[t - .1, 0], [t, 1], [f_rec, 1], [f_rec + .5, 0]]),
           LET(t - .05, f_rec + .1, p, nom, sub="plaza de los Cruzados" if k == 0 else "plaza del Degolladero", dy=4.4, px=28),
           dict(tipo="nova", u=p[0], v=p[1], radio=3.2, t0=f_apa - .1, t1=f_rec + .3, cada=1.0, color=ORO, intensidad=22)]
pb += [LET(f_vol - .05, f_rec + .1, [.48, .34], "REAPARECEN", dy=3.0, px=34),
       flecha(TIMMY, offB(DEG, -1.5, .6), f_vol, "#e9d29a", dur=1.0, ancho=.7, arco=4.0, curva=-.05, op=[[f_rec, 1], [f_rec + .5, 0]])]
# ★ «el tope: cinco entradas por hora, que antes eran diez» → el reloj del juego y un anillo de diez marcas
RELOJ = [.5, .56]
pb += [dict(tipo="lamina", imagen=icono_grande("inv_misc_pocketwatch_01"), u=RELOJ[0], v=RELOJ[1], ancho=2.6, giro=0, t0=f_tope - .1, dur=.5,
            alto=2.4, dy=.2, borde="#e9d29a", op=[[f_tope - .15, 0], [f_tope, 1], [SB1 - .3, 1], [SB1, 0]]),
       LET(f_cin - .05, SB1, offB(RELOJ, 0, 5.0), "TOPE: 5 ENTRADAS POR HORA", sub="antes eran 10", dy=2.6, px=30)]
for k in range(10):
    a = math.radians(-90 + 36 * k)
    p = offB(RELOJ, 4.2 * math.cos(a), 4.2 * math.sin(a))
    if k < 5:
        t = f_cin - .05 + k * .1
        op = [[t - .05, 0], [t, 1], [SB1 - .2, 1], [SB1, 0]]
        col = ORO
    else:
        t = f_die - .1 + (k - 5) * .06
        op = [[t - .05, 0], [t, .55], [t + .5, .55], [SB1 - .3, .15], [SB1, 0]]
        col = "#8a8a8a"
    pb += [dict(tipo="sello", u=p[0], v=p[1], radio=.7, color=col, t0=t, dur=.4, gira=2, semilla=460 + k, op=op)]
camb = [dict(t=gb0, u=.25, v=.16, dist=22, incl=66, giro=0),                       # entra sobre el rótulo de la guía
        dict(t=b_mit + .3, u=.5, v=.5, dist=80, incl=56, giro=0),                  # abre: los dos pisos
        dict(t=tVi + .5, u=.30, v=.52, dist=60, incl=54, giro=-6),
        dict(t=tMu + .5, u=.70, v=.52, dist=60, incl=54, giro=6),
        dict(t=c_farm + .3, u=.36, v=.66, dist=50, incl=56, giro=0),
        dict(t=c_gru + .3, u=.33, v=.70, dist=34, incl=54, giro=-4),
        dict(t=c_cru + .4, u=.27, v=.38, dist=46, incl=52, giro=-8),
        dict(t=d_vue + .2, u=.23, v=.48, dist=56, incl=58, giro=-6),
        dict(t=d_orb + .2, u=.24, v=.60, dist=40, incl=54, giro=-3),
        dict(t=d_jef + .3, u=.24, v=.45, dist=56, incl=56, giro=0),
        dict(t=e_bot, u=.13, v=.76, dist=30, incl=52, giro=-14),                   # el cofre en el Trono Carmesí
        dict(t=e_gru + .3, u=.22, v=.74, dist=42, incl=54, giro=-8),
        dict(t=e_cof + .3, u=.24, v=.75, dist=38, incl=54, giro=-4),
        dict(t=e_pic + .6, u=.27, v=.73, dist=34, incl=54, giro=0),
        dict(t=f_tim + .3, u=.48, v=.30, dist=80, incl=56, giro=0),                # Timmy y Ramstein, cada uno en su mitad
        dict(t=f_apa + .4, u=.48, v=.34, dist=76, incl=56, giro=2),
        dict(t=f_tope + .3, u=.5, v=.58, dist=32, incl=56, giro=4),                # el reloj
        dict(t=f_die + .3, u=.5, v=.58, dist=30, incl=58, giro=6),
        dict(t=SB1, u=.42, v=.72, dist=40, incl=62, giro=2)]
toma("strat_1b", gb0, SB1, pb, camb, sol=[-40, 70, 30], desenfoque=8, focoRango=.2,
     estrella=["«el botín de Jarien y Sothos ahora va al grupo… antes, el que abría el cofre, casualmente el pícaro» → el COFRE del juego en el Trono Carmesí reparte cinco rutas a los cinco íconos de clase; antes, una sola al pícaro, que una X roja tacha → principio 2 (la frase se vuelve gesto)",
               "«tope: cinco entradas por hora, que antes eran diez» → el reloj del juego con un anillo de diez marcas: cinco de oro y cinco fantasmas grises → principio 4 (la interfaz del juego como prueba)"],
     anclas=dict(puerta=[*ENT, 1.5], trono=[*TRONO, 1.5], cruzados=[*CRUZ, 1.5], degolladero=[*DEG, 1.5], reloj=[*RELOJ, 1.5]))

# --------------------------------------------------------------- strat_1c · el camino: Capilla ⇄ puertas, y sin herrero
losaC, POLC = ZONA("peste_norte", "peste_este", [(SB1 - 1.0, None)], puntos=[STR0, PUE0, CAP0])
losaC[0].update(brillo=VERDE_P, brilloAncho=2.2, tinte="#b4d68a", tinteK=.2, gris=.15)
CAMI = [adentro(POLC, p) for p in CAMI0]
STRc, PUEc, CAPc = adentro(POLC, STR0), adentro(POLC, PUE0), adentro(POLC, CAP0)
pc = [PAPEL("peste_norte", gris=.28, sat=.6)] + losaC[:1]
pc += [dict(tipo="sello", u=CAPc[0], v=CAPc[1], radio=2.0, color="#ffe9a0", t0=g_cap - .05, dur=.6, gira=2, haz=5, semilla=471,
            op=[[g_cap - .1, 0], [g_cap, 1], [S1, 1]]),
       LET(g_cap - .05, g_pue + .4, CAPc, "CAPILLA", sub="de la Esperanza de la Luz", dy=4.6, px=26),
       dict(tipo="ruta", ruta=CAMI, t0=g_sal, dur=g_pue - g_sal + .3, color="#f4e6c0", borde="#3a2410", ancho=.3, guion=.6, hueco=.4, dy=.14,
            op=[[g_sal, 1], [g_rep, 1], [g_rep + .4, .35], [S1, .35]]),
       LET(g_nor - .05, g_rep - .1, off(CAMI[2], 1.5, -1.5), "AL NORTE", dy=3.2, px=26),
       dict(tipo="sello", u=PUEc[0], v=PUEc[1], radio=1.8, color=ORO, t0=g_pue - .05, dur=.6, gira=-3, haz=4, semilla=472,
            op=[[g_pue - .1, 0], [g_pue, 1], [g_rep + .3, 1], [g_rep + .8, 0]]),
       LET(g_pue - .05, g_rep - .1, PUEc, "PUERTAS DE STRATHOLME", dy=4.2, px=26),
       # «para reparar, de vuelta a la Capilla» → ruta de regreso en oro + el martillo del juego en la Capilla
       dict(tipo="ruta", ruta=CAMI[::-1], t0=g_rep + .1, dur=g_cap2 - g_rep + .2, color=ORO, borde="#3a2508", ancho=.34, guion=.9, hueco=.4,
            dy=.18, op=[[g_rep, 1], [S1, 1]]),
       dict(tipo="lamina", imagen=icono_grande("trade_blacksmithing"), u=off(CAPc, 2.6, 2.4)[0], v=off(CAPc, 2.6, 2.4)[1], ancho=1.8, giro=6,
            t0=g_cap2 - .1, dur=.5, alto=2.4, dy=.2, borde="#c9a24a", op=[[g_cap2 - .15, 0], [g_cap2, 1], [S1, 1]]),
       LET(g_rep - .05, g_str - .1, off(CAPc, 0, 3.6), "REPARAR: EN LA CAPILLA", dy=3.4, px=26),
       dict(tipo="nova", u=CAPc[0], v=CAPc[1], radio=3.0, t0=g_cap2, t1=g_cap2 + 1.2, cada=2.0, color="#ffe9a0", intensidad=18)]
# ★ «Stratholme no tiene herrero amable» → el martillo del juego sobre la ciudad, TACHADO en rojo
HM = off(STRc, 0, -1.0)
pc += [dict(tipo="lamina", imagen=icono_grande("trade_blacksmithing"), u=HM[0], v=HM[1], ancho=2.0, giro=-4, t0=g_str - .1, dur=.5, alto=2.8,
            dy=.2, borde="#8a8a8a", op=[[g_str - .15, 0], [g_str, 1], [S1, 1]]),
       LET(g_her - .05, S1, off(STRc, 0, -1.0), "SIN HERRERO", sub="Stratholme", dy=5.6, px=30)]
for k, (a, b) in enumerate([(off(HM, -1.4, -1.4), off(HM, 1.4, 1.4)), (off(HM, -1.4, 1.4), off(HM, 1.4, -1.4))]):
    pc += [dict(tipo="ruta", ruta=[a, b], t0=g_her + k * .15, dur=.25, color=ROJO, borde="#2a0a06", ancho=.5, guion=3, hueco=.01,
                dy=3.2, punta=False)]
camc = [dict(t=SB1, u=PUEc[0], v=PUEc[1] + .01, dist=20, incl=66, giro=0),           # arranca cerca de las puertas (sigue a 1b)
        dict(t=g_sal + .2, u=(PUEc[0] + CAPc[0]) / 2, v=(PUEc[1] + CAPc[1]) / 2 + .03, dist=48, incl=56, giro=-10),
        dict(t=g_pue + .3, u=(PUEc[0] + CAPc[0]) / 2, v=(PUEc[1] + CAPc[1]) / 2 + .02, dist=46, incl=56, giro=-14),
        dict(t=g_cap2 + .3, u=CAPc[0] - .02, v=CAPc[1] + .01, dist=34, incl=54, giro=-18),
        dict(t=g_str + .3, u=STRc[0], v=STRc[1] + .03, dist=30, incl=54, giro=-10),
        dict(t=S1, u=STRc[0], v=STRc[1] + .03, dist=26, incl=54, giro=-6)]
toma("strat_1c", SB1, S1, pc, camc, sol=[-30, 58, 40], desenfoque=7, focoRango=.2,
     estrella=["«Stratholme no tiene herrero amable» → el martillo del juego sobre la ciudad, tachado con una X roja → principio 2 (la frase se vuelve gesto)"],
     anclas=dict(capilla_c=[*CAPc, 2.0], puertas=[*PUEc, 2.0]))
HUECOS["strat_1b"] = [[round(c_cru - .05, 2), round(E("strat_1_1") + .2, 2), "grupo de cinco contra la Cruzada Escarlata en el lado vivo de Stratholme"],
                      [round(d_mod - .1, 2), round(E("strat_1_2") + .2, 2), "un jefe de Stratholme cayendo (lado vivo)"],
                      [round(f_tim - .05, 2), round(f_rec - .1, 2), "Timmy el Cruel / Ramstein el Glotón en Stratholme"]]

# ======================================================================= oeste_1 · TIERRAS DE LA PESTE DEL OESTE: los obreros escarlata de Vega del Amparo (farmeo 13)
# Papel peste_norte + losa de la Peste del OESTE con su mapa M (Vega del Amparo, El Baluarte, Campamento del Orvallo…).
# Forma PROPIA: la cámara arranca sobre la Peste del Este (donde acabó strat_1c) y se DESLIZA de lado hacia el oeste («justo al
# lado»), abriendo para que se lean los dos vecinos; luego baja en picado al pueblo y se queda MUY cerca (dist 12-14) en una
# órbita corta; al final sale alta y se inclina AL SUR («toca bajar hacia el fuego»), sin 3D grande (0 %: es una toma de ubicar
# y de ruta). Enriquecida con árboles, setas y utilería DEL JUEGO del bioma plagueland y de generic_human (U16, biblioteca).
# Dirección por frase:
#  «Peste del Oeste» → la losa sube con glow pardo · «entre Tirisfal y la Peste del Este» → letreros a cada lado y dos
#    corchetes punteados que señalan la losa · «campos podridos» → niebla parda baja y crecen árboles secos y setas de la Peste
#  «granjas vacías» → tres granjas del mapa con su pajar, carreta y letrina del juego, sellos GRISES · «al norte, Vega del Amparo»
#    → la cámara sube al pueblo, sello dorado
#  «Farmeo número trece» → letrero grande · HUECO A (clip): obreros de la Cruzada trabajando
#  ★ «Son trece, y están todos juntos» → trece estandartes escarlata brotan uno tras otro en los talleres del pueblo y un
#    contador sube de 1 a 13
#  «Uno de cada tres suelta tela rúnica» → sobre uno de cada tres estandartes aparece la Tela rúnica (4 de 13) · «tres de
#    plata» → moneda de plata · HUECO B (clip): «Lo bueno… amontonados»
#  ★ «La ruta… de taller en taller» → la ruta en oro pasa por los cinco talleres y los estandartes CAEN a su paso; «el primero ya
#    volvió a su puesto» → el primero vuelve a brotar con el reloj de bolsillo del juego: «YA VOLVIÓ» · HUECO C (clip): «Nadie
#    les paga horas extra, pero ahí siguen»
#  «vender y reparar… campamento de tu facción» → dos vuelos desde el pueblo: El Baluarte (Horda) y Campamento del Orvallo
#    (Alianza) con su estandarte · «o vuelas a una capital» → Entrañas (Tirisfal) y Forjaz (fuera del papel, al sur)
#  «cerramos el norte» → la losa baja y el papel se apaga · «toca bajar hacia el fuego» → flecha naranja al sur y brasas en el
#    borde sur del papel (siguiente toma: Estepas Ardientes)
# Posiciones APROXIMADAS: pueblo, talleres, granjas y campamentos a ojo sobre el mapa M (cuadrícula po_rej, 8-dic).
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.dirname(V)))
from nucleo.atlas3d.biblioteca import modelos

O0, O1 = ESC["oeste_1"][0], ESC["oeste_1"][1]
(OX0, OY0), (OX1, OY1) = RZM["zonas"]["peste_oeste"]["rect"]


def MPO(fu, fv):
    """fracción del mapa M de la Peste del Oeste → u,v del papel peste_norte."""
    x, y = OX0 + fu * (OX1 - OX0), OY0 + fv * (OY1 - OY0)
    return [round((x - NX0) / (NX1 - NX0), 4), round((y - NY0) / (NY1 - NY0), 4)]


a_oes, a_tir, a_est, a_cam, a_gra, a_nor, a_veg = (W("oeste_1_0", "Oeste"), W("oeste_1_0", "Tirisfal"), W("oeste_1_0", "Este"),
    W("oeste_1_0", "campos"), W("oeste_1_0", "granjas"), W("oeste_1_0", "norte"), W("oeste_1_0", "Vega"))
b_farm, b_veg, b_obr, b_cru, b_niv, b_son, b_jun = (W("oeste_1_1", "Farmeo"), W("oeste_1_1", "Vega"), W("oeste_1_1", "obreros"),
    W("oeste_1_1", "Cruzada"), W("oeste_1_1", "nivel"), W("oeste_1_1", "Son"), W("oeste_1_1", "juntos"))
c_uno, c_tel, c_mue, c_pla, c_bue, c_amo = (W("oeste_1_2", "Uno"), W("oeste_1_2", "tela"), W("oeste_1_2", "muerte"),
    W("oeste_1_2", "plata"), W("oeste_1_2", "bueno"), W("oeste_1_2", "amontonados"))
d_rut, d_tal, d_ter, d_pri, d_vol, d_nad, d_ext, d_sig = (W("oeste_1_3", "ruta"), W("oeste_1_3", "taller"), W("oeste_1_3", "terminas"),
    W("oeste_1_3", "primero"), W("oeste_1_3", "volvio"), W("oeste_1_3", "Nadie"), W("oeste_1_3", "extra"), W("oeste_1_3", "siguen"))
e_ven, e_cam, e_fac, e_vue, e_cap, e_cer, e_nor, e_baj, e_fue = (W("oeste_1_4", "vender"), W("oeste_1_4", "campamento"),
    W("oeste_1_4", "faccion"), W("oeste_1_4", "vuelas"), W("oeste_1_4", "capital"), W("oeste_1_4", "cerramos"), W("oeste_1_4", "norte"),
    W("oeste_1_4", "bajar"), W("oeste_1_4", "fuego"))

VEG0 = MPO(.46, .16)
TALL0 = [MPO(.42, .14), MPO(.455, .125), MPO(.495, .14), MPO(.50, .185), MPO(.44, .19)]      # cinco talleres del pueblo (a ojo)
GRA0 = [MPO(.38, .55), MPO(.52, .58), MPO(.58, .52)]                                      # granjas de los campos (a ojo)
BAL0, ORV0 = MPO(.28, .59), MPO(.47, .84)                                                 # El Baluarte (H) · Campamento del Orvallo (A)
losaO, POLO = ZONA("peste_norte", "peste_oeste", [(a_oes - .1, e_cer + .2)], puntos=[VEG0, *TALL0, *GRA0, BAL0, ORV0])
VEG, BAL, ORV = (adentro(POLO, p) for p in (VEG0, BAL0, ORV0))
TALL = [adentro(POLO, p) for p in TALL0]
GRA = [adentro(POLO, p) for p in GRA0]
losaO[0].update(brillo="#d8b06a", brilloAncho=2.4, tinte="#b8a070", tinteK=.15, gris=.1)
CEN_O = [round(sum(p[0] for p in POLO) / len(POLO), 4), round(sum(p[1] for p in POLO) / len(POLO), 4)]
PARDO = "#c8a878"

po = [PAPEL("peste_norte", gris=[[O0, .28], [e_cer, .28], [e_cer + .8, .5]],
            sat=[[O0, .7], [a_oes + .4, .55], [e_cer, .55], [e_cer + .8, .35], [O1, .35]])] + losaO
# «entre Tirisfal y las Tierras de la Peste del Este» → letreros a cada lado y dos corchetes punteados hacia la losa
BORDE_O, BORDE_E = off(CEN_O, -6.0, .5), off(CEN_O, 6.5, .5)
po += [LET(a_tir - .1, a_cam - .1, TIR, "TIRISFAL", sub="al oeste", dy=3.6, px=26),
       dict(tipo="ruta", ruta=[TIR, BORDE_O], t0=a_tir, dur=.7, color="#e9d29a", borde="#2a1c0a", ancho=.24, guion=.6, hueco=.45, dy=.12,
            op=[[a_tir, 1], [a_cam, 1], [a_cam + .5, 0]]),
       LET(a_est - .1, a_cam + .3, off(MIDZ, -4.0, 0), "PESTE DEL ESTE", sub="al este", dy=3.6, px=26),
       dict(tipo="ruta", ruta=[off(MIDZ, -4.0, 0), BORDE_E], t0=a_est, dur=.7, color="#9be06a", borde="#14240a", ancho=.24, guion=.6, hueco=.45,
            dy=.12, op=[[a_est, 1], [a_cam + .3, 1], [a_cam + .8, 0]]),
       LET(a_oes - .05, a_tir - .2, CEN_O, "PESTE DEL OESTE", sub="Tierras de la Peste", dy=4.6, px=30)]
# «campos podridos» → niebla parda baja + árboles secos, tocones y setas DEL JUEGO (bioma plagueland) que crecen en la losa
HUE_V = [[round(VEG[0] + 3.4 * math.cos(a) / 100, 4), round(VEG[1] + 2.6 * math.sin(a) / 56.25, 4)] for a in [i * math.pi / 8 for i in range(16)]]
HUE_G = [[[round(g[0] + 1.4 * math.cos(a) / 100, 4), round(g[1] + 1.1 * math.sin(a) / 56.25, 4)] for a in [i * math.pi / 6 for i in range(12)]]
         for g in GRA]
OP_A = [[a_cam - .2, 0], [a_cam + .2, 1], [e_cer - .2, 1], [e_cer + .3, 0]]
po += [dict(tipo="niebla", n=34, poligono=POLO, color="#9a8a5a", tam=5, alto=.9, deriva=[.002, .0008], semilla=91,
            op=[[a_cam - .1, 0], [a_cam + 1.4, .28], [e_cer - .4, .28], [e_cer + .3, 0]]),
       dict(tipo="arboles", poligono=POLO, huecos=[HUE_V, *HUE_G], n=22, semilla=61, alto=1.3, crecer=[a_cam - .1, a_cam + 1.6], op=OP_A,
            modelos=modelos("plagueland", "arbol", incluir="plaguelandtree|stump")),
       dict(tipo="arboles", poligono=POLO, huecos=[HUE_V, *HUE_G], n=16, semilla=67, alto=.32, crecer=[a_cam + .1, a_cam + 1.8], op=OP_A,
            modelos=modelos("plagueland", "arbusto", incluir="mushroom|westernbush"))]
# «granjas vacías» → pajar, carreta y letrina del juego en las tres granjas, sellos GRISES
UT_G = [("plaguelandhaystack", .7, 20), ("plaguewagon", .6, 140), ("outhousetrapped", .7, 260)]
for k, (g, (nom, al, gi)) in enumerate(zip(GRA, UT_G)):
    po += [dict(tipo="arboles", puntos=[[*g, al, gi]], semilla=70 + k, alto=al, crecer=[a_gra + k * .2, a_gra + .6 + k * .2], op=OP_A,
                modelos=modelos("plagueland", "utileria", incluir=nom)),
           dict(tipo="sello", u=g[0], v=g[1], radio=1.0, color="#9a9a9a", t0=a_gra + k * .2, dur=.5, gira=2, semilla=501 + k,
                op=[[a_gra + k * .2 - .1, 0], [a_gra + k * .2, 1], [a_veg, 1], [a_veg + .6, 0]])]
po += [LET(a_gra, a_veg - .1, GRA[1], "GRANJAS VACÍAS", sub="campos podridos", dy=3.2, px=24)]
# «al norte, Vega del Amparo» → sello dorado en el pueblo; utilería de taller del juego (leña, tablones, cajas de grano)
po += [dict(tipo="sello", u=VEG[0], v=VEG[1], radio=2.2, color="#ffd27a", t0=a_veg - .05, dur=.6, gira=3, haz=5, semilla=511,
            op=[[a_veg - .1, 0], [a_veg, 1], [b_obr - .3, 1], [b_obr + .2, 0]]),
       LET(a_veg - .05, b_farm - .1, VEG, "VEGA DEL AMPARO", sub="al norte", dy=4.4, px=28),
       dict(tipo="arboles", puntos=[[*off(TALL[0], -.5, .4), .45, 30], [*off(TALL[2], .5, -.3), .45, 200], [*off(TALL[4], -.4, .3), .45, 110]],
            semilla=81, alto=.45, crecer=[a_veg, a_veg + .8], op=OP_A, modelos=modelos("generic_human", "utileria", incluir="firewoodpile01")),
       dict(tipo="arboles", puntos=[[*off(TALL[1], .5, .4), .4, 80], [*off(TALL[3], .5, .4), .4, 10]], semilla=83, alto=.4, medida="mayor",
            crecer=[a_veg + .2, a_veg + 1.0], op=OP_A, modelos=modelos("generic_human", "utileria", incluir="deadminelumberpilesmall")),
       dict(tipo="arboles", puntos=[[*off(TALL[2], -.3, .6), .35, 45], [*off(TALL[4], .5, -.4), .35, 0]], semilla=85, alto=.35,
            crecer=[a_veg + .3, a_veg + 1.1], op=OP_A, modelos=modelos("generic_human", "utileria", incluir="crategrainempty"))]
# «Farmeo número trece» → letrero grande
po += [LET(b_farm - .05, b_son - .2, off(VEG, 0, -1.2), "FARMEO 13", sub="obreros de la Cruzada Escarlata", dy=3.9, px=34),
       dict(tipo="nova", u=VEG[0], v=VEG[1], radio=2.0, t0=b_veg, t1=b_veg + 1.0, cada=1.0, color="#ffd27a", intensidad=12),
       dict(tipo="sello", u=VEG[0], v=VEG[1], radio=2.6, color="#d0202a", t0=b_cru - .05, dur=.6, gira=3, haz=6, semilla=521,
            op=[[b_cru - .1, 0], [b_cru, 1], [b_son - .2, 1], [b_son + .3, 0]]),
       LET(b_niv - .05, b_son - .2, off(VEG, -2.6, .8), "NIVEL 55-57", dy=3.4, px=28)]
# ★ «Son trece, y están todos juntos» → trece estandartes escarlata brotan uno tras otro en los cinco talleres + contador 1 → 13
REP = [3, 3, 3, 2, 2]
OBR, ki = [], 0
for ti, (tp, n) in enumerate(zip(TALL, REP)):
    for j in range(n):
        a = 2 * math.pi * j / n + ti
        OBR.append((ti, off(tp, .55 * math.cos(a), .45 * math.sin(a))))
t_pop = [b_son - .1 + .09 * k for k in range(13)]
ORDEN_T = [0, 1, 2, 3, 4]
paso = [d_rut + .3 + 1.0 * i for i in range(5)]                                 # la ruta llega a cada taller
CAE = {k: paso[ti] + .25 for k, (ti, _) in enumerate(OBR)}                   # cae al paso de la ruta
for k, (ti, p) in enumerate(OBR):
    po += [dict(tipo="bandera", u=p[0], v=p[1], alto=1.1, t0=t_pop[k], t1=CAE[k], color="#b0141c", orla="#f0e6d0", emblema="leon",
                giro=-12 + 2 * k)]
for k in range(13):
    po += [LET(t_pop[k], t_pop[k + 1] if k < 12 else c_uno - .1, off(VEG, 2.6, -.6), f"{k + 1}", sub="obreros" if k == 12 else None,
               dy=3.4, px=42)]
po += [LET(b_jun - .05, c_uno - .1, off(VEG, -2.4, -1.0), "TODOS JUNTOS", sub="un solo pueblo", dy=3.0, px=26)]
# «Uno de cada tres suelta tela rúnica» → la Tela rúnica sobre uno de cada tres (4 de 13) · «tres de plata» → moneda de plata
for j, k in enumerate([0, 3, 6, 9]):
    p = OBR[k][1]
    po += [dict(tipo="lamina", imagen=icono_grande("inv_fabric_purplefire_01"), u=p[0], v=p[1], ancho=.8, giro=-6 + 4 * j, t0=c_tel - .1 + .12 * j,
                dur=.4, alto=2.2, dy=.2, borde="#b07cff", op=[[c_tel - .15 + .12 * j, 0], [c_tel + .12 * j, 1], [c_bue - .3, 1], [c_bue, 0]])]
po += [LET(c_uno - .05, c_bue - .2, off(VEG, -2.6, 1.4), "1 DE CADA 3", sub="suelta Tela rúnica", dy=3.4, px=28),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_03"), u=off(VEG, 2.6, 1.2)[0], v=off(VEG, 2.6, 1.2)[1], ancho=1.1, giro=6,
            t0=c_pla - .15, dur=.4, alto=2.4, dy=.2, borde="#c0c0c8", op=[[c_pla - .2, 0], [c_pla - .05, 1], [c_bue - .3, 1], [c_bue, 0]]),
       LET(c_pla - .1, c_bue - .2, off(VEG, 2.6, 1.2), "~3 DE PLATA", sub="por muerte, con el vendedor", dy=3.9, px=26),
       LET(c_bue - .05, c_amo - .1, off(VEG, 0, -1.4), "LO BUENO", sub="no es el botín", dy=3.6, px=30),
       dict(tipo="sello", u=VEG[0], v=VEG[1], radio=1.8, color="#e9d29a", t0=W("oeste_1_2", "uno", 1) - .05, dur=.5, gira=2, semilla=523,
            op=[[W("oeste_1_2", "uno", 1) - .1, 0], [W("oeste_1_2", "uno", 1), 1], [c_amo, 1], [c_amo + .4, 0]]),
       dict(tipo="nova", u=VEG[0], v=VEG[1], radio=3.0, t0=c_amo, t1=d_rut - .2, cada=.9, color="#ff3a24", intensidad=16),
       LET(c_amo - .05, d_rut - .2, off(VEG, 0, -1.4), "AMONTONADOS", sub="13 en un solo pueblo", dy=3.6, px=32)]
# ★ «La ruta… de taller en taller» → ruta en oro por los cinco talleres (los estandartes caen a su paso) y de vuelta al primero
RUTA_T = [off(TALL[0], -.6, .9)] + [off(t, 0, .7) for t in TALL] + [off(TALL[0], 0, .7)]
po += [dict(tipo="ruta", ruta=RUTA_T, t0=d_rut + .1, dur=5.4, color="#ffd27a", borde="#3a2608", ancho=.11, guion=.32, hueco=.3, dy=.1,
            op=[[d_rut, 1], [d_nad - .2, 1], [d_nad + .3, 0]]),
       LET(d_tal - .1, d_ter - .1, off(VEG, -2.8, 1.6), "DE TALLER EN TALLER", dy=3.2, px=24)]
# «el primero ya volvió a su puesto» → los tres del primer taller vuelven a brotar con el reloj de bolsillo del juego
for k, (ti, p) in enumerate(OBR):
    if ti == 0:
        po += [dict(tipo="bandera", u=p[0], v=p[1], alto=1.1, t0=d_pri + .1 * k, t1=O1, color="#b0141c", orla="#f0e6d0", emblema="leon",
                    giro=-12 + 2 * k)]
    else:                                                                        # tras el clip C ya están todos de vuelta
        po += [dict(tipo="bandera", u=p[0], v=p[1], alto=1.1, t0=d_sig + .3 + .05 * k, t1=e_cer + .2, color="#b0141c", orla="#f0e6d0",
                    emblema="leon", giro=-12 + 2 * k)]
po += [dict(tipo="nova", u=TALL[0][0], v=TALL[0][1], radio=1.4, t0=d_pri, t1=d_vol + 1.0, cada=1.0, color="#ffd27a", intensidad=16),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_pocketwatch_01"), u=off(TALL[0], -1.1, -.6)[0], v=off(TALL[0], -1.1, -.6)[1], ancho=1.0,
            giro=-8, t0=d_pri - .1, dur=.4, alto=2.6, dy=.2, borde="#e9d29a", op=[[d_pri - .15, 0], [d_pri, 1], [d_nad - .3, 1], [d_nad, 0]]),
       LET(d_vol - .1, d_nad - .2, off(TALL[0], -1.1, -.6), "YA VOLVIÓ", sub="a su puesto", dy=4.4, px=28)]
# «vender y reparar… campamento de tu facción» → vuelos del pueblo a El Baluarte (Horda) y al Campamento del Orvallo (Alianza)
po += [flecha(VEG, BAL, e_cam - .1, ROJO_H, dur=1.2, ancho=.5, arco=2.6, curva=.08, op=[[e_cer, 1], [e_cer + .5, 0]]),
       flecha(VEG, ORV, e_cam + .1, AZUL_A, dur=1.4, ancho=.5, arco=2.6, curva=-.06, op=[[e_cer, 1], [e_cer + .5, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_bannerpvp_01"), u=BAL[0], v=BAL[1], ancho=1.4, giro=8, t0=e_fac - .2, dur=.4, alto=2.4, dy=.2,
            borde=ROJO_H, op=[[e_fac - .25, 0], [e_fac - .1, 1], [e_cer, 1], [e_cer + .5, 0]]),
       LET(e_fac - .1, e_cer, BAL, "EL BALUARTE", sub="Horda", dy=4.2, px=24),
       dict(tipo="lamina", imagen=icono_grande("inv_bannerpvp_02"), u=ORV[0], v=ORV[1], ancho=1.4, giro=-8, t0=e_fac, dur=.4, alto=2.4, dy=.2,
            borde=AZUL_A, op=[[e_fac - .05, 0], [e_fac + .1, 1], [e_cer, 1], [e_cer + .5, 0]]),
       LET(e_fac, e_cer, ORV, "CAMPAMENTO DEL ORVALLO", sub="Alianza", dy=4.2, px=24),
       dict(tipo="lamina", imagen=icono_grande("trade_blacksmithing"), u=off(VEG, 0, 2.0)[0], v=off(VEG, 0, 2.0)[1], ancho=1.0, giro=4,
            t0=e_ven - .1, dur=.4, alto=2.4, dy=.2, borde="#8a8a8a", op=[[e_ven - .15, 0], [e_ven, 1], [e_cap, 1], [e_cap + .5, 0]])]
# «o vuelas a una capital» → Entrañas (Tirisfal) y Forjaz (fuera del papel, al sur)
FOR = [.47, .985]
po += [flecha(VEG, TIR, e_vue - .05, ROJO_H, dur=1.2, ancho=.6, arco=4.0, curva=.06, op=[[e_cer + .3, 1], [e_cer + .8, 0]]),
       flecha(VEG, FOR, e_vue + .15, AZUL_A, dur=1.4, ancho=.6, arco=5.0, curva=-.04, op=[[e_cer + .3, 1], [e_cer + .8, 0]]),
       LET(e_cap - .1, e_cer + .3, TIR, "ENTRAÑAS", sub="capital de la Horda", dy=3.8, px=24),
       LET(e_cap, e_cer + .3, off(FOR, 0, -2.0), "FORJAZ ↓", sub="capital de la Alianza", dy=3.4, px=24)]
# «toca bajar hacia el fuego» → flecha naranja al sur y brasas en el borde sur del papel
FUE_S = [.52, .965]
po += [flecha(off(CEN_O, 0, 3.0), FUE_S, e_baj - .1, "#ff8a3a", dur=1.6, ancho=1.2, arco=3.4, curva=.02),
       dict(tipo="fuego", puntos=[[*off(FUE_S, -2.0, 0), .9, .2], [*FUE_S, 1.1, .2], [*off(FUE_S, 2.2, .2), .8, .2]], llamas=6, chispas=22,
            humo=3, luzInt=6, viento=[.2, -.3], semilla=53, op=[[e_baj, 0], [e_fue, 1], [O1, 1]]),
       LET(e_fue - .05, O1, off(FUE_S, 0, -1.6), "AL SUR: EL FUEGO", dy=4.0, px=30)]
camo = [dict(t=O0, u=MIDZ[0] - .03, v=MIDZ[1] - .03, dist=44, incl=52, giro=-16),
        dict(t=a_oes + .4, u=(MIDZ[0] + CEN_O[0]) / 2, v=CEN_O[1], dist=52, incl=54, giro=2),
        dict(t=a_tir + .3, u=CEN_O[0] - .01, v=CEN_O[1] + .01, dist=60, incl=55, giro=12),
        dict(t=a_cam + .3, u=CEN_O[0], v=CEN_O[1] + .05, dist=38, incl=58, giro=18),
        dict(t=a_veg + .2, u=VEG[0], v=VEG[1] + .03, dist=24, incl=60, giro=12),
        dict(t=b_farm + .5, u=VEG[0], v=VEG[1] - .005, dist=26, incl=60, giro=6),
        dict(t=b_son, u=VEG[0], v=VEG[1] - .015, dist=21, incl=64, giro=0),
        dict(t=c_bue, u=VEG[0], v=VEG[1] - .015, dist=20, incl=66, giro=-10),
        dict(t=d_tal, u=VEG[0], v=VEG[1] - .015, dist=22, incl=64, giro=-22),
        dict(t=d_nad, u=VEG[0], v=VEG[1] - .015, dist=21, incl=63, giro=-34),
        dict(t=e_ven + .3, u=(VEG[0] + ORV[0]) / 2, v=(VEG[1] + ORV[1]) / 2, dist=40, incl=56, giro=-18),
        dict(t=e_cap + .2, u=CEN_O[0] - .03, v=CEN_O[1] + .06, dist=58, incl=52, giro=-8),
        dict(t=e_cer + .3, u=CEN_O[0], v=CEN_O[1] + .14, dist=62, incl=48, giro=0),
        dict(t=O1, u=.52, v=.70, dist=58, incl=47, giro=0)]
toma("oeste_1", O0, O1, po, camo, sol=[-30, 58, 40], desenfoque=[[O0, 7], [b_son, 9], [d_nad, 9], [e_ven, 7]], focoRango=.2,
     estrella=["«Son trece, y están todos juntos» → trece estandartes escarlata brotan en los talleres con un contador de 1 a 13 → principio 1 (el número se ve contar)",
               "«el primero ya volvió a su puesto» → la ruta en oro tumba los estandartes a su paso y el primero vuelve a brotar con el reloj de bolsillo del juego → principio 2 (la frase se vuelve gesto)"],
     anclas=dict(vega=[*VEG, 2.0], baluarte=[*BAL, 2.0], orvallo=[*ORV, 2.0]))
HUECOS["oeste_1"] = [[round(b_obr - .1, 2), round(b_son - .15, 2), "obreros de la Cruzada Escarlata trabajando en Vega del Amparo (Peste del Oeste)"],
                     [round(c_bue - .1, 2), round(E("oeste_1_2") + .1, 2), "jugador farmeando a los obreros amontonados de Vega del Amparo"],
                     [round(d_nad - .1, 2), round(E("oeste_1_3") + .1, 2), "obreros escarlata de Vega del Amparo trabajando (reaparecen)"]]

# ======================================================================= est_1 · ESTEPAS ARDIENTES: los campamentos Roca Negra (farmeo 14)
# Papel reinos_sur + losa de las Estepas Ardientes con su mapa M (Montaña Roca Negra, Altar de las Tormentas, Pilar de Ceniza…).
# Forma PROPIA (≠ oeste_1 travelling lateral, ≠ K5 de Bandas): la cámara ENTRA BAJA desde el sur (Crestagrana) en contrapicado
# hacia el volcán y sube; luego ÓRBITA lenta que recorre el círculo Altar ↔ Pilar; los escorpiones se ven de paso por el oeste y
# al final la cámara queda BAJA en el Pilar con el volcán de fondo. Sin 3D grande (toma de ubicar y de ruta). Bioma burningsteppes
# del juego (U16, biblioteca): árboles de ceniza, rocas, esteras orcas, vigas quemadas y respiraderos volcánicos.
# Dirección por frase (★ = improvisado de la voz):
#  «Estepas Ardientes… centro de los Reinos del Este» → losa con glow de brasa · «al sur de la Montaña Roca Negra» → flecha al
#    volcán y estandarte Roca Negra · «al norte de Crestagrana» → flecha al sur · «ceniza, lava» → niebla de ceniza, árboles
#    quemados y fuego en los anillos de lava · «orcos de muy mal humor» → un grunt RUGE (BattleRoar) en el campamento
#  «Farmeo número catorce» → letrero grande · «campamentos» → dos estandartes Roca Negra con esteras y vigas del juego
#  ★ «cinco brujos» → cinco sellos violetas en pentágono alrededor del Altar (HUECO A dentro) · ★ «siete de cada diez» → diez
#    fichas en corro y SIETE se encienden con la Tela rúnica
#  «Pilar de Ceniza… soldados, matadores y brujos» → tres estandartes (HUECO B) · «la mitad» → cinco de diez con tela
#  ★ «entre los dos campamentos haces tu círculo» → ruta en oro CERRADA Altar ↔ Pilar y un grunt la recorre corriendo
#  «escorpiones Cola de fuego» → cinco láminas del escórpido brotan en el oeste (HUECO C) · «nueve de oro la hora» → moneda ·
#    «como los Pilapiedra de Silithus» → flecha al oeste fuera del papel
#  ★ «misma receta de tela y escorpión… sin arena en las botas» → los dos íconos se juntan con un «+»; una nube de ARENA dorada
#    («desierto») cubre la losa y se barre, y la reemplaza la ceniza con el volcán humeando de fondo
# Posiciones APROXIMADAS a ojo sobre el mapa M (est_rej, 8-dic): Altar ~ estructura del anillo de lava del oeste; Pilar (45.3, 52.6)
# del wiki; escorpiones «oeste de las Estepas» sin coordenadas.
S0, S1 = ESC["est_1"][0], ESC["est_1"][1]
(SX0, SY0), (SX1, SY1) = RZM["zonas"]["estepas"]["rect"]
(RX0, RY0), (RX1, RY1) = RECTS["reinos_sur"]["rect"]


def MPE(fu, fv):
    """fracción del mapa M de las Estepas → u,v del papel reinos_sur."""
    x, y = SX0 + fu * (SX1 - SX0), SY0 + fv * (SY1 - SY0)
    return [round((x - RX0) / (RX1 - RX0), 4), round((y - RY0) / (RY1 - RY0), 4)]


a_est, a_cen, a_sur, a_mon, a_nor, a_cre, a_cez, a_lav, a_orc, a_hum = (W("est_1_0", w) for w in
    ("Estepas", "centro", "sur", "Montana", "norte", "Crestagrana", "Ceniza", "lava", "orcos", "humor"))
b_farm, b_cat, b_cam, b_alt, b_cin, b_bru, b_niv, b_sie, b_sue, b_tel = (W("est_1_1", w) for w in
    ("Farmeo", "catorce", "campamentos", "Altar", "cinco", "brujos", "nivel", "siete", "sueltan", "tela"))
c_pil, c_sol, c_mat, c_bru, c_cin, c_mit, c_ent, c_cam, c_hac, c_cir = (W("est_1_2", w) for w in
    ("Pilar", "soldados", "matadores", "brujos", "cincuenta", "mitad", "entre", "campamentos", "haces", "circulo"))
d_pas, d_esc, d_col, d_niv, d_nue, d_oro, d_ori, d_pila, d_sil = (W("est_1_3", w) for w in
    ("paso", "escorpiones", "Cola", "nivel", "nueve", "oro", "original", "Pilapiedra", "Silithus"))
e_mis, e_rec, e_des, e_vol, e_are, e_bot = (W("est_1_4", w) for w in ("misma", "receta", "desierto", "volcan", "arena", "botas"))

MON0 = MPE(.29, .36)
ALT0, PIL0 = MPE(.15, .31), MPE(.453, .526)
LAV0 = [MPE(.19, .27), MPE(.25, .41), MPE(.35, .43)]
ESCO0 = [MPE(.20, .55), MPE(.26, .60), MPE(.31, .53), MPE(.22, .64), MPE(.34, .62)]
losaS, POLS = ZONA("reinos_sur", "estepas", [(a_est - .1, S1 + 1)], puntos=[MON0, ALT0, PIL0, *LAV0, *ESCO0])
MON, ALT, PIL = (adentro(POLS, p) for p in (MON0, ALT0, PIL0))
LAV = [adentro(POLS, p) for p in LAV0]
ESCO = [adentro(POLS, p) for p in ESCO0]
losaS[0].update(brillo="#ff7a2a", brilloAncho=2.6, tinte="#c05020", tinteK=.12, gris=.08)
CEN_S = [round(sum(p[0] for p in POLS) / len(POLS), 4), round(sum(p[1] for p in POLS) / len(POLS), 4)]
CRE = [.70, .90]
MED = [round((ALT[0] + PIL[0]) / 2, 4), round((ALT[1] + PIL[1]) / 2, 4)]
ESC_C = [round(sum(p[0] for p in ESCO) / 5, 4), round(sum(p[1] for p in ESCO) / 5, 4)]
OP_S = [[a_cez - .2, 0], [a_cez + .3, 1], [S1, 1]]

ps = [PAPEL("reinos_sur", gris=.28, sat=[[S0, .7], [a_est + .4, .5], [S1, .5]])] + losaS
ps += [LET(a_est - .05, a_sur - .2, CEN_S, "ESTEPAS ARDIENTES", sub="centro de los Reinos del Este", dy=4.2, px=30),
       dict(tipo="sello", u=CEN_S[0], v=CEN_S[1], radio=2.4, color="#ffb060", t0=a_cen - .05, dur=.6, gira=3, haz=6, semilla=601,
            op=[[a_cen - .1, 0], [a_cen, 1], [a_sur, 1], [a_sur + .4, 0]])]
# «al sur de la Montaña Roca Negra» → flecha al volcán, estandarte Roca Negra y humo · «al norte de Crestagrana» → flecha al sur
ps += [flecha(CEN_S, MON, a_sur - .1, "#ff8a3a", dur=1.0, ancho=.7, arco=2.4, curva=.05, op=[[a_nor, 1], [a_nor + .5, 0]]),
       dict(tipo="bandera", u=off(MON, .8, .4)[0], v=off(MON, .8, .4)[1], alto=1.4, t0=a_mon, t1=S1, color="#2a2a2a", orla="#d04020",
            emblema="montana", giro=10),
       LET(a_mon - .05, a_cre - .2, MON, "MONTAÑA ROCA NEGRA", sub="al norte", dy=4.0, px=26),
       dict(tipo="fuego", puntos=[[*off(MON, -.6, .2), 1.0, .2], [*off(MON, .5, -.3), 1.2, .2]], llamas=4, chispas=18, humo=6, luzInt=5,
            viento=[.15, -.2], semilla=611, op=[[a_mon, 0], [a_mon + .6, 1], [S1, 1]]),
       flecha(CEN_S, CRE, a_nor - .05, "#e9d29a", dur=1.1, ancho=.7, arco=2.4, curva=-.05, op=[[a_cez, 1], [a_cez + .5, 0]]),
       LET(a_cre - .05, a_lav, off(CRE, 0, -1.0), "CRESTAGRANA", sub="al sur", dy=3.6, px=26)]
# «ceniza, lava» → niebla de ceniza oscura, árboles quemados del juego y fuego en los tres anillos de lava
HUE = [[[round(c[0] + r * math.cos(a) / 100, 4), round(c[1] + r * .8 * math.sin(a) / D_S, 4)] for a in [i * math.pi / 6 for i in range(12)]]
       for c, r in ((ALT, 2.0), (PIL, 2.2), (MON, 1.6), (ESC_C, 2.4))]
ps += [dict(tipo="niebla", n=40, poligono=POLS, color="#4a3a34", tam=5, alto=1.0, deriva=[.003, -.001], semilla=621,
            op=[[a_cez - .1, 0], [a_cez + 1.2, .3], [e_des - .2, .3], [e_des + .4, .05], [e_bot - .2, .05], [e_bot + .6, .34], [S1, .34]]),
       dict(tipo="arboles", poligono=POLS, huecos=HUE, n=20, semilla=623, alto=1.2, crecer=[a_cez - .1, a_cez + 1.5], op=OP_S,
            modelos=modelos("burningsteppes", "arbol")),
       dict(tipo="arboles", poligono=POLS, huecos=HUE, n=10, semilla=627, alto=.5, crecer=[a_cez + .1, a_cez + 1.7], op=OP_S,
            modelos=modelos("burningsteppes", "roca")),
       dict(tipo="fuego", puntos=[[*p, .8, .2] for p in LAV], llamas=5, chispas=20, humo=2, luzInt=7, viento=[.1, -.2], semilla=631,
            op=[[a_lav - .1, 0], [a_lav + .3, 1], [S1, 1]]),
       dict(tipo="arboles", puntos=[[*off(p, .7, .3), .5, 40 * k] for k, p in enumerate(LAV)], semilla=633, alto=.5, crecer=[a_lav, a_lav + .8],
            op=OP_S, modelos=modelos("burningsteppes", "utileria", incluir="volcanicvent")),
       LET(a_lav - .05, a_orc - .1, off(LAV[1], 0, .6), "CENIZA Y LAVA", dy=3.4, px=28)]
# «orcos de muy mal humor» → un grunt Roca Negra RUGE en el Altar y otro en el Pilar
GRUNT_P = WX + "/npc_ok/grunt_pelea.glb"
for k, (p, gi) in enumerate(((off(ALT, .9, .6), 200), (off(PIL, -.9, .6), 160))):
    t = a_orc - .1 + .3 * k
    ps += [dict(tipo="modelo", gltf=GRUNT_P, u=p[0], v=p[1], alto=1.5, giro=gi, t0=t, t1=S1, entra="escala",
                anims=[[t, "BattleRoar", 1.0, False], [t + 2.4, "Stand"]])]
ps += [LET(a_hum - .2, b_farm - .1, off(ALT, .9, .2), "DE MUY MAL HUMOR", sub="orcos Roca Negra", dy=3.6, px=28)]
# «Farmeo número catorce: los campamentos Roca Negra» → letrero + dos estandartes Roca Negra con esteras y vigas del juego
ps += [LET(b_farm - .05, b_alt - .1, off(MED, 0, -.8), "FARMEO 14", sub="campamentos Roca Negra", dy=3.9, px=34)]
for k, c in enumerate((ALT, PIL)):
    t = b_cam + .2 * k
    ps += [dict(tipo="bandera", u=off(c, -.7, -.4)[0], v=off(c, -.7, -.4)[1], alto=1.3, t0=t, t1=S1, color="#2a2a2a", orla="#d04020",
                emblema="montana", giro=-8 + 16 * k),
           dict(tipo="sello", u=c[0], v=c[1], radio=1.8, color="#ff5a2a", t0=t, dur=.5, gira=2, semilla=641 + k,
                op=[[t - .1, 0], [t, 1], [b_alt + .6, 1], [b_alt + 1.2, 0]]),
           dict(tipo="arboles", puntos=[[*off(c, .6, -.5), .3, 30], [*off(c, -.4, .7), .3, 120]], semilla=645 + k, alto=.3, medida="mayor",
                crecer=[t, t + .7], op=[[t - .1, 0], [t, 1], [S1, 1]], modelos=modelos("burningsteppes", "utileria", incluir="orcsleepmat")),
           dict(tipo="arboles", puntos=[[*off(c, 1.0, .1), .45, 70 + 50 * k]], semilla=649 + k, alto=.45, crecer=[t + .2, t + .9],
                op=[[t - .1, 0], [t, 1], [S1, 1]], modelos=modelos("burningsteppes", "utileria", incluir="burnedbeam|deadheadboar"))]
ps += [dict(tipo="nova", u=ALT[0], v=ALT[1], radio=1.8, t0=b_alt, t1=b_alt + 1.0, cada=1.0, color="#ff8a3a", intensidad=12),
       LET(b_alt - .05, b_cin - .1, ALT, "ALTAR DE LAS TORMENTAS", dy=4.0, px=26)]
# ★ «cinco brujos» → cinco sellos violetas en pentágono alrededor del Altar (corre dentro del HUECO A del clip)
PENT = [off(ALT, 1.3 * math.sin(2 * math.pi * i / 5), -1.0 * math.cos(2 * math.pi * i / 5)) for i in range(5)]
for i, p in enumerate(PENT):
    t = b_cin + .12 * i
    ps += [dict(tipo="sello", u=p[0], v=p[1], radio=.55, color=MORADO, t0=t, dur=.4, gira=2, semilla=651 + i,
                op=[[t - .1, 0], [t, 1], [b_sie - .3, 1], [b_sie, 0]])]
ps += [dict(tipo="ruta", ruta=[PENT[i] for i in (0, 2, 4, 1, 3, 0)], t0=b_bru, dur=1.2, color=MORADO, borde="#1a0a2a", ancho=.08, guion=.3,
            hueco=.2, dy=.1, op=[[b_bru, 1], [b_sie - .3, 1], [b_sie, 0]]),
       dict(tipo="bandera", u=off(ALT, .2, -1.4)[0], v=off(ALT, .2, -1.4)[1], alto=1.2, t0=b_bru, t1=b_sie, color="#3a1a5a", orla="#b07cff",
            emblema="ojo", giro=4),
       LET(b_cin - .05, b_niv - .1, off(ALT, 0, -1.2), "5 BRUJOS", sub="Roca Negra", dy=3.4, px=30),
       LET(b_niv - .05, b_sie - .1, off(ALT, 0, -1.2), "NIVEL 56-57", dy=3.4, px=30)]
# ★ «siete de cada diez sueltan tela rúnica» → diez fichas en corro; siete se encienden con la Tela rúnica
CORRO = [off(ALT, 1.9 * math.cos(2 * math.pi * i / 10), 1.4 * math.sin(2 * math.pi * i / 10)) for i in range(10)]
for i, p in enumerate(CORRO):
    t = b_sie - .1 + .06 * i
    ps += [dict(tipo="sello", u=p[0], v=p[1], radio=.32, color="#8a7a6a", t0=t, dur=.3, gira=1, semilla=661 + i,
                op=[[t - .1, 0], [t, 1], [c_pil - .2, 1], [c_pil + .2, 0]])]
    if i < 7:
        tt = b_sue + .1 * i
        ps += [dict(tipo="lamina", imagen=icono_grande("inv_fabric_purplefire_01"), u=p[0], v=p[1], ancho=.85, giro=-6 + 2 * i, t0=tt - .05,
                    dur=.3, alto=1.6, dy=.15, borde="#b07cff", op=[[tt - .1, 0], [tt, 1], [c_pil - .2, 1], [c_pil + .2, 0]])]
ps += [LET(b_sie - .05, c_pil - .1, off(ALT, 0, -1.6), "7 DE CADA 10", sub="sueltan Tela rúnica", dy=3.8, px=30)]
# «Pilar de Ceniza… soldados, matadores y brujos» → tres estandartes (HUECO B) · «la mitad» → cinco de diez con tela
ps += [dict(tipo="nova", u=PIL[0], v=PIL[1], radio=2.0, t0=c_pil, t1=c_pil + 1.0, cada=1.0, color="#ff8a3a", intensidad=12),
       LET(c_pil - .05, c_sol - .1, PIL, "PILAR DE CENIZA", dy=4.0, px=28)]
for k, (tt, em, col, txt) in enumerate(((c_sol, "montana", "#5a1a10", "SOLDADOS"), (c_mat, "dragon", "#6a2a10", "MATADORES"),
                                        (c_bru, "ojo", "#3a1a5a", "BRUJOS"))):
    p = off(PIL, -1.4 + 1.4 * k, -1.0)
    ps += [dict(tipo="bandera", u=p[0], v=p[1], alto=1.2, t0=tt - .1, t1=c_ent, color=col, orla="#e0a060", emblema=em, giro=-10 + 10 * k),
           LET(tt - .1, (c_mat, c_bru, c_cin)[k] - .1, off(PIL, 0, -1.2), txt, sub="Roca Negra", dy=3.4, px=30)]
ps += [LET(c_cin - .05, c_mit - .1, off(PIL, 0, -1.2), "NIVEL 55-57", dy=3.4, px=30)]
CORRO_P = [off(PIL, 1.9 * math.cos(2 * math.pi * i / 10), 1.4 * math.sin(2 * math.pi * i / 10)) for i in range(10)]
for i, p in enumerate(CORRO_P):
    t = c_mit - .15 + .05 * i
    ps += [dict(tipo="sello", u=p[0], v=p[1], radio=.32, color="#8a7a6a", t0=t, dur=.3, gira=1, semilla=671 + i,
                op=[[t - .1, 0], [t, 1], [c_ent - .1, 1], [c_ent + .3, 0]])]
    if i % 2 == 0:
        tt = c_mit + .15 + .08 * i
        ps += [dict(tipo="lamina", imagen=icono_grande("inv_fabric_purplefire_01"), u=p[0], v=p[1], ancho=.85, giro=4 - 2 * i, t0=tt - .05,
                    dur=.3, alto=1.6, dy=.15, borde="#b07cff", op=[[tt - .1, 0], [tt, 1], [c_ent - .1, 1], [c_ent + .3, 0]])]
ps += [LET(c_mit - .05, c_ent - .1, off(PIL, 0, -1.6), "LA MITAD", sub="suelta Tela rúnica", dy=3.8, px=30)]
# ★ «entre los dos campamentos haces tu círculo» → ruta en oro CERRADA Altar ↔ Pilar y un grunt que la recorre corriendo
CIR = [off(ALT, 1.4, .9), off(MED, 0, 1.6), off(PIL, -1.0, 1.2), off(PIL, 1.2, 0), off(PIL, -.6, -1.3), off(MED, 0, -1.4),
       off(ALT, 1.0, -1.2), off(ALT, -1.2, 0), off(ALT, 1.4, .9)]
T_C, DUR_C = c_ent + .1, 4.2
ps += [dict(tipo="ruta", ruta=CIR, t0=T_C, dur=DUR_C, color=ORO, borde="#3a2608", ancho=.12, guion=.34, hueco=.28, dy=.1,
            op=[[T_C, 1], [d_esc, 1], [d_esc + .5, .35], [S1, .35]]),
       dict(tipo="modelo", gltf=GRUNT, u=CIR[0][0], v=CIR[0][1], alto=1.3, anim="Run", t0=T_C, t1=T_C + DUR_C + .2, entra="escala",
            camina=[[T_C + i * DUR_C / (len(CIR) - 1), u, v] for i, (u, v) in enumerate(CIR)]),
       LET(c_cam - .1, d_pas - .1, off(MED, 0, -.2), "HACES TU CÍRCULO", sub="Altar ↔ Pilar", dy=3.6, px=30)]
# «escorpiones Cola de fuego» → cinco láminas del escórpido brotan en el oeste (HUECO C dentro) · «nueve de oro» → moneda
for i, p in enumerate(ESCO):
    t = d_esc - .1 + .1 * i
    ps += [dict(tipo="lamina", imagen=icono_grande("ability_hunter_pet_scorpid"), u=p[0], v=p[1], ancho=1.25, giro=-10 + 5 * i, t0=t, dur=.35,
                alto=1.8, dy=.15, borde="#ff8a3a", op=[[t - .05, 0], [t + .1, 1], [e_des, 1], [e_des + .4, 0]])]
ps += [LET(d_col - .1, d_niv - .1, off(ESC_C, 0, -1.4), "COLA DE FUEGO", sub="escorpiones, de paso", dy=3.8, px=30),
       dict(tipo="nova", u=ESC_C[0], v=ESC_C[1], radio=2.2, t0=d_col + .4, t1=d_col + 1.4, cada=1.0, color="#ff5a2a", intensidad=12),
       LET(d_niv - .05, d_nue - .1, off(ESC_C, 0, -1.4), "NIVEL 52-57", dy=3.8, px=30),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_01"), u=off(ESC_C, 2.2, -.4)[0], v=off(ESC_C, 2.2, -.4)[1], ancho=1.1, giro=6,
            t0=d_nue - .15, dur=.4, alto=2.4, dy=.2, borde=ORO, op=[[d_nue - .2, 0], [d_nue - .05, 1], [e_mis - .2, 1], [e_mis + .2, 0]]),
       LET(d_nue - .1, d_pila - .1, off(ESC_C, 2.2, -.4), "~9 ORO / HORA", sub="en el juego original", dy=4.0, px=28)]
# «como los Pilapiedra de Silithus» → flecha al oeste fuera del papel
SIL = [.015, .62]
ps += [flecha(off(ESC_C, -1.6, 0), SIL, d_pila - .15, "#e9c070", dur=1.2, ancho=.6, arco=3.0, curva=.04, op=[[e_mis, 1], [e_mis + .4, 0]]),
       LET(d_pila - .1, e_mis - .1, off(ESC_C, -3.2, -1.6), "← COMO EN SILITHUS", sub="los Pilapiedra", dy=3.4, px=26)]
# ★ «misma receta de tela y escorpión» → los dos íconos con un «+» · «desierto» → ARENA dorada que se barre y vuelve la ceniza
RCP = off(PIL, -2.6, -2.2)
for k, (ico, bo) in enumerate((("inv_fabric_purplefire_01", "#b07cff"), ("ability_hunter_pet_scorpid", "#ff8a3a"))):
    p = off(RCP, -1.0 + 2.0 * k, 0)
    t = e_rec - .1 + .4 * k
    ps += [dict(tipo="lamina", imagen=icono_grande(ico), u=p[0], v=p[1], ancho=1.5, giro=-6 + 12 * k, t0=t, dur=.4, alto=2.8, dy=.2, borde=bo,
                op=[[t - .05, 0], [t + .1, 1], [e_vol, 1], [e_vol + .4, 0]])]
ps += [LET(e_rec - .05, e_des - .1, off(RCP, 0, -.6), "TELA + ESCORPIÓN", sub="la misma receta", dy=4.6, px=28),
       dict(tipo="niebla", n=44, poligono=POLS, color="#e6c98e", tam=6, alto=1.1, deriva=[-.004, .001], semilla=691,
            op=[[e_des - .2, 0], [e_des + .4, .4], [e_are, .4], [e_bot + .4, 0]]),
       LET(e_des - .05, e_vol - .1, off(RCP, 0, -.6), "COMO EN EL DESIERTO", dy=4.0, px=28),
       dict(tipo="fuego", puntos=[[*off(MON, 0, .4), 1.6, .2]], llamas=6, chispas=30, humo=10, luzInt=9, viento=[.2, -.3], semilla=693,
            op=[[e_vol - .2, 0], [e_vol + .4, 1], [S1, 1]]),
       LET(e_vol - .05, e_are - .1, MON, "CON EL VOLCÁN DE FONDO", dy=4.2, px=28),
       LET(e_are - .05, S1, off(PIL, 0, -1.0), "SIN ARENA EN LAS BOTAS", dy=3.6, px=30)]
cams = [dict(t=S0, u=CRE[0] - .06, v=.86, dist=58, incl=46, giro=-6),
        dict(t=a_est + .6, u=CEN_S[0], v=CEN_S[1] + .08, dist=56, incl=48, giro=-4),
        dict(t=a_mon + .2, u=(CEN_S[0] + MON[0]) / 2, v=MON[1] + .06, dist=44, incl=50, giro=-12),
        dict(t=a_cre + .2, u=CEN_S[0], v=CEN_S[1] + .07, dist=60, incl=54, giro=-4),
        dict(t=a_lav + .2, u=(ALT[0] + LAV[1][0]) / 2, v=LAV[1][1] + .02, dist=28, incl=58, giro=-16),
        dict(t=a_hum, u=ALT[0] + .015, v=ALT[1] + .012, dist=21, incl=62, giro=-22),
        dict(t=b_cam, u=MED[0], v=MED[1] + .01, dist=36, incl=60, giro=-26),
        dict(t=b_alt, u=ALT[0] + .01, v=ALT[1] + .005, dist=26, incl=62, giro=-30),
        dict(t=b_sie, u=ALT[0] + .01, v=ALT[1] + .005, dist=24, incl=64, giro=-40),
        dict(t=b_tel + .5, u=ALT[0] + .01, v=ALT[1] + .005, dist=23, incl=64, giro=-46),
        dict(t=c_pil + .3, u=PIL[0], v=PIL[1] + .005, dist=26, incl=63, giro=-62),
        dict(t=c_mit, u=PIL[0], v=PIL[1] + .005, dist=24, incl=64, giro=-74),
        dict(t=c_ent + .4, u=MED[0], v=MED[1] + .01, dist=38, incl=62, giro=-80),
        dict(t=c_cir + .6, u=MED[0], v=MED[1] + .01, dist=36, incl=60, giro=-66),
        dict(t=d_col, u=ESC_C[0], v=ESC_C[1] + .01, dist=26, incl=60, giro=-40),
        dict(t=d_pila, u=ESC_C[0] - .04, v=ESC_C[1] + .02, dist=46, incl=56, giro=-14),
        dict(t=e_rec, u=RCP[0] + .02, v=RCP[1] + .04, dist=34, incl=58, giro=0),
        dict(t=e_vol, u=(PIL[0] + MON[0]) / 2, v=PIL[1] + .02, dist=34, incl=48, giro=-6),
        dict(t=S1, u=(PIL[0] * 2 + MON[0]) / 3, v=PIL[1] + .02, dist=30, incl=46, giro=-10)]
toma("est_1", S0, S1, ps, cams, sol=[30, 50, 40], desenfoque=[[S0, 7], [b_alt, 9], [c_cir, 8], [e_vol, 9]], focoRango=.2,
     estrella=["«cinco brujos… siete de cada diez sueltan tela rúnica» → cinco sellos violetas en pentágono alrededor del Altar y un corro de diez fichas donde se encienden SIETE con la Tela rúnica → principio 1 (el número se ve contar)",
               "«entre los dos campamentos haces tu círculo» → ruta en oro cerrada Altar ↔ Pilar y un grunt que la recorre corriendo → principio 2 (la frase se vuelve gesto)",
               "«sin arena en las botas» → una nube de arena dorada («desierto») cubre las Estepas, se barre y vuelve la ceniza con el volcán humeando → principio 2"],
     anclas=dict(altar=[*ALT, 2.0], pilar=[*PIL, 2.0], montana=[*MON, 2.4]))
HUECOS["est_1"] = [[round(b_cin - .2, 2), round(b_sie - .25, 2), "brujos Roca Negra en el Altar de las Tormentas (Estepas Ardientes)"],
                   [round(c_sol - .2, 2), round(c_mit - .3, 2), "soldados, matadores y brujos Roca Negra en el Pilar de Ceniza (Estepas Ardientes)"],
                   [round(d_niv - .2, 2), round(d_nue - .25, 2), "escorpiones Cola de fuego en las Estepas Ardientes"]]

# ======================================================================= roca_1 · MONTAÑA ROCA NEGRA: las mazmorras completas (farmeo 15) y el cierre del mapa
# TRES tomas con forma propia (8-dic):
#  roca_1a (papel reinos_sur, ~10 s): sigue donde acabó est_1, sobre el volcán. «Farmeo número quince» → letrero grande en la
#    montaña; «Montaña Roca Negra» → el estandarte Roca Negra DEL JUEGO sube del volcán y la lava arde; «al norte de las
#    Estepas» → la losa de las Estepas late; ★ «tiene dos» → los DOS mapas originales de la Guía de mazmorras CAEN sobre el
#    volcán, uno encima del otro (anuncian la mesa de la toma siguiente).
#  roca_1b (mesa oscura, ~32 s): los dos mapas de la Guía apilados EN DIAGONAL (Profundidades abajo a la izquierda, Cumbre
#    FLOTANDO arriba a la derecha) ≠ strat_1b (dos pisos lado a lado en el mismo plano). ★ «nueve… seis… ocho… siete… doce» →
#    TORRES DE MONEDAS que se apilan moneda a moneda, una por mazmorra (Cumbre y Profundidades sobre su propio mapa;
#    Stratholme, Scholomance y La Masacre en la esquina oscura), La Masacre la más alta · «grupo de cinco» → cinco íconos de
#    clase en arco · ★ «tope de cinco entradas por hora» → cinco flechas de oro entran por un RASTRILLO del juego que CAE y
#    cierra (≠ reloj de strat_1b, ≠ sellos en fila de fer_1) · «no es la que más paga» → X roja sobre la torre de La Masacre,
#    que se apaga · ★ «la que tu grupo termina sin morir» → las otras cuatro torres se encienden y un montón de cráneos del
#    juego cae junto a La Masacre en «morir».
#  roca_1c (papel mundo_ruta, ~14 s): «el mapa se cierra» → la cámara se ALEJA desde el volcán hasta ver los dos continentes;
#    las losas de los farmeos suben EN CADENA con su ruta de oro (Kalimdor: Silithus → Un'Goro → Feralas → Baldíos → Cuna del
#    Invierno; Reinos del Este: Peste del Este → Peste del Oeste → Estepas) y ★ cada una deja caer su moneda; ★ al final una
#    ruta cruza el Mare Magnum y queda el letrero «15 FARMEOS».
# Cifras de oro/h = las de la voz (guion verificado). Sin 3D grande (tomas de ubicar y de dato).
from nucleo.atlas3d.biblioteca import modelos as _mod_r
R0, R1 = ESC["roca_1"][0], ESC["roca_1"][1]
r_farm, r_qui, r_maz, r_com, r_mon, r_nor, r_est, r_dos, r_cum, r_pro = (W("roca_1_0", w) for w in
    ("Farmeo", "quince", "mazmorras", "completas", "Montana", "norte", "Estepas", "dos", "Cumbre", "Profundidades"))
s_jue, s_cum, s_nue, s_pro, s_sei, s_str, s_och, s_sch, s_sie, s_mas, s_arr, s_doc = (W("roca_1_1", w) for w in
    ("juego", "Cumbre", "nueve", "Profundidades", "seis", "Stratholme", "ocho", "Scholomance", "siete", "Masacre", "arriba", "doce"))
u_tod, u_gru, u_tope, u_cin, u_ent, u_hor, u_asi, u_paga, u_vue, u_tu, u_ter, u_mor = (W("roca_1_2", w) for w in
    ("Todas", "grupo", "tope", "cinco", "entradas", "hora", "Asi", "paga", "vuelta", "tu", "termina", "morir"))
v_des, v_mapa, v_cie, v_rec, v_kal, v_sil, v_cun, v_inv, v_rei, v_este, v_pes, v_est = (W("roca_1_3", w) for w in
    ("desde", "mapa", "cierra", "recorrimos", "Kalimdor", "Silithus", "Cuna", "Invierno", "Reinos", "Este", "Peste", "Estepas"))
u_cin = W("roca_1_2", "cinco", 1)                                     # «tope de CINCO entradas» (la 2.ª «cinco»)
RA1 = r_cum - .35                                                     # corte 1a → 1b justo antes de «la Cumbre»
RB1 = v_des - .1                                                      # corte 1b → 1c en «Y desde la montaña»
MAZ_R = f"{R}/mapas/mazmorras"
GUIA = "/videos/wow_bandas_9dic/mapas/mazmorras"
COIN = icono_grande("inv_misc_coin_02")

# --------------------------------------------------------------- roca_1a · el volcán: farmeo 15 y «tiene dos»
losaR, _ = ZONA("reinos_sur", "estepas", [(R0 - 2, None)], puntos=[MON0])
losaR[0].update(brillo="#ff7a2a", brilloAncho=2.6, tinte="#c05020", tinteK=.12, gris=.08)
pa = [PAPEL("reinos_sur", gris=.28, sat=.5), losaR[0]]
pa += [dict(tipo="sello", u=MON[0], v=MON[1], radio=2.6, color=ORO, t0=r_farm - .05, dur=.6, gira=3, haz=6, semilla=701,
            op=[[r_farm - .1, 0], [r_farm, 1], [r_mon, 1], [r_mon + .4, 0]]),
       LET(r_farm - .05, r_mon - .1, MON, "FARMEO 15", sub="las mazmorras completas", dy=4.4, px=36),
       dict(tipo="niebla", n=30, poligono=POLS, color="#4a3a34", tam=5, alto=1.0, deriva=[.003, -.001], semilla=702, op=.3),
       dict(tipo="fuego", puntos=[[*off(MON, -.6, .2), 1.2, .25], [*off(MON, .5, -.3), 1.5, .25], [*off(MON, 0, .6), 1.0, .2]],
            llamas=6, chispas=30, humo=3, luzInt=8, viento=[.15, -.2], semilla=703,
            op=[[R0, .5], [r_mon - .1, .5], [r_mon + .4, 1], [RA1, 1]])]
# «la Montaña Roca Negra» → el estandarte del clan Roca Negra (modelo del juego) sube del volcán
BAN = off(MON, -1.6, .9)
pa += [dict(tipo="modelo", gltf=_mod_r("wetlands", "roca", incluir="blackrockclanbanner01")[0], u=BAN[0], v=BAN[1], alto=4.0, giro=-20,
            t0=r_mon - .05, entra="sube"),
       LET(r_mon - .05, r_dos - .1, off(MON, 0, -2.4), "MONTAÑA ROCA NEGRA", dy=3.6, px=28)]
# «justo al norte de las Estepas» → la losa de las Estepas late y un rótulo debajo
pa += [dict(tipo="nova", u=CEN_S[0], v=CEN_S[1], radio=6.0, t0=r_est - .1, t1=r_est + 1.2, cada=1.4, color="#ff9a4a", intensidad=16),
       LET(r_nor - .05, r_dos - .1, CEN_S, "ESTEPAS ARDIENTES", sub="al sur", dy=3.2, px=24)]
# ★ «tiene dos» → los dos mapas ORIGINALES de la Guía caen sobre el volcán, uno encima del otro
for k, (img, du, dv, g, brd) in enumerate([("1584-2_4k.jpg", -1.0, .8, -8, "#c9a24a"), ("1583-7_4k.jpg", 1.0, -.8, 10, "#e07a3a")]):
    p, t = off(MON, du, dv), r_dos - .1 + k * .3
    pa += [dict(tipo="lamina", imagen=f"{GUIA}/{img}", u=p[0], v=p[1], ancho=4.2, giro=g, t0=t, dur=.5, alto=3.5, dy=.6, borde=brd)]
pa += [LET(r_dos, RA1, off(MON, 0, 3.0), "TIENE DOS", dy=3.0, px=30)]
cama = [dict(t=R0, u=MON[0] - .005, v=MON[1] + .03, dist=30, incl=50, giro=-10),
        dict(t=r_maz, u=MON[0], v=MON[1] + .025, dist=24, incl=56, giro=-4),
        dict(t=r_mon + .3, u=MON[0] - .01, v=MON[1] + .02, dist=26, incl=54, giro=6),
        dict(t=r_est, u=(MON[0] + CEN_S[0]) / 2, v=(MON[1] + CEN_S[1]) / 2 + .02, dist=36, incl=56, giro=10),
        dict(t=r_dos + .2, u=MON[0], v=MON[1] + .01, dist=26, incl=64, giro=4),
        dict(t=RA1, u=MON[0], v=MON[1] + .005, dist=22, incl=68, giro=0)]
toma("roca_1a", R0, RA1, pa, cama, sol=[30, 50, 40], desenfoque=8, focoRango=.2,
     estrella=["«la Montaña Roca Negra… tiene dos» → los dos mapas ORIGINALES de la Guía de mazmorras caen sobre el volcán uno encima del otro y anuncian la mesa de la toma siguiente → principio 2 (la frase se vuelve gesto)"],
     anclas=dict(montana_r=[*MON, 2.4]))

# --------------------------------------------------------------- roca_1b · la mesa: dos mazmorras apiladas en diagonal + torres de monedas
PROF_R, CUMB_R = RECT(.02, .37, .54, .974), RECT(.46, .026, .98, .63)
T_CUM, T_PRO = [.885, .47], [.085, .885]
T_STR, T_SCH, T_MAS = [.66, .86], [.78, .86], [.90, .86]
PASO_M = .34                                                          # alto de cada moneda (+ el escalón .05 que pone el kit)


def torre(p, n, t0, cada=.08, borde="#e0b850", op=None):
    out = []
    for k in range(n):
        t = t0 + k * cada
        out.append(dict(tipo="lamina", imagen=COIN, u=p[0], v=p[1], ancho=3.0, grueso=.3, giro=(k * 37) % 30 - 15, t0=t, dur=.28,
                        alto=3.0, dy=.2 + k * PASO_M, borde=borde, op=op or [[t - .05, 0], [t, 1]]))
    return out


def tope(n):
    return .2 + n * (PASO_M + .05) + 1.2                              # dy para un letrero sobre una torre de n monedas


pb_ = [dict(tipo="mapa", textura=f"{MAZ_R}/roca_base_4k.jpg", segs=64, relieve=0, orla=.3, falda="#0d0b08", gris=.12),
       dict(tipo="losa", poligono=CUMB_R, textura=f"{MAZ_R}/roca_cumbre_4k.jpg", tinteK=.03, grosor=1.0, brillo="#ff7a2a", brilloAncho=2.6,
            elev=[[r_cum - .1, 0], [r_cum + .9, 3.0], [RB1, 3.0]], sale=[[r_cum - .2, 0], [r_cum + .35, 1]], op=[[r_cum - .2, 0], [r_cum - .1, 1]]),
       polvo(r_cum, .9, poligono=CUMB_R, n=60, trozos=20, tam=2.0, vel=1.8, sube=1.5, semilla=711),
       dict(tipo="losa", poligono=PROF_R, textura=f"{MAZ_R}/roca_base_4k.jpg", tinteK=.03, grosor=1.0, brillo="#ffb060", brilloAncho=2.6,
            elev=[[r_pro - .1, 0], [r_pro + .8, .9], [RB1, .9]], sale=[[r_pro - .2, 0], [r_pro + .35, 1]], op=[[r_pro - .2, 0], [r_pro - .1, 1]]),
       polvo(r_pro, .9, poligono=PROF_R, n=60, trozos=20, tam=2.0, vel=1.8, sube=1.5, semilla=712),
       LET(r_cum - .05, s_jue - .1, [.72, .33], "CUMBRE DE ROCA NEGRA", sub="arriba", dy=5.6, px=30),
       LET(r_pro - .05, s_jue - .1, [.28, .67], "PROFUNDIDADES DE ROCA NEGRA", sub="abajo", dy=3.2, px=30),
       LET(s_jue - .1, s_cum - .1, [.5, .5], "EN EL JUEGO ORIGINAL", dy=5.0, px=30),
       dict(tipo="niebla", n=30, poligono=RECT(.55, .66, .99, .99), color="#3a2a22", tam=5, alto=.8, deriva=[.002, 0], semilla=713, op=.25)]
# ★ las torres de monedas: una por mazmorra, con su cifra al decirla
MASOP = [[u_paga + .5, 1], [u_vue + .4, .15]]
for (p, n, t0, tnum, nom, brd) in [(T_CUM, 9, s_cum + .05, s_nue, "CUMBRE", "#ff9a4a"), (T_PRO, 6, s_pro + .1, s_sei, "PROFUNDIDADES", "#ffb060"),
                                   (T_STR, 8, s_str + .05, s_och, "STRATHOLME", "#9be06a"), (T_SCH, 7, s_sch + .05, s_sie, "SCHOLOMANCE", "#b48aff"),
                                   (T_MAS, 12, s_mas + .05, s_doc, "LA MASACRE", "#e0b850")]:
    cada = min(.08, (tnum - t0 - .1) / n) if tnum - t0 > .4 else .07
    opm = ([[t0 - .05, 0], [t0, 1]] + MASOP) if nom == "LA MASACRE" else None
    for c in torre(p, n, t0, cada=cada, borde=brd):
        if opm:
            c["op"] = [[c["t0"] - .05, 0], [c["t0"], 1]] + MASOP
        pb_.append(c)
    pb_ += [LET(tnum - .05, RB1, p, f"{nom} · {n}", sub="de oro por hora" if nom == "CUMBRE" else None, dy=tope(n), px=24)]
pb_ += [dict(tipo="nova", u=T_MAS[0], v=T_MAS[1], radio=2.6, t0=s_arr - .1, t1=s_doc + 1.0, cada=1.2, color=ORO, intensidad=20)]
# «Todas en grupo de cinco» → cinco íconos de clase en arco sobre la esquina de las torres
ARCO = [[.63 + .06 * k, .70 - .035 * math.sin(math.pi * k / 4)] for k in range(5)]
for k, (ico, p) in enumerate(zip(CLASES, ARCO)):
    t = u_gru - .05 + k * .1
    pb_ += [dict(tipo="lamina", imagen=icono_grande(ico), u=p[0], v=p[1], ancho=3.0, giro=-10 + 5 * k, t0=t, dur=.4, alto=2.4, dy=.2,
                 borde="#e9d29a", op=[[t - .05, 0], [t + .1, 1]])]
pb_ += [LET(u_tod - .05, u_tope - .1, off(ARCO[2], 0, -2.6), "GRUPO DE 5", sub="en todas", dy=3.0, px=28)]
# ★ «tope de cinco entradas por hora» → cinco flechas de oro entran por la puerta y el RASTRILLO del juego cae y cierra
PUERTA_R = [.575, .76]
pb_ += [dict(tipo="modelo", gltf=_mod_r("stratholme", "utileria", incluir="largeportcullis")[0], u=PUERTA_R[0], v=PUERTA_R[1], alto=4.2,
             giro=80, t0=u_hor - .15, entra="cae", mancha=False),
        dict(tipo="sello", u=PUERTA_R[0], v=PUERTA_R[1], radio=1.6, color=ROJO, t0=u_hor + .2, dur=.5, gira=2, haz=4, semilla=721,
             op=[[u_hor + .15, 0], [u_hor + .25, 1], [u_asi + .6, 1], [u_asi + 1.0, 0]]),
        LET(u_tope - .05, u_asi + .6, off(PUERTA_R, 0, 2.6), "TOPE: 5 ENTRADAS POR HORA", dy=3.0, px=28)]
for k, p in enumerate(ARCO):
    pb_ += [flecha(p, PUERTA_R, u_cin + k * .14, ORO, dur=.45, ancho=.4, arco=.5, curva=.02 * (k - 2), op=[[u_hor + .3, 1], [u_asi, 0]])]
# «la ideal no es la que más paga por vuelta» → X roja sobre la torre de La Masacre, que se apaga
XT = tope(12) - 1.0
for k, (a, b) in enumerate([(off(T_MAS, -1.3, -1.3), off(T_MAS, 1.3, 1.3)), (off(T_MAS, -1.3, 1.3), off(T_MAS, 1.3, -1.3))]):
    pb_ += [dict(tipo="ruta", ruta=[a, b], t0=u_paga + k * .15, dur=.25, color=ROJO, borde="#2a0a06", ancho=.5, guion=3, hueco=.01,
                 dy=XT, punta=False)]
pb_ += [LET(u_paga - .05, u_tu - .1, off(T_MAS, -3.0, -1.0), "NO LA QUE MÁS PAGA", dy=tope(12) + .6, px=26)]
# ★ «la que tu grupo termina sin morir» → las otras cuatro torres se encienden; en «morir», cráneos del juego junto a La Masacre
for k, p in enumerate([T_STR, T_SCH, T_PRO, T_CUM]):
    pb_ += [dict(tipo="nova", u=p[0], v=p[1], radio=2.2, t0=u_ter - .1 + k * .12, t1=RB1 + .2, cada=1.6, color=ORO, intensidad=16)]
CRA = off(T_MAS, -2.6, 2.6)
pb_ += [dict(tipo="modelo", gltf=_mod_r("generic_troll", "utileria", incluir="trollskullpile")[0], u=CRA[0], v=CRA[1], alto=2.0, giro=40,
             t0=u_mor - .1, entra="cae"),
        LET(u_tu - .05, RB1, [.74, .74], "LA QUE TERMINAS SIN MORIR", dy=5.2, px=28)]
YC, YP, YT = 3.0 + 2.4, .9 + 1.8, 2.4                                  # mirar a media torre (Cumbre flota a 3.0, Profundidades a .9)
camb_ = [dict(t=RA1, u=.56, v=.42, dist=52, incl=60, giro=-8),                         # la mesa oscura: sube la Cumbre
         dict(t=r_cum + .8, u=.66, v=.36, dist=46, incl=56, giro=-10, y=3.0),
         dict(t=r_pro + .6, u=.40, v=.55, dist=60, incl=56, giro=-12, y=1.5),           # las dos, apiladas en diagonal
         dict(t=s_jue, u=.52, v=.52, dist=70, incl=58, giro=-14, y=1.5),
         dict(t=s_cum + .2, u=T_CUM[0] - .01, v=T_CUM[1] + .02, dist=24, incl=48, giro=-8, y=YC),   # torre de la Cumbre (arriba)
         dict(t=s_nue + .5, u=T_CUM[0] - .02, v=T_CUM[1] + .02, dist=22, incl=44, giro=0, y=YC),
         dict(t=s_pro + .3, u=T_PRO[0] + .02, v=T_PRO[1] - .01, dist=24, incl=48, giro=-10, y=YP),   # torre de Profundidades
         dict(t=s_sei + .4, u=T_PRO[0] + .03, v=T_PRO[1] - .01, dist=22, incl=44, giro=-4, y=YP),
         dict(t=s_str + .2, u=T_STR[0], v=T_STR[1] - .01, dist=24, incl=46, giro=4, y=YT),          # Stratholme · Scholomance · La Masacre
         dict(t=s_sch + .2, u=T_SCH[0], v=T_SCH[1] - .01, dist=24, incl=44, giro=8, y=YT),
         dict(t=s_mas + .2, u=T_MAS[0] - .01, v=T_MAS[1] - .01, dist=24, incl=42, giro=12, y=YT + .6),
         dict(t=s_doc + .3, u=T_SCH[0], v=T_SCH[1] - .03, dist=40, incl=50, giro=6, y=YT),
         dict(t=u_gru + .3, u=.75, v=.74, dist=34, incl=54, giro=0, y=1.5),
         dict(t=u_cin + .2, u=.66, v=.74, dist=28, incl=52, giro=-8, y=1.2),                       # el rastrillo
         dict(t=u_hor + .4, u=.61, v=.76, dist=24, incl=50, giro=-14, y=1.6),
         dict(t=u_paga - .3, u=T_MAS[0] - .02, v=T_MAS[1] - .02, dist=26, incl=46, giro=10, y=YT + .6),   # X sobre La Masacre
         dict(t=u_ter, u=.77, v=.80, dist=36, incl=50, giro=0, y=2.0),
         dict(t=RB1, u=.76, v=.79, dist=40, incl=52, giro=-4, y=2.0)]
toma("roca_1b", RA1, RB1, pb_, camb_, sol=[-30, 62, 40], desenfoque=8, focoRango=.2,
     estrella=["«la Cumbre daba unos nueve… las Profundidades unos seis… Stratholme ocho, Scholomance siete, La Masacre doce» → TORRES DE MONEDAS que se apilan moneda a moneda, una por mazmorra, La Masacre la más alta → principio 1 (el número se ve contar)",
               "«con el tope de cinco entradas por hora» → cinco flechas de oro entran por la puerta y un rastrillo del juego CAE y cierra → principio 2 (la frase se vuelve gesto)",
               "«no es la que más paga… sino la que tu grupo termina sin morir» → X roja sobre la torre de La Masacre, que se apaga; las otras cuatro se encienden y caen cráneos del juego en «morir» → principio 2"],
     anclas=dict(cumbre=[*T_CUM, 3.5], profundidades=[*T_PRO, 1.5], masacre=[*T_MAS, 1.5], rastrillo=[*PUERTA_R, 1.5]))
HUECOS["roca_1b"] = [[round(u_asi - .1, 2), round(u_paga - .2, 2), "grupo de cinco en Profundidades de Roca Negra (Montaña Roca Negra)"]]

# --------------------------------------------------------------- roca_1c · el mapa se cierra: los dos continentes y sus farmeos
RZ = {}
CAD = [("estepas", R0 - 2), ("silithus", v_sil - .1), ("ungoro", v_sil + .2), ("feralas", v_sil + .45), ("baldios", v_sil + .7),
       ("cuna_invierno", v_cun - .05), ("peste_este", v_pes - .1), ("peste_oeste", v_pes + .25)]
pr = [PAPEL("mundo_ruta", gris=.3, sat=.55)]
KB = v_rei - .2                                                       # Kalimdor baja cuando entran los Reinos (U3: ≤ 3 losas arriba)
INTV = dict(estepas=[(RB1 - 1, v_cie + .3), (v_est - .1, None)], silithus=[(v_sil - .1, v_sil + .6)], ungoro=[(v_sil + .2, v_cun - .15)],
            feralas=[(v_sil + .45, KB)], baldios=[(v_sil + .7, KB)], cuna_invierno=[(v_cun - .05, KB)],
            peste_este=[(v_pes - .1, None)], peste_oeste=[(v_pes + .25, None)])
for z, t in CAD:
    capas_z, pol = ZONA("mundo_ruta", z, INTV[z], elev=1.2)
    capas_z[0].update(brillo="#ffd27a", brilloAncho=2.2, tinteK=.05)
    pr += capas_z
    cu, cv = sum(a for a, _ in pol) / len(pol), sum(b for _, b in pol) / len(pol)
    RZ[z] = adentro(pol, [cu, min(cv, .93)])
pr[pr.index(next(c for c in pr if c.get("tipo") == "losa"))]["brillo"] = "#ff7a2a"   # las Estepas: brasa
MON_M = adentro(POLZ("mundo_ruta", "estepas"), off(RZ["estepas"], -.4, -.9))
pr += [dict(tipo="sello", u=MON_M[0], v=MON_M[1], radio=1.4, color="#ff9a4a", t0=v_des - .05, dur=.5, gira=2, haz=4, semilla=731,
            op=[[v_des - .1, 0], [v_des, 1], [v_rec, 1], [v_rec + .5, 0]]),
       LET(v_des - .05, v_cie + .2, MON_M, "DESDE LA MONTAÑA", dy=3.0, px=24)]
# rutas de oro en cadena + ★ cada farmeo deja caer su moneda
KAL = ["silithus", "ungoro", "feralas", "baldios", "cuna_invierno"]
REI = ["peste_este", "peste_oeste", "estepas"]
TZ = dict(CAD)
for ruta_ in (KAL, REI):
    for a, b in zip(ruta_, ruta_[1:]):
        ta = TZ[a] + .15 if b != "estepas" else v_pes + .5
        dur = max(.3, (TZ[b] if b != "estepas" else v_est) - ta)
        pr += [flecha(RZ[a], RZ[b], ta, ORO, dur=dur, ancho=1.0, arco=2.4, curva=.04)]
for z, t in CAD:
    tc = t + .3 if z != "estepas" else v_est
    p = off(RZ[z], 1.2, -.8)
    pr += [dict(tipo="lamina", imagen=COIN, u=p[0], v=p[1], ancho=2.2, grueso=.2, giro=(hash(z) % 30) - 15, t0=tc, dur=.35, alto=3.0,
                dy=.3, borde="#e0b850")]
pr += [LET(v_kal - .05, v_rei - .1, off(RZ["baldios"], 0, -6), "KALIMDOR", sub="de Silithus a Cuna del Invierno", dy=4.0, px=30),
       LET(v_rei - .05, v_est + .8, off(RZ["peste_oeste"], -2, 10), "REINOS DEL ESTE", sub="de la Peste a las Estepas", dy=4.0, px=30),
       dict(tipo="nova", u=RZ["estepas"][0], v=RZ["estepas"][1], radio=3.0, t0=v_est - .05, t1=R1 + .2, cada=1.6, color="#ff9a4a", intensidad=16)]
# ★ «el mapa se cierra» → la ruta cruza el Mare Magnum (Cuna del Invierno → Peste del Este) y queda el total
pr += [dict(tipo="ruta", ruta=[RZ["cuna_invierno"], [.45, .30], [.62, .26], [.80, .22], RZ["peste_este"]], t0=E("roca_1_3") - .1, dur=1.2,
            color=ORO, borde="#3a2508", ancho=.7, guion=1.4, hueco=.5, dy=.3),
       LET(E("roca_1_3") + .6, R1, [.5, .52], "15 FARMEOS", sub="el mapa, cerrado", dy=5.0, px=40)]
CU_K = [round(sum(RZ[z][0] for z in KAL) / 5, 4), round(sum(RZ[z][1] for z in KAL) / 5, 4)]
camc_ = [dict(t=RB1, u=MON_M[0], v=MON_M[1] + .03, dist=24, incl=62, giro=0),          # desde la montaña…
         dict(t=v_mapa, u=RZ["estepas"][0] - .02, v=RZ["estepas"][1] - .02, dist=34, incl=60, giro=-4),
         dict(t=v_cie + .5, u=.70, v=.55, dist=90, incl=58, giro=-6),                   # … el mapa se cierra: se aleja
         dict(t=v_sil - .2, u=CU_K[0] + .02, v=.72, dist=80, incl=56, giro=-10),       # Kalimdor
         dict(t=v_inv + .2, u=CU_K[0] + .04, v=.52, dist=86, incl=56, giro=-6),
         dict(t=v_este, u=.80, v=.54, dist=84, incl=56, giro=4),                        # Reinos del Este
         dict(t=v_est + .2, u=.82, v=.52, dist=84, incl=58, giro=6),
         dict(t=R1, u=.52, v=.56, dist=106, incl=58, giro=0)]                           # los dos continentes
toma("roca_1c", RB1, R1, pr, camc_, sol=[-30, 60, 30], desenfoque=6, focoRango=.25,
     estrella=["«el mapa se cierra» → la cámara se aleja del volcán hasta ver los dos continentes; las losas de los farmeos suben en cadena con su ruta de oro y cada una deja caer su moneda; al final una ruta cruza el Mare Magnum y queda «15 FARMEOS» → principio 2 (la frase se vuelve gesto)"],
     anclas=dict(estepas_m=[*RZ["estepas"], 1.6], silithus_m=[*RZ["silithus"], 1.6], cuna_m=[*RZ["cuna_invierno"], 1.6]))

json.dump(HUECOS, open(os.path.join(AQUI, "huecos_clip.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
for n, (a, b) in LISTA.items():
    print(f"{n:10s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")
