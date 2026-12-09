# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de tes_tesoros_escondidos (9-dic-2026): «15 tesoros ESCONDIDOS de Skyrim que NUNCA encontraste».
Todo en SEGUNDOS GLOBALES anclado a las palabras de la voz (../timeline.json, tiempos absolutos de Whisper);
`toma()` lo pasa a tiempo local (también marcas[].t, foco.t y apaga.t de equis_tesoro y las claves de peones/luz).
Papel = mapa ORIGINAL de Skyrim de UESP ×4 (el de _atlas_tamriel: el skyrim.jpg del video es idéntico, mismo md5).
Puntos = coords.json (gamemap de UESP + afín local sobre los 9 escudos de capital, atlas/coords.py).
Losas = comarcas.json (contornos de las fronteras rojas del propio mapa, atlas/comarcas.py).
Skyrim no tiene exportador (pedido_exports.md): nada de mundo real ni modelos; figuras = láminas/pegatinas.
  python videos/tes_tesoros_escondidos/atlas/tomas.py   → atlas/tomas/*.json + atlas/tomas/_lista.json
  python nucleo/atlas3d/turno.py --yo tes_tesoros_escondidos "python nucleo/atlas3d/render.py \
      videos/tes_tesoros_escondidos/atlas/tomas/<n>.json videos/tes_tesoros_escondidos/atlas/render/<n>.mp4"
Formas por toma (U19/R58: ninguna se repite): atlas/formas_3d.md.
"""
import json
import math
import os
import re
import sys
import unicodedata

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
W_, H_ = 1920, 1080
MAPA8K = "/videos/_atlas_tamriel/mapas/skyrim_8k.jpg"
PEG = "/videos/tes_tesoros_escondidos/pegatinas"
GIRO_MAX = 35
SOL = [-40, 70, -30]

# ------------------------------------------------------------------ voz: palabras con su segundo ABSOLUTO
TL = json.load(open(os.path.join(V, "timeline.json"), encoding="utf-8"))
FRASES = {f["key"]: f for e in TL["escenas"] for f in e["frases"]}


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def W(key, pal, n=0):
    """segundo GLOBAL en que empieza la n-ésima palabra de la frase `key` que empieza por `pal` (sin acentos)."""
    p = _n(pal)
    hits = [w["s"] for w in FRASES[key]["words"] if _n(w["w"]).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"{key}: no está «{pal}» (n={n})")
    return round(hits[n], 3)


def F(key):
    return FRASES[key]["t0"]


def E(key):
    return FRASES[key]["t1"]


# ------------------------------------------------------------------ lugares
CO = json.load(open(os.path.join(AQUI, "coords.json"), encoding="utf-8"))
COM = json.load(open(os.path.join(AQUI, "comarcas.json"), encoding="utf-8"))


# pueblos y ciudades: el ícono DIBUJADO del papel (lo que ve el espectador), no la coordenada calculada (rev/gruta_falk.jpg)
DIBUJO = {"falkreath": [.4228, .7700], "helgen": [.5240, .7420], "riverwood": [.5325, .6500],
          "riften": [.877, .787], "puente": [.2555, .274]}          # rev/g_riften.jpg, rev/g_cuatro.jpg
# Gruta del Hombre Hinchado: el cálculo de UESP cae ENCIMA de la frontera dibujada; en el juego es de Falkreath → 1 % al sur
AJUSTE = {"gruta": [.4125, .6285],
          # 9-dic: el cálculo de UESP las deja en la raya o fuera de su comarca dibujada (rev/bordes_4.jpg); at_gancho
          # se renderizó con las de antes (diferencia < .02)
          "hags": [.2085, .287], "mina": [.922, .762], "ironbind": [.645, .328]}


def U(nombre):
    if nombre in DIBUJO or nombre in AJUSTE:
        return list((DIBUJO | AJUSTE)[nombre])
    return [round(CO[nombre][0], 4), round(CO[nombre][1], 4)]


def dentro(pol, u, v):
    d = False
    for i in range(len(pol)):
        (ua, va), (ub, vb) = pol[i], pol[i - 1]
        if (va > v) != (vb > v) and u < (ub - ua) * (v - va) / (vb - va) + ua:
            d = not d
    return d


# dónde está cada tesoro (el cofre/objeto, no donde se encuentra el mapa o la pista)
TESORO = {15: "pinewatch", 14: "trolls", 13: "cofre13", 12: "islote", 11: "cofre9", 10: "hags", 9: "laberinto",
          8: "mina", 7: "ironbind", 6: "pilares", 4: "cofre8", 2: "tumulo2", 1: "gruta"}   # 5 y 3: Solstheim

LISTA = {}


def _norte_arriba(camara):
    """el mapa nunca queda de lado: comprime los giros a ±GIRO_MAX conservando el ritmo (copiado de wow_oro_60)."""
    ks = [q for q in camara if "giro" in q]
    if not ks:
        return camara
    gs, prev = [], None
    for q in ks:
        g = ((q["giro"] + 180) % 360) - 180
        if prev is not None:
            while g - prev > 180:
                g -= 360
            while g - prev < -180:
                g += 360
        gs.append(g); prev = g
    lo, hi = min(gs), max(gs)
    if max(abs(lo), abs(hi)) > GIRO_MAX:
        c, span = (lo + hi) / 2, hi - lo
        f = min(1.0, 2 * GIRO_MAX / span) if span > 0 else 1.0
        gs = [(g - c) * f for g in gs]
    for q, g in zip(ks, gs):
        q["giro"] = round(g, 2)
    return camara


CLAVES = ("relieve", "elev", "sale", "op", "gris", "tinteK", "dy", "pinturaK", "brilloK", "oscuro", "sat", "intensidad",
          "zoom", "marcha", "focoK", "quema")


def toma(nombre, g0, g1, capas, camara, **EX):
    """escribe tomas/<nombre>.json con TODO lo que lleva tiempo pasado a local."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def L(x):
        return round(x - g0, 3)

    def loc(c):
        c = json.loads(json.dumps(c))
        for k in ("t0", "t1", "t", "abre", "anillo"):
            if k == "abre" and c.get("tipo") == "niebla_guerra_t1":     # ahí `abre` es duración, no instante
                continue
            if isinstance(c.get(k), (int, float)):
                c[k] = L(c[k])
        for k in CLAVES:
            val = c.get(k)
            if isinstance(val, list) and val and isinstance(val[0], list) and len(val[0]) == 2:
                c[k] = [[L(a), b] for a, b in val]
        for m in c.get("marcas", []) or []:          # equis_tesoro
            if isinstance(m, dict) and isinstance(m.get("t"), (int, float)):
                m["t"] = L(m["t"])
        for k in ("foco", "apaga"):
            if isinstance(c.get(k), dict) and isinstance(c[k].get("t"), (int, float)):
                c[k]["t"] = L(c[k]["t"])
        return c
    for k in ("desenfoque", "noche"):
        if isinstance(EX.get(k), list):
            EX[k] = [[L(a), b] for a, b in EX[k]]
    EX.setdefault("sol", SOL)
    EX.setdefault("dofSano", True)
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas],
              camara=_norte_arriba([loc(c) for c in camara]))
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]


def PAPEL(**kw):
    c = dict(tipo="mapa", textura=MAPA8K, segs=64, relieve=0, orla=.35, falda="#0d0b08", gris=.2)
    c.update(kw)
    return c


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=t0, dur=dur, **kw)


def LOSA(comarca, elev, sale, op, **kw):
    c = dict(tipo="losa", poligono=COM[comarca], tinteK=.03, grosor=1.0, elev=elev, sale=sale, op=op, brillo="#ffe2a8",
             brilloAncho=2.2, canto="#2b2116")
    c.update(kw)
    return c


# ======================================================================= at_gancho (PRUEBA) · 17,1-36,5
# «Hoy, quince tesoros escondidos de Skyrim que nunca encontraste: dónde están, cómo se llega y por qué casi nadie los ve.
#  Y quédate hasta el número uno: la espada del último superviviente de un templo de los Cuchillas. Que no aparece si
#  llegas por la misión de siempre.»
def at_gancho():
    k2, k3 = "intro_2", "intro_3"
    g0, g1 = 17.1, 36.5
    tQuin, tTes, tEsc, tSky = W(k2, "quince"), W(k2, "tesoros"), W(k2, "escondidos"), W(k2, "skyrim")
    tNun, tDon, tCom = W(k2, "nunca"), W(k2, "donde"), W(k2, "como")
    tPor, tNad, tVe = W(k2, "por"), W(k2, "nadie"), W(k2, "ve")
    tQue, tNum, tUno, tEsp = W(k3, "quedate"), W(k3, "numero"), W(k3, "uno"), W(k3, "espada")
    tUlt, tTem, tCuc = W(k3, "ultimo"), W(k3, "templo"), W(k3, "cuchillas")
    tNoAp, tLle, tMis, tSie = W(k3, "aparece"), W(k3, "llegas"), W(k3, "mision"), W(k3, "siempre")

    gruta, pine = U("gruta"), U("pinewatch")
    for nom, p in (("gruta", gruta), ("pinewatch", pine)):
        if not dentro(COM["falkreath"], *p):
            print(f"  AVISO: {nom} {p} no cae dentro de la losa de Falkreath")

    # ★ las quince X: 13 en Skyrim, pintadas del XV al I (cuenta atrás del video) entre «quince» y «Skyrim»
    orden = [15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 4, 2, 1]
    paso = (tSky - .25 - (tQuin + .05)) / (len(orden) - 1)
    marcas = [dict(u=U(TESORO[n])[0], v=U(TESORO[n])[1], t=round(tQuin + .05 + i * paso, 3)) for i, n in enumerate(orden)]
    i_uno = orden.index(1)
    marcas[i_uno]["giro"] = 4

    # niebla: 8 claros (≤ 8 ojos) que destapan las X agrupadas; la del Mar de los Fantasmas (XIII) queda bajo el velo
    def ojo(uv, r):
        return dict(u=round(uv[0], 4), v=round(uv[1], 4), r=r, color="#d8442c")
    med = lambda a, b: [(U(a)[0] + U(b)[0]) / 2, (U(a)[1] + U(b)[1]) / 2]
    ojos = [ojo(med("gruta", "pilares"), 5.6), ojo(pine, 3.6), ojo(U("trolls"), 3.6), ojo(med("hags", "cofre8"), 5.4),
            ojo(med("laberinto", "tumulo2"), 5.8), ojo(U("ironbind"), 3.6), ojo(U("islote"), 3.6),
            ojo(med("mina", "cofre9"), 5.0)]

    # los «caminantes» que pasan junto a dos X sin pararse: camino real Falkreath → Helgen → Cauce Boscoso → Carrera Blanca
    camino = [[.4228, .766], [.47, .745], U("helgen"), [.528, .70], U("riverwood"), [.545, .60], [.548, .55]]

    capas = [
        PAPEL(gris=[[g0, .24], [tEsc, .19], [tNun, .24], [tQue, .2]]),
        # las 2 de Solstheim: fuera del papel → la ruta del barco de Ventalia y el letrero «+2» en el Mar de los Fantasmas
        dict(tipo="flecha", de=[U("windhelm")[0] + .012, U("windhelm")[1] - .01], a=[.925, .228], t0=tSky - .3, dur=.8,
             color="#8e1b14", oro="#e9d9a8", borde="#1a0c08", ancho=.75, arco=1.6, curva=.18,
             op=[[tSky - .3, 1], [tNun, 1], [tNun + .5, 0]]),
        dict(tipo="letrero", texto="SOLSTHEIM", sub="+2 TESOROS", estilo="tinta", u=.915, v=.19, t0=tSky - .05,
             t1=tNun + .45, px=64),
        # «nunca encontraste» → el velo; «dónde están» → se abre un claro en cada grupo de X
        dict(tipo="niebla_guerra_t1", t0=tNun - .1, entra=1.1, centro=[.56, .48], radio0=72, t1=tDon - .05, abre=.6,
             escalon=.11, aviso=.9, escalonAviso=.1, ojos=ojos, color="#b9ad93", color2="#f4eddd", densidad=.56,
             filo=.65, deriva=[.25, .1], semilla=9, op=[[tNun - .1, 1], [tCom - .25, 1], [tCom + .55, 0]]),
        # «cómo se llega» → el camino de tinta desde Helgen (donde empieza todo Skyrim) hasta el n.º 1
        dict(tipo="ruta", ruta=[U("helgen"), [.528, .70], U("riverwood"), [.49, .636], [.44, .622], gruta], t0=tCom - .05, dur=1.3,
             color="#7a1b12", borde="#f1e4c0", ancho=.36, guion=1.1, hueco=.7, punta=True, puntaColor="#ffd9a0",
             op=[[tCom, 1], [tQue - .2, 1], [tQue + .4, 0]]),
        # «por qué casi nadie los ve» → cuatro caminantes pasan junto a la XV y la I sin pararse
        dict(tipo="peones", ruta=camino, n=4, sep=1.9, alto=2.3, color="#56606e", oro="#c9a25a", t0=tPor - .1,
             marcha=[[tPor + .3, 0], [tQue + .3, 1]], op=[[tPor, 1], [tQue + .1, 1], [tQue + .6, 0]]),
        dict(tipo="brillo_oculto_er1", u=pine[0], v=pine[1], tam=1.6, color="#ffd27a", t0=tNad - .1, t1=tQue + .2, semilla=3),
        dict(tipo="brillo_oculto_er1", u=gruta[0], v=gruta[1], tam=1.6, color="#ffd27a", t0=tNad + .25, t1=tQue + .2,
             semilla=4),
        # «quédate hasta el número uno» → sube Falkreath con su brillo; la X del I crece y late, las demás se apagan
        LOSA("falkreath", [[tQue - .1, 0], [tQue + .8, 1.7], [tSie - .2, 1.7], [g1 - .35, 0]],
             [[tQue - .2, 0], [tQue + .25, 1]], [[tQue - .2, 0], [tQue - .1, 1]], ancla="falk", centro=gruta),
        polvo(tQue - .05, .9, poligono=COM["falkreath"], n=50, trozos=14, tam=1.6, vel=1.4, sube=1.3, semilla=7),
        dict(tipo="equis_tesoro", marcas=marcas, tam=3.7, ancho=.62, dur=.3, color="#a3180c", filo="#f6e9c8", filoK=.55,
             foco=dict(i=i_uno, t=tUno - .05, escala=1.45, late=1.0), apaga=dict(t=tNum - .1, op=.2), semilla=15,
             estrella="«quince tesoros» → quince X de mapa del tesoro pintadas a pincel en su sitio real → principio 1"),
        # «la espada» → la katana akaviri cae y se posa junto a la gruta
        dict(tipo="lamina", imagen="/videos/tes_tesoros_escondidos/atlas/img/hoja_carta.jpg", u=gruta[0] - .04, v=gruta[1] - .002,
             ancho=3.3, giro=-14,
             t0=tEsp - .15, dur=.9, alto=9, dy=.35, borde="#e9dcbc", op=[[tNoAp - .2, 1], [tNoAp + .45, 0]]),
        # «último superviviente de un templo de los Cuchillas» → del templo del Soberano de las Nubes (Cyrodiil, al sur)
        dict(tipo="flecha", de=[.47, .95], a=[gruta[0] + .004, gruta[1] + .012], t0=tUlt - .1, dur=1.1, color="#8e1b14",
             oro="#e9d9a8", borde="#1a0c08", ancho=.8, arco=2.2, curva=-.2, op=[[tUlt, 1], [tNoAp - .2, 1], [tNoAp + .3, 0]]),
        dict(tipo="letrero", texto="TEMPLO DE LOS CUCHILLAS", sub="CYRODIIL", estilo="piedra", u=.47, v=.885,
             t0=tTem - .15, t1=tNoAp + .2, px=56),
        # «que no aparece si llegas por la misión de siempre» → luna fría sobre la gruta (la misión es de noche) y la
        # espada se desvanece
        dict(tipo="luz", xyz=[round((gruta[0] - .5) * 100, 2), 9, round((gruta[1] - .5) * 75, 2)], color="#9ec4ff",
             dist=34, decae=1.1, halo="rgba(200,225,255,1)", haloTam=4.0, haloMax=70,
             intensidad=[[tNoAp - .4, 0], [tNoAp + .3, 26], [tSie + .2, 26], [g1 - .2, 0]]),
        # «si llegas por la misión de siempre» → las zarpas del hombre lobo que persigue esa misión, de la ciudad a la gruta
        dict(tipo="zarpas", ruta=[[.4228, .758], [.418, .715], [.405, .675], [.41, .645], [gruta[0] + .002, gruta[1] + .01]],
             t0=tLle - .1, dur=1.5, paso=1.3, tam=1.8, color="#2b0c07", op=[[tLle, 1], [g1 - .5, 1], [g1 - .1, 0]]),
    ]
    cam = [dict(t=g0, u=.56, v=.49, dist=98, incl=64, giro=0),
           dict(t=tSky, u=.62, v=.40, dist=92, incl=62, giro=-3),
           dict(t=tDon, u=.56, v=.48, dist=93, incl=60, giro=-1),
           dict(t=tCom + .3, u=.5, v=.62, dist=66, incl=58, giro=3),
           dict(t=tPor + .2, u=.49, v=.69, dist=46, incl=56, giro=6),
           dict(t=tQue + .2, u=.455, v=.665, dist=44, incl=54, giro=8),
           dict(t=tEsp + .4, u=.405, v=.64, dist=29, incl=63, giro=9),
           dict(t=tUlt + .5, u=.45, v=.75, dist=52, incl=56, giro=6),
           dict(t=tCuc, u=.46, v=.78, dist=50, incl=57, giro=5),
           dict(t=tNoAp - .1, u=.42, v=.645, dist=36, incl=54, giro=8),
           dict(t=tMis, u=.425, v=.69, dist=44, incl=55, giro=7),
           dict(t=g1, u=.45, v=.64, dist=60, incl=58, giro=4)]
    toma("at_gancho", g0, g1, capas, cam, desenfoque=[[g0, 7], [tCom, 6], [tEsp, 8], [g1, 7]], focoRango=.22,
         estrella="«quince tesoros» → quince X de mapa del tesoro pintadas a pincel en su sitio real → principio 1")



IMG = "/videos/tes_tesoros_escondidos/atlas/img"


def _loc(g0):
    return lambda t: round(t - g0, 3)


# ======================================================================= at_p15 · 41,0-49,6 · Guarda Pineda
# «Está en Falkreath, entre los pinos, al oeste de Helgen. Desde fuera es una choza más, con cerradura de nivel adepto.»
def at_p15():
    k = "p15_1"; g0, g1 = 41.0, 49.6; l = _loc(g0)
    tEst, tFal, tPin, tOes, tHel = W(k, "esta"), W(k, "falkreath"), W(k, "pinos"), W(k, "oeste"), W(k, "helgen")
    tDes, tCho, tCer, tAde = W(k, "desde"), W(k, "choza"), W(k, "cerradura"), W(k, "adepto")
    pine, hel = U("pinewatch"), U("helgen")
    # «entre los pinos» → brota un bosquecillo de pinos de tinta (el trazo del papel) alrededor del escondite;
    # «una choza más» → en medio, la choza dibujada igual que cualquier otra
    offs = [(-.019, -.008), (.017, -.015), (-.005, -.022), (.022, .003), (-.024, .012), (.008, .017), (.020, .019)]
    iconos = [dict(img=f"{IMG}/pino{1 + i % 3}.png", u=round(pine[0] + du, 4), v=round(pine[1] + dv, 4),
                   t=l(tPin - .3 + i * .07), alto=round(2.6 + .4 * (i % 3), 2)) for i, (du, dv) in enumerate(offs)]
    iconos.append(dict(img=f"{IMG}/choza.png", u=pine[0], v=pine[1] + .002, t=l(tCho - .12), alto=2.5))
    capas = [
        PAPEL(gris=[[g0, .22], [tPin, .19], [g1, .22]]),
        LOSA("falkreath", [[tEst - .1, 0], [tFal + .7, 1.4], [tAde + .2, 1.4], [g1 - .3, 0]],
             [[tEst - .2, 0], [tFal + .2, 1]], [[tEst - .2, 0], [tEst - .1, 1]], centro=pine),
        polvo(tEst, .8, poligono=COM["falkreath"], n=40, trozos=10, tam=1.4, vel=1.2, sube=1.1, semilla=21),
        dict(tipo="iconos_mapa_er1", t0=iconos[0]["t"] + g0, iconos=iconos, alto=1.6, dy=.12, apaga=l(g1 - .75)),
        # «al oeste de Helgen» → la flecha sale del pueblo dibujado y apunta al oeste, al bosquecillo
        dict(tipo="flecha", de=[hel[0] - .004, hel[1] - .003], a=[pine[0] + .028, pine[1] + .001], t0=tOes - .1, dur=.8,
             color="#8e1b14", oro="#e9d9a8", borde="#1a0c08", ancho=.6, arco=.35, curva=.12,
             op=[[tOes, 1], [tCho - .2, 1], [tCho + .3, 0]]),
        # ★ «cerradura de nivel adepto» → la ficha de la cerradura flota sobre la puerta de la choza
        dict(tipo="tooltip", u=pine[0], v=pine[1] + .002, dy=3.0, alto=2.8, titulo="Choza",
             lineas=[["Cerradura: Adepto", "#ffd27a"]], tacha=-1, t0=tCer - .12, t=g1 + 5, t1=g1 - .45,
             estrella="«cerradura de nivel adepto» → la ficha de la cerradura sobre la choza → principio 2"),
    ]
    cam = [dict(t=g0, u=.50, v=.728, dist=46, incl=58, giro=8),
           dict(t=tFal + .4, u=.492, v=.733, dist=34, incl=58, giro=7),
           dict(t=tHel + .3, u=.497, v=.734, dist=33, incl=58, giro=-7),
           dict(t=tCho + .2, u=.478, v=.726, dist=22, incl=60, giro=-6),
           dict(t=tCer + .4, u=.477, v=.722, dist=23, incl=57, giro=-5),
           dict(t=g1, u=.482, v=.73, dist=31, incl=59, giro=-6)]
    toma("at_p15", g0, g1, capas, cam, desenfoque=[[g0, 7], [tCho, 8], [g1, 7]], focoRango=.22,
         estrella="«cerradura de nivel adepto» → la ficha de la cerradura sobre la choza → principio 2")


# ======================================================================= at_p14 · 101,6-110,6 · Azote de trols
# «En la Cuenca, al oeste de la Torre Cuna de Piedra, hay un risco que el mapa no marca. Y ahí viven dos trols.»
def at_p14():
    k = "p14_1"; g0, g1 = 101.6, 110.6; l = _loc(g0)
    tCue, tOes, tTor, tPie, tRis = W(k, "cuenca"), W(k, "oeste"), W(k, "torre"), W(k, "piedra"), W(k, "risco")
    tMap, tMar, tAhi, tDos, tTro = W(k, "mapa"), W(k, "marca"), W(k, "ahi"), W(k, "dos"), W(k, "trols")
    cuna, risco = U("cradle"), U("trolls")
    capas = [
        PAPEL(gris=[[g0, .23], [tRis, .2], [g1, .23]]),
        LOSA("reach", [[tCue - .15, 0], [tCue + .7, 1.5], [tTro + .4, 1.5], [g1 - .3, 0]],
             [[tCue - .2, 0], [tCue + .25, 1]], [[tCue - .2, 0], [tCue - .1, 1]], centro=risco),
        polvo(tCue - .05, .8, poligono=COM["reach"], n=46, trozos=12, tam=1.5, vel=1.3, sube=1.2, semilla=31),
        # «Torre Cuna de Piedra» → una columna de luz sube de la torre: el punto que SÍ se ve desde lejos
        dict(tipo="faro_t8", puntos=[cuna], t0=tTor - .08, dur=.5, alto=13, radio=.5, color="#ffd27a", t1=tRis + .5),
        # «un risco que el mapa no marca» → alguien lo rodea a pluma en el papel
        dict(tipo="circulo_tinta_er1", u=risco[0], v=risco[1], r=1.7, achata=.85, giro=40, vueltas=1.15, t0=tRis - .05,
             dur=1.0, t1=g1 - .55, ancho=.2, color="#2a1408"),
        # ★ «dos trols» → dos medallones con la cara del trol de las nieves giran sobre el risco
        dict(tipo="ojos", forma="icono", imagen=f"{IMG}/trol_cara.png", u=risco[0], v=risco[1], n=2, radio=1.3, alto=3.0,
             tam=1.7, t0=tDos - .12, cada=.18, crece=1.0, semilla=14, op=[[g1 - .7, 1], [g1 - .3, 0]],
             estrella="«dos trols» → dos medallones con su cara sobre el risco sin marcar → principio 1"),
    ]
    cam = [dict(t=g0, u=.29, v=.57, dist=52, incl=65, giro=8),
           dict(t=tCue + .4, u=.275, v=.585, dist=40, incl=65, giro=8),
           dict(t=tTor + .2, u=.266, v=.596, dist=38, incl=54, giro=7),
           dict(t=tRis + .3, u=.248, v=.592, dist=22, incl=62, giro=6),
           dict(t=tDos + .1, u=.241, v=.585, dist=21, incl=62, giro=-8),
           dict(t=g1, u=.25, v=.59, dist=29, incl=58, giro=-7)]
    toma("at_p14", g0, g1, capas, cam, desenfoque=[[g0, 7], [tRis, 8], [g1, 7]], focoRango=.22,
         estrella="«dos trols» → dos medallones con su cara sobre el risco sin marcar → principio 1")


# ======================================================================= at_p13a · 185,1-192,7 · el barco encallado
# «Al noroeste de Lucero del Alba hay un barco encallado. Sale en el mapa, y casi todos lo saquean y se van.»
def at_p13a():
    k = "p13_1"; g0, g1 = 185.1, 192.7; l = _loc(g0)
    tNor, tLuc, tBar, tEnc = W(k, "noroeste"), W(k, "lucero"), W(k, "barco"), W(k, "encallado")
    tSal, tMap, tCas, tSaq, tVan = W(k, "sale"), W(k, "mapa"), W(k, "casi"), W(k, "saquean"), W(k, "van")
    daw, bar = U("dawnstar"), U("brinehammer")
    camino = [[.537, .206], [.52, .197], [.505, .185], [bar[0] + .006, bar[1] + .006]]
    vuelta = [[bar[0] + .008, bar[1] + .004], [.507, .182], [.522, .193], [.54, .203]]
    capas = [
        PAPEL(gris=[[g0, .22], [tBar, .19], [g1, .23]]),
        dict(tipo="flecha", de=[daw[0] - .006, daw[1] - .004], a=[bar[0] + .008, bar[1] + .006], t0=g0 + .1, dur=.9,
             color="#8e1b14", oro="#e9d9a8", borde="#1a0c08", ancho=.6, arco=.45, curva=-.15,
             op=[[g0 + .1, 1], [tEnc + .2, 1], [tEnc + .7, 0]]),
        # «barco encallado» → la estampa del pecio se despliega del papel y la nieve de la costa lo entierra a medias
        dict(tipo="icono_nevado_t5sol", imagen=f"{PEG}/brinehammer.png", u=bar[0], v=bar[1], alto=2.0, t0=tBar - .15,
             elev=[[tBar - .15, 0], [tBar + .4, 1], [g1 - .6, 1], [g1 - .25, 0]], sale=[[tEnc, 0], [tEnc + .7, .4]], hunde=.18,
             t1=g1 - .2, semilla=5),
        # «Sale en el mapa» → su marcador de mapa salta encima
        dict(tipo="aviso_mision", u=bar[0], v=bar[1], dy=3.0, alto=1.7, glifo="placa", texto="Martillo del Mar",
             t0=tSal - .1, t1=g1 - .4),
        # ★ «lo saquean y se van» → pisadas que llegan desde el camino… y se vuelven por donde vinieron
        dict(tipo="huellas", ruta=camino + vuelta, t0=tCas - .15, dur=round(tVan + .25 - tCas, 2), paso=1.0, tam=.95,
             lado=.3, color="#1a0f06", dy=.06, fresca=.4,
             estrella="«lo saquean y se van» → las pisadas llegan al pecio y se vuelven → principio 3"),
    ]
    cam = [dict(t=g0, u=.548, v=.21, dist=30, incl=60, giro=-6),
           dict(t=tBar + .2, u=.488, v=.176, dist=28, incl=60, giro=-5),
           dict(t=tSal + .2, u=.487, v=.172, dist=18, incl=65, giro=-4),
           dict(t=tCas + .3, u=.51, v=.19, dist=19, incl=54, giro=-5),
           dict(t=g1, u=.508, v=.19, dist=27, incl=56, giro=-5)]
    toma("at_p13a", g0, g1, capas, cam, desenfoque=[[g0, 7], [tSal, 8], [g1, 7]], focoRango=.22,
         estrella="«lo saquean y se van» → las pisadas llegan al pecio y se vuelven → principio 3")


# ======================================================================= at_p13b · 199,7-209,5 · mar adentro
# «Lo escondido está mar adentro. Desde la punta noroeste de la lengua de tierra donde encalló, nada recto al norte,
#  siguiendo el fondo.»
def at_p13b():
    k = "p13_3"; g0, g1 = 199.7, 209.5; l = _loc(g0)
    tEsc, tMar, tAde, tPun, tLen = W(k, "escondido"), W(k, "mar"), W(k, "adentro"), W(k, "punta"), W(k, "lengua")
    tEnc, tNad, tNor, tSig, tFon = W(k, "encallo"), W(k, "nada"), W(k, "norte"), W(k, "siguiendo"), W(k, "fondo")
    bar, cofre = U("brinehammer"), U("cofre13")
    punta = [bar[0] - .002, bar[1] - .002]
    capas = [
        PAPEL(gris=[[g0, .23], [tPun, .19], [tFon, .25], [g1, .22]]),
        # «mar adentro» → una gota cae en el mar abierto y abre sus ondas
        dict(tipo="gota", u=cofre[0] + .002, v=cofre[1] + .004, alto=4, t0=tMar - .2, dur=.7, color="#7fb8e0", tam=.6),
        # «la punta noroeste de la lengua de tierra» → anillos de diana que se cierran sobre la punta
        dict(tipo="anillos_puesto_t3", u=punta[0], v=punta[1], n=12, r0=.25, paso=.09, ancho=.035, color="#e9d9a8",
             t0=tPun - .12, dur=1.0, ritmo="eo", diana=l(tEnc), colorDiana="#a3180c", cierra=.7, cruz=False, dy=.06,
             op=[[tNad + .3, 1], [tNad + .8, 0]]),
        # «nada recto al norte» → la brazada: una línea recta mar adentro
        dict(tipo="ruta", ruta=[punta, [punta[0] - .003, (punta[1] + cofre[1]) / 2], [cofre[0], cofre[1] + .002]],
             t0=tNad - .1, dur=1.5, color="#1d4f7a", borde="#eaf3ff", ancho=.3, guion=.8, hueco=.5, punta=True,
             puntaColor="#bfe3ff", op=[[tNad, 1], [g1 - .6, 1], [g1 - .2, 0]]),
        # ★ «siguiendo el fondo» → un sello de runas se enciende en el agua y su haz BAJA al fondo, donde está el cofre
        dict(tipo="sello", u=cofre[0], v=cofre[1], radio=1.7, color="#7fd6ff", t0=tNor - .1, dur=.7, gira=6, haz=-5, dy=.05,
             op=[[tNor, 1], [g1 - .4, 1], [g1 - .05, 0]],
             estrella="«siguiendo el fondo» → el sello se enciende en el mar y su haz baja al cofre hundido → principio 6"),
    ]
    cam = [dict(t=g0, u=.495, v=.18, dist=31, incl=56, giro=-5),
           dict(t=tAde + .2, u=.482, v=.158, dist=33, incl=65, giro=-4),
           dict(t=tPun + .3, u=.482, v=.164, dist=18, incl=59, giro=0),
           dict(t=tNad + .3, u=.478, v=.152, dist=23, incl=62, giro=2),
           dict(t=tFon + .1, u=.474, v=.140, dist=16, incl=66, giro=3),
           dict(t=g1, u=.477, v=.148, dist=26, incl=62, giro=1)]
    toma("at_p13b", g0, g1, capas, cam, desenfoque=[[g0, 7], [tFon, 8], [g1, 7]], focoRango=.22,
         estrella="«siguiendo el fondo» → el sello se enciende en el mar y su haz baja al cofre hundido → principio 6")



def circulo(c, r, n=24, achata=1.0, semilla=0):
    """polígono irregular (islote, claro) alrededor de c, radio r en u."""
    import random
    rr = random.Random(semilla)
    return [[round(c[0] + r * (1 + rr.uniform(-.22, .22)) * math.cos(2 * math.pi * i / n), 4),
             round(c[1] + r * achata * (1 + rr.uniform(-.22, .22)) * math.sin(2 * math.pi * i / n) * 4 / 3, 4)] for i in range(n)]


# ======================================================================= at_p12 · 234,4-251,9 · el tesoro del muerto
# «Muy al noreste de Hibernalia, más allá del naufragio del Guerra de Invierno, hay un islote en el mar helado. Sin nombre y
#  sin marcador.» + «Sigue la orilla al norte desde el naufragio, y rodea a nado unas rocas de hielo, por la derecha.»
def at_p12():
    k1, k2 = "p12_1", "p12_2"; g0, g1 = 234.4, 251.9; l = _loc(g0)
    tNor, tHib, tNau, tGue, tInv = W(k1, "noreste"), W(k1, "hibernalia"), W(k1, "naufragio"), W(k1, "guerra"), W(k1, "invierno")
    tIsl, tHel, tSin, tNom, tMar = W(k1, "islote"), W(k1, "helado"), W(k1, "sin"), W(k1, "nombre"), W(k1, "marcador")
    tSig, tOri, tDes, tRod, tNad = W(k2, "sigue"), W(k2, "orilla"), W(k2, "desde"), W(k2, "rodea"), W(k2, "nado")
    tRoc, tHie, tDer = W(k2, "rocas"), W(k2, "hielo"), W(k2, "derecha")
    isl, nau = U("islote"), U("winterwar")
    roca = [.874, .268]
    orilla = [[nau[0] - .002, nau[1] - .004], [.856, .312], [.853, .297], [.856, .284], [.864, .279]]
    rodeo = [[.864, .279], [.873, .2805], [.881, .2755], [.884, .266], [.889, .262], [isl[0] - .004, isl[1] - .001]]
    capas = [
        PAPEL(gris=[[g0, .23], [tIsl, .19], [tSig, .22], [g1, .23]]),
        # «muy al noreste de Hibernalia» → la flecha cruza la comarca hacia el mar helado
        dict(tipo="flecha", de=[.735, .262], a=[isl[0] - .006, isl[1] + .002], t0=tNor - .1, dur=1.0, color="#8e1b14",
             oro="#e9d9a8", borde="#1a0c08", ancho=.75, arco=2.0, curva=.14, op=[[tNor, 1], [tIsl, 1], [tIsl + .5, 0]]),
        # «el naufragio del Guerra de Invierno» → un alfiler de latón se clava en el pecio dibujado
        dict(tipo="alfiler_t8", u=nau[0], v=nau[1], t0=tNau - .1, inclina=8, rumbo=-40, semilla=12, late=[l(tInv)],
             alto=2.0, radio=.4, t1=g1 - .5),
        # «hay un islote en el mar helado» → un pedazo de mar SUBE y se vuelve isla
        LOSA("falkreath", [[tIsl - .1, 0], [tIsl + .6, .9], [g1 - .9, .9], [g1 - .35, 0]], [[tIsl - .15, 0], [tIsl + .2, 1]],
             [[tIsl - .15, 0], [tIsl - .05, 1]], poligono=circulo(isl, .0075, 22, semilla=4), grosor=.7),
        polvo(tIsl, .6, u=isl[0], v=isl[1], radio=.008, n=24, trozos=6, tam=.9, vel=.8, sube=.7, color="#e8eef5", semilla=44),
        # ★ «Sin nombre y sin marcador» → sobre el islote solo cabe una interrogación
        dict(tipo="signo", glifo="?", u=isl[0], v=isl[1], dy=1.9, alto=1.5, t0=tSin - .12, t1=tSig + .2, fase=.4,
             estrella="«sin nombre y sin marcador» → sobre el islote nuevo solo cabe un «?» → principio 2"),
        # «Sigue la orilla al norte desde el naufragio» → farolillos que se encienden costa arriba
        dict(tipo="luces", ruta=orilla, paso=.9, t0=tOri - .1, dur=1.4, tam=.55, nucleo="#fff4d8",
             op=[[tOri, 1], [g1 - .6, 1], [g1 - .2, 0]]),
        # «unas rocas de hielo» → la ventisca gira sobre las rocas; «por la derecha» → la brazada las rodea por el este
        dict(tipo="ventisca", u=roca[0], v=roca[1], radio=1.9, alto=3.0, n=900, tam=.3, t0=tRoc - .25, vel=1.6,
             op=[[tRoc - .25, 1], [g1 - .6, 1], [g1 - .2, 0]], semilla=8),
        dict(tipo="ruta", ruta=rodeo, t0=tRod - .05, dur=round(tDer + .3 - tRod, 2), color="#1d4f7a", borde="#eaf3ff",
             ancho=.28, guion=.7, hueco=.45, punta=True, puntaColor="#bfe3ff", op=[[tRod, 1], [g1 - .6, 1], [g1 - .2, 0]]),
    ]
    cam = [dict(t=g0, u=.79, v=.25, dist=46, incl=58, giro=4),
           dict(t=tNau + .3, u=.855, v=.30, dist=30, incl=58, giro=4),
           dict(t=tIsl + .3, u=.885, v=.282, dist=24, incl=60, giro=3),
           dict(t=tSin + .2, u=.897, v=.268, dist=15, incl=64, giro=2),
           dict(t=tSig + .3, u=.866, v=.298, dist=15, incl=63, giro=-10),
           dict(t=tRoc + .2, u=.875, v=.283, dist=19, incl=60, giro=-12),
           dict(t=g1, u=.878, v=.285, dist=29, incl=60, giro=-10)]
    toma("at_p12", g0, g1, capas, cam, desenfoque=[[g0, 7], [tSin, 8], [tRoc, 7], [g1, 7]], focoRango=.22,
         estrella="«sin nombre y sin marcador» → sobre el islote nuevo solo cabe un «?» → principio 2")


# ======================================================================= at_p11a · 287,0-295,1 · la choza de Lorenzo
# «En la Marca Oriental, en la orilla del río Blanco, frente a la Prisión abandonada, hay una choza destrozada.»
def at_p11a():
    k = "p11_1"; g0, g1 = 287.0, 295.1; l = _loc(g0)
    tMar, tOri, tRio, tBla, tFre = W(k, "marca"), W(k, "orilla"), W(k, "rio"), W(k, "blanco"), W(k, "frente")
    tPri, tAba, tCho, tDes = W(k, "prision"), W(k, "abandonada"), W(k, "choza"), W(k, "destrozada")
    lor, pri = U("lorenzo"), U("prision")
    # el cauce dibujado del río Blanco alrededor de la choza (rev/g_rio.jpg, rejilla de .005)
    rio = [[.655, .525], [.665, .531], [.674, .534], [.680, .528], [.685, .526], [.687, .535], [.688, .548], [.692, .560],
           [.70, .568], [.71, .572], [.72, .570], [.728, .562], [.737, .553], [.746, .543], [.754, .528]]
    capas = [
        PAPEL(gris=[[g0, .22], [tRio, .19], [g1, .23]]),
        LOSA("eastmarch", [[tMar - .1, 0], [tMar + .6, 1.2], [tOri + .1, 1.2], [tRio + .25, 0]], [[tMar - .2, 0], [tMar + .2, 1]],
             [[tMar - .2, 0], [tMar - .1, 1]], centro=lor),
        polvo(tMar, .8, poligono=COM["eastmarch"], n=44, trozos=12, tam=1.5, vel=1.3, sube=1.2, semilla=51),
        # «la orilla del río Blanco» → el río dibujado se llena de agua azul, de oeste a este
        dict(tipo="ruta", ruta=rio, t0=tRio - .15, dur=1.1, color="#2a6fb0", borde="#cfe6ff", ancho=.3, guion=.5, hueco=.14, dy=-.25,
             punta=False, op=[[tRio, 1], [g1 - .6, 1], [g1 - .2, 0]]),
        # ★ «frente a la Prisión abandonada» → los barrotes de la prisión salen del papel y se cierran en cúpula
        dict(tipo="jaula", u=pri[0] + .003, v=pri[1], radio=.7, alto=2.3, barras=12, color="#6f747c", brillo="#ffd27a",
             t0=tPri - .15, dur=.9, intensidad=[[tPri, .3], [tAba, .8], [tCho, .35]], op=[[g1 - .6, 1], [g1 - .2, 0]],
             estrella="«la Prisión abandonada» → sus barrotes salen del papel junto a la orilla → principio 1"),
        # «una choza destrozada» → el papel bajo la choza se parte en placas que saltan
        dict(tipo="pedazos_aldea_er", u=lor[0] - .003, v=lor[1], radio=.62, ancho=.32, giro=20, anillos=2, sectores=6, t0=tCho - .2,
             rompe=l(tDes), grosor=.12, salto=.5, anchoGrieta=.08, colorGrieta="#ffb060", canto="#3a2a1c", hueco="#0d0806",
             semilla=19),
    ]
    cam = [dict(t=g0, u=.725, v=.50, dist=44, incl=58, giro=-8),
           dict(t=tMar + .4, u=.712, v=.52, dist=34, incl=58, giro=-8),
           dict(t=tRio + .2, u=.70, v=.543, dist=31, incl=58, giro=6),
           dict(t=tPri + .2, u=.703, v=.547, dist=11, incl=60, giro=6),
           dict(t=tCho + .1, u=.70, v=.547, dist=10, incl=51, giro=5),
           dict(t=g1, u=.70, v=.54, dist=24, incl=54, giro=4)]
    toma("at_p11a", g0, g1, capas, cam, desenfoque=[[g0, 7], [tPri, 8], [g1, 7]], focoRango=.22,
         estrella="«la Prisión abandonada» → sus barrotes salen del papel junto a la orilla → principio 1")


# ======================================================================= at_p11b · 308,2-314,3 · adonde manda el mapa IX
# «El mapa te manda a una cascada junto a la Hondonada del Timón Roto, al sureste de Riften.»
def at_p11b():
    k = "p11_3"; g0, g1 = 308.2, 314.3; l = _loc(g0)
    tMap, tMan, tCas, tHon, tTim = W(k, "mapa"), W(k, "manda"), W(k, "cascada"), W(k, "hondonada"), W(k, "timon")
    tSur, tRif = W(k, "sureste"), W(k, "riften")
    lor, cof, rif = U("lorenzo"), U("cofre9"), U("riften")
    cas = [cof[0] - .003, cof[1] - .001]
    capas = [
        PAPEL(gris=[[g0, .22], [tCas, .19], [g1, .23]]),
        # ★ «el mapa te manda» → el pergamino sale de la choza de Lorenzo y vuela en arco hasta la cascada
        dict(tipo="pergamino", de=lor, a=cas, t0=g0 + .05, parte=l(tMan - .05), dur=1.15, dy=.6, arco=7, tam=1.5,
             op=[[g0, 1], [g1 - .6, 1], [g1 - .2, 0]],
             estrella="«el mapa te manda» → el pergamino del mapa IX vuela de la choza a la cascada → principio 3"),
        # «una cascada» → el agua se enciende al pie del salto
        dict(tipo="pozo", u=cas[0], v=cas[1], radio=.9, color="#6fc8ff", color2="#e6f7ff", t0=tCas - .1, dur=.8,
             intensidad=30, dy=.05, op=[[g1 - .6, 1], [g1 - .2, 0]]),
        dict(tipo="letrero", texto="HONDONADA DEL TIMÓN ROTO", estilo="pergamino", u=.905, v=.842, t0=tHon - .15,
             t1=g1 - .35, px=48),
        # «al sureste de Riften» → de la ciudad dibujada a la cascada
        dict(tipo="flecha", de=[rif[0] + .006, rif[1] + .004], a=[cas[0] - .006, cas[1] - .003], t0=tSur - .1, dur=.7,
             color="#8e1b14", oro="#e9d9a8", borde="#1a0c08", ancho=.55, arco=1.0, curva=-.15,
             op=[[tSur, 1], [g1 - .5, 1], [g1 - .15, 0]]),
    ]
    cam = [dict(t=g0, u=.71, v=.56, dist=26, incl=60, giro=2),
           dict(t=tMan + .5, u=.81, v=.69, dist=50, incl=60, giro=4),
           dict(t=tCas + .2, u=.918, v=.806, dist=19, incl=61, giro=6),
           dict(t=tHon + .3, u=.915, v=.812, dist=21, incl=61, giro=18),
           dict(t=tSur + .2, u=.903, v=.80, dist=27, incl=59, giro=16),
           dict(t=g1, u=.903, v=.80, dist=30, incl=59, giro=15)]
    toma("at_p11b", g0, g1, capas, cam, desenfoque=[[g0, 7], [tCas, 8], [g1, 7]], focoRango=.22,
         estrella="«el mapa te manda» → el pergamino del mapa IX vuela de la choza a la cascada → principio 3")


# ======================================================================= at_p10 · 341,5-354,6 · Punta de la Arpía
# «En la Cuenca, al oeste de Puente del Dragón, Punta de la Arpía son unas ruinas tomadas por un cuervo sombrío. Casi todos
#  entran por la puerta. Lo mejor está fuera.»
def at_p10():
    k = "p10_1"; g0, g1 = 341.5, 354.6; l = _loc(g0)
    tCue, tOes, tPue, tDra, tPun = W(k, "cuenca"), W(k, "oeste"), W(k, "puente"), W(k, "dragon"), W(k, "punta")
    tArp, tRui, tTom, tCuv, tSom = W(k, "arpia"), W(k, "ruinas"), W(k, "tomadas"), W(k, "cuervo"), W(k, "sombrio")
    tCas, tEnt, tPta, tMej, tFue = W(k, "casi"), W(k, "entran"), W(k, "puerta"), W(k, "mejor"), W(k, "fuera")
    hag, pue = U("hags"), U("puente")
    capas = [
        PAPEL(gris=[[g0, .23], [tPun, .19], [g1, .23]]),
        # «En la Cuenca» → la comarca se tiñe pegada al papel (no sube: la losa de la Cuenca ya salió en el n.º 14)
        dict(tipo="region", poligono=COM["reach"], color="#c9a25a", borde="#ffe2a8", opMax=.22,
             op=[[tCue - .2, 0], [tCue + .4, 1], [tPun + .4, 1], [tPun + 1.2, 0]]),
        dict(tipo="flecha", de=[pue[0] - .004, pue[1] + .004], a=[hag[0] + .008, hag[1] + .001], t0=tOes - .1, dur=.8,
             color="#8e1b14", oro="#e9d9a8", borde="#1a0c08", ancho=.5, arco=1.0, curva=.2,
             op=[[tOes, 1], [tRui, 1], [tRui + .4, 0]]),
        dict(tipo="letrero", texto="PUNTA DE LA ARPÍA", estilo="runa", u=hag[0], v=hag[1] + .03, t0=tPun - .12,
             t1=tCas + .2, px=56),
        # «tomadas por un cuervo sombrío» → su pendón cae y se clava en las ruinas
        dict(tipo="pendon", u=hag[0] + .006, v=hag[1] + .004, alto=4.8, t0=tTom - .1, cae=.45, giro=-20, inclina=6,
             color="#2a2f3a", orla="#9aa3ad", emblema=f"{IMG}/cuervo_cara.png", haloColor="rgba(160,200,255,1)",
             intensidad=[[tCuv, 0], [tSom + .2, .4]], t1=tPta + .5),
        # «casi todos entran por la puerta» → la puerta de las ruinas sale del suelo y se abre de golpe
        dict(tipo="puerta_celda", u=hag[0] - .001, v=hag[1] + .001, giro=-10, ancho=1.0, alto=1.8, t0=tEnt - .3,
             abre=tPta + .15, color="#4a4f57", brillo="#ffcf7a", t1=g1 - .4, op=[[g1 - .6, 1], [g1 - .2, 0]]),
        # ★ «lo mejor está fuera» → el brillo de objeto recogible, FUERA, arriba de la ladera a la izquierda de la puerta
        dict(tipo="destello_b", u=hag[0] - .0065, v=hag[1] - .003, dy=1.3, alto=1.3, n=10, color="#ffd76a", t0=tMej - .12,
             t1=g1 - .3, semilla=6,
             estrella="«lo mejor está fuera» → el brillo de botín fuera de la puerta, ladera arriba → principio 6"),
    ]
    cam = [dict(t=g0, u=.24, v=.285, dist=40, incl=56, giro=10),
           dict(t=tPue + .2, u=.235, v=.285, dist=36, incl=64, giro=10),
           dict(t=tPun + .3, u=.212, v=.292, dist=22, incl=64, giro=9),
           dict(t=tCuv, u=.21, v=.29, dist=21, incl=63, giro=-5),
           dict(t=tEnt + .2, u=.207, v=.289, dist=12, incl=62, giro=-6),
           dict(t=tMej + .1, u=.205, v=.287, dist=13, incl=52, giro=-6),
           dict(t=g1, u=.21, v=.29, dist=25, incl=55, giro=-4)]
    toma("at_p10", g0, g1, capas, cam, desenfoque=[[g0, 7], [tEnt, 8], [g1, 7]], focoRango=.22,
         estrella="«lo mejor está fuera» → el brillo de botín fuera de la puerta, ladera arriba → principio 6")



def arco(c, r, a0, a1, n=28):
    """arco de circunferencia (redondo en el mundo: v se estira 100/75) de a0 a a1 grados alrededor de c."""
    return [[round(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))), 4),
             round(c[1] + r * 4 / 3 * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1))), 4)] for i in range(n)]


# ======================================================================= at_p9 · 394,4-404,6 · el Laberinto de Shalidor
# «En la Marca de Hjaal, a la entrada de Laberintia, hay un laberinto de muros de piedra. Casi todos pasan corriendo,
#  camino de la misión del Colegio.»
def at_p9():
    k = "p9_1"; g0, g1 = 394.4, 404.6; l = _loc(g0)
    tMar, tHja, tEnt, tLab = W(k, "marca"), W(k, "hjaal"), W(k, "entrada"), W(k, "laberintia")
    tLbr, tMur, tPie, tCas, tPas = W(k, "laberinto"), W(k, "muros"), W(k, "piedra"), W(k, "casi"), W(k, "pasan")
    tCor, tCam, tMis, tCol = W(k, "corriendo"), W(k, "camino"), W(k, "mision"), W(k, "colegio")
    lab, lbr = U("labyrinthian"), U("laberinto")
    # tres anillos de muro con su hueco cada uno, girados: la planta de un laberinto circular
    anillos = [(.0058, 30, 330), (.0105, 200, 500), (.0152, 100, 400)]
    muros = [dict(tipo="empalizada", ruta=arco(lbr, r, a0, a1, 18 + i * 10), paso=.16, alto=.75 + i * .08, grosor=.16,
                  t0=round(tLbr - .1 + i * .22, 3), dur=.9, centro=lbr, inclina=0, cadaFuego=100000, color="#8b8578",
                  punta="#aaa392", semilla=71 + i, op=[[g1 - .7, 1], [g1 - .25, 0]],
                  **({"estrella": "«un laberinto de muros de piedra» → los muros brotan del papel en anillos con su "
                                   "hueco → principio 1"} if i == 0 else {}))
             for i, (r, a0, a1) in enumerate(anillos)]
    capas = [
        PAPEL(gris=[[g0, .23], [tLbr, .19], [g1, .23]]),
        LOSA("hjaalmarch", [[tMar - .1, 0], [tHja + .6, 1.3], [tCol + .2, 1.3], [g1 - .3, 0]], [[tMar - .2, 0], [tMar + .25, 1]],
             [[tMar - .2, 0], [tMar - .1, 1]], centro=lbr),
        polvo(tMar, .8, poligono=COM["hjaalmarch"], n=44, trozos=12, tam=1.5, vel=1.3, sube=1.2, semilla=61),
        dict(tipo="letrero", texto="LABERINTIA", estilo="mision", u=lab[0] - .012, v=lab[1] + .03, t0=tLab - .15,
             t1=tLbr + .6, px=78),
        *muros,
        # «casi todos pasan corriendo» → un remolino de polvo cruza a la carrera por delante del laberinto
        dict(tipo="remolino_pon_d", t0=tPas - .15,
             camina=[[l(tPas - .15), lbr[0] - .03, lbr[1] + .022], [l(tCol + .4), lbr[0] + .035, lbr[1] + .005]],
             alto=1.8, radio=.2, n=1400, tam=.1, vel=7, color="#b89a68", colorFalda="#cdb48a", semilla=29),
        # «camino de la misión del Colegio» → la flecha sigue hacia el noreste, a Hibernalia
        dict(tipo="flecha", de=[lbr[0] + .02, lbr[1] - .002], a=[lbr[0] + .055, lbr[1] - .026], t0=tCam - .1, dur=.8,
             color="#8e1b14", oro="#e9d9a8", borde="#1a0c08", ancho=.6, arco=.22, curva=.1,
             op=[[tCam, 1], [g1 - .5, 1], [g1 - .15, 0]]),
        dict(tipo="letrero", texto="COLEGIO DE HIBERNALIA", estilo="cinta", u=lbr[0] + .056, v=lbr[1] - .038, t0=tCol - .15,
             t1=g1 - .3, px=66),
    ]
    cam = [dict(t=g0, u=.44, v=.345, dist=44, incl=56, giro=-6),
           dict(t=tLab + .2, u=.46, v=.372, dist=20, incl=56, giro=-5),
           dict(t=tMur + .2, u=.462, v=.37, dist=19, incl=66, giro=-4),
           dict(t=tCam, u=.478, v=.36, dist=22, incl=64, giro=-3),
           dict(t=g1, u=.49, v=.352, dist=29, incl=62, giro=-3)]
    toma("at_p9", g0, g1, capas, cam, desenfoque=[[g0, 7], [tLbr, 8], [g1, 7]], focoRango=.22,
         estrella="«un laberinto de muros de piedra» → los muros brotan del papel en anillos con su hueco → principio 1")


# ======================================================================= at_p8 · 510,0-518,5 · la Mina de la Posibilidad Fugaz
# «En la Grieta, al este de Riften, hay una mina abandonada. Y según su propio diario, dentro no hay nada.»
def at_p8():
    k = "p8_1"; g0, g1 = 510.0, 518.5; l = _loc(g0)
    tGri, tEst, tRif, tMin, tAba = W(k, "grieta"), W(k, "este"), W(k, "riften"), W(k, "mina"), W(k, "abandonada")
    tSeg, tPro, tDia, tDen, tNad = W(k, "segun"), W(k, "propio"), W(k, "diario"), W(k, "dentro"), W(k, "nada")
    mina, rif = U("mina"), U("riften")
    # las vetas: de la boca (oeste) al fondo (este) por dos galerías
    vetas = [[mina[0] + du, mina[1] + dv, s_] for du, dv, s_ in
             ((0, 0, 0), (.002, -.0015, .12), (.0045, -.0025, .25), (.007, -.002, .38), (.009, -.004, .5), (.011, -.0055, .62),
              (.0045, .002, .3), (.0068, .0042, .45), (.0088, .0058, .6), (.0108, .0062, .75), (.013, -.0068, .82),
              (.0125, .0078, .9), (.0145, .0035, 1.0))]
    capas = [
        PAPEL(gris=[[g0, .23], [tMin, .19], [tNad, .25], [g1, .23]]),
        LOSA("rift", [[tGri - .1, 0], [tGri + .7, 1.4], [tNad + .3, 1.4], [g1 - .3, 0]], [[tGri - .2, 0], [tGri + .25, 1]],
             [[tGri - .2, 0], [tGri - .1, 1]], centro=mina),
        polvo(tGri, .8, poligono=COM["rift"], n=46, trozos=12, tam=1.5, vel=1.3, sube=1.2, semilla=81),
        dict(tipo="flecha", de=[rif[0] + .007, rif[1] - .004], a=[mina[0] - .004, mina[1] + .001], t0=tEst - .1, dur=.7,
             color="#8e1b14", oro="#e9d9a8", borde="#1a0c08", ancho=.55, arco=.5, curva=.15,
             op=[[tEst, 1], [tAba + .3, 1], [tAba + .8, 0]]),
        # ★ «una mina… dentro no hay nada» → las vetas de oro se encienden en ola por las galerías… y en «nada» se apagan
        dict(tipo="vetas_oro_e1", vetas=vetas, t0=tMin - .1, dur=1.1, t1=tNad - .05, durApaga=.5, tam=.55, brillo=1.8,
             color="#ffcf4a", dy=.2, semilla=33,
             estrella="«dentro no hay nada» → las vetas de oro se encienden por la mina y se apagan en «nada» → principio 6"),
        # «según su propio diario» → el diario del minero cae junto a la boca
        dict(tipo="carta_cae_f", u=mina[0] - .004, v=mina[1] + .006, t0=tPro - .25, dur=.6, alto=5, tam=2.5, giro=-12,
             para="DIARIO", sub="de la mina", t1=g1 - .35, dy=.05, semilla=8),
    ]
    cam = [dict(t=g0, u=.86, v=.745, dist=42, incl=58, giro=8),
           dict(t=tRif + .2, u=.895, v=.772, dist=30, incl=58, giro=-6),
           dict(t=tMin + .2, u=.924, v=.762, dist=15, incl=58, giro=-5),
           dict(t=tDia + .1, u=.921, v=.764, dist=15, incl=67, giro=-4),
           dict(t=tNad + .1, u=.924, v=.762, dist=14, incl=58, giro=-4),
           dict(t=g1, u=.91, v=.77, dist=27, incl=59, giro=-3)]
    toma("at_p8", g0, g1, capas, cam, desenfoque=[[g0, 7], [tMin, 8], [g1, 7]], focoRango=.22,
         estrella="«dentro no hay nada» → las vetas de oro se encienden por la mina y se apagan en «nada» → principio 6")


# ======================================================================= at_p7 · 589,6-602,0 · Gathrik
# «En Hibernalia, al suroeste de la ciudad, está el Túmulo de la Cuaderna del Hierro. Al fondo espera el Señor de la guerra
#  Gathrik, en un trono que da la espalda a la entrada.»
def at_p7():
    k = "p7_1"; g0, g1 = 589.6, 602.0; l = _loc(g0)
    tHib, tSur, tCiu, tTum, tHie = W(k, "hibernalia"), W(k, "suroeste"), W(k, "ciudad"), W(k, "tumulo"), W(k, "hierro")
    tFon, tEsp, tSen, tGat, tTro = W(k, "fondo"), W(k, "espera"), W(k, "senor"), W(k, "gathrik"), W(k, "trono")
    tEsa, tEnt = W(k, "espalda"), W(k, "entrada")
    tum, ciu = U("ironbind"), [.727, .209]
    entrada = [tum[0] + .001, tum[1] + .013]               # la boca del túmulo, al sur (la que mira a la cámara)
    capas = [
        PAPEL(gris=[[g0, .23], [tTum, .19], [g1, .23]]),
        LOSA("winterhold", [[g0, 0], [tHib + .8, 1.4], [tEnt + .3, 1.4], [g1 - .3, 0]], [[g0 - .1, 0], [tHib + .3, 1]],
             [[g0 - .1, 0], [g0, 1]], centro=tum),
        polvo(g0 + .1, .8, poligono=COM["winterhold"], n=44, trozos=12, tam=1.5, vel=1.3, sube=1.2, semilla=91),
        dict(tipo="flecha", de=[ciu[0] - .004, ciu[1] + .006], a=[tum[0] + .008, tum[1] - .006], t0=tSur - .1, dur=.9,
             color="#8e1b14", oro="#e9d9a8", borde="#1a0c08", ancho=.6, arco=.6, curva=-.12,
             op=[[tSur, 1], [tHie + .2, 1], [tHie + .7, 0]]),
        dict(tipo="letrero", texto="TÚMULO DE LA CUADERNA DEL HIERRO", estilo="oro", u=tum[0], v=tum[1] + .04,
             t0=tTum - .15, t1=tSen + .1, px=44),
        # «el Señor de la guerra Gathrik» → su retrato flota sobre el túmulo como un objeto que se recoge
        dict(tipo="medallon_er7", imagen=f"{IMG}/gathrik_izq.png", imagen2=f"{IMG}/gathrik_der.png", junta=0, u=tum[0],
             v=tum[1], dy=[[tEsp - .2, 2.4], [g1, 2.4]], alto=3.4, izq=[[0, 1]], der=[[0, 1]], sep=[[0, 0]], t0=tEsp - .2,
             t1=g1 - .45, color="#bfe6ff", sombra=.4, vaiven=.05),
        # ★ «un trono que da la espalda a la entrada» → su mirada sale hacia el fondo… y la entrada queda a su espalda
        dict(tipo="mirada", de=[tum[0] + .002, tum[1] - .003], a=[tum[0] + .022, tum[1] - .04], dyDe=1.3, dyA=.5, t0=tEsa - .2,
             dur=.7, t1=g1 - .4, color="#7fc4ff", ancho=.5,
             estrella="«da la espalda a la entrada» → su mirada sale hacia el fondo y la entrada queda detrás → principio 4"),
        dict(tipo="flecha", de=[entrada[0], entrada[1] + .022], a=entrada, t0=tEsa + .3, dur=.5, color="#8e1b14",
             oro="#e9d9a8", borde="#1a0c08", ancho=.5, arco=.3, curva=0, op=[[tEnt, 1], [g1 - .45, 1], [g1 - .15, 0]]),
    ]
    cam = [dict(t=g0, u=.71, v=.245, dist=34, incl=60, giro=-4),
           dict(t=tSur + .5, u=.665, v=.295, dist=33, incl=60, giro=-4),
           dict(t=tTum + .3, u=.648, v=.335, dist=21, incl=60, giro=-3),
           dict(t=tGat, u=.648, v=.328, dist=18, incl=60, giro=22, sobre=3.2),
           dict(t=tEsa, u=.652, v=.322, dist=19, incl=51, giro=22, sobre=2.2),
           dict(t=g1, u=.655, v=.325, dist=28, incl=53, giro=20)]
    toma("at_p7", g0, g1, capas, cam, desenfoque=[[g0, 7], [tGat, 8], [g1, 7]], focoRango=.22,
         estrella="«da la espalda a la entrada» → su mirada sale hacia el fondo y la entrada queda detrás → principio 4")


# ======================================================================= at_p6 · 639,5-653,3 · los pilares
# «En Carrera Blanca, al sureste del Campamento del Árbol Somnoliento, hay unas ruinas sin nombre: piedras enormes, y tres
#  pilares giratorios con una serpiente, una ballena y un águila.»
def at_p6():
    k = "p6_1"; g0, g1 = 639.5, 653.3; l = _loc(g0)
    tCar, tSur, tCam, tSom = W(k, "carrera"), W(k, "sureste"), W(k, "campamento"), W(k, "somnoliento")
    tRui, tNom, tPie, tEno = W(k, "ruinas"), W(k, "nombre"), W(k, "piedras"), W(k, "enormes")
    tTre, tPil, tGir = W(k, "tres"), W(k, "pilares"), W(k, "giratorios")
    tSer, tBal, tAgu = W(k, "serpiente"), W(k, "ballena"), W(k, "aguila")
    pil, cam_ = U("pilares"), U("sleeping")
    capas = [
        PAPEL(gris=[[g0, .23], [tPil, .19], [g1, .23]]),
        LOSA("whiterun", [[tCar - .1, 0], [tCar + .7, 1.3], [tAgu + .2, 1.3], [g1 - .25, 0]], [[tCar - .2, 0], [tCar + .25, 1]],
             [[tCar - .2, 0], [tCar - .1, 1]], centro=pil),
        polvo(tCar, .8, poligono=COM["whiterun"], n=44, trozos=12, tam=1.5, vel=1.3, sube=1.2, semilla=101),
        dict(tipo="flecha", de=[cam_[0] - .004, cam_[1] - .004], a=[pil[0] - .002, pil[1] - .002], t0=tSur - .1, dur=.8,
             color="#8e1b14", oro="#e9d9a8", borde="#1a0c08", ancho=.6, arco=.15, curva=.15, op=[[tSur, 1], [tRui + .2, 1], [tRui + .6, 0]]),
        dict(tipo="letrero", texto="RUINAS SIN NOMBRE", estilo="placa", u=pil[0], v=pil[1] + .036, t0=tRui - .12,
             t1=tTre + .1, px=50),
        # «piedras enormes» + ★ «tres pilares giratorios con una serpiente, una ballena y un águila»
        dict(tipo="pilares_t6", u=pil[0], v=pil[1], sep=1.45, radio=.46, alto=2.9, t0=tPil - .2, sube=.7,
             paradas=[l(tSer + .02), l(tBal + .02), l(tAgu - .1)], frena=.9, vel=7, glifos=["serpiente", "ballena", "aguila"],
             t1=g1 - .5, hunde=.45, piedras=dict(t=l(tPie - .1), n=7, radio=4.2, tam=.85), semilla=6,
             estrella="«tres pilares giratorios con una serpiente, una ballena y un águila» → giran y frenan en su animal "
                      "→ principio 6"),
    ]
    cam = [dict(t=g0, u=.45, v=.53, dist=44, incl=58, giro=6),
           dict(t=tSur + .3, u=.42, v=.56, dist=30, incl=58, giro=6),
           dict(t=tRui + .2, u=.427, v=.575, dist=26, incl=58, giro=-7),
           dict(t=tPie + .3, u=.427, v=.574, dist=17, incl=58, giro=-6, sobre=.8),
           dict(t=tSer, u=.427, v=.575, dist=14.5, incl=49, giro=-5, sobre=1.7),
           dict(t=tAgu + .1, u=.427, v=.575, dist=14, incl=49, giro=-5, sobre=1.7),
           dict(t=g1, u=.43, v=.572, dist=25, incl=53, giro=-4)]
    toma("at_p6", g0, g1, capas, cam, desenfoque=[[g0, 7], [tPil, 8], [g1, 7]], focoRango=.22,
         estrella="«tres pilares giratorios con una serpiente, una ballena y un águila» → giran y frenan en su animal "
                  "→ principio 6")


# ======================================================================= at_p5 · 732,6-746,5 · Kagrumez (Solstheim)
# «En Solstheim, al sur del Templo de Miraak, están las ruinas enanas de Kagrumez. Al fondo, una puerta que, según quien la
#  encontró, nadie ha abierto desde los tiempos de los enanos.»
# Solstheim no sale en el papel de Skyrim: maqueta-esquema en isla de papel a su rumbo real desde el borde (§9.5), en la
# esquina noreste del Mar de los Fantasmas, con la travesía del barco desde Ventalia. Acaba en 746,5 (en 746,7 entra la
# animación de la cerradura de gemas de efectos.py).
def at_p5():
    k = "p5_1"; g0, g1 = 732.6, 746.5; l = _loc(g0)
    tSol, tSur, tTem, tMir, tEst = W(k, "solstheim"), W(k, "sur"), W(k, "templo"), W(k, "miraak"), W(k, "estan")
    tRui, tEna, tKag, tFon, tPue = W(k, "ruinas"), W(k, "enanas"), W(k, "kagrumez"), W(k, "fondo"), W(k, "puerta")
    tSeg, tEnc, tNad, tAbi, tTie, tEnn = W(k, "segun"), W(k, "encontro"), W(k, "nadie"), W(k, "abierto"), W(k, "tiempos"), W(k, "enanos")
    isla_c = [.955, .105]
    isla = circulo(isla_c, .026, 26, semilla=11)
    temp, kag = [.953, .082], [.957, .124]
    win = U("windhelm")
    capas = [
        PAPEL(gris=[[g0, .23], [tSol + .5, .2], [g1, .23]]),
        # la travesía: de Ventalia al noreste, mar adentro, hasta la isla
        dict(tipo="flecha", de=[win[0] + .01, win[1] - .012], a=[isla_c[0] - .02, isla_c[1] + .03], t0=g0 + .05, dur=1.1,
             color="#8e1b14", oro="#e9d9a8", borde="#1a0c08", ancho=.8, arco=1.0, curva=.2,
             op=[[g0, 1], [tTem, 1], [tTem + .5, 0]]),
        LOSA("falkreath", [[tSol - .05, 0], [tSol + .8, 1.3], [tEnn + .1, 1.3], [g1 - .3, 0]], [[tSol - .1, 0], [tSol + .3, 1]],
             [[tSol - .1, 0], [tSol, 1]], poligono=isla, grosor=.9, centro=isla_c),
        polvo(tSol + .1, .8, poligono=isla, n=40, trozos=10, tam=1.3, vel=1.1, sube=1.0, color="#e8eef5", semilla=111),
        # «el Templo de Miraak» → su estandarte se desenrolla al norte de la isla (la imagen del templo, del juego)
        dict(tipo="estandarte", u=temp[0], v=temp[1], giro=-4, alto=4.4, ancho=2.6, largo=3.4, t0=tTem - .1, dur=.9,
             textura=f"{IMG}/templo_miraak_pendon.png", colorRollo="#3a2a14", op=[[tFon - .3, 1], [tFon + .3, 0]]),
        # «las ruinas enanas de Kagrumez»
        dict(tipo="letrero", texto="KAGRUMEZ", sub="RUINAS ENANAS", estilo="cartel", u=kag[0] - .006, v=kag[1] + .034,
             t0=tKag - .15, t1=tSeg + .2, px=54),
        # ★ «una puerta que nadie ha abierto desde los tiempos de los enanos» → la puerta del V sale del suelo con su
        # candado… que nunca cae
        dict(tipo="puerta", u=kag[0], v=kag[1], alto=2.6, giro=0, t0=tPue - .25, color="#ffb24a", numero="V",
             piedra="#6b6456", intensidad=5, semilla=5, candado=[l(tNad - .15), 1e4], pulsos=[l(tAbi), l(tTie)],
             op=[[tEnn + .1, 1], [g1 - .25, 0]],
             estrella="«nadie ha abierto desde los tiempos de los enanos» → la puerta del V con su candado que nunca "
                      "cae → principio 5"),
    ]
    capas += [
        # «nadie ha abierto» → el polvo de siglos sale por las rendijas de la puerta cerrada
        polvo(tNad - .1, .9, u=kag[0], v=kag[1] + .004, radio=.004, n=34, trozos=0, tam=.8, vel=.5, sube=.9, color="#cbbf9f",
              semilla=113),
        # «desde los tiempos de los enanos» → un anillo de luz de latón late desde la puerta, como la maquinaria enana
        dict(tipo="nova", u=kag[0], v=kag[1], radio=2.4, color="#ffb24a", t0=tTie - .15, t1=g1 - .4, cada=.8, dy=.05)]
    cam = [dict(t=g0, u=.80, v=.36, dist=50, incl=58, giro=10),
           dict(t=tSol + .5, u=.90, v=.20, dist=52, incl=60, giro=10),
           dict(t=tTem, u=.952, v=.1, dist=26, incl=60, giro=8, sobre=2.6),
           dict(t=tKag, u=.955, v=.112, dist=23, incl=60, giro=-6),
           dict(t=tPue + .2, u=.957, v=.118, dist=14, incl=66, giro=-5),
           dict(t=tAbi, u=.957, v=.118, dist=14, incl=55, giro=-5),
           dict(t=g1, u=.93, v=.16, dist=40, incl=58, giro=-4)]
    toma("at_p5", g0, g1, capas, cam, desenfoque=[[g0, 7], [tPue, 8], [g1, 7]], focoRango=.22,
         estrella="«nadie ha abierto desde los tiempos de los enanos» → la puerta del V con su candado que nunca cae "
                  "→ principio 5")


TOMAS = {"at_gancho": at_gancho, "at_p15": at_p15, "at_p14": at_p14, "at_p13a": at_p13a, "at_p13b": at_p13b,
         "at_p12": at_p12, "at_p11a": at_p11a, "at_p11b": at_p11b, "at_p10": at_p10, "at_p9": at_p9, "at_p8": at_p8,
         "at_p7": at_p7, "at_p6": at_p6, "at_p5": at_p5}

if __name__ == "__main__":
    pedidas = sys.argv[1:] or list(TOMAS)
    lp = os.path.join(AQUI, "tomas", "_lista.json")
    if os.path.exists(lp):
        LISTA.update(json.load(open(lp, encoding="utf-8")))
    for n in pedidas:
        TOMAS[n]()
        print(f"  {n}: {LISTA[n][0]}-{LISTA[n][1]} s")
    json.dump(dict(sorted(LISTA.items(), key=lambda kv: kv[1][0])), open(lp, "w", encoding="utf-8"), indent=1)
