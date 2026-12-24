# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de tes_nivel_mal (24-dic-2026, Gavilán): «15 cosas que haces MAL al subir de NIVEL en Skyrim».
Infraestructura (W/F/E/U/toma/LOSA/polvo/DIO_CAPAS) de tes_builds_trampa; formas NUEVAS en capas_nivel.js. Tiempos globales anclados a la voz.
  PYTHONUTF8=1 python videos/tes_nivel_mal/atlas/tomas.py [toma …]"""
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
PEG = "/videos/tes_nivel_mal/pegatinas"
IMG = "/videos/tes_nivel_mal/atlas/img"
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
          "zoom", "marcha", "avance", "nivel", "focoK", "quema", "tuyo", "grosor", "alto", "glitch", "giro", "llena")       # grosor = lazo_mara (17-dic)


VENTANAS = {}      # toma → [[t0 global, t1 global, frase]]: clip real DENTRO de la toma (U13); efectos.py retoma con `desde`
ENTRADA_TOMA = {}      # aquí la entrada va escrita en cada letrero; `main` comprueba que ninguna pareja estilo+entrada se repita entre tomas


SIN = os.environ.get("SIN_MEJORAS") == "1"


def mejora(nombre, g0, g1, capas, camara, EX, L):
    """Mejoras del Ajolote (24-dic): capas PRO (atlas3d_capas.md §13) + acabado AAA con paleta sobria (estilo_atlas3d.md §14.1). Tiempos GLOBALES: `loc` los pasa."""
    EX["modulos"] = ["/nucleo/atlas3d/capas_pro.js"] + EX["modulos"]
    EX.update(calidad="aaa", tonemap=True, bloomUmbral=.77, bloomRadio=15, bloom=.2,
              ambientacion=dict(tinte=[1.0, 1.0, 1.0], sat=.93, contraste=1.03, solTinte=.05, ao=.4, sol=1.16, relleno=.66, tonemap=True, rim=dict(color="#b8d0f2", int=.5)))
    n = max([b for _, b in EX["noche"]]) if isinstance(EX.get("noche"), list) else 0
    pro = dict(tipo="pro", muestras=32 if nombre == "at_gancho" else 24, sombraNubes=.18, sol=[[0, list(EX["sol"])]],
               viento=dict(dir=[-.8, .3], fuerza=.05, vel=1.1),
               niebla=dict(densidad=.004, base=0, alto=1.3, dia=1.0, color="#c4bba8" if n < .3 else "#8c93a3", rayo="#ffe9c4", rayos=.25, max=90, grumos=.6, g=.55),
               lente=dict(obturador=.5, apertura=5, foco=1.0, sol=.015), bloom=dict(k=.24, umbral=.80, abre=.8), ao=.5, aoRadio=.4,
               color=dict(exposicion=1.17 + .10 * n, contraste=1.05, sat=.98, vineta=.24, grano=.008, sombras="#dfe9f7", luces="#fff3e0"))
    for k, v in PRO_TOMA.get(nombre, {}).items():
        pro[k] = {**pro[k], **v} if isinstance(pro.get(k), dict) else v
    capas.append(pro)
    for c in capas:
        if c.get("tipo") == "modelo" and c.get("mancha") is True: c["mancha"] = "auto"
    capas += [dict(c) for c in EXTRA_TOMA.get(nombre, lambda a, b: [])(g0, g1)]


PRO_TOMA, EXTRA_TOMA = {}, {}      # por toma: ajustes de `pro` y capas del acabado AAA que pide la frase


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
        for m in (c.get("moldes") or []) + (c.get("golpes") or [] if c.get("tipo") == "impacto_xp" else []):   # capas_nivel.js (24-dic)
            for k in ("t", "t0"):
                if isinstance(m.get(k), (int, float)): m[k] = L(m[k])
            if isinstance(m.get("llena"), list): m["llena"] = [[L(a), b] for a, b in m["llena"]]
        if isinstance(c.get("chorros"), list): c["chorros"] = [[L(a), L(b), i] for a, b, i in c["chorros"]]
        if isinstance(c.get("anims"), list): c["anims"] = [[L(q[0])] + list(q[1:]) for q in c["anims"]]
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
    EX.setdefault("modulos", ["/videos/tes_nivel_mal/atlas/capas_nivel.js"])
    EX.setdefault("ambientacion", True)
    if not SIN: mejora(nombre, g0, g1, capas, camara, EX, L)
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas],
              camara=_norte_arriba([loc(c) for c in camara]))
    if SIN:                                            # versión SIN mejoras, solo para comparar: no toca tomas/
        os.makedirs(os.path.join(AQUI, "pruebas"), exist_ok=True)
        return json.dump(EX, open(os.path.join(AQUI, "pruebas", nombre + "_sin.json"), "w", encoding="utf-8"), ensure_ascii=False)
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


def _disco(u, v, r, n=24):
    return [[round(u + r * math.cos(a) / 100, 5), round(v + r * math.sin(a) / 75.0, 5)] for a in [i * 2 * math.pi / n for i in range(n)]]


def DIO_CAPAS(nombre, tS, tL, tB, tF, arboles, roca="#6c675f", agua=None, ciudad=None, cielo=("#5d6b78", "#d8c9a6"),
              niebla="#c9b99a", densidad=.014):
    """el lugar BROTA con su relieve real (§R73: solo la zona, con acantilado) y vuelve al papel sin corte:
    tS→tL sube, tB→tF baja. arboles = [(modelos, n, alto, hueco)]. Devuelve (capas, ter, alto_juego)."""
    ter = DIORAMA(nombre)
    pol = json.load(open(os.path.join(AQUI, "diorama", nombre + "_pol.json"), encoding="utf-8"))
    C, K, EXG = ter["uv"], ter["escala"], ter["estiraY"]
    R = f"/videos/tes_nivel_mal/atlas/diorama/{nombre}"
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



def DISCO_LOSA(u, v, r, t0, t1, brillo="#e2b54a", alto=1.0, n=40):
    """losa redonda (solo el lugar brota, con su canto de acantilado) que sube en t0 y baja en t1 (§R73)."""
    return dict(tipo="losa", poligono=_disco(u, v, r, n), tinteK=.03, grosor=1.0, elev=[[t0, 0], [t0 + .8, alto], [t1 - .5, alto], [t1, 0]],
                sale=[[t0, 0], [t0 + .3, 1], [t1 - .1, 1], [t1, 0]], op=[[t0, 0], [t0 + .1, 1], [t1 - .1, 1], [t1, 0]], brillo=brillo, brilloAncho=2.2, canto="#2b2116", centro=[u, v])


def LT(texto, estilo, entrada, u, v, dy, t0, t1, px=50, **k):
    if estilo in ("piedra", "mision"): k.setdefault("legible", True); px = round(px * 1.12)      # §R72: placa opaca y letra blanca
    return dict(tipo="letrero", texto=texto, estilo=estilo, entrada=entrada, u=round(u, 4), v=round(v, 4), dy=dy, t0=round(t0, 3), t1=round(t1, 3), px=px, **k)


_ST = {}
def SIN_TEX(n):
    """mallas SIN textura del .glb (barreras, estelas, páginas y destellos del motor de Skyrim): saldrían como láminas blancas"""
    f = os.path.join(AQUI, "..", "..", "_kit_atlas3d", "modelos_tes", n + ".glb")
    if n not in _ST:
        _ST[n] = ""
        if n != "whiterun_rn_ciudad" and os.path.exists(f):
            b = open(f, "rb").read(); j = json.loads(b[20:20 + int.from_bytes(b[12:16], "little")]); ms = j.get("materials", [])
            sin = lambda q: "material" not in q or not ("baseColorTexture" in ms[q["material"]].get("pbrMetallicRoughness", {}) or "emissiveTexture" in ms[q["material"]])
            L = [x["name"] for x in j["nodes"] if "mesh" in x and all(sin(q) for q in j["meshes"][x["mesh"]]["primitives"])]
            _ST[n] = "|".join("^" + re.escape(re.sub(r"[\[\]./:]", "", x.replace(" ", "_"))) for x in L)
    return _ST[n]


def M3(nombre, u, v, t0, t1, **k):
    k.setdefault("mancha", False); k.setdefault("opaco", True); k.setdefault("entra", "sube"); k.setdefault("realceTex", .34)
    fuera = "|".join(x for x in (k.get("oculta"), {"fogata_gigante_off": "L1_Land", "colegio_pj_ciudad": "mgeyebarrier"}.get(nombre), SIN_TEX(nombre)) if x)
    if fuera: k["oculta"] = fuera
    return dict(tipo="modelo", gltf=MT + nombre + ".glb", u=round(u, 4), v=round(v, 4), t0=round(t0, 3), t1=round(t1, 3), **k)


def XP(*golpes, **k):
    return dict(tipo="impacto_xp", golpes=list(golpes), **k)


def MONTE(u, v, r, t0, huecos=(), n=26, mods=None, alto=.62, semilla=5, r0=.74, rocas=4):
    """matorral o árboles del juego en la orilla de la losa, más piedras pequeñas (nunca en el centro, donde pasa la acción)"""
    c = dict(tipo="arboles", poligono=_disco(u, v, r * .93), huecos=[_disco(u, v, r * r0)] + [_disco(*h) for h in huecos], crecer=[t0, t0 + .9])
    return [dict(c, n=n, modelos=mods or [MATORRAL[1], MATORRAL[3], MATORRAL[1]], alto=alto, semilla=semilla), dict(c, n=rocas, modelos=ROCAS, alto=.32, semilla=semilla + 40)]


def UT(X, t0, t1, *cosas):
    """utilería de Skyrim apoyada en la losa: (modelo, x, z, ancho, giro[, extras]) con x, z en unidades desde X; entra escalonada"""
    return [M3(c[0], X[0] + c[1] / 100, X[1] + c[2] / 75, t0 + .09 * i, t1, ancho=c[3], giro=c[4], posa="utilería apoyada", mancha=c[3] * .7, **(c[5] if len(c) > 5 else {})) for i, c in enumerate(cosas)]


CAMPO = "el campamento de gigantes que la voz vuelve a nombrar"
CAMPOS = ["viento_lugubre", "arbol_somnoliento", "secunda", "talking", "stonehill", "blizzard", "tumble", "guldun", "craneo_mamut", "bloodlet", "steamcrag", "redroad"]
ORO, AZUL, GRIS = "#ffd46a", "#8fc8ff", "#8a857c"


# ======================================================================= at_gancho · intro_3-4
# «Vamos a cruzar el mapa entero: de los campamentos de gigantes al Colegio de Hibernalia, y de ahí hasta Solstheim. / Y quédate
#  hasta el número uno, porque es probable que tu mago lleve cien horas entrenando para nada.»
# ★ la RUTA es la BARRA DE SUBIDA DE NIVEL: marco de hierro tendido sobre el mapa; se llena de luz mientras cruza Skyrim y el
# nivel sube en su cabeza. Fogatas de gigantes reales y el gigante que golpea → el Colegio real → Solstheim con su relieve real
# (LAND de Dragonborn.esm) sale del mar. «para nada» → la barra se VACÍA de vuelta y el nivel cae.
# Cámara: persigue la cabeza de la barra a media altura, de suroeste a noreste.
def at_gancho():
    k3, k4 = "intro_3", "intro_4"
    g0, g1 = F(k3) - .2, E(k4) + .35
    tCru, tCam, tGig, tCol, tHib, tAhi, tSol = (W(k3, p) for p in ("cruzar", "campamentos", "gigantes", "colegio", "hibernalia", "ahi", "solstheim"))
    tUno, tMag, tCie, tEnt, tNad = W(k4, "uno"), W(k4, "mago"), W(k4, "cien"), W(k4, "entrenando"), W(k4, "nada")
    VEN = [round(E(k3) + .55, 3), round(F(k4) + 1.5, 3)]
    A_, B_, C_, Z_ = U("arbol_somnoliento"), U("viento_lugubre"), U("colegio"), [.862, .158]
    ruta = [[A_[0] - .012, A_[1] + .012], [.455, .53], [B_[0] + .01, B_[1] + .012], [.575, .40], [.655, .285], [C_[0] - .03, C_[1] + .062], [C_[0] + .035, C_[1] + .058], [.80, .19], Z_]
    dio, ter, _ = DIO_CAPAS("solstheim", tSol - .75, tSol + .55, g1 + 1, g1 + 2, [], roca="#4c4a48", cielo=("#54687c", "#cfd2cf"), niebla="#b9c0c4", densidad=.004)
    capas = [PAPEL(gris=.12), *dio,
        *UT(A_, g0 - 1, tCol - .3, ("costillar", -2.7, 1.2, 1.3, 40, dict(entra=None))),
        dict(tipo="barra_ruta", pts=ruta, ancho=.62, alto=2.5, t0=g0 + .15, t1=g1 + 1,
             avance=[[g0 + .5, 0], [tGig, .16], [tCol - .2, .52], [tHib, .70], [tSol + .3, 1], [tNad - .25, 1], [tNad + .35, .73]],
             nivel=[[g0 + .5, 1], [tGig, 12], [tHib, 50], [tSol + .3, 81], [tNad - .25, 81], [tNad + .35, 15]],
             estrella="«cruzar el mapa entero: de los gigantes al Colegio y hasta Solstheim» → la ruta ES la barra de subida de nivel de Skyrim: "
                      "se llena de luz al cruzar el mapa y el nivel sube en su cabeza; con «para nada» se vacía → barra_ruta (capa nueva) → principio 2"),
        dict(tipo="fuego", puntos=[[*U(c), 1.1, .5] for c in CAMPOS], luz=0, humo=2, op=[[tCam - .1, 0], [tCam + .5, 1]], semilla=5),
        *[M3("fogata_gigante_off", *U(c), tCru + .1 * i, tCol - .3, ancho=1.5, vuelve=CAMPO) for i, c in enumerate(CAMPOS[:3])],
        M3("mamut", A_[0] - .036, A_[1] + .012, g0 - 1, tGig + 1.0, alto=2.1, giro=-60, posa="adorno del campamento", entra=None, mancha=1.6),
        M3("gigante", A_[0] - .014, A_[1] - .012, g0 - 1, tGig + .9, alto=2.9, giro=-40, entra=None, mancha=1.4, anims=[[g0 - .6, "mazo", 1, True]]),
        DISCO_LOSA(C_[0] - .004, C_[1] + .006, 3.6, tCol - .3, g1 + 2, brillo="#9fd0ff", alto=.6),
        polvo(tCol - .2, .9, poligono=_disco(C_[0], C_[1], 2.7), n=40, trozos=10, tam=1.1, vel=1.1, sube=1.0, semilla=29, color="#e6eef4"),
        dict(M3("colegio_pj_ciudad", C_[0], C_[1], tCol - .25, g1 + 1), escala=.00042, estiraY=1.15, nivel=0, opaco=False, vuelve="el Colegio de Hibernalia, que la voz nombra otra vez"),
        LT("CAMPAMENTOS DE GIGANTES", "cartel", "clavo", A_[0] + .03, A_[1] + .045, .9, tCam - .05, tCol - .2, 48),
        LT("COLEGIO DE HIBERNALIA", "piedra", "sube", C_[0] - .02, C_[1] - .03, 3.0, tCol, tSol - 1.0, 46),
        LT("SOLSTHEIM", "pergamino", "desenrolla", .905, .262, .9, tSol, VEN[0], 56),
        polvo(tSol - .6, 1.4, poligono=_disco(.905, .15, 5.5), n=70, trozos=0, tam=1.6, vel=1.3, sube=1.0, semilla=77, color="#dfeaf0"),
        M3("estatua_mago", .812, .268, tMag - .55, g1 + 1, alto=6.6, realceTex=1.0, giro=[[tMag - .6, -20], [g1, 12]], mancha=3.2, realce=True),
        LT("100 HORAS", "oro", "rebote", .868, .292, .7, tCie - .1, tNad - .1, 66),
        LT("¿PARA NADA?", "tinta", "clavo", .872, .292, .7, tNad, g1 + 1, 66)]
    cam = [dict(t=g0, u=A_[0] + .01, v=A_[1] - .012, sobre=.7, dist=15, incl=40, giro=-26),
           dict(t=tCam, u=A_[0] + .012, v=A_[1] - .008, sobre=.7, dist=17, incl=44, giro=-20),
           dict(t=tGig + .1, u=B_[0] - .02, v=B_[1] + .02, dist=26, incl=50, giro=-10),
           dict(t=tCol - .1, u=.66, v=.27, dist=29, incl=48, giro=0),
           dict(t=tHib + .2, u=C_[0] + .005, v=C_[1] + .005, sobre=.8, dist=20, incl=46, giro=8),
           dict(t=tSol + .3, u=.875, v=.168, sobre=1, dist=30, incl=44, giro=17),
           dict(t=VEN[0], u=.885, v=.165, sobre=1, dist=31, incl=43, giro=19),
           dict(t=VEN[1], u=.855, v=.205, sobre=1.1, dist=29, incl=45, giro=8),
           dict(t=tCie, u=.840, v=.215, sobre=1.8, dist=27, incl=38, giro=3),
           dict(t=tNad - .3, u=.832, v=.222, sobre=2.0, dist=26, incl=36, giro=-2),
           dict(t=g1, u=.822, v=.226, sobre=2.0, dist=28, incl=37, giro=-6)]
    VENTANAS["at_gancho"] = [VEN + [k4]]
    toma("at_gancho", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .9, 3], [g1, 3]], focoRango=.24, fondo="#1f2a30", sol=[-52, 38, 20],
         estrella="«Vamos a cruzar el mapa entero» → la ruta es la barra de subida de nivel, se llena de gigantes al Colegio y a Solstheim (relieve real) → barra_ruta (capa nueva) → principio 2")


# ======================================================================= at_p14 · p14_2
# «Los que saben hacen algo peor: se meten de un salto en la fragua de Carrera Blanca. La fragua quema, ellos se curan, y la habilidad sube.»
# La fragua real de Skyrim gigante sobre Carrera Blanca; una armadura salta dentro («de un salto»); arde; ★ el torbellino dorado de
# curación la envuelve mientras las llamas la muerden; chispas de experiencia que suben.
def at_p14():
    k = "p14_2"; g0, g1 = F(k) - .15, E(k) + .35
    tPeo, tSal, tFra, tCar, tQue, tCur, tHab, tSub = W(k, "peor"), W(k, "salto"), W(k, "fragua"), W(k, "carrera"), W(k, "quema"), W(k, "curan"), W(k, "habilidad"), W(k, "sube")
    X = [.560, .535]; Q = [X[0] - .005, X[1] + .002]
    arco = [[tSal - .35, 1.2], [tSal - .05, 3.6], [tFra - .05, 3.4], [tFra + .2, 1.02], [g1, 1.02]]
    capas = [PAPEL(gris=.2), DISCO_LOSA(X[0], X[1], 4.6, g0 + .05, g1 + 2, brillo="#ffb060", alto=.6),
        *UT(X, g0 + .4, g1 + 1, ("afiladora", 3.5, 1.0, 1.7, -40), ("barril", 3.3, -2.0, .8, 0), ("barril", 2.6, -2.7, .8, 60, dict(vuelve="barriles de la herrería")), ("tronco", -3.2, -1.9, 1.6, 30)),
        polvo(g0 + .1, .9, poligono=_disco(X[0], X[1], 4.6), n=40, trozos=12, tam=1.2, vel=1.1, sube=1.0, semilla=9),
        M3("fragua", X[0], X[1], g0 + .1, g1 + 1, oculta="Trigger|Flames|Glow|Shading|Warp", ancho=5.6, giro=20, realce=True),
        M3("yunque", X[0] - .034, X[1] + .026, g0 + .5, g1 + 1, ancho=1.3, giro=35),
        dict(tipo="fuego", puntos=[[Q[0], Q[1], 1.5, 1.1], [Q[0] - .004, Q[1] + .015, 1.0, 1.5], [Q[0] + .010, Q[1] + .013, .9, 1.6], [Q[0] + .008, Q[1] - .006, 1.1, 1.3], [Q[0] - .008, Q[1] + .006, 1.1, 1.3]], luz=1, luzDist=3, humo=3, chispas=40, semilla=3,
             op=[[g0 + .4, 0], [g0 + .9, .35], [tQue - .2, .4], [tQue + .1, 1], [g1, .8]]),
        LT("FRAGUA DE CARRERA BLANCA", "cartel", "rebote", X[0], X[1] + .050, .5, tCar - .25, tQue - .2, 52),
        M3("armadura_elfica", Q[0], Q[1], tSal - .35, g1 + 1, alto=3.5, realceTex=1.7, giro=-160, dy=arco, entra="escala", camina=[[tSal - .35, X[0] - .055, X[1] + .035], [tFra + .2, *Q], [g1, Q[0] + .00050, Q[1] - .00033]], frente=85, posa="salta a la fragua"),
        XP(dict(u=Q[0], v=Q[1], dy=2.2, t=tFra + .15, tam=1.3, color="#ff8a3a", cae=True), dict(u=Q[0], v=Q[1], dy=2.4, t=tSub - .1, tam=1.5, n=130, alto=5)),
        dict(tipo="remolino_cura", u=Q[0], v=Q[1], dy=1.2, r=2.0, alto=4.8, t0=tCur - .15, t1=g1 + 1,
             estrella="«la fragua quema, ellos se curan» → el hechizo de curación de Skyrim: torbellino de motas doradas y aros de luz que suben alrededor de la armadura en llamas → remolino_cura (capa nueva) → principio 2"),
        LT("LA FRAGUA QUEMA", "tinta", "barrido", X[0] - .004, X[1] + .050, .5, tQue - .1, tHab - .1, 50),
        LT("RESTAURACIÓN SUBE", "oro", "sube", X[0], X[1] + .050, .5, tHab, g1 + 1, 58)]
    cam = [dict(t=g0, u=X[0] - .01, v=X[1] + .01, dist=30, incl=54, giro=20), dict(t=tPeo, u=X[0] - .006, v=X[1] + .008, sobre=1.0, dist=20, incl=48, giro=16),
           dict(t=tFra, u=X[0] - .002, v=X[1] + .008, sobre=1.7, dist=16, incl=42, giro=5), dict(t=tQue, u=X[0], v=X[1] + .008, sobre=1.8, dist=15.5, incl=40, giro=-4),
           dict(t=tHab, u=X[0], v=X[1] + .006, sobre=2.3, dist=17, incl=38, giro=-16), dict(t=g1, u=X[0], v=X[1] + .004, sobre=2.5, dist=21, incl=40, giro=-22)]
    toma("at_p14", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.2, sol=[-34, 30, 26], noche=[[g0, 0], [tFra, .1], [tQue + .3, .4], [g1, .3]],
         estrella="«se meten de un salto en la fragua… quema, ellos se curan, y la habilidad sube» → la fragua real, la armadura salta dentro y la torbellino de curación la envuelve → remolino_cura → principio 2")


# ======================================================================= at_p13a · p13_1
# «En el Colegio de Hibernalia te venden los hechizos de Conjuración, pero nadie te explica esto: si invocas y no aparece ningún
#  enemigo, no ganas nada.»   ★ portal violeta sobre la nieve: sale el atronach de llama REAL, mira a los lados, no hay nadie, y el portal se lo traga: +0.
def at_p13a():
    k = "p13_1"; g0, g1 = F(k) - .15, E(k) + .4
    tHib, tVen, tCon, tNad, tEst, tInv, tApa, tEne, tNo, tN2 = W(k, "hibernalia"), W(k, "venden"), W(k, "conjuracion"), W(k, "nadie"), W(k, "esto"), W(k, "invocas"), W(k, "aparece"), W(k, "enemigo"), W(k, "no", 1), W(k, "nada")
    C_ = U("colegio"); T = [C_[0] + .040, C_[1] + .012]; Q = [.722, .262]
    capas = [PAPEL(gris=.18), DISCO_LOSA(C_[0] - .004, C_[1] + .006, 3.9, g0 + .05, g1 + 2, brillo="#a9d6ff", alto=.7),
        polvo(g0 + .1, .9, poligono=_disco(C_[0], C_[1], 3.0), n=44, trozos=12, tam=1.1, vel=1.1, sube=1.0, semilla=31, color="#eaf2f8"),
        dict(M3("colegio_pj_ciudad", C_[0], C_[1], g0 + .1, g1 + 1), escala=.00050, estiraY=1.15, nivel=0, opaco=False, vuelve="el Colegio de Hibernalia, que la voz nombra otra vez"),
        LT("COLEGIO DE HIBERNALIA", "runa", "runas", C_[0], C_[1] + .058, .6, tHib - .5, tCon + .2, 50),
        M3("tomo_conjuracion", C_[0] + .004, C_[1] + .027, tVen - .2, tInv, ancho=1.9, dy=.03, giro=[[tVen - .2, -40], [tInv, -5]], mancha=1.6, realceTex=.6),
        LT("CONJURACIÓN", "placa", "escribe", T[0] - .01, T[1] + .05, .6, tCon - .1, tInv - .1, 50),
        dict(tipo="luz", u=Q[0], v=Q[1], dy=2, color="#a45cff", intensidad=[[tNad, 0], [tEst, 25], [tInv, 40], [tN2, 10]], dist=9, decae=1.5),
        dict(tipo="portal_inv", u=Q[0], v=Q[1], dy=2.0, r=1.7, t0=tEst - .25, t1=tN2 - .05,
             estrella="«si invocas y no aparece ningún enemigo, no ganas nada» → se abre un portal de Conjuración sobre la nieve, sale el atronach real, no hay nadie y el portal se lo traga → portal_inv (capa nueva) → principio 2"),
        M3("atronach_llama", Q[0] + .001, Q[1] + .006, tInv - .1, tN2 + .1, alto=3.3, oculta="FireStrip|VerTest|FireHead", realceTex=.8, opaco=False, entra="crece", durEntra=.7,
           dy=[[tInv, .5], [tEne, .35], [tNo, .35], [tN2 + .1, 1.6]], giro=[[tInv, 180], [tApa, 180], [tApa + .5, 130], [tEne, 225], [tNo, 180]], zoom=[[tNo, 1], [tN2 + .1, .02]], vuela=[.1, 2.6], posa="flota y gira buscando enemigo"),
        dict(tipo="fuego", puntos=[[Q[0] + .001, Q[1] + .008, .9, .3]], luz=.6, humo=0, op=[[tInv + .2, 0], [tInv + .6, .8], [tNo, .7], [tN2 - .1, 0]], semilla=12),
        LT("¿ENEMIGO?", "tinta", "zoom", Q[0] - .062, Q[1] + .012, .6, tApa + .1, tNo, 54), LT("¿ENEMIGO?", "tinta", "zoom", Q[0] + .062, Q[1] + .012, .6, tEne - .15, tNo + .1, 54),
        LT("+0 CONJURACIÓN", "piedra", "clavo", Q[0], Q[1] + .012, 1.2, tN2, g1 + 1, 66),
        XP(dict(u=Q[0], v=Q[1], dy=1.6, t=tN2 + .32, tam=1.2, color="#8d84a0", onda="#b9a6e0", cae=True))]
    cam = [dict(t=g0, u=C_[0] + .004, v=C_[1] + .03, dist=27, incl=50, giro=26), dict(t=tHib, u=C_[0] + .004, v=C_[1] + .014, sobre=1.0, dist=18, incl=42, giro=20),
           dict(t=tCon, u=C_[0] + .016, v=C_[1] + .022, sobre=1.0, dist=18, incl=43, giro=12), dict(t=tEst, u=Q[0] + .006, v=Q[1] - .022, sobre=2.2, dist=21, incl=42, giro=3),
           dict(t=tInv + .6, u=Q[0], v=Q[1] - .022, sobre=2.5, dist=20.5, incl=39, giro=-5), dict(t=tEne, u=Q[0], v=Q[1] - .018, sobre=2.4, dist=20.5, incl=39, giro=-9),
           dict(t=g1, u=Q[0], v=Q[1] - .018, sobre=2.4, dist=20, incl=41, giro=-13)]
    toma("at_p13a", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.2, sol=[30, 32, 30], noche=[[g0, 0], [tNad, .1], [tInv, .45], [g1, .4]],
         estrella="«si invocas y no aparece ningún enemigo, no ganas nada» → portal de Conjuración, atronach real que busca enemigo y no hay → portal_inv (capa nueva) → principio 2")


# ======================================================================= at_p13b · p13_3
# «Y el arma importa. Por un error del juego, la espada vinculada enseña más de cuatro veces lo que enseña el arco vinculado.»
# El cangrejo del barro REAL a la orilla del lago Ilinalta; la espada vinculada baja y corta cuatro veces: cada tajo deja una gema de
# alma encendida; el arco vinculado, un tiro: UNA gema.
def at_p13b():
    k = "p13_3"; g0, g1 = F(k) - .15, E(k) + .4
    tArm, tErr, tEsp, tMas, tCua, tVec, tArc = W(k, "arma"), W(k, "error"), W(k, "espada"), W(k, "mas"), W(k, "cuatro"), W(k, "veces"), W(k, "arco")
    K_ = [.482, .693]; S_ = [K_[0] - .036, K_[1] + .004]; R_ = [K_[0] + .048, K_[1] + .004]
    tj = [round(tEsp + .45 + (tVec + .35 - tEsp - .45) * i / 3, 3) for i in range(4)]
    td = round(tArc + .95, 3); v = 1.25; tajos = [[tErr - 1, "tajo", .001, False]] + [[round(t - .56 / v, 3), "tajo", v, False] for t in tj]      # el tajo cae en .56 del clip (pose_armadura.py)
    gem = lambda u, v, t, i: M3("gema_grande", u, v, t, g1 + 1, alto=1.35, entra="crece", durEntra=.5, opaco=False, brillo="#b98cff", brilloK=.55, giro=[[t, 40 * i], [g1, 40 * i + 120]], mancha=.8, vuelve="cuenta: una gema por tajo")
    capas = [PAPEL(gris=.15), DISCO_LOSA(K_[0] + .004, K_[1], 7.6, g0 + .05, g1 + 2, brillo="#b9a2ff", alto=.55),
        *MONTE(K_[0] + .004, K_[1], 7.6, g0 + .3, huecos=[(K_[0], K_[1] + .06, 5)], n=26, semilla=9, rocas=6),
        polvo(g0 + .1, .9, poligono=_disco(K_[0], K_[1], 7.4), n=60, trozos=14, tam=1.2, vel=1.2, sube=1.0, semilla=51),
        M3("cangrejo", K_[0], K_[1], g0 + .35, g1 + 1, alto=1.9, realceTex=.6, giro=[[g0, 10], [tErr, -20], [tEsp, -35], [tArc, 25], [g1, 35]], entra="cae", mancha=2.4, posa="gira a encarar cada arma"),
        LT("CANGREJO DEL BARRO", "cartel", "sube", K_[0], K_[1] + .046, .5, tArm - .3, tEsp - .1, 48),
        LT("POR UN ERROR DEL JUEGO", "tinta", "escribe", K_[0] + .034, K_[1] - .066, 1.0, tErr - .4, tEsp + .5, 48),
        M3("guerrero_espada", S_[0] + .008, S_[1] - .004, tErr - .3, g1 + 1, alto=4.8, giro=-78, anims=tajos, mancha=2.0, realceTex=1.0),
        XP(*[dict(u=K_[0] - .012, v=K_[1] + .002, dy=1.4, t=t, tam=1.0, color="#c79bff", onda="#d9c0ff", n=60) for t in tj], dict(u=K_[0] + .012, v=K_[1] + .002, dy=1.2, t=td, tam=.6, color="#c79bff", onda="#d9c0ff", n=20)),
        *[gem(S_[0] - .018 + .0175 * i, K_[1] + .030, t + .12, i) for i, t in enumerate(tj)],
        LT("ESPADA VINCULADA ×4", "runa", "escribe", S_[0] - .004, K_[1] + .062, .4, tCua - .15, g1 + 1, 50),
        M3("guerrero_arco", R_[0], R_[1] - .004, tArc - .45, g1 + 1, alto=4.8, giro=78, anims=[[tArc - 1.4, "arco", .001, False], [tArc - .2, "arco", 1, False]], mancha=2.0, realceTex=1.0, vuelve="el mismo aventurero, ahora con el arco"),
        M3("flecha_hueso", R_[0] - .014, R_[1] - .004, td - .26, td, ancho=2.6, entra=None, oculta="Arrow1|Quiver", brillo="#b98cff", brilloK=.9, dy=[[td - .26, 3.1], [td, 1.2]], camina=[[td - .26, R_[0] - .014, R_[1] - .004], [td, K_[0] + .010, K_[1] + .001]], frente=180),
        gem(R_[0], K_[1] + .030, td + .12, 2), LT("ARCO ×1", "piedra", "rebote", R_[0], K_[1] + .062, .4, td, g1 + 1, 50)]
    cam = [dict(t=g0, u=K_[0], v=K_[1] + .01, dist=30, incl=56, giro=18), dict(t=tArm, u=K_[0], v=K_[1] + .008, sobre=.6, dist=17, incl=46, giro=14),
           dict(t=tEsp, u=K_[0] - .014, v=K_[1] + .010, sobre=1.1, dist=18, incl=42, giro=6), dict(t=tVec, u=K_[0] - .016, v=K_[1] + .012, sobre=1.0, dist=17, incl=43, giro=-3),
           dict(t=td, u=K_[0] + .006, v=K_[1] + .012, sobre=1.0, dist=20, incl=45, giro=-9), dict(t=g1, u=K_[0] + .003, v=K_[1] + .014, sobre=1.0, dist=22, incl=46, giro=-13)]
    toma("at_p13b", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.22, sol=[-28, 34, 30], noche=[[g0, 0], [tErr, .2], [g1, .3]],
         estrella="«la espada vinculada enseña más de cuatro veces lo que enseña el arco» → sobre un cangrejo real, cada tajo de la espada ligada enciende una gema de alma (4) y el arco solo una → impacto_xp (capa nueva) → principio 2")


# ======================================================================= at_p12 · p12_2-3
# «Cada cerradura del juego te enseña una sola vez. Si se vuelve a cerrar y la abres de nuevo, ya no te da nada. / Vuelves a quince, y el
#  mundo se va quedando sin cerraduras nuevas. Al final, solo aprendes rompiendo ganzúas, o pagando.»
# La cerradura REAL del minijuego, gigante: gira, da su chispa; se cierra; gira otra vez: polvo gris. Se abre el mapa: 13 cerraduras
# regadas por Skyrim se van APAGANDO; caen ganzúas que se parten y una bolsa de monedas.
def at_p12():
    k2, k3 = "p12_2", "p12_3"; g0, g1 = F(k2) - .15, E(k3) + .35
    tEns, tVez, tSiV, tCer, tAbr, tNue, tNad = W(k2, "ensena"), W(k2, "vez"), W(k2, "si"), W(k2, "cerrar"), W(k2, "abres"), W(k2, "nuevo"), W(k2, "nada")
    tQui, tMun, tSin, tFin, tRom, tGan, tPag = W(k3, "quince"), W(k3, "mundo"), W(k3, "sin"), W(k3, "final"), W(k3, "rompiendo"), W(k3, "ganzuas"), W(k3, "pagando")
    VEN = [round(E(k2) + .1, 3), round(F(k3) + 1.35, 3)]
    X = [.838, .765]
    gir = [[g0, 0], [tEns - .2, 0], [tEns + .4, 90], [tCer - .3, 90], [tCer + .15, 0], [tAbr, 0], [tNue + .1, 90]]
    REG = [("windhelm", 0), ("ivarstead", 1), ("solitude", 2), ("whiterun", 3), ("dawnstar", 4), ("karthwasten", 5), ("morthal", 6), ("rorikstead", 7), ("valtheim", 8), ("riverwood", 9)]
    ap = lambda i: round(tMun + .15 + (tFin - .2 - tMun) * i / 9, 3)
    capas = [PAPEL(gris=[[g0, .15], [tMun, .2], [tFin, .42]]), DISCO_LOSA(X[0], X[1], 5.0, g0 + .05, VEN[1] - .2, brillo="#ffcf7a", alto=.6),
        *UT(X, g0 + .35, VEN[1] - .1, ("cofre", 3.2, 1.0, 1.9, -30), ("cofre_nordico", -3.4, 1.2, 1.5, 25), ("vela_cuerno", -3.5, -.9, .7, 0)),
        polvo(g0 + .1, .9, poligono=_disco(X[0], X[1], 5.0), n=50, trozos=14, tam=1.2, vel=1.1, sube=1.0, semilla=61),
        M3("cerradura", X[0], X[1], g0 + .1, VEN[1] - .1, vuelve="la cerradura de la que habla todo el punto", alto=5.2, tumba=0, giro=0, dy=.3, realce=True),
        M3("ganzua_ojo", X[0], X[1] + .0065, g0 + .5, VEN[1] - .1, ancho=3.8, dy=1.6, giro=[[a, b * .62 - 28] for a, b in gir], realceTex=1.0, brillo="#d8c08a", brilloK=.35),
        XP(dict(u=X[0], v=X[1] + .02, dy=3.0, t=tEns + .35, tam=1.5, n=140, alto=4.5), dict(u=X[0], v=X[1] + .02, dy=2.6, t=tNue + .1, tam=1.2, color="#77716a", onda="#9a948a", cae=True),
           *[dict(u=U(n)[0], v=U(n)[1], dy=1.4, t=ap(i), tam=.8, color="#8f8a80", onda="#b8b0a0", cae=True, n=30) for n, i in REG], dict(u=.545, v=.60, dy=1.0, t=tGan - .05, tam=1.2, color="#d8dde2", cae=True)),
        LT("ENSEÑA UNA SOLA VEZ", "oro", "zoom", X[0], X[1] + .062, .5, tEns + .3, tCer - .2, 54), LT("YA NO DA NADA", "piedra", "gira", X[0], X[1] + .062, .5, tNue + .15, VEN[0] + .2, 56),
        *[M3("cerradura", *U(n), VEN[1] - .3 + .02 * i, ap(i) + .5, alto=3.0, entra="sube", realceTex=.9, op=[[ap(i), 1], [ap(i) + .45, 0]]) for n, i in REG],
        LT("ABRIR CERRADURAS: 15", "placa", "rebote", .52, .64, 1.0, tQui - .2, tSin, 60),
        LT("SIN CERRADURAS NUEVAS", "pergamino", "gira", .52, .64, 1.0, tSin + .1, tRom - .15, 58),
        *[M3("ganzua", .500 + .036 * i, .592 + .014 * (i % 2), tRom - .2 + .16 * i, tGan + .1 * i, ancho=4.2, entra="cae", dy=.06, giro=40 - 25 * i, realceTex=1.0) for i in range(3)],
        *[M3("ganzua_rota", .500 + .036 * i, .592 + .014 * (i % 2), tGan + .1 * i, g1 + 1, ancho=5.0, entra=None, dy=.04, giro=40 - 25 * i, realceTex=1.0, vuelve="la ganzúa que se acaba de partir") for i in range(3)],
        M3("bolsa_monedas", .66, .60, tPag - .3, g1 + 1, alto=2.8, entra="cae", mancha=2.6), LT("O PAGAS", "cinta", "rebote", .66, .660, .5, tPag - .1, g1 + 1, 56), LT("O ROMPES GANZÚAS", "cinta", "desenrolla", .535, .660, .5, tRom, g1 + 1, 50)]
    cam = [dict(t=g0, u=X[0], v=X[1] + .01, dist=26, incl=50, giro=-22), dict(t=tEns, u=X[0], v=X[1] + .012, sobre=2.0, dist=17, incl=38, giro=-12), dict(t=tCer, u=X[0], v=X[1] + .012, sobre=2.1, dist=16, incl=36, giro=0),
           dict(t=VEN[0], u=X[0], v=X[1] + .012, sobre=2.0, dist=17, incl=38, giro=10), dict(t=VEN[1], u=.55, v=.48, dist=74, incl=55, giro=6), dict(t=tSin, u=.52, v=.50, dist=64, incl=54, giro=-2),
           dict(t=tFin, u=.55, v=.56, dist=40, incl=52, giro=-6), dict(t=tGan, u=.575, v=.605, sobre=.8, dist=24, incl=48, giro=-10), dict(t=g1, u=.592, v=.612, sobre=1.0, dist=24, incl=46, giro=-14)]
    VENTANAS["at_p12"] = [VEN + [k3]]
    toma("at_p12", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [VEN[1], 2.5], [g1, 3]], focoRango=.24, sol=[-46, 34, 24],
         estrella="«cada cerradura te enseña una sola vez… el mundo se va quedando sin cerraduras nuevas» → la cerradura real del minijuego gira y da su chispa una vez; diez cerraduras regadas por Skyrim se apagan una a una → impacto_xp + modelos reales → principio 2")


# ======================================================================= at_p11 · p11_3-4
# «Por eso los campamentos de gigantes son una escuela: la experiencia depende de lo fuerte que pega el enemigo, no de lo que te llega a
#  doler. / Pero no levantes el escudo. Lo que bloqueas sube Bloquear, y tu armadura se queda sin clase.»
# ★ el gigante REAL (animado por código) le pega de mazazos a una armadura de acero: cada golpe = ola de experiencia dorada. Sale el
# escudo: el golpe se vuelve azul y sube Bloquear; la armadura, nada.
IMP = 1.38         # s del clip en que la maza toca el suelo (mazo_gigante.py)
def at_p11():
    k3, k4 = "p11_3", "p11_4"; g0, g1 = F(k3) - .15, E(k4) + .4
    tCam, tEsc, tExp, tFue, tPeg, tEne, tDol = W(k3, "campamentos"), W(k3, "escuela"), W(k3, "experiencia"), W(k3, "fuerte"), W(k3, "pega"), W(k3, "enemigo"), W(k3, "doler")
    tLev, tEcu, tBlo, tBq, tArm, tSin = W(k4, "levantes"), W(k4, "escudo"), W(k4, "bloqueas"), W(k4, "bloquear"), W(k4, "armadura"), W(k4, "sin")
    VEN = [round(F(k4) - 1.55, 3), round(F(k4) - .1, 3)]
    X = U("viento_lugubre"); q = lambda x, z: [round(X[0] + x / 100, 5), round(X[1] + z / 75, 5)]      # x, z en unidades desde el centro de la losa
    G_ = q(-2.6, -.6); Z = q(1.25, -.15); Z0 = q(1.10, -.15)            # dónde cae la cabeza de la maza: gig_pose.py + giro -120 (3.7, .4 desde el gigante)
    i1, i2, i3 = round(tEsc + .3, 3), round(tPeg + .05, 3), round(tBlo + .35, 3)
    v = 1.15; an = [[g0 - 1, "mazo", .12, True]] + [[round(i - IMP / v, 3), "mazo", v, False] for i in (i1, i2, i3)] + [[round(i3 + (2.6 - IMP) / v, 3), "mazo", .14, False]]
    capas = [PAPEL(gris=.15), DISCO_LOSA(X[0], X[1], 6.4, g0 + .02, g1 + 2, brillo="#ffc27a", alto=.6),
        polvo(g0 + .1, .9, poligono=_disco(X[0], X[1], 6.4), n=50, trozos=14, tam=1.3, vel=1.2, sube=1.0, semilla=71),
        *MONTE(X[0], X[1], 6.4, g0 + .3, huecos=[(*q(3.6, -3.4), 2.6), (*q(0, 4.4), 3.6), (*q(-.8, 2.6), 3.6)], n=26, semilla=7),
        M3("fogata_gigante_off", *q(-.4, -4.2), g0 + .2, g1 + 1, ancho=2.8, vuelve=CAMPO), dict(tipo="fuego", puntos=[[*q(-.4, -4.2), 2.3, 1.0]], luz=1, humo=0, chispas=36, op=[[g0 + .4, 0], [g0 + 1, 1]], semilla=4),
        M3("mamut", *q(4.0, -2.4), g0 + .3, g1 + 1, vuelve=CAMPO, alto=3.6, giro=-30, posa="adorno del campamento", mancha=2.6),
        M3("craneo_mamut", *q(-4.6, 1.6), g0 + .5, g1 + 1, ancho=2.0, giro=30),
        M3("gigante", *G_, g0 + .15, g1 + 1, alto=5.2, giro=-120, anims=an, mancha=2.6, vuelve=CAMPO,
           estrella="«lo fuerte que pega el enemigo» → el gigante real de Skyrim, animado por código, golpea con su maza una armadura de acero y cada golpe es una ola de experiencia → mazo_gigante.py + impacto_xp (capas nuevas) → principio 2"),
        M3("armadura_acero", *Z, g0 + .45, g1 + 1, alto=3.1, realceTex=1.0, giro=118, mancha=1.7, anims=[[g0 - 1, "escudo", .001, False], [tEcu - .3, "escudo", 1, False]],
           camina=[[i1, *Z0], [i1 + .3, *q(1.15, -.15)], [i2, *q(1.17, -.15)], [i2 + .35, *Z]], frente=12, tumba=[[i1, 0], [i1 + .08, -8], [i1 + .5, 0], [i2, 0], [i2 + .08, -11], [i2 + .5, 0], [i3, 0], [i3 + .08, -5], [i3 + .45, 0]]),
        *UT(X, g0 + .35, g1 + 1, ("huesos_colgados", -3.4, -3.9, 2.2, 20), ("costillar_mamut", -5.1, -1.2, 2.2, 60),
            ("cubo_mamut", 3.1, -4.9, 1.2, 0), ("lena", 1.7, -4.7, 1.6, 80)),
        XP(dict(u=Z[0] - .004, v=Z[1], dy=1.9, t=i1, tam=1.6, n=110, alto=4), dict(u=Z[0] - .004, v=Z[1], dy=1.9, t=i2, tam=2.1, n=200, alto=5.5), dict(u=Z[0] - .009, v=Z[1], dy=2.3, t=i3, tam=1.7, n=130, alto=4.5, color="#7fc2ff", onda="#bfe0ff")),
        LT("CUENCA DEL VIENTO LÚGUBRE", "cartel", "escribe", *q(-.6, 2.9), .5, tCam - .2, tExp - .2, 46),
        LT("CUANTO MÁS FUERTE PEGA, MÁS APRENDES", "oro", "barrido", *q(-.6, 2.9), .5, tExp, VEN[0] + .1, 40),
        LT("NO LEVANTES EL ESCUDO", "pergamino", "clavo", *q(-.6, 2.9), .6, tLev - .2, tBlo, 48), LT("BLOQUEAR SUBE", "runa", "rebote", *q(-3.0, 2.6), .6, tBq - .1, g1 + 1, 54), LT("ARMADURA: +0", "piedra", "barrido", *q(2.2, 2.6), .6, tArm, g1 + 1, 54)]
    c = lambda t, x, z, y, dist, incl, giro: dict(t=t, u=q(x, z)[0], v=q(x, z)[1], sobre=y, dist=dist, incl=incl, giro=giro)
    cam = [c(g0, -.5, .5, 0, 32, 54, -30), c(tCam + .2, -.3, 0, 2.8, 17.6, 37, -20), c(i1, -.5, .3, 3.1, 17.4, 33, -12), c(i2, -.4, .3, 3.1, 17.3, 32, -3), c(VEN[0], -.3, .3, 3.1, 17.4, 33, 0),
           c(VEN[1], -.6, .3, 3.1, 17.3, 33, 8), c(i3, -.6, .3, 3.0, 17, 33, 14), c(g1, -.4, .5, 2.8, 18.4, 36, 20)]
    VENTANAS["at_p11"] = [VEN + [k3]]
    toma("at_p11", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.24, sol=[-40, 34, 30],
         estrella="«la experiencia depende de lo fuerte que pega el enemigo» → el gigante real golpea la armadura y cada mazazo es una ola de experiencia; el escudo la vuelve azul → principio 2")


# ======================================================================= at_p10 · p10_1-2
# «Una flecha por la espalda queda preciosa. Pero un ataque furtivo cuerpo a cuerpo te da doce veces más experiencia. Doce. / Y es una
#  cantidad fija. No importa el daño: lo mismo da una daga daédrica que una de hierro.»
# De noche, junto al santuario de la Hermandad Oscura: UNA flecha clavada → 12 dagas reales caen y se clavan en corro (un ×12 que se cuenta).
def at_p10():
    k1, k2 = "p10_1", "p10_2"; g0, g1 = F(k1) - .15, E(k2) + .4
    tFle, tPre, tAta, tCue, tDoc, tExp, tD2 = W(k1, "flecha"), W(k1, "preciosa"), W(k1, "ataque"), W(k1, "cuerpo"), W(k1, "doce"), W(k1, "experiencia"), W(k1, "doce", 1)
    tFij, tDan, tLo, tDae, tHie = W(k2, "fija"), W(k2, "dano"), W(k2, "lo"), W(k2, "daedrica"), W(k2, "hierro")
    X = U("santuario_falk"); VEN = [round(E(k1) + .15, 3), round(tFij + .55, 3)]
    ts = [round(tCue - .3 + (tExp + .2 - tCue + .3) * i / 11, 3) for i in range(12)]
    pos = [(X[0] + 3.4 * math.sin(i * math.pi / 6) / 100, X[1] - 3.4 * math.cos(i * math.pi / 6) / 75) for i in range(12)]
    D1, D2 = [X[0] - .030, X[1] + .002], [X[0] + .030, X[1] + .002]
    capas = [PAPEL(gris=.25), DISCO_LOSA(X[0], X[1], 6.6, g0 + .05, g1 + 2, brillo="#c9a4ff", alto=.55),
        *MONTE(X[0], X[1], 6.6, g0 + .3, huecos=[(X[0], X[1] + .07, 4.6)], n=16, mods=PINOS, alto=2.0, semilla=10),
        polvo(g0 + .1, .9, poligono=_disco(X[0], X[1], 6.6), n=46, trozos=12, tam=1.2, vel=1.1, sube=1.0, semilla=81),
        M3("flecha_vuelo", X[0], X[1], tFle - .3, VEN[1] - .15, ancho=8.6, realceTex=1.0, oculta="trail|Flow", tumba=68, dy=[[tFle - .3, 8], [tFle + .05, 3.5]], entra=None),
        LT("1 FLECHA", "pergamino", "zoom", X[0], X[1] + .016, .5, tPre - .4, tCue - .2, 50),
        *[M3("daga_acero", u, v, ts[i] - .28, VEN[1] - .15, ancho=5.4, realceTex=.9, oculta=SANGRE, tumba=90, giro=round(-30 * i + 90), dy=[[ts[i] - .28, 6.4], [ts[i], 2.1]], entra=None, vuelve="cuenta: doce dagas, una por una") for i, (u, v) in enumerate(pos)],
        XP(dict(u=X[0], v=X[1], dy=.6, t=tFle + .05, tam=.7, n=25), *[dict(u=u, v=v, dy=.6, t=ts[i], tam=.8, n=34, alto=2.6) for i, (u, v) in enumerate(pos)], dict(u=X[0], v=X[1], dy=1.0, t=tD2, tam=2.4, n=220, alto=5),
           dict(u=D1[0], v=D1[1], dy=.8, t=tDae, tam=1.5, n=110, alto=4), dict(u=D2[0], v=D2[1], dy=.8, t=tHie, tam=1.5, n=110, alto=4), semilla=8),
        LT("×12", "oro", "clavo", X[0], X[1] + .016, 2.4, tD2 - .1, VEN[0] + .3, 110),
        M3("daga_daedrica", *D1, VEN[1] + .02, g1 + 1, ancho=7.4, realceTex=.9, oculta=SANGRE, tumba=90, giro=[[VEN[1], 0], [g1, 130]], dy=[[VEN[1] + .02, 10], [VEN[1] + .5, 4.8], [tDae - .3, 4.5], [tDae, 2.8]], entra=None), M3("daga_hierro", *D2, VEN[1] + .25, g1 + 1, vuelve="la daga de hierro que nombra la voz", ancho=7.4, realceTex=.9, oculta=SANGRE, tumba=90, giro=[[VEN[1], 0], [g1, 130]], dy=[[VEN[1] + .25, 10], [VEN[1] + .8, 4.8], [tHie - .3, 4.5], [tHie, 2.8]], entra=None),
        LT("EL DAÑO NO IMPORTA", "tinta", "sube", X[0], X[1] + .066, .5, tDan - .3, tDae + .2, 50),
        LT("DAÉDRICA", "runa", "zoom", D1[0], D1[1] + .042, .5, tDae - .1, g1 + 1, 50), LT("HIERRO", "cartel", "barrido", D2[0], D2[1] + .042, .5, tHie - .1, g1 + 1, 50), LT("LO MISMO", "oro", "clavo", X[0], X[1] + .066, .5, tHie + .3, g1 + 1, 58)]
    cam = [dict(t=g0, u=X[0], v=X[1] + .01, dist=30, incl=54, giro=20), dict(t=tFle + .1, u=X[0], v=X[1] + .004, sobre=2.2, dist=17, incl=38, giro=12), dict(t=tAta, u=X[0], v=X[1] + .002, sobre=1.8, dist=20, incl=46, giro=4),
           dict(t=tDoc, u=X[0], v=X[1] + .001, sobre=2.0, dist=23.5, incl=52, giro=-6), dict(t=VEN[0], u=X[0], v=X[1] + .001, sobre=2.0, dist=22.5, incl=50, giro=-16), dict(t=VEN[1], u=X[0], v=X[1] - .002, sobre=3.6, dist=23.5, incl=41, giro=-8),
           dict(t=tHie, u=X[0], v=X[1] + .008, sobre=2.6, dist=20.5, incl=38, giro=4), dict(t=g1, u=X[0], v=X[1] + .012, sobre=2.0, dist=20, incl=40, giro=10)]
    VENTANAS["at_p10"] = [VEN + [k2]]
    toma("at_p10", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.24, sol=[34, 34, 22], noche=[[g0, .1], [tFle, .25], [g1, .2]],
         estrella="«te da doce veces más experiencia. Doce.» → una flecha sola en el centro y doce dagas reales que se clavan en corro, una por una → impacto_xp (capa nueva) → principio 2")


# ======================================================================= at_p9 · p9_1-2
# «Con cinco lingotes de hierro puedes hacer una armadura, o cinco dagas. La armadura da noventa y cuatro puntos de Herrería. Las dagas,
#  ciento noventa y dos. / El secreto es que cada objeto terminado te regala veinticinco puntos fijos, valga lo que valga. Muchas cosas baratas…»
# ★ COLADA: el metal fundido corre por dos moldes de piedra en el suelo de La Cuenca; el largo de la colada = la experiencia: 94 contra 192.
def at_p9():
    k1, k2 = "p9_1", "p9_2"; g0, g1 = F(k1) - .15, E(k2) + .35
    tCin, tLin, tArm, tDag, tA2, tNov, tHer, tD2, tCie, tDos = W(k1, "cinco"), W(k1, "lingotes"), W(k1, "armadura"), W(k1, "dagas"), W(k1, "armadura", 1), W(k1, "noventa"), W(k1, "herreria"), W(k1, "dagas", 1), W(k1, "ciento"), W(k1, "dos")
    tSec, tCad, tVei, tFij, tMuc, tBar, tGan, tCar = W(k2, "secreto"), W(k2, "cada"), W(k2, "veinticinco"), W(k2, "fijos"), W(k2, "muchas"), W(k2, "baratas"), W(k2, "ganan"), W(k2, "cara")
    VEN = [round(E(k1) + .1, 3), round(tCad + .3, 3)]
    X = [.165, .505]; m1, m2 = [X[0] - .034, X[1] - .022], [X[0] - .034, X[1] + .034]
    dg = [(m2[0] + .012 + .0175 * i, m2[1] - .022) for i in range(5)]; t5 = [round(tVei - .25 + .22 * i, 3) for i in range(5)]
    capas = [PAPEL(gris=.2), DISCO_LOSA(X[0] + .012, X[1] + .004, 8.6, g0 + .05, g1 + 2, brillo="#ffa85a", alto=.5),
        *UT(X, g0 + .4, g1 + 1, ("curtidor", -4.6, -5.2, 2.0, 25), ("banco_herrero", 1.2, -6.4, 2.6, 0), ("horno_fundir", 7.4, -3.4, 2.4, -40)),
        polvo(g0 + .1, .9, poligono=_disco(X[0] + .012, X[1], 8.4), n=56, trozos=14, tam=1.3, vel=1.2, sube=1.0, semilla=91),
        *[M3("lingote_hierro", X[0] - .018 + .015 * i, X[1] + .004, tCin - .1 + .11 * i, tHer if i < 9 else g1, ancho=1.5, entra="cae", giro=60 + 6 * i, mancha=1.2, dy=[[tCin, .1], [tDag + .5, .1], [tDag + .9, .5]], zoom=[[tDag + .5, 1], [tA2 + .2, .02]], realce=True) for i in range(5)],
        LT("5 LINGOTES", "cartel", "zoom", X[0] + .012, X[1] + .040, .4, tLin - .1, tDag, 52),
        M3("guerrero_espada", X[0] - .018, X[1] - .058, tArm - .15, g1 + 1, alto=4.1, oculta="Sword", anims=[[tArm - 1, "tajo", .001, False]], entra="cae", giro=[[tArm, 170], [tA2, 190], [g1, 215]], mancha=1.7, realceTex=1.0, vuelve="la armadura de hierro que nombra la voz"),
        *[M3("daga_hierro", u, v, tDag - .15 + .07 * i, g1 + 1, ancho=1.9, oculta=SANGRE, entra="cae", tumba=90, giro=30 + 12 * i, dy=[[tDag, .75], [t5[i] - .1, .75], [t5[i] + .08, 1.5], [t5[i] + .4, .75]], realce=True) for i, (u, v) in enumerate(dg)],
        dict(tipo="colada", moldes=[dict(u=m1[0], v=m1[1], largo=5.2, valor=94, t0=tArm, llena=[[tA2 + .1, 0], [tHer - .2, 1]], cifra=1.7),
                                    dict(u=m2[0], v=m2[1], largo=10.6, valor=192, t0=tDag, llena=[[tD2 + .1, 0], [tDos + .25, 1]], cifra=2.1, color="#fff0b8")],
             chorros=[[tA2 + .02, tHer - .25, 0], [tD2 + .02, tDos + .1, 1]], caldero=dict(dy=2.6), t0=tArm - .2, t1=g1 + 1,
             estrella="«la armadura da noventa y cuatro… las dagas, ciento noventa y dos» → metal fundido que corre por dos moldes de piedra: el largo de la colada es la experiencia → colada (capa nueva) → principio 2"),
        LT("HERRERÍA", "piedra", "escribe", X[0] + .05, X[1] - .058, .8, tNov, tD2 - .1, 48), LT("5 DAGAS: EL DOBLE", "runa", "gira", X[0] + .05, X[1] - .058, .8, tCie, VEN[0] + .2, 50),
        XP(*[dict(u=u, v=v, dy=1.2, t=t5[i], tam=.8, n=40, alto=2.4) for i, (u, v) in enumerate(dg)], dict(u=X[0] + .05, v=m2[1], dy=.8, t=tGan, tam=2.0, n=160, alto=4)),
        LT("+25 POR CADA OBJETO", "oro", "gira", X[0] + .012, X[1] + .076, .4, tVei - .15, tMuc, 58),
        LT("MUCHAS BARATAS", "cinta", "sube", X[0] + .012, X[1] + .076, .4, tMuc, g1 + 1, 58), LT("UNA CARA", "tinta", "gira", m1[0] + .062, m1[1] - .036, .8, tCar - .4, g1 + 1, 50)]
    cam = [dict(t=g0, u=X[0] + .02, v=X[1] + .01, dist=34, incl=56, giro=26), dict(t=tLin, u=X[0] + .012, v=X[1] + .010, sobre=.5, dist=17, incl=48, giro=18), dict(t=tDag, u=X[0] + .012, v=X[1] + .010, sobre=.4, dist=20, incl=50, giro=10),
           dict(t=tNov, u=X[0] + .008, v=X[1] - .004, sobre=.6, dist=17, incl=45, giro=4), dict(t=tCie, u=X[0] + .016, v=X[1] + .012, sobre=.4, dist=20, incl=47, giro=-4), dict(t=VEN[0], u=X[0] + .022, v=X[1] + .012, sobre=.4, dist=21, incl=48, giro=-9),
           dict(t=VEN[1], u=X[0] + .022, v=X[1] + .020, sobre=.7, dist=19.5, incl=44, giro=-13), dict(t=tFij, u=X[0] + .022, v=X[1] + .022, sobre=.6, dist=19.5, incl=45, giro=-9), dict(t=tGan, u=X[0] + .018, v=X[1] + .014, sobre=.5, dist=22, incl=50, giro=-2), dict(t=g1, u=X[0] + .018, v=X[1] + .012, sobre=.5, dist=23, incl=52, giro=4)]
    VENTANAS["at_p9"] = [VEN + [k2]]
    toma("at_p9", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.24, sol=[-30, 36, 32], noche=[[g0, 0], [tA2, .28], [g1, .25]],
         estrella="«noventa y cuatro… ciento noventa y dos» → dos coladas de metal fundido llenan sus moldes de piedra y la de las cinco dagas llega al doble → colada (capa nueva) → principio 2")


# ======================================================================= at_p8a · p8_2
# «En Jorrvaskr, Athis, Ria, Njada y Torvar se quedan en el nivel veinticinco. Faendal, en treinta. Jenassa, en cuarenta. Y Lydia, en cincuenta.»
# ★ TECHOS DE CRISTAL: cada seguidor sube por su columna de luz y se estrella contra un techo de cristal a la altura de su nivel máximo.
def at_p8a():
    k = "p8_2"; g0, g1 = F(k) - .15, E(k) + .4
    tJor, tAth, tRia, tNja, tTor, tVei, tFae, tJen, tLyd = W(k, "jorrvaskr"), W(k, "athis"), W(k, "ria"), W(k, "njada"), W(k, "torvar"), W(k, "veinticinco"), W(k, "faendal"), W(k, "jenassa"), W(k, "lydia")
    X = [.560, .500]; J_ = [X[0] - .012, X[1] - .062]; du = .0255
    its = [("athis", "ATHIS", 25, tAth), ("ria", "RIA", 25, tRia), ("njada", "NJADA", 25, tNja), ("torvar", "TORVAR", 25, tTor), ("faendal", "FAENDAL", 30, tFae), ("jenassa", "JENASSA", 40, tJen), ("lydia", "LYDIA", 50, tLyd)]
    capas = [PAPEL(gris=.2), DISCO_LOSA(X[0], X[1] - .012, 10.6, g0 + .05, g1 + 2, brillo="#ffd68a", alto=.55),
        *MONTE(X[0], X[1] - .012, 10.6, g0 + .35, huecos=[(X[0], X[1] + .1, 9)], n=30, alto=.8, r0=.80, semilla=11),
        polvo(g0 + .1, .9, poligono=_disco(X[0], X[1], 10), n=60, trozos=14, tam=1.4, vel=1.2, sube=1.0, semilla=101),
        M3("jorrvaskr", *J_, g0 + .1, g1 + 1, ancho=8.4, giro=68, oculta="L2_WRJorvaskr01:?[01]$", realce=True), LT("JORRVASKR", "cartel", "desenrolla", X[0] - .045, X[1] + .056, .5, tJor - .1, tTor - .1, 54), LT("SE QUEDAN EN 25", "tinta", "desenrolla", X[0] - .038, X[1] + .056, .5, tVei - .3, tFae - .1, 50), LT("LYDIA: 50", "oro", "desenrolla", X[0] + .055, X[1] + .056, .5, tLyd + .3, g1 + 1, 54),
        dict(tipo="techos_nivel", k=.1, alto=2.15, t1=g1 + 1, items=[dict(u=round(X[0] + du * (i - 3), 4), v=round(X[1] + .012, 4), imagen=CARA(s), nombre=n, tope=tp, t=round(t - .15, 3), aro="#e2b54a" if tp > 25 else "#d9d2c0", sube=.55 + tp / 100) for i, (s, n, tp, t) in enumerate(its)],
             estrella="«se quedan en el nivel veinticinco… treinta… cuarenta… cincuenta» → cada seguidor sube por su columna y se estrella contra un techo de cristal a la altura de su nivel máximo → techos_nivel (capa nueva) → principio 2")]
    cam = [dict(t=g0, u=X[0] - .01, v=X[1] - .02, dist=34, incl=52, giro=-20), dict(t=tAth, u=X[0] - .040, v=X[1] + .004, sobre=1.8, dist=17, incl=34, giro=-14), dict(t=tVei, u=X[0] - .034, v=X[1] + .004, sobre=2.0, dist=18, incl=34, giro=-8),
           dict(t=tFae + .4, u=X[0] - .006, v=X[1] + .004, sobre=2.3, dist=20, incl=35, giro=0), dict(t=tLyd + .4, u=X[0] + .020, v=X[1] + .004, sobre=2.9, dist=22, incl=35, giro=9), dict(t=g1, u=X[0] + .002, v=X[1] + .002, sobre=2.9, dist=27, incl=37, giro=12)]
    toma("at_p8a", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.26, sol=[-36, 36, 30],
         estrella="«se quedan en el nivel veinticinco… y Lydia, en cincuenta» → los seguidores suben y chocan con su techo de cristal → techos_nivel (capa nueva) → principio 2")


# ======================================================================= at_p8b · p8_4
# «En el Colegio de Hibernalia hay uno que no tiene tope: J'zargo. Sus compañeros se paran en treinta, y a él se les olvidó ponerle límite.
#  Y en Solstheim, Frea tampoco tiene.»  Los compañeros chocan en 30; J'zargo revienta el cristal y se va del cuadro… Frea, sobre la isla real.
def at_p8b():
    k = "p8_4"; g0, g1 = F(k) - .15, E(k) + .4
    tHib, tUno, tTop, tJz, tCom, tTre, tOlv, tLim, tSol, tFre, tTam = W(k, "hibernalia"), W(k, "uno"), W(k, "tope"), W(k, "j'zargo"), W(k, "companeros"), W(k, "treinta"), W(k, "olvido"), W(k, "limite"), W(k, "solstheim"), W(k, "frea"), W(k, "tampoco")
    C_ = U("colegio"); Q = [C_[0] - .004, C_[1] + .070]; S_ = [.895, .150]
    dio, ter, _ = DIO_CAPAS("solstheim", tSol - .9, tSol + .3, g1 + 1, g1 + 2, [], roca="#4c4a48", cielo=("#54687c", "#cfd2cf"), niebla="#b9c0c4", densidad=.004)
    capas = [PAPEL(gris=.16), *dio, DISCO_LOSA(C_[0] - .004, C_[1] + .006, 3.9, g0 + .05, g1 + 2, brillo="#9fd0ff", alto=.6), polvo(g0 + .1, .9, poligono=_disco(C_[0], C_[1], 2.9), n=40, trozos=10, tam=1.1, vel=1.1, sube=1.0, semilla=111, color="#eaf2f8"),
        dict(M3("colegio_pj_ciudad", C_[0], C_[1], g0 + .1, g1 + 1), escala=.00046, estiraY=1.15, nivel=0, opaco=False, vuelve="el Colegio de Hibernalia, que la voz nombra otra vez"),
        LT("COLEGIO DE HIBERNALIA", "pergamino", "sube", C_[0] + .052, C_[1] - .006, 1.4, tHib - .4, tJz + .15, 46),
        dict(tipo="techos_nivel", k=.1, alto=2.3, t1=g1 + 1, items=[dict(u=Q[0], v=Q[1], imagen=CARA("jzargo"), nombre="J'ZARGO", tope=30, t=round(tUno, 3), aro="#8dffb0", rompe=round(tOlv + .1, 3), vuela=3.0, sube=.9)]),
        dict(tipo="techos_nivel", k=.1, alto=2.3, t1=g1 + 1, items=[dict(u=S_[0], v=S_[1] + .012, imagen=CARA("frea"), nombre="FREA", tope=30, t=round(tFre - .35, 3), aro="#8dffb0", rompe=round(tTam + .05, 3), vuela=2.2, sube=.35)]),
        LT("SUS COMPAÑEROS: TOPE 30", "piedra", "desenrolla", Q[0], Q[1] + .040, .5, tCom - .1, tOlv - .1, 50), LT("SE LES OLVIDÓ EL LÍMITE", "tinta", "rebote", Q[0], Q[1] + .040, .5, tOlv + .1, min(tLim + .35, tSol - .25), 52),
        XP(dict(u=Q[0], v=Q[1], dy=3.2, t=tOlv + .12, tam=1.6, n=140, alto=5, color="#b8ffd0"), dict(u=S_[0], v=S_[1] + .012, dy=3.2, t=tTam + .07, tam=1.5, n=120, alto=4, color="#b8ffd0")),
        polvo(tSol - .8, 1.4, poligono=_disco(.905, .15, 5.5), n=70, trozos=0, tam=1.6, vel=1.3, sube=1.0, semilla=77, color="#dfeaf0"), LT("SOLSTHEIM", "runa", "desenrolla", .893, .232, .9, tSol, g1 + 1, 46)]
    cam = [dict(t=g0, u=C_[0], v=C_[1] + .02, dist=26, incl=48, giro=-24), dict(t=tHib, u=C_[0] - .002, v=C_[1] + .030, sobre=1.0, dist=20, incl=42, giro=-18), dict(t=tJz, u=Q[0], v=Q[1] - .012, sobre=2.0, dist=17, incl=35, giro=-10),
           dict(t=tTre, u=Q[0], v=Q[1] - .008, sobre=2.1, dist=17, incl=36, giro=-4), dict(t=tLim, u=Q[0], v=Q[1] - .010, sobre=3.0, dist=20, incl=35, giro=2), dict(t=tSol + .2, u=.888, v=.175, sobre=1.4, dist=25, incl=42, giro=14),
           dict(t=g1, u=.896, v=.165, sobre=2.4, dist=21, incl=38, giro=20)]
    toma("at_p8b", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.24, fondo="#1f2a30", sol=[34, 36, 26],
         estrella="«uno que no tiene tope: J'zargo… se les olvidó ponerle límite» → J'zargo choca con el cristal de sus compañeros (30) y lo revienta en mil pedazos; Frea hace lo mismo sobre la isla real → techos_nivel (capa nueva) → principio 2")


# ======================================================================= at_p7 · p7_2-3
# «…el dedo del gigante. Una poción de reforzar salud normal dura un minuto. Con el dedo, cinco. Y vale casi seis veces más. / ¿Y dónde hay
#  gigantes? En doce campamentos repartidos por todo Skyrim. La Cuenca del Viento Lúgubre y el Campamento del Árbol Somnoliento están cerca de Carrera Blanca.»
# ★ el efecto de la poción es una ESPIRAL de líquido que da una vuelta por minuto: la normal, una; con el dedo, cinco. Luego, 12 hogueras.
def at_p7():
    k2, k3 = "p7_2", "p7_3"; g0, g1 = W(k2, "gigantes") - .4, E(k3) + .4      # «un ingrediente que dejan…» = clip real de un gigante
    tIng, tGig, tDed, tPoc, tNor, tMin, tCon, tCi, tVal, tSei = W(k2, "ingrediente"), W(k2, "gigantes"), W(k2, "dedo"), W(k2, "pocion"), W(k2, "normal"), W(k2, "minuto"), W(k2, "con"), W(k2, "cinco"), W(k2, "vale"), W(k2, "seis")
    tDoc, tRep, tTod, tCue, tArb, tCer, tCar = W(k3, "doce"), W(k3, "repartidos"), W(k3, "todo"), W(k3, "cuenca"), W(k3, "arbol"), W(k3, "cerca"), W(k3, "carrera")
    VEN = [round(E(k2) + .55, 3), round(tDoc - .35, 3)]
    X = [.302, .470]; A_, B_ = [X[0] - .030, X[1]], [X[0] + .030, X[1]]; CU, AR, WH = U("viento_lugubre"), U("arbol_somnoliento"), U("whiterun")
    enc = lambda i: round(tDoc - .1 + (tTod + .2 - tDoc) * i / 11, 3)
    orden = sorted(CAMPOS, key=lambda c: U(c)[0])
    queda = lambda c: .38 < U(c)[0] < .56 and U(c)[1] > .43
    capas = [PAPEL(gris=.2), DISCO_LOSA(X[0], X[1] + .004, 7.8, g0 + .05, VEN[1] - .1, brillo="#ff9f8a", alto=.55), polvo(g0 + .1, .9, poligono=_disco(X[0], X[1], 7.6), n=50, trozos=14, tam=1.3, vel=1.2, sube=1.0, semilla=121),
        *UT([X[0], X[1] + .004], g0 + .35, VEN[1] - .1, ("mesa_alquimia", 0, -4.8, 3.0, 0), ("olla", -5.4, -1.8, 1.1, 20), ("saco", 5.3, -1.8, 1.1, 0), ("saco_dormir", -5.6, 1.8, 2.0, 50)),
        M3("dedo_gigante", X[0], X[1] - .004, tGig - .3, tCi, ancho=2.6, tumba=20, giro=[[tGig - .3, -40], [tCon, 60]], entra="cae", mancha=1.6, dy=[[tGig, .1], [tCon - .9, .1], [tCon - .1, 3.4], [tCi - .15, 2.6]], camina=[[tGig - .3, X[0], X[1] - .004], [tCon - .1, X[0], X[1] - .0041], [tCi - .15, B_[0], B_[1]], [tCi, B_[0] + .0001, B_[1]]], frente=0, zoom=[[tCi - .4, 1], [tCi - .1, .05]], realce=True),
        LT("DEDO DEL GIGANTE", "mision", "rebote", X[0], X[1] + .050, .5, tDed - .2, tPoc, 56),
        M3("pocion_salud", *A_, tPoc - .2, VEN[1] - .1, alto=2.5, dy=.2, entra="crece", giro=[[tPoc, 0], [VEN[1], 90]], mancha=1.4, brillo="#ff5a48", brilloK=.12), M3("pocion_salud", *B_, tCon - .3, VEN[1] - .1, vuelve="la misma poción, ahora con el dedo", alto=2.9, dy=.2, entra="crece", giro=[[tCon, 0], [VEN[1], 120]], mancha=1.6, brillo="#ffb03a", brilloK=.25),
        dict(tipo="espiral_tubo", u=A_[0], v=A_[1], dy=.35, r=1.6, vueltas=1, paso=.62, grosor=.13, color="#ff4a3a", marca=True, marcaDy=2.75, alto=1.5, t0=tNor - .1, t1=VEN[1] - .1, avance=[[tNor - .1, 0], [tMin + .3, 1]]),
        dict(tipo="espiral_tubo", vuelve="la comparación: 1 vuelta contra 5", u=B_[0], v=B_[1], dy=.35, r=1.9, vueltas=5, paso=.62, grosor=.13, color="#ffa52a", halo="rgba(255,160,30,0)", letra="#ffe9b0", marca=True, marcaDy=3.6, alto=1.9, t0=tCon, t1=VEN[1] - .1, avance=[[tCi - .1, 0], [tVal, 1]],
             estrella="«dura un minuto. Con el dedo, cinco» → el líquido de la poción da una vuelta de espiral por minuto: una contra cinco → espiral_tubo con cuenta (capa nueva) → principio 2"),
        LT("NORMAL", "pergamino", "barrido", A_[0], A_[1] + .050, .5, tNor, VEN[0] + .2, 48), LT("CON EL DEDO", "oro", "escribe", B_[0], B_[1] + .050, .5, tCon, tSei - .15, 48), LT("VALE CASI ×6", "oro", "escribe", B_[0], B_[1] + .050, .5, tSei - .1, VEN[0] + .2, 56),
        XP(dict(u=B_[0], v=B_[1], dy=2, t=tCi - .12, tam=1.4, n=120, alto=4, color="#ffb84a"), dict(u=B_[0], v=B_[1], dy=2.4, t=tSei, tam=1.8, n=160, alto=5), *[dict(u=U(c)[0], v=U(c)[1], dy=.8, t=enc(i), tam=1.0, n=30, alto=2, color="#ff9a4a") for i, c in enumerate(orden)]),
        *[M3("fogata_gigante_off", *U(c), VEN[1] - .4, g1 + 1 if queda(c) else tCue + .35, ancho=2.6, vuelve=CAMPO, entra="escala") for c in orden],
        *[dict(tipo="fuego", puntos=[[*U(c), 2.0, .5]], luz=.5 if c in ("viento_lugubre", "arbol_somnoliento") else 0, humo=2, chispas=16, op=[[enc(i) - .05, 0], [enc(i) + .25, 1]] + ([] if queda(c) else [[tCue, 1], [tCue + .35, 0]]), semilla=20 + i) for i, c in enumerate(orden)],
        LT("12 CAMPAMENTOS DE GIGANTES", "placa", "zoom", .53, .73, 1.0, tDoc + .1, tCue - 1.3, 60),
        M3("dragonsreach", WH[0] + .030, WH[1] - .034, tCue - .5, g1 + 1, ancho=4.6, giro=-12, oculta="WindowGlow|01:48", realce=True, mancha=3.4),
        LT("CUENCA DEL VIENTO LÚGUBRE", "mision", "zoom", CU[0] - .012, CU[1] - .048, 1.0, tCue - .1, g1 + 1, 46), LT("ÁRBOL SOMNOLIENTO", "mision", "zoom", AR[0], AR[1] + .046, .6, tArb - .3, g1 + 1, 46), LT("CARRERA BLANCA", "piedra", "zoom", WH[0] + .012, WH[1] + .058, .6, tCar - .4, g1 + 1, 50)]
    cam = [dict(t=g0, u=X[0], v=X[1] + .01, dist=30, incl=54, giro=22), dict(t=tDed, u=X[0], v=X[1] + .006, sobre=1.6, dist=15, incl=40, giro=15), dict(t=tMin, u=X[0] - .010, v=X[1] + .008, sobre=1.7, dist=17, incl=39, giro=6), dict(t=tVal, u=X[0] + .008, v=X[1] + .008, sobre=2.0, dist=18, incl=37, giro=-4),
           dict(t=VEN[0], u=X[0] + .008, v=X[1] + .008, sobre=2.0, dist=18, incl=37, giro=-8), dict(t=VEN[1], u=.575, v=.47, dist=60, incl=54, giro=10), dict(t=tTod, u=.555, v=.48, dist=70, incl=55, giro=3), dict(t=tCue - .6, u=.552, v=.48, dist=69, incl=55, giro=0), dict(t=tCue + .2, u=.500, v=.500, sobre=.6, dist=31, incl=50, giro=-5), dict(t=tCer, u=.478, v=.522, sobre=.5, dist=30, incl=49, giro=-11), dict(t=g1, u=.483, v=.520, sobre=.5, dist=30, incl=47, giro=-16)]
    VENTANAS["at_p7"] = [VEN + [k3]]
    toma("at_p7", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [VEN[1], 2.5], [g1, 3]], focoRango=.26, sol=[-38, 34, 26], noche=[[g0, 0], [VEN[0], .1], [VEN[1], .38], [tCue, .3], [g1, .22]],
         estrella="«dura un minuto. Con el dedo, cinco» → espiral de líquido que da una vuelta por minuto, 1 contra 5; «doce campamentos» → doce hogueras reales que se encienden por Skyrim → espiral_tubo (capa nueva) → principio 2")


# ======================================================================= at_p6 · p6_2
# «Los maestros te llevan hasta noventa. Eorlund, en la Forja del Cielo, Herrería. Danica, en el templo de Kynareth, Restauración. Falion, en
#  Morthal, Conjuración. Y Faralda, en el Colegio, Destrucción.»  ★ aro de habilidad que se llena hasta 90 y se atasca contra el rojo.
def at_p6():
    k = "p6_2"; g0, g1 = F(k) - .15, E(k) + .4
    tMae, tNov, tEor, tHer, tDan, tKyn, tRes, tFal, tMor, tCon, tFar, tCol, tDes = W(k, "maestros"), W(k, "noventa"), W(k, "eorlund"), W(k, "herreria"), W(k, "danica"), W(k, "kynareth"), W(k, "restauracion"), W(k, "falion"), W(k, "morthal"), W(k, "conjuracion"), W(k, "faralda"), W(k, "colegio"), W(k, "destruccion")
    E_, D_, F_, C_ = [.520, .470], [.590, .512], U("falion_casa"), U("colegio")
    ar = lambda s, n, h, u, v, t, th, col, **q: dict(tipo="aro_maestro", u=u, v=v, dy=q.pop("dy", .4), alto=q.pop("alto", 4.2), imagen=CARA(s), nombre=n, habilidad=h, t0=round(t - .15, 3), t1=q.pop("t1", g1 + 1), llena=[[round(t + .2, 3), 0], [round(th + .35, 3), 90]], color=col, **q)
    capas = [PAPEL(gris=.18), DISCO_LOSA(.555, .492, 8.4, g0 + .05, tMor, brillo="#ffd68a", alto=.55), polvo(g0 + .1, .9, poligono=_disco(.555, .492, 8), n=56, trozos=14, tam=1.4, vel=1.2, sube=1.0, semilla=131),
        LT("LOS MAESTROS LLEGAN A 90", "placa", "sube", .548, .548, .5, tMae - .2, tEor + .1, 46),
        M3("forja_cielo", E_[0] + .002, E_[1] - .040, g0 + .3, tMor, ancho=8.6, giro=72, realce=True), LT("FORJA DEL CIELO", "cartel", "gira", E_[0] + .022, E_[1] + .036, .5, tEor + .5, tKyn, 46), dict(tipo="fuego", puntos=[[E_[0] + .003, E_[1] - .0290, 1.5, 1.6], [E_[0] + .0005, E_[1] - .0275, 1.1, 2.2], [E_[0] + .006, E_[1] - .0275, 1.0, 2.4]], luz=.8, humo=2, chispas=30, op=[[g0 + 1.0, 0], [g0 + 1.4, .8], [tEor + .3, 1], [tMor - .6, 1], [tMor - .2, 0]], semilla=6),
        ar("eorlund", "EORLUND", "HERRERÍA", E_[0] - .050, E_[1], tEor, tHer, "#ffb35a", t1=tKyn + .15, estrella="«te llevan hasta noventa» → el aro de cien marcas de la habilidad se llena alrededor de la cara del maestro y se atasca en 90, contra el rojo → aro_maestro (capa nueva) → principio 2"),
        M3("templo_kynareth", D_[0] + .004, D_[1] - .050, g0 + .7, tMor, ancho=6.4, giro=0, realce=True), ar("danica", "DANICA", "RESTAURACIÓN", D_[0] + .046, D_[1], tDan, tRes, "#ffe07a", t1=tMor - .1),
        DISCO_LOSA(F_[0], F_[1], 3.2, tFal - .2, tCol, brillo="#b98cff", alto=.5), polvo(tFal - .1, .8, poligono=_disco(F_[0], F_[1], 3.2), n=30, trozos=8, tam=1.1, vel=1.0, sube=.9, semilla=133),
        ar("falion", "FALION", "CONJURACIÓN", F_[0], F_[1] + .012, tFal, tCon, "#b98cff", t1=tFar - .25), LT("MORTHAL", "cartel", "gira", F_[0] - .045, F_[1] + .036, .5, tMor - .1, tFar - .9, 52),
        DISCO_LOSA(C_[0] - .004, C_[1] + .006, 3.9, tFar - .9, g1 + 2, brillo="#9fd0ff", alto=.6), dict(M3("colegio_pj_ciudad", C_[0], C_[1], tFar - .9, g1 + 1), escala=.00046, estiraY=1.15, nivel=0, opaco=False, vuelve="el Colegio de Hibernalia, que la voz nombra otra vez"),
        ar("faralda", "FARALDA", "DESTRUCCIÓN", C_[0] - .036, C_[1] + .046, tFar, tDes, "#ff7a5a"), LT("COLEGIO", "runa", "sube", C_[0] + .034, C_[1] + .044, .6, tCol - .1, g1 + 1, 52)]
    cam = [dict(t=g0, u=.555, v=.50, dist=36, incl=54, giro=-22), dict(t=tNov, u=.548, v=.486, sobre=1.2, dist=24, incl=44, giro=-16), dict(t=tHer, u=E_[0] - .006, v=E_[1] - .012, sobre=2.1, dist=17.5, incl=36, giro=-9), dict(t=tKyn, u=D_[0] + .010, v=D_[1] - .014, sobre=2.1, dist=18, incl=36, giro=0),
           dict(t=tRes + .3, u=.565, v=.485, sobre=2.0, dist=20, incl=38, giro=4), dict(t=tMor, u=F_[0], v=F_[1] - .004, sobre=2.1, dist=16, incl=37, giro=-6), dict(t=tCon + .3, u=F_[0] + .004, v=F_[1] - .004, sobre=2.0, dist=17, incl=38, giro=-2), dict(t=tFar + .1, u=C_[0] - .016, v=C_[1] + .026, sobre=1.6, dist=21, incl=40, giro=9), dict(t=tCol + .1, u=C_[0] - .012, v=C_[1] + .022, sobre=1.9, dist=18, incl=38, giro=12), dict(t=g1, u=C_[0] - .010, v=C_[1] + .020, sobre=2.0, dist=19, incl=39, giro=20)]
    toma("at_p6", g0, g1, capas, cam, desenfoque=[[g0, 5], [g0 + .8, 3], [g1, 3]], focoRango=.24, sol=[-34, 36, 32],
         estrella="«te llevan hasta noventa» → medallón de cada maestro en su lugar real con el aro de la habilidad que se llena y se atasca en 90 → aro_maestro (capa nueva) → principio 2")


def _agua(u, v, r, n=40, **k):
    return dict(tipo="agua", poligono=_disco(u, v, r, n), **k)


HUMO = lambda *P, **k: dict(tipo="humo_columna", puntos=[list(p) for p in P], **{**dict(alto=5, capas=10, chispas=8, opMax=.30, color="#4a443e"), **k})
AVES = lambda u, v, r, y, **k: dict(tipo="aves", u=u, v=v, radio=r, alto=y, **{**dict(n=8, tam=.34), **k})
EXTRA_TOMA.update(
    at_gancho=lambda a, b: [dict(tipo="nubes_mapa", op=[[a, .10], [b, .16]], alto=15), HUMO([*U("arbol_somnoliento"), .7, .6], [*U("viento_lugubre"), .7, .6], op=[[a, 0], [a + .6, 1]])],
    at_p14=lambda a, b: [HUMO([.560, .528, .9, 2.4], op=[[a + .5, 0], [a + 1.6, 1]], semilla=4)],
    at_p13a=lambda a, b: [dict(tipo="almas", u=.722, v=.268, dy=.2, t0=W("p13_1", "nada") - .15, t1=b + 1, color="#c9a4ff", radio=1.1, alto=5)],
    at_p11=lambda a, b: [HUMO([U("viento_lugubre")[0] - .004, U("viento_lugubre")[1] - .056, .7, 2.2], op=[[a + .5, 0], [a + 1.5, 1]]), AVES(U("viento_lugubre")[0] + .02, U("viento_lugubre")[1] - .05, 5, 5.2, t0=a, t1=b + 1)],
    at_p8a=lambda a, b: [HUMO([.548, .435, .7, 3.4], brasa=False, chispas=0, op=[[a + .5, 0], [a + 1.5, 1]])],
    at_p12=lambda a, b: [dict(tipo="nubes_mapa", op=[[a, 0], [F("p12_3"), 0], [F("p12_3") + .6, .14], [W("p12_3", "final"), .10], [b, 0]], alto=15)],
    at_p7=lambda a, b: [dict(tipo="nubes_mapa", op=[[a, 0], [F("p7_3") - .3, 0], [F("p7_3") + .5, .12], [b, .05]], alto=15), HUMO([*U("viento_lugubre"), 1.0, .8], [*U("arbol_somnoliento"), 1.0, .8], op=[[W("p7_3", "todo"), 0], [W("p7_3", "todo") + .8, 1]])])


for _f in (at_gancho, at_p14, at_p13a, at_p13b, at_p12, at_p11, at_p10, at_p9, at_p8a, at_p8b, at_p7, at_p6):
    TOMAS[_f.__name__] = _f


def parejas_repetidas():
    vis = {}
    for n in TOMAS:
        p = os.path.join(AQUI, "tomas", n + ".json")
        if os.path.exists(p):
            for c in json.load(open(p, encoding="utf-8"))["capas"]:
                if c["tipo"] == "letrero": vis.setdefault((c["estilo"], c["entrada"]), set()).add(n)
    for q, ns in sorted(vis.items()):
        if len(ns) > 1: print("  pareja letrero repetida", q, sorted(ns))


def main():
    pedidas = sys.argv[1:] or list(TOMAS)
    for n in pedidas:
        TOMAS[n]()
    p = os.path.join(AQUI, "tomas", "_lista.json")
    viejo = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    viejo.update(LISTA)
    viejo = {k: v for k, v in viejo.items() if k in TOMAS}
    json.dump(dict(sorted(viejo.items(), key=lambda kv: kv[1][0])), open(p, "w", encoding="utf-8"), indent=1)
    lista = [{"id": k, "de": a, "a": b, "mp4": f"videos/tes_nivel_mal/atlas/render/{k}.mp4"}
             for k, (a, b) in sorted(viejo.items(), key=lambda kv: kv[1][0])]
    json.dump(lista, open(os.path.join(AQUI, "_lista.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    pv = os.path.join(AQUI, "tomas", "_ventanas.json")
    ven = json.load(open(pv, encoding="utf-8")) if os.path.exists(pv) else {}
    for n in pedidas:
        ven.pop(n, None)
    ven.update(VENTANAS)
    json.dump({k: v for k, v in ven.items() if k in TOMAS}, open(pv, "w", encoding="utf-8"), indent=1)
    parejas_repetidas()
    print("tomas:", ", ".join(f"{k} {a:.1f}-{b:.1f}" for k, (a, b) in LISTA.items()))


if __name__ == "__main__":
    main()
