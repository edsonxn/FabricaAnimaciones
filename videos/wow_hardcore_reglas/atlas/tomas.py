# -*- coding: utf-8 -*-
"""Tomas Atlas 3D de wow_hardcore_reglas («15 REGLAS para SOBREVIVIR al Hardcore de WoW Forever», estreno 21-dic 09:00).
  PYTHONUTF8=1 python videos/wow_hardcore_reglas/atlas/tomas.py      → atlas/tomas/<T>.json + _lista.json
Todo en tiempo LOCAL de cada toma (g0 = 0): el hilo director coloca el clip en efectos.py con el ancla de su frase.
Receta mínima §R73 (_ref_forsaken) en cada toma con 3D; leyenda de color FIJA del video (§R60):
  ROJO SANGRE = muerte / zona que mata · AZUL ESPECTRAL = fantasma / lo que ya no vuelve · ÁMBAR = lo que te salva.
"""
import json
import math
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
RAIZ = os.path.dirname(os.path.dirname(V))
W_, H_ = 1920, 1080
sys.path.insert(0, RAIZ)
from nucleo.atlas3d.biblioteca import modelos   # noqa: E402

GIRO_MAX = 35.0
LISTA = {}                      # _lista.json = {toma: [g0, g1]} en segundos GLOBALES del video (repetidos.py, cuota.py)
OFF = {"G": 26.4}               # ancla de «Y el mapa es casi el mismo» (gancho_3 = 26,58 s en timeline.json; 16-dic)


def _local(lst, g0):
    return [[round(a - g0, 3), b] for a, b in lst]


def toma(nombre, g0, g1, capas, camara, **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo (copia de _ref_forsaken)."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = json.loads(json.dumps(c))
        for k in ("t0", "t1", "t", "abre", "parte"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "zoom", "oscuro",
                  "pinturaK", "brilloK", "focoK", "sat", "quema", "k", "y", "marcha", "int", "vis"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = _local(c[k], g0)
        for k in ("camina", "anims"):                  # [[t, …], …]: solo el primer elemento es tiempo
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(x[0] - g0, 3), *x[1:]] for x in c[k]]
        if isinstance(c.get("golpes"), list):
            c["golpes"] = [round(x - g0, 3) for x in c["golpes"]]
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        for k in ("cielo", "niebla", "relleno", "nieblaBaja"):
            if isinstance(c.get(k), dict):
                for kk in ("op", "densidad", "mezcla", "int"):
                    if isinstance(c[k].get(kk), list):
                        c[k][kk] = _local(c[k][kk], g0)
        return c
    for q in camara:
        assert abs(q.get("giro", 0)) <= GIRO_MAX, q
        assert all(k in q for k in ("u", "v", "dist", "incl")), q          # sin una = NaN = cuadro negro
    for k in ("desenfoque", "noche", "bloom"):
        if isinstance(EX.get(k), list) and EX[k] and isinstance(EX[k][0], list):
            EX[k] = _local(EX[k], g0)
    EX.setdefault("dofSano", True)
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    o = OFF.get(nombre[0], 0.0)
    LISTA[nombre] = [round(g0 + o, 3), round(g1 + o, 3)]
    print(nombre, g0, g1)


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=t0, dur=dur, **kw)


def caja(u0, v0, u1, v1):
    return [[u0, v0], [u1, v0], [u1, v1], [u0, v1]]


def disco(u, v, r, n=20, D=66.7):
    return [[round(u + r * math.cos(a) / 100, 4), round(v + r * math.sin(a) / D, 4)]
            for a in [i * 2 * math.pi / n for i in range(n)]]


def crecer_pol(pol, k):
    """el mismo polígono agrandado k veces desde su centro (aura un poco por fuera del borde)."""
    cu = sum(p[0] for p in pol) / len(pol); cv = sum(p[1] for p in pol) / len(pol)
    return [[round(cu + (u - cu) * k, 4), round(cv + (v - cv) * k, 4)] for u, v in pol]


# ------------------------------------------------------------------------------------------------ material
MUNDO = "/videos/_kit_atlas3d/mapas/mundo/azeroth_mundo_4k.jpg"     # mapa del mundo clásico (letras de Kalimdor/Reinos del Este)
WXU = "/videos/_kit_atlas3d/wx/utileria/"
ZM = json.load(open(os.path.join(AQUI, "mapas", "zonas_mundo.json"), encoding="utf-8"))
MAXM = max(d["muertes"] for d in ZM.values())                         # Elwynn 127 819
ROJO, ROJO_OSC, AZUL = "#ff3a26", "#7a0d08", "#8fd6ff"

LAPIDAS = modelos("westfall", "roca", incluir="tombstone0")          # 4 lápidas sueltas
MONUMENTO = modelos("duskwood", "roca", incluir="tombstonemonument01")[0]
CRUCES = modelos("duskwood", "utileria", incluir="woodcross")
TUMBAS = modelos("desolace", "utileria", incluir="kodograve0[1-4]")     # Kalimdor = tumbas de kodo (Horda), cada una 1 vez
ABIERTA = modelos("tirisfalglade", "utileria", incluir="tirisfallopengrave01")[0]
MONTICULO = modelos("tirisfalglade", "utileria", incluir="gravedirtmound")
ESQUELETO = modelos("generic_passivedoodads", "utileria", incluir="lightskeletonlaying")
REJA = modelos("duskwood", "cerca", incluir="cemetarygate")[0]
ATAUD = modelos("duskwood", "utileria", incluir="^coffin$")[0]
ARB_ELW = modelos("elwynn", "arbol")
MONUMENTO2 = modelos("duskwood", "roca", incluir="tombstonemonument02")[0]
BANDERA = modelos("elwynn", "utileria", incluir="battlegladeskullhuman1")[0]
# [Neon 21-dic-2026] Ronda 2: catálogo real de WoW para diorama denso de Elwynn + variedad en Reinos del Este
CAPILLA = "/videos/_kit_atlas3d/wx/world/wmo/azeroth/buildings/chapel/redridgechapel.glb"
SOLOMON_GLB = "/videos/_kit_atlas3d/wx/npc/solomon.glb"
TAPA_ATAUD = modelos("duskwood", "utileria", incluir="coffinlid")[0]
FAROL_ELW = modelos("elwynn", "cerca", incluir="lamppost")[0]
POSTE_REJA = modelos("duskwood", "cerca", incluir="gatepost")[0]
REJA_SEGS = modelos("duskwood", "cerca", incluir="gatesegment0[1-3]")
ESPADA_ELW = modelos("elwynn", "utileria", incluir="battlegladesword")[0]
ESCUDOS_ELW = modelos("elwynn", "utileria", incluir="battlegladeshield[1-3]")
LANZA_CRANEO = modelos("elwynn", "utileria", incluir="battlegladepolearmskull")[0]
HUESOS_ELW = modelos("elwynn", "utileria", incluir="battlegladeboneshumandark")[0]
CRANEO_ELW2 = modelos("elwynn", "utileria", incluir="battlegladeskullhuman2")[0]
ESQ_WF = modelos("westfall", "utileria", incluir="westfallskeleton")[0]
ROCAS_ELW = modelos("elwynn", "roca", incluir="elwynn(cliff)?rock")
ARBUSTOS_ELW = modelos("elwynn", "arbusto", incluir="elwynnbush0[1-7]")
ARBUSTOS_DW = modelos("duskwood", "arbusto", incluir="duskwoodbush0[1-3]")
TOCON_ELW = modelos("elwynn", "arbol", incluir="stump")[0]
TRONCO_ELW = modelos("elwynn", "arbol", incluir="log")[0]
assert LAPIDAS and CRUCES and TUMBAS and MONTICULO and ESQUELETO and ARB_ELW, "falta utilería en la biblioteca"

# =========================================================================================== G1 · GANCHO (≈ 10,5 s)
# Voz (gancho, frases 4-5): «Y el mapa es casi el mismo. Los sitios donde murieron esos tres millones siguen ahí,
# esperando. / Son quince reglas para sobrevivir al Hardcore de WoW Forever, de menos a más importante.»
# ★ (mejor animación del video): el mapa del mundo sobre la mesa; las 8 zonas que más mataron se ENCIENDEN EN ROJO una
# tras otra (de más a menos muertes), cada una con su LÁPIDA que brota a la escala de sus muertes y un latido rojo;
# «siguen ahí, esperando» → Elwynn (la que más mató) SUBE en losa y en ella hay un cementerio con niebla y ceniza; la
# cámara baja a ras entre las tumbas mirando arriba; «quince reglas» → vuelve al mapa del mundo con las 8 zonas latiendo.
# Tiempos PROVISIONALES (frase 4 ≈ 5,6 s + frase 5 ≈ 4,9 s); se reajustan con las anclas de `tiempo`.
# anclas (timeline.json, − 26,4): «Los sitios» 28,50 · «siguen» 31,06 · «ahí, esperando» 32,00-33,3 · «Son quince reglas» 34,31
G = dict(t_mapa=0.0, t_cascada=2.1, paso=.4, t_sube=5.5, t_lleno=6.2, t_ras=6.9, t_vuelta=7.9, t_mundo=9.0, fin=12.0)
# DOS oleadas (cada una cabe en ≤ 1,5 s = UN evento para repetidos.py, y cada asset sale UNA vez en el video):
#   Kalimdor primero (la cámara empieza al O) con las tumbas de kodo + latido de luz,
#   luego los Reinos del Este de menos a más, rematando en Elwynn (la que más mató) con las 4 lápidas + latido (nova).
OLA_K = sorted([z for z in ZM if ZM[z]["centro"][0] < .5], key=lambda z: -ZM[z]["muertes"])
OLA_E = sorted([z for z in ZM if ZM[z]["centro"][0] >= .5], key=lambda z: ZM[z]["muertes"])
tC = {z: round(G["t_cascada"] + i * G["paso"], 3) for i, z in enumerate(OLA_K)}
tC.update({z: round(G["t_cascada"] + 1.75 + i * G["paso"], 3) for i, z in enumerate(OLA_E)})
ORDEN = OLA_K + OLA_E
ELW = ZM["elwynn"]; EU, EV = ELW["centro"]
LOSA_TEX = "/videos/wow_hardcore_reglas/atlas/mapas/mundo_losa_elwynn_8k.jpg"   # mapa M de Elwynn encajado (mapas/losa_elwynn.py)
ELEV = 4.4                     # > 4 = 3D grande (chequeo) · la cara de la losa queda a ELEV + 1,12
CARA = ELEV + 1.12

T1 = 2.0                         # G0 (mesa) = 0 → 2,0 · G1 (mapa del mundo) = 2,0 → fin; continuidad física sobre la mesa [Neon 21-dic-2026]
# [Neon 21-dic-2026] Ronda 2: mesa de cartógrafo rica en los 4 bordes (GLBs reales + brújula, pergaminos, monedas, tachuelas y espada)
MESA_PROPS = [
    dict(gltf=WXU + "generalbookstacktall01.glb", respaldo="libro", u=-.06, v=.28, giro=72, alto=9.5),
    dict(gltf=WXU + "generalbookstackshort01.glb", respaldo="libro", u=-.05, v=.56, giro=125, alto=5.5),
    dict(tipo="pergaminos", u=-.05, v=.80, giro=28, alto=4.0),
    dict(tipo="tintero", u=-.04, v=1.03, alto=4.8),
    dict(tipo="pluma", u=-.04, v=1.03, giro=-65, alto=17, boca=4.0),
    dict(gltf=WXU + "goblet02.glb", respaldo="copa", u=.88, v=-.09, giro=20, alto=7.0),
    dict(tipo="botella", u=1.05, v=.24, giro=15, alto=11.0),
    dict(gltf=WXU + "mug01.glb", respaldo="copa", u=1.05, v=.45, giro=-40, alto=5.5),
    dict(tipo="brujula", u=1.04, v=.67, giro=-22, alto=2.2),
    dict(tipo="monedas", u=1.03, v=.84, giro=18, alto=1.3),
    dict(tipo="tachuela", u=.012, v=.018, alto=1.3, dy=.2),
    dict(tipo="tachuela", u=.988, v=.018, alto=1.3, dy=.2),
    dict(tipo="tachuela", u=.012, v=.982, alto=1.3, dy=.2),
    dict(tipo="tachuela", u=.988, v=.982, alto=1.3, dy=.2),
]
cA = [dict(tipo="escritorio", semilla=9, vineta=.50, utileria=MESA_PROPS),
      dict(tipo="mapa", textura=MUNDO, segs=160, relieve=0, falda=False, gris=.16, tinte="#d8c098", tinteK=.10),
      dict(tipo="vela", gltf=WXU + "generalcandelabra01.glb", u=-.04, v=-.07, alto=14, intensidad=210, suave=True),
      dict(tipo="vela", gltf=WXU + "candle01.glb", u=.12, v=-.09, alto=5.5, intensidad=70, suave=True),
      dict(tipo="vela", u=1.03, v=-.08, escala=2.4, intensidad=170, suave=True)]
camA = [dict(t=0.0, u=.50, v=.56, dist=112, incl=38, giro=0),
        dict(t=1.2, u=.50, v=.54, dist=106, incl=41, giro=0),
        dict(t=T1, u=.49, v=.50, dist=98, incl=47, giro=-2)]
