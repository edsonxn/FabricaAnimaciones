# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D para «Los 20 VILLANOS de los Zombies de Call of Duty» (Expediente 141, 3-dic-2026).
Primera adaptación del kit a Call of Duty. Base del video = SECUENCIA YT + `mg_cod` (R37: el estilo del canal no cambia);
el Atlas entra SOLO en 4 tomas donde ubicar en el MAPA ORIGINAL ayuda (pedido del usuario: «así el video no sale tan pesado»).
Todo son INTERIORES → docs/estilo_atlas3d.md §3.5: el mapa original del lugar inclinado (incl 50-58), desenfoque siempre,
losa con el contorno REAL del cuarto (cv2 sobre el mapa) y glow, ★ por toma; sin 3D grande salvo un remate ≤ 5 %.
Cada toma se escribe en SEGUNDOS GLOBALES del video, anclada a las PALABRAS de la voz (../timeline.json); `toma()` lo pasa a
local (incluido `abre`). El MP4 entra en efectos.py como FX tipo="video" (patrón _fundido de videos/wow_bandas_9dic/efectos.py).
Mapas ORIGINALES (../mapas/_fuentes.txt): camp_edward (mapa de pared del juego, Alpha Omega) · terminus · reck_t1 · reck_t2
(minimapas de BO6). Puntos: medirlos con cv2 sobre el mapa (px → UVPX); nada supuesto (NO MENTIR EN PANTALLA).
  PYTHONUTF8=1 python atlas/tomas.py                    → atlas/tomas/*.json + atlas/tomas/_lista.json (ventanas globales)
  PYTHONUTF8=1 python nucleo/atlas3d/chequeo.py videos/cod_villanos_zombies/atlas/tomas --canal cronicas_cod --previos ...
  PYTHONUTF8=1 python nucleo/atlas3d/render.py videos/cod_villanos_zombies/atlas/tomas/<n>.json videos/cod_villanos_zombies/atlas/render/<n>.mp4
Tomas (4; el diseño lo hace el flujo disenar-tomas-3d, una sección por toma más abajo):
  C1_interrogatorio (p13, Yuri en la sala APD Interrogation, mapa de pared de Camp Edward) ·
  C2_submarino      (p09, Modi huye en minisubmarino y S.A.M. la devuelve al muelle, minimapa de Terminus) ·
  C3_contencion     (p03b, el Forsaken encerrado en la contención de entidades oscuras, Reckoning T2) ·
  C4_bufanda        (p01b, la bufanda de Monty en el escritorio de la oficina del Director, Reckoning T1).
Paleta (la de Expediente 141 / mg_cod): papel = el mapa tal cual (sin teñir) · acento expediente = ámbar #f2b134 ·
peligro/Éter = morado #a35cff · sangre/alerta = rojo #d23b2f · texto = hueso #ece6d6.
"""
import json
import os
import re
import unicodedata

import cv2

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/cod_villanos_zombies"
W_, H_ = 1920, 1080
AMBAR, MORADO, ROJO, HUESO = "#f2b134", "#a35cff", "#d23b2f", "#ece6d6"

TL = json.load(open(os.path.join(V, "timeline.json"), encoding="utf-8"))
FR = {f["key"]: f for e in TL["escenas"] for f in e["frases"]}
TAM = {n: cv2.imread(os.path.join(V, "mapas", n + ".jpg")).shape[1::-1] for n in ("camp_edward", "terminus", "reck_t1", "reck_t2")}


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def F(k):
    """inicio global de la frase k (p. ej. "p13_1")."""
    return FR[k]["t0"]


def E(k):
    """fin global de la frase k."""
    return FR[k]["t1"]


def W(k, pal, n=0):
    """inicio global de la n-ésima palabra de la frase k que empieza por `pal` (sin acentos)."""
    p = _n(pal)
    hits = [w["s"] for w in FR[k]["words"] if _n(w["w"]).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"{k}: no está «{pal}» ({FR[k]['texto'][:60]}…)")
    return hits[n]


def UVPX(mapa, x, y):
    """píxel del mapa original (medido con cv2) → u,v 0-1."""
    w, h = TAM[mapa]
    return [round(x / w, 4), round(y / h, 4)]


def MAPA(nombre, **kw):
    """el mapa ORIGINAL plano (sin relieve), con orla en espejo y falda oscura."""
    c = dict(tipo="mapa", textura=f"{R}/mapas/{nombre}.jpg", segs=64, relieve=0, orla=.35, falda="#07090a", gris=.12)
    c.update(kw)
    return c


LISTA = {}


def toma(nombre, g0, g1, capas, camara, **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo (t0, t1, t, abre y listas de claves)."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = dict(c)
        for k in ("t0", "t1", "t", "abre"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "zoom", "oscuro",
                  "pinturaK", "brilloK", "focoK", "sat", "quema", "papel", "vineta"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        if c.get("camina"):
            c["camina"] = [[round(a - g0, 3), u, v] for a, u, v in c["camina"]]
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        return c
    for k in ("noche", "desenfoque"):
        if isinstance(EX.get(k), list) and EX[k] and isinstance(EX[k][0], list):
            EX[k] = [[round(a - g0, 3), b] for a, b in EX[k]]
    EX.setdefault("dofSano", True)
    EX.setdefault("fondo", "#050607")
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]


# ===================================================================== tomas (las escribe el flujo disenar-tomas-3d)


# ===================================================================== C1_interrogatorio (p13_1 + p13_2, Yuri en Camp Edward)
# Dirigida el 3-dic-2026 (flujo disenar-tomas-3d). Mapa = el de PARED de Camp Edward (Alpha Omega, BO4), tal cual: es el
# cartel del juego con sus rótulos amarillos, sus LED verdes y su placa «CAMP EDWARD / GOV. ID# … LOC. …» con el emblema de
# Broken Arrow. La fuente del interrogatorio es una imagen fija: aquí el MAPA CUENTA el suceso. Frase por frase:
#   «En 1965 lo llevaron a Camp Edward»  → abre cerca de la PLACA DEL TÍTULO del cartel; en «Camp» la placa sube con glow ámbar
#   «como sujeto de pruebas»              → vuelo alto por encima del cartel (DINER, GENERATORS, OPERATIONS) al ala oeste · 2D: legajo
#                                           de Yuri con su CARA (efectos.py)
#   «Aquí,»                               → la cámara se posa; un ping ámbar en el LED verde de la sala (ícono del punto, U8)
#   «en la sala de interrogatorios»       → la sala APD INTERROGATION sube con su contorno REAL (cv2) y glow ROJO
#   «de la pirámide»                      → sube la placa amarilla «APD INTERROGATION» del propio cartel (A.P.D. = la pirámide)
#   «el director Cornelius Pernell»       → ★ se ENCIENDE el foco de interrogatorio sobre la sala; el cartel se apaga alrededor
#                                           · 2D: sello «PERNELL · DIRECTOR», SIN cara (no hay imagen suya)
#   «lo torturó hasta matarlo»            → ★ el foco parpadea a descargas (electrocución: wiki «killedby … electrocution
#                                           torture») con destellos rojos en la sala; en «matarlo» una descarga roja y se APAGA
#   «Antes, Yuri le dejó una profecía.»   → ★ de la sala a oscuras nace una luz MORADA (Éter: «Ella»); en «profecía» una onda
#   «Escucha.»                            → otra onda más ancha (la voz que hay que oír) y la sala baja al cartel: termina en el
#                                           mapa ORIGINAL, justo antes de la cita de audio
# Medidas (cv2 sobre mapas/camp_edward.jpg, 1920x1080; script y hojas en atlas/_dirigir/C1_interrogatorio/medir.py):
#   sala = relleno entre los muros crema (la línea guía amarilla cuenta como muro para el relleno) + 7 px de muro: 10 vértices;
#   LED verde de la sala px (425, 752); placa «APD INTERROGATION» px 156-333 × 761-813 (la sala empieza en x 386: la losa no
#   parte el rótulo; solo corta la línea guía en el muro, como un cable que entra); placa del título px 1494-1802 × 948-1000
#   (letras + emblema + remache de cobre: no lo parte).
CE = "camp_edward"
TEX_CE = (f"{R}/mapas/{CE}_4k.jpg" if os.path.exists(os.path.join(V, "mapas", CE + "_4k.jpg"))    # Real-ESRGAN ×4 si ya se hizo
          else f"{R}/mapas/{CE}.jpg")                                                              # (misma proporción: mismas u,v)
SALA_CE = [[.201, .6454], [.201, .7472], [.2135, .7472], [.2146, .7491], [.2146, .7704], [.2281, .7704], [.2281, .75],
           [.2292, .7481], [.2495, .7472], [.2495, .6454]]                                          # APD INTERROGATION (cv2)
SALA_C = [.225, .7001]                                                                               # centroide
LED_CE = UVPX(CE, 425, 752)                                                                          # LED verde de la sala
ROT_APD = [UVPX(CE, 156, 761), UVPX(CE, 333, 761), UVPX(CE, 333, 813), UVPX(CE, 156, 813)]           # placa amarilla del cartel
PLACA_CE = [UVPX(CE, 1494, 948), UVPX(CE, 1802, 948), UVPX(CE, 1802, 1000), UVPX(CE, 1494, 1000)]    # «CAMP EDWARD / GOV. ID#…»


def _xyz_ce(u, v, y):
    """punto del mundo sobre el cartel (la capa `luz` no usa P(): x = (u − .5)·100, z = (v − .5)·D)."""
    return [round((u - .5) * 100, 3), y, round((v - .5) * 100 * TAM[CE][1] / TAM[CE][0], 3)]


g0, g1 = F("p13_1"), E("p13_2")
tCamp, tSuj, tAqui = W("p13_1", "Camp"), W("p13_1", "sujeto"), W("p13_1", "Aqui")
tSala, tPir, tDir = W("p13_1", "sala"), W("p13_1", "piramide"), W("p13_1", "director")
tTor, tMat = W("p13_1", "tortur"), W("p13_1", "matarlo")
tYuri, tPro, tEsc = W("p13_2", "Yuri"), W("p13_2", "profec"), W("p13_2", "Escucha")

# foco que parpadea a descargas: saltos secos (dos claves con la misma t = salto, atlas3d_capas.md §2.1)
_c1_chis = [(.00, .22), (.07, 1.15), (.15, .35), (.21, 1.0), (.34, .18), (.40, 1.25), (.52, .3), (.58, 1.05), (.71, .2),
            (.76, 1.2)]                                       # (segundos desde «torturó», fuerza del foco)
_c1_opF, _c1_rojo = [[tDir - .05, 1.0]], [[tTor - .01, 0]]
for dt, k in _c1_chis:
    _c1_opF += [[tTor + dt, _c1_opF[-1][1]], [tTor + dt, k]]
    # destellos rojos en la sala, a contratiempo del foco (cuando el foco cae, sube el rojo de la descarga)
    _c1_rojo += [[tTor + dt, _c1_rojo[-1][1]], [tTor + dt, 0 if k > .9 else 70]]
_c1_opF += [[tMat - .02, _c1_opF[-1][1]], [tMat - .02, 1.5], [tMat + .1, 1.5], [tMat + .1, 0]]   # última descarga y se apaga
_c1_rojo += [[tMat - .02, _c1_rojo[-1][1]], [tMat - .02, 120], [tMat + .25, 0]]

capas = [
    MAPA(CE, textura=TEX_CE, gris=[[g0, .1], [tSala, .1], [tSala + .8, .22], [tPro, .22], [g1, .14]]),
    # «Camp Edward»: la PLACA DEL TÍTULO del propio cartel sube con glow ámbar (el nombre que dice la voz, U9)
    dict(tipo="losa", poligono=PLACA_CE, tinteK=.03, grosor=.5, canto="#1c2018", brillo=AMBAR, brilloAncho=1.6,
         elev=[[tCamp - .1, 0], [tCamp + .6, .9], [tSuj + .3, .9], [tSuj + 1.0, 0]],
         sale=[[tCamp - .15, 0], [tCamp + .25, 1], [tSuj + .8, 1], [tSuj + 1.05, 0]],
         op=[[tCamp - .2, 0], [tCamp - .15, 1], [tSuj + 1.05, 1], [tSuj + 1.1, 0]]),
    # «sala de interrogatorios»: la sala APD INTERROGATION con su contorno REAL y glow ROJO; en «matarlo» se apaga (oscuro)
    dict(tipo="losa", poligono=SALA_CE, tinteK=.03, grosor=.8, canto="#1a1d16", brillo=ROJO, brilloAncho=2.0,
         elev=[[tSala - .1, 0], [tSala + .7, 1.2], [tEsc + .2, 1.2], [g1 - .05, 0]],
         sale=[[tSala - .15, 0], [tSala + .3, 1], [tEsc + .7, 1], [g1 - .02, 0]],
         op=[[tSala - .2, 0], [tSala - .15, 1], [g1 - .02, 1], [g1, 0]],
         oscuro=[[tMat, 0], [tMat + .3, .4]], brilloK=[[tMat, 1], [tMat + .3, .3]]),
    # «de la pirámide»: la placa amarilla «APD INTERROGATION» del cartel sube un palmo (A.P.D. = la pirámide)
    dict(tipo="losa", poligono=ROT_APD, tinteK=.03, grosor=.4, canto="#3a3214", brillo=AMBAR, brilloAncho=1.2,
         elev=[[tPir - .1, 0], [tPir + .5, .7], [tDir + .2, .7], [tDir + .8, 0]],
         sale=[[tPir - .15, 0], [tPir + .2, 1], [tDir + .6, 1], [tDir + .85, 0]],
         op=[[tPir - .2, 0], [tPir - .15, 1], [tDir + .85, 1], [tDir + .9, 0]]),
    dict(tipo="polvo", poligono=SALA_CE, t0=tSala - .05, dur=.8, n=34, tam=1.1, vel=1.1, sube=.8, vida=1.4,
         color="#8f9180", trozos=0, op=.6, semilla=13),
    # «Aquí,»: ping ámbar en el LED verde de la sala (el ícono del punto es el LED del propio cartel)
    dict(tipo="nova", u=LED_CE[0], v=LED_CE[1], radio=2.6, t0=tAqui, t1=tAqui + 1.0, cada=1.1, color=AMBAR,
         intensidad=25, dy=.05),
    # ★ «director» → se enciende el foco de interrogatorio sobre la sala · «torturó» → parpadea a descargas ·
    #   «matarlo» → última descarga y se apaga. Luz de verdad (SpotLight) + cono; pide `noche` (escena)
    dict(tipo="haz", desde=[.237, .65, 15], camina=[[tDir, SALA_C[0], SALA_C[1]]],
         t0=tDir, t1=tMat + .6, radio=3.4, radioFin=3.4, color=HUESO, intensidad=170, op=_c1_opF,
         estrella="«torturó hasta matarlo» → foco de interrogatorio que parpadea a descargas y se apaga → principio 2"),
    dict(tipo="luz", xyz=_xyz_ce(SALA_C[0], SALA_C[1], 3.4), color=ROJO, intensidad=_c1_rojo, dist=10, decae=1.5),
    # «matarlo»: la descarga final, un anillo rojo seco en la sala (un solo golpe)
    dict(tipo="nova", u=SALA_C[0], v=SALA_C[1], radio=3.2, t0=tMat - .02, t1=tMat + .8, cada=1.1, color=ROJO,
         intensidad=60, dy=.05),
    # ★ «profecía» → de la sala a oscuras nace la luz MORADA del Éter («Ella») y suelta una onda; «Escucha» → otra más ancha
    dict(tipo="luz", xyz=_xyz_ce(SALA_C[0], SALA_C[1], 4.2), color=MORADO, halo="rgba(163,92,255,.9)", haloTam=9,
         haloMax=70, dist=22, decae=1.3,
         intensidad=[[tYuri - .1, 0], [tYuri + .9, 18], [tPro, 30], [tPro + .25, 75], [tPro + .8, 40], [tEsc, 42],
                     [tEsc + .2, 85], [tEsc + .7, 45], [g1 - .35, 20], [g1, 0]]),
    dict(tipo="nova", u=SALA_C[0], v=SALA_C[1], radio=9.0, t0=tPro, t1=tPro + 1.0, cada=1.1, color=MORADO,
         intensidad=45, dy=.05,
         estrella="«profecía» → la sala a oscuras suelta la luz morada del Éter en ondas; «Escucha» → la onda más ancha → "
                  "principio 5"),
    dict(tipo="nova", u=SALA_C[0], v=SALA_C[1], radio=15.0, t0=tEsc, t1=g1, cada=1.1, color=MORADO, intensidad=40, dy=.05),
]
# cámara: placa del título (cerca, inclinada) → vuelo por encima del cartel → se posa en la sala con un giro a la izquierda que
# se va cerrando hasta la descarga → se abre despacio para la onda morada. incl 50-64, desenfoque siempre.
cam = [dict(t=g0,         u=.80,  v=.80,  dist=30,   incl=63, giro=9),
       dict(t=tCamp,      u=.815, v=.825, dist=26,   incl=63, giro=7),
       dict(t=tSuj + .5,  u=.52,  v=.64,  dist=50,   incl=64, giro=-3),
       dict(t=tAqui + .5, u=.212, v=.69,  dist=27,   incl=57, giro=-13),
       dict(t=tPir + .55, u=.215, v=.69,  dist=23.5, incl=56, giro=-16),
       dict(t=tTor - .35, u=.218, v=.686, dist=20.5, incl=55, giro=-18),    # «Pernell»: sala al centro; a su derecha solo líneas (ahí el sello 2D)
       dict(t=tTor + .25, u=.225, v=.700, dist=17.5, incl=51, giro=-20),    # «torturó»: empuje seco hacia la sala
       dict(t=tMat + .6,  u=.226, v=.703, dist=16.5, incl=50, giro=-21.5),
       dict(t=tPro,       u=.228, v=.686, dist=19,   incl=58, giro=-16),
       dict(t=g1,         u=.232, v=.692, dist=23,   incl=62, giro=-12)]
toma("C1_interrogatorio", g0, g1, capas, cam, sol=[-30, 70, 40],
     noche=[[g0, .1], [tDir - .1, .1], [tDir + .5, .55], [tMat, .55], [tMat + .3, .8], [tPro, .8], [tEsc + .5, .6],
            [g1, .45]],
     desenfoque=[[g0, 7], [tCamp, 7], [tSuj + .5, 6], [tAqui + .5, 8], [tTor, 9], [tMat + .6, 9], [tPro, 8], [g1, 7]],
     focoRango=.2,
     anclas=dict(placa=[.858, .902, 1.0], rotulo=[*UVPX(CE, 244, 787), 1.0],
                 sala=[*SALA_C, 2.4], led=[*LED_CE, 2.2]),
     estrella=["«torturó hasta matarlo» → foco de interrogatorio que parpadea a descargas y se apaga → principio 2",
               "«profecía» → la sala a oscuras suelta la luz morada del Éter en ondas; «Escucha» → la onda más ancha → "
               "principio 5"])


# ===================================================================== C2_submarino (p09_1, de «Huyó» a «Ella»; minimapa de Terminus)
# Dirección frase por frase (flujo disenar-tomas-3d, 3-dic). Medidas con cv2 sobre mapas/terminus.jpg (2048²):
# atlas/_dirigir/C2_submarino/medir.py (contorno del muelle) y rutas.py (cada tramo por AGUA, la media vuelta 50 px dentro
# del límite rojo). Fuentes del lugar: wiki «No Mo' Modi», paso 6 («Modi and her sub has been brought and docked in the bay
# behind the Bio Lab») + «Submarine Pier Cutscene» de Terminus (Zombies) + el minimapa SUBTERRÁNEO de la wiki
# (Terminus_Underground_Minimap_BO6), donde el pasillo del Bio Lab sale al norte justo a esta dársena en U.
#  «Huyó en un minisubmarino»    → de la dársena sale un rastro ÁMBAR punteado mar adentro, al NNO, hasta casi el LÍMITE
#                                  ROJO del mapa; la cabeza luminosa es el minisubmarino. La ruta exacta de la huida no está en
#                                  ninguna fuente: es ESQUEMA (sin etiqueta en 3D).
#  «con las ojivas»              → la cabeza del contacto se tiñe con un halo MORADO (las ojivas de Éter de Peck).
#  «Pero S.A.M.»                 → anillo morado de señal sobre el contacto, ya frenado junto al borde del mapa.
#  ★ «hackeó el rumbo»           → la ruta se CORROMPE: parpadea ámbar ↔ morado con copias desplazadas morada y roja y un
#                                  apagón del mapa (glitch); queda morada y da MEDIA VUELTA en horquilla hacia la isla.
#  «y la devolvió aquí, al muelle» → el muelle sube en losa (contorno REAL) con glow ámbar en «aquí» y destello en «muelle»; el
#                                  contacto atraca en la dársena y sale un PULSO ROJO (alerta: lo que viene es el Paciente 13).
# Cámara lateral desde el ESTE (giro 78 → 96: muelle a la izquierda, límite del mapa a la derecha), incl 52-57: abre con la
# huida (dist 18,5 → 22,5), casi quieta en el glitch y empuja al muelle (15,5), donde sigue la cinemática real («Ella abrió…»).
TM = "terminus"
_pxC2 = lambda pts: [UVPX(TM, x, y) for x, y in pts]
MUELLE_POL = _pxC2([(945, 651), (940, 664), (940, 803), (981, 803), (982, 809), (1036, 809), (1037, 803), (1075, 803),
                    (1074, 655), (1069, 650), (1059, 650), (1050, 661), (964, 661), (958, 651)])    # cv2: trazo exterior
HUIDA = _pxC2([(996, 706), (992, 662), (983, 606), (971, 540), (960, 474), (954, 432), (951, 406)])          # dársena → NNO
VUELTA = _pxC2([(951, 406), (954, 390), (964, 381), (977, 381), (988, 390), (994, 409), (998, 442), (1002, 495),
                (1006, 555), (1011, 610), (1015, 652), (1014, 684), (1009, 705)])                          # horquilla → dársena
GIRO_SUB, ATRACA = VUELTA[0], VUELTA[-1]
LIMITE = UVPX(TM, 951, 355)                                     # la línea roja del límite del mapa, sobre la media vuelta


def _correC2(pts, du, dv):
    """copia desplazada de una ruta (las «réplicas» del glitch)."""
    return [[round(u + du, 4), round(v + dv, 4)] for u, v in pts]


def _rastroC2(ruta, t0, dur, color, borde, op, punta=None, **kw):
    """`ruta` punteada fina (rastro de sonar); punta = (color centro, color borde) de la cabeza o None = sin cabeza."""
    c = dict(tipo="ruta", ruta=ruta, t0=t0, dur=dur, color=color, borde=borde, ancho=.24, guion=.7, hueco=.45, op=op)
    if punta:
        c.update(puntaColor=punta[0], puntaColor2=punta[1])
    else:
        c["punta"] = False
    c.update(kw)
    return c


g0, g1 = W("p09_1", "Huy"), W("p09_1", "Ella")
tOj, tPe, tSam = W("p09_1", "ojivas"), W("p09_1", "Pero"), W("p09_1", "S.A.M")
tHa, tRu, tDe = W("p09_1", "hacke"), W("p09_1", "rumbo"), W("p09_1", "devolvi")
tAq, tMu = W("p09_1", "aqu"), W("p09_1", "muelle")
iT0, iDur = g0 + .1, tPe + .3 - (g0 + .1)                       # la ida llega (frenando) al borde en «Pero» + .3
vT0 = tRu - .07                                                  # la vuelta arranca en «rumbo» …
vDur = tMu - .05 - vT0                                           # … y atraca justo en «muelle»
cadaC2 = max(.35, min(.9, round(tHa - tSam, 3)))               # 2 anillos de señal: «S.A.M.» y «hackeó»
PUNTA_AMBAR = ("rgba(255,214,140,1)", "rgba(242,177,52,0)")
PUNTA_MORADA = ("rgba(228,200,255,1)", "rgba(163,92,255,0)")
DU, DV = .0025, -.0015                                           # desplazamiento de las réplicas (≈ .25 unidades)

capas_C2 = [
    MAPA(TM, oscuro=[[tHa - .05, 0], [tHa, .28], [tHa + .08, .06], [tHa + .14, .24], [tRu, .12], [tAq - .1, .12],
                     [tAq + .3, 0]]),                            # apagón del glitch (≤ .3: el mapa sigue a la vista)
    # «al muelle»: la dársena en U sube en losa con su contorno REAL y glow ámbar en «aquí»; destello en «muelle»
    dict(tipo="losa", poligono=MUELLE_POL, tinteK=.03, grosor=.6, canto="#14120e", brillo=AMBAR, brilloAncho=1.3,
         elev=[[tAq - .02, 0], [tAq + .3, .9]], sale=[[tAq - .08, 0], [tAq + .15, 1]], op=[[tAq - .1, 0], [tAq - .08, 1]],
         brilloK=[[tMu - .12, 1], [tMu, 1.9], [tMu + .2, 1.1]], ancla="muelle_losa"),
    dict(tipo="polvo", poligono=MUELLE_POL, t0=tAq - .02, dur=.6, n=26, tam=1.0, vel=.9, sube=.6, vida=1.2, trozos=0,
         color="#c8d2d4", op=.55, semilla=9),
    # «Huyó en un minisubmarino»: rastro ámbar de la dársena al borde del mapa (la cabeza = el minisubmarino)
    _rastroC2(HUIDA, iT0, iDur, AMBAR, "#2a1a05",
              [[tSam - .04, 1], [tSam + .01, .15], [tSam + .07, 1], [tHa - .2, 1], [tHa - .15, .05], [tHa - .09, .85],
               [tHa, .85], [tHa + .05, 0]], punta=PUNTA_AMBAR),
    # «con las ojivas»: halo morado que viaja con el contacto (misma ruta y tiempos, trazo invisible; cabeza aditiva)
    _rastroC2(HUIDA, iT0, iDur, MORADO, MORADO, [[tOj - .05, 0], [tOj + .25, 1], [tHa + .1, 1], [tRu - .05, 0]],
              punta=PUNTA_MORADA, ancho=.004),
    # ★ «hackeó el rumbo»: la MISMA ruta en morado entra a golpes y se queda; réplicas desplazadas morada y roja
    _rastroC2(HUIDA, iT0, iDur, MORADO, "#1a0830",
              [[tSam - .04, 0], [tSam + .01, 1], [tSam + .07, 0], [tHa - .2, 0], [tHa - .15, 1], [tHa - .09, .2], [tHa, .2],
               [tHa + .05, 1], [tHa + .11, .35], [tHa + .17, 1], [tDe, 1], [tAq, .45]], estrella=True),
    _rastroC2(_correC2(HUIDA, DU, DV), iT0, iDur, MORADO, "#1a0830",
              [[tSam, 0], [tSam + .03, .9], [tSam + .08, 0], [tHa - .02, 0], [tHa + .02, .9], [tHa + .08, 0], [tHa + .22, 0],
               [tHa + .25, .7], [tHa + .3, 0]], estrella=True),
    _rastroC2(_correC2(HUIDA, -DU, -DV), iT0, iDur, ROJO, "#2a0806",
              [[tHa - .18, 0], [tHa - .15, .8], [tHa - .1, 0], [tHa + .08, 0], [tHa + .11, .8], [tHa + .16, 0]], estrella=True),
    # «Pero S.A.M.» / «hackeó»: anillo de señal morado sobre el contacto (uno en cada palabra)
    dict(tipo="nova", u=GIRO_SUB[0], v=GIRO_SUB[1], radio=2.4, color=MORADO, t0=tSam - .02, t1=tSam - .02 + 2 * cadaC2 - .02,
         cada=cadaC2, intensidad=35, dy=.2),
    # «el rumbo… la devolvió aquí»: media vuelta en horquilla y regreso a la dársena, ya en morado (lo lleva S.A.M.)
    _rastroC2(VUELTA, vT0, vDur, MORADO, "#1a0830", 1, punta=PUNTA_MORADA, estrella=True),
    # «al muelle»: atraca → pulso ROJO en la dársena (sigue la cinemática real)
    dict(tipo="nova", u=ATRACA[0], v=ATRACA[1], radio=3.0, color=ROJO, t0=tMu, t1=g1, cada=1.6, intensidad=45, dy=.2),
]
cam_C2 = [dict(t=g0, u=.4870, v=.318, dist=18.5, incl=55, giro=78),           # el muelle y la boca de la dársena
          dict(t=tPe + .3, u=.4840, v=.262, dist=22.5, incl=52, giro=85),     # abre con la huida: muelle ↔ límite del mapa
          dict(t=tRu, u=.4840, v=.258, dist=22.8, incl=52, giro=87),          # casi quieta durante el glitch
          dict(t=g1, u=.4910, v=.334, dist=15.5, incl=57, giro=96)]           # empuja al muelle (la cinemática sigue ahí)
toma("C2_submarino", g0, g1, capas_C2, cam_C2, sol=[35, 70, 25], desenfoque=[[g0, 7], [tRu, 7.5], [g1, 9]], focoRango=.2,
     anclas=dict(muelle=[*ATRACA, 1.4], vuelta=[*GIRO_SUB, 1.0], limite=[*LIMITE, .3]),
     estrella="«hackeó el rumbo» → la ruta ámbar de la huida se corrompe en morado (parpadeo ámbar↔morado, réplicas "
              "desplazadas morada y roja, apagón del mapa) y da media vuelta en horquilla hasta el muelle → principio 2")


# ===================================================================== C3_contencion (p03b_0 · Reckoning T2 · el Forsaken encerrado)
# Voz (735,55-744,89): «En Black Ops 6 lo tenían ENCERRADO AQUÍ, en la CONTENCIÓN de entidades oscuras de Reckoning.
# S.A.M. lo TORTURABA para que FABRICARA los POTENCIADORES.» · p03b_1 (la fuga en el Uber Klaus y el Gorgofex) = CLIPS REALES.
# Modo: interior sobre su MAPA ORIGINAL (§3.5), sin 3D grande. Forma desde su fuente: minimapa del juego «T2 Dark Entity
# Containment» (mapas/reck_t2, 2048², sin letras). El recinto central RAYADO = la cámara/jaula del Forsaken (wiki «Reckoning
# (Zombies)»: «beneath the Forsaken's cage… the back of the Forsaken's chamber»; investigacion.md n.º 3 y C-2). Contorno con cv2
# (HSV del rayado café, cierre 11 + apertura 31, approxPolyDP 4 px) y anillo = casco convexo del recinto dilatado 46 px:
# atlas/_dirigir/C3_contencion/contorno.py · puntos de suelo medidos dentro del borde rojo de la sala y lejos del anillo: puntos.py.
# «potenciadores» = los POWER-UPS (wiki «Kazimir Zykov»: «having him conjure up power ups and announce them»), NO las GobbleGum:
# en la capa 2D salen volando de la cámara los 4 que la wiki pone en Reckoning (Max Ammo, Insta-Kill, Nuke, Fire Sale).
# Forma (U7): sin ruta interna ni recorrido; órbita lenta de 45° (giro −24 → 21) que se acerca de la sala entera a la cámara
# y se para en «torturaba»; ★ = el verbo le pasa al mapa: el campo de contención se CIERRA en «encerrado» y DESCARGA en «torturaba».
import math

C3_POL = [[.4312, .4009], [.3906, .4443], [.3916, .4897], [.4072, .5078], [.4009, .5161], [.4014, .5229], [.4136, .5303],
          [.4258, .5259], [.4951, .5962], [.5093, .6006], [.543, .5967], [.5908, .5479], [.5908, .5181], [.584, .5063],
          [.5845, .4961], [.5229, .4346], [.5054, .4209], [.4966, .4082], [.4897, .4062], [.48, .4097], [.4619, .3989]]
C3_ANI = [[.4199, .3813], [.3813, .4185], [.3687, .4385], [.3691, .4932], [.3818, .5347], [.4897, .6187], [.5132, .623],
          [.5537, .6167], [.6006, .5723], [.6123, .5552], [.6138, .5176], [.6035, .4839], [.5073, .3882], [.4629, .3765],
          [.4336, .3765]]
C3_C = UVPX("reck_t2", 1003, 1021)                    # centroide del recinto rayado (cv2)
C3_PU = {"max_ammo": [.60, .395], "insta_kill": [.645, .50], "nuke": [.40, .585], "fire_sale": [.33, .46]}   # suelo de la sala
C3_ROT = [.62, .42]                                   # suelo NE de la sala: rótulo «CONTENCIÓN DE ENTIDADES OSCURAS»


def _c3_anillo(ani):
    """ruta del anillo para `valla_fosforo_t2` (polilínea ABIERTA: sus puntas se desvanecen el 22 % del largo). Una vuelta
    + 28,2 % de solape (largo = L/.78): donde se pisan las dos puntas, smoothstep(x) + smoothstep(1−x) = 1 → el anillo sale
    CERRADO y parejo. Empieza .141·L antes del punto más al sur: el golpe (mitad de la ruta) cae al NORTE y los dos frentes
    se cierran al SUR, de cara a la cámara. Devuelve (ruta, golpe, barrotes, [puntos NE, SE, SO, NO del anillo])."""
    pts = [tuple(p) for p in ani] + [tuple(ani[0])]
    acum = [0.0]
    for a, b in zip(pts, pts[1:]):
        acum.append(acum[-1] + math.hypot((b[0] - a[0]) * 100, (b[1] - a[1]) * 100))   # MAPA = D = 100 (mapa cuadrado)
    L = acum[-1]

    def en(s):
        s %= L
        i = next(k for k in range(len(pts) - 1) if acum[k + 1] >= s)
        f = (s - acum[i]) / ((acum[i + 1] - acum[i]) or 1)
        return [round(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, 4), round(pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f, 4)]
    muestras = [k * .25 for k in range(int(L / .25))]
    s_sur = max(muestras, key=lambda s: en(s)[1])
    s0, s1 = s_sur - .141 * L, s_sur - .141 * L + L / .78
    vert = sorted(acum[i] + n * L for i in range(len(pts) - 1) for n in (-1, 0, 1, 2) if s0 < acum[i] + n * L < s1)
    ruta = [en(s0)] + [en(s) for s in vert] + [en(s1)]
    cu, cv = C3_C

    def hacia(ang):                                   # punto del anillo en esa dirección (0 = este, 90 = sur, en u-v)
        return en(min(muestras, key=lambda s: abs((math.degrees(math.atan2(en(s)[1] - cv, en(s)[0] - cu)) - ang + 180) % 360 - 180)))
    return ruta, en(s0 + L / .78 / 2), round(L / round(L / 1.1), 4), [hacia(a) for a in (-45, 45, 135, -135)]


C3_RUTA, C3_GOLPE, C3_BARROTES, C3_HACES = _c3_anillo(C3_ANI)


def c3_contencion():
    k = "p03b_0"
    g0, g1 = F(k) - .2, E(k)                                         # termina en E(p03b_0): luego, clips reales de la fuga
    tBO, tEn, tAq, tCo = W(k, "Black"), W(k, "encerrado"), W(k, "aqu"), W(k, "contenci")
    tRe, tSam, tTo, tFa, tPo = W(k, "Reckoning"), W(k, "S.A.M"), W(k, "torturaba"), W(k, "fabricara"), W(k, "potenciadores")
    cu, cv = C3_C
    capas = [
        MAPA("reck_t2", gris=[[g0, .1], [tCo, .1], [tCo + .8, .2]]),
        # «aquí» → la cámara del Forsaken sube con su contorno REAL y glow morado (U3); latidos del glow en «torturaba»
        dict(tipo="losa", poligono=C3_POL, textura=f"{R}/mapas/reck_t2.jpg", tinteK=.03, grosor=1.0,
             elev=[[tAq - .05, 0], [tAq + .75, 1.5]], sale=[[tAq - .1, 0], [tAq + .35, 1]], brillo=MORADO, brilloAncho=2.4,
             brilloK=[[tTo, 1], [tTo + .15, 1.9], [tTo + .4, 1], [tTo + .55, 1.9], [tTo + .8, 1], [tFa, 1]]),
        dict(tipo="polvo", poligono=C3_POL, t0=tAq, dur=.8, n=50, tam=1.6, vel=1.4, sube=1.2, color="#cfc4b4", semilla=31),
        # ★ «encerrado» → el campo de contención nace al norte y se CIERRA al sur, alrededor de la cámara (principio 2);
        #   en «torturaba» el golpe lo recorre como una descarga
        dict(tipo="valla_fosforo_t2", ruta=C3_RUTA, golpe=C3_GOLPE, t0=tEn, dur=.95, t=tTo, alto=3.4, color=MORADO,
             barrotes=C3_BARROTES, estrella=True),
        # «S.A.M. lo torturaba» → cuatro haces del campo se clavan en el prisionero (uno tras otro) y parpadean con cada descarga
        *[dict(tipo="mirada", de=d, a=[cu, cv], dyDe=3.4, dyA=.9, t0=tSam + .1 + i * .12, dur=.42, t1=tFa - .05,
               color="#c89bff", ancho=.1, estrella=True,
               op=[[tTo, 1], [tTo + .12, .3], [tTo + .24, 1], [tTo + .52, .35], [tTo + .64, 1]])
          for i, d in enumerate(C3_HACES)],
        # «fabricara» → la cámara suelta un pulso ámbar: de ahí salen los potenciadores (2D: íconos reales que vuelan al suelo)
        dict(tipo="nova", u=cu, v=cv, radio=6, t0=tFa - .02, t1=tFa + 1.15, cada=1.6, color=AMBAR, intensidad=40, dy=.1),
    ]
    cam = [dict(t=g0, u=.485, v=.515, dist=66, incl=60, giro=-24),
           dict(t=tEn, u=.487, v=.51, dist=60, incl=58, giro=-18),          # la sala entera, con su borde rojo original
           dict(t=tCo + .4, u=.489, v=.503, dist=42, incl=53, giro=-2),      # se acerca a la cámara mientras sube
           dict(t=tTo, u=.4897, v=.4995, dist=36, incl=50, giro=12),         # parada: la tortura se lee quieta
           dict(t=tPo, u=.4899, v=.4985, dist=37.5, incl=51, giro=18),
           dict(t=g1, u=.49, v=.4975, dist=40, incl=53, giro=21)]            # se abre un poco: sitio para los íconos
    toma("C3_contencion", g0, g1, capas, cam, sol=[-35, 72, 25], focoRango=.2,
         desenfoque=[[g0, 7], [tCo + .4, 8.5], [g1, 8.5]],
         estrella=["«encerrado» → el campo de contención morado nace al norte y se cierra alrededor de la cámara del Forsaken "
                   "→ principio 2",
                   "«torturaba» → cuatro haces del campo se clavan en el prisionero y el campo descarga (golpe) → principio 2",
                   "«potenciadores» → los power-ups reales (Max Ammo, Insta-Kill, Nuke, Fire Sale) salen volando de la cámara "
                   "(capa 2D) → principio 1"],
         anclas=dict(celda=[cu, cv, .5], sala=[*C3_ROT, .3], sam=[*C3_HACES[2], 3.6],      # SO del anillo (rótulo «izq»)
                     **{f"pu_{n}": [*p, .2] for n, p in C3_PU.items()}))


c3_contencion()


# ===================================================================== C4_bufanda (p01b_0: «Y en Black Ops 6…» → «catalogada»)
# Mapa = minimapa ORIGINAL de Reckoning T1 (BO6; mapas/reck_t1.jpg, 2048 px), plano, inclinado, desenfoque siempre (§3.5 interior).
# Medidas con cv2 sobre ese mapa (atlas/_dirigir/C4/medir*.py → medidas.json, hojas medidas_full.jpg / escritorio_check.jpg):
#   PISO_T1       borde del piso caminable de T1 (relleno desde el centro; 56 vértices; empieza en la esquina de la oficina)
#   OFICINA_T1    el ala NE en rombo (relleno con sus 2 puertas cerradas a línea)
#   ESCRITORIO_T1 la «C» blanca del escritorio (relleno desde fuera tras cerrar k=3; 2238 px²)
#   BUFANDA_T1    dentro de la «C» (8,8 px del borde): ahí está la ficha S.A.M. de la bufanda en el clip real (scene-102)
# La oficina = «T1 DIRECTOR'S OFFICE» se ubicó con cuadros del juego (Gf4lSS1U6E0, 337-348 s: rótulo de la interfaz con rumbo
# 288 + orientación del escritorio frente al jugador). La wiki no abrió (Cloudflare): confianza media-alta, ver riesgos.
# Dirección, frase por frase (tiempos = palabras de la voz):
#   «Y en Black Ops 6»              plano general de TODO el piso T1 desde el ESE (giro 58, incl 61): el mapa tal cual, deriva lenta
#   «esa bufanda aparece aquí» ★    la foto de expediente de Monty con su bufanda roja cae girando, bota y se posa en el
#                                   escritorio justo en «aquí» (bocanada de polvo de papel)
#   «en Reckoning»                  una ruta ámbar corre por el borde REAL de la planta T1 (toda la planta = Reckoning) y se apaga
#   «en el escritorio»              la «C» del escritorio sube en losa con GLOW rojo y se lleva la foto encima
#   «de la oficina del Director»    el ala de la oficina sube DEBAJO con GLOW ámbar y recoge al escritorio; la cámara entra en picada
#   «catalogada»                    corte al clip REAL del escritorio (scene-102) con la cámara aún en movimiento hacia la foto
PISO_T1 = [UVPX("reck_t1", x, y) for x, y in (
    (1658, 701), (1498, 537), (1478, 565), (1357, 543), (1295, 481), (1300, 415), (1224, 415), (1224, 357), (1157, 369),
    (958, 357), (932, 391), (830, 380), (819, 402), (588, 402), (408, 585), (408, 883), (355, 884), (355, 951), (378, 952),
    (378, 1016), (355, 1018), (355, 1030), (378, 1032), (378, 1121), (352, 1123), (378, 1130), (378, 1317), (363, 1319),
    (408, 1366), (409, 1459), (473, 1523), (439, 1570), (440, 1597), (474, 1629), (501, 1629), (548, 1597), (615, 1663),
    (687, 1663), (687, 1504), (807, 1477), (816, 1377), (928, 1375), (928, 1351), (987, 1291), (1158, 1291), (1160, 1383),
    (1257, 1383), (1386, 1244), (1385, 793), (1400, 792), (1483, 876), (1574, 786), (1626, 823), (1669, 780), (1632, 742),
    (1658, 701))]
OFICINA_T1 = [UVPX("reck_t1", x, y) for x, y in (
    (1350, 536), (1319, 570), (1325, 583), (1256, 658), (1480, 879), (1579, 786), (1629, 826), (1672, 783), (1632, 736),
    (1661, 698), (1505, 537), (1495, 534), (1469, 563))]
ESCRITORIO_T1 = [UVPX("reck_t1", x, y) for x, y in (
    (1519, 677), (1466, 731), (1491, 757), (1506, 742), (1496, 732), (1496, 729), (1516, 709), (1529, 719), (1544, 703))]
BUFANDA_T1 = UVPX("reck_t1", 1497, 712)


def _c4_bufanda():
    g0, g1 = F("p01b_0"), W("p01b_0", "catalogada")
    tEsa = W("p01b_0", "esa")                 # «esa bufanda aparece aquí»: la foto cae y se posa en «aquí»
    tRk = W("p01b_0", "en", 1)                # «en Reckoning»
    tEsc = W("p01b_0", "escritorio")          # «en el escritorio»
    tOfi = W("p01b_0", "oficina")             # «de la oficina del Director»
    aterriza = tEsa + .9
    e0 = tEsc - .08
    capas = [
        MAPA("reck_t1", textura=(f"{R}/mapas/reck_t1_4k.jpg" if os.path.exists(os.path.join(V, "mapas", "reck_t1_4k.jpg"))
                                 else f"{R}/mapas/reck_t1.jpg")),   # Real-ESRGAN ×4 si ya se hizo (al final, dist 26)
        # ---- losas (2 arriba como mucho): la oficina sube DEBAJO del escritorio y lo recoge (mismos tramos: van juntas)
        dict(tipo="losa", poligono=OFICINA_T1, grosor=1.0, tinteK=.03, brillo=AMBAR, brilloAncho=2.0, canto="#202422",
             op=[[tOfi - .05, 0], [tOfi, 1]], sale=[[tOfi, 0], [tOfi + .45, 1]], elev=[[tOfi, 0], [tOfi + .7, 1.4]]),
        dict(tipo="losa", poligono=ESCRITORIO_T1, grosor=.9, tinteK=.03, brillo=ROJO, brilloAncho=1.2, canto="#2a1612",
             op=[[e0 - .05, 0], [e0, 1]], sale=[[e0, 0], [e0 + .4, 1]],
             elev=[[e0, 0], [e0 + .6, 1.0], [tOfi, 1.0], [tOfi + .7, 2.4]],
             brilloK=[[e0, 2.4], [tOfi, 2.4], [tOfi + .7, 1.0]]),        # glow lleno aunque aún no esté en su elev máxima
        # ---- rutas y polvo
        dict(tipo="ruta", ruta=PISO_T1, t0=tRk, dur=1.2, color=AMBAR, borde="#3a2a08", ancho=.5, guion=1.6, hueco=.9,
             dy=.05, punta=False, op=[[tEsc - .1, 1], [tOfi - .1, 0]]),
        dict(tipo="polvo", u=BUFANDA_T1[0], v=BUFANDA_T1[1], radio=.016, t0=aterriza, dur=.5, n=26, tam=1.3, vel=1.3,
             sube=.7, vida=1.2, color="#e8dcc4", trozos=0, op=.75, semilla=41),
        dict(tipo="polvo", poligono=ESCRITORIO_T1, t0=e0, dur=.5, n=20, tam=.9, vel=1.0, sube=.8, vida=1.1,
             color="#cfc4b4", trozos=0, op=.7, semilla=42),
        dict(tipo="polvo", poligono=OFICINA_T1, t0=tOfi, dur=.7, n=46, tam=1.8, vel=1.4, sube=1.0, vida=1.5,
             color="#b9b4a8", trozos=0, op=.8, semilla=43),
        # ---- ★ «esa bufanda» → la foto de expediente de Monty CON su bufanda roja cae en el escritorio (principio 1)
        dict(tipo="lamina", imagen=f"{R}/pegatinas/monty_bufanda.jpg", u=BUFANDA_T1[0], v=BUFANDA_T1[1], ancho=3.4,
             giro=30, t0=tEsa, dur=.9, alto=10, dy=.3, borde=HUESO, grueso=.08, estrella=True),
    ]
    camara = [
        dict(t=g0, u=.535, v=.468, dist=70, incl=61, giro=58, y=0),
        dict(t=aterriza, u=.555, v=.456, dist=67.5, incl=60, giro=56, y=0),
        dict(t=tRk + 1.0, u=.585, v=.442, dist=63, incl=59, giro=54, y=0),
        dict(t=tEsc + .52, u=.665, v=.395, dist=46, incl=56, giro=48, y=1.0),
        dict(t=tOfi + .7, u=.71, v=.36, dist=33, incl=54, giro=43, y=2.2),
        dict(t=g1, u=.728, v=.35, dist=26.5, incl=52.5, giro=40, y=3.0),
        dict(t=g1 + .5, u=.733, v=.348, dist=21, incl=51.5, giro=38, y=3.2),   # más allá del corte: la cámara no frena en «catalogada»
    ]
    toma("C4_bufanda", g0, g1, capas, camara, sol=[-40, 70, 30],
         desenfoque=[[g0, 7], [tRk + 1.0, 7], [tOfi + .7, 8], [g1, 8.5]], focoRango=.2,
         estrella="«esa bufanda» → la foto de expediente de Monty con su bufanda roja cae girando y se posa en el escritorio "
                  "del Director, que luego sube con ella (losa roja) sobre la oficina (losa ámbar) → principio 1")


_c4_bufanda()


if __name__ == "__main__":
    json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
    print(len(LISTA), "tomas:", ", ".join(f"{k} {a:.1f}-{b:.1f}" for k, (a, b) in LISTA.items()))
