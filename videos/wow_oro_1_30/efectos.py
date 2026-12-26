# -*- coding: utf-8 -*-
"""wow_oro_1_30 (24-dic-2026) · efectos. T("palabras") = segundo absoluto de esas palabras en timeline.json (§R04.2).
Animaciones NUEVAS (§R48, nucleo/mg_farmeo.py): letrero (título de cada puesto) · subasta (etiqueta de precio) · circuito (cobre) ·
derrite (la carne baja de precio) · multiplica (vendedor × 50) · sobre (libranza lacrada) · carrera (una hora por sitio) ·
frascos (100 de oro) · regla (un farmeo por tramo). Las tomas Atlas mandan en su hueco (atlas/tomas/_lista.json y atlas/reparto.py)."""
import ast as _ast
import json as _json
import os
import re
import unicodedata

from PIL import Image

import mg_atlas as A
import mg_farmeo as G
import mg_viaje as VJ
import mg_wow as M
from fx_comun import *  # noqa: F401,F403
from fx_comun import _D, _fin, _fundido  # noqa: F401

S_VERDE, S_GRIS, S_ORO, S_ROJO = (36, 132, 48), (96, 96, 100), (176, 128, 30), (178, 30, 24)
_TL = _json.load(open(os.path.join(_D, "timeline.json"), encoding="utf-8"))
ICO = _json.load(open(os.path.join(_D, "_iconos.json"), encoding="utf-8"))     # íconos oficiales (tooltip de cada objeto)
ICO.update(murloc="inv_misc_head_murloc_01", gnoll="inv_misc_head_gnoll_01", lobo="inv_misc_pelt_wolf_01")


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9ñ' ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


_PAL = [(_n(w["w"]), w["s"]) for e in _TL["escenas"] for f in e["frases"] for w in f["words"]]
F0 = {f["key"]: f["t0"] for e in _TL["escenas"] for f in e["frases"]}
F1 = {f["key"]: f["t1"] for e in _TL["escenas"] for f in e["frases"]}
E0 = {e["id"]: e["t0"] for e in _TL["escenas"]}
E1 = {e["id"]: e["t1"] for e in _TL["escenas"]}
_MALAS = []


def T(frag, off=0.0, desde=0.0, k=None):
    """inicio de `frag` en la voz; k = clave de frase: busca solo dentro de ella (así no se cruza con otra parecida)."""
    q = [_n(x) for x in frag.split() if _n(x)]
    a, b = (F0[k] - .05, F1[k] + .05) if k else (desde, 1e9)
    for i in range(len(_PAL) - len(q) + 1):
        if a <= _PAL[i][1] <= b and all(_PAL[i + j][0] == q[j] for j in range(len(q))):
            return round(_PAL[i][1] + off, 2)
    _MALAS.append((frag, k or desde))
    return F0[k] if k else desde


def _plan():
    ruta = os.path.join(_D, "atlas", "reparto.py")
    if not os.path.exists(ruta):
        return {}
    s = open(ruta, encoding="utf-8").read()
    ini = s.index("TOMAS = [") + 8
    lst = _ast.literal_eval(s[ini:s.index(")]\n", ini) + 2].strip())
    llaves = [f["key"] for e in _TL["escenas"] for f in e["frases"]]
    ult = {e["frases"][-1]["key"] for e in _TL["escenas"]}

    def fin(k):
        return F1[k] if k in ult else F0[llaves[llaves.index(k) + 1]]
    lista = os.path.join(_D, "atlas", "tomas", "_lista.json")          # solo las tomas que Gavilán sí renderiza: las quitadas llevan clip
    viva = set(_json.load(open(lista, encoding="utf-8"))) if os.path.exists(lista) else {x[0] for x in lst}
    return {n: (F0[a] + q, fin(b) - z) for n, a, q, b, z in lst if n in viva}


PLAN = _plan()


# ------------------------------------------------------------------ atajos
def pz(en, dur, pieza, etq, rel=(), **kw):
    import cv2 as _cv2
    import numpy as _np
    if rel:
        kw["marcas"] = [round(r - en, 2) for r in rel]

    def fn(dt, du, m):
        im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        pieza(im, dt, dur=du, **kw)
        return _cv2.cvtColor(_np.array(im), _cv2.COLOR_RGBA2BGRA)
    return dict(tipo="mg", fn=fn, en=round(en, 2), dur=round(dur, 2), x=.5, y=.5, sale=.01, nombre="atlas " + etq, ver=1.0)


def st(d):
    d["sobre_toma"] = True
    return d


def ic(clave): return pil(ICO.get(clave, clave))


def sello(en, texto, xy=(1380, 340), dur=2.6, color=S_ROJO, giro=-8, tam=.9):
    return pz(en, dur, A.sello, "sello " + texto, xy=xy, texto=texto, color=color, giro=giro, tam=tam)


def dato(en, clave, texto, xy=(330, 850), dur=3.6):
    return pz(en, dur, VJ.renglon, "dato " + texto, xy=(xy[0] - 230, xy[1]), icono=ic(clave), texto=texto)


def obj(en, clave, texto, sub="", dur=4.2, xy=(1500, 440)):
    return pz(en, dur, VJ.premio, "pegatina " + clave, xy=xy, icono=ic(clave), texto=texto, sub=sub)


def ah(en, dur, clave, nombre, precios, rel=(), sub="", xy=(1500, 440), giro=-3.0):
    return pz(en, dur, G.subasta, "subasta " + nombre, rel=rel, icono=ic(clave), nombre=nombre, precios=precios, sub=sub, xy=xy, giro=giro)


