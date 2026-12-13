# -*- coding: utf-8 -*-
"""wow_16dic (12-dic-2026) · efectos. Tiempos = segundos ABSOLUTOS de timeline.json (voz del 12-dic, 20:49), sacados con
T("palabras de la voz") para que cada cosa entre en la palabra que la nombra (§R04.2).
Animaciones NUEVAS (§R48, nucleo/mg_leveo.py): barra_tramo · xp_muerte · puertas_hora · rangos · camino · descanso ·
escalera; del kit vuelven CON CAMBIOS: barra_lista (15 rombos sin tipos), carta (consumible), rastreador («la fórmula»).
Atlas: las tomas renderizadas (atlas/tomas/_lista.json) mandan en su hueco; los MG que se les cruzan se quitan."""
import json as _json
import os
import re
import unicodedata

from PIL import Image, ImageDraw

import mg_atlas as A
import mg_botin as B
import mg_leveo as L
from fx_comun import *  # noqa: F401,F403
from fx_comun import _D, _fin, _fundido  # noqa: F401

S_VERDE, S_GRIS, S_ORO, S_ROJO = (36, 132, 48), (96, 96, 100), (176, 128, 30), (178, 30, 24)
CODIGO = ("Usa el código CRONICAS10", -1.75)
FIN_OG = ("Número doce", -.4)

# ------------------------------------------------------------------ T(): segundo absoluto de unas palabras de la voz
_TL = _json.load(open(os.path.join(_D, "timeline.json"), encoding="utf-8"))


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9ñ' ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


_PAL = [(_n(w["w"]), w["s"]) for e in _TL["escenas"] for f in e["frases"] for w in f["words"]]


def T(frag, off=0.0, desde=0.0):
    """inicio (s) de la 1.ª aparición de `frag` en la voz a partir de `desde`; truena si no existe (así se valida)."""
    q = [_n(x) for x in frag.split() if _n(x)]
    for i in range(len(_PAL) - len(q) + 1):
        if _PAL[i][1] >= desde and all(_PAL[i + k][0] == q[k] for k in range(len(q))):
            return round(_PAL[i][1] + off, 2)
    raise SystemExit(f"efectos: no encuentro «{frag}» en la voz (desde {desde})")


E0 = {e["id"]: e["t0"] for e in _TL["escenas"]}
E1 = {e["id"]: e["t1"] for e in _TL["escenas"]}


# ------------------------------------------------------------------ atajos
_CAJAS = []   # (t0, t1, (x0, y0, x1, y1)) de cada pieza: las pegatinas buscan un hueco libre (PEGS, abajo)
_TAM = {"barra_tramo": (1500, 300), "xp_muerte": (640, 360), "puertas_hora": (600, 600), "camino": (1400, 440),
        "descanso": (1260, 390)}


def _caja(pieza, kw):
    n = pieza.__name__
    x, y = kw.get("xy") or (kw.get("x", 960), kw.get("y", 540))
    s = kw.get("tam", 1.0) if n == "sello" else 1.0
    if n == "icono_dato":
        return (x - 50, y - 55, x + 790, y + 55) if kw.get("lado", "der") == "der" else (x - 790, y - 55, x + 50, y + 55)
    if n == "sello":
        return (x - 345 * s, y - 115 * s, x + 345 * s, y + 115 * s)
    if n == "placa_veredicto":
        return (x - 440, y - 80, x + 440, y + 80)
    if n == "placa_nombre":
        return (x - 330, y - 80, x + 330, y + 80)
    if n == "carta":
        return (x - 390, y - 270, x + 390, y + 270)
    if n == "rastreador":
        return (1400, 250, 1920, 770)
    if n == "cita":
        return (290, 320, 1630, 760)
    if n == "rangos":
        W, H = 1040, 150 + 74 * len(kw["filas"]) + (40 if kw.get("sub") else 0)
    elif n == "escalera":
        W, H = 1240, 130 + 62 * len(kw["filas"])
    elif n in _TAM:
        W, H = _TAM[n]
    else:
        return (0, 0, 1920, 1080)
    return (x - W / 2 - 20, y - H / 2 - 20, x + W / 2 + 20, y + H / 2 + 20)


def pz(en, dur, pieza, _etq, **kw):
    _CAJAS.append((en, en + dur, _caja(pieza, kw)))
    import cv2 as _cv2
    import numpy as _np

    def fn(dt, du, m):
        im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        pieza(im, dt, dur=du, **kw)
        return _cv2.cvtColor(_np.array(im), _cv2.COLOR_RGBA2BGRA)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=.5, y=.5, sale=.01, nombre="atlas " + _etq, ver=1.0)


def dato(en, ico_, texto, xy, dur=3.0, lado="der", tam=78):
    return pz(en, dur, A.icono_dato, "dato " + texto, xy=xy, icono=pil(ico_), texto=texto, tam=tam, lado=lado)


def sello(en, texto, xy, dur=2.6, color=S_ROJO, giro=-10, tam=1.0):
    return pz(en, dur, A.sello, "sello " + texto, xy=xy, texto=texto, color=color, giro=giro, tam=tam)


def veredicto(en, texto, xy=(1320, 880), dur=3.0):
    return pz(en, dur, A.placa_veredicto, "veredicto " + texto, xy=xy, texto=texto)


def placa(en, nombre, xy, sub="", dur=3.0, color=(255, 209, 0)):
    return pz(en, dur, A.placa_nombre, "placa " + nombre, xy=xy, nombre=nombre, sub=sub, color=color)


def lev(en, dur, pieza, etq, rel=(), **kw):
    """pieza de mg_leveo con marcas ABSOLUTAS en `rel` (se pasan relativas)."""
    if rel:
        kw["marcas"] = [round(r - en, 2) for r in rel]
    return pz(en, dur, pieza, etq, **kw)


def cm(id_, de, a):
    """tarjeta del comentario desde «X escribió» hasta el fin de la respuesta."""
    _CAJAS.append((de, a, (180, 140, 980, 580)))
    return com(de, id_, dur=round(a - de, 2))


