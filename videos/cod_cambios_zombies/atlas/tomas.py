# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D de «Los 20 CAMBIOS de los Zombies de Call of Duty» (Expediente 141, 18-dic-2026; sesión Gavilán).
Expediente 141 = Atlas ≤ 10 % y SOLO al inicio (§R64): 2 tomas en intro_b (el gancho), ninguna después.
Mecanismo copiado de videos/er_zampaheces_atrocidades/atlas/tomas.py (F/E/W/WE, toma() con paso a local) y de
videos/cod_villanos_zombies/atlas (minimapas ORIGINALES de CoD; capa 2D con el HUD del canal en atlas/hud.py, R37).
Las FORMAS son nuevas (§R58/U7): villanos = sala en losa + foco/sonar/anillo de contención/foto que cae.
No hay modelos 3D de CoD (juego no instalado): el 3D sale de los propios mapas del juego (losas, capas, luz, efectos).
Mapas (../mapas/_fuentes.txt): minimapas OFICIALES de Die Maschine (BOCW) = superficie (Nacht rehecho) + búnker, MISMO lienzo
3840×2160 → mismas u,v; plano de Der Riese de World at War. Medidas en atlas/_dirigir/T*/.
  PYTHONUTF8=1 python videos/cod_cambios_zombies/atlas/tomas.py          (CZ_TL=<json> = timeline provisional para pruebas)
  PYTHONUTF8=1 python nucleo/atlas3d/chequeo.py videos/cod_cambios_zombies/atlas/tomas --canal cronicas_cod
  python nucleo/atlas3d/turno.py --yo cod_cambios_zombies "python -X utf8 nucleo/atlas3d/render.py videos/cod_cambios_zombies/atlas/tomas/T1.json videos/cod_cambios_zombies/atlas/render/T1_3d.mp4"
  python -X utf8 videos/cod_cambios_zombies/atlas/hud.py T1      → atlas/render/T1.mp4 (3D + capa 2D) + T1.anclas.json
