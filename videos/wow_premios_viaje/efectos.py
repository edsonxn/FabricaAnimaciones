# -*- coding: utf-8 -*-
"""wow_premios_viaje (21-dic-2026) · efectos. T("palabras") = segundo absoluto de esas palabras en timeline.json (§R04.2).
Animaciones NUEVAS (§R48, nucleo/mg_viaje.py): ficha (etiqueta de equipaje, título de cada parada) · pasaporte (sello por
zona) · mochila (casillas que brotan) · boleto (talón «sáltatela si…» que se arranca) · espera (30 → 6 min) · sellos (14 zonas).
Las tomas Atlas (atlas/tomas/_lista.json + las PLANEADAS de atlas/reparto.py) mandan en su hueco: ahí solo van fichas."""
import ast as _ast
import json as _json
import os
import re
import unicodedata

from PIL import Image

import mg_atlas as A
import mg_viaje as VJ
import mg_wow as M
from fx_comun import *  # noqa: F401,F403
from fx_comun import _D, _fin, _fundido  # noqa: F401

S_VERDE, S_GRIS, S_ORO, S_ROJO = (36, 132, 48), (96, 96, 100), (176, 128, 30), (178, 30, 24)
_TL = _json.load(open(os.path.join(_D, "timeline.json"), encoding="utf-8"))
ICO = _json.load(open(os.path.join(_D, "_iconos.json"), encoding="utf-8"))     # íconos oficiales (tooltip de cada objeto)
ICO["vara"] = ICO.pop("vara?")


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9ñ' ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


_PAL = [(_n(w["w"]), w["s"]) for e in _TL["escenas"] for f in e["frases"] for w in f["words"]]
F0 = {f["key"]: f["t0"] for e in _TL["escenas"] for f in e["frases"]}
F1 = {f["key"]: f["t1"] for e in _TL["escenas"] for f in e["frases"]}
E0 = {e["id"]: e["t0"] for e in _TL["escenas"]}
E1 = {e["id"]: e["t1"] for e in _TL["escenas"]}


def T(frag, off=0.0, desde=0.0):
    q = [_n(x) for x in frag.split() if _n(x)]
    for i in range(len(_PAL) - len(q) + 1):
        if _PAL[i][1] >= desde and all(_PAL[i + k][0] == q[k] for k in range(len(q))):
            return round(_PAL[i][1] + off, 2)
    raise SystemExit(f"efectos: no encuentro «{frag}» en la voz (desde {desde})")


def _plan():
    """huecos de Atlas planeados (atlas/reparto.py): los MG de clip no se ponen donde habrá una toma."""
    s = open(os.path.join(_D, "atlas", "reparto.py"), encoding="utf-8").read()
    ini = s.index("TOMAS = [") + 8
    lst = _ast.literal_eval(s[ini:s.index("\n\n", ini)].strip())
    llaves = [f["key"] for e in _TL["escenas"] for f in e["frases"]]
    ult = {e["frases"][-1]["key"] for e in _TL["escenas"]}

    def fin(k):
        return F1[k] if k in ult else F0[llaves[llaves.index(k) + 1]]
    return {n: (F0[a] + q, fin(b) - z) for n, a, q, b, z in lst}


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


def sello(en, texto, xy, dur=2.6, color=S_ROJO, giro=-8, tam=.9):
    return pz(en, dur, A.sello, "sello " + texto, xy=xy, texto=texto, color=color, giro=giro, tam=tam)


def dato(en, ico_, texto, xy, dur=3.4):
    return pz(en, dur, VJ.renglon, "dato " + texto, xy=(xy[0] - 230, xy[1]), icono=pil(ico_), texto=texto)


def obj(en, clave, texto, sub="", dur=4.2, xy=(1500, 440)):
    return pz(en, dur, VJ.premio, "pegatina " + clave, xy=xy, icono=pil(ICO.get(clave, clave)), texto=texto, sub=sub)


def ficha(n, clave, nombre, nivel, fac, dur=5.4):
    return st(pz(E0[f"p{n}"] + .35, dur, VJ.ficha, f"ficha N.º {n}", icono=pil(ICO[clave]), num=n, nombre=nombre, nivel=nivel, faccion=fac))


