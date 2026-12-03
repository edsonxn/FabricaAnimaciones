# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D para la DEMO de Radio Yermo (2-dic-2026): «Fallout 3 nació de un mapa».
Papel = el MAPA ORIGINAL del Yermo Capital teñido de fósforo como lo enseña el Pip-Boy (../mapas/yc_pip.jpg, pipboy.py).
Cada toma se escribe en SEGUNDOS GLOBALES anclados a las PALABRAS de la voz (../linea.py); `toma()` lo pasa a local.
  python videos/_atlas_yermo/atlas/tomas.py      → atlas/tomas/*.json + atlas/tomas/_lista.json
  python nucleo/atlas3d/render.py videos/_atlas_yermo/atlas/tomas/<n>.json videos/_atlas_yermo/atlas/render/<n>.mp4
Tomas (7): T1 papel_intro (el mapa y la cuenca desde arriba) · T2 potomac (el cauce seco, charcos, la cuenca irradiada) ·
T3 diorama_pureza (papel → MAQUETA DE TERMINAL de D.C. → papel) · T4 prime (la grúa, el puente, las bombas) ·
T5 limpia (purificador, cuenca limpia, orilla verde; el río sigue igual) · T6 reparto (agua gratis → vendida) ·
T7 boston (Deacon, lo que exporta la región, cierre en el mapa entero).
Colores por bando dentro del fósforo: agua limpia = cian, radiación = verde ácido, Hermandad = acero, Enclave = rojo,
bombas = naranja, chapas = ámbar.
"""
import json
import math
import os
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
sys.path.insert(0, V)
from linea import INI, FIN, TOTAL, W, WE   # noqa: E402

R = "/videos/_atlas_yermo"
W_, H_ = 1920, 1080
FJ = json.load(open(os.path.join(V, "mapas", "formas.json"), encoding="utf-8"))
CUENCA, RIO, RUTA = FJ["cuenca"], FJ["rio"], FJ["ruta_prime"]
L = FJ["lugares"]
J, CIT = L["jefferson"], L["ciudadela"]
CU = [round(sum(p[0] for p in CUENCA) / len(CUENCA), 4), round(sum(p[1] for p in CUENCA) / len(CUENCA), 4)]
N = 1634

CIAN, CIAN2, RAD, ACERO, ROJO, NARANJA, AMBAR, FOSFORO = ("#58d6ff", "#c8fbff", "#9dff3a", "#9fd0ff", "#c0302a", "#ffb347",
                                                          "#ffc04a", "#7dff8a")


def circulo(c, r, n=28):
    return [[round(c[0] + r * math.cos(a), 4), round(c[1] + r * math.sin(a), 4)] for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def orilla(pol, px=16):
    """anillo alrededor de un polígono (en px del original): para los arbustos de la orilla."""
    m = np.zeros((N, N), np.uint8)
    cv2.fillPoly(m, [np.array([[u * N, v * N] for u, v in pol], np.int32)], 255)
    d = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * px + 1, 2 * px + 1)))
    cs, _ = cv2.findContours(d, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    c = cv2.approxPolyDP(max(cs, key=cv2.contourArea), 1.5, True)[:, 0, :]
    return [[round(float(x) / N, 4), round(float(y) / N, 4)] for x, y in c]


def a_lo_largo(pts, s):
    """punto a la fracción s (0-1) del largo de una polilínea."""
    P = np.array(pts, float)
    seg = np.hypot(*(P[1:] - P[:-1]).T); acu = np.concatenate([[0], np.cumsum(seg)]); s = min(max(s, 0), 1) * acu[-1]
    i = min(int(np.searchsorted(acu, s, side="right")) - 1, len(seg) - 1)
    k = (s - acu[i]) / max(seg[i], 1e-9)
    q = P[i] + (P[i + 1] - P[i]) * k
    return [round(float(q[0]), 4), round(float(q[1]), 4)]


LISTA = {}


def toma(nombre, g0, g1, capas, camara, **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo (incluye `crecer`, `t0`, `t1`)."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = dict(c)
        for k in ("t0", "t1", "t"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "pinturaK", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "brilloK", "oscuro"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        return c
    for k in ("desenfoque",):
        if isinstance(EX.get(k), list):
            EX[k] = [[round(a - g0, 3), b] for a, b in EX[k]]
    EX.setdefault("fondo", "#010603")
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]


def MAPA(**kw):
    c = dict(tipo="mapa", textura=f"{R}/mapas/yc_pip.jpg", segs=64, relieve=0, orla=0, falda="#020a04")
    c.update(kw)
    return c


def cam(t, u, v, dist, incl, giro=0):
    return dict(t=round(t, 3), u=u, v=v, dist=dist, incl=incl, giro=giro)


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=round(t0, 3), dur=dur, **kw)


def LOSA(pol, tramos, elev=.8, grosor=.45, brillo=FOSFORO, ancla=None, tinte=None, tinteK=None, **kw):
    """losa que sube en cada (t_sube, t_baja) — t_baja None = hasta el final — con glow y polvo por el borde."""
    E_, S_, O_ = [], [], []
    for a, b in tramos:
        E_ += [[a, 0], [a + .8, elev]]; S_ += [[a - .1, 0], [a + .35, 1]]; O_ += [[a - .1, 0], [a, 1]]
        if b is not None:
            E_ += [[b, elev], [b + .7, 0]]; S_ += [[b + .5, 1], [b + 1.1, 0]]; O_ += [[b + 1.0, 1], [b + 1.2, 0]]
    c = dict(tipo="losa", poligono=pol, tinteK=.03, grosor=grosor, elev=E_, sale=S_, op=O_, brillo=brillo, brilloAncho=1.1,
             canto="#04200c", **kw)
    if tinte:
        c["tinte"] = tinte
    if tinteK is not None:
        c["tinteK"] = tinteK
    if ancla:
        c["ancla"] = ancla
    out = [c]
    for a, _ in tramos:
        out.append(polvo(a, .8, poligono=pol, n=34, trozos=0, tam=.7, vel=.6, sube=.5, color="#4f9a5c", semilla=int(a * 7) % 97))
    return out


def nova(t0, uv, t1=None, radio=1.4, color=RAD, cada=1.2, intensidad=30, dy=.05):
    return dict(tipo="nova", u=uv[0], v=uv[1], radio=radio, color=color, t0=round(t0, 3), t1=round(t1 if t1 else t0 + 1.05, 3),
                cada=cada, intensidad=intensidad, dy=dy)


def flecha(de, a, t0, color, dur=1.2, ancho=1.0, arco=4.0, curva=.12, **kw):
    return dict(tipo="flecha", de=de, a=a, t0=round(t0, 3), dur=dur, color=color, ancho=ancho, arco=arco, curva=curva, **kw)


def luz_flash(t, uv, color="#ffb347", pico=260, y=4):
    return dict(tipo="luz", xyz=[round((uv[0] - .5) * 100, 2), y, round((uv[1] - .5) * 100, 2)], color=color, dist=40, decae=1.4,
                intensidad=[[t - .01, 0], [t + .06, pico], [t + .9, 0]])


def anclas(**kw):
    return {k: [v[0], v[1], v[2] if len(v) > 2 else .6] for k, v in kw.items()}


# cortes del montaje (global): T1 | T2 | … ; cada toma se renderiza .4 s de más a cada lado para el empalme
B = [0, INI[3] - .05, INI[5] - .15, INI[6] - .12, INI[8] - .1, INI[10] - .2, INI[12] - .15, TOTAL]
M = .4
ISLA = circulo(J, .018)

# ======================================================================= T1 · papel_intro (f00-f02)
g0, g1 = 0, B[1] + M
tVis, tArr, tMon, tCue, tIns, tTra = W(2, "visto"), W(2, "arriba"), W(2, "Monumento"), W(2, "Cuenca"), W(2, "instante"), W(2, "tratar")
toma("papel_intro", g0, g1,
     [MAPA(op=[[0, 0], [1.1, 1]])]
     + LOSA(ISLA, [(tMon + .1, tCue + 1.2)], elev=.5, grosor=.35, brillo=FOSFORO)
     + LOSA(CUENCA, [(tCue + .05, None)], elev=.8, grosor=.45, brillo=CIAN, tinte=CIAN, tinteK=.22)
     + [nova(tTra, CU, g1, radio=1.5, color=CIAN, cada=1.0, intensidad=25)],
     [cam(0, .5, .5, 175, 74, -10), cam(FIN[0], .52, .54, 140, 64, -2), cam(FIN[1] + .2, .6, .62, 115, 60, 4),
      cam(tVis, .74, .78, 80, 70, 2), cam(tArr + .5, .855, .915, 34, 89, 0), cam(tMon + .6, .87, .93, 26, 88, 0),
      cam(tCue, .868, .91, 25, 70, 8), cam(tIns, .866, .905, 23, 55, 16), cam(g1, .862, .9, 24, 50, 20)],
     desenfoque=[[0, 2.5], [tVis, 3], [tArr + .5, 4], [tCue, 7], [g1, 8]],
     anclas=anclas(jefferson=J + [.5], cuenca=CU + [1.0]))

# ======================================================================= T2 · potomac (f03-f04)
g0, g1 = B[1] - M, B[2] + M
tYer, tPot, tRio, tCau, tSec, tCha, tMir = (W(3, "Yermo"), W(3, "Potomac"), W(3, "rio"), W(3, "cauce"), W(3, "seco"),
                                           W(3, "charcos"), W(3, "mirelurks"))
tEnc, tAqu, tIrr = W(4, "encerrada"), W(4, "aqui"), W(4, "irradiada")
RIO_V = [p for p in RIO if p[1] < .965]
charcos = [a_lo_largo(RIO_V, s) for s in (.36, .5, .63, .76)]
secos = [a_lo_largo(RIO_V, s) for s in (.3, .38, .46, .54, .62, .7, .78)]
toma("potomac", g0, g1,
     [MAPA()]
     + LOSA(CUENCA, [(g0 - 2, g0 + 1.0)], elev=.8, grosor=.45, brillo=CIAN, tinte=CIAN, tinteK=.22)          # viene arriba de T1 y se hunde
     + LOSA(CUENCA, [(tEnc, None)], elev=.8, grosor=.45, brillo=RAD, tinte=RAD, tinteK=.28)
     + [dict(tipo="ruta", ruta=RIO_V, t0=round(tPot - .1, 3), dur=3.6, color="#a8ffb8", borde="#05210c", ancho=.55, guion=1.6,
             hueco=.7, punta=True, puntaColor="rgba(200,255,210,1)", puntaColor2="rgba(60,255,110,0)")]
     + [polvo(tCau + i * .12, .7, u=p[0], v=p[1], radio=.012, n=18, trozos=0, tam=1.3, vel=.5, sube=1.0, color="#7fa57a",
              semilla=30 + i) for i, p in enumerate(secos)]
     + [nova(tCha + i * .22, p, tEnc + .5, radio=2.4, color=RAD, cada=1.3, intensidad=45) for i, p in enumerate(charcos)]
     + [nova(tIrr - .3, CU, g1, radio=1.6, color=RAD, cada=.9, intensidad=30)],
     [cam(g0, .862, .9, 24, 50, 20), cam(tYer, .5, .52, 140, 62, -4), cam(tPot, .3, .33, 85, 52, -28),
      cam(tRio, .42, .5, 72, 50, -22), cam(tSec, .52, .6, 70, 48, -18), cam(tCha, .6, .68, 66, 50, -12),
      cam(tMir, .7, .76, 60, 52, -8), cam(INI[4], .78, .84, 46, 56, 0), cam(tAqu, .869, .905, 22, 56, 10),
      cam(tIrr, .869, .905, 20, 50, 16), cam(g1, .868, .905, 21, 48, 18)],
     desenfoque=[[g0, 8], [tYer, 3], [tPot, 4], [INI[4], 5], [tAqu, 8], [g1, 8]],
     anclas=anclas(yermo=[.5, .5, .5], potomac=a_lo_largo(RIO_V, .2) + [.5], mirelurk=charcos[2] + [.5],
                   charco0=charcos[0] + [.4], charco1=charcos[1] + [.4], charco3=charcos[3] + [.4], cuenca=CU + [1.0]))

# ======================================================================= T3 · diorama_pureza (f05): papel → maqueta → papel
g0, g1 = B[2] - M, B[3] + M
tJam, tPro, tPur, tMil = W(5, "James"), W(5, "Proyecto"), W(5, "purificador"), W(5, "millones")
sube0, sube1, baja0, baja1 = INI[5] + .15, INI[5] + 4.75, FIN[5] - 1.1, FIN[5] + .15
toma("diorama_pureza", g0, g1,
     [MAPA(),
      dict(tipo="diorama", caja=[.722, .814, .968, .978], altura=f"{R}/mapas/dio/dc_alt.png", pintura=f"{R}/mapas/dio/dc_pin.png",
           relieve=[[sube0, 0], [sube1, 1], [baja0, 1], [baja1, 0]], alto=2.2, zocalo=.5, exagera=1.0, borde=1.4, estratos=2.4,
           roca="#1e6a34", agua="#0b3a16", suavizar=.8),
      dict(tipo="sello", u=J[0], v=J[1], radio=1.3, color="#8fffe0", t0=round(tPro, 3), dur=1.0, gira=6, dy=.06,
           op=[[baja0 + .3, 1], [baja0 + .7, 0]]),
      dict(tipo="sello", u=J[0], v=J[1], radio=.8, color="#c8fff0", t0=round(tPur, 3), dur=.8, gira=-10, haz=12, dy=.08, semilla=8,
           op=[[baja0 + .3, 1], [baja0 + .7, 0]])],
     [cam(g0, .868, .905, 21, 48, 18), cam(tJam, .85, .9, 40, 62, 6), cam(tPro, .855, .905, 36, 40, -12),
      cam(tPur, .866, .92, 30, 30, -24), cam(tMil, .866, .92, 28, 28, -34), cam(baja0, .866, .92, 28, 30, -38),
      cam(baja1, .86, .91, 40, 78, -10), cam(g1, .86, .91, 42, 80, -8)],
     desenfoque=[[g0, 7], [tPro, 8], [sube1, 9], [baja0, 9], [baja1, 3], [g1, 3]],
     anclas=anclas(pureza=J + [3.2], jefferson=J + [1.6], cuenca=CU + [.8], galones=CU + [1.4]))

# ======================================================================= T4 · prime (f06-f07)
g0, g1 = B[3] - M, B[4] + M
tTen, tEncl, tHer, tLib, tCiu, tGru = W(6, "tenia"), W(6, "enclave"), W(6, "Hermandad"), W(6, "Liberty"), W(6, "Ciudadela"), W(6, "grua")
tApl, tBom, tCom, tPie, tMon = W(7, "aplastando"), W(7, "bombas"), W(7, "como"), W(7, "piedras"), W(7, "monumento")
r0, r1 = INI[7] + .1, tMon + .3                      # Prime camina la ruta (ESQUEMA)
pos = lambda t: a_lo_largo(RUTA, (t - r0) / (r1 - r0))
pasos = [r0 + .45 * i for i in range(int((r1 - r0) / .45) + 1)]
bombas = [(t, a_lo_largo(RUTA, min(1, (t - r0) / (r1 - r0) + .12))) for t in (tBom + .25, tCom + .1, tPie + .1)]
toma("prime", g0, g1,
     [MAPA(),
      dict(tipo="region", poligono=circulo(J, .03, 36), color=ROJO, borde="#ff6a4a", opMax=.18,
           op=[[tTen - .3, 0], [tEncl, 1], [tMon, 1], [tMon + .6, 0]], ancla="enclave"),
      dict(tipo="sello", u=CIT[0], v=CIT[1], radio=1.8, color=ACERO, t0=round(tHer, 3), dur=1.0, gira=5, haz=5, dy=.06,
           op=[[INI[7] + 1, 1], [INI[7] + 1.6, 0]]),
      luz_flash(tHer + .2, CIT, color=ACERO, pico=120),
      polvo(tGru + .9, .8, u=CIT[0], v=CIT[1], radio=.01, n=30, trozos=0, tam=1.2, vel=.8, sube=.7, color="#6f9a74", semilla=5),
      dict(tipo="ruta", ruta=RUTA, t0=round(r0, 3), dur=round(r1 - r0, 3), color=ACERO, borde="#071a2c", ancho=.42, guion=1.0,
           hueco=.55, punta=True, puntaColor="rgba(220,240,255,1)", puntaColor2="rgba(120,190,255,0)")]
     + [polvo(t, .35, u=pos(t)[0], v=pos(t)[1], radio=.005, n=14, trozos=0, tam=.8, vel=.5, sube=.25, color="#7fa883",
              semilla=60 + i) for i, t in enumerate(pasos)]
     + [x for t, p in bombas for x in (nova(t, p, radio=2.3, color=NARANJA, cada=1.1, intensidad=150),
                                        polvo(t, .7, u=p[0], v=p[1], radio=.014, n=36, trozos=0, tam=1.5, vel=1.1, sube=1.2,
                                              color="#ffcf8a", semilla=int(t * 3) % 97),
                                        luz_flash(t, p))],
     [cam(g0, .86, .91, 42, 80, -8), cam(tTen, .87, .93, 28, 54, -12), cam(tHer, .8, .88, 34, 50, -22),
      cam(tCiu, .768, .866, 24, 46, -26), cam(tGru, .766, .864, 22, 40, -30), cam(INI[7], .77, .866, 24, 42, -28),
      cam(tApl, .81, .884, 30, 46, -20), cam(tBom, .835, .89, 32, 48, -14), cam(tPie, .855, .905, 30, 50, -8),
      cam(tMon, .87, .935, 24, 54, -2), cam(g1, .871, .935, 23, 56, 0)],
     desenfoque=[[g0, 3], [tTen, 7], [tHer, 6], [tCiu, 8], [INI[7], 7], [g1, 8]],
     anclas=dict(anclas(jefferson=J + [.6], ciudadela=CIT + [.6], grua=CIT + [7.0]),
                 **{f"r{i}": [*a_lo_largo(RUTA, i / 20), .5] for i in range(21)},
                 **{f"bomba{i}": [*p, 1.5] for i, (t, p) in enumerate(bombas)}))
PRIME = dict(r0=r0, r1=r1, pasos=pasos, bombas=[t for t, p in bombas])

# ======================================================================= T5 · limpia (f08-f09)
g0, g1 = B[4] - M, B[5] + M
tPu, tEnci, tCu, tLim, tPla, tRev = (W(8, "purificador"), W(8, "encendio"), W(8, "cuenca"), W(8, "limpia"), W(8, "plantas"),
                                     WE(8, "reverdecieron"))
tPue, tRi, tRad, tDet = W(9, "puente"), W(9, "rio"), W(9, "radiactivo"), W(9, "Detalles")
sucios = [a_lo_largo(RIO_V, s) for s in (.56, .64, .72, .8, .86)]
toma("limpia", g0, g1,
     [MAPA(),
      dict(tipo="sello", u=J[0], v=J[1], radio=1.5, color="#c8fff6", t0=round(tPu + .1, 3), dur=.8, gira=8, haz=14, dy=.06, semilla=4,
           op=[[tPue, 1], [tPue + .8, .35]]),
      nova(tEnci, J, radio=4.5, color="#e8fffb", cada=1.1, intensidad=120),
      luz_flash(tEnci, J, color="#c8fff6", pico=200)]
     + LOSA(CUENCA, [(tCu, None)], elev=.8, grosor=.45, brillo=CIAN, tinte=CIAN, tinteK=[[tCu, .03], [tLim + .3, .5]])
     + [dict(tipo="pozo", u=CU[0], v=CU[1], radio=1.5, color="#3fb8ff", color2=CIAN2, t0=round(tLim, 3), dur=1.2, intensidad=40,
             dy=.05),
        dict(tipo="arboles", poligono=orilla(CUENCA, 16), huecos=[CUENCA], n=150, tam=.3, color="#8cff6a",
             crecer=[round(tPla, 3), round(tRev + .4, 3)], semilla=9)]
     + [nova(tRi + i * .2, p, g1, radio=2.4, color=RAD, cada=1.2, intensidad=45) for i, p in enumerate(sucios)],
     [cam(g0, .871, .935, 23, 56, 0), cam(tEnci, .871, .935, 24, 50, 8), cam(tCu, .87, .91, 22, 52, 14),
      cam(tPla, .87, .91, 20, 44, 24), cam(FIN[8], .868, .905, 21, 42, 30), cam(tPue, .83, .88, 40, 50, -10),
      cam(tRad, .76, .8, 60, 52, -25), cam(tDet, .75, .79, 58, 54, -27), cam(g1, .74, .78, 60, 55, -28)],
     desenfoque=[[g0, 8], [tCu, 8], [FIN[8], 8], [tPue, 5], [tRad, 4], [g1, 4]],
     anclas=anclas(jefferson=J + [.6], cuenca=CU + [1.0], rio=sucios[2] + [.5], puente=a_lo_largo(RUTA, .42) + [.5]))

# ======================================================================= T6 · reparto (f10-f11)
g0, g1 = B[5] - M, B[6] + M
tLy, tRep, tYe = W(10, "Lyons"), W(10, "repartir"), W(10, "Yermo")
tAba, tBig, tVen = W(11, "abasto"), W(11, "Bigsley"), W(11, "vendiendola")
DESTINOS = ["rivet_city", "megaton", "big_town", "arefu", "canterbury", "tenpenny"]
SAL = [J[0] - .005, J[1] - .012]
gratis = [flecha(SAL, L[d], tRep + i * .42, CIAN, dur=1.2, ancho=1.0, arco=2 + 6 * math.hypot(L[d][0] - J[0], L[d][1] - J[1]),
                 curva=(.1 if i % 2 else -.1), oro=CIAN2, borde="#03141c", op=[[tVen, 1], [tVen + .8, .35]])
          for i, d in enumerate(DESTINOS)]
llegadas = [nova(tRep + i * .42 + 1.2, L[d], radio=1.2, color=CIAN, cada=1.1, intensidad=30) for i, d in enumerate(DESTINOS)]
vendidas = [flecha(SAL, L[d], tVen + i * .14, AMBAR, dur=.9, ancho=.75, arco=1.5 + 6 * math.hypot(L[d][0] - J[0], L[d][1] - J[1]),
                   curva=(-.16 if i % 2 else .16), oro="#ffe2a8", borde="#1c1003") for i, d in enumerate(DESTINOS)]
toma("reparto", g0, g1, [MAPA()] + gratis + llegadas + vendidas,
     [cam(g0, .74, .78, 60, 55, -28), cam(tLy, .7, .72, 100, 62, -10), cam(tRep, .64, .66, 118, 64, -4),
      cam(tYe, .6, .6, 124, 66, 0), cam(tAba, .62, .62, 118, 64, 3), cam(tBig, .8, .86, 60, 58, 6),
      cam(tVen + .3, .7, .72, 95, 60, 2), cam(g1, .66, .66, 110, 62, 0)],
     desenfoque=[[g0, 4], [tLy, 3], [tBig, 5], [tVen + .3, 3], [g1, 3]],
     anclas=dict(anclas(jefferson=J + [.6]), **{d: L[d] + [.6] for d in DESTINOS}))

# ======================================================================= T7 · boston (f12-f14)
g0, g1 = B[6] - M, TOTAL
tBos, tDea, tPor = W(12, "Boston"), W(12, "Deacon"), W(12, "porque")
tAg, tTec, tSec, tRa = W(13, "agua"), W(13, "tecnologia"), W(13, "secta"), W(13, "radiacion")
tMa, tSus, tCue2, tRio2 = W(14, "mapa"), W(14, "Suscribete"), W(14, "cuenca"), W(14, "rio")
MEG = L["megaton"]
toma("boston", g0, g1,
     [MAPA(),
      flecha([.93, .14], [1.3, -.3], tBos - .2, "#c8ffd0", dur=1.5, ancho=2.2, arco=9, curva=.08, oro="#f2fff4", borde="#03140a"),
      dict(tipo="sello", u=CIT[0], v=CIT[1], radio=1.6, color=ACERO, t0=round(tTec, 3), dur=.8, gira=5, haz=6, dy=.06,
           op=[[tSec, 1], [tSec + .6, 0]]),
      nova(tSec, MEG, INI[14] - .2, radio=2.8, color=RAD, cada=1.1, intensidad=60),
      luz_flash(tSec, MEG, color=RAD, pico=180, y=5)]
     + LOSA(CUENCA, [(tAg, tSec)], elev=1.0, grosor=.5, brillo=CIAN, tinte=CIAN, tinteK=.5)
     + [nova(tCue2, CU, g1, radio=2.0, color=CIAN, cada=1.2, intensidad=35),
        nova(tRio2, a_lo_largo(RIO_V, .7), g1, radio=2.0, color=RAD, cada=1.2, intensidad=35)],
     [cam(g0, .66, .66, 110, 62, 0), cam(tBos, .62, .45, 175, 68, 8), cam(tDea, .66, .4, 185, 66, 10),
      cam(tPor, .6, .5, 160, 66, 4), cam(INI[13], .62, .62, 120, 60, 0), cam(tAg, .82, .86, 70, 58, 4),
      cam(tTec, .78, .84, 70, 58, 0), cam(tSec, .62, .74, 72, 56, -6), cam(INI[14], .6, .7, 90, 62, -4),
      cam(tMa, .5, .5, 155, 84, 0), cam(tCue2, .5, .5, 150, 86, 0), cam(g1, .5, .5, 152, 87, 0)],
     desenfoque=[[g0, 3], [tBos, 2.5], [INI[13], 3], [tAg, 5], [tSec, 5], [tMa, 2.5], [g1, 2.5]],
     anclas=anclas(boston=[1.3, -.3, 1.0], cuenca=CU + [1.0], ciudadela=CIT + [.6], megaton=MEG + [.6],
                   rio=a_lo_largo(RIO_V, .7) + [.5], jefferson=J + [.6]))

json.dump(dict(cortes=B, tomas=LISTA, prime=PRIME), open(os.path.join(AQUI, "tomas", "_lista.json"), "w"), indent=1)
for k, (a, b) in LISTA.items():
    print(f"{k:16s} {a:7.2f} → {b:7.2f}  ({b - a:5.2f} s)")