# ------------------------------------------------------------------ BARRA 15→1 (rombos dorados, sin tipos)
PUESTOS_B = [(n, False, False) for n in range(15, 0, -1)]
TRAMOS = [(n, E0[f"p{n}"], E1[f"p{n}"]) for n in range(15, 0, -1)]
BARRA = []
for _j, (_n_, _a, _b) in enumerate(TRAMOS):
    _ent = _j == 0 or TRAMOS[_j - 1][2] < _a - .05
    BARRA.append(atlm(_a, _b - _a, (lambda act, ent: lambda im, dt, du, m: B.barra_lista(im, dt, PUESTOS_B, act, ent, dur=du))(_n_, _ent),
                      f"barra de la lista N.º {_n_}"))


_CAJAS.append((E0["p15"], E1["p1"], (0, 0, 800, 130)))


def rotN(n, sub):
    _CAJAS.append((E0[f"p{n}"] + .5, E0[f"p{n}"] + 3.9, (260, 780, 1660, 950)))
    return rotA(round(E0[f"p{n}"] + .5, 2), f"N.º {n}", sub, dur=3.4, y=.80)


# ================================================================== GANCHO
GANCHO = [
    lev(T("Cada bicho"), T("Pero si metes") + 6.0 - T("Cada bicho"), L.xp_muerte, "xp de una muerte ×1,5 → 0",
        rel=(T("cincuenta por ciento"), T("nadie del grupo")), xy=(1300, 420), base=100),
    pv(T("World of Warcraft Forever"), "logo_wow_forever", "World of Warcraft Forever", dur=4.2, x=.24, y=.40, tam=420),
    lev(T("Y del nivel treinta"), 14.0, L.barra_tramo, "barra del tramo 30-50",
        rel=(T("tres veces y media"), T("casi la mitad")), xy=(960, 560)),
    sello(T("media docena"), "MEDIA DOCENA DE REGLAS", (1300, 420), dur=3.2, color=S_ORO, tam=.85),
    sello(T("si no las conoces"), "…O LO ALARGAN", (1340, 760), dur=2.4, color=S_GRIS, tam=.8),
    atlm(T("Son quince trucos"), 7.0, lambda im, dt, du, m: B.barra_lista(im, dt, PUESTOS_B, 15, True, dur=du), "barra presentación"),
    sello(T("casi todos hacen"), "CASI TODOS LO HACEN MAL", (1300, 520), dur=3.6, tam=.85),
]

# ================================================================== N.º 15 · el grupo no reparte la entrega
P15 = [
    rotN(15, "el grupo no te roba la misión"),
    dato(T("se reparte"), "inv_misc_bone_humanskull_01", "MATAR: SE REPARTE", (330, 760), dur=4.0),
    dato(T("un bicho que da cien"), "ability_warrior_innerrage", "100 XP → 28 CADA UNO (GRUPO DE 5)", (330, 860), dur=4.6),
    sello(T("Cada uno cobra"), "ENTREGAR: ENTERA PARA CADA UNO", (1260, 460), dur=4.2, color=S_VERDE, tam=.8),
    dato(T("misiones de élite"), "inv_banner_03", "ÉLITE Y «MATA X»: EN GRUPO", (1250, 760), dur=4.4),
    dato(T("Ir solo te cuesta"), "spell_holy_resurrection", "SOLO: 3 VIAJES AL ÁNGEL", (1250, 860), dur=4.0),
    dato(T("Para las de recoger"), "inv_misc_bag_10", "RECOGER: MEJOR SOLO", (330, 760), dur=4.4),
    veredicto(T("no es un grupo"), "no es un grupo: es una fila", dur=3.6),
    cm("UgzSiYP6C0fHF7T7DRt4AaABAg", T("poxe escribió"), E1["p15"] - .4),
]

# ================================================================== N.º 14 · elixires de una hora
P14 = [
    rotN(14, "los elixires de media hora duran una"),
    pz(T("Blizzard sacó un ajuste"), 6.4, A.cita, "cita del ajuste", texto="Mejorar el leveo sin dar más poder al 60",
       autor="Blizzard, notas del ajuste de WoW Forever"),
    dato(T("todos los elixires"), "inv_potion_32", "ELIXIRES: 30 MIN → 1 HORA", (1250, 760), dur=5.6),
    dato(T("Elixir de la mangosta"), "inv_potion_32", "ELIXIR DE LA MANGOSTA", (330, 760), dur=3.6),
    sello(T("la mitad de frascos"), "LA MITAD DE FRASCOS", (1300, 460), dur=3.4, color=S_VERDE),
    dato(T("veinticinco puntos"), "inv_potion_32", "+25 AGILIDAD O FUERZA", (330, 860), dur=4.0),
    dato(T("la Alquimia sale más barata"), "trade_alchemy", "ALQUIMIA: 1-2 MATERIALES MENOS", (1250, 860), dur=4.6),
    cm("UgwSx9F_KGyyNc-AucF4AaABAg", T("EternalOracle23 pidió"), E1["p14"] - .4),
]

# ================================================================== N.º 13 · brujo, Drenar vida
P13 = [
    rotN(13, "brujo: Drenar vida +20 %"),
    dato(T("el Drenar vida que usas"), "spell_shadow_lifedrain02", "DRENAR VIDA +20 % · NIVEL 30-45", (1250, 300), dur=7.0),
    lev(T("Ese mismo ajuste subió"), 26.0, L.rangos, "rangos Drenar vida",
        rel=(T("Y el cuarto rango"), T("El tercer rango"), T("El quinto, el del")),
        xy=(960, 470), icono="spell_shadow_lifedrain02", titulo="DRENAR VIDA (BRUJO)", sub="lo que cura cada rango, antes y ahora",
        filas=[("rango 4 · nivel 38", 20, True), ("rango 3 · nivel 30", 20, True), ("rango 5 · nivel 46", 9, False)]),
    sello(T("para menos a comer"), "MENOS PARADAS A COMER", (1300, 520), dur=3.6, color=S_VERDE, tam=.85),
    veredicto(T("Que comer está bien"), "comer está bien; veinte veces por hora, no", dur=4.2),
]