def letrero(n, clave, nombre, nivel, fac, dur=5.6):
    return st(pz(E0[f"p{n}"] + .15, dur, G.letrero, f"letrero N.º {n}", n=n, nombre=nombre, nivel=nivel, faccion=fac, icono=ic(clave)))


def cm(id_, de, a, x=.27, y=.34):
    return com(de, id_, dur=round(a - de, 2), x=x, y=y, tam=800)


# ================================================================== GANCHO
GANCHO = [
    sello(T("nivel uno", k="gancho_0"), "NIVEL 1", (1400, 330), dur=3.2, color=S_GRIS),
    ah(T("juntó diez", -.3, k="gancho_0"), F1["gancho_0"] + .5 - T("juntó diez", -.3, k="gancho_0"), "barra_cobre", "Tauren de nivel 1", (("9 horas", "10o"),), xy=(470, 440), giro=3),
    ah(T("más de cuatro", -.2, k="gancho_1"), F1["gancho_1"] + .3 - T("más de cuatro", -.2, k="gancho_1"), "mena_estano", "Cueva de Crestagrana", (("30 minutos", "4o 26p"),)),
    pv(T("World of Warcraft Forever", k="gancho_2"), F("logo_wow_forever"), "World of Warcraft Forever", dur=3.4, x=.80, y=.40, tam=420),
    st(sello(T("quince maneras", k="gancho_3"), "15 FARMEOS", (1690, 170), dur=3.0, color=S_ORO, giro=-4)),
]
# ================================================================== N.º 15 · Liquen con volantes
P15 = [
    letrero(15, "liquen", "Liquen con volantes", (1, 1), "ambas"),
    sello(T("no subir al nivel dos", k="p15_1"), "PROHIBIDO SUBIR AL NIVEL 2", (1400, 130), dur=3.0),
    ah(T("Vendió", k="p15_3"), F1["p15_4"] - F0["p15_3"] + .2, "hojaplata", "299 de Hojaplata", (("Todas juntas", "1o 38p"),), rel=(T("ganó poco", k="p15_3"),), xy=(470, 440), giro=3),
    ah(T("tres líquenes", k="p15_4"), F1["p15_4"] - T("tres líquenes", k="p15_4") + .2, "liquen", "3 líquenes", (("Los tres", "1o 9p"),), rel=(T("Y le dieron", k="p15_4"),), xy=(1590, 240)),
    dato(T("El Liquen con volantes", k="p15_5"), "liquen", "LIQUEN CON VOLANTES · NUEVO DE FOREVER", dur=5.0),
    ah(T("Tinte cerúleo", -.2, k="p15_6"), F1["p15_6"] - T("Tinte cerúleo", -.2, k="p15_6") + .3, "liquen", "Liquen con volantes", (("alianza", "74p 58c"), ("horda", "50p 69c")), rel=(T("cada uno se anuncia", k="p15_6"), T("cada uno se anuncia", .5, k="p15_6"))),
    dato(T("Tinte cerúleo", k="p15_6"), "tinte", "TINTE CERÚLEO · ALQUIMIA", dur=4.4),
    ah(T("doscientas cuarenta", -.3, k="p15_8"), F1["p15_8"] - T("doscientas cuarenta", k="p15_8") + .3, "barra_cobre", "244 barras de cobre", (("Todas juntas", "3o 50p"),), rel=(T("por tres y medio", k="p15_8"),), xy=(1600, 215)),
    ah(T("Te daría", k="p15_10"), 3.0, "liquen", "Vendedor del pueblo", (("Te da", "30c"),)),
]
# ================================================================== N.º 14 · jabalíes
P14 = [
    letrero(14, "jabali", "Jabalíes de Durotar", (6, 12), "horda"),
    dato(T("cuarenta y dos", k="p14_2"), "jabali", "42 TROZOS EN 15 MINUTOS", dur=3.2),
    sello(T("ciento sesenta y ocho", k="p14_2"), "168 POR HORA", (1380, 330), dur=2.4, color=S_ORO),
    pz(T("Ese día", -.2, k="p14_3"), F1["p14_4"] - T("Ese día", -.2, k="p14_3"), G.derrite, "derrite carne de jabalí", rel=(T("la misma carne", k="p14_4"),),
       icono=ic("jabali"), nombre="CARNE DE JABALÍ", de="3p 50c", a="40c", fechas=("ESE DÍA", "DOS DÍAS DESPUÉS")),
    ah(T("Hoy en la Horda", k="p14_5"), F1["p14_5"] - F0["p14_5"] + .2, "jabali", "Trozo de carne de jabalí", (("horda", "1p 16c"), ("168 trozos", "≈ 1o 95p")), rel=(T("Hoy en la Horda", .3, k="p14_5"), T("la ruta deja", k="p14_5")), xy=(1600, 245)),
    dato(T("La compran", k="p14_6"), "costillas", "SUBE COCINA", dur=3.4, xy=(1610, 850)),
    ah(T("tus jabalíes están", k="p14_8"), F1["p14_8"] - T("tus jabalíes están", k="p14_8") + .2, "jabali", "Trozo de carne de jabalí", (("alianza", "50c"), ("horda", "1p 16c")), xy=(470, 440), giro=3),
    sello(T("abre la subasta", k="p14_9"), "MIRA LA SUBASTA", (1340, 330), dur=3.4, color=S_VERDE),
]
# ================================================================== N.º 13 · cobre
P13 = [
    letrero(13, "mena_cobre", "Circuito del cobre", (1, 12), "alianza"),
    pz(F0["p13_5"], F1["p13_5"] - F0["p13_5"] + .2, G.circuito, "circuito del cobre", rel=(F0["p13_5"] + .2, F0["p13_5"] + .6), icono=ic("pico"), vuelta=3.6),
    ah(T("Lo midió", k="p13_5"), F1["p13_5"] - F0["p13_5"] + .2, "mena_cobre", "Una hora de cobre", (("1.ª hora", "2o 5p"), ("2.ª hora", "2o 17p")), rel=(T("Las dos pasaron", k="p13_5"), T("y la segunda", k="p13_5")), xy=(470, 440), giro=3),
    ah(T("También probó", k="p13_6"), F1["p13_6"] - F0["p13_6"] + .2, "lobo", "Lobos del este", (("Una hora", "1o 7p"),), rel=(T("Uno por hora", k="p13_6"),), xy=(1010, 880), giro=3),
    pz(F0["p13_8"] + .1, T("El cobre en cambio", -.1, k="p13_8") - F0["p13_8"], G.derrite, "derrite cardopresto", rel=(T("a menos de dos", k="p13_8"),), icono=ic("cardopresto"),
       nombre="CARDOPRESTO", de="7p 75c", a="1p 75c", fechas=("ANTES", "DOS SEMANAS DESPUÉS"), k_fin=3),
    ah(T("El cobre en cambio", k="p13_8"), F1["p13_9"] - T("El cobre en cambio", k="p13_8"), "mena_cobre", "Mena de cobre", (("alianza", "1p 1c"), ("horda", "1p 60c")), rel=(T("El cobre en cambio", .8, k="p13_8"), T("todavía más cara", k="p13_9"))),
]
# ================================================================== N.º 12 · mascotas
P12 = [
    letrero(12, "conejo", "Vender conejos", (1, 30), "ambas"),
    ah(F0["p12_2"], F1["p12_2"] - F0["p12_2"] + .2, "conejo", "Cajón de conejos", (("Te cuesta", "20p"), ("Se vende", "64p")), rel=(T("costaba", k="p12_2"), T("se vende", k="p12_2")), sub="costo del juego original"),
    sello(T("vendes el viaje", k="p12_3"), "VENDES EL VIAJE", (1340, 330), dur=2.6, color=S_ORO),
    dato(T("Donni Anthania", k="p12_4"), "gato", "GATOS · ELWYNN", (330, 640), dur=F1["p12_4"] - T("Donni Anthania", k="p12_4")),
    dato(T("Jeremiah Payson", k="p12_4"), "cucaracha", "CUCARACHAS · ENTRAÑAS", (330, 750), dur=F1["p12_4"] - T("Jeremiah Payson", k="p12_4")),
    dato(T("Halpa", k="p12_4"), "perrito", "PERRITOS · CIMA DEL TRUENO", (330, 860), dur=F1["p12_4"] - T("Halpa", k="p12_4")),
    ah(F0["p12_5"], F1["p12_5"] - F0["p12_5"] + .2, "perrito", "Perro de la pradera", (("horda", "≈ 1o"),), rel=(T("se vende por", k="p12_5"),)),
    sello(T("quince por ciento", k="p12_6"), "COMISIÓN 15 %", (1380, 330), dur=2.8),
    cm("UgyI8qtoJs_8kqzQFvF4AaABAg", F0["p12_7"], F1["p12_7"] + .1),
    sello(T("una o dos al día", k="p12_8"), "1 O 2 AL DÍA", (1380, 330), dur=2.8, color=S_GRIS),
]
# ================================================================== N.º 11 · coyotes
P11 = [
    letrero(11, "coyote", "Coyotes de Poniente", (10, 12), "alianza"),
    pz(F0["p11_2"], F1["p11_3"] - F0["p11_2"] + .2, G.multiplica, "multiplica coyote", rel=(T("En la subasta", k="p11_2"),), icono=ic("coyote"), nombre="CARNE DE COYOTE"),
    dato(T("desuello", k="p11_5"), "cuero_ligero", "+ CUERO CON DESUELLO", dur=4.0, xy=(330, 1000)),
    ah(F0["p11_7"], F1["p11_7"] - F0["p11_7"] + .1, "coyote", "100 coyotes", (("alianza", "≈ 3o"),), rel=(T("son unos tres", k="p11_7"),), xy=(470, 440), giro=3),
    ah(F0["p11_8"], F1["p11_8"] - F0["p11_8"] + .1, "coyote", "Carne de coyote", (("alianza", "5p 30c"), ("horda", "18p 62c")), rel=(F0["p11_8"] + .4, T("más de dieciocho", k="p11_8"))),
    cm("UgyVdCNvF7wFR0tZdEZ4AaABAg", F0["p11_9"], F1["p11_9"] + .1),
    sello(T("mil seiscientos", k="p11_10"), "50o = 1 660 COYOTES", (1330, 330), dur=3.6),
]
# ================================================================== N.º 10 · pez descarriado
P10 = [
    letrero(10, "pez", "Pez descarriado", (10, 10), "ambas"),
    dato(T("un pez que", k="p10_2"), "pez", "PEZ DESCARRIADO", dur=4.6),
    obj(T("te convierte", k="p10_3"), "delicia", "Delicia sabrosa", "te vuelve pirata o ninja", dur=5.0),
    ah(F0["p10_4"], F1["p10_4"] - F0["p10_4"] + .1, "pez", "¿Crudo o cocinado?", (("Crudo", "5p 24c"), ("Cocinado", "4p 46c")), rel=(T("El pescado crudo", k="p10_4"), T("que el cocinado", k="p10_4"))),
    ah(T("Sacó casi", -.2, k="p10_5"), F1["p10_5"] - T("Sacó casi", k="p10_5") + .4, "cana", "Media hora de caña", (("30 minutos", "≈ 1o"), ("Por hora", "≈ 2o")), rel=(T("Sacó casi", k="p10_5"), T("Son unos dos", k="p10_5"))),
    ah(F0["p10_6"], T("Los de la Alianza", k="p10_6") - F0["p10_6"], "pez", "Pez descarriado", (("horda", "4p 30c"), ("alianza", "5p 24c")), xy=(470, 440), giro=3),
    cm("Ugx_Lw0TTF_Um4yHHXt4AaABAg", F0["p10_7"], F1["p10_7"] + .1),
]
# ================================================================== N.º 9 · libranzas
P9 = [
    letrero(9, "libranza", "Libranzas lacradas", (10, 10), "ambas"),
    dato(T("una llave de plata", k="p9_3"), "llave", "LLAVE ESQUELETO DE PLATA", dur=4.0),
    pz(F0["p9_4"], F1["p9_5"] - F0["p9_4"] + .2, G.sobre, "sobre paga", rel=(F0["p9_4"] + .8, T("un oro", k="p9_4"), T("dos y medio", k="p9_5")), encargo="Ahora se paga el doble"),
    sello(T("una sola vez", k="p9_6"), "UNA VEZ CADA UNO", (1340, 330), dur=3.4),
    dato(T("En la Horda las da", k="p9_7"), "libranza", "HORDA · DOKIMI, EL CRUCE", (330, 740), dur=F1["p9_7"] - T("En la Horda las da", k="p9_7")),
    dato(T("En la Alianza", k="p9_7"), "libranza", "ALIANZA · MARCY BAKER, TRES CAMINOS", (330, 860), dur=F1["p9_7"] - T("En la Alianza", k="p9_7")),
    ah(T("el sobre cerrado", k="p9_9"), F1["p9_9"] - T("el sobre cerrado", k="p9_9") + .3, "libranza", "Sobre sin abrir", (("Se vende", "≈ 30p"),), rel=(T("por unas treinta", k="p9_9"),)),
    sello(T("Si sales perdiendo", k="p9_10"), "HAZ LA CUENTA", (1380, 330), dur=2.8, color=S_VERDE),
]
# ================================================================== N.º 8 · diablos de polvo
P8 = [
    letrero(8, "polvo", "Diablos de polvo", (18, 19), "ambas"),
    obj(T("Polvo mágico", k="p8_2"), "polvo", "Polvo mágico", "cae casi 4 de cada 10", dur=5.0, xy=(1690, 845)),
    sello(T("treinta segundos", k="p8_3"), "DUERME 30 SEGUNDOS", (1320, 330), dur=3.4, color=S_ORO),
    ah(F0["p8_4"], F1["p8_4"] - F0["p8_4"] + .2, "polvo", "Polvo mágico", (("Noviembre", "16p 75c"), ("alianza", "39p 98c"), ("horda", "1o 10p")), rel=(T("diecisiete platas", k="p8_4"), T("a cuarenta", k="p8_4"), T("en la Horda", k="p8_4"))),
    sello(T("unos treinta", k="p8_5"), "SOLO 30 EN LA ZONA", (1330, 330), dur=3.2),
    ah(T("Si te cae uno", -1.6, k="p8_9"), F1["p8_9"] - T("Si te cae uno", -1.6, k="p8_9") + .2, "aire", "Aire elemental", (("Hoy", "68p 30c"),), rel=(T("hoy se vende", k="p8_9"),)),
]
# ================================================================== N.º 7 · crías carmesí
P7 = [
    letrero(7, "glandula", "Crías de dragón", (24, 27), "ambas"),
    obj(T("Glándula de llamas", k="p7_2"), "glandula", "Glándula de llamas pequeña", dur=4.0),
    ah(F0["p7_3"], F1["p7_3"] - F0["p7_3"] + .3, "glandula", "Glándula de llamas pequeña", (("Noviembre", "6p 40c"), ("Hoy", "39p 85c")), rel=(T("valía seis", k="p7_3"), T("a casi cuarenta", k="p7_3"))),
    obj(T("aliento de dragón", -.4, k="p7_4"), "chili", "Ají aliento de dragón", "lo comen en las bandas", dur=5.0, xy=(360, 800)),
    dato(T("el cuero medio", k="p7_7"), "cuero", "CUERO MEDIO", (330, 750), dur=4.6),
    dato(T("las escamas", k="p7_7"), "escama", "ESCAMA DE CRÍA ROJA", (330, 860), dur=3.4),
    ah(T("Muy de vez en cuando", k="p7_9"), F1["p7_9"] - T("Muy de vez en cuando", k="p7_9") + .3, "cria", "Vástago carmesí diminuto", (("Noviembre", "11o"),), rel=(T("por once", k="p7_9"),)),
    cm("UgzaZWx44jNhsAcH9394AaABAg", F0["p7_10"], F1["p7_10"] + .1),
    sello(T("La voz del narrador", k="p7_11"), "INOCENTE (POR AHORA)", (1300, 330), dur=3.0, color=S_GRIS),
]
# ================================================================== N.º 6 · planos
P6 = [
    letrero(6, "plano_hoguera", "Planos de campamento", (17, 17), "ambas"),
    obj(T("el de la hoguera", k="p6_2"), "hoguera", "Hoguera de oficial", "la lleva Lord Serpentis", dur=5.2),
    ah(F0["p6_3"], F1["p6_3"] - F0["p6_3"] + .2, "plano_hoguera", "Plano: hoguera de oficial", (("De media", "≈ 12o"),), rel=(T("por unos doce", k="p6_3"),)),
    ah(F0["p6_4"] + .4, F1["p6_5"] - F0["p6_4"] - .3, "plano_curtido", "Los otros dos planos", (("Curtido", "≈ 10o"), ("Pesca", "13o 69p")), rel=(T("Ronda los diez", k="p6_4"), T("por casi catorce", k="p6_5"))),
    sello(T("Uno de cada catorce", k="p6_6"), "1 DE CADA 14", (1380, 330), dur=3.4),
    dato(T("el desuello", k="p6_8"), "cuero", "UNA VUELTA CON DESUELLO ≈ 3 DE ORO", dur=6.0),
    sello(T("doce monedas", k="p6_9"), "NO LO APRENDAS", (1360, 330), dur=2.6),
]
# ================================================================== N.º 5 · mina de la costa
P5 = [
    letrero(5, "mena_estano", "Mina de la Costa del Oro", (14, 18), "alianza"),
    pz(F0["p5_3"] - .1, F1["p5_4"] - F0["p5_3"] + .3, G.carrera, "carrera de Poniente", tope=4.4, titulo="PÁRAMOS DE PONIENTE · UNA HORA EN CADA SITIO",
       rel=(T("Los pájaros", k="p5_3"), T("Los múrlocs", k="p5_3"), T("Los Dentosangres", k="p5_3"), T("Los gnolls", k="p5_3"), T("Y la mina", k="p5_4")),
       filas=[(ic("pluma"), "Pájaros de la costa", "1o 62p", 1.62), (ic("murloc"), "Múrlocs del faro", "1o 73p", 1.73), (ic("lobo"), "Dentosangres", "1o 88p", 1.88),
              (ic("gnoll"), "Gnolls del sur", "2o 45p", 2.45), (ic("mena_estano"), "La mina", "3o 96p", 3.96)]),
    ah(F0["p5_5"], F1["p5_5"] - F0["p5_5"] + .2, "mena_plata", "Mena de plata", (("alianza", "9p 20c"),), rel=(T("a nueve platas", k="p5_5"),)),
    dato(T("sesenta y cinco", k="p5_6"), "mena_estano", "ESTAÑO · MINERÍA 65", (330, 750), dur=F1["p5_6"] - T("sesenta y cinco", k="p5_6") + .2),
    dato(T("setenta y cinco", k="p5_6"), "mena_plata", "PLATA · MINERÍA 75", (330, 860), dur=2.6),
]
# ================================================================== N.º 4 · Durnholde
P4 = [
    letrero(4, "seda", "Castillo de Durnholde", (20, 24), "ambas"),
    ah(F0["p4_2"], F1["p4_2"] - F0["p4_2"] + .2, "seda", "La tela de la Hermandad", (("Lana", "1p 14c"), ("Seda", "2p 1c")), rel=(F0["p4_2"] + .1, T("seda", k="p4_2"))),
    ah(F0["p4_4"], F1["p4_4"] - F0["p4_4"] + .4, "seda", "Durnholde, un pícaro", (("2 horas", "10o 50p"), ("Por hora", "5o 25p")), rel=(T("diez y medio", k="p4_4"), T("Más de cinco", k="p4_4"))),
    sello(T("roba el bolsillo", k="p4_5"), "ROBA PRIMERO", (1380, 330), dur=2.6, color=S_ORO),
    sello(T("Interrúmpelos", k="p4_7"), "INTERRÚMPELOS", (1380, 330), dur=2.6),
    sello(T("la beta", k="p4_9"), "MEDIDO EN LA BETA", (1330, 330), dur=3.4, color=S_GRIS),
    cm("UgxZSZH2BV0xSoKBdxJ4AaABAg", F0["p4_10"], F1["p4_10"] + .1),
]
# ================================================================== N.º 3 · cóndores
P3 = [
    letrero(3, "condor", "Cóndores temibles", (17, 20), "alianza"),
    dato(T("cinco trozos", k="p3_2"), "condor", "5 CARNES DE CÓNDOR", dur=4.0),
    ah(F0["p3_4"], F1["p3_4"] - F0["p3_4"] + .2, "condor", "Cóndores del sur", (("30 minutos", "2o 71p"), ("Por hora", "5o 42p")), rel=(T("con dos de oro", k="p3_4"), T("más de cinco", k="p3_4"))),
    ah(F0["p3_5"], F1["p3_5"] - F0["p3_5"] + .3, "condor", "Carne de cóndor dura", (("Ese día", "6p"), ("alianza", "8p 86c"), ("horda", "30p 41c")), rel=(T("a seis platas", k="p3_5"), T("a casi nueve", k="p3_5"), T("En la Horda", k="p3_5")), xy=(470, 440), giro=3),
    dato(T("Plumas ligeras", k="p3_7"), "pluma", "PLUMAS LIGERAS: TAMBIÉN SE VENDEN", dur=5.0),
    sello(T("Tú haces el negocio", k="p3_9"), "NEGOCIO", (1380, 330), dur=1.8, color=S_ORO),
]
# ================================================================== N.º 2 · Bael Modan
P2 = [
    letrero(2, "mena_estano", "Bael Modan", (21, 25), "horda"),
    ah(F0["p2_3"], F1["p2_3"] - F0["p2_3"] + .2, "mena_estano", "Bael Modan, un minero", (("2 horas", "14o 20p"), ("Por hora", "≈ 7o")), rel=(T("catorce de oro", k="p2_3"), T("Unos siete", k="p2_3"))),
    ah(F0["p2_5"], F1["p2_5"] - F0["p2_5"] + .2, "mena_estano", "De esos 14 de oro", (("Estaño", "5o"),), rel=(T("fueron cinco", k="p2_5"),), xy=(470, 440), giro=3),
    sello(T("la beta", k="p2_6"), "MEDIDO EN LA BETA", (1330, 330), dur=3.4, color=S_GRIS),
    sello(T("cerca de la salida", k="p2_7"), "CERCA DE LA SALIDA", (1330, 330), dur=2.6, color=S_VERDE),
    cm("Ugzl-j0R3N3mQKjOm4F4AaABAg", F0["p2_8"], F1["p2_8"] + .1),
]
# ================================================================== N.º 1 · Rethban
P1 = [
    letrero(1, "mena_estano", "Cavernas de Rethban", (18, 22), "alianza"),
    dato(T("más estaño que cobre", k="p1_3"), "mena_estano", "MÁS ESTAÑO QUE COBRE", dur=3.4),
    ah(F0["p1_5"], F1["p1_7"] - F0["p1_5"], "mena_estano", "Cavernas de Rethban", (("30 minutos", "4o 26p"), ("En monedas", "25p"), ("Por hora", "8o 52p")),
       rel=(T("Cuatro de oro", k="p1_5"), T("veinticinco platas", k="p1_6"), T("ocho y medio", k="p1_7"))),
    dato(T("bronce", k="p1_8"), "bronce", "ESTAÑO + COBRE = BRONCE", (330, 750), dur=4.6),
    dato(T("Y la plata", k="p1_8"), "mena_plata", "LA PLATA, SIN FUNDIR", (330, 860), dur=4.0),
    sello(T("rondaba el nivel", k="p1_9"), "GUERRERO ~30", (1380, 330), dur=3.2, color=S_GRIS),
    cm("Ugz9d0DhLfETr7n0Ffp4AaABAg", F0["p1_10"], F1["p1_10"] + .1),
    sello(T("lo tiene un guerrero", k="p1_11"), "RÉCORD: UN GUERRERO", (1310, 330), dur=4.4, color=S_ORO),
]
# ================================================================== CUENTAS y CIERRE
CUENTAS = [
    pz(F0["cuentas_1"] - .1, F1["cuentas_1"] - F0["cuentas_1"] + .4, G.frascos, "frascos de la montura", rel=(F0["cuentas_1"] + .2, F0["cuentas_1"] + .6, T("unas doce", .6, k="cuentas_1")),
       filas=(("CIRCUITO DEL COBRE", 2.05, ic("mena_cobre")), ("CAVERNAS DE RETHBAN", 8.52, ic("mena_estano")))),
    pz(F0["cuentas_3"], F1["cuentas_4"] - F0["cuentas_3"] + .4, G.regla, "regla de niveles", rel=(T("Del uno al diez", k="cuentas_3"), T("Del diez al veinte", k="cuentas_3"), T("Y del veinte", k="cuentas_4")),
       tramos=[(1, 10, [(ic("mena_cobre"), "Cobre"), (ic("jabali"), "Jabalíes")]), (10, 20, [(ic("mena_plata"), "Mina de Poniente"), (ic("pez"), "Oasis")]),
               (20, 30, [(ic("seda"), "Durnholde"), (ic("mena_estano"), "Bael Modan"), (ic("pico"), "Rethban")])]),
    sello(T("primero miras", k="cuentas_5"), "SUBASTA PRIMERO", (1340, 330), dur=3.0, color=S_VERDE),
]
CIERRE = [
    sello(T("quince farmeos", k="cierre_0"), "SIGUIENTE: DEL 30 AL 50", (1290, 330), dur=4.0, color=S_ORO, giro=-4),
    dato(T("cuál de estos quince", k="cierre_1"), "libranza", "¿CUÁL PRUEBAS ESTA NOCHE?", dur=4.6),
    sello(T("suscríbete", k="cierre_2"), "SUSCRÍBETE", (960, 260), dur=3.4, color=S_ORO, giro=-4),
]
# ================================================================== AVANCE de «Siete costillas» (Edson, 26-dic) · canal hermano Nadie Lee la Misión
_ARTE = os.path.join(_D, "..", "..", "canales", "arte", "nadie_lee_la_mision")
_BAN = Image.open(os.path.join(_ARTE, "BANNER_2560x1440.jpg")).convert("RGB")
_LOGO = Image.open(os.path.join(_ARTE, "LOGO_800.png")).convert("RGBA")
_AV = os.path.join(_D, "avance", "avance.mp4")
_AV0 = round((F1["trailer_2"] + .35) * 30) / 30                     # el fragmento empieza justo tras «Mira.»
_AVD = _json.load(open(os.path.join(_D, "avance", "avance.json"), encoding="utf-8"))["dur"]