def boleto(en, corte, fin, si, no, y=790):
    return pz(en, fin - en, VJ.boleto, "boleto " + no, rel=(corte,), si=si, no=no, xy=(960, y))


def cm(id_, de, a, x=.27, y=.34):
    return com(de, id_, dur=round(a - de, 2), x=x, y=y, tam=800)


# ================================================================== GANCHO (0-33 clips; después, el recorrido en Atlas)
GANCHO = [
    obj(T("te dan una brújula"), "brujula", "Brújula de Smotts", "señala cofres"),
    pz(T("una bolsa de dieciocho"), 6.2, VJ.mochila, "mochila 18 gancho", n=18, titulo="Bolsón postal", icono=pil(ICO["bolson"]), xy=(1500, 520)),
    sello(T("repartir el correo"), "CARTERO", (620, 420), dur=2.6, color=S_ORO),
    pv(T("World of Warcraft Forever"), F("logo_wow_forever"), "World of Warcraft Forever", dur=4.0, x=.24, y=.40, tam=420),
]
# ================================================================== N.º 10
P10 = [
    pz(F0["p10_0"] + .1, 10.2, VJ.pasaporte, "pasaporte N.º 10", icono=pil(ICO["gorgojo"]), nombre="Gorgojo gordo y flojo", nivel="25",
       faccion="ambas", dato="mascota", num=10, zonas=[(z, "DESTINO") for z in ("Pantano de las Penas", "Tuercespina", "Tierras Altas de Arathi", "Desolace")],
       marcas=[4.6, 5.2, 5.8, 6.4], xy=(960, 540)),
    boleto(F0["p10_5"] + .2, T("te la puedes saltar"), F1["p10_5"] + .2, "quieres la mascota más honesta del juego", "solo buscas poder"),
    cm("UgzKvY76hW9wZLfpt9d4AaABAg", F0["p10_6"], T("un gorgojo por si no") - .1),
    obj(T("un gorgojo por si no"), "gorgojo", "Tu amigo de repuesto", dur=2.6),
]
# ================================================================== N.º 9
P9 = [
    ficha(9, "faltriquera", "Faltriquera de seda", 23, "horda", dur=4.6),
    boleto(F0["p9_5"] + .1, T("esta parada no es para ti"), F1["p9_5"] + .3, "aún llevas bolsas de seis o de ocho", "ya cargas bolsas de doce"),
]
# ================================================================== N.º 8
P8 = [
    pz(F0["p8_0"] + .1, 6.6, VJ.pasaporte, "pasaporte N.º 8", icono=pil(ICO["luz"]), nombre="Luz de Elune", nivel="20", faccion="alianza",
       dato="10 s inmune", num=8, zonas=[("Vallefresno", "DESTINO"), ("Los Baldíos", "DESTINO")], marcas=[3.0, 3.6], xy=(960, 540)),
    sello(T("Ni golpes ni hechizos"), "NADA TE HACE DAÑO", (1360, 330), dur=3.2, color=S_ORO),
    sello(T("un solo uso"), "UN SOLO USO", (1360, 330), dur=3.2),
    dato(T("Trátala como si"), ICO["luz"], "GÁSTALA COMO SI FUERA LA ÚNICA", (330, 830), dur=2.9),
]
# ================================================================== N.º 7
P7 = [
    ficha(7, "crono", "Cronómetro ingenioso", 35, "ambas"),
    pz(F0["p7_1"] + .1, 6.2, VJ.espera, "espera 30 → 6 min", rel=(F0["p7_1"] + 4.5,), antes=30, ahora=6, xy=(1420, 500)),
    st(dato(T("aceite de Escarcha"), ICO["aceite"], "ACEITE DE ESCARCHA · ALQUIMIA", (330, 740), dur=5.6)),
    st(dato(T("girocronátomo"), ICO["giro"], "GIROCRONÁTOMO · INGENIERÍA", (330, 860), dur=4.4)),
    cm("UgxtrdXj3H08LM7aDt54AaABAg", F0["p7_5"], F1["p7_5"] - 4.0),
    sello(T("se abren tres paradas"), "NIVEL 35 = 3 PARADAS", (1330, 760), dur=2.8, color=S_ORO),
]
# ================================================================== N.º 6
P6 = [
    ficha(6, "vara", "Réplica de la vara de Dartol", 18, "alianza"),
    obj(T("La réplica se queda contigo"), "vara", "La réplica es tuya", "3 min de oso · 1 min de espera", dur=5.0),
    sello(T("se devuelve"), "LA ORIGINAL SE DEVUELVE", (620, 330), dur=2.8, tam=.8),
]
# ================================================================== N.º 5
P5 = [
    ficha(5, "brujula", "Brújula de Smotts", 35, "ambas"),
    boleto(F0["p5_1"] + .1, T("hay que matar"), F1["p5_1"] + .3, "llevas amigos: dos gigantes de élite, 50 y 52", "tienes 35 y vas solo"),
    cm("Ugzi_8hPjBoqbzFglQl4AaABAg", F0["p5_7"], T("Lo de caminar lo llevas") - .1),
    sello(T("Lo de caminar lo llevas"), "CAMINATA 6 DE 10", (640, 330), dur=3.4),
    obj(T("y además cocinas"), "ala", "Diez alas, cocones. Diez.", dur=2.4),
]
# ================================================================== N.º 4
P4 = [
    ficha(4, "runa", "Runa del capitán", 46, "horda"),
    obj(T("la Runa para los que pegan"), "runa", "Runa", "+0,7 % golpe · +14 ataque", dur=5.6, xy=(560, 430)),
    obj(T("la Joya para los que"), "joya", "Joya", "+0,5 % crítico · +8 hechizos", dur=4.2, xy=(1360, 430)),
    dato(T("por quince tortugas"), "inv_fishingpole_01", "CAÑA DE PESCAR +25", (330, 850), dur=4.4),
    cm("UgyG2HIsvPlBa7SE09R4AaABAg", F0["p4_6"], T("Pero aquí por matar") - .1),
    sello(T("dos abalorios Por cambiar"), "80 TROLS = 2 ABALORIOS", (640, 300), dur=6.0, color=S_VERDE, tam=.8),
    sello(T("me ofreces un suscriptor"), "1 VOZ NUEVA = 1 SUSCRIPTOR", (1240, 560), dur=3.6, tam=.8),
]
# ================================================================== N.º 3
P3 = [
    ficha(3, "morral", "Morral de expedicionario", 35, "ambas"),
    cm("UgyNDTArT9jhstPogDl4AaABAg", F0["p3_7"], T("Ahora dime la verdad") - .1),
    pz(T("Ahora dime la verdad"), F1["p3_7"] + .3 - T("Ahora dime la verdad"), VJ.pasaporte, "pasaporte N.º 3", icono=pil(ICO["morral"]),
       nombre="Morral de expedicionario", nivel="35", faccion="ambas", dato="14 casillas", num=3,
       zonas=["Tuercespina", "Pantano de las Penas", "Marjal Revolcafango", "Tierras del Interior"], marcas=[.8, 1.15, 1.5, 1.85], escala=.98),
]
# ================================================================== N.º 2
P2 = [
    ficha(2, "bolsaroja", "La bolsa roja", 55, "ambas"),
    sello(T("Nadie se lo ha dicho"), "SIGUE ESPERANDO", (1330, 330), dur=2.2, color=S_GRIS),
    boleto(F0["p2_7"] + .1, T("pierdes dos niveles"), F1["p2_7"] + .3, "quieres dieciséis casillas gratis", "vives del sigilo: −2 niveles"),
]
# ================================================================== N.º 1
P1 = [
    pz(F0["p1_0"] + .1, 10.2, VJ.mochila, "mochila 18 N.º 1", rel=(T("viene con un segundo regalo"),), n=18, titulo="Bolsón postal de Hyjal",
       icono=pil(ICO["bolson"]), antes=10, xy=(1460, 520), paso=.11),
    st(pz(E0["p1"] + .35, 6.0, VJ.ficha, "ficha N.º 1", icono=pil(ICO["bolson"]), num=1, nombre="Bolsón postal", nivel=56, faccion="ambas")),
    dato(T("cinco pieles de quimera"), "inv_misc_pelt_wolf_01", "5 PIELES DE QUIMERA", (330, 740), dur=5.2),
    dato(T("cinco plumas de búho"), "inv_feather_04", "5 PLUMAS DE BÚHO", (330, 860), dur=3.8),
    pz(T("la tabernera Sebelia") - .1, 6.2, VJ.retrato, "retrato Sebelia", xy=(520, 440), lado=460, figura=pil("sebelia"), nombre="Sebelia", sub="Tabernera · Monte Hyjal"),
    dato(T("Les quitas cuatro cartas"), "inv_letter_15", "4 CARTAS · LAS TIENEN LOS YETIS", (330, 860), dur=4.6),
    obj(T("La bolsa de dieciocho y"), "bolson", "Bolsa de 18", dur=6.4, xy=(560, 430)),
    obj(T("un abalorio que te hace"), "broche", "Abalorio", "+5 % al correr y nadar", dur=5.0, xy=(1360, 430)),
    boleto(F0["p1_5"] + .1, T("esto es lo próximo"), F1["p1_5"] + .2, "tienes 56 y sigues con una bolsa de diez", "todavía no llegas al 56"),
    cm("Ugz2x-GWBF_qWuO8to14AaABAg", T("Edgar Escalante preguntó"), T("Error mío Edgar") - .1, .25, .66),   # abajo: arriba están los gigantes de los que habla
    sello(T("Error mío Edgar"), "ERROR MÍO", (640, 380), dur=2.8),
]
# ================================================================== CIERRE
ZONAS14 = ["Pantano de las Penas", "Tuercespina", "Tierras Altas de Arathi", "Desolace", "Mulgore", "Vallefresno", "Los Baldíos",
           "Tierras Inhóspitas", "Tierras del Interior", "Marjal Revolcafango", "Tanaris", "Cuna del Invierno", "Estepas Ardientes", "Monte Hyjal"]