# ================================================================== OVERGEAR (fondo de marca debajo de todo)
OVERGEAR = [
    dict(tipo="video", ruta=OG + r"background\Background.mp4", bucle=True, de=("Y si aun con un Drenar vida", -.4),
         a=FIN_OG, entra=.4, nombre="og fondo de marca"),
    pz(T("Y si aun con un Drenar"), 8.6, L.rangos, "rangos: la pelea dura el doble", xy=(560, 470), icono="spell_nature_timestop",
       titulo="TU PELEA vs. LA DE OTROS", sub="el mismo bicho, la misma zona",
       filas=[("los demás", 0, True), ("tú", 100, False)], marcas=[.4, 2.4]),
    rot(("Para eso existe el patrocinador", -.2), "Lo que haces en esos segundos", sello="!", dur=4.4),
    dict(tipo="video", ruta=OGF + "white-og-small-logo.mp4", croma=True, bucle=True,
         de="Este video lo patrocina Overgear", a="El enlace está en la descripción, y hay", entra=.3, sale=.3, nombre="og logo esquina"),
    dict(tipo="video", ruta=OGF + "cards-1-coaching_green-screen_wow-forever.mp4", croma=True, en=("Este video lo patrocina Overgear", .3),
         dur=4.0, sale=.25, nombre="og coaching"),
    pant("og_coaching_25nov", ("Son sesiones individuales", -.1), ("Un coach te ve jugar", .7), zoom=(1.0, 1.07),
         pan=(0, 0, -.02, .04)),
    dict(tipo="video", ruta=OGF + "2 pair_green_wow-forever.mp4", croma=True, en="Un coach te ve jugar", dur=4.0, sale=.25,
         nombre="og pros"),
    dato(T("qué botón sobra"), "spell_holy_borrowedtime", "QUÉ BOTÓN SOBRA", (330, 620), dur=6.0),
    dato(T("cuál llega tarde"), "inv_misc_pocketwatch_01", "CUÁL LLEGA TARDE", (330, 740), dur=4.8),
    dato(T("vida o maná"), "inv_potion_32", "VIDA O MANÁ PERDIDOS", (330, 860), dur=3.6),
    pv(("Y lo hace con el juego como está hoy", -.3), "logo_wow_forever", "El juego de hoy", dur=4.4, x=.72, y=.46, tam=540),
    dict(tipo="video", ruta=OGF + "cards-2_green-screen_wow-forever.mp4", croma=True, en="Del treinta al cincuenta, cada segundo",
         dur=3.6, sale=.25, nombre="og leveling"),
    E.rotulo_e(("cientos de veces", -.2), "Cada segundo, cientos de peleas", sello="×100", dur=5.0, izq=150, y=.72),
    dict(tipo="video", ruta=OGF + "Reviews_v3_redscreen_march_wow-forever.mp4", croma="rojo", en=("Es la forma de subir mejor", -.2),
         dur=4.0, sale=.25, nombre="og reseñas"),
    pant("og_coaching_precio", ("Si reservas dos horas", -.3), ("El enlace está en la descripción", .4), zoom=(1.0, 1.06)),
    dict(tipo="video", ruta=OGF + "packshot-text_greenscreen_wow-forever.mp4", croma=True, en="El enlace está en la descripción, y hay",
         a=CODIGO, entra=.2, nombre="og packshot", ver=2.5),
    dict(tipo="video", ruta=CREATIVO, croma=True, de=CODIGO, a=FIN_OG, entra=.15, nombre="og CODIGO", ver=3.0),
]

# ================================================================== N.º 12 · vendas, comida y pociones +25 %
P12 = [
    rotN(12, "curarse sale más rápido"),
    *[dato(T("las vendas, la comida") + i * .55, ic, tx, (330, 560 + i * 110), dur=7.6 - i * .55)
      for i, (ic, tx) in enumerate((("inv_misc_bandage_12", "VENDAS +25 %"), ("inv_misc_food_49", "COMIDA +25 %"),
                                    ("inv_potion_32", "POCIONES +25 %"), ("inv_drink_07", "BEBIDAS +25 % MANÁ")))],
    sello(T("subió un veinte por ciento el daño"), "ENEMIGOS +20 % DE DAÑO", (1300, 420), dur=3.6),
    pz(T("La Venda de tejido mágico gruesa"), 9.0, A.carta, "carta venda gruesa", icono=pil("inv_misc_bandage_20"),
       nombre="Venda de tejido mágico gruesa", texto="Restaura 1384 de salud en 8 s. Requiere Primeros auxilios (175).",
       tipo="Consumible", inicia="", resaltar=[("1384 de salud en 8 s", 3.0)], x=1160, y=520, calidad=(255, 255, 255)),
    sello(T("Ocho segundos con una venda"), "8 S CONTRA 30 S", (760, 400), dur=4.0, color=S_VERDE),
    dato(T("Y lo que más se nota"), "inv_drink_07", "MAGO, SACERDOTE, BRUJO: MENOS BEBER", (1250, 860), dur=6.0),
    cm("UgxR8mvrFF397BlVSAd4AaABAg", T("fermedroj preguntó"), E1["p12"] - .4),
]

# ================================================================== N.º 11 · sacerdote, Palabra de poder: escudo
P11 = [
    rotN(11, "sacerdote: escudo +30 %"),
    dato(T("la Palabra de poder: escudo absorbe"), "spell_holy_powerwordshield", "ESCUDO +30 % HASTA EL 41", (1250, 300), dur=6.0),
    lev(T("El mismo ajuste del leveo"), 28.0, L.rangos, "rangos Palabra de poder escudo",
        rel=(T("El quinto se aprende"), T("y el sexto"), T("Del cuarenta y dos"), T("del cuarenta y ocho en")),
        xy=(960, 470), icono="spell_holy_powerwordshield", titulo="PALABRA DE PODER: ESCUDO", sub="lo que absorbe cada rango",
        filas=[("rango 5 · nivel 30", 30, True), ("rango 6 · nivel 36", 30, True), ("rango 7 · nivel 42", 20, True),
               ("rango 8 · nivel 48", 15, True)]),
    sello(T("antes de la Forma de las Sombras"), "ANTES DE LA FORMA DE LAS SOMBRAS", (1300, 880), dur=3.6, color=S_ORO, tam=.75),
    veredicto(T("el sacerdote de estos niveles bebe"), "y el sacerdote de estos niveles bebe mucho", dur=4.0),
]

