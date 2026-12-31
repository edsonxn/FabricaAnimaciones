# -*- coding: utf-8 -*-
"""wow_premios_ocultos (31-dic-2026) · efectos. T("palabras", k=frase) = segundo absoluto de esas palabras en timeline.json (§R04.2).
Animaciones NUEVAS (§R48, nucleo/mg_ocultos.py): trampilla (título de cada puesto) · brujula (coordenadas) · nota (mensajes) · mitad
(reputación) · enfria (cuánto sirve y cuánto espera) · envio (robot) · compras (lista de Skonk) · paso (más rápido solo en su zona).
Las tomas Atlas (atlas/reparto.py) mandan en su hueco y traen escritas sus propias coordenadas."""
import json as _json
import os
import re
import unicodedata

from PIL import Image

import mg_atlas as A
import mg_ocultos as O
import mg_viaje as VJ
from fx_comun import *  # noqa: F401,F403
from fx_comun import _D, _fin, _fundido  # noqa: F401

S_VERDE, S_GRIS, S_ORO, S_ROJO = (36, 132, 48), (96, 96, 100), (176, 128, 30), (178, 30, 24)
_TL = _json.load(open(os.path.join(_D, "timeline.json"), encoding="utf-8"))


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
    import importlib.util as _iu
    r = os.path.join(_D, "atlas", "reparto.py")
    if not os.path.exists(r):
        return {}
    sp = _iu.spec_from_file_location("reparto_ocultos", r); m = _iu.module_from_spec(sp); sp.loader.exec_module(m)
    q = {n: (float(a), float(b)) for n, (a, b) in m.segundos().items()}
    lista = os.path.join(_D, "atlas", "tomas", "_lista.json")          # solo las tomas que Gavilán sí renderiza
    return {n: v for n, v in q.items() if n in _json.load(open(lista, encoding="utf-8"))} if os.path.exists(lista) else q


PLAN = _plan()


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



