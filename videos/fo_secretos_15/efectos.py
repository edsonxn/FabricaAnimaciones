# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Los 15 SECRETOS de Fallout que se te pasaron» (SECUENCIA YT, Radio Yermo, 24-dic-2026).
Kit Pip-Boy `nucleo/mg_fo.py` + 5 animaciones NUEVAS (R48) de `nucleo/mg_fo_secretos.py`: `prenda` (el tren que es ropa, p1),
`cartas` (las cuatro de Burke, p7), `vigilancia` (muro de monitores de los cuervos, p2), `avistamientos` (Deacon con el círculo
rojo, p3) y `entregas` (la comida que siguió llegando, p5); datos en mg_datos.py. Tomas de mapa = Kit ATLAS 3D (atlas/final);
`NV` = capa de p15-p10, que se quita sola donde una toma la cubre. Fuentes: investigacion.md. «fx --seco» y «fx hoja» en turno.
"""
import json
import os

import mg_datos as MD
import mg_fo as F
import mg_fo_secretos as N
F._panel = N._panel   # 24-dic (§R72): panel opaco de verdad; el del kit deja transparente una de cada tres filas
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
    return mg_en(F.puesto(n, titulo, sub, 15, cab="ARCHIVO SECRETO"), en, dur, f"puesto {n}", y=.20)


def av(en, texto, sub=None, icono=None, dur=3.2, x=.70, y=.13):
    return mg_en(N.con_placa(F.aviso(texto, sub, icono=icono)), en, dur, "aviso " + texto, x=x, y=y)


def cont(en, valor, unidad, titulo, desde=0, dur=3.4, x=.76, y=.30):
    return mg_en(F.contador(valor, unidad, titulo, desde=desde), en, dur, "contador " + titulo, x=x, y=y)


def cons(en, lineas, dur=5.6, cab=None, sello="SOLO CONSOLA", marcas=None):
    return mg_en(F.consola(lineas, sello=sello, cab=cab), en, dur, "consola " + lineas[0][0], y=.17, marcas=marcas)


def fic(en, nombre, filas, texto=None, cab="INV · ARMAS", dur=4.6, x=.74, y=.46, marcas=None):
    return mg_en(F.ficha(nombre, filas, texto, cab), en, dur, "ficha " + nombre, x=x, y=y, marcas=marcas)


_FM = ("monitor", "polaroid", "monitor", "rasgado", "monitor", "cristal")                     # 25-dic: antes las 27 fotos entraban igual (rebote)
_FE = ("glitch", "cae", "cortinilla", "enfoque", "tiras", "volteo", "ventana", "sello", "baldosas", "bisagra", "tijera")
_FS = ("inclina", "kenburns", "flota", "brillo", "quieta")
_NF = []


def foto(en, slug, titulo, dur=3.8, x=.76, y=.52, tam=640, giro=-2.0):
    """Captura REAL del juego (fallout.wiki) en grande, con su nombre; marco, entrada y estancia rotan."""
    import peg_anim as PA
    i = len(_NF); _NF.append(slug)
    m = _FM[i % len(_FM)]
    if m == "polaroid" and len(titulo) > 17: m = "monitor" if slug == "p1_metro2" else "cristal"   # la letra a mano de un título largo no se lee
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, marco=m, entrada=_FE[i % len(_FE)], estancia=_FS[i % len(_FS)], salida="funde")
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def nueva(en, cual, marcas, dur, y=.5):
    fn, _ = MD.CASOS[cual](dur)
    return mg_en(fn, en, dur, "NUEVA " + cual, y=y, marcas=marcas)


NV = [
    # ================= 15 · H&H TOOLS
    cam("Era de Anthony House", "c_house", "Robert House", dur=4.0, x=.84, y=.60),
    foto("Era de Anthony House", "p15_letrero", "H&H TOOLS", dur=4.2, x=.20, y=.56, tam=520),
    mg_en(F.objetivo("Baños tapiados · torretas en las oficinas", "Frasco de sangre cada mes", cab="REGLAMENTO · H&H TOOLS"), "Mandó tapiar los baños, puso", 5.6,
          "reglamento", x=.5, y=.24),
    mg_en(F.sucesion([("REGLA", "Masones", "DESPIDO"), ("REGLA", "Carpinteros", "DESPIDO"), ("REGLA", "Extraterrestres", "DESPIDO"), ("REGLA", "Flamencos", "DESPIDO"),
                     ("REGLA", "El señor House", "")], 4, sello="ESTADOUNIDENSE", cab="PROHIBIDO HABLAR CON · H&H TOOLS"), "Estaba prohibido mirarlo", 7.0, "prohibidos", y=.5,
          marcas=["con masones", "con carpinteros", "con extraterrestres", "con flamencos"]),
    foto("Su último mensaje termina", "p15_oficina", "OFICINA DE ANTHONY HOUSE", dur=4.4, x=.72),
    av("nos vemos en el infierno", "FIRMÓ «ALEXANDER HOUSE»", "Error del juego: se llama Anthony", dur=3.4, x=.5, y=.86),
    # ================= 14 · CHANCE
    cam("Junto a Benny hay", "c_benny", "Benny", dur=3.6, x=.16, y=.62),
    foto("hay una tumba sin marcar", "p14_tumba", "LA TUMBA DE CHANCE", dur=4.0, x=.28),
    foto("Es de Chance", "p14_chance", "CHANCE · ALL ROADS", dur=5.0, x=.78, y=.50, tam=420),
    pv("en la tumba está su cuchillo", "p14_cuchillo", "CUCHILLO DE CHANCE", dur=4.0, x=.72, y=.56, tam=680),
    # ================= 13 · LONE WOLF RADIO
    foto("Al sur de Goodsprings hay un remolque", "p13_remolque2", "LONE WOLF RADIO", dur=5.0, x=.74),
    foto("Adentro hay equipo de radio", "p13_dentro", "ADENTRO", dur=3.6, x=.26),
    foto("todos se han ido", "p13_pintada", "«TODOS SE HAN IDO»", dur=4.6, x=.5, y=.46, tam=860),
    av("es completamente inventado", "MISIÓN BORRADA: FALSO", "Lo dijo el director del juego", dur=3.4),
    # ================= 12 · LONESOME DRIFTER
    foto("hay un músico sentado", "p12_guitarra", "LONESOME DRIFTER", dur=4.4, x=.74),
    pv("y una Mágnum cuarenta y cuatro", "p12_magnum", "MÁGNUM .44", dur=3.0, x=.26, y=.62, tam=560),
    foto("canta en el casino", "p12_aces", "TEATRO ACES", dur=4.4, x=.28),
    foto("la voz es de ese mismo director", "p12_sawyer", "JOSH SAWYER", dur=3.8, x=.80, y=.50, tam=400),
    # ================= 11 · RANCHO DE ULISES
    foto("junto a un rancho abandonado", "p11_loc", "WOLFHORN RANCH", dur=4.0, x=.74),
    cam("Acabas de saquear la casa", "p11_ulises", "Ulises", dur=5.0, x=.82, y=.58, tam=360),
    av("el mapa dice Campamento Ulises", "UBICACIÓN DESCUBIERTA", "Campamento Ulises", dur=4.0, x=.5, y=.2),
    foto("Y en la colina hay una tumba", "p11_tumba", "LA TUMBA QUE SUSURRA", dur=4.6, x=.26),
    # ================= 10 · ELIJAH
    cam("y el Padre Elijah llega", "p10_elijah", "Padre Elijah", dur=4.4, x=.82, y=.58, tam=360),
    foto("suelta la nube encima", "p10_final", "PRESA HOOVER", dur=4.4, x=.5, y=.5, tam=980),
    cam("Solo quedan dos personas", "p10_holo", "Elijah", dur=3.6, x=.80, y=.56, tam=340),
]

FX = [
    # ================= GANCHO
    foto("En Fallout tres te subes a un tren", "p1_linea", "METRO PRESIDENCIAL", dur=4.4, x=.74, y=.5, tam=720),
    av("Es una prenda de ropa", "INV · ROPA", "Vagón de metro: EQUIPADO", dur=4.2, x=.5, y=.24),
    av("quince secretos de Fallout", "ARCHIVO SECRETO", "15 secretos · Fallout 3 · New Vegas · Fallout 4", dur=3.6),
    puesto("Número quince", 15, "El hermano de Mister House", "New Vegas · H&H Tools"),
    com("Insurgent escribió", "UgwfRE4CAk5PWX1n4yN4AaABAg", dur=7.0),
    puesto("Número catorce", 14, "La tumba de Chance", "New Vegas · al norte de Goodsprings"),
    puesto("Número trece", 13, "La radio del lobo solitario", "New Vegas · Lone Wolf Radio"),
    com("April nos saluda", "UgyNzrsB1839grUAFPZ4AaABAg", dur=7.0),
    mg_en(F.terminal(["> ¿DE DÓNDE SALIÓ LONE WOLF RADIO?", "De un hombre real. Cada sábado,", "en la misma esquina de su universidad,", "con micrófono, bocina y conspiraciones."]),
          "se inspiró en un hombre real", 8.4, "terminal hombre real", y=.5),
    foto("Un hombre solo, en un cuarto", "p13_dentro", "LONE WOLF RADIO", dur=4.8, x=.5, y=.48, tam=900),
    puesto("Número doce", 12, "El hijo del Forastero Misterioso", "New Vegas · El Dorado"),
    puesto("Número once", 11, "El rancho de Ulises", "New Vegas · al este de Nipton"),
    puesto("Número diez", 10, "El final en el que tú destruyes el Mojave", "New Vegas · Dead Money"),
    # ================= 9 · MARGARET
    puesto("Número nueve", 9, "La otra voz de Galaxy News Radio", "Fallout 3 · Three Dog"),
    cam("Three Dog es la voz", "p9_three", "Three Dog", dur=4.0, x=.82, y=.58, tam=360),
    mg_en(F.radio(["Radio Enclave", "Galaxy News Radio", "Agatha"], 1, "Margaret · técnica"), "Alguien más agarra el micrófono", 5.4, "radio Margaret", y=.5),
    mg_en(F.holocinta("Margaret · GNR", ["Solo les voy a poner música,", "porque soy la técnica,", "y un imbécil mató a nuestro locutor.", "Hurra."], "Galaxy News Radio"),
          "solo les voy a poner música", 7.4, "holocinta Margaret", y=.5),
    av("No tiene cuerpo en el juego", "NPC SIN CUERPO", "Margaret: solo existe su voz", dur=3.6),
    com("Neko andaba", "UgxC6Xpfv2bZz5UVngF4AaABAg", dur=7.0),
    # ================= 8 · ROCKOPOLIS
    puesto("Número ocho", 8, "Rockopolis", "Fallout 3 · la ciudad detrás de la roca"),
    mg_en(F.holocinta("Las aventuras de Herbert Dashwood", ["Herbert «Daring» Dashwood", "y su fiel criado necrófago, Argyle"], "Radionovela · GNR"),
          "las aventuras de Herbert Dashwood", 5.6, "holocinta radionovela", y=.5),
    cam("pero el señor Dashwood existe", "p8_dashwood", "Herbert Dashwood", dur=4.0, x=.82, y=.58, tam=360),
    foto("en la Torre Tenpenny", "p8_torre", "TORRE TENPENNY", dur=3.2, x=.24, tam=520),
    foto("hay una pared de piedra", "p8_roca", "LA PUERTA ES LA ROCA", dur=5.0, x=.72, tam=700),
    foto("Solo queda un cuerpo", "p8_cabezon", "ARGYLE", dur=5.0, x=.28, tam=700),
    av("Te da la llave de su caja fuerte", "LLAVE DE LA CAJA FUERTE", "Herbert Dashwood", dur=3.8),
    # ================= 7 · BURKE
    puesto("Número siete", 7, "Las cartas de amor del señor Burke", "Fallout 3 · Megatón"),
    cam("Burke es el tipo del sombrero", "p7_burke", "Señor Burke", dur=4.2, x=.82, y=.58, tam=380),
    av("la ventaja Viuda Negra", "VENTAJA: VIUDA NEGRA", "Nuevas opciones de diálogo", dur=3.6),
    nueva("Son cuatro", "cartas", ["En la primera promete", "En la segunda", "En la tercera", "Y en la cuarta", "construyendo un mundo mejor"], 17.0, y=.48),
    com("DarkRonin nos corrigió", "UgxwRw99T-7XADZIn094AaABAg", dur=6.4, x=.235, y=.22),
    cam("El hombre que quería borrar", "p7_burke", "Señor Burke", dur=4.2, x=.18, y=.58, tam=360),
    # ================= 6 · IGLESIA
    puesto("Número seis", 6, "La iglesia enterrada", "Fallout 4 · Mar Resplandeciente"),
    foto("asoma un techo en la arena", "p6_iglesia", "IGLESIA OLVIDADA", dur=4.4, x=.72, tam=700),
    mg_en(N.con_placa(F.enemigo("SANGUINARIO", 1.0, sub="Te espera en la salida")), "hace aparecer un sanguinario", 4.4, "enemigo sanguinario", x=.25, y=.24),
    com("Philip nos escucha", "Ugw8sc1TutJ-aANAbl94AaABAg", dur=6.4),
    # ================= SUSCRIPCIÓN
    com("El caballero Styr", "UgzH5hz6W2w9mGY8Ho14AaABAg", dur=7.0),
    mg_en(F.rejilla("De cada 100 oyentes", 100, 5, "Solo 5 suscritos", cols=25), "de cada cien personas", 6.0, "rejilla suscritos", y=.50),
    # ================= 5 · LILY TOURETTE
    puesto("Número cinco", 5, "La hermana de Red Tourette", "Fallout 4 · dos bandas de saqueadores"),
    foto("en un almacén de raciones", "p5_almacen", "ALMACÉN FEDERAL DE RACIONES", dur=2.8, x=.26, tam=560),
    foto("en la cervecería Beantown", "p5_cerveceria", "CERVECERÍA BEANTOWN", dur=3.0, x=.74, tam=560),
    nueva("Tom secuestró a Lily", "entregas", ["y la mató", "para que la comida siguiera"], 17.0),
    av("Anotó que mejoró el sabor", "«MEJORÓ EL SABOR»", "Terminal de Tower Tom", dur=3.6),
    mg_en(F.terminal(["> REGISTRO DE RED TOURETTE", "Limpiaron la cervecería.", "Ni rastro de Lily.", "Creo que logró escapar."]), "en la terminal de ella verás", 6.0,
          "terminal Red", y=.5),
    # ================= 4 · FANTASMA DE FENS
    puesto("Número cuatro", 4, "El Fantasma de Fens", "Fallout 4 · alcantarilla de Fens Street"),
    foto("uno pescando con un cráneo", "p4_c2", "VÍCTIMA", dur=4.0, x=.28, tam=640),
    foto("En la pared, cruces", "p4_fantasma", "«X» EN LA PARED", dur=4.0, x=.72, tam=640),
    mg_en(F.holocinta("Querido detective · cinta 4 de 4", ["Yo no quería hacerte daño, detective.", "Ahora estás aquí conmigo,", "y tenemos todo el tiempo del mundo", "para conocernos."], "El Fantasma de Fens"),
          "En la última dice", 10.5, "holocinta Fens", y=.5),
    # ================= 3 · DEACON
    puesto("Número tres", 3, "El hombre que te sigue", "Fallout 4 · Deacon"),
    cam("Deacon, el espía", "p3_deacon", "Deacon", dur=4.0, x=.82, y=.58, tam=380),
    nueva("Era un guardia de Diamond City", "avistamientos", ["Era un guardia", "Era un vagabundo", "Era un cliente", "Y era un caravanero", "Cambia de ropa"], 16.4),
    com("Big D Angelo dice", "UgzaSYjvCuuRvhZOZUJ4AaABAg", dur=8.0, x=.745),
    cam("El mejor espía de la Commonwealth", "p3_deacon", "Deacon", dur=4.0, x=.18, y=.58, tam=360),
    # ================= 2 · CUERVOS
    puesto("Número dos", 2, "Los cuervos", "Fallout 4 · el Instituto"),
    foto("Algunos no son cuervos", "p2_vigilante", "VIGILANTE DEL INSTITUTO", dur=4.6, x=.74, tam=620),
    nueva("Pero en los archivos del juego", "vigilancia", ["Cuatro en Diamond City", "Tres en Goodneighbor", "Y uno en Covenant", "Fíjate en los ojos"], 13.5),
    mg_en(F.antes_despues("Cuervo", ["Ojos grises", "Real"], ["Ojos rojos", "Instituto"], cab_a="CUERVO", cab_d="VIGILANTE"), "Los de verdad los tienen grises", 5.0, "ojos", y=.5),
    # ================= 1 · EL TREN
    puesto("Número uno. El tren", 1, "El tren que llevas puesto", "Fallout 3 · Broken Steel"),
    foto("reparas el metro presidencial", "p1_margot", "METRO PRESIDENCIAL", dur=4.0, x=.72, tam=640),
    foto("hasta la base aérea Adams", "p1_metro2", "DE LA CASA BLANCA A ADAMS", dur=3.4, x=.28, tam=620),
    nueva("Cuando alguien abrió los archivos", "prenda", ["encontró el tren", "Y no va en la cabeza", "va en el brazo"], 10.6),
    av("Tú eres el tren", "TÚ ERES EL TREN", "Broken Steel", dur=3.4, x=.5, y=.22),
    # ================= CIERRE
    com("Nuke nos escribió", "UgxP-8Z_hVXn4tk_QqZ4AaABAg", dur=6.4),
    av("pásate por Crónicas de Tamriel", "CRÓNICAS DE TAMRIEL", "Lo que Skyrim no te dice", dur=4.0, x=.74, y=.24),
    foto("Y si un cuervo se te queda viendo", "p2_cuervos", "TE ESTÁN VIENDO", dur=3.8, x=.74, tam=620),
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


def _t(en):
    """Segundo del ancla en la línea de tiempo (para quitar la capa NV donde haya toma Atlas)."""
    import re
    import unicodedata
    def nz(s):
        s = unicodedata.normalize("NFD", s.lower())
        return re.sub(r"[^a-z0-9 ]+", "", "".join(ch for ch in s if unicodedata.category(ch) != "Mn"))
    r = os.path.join(_AQUI, "timeline.json")
    if not os.path.exists(r):
        return None
    for e in json.load(open(r, encoding="utf-8"))["escenas"]:
        for f in e["frases"]:
            tx = nz(re.sub(r"\[.*?\]", "", f.get("texto", "")))
            k = tx.find(nz(en))
            if k >= 0:
                return f["t0"] + (f["t1"] - f["t0"]) * k / max(1, len(tx))
    return None


def _libre(fx):
    t = _t(fx["en"])
    return t is None or not any(v["de"] - .2 < t + fx["dur"] and t < v["a"] + .2 for v in TOMAS)


FX = TOMAS + [f for f in NV if _libre(f)] + FX

# ---- SFX del JUEGO debajo del Profeta (pipboy/terminal del banco)
PISTAS = [dict(sfx="pipboy", en="Número " + n, vol=.80) for n in ("quince", "catorce", "trece", "doce", "once", "diez", "nueve", "ocho",
                                                                  "siete", "seis", "cinco", "cuatro", "tres", "dos", "uno. El tren")]
PISTAS += [dict(sfx="terminal", en=e, vol=.9) for e in ("Tom secuestró a Lily", "en la terminal de ella verás", "Pero en los archivos del juego",
                                                         "Cuando alguien abrió los archivos")]

# ---- SONIDO DE LAS TOMAS 3D (atlas/sonidos.py: medido uno por uno contra la voz; mp3 copiados a sfx/)
_SON = os.path.join(_AQUI, "atlas", "tomas", "_sonidos.json")
if os.path.exists(_SON) and TOMAS:
    PISTAS += json.load(open(_SON, encoding="utf-8"))["PISTAS"]