# ================================================================== N.º 10 · Legado
P10 = [
    rotN(10, "tres ventajas de Legado"),
    dato(T("Gastronomía hace"), "inv_misc_food_15", "GASTRONOMÍA: COMIDA +33 % DE DURACIÓN", (330, 600), dur=12.0),
    dato(T("sube un cinco por ciento"), "inv_misc_food_49", "COMIDA COCINADA: +5 % XP POR MUERTE", (330, 710), dur=8.4),
    dato(T("Permanencia alarga"), "spell_holy_wordfortitude", "PERMANENCIA: CAMPAMENTO Y BUFOS +50 %", (330, 820), dur=7.6),
    dato(T("Y Médico de campo"), "inv_misc_bandage_12", "MÉDICO DE CAMPO: −5 S ENTRE VENDAS", (330, 930), dur=6.0),
    cm("UgwXKCq_Gt1A8frxRFp4AaABAg", T("Tamurah escribió"), E1["p10"] - .4),
    sello(T("nadie ha podido corregir"), "2 PALABRAS · 0 ERRORES", (1340, 880), dur=3.0, color=S_VERDE, tam=.8),
]

# ================================================================== N.º 9 · guerrero (ajuste anunciado)
P9 = [
    rotN(9, "guerrero: el ajuste anunciado"),
    sello(T("Blizzard anunció un ajuste"), "ANUNCIADO", (1380, 300), dur=3.0, color=S_GRIS, tam=.8),
    dato(T("El Golpe mortal"), "ability_warrior_savageblow", "GOLPE MORTAL: 100 % → 150 % DEL ARMA", (330, 640), dur=9.0),
    dato(T("Y el Golpe de lanza"), "inv_spear_04", "GOLPE DE LANZA: CUESTA 15 → DA 15 DE IRA", (330, 750), dur=12.0),
    dato(T("contra gigantes"), "inv_spear_04", "+75 % CONTRA GIGANTES, DRAGONANTES Y MONTADOS", (330, 860), dur=6.0),
    dato(T("Para Furia, Enfurecer"), "spell_shadow_unholyfrenzy", "ENFURECER: TAMBIÉN CON GOLPES NORMALES", (1250, 760), dur=6.0),
    veredicto(T("media vida esperando ira"), "el guerrero: media vida esperando ira", dur=3.6),
    cm("UgwfEz8ZQt1JG33G9y54AaABAg", T("alexsaenz escribió"), T("Gratis, sí") + .2),
    dato(T("te dicen que el Golpe de lanza"), "inv_spear_04", "GOLPE DE LANZA: YA NO CUESTA IRA", (1250, 860), dur=4.4),
    sello(T("Gratis, sí"), "GRATIS ≠ AL DÍA", (1300, 520), dur=4.8, tam=.9),
]

# ================================================================== N.º 8 · el Aguante vale 15
P8 = [
    rotN(8, "el Aguante ahora vale 15 de vida"),
    lev(T("el Aguante ahora da"), 14.0, L.rangos, "rangos aguante", rel=(T("el Aguante ahora da", .6), T("veinticinco por ciento más de vida")),
        xy=(1250, 420), icono="spell_holy_wordfortitude", titulo="AGUANTE", sub="vida por cada punto",
        filas=[("por punto: 10 → 15", 50, True), ("vida total ≈", 25, True)]),
    sello(T("Eso cambia qué verde"), "EL VERDE CON AGUANTE GANA", (760, 420), dur=4.0, color=S_VERDE, tam=.85),
    veredicto(T("encadenar dos bichos"), "dos bichos… o el ángel", dur=4.0),
    dato(T("quince de aguante eran"), "spell_holy_wordfortitude", "15 DE AGUANTE: 150 → 225 DE VIDA", (330, 860), dur=6.0),
]

# ================================================================== N.º 7 · mago
P7 = [
    rotN(7, "mago: el ajuste es para tus niveles"),
    lev(T("La Barrera de hielo, el talento"), 12.5, L.rangos, "rangos Barrera de hielo",
        rel=(T("absorbe un veinte por ciento"), T("absorbe un veinte por ciento", 1.0), T("los dos que vas")),
        xy=(1250, 420), icono="spell_ice_lament", titulo="BARRERA DE HIELO", sub="talento de Escarcha",
        filas=[("rango 1 · nivel 40", 20, True), ("rango 2 · nivel 46", 20, True), ("rango 3 · nivel 52", 10, False)]),
    lev(T("El Escudo de maná sube"), 14.0, L.rangos, "rangos Escudo de maná",
        rel=(T("El Escudo de maná sube", .5), T("El rango tres se aprende"), T("hasta el rango cuatro")),
        xy=(700, 420), icono="spell_shadow_detectlesserinvisibility", titulo="ESCUDO DE MANÁ",
        filas=[("rango 2 · nivel 28", 20, True), ("rango 3 · nivel 36", 20, True), ("rango 4 · nivel 44", 20, True)]),
    dato(T("Y los Resguardos"), "spell_fire_firearmor", "RESGUARDO CONTRA EL FUEGO +30 %", (1250, 760), dur=8.0),
    dato(T("contra la Escarcha absorben"), "spell_frost_frostward", "RESGUARDO CONTRA LA ESCARCHA +30 %", (1250, 870), dur=7.0),
    dato(T("La Barrera de hielo de Forever"), "spell_ice_lament", "+15 % DAÑO DE ESCARCHA · CADA 30 S", (330, 860), dur=9.0),
    veredicto(T("es casi siempre"), "el error: casi siempre", dur=3.0),
]

