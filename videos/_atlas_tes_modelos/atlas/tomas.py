# -*- coding: utf-8 -*-
"""DEMO _atlas_tes_modelos (13-dic-2026): primera prueba del Kit Atlas con MODELOS 3D REALES de Skyrim SE (estilo_atlas3d §8.17)
a la calidad del piso nuevo (§8.16, receta de _ref_forsaken). ~30 s, sin voz. NO se publica.
  python videos/_atlas_tes_modelos/atlas/tomas.py      → atlas/tomas/A.json, B.json, retratos.json
Toma A (0 → 2,8): mesa con utilería DE SKYRIM (libros, jarra, copa, velas de cuerno) y el mapa de papel; zoom con desenfoque.
Toma B (2,6 → 30): el pergamino → la comarca de Carrera Blanca BROTA con el relieve REAL del juego (celdas LAND del .esm) →
la ciudad ENTERA en su roca (461 piezas del WhiterunWorld en su sitio real) → ★ «Yol Toor Shul»: un dragón llega del oeste y
escupe fuego sobre el llano (rayo de fuego + chispas + anillos + humo + luz naranja en el pasto) → se va sobre Dragonsreach →
vuelve al mapa con la ciudad en mini sobre el medallón.
Modelos: nucleo/atlas3d/bethesda (bsa.py · esm.py · terreno.py · ciudad.py · modelo.py) → videos/_kit_atlas3d/modelos_tes/.
"""
import json
import math
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
R = "/videos/_atlas_tes_modelos"
MT = "/videos/_kit_atlas3d/modelos_tes/"
W_, H_ = 1920, 1080
D = 75.0                                              # skyrim_8k = 8192×6144
GIRO_MAX = 35.0


def _local(lst, g0):
    return [[round(a - g0, 3), b] for a, b in lst]


