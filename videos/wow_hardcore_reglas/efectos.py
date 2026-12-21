# -*- coding: utf-8 -*-
"""wow_hardcore_reglas (16-dic-2026) · efectos. Tiempos = segundos ABSOLUTOS de timeline.json (voz del 16-dic, 19:57), con
T("palabras de la voz") para que cada cosa entre en la palabra que la nombra (§R04.2).
Animaciones NUEVAS (§R48, nucleo/mg_hardcore.py): cementerio (contador 0 → 2,9 M) · correa (huir al borde de su zona) ·
respiracion (respiración + fatiga) · altura (la caída, causa n.º 1) · bloqueo (24 h por mazmorra) · esc() = barra de
botones de escape (aquí abajo). Del kit vuelven CON CAMBIOS: barra_lista, rangos (una sola fila), cita, placa, sello.
Atlas: las tomas renderizadas (atlas/tomas/_lista.json) mandan en su hueco; los MG que se les cruzan se recortan."""
import json as _json
import os
import re
import unicodedata

from PIL import Image, ImageDraw

import mg_atlas as A
import mg_botin as B
import mg_hardcore as H
import mg_leveo as L
import mg_wow as M
from fx_comun import *  # noqa: F401,F403
from fx_comun import _D, _fin, _fundido  # noqa: F401

S_VERDE, S_GRIS, S_ORO, S_ROJO = (36, 132, 48), (96, 96, 100), (176, 128, 30), (178, 30, 24)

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
    if lado == "der":   # revisión 16-dic: con x ≥ 1150 el texto largo se salía del cuadro
        _w = A.texto_ancho(A.fuente("cinzel", 30, "Black"), texto) + 34 + tam * .6 + 6
        xy = (int(min(xy[0], 1880 - _w)), xy[1])
    return pz(en, dur, A.icono_dato, "dato " + texto, xy=xy, icono=pil(ico_), texto=texto, tam=tam, lado=lado)


def sello(en, texto, xy, dur=2.6, color=S_ROJO, giro=-10, tam=1.0):
    return pz(en, dur, A.sello, "sello " + texto, xy=xy, texto=texto, color=color, giro=giro, tam=tam)


