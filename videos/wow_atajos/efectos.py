# -*- coding: utf-8 -*-
"""wow_atajos (31-dic-2026) · efectos. T("palabras", k=frase) = segundo absoluto de esas palabras en timeline.json (§R04.2);
sin timeline.json usa atlas/_tl_prov.json (solo para probar las anclas).
Animaciones NUEVAS (§R48, nucleo/mg_atajos.py): poste (título de cada puesto) · tachado (camino largo contra atajo) · giro (barco de un
solo sentido) · cruce (cuatro zonas) · salas (mazmorra desde arriba) · cadena (pasos) · cargas · muelles (la isla pasillo) · tarifa.
Las tomas Atlas (atlas/reparto.py) mandan en su hueco y traen escritas sus propias coordenadas."""
import json as _json
import os
import re
import unicodedata

from PIL import Image

import mg_atajos as J
import mg_atlas as A
import mg_ocultos as O
import mg_viaje as VJ
from fx_comun import *  # noqa: F401,F403
from fx_comun import _D, _fin, _fundido  # noqa: F401

S_VERDE, S_GRIS, S_ORO, S_ROJO = (36, 132, 48), (96, 96, 100), (176, 128, 30), (178, 30, 24)
_tj = os.path.join(_D, "timeline.json")
_TL = _json.load(open(_tj if os.path.exists(_tj) else os.path.join(_D, "atlas", "_tl_prov.json"), encoding="utf-8"))


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9ñ' ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