def ic(clave):
    """pegatina del video como ícono (objeto o personaje)"""
    im = Image.open(F(clave)).convert("RGBA")
    im.thumbnail((256, 256), Image.LANCZOS)
    k = Image.new("RGBA", (256, 256), (0, 0, 0, 0)); k.alpha_composite(im, ((256 - im.width) // 2, (256 - im.height) // 2))
    return k


def sello(en, texto, xy=(1380, 330), dur=2.6, color=S_ROJO, giro=-8, tam=.9):
    return pz(en, dur, A.sello, "sello " + texto, xy=xy, texto=texto, color=color, giro=giro, tam=tam)


def dato(en, clave, texto, xy=(330, 850), dur=3.6):
    return pz(en, dur, VJ.renglon, "dato " + texto, xy=(xy[0] - 230, xy[1]), icono=ic(clave), texto=texto)


def obj(en, clave, texto, sub="", dur=4.2, xy=(1500, 440)):
    return pz(en, dur, VJ.premio, "pegatina " + clave, xy=xy, icono=ic(clave), texto=texto, sub=sub)


def titulo(n, clave, nombre, nivel, fac, dur=5.4):
    return st(pz(E0[f"p{n}"] + .15, dur, O.trampilla, f"titulo N.º {n}", n=n, nombre=nombre, nivel=nivel, faccion=fac, icono=ic(clave)))


def br(en, a, sitio, coords, sub="", xy=(1420, 850), rumbo=35):
    return pz(en, a - en, O.brujula, "brujula " + sitio, sitio=sitio, coords=coords, sub=sub, xy=xy, rumbo=rumbo)


def cara(en, slug, nombre, dur=4.4, x=.80, y=.42, tam=430, **kw):
    return pv(round(en, 2), slug, nombre, dur=dur, x=x, y=y, tam=tam, **kw)


def cm(id_, de, a, x=.27, y=.34):
    return com(de, id_, dur=round(a - de, 2), x=x, y=y, tam=800)


# ================================================================== GANCHO
GANCHO = [
    obj(T("te da algo", k="gancho_0"), "simbolos", "Símbolos de viajante", "dejas mensajes a otros jugadores", dur=F1["gancho_0"] - T("te da algo", k="gancho_0") + .3),
    cara(T("un ogro", k="gancho_1"), "skonk", "Skonk", dur=3.4, x=.20),
    obj(T("una maza de fuego", k="gancho_1"), "shawarmagedon", "Shawarmagedón", "maza de fuego", dur=F1["gancho_1"] - T("una maza de fuego", k="gancho_1") + .3),
    st(sello(T("diez premios", k="gancho_3"), "10 PREMIOS", (1640, 170), dur=2.8, color=S_ORO, giro=-4)),
    st(sello(T("el lugar exacto", k="gancho_3"), "LUGAR EXACTO", (1000, 930), dur=2.8, color=S_VERDE, giro=-4)),
]
# ================================================================== N.º 10 · Silbato de lobo
P10 = [
    titulo(10, "silbato", "Silbato de lobo", 19, "ambas"),
    cara(T("Lo lleva", k="p10_1"), "aullanieblas", "Aullanieblas", dur=F1["p10_1"] - F0["p10_1"], x=.20),
    br(T("ronda el noroeste", -.6, k="p10_1"), F1["p10_1"] + .6, "Aullanieblas · Vallefresno", "25.8, 26.0", "ronda la zona", rumbo=-40),
    pz(F0["p10_4"], F1["p10_4"] - F0["p10_4"], O.enfria, "enfria silbato", rel=(T("cinco usos", k="p10_4"), T("media hora", k="p10_4")), icono=ic("silbato"),
       sirve=("TE PROTEGE", "10 min", 10), espera=("ESPERA", "30 min", 30), usos=5),
]
# ================================================================== N.º 9 · dos mascotas
P9 = [
    titulo(9, "huevo", "Dos mascotas olvidadas", 16, "ambas"),
    obj(T("un huevo tembloroso", k="p9_1"), "huevo", "Huevo tembloroso", "lo suelta Lord Condar: 1 de cada 5", dur=T("Lo suelta", k="p9_1") - T("un huevo tembloroso", k="p9_1") + .5),
    obj(F0["p9_3"] + .3, "prole_zancaalta", "Prole de zancaalta", "nueva de Forever", dur=T("La suelta", k="p9_3") - F0["p9_3"]),
    cm("UgyBJXjqj5l54Sgnw7t4AaABAg", F0["p9_5"], F1["p9_5"] + .1),
    sello(T("Tiene razón", k="p9_5"), "TIENE RAZÓN", (1400, 330), dur=2.2, color=S_VERDE),
]
# ================================================================== N.º 8 · Hoja suelta de Talaclaros
_t8 = T("Este sí es solo", k="p8_1")
P8 = [
    st(pz(T("Es la Hoja suelta", k="p8_2"), 5.2, O.trampilla, "titulo N.º 8", n=8, nombre="Hoja suelta de Talaclaros", nivel=5, faccion="horda", icono=ic("hoja_talaclaros"))),
    cm("UgzM79uxKwnHgMSS9u14AaABAg", F0["p8_0"] + .9, F1["p8_0"]),
    dato(T("seis eran", k="p8_0"), "silbato", "6 DE 10 ERAN PARA LAS DOS FACCIONES", (330, 760), dur=F1["p8_0"] - T("seis eran", k="p8_0")),
    dato(T("dos eran", k="p8_0"), "huevo", "2 DE 10, SOLO DE LA ALIANZA", (330, 880), dur=F1["p8_0"] - T("dos eran", k="p8_0")),
    sello(_t8, "SOLO PARA LA HORDA", (960, 330), dur=F1["p8_1"] - _t8 + .3),
    cara(T("el supervisor", -.2, k="p8_4"), "fizsprocket", "Supervisor Fizsprocket", dur=T("Juntas las páginas", k="p8_4") - T("el supervisor", k="p8_4"), x=.80),
    br(F0["p8_4"] + .2, T("Juntas las páginas", k="p8_4"), "Notas · mina de Mulgore", "58.7, 47.4 · 61.7, 47.2", "y 59.1, 46.5", xy=(500, 850)),
    cara(T("Morin Acechanubes", -.3, k="p8_4"), "morin", "Morin Acechanubes", dur=F1["p8_4"] - T("Morin Acechanubes", -.3, k="p8_4") + .3, x=.20),
    br(T("se las llevas", k="p8_4"), F1["p8_4"] + .3, "Morin Acechanubes · Mulgore", "52.6, 63.7"),
    cara(T("una trituradora", k="p8_5"), "trituradora", "Trituradora de élite · nivel 12", dur=4.6, x=.80, tam=460),
    sello(T("no vayas solo", k="p8_5"), "NO VAYAS SOLO", (520, 330), dur=2.2),
]
# ================================================================== N.º 7 · dos joyas que corren
P7 = [
    titulo(7, "anillo_pantano", "Dos joyas que te hacen correr", 34, "ambas"),
    cara(T("Drogoth", -.2, k="p7_2"), "drogoth", "Drogoth el Vagabundo", dur=4.6, x=.20),
    br(T("al noroeste", k="p7_2"), T("Y no se liga", k="p7_2"), "Drogoth · Marjal Revolcafango", "39-41, 16-22", "ocho puntos", rumbo=-40),
    dato(T("en la subasta", -.8, k="p7_2"), "anillo_pantano", "TAMBIÉN EN LA SUBASTA", dur=2.4),
    pz(F0["p7_3"] + .1, F1["p7_3"] - F0["p7_3"], O.paso, "paso Hyjal", zona="MONTE HYJAL", mas="+4 %", icono=ic("collar_oxidaullido"), entra=T("un cuatro por ciento", k="p7_3") - F0["p7_3"], sale=F1["p7_3"] - F0["p7_3"] - 1.8),
    cm("Ugxv67r_W7AeUhX0ClZ4AaABAg", T("Boxeur nos escribió", -.2, k="p7_5"), F1["p7_5"] + .1),
    sello(T("cuarenta y ocho", -.3, k="p7_5"), "ÉL SOLO", (1420, 330), dur=2.4, color=S_ORO),
    dato(T("Al lobo", k="p7_6"), "collar_oxidaullido", "EL LOBO YA ESTÁ AVISADO", dur=3.0),
]
# ================================================================== N.º 6 · Pichel de Bael'dun
P6 = [
    titulo(6, "pichel", "Pichel de Bael'dun", 22, "horda"),
    cara(F0["p6_1"] + .2, "malgin", "Malgin Cebadiz", dur=T("Su puesto", k="p6_1") - F0["p6_1"] + .3, x=.20),
    br(T("Bael Modan", k="p6_1"), F1["p6_1"] - .2, "Malgin Cebadiz · Los Baldíos", "49.6, 84.3", rumbo=170),
    sello(T("un enemigo raro", k="p6_2"), "HORDA: ENEMIGO", (520, 330), dur=3.4),
    sello(T("el señor que vende", k="p6_2"), "ALIANZA: CANTINERO", (1380, 330), dur=2.6, color=S_VERDE, giro=6),
    obj(T("la jarra", k="p6_3"), "pichel", "Pichel de Bael'dun", "1 de cada 5 veces", dur=4.0),
    dato(T("búscala en la subasta", k="p6_3"), "pichel", "ALIANZA: EN LA SUBASTA, MENOS DE 1 ORO", dur=F1["p6_3"] - T("búscala en la subasta", k="p6_3") + .2),
    sello(T("a tu sanador", -.1, k="p6_4"), "PARA TU SANADOR", (1380, 330), dur=2.8, color=S_ORO),
]
# ================================================================== N.º 5 · Hoja propulsora oxidada
P5 = [
    titulo(5, "helice", "Hoja propulsora oxidada", 54, "alianza"),
    cara(T("Fenwick", -.2, k="p5_3"), "fenwick", "Fenwick Togglespring", dur=4.8, x=.20),
    br(T("sigue colgado", k="p5_3"), F1["p5_3"] + .2, "Fenwick · Monte Hyjal", "25.3, 76.2", rumbo=-90),
    br(T("en una mochila", k="p5_4"), T("La abres", k="p5_4") + 1.4, "Mochila entre los arbustos", "25.5, 74.6", rumbo=0),
    obj(T("la espada unos guantes", -.2, k="p5_4"), "helice", "Eliges uno", "espada, guantes o pantalones", dur=F1["p5_4"] - T("la espada unos guantes", k="p5_4") + .3),
    pz(F0["p5_5"], F1["p5_5"] - F0["p5_5"] + .2, O.enfria, "enfria helice", rel=(F0["p5_5"] + .5, T("quince minutos", k="p5_5")), icono=ic("helice"), sirve=("CAES DESPACIO", "15 s", .25), espera=("ESPERA", "15 min", 15)),
]
# ================================================================== N.º 4 · Lazo infernal
P4 = [
    titulo(4, "lazo", "Lazo infernal", 50, "ambas"),
    dato(T("cuarenta y cinco", k="p4_1"), "lazo", "LA CADENA EMPIEZA EN EL 45", (330, 750), dur=F1["p4_1"] - T("cuarenta y cinco", k="p4_1")),
    dato(T("hasta el cincuenta", k="p4_1"), "lazo", "TE LO PONES EN EL 50", (330, 870), dur=F1["p4_1"] - T("hasta el cincuenta", k="p4_1")),
    br(T("un grabado", k="p4_2"), T("te manda", k="p4_2"), "Grabado · La Garganta de Fuego", "14.5, 36.3", rumbo=-70),
    cara(T("la maga sangrienta", -.2, k="p4_2"), "lynnore", "Maga sangrienta Lynnore", dur=F1["p4_2"] - T("la maga sangrienta", k="p4_2") + .5, x=.20),
    br(T("Tierras Devastadas", k="p4_2"), F1["p4_2"] + .4, "Lynnore · Tierras Devastadas", "50.7, 14.3", rumbo=0),
    obj(T("cinco eslabones", k="p4_3"), "eslabon", "5 eslabones infernales", "Tierras Devastadas 39.3, 32.0", dur=3.0, xy=(420, 440)),
    cara(T("Calefactus", k="p4_3"), "calefactus", "Calefactus · élite 50", dur=5.0, x=.80, tam=460),
    br(T("se pasa el día", k="p4_3"), F1["p4_3"], "Calefactus (camina)", "47.1, 35.1 → 45.3, 35.3", xy=(520, 850)),
    sello(T("tres misiones", k="p4_4"), "3 MISIONES", (1380, 330), dur=2.4, color=S_ORO),
    cm("Ugwoa8iAzAPDNtIaNFV4AaABAg", F0["p4_5"], F1["p4_5"] + .1),
]
# ================================================================== N.º 3 · Shawarmagedón
P3 = [
    titulo(3, "shawarmagedon", "Shawarmagedón", 32, "ambas"),
    dato(T("siete puntos", k="p3_1"), "shawarmagedon", "+7 DE FUEGO POR GOLPE · 30 SEGUNDOS", dur=3.6),
    sello(T("huele a cena", k="p3_1"), "HUELE A CENA", (1380, 330), dur=1.8, color=S_ORO),
    obj(T("una receta ilegible", k="p3_2"), "receta", "Receta ilegible", "la sueltan los ogros Puño de Roca", dur=F1["p3_2"] - T("una receta ilegible", k="p3_2") + .2),
    cara(T("Skonk", k="p3_3"), "skonk", "Skonk, chef principiante", dur=5.0, x=.20),
    br(T("al final de un sendero", k="p3_3"), F1["p3_3"] - .1, "Skonk · Tierras Altas de Arathi", "57.6, 74.6", rumbo=150),
    pz(F0["p3_4"] + .1, F1["p3_4"] - F0["p3_4"] + .3, O.compras, "compras Skonk", rel=(T("un anca", k="p3_4"), T("una mezcla", k="p3_4")), titulo="COMPRAS PARA LA CENA",
       renglones=[(ic("anca_grifo"), "anca de grifo salvaje", "TRABALOMAS · 79.1, 33.3"), (ic("especias"), "mezcla de especias", "BARRIL · ARATHI 21.5, 84.0")]),
    sello(T("se te echa encima", k="p3_5"), "¡LA CENA ERES TÚ!", (1360, 330), dur=2.6),
    obj(T("te paga", -.8, k="p3_5"), "shawarmagedon", "Shawarmagedón", "tu paga", dur=2.2, xy=(420, 440)),
    cm("UgwFMtQ_u9-zCOvVKEx4AaABAg", F0["p3_6"] + .3, F1["p3_7"] - 4.4),
    sello(T("al menos termina", -.2, k="p3_7"), "SKONK SÍ TERMINA", (1340, 330), dur=2.2, color=S_VERDE),
]
# ================================================================== N.º 2 · la tienda goblin
P2 = [
    titulo(2, "localizador", "Localizador de sacerdote", 50, "ambas"),
    dato(T("cada cinco minutos", k="p2_1"), "localizador", "CURA 15 S · CADA 5 MINUTOS", dur=3.4),
    cara(F0["p2_2"] + .2, "zippie", "Zippie Pernochispa", dur=4.6, x=.20),
    br(T("Vista Eterna", k="p2_2"), F1["p2_2"] - 1.4, "Zippie · Cuna del Invierno", "61.4, 38.6", rumbo=40),
    dato(T("siete oros", k="p2_2"), "localizador", "PRECIO: UNOS 7 ORO 50 PLATA", dur=2.4),
    sello(T("reputación Honorable", k="p2_3"), "PIDE HONORABLE", (1360, 330), dur=3.2),
    pz(F0["p2_4"], F1["p2_4"] - F0["p2_4"] + .4, O.mitad, "mitad Vista Eterna", rel=(T("Bahía del Botín", k="p2_4"), T("Gadgetzan", k="p2_4"), T("Trinquete", k="p2_4"), T("Vista Eterna", k="p2_4"))),
    sello(T("siete mil muertes", k="p2_5"), "7 000 MUERTES", (1360, 330), dur=2.8),
    dato(T("las misiones goblin", k="p2_5"), "localizador", "MEJOR: LAS MISIONES GOBLIN", dur=3.4),
    pz(T("Robot de entregas", -.2, k="p2_6"), F1["p2_6"] - T("Robot de entregas", k="p2_6") + .3, O.envio, "envio robot", icono=ic("robot"), marca=T("cuatrocientos sesenta", k="p2_6") - T("Robot de entregas", -.2, k="p2_6"), corto="EN LA NIEVE, LA MITAD DE GOLPES"),
    sello(T("uno de los dos", k="p2_7"), "SOLO UNO DE LOS DOS", (1330, 330), dur=2.8, color=S_ORO),
]
# ================================================================== N.º 1 · Símbolos de viajante
P1 = [
    titulo(1, "simbolos", "Símbolos de viajante", 48, "ambas"),
    pz(T("eliges un mensaje", k="p1_0"), F1["p1_1"] - T("eliges un mensaje", k="p1_0"), O.nota, "nota mensajes", simbolo=ic("simbolos"),
       opciones=("Trampa mortal", "Secreto cerca", "Buen sitio para acampar", "(o una mentira)"),
       rel=(T("una trampa mortal", k="p1_1"), T("un secreto cerca", k="p1_1"), T("un buen sitio", k="p1_1"), T("puedes mentir", k="p1_1"))),
    br(T("Está en Profundidades", k="p1_2"), F1["p1_2"] + .2, "Profundidades de Roca Negra", "cerca del Anillo de la Ley", "el puente sobre la lava"),
    sello(T("lado izquierdo", k="p1_3"), "LADO IZQUIERDO", (520, 330), dur=2.4, color=S_VERDE),
    sello(T("la vida llena", k="p1_3"), "VIDA LLENA", (1380, 330), dur=2.6),
    cara(T("un viajero", k="p1_4"), "viajero", "El viajero", dur=4.4, x=.20),
    dato(T("tres huecos", k="p1_4"), "simbolos", "3 HUECOS LIBRES EN LA BOLSA", dur=3.2),
    obj(F0["p1_5"], "simbolos", "Símbolos de viajante", "", dur=T("una camisa", k="p1_5") - F0["p1_5"], xy=(420, 440)),
    obj(T("una camisa", k="p1_5"), "camisa", "Una camisa", "te gira hacia tu objetivo", dur=F1["p1_5"] - T("una camisa", k="p1_5") + .2),
    sello(T("avisa a tu grupo", k="p1_6"), "AVISA ANTES DE SALTAR", (1320, 330), dur=2.8, color=S_ORO),
    cm("UgwhQLqeKk6cUerfJn54AaABAg", F0["p1_7"], F1["p1_8"] + .1),
    obj(T("El número uno es", k="p1_9"), "simbolos", "Para Miguel", "y para su nieto", dur=5.0),
]
# ================================================================== CIERRE
CIERRE = [
    dato(F0["cierre_0"] + .05, "silbato", "UN SILBATO", (330, 560), dur=F1["cierre_0"] - F0["cierre_0"]),
    dato(T("un ogro cocinero", k="cierre_0"), "skonk", "UN OGRO COCINERO", (330, 670), dur=F1["cierre_0"] - T("un ogro cocinero", k="cierre_0")),
    dato(T("un sacerdote", k="cierre_0"), "localizador", "UN SACERDOTE EN PARACAÍDAS", (330, 780), dur=F1["cierre_0"] - T("un sacerdote", k="cierre_0")),
    dato(T("una nota debajo", k="cierre_0"), "simbolos", "UNA NOTA BAJO UN PUENTE", (330, 890), dur=F1["cierre_0"] - T("una nota debajo", k="cierre_0")),
    sello(T("una corrección mía", k="cierre_1"), "CORRECCIÓN", (1380, 330), dur=2.6),
    sello(T("Ya lo resolvieron", k="cierre_1"), "RESUELTO: 5 JUGADORES", (1310, 330), dur=4.0, color=S_VERDE),
    cm("Ugy_11G3ke9kKdm28FZ4AaABAg", F0["cierre_2"], F1["cierre_2"] + .1),
    pz(F0["cierre_3"], F1["cierre_3"] - F0["cierre_3"] + .3, O.nota, "nota tu mensaje", simbolo=ic("simbolos"), titulo="¿QUÉ DEJARÍAS TÚ?", opciones=("Escríbelo en los comentarios",), rel=(T("qué mensaje", k="cierre_3"),)),
    sello(T("suscríbete", k="cierre_4"), "SUSCRÍBETE", (960, 260), dur=3.0, color=S_ORO, giro=-4),
]
# ------------------------------------------------------------------ tomas Atlas (renderizadas)
TOMAS = []
for _i, (_nm, (_t0, _t1)) in enumerate(ORD):
    _e, _s = _fundido(_i)
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_D, "atlas", "render", _nm + ".mp4"), de=round(_t0 * 30) / 30, a=_fin(_i), desde=0.0,
                      entra=_e, sale=_s, nombre=f"toma 3D {_nm}"))
