# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «5 atrocidades de Márika que el juego te ESCONDIÓ» (SECUENCIA YT, Runa Caída, 1-dic-2026).
Molde: videos/er_maliketh_atrocidades/efectos.py · reglas: docs/estilo_secuencia_yt.md § REGLA DE ORO y § Runa Caída.
Kit nucleo/mg_er.py + peg_estilos/peg_anim/presenta (tema «er»).
- FICHAS = solo citas en español verificadas (_investigacion/dossier.md § 1-3, [EG]): Iris de la Gracia, Runa de Márika, Marca
  cicatrizada, Marca ulcerada, Letanía de una muerte digna, Bendición de Márika, Trenza dorada. Lo que solo existe en inglés
  (eco de Dectus, Corhyn, D, Rogier, Fia, Ansbach, Cornamentado, Hewg, Roderika, eco del dormitorio, runa de Nightreign) va
  PARAFRASEADO en rótulos `top()` (arriba, y=.10: los clips de Stratek traen el subtítulo inglés abajo) / `ban_p()` o dentro
  de un MG, nunca entre comillas en una ficha.
- HILO DEL VIDEO: `cruces` con las 5 entradas (avance en introb «Hoy van las que el juego escondió»; «ya llevamos tres» en
  p3c; la lista entera en el cierre «Esa es la lista»).
- MG NUEVOS (mg_er, 1-dic): iris_doble ×2 (p5b: los dos ojos; luego el sello «era un engaño») · exterminio ×2 (p4b: lo que
  dice D, «Hasta el último»; p4d: «Las listas de la reina», «Bastaba con no encajar») · puerta_cuerpos ×3 (p3: se levantan
  las columnas; p3b: la luz y la figura, «¿un dios que conocemos?»; p3c: «¿subió y luego los quemó?») · trenza ×2 (p2b:
  plegaria/deseo/confesión; p2c: «Se lo llevó la Matriarca»). Del kit, con datos nuevos: hilos (la Gracia que se corta),
  juramento (lo que ofrecía la reina), ecos ×2 (Melina en Dectus; el dormitorio con Radagon), repudio (la Orden contra el hijo),
  contencion (1 460 → 2 000), cadena (el herrero), dos_nombres (el maldito dios = Márika); presenta: tablero (la Bendición
  «única») y carrusel (la colección).
- MAPAS: mundo.jpg (Árbol Áureo ✅, Farum Azula ⚠, Leyndell ⚠; coordenadas del dossier de Maliketh) y sombras.jpg (Enir-Ilim
  ⚠ por forma = el anillo de .19-.28 × .53-.63; Fortaleza sombría ⚠ a ojo, dossier § 4). NO se usan: Aldea del Chamán (no
  confirmada en el mapa: se enseña con su captura), Gran Ascensor de Dectus (no medido).
- PISTAS voz=True (cortes en sfx/, `post` en guion.py): s_dios_maldito (intro), s_dectus (p4), s_ansbach (p3), s_cornamentado
  (p3b), s_plegaria (p1), s_ella_lo_desea (p1b), s_roderika (p1c); durante cada una SOLO la traducción PARAFRASEADA arriba
  (y=.10), salvo la captura del eco de Dectus.
- CARAS: marika_cara, fia_cara, queelign_cara (recortes desde arriba), maliketh_cara/mohg_cara/radagon_cara (de Maliketh).
  ansbach.png es de espaldas: NO va en tarjeta (Ansbach = pantallas/11). _x_cornamentado_no_es.png NO es el Cornamentado.
  FAB_FX_FINAL=1 python fab.py er_marika_atrocidades fx hoja    previews/fx_NN.jpg (MÍRALAS TODAS)