toma("G0", 0.0, T1, cA, camA, fondo="#120d08", sol=[-55, 88, 38], noche=[[0, .20], [1.2, .18], [T1, .08]],
     calidad="aaa", bloom=.20, bloomRadio=14, bloomUmbral=.78, tonemap=True,
     ambientacion=dict(ao=.36, bruma=0, sol=1.12, relleno=.72, solTinte=.05, tinte=[1.0, 1.0, 1.0], sat=.92, contraste=1.02, vineta=.30, tonemap=True),
     desenfoque=[[0, 3.5], [1.2, 4.5], [1.65, 8], [T1, 9]],
     estrella="«Y el mapa es casi el mismo» → el mapa del mundo clásico sobre la mesa, a la luz de las velas → principio 3")

# [Neon 21-dic-2026] Ronda 2.1: mesa y mapa exterior se ocultan limpiamente durante el diorama rasante (adiós copa sobre la luna y costura en h4!)
c = [dict(tipo="escritorio", semilla=9, papel=0, vineta=0, polvo=False, sombraDinamica=True, utileria=MESA_PROPS,
          vis=[[0, 1], [G["t_sube"] + .40, 1], [G["t_lleno"] - .05, 0], [G["t_vuelta"] + .20, 0], [G["t_mundo"] - .35, 1]]),
     dict(tipo="mapa", textura=MUNDO, segs=160, relieve=0, falda=False, quema=.85,
          gris=[[0, .18], [G["t_cascada"] - .2, .18], [G["t_cascada"] + 1.5, .35], [G["t_vuelta"], .35], [G["fin"], .33]],
          op=[[0, 1], [G["t_sube"] + .45, 1], [G["t_lleno"] - .05, 0], [G["t_vuelta"] + .20, 0], [G["t_mundo"] - .35, 1]],
          tinte="#d8c098", tinteK=.10)]

# --- la cascada de las 8 zonas: tinta carmesí sobria + siluetas variadas en Este + anillos rúnicos + almas ascendentes
# OJO: objetos planos (escudos, esqueletos, tapas) SIEMPRE con `ancho=`, nunca `alto=` (evita escalarlos 20x)
ESTE_PROPS = [
    [dict(gltf=CRUCES[0], du=0, dv=0, alto=1.9, giro=-80), dict(gltf=LAPIDAS[0], du=.009, dv=.004, alto=1.35, giro=-95)],        # Argénteos 32 947
    [dict(gltf=MONUMENTO, du=0, dv=0, alto=2.85, giro=-90)],                                                                      # Dun Morogh 97 608
    [dict(gltf=LANZA_CRANEO, du=0, dv=0, alto=3.25, giro=-75), dict(gltf=ESCUDOS_ELW[0], du=-.010, dv=.006, ancho=1.7, giro=-110)], # Poniente 110 043
    [dict(gltf=MONUMENTO2, du=0, dv=0, alto=3.45, giro=-90), dict(gltf=ESPADA_ELW, du=.009, dv=.005, alto=2.0, giro=-60)],        # Elwynn 127 819
]
anclas = {}
for i, z in enumerate(ORDEN):
    d = ZM[z]; t = tC[z]; u, v = d["centro"]; k = d["muertes"] / MAXM
    c.append(dict(tipo="region", poligono=d["poligono"], color="#6a1e18", borde="#cc4a34", opMax=.60, estilo="tinta",
                  op=[[t, 0], [t + .25, 1], [G["t_vuelta"], 1], [G["t_mundo"], .88]] if z != "elwynn" else
                     [[t, 0], [t + .25, 1], [G["t_sube"] - .1, 1], [G["t_sube"] + .2, 0], [G["t_vuelta"] + .3, 0], [G["t_mundo"], .88]]))
    c.append(dict(tipo="aura", poligono=crecer_pol(d["poligono"], 1.03), color="#c0442e", ancho=1.05, base=.06,
                  k=[[t, 0], [t + .3, .72], [t + .9, .40]] + ([[G["t_sube"] - .1, .40], [G["t_sube"] + .1, 0], [G["t_vuelta"] + .3, 0],
                     [G["t_mundo"], .40]]), y=[[t, 0], [t + .3, .05]]))
    ek = z in OLA_E; j = (OLA_E if ek else OLA_K).index(z)
    op_m = [[t, 1], [G["t_sube"] - .1, 1], [G["t_sube"] + .3, 0]] + ([] if z == "elwynn" else
           [[G["t_vuelta"] + .3, 0], [G["t_mundo"] - .2, 1]])
    if ek:
        for pi, pr in enumerate(ESTE_PROPS[j]):
            m_d = dict(tipo="modelo", gltf=pr["gltf"], u=round(u + pr["du"], 4), v=round(v + pr["dv"], 4), giro=pr["giro"],
                       t0=round(t + pi * .08, 3), entra="sube", mancha="auto", realce=True, realceK=.22,
                       ancla=f"lap_{z}" if pi == 0 else None, op=op_m)
            if "ancho" in pr:
                m_d["ancho"] = pr["ancho"]
            else:
                m_d["alto"] = pr["alto"]
            c.append(m_d)
    else:
        c.append(dict(tipo="modelo", gltf=TUMBAS[j], u=u, v=v, alto=round((1.1 + 2.2 * k) * 1.7, 2), giro=-90,
                      t0=t, entra="sube", mancha="auto", realce=True, realceK=.18, ancla=f"lap_{z}", op=op_m))
    # Onda cartográfica/rúnica nítida + haz/almas ascendentes en marfil-dorado sobrio
    c.append(dict(tipo="nova", u=u, v=v, radio=2.2 + 2.1 * k, t0=t, t1=t + .95, cada=.95, estilo="runa",
                  color="#c94a32", dy=.12, intensidad=18 if ek else 12))
    c.append(dict(tipo="almas", u=u, v=v, t0=t, color="#e8dcc0", radio=.8 + .6 * k, alto=3.6 + 2.4 * k,
                  n=14, tam=.30, hazDur=1.35, hazRadio=.08, hazInt=.62, opMax=.68, vel=.42, semilla=200 + i,
                  op=[[t, 1], [G["t_sube"] - .15, 1], [G["t_sube"] + .15, 0], [G["t_vuelta"] + .4, 0], [G["t_mundo"], .75]]))
    c.append(polvo(t + .05, .8, u=u, v=v, radio=.008, n=26, trozos=0, tam=.9, vel=.9, sube=1.0, vida=.8,
                   color="#8a745c", op=.5, semilla=40 + i))
    c.append(dict(tipo="luz", u=u, v=v, dy=1.2, color="#c85038", dist=5.5, decae=1.8,
                  intensidad=[[t, 0], [t + .2, 16], [t + .7, 5], [G["t_sube"] - .1, 5], [G["t_sube"] + .3, 0], [G["t_vuelta"] + .3, 0],
                              [G["t_mundo"], 7]]))
    anclas[f"zona_{z}"] = [u, v, 2.6 + 2.2 * k]
c = [{k: v for k, v in x.items() if v is not None} for x in c]

# --- «siguen ahí, esperando»: Elwynn sube en losa esculpida en piedra+bronce con cementerio gótico denso (~32 modelos reales)
ts, tl, tv, tm = G["t_sube"], G["t_lleno"], G["t_vuelta"], G["t_mundo"]
c.append(dict(tipo="losa", poligono=ELW["poligono"], textura=LOSA_TEX, grosor=1.0, canto="#443c34", cantoPbr=True,
              bordeMetal="#9b7c48", brillo="#b8422e", brilloAncho=1.35,
              elev=[[ts, 0], [tl, ELEV], [tv, ELEV], [tm, 0]], sale=[[ts - .05, 0], [ts + .05, 1], [tm - .1, 1], [tm, 0]],
              gris=.10, ancla="losa_elwynn",
              brilloK=[[tl, .85], [G["t_ras"] - .4, .85], [G["t_ras"], .10], [tv, .10], [tv + .3, .85]]))
# Polvo de despegue Y aterrizaje de la losa (peso físico)
c.append(polvo(ts + .05, 1.0, area=crecer_pol(ELW["poligono"], 1.1), n=75, trozos=7, tam=1.2, vel=1.1, sube=1.2,
               color="#7a6852", op=.55, semilla=7))
c.append(polvo(tm - .15, 0.9, area=crecer_pol(ELW["poligono"], 1.08), n=65, trozos=5, tam=1.1, vel=1.2, sube=.8,
               color="#7a6852", op=.50, semilla=19))
SAL = [[tv - .1, 1], [tv + .5, 0]]
c.append(dict(tipo="arboles", poligono=ELW["poligono"], huecos=[disco(EU, EV, 2.4)], n=48, modelos=ARB_ELW, alto=.46,
              semilla=3, crecer=[ts + .2, tl + .2], op=[[ts + .15, 0], [ts + .3, 1], *SAL]))

# [Neon 21-dic-2026] Ronda 2: Escenario denso del cementerio de Elwynn (ancho= en piezas planas/anchas: capilla, escudos, ataúd, tapa, esqueletos!)
cem_props = [
    # 1) Monumentos principales + lápidas + cruces variadas (sin capilla gigante sobresaliendo de la losa)
    dict(gltf=MONUMENTO, x=-.02, y=-.38, alto=1.35, giro=-90),
    dict(gltf=MONUMENTO2, x=-.46, y=-.56, alto=.95, giro=-80),
    dict(gltf=LAPIDAS[0], x=-.88, y=-.42, alto=.58, giro=-96),
    dict(gltf=LAPIDAS[1], x=-.72, y=-.78, alto=.62, giro=-85),
    dict(gltf=LAPIDAS[2], x=.48, y=-.78, alto=.55, giro=-98),
    dict(gltf=CRUCES[0], x=-1.04, y=-.24, alto=.66, giro=-104),
    dict(gltf=CRUCES[1], x=.92, y=-.52, alto=.64, giro=-76),
    # 3) Perímetro conectado de reja de hierro (arco + postes + segmentos)
    dict(gltf=REJA, x=.28, y=-.82, alto=.88, giro=-90),
    dict(gltf=POSTE_REJA, x=-.12, y=-.85, alto=.72, giro=-90),
    dict(gltf=POSTE_REJA, x=.66, y=-.80, alto=.72, giro=-90),
    dict(gltf=REJA_SEGS[0], x=-.45, y=-.88, alto=.56, giro=-88),
    dict(gltf=REJA_SEGS[1], x=-.82, y=-.84, alto=.56, giro=-96),
    dict(gltf=REJA_SEGS[2], x=.98, y=-.74, alto=.56, giro=-78),
    # 4) Narrativa Hardcore: ataúd + su tapa aparte + espada clavada + escudos caídos + esqueletos/huesos/cráneos (todos con `ancho` exacto!)
    dict(gltf=ATAUD, x=.76, y=-.28, ancho=.82, giro=-68),
    dict(gltf=TAPA_ATAUD, x=1.08, y=-.18, ancho=.74, giro=-38),
    dict(gltf=ESPADA_ELW, x=-.54, y=-.14, alto=.56, giro=-62),
    dict(gltf=ESCUDOS_ELW[0], x=-.36, y=-.08, ancho=.32, giro=-45),
    dict(gltf=ESCUDOS_ELW[1], x=.24, y=-.44, ancho=.30, giro=-110),
    dict(gltf=ESQUELETO[0], x=.38, y=-.14, ancho=.62, giro=-58),
    dict(gltf=ESQ_WF, x=-.82, y=-.16, ancho=.54, giro=-115),
    dict(gltf=HUESOS_ELW, x=.08, y=-.06, ancho=.34, giro=-30),
    dict(gltf=CRANEO_ELW2, x=.52, y=-.34, ancho=.20, giro=-105),
    dict(gltf=BANDERA, x=-.24, y=-.20, alto=.34, giro=-78),
    # 5) Rocas, tocón, tronco y arbustos de Elwynn/Ocaso enmarcan el cementerio
    dict(gltf=ROCAS_ELW[0], x=-1.24, y=-.54, ancho=.68, giro=30),
    dict(gltf=ROCAS_ELW[1 % len(ROCAS_ELW)], x=1.24, y=-.46, ancho=.64, giro=-40),
    dict(gltf=ROCAS_ELW[2 % len(ROCAS_ELW)], x=-1.10, y=.06, ancho=.42, giro=65),
    dict(gltf=ROCAS_ELW[3 % len(ROCAS_ELW)], x=1.18, y=.08, ancho=.38, giro=-25),
    dict(gltf=TOCON_ELW, x=-.98, y=-.68, ancho=.42, giro=15),
    dict(gltf=TRONCO_ELW, x=1.12, y=-.66, ancho=.58, giro=48),
    dict(gltf=ARBUSTOS_ELW[0], x=-1.16, y=-.32, ancho=.48, giro=10),
    dict(gltf=ARBUSTOS_ELW[1], x=1.14, y=-.26, ancho=.46, giro=95),
    dict(gltf=ARBUSTOS_DW[0], x=-.68, y=-.62, ancho=.44, giro=40),
    dict(gltf=ARBUSTOS_DW[1 % len(ARBUSTOS_DW)], x=.78, y=-.64, ancho=.44, giro=-55),
]
for j, pr in enumerate(cem_props):
    t0 = round(ts + .20 + (j % 12) * .045, 3)
    m_d = dict(tipo="modelo", gltf=pr["gltf"], u=round(EU + 1.8 * pr["x"] / 100, 4), v=round(EV + 1.8 * pr["y"] / 66.7, 4),
               giro=pr["giro"], t0=t0, entra="sube", mancha="auto", op=[[t0, 1], *SAL])
    if "ancho" in pr:
        m_d["ancho"] = pr["ancho"]
    else:
        m_d["alto"] = pr["alto"]
    if pr.get("centrar"):
        m_d["centrar"] = True
    c.append(m_d)

