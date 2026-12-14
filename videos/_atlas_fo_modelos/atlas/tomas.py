# -*- coding: utf-8 -*-
"""DEMO _atlas_fo_modelos (13-dic-2026): primera prueba del Kit Atlas con MODELOS 3D REALES de Fallout: New Vegas
(estilo_atlas3d §8.17) a la calidad del piso nuevo (§8.16, receta de _ref_forsaken). ~30 s, sin voz. NO se publica.
  python videos/_atlas_fo_modelos/atlas/tomas.py      → atlas/tomas/A.json, B.json, retratos.json
Toma A (0 → 2,8): mesa con utilería DE NEW VEGAS (fichas del casino, cenicero, chapas, Nuka-Cola Quartz) y el mapa del
Pip-Boy; zoom con desenfoque.
Toma B (2,6 → 30): el mapa de fósforo → el Strip BROTA con el relieve REAL del juego (celdas LAND del WastelandNV) y pasa de
verde Pip-Boy a desierto → el Strip entero en su sitio real (casinos, Lucky 38, monorriel) con gobernadoras, yucas, nopales y
palmeras del juego → ★ la defensa de Mr. House: el Lucky 38 dispara sus láseres al cielo y revienta las ojivas (rayo con
núcleo + chispas + anillos + novas en el cielo + luz roja en la torre + esquirlas que caen) → vuelve al mapa del Pip-Boy.
Modelos: nucleo/atlas3d/bethesda (bsa.py · esm.py · terreno.py · ciudad.py · modelo.py) → videos/_kit_atlas3d/modelos_fo/.
"""
import json
import math
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
R = "/videos/_atlas_fo_modelos"
MF = "/videos/_kit_atlas3d/modelos_fo/"
W_, H_ = 1920, 1080
D = 100.0                                             # mojave_pip = 6144×6144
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
PIP = "/videos/fo_mojave_despues/mapas/mojave_pip.jpg"   # el mapa del Pip-Boy del juego (fósforo verde)
TER = json.load(open(os.path.join(AQUI, "diorama", "vegas.json"), encoding="utf-8"))
POL = json.load(open(os.path.join(AQUI, "diorama", "vegas_pol.json"), encoding="utf-8"))
C = TER["uv"]                                         # el Lucky 38 (-18889, 96472 del WastelandNV)
K, EX = TER["escala"], TER["estiraY"]
CX, CY = TER["centro"]


def uv(x, y):
    """coordenadas del juego → u, v con la MISMA escala de la ciudad y del terreno (terreno.py)."""
    return [round(C[0] + (x - CX) * K / 100, 5), round(C[1] - (y - CY) * K / D, 5)]


def alto_juego(z):
    """altura del motor de un punto del juego a z."""
    return round(TER["zocalo"] + K * EX * (z - TER["hmin"]), 3)


L38 = uv(-18889, 96472)                               # Lucky 38 (REFR lucky38_wl)
TOPS = uv(-22870, 94137)                              # The Tops
GOMORRA = uv(-22500, 99090)                           # Gomorrah
ALTO_L38 = 9772                                       # altura del lucky38_wl.nif sobre su base (bbox del .glb)
Y_TOP = alto_juego(4042 + .7 * ALTO_L38)              # la cabeza de la aguja (medido en el cuadro: el bbox del .glb incluye la antena)
Y_BASE = alto_juego(4042)
ciudad = dict(u=C[0], v=C[1], escala=K, estiraY=EX, nivel=TER["nivel_centro"], giro=0, mancha=False)
MATA = [MF + n + ".glb" for n in ("gobernadora", "gobernadora", "agave", "cactus_barril", "nopal")]
ALTAS = [MF + "yuca.glb", MF + "enebro.glb"]
PALMAS = [MF + "palmera.glb", MF + "palmera_datil.glb"]


def palmas_bulevar():
    """palmeras a los dos lados del bulevar del Strip (entre los casinos), cada ~700 u del juego."""
    pts = []
    for y in range(92300, 101300, 700):
        for x in (-20450, -21150):
            pts.append([*uv(x, y), .5, (y // 7) % 360])
    return pts


def plantas_reales():
    """gobernadoras, yucas y nopales del juego en su sitio REAL (refs del WastelandNV alrededor del Strip)."""
    d = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(AQUI))), "videos", "_kit_atlas3d",
                                    "bethesda_crudo", "fo", "strip_wl.json"), encoding="utf-8"))
    pts = []
    for nif, x, y, z, rx, ry, rz, esc in d["refs"]:
        if any(s in nif for s in ("creosote", "yucca", "pricklypear")) and math.hypot(x - CX, y - CY) < 12000:
            pts.append([*uv(x, y), round(.12 * esc, 3), round(-math.degrees(rz), 1)])
    return pts