_PAL = [(_n(w["w"]), w["s"]) for e in _TL["escenas"] for f in e["frases"] for w in f["words"]]
F0 = {f["key"]: f["t0"] for e in _TL["escenas"] for f in e["frases"]}
F1 = {f["key"]: f["t1"] for e in _TL["escenas"] for f in e["frases"]}
E0 = {e["id"]: e.get("t0", e["frases"][0]["t0"]) for e in _TL["escenas"]}
E1 = {e["id"]: e.get("t1", e["frases"][-1]["t1"]) for e in _TL["escenas"]}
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
    sp = _iu.spec_from_file_location("reparto_atajos", r); m = _iu.module_from_spec(sp); sp.loader.exec_module(m)
    q = {n: (float(a), float(b)) for n, (a, b) in m.segundos().items()}
    lista = os.path.join(_D, "atlas", "tomas", "_lista.json")          # solo las tomas que Gavilán sí renderiza
    return {n: v for n, v in q.items() if n in _json.load(open(lista, encoding="utf-8"))} if os.path.exists(lista) else {}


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
    """pegatina del video como ícono (objeto entero; de los personajes, la cara)"""
    im = Image.open(F(clave)).convert("RGBA")
    if clave in ("scooty", "nogg", "sovik", "franclorn", "finoso", "theradras"):
        w, h = im.size; im = im.crop((int(w * .22), 0, int(w * .78), int(h * .42)))
    im.thumbnail((256, 256), Image.LANCZOS)
    k = Image.new("RGBA", (256, 256), (0, 0, 0, 0)); k.alpha_composite(im, ((256 - im.width) // 2, (256 - im.height) // 2))
    return k


def Z(n):
    """mapa M original de la zona"""
    r = os.path.normpath(os.path.join(_D, "..", "_kit_atlas3d", "mapas", "zonas4k", n + ".jpg"))
    r = r if os.path.exists(r) else os.path.join(_PEG_O, n + ".png")
    assert os.path.exists(r), r
    return r


_PEG_O = os.path.join(_D, "pegatinas", "_orig")


def sello(en, texto, xy=(1380, 330), dur=2.6, color=S_ROJO, giro=-8, tam=.9):
    return pz(en, dur, A.sello, "sello " + texto, xy=xy, texto=texto, color=color, giro=giro, tam=tam)


def dato(en, clave, texto, xy=(330, 850), dur=3.6):
    return pz(en, dur, VJ.renglon, "dato " + texto, xy=(xy[0] - 230, xy[1]), icono=ic(clave), texto=texto)


def obj(en, clave, texto, sub="", dur=4.2, xy=(1500, 440)):
    return pz(en, dur, VJ.premio, "pegatina " + clave, xy=xy, icono=ic(clave), texto=texto, sub=sub)


def titulo(n, clave, nombre, fac, dur=5.4, sub=""):
    return st(pz(E0[f"p{n}"] + .15, dur, J.poste, f"titulo N.º {n}", n=n, nombre=nombre, para=fac, sub=sub, icono=ic(clave)))


def br(en, a, sitio, coords, sub="", xy=(1420, 850), rumbo=35):
    return pz(en, a - en, O.brujula, "brujula " + sitio, sitio=sitio, coords=coords, sub=sub, xy=xy, rumbo=rumbo)


def cara(en, slug, nombre, dur=4.4, x=.80, y=.42, tam=430, **kw):
    kw.setdefault("marco", "polaroid"); kw.setdefault("estancia", "flota")
    return pv(round(en, 2), slug, nombre, dur=dur, x=x, y=y, tam=tam, **kw)


def cm(id_, de, a, x=.27, y=.34):
    return com(de, id_, dur=round(a - de, 2), x=x, y=y, tam=800)


def hasta(k, en, mas=.2):
    """segundos desde `en` hasta el final de la frase k"""
    return round(F1[k] + mas - en, 2)


# ================================================================== GANCHO
_g = T("doce atajos", k="gancho_3")
GANCHO = [
    obj(T("Hay una llave", k="gancho_1"), "llave_forja", "Media mazmorra menos", "pero hay que estar muerto", dur=T("Y hay un abalorio", k="gancho_1") - T("Hay una llave", k="gancho_1")),
    obj(T("Y hay un abalorio", k="gancho_1"), "gadgetzan", "Directo a Tanaris", "sin tocar un barco", dur=hasta("gancho_1", T("Y hay un abalorio", k="gancho_1"))),
    sello(_g, "12 ATAJOS", (960, 330), dur=3.0, color=S_ORO, giro=-4, tam=1.2),
    dato(T("Casi todos sirven", k="gancho_3"), "volador", "CASI TODOS, PARA LAS DOS FACCIONES", dur=3.0),
    dato(T("Y el primero", k="gancho_3"), "volador", "EL PRIMERO: HOY MISMO", (330, 740), dur=hasta("gancho_3", T("Y el primero", k="gancho_3"), .3)),
]
# ================================================================== N.º 12 · Volador frecuente
P12 = [
    titulo(12, "volador", "Volador frecuente", "ambas"),
    sello(T("no depende de tu clase", k="p12_0"), "CUALQUIER CLASE", (1360, 330), color=S_VERDE),
    pz(F0["p12_1"], F1["p12_1"] - F0["p12_1"] + .9, J.tarifa, "tarifa volador", icono=ic("volador"), rel=(T("la mitad", k="p12_1"), T("la montura vuela", k="p12_1"))),
    dato(T("La velocidad es", k="p12_2"), "volador", "LO QUE VALE ES LA VELOCIDAD", dur=3.4),
    obj(T("Lo tomas una vez", k="p12_3"), "volador", "Se toma una vez", "y funciona solo", dur=4.0),
    sello(T("cobra la mitad", k="p12_3"), "MEDIO SUELDO", (520, 330), dur=2.4, color=S_ORO),
]
# ================================================================== N.º 11 · el brujo
P11 = [
    titulo(11, "invocacion", "El brujo", "ambas"),
    cara(T("unas piedras de encuentro", k="p11_1"), "piedra_encuentro", "Piedra de encuentro", dur=T("no invocan", k="p11_1") - T("unas piedras de encuentro", k="p11_1") + 2.6, x=.78, y=.46, tam=520),
    sello(T("no invocan", k="p11_1"), "DE ADORNO", (1500, 700), dur=2.6),
    pz(F0["p11_2"], hasta("p11_2", F0["p11_2"], .4), J.cadena, "cadena brujo", titulo="LA INVOCACIÓN", pasos=((ic("invocacion"), "Un brujo", "NIVEL 20 O MÁS"), (ic("fragmento"), "Un fragmento de alma", "SE GASTA"), (ic("grupo"), "Dos compañeros", "DAN CLIC AL PORTAL")),
       rel=(T("un brujo de nivel", k="p11_2"), T("un fragmento de alma", k="p11_2"), T("dos compañeros", k="p11_2"))),
    dato(T("Busca tres personas", k="p11_3"), "invocacion", "3 EN LA PUERTA, UNA ES BRUJO", dur=T("Los demás", k="p11_3") - T("Busca tres personas", k="p11_3")),
    sello(T("Los demás llegan", k="p11_3"), "LOS DEMÁS LLEGAN SOLOS", (1300, 330), dur=2.4, color=S_VERDE),
    cm("UgwAmZTqNw-0jynQJrx4AaABAg", F0["p11_4"], F1["p11_4"] + .1),
]
# ================================================================== N.º 10 · La Garganta de Fuego sin llave
P10 = [
    titulo(10, "llave_garganta", "Garganta de Fuego sin llave", "ambas"),
    obj(T("Y esa reja te pide", k="p10_1"), "llave_garganta", "Llave de la Garganta", "o Ganzúa 225", dur=hasta("p10_1", T("Y esa reja te pide", k="p10_1"))),
    br(T("En las Tierras", k="p10_2"), F1["p10_2"] + .1, "Tierras Inhóspitas", "1, 62", "borde oeste, al sur de Kargath", rumbo=270),
    sello(T("Sin llave", k="p10_3"), "SIN LLAVE", (1380, 330), dur=2.6, color=S_VERDE),
    dato(T("Sirve para las dos", k="p10_4"), "llave_garganta", "SIRVE PARA LAS DOS FACCIONES", dur=3.4),
]
# ================================================================== N.º 9 · el barco de un solo sentido
P9 = [
    titulo(9, "mapa", "El barco de un solo sentido", "alianza"),
    cm("Ugya-OlKRZraoTMHN2t4AaABAg", T("Jorge nos reclamó", k="p9_0"), T("y lo arreglamos", k="p9_1") - .05, x=.70),
    sello(T("solo para la Alianza", k="p9_1"), "SOLO ALIANZA", (1380, 330), dur=2.6, color=(30, 84, 170)),
    pz(F0["p9_2"], hasta("p9_2", F0["p9_2"], .3), J.giro, "giro barco", puertos=("Menethil", "Costasur", "Auberdine"), subs=("Humedales", "Trabalomas", "Kalimdor"),
       reves=T("Nunca al revés", k="p9_2") - F0["p9_2"], rel=(T("Menethil", k="p9_2"), T("Costasur", k="p9_2"), T("Auberdine", k="p9_2"), T("regresa a Menethil", k="p9_2"))),
    pz(F0["p9_3"], T("Pero de Costasur", k="p9_3") - F0["p9_3"], J.tachado, "tachado menethil", de="Menethil", a_="Costasur", largo=("Los Humedales", "Tierras Altas de Arathi"), corto="UNA PARADA EN BARCO", titulo="DE MENETHIL A COSTASUR",
       rel=(F0["p9_3"] + .2, T("te ahorras cruzar", k="p9_3"), T("una sola parada", k="p9_3"))),
    sello(T("no hay regreso directo", k="p9_3"), "SIN REGRESO DIRECTO", (1320, 330), dur=2.8),
    dato(T("mira hacia dónde", k="p9_4"), "mapa", "MIRA HACIA DÓNDE GIRA EL BARCO", dur=3.6),
]
# ================================================================== N.º 8 · los Claros del Río
P8 = [
    titulo(8, "claros", "Los Claros del Río", "ambas"),
    cara(T("una zona para hacer", k="p8_0"), "claros_plaza", "Claros del Río", dur=hasta("p8_0", T("una zona para hacer", k="p8_0")), x=.76, tam=620),
    pz(F0["p8_1"], hasta("p8_1", F0["p8_1"], .5), J.cruce, "cruce claros", centro=("Claros del Río", Z("riverlands_wiki")),
       zonas=(("Montañas Crestagrana", Z("crestagrana")), ("Tierras Inhóspitas", Z("inhospitas")), ("Pantano de las Penas", Z("pantano")), ("Estepas Ardientes", Z("estepas"))),
       rel=(T("Las Montañas", k="p8_1"), T("las Tierras", k="p8_1"), T("el Pantano", k="p8_1"), T("y las Estepas", k="p8_1"))),
    dato(T("hay un barco", k="p8_2"), "claros", "BARCO DESDE TANARIS", dur=3.4),
    cara(T("bajas en medio", k="p8_2"), "claros", "Claros del Río", dur=hasta("p8_2", T("bajas en medio", k="p8_2")), x=.22, tam=600),
    pz(F0["p8_3"], hasta("p8_3", F0["p8_3"], .4), J.tachado, "tachado montana", de="Tierras Inhóspitas", a_="Crestagrana", largo=("Rodear media montaña",), corto="ATRAVESAR EL RÍO", titulo="DE UNA ZONA A OTRA",
       rel=(F0["p8_3"] + .15, T("Ahora", -.3, k="p8_3"), T("Ahora", k="p8_3"))),
    cm("UgxY42JikVnQKprZMkJ4AaABAg", F0["p8_4"], F1["p8_4"] + .1),
]
# ================================================================== N.º 7 · Llave de taller
P7 = [
    titulo(7, "llave_taller", "Llave de taller", "ambas"),
    cara(T("el Electrocutor", k="p7_1"), "electrocutor", "Electrocutor 6000", dur=T("Cae", k="p7_1") - T("el Electrocutor", k="p7_1") + 1.2, x=.76, y=.44, tam=560),
    dato(T("dos de cada tres", -.3, k="p7_1"), "llave_taller", "CAE 2 DE CADA 3 VECES", dur=2.8),
    pz(F0["p7_2"], hasta("p7_2", F0["p7_2"], .4), J.salas, "salas gnomeregan", titulo="GNOMEREGAN", llave=ic("llave_taller"),
       rel=(T("abres la puerta", k="p7_2"), T("Te saltas", k="p7_2"), T("Te saltas", 2.4, k="p7_2"))),
    dato(T("entran todos", k="p7_3"), "llave_taller", "CON UNA LLAVE ENTRAN TODOS", dur=3.4),
    sello(T("alguien trae llave", k="p7_3"), "¿ALGUIEN TRAE LLAVE?", (1300, 330), dur=2.8, color=S_ORO),
    sello(T("el recorrido completo", k="p7_4"), "LA PRIMERA, COMPLETA", (1300, 330), dur=2.6),
]
# ================================================================== N.º 6 · Llave de Forjatiniebla
P6 = [
    titulo(6, "llave_forja", "Llave de Forjatiniebla", "ambas"),
    cara(T("Franclorn Forjador", k="p6_1"), "franclorn_c", "Franclorn Forjador", dur=hasta("p6_1", T("Franclorn Forjador", k="p6_1"), 0), x=.76, y=.44, tam=600),
    sello(T("no te dice nada", k="p6_1"), "¿VIVO? NI TE MIRA", (560, 330), dur=2.2, color=S_GRIS),
    dato(T("Tienes que morirte", k="p6_2"), "llave_forja", "MUÉRETE CERCA Y VUELVE EN ESPÍRITU", dur=3.8),
    pz(F0["p6_3"], T("Con ella abres", k="p6_3") - F0["p6_3"], J.cadena, "cadena forja", titulo="LO QUE TE PIDE", pasos=((ic("finoso"), "Finoso Virunegro", "ELIMÍNALO"), (ic("ferrovil"), "Ferrovil", "EL MARTILLO"), (ic("llave_forja"), "La llave", "PARA SIEMPRE")),
       rel=(T("Finoso", k="p6_3"), T("un martillo", k="p6_3"), T("A cambio", k="p6_3"))),
    pz(T("Con ella abres", k="p6_3"), hasta("p6_3", T("Con ella abres", k="p6_3"), .5), J.salas, "salas forja", titulo="PROFUNDIDADES DE ROCA NEGRA", llave=ic("llave_forja"), atras="PUERTAS ABIERTAS", puerta=4,
       rel=(T("abres las puertas", k="p6_3"), T("abres las puertas", .8, k="p6_3"), T("media mazmorra", k="p6_3"))),
    cm("UgwMWrnqjFFZCsUW3bB4AaABAg", F0["p6_4"], T("Y sáltate", k="p6_5") - .05),
    sello(T("se usa una sola vez", -.2, k="p6_5"), "MODO EXTREMO: 1 USO", (1300, 330), dur=2.8),
]
# ================================================================== N.º 5 · Cetro de Celebras
P5 = [
    titulo(5, "cetro", "Cetro de Celebras", "ambas"),
    cara(T("la princesa Theradras", -.6, k="p5_1"), "theradras_c", "Princesa Theradras", dur=3.4, x=.76, y=.44, tam=600),
    pz(F0["p5_2"], T("Luego ayudas", k="p5_2") - F0["p5_2"], J.cadena, "cadena cetro", titulo="DOS PIEZAS", pasos=((ic("vara"), "Vara de Celebras", "EN MARAUDON"), (ic("diamante"), "Diamante de Celebras", "EN MARAUDON")), rel=(T("la vara", k="p5_2"), T("el diamante", k="p5_2"))),
    cara(T("Luego ayudas", k="p5_2"), "celebras", "Celebras el Redimido", dur=hasta("p5_2", T("Luego ayudas", k="p5_2")), x=.24, y=.44, tam=560),
    obj(T("y te lo quedas", -.3, k="p5_2"), "cetro", "Cetro de Celebras", "te lo quedas", dur=2.2),
    pz(F0["p5_3"], hasta("p5_3", F0["p5_3"], .4), J.salas, "salas maraudon", titulo="MARAUDON", llave=ic("cetro"), atras="PORTAL DEL CETRO", jefe="Princesa Theradras", puerta=5, modo="portal",
       rel=(T("abres un portal", k="p5_3"), T("Del otro lado", k="p5_3"), T("Del otro lado", 1.2, k="p5_3"))),
    dato(T("el grupo entero", -.5, k="p5_4"), "cetro", "PASA EL GRUPO ENTERO", dur=3.2),
    sello(T("El grupo lo busca", k="p5_4"), "EL MÁS BUSCADO", (1360, 330), dur=2.4, color=S_ORO),
]
# ================================================================== N.º 4 · Transpondedor goblin
P4 = [
    titulo(4, "transpondedor", "Transpondedor goblin", "horda"),
    pz(F0["p4_1"], hasta("p4_1", F0["p4_1"], .3), J.tachado, "tachado orco", de="Bahía del Botín", a_="Gnomeregan", largo=("Cruzar tierra de enanos",), corto="UN SALTO", titulo="PARA UN ORCO",
       rel=(F0["p4_1"] + .1, T("con cara de turista", k="p4_1"), T("con cara de turista", .5, k="p4_1"))),
    dato(T("nivel veinticinco", -.4, k="p4_2"), "nogg", "DESDE EL NIVEL 25", (330, 230), dur=3.0),
    br(T("Habla con Nogg", k="p4_2"), T("Con tenerla", k="p4_2"), "Orgrimmar", "76, 25", "Nogg y Sovik", xy=(480, 850)),
    cara(T("Habla con Nogg", k="p4_2"), "nogg_c", "Nogg", dur=T("No hace falta", k="p4_2") - T("Habla con Nogg", k="p4_2"), x=.78, tam=520),
    sello(T("No hace falta", k="p4_2"), "ACEPTA LA MISIÓN Y YA", (1300, 330), dur=2.8, color=S_VERDE),
    pz(F0["p4_3"], hasta("p4_3", F0["p4_3"], .4), J.cadena, "cadena goblin", titulo="DE GOBLIN EN GOBLIN", pasos=((ic("sovik"), "Sovik", "ORGRIMMAR 76, 25"), (ic("scooty"), "Scooty", "BAHÍA DEL BOTÍN 27, 77"), (ic("transpondedor"), "El aparato", "ES TUYO")),
       rel=(T("Sovik", k="p4_3"), T("con Scooty", k="p4_3"), T("Y Scooty", k="p4_3"))),
    sello(T("cada quien", k="p4_4"), "UNO POR PERSONA", (1360, 330), dur=2.8),
    dato(T("no te pide", k="p4_5"), "transpondedor", "NO HAY QUE SER INGENIERO", dur=3.2),
]
# ================================================================== N.º 3 · los abalorios
P3 = [
    titulo(3, "gadgetzan", "Teletransportes de ingeniero", "ambas", sub="Nivel 55 · cualquier clase"),
    sello(T("nuevo de Forever", -.2, k="p3_0"), "NUEVO", (1420, 330), dur=2.2, color=S_VERDE),
    sello(T("cualquiera", k="p3_1"), "PARA CUALQUIERA", (1360, 330), dur=2.4, color=S_VERDE),
    obj(T("Transportador", k="p3_2"), "gadgetzan", "Transportador de campo para tontos", "a Gadgetzan, Tanaris", dur=T("El otro", k="p3_2") - T("Transportador", k="p3_2"), xy=(480, 440)),
    obj(T("El otro", k="p3_2"), "vista_eterna", "Desgarrador de emergencia", "a Vista Eterna, Cuna del Invierno", dur=T("Sí, el primero", k="p3_2") - T("El otro", k="p3_2")),
    sello(T("de nada", -.2, k="p3_2"), "DE NADA", (1420, 330), dur=2.2, color=S_ORO),
    pz(T("Tienen tres cargas", k="p3_3"), T("Úsalos", k="p3_3") - T("Tienen tres cargas", k="p3_3") + .1, J.cargas, "cargas abalorio", icono=ic("gadgetzan"), nombre="Tres cargas y a descansar", rel=(T("tres cargas", k="p3_3"), T("cuatro horas", k="p3_3"))),
    dato(T("Úsalos", k="p3_3"), "hogar", "CUANDO YA GASTASTE LA PIEDRA DE HOGAR", dur=hasta("p3_3", T("Úsalos", k="p3_3"))),
    sello(T("veintitantos oros", k="p3_4"), "VEINTITANTOS OROS", (1340, 330), dur=2.6, color=S_ORO),
    cm("Ugy0J59oRjfWZKzP-uV4AaABAg", F0["p3_5"], T("Lo dijimos", k="p3_6")),
    sello(T("Este abalorio", k="p3_6"), "NIVEL 55", (1420, 330), dur=2.6),
    sello(T("Pero nunca sobra", k="p3_6"), "CINCUENTA Y CINCO", (1340, 330), dur=2.6, color=S_ORO),
]
# ================================================================== N.º 2 · el guardián fantasma
P2 = [
    titulo(2, "hogar", "El fantasma del Túmulo", "ambas", sub="Solo para espíritus"),
    sello(T("a otro muerto", -.3, k="p2_0"), "SOLO MUERTOS", (1400, 330), dur=2.0, color=S_GRIS),
    cara(T("son una banda", k="p2_1"), "tumulo", "Cavernas del Túmulo", dur=T("Una está", k="p2_1") - T("son una banda", k="p2_1") + .1, x=.76, tam=640),
    pz(T("Una está", k="p2_1"), hasta("p2_1", T("Una está", k="p2_1"), .4), J.cadena, "cadena entradas", titulo="DOS ENTRADAS", pasos=((ic("m_cuna"), "Cuna del Invierno", "AQUÍ ESTÁ EL FANTASMA"), (ic("m_hyjal"), "Monte Hyjal", "AQUÍ TE DEJA")), rel=(T("en Cuna", k="p2_1"), T("en el Monte", k="p2_1"))),
    dato(T("los espíritus", k="p2_2"), "hogar", "LOS ESPÍRITUS REGRESAN CORRIENDO", dur=3.2),
    pz(F0["p2_3"], hasta("p2_3", F0["p2_3"], .4), J.tachado, "tachado nieve", de="Cuna del Invierno", a_="Monte Hyjal", largo=("Cruzar la nieve",), corto="HABLA CON EL FANTASMA", titulo="SI YA ERES ESPÍRITU",
       rel=(F0["p2_3"] + .1, T("Sin cruzar", k="p2_3"), T("y te manda", k="p2_3"))),
    cara(T("Llegó en un parche", k="p2_4"), "tumulo_lago", "Cavernas del Túmulo", dur=3.6, x=.76, tam=600),
    sello(T("repartieron la comida", -.3, k="p2_4"), "SIN COMIDA", (1420, 330), dur=2.2),
]
# ================================================================== N.º 1 · el puente de Zephras
_mu = dict(izq=("Dalaran", "REINOS DEL ESTE", Z("alterac")), isla=("Isla Zephras", os.path.join(_PEG_O, "zephras_mapa.png")), der=("Mulgore", "KALIMDOR", Z("mulgore")))
P1 = [
    titulo(1, "valanaar", "El puente de Zephras", "ambas"),
    cara(T("los cielonatos", -.4, k="p1_1"), "cielonatos", "Cielonatos", dur=3.4, x=.76, tam=620),
    cara(T("Valanaar", k="p1_2"), "valanaar", "Valanaar", dur=T("El del muelle este", k="p1_2") - T("Valanaar", k="p1_2") + .1, x=.24, tam=600),
    br(T("El del muelle este", k="p1_2"), T("El del muelle oeste", k="p1_2") - .05, "Muelle este", "65.9, 83.5", "a Dalaran (Alterac 12.5, 51.8)", rumbo=90),
    br(T("El del muelle oeste", k="p1_2"), F1["p1_2"] + .3, "Muelle oeste", "57.9, 80.9", "a Mulgore (34.3, 25.8)", xy=(500, 850), rumbo=270),
    sello(T("Kalimdor", -.1, k="p1_3"), "OTRO CONTINENTE", (1340, 330), dur=2.6, color=S_ORO),
    pz(F0["p1_4"], F1["p1_5"] - F0["p1_4"] + .3, J.muelles, "muelles zephras", figura=ic("hogar"), regreso=T("en los dos sentidos", k="p1_5") - F0["p1_4"],
       rel=(F0["p1_4"] + .1, T("Bajas en la isla", k="p1_4"), T("Cruzas", k="p1_4"), T("Y el siguiente", k="p1_4")), **_mu),
    sello(T("Una advertencia", k="p1_6"), "OJO CON LOS GUARDIAS", (1300, 330), dur=3.0),
    dato(T("te bajas en Mulgore", k="p1_6"), "torre_zephras", "ALIANZA EN MULGORE: NO SALUDES", dur=3.6),
    cara(T("un pueblo a la mitad", k="p1_7"), "muelle", "Isla Zephras", dur=hasta("p1_7", T("un pueblo a la mitad", k="p1_7")), x=.76, tam=640),
]
# ================================================================== CIERRE
_c = [("un talento", "volador", "VOLADOR FRECUENTE"), ("un brujo", "invocacion", "EL BRUJO"), ("un barco testarudo", "mapa", "EL BARCO TESTARUDO"),
      ("dos llaves", "llave_taller", "DOS LLAVES"), ("dos fantasmas", "franclorn", "DOS FANTASMAS"), ("una isla", "valanaar", "LA ISLA PASILLO")]
CIERRE = [dato(T(f, k="cierre_0"), c, s, (330, 330 + 108 * i), dur=round(F1["cierre_0"] + .3 - T(f, k="cierre_0"), 2)) for i, (f, c, s) in enumerate(_c)] + [
    obj(T("que sea Volador", k="cierre_1"), "volador", "Si es uno: este", "trabaja desde hoy", dur=T("Y si te quedas", k="cierre_1") - T("que sea Volador", k="cierre_1"), xy=(480, 440)),
    cara(T("el camino de Zephras", -.4, k="cierre_1"), "valanaar", "Y si son dos: Zephras", dur=2.8, x=.76, tam=600),
    sello(T("Dime cuál", k="cierre_2"), "¿CUÁL NO CONOCÍAS?", (1300, 330), dur=3.0, color=S_ORO),
    sello(T("Los mejores", k="cierre_2"), "A LA PRÓXIMA LISTA", (1300, 330), dur=2.4, color=S_VERDE),
    sello(T("Suscríbete", k="cierre_3"), "SUSCRÍBETE", (960, 260), dur=2.6, color=S_ORO, giro=-4),
]
# ------------------------------------------------------------------ tomas Atlas (renderizadas)
TOMAS = []
for _i, (_nm, (_t0, _t1)) in enumerate(ORD):
    _e, _s = _fundido(_i)
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_D, "atlas", "render", _nm + ".mp4"), de=round(_t0 * 30) / 30, a=_fin(_i), desde=0.0,
                      entra=_e, sale=_s, nombre=f"toma 3D {_nm}"))