# 6) Dos faroles de hierro de Elwynn encendidos (luz práctica ámbar suave sin quemar a blanco las lápidas)
for fi, (fx, fy, fgir) in enumerate([(-.66, -.36, -80), (.62, -.48, -100)]):
    t0 = round(ts + .30 + fi * .08, 3)
    c.append(dict(tipo="modelo", gltf=FAROL_ELW, u=round(EU + 1.8 * fx / 100, 4), v=round(EV + 1.8 * fy / 66.7, 4),
                  alto=1.08, giro=fgir, t0=t0, entra="sube", mancha="auto", op=[[t0, 1], *SAL],
                  luz=dict(color="#ffcf86", intensidad=5.2, dist=3.8, decae=1.8, dy=.84, parpadeo=.06, halo=True, haloTam=.38, haloOp=.45)))

# 7) Espectro de aventurero caído (solomon.glb en modo `espectral` Fresnel sutil, pose EmoteCry / levitación elegante)
c.append(dict(tipo="modelo", gltf=SOLOMON_GLB, u=round(EU + 1.8 * .22 / 100, 4), v=round(EV + 1.8 * -.48 / 66.7, 4),
              alto=.68, giro=-75, t0=round(ts + .45, 3), entra="sube", mancha=False,
              espectral=dict(color="#6fa6cc", borde="#b8e4ff", op=.44, int=.38),
              anims=[[ts + .45, "EmoteCry", .65]], vuela=[.05, 1.6], dy=.18,
              op=[[ts + .45, 0], [tl + .20, 1], [tv - .1, 1], [tv + .45, 0]]))

# [Neon 21-dic-2026] Ronda 2.1: Cúpula 360° limpia + horizonte de pinos/montañas + luna sin obstáculos + niebla baja que se retira en rasante (cero banda inferior)
c.append(dict(tipo="ambiente",
              cielo=dict(arriba="#0b101e", horizonte="#262c3d", abajo="#14161e", nubes=.46, nubeColor="#607498",
                         astro=dict(dir=[.28, .22, -1.0], color="#cde2ff", tam=.08, int=.82),
                         horizonteSilueta=dict(estilo="bosque", altura=.11, color="#101520", color2="#1c2434"),
                         op=[[ts, 0], [ts + .45, 1], [tv + .1, 1], [tv + .55, 0]]),
              nieblaBaja=dict(u=EU, v=EV - .004, radio=3.2, dy=.04, pasoY=.07, color="#9ab0c8", vel=.85,
                              op=[[tl - .2, 0], [tl + .25, .14], [G["t_ras"] - .15, .06], [G["t_ras"] + .2, 0]]),
              niebla=dict(color="#1f2430", densidad=[[ts + .2, 0], [ts + .6, .018], [tv, .018], [tv + .5, 0]])))
# Almas espectrales luminosas subiendo desde las tumbas del cementerio (visibles y etéreas en h4 y h5)
c.append(dict(tipo="almas", u=EU, v=EV - .005, t0=tl - .2, t1=tv + .4, color="#bce4ff", radio=1.55, alto=2.6,
              n=36, tam=.20, haz=True, hazDur=2.6, hazRadio=.05, hazInt=.35, opMax=.88, vel=.42, semilla=77,
              op=[[tl - .2, 0], [tl + .25, 1], [tv, 1], [tv + .35, 0]]))
c.append(dict(tipo="nieve", poligono=disco(EU, EV, 2.5), n=280, tam=.046, alto=CARA + 3.6, vel=.26, deriva=.30, color="#cdc4b8",
              t0=tl - .2, t1=tv + .2, semilla=44))
c.append(dict(tipo="luz", u=EU, v=EV, dy=[[tl, CARA + 3.4], [tv, CARA + 3.4]], color="#96c8ff", dist=7.5, decae=1.4,
              intensidad=[[tl - .2, 0], [tl + .3, 32], [tv, 32], [tv + .4, 0]]))
# Rebote lunar suave frontal para detalle de piedra + brasas finas detrás del monumento
c.append(dict(tipo="luz", u=EU - .002, v=EV - .009, dy=CARA + 1.4, color="#9ab8e0", dist=8, decae=1.4,
              intensidad=[[tl - .2, 0], [tl + .3, 20], [tv, 20], [tv + .4, 0]]))
c.append(polvo(G["t_ras"] - .3, 1.6, u=EU, v=EV - .008, radio=.009, n=42, trozos=0, tam=.030, vel=.40, sube=1.15, vida=1.4,
               color="#e0a464", op=.68, semilla=31))

# ------------------------------------------------------------------------------------------------ cámara
cam = [dict(t=T1, u=.49, v=.50, dist=98, incl=47, giro=-2),
       dict(t=4.0, u=.47, v=.46, dist=92, incl=52, giro=-3),
       dict(t=ts - .3, u=.58, v=.50, dist=78, incl=54, giro=0),
       dict(t=ts + .3, u=EU, v=EV + .02, dist=28, incl=48, giro=3),
       dict(t=tl, u=EU, v=EV - .004, y=CARA + .4, dist=7, incl=30, giro=5),
       dict(t=G["t_ras"], u=EU, v=EV - .008, y=CARA + .7, dist=3.6, incl=9, giro=6),
       dict(t=tv - .3, u=EU + .001, v=EV - .01, y=CARA + .8, dist=3.0, incl=-3, giro=8),
       dict(t=tv + .4, u=EU, v=EV + .01, dist=24, incl=44, giro=4),
       dict(t=tm, u=.56, v=.50, dist=90, incl=54, giro=0),
       dict(t=G["fin"], u=.54, v=.50, dist=96, incl=55, giro=-1)]
L = lambda x: round(x - T1, 3)
toma("G1", T1, G["fin"], c, cam, fondo="#171618", sol=[-38, 72, -32],
     calidad="aaa", tonemap=True, bloomUmbral=.76, bloomRadio=16,
     bloom=[[T1, .18], [ts, .20], [tl, .26], [tv, .24], [tm, .18], [G["fin"], .18]],
     ambientacion=dict(brumaColor="#1f232e", bruma=[[0, .05], [L(ts), .07], [L(ts + .4), .26], [L(tv), .26], [L(tm), .05]],
                       ao=.46, sol=1.20, relleno=.58, solTinte=.06, tinte=[1.0, 1.0, 1.0], sat=.92, contraste=1.02, vineta=.36, tonemap=True,
                       rim=dict(color="#a4c8f5", int=[[0, 0], [L(ts), 0], [L(tl), 2.3], [L(tv), 2.3], [L(tm), 0]], pos=[35, 22, -65])),
     noche=[[T1, .06], [ts, .06], [tl, .38], [tv, .38], [tm, .08]],
     desenfoque=[[T1, 9], [T1 + .45, 5], [ts, 5], [ts + .3, 6], [tl, 3.6], [G["t_ras"], 2.8], [tv, 2.8], [tm, 5.5], [G["fin"], 5.5]],
     focoRango=.32,
     estrella=["«los sitios donde murieron esos tres millones» → las 8 zonas más mortales se encienden en rojo con su lápida a escala → principio 2",
               "«siguen ahí, esperando» → Elwynn sube en losa con su cementerio y la cámara baja a ras entre las tumbas → principio 5"],
     anclas=dict(anclas, cementerio=[EU, EV - .005, CARA + 1.4]),
     )

# =========================================================================================== P15 · «la muerte es de verdad» (69,6 → 89,6 global)
# Voz: «Si mueres, sigues en el mundo como fantasma. Solo para despedirte, avisar a tus amigos o pasarle a alguien el mando
# de la hermandad. / Después puedes llevar a ese personaje a otro modo de juego y resucitarlo allí, como siempre. Pero el
# camino de vuelta al Hardcore queda cerrado.»  Tiempos GLOBALES (OFF «P» = 0).
# El Bosque del Ocaso sube en losa (mapa M) → en el cementerio de Cerro del Cuervo yace un aventurero; un haz frío cae y su
# FANTASMA (azul) se levanta del cuerpo → camina por el camino dejando huellas azules → «mando de la hermandad»: el
# estandarte de la hermandad se alza a su paso → «otro modo de juego… resucitarlo allí»: brota un portal ámbar al final del
# camino, se abre y el fantasma entra → «el camino de vuelta… cerrado»: una cadena ROJA se forja delante del portal.
# Sin modelo del sanador espiritual en wowexport (pedido): el «más allá» es el portal; el fantasma = mismo PNJ humano teñido.
OC = [[.714, .668], [.740, .664], [.766, .668], [.767, .700], [.742, .712], [.716, .706]]   # Bosque del Ocaso (a mano)
OC_TEX = "/videos/wow_hardcore_reglas/atlas/mapas/mundo_losa_ocaso_8k.jpg"     # mapas/losa_zona.py ocaso ocaso .714 .666 .766 .711
CU, CV = .7205, .6843                    # cementerio de Cerro del Cuervo (mapa M .20, .41 → mundo)
HUM = "/videos/_kit_atlas3d/wx/npc/solomon.glb"                  # PNJ humano de Villadorada = «el aventurero» (no hay modelo de jugador exportado)
DW = "/videos/_kit_atlas3d/wx/world/azeroth/duskwood/passivedoodads/"
# (16-dic) NO brillgraves0x: cada uno es un camposanto plano ENTERO y escalado regaba miles de puntos negros por el mapa
GRAVE = modelos("duskwood", "utileria", incluir="duskwoodgraveframe")[0]
MONT_DW = modelos("duskwood", "utileria", incluir="dirtmound01")[0]
CRANEO2 = modelos("elwynn", "utileria", incluir="battlegladeskullhuman2")[0]
VALLA_ROTA = modelos("duskwood", "cerca", incluir="fencebottombroken")[0]
ABIERTA_A = modelos("alteracmountains", "utileria", incluir="opengrave")[0]
ESQ2 = modelos("generic_passivedoodads", "utileria", incluir="lightskeletonlaying0[23]")
ARB_DW = modelos("duskwood", "arbol")
p0, p1 = 69.6, 89.6
tMed = 79.0                                                               # «Después…»: respiro en el mapa
tS, tLl, tF, tCam, tBan, tPor, tAbre, tEntra, tCad, tBaja = 70.0, 70.7, 71.9, 73.0, 77.5, 79.8, 82.3, 83.5, 86.3, 88.7
B = (CU + .0004, CV + .0012)                                              # el cuerpo
R1 = (CU + .0016, CV + .0042); R2 = (CU + .0046, CV + .0062); PO = (CU + .0090, CV + .0070)   # camino → portal
c = [dict(tipo="mapa", textura=MUNDO, segs=160, relieve=0, falda=False, gris=.3, tinte="#e0b070", tinteK=.2)]
c.append(dict(tipo="losa", poligono=OC, textura=OC_TEX, grosor=1.0, canto="#1d1a22", brillo=AZUL, brilloAncho=1.4,
              elev=[[tS, 0], [tLl, ELEV], [tMed, ELEV], [tMed + .6, 2.4], [tPor + 1.4, 2.4], [tPor + 2.0, ELEV], [tBaja, ELEV], [p1, 0]], sale=[[tS - .05, 0], [tS + .05, 1], [p1 - .1, 1], [p1, 0]],
              gris=.1, brilloK=[[tLl, 1], [tF, .08], [tBaja, .08], [tBaja + .3, 1]], ancla="losa_ocaso"))
c.append(polvo(tS + .05, 1.0, area=crecer_pol(OC, 1.08), n=60, trozos=5, tam=1.2, vel=1.0, sube=1.1, color="#4a4450", op=.5, semilla=15))
# el bosque del Ocaso alrededor del cementerio (árboles del juego, uno a uno: cada archivo una vez en el video)
for j, (x, y, a) in enumerate([(-1.3, -1.0, .95), (1.5, -1.1, .9), (-2.0, -.2, .85), (2.4, -.5, 1.0), (.3, -1.7, 1.1), (-.9, -1.9, .9)]):   # nada al S del cementerio: quedaría detrás de la cámara
    c.append(dict(tipo="modelo", gltf=ARB_DW[j], u=round(CU + x / 100, 4), v=round(CV + y / 66.7, 4), alto=a, giro=-90 + 37 * j,
                  t0=round(tS + .3 + .04 * j, 3), entra="sube", mancha=False))
# el cementerio de Cerro del Cuervo: tumbas de Brill en fila, tumba abierta, esqueleto tendido, verja de postes
cem = [(MONT_DW, -.3, -.5, .12), (CRANEO2, .42, -.42, .16), (VALLA_ROTA, .75, -.6, .3),
       (ABIERTA_A, -.6, .05, .12), (ESQ2[0], .55, .1, .12), (DW + "irongate/gatepost.glb", -.95, .55, .5),
       (DW + "irongate/gatesegment01.glb", -.55, .62, .38), (DW + "irongate/gatesegment02.glb", .1, .66, .38)]
for j, (g, x, y, a) in enumerate(cem):
    t0 = round(tS + .35 + .05 * j, 3)
    c.append(dict(tipo="modelo", gltf=g, u=round(CU + x / 100, 4), v=round(CV + y / 66.7, 4), alto=a, giro=-90 + (j % 3 - 1) * 8,
                  t0=t0, entra="sube", mancha=False))
