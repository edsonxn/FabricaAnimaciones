# -*- coding: utf-8 -*-
"""wow_mazmorras_secretos (1-ene-2027) · efectos. T("palabras", k=frase) = segundo absoluto de esas palabras en timeline.json (§R04.2).
Animaciones NUEVAS (§R48, nucleo/mg_mazmorras.py): portón (título) · muro que se abre · doce puertas · planta · copias · junta · pasillo · libro · repisa · estatuas · etiqueta.
Las tomas Atlas (atlas/tomas/_lista.json) mandan en su hueco: gancho, p19, p17, p14, p13 y p8; lo de aquí es su respaldo.
Identidad de cada pegatina: pegatinas/_creditos.json. Lo que solo existe en Forever (Lyn, Connery, El interrogador, Viktor, Tunk, la planta) NO tiene retrato: va en el CLIP."""
import json as _json
import os
import re
import unicodedata

from PIL import Image

import mg_mazmorras as Z
import mg_atlas as A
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


PLAN = {}
_l = os.path.join(_D, "atlas", "tomas", "_lista.json")
if os.path.exists(_l):
    PLAN = {n: tuple(map(float, v)) for n, v in _json.load(open(_l, encoding="utf-8")).items()}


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


def hasta(k, en, mas=.2): return round(F1[k] + mas - en, 2)


def titulo(n, clave, nombre, sub, dur=5.4):
    d = pz(E0[f"p{n}"] + .15, dur, Z.porton, f"titulo N.º {n}", n=n, nombre=nombre, sub=sub, icono=Image.open(F(clave)).convert("RGBA") if clave else None)
    d["sobre_toma"] = True
    return d


def sello(en, texto, xy=(1400, 300), dur=2.6, color=S_ROJO, giro=-6, tam=1.2): return pz(en, dur, A.sello, "sello " + texto, xy=xy, texto=texto, color=color, giro=giro, tam=tam)


def eti(en, clave, texto, xy=(560, 890), dur=3.6): return pz(en, dur, Z.etiqueta, "etiqueta " + texto, xy=xy, icono=F(clave) if clave else None, texto=texto)


def cara(en, slug, nombre, dur=4.4, x=.80, y=.42, tam=560, **kw):
    kw.setdefault("marco", "polaroid"); kw.setdefault("estancia", "flota")
    return pv(round(en, 2), slug, nombre, dur=round(dur, 2), x=x, y=y, tam=tam, **kw)


def cm(id_, de, a, x=.27, y=.34): return com(de, id_, dur=round(a - de, 2), x=x, y=y, tam=800)


def q(frag, k, off=0.0): return T(frag, off, k=k)


