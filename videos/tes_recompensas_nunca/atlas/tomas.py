# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de tes_recompensas_nunca (16-dic-2026): «15 recompensas de Skyrim que NUNCA debes tomar pronto».
Infraestructura copiada de tes_dialogos_cambian/atlas/tomas.py (helpers W/F/E/U/toma/PAPEL/LOSA/polvo); las FORMAS no (§R58).
Novedad: MODELOS REALES de Skyrim SE (§8.17) para los objetos y lugares (videos/_kit_atlas3d/modelos_tes/, ver PLAN.md).
Todo en SEGUNDOS GLOBALES anclado a las palabras de la voz (../timeline.json); `toma()` lo pasa a local.
Papel = mapa ORIGINAL de Skyrim de UESP ×4 · puntos = coords.json (gamemap UESP + afín local) · losas = comarcas.json.
  PYTHONUTF8=1 python videos/tes_recompensas_nunca/atlas/tomas.py [toma …]  → atlas/tomas/*.json + _lista.json
  python nucleo/atlas3d/turno.py --yo tes_recompensas_nunca "bash videos/tes_recompensas_nunca/atlas/render_lote.sh <toma …>"
Plan y formas: atlas/PLAN.md (y ESTADO.md § Atlas lo escribe el hilo director).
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
PEG = "/videos/tes_recompensas_nunca/pegatinas"
IMG = "/videos/tes_recompensas_nunca/atlas/img"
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
          "riften": [.877, .787], "puente": [.2555, .274], "whiterun": [.544, .515]}        # rev/g_riften.jpg, rev/g_cuatro.jpg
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
          "zoom", "marcha", "focoK", "quema", "tuyo")       # tuyo = contador_hielo (16-dic)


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
            for k in ("t", "t0", "t1"):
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
    R = f"/videos/tes_recompensas_nunca/atlas/diorama/{nombre}"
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
                          t0=tS + .15, t1=tF - .15, entra="sube", decorado=True))
    capas.append(dict(tipo="ambiente", cielo=dict(arriba=cielo[0], abajo=cielo[1], op=[[tS, 0], [tL, 1], [tB, 1], [tF, 0]]),
                      niebla=dict(color=niebla, densidad=[[tS, 0], [tL, densidad], [tB, densidad], [tF, 0]])))
    alto_juego = lambda z: round(ter["zocalo"] + K * EXG * (z - ter["hmin"]), 3)
    return capas, ter, alto_juego


# ======================================================================= at_gancho · intro_0 (0,3-13,2)
# «Si entraste en la casa de Mercer Frey antes del nivel once, tu Desgarradora gélida congela con cinco puntos. Quien esperó al
#  cuarenta y seis congela con treinta. Seis veces más. Para siempre.»
# Riften BROTA con su relieve real, el lago Honrich de agua y la ciudad entera (§R73); la cámara baja a ras hacia la Hacienda
# Bosque de la Grieta (la casa de Mercer). «antes del nivel once» → ★ CONTADOR_HIELO: dos placas de pie sobre la casa, TU NIVEL
# en oro (10) y la ESCARCHA de la Desgarradora; «Desgarradora gélida» → la espada REAL del juego sube con luz azul; «congela con
# cinco» → la escarcha cubre su placa y saltan esquirlas; «esperó al cuarenta y seis» → tu nivel sigue subiendo 10 → 46 y el 5 NO
# se mueve; «treinta» → franja de oro «AL 46: 30 (×6)»; «para siempre» → sello agrietado; vuelve al papel sin corte.
def at_gancho():
    k = "intro_0"
    g0, g1 = 0.0, E(k) + 1.05      # el sello «PARA SIEMPRE» (12,5 s) se ve entero antes de volver al papel
    tEnt, tCas, tAnt, tOnc = W(k, "entraste"), W(k, "casa"), W(k, "antes"), W(k, "once")
    tDes, tCon, tCin = W(k, "desgarradora"), W(k, "congela"), W(k, "cinco")
    tEsp, tCua, tCon2, tTre, tSei, tPar = W(k, "espero"), W(k, "cuarenta"), W(k, "congela", 1), W(k, "treinta"), W(k, "seis", 1), W(k, "para")
    tS, tL = tEnt - .1, tEnt + 1.0
    tB, tF = g1 - 1.0, g1 - .2
    capas, ter, AJ = DIO_CAPAS("riften", tS, tL, tB, tF,
                               [([MT + "aspen01.glb", MT + "aspen03.glb"], 1800, .30, 1.3), (PINOS, 500, .36, 1.3)],
                               agua="#3d6f8f", ciudad="riften_ciudad.glb", cielo=("#4f6f8f", "#cdd6dc"), niebla="#b9c4cc",
                               densidad=.007)
    C = ter["uv"]
    CASA = uv_juego(ter, 175232, -95744)
    YC = AJ(11136)
    capas = [PAPEL(gris=[[g0, .2], [tL, .26], [tF, .2]])] + capas + [
        dict(tipo="letrero", texto="CASA DE MERCER FREY", sub="HACIENDA BOSQUE DE LA GRIETA · RIFTEN", estilo="runa", entrada="escribe",
             u=CASA[0], v=CASA[1], dy=1.08, t0=tCas - .1, t1=tDes - .1, px=64),
        dict(tipo="contador_hielo", u=CASA[0], v=CASA[1], dy=.6, alto=.37, sep=.86, etiqueta="TU NIVEL", nombre="ESCARCHA",
             fijo=5, tuyo=[[tAnt, 10], [tEsp, 10], [tCua + .5, 46]], congela=tCon + .1, grieta=tPar,
             fantasma=["AL 46: 30 · ×6", tTre], t0=tAnt - .05, t1=tB + .2,
             estrella="«antes del nivel once… congela con cinco» → TU NIVEL sigue subiendo en oro mientras la placa de la espada "
                      "se cubre de escarcha y se queda en 5 → contador_hielo (capa nueva) → principio 6"),
        dict(tipo="modelo", gltf=ARMA["escalofrio"], u=CASA[0] - .0004, v=CASA[1] + .0006, escala=.0075, dy=.5, tumba=-90, oculta=SANGRE,
             mancha=False, t0=tDes - .05, t1=tB + .3, giro=25, entra="sube", brillo="#9fd8ff", brilloK=.3),
        dict(tipo="letrero", texto="DESGARRADORA GÉLIDA", estilo="runa", entrada="escribe", u=CASA[0] - .0004, v=CASA[1] + .0006,
             dy=.5, t0=tDes + .1, t1=tCon + 1.4, px=60),
        dict(tipo="luz", u=CASA[0], v=CASA[1], dy=.7, color="#9fd8ff", intensidad=[[tCon, 0], [tCon + .2, 30], [tCon + 1.2, 6], [tB, 6], [tB + .3, 0]],
             dist=2.2, decae=1.5),
        dict(tipo="letrero", texto="QUIEN ESPERÓ AL 46", estilo="oro", entrada="barrido", u=CASA[0], v=CASA[1],
             dy=1.08, t0=tEsp - .05, t1=tPar - .1, px=60),
    ]
    cam = [dict(t=g0, u=C[0] + .01, v=C[1] + .01, dist=9, incl=58, giro=-26),
           dict(t=tEnt + .3, u=C[0] + .004, v=C[1] + .004, dist=7, incl=46, giro=-24),
           dict(t=tCas + .4, u=CASA[0], v=CASA[1], sobre=.7, dist=2.8, incl=22, giro=-22),
           dict(t=tCon, u=CASA[0], v=CASA[1], sobre=.62, dist=2.15, incl=23, giro=-17),
           dict(t=tTre, u=CASA[0], v=CASA[1], sobre=.7, dist=2.05, incl=22, giro=-11),
           dict(t=tB, u=CASA[0], v=CASA[1], sobre=.7, dist=2.25, incl=24, giro=-8),
           dict(t=g1, u=C[0], v=C[1], dist=14, incl=52, giro=-4)]
    toma("at_gancho", g0, g1, capas, cam, desenfoque=[[g0, 9], [tEnt + .6, 2.5], [g1 - .6, 2.5], [g1, 7]], focoRango=.14,
         fondo="#2a241c", ambientacion=True, sol=[-70, 34, -45],
         estrella="«antes del nivel once… congela con cinco» → TU NIVEL sube en oro y la escarcha congela la placa de la espada en 5 "
                  "→ contador_hielo (capa nueva) → principio 6")


TOMAS["at_gancho"] = at_gancho



# ======================================================================= at_p14 · p14_3 + p14_4 (111,9-131,8)
# p14_3 «Y la de la Grieta, directamente, nunca llega: el juego te da un arma cualquiera, sin nombre. Te hacen thane en Riften, y
#        te pagan en negro.»
# p14_4 «Hugo nos preguntó por qué no lo marcamos en el mapa del juego. Hugo, aquí tienes las nueve comarcas, cada una con su arma.
#        Menos la que se perdió por el camino en Riften.»  (PROMESA visual a Hugo: las 9 comarcas EN EL MAPA DEL JUEGO)
# «nunca llega» → la Grieta sube y en Riften brota un pedestal VACÍO: silueta negra de arma + «?» + «SIN NOMBRE» en rojo;
# «te pagan en negro» → la silueta se queda negra; «mapa del juego» → las 9 comarcas se marcan (losas bajas con glow);
# «las nueve comarcas, cada una con su arma» → ★ ARMERÍA: en cada capital brota un pedestal y cae su arma REAL del juego, con el
# nombre de la comarca; «menos la que se perdió… en Riften» → la cámara vuelve al pedestal vacío.
ARMERIA = [("falkreath", "falkreath", "FALKREATH", "espada_acero"), ("haafingar", "solitude", "HAAFINGAR", "espada_ebano"),
           ("pale", "dawnstar", "EL PÁLIDO", "espada_hierro"), ("winterhold", "winterhold", "HIBERNALIA", "espada_daedrica"),
           ("whiterun", "whiterun", "CARRERA BLANCA", "hacha_2_acero"), ("hjaalmarch", "morthal", "MARCA DE HJAAL", "espada_acero"),
           ("eastmarch", "windhelm", "MARCA ORIENTAL", "hacha_7_ebano"), ("reach", "markarth", "LA CUENCA", "espada_daedrica")]


def at_p14():
    k3, k4 = "p14_3", "p14_4"
    g0, g1 = W(k3, "nunca") - .05, E(k4) - .25
    tNun, tCua, tSin, tRif, tNeg = W(k3, "nunca"), W(k3, "cualquiera"), W(k3, "sin"), W(k3, "riften"), W(k3, "negro")
    tHug, tMap, tNue, tArm, tMen, tPer = W(k4, "hugo"), W(k4, "marcamos"), W(k4, "nueve"), W(k4, "arma"), W(k4, "menos"), W(k4, "perdio")
    rif = U("riften")
    items = [dict(u=rif[0], v=rif[1] - .004, t=tNun + .1, nombre="SIN NOMBRE", gltf=MT + "espada_acero.glb", escala=.055,
                  oculta=SANGRE, vacio=True)]
    # 16-dic (coordinador): las armas salen de OESTE a ESTE mientras la cámara recorre el mapa (antes salían todas en 2 s en
    # una vista lejana y no se veía ninguna)
    orden = sorted(ARMERIA, key=lambda a: U(a[1])[0])
    ta0, ta1 = tMap + .2, tArm + .6
    paso = (ta1 - ta0) / len(orden)
    for i, (com, cap, nom, glb) in enumerate(orden):
        u, v = U(cap)
        items.append(dict(u=u, v=v, t=round(ta0 + i * paso, 3), nombre=nom, gltf=MT + glb + ".glb", escala=.055, oculta=SANGRE,
                          giro=30 * i, tam=3.6, rotulo=.5))
    marca = [LOSA(com, [[tMap - .2, 0], [tMap + .5, .5], [g1 - .6, .5], [g1, .3]], [[tMap - .3, 0], [tMap + .1, 1]],
                  [[tMap - .3, 0], [tMap - .2, 1]], brillo="#ffd98a", brilloAncho=1.6) for com, *_ in ARMERIA]
    capas = [PAPEL(gris=[[g0, .22], [tHug, .18], [g1, .2]]),
             LOSA("rift", [[g0, 0], [tNun + .5, 1.2], [tHug, 1.2], [tMap + .5, .5], [g1, .5]], [[g0, 0], [tNun, 1]],
                  [[g0, 0], [g0 + .1, 1]], brillo="#ff6a4a", brilloAncho=2.0, centro=rif),
             polvo(tNun + .1, .8, poligono=COM["rift"], n=40, trozos=10, tam=1.4, vel=1.2, sube=1.1, semilla=41),
             dict(tipo="armeria_comarcas", items=items, alto=7.0, pedestal=1.0, brillo=.95, t1=g1 + 1,
                  estrella="«las nueve comarcas, cada una con su arma» → en cada capital brota un pedestal y cae el arma REAL del "
                           "juego con el nombre de su comarca; la Grieta, pedestal vacío con «?» → armeria_comarcas (capa nueva) → principio 1"),
             dict(tipo="letrero", texto="UN ARMA CUALQUIERA", estilo="cinta", entrada="rebote",
                  u=rif[0] - .05, v=rif[1] + .02, dy=4.5, t0=tCua - .2, t1=tRif - .4, px=56),
             dict(tipo="letrero", texto="THANE DE RIFTEN", sub="TU ARMA: NINGUNA", estilo="cinta", entrada="rebote",
                  u=rif[0] + .055, v=rif[1] + .03, dy=4.5, t0=tRif - .3, t1=tHug - .2, px=56),
             polvo(tNeg - .05, 1.0, poligono=_disco(rif[0], rif[1] - .004, 4), n=60, trozos=0, tam=1.6, vel=1.0, sube=1.6,
                   color="#0c0a08", semilla=43),
             ] + marca
    cam = [dict(t=g0, u=rif[0] - .01, v=rif[1] - .03, sobre=4, dist=46, incl=52, giro=14),
           dict(t=tSin, u=rif[0] - .005, v=rif[1] - .02, sobre=5, dist=36, incl=46, giro=18),
           dict(t=tNeg + .3, u=rif[0], v=rif[1] - .02, sobre=5, dist=33, incl=45, giro=20),
           dict(t=tMap + .4, u=.46, v=.47, sobre=4, dist=108, incl=62, giro=4),
           dict(t=tArm + .6, u=.50, v=.455, sobre=4, dist=110, incl=63, giro=0),
           dict(t=tPer + .1, u=.50, v=.455, sobre=4, dist=113, incl=63, giro=2),
           dict(t=g1, u=.50, v=.46, sobre=4, dist=112, incl=63, giro=3)]
    toma("at_p14", g0, g1, capas, cam, desenfoque=[[g0, 7], [g0 + .7, 3], [g1, 3]], focoRango=.22,
         estrella="«las nueve comarcas, cada una con su arma» → pedestal y arma REAL del juego en cada capital; la Grieta, vacía "
                  "→ armeria_comarcas (capa nueva) → principio 1")


TOMAS["at_p14"] = at_p14


# ======================================================================= at_p13 · p13_1 + p13_2 (137,0-155,4)
# p13_1 «Es de las primeras recompensas del juego: después de tu primer dragón, Balgruuf te nombra thane y te la regala.»
# p13_2 «Pero el hacha también va por tu nivel. A esa altura del juego, lo normal es hierro o acero: lo daédrico no aparece hasta
#        el nivel cuarenta y siete.»
# «primeras recompensas» → Carrera Blanca BROTA con su relieve real y la ciudad entera (Cuenca del Dragón arriba); «Balgruuf» →
# su CARA en medallón sobre la Cuenca del Dragón; «te la regala» → rótulo del Hacha; «va por tu nivel» → ★ ESCALERA DE NIVELES:
# ocho peldaños de piedra con las ocho hachas REALES del juego (hierro 1 … daédrica 47); «hierro o acero» → la ficha de oro TU
# NIVEL salta y se queda en el acero (los de arriba se apagan); «daédrico… cuarenta y siete» → el último peldaño late en rojo.
def at_p13():
    k1, k2 = "p13_1", "p13_2"
    g0, g1 = W(k1, "es") - .05, E(k2) + .8
    tRec, tDra, tBal, tReg = W(k1, "recompensas"), W(k1, "dragon"), W(k1, "balgruuf"), W(k1, "regala")
    tPer, tNiv, tHie, tAce, tDae, tCua = W(k2, "pero"), W(k2, "nivel"), W(k2, "hierro"), W(k2, "acero"), W(k2, "daedrico"), W(k2, "cuarenta")
    tS, tL = tRec - .2, tRec + .9
    tB, tF = tAce + .9, tAce + 1.7               # ≤ 14 s de 3D grande: la ciudad se hunde y la escalera queda en el papel
    capas, ter, AJ = DIO_CAPAS("whiterun", tS, tL, tB, tF,
                               [([MT + "arbusto_tundra.glb", MT + "matorral.glb"], 700, .12, 1.0), (PINOS, 120, .3, 1.2)],
                               ciudad="whiterun_rn_ciudad.glb", cielo=("#5f7f9c", "#d9dfe2"), niebla="#c2ccd2", densidad=.006)
    C = ter["uv"]
    DR = uv_juego(ter, 26872, 209)
    E0 = [C[0], round(C[1] + .028, 5)]                       # la escalera: en el papel, al pie de la ciudad (sur)
    hachas = [dict(nivel=nv, gltf=HACHA[nv], t=round(tPer + i * (tHie - .5 - tPer) / 8, 3)) for i, (nv, m) in enumerate(HACHAS)]
    capas = [PAPEL(gris=[[g0, .2], [tL, .24], [tF, .2]])] + capas + [
        dict(tipo="cara_medalla", u=DR[0], v=DR[1] + .01, dy=.55, alto=1.3, imagen=CARA("balgruuf"), nombre="BALGRUUF",
             t0=tBal - .1, t1=tReg - .3),
        dict(tipo="letrero", texto="HACHA DE CARRERA BLANCA", sub="REGALO DEL JARL AL NUEVO THANE", estilo="cinta", entrada="clavo",
             u=E0[0], v=E0[1] - .004, dy=.85, t0=tReg - .15, t1=tHie - .2, px=56),
        dict(tipo="escalera_niveles", u=E0[0], v=E0[1], giro=0, paso=.34, subida=.075, escala=.011, oculta=SANGRE, items=hachas,
             ficha=dict(texto="TU NIVEL", para=1, t0=tHie - .7, t1=tAce + .15), rojo=7, t1=g1 + 1,
             estrella="«va por tu nivel… hierro o acero… daédrico hasta el cuarenta y siete» → escalera de 8 peldaños con las 8 hachas "
                      "REALES y la ficha TU NIVEL que se queda en el acero; el 47, en rojo → escalera_niveles (capa nueva) → principio 3"),
        dict(tipo="luz", u=E0[0] + .017, v=E0[1], dy=.9, color="#ff4a30", t0=tDae - .2,
             intensidad=[[tDae - .2, 0], [tDae + .2, 26], [g1 - .2, 18], [g1, 0]], dist=2.5, decae=1.4),
        dict(tipo="letrero", texto="DAÉDRICA: NIVEL 47", estilo="cinta", entrada="clavo", u=E0[0] + .012, v=E0[1] - .003,
             dy=.75, t0=tCua - .1, t1=g1 + 1, px=56),
    ]
    cam = [dict(t=g0, u=C[0], v=C[1] + .02, dist=12, incl=56, giro=18),
           dict(t=tRec + .6, u=C[0], v=C[1] + .01, dist=6.5, incl=34, giro=12),
           dict(t=tBal + .3, u=DR[0], v=DR[1] + .01, sobre=1.0, dist=5.6, incl=24, giro=6),
           dict(t=tPer + .3, u=E0[0], v=E0[1], sobre=.45, dist=4.2, incl=20, giro=-4),
           dict(t=tAce + .2, u=E0[0] - .006, v=E0[1], sobre=.4, dist=3.2, incl=17, giro=-10),
           dict(t=tAce + 1.1, u=E0[0], v=E0[1], sobre=.45, dist=4.0, incl=30, giro=-12),
           dict(t=tCua, u=E0[0] + .002, v=E0[1], sobre=.35, dist=4.4, incl=38, giro=-14),
           dict(t=g1, u=C[0], v=C[1] + .02, dist=11, incl=50, giro=-6)]
    toma("at_p13", g0, g1, capas, cam, desenfoque=[[g0, 8], [tRec + .7, 2.5], [g1 - .5, 2.5], [g1, 6]], focoRango=.32,
         fondo="#2a241c", ambientacion=True, sol=[-60, 36, -40],
         estrella="«va por tu nivel… hierro o acero… daédrico hasta el 47» → escalera de las 8 hachas REALES con la ficha TU NIVEL "
                  "parada en el acero → escalera_niveles (capa nueva) → principio 3")


TOMAS["at_p13"] = at_p13


# ======================================================================= at_intro2 · intro_2 + intro_3 (21,8-39,9)
# intro_2 «Hoy, quince recompensas de Skyrim que nunca debes tomar pronto: cuándo se fijan, qué pierdes, y a qué nivel conviene ir
#          por ellas.»
# intro_3 «Y quédate hasta el número uno: hay una misión del Colegio de Magos que te arruina dos armas que todavía ni has visto.»
# «quince recompensas» → ★ ETIQUETAS: cuenta atrás de 15 etiquetas colgadas de un hilo sobre el lugar de cada recompensa (15 → 1),
# con «?»; «a qué nivel conviene» → se voltean y enseñan el nivel al que conviene ir (verde); la del n.º 1 se queda en «?»;
# «Colegio de Magos» → rótulo en Hibernalia; «dos armas que ni has visto» → dos SILUETAS negras de armas del juego en dos
# mazmorras lejanas, atadas al Colegio por hilos rojos (sin destripar el n.º 1).
QUINCE = [(15, "riften", (-.012, .012), "AZAR"), (14, "falkreath", (0, 0), "47"), (13, "dragonsreach", (0, 0), "47"),
          (12, "solitude", (0, 0), "40"), (11, "skyhaven", (0, 0), "46"), (10, None, (.935, .115), "60"), (9, "frostmere", (0, 0), "27"),
          (8, "winterhold", (-.02, .01), "36"), (7, "nightingale_hall", (.004, .02), "32"), (6, "irkngthand", (0, 0), "46"),
          (5, "geirmund", (0, 0), "36"), (4, "winterhold", (.02, -.012), "25"), (3, "riftweald", (.02, -.012), "46"),
          (2, "folgunthur", (0, 0), "36"), (1, "saarthal", (0, 0), None)]


def at_intro2():
    k2, k3 = "intro_2", "intro_3"
    g0, g1 = F(k2) - .05, E(k3) + .3
    tQui, tCua, tFij, tPie, tNiv = W(k2, "quince"), W(k2, "cuando"), W(k2, "fijan"), W(k2, "pierdes"), W(k2, "nivel")
    tUno, tCol, tArr, tDos, tVis = W(k3, "uno"), W(k3, "colegio"), W(k3, "arruina"), W(k3, "dos"), W(k3, "visto")
    items = []
    for i, (n, lug, off, nv) in enumerate(QUINCE):
        u, v = (U(lug)[0] + off[0], U(lug)[1] + off[1]) if lug else off
        items.append(dict(u=round(u, 4), v=round(v, 4), num=n, nivel=nv, t=round(tQui + i * (tCua - .2 - tQui) / 15, 3)))
    items[-1]["nivel"] = None
    for it in items:
        if it["nivel"] is None:
            it.pop("nivel")
    col, fol, gei, saa = U("winterhold"), U("folgunthur"), U("geirmund"), U("saarthal")
    capas = [PAPEL(gris=[[g0, .24], [tUno, .2], [g1, .22]]),
             dict(tipo="etiquetas_nivel", items=items, revela=tNiv - .1, alto=8.0, largo=4.0, t1=tCol + .6,
                  estrella="«quince recompensas… a qué nivel conviene» → 15 etiquetas colgadas caen en cuenta atrás sobre su lugar y se "
                           "voltean con el nivel al que conviene ir → etiquetas_nivel (capa nueva) → principio 4"),
             LOSA("winterhold", [[tCol - .4, 0], [tCol + .5, 1.4], [g1 - .5, 1.4], [g1, .8]], [[tCol - .5, 0], [tCol, 1]],
                  [[tCol - .5, 0], [tCol - .4, 1]], brillo="#9fd8ff", brilloAncho=2.0, centro=col),
             polvo(tCol - .3, .8, poligono=COM["winterhold"], n=40, trozos=10, tam=1.4, vel=1.2, sube=1.1, semilla=51),
             dict(tipo="letrero", texto="COLEGIO DE MAGOS", sub="HIBERNALIA", estilo="tinta", entrada="sube", u=col[0] + .01,
                  v=col[1] - .02, dy=4.0, t0=tCol - .1, t1=g1 + 1, px=56),
             dict(tipo="modelo", gltf=MT + "obj_espada_antigua.glb", u=fol[0], v=fol[1], escala=.06, tumba=-90, dy=.3, silueta=True,
                  mancha=False, t0=tDos - .05, t1=g1 + 1, giro=20, entra="sube"),
             dict(tipo="modelo", gltf=MT + "obj_arco_negro_gauldur.glb", u=gei[0], v=gei[1], escala=.06, tumba=-90, dy=.3, silueta=True,
                  mancha=False, t0=tDos + .3, t1=g1 + 1, giro=-20, entra="sube"),
             dict(tipo="ruta", ruta=[col, [(col[0] + fol[0]) / 2, (col[1] + fol[1]) / 2 - .05], fol], t0=tArr - .1, dur=.9, color="#a3201a",
                  borde="#f1e4c0", ancho=1.0, guion=1.1, hueco=.5, punta=True, puntaColor="#ffb4a8", op=[[tArr, 1], [g1, 1]]),
             dict(tipo="ruta", ruta=[col, [(col[0] + gei[0]) / 2 + .04, (col[1] + gei[1]) / 2], gei], t0=tArr + .1, dur=1.1, color="#a3201a",
                  borde="#f1e4c0", ancho=1.0, guion=1.1, hueco=.5, punta=True, puntaColor="#ffb4a8", op=[[tArr, 1], [g1, 1]]),
             ]
    cam = [dict(t=g0, u=.53, v=.45, sobre=6, dist=108, incl=60, giro=-6),
           dict(t=tCua, u=.55, v=.45, sobre=6, dist=102, incl=58, giro=-2),
           dict(t=tNiv + .8, u=.56, v=.44, sobre=6, dist=98, incl=57, giro=3),
           dict(t=tUno + .2, u=saa[0] + .02, v=saa[1] + .06, dist=62, incl=55, giro=8),
           dict(t=tCol + .4, u=col[0] - .03, v=col[1] + .1, dist=70, incl=54, giro=12),
           dict(t=g1, u=(fol[0] + gei[0]) / 2 + .05, v=(col[1] + gei[1]) / 2 + .04, dist=104, incl=58, giro=10)]
    toma("at_intro2", g0, g1, capas, cam, desenfoque=[[g0, 6], [g0 + .7, 3], [g1, 3]], focoRango=.24, ambientacion=True, sol=[-70, 34, -45],
         estrella="«quince recompensas… a qué nivel conviene» → 15 etiquetas colgadas en cuenta atrás que se voltean con su nivel "
                  "→ etiquetas_nivel (capa nueva) → principio 4")


TOMAS["at_intro2"] = at_intro2


# ======================================================================= at_p15 · p15_1 + p15_2 (48,0-65,4)
# p15_1 «Cuando llegas a jefe del Gremio de Ladrones, Brynjolf te regala este amuleto. Hay siete versiones: la peor mejora el
#        habla un cinco por ciento; la mejor, un treinta y cinco.»
# p15_2 «Y aquí no manda tu nivel. Es puro azar, igual de probable a nivel diez que a nivel ochenta.»
# «Brynjolf» → su cara en Riften; «este amuleto» → el Amuleto de la articulación REAL sube girando; «siete versiones» → ★
# TRAGAPERRAS: rodillo con las 7 versiones; «la peor… cinco» → frena en 5 % (rojo); «la mejor… treinta y cinco» → salta al 35 %
# (oro); «no manda tu nivel» → rótulo; «puro azar» → el rodillo gira a lo loco; «nivel diez… nivel ochenta» → dos fichas
# «NV 10: 1 DE 7» y «NV 80: 1 DE 7».
def at_p15():
    k1, k2 = "p15_1", "p15_2"
    g0, g1 = W(k1, "brynjolf") - .3, E(k2) + .4
    tBry, tAmu, tSie, tPeo, tCin, tMej, tTre = W(k1, "brynjolf"), W(k1, "amuleto"), W(k1, "siete"), W(k1, "peor"), W(k1, "cinco"), W(k1, "mejor"), W(k1, "treinta")
    tNo, tAza, tDie, tOch = W(k2, "no"), W(k2, "azar"), W(k2, "diez"), W(k2, "ochenta")
    rif = U("riften")
    cis = [rif[0] - .004, rif[1] + .006]
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]]),
             LOSA("rift", [[g0, 0], [g0 + .8, 1.1], [g1 - .5, 1.1], [g1, .6]], [[g0, 0], [g0 + .3, 1]], [[g0, 0], [g0 + .1, 1]],
                  brillo="#e2b54a", brilloAncho=2.0, centro=rif),
             polvo(g0 + .1, .8, poligono=COM["rift"], n=40, trozos=10, tam=1.4, vel=1.2, sube=1.1, semilla=61),
             dict(tipo="cara_medalla", u=cis[0] - .05, v=cis[1] + .005, dy=1.5, alto=6.0, imagen=CARA("brynjolf"), nombre="BRYNJOLF",
                  t0=tBry - .05, t1=tNo - .2),
             dict(tipo="modelo", gltf=MT + "obj_amuleto_articulacion.glb", u=cis[0] - .025, v=cis[1] + .042, ancho=8.0, dy=2.5, tumba=-90, opaco=True,
                  mancha=False, t0=tAmu - .1, t1=g1 + 1, giro=10, entra="sube", vuela=[.25, 2.0], brillo="#ffcf6a", brilloK=.9),
             dict(tipo="luz", u=cis[0] - .025, v=cis[1] + .042, dy=6, color="#ffe2a0", intensidad=[[tAmu - .2, 0], [tAmu + .4, 35], [g1, 25]], dist=14, decae=1.4),
             dict(tipo="tragaperras", u=cis[0] + .03, v=cis[1] + .01, dy=.6, alto=9.5, titulo="AMULETO · HABLA",
                  valores=["5 %", "10 %", "15 %", "20 %", "25 %", "30 %", "35 %"], paradas=[[tCin + .3, 0], [tTre + .4, 6]],
                  rapido=[[tAza - .3, tDie - .3]], marcas=[dict(texto="NV 10: 1 DE 7", t=tDie - .1), dict(texto="NV 80: 1 DE 7", t=tOch - .1)],
                  t0=tSie - .1, t1=g1 + 1,
                  estrella="«siete versiones… puro azar» → rodillo de tragaperras con las 7 versiones que frena en 5 % y en 35 % y gira "
                           "a lo loco; mismas fichas a nivel 10 y 80 → tragaperras (capa nueva) → principio 6"),
             dict(tipo="letrero", texto="AQUÍ TU NIVEL NO CUENTA", estilo="cinta", entrada="zoom", u=cis[0] + .03, v=cis[1] + .03,
                  dy=1.0, t0=tNo - .1, t1=tAza + .6, px=56),
             ]
    cam = [dict(t=g0, u=cis[0] - .01, v=cis[1] + .02, sobre=4, dist=40, incl=50, giro=-16),
           dict(t=tSie + .3, u=cis[0] + .005, v=cis[1] + .015, sobre=5.5, dist=40, incl=46, giro=-10),
           dict(t=tNo, u=cis[0] + .012, v=cis[1] + .015, sobre=5.5, dist=38, incl=46, giro=-4),
           dict(t=g1, u=cis[0] + .016, v=cis[1] + .015, sobre=5.5, dist=37, incl=45, giro=2)]
    toma("at_p15", g0, g1, capas, cam, desenfoque=[[g0, 7], [g0 + .7, 3], [g1, 3]], focoRango=.2, ambientacion=True, sol=[-70, 34, -45],
         estrella="«siete versiones… puro azar» → rodillo de tragaperras con las 7 versiones (5 % … 35 %) → tragaperras (capa nueva) "
                  "→ principio 6")


TOMAS["at_p15"] = at_p15


# ======================================================================= at_p12 · p12_1 (cola) + p12_2 + p12_3 (202,9-222,3)
# p12_2 «A nivel bajo, diez por ciento de resistencia a la magia. A partir del nivel cuarenta, treinta. El triple.»
# p12_3 «Y entre el treinta y dos y el treinta y nueve, el escudo es idéntico al del tramo anterior. Si llegas en ese tramo,
#        esperar no te dio nada.»
# «te da el escudo» → Falk (cara) en Soledad; «diez… treinta» → ★ COLUMNAS de piedra, una por tramo (10-15-20-20-30 %, UESP);
# «el triple» → la de 30 en oro; «idéntico al del tramo anterior» → las dos de 20 se JUNTAN en una columna doble azul con «=»;
# «esperar no te dio nada» → rótulo «ESPERAR: +0».
def at_p12():
    k1, k2, k3 = "p12_1", "p12_2", "p12_3"
    g0, g1 = W(k1, "da") - .5, E(k3) + .3
    tEsc, tDie, tRes, tMag, tPar, tCua, tTri = W(k1, "escudo"), W(k2, "diez"), W(k2, "resistencia"), W(k2, "magia"), W(k2, "partir"), W(k2, "cuarenta"), W(k2, "triple")
    tTre, tIde, tEsp = W(k3, "treinta"), W(k3, "identico"), W(k3, "esperar")
    sol = U("solitude")
    C = [sol[0] + .012, sol[1] + .045]
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]]),
             LOSA("haafingar", [[g0, 0], [g0 + .8, 1.1], [g1 - .5, 1.1], [g1, .6]], [[g0, 0], [g0 + .3, 1]], [[g0, 0], [g0 + .1, 1]],
                  brillo="#9fd8ff", brilloAncho=2.0, centro=sol),
             polvo(g0 + .1, .8, poligono=COM["haafingar"], n=40, trozos=10, tam=1.4, vel=1.2, sube=1.1, semilla=71),
             dict(tipo="cara_medalla", u=sol[0] - .01, v=sol[1] + .045, dy=1.0, alto=7.0, imagen=CARA("falk"), nombre="FALK BARBA DE FUEGO",
                  aro="#7fc8ff", t0=g0 + .05, t1=tDie - .2),
             dict(tipo="cara_medalla", u=sol[0] + .065, v=sol[1] + .045, dy=1.0, alto=8.0, imagen="/videos/tes_recompensas_nunca/pegatinas/escudo_soledad.png",
                  aro="#e2b54a", t0=tEsc - .25, t1=tDie - .2),
             dict(tipo="letrero", texto="ESCUDO DE SOLEDAD", sub="RESISTENCIA A LA MAGIA", estilo="cartel", entrada="sube",
                  u=C[0] - .005, v=C[1] + .03, dy=2.0, t0=tEsc - .2, t1=tDie + .3, px=60),
             dict(tipo="tramos_gemelos", u=C[0], v=C[1], giro=0, paso=3.0, escala=.3,
                  items=[dict(tramo="1-17", valor=10, texto="10 %", t=tDie - .1), dict(tramo="18-24", valor=15, texto="15 %", t=tRes),
                         dict(tramo="25-31", valor=20, texto="20 %", t=tMag - .1), dict(tramo="32-39", valor=20, texto="20 %", t=tPar - .2),
                         dict(tramo="40+", valor=30, texto="30 %", t=tCua)],
                  gemelas=[2, 3], funde=tIde - .2, lema="IDÉNTICOS", oro=[4, tTri - .1], t1=g1 + 1,
                  estrella="«diez… treinta… del 32 al 39 idéntico al tramo anterior» → columnas de piedra por tramo; las dos de 20 % "
                           "se juntan en una columna doble con «=» → tramos_gemelos (capa nueva) → principio 5"),
             dict(tipo="letrero", texto="ESPERAR: +0", estilo="cartel", entrada="sube", u=C[0] - .005, v=C[1] + .058, dy=.8,
                  t0=tEsp - .1, t1=g1 + 1, px=64),
             ]
    cam = [dict(t=g0, u=sol[0], v=sol[1] + .03, sobre=3, dist=40, incl=50, giro=-20),
           dict(t=tDie + .4, u=C[0], v=C[1], sobre=3.5, dist=30, incl=40, giro=-12),
           dict(t=tTri, u=C[0] + .004, v=C[1], sobre=3.5, dist=28, incl=38, giro=-6),
           dict(t=tIde + .6, u=C[0] + .002, v=C[1], sobre=3.0, dist=24, incl=36, giro=4),
           dict(t=g1, u=C[0], v=C[1] - .005, sobre=3.5, dist=30, incl=42, giro=10)]
    toma("at_p12", g0, g1, capas, cam, desenfoque=[[g0, 7], [g0 + .7, 3], [g1, 3]], focoRango=.24, ambientacion=True, sol=[-70, 34, -45],
         estrella="«del 32 al 39 idéntico al tramo anterior» → columnas por tramo; las dos de 20 % se funden con «=» → tramos_gemelos "
                  "(capa nueva) → principio 5")


TOMAS["at_p12"] = at_p12


# ======================================================================= at_p11 · p11_1 (cola) + p11_2 (251,4-270,5)
# p11_1 «…la historia principal te lleva al templo en El muro de Alduin.»
# p11_2 «La katana se fija la primera vez que entras. Contra dragones, veinte puntos extra antes del nivel diecinueve. Cuarenta
#        desde el cuarenta y seis. Contra todo lo demás, diez de descarga, en cualquier nivel.»
# Refugio Celestial en la Cuenca; la KATANA real (Azote de dragones) de pie; ★ COLMILLO de dragón que hace de medidor: se llena
# de rojo hasta +20, el fantasma de oro marca el +40 del nivel 46, y abajo la placa azul fija «DESCARGA +10 · SIEMPRE».
def at_p11():
    k1, k2 = "p11_1", "p11_2"
    g0, g1 = W(k1, "historia") - .3, E(k2) + .4
    tMur, tKat, tFij, tVei, tCua, tCon, tDes = W(k1, "muro"), W(k2, "katana"), W(k2, "fija"), W(k2, "veinte"), W(k2, "cuarenta"), W(k2, "contra", 1), W(k2, "descarga")
    tDra = W(k2, "dragones")
    sky = U("skyhaven")
    C = [sky[0] + .02, sky[1] + .02]
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]]),
             LOSA("reach", [[g0, 0], [g0 + .8, 1.1], [g1 - .5, 1.1], [g1, .6]], [[g0, 0], [g0 + .3, 1]], [[g0, 0], [g0 + .1, 1]],
                  brillo="#ff8a5a", brilloAncho=2.0, centro=sky),
             polvo(g0 + .1, .8, poligono=COM["reach"], n=40, trozos=10, tam=1.4, vel=1.2, sube=1.1, semilla=81),
             dict(tipo="letrero", texto="TEMPLO DE REFUGIO CELESTIAL", sub="EL MURO DE ALDUIN", estilo="oro", entrada="sube",
                  u=sky[0], v=sky[1] + .03, dy=2.0, t0=g0 + .2, t1=tFij - .3, px=58),
             dict(tipo="modelo", gltf=MT + "obj_azote_dragones.glb", u=sky[0] - .03, v=sky[1] + .02, escala=.13, dy=.8, tumba=-90, opaco=True,
                  mancha=False, t0=tKat - .15, t1=g1 + 1, giro=8, entra="sube", brillo="#ffd2b0", brilloK=.45),
             dict(tipo="luz", u=sky[0] - .03, v=sky[1] + .02, dy=6, color="#ffe0c0", intensidad=[[tKat - .2, 0], [tKat + .4, 40], [g1, 30]], dist=14, decae=1.4),
             dict(tipo="letrero", texto="SE FIJA AL ENTRAR", estilo="oro", entrada="sube", u=sky[0], v=sky[1] + .03,
                  dy=2.0, t0=tFij - .1, t1=tVei - .3, px=60),
             dict(tipo="colmillo_medidor", u=C[0], v=C[1], dy=.4, alto=10.5, max=40, titulo="VS. DRAGONES",
                  llena=[[tVei - .1, 0], [tVei + .6, 20]], marcas=[dict(valor=20), dict(valor=40)],
                  fantasma=[40, tCua - .1, "NV 46: +40"], fijo=["DESCARGA +10 · SIEMPRE", tDes - .4], t0=tVei - .5, t1=g1 + 1,
                  estrella="«contra dragones, veinte… cuarenta desde el 46… diez de descarga en cualquier nivel» → colmillo de dragón "
                           "que se llena hasta +20 con el +40 fantasma y la placa fija de la descarga → colmillo_medidor (capa nueva) → principio 2"),
             dict(tipo="luz", u=C[0], v=C[1], dy=3, color="#ff5a3a", intensidad=[[tVei - .2, 0], [tVei + .5, 30], [g1, 22]], dist=12, decae=1.4),
             dict(tipo="modelo", gltf=MT + "dragon_aleteo.glb", u=C[0] - .045, v=C[1] - .02, alto=3.5, dy=[[tDra - .3, 9], [tDra + 2.5, 7]],
                  mancha=False, t0=tDra - .3, t1=g1 + 1, giro=-120, entra="escala", vuela=[.4, 2.4]),
             ]
    cam = [dict(t=g0, u=sky[0], v=sky[1] + .03, sobre=3, dist=42, incl=54, giro=22),
           dict(t=tKat + .3, u=sky[0] - .02, v=sky[1] + .02, sobre=5, dist=30, incl=40, giro=14),
           dict(t=tVei + .4, u=C[0] - .015, v=C[1], sobre=8, dist=32, incl=38, giro=8),
           dict(t=tCon, u=C[0] - .012, v=C[1], sobre=8, dist=30, incl=36, giro=2),
           dict(t=g1, u=C[0] - .01, v=C[1], sobre=8, dist=29, incl=38, giro=-2)]
    toma("at_p11", g0, g1, capas, cam, desenfoque=[[g0, 7], [g0 + .7, 3], [g1, 3]], focoRango=.24, ambientacion=True, sol=[-70, 34, -45],
         estrella="«veinte… cuarenta desde el 46… diez de descarga siempre» → colmillo de dragón que se llena de rojo → colmillo_medidor "
                  "(capa nueva) → principio 2")


TOMAS["at_p11"] = at_p11


# ======================================================================= at_p10 · p10_1 + p10_2 (inicio) (322,2-340,7)
# p10_1 «Al final de Dragonborn, matas a Miraak en Apocrypha. Su espada y su máscara son niveladas, con tres tramos: hasta el 44,
#        del 45 al 59, y del 60 en adelante.»  p10_2 «La máscara es la única de sacerdote dragón que cambia con tu nivel…»
# Ruta de Ventalia al mar → Solstheim (fuera del mapa: rótulo); la ESPADA y la MÁSCARA reales de Miraak; ★ RELOJ de piedra de
# tres sectores tumbado en el mar: cada tramo se enciende con su número y la aguja va saltando.
def at_p10():
    k1, k2 = "p10_1", "p10_2"
    g0, g1 = F(k1) - .15, min(W(k2, "nivel") + .9, 340.8)
    tDra, tMir, tApo, tEsp, tMas, tTre, tHas, tCu2, tSes = W(k1, "dragonborn"), W(k1, "miraak"), W(k1, "apocrypha"), W(k1, "espada"), W(k1, "mascara"), W(k1, "tres"), W(k1, "hasta"), W(k1, "cuarenta", 1), W(k1, "sesenta")
    tUni = W(k2, "unica")
    wh = U("windhelm")
    SOL = [.885, .245]
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]]),
             dict(tipo="ruta", ruta=[wh, [wh[0] + .05, wh[1] - .07], [SOL[0] - .045, SOL[1] + .03]], t0=g0 + .2, dur=1.4, color="#5a2a7a", borde="#f1e4c0", ancho=.45,
                  guion=1.2, hueco=.5, punta=True, puntaColor="#d6b4ff", op=[[g0, 1], [tTre - .6, 1], [tTre, 0]]),
             dict(tipo="letrero", texto="SOLSTHEIM · APOCRYPHA", sub="DRAGONBORN", estilo="pergamino", entrada="zoom", u=SOL[0],
                  v=SOL[1] + .055, dy=2.0, t0=tDra - .1, t1=tTre - .2, px=58),
             dict(tipo="modelo", gltf=MT + "obj_espada_miraak.glb", u=SOL[0] - .065, v=SOL[1] + .055, escala=.12, dy=.5, tumba=-90, opaco=True,
                  mancha=False, t0=tEsp - .15, t1=g1 + 1, giro=-10, entra="sube", brillo="#9c6cff", brilloK=.18),
             dict(tipo="luz", u=SOL[0], v=SOL[1] + .06, dy=7, color="#e6d8ff", intensidad=[[tEsp - .2, 0], [tEsp + .4, 45], [g1, 35]], dist=18, decae=1.3),
             dict(tipo="modelo", gltf=MT + "obj_mascara_miraak.glb", u=SOL[0] + .06, v=SOL[1] + .06, ancho=4.8, dy=.6, opaco=True, adjuntos="tal cual",
                  mancha=False, t0=tMas - .15, t1=g1 + 1, giro=195, entra="sube", vuela=[.15, 1.8], brillo="#9c6cff", brilloK=.12),
             dict(tipo="reloj_tramos", u=SOL[0], v=SOL[1], dy=.3, radio=6.0, t0=tTre - .3, t1=g1 + 1,
                  sectores=[dict(texto="HASTA 44", sub="TRAMO 1", t=tHas - .1, color="#6e7f8c"),
                            dict(texto="45-59", sub="TRAMO 2", t=tCu2 - .1, color="#b0892e"),
                            dict(texto="60+", sub="LA BUENA", t=tSes - .1, color="#7a3fb0")],
                  estrella="«tres tramos: hasta el 44, del 45 al 59 y del 60 en adelante» → reloj de piedra de tres sectores que se "
                           "encienden y la aguja salta de tramo → reloj_tramos (capa nueva) → principio 5"),
             dict(tipo="letrero", texto="LA ÚNICA MÁSCARA QUE CAMBIA", sub="SACERDOTE DRAGÓN", estilo="pergamino", entrada="zoom",
                  u=SOL[0], v=SOL[1] + .055, dy=2.0, t0=tUni - .1, t1=g1 + 1, px=56),
             ]
    cam = [dict(t=g0, u=wh[0] + .03, v=wh[1] - .04, sobre=2, dist=60, incl=56, giro=-10),
           dict(t=tApo, u=SOL[0] - .02, v=SOL[1] + .01, sobre=3, dist=40, incl=50, giro=-16),
           dict(t=tTre + .2, u=SOL[0], v=SOL[1] + .015, sobre=2.5, dist=30, incl=52, giro=-20),
           dict(t=tSes + .4, u=SOL[0], v=SOL[1] + .015, sobre=2.5, dist=28, incl=50, giro=-24),
           dict(t=g1, u=SOL[0] + .005, v=SOL[1] + .01, sobre=3, dist=31, incl=48, giro=-28)]
    toma("at_p10", g0, g1, capas, cam, desenfoque=[[g0, 7], [g0 + .7, 3], [g1, 3]], focoRango=.24, ambientacion=True, sol=[-70, 34, -45],
         estrella="«tres tramos: hasta el 44, del 45 al 59 y del 60 en adelante» → reloj de tres sectores → reloj_tramos (capa nueva) "
                  "→ principio 5")


TOMAS["at_p10"] = at_p10


# ======================================================================= at_p9 · p9_2 + p9_3 (378,3-398,3)
# p9_2 «Por debajo del nivel seis: cinco puntos de escarcha, y asusta a enemigos de hasta nivel cinco. Desde el veintisiete:
#       veinticinco de escarcha, y asusta hasta el nivel dieciséis.»
# p9_3 «Y lo que casi nadie sabe es que, si la vuelves a dejar en su pedestal, se recarga gratis. Para siempre.»
# Cripta del Páramo Gélido (el Pálido); ★ ALTAR con ANILLO DE CARGA: la espada flota, fichas de los dos tramos a los lados; el
# anillo se gasta (rojo) y en «pedestal» la espada baja, el anillo se llena de golpe con destello: «RECARGA GRATIS».
def at_p9():
    k2, k3 = "p9_2", "p9_3"
    g0, g1 = W(k2, "cinco") + .1, E(k3) + .05
    tCin, tVei, tCas, tVue, tPed, tPar = W(k2, "cinco"), W(k2, "veintisiete"), W(k3, "casi"), W(k3, "vuelves"), W(k3, "pedestal"), W(k3, "para")
    fm = U("frostmere")
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]]),
             LOSA("pale", [[g0, 0], [g0 + .8, 1.1], [g1 - .5, 1.1], [g1, .6]], [[g0, 0], [g0 + .3, 1]], [[g0, 0], [g0 + .1, 1]],
                  brillo="#9fe0ff", brilloAncho=2.0, centro=fm),
             polvo(g0 + .1, .8, poligono=COM["pale"], n=40, trozos=10, tam=1.4, vel=1.2, sube=1.1, semilla=91, color="#dff4ff"),
             dict(tipo="letrero", texto="CRIPTA DEL PÁRAMO GÉLIDO", sub="EL FILO LÍVIDO", estilo="placa", entrada="zoom",
                  u=fm[0], v=fm[1] + .035, dy=1.5, t0=g0 + .2, t1=W(k2, "asusta", 1) - .25, px=58),
             dict(tipo="letrero", texto="ESCARCHA ×5", sub="MIEDO: DE NV 5 A NV 16", estilo="placa", entrada="zoom",
                  u=fm[0], v=fm[1] + .035, dy=1.5, t0=W(k2, "asusta", 1) - .1, t1=tCas + 1.5, px=58),
             dict(tipo="pedestal_recarga", u=fm[0], v=fm[1] + .005, dy=.3, radio=2.4, gltf=MT + "obj_espada_antigua.glb", escala=.06,
                  oculta=SANGRE, color="#9fe0ff", alturaLema=2.0, alturaFichas=.9, separa=2.0, gasta=[[tCas - .2, 1], [tVue + .3, .12]], recarga=tPed, lema="RECARGA GRATIS · PARA SIEMPRE",
                  fichas=[dict(texto="NV < 6: 5 ESCARCHA · MIEDO NV 5", t=tCin - .1, lado=-1),
                          dict(texto="NV 27+: 25 ESCARCHA · MIEDO NV 16", t=tVei - .1, lado=1, alto=1.2)],
                  t0=g0 + .3, t1=g1 + 1,
                  estrella="«si la vuelves a dejar en su pedestal, se recarga gratis» → altar con anillo de carga que se gasta y se "
                           "llena de golpe al bajar la espada → pedestal_recarga (capa nueva) → principio 6"),
             ]
    cam = [dict(t=g0, u=fm[0] - .01, v=fm[1] + .03, sobre=3, dist=34, incl=50, giro=12),
           dict(t=tVei + .3, u=fm[0], v=fm[1] + .015, sobre=4.5, dist=30, incl=40, giro=4),
           dict(t=tVue, u=fm[0], v=fm[1] + .01, sobre=5, dist=27, incl=36, giro=-4),
           dict(t=tPed + .8, u=fm[0], v=fm[1] + .01, sobre=5, dist=26, incl=34, giro=-10),
           dict(t=g1, u=fm[0], v=fm[1] + .012, sobre=5, dist=28, incl=38, giro=-14)]
    toma("at_p9", g0, g1, capas, cam, desenfoque=[[g0, 7], [g0 + .7, 3], [g1, 3]], focoRango=.24, ambientacion=True, sol=[-70, 34, -45],
         estrella="«se recarga gratis en su pedestal» → altar con anillo de carga → pedestal_recarga (capa nueva) → principio 6")


TOMAS["at_p9"] = at_p9


# ======================================================================= at_p7 · p7_2 (cola) + p7_3 (489,x-506,2)
# p7_3 «Y las botas: a nivel bajo valen 295 monedas. En el tramo alto, 5434. Dieciocho veces más. Más que todo el resto del set
#       junto.»  ★ BALANZA de hierro en el Salón del Ruiseñor: en un platillo 295 monedas, en el otro 5434; se vence; sello «×18».
def at_p7():
    k2, k3 = "p7_2", "p7_3"
    g0, g1 = W(k2, "llega") - .3, E(k3) + .4
    tMax, tBot, tDos, tTra, tCin, tDie, tRes = W(k2, "maximo"), W(k3, "botas"), W(k3, "doscientas"), W(k3, "tramo"), W(k3, "cinco"), W(k3, "dieciocho"), W(k3, "resto")
    nh = U("nightingale_hall")
    C = [nh[0] - .02, nh[1] - .02]
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]]),
             LOSA("rift", [[g0, 0], [g0 + .8, 1.1], [g1 - .5, 1.1], [g1, .6]], [[g0, 0], [g0 + .3, 1]], [[g0, 0], [g0 + .1, 1]],
                  brillo="#7a5ad0", brilloAncho=2.0, centro=nh),
             polvo(g0 + .1, .8, poligono=COM["rift"], n=40, trozos=10, tam=1.4, vel=1.2, sube=1.1, semilla=101),
             dict(tipo="letrero", texto="AL MÁXIMO: NIVEL 32", sub="SALÓN DEL RUISEÑOR", estilo="placa", entrada="desenrolla",
                  u=C[0], v=C[1] + .03, dy=1.5, t0=g0 + .2, t1=tBot - .3, px=58),
             dict(tipo="letrero", texto="BOTAS DEL RUISEÑOR", sub="PRECIO", estilo="placa", entrada="desenrolla",
                  u=C[0], v=C[1] + .03, dy=1.5, t0=tBot - .1, t1=tDie - .3, px=58),
             dict(tipo="balanza_monedas", u=C[0], v=C[1], dy=.2, ancho=7.0, giro=0,
                  lados=[dict(valor=295, texto="295", t=tDos - .1), dict(valor=5434, texto="5434", t=tCin - .1)],
                  veces=["×18", tDie - .05], t1=g1 + 1,
                  estrella="«295 monedas… 5434… dieciocho veces más» → balanza de hierro con una torre de monedas en cada platillo que "
                           "se vence y el sello ×18 → balanza_monedas (capa nueva) → principio 1"),
             dict(tipo="letrero", texto="MÁS QUE EL RESTO DEL SET", estilo="placa", entrada="desenrolla", u=C[0], v=C[1] + .03, dy=1.5,
                  t0=tRes - .1, t1=g1 + 1, px=58),
             ]
    cam = [dict(t=g0, u=nh[0] - .03, v=nh[1] - .01, sobre=2.5, dist=36, incl=46, giro=-8),
           dict(t=tBot + .3, u=C[0], v=C[1], sobre=4.5, dist=25, incl=30, giro=0),
           dict(t=tCin + .3, u=C[0], v=C[1], sobre=6, dist=26, incl=28, giro=6),
           dict(t=g1, u=C[0], v=C[1] + .005, sobre=6, dist=29, incl=32, giro=14)]
    toma("at_p7", g0, g1, capas, cam, desenfoque=[[g0, 7], [g0 + .7, 3], [g1, 3]], focoRango=.24, ambientacion=True, sol=[-70, 34, -45],
         estrella="«295… 5434… dieciocho veces más» → balanza con torres de monedas → balanza_monedas (capa nueva) → principio 1")


TOMAS["at_p7"] = at_p7


# ======================================================================= at_p5 · p5_2 (631,7-645,3)
# p5_2 «Antes del nivel doce: ocho de daño, y diez de drenar magia. Desde el treinta y seis: catorce de daño, y treinta de drenar
#       magia. Y el daño ya salta a catorce en el nivel diecinueve.»  (tramos de UESP: 1-11 8/10 · 12-18 8/15 · 19-26 14/20 ·
#       27-35 14/25 · 36+ 14/30)
# Sala de Geirmund; ★ el ARCO NEGRO REAL se desdobla en 5 clones fantasma en abanico, uno por tramo; sello rojo en el del 19.
def at_p5():
    k2 = "p5_2"
    g0, g1 = F(k2) - .2, E(k2) + .5
    tAnt, tDes, tTre, tSal, tDie = W(k2, "antes"), W(k2, "desde"), W(k2, "treinta"), W(k2, "salta"), W(k2, "diecinueve")
    ge = U("geirmund")
    C = [ge[0], ge[1] + .015]
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]]),
             LOSA("rift", [[g0, 0], [g0 + .8, 1.1], [g1 - .5, 1.1], [g1, .6]], [[g0, 0], [g0 + .3, 1]], [[g0, 0], [g0 + .1, 1]],
                  brillo="#6fc8ff", brilloAncho=2.0, centro=ge),
             polvo(g0 + .1, .8, poligono=COM["rift"], n=40, trozos=10, tam=1.4, vel=1.2, sube=1.1, semilla=111),
             dict(tipo="letrero", texto="ARCO NEGRO DE GAULDUR", sub="SALA DE GEIRMUND", estilo="cartel", entrada="zoom",
                  u=C[0], v=C[1] + .035, dy=1.5, t0=g0 + .2, t1=tDes - .3, px=58),
             dict(tipo="clones_arco", tamFicha=.2, alterna=True, u=C[0], v=C[1], dy=2.0, radio=7.0, gltf=MT + "obj_arco_negro_gauldur.glb", escala=.075,
                  items=[dict(tramo="1-11", texto="8 · DRENA 10", t=tAnt - .1), dict(tramo="12-18", texto="8 · DRENA 15", t=tDes - .2),
                         dict(tramo="19-26", texto="14 · DRENA 20", t=tDes + .25), dict(tramo="27-35", texto="14 · DRENA 25", t=tDes + .7),
                         dict(tramo="36+", texto="14 · DRENA 30", t=tTre - .1)],
                  salto=[2, tSal - .1, "NV 19: DAÑO 14"], t0=tAnt - .1, t1=g1 + 1,
                  estrella="«y su arco, en versiones» → el Arco negro REAL se desdobla en 5 clones fantasma en abanico, uno por tramo; "
                           "sello rojo en el salto del 19 → clones_arco (capa nueva) → principio 3"),
             ]
    cam = [dict(t=g0, u=C[0] + .02, v=C[1] + .02, sobre=3, dist=36, incl=46, giro=16),
           dict(t=tDes, u=C[0], v=C[1] + .01, sobre=4.5, dist=28, incl=32, giro=8),
           dict(t=tTre + .5, u=C[0], v=C[1] + .01, sobre=4.5, dist=30, incl=30, giro=2),
           dict(t=g1, u=C[0] - .005, v=C[1] + .01, sobre=4.5, dist=29, incl=30, giro=-6)]
    toma("at_p5", g0, g1, capas, cam, desenfoque=[[g0, 7], [g0 + .7, 3], [g1, 3]], focoRango=.24, ambientacion=True, sol=[-70, 34, -45],
         estrella="«su arco, en versiones» → 5 clones del arco en abanico, uno por tramo → clones_arco (capa nueva) → principio 3")


TOMAS["at_p5"] = at_p5


# ======================================================================= at_p10b · p10_3 (347,1-358,7)
# p10_3 «Y el dato que salva partidas: se fijan cuando aparece el cadáver de Miraak. Puedes hacer todo Dragonborn, todo, y dejar
#        solo la pelea final para el nivel sesenta.»  El MISMO reloj de at_p10 vuelve (continuación del dato, «vuelve»): esta vez
#        la aguja se CLAVA de golpe en «60+» cuando la voz dice «sesenta».
def at_p10b():
    k3 = "p10_3"
    g0, g1 = F(k3) - .1, E(k3) + .3
    tCad, tTod, tTo2, tPel, tSes = W(k3, "cadaver"), W(k3, "todo"), W(k3, "todo", 1), W(k3, "pelea"), W(k3, "sesenta")
    SOL = [.885, .245]
    capas = [PAPEL(gris=[[g0, .22], [g1, .2]]),
             dict(tipo="reloj_tramos", u=SOL[0], v=SOL[1], dy=.3, radio=6.0, t0=g0, t1=g1 + 1,
                  sectores=[dict(texto="HASTA 44", sub="TRAMO 1", t=g0 + .1, color="#6e7f8c"),
                            dict(texto="45-59", sub="TRAMO 2", t=tTod - .1, color="#b0892e"),
                            dict(texto="60+", sub="LA BUENA", t=tTo2 - .1, color="#7a3fb0")],
                  fija=[2, tSes], vuelve="el reloj de at_p10 vuelve: la voz retoma esos tres tramos y aquí la aguja se clava en el 60"),
             dict(tipo="sello", u=SOL[0], v=SOL[1], radio=8.0, color="#b98aff", t0=tCad - .25, dur=.8, gira=3, haz=7, dy=.25, semilla=7,
                  op=[[tCad - .3, 0], [tCad, 1], [g1, 1]],
                  estrella="«se fijan cuando aparece el cadáver de Miraak» → un círculo de runas de Apocrypha se enciende con su haz "
                           "alrededor del reloj: el instante que fija → sello (pieza del kit en otro papel) → principio 2"),
             dict(tipo="letrero", texto="SE FIJAN AL APARECER SU CADÁVER", estilo="runa", entrada="sube", u=SOL[0], v=SOL[1] + .055,
                  dy=2.0, t0=tCad - .2, t1=tPel - .3, px=56),
             dict(tipo="letrero", texto="PELEA FINAL: NIVEL 60", estilo="runa", entrada="sube", u=SOL[0], v=SOL[1] + .055,
                  dy=2.0, t0=tPel - .1, t1=g1 + 1, px=60),
             ]
    cam = [dict(t=g0, u=SOL[0] - .01, v=SOL[1] + .02, sobre=2.5, dist=36, incl=58, giro=30),
           dict(t=tTod, u=SOL[0], v=SOL[1] + .015, sobre=2.5, dist=30, incl=54, giro=22),
           dict(t=g1, u=SOL[0] + .004, v=SOL[1] + .012, sobre=2.5, dist=26, incl=50, giro=14)]
    toma("at_p10b", g0, g1, capas, cam, desenfoque=[[g0, 7], [g0 + .7, 3], [g1, 3]], focoRango=.24,
         estrella="«se fijan cuando aparece el cadáver» → círculo de runas de Apocrypha con haz bajo el reloj, y la aguja se clava "
                  "en el 60 → sello (otro papel) → principio 2")


TOMAS["at_p10b"] = at_p10b


def main():
    pedidas = sys.argv[1:] or list(TOMAS)
    for n in pedidas:
        TOMAS[n]()
    p = os.path.join(AQUI, "tomas", "_lista.json")
    viejo = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    viejo.update(LISTA)
    json.dump(dict(sorted(viejo.items(), key=lambda kv: kv[1][0])), open(p, "w", encoding="utf-8"), indent=1)
    print("tomas:", ", ".join(f"{k} {a:.1f}-{b:.1f}" for k, (a, b) in LISTA.items()))


if __name__ == "__main__":
    main()