# el aventurero muerto (Death: queda tendido) y su FANTASMA (el mismo modelo, azul, saliendo del cuerpo)
c.append(dict(tipo="modelo", gltf=HUM, u=B[0], v=B[1], alto=.62, giro=-70, t0=tS + .4, mancha=.5, fondo=True,   # el cuerpo: cae (Death) y queda tendido
              anims=[[tS + .4, "Death", 1, False]]))
c.append(dict(tipo="modelo", gltf=HUM, u=B[0], v=B[1], alto=.62, giro=-70, t0=tS + .4, fantasma=True, mancha=False, ancla="fantasma",
              dy=[[tS, -1.5], [tF - .1, -1.5], [tF + .7, .05]],
              camina=[[tCam, *B], [tCam + 2.8, *R1], [tBan + 1.0, *R1], [tAbre + .3, *R2], [tEntra + .5, *PO]],
              anims=[[tS, "Stand"], [tCam, "Walk", .8], [tCam + 2.8, "Stand"], [tBan + 1.0, "Walk", .8], [tEntra + .5, "Stand"]],
              op=[[tEntra, 1], [tEntra + .7, 0]], vuela=[.03, 2.0]))
c.append(dict(tipo="haz", desde=[B[0], B[1] + .004, CARA + 5], camina=[[tF - .5, *B]], t0=tF - .5, t1=tCam + .8, color=AZUL,
              radio=.5, radioFin=.4, intensidad=140))
c.append(polvo(tF, 1.4, u=B[0], v=B[1], radio=.004, n=40, trozos=0, tam=.06, vel=.5, sube=1.4, vida=1.4, color=AZUL, op=.8, semilla=72))
c.append(dict(tipo="huellas", ruta=[B, R1, R2, PO], t0=tCam, dur=tEntra - tCam, paso=.22, tam=.14, lado=.05, color=AZUL, dy=.04,
              op=[[tCam, 1], [tCad, 1], [tBaja, .2]]))
AMIGO = "/videos/_kit_atlas3d/wx/npc/enano_sobrestante_yunque_colerico.glb"
tAm = 74.6
c.append(dict(tipo="modelo", gltf=AMIGO, u=R1[0] + .009, v=R1[1] + .001, alto=.5, t0=tAm, mancha=.4, ancla="amigo",
              camina=[[tAm, R1[0] + .009, R1[1] + .001], [tAm + 1.4, R1[0] + .0022, R1[1] + .0004]],
              anims=[[tAm, "Run", 1.1], [tAm + 1.4, "EmoteCry"], [tBan + 1.2, "EmoteWave"]], op=[[tMed, 1], [tMed + .4, 0]]))
# «el mando de la hermandad» → el estandarte de la hermandad se alza junto al camino
c.append(dict(tipo="bandera", u=R1[0] + .0008, v=R1[1] - .0022, alto=.9, color="#1f3a8a", orla="#d8a63a", emblema="leon",
              emblemaColor="#e8c060", t0=tBan, giro=-20, ancla="hermandad"))
# «otro modo de juego… resucitarlo allí» → portal ámbar al final del camino; se abre y el fantasma entra
c.append(dict(tipo="puerta", u=PO[0], v=PO[1] + .0006, alto=.75, giro=12, t0=tPor, abre=tAbre, color="#ffc46a", numero=" ",
              intensidad=12, ancla="portal"))     # NÚMERO: con claves la luz salía NaN y apagaba TODA la escena (cuadros 16-dic)
c.append(polvo(tEntra + .4, 1.0, u=PO[0], v=PO[1], radio=.004, n=36, trozos=0, tam=.08, vel=.8, sube=1.0, vida=1.0, color="#ffc46a",
               op=.85, semilla=81))
# «el camino de vuelta… queda cerrado» → una cadena ROJA se forja delante del portal y se cierra con un destello
c.append(dict(tipo="cadena", t0=tCad, color=ROJO, eslabon=.24, dy=.45, cierre=1.5,      # cruza DELANTE del portal (más cerca de la cámara)
              tramos=[dict(de=[PO[0] - .0060, PO[1] - .0010], a=[PO[0] + .0060, PO[1] - .0010], dt=0, dur=1.3, arco=.18)]))
# atmósfera: noche fría del Ocaso, niebla baja entre las tumbas, motas azules
# niebla SOLO en los planos cercanos: a dist 16-30 la exp2 se comía el mapa entero (cuadros 16-dic: negro)
c.append(dict(tipo="ambiente", niebla=dict(color="#2c3038", densidad=[[tLl, 0], [tLl + .4, .035], [tMed, .035], [tMed + .4, 0],
                                                                      [tPor + 1.6, 0], [tPor + 2.2, .035], [tBaja - .2, .035], [tBaja + .2, 0]])))
c.append(dict(tipo="niebla", poligono=disco(CU + .004, CV + .003, 2.2), n=12, tam=1.4, alto=CARA + .25, color="#a9b4c4",
              deriva=[.0010, .0003], op=[[tLl - .2, 0], [tLl + .4, .4], [tBaja, .4], [tBaja + .4, 0]], semilla=9))
cam = [dict(t=p0, u=.7310, v=.6885, dist=30, incl=56, giro=2),
       dict(t=tLl, u=B[0], v=B[1] - .002, y=CARA + .3, dist=6.5, incl=38, giro=-8),
       dict(t=tF + .6, u=B[0] + .0005, v=B[1] + .0005, y=CARA + .35, dist=3.4, incl=22, giro=-14),
       dict(t=tCam + 2.8, u=R1[0], v=R1[1], y=CARA + .35, dist=3.6, incl=18, giro=-2),
       dict(t=tBan + 1.0, u=R1[0] + .0008, v=R1[1], y=CARA + .45, dist=3.3, incl=15, giro=8),
       dict(t=tMed + .7, u=CU + .004, v=CV + .003, dist=16, incl=52, giro=12),
       dict(t=tPor + 1.3, u=CU + .006, v=CV + .004, dist=14, incl=48, giro=16),
       dict(t=tAbre, u=(R2[0] + PO[0]) / 2, v=R2[1], y=CARA + .4, dist=4.6, incl=11, giro=14),
       dict(t=tEntra + .6, u=PO[0] - .0005, v=PO[1] - .0005, y=CARA + .4, dist=4.4, incl=13, giro=16),
       dict(t=tCad + 1.4, u=PO[0] - .0005, v=PO[1] - .0015, y=CARA + .4, dist=5.0, incl=19, giro=12),
       dict(t=p1, u=.7300, v=.6880, dist=26, incl=50, giro=4)]
Lp = lambda x: round(x - p0, 3)
toma("P15", p0, p1, c, cam, fondo="#2c3038", sol=[-55, 50, -35],
     ambientacion=dict(brumaColor="#2c3038", bruma=[[0, .1], [Lp(tLl), .28], [Lp(tBaja), .28], [Lp(p1), .1]]),
     noche=[[p0, .08], [tLl, .25], [tBaja, .25], [p1, .1]],
     desenfoque=[[p0, 12], [p0 + .5, 7], [tLl, 9], [tBaja, 9], [p1, 7]], focoRango=.14,
     estrella=["«sigues en el mundo como fantasma» → un haz frío cae sobre el cuerpo y el fantasma azul se levanta de él → principio 5",
               "«resucitarlo allí… el camino de vuelta queda cerrado» → el fantasma cruza un portal ámbar y una cadena roja lo sella → principio 2"],
     anclas=dict(cuerpo=[B[0], B[1], CARA + .9], cadena=[PO[0] - .0015, PO[1] - .0032, CARA + .9]))

# =========================================================================================== P14 · «autosuficiente» (112,2 → 145,6 global)
# Voz: «…un modo opcional, el de autosuficiente. Se enciende al crear el personaje, en el nivel uno. / Con él no puedes mandar
# ni recibir correo…, ni comprar o vender en la subasta, ni comerciar de ninguna forma. Ni un objeto, ni un encantamiento. /
# A cambio, al sesenta te llevas un título propio… / Y aquí está la trampa: lo puedes apagar en cualquier capital, pero una vez
# apagado no se vuelve a encender.»  Mapa 2D del mundo (Durotar) con minis; nada de 3D grande.
# «Se enciende» → un sello ámbar se enciende en el Valle de los Retos y el recién creado SUBE en él → el recuadro del juego
# «Autosuficiente» (sin correo / subasta / comercio) → los caminos del correo y de la subasta desde Orgrimmar se cortan antes
# de llegar → «de ninguna forma» → una jaula ámbar se cierra a su alrededor → «al sesenta… título propio» → crece y se alza
# su estandarte → «la trampa… cualquier capital» → unos OJOS se abren sobre Orgrimmar → «apagado» → la línea «ACTIVO» se tacha
# y el sello se apaga → «no se vuelve a encender» → el sello parpadea dos veces y muere.
VT = (.3225, .4470)                     # Valle de los Retos (inicio orco/trol, Durotar)
ORG = (.3180, .3640)                    # Orgrimmar (capital, norte de Durotar)
GRUNT = "/videos/_kit_atlas3d/wx/npc/grunt.glb"
ORO = "#ffc46a"
q0, q1 = 112.2, 145.6
tEnc, tSube, tTip, tCor, tSub, tJau, tObj, tSes, tTit, tTra, tCap, tApa, tNo = 114.3, 115.0, 118.4, 120.4, 124.0, 125.0, 127.9, 131.8, 132.9, 138.4, 140.9, 142.8, 144.2
c = [dict(tipo="mapa", textura=MUNDO, segs=160, relieve=0, falda=False, gris=.18, tinte="#e0b070", tinteK=.2)]
c.append(dict(tipo="sello", u=VT[0], v=VT[1], radio=.75, color=ORO, t0=tEnc, dur=.6, gira=6, haz=1.6, dy=.05,
              op=[[tEnc, 1], [tApa, 1], [tApa + .3, 0], [tNo + .1, 0], [tNo + .2, .7], [tNo + .35, 0], [tNo + .55, .45], [tNo + .7, 0]]))
c.append(dict(tipo="modelo", gltf=GRUNT, u=VT[0], v=VT[1], alto=.7, giro=-90, t0=tSube, entra="sube", mancha=.5, ancla="novato",
              # actúa cada frase: saluda al nacer, celebra el modo, ruega por el correo, llora la subasta, se aturde en la jaula,
              # ruega otra vez, presume al sesenta, saluda con el título, aplaude la trampa, «apaga» en la capital, llora
              anims=[[tSube, "Stand"], [tSube + .6, "EmoteWave"], [tTip - .3, "EmoteCheer"], [tCor + .4, "EmoteBeg"],
                     [tSub + .3, "EmoteCry"], [tJau + .2, "EmoteStunNoSheathe"], [tObj, "EmoteBeg"], [tSes, "EmoteFlex"],
                     [tTit + 1.4, "EmoteBow"], [tTra, "EmoteApplaud"], [tCap - .8, "EmoteUseStanding"], [tApa, "EmoteCry"]],
              zoom=[[tSes, 1], [tSes + .5, 1.45], [tTra, 1.45], [tTra + .5, 1.15]]))
c.append(polvo(tSube, .8, u=VT[0], v=VT[1], radio=.004, n=24, trozos=0, tam=.12, vel=.8, sube=1.2, vida=.8, color=ORO, op=.8, semilla=61))
c.append(dict(tipo="tooltip", u=VT[0] + .005, v=VT[1] - .007, dy=.9, alto=2.1, titulo="Autosuficiente",   # 16-dic (revisión 640×360 del director): letra ×2 y crema; entra con la palabra
              lineas=[["Sin correo", "#f3e6c8"], ["Sin casa de subastas", "#f3e6c8"], ["Sin comercio", "#f3e6c8"], ["ACTIVO", "#ffd100"]],
              tacha=3, t0=q0 + .4, t=tApa, t1=tJau + .9))     # se recoge al entrar la jaula: después la cámara lo dejaría cortado
# el correo y la subasta salen de Orgrimmar hacia el novato y se cortan antes de llegar
for j, (t, col) in enumerate([(tCor, "#e8e0c8"), (tSub, "#ffd100")]):
    mid = (ORG[0] + (VT[0] - ORG[0]) * .78 + (j - .5) * .004, ORG[1] + (VT[1] - ORG[1]) * .78)
    c.append(dict(tipo="ruta", ruta=[[ORG[0] + .002 * j, ORG[1] + .004], [ORG[0] + .004 - .006 * j, (ORG[1] + VT[1]) / 2], list(mid)],
                  t0=t - .9, dur=.9, color=col, ancho=.12, guion=True, op=[[t - .9, 1], [t + .1, 1], [t + .5, 0]]))
    c.append(polvo(t + .05, .6, u=mid[0], v=mid[1], radio=.003, n=18, trozos=3, tam=.1, vel=.9, sube=.6, vida=.6, color=ROJO, op=.85,
                   semilla=90 + j))
c.append(dict(tipo="jaula", u=VT[0], v=VT[1], radio=.55, alto=1.3, barras=12, color="#c9a35a", brillo=ORO, t0=tJau, dur=1.2,
              intensidad=[[tJau, .6], [tApa, .6], [tApa + .3, .15]]))
c.append(dict(tipo="bandera", u=VT[0] + .0045, v=VT[1] + .0025, alto=1.8, color="#7a1712", orla=ORO, emblema="montana",
              emblemaColor="#ffd78a", t0=tTit, giro=0, ancla="titulo"))