# ================================================================== GANCHO (respaldo de la toma 3D)
GANCHO = [
    eti(q("hay un libro", "gancho_0"), "tomo", "UN LIBRO SOBRE UNA MESA", dur=3.4),
    sello(q("luego lo borran", "gancho_0"), "BORRADO", dur=2.4),
    sello(q("abre un jefe", "gancho_1"), "ABRE UN JEFE", (960, 330), color=S_ORO, giro=-4, tam=1.355, dur=2.8),
    eti(q("Ocho niveles", "gancho_1"), "tomo", "EN OTRA MAZMORRA, 8 NIVELES DESPUÉS", dur=hasta("gancho_1", q("Ocho niveles", "gancho_1"))),
    sello(q("Veinte mazmorras", "gancho_2"), "20 MAZMORRAS", (960, 330), color=S_ORO, giro=-4, tam=1.5, dur=3.0),
    eti(q("El del libro", "gancho_2"), "tomo", "EL DEL LIBRO ES EL N.º 1", dur=hasta("gancho_2", q("El del libro", "gancho_2"), .4)),
]
P20 = [
    titulo(20, "magni", "Salón de Señores Feudales", "Forjaz 43, 52 · niveles 13 a 20 · Alianza"),
    eti(q("Se entra por", "p20_0"), None, "PASILLO CON TELARAÑAS, JUNTO AL REY", dur=3.8),
    sello(q("todos se van", "p20_1"), "TODOS SE VAN", dur=2.2, color=S_GRIS),
    eti(q("detrás de una", "p20_1"), None, "DETRÁS DE UNA PUERTA DE BÓVEDA", dur=3.0),
    eti(q("El Tratado", "p20_2"), None, "MISIÓN: EL TRATADO DEL ENTENDIMIENTO", dur=3.4),
    cara(q("rey Magni", "p20_2"), "magni", "Rey Magni", dur=q("dos mil quinientos", "p20_2") - q("rey Magni", "p20_2") - .1),
    sello(q("dos mil quinientos", "p20_2"), "+2 550 DE EXPERIENCIA", (1330, 300), color=S_VERDE, dur=3.2),
    sello(q("la bóveda mejor", "p20_3"), "NADIE LA CUIDA", dur=3.0, color=S_ORO),
]
P19 = [
    titulo(19, "fragmento_r", "Cuevas de los Lamentos", "Los Baldíos 46, 36 · niveles 15 a 24"),
    sello(q("no está en ningún", "p19_1"), "NO ESTÁ", dur=2.4),
    eti(q("cuatro señores", "p19_1"), None, "PRIMERO, LOS 4 SEÑORES DEL COLMILLO", dur=2.7),
    eti(q("regresas a la entrada", "p19_2"), None, "REGRESA A LA ENTRADA Y ESCOLTA", dur=3.4),
    cara(q("Mutanus el", "p19_2"), "mutanus", "Mutanus", dur=4.0),
    eti(q("un fragmento", "p19_3"), "fragmento_r", "FRAGMENTO RESPLANDECIENTE", dur=4.0),
    cara(q("Falla", "p19_3"), "falla", "Falla", dur=q("arriba de la montaña", "p19_3") - q("Falla", "p19_3") - .1),
    sello(q("arriba de la montaña", "p19_3"), "ARRIBA, NO ABAJO", dur=3.0, color=S_ORO),
    eti(q("otros dos personajes", "p19_4"), None, "EBRU Y NALPAK: MÁS MISIONES", dur=3.6),
    eti(q("subes el cerro", "p19_4"), None, "SUBE EL CERRO Y DÉJATE CAER", dur=3.2),
]
P18 = [
    titulo(18, "gelihast", "Cavernas de Brazanegra", "Vallefresno 14, 15 · niveles 24 a 32"),
    cara(q("Gelihast", "p18_1"), "gelihast", "Gelihast", dur=4.2),
    eti(q("una piedra", "p18_1"), None, "ATRÁS DE ÉL HAY UNA PIEDRA", dur=2.8),
    eti(q("la Bendición", "p18_2"), "bendicion", "BENDICIÓN DE BRAZANEGRA", dur=4.0),
    sello(q("gratis", "p18_2"), "GRATIS", color=S_VERDE, dur=2.6),
    eti(q("La Horda tiene", "p18_3"), None, "HORDA: OTRA PIEDRA, BAJO EL AGUA", dur=3.6),
    cara(q("Barón Aquanis", "p18_3"), "aquanis", "Barón Aquanis", dur=4.0),
    sello(q("volver a hacer clic", "p18_3"), "CLIC DE CADA UNO", (1330, 300), dur=3.0),
    sello(q("quién de tus amigos", "p18_4"), "¿QUIÉN AVISA?", color=S_ORO, dur=3.4),
]
P17 = [
    titulo(17, "reliquia", "Sitio de Excavación de Los Humedales", "Los Humedales 54, 65 · niveles 26 a 33"),
    eti(q("el Guardián de", "p17_1"), None, "GUARDIÁN DE RELIQUIAS", dur=2.6),
    sello(q("está apagado", "p17_1"), "APAGADO", color=S_GRIS, dur=3.0),
    eti(q("hay un panel", "p17_2"), None, "PANEL DE TITANES, A LA DERECHA DEL JEFE", dur=3.6),
    sello(q("se enciende", "p17_2"), "ENCENDIDO", color=S_VERDE, dur=1.9),
    eti(q("la Reliquia", "p17_3"), "reliquia", "RELIQUIA DE TITÁN", dur=3.2),
    sello(q("sigue en Forjaz", "p17_3"), "ALIANZA: FORJAZ", (1330, 300), color=(30, 84, 170), dur=2.2),
    sello(q("en Cima del Trueno", "p17_3"), "HORDA: CIMA DEL TRUENO", (1300, 300), dur=2.4),
    eti(q("un mapa manchado", "p17_4"), None, "UN MAPA CON UNA EQUIS, EN ENANO", dur=4.0),
    sello(q("no está claro", "p17_4"), "¿PARA QUÉ SIRVE?", (1330, 300), color=S_ORO, dur=3.0),
    sello(q("como las instrucciones", "p17_5"), "COMO ARMAR UN MUEBLE", (1320, 300), color=S_GRIS, dur=2.8),
]
P16 = [
    titulo(16, "ribalimpia", "Monasterio Escarlata: Catedral", "Claros de Tirisfal 85, 31 · niveles 38 a 46"),
    cara(q("Mograine", "p16_1"), "mograine", "Mograine", dur=2.8),
    eti(q("a la derecha del altar", "p16_1"), None, "A LA DERECHA DEL ALTAR", dur=3.0),
    pz(F0["p16_2"], F1["p16_2"] - F0["p16_2"] + .2, Z.muro, "muro catedral", foto=F("ribalimpia"), nombre="Alto inquisidor Ribalimpia", sub="se cura con poca vida: interrúmpelo", xy=(1230, 540), rel=(F0["p16_2"] + .15, F0["p16_2"] + .7)),
    sello(q("acabar con los", "p16_3"), "CAZAN NO-MUERTOS", (1330, 300), dur=3.2),
    cara(q("es un no-muerto", "p16_4"), "ribalimpia", "Ribalimpia", dur=4.6),
    sello(q("debajo de la alfombra", "p16_5"), "BAJO LA ALFOMBRA", (1330, 300), color=S_ORO, dur=3.4),
]
P15 = [
    titulo(15, "urok", "Cumbre inferior de Roca Negra", "Estepas Ardientes 33, 25 · niveles 55 a 60"),
    cara(q("Urok", "p15_1"), "urok", "Urok Aullasino", dur=q("La cabeza", "p15_1") - q("Urok", "p15_1") - .3),
    pz(q("La cabeza", "p15_1"), q("Ese es", "p15_2") - q("La cabeza", "p15_1") + 3.4, Z.junta, "junta urok", a_=(F("cabeza_omokk"), "Cabeza de Omokk"), b=(F("pica"), "Pica férrea"), fruto=(F("urok"), "Urok Aullasino"), sub="no existe hasta que lo llamas",
       rel=(q("La cabeza", "p15_1"), q("una pica", "p15_1"), F0["p15_2"] + .1, F0["p15_2"] + .7)),
    eti(q("Si no la agarraste", "p15_2"), "pica", "AGÁRRALA AL PASAR", dur=3.2),
    eti(q("llegan ogros", "p15_3"), None, "OGROS EN OLEADAS", dur=2.8),
    sello(q("cada treinta", "p15_3"), "CADA 30 S, UNO MENOS", (1320, 300), color=S_VERDE, dur=3.8),
    sello(q("si traes un palo", "p15_4"), "CON UN PALO", color=S_ORO, dur=2.4),
    eti(q("se acepta desde", "p15_5"), None, "MISIÓN DE WAROSH, DESDE EL NIVEL 55", dur=3.2),
    sello(q("casi veinte mil", "p15_5"), "+19 467 DE EXPERIENCIA", (1300, 300), color=S_VERDE, dur=3.2),
]
_o = ("Sur", "Norte", "Suroeste", "Sureste", "Noroeste", "Y noreste")
P14 = [
    titulo(14, "atalalarion", "Templo de Atal'Hakkar", "Pantano de las Penas 77, 36 · niveles 50 a 60"),
    sello(q("Toma captura", "p14_0"), "TOMA CAPTURA", (1480, 300), color=S_ORO, dur=2.4),
    pz(q("seis balcones", "p14_1"), q("Y cuando cae", "p14_3") - q("seis balcones", "p14_1") - 3.2, Z.estatuas, "estatuas orden", titulo="EL ORDEN", rel=tuple(q(s, "p14_2") for s in _o)),
    cara(q("Atal'alarion", "p14_3"), "atalalarion", "Atal'alarion", dur=4.6),
    eti(q("ídolo de Hakkar", "p14_3"), None, "ÍDOLO DE HAKKAR, DETRÁS, EN EL AGUA", dur=4.0),
    sello(q("una maldición", "p14_4"), "MALDICIÓN", dur=q("no saltes", "p14_4") - q("una maldición", "p14_4") - .1),
    sello(q("no saltes", "p14_4"), "NO SALTES", dur=3.0),
]
_oc = pz(F0["p14_5"] + .1, hasta("p14_5", F0["p14_5"], .6), Z.estatuas, "estatuas captura", titulo="PARA TU CAPTURA", rel=tuple(F0["p14_5"] + .1 + .08 * i for i in range(6)))
_oc["sobre_toma"] = True
P14.append(_oc)
P13 = [
    titulo(13, "ukorz", "Zul'Farrak", "Tanaris 39, 20 · niveles 44 a 54"),
    cara(q("sargento Bly", "p13_1"), "bly", "Sargento Bly", dur=4.4),
    sello(q("todos corren", "p13_1"), "CON ÉL NO", dur=2.6),
    cara(q("Weegli", "p13_2"), "weegli", "Weegli", dur=4.6),
    eti(q("vuela la puerta", "p13_2"), None, "ÉL VUELA LA PUERTA", dur=2.2),
    sello(q("se pelean contigo", "p13_3"), "SE ACABÓ LA PAZ", (1330, 300), dur=2.6),
    sello(q("se queda cerrada", "p13_3"), "PUERTA CERRADA", (1330, 300), color=S_GRIS, dur=2.4),
    cara(q("Jefe Ukorz", "p13_3"), "ukorz", "Ukorz", dur=3.6),
    eti(q("Ukorz suelta", "p13_4"), "sulthraze", "DOS ESPADAS SE VUELVEN UNA", dur=4.4),
    sello(q("por educado", "p13_4"), "POR EDUCADO", color=S_ORO, dur=3.0),
]
CRITICA = [
    cm("Ugw9ttspjHPX5ad82K94AaABAg", q("Flownranger", "critica_0"), q("Es como", "critica_1")),
    sello(q("regresar la sopa", "critica_1"), "SOPA CON ACENTO", (1330, 300), color=S_ORO, dur=3.4),
    eti(q("su pista en inglés", "critica_2"), None, "ENGRANE → PISTA DE AUDIO → INGLÉS".replace("→", "·"), dur=3.8),
    sello(q("el secreto número", "critica_2"), "SECRETO N.º 21", color=S_ORO, dur=3.4),
    sello(q("suscríbete", "critica_2"), "SUSCRÍBETE", (960, 260), color=S_ORO, giro=-4, dur=2.6),
]
P12 = [
    titulo(12, "jandice", "Scholomance", "Tierras de la Peste del Oeste 69, 73 · niveles 58 a 60"),
    pz(q("Su cámara", "p12_1"), q("abajo de la sala", "p12_1") - q("Su cámara", "p12_1") + 2.6, Z.muro, "muro jandice", foto=F("jandice"), nombre="Jandice Barov", sub="antorcha de la pared sur", xy=(1230, 540), rel=(q("con una antorcha", "p12_1"), q("con una antorcha", "p12_1") + .5)),
    pz(F0["p12_2"], q("Puede soltar", "p12_2") - F0["p12_2"] - .1, Z.copias, "copias jandice", foto=F("jandice"), nombre="Jandice", rel=(F0["p12_2"] + .3, q("Márcala", "p12_2"), q("a cinco personas", "p12_2"))),
    eti(q("Puede soltar", "p12_2"), None, "ESPADA DE DOS MANOS QUE TE CURA", dur=4.0),
    cara(q("Kirtonos", "p12_3"), "kirtonos", "Kirtonos", dur=4.0),
    eti(q("Sangre inocente", "p12_3"), "sangre", "SANGRE INOCENTE EN EL BRASERO", dur=3.4),
    sello(q("saltarse a Jandice", "p12_4"), "SE LA SALTAN", dur=3.0),
]
P11 = [
    titulo(11, "llave_krol", "Bastión de Krol'dok", "Claros del Río 37, 37 · niveles 40 a 47"),
    eti(q("Una de cada dos", "p11_1"), "molde", "TUNK SUELTA EL MOLDE 1 DE CADA 2 VECES", dur=4.0),
    eti(q("un herrero de tu", "p11_2"), "molde", "ALIANZA 64, 82 · HORDA 60, 46", dur=3.0),
    pz(q("Te pide", "p11_2"), hasta("p11_2", q("Te pide", "p11_2"), .1), Z.repisa, "repisa llave", titulo="LO QUE TE PIDE, Y LO QUE TE DA", piezas=((ico("inv_misc_leatherscrap_08"), "4 cueros gruesos", "tú los pones"), (ico("inv_ingot_iron"), "12 barras de hierro", "tú las pones"), (F("llave_krol"), "Tu llave", "es una copia")),
       rel=(q("cuatro cueros", "p11_2"), q("doce barras", "p11_2"), q("una copia", "p11_2"))),
    sello(q("tiene atajo", "p11_3"), "TU ATAJO", color=S_VERDE, dur=2.6),
    sello(q("basura de ogro", "p11_4"), "¿BASURA DE OGRO?", (1330, 300), color=S_GRIS, dur=2.4),
    sello(q("puedes ir montado", "p11_4"), "CON MONTURA", color=S_VERDE, dur=3.0),
    sello(q("los más modernos", "p11_5"), "OGROS MODERNOS", (1330, 300), color=S_ORO, dur=2.6),
]
P10 = [
    titulo(10, "sello_asc", "Cumbre superior de Roca Negra", "Estepas Ardientes 33, 25 · niveles 59 y 60"),
    eti(q("el Sello de", "p10_1"), "sello_asc", "SELLO DE ASCENSIÓN", dur=4.2),
    sello(q("llama a un dragón", "p10_2"), "LLAMA A UN DRAGÓN", (960, 330), color=S_ORO, giro=-4, tam=1.35, dur=3.0),
    cara(q("Rend", "p10_3"), "rend", "Rend Puño Negro", dur=q("Entonces aparece", "p10_3") - q("Rend", "p10_3") - .2),
    eti(q("Te lo pones", "p10_3"), "sello_asc", "PUESTO, Y CLIC DERECHO", dur=3.0),
    cara(q("Vaelastrasz", "p10_3"), "vael", "Vaelastrasz", dur=4.0, tam=600, x=.76),
    eti(q("espera a que", "p10_4"), "sello_asc", "ESPERA A QUE REND SE BAJE", dur=3.0),
    eti(q("En Classic", "p10_4"), None, "EN CLASSIC, A VECES SE IBA A OTRA SALA", dur=3.4),
    eti(q("guardan el anillo", "p10_5"), "sello_asc", "GUARDADO EN EL BANCO", dur=2.8),
    sello(q("lo usan de llavero", "p10_5"), "DRAGÓN DE LLAVERO", (1320, 300), color=S_ORO, dur=2.8),
]
P9 = [
    titulo(9, None, "El Bancal del Creador", "Cráter de Un'Goro 48, 6 · niveles 58 a 60"),
    eti(q("hay una zona de", "p9_1"), None, "ZONA DE CASCADAS, AL NORTE", dur=3.4),
    eti(q("un panel azul", "p9_1"), None, "PANEL AZUL: TRAS LA CASCADA IZQUIERDA", dur=5.0),
    sello(q("hay una reja", "p9_2"), "CERRADA", dur=2.4, color=S_GRIS),
    sello(q("De banda", "p9_2"), "PORTAL DE BANDA", (1330, 300), color=(108, 50, 168), dur=3.0),
    eti(q("No hay anuncio", "p9_3"), None, "SIN ANUNCIO, SIN NOMBRE, SIN FECHA", dur=4.0),
    eti(q("un parche futuro", "p9_4", -.8), None, "¿UN PARCHE FUTURO?", dur=3.4),
    sello(q("dejó la luz", "p9_4"), "LUZ PRENDIDA", color=S_ORO, dur=2.6),
]
P8 = [
    titulo(8, "olaf", "Uldaman", "Tierras Inhóspitas 44, 12 · niveles 41 a 51"),
    cara(q("Baelog", "p8_1"), "baelog", "Baelog", dur=hasta("p8_1", q("Baelog", "p8_1")), x=.20, tam=420),
    cara(q("Eric el", "p8_1"), "eric", "Eric el Veloz", dur=hasta("p8_1", q("Eric el", "p8_1")), x=.50, tam=420),
    cara(q("Olaf", "p8_1"), "olaf", "Olaf", dur=hasta("p8_1", q("Olaf", "p8_1")), x=.80, tam=420),
    cara(q("The Lost Vikings", "p8_2"), "vikingos", "The Lost Vikings", dur=6.0, x=.74, tam=680),
    sello(q("Terminaron aquí", "p8_2"), "TERMINARON AQUÍ", (1330, 300), color=S_ORO, dur=2.0),
    eti(q("el escudo de Olaf", "p8_3"), "escudo_olaf", "SU ESCUDO: CAES MÁS LENTO", dur=4.6),
    sello(q("son tus amigos", "p8_4"), "ALIANZA: AMIGOS", (1330, 300), color=(30, 84, 170), dur=2.2),
    sello(q("son jefes", "p8_4"), "HORDA: JEFES", (1330, 300), dur=3.0),
    eti(q("el cofre que cuidan", "p8_5"), None, "ABRE EL COFRE QUE CUIDAN", dur=1.6),
    pz(q("Tiene un medallón", "p8_5"), hasta("p8_5", q("Tiene un medallón", "p8_5"), .5), Z.junta, "junta uldaman", a_=(F("medallon"), "Medallón"), b=(F("baston_tsol"), "El bastón de Tsol"), fruto=(F("baston_pre"), "Bastón de Prehistoria"), sub="abre la puerta de Hierraya", foto=False,
       rel=(q("Tiene un medallón", "p8_5") + .1, q("el bastón de", "p8_5"), q("con eso se abre", "p8_5"), q("con eso se abre", "p8_5") + .6)),
]
P7 = [
    titulo(7, "carne", "Bastión Faucenegra", "Azshara 39, 33 · niveles 55 a 60"),
    eti(q("junto a un estanque", "p7_1"), None, "JUNTO AL ESTANQUE, ENTRE DOS JEFES", dur=3.8),
    eti(q("Carne corrupta", "p7_1"), "carne", "COME CARNE CORRUPTA", dur=3.4),
    sello(q("a dos de plata", "p7_2"), "2 DE PLATA", color=S_GRIS, dur=2.6),
    pz(q("Pero si", "p7_2"), hasta("p7_3", q("Pero si", "p7_2"), .3), Z.planta, "planta", carne=F("carne"), vaina=F("vaina"), premios=((None, "HIERBAS DE NIVEL ALTO"), (F("retono"), "CON SUERTE, UNA MASCOTA")),
       rel=(q("Pero si", "p7_2") + .5, q("mastica", "p7_2"), q("te escupe", "p7_2"), q("hierbas de nivel", "p7_3"), q("Y se repite", "p7_3"))),
    cm("UgwDqPFfVMWOv9Yf1nh4AaABAg", F0["p7_4"], F1["p7_4"] + .1),
    sello(q("es al revés", "p7_5"), "AL REVÉS", color=S_ORO, dur=3.2),
]
_LL = Image.new("RGBA", (480, 560), (16, 14, 20, 255))          # detrás del cuadro: la llave que trae el guardián (él sale en el clip)
_i = Image.open(F("llave_arca")).convert("RGBA").resize((300, 300), Image.LANCZOS)
_LL.alpha_composite(_i, (90, 110))
P6 = [
    titulo(6, "llave_arca", "Profundidades de Roca Negra", "Garganta de Fuego 27, 72 · niveles 52 a 60"),
    pz(q("Hay doce puertas", "p6_1"), q("Adentro está", "p6_3") + 2.6 - q("Hay doce puertas", "p6_1"), Z.doce, "doce puertas", llave=F("llave_arca"), premio=F("corazon"), estatua=F("constructo"), nombre="El corazón de la montaña",
       rel=(q("dos o tres", "p6_1"), q("Ábrelas todas", "p6_2"), q("las estatuas", "p6_2"), q("una caja fuerte", "p6_3"))),
    eti(q("una pieza azul", "p6_3"), None, "MÁS UNA PIEZA AZUL AL AZAR", dur=2.6),
    eti(q("un anillo", "p6_4"), "anillo_magma", "+12 DE AGILIDAD", dur=3.4, xy=(1400, 890)),
    cm("UgwEi7YS4_jGegL6N1Z4AaABAg", q("Nos escribió", "p6_4"), F1["p6_4"]),
    pz(q("Hay un retrato", "p6_5"), q("En esa cámara", "p6_5") - q("Hay un retrato", "p6_5") - .1, Z.muro, "muro retrato", foto=_LL, oleo=F("doomgrip"), gatillo="retrato", nombre="Otro guardián", sub="trae la llave del arca grande", xy=(1230, 540), rel=(q("Hay un retrato", "p6_5") + .5, q("Se abre", "p6_5"))),
    sello(q("hasta los cuadros", "p6_5"), "HASTA LOS CUADROS", (1330, 300), color=S_ORO, dur=2.6),
]
P5 = [
    titulo(5, "baron", "Stratholme", "Tierras de la Peste del Este 26, 10 · niveles 58 a 60", dur=3.2),
    cara(q("Barón Osahendido", "p5_1"), "baron", "Barón Osahendido", dur=3.4),
    sello(q("Nunca sale", "p5_1"), "NUNCA SALE", dur=2.6),
    eti(q("se abrió una reja", "p5_2"), None, "SE ABRE UNA REJA EN LA PLAZA", dur=3.4),
    sello(q("un portal de banda", "p5_2"), "PORTAL DE BANDA", (1330, 300), color=(108, 50, 168), dur=2.6),
    cara(q("Naxxramas", "p5_3"), "naxx", "Naxxramas", dur=5.0, x=.74, tam=680),
    sello(q("a flotar", "p5_3", -1.2), "CAMBIO DE PLANES", (1330, 300), color=S_GRIS, dur=2.4),
    eti(q("más de veinte años", "p5_4"), None, "MÁS DE 20 AÑOS ESPERANDO", dur=3.4),
    sello(q("tres corridas", "p5_5"), "¿Y EL CABALLO?", (1330, 300), color=S_ORO, dur=2.8),
]
P4 = [
    titulo(4, "corazon_prim", "La Ciudad Anegada", "Vega de Tuercespina 21, 28 · niveles 35 a 42"),
    cara(q("Isla de Gillijim", "p4_1", -2.4), "gillijim", "Isla de Gillijim", dur=q("La quitaron", "p4_1") - q("Isla de Gillijim", "p4_1") + 2.3, x=.76, tam=600),
    sello(q("La quitaron", "p4_1"), "BORRADA", dur=3.0),
    sello(q("regresó, pero hundida", "p4_1"), "REGRESÓ HUNDIDA", (1330, 300), color=(30, 96, 150), dur=3.0),
    eti(q("no aparece solo", "p4_2"), None, "UN JEFE QUE NO APARECE SOLO", dur=3.0),
    eti(q("a la izquierda", "p4_2"), None, "PRIMER PASILLO, A LA IZQUIERDA", dur=3.2),
    sello(q("Métete", "p4_2"), "MÉTETE", color=S_VERDE, dur=2.0),
    eti(q("Son las ofrendas", "p4_3"), None, "ACABA CON TODAS LAS OFRENDAS", dur=4.0),
    sello(q("sale el Elemental", "p4_3"), "SALE EL JEFE", color=S_ORO, dur=2.8),
    pz(F0["p4_4"], q("Lleva con qué", "p4_4") - F0["p4_4"] - .05, Z.repisa, "repisa anegada", titulo="ELEMENTAL PRIMITIVO", piezas=((F("toga"), "Una toga", "+15 de aguante"), (F("capa"), "Una capa", "de golpe crítico"), (F("corazon_prim"), "Un abalorio", "para hechizos")),
       rel=(q("una toga", "p4_4"), q("una capa", "p4_4"), q("un abalorio", "p4_4"))),
    eti(q("respirar bajo", "p4_4"), None, "LLEVA CON QUÉ RESPIRAR", dur=4.0),
    sello(q("no supera a su ex", "p4_5"), "NO LO SUPERAN", color=S_ORO, dur=2.6),
]
P3 = [
    titulo(3, "cabeza_abominable", "Ruinas de Lordaeron", "Claros de Tirisfal 72, 12 · niveles 15 a 22"),
    eti(q("hay una chimenea", "p3_1"), None, "1. LA CHIMENEA: CINCO OLEADAS", dur=4.0),
    sello(q("Viktor", "p3_1"), "VIKTOR, EL VIL", (1330, 300), dur=2.6),
    eti(q("hay una estatua", "p3_1"), None, "2. LA ESTATUA: TRES OLEADAS", dur=4.0),
    sello(q("El Abandonado", "p3_1"), "EL ABANDONADO", (1330, 300), dur=2.4),
    cm("Ugx_7X7m9cLu8T4E77F4AaABAg", q("Jonathan nos contó", "p3_2"), q("Para esta", "p3_2")),
    sello(q("el addon eres tú", "p3_2"), "EL ADDON ERES TÚ", (1320, 300), color=S_ORO, dur=3.0),
    eti(q("una cabeza abominable", "p3_3"), "cabeza_abominable", "CABEZA ABOMINABLE · HORDA", dur=3.8),
    cara(q("Un boticario", "p3_3"), "faranell", "Faranell", dur=4.0),
    pz(F0["p3_4"], hasta("p3_4", F0["p3_4"], .2), Z.junta, "junta garithos", a_=(F("cabeza_abominable"), "La cabeza"), b=(ico("inv_misc_bone_01"), "El cuerpo, en Entrañas"), fruto=(F("garithos"), "Othmar Garithos"), sub="gran mariscal de Warcraft III",
       rel=(F0["p3_4"] + .1, F0["p3_4"] + .4, q("Othmar", "p3_4") - .3, q("Othmar", "p3_4") + .2)),
    cm("Ugy-5Dn3kz3vS6P6tGF4AaABAg", F0["p3_5"], q("Kirebor tu motivo", "p3_5")),
    sello(q("tiene gancho", "p3_5", -.8), "CON TODO Y GANCHO", (1320, 300), color=S_ORO, dur=2.4),
]
P2 = [
    titulo(2, "documentos", "Prisión de Alcaz", "Marjal Revolcafango 75, 14 · niveles 48 a 55"),
    pz(q("está El interrogador", "p2_1"), F1["p2_2"] + .3 - q("está El interrogador", "p2_1"), Z.pasillo, "pasillo alcaz", titulo="ALCAZ, EN ORDEN", salas=("El interrogador", "La prisión", "Connery"), pasos=(0, 2, 0, 2), notas=("NO LO MATES TODAVÍA", "HABLA CON ÉL", "AHORA SÍ: QUÍTALE LA LLAVE", "LIBRE"),
       rel=(q("está El interrogador", "p2_1") + .6, q("hay un preso", "p2_2"), q("regresas por", "p2_2"), q("y lo sueltas", "p2_2"))),
    eti(q("En Arroyo de", "p2_3"), None, "ARROYO DE LA LUNA 43, 68", dur=3.6),
    eti(q("segundo piso", "p2_3"), None, "SEGUNDO PISO, TABLA SUELTA", dur=3.6),
    eti(q("una caja con", "p2_3"), "documentos", "CAJA DE DOCUMENTOS", dur=q("a veinticinco", "p2_3") - q("una caja con", "p2_3") - .2),
    sello(q("a veinticinco", "p2_3"), "25 DE ORO", color=S_ORO, dur=2.8, tam=1.35),
    eti(q("te espera en", "p2_4"), None, "YA LIBRE, TE ESPERA EN LA ENTRADA", dur=3.2),
    sello(q("las dos facciones", "p2_4"), "LAS DOS FACCIONES", (1320, 300), color=S_VERDE, dur=3.0),
    sello(q("Es La Roca", "p2_5"), "LA ROCA", color=S_ORO, dur=2.2),
    cm("UgzpbR4oW8Our0QFu394AaABAg", q("Frezzer nos", "p2_5"), q("También sale", "p2_5")),
    eti(q("mira en el suelo", "p2_6"), None, "JUNTO AL ÚLTIMO JEFE, EN EL SUELO", dur=3.0),
    eti(q("una nota perfumada", "p2_6"), None, "NOTA PERFUMADA, EN EL SUELO", dur=4.0),
    sello(q("una carta privada", "p2_6"), "ES PRIVADA", dur=2.6),
]
_AZ = os.path.normpath(os.path.join(_D, "..", "_kit_atlas3d", "mapas", "zonas4k", "argenteos.jpg"))
P1 = [
    titulo(1, "tomo", "Ciudad de Dalaran", "Bosque de Argénteos 69, 46 · niveles 28 a 35"),
    eti(q("está en otra mazmorra", "p1_0"), "tomo", "LA LLAVE ESTÁ EN OTRA MAZMORRA", dur=3.0),
    eti(q("subes la escalera", "p1_1"), None, "TRAS ARUGAL, SUBE LA ESCALERA", dur=3.4),
    eti(q("ahí está el libro", "p1_1"), "tomo", "TOMO OSCURO", dur=hasta("p1_1", q("ahí está el libro", "p1_1"))),
    sello(q("No lo lleves", "p1_2"), "TODAVÍA NO", dur=2.6),
    cara(q("Molino Ámbar", "p1_2"), "ambar", "Molino Ámbar", dur=4.2),
    eti(q("se convierte en", "p1_2"), "tomo_dalaran", "AHORA ES EL TOMO DE DALARAN", dur=3.4),
    eti(q("Atrexis", "p1_3"), None, "PASA A ATREXIS, HASTA LA SALIDA DEL DRENAJE", dur=3.8),
    eti(q("un cuarto cuadrado", "p1_3"), None, "CUARTO VACÍO, CÍRCULO EN EL SUELO", dur=4.2),
    sello(q("qué raro", "p1_4"), "«AQUÍ NO HAY NADA»", (1320, 300), color=S_GRIS, dur=2.8),
    sello(q("Lyn el Ignorado", "p1_5"), "LYN, EL IGNORADO", (960, 300), color=S_ORO, giro=-4, tam=1.355, dur=2.6),
    pz(F0["p1_6"], q("Todo de nivel", "p1_6") - F0["p1_6"] + 2.0, Z.repisa, "repisa lyn", titulo="LO QUE PUEDE SOLTAR LYN", piezas=((F("escudo_lyn"), "Un escudo", "nivel 28"), (F("guantes_lyn"), "Guantes de cuero", "+9 de agilidad"), (F("daga_lyn"), "Una daga", "para hechizos")),
       rel=(q("un escudo", "p1_6"), q("unos guantes", "p1_6"), q("o una daga", "p1_6"))),
    pz(F0["p1_7"], q("Nada más necesitas", "p1_7") - F0["p1_7"], Z.libro, "libro argenteos", mapa=_AZ, paradas=(("Castillo de Colmillo Oscuro", "44, 68", .445, .68), ("Molino Ámbar", "63, 64", .634, .643), ("Cloacas de Dalaran", "69, 46", .693, .456)), iconos=(F("tomo"), F("tomo_dalaran")), titulo="LOS TRES, EN EL MISMO MAPA",
       rel=(q("El castillo", "p1_7"), q("el molino", "p1_7") + .3, q("las cloacas", "p1_7") + .5)),
    eti(q("la llave de las", "p1_7"), "llave_cloacas", "LLAVE DE LAS CLOACAS DE DALARAN", dur=hasta("p1_7", q("la llave de las", "p1_7"))),
    cm("UgwX3n5O6hJA5xts90R4AaABAg", F0["p1_8"], q("Para que se", "p1_8")),
    sello(q("a ti no", "p1_8", -.6), "AQUÍ NO TE IGNORAN", (1320, 300), color=S_VERDE, dur=2.4),
    eti(q("en su descripción", "p1_9", -1.0), "tomo", "LO DICE EN SU DESCRIPCIÓN", dur=3.6),
    sello(q("hay que leer", "p1_9", -.4), "HAY QUE LEER", (960, 330), color=S_ORO, giro=-4, tam=1.5, dur=2.6),
]
CIERRE = [
    eti(q("Dos antorchas", "cierre_0"), None, "DOS ANTORCHAS", (330, 330), dur=hasta("cierre_0", q("Dos antorchas", "cierre_0"))),
    eti(q("dos portales", "cierre_0"), None, "DOS PORTALES CERRADOS", (400, 460), dur=hasta("cierre_0", q("dos portales", "cierre_0"))),
    eti(q("una planta", "cierre_0"), "vaina", "UNA PLANTA CON HAMBRE", (470, 610), dur=hasta("cierre_0", q("una planta", "cierre_0"))),
    eti(q("un libro que", "cierre_0"), "tomo", "Y UN LIBRO YA BORRADO", (470, 790), dur=hasta("cierre_0", q("un libro que", "cierre_0"))),
    sello(q("cuál hiciste", "cierre_1"), "¿CUÁL HICISTE PRIMERO?", (1300, 300), color=S_ORO, dur=3.4),
    sello(q("próxima lista", "cierre_1"), "CON TU NOMBRE", color=S_VERDE, dur=2.4),
    sello(q("Suscríbete", "cierre_2"), "SUSCRÍBETE", (960, 260), color=S_ORO, giro=-4, dur=2.6),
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
_GRUPOS = (GANCHO, P20, P19, P18, P17, P16, P15, P14, P13, CRITICA, P12, P11, P10, P9, P8, P7, P6, P5, P4, P3, P2, P1, CIERRE)
FX = TOMAS + [p for g in _GRUPOS for d in g for p in _recorta(d)] + CAPAS
ROTULOS, SFX, APOYOS, PISTAS = [], {}, [], []
_GOLPE = {"atlas sello": ("sello", .30), "atlas titulo": ("reja_sube", .34), "atlas etiqueta": ("cadena_corta", .18), "atlas muro": ("piedra_corre", .34), "atlas junta": ("magia_junta", .28), "atlas repisa": ("caja", .24),
          "atlas pasillo": ("papel", .24), "atlas libro": ("mapa_abre", .28), "atlas estatuas": ("piedra_toca", .26), "atlas copias": ("magia_junta", .26), "atlas planta": ("bocado", .30), "atlas doce": ("cerradura", .30)}
for _d in FX:                       # golpes suaves bajo la voz (§R16)
    for _p, (_s, _v) in _GOLPE.items():
        if _d["nombre"].startswith(_p):
            PISTAS.append(dict(sfx=_s, en=round(_d["en"] + .2, 2), vol=_v))
for _s in _o:
    PISTAS.append(dict(sfx="piedra_toca", en=q(_s, "p14_2"), vol=.30))
PISTAS += [dict(sfx="cerradura", en=q("Ábrelas todas", "p6_2"), vol=.34), dict(sfx="piedra_corre", en=q("las estatuas", "p6_2"), vol=.36), dict(sfx="bocado", en=q("mastica", "p7_2"), vol=.36),
           dict(sfx="wow_subir_nivel", en=q("Nos vemos en Azeroth", "cierre_2"), vol=.25)]
_js = os.path.join(_D, "atlas", "sfx_niveles.json")
_NIV = _json.load(open(_js, encoding="utf-8")) if os.path.exists(_js) else {}      # dB propios de cada archivo


def _vol_toma(ruta, v):             # ningún sonido de toma pasa de -23 dB (pasos, -26)
    _b = os.path.splitext(os.path.basename(ruta))[0]
    return round(min(v * .42, 10 ** (((-26 if "paso" in _b else -23) - _NIV.get(_b, -12)) / 20)), 3)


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
    _com = lambda a, b: {a, b} & {"s", "e", "c"} and a != b
    _t = lambda n: "s" if n.startswith("atlas sello") else "e" if n.startswith("atlas etiqueta") else "c" if n.startswith("pegatina") and "com_" not in n else "T"
    for a, b in zip(_v, _v[1:]):
        if b[0] < a[1] - .1 and not (b[2].startswith("atlas etiqueta") and a[2].startswith("pegatina") or a[2].startswith("atlas etiqueta") and b[2].startswith(("pegatina", "atlas sello"))):
            print(f"a la vez {b[0]:.1f}-{min(a[1], b[1]):.1f}: {a[2]} + {b[2]}")
    f = 0
    for a, b, n in _v:
        if a - f > 7: print(f"hueco {f:.1f}-{a:.1f}")
        f = max(f, b)
    print(len(FX), "efectos ·", len(TOMAS), "tomas")