# ------------------------------------------------------------------------------------------------ tiempos
B0, B1 = 2.6, 30.0
tSube, tLleno = 4.4, 5.6
tCarga, tLaser, tFin = 8.2, 9.4, 14.2
tVuelta, tMapa = 19.6, 20.7
tSale = 29.0
DISPAROS = [(9.4, -.024, -.010, 10.0), (10.5, .020, -.016, 11.0), (11.5, -.010, .022, 10.5), (12.5, .026, .010, 11.5)]

c = [dict(tipo="mapa", textura=PIP, segs=64, relieve=0, orla=0, falda="#020a04")]
# --- el Strip BROTA con su relieve real; el fósforo del Pip-Boy se vuelve desierto (pinturaK)
REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .78], [tLleno, 1], [tVuelta, 1], [tMapa, 0]]
c.append(dict(tipo="diorama", caja=TER["caja"], textura=PIP, altura=f"{R}/atlas/diorama/vegas_alt.png",
              pintura=f"{R}/atlas/diorama/vegas_pin.png", aguaMapa=f"{R}/atlas/diorama/vegas_agua.png", poligono=POL,
              alto=TER["alto"], zocalo=TER["zocalo"], exagera=1.0, suavizar=.8, borde=1.6, segs=560, estratos=1.2,
              roca="#8a6f55", paredK=1, relieve=REL,
              pinturaK=[[tSube + .3, 0], [tLleno + .5, .75], [tVuelta, .75], [tMapa - .1, 0]],
              op=[[tSube - .05, 0], [tSube + .4, 1], [tMapa + .05, 1], [tMapa + .1, 0]]))
c.append(polvo(tSube + .1, 1.1, area=[C[0] - .04, C[1] - .04, C[0] + .04, C[1] + .04], areaPol=POL, n=80, trozos=10,
               tam=1.3, vel=1.0, sube=1.2, color="#c9a477", op=.5, semilla=7))
# --- vegetación DEL JUEGO: matorral de desierto denso + yucas y enebros + las plantas reales + palmeras del bulevar
HUECOS = [caja(L38[0] - .016, L38[1] - .016, L38[0] + .012, L38[1] + .016)]
FUERA = [[tVuelta + .05, 1], [tMapa - .2, 0]]
c.append(dict(tipo="arboles", poligono=POL, huecos=HUECOS, n=2400, modelos=MATA, alto=.07, semilla=11,
              crecer=[tSube + .1, tLleno], op=[[tSube, 0], [tSube + .15, 1], *FUERA]))
c.append(dict(tipo="arboles", poligono=POL, huecos=HUECOS, n=260, modelos=ALTAS, alto=.2, semilla=13,
              crecer=[tSube + .2, tLleno + .2], op=[[tSube + .1, 0], [tSube + .3, 1], *FUERA]))
c.append(dict(tipo="arboles", puntos=plantas_reales(), modelos=[MF + "gobernadora.glb", MF + "yuca.glb", MF + "nopal.glb"],
              alto=.12, semilla=12, crecer=[tSube + .15, tLleno], op=[[tSube, 0], [tSube + .2, 1], *FUERA]))
c.append(dict(tipo="arboles", puntos=palmas_bulevar(), modelos=PALMAS, alto=.5, semilla=17,
              crecer=[tSube + .3, tLleno + .3], op=[[tSube + .2, 0], [tSube + .4, 1], *FUERA]))
# --- el Strip ENTERO (WastelandNV): casinos, Lucky 38, monorriel y caminos, en su sitio real
ZM = [[tVuelta, 1], [tMapa, .55]]
c.append(dict(tipo="modelo", gltf=MF + "vegas_ciudad.glb", **ciudad, t0=tSube + .2, t1=tMapa + .1, entra="sube",
              op=[[tSube + .2, 1], [tVuelta + .3, 1], [tMapa - .1, 0]], ancla="strip"))
# --- ★ la defensa de Mr. House en CAPAS: la torre se carga (luz roja + nova en la aguja) → láseres al cielo con núcleo,
# chispas y anillos → cada ojiva revienta (nova + polvo de humo) → esquirlas que caen; luz roja barre el Strip.
c.append(dict(tipo="luz", u=L38[0], v=L38[1], dy=Y_TOP, color="#ff2a3a", dist=8, decae=1.4,
              intensidad=[[tCarga, 0], [tLaser, 50], [tFin, 40], [tFin + 1.2, 6], [tVuelta, 0]],
              halo="rgba(255,150,160,.9)", halo2="rgba(255,20,40,0)", haloTam=.7, haloMax=40))
