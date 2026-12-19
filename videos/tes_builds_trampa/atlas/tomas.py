# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de tes_builds_trampa (18-dic-2026, Gavilán): «10 BUILDS de Skyrim tan rotas que parecen TRAMPA».
Infraestructura copiada de tes_parejas_nunca/atlas/tomas.py (helpers W/F/E/U/toma/PAPEL/LOSA/polvo/DIO_CAPAS); las FORMAS no
(§R58). Idea fuerza del Atlas (PLAN.md): cada build empieza en un lugar que casi nadie visita → el MARCADOR DE MISIÓN de
Skyrim, roto como un bug, señala cada lugar. Modelos REALES de Skyrim SE (§8.17) en videos/_kit_atlas3d/modelos_tes/.
Todo en SEGUNDOS GLOBALES anclado a las palabras de la voz (../timeline.json; sin él, atlas/_timeline_estimado.json).
  PYTHONUTF8=1 python videos/tes_builds_trampa/atlas/tomas.py [toma …]  → atlas/tomas/*.json + _lista.json
  python nucleo/atlas3d/turno.py --yo tes_builds_trampa "bash videos/tes_builds_trampa/atlas/render_lote.sh <toma …>"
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
PEG = "/videos/tes_builds_trampa/pegatinas"
IMG = "/videos/tes_builds_trampa/atlas/img"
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
AJUSTE = {"dawnguard": [.912, .784],
          "solstheim_k": [.9, .16], "solstheim_s": [.94, .135]}   # Solstheim NO está en el papel: marcadores al NE, a su rumbo     # lo que el cálculo de UESP deje en la raya o fuera de su comarca dibujada (mirarlo en rev/)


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
          "zoom", "marcha", "focoK", "quema", "tuyo", "grosor", "alto", "glitch", "giro", "llena")       # grosor = lazo_mara (17-dic)


VENTANAS = {}      # toma → [[t0 global, t1 global, frase]]: clip real DENTRO de la toma (U13); efectos.py retoma con `desde`
ENTRADA_TOMA = {   # estilo → entrada por toma: ninguna pareja se repite entre tomas (repetidos.py, enmienda 8-dic)
    "at_gancho": {"placa": "escribe", "pergamino": "desenrolla", "piedra": "clavo", "tinta": "barrido"},
    "at_p10": {"cartel": "clavo", "oro": "barrido", "piedra": "sube", "tinta": "rebote"},
    "at_p9": {"pergamino": "clavo", "runa": "barrido", "tinta": "clavo"},
    "at_p8": {"cartel": "rebote", "pergamino": "escribe", "piedra": "rebote", "runa": "runas"},
    "at_p7": {"cartel": "zoom", "oro": "rebote", "pergamino": "sube", "piedra": "gira", "tinta": "escribe"},
    "at_p6": {"pergamino": "gira", "piedra": "runas", "runa": "escribe", "tinta": "zoom"},
    "at_p5a": {"oro": "escribe", "pergamino": "rebote", "piedra": "zoom", "runa": "sube"},
    "at_p5b": {"piedra": "desenrolla", "runa": "gira", "tinta": "sube"},
}


def toma(nombre, g0, g1, capas, camara, **EX):
    """escribe tomas/<nombre>.json con TODO lo que lleva tiempo pasado a local."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def L(x):
        return round(x - g0, 3)

    def loc(c):
        c = json.loads(json.dumps(c))
        if c.get("tipo") == "letrero" and c.get("estilo") in ENTRADA_TOMA.get(nombre, {}):
            c["entrada"] = ENTRADA_TOMA[nombre][c["estilo"]]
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
        if isinstance(c.get("palabras"), list):                               # grito_onda (18-dic)
            for q in c["palabras"]:
                q["t"] = L(q["t"])
        if isinstance(c.get("golpe"), dict) and isinstance(c["golpe"].get("t"), (int, float)):   # constelacion (18-dic)
            c["golpe"]["t"] = L(c["golpe"]["t"])
        if isinstance(c.get("tiros"), list):                                  # flechas_espectrales (18-dic)
            for q in c["tiros"]:
                q["t"] = L(q["t"])
        if c.get("tipo") == "barra_aguante" and isinstance(c.get("golpes"), list):   # barra_aguante (18-dic)
            c["golpes"] = [L(x) for x in c["golpes"]]
        if isinstance(c.get("apaga"), (int, float)):                          # marcador_roto (18-dic)
            c["apaga"] = L(c["apaga"])
        if isinstance(c.get("rojo"), dict) and isinstance(c["rojo"].get("t"), (int, float)):
            c["rojo"]["t"] = L(c["rojo"]["t"])
        if isinstance(c.get("pulsos"), list):                                 # velo_verde (17-dic)
            c["pulsos"] = [L(x) for x in c["pulsos"]]
        if isinstance(c.get("tumba"), list):                                  # modelo que cae (18-dic)
            c["tumba"] = [[L(a), b] for a, b in c["tumba"]]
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
    "anillo_hircine": MT + "anillo_hircine.glb", "santuario_hircine": MT + "santuario_hircine.glb",
    "ballesta_enana": MT + "ballesta_enana.glb", "virote": MT + "virote_acero.glb", "escudo_alba": MT + "escudo_guardia_alba.glb",
    "atronach_escarcha": MT + "atronach_escarcha.glb", "senor_vampiro": MT + "senor_vampiro.glb",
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
    R = f"/videos/tes_builds_trampa/atlas/diorama/{nombre}"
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

# Las 10 builds (guion congelado, cuenta regresiva) → el lugar donde empieza cada una (investigacion.md «Para el mapa 3D»)
BUILDS = [(10, "La Ratonera", "riften"), (9, "Túmulo de Kolbjorn", "solstheim_k"), (8, "Fuerte Amol", "fuerte_amol"),
          (7, "Fuerte Guardia del Alba", "dawnguard"), (6, "Piedra ofidia", "piedra_serpiente"),
          (5, "Vigilia de Saering", "solstheim_s"), (4, "Laberintia", "labyrinthian"), (3, "Bthardamz", "bthardamz"),
          (2, "Cráter del Diente de Dragón", "crater_diente"), (1, "Gruta del Hombre Hinchado", "gruta_hinchado")]


def DISCO_LOSA(u, v, r, t0, t1, brillo="#e2b54a", alto=1.0, n=40):
    """losa redonda (solo el lugar brota, con su canto de acantilado) que sube en t0 y baja en t1 (§R73)."""
    return dict(tipo="losa", poligono=_disco(u, v, r, n), tinteK=.03, grosor=1.0, elev=[[t0, 0], [t0 + .8, alto], [t1 - .5, alto], [t1, 0]],
                sale=[[t0, 0], [t0 + .3, 1]], op=[[t0, 0], [t0 + .1, 1]], brillo=brillo, brilloAncho=2.2, canto="#2b2116", centro=[u, v])


# ======================================================================= at_gancho · intro_2-4 (≈ 18,6-37,8 s)
# «Hoy, diez builds de Skyrim tan rotas que parecen trampa. Sin mods y sin consola: todo está dentro del juego. / Y cada una
#  empieza en un lugar de Skyrim que casi nadie visita. / Quédate hasta el número uno: es la bestia más fuerte del juego, y
#  conserva cosas que, según el propio juego, no debería tener.»   (intro_0-1 = clips reales: escudo contra el aliento, lobo)
# Cámara NUEVA en el canal: arranca CENITAL como la pantalla del mapa (tecla M) y se va inclinando; luego baja a media altura
# por el Rift y barre hacia el oeste hasta la Gruta del Hombre Hinchado, a ras.
# «diez builds» → ★ MARCADOR_ROTO: diez marcadores de misión de Skyrim caen, del 10 al 1, cada uno en su lugar (Solstheim fuera
# del papel: al NE, a su rumbo, con rótulo); «tan rotas… trampa» → fallan como un bug (copia roja y cian, píxeles);
# «sin mods y sin consola: todo dentro del juego» → placa de piedra y los marcadores se ESTABILIZAN; «un lugar que casi nadie
# visita» → objetivo de misión con la letra del juego; «número uno… la bestia» → los demás se apagan, el 1 se pone rojo
# sangre, su lugar brota en losa y sube el Anillo de Hircine real girando con luz roja; «no debería tener» → el 1 falla fuerte.
# revisor §R78 (19-dic): en el plano general los números de Solstheim (6, 9, 5) y los de Riften/Fuerte del Alba (10, 7) se
# enciman: solo en el gancho se abren un poco, cada uno hacia su lado real
DESP_GANCHO = {"piedra_serpiente": [.80, .172], "solstheim_k": [.875, .15], "solstheim_s": [.952, .122],
               "riften": [.862, .79], "dawnguard": [.93, .782]}


def at_gancho():
    k2, k3, k4 = "intro_2", "intro_3", "intro_4"
    g1 = E(k4) + .4
    g0 = F(k2) - .2
    VEN = [round(E(k2), 3), round(F(k3) + 1.6, 3)]       # U13: clip real tras «todo está dentro del juego» (≤ 20 s seguidos)
    tDie, tRot, tTra, tSin, tTod, tJue = W(k2, "diez"), W(k2, "rotas"), W(k2, "trampa"), W(k2, "sin"), W(k2, "todo"), W(k2, "juego")
    tCad, tLug, tCas = W(k3, "cada"), W(k3, "lugar"), W(k3, "casi")
    tUno, tBes, tCon, tNo = W(k4, "uno"), W(k4, "bestia"), W(k4, "conserva"), W(k4, "no")
    items = []
    for j, (n, _, lug) in enumerate(BUILDS):
        u, v = DESP_GANCHO.get(lug) or U(lug)
        items.append(dict(u=u, v=v, n=n, t=round(tDie + .05 + .17 * j, 3), **({"t1": round(VEN[1] - .15, 3)} if n in (10, 7) else {})))   # revisor: el 10 y el 7 salían cortados tras el clip
    GR = U("gruta_hinchado")
    SOL_K, SOL_S = U("solstheim_k"), U("solstheim_s")
    capas = [PAPEL(gris=[[g0, .14], [tUno, .2], [tBes, .3]]),
        DISCO_LOSA(GR[0], GR[1], 3.4, tUno + .1, g1 + 2, brillo="#e8a07a", alto=.6),
        polvo(tUno + .2, .9, poligono=_disco(GR[0], GR[1], 3.4), n=40, trozos=10, tam=1.2, vel=1.1, sube=1.0, semilla=29),
        dict(tipo="marcador_roto", items=items, dy=1.2, alto=[[g0, 7.0], [tTod, 6.4], [tLug, 3.6], [tUno, 1.3], [g1, 1.1]],
             glitch=[[g0, 0], [tRot - .1, 0], [tRot + .15, .85], [tTra + .3, 1], [tSin, .5], [tTod, .15], [tJue, 0], [tNo - .1, 0],
                     [tNo + .1, .7], [g1, .7]],
             rojo=dict(i=len(BUILDS) - 1, t=tUno + .15), apaga=tUno, t1=g1 + 1,
             estrella="«diez builds de Skyrim tan rotas que parecen trampa» → diez marcadores de misión de Skyrim caen del 10 al 1 "
                      "en su lugar y fallan como un bug (copia roja/cian, píxeles); se estabilizan con «todo dentro del juego»; "
                      "el 1 se pone rojo → marcador_roto (capa nueva) → principio 2"),
        *[polvo(round(tCad + .3 * j, 3), 1.1, poligono=_disco(it["u"], it["v"], .9, 12), n=22, trozos=0, tam=.8, vel=.7, sube=.9,
                semilla=40 + j) for j, it in enumerate(it_ for it_ in items if not str(BUILDS[items.index(it_)][2]).startswith("solstheim"))],
        dict(tipo="letrero", texto="SOLSTHEIM", sub="fuera del mapa", estilo="pergamino", entrada="clavo",
             u=.878, v=.238, dy=1.0, t0=tDie + .5, t1=min(tTod + .3, tSin - .15), px=48),
        dict(tipo="letrero", texto="SIN MODS · SIN CONSOLA", sub="TODO DENTRO DEL JUEGO", estilo="piedra", entrada="clavo",
             u=.55, v=.30, dy=2.5, t0=tSin - .1, t1=tCad + .2, px=60),
        dict(tipo="letrero", texto="OBJETIVO: IR DONDE NADIE VA", estilo="placa", entrada="escribe",
             u=.56, v=.72, dy=1.6, t0=tCas + .3, t1=tUno - 1.2, px=50),
        dict(tipo="luz", u=GR[0], v=GR[1], dy=1.2, color="#ff3a22",
             intensidad=[[tUno - .1, 0], [tBes, 14], [tNo, 18], [g1, 20]], dist=5, decae=1.9),
        dict(tipo="modelo", gltf=ARMA["anillo_hircine"], u=GR[0] - .016, v=GR[1] + .006, alto=.8, dy=[[tBes - .2, 1.4], [g1, 1.7]], tumba=70,
             entra="sube", t0=tBes - .25, t1=g1 + 1, giro=[[tBes - .25, -25], [g1, 15]], vuela=[.12, 1.7], mancha=False,
             opaco=True, brillo="#c0281a", brilloK=.12),
    ]
    cam = [dict(t=g0, u=.55, v=.44, dist=104, incl=70, giro=-14),
           dict(t=tDie + 1.7, u=.55, v=.45, dist=100, incl=66, giro=-9),
           dict(t=tTra + 1.0, u=.55, v=.47, dist=92, incl=63, giro=-3),
           dict(t=VEN[0] - .05, u=.55, v=.47, dist=92, incl=63, giro=-3),   # revisor: sin acercarse antes del clip (5 y 7 se cortaban)
           dict(t=VEN[0] + .3, u=.56, v=.52, dist=74, incl=58, giro=4),
           dict(t=tLug, u=.74, v=.66, dist=46, incl=42, giro=16),
           dict(t=tCas + .6, u=.62, v=.62, dist=34, incl=38, giro=10),
           dict(t=tUno, u=GR[0] + .02, v=GR[1] + .004, dist=22, incl=40, giro=-2),
           dict(t=tBes, u=GR[0], v=GR[1] - .004, sobre=3.0, dist=19, incl=40, giro=-10),
           dict(t=tCon, u=GR[0], v=GR[1] - .006, sobre=2.9, dist=20, incl=40, giro=-14),
           dict(t=g1, u=GR[0] - .005, v=GR[1] - .005, sobre=2.6, dist=21, incl=41, giro=-20)]
    VENTANAS["at_gancho"] = [VEN + ["intro_2"]]
    toma("at_gancho", g0, g1, capas, cam, desenfoque=[[g0, 5.5], [g0 + .9, 3], [tCad, 3.5], [tUno, 4.5], [g1, 4.5]], focoRango=.22,
         fondo="#2a241c", ambientacion=True, sol=[-58, 30, -35],
         estrella="«diez builds de Skyrim tan rotas que parecen trampa» → diez marcadores de misión de Skyrim caen del 10 al 1 en "
                  "su lugar y fallan como un bug; «número uno… la bestia» → el 1 en rojo, brota su lugar y sube el Anillo de Hircine "
                  "→ marcador_roto (capa nueva) → principio 2")


TOMAS["at_gancho"] = at_gancho


# ======================================================================= at_p10 · p10_2-3 (≈ 48,4-65,4 s) · La Ratonera
# «Bajo Riften, en La Ratonera, un boxeador imperial lleva los Guantes del púgil: diez de daño extra en cada puñetazo. / Con
#  Puños de acero, el guantelete daédrico suma dieciocho más. Cincuenta por golpe, cien en sigilo. Y nadie te puede desarmar:
#  ni el grito de los draugr.»
# El Rift sube en losa; bajo Riften arde la luz de antorcha de la Ratonera; ★ MARCA_FUEGO: cada cifra que dice la voz queda
# MARCADA A FUEGO en el papel por un puñetazo, en fila hacia Riften (+10, +18, 50, 100); el guantelete daédrico REAL baja a
# golpear desde «guantelete»; «sigilo» → el papel se oscurece y el 100 sale rojo; «desarmar… grito» → onda azul que lo empuja
# y el guantelete ni se mueve.
def at_p10():
    k2, k3, k4 = "p10_2", "p10_3", "p10_4"
    g0, g1 = F(k2) - .2, E(k4) + .3
    tTru, tDag, tIzq, tDer, tVel = W(k4, "truco"), W(k4, "daga"), W(k4, "izquierda"), W(k4, "derecho"), W(k4, "velocidad")
    tRif, tRat, tGua, tDie, tPun = W(k2, "riften"), W(k2, "ratonera"), W(k2, "guantes"), W(k2, "diez"), W(k2, "punetazo")
    tGtl, tDio, tCin, tCie, tSig = W(k3, "guantelete"), W(k3, "dieciocho"), W(k3, "cincuenta"), W(k3, "cien"), W(k3, "sigilo")
    tDes, tGri, tDra = W(k3, "desarmar"), W(k3, "grito"), W(k3, "draugr")
    VEN = [round(tGri - .15, 3), round(F(k4) + .35, 3)]          # U13: clip real de un draugr gritando; la cámara salta dentro
    RI = U("riften")
    V0 = .748                                           # la fila de marcas, al norte de Riften (lejos del ícono y del lago)
    X = [.800, .836, .872, .908]          # revisor 19-dic: separadas (antes .026 y se leían «+10+1850100»)
    golpes = [tDie + .1, tDio + .05, tCin + .05, tSig - .05]
    items = [dict(u=X[0], v=V0, t=golpes[0], texto="+10", tam=1.5, giro=-8),
             dict(u=X[1], v=V0 + .012, t=golpes[1], texto="+18", tam=1.6, giro=5),
             dict(u=X[2], v=V0 - .002, t=golpes[2], texto="50", tam=2.1, giro=-4),
             dict(u=X[3], v=V0 + .014, t=golpes[3], texto="100", tam=2.6, giro=3, color="#ff2a1a")]
    # el guantelete: entra en «guantelete», sube y baja a cada golpe (de .6 a ~3,6 sobre el papel), y va de marca en marca
    dy = [[tGtl - .3, 3.0]]
    for tg in golpes[1:]:
        dy += [[tg - .2, 2.6], [tg, .7], [tg + .3, 2.2]]
    dy += [[tDes, 2.0], [tGri, 1.9], [tDer - .1, 1.8]]
    rafaga = [round(tDer + .05 + .17 * i, 3) for i in range(int((g1 - .2 - tDer) / .17))]     # «golpea a velocidad de daga»
    for tg in rafaga:
        dy += [[tg, 1.5], [tg + .085, .75]]
    dy += [[g1, 1.6]]
    camina = [[tGtl - .3, X[1], V0], [golpes[1] + .35, X[1], V0], [golpes[2] - .35, X[2], V0], [golpes[2] + .35, X[2], V0],
              [golpes[3] - .3, X[3], V0], [VEN[1], X[3] + .0001, V0], [VEN[1] + .01, X[2] + .006, V0 + .004], [g1, X[2] + .0061, V0 + .004]]
    capas = [PAPEL(gris=[[g0, .18], [tGtl, .22]]),
        LOSA("rift", [[g0 + .2, 0], [g0 + 1.0, 1.0], [g1 - .3, 1.0], [g1, .6]], [[g0 + .2, 0], [g0 + .5, 1]], [[g0 + .2, 0], [g0 + .3, 1]],
             brillo="#ffb35a", brilloAncho=2.0),
        polvo(g0 + .3, .8, poligono=COM["rift"], n=40, trozos=10, tam=1.3, vel=1.2, sube=1.1, semilla=63),
        dict(tipo="luz", u=RI[0], v=RI[1] + .006, dy=.4, color="#ff9a3a", intensidad=[[tRat - .3, 0], [tRat + .3, 45], [tGtl, 30], [g1, 25]],
             dist=6, decae=1.6),
        dict(tipo="letrero", texto="LA RATONERA", sub="bajo Riften", estilo="cartel", entrada="clavo", u=RI[0] - .01, v=RI[1] + .03,
             dy=.8, t0=tRat - .15, t1=tGtl - .2, px=56),
        dict(tipo="letrero", texto="GUANTES DEL PÚGIL", estilo="oro", entrada="barrido", u=X[0] + .005, v=V0 - .035, dy=1.4,
             t0=tGua - .1, t1=tGtl + .4, px=52),
        dict(tipo="marca_fuego", items=items, t1=g1 + 1,
             estrella="«diez de daño… dieciocho más. Cincuenta por golpe, cien en sigilo» → cada cifra queda marcada a fuego en el "
                      "papel por un puñetazo del guantelete daédrico real, en fila hacia Riften → marca_fuego (capa nueva) → principio 2"),
        dict(tipo="modelo", gltf=MT + "guantelete_daedrico.glb", u=X[1], v=V0, ancho=4.0, dy=dy, camina=camina, frente=0,
             entra="cae", t0=tGtl - .3, t1=g1 + 1, mancha=False, opaco=True, brillo="#ff5a2a", brilloK=.1),
        dict(tipo="letrero", texto="EN SIGILO ×2", estilo="tinta", entrada="barrido", u=X[3] - .01, v=V0 + .03, dy=.6,
             t0=tSig + .1, t1=VEN[0], px=54),
        dict(tipo="luz", u=X[3] - .03, v=V0, dy=2.5, color="#7fc8ff", intensidad=[[tGri - .2, 0], [tGri + .1, 60], [tDra + .4, 0]],
             dist=8, decae=1.5),
        dict(tipo="letrero", texto="NADIE TE DESARMA", estilo="piedra", entrada="clavo", u=X[1], v=V0 + .035, dy=.6,
             t0=tDes - .15, t1=VEN[0], px=50),
        # p10_4: la daga de hierro real cae y se clava a la izquierda del guantelete; con «derecho» el puño golpea en ráfaga
        dict(tipo="modelo", gltf=MT + "daga_hierro.glb", u=X[2] - .016, v=V0 + .006, ancho=2.2, oculta="Blood|^Scb", entra="cae", t0=tDag - .2, t1=g1 + 1,
             tumba=90, giro=-30, dy=.5, mancha=False, opaco=True),
        dict(tipo="letrero", texto="MANO IZQUIERDA", estilo="cartel", entrada="clavo", u=X[2] - .03, v=V0 - .012, dy=.6,
             t0=tIzq - .1, t1=g1 + 1, px=46),
        polvo(tDer + .05, g1 - tDer - .2, poligono=_disco(X[2] + .006, V0 + .004, .5, 10), n=60, trozos=6, tam=.7, vel=1.8, sube=.9,
              color="#ffc890", semilla=65),
        dict(tipo="letrero", texto="A VELOCIDAD DE DAGA", estilo="oro", entrada="barrido", u=X[2] + .014, v=V0 + .036, dy=.5,
             t0=tVel - .05, t1=g1 + 1, px=52),
    ]
    cam = [dict(t=g0, u=.83, v=.80, dist=44, incl=50, giro=24),
           dict(t=tRat, u=RI[0] - .01, v=RI[1] - .01, dist=30, incl=48, giro=18),
           dict(t=tDie, u=X[0] + .01, v=V0 + .005, dist=24, incl=50, giro=12),
           dict(t=tDio, u=X[1] + .006, v=V0 + .006, dist=22, incl=46, giro=8),
           dict(t=tCin, u=X[2], v=V0 + .006, dist=22, incl=44, giro=4),
           dict(t=tSig, u=X[3] - .01, v=V0 + .008, dist=21, incl=42, giro=0),
           dict(t=VEN[0], u=X[2] + .005, v=V0 + .01, dist=21, incl=43, giro=-8),
           dict(t=VEN[1], u=X[2] - .004, v=V0 + .016, dist=18, incl=44, giro=-12),
           dict(t=g1, u=X[2] - .002, v=V0 + .016, dist=15, incl=45, giro=-16)]
    VENTANAS["at_p10"] = [VEN + ["p10_3"]]
    toma("at_p10", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.2, ambientacion=True, sol=[-50, 34, 20],
         noche=[[g0, 0], [tSig - .3, 0], [tSig + .4, .55], [tDes, .55], [tDes + .6, .2]],
         estrella="«diez de daño… dieciocho más. Cincuenta por golpe, cien en sigilo» → cada cifra queda marcada a fuego en el papel "
                  "por un puñetazo del guantelete daédrico real → marca_fuego (capa nueva) → principio 2")


TOMAS["at_p10"] = at_p10


# ======================================================================= at_p9 · p9_2-3 (≈ 91-110,6 s) · Túmulo de Kolbjorn
# «En Solstheim, en el Túmulo de Kolbjorn, hay un libro negro de Hermaeus Mora. Uno de sus secretos: treinta segundos en los que
#  los ataques de poder no gastan aguante. / Súmale Limpieza, el ataque de poder lateral que golpea a todos los que tienes
#  alrededor. Medio minuto girando el hacha al doble de daño, y la barra verde ni se mueve.»
# Solstheim no está en el papel: la cámara va al NE, sobre el Mar de los Fantasmas, al marcador del gancho; el LIBRO NEGRO real
# sube del agua con luz verde de Hermaeus Mora; ★ BARRA_AGUANTE: la barra verde del HUD, gigante, con «30 s»; cada ataque de
# poder intenta morderla (trozo rojo que se deshace, «−0»); «Limpieza» → el hacha de batalla orca real gira como un trompo y
# cada vuelta es un golpe que la barra no paga; «alrededor» → onda que barre el círculo; «al doble» → «×2».
def at_p9():
    k2, k3 = "p9_2", "p9_3"
    g1 = E(k3) + .3
    g0 = W(k2, "tumulo") - .3
    tTum, tLib, tTre, tAta, tGas = W(k2, "tumulo"), W(k2, "libro"), W(k2, "treinta"), W(k2, "ataques"), W(k2, "gastan")
    tLim, tAlr, tGir, tDob, tBar = W(k3, "limpieza"), W(k3, "alrededor"), W(k3, "girando"), W(k3, "doble"), W(k3, "barra")
    tTod = W(k3, "todos")
    KO = U("solstheim_k")
    C = [KO[0] - .028, KO[1] + .05]                     # el claro de papel donde gira el hacha (mar, al SO del marcador)
    vueltas = []
    t = tLim + .2
    while t < g1 - .3:
        vueltas.append(round(t, 3)); t += .62
    golpes = [tAta + .1, tGas + .1] + vueltas
    capas = [PAPEL(gris=[[g0, .2], [tLib, .26]]),
        dict(tipo="marcador_roto", items=[dict(u=KO[0], v=KO[1], n=9, t=g0 - 2)], dy=1.0, alto=1.3, glitch=[[g0, .3], [tLib, 0]],
             t1=tTre - .7),   # se apaga dentro de la ventana del Libro Negro
        dict(tipo="letrero", texto="TÚMULO DE KOLBJORN", sub="Solstheim", estilo="pergamino", entrada="clavo", u=KO[0] - .02, v=KO[1] + .04,
             dy=.6, t0=tTum - .1, t1=tTre - .2, px=50),
        # 19-dic: sin modelo del libro (tapa sin textura en 3 rondas del revisor) → el Libro Negro va en ventana de clip real (abajo)
        dict(tipo="luz", u=KO[0], v=KO[1], dy=1.2, color="#4dff7a", intensidad=[[tLib - .3, 0], [tLib + .4, 22], [g1, 16]], dist=6, decae=1.6),
        dict(tipo="barra_aguante", u=C[0] + .004, v=C[1] - .016, dy=3.4, ancho=7.5, alto=.6, muerde=0, t0=tTre - .2, t1=g1 + 1, golpes=golpes,
             reloj=dict(texto="30 s SIN GASTAR"),
             estrella="«treinta segundos en los que los ataques de poder no gastan aguante… y la barra verde ni se mueve» → la barra "
                      "de aguante del HUD, gigante: cada golpe intenta morderla y el rojo se deshace → barra_aguante (capa nueva) → principio 2"),
        dict(tipo="modelo", gltf=MT + "hacha_3_orco.glb", u=C[0], v=C[1], alto=1.5, dy=1.2, entra="crece", oculta="Blood", brillo="#ffd9a0", brilloK=.08,
             t0=tLim - .2, t1=g1 + 1, giro=[[tLim - .2, 0], [g1, round(360 * (g1 - tLim) / .62)]], mancha=False, opaco=True),
        dict(tipo="luz", u=C[0], v=C[1], dy=1.4, color="#ffd27a", intensidad=[[tLim - .2, 0]] + [[x, 30] for x in vueltas[::2]], dist=6, decae=1.6),
        polvo(tAlr - .2, 1.2, poligono=_disco(C[0], C[1], 1.8, 16), n=40, trozos=0, tam=1.0, vel=1.6, sube=.6, semilla=71),
        # «golpea a todos los que tienes alrededor»: seis cráneos de draugr en corro; la pasada del hacha los manda volando
        *[dict(tipo="modelo", gltf=MT + "craneo.glb", u=C[0] + .022 * math.cos(j * 1.047), v=C[1] + .029 * math.sin(j * 1.047), alto=.95,
               dy=[[tTod - .05, .05], [tTod + .1 + .06 * j, .05], [tTod + .45 + .06 * j, 1.5], [tTod + 1.1 + .06 * j, -.6]],
               camina=[[tTod + .1 + .06 * j, C[0] + .022 * math.cos(j * 1.047), C[1] + .029 * math.sin(j * 1.047)],
                       [tTod + 1.1 + .06 * j, C[0] + .05 * math.cos(j * 1.047), C[1] + .066 * math.sin(j * 1.047)]], frente=180,
               entra="crece", t0=round(tLim + .15 * j, 3), t1=tTod + 1.15 + .06 * j, mancha=.5, opaco=True) for j in range(6)],
        dict(tipo="letrero", texto="LIMPIEZA", sub="ataque de poder lateral", estilo="runa", entrada="barrido", u=C[0] - .03, v=C[1] + .03,
             dy=.5, t0=W(k3, "lateral") + .5, t1=tDob - .3, px=52),
        dict(tipo="letrero", texto="×2 DAÑO", estilo="tinta", entrada="clavo", u=C[0] - .025, v=C[1] + .03, dy=.5,
             t0=tDob - .15, t1=g1 + 1, px=60),
    ]
    cam = [dict(t=g0, u=KO[0] - .03, v=KO[1] + .09, dist=34, incl=52, giro=-22),
           dict(t=tLib, u=KO[0] - .01, v=KO[1] + .05, dist=20, incl=46, giro=-16),
           dict(t=tTre + .4, u=C[0] + .005, v=C[1] + .01, dist=26, incl=48, giro=-10),
           dict(t=tLim, u=C[0], v=C[1] + .01, dist=24, incl=46, giro=-4),
           dict(t=tDob, u=C[0] - .003, v=C[1] + .01, dist=22, incl=45, giro=4),
           dict(t=g1, u=C[0] - .006, v=C[1] + .012, dist=25, incl=47, giro=10)]
    VENTANAS["at_p9"] = [[round(tLib - .3, 3), round(tTre - .25, 3), "p9_2 (Libro Negro de Hermaeus Mora: clip real)"],
                         [round(tLim - .1, 3), round(W(k3, "lateral") + .5, 3), "p9_3"]]
    toma("at_p9", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.22, ambientacion=True, sol=[-35, 30, -50],
         estrella="«treinta segundos en los que los ataques de poder no gastan aguante… la barra verde ni se mueve» → la barra de "
                  "aguante del HUD, gigante, que cada golpe del hacha orca intenta morder y no puede → barra_aguante (capa nueva) → principio 2")


TOMAS["at_p9"] = at_p9


# ======================================================================= at_p8 · p8_2-3 (≈ 141,8-160,7 s) · Fuerte Amol
# «El tomo está en la prisión del Fuerte Amol, en Paraje del Este. Dentro de un cubo, debajo de una linterna. Y lo cuidan cinco
#  magos. / Con Vinculación mística, cada disparo hace cuarenta y ocho. Al nivel uno. Y funciona donde te quitan todo: en la
#  cárcel, en la mina Cidhna, en la embajada thalmor.»
# Paraje del Este sube en losa; en el Fuerte Amol, piezas REALES: el tomo de conjuración se hunde en el cubo, la linterna baja
# encima con su luz, y cinco estatuas de mago brotan en corro; «Vinculación mística» → el arco ligado real se materializa;
# ★ FLECHAS_ESPECTRALES: andanadas violeta que caen con su «48»; «la cárcel, la mina Cidhna, la embajada thalmor» → la cámara
# se abre a todo Skyrim y las andanadas cruzan el mapa hasta Markarth y la embajada.
def at_p8():
    k2, k3, k4 = "p8_2", "p8_3", "p8_4"
    g0, g1 = F(k2) - .2, E(k4) + .25
    tDes, tHue, tDra, tGra, tIgu = W(k4, "despues"), W(k4, "hueso"), W(k4, "dragon"), W(k4, "gratis"), W(k4, "igual")
    tTom, tPri, tFue, tCub, tLin, tCin = W(k2, "tomo"), W(k2, "prision"), W(k2, "fuerte"), W(k2, "cubo"), W(k2, "linterna"), W(k2, "cinco")
    tVin, tDis, tCua, tNiv, tQui = W(k3, "vinculacion"), W(k3, "disparo"), W(k3, "cuarenta"), W(k3, "nivel"), W(k3, "quitan")
    tCar, tMin, tEmb = W(k3, "carcel"), W(k3, "mina"), W(k3, "embajada")
    VEN = [round(E(k3) - .5, 3), round(F(k4) + 1.2, 3)]           # U13: clip real del arco ligado; la cámara vuelve a Amol dentro
    AM, MK, EM = U("fuerte_amol"), U("cidhna"), U("embajada")
    ARCO = [AM[0] + .012, AM[1] - .004, 2.8]
    D1 = [AM[0] - .045, AM[1] + .02]
    magos = [[round(AM[0] + .026 * math.cos(a), 4), round(AM[1] + .034 * math.sin(a), 4), a] for a in [i * 2 * math.pi / 5 + .3 for i in range(5)]]
    capas = [PAPEL(gris=[[g0, .18], [tQui, .2]]),
        LOSA("eastmarch", [[g0 + .2, 0], [g0 + 1.0, 1.0], [tQui, 1.0], [tQui + .8, 0]], [[g0 + .2, 0], [g0 + .5, 1]], [[g0 + .2, 0], [g0 + .3, 1]],
             brillo="#c9a6ff", brilloAncho=2.0),
        polvo(g0 + .3, .8, poligono=COM["eastmarch"], n=40, trozos=10, tam=1.3, vel=1.2, sube=1.1, semilla=67),
        dict(tipo="letrero", texto="FUERTE AMOL", sub="la prisión", estilo="cartel", entrada="clavo", u=AM[0] - .012, v=AM[1] + .04, dy=.6,
             t0=tPri - .1, t1=tVin, px=50),
        dict(tipo="modelo", gltf=MT + "tomo_conjuracion.glb", u=AM[0], v=AM[1], ancho=1.4, dy=[[tTom, 1.0], [tCub, 1.0], [tCub + .5, .25]],
             entra="crece", t0=tTom - .05, t1=tCub + .6, giro=25, mancha=False, opaco=True),
        dict(tipo="modelo", gltf=MT + "cubo.glb", u=AM[0], v=AM[1], alto=1.3, entra="cae", t0=tCub - .25, t1=g1 + 1, giro=10, opaco=True),
        dict(tipo="modelo", gltf=MT + "linterna.glb", u=AM[0], v=AM[1], alto=1.1, dy=[[tLin - .2, 3.2], [tLin + .5, 1.6]], vuela=[.05, 1.2],
             t0=tLin - .25, t1=g1 + 1, mancha=False, opaco=True),
        dict(tipo="luz", u=AM[0], v=AM[1], dy=1.7, color="#ffb45a", intensidad=[[tLin, 0], [tLin + .4, 26], [g1, 20]], dist=4, decae=1.8),
        *[dict(tipo="modelo", gltf=MT + "estatua_mago.glb", u=m[0], v=m[1], alto=1.8, entra="sube", t0=round(tCin - .15 + .1 * j, 3),
               t1=g1 + 1, giro=round(90 - math.degrees(m[2]), 1), opaco=True) for j, m in enumerate(magos)],
        dict(tipo="letrero", texto="5 MAGOS", estilo="piedra", entrada="clavo", u=AM[0] + .035, v=AM[1] + .04, dy=.5, t0=tCin, t1=tVin + .3, px=48),
        dict(tipo="modelo", gltf=ARMA.get("arco_ligado", MT + "arco_ligado.glb"), u=ARCO[0], v=ARCO[1], ancho=3.6, tumba=90, dy=ARCO[2], oculta="Refraction|Flames",
             entra="escala", t0=tVin - .1, t1=g1 + 1, giro=-70, vuela=[.12, 1.5], mancha=False, brillo="#b98cff", brilloK=.35),
        dict(tipo="luz", u=ARCO[0], v=ARCO[1], dy=ARCO[2], color="#a77bff", intensidad=[[tVin - .1, 0], [tVin + .4, 40], [g1, 35]], dist=7, decae=1.6),
        dict(tipo="letrero", texto="VINCULACIÓN MÍSTICA", estilo="runa", entrada="barrido", u=ARCO[0] + .01, v=ARCO[1] + .05, dy=.6,
             t0=tVin - .1, t1=tNiv - .1, px=50),
        dict(tipo="letrero", texto="NIVEL 1", estilo="pergamino", entrada="clavo", u=D1[0] - .01, v=D1[1] + .035, dy=.4,
             t0=tNiv - .1, t1=tQui + .4, px=56),
        dict(tipo="flechas_espectrales", de=ARCO, dur=1.1, t1=g1 + 1,
             tiros=[dict(a=D1, t=round(tDis - .1, 3), n=5, texto="48"),
                    dict(a=[AM[0] - .004, AM[1] + .008], t=round(tCar - .9, 3), n=3, texto="48", abre=.06),
                    dict(a=MK, t=round(tMin - .6, 3), n=5, texto="48"),
                    dict(a=EM, t=round(tEmb - .5, 3), n=5, texto="48")],
             estrella="«cada disparo hace cuarenta y ocho… en la cárcel, en la mina Cidhna, en la embajada thalmor» → andanadas de "
                      "flechas violeta del arco ligado real cruzan Skyrim y cada una cae con su «48» → flechas_espectrales (capa nueva) → principio 2"),
        dict(tipo="letrero", texto="MINA CIDHNA", estilo="cartel", entrada="clavo", u=MK[0] + .045, v=MK[1] + .05, dy=.5,
             t0=tMin + .2, t1=VEN[0] + .3, px=60),
        dict(tipo="letrero", texto="EMBAJADA THALMOR", estilo="cartel", entrada="clavo", u=EM[0] + .03, v=EM[1] + .05, dy=.5,
             t0=tEmb + .3, t1=VEN[0] + .3, px=60),
        # p8_4: cinco flechas de hueso de dragón reales se abren en abanico junto al arco y, con «dispara», vuelan a la diana
        *[dict(tipo="modelo", gltf=MT + "flecha_hueso.glb", u=ARCO[0], v=ARCO[1], ancho=3.2, oculta="Quiver|Arrow1", entra="escala", t0=round(tHue - .1 + .08 * j, 3),
               t1=g1 + 1, mancha=False, opaco=True, frente=90,
               camina=[[tHue, round(ARCO[0] - .004 + .002 * j, 4), round(ARCO[1] + .008 - .004 * j, 4)],
                       [tIgu - .5, round(ARCO[0] - .004 + .002 * j, 4), round(ARCO[1] + .008 - .004 * j, 4)],
                       [tIgu + .25, round(D1[0] + .002 * (j - 2), 4), round(D1[1] + .002 * (j - 2), 4)]],
               dy=[[tHue, ARCO[2] + .4], [tIgu - .5, ARCO[2] + .4], [tIgu + .25, .3]], brillo="#fff3d6", brilloK=.2) for j in range(5)],
        polvo(tIgu + .25, .6, poligono=_disco(D1[0], D1[1], .5, 10), n=40, trozos=8, tam=.9, vel=1.6, sube=1.0, color="#f6ead0", semilla=69),
        dict(tipo="letrero", texto="HUESO DE DRAGÓN", sub="el arco gratis las dispara igual", estilo="tinta", entrada="barrido",
             u=ARCO[0] + .01, v=ARCO[1] + .05, dy=.6, t0=tHue + .2, t1=g1 + 1, px=48),
    ]
    cam = [dict(t=g0, u=AM[0] + .03, v=AM[1] + .06, dist=34, incl=50, giro=20),
           dict(t=tCub, u=AM[0] + .004, v=AM[1] + .01, dist=13, incl=44, giro=14),
           dict(t=tCin + .4, u=AM[0], v=AM[1] + .012, dist=15, incl=46, giro=8),
           dict(t=tVin + .6, u=AM[0] - .01, v=AM[1] + .01, dist=20, incl=48, giro=2),
           dict(t=tNiv, u=AM[0] - .022, v=AM[1] + .015, dist=24, incl=50, giro=-2),
           dict(t=tCar, u=AM[0] - .06, v=AM[1] - .02, dist=46, incl=55, giro=-6),
           dict(t=tEmb, u=.39, v=.38, dist=88, incl=60, giro=-10),
           dict(t=VEN[1] - .01, u=.385, v=.38, dist=89, incl=60, giro=-11),
           dict(t=VEN[1], u=(ARCO[0] + D1[0]) / 2, v=AM[1] + .016, sobre=1.8, dist=18, incl=48, giro=-14),
           dict(t=g1, u=(ARCO[0] + D1[0]) / 2 - .004, v=AM[1] + .016, sobre=1.6, dist=16, incl=47, giro=-20)]
    VENTANAS["at_p8"] = [VEN + ["p8_3"]]
    toma("at_p8", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [tCar, 3], [tEmb, 4], [g1, 4]], focoRango=.22, ambientacion=True,
         sol=[-45, 32, 30],
         estrella="«cada disparo hace cuarenta y ocho… en la cárcel, en la mina Cidhna, en la embajada thalmor» → andanadas de flechas "
                  "violeta del arco ligado real cruzan Skyrim con su «48» → flechas_espectrales (capa nueva) → principio 2")


TOMAS["at_p8"] = at_p8


def _elipse(u, v, ru, rv, giro=0, n=28):
    a0 = math.radians(giro)
    return [[round(u + ru * math.cos(a) * math.cos(a0) - rv * math.sin(a) * math.sin(a0), 5),
             round(v + ru * math.cos(a) * math.sin(a0) + rv * math.sin(a) * math.cos(a0), 5)] for a in [i * 2 * math.pi / n for i in range(n)]]


# ======================================================================= at_p7 · p7_2-3 (≈ 191,7-209,5 s) · Fuerte Guardia del Alba
# «En el Fuerte Guardia del Alba, al este de Riften, Sorine Jurard te pide piezas enanas. Repites su encargo seis veces, y Gunmar
#  te forja la ballesta enana mejorada. / Cada virote ignora la mitad de la armadura del enemigo. Y con Disparo poderoso, tres de
#  cada cuatro lo tiran al suelo.»
# El valle del Fuerte (al este de Riften, contra la frontera) brota en losa alargada; «piezas enanas» → chatarra y engranajes
# enanos reales; «seis veces» → seis engranajes caen uno a uno en fila con su cuenta; «Gunmar te forja» → yunque real, tres
# martillazos de chispa y la ballesta enana real sale al rojo y se enfría; ★ DIANAS: cuatro dianas de tiro reales en fila; con
# «la mitad de la armadura» un virote se clava en la primera y «−50 % ARMADURA»; «tres de cada cuatro… al suelo» → caen tres
# de las cuatro, la cuarta aguanta.
def at_p7():
    k2, k3 = "p7_2", "p7_3"
    g0, g1 = F(k2) - .2, E(k3) + .35
    tFue, tEst, tSor, tPie, tRep, tSei = W(k2, "fuerte"), W(k2, "este"), W(k2, "sorine"), W(k2, "piezas"), W(k2, "repites"), W(k2, "seis")
    tGun, tFor, tBal = W(k2, "gunmar"), W(k2, "forja"), W(k2, "ballesta")
    tVir, tMit, tArm, tDis, tTre, tSue = W(k3, "virote"), W(k3, "mitad"), W(k3, "armadura"), W(k3, "disparo"), W(k3, "tres"), W(k3, "suelo")
    FA = U("dawnguard")
    YU = [FA[0] - .03, FA[1] - .008]                    # yunque (al oeste del fuerte, sobre el papel del valle)
    DI = [[round(FA[0] - .07 + .016 * i, 4), round(FA[1] + .03 - .004 * i, 4)] for i in range(4)]   # dianas en fila
    caen = [tTre + .15, tTre + .45, tTre + .75]
    capas = [PAPEL(gris=[[g0, .18], [tVir, .22]]),
        dict(tipo="losa", poligono=_elipse(FA[0] - .035, FA[1] + .005, .065, .05, 15), tinteK=.03, grosor=1.0,
             elev=[[g0 + .2, 0], [g0 + 1.0, 1.0], [tVir - .6, 1.0], [tVir + .2, .2], [g1, .2]], sale=[[g0 + .2, 0], [g0 + .5, 1]], op=[[g0 + .2, 0], [g0 + .3, 1]],
             brillo="#9fc4ff", brilloAncho=2.0, canto="#2b2116", centro=[FA[0] - .035, FA[1] + .005]),
        polvo(g0 + .3, .8, poligono=_elipse(FA[0] - .035, FA[1] + .005, .065, .05, 15), n=40, trozos=10, tam=1.2, vel=1.2, sube=1.1, semilla=73),
        dict(tipo="letrero", texto="FUERTE GUARDIA DEL ALBA", sub="al este de Riften", estilo="cartel", entrada="clavo", u=FA[0] - .02,
             v=FA[1] - .035, dy=.8, t0=tFue - .1, t1=tRep, px=50),
        dict(tipo="modelo", gltf=MT + "escudo_guardia_alba.glb", u=FA[0], v=FA[1], escala=.03, dy=1.0, tumba=-75, entra="crece",
             t0=tFue, t1=g1 + 1, giro=-20, vuela=[.08, 1.3], mancha=False, opaco=True),
        *[dict(tipo="modelo", gltf=MT + "engranaje_enano.glb", u=round(YU[0] - .03 + .009 * j, 4), v=YU[1] + .016, ancho=.85, entra="cae", brillo="#d9a54a", brilloK=.15,
               t0=round(tRep + .22 * j, 3), t1=g1 + 1, giro=15 * j, opaco=True) for j in range(6)],
        dict(tipo="letrero", texto="×6 ENCARGOS", estilo="pergamino", entrada="clavo", u=YU[0] - .008, v=YU[1] + .045, dy=.4,
             t0=tSei, t1=tBal - .15, px=52),
        dict(tipo="modelo", gltf=MT + "yunque.glb", u=YU[0], v=YU[1], ancho=1.1, entra="sube", t0=tGun - .3, t1=g1 + 1, giro=-10, opaco=True),
        dict(tipo="luz", u=YU[0], v=YU[1], dy=1.0, color="#ff8a2a", intensidad=[[tFor - .1, 0], [tFor + .05, 70], [tFor + .3, 10], [tFor + .45, 70],
             [tFor + .7, 10], [tBal, 80], [tBal + 1.5, 15]], dist=5, decae=1.6),
        polvo(tFor, .5, poligono=_disco(YU[0], YU[1], .5, 10), n=30, trozos=0, tam=.5, vel=2.2, sube=1.6, color="#ffb050", semilla=75),
        dict(tipo="modelo", gltf=MT + "ballesta_enana.glb", u=YU[0], v=YU[1] + .006, escala=.022, dy=.6, entra="crece", t0=tBal - .2, t1=g1 + 1,
             giro=[[tBal - .2, -40], [g1, 40]], vuela=[.08, 1.4], mancha=False, opaco=True, brillo="#ff6a1a", brilloK=.3),
        dict(tipo="letrero", texto="BALLESTA ENANA MEJORADA", estilo="oro", entrada="barrido", u=YU[0] - .014, v=YU[1] + .056, dy=.5,
             t0=tBal + .1, t1=tMit, px=50),
        *[dict(tipo="modelo", gltf=MT + "diana_disco.glb", u=d[0], v=d[1], alto=2.1, entra="sube", t0=round(tVir - .4 + .12 * i, 3), t1=g1 + 1,
               giro=180, tumba=[[caen[i - 1] if i else g1 + 5, 0], [(caen[i - 1] if i else g1 + 5) + .45, 84]] if i else None, opaco=True)
          for i, d in enumerate(DI)],
        *[dict(tipo="modelo", gltf=MT + "virote_acero.glb", u=d[0], v=d[1] + .002, escala=.02, dy=.75, tumba=90, entra="escala",
               t0=round((tMit if i == 0 else caen[i - 1] - .1) if i < 4 else 0, 3), t1=g1 + 1, giro=180, mancha=False, opaco=True,
               vuelve="el mismo virote de la ballesta enana, uno por diana")
          for i, d in enumerate(DI[:4])],
        dict(tipo="letrero", texto="−50 % ARMADURA", estilo="tinta", entrada="barrido", u=DI[0][0], v=DI[0][1] + .035, dy=.4,
             t0=tArm - .1, t1=tTre - .1, px=54),
        dict(tipo="letrero", texto="3 DE CADA 4, AL SUELO", estilo="piedra", entrada="clavo", u=DI[1][0] + .008, v=DI[1][1] + .04, dy=.4,
             t0=tTre - .05, t1=g1 + 1, px=50),
    ]
    for c in capas:
        if c.get("tumba") is None and "tumba" in c:
            del c["tumba"]
    cam = [dict(t=g0, u=FA[0] - .07, v=FA[1] + .05, dist=34, incl=52, giro=26),
           dict(t=tSor, u=FA[0] - .03, v=FA[1] + .01, dist=22, incl=48, giro=18),
           dict(t=tRep, u=YU[0] - .012, v=YU[1] + .02, dist=17, incl=46, giro=12),
           dict(t=tBal, u=YU[0], v=YU[1] + .012, dist=14, incl=44, giro=6),
           dict(t=tVir, u=DI[1][0], v=DI[1][1] + .015, dist=14.5, incl=44, giro=4),
           dict(t=tTre, u=DI[1][0] + .006, v=DI[1][1] + .016, dist=14.5, incl=52, giro=2),
           dict(t=g1, u=DI[2][0], v=DI[2][1] + .016, dist=15, incl=58, giro=0)]
    toma("at_p7", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.2, ambientacion=True, sol=[-40, 30, 25],
         estrella="«con Disparo poderoso, tres de cada cuatro lo tiran al suelo» → cuatro dianas de tiro reales en fila: un virote en cada "
                  "una y caen tres, la cuarta aguanta → dianas que caen (modelos del juego) → principio 2")


TOMAS["at_p7"] = at_p7


# la Serpiente (signo de la piedra ofidia): estrellas en el plano de la cámara, de la cola a la cabeza (la última muerde)
SERPIENTE = [[-3.2, -.9], [-2.5, -.2], [-1.7, -.6], [-1.0, .3], [-.2, -.1], [.5, .7], [1.3, .3], [1.9, 1.0], [2.6, .7], [3.1, 1.3]]


# ======================================================================= at_p6 · p6_2-3 (≈ 242,3-260,4 s) · piedra ofidia
# «Y si te falta magia: la piedra ofidia, en una isla de hielo del Mar de los Fantasmas, al este del Colegio de Hibernalia. Una
#  vez al día, paraliza a distancia. / Y en Solstheim, la armadura de Ahzidal paraliza siete segundos a quien te golpee cuerpo a
#  cuerpo. Cinco veces de cada cien.»
# La cámara sale del Colegio hacia el este, sobre el Mar de los Fantasmas; la isla de hielo brota (losa blanca) y la piedra
# ofidia REAL sube; ★ CONSTELACION: en el cielo se enciende su signo, la Serpiente, estrella a estrella, y con «paraliza a
# distancia» la cabeza se lanza y muerde al atronach de escarcha real que flotaba en el hielo: anillos verdes, queda quieto;
# «Solstheim… Ahzidal» → la cámara sigue al NE, al marcador del Túmulo de Kolbjorn: «7 s» y «5 DE CADA 100».
def at_p6():
    k2, k3 = "p6_2", "p6_3"
    g0, g1 = F(k2) - .2, E(k3) + .3
    tPie, tIsl, tHie, tCol, tVez, tPar, tDis = W(k2, "piedra"), W(k2, "isla"), W(k2, "hielo"), W(k2, "colegio"), W(k2, "vez"), W(k2, "paraliza"), W(k2, "distancia")
    tSol, tAhz, tSie, tCin = W(k3, "solstheim"), W(k3, "ahzidal"), W(k3, "siete"), W(k3, "cinco")
    PS, CO_, KO = U("piedra_serpiente"), U("colegio"), U("solstheim_k")
    AT = [PS[0] - .032, PS[1] + .012]                    # el atronach, en el hielo al oeste de la piedra
    capas = [PAPEL(gris=[[g0, .18], [tPie, .22]]),
        dict(tipo="ruta", ruta=[[CO_[0], CO_[1]], [round((CO_[0] + PS[0]) / 2, 4), round(min(CO_[1], PS[1]) - .012, 4)], [PS[0], PS[1]]],
             t0=tCol - .4, dur=1.0, color="#e8f4ff", op=[[tSol, 1], [tSol + .5, 0]]),
        dict(tipo="losa", poligono=_elipse(PS[0] - .012, PS[1] + .004, .036, .024, -10, 22), tinteK=.0, grosor=.8,
             elev=[[tIsl - .2, 0], [tIsl + .6, .7], [tSol + .5, .7], [g1, .7]], sale=[[tIsl - .2, 0], [tIsl + .1, 1]], op=[[tIsl - .2, 0], [tIsl - .1, 1]],
             brillo="#dff3ff", brilloAncho=2.4, canto="#c9dbe6", centro=[PS[0] - .012, PS[1] + .004]),
        polvo(tIsl - .1, 1.0, poligono=_elipse(PS[0] - .012, PS[1] + .004, .036, .024, -10, 22), n=50, trozos=0, tam=.8, vel=.9, sube=1.2,
              color="#f4fbff", semilla=81),
        dict(tipo="modelo", gltf=MT + "piedra_serpiente.glb", u=PS[0], v=PS[1], alto=2.0, oculta="Beam|Glow|Spikes|swirls|Wisps", nivel=0,
             entra="sube", t0=tPie - .2, t1=g1 + 1, giro=-15, opaco=True),
        dict(tipo="letrero", texto="PIEDRA OFIDIA", sub="isla de hielo · Mar de los Fantasmas", estilo="piedra", entrada="clavo",
             u=PS[0] + .01, v=PS[1] + .04, dy=.6, t0=tPie, t1=tVez - .2, px=52),
        dict(tipo="modelo", gltf=MT + "atronach_escarcha.glb", u=AT[0], v=AT[1], alto=2.4, brillo="#9fe0ff", brilloK=.18, entra="crece", t0=tHie, t1=g1 + 1, giro=60,
             dy=.7, vuela=[.15, 1.6], opaco=True),
        dict(tipo="constelacion", u=PS[0] - .012, v=PS[1] - .002, dy=3.4, escala=1.25, estrellas=SERPIENTE, t0=tVez - .3, paso=.13,
             golpe=dict(t=tDis - .15, a=AT, dur=.32), t1=tSol + .6,
             estrella="«una vez al día, paraliza a distancia» → sobre la piedra ofidia se enciende su signo, la Serpiente, estrella a "
                      "estrella, y su cabeza se lanza y muerde al atronach: anillos de parálisis → constelacion (capa nueva) → principio 2"),
        dict(tipo="luz", u=AT[0], v=AT[1], dy=.8, color="#b6ff5a", intensidad=[[tDis, 0], [tDis + .2, 60], [tSol + .5, 30], [tSie, 40], [g1, 35]], dist=5, decae=1.6),
        dict(tipo="letrero", texto="PARALIZADO", estilo="runa", entrada="barrido", u=AT[0] - .01, v=AT[1] + .03, dy=.4,
             t0=tDis + .25, t1=tAhz - .2, px=50),
        dict(tipo="letrero", texto="7 s PARALIZADO", estilo="tinta", entrada="barrido", u=AT[0] - .012, v=AT[1] + .03, dy=.4,
             t0=tSie - .1, t1=g1 + 1, px=52),
        dict(tipo="letrero", texto="5 DE CADA 100", estilo="tinta", entrada="barrido", u=AT[0] + .022, v=AT[1] + .03, dy=.4,
             t0=tCin - .1, t1=g1 + 1, px=52),
    ]
    cam = [dict(t=g0, u=CO_[0] + .02, v=CO_[1] + .06, dist=32, incl=52, giro=14),
           dict(t=tPie, u=PS[0] - .012, v=PS[1] + .016, dist=16, incl=47, giro=10),
           dict(t=tCol, u=PS[0] - .03, v=PS[1] + .022, dist=22, incl=49, giro=6),
           dict(t=tVez, u=PS[0] - .015, v=PS[1] + .012, sobre=1.6, dist=16, incl=46, giro=3),
           dict(t=tPar, u=PS[0] - .016, v=PS[1] + .012, sobre=1.6, dist=15, incl=46, giro=1),
           dict(t=tSol + .4, u=AT[0] + .004, v=AT[1] + .02, dist=17, incl=47, giro=-6),
           dict(t=tSie - .1, u=AT[0] + .006, v=AT[1] + .02, dist=17, incl=47, giro=-10),
           dict(t=g1, u=AT[0] + .008, v=AT[1] + .021, dist=16, incl=47, giro=-12)]
    VENTANAS["at_p6"] = [[round(tSol - .1, 3), round(tSie - .15, 3), "p6_3 (Armadura de Ahzidal: clip real)"]]
    toma("at_p6", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.22, ambientacion=True, sol=[-30, 26, -40],
         noche=[[g0, 0], [tVez - .5, 0], [tVez + .3, .55], [tSol, .55], [tSol + .7, 0]],
         estrella="«una vez al día, paraliza a distancia» → sobre la piedra ofidia se enciende su signo, la Serpiente, y muerde al "
                  "atronach de escarcha → constelacion (capa nueva) → principio 2")


TOMAS["at_p6"] = at_p6


# ======================================================================= at_p5a · p5_1-2 (≈ 289,2-303,4 s) · Vigilia de Saering
# «En la Vigilia de Saering, en Solstheim, está la primera palabra de Someter voluntad. Con las tres, doblegas a un dragón, y te
#  montas en él. / Y si no lo montas, no se va: se queda volando sobre ti, peleando a tu lado.»
# Al NE (Solstheim, fuera del papel, en su marcador del gancho) brota el MURO DE PALABRAS real; ★ GRITO_ONDA: «primera palabra»
# → GOL sale del muro en anillos de Thu'um hacia el dragón (aletea con su esqueleto real) que llega del oeste; «con las tres»
# → HAH y DOV detrás; el dragón queda envuelto en halo azul (doblegado); «no se va: se queda volando sobre ti» → da vueltas
# sobre el muro, a tu lado.
def at_p5a():
    k1, k2 = "p5_1", "p5_2"
    g0, g1 = F(k1) - .2, E(k2) + .3
    tVig, tPri, tSom, tTre, tDob, tMon = W(k1, "vigilia"), W(k1, "primera"), W(k1, "someter"), W(k1, "tres"), W(k1, "doblegas"), W(k1, "montas")
    tNoV, tVol, tPel = W(k2, "va"), W(k2, "volando"), W(k2, "peleando")
    SS = U("solstheim_s")
    MU = [SS[0] - .006, SS[1] + .012]                    # el muro, junto al marcador
    EN = [MU[0] - .036, MU[1] + .044]                    # el enemigo, al sur del dragón (revisor: el fuego no cruza el muro)
    DR0 = [SS[0] - .07, SS[1] + .03]                    # el dragón llega del oeste y se queda a esta distancia
    vuelta = [[tNoV + .2 + (tPel - .8 - tNoV) * i / 12, round(MU[0] + .022 * math.cos(math.pi + i * math.pi / 6), 4),
               round(MU[1] + .026 * math.sin(math.pi + i * math.pi / 6), 4)] for i in range(13)]
    capas = [PAPEL(gris=[[g0, .2], [tDob, .24]]),
        dict(tipo="marcador_roto", items=[dict(u=SS[0], v=SS[1], n=5, t=g0 - 2)], dy=1.0, alto=1.1, glitch=0, t1=tPri),
        dict(tipo="losa", poligono=_elipse(MU[0], MU[1], .03, .022, 20, 22), tinteK=.03, grosor=1.0, elev=[[g0 + .3, 0], [g0 + 1.1, .9], [g1 - .3, .9], [g1, .5]],
             sale=[[g0 + .3, 0], [g0 + .6, 1]], op=[[g0 + .3, 0], [g0 + .4, 1]], brillo="#9fd3ff", brilloAncho=2.2, canto="#2b2116", centro=MU),
        dict(tipo="modelo", gltf=MT + "muro_palabras.glb", u=MU[0], v=MU[1], alto=1.7, entra="sube", t0=tVig - .2, t1=g1 + 1, giro=20, opaco=True),   # 19-dic: sin tinte azul (se leía como lápida gris)
        dict(tipo="letrero", texto="VIGILIA DE SAERING", sub="Solstheim", estilo="pergamino", entrada="clavo", u=MU[0] - .02, v=MU[1] + .035,
             dy=.5, t0=tVig - .1, t1=tSom - .1, px=50),
        dict(tipo="modelo", gltf=MT + "dragon_aleteo.glb", u=DR0[0], v=DR0[1], alto=1.6, frente=180,
             camina=[[tPri - .6, DR0[0] - .05, DR0[1] + .01], [tSom, DR0[0], DR0[1]], [tMon, DR0[0] + .004, DR0[1] - .001]] + vuelta + [[tPel - .15, MU[0] - .034, MU[1] + .012]],   # revisor: acaba mirando al sur, al atronach
             dy=[[tPri - .6, 3.0], [tSom, 2.4], [tMon, 2.0], [tNoV, 1.8], [g1, 1.8]], vuela=[.05, 1.3], vel=1, t0=tPri - .6, t1=g1 + 1,
             mancha=.9, op=[[tPri - .6, 0], [tPri - .2, 1]]),
        dict(tipo="grito_onda", tamPal=2.0, alzaPal=.25, viaje=.35, relevo=True, de=[MU[0], MU[1], .8], a=[DR0[0], DR0[1], 2.4], dur=.85,
             palabras=[dict(t=tPri, texto="GOL"), dict(t=tTre - .05, texto="HAH"), dict(t=tTre + .45, texto="DOV")], t1=tDob + .4,
             estrella="«la primera palabra de Someter voluntad… con las tres, doblegas a un dragón» → el Thu'um sale del muro en anillos "
                      "de aire con GOL, HAH, DOV montados en la onda y envuelve al dragón → grito_onda (capa nueva) → principio 2"),
        dict(tipo="letrero", texto="Y TE MONTAS EN ÉL", estilo="oro", entrada="escribe", u=DR0[0] + .02, v=DR0[1] + .03, dy=1.0,
             t0=tMon - .1, t1=tNoV - .1, px=46),
        dict(tipo="modelo", gltf=MT + "atronach_llama.glb", u=EN[0], v=EN[1], alto=3.0, entra="sube", t0=tVol - .2, t1=g1 + 1, giro=-110,
             dy=.4, vuela=[.1, 1.8], opaco=True, oculta="Plane01|FireStrip|VerTest", brillo="#ff7a1e", brilloK=.3),
        dict(tipo="mirada", de=[MU[0] - .035, MU[1] + .022], a=EN, dyDe=1.6, dyA=1.2, t0=tPel - .05, dur=.4, t1=g1 + 1, color="#ff7a1e", ancho=.08,
             chispa=["rgba(255,220,140,1)", "rgba(255,90,10,0)"], chispaTam=.35, nucleo="#fff0c0",
             particulas=dict(n=90, radio=.6, vel=1.1, tam=.7), anillos=2, semilla=23),
        dict(tipo="luz", u=EN[0], v=EN[1], dy=.6, color="#ff8a2a", intensidad=[[tPel - .05, 0], [tPel + .3, 24], [g1, 18]], dist=5, decae=1.6),
        dict(tipo="letrero", texto="SOMETER VOLUNTAD", estilo="runa", entrada="barrido", u=MU[0] + .008, v=MU[1] + .024, dy=.6,
             t0=tSom - .1, t1=tDob - .1, px=50),
        dict(tipo="letrero", texto="DOBLEGADO", estilo="oro", entrada="escribe", u=DR0[0] + .02, v=DR0[1] + .012, dy=1.6,
             t0=tDob + .5, t1=tMon - .2, px=50),
    ]
    cam = [dict(t=g0, u=MU[0] - .02, v=MU[1] + .05, dist=20, incl=52, giro=-26),
           dict(t=tPri, u=(MU[0] + DR0[0]) / 2 - .012, v=MU[1] + .025, dist=21, incl=48, giro=-12),
           dict(t=tDob, u=(MU[0] + DR0[0]) / 2 - .01, v=MU[1] + .022, sobre=2.0, dist=21, incl=46, giro=2),
           dict(t=tNoV + .4, u=MU[0] - .018, v=MU[1] + .018, sobre=3.4, dist=19, incl=50, giro=16),
           dict(t=g1, u=MU[0] - .02, v=MU[1] + .022, sobre=3.4, dist=19, incl=52, giro=30)]
    # 19-dic, tope de Tlacuache: el chorro no sale de la boca en 4 rondas (se ancla a la raíz del modelo) → clip real del final
    VENTANAS["at_p5a"] = [[round(tPel - .3, 3), round(g1, 3), "p5_2 (dragón sometido echando fuego a tu lado: clip real)"]]
    toma("at_p5a", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.22, ambientacion=True, sol=[-30, 28, -45],
         estrella="«la primera palabra de Someter voluntad… doblegas a un dragón» → GOL, HAH, DOV salen del muro de palabras real en anillos "
                  "de Thu'um y doblegan al dragón, que se queda volando a tu lado → grito_onda (capa nueva) → principio 2")


# ======================================================================= at_p5b · p5_4 (≈ 318,6-329,0 s) · piedra ritual
# «Y la piedra ritual, al este de Carrera Blanca, levanta a los muertos para que peleen por ti. Seis o siete aliados a la vez,
#  sin una sola ventaja de Conjuración.»
# La piedra ritual REAL sube al este de Carrera Blanca; «levanta a los muertos» → siete cráneos reales brotan del papel en corro,
# uno tras otro, fantasmas azules con llama espectral; «seis o siete aliados» → la cuenta; «sin una sola ventaja» → «0 VENTAJAS».
def at_p5b():
    k = "p5_4"
    g0, g1 = F(k) - .2, E(k) + .4
    tPie, tCar, tLev, tMue, tSei, tSie, tSin = W(k, "piedra"), W(k, "carrera"), W(k, "levanta"), W(k, "muertos"), W(k, "seis"), W(k, "siete"), W(k, "sin")
    PR, WR = U("piedra_ritual"), U("whiterun")
    cr = [[round(PR[0] + .019 * math.cos(a), 4), round(PR[1] + .025 * math.sin(a), 4), a] for a in [i * 2 * math.pi / 7 - 1.2 for i in range(7)]]
    capas = [PAPEL(gris=[[g0, .2], [tLev, .3]]),
        dict(tipo="losa", poligono=_elipse(PR[0], PR[1], .036, .032, 0, 26), tinteK=.03, grosor=1.0, elev=[[g0 + .2, 0], [g0 + 1.0, .9], [g1 - .3, .9], [g1, .5]],
             sale=[[g0 + .2, 0], [g0 + .5, 1]], op=[[g0 + .2, 0], [g0 + .3, 1]], brillo="#8fd3ff", brilloAncho=2.2, canto="#2b2116", centro=PR),
        dict(tipo="modelo", gltf=MT + "piedra_ritual.glb", u=PR[0], v=PR[1], alto=2.4, oculta="Beam|Glow|Spikes|swirls|Wisps", nivel=0,
             entra="sube", t0=tPie - .2, t1=g1 + 1, giro=10, opaco=True),
        dict(tipo="letrero", texto="PIEDRA RITUAL", sub="al este de Carrera Blanca", estilo="piedra", entrada="clavo", u=PR[0] - .015, v=PR[1] + .045,
             dy=.5, t0=tPie, t1=tSei - .2, px=50),
        *[dict(tipo="modelo", gltf=MT + "costillar.glb", u=q[0], v=q[1], ancho=1.9, dy=.3, entra="sube", t0=round(tLev + .22 * j, 3), t1=g1 + 1,
               giro=round(-math.degrees(q[2]) - 90, 1), opaco=True, brillo="#7fd8ff", brilloK=.3, vuela=[.08, 1.8], fase=j, mancha=.4) for j, q in enumerate(cr)],
        dict(tipo="luz", u=PR[0], v=PR[1], dy=1.0, color="#7fd8ff", intensidad=[[tLev - .1, 0], [tMue, 30], [g1, 24]], dist=6, decae=1.6),
        polvo(tLev, 1.6, poligono=_elipse(PR[0], PR[1], .03, .036, 0, 18), n=60, trozos=0, tam=.6, vel=.5, sube=1.6, color="#bfefff", semilla=91),
        dict(tipo="letrero", texto="6-7 ALIADOS", estilo="runa", entrada="barrido", u=PR[0] + .03, v=PR[1] + .04, dy=.5, t0=tSei - .1, t1=g1 + 1, px=54),
        dict(tipo="letrero", texto="0 VENTAJAS", sub="de conjuración", estilo="tinta", entrada="barrido", u=PR[0] - .028, v=PR[1] + .04, dy=.5,
             t0=tSin - .1, t1=g1 + 1, px=46),
    ]
    cam = [dict(t=g0, u=WR[0] + .02, v=WR[1] + .05, dist=30, incl=52, giro=-20),
           dict(t=tPie + .4, u=PR[0] - .006, v=PR[1] + .03, dist=20, incl=48, giro=-12),
           dict(t=tMue, u=PR[0], v=PR[1] + .016, dist=15, incl=45, giro=-4),
           dict(t=tSie, u=PR[0] + .004, v=PR[1] + .016, dist=16, incl=46, giro=4),
           dict(t=g1, u=PR[0] + .004, v=PR[1] + .018, dist=18, incl=48, giro=10)]
    toma("at_p5b", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.2, ambientacion=True, sol=[-40, 28, 15],
         noche=[[g0, 0], [tLev, 0], [tMue + .4, .45], [g1, .45]],
         estrella="«levanta a los muertos para que peleen por ti. Seis o siete aliados» → siete cráneos reales brotan del papel en corro "
                  "alrededor de la piedra ritual, azules y espectrales → muertos que se alzan (modelos del juego) → principio 2")


for _f in (at_p5a, at_p5b):
    TOMAS[_f.__name__] = _f


def main():
    pedidas = sys.argv[1:] or list(TOMAS)
    for n in pedidas:
        TOMAS[n]()
    p = os.path.join(AQUI, "tomas", "_lista.json")
    viejo = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    viejo.update(LISTA)
    viejo = {k: v for k, v in viejo.items() if k in TOMAS}
    json.dump(dict(sorted(viejo.items(), key=lambda kv: kv[1][0])), open(p, "w", encoding="utf-8"), indent=1)
    lista = [{"id": k, "de": a, "a": b, "mp4": f"videos/tes_builds_trampa/atlas/render/{k}.mp4"}
             for k, (a, b) in sorted(viejo.items(), key=lambda kv: kv[1][0])]
    json.dump(lista, open(os.path.join(AQUI, "_lista.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    pv = os.path.join(AQUI, "tomas", "_ventanas.json")
    ven = json.load(open(pv, encoding="utf-8")) if os.path.exists(pv) else {}
    for n in pedidas:
        ven.pop(n, None)
    ven.update(VENTANAS)
    json.dump({k: v for k, v in ven.items() if k in TOMAS}, open(pv, "w", encoding="utf-8"), indent=1)
    print("tomas:", ", ".join(f"{k} {a:.1f}-{b:.1f}" for k, (a, b) in LISTA.items()))


if __name__ == "__main__":
    main()