# ================================================================== N.º 6 · 5 mazmorras por hora
P6 = [
    rotN(6, "5 mazmorras por hora"),
    lev(T("solo puedes entrar"), 30.0, L.puertas_hora, "reloj de 5 mazmorras por hora",
        rel=(T("de diez a cinco"), T("a la cuarta vez")), xy=(1400, 480)),
    sello(T("una cada doce minutos"), "1 CADA 12 MIN", (560, 420), dur=3.6, color=S_ORO),
    dato(T("grupo fijo"), "inv_banner_03", "GRUPO FIJO · NADIE SE VA · NADIE REINICIA", (330, 860), dur=5.6),
    cm("UgxCsEPflGYnQPRkp2d4AaABAg", T("alexramos escribió"), E1["p6"] - .4),
]

# ================================================================== N.º 5 · misiones de mazmorra
P5 = [
    rotN(5, "las misiones no se buscan en la puerta"),
    placa(T("el Archimago Lan'dalock"), "Archimago Lan'dalock", (600, 300), sub="Dalaran · ALIANZA", dur=8.0, color=(70, 140, 255)),
    dato(T("incluidas Zahúrda"), "inv_misc_note_01", "ZAHÚRDA RAJACIENO · ZUL'FARRAK", (330, 860), dur=4.6),
    placa(T("En la Horda, Mazu'kon"), "Mazu'kon", (1320, 300), sub="Mulgore · HORDA", dur=8.4, color=(230, 50, 40)),
    pz(T("la Cabeza de Zum'rah"), 7.0, A.carta, "carta Cabeza de Zum'rah", icono=pil("inv_misc_head_troll_01"),
       nombre="Cabeza de Zum'rah", texto="La cabeza del Médico brujo Zum'rah, de Zul'Farrak.", tipo="Objeto de misión",
       inicia="", x=1160, y=600),
    sello(T("cada jefe que matas paga dos veces"), "CADA JEFE PAGA DOS VECES", (760, 760), dur=4.6, color=S_VERDE, tam=.85),
    placa(T("el arzobispo Benedictus"), "Arzobispo Benedictus", (960, 300), sub="Ventormenta · «Trae la Luz»", dur=8.0),
    sello(T("antes del nivel treinta y nueve"), "DESDE EL 39", (1380, 760), dur=3.4, color=S_ORO),
    dato(T("un ídolo gurubashi antiguo"), "inv_misc_rune_01", "ÍDOLO GURUBASHI · LA CIUDAD ANEGADA", (330, 860), dur=6.0),
    dato(T("Pasa por Dalaran"), "spell_arcane_teleportdalaran", "DALARAN · MULGORE · VENTORMENTA", (330, 760), dur=6.4),
    sello(T("se cuenta en niveles"), "5 MIN DE VUELO = NIVELES", (1300, 520), dur=3.4, tam=.85),
]


# ================================================================== N.º 4 · el amigo de 60 = 0 XP (grupo de 5)
def _grupo(im, dt, du, m):
    """cinco iconos de clase con «+28» que pasan a «0» cuando entra el 60 (marca 0) — composición propia del n.º 4."""
    a = A.env(dt, du, .3, .4)
    if a <= 0:
        return
    clases = ("classicon_warrior", "classicon_priest", "classicon_mage", "classicon_rogue", "classicon_hunter")
    pl = A.placa(1040, 300, op=228)
    d = ImageDraw.Draw(pl)
    f = A.fuente("cinzel", 46, "Black")
    cae = A.clamp((dt - m[0]) / .4) if m else 0
    for i, c in enumerate(clases):
        k = A.rebote((dt - .2 - i * .12) / .35)
        if k <= 0:
            continue
        x = 70 + i * 190
        A.pegar(pl, A.sombra(M.icono(c, 96).copy(), 5, .5)[0], x + 48, 100, 1, .5 + .5 * k, centro=True)
        s, col = ("+28", (255, 226, 120)) if cae < .5 else ("0", (226, 44, 34))
        d.text((x + 48 - A.texto_ancho(f, s) / 2, 170), s, font=f, fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 255))
    A.pegar(im, A.sombra(pl, 9, .6)[0], 960 - 520, 560 - 150, a)


P4 = [
    rotN(4, "el amigo de 60 ya no te sube"),
    atlm(T("si un enemigo de mazmorra"), 13.0, _grupo, "grupo de 5: +28 → 0", marcas=[T("nadie del grupo gana")]),
    pz(T("nadie del grupo gana", desde=E0["p4"]), 5.0, A.icono_dato, "dato nivel 60", xy=(1500, 300), icono=pil("achievement_level_60"),
       texto="NIVEL 60 EN EL GRUPO", tam=96, lado="izq"),
    sello(T("Cero puntos"), "CERO PUNTOS", (1300, 880), dur=2.8),
    dato(T("Un nivel cincuenta en Cementerio"), "inv_misc_bone_humanskull_01", "UN 50 EN CEMENTERIO = 0 PARA TODOS", (330, 860), dur=5.0),
    veredicto(T("te da el botín"), "te da el botín y te quita la experiencia", dur=4.6),
    sello(T("O quedándose fuera"), "QUE ESPERE AFUERA", (1300, 520), dur=3.0, color=S_GRIS),
]

# ================================================================== N.º 3 · el descanso solo duplica muertes
P3 = [
    rotN(3, "el descanso solo duplica muertes"),
    lev(T("la experiencia de descanso solo"), 36.0, L.descanso, "descanso: muertes ×2",
        rel=(T("la experiencia de descanso solo", 1.0), T("Pero no duplica"), T("La jugada es combinarla")), xy=(960, 640)),
    dato(T("el cinco por ciento de un nivel"), "spell_nature_sleep", "5 % DE NIVEL CADA 8 H", (330, 300), dur=4.0),
    dato(T("hasta un nivel y medio"), "spell_nature_sleep", "TOPE: NIVEL Y MEDIO", (1250, 300), dur=3.6),
    dato(T("unos diez días"), "inv_misc_pocketwatch_01", "≈ 10 DÍAS SIN JUGARLO", (330, 300), dur=4.4),
    sello(T("ciento treinta y seis mil"), "136 050 XP DE REGALO", (960, 300), dur=4.4, color=S_VERDE, tam=.9),
    cm("UgyKuFUynsPBtymk26Z4AaABAg", T("sskilld escribió"), E1["p3"] - .4),
]