CAPAS = []                          # letreros sobre cada toma renderizada: siguen su ancla del 3D (capa2d.py ← atlas/tomas/_eventos2d.json)
import capa2d as _C2
CAPAS = [d for _nm, (_t0, _t1) in ORD for d in _C2.fx(_nm, _t0, _t1, os.path.join(_D, "atlas", "render", _nm + ".anclas.json"))]
_HUECOS = sorted([(t["de"], t["a"]) for t in TOMAS] + [v for k, v in PLAN.items() if k not in HAY])
_TOM = {id(d) for d in TOMAS}
PERDIDOS = []                       # MG que el Atlas tapa: se listan al correr `python efectos.py`


def _recorta(d):
    if id(d) in _TOM or d.get("sobre_toma"):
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
_GRUPOS = (GANCHO, P10, P9, P8, P7, P6, P5, P4, P3, P2, P1, CIERRE)
FX = TOMAS + [p for g in _GRUPOS for d in g for p in _recorta(d)] + CAPAS
ROTULOS, SFX, APOYOS, PISTAS, _k = [], {}, [], [], 0
_GOLPE = {"atlas sello": ("sello", .30), "atlas titulo": ("cadena", .30), "atlas brujula": ("mapa_abre", .24), "atlas nota": ("papel", .26), "atlas compras": ("papel", .26),
          "atlas enfria": ("reloj", .22), "atlas envio": ("caja", .28), "atlas mitad": ("moneda", .24), "atlas paso": ("pasos", .22)}
for _d in FX:                       # golpes suaves bajo la voz (§R16)
    for _p, (_s, _v) in _GOLPE.items():
        if _d["nombre"].startswith(_p):
            PISTAS.append(dict(sfx=_s, en=round(_d["en"] + .2, 2), vol=_v))
PISTAS.append(dict(sfx="wow_subir_nivel", en=T("Nos vemos en la próxima", k="cierre_5"), vol=.25))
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
    print(len(FX), "efectos ·", len(TOMAS), "tomas")