Paleta (mg_cod): ámbar #f2b134 (expediente) · morado #a35cff (Éter) · rojo #d23b2f · hueso #ece6d6.
"""
import json
import os
import re
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/cod_cambios_zombies"
W_, H_ = 1920, 1080
AMBAR, MORADO, ROJO, HUESO = "#f2b134", "#a35cff", "#d23b2f", "#ece6d6"

_TLP = os.environ.get("CZ_TL") or os.path.join(V, "timeline.json")
TL = json.load(open(_TLP, encoding="utf-8"))
FR = {f["key"]: f for e in TL["escenas"] for f in e.get("frases", [])}


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def F(k):
    return FR[k]["t0"]


def E(k):
    return FR[k]["t1"]


def _hits(k, pal, campo):
    p = _n(pal)
    return [w[campo] for w in FR[k]["words"] if _n(w["w"]).startswith(p)]


def W(k, pal, n=0):
    """inicio GLOBAL de la n-ésima palabra de la frase k que empieza por `pal` (sin acentos)."""
    h = _hits(k, pal, "s")
    if len(h) <= n:
        raise KeyError(f"{k}: no está «{pal}» n.º {n} ({FR[k]['texto'][:60]}…)")
    return h[n]


def WE(k, pal, n=0):
    """fin GLOBAL de esa palabra."""
    return _hits(k, pal, "e")[n]


LISTA = {}
PLAN2D = {}     # toma → piezas 2D en GLOBALES (las pinta hud.py sobre el render)


def toma(nombre, g0, g1, capas, camara, plan2d=(), **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = dict(c)
        for k in ("t0", "t1", "t", "abre", "salta"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "pinturaK", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "brilloK", "oscuro", "zoom",
                  "focoK", "sat", "quema", "papel", "vineta", "densidad", "mezcla", "int"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        for k in ("niebla", "cielo", "relleno"):          # sub-objetos de `ambiente`
            if isinstance(c.get(k), dict):
                c[k] = loc(c[k])
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        return c
    for k in ("desenfoque", "noche"):
        if isinstance(EX.get(k), list):
            EX[k] = [[round(a - g0, 3), b] for a, b in EX[k]]
    EX.setdefault("fondo", "#07080a")
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]
    PLAN2D[nombre] = [dict(p) for p in plan2d]


def cam(t, u, v, dist, incl, giro=0, **kw):
    return dict(t=round(t, 3), u=u, v=v, dist=dist, incl=incl, giro=giro, **kw)


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=round(t0, 3), dur=dur, **kw)


M = .4          # margen de .4 s a cada lado para el fundido con lo de alrededor (efectos.py: solape .6)

# ======================================================================= T1 · NACHT → DIE MASCHINE (intro_b_0, 1.ª oración)
# «El primer mapa de la historia, Nacht der Untoten, hoy es solo la superficie de otro mapa.»
# DIRECCIÓN (18-dic, Gavilán) — modo: mapa ORIGINAL (minimapa oficial de Die Maschine) + losa-TAPA (3D grande corto, U1 c:
#  «remata algo que hay que VER»). Fuente de cada forma: los dos minimapas OFICIALES de BOCW en el mismo lienzo (la superficie
#  es Nacht rehecho; el búnker está debajo). La base de la toma es el búnker con la superficie alrededor
#  (`mapas/nacht_base_bunker.jpg`, medir.py); encima, la superficie jugable entera es una LOSA con su textura (contorno =
#  línea roja del minimapa, cv2). Mientras está a ras, el espectador ve el minimapa de la superficie tal cual.
#   «El PRIMER mapa de la historia»  → cámara cerca del edificio de Nacht (el Γ claro del minimapa, medido a mano sobre el
#        PNG 3840: z_edif.jpg); se tiñe en ámbar con borde que late · 2D: tarjeta-foto con la captura REAL de Nacht en World at
#        War (vista aérea de la wiki) unida al edificio por la línea punteada, «NACHT DER UNTOTEN · WORLD AT WAR · 2008»
#   «NACHT der Untoten»              → la cámara se acerca y gira un poco al edificio (llega a lo que se nombra, §8.14)
#   «HOY es solo»                    → 2D: la tarjeta de 2008 se encoge y se mete en el edificio (lo viejo entra en lo nuevo)
#   ★ «la SUPERFICIE de otro mapa»   → la superficie ENTERA se despega del suelo como una tapa (elev 0 → 9), se vuelve
#        traslúcida y deja ver DEBAJO el búnker de Die Maschine; cae polvo de sus bordes; halo morado (Éter) en la boca
#        (principio 5: lo nuevo sale de lo viejo, en su sitio; principio 8: la escala sale del cuadro) · 2D «LA SUPERFICIE»
#   ★ «de OTRO MAPA»                 → del cuarto circular del búnker sube un haz morado con núcleo, chispas y anillos hasta
#        la tapa, y una luz morada baña el búnker · 2D «DIE MASCHINE · BLACK OPS COLD WAR · 2020»
#   vuelta (fin de «mapa.»)         → la tapa se opaca y baja a ras en ≈ 1 s; queda el minimapa ORIGINAL (U4) y la cámara
#        sube a 60°: empalma con T2 (otro mapa, otra forma).
# Reparto (≈ 7,5 s): 75 % mapa original con tinte/rótulos · 25 % 3D grande (tapa > 4 u, ≈ 1,9 s).
_tl1 = "intro_b_0"
tEl_1, tPrimer_1, tNacht_1 = W(_tl1, "el"), W(_tl1, "primer"), W(_tl1, "nacht")
tHoy_1, tSup_1, tOtro_1 = W(_tl1, "hoy"), W(_tl1, "superficie"), W(_tl1, "otro")
tMapa2_1, tFin_1 = W(_tl1, "mapa", 1), WE(_tl1, "mapa", 1)
CORTE_12 = 20.30                                       # límites que pidió Tlacuache (18-dic, timeline real): T1 12,50-20,30 · T2 20,30-26,20
T1_G0, T1_G1 = 12.50, CORTE_12

_MED1 = json.load(open(os.path.join(AQUI, "_dirigir", "T1", "medidas.json")))
SUP_POL = _MED1["superficie"]                          # contorno rojo de la superficie jugable (cv2, 78 vértices)
_px = lambda x, y: [round(x / 3840, 4), round(y / 2160, 4)]
EDIF_POL = [_px(1822, 912), _px(2080, 912), _px(2080, 962), _px(2410, 962), _px(2410, 1164),   # el Γ de Nacht, a mano
            _px(2028, 1164), _px(2028, 1850), _px(1822, 1850)]                                   # sobre el PNG (z_edif.jpg)
EDIF_C = _px(1960, 1180)                               # en el brazo largo, bajo el codo
ACC = _px(2184, 1502)                                  # centro del cuarto circular del búnker (z_bun.jpg)
BORDE_S = _px(2310, 1895)                              # borde sur de la tapa, a la vista de la cámara
LID = 9.0                                              # altura de la tapa (unidades)

capas_T1 = [
    dict(tipo="mapa", textura=f"{R}/mapas/nacht_base_bunker.jpg", segs=64, relieve=0, orla=.35, falda="#07080a",
         oscuro=[[T1_G0, .05], [tSup_1, .05], [tSup_1 + 1.0, .0], [tFin_1 - .3, 0], [T1_G1, .05]]),
    # la superficie = TAPA: losa con la textura del minimapa de la superficie (mismas u,v)
    dict(tipo="losa", poligono=SUP_POL, textura=f"{R}/mapas/nacht_bocw_minimapa.jpg", tinteK=.02, grosor=.22, canto="#3b0f14",
         elev=[[T1_G0, 0], [tSup_1 - .05, 0], [tSup_1 + .55, LID * .55], [tSup_1 + 1.25, LID], [tFin_1 - .65, LID],
               [T1_G1 - .02, 0]],
         op=[[T1_G0, 1], [tSup_1 + .35, 1], [tSup_1 + 1.15, .3], [tFin_1 - .7, .3], [T1_G1 - .25, 1]],
         brillo=MORADO, brilloAncho=1.4, ancla="tapa"),
    # Nacht: el edificio tiñe de ámbar y su borde late (va encima de la tapa: sigue a suelo())
    dict(tipo="region", poligono=EDIF_POL, color=AMBAR, borde="#ffd27a", opMax=.08, segs=60,
         op=[[tPrimer_1 - .1, 0], [tPrimer_1 + .35, 1], [tSup_1 + .6, 1], [tSup_1 + 1.1, 0]], ancla="nacht", centro=EDIF_C),
    polvo(tSup_1 + .1, 1.3, area=[.19, 0, .71, .94], areaPol=SUP_POL, n=110, trozos=26, tam=1.6, vel=1.2, sube=-.6,
          color="#8c8478", semilla=11),
    # «de OTRO MAPA»: haz del Éter con capas (núcleo + chispas + anillos) del cuarto circular a la tapa + luz que toca el búnker
    dict(tipo="mirada", de=ACC, a=ACC, dyDe=.35, dyA=LID - .4, t0=tOtro_1 - .25, dur=.55, t1=tFin_1 - .5, color=MORADO,
         ancho=.34, nucleo="#f4e8ff", chispa=["rgba(236,214,255,1)", "rgba(163,92,255,0)"], chispaTam=2.4,
         particulas=dict(n=80, color="rgba(226,196,255,1)", radio=2.6, vel=1.1, tam=1.3), anillos=3, semilla=31,
         estrella="«otro MAPA» → haz del Éter que sube del búnker a la tapa → principio 2"),
    dict(tipo="luz", u=ACC[0], v=ACC[1], dy=2.2, color=MORADO, dist=26, decae=1.6,
         intensidad=[[tOtro_1 - .3, 0], [tOtro_1 + .2, 160], [tFin_1 - .5, 120], [tFin_1, 0]]),
    dict(tipo="niebla", n=10, alto=3.0, tam=16, op=.22, color="#232631", semilla=5),
    dict(tipo="ambiente", niebla=dict(color="#0b0d14", densidad=[[T1_G0, .004], [tSup_1, .004], [tSup_1 + 1, .007], [T1_G1, .004]]),
         relleno=dict(arriba="#8f86b8", abajo="#0a0c10", int=[[T1_G0, .35], [T1_G1, .35]])),
]
cam_T1 = [
    cam(T1_G0, .515, .64, 50, 62, -9),                   # abre con TODO Nacht (borde rojo) a la vista
    cam(tPrimer_1, .515, .64, 46, 61, -7),
    cam(tNacht_1, .52, .63, 38, 59, -3),                  # se acerca al edificio que se nombra (sin perder el contorno)
    cam(tHoy_1, .52, .62, 39, 58, 1),
    cam(tSup_1 + .3, .53, .6, 52, 55, 8),                 # se aleja mientras la tapa se despega
    cam(tOtro_1, .54, .62, 66, 50, 17, y=3.0),            # ve la tapa arriba y el búnker debajo (mira a media altura)
    cam(tFin_1 - .4, .54, .62, 69, 51, 21, y=3.0),
    cam(T1_G1, .53, .6, 64, 60, 14),                      # vuelve a subir cuando baja la tapa
]
plan_T1 = [
    dict(tipo="foto", t0=W(_tl1, "el", 1) - .05, t1=tHoy_1 + .55, encoge=tHoy_1, ancla="nacht",
         imagen="mapas/nacht_waw_aereo_4k.jpg", recorte=[.02, 0, .87, .84],
         titulo="NACHT DER UNTOTEN", sub="WORLD AT WAR · 2008"),
    dict(tipo="etiqueta", t0=tSup_1 + .45, t1=tOtro_1 + .2, ancla="tapa", titulo="LA SUPERFICIE", sub="Nacht, rehecho",
         color="ambar", lado="arriba"),
    dict(tipo="etiqueta", t0=tOtro_1 + .05, t1=tFin_1 + .3, ancla="maquina", titulo="DIE MASCHINE", sub="BLACK OPS COLD WAR · 2020",
         color="morado", lado="der"),
    dict(tipo="fuente", t0=T1_G0 + .3, t1=T1_G1 - .2, texto="MINIMAPAS: BLACK OPS COLD WAR · CAPTURA: WORLD AT WAR"),
]
toma("T1", T1_G0, T1_G1, capas_T1, cam_T1, plan2d=plan_T1, sol=[-30, 70, 40], ambientacion=True, noche=.25, luz=1.1,
     desenfoque=[[T1_G0, 7], [tSup_1, 7], [tSup_1 + 1.0, 8], [tFin_1, 8], [T1_G1, 6.5]], focoRango=.24,
     anclas=dict(nacht=[*EDIF_C, .6], tapa=[*BORDE_S, LID + .4], maquina=[*ACC, 1.2]),
     estrella="«SUPERFICIE de otro mapa» → la superficie se despega como tapa y enseña el búnker debajo → principio 5")

# ======================================================================= T2 · DER RIESE → THE GIANT (intro_b_0, 2.ª oración)
# «La fábrica de Der Riese amaneció con nieve, y su caja ya no te espera junto a la palanca.»
# DIRECCIÓN (18-dic, Gavilán) — modo: plano ORIGINAL del juego (WaW, blueprint con A/B/C y MAINFRAME a mano) + losa baja
#  (≤ 4: no es 3D grande) + MINI (la caja). Datos (wiki Der_Riese § Courtyard y The_Giant § Trivia, leídos hoy): en WaW la caja
#  empieza SIEMPRE en el patio (Courtyard), frente al generador, y la palanca de la luz está detrás del generador; en The Giant
#  su primer sitio es ALEATORIO; uno de sus sitios es «right in front of Teleporter A» (también en WaW, Generator Room).
#  El patio: «towards the center of the map», entre el MAINFRAME y la fábrica principal (Teleporter C) → centro del plano;
#  el plano es esquemático y no rotula el patio: ubicación por descripción (confianza MEDIA, anotada en ESTADO.md).
#   «La FÁBRICA de Der Riese»        → abre con el plano entero; la fábrica sube en losa (1,6) con filo frío · 2D «DER RIESE · WaW 2009»
#   «amaneció con NIEVE»             → cae nieve sobre la losa y el plano se escarcha de blanco (región que crece) · 2D «THE GIANT · BO3 2015»
#   «y su CAJA»                      → la Caja Misteriosa cae en el patio con su columna de luz azul; la cámara baja hacia ella
#   ★ «ya no te ESPERA»               → la caja tiembla (castañetea la tapa), salta en arco girando con estela de chispas; «?»
#        parpadean en otros sitios posibles (B, C) y cae frente al Teleportador A con bote y anillo de polvo (principio 6:
#        el objeto actúa; forma NUEVA en el canal: ni sala, ni sonar, ni contención, ni foto que cae)
#   «junto a la PALANCA»             → en el sitio vacío late la palanca (rojo) · 2D «PALANCA DE LA LUZ · aquí empezaba la caja»
#   vuelta                           → la losa baja a ras, queda el plano ORIGINAL escarchado con la caja en su sitio nuevo (U4).
tLa_2, tFab_2, tDer_2 = W(_tl1, "la", 2), W(_tl1, "fabrica"), W(_tl1, "der", 1)
tNieve_2, tCaja_2, tEspera_2 = W(_tl1, "nieve"), W(_tl1, "caja"), W(_tl1, "espera")
tPal_2, tPalF_2 = W(_tl1, "palanca"), WE(_tl1, "palanca")
T2_G0 = CORTE_12
T2_G1 = 26.20
tJunto_2 = W(_tl1, "junto")

_q = lambda x, y: [round(x / 2048, 4), round(y / 2048, 4)]   # px del plano 4K (2048²) → u, v
FAB_POL = [_q(*p) for p in [(470, 40), (960, 40), (960, 360), (1180, 360), (1180, 740), (1380, 740), (1380, 1040),
                            (1310, 1040), (1310, 1470), (1440, 1470), (1440, 1990), (1180, 1990), (1180, 1780), (530, 1780),
                            (530, 1350), (40, 1350), (40, 740), (470, 740)]]   # huella del edificio (a mano, plano_full.jpg)
GEN = _q(760, 1095)                                    # generador del patio (centro del plano, entre MAINFRAME y C)
PAL = _q(712, 1112)                                    # palanca: DETRÁS del generador
CAJA_0 = _q(812, 1070)                                 # la caja de WaW: DELANTE del generador
CAJA_1 = _q(1360, 1745)                                # The Giant: frente al Teleportador A (triángulo del plano en 1360,1860)
FANT = [_q(700, 360), _q(330, 1150), _q(1210, 1250)]   # otros sitios posibles (B, C y el pasillo): solo parpadean
PAL_POL = [[PAL[0] - .018, PAL[1] - .016], [PAL[0] + .018, PAL[1] - .016], [PAL[0] + .018, PAL[1] + .016], [PAL[0] - .018, PAL[1] + .016]]
HIELO = "#bfe3ff"
EL2 = 1.6

capas_T2 = [
    dict(tipo="mapa", textura=f"{R}/mapas/der_riese_plano_waw_4k.jpg", segs=64, relieve=0, orla=.35, falda="#07080a",
         oscuro=[[T2_G0, .1], [tNieve_2, .1], [tNieve_2 + 1.2, .22], [T2_G1, .18]]),
    dict(tipo="losa", poligono=FAB_POL, textura=f"{R}/mapas/der_riese_plano_waw_4k.jpg", tinteK=.02, grosor=.18,
         canto="#1c2433", elev=[[T2_G0, 0], [tFab_2 - .1, 0], [tFab_2 + .7, EL2], [tPal_2 + .2, EL2], [T2_G1 - .15, 0]],
         brillo=HIELO, brilloAncho=1.0),
    # la escarcha: blanco frío que crece sobre la fábrica (sigue a la losa)
    dict(tipo="region", poligono=FAB_POL, color="#eef5ff", borde="#ffffff", opMax=.13, segs=40,
         op=[[tNieve_2 - .15, 0], [tNieve_2 + 1.6, 1], [T2_G1, .85]]),
    dict(tipo="nieve", poligono=FAB_POL, n=1500, tam=.95, alto=16, vel=2.4, deriva=.7, color="#f4f8ff", opMax=.92,
         t0=round(tNieve_2 - .25, 3), semilla=5),
    dict(tipo="region", poligono=PAL_POL, color=ROJO, borde="#ff6a5a", opMax=.55, segs=8,
         op=[[tJunto_2 - .15, 0], [tJunto_2 + .15, 1], [tJunto_2 + .45, .55], [tJunto_2 + .75, 1], [T2_G1, .8]]),
    dict(tipo="caja_salto", de=CAJA_0, a=CAJA_1, t0=round(tCaja_2 - .15, 3), salta=round(tEspera_2 - .1, 3), dur=.85, alto=14,
         tam=4.4, giro=-18, luzColor="#9fd4ff", columna=18, fantasmas=FANT, ancla="caja", semilla=41),
    dict(tipo="ambiente", niebla=dict(color="#1a2230", densidad=[[T2_G0, .004], [tNieve_2 + 1, .008]]),
         relleno=dict(arriba="#cfe2ff", abajo="#1a2028", int=.55)),
]
cam_T2 = [
    cam(T2_G0, .37, .5, 128, 62, 8),                       # el plano entero (empalma con T1: otro mapa, otro giro)
    cam(tFab_2 + .4, .37, .5, 120, 60, 5),
    cam(tNieve_2 + .2, .38, .52, 104, 54, -3),             # baja a 54° para ver caer la nieve
    cam(tCaja_2 + .1, .4, .55, 74, 56, -6),                # se acerca al patio: cae la caja
    cam(tEspera_2 + .5, .5, .66, 86, 57, -2),              # sigue el arco
    cam(tPal_2, .52, .69, 88, 58, 2),                      # ve los dos sitios: la palanca sola y la caja frente a A
    cam(T2_G1, .5, .66, 96, 61, 4),
]
plan_T2 = [
    dict(tipo="etiqueta", t0=tDer_2 - .05, t1=tNieve_2 + .15, ancla="fabrica", titulo="DER RIESE", sub="WORLD AT WAR · 2009",
         color="ambar", lado="izq"),
    dict(tipo="etiqueta", t0=tNieve_2 + .05, t1=tCaja_2 + .25, ancla="fabrica", titulo="THE GIANT", sub="BLACK OPS III · 2015",
         color="hielo", lado="der"),
    dict(tipo="etiqueta", t0=tJunto_2, t1=T2_G1 - .1, ancla="palanca", titulo="PALANCA DE LA LUZ", sub="aquí empezaba la caja",
         color="rojo", lado="izq"),
    dict(tipo="fuente", t0=T2_G0 + .4, t1=T2_G1 - .2, texto="PLANO: WORLD AT WAR · DER RIESE"),
]
toma("T2", T2_G0, T2_G1, capas_T2, cam_T2, plan2d=plan_T2, sol=[40, 55, -30], ambientacion=True, noche=.45, luz=1.0,
     desenfoque=[[T2_G0, 6.5], [tCaja_2, 6.5], [tCaja_2 + .5, 8], [T2_G1, 7]], focoRango=.26,
     anclas=dict(fabrica=[.45, .45, EL2 + .4], palanca=[*PAL, EL2 + .3]),
     estrella="«ya no te ESPERA» → la caja tiembla y salta en arco a otro sitio; la palanca se queda sola → principio 6")

# ======================================================================= salida
json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
json.dump(PLAN2D, open(os.path.join(AQUI, "tomas", "_plan2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
EV = {"_tiempos": "global"}                            # lo que la capa 2D mete encima (cuenta para los huecos del chequeo)
for n, piezas in PLAN2D.items():
    ev = []
    for q in piezas:
        if q["tipo"] == "fuente":
            continue
        ev.append([round(q["t0"], 2), f'{q["tipo"]} {q.get("titulo", "")}'.strip()])
        if q.get("encoge"):
            ev.append([round(q["encoge"], 2), f'{q["tipo"]} se encoge al ancla {q.get("ancla")}'])
    EV[n] = sorted(ev)
json.dump(EV, open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({k: [round(a, 2), round(b, 2), round(b - a, 2)] for k, (a, b) in LISTA.items()})