c.append(dict(tipo="nova", u=L38[0], v=L38[1], radio=.35, t0=tCarga, t1=tFin, cada=.55, color="#ff3d4d", dy=Y_TOP))
for i, (t, du, dv, alt) in enumerate(DISPAROS):
    A_ = [round(L38[0] + du, 5), round(L38[1] + dv, 5)]
    c.append(dict(tipo="mirada", de=L38, a=A_, dyDe=Y_TOP, dyA=alt, t0=t, dur=.25, t1=t + .9, color="#ff2a3a", ancho=.09,
                  chispa=["rgba(255,210,210,1)", "rgba(255,30,50,0)"], chispaTam=.7, nucleo="#fff4f4",
                  particulas=dict(n=120, radio=.5, vel=1.2, tam=.8), anillos=2, semilla=40 + i,
                  **({"estrella": "Lucky 38 → los láseres de Mr. House revientan las ojivas en el cielo"} if i == 0 else {})))
    c.append(dict(tipo="nova", u=A_[0], v=A_[1], radio=2.6, t0=t + .25, t1=t + 1.3, cada=.5, color="#ffd27a", dy=alt))
    c.append(polvo(t + .3, 1.6, u=A_[0], v=A_[1], radio=.01, n=60, trozos=0, tam=1.6, vel=1.3, sube=-.4, vida=1.6,
                   color="#5a4a44", op=.65, semilla=60 + i, dy=alt))
c.append(dict(tipo="nieve", poligono=disco(L38[0], L38[1], 2.6), n=320, tam=.12, alto=11, vel=1.4, deriva=.4,
              color="#ffb070", t0=tLaser + .4, t1=tVuelta, semilla=21))        # esquirlas encendidas que caen
# --- atmósfera: anochecer del Mojave, calima de polvo, neones del Strip
c.append(dict(tipo="ambiente", cielo=dict(arriba="#1d1838", abajo="#d98a55",
                                           op=[[tSube + .2, 0], [tLleno, 1], [tVuelta, 1], [tMapa - .25, 0]]),
              niebla=dict(color="#c79a72", densidad=[[tSube + .1, 0], [tLleno, .004], [tVuelta, .004], [tMapa, 0]])))
c.append(dict(tipo="niebla", poligono=caja(C[0] - .045, C[1] - .04, C[0] + .045, C[1] + .04), n=12, tam=5, alto=2.4,
              color="#d9b48a", deriva=[.0015, .0004], op=[[tSube + .4, 0], [tLleno, .07], [tVuelta, .07], [tMapa - .3, 0]],
              semilla=5))
c.append(dict(tipo="nieve", poligono=disco(C[0], C[1], 4.0), n=700, tam=.09, alto=5, vel=.15, deriva=.6, color="#e8cfa6",
              t0=tSube + .4, t1=tVuelta, semilla=44))                          # polvo suspendido
for (uu, vv), col in ((TOPS, "#ff4fd0"), (GOMORRA, "#ffb02a"), (L38, "#5fe0ff")):
    c.append(dict(tipo="luz", u=uu, v=vv, dy=Y_BASE + .6, color=col, dist=3, decae=1.8,
                  intensidad=[[tLleno, 0], [tLleno + .6, 9], [tVuelta, 9], [tVuelta + .3, 0]]))

# ------------------------------------------------------------------------------------------------ cámara
# llega del zoom (borrosa) · baja sobre el Strip mientras brota · a ras del bulevar mirando ARRIBA a la aguja del Lucky 38
# · sube con los láseres al cielo · órbita lenta sobre el Strip con las esquirlas · sube al mapa · deriva · sale.
BUL = uv(-20800, 95000)
cam = [dict(t=B0, u=C[0], v=C[1] + .01, dist=70, incl=54, giro=-3),
       dict(t=3.3, u=C[0], v=C[1] + .006, dist=48, incl=48, giro=-2),
       dict(t=tSube, u=C[0], v=C[1], dist=30, incl=42, giro=0),
       dict(t=4.85, u=C[0], v=C[1], y=.9, dist=15, incl=28, giro=3),
       dict(t=tLleno, u=BUL[0], v=BUL[1], y=Y_BASE + .5, dist=8.5, incl=10, giro=6),
       dict(t=7.0, u=L38[0], v=L38[1], y=(Y_BASE + Y_TOP) / 2, dist=7.5, incl=-4, giro=10),
       dict(t=tCarga, u=L38[0], v=L38[1], y=Y_TOP - .3, dist=7.5, incl=-6, giro=14),
       dict(t=tLaser + .4, u=L38[0], v=L38[1], y=Y_TOP + 2.0, dist=16, incl=-5, giro=18),
       dict(t=12.0, u=L38[0], v=L38[1], y=Y_TOP + 2.5, dist=17.5, incl=-4, giro=24),
       dict(t=tFin, u=L38[0], v=L38[1], y=Y_TOP, dist=14, incl=5, giro=28),
       dict(t=16.5, u=C[0], v=C[1], y=Y_BASE + 1.0, dist=9, incl=16, giro=20),
       dict(t=tVuelta - .2, u=C[0], v=C[1] + .004, y=Y_BASE + .8, dist=8.5, incl=20, giro=12),
       dict(t=tMapa, u=C[0], v=C[1], dist=30, incl=50, giro=6),
       dict(t=25.0, u=C[0] + .002, v=C[1] + .001, dist=28.5, incl=51, giro=2),
       dict(t=tSale, u=C[0] + .004, v=C[1] + .002, dist=27.5, incl=52, giro=-2),
       dict(t=B1, u=C[0] + .01, v=C[1], dist=40, incl=60, giro=-5)]
