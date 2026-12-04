# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D para «Las 3 BANDAS de WoW Forever» (2-dic-2026). Primera fusión kit Atlas 3D × secuencia YT.
Cada toma se escribe en SEGUNDOS GLOBALES del video, anclada a las PALABRAS de la voz (timeline.json): si cambia la voz,
se vuelve a correr y todo cae en su sitio. `toma()` lo pasa a tiempo local; el MP4 entra en efectos.py como FX tipo="video".
Mapas: ../mapas (teselas Wowhead Forever, `_mapas.py`; relieve `_relieve.py`); puntos: ../_pins.json (lienzo) → u,v con _rects.json.
  python atlas/tomas.py                → atlas/tomas/*.json + atlas/tomas/_lista.json (ventanas globales)
  python nucleo/atlas3d/render.py videos/wow_bandas_9dic/atlas/tomas/<n>.json videos/wow_bandas_9dic/atlas/render/<n>.mp4
Tomas (16, rediseño del 2-3 dic, estilo «Azeroth Mapped Out»; código de `_dirigir/resultado/`): K1_tres_puertas ·
K2_prision_hyjal · K2b_cima_nordrassil · K3_hyjal_pie · K4_marjal · K5_alianza_este · K6a_rn_windsor · K6a2_rn_jefes ·
K7a_mazthoril · K7b_cruce · K6b_cumbre_drakkisath · K6c_cumbre_horda · K8_horda_mundo · K9_craneos · K10_guarida.
Respaldo de antes del rediseño: `_tomas_antes_rediseno.py`. Sin modelo de Onyxia (no existe en wx/): ella sale en clips; aquí solo crías (Vuelo Negro) y Brasaliza = dragón negro.
"""
import json
import os
import re
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/wow_bandas_9dic"
WX = "/videos/_kit_atlas3d/wx"
NPC = WX + "/npc_ok/"
GRUNT, SOLOMON, BOLVAR = NPC + "grunt.glb", NPC + "solomon.glb", NPC + "bolvar.glb"
CRIA = WX + "/creature/dragonwhelp/dragonwhelpskinblack.glb"
DRAGON = WX + "/creature/dragon/dragonskin1black.glb"
W_, H_ = 1920, 1080

TL = json.load(open(os.path.join(V, "timeline.json"), encoding="utf-8"))
FR = {f["key"]: f for e in TL["escenas"] for f in e["frases"]}
RECTS = json.load(open(os.path.join(V, "mapas", "_rects.json"), encoding="utf-8"))
PINS = {k: v for k, v in json.load(open(os.path.join(V, "_pins.json"), encoding="utf-8")).items() if not k.startswith("_")}
# puntos que no están en _pins.json (lienzo del mapa mundial de Wowhead; zona x,y → rect de la zona del world-map)
PINS.update({
    "cuna": [20437, 10691, "Cuna del Invierno (rótulo de ZONA, no una puerta exacta)"],
    "vigias": [20287, 10028, "Campamento de los Vigías, Cuna del Invierno 52.8, 40.4"],
    "thaurissan": [39460, 21528, "Ruinas de Thaurissan, Estepas Ardientes 65.0, 23.6 (John Andrajoso)"],
    "chronalis": [20873, 24258, "Chronalis, Tanaris 64.6, 50.6"],
    "somnus": [41161, 24526, "Pantano de las Penas (ZONA; Somnus patrulla el sureste)"],
    "axtroz": [41005, 18197, "Grim Batol, Humedales (ZONA, este)"],
})


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def F(k):
    return FR[k]["t0"]


def E(k):
    return FR[k]["t1"]


def W(k, pal, n=0):
    """inicio de la n-ésima palabra de la frase k que empieza por `pal` (sin acentos)."""
    p = _n(pal)
    hits = [w["s"] for w in FR[k]["words"] if _n(w["w"]).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"{k}: no está «{pal}» ({FR[k]['texto'][:60]}…)")
    return hits[n]


def UV(mapa, pin):
    (x0, y0), (x1, y1) = RECTS[mapa]["rect"]
    x, y = PINS[pin][:2]
    return [round((x - x0) / (x1 - x0), 4), round((y - y0) / (y1 - y0), 4)]


# revisión 2-dic: las alturas salen del color del arte → grumos/burbujas (K1) y ciudades «derretidas» (Ventormenta en K5).
# `suavizar` (kit) las desenfoca, `aplanar` deja una explanada bajo cada ciudad/asentamiento que se nombra y `orla` sigue el
# mapa más allá de su borde (en espejo y en penumbra) para que la cámara nunca vea el vacío café.
SUAV = dict(norte_kalimdor=6, hyjal_3d=5, marjal_3d=4, reinos_sur=3, mundo_ruta=3)
EXPLANADAS = {}          # mapa → [[u, v, radio]] (se llena abajo con los puntos de cada toma)


def MAPA(nombre, **kw):
    c = dict(tipo="mapa", textura=f"{R}/mapas/{nombre}.jpg", altura=f"{R}/mapas/{nombre}_alt.png", segs=420,
             suavizar=SUAV.get(nombre, 3), orla=.35, falda="#0d0b08")
    if EXPLANADAS.get(nombre):
        c["aplanar"] = EXPLANADAS[nombre]
    c.update(kw)
    return c


def explanada(mapa, *pts, r=2.5):
    EXPLANADAS.setdefault(mapa, []).extend([[p[0], p[1], r] for p in pts])


# ----------------------------------------------------------------------- REGLA DEL USUARIO (2-dic-2026)
# Vista general = el MAPA DE PAPEL ORIGINAL del continente (pergamino amarillo del juego, atlas/papel/papel.py) y PLANO;
# solo la(s) zona(s) de la que habla la voz sube(n) en LOSA con su mapa de zona original (las teselas de Wowhead de
# ../mapas/<rect>.jpg en las mismas u,v) y canto oscuro, como la toma A de videos/_kit_atlas3d/. Al pasar a otra, la
# anterior se hunde; nunca más de 3 arriba. Lo que está encima (banderas, modelos, rutas, flechas) sube con la losa.
ZONAS_LZ = json.load(open(os.path.join(AQUI, "papel", "zonas.json"), encoding="utf-8"))
# 3-dic (decisión del coordinador, U14): contornos recortados a su propio mapa M (papel/zonas_m.json, mismo formato; sin
# dejar fuera pines: Durotar conserva Orgrimmar e Inhóspitas, Kargath; «peste_oeste» = el contorno trazado k8_peste).
# La zona que no venga en zonas_m.json se queda con la de zonas.json.
if os.path.exists(os.path.join(AQUI, "papel", "zonas_m.json")):
    ZONAS_LZ.update(json.load(open(os.path.join(AQUI, "papel", "zonas_m.json"), encoding="utf-8")))


def PAPEL(nombre, **kw):
    """3-dic: fondo = MAPA M DEL CONTINENTE tal cual (papel/papel.py; el usuario: «el original del juego cuando aprietas M,
    el de texturas planas»). La textura trae la orla de verdad (<rect>_base_orla.jpg, rect ampliado .35 por lado →
    orlaReal en atlas.js): si la cámara se asoma al borde sigue el mapa M, no el espejo con letras al revés."""
    # 4-dic: la orla se MIDE de la textura, no se da por hecha (en la demo de Poniente un papel de .15 con «orla» .35 estiró
    # la pintura ×1,31 y las losas cayeron una zona al norte de la suya). chequeo.py (12) lo da como ERROR.
    from PIL import Image
    fo, fb = (os.path.join(AQUI, "papel", f"{nombre}_{s}.jpg") for s in ("base_orla", "base"))
    c = dict(tipo="mapa", textura=f"{R}/atlas/papel/{nombre}_base_orla.jpg", orlaReal=True, segs=64, relieve=0,
             falda="#0d0b08", gris=.28)
    if os.path.exists(fo) and os.path.exists(fb):
        c["orla"] = round((Image.open(fo).size[0] / Image.open(fb).size[0] - 1) / 2, 4)
    else:
        c.update(textura=f"{R}/atlas/papel/{nombre}_base.jpg", orla=.35); c.pop("orlaReal")
    c.update(kw)
    return c


# U14 (corrección del usuario, 3-dic): en plano medio o lejano el diorama NO sube como maqueta: es el mapa M de la zona con
# relieve MUY suave del propio dibujo (≤ .15). El 3D de verdad solo donde la cámara entra muy cerca (K6a).
REL_MAX = .15


def _r15(claves):
    return [[t, round(min(k, REL_MAX), 3)] for t, k in claves]


def POLZ(mapa, zona):
    (x0, y0), (x1, y1) = RECTS[mapa]["rect"]
    return [[round((x - x0) / (x1 - x0), 4), round((y - y0) / (y1 - y0), 4)] for x, y in ZONAS_LZ[zona]["lienzo"]]


def _dentro(pol, u, v):
    d = False
    for i in range(len(pol)):
        (ua, va), (ub, vb) = pol[i], pol[i - 1]
        if (va > v) != (vb > v) and u < (ub - ua) * (v - va) / (vb - va) + ua:
            d = not d
    return d


def adentro(mapa, zona, p, paso=.15):
    """si el pin cae en la frontera (o sobre las letras del continente), lo acerca al centro de la zona hasta que cae dentro."""
    pol = POLZ(mapa, zona)
    cu, cv = sum(a for a, _ in pol) / len(pol), sum(b for _, b in pol) / len(pol)
    q = list(p)
    for i in range(8):
        if _dentro(pol, *q):
            return [round(q[0], 4), round(q[1], 4)]
        q = [q[0] + (cu - q[0]) * paso, q[1] + (cv - q[1]) * paso]
    return q


def _recorta01(pol):
    """3-dic (integración): recorta el contorno al cuadro [0,1]² de su textura (Sutherland-Hodgman). Fuera del rect la
    textura se estira (rayas: Elwynn y Crestagrana se salen por el sur de reinos_sur) y la losa colgaba sobre la orla."""
    for eje, lim, dentro_ in ((0, 0., lambda a, l: a >= l), (0, 1., lambda a, l: a <= l),
                              (1, 0., lambda a, l: a >= l), (1, 1., lambda a, l: a <= l)):
        out = []
        for i in range(len(pol)):
            a, c = pol[i - 1], pol[i]
            ia, ic = dentro_(a[eje], lim), dentro_(c[eje], lim)
            if ia != ic:
                k = (lim - a[eje]) / (c[eje] - a[eje])
                out.append([round(a[0] + (c[0] - a[0]) * k, 4), round(a[1] + (c[1] - a[1]) * k, 4)])
            if ic:
                out.append(c)
        pol = out
    return pol


def ZONA(mapa, zona, tramos, elev=2.0, grosor=1.2, ancla=None, puntos=()):
    """losa de la zona: sube en cada (t_sube, t_baja) — t_baja None = hasta el final — y se hunde al bajar.
    `puntos` = u,v que deben quedar dentro (aviso si no: la bandera no subiría con la losa)."""
    pol = _recorta01(POLZ(mapa, zona))
    for p in puntos:
        if not _dentro(pol, *p):
            print(f"  AVISO: {p} no cae dentro de la losa {zona} ({mapa})")
    E_, S_, O_ = [], [], []
    for a, b in tramos:
        E_ += [[a, 0], [a + .8, elev]]; S_ += [[a - .1, 0], [a + .35, 1]]; O_ += [[a - .1, 0], [a, 1]]
        if b is not None:
            E_ += [[b, elev], [b + .7, 0]]; S_ += [[b + .5, 1], [b + 1.1, 0]]; O_ += [[b + 1.0, 1], [b + 1.2, 0]]
    # U14 (corrección del usuario, 3-dic): la losa lleva el MAPA DE ZONA de la tecla M (papel/<rect>_losas.jpg: mismo encuadre
    # y u,v que mapas/<rect>.jpg, con el mapa M de cada zona dentro de su contorno), no las teselas de terreno de Wowhead
    tex = f"{R}/atlas/papel/{mapa}_losas.jpg" if os.path.exists(os.path.join(AQUI, "papel", f"{mapa}_losas.jpg")) \
        else f"{R}/mapas/{mapa}.jpg"
    c = dict(tipo="losa", poligono=pol, textura=tex, tinteK=.03, grosor=grosor, elev=E_, sale=S_, op=O_)
    if ancla:
        c["ancla"] = ancla
    out = [c]
    for a, _ in tramos:
        out.append(polvo(a, .9, poligono=pol, n=60, trozos=20, tam=2.0 * grosor, vel=1.8 * grosor, sube=1.5 * grosor,
                         semilla=int(a * 7) % 97))
    return out


LISTA = {}


def toma(nombre, g0, g1, capas, camara, **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = dict(c)
        for k in ("t0", "t1", "t", "abre"):                     # abre: huevos/ventisca (3-dic: K10 nunca abría)
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "zoom", "oscuro",
                  "pinturaK", "brilloK", "focoK", "sat", "quema", "papel", "vineta", "faroles_k"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        if c.get("camina"):
            c["camina"] = [[round(a - g0, 3), u, v] for a, u, v in c["camina"]]
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        return c
    for k in ("noche", "desenfoque"):                          # claves de escena
        if isinstance(EX.get(k), list) and EX[k] and isinstance(EX[k][0], list):
            EX[k] = [[round(a - g0, 3), b] for a, b in EX[k]]
    if not nombre.startswith("K10"):                           # 3-dic: el desenfoque descarta muestras NaN (puntos negros
        EX.setdefault("dofSano", True)                         # en el filo de las losas); K10 ya renderizada, sin tocar
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=t0, dur=dur, **kw)


def bandera(t0, uv, color, emblema="ojo", alto=4.5, giro=20, ancla=None):
    c = dict(tipo="bandera", u=uv[0], v=uv[1], alto=alto, t0=t0, color=color, emblema=emblema, giro=giro,
             dy=[[t0, -alto - .2], [t0 + .7, 0]])
    if ancla:
        c["ancla"] = ancla
    return [c, polvo(t0, .5, u=uv[0], v=uv[1], radio=.006 * alto / 2.6, n=22, trozos=0, tam=.8 * alto / 2.6, vel=.6, sube=.6,
                     semilla=int(t0 * 10) % 97)]


def flecha(de, a, t0, color, dur=1.3, ancho=1.2, arco=3.0, curva=0.0, **kw):
    return dict(tipo="flecha", de=de, a=a, t0=t0, dur=dur, color=color, ancho=ancho, arco=arco, curva=curva, **kw)


def crias(t0, uv, n=3, alto=2.2, dy=5, semilla=0):
    out = []
    for i in range(n):
        out.append(dict(tipo="modelo", gltf=CRIA, u=uv[0] + (i - (n - 1) / 2) * .02, v=uv[1] + ((i % 2) - .5) * .02, dy=dy + i * .6,
                        alto=alto, anim="Fly", giro=(semilla * 40 + i * 70) % 360, t0=t0 + i * .25, entra="escala",
                        vuela=[.6, 1.8], fase=i * 1.3 + semilla, mancha=False))
    return out


AZUL, ROJO, VERDE, ORO, MORADO, BRONCE = "#2f5fd0", "#c62a1e", "#2fae4a", "#d8a23f", "#8a4cff", "#b07a2a"

# ======================================================================= K1 · las TRES PUERTAS del Túmulo en el papel de Kalimdor
# REGLA DE ORO (2-dic): toma de UBICAR → papel original + losas de las 3 zonas que nombra la voz (sin diorama ni mundo real:
# el 3D grande no sirve para ubicar; el diorama de Hyjal queda para K3). Nada del corte genérico. Dirección por frase:
#  «debajo del Monte Hyjal» → una luz verde late en el papel y la losa de Hyjal sube encima: la luz se escapa por DEBAJO
#  «tres entradas» → brotan 3 portones de piedra cerrados con su número (I, II, III); venas verdes los unen al corazón de la banda
#  «Una, desde el propio Monte Hyjal» → se abre el portón I (portal verde)
#  «Cuna del Invierno, la tierra nevada… al noreste de la montaña» → sube Cuna, NIEVA sobre su losa, se abre el II (hielo) y
#    una flecha del corazón de Hyjal al II dibuja el «noreste»
#  «Bastión Faucenegra, la mazmorra de los furbolgs» → sube Azshara y ZARPAS de oso suben del sur de Azshara hasta el III
#    (capa «zarpas»: «huellas» ya es la pisada de BOTA de _atlas_tamriel)
#  «detrás de su último jefe» → un escudo con calavera planta cara delante del III; cae y el portón se abre
#  «ocupa más terreno que Roca Negra» → se enciende el contorno de Faucenegra y la LÁMINA del mapa de Roca Negra cae dentro:
#    queda chica
#  «no piden sintonización» → un candado aparece en cada portón y revienta · «a cualquiera de las tres puertas» → laten las tres
#  «con tu grupo de diez, y entras» → diez grunts corren en fila hacia el portón I y lo cruzan; la cámara entra detrás
import math

NK = "norte_kalimdor"
D_NK = 100 * 2304 / 4096                    # fondo del papel norte_kalimdor_base.jpg (4096x2304) en unidades del kit
g0, g1 = F("t_donde_1") - .2, E("t_donde_5") + .4


def _l(x):
    """a tiempo LOCAL a mano: toma() no convierte pulsos / jefe / candado (abre y brilloK sí: 3-dic)."""
    return round(x - g0, 3)


def _recorta(pol, a=0.0, b=1.0):
    """recorta el polígono de la zona al rect del mapa (Sutherland-Hodgman): la losa no cuelga fuera del papel ni estira
    el borde de su textura (Hyjal y Azshara bajan hasta v 1,26)."""
    def corta(pts, eje, lim, sobra):
        out = []
        for i, p in enumerate(pts):
            q = pts[i - 1]
            ip, iq = (p[eje] <= lim) if sobra else (p[eje] >= lim), (q[eje] <= lim) if sobra else (q[eje] >= lim)
            if ip != iq:
                s = (lim - q[eje]) / (p[eje] - q[eje])
                x = [q[0] + (p[0] - q[0]) * s, q[1] + (p[1] - q[1]) * s]
                x[eje] = lim
                out.append([round(x[0], 4), round(x[1], 4)])
            if ip:
                out.append(list(p))
        return out
    pts = [list(p) for p in pol]
    for eje in (0, 1):
        pts = corta(pts, eje, a, False)
        pts = corta(pts, eje, b, True)
    return pts


def _losa(zona, t_sube, brillo, brilloK, puntos=()):
    """losa de la zona (elev 1,6, grosor 1,0) recortada al papel, con su GLOW de color y el foco (brilloK) a mano."""
    out = ZONA(NK, zona, [(t_sube, None)], elev=1.6, grosor=1.0, puntos=puntos)
    pol = _recorta(POLZ(NK, zona))
    for d in out:
        d["poligono"] = pol
    out[0].update(brillo=brillo, brilloAncho=2.4, brilloK=[[a, k] for a, k in brilloK])
    return out, pol


# --- tiempos (palabras de la voz)
tDe, tHy, tKa, tTr = W("t_donde_1", "debajo"), W("t_donde_1", "Monte"), W("t_donde_1", "Kalimdor"), W("t_donde_1", "tres")
tU1, tPr = W("t_donde_2", "Una"), W("t_donde_2", "propio")
tOt, tCu, tNe, tNo = W("t_donde_2", "Otra"), W("t_donde_2", "Cuna"), W("t_donde_2", "nevada"), W("t_donde_2", "noreste")
tTe, tBa, tFa, tFu = W("t_donde_3", "tercera"), W("t_donde_3", "Bastion"), W("t_donde_3", "Faucenegra"), W("t_donde_3", "furbolgs")
tAz, tPu, tDt, tJe = W("t_donde_3", "Azshara"), W("t_donde_3", "puertas"), W("t_donde_3", "detras"), W("t_donde_3", "jefe")
tPe, tOc, tPR = W("t_donde_4", "pequena"), W("t_donde_4", "ocupa"), W("t_donde_4", "Profundidades")
tBu, tCa, tSi = W("t_donde_5", "bueno"), W("t_donde_5", "Cavernas"), W("t_donde_5", "sintonizacion")
tT3, tPs, tGr, tEt = W("t_donde_5", "tres"), W("t_donde_5", "puertas"), W("t_donde_5", "grupo"), W("t_donde_5", "entras")

# --- puntos (todos del mapa: _pins.json → u,v del rect norte_kalimdor; nada de memoria)
G_HY = UV(NK, "entrada_bandas_hyjal")        # pin de Wowhead de la entrada en el Monte Hyjal (0.3088, 0.6163)
H = UV(NK, "cumbre_eternidad")               # corazón de la banda: bajo la cumbre (K2b: la cima está «justo encima de la prisión»)
G_CU = [.4836, .3808]                        # ESQUEMÁTICO: no hay coordenada del túnel de Cuna → rótulo de la zona metido 4 u en la nieve
G_FA = UV(NK, "bastion_faucenegra")          # Bastión Faucenegra (subzona; el portón III es su fondo)
CARD = [.62, .868]                           # lámina de Roca Negra: dentro del contorno de Faucenegra (4 esquinas verificadas)
# contorno ESQUEMÁTICO de Faucenegra: Azshara ∩ círculo de 7,5 u alrededor del bastión, metido 0,6 u (scratchpad plan.py)
REGION = [[0.681,0.8038],[0.676,0.7843],[0.6691,0.7666],[0.6605,0.7513],[0.6506,0.7389],[0.6396,0.7298],[0.6279,0.7242],
          [0.6159,0.7223],[0.6057,0.724],[0.5678,0.8265],[0.547,0.8449],[0.547,0.846],[0.5481,0.8673],[0.5513,0.8878],
          [0.5565,0.907],[0.5634,0.9244],[0.5719,0.9393],[0.5816,0.9514],[0.5925,0.9603],[0.604,0.9658],[0.6158,0.9677],
          [0.6277,0.9659],[0.6393,0.9605],[0.6501,0.9517],[0.6537,0.9472],[0.656,0.8727],[0.6825,0.8144]]
# del sur de Azshara al portón III (la 1.ª a 1 u del canto: a 0,66 u la zarpa de .95 colgaba fuera de la losa)
HUELLAS = [[.649, .925], [.646, .895], [.634, .855], [.623, .82], [.6145, .797]]


def _ante(p, d, giro):
    """punto a d unidades delante de p en la dirección `giro` (la cara de un portón con ese giro)."""
    return [round(p[0] + d * math.sin(math.radians(giro)) / 100, 4), round(p[1] + d * math.cos(math.radians(giro)) / D_NK, 4)]


def _frente(d, giro=-12):
    """punto a d unidades delante del portón I (en la dirección a la que mira)."""
    return _ante(G_HY, d, giro)


TOK = _ante(G_FA, 2.85, 16)                  # escudo del último jefe: 2,85 u delante del III (= jefe.dist, giro 16)
CAE = _ante(TOK, 2.2, 16)                    # donde golpea el escudo al caer de cara (centro del escudo a 2,2 u del poste)
# la flecha del «noreste» termina 2,4 u ANTES del portón II (si no, la punta atraviesa el pilar del portón abierto)
_dx, _dz = (G_CU[0] - H[0]) * 100, (G_CU[1] - H[1]) * D_NK
FL_A = [round(G_CU[0] - 2.4 * _dx / math.hypot(_dx, _dz) / 100, 4), round(G_CU[1] - 2.4 * _dz / math.hypot(_dx, _dz) / D_NK, 4)]


# --- foco (GLOW) de cada zona: la que nombra la voz brilla; las otras quedan tenues
hy, POL_HY = _losa("hyjal", tHy - .36, "#9dff7a", [[tHy - .4, 1], [tCu - .25, 1], [tCu + .35, .2], [tBu - .3, .2], [tBu + .3, .75],
                                                   [tGr - .4, .75], [tGr + .2, 1]], puntos=[G_HY, H])
cu, POL_CU = _losa("cuna_invierno", tCu - .25, "#bfe8ff", [[tCu - .3, 1], [tBa - .6, 1], [tBa, .2], [tBu - .3, .2], [tBu + .3, .75],
                                                          [tGr - .4, .75], [tGr + .2, .2]], puntos=[G_CU, FL_A])
az, POL_AZ = _losa("azshara", tBa - .2, "#ffb24a", [[tBa - .3, 1], [tBu - .3, 1], [tBu + .3, .75], [tGr - .4, .75], [tGr + .2, .2]],
                   puntos=[G_FA, TOK, CAE, CARD] + HUELLAS)
capas = [PAPEL(NK)] + hy + cu + az
# «debajo del Monte Hyjal»: luz verde en la rendija entre la losa (base a 1,6) y el papel → tiñe el papel alrededor de Hyjal
#  y LATE (cada .6 s, cada vez más fuerte) hasta «tres entradas»: ★ lento de la frase (sostiene «Y tienen algo que ninguna
#  otra banda del juego tiene», donde no entra nada nuevo)
LATIDO, k = [], 1
while tHy + .6 + .6 * k < tTr - .55:
    LATIDO.append([tHy + .6 + .6 * k, 26 + k if k % 2 else 40 + 2 * k])
    k += 1
capas.append(dict(tipo="luz", color="#7dff8a", xyz=[round((H[0] - .5) * 100, 2), 1.1, round((H[1] - .5) * D_NK, 2)], dist=30, decae=1.0,
                  estrella=True,
                  intensidad=[[tDe + .1, 0], [tHy - .3, 6], [tHy + .6, 40]] + LATIDO + [[tTr - .4, 56], [tTr + .6, 24], [tT3, 24],
                                                                                        [tEt - .5, 55], [g1, 40]]))
# «tres entradas»: los portones brotan en orden I-II-III y las venas verdes salen del corazón a cada uno
PUERTAS = [("I", G_HY, -12, "#7dff8a", "#6f6a5c", tPr + .2),
           ("II", G_CU, 6, "#9fdcff", "#8a96a3", tCu + .5),
           ("III", G_FA, 16, "#ffb04a", "#6b5a48", tJe + .57)]
llegadas = []                                # grunts que cruzan el portón I antes del corte (pulsos)
GRUNTS = []
for i in range(10):                          # «con tu grupo de diez»: fila de 10 que corre al portón I a 3,2 u/s
    ds, ta = 4 + i * .8, tGr - .17 + i * .06
    tl = ta + (ds - .3) / 3.2
    gr = dict(tipo="modelo", gltf=GRUNT, u=_frente(ds)[0], v=_frente(ds)[1], alto=1.3, anim="Run", t0=ta, t1=tl + .05,
              entra="escala", camina=[[ta, *_frente(ds)], [tl, *_frente(.3)]])
    if tl < g1:                              # los que llegan antes del corte se funden en el portal; los demás siguen corriendo
        gr["op"] = [[tl - .3, 1], [tl, 0]]
        llegadas.append(tl)
    GRUNTS.append(gr)
for i, (num, p, giro, col, piedra, t_abre) in enumerate(PUERTAS):
    d = dict(tipo="puerta", u=p[0], v=p[1], alto=3.4, giro=giro, t0=tTr - .05 + i * .2, abre=t_abre, color=col, numero=num,
             piedra=piedra, intensidad=12, semilla=7 + i, estrella=True,
             candado=[_l(tCa - .05 + i * .15), _l(tSi + .15 + i * .15)],        # = tb de su onda de oro
             pulsos=[_l(tT3 - .15 + i * .2)] + ([_l(x) for x in llegadas] if num == "I" else [])
                    + ([_l(tPe - .05)] if num == "III" else []))      # «no es una mazmorra PEQUEÑA»: late el III
    if num == "III":                         # «detrás de su último jefe»
        d["jefe"] = dict(t0=_l(tDt - .15), cae=_l(tJe + .3), dist=2.85, color="#8a1c14")
        # «no es una mazmorra PEQUEÑA»: el III late con una onda chica; en «ocupa» la del contorno es grande (de chica a grande)
        capas.append(dict(tipo="nova", u=_ante(p, .6, giro)[0], v=_ante(p, .6, giro)[1], radio=2.4, t0=tPe - .05, t1=tPe + .9,
                          cada=2.0, color=col, intensidad=14))
    # «no piden sintonización»: cuando revienta el candado, onda de oro en el suelo delante de su portón
    tb = tSi + .15 + i * .15
    capas.append(dict(tipo="nova", u=_ante(p, .6, giro)[0], v=_ante(p, .6, giro)[1], radio=2.6, t0=tb, t1=tb + .95, cada=2.0,
                      color="#ffd27a", intensidad=16))
    capas += [d, polvo(tTr - .05 + i * .2, .6, u=p[0], v=p[1], radio=.018, n=28, trozos=8, tam=1.1, vel=.9, sube=.8, semilla=40 + i)]
    capas.append(dict(tipo="ruta", ruta=[H, p], t0=tTr + .05 + i * .15, dur=1.0, color="#8dff9a", borde="#0c2a10", ancho=.26,
                      guion=.6, hueco=.25, dy=.1, punta=False, op=[[tU1 + .2, 1], [tU1 + 1.0, 0]]))
# Cuna, «la tierra nevada»: nieve sobre su losa; «al noreste de la montaña»: flecha del corazón de Hyjal al portón II
capas += [dict(tipo="nieve", poligono=POL_CU, n=420, tam=.6, alto=9, vel=2.0, deriva=.5, color="#ffffff", t0=tNe - .3, t1=tTe + 1.4,
               semilla=12, estrella=True),
          flecha(H, FL_A, tNo - .1, "#9fd8ff", dur=1.1, ancho=1.0, arco=2.6, op=[[tTe + .2, 1], [tTe + 1.0, 0]])]
# «la mazmorra de los furbolgs»: zarpas de oso que suben del sur de Azshara hasta el portón III, al paso (3,5 s: la última
# entra en «puertas», justo antes de que brote el escudo del jefe; ★ lento que sostiene «en el norte de Azshara»)
capas.append(dict(tipo="zarpas", ruta=HUELLAS, t0=tFu - .5, dur=min(3.5, tDt - .3 - (tFu - .5)), paso=.85, tam=.95, color="#2a1a0e",
                  opMax=.85, op=[[tBu - .3, 1], [tBu + .3, 0]], estrella=True))
# el escudo del jefe brota del suelo (polvo, U11) y cae de cara al suelo: polvo donde golpea
capas.append(polvo(tDt - .15, .4, u=TOK[0], v=TOK[1], radio=.008, n=16, trozos=4, tam=.8, vel=.6, sube=.5, semilla=62))
capas.append(dict(tipo="nova", u=TOK[0], v=TOK[1], radio=1.7, t0=tDt - .15, t1=tDt + .8, cada=2.0, color="#ff3a24",
                  intensidad=12))                    # el anillo rojo de JEFE en el suelo (el del juego al trabarse con él)
capas.append(polvo(tJe + .75, .4, u=CAE[0], v=CAE[1], radio=.012, n=24, trozos=6, tam=.9, vel=.8, sube=.5, semilla=61))
# «ocupa más terreno que las Profundidades de Roca Negra»: contorno de Faucenegra + onda, y la lámina de Roca Negra cae dentro
capas += [dict(tipo="region", poligono=REGION, color="#ffb24a", borde="#ffe0a0", opMax=.18, ancla="faucenegra",   # doc §6: opMax ≤ .2 de cerca
               op=[[tOc - .15, 0], [tOc + .45, 1], [tBu - .3, 1], [tBu + .3, 0]]),
          dict(tipo="nova", u=.616, v=.845, radio=5.5, t0=tOc - .05, t1=tOc + 1.0, cada=2.0, color="#ffb24a", intensidad=20),
          # (radios de las ondas ≤ distancia al canto de la losa de Azshara, 4,9 y 4,2 u: con 8 y 6 el anillo flotaba sobre el mar)
          dict(tipo="lamina", imagen=f"{R}/mapas/mazmorras/1584-1.jpg", u=CARD[0], v=CARD[1], ancho=5.4, giro=6, t0=tPR - .85,
               dur=.9, alto=9, dy=.3, borde="#c9a24a", op=[[tBu - .3, 1], [tBu + .3, 0]], estrella=True),
          polvo(tPR + .05, .4, u=CARD[0], v=CARD[1], radio=.032, n=34, trozos=0, tam=1.1, vel=1.3, sube=.5, semilla=17),
          dict(tipo="nova", u=CARD[0], v=CARD[1], radio=4.5, t0=tPR + 1.15, t1=tPR + 2.0, cada=2.0, color="#ffe0a0", intensidad=14)]
capas += GRUNTS
cam = [dict(t=g0, u=.38, v=.60, dist=58, incl=62, giro=-6),
       dict(t=tHy + .5, u=.37, v=.57, dist=44, incl=56, giro=-10),                    # Hyjal sube, la luz se escapa debajo
       dict(t=tKa + .7, u=.48, v=.55, dist=72, incl=62, giro=-4),                     # «norte de Kalimdor»: abre el papel
       dict(t=tTr - .2, u=.47, v=.58, dist=56, incl=60, giro=-2),                     # «tres entradas»: las 3 zonas en cuadro
       dict(t=tU1 - .6, u=.46, v=.58, dist=55, incl=59, giro=-4),
       dict(t=tPr - .2, u=.3088, v=.60, dist=21, incl=50, giro=-12, sobre=1.5),       # portón I
       dict(t=tPr + 1.6, u=.325, v=.60, dist=23, incl=49, giro=-10, sobre=1.5),
       dict(t=tCu + .2, u=.45, v=.43, dist=40, incl=54, giro=0),                      # a Cuna
       dict(t=tNe + .1, u=.485, v=.39, dist=25, incl=52, giro=8, sobre=1.5),          # portón II y la nieve
       dict(t=tNo + .3, u=.43, v=.47, dist=46, incl=57, giro=4),                      # «noreste de la montaña»: la flecha
       dict(t=tTe - .1, u=.54, v=.66, dist=52, incl=58, giro=8),
       dict(t=tFa, u=.615, v=.79, dist=38, incl=54, giro=12),                         # Azshara sube, Bastión Faucenegra
       dict(t=tFu + .2, u=.635, v=.855, dist=32, incl=52, giro=12),                   # las huellas
       dict(t=tAz + .2, u=.64, v=.80, dist=40, incl=56, giro=10),                     # «norte de Azshara»
       dict(t=tPu + .2, u=.609, v=.80, dist=19, incl=47, giro=16, sobre=1.5),         # portón III y el jefe
       dict(t=tJe + .5, u=.607, v=.795, dist=18, incl=46, giro=18, sobre=1.5),
       dict(t=tPe + .1, u=.612, v=.835, dist=36, incl=54, giro=12),
       dict(t=tOc + .7, u=.612, v=.85, dist=30, incl=57, giro=8),                     # contorno de Faucenegra
       dict(t=tPR + 1.5, u=.615, v=.862, dist=25, incl=60, giro=4),                   # la lámina de Roca Negra, chica dentro
       dict(t=tCa - .15, u=.48, v=.605, dist=62, incl=60, giro=0),                    # las 3 puertas: candados (dist ≥ 59: con
       dict(t=tSi + .95, u=.462, v=.612, dist=60, incl=59, giro=-4),                  # 53-56 Azshara pasaba del 80 % del ancho)
       dict(t=tPs + .2, u=.458, v=.614, dist=59, incl=59, giro=-5),                   # «las tres puertas»: laten las 3 EN CUADRO
                                                                                      # (antes ya iba al I: el III latía fuera)
       dict(t=tGr + .4, u=.31, v=.635, dist=22, incl=47, giro=-12, sobre=1.0),        # el grupo de diez corre
       dict(t=g1, u=.309, v=.622, dist=14, incl=45, giro=-12, sobre=1.6)]             # «y entras»
ESTRELLA = ["«tres entradas» → brotan 3 portones de piedra numerados I-II-III, unidos por venas al corazón de la banda, y se abren uno por frase → principio 1",
            "«debajo» → la luz verde de la banda late y se escapa por la rendija DEBAJO de la losa de Hyjal → principio 2",
            "«nevada» → nieva solo sobre la losa de Cuna del Invierno → principio 2",
            "«furbolgs» → zarpas de oso suben del sur de Azshara hasta el portón III → principio 1",
            "«detrás de su último jefe» → un escudo con calavera y anillo rojo de jefe planta cara delante del III y cae → principio 1",
            "«más terreno que Roca Negra» → la lámina del mapa de Roca Negra cae dentro del contorno de Faucenegra y queda chica → principio 3",
            "«no piden sintonización» → un candado de oro en cada portón revienta con una onda → principio 7"]
toma("K1_tres_puertas", g0, g1, capas, cam, sol=[-40, 70, 30], desenfoque=8, focoRango=.2, estrella=ESTRELLA,
     anclas=dict(puerta_I=[*G_HY, 5.0], puerta_II=[*G_CU, 5.0], puerta_III=[*G_FA, 5.0], cumbre=[*H, 3.0],
                 roca_negra=[*CARD, 1.0], norte=[.5, .12, 0]))

# ======================================================================= K2 · la PRISIÓN bajo el Monte Hyjal, en su mapa original
# REGLA DE ORO (2-dic): fuera el corte lateral («hablas de Illidan dentro de una montaña y no era así»). Base = el mapa de
# zona del juego de Forever (mapas/hyjal_4k.jpg = WorldMap-Hyjal-forever ×4, con sus letras), PLANO, inclinado y con
# desenfoque. El 3D va en MINIS sobre el papel, sin maqueta. DÓNDE está la prisión: no hay mapa del interior; lo dice la
# voz: las Cavernas están «debajo del Monte Hyjal» (K1) y la Cima Hyjal está «justo encima de la prisión» (K2b) → la
# celda va BAJO LA CUMBRE, en el mismo punto que usa K2b (CEL), y la puerta (pin de Wowhead) es solo la entrada a la cueva.
# Dirección por frase:
# «no es una cueva cualquiera» → de la puerta de las bandas (pin de Wowhead 58.4, 57.1) escapa luz vil y un vaho verde ·
# «Ahí abajo» → cae la noche (bajamos) y una flecha verde corre de la puerta a la celda bajo la cumbre; ahí se enciende el
# sello verde de la prisión · «encerrado» → JAULA de plata lunar que sale del suelo barrote a barrote (capa nueva) ·
# «Illidan» → la luz vil se aviva dentro · «diez mil años» → time-lapse: dos días y dos noches en 1,5 s, un bosque crece
# alrededor y la cámara gira · «Malfurion encerró» → su sello dorado de druida se estampa encima con una nova ·
# «hermano» → la luz vil late otra vez · «después de la Guerra de los Ancestros» → se REBOBINA: el bosque se encoge, la
# jaula, los sellos y la luz vil (también la de la puerta) se apagan (aún no existían), el papel pierde color (el pasado) y
# la cámara deshace el giro · «por crear un nuevo Pozo» → una gota de luz (capa nueva) cae al lago de la cima y se
# enciende el Pozo, SIN Nordrassil (el árbol se plantó después: sale en K2b) · «en la cima del Hyjal» → la meseta de la
# Cumbre de la Eternidad sube en losa con brillo CIAN, el del Pozo (contorno real, cv2), y la cámara retoma el giro hacia
# el ESTE (el tiempo vuelve a correr) hasta dejar «SUMMIT OF ETERNITY» y su Pozo al centro.
# Revisión del crítico (U7 y adelanto del ★): debajo de la meseta NO queda nada (ni luz vil ni flecha): la prisión bajo la
# cumbre la destapa K2b («justo encima de la prisión», su ★, 7 min después, con brillo dorado). El plano final tampoco
# calca la apertura de K2b (pie de la montaña, desde el suroeste, giro −14, dist 48): aquí se cierra centrado en la
# cumbre, desde el sureste (giro +20), más cerca (dist 34) y girando al revés.
def _circ(c, r, n=28, d=66.675):
    """polígono circular de radio r (unidades del mundo) alrededor de c = [u, v] en el mapa de Hyjal (D = 66,675)."""
    import math
    return [[round(c[0] + r / 100 * math.cos(a), 4), round(c[1] + r / d * math.sin(a), 4)] for a in [i / n * 2 * math.pi for i in range(n)]]


HJ4 = f"{R}/mapas/hyjal_4k.jpg"          # 4096×2731 → D = 66,675; mismas u, v que hyjal.jpg y hyjal_3d.jpg (_puntos.json)
ENT = [.584, .571]                        # puerta de las bandas (WM entrada_bandas_hyjal, 58.4·57.1): la entrada a la cueva
CEL = [.735, .398]                        # la celda, BAJO LA CUMBRE (pie del árbol dibujado; mismo punto que PRISION_UV de K2b)
POZ = [.737, .365]                        # el lago de la cima (mancha negra de las teselas hyjal_3d; en el papel lo tapa el árbol)
# meseta de la Cumbre de la Eternidad: el verde del mapa con cv2, cortado donde salen los caminos (el relleno se escapa por ellos)
CIMA_POL = [[.6756, .2156], [.6697, .238], [.6856, .2859], [.6826, .3159], [.6916, .3638], [.7076, .4087], [.6956, .4446],
            [.6956, .4581], [.7036, .476], [.7814, .476], [.7894, .4611], [.8184, .4446], [.8353, .3862], [.8673, .3458],
            [.8653, .2994], [.8423, .2949], [.8174, .2575], [.7974, .2545], [.7874, .262], [.7545, .259], [.7305, .2171],
            [.7016, .2021], [.6866, .2051]]
# sin árboles encima: «SUMMIT OF ETERNITY» + el templete de debajo, el río gris de la cima y las ruinas del suroeste
LETRAS_CI = [[.712, .268], [.808, .268], [.808, .352], [.712, .352]]
RIO_CI = [[.752, .36], [.772, .37], [.79, .40], [.795, .455], [.778, .47], [.762, .43]]
RUINAS_CI = _circ([.688, .482], 1.4, 12)
# flecha verde puerta → celda (empieza 1 u fuera del vaho y acaba 2 u antes del centro: la punta cae dentro del sello verde)
FL_DE, FL_A = [.5919, .5619], [.7191, .4162]
g0, g1 = F("t_lore_0") - .2, E("t_lore_1") + .3
tCu, tCq, tAh = W("t_lore_0", "cueva"), W("t_lore_0", "cualquiera"), W("t_lore_0", "Ahí")
tEn, tIl, tDi, tAn = W("t_lore_0", "encerrado"), W("t_lore_0", "Illidan"), W("t_lore_0", "diez"), W("t_lore_0", "años")
tEo, tHe, tDe = W("t_lore_1", "encerró"), W("t_lore_1", "hermano"), W("t_lore_1", "después")
tCr, tPo, tEt = W("t_lore_1", "crear"), W("t_lore_1", "Pozo"), W("t_lore_1", "Eternidad")
tCi = W("t_lore_1", "cima")
XE, ZE = round((ENT[0] - .5) * 100, 2), round((ENT[1] - .5) * 66.675, 2)        # la puerta en coordenadas del mundo
XC, ZC = round((CEL[0] - .5) * 100, 2), round((CEL[1] - .5) * 66.675, 2)        # la celda en coordenadas del mundo
VIL = "rgba(110,255,150,1)"
capas = [dict(tipo="mapa", textura=HJ4, segs=64, relieve=0, orla=.3, falda="#0d0b08",
              gris=[[g0, .06], [tDe + .3, .06], [tDe + 1.3, .38], [tPo, .38], [tEt + .2, .1]]),
         # «cueva cualquiera»: la luz vil asoma por la puerta (se queda tenue y se apaga al rebobinar: aún no había prisión)
         dict(tipo="luz", color="#5dff8a", xyz=[XE, 1.3, ZE], dist=18, decae=1.4, halo=VIL, haloTam=4, haloMax=60,
              intensidad=[[tCu - .1, 0], [tCu + .7, 22], [tAh + .8, 22], [tEn + .4, 8], [tDe + .5, 8], [tDe + 1.3, 0]]),
         polvo(tCq - .1, 1.0, u=ENT[0], v=ENT[1], radio=.008, n=16, trozos=0, tam=1.3, vel=.25, sube=.9, vida=2.6,
               color="#86ffad", semilla=12),
         # «Ahí abajo»: de la puerta, bajo la montaña, hasta la celda bajo la cumbre (se va con el time-lapse y no vuelve)
         flecha(FL_DE, FL_A, tAh - .05, "#5dff8a", dur=1.35, ancho=.8, arco=1.6, curva=.08, dy=.3,
                op=[[tDi - .3, 1], [tDi + .3, 0]]),
         # luz vil de la celda: se enciende al llegar la flecha, se aviva en «Illidan», late en «hermano» y se apaga al
         # rebobinar. NO vuelve bajo la meseta: esa revelación es el ★ de K2b
         dict(tipo="luz", color="#5dff8a", xyz=[XC, 1.3, ZC], dist=24, decae=1.4, halo=VIL, haloTam=5, haloMax=120,
              intensidad=[[tAh + .9, 0], [tEn, 22], [tIl - .15, 22], [tIl + .3, 80], [tIl + 1.2, 45], [tHe - .15, 45],
                          [tHe + .25, 75], [tHe + .9, 40], [tDe + .5, 40], [tDe + 1.3, 0]]),
         dict(tipo="sello", u=CEL[0], v=CEL[1], radio=2.6, color="#5dff8a", t0=tAh + 1.2, dur=1.0, gira=5, semilla=3,
              op=[[tDe + .5, 1], [tDe + 1.3, 0]]),
         # ★ «encerrado» → la jaula de plata lunar sale del suelo barrote a barrote (capa nueva capaJaula)
         dict(tipo="jaula", u=CEL[0], v=CEL[1], radio=1.5, alto=2.6, barras=14, color="#b4bad6", brillo="#5dff8a",
              t0=tEn - .05, dur=1.0, intensidad=[[tEn, .3], [tIl + .3, .9], [tIl + 1.2, .4], [tHe - .1, .4], [tHe + .25, .85],
                                                 [tHe + .9, .35]],
              op=[[tDe + .5, 1], [tDe + 1.3, 0]], estrella=True),
         polvo(tEn, .6, u=CEL[0], v=CEL[1], radio=.016, n=22, trozos=0, tam=.9, vel=.6, sube=.5, semilla=31),
         # ★ «diez mil años»: el bosque crece alrededor (fuera de los sellos, las letras, el río y las ruinas) y se REBOBINA
         # 4-dic (revisar-master #1): #2f5a2a a .5 se leía como ~100 manchas negras sobre el mapa → verde medio y más grandes
         dict(tipo="arboles", poligono=_circ(CEL, 7.0), huecos=[LETRAS_CI, _circ(CEL, 4.0, 24), RIO_CI, RUINAS_CI],
              n=100, tam=.62, semilla=17, color="#6f9e48", crecer=[tDi - .05, tAn + .9], op=[[tDe + .3, 1], [tDe + 1.4, 0]],
              estrella=True),
         # «Malfurion encerró»: el sello dorado del druida se estampa sobre el verde, girando al revés, con una nova
         dict(tipo="sello", u=CEL[0], v=CEL[1], radio=3.6, color="#f2dc7a", t0=tEo - .15, dur=.7, gira=-4, semilla=8,
              op=[[tHe + .2, 1], [tDe + .4, .8], [tDe + 1.2, 0]]),
         dict(tipo="nova", u=CEL[0], v=CEL[1], radio=5.5, t0=tEo - .05, t1=tEo + 1.1, cada=3, color="#d8f08a", intensidad=40),
         # ★ «por crear un nuevo Pozo»: la gota cae al lago, chapoteo y se enciende el Pozo (sin el árbol: aún no existía)
         dict(tipo="gota", u=POZ[0], v=POZ[1], alto=9, t0=tPo - .68, dur=.65, color="#a8f2ff", tam=.9, estrella=True),
         dict(tipo="nova", u=POZ[0], v=POZ[1], radio=3.4, t0=tPo - .03, t1=tPo + 1.1, cada=3, color="#9fe8ff", intensidad=45),
         dict(tipo="pozo", u=POZ[0], v=POZ[1], radio=2.1, t0=tPo - .05, dur=1.0, color="#7f5cff", color2="#7fe8ff", intensidad=60),
         # «en la cima del Hyjal»: la meseta sube con brillo cian, el del Pozo (el Pozo sube con ella); debajo, nada
         dict(tipo="losa", poligono=CIMA_POL, textura=HJ4, tinteK=.03, grosor=1.0, elev=[[tCi - .25, 0], [tCi + .55, 1.5]],
              sale=[[tCi - .35, 0], [tCi + .1, 1]], brillo="#8fe8ff", brilloAncho=2.6, ancla="cima"),
         polvo(tCi - .25, .9, poligono=CIMA_POL, n=56, trozos=14, tam=1.4, vel=1.3, sube=1.0, semilla=23)]
cam = [dict(t=g0, u=.600, v=.548, dist=46, incl=60, giro=-14),            # la puerta al centro, la Cumbre asoma arriba-derecha
       dict(t=tAh, u=.630, v=.512, dist=44, incl=58, giro=-10),            # sale tras la flecha, rumbo a la cumbre
       dict(t=tEn + .15, u=.733, v=.402, dist=25, incl=47, giro=2),        # llega a la celda: la jaula sale del suelo
       dict(t=tDi, u=.735, v=.400, dist=28, incl=50, giro=14),             # time-lapse: gira mientras crece el bosque
       dict(t=tAn + .8, u=.736, v=.401, dist=31, incl=53, giro=34),
       dict(t=tEo + .3, u=.736, v=.401, dist=31, incl=55, giro=30),        # sello de Malfurion
       dict(t=tDe, u=.736, v=.396, dist=34, incl=56, giro=22),             # rebobina: deshace el giro
       dict(t=tCr, u=.737, v=.375, dist=30, incl=52, giro=8),              # la gota cae al lago
       dict(t=tEt, u=.737, v=.372, dist=28, incl=50, giro=2),
       dict(t=tCi, u=.742, v=.362, dist=31, incl=53, giro=8),              # «cima»: retoma el giro hacia el este y se aparta
       dict(t=g1, u=.760, v=.348, dist=34, incl=57, giro=20)]              # la cumbre entera al centro, vista desde el sureste
toma("K2_prision_hyjal", g0, g1, capas, cam, sol=[-40, 70, 30], desenfoque=8, focoRango=.2,
     noche=[[g0, 0], [tAh - .15, 0], [tAh + .8, .5], [tDi - .1, .5], [tDi + .25, .1], [tDi + .6, .55], [tDi + .95, .1],
            [tDi + 1.3, .55], [tAn + .9, .45], [tDe + .2, .45], [tDe + 1.6, .25], [g1, .25]],
     estrella=["«estuvo encerrado» → una jaula de plata lunar sale del suelo barrote a barrote sobre la celda y su filo late "
               "con la luz vil de Illidan → principio 1 (el sustantivo concreto se vuelve objeto)",
               "«diez mil años» → time-lapse en su sitio: dos días y dos noches en 1,5 s y un bosque que crece alrededor de la "
               "jaula; en «después de la Guerra de los Ancestros» todo se rebobina y el papel pierde color → principio 6 "
               "(el estado cambia en su sitio)",
               "«por crear un nuevo Pozo» → una gota de luz cae del cielo al lago de la cima y el Pozo se enciende con un "
               "chapoteo → principio 5 (lo nuevo nace de lo viejo, en su sitio)"],
     anclas=dict(puerta=[*ENT, 1.0], prision=[*CEL, 3.4], pozo=[*POZ, 2.4]))

# ======================================================================= K2b · la Cima Hyjal: la cumbre, Nordrassil y la prisión DEBAJO
# REGLA DE ORO (2-dic): fuera el corte lateral genérico (prohibido). La frase solo UBICA («está arriba, en la cumbre… junto
# a Nordrassil… justo encima de la prisión») y en la referencia, para ubicar, va el MAPA 2D, no el 3D grande: base = el mapa
# ORIGINAL de la zona (WorldMap-Hyjal-forever ×4, con sus letras), inclinado y con desenfoque. El diorama del Hyjal se
# guarda para K3 («mucho más salvaje»): aquí no se repite. Dirección por frase:
#   «está arriba» → la cámara SUBE por el mapa desde el pie de la montaña hasta la cumbre ·
#   «en la cumbre del Monte Hyjal» → la cumbre (contorno REAL del prado verde de «Summit of Eternity», cv2) sube en losa con glow ·
#   «junto a Nordrassil, el Árbol del Mundo» → ★ el Árbol del Mundo brota del ÍCONO del árbol del propio mapa (las raíces
#     levantan polvo) y su copa queda completa, con el halo dorado, en «Árbol del Mundo» ·
#   «justo encima de la prisión» (★ IMPROVISACIÓN) → vista explosionada: la cumbre se despega del mapa como una TAPA, con el
#     árbol encima, y en su huella se enciende el sello verde de la prisión, con un haz que sube hasta ella; el resto del
#     mapa se apaga y una luz verde la alumbra desde abajo. La cámara se agacha para mirar por debajo de la tapa ·
#   «de la que te acabo de hablar» → el sello se apaga y la tapa vuelve a cerrarse sobre la prisión (~1 s): el 3D grande
#     SIEMPRE vuelve al 2D (referencia: sube lento, vuelve rápido) y K3 arranca sobre el mapa claro.
HJ4K = f"{R}/mapas/hyjal_4k.jpg"
D_HJ = 100 * 2731 / 4096                   # fondo del mapa en unidades (hyjal_4k.jpg = 4096×2731)
# contorno REAL de la cumbre: el prado verde de la cima en hyjal_4k (máscara HSV verde + íconos claros del árbol, cierre,
# approxPolyDP 4.5 px; sin la púa del camino del este). Sin cruces; contiene el árbol y el sello.
CUMBRE_POL = [[.6768, .2322], [.6816, .2571], [.6938, .2864], [.6899, .3209], [.6982, .3407], [.6992, .3648], [.7085, .3912],
              [.7188, .4022], [.7183, .4168], [.7041, .4374], [.7065, .4645], [.7148, .4703], [.7256, .4645], [.7520, .4300],
              [.7881, .4381], [.7925, .4183], [.7915, .3963], [.7998, .3846], [.8047, .3648], [.8169, .3465], [.8320, .3285],
              [.8340, .3120], [.8115, .2652], [.8008, .2645], [.7871, .2733], [.7505, .2689], [.7212, .2198], [.6963, .2125],
              [.6846, .2168]]
CENT_CUMBRE = [.749, .334]                 # centroide del polígono
NORDRASSIL = [.736, .372]                  # ícono del árbol en el mapa: copa u .72-.755 · v .34-.385, tronco hasta v .395
PRISION_UV = [.735, .398]                  # bajo el tronco, a 3,6 u del borde sur: se ve por debajo de la tapa (incl ≤ 47)
ELEV1, ELEV2, GROSOR_C = 1.4, 5.2, 1.3     # cumbre resaltada · tapa levantada · grueso de la losa
CARA2 = ELEV2 + GROSOR_C * 1.12            # cara de la tapa levantada (atlas.js: posición + grosor·1.12)
VIL = "#5dff8a"                            # el mismo verde de la prisión que K2 (eco de «la prisión de la que te acabo de hablar»)
for p in (CENT_CUMBRE, NORDRASSIL, PRISION_UV):
    if not _dentro(CUMBRE_POL, *p):
        print(f"  AVISO K2b: {p} no cae dentro de la cumbre")
g0, g1 = F("h_donde_1") - .2, E("h_donde_1") + .3
tC, tJu, tAr = W("h_donde_1", "cumbre"), W("h_donde_1", "junto"), W("h_donde_1", "Arbol")
tJs, tEn, tPr = W("h_donde_1", "Justo"), W("h_donde_1", "encima"), W("h_donde_1", "prision")
tArr = tEn + .08                           # la tapa llega arriba
tSel = max(tPr - .5, tArr + .1)            # el sello se enciende con la tapa YA arriba (su dy solo vale con la tapa a ELEV2)
tB0, tB1 = W("h_donde_1", "hablar") - .2, g1 - .12        # la tapa vuelve a cerrar (vuelta al 2D en ~1 s)
if not (tSel + .75 < tB0 - .3 and tB1 > tB0 + .5):
    print(f"  AVISO K2b: con esta voz no cabe sello ({tSel:.2f}) → cierre de la tapa ({tB0:.2f}-{tB1:.2f}); revisa los tiempos")
# GLOW a tope también con la cumbre a ELEV1: atlas.js reparte el brillo por elev/elev_máx (aquí 5,2 → a 1,4 solo daría 27 %).
# brilloK lo compensa (≈ ELEV2/elev en cada tramo). Va en segundos GLOBALES, como todo: toma() ya pasa `brilloK` a tiempo local.
BK, BKm = ELEV2 / ELEV1, ELEV2 / ((ELEV1 + ELEV2) / 2)
_brK = [[tC - .1, BK], [tJs - .05, BK], [(tJs - .05 + tArr) / 2, BKm], [tArr, 1], [tB0, 1], [(tB0 + tB1) / 2, BKm], [tB1, BK]]
capas = [dict(tipo="mapa", textura=HJ4K, segs=64, relieve=0, orla=.3, falda="#0d0b08",
              gris=[[g0, .04], [tC, .04], [tC + .8, .22]], oscuro=[[tPr - .35, 0], [tPr + .45, .5], [tB0, .5], [tB0 + .7, 0]]),
         # «cumbre»: sube con glow; «justo encima»: se despega como tapa (llega arriba en «encima»); «hablar»: vuelve a ELEV1
         dict(tipo="losa", poligono=CUMBRE_POL, textura=HJ4K, tinteK=.03, grosor=GROSOR_C,
              elev=[[tC - .1, 0], [tC + .7, ELEV1], [tJs - .05, ELEV1], [tArr, ELEV2], [tB0, ELEV2], [tB1, ELEV1]],
              sale=[[tC - .2, 0], [tC + .25, 1]], brillo="#ffc65a", brilloAncho=2.4,
              brilloK=[[round(a, 3), round(b, 3)] for a, b in _brK]),
         polvo(tC - .1, .9, poligono=CUMBRE_POL, n=60, trozos=16, tam=1.8, vel=1.6, sube=1.3, semilla=23),
         # ★ Nordrassil: brota del ícono del mapa (sobre la losa: sube y baja con ella); copa y halo dorado completos en «Árbol»
         dict(tipo="arbol_mundo", u=NORDRASSIL[0], v=NORDRASSIL[1], alto=10, crecer=[tJu - .45, tAr - .1], semilla=7,
              color="#557f39", colorTronco="#6b4f36", brillo="#ffe9a8", estrella=True),
         polvo(tJu - .4, .8, u=NORDRASSIL[0], v=NORDRASSIL[1] + .006, radio=.016, n=34, trozos=0, tam=1.1, vel=.9, sube=1.0,
               color="#e6d8b0", semilla=41),
         # ★ la prisión DEBAJO, en el papel: P() cuenta la tapa levantada como suelo → dy = −cara. Solo vive con la tapa arriba
         # (tSel ≥ tArr + .1) y se apaga del todo ANTES de que la tapa empiece a bajar (op → 0 en tB0); el haz sube del sello
         # hasta la panza de la tapa
         dict(tipo="sello", u=PRISION_UV[0], v=PRISION_UV[1], dy=round(-CARA2 + .14, 3), radio=6.0, color=VIL,
              t0=tSel, dur=.7, gira=3, haz=round(ELEV2 - .12 * GROSOR_C - .2, 2), semilla=12, op=[[tB0 - .3, 1], [tB0, 0]],
              estrella=True),
         dict(tipo="luz", color=VIL, xyz=[round((PRISION_UV[0] - .5) * 100, 2), 2.4, round((PRISION_UV[1] - .5) * D_HJ, 2)],
              dist=24, decae=1.3, intensidad=[[tSel, 0], [tSel + .75, 22], [tB0 - .3, 22], [tB0, 0]],
              halo="rgba(110,255,150,1)", haloTam=9, haloMax=22)]
cam = [dict(t=g0, u=.665, v=.505, y=0, dist=48, incl=62, giro=-14),                 # pie de la montaña: la cumbre arriba del cuadro
       dict(t=tC, u=.728, v=.405, y=.6, dist=37, incl=57, giro=-12),                # «cumbre»: la losa al centro
       dict(t=tJu, u=.735, v=.40, y=2.6, dist=40, incl=54, giro=-15),
       dict(t=tAr, u=.736, v=.392, y=6.4, dist=40, incl=51, giro=-17, fov=36),      # sigue al árbol hacia arriba
       dict(t=tJs + .2, u=.735, v=.405, y=6.6, dist=42, incl=49, giro=-12, fov=37),
       dict(t=tPr, u=.734, v=.418, y=4.4, dist=44, incl=46, giro=-6, fov=38),       # se agacha: se ve el sello bajo la tapa
       dict(t=tB0, u=.735, v=.416, y=4.5, dist=45, incl=46.5, giro=1, fov=38),      # gira despacio sin dejar de ver el sello
       dict(t=g1, u=.737, v=.40, y=3.4, dist=47, incl=54, giro=6, fov=37)]          # la tapa cierra: vuelve a la vista del 2D
toma("K2b_cima_nordrassil", g0, g1, capas, cam, sol=[-35, 75, 40], desenfoque=8, focoRango=.2,
     noche=[[tPr - .35, 0], [tPr + .6, .2], [tB0, .2], [tB0 + .7, 0]],
     estrella=["«justo encima de la prisión» → la cumbre se despega del mapa como una tapa, con Nordrassil encima, y en su huella "
               "se enciende el sello verde de la prisión con un haz hasta la tapa; al «hablar» la tapa vuelve a cerrar → principio 2 "
               "(el verbo le pasa al mapa: lo que está «encima» se levanta y enseña lo de abajo)",
               "«junto a Nordrassil, el Árbol del Mundo» → el Árbol del Mundo brota del ícono del árbol del propio mapa, sobre la "
               "cumbre, y su copa se completa con halo dorado en «Árbol» → principio 5 (lo nuevo nace de lo viejo, en su sitio)"],
     anclas=dict(cumbre=[*CENT_CUMBRE, 1.0], nordrassil=[*NORDRASSIL, 11.2]),
     anclasXYZ=dict(prision=[round((PRISION_UV[0] - .5) * 100, 2), .4, round((PRISION_UV[1] - .5) * D_HJ, 2)]))

# ======================================================================= K3 · Monte Hyjal: dos vuelos, la subida a pie y la puerta
# REGLA DE ORO (2-dic): vista general = el MAPA PINTADO ORIGINAL de Hyjal (mapas/hyjal_4k.jpg, con sus letras: FELWOOD,
# SUMMIT OF ETERNITY…), plano, inclinado y con desenfoque; el 3D sube SOLO donde habla la voz. Puntos = _puntos.json
# (zona %, mismas u,v del mapa pintado): Bluebell WM 55.0, 82.8 · Fayran INV 68.6, 44.0 · entrada Wowhead 58.4, 57.1 ·
# Cumbre 78.5, 36.9. Contornos medidos en el mapa (cv2, scratch wf/K3): P_SUR = valle del sur (verde del dibujo),
# P_CUMBRE = meseta de la cumbre + su anillo de montañas (máscara de preparar.py diorama), MESETA = solo la meseta,
# BOCA = la faceta en sombra que el dibujo tiene bajo la cresta, justo donde Wowhead pone la entrada.
# Dirección por frase: «dos maestros de vuelo» → dos destellos · «Bluebell» / «Fayran» → sube una FICHA de maestro de
# vuelo (alas) en cada punto · «al sur» → el valle del sur sube en losa con brillo · «más hacia el este» → flecha ·
# «toca llegar a pie» → HUELLAS por el camino del sur hasta Bluebell, que se enciende · «arriba no se vuela» → el arco de
# vuelo choca contra un TECHO DE RUNAS rojo sobre la cumbre (zona teñida) · «la cumbre se recorre a pie» → la cumbre
# sube en DIORAMA (maqueta del dibujo) y las huellas van del pie de Fayran, al sur de Nordrassil, hasta la Cumbre · «mucho más
# salvaje» → brota maleza y la niebla rosa del atardecer (como la captura oficial cima_hyjal_2) · vuelta al papel ·
# «tampoco pide sintonización» → sobre la entrada flota el TOOLTIP del juego «Cima Hyjal / Requiere sintonización» y un
# trazo dorado TACHA la línea roja · «la banda se abre… guardián antiguo, en la puerta» → la BOCA dibujada en el papel se
# vuelve oscuridad (sin arco ni modelo: el primer jefe no tiene modelo en wx/), late el combate y dentro se abren dos
# OJOS ámbar que parpadean en «puerta».
HY = f"{R}/mapas/hyjal_4k.jpg"
DIO = f"{R}/atlas/diorama"
BL, FY, EN, CU = [.550, .828], [.686, .440], [.584, .571], [.785, .369]
ARB = [.733, .380]                      # Nordrassil dibujado en el mapa (copa .715-.755 × .34-.42)
TECHO = [.765, .350]                    # centro del techo de runas (cubre meseta y anillo)
P_SUR = [[0.7588,0.7522],[0.7314,0.7449],[0.7227,0.7185],[0.7051,0.7038],[0.6582,0.6994],[0.6328,0.6789],[0.6357,0.6628],[0.623,0.6613],[0.5889,0.6921],[0.5869,0.7185],[0.5732,0.7434],[0.5771,0.7859],[0.5869,0.7771],[0.6045,0.7111],[0.6357,0.7038],[0.6572,0.7214],[0.6797,0.7111],[0.71,0.7331],[0.7109,0.7493],[0.6914,0.7463],[0.6816,0.7566],[0.7002,0.7786],[0.7178,0.7742],[0.7236,0.7991],[0.709,0.8109],[0.6758,0.7771],[0.6562,0.783],[0.6406,0.7757],[0.6299,0.7889],[0.6133,0.7918],[0.6016,0.846],[0.5908,0.8534],[0.583,0.8446],[0.5732,0.8519],[0.5635,0.846],[0.5625,0.8299],[0.5752,0.8065],[0.5674,0.7947],[0.5391,0.8446],[0.5381,0.8695],[0.5195,0.8783],[0.5127,0.8724],[0.5146,0.8402],[0.5068,0.7991],[0.4912,0.7918],[0.5156,0.7375],[0.5107,0.7229],[0.4951,0.7214],[0.5068,0.7009],[0.4893,0.6877],[0.4756,0.6979],[0.4561,0.6921],[0.4463,0.7038],[0.4834,0.7111],[0.4854,0.7317],[0.498,0.739],[0.5,0.7507],[0.4668,0.7361],[0.4668,0.7683],[0.4619,0.7742],[0.4482,0.7713],[0.4346,0.7449],[0.4277,0.7566],[0.4463,0.7713],[0.4395,0.7918],[0.4609,0.8167],[0.4736,0.7991],[0.4824,0.805],[0.4785,0.8519],[0.4844,0.8695],[0.4688,0.8666],[0.4531,0.8827],[0.4375,0.8768],[0.4346,0.8651],[0.4531,0.8504],[0.4502,0.8152],[0.4404,0.8021],[0.4189,0.7947],[0.4111,0.8006],[0.415,0.8196],[0.3926,0.824],[0.3887,0.8402],[0.4082,0.8607],[0.4131,0.8827],[0.4639,0.915],[0.499,0.8959],[0.5273,0.9032],[0.5361,0.893],[0.5635,0.8944],[0.5801,0.9032],[0.6172,0.8519],[0.6387,0.8343],[0.667,0.846],[0.6816,0.8431],[0.6914,0.8548],[0.7158,0.8519],[0.7217,0.8446],[0.7188,0.824],[0.7432,0.7991],[0.7578,0.805]]
P_CUMBRE = [[0.6685,0.1979],[0.662,0.2136],[0.6595,0.2391],[0.672,0.2916],[0.678,0.3553],[0.691,0.3958],[0.686,0.4085],[0.665,0.4235],[0.6605,0.446],[0.669,0.4648],[0.6895,0.4738],[0.7035,0.4895],[0.7355,0.494],[0.7745,0.5112],[0.7885,0.5022],[0.807,0.4745],[0.8405,0.4685],[0.852,0.4513],[0.85,0.407],[0.854,0.3921],[0.8675,0.3763],[0.8905,0.3681],[0.8995,0.3531],[0.9,0.3276],[0.881,0.2691],[0.848,0.2399],[0.8185,0.2346],[0.7845,0.2399],[0.764,0.2376],[0.737,0.1994],[0.7045,0.1822],[0.683,0.1852]]
MESETA = [[0.6771,0.2183],[0.6762,0.2378],[0.691,0.2861],[0.6893,0.3187],[0.6953,0.3409],[0.6953,0.3578],[0.7092,0.3826],[0.7162,0.3826],[0.7197,0.3578],[0.7284,0.3422],[0.7345,0.3383],[0.764,0.3383],[0.7588,0.3813],[0.7466,0.3983],[0.7458,0.4139],[0.7405,0.4191],[0.7205,0.4217],[0.7075,0.4348],[0.7058,0.4557],[0.7127,0.47],[0.7258,0.4661],[0.7388,0.4452],[0.7475,0.4452],[0.7501,0.4491],[0.7484,0.4739],[0.7657,0.487],[0.7762,0.487],[0.7796,0.4804],[0.7796,0.4661],[0.7666,0.4517],[0.7666,0.4413],[0.7753,0.4322],[0.7953,0.4335],[0.797,0.4478],[0.804,0.4478],[0.8092,0.44],[0.817,0.44],[0.8231,0.4478],[0.837,0.4465],[0.837,0.4361],[0.8266,0.4322],[0.8266,0.4217],[0.8309,0.4113],[0.8309,0.3878],[0.8483,0.3591],[0.87,0.3474],[0.8848,0.3461],[0.8839,0.333],[0.8718,0.3239],[0.8683,0.2822],[0.8613,0.2822],[0.8474,0.2939],[0.8379,0.2926],[0.8379,0.2809],[0.8414,0.2743],[0.8405,0.2613],[0.8118,0.2587],[0.7927,0.2665],[0.764,0.2678],[0.7492,0.2613],[0.7353,0.2404],[0.731,0.2235],[0.7249,0.217],[0.7145,0.217],[0.7023,0.2065],[0.6936,0.2065]]
# la «boca» del dibujo: faceta triangular en sombra bajo la cresta, donde cae el pin de Wowhead (medida a mano en el papel)
BOCA = [[0.5592,0.5743],[0.5674,0.5697],[0.5751,0.5661],[0.5817,0.5615],[0.5855,0.5599],[0.5874,0.5628],[0.591,0.5697],
        [0.5946,0.5763],[0.5882,0.576],[0.5817,0.5763],[0.574,0.576],[0.5663,0.5755]]
OJOS = [.579, .572]                     # en la parte ancha de la boca (2,9 de ancho ahí; centroide .579, .570)
HUELLAS_1 = [[.455, .884], [.48, .886], [.505, .882], [.525, .878], [.54, .87], [.548, .858], [.55, .842]]   # camino del sur → Bluebell
# desde el pie de Fayran (donde el vuelo se estrella) por el prado al SUR de Nordrassil hasta la Cumbre: por el norte el
# bulto del árbol (5 de alto en el diorama) tapaba las pisadas desde cualquier cámara del sur. Medido en hyjal_alt.png:
# desnivel máximo dentro de una pisada 0,10 (dy .12) y todas visibles desde las claves de cámara de abajo
HUELLAS_2 = [[.718, .438], [.733, .436], [.75, .428], [.762, .412], [.768, .392], [.775, .376], CU]
for _nm, _p, _pol in (("BL", BL, P_SUR), ("FY", FY, P_CUMBRE), ("CU", CU, P_CUMBRE), ("H2", HUELLAS_2[0], P_CUMBRE),
                      ("EN", EN, BOCA), ("OJOS", OJOS, BOCA)):
    if not _dentro(_pol, *_p):
        print(f"  AVISO K3: {_nm} {_p} fuera de su polígono")

g0, g1 = F("h_donde_2") - .2, E("h_donde_4") + .3
tDos, tBl, tSur = W("h_donde_2", "dos"), W("h_donde_2", "Bluebell"), W("h_donde_2", "sur")
tFy, tEs, tPri, tPie = W("h_donde_2", "Fayran"), W("h_donde_2", "este"), W("h_donde_2", "primera"), W("h_donde_2", "pie")
tArr, tNo, tVu = W("h_donde_3", "arriba"), W("h_donde_3", "no"), W("h_donde_3", "vuela")
tCum, tRec, tSal, tCat = W("h_donde_3", "cumbre"), W("h_donde_3", "recorre"), W("h_donde_3", "salvaje"), W("h_donde_3", "Cataclysm")
tTam, tSin = W("h_donde_4", "Tampoco"), W("h_donde_4", "sintoniz")
tBan, tAb, tCom = W("h_donde_4", "banda"), W("h_donde_4", "abre"), W("h_donde_4", "combate")
tGu, tPu = W("h_donde_4", "guardi"), W("h_donde_4", "puerta")
tSube, tArriba, tBaja = tCum - .1, tCat + .7, tTam + .45          # diorama: sube 3,8 s · arriba 2,6 s · vuelve en 1,2 s

CHOQUE = [.711, .404]                   # donde el arco FY→cumbre (arco 7, dy 1) cruza el techo (y = 7): s = .328, 38 % del largo

capas = [dict(tipo="mapa", textura=HY, segs=64, relieve=0, orla=.3, falda="#0d0b08",
              gris=[[g0, .04], [tSur - .2, .04], [tSur + .4, .2], [tFy + .9, .2], [tEs + .3, .06], [tSube, .06], [tCum + .6, .22],
                    [tArriba - .3, .22], [tBaja, .06]])]
# ORDEN (revisión): lo que cambia el suelo (losa y diorama) va ANTES que lo que se apoya en suelo() (fichas, huellas, regiones,
# maleza, niebla): atlas.js actualiza las capas en orden y, si no, un cuadro suelto (render --cuadros) usa la altura de otro t.
# «al sur de la montaña»: el valle del sur (contorno real del dibujo) sube en losa con brillo dorado y se hunde tras «Fayran»
capas += [dict(tipo="losa", poligono=P_SUR, textura=HY, tinteK=.03, grosor=.9,
               elev=[[tSur - .15, 0], [tSur + .65, 1.4], [tFy + .7, 1.4], [tFy + 1.4, 0]],
               sale=[[tSur - .25, 0], [tSur + .2, 1], [tFy + 1.2, 1], [tFy + 1.8, 0]],
               op=[[tSur - .25, 0], [tSur - .15, 1], [tFy + 1.7, 1], [tFy + 1.9, 0]], brillo="#ffd27a", brilloAncho=2.2),
          polvo(tSur - .15, .9, poligono=P_SUR, n=60, trozos=16, tam=1.3, vel=1.2, sube=1.0, semilla=13)]
# «la cumbre se recorre a pie»: la cumbre (meseta + anillo) sube en DIORAMA del propio dibujo. `op` lo deja visible SOLO en su
# tramo: con relieve 0 la malla tapa el mapa sin su `gris`, y mientras el mapa va a gris .2 (valle del sur) la cumbre se
# quedaba a color, como si tuviera el foco.
capas += [dict(tipo="diorama", sueloSuave=True, caja=[.06, .08, .95, .95], poligono=P_CUMBRE, altura=f"{DIO}/hyjal_alt.png",
               pintura=f"{DIO}/hyjal_pin.png", alto=7, zocalo=.9,
               relieve=_r15([[tSube, 0], [tCum + 3.8, 1], [tArriba, 1], [tBaja, 0]]),   # U14: cámara a 34-42 u → relieve suave
               op=[[tSube - .1, 0], [tSube, 1], [tBaja + .05, 1], [tBaja + .15, 0]],
               arboles=dict(n=650, tam=.5, coniferas=.85, manchas=2.0, semilla=21))]
# «dos maestros de vuelo»: dos destellos dorados, uno en cada punto
capas += [dict(tipo="nova", u=BL[0], v=BL[1], radio=3.0, color="#ffd27a", t0=tDos, t1=tDos + 1.1, cada=1.1, intensidad=30),
          dict(tipo="nova", u=FY[0], v=FY[1], radio=3.0, color="#ffd27a", t0=tDos + .25, t1=tDos + 1.35, cada=1.1, intensidad=30)]
# «Bluebell»: ficha de maestro de vuelo (alas) · sube con la losa del sur · se enciende en «a pie» cuando llegan las huellas
capas += [dict(tipo="ficha", u=BL[0], v=BL[1], color=AZUL, alto=3.6, t0=tBl - .1, t=tPie, t1=tArr + .5, ancla="bluebell"),
          polvo(tBl - .1, .5, u=BL[0], v=BL[1], radio=.009, n=22, trozos=0, tam=.9, vel=.6, sube=.6, semilla=17),
          polvo(tPie, .6, u=BL[0], v=BL[1], radio=.014, n=30, trozos=0, tam=1.0, vel=.9, sube=.5, semilla=19)]
# «Fayran Elthas, más hacia el este»: su ficha y la flecha que va del uno al otro (FY se enciende cuando llega la punta)
capas += [dict(tipo="ficha", u=FY[0], v=FY[1], color=AZUL, alto=3.6, t0=tFy - .1, t=tEs + .35, t1=tSal - .2, ancla="fayran"),
          polvo(tFy - .1, .5, u=FY[0], v=FY[1], radio=.009, n=22, trozos=0, tam=.9, vel=.6, sube=.6, semilla=23),
          flecha(BL, FY, tEs - .75, AZUL, dur=1.1, ancho=1.0, arco=3.0, curva=.12, op=[[tEs + .8, 1], [tEs + 1.4, 0]])]
# «la primera vez… toca llegar a pie»: huellas de bota por el camino del sur hasta Bluebell (capa «huellas» del kit, paso fijo)
capas += [dict(tipo="huellas", ruta=HUELLAS_1, t0=tPri + .2, dur=round(tPie - tPri - .25, 3), tam=.9, paso=.7, lado=.26,
               color="#1c1008", fresca=.5, dy=.08, op=[[tArr + .4, 1], [tArr + 1.0, 0]])]
# «y arriba NO se VUELA»: en «no» la cumbre se tiñe de rojo y se enciende el techo de runas (lleno a 554,8); el arco de vuelo
# sale de Fayran y su punta llega al techo JUSTO en «vuela» (dur 1,88 → 38 % del largo en tVu): ahí se corta y estalla la nova
capas += [flecha(FY, [.770, .345], tArr - .05, AZUL, dur=1.88, ancho=.9, arco=7.0, curva=-.08, op=[[tVu, 1], [tVu + .12, 0]]),
          dict(tipo="region", poligono=P_CUMBRE, color="#c62a1e", borde="#ff8a6a", opMax=.32,
               op=[[tNo - .05, 0], [tNo + .25, 1], [tCum - .1, 1], [tCum + .4, 0]]),
          dict(tipo="sello", u=TECHO[0], v=TECHO[1], radio=9.0, color="#ff4a3a", t0=tNo - .05, dur=.45, gira=5, haz=-7, dy=7.0,
               op=[[tCum - .1, 1], [tCum + .5, 0]], semilla=29, estrella=True),
          dict(tipo="nova", u=CHOQUE[0], v=CHOQUE[1], radio=3.5, color="#ff4a3a", t0=tVu - .02, t1=tVu + 1.0, cada=1.1, dy=7.0,
               intensidad=40)]
# la cumbre ya subida: brillo dorado en su borde y las huellas que salen del pie de Fayran y rodean Nordrassil por el sur
capas += [dict(tipo="region", poligono=P_CUMBRE, color="#ffd27a", borde="#ffe7a8", suma=True, opMax=.08,
               op=[[tCum + .2, 0], [tCum + .8, 1], [tArriba - .2, 1], [tArriba + .4, 0]]),
          dict(tipo="huellas", ruta=HUELLAS_2, t0=tRec, dur=round(tSal - tRec - .3, 3), tam=.85, paso=.75, lado=.25,
               color="#1c1008", fresca=.5, dy=.12, op=[[tCat + .3, 1], [tCat + .8, 0]]),
          dict(tipo="nova", u=CU[0], v=CU[1], radio=2.5, color="#ffd27a", t0=tSal - .35, t1=tSal + .7, cada=1.1, intensidad=25)]
# «mucho más salvaje que la versión que vimos en Cataclysm»: entra la niebla rosa de la captura oficial de Forever.
# 3-dic (integración, U14): fuera la maleza 3D (260 copas): con la cumbre casi plana eran bolas negras bajo la niebla
# que tapaban «Summit of Eternity» del mapa M; lo «salvaje» lo cuentan la niebla y la foto oficial de efectos.py
capas += [dict(tipo="niebla", poligono=MESETA, n=18, tam=12, alto=2.5, color="#e8b8cc", deriva=[.0006, .0002], semilla=8,
               op=[[tSal - .3, 0], [tSal + .5, .5], [tArriba - .1, .5], [tArriba + .6, 0]])]
# «Tampoco pide sintonización»: el TOOLTIP del juego flota sobre la entrada (unido al punto por su hilo) con la exigencia en
# rojo, y al terminar «sintonización» un trazo dorado la TACHA y la línea se apaga a gris (interfaz + tachón: principios 4 y 7)
capas += [dict(tipo="tooltip", u=EN[0], v=EN[1], dy=3.2, alto=3.6, titulo="Cima Hyjal",
               lineas=[["Banda · 20 jugadores", "#ffffff"], ["Requiere sintonización", "#ff2020"]], tacha=1,
               t0=tTam - .05, t=tSin + .2, t1=tBan - .1, estrella=True),
          polvo(tTam - .05, .5, u=EN[0], v=EN[1], radio=.008, n=18, trozos=0, tam=.8, vel=.5, sube=.5, semilla=37)]
# «la banda se abre con un combate contra un guardián antiguo, en la puerta»: la boca DIBUJADA en el papel se vuelve
# oscuridad con un borde ámbar que late (nada de arco: lo nuevo nace de lo viejo, en su sitio), el combate late en ella y
# dentro se abren dos OJOS ámbar que parpadean en «puerta»
capas += [dict(tipo="region", poligono=BOCA, color="#050403", borde="#7a5a1e", opMax=.85, segs=40,
               op=[[tBan - .1, 0], [tAb + .2, 1]]),
          polvo(tAb, .7, u=OJOS[0], v=OJOS[1], radio=.012, n=26, trozos=6, tam=.9, vel=.7, sube=.5, semilla=41),
          dict(tipo="nova", u=OJOS[0], v=OJOS[1], radio=4.5, color="#ff9a3a", t0=tCom, t1=tPu - .4, cada=1.05, intensidad=30),
          dict(tipo="guardian", u=OJOS[0], v=OJOS[1], dy=.35, ancho=1.6, color="#ffc04a", luz=30, t0=tGu + .05, t=tPu - .1,
               estrella=True)]
# cámara: sueloSuave() da 0 en un mapa sin `altura`; sobre el diorama (meseta ~1, Nordrassil ~4) se mira a `y` explícita para
# que el foco del desenfoque caiga en la maqueta y no 4 unidades por debajo de su superficie
cam = [dict(t=g0, u=.50, v=.56, dist=80, incl=62, giro=-4),                       # el mapa pintado entero, con sus letras
       dict(t=tDos, u=.60, v=.63, dist=64, incl=58, giro=-2),
       dict(t=tBl + .3, u=BL[0] - .01, v=BL[1] - .03, dist=38, incl=52, giro=-10),
       dict(t=tSur + .6, u=.57, v=.77, dist=44, incl=52, giro=-6),
       dict(t=tFy + .2, u=.62, v=.64, dist=54, incl=56, giro=4),
       dict(t=tEs + .4, u=.64, v=.60, dist=52, incl=56, giro=2),
       dict(t=tPri + .6, u=.52, v=.85, dist=34, incl=50, giro=-14),              # 1,2 s de viaje (antes 0,9 s: latigazo)
       dict(t=tPie + .2, u=BL[0] - .01, v=BL[1] + .01, dist=28, incl=48, giro=-12),
       dict(t=tArr + .3, u=.73, v=.42, dist=46, incl=54, giro=6),
       dict(t=tVu + .3, u=.75, v=.38, dist=50, incl=56, giro=4),                 # se ve el techo de runas (dy 7, radio 9)
       dict(t=tCum + .8, u=.74, v=.41, dist=42, incl=48, giro=-4, y=.8),
       dict(t=tRec + 1.5, u=.752, v=.418, dist=36, incl=47, giro=8, y=1.0),      # sigue las huellas por el SUR del árbol
       dict(t=tSal, u=.775, v=.378, dist=34, incl=44, giro=16, y=1.0),           # (desde el sur nada las tapa: medido)
       dict(t=tCat + .3, u=.775, v=.372, dist=34, incl=44, giro=20, y=1.0),
       dict(t=tTam + .1, u=.64, v=.53, dist=42, incl=58, giro=6),                 # vuelta al papel, hacia la entrada
       dict(t=tSin + .3, u=EN[0], v=EN[1] + .02, dist=32, incl=54, giro=-4),      # el tooltip arriba, el punto al centro
       dict(t=tAb, u=OJOS[0], v=OJOS[1] + .01, dist=26, incl=50, giro=-8, y=.3),
       dict(t=tGu, u=OJOS[0], v=OJOS[1], dist=20, incl=47, giro=-14, y=.5),       # incl ≥ 45 (20-45° de la vertical) fuera del 3D grande
       dict(t=g1, u=OJOS[0], v=OJOS[1], dist=16, incl=45, giro=-20, y=.4)]
toma("K3_hyjal_pie", g0, g1, capas, cam, sol=[-45, 70, 25], focoRango=.2,
     desenfoque=[[g0, 6], [tBl, 8], [tSube, 8], [tSal - .1, 10], [tArriba, 10], [tBaja + .1, 8], [g1, 8]],   # global: toma() lo pasa a local
     anclas=dict(bluebell=[*BL, 4.0], fayran=[*FY, 4.0], cumbre=[*CU, 9.0], entrada=[*EN, 7.0]),
     estrella=["«arriba no se vuela» → el arco de vuelo que sale de Fayran se estrella contra un techo de runas rojas sobre la "
               "cumbre → principio 2 (el verbo le pasa al mapa)",
               "«Tampoco pide sintonización» → el tooltip del juego sobre la entrada dice «Requiere sintonización» en rojo y un "
               "trazo dorado lo tacha → principios 4 y 7 (la interfaz como prueba + tachón)",
               "«un guardián antiguo, en la puerta» → la boca dibujada del papel se vuelve oscuridad y en ella se abren dos ojos "
               "ámbar → principio 5 (lo nuevo nace de lo viejo, en su sitio)"])

# ======================================================================= K4 · Marjal Revolcafango: la guarida (dirigida 2-dic)
# REGLA DE ORO (2-dic): base = el MAPA ORIGINAL del Marjal (zamimg 15 en español ×4, con sus letras), plano e inclinado con
# desenfoque; el 3D solo donde habla la voz. Dirección por frase:
#  «Está en el Marjal Revolcafango» → plano general del mapa y la NIEBLA de ciénaga entra por el pantano (improvisación).
#  «al sur de Theramore» → la isla de Theramore sube en losa (contorno real, brillo azul), bandera de la Alianza y flecha
#     azul que baja al SUR hasta la cueva de la guarida.
#  «Y Blizzard dice que vuelve como la recuerdas» → la Ciénaga de los Dracos SUBE como DIORAMA (relieve real del mapa del
#     mundo de Forever, no el del dibujo) con la cámara bajando; en «recuerdas» se enciende la brasa roja de la cueva.
#  «Onyxia» → la dragona sale de la cueva (LiftOff) · «hermana menor de Nefarian» → flecha negra de dragón con el rumbo
#     REAL a Roca Negra (al este exacto de la guarida, lienzo de _pins.json; improvisación) que sale del cuadro hacia el este.
#  «Una dragona del Vuelo Negro que protege a su camada» → el diorama vuelve al papel en 1,2 s, la cuenca sube en losa con
#     brillo de brasa, la dragona da 1,5 vueltas en espiral sobre ella y en «camada» brotan 5 crías.
#  «mientras manipula a las razas mortales» → la dragona se queda en vuelo estático y de sus garras cuelga una CRUCETA de
#     titiritero (capa nueva «hilos», improvisación): un hilo a la bandera de Theramore (Alianza, que vuelve a subir) y otro
#     a un grunt del Poblado Murohelecho (Horda); tirones en «razas» y «mortales»; el mapa se agrisa al tomar ella el control.
# CÁMARA del diorama (U7, revisión del 2-dic): la órbita ALTERNA con la de K3 (K3 gira a la IZQUIERDA, giro -4 → -30). Aquí
#  gira a la DERECHA 30°: giro -22 en «Blizzard» → -1 en «recuerdas» → +6 en «Onyxia» → +8 en «Nefarian» (desacelera:
#  21° en 2,2 s, 7° en 1,2 s, 2° en 1,6 s), con la incl bajando a 41-42 solo con el relieve > .5. Antes, en el papel, una
#  deriva lenta de -6 a -22 (4,4 s) la deja cargada. La vuelta (1,4 s, incl 50 → 56) deshace 12°. Terminar la órbita en +8 y
#  no más a la derecha: con giro positivo el este baja en pantalla y la flecha a Roca Negra se iría a la esquina de abajo;
#  así sale del cuadro por la derecha, a media altura. Encuadres comprobados sin que asome el borde del mapa (proyección
#  con las alturas del diorama, curva monótona como atlas.js).
# Puntos medidos en marjal_4k (mismas u,v que marjal_3d y marjal_3d_alt). Diorama: atlas/diorama/marjal_wb_* (preparar.py
# diorama + _alt sustituido por el recorte de mapas/marjal_3d_alt.png: el del dibujo marcaba el pantano como montaña).
MJ4 = f"{R}/mapas/marjal_4k.jpg"
DIO4_BASE = f"{R}/atlas/diorama/marjal_wb"
D4 = 100 * 2732 / 4096                       # fondo del mapa (marjal_4k 4096×2732)
CUEVA4 = [.536, .766]                        # ícono de cueva de la Guarida de Onyxia (pin WM .523,.761 → ícono del mapa)
CAST4, BAN_TH4, FL_TH4 = [.671, .518], [.650, .528], [.660, .548]     # castillo, bandera y salida de la flecha (en la isla)
GRUNT4, BAN_MH4 = [.350, .320], [.338, .322]                        # Poblado Murohelecho: junto a la choza, bajo el rótulo
ROCA4 = [.80, .772]                          # rumbo a Roca Negra: este exacto de la guarida (sobre el mar)
CRIAS4 = [[.512, .752], [.548, .748], [.522, .786], [.556, .79], [.534, .770]]
# contornos reales (trazados sobre marjal_4k): isla de Theramore, cuenca de la Ciénaga de los Dracos y la caja del diorama
THERA4 = [[.662,.432],[.65,.444],[.644,.444],[.638,.448],[.634,.464],[.627,.473],[.625,.48],[.625,.495],[.627,.502],[.631,.505],
          [.632,.512],[.637,.518],[.637,.527],[.64,.527],[.642,.533],[.649,.534],[.65,.539],[.661,.553],[.666,.553],[.668,.558],
          [.674,.558],[.681,.568],[.677,.575],[.677,.584],[.68,.589],[.685,.589],[.685,.575],[.69,.571],[.69,.561],[.681,.549],
          [.685,.542],[.69,.542],[.695,.536],[.695,.529],[.706,.515],[.704,.49],[.701,.488],[.701,.48],[.697,.479],[.697,.469],
          [.688,.463],[.685,.451],[.684,.451],[.671,.433]]
WB4 = [[.445,.751],[.445,.767],[.456,.809],[.464,.814],[.488,.809],[.529,.853],[.549,.859],[.562,.852],[.573,.836],[.579,.811],
       [.576,.764],[.591,.743],[.594,.727],[.589,.717],[.571,.704],[.519,.696],[.483,.708],[.474,.717],[.463,.738]]
DIO4 = [[.415,.7189],[.4082,.7452],[.4082,.7716],[.418,.817],[.4287,.8448],[.4492,.8624],[.4775,.8668],[.5146,.9019],[.54,.9107],
        [.5693,.9048],[.5859,.8902],[.6025,.8638],[.6133,.8243],[.6143,.7892],[.6289,.7408],[.6279,.7189],[.6172,.7028],
        [.5811,.6999],[.5273,.6837],[.4922,.6852],[.4492,.6999],[.4316,.7013]]
NIEBLA4 = [[.30, .20], [.58, .16], [.62, .34], [.56, .58], [.44, .62], [.30, .50]]          # el pantano (oeste y centro)
for _p in [BAN_TH4, FL_TH4, CAST4]:
    if not _dentro(THERA4, *_p):
        print(f"  AVISO K4: {_p} fuera de la isla de Theramore")
for _p in CRIAS4 + [CUEVA4]:
    if not _dentro(WB4, *_p):
        print(f"  AVISO K4: {_p} fuera de la cuenca")


def _losa4(tramos, elev, grosor):
    """claves de una losa que sube en cada (a, b) y se hunde en b (b None = hasta el final), como ZONA()."""
    E_, S_, O_ = [], [], []
    for a, b in tramos:
        E_ += [[a, 0], [a + .8, elev]]; S_ += [[a - .1, 0], [a + .35, 1]]; O_ += [[a - .1, 0], [a, 1]]
        if b is not None:
            E_ += [[b, elev], [b + .7, 0]]; S_ += [[b + .5, 1], [b + 1.1, 0]]; O_ += [[b + 1.0, 1], [b + 1.2, 0]]
    return dict(elev=E_, sale=S_, op=O_)


def _sv4(x):
    x = min(max(x, 0), 1)
    return x * x * (3 - 2 * x)


def _espiral4(c, t0, t1, r=5.5, vueltas=1.5, th0=50, sentido=-1, n=30):
    """vuelo en espiral (radio 0 → r → 0) alrededor de c: [[t, u, v], …] para `camina`."""
    import math
    out = []
    for i in range(n + 1):
        s = i / n
        rr = r * (_sv4(s / .22) if s < .5 else 1 - _sv4((s - .78) / .22))
        th = math.radians(th0) + sentido * s * vueltas * 2 * math.pi
        out.append([round(t0 + s * (t1 - t0), 3), round(c[0] + rr * math.cos(th) / 100, 4), round(c[1] + rr * math.sin(th) / D4, 4)])
    return out


def _rumbo4(a, b):
    """giro (grados) de un modelo de wow.export que va de a a b (miran a +X), igual que capaModelo con `camina`."""
    import math
    return round(math.degrees(math.atan2((b[1] - a[1]) * 100, (b[2] - a[2]) * D4)) - 90, 1)


k1, k2 = "o_guarida_1", "o_guarida_2"
g0, g1 = F(k1) - .2, E(k2) + .4
tMa, tSur, tTh, tBz, tRe = W(k1, "Marjal"), W(k1, "sur"), W(k1, "Theramore"), W(k1, "Blizzard"), W(k1, "recuerdas")
tOn, tHe, tNf, tDr = W(k2, "Onyxia"), W(k2, "hermana"), W(k2, "Nefarian"), W(k2, "dragona")
tVu, tPr, tCa, tMi = W(k2, "Vuelo"), W(k2, "protege"), W(k2, "camada"), W(k2, "mientras")
tMp, tRz, tMo = W(k2, "manipula"), W(k2, "razas"), W(k2, "mortales")
tD1, tD2, tD3 = tOn - .3, tNf - .46, tMi + .24            # la dragona: sale de la cueva → espiral → vuelo estático
REL4 = _r15([[tBz - .65, 0], [tRe + .75, 1], [tNf + .15, 1], [tNf + 1.35, 0]])   # U14: cámara a 28-40 u → relieve suave   # diorama: sube lento (3,3 s), vuelve en 1,2 s
VUELO4 = _espiral4(CUEVA4, tD2, tD3)
G_D1, G_D3 = _rumbo4(VUELO4[0], VUELO4[1]), _rumbo4(VUELO4[-2], VUELO4[-1])
capas = [dict(tipo="mapa", textura=MJ4, segs=64, relieve=0, orla=.3, falda="#0d0b08",
              gris=[[g0, .06], [tMp - .2, .06], [tMp + .6, .24]]),
         dict(tipo="niebla", n=18, poligono=NIEBLA4, color="#c9d3c0", tam=14, alto=1.5, deriva=[.002, .0005], semilla=7,
              op=[[tMa - .35, 0], [tMa + .4, .45], [tBz - .5, .45], [tBz + .7, 0]], estrella=True),     # ★ «Marjal»
         # «al sur de Theramore»: la isla sube (y vuelve a subir en «mientras»: es la que va a manipular)
         dict(tipo="losa", poligono=THERA4, textura=MJ4, tinteK=.03, grosor=1.2, brillo="#8fc4ff", brilloAncho=2.0,
              **_losa4([(tTh - .9, tBz + .45), (tMi + .2, None)], 2.0, 1.2)),
         polvo(tTh - .9, .9, poligono=THERA4, n=50, trozos=14, tam=2.0, vel=1.6, sube=1.4, semilla=17),
         polvo(tMi + .2, .9, poligono=THERA4, n=50, trozos=14, tam=2.0, vel=1.6, sube=1.4, semilla=23)]
capas += bandera(tTh - .1, BAN_TH4, AZUL, "leon", alto=4.5, giro=20, ancla="theramore")
capas += [flecha(FL_TH4, [.545, .752], tTh + .05, AZUL, dur=1.2, ancho=1.3, arco=4.0, curva=-.1,
                 op=[[tBz + .55, 1], [tBz + 1.25, 0]]),
          # «vuelve como la recuerdas»: la cuenca y su anillo de cerros suben como maqueta pintada
          dict(tipo="diorama", sueloSuave=True, caja=[.40, .655, .66, .935], poligono=DIO4, altura=DIO4_BASE + "_alt.png",
               pintura=DIO4_BASE + "_pin.png", relieve=REL4, alto=7, zocalo=.9, exagera=1.15,
               op=[[REL4[0][0] - .05, 0], [REL4[0][0], 1], [REL4[3][0] + .05, 1], [REL4[3][0] + .1, 0]],   # revisión: costura
               arboles=dict(n=24, tam=1.0, semilla=4, coniferas=0, color="#56692e", color2="#7b8a3c")),
          # «recuerdas»: brasa en la boca de la cueva (fondo de la cuenca = zócalo .9 del diorama; luz a 1,7 sobre él).
          # Revisión: 45 y no 110 (a 1,2 del papel claro, 110 quemaba un disco amarillo de ~7 u) y halo de 5 (el de 9 se
          # cortaba en seco contra el suelo, porque el sprite mira a la cámara y su mitad de abajo queda bajo el terreno)
          dict(tipo="luz", color="#ff6a2a", xyz=[round((CUEVA4[0] - .5) * 100, 2), 2.6, round((CUEVA4[1] - .5) * D4, 2)], dist=22,
               decae=1.4, intensidad=[[tRe - .25, 0], [tRe + .55, 45], [tNf + .15, 45], [tNf + 1.0, 0]],
               halo="rgba(255,110,50,1)", haloTam=5, haloMax=45),
          # «Onyxia»: sale de la cueva
          dict(tipo="modelo", gltf=DRAGON, u=CUEVA4[0], v=CUEVA4[1], dy=[[tD1, 0], [tD2, 2.5]], alto=4.5, anim="LiftOff",
               giro=G_D1, t0=tD1, t1=tD2 - .001, entra="sube", mancha=False),
          polvo(tD1 + .05, 1.0, u=CUEVA4[0], v=CUEVA4[1], radio=.012, n=40, trozos=10, tam=1.4, vel=1.0, sube=1.2, semilla=13),
          # ★ «hermana menor de Nefarian»: rumbo real a Roca Negra (este), flecha de dragón negro que sale del cuadro
          flecha([.540, .760], ROCA4, tHe + .3, "#2a0e0c", dur=1.4, ancho=1.6, arco=6.0, curva=.08, brillo="#7a2a1a",
                 oro="#ff7a3a", borde="#0a0505", op=[[tVu - .6, 1], [tVu, 0]], estrella=True),
          # «Vuelo Negro… protege a su camada»: espiral sobre la cuenca (pisa=False: el vuelo no salta al subir la losa)
          dict(tipo="modelo", gltf=DRAGON, u=CUEVA4[0], v=CUEVA4[1], camina=VUELO4,
               dy=[[tD2, 2.5], [tD2 + 1.4, 5.5], [tD3 - .9, 5.5], [tD3, 12]], alto=4.5, anim="Fly", t0=tD2, t1=tD3 - .001,
               mancha=False),
          dict(tipo="losa", poligono=WB4, textura=MJ4, tinteK=.03, grosor=.8, brillo="#ff6a2a", brilloAncho=2.4, pisa=False,
               **_losa4([(tVu - .2, None)], 1.0, .8)),
          polvo(tVu - .2, .9, poligono=WB4, n=50, trozos=14, tam=1.4, vel=1.3, sube=1.0, semilla=41)]
for i, (u, v) in enumerate(CRIAS4):          # «camada»: sobre la cara de la losa (1.0 + .8·1.12)
    capas.append(dict(tipo="modelo", gltf=CRIA, u=u, v=v, dy=1.9, alto=1.4, anim="Stand", giro=[-100, -55, -120, -70, -85][i],
                      t0=tCa - .2 + i * .15, entra="escala"))
# «mientras manipula a las razas mortales»: vuelo estático, la Horda en Murohelecho y los hilos del titiritero
capas += [dict(tipo="modelo", gltf=DRAGON, u=CUEVA4[0], v=CUEVA4[1], dy=12, alto=4.5, anim="Hover", giro=G_D3,
               vuela=[.35, 1.5], fase=0, t0=tD3, ancla="dragona", mancha=False)]
capas += bandera(tMp + .45, BAN_MH4, ROJO, "", alto=3.8, giro=-20)       # aparecen cuando la cámara se abre y llega el hilo
capas += [dict(tipo="modelo", gltf=GRUNT, u=GRUNT4[0], v=GRUNT4[1], alto=3.0, anim="Stand", giro=-86, t0=tMp + .55, t1=tRz - .001,
               entra="crece", aro="#d9b8ff", ancla="murohelecho"),
          dict(tipo="modelo", gltf=GRUNT, u=GRUNT4[0], v=GRUNT4[1], alto=3.0, anim="EmoteCheer", giro=-86, t0=tRz, aro="#d9b8ff"),
          # ★ los hilos del titiritero (`de.t0v` y `tirones` van ya en tiempo LOCAL: toma() no entra en `de` ni en listas planas)
          dict(tipo="hilos", de=dict(u=CUEVA4[0], v=CUEVA4[1], dy=12, vuela=[.35, 1.5], fase=0, t0v=round(tD3 - g0, 3), baja=1.0),
               a=[[*BAN_TH4, 4.5 + .32], [*GRUNT4, 2.85]], t0=tMp - .05, dur=.95, cada=.3, color="#d9b8ff", grosor=.06,
               comba=.08, tirones=[round(tRz - g0, 3), round(tMo - g0, 3)], largoCruz=2.6, giroCruz=G_D3 + 90, estrella=True)]
# órbita del diorama a la DERECHA (giro -22 → +8 = 30°, desacelera), alterna con K3; la vuelta deshace 12° (ver cabecera)
cam = [dict(t=g0, u=.51, v=.53, dist=66, incl=60, giro=-6, sobre=0),
       dict(t=tSur - .6, u=.55, v=.55, dist=56, incl=58, giro=-10, sobre=0),
       dict(t=tTh + .1, u=.58, v=.63, dist=50, incl=57, giro=-16, sobre=0),
       dict(t=tBz + .25, u=.55, v=.71, dist=40, incl=52, giro=-22, sobre=0),        # arranca la órbita (relieve .18)
       dict(t=tRe + .55, u=.535, v=.775, dist=31, incl=41, giro=-1, sobre=1.2),     # incl < 45 solo con relieve > .5
       dict(t=tOn + .22, u=.536, v=.770, dist=28, incl=42, giro=6, sobre=2),
       dict(t=tNf - .26, u=.62, v=.775, dist=38, incl=50, giro=8, sobre=1.5),       # fin de la órbita: la flecha cruza al este
       dict(t=tDr - .26, u=.62, v=.77, dist=44, incl=56, giro=-4, sobre=0),         # vuelta al papel: deshace 12°
       dict(t=tVu + .46, u=.545, v=.77, dist=38, incl=56, giro=1, sobre=0),
       dict(t=tCa + .24, u=.535, v=.765, dist=32, incl=54, giro=6, sobre=1.9),
       dict(t=tMp + .16, u=.53, v=.70, dist=44, incl=58, giro=6, sobre=2),
       dict(t=tRz + .38, u=.51, v=.57, dist=74, incl=62, giro=4, sobre=0),
       dict(t=g1, u=.51, v=.57, dist=70, incl=62, giro=2, sobre=0)]
# toma() pasa `noche` y `desenfoque` a tiempo local: van en segundos GLOBALES (el desenfoque sube con el diorama)
toma("K4_marjal", g0, g1, capas, cam, sol=[-40, 70, 30], noche=[[g0, .08], [tMp - .2, .08], [tMp + .8, .24]],
     desenfoque=[[g0, 7], [REL4[0][0], 7], [REL4[1][0], 9], [REL4[3][0], 8]], focoRango=.2,
     estrella=["«mientras manipula a las razas mortales» → la dragona en vuelo estático mueve una cruceta de titiritero: un hilo "
               "a la bandera de Theramore (Alianza) y otro a un grunt de Murohelecho (Horda), con tirones en «razas» y "
               "«mortales» → principio 3 (la relación abstracta se vuelve objeto)",
               "«hermana menor de Nefarian» → una flecha negra de dragón sale de la guarida con el rumbo real a Roca Negra y se "
               "va del cuadro por el este → principio 8 (la escala sale del cuadro cuando la historia sale del lugar)",
               "«Marjal Revolcafango» → la niebla de la ciénaga se arrastra sobre el pantano del mapa original → principio 1 "
               "(el sustantivo concreto se vuelve objeto)"],
     anclas=dict(cueva=[*CUEVA4, 2.5], theramore=[*CAST4, 5.3], murohelecho=[*GRUNT4, 3.5]))

# ======================================================================= K5 · la cadena de la Alianza por los Reinos del Este
# REGLA DE ORO (2-dic) + revisión del crítico: UNA toma en el PAPEL de los Reinos del Este, sin mundo real ni 3D grande; sube
# solo la zona de la que se habla y cada frase trae lo suyo, dirigida palabra por palabra:
# «Alianza» → las 3 paradas levantan su bandera · «Estepas Ardientes» → la losa sube con brillo de brasa y suelta brasas ·
# «Vigilia» → anochece y se enciende la hoguera · «Helendis… su misión» → el «!» del juego · «La amenaza de los dragonantes»
# → el RASTREADOR de la misión se llena línea a línea con la voz (estirpes, marcas de dragauros y vermintes, el draco que da
# vueltas) · «Vuelo Negro demasiado cerca» → la Cumbre se enciende y su flecha cae en la Vigilia · relevo: «es una cadena» →
# la cadena enredada · «Yo no camino» → las huellas se detienen y ahí sale la BARRA DE LANZAMIENTO de la Piedra de hogar, que
# se llena con «Claro, Profeta…» y en «apareces» destella en verde: destello de llegada en Villa del Lago · «lo raro / ida y
# vuelta» → extremos y lazo · «Solomon pide ayuda» → la petición aparece a sus pies y late · «Crestagrana… bajo asedio» → una
# EMPALIZADA de estacas brota alrededor del pueblo por tierra (el lago cierra el sur) y en «asedio» se encienden sus
# antorchas · «Y en Ventormenta» → la petición vuela a los pies de Bolvar y él da la espalda («nadie le hace caso») ·
# «Adivina quién está al lado» → luz morada en el hueco junto a él y una PLACA DE NOMBRE del juego sin nombre («???») que en
# «Lady Prestor» se reescribe · «dice que no» → la petición se desenrolla de pie y le cae el sello DENEGADA · «hablar con
# ella» → globo de charla · «te despacha con toda la calma del mundo» → un LACRE negro con la cabeza de dragón negro (el
# ícono del juego) baja despacio y sella el decreto, y Bolvar se va · «el final» → Estepas otra vez: Maxwell «!», flecha a
# la cueva, farol, Ruinas de Thaurissan con contorno de oro y «sabe» → «?» sobre John.
# Revisión del crítico (2-dic): fuera el mundo real de Crestagrana (gnolls, orcos y estandartes) y la sombra de la dragona;
# Bolvar ya no hace EmoteNo; la runa azul de «apareces» (igual a la de K7a) pasa a ser la Piedra de hogar del juego.
import math

RS = "reinos_sur"
VM, VL, RT = UV(RS, "vigilia_morgan"), UV(RS, "villa_lago"), UV(RS, "thaurissan")
SOL, MAXW, HELE = UV(RS, "solomon"), UV(RS, "maxwell"), UV(RS, "helendis")
CUMBRE, PRN_UV, ROWE = UV(RS, "cumbre_roca_negra"), UV(RS, "prof_roca_negra"), UV(RS, "rowe_windsor")   # PRN = polígono de K6
CASTILLO = [.224, .703]       # torreón del Castillo de Ventormenta en las teselas (el pin «bolvar» cae fuera, junto al canal)
BOLV = [.227, .708]           # Bolvar delante del torreón
BOLV_FIN = [.2305, .6972]     # «te despacha»: da unos pasos hacia el torreón, de espaldas
DECRETO = [.2001, .7005]      # 2,6 u a la izquierda de Bolvar en cuadro (cámara al SSO, giro −16…−34): ahí cae la petición
PRESTOR = [.2468, .7251]      # el hueco 2,2 u a su derecha en cuadro: luz morada + placa de nombre (sin modelo de Lady Prestor)
SW_BAN = [.205, .762]         # parada «Ventormenta» (distrito de comercio): su bandera, lejos de Bolvar
RUINAS = [.601, .511]         # rótulo «Ruinas de Thaurissan» del mapa de zona (64.5, 37.5) en reinos_sur; la cueva (RT) al norte
CERCO_C = [.607, .903]        # centro del pueblo de Villa del Lago en las teselas (casas u .595-.625, v .885-.92)
# el cerco por tierra: arco de 170° a 350° (r .03 u, v × 1,778) alrededor del pueblo, mirado en las teselas: el lago cierra el sur
CERCO = [[.5775, .9123], [.5771, .8984], [.5788, .8848], [.5824, .8724], [.5877, .8621], [.5943, .8547], [.6018, .8505],
         [.6096, .8499], [.6173, .8529], [.6242, .8593], [.63, .8687], [.6342, .8805], [.6365, .8937]]
POL_EST = POLZ(RS, "estepas")
# el pin de Helendis cae a .4 u de la bandera de la Vigilia y su «!» se pegaba al asta y al paño (que ondea al este):
# sin modelo de Helendis, el «!» va 1,7 u al OESTE del asta (a la izquierda en cuadro), sobre el halo de la hoguera
HELE_S = [round(VM[0] - .017, 4), HELE[1]]
PIEDRA_HOGAR = "/nucleo/datos/iconos_wow/inv_misc_rune_01.jpg"            # ícono de la Piedra de hogar del juego
CABEZA_DRAGON = "/nucleo/datos/iconos_wow/inv_misc_head_dragon_black.jpg"  # ícono de la Cabeza de Onyxia (dragón negro)


def OVALO(cu, cv, ru, rv, n=40):
    return [[round(cu + ru * math.cos(a), 4), round(cv + rv * math.sin(a), 4)] for a in [i / n * 2 * math.pi for i in range(n)]]


def BLOB(cu, cv, r, n, k=1.7):
    """n puntos repartidos en un disco (espiral áurea); k = 100/D estira v para que el disco sea redondo en el mundo."""
    return [[round(cu + r * math.sqrt((i + .5) / n) * math.cos(i * 2.39996), 4),
             round(cv + r * k * math.sqrt((i + .5) / n) * math.sin(i * 2.39996), 4)] for i in range(n)]


def rastreador(t0, t1, uv, titulo, lineas=(), sub="", ancho=7.0, dy=3.0):
    return dict(tipo="rastreador", u=uv[0], v=uv[1], dy=dy, ancho=ancho, titulo=titulo, sub=sub, t0=t0, t1=t1,
                lineas=[dict(t=t, texto=x) for t, x in lineas])


def aviso(t0, t1, uv, glifo="!", alto=2.0, dy=2.4, **kw):
    return dict(tipo="aviso_mision", u=uv[0], v=uv[1], dy=dy, alto=alto, glifo=glifo, t0=t0, t1=t1, **kw)


def tomaK5(nombre, g0, g1, capas, cam, **EX):
    """toma() + los tiempos anidados que toma() no pasa a local: líneas del rastreador, salida del pergamino (`parte`),
    antorchas de la empalizada (`fuego`) y sello/lacre del decreto. (`noche` y `desenfoque` ya los convierte toma().)"""
    L = lambda x: round(x - round(g0, 3), 3)
    out = []
    for c in capas:
        c = dict(c)
        if c.get("lineas") and isinstance(c["lineas"][0], dict):
            c["lineas"] = [dict(x, t=L(x["t"])) for x in c["lineas"]]
        for k in ("parte", "fuego"):
            if isinstance(c.get(k), (int, float)):
                c[k] = L(c[k])
        for k in ("sello", "lacre"):
            if isinstance(c.get(k), dict):
                c[k] = dict(c[k], t=L(c[k]["t"]))
        out.append(c)
    toma(nombre, g0, g1, out, cam, **EX)


g0, g1 = F("o_alianza1_0") - .2, E("o_alianza1b_3") + .4
# --- palabras (W() busca por PREFIJO sin acentos)
tAli, tEst, tArd = W("o_alianza1_0", "Alianza"), W("o_alianza1_0", "Estepas"), W("o_alianza1_0", "Ardientes")
tVig, tHel, tMis = W("o_alianza1_0", "Vigilia"), W("o_alianza1_0", "Helendis"), W("o_alianza1_0", "mision")
tAme, tDra = W("o_alianza1_0", "amenaza"), W("o_alianza1_0", "dragonantes")
# «La» del título: W() busca por PREFIJO y «la» también es «las» (887,8) → el «la» exacto que va después de «misión»
tLa = min(w["s"] for w in FR["o_alianza1_0"]["words"] if _n(w["w"]) == "la" and w["s"] > tMis)
tLim, tQui, tDie = W("o_alianza1_1", "limpiar"), W("o_alianza1_1", "quince"), W("o_alianza1_1", "diez")
tCua, tUn, tDco = W("o_alianza1_1", "cuatro"), W("o_alianza1_1", "un"), W("o_alianza1_1", "draco")
tVue, tCer = W("o_alianza1_1", "Vuelo"), W("o_alianza1_1", "cerca")
tCmn, tCad = W("relevo_6_0", "camina"), W("relevo_6_0", "cadena")
tQue, tYo = W("relevo_6_0", "Que"), W("relevo_6_0", "Yo")
tCla, tTu, tApa = W("relevo_6_1", "Claro"), W("relevo_6_1", "Tu"), W("relevo_6_1", "apareces")
tBue, tSeg, tAli2 = W("relevo_6_1", "Bueno"), W("relevo_6_1", "seguimos"), W("relevo_6_1", "Alianza")
tRar, tSeis = W("o_alianza1b_0", "raro"), W("o_alianza1b_0", "seis")
tIda, tVta, tEnt = W("o_alianza1b_0", "ida"), W("o_alianza1b_0", "vuelta"), W("o_alianza1b_0", "entre")
tMag, tSo, tVil = W("o_alianza1b_0", "Magistrado"), W("o_alianza1b_0", "Solomon"), W("o_alianza1b_0", "Villa")
tBo, tSW = W("o_alianza1b_0", "Bolvar"), W("o_alianza1b_0", "Ventormenta")
tSo2, tPid, tCre = W("o_alianza1b_1", "Solomon"), W("o_alianza1b_1", "pide"), W("o_alianza1b_1", "Crestagrana")
tAse, tVen2, tNad = W("o_alianza1b_1", "asedio"), W("o_alianza1b_1", "Ventormenta"), W("o_alianza1b_1", "nadie")
tAdi, tQuien, tDic = W("o_alianza1b_1", "Adivina"), W("o_alianza1b_1", "quien"), W("o_alianza1b_1", "dice")
tNo = W("o_alianza1b_1", "no")
tLady, tHab = W("o_alianza1b_2", "Lady"), W("o_alianza1b_2", "hablar")
tDes, tCal, tMun = W("o_alianza1b_2", "despacha"), W("o_alianza1b_2", "calma"), W("o_alianza1b_2", "mundo")
tFin, tMax = W("o_alianza1b_3", "final"), W("o_alianza1b_3", "Maxwell")
tJoh, tCue, tRui = W("o_alianza1b_3", "John"), W("o_alianza1b_3", "cueva"), W("o_alianza1b_3", "Ruinas")
tSab = W("o_alianza1b_3", "sabe")
tBaja = tCer + 2.2                                   # se hunde la losa de las Estepas (pausa antes del relevo)
tParte = tAse + .55                                  # la petición sale volando hacia Ventormenta…
tLlega = tParte + 1.6                                # …y cae a los pies de Bolvar en «nadie» (+ .15)

CRIAS_UV = BLOB(.643, .638, .026, 15)                # las 15 estirpes, al oeste del campamento
DRAG_UV = BLOB(.690, .592, .02, 10)                  # 10 dragauros (sin modelo: marcas rojas de objetivo)
VERM_UV = BLOB(.652, .583, .011, 4)                  # 4 vermintes (marcas moradas)
TRACK_UV = [.748, .70]                               # el rastreador, al este (a la derecha del cuadro)
capas = [PAPEL(RS)]
# ---------------------------------------------------------------- 1 · Estepas Ardientes: la Vigilia y la misión de Helendis
# (la losa vuelve a subir en «Al final», con Maxwell y la cueva de John)
est = ZONA(RS, "estepas", [(tEst, tBaja), (tFin + .3, None)], puntos=[VM, HELE_S, TRACK_UV, MAXW, RT, RUINAS, *CRIAS_UV,
                                                                       *DRAG_UV, *VERM_UV])
est[0].update(brillo="#ff6a28", brilloAncho=2.6)     # «Ardientes»: el glow de la losa es de brasa, no dorado
capas += est
capas += [polvo(tArd - .2, 3.4, area=[.33, .42, .75, .76], areaPol=POL_EST, n=80, trozos=0, tam=.42, vel=.25, sube=3.2,
                vida=2.4, color="#ff7a2a", op=.9, semilla=17)]                      # brasas que suben de las Estepas
# «Alianza»: las 3 paradas de la cadena (Ventormenta, Villa del Lago, la Vigilia) levantan su bandera azul, una tras otra
capas += bandera(tAli + .05, SW_BAN, AZUL, "leon", alto=3.2, giro=10)
capas += bandera(tAli + .4, VL, AZUL, "leon", alto=3.2, giro=10)
# (la de la Vigilia se mete en el suelo cuando se hunde la losa de las Estepas, en vez de desaparecer de golpe)
capas += [dict(b, t1=tBaja + .6, dy=b["dy"] + [[tBaja - .1, 0], [tBaja + .5, -3.4]]) if b["tipo"] == "bandera" else b
          for b in bandera(tAli + .75, VM, AZUL, "leon", alto=3.2, giro=10)]
# «Vigilia»: anochece un poco y se enciende la hoguera de guardia del campamento (luz cálida con halo encima de la losa)
capas += [dict(tipo="luz", xyz=[round((VM[0] - .5) * 100 - .9, 2), 4.3, round((VM[1] - .5) * 56.25 + .6, 2)], color="#ff9a3a",
               dist=12, decae=1.3, intensidad=[[tVig - .2, 0], [tVig + .5, 18], [tBaja, 18], [tBaja + .5, 0]],
               halo="rgba(255,170,80,1)", haloTam=2.6, haloMax=18),
          # «Helendis… y su misión»: el «!» del juego sobre quien da la misión (sin modelo de Helendis)
          aviso(tHel - .1, tLim + .2, HELE_S, "!", alto=2.0, dy=2.0, ancla="mision"),
          dict(rastreador(tLa - .05, tCer + 1.6, TRACK_UV, "La amenaza de los dragonantes",
                          [(tQui, "Estirpe negra: 0/15"), (tDie, "Dragauro negro: 0/10"), (tCua, "Verminte negro: 0/4"),
                           (tUn, "Draco negro: 0/1")], ancho=7.0, dy=2.6), estrella=True),       # ★
          dict(tipo="region", poligono=OVALO(.672, .615, .062, .068), color=ROJO, borde="#ff6a4a", opMax=.2,   # «limpiar la zona»
               op=[[tLim - .1, 0], [tLim + .5, 1], [tCer + 1.8, 1], [tBaja, 0]], elev=[[tLim - .1, 0], [tLim + .5, .08]])]
for i, (u, v) in enumerate(CRIAS_UV):                # «dragonantes»: las estirpes brotan en onda y se quedan en el suelo
    capas.append(dict(tipo="modelo", gltf=CRIA, u=u, v=v, alto=1.05, anim="Stand", giro=(i * 67) % 360, t0=tDra + i * .07,
                      t1=tBaja + .6, entra="crece", zoom=[[tBaja - .1, 1], [tBaja + .5, .02]]))   # se encogen con la losa
for i, (u, v) in enumerate(DRAG_UV):
    capas.append(dict(tipo="sello", u=u, v=v, radio=.6, color="#ff3b2a", t0=tDie + i * .06, dur=.45, gira=0, semilla=40 + i,
                      op=[[tBaja - .4, 1], [tBaja, 0]]))
for i, (u, v) in enumerate(VERM_UV):
    capas.append(dict(tipo="sello", u=u, v=v, radio=.75, color="#b65cff", t0=tCua + i * .1, dur=.45, gira=0, semilla=60 + i,
                      op=[[tBaja - .4, 1], [tBaja, 0]]))
# «un draco negro»: entra desde la Cumbre (noroeste) y da vueltas sobre el campamento
capas += [dict(tipo="modelo", gltf=DRAGON, u=.60, v=.53, dy=6.5, alto=3.4, anim="Fly", t0=tUn - .1, t1=tBaja + .6, entra="escala",
               mancha=False, vuela=[.35, 1.6], zoom=[[tBaja, 1], [tBaja + .6, .02]],
               camina=[[tUn - .1, .585, .52], [tDco + 1.0, .655, .585], [tVue, .705, .615], [tVue + 1.2, .725, .665],
                       [tCer + .3, .69, .70], [tCer + 1.3, .645, .672], [tBaja + .6, .585, .60]]),
          # «El Vuelo Negro está demasiado cerca»: la Cumbre de Roca Negra se enciende y su flecha cae sobre la Vigilia
          dict(tipo="sello", u=CUMBRE[0], v=CUMBRE[1], radio=3.0, color="#ff4a2a", t0=tVue - .1, dur=.9, gira=5, haz=9,
               op=[[tBaja + .8, 1], [tCmn - .2, 0]]),
          flecha(CUMBRE, VM, tVue + .5, ROJO, dur=1.1, ancho=1.3, arco=4.5, curva=.12, borde="#3b0b06", brillo="#ff8a6a",
                 op=[[tBaja, 1], [tBaja + .6, 0]]),
          # «demasiado cerca»: la flecha cae y la Vigilia queda marcada con un anillo rojo de alarma, al pie de la bandera
          dict(tipo="sello", u=VM[0], v=VM[1], radio=1.8, color="#ff4a2a", t0=tCer + .3, dur=.5, gira=-5, semilla=31,
               op=[[tBaja - .3, 1], [tBaja, 0]])]
# ---------------------------------------------------------------- 2 · relevo: la cadena, las huellas y la Piedra de hogar
# «camina mucho: es una cadena» → la cadena entera se dibuja enredada (ida y vuelta, Kalimdor y de vuelta a la Cumbre);
# acaba en «cadena» (+ .25 s) y la cámara se queda en el plano general hasta «Que»
CADENA = [VM, VL, [.42, .79], CASTILLO, [.42, .835], VL, [.665, .79], VM, [.665, .55], RT, PRN_UV, [.56, .52], VM, [.46, .80], ROWE,
          CASTILLO, [.03, .64], [.035, .585], CUMBRE]
capas += [dict(tipo="ruta", ruta=CADENA, t0=tCmn - .1, dur=tCad - tCmn + .35, color="#ffe6a8", borde="#4a2a0a", ancho=.42,
               guion=1.0, hueco=.6, dy=.1, op=[[tQue + .2, 1], [tQue + .8, .4], [tSeg, .4], [tSeg + .8, 0]])]
# «Que la camine el nuevo» → huellas de la Vigilia hacia Villa del Lago… «Yo no camino» → se detienen a medio camino
H55 = [round(VM[0] + (VL[0] - VM[0]) * .55, 4), round(VM[1] + (VL[1] - VM[1]) * .55, 4)]
capas += [dict(tipo="huellas", ruta=[VM, H55], t0=tQue - .05, dur=tYo - tQue + .1, paso=.85, tam=.8, lado=.3, color="#2a1a0e",
               op=[[tSeg, 1], [tSeg + .8, 0]], estrella=True)]                                      # ★
# «Yo no camino… Claro, Profeta: tú solo apareces» → donde se paran las huellas sale la barra de lanzamiento de la Piedra de
# hogar (ícono y nombre del juego), se llena con la voz y en «apareces» destella en verde; en Villa del Lago, el destello de
# llegada (resplandor, onda y chispas que suben girando; sin runas ni columna)
capas += [dict(tipo="lanzamiento", u=H55[0] - .004, v=H55[1] + .004, dy=1.7, ancho=5.2, texto="Piedra de hogar", icono=PIEDRA_HOGAR,
               t0=tYo + .45, dur=tApa - tYo - .45, t1=tApa + .75, estrella=True),                    # ★
          dict(tipo="lanzamiento", modo="llegada", u=VL[0], v=VL[1], t0=tApa, color="#9fdcff", semilla=7, ancla="llegada"),
          dict(tipo="luz", xyz=[round((VL[0] - .5) * 100, 2), 2.2, round((VL[1] - .5) * 56.25, 2)], color="#bfe6ff", dist=10, decae=1.5,
               intensidad=[[tApa - .05, 0], [tApa + .15, 22], [tApa + 1.4, 0]]),
          polvo(tApa, .5, u=VL[0], v=VL[1], radio=.02, n=40, trozos=0, tam=1.1, vel=1.4, sube=1.6, color="#bfe8ff", semilla=23),
          # «lo raro»: se marcan los dos extremos del ir y venir (anillos dorados, sin columna)
          dict(tipo="sello", u=VL[0], v=VL[1], radio=1.5, color=ORO, t0=tRar - .1, dur=.6, gira=3, semilla=8,
               op=[[tSo - .3, 1], [tSo + .3, 0]]),
          dict(tipo="sello", u=CASTILLO[0], v=CASTILLO[1], radio=1.5, color=ORO, t0=tRar + .2, dur=.6, gira=-3, semilla=9,
               op=[[tBo - .3, 1], [tBo + .3, 0]]),
          rastreador(tSeis - .1, tMag + .3, [.43, .745], "Los verdaderos maestros", [(tEnt, "Villa del Lago  ⇄  Ventormenta")],
                     sub="6 misiones", ancho=10.0, dy=2.6),
          # «ida y vuelta»: misma curva en los dos sentidos = un lazo
          flecha(VL, CASTILLO, tIda - .1, AZUL, dur=.9, ancho=1.4, arco=4, curva=.16, op=[[tSo, 1], [tSo + .6, 0]]),
          flecha(CASTILLO, VL, tVta - .05, "#7fa0ff", dur=.9, ancho=1.4, arco=4, curva=.16, op=[[tSo, 1], [tSo + .6, 0]])]
# «Bueno, seguimos con la Alianza» → la bandera de la Vigilia, que se hundió con la losa, vuelve a subir: la cadena sigue
capas += bandera(tAli2 - .1, VM, AZUL, "leon", alto=3.2, giro=10)
# ---------------------------------------------------------------- 3 · Solomon ⇄ Bolvar: Crestagrana y Elwynn en su losa
capas += ZONA(RS, "crestagrana", [(tMag - .2, tAdi)], puntos=[VL, SOL, *CERCO])
capas += ZONA(RS, "elwynn", [(tVil + .2, tFin + .4)], puntos=[BOLV, BOLV_FIN, CASTILLO, SW_BAN, DECRETO, PRESTOR])
SOLO = dict(tipo="modelo", gltf=SOLOMON, u=SOL[0], v=SOL[1], alto=1.6, giro=-100)
BOL = dict(tipo="modelo", gltf=BOLVAR, alto=1.8)
capas += [dict(SOLO, anim="EmoteTalk", t0=tSo, t1=tSo2 - .1, entra="sube", ancla="solomon"),
          # «Solomon pide ayuda»: suplica (el mismo sitio, otra animación); se encoge cuando se hunde Crestagrana
          dict(SOLO, anim="EmoteTalkExclamation", t0=tSo2 - .1, t1=tAdi + .7, zoom=[[tAdi, 1], [tAdi + .6, .02]]),
          polvo(tSo, .5, u=SOL[0], v=SOL[1], radio=.006, n=18, trozos=0, tam=.7, vel=.6, sube=.5, semilla=11),
          dict(BOL, u=BOLV[0], v=BOLV[1], anim="EmoteTalk", giro=-96, t0=tBo, t1=tNad, entra="sube", ancla="bolvar"),
          polvo(tBo, .5, u=BOLV[0], v=BOLV[1], radio=.006, n=18, trozos=0, tam=.7, vel=.6, sube=.5, semilla=12)]
# «Solomon pide ayuda» → la petición aparece a sus pies, salta y late («ayuda») hasta que sale volando en «Y en Ventormenta»
capas += [dict(tipo="pergamino", de=[SOL[0] - .006, SOL[1] + .006], a=DECRETO, t0=tPid - .1, parte=tParte, dur=tLlega - tParte,
               dy=1.0, arco=9.0, tam=.85, t1=tDic)]
# «Crestagrana… vive bajo asedio» → la empalizada brota estaca a estaca alrededor del pueblo (el lago cierra el sur) y en
# «asedio» se encienden sus antorchas; se hunde con la losa de Crestagrana
capas += [dict(tipo="empalizada", ruta=CERCO, paso=.38, alto=1.2, grosor=.09, t0=tCre - .05, dur=tAse + .25 - tCre, centro=CERCO_C,
               inclina=24, fuego=tAse, cadaFuego=3, color="#3e2614", punta="#c9a578", semilla=19,
               op=[[tAdi, 1], [tAdi + .6, 0]], ancla="cerco", estrella=True),                       # ★
          polvo(tCre - .05, tAse + .25 - tCre + .5, area=[.574, .845, .640, .915], n=70, trozos=26, tam=.9, vel=.7, sube=.8,
                vida=1.2, colorTierra="#4a2e18", semilla=37)]
# «Y en Ventormenta nadie le hace caso» → la petición cae a sus pies y Bolvar da la espalda (mira al torreón)
capas += [dict(BOL, u=BOLV[0], v=BOLV[1], anim="Stand", giro=74, t0=tNad, t1=tDes),
          # «te despacha»: se va despacio hacia el torreón, de espaldas, y se queda ahí hasta que se hunde Elwynn
          dict(BOL, u=BOLV[0], v=BOLV[1], anim="Walk", t0=tDes, t1=tDes + 1.8, camina=[[tDes, *BOLV], [tDes + 1.8, *BOLV_FIN]]),
          dict(BOL, u=BOLV_FIN[0], v=BOLV_FIN[1], anim="Stand", giro=60, t0=tDes + 1.8, t1=tFin + .6,
               zoom=[[tFin + .1, 1], [tFin + .55, .02]])]
# «Adivina quién está al lado de Bolvar» → luz morada en el hueco a su lado y la PLACA DE NOMBRE del juego sin nombre;
# «Exacto: Lady Prestor» → la placa se reescribe con su nombre en verde (PNJ amistoso). Sin modelo de ella: solo la placa
capas += [dict(tipo="luz", xyz=[round((PRESTOR[0] - .5) * 100, 2), 4.7, round((PRESTOR[1] - .5) * 56.25, 2)], color="#a86bff",
               dist=7, decae=1.6, intensidad=[[tAdi - .2, 0], [tQuien + .3, 16], [tFin - .2, 16], [tFin + .4, 0]],
               halo="rgba(176,120,255,1)", haloTam=2.4, haloMax=40),
          dict(aviso(tQuien - .05, tLady - .1, PRESTOR, "placa", alto=.62, dy=2.25, texto="???", color="#c4b3ff"), estrella=True),  # ★
          aviso(tLady - .1, tFin + .3, PRESTOR, "placa", alto=.62, dy=2.25, texto="Lady Katrana Prestor", color="#40ff40",
                ancla="prestor"),
          # «hablar con ella» → globo de charla sobre la placa
          aviso(tHab - .1, tDes + .6, [PRESTOR[0] - .003, PRESTOR[1] - .002], "charla", alto=1.3, dy=3.0, color="#efe2c2")]
# «cuando dice que no» → la petición se desenrolla de pie y le cae el sello DENEGADA · «te despacha con toda la calma del
# mundo» → el lacre negro con la cabeza de dragón negro baja despacio (de «despacha» a «mundo») y sella el decreto
capas += [dict(tipo="decreto", u=DECRETO[0], v=DECRETO[1], ancho=2.8, alto=3.5, inclina=60, giro=-28,
               titulo="Petición de Villa del Lago", lineas=["Crestagrana vive bajo asedio.", "Pedimos ayuda a Ventormenta."],
               firma="Magistrado Solomon", sello=dict(t=tNo, texto="DENEGADA", color="#b3141b"),
               lacre=dict(t=tDes, dur=tMun - tDes + .1, icono=CABEZA_DRAGON, color="#1d0f14"),
               t0=tDic - .05, t1=tFin + .5, ancla="decreto", estrella=True)]                          # ★
# ---------------------------------------------------------------- 4 · «Al final»: Maxwell y la cueva de John Andrajoso
capas += [flecha(VL, VM, tFin - .05, AZUL, dur=1.1, ancho=1.3, arco=4, curva=-.1, op=[[tCue, 1], [tCue + .6, 0]]),
          aviso(tMax - .1, tJoh + .9, MAXW, "!", alto=2.0, dy=2.2),               # Maxwell: misión nueva
          flecha(VM, RT, tJoh - .05, ORO, dur=1.3, ancho=1.2, arco=3.5, curva=.12),
          # «una cueva»: anochece y se enciende el farol de la boca de la cueva
          dict(tipo="luz", xyz=[round((RT[0] - .5) * 100, 2), 4.35, round((RT[1] - .5) * 56.25, 2)], color="#ffb35a", dist=14,
               decae=1.4, intensidad=[[tCue - .3, 0], [tCue + .4, 18]], halo="rgba(255,190,100,1)", haloTam=3.0, haloMax=18),
          dict(tipo="region", poligono=OVALO(*RUINAS, .024, .03, 28), color=ORO, borde="#ffe08a", opMax=.18,
               op=[[tRui - .1, 0], [tRui + .5, 1]], elev=[[tRui - .1, 0], [tRui + .5, .1]], ancla="ruinas"),
          aviso(tSab - .1, g1 + 1, RT, "?", alto=2.2, dy=2.4, ancla="john")]     # «Él sabe qué pasó con Windsor»
cam = [dict(t=g0, u=.47, v=.64, dist=82, incl=60, giro=-6),                # el papel entero con sus letras: suben 3 banderas
       dict(t=tEst - .2, u=.58, v=.645, dist=60, incl=56, giro=-6),
       dict(t=tVig, u=.68, v=.655, dist=34, incl=52, giro=-10),
       dict(t=tHel + .6, u=.688, v=.66, dist=25, incl=47, giro=-16),         # la hoguera, la bandera y el «!»
       dict(t=tAme, u=.695, v=.655, dist=28, incl=50, giro=-8),             # el rastreador entra a la derecha
       dict(t=tLim + .4, u=.684, v=.64, dist=33, incl=52, giro=2),
       dict(t=tCua, u=.68, v=.635, dist=30, incl=48, giro=12),
       dict(t=tDco + .4, u=.68, v=.635, dist=31, incl=46, giro=18),
       dict(t=tVue + .6, u=.585, v=.565, dist=50, incl=54, giro=6),         # la Cumbre de Roca Negra y la Vigilia
       dict(t=tBaja + .4, u=.57, v=.58, dist=56, incl=56, giro=2),
       dict(t=tCad, u=.43, v=.63, dist=84, incl=62, giro=0),               # la cadena entera
       dict(t=tQue, u=.46, v=.65, dist=78, incl=61, giro=-2),               # se queda en el general: la cadena completa
       dict(t=tQue + .9, u=.66, v=.75, dist=38, incl=52, giro=-8),          # las huellas
       dict(t=tYo + .5, u=.652, v=.79, dist=32, incl=50, giro=-12),         # se paran: sale la barra de la Piedra de hogar
       dict(t=tTu, u=.632, v=.835, dist=31, incl=53, giro=-14),
       dict(t=tApa + .3, u=.618, v=.862, dist=29, incl=55, giro=-16),       # la barra destella y llega a Villa del Lago
       dict(t=tAli2, u=.5, v=.82, dist=48, incl=58, giro=-8),
       dict(t=tSeis, u=.43, v=.80, dist=58, incl=58, giro=-4),
       dict(t=tVta + .2, u=.42, v=.805, dist=56, incl=57, giro=-2),
       dict(t=tSo + .2, u=.52, v=.845, dist=42, incl=56, giro=-10),         # Solomon sube con Crestagrana
       dict(t=tBo + .2, u=.33, v=.765, dist=46, incl=57, giro=-6),          # Bolvar al otro lado
       dict(t=tSW + .25, u=.50, v=.84, dist=42, incl=57, giro=-9),
       dict(t=tSo2, u=.61, v=.886, dist=26, incl=52, giro=-12),             # Solomon suplica: la petición a sus pies
       dict(t=tCre, u=.607, v=.893, dist=22, incl=54, giro=-2),             # brota la empalizada
       dict(t=tAse + .3, u=.607, v=.895, dist=19.5, incl=55, giro=10),      # el cerco entero con sus antorchas
       dict(t=tParte, u=.605, v=.893, dist=20, incl=55, giro=12),
       dict(t=tParte + .8, u=.42, v=.80, dist=50, incl=57, giro=0),         # la petición cruza el mapa
       dict(t=tLlega + .1, u=.2225, v=.7041, dist=26, incl=51, giro=-10),   # cae a los pies de Bolvar, que da la espalda
       dict(t=tAdi, u=.226, v=.7055, dist=21, incl=48, giro=-16),           # el hueco a su lado: luz morada y la placa «???»
       dict(t=tDic, u=.223, v=.704, dist=20, incl=47, giro=-22),            # la petición se desenrolla a su izquierda
       dict(t=tNo + .4, u=.222, v=.7035, dist=19, incl=47, giro=-25),       # DENEGADA
       dict(t=tLady, u=.224, v=.705, dist=18.5, incl=47, giro=-28),         # la placa se reescribe (tarjeta 2D arriba-der.)
       dict(t=tHab, u=.226, v=.706, dist=18, incl=47, giro=-30),
       dict(t=tDes, u=.214, v=.7015, dist=15, incl=47, giro=-31),           # se acerca al decreto mientras Bolvar se va
       dict(t=tCal, u=.2035, v=.7005, dist=12.5, incl=47, giro=-30),        # el lacre negro, de cerca, despacio
       dict(t=tMun + .5, u=.218, v=.705, dist=19, incl=49, giro=-26),
       dict(t=tFin + .2, u=.5, v=.78, dist=50, incl=56, giro=-8),           # de vuelta al este: la cadena sigue
       dict(t=tMax, u=.69, v=.69, dist=31, incl=50, giro=-10),            # Maxwell: «!» en la Vigilia
       dict(t=tJoh + .6, u=.66, v=.575, dist=38, incl=52, giro=-6),
       dict(t=tCue + .2, u=.62, v=.452, dist=24, incl=48, giro=-12),       # el farol (la tarjeta de John va a la derecha)
       dict(t=tRui + .4, u=.615, v=.475, dist=28, incl=50, giro=-6),
       dict(t=tSab + .3, u=.612, v=.458, dist=25, incl=48, giro=-2),
       dict(t=g1, u=.59, v=.452, dist=29, incl=50, giro=6)]
tomaK5("K5_alianza_este", g0, g1, capas, cam, focoRango=.22, sol=[-40, 80, 30],
       desenfoque=[[g0, 4], [tVig, 7], [tVue, 7], [tVue + 1, 5], [tBaja + .5, 4], [tQue, 4], [tQue + .9, 7], [tApa + 1, 7],
                   [tAli2, 5], [tSW, 5], [tSo2, 7], [tAse, 8.5], [tParte + .3, 5], [tLlega + .1, 7], [tAdi, 8], [tCal, 9],
                   [tFin + .2, 5], [tMax, 8], [g1, 8]],
       noche=[[tVig - .5, 0], [tVig + 1.5, .22], [tBaja, .22], [tCmn, 0], [tAdi - .3, 0], [tQuien + .4, .14], [tFin - .2, .14],
              [tFin + .6, 0], [tJoh, 0], [tCue + .3, .28], [g1, .3]],
       estrella=["«La amenaza de los dragonantes» → el rastreador de la misión se llena línea a línea con la voz → principio 4",
                 "«Yo no camino» → las huellas se detienen a medio camino → principio 2",
                 "«Tú solo apareces» → la barra de lanzamiento de la Piedra de hogar se llena con la voz y destella en Villa del "
                 "Lago → principio 4",
                 "«Ardientes» → la losa sube con brillo de brasa y suelta brasas → principio 2",
                 "«bajo asedio» → una empalizada de estacas brota alrededor de Villa del Lago y enciende sus antorchas → principio 2",
                 "«Adivina quién está al lado» → placa de nombre del juego sin nombre que en «Lady Prestor» se reescribe → principio 6",
                 "«dice que no» → la petición se desenrolla de pie junto a Bolvar y le cae el sello DENEGADA → principio 5",
                 "«con toda la calma del mundo» → un lacre negro con la cabeza de dragón negro baja despacio y sella el decreto → "
                 "principio 3"],
       anclas=dict(vigilia=[*VM, 6.6], lago=[*VL, 2.5], ventormenta=[*CASTILLO, 2.5], cumbre_rn=[*CUMBRE, 2.0],
                   cueva=[*RT, 4.0]))

# ======================================================================= K6a · Windsor preso, en el MAPA ORIGINAL de las Profundidades
# REGLA DE ORO (2-dic): fuera el corte lateral. Base = el mapa de la Guía de mazmorras del juego (zamimg 1584-1 ×4, piso 1)
# inclinado y con desenfoque; 3D grande SOLO en el Bloque de detención (diorama con alturas propias: roca arriba, pasillos
# abajo). DOS tomas (§R48: como mucho ~20 s seguidos de animación sin clip): K6a (968-984,5) y K6a2 (987,7-997,5); en
# medio, «La nota cae de los enemigos de Roca Negra» va en el clip real (scene-115: combate en Roca Negra).
# Dirección por frase: «hay que entrar» → la espiral de la entrada del mapa se enciende como portal · «a las Profundidades
# de Roca Negra» → la cartela original del mapa sube con brillo dorado · «y averiguar qué le pasó» → la ruta dorada baja del
# portal a la entrada norte del anillo, el mapa se oscurece y desde arriba cae un HAZ DE BÚSQUEDA que recoge la ruta y barre
# los pasillos parándose en cada uno · «lo encuentras preso» → el Bloque de detención se levanta tallado en roca bajo el haz
# (sus paredes proyectan la sombra del foco) · «en una celda» → el haz se CLAVA en el nicho de Windsor: destello y el charco
# se cierra · las tres misiones → tres «!» del juego con su nombre (misma capa `signo` que K5 y K9), que «juntas» caminan a
# la celda y se funden en el «?» de Windsor (late con su nombre) · «la información perdida» → la ruta sale de la celda, da
# la vuelta al anillo hasta la escalera y, sin corte, el piso 1 se funde en el piso 2 (§3.5.1 «piso por piso», mismo
# encuadre: la escalera cae en el mismo sitio de los dos mapas) y la ruta sigue desde la escalera · «dos jefes» → sus
# calaveras del mapa saltan como medallas y, a su nombre, sube su sala (Argelmach: gólem, azul; Forjainquina: fuego) y se
# queda con la medalla · «Luego» → vuelve el piso 1 con la puerta de la celda cerrada · «la fuga de la prisión» → la
# PUERTA de hierro da dos golpes, el pasador salta con una chispa y se abre de golpe; la ruta azul de la escolta sale por
# ella y da la vuelta al anillo hasta el almacén.
# ★ (U6/R51; ninguno repite forma de otra toma): K6a = el haz que busca y se clava (principio 2; la jaula de barrotes era la
# de K2) y los «!» que se funden en el «?» (principio 4) · K6a2 = la puerta de la celda con el pasador que salta (principio
# 1; la hoja del piso 2 que caía repetía la lámina de K1: ahora el piso cambia por fundido encadenado).
# Celda: Wowhead no da coordenadas de Windsor; comentarios: «in a cell just to the right of High Interrogator Gerstahn on
# the map» (Gerstahn = la calavera de la isla, 0.4745, 0.9225) → nicho SE del anillo (0.5325, 0.928), puerta al pasillo del
# ONO en (0.527, 0.923); la escolta va «around the Western Half of the Jail Area» y «from the Supply Room side of the
# cellblock to the western side». Escalera piso 1 ↔ 2: el dibujo de la escalera del piso 2 (0.418-0.435, 0.897-0.907) cae
# sobre la banda oeste del anillo del piso 1. Jefes (Wowhead, zona 1584, piso 2): Argelmach 36.4, 65.1 · Forjainquina
# 36.3, 82.3 (calaveras del mapa en 36.35, 64.5 y 36.35, 82.5). Rutas y contornos sacados del mapa (luminancia + Dijkstra
# por los pasillos claros + a mano).
# Diorama: atlas/diorama/prn_bloque.py → prn_bloque_{alt,pin,agua}.png (correrlo antes; ver la cabecera del script).
# Texturas del juego: placa de la cerradura = wx/world/azeroth/stranglethorn/activedoodads/cages/stranglethornlocka.png.
# Cámara a 20-38° de la vertical (incl 52-70).
import math

K6A_MAZ = f"{R}/mapas/mazmorras"
K6A_P1, K6A_P2 = f"{K6A_MAZ}/1584-1_4k.jpg", f"{K6A_MAZ}/1584-2_4k.jpg"
K6A_DIO = f"{R}/atlas/diorama/prn_bloque"
K6A_CANDADO = f"{WX}/world/azeroth/stranglethorn/activedoodads/cages/stranglethornlocka.png"
K6A_D = 100 * 2677 / 4096                      # fondo del mapa de mazmorra en unidades (4096×2677)
tEnt, tProf, tAve = W("o_alianza2_0", "entrar"), W("o_alianza2_0", "Profundidades"), W("o_alianza2_0", "averiguar")
tEnc, tPre, tCel = W("o_alianza2_0", "encuentras"), W("o_alianza2_0", "preso"), W("o_alianza2_0", "celda")
tEsp, tUna2, tUna3 = W("o_alianza2_1", "Esperanza"), W("o_alianza2_1", "Una", 0), W("o_alianza2_1", "Una", 1)
tTres, tJun, tWi2 = W("o_alianza2_1", "tres"), W("o_alianza2_1", "juntas"), W("o_alianza2_1", "Windsor")
tNec = W("o_alianza2_1", "necesita")
tInf, tDos, tJef = W("o_alianza2_2", "informacion"), W("o_alianza2_2", "dos"), W("o_alianza2_2", "jefes")
tSen, tGen = W("o_alianza2_2", "Senor"), W("o_alianza2_2", "general")
tLue, tFuga = W("o_alianza2_3", "Luego"), W("o_alianza2_3", "fuga")
g0, gA = F("o_alianza2_0") - .2, tNec + .45                         # K6a: de «Después» al «?» de Windsor
gB, g1 = tInf - .6, W("o_alianza2_3", "escoltas") - .15             # K6a2: entrega al clip de la escolta (scene-117)
tR1 = tInf - .1                                                     # la ruta sale de la celda hacia la escalera
tF1 = tR1 + .75                                                     # llega a la escalera: el piso 1 se funde en el piso 2
tF2 = tLue - .05                                                    # «Luego»: vuelve el piso 1
tAbre = tFuga + .05                                                 # «la fuga»: el pasador salta y la puerta se abre

PORTAL, CELDA, PUERTA = [.327, .785], [.5325, .928], [.527, .923]
JARG, JFOR = [.3635, .645], [.3635, .825]                                   # calaveras de los jefes (piso 2)
CARTELA = [[.300, .048], [.705, .045], [.712, .112], [.300, .115]]          # «PROFUNDIDADES DE ROCA NEGRA» del mapa
CAJA_BLOQUE = [.39, .77, .55, .995]
# contorno del diorama = el Bloque de detención real ensanchado 0.011 (borde de roca), FUERA de la cartela «BLOQUE DE
# DETENCIÓN» (panel desde u .4858, hasta v .788: sus letras no se tocan); lo escribe prn_bloque.py (_pol.json)
POL_DIO = [[.3922,.8115],[.39,.819],[.39,.8459],[.3939,.85],[.4005,.8533],[.3973,.8754],[.3973,.8814],[.4044,.9363],
           [.4071,.9445],[.4183,.9595],[.4205,.9644],[.4208,.9677],[.422,.9722],[.424,.9759],[.4264,.9786],[.4293,.98],
           [.4411,.9812],[.4584,.9946],[.4902,.9946],[.5055,.9808],[.5251,.9498],[.5287,.9524],[.5319,.9531],[.5383,.9513],
           [.5432,.9472],[.5473,.9389],[.549,.9318],[.549,.9251],[.548,.9184],[.5451,.912],[.538,.9046],[.538,.8918],
           [.54,.8866],[.5407,.8825],[.5405,.869],[.5287,.8328],[.5305,.8283],[.5312,.8242],[.5312,.8197],[.5305,.8156],
           [.5258,.8055],[.5222,.801],[.517,.7992],[.5126,.8006],[.509,.7969],[.5029,.7943],[.5004,.7894],[.4843,.7894],
           [.484,.77],[.4188,.77],[.4164,.7711],[.4135,.7741],[.4108,.7801],[.41,.7842],[.41,.7891],[.4117,.7973],
           [.4093,.8048],[.4022,.8033],[.3985,.804],[.3954,.8063]]
# salas de los jefes en el piso 2 (contorno real, cv2.findContours sobre 1584-2 + a mano)
SALA_ARG = [[.3606,.6264],[.3511,.6377],[.3501,.6522],[.3589,.6709],[.3606,.6885],[.3674,.6896],[.3689,.6885],[.3706,.6799],
            [.3708,.6705],[.3789,.6541],[.3792,.644],[.3762,.6339],[.3672,.6264]]
SALA_FOR = [[.3647,.7531],[.3621,.7564],[.3601,.7733],[.3403,.7762],[.3391,.8084],[.342,.8121],[.3501,.8368],[.356,.842],
            [.3738,.842],[.3801,.8379],[.3896,.8114],[.3906,.8065],[.3911,.78],[.3892,.7747],[.385,.7729],[.3704,.7736],
            [.3691,.7714],[.3687,.7549]]
# portal → sala de entrada → patio (entre el pilar y la roca de abajo) → pasillo hasta la entrada norte del anillo (ahí
# la recoge el haz: la ruta ya no llega a la celda, la celda la encuentra la búsqueda)
ENTRADA = [[.327, .79], [.345, .775], [.365, .762], [.40, .759], [.435, .762], [.465, .775], [.477, .795], [.486, .81]]
# el haz: recoge la ruta en la entrada norte, mira la banda oeste, el fondo del anillo, la banda este y se clava en la celda
HAZ = [[tAve + .2, .486, .812], [tAve + .95, .425, .862], [tEnc - .1, .466, .962], [tPre + .2, .505, .950],
       [tCel - .35, .519, .905], [tCel + .05, CELDA[0], CELDA[1]]]
# la fuga: de la celda hacia el sur por la banda este, el fondo del anillo, la banda oeste y el almacén (nicho NO); el
# tramo hasta la escalera (banda oeste, v .90) es también el camino a la información del piso 2
FUGA = [[.522, .926], [.516, .931], [.509, .94], [.502, .95], [.4985, .958], [.495, .964], [.487, .97], [.478, .9745],
        [.4695, .9735], [.4665, .9695], [.4645, .966], [.4628, .9628], [.455, .961], [.447, .957], [.44, .951], [.433, .944],
        [.428, .937], [.424, .928], [.42, .91], [.417, .89], [.4165, .87], [.419, .85], [.421, .84], [.414, .8335], [.405, .83]]
A_ESCALERA = FUGA[:18] + [[.4195, .90]]
# piso 2: de la escalera (mismo sitio) por el pasillo del oeste a la sala de Forjainquina y al norte hasta Argelmach
# (Dijkstra por los pasillos claros de 1584-2 + revisado a mano)
PISO2 = [[.428, .900], [.430, .880], [.425, .868], [.414, .853], [.403, .840], [.399, .826], [.396, .810], [.389, .797],
         [.380, .795], [.370, .805], [.3645, .815], [.358, .800], [.362, .785], [.3645, .770], [.365, .745], [.366, .715],
         [.364, .69], [.3635, .665]]


def k6a_sube(a, b, alto):
    """claves elev/sale/op de una losa que sube en a y se hunde en b (b None = se queda)."""
    e, s, o = [[a, 0], [a + .75, alto]], [[a - .1, 0], [a + .35, 1]], [[a - .1, 0], [a, 1]]
    if b is not None:
        e += [[b, alto], [b + .6, 0]]; s += [[b + .4, 1], [b + .9, 0]]; o += [[b + .9, 1], [b + 1.05, 0]]
    return dict(elev=e, sale=s, op=o)


def k6a_disco(cu, cv, r, n=24):
    return [[round(cu + r * math.cos(a), 4), round(cv + r * 100 / K6A_D * math.sin(a), 4)]
            for a in [i / n * 2 * math.pi for i in range(n)]]


# ----------------------------------------------------------------------- K6a: entrar, la búsqueda y la celda
ESTRELLA_HAZ = ("«averiguar qué le pasó… lo encuentras preso, en una celda» → un haz de búsqueda cae sobre el bloque a oscuras, "
                "barre los pasillos y se clava en la celda de Windsor → principio 2")
ESTRELLA_SIG = "«esas tres juntas lo que Windsor necesita» → los tres «!» del juego caminan y se funden en su «?» → principio 4"
# el mapa SIN gris: el diorama (que no lee `gris`) queda idéntico al papel con relieve 0 (si no, su contorno se nota)
capas = [dict(tipo="mapa", textura=K6A_P1, segs=64, relieve=0, orla=.3, falda="#0d0b08"),
         # «hay que entrar»: la espiral de la entrada se enciende · «a las Profundidades de Roca Negra»: sube la cartela
         dict(tipo="pozo", u=PORTAL[0], v=PORTAL[1], radio=1.5, color="#7f5cff", color2="#7fe8ff", t0=tEnt - .15, dur=.8,
              intensidad=45),
         dict(tipo="losa", poligono=CARTELA, textura=K6A_P1, tinteK=.03, grosor=.5, brillo=ORO, brilloAncho=1.8, pisa=False,
              **k6a_sube(tProf - .15, tAve + .45, 1.1)),
         polvo(tProf - .1, .7, poligono=CARTELA, n=40, trozos=8, tam=1.4, vel=1.2, sube=1.0, semilla=12),
         # «y averiguar»: la ruta dorada baja del portal hasta la entrada norte del anillo; se apaga cuando el haz encuentra
         dict(tipo="ruta", ruta=ENTRADA, t0=tEnt + .85, dur=tAve + .2 - (tEnt + .85), color="#ffd27a", borde="#3a2208", ancho=.26,
              guion=.45, hueco=.3, dy=.05, puntaColor="rgba(255,226,140,1)", puntaColor2="rgba(255,180,60,0)",
              op=[[tCel, 1], [tCel + .8, 0]]),
         # ★ «averiguar… lo encuentras preso, en una celda»: el HAZ de búsqueda (luz de verdad con sombra + cono) recoge la
         # ruta, barre el bloque parándose en cada pasillo y se clava en el nicho de Windsor; se apaga con el «?»
         dict(tipo="haz", desde=[.56, .78, 22], camina=HAZ, t0=tAve - .1, t1=tWi2 + .35, radio=1.6, radioFin=.75,
              color="#ffe2a8", intensidad=220, estrella=ESTRELLA_HAZ),
         # «lo encuentras preso»: el Bloque de detención sube tallado en roca (sube ~2,6 s, arriba ~4,7 s, vuelve en 1,2 s)
         dict(tipo="diorama", sueloSuave=True, caja=CAJA_BLOQUE, poligono=POL_DIO, altura=K6A_DIO + "_alt.png", pintura=K6A_DIO + "_pin.png",
              aguaMapa=K6A_DIO + "_agua.png", alto=1.1, zocalo=.5, exagera=1.0, borde=1.6, suavizar=1.0, estratos=2.4,
              roca="#5b3d27", segs=360, relieve=[[tPre - .35, 0], [tPre + 2.3, 1], [tTres - .15, 1], [tTres + 1.05, 0]]),
         polvo(tPre - .2, 1.6, poligono=POL_DIO, n=70, trozos=18, tam=1.3, vel=1.1, sube=1.2, semilla=23),
         # «en una celda»: motas doradas que se levantan dentro del haz al clavarse
         polvo(tCel, .7, u=CELDA[0], v=CELDA[1], radio=.006, n=24, trozos=0, tam=.55, vel=.4, sube=.9, color="#ffe2a8",
               semilla=41)]
# las tres misiones: un «!» con su nombre en cuanto la voz lo dice; «esas tres juntas» → caminan a la celda y se funden
# en el «?» dorado de Windsor (misión para entregar), que late con «Windsor». `dy` = pie sobre el suelo (que con el diorama
# arriba es 1,6 / 0,5 / 0 bajo cada «!»: cabezas a 4,4 / 5,6 / 4,4) y converge a 4,2 al juntarse
for i, (u, dy, t, txt) in enumerate([(.495, 2.8, tEsp - .1, "Esperanza perdida"), (.5325, 5.1, tUna2 - .05, "Una nota arrugada"),
                                     (.570, 4.4, tUna3 - .05, "Una brizna de esperanza")]):
    capas.append(dict(tipo="signo", glifo="!", u=u, v=CELDA[1], dy=[[tTres, dy], [tJun + .3, 4.2]], alto=1.8, texto=txt,
                      t0=t, t1=tJun + .35, camina=[[tTres, u, CELDA[1]], [tJun + .3, CELDA[0], CELDA[1]]], fase=i * 2.1))
capas.append(dict(tipo="signo", glifo="?", u=CELDA[0], v=CELDA[1], dy=4.2, alto=2.2, texto="Mariscal Windsor", t0=tJun + .28,
                  zoom=[[tWi2 - .05, 1], [tWi2 + .15, 1.35], [tWi2 + .5, 1]], ancla="windsor", estrella=ESTRELLA_SIG))
# cámara a 20-38° de la vertical; se zambulle con la ruta, sigue al haz y orbita de -14° a -40° al clavarse en la celda;
# vuelve hacia arriba (incl 63-65) al bajar el bloque
cam = [dict(t=g0, u=.50, v=.55, dist=96, incl=70, giro=0),                               # el mapa entero, con su cartela
       dict(t=tProf + .7, u=.49, v=.56, dist=88, incl=66, giro=-2),                     # portal y cartela a la vista
       dict(t=tAve + .4, u=.47, v=.81, dist=44, incl=60, giro=-6),                      # se zambulle con la ruta: entra el haz
       dict(t=tPre - .3, u=.49, v=.89, dist=27, incl=57, giro=-14),                     # el haz barre el fondo del anillo
       dict(t=tCel + .2, u=.527, v=.92, y=1.5, dist=15, incl=58, giro=-40),             # se clava: la celda, por su puerta (SO)
       dict(t=tUna2, u=.53, v=.915, y=2.8, dist=20, incl=54, giro=-22),                 # los «!» con su nombre
       dict(t=tTres - .2, u=.532, v=.915, y=3.0, dist=22, incl=54, giro=-10),
       dict(t=tWi2 + .1, u=.531, v=.92, y=2.8, dist=21, incl=63, giro=-4),              # el «?» de Windsor; vuelve el papel
       dict(t=gA, u=.531, v=.921, y=2.8, dist=22, incl=65, giro=-1)]
toma("K6a_rn_windsor", g0, gA, capas, cam, sol=[-40, 70, 30], desenfoque=8, focoRango=.2,
     noche=[[tAve - .4, 0], [tAve + .6, .42], [tTres, .42], [tTres + 1.2, 0]],
     estrella=[ESTRELLA_HAZ, ESTRELLA_SIG],
     anclas=dict(portal=[*PORTAL, 1.5], celda=[*CELDA, 2.5]))

# ----------------------------------------------------------------------- K6a2: el piso 2 (los dos jefes) y la fuga
ESTRELLA_PUERTA = ("«La fuga de la prisión» → la puerta de hierro de la celda da dos golpes, el pasador salta con una chispa y "
                   "se abre de golpe; la escolta sale por ella → principio 1")
# los dos pisos con la MISMA malla (segs 64, orla .3: profundidad idéntica, sin z-fighting; el piso 2 se pinta después y
# gana). Fundido encadenado (§3.5.1): el piso 1 se queda opaco debajo todo el rato y el piso 2 sube de opacidad ENCIMA en
# 0,7 s y vuelve a bajar en «Luego» (así nunca hay un instante sin mapa ni se oscurece la falda)
capas = [dict(tipo="mapa", textura=K6A_P1, segs=64, relieve=0, orla=.3, falda="#0d0b08"),
         dict(tipo="mapa", textura=K6A_P2, segs=64, relieve=0, orla=.3, falda="#0d0b08",
              op=[[tF1, 0], [tF1 + .7, 1], [tF2, 1], [tF2 + .7, 0]]),
         # ★ la puerta de la celda, CERRADA desde el principio (Windsor sigue preso): se va y vuelve con su piso
         dict(tipo="puerta_celda", u=PUERTA[0], v=PUERTA[1], giro=-111, ancho=.7, alto=1.3, t0=gB + .1, abre=tAbre,
              color="#4a4f57", brillo="#ffcf7a", candado=K6A_CANDADO, ancla="puerta",
              op=[[tF1 + .1, 1], [tF1 + .6, 0], [tF2 + .1, 0], [tF2 + .6, 1]], estrella=ESTRELLA_PUERTA),
         polvo(gB + .1, .5, u=PUERTA[0], v=PUERTA[1], radio=.004, n=16, trozos=0, tam=.5, vel=.5, sube=.4, semilla=61),
         # «la información perdida»: la ruta dorada sale de la celda y da la vuelta al anillo hasta la escalera…
         dict(tipo="ruta", ruta=A_ESCALERA, t0=tR1, dur=tF1 - tR1, color="#ffd27a", borde="#3a2208", ancho=.26, guion=.45,
              hueco=.3, dy=.05, puntaColor="rgba(255,226,140,1)", puntaColor2="rgba(255,180,60,0)",
              op=[[tF1 + .1, 1], [tF1 + .55, 0]]),
         # …y, mientras el piso 1 se funde en el piso 2, sigue desde la MISMA escalera hasta las salas de los dos jefes
         dict(tipo="ruta", ruta=PISO2, t0=tF1 + .45, dur=tSen - .3 - (tF1 + .45), color="#ffd27a", borde="#3a2208", ancho=.26,
              guion=.45, hueco=.3, dy=.05, puntaColor="rgba(255,226,140,1)", puntaColor2="rgba(255,180,60,0)",
              op=[[tF2 + .1, 1], [tF2 + .55, 0]])]
# «dos jefes»: las dos calaveras del mapa saltan como medallas rojas; a su nombre sube su sala, la medalla se posa encima
# y se funde en ella (la calavera de la sala es la misma del mapa): nunca más de 3 losas arriba (U3)
K6A_SALA, K6A_GR = 1.3, .8
K6A_TOPE = K6A_SALA + K6A_GR * 1.12 + .05
for pol, uv, t_med, t_sala, col in ((SALA_ARG, JARG, tDos, tSen, "#7fd8ff"), (SALA_FOR, JFOR, tJef, tGen, "#ff6a2a")):
    capas += [dict(tipo="losa", poligono=pol, textura=K6A_P2, tinteK=.03, grosor=K6A_GR, brillo=col, brilloAncho=1.6, pisa=False,
                   elev=[[t_sala - .2, 0], [t_sala + .7, K6A_SALA], [tLue - .35, K6A_SALA], [tLue + .25, 0]],
                   sale=[[t_sala - .3, 0], [t_sala + .2, 1], [tLue, 1], [tLue + .35, 0]]),
              polvo(t_sala - .15, .8, poligono=pol, n=40, trozos=10, tam=1.1, vel=1.0, sube=.9, semilla=int(t_sala * 3) % 97),
              dict(tipo="losa", poligono=k6a_disco(*uv, .0068), textura=K6A_P2, tinteK=.03, grosor=.3, brillo="#ff3a24",
                   brilloAncho=.9, pisa=False,
                   elev=[[t_med - .05, .05], [t_med + .45, .85], [t_sala - .2, .85], [t_sala + .7, K6A_TOPE],
                         [t_sala + 1.0, K6A_TOPE], [t_sala + 1.25, K6A_TOPE - .4]],
                   sale=[[t_med - .1, 0], [t_med + .25, 1], [t_sala + 1.0, 1], [t_sala + 1.25, 0]])]
# «la fuga de la prisión»: la puerta se abre (polvo del golpe) y la ruta azul de la escolta sale por ella hasta el almacén
capas += [polvo(tAbre + .05, .6, u=PUERTA[0] - .003, v=PUERTA[1] - .001, radio=.004, n=22, trozos=0, tam=.5, vel=.8, sube=.5,
                color="#ffdca0", semilla=67),
          dict(tipo="ruta", ruta=FUGA, t0=tFuga + .3, dur=g1 - tFuga - .45, color="#7fb6ff", borde="#0b1630", ancho=.26,
               guion=.45, hueco=.3, dy=.05, puntaColor="rgba(150,200,255,1)", puntaColor2="rgba(80,140,255,0)")]
# en el piso 2 y en la fuga la acción a la izquierda (las fichas 2D van a la derecha); el fundido de piso se hace con la
# cámara EN MOVIMIENTO (§3 empalmes): de la celda a la escalera y, ya en el piso 2, hacia el norte
cam = [dict(t=gB, u=.475, v=.92, dist=25, incl=60, giro=10),                             # la celda cerrada y el anillo
       dict(t=tF1, u=.45, v=.905, dist=22, incl=58, giro=4),                            # la escalera: cambia el piso
       dict(t=tJef, u=.40, v=.755, dist=30, incl=57, giro=-4),                          # el piso 2: las dos calaveras
       dict(t=tSen + .6, u=.385, v=.665, dist=15, incl=55, giro=-10),                   # Argelmach (más cerca, el 4k se emborrona)
       dict(t=tGen + .5, u=.385, v=.80, dist=16, incl=55, giro=-4),                     # Forjainquina
       dict(t=tLue + .1, u=.515, v=.91, dist=22, incl=58, giro=-30),                    # vuelve el piso 1: la puerta cerrada
       dict(t=tFuga + .2, u=.53, v=.928, dist=14, incl=56, giro=-44),                   # se acerca: la puerta se abre
       dict(t=g1, u=.51, v=.94, dist=18, incl=55, giro=-36)]                            # se abre un poco: la escolta sale
toma("K6a2_rn_jefes", gB, g1, capas, cam, sol=[-40, 70, 30], desenfoque=8, focoRango=.2,
     estrella=ESTRELLA_PUERTA,
     anclas=dict(celda=[*CELDA, 2.5], argelmach=[*JARG, 2.6], forjainquina=[*JFOR, 2.6]))

# ======================================================================= K7 · Haleh y la cueva de Mazthoril → cruzar a Kalimdor
# REGLA DE ORO (2-dic): dos tomas, dos modos, nada de corte genérico.
# K7a = DIORAMA sobre el mapa de zona ORIGINAL de Cuna del Invierno (zamimg 618, ×4, con sus letras): «Haleh» → su estandarte
# en la cima (54.6, 51.2) · «al fondo de la cueva de Mazthoril» → el macizo de Mazthoril sube (contorno trazado sobre el mapa,
# pol_maz4) con su glow, brota la BOCA en su entrada (58.7, 51.8) y el recorrido se ve con RAYOS X a través de la roca hasta
# la RUNA (52.8, 55.8) · «una runa al final de la cueva te lleva hasta ella» → la runa se enciende, late, sube en COLUMNA
# atravesando la montaña y la flecha la lleva a Haleh. Sin nevada (2-dic, crítico): nevar sobre Cuna era el ★ de K1 en la
# misma zona; aquí el suceso lo cuenta la cueva (★). Sin `gris` en el mapa: resaltar es LEVANTAR y BRILLAR (U3).
# K7b = PAPEL del mundo: «para cerrar la cadena de la Alianza» → una CADENA de verdad se forja de la Vigilia de Morgan a
# Ventormenta · «hay que cruzar a Kalimdor» → la cadena cruza el mar en arco hasta Haleh y, al cerrarse, un destello la recorre.
# OJO: toma() pasa a local `noche` y `desenfoque` (y las claves de capa, también `pinturaK`): aquí van en segundos GLOBALES.
MR = "mundo_ruta"
M = {k: UV(MR, k) for k in ("bolvar", "haleh", "kargath", "eitrigg_thrall", "rexxar", "myranda", "brasaliza", "mazthoril",
                             "somnus", "chronalis", "axtroz", "guarida_onyxia", "cumbre_roca_negra", "vigilia_morgan")}
M["rexxar"] = adentro(MR, "desolace", M["rexxar"])                    # el pin cae en la costa, sobre la «A» de KALIMDOR
M["cumbre_roca_negra"] = adentro(MR, "garganta", M["cumbre_roca_negra"])   # en la frontera Garganta/Estepas
ZM = dict(elev=1.3, grosor=.8)                    # en el mapa del mundo las zonas son chicas: losa más baja (K7b, K8, K9)

# --- K7a · el mapa de zona de Cuna del Invierno (preparar: reescalar.py ×4 + preparar.py diorama, ver ESTADO.md)
CUNA = f"{R}/mapas/cuna_invierno_4k.jpg"
DIO = f"{R}/atlas/diorama/mazthoril"
# puntos de mapas/_puntos.json · cuna_invierno (x, y del juego / 100): Haleh (TT npc 10929), entrada (WM mazthoril), runa
HALEH, BOCA, RUNA = [.546, .512], [.587, .518], [.528, .558]
CAJA_MAZ = [.478, .455, .602, .625]
# contorno del macizo de Mazthoril trazado sobre el mapa (la entrada queda justo fuera, al pie de la ladera este)
POL_MAZ = [[.5249, .4667], [.5097, .4806], [.5002, .4941], [.4903, .5163], [.4862, .5363], [.4925, .5666], [.4918, .5837],
           [.4996, .5982], [.5153, .6104], [.5366, .6127], [.56, .6017], [.5761, .5824], [.5768, .5779], [.5727, .5582],
           [.574, .546], [.5795, .5352], [.5835, .5255], [.5846, .5165], [.5812, .5072], [.573, .4955], [.5604, .4857],
           [.5497, .4905], [.5409, .4886], [.5333, .4799], [.5286, .4677]]
# recorrido ESQUEMÁTICO de la cueva (de la boca a la runa del fondo; el mapa no dibuja el interior)
TUNEL_MAZ = [[.587, .518], [.578, .521], [.568, .530], [.559, .541], [.549, .550], [.539, .556], [.528, .558]]
k7 = "o_alianza2_7"
g0, g1 = F(k7) - .2, F("o_alianza2_8") + .45
tHa, tCu, tFo = W(k7, "Haleh"), W(k7, "Cuna"), W(k7, "fondo")
tCv, tMz, tRu, tFi = W(k7, "cueva"), W(k7, "Mazthoril"), W(k7, "runa"), W(k7, "final")
tCv2, tLl, tElla = W(k7, "cueva", 1), W(k7, "lleva"), W(k7, "ella")
REL = _r15([[tFo - .3, 0], [tRu + .3, 1], [tElla + .25, 1], [tElla + 1.25, 0]])   # U14: cámara a 28-33 u → relieve suave     # sube ~2,7 s · se queda · vuelve al papel en 1 s
capas = [dict(tipo="mapa", textura=CUNA, segs=64, relieve=0, orla=.3, falda="#0d0b08"),
         dict(tipo="diorama", sueloSuave=True, caja=CAJA_MAZ, poligono=POL_MAZ, altura=f"{DIO}_alt.png", pintura=f"{DIO}_pin.png", alto=5.5,
              zocalo=.8, roca="#6f7a8a", agua="#5f9fd0", estratos=1.3, relieve=REL,
              pinturaK=_r15([[tFo - .3, 0], [tFo + .9, .2], [tRu + .3, 1], [tElla + .25, 1], [tElla + .95, 0]])),   # la pintura llega
                                                                           # después que el bloque: arranca sin salto de textura
         dict(tipo="aura", poligono=POL_MAZ, color="#bfe6ff", ancho=2.4, zocalo=.8, relieve=REL, base=.06)]  # modo DIORAMA
capas += bandera(tHa - .15, HALEH, AZUL, "ojo", alto=3.2, giro=35, ancla="haleh")
capas += [polvo(tFo - .3, 1.0, poligono=POL_MAZ, n=70, trozos=14, tam=1.6, vel=1.4, sube=1.2, color="#e8eef5",
                colorTierra="#6f7a8a", semilla=17),
          dict(tipo="cueva", t0=tCv - .2, color="#8fd0ff", op=[[tElla + .35, 1], [tElla + 1.1, 0]],
               boca=dict(u=BOCA[0], v=BOCA[1], dt=0, dur=.6, ancho=1.5, giro=85, roca="#5f6b7c"),   # mira al E: el camino del mapa sale de la boca hacia el este
               tunel=dict(ruta=TUNEL_MAZ, dt=round(tMz - tCv + .1, 3), dur=round(tRu - tMz, 3), hondo=.3, ancho=.24),
               runa=dict(u=RUNA[0], v=RUNA[1], dt=round(tRu - tCv + .1, 3), dur=.6, radio=1.1, pulsos=[round(tFi - tCv + .2, 3)]),
               sube=dict(dt=round(tCv2 - tCv + .1, 3), dur=.9, alto=5.0), estrella=True),     # ★ (dt desde t0 = tCv - .2)
          polvo(tCv - .15, .5, u=BOCA[0], v=BOCA[1], radio=.012, n=26, trozos=8, tam=.9, vel=.8, sube=.6, color="#e8eef5",
                colorTierra="#5f6b7c", semilla=29),
          flecha(RUNA, HALEH, tLl - .05, "#5fb4ff", dur=.65, ancho=.9, arco=2.5, curva=.15, dy=.6, oro="#dff3ff",
                 op=[[tElla + .4, 1], [tElla + 1.0, 0]]),
          polvo(tLl + .6, .5, u=HALEH[0], v=HALEH[1], radio=.01, n=26, trozos=0, tam=.9, vel=.7, sube=.8, color="#9fd4ff", semilla=39)]
cam = [dict(t=g0, u=.56, v=.47, dist=50, incl=60, giro=-10, y=0),
       dict(t=tHa, u=.548, v=.50, dist=40, incl=57, giro=-4, y=0),
       dict(t=tCu, u=.556, v=.515, dist=36, incl=54, giro=8, y=0),
       dict(t=tCv, u=.572, v=.528, dist=28, incl=47, giro=34, y=1.2),          # la boca al centro (la vemos de 3/4)
       dict(t=tMz, u=.565, v=.535, dist=28.5, incl=46, giro=35, y=1.6),
       dict(t=tRu, u=.545, v=.548, dist=29, incl=45, giro=36, y=2.2),          # la runa (rayos X) y la cima de Haleh en cuadro
       dict(t=tLl, u=.54, v=.535, dist=31, incl=46, giro=46, y=2.6),
       dict(t=tElla, u=.542, v=.528, dist=33, incl=49, giro=48, y=2.6),
       dict(t=tElla + 1.0, u=.546, v=.512, dist=48, incl=64, giro=16, y=1.0),  # vuelta rápida: sube y deshace el giro
       dict(t=g1, u=.548, v=.505, dist=54, incl=63, giro=6, y=.4)]             # casi el encuadre con que abre K7b (giro ≈ 4)
toma("K7a_mazthoril", g0, g1, capas, cam, sol=[-50, 65, 40], noche=[[g0, .05], [tCu + .6, .16], [g1, .12]],
     desenfoque=[[g0, 6], [tFo, 6], [tRu, 9], [tElla + .3, 9], [g1, 6]], focoRango=.22,     # GLOBALES: toma() los pasa a local
     estrella=["«al fondo de la cueva de Mazthoril» → la boca brota en la entrada real del mapa y el recorrido de la cueva se "
               "enciende con RAYOS X a través del macizo hasta el fondo → principio 1",
               "«te lleva hasta ella» → la runa del fondo late y su columna de luz atraviesa la montaña hasta la cima de Haleh "
               "→ principio 2"],
     anclas=dict(boca=[*BOCA, 1.6], runa=[*RUNA, 1.0]))          # dy SOBRE el suelo (P() ya suma el diorama); «haleh» = la de su bandera

# --- K7b · el papel del mundo: la cadena de la Alianza cruza el mar (entra encima de K7a con fundido encadenado)
k8 = "o_alianza2_8"
g0, g1 = F(k8) - .2, E(k8) + .4
tCe, tCa, tAl = W(k8, "cerrar"), W(k8, "cadena"), W(k8, "Alianza")
tHy, tCz, tKa = W(k8, "hay"), W(k8, "cruzar"), W(k8, "Kalimdor")
capas = [PAPEL(MR)]
capas += ZONA(MR, "cuna_invierno", [(g0 - 4, None)], puntos=[M["haleh"]], **ZM)       # ya arriba y sin polvo: continúa K7a
capas += ZONA(MR, "estepas", [(tCa - .35, None)], puntos=[M["vigilia_morgan"]], **ZM)   # con tCe - .1 subía fuera de cuadro
capas += ZONA(MR, "elwynn", [(tCa - .2, None)], puntos=[M["bolvar"]], **ZM)
capas += bandera(g0 - 4, M["haleh"], AZUL, "ojo", alto=3.6, giro=35, ancla="haleh")
capas += bandera(tAl - .15, M["bolvar"], AZUL, "leon", alto=5.0, ancla="ventormenta")
c0 = tCa - .1                                     # la Vigilia ya está en cuadro (con tCa - .25 quedaba fuera)
capas += [dict(tipo="cadena", t0=c0, color="#d9a441", eslabon=1.7, dy=.5, estrella=True,
               tramos=[dict(de=M["vigilia_morgan"], a=M["bolvar"], dt=0, dur=.6, arco=1.6, curva=.1),
                       dict(de=M["bolvar"], a=M["haleh"], dt=round(tHy - c0, 3), dur=round(tKa + .35 - tHy, 3), arco=10,
                            curva=-.06)]),
          polvo(tKa + .35, .5, u=M["haleh"][0], v=M["haleh"][1], radio=.008, n=28, trozos=0, tam=1.1, vel=.8, sube=.7,
                color="#ffd98a", semilla=41)]
cam = [dict(t=g0, u=.285, v=.15, dist=24, incl=60, giro=4, y=1.0),            # sobre Cuna del Invierno (sigue de K7a)
       dict(t=tCe, u=.48, v=.45, dist=80, incl=59, giro=6, y=0),               # se abre
       dict(t=tCa - .1, u=.57, v=.54, dist=98, incl=60, giro=10, y=0),         # ya abierta cuando sube Estepas y arranca la cadena
       dict(t=tCz - .2, u=.56, v=.53, dist=96, incl=61, giro=10, y=0),
       dict(t=tKa + .35, u=.52, v=.47, dist=90, incl=61, giro=9, y=0),
       dict(t=g1, u=.42, v=.33, dist=72, incl=60, giro=5, y=0)]                  # empuja hacia Kalimdor
toma("K7b_cruce", g0, g1, capas, cam, sol=[-40, 80, 30], noche=.06,
     desenfoque=[[g0, 5], [tCa - .1, 6], [g1, 6]], focoRango=.35,                # GLOBALES: toma() los pasa a local
     estrella="«cerrar la cadena de la Alianza» → una cadena de eslabones de verdad se forja de la Vigilia de Morgan a "
              "Ventormenta y, con «cruzar a Kalimdor», salta el mar en arco hasta Haleh; al cerrarse, un destello la recorre "
              "→ principio 1",
     anclas=dict(ventormenta=[*M["bolvar"], 5.3], haleh=[*M["haleh"], 5.3]))

# K6b · la parte ALTA de Cumbre de Roca Negra en su MAPA ORIGINAL (rehecha 2-dic: el corte lateral corte_rn queda solo
# para K6a/K6c). Base = mapa 1583-7 de la Guía de mazmorras (Cumbre superior), inclinado y con desenfoque, como K10.
# Dirección por frase: «el Amuleto Pirodraco» → una luz roja de dragón se enciende sobre el Trono Espiral · «la sangre» →
# el trono sube (contorno REAL, cv2) y se abre un charco de sangre · «General Drakkisath» → su estandarte de guerra (paño
# Roca Negra de wow.export) sube y se DESENROLLA · «al fondo» → la ruta azul cruza la Sala de Puño Negro hasta el trono ·
# «parte alta» → toda la planta alta sube en losa (el título del mapa a la vista en «Cumbre») · «para abrir esa parte» →
# la planta se apaga, cerrada · «alguien del grupo» → 5 peones de la mesa de guerra brotan al pie de la rampa · «el Sello
# de ascensión» → un anillo gira sobre UNO solo · «con que lo tenga uno» → se enciende el sello del umbral, la planta se
# vuelve a iluminar y el que lo lleva cruza en «uno» · «basta» → nova dorada y los otros cuatro pasan detrás.
# ★ (U6/R51, declarados en toma() y en sus capas): el ESTANDARTE de «General Drakkisath» (principio 1) y los PEONES con
# el anillo sobre uno solo para «alguien del grupo… con que lo tenga uno» (principio 3).
MAZ_RN = f"{R}/mapas/mazmorras"
_L = lambda k: [[round(a - g0, 3), b] for a, b in k]     # toma() NO pasa a local marcha ni anillo (brilloK sí: loc() ya lo convierte)
g0, g1 = F("o_alianza2b_0") - .2, E("o_alianza2b_1") + .4
k0, k1 = "o_alianza2b_0", "o_alianza2b_1"
tPi, tSa, tGe, tDr = W(k0, "Pirodraco"), W(k0, "sangre"), W(k0, "General"), W(k0, "Drakkisath")
tFo, tPa, tCu = W(k0, "fondo"), W(k0, "parte"), W(k0, "Cumbre")
tAb, tAg, tGr, tSe = W(k1, "abrir"), W(k1, "alguien"), W(k1, "grupo"), W(k1, "Sello")
tCo, tBa = W(k1, "Con"), W(k1, "basta")
# contornos REALES del mapa 1583-7 (cv2: zonas de piso pálido + pasillos con escalera; trono = Trono Espiral). Revisión:
# El Horno entero (sala rosa + su rótulo «EL HORNO», que la losa partía por la E y la O) y la pata oeste ceñida a la rampa.
TRONO_RN = [[.4187,.4572],[.4106,.4412],[.397,.4412],[.3811,.4464],[.3779,.4647],[.3713,.4651],[.3711,.452],[.3655,.4348],[.3608,.4356],[.3567,.4651],[.3503,.4647],[.3499,.4539],[.345,.4456],[.3235,.4453],[.3186,.449],[.3171,.455],[.311,.455],[.3101,.4464],[.304,.4449],[.2988,.4654],[.2949,.4688],[.2988,.4867],[.2988,.5013],[.293,.5084],[.293,.5484],[.3191,.5487],[.3201,.5409],[.3308,.5409],[.3345,.5487],[.3418,.5487],[.373,.5387],[.3867,.5446],[.4043,.5458],[.4084,.5394],[.4065,.486],[.4106,.471],[.4187,.4628]]
ALTA_RN = [[.4761,.1368],[.4551,.1472],[.4556,.1652],[.4688,.1704],[.4731,.1786],[.4697,.1913],[.4595,.1966],[.4609,.222],[.4556,.2309],[.4395,.2332],[.4248,.219],[.4141,.228],[.3862,.2287],[.377,.2384],[.332,.2332],[.2866,.2354],[.2852,.2758],[.2979,.2885],[.2983,.3251],[.293,.3341],[.2793,.3326],[.2768,.3386],[.2768,.3909],[.2954,.3909],[.2905,.3827],[.2905,.3558],[.2983,.346],[.3726,.3453],[.3823,.3587],[.3882,.3587],[.3911,.3363],[.3833,.3318],[.374,.3333],[.3652,.3206],[.3516,.3318],[.3145,.3288],[.3115,.2915],[.3169,.2825],[.3477,.2788],[.356,.2818],[.3643,.2975],[.3745,.281],[.3984,.2825],[.4014,.2676],[.4092,.2616],[.4165,.2691],[.418,.2892],[.4146,.4417],[.4165,.4537],[.4165,.4813],[.521,.4828],[.54,.5015],[.5576,.503],[.5674,.5007],[.5732,.4851],[.5835,.4828],[.5972,.5015],[.6416,.503],[.6462,.495],[.6465,.41],[.6508,.4045],[.6508,.381],[.647,.3705],[.651,.36],[.66,.345],[.6612,.29],[.656,.2785],[.6396,.2785],[.628,.29],[.6262,.31],[.6292,.36],[.6255,.3668],[.5905,.3685],[.5878,.3765],[.5878,.4065],[.5905,.412],[.5908,.4387],[.5864,.4462],[.5728,.4469],[.5474,.4365],[.5176,.4469],[.4424,.4469],[.4355,.441],[.4316,.3774],[.437,.3685],[.4775,.3677],[.4858,.3729],[.4946,.3677],[.5488,.3685],[.5562,.3595],[.5518,.3348],[.5518,.2347],[.543,.228],[.5303,.2354],[.5142,.2294],[.5107,.222],[.5132,.1981],[.5059,.1786],[.5156,.1652],[.5151,.1457],[.498,.1368]]
RUTA_FONDO = [[.284, .386], [.284, .338], [.302, .338], [.302, .262], [.425, .248], [.425, .46], [.40, .46], [.385, .488]]
PEON = [[.284, .428], [.284, .39], [.284, .338], [.315, .338]]     # pie de la rampa → umbral → pasillo alto (centro de la rampa)
UMBRAL, ESTANDARTE, SANGRE = [.284, .374], [.344, .452], [.372, .512]
CEN_TR = [.3531, .4961]
capas = [dict(tipo="mapa", textura=f"{MAZ_RN}/1583-7_4k.jpg", segs=64, relieve=0, orla=.3, falda="#0d0b08",
              gris=[[g0, .05], [tSa, .05], [tSa + .8, .14], [tPa, .14], [tPa + .8, .24]]),
         # «Pirodraco»: luz roja de dragón sobre el Trono Espiral (se apaga en sangre)
         dict(tipo="luz", xyz=[round((CEN_TR[0] - .5) * 100, 2), 4.2, round((CEN_TR[1] - .5) * 65.356, 2)], color="#ff4a1a",
              dist=26, intensidad=[[tPi - .2, 0], [tPi + .6, 70], [tSa, 70], [tSa + .8, 15]], halo="rgba(255,96,40,1)",
              haloTam=7, haloMax=150),
         # «la sangre»: sube el Trono Espiral y se abre el charco
         dict(tipo="losa", poligono=TRONO_RN, textura=f"{MAZ_RN}/1583-7_4k.jpg", tinteK=.03, grosor=1.0,
              elev=[[tSa - .35, 0], [tSa + .45, 1.3]], sale=[[tSa - .45, 0], [tSa, 1]], brillo="#ff3a1e", brilloAncho=2.0),
         polvo(tSa - .35, .9, poligono=TRONO_RN, n=50, trozos=14, tam=1.3, vel=1.3, sube=1.1, semilla=41),
         dict(tipo="pozo", u=SANGRE[0], v=SANGRE[1], radio=1.3, color="#4a0006", color2="#ff2a14", t0=tSa, dur=1.0, dy=.15),
         # «General Drakkisath»: su estandarte de guerra sube y se desenrolla (capa nueva)
         dict(tipo="estandarte", u=ESTANDARTE[0], v=ESTANDARTE[1], giro=0, alto=4.4, ancho=1.8, largo=3.4,
              textura=WX + "/world/khazmodan/wetlands/passivedoodads/blackrockbanners/blackrockclanbanner01.png",
              colorRollo="#3a1208", t0=tGe - .15, dur=1.0, ancla="estandarte_dk", estrella=True),
         # «al fondo»: ruta por la Sala de Puño Negro hasta el trono
         dict(tipo="ruta", ruta=RUTA_FONDO, t0=tFo - .3, dur=1.7, color="#7fa6ff", borde="#0d1a3a", ancho=.3, guion=.55,
              hueco=.3, dy=.2),
         # «parte alta»: sube toda la planta alta · «abrir» = se apaga (cerrada) · «Con que lo tenga uno» = se enciende
         dict(tipo="losa", poligono=ALTA_RN, textura=f"{MAZ_RN}/1583-7_4k.jpg", tinteK=.03, grosor=.8,
              elev=[[tPa - .15, 0], [tPa + .65, .5]], sale=[[tPa - .25, 0], [tPa + .2, 1]], brillo="#ffc65a", brilloAncho=1.5,
              oscuro=[[tAb - .1, 0], [tAb + .5, .45], [tCo, .45], [tCo + .7, 0]],
              brilloK=[[tAb - .1, 1], [tAb + .5, .15], [tCo, .15], [tCo + .6, 1.3], [tBa + .6, 1.0]]),
         polvo(tPa - .15, .9, poligono=ALTA_RN, n=90, trozos=18, tam=1.3, vel=1.3, sube=1.0, semilla=43),
         # «alguien del grupo»: 5 peones de la mesa de guerra; «el Sello de ascensión»: el anillo sobre UNO (capa nueva)
         dict(tipo="peones", ruta=PEON, n=5, sep=1.1, alto=1.6, color=AZUL, oro="#d8a23f", t0=tAg - .1,
              marcha=_L([[tCo + .1, 0], [g1 - .2, 1]]), lider=0, anillo=round(tSe - .05 - g0, 3), ancla="portador",
              estrella=True)]
for i in range(5):                                         # cada peón brota con su bocanada (en fila, detrás del primero)
    capas.append(polvo(tAg - .1 + i * .12, .5, u=PEON[0][0], v=round(PEON[0][1] + i * 1.1 / 65.356, 4), radio=.006, n=12,
                       trozos=0, tam=.6, vel=.5, sube=.4, semilla=45 + i))
capas += [dict(tipo="sello", u=UMBRAL[0], v=UMBRAL[1], radio=.7, color="#ffd36a", t0=tCo - .1, dur=.8, gira=3, haz=5),
          dict(tipo="nova", u=UMBRAL[0], v=UMBRAL[1], radio=3.6, color="#ffcf6a", t0=tBa - .1, t1=tBa + 1.2, cada=3,
               intensidad=40)]
cam = [dict(t=g0, u=.40, v=.50, dist=46, incl=56, giro=14),
       dict(t=tPi, u=.38, v=.50, dist=40, incl=55, giro=10),
       dict(t=tSa + .3, u=.37, v=.49, dist=36, incl=52, giro=-4),
       dict(t=tDr + .3, u=.36, v=.48, dist=34, incl=50, giro=-12),
       dict(t=tFo + .2, u=.37, v=.40, dist=42, incl=55, giro=-8),
       dict(t=tCu, u=.46, v=.33, dist=46, incl=58, giro=-2),
       dict(t=E(k0) + .2, u=.45, v=.32, dist=46, incl=58, giro=0),
       dict(t=tAb + .4, u=.33, v=.38, dist=40, incl=56, giro=-14),
       dict(t=tGr, u=.287, v=.44, dist=36, incl=53, giro=-22),
       dict(t=tSe + .3, u=.284, v=.43, dist=34, incl=50, giro=-26),
       dict(t=tCo, u=.286, v=.405, dist=35, incl=51, giro=-22),
       dict(t=tBa, u=.29, v=.378, dist=37, incl=53, giro=-16),
       dict(t=g1, u=.298, v=.356, dist=40, incl=55, giro=-10)]
toma("K6b_cumbre_drakkisath", g0, g1, capas, cam, sol=[-40, 70, 30], desenfoque=8, focoRango=.2,
     noche=[[g0, .08], [tAb, .08], [tAb + .6, .22], [tCo, .22], [tCo + .8, .08]],
     estrella=["«General Drakkisath» → su estandarte de guerra (el paño real del clan Roca Negra, de wow.export) sube junto al Trono Espiral y se desenrolla → principio 1 (el sustantivo concreto se vuelve objeto)",
               "«alguien del grupo… con que lo tenga uno» → cinco peones de mesa de guerra al pie de la rampa; el anillo del Sello gira sobre UNO solo y ese cruza primero el sello del umbral → principio 3 (la relación abstracta se vuelve objeto de mesa)"],
     anclas=dict(trono=[*CEN_TR, 3.6], estandarte=[*ESTANDARTE, 6.0], entrada=[*UMBRAL, 2.6], grupo=[PEON[0][0], .46, 2.2]))

# ======================================================================= K6c · la Horda en la Cumbre de Roca Negra: MAPAS ORIGINALES
# REGLA DE ORO (2-dic): nada de corte lateral (corte_rn queda prohibido para esta toma). Base = el mapa ORIGINAL de la Guía
# de mazmorras (zamimg 1583, ×4): piso 1583-4 = Cumbre INFERIOR con su rótulo, inclinado y con desenfoque. Solo sube en 3D
# la sala de la que habla la voz, como losa con el arte de SU piso (1583-3 Omokk, -2 Voone, -6 Vermiothalak, -7 Estadio) y
# brillo. Dirección por frase: «La orden del Señor de la Guerra» → el PENDÓN de la Horda cae del cielo y se clava como
# una lanza en el margen vacío del pergamino (la orden llega) · «la parte baja de Cumbre» → subrayado de oro bajo
# «INFERIOR» del rótulo · «caer Omokk, Voone y Vermiothalak» → tres losas de pisos distintos suben a alturas distintas
# y una flecha roja sale del pendón a cada una ·
# «documentos… uno de cuatro lugares al azar. Paciencia» → RULETA: aros I-IV en los 4 sitios reales (junto a Omokk, a la
# pila de los ogros, a Vermiothalak y a Voone) y el pergamino lacrado salta de uno a otro hasta caer… y en «Paciencia» se
# va a otro · «La sabiduría de Eitrigg… Thrall, la capital de la Horda» → las losas se hunden, el pergamino vuelve al
# pendón, la flecha sale del mapa hacia el oeste y el emblema de la Horda se enciende · «Y Por la Horda… la cabeza del
# Jefe de Guerra Rend» → el papel pasa al piso de ARRIBA (1583-7: el rótulo cambia a CUMBRE DE ROCA NEGRA), la flecha
# vuelve y cae en el cráneo de Rend con sello rojo, sube el Estadio con su guardia de 4 orcos ·
# «la parte alta de la Cumbre» → el Estadio sube más y la cámara con él.
# ★ (U6/R51, declarados en `estrella=` de toma() y marcados en su capa): el pendón que se clava (principio 1), la ruleta
# de los documentos (principio 3) y la flecha que sale del mapa hacia Orgrimmar y vuelve a por Rend (principio 8).
# Revisión 2-dic: el pendón es capa `pendon` (cae y se clava), NO `estandarte` (K6b ya define `capaEstandarte`, que se
# desenrolla: dos funciones con el mismo nombre rompen atlas.js entero y la forma se repetiría); sin estandarte de Roca
# Negra en el Estadio (K6b alza y desenrolla el de Roca Negra en el mismo mapa 1583-7, 70 s antes).
# Fuentes: warcraft.wiki.gg (Important Blackrock Documents: «Near Highlord Omokk / War Master Voone / Overlord Wyrmthalak /
# the ogre pile»; Voone «down the large ramp from Vosh'gajin»; Urok's Tribute Pile = pila de cráneos en la rampa).
MAZ = f"{R}/mapas/mazmorras"
g0, g1 = F("o_horda_2") - .2, E("o_horda_4") + .4
tOrd, tPar, tBaja = W("o_horda_2", "orden"), W("o_horda_2", "parte"), W("o_horda_2", "baja")
tCae, tOm, tVe = W("o_horda_2", "caer"), W("o_horda_2", "Omokk"), W("o_horda_2", "Vermiothalak")
tVo = (tOm + tVe) / 2                    # Whisper pegó «Voone» al inicio de «Omokk»: va entre los dos
tDoc, tApa, tCua, tPac = (W("o_horda_3", p) for p in ("documentos", "aparecen", "cuatro", "Paciencia"))
tSab, tEit, tLle = W("o_horda_4", "sabiduria"), W("o_horda_4", "Eitrigg"), W("o_horda_4", "lleva")
tThr, tCap, tY, tPor = W("o_horda_4", "Thrall"), W("o_horda_4", "capital"), W("o_horda_4", "Y"), W("o_horda_4", "Por")
tHo2, tCab = W("o_horda_4", "Horda", 1), W("o_horda_4", "cabeza")
tRend, tAlta = W("o_horda_4", "Rend"), W("o_horda_4", "alta")
HORDA = [.17, .40]                       # margen vacío del pergamino (vacío en los pisos 4 y 7): el pendón de la Horda
DE_H = [.185, .41]                       # de aquí salen las flechas (al pie del pendón)
OESTE = [-.12, .38]                      # fuera del mapa: Orgrimmar queda lejos
OMK, PILA, VER, VOO = [.38, .585], [.45, .545], [.576, .603], [.555, .695]     # cráneos del mapa: Omokk, pila de Urok,
REND = [.487, .255]                                                             # Vermiothalak, Voone · Rend en el Estadio
# contornos REALES de cada sala (cv2.findContours sobre el color de la sala en SU piso; polígonos simples comprobados)
OMOKK = [[.3486,.6510],[.3584,.6577],[.3984,.6442],[.4131,.6450],[.4175,.6091],[.4365,.6069],[.4414,.5904],[.4673,.5889],
         [.4736,.5732],[.4673,.5650],[.4380,.5635],[.4351,.5501],[.4111,.5426],[.3486,.5448],[.3467,.6084],[.3589,.6099],
         [.3779,.6338],[.3774,.6450],[.3530,.6450]]                                                     # piso 3, Mok'Doom
VOONE = [[.5520,.6417],[.5571,.6417],[.5576,.6555],[.5646,.6555],[.5646,.7298],[.5453,.7298],[.5453,.6555],[.5515,.6555]]  # piso 2
VERMIO = [[.5454,.5583],[.5430,.5889],[.5308,.5994],[.5312,.6099],[.5430,.6188],[.5439,.6555],[.5742,.6614],[.6104,.6599],
          [.6089,.5531],[.5576,.5493]]                                                                  # piso 6, Sala de la Batalla
ESTADIO = [[.4556,.1420],[.4551,.1697],[.4707,.1689],[.4761,.1794],[.4746,.1913],[.4561,.1936],[.4585,.2115],[.4658,.2212],
           [.4648,.2945],[.4595,.3191],[.5107,.3184],[.5117,.3034],[.5063,.2937],[.5063,.2280],[.5137,.1928],[.4976,.1906],
           [.4971,.1794],[.5010,.1689],[.5156,.1682],[.5156,.1435],[.5000,.1368]]                        # piso 7, Estadio


def piso(pol, n, elev, sube, baja, brillo, semilla):
    """losa de una sala con el arte de SU piso (1583-n): sube en `sube` (elev = altura o claves), se hunde en `baja`."""
    E_ = elev if isinstance(elev, list) else [[sube, 0], [sube + .8, elev]]
    S_, O_ = [[sube - .1, 0], [sube + .35, 1]], [[sube - .1, 0], [sube, 1]]
    if baja is not None:
        h = E_[-1][1]
        E_ = E_ + [[baja, h], [baja + .7, 0]]; S_ += [[baja + .5, 1], [baja + 1.1, 0]]; O_ += [[baja + 1.0, 1], [baja + 1.2, 0]]
    return [dict(tipo="losa", poligono=pol, textura=f"{MAZ}/1583-{n}_4k.jpg", tinteK=.03, grosor=1.0, elev=E_, sale=S_, op=O_,
                 brillo=brillo, brilloAncho=2.4),
            polvo(sube - .1, .9, poligono=pol, n=50, trozos=14, tam=1.4, vel=1.4, sube=1.1, semilla=semilla)]


# orla .02 (3-dic, integración): con .3 el espejo de la orla ponía el rótulo «CUMBRE DE ROCA NEGRA» repetido y al revés,
# en gris, justo encima del rótulo original cada vez que la cámara mira al norte; fuera del papel queda la falda oscura
capas = [dict(tipo="mapa", textura=f"{MAZ}/1583-4_4k.jpg", segs=64, relieve=0, orla=.02, falda="#0d0b08",
              gris=[[g0, .05], [tCae, .2], [tSab, .2], [tSab + 1.0, .06]]),
         # «Y Por la Horda»: el papel pasa al piso de ARRIBA (mismo encuadre del arte: solo cambian el rótulo y las salas)
         dict(tipo="mapa", textura=f"{MAZ}/1583-7_4k.jpg", segs=64, relieve=0, orla=.02, falda="#0d0b08",
              op=[[tY - .05, 0], [tY + 1.1, 1]], gris=[[tY, .06], [tRend, .2]])]
capas += piso(OMOKK, 3, 2.1, tOm, tSab, "#f3dfa0", 41)
capas += piso(VOONE, 2, 2.8, tVo, tSab + .12, "#c99bff", 43)
capas += piso(VERMIO, 6, 1.1, tVe, tSab + .24, "#ff7a8a", 47)
capas += piso(ESTADIO, 7, [[tRend - .05, 0], [tRend + .75, 1.6], [tAlta, 1.6], [tAlta + 1.0, 3.4]], tRend - .05, None, "#ff3a2a", 53)
capas += [
    # «la parte baja»: subrayado de oro bajo «INFERIOR» del rótulo del mapa
    # (pegado al papel con dy=-.3: a .35 de alto la paralaje lo subía encima de las letras; v=.071 = bajo la base de
    # «INFERIOR» (.064) y dentro de la cinta (.078); u = de la I a la R)
    dict(tipo="ruta", ruta=[[.632, .071], [.743, .071]], t0=tBaja - .05, dur=.55, color=ORO, borde="#3a1a08", ancho=.32,
         guion=40, hueco=.1, punta=False, dy=-.3, op=[[tCae, 1], [tCae + .8, 0]]),
    # ★ «La orden del Señor de la Guerra»: el pendón de la Horda CAE y se CLAVA en el margen justo en «orden» (polvo y
    # terrones al clavarse); en «capital de la Horda» su escudo se enciende
    dict(tipo="pendon", u=HORDA[0], v=HORDA[1], alto=5.5, t0=tOrd - .45, cae=.45, color="#1e1410", orla=ORO,
         emblema=f"{R}/pegatinas/escudo_horda.png", giro=-14, inclina=5, haloColor="rgba(255,80,40,1)",
         intensidad=[[tCap - .15, 0], [tCap + .35, 1.0], [tHo2 + .6, 1.0], [tHo2 + 1.3, 0]], estrella=True),
    polvo(tOrd, .4, u=HORDA[0], v=HORDA[1], radio=.012, n=26, trozos=6, tam=1.2, vel=.9, sube=.7, semilla=13),
]
for tB, p in ((tOm, OMK), (tVo, VOO), (tVe, VER)):          # «tienen que caer…»: una flecha del pendón a cada jefe
    capas.append(flecha(DE_H, p, tB + .05, ROJO, dur=.9, ancho=.9, arco=3.5, curva=.1, op=[[tDoc - .3, 1], [tDoc + .4, 0]]))
# ★ RULETA de los documentos: el pergamino sale grande en «documentos», cae al aro I en «aparecen», los aros I-IV brotan
# en «cuatro», gira como bola de ruleta en «lugares al azar» y cae en III… y en «Paciencia» se va al II
# (op sube en «documentos» = la capa entra con la ficha; los aros ya los gobierna t0, así que no cambia nada en pantalla
# y el chequeo cuenta la entrada del pergamino, que no ve en `camina`)
C_ = [.49, .607]
mov = [[tDoc, *C_], [tApa, *C_], [tApa + .45, *OMK], [tCua + .30, *OMK]]
t_ = tCua + .30
for dst, dur, pausa in ((PILA, .18, .03), (VER, .18, .03), (VOO, .19, .04), (OMK, .21, .05), (PILA, .24, .08), (VER, .30, 0)):
    t_ += dur; mov.append([t_, *dst])
    if pausa:
        t_ += pausa; mov.append([t_, *dst])
mov += [[tPac + .08, *VER], [tPac + .53, *PILA], [tEit, *PILA], [tEit + 1.1, .19, .43], [tThr + .6, .19, .43]]
capas.append(dict(tipo="ruleta", puntos=[OMK, PILA, VER, VOO], offs=[None, [0, -.036], None, [0, -.036]], radio=1.6, color="#ffd27a",
                  t0=tCua, cada=.15, op=[[tDoc - .05, 0], [tDoc + .25, 1], [tSab, 1], [tSab + .5, 0]], tam=1.6, camina=mov,
                  t1=tThr + .6, seVa=True,
                  dy=[[tDoc, 3.6], [tApa, 3.6], [tApa + .45, 1.1]], zoom=[[tDoc, 2.2], [tApa, 2.2], [tApa + .45, 1.0]],
                  estrella=True))
capas += [
    # ★ «te lleva a ver a Thrall»: la flecha sale del mapa hacia el oeste (la capital queda lejos: la escala sale del cuadro)
    flecha([.17, .415], OESTE, tLle, ROJO, dur=1.2, ancho=1.2, arco=4.5, curva=-.08, op=[[tPor - .2, 1], [tPor + .4, 0]]),
    # «Por la Horda… la cabeza»: vuelve del oeste y cae en el cráneo de Rend justo en «cabeza»
    flecha([-.12, .30], REND, tPor, ROJO, dur=tCab - tPor, ancho=1.3, arco=6.0, curva=.12, op=[[tRend + .2, 1], [tRend + .8, 0]]),
    dict(tipo="sello", u=REND[0], v=REND[1], radio=1.5, color="#ff3a2a", t0=tCab - .05, dur=.8, gira=8, op=[[tAlta - .3, 1], [tAlta + .3, 0]]),
    polvo(tCab, .5, u=REND[0], v=REND[1], radio=.012, n=24, trozos=0, tam=1.0, vel=.7, sube=.6, semilla=59),
]
# la guardia de Rend: 4 orcos suben con el Estadio (los de atrás rugen a cámara, los de delante en guardia hacia fuera)
for i, (p, gi, an) in enumerate((([.471, .235], -80, "EmoteRoar"), ([.501, .235], -100, "EmoteRoar"),
                                 ([.471, .285], -120, "Ready1H"), ([.501, .285], -60, "Ready1H"))):
    capas.append(dict(tipo="modelo", gltf=GRUNT, u=p[0], v=p[1], alto=1.9, anim=an, giro=gi, t0=tRend + .55 + i * .12,
                      entra="sube", mancha=False))
cam = [dict(t=g0, u=.30, v=.36, y=0, dist=50, incl=58, giro=-12),
       dict(t=tOrd, u=.23, v=.38, y=.8, dist=38, incl=52, giro=-18),
       # 3-dic (revisión antes del render): con v .085-.11 e incl 50 la cámara veía el VACÍO negro detrás del borde de arriba
       # (27 % del cuadro); más cenital y un poco más adentro: el rótulo INFERIOR queda arriba del cuadro y el papel lo llena
       # 3-dic tarde (render medido: 8-12 % de falda negra arriba): más cerca y v un poco más abajo; borde de arriba fuera
       dict(t=tPar, u=.56, v=.20, y=0, dist=32, incl=62, giro=0),
       dict(t=tBaja + .6, u=.64, v=.16, y=0, dist=25, incl=64, giro=-2),
       dict(t=tCae, u=.46, v=.52, y=.5, dist=44, incl=54, giro=-4),
       dict(t=tVe, u=.47, v=.60, y=1.5, dist=42, incl=52, giro=4),
       dict(t=tDoc, u=.49, v=.60, y=1.8, dist=38, incl=54, giro=8),
       dict(t=tCua, u=.48, v=.615, y=2.0, dist=34, incl=58, giro=4),
       dict(t=tPac, u=.48, v=.60, y=2.0, dist=32, incl=60, giro=-2),
       dict(t=tSab, u=.40, v=.52, y=1.0, dist=44, incl=56, giro=-8),
       # desde el este: la flecha se ALEJA hacia el oeste y sale del CUADRO (3-dic: con u .10-.14 salía del papel al vacío negro)
       dict(t=tLle, u=.30, v=.42, y=0, dist=42, incl=54, giro=28),
       dict(t=tCap, u=.28, v=.41, y=.5, dist=38, incl=56, giro=20),
       # 3-dic tarde: del piso de arriba al Estadio la cámara veía 7-14 % de vacío tras el borde norte (el Estadio está
       # a v .14-.32, pegado al rótulo): más cerca, más cenital y el giro corto; el borde norte queda fuera del cuadro
       dict(t=tY, u=.40, v=.29, y=0, dist=46, incl=62, giro=0),
       dict(t=tPor + .4, u=.30, v=.34, y=0, dist=56, incl=68, giro=0),
       dict(t=tCab, u=.48, v=.25, y=.5, dist=34, incl=57, giro=1),
       dict(t=tRend, u=.49, v=.23, y=1.6, dist=24, incl=51, giro=0),
       dict(t=tAlta, u=.49, v=.235, y=2.2, dist=24, incl=58, giro=6),
       # «la parte alta»: la cámara sube con el Estadio y lo rodea para tender en diagonal esta sala larga y estrecha
       # (de frente ocupaba el 16-20 % del ancho; así, ~40 %)
       dict(t=tAlta + 1.0, u=.488, v=.235, y=3.4, dist=20, incl=62, giro=18),
       dict(t=g1, u=.488, v=.24, y=3.6, dist=20, incl=63, giro=22)]
toma("K6c_cumbre_horda", g0, g1, capas, cam, sol=[-40, 70, 30], desenfoque=8, focoRango=.2,
     estrella=["«La orden del Señor de la Guerra» → la orden llega como el pendón de la Horda: cae del cielo y se clava como una "
               "lanza en el margen del pergamino (el asta cimbrea, el paño da un latigazo) y en «la capital de la Horda» su "
               "escudo se enciende → principio 1 (el sustantivo concreto se vuelve objeto)",
               "«uno de cuatro lugares al azar. Paciencia» → ruleta sobre el mapa: brotan los aros I-IV en los cuatro sitios "
               "reales y el pergamino lacrado salta de uno a otro como bola de ruleta hasta caer en el III; en «Paciencia» se "
               "va al II → principio 3 (la relación abstracta, el azar, se vuelve objeto de mesa)",
               "«te lleva a ver a Thrall, en la capital de la Horda» → la flecha roja sale del borde del mapa hacia el oeste, "
               "donde queda Orgrimmar, y en «Por la Horda» vuelve de fuera y cae en el cráneo de Rend → principio 8 (la "
               "escala sale del cuadro cuando la historia sale del lugar)"],
     anclas=dict(horda=[*HORDA, 6.0], omokk=[*OMK, 1.2], pila=[*PILA, 1.0], vermio=[*VER, 1.2], voone=[*VOO, 1.2],
                 estadio=[*REND, 1.5], rend=[*REND, 3.2]))

# ======================================================================= K8 · la Horda por el mundo (Orgrimmar → Desolace → Peste → Marjal)
# REGLA DE ORO (2-dic) + crítica del 2-dic: el papel del mundo PLANO con sus letras; solo sube en losa con glow la zona que
# nombra la voz. SIN 3D grande: ninguna frase de este tramo presenta un lugar nuevo ni un suceso que haya que ver en 3D
# (U1, árbol §3.1 paso 1: «que camina por Desolace, entre Sierra Espolón y Feralas» solo UBICA). Hilo propio = EL VIAJE
# DEL CAMPEÓN: un orco (tú: «te manda») y su rastro cruzan el mundo por tramos; cada tramo cae en su destino. Por frase:
#  «lo que trae el viento» → ★ tres ráfagas entran del mar a Orgrimmar · «el relato de Thrall» → latido en su sala y rótulo
#  · «el Campeón de la Horda te manda» → el orco sube y saluda · «a buscar a Rexxar» → rastro rojo por los Baldíos
#  · «que camina por Desolace» → Desolace sube en losa con glow y las HUELLAS de Rexxar siguen su patrulla REAL (puntos de
#  Wowhead, norte → sur) con el orco corriendo detrás · «entre Sierra Espolón y Feralas» → las vecinas, contorno tenue y
#  rótulo con su dirección · «el testimonio» → sello de oro y rótulo donde el orco alcanza a Rexxar · «Myranda… Peste del
#  Oeste» → sube la Peste (contorno trazado del mapa de zona: el de zonas.json es Alterac) con glow verde, anochece y crece
#  el CALDERO · «Ilusiones oculares» → hierve · «veinte ojos de dragauro negro» → ★ el contador de la misión hecho objeto:
#  20 ojos (como el ícono del objeto) brotan en corro con su línea «Ojo de dragauro negro: k/20» y el orco lo celebra
#  · «la prueba de los cráneos» → rótulo · «cuatro dragones» → ★ cuatro ojos de dragón (azul, verde, bronce, rojo) se
#  abren sobre el corro; «de tu tamaño» → se hinchan con un golpe de luz · «me escuchan con respeto» → los 24 miran a
#  cámara y se inclinan · «sus cráneos, todavía más» → ★ los cuatro ojos de dragón se vuelven su cráneo (el ícono real
#  del objeto) y se inclinan otra vez; los ojos parpadean · «con esos ojos» → caen en espiral al caldero · «disfraz…
#  Amuleto… Dracónica» → polvo morado, sello del amuleto bajo el orco, que RUGE como dragón (sin tinte en el modelo: U10)
#  · «disfrazado al Marjal» → rastro morado · «Brasaliza, un dragón negro» → aterriza, ruge, y el orco le hace el saludo.
#  El reparto de los cuatro vuelos por el mapa es de K9 (U7): aquí la cámara se queda en el corro.
import math

g0, g1 = F("o_horda_5") - .2, E("o_hordab_0") + .4
tVi, tTh, tCa = W("o_horda_5", "viento"), W("o_horda_5", "Thrall"), W("o_horda_5", "Campeon")
tBu, tRx, tCm = W("o_horda_5", "buscar"), W("o_horda_5", "Rexxar"), W("o_horda_5", "camina")
tDes, tSi, tFe = W("o_horda_5", "Desolace"), W("o_horda_5", "Sierra"), W("o_horda_5", "Feralas")
tTe, tMy = W("o_horda_6", "testimonio"), W("o_horda_6", "Myranda")
tTi, tPes, tOe = W("o_horda_6", "Tierras"), W("o_horda_6", "Peste"), W("o_horda_6", "Oeste")
tIl, tPi, tVe = W("o_horda_6", "Ilusiones"), W("o_horda_6", "pide"), W("o_horda_6", "veinte")
tPu, tCu = W("relevo_8_0", "prueba"), W("relevo_8_0", "cuatro")
tPr, tTa = W("relevo_8_0", "Profeta"), W("relevo_8_0", "tamano")
tEs, tRe = W("relevo_8_1", "escuchan"), W("relevo_8_1", "respeto")
tCr, tMa = W("relevo_8_1", "craneos"), W("relevo_8_1", "mas")
tOj, tDi = W("o_hordab_0", "ojos"), W("o_hordab_0", "disfraz")
tAm, tDr = W("o_hordab_0", "Amuleto"), W("o_hordab_0", "Draconica")
tDz, tMar, tBr = W("o_hordab_0", "disfraz", 1), W("o_hordab_0", "Marjal"), W("o_hordab_0", "Brasaliza")
tDn, tNe = W("o_hordab_0", "dragon"), W("o_hordab_0", "negro")
tDeja = tMy - 1.15                  # Desolace se despide (rótulos y huellas fuera) antes de cruzar el mar
L = lambda x: round(x - g0, 3)      # claves que toma() NO pasa a local (las de `ojos`: crece, mira, caen, t0giro…)

MR8, ZM8 = "mundo_ruta", dict(elev=1.3, grosor=.8)            # los valores de K7, con nombre propio: K8 no depende de su bloque
ORG = UV(MR8, "eitrigg_thrall")                                # Orgrimmar, sala de Thrall
# patrulla REAL de Rexxar: sus puntos npc de Wowhead en Desolace (zona 405), ordenados de norte a sur por vecino más cercano
# y simplificados a 24; siguen el CAMINO pintado del mapa de zona (comprobado sobre mapas/desolace.jpg). RX[0], RX[22] y
# RX[23] caen en el borde de la losa: el tramo andado es RX[1] → RX[20], donde el orco lo alcanza.
RX = [[.0869, .4396], [.0863, .4445], [.0874, .4509], [.0916, .4573], [.0959, .4615], [.0992, .4691], [.1002, .4794], [.0991, .4884],
      [.0951, .4969], [.0840, .5035], [.0816, .5109], [.0807, .5204], [.0821, .5302], [.0868, .5378], [.0896, .5457], [.0888, .5514],
      [.0847, .5571], [.0818, .5622], [.0741, .5645], [.0686, .5694], [.0691, .5768], [.0699, .5839], [.0700, .5928], [.0713, .5987]]
RXA = RX[1:21]                                                # lo que anda Rexxar (y corre el orco)
MEET = RXA[-1]                                                # donde el orco lo alcanza: «El testimonio de Rexxar»
DESO_L = [.11, .475]                                          # rótulo de Desolace: al este del camino (no tapa al orco)
# vecinas: contornos de la PINTURA original de Kalimdor con el método de atlas/papel/papel.py (semilla dentro de cada una)
SIERRA = [[.0525, .3012], [.0516, .3099], [.0568, .3269], [.0692, .3500], [.0767, .3910], [.0758, .4095], [.0845, .4172], [.0839, .4387],
          [.1015, .4361], [.1070, .4223], [.1105, .4213], [.1151, .4387], [.1263, .4438], [.1350, .4428], [.1396, .4254], [.1488, .4264],
          [.1535, .4438], [.1740, .4413], [.1711, .4233], [.1734, .3746], [.1705, .3664], [.1390, .3613], [.1217, .3402], [.1079, .2976],
          [.0929, .2920], [.0857, .2807], [.0807, .2807], [.0753, .2884], [.0579, .2889]]
FERALAS = [[.0464, .6049], [.0444, .6408], [.0484, .6562], [.0597, .6665], [.0623, .6788], [.0706, .6829], [.0741, .6927], [.0732, .7239],
           [.0790, .7373], [.0724, .7794], [.0758, .7947], [.0882, .7906], [.1018, .7947], [.1171, .7845], [.1627, .7799], [.1630, .7337],
           [.1696, .7014], [.1696, .6778], [.1561, .6757], [.1353, .6608], [.1281, .6034], [.1064, .6065], [.0949, .6029], [.0874, .6352],
           [.0764, .6306], [.0753, .6013], [.0721, .5952]]
L_SI, L_FE = [.108, .372], [.112, .625]                       # rótulos de las vecinas (dentro de su contorno)
# Tierras de la Peste del Oeste: zonas.json["peste_oeste"] NO sirve (su semilla, el pin de Myranda, cae en la orilla del lago
# y el relleno se va a Alterac). Contorno trazado sobre mapas/peste_oeste.jpg (anillo de sierras, el río Thondroril al este,
# el lago Darrowmere con Castel Darrow) y pasado a mundo_ruta con su rect.
PESTE = [[.8460, .1678], [.8595, .1582], [.8798, .1550], [.8933, .1582], [.9028, .1646], [.9055, .1839], [.9055, .2079], [.9082, .2288],
         [.9217, .2416], [.9272, .2577], [.9272, .2801], [.9163, .2929], [.9001, .2962], [.8866, .2994], [.8703, .2994], [.8568, .2929],
         [.8460, .2801], [.8378, .2609], [.8365, .2400], [.8405, .2192], [.8378, .1999], [.8405, .1807]]
(_x0, _y0), (_x1, _y1) = RECTS[MR8]["rect"]
ZONAS_LZ["k8_peste"] = dict(lienzo=[[_x0 + u * (_x1 - _x0), _y0 + v * (_y1 - _y0)] for u, v in PESTE])
CAL = [.8845, .2745]          # caldero de Myranda: Loma del Pesar, orilla oeste del lago Darrowmere (pin .8876, .2766, zona 50.8/77.8)
ORCO_P = [.8725, .2785]       # el orco, 1,2 u al oeste del caldero
DR, ORCO_B = [.266, .739], [.256, .733]   # Brasaliza (Ciénaga de Fango, pin .268, .7449 en el borde de la losa) y el orco enfrente
VUELOS = ["#3f74d8", VERDE, BRONCE, ROJO]                     # azul, verde, bronce, rojo: los mismos colores que K9


def _curva(a, c, b, n=24):
    """arco de Bézier cuadrático a → b con control c (rastros largos sobre el mar)."""
    return [[round((1 - s) ** 2 * a[0] + 2 * (1 - s) * s * c[0] + s * s * b[0], 4),
             round((1 - s) ** 2 * a[1] + 2 * (1 - s) * s * c[1] + s * s * b[1], 4)] for s in [i / (n - 1) for i in range(n)]]


def _orco(t0, t1, uv, anim="Stand", giro=-20, entra=None, aro=ROJO, **kw):
    c = dict(tipo="modelo", gltf=GRUNT, u=uv[0], v=uv[1], alto=1.7, anim=anim, giro=giro, aro=aro, t0=t0, t1=t1, **kw)
    if entra:
        c["entra"] = entra
    return c


def _letrero(t0, t1, uv, texto, sub=None, dy=3.0, px=28):
    c = dict(tipo="letrero", u=uv[0], v=uv[1], dy=dy, texto=texto, t0=t0, t1=t1, px=px)
    if sub:
        c["sub"] = sub
    return c


def _anda(pts, ta, tb):
    """claves de `camina` a paso CONSTANTE (tiempo proporcional a la distancia; mapa 100 × 56,25)."""
    d = [0.0]
    for a, b in zip(pts, pts[1:]):
        d.append(d[-1] + math.hypot((b[0] - a[0]) * 100, (b[1] - a[1]) * 56.25))
    return [[round(ta + (tb - ta) * x / d[-1], 3), *p] for x, p in zip(d, pts)]


capas = [PAPEL(MR8)]
# --- Orgrimmar: Durotar sube; el viento entra del mar; el orco sube y saluda --------------------------------------------
capas += ZONA(MR8, "durotar", [(g0 + .1, tBu - .25)], puntos=[ORG], **ZM8)
_DU = POLZ(MR8, "durotar")
for i in range(3):                       # ráfagas DENTRO de Durotar (fuera de la losa el rastro bajaría de golpe)
    pts = [[round(.300 - f * .027, 4), round(ORG[1] - .009 + i * .009 + .005 * math.sin(f * 7.5 + i * 1.9), 4)]
           for f in [s / 12 for s in range(13)]]
    pts = [p for p in pts if _dentro(_DU, *p)]
    t0r = tVi - .15 + i * .3
    r = dict(tipo="ruta", ruta=pts, t0=t0r, dur=1.0, color="#fff4dc", borde="#d8c7a0", ancho=.09, guion=.8, hueco=.28,
             dy=1.0 + i * .45, punta=False, op=[[t0r + 1.0, 1], [t0r + 1.7, 0]])
    if i == 0:
        r["estrella"] = True             # ★ «Lo que trae el viento»
    capas.append(r)
capas += [polvo(tVi, 1.4, u=ORG[0] + .006, v=ORG[1], radio=.012, n=46, trozos=0, tam=.6, vel=.9, sube=.5, color="#e9d9b0", semilla=11),
          dict(tipo="nova", u=ORG[0], v=ORG[1], radio=3.0, t0=tTh - .05, t1=tTh + .9, cada=1.6, color="#ff7a2a"),
          _letrero(tVi + .55, tBu - .5, ORG, "ORGRIMMAR", "Thrall · Lo que trae el viento", dy=1.6),   # con 3.4 salía del cuadro por arriba
          _orco(tCa - .1, tBu + .3, [ORG[0] + .004, ORG[1] + .006], "EmoteSalute", giro=-70, entra="sube"),
          polvo(tCa - .05, .6, u=ORG[0] + .004, v=ORG[1] + .006, radio=.004, n=22, trozos=6, tam=.6, vel=.7, sube=.6, semilla=12),
          polvo(tBu + .25, .5, u=ORG[0] + .004, v=ORG[1] + .006, radio=.003, n=26, trozos=0, tam=.5, vel=.6, sube=.9, color="#ffb08a", semilla=13),
          # rastro rojo: Orgrimmar → por los Baldíos y Sierra Espolón → donde empieza la patrulla de Rexxar
          dict(tipo="ruta", ruta=[ORG, [.252, .366], [.215, .382], [.17, .397], [.13, .417], [.104, .431], RXA[0]], t0=tBu - .1, dur=1.4,
               color=ROJO, borde="#3a0d08", ancho=.3, guion=.9, hueco=.5, op=[[tCm + .3, 1], [tCm + 1.0, 0]])]
# --- Desolace (solo UBICA): losa con glow, huellas de Rexxar, vecinas con rótulo, el orco lo alcanza ----------------------
capas += ZONA(MR8, "desolace", [(tCm - .3, tMy + .2)], puntos=[RXA[0], MEET, DESO_L], **ZM8)
capas += [_letrero(tDes - .1, tTe - .55, DESO_L, "DESOLACE", "la patrulla de Rexxar", dy=3.0),
          # Rexxar ANDA: pisadas por su patrulla real, a paso constante, de norte a sur
          dict(tipo="huellas", ruta=RXA, t0=tCm, dur=round(tTe - .35 - tCm, 3), paso=.85, tam=.62, lado=.2, color="#24140a",
               fresca=.45, dy=.05, op=[[tTe + .6, 1], [tTe + 1.1, .55], [tDeja, .55], [tDeja + .5, 0]]),
          dict(tipo="region", poligono=SIERRA, color="#8fb8ff", opMax=.16, borde="#d4e6ff",
               op=[[tSi - .25, 0], [tSi + .2, 1], [tTe - .3, 1], [tTe + .2, 0]]),
          dict(tipo="region", poligono=FERALAS, color="#7fe08a", opMax=.16, borde="#cfffcf",
               op=[[tFe - .25, 0], [tFe + .2, 1], [tTe - .3, 1], [tTe + .2, 0]]),
          _letrero(tSi - .05, tTe - .55, L_SI, "SIERRA ESPOLÓN", "al norte", dy=1.6, px=24),
          _letrero(tFe - .05, tTe - .55, L_FE, "FERALAS", "al sur", dy=1.2, px=24),             # norte de Feralas: sigue en cuadro
          # el orco cae donde empieza la patrulla y corre detrás de Rexxar (Run a .6: a 2,9 u/s no patina)
          _orco(tCm - .1, tTe - .1, RXA[0], "Run", entra="cae", camina=_anda(RXA, tCm + .35, tTe - .1), vel=.6),
          polvo(tCm + .3, .6, u=RXA[0][0], v=RXA[0][1], radio=.004, n=26, trozos=8, tam=.7, vel=.9, sube=.5, semilla=14),
          _orco(tTe - .1, tDeja + .3, MEET, "EmoteSalute", giro=-75),
          dict(tipo="sello", u=MEET[0], v=MEET[1], radio=.9, color="#ffd27a", t0=tTe - .05, dur=.6, gira=8, haz=3,
               op=[[tTe + 1.1, 1], [tTe + 1.7, 0]]),
          _letrero(tTe + .15, tMy - .5, MEET, "EL TESTIMONIO DE REXXAR", "para Myranda la Fada", dy=2.4, px=24),
          # rastro rojo al otro lado del mar: Desolace → borde oeste de la Peste (el orco cae dentro, sobre la losa)
          dict(tipo="ruta", ruta=_curva(MEET, [.45, .16], [.832, .266]), t0=tMy - .4, dur=2.0, color=ROJO, borde="#3a0d08", ancho=.42,
               guion=1.2, hueco=.6, op=[[tOe + .4, 1], [tOe + 1.2, 0]])]
# --- Tierras de la Peste del Oeste: sube con glow verde, anochece, el caldero de Myranda y los ojos ----------------------
_zp = ZONA(MR8, "k8_peste", [(tTi - .25, tMar + .5)], puntos=[CAL, ORCO_P], **ZM8)
_zp[0]["brillo"] = "#9bd46a"
capas += _zp
capas += [_letrero(tPes + .1, tIl, [.8794, .2302], "TIERRAS DE LA PESTE DEL OESTE", "Myranda la Fada", dy=1.8),
          _orco(tOe + .5, tVe + 1.75, ORCO_P, entra="cae"),
          polvo(tOe + .95, .6, u=ORCO_P[0], v=ORCO_P[1], radio=.004, n=26, trozos=8, tam=.7, vel=.9, sube=.5, semilla=15),
          _orco(tVe + 1.75, tVe + 3.6, ORCO_P, "EmoteCheer"),                      # 20/20: misión cumplida
          _orco(tVe + 3.6, tDi + .15, ORCO_P),
          # la superficie del brebaje dentro del caldero (radio .5: boca a ~.5 u del suelo)
          dict(tipo="pozo", u=CAL[0], v=CAL[1], radio=.4, color="#5a2a8a", color2="#9bff6a", t0=tIl - .3, dur=.8, dy=.5, intensidad=25,
               op=[[tMar - .3, 1], [tMar + .3, 0]]),
          # ★ «veinte ojos de dragauro negro»: el contador de la misión hecho objeto (ojos como el ícono del objeto)
          dict(tipo="ojos", forma="globo", u=CAL[0], v=CAL[1], n=20, radio=1.9, alto=1.5, tam=.42, color="#c8641e", semilla=8,
               t0=tVe, cada=round((E("o_horda_6") - .2 - tVe) / 20, 3),
               contador="Ojo de dragauro negro", contadorT0=L(tPi), contadorT1=L(tPu - .45), contadorPx=32,
               caldero=.5, t0caldero=L(tOe + .1), burbujas="#a8ff7a",
               mira=L(tEs), reverencia=[L(tRe)], parpadeo=[L(tMa), L(tMa + .38)], caen=L(tOj),
               op=[[tMar - .3, 1], [tMar + .3, 0]], estrella=True),
          _letrero(tPu - .1, tPr - .1, CAL, "LA PRUEBA DE LOS CRÁNEOS", "cuatro dragones", dy=4.6, px=26),   # por encima del corro de dragones
          # ★ «cuatro dragones»: cuatro ojos de dragón de los cuatro vuelos, en un corro más alto; «de tu tamaño» → se hinchan
          dict(tipo="ojos", forma="dragon", u=CAL[0], v=CAL[1], n=4, radio=1.05, alto=2.55, tam=.6, colores=VUELOS, semilla=31,
               t0=tCu - .1, cada=.12, t0giro=L(tCu),
               crece=[[L(tTa - .1), 1], [L(tTa + .3), 1.8], [L(tEs - .7), 1.8], [L(tEs - .2), 1.2]],
               mira=L(tEs), reverencia=[L(tRe)], op=[[tCr - .12, 1], [tCr + .02, 0]], estrella=True),
          dict(tipo="nova", u=CAL[0], v=CAL[1], radio=2.4, t0=tTa - .05, t1=tTa + .9, cada=1.6, color="#ffc65a"),   # «tamaño»
          # ★ «Sus cráneos, todavía más»: en el MISMO sitio, cada ojo de dragón se vuelve su cráneo (ícono real del objeto)
          dict(tipo="ojos", forma="icono", imagen=f"{R}/pegatinas/o_craneo_aruspice.png", u=CAL[0], v=CAL[1], n=4, radio=1.05,
               alto=2.55, tam=.6, semilla=31, t0=tCr - .1, cada=0, t0giro=L(tCu), crece=1.2, mira=L(tEs), reverencia=[L(tMa)],
               op=[[tMa + 1.3, 1], [tMa + 1.8, 0]], estrella=True),
          polvo(tMa + 1.9, .9, u=CAL[0], v=CAL[1], radio=.004, n=30, trozos=0, tam=.45, vel=.5, sube=1.3, color="#9bff6a", semilla=16),
          dict(tipo="nova", u=CAL[0], v=CAL[1], radio=2.6, t0=tOj + .75, t1=tOj + 1.8, cada=1.6, color=MORADO),        # los ojos al caldero
          # disfraz: polvo morado, el sello del Amuleto bajo el orco (aro morado, el modelo sin tinte: U10), ruge y se va corriendo
          polvo(tDi, 1.0, u=ORCO_P[0], v=ORCO_P[1], radio=.01, n=70, trozos=0, tam=.9, vel=1.2, sube=1.6, color="#b58cff", semilla=17),
          _orco(tDi + .15, tDr, ORCO_P, aro=MORADO),
          _orco(tDr, tDz, ORCO_P, "EmoteRoar", aro=MORADO),
          _orco(tDz, tDz + .75, ORCO_P, "Run", aro=MORADO, camina=[[tDz, *ORCO_P], [tDz + .75, .855, .284]], vel=.5),
          dict(tipo="sello", u=ORCO_P[0], v=ORCO_P[1], radio=1.0, color=MORADO, t0=tAm - .1, dur=.7, gira=10, haz=3.5,
               op=[[tDz - .1, 1], [tDz + .4, 0]])]
# --- Marjal Revolcafango: rastro morado, sube la losa, el orco disfrazado cae y Brasaliza aterriza ----------------------
capas += [dict(tipo="ruta", ruta=_curva([.832, .27], [.56, .62], [.283, .715]), t0=tDz + .35, dur=1.6, color=MORADO, borde="#1e0b3a",
               ancho=.42, guion=1.2, hueco=.6, op=[[tBr, 1], [tBr + .6, 0]])]
capas += ZONA(MR8, "marjal", [(tMar - .2, None)], puntos=[DR, ORCO_B], **ZM8)
_tLa = tBr - 1.0                         # aterriza mientras la cámara llega: el Land (3 s) entero hasta «dragón»
capas += [_letrero(tMar + .5, tBr + .7, [.2506, .6801], "MARJAL REVOLCAFANGO", "Brasaliza", dy=1.8),
          _orco(tMar + 1.6, tNe, ORCO_B, aro=MORADO, entra="cae"),
          polvo(tMar + 2.05, .6, u=ORCO_B[0], v=ORCO_B[1], radio=.004, n=26, trozos=8, tam=.7, vel=.9, sube=.5, semilla=18),
          _orco(tNe, g1 + 1, ORCO_B, "EmoteSalute", aro=MORADO),
          dict(tipo="modelo", gltf=DRAGON, u=DR[0], v=DR[1], alto=4.2, anim="Land", giro=-150, t0=_tLa, t1=tDn, entra="cae",
               vel=round(3.0 / (tDn - _tLa), 2), ancla="brasaliza"),
          dict(tipo="modelo", gltf=DRAGON, u=DR[0], v=DR[1], alto=4.2, anim="EmoteRoar", giro=-150, t0=tDn, t1=g1 + 1),
          polvo(_tLa + .45, 1.0, u=DR[0], v=DR[1], radio=.02, n=70, trozos=18, tam=1.2, vel=2.0, sube=.8, semilla=19)]
_MB = [(DR[0] + ORCO_B[0]) / 2, (DR[1] + ORCO_B[1]) / 2]
# cámara: 20-45° de la vertical (incl 45-70); de cerca en cada parada; para cruzar el mundo SIGUE la punta del rastro
# (ninguna vista general fija: el reparto por el mapa es de K9). Sin mapa de alturas el objetivo va a y=0: en el caldero
# `sobre` lo sube a la altura del corro (la losa está a 2,2) para que ojos, contador y rótulos no se salgan por arriba.
cam = [dict(t=g0, u=ORG[0] + .006, v=ORG[1] + .018, dist=24, incl=54, giro=-12),
       dict(t=tTh, u=ORG[0] + .002, v=ORG[1] + .006, dist=19, incl=50, giro=-3),          # Orgrimmar: viento, latido, rótulo
       dict(t=tCa + .5, u=ORG[0], v=ORG[1] + .004, dist=16, incl=48, giro=6),           # el orco sube y saluda
       dict(t=tRx, u=.19, v=.425, dist=36, incl=62, giro=-4),                               # el rastro cruza los Baldíos
       dict(t=tDes, u=.126, v=.49, dist=28, incl=50, giro=-8),                            # Desolace en losa: huellas de Rexxar
       dict(t=tFe + .2, u=.128, v=.52, dist=34, incl=52, giro=-5),                         # Sierra Espolón (N) y Feralas (S) en cuadro
       dict(t=tTe + .4, u=MEET[0] + .045, v=MEET[1] + .008, dist=23, incl=47, giro=8),    # el orco alcanza a Rexxar
       dict(t=tDeja + .7, u=.2, v=.5, dist=46, incl=58, giro=4),
       dict(t=tMy + .6, u=.46, v=.31, dist=66, incl=64, giro=-4),                         # sigue la punta del rastro sobre el mar
       dict(t=tOe, u=CAL[0] - .004, v=CAL[1] - .01, dist=30, incl=56, giro=-8),            # sube la Peste
       dict(t=tIl, u=CAL[0] - .005, v=CAL[1], dist=20, incl=50, giro=4, sobre=.8),                    # caldero y orco
       dict(t=tVe + 1.0, u=CAL[0] - .003, v=CAL[1] + .002, dist=15, incl=47, giro=12, sobre=1.7),     # los 20 ojos y su contador
       dict(t=tCu, u=CAL[0] - .002, v=CAL[1] + .002, dist=17, incl=49, giro=7, sobre=2.0),            # los cuatro ojos de dragón
       dict(t=tTa + .3, u=CAL[0] - .001, v=CAL[1] + .002, dist=19, incl=50, giro=2, sobre=2.3),       # se hinchan: un paso atrás
       dict(t=tEs - .2, u=CAL[0] - .001, v=CAL[1] + .003, dist=16, incl=48, giro=-3, sobre=2.1),      # miran a cámara
       dict(t=tRe + .5, u=CAL[0], v=CAL[1] + .004, dist=14, incl=46, giro=-6, sobre=1.9),              # reverencia
       dict(t=tMa + .4, u=CAL[0], v=CAL[1] + .004, dist=13, incl=45, giro=-10, sobre=2.1),            # cráneos; parpadean
       dict(t=tOj, u=CAL[0] - .003, v=CAL[1] + .003, dist=16, incl=48, giro=-14, sobre=1.2),          # caen al caldero
       dict(t=tAm, u=ORCO_P[0] + .004, v=ORCO_P[1] + .002, dist=12, incl=46, giro=8, sobre=.9),      # el orco disfrazado
       dict(t=tDz, u=ORCO_P[0], v=ORCO_P[1], dist=16, incl=50, giro=2, sobre=.9),
       dict(t=tMar + .2, u=.48, v=.58, dist=62, incl=62, giro=6),                            # sigue la punta del rastro morado
       dict(t=tBr - .1, u=_MB[0], v=_MB[1] - .006, dist=26, incl=54, giro=8),                # Brasaliza aterriza
       dict(t=tDn + .3, u=_MB[0], v=_MB[1] - .004, dist=20, incl=48, giro=16),
       dict(t=g1, u=_MB[0] + .002, v=_MB[1] - .006, dist=24, incl=50, giro=12)]
toma("K8_horda_mundo", g0, g1, capas, cam, sol=[-40, 80, 30], desenfoque=7, focoRango=.22,
     noche=[[tTi, 0], [tIl, .28], [tMar - .2, .28], [tMar + .8, 0]],
     estrella=["«Lo que trae el viento» → tres ráfagas de viento entran del mar y barren Orgrimmar → principio 1 (el sustantivo concreto se vuelve objeto)",
               "«veinte ojos de dragauro negro» → el contador de la misión hecho objeto: 20 ojos, como el ícono del objeto, brotan en corro alrededor del caldero con su línea de misión k/20 hasta 20/20 → principio 4 (la interfaz del juego como prueba)",
               "«cuatro dragones… de tu tamaño» → cuatro ojos de dragón (azul, verde, bronce y rojo) se abren sobre el corro y en «tamaño» se hinchan con un golpe de luz → principio 1 (el sustantivo concreto se vuelve objeto)",
               "«Sus cráneos, todavía más» → en su mismo sitio cada ojo de dragón se vuelve su cráneo (el ícono real del objeto) y vuelve a inclinarse → principio 5 (lo nuevo nace de lo viejo, en su sitio)"],
     anclas=dict(orgrimmar=[*ORG, 4.0], desolace=[*DESO_L, 4.5], rexxar=[*MEET, 2.5], caldero=[*CAL, 3.0],
                 brasaliza=[*DR, 5.0]))

# ======================================================================= K9 · la prueba de los cráneos (dirigida frase por frase)
# REGLA DE ORO (R51, 2-dic): papel del mundo PLANO con sus letras; solo sube (losa con glow DEL COLOR DE SU VUELO) la zona de
# la que habla la voz; ninguna forma de otra toma (ni corte, ni las flechas + banderas de K8). Dirección por frase:
#  «convencer a un dragón negro de que la Horda es digna» → Brasaliza (la misma de K8) y un grunt que sale bajo ella y ruge
#  «cazar a un campeón de cada uno de los otros vuelos» → 4 picas de trofeo junto a ella; en «vuelos» se encienden sus
#      cintas azul, verde, bronce y rojo (esperan los cráneos)
#  «cuatro misiones» → el mundo entero con 4 «!» dorados de misión de WoW sobre los 4 campeones
#  cada campeón: su zona sube con glow de su color y sale el dragón TEÑIDO a su vuelo (capa nueva «vuelo») con un detalle
#      suyo: runas arcanas bajo Arúspice (Mazthoril) · Somnus DORMIDO en la niebla verde del Pantano · reloj de arena de
#      bronce sobre Chronalis en «hijo de Nozdormu», que da la vuelta en «Tiempo» · Axtroz escupe fuego en «Rojo»
#  «en el orden que quieras» → caen en orden BARAJADO (rojo, azul, verde, bronce) y cada CRÁNEO cruza el mundo en arco
#      hasta su pica en Brasaliza; al clavarse se le encienden los ojos del color del vuelo
#  «todas piden grupo» → salen 4 orcos más junto al primero (grupo de 5) y vitorean
#  «El ascenso» → el Amuleto Pirodraco APAGADO sube del grupo y cruza el mar hasta la Cumbre de Roca Negra
#  «el mismo Drakkisath, al fondo de la Cumbre» → SIN modelo de dragón (Drakkisath es un DRAGONANTE con armadura,
#      Wowhead npc 10363 «Dragonkin (Boss)», displayId 10115; su modelo no está en wx/): al fondo de la Cumbre se clava SU
#      estandarte (el paño de llamas con cimera de cráneo de dragón que lleva a la espalda en el juego, pegatinas/drakkisath.png)
#      y en su nombre arde (ojos del cráneo, paño, chispas); su CARA va en la tarjeta 2D (efectos.py) · «con su sangre» el
#      estandarte se vence y cae, la sangre sube al amuleto y en «se enciende» la gema arde con una nova de fuego
#  «Quince misiones, de las Tierras Inhóspitas a Desolace, a la Peste, al Marjal, y a cuatro rincones» → anochece y la ruta
#      de la Horda se dibuja CON la voz y se enciende farol por farol, tramo a tramo; «La Horda viaja más» → al lado, tenue,
#      la ruta azul de la Alianza (Vigilia de Morgan → Ventormenta → Cuna → Cumbre), mucho más corta
# Campeones: tooltips de Wowhead Forever (% de la zona → lienzo con ZR de ../_puntos.py), nada de memoria.
g0, g1 = F("o_hordab_1") - .2, E("o_hordab_6") + .4
DM = 56.25                                            # fondo del papel del mundo (4096×2304 → 100 × 56,25)


def ZB(zona, tramos, color, puntos=()):
    """losa del mundo (ZM) con glow del color pedido."""
    out = ZONA(MR, zona, tramos, puntos=puntos, **ZM)
    out[0]["brillo"] = color
    return out


def CAJA(pol):
    us, vs = zip(*pol)
    return [min(us), min(vs), max(us), max(vs)]


PINS.update({
    "aruspice": [20307, 10709, "Arúspice, Cuna del Invierno 53.1, 55.4 (Wowhead npc 10664: 52,4-54,8 · 53,4-56,6; Mazthoril)"],
    "somnus_tt": [41212, 24462, "Somnus, Pantano de las Penas 77.3, 60.6 (Wowhead npc 12900, centro de su patrulla)"],
    "axtroz_tt": [41005, 17684, "Axtroz, Humedales 82.0, 48.6 (Wowhead npc 12899: 80-83,4 · 47-50,6; Grim Batol)"],
})
B, CUMBRE = M["brasaliza"], M["cumbre_roca_negra"]
ORDEN = ("azul", "verde", "bronce", "rojo")
CAMP = {"azul": UV(MR, "aruspice"), "verde": UV(MR, "somnus_tt"), "bronce": M["chronalis"], "rojo": UV(MR, "axtroz_tt")}
COLV = {"azul": AZUL, "verde": VERDE, "bronce": BRONCE, "rojo": ROJO}
ZONAV = {"azul": "cuna_invierno", "verde": "pantano_penas", "bronce": "tanaris", "rojo": "humedales"}
HORDA = "#ff6a3a"
# el grupo y el estante de picas, dentro de la losa del Marjal (al oeste de Brasaliza, que vuela encima)
GRUPO = [[.252, .737], [.245, .733], [.259, .733], [.248, .726], [.256, .726]]
PICAS = {"azul": [.247, .716], "verde": [.253, .715], "bronce": [.259, .715], "rojo": [.265, .717]}
CENTRO, AMU = [.253, .731], [CUMBRE[0] + .004, CUMBRE[1] + .012]
# «al fondo de la Cumbre»: el estandarte, detrás del amuleto visto desde el sur. La Cumbre está en el borde SUR de la losa de la
# Garganta (≈ 5,4 × 3,2 unidades): de aquí al noroeste quedan ≈ 2,8 unidades de losa, lo justo para que caiga ENTERO encima
STD = [CUMBRE[0] + .003, CUMBRE[1] - .006]

tMej, tCad, tDrn = W("o_hordab_1", "mejor"), W("o_hordab_1", "cadena"), W("o_hordab_1", "dragon")
tHo, tDig, tCaz, tVue = W("o_hordab_1", "Horda"), W("o_hordab_1", "digna"), W("o_hordab_1", "cazar"), W("o_hordab_1", "vuelos")
tCra, tCua = W("o_hordab_2", "craneos"), W("o_hordab_2", "cuatro")
tAz, tAzul, tMaz = W("o_hordab_2", "Aruspice"), W("o_hordab_2", "Azul"), W("o_hordab_2", "Mazthoril")
tVe, tPan = W("o_hordab_2", "Somnus"), W("o_hordab_2", "Pantano")
tBz, tHij, tTie = W("o_hordab_3", "Chronalis"), W("o_hordab_3", "hijo"), W("o_hordab_3", "Tiempo")
tRo, tRojo, tGri = W("o_hordab_3", "Axtroz"), W("o_hordab_3", "Rojo"), W("o_hordab_3", "Grim")
tCu4, tOrd, tGru = W("o_hordab_4", "cuatro"), W("o_hordab_4", "orden"), W("o_hordab_4", "grupo")
tAsc, tSan, tCam2 = W("o_hordab_5", "ascenso"), W("o_hordab_5", "sangre"), W("o_hordab_5", "campeon", 1)
tFon, tCon, tSu = W("o_hordab_5", "fondo"), W("o_hordab_5", "con", 1), W("o_hordab_5", "sangre", 1)
tApa, tEnc = W("o_hordab_5", "apagado"), W("o_hordab_5", "enciende")
tDk = W("o_hordab_5", "Drakkisath")
tQu, tInh, tDe2 = W("o_hordab_6", "Quince"), W("o_hordab_6", "Inhospitas"), W("o_hordab_6", "Desolace")
tPe2, tMar, tRin, tHo2 = W("o_hordab_6", "Peste"), W("o_hordab_6", "Marjal"), W("o_hordab_6", "rincones"), W("o_hordab_6", "Horda")
T_CAMP = {"azul": tAz, "verde": tVe, "bronce": tBz, "rojo": tRo}
BAJA = {"azul": tVe - .5, "verde": tBz - .5, "bronce": tRo - .5, "rojo": E("o_hordab_3")}
MUERE = {"rojo": tCu4, "azul": tOrd - .25, "verde": tOrd + .25, "bronce": tOrd + .75}    # «en el orden que quieras»
# (revisión: el rojo cae en «Las CUATRO» y no 0,4 s después: el hueco tras el aliento era de 4,1 s)
POSE = {"azul": ("SpellCastOmni", -60), "verde": ("Sleep (ID 100", -40), "bronce": ("ReadyUnarmed", -70), "rojo": ("EmoteRoar", 235)}

# --- papel + losas: el Marjal (Brasaliza) arriba todo el rato con su glow dorado (baja a .35 mientras el foco está lejos);
#     cada zona de campeón con glow de SU vuelo; la Cumbre en rojo fuego; el resumen en rojo Horda. Nunca más de 3 arriba.
capas = [PAPEL(MR)]
mj = ZONA(MR, "marjal", [(g0 - 1, None)], puntos=[B, *GRUPO, *PICAS.values()], **ZM)
# brilloK en segundos GLOBALES: toma() ya lo pasa a tiempo local (antes se restaba dos veces y el glow nunca bajaba)
mj[0]["brilloK"] = [[g0, 1], [tCua - .3, 1], [tCua + .6, .35], [tOrd + .6, .35], [tOrd + 1.6, 1], [tSan, 1], [tSan + .8, .35],
                    [tMar - .3, .35], [tMar + .4, 1]]
capas += mj
for k in ORDEN:
    capas += ZB(ZONAV[k], [(T_CAMP[k] - .4, BAJA[k])], COLV[k], [CAMP[k]])
capas += ZB("garganta", [(tSan + 1.4, tQu - .2)], "#ff5a2a", [CUMBRE, STD])
capas += ZB("estepas", [(tSan + 1.6, tQu - .2)], "#ff5a2a")
capas += ZB("inhospitas", [(tInh - .3, tDe2 + .2)], HORDA, [M["kargath"]])
capas += ZB("desolace", [(tDe2 - .3, None)], HORDA, [M["rexxar"]])
capas += ZB("k8_peste", [(tPe2 - .3, None)], HORDA, [M["myranda"]])   # 3-dic: el contorno trazado de K8 («peste_oeste» de zonas.json rellena Alterac)

# --- Brasaliza (continuidad con K8) y la Horda que la convence
capas.append(dict(tipo="modelo", gltf=DRAGON, u=B[0], v=B[1], dy=2.5, alto=6, anim="Fly", giro=200, vuela=[.5, 1.4], ancla="brasaliza"))
h = GRUPO[0]
capas += [dict(tipo="modelo", gltf=GRUNT, u=h[0], v=h[1], alto=1.6, anim="EmoteRoar", giro=-35, t0=tHo, t1=tHo + 2.95, entra="sube"),
          dict(tipo="modelo", gltf=GRUNT, u=h[0], v=h[1], alto=1.6, anim="Stand", giro=-35, t0=tHo + 2.95, t1=tGru - .05),
          dict(tipo="modelo", gltf=GRUNT, u=h[0], v=h[1], alto=1.6, anim="EmoteCheer", giro=-35, t0=tGru - .05),
          polvo(tHo, .5, u=h[0], v=h[1], radio=.005, n=16, trozos=0, tam=.6, vel=.5, sube=.4, semilla=51)]
# «la mejor parte de la CADENA» → el «!» dorado de misión se enciende sobre Brasaliza, que da las 4 Pruebas de los cráneos
# (revisión: los primeros 5,3 s no entraba nada; encima de las alas, que con vuela suben hasta ≈ 9; se va cuando la
#  cámara baja al grunt)
capas.append(dict(tipo="objeto", forma="exclamacion", u=B[0], v=B[1], dy=10.4, alto=2.2, t0=tCad - .1, t1=tHo - .1,
                  entra="crece", gira=24, flota=[.2, 2.4], halo=1.6, color="#ffd23a", estrella=True))
for i, h in enumerate(GRUPO[1:]):                 # «pero todas piden grupo»: el grupo de 5
    capas += [dict(tipo="modelo", gltf=GRUNT, u=h[0], v=h[1], alto=1.6, anim="EmoteCheer", giro=-55 + i * 14, t0=tGru - .25 + i * .12,
                   entra="sube"),
              polvo(tGru - .25 + i * .12, .5, u=h[0], v=h[1], radio=.005, n=14, trozos=0, tam=.6, vel=.5, sube=.4, semilla=52 + i)]

# --- «cazar a un campeón de cada uno de los otros vuelos»: el estante de 4 picas; las cintas se encienden en «vuelos»
for i, k in enumerate(ORDEN):
    p, tA = PICAS[k], MUERE[k] + 2.2
    capas += [dict(tipo="objeto", forma="pica", u=p[0], v=p[1], alto=1.7, t0=tCaz + i * .15, entra="sube", giro=-20, color=COLV[k],
                   intensidad=[[tVue - .3 + i * .25, 0], [tVue + i * .25, 1.2], [tCra + .4, .25], [tA - .05, .25], [tA + .3, 1.4]]),
              polvo(tCaz + i * .15, .5, u=p[0], v=p[1], radio=.004, n=12, trozos=0, tam=.5, vel=.4, sube=.4, semilla=40 + i),
              # en «vuelos», con su cinta, asoma en la pica el cráneo FANTASMA que falta; se va cuando llega el de verdad
              # (revisión: de 1216,5 a 1220,8 no entraba nada)
              dict(tipo="objeto", forma="craneo", u=p[0], v=p[1], dy=1.45, alto=.62, giro=-70, color=COLV[k],
                   t0=tVue - .05 + i * .25, t1=tA + .1, entra="escala", intensidad=.35,
                   op=[[tVue - .05 + i * .25, 0], [tVue + .3 + i * .25, .35], [tA - .25, .35], [tA, 0]], estrella=True)]

# --- «cuatro misiones»: los «!» dorados de misión sobre los 4 campeones (se van cuando sale cada uno)
for i, k in enumerate(ORDEN):
    p = CAMP[k]
    capas.append(dict(tipo="objeto", forma="exclamacion", u=p[0], v=p[1], dy=1.2, alto=2.6, t0=tCua + i * .18, t1=T_CAMP[k],
                      entra="crece", gira=24, flota=[.25, 2.4], fase=i * 1.6, halo=1.6, color="#ffd23a"))

# --- los 4 campeones: dragón teñido a su vuelo, su detalle propio, y caen en el orden barajado (flash + polvo al irse)
for k in ORDEN:
    p, col, td = CAMP[k], COLV[k], MUERE[k]
    anim, gi = POSE[k]
    TONO = {"matiz": -.025, "sat": 1.4} if k == "rojo" else {}   # 3-dic: con el rojo del kit (-.06) Axtroz salía FUCSIA; probado a mano
    capas += [dict(tipo="vuelo", vuelo=k, gltf=DRAGON, u=p[0], v=p[1], alto=3.2, anim=anim, giro=gi, t0=T_CAMP[k], t1=td, entra="escala", **TONO),
              dict(tipo="vuelo", vuelo=k, gltf=DRAGON, u=p[0], v=p[1], alto=3.2, anim="Death", vel=1.5, giro=gi, t0=td, t1=td + 2.9, **TONO),
              dict(tipo="nova", u=p[0], v=p[1], radio=2.4, t0=td, t1=td + .9, cada=3, color=col, dy=.4, intensidad=30),
              polvo(td + 2.8, .5, u=p[0], v=p[1], radio=.01, n=26, trozos=0, tam=1.1, vel=.6, sube=.5, semilla=70 + ORDEN.index(k))]
# Arúspice: runas arcanas (el Vuelo Azul = magia) en «Azul», en Mazthoril
capas.append(dict(tipo="sello", u=CAMP["azul"][0], v=CAMP["azul"][1], radio=2.3, color="#5aa8ff", t0=tAzul - .1, dur=.9, gira=10, haz=3.2,
                  op=[[tAzul, 1], [tVe - .6, 1], [tVe - .1, 0]]))
# Somnus: dormido (Sleep) bajo la niebla verde del Sueño que se arrastra por el Pantano
PP = POLZ(MR, "pantano_penas")
capas.append(polvo(tVe - .1, 3.6, area=CAJA(PP), areaPol=PP, u=sum(a for a, _ in PP) / len(PP), v=sum(b for _, b in PP) / len(PP),
                   n=44, trozos=0, tam=2.2, vel=.2, sube=.3, vida=2.8, color="#7dffa6", op=.4, semilla=21))   # u,v: sin ellos sale NaN
# Chronalis: «el hijo de Nozdormu» → reloj de arena de bronce encima; en «Tiempo» da la vuelta
capas.append(dict(tipo="objeto", forma="reloj", u=CAMP["bronce"][0], v=CAMP["bronce"][1], dy=4.0, alto=1.7, t0=tHij - .15, t1=tRo - .3,
                  entra="crece", gira=8, flota=[.15, 1.8], ciclo=7, t=tTie, color="#ffcf6a", colorHalo="#ffb04a",
                  intensidad=[[tHij - .15, .35], [tTie - .1, .9], [tTie + .35, 1.6], [tRo - .3, .7]],   # ★ lento (revisión:
                  halo=1.5, luz=25, estrella=True))                           # se enciende hasta «Tiempo» y destella al voltearse)
# Axtroz: aliento de fuego en «Rojo» (frente del modelo girado 235°: cos −0,574 · −sen +0,819 → suroeste, hacia la cámara)
BOCA = [round(CAMP["rojo"][0] - .574 * 1.2 / 100, 4), round(CAMP["rojo"][1] + .819 * 1.2 / DM, 4)]
capas.append(dict(tipo="aliento", de=BOCA, a=[round(BOCA[0] - .574 * 4.5 / 100, 4), round(BOCA[1] + .819 * 4.5 / DM, 4)],
                  t0=tRojo - .1, dur=1.6, barrido=14, ancho=24, dy=1.9, color="#ff5a1a", intensidad=40))

# --- los cráneos: de cada campeón caído, en arco, a su pica (llegan en el orden barajado); ojos del color del vuelo
for k in ("rojo", "azul", "verde", "bronce"):
    p, q, td = CAMP[k], PICAS[k], MUERE[k]
    L = ((q[0] - p[0]) ** 2 * 1e4 + ((q[1] - p[1]) * DM) ** 2) ** .5
    capas.append(dict(tipo="objeto", forma="craneo", u=p[0], v=p[1], alto=.62, giro=-70, color=COLV[k], t0=td + .55, entra="escala",
                      camina=[[td + .6, p[0], p[1]], [td + 2.2, q[0], q[1]]], arco=round(min(14, max(3, L * .18)), 1),
                      dy=[[td + .6, .5], [td + 2.2, 1.45]], viaje=2.6, halo=2.2, estela=5,
                      intensidad=[[td + .5, .5], [td + 2.2, .5], [td + 2.45, 1.6]], estrella=True))

# --- «El ascenso»: el Amuleto Pirodraco APAGADO sube del grupo, cruza el mar a la Cumbre; Drakkisath; sangre; se enciende
tVa, tLl = tSan - .1, tCam2 - .5
capas.append(dict(tipo="objeto", forma="amuleto", u=CENTRO[0], v=CENTRO[1], alto=1.25, t0=tAsc - .45, entra="crece",
                  camina=[[tVa, *CENTRO], [tLl, *AMU]], arco=16, dy=[[tAsc - .45, 1.7], [tVa, 4.0], [tLl, 5.6]],
                  gira=14, flota=[.15, 2.0], viaje=1.4, halo=2.0, estela=6, luz=40, color="#ff5a1a", colorHalo="#ffd27a",
                  intensidad=[[tSu - .3, 0], [tApa, .3], [tEnc - .05, .3], [tEnc + .3, 1.7], [tEnc + 1.1, 1.1]], estrella=True))
# Drakkisath (crítico, R32: NO es un dragón; el modelo DRAGON era el de Onyxia y Brasaliza): su ESTANDARTE de general sube
# en «campeón», arde en «Drakkisath» y en «Con su sangre» se vence hacia atrás y cae con el paño boca arriba. Mira a +X:
# giro −45 = de cara al sureste (a la cámara, que aquí va con giro 18-20), así cae al NOROESTE, lejos del amuleto y sin salirse
# de la losa (alto 2,6: tendido mide ≈ 2,6 y le sobran ≈ 0,1-0,2 de losa por cada lado; medido con el polígono de la Garganta)
capas += [dict(tipo="objeto", forma="estandarte", u=STD[0], v=STD[1], alto=2.6, giro=-45, t0=tCam2 - .05, t1=tQu - .2, entra="sube",
               t=tCon, color="#ff4a1a", luz=30, estrella=True,
               intensidad=[[tCam2, .25], [tDk - .1, .25], [tDk + .3, 1.6], [tDk + 1.3, 1.0], [tCon - .1, 1.0], [tCon + .4, 0]]),
          polvo(tCam2 - .05, .6, u=STD[0], v=STD[1], radio=.006, n=20, trozos=0, tam=.8, vel=.6, sube=.6, semilla=63),
          polvo(tDk, 2.2, u=STD[0], v=STD[1], radio=.004, n=40, trozos=0, tam=.3, vel=.3, sube=3.5, vida=1.2,
                color="#ffa040", op=.9, dy=1.4, semilla=64),                       # «Drakkisath»: chispas del paño que arde
          polvo(tCon + .8, .6, u=STD[0] - .009, v=STD[1] - .016, radio=.012, n=30, trozos=0, tam=1.1, vel=.6, sube=.5, semilla=62),  # cae
          # «Con su sangre»: cae como los otros cuatro campeones (nova de su color) y su sangre sube al amuleto, gotas y un hilo rojo
          dict(tipo="nova", u=STD[0], v=STD[1], radio=2.4, t0=tCon, t1=tCon + .9, cada=3, color="#ff4a1a", dy=.4, intensidad=30),
          polvo(tSu - .4, 1.8, u=STD[0], v=STD[1], radio=.006, n=60, trozos=0, tam=.45, vel=.25, sube=4.6, vida=1.5,
                color="#a8101c", op=.9, dy=.8, semilla=61),
          dict(tipo="mirada", de=STD, a=AMU, dyDe=.5, dyA=6.2, t0=tSu - .2, dur=1.0, t1=tEnc + .1, color="#d0141e", ancho=.09),
          dict(tipo="nova", u=AMU[0], v=AMU[1], radio=4.0, t0=tEnc, t1=tEnc + .9, cada=3, color="#ff5a1a", dy=5.6, intensidad=60)]


# --- «Quince misiones…»: anochece y la ruta de la Horda se dibuja con la voz, farol por farol
def tramo(ruta, t0, dur, color=HORDA, borde="#3a0d08", faroles=True, **kw):
    out = [dict(tipo="ruta", ruta=ruta, t0=t0, dur=dur, color=color, borde=borde, ancho=.34, guion=1.0, hueco=.6, dy=.2, **kw)]
    if faroles:
        out.append(dict(tipo="luces", ruta=ruta, paso=3.2, tam=.9, t0=t0, dur=dur))
    return out


capas += tramo([M["kargath"], M["eitrigg_thrall"], M["rexxar"]], tInh - .2, tDe2 - tInh + .2)    # Inhóspitas → Orgrimmar → Desolace
capas += tramo([M["rexxar"], M["myranda"]], tDe2, tPe2 - tDe2)                                    # → la Peste del Oeste
capas += tramo([M["myranda"], B], tPe2, tMar - tPe2)                                              # → el Marjal
for i, k in enumerate(ORDEN):                                                                     # → los cuatro rincones
    capas += tramo([B, CAMP[k]], tRin - .3 + i * .12, 1.3, color=COLV[k], borde="#14100a")
capas += tramo([M["vigilia_morgan"], M["bolvar"], M["haleh"], CUMBRE], tHo2 - .2, 1.4, color="#6f9cff", borde="#0d1a3a",
               faroles=False, op=.6, punta=False)                                                 # la Alianza, para comparar

cam = [dict(t=g0, u=B[0] + .02, v=B[1] - .03, dist=40, incl=56, giro=14),                         # = último cuadro de K8
       dict(t=tMej, u=B[0] + .012, v=B[1] - .026, dist=37, incl=55, giro=9, sobre=1.0),        # (revisión: sube la mira para
       dict(t=tDrn, u=B[0] + .006, v=B[1] - .02, dist=33, incl=53, giro=2, sobre=3.0),          #  que quepa el «!» sobre ella)
       dict(t=tDig, u=.256, v=.731, dist=21, incl=50, giro=-18),                                  # el grunt bajo la dragona
       dict(t=tVue, u=.257, v=.72, dist=17, incl=48, giro=-8),                                    # las 4 picas
       dict(t=tCua + .5, u=.6, v=.54, dist=88, incl=68, giro=0),                                  # el mundo: 4 «!»
       dict(t=tAz + .2, u=CAMP["azul"][0] + .005, v=CAMP["azul"][1] + .035, dist=33, incl=54, giro=-8),
       dict(t=tMaz + .1, u=CAMP["azul"][0], v=CAMP["azul"][1] + .03, dist=28, incl=52, giro=-2),
       dict(t=tVe - .5, u=.62, v=.56, dist=78, incl=66, giro=0),                                  # salto al otro rincón
       dict(t=tVe + .55, u=CAMP["verde"][0] - .02, v=CAMP["verde"][1] - .045, dist=30, incl=56, giro=-8),
       dict(t=tPan + .2, u=CAMP["verde"][0] - .018, v=CAMP["verde"][1] - .04, dist=27, incl=54, giro=2),
       dict(t=tBz - .5, u=.62, v=.74, dist=72, incl=64, giro=0),
       dict(t=tBz + .3, u=CAMP["bronce"][0] + .01, v=CAMP["bronce"][1] - .045, dist=31, incl=55, giro=-10),
       dict(t=tTie, u=CAMP["bronce"][0] + .004, v=CAMP["bronce"][1] - .035, dist=23, incl=50, giro=-2),
       dict(t=tRo - .45, u=.62, v=.66, dist=74, incl=64, giro=0),
       dict(t=tRo + .3, u=CAMP["rojo"][0] - .025, v=CAMP["rojo"][1] + .005, dist=32, incl=55, giro=8),
       dict(t=tGri + .3, u=CAMP["rojo"][0] - .022, v=CAMP["rojo"][1] + .002, dist=27, incl=52, giro=0),
       dict(t=tOrd - .2, u=.6, v=.55, dist=88, incl=68, giro=0),                                  # los 4 caen
       dict(t=tOrd + .95, u=.58, v=.58, dist=88, incl=67, giro=-2),                               # (revisión: Somnus y su cráneo
       dict(t=tGru + .35, u=.256, v=.728, dist=19, incl=50, giro=-20),                            #  salían del cuadro) · picas + grupo
       dict(t=tAsc - .4, u=.257, v=.727, dist=18, incl=50, giro=-12),
       dict(t=tAsc + .6, u=.255, v=.731, dist=21, incl=47, giro=-6, sobre=2.2),                   # el amuleto sube
       dict(t=tSan + .9, u=.57, v=.7, dist=74, incl=64, giro=0),                                  # cruza el mar
       dict(t=tCam2 - .2, u=CUMBRE[0] - .004, v=CUMBRE[1] - .01, dist=30, incl=54, giro=20, sobre=2.5),   # (giro 20-18: de
       dict(t=tFon + .4, u=CUMBRE[0] + .002, v=CUMBRE[1] - .004, dist=24, incl=52, giro=18, sobre=3.5),  #  frente al paño del
       dict(t=tEnc + .1, u=AMU[0], v=AMU[1] - .006, dist=21, incl=50, giro=12, sobre=5.0),         #  estandarte) se enciende
       dict(t=tQu + .2, u=CUMBRE[0] - .01, v=CUMBRE[1] - .012, dist=30, incl=55, giro=4, sobre=2.5),
       dict(t=tInh, u=.5, v=.54, dist=90, incl=67, giro=0),                                       # la ruta de la Horda (revisión:
       dict(t=tMar, u=.52, v=.53, dist=92, incl=68, giro=1),                                      #  con u=.62 Desolace quedaba
       dict(t=g1, u=.53, v=.53, dist=95, incl=69, giro=3)]                                        #  fuera del cuadro en «Desolace»)
ESTRELLA = ["«la mejor parte de la cadena» → el «!» dorado de misión se enciende sobre Brasaliza, la que da las Pruebas → principio 4",
            "«cada uno de los otros vuelos» → estante de 4 picas de trofeo: en «vuelos» se enciende la cinta de cada color y asoma "
            "el cráneo fantasma que falta → principio 1",
            "«hijo de Nozdormu» → reloj de arena de bronce sobre Chronalis que se va encendiendo y da la vuelta en «Tiempo» → principio 1",
            "«en el orden que quieras» → caen barajados y cada cráneo cruza el mundo en arco hasta ocupar el hueco de su fantasma "
            "→ principio 5",
            "«el mismo Drakkisath, al fondo de la Cumbre» → su estandarte de general (el paño de llamas con cráneo de dragón que "
            "lleva a la espalda en el juego) se clava al fondo y arde; en «con su sangre» se vence y cae → principio 1",
            "«el amuleto apagado se enciende» → el Amuleto Pirodraco cruza el mar apagado, bebe la sangre de Drakkisath y la gema "
            "arde → principio 6",
            "«La Horda viaja más» → junto a la ruta de faroles de la Horda se dibuja, tenue, la de la Alianza, mucho más corta "
            "→ principio 8"]
toma("K9_craneos", g0, g1, capas, cam, sol=[-40, 80, 30], desenfoque=8, focoRango=.2, estrella=ESTRELLA,
     noche=[[g0, 0], [tQu - .2, 0], [tQu + 1.6, .5]],
     anclas=dict(brasaliza=[*B, 6.0], aruspice=[*CAMP["azul"], 4.0], somnus=[*CAMP["verde"], 3.0], chronalis=[*CAMP["bronce"], 6.2],
                 axtroz=[*CAMP["rojo"], 4.0], amuleto=[*AMU, 6.4], drakkisath=[*STD, 3.4]))

# ======================================================================= K10 · la Guarida de Onyxia en su MAPA ORIGINAL
# REGLA DE ORO (2-dic): nada de corte genérico. Base = el mapa de la Guía de mazmorras del juego (zamimg maps/eses 2159-1,
# ×4), inclinado y con desenfoque. Dirección por frase: «con el amuleto, la guarida» → el sello rojo del Pirodraco se
# enciende en el portal · «huevos que se abren si te acercas» → la ruta baja por el túnel y las nidadas se abren a su
# paso, con crías · «cuatro guardas con nova de fuego» → 4 novas en el pasillo de la sala · «tres fases… aliento de
# llamas quema lo que tenga enfrente» → la sala sube con brillo rojo, la sombra de la dragona la rodea y el aliento barre.
def ELIPSE(cu, cv, ru, rv, n=28, top=1.0):
    import math
    return [[round(cu + ru * math.cos(a) * (top if math.sin(a) < 0 else 1), 4), round(cv + rv * math.sin(a), 4)]
            for a in [i / n * 2 * math.pi for i in range(n)]]


MAZ = f"{R}/mapas/mazmorras"
g0, g1 = F("o_fases_0") - .2, W("o_fases_2", "barrido") - .5
tAm = W("o_fases_0", "amuleto") if any(_n(w["w"]).startswith("amuleto") for w in FR["o_fases_0"]["words"]) else g0 + .6
tHu, tGu, tOn = W("o_fases_0", "huevos"), W("o_fases_0", "guardas"), W("o_fases_1", "tres")
tAl = W("o_fases_2", "aliento")
PORTAL, SALA, ONY = [.333, .212], [.675, .37], [.675, .30]
TUNEL = [PORTAL, [.38, .225], [.43, .27], [.435, .36], [.44, .46], [.465, .58], [.51, .69], [.565, .78], [.61, .86], [.655, .875],
         [.675, .80], [.675, .70], [.675, .60]]
# contorno REAL de la sala (amarillo del mapa 2159-1, cv2.findContours), no una elipse
SALA_POL = [[.6758,.2025],[.6406,.2129],[.5977,.2682],[.5991,.3231],[.5898,.3504],[.5884,.3877],[.5723,.4098],[.5979,.4131],[.615,.4322],[.6118,.48],[.6182,.5084],[.6372,.5375],[.6641,.5525],[.6646,.5689],[.6726,.5768],[.6938,.5372],[.7048,.5379],[.7253,.5185],[.7341,.4647],[.729,.4505],[.7295,.4031],[.748,.415],[.7593,.4034],[.7603,.3575],[.7517,.2634],[.7161,.2208],[.6926,.2069],[.6819,.2118]]
NIDOS = [[.415, .33], [.452, .345], [.425, .43], [.457, .45], [.452, .56], [.485, .585]]
GUARDAS = [[.662, .64], [.690, .64], [.662, .72], [.690, .72]]
capas = [dict(tipo="mapa", textura=f"{MAZ}/2159-1_4k.jpg", segs=64, relieve=0, orla=.3, falda="#0d0b08", gris=[[g0, .05], [tOn, .22]]),
         dict(tipo="sello", u=PORTAL[0], v=PORTAL[1], radio=2.6, color="#ff5a2a", t0=tAm - .2, dur=1.0, gira=6, haz=7),
         dict(tipo="ruta", ruta=TUNEL, t0=tHu - .6, dur=tGu - tHu + .8, color="#ffe1a0", borde="#3a1a08", ancho=.32, guion=.5, hueco=.32, dy=.3),
         dict(tipo="huevos", puntos=NIDOS, tam=.75, abre=tHu + .9, cada=.35, semilla=4)]
for i, (u, v) in enumerate(NIDOS[::2]):
    capas += crias(tHu + 1.1 + i * .7, [u + .012, v], n=1, alto=2.0, dy=2.2, semilla=i + 3)
for i, (u, v) in enumerate(GUARDAS):
    capas.append(dict(tipo="nova", u=u, v=v, radio=3.4, t0=tGu + .1 + i * .3, t1=tOn + .6, cada=1.5))
capas += [dict(tipo="losa", poligono=SALA_POL, textura=f"{MAZ}/2159-1_4k.jpg", tinteK=.03, grosor=1.0,
               elev=[[tOn - .2, 0], [tOn + .7, 1.6]], sale=[[tOn - .3, 0], [tOn + .2, 1]], brillo="#ff4a2a", brilloAncho=2.6),
          polvo(tOn - .2, .9, poligono=SALA_POL, n=60, trozos=16, tam=1.6, vel=1.5, sube=1.2, semilla=31),
          dict(tipo="modelo", gltf=DRAGON, u=SALA[0], v=SALA[1], dy=26, alto=26, anim="Fly", giro=90, soloSombra=True,
               camina=[[tOn, SALA[0] + .2, SALA[1] - .2], [g1 + 1, SALA[0] - .25, SALA[1] + .25]], t0=tOn),
          dict(tipo="aliento", de=ONY, a=[.675, .52], t0=tAl - .1, dur=2.6, barrido=28, ancho=26, dy=1.8)]
# ★ (3-dic) «del cien al sesenta y cinco por ciento de vida» → la BARRA DE VIDA de Onyxia, grabada en el borde de su sala
# (punteado largo = casillas), se dibuja entera en «primera» y pierde el 35 % de atrás hacia delante entre «cien» y «cinco».
def _borde(pol, n=90, adentro=.05):
    import math
    cu, cv = sum(p[0] for p in pol) / len(pol), sum(p[1] for p in pol) / len(pol)
    q = [[cu + (u - cu) * (1 - adentro), cv + (v - cv) * (1 - adentro)] for u, v in pol]
    i0 = max(range(len(q)), key=lambda i: q[i][1]); q = q[i0:] + q[:i0] + [q[i0]]    # empieza en la boca del túnel
    L = [0.0]
    for (a1, b1), (a2, b2) in zip(q, q[1:]): L.append(L[-1] + math.hypot(a2 - a1, b2 - b1))
    out, j = [], 0
    for k in range(n + 1):
        d = L[-1] * k / n
        while j < len(L) - 2 and L[j + 1] < d: j += 1
        f = (d - L[j]) / ((L[j + 1] - L[j]) or 1)
        out.append([round(q[j][0] + (q[j + 1][0] - q[j][0]) * f, 4), round(q[j][1] + (q[j + 1][1] - q[j][1]) * f, 4)])
    return out
BORDE = _borde(SALA_POL)
tPri, tCien, tCinco, tSuelo = W("o_fases_1", "primera"), W("o_fases_1", "cien"), W("o_fases_1", "cinco"), W("o_fases_1", "suelo")
capas += [dict(tipo="ruta", ruta=BORDE, t0=tPri - .3, dur=.9, color="#e8402a", borde="#2a0a06", ancho=.55, guion=.9, hueco=.16,
               dy=.3, punta=False, estrella=True),
          dict(tipo="ruta", ruta=BORDE[int(len(BORDE) * .65):][::-1], t0=tCien, dur=tCinco - tCien + .2, color="#2a1c16",
               borde="#120a06", ancho=.6, guion=.9, hueco=.16, dy=.36, punta=False)]
for c in capas:                                   # «pelea en el suelo» → la sombra baja y se vuelve nítida: aterriza
    if c.get("tipo") == "modelo" and c.get("soloSombra"):
        c["dy"] = [[tOn, 26], [tSuelo - .6, 26], [tSuelo + .5, 2.5]]
cam = [dict(t=g0, u=PORTAL[0] + .04, v=PORTAL[1] + .06, dist=34, incl=58, giro=-14),
       dict(t=tHu, u=.43, v=.36, dist=34, incl=54, giro=-8),
       dict(t=tHu + 2.2, u=.47, v=.55, dist=36, incl=52, giro=4),
       dict(t=tGu, u=.64, v=.72, dist=34, incl=54, giro=12),
       dict(t=tOn, u=.67, v=.52, dist=46, incl=56, giro=6),
       dict(t=tAl, u=.675, v=.44, dist=40, incl=52, giro=-4),
       dict(t=g1, u=.675, v=.43, dist=36, incl=50, giro=-10)]
toma("K10_guarida", g0, g1, capas, cam, sol=[-40, 70, 30], desenfoque=8, focoRango=.2,
     estrella=["«del cien al sesenta y cinco por ciento de vida» → la barra de vida de Onyxia grabada en el borde de su sala se vacía hasta 65 % → principio 4 (la interfaz del juego como prueba)",
               "«pelea en el suelo» → la sombra de Onyxia baja y se vuelve nítida: aterriza en su sala → principio 2 (el verbo le pasa al mapa)"],
     anclas=dict(portal=[*PORTAL, 2.0], tunel=[.44, .46, 1.0], guardas=[.676, .68, 1.0], sala=[*SALA, 3.0]))

json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
tot = sum(b - a for a, b in LISTA.values())
for n, (a, b) in LISTA.items():
    print(f"{n:22s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")
print(f"{len(LISTA)} tomas · {tot:.0f} s de 3D")
