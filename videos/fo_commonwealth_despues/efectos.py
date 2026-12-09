# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Fallout 4: qué pasó con la Commonwealth DESPUÉS» (SECUENCIA YT, Radio Yermo, 6.º largo, 9-dic-2026).
REGLA DE ORO (tes_secretos_40) + receta del canal: kit Pip-Boy `nucleo/mg_fo.py` con 4 animaciones NUEVAS (R48, 9-dic):
`F.visiones` (naipes de Mamá Murphy, uno por facción; el del Instituto se agrieta), `F.palabras_prohibidas` (terminal que
escanea los 16 episodios: synth/Instituto/Ferrocarril/Minutemen = 0, y el inventario de utilería que sí sale),
`F.matriz_finales` (4 finales × «¿Prydwen en el cielo? / ¿Maxson vivo?»: quedan Hermandad y Minutemen) y `F.hermanos`
(Hancock ↔ McDonough, que resulta SYNTH; Nick ↔ DiMA con la misma voz).
Del kit vuelven CON CAMBIOS (nunca idénticas a fo_mojave_despues / fo_yermo_capital): radio con las emisoras de la
Commonwealth, cabecera «9 AÑOS DESPUÉS», `anios` 2077 → 2296, `antes_despues` juego → serie, objetivos, terminal y holocinta.
Tomas de mapa = Kit ATLAS 3D (sesión aparte; ventanas en atlas/tomas/_ventanas.json cuando existan).
    python fab.py fo_commonwealth_despues fx --seco      FAB_FX_FINAL=1 python fab.py fo_commonwealth_despues fx hoja