CIERRE = [
    pz(E0["cierre"] + .1, F0["cierre_1"] - E0["cierre"] - .2, VJ.sellos, "pasaporte completo", rel=(T("Diez premios catorce zonas") + .5,), zonas=ZONAS14),
    cm("UgzEtlCjNb-2lkUfNQZ4AaABAg", F0["cierre_1"], F1["cierre_1"] + .2),
    dato(T("Cuéntame cuál vas"), "inv_letter_15", "¿CUÁL BUSCAS PRIMERO?", (330, 850), dur=6.6),
    sello(T("suscríbete al canal y manda"), "SUSCRÍBETE", (960, 260), dur=3.6, color=S_ORO, giro=-4),
]

# ------------------------------------------------------------------ tomas Atlas (renderizadas)
TOMAS = []
for _i, (_nm, (_t0, _t1)) in enumerate(ORD):
    _e, _s = _fundido(_i)
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_D, "atlas", "render", _nm + ".mp4"), de=_t0, a=_fin(_i), desde=0.0,
                      entra=_e, sale=_s, nombre=f"toma 3D {_nm}"))
import capa2d as _C2                 # letreros sobre cada toma ya renderizada (22-dic): siguen su ancla del 3D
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
FX = TOMAS + [p for g in (GANCHO, P10, P9, P8, P7, P6, P5, P4, P3, P2, P1, CIERRE) for d in g for p in _recorta(d)] + CAPAS
ROTULOS, SFX, APOYOS, PISTAS, _k = [], {}, [], [], 0
for _d in FX:                       # golpe de sello bajo la voz (§R16): solo con archivo en sfx/
    if _d["nombre"].startswith("atlas sello"):
        PISTAS.append(dict(sfx="sello" if _k % 2 else "sello_a", en=round(_d["en"] + .25, 2), vol=.32)); _k += 1
PISTAS += [dict(sfx="wow_subir_nivel", en=T("Nos vemos en la próxima"), vol=.25)]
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

if __name__ == "__main__":
    for x in PERDIDOS:
        print("tapado/recortado por Atlas:", *x)
    print(len(FX), "efectos ·", len(TOMAS), "tomas ·", len(CAPAS), "letreros de capa")
