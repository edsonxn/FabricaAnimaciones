# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «NAVI: 10 secretos que Zelda NUNCA te contó» (SECUENCIA YT, Crónicas del gaming, 18-dic-2026).
Kit translúcido de Ocarina (receta `videos/oot_borro/efectos.py`): `puesto` (mg_majora), `ficha` = diálogo de N64, pegatinas reales
variadas (pv/sil/rel/cam/leg/aba, tema n64), mapa real de Hyrule (mapas/hyrule_3ds.png).
NUEVO en este guion (§R48, nucleo/mg_oot.py, probadas en previews/mg_*.jpg con _prueba_mg.py):
- `kokiri_lejos` = hadas sobre el bosque a oscuras; al acercarse aparece cada Kokiri; Link, el único SIN HADA (n.º 10).
- `navi_nombre` = «SISTEMA DE NAVEGACIÓN DE HADAS» tecleado → N-A-V-I saltan y forman NAVI; niña hada → bola de luz (n.º 10).
- `fijar_colores` = la tabla del código: Navi se tiñe en cada objetivo (RGB); el jefe y el Keese, «MISMO AMARILLO» (n.º 9).
- `audicion` = audición a ciegas: casillas «ACTOR ?», la elegida se voltea «N64 · 1998», ondas 1998/2026 que se enciman (gancho y n.º 1).
- `sello` REAL / FALSO / A MEDIAS. `texto_beta` reusado SIN japonés como «texto que nunca viste» (variante: etiqueta EN EL CARTUCHO).
Comentario: @GastonBerjano (14-dic, Spyro 2) dentro del n.º 5 con remate. Sin críticas reales → ninguna.
Hoja del cuadro final: FAB_FX_FINAL=1 + la etapa de efectos en modo hoja (dentro de turno.py) → previews/fx_NN.jpg (MÍRALA)
"""
import os

import mg_majora as M
import mg_oot as O
import peg_estilos as PE

_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
_MAP = os.path.join(_AQUI, "mapas")
_FX, _FY = .74, .40     # fichas: a la derecha (el cartel del puesto va arriba)
TEMA = "n64"

CAMARA = {}
FUNDIDO = {}


def _img(slug):
    for e in (".png", ".jpg"):
        r = os.path.join(_PEG, slug + e)
        if os.path.exists(r):
            return r
    raise FileNotFoundError(slug)


_P = _img


def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    """Pegatina con la siguiente combinación del rotador (marco + entrada + estancia + salida, nunca dos iguales seguidas)."""
    import peg_anim as PA
    return dict(tipo="mg", fn=PA.variado(_img(slug), titulo, tam, tema=TEMA, **anim), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre="pegatina " + slug, ver=1.0)


def grande(en, slug, titulo, lado="izq", dur=4.6, tam=620):
    return pv(en, slug, titulo, dur=dur, x=.25 if lado == "izq" else .75, y=.52, tam=tam)


def filav(en, items, y=.66, tam=300, dur=4.6, xs=(.12, .28, .44, .60, .76)):
    return [pv(a or en, s, t, dur=dur, x=xs[i], y=y, tam=tam) for i, (s, t, a) in enumerate(items)]


def sil(en, slug, nombre=None, sub=None, dur=5.0, lado="izq", alto=860, encuadre=(0, .62)):
    fn = PE.silueta(_img(slug), nombre, sub, alto=alto, encuadre=encuadre, lado=lado, tema=TEMA)
    x, y = PE.pos_silueta(fn, lado)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.35, nombre="pegatina " + slug, ver=1.4)


def rel(en, slug, nombre=None, sub=None, dur=4.5, x=.76, y=.52, tam=480):
    return dict(tipo="mg", fn=PE.reliquia(_img(slug), nombre, sub, tam, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.8, x=.16, y=.66, tam=300, foco=(.5, .25, 1.6)):
    return dict(tipo="mg", fn=PE.camafeo(_img(slug), nombre, tam, foco, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina " + slug, ver=1.0)


def leg(slug, titulo, lineas, de, a, marcas=(), sello=None, x=.21, y=.52, ancho=500, giro=3.5):
    return dict(tipo="mg", fn=PE.legajo(_img(slug), titulo, lineas, sello=sello, ancho=ancho, giro=giro, tema=TEMA), de=de, a=a,
                marcas=list(marcas), x=x, y=y, sale=.35, nombre="pegatina " + slug, ver=1.2)


def aba(fotos, de, a, marcas, nombre, x=.31, y=.66, tam=290):
    return dict(tipo="mg", fn=PE.abanico([(_img(s), e) for s, e in fotos], tam, tema=TEMA), de=de, a=a, marcas=list(marcas),
                x=x, y=y, sale=.35, nombre="pegatina " + nombre, ver=2.0)


def ficha(en, titulo, texto, tipo=None, dur=6.0, a=None, x=_FX, y=_FY):
    d = dict(tipo="mg", fn=M.ficha(titulo, texto, tipo=tipo), en=en, x=x, y=y, sale=.35, nombre="ficha " + titulo, ver=1.6)
    if a:
        d.pop("en")
        d.update(de=en, a=a)
    else:
        d["dur"] = dur
    return d


def puesto(en, num, titulo, dur=3.8):
    return dict(tipo="mg", fn=M.puesto(num, titulo, arriba=f"Secreto n.º {num}"), en=en, dur=dur, x=.5, y=.17, sale=.45,
                nombre=f"puesto {num}", ver=1.4)


def _hasta(a, lista):
    """12-dic: las pegatinas salen en un ancla (no por duración) para no pisar la animación que sigue."""
    out = []
    for d in lista:
        d = dict(d); d["de"] = d.pop("en"); d.pop("dur", None); d["a"] = a; out.append(d)
    return out


def mg(fn, de, a, marcas, nombre, y=.50, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=5.0)


def beta(jp, es, de, a, nombre, quien=None, marcas=(), y=.56, x=.5, etiqueta="TEXTO DE 1997"):
    """El texto ORIGINAL de la beta (japonés de TCRF) tecleado + su traducción."""
    return mg(O.texto_beta(jp, es, quien=quien, etiqueta=etiqueta), de, a, marcas, "texto beta " + nombre, y=y, x=x)


def mapa(puntos, de, a, marcas, titulo=None, sub=None, ventana=True, x=.74, y=.42, **kw):
    import mg_mapa as MP
    fn = MP.mapa(os.path.join(_MAP, "hyrule_3ds.png"), puntos, "zelda", titulo=titulo, sub=sub,
                 modo="ventana" if ventana else "pantalla", **kw)
    if ventana:
        return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.35, nombre="mapa hyrule", ver=3.0)
    return dict(tipo="pantalla", fn=fn, de=de, a=a, marcas=list(marcas), entra=.5, sale=.5, nombre="mapa hyrule", ver=4.0)


# Hyrule (mapas/hyrule_3ds.png = «OOT3D Map of Hyrule», Zelda Wiki; coordenadas leídas en mapas/hyrule_rejilla.jpg)
CIUDADELA, KAKARIKO, KOKIRI, LONLON = (.51, .21), (.66, .24), (.80, .56), (.46, .45)
PUENTE_GERUDO, FORTALEZA, DESIERTO, PRADERA = (.22, .25), (.15, .20), (.06, .24), (.41, .39)


def sello(en, veredicto, sub=None, dur=3.4, x=.78, y=.30):
    """El veredicto: BORRADO / SOBREVIVIÓ / VOLVIÓ EN EL REMAKE de tinta que cae con golpe + destello."""
    return [dict(tipo="mg", fn=O.sello(veredicto, sub), en=en, dur=dur, x=x, y=y, sale=.35, nombre="sello " + veredicto,
                 ver=1.2),
            dict(tipo="destello", en=en, dur=.3, fuerza=.35)]




def com(en, slug, dur=6.0, x=.30, y=.34, tam=760):
    """Tarjeta del comentario REAL (pegatinas/com_<id>.png, de `yt comentario`); el id sale del guion junto al nombre (§R74)."""
    return dict(tipo="mg", fn=M.pegatina(_img("com_" + slug), None, tam, giro=-3.0), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina com_" + slug, ver=1.0)


def caja(texto, de, a, nombre, quien="Navi", etiqueta="EN EL CARTUCHO", marcas=(), y=.70, x=.5):
    """La caja de diálogo de N64 SIN japonés: la frase que Navi (o quien sea) dice, tecleada con *resaltado*."""
    return mg(O.texto_beta([], texto, quien=quien, etiqueta=etiqueta), de, a, marcas, "caja " + nombre, y=y, x=x)


CASTILLO_GANON = CIUDADELA
TEMPLO_TIEMPO = (.52, .23)
NINOS = [(_img("kokiri_0"), "Kokiri"), (_img("saria"), "Saria"), (_img("mido"), "Mido"), (_img("kokiri_3"), "Kokiri"),
         (_img("link_nino"), "Link")]
# La tabla del código en el ORDEN en que la voz la nombra: enemigo, gente, todo lo demás… y el jefe al final (mismo amarillo).
COLORES = [(_img("keese"), "Keese", "enemigo", (255, 255, 0)), (_img("saria"), "Saria", "personaje", (150, 150, 255)),
           (_img("cofre_oot"), "Cofre", "todo lo demás", (0, 255, 0)),
           (_img("rey_dodongo"), "Rey Dodongo", "jefe", (255, 255, 0))]
_C1 = "UgxiwwBldBXr6gzJjxZ4AaABAg"     # @GastonBerjano, 14-dic, Spyro 2

FX = [
    # ================================================================ GANCHO: NAVI + LA AUDICIÓN A CIEGAS (MG desde el segundo 0)
    rel(("Esta hada te gritó", 0), "navi", "Navi", "Ocarina of Time (1998)", dur=4.6, x=.76, y=.50),
    cam(("Y su propio creador", -.1), "miyamoto", "Shigeru Miyamoto", dur=3.6, x=.18, y=.62),
    mg(O.audicion(n=4, elegido=2, titulo="Remake: audición a ciegas"), ("Veintiocho años después", -.2),
       ("volvió a elegir a alguien de 1998|fin", .5), ["sin ver los nombres", "Y sin saberlo", "volvió a elegir"],
       "audicion gancho", y=.48),
    pv(("ni siquiera es lo más raro", 0), "switch2", "El remake (Switch 2)", tam=280, x=.86, y=.26, dur=3.0),
    *filav(("Empecemos por el bosque", 0), [("link_nino", "Link", None), ("kokiri_1", "Kokiri", ("Empecemos por el bosque", .4)),
                                              ("saria", "Saria", ("Empecemos por el bosque", .8))], y=.68, tam=280, dur=3.4,
           xs=(.16, .32, .48)),

    # ================================================================ N.º 10: LAS HADAS DE LOS KOKIRI
    puesto(("Número 10", 0), 10, "Las hadas eran un truco"),
    mg(O.kokiri_lejos(NINOS, titulo="El truco del Bosque Kokiri"), ("La Nintendo 64 no podía", -.1),
       ("Así nació el Link sin hada|fin", .5), ["El niño aparece cuando te acercas", "el protagonista es el único que no"],
       "kokiri lejos", y=.52),
    pv(("La Nintendo 64 no podía", .3), "n64", "Nintendo 64", tam=240, x=.88, y=.20, dur=3.0),
    mg(O.navi_nombre(), ("Hasta su nombre salió de la oficina", -.1), ("una bola de luz con alas|fin", .6),
       ["Un compañero lo resumió", "Él quería una niña hada"], "navi nombre", y=.50),
    sil(("Y Link ni siquiera es Kokiri", 0), "retono", "Retoño del Árbol Deku", "Ocarina of Time", dur=5.0, lado="der", alto=760),
    ficha(("una hylian herida en una guerra", 0), "Link es hylian", "Su madre, herida en una *guerra*, lo dejó de bebé en el *bosque*.",
          tipo="Lo dice el Retoño", a=("lo dejó de bebé en el bosque|fin", .6), x=.30, y=.34),
    pv(("El niño sin hada no era", 0), "arbol_deku", "Árbol Deku", tam=330, x=.20, y=.60, dur=3.4),
    *sello(("Era un hylian adoptado", .3), "REAL", "Entrevista de 1998 + el juego"),

    # ================================================================ N.º 9: LOS COLORES DE NAVI
    puesto(("En el 9, el color de Navi", 0), 9, "El color de Navi"),
    mg(O.fijar_colores(COLORES), ("Y dentro del código del juego", -.1), ("son el mismo trámite|fin", .3),
       ["Amarillo para los enemigos", "Azul para la gente", "Y verde para todo", "Y los jefes no tienen", "exactamente del mismo amarillo"],
       "fijar colores", y=.50),
    *sello(("son el mismo trámite|fin", .45), "REAL", "La tabla del código", dur=3.0),

    # ================================================================ N.º 8: NAVI TRACKERS
    puesto(("El juego de Navi en el que Navi no sale", 0), 8, "El juego sin Navi"),
    rel(("Four Swords Adventures", -.2), "fsa", "Four Swords Adventures", "GameCube · 2004", dur=4.4, x=.24, y=.52),
    ficha(("un modo extra llamado Navi Trackers", 0), "Navi Trackers", "Solo en *Japón* y *Corea*. Varios *Game Boy Advance* conectados: una búsqueda del tesoro.",
          tipo="Modo extra", a=("era una búsqueda del tesoro|fin", .4)),
    sil(("Y la que narra todo", 0), "tetra", "Tetra", "Wind Waker", dur=4.6, lado="izq", alto=780),
    ficha(("Al principio el modo hasta se llamaba", 0), "Tetra's Trackers", "Su *primer* nombre: el modo era de *Tetra*.",
          tipo="Nombre original", a=("Tetra's Trackers|fin", .8)),
    cam(("Lo de Navi viene de navegador", 0), "navi", "Navi = navegador", dur=3.6, x=.80, y=.62),
    *sello(("Pero el hada no aparece por ningún lado", .6), "REAL", "Four Swords Adventures (JP/KR)"),

    # ================================================================ N.º 7: ¿TAYA ES NAVI?
    puesto(("la teoría de que Taya es Navi", 0), 7, "¿Taya es Navi?"),
    aba([("taya_mm", "Taya (Majora's Mask)"), ("navi", "Navi (Ocarina)")], ("En Majora's Mask tu hada es Taya", 0), ("o Navi sin memoria|fin", .4), [], "taya navi"),
    *filav(("Pero Taya tiene un hermano", 0), [("tael", "Tael, su hermano", None),
                                                ("skull_kid", "Skull Kid", ("ya andaba con el Skull Kid", 0))],
           y=.64, tam=320, dur=4.6, xs=(.70, .86)),
    rel(("Los niños de la banda de los Bombers", -.1), "bombers_mm", "Los Bombers", "Ciudad Reloj", dur=4.2, x=.20, y=.34),
    caja("¿Qué hace *Taya* contigo?", ("te preguntan qué hace Taya contigo", -.3), ("scene-022:fin", -.1), "bombers",
         quien="Bombers", etiqueta="CIUDAD RELOJ", y=.25, x=.50),   # el diálogo del clip va abajo en 022 y arriba en 023
    *sello(("Navi no. Falso", 0), "FALSO", "Taya tiene su propia historia"),

    # ================================================================ N.º 6: GANONDORF
    puesto(("La pelea donde Navi te deja solo", 0), 6, "Navi te deja solo"),
    mapa([(*CASTILLO_GANON, "Castillo de Ganon", "poder")], ("En lo alto del Castillo de Ganon", -.2),
         ("Navi te avisa que no puede acercarse", -.2), ["contra Ganondorf"], titulo="Castillo de Ganon", sub="La pelea final"),
    caja(["¡Link! No puedo *acercarme*…", "las ondas de *oscuridad* no me dejan."], ("Navi te avisa que no puede acercarse", -.1),
         ("no la dejan|fin", .8), "ganondorf", etiqueta="EN EL JUEGO", y=.24, x=.50),
    ficha(("En Ocarina, fijar a un enemigo", 0), "Fijar = hada", "El *fijado* de Ocarina sale de *Navi*. Sin ella, no hay a quién apuntar.",
          tipo="Así funciona", a=("no hay a quién fijar|fin", .5), x=.28, y=.36),
    sil(("Y eso cambia la pelea", 0), "ganondorf", "Ganondorf", "Castillo de Ganon", dur=3.6, lado="der", alto=820),
    rel(("contra Ganon, la bestia", -.2), "ganon", "Ganon", "La bestia", dur=4.2, x=.24, y=.50),
    *sello(("Esta vez peleamos juntos", .9), "REAL", "Diálogo del juego"),

    # ================================================================ N.º 5: MIYAMOTO QUERÍA BORRARLA (+ GASTÓN)
    puesto(("el hombre que quería borrarla", 0), 5, "Miyamoto quería borrarla"),
    leg("miyamoto", "Miyamoto, 1999", ["«El punto más débil:", "los consejos de Navi»"], ("En una entrevista de 1999", -.1),
        ("el punto más débil de todo el juego|fin", .5), marcas=["el punto más débil de todo"], sello=("1999", 0)),
    ficha(("Y que la dejaron tonta a propósito", 0), "Tonta a propósito", "La quería *quitar entera*. Sin ella, el juego era todavía *menos amable*.",
          tipo="Miyamoto", a=("todavía menos amable|fin", .4)),
    pv(("cada «¡Hey! ¡Escucha!» que te desesperó", 0), "navi", "«¡Hey! ¡Escucha!»", tam=340, x=.22, y=.56, dur=4.6),
    cam(("Eiji Aonuma la defendió", -.2), "aonuma", "Eiji Aonuma", dur=4.6, x=.80, y=.60),
    com(("Gastón Berjano nos dejó esto", 0), _C1, dur=9.0, x=.36, y=.40),
    *sello(("Lo de Miyamoto, real", 0), "REAL", "Entrevista de 1999"),

    # ================================================================ N.º 4: FRASES QUE NUNCA OÍSTE
    puesto(("Lo que Navi te iba a decir", 0), 4, "Frases que nunca oíste"),
    caja(["Si vas a subir, *cuidado*. Se ve muy vieja.", "¿Quién sabe cuándo se *hundirá*?"], ("En el Templo de las Sombras", -.1),
         ("Y se hunde", .4), "barca", etiqueta="SIN USAR", marcas=["Si vas a subir"], y=.70),
    ficha(("En la Caverna de Hielo", 0), "Caverna de Hielo", "La pista de Navi quedó *tapada* por una escalera.",
          tipo="Sin usar", a=("Y en el Templo del Fuego", -.1), x=.28, y=.34),
    ficha(("Y en el Templo del Fuego", 0), "Templo del Fuego", "El punto que la activa quedó *demasiado alto*.",
          tipo="Sin usar", a=("demasiado alto|fin", .7)),
    caja("Link, ¿qué tanto estás *mirando*?", ("hay una frase que nadie sabe dónde iba", -.1), ("Navi hablaba de más", .3),
         "mirando", etiqueta="SIN USAR", y=.72),
    *sello(("se quedó callada justo donde servía", .6), "REAL", "Texto sin usar del cartucho"),

    # ================================================================ N.º 3: LA DESPEDIDA
    puesto(("la despedida que nadie explicó", 0), 3, "La despedida"),
    pv(("Zelda te regresa a tu infancia", -.2), "zelda_nina", "Zelda", tam=320, x=.18, y=.58, dur=3.4),
    mapa([(*TEMPLO_TIEMPO, "Templo del Tiempo", "poder")], ("Y en el Templo del Tiempo", -.2),
         ("Nintendo nunca explicó por qué|fin", .4), ["sale volando por la ventana"], titulo="Templo del Tiempo", sub="El final"),
    leg("epona", "Prólogo, 2000",
        ["«Un viaje secreto y personal,", "buscando a un amigo querido»"], ("Lo único que se sabe viene de", -.1),
        ("buscando a un amigo querido|fin", .6), x=.24),
    ficha(("Ese amigo era Navi", 0), "Meses buscándola", "La historia oficial: Link vagó *meses* hasta perderse rumbo a *Termina*.",
          tipo="Historia oficial", a=("lleva a Termina|fin", .5), y=.84),   # el prólogo escribe arriba y al centro
    ficha(("¿Y la encontró?", 0), "¿La encontró?", "Ningún juego lo dice. *Cabo suelto* desde hace 26 años.",
          tipo="Sin respuesta", a=("hace veintiséis años|fin", .6), x=.30, y=.36),
    *sello(("Que la encontró, nadie lo sabe", .4), "A MEDIAS", "La buscó: sí · La encontró: ¿?"),

    # ================================================================ N.º 2: CELOS DE ZELDA
    puesto(("Número 2. Navi estaba celosa", 0), 2, "Celosa de Zelda"),
    cam(("a Miyamoto le preguntaron", -.2), "miyamoto", "Miyamoto, 1997", dur=4.0, x=.80, y=.62),
    aba([("navi", "Navi"), ("zelda_nina", "Zelda")], ("Y contestó que Navi estaba celosa", 0), ("sentía algo por Link|fin", .4), [], "navi zelda",
        x=.28, y=.40),
    caja("Link… te *quiero*.", ("en el manga oficial de Ocarina", .2), ("Ahora vuelve a ver la escena", .2), "manga",
         etiqueta="MANGA OFICIAL", y=.24),
    sil(("Ahora vuelve a ver la escena", .3), "zelda_nina", "Zelda", "Jardín del castillo", dur=4.6, lado="der", alto=780),
    *sello(("El creador, sí", .3), "A MEDIAS", "Lo dijo Miyamoto, no el juego"),

    # ================================================================ N.º 1: LA VOZ QUE VOLVIÓ
    puesto(("La voz que volvió sin que nadie lo supiera", 0), 1, "La voz que volvió"),
    mg(O.audicion(n=5, elegido=3, titulo="Voces japonesas del remake"), ("hizo las audiciones de las voces japonesas", -.2),
       ("Aonuma contó que nadie lo vio venir|fin", .6), ["Escuchaban sin saber", "había hecho el mismo personaje", "Aonuma contó"],
       "audicion n1", y=.40),
    ficha(("el «¡Escucha!» de Navi", -.3), "«¡Escucha!»", "Lo que *absolutamente* no querían cambiar.",
          tipo="Equipo del remake", a=("no querían cambiar|fin", .6), x=.30, y=.34),
    ficha(("los fans compararon las voces", 0), "Kaori Mizuhashi", "La voz de Navi en *1998*. Los fans apuntan a ella; Nintendo *no lo confirma*.",
          tipo="Sin confirmar", a=("los gritos de Navi en 1998|fin", .6)),
    *sello(("Que sea Navi, Nintendo no lo ha confirmado", .3), "A MEDIAS", "Una voz de 1998 volvió"),
    rel(("después de veintiocho años", -.2), "navi", "Navi", "De 1998 a 2026", dur=4.4, x=.74, y=.50),

    # ================================================================ CIERRE
    ficha(("Ahora te toca a ti", 0), "Te toca", "¿Navi era *insoportable*… o la *extrañaste* en Majora's Mask?",
          tipo="Comentarios", a=("Te leo en los comentarios|fin", .5), x=.30, y=.34),
    *filav(("o la extrañaste en", 0), [("navi", "Navi", None), ("taya_mm", "Taya", ("o la extrañaste en", .5))],
           y=.64, tam=300, dur=3.6, xs=(.70, .86)),
    rel(("los 12 mitos del recreo", -.2), "video_mitos", "12 mitos del recreo", "Ya en el canal", dur=5.0, x=.74, y=.46),
]
FX = [d for d in FX if d]

SFX = {}
# §R17: la voz CITA el «¡Hey! ¡Escucha!» → grita Navi (audio del juego: KN1WlLVoHSQ, Whisper «Hey! Listen!»; recortes
# sfx/navi_hey.mp3 + navi_listen.mp3). Encimado con el narrador no se oía → guion.py abre 1,3 s de silencio ("pausas") tras
# intro_0, p5_3 y p1_4 y ahí suena limpio; en p1_3 («el ¡Escucha! de Navi») sí se oía encimado y se queda.
def _grito(ancla, vol=1.4):
    return [dict(sfx="navi_hey", en=(ancla, .35), vol=vol, voz=True),      # Whisper marca el fin de palabra algo antes
            dict(sfx="navi_listen", en=(ancla, .90), vol=vol, voz=True)]


PISTAS = [*_grito("quería borrarla del juego|fin"),
          *_grito("para desesperarte un poquito menos|fin"),
          dict(sfx="navi_listen", en=("¡Escucha!» de Navi", 0), vol=.8, voz=True),
          # «…en 1998» = «mil novecientos noventa y ocho»: Whisper cierra la palabra ~1 s antes de que la voz acabe → el grito se
          # ancla al inicio de la frase siguiente (1,6 s de silencio antes)
          dict(sfx="navi_hey", en=("Que una voz de 1998 volvió", -1.45), vol=1.4, voz=True),
          dict(sfx="navi_listen", en=("Que una voz de 1998 volvió", -.90), vol=1.4, voz=True)]