# ================================================================== N.º 2 · la montura del 40 es gratis
P2 = [
    rotN(2, "la montura del 40 sale gratis"),
    dato(T("La misión Aprendiendo a andar"), "inv_misc_note_01", "«APRENDIENDO A ANDAR» · NIVEL 40", (330, 640), dur=12.0),
    dato(T("por cien de oro"), "ability_mount_ridinghorse", "APRENDIZ JINETE: 100 · 90 CON HONORABLE", (330, 750), dur=8.0),
    sello(T("te la regalan"), "MONTURA: GRATIS", (1300, 420), dur=3.2, color=S_VERDE),
    lev(T("La montura va un sesenta"), 13.0, L.camino, "camino: a pie contra montado", xy=(960, 520)),
    dato(T("si eres cielonato"), "spell_misc_hellifrepvphonorholdfavor", "CIELONATOS: YA TIENEN EL −10 %", (1250, 860), dur=5.0),
    cm("UgxO35-pfXYQH11UG7h4AaABAg", T("setgold escribió"), T("Y eso ya lo dijimos") - .1),
    sello(T("lo que te regalan es la montura"), "EL 40 ≠ EL 60", (1300, 520), dur=5.6, tam=.95),
    veredicto(T("Y eso ya lo dijimos"), "dicho en el video del oro al 60", dur=5.0),
    sello(T("los que no hemos jugado"), "LOS QUE NO HEMOS JUGADO", (960, 300), dur=3.0, color=S_GRIS, tam=.8),
]

# ================================================================== N.º 1 · una pasada completa por mazmorra
_MAZ = [("Monasterio · Cementerio", 30, 38), ("Monasterio · Biblioteca", 33, 41), ("Monasterio · Armería", 36, 44),
        ("Monasterio · Catedral", 38, 46), ("Zahúrda Rajacieno", 37, 46), ("Uldaman", 41, 51), ("Zul'Farrak", 44, 54)]
_t_maz = T("las cuatro alas del Monasterio")
P1 = [
    rotN(1, "una pasada completa por mazmorra"),
    dato(T("subió un cincuenta por ciento la experiencia"), "ability_warrior_innerrage", "+50 % XP POR MUERTE EN MAZMORRA",
         (330, 860), dur=6.0),
    lev(_t_maz - .3, 14.5, L.escalera, "escalera de mazmorras 30-54",
        rel=[_t_maz + k * .55 for k in range(4)] + [T("luego Zahúrda"), T("Uldaman"), T("y Zul'Farrak a partir")],
        xy=(960, 520), filas=_MAZ, barrido=(T("y Zul'Farrak a partir") + 1.5 - (_t_maz - .3), T("y Zul'Farrak a partir") + 4.5 - (_t_maz - .3))),
    sello(T("ciento cuarenta mil"), "≈ 140 000 XP · MÁS DE UN NIVEL", (1260, 300), dur=5.4, color=S_VERDE, tam=.85),
    sello(T("repetir la misma mazmorra"), "NO LA REPITAS 20 VECES", (960, 420), dur=4.4),
    dato(T("Una mazmorra repetida"), "inv_misc_note_01", "LA 2.ª PASADA PAGA MENOS: SIN MISIONES", (330, 860), dur=6.0),
    pz(T("La fórmula es otra"), 16.0, A.rastreador, "rastreador: la fórmula", titulo="LA FÓRMULA",
       objetivos=[("Descanso lleno", 1.0, 13.0), ("Misiones de Dalaran o Mulgore", 2.6, 13.4),
                  ("Grupo de tu nivel", 4.4, 13.8), ("Sin el amigo de 60", 5.6, 14.2), ("Pasada entera y a la zona", 7.0, 14.6)]),
    veredicto(T("vale más que diez"), "una bien hecha > diez mal hechas", dur=4.0),
]

# ================================================================== CIERRE
CIERRE = [
    atlm(E0["cierre"] + .3, 8.0, lambda im, dt, du, m: B.barra_lista(im, dt, PUESTOS_B, 1, False, dur=du), "barra final"),
    dato(T("Todos los comentarios se leen"), "inv_letter_15", "TODOS LOS COMENTARIOS SE LEEN", (1350, 760), dur=7.0),
    sello(T("Y luego dile que no"), "Y LUEGO, DILE QUE NO", (1300, 520), dur=3.0, color=S_GRIS),
]