def _veredicto_g(img, t, xy, texto, dur=3.0):
    """placa de veredicto LEGIBLE (revisión 16-dic: la del kit, cinzel 24, no se leía a 640×360)."""
    a = A.env(t, dur, .2, .3)
    if a <= 0:
        return
    f = A.fuente("cinzel", 42, "Bold")
    tx = texto.lower()
    w = int(A.texto_ancho(f, tx) + 64)
    p = Image.new("RGBA", (w, 78), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rectangle((0, 0, w - 1, 77), fill=(10, 9, 8, 232))
    d.rectangle((0, 0, 10, 77), fill=(196, 30, 24, 255))
    d.text((32, 12), tx, font=f, fill=(245, 236, 220, 255), stroke_width=1, stroke_fill=(0, 0, 0, 255))
    x = min(max(xy[0], w / 2 + 30), 1890 - w / 2)
    A.pegar(img, p, x - w / 2 - (1 - A.suave(t / .2)) * 20, xy[1] - 39, a)


def veredicto(en, texto, xy=(1320, 880), dur=3.0):
    return pz(en, dur, _veredicto_g, "veredicto " + texto, xy=xy, texto=texto)


def st(d):
    """efecto que SÍ va encima de una toma Atlas (número, nombre, dato que la voz manda ver)."""
    for x in (d if isinstance(d, list) else [d]):
        x["sobre_toma"] = True
    return d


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

# ------------------------------------------------------------------ BARRA 15→1 (rombos dorados)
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
    return st(rotA(round(E0[f"p{n}"] + .5, 2), f"N.º {n}", sub, dur=3.4, y=.80))


def esc(en, botones, xy=(960, 300), dur=6.0, paso=.45):
    """NUEVA (§R48): fila de botones de acción del juego que se encienden uno a uno, como la barra de acción (p7)."""
    def dib(im, dt, du, m):
        a = A.env(dt, du, .3, .35)
        if a <= 0:
            return
        n = len(botones)
        W, Hh = 40 + n * 150, 220
        pl = A.placa(W, Hh, op=226)
        d = ImageDraw.Draw(pl)
        f = A.fuente("friz", 25)
        for i, (ic_, tx) in enumerate(botones):
            k = A.rebote((dt - i * paso) / .35)
            if k <= 0:
                continue
            x = 40 + i * 150
            icn = Image.new("RGBA", (104, 104), (0, 0, 0, 0))
            ImageDraw.Draw(icn).rounded_rectangle((0, 0, 103, 103), radius=10, fill=(20, 16, 12, 255), outline=A.ORO + (255,), width=3)
            icn.alpha_composite(M.icono(ic_, 92).copy(), (6, 6))
            A.pegar(pl, icn, x + 52, 70, 1, .6 + .4 * min(1, k), centro=True)
            for li, ln in enumerate(tx.split("\n")):
                d.text((x + 52 - A.texto_ancho(f, ln) / 2, 130 + li * 28), ln, font=f, fill=(240, 230, 205, 255),
                       stroke_width=2, stroke_fill=(0, 0, 0, 255))
        A.pegar(im, A.sombra(pl, 9, .6)[0], xy[0] - W / 2, xy[1] - Hh / 2, a)
    _CAJAS.append((en, en + dur, (xy[0] - 20 - len(botones) * 75, xy[1] - 130, xy[0] + 20 + len(botones) * 75, xy[1] + 130)))
    return atlm(en, dur, dib, "botones de escape")


# ================================================================== GANCHO (el Atlas manda en su hueco: estas piezas salen solo fuera de él)
GANCHO = [
    lev(T("en dos meses murieron"), 8.2, H.cementerio, "cementerio 0 → 2,9 M", rel=(T("Y lo que más mató") - .2,),
        xy=(960, 560), total=2_900_000),
    sello(T("ni un dragón"), "NI JEFE · NI DRAGÓN · NI JUGADOR", (1300, 420), dur=3.4, color=S_GRIS, tam=.8),
    sello(T("Lo verás en el número uno"), "LO VERÁS EN EL N.º 1", (1300, 760), dur=2.8, color=S_ORO, tam=.85),
    pv(T("World of Warcraft Forever"), "logo_wow_forever", "World of Warcraft Forever", dur=4.4, x=.24, y=.40, tam=420),
    dato(T("una sola vida"), "inv_misc_bone_humanskull_01", "UNA VIDA · SIN RESURRECCIÓN", (330, 860), dur=5.6),
    sello(T("siguen ahí, esperando"), "SIGUEN AHÍ", (1420, 320), dur=3.0),
    atlm(T("Son quince reglas"), 7.0, lambda im, dt, du, m: B.barra_lista(im, dt, PUESTOS_B, 15, True, dur=du), "barra presentación"),
]

# ================================================================== N.º 15 · la muerte es de verdad
P15 = [
    rotN(15, "la muerte es de verdad"),
    pz(T("Blizzard lo escribió sin rodeos"), 7.0, A.cita, "cita reglas oficiales",
       texto="La muerte en Hardcore es permanente", autor="Blizzard, reglas del Hardcore de WoW Forever"),
    dato(T("La Piedra de alma del brujo"), "spell_shadow_soulgem", "PIEDRA DE ALMA: NO SIRVE", (330, 760), dur=5.0),
    dato(T("la Reencarnación del chamán"), "spell_nature_reincarnation", "REENCARNACIÓN: NO SIRVE", (330, 860), dur=4.6),
    sello(T("aquí no sirven de nada"), "SIN PLAN B", (1300, 420), dur=3.0),
    dato(T("sigues en el mundo como fantasma"), "spell_holy_resurrection", "FANTASMA: SOLO PARA DESPEDIRTE", (1250, 760), dur=6.0),
    dato(T("llevar a ese personaje a otro modo"), "inv_misc_map_01", "OTRO MODO: SÍ · VOLVER AL HARDCORE: NO", (1250, 860), dur=7.0),
    veredicto(T("desaprender diez años"), "diez años de costumbre, una tarde para olvidarlos", dur=4.6),
]

# ================================================================== N.º 14 · autosuficiente
P14 = [
    rotN(14, "autosuficiente se decide en el nivel 1"),
    st(sello(T("el de autosuficiente"), "AUTOSUFICIENTE", (960, 190), dur=3.6, color=S_ORO, giro=-4)),
    *[dato(T("no puedes mandar ni recibir correo") + i * .9, ic_, tx, (330, 620 + i * 110), dur=9.6 - i * .9)
      for i, (ic_, tx) in enumerate((("inv_letter_15", "SIN CORREO"), ("inv_misc_coin_01", "SIN SUBASTA"),
                                      ("inv_misc_bag_10", "SIN COMERCIO")))],
    dato(T("te llevas un título propio"), "achievement_level_60", "AL 60: TÍTULO PROPIO", (1250, 860), dur=5.0),
    sello(T("no se vuelve a encender"), "SE APAGA · NO SE ENCIENDE", (1420, 320), dur=4.2),
    veredicto(T("antes de dar el primer paso"), "se decide antes del primer paso", dur=4.0),
    cm("Ugx49E7siBwDjkfU2r94AaABAg", T("javierfuentesrodriguez escribió"), E1["p14"] - .4),
    sello(T("En autosuficiente esa calma"), "LO QUE NO FABRICAS, NO LO TIENES", (1180, 760), dur=5.0, color=S_ORO, tam=.7),
]

# ================================================================== N.º 13 · PvP
P13 = [
    rotN(13, "el PvP solo pasa si lo pides"),
    sello(T("casi treinta y cinco mil"), "≈ 35 000 MUERTOS", (1300, 420), dur=4.6, tam=.95),
    dato(T("la séptima causa"), "inv_misc_bone_humanskull_01", "7.ª CAUSA DE MUERTE", (330, 860), dur=4.4),
    dato(T("los campos de batalla están apagados"), "inv_bannerpvp_02", "CAMPOS DE BATALLA: APAGADOS", (1250, 760), dur=5.6),
    st(pz(T("tienes que escribir barra"), 6.0, A.icono_dato, "dato /pvp", xy=(330, 760), icono=pil("inv_bannerpvp_02"),
       texto="/PVP", tam=110)),
    sello(T("esa es la peligrosa"), "LA PELIGROSA", (1420, 320), dur=3.0),
    dato(T("un guardia o un vendedor"), "inv_misc_head_gnoll_01", "ATACAS A SU GUARDIA = QUEDAS MARCADO", (330, 860), dur=6.0),
    veredicto(T("En Hardcore no hay accidentes"), "no hay accidentes: hay marcas que no viste", dur=4.4),
]

# ================================================================== N.º 12 · Mak'gora
P12 = [
    rotN(12, "el duelo a muerte se acepta leyendo"),
    st(sello(T("Se llama Mak'gora"), "MAK'GORA · DUELO A MUERTE", (960, 200), dur=5.0, color=S_ORO, giro=-4, tam=.9)),
    dato(T("escribir a mano que están de acuerdo"), "inv_misc_note_01", "LEER LA ADVERTENCIA + ESCRIBIRLO A MANO", (330, 860), dur=6.0),
    sello(T("El que pierde, muere para siempre"), "EL QUE PIERDE, MUERE", (1420, 320), dur=3.6),
    dato(T("una ristra de orejas"), "inv_misc_ear_human_01", "RISTRA DE OREJAS: NIVEL 19+ · ≤ 5 NIVELES", (1250, 860), dur=7.0),
    sello(T("quince duelos seguidos"), "15 DUELOS SEGUIDOS", (1300, 420), dur=3.6, color=S_ORO),
    sello(T("Un nivel cuarenta"), "NIVEL 40 · PERDIDO", (960, 420), dur=3.6),
    veredicto(T("la respuesta es no"), "si dudas, la respuesta es no", dur=4.6),
]

# ================================================================== N.º 11 · una entrada al día
P11 = [
    rotN(11, "una entrada al día por mazmorra"),
    st(lev(T("todas las mazmorras tienen un bloqueo"), 13.0, H.bloqueo, "bloqueo de 24 h",
        rel=(T("todas las mazmorras tienen un bloqueo") + 1.4, T("Cada entrada cuenta")), xy=(1500, 480))),
    dato(T("Un jugador de nivel sesenta no puede"), "achievement_level_60", "EL 60 NO ENTRA CON TU GRUPO", (330, 760), dur=7.0),
    dato(T("una experiencia casi nula"), "ability_warrior_innerrage", "NIVEL MUY ALTO EN EL GRUPO = XP ≈ 0", (330, 860), dur=5.0),
    veredicto(T("una vida perdida"), "un día perdido… o una vida", dur=3.6),
    dato(T("el tanque vale más que nunca"), "inv_shield_06", "EL TANQUE VALE MÁS QUE NUNCA", (330, 760), dur=5.0),
    cm("UgzfeaAq_fXt4uNmRNN4AaABAg", T("Tu.gnomo.favorito escribió"), T("Binchilling escribió") - .3),
    cm("UgwMjG7iWOMWBHFdz-94AaABAg", T("Binchilling escribió"), T("Una entrada al día, una vida") - .1),
    sello(T("Solo que ahora termina en el Monasterio"), "FIN… DEL MAGO", (1420, 320), dur=3.6, color=S_GRIS),
    veredicto(T("Una entrada al día, una vida"), "una entrada, una vida, armadura de tela", dur=4.6),
]

# ================================================================== N.º 10 · huye al borde
P10 = [
    rotN(10, "huye hacia el borde de su zona"),
    lev(T("la mayoría de los enemigos vuelven"), 30.0, H.correa, "correa: huir al borde",
        rel=(T("Ahora la huida tiene una meta") + 1.5, T("Huir hacia otro grupo")), xy=(960, 520)),
    dato(T("cada golpe tuyo le recuerda"), "ability_warrior_charge", "NO ATAQUES MIENTRAS HUYES", (330, 860), dur=5.0),
    dato(T("Un golpe por detrás"), "spell_frost_frostnova", "GOLPE POR DETRÁS = ATURDIDO", (1250, 860), dur=6.0),
    sello(T("con media vida, no con"), "HUYE CON MEDIA VIDA", (1300, 420), dur=4.6, color=S_ORO),
    sello(T("con un diez por ciento de vida"), "CON 10 %: TARDE", (960, 420), dur=3.6),
]

# ================================================================== N.º 9 · cuevas
P9 = [
    rotN(9, "nunca entres a una cueva sin la salida"),
    dato(T("los enemigos reaparecen detrás"), "spell_shadow_summonvoidwalker", "REAPARECEN DETRÁS DE TI", (330, 860), dur=5.0),
    dato(T("La tercera causa de muerte"), "inv_misc_bone_humanskull_01", "3.ª CAUSA DE MUERTE", (330, 760), dur=9.0),
    placa(T("Aquelarre del Filo Ardiente"), "Aquelarre del Filo Ardiente", (960, 300), sub="Durotar · nivel 10", dur=7.0,
          color=(230, 50, 40)),
    sello(T("casi cuarenta y cinco mil"), "≈ 45 000", (1420, 320), dur=3.6),
    dato(T("la Mina Abisal y la Cantera"), "inv_pick_02", "MINA ABISAL · CANTERA DE JASPE", (1250, 860), dur=6.0),
    veredicto(T("Es una trampa"), "si no sabes la salida, es una trampa", dur=4.0),
    dato(T("limpia el camino de vuelta"), "ability_rogue_sprint", "LIMPIA LA VUELTA ANTES DEL FONDO", (330, 860), dur=6.0),
]

# ================================================================== N.º 8 · aguante
P8 = [
    rotN(8, "el aguante vale el doble que el daño"),
    lev(T("cada punto de aguante ahora da"), 12.0, L.rangos, "rangos aguante", rel=(T("cada punto de aguante ahora da", .6),),
        xy=(1250, 420), icono="spell_holy_wordfortitude", titulo="AGUANTE", sub="vida por cada punto",
        filas=[("por punto: 10 → 15", 50, True)]),
    sello(T("pegan un veinte por ciento más"), "ENEMIGOS +20 %", (1500, 820), dur=3.6),
    dato(T("En las mazmorras de nivel cincuenta"), "inv_misc_key_13", "MAZMORRAS 50+: +10 %", (330, 860), dur=4.6),
    sello(T("te compra los dos segundos"), "2 SEGUNDOS PARA ESCAPAR", (1420, 320), dur=4.0, color=S_VERDE),
    dato(T("las vendas, la comida y las pociones"), "inv_misc_bandage_12", "VENDAS · COMIDA · POCIONES +25 %", (330, 860), dur=6.4),
    dato(T("Sube Primeros auxilios"), "spell_holy_sealofsacrifice", "PRIMEROS AUXILIOS DESDE EL PRINCIPIO", (1250, 860), dur=6.4),
    veredicto(T("sentada, comiendo"), "muerto sentado, con el enemigo a sus pies", dur=4.4),
]

# ================================================================== N.º 7 · botón de escape
P7 = [
    rotN(7, "conoce tu botón de escape"),
    esc(T("El cazador tiene Fingir muerte"), [("ability_rogue_feigndeath", "Fingir\nmuerte"), ("ability_vanish", "Esfumar"),
                                              ("spell_frost_frostnova", "Nova de\nescarcha"), ("spell_arcane_blink", "Traslación"),
                                              ("ability_golemthunderclap", "Grito\nintimidador")],
        dur=12.0, paso=2.0, xy=(960, 300)),
    esc(T("El tauren tiene Pisotón"), [("ability_warstomp", "Pisotón\nde guerra"), ("ability_ambush", "Fusión de\nlas sombras")],
        dur=6.0, paso=2.4, xy=(960, 300)),
    esc(T("Una Poción de acción libre"), [("inv_potion_04", "Acción\nlibre"), ("trade_engineering", "Muñeco-\ndiana")],
        dur=12.0, paso=5.0, xy=(960, 300)),
    sello(T("llega tarde"), "EN LA BOLSA = TARDE", (1300, 760), dur=3.4),
    dato(T("el paladín tiene Escudo divino"), "spell_holy_divineintervention", "ESCUDO DIVINO + PIEDRA DE HOGAR", (330, 760), dur=8.0),
    sello(T("aquí está prohibido"), "BURBUJA Y A CASA: PROHIBIDO", (1420, 320), dur=4.0, tam=.85),
    sello(T("cuatrocientos mil cazadores"), "+400 000 CAZADORES", (1300, 420), dur=4.6, tam=.95),
    sello(T("la clase que más gente jugaba"), "LA MÁS JUGADA", (1300, 760), dur=3.0, color=S_GRIS),
    cm("UgyDYtCJ_uWgwbXlLYB4AaABAg", T("ValentinCabreraDelgado, cazador"), E1["p7"] - .4),
]

# ================================================================== N.º 6 · élites que patrullan
P6 = [
    rotN(6, "aprende el nombre de los élites"),
    st(sello(T("Hogger, el gnoll"), "HOGGER · ÉLITE 11", (960, 190), dur=5.0, color=S_ROJO, giro=-4, tam=.85)),
    dato(T("con dos o tres jugadores"), "inv_banner_03", "2-3 JUGADORES O VUELVE AL 14", (330, 860), dur=5.0),
    st(sello(T("el Hijo de Arugal"), "HIJO DE ARUGAL · ÉLITE", (960, 190), dur=5.0, color=S_ROJO, giro=-4, tam=.85)),
    sello(T("más de siete mil"), "+7 000", (1420, 320), dur=3.4),
    st(sello(T("Mor'Ladim y Tiritas"), "MOR'LADIM · TIRITAS · ÉLITES 35", (960, 190), dur=5.6, color=S_ROJO, giro=-4, tam=.75)),
    sello(T("más de dos mil muertos"), "+2 000 CADA UNO", (1420, 320), dur=3.4),
    veredicto(T("no se pelea"), "si uno aparece, se le deja pasar", dur=4.0),
    cm("Ugy18BRABolyX834gaJ4AaABAg", T("shukenzeleider escribió"), E1["p6"] - .4),
]

# ================================================================== N.º 5 · misiones naranjas y rojas
P5 = [
    rotN(5, "misión naranja o roja: para después"),
    dato(T("El color de la misión"), "inv_misc_note_01", "NARANJA / ROJA = MÁS NIVEL QUE TÚ", (330, 760), dur=6.0),
    sello(T("te van a pegar más fuerte"), "ESQUIVAN · PEGAN · RESISTEN", (1300, 420), dur=4.4, tam=.85),
    sello(T("una moneda al aire"), "UNA MONEDA AL AIRE", (1420, 320), dur=3.6, color=S_GRIS),
    cm("UgyuZtXv7-NpQbF79oh4AaABAg", T("Rykant escribió"), T("En Hardcore, saltarse una misión") - .2),
    veredicto(T("saltarse una misión no es perder"), "saltarse una misión es lo más barato", dur=4.4),
]

# ================================================================== N.º 4 · el agua
P4 = [
    rotN(4, "el agua mata casi tanto como los jugadores"),
    sello(T("más de treinta y tres mil"), "33 277 AHOGADOS", (1300, 420), dur=4.4),
    dato(T("la octava causa"), "inv_misc_bone_humanskull_01", "8.ª CAUSA DE MUERTE", (330, 860), dur=4.4),
    lev(T("Bajo el agua tienes una barra"), 36.0, H.respiracion, "respiración y fatiga",
        rel=(T("aparece otra barra, la de fatiga"), T("vuelve antes de la mitad")), xy=(960, 520)),
    dato(T("lleva un Elixir de respiración acuática"), "spell_shadow_demonbreath", "ELIXIR DE RESPIRACIÓN ACUÁTICA", (330, 860), dur=5.0),
    sello(T("se te caiga la conexión"), "DESCONEXIÓN BAJO EL AGUA", (1450, 950), dur=4.0, tam=.75),
]

# ================================================================== N.º 3 · la conexión
P3 = [
    rotN(3, "tu conexión es parte de tu personaje"),
    sello(T("Blizzard no devolvía personajes"), "NO SE DEVOLVÍAN", (1300, 420), dur=4.0),
    dato(T("Solo abrió una excepción"), "spell_holy_resurrection", "EXCEPCIÓN: ATAQUE MASIVO · A SU CRITERIO", (330, 860), dur=7.0),
    dato(T("el wifi que se corta"), "inv_misc_gear_01", "WIFI · ACTUALIZACIÓN · BATERÍA", (1250, 860), dur=6.0),
    sello(T("Juega con cable"), "JUEGA CON CABLE", (1420, 320), dur=3.4, color=S_VERDE),
    veredicto(T("por culpa del router"), "sesenta niveles por culpa del router", dur=4.4),
]

# ================================================================== N.º 2 · los primeros niveles
P2 = [
    rotN(2, "los primeros niveles son los más peligrosos"),
    sello(T("la muerte promedio fue a nivel diez"), "MUERTE PROMEDIO: NIVEL 10", (1300, 420), dur=4.6, tam=.9),
    dato(T("La zona que más mató"), "inv_misc_bone_humanskull_01", "ELWYNN: ≈ 128 000", (330, 760), dur=8.0),
    dato(T("la mitad de nivel siete o menos"), "achievement_level_60", "LA MITAD: NIVEL 7 O MENOS", (330, 860), dur=5.0),
    sello(T("casi sesenta y ocho mil muertes"), "MINERO KÓBOLD ≈ 68 000", (1420, 320), dur=3.6),
    dato(T("el trampero Defias"), "inv_misc_bandana_03", "TRAMPERO DEFIAS: 40 000+", (1250, 760), dur=5.0),
    dato(T("el wendigo de Dun Morogh"), "inv_misc_pelt_bear_03", "WENDIGO: 35 000", (1250, 860), dur=5.0),
    sello(T("más de ocho mil quinientos"), "8 500+ · UN SOLO ENEMIGO", (1300, 420), dur=4.0, tam=.9),
    veredicto(T("nada de nivel cinco te puede matar"), "«nada de nivel 5 me mata»", dur=4.0),
    cm("Ugxi-k2Lw9baH24ONOl4AaABAg", T("Maironqt escribió"), E1["p2"] - .4),
    sello(T("Si sales"), "SI SALES", (1300, 760), dur=2.6, color=S_GRIS),
]

# ================================================================== N.º 1 · el suelo
P1 = [
    rotN(1, "respeta las alturas"),
    sello(T("Es el suelo"), "EL SUELO", (1300, 420), dur=3.0, tam=1.1),
    lev(T("más de setenta y cuatro mil"), 9.0, H.altura, "altura: caída", rel=(T("Más que cualquier bicho"),), xy=(1520, 520)),
    dato(T("Los ascensores de Cima del Trueno"), "inv_misc_map_01", "ASCENSORES: TRUENO · ENTRAÑAS", (330, 860), dur=8.0),
    sello(T("casi cuatro de cada diez muertes"), "MIL AGUJAS: 4 DE CADA 10 = EL MUNDO", (1260, 420), dur=5.6, tam=.8),
    dato(T("Baja por el camino"), "ability_rogue_sprint", "CAMINO · ASCENSOR QUIETO · SIN SALTOS", (330, 860), dur=7.0),
    dato(T("si eres cielonato"), "spell_magic_featherfall", "CIELONATO: CAÍDA LENTA 10 S / 2 MIN", (1250, 860), dur=8.0),
    veredicto(T("no te fíes"), "dos minutos en lo alto de una montaña", dur=4.0),
]

# ================================================================== CIERRE
CIERRE = [
    sello(T("suscríbete al canal y compártela"), "SUSCRÍBETE · COMPÁRTELA", (960, 190), dur=3.4, color=S_ORO, giro=-4, tam=.9),
    atlm(E0["cierre"] + .3, 6.0, lambda im, dt, du, m: B.barra_lista(im, dt, PUESTOS_B, 1, False, dur=du), "barra final"),
    dato(T("Cuéntame en los comentarios"), "inv_letter_15", "QUÉ CLASE LLEVAS AL HARDCORE", (1080, 760), dur=6.0),
    sello(T("No por un ascensor"), "NO POR UN ASCENSOR", (1420, 320), dur=3.4, color=S_GRIS),
]

# ------------------------------------------------------------------ PEGATINAS (íconos reales ×4 con ESRGAN)
_HUECOS_P = [(a, b) for _n, (a, b) in ORD]
PEGS = [("La Piedra de alma del brujo", "o_piedra_alma", "Piedra de alma"), ("la Reencarnación del chamán", "o_reencarnacion", "Reencarnación"),
        ("como fantasma", "o_resurreccion", "Fantasma"), ("ni comprar o vender en la subasta", "o_bolsa", "Sin comercio"),
        ("buscar recetas", "o_comida", "Pesca y recetas"),
        ("escribir barra pe ve pe", "o_pvp", "/pvp"), ("una ristra de orejas", "o_oreja", "Ristra de orejas"),
        ("bloqueo de al menos veinticuatro", "o_llave", "Bloqueo 24 h"), ("el tanque vale más", "o_aguante", "Tanque"),
        ("cuando sales de ella", "o_sprint", "Sal de su zona"), ("aturdido, más lento", "o_reloj", "Aturdido"),
        ("Entra con un plan", "o_mapa", "Plan de salida"), ("quince puntos de vida", "o_aguante", "Aguante = 15"),
        ("Una venda cura", "o_venda", "Venda"), ("Primeros auxilios desde", "o_primeros_auxilios", "Primeros auxilios"),
        ("Fingir muerte; el pícaro", "o_fingir", "Fingir muerte"), ("Esfumar", "o_esfumar", "Esfumar"),
        ("Nova de escarcha y Traslación", "o_nova", "Nova de escarcha"), ("Grito intimidador", "o_grito", "Grito intimidador"),
        ("Pisotón de guerra", "o_pisoton", "Pisotón de guerra"), ("Fusión de las sombras", "o_fusion", "Fusión de las sombras"),
        ("acción libre te salva", "o_accion_libre", "Poción de acción libre"), ("un Muñeco-diana", "o_ingenieria", "Ingeniería"),
        ("la Piedra de hogar", "o_hogar", "Piedra de hogar"), ("Escudo divino, pero", "o_escudo_divino", "Escudo divino"),
        ("practica Fingir muerte", "o_fingir", "Practícalo"), ("Hogger, el gnoll", "o_gnoll", "Hogger"),
        ("los enemigos te van a esquivar", "o_carta", "Misión naranja"), ("una barra de respiración", "o_respiracion", "Respiración"),
        ("Elixir de respiración acuática", "o_respiracion", "Respiración acuática"), ("sal a una ciudad", "o_hogar", "A la ciudad"),
        ("sin vendas, sin escape", "o_venda", "Sin vendas"), ("caída lenta", "o_caida_lenta", "Caída lenta")]

_SLOTS = [(.86, .30), (.14, .34), (.86, .64), (.14, .64), (.86, .47), (.14, .49), (.50, .28)]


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
    if any(a - .5 < _en < b + .5 for a, b in _HUECOS_P):
        _PEG_SIN.append(_frase); continue
    for _x, _y in _SLOTS:
        _bx = (_x * 1920 - 200, _y * 1080 - 200, _x * 1920 + 200, _y * 1080 + 230)
        if not any(t0 < _en + _dur + .3 and _en - .3 < t1 and _choca(_bx, c) for t0, t1, c in _CAJAS):
            PEGATINAS.append(pv(_en, _slug, _tit, dur=_dur, x=_x, y=_y, tam=300))
            _CAJAS.append((_en, _en + _dur, _bx)); break
    else:
        _PEG_SIN.append(_frase)

# ------------------------------------------------------------------ capa 2D anclada sobre G1 (anclas zona_* de atlas/render/G1.anclas.json)
_ZG1 = [("baldios", "Los Baldíos", 83434), ("durotar", "Durotar", 78608), ("costa_oscura", "Costa Oscura", 77331),
        ("teldrassil", "Teldrassil", 68005), ("argenteos", "Bosque de Argénteos", 32947), ("dun_morogh", "Dun Morogh", 97608),
        ("poniente", "Páramos de Poniente", 110043), ("elwynn", "Bosque de Elwynn", 127819)]


def fx_anclas(toma, pieza):
    import cv2 as _cv2
    import numpy as _np
    if toma not in HAY:
        return []
    g0, g1 = _TOMAS_L[toma]
    ruta = os.path.join(_D, "atlas", "render", toma + ".anclas.json")
    cache = {}

    def fn(dt, dur, m):
        if "an" not in cache:
            a_ = _json.load(open(ruta, encoding="utf-8"))
            cache["an"], cache["fps"] = a_["anclas"], a_["fps"]
        an = cache["an"]
        k = min(max(int(round(dt * cache["fps"])), 0), len(an) - 1)

        def Q(i):
            v = an[k].get(i)
            return (v[0], v[1]) if v and v[2] and 0 <= v[0] < 1920 and 0 <= v[1] < 1080 else None
        im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        pieza(im, dt, Q)
        return _cv2.cvtColor(_np.array(im), _cv2.COLOR_RGBA2BGRA)
    return [dict(tipo="mg", fn=fn, en=g0, dur=round(g1 - g0, 2), x=.5, y=.5, sale=.01, nombre=f"anclas {toma} cifras de muertes",
                 ver=1.0, sobre_toma=True)]


def _g1(im, dt, Q):
    """[Neon 21-dic-2026] Capa 2D AAA de G1: placas forjadas con línea guía, anti-colisión real y blasones sin solapes."""
    cal = M.icono("inv_misc_bone_humanskull_01", 40)
    vis = dt < 3.5 or dt > 6.3                     # durante la losa de Elwynn (3D a ras) no hay cifras encima
    fijas = []
    if dt >= 6.90:
        fijas.append((600, 48, 1320, 192))         # reserva cabecera para «≈ 3 000 000 MUERTOS» (entra al asentarse el mapa: cero roce en 34.9s)
    if dt >= 8.0:
        fijas.append((720, 882, 1200, 1012))       # reserva pie para «15 REGLAS»
    activos = []
    for i, (z, _nom, n) in enumerate(_ZG1):
        t_ent = .3 + i * .38
        if dt < t_ent or not vis:
            continue
        q = Q("zona_" + z)
        if q is None:
            continue
        dest = (z == "elwynn")
        s = f"{n:,}".replace(",", " ")
        # Desplazamiento inteligente hacia el mar cercano para no tapar el texto «REINOS DEL ESTE» ni las lápidas
        dx = -84 if z == "teldrassil" else (-92 if q[0] < 960 else (112 if z in ("elwynn", "dun_morogh") else -96 if z == "poniente" else 88))
        dy = -42 if z == "teldrassil" else (-56 if not dest else -66)
        w_est = (210 if dest else 172)
        h_est = (60 if dest else 50)
        activos.append((z, n, s, dt - t_ent, q, dest, [q[0] + dx, q[1] + dy, w_est, h_est]))
    if activos:
        pos = A.resolver_colisiones([a[6] for a in activos], fijas=fijas, limites=(36, 36, 1884, 1044), pad=12)
        for (z, n, s, dt_z, q, dest, _), xy in zip(activos, pos):
            A.placa_dato(im, dt_z, xy, cal, s, ancla_xy=q, destacar=dest, proporcion=n / 127819.0, solo="linea")
        for (z, n, s, dt_z, q, dest, _), xy in zip(activos, pos):
            A.placa_dato(im, dt_z, xy, cal, s, ancla_xy=q, destacar=dest, proporcion=n / 127819.0, solo="placa")
    if dt >= 6.90:
        A.sello(im, dt - 6.90, (960, 118), texto="≈ 3 000 000 MUERTOS", dur=3.10, color=(146, 36, 30), giro=-2, tam=.82)
    if dt >= 8.0:
        A.sello(im, dt - 8.0, (960, 948), texto="15 REGLAS", dur=2.0, color=S_ORO, giro=-2, tam=.92)


import json as _json2  # noqa: E402
try:
    _TOMAS_L = _json2.load(open(os.path.join(_D, "atlas", "tomas", "_lista.json"), encoding="utf-8"))
except (OSError, ValueError):
    _TOMAS_L = {}
CAPA_G1 = fx_anclas("G1", _g1)
_T45 = T("casi cuarenta y cinco mil") - _TOMAS_L.get("P9", [0, 0])[0]


def _p9(im, dt, Q):
    q = Q("cifra")
    q = q or (1300, 300)
    if 0 <= dt - _T45 <= 6.0:
        A.sello(im, dt - _T45, (min(max(q[0], 330), 1590), max(160, q[1] - 60)), texto="≈ 45 000 MUERTOS", dur=6.0, color=S_ROJO, giro=-5, tam=.8)


CAPA_G1 = CAPA_G1 + fx_anclas("P9", _p9)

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
    if d.get("sobre_toma"):
        return True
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


GANCHO = [d for d in GANCHO if _libre(d)]

CAMARA = {}
FUNDIDO = {}
FX = [TOMAS, CAPA_G1, PEGATINAS, GANCHO, P15, P14, P13, P12, P11, P10, P9, P8, P7, P6, P5, P4, P3, P2, P1, CIERRE, BARRA]
FX = [d for grupo in FX for x in grupo for d in (x if isinstance(x, list) else [x])]
# 13-dic: con el piso de 20 % hay tomas Atlas en todo el primer 70 %; ningún MG/sello/barra/pegatina se monta sobre su capa 2D
_TOM = {id(d) for x in TOMAS + CAPA_G1 for d in (x if isinstance(x, list) else [x])}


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

ROTULOS = []
SFX = {}
# sonido debajo del narrador (§R16/R17): golpe en cada sello (2 variantes alternadas) y sonidos del juego donde la voz
# habla de misión / subir de nivel / montura.
PISTAS = []
_k = 0
for _d in FX:
    if _d.get("nombre", "").startswith("atlas sello") and isinstance(_d.get("en"), (int, float)):
        PISTAS.append(dict(sfx="sello" if _k % 2 else "sello_a", en=round(_d["en"] + .25, 2), vol=.35)); _k += 1
PISTAS += [dict(sfx="wow_subir_nivel", en=T("Nos vemos en la próxima"), vol=.25)]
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