# «la trampa… en cualquier capital» → los ojos se abren sobre Orgrimmar
c.append(dict(tipo="guardian", u=ORG[0], v=ORG[1], ancho=2.4, color=ROJO, dy=1.2, t0=tTra, t1=tApa + 1.2, luz=True))
# «ni un objeto, ni un encantamiento» → chispas que rebotan en los barrotes (dos golpes)
for j, t in enumerate([tObj, tObj + 1.2]):
    c.append(polvo(t, .6, u=VT[0] + (.003 if j else -.003), v=VT[1], radio=.002, n=20, trozos=0, tam=.09, vel=1.4, sube=.8, vida=.6,
                   color="#fff1c2", op=.9, semilla=120 + j))
# «ni un objeto…» → una caja cae junto a la jaula y rebota fuera (no entra nada)
CAJA = modelos("westfall", "utileria", incluir="westfallcrate")[0]
c.append(dict(tipo="modelo", gltf=CAJA, u=VT[0] + .0075, v=VT[1] + .002, alto=.28, giro=-30, t0=tObj, entra="cae", mancha=.35,
              dy=[[tObj + .5, 0], [tObj + .7, .25], [tObj + .95, 0]], fondo=True))
# «distinto del de los que sí comerciaron» → otro aventurero (trol) aparece a un lado, sin estandarte, y se encoge de hombros
TROL = "/videos/_kit_atlas3d/wx/npc/trol_explorador_fustamusgo.glb"
c.append(dict(tipo="modelo", gltf=TROL, u=VT[0] - .0085, v=VT[1] + .001, alto=.75, giro=-110, t0=135.0, entra="sube", mancha=.45,
              anims=[[135.0, "Stand"], [135.4, "EmoteChicken"], [137.6, "EmoteApplaud"]], op=[[tApa, 1], [tApa + .5, 0]]))
# «en cualquier capital» → el camino del novato a Orgrimmar se dibuja en ámbar
c.append(dict(tipo="ruta", ruta=[[VT[0], VT[1] - .004], [VT[0] - .004, (ORG[1] + VT[1]) / 2], [ORG[0], ORG[1] + .006]],
              t0=tCap - 1.3, dur=1.3, color=ORO, ancho=.14, op=[[tCap - 1.3, 1], [tApa + .4, 1], [tApa + .9, .3]]))
cam = [dict(t=q0, u=VT[0] + .003, v=VT[1] - .006, dist=17, incl=54, giro=-6),     # 17-dic: cerca desde el 1.er s (tooltip legible)
       dict(t=tSube + .6, u=VT[0] + .003, v=VT[1] - .006, dist=13, incl=50, giro=-2),
       dict(t=tTip + 1.0, u=VT[0] + .004, v=VT[1] - .008, dist=13.5, incl=48, giro=4),
       dict(t=tSub + .6, u=VT[0] - .002, v=VT[1] - .014, dist=12, incl=48, giro=0),
       dict(t=tJau + 1.4, u=VT[0], v=VT[1] - .005, dist=9.0, incl=47, giro=-6),
       dict(t=tTit + 1.2, u=VT[0] + .002, v=VT[1] - .004, dist=9.5, incl=46, giro=-10),
       dict(t=tTra - .4, u=VT[0], v=VT[1] - .012, dist=13, incl=46, giro=-4),
       dict(t=tCap, u=(ORG[0] + VT[0]) / 2, v=ORG[1] + .030, dist=17, incl=50, giro=-8),
       dict(t=tApa + .2, u=(ORG[0] + VT[0]) / 2, v=(ORG[1] + VT[1]) / 2, dist=21, incl=52, giro=-4),
       dict(t=q1, u=VT[0], v=VT[1] - .006, dist=11, incl=48, giro=2)]
toma("P14", q0, q1, c, cam, fondo="#2a1d12", sol=[-70, 34, -45], ambientacion=True,
     noche=[[q0, .05], [tTra, .05], [tTra + .6, .3], [q1, .3]],
     desenfoque=[[q0, 8], [q0 + .5, 6], [q1, 6]], focoRango=.16,
     estrella=["«Se enciende al crear el personaje» → un sello ámbar se enciende y el recién creado sube en él → principio 1",
               "«ni comerciar de ninguna forma» → una jaula ámbar se cierra alrededor del novato → principio 2",
               "«una vez apagado no se vuelve a encender» → «ACTIVO» se tacha y el sello parpadea y muere → principio 5"],
     anclas=dict(valle=[VT[0], VT[1], 1.2], orgrimmar=[ORG[0], ORG[1], 1.6]))

# =========================================================================================== P13 · «el JcJ solo si lo pides… o sin querer» (204,0 → 237,6)
# Voz: «Para que otro jugador te pueda atacar, tienes que escribir barra pe ve pe. Pero hay otra forma de marcarte, y esa es la
# peligrosa. / Si atacas a un personaje de la facción contraria controlado por el juego, un guardia o un vendedor, quedas marcado
# para el combate entre jugadores. / Un hechizo de área mal puesto junto a un campamento enemigo, y de pronto cualquiera de la
# otra facción puede venir a terminar tu partida. / En Hardcore no hay accidentes. Hay marcas que no viste.»
# Mapa M de Los Baldíos (español) alrededor de El Cruce: la flecha del jugador sube por el camino → la empalizada de El Cruce
# brota → «otra forma de marcarte» → tres anillos rojos se insinúan alrededor del campamento → golpea al guardia trol → el 1.er
# anillo se rompe («marcado») → hechizo de área junto a la empalizada → 2.º anillo roto → desde las torres lo MIRAN y salen
# los peones rojos de la otra facción → 3.er anillo roto, la flecha se apaga → «marcas que no viste» → grietas rojas.
BAL = "/videos/wow_hardcore_reglas/atlas/mapas/baldios_4k.jpg"     # mapa M de Los Baldíos (copia de wow_raros_20_50/atlas/papel)
CRU = (.513, .272)                                                   # El Cruce en el mapa M
TROL_G = "/videos/_kit_atlas3d/wx/npc/trol_ejecutor_furiarena.glb"
r0, r1 = 204.0, 237.6
lr = lambda x: round(x - r0, 3)                                      # claves que toma() NO pasa a local (aparece, cruza, estalla…)
GU = (CRU[0] - .001, CRU[1] + .024)                                  # guardia en la puerta S de la empalizada
PJ0, PJ1, PJ2 = (.478, .47), (GU[0] - .002, GU[1] + .014), (CRU[0] + .028, CRU[1] + .018)
c = [dict(tipo="mapa", textura=BAL, segs=96, relieve=0, falda="#100c08", gris=.16)]
c.append(dict(tipo="jugador_md1", ruta=[[lr(r0), *PJ0], [lr(214.7), *PJ1], [lr(223.6), *PJ1], [lr(224.9), *PJ2]], tam=2.2,
              t1=232.4, color="#ffd27a"))
c.append(dict(tipo="empalizada", ruta=disco(CRU[0], CRU[1], 1.7, n=24) + [disco(CRU[0], CRU[1], 1.7, n=24)[0]], paso=.32, alto=.75,
              grosor=.09, t0=206.9, dur=1.4, centro=list(CRU), inclina=12, fuego=lr(208.2), cadaFuego=5, semilla=11))
c.append(dict(tipo="avisos_md1", u=CRU[0], v=CRU[1], aparece=lr(209.8), op=[[209.8, 0], [210.2, .8]], ancho=.08, apaga=lr(236.0), semilla=4,
              anillos=[dict(r=2.0, t=lr(211.1), cruza=lr(221.4), color=ROJO), dict(r=2.6, t=lr(212.6), cruza=lr(227.4), color=ROJO),
                       dict(r=3.2, t=lr(213.2), cruza=lr(232.1), color=ROJO)]))
c.append(dict(tipo="modelo", gltf=TROL_G, u=GU[0], v=GU[1], alto=1.1, giro=-90, t0=206.9, entra="sube", mancha=.6, ancla="guardia",
              golpes=[215.3, 216.0, 216.7], anims=[[206.9, "Stand"], [207.6, "BattleRoar"], [209.4, "Ready1H"], [211.4, "ReadyAbility"],
                     [213.0, "Ready2H"], [215.3, "CombatWound"], [216.2, "Ready1H"], [217.0, "Attack1H"], [220.0, "BattleRoar"],
                     [222.0, "Attack2H"], [224.0, "Ready1H"], [226.0, "BattleRoar"], [228.4, "Attack1HPierce"], [231.0, "BattleRoar"],
                     [233.4, "Ready2HL"], [235.6, "BattleRoar"]]))
# «si atacas a un guardia» → una gota de luz roja cae sobre él (el golpe) · «quedas marcado» → el aviso (pergamino con lacre)
# vuela del guardia al jugador y sobre él se alza el estandarte rojo del JcJ
c.append(dict(tipo="gota", u=GU[0], v=GU[1], alto=5, t0=214.9, dur=.45, color=ROJO, tam=.35))
c.append(dict(tipo="pergamino", de=[GU[0], GU[1] - .002], a=[PJ1[0] + .002, PJ1[1]], t0=218.4, parte=lr(219.4), dur=1.4, dy=1.0,
              arco=1.2, tam=.7, t1=224.0))
c.append(dict(tipo="bandera", u=PJ1[0] + .004, v=PJ1[1] + .001, alto=1.3, color="#a3140c", orla="#1a0605", emblema="montana",
              emblemaColor="#1a0605", t0=221.4, t1=232.6, giro=0, ancla="marca_jcj"))
c.append(dict(tipo="aliento", de=list(PJ2), a=[CRU[0] + .012, CRU[1] + .006], barrido=22, t0=225.2, dur=1.4, ancho=26, dy=.3,
              color="#b58aff"))
c.append(dict(tipo="mirada", de=[CRU[0] + .004, CRU[1] - .004], a=list(PJ2), dyDe=2.6, dyA=.5, t0=228.8, dur=.6, t1=231.6, color=ROJO))
c.append(dict(tipo="peones", ruta=[[CRU[0] + .004, CRU[1] + .004], [PJ2[0] - .004, PJ2[1] - .002]], n=4, sep=.9, alto=1.0,
              color="#8e1b14", oro="#d8a63a", t0=229.2, marcha=[[229.6, 0], [232.0, 1]], ancla="horda"))
c.append(polvo(232.2, .9, u=PJ2[0], v=PJ2[1], radio=.006, n=40, trozos=4, tam=.35, vel=1.2, sube=1.0, vida=.9, color=ROJO, op=.9, semilla=133))
c.append(dict(tipo="frenesi_md1", u=PJ2[0], v=PJ2[1], ramas=9, largo=4.5, ancho=.2, crece=[[lr(234.8), 0], [lr(236.5), .65]],
              estalla=lr(236.8), color=ROJO, semilla=21, op=[[234.6, 0], [234.8, 1]]))
cam = [dict(t=r0, u=.49, v=.40, dist=34, incl=58, giro=-4),
       dict(t=208.6, u=CRU[0], v=CRU[1] + .03, dist=22, incl=54, giro=-2),
       dict(t=213.4, u=CRU[0], v=CRU[1] + .02, dist=20, incl=56, giro=3),
       dict(t=216.6, u=GU[0], v=GU[1] + .006, dist=11, incl=50, giro=6),
       dict(t=221.8, u=GU[0] + .004, v=GU[1] + .004, dist=13, incl=52, giro=2),
       dict(t=225.8, u=PJ2[0] - .004, v=PJ2[1] + .002, dist=12, incl=50, giro=-6),
       dict(t=230.6, u=(CRU[0] + PJ2[0]) / 2, v=CRU[1] + .02, dist=17, incl=55, giro=-3),
       dict(t=232.6, u=PJ2[0], v=PJ2[1] + .002, dist=11, incl=52, giro=-8),
       dict(t=r1, u=CRU[0] + .006, v=CRU[1] + .02, dist=25, incl=58, giro=-2)]
toma("P13", r0, r1, c, cam, fondo="#120d08", sol=[-70, 34, -45], ambientacion=True,
     noche=[[r0, .05], [224.0, .05], [226.0, .22], [r1, .25]],
     desenfoque=[[r0, 9], [r0 + .5, 6], [r1, 6]], focoRango=.16,
     estrella=["«otra forma de marcarte… la peligrosa» → tres anillos rojos se insinúan alrededor de El Cruce → principio 3",
               "«quedas marcado» → golpea al guardia y el primer anillo estalla en trozos → principio 2",
               "«cualquiera de la otra facción puede venir» → desde las torres lo miran y salen los peones rojos → principio 1"],
     anclas=dict(cruce=[CRU[0], CRU[1], 1.4], jugador=[PJ1[0], PJ1[1], 1.2], aoe=[PJ2[0], PJ2[1], 1.2]))

