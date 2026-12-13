# -*- coding: utf-8 -*-
"""ESTUDIO _ref_forsaken (13-dic-2026): recreación «al milímetro» de los primeros 25 s de IA6dEQpchy8 (Azeroth Mapped Out,
«How the Forsaken Built a Kingdom») para medir si el Kit Atlas llega a esa calidad. NO se publica.
Tiempos = segundos de la REFERENCIA (sin voz propia): canales/arte/cronicas_warcraft/ref_IA6dEQpchy8/desglose_0-25.md.
  PYTHONUTF8=1 python videos/_ref_forsaken/atlas/tomas.py      → atlas/tomas/B.json (+ A.json)
Toma B (2,5 → 25,5) = P2-P13: mapa de Tirisfal → el MISMO mapa sube en diorama con pinos del juego, la ciudad de Lordaeron en
su meseta y la necrópolis grande en niebla gris-verde → rayo verde → estallido → vuelve al mapa con la necrópolis en mini.
"""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
RAIZ = os.path.dirname(os.path.dirname(V))
R = "/videos/_ref_forsaken"
W_, H_ = 1920, 1080
sys.path.insert(0, RAIZ)
from nucleo.atlas3d.biblioteca import modelos   # noqa: E402

GIRO_MAX = 35.0


def _local(lst, g0):
    return [[round(a - g0, 3), b] for a, b in lst]


