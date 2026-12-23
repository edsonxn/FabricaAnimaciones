# -*- coding: utf-8 -*-
"""PHILLY SPECIAL · tomas y B-roll con el look «ATARDECER» v3 [Tlacuache 21-dic-2026; Edson: «Sí, rehazlo»].
Corre las coreografías de tomas.py / tomas2.py / broll.py / broll2.py (rutas, reloj y globos casados con la voz), les pone el
molde look_v3 y escribe los mismos JSON. T1 (gancho) es nueva: la receta de la escena de 10 s sobre la voz de la intro.
  PYTHONUTF8=1 python videos/nfl_philly_special/atlas/tomas_v3.py [T1 T5 br05 …]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tomas as TM  # noqa: E402
import tomas2 as T2  # noqa: E402
import broll as B1  # noqa: E402
import broll2 as B2  # noqa: E402
import look_v3 as V  # noqa: E402
import encuadre  # noqa: E402
from tomas import AQUI, ATRAPA, CIAN, EQ, NARANJA, REL, SNAP, Toma, reparto  # noqa: E402

ORO = V.ORO
_guarda = Toma.guarda
Toma.guarda = lambda self, ruta: self            # las coreografías viejas devuelven la toma; aquí se transforma y se escribe
OF = ["lt", "lg", "c", "rg", "rt", "qb", "rb", "te1", "wr1", "te2", "wr2"]
DE = ["de1", "dt1", "dt2", "de2", "lb1", "lb2", "cb1", "cb2", "s1", "s2", "s3"]
VS, VP, VR = (SNAP, SNAP + .42), (SNAP + 1.22, SNAP + 1.54), (REL, ATRAPA)      # los tres vuelos del balón


def T1():
    """GANCHO 0-42,5: un solo plano pegado al balón. Voz: 5,9 Foles se va de su lugar · 11,3 al corredor · 12,9 al ala cerrada ·
    16,9 «throws it» · 17,4-21 casi congelado, «Nobody is anywhere near him» · 21,9 «This is the Philly Special» = atrapada ·
    27,2 rebobina y se arma jugador por jugador · 35 las rutas."""
    T = Toma("T1_philly", 0, 42.5)
    js, balon = reparto()
    for j in js:
        if j["id"] == "qb":
            j["mira"] = j["mira"][:-1] + [[ATRAPA + .25, 300], [ATRAPA + 1.0, 318]]
    TD = 22.1
    reloj = [[0, 0], [5.9, .5], [10.6, 4.1], [11.55, SNAP], [12.6, SNAP + .42], [13.9, SNAP + 1.22], [14.9, SNAP + 1.54], [16.95, REL],
             [18.5, REL + .40], [20.9, REL + .55], [TD, ATRAPA], [22.7, ATRAPA + .5], [23.7, ATRAPA + 1.5], [26.4, TM.FIN], [28.0, .25], [42.5, .25]]
    T.capa(TM.estadio_dia())
    T.capa(dict(tipo="jugadores_nfl", equipos=EQ, jugadores=js, balon=balon, reloj=reloj))
    it = V.hilos(VS, VP, VR)
    it += [dict(tipo="etiqueta", sigue="qb", titulo="NICK FOLES", sub="#9 · QB", t0=6.2, t1=10.7, color=CIAN, alto=.115),
           dict(tipo="etiqueta", sigue="rb", titulo="COREY CLEMENT", sub="#30 · RB", t0=12.4, t1=13.6, color=CIAN, alto=.115),
           dict(tipo="etiqueta", sigue="te2", titulo="TREY BURTON", sub="#88 · TE", t0=14.8, t1=17.0, color=CIAN, alto=.115),
           dict(tipo="zona", sigue="qb", r=2.6, t0=18.9, t1=21.6, color=ORO, cil=False),                          # «Nobody is anywhere near him»
           dict(tipo="etiqueta", sigue="qb", titulo="NICK FOLES", sub="#9 · QB", t0=22.35, t1=26.2, color=ORO, alto=.115)]
    it += [dict(tipo="marca", sigue=i, simbolo="O", t0=28.4 + k * .42, t1=42.4) for k, i in enumerate(OF)]
    it += [dict(tipo="marca", sigue=i, simbolo="X", t0=33.2 + k * .1, t1=42.4) for k, i in enumerate(DE)]
    it += [dict(tipo="ruta", sigue="rb", de=SNAP + .4, a=SNAP + 1.3, t0=35.3, dur=.8, color=CIAN, ancho=.28),
           dict(tipo="ruta", sigue="te2", de=SNAP, a=REL, t0=35.9, dur=1.3, color=CIAN, ancho=.34),
           dict(tipo="ruta", sigue="qb", de=SNAP + .5, a=ATRAPA, t0=37.0, dur=1.2, color=ORO, ancho=.42),
           dict(tipo="ruta", sigue="wr2", de=SNAP, a=SNAP + 2.8, t0=37.6, dur=.9, color=CIAN, ancho=.22, punteada=True),
           dict(tipo="ruta", sigue="lb1", de=SNAP, a=REL, t0=38.4, dur=.9, color=NARANJA, ancho=.26)]
    T.capa(dict(tipo="holo_nfl", items=it))
    T.escena(desenfoque=[[0, 5], [6, 6], [11.5, 7], [15, 5], [17, 3.5], [20, 5], [22.1, 8], [26, 6], [28.2, 2.5], [42.5, 2.5]])
    # CÁMARA: detrás de la ofensiva, casi a ras → con Foles hasta la línea → el balón (camino de la escena de 10 s, estirado a la voz)
    T.cam(0.0, x=46.8, z=-.6, y=.7, dist=13.0, incl=15, giro=292, fov=36)
    T.cam(4.6, x=46.2, z=-.2, y=.8, dist=11.0, incl=14, giro=296, fov=36)
    T.cam(7.4, x=45.6, z=1.4, y=1.05, dist=8.6, incl=12, giro=296, fov=36)
    T.cam(9.8, x=47.0, z=2.6, y=1.05, dist=8.2, incl=11, giro=300, fov=36)
    T.cam(11.3, x=47.9, z=.3, y=.65, dist=7.0, incl=7, giro=286, fov=35)
    T.cam(12.5, x=44.4, z=-.4, y=1.0, dist=8.8, incl=18, giro=278, fov=38)
    T.cam(13.8, x=42.5, z=-2.9, y=.95, dist=8.8, incl=27, giro=244, fov=38)
    T.cam(14.9, x=42.2, z=-2.0, y=.95, dist=8.8, incl=25, giro=243, fov=38)
    T.cam(16.9, x=44.0, z=4.6, y=1.35, dist=7.2, incl=9, giro=264, fov=38)
    T.cam(18.5, x=47.2, z=7.4, y=1.5, dist=9.0, incl=24, giro=280, fov=38)
    T.cam(20.6, x=48.8, z=8.2, y=1.2, dist=9.6, incl=27, giro=300, fov=38)                                    # abre: Foles solo en su aro
    T.cam(22.1, x=50.8, z=9.7, y=1.25, dist=6.6, incl=6, giro=306, fov=37)
    T.cam(23.8, x=51.5, z=10.0, y=1.75, dist=5.8, incl=-7, giro=318, fov=38)
    T.cam(26.3, x=51.7, z=10.1, y=2.0, dist=6.4, incl=-11, giro=328, fov=39)
    T.cam(28.4, x=49.6, z=1.2, y=1.0, dist=24.0, incl=50, giro=292, fov=40)
    T.cam(33.0, x=49.4, z=1.5, y=1.0, dist=23.0, incl=52, giro=268, fov=40)
    T.cam(37.5, x=47.2, z=2.6, y=1.0, dist=20.0, incl=36, giro=246, fov=38)
    T.cam(42.5, x=47.0, z=1.6, y=1.0, dist=27.0, incl=30, giro=222, fov=40)
    return V.aplica(T, piso=((33, 63), (-15, 19)), briznas=((30, 62), (-20, 24)), n=16, euforia=[[0, .1], [17, .15], [21.4, .5], [22.4, 1], [26, 1], [28, .15], [42.5, .15]],
                    ondas=[dict(x=48.4, z=0, t0=11.55, radio=4.5, ancho=.9, fuerza=.9, dur=.8), dict(x=51.0, z=9.9, t0=TD, radio=13, ancho=1.9, fuerza=1.9, dur=1.5)],
                    pintura=[dict(texto="4TH & GOAL", x=45.4, z=3.1, giro=294, alto=.86, t0=.35, t1=5.2, entra=.7),
                             dict(texto="1 SNAP", x=45.2, z=-3.2, giro=288, alto=1.15, t0=11.65, t1=13.0),
                             dict(texto="2 PITCH", x=39.95, z=-3.1, giro=243, alto=1.05, t0=13.8, t1=15.2),
                             dict(texto="3 PASS", x=46.2, z=7.6, giro=275, alto=1.35, t0=17.0, t1=18.8)],
                    golpes=[(11.55, .35), (TD, .9)], alabeo=[[0, 0], [12.8, -1.4], [15.5, 1.6], [18.5, -1], [22.1, 0]], mano=.55, k_etq=1)


def T2a():
    return V.acerca(V.aplica(TM.T2a(), n=8, ondas=[dict(x=45, z=1.5, t0=35.2, radio=7, ancho=1.1, fuerza=1.1, dur=1.2), dict(x=45, z=1.5, t0=36.4, radio=9, ancho=1.1, fuerza=1.1, dur=1.2)]), .82, 9)


def T2b():
    TT = TM.T2b()
    js = {j["id"]: j for j in next(c for c in TT.E["capas"] if c["tipo"] == "jugadores_nfl")["jugadores"]}
    num = [dict(texto=str(k + 1), x=45.5 if k == 0 else 46.0, z=round(encuadre.pos(js[i]["ruta"], 3.85)[1] + (.95 if k == 0 else .5), 2), giro=272, alto=1.45, t0=round(tt - 197, 2), t1=29.0, entra=.25)
           for k, (i, tt) in enumerate(zip(["wr1", "lt", "lg", "c", "rg", "rt"], [209.6, 209.98, 210.36, 210.74, 211.12, 211.5]))]
    lin = []                                     # del número pintado a la base de quien cuenta (el 6 caía bajo Foles)
    for n, i in zip(num, ["wr1", "lt", "lg", "c", "rg", "rt"]):
        px, pz = encuadre.pos(js[i]["ruta"], 3.85)
        if i == "rt":
            n["z"] = round(pz + 1.35, 2)
        lin.append(dict(tipo="ruta", puntos=[[n["x"] + .75, n["z"]], [px - .55, pz + (.3 if i == "rt" else 0)]], t0=n["t0"] + .1, dur=.25, t1=29.0, color="#ffffff", ancho=.12))
    T = V.acerca(V.aplica(TT, n=8, pintura=num, items=lin), .88, 9)
    for c in T.E["camara"]:
        if 15.9 <= c["t"] <= 28.1:                # los siete en la línea, del 1 al 7, dentro de cuadro
            c["v"], c["dist"] = .588, max(c["dist"], 25.5)
            c["t"] = 28.9 if c["t"] == 28.0 else c["t"]
    return T


def T3a():
    return V.acerca(V.aplica(TM.T3a(), n=10, golpes=[(7.5, .35)], euforia=[[0, .1], [54, .2]], items=V.hilos(VS + (13.5,), VP + (40.5,)),
                             ondas=[dict(x=48.4, z=0, t0=7.5, radio=4.5, ancho=.9, fuerza=.9, dur=1.2)],
                             pintura=[dict(texto="REVERSE", x=38.4, z=1.2, giro=240, alto=1.7, t0=37.2, t1=41.8, entra=.6)]), .82, 9)


def T3b():
    TT = TM.T3b()
    for c in TT.E["capas"]:
        for i in c.get("items", []):
            if i["tipo"] == "arco":
                i["t1"] = 27.9            # el arco es la «opción 4»; al soltar el balón lo releva el hilo de luz
    return V.acerca(V.aplica(TT, n=12, golpes=[(35.1, .9)], euforia=[[0, .15], [32, .3], [34.6, .6], [35.5, 1], [41, .9], [44, .1], [48.7, .1]], items=V.hilos(VR),
                             ondas=[dict(x=51.0, z=9.9, t0=35.1, radio=13, ancho=1.9, fuerza=1.9, dur=1.5)]), .86, 8)


def T6():
    TT = T2.T6()
    for c in TT.E["camara"]:
        if c["t"] == 4.8:                       # Foles entero cuando suelta el pase (5,0)
            nx = Toma("_", 0, 1)
            nx.cam(5.3, x=-13.0, z=5.5, y=1.0, dist=40, incl=36, giro=-110, fov=38)
            c.update(nx.E["camara"][0])
    return V.acerca(V.aplica(TT, separa=("qb", "rb"), piso=((-22, 46), (-20, 23)), briznas=((-24, 47), (-20, 25)), n=16, golpes=[(9.0, .5)], salto=6.62, euforia=[[0, .1], [6, .2], [7.2, .9], [9.2, 1]],
                             items=V.hilos((2.65, 3.05), (5.0, 6.8)), sin=("onda", "arco"),
                             pintura=[dict(texto="WHEEL ROUTE", x=25.2, z=12.7, giro=230, alto=1.25, t0=5.95, t1=7.75, entra=.4)]), .8, 9)


def T4a():
    TT = T2.T4a()
    TT.E["capas"][1]["items"][0]["v3"] = True
    return V.aplica(TT, piso=((-14, 14), (-12, 12)), n=8)


def T4b():
    L = lambda g: round(g - 380.15, 2)  # noqa: E731
    return V.acerca(V.aplica(T2.T4b(), n=10, golpes=[(L(387.3), .6)], euforia=[[0, .1], [L(386.8), .3], [L(387.8), 1], [L(391), .8], [L(393), .3], [32, .15]],
                             items=V.hilos(VS, VP, VR),
                             zonas=dict(der=dict(color="#4b2580", color2="rgba(255,255,255,.05)", texto="MINNESOTA"), izq=dict(color="#4b2580", color2="rgba(255,255,255,.05)", texto="MINNESOTA")),
                             ondas=[dict(x=50, z=9.9, t0=L(387.3), radio=11, ancho=1.6, fuerza=1.7, dur=1.3)]), .84, 9)


def T5():
    L = lambda g: round(g - 444.03, 2)  # noqa: E731
    SN = 2.0
    return V.acerca(V.aplica(T2.T5(), separa=("qb", "rb", "wr"), piso=((-46, 4), (-20, 22)), briznas=((-50, 6), (-24, 26)), n=10, golpes=[(L(462.6), .8)], euforia=[[0, .1], [L(459), .5], [L(462.4), .5], [L(464), .1], [25, .1]],
                             items=V.hilos((SN, SN + .4), (SN + 1.7, SN + 2.0), (SN + 2.9, SN + 4.2)), sin=("onda", "arco"),
                             pintura=[dict(texto="4TH & 5", x=-6.5, z=0, giro=102, alto=2.6, t0=L(466.0), entra=.6)]), .84, 7)


# ------------------------------------------------------------------------------------------------ B-roll (solo los segundos que usa el montaje)
def _br(f, k=1.0, **kw):
    def g():
        T = f()
        kw.setdefault("piso", ((-20, 20), (-18, 18)))
        kw.setdefault("n", 8)
        V.aplica(T, **kw)
        return V.acerca(T, k) if k != 1 else T
    return g


def br03():
    T = B1.br03()
    T.E["desenfoque"] = 3.0
    T.E["camara"] = []
    T.cam(0, x=53.6, z=-28.0, y=1.0, dist=8.4, incl=5, giro=284, fov=36)
    T.cam(12, x=53.8, z=-6.5, y=1.0, dist=7.4, incl=7, giro=272, fov=36)
    T.cam(28, x=53.6, z=24.0, y=1.0, dist=8.0, incl=5, giro=262, fov=36)
    return T


def br02():
    """a ras del pasto junto a la línea: las dos escuadras pasan frente al lente."""
    T = B1.br02()
    T.E["desenfoque"] = 3.0
    T.capa(B1.jug_quietos(0.0))
    T.E["camara"] = []
    T.cam(0, x=44.0, z=-7.6, y=.62, dist=3.0, incl=1, giro=196, fov=38)
    T.cam(14, x=47.6, z=-8.0, y=.62, dist=3.2, incl=0, giro=182, fov=38)
    T.cam(28, x=53.0, z=-8.5, y=.70, dist=3.2, incl=1, giro=166, fov=38)
    return T


def br08():
    T = B1.br08()
    for c in T.E["capas"]:
        for i in c.get("items", []):
            if i["tipo"] == "balon":
                i.update(espiral=.09, eje=[0, 0, 0])
    return T


def br13():
    """la estatua con el molde nuevo: los dos bustos de bronce (Foles y su entrenador) frente a frente, cielo de atardecer."""
    T = B1.br13() if hasattr(B1, "br13") else B2.br13()
    for c in T.E["capas"]:
        if c["tipo"] == "estadio_nfl":
            c.update(atardecer=True, solColor="#ffc98a", solK=6.0, cieloColor="#b9cdf6", sueloColor="#8a7a5a", rellenoK=.9, entornoK=.8, niebla=dict(color="#f0cfa6", densidad=.0022))
        elif c["tipo"] == "jugadores_nfl":
            c.pop("modelo", None)
            c.pop("fichas", None)
            c["equipos"] = dict(EQ, PHI_COACH=B1.EQ["PHI_COACH"])
            c.update(pieza="busto", casco=V.AT + "modelos/casco_13688.glb", estela=False, anillos=False)
            for j in c["jugadores"]:
                j["poses"] = [[-99, "erguido"]]
                j["mira"] = [[-99, [.35, -1.3] if j["id"] == "foles" else [-.35, -1.3]]]      # 3/4 a la cámara
                j["ruta"] = [[t, x + (-.14 if j["id"] == "foles" else .14), z] for t, x, z in j["ruta"]]
                if j["id"] == "doug":
                    j["eq"] = "PHI_COACH"
                for k in ("sinCasco", "cascoMano", "gorraBronce"):
                    j.pop(k, None)
    T.E["desenfoque"] = 8.0
    T.E["sol"] = [-26.0, 20.0, -22.0]              # del lado de la cámara: el bronce se ve, no la silueta
    T.escena(ambientacion=dict(ao=.75, aoRadio=.8, bruma=0, tinte=[1.03, 1.0, .965], sat=1.14, contraste=1.12, vineta=.22, sol=1.0, solTinte=0), brumaCielo=False, bloom=.45,
             bloomRadio=34, bloomUmbral=.86, dofMip=True, obturador=dict(n=8, angulo=.5, sol=.014), tonemap=True, topeBrillo=1.4, dofSano=True)
    return T


def banda(f, g0, g1):
    """la banda vista DESDE EL CAMPO: caras y números de frente, la tribuna cerca detrás (el sol ya no lava el verde)."""
    T = f()
    z = next(c for c in T.E["capas"] if "jugadores" in c)["jugadores"][0]["ruta"][0][2]
    T.E["camara"] = []
    T.cam(0, x=-2.2, z=z, y=1.15, dist=9.0, incl=6, giro=g0, fov=34)
    T.cam(14, x=-2.2, z=z, y=1.15, dist=7.6, incl=5, giro=(g0 + g1) / 2, fov=34)
    T.cam(28, x=-1.8, z=z, y=1.15, dist=8.8, incl=7, giro=g1, fov=34)
    return T


def br15():
    """el HUDDLE (22-dic): la voz cuenta que Foles canta «Philly Special» en el corrillo y que Torrey Smith no lo oyó (133,8-148,6).
    Los once en rueda; todos miran a Foles menos Torrey (#82), que mira a la tribuna hasta que le repiten la jugada."""
    import math
    T = B1.base("br15_huddle", desenfoque=4.5)
    cx, cz, r = 41.2, 0.0, 2.35
    foles, orden = [cx + r, cz], [(9, 0), (62, 33), (82, 66), (65, 99), (79, 131), (61, 164), (72, 196), (86, 229), (88, 262), (17, 295), (30, 327)]
    js = []
    for k, (num, g) in enumerate(orden):
        x, z = cx + r * math.cos(math.radians(g)), cz + r * math.sin(math.radians(g))
        mira = [[0, [cx, cz]]] if num == 9 else [[0, foles]]
        if num == 82:
            mira = [[0, 40], [12.5, foles]]
        js.append(B1.jugador("h%d" % num, "PHI", num, "", "X", [[0, round(x, 2), round(z, 2)]], poses=[[-99, "erguido"]], mira=mira,
                             piel=["#e0b896", "#7a4e33", "#4a2e1e", "#c79a7a"][k % 4]))
    for num, x, z in ((98, 50.6, 4.6), (90, 50.8, 1.2), (92, 50.7, -3.4), (53, 53.0, 3.0), (32, 54.5, -1.6), (23, 53.4, -6.2), (24, 52.6, 9.8)):
        js.append(B1.jugador("d%d" % num, "NE", num, "", "X", [[0, x, z]], poses=[[-99, "erguido"]], mira=[[0, -90]], piel="#7a4e33"))
    T.capa(dict(tipo="jugadores_nfl", equipos=EQ, jugadores=js, balon=[]))
    onda = lambda t: dict(tipo="onda", x=foles[0], z=foles[1], t0=t, t1=t + 1.6, color=CIAN, radio=5.2, op=[[t, .9], [t + 1.6, 0]])  # noqa: E731
    T.capa(dict(tipo="holo_nfl", fotos="/videos/nfl_philly_special/atlas/fotos/", items=[
        dict(tipo="etiqueta", sigue="h9", titulo="NICK FOLES", sub="#9 · QB", t0=.8, t1=9.0, color=CIAN, alto=.115),
        dict(tipo="etiqueta", sigue="h82", titulo="TORREY SMITH", sub="#82 · WR", t0=10.3, t1=16.5, color=CIAN, alto=.115),
        onda(4.0), onda(4.6), onda(12.7), onda(13.3)]))
    T.cam(0, x=cx + .6, z=cz, y=1.0, dist=11.5, incl=27, giro=292, fov=36)
    T.cam(5.0, x=cx + 1.2, z=cz, y=1.05, dist=9.0, incl=24, giro=276, fov=36)
    T.cam(9.0, x=cx + 1.0, z=cz + .4, y=1.05, dist=9.0, incl=24, giro=262, fov=36)
    T.cam(11.0, x=cx + 1.2, z=cz + 1.2, y=1.1, dist=7.6, incl=22, giro=244, fov=36)
    T.cam(16, x=cx + 1.2, z=cz + 1.0, y=1.1, dist=7.0, incl=20, giro=236, fov=36)
    return T


GOL = dict(piso=((34, 64), (-22, 22)))
BR = dict(
    br01=_br(B1.br01), br02=_br(br02, **GOL), br03=_br(br03, piso=((40, 63), (-27, 27))), br04=_br(B1.br04),
    br05=_br(lambda: banda(B1.br05, 48, -46), piso=((-14, 10), (-38, -18)), briznas=((-16, 14), (-27.4, -10))),
    br06=_br(lambda: banda(B1.br06, 226, 132), piso=((-14, 10), (18, 38)), briznas=((-16, 14), (10, 27.4))), br07=_br(B1.br07, .8, **GOL),
    br08=_br(br08, piso=((34, 60), (-14, 14))), br09=_br(B1.br09, euforia=[[0, .9], [28, .9]]), br10=_br(B1.br10, euforia=[[0, 1], [28, 1]]),
    br11=_br(B1.br11, piso=((36, 63), (4, 30))), br12=_br(B1.br12, **GOL), br13=br13,
    br14=_br(B2.br14, .88, piso=((-14, 18), (-16, 16)), n=16, golpes=((6.33, .9),), items=V.hilos((1.0, 1.4))),
    br15=_br(br15, piso=((30, 58), (-14, 14)), n=12))
TOMAS = dict(T1=T1, T2a=T2a, T2b=T2b, T3a=T3a, T3b=T3b, T4a=T4a, T4b=T4b, T5=T5, T6=T6)

USO = dict(br01=23.8, br02=27.7, br03=18.1, br04=10.4, br05=26.3, br06=26.9, br07=27.8, br08=17.8, br09=13.6, br10=18.7, br11=15.8, br12=27.4, br13=12.5, br14=10.2, br15=15.5)

if __name__ == "__main__":
    pide = sys.argv[1:]
    for k, f in {**TOMAS, **BR}.items():
        if pide and k not in pide:
            continue
        T = f()
        T.E["anclas"] = {}
        if k in USO:                              # solo los segundos que usa el montaje (llenar_medios.py) + medio de margen
            T.E["a"] = min(T.E["a"], USO[k] + .5)
        d = os.path.join(AQUI, "broll", "tomas") if k in BR else os.path.join(AQUI, "tomas")
        print(_guarda(T, os.path.join(d, T.nombre + ".json")))