def _banner(im, t, dur=5.0):
    """banner del canal hermano a pantalla completa, con acercamiento lento hacia su letrero; entra y sale con fundido de .35 s"""
    w = 2560 / (1.0 + .28 * (t / dur) ** .8)
    h = w * 9 / 16
    cx, cy = 1280, 720 + 40 * t / dur
    cua = _BAN.transform((1920, 1080), Image.EXTENT, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), Image.BICUBIC).convert("RGBA")
    a = max(0.0, min(1.0, t / .35, (dur - t) / .35))
    if a < 1:
        cua.putalpha(int(255 * a))
    im.paste(cua, (0, 0))


def _ficha_canal():
    """tarjeta opaca del canal: logo en aro de oro + nombre + capítulo (se dibuja una vez)"""
    from PIL import ImageDraw
    k = Image.new("RGBA", (1330, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(k)
    d.rounded_rectangle((120, 40, 1320, 290), 26, fill=(16, 20, 32, 255), outline=(206, 158, 62, 255), width=6)
    d.rounded_rectangle((132, 52, 1308, 278), 18, outline=(92, 70, 34, 255), width=2)
    d.ellipse((6, 11, 314, 319), fill=(206, 158, 62, 255)); d.ellipse((14, 19, 306, 311), fill=(10, 12, 20, 255))
    g = _LOGO.resize((284, 284), Image.LANCZOS); ms = Image.new("L", (284, 284), 0); ImageDraw.Draw(ms).ellipse((0, 0, 283, 283), fill=255)
    k.paste(g, (18, 23), ms)
    d.text((345, 106), "NADIE LEE LA MISIÓN", font=A.fuente("cinzel", 68, "Black"), fill=(255, 214, 112), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0))
    d.text((347, 180), "Capítulo 1: Siete costillas · 22 minutos", font=A.fuente("cinzel", 40, "Bold"), fill=(255, 250, 236), anchor="lm", stroke_width=2, stroke_fill=(0, 0, 0))
    d.text((347, 238), "Ficción basada en una misión real de WoW", font=A.fuente("cinzel", 32, "Bold"), fill=(226, 206, 160), anchor="lm", stroke_width=2, stroke_fill=(0, 0, 0))
    return k


_FICHA = []


def _canal(im, t, dur=8.0):
    """la ficha entra rodando con el logo por delante, se asienta con rebote y la recorre un brillo de vela cada 3 s"""
    from PIL import ImageChops, ImageDraw, ImageFilter
    if not _FICHA:
        _FICHA.append(_ficha_canal())
    k = _FICHA[0].copy()
    u = (t % 3.0) / .9
    if u < 1:
        b = Image.new("L", k.size, 0); x = -200 + u * (k.width + 400)
        ImageDraw.Draw(b).polygon([(x, 0), (x + 90, 0), (x - 30, 330), (x - 120, 330)], fill=120)
        b = ImageChops.multiply(b.filter(ImageFilter.GaussianBlur(22)), k.getchannel("A"))
        k = Image.composite(Image.new("RGBA", k.size, (255, 226, 150, 255)), k, b.point(lambda v: int(v * .75)))
    e = A.rebote(t / .55); s = A.suave((dur - t) / .35)
    x = int(-1400 + (295 + 1400) * e); y = int(690 + (1 - s) * 430)
    im.alpha_composite(k, (max(-0, x), y)) if x >= 0 else im.alpha_composite(k.crop((-x, 0, k.width, k.height)), (0, y)) if -x < k.width else None


def _marca(im, t, dur=45.0):
    """placa chica y opaca arriba a la izquierda: quien llegue a la mitad sabe qué está viendo"""
    from PIL import ImageDraw
    a = A.suave(t / .5) * A.suave((dur - t) / .4)
    if a <= 0:
        return
    f = A.fuente("cinzel", 30, "Bold"); tx = "AVANCE · NADIE LEE LA MISIÓN"; w = int(f.getlength(tx)) + 48
    k = Image.new("RGBA", (w, 58), (0, 0, 0, 0)); d = ImageDraw.Draw(k)
    d.rounded_rectangle((1, 1, w - 2, 56), 12, fill=(16, 20, 32, 255), outline=(206, 158, 62, 255), width=3)
    d.text((w // 2, 28), tx, font=f, fill=(255, 226, 150), anchor="mm")
    k.putalpha(k.getchannel("A").point(lambda v: int(v * a)))
    im.alpha_composite(k, (54, int(48 - 20 * (1 - a))))


_tb = T("Estrenamos canal", k="trailer_0")
AVANCE = [pz(_tb, F1["trailer_0"] - _tb + .35, _banner, "banner Nadie Lee la Misión"),
          sello(T("está en la descripción", k="trailer_2"), "ENLACE EN LA DESCRIPCIÓN", (960, 300), dur=2.0, color=S_ORO, giro=-3),
          st(pz(_AV0 + 1.0, _AVD - 1.6, _marca, "marca avance"))]
_tc = T("ya está en el canal nuevo", -.35, k="invita_0")
INVITA = [pz(_tc, F1["invita_1"] - _tc + .3, _canal, "ficha canal Nadie Lee la Misión · Siete costillas"),
          sello(T("en la descripción", k="invita_1"), "ENLACE EN LA DESCRIPCIÓN", (960, 200), dur=3.0, color=S_ORO, giro=-3),
          sello(T("para quién eran", k="invita_1"), "¿PARA QUIÉN ERAN?", (960, 150), dur=2.6, color=S_ROJO, giro=3)]
# ------------------------------------------------------------------ tomas Atlas (renderizadas)
TOMAS = []
for _i, (_nm, (_t0, _t1)) in enumerate(ORD):
    _e, _s = _fundido(_i)
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_D, "atlas", "render", _nm + ".mp4"), de=round(_t0 * 30) / 30, a=_fin(_i), desde=0.0,
                      entra=_e, sale=_s, nombre=f"toma 3D {_nm}"))
