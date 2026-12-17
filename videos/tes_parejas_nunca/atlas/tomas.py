# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de tes_parejas_nunca (17-dic-2026): «15 PAREJAS de Skyrim con las que NUNCA debes casarte».
Infraestructura copiada de tes_recompensas_nunca/atlas/tomas.py (helpers W/F/E/U/toma/PAPEL/LOSA/polvo/DIO_CAPAS); las
FORMAS no (§R58). Idea fuerza de TODO el Atlas (PLAN.md): el LAZO DE MARA = cordón trenzado de oro que te ata a cada pareja;
la trampa lo pone ROJO y lo revienta en su pueblo. Modelos REALES de Skyrim SE (§8.17) en videos/_kit_atlas3d/modelos_tes/.
Todo en SEGUNDOS GLOBALES anclado a las palabras de la voz (../timeline.json; sin él, atlas/_timeline_estimado.json).
  PYTHONUTF8=1 python videos/tes_parejas_nunca/atlas/tomas.py [toma …]  → atlas/tomas/*.json + _lista.json
  python nucleo/atlas3d/turno.py --yo tes_parejas_nunca "bash videos/tes_parejas_nunca/atlas/render_lote.sh <toma …>"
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
PEG = "/videos/tes_parejas_nunca/pegatinas"
IMG = "/videos/tes_parejas_nunca/atlas/img"
GIRO_MAX = 35
SOL = [-40, 70, -30]

# ------------------------------------------------------------------ voz: palabras con su segundo ABSOLUTO
_TLR = os.path.join(V, "timeline.json")
_TLE = os.path.join(AQUI, "_timeline_estimado.json")      # solo para la PRUEBA del gancho mientras no hay voz
ESTIMADO = not os.path.exists(_TLR)
TL = json.load(open(_TLR if not ESTIMADO else _TLE, encoding="utf-8")) if (os.path.exists(_TLR) or os.path.exists(_TLE)) else {"escenas": []}
if ESTIMADO:
    print("  AVISO: sin timeline.json → tiempos ESTIMADOS (_timeline_estimado.json); rehacer con la voz real")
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
          "riften": [.877, .787], "puente": [.2555, .274], "whiterun": [.544, .515]}   # heredados de tes_recompensas_nunca (rev/)        # rev/g_riften.jpg, rev/g_cuatro.jpg
AJUSTE = {"dawnguard": [.925, .79]}     # lo que el cálculo de UESP deje en la raya o fuera de su comarca dibujada (mirarlo en rev/)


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
          "zoom", "marcha", "focoK", "quema", "tuyo", "grosor")       # grosor = lazo_mara (17-dic)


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
        for m in (c.get("marcas", []) or []) + (c.get("items", []) or []):   # equis_tesoro / anillo_razas
            for k in ("t", "t0", "t1", "rompe"):                              # rompe = lazo_mara (17-dic)
                if isinstance(m, dict) and isinstance(m.get(k), (int, float)):
                    m[k] = L(m[k])
        for k in ("funde", "recarga"):                                        # tramos_gemelos / pedestal_recarga
            if isinstance(c.get(k), (int, float)):
                c[k] = L(c[k])
        for k in ("oro", "marca"):                                            # [i, t]
            if isinstance(c.get(k), list) and len(c[k]) == 2:
                c[k] = [c[k][0], L(c[k][1])]
        if c.get("tipo") == "reloj_tramos" and isinstance(c.get("fija"), list):
            c["fija"] = [c["fija"][0], L(c["fija"][1])]
        if isinstance(c.get("salto"), list):                                  # clones_arco [i, t, texto]
            c["salto"] = [c["salto"][0], L(c["salto"][1])] + c["salto"][2:]
        for k in ("fantasma", "fijo", "veces"):                               # colmillo [v, t, txt] / [txt, t]
            q = c.get(k)
            if isinstance(q, list) and c.get("tipo") in ("colmillo_medidor", "balanza_monedas"):
                c[k] = [L(x) if j == (1) and isinstance(x, (int, float)) else x for j, x in enumerate(q)]
        if c.get("tipo") in ("colmillo_medidor", "pedestal_recarga"):
            for k in ("llena", "gasta"):
                if isinstance(c.get(k), list):
                    c[k] = [[L(a), b] for a, b in c[k]]
        for k in ("sectores", "lados", "fichas"):                             # listas de dicts con t
            if isinstance(c.get(k), list):
                for q in c[k]:
                    if isinstance(q, dict) and isinstance(q.get("t"), (int, float)):
                        q["t"] = L(q["t"])
        if isinstance(c.get("paradas"), list):                                # tragaperras
            c["paradas"] = [[L(a), b] for a, b in c["paradas"]]
        if isinstance(c.get("rapido"), list):
            c["rapido"] = [[L(a), L(b)] for a, b in c["rapido"]]
        if isinstance(c.get("revela"), (int, float)):                         # etiquetas_nivel
            c["revela"] = L(c["revela"])
        if isinstance(c.get("crecer"), list) and len(c["crecer"]) == 2:       # arboles: [t, t]
            c["crecer"] = [L(c["crecer"][0]), L(c["crecer"][1])]
        if isinstance(c.get("ficha"), dict):                                  # escalera_niveles
            for k in ("t0", "t1"):
                if isinstance(c["ficha"].get(k), (int, float)):
                    c["ficha"][k] = L(c["ficha"][k])
        for k in ("congela", "grieta"):                                       # contador_hielo (16-dic)
            if isinstance(c.get(k), (int, float)):
                c[k] = L(c[k])
        if isinstance(c.get("fantasma"), list) and len(c["fantasma"]) > 1 and c.get("tipo") == "contador_hielo":
            c["fantasma"] = [c["fantasma"][0], L(c["fantasma"][1])]
        for k in ("mordida", "tc", "lunas"):                                  # pasaporte_dlg / cara_cita / circulo_lobo
            if isinstance(c.get(k), (int, float)):
                c[k] = L(c[k])
        if isinstance(c.get("cara"), dict) and isinstance(c["cara"].get("t0"), (int, float)):
            c["cara"]["t0"] = L(c["cara"]["t0"])
        if isinstance(c.get("cuenta"), list):                                 # monedas_dlg
            c["cuenta"] = [[L(a), b] for a, b in c["cuenta"]]
        for f in c.get("figuras", []) or []:          # retratos_dlg
            for k in ("t0", "t1", "tacha", "cura", "garra"):
                if isinstance(f.get(k), (int, float)):
                    f[k] = L(f[k])
            if isinstance(f.get("gris"), list):
                f["gris"] = [[L(a), b] for a, b in f["gris"]]
        for p in c.get("puntos", []) or []:          # rumor_dlg (dicts con t opcional)
            if isinstance(p, dict) and isinstance(p.get("t"), (int, float)):
                p["t"] = L(p["t"])
        for k in ("foco", "apaga"):
            if isinstance(c.get(k), dict) and isinstance(c[k].get("t"), (int, float)):
                c[k]["t"] = L(c[k]["t"])
        if isinstance(c.get("pulsos"), list):                                 # velo_verde (17-dic)
            c["pulsos"] = [L(x) for x in c["pulsos"]]
        if isinstance(c.get("camina"), list):                                 # modelo que camina [[t, u, v]]
            c["camina"] = [[L(q[0])] + list(q[1:]) for q in c["camina"]]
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





TOMAS = {}
CARA = lambda slug: f"{IMG}/{slug}_cara.png"


# ------------------------------------------------------------------ modelos del juego (§8.17)
MT = "/videos/_kit_atlas3d/modelos_tes/"
ARMA = {   # objeto del video → .glb (ver PLAN.md § 2; los genera atlas/sacar_modelos.py dentro de turno.py). Armas: escala ≈ .02
    "escalofrio": MT + "obj_escalofrio.glb", "hoja_ruisenor": MT + "obj_hoja_ruisenor.glb", "arco_ruisenor": MT + "obj_arco_ruisenor.glb",
    "armadura_ruisenor": MT + "obj_armadura_ruisenor.glb", "hoja_negra_gauldur": MT + "obj_espada_antigua.glb",   # draugrsword (no el magicsword)
    "arco_negro_gauldur": MT + "obj_arco_negro_gauldur.glb", "filo_livido": MT + "obj_espada_antigua.glb",
    "amuleto_articulacion": MT + "obj_amuleto_articulacion.glb", "azote_dragones": MT + "obj_azote_dragones.glb",
    "espada_miraak": MT + "obj_espada_miraak.glb", "mascara_miraak": MT + "obj_mascara_miraak.glb", "aro_mago": MT + "obj_aro_mago.glb",
    "daga_valdr": MT + "obj_daga_valdr.glb", "escudo_ensangrentados": MT + "obj_escudo_ensangrentados.glb",
    "espada_harkon": MT + "obj_espada_harkon.glb", "vitrina": MT + "vitrina.glb", "cofre_noble": MT + "cofre_noble.glb",
}
SANGRE = "[Bb]lood|^Scb"      # `oculta` de la capa modelo: mallas de sangre (rayas moradas/verdes) de Escalofrío, Ruiseñor, draugrsword
HACHAS = [(1, "hierro"), (4, "acero"), (7, "orco"), (13, "enano"), (20, "elfico"), (28, "cristal"), (37, "ebano"), (47, "daedrico")]
HACHA = {nv: MT + f"hacha_{i + 1}_{m}.glb" for i, (nv, m) in enumerate(HACHAS)}     # Hacha de Carrera Blanca: material por nivel
ESPADA_THANE = {m: MT + f"espada_{m}.glb" for m in ("hierro", "acero", "ebano", "daedrica")}
MATORRAL = [MT + n + ".glb" for n in ("matorral", "arbusto_amarillo", "arbusto_tundra", "arbusto_seco")]
PINOS = [MT + "pino05.glb", MT + "pino03.glb"]
ROCAS = [MT + "roca_l01.glb", MT + "roca_l03.glb", MT + "rocas_l01.glb"]


def DIORAMA(nombre):
    """terreno real de un lugar (atlas/diorama/<nombre>.json de terreno.py): dict con uv, escala, estiraY, nivel_centro…"""
    p = os.path.join(AQUI, "diorama", nombre + ".json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def uv_juego(ter, x, y):
    """coordenadas del juego → u, v con la MISMA escala del terreno/ciudad (como _atlas_tes_modelos)."""
    C, K, (CX, CY) = ter["uv"], ter["escala"], ter["centro"]
    return [round(C[0] + (x - CX) * K / 100, 5), round(C[1] - (y - CY) * K / 75.0, 5)]

# ======================================================================= TOMAS (se dirigen con timeline.json)


def _disco(u, v, r, n=24):
    return [[round(u + r * math.cos(a) / 100, 5), round(v + r * math.sin(a) / 75.0, 5)] for a in [i * 2 * math.pi / n for i in range(n)]]


def DIO_CAPAS(nombre, tS, tL, tB, tF, arboles, roca="#6c675f", agua=None, ciudad=None, cielo=("#5d6b78", "#d8c9a6"),
              niebla="#c9b99a", densidad=.014):
    """el lugar BROTA con su relieve real (§R73: solo la zona, con acantilado) y vuelve al papel sin corte:
    tS→tL sube, tB→tF baja. arboles = [(modelos, n, alto, hueco)]. Devuelve (capas, ter, alto_juego)."""
    ter = DIORAMA(nombre)
    pol = json.load(open(os.path.join(AQUI, "diorama", nombre + "_pol.json"), encoding="utf-8"))
    C, K, EXG = ter["uv"], ter["escala"], ter["estiraY"]
    R = f"/videos/tes_parejas_nunca/atlas/diorama/{nombre}"
    rel = [[tS, 0], [tL, 1], [tB, 1], [tF, 0]]
    d = dict(tipo="diorama", caja=ter["caja"], textura=MAPA8K, altura=f"{R}_alt.png", pintura=f"{R}_pin.png", poligono=pol,
             alto=ter["alto"], zocalo=ter["zocalo"], exagera=1.0, suavizar=.8, borde=1.6, segs=560, estratos=1.2, roca=roca,
             paredK=1, relieve=rel, pinturaK=[[tS, 0], [tL, .62], [tB, .62], [tF, 0]],
             op=[[tS - .05, 0], [tS + .3, 1], [tF - .1, 1], [tF + .2, 0]])
    if agua:
        d.update(aguaMapa=f"{R}_agua.png", agua=agua)
    capas = [d]
    for i, (mods, n, alto, hueco) in enumerate(arboles):
        capas.append(dict(tipo="arboles", poligono=pol, huecos=[_disco(C[0], C[1], hueco)] if hueco else [], n=n, modelos=mods,
                          alto=alto, semilla=11 + 2 * i, crecer=[tS + .1 + .1 * i, tL], op=[[tB, 1], [tF - .2, 0]]))
    if ciudad:
        capas.append(dict(tipo="modelo", gltf=MT + ciudad, u=C[0], v=C[1], escala=K, estiraY=EXG, nivel=0, giro=0, mancha=False,
                          t0=tS + .15, t1=tF - .15, entra="sube"))
    capas.append(dict(tipo="ambiente", cielo=dict(arriba=cielo[0], abajo=cielo[1], op=[[tS, 0], [tL, 1], [tB, 1], [tF, 0]]),
                      niebla=dict(color=niebla, densidad=[[tS, 0], [tL, densidad], [tB, densidad], [tF, 0]])))
    alto_juego = lambda z: round(ter["zocalo"] + K * EXG * (z - ter["hmin"]), 3)
    return capas, ter, alto_juego

MAMULETO = MT + "obj_amuleto_mara.glb"         # ReligiousMaraLove 000C891B (sacar_modelos.py)

# Las 15 parejas (investigacion.md, cuenta regresiva) → su pueblo en el papel; varias del mismo pueblo se abren en abanico
PAREJAS = [(15, "Onmund", "colegio"), (14, "Brelyna", "colegio"), (13, "Sondas", "darkwater"), (12, "Angrenor", "windhelm"),
           (11, "Ysolda", "whiterun"), (10, "Mjoll", "riften"), (9, "Camila", "riverwood"), (8, "Anwen", "markarth"),
           (7, "Benor", "morthal"), (6, "Jordis", "solitude"), (5, "Uthgerd", "whiterun"), (4, "Revyn", "windhelm"),
           (3, "Vilkas", "jorrvaskr"), (2, "Taarie", "solitude"), (1, "Muiri", "markarth")]
# otros casaderos SIN trampa (lazo que se queda dorado; sin rótulo): Farkas (el que SÍ, cierre), Sylgja, Dravynea, Temba, Faida
OTROS = [("Farkas", "jorrvaskr"), ("Sylgja", "shors"), ("Dravynea", "kynesgrove"), ("Temba", "ivarstead"), ("Faida", "puente")]


def _abanico(lista):
    """puntos finales: si varios caen en el mismo pueblo, se separan en un abanico chico alrededor de su ícono."""
    cuenta, out = {}, []
    for nombre, lugar in lista:
        i = cuenta.get(lugar, 0); cuenta[lugar] = i + 1
        u, v = U(lugar)
        a = i * 2.1 + .6
        out.append([round(u + (.006 * math.cos(a) if i else 0), 4), round(v + (.008 * math.sin(a) if i else 0), 4)])
    return out


# ======================================================================= at_gancho · intro_2-4 (≈ 12-29 s; guion congelado)
# «Así que con quién te casas es la decisión más permanente de toda tu partida. / Hoy, quince parejas de Skyrim con las que
#  nunca debes casarte. Y al final, la única que sí. / Y quédate hasta el número uno: solo se casa contigo si antes matas a
#  alguien por ella.»   (intro_0-1 = gameplay real + promesa; reglas_0 «Todo empieza en Riften…» = clip de Maramal)
# «con quién te casas… permanente» → el AMULETO DE MARA real baja del cielo y se queda colgado muy alto sobre Skyrim, como
# un sol; contrapicado desde el papel (ingrediente 6) con su luz dorada que toca el mapa; «toda tu partida» → placa.
# «quince parejas» → ★ LAZO_MARA: dieciséis cordones trenzados de oro caen del amuleto a cada pueblo (un mayo/tienda sobre
# Skyrim) mientras la cámara sube y se abre; «nunca debes casarte» → quince se ponen ROJOS y revientan en cascada y dejan
# una brasa roja en su pueblo; «la única que sí» → queda UN cordón de oro (Jorrvaskr, sin nombre: no se adelanta) que se
# enciende; «número uno… matas a alguien» → la cámara vuela a Markarth: la brasa del n.º 1 se aviva roja sangre, «1».
def at_gancho():
    k2, k3, k4 = "intro_2", "intro_3", "intro_4"
    g1 = E(k4) + .4
    g0 = max(F(k2) - .2, g1 - 19.9)                    # ≤ 20 s sin clip (análisis 17-dic)
    tPer, tPar = W(k2, "permanente"), W(k2, "partida")
    tQui, tNun, tFin, tSi = W(k3, "quince"), W(k3, "nunca"), W(k3, "final"), W(k3, "que", 1)
    tUno, tMat, tEll = W(k4, "uno"), W(k4, "matas"), W(k4, "ella")
    AM = [.53, .5]                                      # el amuleto cuelga sobre el centro de Skyrim
    hAm = 5.0
    dest = _abanico([(n, l) for _, n, l in PAREJAS] + [("Farkas", "jorrvaskr")])
    iFar = len(dest) - 1
    items = []
    for i, (u, v) in enumerate(dest):
        it = dict(u=u, v=v, dy=.1, t=round(tQui + .1 + .06 * i, 3), corte=round(.55 + .3 * ((i * 7) % 5) / 4, 3))
        if i < len(PAREJAS):
            it["rompe"] = round(tNun - .05 + .11 * i, 3)
        items.append(it)
    MK, JO = U("markarth"), U("jorrvaskr")
    capas = [PAPEL(gris=[[g0, .16], [tQui, .2], [tNun + 1.5, .26]]),
        dict(tipo="modelo", gltf=MAMULETO, u=AM[0], v=AM[1], ancho=11.0, dy=hAm, tumba=90, opaco=True, mancha=False,
             t0=g0, t1=g1 + 1, giro=200, entra="cae", vuela=[.25, 1.3], brillo="#ffd98a", brilloK=.18),
        dict(tipo="luz", u=AM[0], v=AM[1], dy=hAm - 1, color="#ffcf73",
             intensidad=[[g0, 0], [g0 + .6, 14], [tNun, 14], [tNun + .6, 6], [tSi, 10], [g1, 8]], dist=26, decae=1.4),
        dict(tipo="letrero", texto="PARA TODA LA PARTIDA", estilo="tinta", entrada="clavo", u=AM[0] + .03, v=AM[1] + .004, dy=hAm + 1.4,
             t0=tPer - .1, t1=tQui - .2, px=64),
        dict(tipo="lazo_mara", de=[AM[0], AM[1], hAm + .6], items=items, dur=1.25, arco=-.05,
             grosor=[[tQui, .07], [tQui + 1.2, .16], [tUno, .17], [tMat + .6, .1]], t1=g1 + 1,
             estrella="«quince parejas… nunca debes casarte… la única que sí» → del Amuleto de Mara colgado sobre Skyrim caen "
                      "16 cordones trenzados a cada pueblo; 15 se ponen rojos y revientan, uno queda de oro → lazo_mara (capa nueva) → principio 2"),
        dict(tipo="letrero", texto="15 CON TRAMPA", estilo="runa", entrada="barrido", u=AM[0] - .02, v=AM[1] + .12, dy=3,
             t0=tNun - .1, t1=tFin - .1, px=70),
        dict(tipo="letrero", texto="LA ÚNICA QUE SÍ", estilo="pergamino", entrada="clavo", u=JO[0], v=JO[1] - .04, dy=2.2,
             t0=tSi - .25, t1=tSi + 1.2, px=56),   # rev 17-dic: con t1 = tUno se cortaba en el borde al volar a Markarth
        dict(tipo="luz", u=JO[0], v=JO[1], dy=.6, color="#ffd77a",
             intensidad=[[tFin, 0], [tSi, 60], [tUno - .3, 60], [tUno + .3, 0]], dist=8, decae=1.5),
        dict(tipo="luz", u=MK[0], v=MK[1], dy=.5, color="#ff3a22",
             intensidad=[[tUno - .2, 0], [tMat, 120], [g1, 90]], dist=7, decae=1.6),
        dict(tipo="letrero", texto="Nº 1", estilo="piedra", entrada="escribe", u=MK[0] + .02, v=MK[1] - .035, dy=1.6,
             t0=tUno - .1, t1=g1 + 1, px=110),
    ]
    cam = [dict(t=g0, u=AM[0] + .008, v=AM[1], sobre=hAm + 2.5, dist=12, incl=45, giro=-16),
           dict(t=tPer, u=AM[0] + .012, v=AM[1], sobre=hAm + 2.5, dist=13, incl=45, giro=-12),
           dict(t=tPar + .2, u=AM[0], v=AM[1], sobre=hAm + 1.2, dist=17, incl=46, giro=-9),
           dict(t=tQui + 1.3, u=AM[0], v=AM[1], dist=70, incl=55, giro=2),
           dict(t=tNun + 1.6, u=AM[0], v=AM[1], dist=80, incl=58, giro=8),
           dict(t=tSi + .3, u=.5, v=.5, dist=78, incl=58, giro=11),
           dict(t=tMat - .2, u=MK[0] + .05, v=MK[1] + .01, dist=28, incl=52, giro=20),
           dict(t=g1, u=MK[0] + .04, v=MK[1], dist=22, incl=50, giro=24)]
    toma("at_gancho", g0, g1, capas, cam, desenfoque=[[g0, 3.5], [tQui, 4], [tMat, 5], [g1, 5]], focoRango=.22, fondo="#2a241c",
         ambientacion=True, sol=[-60, 28, -40],
         estrella="«quince parejas… nunca debes casarte… la única que sí» → el Amuleto de Mara cuelga sobre Skyrim y te ata con un "
                  "cordón de oro a cada pareja; 15 revientan en rojo y uno queda → lazo_mara (capa nueva) → principio 2")


TOMAS["at_gancho"] = at_gancho


# ======================================================================= FASE 2 (17-dic, timeline.json real, 940 s)
# Escala medida en la revisión del 17-dic (rev2/rev3): a dist ≈ 38 el cuadro abarca ≈ 0,42 u de ancho y ≈ 0,4 v de fondo;
# la medalla sube desde su punto ≈ 1/3 del cuadro → caras a los LADOS (±0,09 u) y un poco al sur del centro (+0,04 v);
# letreros abajo (+0,1 v); nada al norte del centro (se corta arriba).
def MED(slug, nombre, u, v, t0, t1, alto=9.0, dy=2.0, aro="#e2b54a"):
    return dict(tipo="cara_medalla", u=u, v=v, dy=dy, alto=alto, imagen=CARA(slug), nombre=nombre, aro=aro, t0=t0, t1=t1)


def CAPAS_LOSA(com, cen, g0, g1, brillo="#e2b54a", semilla=61):
    return [LOSA(com, [[g0, 0], [g0 + .8, 1.1], [g1 - .5, 1.1], [g1, .6]], [[g0, 0], [g0 + .3, 1]], [[g0, 0], [g0 + .1, 1]],
                 brillo=brillo, brilloAncho=2.0, centro=cen),
            polvo(g0 + .1, .8, poligono=COM[com], n=40, trozos=10, tam=1.4, vel=1.2, sube=1.1, semilla=semilla)]


def mas(p, du, dv):
    return [round(p[0] + du, 5), round(p[1] + dv, 5)]


# ---------------------------------------------------------------- at_p15 · p15_1-2 (83,2-102,3) · Colegio de Hibernalia
# «El mago nórdico del Colegio de Hibernalia. Le recuperas su amuleto, y se enamora. / El problema: ya casado, cada vez que llegas
#  a casa te saluda con lo mismo. «No debimos perturbar Saarthal». Y lo repite cada pocos minutos. Para siempre.»
# Hibernalia sube en losa fría; Onmund (cara); «su amuleto» → ruta a Saarthal; ★ ECO_BUCLE: la misma placa sale una y otra vez
# del Colegio y se apila en espiral; «para siempre» → cinta.  (El diorama 3D del Colegio se descartó en la revisión: casi todo
# es mar y desde cualquier cámara se ve un tambor oscuro, no el Colegio; ESTADO.md.)
def at_p15():
    k1, k2 = "p15_1", "p15_2"
    g0, g1 = F(k1) - .25, E(k2) + .2
    tCol, tAmu, tEna = W(k1, "colegio"), W(k1, "amuleto"), W(k1, "enamora")
    tCas, tNo, tRep, tSie = W(k2, "casado"), W(k2, "«no"), W(k2, "repite"), W(k2, "siempre")
    C = U("colegio")
    SA = U("saarthal")
    T = mas(C, -.01, .05)
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]])] + CAPAS_LOSA("winterhold", C, g0, g1, brillo="#9fd8ff", semilla=61) + [
        dict(tipo="letrero", texto="COLEGIO DE HIBERNALIA", estilo="oro", entrada="escribe", u=C[0] - .02, v=C[1] + .1, dy=1.2,
             t0=tCol - .1, t1=tCas - .3, px=60),
        MED("onmund", "ONMUND", C[0] + .09, C[1] + .07, tCol + .3, g1 + .5),
        dict(tipo="ruta", ruta=[C, [(C[0] + SA[0]) / 2 + .01, (C[1] + SA[1]) / 2 - .01], SA], t0=tAmu - .1, dur=1.0, color="#c9a245",
             borde="#3a2a08", puntaColor="rgba(255,220,120,1)", puntaColor2="rgba(255,170,40,0)"),
        dict(tipo="letrero", texto="YA CASADOS", estilo="piedra", entrada="gira", u=C[0] + .09, v=C[1] + .12, dy=1.2,
             t0=tCas - .1, t1=tNo - .2, px=58),
        dict(tipo="eco_bucle", u=C[0] - .05, v=C[1] + .03, dy=1.6, texto="«No debimos perturbar Saarthal»", t0=tNo - .1,
             cada=1.15, n=11, radio=4.5, paso=1.1, alto=2.4, rapido=[[tRep, tSie + 1]], t1=g1 + 1,
             estrella="«te saluda con lo mismo… lo repite cada pocos minutos» → la misma placa sale una y otra vez del Colegio y "
                      "se apila en espiral → eco_bucle (capa nueva) → principio 2"),
        dict(tipo="letrero", texto="PARA SIEMPRE", estilo="cinta", entrada="barrido", u=C[0] - .02, v=C[1] + .12, dy=1.2,
             t0=tSie - .15, t1=g1 + 1, px=64),
    ]
    cam = [dict(t=g0, u=T[0], v=T[1], dist=50, incl=56, giro=-24),
           dict(t=tCol + .8, u=T[0], v=T[1], dist=42, incl=53, giro=-16),
           dict(t=tNo, u=T[0], v=T[1] + .01, dist=40, incl=52, giro=-6),
           dict(t=g1, u=T[0], v=T[1] + .01, dist=44, incl=54, giro=6)]
    toma("at_p15", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.2, ambientacion=True,
         sol=[-50, 30, -60],
         estrella="«te saluda con lo mismo… lo repite cada pocos minutos» → la misma frase sale una y otra vez y sube en espiral "
                  "sobre el Colegio → eco_bucle (capa nueva) → principio 2")


# ---------------------------------------------------------------- at_p14 · p14_1 (118,8-132,8) · Hibernalia sin losa
# «También del Colegio. Para enamorarla, la dejas practicar hechizos contigo. El primero te deja la vista verde durante horas. Y si
#  insistes, te convierte en caballo, en vaca y en perro.»
# Brelyna (cara); ★ VELO_VERDE: un velo verde de hechizo se derrama en ondas sobre el mapa desde Hibernalia («vista verde»);
# «insistes» → otro pulso; «caballo… vaca… perro» → tres medallas de criatura se relevan en tu lado.
def at_p14():
    k = "p14_1"
    g0, g1 = F(k) - .2, E(k) + .3
    tCol, tPra, tVer, tIns, tCab, tVac, tPer = (W(k, "colegio"), W(k, "practicar"), W(k, "verde"),
                                                W(k, "insistes"), W(k, "caballo"), W(k, "vaca"), W(k, "perro"))
    col = U("colegio")
    yo = mas(col, -.03, .045)                         # la ciudad de Hibernalia (tú)
    T = mas(col, -.01, .07)
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]]),
        MED("brelyna", "BRELYNA MARYON", col[0] + .08, col[1] + .08, tCol - .1, g1 + .5),
        dict(tipo="letrero", texto="PRÁCTICA DE HECHIZOS", estilo="tinta", entrada="escribe", u=T[0], v=T[1] + .08, dy=1.2,
             t0=tPra - .1, t1=tVer - .3, px=54),
        dict(tipo="velo_verde", u=yo[0], v=yo[1], dy=.2, radio=16, t0=tVer - .35, crece=1.1, pulsos=[tIns - .1, tCab - .1],
             t1=g1 + 1, estrella="«te deja la vista verde durante horas» → un velo verde de hechizo se derrama en ondas sobre "
                                 "el mapa y lo tiñe → velo_verde (capa nueva) → principio 2"),
        dict(tipo="letrero", texto="VISTA VERDE · HORAS", estilo="mision", entrada="zoom", u=T[0], v=T[1] + .08, dy=1.2,
             t0=tVer - .1, t1=g1 + 1, px=58),
    ]
    for sl, nom, ta, tb in [("caballo", "CABALLO", tCab, tVac), ("vaca", "VACA", tVac, tPer), ("perro", "PERRO", tPer, g1 + .5)]:
        capas.append(dict(tipo="cara_medalla", u=col[0] - .1, v=col[1] + .11, dy=2.4, alto=9.0, imagen=f"{IMG}/{sl}.png", nombre=nom,
                          aro="#3cff6a", t0=ta - .1, t1=tb - .05))
    cam = [dict(t=g0, u=T[0], v=T[1], dist=50, incl=54, giro=-18),
           dict(t=tPra, u=T[0], v=T[1], dist=44, incl=52, giro=-4),
           dict(t=tCab - .3, u=T[0], v=T[1], dist=42, incl=50, giro=8),
           dict(t=g1, u=T[0], v=T[1], dist=41, incl=50, giro=12)]
    toma("at_p14", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.2, ambientacion=True,
         sol=[-60, 30, -50], estrella="«te deja la vista verde durante horas» → velo verde en ondas sobre el mapa; caballo, vaca "
                                      "y perro se relevan en tu lado → velo_verde (capa nueva) → principio 2")


# ---------------------------------------------------------------- at_p13 · p13_2-3 (183,1-203,0) · Marca Oriental
# «Sondas cuida de Hrefna, una niña del pueblo. Y la niña lo busca donde esté. Así que te casas, y de vez en cuando aparece una
#  niña en tu casa. Que no adoptaste. / Y Sondas habla de un amigo elfo llamado Meieran. Que no existe en ninguna parte del juego.»
# Cruce de Agua Oscura sube; Sondas y Hrefna (caras); ★ rutas del Cruce a tres casas que puedes comprar (Ventalia, Carrera
# Blanca, Riften) y en cada una ASOMA la cara de Hrefna; «Meieran… no existe» → placa.
def at_p13():
    k2, k3 = "p13_2", "p13_3"
    g0 = W(k2, "sondas") - .3
    g1 = min(E(k3) + .2, g0 + 19.9)
    tSon, tHre, tBus, tAdo = W(k2, "sondas"), W(k2, "hrefna"), W(k2, "busca"), W(k2, "adoptaste")
    tMei = W(k3, "meieran")
    dw = U("darkwater")
    T = mas(dw, 0, .04)
    casas = [U("windhelm"), U("whiterun"), U("riften")]
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]])] + CAPAS_LOSA("eastmarch", dw, g0, g1, brillo="#d9b36a", semilla=65) + [
        dict(tipo="letrero", texto="CRUCE DE AGUA OSCURA", estilo="cartel", entrada="escribe", u=dw[0], v=dw[1] + .1, dy=1.2,
             t0=g0 + .2, t1=tBus - .2, px=56),
        MED("sondas", "SONDAS", dw[0] - .09, dw[1] + .05, tSon - .1, g1 + .5),
        MED("hrefna", "HREFNA", dw[0] + .09, dw[1] + .05, tHre - .1, g1 + .5, alto=8, aro="#cfd8e2"),
    ]
    paso = (tAdo - tBus) / len(casas)
    for i, ca in enumerate(casas):
        tr = tBus + i * paso
        capas.append(dict(tipo="ruta", ruta=[dw, [(dw[0] + ca[0]) / 2, (dw[1] + ca[1]) / 2 - .03], ca], t0=tr, dur=.9, color="#cfd8e2",
                          borde="#26303a", puntaColor="rgba(220,235,255,1)", puntaColor2="rgba(140,170,220,0)"))
        e = dict(tipo="cara_medalla", u=ca[0], v=ca[1] + .08, dy=3.0, alto=16, imagen=CARA("hrefna"), nombre="EN TU CASA",
                 aro="#cfd8e2", t0=tr + .85, t1=tAdo + 1.2,
                 vuelve="Hrefna asoma en cada casa: esa repetición ES la frase («aparece una niña en tu casa»)")
        if i == 0:
            e["estrella"] = ("«la niña lo busca donde esté… aparece una niña en tu casa» → la cara de Hrefna asoma en cada casa que "
                             "puedes comprar, una tras otra → cara_medalla en otro papel → principio 4")
        capas.append(e)
    capas.append(dict(tipo="letrero", texto="MEIERAN · NO EXISTE", estilo="placa", entrada="gira", u=dw[0], v=dw[1] + .11,
                      dy=1.4, t0=tMei - .1, t1=g1 + 1, px=58))
    cam = [dict(t=g0, u=T[0], v=T[1], dist=40, incl=52, giro=14),
           dict(t=tBus, u=T[0] - .03, v=T[1] + .01, dist=60, incl=56, giro=8),
           dict(t=tAdo, u=.73, v=.62, dist=94, incl=58, giro=2),
           dict(t=tMei + .3, u=T[0], v=T[1], dist=42, incl=52, giro=-2),
           dict(t=g1, u=T[0], v=T[1], dist=41, incl=52, giro=-4)]
    toma("at_p13", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.22, ambientacion=True,
         sol=[-55, 30, 40], estrella="«aparece una niña en tu casa. Que no adoptaste» → la cara de Hrefna asoma en las casas que "
                                     "puedes comprar → cara_medalla + rutas en otro papel → principio 4")


# ---------------------------------------------------------------- at_p12 · p12_2-3 (230,0-248,3) · Ventalia
# «La boda más barata del juego. Pero ya casado, te sigue pidiendo limosna. En tu propia casa. / Y después de Inocencia perdida,
#  lleva encima la llave de la casa Aretino, porque iba a mudarse ahí. Esa parte del guion se quedó a medias.»
# Ventalia sube; Angrenor (cara, izquierda); la MONEDA real (la boda de 1 moneda); ★ GOTEO_MONEDAS: de tu BOLSA real (derecha)
# saltan monedas en arco a él, «−1» y contador; «llave de la casa Aretino… a medias» → la LLAVE real y una ruta que se corta.
def at_p12():
    k2, k3 = "p12_2", "p12_3"
    g0, g1 = F(k2) - .2, E(k3) + .2
    tBod, tBar, tSig, tPro, tLla, tAre, tMud = (W(k2, "boda"), W(k2, "barata"), W(k2, "sigue"), W(k2, "propia"),
                                                W(k3, "llave"), W(k3, "aretino"), W(k3, "mudarse"))
    wh = U("windhelm")
    T = mas(wh, 0, .06)
    mano = mas(wh, -.09, .08)                          # Angrenor
    bolsa = mas(wh, .09, .08)                          # tu bolsa, en tu casa
    are = mas(wh, .065, .135)                            # casa Aretino (destino que nunca se cumple)
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]])] + CAPAS_LOSA("eastmarch", wh, g0, g1, brillo="#c9b07a", semilla=67) + [
        MED("angrenor", "ANGRENOR", mano[0], mano[1], g0 + .1, g1 + .5),
        dict(tipo="modelo", gltf=MT + "moneda_oro.glb", u=mano[0] + .05, v=mano[1] + .04, ancho=6, dy=1.2, opaco=True, mancha=False,
             t0=tBod - .1, t1=tSig, entra="cae", giro=30, vuela=[.12, 3]),
        dict(tipo="letrero", texto="1 MONEDA", estilo="piedra", entrada="rebote", u=mano[0] + .05, v=mano[1] + .08, dy=1.4,
             t0=tBar - .1, t1=tSig - .1, px=58),
        dict(tipo="modelo", gltf=MT + "bolsa_monedas.glb", u=bolsa[0], v=bolsa[1], ancho=7, dy=.5, opaco=True, mancha=False,
             t0=tSig - .4, t1=tLla, entra="cae", giro=30),
        dict(tipo="goteo_monedas", de=[bolsa[0], bolsa[1], 2.0], a=[mano[0] + .01, mano[1], 2.0], t0=tSig, cada=.5, n=8, arco=3.5,
             tam=1.2, t1=tLla - .2, estrella="«te sigue pidiendo limosna. En tu propia casa» → de tu bolsa saltan monedas en arco "
                                             "a su mano, «−1» y contador → goteo_monedas (capa nueva) → principio 6"),
        dict(tipo="letrero", texto="EN TU PROPIA CASA", estilo="runa", entrada="desenrolla", u=bolsa[0], v=bolsa[1] + .05, dy=1.2,
             t0=tPro - .1, t1=tLla - .2, px=52),
        dict(tipo="modelo", gltf=MT + "llave.glb", u=T[0] - .01, v=T[1] + .06, ancho=18, dy=1.6, tumba=90, opaco=True, mancha=False,
             t0=tLla - .1, t1=g1 + 1, entra="sube", giro=60, vuela=[.12, 2]),
        dict(tipo="ruta", ruta=[mano, [(mano[0] + are[0]) / 2, (mano[1] + are[1]) / 2 + .02]], t0=tMud - .2, dur=.8, color="#b3261e"),
        dict(tipo="letrero", texto="CASA ARETINO · A MEDIAS", estilo="cartel", entrada="runas", u=are[0], v=are[1], dy=1.2,
             t0=tAre - .05, t1=g1 + 1, px=50),
    ]
    cam = [dict(t=g0, u=T[0], v=T[1], dist=44, incl=53, giro=-6),
           dict(t=tSig, u=T[0], v=T[1], dist=40, incl=51, giro=-10),
           dict(t=tLla, u=T[0], v=T[1] + .02, dist=40, incl=51, giro=-20),
           dict(t=g1, u=T[0], v=T[1] + .02, dist=39, incl=51, giro=-26)]
    toma("at_p12", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.2, ambientacion=True,
         sol=[-60, 30, 20], estrella="«te sigue pidiendo limosna. En tu propia casa» → monedas saltan en arco de tu bolsa a su mano "
                                     "con «−1» → goteo_monedas (capa nueva) → principio 6")


# ---------------------------------------------------------------- at_p11 · p11_1-2 (280,6-300,4) · Carrera Blanca
# «La chica del mercado de Carrera Blanca. Le llevas un colmillo de mamut, y está lista para casarse. / Lo que casi nadie sabe:
#  Ysolda trafica savia de Árbol Somnoliento. Si encuentras muerto a su proveedor, te la compra a ciento cincuenta monedas cada una.»
# Carrera Blanca sube; Ysolda (cara); el COLMILLO real; ★ el frasco REAL de savia viaja del Árbol Somnoliento al mercado por una
# ruta verde; «ciento cincuenta» → cartel.
def at_p11():
    k1, k2 = "p11_1", "p11_2"
    g0, g1 = F(k1) - .2, E(k2) + .2
    tCar, tCol, tLis, tYso, tSav, tArb, tMue, tCie = (W(k1, "carrera"), W(k1, "colmillo"), W(k1, "lista"), W(k2, "ysolda"),
                                                     W(k2, "savia"), W(k2, "arbol"), W(k2, "muerto"), W(k2, "ciento"))
    wr = U("whiterun")
    st = U("arbol_somnoliento")
    mer = mas(wr, .008, .004)
    T1 = mas(wr, 0, .05)
    T2 = [round((st[0] + wr[0]) / 2 + .02, 5), round((st[1] + wr[1]) / 2 + .05, 5)]
    medio = [(st[0] + mer[0]) / 2, (st[1] + mer[1]) / 2 + .03]
    llega = mas(mer, -.04, .05)
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]])] + CAPAS_LOSA("whiterun", wr, g0, g1, brillo="#e7c46a", semilla=69) + [
        MED("ysolda", "YSOLDA", wr[0] + .09, wr[1] + .06, tCar - .1, g1 + .5),
        dict(tipo="modelo", gltf=MT + "colmillo_mamut.glb", u=wr[0] - .07, v=wr[1] + .07, ancho=13, dy=1.5, opaco=True, mancha=False,
             t0=tCol - .1, t1=tYso, entra="sube", giro=25, vuela=[.15, 2]),
        dict(tipo="letrero", texto="LISTA PARA CASARSE", estilo="oro", entrada="clavo", u=wr[0], v=wr[1] + .12, dy=1.2,
             t0=tLis - .1, t1=tSav - .3, px=54),
        dict(tipo="ruta", ruta=[st, medio, llega], t0=tArb - .2, dur=1.6, color="#6fbf6a", borde="#163016",
             puntaColor="rgba(170,255,160,1)", puntaColor2="rgba(60,180,60,0)"),
        dict(tipo="modelo", gltf=MT + "savia_arbol.glb", u=st[0], v=st[1], ancho=7, dy=1.6, mancha=False, opaco=True, t0=tSav - .1,
             t1=g1 + 1, entra="sube",
             camina=[[tArb - .2, st[0], st[1]], [tArb + .6, medio[0], medio[1]], [tArb + 1.4, llega[0], llega[1]],
                     [g1, llega[0] + .03, llega[1] - .01]],
             estrella="«Ysolda trafica savia de Árbol Somnoliento» → el frasco real de savia viaja del campamento al mercado por "
                      "una ruta verde de contrabando → modelo en otro papel → principio 3"),
        dict(tipo="letrero", texto="ÁRBOL SOMNOLIENTO", estilo="pergamino", entrada="sube", u=st[0], v=st[1] + .06, dy=1.0,
             t0=tArb - .1, t1=tMue, px=50),
        dict(tipo="letrero", texto="150 MONEDAS · CADA UNA", estilo="cartel", entrada="rebote", u=wr[0] + .02, v=wr[1] + .13, dy=1.4,
             t0=tCie - .1, t1=g1 + 1, px=56),
    ]
    cam = [dict(t=g0, u=T1[0], v=T1[1], dist=44, incl=52, giro=12),
           dict(t=tLis, u=T1[0], v=T1[1], dist=40, incl=51, giro=4),
           dict(t=tArb + .3, u=T2[0], v=T2[1], dist=54, incl=54, giro=-2),
           dict(t=g1, u=T2[0] + .02, v=T2[1], dist=50, incl=53, giro=-8)]
    toma("at_p11", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.2, ambientacion=True,
         sol=[-65, 32, -20], estrella="«Ysolda trafica savia de Árbol Somnoliento» → el frasco real de savia viaja del campamento al "
                                      "mercado de Carrera Blanca → modelo en otro papel → principio 3")


# ---------------------------------------------------------------- at_p11b · p11_4 (309,1-321,2)
# «Y si ya es tu esposa, en Una noche inolvidable te sigue recordando el anillo que le compraste. Para casarte con otra. Con Moira,
#  que resulta ser una bruja medio pájaro.»  ★ el ANILLO real viaja de su puesto a la Arboleda de la Bruma (Marca Oriental), donde
# está la cuerva (cara de cuerva, no de Moira en concreto: UESP no tiene su retrato).
def at_p11b():
    k = "p11_4"
    g0, g1 = F(k) - .2, E(k) + .2
    tNoc, tAni, tCom, tOtr, tMoi = W(k, "noche"), W(k, "anillo"), W(k, "compraste"), W(k, "otra"), W(k, "moira")
    wr = U("whiterun")
    mer = mas(wr, .008, .004)
    wm = U("witchmist")
    med = [(mer[0] + wm[0]) / 2, (mer[1] + wm[1]) / 2 - .03]
    llega = mas(wm, -.04, .03)
    capas = [PAPEL(gris=[[g0, .2], [g1, .2]]),
             dict(MED("ysolda", "TU ESPOSA", mer[0] - .07, mer[1] + .06, g0 + .2, tOtr + .4),
                  vuelve="«si ya es tu esposa» → Ysolda vuelve un instante como tu esposa antes de que el anillo se vaya con otra"),
             LOSA("eastmarch", [[tOtr - .3, 0], [tOtr + .5, 1.0], [g1, 1.0]], [[tOtr - .3, 0], [tOtr, 1]], [[tOtr - .3, 0], [tOtr - .2, 1]],
                  brillo="#b06ad9", brilloAncho=2.0, centro=wm),
             dict(tipo="letrero", texto="UNA NOCHE INOLVIDABLE", estilo="tinta", entrada="gira", u=mer[0], v=mer[1] + .1, dy=1.4,
                  t0=tNoc - .1, t1=tOtr, px=54),
             dict(tipo="ruta", ruta=[mer, med, llega], t0=tOtr - .3, dur=1.4, color="#c9a245", borde="#3a2a08",
                  puntaColor="rgba(255,220,120,1)", puntaColor2="rgba(255,170,40,0)"),
             dict(tipo="modelo", gltf=MT + "obj_anillo_matrimonio.glb", u=mer[0], v=mer[1] + .04, ancho=5, dy=2.0, opaco=True,
                  mancha=False, t0=tAni - .1, t1=g1 + 1, entra="crece", giro=0, vuela=[.12, 2.4], brillo="#ffd27a", brilloK=.25,
                  camina=[[tOtr - .3, mer[0], mer[1] + .04], [tOtr + .4, med[0], med[1]], [tOtr + 1.1, llega[0], llega[1]],
                          [g1, llega[0] + .02, llega[1] - .01]],
                  estrella="«el anillo que le compraste. Para casarte con otra» → el anillo de matrimonio real viaja de su puesto "
                           "a la Arboleda de la Bruma → modelo en otro papel → principio 3"),
             dict(tipo="cara_medalla", u=wm[0] + .07, v=wm[1] + .05, dy=2.2, alto=10, imagen=CARA("moira"), nombre="MOIRA · CUERVA",
                  aro="#8a4fc0", t0=tMoi - .1, t1=g1 + .5),
             ]
    A, B = mas(mer, 0, .05), mas(wm, 0, .05)
    cam = [dict(t=g0, u=A[0], v=A[1], dist=46, incl=52, giro=-14),
           dict(t=tCom, u=A[0] + .03, v=A[1], dist=46, incl=52, giro=-8),
           dict(t=tMoi - .2, u=(A[0] + B[0]) / 2 + .06, v=(A[1] + B[1]) / 2, dist=48, incl=52, giro=8),
           dict(t=g1, u=B[0], v=B[1], dist=44, incl=52, giro=18)]
    toma("at_p11b", g0, g1, capas, cam, desenfoque=[[g0, 4], [g1, 3]], focoRango=.22, ambientacion=True, sol=[-70, 30, 30],
         estrella="«el anillo que le compraste. Para casarte con otra. Con Moira» → el anillo real viaja hasta la cuerva de la "
                  "Arboleda de la Bruma → modelo en otro papel → principio 3")


# ---------------------------------------------------------------- at_p10 · p10_1-2 (342,3-362,3) · 3D: Riften
# «La guerrera de Riften. Le traes su espada, la Cercenadora sombría, y ya puedes casarte con ella. / Pero no te casas con una
#  persona: te casas con dos. Aerin, el que la rescató, la sigue a todas partes. Y si te la llevas a tu casa, Aerin se muda también.»
# «Riften» → la ciudad brota (relieve real + ciudad entera, luz de día como en recompensas); Mjoll (cara); la espada REAL (vidrio)
# en la plaza; «ya puedes casarte» → el amuleto de Mara (su templo está en Riften); ★ «te casas con DOS» → junto a Mjoll brota
# Aerin, «2 × 1»; «se muda también» → ruta a tu casa (Carrera Blanca) y llegan las dos caras.
def at_p10():
    k1, k2 = "p10_1", "p10_2"
    g1 = E(k2) + .1
    g0 = max(W(k1, "riften") - .3, g1 - 19.9)
    tRif, tEsp, tCer, tDos, tAer, tSig, tLle, tMud = (W(k1, "riften"), W(k1, "espada"), W(k1, "cercenadora"), W(k2, "dos"),
                                                     W(k2, "aerin"), W(k2, "sigue"), W(k2, "llevas"), W(k2, "muda"))
    tS, tL = g0 + .3, g0 + 1.3
    tB, tF = tSig - .2, tSig + 1.0
    capas3d, ter, AJ = DIO_CAPAS("riften", tS, tL, tB, tF, [([MT + "aspen01.glb", MT + "aspen03.glb"], 700, .3, 1.6), (PINOS, 220, .34, 1.6)],
                                 agua="#3d6f8f", ciudad="riften_ciudad.glb", cielo=("#4f6f8f", "#cdd6dc"), niebla="#b9c4cc", densidad=.005)
    C = ter["uv"]
    PLAZA = uv_juego(ter, 173300, -96700)
    hP = AJ(10800)
    wr = U("whiterun")
    M = [round((C[0] + wr[0]) / 2, 5), round((C[1] + wr[1]) / 2 + .02, 5)]
    capas = [PAPEL(gris=[[g0, .2], [tL, .26], [tF, .2], [g1, .2]])] + capas3d + [
        MED("mjoll", "MJOLL LA LEONA", PLAZA[0] + .006, PLAZA[1] + .005, tRif + .2, tB + .2, alto=.75, dy=hP + .3),
        dict(tipo="modelo", gltf=MAMULETO, u=PLAZA[0] - .006, v=PLAZA[1] + .002, ancho=1.1, dy=hP + .35, tumba=90, giro=200,
             opaco=True, mancha=False, t0=W(k1, "puedes") - .1, t1=tAer, entra="cae", vuela=[.03, 1.5], brillo="#ffd27a", brilloK=.2,
             vuelve="«ya puedes casarte con ella» → el amuleto de Mara vuelve en Riften: ahí está su templo, donde se casa"),
        dict(tipo="modelo", gltf=MT + "espada_cercenadora.glb", u=PLAZA[0], v=PLAZA[1] + .002, ancho=.9, dy=hP + .3,
             opaco=True, mancha=False, t0=tEsp - .1, t1=tB, entra="sube", giro=40, vuela=[.03, 2], brillo="#9fe8ff", brilloK=.3),
        dict(tipo="letrero", texto="CERCENADORA SOMBRÍA", estilo="oro", entrada="runas", u=PLAZA[0], v=PLAZA[1] + .006, dy=hP + .15,
             t0=tCer - .1, t1=tDos - .2, px=52),
        dict(tipo="cara_medalla", u=PLAZA[0] + .013, v=PLAZA[1] + .005, dy=hP + .3, alto=.75, imagen=CARA("aerin"), nombre="+ AERIN",
             aro="#c0563a", t0=tAer - .1, t1=tB + .2,
             estrella="«no te casas con una persona: te casas con dos. Aerin» → junto a la cara de Mjoll brota la de Aerin, unidas "
                      "por «2 × 1» → cara_medalla en otro papel → principio 4"),
        dict(tipo="letrero", texto="2 × 1", estilo="placa", entrada="escribe", u=PLAZA[0] + .0095, v=PLAZA[1] + .006, dy=hP + .15,
             t0=tDos - .1, t1=tSig, px=80),
        dict(tipo="ruta", ruta=[C, [(C[0] + wr[0]) / 2, (C[1] + wr[1]) / 2 + .04], wr], t0=tLle - .1, dur=1.3, color="#c0563a"),
        dict(MED("mjoll", "MJOLL", wr[0] - .03, wr[1] + .08, tLle + 1.2, g1 + .5, alto=16, dy=3.0),
             vuelve="Mjoll llega a tu casa: la misma cara en su destino («si te la llevas a tu casa»)"),
        dict(tipo="cara_medalla", u=wr[0] + .09, v=wr[1] + .08, dy=3.0, alto=16, imagen=CARA("aerin"), nombre="AERIN", aro="#c0563a",
             t0=tMud, t1=g1 + .5, vuelve="Aerin se muda también: llega detrás de ella («Aerin se muda también»)"),
    ]
    cam = [dict(t=g0, u=C[0], v=C[1] + .01, dist=12, incl=58, giro=30),
           dict(t=tL + .2, u=PLAZA[0] + .004, v=PLAZA[1], sobre=.7, dist=2.9, incl=24, giro=20),
           dict(t=tCer + .4, u=PLAZA[0] + .004, v=PLAZA[1], sobre=.7, dist=2.6, incl=22, giro=12),
           dict(t=tDos, u=PLAZA[0] + .006, v=PLAZA[1], sobre=.75, dist=2.7, incl=24, giro=4),
           dict(t=tSig - .4, u=PLAZA[0] + .007, v=PLAZA[1], sobre=.75, dist=2.9, incl=26, giro=0),
           dict(t=tSig + .9, u=M[0], v=M[1], dist=84, incl=56, giro=-6),
           dict(t=g1, u=M[0] - .04, v=M[1], dist=78, incl=55, giro=-10)]
    toma("at_p10", g0, g1, capas, cam, desenfoque=[[g0, 7], [tL, 2.5], [tF, 4], [g1, 3]], focoRango=.16, fondo="#2a241c",
         ambientacion=True, sol=[-70, 34, -45],
         estrella="«no te casas con una persona: te casas con dos. Aerin» → junto a Mjoll brota Aerin y los dos se mudan a tu casa "
                  "→ cara_medalla en otro papel → principio 4")


# ---------------------------------------------------------------- at_p9 · p9_1 (388,6-399,3) · Cauce Boscoso
# «La de Cauce Boscoso, la primera que conoce casi todo el mundo. Le recuperas la garra dorada a su hermano Lucano, y ya puedes
#  pedirle matrimonio.»  ★ la GARRA DORADA real vuela del túmulo de las Cataratas Lóbregas a Cauce Boscoso.
def at_p9():
    k = "p9_1"
    g0, g1 = F(k) - .2, E(k) + .15
    tCau, tPri, tGar = W(k, "cauce"), W(k, "primera"), W(k, "garra")
    rw = U("riverwood")
    bf = U("bleakfalls")
    T = mas(rw, -.01, .03)
    llega = mas(rw, -.04, .05)
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]])] + CAPAS_LOSA("whiterun", rw, g0, g1, brillo="#d6c06a", semilla=71) + [
        MED("camila", "CAMILA VALERIO", rw[0] + .08, rw[1] + .05, tCau - .1, g1 + .5),
        dict(tipo="letrero", texto="LA PRIMERA QUE CONOCES", estilo="mision", entrada="gira", u=rw[0], v=rw[1] + .11, dy=1.2,
             t0=tPri - .1, t1=g1 + 1, px=52),
        dict(tipo="ruta", ruta=[bf, [(bf[0] + llega[0]) / 2 - .02, (bf[1] + llega[1]) / 2], llega], t0=tGar - .2, dur=1.0,
             color="#e0b13a", borde="#3a2a08", puntaColor="rgba(255,220,120,1)", puntaColor2="rgba(255,170,40,0)"),
        dict(tipo="modelo", gltf=MT + "garra_dorada.glb", u=bf[0], v=bf[1], ancho=11, dy=1.6, opaco=True, mancha=False, t0=tGar - .2,
             t1=g1 + 1, entra="crece", giro=200, vuela=[.12, 2],
             camina=[[tGar - .2, bf[0], bf[1]], [tGar + .9, llega[0], llega[1]], [g1, llega[0] + .02, llega[1]]],
             estrella="«le recuperas la garra dorada» → la garra dorada real vuela del túmulo a Cauce Boscoso → modelo en otro papel "
                      "→ principio 3"),
    ]
    cam = [dict(t=g0, u=T[0], v=T[1], dist=46, incl=54, giro=-20),
           dict(t=tGar - .3, u=T[0] - .01, v=T[1], dist=42, incl=52, giro=-28),
           dict(t=g1, u=T[0], v=T[1], dist=40, incl=51, giro=-34)]
    toma("at_p9", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.2, ambientacion=True,
         sol=[-60, 34, -30], estrella="«le recuperas la garra dorada a su hermano» → la garra dorada real vuela del túmulo a Cauce "
                                      "Boscoso → modelo en otro papel → principio 3")


# ---------------------------------------------------------------- at_p8 · p8_2-3 (457,4-472,9) · Markarth
# «Le pides que se mude, y puede quedarse en el templo para siempre. Y en el templo no hay camas. / Te casas con la sacerdotisa de la
#  diosa del amor. Y nunca puedes dormir a su lado. Adiós al quince por ciento.»
# ★ la CAMA real aparece como FANTASMA junto al templo de Dibella y se desvanece; «adiós al quince por ciento» → «+15 % ✗».
def at_p8():
    k2, k3 = "p8_2", "p8_3"
    g0, g1 = F(k2) - .2, E(k3) + .2
    tTem, tCam, tSac, tDor, tQui = W(k2, "templo"), W(k2, "camas"), W(k3, "sacerdotisa"), W(k3, "dormir"), W(k3, "quince")
    mk = U("markarth")
    tem = mas(mk, .012, -.01)
    T = mas(tem, .01, .05)
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]])] + CAPAS_LOSA("reach", mk, g0, g1, brillo="#e7a0b8", semilla=73) + [
        MED("anwen", "ANWEN", tem[0] + .09, tem[1] + .05, g0 + .1, g1 + .5, aro="#e7a0b8"),
        dict(tipo="letrero", texto="TEMPLO DE DIBELLA", estilo="pergamino", entrada="escribe", u=tem[0], v=tem[1] + .05, dy=1.4,
             t0=tTem - .1, t1=tSac - .2, px=54),
        dict(tipo="modelo", gltf=MT + "cama_noble_doble.glb", u=tem[0] - .06, v=tem[1] + .06, ancho=12, dy=.6, opaco=True, mancha=False,
             t0=tCam - .25, t1=tDor + .4, entra="sube", giro=-20, fantasma=True,
             estrella="«en el templo no hay camas… nunca puedes dormir a su lado» → la cama real aparece como fantasma en el templo "
                      "y se desvanece → modelo en otro papel → principio 7"),
        dict(tipo="letrero", texto="SACERDOTISA DEL AMOR", estilo="placa", entrada="sube", u=tem[0] + .02, v=tem[1] + .12, dy=1.2,
             t0=tSac - .1, t1=tDor - .5, px=50),
        dict(tipo="letrero", texto="NUNCA A SU LADO", estilo="tinta", entrada="runas", u=tem[0] - .05, v=tem[1] + .13, dy=1.4,
             t0=tDor - .3, t1=g1 + 1, px=56),
        dict(tipo="letrero", texto="+15 % ✗", estilo="runa", entrada="clavo", u=tem[0] + .06, v=tem[1] + .13, dy=1.4,
             t0=tQui - .1, t1=g1 + 1, px=84),
    ]
    cam = [dict(t=g0, u=T[0], v=T[1], dist=48, incl=56, giro=18),
           dict(t=tCam, u=T[0], v=T[1] + .01, dist=42, incl=53, giro=22),
           dict(t=g1, u=T[0], v=T[1] + .02, dist=41, incl=52, giro=30)]
    toma("at_p8", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.2, ambientacion=True,
         sol=[-55, 30, 60], estrella="«en el templo no hay camas» → la cama real aparece como fantasma en el templo de Dibella y se "
                                     "desvanece → modelo en otro papel → principio 7")


# ---------------------------------------------------------------- at_p7 · p7_2 (495,7-507,6) · Morthal
# «Presume de ser un luchador increíble. Pero su casa es el cuartel de la guardia. Y en el cuartel no tiene llave para entrar, ni una
#  cama libre para él.»  ★ cae un SACO DE DORMIR real a la puerta del cuartel: todo lo que tiene; «SIN LLAVE · SIN CAMA».
def at_p7():
    k = "p7_2"
    g0, g1 = F(k) - .2, E(k) + .25
    tLuc, tCua, tLla, tCam = W(k, "luchador"), W(k, "cuartel"), W(k, "llave"), W(k, "cama")
    mo = U("morthal")
    cu = mas(mo, .01, .008)
    T = mas(cu, 0, .05)
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]])] + CAPAS_LOSA("hjaalmarch", mo, g0, g1, brillo="#8fb0a0", semilla=75) + [
        MED("benor", "BENOR", cu[0] + .08, cu[1] + .1, g0 + .1, g1 + .5, aro="#8fb0a0"),
        dict(tipo="letrero", texto="«LUCHADOR INCREÍBLE»", estilo="cinta", entrada="escribe", u=cu[0], v=cu[1] + .12, dy=1.2,
             t0=tLuc - .2, t1=tCua - .2, px=52),
        dict(tipo="letrero", texto="CUARTEL DE LA GUARDIA", estilo="cartel", entrada="gira", u=cu[0] - .02, v=cu[1] + .05, dy=1.2,
             t0=tCua - .1, t1=g1 + 1, px=48),
        dict(tipo="modelo", gltf=MT + "saco_dormir.glb", u=cu[0] - .07, v=cu[1] + .07, ancho=12, dy=.4, opaco=True, mancha=False,
             t0=tCam - .3, t1=g1 + 1, entra="cae", giro=30,
             estrella="«ni una cama libre para él» → cae un saco de dormir real a la puerta del cuartel: es todo lo que tiene → modelo "
                      "en otro papel → principio 7"),
        dict(tipo="letrero", texto="SIN LLAVE · SIN CAMA", estilo="placa", entrada="barrido", u=cu[0] + .01, v=cu[1] + .13, dy=1.4,
             t0=tLla - .1, t1=g1 + 1, px=60),
    ]
    cam = [dict(t=g0, u=T[0] - .03, v=T[1], dist=44, incl=62, giro=40),
           dict(t=tCua, u=T[0], v=T[1], dist=42, incl=56, giro=10),
           dict(t=g1, u=T[0] + .005, v=T[1], dist=41, incl=53, giro=-22)]
    toma("at_p7", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.2, ambientacion=True,
         sol=[-50, 26, -10], estrella="«ni una cama libre para él» → un saco de dormir real cae a la puerta del cuartel de Morthal "
                                      "→ modelo en otro papel → principio 7")


# ---------------------------------------------------------------- at_p6 · p6_2 (552,7-565,5) · Soledad
# «Y es la trampa: con tu propia edecán, el bono de dormir juntos se rompe. Decirle que vivan en tu casa no sirve. Tienes que elegir
#  su casa. Que es la misma casa.»  ★ «TU CASA» y «SU CASA» señalan desde lados opuestos la MISMA mansión y chocan en «= LA MISMA».
def at_p6():
    k = "p6_2"
    g0, g1 = F(k) - .2, E(k) + .2
    tRom, tTu, tSu, tMis = W(k, "rompe"), W(k, "tu", 1), W(k, "su", 0), W(k, "misma")
    so = U("solitude")
    es = mas(so, .006, .004)
    T = mas(es, 0, .05)
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]])] + CAPAS_LOSA("haafingar", so, g0, g1, brillo="#9fb7e8", semilla=77) + [
        MED("jordis", "JORDIS", es[0] - .1, es[1] + .05, g0 + .1, g1 + .5, aro="#9fb7e8"),
        dict(tipo="letrero", texto="BONO DE DORMIR ✗", estilo="mision", entrada="clavo", u=es[0] + .08, v=es[1] + .05, dy=1.4,
             t0=tRom - .1, t1=tSu - .2, px=54),
        dict(tipo="flecha", de=mas(es, -.08, .1), a=es, t0=tTu - .1, dur=.6, color="#d6c4a0"),
        dict(tipo="letrero", texto="TU CASA", estilo="piedra", entrada="barrido", u=es[0] - .08, v=es[1] + .12, dy=1.2, t0=tTu - .1,
             t1=g1 + 1, px=56),
        dict(tipo="flecha", de=mas(es, .08, .1), a=es, t0=tSu - .1, dur=.6, color="#d6c4a0"),
        dict(tipo="letrero", texto="SU CASA", estilo="oro", entrada="rebote", u=es[0] + .08, v=es[1] + .12, dy=1.2, t0=tSu - .1,
             t1=g1 + 1, px=56, estrella="«tienes que elegir su casa. Que es la misma casa» → dos carteles con flecha señalan desde "
                                         "lados opuestos a la misma mansión → letreros en otro papel → principio 5"),
        dict(tipo="letrero", texto="= LA MISMA", estilo="tinta", entrada="zoom", u=es[0], v=es[1] + .05, dy=2.4, t0=tMis - .1,
             t1=g1 + 1, px=70),
    ]
    cam = [dict(t=g0, u=T[0], v=T[1], dist=46, incl=54, giro=-24),
           dict(t=tTu, u=T[0], v=T[1] + .01, dist=42, incl=52, giro=-12),
           dict(t=tMis, u=T[0], v=T[1] + .01, dist=38, incl=50, giro=-2),
           dict(t=g1, u=T[0], v=T[1] + .01, dist=39, incl=50, giro=2)]
    toma("at_p6", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.2, ambientacion=True,
         sol=[-62, 30, 10], estrella="«tienes que elegir su casa. Que es la misma casa» → «TU CASA» y «SU CASA» señalan la misma "
                                     "mansión y chocan en «= LA MISMA» → letreros en otro papel → principio 5")


for _f in (at_p15, at_p14, at_p13, at_p12, at_p11, at_p11b, at_p10, at_p9, at_p8, at_p7, at_p6):
    TOMAS[_f.__name__] = _f


def main():
    pedidas = sys.argv[1:] or list(TOMAS)
    for n in pedidas:
        TOMAS[n]()
    p = os.path.join(AQUI, "tomas", "_lista.json")
    viejo = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    viejo.update(LISTA)
    json.dump(dict(sorted(viejo.items(), key=lambda kv: kv[1][0])), open(p, "w", encoding="utf-8"), indent=1)
    todas = json.load(open(p, encoding="utf-8"))                       # → atlas/_lista.json (formato de tes_recompensas_nunca)
    lista = [{"id": k, "de": a, "a": b, "mp4": f"videos/tes_parejas_nunca/atlas/render/{k}.mp4"}
             for k, (a, b) in sorted(todas.items(), key=lambda kv: kv[1][0]) if k in TOMAS]
    json.dump(lista, open(os.path.join(AQUI, "_lista.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("tomas:", ", ".join(f"{k} {a:.1f}-{b:.1f}" for k, (a, b) in LISTA.items()))


if __name__ == "__main__":
    main()