def toma(nombre, g0, g1, capas, camara, **EX):
    """como _ref_forsaken: escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = json.loads(json.dumps(c))
        for k in ("t0", "t1", "t", "abre", "parte"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "zoom", "oscuro",
                  "pinturaK", "brilloK", "focoK", "sat", "quema", "k", "y", "marcha", "int", "papel", "vineta"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = _local(c[k], g0)
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        if c.get("camina"):
            c["camina"] = [[round(a - g0, 3), u, v] for a, u, v in c["camina"]]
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


def disco(u, v, r, n=24):
    return [[round(u + r * math.cos(a) / 100, 5), round(v + r * math.sin(a) / D, 5)]
            for a in [i * 2 * math.pi / n for i in range(n)]]


# ------------------------------------------------------------------------------------------------ material
PAPEL = "/videos/_atlas_tamriel/mapas/skyrim_8k.jpg"      # mapa de papel ORIGINAL del juego (UESP, caja de coleccionista)
TER = json.load(open(os.path.join(AQUI, "diorama", "carrera.json"), encoding="utf-8"))
POL = json.load(open(os.path.join(AQUI, "diorama", "carrera_pol.json"), encoding="utf-8"))
C = TER["uv"]                                         # centro de la ciudad (27297, -3488 del juego)
K, EX = TER["escala"], TER["estiraY"]
CX, CY = TER["centro"]


def uv(x, y):
    """coordenadas del juego → u, v con la MISMA escala de la ciudad y del terreno (terreno.py)."""
    return [round(C[0] + (x - CX) * K / 100, 5), round(C[1] - (y - CY) * K / D, 5)]


def alto_juego(z):
    """altura del motor de un punto del juego a z (en la meseta llena)."""
    return round(TER["zocalo"] + K * EX * (z - TER["hmin"]), 3)


DR = uv(28313, 1734)                                  # Dragonsreach (REFR wrcastlemainbuilding01)
PUERTA = uv(19520, -7552)                             # puerta principal (wrwallmaingate01)
FUEGO = uv(16600, -6300)                              # el llano al oeste de la muralla, donde cae el fuego
HOVER = uv(13900, -2500)                              # donde se detiene el dragón (al NO del fuego, mirándolo)
Y_DR = alto_juego(-1191)
ciudad = dict(u=C[0], v=C[1], escala=K, estiraY=EX, nivel=TER["nivel_centro"], giro=0, mancha=False)
MATORRAL = [MT + n + ".glb" for n in ("matorral", "arbusto_amarillo", "arbusto_tundra", "arbusto_seco")]
PINOS = [MT + "pino05.glb", MT + "pino03.glb"]
ROCAS = [MT + "roca_l01.glb", MT + "roca_l03.glb", MT + "rocas_l01.glb"]


def rocas_reales():
    """las rocas grandes del juego en su sitio REAL (refs de Tamriel dentro de la comarca, fuera de la muralla)."""
    d = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(AQUI))), "videos", "_kit_atlas3d",
                                    "bethesda_crudo", "tes", "whiterun_tamriel.json"), encoding="utf-8"))
    pts = []
    for nif, x, y, z, rx, ry, rz, esc in d["refs"]:
        if any(s in nif for s in ("rockl0", "rockpilel")) and math.hypot(x - CX, y - CY) < 12500 \
                and not (18800 <= x <= 36000 and -11900 <= y <= 5000):
            pts.append([*uv(x, y), round(.16 * esc, 3), round(-math.degrees(rz), 1)])
    return pts


# ------------------------------------------------------------------------------------------------ tiempos
B0, B1 = 2.6, 30.0
tSube, tLleno = 4.4, 5.6
tDrag, tHover, tFuego, tGolpe, tFin = 7.6, 10.0, 10.25, 10.7, 13.0
tVuela = 13.2
tVuelta, tMapa = 19.6, 20.7
tSale = 29.0

c = [dict(tipo="mapa", textura=PAPEL, segs=64, relieve=0, falda=False, gris=.12, orla=.35)]
# --- la comarca BROTA con su relieve real (meseta con acantilado de roca; fuera, el pergamino plano con sus letras)
REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .78], [tLleno, 1], [tVuelta, 1], [tMapa, 0]]
c.append(dict(tipo="diorama", caja=TER["caja"], textura=PAPEL, altura=f"{R}/atlas/diorama/carrera_alt.png",
              pintura=f"{R}/atlas/diorama/carrera_pin.png", aguaMapa=f"{R}/atlas/diorama/carrera_agua.png", poligono=POL,
              alto=TER["alto"], zocalo=TER["zocalo"], exagera=1.0, suavizar=.8, borde=1.6, segs=560, estratos=1.2,
              roca="#6c675f", paredK=1, relieve=REL,
              pinturaK=[[tSube, 0], [tLleno, .62], [tVuelta, .62], [tMapa - .1, 0]],
              op=[[tSube - .05, 0], [tSube + .4, 1], [tMapa + .05, 1], [tMapa + .1, 0]]))
c.append(polvo(tSube + .1, 1.1, area=[C[0] - .03, C[1] - .035, C[0] + .03, C[1] + .035], areaPol=POL, n=70, trozos=10,
               tam=1.2, vel=1.0, sube=1.2, color="#b9ad8c", op=.45, semilla=7))
# --- vegetación DEL JUEGO: matorral de tundra denso + pinos salpicados (brotan), rocas grandes en su sitio real
HUECOS = [disco(C[0], C[1] - .002, 1.95)]
FUERA = [[tVuelta + .05, 1], [tMapa - .2, 0]]
c.append(dict(tipo="arboles", poligono=POL, huecos=HUECOS, n=2800, modelos=MATORRAL, alto=.11, semilla=11,
              crecer=[tSube + .1, tLleno], op=[[tSube, 0], [tSube + .15, 1], *FUERA]))
c.append(dict(tipo="arboles", poligono=POL, huecos=HUECOS, n=380, modelos=PINOS, alto=.42, semilla=13,
              crecer=[tSube + .2, tLleno + .2], op=[[tSube + .1, 0], [tSube + .3, 1], *FUERA]))
c.append(dict(tipo="arboles", puntos=rocas_reales(), modelos=ROCAS, alto=.16, semilla=12,
              crecer=[tSube + .15, tLleno], op=[[tSube, 0], [tSube + .2, 1], *FUERA]))
# --- Carrera Blanca ENTERA (WhiterunWorld) + granjas y establos de fuera de la muralla (Tamriel), en su sitio real
ZM = [[tVuelta, 1], [tMapa, .55]]
c.append(dict(tipo="modelo", gltf=MT + "whiterun_ciudad.glb", **ciudad, t0=tSube + .2, t1=tSale, entra="sube",
              zoom=ZM, op=[[tSube + .2, 1], [tSale - .4, 1], [tSale, 0]], ancla="ciudad"))
c.append(dict(tipo="modelo", gltf=MT + "whiterun_afueras.glb", **ciudad, t0=tSube + .35, t1=tVuelta + .4, entra="sube",
              op=[[tSube + .35, 1], [tVuelta, 1], [tVuelta + .35, 0]]))
# --- el dragón: entra del oeste, se detiene sobre el llano mirando al fuego, escupe, y se va sobre Dragonsreach al NE
VUELO_IN = [[tDrag, HOVER[0] - .055, HOVER[1] - .03], [tDrag + 1.2, HOVER[0] - .025, HOVER[1] - .016],
            [tHover, HOVER[0], HOVER[1]], [tHover + .2, HOVER[0] + .0008, HOVER[1] + .0010]]
# dragon_aleteo.glb (13-dic, pedido del usuario): aletea con su esqueleto real (bethesda/aleteo_dragon.py, 1,2 s por aletazo,
# el cuerpo ya sube y baja dentro del clip) → `vuela` solo deriva lento; al irse aletea más rápido (vel 1,35)
c.append(dict(tipo="modelo", gltf=MT + "dragon_aleteo.glb", u=HOVER[0], v=HOVER[1], alto=.85, camina=VUELO_IN, frente=180,
              dy=[[tDrag, 3.2], [tHover, 2.0]], vuela=[.025, 1.3], vel=1, t0=tDrag, t1=tVuela, mancha=.9,
              op=[[tDrag, 0], [tDrag + .4, 1]], ancla="dragon",
              estrella="«Yol Toor Shul» → el dragón se detiene sobre el llano y escupe fuego"))
VUELO_OUT = [[tVuela, HOVER[0] + .0008, HOVER[1] + .001], [tVuela + 1.0, HOVER[0] + .02, HOVER[1] - .004],
             [tVuela + 2.4, DR[0], DR[1] - .004], [tVuela + 4.2, DR[0] + .05, DR[1] - .05]]
c.append(dict(tipo="modelo", gltf=MT + "dragon_aleteo.glb", u=HOVER[0], v=HOVER[1], alto=.85, camina=VUELO_OUT, frente=180,
              dy=[[tVuela, 2.0], [tVuela + 2.4, Y_DR + 1.0], [tVuela + 4.2, 3.4]], vuela=[.02, 1.3], vel=1.35, t0=tVuela,
              t1=tVuela + 4.3, mancha=.9, op=[[tVuela + 3.6, 1], [tVuela + 4.2, 0]]))
# --- ★ el fuego en CAPAS: rayo con núcleo + chispas que caen girando + anillos; humo; nova y polvo; luz naranja en el pasto
c.append(dict(tipo="mirada", de=[HOVER[0] + .0035, HOVER[1] + .0010], a=FUEGO, dyDe=1.95, dyA=.5, t0=tFuego, dur=.4,
              t1=tFin, color="#ff7a1e", ancho=.08, chispa=["rgba(255,220,140,1)", "rgba(255,90,10,0)"], chispaTam=.35,
              nucleo="#fff0c0", particulas=dict(n=260, radio=.9, vel=1.1, tam=1.0), anillos=3, semilla=19,
              estrella="«Yol Toor Shul» → el aliento de fuego cae sobre el llano"))
c.append(dict(tipo="luz", u=FUEGO[0], v=FUEGO[1], dy=.8, color="#ff8a2a", dist=5, decae=1.6,
              intensidad=[[tFuego, 0], [tGolpe, 40], [tFin, 32], [tFin + 1.5, 6], [tVuelta, 0]],
              halo="rgba(255,200,120,.9)", halo2="rgba(255,90,10,0)", haloTam=2.6, haloMax=90))
c.append(dict(tipo="nova", u=FUEGO[0], v=FUEGO[1], radio=1.6, t0=tGolpe, t1=tGolpe + 1.1, cada=.4, color="#ffa040", dy=.55))
c.append(polvo(tGolpe, 1.2, u=FUEGO[0], v=FUEGO[1], radio=.012, n=80, trozos=0, tam=1.4, vel=1.6, sube=1.8, vida=1.1,
               color="#5b4a3a", op=.7, semilla=31, dy=.45))
c.append(dict(tipo="niebla", poligono=disco(FUEGO[0], FUEGO[1], .9, 12), n=10, tam=2.0, alto=1.6, color="#3e3631",
              deriva=[.0012, -.0005], op=[[tGolpe, 0], [tGolpe + .8, .7], [tVuelta - 1, .55], [tMapa, 0]], semilla=8))
c.append(dict(tipo="nieve", poligono=disco(FUEGO[0], FUEGO[1], 1.4), n=260, tam=.2, alto=3, vel=.6, deriva=.5,
              color="#ffb35a", t0=tGolpe, t1=tVuelta, semilla=21))              # brasas que suben y caen
# --- atmósfera: cielo gris de tundra, niebla del valle y nieve fina
c.append(dict(tipo="ambiente", cielo=dict(arriba="#4e5b69", abajo="#b8bfc2",
                                           op=[[tSube + .2, 0], [tLleno, 1], [tVuelta, 1], [tMapa - .25, 0]]),
              niebla=dict(color="#a9b0b3", densidad=[[tSube + .1, 0], [tLleno, .02], [tVuelta, .02], [tMapa, 0]])))
c.append(dict(tipo="niebla", poligono=caja(C[0] - .03, C[1] - .045, C[0] + .03, C[1] - .02), n=12, tam=5, alto=3.6,
              color="#d5d9da", deriva=[.0015, .0004], op=[[tSube + .4, 0], [tLleno, .22], [tVuelta, .22], [tMapa - .3, 0]],
              semilla=5))
c.append(dict(tipo="nieve", poligono=disco(C[0], C[1], 3.6), n=900, tam=.07, alto=7, vel=.5, deriva=.35, color="#f2f5f7",
              t0=tSube + .4, t1=tVuelta, semilla=44))
c.append(dict(tipo="luz", u=DR[0], v=DR[1], dy=1.2, color="#ffd29a", dist=3.5, decae=1.8,
              intensidad=[[tLleno, 0], [tLleno + .6, 3], [tVuelta, 3], [tVuelta + .3, 0]]))

# ------------------------------------------------------------------------------------------------ cámara
# llega del zoom (borrosa) · baja sobre la comarca mientras brota · a ras del llano mirando ARRIBA a Dragonsreach (ref. P5-P6)
# · gira al oeste para el dragón y el fuego · sigue al dragón sobre la ciudad · órbita lenta · sube al mapa · deriva · sale.
MID = [round((C[0] + FUEGO[0]) / 2, 5), round((C[1] + FUEGO[1]) / 2, 5)]
cam = [dict(t=B0, u=C[0], v=C[1] + .01, dist=70, incl=54, giro=-3),
       dict(t=3.3, u=C[0], v=C[1] + .006, dist=48, incl=48, giro=-2),
       dict(t=tSube, u=C[0], v=C[1], dist=30, incl=42, giro=0),
       dict(t=4.85, u=C[0], v=C[1] - .002, y=.9, dist=16, incl=28, giro=2),
       dict(t=tLleno, u=C[0], v=C[1] - .006, y=1.3, dist=9.5, incl=11, giro=3),
       dict(t=6.3, u=DR[0], v=DR[1] + .004, y=Y_DR + .4, dist=7.5, incl=-3, giro=4),
       dict(t=tDrag, u=DR[0], v=DR[1] + .006, y=Y_DR + .4, dist=7.2, incl=-2, giro=5),
       dict(t=tHover, u=MID[0], v=MID[1], y=1.5, dist=8.0, incl=8, giro=-12),
       dict(t=tFin, u=MID[0] - .002, v=MID[1], y=1.4, dist=7.5, incl=7, giro=-16),
       dict(t=tVuela + 1.4, u=C[0], v=C[1] - .004, y=1.8, dist=8.0, incl=10, giro=-4),
       dict(t=tVuela + 3.4, u=DR[0], v=DR[1] + .004, y=Y_DR + .3, dist=7.0, incl=14, giro=10),
       dict(t=tVuelta - .2, u=DR[0], v=DR[1] + .006, y=Y_DR, dist=7.0, incl=16, giro=22),
       dict(t=tMapa, u=C[0], v=C[1], dist=30, incl=50, giro=8),
       dict(t=25.0, u=C[0] + .002, v=C[1] + .001, dist=28.5, incl=51, giro=2),
       dict(t=tSale, u=C[0] + .004, v=C[1] + .002, dist=27.5, incl=52, giro=-2),
       dict(t=B1, u=C[0] + .01, v=C[1], dist=40, incl=60, giro=-5)]
toma("B", B0, B1, c, cam, sol=[-45, 38, -40], fondo="#2a241c",
     desenfoque=[[B0, 16], [3.3, 6], [tSube, 5], [4.85, 4], [tLleno, 3], [tVuelta, 3], [tMapa, 6], [tSale, 6], [B1, 16]],
     focoRango=.14,
     estrella=["«Yol Toor Shul» → el dragón se detiene sobre el llano y escupe fuego",
               "«Carrera Blanca» → la ciudad del juego entera, en su roca real, brota del pergamino"],
     anclas=dict(dragonsreach=[*DR, Y_DR + 1.6], puerta=[*PUERTA, alto_juego(-3520) + .3], fuego=[*FUEGO, .3],
                 ciudad_mapa=[*C, .4]))

# ================================================================================================== A (0 → 2,8)
# la mesa con utilería DE SKYRIM (no la de WoW): libros, jarra de hidromiel, copa vidriada y velas de cuerno; el pergamino de
# Skyrim encima; picado de 3/4 que avanza y zoom con desenfoque a Carrera Blanca.
capasA = [dict(tipo="escritorio", semilla=9, vineta=.62, utileria=[
              dict(gltf=MT + "libro4.glb", respaldo="libro", u=-.08, v=.36, giro=70, alto=3.2),
              dict(gltf=MT + "libro1.glb", respaldo="libro", u=1.07, v=.26, giro=190, alto=3.0),
              dict(gltf=MT + "jarra.glb", respaldo="botella", u=1.07, v=.78, alto=7),
              dict(gltf=MT + "copa.glb", respaldo="copa", u=.18, v=1.08, giro=30, alto=5.5),
              dict(tipo="tintero", u=-.05, v=1.05, alto=4.5)]),
          dict(tipo="mapa", textura=PAPEL, segs=160, relieve=0, falda=False, gris=.12, tinte="#e0b070", tinteK=.18),
          dict(tipo="vela", gltf=MT + "candelabro.glb", u=-.05, v=-.07, alto=16, intensidad=230),
          dict(tipo="vela", gltf=MT + "vela_cuerno.glb", u=1.04, v=-.06, alto=9, intensidad=190),
          dict(tipo="vela", u=-.02, v=1.07, escala=1.6, intensidad=90)]
camA = [dict(t=0.0, u=.50, v=.56, dist=95, incl=36, giro=0),
        dict(t=1.25, u=.51, v=.54, dist=88, incl=38, giro=0),
        dict(t=1.9, u=.53, v=.53, dist=45, incl=44, giro=-1),
        dict(t=2.8, u=C[0], v=C[1] + .01, dist=16, incl=50, giro=-3)]
toma("A", 0.0, 2.8, capasA, camA, fondo="#120d08", sol=[-60, 90, 40], noche=[[0, .25], [1.25, .25], [2.4, .05]],
     desenfoque=[[0, 3], [1.25, 4], [1.6, 12], [2.2, 16], [2.8, 18]])

# ================================================================================ retratos (medallones): Dragonsreach, dragón
capasR = [dict(tipo="mapa", textura=PAPEL, segs=8, relieve=0, falda=False, gris=.9),
          dict(tipo="modelo", gltf=MT + "dragon.glb", u=.7, v=.5, alto=1.4, giro=200, mancha=False)]
camR = [dict(t=0, u=.3, v=.5, y=1.0, dist=4.6, incl=10, giro=0), dict(t=.99, u=.3, v=.5, y=1.0, dist=4.6, incl=10, giro=0),
        dict(t=1, u=.7, v=.5, y=.75, dist=2.6, incl=12, giro=-20), dict(t=1.99, u=.7, v=.5, y=.75, dist=2.6, incl=12, giro=-20)]
toma("retratos", 0, 2, capasR, camR, fondo="#1d1a16", sol=[-30, 40, 60], desenfoque=0)