TOMAS.append(dict(tipo="video", ruta=_AV, de=_AV0, a=round(_AV0 + _AVD, 3), desde=0.0, entra=0, sale=0, nombre="avance Siete costillas"))
CAPAS = []
if os.path.exists(os.path.join(_D, "capa2d.py")):
    import capa2d as _C2                 # letreros sobre cada toma ya renderizada: siguen su ancla del 3D
    CAPAS = [d for _nm, (_t0, _t1) in ORD for d in _C2.fx(_nm, _t0, _t1, os.path.join(_D, "atlas", "render", _nm + ".anclas.json"))]
_HUECOS = sorted([(t["de"], t["a"]) for t in TOMAS] + [v for k, v in PLAN.items() if k not in HAY])
_TOM = {id(d) for d in TOMAS}
PERDIDOS = []                       # MG que el Atlas tapa: se listan al correr `python efectos.py`


# cifras y nombres que la voz dice DURANTE una toma Atlas: van encima de ella (24-dic, sobre el diseño de Gavilán §5)
_ENCIMA = ("logo_wow_forever", "PROHIBIDO SUBIR", "3 líquenes", "LIQUEN CON VOLANTES", "244 barras", "42 TROZOS", "168 POR HORA", "Trozo de carne de jabalí",
           "Lobos del este", "Cajón de conejos", "GATOS", "CUCARACHAS", "PERRITOS", "COMISIÓN", "CUERO CON DESUELLO", "subasta Carne de coyote", "PEZ DESCARRIADO",
           "subasta Pez descarriado", "DOKIMI", "MARCY", "pegatina polvo", "pegatina glandula", "pegatina chili", "SUBE COCINA", "VENDES EL VIAJE")