# ------------------------------------------------------------------ PEGATINAS (íconos reales ×4 con ESRGAN, escudos de clase)
# cada una entra en la palabra que la nombra y se pone en el primer hueco libre (sin pisar piezas, comentarios, rótulos ni la barra).
_HUECOS_P = [(a, b) for _n, (a, b) in ORD]
PEGS = [("Cada uno cobra", "o_carta", "Entregar: entera"), ("Ir solo te cuesta", "o_reloj", "Tiempo perdido"),
        ("todos los elixires", "o_elixir", "Elixires: 1 hora"), ("la Alquimia sale más barata", "o_alquimia", "Alquimia"),
        ("si juegas brujo", "ico_brujo", "Brujo"), ("Ese mismo ajuste subió", "o_drenar_vida", "Drenar vida"),
        ("para menos a comer", "o_comida", "Menos comer"),
        ("las vendas, la comida", "o_venda", "Vendas +25 %"), ("Y lo que más se nota", "o_bebida", "Beber menos"),
        ("si juegas sacerdote", "ico_sacerdote", "Sacerdote"), ("antes de la Forma de las Sombras", "o_escudo", "Palabra de poder: escudo"),
        ("Gastronomía hace", "o_gastronomia", "Gastronomía"), ("Permanencia alarga", "o_comida", "Campamento"),
        ("Y Médico de campo", "o_venda", "Médico de campo"),
        ("Blizzard anunció un ajuste", "ico_guerrero", "Guerrero"), ("El Golpe mortal", "o_golpe_mortal", "Golpe mortal"),
        ("Y el Golpe de lanza", "o_golpe_lanza", "Golpe de lanza"), ("Para Furia, Enfurecer", "o_enfurecer", "Enfurecer"),
        ("el Aguante ahora da", "o_aguante", "Aguante"), ("quince de aguante eran", "ico_guerrero", "15 de aguante"),
        ("La Barrera de hielo, el talento", "ico_mago", "Mago"), ("Y los Resguardos", "o_resguardo_fuego", "Resguardo contra el fuego"),
        ("contra la Escarcha absorben", "o_resguardo_escarcha", "Resguardo contra la Escarcha"),
        ("una cada doce minutos", "o_reloj", "1 cada 12 min"), ("grupo fijo", "o_llave", "Grupo fijo"),
        ("un ídolo gurubashi antiguo", "o_idolo", "Ídolo gurubashi"), ("Pasa por Dalaran", "o_dalaran", "Dalaran"),
        ("Cero puntos", "o_nivel60", "Nivel 60 = 0 XP"), ("Un nivel cincuenta en Cementerio", "o_mapa", "Monasterio Escarlata"),
        ("la experiencia de descanso solo", "o_descanso", "Descansado"), ("Pero no duplica", "o_carta", "Misiones ×1"),
        ("unos diez días", "o_reloj", "10 días"),
        ("La misión Aprendiendo a andar", "o_carta", "Aprendiendo a andar"), ("te la regalan", "o_montura", "Montura gratis"),
        ("La montura va un sesenta", "o_sprint", "+60 % de velocidad"),
        ("Elixir de la mangosta", "o_elixir", "Elixir de la mangosta"), ("Elixir de sabiduría", "o_alquimia", "Elixir de sabiduría"),
        ("un elixir por cada hora", "o_reloj", "1 elixir por hora"), ("elixir de agilidad o de fuerza", "o_elixir", "+25 agilidad o fuerza"),
        ("el cuarto rango se aprende", "o_drenar_vida", "Rango 4: nivel 38"), ("el brujo de estos niveles", "ico_brujo", "Menos comer"),
        ("La Venda de tejido mágico gruesa", "o_venda", "Venda de tejido mágico gruesa"), ("Ocho segundos con una venda", "o_reloj", "8 s contra 30 s"),
        ("Lleva vendas", "o_venda", "Lleva vendas"), ("El quinto se aprende al treinta", "o_escudo", "Rango 5: nivel 30"),
        ("mata con la varita", "ico_sacerdote", "Varita y sombras"), ("pasa de hacer el cien por ciento", "o_golpe_mortal", "100 % → 150 %"),
        ("ya no cuesta quince de ira", "o_golpe_lanza", "Ya no cuesta ira"), ("contra gigantes, dragonantes", "o_golpe_lanza", "+75 % contra gigantes"),
        ("Un objeto con aguante rinde", "o_aguante", "+50 % de vida"), ("Ahora son doscientos veinticinco", "o_aguante", "150 → 225"),
        ("si juegas mago", "ico_mago", "Mago"), ("El Escudo de maná sube", "o_escudo_mana", "Escudo de maná"),
        ("el daño de Escarcha durante un minuto", "o_barrera_hielo", "+15 % Escarcha"), ("Blizzard lo bajó de diez a cinco", "o_llave", "De 10 a 5 por hora"),
        ("la Cabeza de Zum'rah", "o_cabeza", "Cabeza de Zum'rah"), ("el arzobispo Benedictus te da", "o_carta", "Trae la Luz"),
        ("el amigo de nivel sesenta ya no te sube", "o_nivel60", "Amigo de 60 = 0 XP"), ("en la Bolsa de dormir", "o_descanso", "Bolsa de dormir"),
        ("tener un segundo personaje", "o_descanso", "Alter descansando"), ("ciento treinta y seis mil puntos", "o_descanso", "136 000 XP"),
        ("Entrenas Aprendiz jinete", "o_montura", "Aprendiz jinete: 100 de oro"), ("si eres cielonato", "o_carta", "Cielonato: −10 %"),
        ("las cuatro alas del Monasterio", "o_mapa", "Monasterio Escarlata"), ("Zul'Farrak a partir del cuarenta", "o_mapa", "Zul'Farrak: 44+"),
        ("el límite de cinco por hora", "o_llave", "5 entradas por hora"), ("con el descanso lleno", "o_descanso", "Descanso lleno"),
        ("con un grupo de tu nivel", "o_llave", "Grupo de tu nivel"),
        ("ciento cuarenta mil", "o_nivel60", "Más de un nivel"), ("Una mazmorra repetida", "o_llave", "2.ª pasada")]
_SLOTS = [(.86, .30), (.14, .34), (.86, .64), (.14, .64), (.86, .47), (.14, .49), (.50, .28)]
_OG = (E0["overgear"], E1["overgear"])


def _choca(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


PEGATINAS, _PEG_SIN = [], []
_ult = None
for _frase, _slug, _tit in PEGS:
    try:
        _en = T(_frase, -.2)
    except SystemExit:
        _PEG_SIN.append(_frase); continue
    _dur = 3.4
    if _OG[0] - 1 < _en < _OG[1] or any(a - .5 < _en < b + .5 for a, b in _HUECOS_P):
        _PEG_SIN.append(_frase); continue
    for _x, _y in _SLOTS:
        _bx = (_x * 1920 - 200, _y * 1080 - 200, _x * 1920 + 200, _y * 1080 + 230)
        if not any(t0 < _en + _dur + .3 and _en - .3 < t1 and _choca(_bx, c) for t0, t1, c in _CAJAS):
            PEGATINAS.append(pv(_en, _slug, _tit, dur=_dur, x=_x, y=_y, tam=300))
            _CAJAS.append((_en, _en + _dur, _bx)); break
    else:
        _PEG_SIN.append(_frase)

# ------------------------------------------------------------------ tomas Atlas (solo las renderizadas; _lista.json lo pone la sesión de tomas)
TOMAS = []
for _i, (_nm, (_t0, _t1)) in enumerate(ORD):
    _e, _s = _fundido(_i)
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_D, "atlas", "render", _nm + ".mp4"), de=_t0, a=_fin(_i), desde=0.0,
                      entra=_e, sale=_s, nombre=f"toma 3D {_nm}"))
