# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D para la PRUEBA de Crónicas de Tamriel (2-dic-2026): «La Garganta del Mundo».
Primera adaptación del kit a otro juego (Skyrim). Todo en SEGUNDOS GLOBALES, anclado a las palabras de la voz
(../voz/frases.json: inicio de la frase + tiempo de Whisper); `toma()` lo pasa a tiempo local.
Papel = mapa ORIGINAL de Skyrim (UESP File:SR-map-Skyrim.jpg, 2048x1536, ×4 con nucleo/atlas3d/reescalar.py → skyrim_8k.jpg).
Puntos = gamemap.uesp.net calibrado con afín LOCAL (4 íconos dibujados: ../mapas/_coords.json `_local`).
Diorama = atlas/preparar_sepia.py (el preparar.py del kit no sirve con un mapa de tinta sepia).
Paleta «pergamino nórdico»: papel sepia, tinta, hueso, azul hielo (la Voz) y rojo sangre (acentos).
  python atlas/tomas.py      → atlas/tomas/*.json + atlas/tomas/_lista.json
  PYTHONUTF8=1 python nucleo/atlas3d/render.py videos/_atlas_tamriel/atlas/tomas/<n>.json videos/_atlas_tamriel/atlas/render/<n>.mp4
Tomas (7, cada una con forma distinta; ★ = improvisación nacida de la frase):
  A_cumbre    papel general → «nacieron los hombres» ★ faroles en los pueblos · el macizo sube en losa · «más alta» la losa se
              estira · «desde su cumbre se ven…» ★ MIRADA: rayos de la cumbre a Soledad, Ventalia y medio reino
  B_escalones Ivarstead → Alto Hrothgar por la ruta de peregrinos (contador 2D 7000 → 732 en el montaje)
  C_pasos     ★ HUELLAS de Alto Hrothgar a la plaza de Carrera Blanca (contador 2D de pasos) · «ninguna cima» → el macizo se hunde
  D_tablillas 10 faroles = 10 tablillas a lo largo del camino (números I-X en 2D) · troll de escarcha (foto anclada en 2D)
  E_diorama   papel → DIORAMA (sube lento con órbita) · «tiembla la tierra» ★ ondas del Thu'um + polvo · vuelve rápido al papel ·
              ★ VENTISCA que «se abre con la Voz» · Paarthurnax (medallón 2D)
  F_herida    ★ tres estandartes = los antiguos nórdicos · sello de runas azul con haz = mandado al futuro / herida del tiempo
  G_cerro     vista rasante: el macizo sube poquito («766 metros», regla 2D) · se aleja al papel entero para el cierre
"""
import json
import math
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/_atlas_tamriel"
W_, H_ = 1920, 1080
MAPA8K = f"{R}/mapas/skyrim_8k.jpg"
DIO = f"{R}/atlas/diorama/garganta"

FR = json.load(open(os.path.join(V, "voz", "frases.json"), encoding="utf-8"))
FIN_VOZ = FR[-1]["inicio"] + FR[-1]["dur"]
FIN = round(FIN_VOZ + 3.4, 2)             # tarjeta final


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def F(i):
    return FR[i]["inicio"]


def E(i):
    return FR[i]["inicio"] + FR[i]["dur"]


def W(i, pal, n=0):
    """segundo GLOBAL en que empieza la n-ésima palabra de la frase i que empieza por `pal` (sin acentos)."""
    p = _n(pal)
    hits = [FR[i]["inicio"] + s for w, s, e in FR[i]["palabras"] if _n(w).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"f{i}: no está «{pal}»")
    return round(hits[n], 3)


# ------------------------------------------------------------------ puntos (u, v del mapa de papel; ver docstring)
CUMBRE, HROTH, IVAR = [.615, .6495], [.6082, .6102], [.6569, .7004]
CARRERA, CAUCE, HELGEN, FALK = [.5417, .517], [.5368, .6364], [.5196, .7471], [.4061, .7672]
SOLEDAD, VENTALIA = [.335, .200], [.781, .398]                  # escudos dibujados
AMANECER, HIBERNALIA = [.56, .21], [.73, .20]                   # escudos dibujados (calibración de _coords.py)
MACIZO = json.load(open(os.path.join(AQUI, "diorama", "garganta_pol.json"), encoding="utf-8"))
CAJA = [.50, .54, .72, .76]
# Camino de los peregrinos: los extremos son reales (Ivarstead y Alto Hrothgar, UESP); las vueltas son un TRAZO ILUSTRATIVO
# (la base del mapa de UESP no tiene el sendero ni las 10 tablillas como marcadores).
SENDA = [IVAR, [.650, .695], [.643, .690], [.640, .682], [.646, .674], [.639, .667], [.630, .663], [.634, .653], [.626, .645],
         [.618, .641], [.622, .631], [.614, .622], HROTH]
# 7000 pasos desde Alto Hrothgar = la plaza de Carrera Blanca (UESP, High Hrothgar): línea casi recta, baja por la ladera norte
PASOS = [HROTH, [.600, .600], [.590, .588], [.579, .572], [.567, .553], [.556, .536], [.548, .525], CARRERA]


def _dentro(pol, u, v):
    d = False
    for i in range(len(pol)):
        (ua, va), (ub, vb) = pol[i], pol[i - 1]
        if (va > v) != (vb > v) and u < (ub - ua) * (v - va) / (vb - va) + ua:
            d = not d
    return d


def a_lo_largo(ruta, fr):
    """punto a la fracción fr (0-1) del largo de la polilínea (en unidades del mundo: 100 de ancho, 75 de alto)."""
    seg = [math.hypot((b[0] - a[0]) * 100, (b[1] - a[1]) * 75) for a, b in zip(ruta, ruta[1:])]
    obj, acc = fr * sum(seg), 0
    for (a, b), s in zip(zip(ruta, ruta[1:]), seg):
        if acc + s >= obj:
            k = (obj - acc) / s
            return [round(a[0] + (b[0] - a[0]) * k, 4), round(a[1] + (b[1] - a[1]) * k, 4)]
        acc += s
    return list(ruta[-1])


TABLILLAS = [a_lo_largo(SENDA, .06 + .09 * i) for i in range(10)]
TROLL = a_lo_largo(SENDA, .55)
for nom, p in dict(cumbre=CUMBRE, hrothgar=HROTH, ivarstead=IVAR).items():
    if not _dentro(MACIZO, *p):
        print(f"  AVISO: {nom} {p} no cae dentro del macizo (no subiría con la losa)")

LISTA = {}


def toma(nombre, g0, g1, capas, camara, **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo (también `abre`, que el de wow_bandas no)."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = dict(c)
        for k in ("t0", "t1", "t", "abre"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k, val in list(c.items()):
            if isinstance(val, list) and val and isinstance(val[0], list) and len(val[0]) == 2 and \
                    k in ("relieve", "elev", "sale", "op", "gris", "tinteK", "dy", "pinturaK", "brilloK", "oscuro", "sat"):
                c[k] = [[round(a - g0, 3), b] for a, b in val]
        return c
    for k in ("desenfoque", "noche"):
        if isinstance(EX.get(k), list):
            EX[k] = [[round(a - g0, 3), b] for a, b in EX[k]]
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]


def PAPEL(**kw):
    c = dict(tipo="mapa", textura=MAPA8K, segs=64, relieve=0, orla=.35, falda="#0d0b08", gris=.18)
    c.update(kw)
    return c


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=t0, dur=dur, **kw)


def LOSA(elev, sale, op, **kw):
    c = dict(tipo="losa", poligono=MACIZO, tinteK=.03, grosor=1.1, elev=elev, sale=sale, op=op, brillo="#ffe7b0",
             brilloAncho=2.4, canto="#2b2116")
    c.update(kw)
    return c


def faroles(puntos, t0, dur, tam=1.0, nucleo="rgba(255,226,160,1)", op=None):
    """un farol en cada punto, encendidos en orden de t0 a t0 + dur (la capa `luces` los reparte por toda la ruta)."""
    out = []
    for i, (u, v) in enumerate(puntos):
        c = dict(tipo="luces", ruta=[[u, v], [u + .0004, v]], paso=50, t0=round(t0 + dur * i / max(1, len(puntos) - 1), 3),
                 dur=.05, tam=tam, nucleo=nucleo)
        if op is not None:
            c["op"] = op
        out.append(c)
    return out


def bandera(t0, uv, color, emblema="montana", alto=3.2, giro=0, ancla=None):
    c = dict(tipo="bandera", u=uv[0], v=uv[1], alto=alto, t0=t0, color=color, orla="#d9c79a", emblema=emblema,
             emblemaColor="#efe6cf", giro=giro)
    if ancla:
        c["ancla"] = ancla
    return [c, polvo(t0, .5, u=uv[0], v=uv[1], radio=.004 * alto / 2.6, n=18, trozos=0, tam=.7 * alto / 2.6, vel=.5, sube=.5,
                     semilla=int(t0 * 10) % 97)]


# ======================================================================= A · la montaña sagrada y lo que se ve desde ella
g0, g1 = 0.0, F(2) - .25
tMon, tResp, tNac, tGar = W(0, "montana"), W(0, "respiro"), W(0, "nacieron"), W(0, "garganta")
tSur, tCar, tAlta = W(1, "sureste"), W(1, "carrera"), W(1, "alta")
tDesde, tSol, tVen, tMed = W(1, "desde"), W(1, "soledad"), W(1, "ventalia"), W(1, "medio")
PUEBLOS = [CARRERA, CAUCE, HELGEN, FALK, IVAR, [.560, .210], [.420, .310]]      # + Amanecer y Morthal (escudos)
capas = [PAPEL(gris=[[0, .24], [tGar, .2]]),
         dict(tipo="niebla", n=26, poligono=MACIZO, color="#eef2f6", tam=9, alto=2.2, deriva=[.002, -.004],
              op=[[tResp - .4, 0], [tResp + .8, .38], [tNac + 1.6, .26], [tGar + 1.4, 0]], semilla=5),
         *faroles(PUEBLOS, tNac + .1, 1.4, tam=1.6, op=[[tNac, 1], [tSur, 1], [tSur + .8, 0]]),
         LOSA([[tGar - .1, 0], [tGar + .8, 2.0], [tAlta - .1, 2.0], [tAlta + .9, 3.4]], [[tGar - .2, 0], [tGar + .25, 1]],
              [[tGar - .2, 0], [tGar - .1, 1]], ancla="cima_losa", centro=CUMBRE),
         polvo(tGar - .1, .9, poligono=MACIZO, n=60, trozos=18, tam=2.0, vel=1.7, sube=1.5, semilla=7),
         polvo(tAlta, .7, poligono=MACIZO, n=34, trozos=0, tam=1.6, vel=1.2, sube=1.4, semilla=8),
         dict(tipo="flecha", de=CARRERA, a=[CUMBRE[0] - .012, CUMBRE[1] - .02], t0=tCar - .1, dur=1.1, color="#8e1b14",
              oro="#e9d9a8", borde="#1a0c08", ancho=.9, arco=2.4, curva=-.15, op=[[tCar, 1], [tDesde, 1], [tDesde + .6, 0]])]
for i, (pt, tt, nom) in enumerate([(SOLEDAD, tSol, "soledad"), (VENTALIA, tVen, "ventalia"), (CARRERA, tMed, "carrera"),
                                   (AMANECER, tMed + .25, "amanecer"), (HIBERNALIA, tMed + .5, "hibernalia")]):
    capas.append(dict(tipo="mirada", de=CUMBRE, a=pt, dyDe=1.4, dyA=.4, t0=tt - .15, dur=.7, color="#fff1c6",
                      ancho=.12 if i < 2 else .09, t1=g1 - .4))
cam = [dict(t=g0, u=.53, v=.47, dist=96, incl=68, giro=0),
       dict(t=tMon, u=.55, v=.52, dist=86, incl=64, giro=-2),
       dict(t=tResp, u=.59, v=.6, dist=58, incl=58, giro=-6),
       dict(t=tGar, u=.6, v=.62, dist=44, incl=54, giro=-10),
       dict(t=tCar, u=.58, v=.585, dist=48, incl=55, giro=-6),
       dict(t=tAlta + .4, u=.6, v=.61, dist=40, incl=46, giro=-12),
       dict(t=tDesde + .3, u=.56, v=.47, dist=82, incl=58, giro=-4),
       dict(t=tMed, u=.56, v=.45, dist=86, incl=60, giro=-2),
       dict(t=g1, u=.565, v=.455, dist=84, incl=60, giro=-1)]
toma("A_cumbre", g0, g1, capas, cam, sol=[-40, 70, -30], desenfoque=[[0, 3], [tGar, 5], [tDesde, 3]], focoRango=.22,
     anclas=dict(cumbre=[*CUMBRE, 4.6], skyrim=[.5, .45, 0], carrera=[*CARRERA, .3], soledad=[*SOLEDAD, .3],
                 ventalia=[*VENTALIA, .3], amanecer=[*AMANECER, .3], hibernalia=[*HIBERNALIA, .3]))

# ======================================================================= B · Ivarstead → Alto Hrothgar (los 7000 escalones)
g0, g1 = F(2) - .25, F(4) - .3
tSub, tIva, tTom, tSiete = W(2, "subir"), W(2, "ivarstead"), W(2, "toman"), W(2, "7")
tJur, tJue, t732 = W(3, "juran"), W(3, "juego"), W(3, "732")
capas = [PAPEL(gris=.16),
         LOSA(.8, 1, [[g0, 1], [g1, 1]], brilloK=.7),
         *bandera(tIva - .1, IVAR, "#7a2318", alto=2.2, giro=-30, ancla="ivarstead"),
         dict(tipo="ruta", ruta=SENDA, t0=tTom - .1, dur=tSiete + .9 - tTom, color="#f4ead2", borde="#2a1a0e", ancho=.11,
              guion=.22, hueco=.13, dy=.08, punta=False)]
cam = [dict(t=g0, u=.655, v=.705, dist=26, incl=52, giro=24),
       dict(t=tIva, u=.652, v=.698, dist=20, incl=48, giro=18),
       dict(t=tSiete, u=.635, v=.665, dist=24, incl=50, giro=6),
       dict(t=tJur, u=.632, v=.66, dist=26, incl=54, giro=-4),
       dict(t=t732, u=.626, v=.65, dist=22, incl=46, giro=-14),
       dict(t=g1, u=.62, v=.642, dist=21, incl=44, giro=-18)]
toma("B_escalones", g0, g1, capas, cam, sol=[-40, 70, -30], desenfoque=7, focoRango=.2,
     anclas=dict(ivarstead=[*IVAR, 2.6], hrothgar=[*HROTH, 1.2], senda=[*a_lo_largo(SENDA, .5), .6]))

# ======================================================================= C · 7000 pasos desde Alto Hrothgar = Carrera Blanca
g0, g1 = F(4) - .3, F(5) - .3
tCam, tSie, tCima, tTerm, tPla = W(4, "caminas"), W(4, "7000"), W(4, "cima"), W(4, "terminas"), W(4, "plaza")
capas = [PAPEL(gris=.18),
         LOSA([[g0, .8], [tCima, .8], [tCima + .7, 0]], [[tCima + .5, 1], [tCima + 1.0, 0]], [[tCima + .95, 1], [tCima + 1.1, 0]],
              brilloK=.6),
         dict(tipo="ruta", ruta=SENDA, t0=g0 - 3, dur=.1, color="#f4ead2", borde="#2a1a0e", ancho=.11, guion=.22, hueco=.13,
              dy=.08, punta=False, op=[[g0, .8], [tCima, .8], [tCima + .6, 0]]),
         dict(tipo="huellas", ruta=PASOS, t0=tSie, dur=tPla + .2 - tSie, paso=.62, tam=.72, lado=.16, color="#4a1208", fresca=.6),
         dict(tipo="nova", u=CARRERA[0], v=CARRERA[1], radio=2.6, color="#ffe2a8", t0=tPla + .2, t1=tPla + 1.6, cada=.7, dy=.05),
         *bandera(tPla + .15, CARRERA, "#d2b25a", emblema="leon", alto=2.6, giro=-10, ancla="carrera")]
cam = [dict(t=g0, u=.618, v=.632, dist=22, incl=46, giro=-18),
       dict(t=tSie, u=.602, v=.598, dist=20, incl=54, giro=-10),
       dict(t=tCima, u=.584, v=.574, dist=22, incl=58, giro=-4),
       dict(t=tTerm, u=.56, v=.54, dist=22, incl=58, giro=0),
       dict(t=g1, u=.548, v=.526, dist=24, incl=55, giro=4)]
toma("C_pasos", g0, g1, capas, cam, sol=[-40, 70, -30], desenfoque=6, focoRango=.22,
     anclas=dict(hrothgar=[*HROTH, 1.0], cima=[*CUMBRE, 3.6], carrera=[*CARRERA, 3.0], cabeza=[*a_lo_largo(PASOS, .5), .2]))

# ======================================================================= D · las diez tablillas y el troll que no lee
g0, g1 = F(5) - .3, F(6) - .3
tDiez, tGrab, tTroll, tClar, tNing = W(5, "diez"), W(5, "grabadas"), W(5, "troll"), W(5, "claramente"), W(5, "ninguna")
capas = [PAPEL(gris=.12, tinte="#e8dcc2", tinteK=.08),
         dict(tipo="ruta", ruta=SENDA, t0=g0 - 3, dur=.1, color="#f4ead2", borde="#2a1a0e", ancho=.1, guion=.22, hueco=.13,
              dy=.05, punta=False, op=.75),
         *faroles(TABLILLAS, tDiez, tGrab + .6 - tDiez, tam=.7, nucleo="rgba(190,225,255,1)"),
         dict(tipo="nova", u=TROLL[0], v=TROLL[1], radio=1.6, color="#bfe3ff", t0=tTroll, t1=tTroll + 1.4, cada=.7, dy=.04)]
cam = [dict(t=g0, u=.648, v=.69, dist=17, incl=40, giro=34),
       dict(t=tDiez, u=.642, v=.678, dist=16, incl=38, giro=26),
       dict(t=tGrab + .8, u=.632, v=.662, dist=16, incl=40, giro=14),
       dict(t=tTroll, u=TROLL[0], v=TROLL[1] + .004, dist=12, incl=40, giro=6),
       dict(t=g1, u=TROLL[0] - .002, v=TROLL[1], dist=11, incl=42, giro=-2)]
an = {f"t{i}": [u, v, .5] for i, (u, v) in enumerate(TABLILLAS)}
an.update(troll=[*TROLL, .3])
toma("D_tablillas", g0, g1, capas, cam, sol=[-40, 70, -30], desenfoque=7, focoRango=.18, anclas=an)

# ======================================================================= E · DIORAMA: Barbas Grises, el Thu'um, la ventisca
g0, g1 = F(6) - .3, E(7) + .25
tArr, tAH, tBar, tMonj, tHabl, tTie = W(6, "arriba"), W(6, "alto"), W(6, "barbas"), W(6, "monjes"), W(6, "cuando"), W(6, "tiembla")
tMas, tVent, tVoz, tMae, tPaa, tDrag = W(7, "mas"), W(7, "ventisca"), W(7, "voz"), W(7, "maestro"), W(7, "paarthurnax"), W(7, "dragon")
dSube, dLleno, dBaja = tArr + .2, tArr + 4.6, tMas + .45            # sube 4,4 s · baja en 1,2 s (≤ 14 s de 3D grande)
capas = [PAPEL(gris=0, oscuro=[[tVent - .7, 0], [tVent + .3, .42], [tVoz, .42], [tVoz + 1.3, .05]]),
         dict(tipo="diorama", caja=CAJA, altura=f"{DIO}_alt.png", pintura=f"{DIO}_pin.png", aguaMapa=f"{DIO}_agua.png",
              poligono=MACIZO, relieve=[[dSube, 0], [dLleno, 1], [dBaja, 1], [dBaja + 1.2, 0]], alto=6.0, zocalo=.7,
              estratos=1.4, roca="#5a4632", exagera=1.0,
              arboles=dict(n=420, tam=.42, semilla=13, coniferas=1.0, manchas=2.0, pendiente=.45, color="#2f4a33", color2="#4f5a36")),
         polvo(dSube, 2.0, area=[.55, .575, .69, .70], areaPol=MACIZO, n=70, trozos=14, tam=2.0, vel=1.3, sube=1.4, semilla=21)]
for i, r_ in enumerate((5, 8, 11)):
    capas.append(dict(tipo="nova", u=HROTH[0], v=HROTH[1], radio=r_, color="#bfe3ff", t0=tTie + i * .18, t1=tTie + 1.6,
                      cada=.55, dy=1.2))
capas += [polvo(tTie, .6, u=HROTH[0], v=HROTH[1], radio=.035, n=60, trozos=24, tam=1.6, vel=2.4, sube=1.0, semilla=33),
          polvo(tTie + .2, .6, area=[.56, .58, .68, .69], areaPol=MACIZO, n=40, trozos=20, tam=1.2, vel=.8, sube=1.6, semilla=34),
          dict(tipo="ventisca", u=CUMBRE[0], v=CUMBRE[1], radio=3.0, alto=4.0, n=1800, tam=.42, t0=tVent - .5, abre=tVoz,
               vel=1.6, semilla=9),
          dict(tipo="nova", u=CUMBRE[0], v=CUMBRE[1], radio=5, color="#dff1ff", t0=tVoz, t1=tVoz + 1.2, cada=.6, dy=.05),
          dict(tipo="sello", u=CUMBRE[0], v=CUMBRE[1], radio=1.5, color="#eaf6ff", t0=tPaa - .1, dur=.9, gira=3, dy=.05,
               op=[[tPaa, 1], [g1, 1]])]
cam = [dict(t=g0, u=.615, v=.64, dist=44, incl=72, giro=0),
       dict(t=dSube + 1.2, u=.612, v=.632, dist=40, incl=54, giro=12),
       dict(t=dLleno, u=.61, v=.628, dist=34, incl=38, giro=30),
       dict(t=tMonj + 1, u=.608, v=.624, dist=30, incl=36, giro=40),
       dict(t=tTie, u=.608, v=.618, dist=28, incl=36, giro=44),
       dict(t=dBaja, u=.61, v=.625, dist=30, incl=40, giro=40),
       dict(t=dBaja + 1.2, u=.614, v=.645, dist=24, incl=64, giro=24),
       dict(t=tVoz, u=.615, v=.648, dist=18, incl=60, giro=16),
       dict(t=tPaa, u=.615, v=.65, dist=15, incl=58, giro=8),
       dict(t=g1, u=.615, v=.65, dist=14, incl=58, giro=4)]
toma("E_diorama", g0, g1, capas, cam, sol=[-50, 60, -20],
     desenfoque=[[g0, 2], [dSube + 1, 5], [dLleno, 9], [dBaja, 9], [dBaja + 1.2, 5], [g1, 5]], focoRango=.2,
     anclas=dict(hrothgar=[*HROTH, 2.6], barbas=[*HROTH, 5.0], cumbre=[*CUMBRE, 1.2], paarthurnax=[*CUMBRE, 4.5]))

# ======================================================================= F · Alduin al futuro: la herida del tiempo
g0, g1 = E(7) + .25, F(9) - .3
tCum, tAnt, tAld, tFut, tPerg, tHer = W(8, "cumbre"), W(8, "antiguos"), W(8, "alduin"), W(8, "futuro"), W(8, "pergamino"), W(8, "herida")
HEROES = [[CUMBRE[0] - .012, CUMBRE[1] + .006], [CUMBRE[0] + .011, CUMBRE[1] + .008], [CUMBRE[0], CUMBRE[1] - .012]]
capas = [PAPEL(gris=[[g0, .14], [tHer, .3]], oscuro=[[tFut, 0], [tHer, .25]])]
for i, h in enumerate(HEROES):
    capas += bandera(tAnt + i * .28, h, "#7a1d14", emblema="montana", alto=2.0, giro=-20 + i * 40)
capas += [dict(tipo="sello", u=CUMBRE[0], v=CUMBRE[1], radio=2.4, color="#9fd8ff", t0=tFut - .2, dur=1.0, gira=10, haz=9, dy=.05),
          dict(tipo="nova", u=CUMBRE[0], v=CUMBRE[1], radio=4.2, color="#9fd8ff", t0=tFut, t1=tFut + 1.5, cada=.5, dy=.06),
          polvo(tFut, .5, u=CUMBRE[0], v=CUMBRE[1], radio=.02, n=30, trozos=0, tam=1.0, vel=1.2, sube=1.8, color="#dff1ff", semilla=41)]
cam = [dict(t=g0, u=.615, v=.65, dist=15, incl=56, giro=-4),
       dict(t=tCum, u=.615, v=.652, dist=16, incl=46, giro=-18),
       dict(t=tAld, u=.615, v=.65, dist=17, incl=40, giro=-28),
       dict(t=tFut, u=.615, v=.648, dist=16, incl=36, giro=-34),
       dict(t=tHer, u=.615, v=.648, dist=13, incl=38, giro=-42),
       dict(t=g1, u=.615, v=.648, dist=12.5, incl=40, giro=-46)]
toma("F_herida", g0, g1, capas, cam, sol=[-40, 70, -30], desenfoque=7, focoRango=.18,
     anclas=dict(cumbre=[*CUMBRE, .6], alduin=[*CUMBRE, 6.5], heroes=[*CUMBRE, 2.6]))

# ======================================================================= G · 766 metros: el «cerro» visto de lado, y el cierre
g0, g1 = F(9) - .3, FIN
tSec, tMasA, tArch, t766 = W(9, "secreto"), W(9, "montana"), W(9, "archivos"), W(9, "766")
tDiez2, tDrag2, tNada, tCerro = W(10, "10"), W(10, "dragon"), W(10, "nada"), W(10, "cerro")
capas = [PAPEL(gris=[[g0, .12], [tNada, .2]]),
         LOSA([[tMasA - .1, 0], [tMasA + 1.4, .3], [t766, .3], [t766 + 1.2, .8], [tNada, .8], [tCerro + .2, 0]],
              [[tMasA - .2, 0], [tMasA + .4, 1], [tCerro + .1, 1], [tCerro + .7, 0]],
              [[tMasA - .2, 0], [tMasA - .1, 1], [tCerro + .65, 1], [tCerro + .8, 0]],
              brillo=False, canto="#c9b48a", ancla="cerro", centro=CUMBRE),   # brillo con cámara rasante = puntos negros en el filete (kit)
         polvo(tMasA, .8, poligono=MACIZO, n=40, trozos=0, tam=1.4, vel=1.2, sube=1.0, semilla=51),
         dict(tipo="ruta", ruta=SENDA, t0=tDiez2, dur=.9, color="#f4ead2", borde="#2a1a0e", ancho=.12, guion=.24, hueco=.13,
              dy=.06, punta=False, op=[[tDiez2, 1], [tNada, 1], [tNada + .6, 0]]),
         *faroles(TABLILLAS, tDiez2, .8, tam=.6, nucleo="rgba(190,225,255,1)", op=[[tDiez2, 1], [tNada, 1], [tNada + .6, 0]]),
         dict(tipo="sello", u=CUMBRE[0], v=CUMBRE[1], radio=1.2, color="#eaf6ff", t0=tDrag2 - .1, dur=.6, gira=3, dy=.05,
              op=[[tDrag2, 1], [tNada, 1], [tNada + .6, 0]])]
cam = [dict(t=g0, u=.615, v=.652, dist=14, incl=40, giro=-40),
       dict(t=tSec + .6, u=.615, v=.66, dist=22, incl=30, giro=-60, fov=28),
       dict(t=t766, u=.617, v=.655, dist=20, incl=27, giro=-74, fov=26),
       dict(t=t766 + 2.2, u=.617, v=.655, dist=19.5, incl=27, giro=-78, fov=26),
       dict(t=tDiez2, u=.632, v=.665, dist=26, incl=44, giro=-30),
       dict(t=tDrag2, u=.62, v=.655, dist=22, incl=50, giro=-18),
       dict(t=tNada, u=.6, v=.6, dist=48, incl=60, giro=-6),
       dict(t=tCerro + 1.2, u=.54, v=.49, dist=92, incl=66, giro=0),
       dict(t=g1, u=.53, v=.48, dist=96, incl=68, giro=0)]
toma("G_cerro", g0, g1, capas, cam, sol=[-40, 70, -30], desenfoque=[[g0, 6], [tSec + .6, 8], [tNada, 6], [tCerro + 1, 3]],
     focoRango=.22, anclas=dict(cumbre=[*CUMBRE, .2], pie=[.553, .663, 0], tope=[.566, .663, .02], ivarstead=[*IVAR, .3],
                                hrothgar=[*HROTH, .3], senda=[*a_lo_largo(SENDA, .5), .3]))

json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
json.dump(dict(TABLILLAS=TABLILLAS, TROLL=TROLL, SENDA=SENDA, PASOS=PASOS, FIN=FIN), open(os.path.join(AQUI, "tomas", "_puntos.json"), "w"), indent=1)
tot = sum(b - a for a, b in LISTA.values())
for n, (a, b) in LISTA.items():
    print(f"{n:14s} {a:7.2f} → {b:7.2f}  ({b - a:5.1f} s)")
print(f"{len(LISTA)} tomas · {tot:.1f} s de 3D · fin {FIN}")