def _recorta(d):
    if id(d) in _TOM or d.get("sobre_toma") or any(x in d["nombre"] for x in _ENCIMA):
        return [d]
    t0, t1 = d["en"], d["en"] + d["dur"]
    tr = [(t0, t1)]
    for a, b in _HUECOS:
        tr = [y for x0, x1 in tr for y in ([(x0, x1)] if x1 <= a or x0 >= b else [(x0, min(x1, a)), (max(x0, b), x1)]) if y[1] - y[0] > .05]
    if tr == [(t0, t1)]:
        return [d]
    mejor = max(tr, key=lambda x: x[1] - x[0], default=(0, 0))
    if mejor[1] - mejor[0] < 2.0:
        PERDIDOS.append((round(t0, 1), d["nombre"]))
        return []
    PERDIDOS.append((round(t0, 1), d["nombre"] + f" → queda {mejor[1] - mejor[0]:.1f} de {d['dur']:.1f} s"))
    if d.get("ver") and mejor[0] > t0 + .05:
        return [dict(d, en=round(mejor[0] + .15, 2), dur=round(mejor[1] - mejor[0] - .2, 2))]
    return [dict(d, dur=round(mejor[1] - t0 - .05, 2))]


CAMARA, FUNDIDO = {}, {}
_GRUPOS = (GANCHO, P15, P14, P13, P12, P11, P10, P9, P8, P7, P6, P5, P4, P3, P2, P1, CUENTAS, AVANCE, INVITA, CIERRE)
FX = TOMAS + [p for g in _GRUPOS for d in g for p in _recorta(d)] + CAPAS
ROTULOS, SFX, APOYOS, PISTAS, _k = [], {}, [], [], 0
for _d in FX:                       # golpes suaves bajo la voz (§R16): solo con archivo en sfx/
    if _d["nombre"].startswith("atlas sello"):
        PISTAS.append(dict(sfx="sello" if _k % 2 else "sello_a", en=round(_d["en"] + .25, 2), vol=.30)); _k += 1
    elif _d["nombre"].startswith("atlas letrero"):
        PISTAS.append(dict(sfx="cadena", en=round(_d["en"] + .1, 2), vol=.30))
    elif _d["nombre"].startswith("atlas subasta"):
        PISTAS.append(dict(sfx="moneda" if _k % 2 else "moneda_a", en=round(_d["en"] + .45, 2), vol=.22)); _k += 1
