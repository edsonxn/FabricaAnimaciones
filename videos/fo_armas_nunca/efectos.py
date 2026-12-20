# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Las 15 ARMAS de Fallout que NUNCA debiste tener» (SECUENCIA YT, Radio Yermo, 19-dic-2026).
REGLA DE ORO (tes_secretos_40) + receta del canal: kit Pip-Boy `nucleo/mg_fo.py` con 4 animaciones NUEVAS (R48, 19-dic):
`F.consola` (la consola de desarrollo de Bethesda que baja desde arriba y teclea el `player.additem` real de cada arma
recortada, con el sello SOLO CONSOLA), `F.desborde` (dos barras de daño en la misma regla: la del arma rara raja el panel y
se sale por la derecha, «×N FUERA DE ESCALA»), `F.cadencia` (un segundo de fuego a cámara lenta: 3 casquillos del rifle Gauss
contra las 168 rayas del Faderator) y `F.ventana` (la ventana de segundos para robarle el prototipo a Terry: la barra se
vacía y el botón [E] ROBAR se pulsa). Tomas de mapa = Kit ATLAS 3D (sesión Gavilán, atlas/final/<n>.mp4 con el HUD); sin MG
encima de ellas. Cifras: fallout.wiki (fuentes_wiki/*.txt). Revisión: «fx --seco» y «fx hoja» con FAB_FX_FINAL=1, por turno.py.
"""
import json
import os

import mg_fo as F
F._panel.__defaults__ = (36, .90)   # 20-dic (§R72, revisor): placas casi opacas en este video; sobre cielo blanco no se leían
import peg_estilos as PE

CAMARA = {}
FUNDIDO = {}

_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
TEMA_PEG = "fo"
_CJ = os.path.join(_PEG, "_caras.json")
_CARAS = json.load(open(_CJ, encoding="utf-8")) if os.path.exists(_CJ) else {}


def P(slug):
    return os.path.join(_PEG, slug + ".png")


def pv(en, slug, titulo, dur=4.0, x=.18, y=.62, tam=380, **anim):
    import peg_anim as PA
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, **anim)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def rel(en, slug, nombre=None, sub=None, dur=4.0, x=.76, y=.52, tam=520):
    return dict(tipo="mg", fn=PE.reliquia(P(slug), nombre, sub, tam, tema=TEMA_PEG), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.6, x=.16, y=.66, tam=300, zoom=2.2):
    """Camafeo de personaje con la CARA (R44): foco en el centro de cara medido (pegatinas/_caras.json)."""
    cx, cy = _CARAS.get(slug, (.5, .22))
    return dict(tipo="mg", fn=PE.camafeo(P(slug), nombre, tam, (cx, cy, zoom), tema=TEMA_PEG), en=en, dur=dur, x=x, y=y,
                sale=.3, nombre="pegatina " + slug, ver=1.0)


def com(en, id_com, dur=7.0, x=.34, y=.30, giro=-2.0):
    """Tarjeta del comentario (R18/R50/R74): el id va junto al nombre que lee la voz (guion.py, cabecera)."""
    return dict(tipo="mg", fn=F.pegatina(P("com_" + id_com), None, 760, giro=giro), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina com_" + id_com, ver=1.0)


def mg_en(fn, en, dur, nombre, x=.5, y=.5, marcas=None):
    d = dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)
    if marcas:
        d["marcas"] = list(marcas)
    return d


def puesto(en, n, titulo, sub, dur=3.4):
    return mg_en(F.puesto(n, titulo, sub, 15, cab="ARSENAL PROHIBIDO"), en, dur, f"puesto {n}", y=.20)


def av(en, texto, sub=None, icono=None, dur=3.2, x=.70, y=.13):
    return mg_en(F.aviso(texto, sub, icono=icono), en, dur, "aviso " + texto, x=x, y=y)


def cont(en, valor, unidad, titulo, desde=0, dur=3.4, x=.76, y=.30):
    return mg_en(F.contador(valor, unidad, titulo, desde=desde), en, dur, "contador " + titulo, x=x, y=y)


def cons(en, lineas, dur=5.6, cab=None, sello="SOLO CONSOLA", marcas=None):
    return mg_en(F.consola(lineas, sello=sello, cab=cab), en, dur, "consola " + lineas[0][0], y=.17, marcas=marcas)


def fic(en, nombre, filas, texto=None, cab="INV · ARMAS", dur=4.6, x=.74, y=.46, marcas=None):
    return mg_en(F.ficha(nombre, filas, texto, cab), en, dur, "ficha " + nombre, x=x, y=y, marcas=marcas)


FX = [
    # (20-dic) Dentro de las tomas Atlas T1-T6 (p15-p10) no va capa propia: los datos los lleva el 2D de Gavilán; quedan
    # solo el interruptor (p15_2) y las dos consolas (p12_2, p11_3) en ventanas de _ventanas.json.
    # ================= GANCHO: el rifle del programador (lo mejor primero)
    av("Buenos días, Yermo", "RADIO YERMO · EN EL AIRE", "Hoy: el arsenal cerrado con llave", icono="rad", dur=3.6),
    mg_en(F.cadencia("The Faderator", 168, ("Rifle Gauss (normal)", 3)), "con un rifle que dispara", 6.4, "cadencia Faderator",
          y=.50, marcas=["ciento sesenta y ocho"]),
    pv("Y el rifle lleva su apellido", "a_faderator", "THE FADERATOR", dur=3.4, x=.74, y=.62, tam=560),
    av("quince armas de Fallout", "ARSENAL PROHIBIDO", "15 armas · Fallout 3 · New Vegas · Fallout 4", dur=3.6),
    pv("Empezamos con una granada bendita", "a_holyfrag", "GRANADA SANTA", dur=2.8, x=.82, y=.60, tam=320),

    # ================= 15 · GRANADA FRAGMENTACIÓN SAGRADA (Searchlight)
    puesto("Número quince", 15, "Granada fragmentación sagrada", "Fallout: New Vegas · Campamento Searchlight"),
    mg_en(F.interruptor(["3 granadas santas", "Daño de explosión: 800"], ["2 minibombas nucleares", "Y te vas contento"]),
          "Solo aparecen si", 7.0, "interruptor Yermo Salvaje", y=.50, marcas=["Yermo Salvaje", "Sin él", "dos minibombas"]),
    av("no escapas de tu propia explosión", "+800 DAÑO", "A ti también", icono="rad", dur=3.0),

    # ================= 14 · LANZA DE FUEGO (el ovni)
    puesto("Número catorce", 14, "Lanza de fuego", "Fallout 3 · cae del cielo una vez por partida"),
    pv("La Lanza de fuego", "a_firelance", "LANZA DE FUEGO", dur=3.0, x=.70, y=.56, tam=820),   # §R69: sin clip del arma → pegatina GRANDE
    pv("Un ovni revienta sobre tu cabeza", "a_firelance", "LANZA DE FUEGO", dur=3.6, x=.76, y=.60, tam=560),
    com("Jair nos pidió", "Ugy3MM3uxKK1c5mAia54AaABAg", dur=8.0),

    # ================= 13 · LA ESPADA DE LILY (Jacobstown)
    puesto("Número trece", 13, "Espada de vertibird de Lily", "Fallout: New Vegas · Jacobstown"),
    com("Cristian nos pidió", "Ugx1gwrNDPIU8kh-hSd4AaABAg", dur=8.0),

    cam("La abuela del Mojave no presta", "c_lily", "Lily", dur=3.6, x=.80, y=.48),
    # ================= 12 · GRANADA CEBO PARA MIRELURKS
    puesto("Número doce", 12, "Granada cebo para mirelurks", "Fallout 3 · recortada"),
    cons("Sigue en los archivos", [("player.additem 00030664 1", "Mirelurk Bait Grenade (1) añadido")], dur=5.0,
         cab="CONSOLA · FALLOUT 3"),
    com("MRskuuull quiere", "UgyLDpTRDVgVw5A9kSp4AaABAg", dur=8.0),

    # ================= 11 · ARTILLERÍA DE NELLIS
    puesto("Número once", 11, "Artillería de Nellis", "Fallout: New Vegas · recortada"),
    cons("Nadie sabe para qué la hicieron", [("player.additem 001003B1 1", "Nellis Artillery (1) añadido")], dur=4.0,
         cab="CONSOLA · NEW VEGAS"),
    com("Dave nos escucha", "Ugxd4I9CaZL1jIUk-Kt4AaABAg", dur=8.0),

    pv("Un cañón sin propósito", "l_boomers", "LOS BOOMERS", dur=3.6, x=.76, y=.60, tam=480),
    # ================= 10 · LA PISTOLA DE SONORA CRUZ
    puesto("Número diez", 10, "La pistola de Sonora Cruz", "Fallout 3 · cuartel de los Reguladores"),
    pv("con ayuda de Albóndiga", "c_dogmeat", "EL TRUCO DE ALBÓNDIGA", dur=3.4, x=.80, y=.58, tam=360),
    com("Paul nos escucha", "Ugyyl4xhEPY_qz_9lcx4AaABAg", dur=8.0),

    # ================= 9 · EL LÁSER DE LIBERTY PRIME
    puesto("Número nueve", 9, "El láser de Liberty Prime", "Fallout 3 · el robot de la Hermandad"),
    rel("el robot gigante de la Hermandad", "c_liberty", "Liberty Prime", "Hermandad del Acero", dur=3.6, x=.78, y=.50, tam=520),
    cont("nueve millones seiscientas", 9674000, "CHAPAS", "Valor · Liberty Laser", dur=4.4, x=.70, y=.32),
    av("en tus manos es invisible", "ARMA EQUIPADA: LIBERTY LASER", "No se ve · dispara en automático", dur=4.0, x=.30),

    pv("Nueve millones de chapas, y ni siquiera se ve", "c_liberty", "LIBERTY PRIME", dur=3.6, x=.80, y=.58, tam=420),
    # ================= 8 · PROTOTIPO DEL RIFLE DEL FERROCARRIL
    puesto("Número ocho", 8, "Prototipo del rifle del Ferrocarril", "Fallout 4 · cuartel del Ferrocarril"),
    cam("Tom el Chapuzas", "c_tinkertom", "Tom el Chapuzas", dur=3.8, x=.16, y=.64),
    mg_en(F.ventana("TERRY SE LEVANTA", "[E] ROBAR", "Prototipo del rifle del Ferrocarril · en el suelo", exito=True,
                    resultado="+1 PROTOTIPO DEL RIFLE DEL FERROCARRIL"),
          "Ese prototipo solo existe", 7.4, "ventana Terry", y=.50, marcas=["es tuyo"]),
    fic("¿El premio?", "Prototipo del rifle", [("Daño", "1"), ("Cargador", "1 clavo"), ("Modificaciones", "Ninguna")], dur=5.6),

    pv("Dispara más lento que el rifle normal", "a_railway", "RIFLE DEL FERROCARRIL", dur=3.4, x=.24, y=.66, tam=520),
    cam("con un agente, Terry", "c_terry", "Terry", dur=3.4, x=.88, y=.80),
    # ================= 7 · WAZER WIFLE
    puesto("Número siete", 7, "Wazer Wifle", "Fallout 4 · y Fallout 3"),
    cam("tu propio hijo, el niño sintético", "c_shaun", "Shaun", dur=3.8, x=.16, y=.64),
    pv("un rifle láser que nunca", "a_wazer_f4", "WAZER WIFLE", dur=3.6, x=.72, y=.50, tam=600),
    cam("Biwwy te vende", "c_biwwy", "Biwwy", dur=3.6, x=.16, y=.64),
    cont("por quinientas chapas", 500, "CHAPAS", "Wazer Wifle · Fallout 3", dur=3.2),

    pv("Biwwy te vende un rifle láser", "a_wazer_f3", "WAZER WIFLE · FALLOUT 3", dur=3.4, x=.76, y=.60, tam=520),
    # ================= 6 · AX90 FURY
    puesto("Número seis", 6, "AX90 Fury", "Fallout 4 · solo en la guía impresa"),
    pv("La guía oficial impresa", "i_guia", "GUÍA OFICIAL", dur=3.6, x=.22, y=.52, tam=470),
    pv("Automático, treinta y seis", "a_ax90", "AX90 FURY", dur=5.6, x=.30, y=.56, tam=780),   # §R69: sin clip del arma → pegatina GRANDE
    fic("Automático, treinta y seis", "AX90 Fury", [("Cargador", "36"), ("Daño", "24 + 24"), ("Vs. supermutantes", "+50 %")], dur=5.6),
    cons("Solo existe en los archivos", [("player.additem 001F61E8 1", "AX90 Fury (1) añadido")], dur=4.6, cab="CONSOLA · FALLOUT 4"),

    pv("Te vendieron el mapa del tesoro", "a_ax90", "AX90 FURY", dur=3.6, x=.76, y=.60, tam=560),
    # ================= 5 · EL REVÓLVER DEL FORASTERO MISTERIOSO
    puesto("Número cinco", 5, "El revólver del Forastero Misterioso", "Fallout 3 · New Vegas"),
    pv("Su revólver Mágnum", "a_magnum_ms", "MÁGNUM .44", dur=1.6, x=.80, y=.62, tam=440),
    mg_en(F.desborde("Revólver del Forastero", ("Revólver .44 Mágnum", 36), ("Del Forastero Misterioso", 9000)),
          "hace nueve mil de daño", 6.4, "desborde Forastero", y=.50),
    cont("no hace nada de daño", 0, "DAÑO", "En otras manos", desde=9000, dur=3.4, x=.68, y=.40),

    # ================= 4 · LAS ARMAS DE PRUEBA DE NEW VEGAS
    puesto("Número cuatro", 4, "Las armas de prueba de New Vegas", "Fallout: New Vegas · solo para los desarrolladores"),
    mg_en(F.desborde("Debug MegaPistol", ("Pistola de 9 mm", 16), ("Debug MegaPistol", 9999)),
          "La Debug MegaPistol", 9.6, "desborde MegaPistol", y=.50, marcas=["parece la pistola", "nueve mil novecientos"]),
    fic("Y The Disintegrator", "The Disintegrator", [("Daño por disparo", "1 000"), ("Daño por segundo", "+3 800"), ("Crítico", "Siempre")],
        dur=6.0),

    # ================= SUSCRIPCIÓN
    mg_en(F.rejilla("De cada 100 oyentes", 100, 4, "Solo 4 suscritos", cols=25), "de cada cien personas", 6.0,
          "rejilla suscritos", y=.50),
    com("SergeantDornan propone", "UgxwcM0H0SXezgq6Vg94AaABAg", dur=7.0),

    # ================= 3 · LA BALIZA DE SEGUIMIENTO
    puesto("Número tres", 3, "La baliza de seguimiento", "Fallout 4 · el submarino del puerto"),
    cam("un niño, Donny Kowalski", "c_donny", "Donny Kowalski", dur=3.8, x=.16, y=.40),
    cam("ayudas al capitán Zao", "c_zao", "Capitán Zao", dur=3.8, x=.16, y=.64),
    mg_en(F.botin("Regalo del capitán Zao", ["Baliza de seguimiento (3)"], 0), "te regala tres balizas", 3.6, "botín balizas",
          x=.74, y=.42),
    pv("Tiras una", "a_beacon", "BALIZA DE SEGUIMIENTO", dur=3.0, x=.80, y=.58, tam=360),
    av("Funciona aunque Zao esté muerto", "TAMBIÉN EN", "Far Harbor · Nuka-World", dur=3.6),

    pv("Un niño vio un monstruo", "c_donny", "DONNY TENÍA RAZÓN", dur=3.4, x=.20, y=.62, tam=360),
    # ================= 2 · EL CAÑÓN NUCLEAR
    puesto("Número dos", 2, "El cañón nuclear", "Fallout 4 · recortada"),
    cam("los robots del Constitution", "c_ironsides", "Ironsides", dur=3.6, x=.16, y=.64),
    pv("idéntico al Broadsider", "a_nuke", "BROADSIDER", dur=3.4, x=.74, y=.50, tam=560),
    cont("Dos mil trescientos cuarenta y nueve", 2349, "DAÑO", "Cañón nuclear", dur=3.6),
    cons("Solo está en un cofre", [("player.additem 00065DF2 1", "Nuke (1) añadido")],
         dur=6.0, cab="CONSOLA · FALLOUT 4"),

    pv("Dispara misiles nucleares", "a_mininuke", "MINIBOMBA NUCLEAR", dur=3.2, x=.22, y=.62, tam=360),
    # ================= 1 · THE FADERATOR
    puesto("The Faderator, el rifle del programador", 1, "The Faderator", "Fallout: New Vegas · la sala del programador"),
    rel("se hizo una sala escondida", "l_mentats", "Mentats Test Level", "La sala de Jason Fader", dur=4.4, x=.76, y=.50, tam=560),
    pv("Un salón como de refugio", "l_mentats", "MENTATS TEST LEVEL", dur=4.6, x=.70, y=.40, tam=560),
    av("Si intentas salir por cualquier puerta", "SALIDA BLOQUEADA", "Vuelves al principio", dur=3.4),
    fic("Por fuera es un rifle Gauss", "The Faderator", [("Daño", "120"), ("Disparos por segundo", "168"),
                                                         ("Daño por segundo", "20 160"), ("Munición", "Nunca baja")],
        dur=14.0, marcas=["Por dentro", "de tres en tres", "Veinte mil", "Y la munición"]),
    av("Cada expansión grande", "EN LOS 5 DLC", "Una copia idéntica", dur=3.4),

    rel("Hay quien deja su firma", "a_faderator", "The Faderator", "La firma de Jason Fader", dur=4.6, x=.74, y=.52, tam=600),
    # ================= CIERRE
    av("en Crónicas de Tamriel", "CRÓNICAS DE TAMRIEL", "Lo que Skyrim no te dice", dur=4.0, x=.74, y=.24),
    com("Óscar nos escribió", "Ugwnuaf4pX4Qo4Qzzvx4AaABAg", dur=7.0, y=.40),
]

# ---------------------------------------------------------------- TOMAS 3D del Kit Atlas (atlas/final/<n>.mp4 = render + HUD)
_LISTA = os.path.join(_AQUI, "atlas", "tomas", "_lista.json")
_TOMAS = json.load(open(_LISTA, encoding="utf-8")) if os.path.exists(_LISTA) else {}
_ORD = sorted(_TOMAS.items(), key=lambda kv: kv[1][0])


def _fundido(i):
    n, (t0, t1) = _ORD[i]
    entra = sale = .4
    if i and _ORD[i - 1][1][1] > t0 - .05:
        entra = 0
    if i + 1 < len(_ORD) and _ORD[i + 1][1][0] < t1 + .05:
        sale = 0
    return entra, sale


_VENT = os.path.join(_AQUI, "atlas", "tomas", "_ventanas.json")
VENTANAS = json.load(open(_VENT, encoding="utf-8")) if os.path.exists(_VENT) else {}
_FV = .3


def _piezas(i):
    n, (t0, t1) = _ORD[i]
    e0, s0 = _fundido(i)
    out, p0 = [], t0
    for a, b, *_ in sorted(VENTANAS.get(n, [])):
        if a > p0 + .05:
            out.append([p0, a])
        p0 = max(p0, b)
    if t1 > p0 + .05:
        out.append([p0, t1])
    return [(p0, p1, e0 if abs(p0 - t0) < 1e-6 else _FV, s0 if abs(p1 - t1) < 1e-6 else _FV) for p0, p1 in out]


TOMAS = [dict(tipo="video", ruta=os.path.join(_AQUI, "atlas", "final", n + ".mp4"), de=p0, a=p1, desde=round(p0 - t0, 3),
              entra=ea, sale=sa, nombre=f"toma 3D {n}{'' if k == 0 else f' (sigue {k})'}")
         for i, (n, (t0, t1)) in enumerate(_ORD) if os.path.exists(os.path.join(_AQUI, "atlas", "final", n + ".mp4"))
         for k, (p0, p1, ea, sa) in enumerate(_piezas(i))]
FX = TOMAS + FX

# ---- SFX del JUEGO debajo del Profeta (pipboy/terminal del banco)
PISTAS = [dict(sfx="pipboy", en="Número " + n, vol=.80) for n in ("quince", "catorce", "trece", "doce", "once", "diez", "nueve", "ocho",
                                                                  "siete", "seis", "cinco", "cuatro", "tres", "dos")]
PISTAS += [dict(sfx="pipboy", en="The Faderator, el rifle del programador", vol=.80)]
PISTAS += [dict(sfx="terminal", en=e, vol=.9) for e in ("Sigue en los archivos", "Nadie sabe para qué la hicieron",
                                                         "Solo existe en los archivos", "Solo está en un cofre")]