toma("B", B0, B1, c, cam, sol=[-70, 14, -30], fondo="#010603",
     desenfoque=[[B0, 16], [3.3, 6], [tSube, 5], [4.85, 4], [tLleno, 3], [tVuelta, 3], [tMapa, 6], [tSale, 6], [B1, 16]],
     focoRango=.14,
     estrella=["Lucky 38 → los láseres de Mr. House revientan las ojivas en el cielo",
               "«El Strip» → los casinos del juego, en su sitio real, brotan del mapa del Pip-Boy"],
     anclas=dict(lucky38=[*L38, Y_TOP + .6], tops=[*TOPS, Y_BASE + 1.2], gomorra=[*GOMORRA, Y_BASE + 1.2],
                 strip_mapa=[*C, .4]))

# ================================================================================================== A (0 → 2,8)
# la mesa con utilería DE NEW VEGAS: fichas del casino, cenicero, chapas y una Nuka-Cola Quartz; el mapa del Pip-Boy encima;
# lámpara cálida en vez de velas; picado de 3/4 que avanza y zoom con desenfoque al Strip.
capasA = [dict(tipo="escritorio", semilla=9, vineta=.62, utileria=[
              dict(gltf=MF + "fichas.glb", respaldo="libro", u=-.08, v=.34, giro=70, alto=3.0),
              dict(gltf=MF + "cenicero.glb", respaldo="copa", u=1.07, v=.24, giro=190, alto=2.2),
              dict(gltf=MF + "nuka_quartz.glb", respaldo="botella", u=1.07, v=.78, alto=7),
              dict(gltf=MF + "chapa.glb", respaldo="copa", u=.18, v=1.08, giro=30, alto=1.2),
              dict(gltf=MF + "chapa.glb", respaldo="copa", u=.24, v=1.05, giro=80, alto=1.2),
              dict(gltf=MF + "ficha.glb", respaldo="copa", u=.85, v=1.07, giro=10, alto=1.0)]),
          dict(tipo="mapa", textura=PIP, segs=160, relieve=0, orla=0, falda="#020a04"),
          dict(tipo="vela", u=-.05, v=-.07, escala=1.4, intensidad=200),
          dict(tipo="vela", u=1.04, v=-.06, escala=1.2, intensidad=150)]
camA = [dict(t=0.0, u=.50, v=.36, dist=95, incl=36, giro=0),
        dict(t=1.25, u=.50, v=.33, dist=88, incl=38, giro=0),
        dict(t=1.9, u=.50, v=.30, dist=45, incl=44, giro=-1),
        dict(t=2.8, u=C[0], v=C[1] + .01, dist=16, incl=50, giro=-3)]
toma("A", 0.0, 2.8, capasA, camA, fondo="#0a0806", sol=[-60, 90, 40], noche=[[0, .25], [1.25, .25], [2.4, .05]],
     desenfoque=[[0, 3], [1.25, 4], [1.6, 12], [2.2, 16], [2.8, 18]])

# ================================================================================ retratos (medallones): Lucky 38, fichas
capasR = [dict(tipo="mapa", textura=PIP, segs=8, relieve=0, orla=0, falda="#020a04", gris=.9),
          dict(tipo="modelo", gltf=MF + "fichas.glb", u=.7, v=.5, alto=.5, giro=200, mancha=False)]
camR = [dict(t=0, u=.3, v=.5, y=1.5, dist=6.2, incl=8, giro=0), dict(t=.99, u=.3, v=.5, y=1.5, dist=6.2, incl=8, giro=0),
        dict(t=1, u=.7, v=.5, y=.6, dist=2.4, incl=10, giro=-20), dict(t=1.99, u=.7, v=.5, y=.6, dist=2.4, incl=10, giro=-20)]
toma("retratos", 0, 2, capasR, camR, fondo="#1d1a16", sol=[-30, 40, 60], desenfoque=0)