"""
import os

import mg_er as E
import mg_tes as T
import peg_estilos as PE

_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
_PAN = os.path.join(_AQUI, "pantallas")
_MAP = os.path.join(_AQUI, "mapas")
_FX, _FY = .70, .32     # fichas: arriba a la derecha
TEMA_MAPA = "er"
TEMA = "er"

CAMARA = {}
FUNDIDO = {}

_P = lambda s: os.path.join(_PAN, s + ".jpg")
_G = lambda s: os.path.join(_PEG, s + ".png")
FALTAN = []             # pantallas pedidas que aún no existen (se cubren con su alternativa)


def _hay(slug):
    return os.path.exists(_P(slug))


def pto(xy, nombre, foto=None, tipo=None):
    return (xy[0], xy[1], nombre, tipo, foto) if foto else (xy[0], xy[1], nombre, tipo)


CON_CARA = {"marika", "marika_reina", "melina", "hewg", "roderika", "rogier", "fia", "corhyn", "d_cazador", "queelign",
            "miquella", "malenia", "radahn", "radagon", "godwyn", "messmer", "mohg", "morgott", "godfrey", "godrick",
            "ranni", "rykard", "centinela", "asesina_cuchillo", "zampaheces", "midra"}   # el vitral las vuelve ilegibles


def peg(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **fijo):
    """Pegatina con animación de presentación variada (nucleo/peg_anim.py, regla del 5-nov-2026); los comentarios, tarjeta fija."""
    if slug.startswith("com_"):
        return dict(tipo="mg", fn=T.pegatina(_G(slug), titulo, tam), en=en, dur=dur, x=x, y=y, sale=.3,
                    nombre="pegatina " + slug, ver=1.0)
    import peg_anim as PA
    if (slug.endswith("_cara") or slug in CON_CARA) and "marco" not in fijo:   # vitral y cristal tapan la cara (25-nov)
        rec = PA.es_recorte(_G(slug))
        rot = PA.rotador(PA._video_de(_G(slug)), TEMA)
        fijo["marco"] = rot._saca("marco" + ("R" if rec else ""), [m for m in PA.MARCOS_TODOS if rec or m != "aura"],
                                  lambda o: o not in ("cristal", "vitral"), ult="marco")
    return dict(tipo="mg", fn=PA.variado(_G(slug), titulo, tam, tema=TEMA, **fijo), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre="pegatina " + slug, ver=1.0)


def grande(en, slug, titulo, lado="izq", dur=4.6, tam=600, y=.48, **fijo):
    return peg(en, slug, titulo, dur=dur, x=.25 if lado == "izq" else .75, y=y, tam=tam, **fijo)


def com(en, cid, dur=6.0, x=.28, y=.32, tam=760):
    """Tarjeta del comentario REAL (nucleo/comentarios.tarjeta → pegatinas/com_<id>.png)."""
    return peg(en, "com_" + cid, "", dur=dur, x=x, y=y, tam=tam)


def rel(en, slug, nombre=None, sub=None, dur=4.5, x=.24, y=.44, tam=500):
    """Objeto flotando sobre un círculo de runas."""
    return dict(tipo="mg", fn=PE.reliquia(_G(slug), nombre, sub, tam, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="reliquia " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.8, x=.16, y=.66, tam=300, foco=(.5, .2, 2.0)):
    """Medallón para las menciones rápidas."""
    return dict(tipo="mg", fn=PE.camafeo(_G(slug), nombre, tam, foco, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="camafeo " + slug, ver=1.0)


def aba(fotos, de, a, marcas, nombre, x=.50, y=.58, tam=290):
    """Cartas que se abren en abanico cuando la voz enumera. fotos = [(slug, etiqueta ≤ 12 letras)]."""
    return dict(tipo="mg", fn=PE.abanico([(_G(s), t) for s, t in fotos], tam, tema=TEMA), de=de, a=a, marcas=list(marcas),
                x=x, y=y, sale=.35, nombre="abanico " + nombre, ver=2.0)


def leg(slug, titulo, lineas, de, a, marcas, sello=None, x=.22, y=.45, ancho=400):
    """Expediente de pergamino con retrato en sepia; `sello` = (texto, i_marca) se estampa con la voz."""
    return dict(tipo="mg", fn=PE.legajo(_G(slug), titulo, lineas, sello=sello, ancho=ancho, tema=TEMA), de=de, a=a,
                marcas=list(marcas), x=x, y=y, sale=.35, nombre="legajo " + slug, ver=1.6)


def pant(slug, de, a, zoom=(1.0, 1.10), pan=(0, 0, 0, 0), oscuro=0.0, alt=None):
    """Imagen REAL a pantalla completa (mg_wow.pantalla); si `slug` aún no existe, `alt` (otra pantalla que sí exista)."""
    if not _hay(slug):
        FALTAN.append(slug)
        slug = alt
    import mg_wow as M
    return dict(tipo="pantalla", fn=M.pantalla(_P(slug), zoom, pan, oscuro=oscuro), de=de, a=a,
                entra=.5, sale=.5, nombre="pantalla " + slug, ver=2.0)


def ficha(en, nombre, texto, tipo=None, icono=None, dur=6.0, a=None, y=None):
    """Ficha del inventario con la cita VERIFICADA. Sin `y`, se baja lo justo para que su borde de arriba quede ≥ 4 %."""
    fn = E.descripcion(nombre, texto, tipo=tipo, icono=_G(icono) if icono else None)
    if y is None:
        y = _FY
        try:
            y = max(_FY, (fn(30.0, 60.0, []).shape[0] / 2 + 46) / 1080)
        except Exception:            # stubs de _anclas.py
            pass
    d = dict(tipo="mg", fn=fn, en=en, x=_FX, y=y, sale=.35, nombre="ficha " + nombre, ver=1.6)
    if a:
        d.pop("en")
        d.update(de=en, a=a)
    else:
        d["dur"] = dur
    return d


def puesto(en, arriba, titulo, dur=3.4):
    return dict(tipo="mg", fn=E.puesto(arriba, titulo), en=en, dur=dur, y=.80, sale=.45, nombre="puesto " + titulo, ver=1.4)


def mg(fn, de, a, marcas, nombre, y=.50, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=marcas, x=x, y=y, sale=.4, nombre="MG " + nombre, ver=5.0)


def ban_p(de, a, arriba, titulo, nombre):
    """Rótulo `puesto` abajo con inicio y fin anclados."""
    return mg(E.puesto(arriba, titulo), de, a, [], nombre, y=.80)


def top(de, a, arriba, titulo, nombre):
    """Rótulo `puesto` ARRIBA (y=.10): diálogos que solo existen en inglés, PARAFRASEADOS (nunca entre comillas)."""
    return mg(E.puesto(arriba, titulo), de, a, [], "arriba " + nombre, y=.10)


def msg(lineas, de, a, marcas, nombre, y=.76):
    """Mensaje del suelo (texto ámbar)."""
    return mg(E.mensaje(lineas), de, a, marcas, "mensaje " + nombre, y=y)


def mapa(slug, puntos, de, a, marcas, titulo=None, sub=None, ventana=False, x=.70, y=.42, **kw):
    import mg_mapa as MP
    ruta = next((os.path.join(_MAP, slug + e) for e in (".jpg", ".png") if os.path.exists(os.path.join(_MAP, slug + e))),
                os.path.join(_MAP, slug + ".jpg"))
    fn = MP.mapa(ruta, puntos, TEMA_MAPA, titulo=titulo, sub=sub, modo="ventana" if ventana else "pantalla", **kw)
    if ventana:
        return dict(tipo="mg", fn=fn, de=de, a=a, marcas=marcas, x=x, y=y, sale=.35, nombre="mapa " + (titulo or slug), ver=3.0)
    return dict(tipo="pantalla", fn=fn, de=de, a=a, marcas=marcas, entra=.5, sale=.5, nombre="mapa " + (titulo or slug), ver=4.0)


# VARIAS IMÁGENES A LA VEZ (nucleo/presenta.py): máx. 1 de cada por video.
def _pres(fn, de, a, marcas, nombre):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=4.0)


def _f(fotos):
    return [(_G(s), n) for s, n in fotos]


def carr(fotos, de, a, marcas, titulo=None, marco="carta"):
    import presenta as PR
    return _pres(PR.carrusel(_f(fotos), tema=TEMA, marco=marco, titulo=titulo), de, a, marcas, "carrusel")


def tabl(fotos, hilos, de, a, marcas, titulo=None):
    import presenta as PR
    return _pres(PR.tablero(_f(fotos), hilos, titulo, TEMA), de, a, marcas, "tablero")


# Comentarios (ESTADO.md; tarjetas en pegatinas/com_<id>.png). Cada uno UNA vez, cuando la voz lo lee.
C_MANDRA, C_CHARLIE, C_JOHN = "UgzdZd9a5mn4sCN2h-B4AaABAg", "UgwsFD3Ofi50SwdeBE94AaABAg", "UgwTIGHnawkiPRQTRmt4AaABAg"
C_KAEL, C_ALEX, C_RAZAEL = "UgzUY_9QkcEEoVR_gLF4AaABAg", "UgwPYImhiyoXNme8kyt4AaABAg", "Ugxlbgu5AZduKNbjAB14AaABAg"
C_FRIKIS, C_CALU, C_CESAR = "Ugy5bjcrWwztn1U6fBx4AaABAg", "UgwJLq5OA-jZGLjA9yl4AaABAg", "Ugzf7vW1cQHgG5E59tR4AaABAg"
C_ALDA, C_LEERE = "Ugx3z_nPormXqM52LCV4AaABAg", "Ugzv824L9TKTIdxpnjB4AaABAg"

# Coordenadas (fracción de la imagen). mundo.jpg: dossier de Maliketh § 4. sombras.jpg: ⚠ por forma / a ojo (dossier § 4).
M_ARBOL = (.49, .42)         # Árbol Áureo (✅ el dibujo dorado)
M_LEYNDELL = (.45, .39)      # Leyndell (⚠ por forma)
M_FARUM = (.886, .493)       # Farum Azula (⚠ el remolino del este)
M_ENIR = (.235, .575)        # Enir-Ilim / torre de los cornamentados (⚠ por forma: el anillo .19-.28 × .53-.63)
M_FORT = (.50, .43)          # Fortaleza sombría (⚠ a ojo: el castillo oscuro del centro)

ENTRADAS = ["La Gracia, un engaño", "La orden de exterminio", "La Puerta de cadáveres", "La confesión", "El herrero que reza"]

# Los 7 sonidos ORIGINALES con la voz callada (regla del 31-oct-2026 y regla 10; cortes en sfx/, `post` en guion.py)
P_DIOS = "de un herrero cualquiera. Escúchalo|fin"
P_DECTUS = "dejó grabadas la propia Márika. Escúchalo|fin"
P_ANSBACH = "esa puerta en confianza. Escúchalo|fin"
P_CORN = "te acompaña en la expansión. Escúchalo|fin"
P_PLEG = "lo oyes rezar. Escúchalo|fin"
P_ELLA = "la da por buena. Escúchalo|fin"
P_ROD = "una sola cosa. Escúchalo|fin"
PISTAS = [
    dict(sfx="s_dios_maldito", en=P_DIOS, vol=1.0, voz=True),
    dict(sfx="s_dectus", en=P_DECTUS, vol=1.0, voz=True),
    dict(sfx="s_ansbach", en=P_ANSBACH, vol=1.0, voz=True),
    dict(sfx="s_cornamentado", en=P_CORN, vol=1.0, voz=True),
    dict(sfx="s_plegaria", en=P_PLEG, vol=1.0, voz=True),
    dict(sfx="s_ella_lo_desea", en=P_ELLA, vol=1.0, voz=True),
    dict(sfx="s_roderika", en=P_ROD, vol=1.0, voz=True),
]

FX = [
    # ================================================================ GANCHO
    ban_p(("En la Mesa Redonda hay", -.1), ("Te arregla las armas", 0), "En la Mesa Redonda", "Un viejo encadenado", "mesa"),
    grande(("un viejo encadenado a un", 0), "hewg", "Maestro herrero Hewg", lado="der", dur=4.8, tam=540, y=.44),
    ban_p(("Te arregla las armas", -.1), ("lo oyes hablar solo", -.2), "Te arregla las armas", "Y te las mejora", "armas"),
    cam(("lo oyes hablar solo", 0), "hewg", "Habla solo", dur=4.2, x=.16, y=.40, foco=(.5, .35, 1.2)),
    puesto(("no es de un herrero", -.2), "Escucha lo que dice", "No es de un herrero cualquiera", dur=3.4),
    # ---- PISTA 1: s_dios_maldito (12,2 s) — solo la traducción, arriba
    top((P_DIOS, .1), (P_DIOS, 6.0), "Hewg, mientras forja · en inglés", "Así no. Esto nunca matará a un dios", "pista dios 1"),
    top((P_DIOS, 6.0), (P_DIOS, 12.3), "Hewg, mientras forja · en inglés", "Tiene que matar a un maldito dios", "pista dios 2"),

    # ---- introb · el maldito dios, la reina, las cinco de siempre y el avance
    msg(["Tiene que matar a un dios.", "A un maldito dios."], ("Tiene que matar a un", -.2), ("Eso lo vas a saber", 0),
        [("Tiene que matar a un", 0), ("A un maldito dios", 0)], "maldito dios"),
    ban_p(("Eso lo vas a saber", 0), ("Y te adelanto que la", -.15), "¿A cuál?", "Lo sabrás en el número uno", "sabras"),
    ban_p(("Y te adelanto que la", -.1), ("Esta es la Reina Márika", -.2), "Te lo adelanto", "No te va a gustar nada",
          "adelanto"),
    leg("marika_cara", "Márika la Eterna", ["Diosa de las Tierras Intermedias", "Fundó la Orden Dorada",
                                                  "Hoy, rota dentro del Árbol Áureo"],
        ("Esta es la Reina Márika", -.2), ("Hace unos meses, este", -.2),
        ["Esta es la Reina Márika", "La diosa de las Tierras", "la que fundó la Orden", "la que hoy está rota"],
        sello=("ROTA", 3), ancho=480),
    puesto(("Hace unos meses, este", 0), "Hace unos meses", "Sus cinco peores atrocidades", dur=3.8),
    cam(("El exilio de Godfrey", 0), "godfrey", "El exilio", dur=3.2, x=.16, y=.62),
    ban_p(("La guerra contra los gigantes", -.1), ("Sus hijos escondidos en", -.1), "La segunda", "La guerra contra los gigantes",
          "gigantes"),
    aba([("morgott", "Morgott"), ("mohg_cara", "Mohg")], ("Sus hijos escondidos en", -.2), ("Los cornamentados El Círculo", 0),
        ["Sus hijos escondidos en", ("Sus hijos escondidos en", .6)], "cloacas", x=.30, tam=300),
    ban_p(("Los cornamentados El Círculo", -.1), ("Desde entonces, cada una", -.2), "Y además",
          "Cornamentados · el Círculo roto", "circulo"),
    ban_p(("Desde entonces, cada una", -.1), ("en el video de cada", -.1), "Desde entonces", "Las cinco, contadas enteras",
          "contadas"),
    aba([("messmer", "Messmer"), ("malenia", "Malenia"), ("miquella", "Miquella"), ("radagon_cara", "Radagon")],
        ("en el video de cada", -.2), ("Hoy van las que el", -.3),
        ["en el video de cada", ("en el video de cada", .5), "de sus hijos Así", ("de sus hijos Así", .5)], "hijos",
        tam=270),
    mg(E.cruces(ENTRADAS, total=5, titulo="Lo que el juego escondió", rojo_ultima=True, prefijo=""),
       ("Hoy van las que el", -.2), ("Y un herrero que reza|fin", 1.0),
       ["Una luz que mentía", "Una orden de exterminio dicha", "Una puerta hecha de", "Un mechón de pelo",
        "Y un herrero que reza"], "cruces avance", y=.46),
    com(("Mandraque nos lo recordó", 0), C_MANDRA, dur=6.2),
    puesto(("Pendiente saldado, Mandraque", -.1), "Mandraque", "Pendiente saldado", dur=3.2),

    # ---- introc · Charlie (crítica con burla, sin negar la IA)
    com(("Y Charlie, en el video", 0), C_CHARLIE, dur=12.0, y=.13, tam=620),   # arriba: no tapar el logo ELDEN RING
    cam(("nos dejó su reseña completa", 0), "messmer", "Video de Messmer", dur=3.4, x=.84, y=.66),
    ban_p(("Y Ring, escrito con", -.1), ("Charlie, la voz es", -.1), "Charlie lo escribió", "Ring, con dos enes", "dos enes"),
    ban_p(("Charlie, la voz es", -.1), ("Pero Elden Ring se", -.1), "La voz", "Inteligencia artificial, nunca escondida",
          "voz ia"),
    msg(["Elden Ring.", "Una sola ene."], ("Pero Elden Ring se", -.1), ("Hasta la máquina lo sabe|fin", .6),
        [("Pero Elden Ring se", 0), ("con una sola ene", 0)], "una ene"),
    ban_p(("Y ahora sí Empezamos", -.1), ("Número cinco. La Gracia", -.3), "Empezamos por", "La luz del primer minuto",
          "la luz"),
    cam(("Empezamos por la luz", 0), "sitio_gracia", "La luz", dur=3.8, x=.84, y=.40, foco=(.5, .5, 1.0)),

    # ================================================================ N.º 5 · LA GRACIA ERA UN ENGAÑO
    puesto(("Número cinco. La Gracia", 0), "Número 5", "La Gracia era un engaño", dur=4.2),
    pant("capilla_espera", ("Desde que sales de", -.2), ("Los sitios de gracia donde", -.1), zoom=(1.0, 1.08)),
    ban_p(("Desde que sales de", -.1), ("Los sitios de gracia donde", -.2), "Capilla de la Espera",
          "Te guía una luz dorada", "capilla"),
    peg(("Los sitios de gracia donde", 0), "sitio_gracia", "Un sitio de gracia", dur=3.6, x=.80, y=.40),
    ban_p(("Los rayos que te señalan", -.1), ("Todo el juego te dice", -.2), "La gracia", "Te señala el camino", "rayos"),
    puesto(("Todo el juego te dice", 0), "Todo el juego te dice", "Es la bendición de la reina", dur=5.6),
    cam(("que es la bendición de", 0), "marika_reina", "La reina", dur=3.0, x=.16, y=.40, foco=(.5, .3, 1.6)),
    mg(E.hilos("La Gracia de Márika", ["Sus héroes", "Su cruzada", "Los Sinluz"], titulo="Ella la dio"),
       ("Ya lo dice su nombre", -.2), ("gente a la que la", 2.4),
       ["Ya lo dice su nombre", "la Gracia de Márika Ella", ("la Gracia de Márika Ella", .5), "Ella la dio y",
        "y ella te la quitó"], "hilos gracia"),
    pant("reino_sombras", ("En la expansión, en el Reino", -.2), ("hay un objeto que", .2), zoom=(1.0, 1.08)),
    ban_p(("En la expansión, en el Reino", -.1), ("hay un objeto que", -.1), "En la expansión", "El Reino de las Sombras",
          "reino"),
    ban_p(("hay un objeto que", -.1), ("Se llama Iris de", -.2), "Un objeto de misión", "Casi nadie lo lee", "nadie lee"),
    rel(("Se llama Iris de", 0), "iris_gracia", "Iris de la Gracia", "objeto de misión", dur=4.6),
    ficha(("este artificio fue empleado", -2.0), "Iris de la Gracia",
          "…empleado por los sacerdotes del Árbol Áureo para calmar, de forma muy efectiva, los temores de su *rebaño*.",
          tipo="Objeto clave", icono="iris_gracia", a=("Así llama el juego a", .8)),
    cam(("los sacerdotes del Árbol Áureo", 0), "sitio_gracia", "Los sacerdotes del Árbol", dur=4.4, x=.16, y=.62,
        foco=(.5, .5, 1.0)),
    msg(["Rebaño."], ("Así llama el juego a", -.2), ("Y la Gracia era el", 0), [("Así llama el juego a", 0)], "rebano"),
    ban_p(("Y la Gracia era el", -.1), ("Pero hay un segundo", -.2), "La Gracia", "Un artificio para tenerlo tranquilo",
          "tranquilo"),
    cam(("Pero hay un segundo", 0), "iris_gracia", "El primero", dur=3.4, x=.84, y=.40, foco=(.5, .5, 1.0)),
    rel(("El Iris de la Ocultación", 0), "iris_ocultacion", "Iris de la Ocultación", "el hermano", dur=2.1),
    mg(E.iris_doble(iconos=(_G("iris_gracia"), _G("iris_ocultacion"))),
       ("Mismos sacerdotes, mismo artificio", 0), ("Y en japonés es todavía", -.3),
       ["Mismos sacerdotes, mismo artificio", "intensificar los temores de su"], "iris doble 1"),
    mg(E.iris_doble(iconos=(_G("iris_gracia"), _G("iris_ocultacion"))),
       ("Y en japonés es todavía", -.2), ("En el video de Messmer viste", -.2),
       [("Y en japonés es todavía", 0), ("Y en japonés es todavía", .7), "era un engaño Y por"], "iris doble 2"),
    grande(("En el video de Messmer viste", 0), "queelign_cara", "Queelign recibe el iris", lado="der", dur=4.4, tam=480),
    ban_p(("Lo que no te contamos", -.1), ("Y la Gracia viene de", -.2), "Lo que no te contamos", "La letra pequeña",
          "letra pequena"),
    cam(("Y la Gracia viene de", 0), "marika_cara", "Una sola persona", dur=3.6, x=.16, y=.40, foco=(.5, .3, 1.4)),
    ficha(("La Runa de Márika lo", 0), "Runa de Márika",
          "Restos dorados de la Gracia concedida personalmente por la reina Márika a los héroes que se unieron a la cruzada "
          "por ella. El brillo de la Gracia de la reina Márika *ciega* hasta a los más hábiles.",
          tipo="Objeto consumible", icono="runa_marika", a=("Ciega. Lo pone la", .6)),
    rel(("restos dorados de la", 0), "runa_marika", "Runa de Márika", "restos dorados de la Gracia", dur=6.0),
    cam(("El brillo de la Gracia", 0), "marika_cara", "La reina Márika", dur=4.2, x=.16, y=.62, foco=(.5, .3, 1.4)),
    msg(["Ciega."], ("Ciega. Lo pone la", -.1), ("propia runa|fin", .9), [("Ciega. Lo pone la", 0)], "ciega"),
    ban_p(("Y a los que ella", -.1), ("La Marca cicatrizada de", -.2), "Sus elegidos", "Los marcaba", "marcaba"),
    rel(("La Marca cicatrizada de", 0), "marca_cicatrizada", "Marca cicatrizada", "talismán", dur=5.2),
    ficha(("es un ojo grabado", -.6), "Marca cicatrizada de Márika",
          "Un ojo grabado con una Runa de Elden. Se dice que se trata del sello de la Reina Márika… Estos sellos representan "
          "el *deber de por vida* de aquellos elegidos por los dioses.",
          tipo="Talismán", icono="marca_cicatrizada", a=("Su hermana mayor, la", -.3)),
    cam(("Se dice que es el", 0), "marika_cara", "El sello de la reina", dur=4.4, x=.16, y=.62, foco=(.5, .3, 1.4)),
    rel(("Su hermana mayor, la", 0), "marca_ulcerada", "Marca ulcerada", "la hermana mayor", dur=5.4),
    ficha(("la pesada carga carcome", -1.0), "Marca ulcerada de Márika",
          "La pesada carga carcome al portador encargado de llevarla, como una *maldición* de la que no es posible librarse.",
          tipo="Talismán", icono="marca_ulcerada", a=("Así que esto es lo", .2)),
    mg(E.juramento(["Una luz que te calma", "O que te asusta, según convenga", "Un ojo grabado para sus favoritos"],
                   firmas=3, remate="No se quita", titulo="Lo que te ofrecía la reina"),
       ("Así que esto es lo", -.1), ("Si la Gracia era el", .2),
       ["Una luz que calma o", "o que asusta según convenga", "Y a sus favoritos les", "un ojo grabado que ya",
        "que ya no se quita"], "juramento"),
    aba([("iris_gracia", "Calma"), ("iris_ocultacion", "Miedo")], ("Si la Gracia era el", -.1), ("ahora toca ver qué", .4),
        ["era el palo y", "y la zanahoria ahora"], "palo y zanahoria", y=.36, tam=260),   # sin tapar el rótulo de abajo
    ban_p(("Si la Gracia era el", -.1), ("ahora toca ver qué", -.1), "Si la Gracia era", "El palo y la zanahoria", "palo"),
    ban_p(("ahora toca ver qué", -.1), ("Número cuatro: la orden", -.3), "Ahora, los que no querían",
          "Ni lo uno ni lo otro", "ni uno"),

    # ================================================================ N.º 4 · LA ORDEN DE EXTERMINIO
    puesto(("Número cuatro: la orden", 0), "Número 4", "La orden de matarlos a todos", dur=4.8),
    cam(("la orden de matarlos a", 0), "d_cazador", "Hasta el último", dur=3.6, x=.84, y=.40, foco=(.5, .3, 1.3)),
    ban_p(("Para subir a la meseta", -.1), ("Casi todo el mundo lo", -.2), "Para subir a Altus",
          "El Gran Ascensor de Dectus", "dectus"),
    pant("ascensor_dectus", ("Casi todo el mundo lo", -.2), ("aparece Melina Y", 0), zoom=(1.0, 1.08)),
    ban_p(("Casi todo el mundo lo", -.1), ("Pero si descansas en", -.2), "Casi todo el mundo", "Sube sin mirar atrás",
          "sin mirar"),
    cam(("Pero si descansas en", 0), "sitio_gracia", "La gracia de al lado", dur=3.6, x=.16, y=.62, foco=(.5, .5, 1.0)),
    peg(("aparece Melina Y", 0), "melina", "Melina", dur=4.2, x=.80, y=.40),
    ban_p(("Y te recita, palabra", -.1), (P_DECTUS, -.05), "Palabra por palabra", "Grabadas por la propia Márika",
          "recita"),
    # ---- PISTA 2: s_dectus (18,3 s)
    top((P_DECTUS, .1), (P_DECTUS, 6.4), "El eco de Márika · en inglés", "El Árbol Áureo lo gobierna todo",
        "pista dectus 1"),
    pant("17_eco_dectus", (P_DECTUS, 6.0), (P_DECTUS, 18.3), zoom=(1.0, 1.06)),
    top((P_DECTUS, 6.4), (P_DECTUS, 18.3), "El eco de Márika · en inglés", "Únete a la Orden, o arrástrate al margen",
        "pista dectus 2"),

    # ---- p4b · el trato, Corhyn, D y la Letanía
    mg(E.ecos(["El Árbol Áureo lo gobierna todo.", "La elección es tuya.", "Únete a la Orden, o despójate de ella,",
               "y arrástrate por los márgenes."], firma="Melina, en el ascensor", revela="la propia Márika",
              titulo="Lo que recita Melina"),
       ("el Árbol Áureo lo gobierna", -1.4), ("Únete o arrástrate Ese", -.1),
       ["el Árbol Áureo lo gobierna", "La elección es tuya Únete", "Únete a la Orden o", "y arrástrate por los márgenes",
        "como un advenedizo sin poder"], "ecos dectus"),
    msg(["Únete o arrástrate."], ("Únete o arrástrate Ese", -.1), ("Y el clérigo Corhyn, en", 0),
        [("Únete o arrástrate Ese", 0)], "unete"),
    grande(("Y el clérigo Corhyn, en", 0), "corhyn", "El clérigo Corhyn", lado="izq", dur=4.8, tam=480),
    top(("se funda en el principio", -.1), ("Ahora mira lo que la", -.2), "Corhyn, sobre la Orden",
        "Márika, el único dios verdadero", "corhyn"),
    ban_p(("Ahora mira lo que la", -.1), ("En el video de Maliketh", -.2), "La Orden Dorada", "Y los que no encajaban",
          "no encajaban"),
    cam(("En el video de Maliketh", 0), "maliketh_cara", "Video de Maliketh", dur=3.4, x=.16, y=.62, foco=(.5, .35, 1.2)),
    grande(("conociste a D, el cazador", 0), "d_cazador", "D, el cazador", lado="der", dur=5.0, tam=500),
    top(("Hoy toca lo que dice", -.1), ("Dice que esos muertos que", -.3), "D, en la Mesa Redonda", "Si le hablas varias veces",
        "varias veces"),
    mg(E.exterminio(titulo="Lo que dice D", filas=["Los muertos que caminan", "Fuera de los principios de la Orden",
                                                    "Manchan la guía del oro", "Alimañas"], remate="Hasta el último"),
       ("Dice que esos muertos que", -.3), ("Y el juego te da", -.1),
       ["esos muertos que caminan", "quedan fuera de los principios", "Que su mera existencia mancha",
        "exterminar a esas alimañas", "Hasta el último Alimañas"], "exterminio D"),
    ban_p(("Y el juego te da", -.1), ("La Letanía de una muerte", -.2), "Y el juego", "Te da el arma para hacerlo", "arma"),
    rel(("La Letanía de una muerte", 0), "letania", "Letanía de una muerte digna", "encantamiento", dur=6.4),
    ficha(("Su descripción acaba así", -.4), "Letanía de una muerte digna",
          "La función de estos cazadores es erradicar la causa profanada: todo por la *perfección de la Orden Dorada*.",
          tipo="Encantamiento", icono="letania", a=("perfección Así habla un", .4)),
    cam(("Su descripción acaba así", 0), "d_cazador", "Los cazadores", dur=4.6, x=.16, y=.62, foco=(.5, .3, 1.3)),
    ban_p(("Así habla un exterminio", -.1), ("Y ahora la parte que", -.2), "Así habla un exterminio",
          "Cuando tiene buena caligrafía", "caligrafia"),

    # ---- p4c · la raíz, Godwyn y tres comentarios
    ban_p(("Y ahora la parte que", -.1), ("De dónde salen quienes", -.1), "Ahora, la parte", "Que casi nadie conecta",
          "conecta"),
    ban_p(("De dónde salen quienes", -.1), ("De una raíz que brota", -.2), "¿De dónde salen", "Quienes viven en la muerte?",
          "de donde"),
    mapa("mundo", [pto(M_ARBOL, "Árbol Áureo", _P("arbol_aureo"), "poder")], ("De una raíz que brota", -.3),
         ("del cadáver de Godwyn", .3), [("bajo el Árbol Áureo la", 0)], titulo="Bajo el Árbol Áureo",
         sub="De ahí brota la raíz", ventana=True, x=.70, y=.42, entrada="pliegue"),
    rel(("la raíz mortuoria Y", 0), "raiz_muerte", "Raíz mortuoria", None, dur=3.8),
    grande(("del cadáver de Godwyn", 0), "godwyn", "Godwyn, el Dorado", lado="der", dur=4.6, tam=560),
    ban_p(("El primer semidiós en", -.1), ("Godwyn era hijo de", -.2), "El primer semidiós en morir",
          "La Noche de los Cuchillos Negros", "noche"),
    mg(E.repudio("La Orden de Márika", [("Godwyn", "su hijo"), ("Quienes viven en la muerte", "nacen de su cuerpo")],
                 titulo="La madre contra el hijo", remate="Exterminio"),
       ("Godwyn era hijo de", -.3), ("Por cierto, John lleva", -.1),
       ["Godwyn era hijo de", "manda exterminar a los", "del cuerpo de su hijo"], "repudio"),
    com(("Por cierto, John lleva", 0), C_JOHN, dur=7.6),
    pant("16_noche_trailer_godwyn", ("Aquí lo tienes, John", -.2), ("Y Kaelisaac, desde México", -.1), zoom=(1.0, 1.07)),
    ban_p(("Aquí lo tienes, John", -.1), ("Y Kaelisaac, desde México", -.2), "Aquí lo tienes, John", "Muerto, pero lo tienes",
          "john"),
    com(("Y Kaelisaac, desde México", 0), C_KAEL, dur=7.6),
    ban_p(("Tiene su explicación en", -.1), ("Pero a las asesinas de", -.2), "Versión de España",
          "Noche de los Puñales Negros", "punales"),
    grande(("Pero a las asesinas de", 0), "asesina_cuchillo", "Asesina de los Cuchillos Negros", lado="der", dur=5.0,
           tam=460),
    msg(["Cuchillos."], ("Así que, a partir de", -.1), ("Ni el propio juego se", 0), [("a partir de hoy, Cuchillos", 0)],
        "cuchillos"),
    ban_p(("Ni el propio juego se", -.1), ("Y Alexander nos cuenta", -.2), "Ni el propio juego", "Se ponía de acuerdo",
          "acuerdo"),
    com(("Y Alexander nos cuenta", 0), C_ALEX, dur=8.6),
    ban_p(("Alexander, la Orden Dorada", -.1), ("Pero no todos en la", -.3), "Alexander", "La Orden pensaba igual",
          "alexander"),

    # ---- p4d · Rogier, Fia y las listas
    ban_p(("Pero no todos en la", -.1), ("Rogier, el hechicero, te", -.2), "En la Mesa Redonda", "No todos pensaban igual",
          "no todos"),
    cam(("pensaban como el cazador", 0), "d_cazador", "El cazador", dur=3.0, x=.16, y=.40, foco=(.5, .3, 1.3)),
    grande(("Rogier, el hechicero, te", 0), "rogier", "Rogier, el hechicero", lado="der", dur=4.6, tam=480),
    top(("esas almas no han cometido", -.1), ("Tienen todo el derecho a", -.1), "Rogier, de esas almas",
        "No han cometido ningún delito", "rogier delito"),
    top(("Tienen todo el derecho a", -.1), ("Un fallo de la Orden No", -.2), "Rogier", "Tocaron un fallo de la Orden",
        "rogier fallo"),
    msg(["Un fallo de la Orden.", "No un crimen suyo."], ("Un fallo de la Orden No", -.2), ("Un fallo del sistema de", 0),
        [("Un fallo de la Orden No", 0), ("No un crimen suyo", 0)], "fallo"),
    ban_p(("Un fallo del sistema de", -.1), ("Y Fia, la Consorte de", -.2), "Un fallo del sistema de Márika",
          "Y pagaban ellos", "pagaban"),
    grande(("Y Fia, la Consorte de", 0), "fia_cara", "Fia, la Consorte de los Finados", lado="der", dur=5.0, tam=480),
    top(("que detengas la persecución", -.1), ("Y a los de la Orden", -.1), "Fia", "Detén la persecución", "fia"),
    top(("Y a los de la Orden", -.1), ("La reina que te ofrecía", -.2), "Fia, de la Orden", "Brutos dogmáticos", "brutos"),
    mg(E.exterminio(titulo="Las listas de la reina", filas=["Los que no se unían", "Los que vivían en la muerte",
                                                            "Los que no encajaban"], remate="Bastaba con no encajar"),
       ("La reina que te ofrecía", -.2), ("Y ahora vamos a ver", -.1),
       ["La reina que te ofrecía", "también firmaba las listas", "Y para eso no hacía", "Bastaba con no encajar"],
       "exterminio listas"),
    ban_p(("Y ahora vamos a ver", -.1), ("Porque para eso también", -.1), "Ahora, de dónde sacó", "Su divinidad",
          "divinidad"),
    peg(("de dónde sacó ella su", 0), "marika_reina", "Su divinidad", dur=4.6, x=.78, y=.42, tam=500,
        marco="carta", estancia="flota"),
    ban_p(("Porque para eso también", -.1), ("Número tres. Un dios", -.3), "Para eso también",
          "Hizo falta una pila de cuerpos", "pila"),

    # ================================================================ N.º 3 · LA PUERTA DE CADÁVERES
    puesto(("Número tres. Un dios", 0), "Número 3", "Un dios que conocemos demasiado bien", dur=4.6),
    mapa("sombras", [pto(M_ENIR, "Enir-Ilim", _P("enir_ilim"), "meta")], ("En el Reino de las Sombras hay una", -.3),
         ("En lo alto está Enir-Ilim", .2), [("hay una torre gigantesca", 0)], titulo="Reino de las Sombras",
         sub="La torre de los cornamentados", ventana=True, x=.70, y=.42, entrada="desenrolla", margen=.22),
    ban_p(("los que el juego llama", -.1), ("En lo alto está Enir-Ilim", -.2), "Los cornamentados",
          "En inglés, Hornsent", "hornsent"),
    pant("enir_ilim", ("En lo alto está Enir-Ilim", -.2), ("Y al final de la escalinata", 0), zoom=(1.0, 1.08)),
    ban_p(("En lo alto está Enir-Ilim", -.1), ("Y al final de la escalinata", -.2), "Su ciudad sagrada", "Enir-Ilim",
          "enir"),
    pant("15_enir_ilim_escalinata", ("Y al final de la escalinata", -.2), ("una puerta enorme la", 0), zoom=(1.0, 1.06)),
    pant("puerta_divinidad", ("una puerta enorme la", -.2), ("De cerca, no Las", -.2), zoom=(1.0, 1.10)),
    ban_p(("una puerta enorme la", -.1), ("De cerca, no Las", -.3), "Al final de la escalinata",
          "La Puerta de la Divinidad", "puerta"),
    mg(E.puerta_cuerpos(arriba="La Puerta de la Divinidad", abajo="Innumerables cuerpos prensados y fundidos",
                        pregunta=""),
       ("De cerca, no Las", -.2), ("Ahí es donde Miquella intenta", -.1), ["Las columnas están hechas"],
       "puerta cuerpos 1"),
    peg(("Ahí es donde Miquella intenta", 0), "miquella", "Miquella", dur=3.8, x=.80, y=.40),
    cam(("en el video de Radahn", 0), "radahn", "Video de Radahn", dur=3.2, x=.16, y=.62),
    # sin subtítulo (zoom arriba) hasta que se OYE la línea; luego la captura entera con «birthplace of a god»
    pant("11_ansbach_puerta", ("Lo que no contamos es", -.2), (P_ANSBACH, 7.4), zoom=(1.25, 1.30), pan=(0, -1, 0, -1)),
    pant("11_ansbach_puerta", (P_ANSBACH, 7.4), (P_ANSBACH, 15.0), zoom=(1.0, 1.05)),
    cam(("el viejo caballero de Mohg", 0), "mohg_cara", "Mohg", dur=3.2, x=.84, y=.40, foco=(.5, .3, 1.2)),
    top(("lo que dice Ansbach, el", -.1), (P_ANSBACH, -.05), "Ansbach", "El viejo caballero de Mohg", "ansbach"),
    # ---- PISTA 3: s_ansbach (14,9 s)
    top((P_ANSBACH, .1), (P_ANSBACH, 7.4), "Ansbach · en inglés", "Una puerta divina, un secreto bien guardado",
        "pista ansbach 1"),
    top((P_ANSBACH, 7.4), (P_ANSBACH, 15.0), "Ansbach · en inglés", "La cuna de un dios que conocemos bien",
        "pista ansbach 2"),

    # ---- p3b · la cuna, la aldea, Messmer y el Cornamentado
    ban_p(("la torre de las sombras guarda", -.2), ("Esa puerta fue una vez", -.2), "Ansbach",
          "Una puerta divina, bien guardada", "secreto"),
    ban_p(("Esa puerta fue una vez", -.1), ("Ansbach no dice el", -.3), "Ansbach",
          "La cuna de un dios que conocemos", "cuna"),
    ban_p(("Ansbach no dice el", -.1), ("Pero en todo Elden Ring", -.2), "Ojo: Ansbach no dice el nombre",
          "El juego no lo confirma", "no confirma"),
    mg(E.puerta_cuerpos(arriba="La cuna de un dios", abajo="Cuerpos prensados y fundidos",
                        pregunta="¿Un dios que conocemos demasiado bien?", semilla=7),
       ("Pero en todo Elden Ring", -.3), ("Márika era de ahí", 0),
       [("Pero en todo Elden Ring", 0), "Y solo una nació en", ("Y solo una nació en", 1.4)], "puerta cuerpos 2"),
    cam(("Márika era de ahí", 0), "marika_cara", "Márika", dur=3.6, x=.16, y=.40, foco=(.5, .3, 1.4)),
    ban_p(("que nació en una aldea", -.1), ("una aldea que los cornamentados", -.1), "Donde nació",
          "Una aldea de chamanas", "chamanas"),
    ban_p(("una aldea que los cornamentados", -.1), ("Y lo que hizo después", -.2), "Su aldea",
          "Maltratada por los cornamentados", "maltrato"),
    grande(("ya lo contamos en el video de Messmer", 0), "messmer", "Messmer, su hijo", lado="izq", dur=4.6, tam=480),
    ban_p(("mandó a su hijo a", -.1), ("Pero hay alguien que", -.2), "Su hijo Messmer",
          "A quemar a los cornamentados", "quemar"),
    ban_p(("Pero hay alguien que", -.1), ("El Cornamentado, el que", -.2), "Alguien lo resume", "En una sola línea",
          "una linea"),
    # sin subtítulo antes de la PISTA; con su línea exacta («By Marika long betray'd, set aflame») mientras se oye
    pant("10_cornamentado", ("El Cornamentado, el que", -.2), (P_CORN, -.05), zoom=(1.25, 1.30), pan=(0, -1, 0, -1)),
    pant("10_cornamentado", (P_CORN, -.05), (P_CORN, 6.5), zoom=(1.0, 1.04)),
    top(("El Cornamentado, el que", -.1), (P_CORN, -.05), "El Cornamentado", "Tu compañero en la expansión", "corn"),
    # ---- PISTA 4: s_cornamentado (6,4 s)
    top((P_CORN, .1), (P_CORN, 6.5), "El Cornamentado · en inglés", "Traicionados por Márika, y al fuego",
        "pista corn"),

    # ---- p3c · traicionados, la pregunta, Razael y la campaña
    top(("el Árbol Áureo es el enemigo", -.2), ("Traicionados por Márika durante", -.1), "El Cornamentado",
        "El Árbol Áureo, enemigo de su pueblo", "enemigo"),
    ban_p(("Traicionados por Márika durante", -.1), ("Traicionados No vencidos", -.2), "Por Márika",
          "Traicionados, y luego al fuego", "traicion"),
    msg(["Traicionados.", "No vencidos."], ("Traicionados No vencidos", -.2), ("Primero la traición, luego", 0),
        [("Traicionados No vencidos", 0), ("No vencidos traicionados", 0)], "traicionados"),
    ban_p(("Primero la traición, luego", -.1), ("Y al final de su", -.2), "Primero la traición", "Luego el fuego",
          "fuego"),
    ban_p(("Y al final de su", -.1), ("tu señor ha caído", -.3), "Al final de su historia", "Cuando su odio se cumple",
          "odio"),
    top(("tu señor ha caído", -.2), ("Así que esta es la", -.2), "El Cornamentado, a Márika",
        "Tú eres la siguiente", "siguiente"),
    mg(E.puerta_cuerpos(arriba="La Puerta de la Divinidad", abajo="Hecha con los cuerpos de otros",
                        pregunta="¿Subió, y luego quemó a quienes la construyeron?", semilla=11),
       ("esta es la pregunta que", -.3), ("Por cierto, Razael nos", -.1),
       ["esta es la pregunta que", "subió Márika a esa puerta", "y luego quemó a los"], "puerta cuerpos 3"),
    com(("Por cierto, Razael nos", 0), C_RAZAEL, dur=12.4),
    cam(("pero el de Malenia estaba", 0), "malenia", "Video de Malenia", dur=3.8, x=.84, y=.62),
    ban_p(("Razael, en este video", -.1), ("y lo que no está confirmado", -.1), "Razael",
          "Cada cita sale del juego", "cita"),
    ban_p(("y lo que no está confirmado", -.1), ("Si encuentras una falacia", -.1), "Lo no confirmado",
          "Va como pregunta", "pregunta"),
    msg(["Trae el objeto."], ("Si encuentras una falacia", -.1), ("Nosotros ya llevamos tres", 0),
        [("trae el objeto Nosotros", 0)], "objeto"),
    mg(E.cruces(ENTRADAS, total=5, titulo="Ya llevamos tres", rojo_ultima=True, prefijo=""),
       ("Nosotros ya llevamos tres", -.4), ("Y un dato antes del", .2),
       [("Nosotros ya llevamos tres", 0), ("Nosotros ya llevamos tres", .5), ("Nosotros ya llevamos tres", 1.0)],
       "cruces tres", y=.46),
    mg(E.contencion(barra="Suscriptores del canal", freno="1 460", grito="2 000", remate="Basta con un botón"),
       ("hoy somos mil cuatrocientos", -.3), ("Número dos. La confesión", -.3),
       ["hoy somos mil cuatrocientos", "y el siguiente objetivo son", "son dos mil Para", "Basta con el botón"],
       "contencion subs"),

    # ================================================================ N.º 2 · LA CONFESIÓN QUE NADIE OYÓ
    puesto(("Número dos. La confesión", 0), "Número 2", "La confesión que nadie oyó", dur=4.4),
    cam(("Número dos. La confesión", .3), "trenza_dorada", "La confesión", dur=3.8, x=.84, y=.40, foco=(.5, .5, 1.0)),
    pant("05_aldea_chaman_titulo", ("Volvamos a la aldea donde", -.2), ("y casi nadie la ha", 0), zoom=(1.0, 1.06)),
    top(("Se llama la Aldea del", -.1), ("y casi nadie la ha", -.1), "Su aldea natal", "La Aldea del Chamán", "aldea"),
    ban_p(("y casi nadie la ha", -.1), ("Detrás de la Fortaleza sombría", -.2), "Casi nadie la ha visto",
          "Está escondida", "escondida"),
    mapa("sombras", [pto(M_FORT, "Fortaleza sombría", _P("fortaleza_sombria"), "inicio")],
         ("Detrás de la Fortaleza sombría", -.3), ("hay una estatua de Márika", .6), [("Detrás de la Fortaleza sombría", .3)],
         titulo="Fortaleza sombría", sub="Detrás, una de sus gracias", ventana=True, x=.70, y=.42, entrada="mesa",
         margen=.22),
    ban_p(("hay una estatua de Márika", -.1), ("el gesto de Oh, madre", -.3), "Junto a una gracia",
          "Una estatua de Márika", "estatua"),
    pant("07_gesto_oh_madre", ("el gesto de Oh, madre", -.3), ("Si no, nunca sabes", -.1), zoom=(1.0, 1.06)),
    top(("el gesto de Oh, madre", -.1), ("Si no, nunca sabes", -.1), "El gesto", "Oh, madre", "oh madre"),
    ban_p(("Si no, nunca sabes", -.1), ("Y en la entrada te", -.2), "Sin el gesto", "Nunca sabes que existe",
          "existe"),
    grande(("te esperan dos Centinelas agrestes", 0), "centinela", "Centinela agreste", lado="izq", dur=5.2, tam=480),
    ban_p(("los caballeros dorados que", -.1), ("Cada uno lleva una", -.2), "Dos Centinelas agrestes",
          "Guardan los caminos del Árbol", "centinelas"),
    rel(("Cada uno lleva una", 0), "bendicion_marika", "Bendición de Márika", "una por Centinela", dur=4.4),
    ficha(("Ese objeto lo conocimos", 0), "Bendición de Márika", "Creada por Márika para Messmer. Fue la *única* que preparó.",
          tipo="Objeto consumible", icono="bendicion_marika", a=("La única Entonces, qué", .6)),
    cam(("en el video de Messmer y su", 0), "messmer", "Video de Messmer", dur=3.6, x=.16, y=.62),
    tabl([("bendicion_marika", "Bendición de Márika"), ("messmer", "Messmer"), ("centinela", "Centinelas de la aldea")],
         [(0, 1), (0, 2)], ("La única Entonces, qué", -.2), ("Dentro, entre campos de", -.1),
         ["La única Entonces, qué", ("La única Entonces, qué", .6), "qué hacen dos guardianes"], titulo="¿La única?"),

    # ---- p2b · la Trenza dorada
    pant("06_aldea_chaman_flores", ("Dentro, entre campos de", -.2), ("hay un tronco enorme", .3), zoom=(1.0, 1.08)),
    ban_p(("hay un tronco enorme", -.1), ("un talismán pequeño la", -.1), "Entre flores", "Un tronco enorme", "tronco"),
    rel(("un talismán pequeño la", 0), "trenza_dorada", "Trenza dorada", "talismán", dur=4.6),
    ficha(("Una trenza de cabello dorado", -.4), "Trenza dorada",
          "Una trenza de cabello dorado cortada. La ofrenda de la reina Márika a la *Matriarca*.",
          tipo="Talismán", icono="trenza_dorada", a=("La Matriarca es la anciana", .2)),
    cam(("La ofrenda de la reina", 0), "marika_cara", "Su ofrenda", dur=4.0, x=.16, y=.62, foco=(.5, .3, 1.4)),
    ban_p(("La Matriarca es la anciana", -.1), ("Y termina así Cuál", -.2), "La Matriarca",
          "En japonés, la Gran Madre", "matriarca"),
    mg(E.trenza(remate="Márika nunca regresó a casa", icono=_G("trenza_dorada")),
       ("Y termina así Cuál", -.2), ("Una confesión En japonés", -.1),
       ["Cuál fue su plegaria", "Su deseo, su confesión", "su confesión No queda", "y Márika nunca regresó"],
       "trenza 1"),
    ban_p(("Una confesión En japonés", -.1), ("La diosa de la Orden", -.2), "Una confesión · en japonés",
          "La del pecador ante el sacerdote", "japones"),
    cam(("La diosa de la Orden", 0), "marika_cara", "La diosa de la Orden", dur=4.2, x=.16, y=.40, foco=(.5, .3, 1.4)),
    ban_p(("dejó un mechón de pelo", -.1), ("En el video de Melina", -.2), "Dejó un mechón, confesó algo",
          "Y no volvió jamás", "jamas"),
    cam(("En el video de Melina", 0), "melina", "Video de Melina", dur=3.8, x=.84, y=.38),
    ban_p(("también bañó su aldea", -.1), ("Primero el oro, para", -.2), "También bañó su aldea en oro",
          "Sin nadie a quien sanar", "oro"),
    msg(["Primero el oro, para nadie.", "Luego la confesión, ante nadie."], ("Primero el oro, para", -.2),
        ("Frikis nos cuenta que", -.2), [("Primero el oro, para", 0), ("Luego la confesión, ante", 0)], "ante nadie"),
    com(("Frikis nos cuenta que", 0), C_FRIKIS, dur=9.0),
    pant("07_gesto_oh_madre", ("Frikis, una pregunta en", -.2), ("Y qué confesó Ojo", -.1), zoom=(1.06, 1.0),
         pan=(.3, 0, -.3, 0)),
    ban_p(("Frikis, una pregunta en", -.1), ("Y qué confesó Ojo", -.2), "Frikis, una pregunta",
          "¿Cuántas veces hiciste el gesto?", "frikis"),

    # ---- p2c · el pecado del Árbol (⚠ especulación, como pregunta)
    ban_p(("Y qué confesó Ojo", -.1), ("Pero en Nightreign, el", -.2), "¿Qué confesó?", "Ojo: el juego no lo dice",
          "no lo dice"),
    ban_p(("Pero en Nightreign, el", -.1), ("hay una runa que habla", -.1), "Nightreign", "El juego hermano", "nightreign"),
    rel(("hay una runa que habla", 0), "runa_noche", "Una runa de Nightreign", "el juego hermano", dur=6.4),
    ban_p(("de una tribu que vio", -.1), ("Y lo que vieron fue", -.1), "Una tribu", "Vio lo que no debía ver", "tribu"),
    ban_p(("Y lo que vieron fue", -.1), ("Por esa intrusión, fueron", -.1), "Palabra por palabra",
          "El pecado del Árbol Áureo", "pecado"),
    ban_p(("Por esa intrusión, fueron", -.1), ("El pecado del Árbol Áureo No", -.2), "Por esa intrusión",
          "Fueron castigados", "castigados"),
    pant("arbol_aureo", ("El pecado del Árbol Áureo No", -.2), ("Así que hay un pecado", 0), zoom=(1.0, 1.08)),
    ban_p(("El pecado del Árbol Áureo No", .2), ("Pero el Árbol Áureo es su", -.1), "Ojo", "No nombra a Márika", "no nombra"),
    ban_p(("Pero el Árbol Áureo es su", -.1), ("Así que hay un pecado", -.2), "El Árbol Áureo es su Orden",
          "Y el que lo vio, lo pagó", "lo pago"),
    msg(["Un pecado que no se podía ver."], ("Así que hay un pecado", -.2), ("Y una diosa que fue", 0),
        [("Así que hay un pecado", 0)], "pecado no ver"),
    cam(("Y una diosa que fue", 0), "marika_cara", "A confesar en secreto", dur=3.8, x=.16, y=.40, foco=(.5, .3, 1.4)),
    ban_p(("Y una diosa que fue", -.1), ("y que escondió el camino", -.1), "Una diosa fue a confesar",
          "En secreto, a su aldea", "salio"),
    ban_p(("y que escondió el camino", -.1), ("Lo que sea que confesó", -.2), "Y escondió el camino",
          "Detrás de un gesto", "gesto"),
    mg(E.trenza(hebras=("¿Su plegaria?", "¿Su deseo?", "¿Su confesión?"), remate="Se lo llevó la Matriarca",
                icono=_G("trenza_dorada")),
       ("Lo que sea que confesó", -.2), ("Y ahora vamos con alguien", .6),
       [("Lo que sea que confesó", 0), ("Lo que sea que confesó", .4), ("Lo que sea que confesó", .8),
        "se lo llevó la Matriarca"], "trenza 2"),
    ban_p(("Y ahora vamos con alguien", -.1), ("Número uno. El herrero", -.3), "Ahora, alguien que no pudo esconderse",
          "Encadenado a la vista de todos", "a la vista"),

    # ================================================================ N.º 1 · EL HERRERO QUE REZA
    puesto(("Número uno. El herrero", 0), "Número 1", "El herrero que reza", dur=3.8),
    cam(("Número uno. El herrero", .3), "hewg", "El herrero", dur=3.4, x=.84, y=.40, foco=(.5, .35, 1.2)),
    ban_p(("Antes de empezar, una", -.1), ("Calu nos escribió que", -.1), "Antes de empezar", "Una corrección",
          "correccion"),
    com(("Calu nos escribió que", 0), C_CALU, dur=10.4, x=.24, tam=660),   # angosta: el mapa de Farum entra a la derecha
    cam(("que Márika maldijo a Maliketh", 0), "maliketh_cara", "Maliketh", dur=3.4, x=.84, y=.40, foco=(.5, .35, 1.2)),
    mapa("mundo", [pto(M_FARUM, "Farum Azula", None, "poder")], ("atrapado en Farum Azula", -.4), ("Lo único escrito es", 0),
         [("atrapado en Farum Azula", .2)], titulo="Farum Azula", sub="Donde lo encuentras", ventana=True, x=.76, y=.42, ancho=760,
         entrada="foco"),
    ban_p(("Calu, eso no lo", -.1), ("Lo único escrito es", -.1), "Calu", "Ningún texto del juego lo dice", "calu"),
    ban_p(("Lo único escrito es", -.1), ("Pero si buscas a alguien", -.2), "Lo único escrito",
          "Que ella lo traicionó", "traiciono"),
    cam(("que ella lo traicionó", 0), "marika_cara", "Lo traicionó", dur=3.4, x=.16, y=.40, foco=(.5, .3, 1.4)),
    ban_p(("Pero si buscas a alguien", -.1), ("está aquí al lado En", -.1), "A quien Márika sí maldijo",
          "Con su nombre en la frase", "maldijo"),
    ban_p(("está aquí al lado En", -.1), ("Es el Maestro herrero", -.3), "Está aquí al lado", "En la Mesa Redonda",
          "al lado"),
    leg("hewg", "Herrero Hewg", ["El viejo del yunque", "Prisionero en la Mesa Redonda", "Sin poder morir"],
        ("Es el Maestro herrero", -.2), ("Y cuando le preguntas por", 0),
        ["Es el Maestro herrero", "el viejo del yunque del", "es un prisionero Esas", "sin poder morir forjando"],
        sello=("PRISIONERO", 2), ancho=480),
    top(("Él mismo te lo dice", -.1), ("Atrapado en la Mesa", -.1), "Hewg, de sí mismo", "Un prisionero, con sus cadenas",
        "prisionero"),
    top(("Atrapado en la Mesa", -.1), ("Y cuando le preguntas por", -.1), "Hewg", "Armas para necios como tú", "necios"),
    top(("Y cuando le preguntas por", -.1), ("A olvidar el terror", -.1), "Hewg, por qué sigue",
        "Forjar le ayuda a olvidar", "olvidar"),
    ban_p(("A olvidar el terror", -.1), ("Ella No dice el", -.1), "A olvidar", "El terror que le da ella", "terror"),
    cam(("A olvidar el terror", 0), "hewg", "El terror", dur=3.4, x=.84, y=.38, foco=(.5, .35, 1.2)),
    ban_p(("Ella No dice el", -.1), ("a su espalda sin que", -.2), "Ella", "No dice el nombre", "ella"),
    ban_p(("a su espalda sin que", -.1), (P_PLEG, -.05), "A su espalda, sin que te vea", "Lo oyes rezar", "rezar"),
    # ---- PISTA 5: s_plegaria (17,5 s)
    # capturas con el subtítulo de lo que se oye (01 «have mercy… forgiveness», 02 «A god is not easily felled»)
    pant("01_hewg_forja", (P_PLEG, -.05), (P_PLEG, 6.0), zoom=(1.0, 1.04)),
    pant("02_hewg_oracion", (P_PLEG, 6.0), (P_PLEG, 11.5), zoom=(1.0, 1.04)),
    pant("01_hewg_forja", (P_PLEG, 11.5), (P_PLEG, 17.6), zoom=(1.25, 1.30), pan=(0, -1, 0, -1)),
    top((P_PLEG, .1), (P_PLEG, 6.0), "La plegaria de Hewg · en inglés", "Su divinidad: piedad y perdón", "pista pleg 1"),
    top((P_PLEG, 6.0), (P_PLEG, 11.5), "La plegaria de Hewg · en inglés", "Un dios no cae fácilmente", "pista pleg 2"),
    top((P_PLEG, 11.5), (P_PLEG, 17.6), "La plegaria de Hewg · en inglés", "Tendrá su deseo · perdón, reina Márika",
        "pista pleg 3"),

    # ---- p1b · la plegaria y la frase final
    msg(["Su divinidad, piedad y perdón.", "Un dios no cae fácilmente.", "Un día tendréis vuestro deseo."],
        ("su divinidad, tened piedad", -.3), ("Así que, por favor, perdonadme", -.1),
        ["su divinidad, tened piedad", "Un dios no cae", "Pero un día, sin falta"], "plegaria"),
    cam(("El camino aún es largo", 0), "hewg", "Hewg reza", dur=4.4, x=.84, y=.36, foco=(.5, .35, 1.2)),
    ban_p(("Así que, por favor, perdonadme", -.1), ("Le pide perdón a Márika", -.2), "Hewg, de rodillas",
          "Perdón, reina Márika", "perdon"),
    msg(["Le pide perdón a Márika.", "Por no haber matado a un dios."], ("Le pide perdón a Márika", -.2),
        ("Y si le pillas rezando", 0), [("Le pide perdón a Márika", 0), ("Por no haber matado todavía", 0)],
        "pide perdon"),
    top(("Y si le pillas rezando", -.1), ("sus plegarias son suyas", -.1), "Si le pillas rezando",
        "Esas palabras no eran para ti", "pillas"),
    top(("sus plegarias son suyas", -.1), ("Nadie tenía que saberlo", 0), "Hewg, enfadado", "Sus plegarias son suyas",
        "suyas"),
    ban_p(("Nadie tenía que saberlo", -.1), ("Pero la frase que lo", -.2), "Nadie", "Tenía que saberlo", "saberlo"),
    ban_p(("Pero la frase que lo", -.1), ("Cuando le llevas un", -.2), "La frase que lo explica todo", "Llega al final",
          "frase"),
    ban_p(("Cuando le llevas un", -.1), (P_ELLA, -.05), "Un arma al máximo", "Hewg por fin la da por buena", "buena"),
    # ---- PISTA 6: s_ella_lo_desea (13,9 s)
    top((P_ELLA, .1), (P_ELLA, 5.0), "Hewg · en inglés", "Gracias a ti, su deseo se cumple", "pista ella 1"),
    top((P_ELLA, 5.0), (P_ELLA, 14.0), "Hewg · en inglés", "Mátalos: semidioses, su dios… Márika lo desea",
        "pista ella 2"),

    # ---- p1c · la cadena y Roderika
    msg(["Mátalos.", "A los semidioses. Y a su dios."], ("ahora empúñala, y mátalos", -.2),
        ("La propia reina Márika lo", -.1), [("ahora empúñala, y mátalos", 0), ("A los semidioses Y", 0)], "matalos"),
    aba([("godrick", "Godrick"), ("radahn", "Radahn"), ("morgott", "Morgott"), ("malenia", "Malenia")],
        ("A los semidioses Y", -.2), ("La propia reina Márika lo", .4),
        ["A los semidioses Y", ("A los semidioses Y", .3), ("A los semidioses Y", .6), ("A los semidioses Y", .9)],
        "semidioses", y=.36, tam=250),
    ban_p(("La propia reina Márika lo", -.1), ("Márika encadenó a un herrero", -.2), "Hewg",
          "La propia reina Márika lo desea", "lo desea"),
    mg(E.cadena(["Encadenado al yunque", "Sin poder morir", "Armas sin descanso"], preso="Hewg", amo="Márika",
                remate="Para matar a sus hijos. Y a ella", titulo="La cadena del herrero"),
       ("Márika encadenó a un herrero", -.3), ("Roderika, la chica que", -.2),
       ["Márika encadenó a un herrero", "que no puede morir para", "sin descanso las armas", "Y a ella misma"],
       "cadena herrero"),
    grande(("Roderika, la chica que", 0), "roderika", "Roderika", lado="der", dur=4.8, tam=480),
    top(("Dice que a Hewg le", -.1), ("Y que ella no puede", -.1), "Roderika, de Hewg",
        "Un encargo: un arma que mate a un dios", "encargo"),
    pant("03_roderika", ("Y que ella no puede", -.2), ("Y al final, cuando todo", -.1), zoom=(1.0, 1.06)),
    top(("Y que ella no puede", -.1), ("Y al final, cuando todo", -.1), "Roderika",
        "Una maldición de la reina Márika", "maldicion"),
    ban_p(("Y al final, cuando todo", -.1), (P_ROD, -.05), "Cuando todo se rompe", "Roderika te pide una sola cosa",
          "una cosa"),
    # ---- PISTA 7: s_roderika (10,6 s)
    top((P_ROD, .1), (P_ROD, 10.6), "Roderika · en inglés", "Mata al dios: a Márika, que nos maldijo", "pista rod"),

    # ---- p1d · el maldito dios era ella
    msg(["Mata al dios.", "A Márika."], ("así que mátala, con las", -.2), ("Ahí está el dios del", -.1),
        [("Mata al dios A", 0), ("A Márika que nos", 0)], "mata dios"),
    cam(("así que mátala, con las", 0), "roderika", "Roderika", dur=4.0, x=.84, y=.36, foco=(.5, .3, 1.3)),
    mg(E.dos_nombres(a=("Un maldito dios", "el del principio", "el que Hewg tiene que matar"),
                     b=("Márika", "la reina", "la que se lo mandó"), remate="Siempre fue ella",
                     titulo="Dos nombres, una sola diosa"),
       ("Ahí está el dios del", -.2), ("César nos cuenta que", -.1),
       ["Ahí está el dios del", "tiene que matar es Márika", "Y fue Márika la que"], "dos nombres"),
    com(("César nos cuenta que", 0), C_CESAR, dur=10.2),
    cam(("César, Hewg lleva encerrado", .3), "hewg", "Encerrado", dur=4.0, x=.84, y=.40, foco=(.5, .35, 1.2)),
    ban_p(("César, Hewg lleva encerrado", -.1), ("Cuando Hewg muere, al", -.2), "César",
          "Hewg, encerrado y sin videos", "cesar"),
    ban_p(("Cuando Hewg muere, al", -.1), ("Dice que uses su obra", -.2), "Al final del juego",
          "Las últimas palabras de Hewg", "ultimas"),
    top(("Dice que uses su obra", -.1), ("Y que cumplas su promesa", -.1), "Hewg, al morir",
        "Su obra maestra, para matar a un dios", "obra maestra"),
    ban_p(("Y que cumplas su promesa", -.1), ("Hasta el último aliento", -.2), "Que cumplas su promesa",
          "Su promesa a la reina Márika", "promesa"),
    cam(("Hasta el último aliento", 0), "hewg", "Hasta el último aliento", dur=3.8, x=.16, y=.40, foco=(.5, .35, 1.2)),
    ban_p(("El prisionero murió cumpliendo", -.1), ("Y la voluntad de la", -.2), "El prisionero murió",
          "Cumpliendo la voluntad de la diosa", "voluntad"),
    msg(["La voluntad de la diosa", "era morir."], ("Y la voluntad de la", -.2), ("Esa es la lista", -.4),
        [("Y la voluntad de la", 0), ("la diosa era morir", 0)], "era morir"),

    # ================================================================ CIERRE
    mg(E.cruces(ENTRADAS, total=5, titulo="Esa es la lista", rojo_ultima=True, prefijo=""),
       ("Esa es la lista", -.2), ("En Leyndell, ya convertida", -.4),
       ["Una luz que calmaba", "Una orden de exterminio dicha#2", "Una puerta de cadáveres en", "Una confesión que nadie",
        "Y un herrero encadenado"], "cruces lista", y=.46),
    mapa("mundo", [pto(M_LEYNDELL, "Leyndell", _P("dormitorio_reina"), "meta")], ("En Leyndell, ya convertida", -.3),
         ("Casi nadie se para", .3), [("En Leyndell, ya convertida", .3)], titulo="Leyndell", sub="Capital de la ceniza",
         ventana=True, x=.70, y=.42, entrada="pliegue"),
    ban_p(("en el dormitorio de la", -.1), ("Casi nadie se para", -.2), "En el dormitorio de la reina",
          "Otro eco de Márika", "dormitorio"),
    cam(("hay otro eco de", 0), "marika_reina", "Otro eco", dur=3.6, x=.16, y=.40, foco=(.5, .3, 1.6)),
    ban_p(("Casi nadie se para", -.1), ("Habla con Radagon, su", -.2), "Casi nadie lo lee",
          "Llegas con prisa, antes del final", "prisa"),
    grande(("Habla con Radagon, su", 0), "radagon_cara", "Radagon, su otra mitad", lado="der", dur=2.6, tam=520),
    mg(E.ecos(["Perro leal de la Orden Dorada.", "Aún no te has convertido en mí.", "Aún no eres un dios.",
               "Rompámonos los dos, mi otro yo."], firma="un eco en el dormitorio", revela="Márika, a Radagon",
              titulo="El eco del dormitorio"),
       ("Le llama perro leal", -.3), ("Rompámonos los dos La", -.2),
       ["Le llama perro leal", "Le dice que todavía no", "Que todavía no es un", "rompámonos los dos mi",
        ("rompámonos los dos mi", 1.4)], "ecos dormitorio"),
    msg(["Rompámonos los dos."], ("Rompámonos los dos La", -.2), ("La diosa que encadenó a", .8),
        [("Rompámonos los dos La", 0)], "rompamonos"),
    cam(("La diosa que encadenó a", 0), "marika_cara", "Se quería romper", dur=4.4, x=.16, y=.40, foco=(.5, .3, 1.4)),
    ban_p(("también se quería romper", -.1), ("Puede que eso fuera", -.1), "La diosa que encadenó al herrero",
          "También se quería romper", "romper"),
    ban_p(("Puede que eso fuera", -.1), ("Y dos comentarios para despedir", -.2), "Puede que eso",
          "Fuera lo que confesó", "confeso"),

    # ---- cierreb · comentarios, próximos, colección, Tamriel
    ban_p(("Y dos comentarios para despedir", -.1), ("nos escribió Aldahir ya", -.4), "Para despedir",
          "Dos comentarios", "despedir"),
    com(("nos escribió Aldahir ya", -.4), C_ALDA, dur=6.6),
    com(("Y Leere dice que", 0), C_LEERE, dur=5.8, x=.72),
    ban_p(("Gracias a los dos", -.1), ("Ahora mismo, los que", -.2), "Cada comentario se lee", "Uno por uno", "se lee"),
    aba([("zampaheces", "Zampaheces"), ("midra", "Midra")], ("Ahora mismo, los que", -.2),
        ("Dinos cuál va primero|fin", .8), ["son el Zampaheces y", "y Midra, el Señor"], "proximos", tam=320),
    carr([("radagon_cara", "Radagon"), ("miquella", "Miquella"), ("malenia", "Malenia"), ("ranni", "Ranni"),
          ("melina", "Melina"), ("radahn", "Radahn"), ("morgott", "Morgott"), ("mohg_cara", "Mohg"),
          ("godrick", "Godrick"), ("godfrey", "Godfrey"), ("rykard", "Rykard"), ("messmer", "Messmer"),
          ("maliketh_cara", "Maliketh")],
         ("En el canal tienes las", -.2), ("Suscríbete, que vamos por", 0),
         ["de Radagon, Miquella, Malenia", "Miquella, Malenia, Ranni", "Malenia, Ranni, Melina", "Ranni, Melina, Radahn",
          "Melina, Radahn, Morgott", "Radahn, Morgott, Mohg", "Morgott, Mohg, Godrick", "Mohg, Godrick, Godfrey",
          "Godrick, Godfrey, Rykard", "Godfrey, Rykard, Messmer", "Rykard, Messmer, Maliketh",
          "Messmer, Maliketh, y las", "Maliketh, y las tuyas"], titulo="La colección"),
    puesto(("Suscríbete, que vamos por", 0), "Suscríbete", "Rumbo a los 2 000", dur=3.6),
    cam(("Y si te gustan estas", 0), "marika_cara", "Manos sucias", dur=3.0, x=.16, y=.40, foco=(.5, .3, 1.4)),
    ban_p(("Crónicas de Tamriel, nuestro canal", -.3), ("Y la próxima vez que", -.2), "Nuestro canal hermano",
          "Crónicas de Tamriel · Skyrim", "tamriel"),
    grande(("Y la próxima vez que", 0), "hewg", "Maestro herrero Hewg", lado="izq", dur=4.6, tam=520, marco="museo"),
    ban_p(("fíjate en lo que dice", -.1), ("No la está forjando para ti|fin", 1.4), "Fíjate en lo que dice",
          "No la está forjando para ti", "para ti"),
]

FX = [d for d in FX if d]
if FALTAN:
    print("efectos.py: pantallas que aún no existen (cubiertas con su alternativa):", " ".join(sorted(set(FALTAN))))