# =========================================================================================== P12 · Mak'gora: «quince duelos… nivel cuarenta» (273,6 → 300,5)
# Voz: «En la primera semana de aquel Hardcore, alguien ganó quince duelos seguidos. Y el personaje más alto que murió en uno era
# de nivel cuarenta. / Un nivel cuarenta. Semanas de juego, tiradas en un duelo por orgullo. / Si te retan y dudas, la respuesta
# es no. Nadie recuerda al que rechazó un duelo. Todos recuerdan al cuarenta que lo aceptó.»
# (Mak'gora = solo entre la MISMA facción: campeón orco vs «cuarenta» renegado, los dos de la Horda.)
# Mapa M de Orgrimmar (español), en el Circo de las Sombras: el campeón orco sube → 15 aros numerados I-XV alrededor del circo y
# la ficha salta de uno a otro (un duelo ganado cada salto) mientras él golpea → sube el «cuarenta», pelean, muere → una
# dos placas «MURIÓ A NIVEL 40» / «DUELOS GANADOS 15» se congelan y agrietan → el campeón señala y ruge («la respuesta es no») → el que rechazó se va caminando
# y se desvanece («nadie lo recuerda») → estandarte negro sobre el cuarenta («todos lo recuerdan»).
OGM = "/videos/wow_hardcore_reglas/atlas/mapas/orgrimmar_m.jpg"
_WX = "/videos/_kit_atlas3d/wx"
GATH_C, GRUNT_P, MORG = _WX + "/npc_ok/gath.glb", _WX + "/npc_ok/grunt_pelea.glb", _WX + "/npc/morganth.glb"
m0, m1 = 273.6, 300.5
lm = lambda x: round(x - m0, 3)
CS = (.462, .468)                                                    # Circo de las Sombras
CA, CU40 = (CS[0] - .009, CS[1]), (CS[0] + .009, CS[1] + .002)       # campeón y el «cuarenta»
import math as _m
AROS = [[round(CS[0] + .052 * _m.cos(2 * _m.pi * i / 15 - _m.pi / 2), 4), round(CS[1] + .07 * _m.sin(2 * _m.pi * i / 15 - _m.pi / 2), 4)]
        for i in range(15)]
c = [dict(tipo="mapa", textura=OGM, segs=64, relieve=0, falda="#100c08", gris=.12)]
c.append(dict(tipo="modelo", gltf=GATH_C, u=CA[0], v=CA[1], alto=1.9, giro=90, t0=275.6, entra="sube", mancha=.7, ancla="campeon",
              golpes=[277.4, 278.3, 280.0, 281.0, 282.0],
              anims=[[275.6, "Stand"], [276.3, "BattleRoar"], [277.2, "Attack1H"], [278.1, "Attack2H"], [279.1, "Ready1H"],
                     [279.8, "Attack1H"], [280.8, "Attack2H"], [281.8, "Attack1H"], [282.8, "EmoteCheer"], [285.0, "EmoteSalute"],
                     [287.6, "Ready1H"], [290.4, "EmotePoint"], [292.7, "EmoteRoar"], [294.6, "Ready1H"], [296.0, "BattleRoar"],
                     [297.6, "EmoteSalute"], [299.4, "Ready1H"]]))
c.append(dict(tipo="ruleta", puntos=AROS, numeros=["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII",
                                                   "XIII", "XIV", "XV"],
              radio=.55, color="#ffcc55", t0=276.8, cada=.08, tam=.7, seVa=True, t1=283.6, ancla="quince",
              camina=[[276.9 + .33 * i, *AROS[i]] for i in range(15)] + [[282.4, *AROS[14]]]))
c.append(dict(tipo="modelo", gltf=_WX + "/npc/ren1/scourgemale_hd.glb", u=CU40[0], v=CU40[1], alto=1.8, giro=-90, t0=279.3, entra="sube", mancha=.7,
              ancla="cuarenta",
              anims=[[279.3, "Ready1H"], [279.9, "Attack1H"], [280.5, "CombatWound"], [281.0, "Parry1H"], [281.6, "CombatWound"],
                     [282.2, "Attack1H"], [282.7, "Death", 1, False]]))
c.append(polvo(282.8, .8, u=CU40[0], v=CU40[1], radio=.004, n=30, trozos=3, tam=.3, vel=1.0, sube=.8, vida=.8, color="#c9b08a",
               op=.8, semilla=141))
c.append(dict(tipo="contador_hielo", u=CU40[0] - .014, v=CU40[1] - .004, dy=1.4, alto=1.0, sep=1.2, t0=284.2, t1=300.3,
              etiqueta="MURIÓ A NIVEL", tuyo=[[284.2, 40]], nombre="DUELOS GANADOS", fijo=15, lema="EN UNA SEMANA",
              congela=lm(287.1), grieta=lm(288.9), semilla=11))
# «Semanas de juego, tiradas» → un reloj de piedra tumbado junto al circo: sus cuatro tramos de niveles (1-10 … 31-40) se
# encienden uno tras otro (las semanas) y en «orgullo» la aguja se clava en el último con un golpe
c.append(dict(tipo="reloj_tramos", u=CS[0] + .03, v=CS[1] - .035, dy=.3, radio=2.4, t0=285.6, t1=290.6,
              sectores=[dict(texto="1-10", t=286.0, color="#d8a63a"), dict(texto="11-20", t=286.5, color="#d8a63a"),
                        dict(texto="21-30", t=287.1, color="#d8a63a"), dict(texto="31-40", t=287.7, color=ROJO)],
              fija=[3, 288.9], op=[[285.6, 0], [286.0, 1], [290.0, 1], [290.6, 0]]))
# «Si te retan…» → una flecha roja del campeón al que mira (el reto) · «…la respuesta es NO» → se corta con un golpe de polvo
c.append(dict(tipo="flecha", de=[CA[0] - .012, CA[1] - .004], a=[CS[0] - .03, CS[1] + .04], t0=290.4, dur=.9, color=ROJO, ancho=.25,
              arco=.08, dy=.3, op=[[290.4, 1], [293.0, 1], [293.4, 0]]))
c.append(polvo(293.2, .7, u=CS[0] - .015, v=CS[1] + .022, radio=.003, n=26, trozos=2, tam=.28, vel=1.0, sube=.6, vida=.7, color=ROJO,
               op=.85, semilla=147))
c.append(dict(tipo="modelo", gltf=GRUNT_P, u=CS[0] - .02, v=CS[1] + .03, alto=1.7, giro=200, t0=294.3, entra="sube", mancha=.5,
              ancla="rechazo", anims=[[294.3, "Stand"], [294.9, "Walk"]],
              camina=[[294.9, CS[0] - .02, CS[1] + .03], [297.8, CS[0] - .045, CS[1] + .062]],
              op=[[294.3, 1], [296.6, 1], [298.0, 0]], t1=298.1))
c.append(dict(tipo="bandera", u=CU40[0] + .006, v=CU40[1] - .004, alto=1.6, color="#1c1a1a", orla="#d8a63a", emblema="ojo",
              emblemaColor="#d8a63a", t0=297.4, giro=0, ancla="recuerdan"))
cam = [dict(t=m0, u=CS[0] + .02, v=CS[1] - .03, dist=30, incl=60, giro=4),
       dict(t=275.8, u=CS[0], v=CS[1] + .01, dist=15, incl=54, giro=0),
       dict(t=279.2, u=CS[0], v=CS[1] + .006, dist=12, incl=52, giro=-8),
       dict(t=282.8, u=CU40[0], v=CU40[1] + .004, dist=9, incl=50, giro=-14),
       dict(t=286.8, u=CS[0] + .022, v=CS[1] - .02, dist=13, incl=56, giro=8),
       dict(t=290.4, u=CA[0], v=CA[1] + .004, dist=9, incl=50, giro=14),
       dict(t=294.4, u=CS[0] - .016, v=CS[1] + .022, dist=13, incl=55, giro=6),
       dict(t=297.6, u=CU40[0], v=CU40[1] + .004, dist=10, incl=50, giro=-4),
       dict(t=m1, u=CS[0], v=CS[1] - .01, dist=24, incl=60, giro=0)]
toma("P12", m0, m1, c, cam, fondo="#120d08", sol=[-60, 40, -40], ambientacion=True,
     noche=[[m0, .06], [282.6, .06], [283.4, .2], [m1, .2]],
     desenfoque=[[m0, 9], [m0 + .5, 6], [m1, 6]], focoRango=.16,
     estrella=["«quince duelos seguidos» → 15 aros numerados alrededor del Circo de las Sombras y la ficha salta de uno a otro con cada golpe del campeón → principio 2",
               "«el más alto que murió era de nivel cuarenta» → dos placas: «MURIÓ A NIVEL 40» y «DUELOS GANADOS 15 · EN UNA SEMANA», que se congelan y se agrietan → principio 1",
               "«nadie recuerda al que rechazó» → el que se va caminando se desvanece → principio 3"],
     anclas=dict(circo=[CS[0], CS[1], 1.2], campeon=[CA[0], CA[1], 2.2], cuarenta=[CU40[0], CU40[1], 1.0]))

# =========================================================================================== P11 · «una entrada al día» (303,0 → 343,4)
# Voz: «Número once: cada mazmorra es una sola entrada al día, así que entra con el grupo correcto. / Por debajo del nivel sesenta,
# todas las mazmorras tienen un bloqueo de al menos veinticuatro horas. / Un jugador de nivel sesenta no puede entrar en una
# mazmorra de nivel bajo con jugadores que no lo sean. Y si en tu grupo va alguien de nivel muy alto, los enemigos dan una
# experiencia casi nula. / Se acabó repetir la misma mazmorra veinte veces, y también se acabó que un amigo de nivel alto te suba
# ahí dentro. Cada entrada cuenta, y una entrada mal hecha es un día perdido…»
# Mapa M de los Claros de Tirisfal (español) en el Monasterio Escarlata. (wow_16dic at_p6 ya usó el portón + rastreador de
# entradas: aquí NO.) Celda de hierro que brota y se abre («entra») → decreto del bloqueo con sello «24 h» → el «sesenta»
# (Bolvar) camina a la celda y rebota con su «No» + letrero → balanza de XP que se hunde de un lado → 20 latidos (las 20
# repeticiones) que se apagan → el sesenta vuelve, niega → estandarte negro: «un día perdido».
TIR = "/videos/wow_hardcore_reglas/atlas/mapas/tirisfal_4k.jpg"
BOLV = _WX + "/npc_ok/bolvar.glb"
k0, k1 = 303.0, 343.4
lk = lambda x: round(x - k0, 3)
MON = (.844, .325)                                                   # Monasterio Escarlata en el mapa M
PC = (MON[0] - .004, MON[1] + .02)                                   # la celda, al pie del icono
B0, B1 = (PC[0] - .045, PC[1] + .03), (PC[0] - .008, PC[1] + .006)
c = [dict(tipo="mapa", textura=TIR, segs=64, relieve=0, falda="#0b0d0a", gris=.16)]
c.append(dict(tipo="puerta_celda", u=PC[0], v=PC[1], giro=-15, ancho=1.3, alto=2.0, t0=304.6, abre=308.6, brillo=1.4, ancla="celda"))
c.append(dict(tipo="decreto", u=PC[0] - .03, v=PC[1] - .004, dy=.2, ancho=3.0, alto=2.6, inclina=70, giro=0, titulo="Bloqueo",   # a la IZQ.: la derecha es del panel 2D de 24 h
              lineas=[], firma="",   # 17-dic: las líneas salían de ~6 px → fuera; el panel 2D de 24 h del director las cuenta
              sello=dict(t=lk(315.6), texto="24 h", color=ROJO), t0=310.9, t1=317.6, ancla="bloqueo"))
c.append(dict(tipo="modelo", gltf=BOLV, u=B0[0], v=B0[1], alto=1.9, giro=60, t0=316.6, entra="sube", mancha=.6, ancla="sesenta",
              anims=[[316.6, "EmoteTalk"], [318.4, "Walk"], [320.3, "EmoteNo"], [321.4, "Walk"], [322.6, "EmoteTalkExclamation"],
                     [324.6, "Ready1H"], [326.6, "EmotePoint"], [328.6, "Stand"]],
              camina=[[318.4, *B0], [320.2, *B1], [320.3, *B1], [321.4, *B1], [322.5, B1[0] - .014, B1[1] + .012]],
              op=[[316.6, 1], [330.2, 1], [330.8, 0]], t1=330.9))
c.append(dict(tipo="letrero", u=B1[0] - .004, v=B1[1] + .008, dy=2.4, texto="Nivel 60", sub="no entra con niveles bajos",
              t0=320.5, t1=324.2))
c.append(dict(tipo="balanza_monedas", u=PC[0] + .03, v=PC[1] + .012, dy=0, ancho=3.2, t0=324.6, t1=330.8,
              lados=[dict(valor=40, texto="XP: grupo parejo", t=lk(325.0)), dict(valor=2, texto="XP: con un nivel alto", t=lk(327.6))],
              veces=["CASI NULA", lk(329.2)]))
c.append(dict(tipo="latido_t6", de=[PC[0] - .05, PC[1] + .045], a=[PC[0] + .05, PC[1] + .045], t0=331.1, dur=1.4, t=331.6,
              paso=.1, cada=1.2, latidos=20, alto=1.0, color="#ffcc55", t1=334.6))
c.append(dict(tipo="modelo", gltf=BOLV, u=B0[0], v=B0[1], alto=1.9, giro=60, t0=335.3, entra="sube", mancha=.6,
              vuelve="el mismo nivel 60 de la frase anterior: ahora es el amigo que te sube", ancla="amigo",
              anims=[[335.3, "Walk"], [337.0, "EmoteNo"], [338.6, "Stand"], [339.6, "EmoteTalk"], [341.4, "Ready1H"]],
              camina=[[335.4, *B0], [337.0, *B1]], op=[[335.3, 1], [342.2, 1], [342.9, 0]]))
c.append(dict(tipo="bandera", u=PC[0] + .008, v=PC[1] + .004, alto=1.7, color="#141414", orla="#8a8a8a", emblema="ojo",
              emblemaColor="#c9c9c9", t0=339.7, giro=0, ancla="dia_perdido"))