_HUECOS = [(t["de"], t["a"]) for t in TOMAS]


def _seg(x):
    """ancla de efectos.py → segundo: número, frase del guion o (frase, desfase)."""
    if isinstance(x, (int, float)):
        return float(x)
    if isinstance(x, str):
        return T(x)
    if isinstance(x, (tuple, list)) and x and isinstance(x[0], str):
        return T(x[0]) + (x[1] if len(x) > 1 else 0)
    return None


def _libre(d):
    """13-dic: un efecto sale si se monta > 1 s sobre una toma Atlas. Antes leía solo `en` numérico: con `en` = frase lo daba
    por 0 s, chocaba con el gancho y se perdía (MASTER v2 salió sin las tarjetas de Overgear). Sin tiempo claro → se queda."""
    t0 = _seg(d.get("en")) if d.get("en") is not None else _seg(d.get("de"))
    if t0 is None:
        return True
    if d.get("dur") is not None:
        t1 = t0 + d["dur"]
    else:
        t1 = _seg(d.get("a"))
        if t1 is None:
            return True
    return not any(min(t1, b) - max(t0, a) > 1.0 for a, b in _HUECOS)


GANCHO, P5, P6 = ([d for d in g if _libre(d)] for g in (GANCHO, P5, P6))

CAMARA = {}
FUNDIDO = {}
FX = [TOMAS, PEGATINAS, GANCHO, P15, P14, P13, OVERGEAR, P12, P11, P10, P9, P8, P7, P6, P5, P4, P3, P2, P1, CIERRE, BARRA]
FX = [d for grupo in FX for x in grupo for d in (x if isinstance(x, list) else [x])]
# 13-dic: con el piso de 20 % hay tomas Atlas en todo el primer 70 %; ningún MG/sello/barra/pegatina se monta sobre su capa 2D
_TOM = {id(d) for x in TOMAS for d in (x if isinstance(x, list) else [x])}


def _recortar(d):
    """MG (en + dur) que pisa una toma: se queda con los tramos libres de ≥ 2,5 s (la barra de la lista vuelve tras el mapa)."""
    if id(d) in _TOM or _libre(d):
        return [d]
    if d.get("tipo") != "mg" or d.get("dur") is None or _seg(d.get("en")) is None:
        return []
    t0 = _seg(d["en"]); t1 = t0 + d["dur"]
    tramos = [(t0, t1)]
    for a, b in sorted(_HUECOS):
        nuevos = []
        for x0, x1 in tramos:
            if x1 <= a or x0 >= b:
                nuevos.append((x0, x1))
            else:
                if x0 < a: nuevos.append((x0, a))
                if x1 > b: nuevos.append((b + .2, x1))
        tramos = nuevos
    return [dict(d, en=round(x0, 2), dur=round(x1 - x0, 2), nombre=d.get("nombre", "") + f" (tramo {x0:.0f})")
            for x0, x1 in tramos if x1 - x0 >= 2.5]


FX = [p for d in FX for p in _recortar(d)]

ROTULOS = [   # solo énfasis, atemporales; fuera de la esquina de la barra
    dict(texto="15 TRUCOS · NIVEL 30-50", en="Son quince trucos para subir", dur=3.0, tam=120, color="amarillo", y=.16),
    dict(texto="10 % DE DESCUENTO", en=("Usa el código CRONICAS10", .1), dur=2.8, tam=130, color="amarillo", y=.16),
    dict(texto="SUSCRÍBETE · COMPÁRTELA", en="suscríbete y compártela con tu", dur=3.0, tam=130, color="amarillo", y=.16),
]
SFX = {}
# sonido debajo del narrador (§R16/R17): golpe en cada sello (2 variantes alternadas) y sonidos del juego donde la voz
# habla de misión / subir de nivel / montura.
PISTAS = []
_k = 0
for _d in FX:
    if _d.get("nombre", "").startswith("atlas sello") and isinstance(_d.get("en"), (int, float)):
        PISTAS.append(dict(sfx="sello" if _k % 2 else "sello_a", en=round(_d["en"] + .25, 2), vol=.35)); _k += 1
PISTAS += [dict(sfx="wow_mision_aceptada", en=T("Pasa por Dalaran"), vol=.4),
           dict(sfx="wow_mision_aceptada", en=T("La misión Aprendiendo a andar"), vol=.4),
           dict(sfx="wow_subir_nivel", en=T("más de un nivel entero"), vol=.3),
           dict(sfx="wow_subir_nivel", en=T("Nos vemos en la próxima"), vol=.25)]
for _nm, (_t0, _t1) in ORD:
    _js = os.path.join(_D, "atlas", "render", _nm + "_sfx.json")
    if not os.path.exists(_js):
        continue
    PISTAS = [p for p in PISTAS if not (_t0 <= p["en"] <= _t1)]
    for _t, _ruta, _v in _json.load(open(_js, encoding="utf-8")):
        _nom = f"{_nm}_{os.path.splitext(os.path.basename(_ruta))[0]}"
        _mp3 = os.path.join(_D, "sfx", _nom + ".mp3")
        if not os.path.exists(_mp3) and os.path.exists(_ruta):
            import subprocess as _sp
            _sp.run(["ffmpeg", "-v", "error", "-y", "-i", _ruta, "-ar", "44100", _mp3])
        if os.path.exists(_mp3):
            PISTAS.append(dict(sfx=_nom, en=round(_t0 + _t, 3), vol=round(_v * .5, 2)))
APOYOS = []