def toma(nombre, g0, g1, capas, camara, **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo (como wow_16dic, + cielo/niebla/zoom)."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = json.loads(json.dumps(c))
        for k in ("t0", "t1", "t", "abre", "parte"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "zoom", "oscuro",
                  "pinturaK", "brilloK", "focoK", "sat", "quema", "k", "y", "marcha", "int"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = _local(c[k], g0)
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        for k in ("cielo", "niebla", "relleno"):
            if isinstance(c.get(k), dict):
                for kk in ("op", "densidad", "mezcla", "int"):
                    if isinstance(c[k].get(kk), list):
                        c[k][kk] = _local(c[k][kk], g0)
        return c
    for q in camara:
        assert abs(q.get("giro", 0)) <= GIRO_MAX, q
    for k in ("desenfoque", "noche"):
        if isinstance(EX.get(k), list) and EX[k] and isinstance(EX[k][0], list):
            EX[k] = _local(EX[k], g0)
    EX.setdefault("dofSano", True)
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(nombre, g0, g1)


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=t0, dur=dur, **kw)


def caja(u0, v0, u1, v1):
    return [[u0, v0], [u1, v0], [u1, v1], [u0, v1]]


def disco(u, v, r, n=20, D=73.22):
    import math
    return [[round(u + r * math.cos(a) / 100, 4), round(v + r * math.sin(a) / D, 4)]
            for a in [i * 2 * math.pi / n for i in range(n)]]


# ------------------------------------------------------------------------------------------------ material
NORTE = f"{R}/atlas/mapas/norte_8k.jpg"
NJ = json.load(open(os.path.join(AQUI, "mapas", "norte_8k.json"), encoding="utf-8"))
POL_TIR = NJ["poligonos"]["tirisfal"]
CAJA = [0.16, 0.10, 0.70, 0.62]                     # la del `preparar.py diorama` (lord_*)
UC = [.44, .378]                                    # ruinas de Lordaeron dibujadas en el mapa (= meseta del _alt)
# la ciudad 3D va en el letrero, SOBRE la meseta, con su frente en el acantilado del lago (lo calcula diorama/hacer_alt2.py)
CIU = json.load(open(os.path.join(AQUI, "diorama", "ciudad.json"), encoding="utf-8"))["ciu"]
NAXX_UV = [CIU[0], CIU[1] + .012]                   # la necrópolis flota justo encima, un poco delante (P5-P8)
NORTE_SIN = f"{R}/atlas/mapas/norte_8k_sin.jpg"     # el mapa sin el letrero ni el punto rojo (diorama/hacer_alt2.py)
CIUDAD = f"{R}/atlas/modelos/lordaeron_ligera.glb"
NECRO = f"{R}/atlas/modelos/g_necropolis.glb"
COPAS = modelos("tirisfalglade", "arbol", incluir="canopytree")
PINOS = modelos("tirisfalglade", "arbol", incluir="gladetree01")
ARBUSTOS = modelos("tirisfalglade", "arbusto", incluir="bush")

# ------------------------------------------------------------------------------------------------ tiempos (ref.)
# MEDIDOS a 4 cuadros/s en dl/ref_0-30.mp4 (c4/): la tabla del desglose iba ~2 s tarde.
B0, B1 = 2.6, 25.0
tSube, tLleno = 3.9, 4.9              # P4: brotan árboles y aparece la necrópolis translúcida; 4,9 mundo lleno
tRayo, tTarj, tEst = 5.25, 6.2, 9.4   # P6 rayo, P7 tarjeta (2D), P8 estallido verde en la base
tVuelta, tMapa = 10.2, 10.9           # P9 vuelve al mapa (la necrópolis se encoge)
tSylv, tSale = 20.2, 24.5             # P12 Naxx mini se va, P13 salida

c = [dict(tipo="mapa", textura=NORTE, segs=64, relieve=0, falda=False, gris=.22)]

# --- P4-P9: el MISMO mapa sube en diorama (en el suelo se sigue leyendo «Isla de Fenris»)
REL = [[tSube, 0], [tSube + .3, .3], [tSube + .7, .75], [tLleno, 1], [tVuelta, 1], [tMapa, 0]]
# relieve 2 (hacer_alt2.py): solo Tirisfal sube; lo verde = meseta baja, la orilla = acantilado, montes suaves; el lago y lo de
# fuera se quedan planos con sus letras. El letrero se desvanece mientras sube (op del diorama sin letrero 0 → 1).
c.append(dict(tipo="diorama", caja=CAJA, textura=NORTE_SIN, altura=f"{R}/atlas/diorama/lord_alt2.png",
              pintura=f"{R}/atlas/diorama/lord_pin.png", alto=4.5, zocalo=0, estratos=1.3, roca="#5a3c22", suavizar=1.0, paredK=1,
              relieve=REL, pinturaK=[[tSube, 0], [tLleno, .3], [tVuelta, .3], [tMapa - .1, 0]],
              op=[[tSube - .05, 0], [tSube + .5, 1], [tMapa + .05, 1], [tMapa + .1, 0]]))
c.append(polvo(tSube + .1, 1.0, area=caja(.33, .28, .56, .48), n=60, trozos=0, tam=1.6, vel=1.3, sube=1.4,
               color="#9aa38a", op=.45, semilla=7))
# pinos y arbustos DEL JUEGO (Claros de Tirisfal) que brotan con el relieve: bosques densos y oscuros como en P5
HUECOS = [caja(CIU[0] - .036, CIU[1] - .07, CIU[0] + .036, CIU[1] + .07), caja(.415, .18, .50, .30)]    # el rellano de la ciudad y el lago de Brill
FUERA = [[tVuelta + .05, 1], [tMapa - .2, 0]]
# P4: miles de arbolitos de copa redonda (los de Tirisfal) que brotan como puntos y crecen; pinos oscuros salpicados
c.append(dict(tipo="arboles", poligono=POL_TIR, huecos=HUECOS, n=2600, modelos=COPAS, alto=.75, semilla=11,
              crecer=[3.7, tLleno], op=[[3.65, 0], [3.8, 1], *FUERA]))
c.append(dict(tipo="arboles", poligono=POL_TIR, huecos=HUECOS, n=500, modelos=PINOS, alto=1.0, semilla=13,
              crecer=[tSube + .1, tLleno], op=[[tSube, 0], [tSube + .15, 1], *FUERA]))
c.append(dict(tipo="arboles", poligono=POL_TIR, huecos=HUECOS, n=350, modelos=ARBUSTOS, alto=.4, semilla=12,
              crecer=[tSube + .2, tLleno + .2], op=[[tSube + .1, 0], [tSube + .3, 1], *FUERA]))
# la ciudad de Lordaeron (WMO real, solo su superficie) sube de su meseta
c.append(dict(tipo="modelo", gltf=CIUDAD, u=CIU[0], v=CIU[1], ancho=8.6, sinSotano=-30, nivel=-10, estiraY=2.0, giro=0, t0=tSube + .15, t1=tVuelta + .3,
              entra="sube", mancha=False, op=[[tSube + .2, 1], [tVuelta, 1], [tVuelta + .3, 0]], ancla="ciudad"))
# la necrópolis: aparece translúcida y se solidifica; flota; al volver al mapa se encoge a MINI y sigue sobre Entrañas
c.append(dict(tipo="modelo", gltf=NECRO, u=NAXX_UV[0], v=NAXX_UV[1], alto=5.4, giro=-20, t0=tSube, t1=tSylv + .4,
              vuela=[.18, 1.1], dy=[[tSube, 5.0], [tLleno, 3.4], [tVuelta, 3.4], [tMapa, 3.6]],
              zoom=[[tVuelta, 1], [tMapa, .95]], op=[[tSube, 0], [tSube + .4, .35], [tLleno, 1], [tSylv, 1], [tSylv + .3, 0]],
              mancha=1.2, ancla="naxx", estrella="«a flying fortress of the dead» → la necrópolis aparece translúcida y se "
                                                  "solidifica sobre las ruinas"))
# --- cielo nublado gris-verde y bruma ligera mientras dura el 3D (P5: el suelo se ve claro, la bruma solo al fondo)
c.append(dict(tipo="ambiente", cielo=dict(arriba="#1f2724", abajo="#5d6a5e",
                                           op=[[4.5, 0], [tLleno, 1], [tVuelta, 1], [tMapa - .25, 0]]),
              niebla=dict(color="#5f6b60", densidad=[[4.45, 0], [tLleno, .016], [tVuelta, .016], [tMapa, 0]])))
c.append(dict(tipo="niebla", poligono=caja(.30, .14, .60, .30), n=14, tam=9, alto=4.5, color="#a9b8a6", deriva=[.002, .0006],
              op=[[tSube + .4, 0], [tLleno, .25], [tVuelta, .25], [tMapa - .3, 0]], semilla=5))
# --- P6: el rayo verde de la necrópolis a la ciudad; motas verdes que caen; P8 el estallido
c.append(dict(tipo="mirada", de=[NAXX_UV[0], NAXX_UV[1] + .002], a=[CIU[0], CIU[1]], dyDe=3.5, dyA=.8, t0=tRayo,
              dur=.35, t1=tVuelta - .2, color="#8dff6a", ancho=.34, chispa=["rgba(170,255,140,1)", "rgba(90,255,60,0)"], chispaTam=.9,
              nucleo="#f0ffe0", particulas=dict(n=220, radio=2.6, vel=.8, tam=1.5), anillos=3, semilla=19,
              estrella="«a beam of sickly light» → el rayo verde baja de la necrópolis a la ciudad"))
# 4.ª ronda (enriquecer): la panza de la necrópolis brilla verde y tiñe la ciudad; ceniza que flota sobre Tirisfal
c.append(dict(tipo="luz", u=NAXX_UV[0], v=NAXX_UV[1], dy=[[tSube, 4.4], [tLleno, 2.9], [tVuelta, 2.9]], color="#6dff3a", dist=6, decae=1.6,
              intensidad=[[tSube + .3, 0], [tLleno, 25], [tRayo, 30], [tRayo + .3, 55], [tVuelta, 55], [tVuelta + .3, 0]],
              halo="rgba(190,255,150,.95)", halo2="rgba(70,255,40,0)", haloTam=4.6, haloMax=120))
c.append(dict(tipo="luz", u=CIU[0], v=CIU[1], dy=1.6, color="#8dff6a", dist=4.5, decae=1.8,
              intensidad=[[tRayo, 0], [tRayo + .3, 16], [tEst, 16], [tEst + .2, 60], [tEst + 1.0, 20], [tVuelta, 20], [tVuelta + .3, 0]]))
c.append(dict(tipo="nieve", poligono=caja(.33, .17, .56, .30), n=650, tam=.24, alto=8, vel=.22, deriva=.35, color="#d6dcc4",
              t0=tSube + .4, t1=tVuelta, semilla=44))
c.append(dict(tipo="nieve", poligono=disco(*CIU, 3.5), n=220, tam=.42, alto=6, vel=1.2, deriva=.3, color="#9dff7a",
              t0=tRayo + .2, t1=tVuelta, semilla=21))
c.append(dict(tipo="niebla", poligono=caja(CIU[0] - .045, CIU[1] - .03, CIU[0] + .045, CIU[1] + .03), n=10, tam=3.2, alto=2.6,
              color="#9fe08a", deriva=[.0015, .0004], op=[[tRayo + .5, 0], [tTarj, .35], [tEst, .35], [tEst + .5, .8],
              [tVuelta, .6], [tMapa, 0]], semilla=8))                      # humo verde que levanta el rayo en la base
c.append(dict(tipo="nova", u=CIU[0], v=CIU[1], radio=5.0, t0=tEst, t1=tEst + .9, cada=.45, color="#7dff4a", dy=1.3))
c.append(polvo(tEst, 1.0, u=CIU[0], v=CIU[1], radio=.03, n=70, trozos=0, tam=2.6, vel=2.0, sube=2.2, vida=1.0,
               color="#86d66a", op=.8, semilla=31))

# ------------------------------------------------------------------------------------------------ cámara
# P3: mapa inclinado (~42°) con Tirisfal entera y el mar delante · P4: baja hasta casi rasante (12°) mirando al N, a la
# altura de la meseta · P5-P8: empuje lentísimo · P9: sube a ~55° sobre Entrañas · P10-P12 deriva · P13 sale borrosa.
# (Estudio: se calca la referencia aunque `chequeo.py` pida incl ≥ 25 sin inmersión.)
cam = [dict(t=B0, u=.45, v=.36, dist=80, incl=50, giro=-3),                      # llega del zoom con desenfoque (P2)
       dict(t=3.0, u=.44, v=.38, dist=50, incl=44, giro=-2),
       dict(t=tSube, u=.433, v=.40, dist=45, incl=40, giro=0),                   # P3: deriva lenta sobre Tirisfal
       dict(t=4.15, u=.428, v=.405, y=.5, dist=42, incl=34, giro=0),              # P4: brotan los árboles; empieza a bajar
       dict(t=4.4, u=CIU[0], v=CIU[1] - .012, y=1.4, dist=39, incl=27, giro=1),
       dict(t=4.65, u=CIU[0], v=CIU[1] - .006, y=2.6, dist=33, incl=15, giro=1),
       dict(t=tLleno, u=CIU[0], v=CIU[1], y=3.8, dist=28, incl=6, giro=2),            # P5: el lago delante, la ciudad al filo
       dict(t=5.3, u=CIU[0], v=CIU[1], y=5.0, dist=26, incl=-2, giro=2),       # cámara a la altura de la meseta mirando ARRIBA (ref.)               # P6: casi a ras, la ciudad grande
       dict(t=tEst, u=CIU[0], v=CIU[1], y=5.4, dist=25, incl=-4, giro=3),              # P6-P8: empuje lento
       dict(t=tVuelta, u=CIU[0], v=CIU[1], y=2.6, dist=31, incl=20, giro=3),
       dict(t=tMapa, u=CIU[0] + .004, v=CIU[1] - .006, dist=38, incl=50, giro=2),                   # P9: sube y deshace el giro
       dict(t=17.0, u=CIU[0] + .006, v=CIU[1] - .004, dist=36.5, incl=51, giro=0),                  # P10-P11: deriva
       dict(t=tSale, u=CIU[0] + .01, v=CIU[1] - .004, dist=35.5, incl=52, giro=-2),                # P12
       dict(t=B1, u=.50, v=.36, dist=44, incl=60, giro=-5)]                       # P13: sale con desenfoque
toma("B", B0, B1, c, cam, sol=[-50, 45, -40], fondo="#77735a",   # lo que se ve más allá del mapa al N: papel, no negro
    
     desenfoque=[[B0, 16], [3.0, 6], [tSube, 6], [4.4, 9], [tLleno, 11], [tVuelta, 11], [tMapa, 7], [tSale, 7], [B1, 16]],
     focoRango=.14, estrella=["«a flying fortress of the dead» → la necrópolis aparece translúcida y se solidifica sobre las ruinas",
                             "«a beam of sickly light» → el rayo verde baja de la necrópolis a la ciudad"],
     anclas=dict(undercity=[*UC, .3], letrero_uc=[NAXX_UV[0], NAXX_UV[1] - .004, .2], naxx_mapa=[*NAXX_UV, 3.6]))

# ================================================================================================== A (0 → 2,7) = P1-P2
# P1: el mapa del mundo clásico como pergamino sobre la mesa de madera, velas arriba a los lados, cartas y libro en los bordes,
# luz de vela y viñeta; la cámara a ~35° avanza lento. P2 (1,5-2,7): zoom rápido al norte de los Reinos del Este con
# desenfoque fuerte; empalma con B (que arranca en 2,5 también borrosa).
# Papel: el MAPA DEL MUNDO del kit (13-dic) = el mismo de la referencia: mundo de Classic + mapas M de Kalimdor y los Reinos
# del Este pegados encima (videos/_kit_atlas3d/mapas/mundo/armar_mundo.py). Tirisfal ≈ (.70, .258).
WXU = "/videos/_kit_atlas3d/wx/utileria/"
TIR_MUNDO = [.70, .258]
capasA = [dict(tipo="escritorio", semilla=5, vineta=.6, utileria=[
              dict(gltf=WXU + "generalbookstackshort01.glb", respaldo="libro", u=-.075, v=.42, giro=80, alto=5),
              dict(gltf=WXU + "generalbookstacktall01.glb", respaldo="libro", u=1.08, v=.30, giro=200, alto=9),
              dict(gltf=WXU + "bottle01.glb", respaldo="botella", u=1.06, v=.80, alto=12),
              dict(gltf=WXU + "goblet02.glb", respaldo="copa", u=.80, v=1.08, giro=30, alto=6.5),
              dict(tipo="tintero", u=-.05, v=1.06, alto=5)]),
          dict(tipo="mapa", textura="/videos/_kit_atlas3d/mapas/mundo/azeroth_mundo_4k.jpg", segs=160, relieve=0, falda=False,
               gris=.15, tinte="#e0b070", tinteK=.22),          # papel más sepia y menos saturado, como en la ref.
          dict(tipo="vela", gltf=WXU + "generalcandelabra01.glb", u=-.04, v=-.07, alto=14, intensidad=240),
          dict(tipo="vela", u=1.03, v=-.08, escala=2.6, intensidad=200),
          dict(tipo="vela", u=-.02, v=1.07, escala=1.6, intensidad=90)]
camA = [dict(t=0.0, u=.50, v=.55, dist=93, incl=36, giro=0),
        dict(t=1.25, u=.50, v=.53, dist=87, incl=38, giro=0),
        dict(t=1.9, u=.60, v=.44, dist=40, incl=44, giro=-1),          # P2: entre la Vorágine y los Reinos del Este (ref. 2,0)
        dict(t=2.8, u=TIR_MUNDO[0], v=TIR_MUNDO[1], dist=14, incl=50, giro=-3)]
toma("A", 0.0, 2.8, capasA, camA, fondo="#120d08", sol=[-60, 90, 40], noche=[[0, .25], [1.25, .25], [2.4, .05]],
     desenfoque=[[0, 3], [1.25, 4], [1.6, 12], [2.2, 16], [2.8, 18]])

# ================================================================================ retratos (P11: fila de 4 renegados)
# Cada renegado de frente (giro -90: el modelo mira a +X y la cámara está al S), cámara casi horizontal a la altura de la
# cara; un cuadro por modelo (render --cuadros .5 1.5 2.5 3.5 → recorte desde arriba en caras/).
RET = ["ren1", "ren2", "ren3", "renf"]
capasR = [dict(tipo="mapa", textura=NORTE, segs=8, relieve=0, falda=False, gris=.9)]
camR = []
for i, r in enumerate(RET):
    u = .30 + i * .12
    capasR.append(dict(tipo="modelo", gltf=f"{R}/atlas/modelos/ren/{r}.glb", u=u, v=.5, alto=1.8, giro=-90,
                       anim="Stand", mancha=False))
    yc = 1.22 if r == "ren1" else 1.47                    # ren1 va encorvado (Stand)
    camR += [dict(t=i, u=u, v=.5, y=yc, dist=1.0, incl=4, giro=0), dict(t=i + .99, u=u, v=.5, y=yc, dist=1.0, incl=4, giro=0)]
toma("retratos", 0, 4, capasR, camR, fondo="#1d2320", sol=[-30, 40, 60], desenfoque=0)