cam = [dict(t=k0, u=MON[0] - .06, v=MON[1] + .06, dist=30, incl=60, giro=-6),
       dict(t=305.4, u=PC[0], v=PC[1] + .008, dist=11, incl=50, giro=-10),
       dict(t=310.6, u=PC[0] - .021, v=PC[1] + .006, dist=13, incl=52, giro=4),     # 17-dic: el decreto pasó a la izq.
       dict(t=314.6, u=PC[0] - .020, v=PC[1] + .003, dist=11, incl=50, giro=8),
       dict(t=318.6, u=(B0[0] + B1[0]) / 2, v=B1[1] + .01, dist=13, incl=53, giro=-4),
       dict(t=322.4, u=B1[0], v=B1[1] + .008, dist=10, incl=50, giro=-12),
       dict(t=325.4, u=PC[0] + .026, v=PC[1] + .016, dist=12, incl=52, giro=6),
       dict(t=331.4, u=PC[0], v=PC[1] + .05, dist=14, incl=56, giro=0),
       dict(t=336.0, u=(B0[0] + B1[0]) / 2, v=B1[1] + .01, dist=12, incl=52, giro=10),
       dict(t=341.4, u=PC[0] + .004, v=PC[1] + .008, dist=10, incl=50, giro=2),
       dict(t=k1, u=MON[0] - .02, v=MON[1] + .03, dist=22, incl=58, giro=-2)]
toma("P11", k0, k1, c, cam, fondo="#0b0d0a", sol=[-55, 42, -38], ambientacion=True,
     noche=[[k0, .05], [338.4, .05], [339.4, .22], [k1, .24]],
     desenfoque=[[k0, 9], [k0 + .5, 6], [k1, 6]], focoRango=.16,
     estrella=["«una sola entrada al día… entra» → una celda de hierro brota al pie del Monasterio y se abre → principio 2",
               "«experiencia casi nula» → la balanza se hunde del lado del grupo parejo y el otro platillo queda vacío → principio 1",
               "«repetir veinte veces… se acabó» → veinte latidos se encienden uno a uno y se apagan de golpe → principio 3"],
     anclas=dict(monasterio=[MON[0], MON[1], 1.2], celda=[PC[0], PC[1], 2.2], sesenta=[B1[0], B1[1], 2.2]))

# =========================================================================================== P10 · «huye hacia el borde de su zona» (392,9 → 434,2)
# Voz: «Número diez: si huyes, huye hacia el borde de la zona del enemigo. / Esta versión del juego trae una regla nueva…: la
# mayoría de los enemigos vuelven a su zona cuando sales de ella. / Antes, un bicho podía perseguirte medio mapa y arrastrar a
# todos los que encontraba por el camino. / Ahora la huida tiene una meta: salir de su zona. Antes de pelear, mira por dónde vas
# a salir y hacia dónde vas a correr. / Y no huyas hacia lo que no has limpiado… es cambiar de muerte.»
# Mapa M de Mil Agujas (español): el borde con Los Baldíos (El Gran Elevador) se enciende → un humano (Morganth) pelea con un escórpido y
# huye con pisadas hacia el borde; el escórpido lo persigue y AL CRUZAR la raya se para y vuelve → «antes»: tres buitres
# y otro escórpido en sepia lo siguen medio mapa (el tren) → «meta» = una X de tinta en la salida → flecha del combate a la X
# → «lo que no has limpiado» = ojos amarillos de un campamento en el otro camino → se apagan los ojos y estalla polvo rojo.
MAG = "/videos/wow_hardcore_reglas/atlas/mapas/mil_agujas.jpg"
RENEG_H = _WX + "/npc/ren1/scourgemale_hd.glb"
ESCORP = _WX + "/creature/scorpion/scorpionskinyellow.glb"
BUITRE = _WX + "/creature/carrionbird/carrionbirdskin.glb"
h0, h1 = 392.9, 433.6
lh = lambda x: round(x - h0, 3)
ELEV = (.335, .212)                                                  # El Gran Elevador (borde con Los Baldíos)
BORDE = [[.262, .176], [.30, .196], [.335, .21], [.37, .222], [.40, .236]]
PEL = (.385, .30)                                                    # donde pelea
FUERA = (.33, .195)                                                  # ya fuera de la zona, junto al elevador
CAMPO = (.43, .25)                                                   # campamento sin limpiar, en el otro camino
c = [dict(tipo="mapa", textura=MAG, segs=64, relieve=0, falda="#140d07", gris=.14)]
c.append(dict(tipo="ruta", ruta=BORDE, t0=395.6, dur=1.4, color="#ffcc55", ancho=.22, op=[[395.6, 1], [432.0, 1], [432.8, .4]]))
c.append(dict(tipo="modelo", gltf=MORG, u=PEL[0] - .006, v=PEL[1] - .004, alto=1.5, giro=150, t0=398.6, entra="sube", mancha=.6,
              ancla="renegado",
              anims=[[398.6, "Ready1H"], [399.2, "Attack1H"], [400.4, "CombatWound"], [401.0, "Attack1H"], [402.2, "Run"],
                     [405.8, "Stand"], [406.4, "EmoteNo"], [408.2, "BattleRoar"], [410.4, "EmoteNo"], [412.6, "BattleRoar"],
                     [414.8, "EmoteNo"], [416.4, "BattleRoar"], [418.6, "Ready1H"],
                     [421.0, "Attack1H"], [422.6, "Run"], [425.0, "Stand"], [426.6, "EmoteNo"], [428.4, "BattleRoar"],
                     [430.4, "EmoteNo"], [432.0, "BattleRoar"]],
              camina=[[402.2, PEL[0] - .006, PEL[1] - .004], [405.8, *FUERA], [420.8, *FUERA], [421.0, PEL[0] - .004, PEL[1] - .006],
                      [422.6, PEL[0] - .004, PEL[1] - .006], [425.0, FUERA[0] + .006, FUERA[1] + .004]]))
c.append(dict(tipo="modelo", gltf=ESCORP, u=PEL[0] + .006, v=PEL[1] + .004, alto=1.0, giro=-30, t0=398.8, entra="sube", mancha=.6,
              ancla="escorpido",
              anims=[[398.8, "ReadyUnarmed"], [399.6, "AttackUnarmed"], [400.8, "AttackUnarmed"], [402.4, "Run"], [405.4, "Stand"],
                     [406.0, "Walk"], [420.4, "ReadyUnarmed"], [421.0, "AttackUnarmed"], [422.6, "Run"],
                     [424.6, "Walk"]],
              camina=[[402.4, PEL[0] + .006, PEL[1] + .004], [405.3, .345, .232], [406.0, .345, .232], [408.4, PEL[0] + .004, PEL[1]],
                      [411.4, PEL[0] + .012, PEL[1] + .01], [414.4, PEL[0] + .004, PEL[1]], [417.4, PEL[0] + .012, PEL[1] + .01],
                      [420.4, PEL[0] + .004, PEL[1]], [422.6, PEL[0] + .004, PEL[1]], [424.5, .343, .23], [426.4, PEL[0] + .006, PEL[1] + .004]],
              op=[[398.8, 1], [426.4, 1], [427.0, 0]], t1=427.1))
c.append(dict(tipo="huellas_by", puntos=[[PEL[0] - .006, PEL[1] - .004], [.36, .25], list(FUERA)], t0=402.2, dur=3.6, paso=.006,
              tam=.4, color="#9fd0ff", op=[[402.2, 1], [414.0, 1], [415.0, 0]]))
# «Antes…» — el tren: tres buitres FANTASMA (el pasado) cruzan la raya y siguen medio mapa
for i, d in enumerate([0, .008, .016]):
    c.append(dict(tipo="modelo", gltf=BUITRE, u=PEL[0] + .02 + d, v=PEL[1] + .02 + d, alto=1.0, giro=-40, t0=409.6 + .35 * i,
                  entra="sube", mancha=.3, fantasma=True, anims=[[409.6, "Run"]],
                  camina=[[409.9 + .35 * i, PEL[0] + .02 + d, PEL[1] + .02 + d], [414.6, .25 + d, .16 + d * .5]],
                  op=[[409.6, .8], [414.4, .8], [415.2, 0]], t1=415.3))
c.append(dict(tipo="equis_tesoro", marcas=[dict(u=ELEV[0] - .004, v=ELEV[1] - .006, t=lh(415.9), tam=1.6)], tam=1.6, ancho=.3,
              dur=.4, color="#b3170e", foco=dict(i=0, t=lh(417.6), escala=1.5, late=1.1), t1=426.4, semilla=7))
c.append(dict(tipo="flecha", de=[PEL[0], PEL[1] - .006], a=[ELEV[0] + .004, ELEV[1] + .004], t0=420.8, dur=1.0, color="#ffcc55",
              ancho=.25, arco=.08, dy=.3, op=[[420.8, 1], [424.8, 1], [425.2, 0]]))
c.append(dict(tipo="ojos", u=CAMPO[0], v=CAMPO[1], n=6, radio=1.6, tam=.4, alto=1.0, color="#ffcc33", t0=425.9, op=[[425.9, 1], [431.4, 1], [432.0, 0]]))
c.append(dict(tipo="bandera", u=CAMPO[0] + .006, v=CAMPO[1] - .002, alto=1.5, color="#8e1b14", orla="#1a0605", emblema="ojo",
              emblemaColor="#1a0605", t0=429.8, giro=0, ancla="otra_muerte"))
c.append(polvo(431.6, .9, u=CAMPO[0], v=CAMPO[1], radio=.006, n=40, trozos=4, tam=.35, vel=1.2, sube=1.0, vida=.9, color=ROJO, op=.9,
               semilla=151))
cam = [dict(t=h0, u=.34, v=.30, dist=32, incl=60, giro=-8),
       dict(t=396.4, u=ELEV[0], v=ELEV[1] + .02, dist=18, incl=55, giro=-4),
       dict(t=399.4, u=PEL[0], v=PEL[1] + .004, dist=11, incl=50, giro=6),
       dict(t=403.8, u=.36, v=.26, dist=15, incl=53, giro=-2),
       dict(t=407.4, u=.345, v=.23, dist=11, incl=50, giro=-10),
       dict(t=411.4, u=.33, v=.24, dist=22, incl=58, giro=-4),
       dict(t=416.4, u=ELEV[0], v=ELEV[1] + .01, dist=12, incl=52, giro=4),
       dict(t=421.6, u=.36, v=.26, dist=15, incl=54, giro=10),
       dict(t=426.4, u=(CAMPO[0] + FUERA[0]) / 2, v=.24, dist=16, incl=55, giro=2),
       dict(t=430.4, u=CAMPO[0], v=CAMPO[1] + .006, dist=11, incl=50, giro=-6),
       dict(t=h1, u=.36, v=.26, dist=26, incl=60, giro=0)]
toma("P10", h0, h1, c, cam, fondo="#140d07", sol=[-65, 38, -42], ambientacion=True,
     noche=[[h0, .04], [428.8, .04], [429.8, .2], [h1, .22]],
     desenfoque=[[h0, 9], [h0 + .5, 6], [h1, 6]], focoRango=.16,
     estrella=["«vuelven a su zona cuando sales de ella» → el escórpido llega a la raya encendida, se frena en seco y se vuelve → principio 1",
               "«arrastrar a todos los que encontraba» → un tren en sepia (escórpido y tres buitres) cruza la raya y sigue medio mapa → principio 3",
               "«la huida tiene una meta» → una X de tinta se pinta en El Gran Elevador y late → principio 2"],
     anclas=dict(borde=[ELEV[0], ELEV[1], 1.0], renegado=[FUERA[0], FUERA[1], 1.8], campamento=[CAMPO[0], CAMPO[1], 1.2]))

# =========================================================================================== P9 · «nunca entres a una cueva sin saber cómo sales» (478,4 → 511,4)
# Voz: «Número nueve: nunca entres a una cueva sin saber cómo sales. / En las cuevas los enemigos reaparecen detrás de ti, y la
# salida que despejaste hace diez minutos ya no está despejada. / La tercera causa de muerte de aquel Hardcore fue el esbirro
# abisario de una cueva de Durotar, la que se llama Aquelarre del Filo Ardiente, con casi cuarenta y cinco mil personajes. /
# Una cueva de nivel diez. En la zona de inicio de los orcos y los trols.»
# Mapa M de Durotar (español), Valle de los Retos. El Aquelarre (Burning Blade Coven) = icono de cueva del mapa M (~42, 68).
# Boca de la cueva + su túnel en RAYOS X hasta el fondo → tres esbirros abisarios brotan DETRÁS (en el túnel) → estandarte
# rojo en la boca («ya no está despejada») → rastros de jugadores entran y se apagan uno a uno con su X (ninguno sale) →
# flecha desde el Valle de los Retos a la cueva → la ruta del valle a la cueva («zona de inicio»).
DUR = "/videos/wow_hardcore_reglas/atlas/mapas/durotar_m.jpg"
VWP = "/videos/wow_hardcore_reglas/atlas/img/esbirro_abisario.png"
n0, n1 = 478.4, 511.4
ln = lambda x: round(x - n0, 3)
COV = (.419, .68)                                                    # boca del Aquelarre del Filo Ardiente
TUN = [list(COV), [.41, .66], [.424, .642], [.442, .65]]             # el túnel bajo la roca
VAL = (.45, .59)                                                     # Valle de los Retos (rótulo del mapa)
c = [dict(tipo="mapa", textura=DUR, segs=64, relieve=0, falda="#140b06", gris=.14)]
c.append(dict(tipo="cueva", t0=480.8, color="#8fd0ff",
              boca=dict(u=COV[0], v=COV[1], dt=0, dur=.8, ancho=.8, giro=0, nieve=False, semilla=5),
              tunel=dict(ruta=TUN, dt=.6, dur=2.2, hondo=.3, ancho=.22),
              runa=dict(u=TUN[-1][0], v=TUN[-1][1], dt=2.6, dur=.6, radio=.5, pulsos=[.2, 1.0], semilla=3),
              op=[[480.8, 1], [492.4, 1], [493.4, .5]]))