CAPAS = []                          # letreros sobre cada toma renderizada: siguen su ancla del 3D (capa2d.py ← atlas/tomas/_eventos2d.json)
if ORD and os.path.exists(os.path.join(_D, "capa2d.py")):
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
_GRUPOS = (GANCHO, P12, P11, P10, P9, P8, P7, P6, P5, P4, P3, P2, P1, CIERRE)
FX = TOMAS + [p for g in _GRUPOS for d in g for p in _recorta(d)] + CAPAS
ROTULOS, SFX, APOYOS, PISTAS, _k = [], {}, [], [], 0
_GOLPE = {"atlas sello": ("sello", .30), "atlas titulo": ("cadena", .30), "atlas brujula": ("mapa_abre", .24), "atlas tachado": ("mapa_abre", .24), "atlas cadena": ("papel", .26),
          "atlas cargas": ("reloj", .22), "atlas salas": ("caja", .28), "atlas tarifa": ("moneda", .24), "atlas muelles": ("mapa_abre", .26), "atlas cruce": ("caja", .26), "atlas giro": ("mapa_abre", .24)}
for _d in FX:                       # golpes suaves bajo la voz (§R16)
    for _p, (_s, _v) in _GOLPE.items():
        if _d["nombre"].startswith(_p):
            PISTAS.append(dict(sfx=_s, en=round(_d["en"] + .2, 2), vol=_v))
PISTAS.append(dict(sfx="pasos", en=T("Cruzas", k="p1_4"), vol=.26))
PISTAS.append(dict(sfx="wow_subir_nivel", en=T("Nos vemos en Azeroth", k="cierre_3"), vol=.25))
_NIV = _json.load(open(os.path.join(_D, "atlas", "sfx_niveles.json"), encoding="utf-8"))      # dB propios de cada archivo (1-ene)
def _vol_toma(ruta, v):             # ningún sonido de toma pasa de -23 dB (pasos, -26): la voz va a -12 y los efectos ≥ 7 dB debajo
    _n = os.path.splitext(os.path.basename(ruta))[0]
    return round(min(v * .42, 10 ** (((-26 if "paso" in _n else -23) - (2.5 if _nm == "P10B" else 0) - _NIV.get(_n, -12)) / 20)), 3)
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
            PISTAS.append(dict(sfx=_nom, en=round(_t0 + _t, 3), vol=_vol_toma(_ruta, _v)))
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