"""
import json
import os

import mg_fo as F
import peg_estilos as PE

CAMARA = {}   # el recorte de los subtítulos del juego va en guion.SECUENCIA["recorte_por"]
FUNDIDO = {}

_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
TEMA_PEG = "fo"
_fc = os.path.join(_PEG, "_caras.json")
_CARAS = json.load(open(_fc, encoding="utf-8")) if os.path.exists(_fc) else {}


def P(slug):
    return os.path.join(_PEG, slug + ".png")


def C(slug, zoom=1.0):
    cx, cy = _CARAS.get(slug, (.5, .3))
    return (cx, cy, zoom)


def pv(en, slug, titulo, dur=4.0, x=.18, y=.62, tam=380, **anim):
    import peg_anim as PA
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, **anim)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def rel(en, slug, nombre=None, sub=None, dur=4.0, x=.76, y=.52, tam=520):
    return dict(tipo="mg", fn=PE.reliquia(P(slug), nombre, sub, tam, tema=TEMA_PEG), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.2, x=.16, y=.66, tam=300, zoom=2.2):
    """Camafeo de personaje con la CARA (R44): foco en el centro de cara medido (pegatinas/_caras.json)."""
    cx, cy = _CARAS.get(slug, (.5, .22))
    return dict(tipo="mg", fn=PE.camafeo(P(slug), nombre, tam, (cx, cy, zoom), tema=TEMA_PEG), en=en, dur=dur, x=x, y=y,
                sale=.3, nombre="pegatina " + slug, ver=1.0)


def com(en, id_com, dur=7.0, x=.34, y=.30, giro=-2.0):
    """Tarjeta del comentario REAL (R18/R50), dentro de su capítulo."""
    return dict(tipo="mg", fn=F.pegatina(P("com_" + id_com), None, 760, giro=giro), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina com_" + id_com, ver=1.0)


def mg(fn, de, a, marcas, nombre, x=.5, y=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def mg_en(fn, en, dur, nombre, x=.5, y=.5, marcas=None):
    d = dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)
    if marcas:
        d["marcas"] = list(marcas)
    return d


def cap(en, n, titulo, sub, y=.30):
    """Entrada de cada capítulo (DATOS > MISIONES del Pip-Boy) con la cabecera de este video."""
    return mg_en(F.puesto(n, titulo, sub, total=13, cab="9 AÑOS DESPUÉS"), en, 3.8, f"capítulo {n}", y=y)


def ob(en, texto, sub=None, hecho=False, dur=3.6, x=.30, y=.20, marca=1.4, **kw):
    fn = F.objetivo(texto, sub, hecho=hecho, **kw)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG objetivo " + texto, ver=1.0,
                **({"marcas": [(en, marca)]} if hecho else {}))


def av(en, texto, sub=None, icono=None, dur=3.2, x=.30, y=.13):
    return mg_en(F.aviso(texto, sub, icono=icono), en, dur, "aviso " + texto, x=x, y=y)


def cont(en, valor, unidad, titulo, desde=0, dur=3.4, x=.76, y=.30):
    return mg_en(F.contador(valor, unidad, titulo, desde=desde), en, dur, "contador " + titulo, x=x, y=y)


def term(en, lineas, dur=5.0, titulo="ROBCO INDUSTRIES (TM) TERMLINK", y=.76, x=.5):
    return mg_en(F.terminal(lineas, titulo), en, dur, "terminal " + lineas[0], x=x, y=y)


def ad(en, nombre, antes, despues, dur=6.4, y=.30, x=.5, **kw):
    return mg_en(F.antes_despues(nombre, antes, despues, cab_a="FALLOUT 4 · 2287", cab_d="LA SERIE · 2296", **kw), en, dur,
                 "antes/después " + nombre, x=x, y=y)


def holo(en, titulo, lineas, autor=None, dur=6.0, y=.78, x=.5, **kw):
    return mg_en(F.holocinta(titulo, lineas, autor, **kw), en, dur, "holocinta " + titulo, x=x, y=y)


def ficha(en, nombre, filas, texto=None, cab=None, dur=4.6, x=.78, y=.34):
    return mg_en(F.ficha(nombre, filas, texto, cab), en, dur, "ficha " + nombre, x=x, y=y)


def zoom(de, a, cuanto=1.15, cx=0.0, cy=0.0):
    return dict(tipo="zoom", de=de, a=a, cuanto=cuanto, entra=.6, sale=.4, cx=cx, cy=cy)


def T(toma, *fx):
    """Efectos que pisan la ventana de una toma ATLAS (atlas/_plan.md): salen solo mientras esa toma no está renderizada."""
    return [] if os.path.exists(os.path.join(_AQUI, "atlas", "final", toma + ".mp4")) else list(fx)


FX = [
    # ================= GANCHO (intro)
    *T("T1_intro_senal", mg(F.radio(["Radio Yermo", "Radio Diamond City", "Radio Libertad", "Señal de Nuka-World"], 0,
               "Transmitiendo desde una Red Rocket, con vista a Boston"), "Buenos días, Commonwealth",
       ("con vista a lo que queda de Boston|fin", .2), [], "radio saludo", y=.46)),
    *T("T1_intro_senal", pv("transmitiendo desde el techo de una parada Red Rocket", "i_red_rocket", "Parada Red Rocket", dur=3.0, x=.84, y=.70, tam=330)),
    cam("un paladín de la Hermandad le confiesa a Maximus", "i_xander", "Paladín Xander Harkness", dur=3.4, x=.15, y=.66),
    cam("la Hermandad le confiesa a Maximus", "i_maximus", "Maximus", dur=3.0, x=.85, y=.66),
    holo("allá en casa estamos contra las cuerdas", "VERTIBIRD · T2", ["«Allá en casa estamos contra las cuerdas.»",
         "«Si perdemos la Commonwealth, la civilización no va a durar mucho.»"], "Paladín Xander Harkness", dur=7.4, y=.80),
    ob("Y nunca dice qué la amenaza", "¿Qué amenaza a la Commonwealth?", "Sin datos · la serie calla", dur=3.4),
    av("no podían comprometerse con un solo final", "FALLOUT 4 · 4 FINALES", "Ninguno es canon", dur=3.4, x=.70),
    pv("el nombre de un dirigible pintado en su casco", "c10_prydwen", "Pista 1 · un dirigible", dur=2.6, x=.20, y=.60, tam=360),
    pv("un ícono escondido en un tablero", "c7_acadia", "Pista 2 · el ícono de Acadia", dur=2.4, x=.50, y=.60, tam=340),
    mg_en(F.radio(["Radio Libertad", "Radio Diamond City"], 0, "Pista 3 · una canción fuera de lugar"),
          "y una canción que suena donde nadie la esperaba", 3.2, "radio pista canción", x=.80, y=.60),
    *T("T2_intro_lugares", pv("Hoy recorremos la Commonwealth lugar por lugar", "i_boston", "La Commonwealth", dur=3.6, x=.80, y=.62, tam=420, marco="clasico")),

    # ================= LÍNEA DE TIEMPO
    *T("T3_linea_111", mg(F.anios([(2077, "Caen las bombas"), (2287, "Sales del Refugio 111"), (2296, "La serie · T1 y T2")],
               "REGISTRO DE LA COMMONWEALTH", foco=2),
       "Primero, las fechas", ("Nueve años de hueco|fin", .6),
       ["doscientos diez años congelado", "La serie pasa en dos mil doscientos noventa y seis"], "años 2077-2296", y=.80)),
    *T("T3_linea_111", pv("cuando sales del Refugio ciento once", "l_refugio111", "Refugio 111", dur=3.2, x=.84, y=.34, tam=340)),
    av("la primera temporada en junio", "T1 · JUNIO 2296", "T2 · julio 2296", dur=3.2, x=.70),
    ob("Ningún juego ni libro oficial cuenta", "Lo que pasó entre 2287 y 2296", "Ningún juego ni libro lo cuenta", dur=3.8, y=.20),
    term("de lo que la serie esconde en el fondo de cada plano", ["> FUENTES DISPONIBLES", "El juego: *Fallout 4 y sus DLC*",
         "La serie: *T1 y T2*", "El fondo de cada plano: *utilería*"], dur=4.6, y=.24),

    # ================= 1 · MAMÁ MURPHY
    cap("Capítulo uno", 1, "Mamá Murphy", "La única que vio el final", y=.78),
    ob("no tiene diapositivas al terminar", "Epílogo con diapositivas", "Fallout 4 no tiene", dur=3.4),
    cam("las visiones de Mamá Murphy", "c1_murphy", "Mamá Murphy", dur=3.4, x=.15, y=.66),
    pv("la anciana de Sanctuary", "c1_sanctuary", "Sanctuary", dur=2.8, x=.84, y=.66, tam=320),
    # NUEVA: visiones — un naipe por facción, el del Instituto se agrieta en «Como sea que la definas»
    mg(F.visiones([(P("c1_minutemen"), "Minutemen", "Una tierra con esperanza otra vez"),
                   (P("c1_hermandad"), "Hermandad", "Una tierra asegurada y contenida"),
                   (P("c1_ferrocarril"), "Ferrocarril", "Nunca sabrá de tu sacrificio"),
                   (P("c1_instituto"), "Instituto", "No te amarán, pero salvarás a la humanidad")], grieta=3),
       "Tiene una para cada facción", ("Como sea que la definas|fin", .5),
       ["A los Minutemen", "A la Hermandad", "Al Ferrocarril", "Y al Instituto", "Como sea que la definas"],
       "visiones de Mamá Murphy", y=.40),
    *T("T4_concord_jared", pv("los saqueadores que atacan Concord", "c1_concord", "Concord", dur=3.2, x=.80, y=.62, tam=340)),
    *T("T4_concord_jared", cam("a un niño llamado Jared", "c1_jared", "Jared", dur=3.4, x=.16, y=.64)),
    *T("T4_concord_jared", ob("lo iban a secuestrar", "Visión: lo secuestran", "Se volverá un monstruo", hecho=True, dur=3.8, marca=2.4)),
    *T("T4_concord_jared", av("la persigue desde entonces", "JARED", "Jefe de los saqueadores · la persigue", icono=None, dur=3.0, x=.70)),
    pv("la sentaron sobre un Señor Mañoso flotante", "c1_mr_handy", "Señor Mañoso · idea cortada", dur=3.6, x=.80, y=.60, tam=360),
    av("Lo quitaron porque distraía", "CONTENIDO CORTADO", "Distraía", dur=2.6),
    zoom("La única vidente de la Commonwealth", ("sin robot|fin", .3), 1.12),

    # ================= 2 · SANCTUARY Y EL 111
    cap("Capítulo dos", 2, "Sanctuary y el Refugio 111", "La cápsula de más", y=.78),
    pv("hay una cápsula de más", "c2_criocapsula", "Criocápsula · Refugio 111", dur=3.4, x=.82, y=.60, tam=360),
    term("Está vacía, y su terminal dice", ["> CRIOCÁPSULA 1 · ESTADO", "Ocupante: *NO APLICA*",
         "Motivo: *—*"], dur=4.6, y=.24),
    *T("T5_sanctuary_1775", pv("el parque histórico de Concord", "c2_concord_real", "Parque histórico Minute Man · Concord, real", dur=3.8, x=.80, y=.60, tam=420, marco="clasico")),
    *T("T5_sanctuary_1775", av("donde empezó la guerra de independencia", "CONCORD · 1775", "Massachusetts · real", dur=3.4, x=.30)),
    cam("su vecino más famoso: Codsworth", "c2_codsworth", "Codsworth", dur=3.0, x=.56, y=.68, zoom=1.0),
    cam("Matt Berry hace de un actor", "c2_bartholomew", "Matt Berry · serie T1", dur=3.6, x=.16, y=.64),
    cont("por ciento ochenta y seis mil dólares", 186000, "$", "La voz de Codsworth", dur=3.6),
    av("antes de impuestos", "ANTES DE IMPUESTOS", None, dur=2.4, x=.76, y=.48),
    com("Gil nos saludó desde Sanctuary Hills", "Ugyd06CFZtTas7GlXIJ4AaABAg", dur=7.2, x=.30, y=.30),
    ob("Que deje de limpiar gratis", "Cobrarle a la Commonwealth", "Codsworth · 186 000 $ de voz", dur=3.4, x=.70, y=.08),
    ficha("Doscientos diez años después, Sanctuary sigue igual", "Sanctuary · 2296", [("CÁPSULA", "VACÍA"), ("ROBOT", "FIEL")],
          "Igual que en 2287 · nadie explica nada", cab="9 AÑOS DESPUÉS", dur=5.6, x=.5, y=.40),

    # ================= 3 · DIAMOND CITY
    cap("Capítulo tres", 3, "Diamond City", "La invasión que nunca jugaste", y=.78),
    cam("el alcalde McDonough es un synth", "c3_mcdonough", "Alcalde McDonough", dur=3.6, x=.16, y=.64),
    ficha("Ganó con un discurso contra los necrófagos", "Alcalde McDonough", [("ORIGEN", "SYNTH"), ("CARGO", "ALCALDE")],
          "Echó a los necrófagos · quería ser cazasynths", cab="DIAMOND CITY", dur=5.2, x=.78, y=.34),
    av("Sus jefes lo consideraban desechable", "INSTITUTO", "Agente: desechable", dur=3.0),
    *T("T6_diamond_corte", pv("en Diamond City ondean las banderas", "c3_diamond", "Diamond City", dur=3.4, x=.80, y=.62, tam=380)),
    *T("T6_diamond_corte", holo("su director habla por la radio de la ciudad", "RADIO DIAMOND CITY", ["«Estamos aquí.»", "«Y somos el futuro.»"],
         "Director del Instituto", dur=5.0, y=.80)),
    *T("T6_diamond_corte", ob("Pero hubo una misión que se cortó", "Invasión de Diamond City", "Misión cortada", dur=3.6)),
    *T("T6_diamond_corte", av("este invadía Diamond City", "CONTENIDO CORTADO", "El Instituto invade la Gran Joya Verde", dur=3.4, x=.70)),
    *T("T6_diamond_corte", mg_en(F.enemigo("Cazasynths de la guarnición", 1.0, 0.0, sub="OFICINA DEL ALCALDE"), "matabas en la oficina del alcalde", 3.4,
          "enemigo cazasynths", x=.50, y=.86)),
    *T("T6_diamond_corte", ob("tu facción se quedaba de guardia", "Tu facción vigila la ciudad", None, hecho=True, dur=3.4, marca=1.2)),
    pv("alguien lee la Guía de supervivencia", "c3_guia", "Guía de supervivencia · Commonwealth", dur=3.8, x=.80, y=.60, tam=380),
    av("El número cinco: la guía de Diamond City", "GUÍA N.º 5", "Diamond City · serie T1 E2", dur=3.4),
    com("Stiven nos escribió", "UgyIUmLWDq4kStJHqhl4AaABAg", dur=7.0, x=.32, y=.30),
    cam("en la Radio de Diamond City, al locutor", "c3_travis", "Travis · Radio Diamond City", dur=3.6, x=.84, y=.64),
    ob("para que se tenga confianza", "Darle confianza al locutor", "Radio Diamond City", hecho=True, dur=3.4, marca=1.6, x=.66),
    zoom("La Gran Joya Verde", ("a una misión cortada de caer|fin", .3), 1.12),

    # ================= 4 · GOODNEIGHBOR
    cap("Capítulo cuatro", 4, "Goodneighbor", "El hermano del alcalde", y=.78),
    *T("T7_goodneighbor", pv("el alcalde necrófago de Goodneighbor", "c4_goodneighbor", "Goodneighbor", dur=3.0, x=.16, y=.60, tam=340)),
    *T("T7_goodneighbor", cam("en realidad se llama John McDonough", "c4_hancock", "Hancock · nombre real: John McDonough", dur=3.6, x=.20, y=.40)),
    # NUEVA: hermanos — Hancock ↔ McDonough, y McDonough resulta synth
    mg(F.hermanos((P("c4_hancock"), "John Hancock", "alcalde de Goodneighbor", C("c4_hancock", 1.6)),
                  (P("c3_mcdonough"), "Alcalde McDonough", "alcalde de Diamond City", C("c3_mcdonough", 1.6)), "hermanos",
                  revela=(1, "SYNTH")),
       "Si lo llevas contigo cuando desenmascaras", ("por las razones equivocadas|fin", .4),
       ["dice algo así", "así que el Instituto sí lo cambió por un synth"], "hermanos Hancock", y=.42),   # tras la toma T7
    *T("T7_goodneighbor", av("con una droga experimental de radiación", "DROGA EXPERIMENTAL", "Se vuelve necrófago a propósito", dur=3.2, x=.70, y=.13)),
    cam("lo más parecido es Thaddeus", "c4_thaddeus", "Thaddeus · serie T1", dur=3.4, x=.16, y=.64),
    ad("Igual que Hancock, pero sin querer", "Volverse necrófago", ["Hancock · a propósito", "Droga experimental"],
       ["Thaddeus · sin querer", "Elixir de un charlatán"], dur=5.6, y=.28),
    com("Jesús nos escribió que los chistes", "Ugxpysz3EsOGbyZs_854AaABAg", dur=6.6, x=.68, y=.74),
    av("esta va dedicada a ti", "DEDICATORIA", "Para Jesús, con cariño", dur=3.0, x=.70),
    zoom("Hancock pasó años odiando a su hermano", ("son de segunda mano|fin", .3), 1.12),

    # ================= 5 · NICK VALENTINE
    cap("Capítulo cinco", 5, "Nick Valentine", "El synth más viejo", y=.78),
    com("Ronaldo nos pidió saber más de los synths", "UgyIIRDd4wPQvYnRFHh4AaABAg", dur=6.0, x=.32, y=.30),
    cam("Nick es un prototipo", "c5_nick", "Nick Valentine", dur=3.6, x=.16, y=.64),
    ficha("hace más de un siglo", "Nick Valentine", [("TIPO", "PROTOTIPO"), ("EDAD", "+100 AÑOS")],
          "Recuerdos de un policía de Boston de antes de la guerra", cab="SYNTH", dur=5.4, x=.24, y=.30),
    # NUEVA: hermanos — Nick ↔ DiMA, la misma voz
    mg(F.hermanos((P("c5_nick"), "Nick Valentine", "Diamond City", C("c5_nick", 1.6)),
                  (P("c5_dima"), "DiMA", "Acadia · Far Harbor", C("c5_dima", 1.6)), "misma tanda", onda="Stephen Russell"),
       "Y hubo otro prototipo de la misma tanda", ("la de Stephen Russell|fin", .5),
       ["Se llaman hermanos", "tienen la misma voz"], "hermanos Nick DiMA", y=.42),
    pv("inspirado en Humphrey Bogart", "c5_bogart", "Humphrey Bogart · real", dur=3.6, x=.88, y=.78, tam=300, marco="clasico"),
    av("era un detective humano", "IDEA ORIGINAL", "Nick era humano", dur=3.0, y=.06),
    cam("Nick, DiMA y Codsworth tienen la misma voz", "c2_codsworth", "Codsworth", dur=3.0, x=.90, y=.72, tam=240, zoom=1.0),
    pv("la de Stephen Russell", "c5_russell", "Stephen Russell · actor de voz", dur=3.4, x=.14, y=.68, tam=300),
    pv("si la agencia de detectives sigue abierta", "c5_agencia", "Agencia Valentine", dur=3.6, x=.80, y=.62, tam=380),
    ob("ni para un cameo", "Cameo de Nick en la serie", "Pendiente · 2 temporadas", dur=3.4),

    # ================= 6 · EL MAR RESPLANDECIENTE
    cap("Capítulo seis", 6, "El Mar Resplandeciente", "La zona cero", y=.78),
    *T("T8_mar_cero", mg_en(F.rads(1000, ps=1.0, come=.7, titulo="ZONA CERO"), "Es la zona cero", 3.6, "rads zona cero", x=.76, y=.30)),
    *T("T8_mar_cero", av("el hongo se vio desde Sanctuary", "23 OCT 2077", "El hongo se vio desde Sanctuary", dur=3.4)),
    cam("Ahí se esconde el doctor Virgil", "c6_virgil", "Doctor Virgil", dur=3.6, x=.16, y=.64),
    term("En febrero de dos mil doscientos ochenta y siete", ["> EXPEDIENTE VIRGIL · FEB 2287", "Solicitud: *cerrar el laboratorio*",
         "Respuesta: *DENEGADA*", "Acción: *destruye lo que puede y se inyecta el virus*"], dur=7.0, y=.24),
    pv("se inyectó el virus para huir", "c6_fev", "Virus de Evolución Forzada", dur=3.2, x=.82, y=.34, tam=320),
    pv("los supermutantes de la Commonwealth", "c6_supermutante", "Supermutante · Commonwealth", dur=3.4, x=.80, y=.60, tam=380),
    pv("hay un cartel de se busca", "c6_se_busca", "Se busca · serie T1", dur=4.4, x=.30, y=.50, tam=460),
    ad("como los del Instituto", "Supermutante del cartel", ["Del oeste", "Fallout 1 y 2"], ["Del Instituto", "Como los de FO4"],
       dur=5.4, y=.28),
    zoom("El Instituto fabricaba monstruos", ("del mapa|fin", .3), 1.12),

    # ================= 7 · FAR HARBOR
    cap("Capítulo siete", 7, "Far Harbor", "La isla del hermano", y=.78),
    *T("T9_far_harbor", pv("está en la costa de Maine", "c7_isla", "La Isla · Maine", dur=3.4, x=.80, y=.62, tam=380)),
    *T("T9_far_harbor", cam("Y ahí vive DiMA", "c5_dima", "DiMA", dur=3.2, x=.16, y=.64)),
    cont("casi un año sentado en una cueva", 1, "AÑO", "En una cueva", dur=3.2),
    cam("mató a la capitana Avery", "c7_avery", "Capitana Avery", dur=3.4, x=.84, y=.64),
    mg_en(F.enemigo("Capitana Avery", 1.0, 1.0, sub="REEMPLAZADA POR UN SYNTH"), "y la cambió por un synth", 3.4,
          "enemigo Avery", x=.50, y=.86),
    av("Lo nuevo está en la serie", "LA SERIE · T2", "Lo nuevo", dur=2.4),
    pv("en el tablero del vertibird", "c7_vertibird", "Vertibird del paladín · T2", dur=3.4, x=.18, y=.62, tam=360),
    pv("Y uno es el de Acadia", "c7_acadia", "Acadia", dur=3.6, x=.80, y=.60, tam=380),
    ob("O puede ser que la Hermandad ya sepa", "¿La Hermandad sabe dónde está Acadia?", "Sin confirmar", dur=4.0),
    com("Goenji se suscribió desde Cuba", "Ugz_rttgTZW7RSaMIhV4AaABAg", dur=7.2, x=.70, y=.30),
    pv("Tú decidiste lo de una isla entera en una tarde", "c7_far_harbor", "Far Harbor", dur=3.2, x=.82, y=.62, tam=340),
    zoom("Un año en una cueva", ("es un plan de vida|fin", .3), 1.12),

    # ================= 8 · NUKA-WORLD
    cap("Capítulo ocho", 8, "Nuka-World", "El parque de los saqueadores", y=.78),
    *T("T10_nuka_puestos", pv("El parque de Nuka-Cola", "c8_nukaworld", "Nuka-World", dur=3.4, x=.80, y=.62, tam=380)),
    *T("T10_nuka_puestos", cam("Porter Gage junta a tres bandas", "c8_gage", "Porter Gage", dur=3.4, x=.16, y=.64)),
    *T("T10_nuka_puestos", mg_en(F.botin("Bandas de Nuka-World", ["Discípulos", "Operadores", "La Manada"], 1), "junta a tres bandas para gobernarlo", 4.0,
          "botín bandas", x=.80, y=.36)),
    *T("T10_nuka_puestos", ob("o la Commonwealth se llena de puestos de saqueadores", "Llenar la Commonwealth de saqueadores", "O matar a los jefes",
       dur=4.0)),
    pv("Y el parque es una copia de Disneylandia", "c8_kiddie", "Kiddie Kingdom", dur=4.0, x=.74, y=.52, tam=500),
    av("la leyenda de su cabeza congelada", "WALT DISNEY", "La leyenda de la cabeza congelada", dur=3.2),
    pv("Janey juega a Whac-a-Commie", "c8_whac", "Whac-a-Commie", dur=3.6, x=.80, y=.60, tam=360),
    cam("Janey juega", "c8_janey", "Janey · serie T2", dur=3.0, x=.16, y=.64),
    av("un rifle artesanal de Nuka-World", "RIFLE ARTESANAL", "De Nuka-World · en manos de legionarios", dur=3.4, x=.70),
    com("Luc nos escribió", "UgzeKYrVhgAv1nLxKzV4AaABAg", dur=7.0, x=.24, y=.68),
    cont("te llenas de chapas", 999, "CHAPAS", "Nuka-World", desde=0, dur=3.4),
    cam("Primero le sacas el favor al general", "c8_preston", "General Preston Garvey", dur=3.2, x=.84, y=.64),
    ob("Eso se llama planificación", "Planificación", "1. Ventaja de Preston · 2. Saqueadores", hecho=True, dur=3.6, marca=1.0),
    av("con cobro de entrada a punta de pistola", "ENTRADA", "Se cobra a punta de pistola", dur=3.0, x=.70),

    # ================= 9 · MINUTEMEN Y EL CASTILLO
    cap("Capítulo nueve", 9, "Los Minutemen", "Y El Castillo", y=.78),
    *T("T11_castillo", cam("Cuando conoces a Preston Garvey", "c8_preston", "Preston Garvey", dur=3.2, x=.16, y=.64)),
    *T("T11_castillo", pv("los Artilleros los masacraron en Quincy", "c9_quincy", "Quincy", dur=3.4, x=.80, y=.60, tam=360)),
    *T("T11_castillo", ob("recuperas El Castillo y su artillería", "Recuperar El Castillo", "Minutemen", hecho=True, dur=3.8, marca=1.6)),
    *T("T11_castillo", pv("recuperas El Castillo", "c9_castillo", "El Castillo", dur=3.4, x=.80, y=.34, tam=340)),
    av("Destruir a la Hermandad, con los Minutemen, es opcional", "OPCIONAL", "Derribar el Prydwen", dur=3.4, x=.70),
    com("Pablo nos escribió", "UgwRIuQfQdkyntUyHYN4AaABAg", dur=6.8, x=.30, y=.30),
    cam("ni Piper se queja tanto", "c9_piper", "Piper", dur=3.0, x=.84, y=.64),
    ob("otro asentamiento necesita tu ayuda", "Otro asentamiento necesita tu ayuda", "Te lo marco en el mapa", dur=4.0),
    mg_en(F.radio(["Radio Libertad", "Radio Diamond City", "Radio Yermo"], 0, "La melodía que suena en la serie T1", w=900, h=380),
          "cuando Carl toca el violín", 5.0, "radio Libertad", x=.28, y=.40),
    av("bautiza esa pieza como la radio de los Minutemen", "LISTA DE MÚSICA · T1", "«Minutemen Radio»", dur=3.6, x=.70),
    av("hay frases grabadas con voz de necrófago", "CONTENIDO CORTADO", "Minutemen necrófagos", dur=3.4),
    zoom("a un minuto de distancia", ("con la voz en la radio|fin", .3), 1.12),

    # ================= PARTE DE AUDIENCIA (subs)
    mg(F.rejilla("Departamento de estadística del Yermo", 100, 3, "Suscritos: 3 de cada 100"),
       "Interrumpimos la transmisión", ("sales de las sombras|fin", .4), ["solo tres están suscritas"], "rejilla subs", y=.68),
    pv("hacen como el Ferrocarril", "c1_ferrocarril", "El Ferrocarril", dur=3.0, x=.84, y=.20, tam=260),

    # ================= 10 · EL FERROCARRIL
    cap("Capítulo diez", 10, "El Ferrocarril", "El final más radical", y=.78),
    cam("con el nombre clave de Patriot", "c10_patriot", "«Patriot» · Liam Binet", dur=3.6, x=.80, y=.64),
    term("el Ferrocarril descifró sus mensajes", ["> MENSAJE · REMITENTE: PATRIOT", "Synths liberados: *en camino*",
         "Descifrado por: *el Ferrocarril*"], dur=4.8, y=.24),
    *T("T12_ferrocarril", pv("vuela el Instituto y también el Prydwen", "c10_prydwen", "El Prydwen", dur=3.0, x=.80, y=.60, tam=380)),
    *T("T12_ferrocarril", cam("tienes que matar al Maestre Maxson", "c10_maxson", "Maestre Maxson", dur=3.4, x=.84, y=.64)),
    *T("T12_ferrocarril", ob("tienes que matar al Maestre Maxson", "Matar al Maestre Maxson", "Ruta del Ferrocarril", hecho=True, dur=3.6, marca=1.6,
       x=.30, y=.20)),
    ad("Por eso es el final que peor encaja", "Ruta del Ferrocarril", ["Prydwen: derribado", "Maxson: muerto"],
       ["Prydwen: en el cielo", "Elder Maxson: al frente"], dur=6.0, y=.28),
    com("Jesús nos escribió que él no dio la orden", "Ugxpuzd9WxSXqnqL7pJ4AaABAg", dur=7.6, x=.30, y=.30),
    ob("ahí el Ferrocarril se vuelve hostil", "Ruta de los Minutemen", "El Ferrocarril se vuelve hostil", dur=4.0, x=.66),
    av("y la bomba la pusiste tú", "DESFILE CANCELADO", "La bomba la pusiste tú", dur=3.0),
    zoom("El Ferrocarril salva synths", ("Ni una mención|fin", .3), 1.12),

    # ================= 11 · EL SUPERVIVIENTE Y SHAUN
    cap("Capítulo once", 11, "El Superviviente y Shaun", "El que no puede crecer", y=.78),
    mg_en(F.special([5, 5, 5, 5, 5, 5, 5], foco="Carisma", titulo="CREA TU PERSONAJE", nota="Horas de editor de personaje", w=600),
          "Te pasas horas creando tu personaje", 4.0, "special creador", x=.84, y=.40),
    pv("la cara por defecto y el traje del refugio", "c11_traje", "Traje del Refugio 111", dur=3.4, x=.86, y=.58, tam=300),
    cam("Y Shaun, el hijo synth", "c11_shaun", "Shaun", dur=3.4, x=.16, y=.64),
    cam("Padre lo mandó hacer por capricho", "c11_padre", "Padre", dur=3.4, x=.84, y=.64),
    holo("te pide en una holocinta", "HOLOCINTA DE PADRE", ["«Dale una oportunidad de ser parte del futuro.»"], "Padre",
         dur=5.4, y=.80),
    holo("Y en el Prydwen dice algo así", "SHAUN · EN EL PRYDWEN", ["«Creo que al Maestre Maxson no le caigo bien.»",
         "«Nunca sonríe.»"], "Shaun", dur=5.6, y=.80),
    cont("tiene la misma cara de niño de diez años", 10, "AÑOS", "Shaun en 2296", desde=10, dur=3.4),
    ob("nombrar al Superviviente sería elegir su final", "Nombrar al Superviviente", "La serie no lo hace", dur=3.8),
    zoom("cientos de horas de partida", ("la cara que no elegiste|fin", .3), 1.12),

    # ================= 12 · EL INSTITUTO
    cap("Capítulo doce", 12, "El Instituto", "La palabra que la serie no dice", y=.78),
    pv("un synth hackea a Liberty Prime", "c12_liberty", "Liberty Prime", dur=3.6, x=.80, y=.60, tam=380),
    mg_en(F.enemigo("Prydwen", 1.0, 0.0, sub="DERRIBADO SOBRE EL AEROPUERTO"), "derriba el Prydwen sobre el aeropuerto", 3.6,
          "enemigo Prydwen", x=.50, y=.86),
    av("el Instituto vuela con su propio reactor", "OTROS 3 FINALES", "El Instituto vuela con su reactor", dur=3.4),
    # NUEVA: palabras_prohibidas — escanea los 16 episodios; luego el inventario de utilería que SÍ sale
    mg(F.palabras_prohibidas(["Synth", "Instituto", "Ferrocarril", "Minutemen"],
                             objetos=["Tema de Fallout 4", "Guía de la Commonwealth", "Criolator", "Mark 28", "Consola del Instituto"]),
       "en dieciséis episodios de la serie", ("se parece mucho a las del Instituto|fin", .4),
       ["Ni una vez", "suena bajito el tema principal", "una guía de supervivencia de la Commonwealth", "igual al Criolator",
        "se parece a la Mark veintiocho", "la consola del botón rojo"], "palabras prohibidas", y=.42),
    cam("cuando Lucy despliega la bandera", "c12_lucy", "Lucy MacLean", dur=3.0, x=.88, y=.68, tam=240),
    pv("un escudero carga un arma igual al Criolator", "c12_criolator", "Criolator", dur=3.0, x=.84, y=.66, tam=360),
    pv("se parece a la Mark veintiocho", "c12_mark28", "Mark 28", dur=3.0, x=.84, y=.66, tam=360),
    com("Techhudd nos dijo", "Ugwd3ZF29-KBKPJfpqZ4AaABAg", dur=6.6, x=.30, y=.30),
    mg_en(F.botin("Lo básico", ["Una canción de fondo", "Una revista de un extra", "Una consola en un sótano"], 2),
          "Techhudd: una canción de fondo", 6.0, "botín básico", x=.80, y=.40),
    zoom("La serie no nombra al Instituto", ("por todas partes|fin", .3), 1.12),

    # ================= 13 · LA HERMANDAD DE LA COMMONWEALTH
    cap("Capítulo trece", 13, "La Hermandad", "De la Commonwealth", y=.78),
    av("un dirigible aterriza en la base de la Hermandad", "SAN FERNANDO · T1 E1", "Llega un dirigible", dur=3.0),
    av("En el casco lleva pintado un nombre", "PRYDWEN", "Pintado en el casco", dur=3.4, x=.70),
    cam("Y el que manda ahí lo dice", "c13_quintus", "El que manda en San Fernando", dur=3.4, x=.16, y=.36),
    holo("nuestra misión viene de los más altos clérigos", "BASE DE SAN FERNANDO · T1", ["«Nuestra misión viene de los más altos clérigos de la Commonwealth.»"],
         None, dur=5.0, y=.80),
    cam("llega el paladín Xander Harkness", "i_xander", "Paladín Xander Harkness", dur=3.6, x=.16, y=.64),
    pv("le presta a Maximus una servoarmadura de repuesto", "c13_servo", "Servoarmadura", dur=3.4, x=.80, y=.60, tam=360),
    av("Mandan los soldados", "EN EL ESTE", "No mandan los clérigos: mandan los soldados", dur=3.6),
    pv("Viene por una fuente de fusión fría", "c13_fusion", "Fusión fría", dur=3.4, x=.84, y=.30, tam=520),
    mg_en(F.enemigo("Paladín Xander Harkness", 1.0, 0.0, sub="SUPERMARTILLO DE MAXIMUS"), "Maximus lo mata con su propio supermartillo",
          3.4, "enemigo Xander", x=.50, y=.86),
    com("Jorge Antonio tiene una teoría", "Ugz6ycX0OeA2FHuxroR4AaABAg", dur=7.4, x=.30, y=.30),
    ob("Nadie la ha confirmado, Jorge", "¿La Hermandad es el Instituto disfrazado?", "Sin confirmar · da qué pensar", dur=4.4, x=.66),
    # NUEVA: matriz_finales — 4 finales × 2 preguntas; quedan Hermandad y Minutemen
    mg(F.matriz_finales([(P("c1_minutemen"), "Minutemen"), (P("c1_hermandad"), "Hermandad"),
                         (P("c1_ferrocarril"), "Ferrocarril"), (P("c1_instituto"), "Instituto")],
                        ["¿Prydwen en el cielo?", "¿Maxson vivo?"],
                        [[None, True], [True, True], [False, False], [False, True]], quedan=(0, 1),
                        remate="Solo dos finales encajan", w=1200),
       "y hay un Elder Maxson al frente", ("sin tocar el dirigible|fin", .6),
       ["solo dos finales encajan", "el de la Hermandad", "o el de los Minutemen", "sin tocar el dirigible"],
       "matriz de finales", x=.34, y=.42),
    cont("en la serie tendría veintinueve años", 29, "AÑOS", "Arthur Maxson en 2296", desde=20, dur=3.4),
    cam("Arthur Maxson nació", "c10_maxson", "Arthur Maxson", dur=3.4, x=.16, y=.64),
    zoom("La serie no eligió final", ("dejó que lo leyéramos|fin", .3), 1.12),

    # ================= FUERA DEL JUEGO (mundo)
    mg(F.contador(7500, "%", "Ventas de Fallout 4 en Europa"), "las ventas de Fallout cuatro en Europa",
       ("el juego más vendido de la región|fin", .3), [], "contador 7500", x=.76, y=.30),
    av("en abril de dos mil veinticuatro", "ABRIL 2024", "Se estrena la serie", dur=3.0),
    com("Adán nos contó", "UgxpzXvrabzM00wLlo94AaABAg", dur=7.0, x=.30, y=.30),
    cam("el que sí te va a juzgar es Codsworth", "c2_codsworth", "Codsworth", dur=3.0, x=.84, y=.64, zoom=1.0),
    cam("Todd Howard dijo", "m_todd", "Todd Howard", dur=3.4, x=.16, y=.64),
    ob("Fallout cinco va a existir", "Fallout 5", "En el mundo de la serie", dur=3.6, x=.66),
    cam("Aaron Paul se suma al reparto", "m_aaron", "Aaron Paul · T3", dur=3.2, x=.84, y=.64),
    term("no hay fecha de estreno", ["> TEMPORADA 3 · DATOS", "Reparto: *+ Aaron Paul*", "Estreno: *sin fecha*",
         "¿Commonwealth?: *nada oficial*"], dur=5.0, y=.24),

    # ================= CIERRE
    ad("Así que esta es la respuesta", "La Commonwealth · 2296", ["Nick: sin cameo", "Shaun: sin crecer"],
       ["Hermandad: manda desde el Prydwen", "Algo la tiene contra las cuerdas"], dur=7.0, y=.62, x=.25, w=860),
    ob("¿Lo que quedó del Instituto", "¿Qué amenaza a la Commonwealth?", "Dilo en los comentarios", dur=5.0),
    av("Todos los comentarios se leen", "COMENTARIOS", "Los mejores salen en la próxima transmisión", dur=3.6, x=.70),
    av("en Crónicas de Tamriel también contamos", "CRÓNICAS DE TAMRIEL", "Lo que Skyrim no te dice", dur=4.0, x=.70, y=.20),
    mg_en(F.radio(["Radio Yermo", "Radio Diamond City", "Radio Libertad"], 0, "Fin de la transmisión"), "Esto fue Radio Yermo",
          5.0, "radio despedida", x=.50, y=.46),
    ob("Suscríbete", "Suscribirse a Radio Yermo", None, hecho=True, dur=3.6, marca=1.0, x=.30, y=.10),
    # ---- 2.ª pasada 9-dic: huecos > 5 s sin efecto (medidos con secuencia_fx) ----
    pv("y la narras tú", "l_superviviente", "El Superviviente", dur=3.2, x=.80, y=.60, tam=340),
    ob("Ningún final dice qué pasa con Sanctuary", "Destino de Sanctuary", "Ningún final lo dice", dur=3.8),
    ficha("llamado Bartholomew Codsworth", "Bartholomew Codsworth", [("PAPEL", "MAYORDOMO"), ("ÉPOCA", "ANTES DE LA GUERRA")],
          "Lo interpreta Sebastian Leslie (Matt Berry)", cab="LA SERIE · T1", dur=4.4, x=.78, y=.34),
    zoom("con su robot fiel", ("sin nadie que explique nada|fin", .3), 1.12),
    av("no dice absolutamente nada de él", "NICK VALENTINE", "En la serie: 0 menciones", dur=3.4),
    ob("podía decidir su propio camino", "Decidir su propio camino", "DiMA · casi un año después", hecho=True, dur=3.6, marca=1.6),
    av("Far Harbor seguiría existiendo", "FAR HARBOR", "En la partida de Goenji: ya no existe", dur=3.4, x=.70),
    ob("el único donde tú decides si el Prydwen", "¿El Prydwen sigue en el cielo o cae?", "Solo los Minutemen te dejan elegir",
       dur=4.2),
    av("la palabra Minutemen nunca se dice", "«MINUTEMEN»", "Veces dicha en la serie: 0", dur=3.4, x=.70),
    ficha("hay frases grabadas con voz de necrófago", "Minuteman necrófago", [("ESTADO", "CORTADO"), ("VOZ", "GRABADA")],
          "Frases sin nombre en los archivos del juego", cab="CONTENIDO CORTADO", dur=5.0, x=.78, y=.34),
    ob("alguien reconstruyó todo muy rápido", "Reconstruir el Prydwen", "En menos de 9 años", dur=3.8),
    ob("quiere ser director cuando crezca", "Ser director del Instituto", "Cuando crezca · no puede crecer", dur=3.8),
    av("te esperamos en los comentarios con lo avanzado", "LO AVANZADO", "En los comentarios, Techhudd", dur=3.4, x=.70),
    ob("la ordenaron desde Boston", "Quién ordenó la cacería de la T1", "Desde Boston", hecho=True, dur=3.8, marca=1.2),
    av("los capítulos que se aliaron contra Boston", "EN EL OESTE", "Los capítulos aliados empiezan a dudar", dur=3.8),
    zoom("por miedo a una represalia", ("por miedo a una represalia|fin", .3), 1.10),
    av("en una embotelladora llama", "EMBOTELLADORA · T2", "«Bebés abominación»", dur=3.4, x=.70),
    zoom("un paladín con armaduras de sobra", ("da qué pensar|fin", .3), 1.12),
    av("Y fuera del juego", "FUERA DEL JUEGO", "La Commonwealth vuelve a la vida", dur=3.4),
    av("en un mundo donde lo de la serie pasó", "FALLOUT 5", "Canon con la serie", dur=3.4, x=.30, y=.13),
    pv("manda desde un dirigible con nombre de leyenda", "c10_prydwen", "Prydwen", dur=3.4, x=.80, y=.62, tam=360),
    av("Pero algo la tiene contra las cuerdas", "CONTRA LAS CUERDAS", "¿Qué la amenaza?", dur=3.4, x=.30, y=.13),
    ob("dime con qué facción terminaste", "¿Con qué facción terminaste?", "Minutemen · Hermandad · Ferrocarril · Instituto",
       dur=4.6, x=.50, y=.32),
]
_LUGARES = {}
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


# U13 (3-dic, lote 2): VENTANAS de clip real dentro de una toma (atlas/tomas/_ventanas.json, lo escribe atlas/tomas.py):
# en [a, b] la toma se aparta (fundido .3 s) y se ve el clip real del beat de debajo; después sigue donde iba (desde).
_VENT = os.path.join(_AQUI, "atlas", "tomas", "_ventanas.json")
VENTANAS = json.load(open(_VENT, encoding="utf-8")) if os.path.exists(_VENT) else {}
_FV = .3                                                    # fundido toma ↔ clip en cada ventana


def _piezas(i):
    """la toma i partida por sus ventanas: [(p0, p1, entra, sale)]; desde = p0 − t0."""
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
              entra=ea, sale=sa, nombre=f"toma 3D {n}{'' if k == 0 else f' (sigue {k})'} {_LUGARES.get(n, '')}".strip())
         for i, (n, (t0, t1)) in enumerate(_ORD) if os.path.exists(os.path.join(_AQUI, "atlas", "final", n + ".mp4"))
         for k, (p0, p1, ea, sa) in enumerate(_piezas(i))]
FX = TOMAS + FX   # las tomas van debajo; los efectos que pisaban su ventana ya salen con T() solo si la toma falta

ROTULOS = []
SFX = {}

# ---- SFX del JUEGO (banco nucleo/datos/sfx_juego/fallout4/, originales de FO4), en momentos clave y debajo del Locutor
_NUM = ["uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce", "trece"]
PISTAS = [dict(sfx="pipboy", en="Capítulo " + n, vol=.80) for n in _NUM]
PISTAS += [dict(sfx="terminal", en="su terminal dice que el ocupante", vol=1.0),
           dict(sfx="terminal", en="el Ferrocarril descifró sus mensajes", vol=1.0),
           dict(sfx="geiger", en="el lugar más radiactivo del mapa", vol=1.0),
           dict(sfx="mision_completada", en="tu facción se quedaba de guardia", vol=1.0),
           dict(sfx="lugar_descubierto", en="recuperas El Castillo", vol=1.0),
           dict(sfx="subir_nivel", en="Eso se llama planificación", vol=1.0),
           dict(sfx="logro", en="Un botón, y sales de las sombras", vol=1.0)]

# R17 (9-dic): lo que la voz manda escuchar SE OYE, en las 3 pausas de _pausa.py (timeline["pausas"])
PISTAS += [dict(sfx="s_misma_voz", en="la de Stephen Russell|fin", vol=1.0, voz=True),
           dict(sfx="s_radio_libertad", en="la melodía de Radio Libertad|fin", vol=1.0, voz=True),
           dict(sfx="s_tema_fo4", en="el tema principal de Fallout cuatro|fin", vol=1.0, voz=True)]