c.append(dict(tipo="figuras_nv", imagen=VWP, puntos=[[COV[0] - .012, COV[1] + .02, ln(485.4)], [COV[0] + .004, COV[1] + .026, ln(485.9)],
                                                     [COV[0] + .018, COV[1] + .018, ln(486.6)]],
              alto=2.6, elegido=-1, color="#8a7dff", t0=485.4, op=[[485.4, 1], [492.0, 1], [492.8, 0]]))
c.append(dict(tipo="bandera", u=COV[0] + .014, v=COV[1] + .006, alto=1.6, color="#8e1b14", orla="#1a0605", emblema="ojo",
              emblemaColor="#1a0605", t0=490.0, t1=495.0, giro=0, ancla="salida"))
c.append(dict(tipo="rastros_nv", a=list(COV), fondo=TUN[1:], n=14, llegan=0, fuera=14, desde=.06, arco=[1.4, 2.8], t0=494.0,
              color="#ffd27a", semilla=9, ancla="rastros"))
c.append(dict(tipo="ruta", ruta=[[VAL[0] + .01, VAL[1] - .01], [.44, .63], [COV[0] + .006, COV[1] - .01]], t0=499.4, dur=1.0,
              color="#d8a63a", ancho=.14, guion=True, op=[[499.4, 1], [504.4, 1], [504.8, 0]]))
c.append(dict(tipo="bandera", u=COV[0] - .016, v=COV[1] + .006, alto=1.5, color="#2a2a2a", orla="#d8a63a", emblema="ojo",
              emblemaColor="#d8a63a", t0=504.2, giro=0, ancla="nivel_diez"))
c.append(dict(tipo="ruta", ruta=[[VAL[0] - .004, VAL[1] + .01], [.43, .63], [COV[0] + .002, COV[1] - .006]], t0=508.6, dur=1.2,
              color="#ffcc55", ancho=.16, op=[[508.6, 1], [511.0, 1]]))
cam = [dict(t=n0, u=.44, v=.50, dist=32, incl=60, giro=-4),
       dict(t=481.2, u=COV[0] + .01, v=COV[1] + .01, dist=17, incl=52, giro=-8),
       dict(t=485.0, u=COV[0] + .004, v=COV[1] + .02, dist=16, incl=50, giro=6),
       dict(t=489.6, u=COV[0] + .006, v=COV[1] + .012, dist=15, incl=50, giro=-4),
       dict(t=493.8, u=COV[0] + .006, v=COV[1] + .01, dist=17, incl=54, giro=8),
       dict(t=499.0, u=(VAL[0] + COV[0]) / 2, v=(VAL[1] + COV[1]) / 2 + .01, dist=17, incl=56, giro=2),
       dict(t=505.4, u=COV[0], v=COV[1] + .01, dist=15, incl=50, giro=-6),
       dict(t=n1, u=VAL[0] - .01, v=.63, dist=22, incl=58, giro=0)]
toma("P9", n0, n1, c, cam, fondo="#140b06", sol=[-60, 40, -40], ambientacion=True,
     noche=[[n0, .05], [484.6, .05], [485.6, .22], [n1, .18]],
     desenfoque=[[n0, 9], [n0 + .5, 6], [n1, 6]], focoRango=.16,
     estrella=["«nunca entres a una cueva sin saber cómo sales» → la cueva se abre en rayos X y se ve su único túnel → principio 2",
               "«reaparecen detrás de ti» → tres esbirros abisarios brotan en el túnel, a la espalda → principio 1",
               "«casi cuarenta y cinco mil personajes» → los rastros de jugadores entran y se apagan uno a uno, ninguno sale → principio 3"],
     anclas=dict(cueva=[COV[0], COV[1], 1.4], valle=[VAL[0], VAL[1], 1.0], cifra=[COV[0] + .02, COV[1] - .01, 2.4]))

# =========================================================================================== P6 · «los élites que patrullan» (755,0 → 784,9 global)
# Voz (p6_1 → p6_3): «Hogger, el gnoll de Elwynn, es un élite de nivel once. Se recomienda ir a por él con dos o tres
# jugadores, o volver cuando tengas catorce. / En el Bosque de Argénteos, el Hijo de Arugal, otro élite, mató a más de siete
# mil personajes. / Y en el Bosque del Ocaso hay dos élites de nivel treinta y cinco que caminan por los caminos: Mor'Ladim y
# Tiritas. Cada uno, más de dos mil muertos.»  Anclas: «Hogger» 755,4 · «dos o tres» 761,3 · «catorce» 764,5 · «Argénteos»
# 766,3 · «Hijo de Arugal» 767,6 · «mató» 769,7 · «Ocaso» 774,0 · «dos élites» 774,9 · «caminan» 777,2 · «Mor'Ladim» 778,5 ·
# «Tiritas» 780,1 · «dos mil muertos» 783,1.  Todo sobre el MAPA DEL MUNDO (sin losa: el Ocaso ya subió en P15).
# Hogger = modelo gnoll del juego que patrulla el SO de Elwynn (su campamento: mapa de zona ≈ 25, 78); «dos o tres jugadores»
# → tres fichas 1-2-3 se levantan a su alrededor y se hunden en «catorce»; paneo al N → el Hijo de Arugal (sin modelo de
# huargen exportado) = ZARPAS que bajan por el camino de Argénteos y, en «mató», ESQUELETOS caen a lo largo de su rastro;
# paneo al S → el Ocaso: la ronda de Mor'Ladim (lazo rojo en Cerro del Cuervo) y el camino de Tiritas hasta Villa Oscura
# (raya roja) se dibujan; «Tiritas» → su foto del juego cae como lámina junto a Villa Oscura; la cámara vuelve al mundo.
GNOLL = "/videos/_kit_atlas3d/wx/creature/gnoll/gnoll_redridgegnollwhelpskin.glb"
TIRITAS = "/videos/wow_hardcore_reglas/atlas/img/tiritas.png"           # captura del juego (wow_curiosidades_reinos_este)
s0, s1 = 755.0, 784.9
ls = lambda x: round(x - s0, 3)                                           # items[].t no los convierte toma()
HG = [(.7180, .6440), (.7215, .6462), (.7255, .6470), (.7290, .6455), (.7255, .6432), (.7212, .6428)]
RH = (.7205, .6843); DS = (.7540, .6865)                                  # Cerro del Cuervo · Villa Oscura
ARU = [[.6840, .3660], [.6862, .3780], [.6838, .3900], [.6866, .4020], [.6850, .4130]]
c = [dict(tipo="mapa", textura=MUNDO, segs=160, relieve=0, falda=False, gris=.3, tinte="#e0b070", tinteK=.2)]
# --- Hogger: sube del mapa y patrulla su campamento sin parar (Walk), con un golpe al aire en «élite»
c.append(dict(tipo="modelo", gltf=GNOLL, u=HG[0][0], v=HG[0][1], alto=1.25, giro=-60, t0=755.4, entra="sube", mancha=.5, ancla="hogger",
              camina=[[755.9, *HG[0]], [757.6, *HG[1]], [759.0, *HG[1]], [760.8, *HG[2]], [762.6, *HG[3]], [764.4, *HG[4]], [766.4, *HG[5]]],
              anims=[[755.4, "Stand"], [755.9, "Walk", .9], [757.6, "Attack2H"], [759.0, "Walk", .9]],
              op=[[766.0, 1], [766.6, 0]], t1=766.7))
c.append(polvo(755.45, .9, u=HG[0][0], v=HG[0][1], radio=.006, n=30, trozos=4, tam=.5, vel=.9, sube=1.0, color="#6e5a40", op=.6, semilla=61))
# «dos o tres jugadores» → fichas 1, 2, 3 de pie alrededor de él; «catorce» → se hunden
c.append(dict(tipo="fichas_pie_cw", color="#ffd36a", alto=1.1, tam=.8, t0=761.2, t1=764.6,
              items=[dict(u=.7232, v=.6505, n=1, t=ls(761.2)), dict(u=.7272, v=.6500, n=2, t=ls(761.5)),
                     dict(u=.7300, v=.6485, n=3, t=ls(761.9))], op=[[761.0, 1], [764.6, 1], [765.4, 0]]))
# --- el Hijo de Arugal: un rastro de zarpas baja por el camino de Argénteos; en «mató» caen esqueletos a lo largo
c.append(dict(tipo="zarpas", ruta=ARU, t0=766.9, dur=4.2, paso=1.0, tam=1.1, color="#6a0d08", opMax=.9,
              op=[[767.6, 1], [772.6, 1], [773.6, 0]]))
c.append(dict(tipo="esqueletos_t7", puntos=[[.6828, .3740, 20], [.6880, .3810, -40], [.6822, .3870, 70], [.6878, .3955, 10],
                                             [.6830, .4050, -60], [.6885, .4090, 35], [.6845, .3990, 120]],
              t0=769.7, dur=1.3, tam=1.0, color="#eadfc8", contorno="#2a1a10", golpe=.3, op=[[769.7, 1], [772.6, 1], [773.6, 0]]))
# --- el Ocaso: la ronda de Mor'Ladim y el camino de Tiritas se dibujan en rojo
LAZO = [[.7160, .6800], [.7240, .6790], [.7270, .6860], [.7210, .6910], [.7150, .6870], [.7160, .6800]]
CAMT = [[.7225, .6885], [.7320, .6900], [.7420, .6890], [.7500, .6870], [DS[0], DS[1]]]
c.append(dict(tipo="ruta", ruta=LAZO, t0=774.9, dur=2.2, color=ROJO, ancho=.13, guion=.35, hueco=.2, punta=False, op=[[774.9, 1], [784.0, 1], [784.9, .4]]))
c.append(dict(tipo="ruta", ruta=CAMT, t0=777.2, dur=2.4, color=ROJO, ancho=.13, guion=.35, hueco=.2, punta=False,
              op=[[777.2, 1], [784.0, 1], [784.9, .4]]))
# «Tiritas» → su captura del juego cae como lámina junto a Villa Oscura
c.append(dict(tipo="lamina", imagen=TIRITAS, u=DS[0] + .006, v=DS[1] + .017, ancho=2.4, giro=0, t0=780.1, dur=.9, alto=6, dy=.3,
              borde="#3a0a06", ancla="tiritas"))
# una sola entrada (acerca a Hogger) y una sola salida (aleja y viaja alta por el mapa): sin vaivén (P12 ya lo hace)
cam = [dict(t=s0, u=.7230, v=.6480, dist=22, incl=52, giro=-4),
       dict(t=756.4, u=.7200, v=.6462, dist=9, incl=40, giro=-8),
       dict(t=760.8, u=.7245, v=.6470, dist=9.5, incl=42, giro=-2),
       dict(t=764.4, u=.7260, v=.6475, dist=11, incl=46, giro=2),
       dict(t=766.0, u=.7000, v=.4900, dist=24, incl=54, giro=2),
       dict(t=767.6, u=.6855, v=.3880, dist=14, incl=50, giro=4),
       dict(t=772.8, u=.6858, v=.3940, dist=13.5, incl=48, giro=8),
       dict(t=774.9, u=.7300, v=.6800, dist=13.5, incl=50, giro=2),
       dict(t=777.6, u=.7290, v=.6855, dist=12.5, incl=48, giro=-2),
       dict(t=780.0, u=.7400, v=.6880, dist=12.5, incl=47, giro=4),
       dict(t=783.4, u=.7420, v=.6880, dist=13, incl=48, giro=6),
       dict(t=s1, u=.7300, v=.6650, dist=30, incl=55, giro=0)]
toma("P6", s0, s1, c, cam, fondo="#2a2018", sol=[-55, 55, -35], ambientacion=True,
     noche=[[s0, .05], [773.0, .05], [776.0, .18], [s1, .12]],
     desenfoque=[[s0, 8], [s0 + .5, 6], [765.0, 6], [765.9, 9], [767.4, 6], [774.6, 9], [776.0, 6], [s1, 7]], focoRango=.16,
     estrella=["«Hogger… élite de nivel once… con dos o tres jugadores» → el gnoll patrulla su campamento y tres fichas se levantan a su lado → principio 1",
               "«el Hijo de Arugal… mató a más de siete mil» → un rastro de zarpas baja por Argénteos y caen esqueletos en su camino → principio 2",
               "«caminan por los caminos: Mor'Ladim y Tiritas» → sus rondas se dibujan en rojo por el Ocaso hasta Villa Oscura → principio 3"],
     anclas=dict(hogger=[HG[1][0], HG[1][1], 1.8], arugal=[ARU[2][0], ARU[2][1], 1.2], morladim=[RH[0], RH[1] - .004, 1.2],
                 tiritas=[DS[0] + .006, DS[1] + .017, 1.4], cifra_ocaso=[.7380, .6800, 2.0]))

json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("total", round(sum(b - a for a, b in LISTA.values()), 2), "s")