PISTAS.append(dict(sfx="avance_costillas", de=_AV0, a=round(_AV0 + _AVD, 3), bucle=False, voz=True, vol=1.0))   # a nivel de voz; la OST calla ahí (musica_wow.py aparta)
PISTAS += [dict(sfx="wow_subir_nivel", en=T("Nos vemos en la próxima", k="cierre_3"), vol=.25)]
for _nm, (_t0, _t1) in ORD:
    _js = os.path.join(_D, "atlas", "render", _nm + "_sfx.json")
    if not os.path.exists(_js):
        continue
    for _t, _ruta, _v in _json.load(open(_js, encoding="utf-8")):
        _nom = f"{_nm}_{os.path.splitext(os.path.basename(_ruta))[0]}"
        _mp3 = os.path.join(_D, "sfx", _nom + ".mp3")
        if not os.path.exists(_mp3) and os.path.exists(_ruta):
            import subprocess as _sp
            _sp.run(["ffmpeg", "-v", "error", "-y", "-i", _ruta, "-ar", "44100", _mp3])
        if os.path.exists(_mp3):
            PISTAS.append(dict(sfx=_nom, en=round(_t0 + _t, 3), vol=round(_v * .5, 2)))
if _MALAS:
    raise SystemExit("efectos: no encuentro en la voz: " + "; ".join(f"«{a}» ({b})" for a, b in _MALAS))

if __name__ == "__main__":
    for x in PERDIDOS:
        print("tapado/recortado por Atlas:", *x)
    _v = sorted((d["en"], d["en"] + d["dur"], d["nombre"]) for g in _GRUPOS for d in g if "en" in d)
    for a, b in zip(_v, _v[1:]):
        if b[0] < a[1] - .1:
            print(f"a la vez {b[0]:.1f}: {a[2]} + {b[2]}")
    print(len(FX), "efectos ·", len(TOMAS), "tomas ·", len(CAPAS), "letreros de capa")
