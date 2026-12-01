# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «SKYRIM con IA en tiempo real» (SECUENCIA YT + gameplay propio, Crónicas de Tamriel, 1-dic-2026).
REGLA DE ORO (tes_secretos_40) + R48: 6 MG NUEVOS de este video en mg_tes, repartidos desde el gancho:
  relevos (carrera de relevos vs llamada) · nota (lo que el juego le manda a la IA) · cronometro (respuesta medida en la onda)
  latencias (bitácora de tiempos) · creditos (saldo que se vacía) · tira_tiempos (modo listo vs modo rápido, 1-dic).
Cada bloque de gameplay = PISTA g_<bloque> (voz=True) en el fin de la última frase de su escena + 0,15 s; el video del bloque
lo pone `_obs.py` alineado al mismo segundo. Tiempos del cronómetro = medidos en la onda (investigacion.md).
    python fab.py tes_ia_tiempo_real fx --seco      FAB_FX_FINAL=1 python fab.py tes_ia_tiempo_real fx hoja
"""
import os

import mg_tes as T
import peg_estilos as PE

CAMARA = {}
FUNDIDO = {}

_AQUI = os.path.dirname(os.path.abspath(__file__))
_FX, _FY = .76, .30
_PEG = os.path.join(_AQUI, "pegatinas")
_PAN = os.path.join(_AQUI, "pantallas")
_MAP = os.path.join(_AQUI, "mapas")
TEMA_PEG = TEMA_MAPA = "tes"
RIVERWOOD = (.547, .633)   # coordenadas UESP sobre mapas/skyrim.jpg (las mismas de tes_haces_mal)


def P(slug):
    return os.path.join(_PEG, slug + ".png")


def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    import peg_anim as PA
    if slug.endswith("_cara") or slug in ("gerdur", "camilla", "alvor"):   # R44: la CARA se ve (sin lupa, vitral ni rasgado)
        anim.setdefault("marco", "polaroid")
        anim.setdefault("estancia", "flota")
    if "estancia" not in anim:   # la lupa tapa el objeto (queso, 1-dic): rotar entre las que lo dejan ver
        anim["estancia"] = ("flota", "inclina", "kenburns", "brillo", "pulso")[sum(map(ord, slug + str(en))) % 5]
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, **anim)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def ficha(en, nombre, efecto, origen=None, dur=4.5, rojo=False, x=_FX, y=_FY):
    return dict(tipo="mg", fn=T.objeto(nombre, efecto, origen=origen, rojo=rojo), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="ficha " + nombre, ver=1.2)


def rel(en, slug, nombre=None, sub=None, dur=4.0, x=.24, y=.52, tam=460):
    return dict(tipo="mg", fn=PE.reliquia(P(slug), nombre, sub, tam), en=en, dur=dur, x=x, y=y, sale=.35, nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.0, x=.16, y=.70, tam=280, foco=(.5, .25, 1.6)):
    return dict(tipo="mg", fn=PE.camafeo(P(slug), nombre, tam, foco), en=en, dur=dur, x=x, y=y, sale=.3, nombre="pegatina " + slug, ver=1.0)


def aba(fotos, de, a, marcas, nombre, x=.30, y=.66, tam=300):
    return dict(tipo="mg", fn=PE.abanico([(P(s), e) for s, e in fotos], tam), de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.35,
                nombre="pegatina " + nombre, ver=2.0)


def mis(en, arriba, titulo, dur=3.0, y=.30):
    return dict(tipo="mg", fn=T.mision(arriba, titulo), en=en, dur=dur, y=y, sale=.4, nombre="MG misión " + titulo, ver=1.4)


def com(en, cid, dur=6.0, x=.30, y=.30, tam=760):
    return dict(tipo="mg", fn=T.pegatina(P("com_" + cid), "", tam, giro=-3.0), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina com_" + cid, ver=1.0)


def mg(fn, de, a, marcas, nombre, y=.52, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def pant(slug, de, a, zoom=(1.0, 1.08), pan=(0, 0, 0, 0), oscuro=0.0):
    import mg_wow as M
    return dict(tipo="pantalla", fn=M.pantalla(os.path.join(_PAN, slug + ".png"), zoom, pan, oscuro=oscuro), de=de, a=a,
                entra=.5, sale=.5, nombre="pantalla " + slug, ver=2.0)


def mapa(titulo, puntos, de, a, marcas, sub, x=.70, y=.45, ancho=880):
    import mg_mapa as MP
    fn = MP.mapa(os.path.join(_MAP, "skyrim.jpg"), puntos, TEMA_MAPA, titulo=titulo, sub=sub, modo="ventana", ancho=ancho)
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.35, nombre="mapa " + sub, ver=3.0)


def pt(xy, nombre, tipo, foto=None):
    return (xy[0], xy[1], nombre, tipo) + ((P(foto),) if foto else ())


# ---------------------------------------------------------------- comentarios (≤ 10 días, ninguno usado antes)
FERNANDO, PAPPA, JAN = "UgzdkwcSELokUDRT91V4AaABAg", "Ugztl8VWYAA17kYb-Gt4AaABAg", "UgzAC4iQ8KYuAts8JAJ4AaABAg"
ANDRES, XELIAN, BRIAN = "UgyegUXQKVC7fo4jxX94AaABAg", "UgzyECZPf23WJXcUO-94AaABAg", "UgzKaUEARe4v96RqTfV4AaABAg"

# ---------------------------------------------------------------- latencias medidas en la onda (investigacion.md)
TIENDA = [("Saludo al grupo", 4.0), ("¿Qué más vendes?", 3.65), ("Frodnar", 3.55), ("Dorthe observa", 3.5), ("¿Saldo?", 3.0),
          ("Queso", 2.7), ("Embry", 2.45), ("Dorthe, con H", 1.75), ("Prueba de velocidad", 1.35)]
RAPIDO = [1.0, 1.1, 1.25, 1.25, 1.3, 1.3, 1.35, 1.45, 1.45, 1.5, 1.6, 1.6, 1.6, 1.65, 1.65, 1.73, 1.75, 1.8, 2.0, 2.35]

# fin de la última frase de cada escena con gameplay → arranca su bloque (PISTA y clip de _obs.py)
POST = {"frio": "Ningún actor lo grabó", "tienda": "Y saludo. Escucha", "queso": "Ahora le pido algo de verdad",
        "frodnar": "los niños también tienen opiniones", "camilla": "Yo vi otra cosa", "velocidad": "Y el cronómetro corre",
        "corte": "le corto la frase a Dorthe", "saldo": "Primero hubo una falsa alarma", "final": "ya no fue falsa alarma",
        "lento": "cuánto tarda Gerdur en contestar", "alvor": "cada plática va completa. Sin cortes",
        "zanahoria": "el jefe dejó de usar nombres", "faendal": "no todos quieren platicar", "trabajo": "se hablan entre ellos",
        "millonario": "propuso ir a la posada", "pollo": "una pregunta seria"}


def en_post(bloque, desde=0.0):
    """Ancla a `desde` segundos del arranque del bloque de gameplay `bloque`."""
    return (POST[bloque] + "|fin", .15 + desde)


FX = [
    # ================= GANCHO: Dorthe le diagnostica a Embry una dependencia (bloque frio)
    dict(tipo="abre", en=0, dur=.8),
    pv(en_post("frio", 1.0), "dorthe_cara", "Dorthe", dur=5.0, x=.82, y=.58, tam=360, marco="carta"),
    pv(en_post("frio", 11.5), "embry_cara", "Embry", dur=5.0, x=.18, y=.58, tam=360, entrada="vuela"),

    # ================= INTRO
    cam("Una niña de Cauce Boscoso", "dorthe", "Dorthe", dur=3.2, x=.16, y=.68),
    mapa("Dónde pasa todo", [pt(RIVERWOOD, "Cauce Boscoso", "meta", "tienda_riverwood")], "Una niña de Cauce Boscoso",
         ("Y Embry se defendió solo|fin", .3), ["Una niña de Cauce Boscoso"], "Cauce Boscoso"),
    mis("Esto es una prueba técnica", "Prueba técnica del dueño del canal", "Todavía sin nombre", dur=4.4),
    ficha("Le hablas al micrófono", "Cómo se juega", "Le hablas al *micrófono* · te contestan *con su voz*", "Sin menú de diálogo", dur=5.4),
    mis("Hoy vas a ver cómo funciona", "Hoy", "Cómo funciona · cuánto tarda · cuánto cuesta", dur=5.6),
    pv("alguien se quedó sin dinero", "embry", "Embry", dur=4.0, x=.80, y=.60, tam=380, marco="polaroid"),

    # ================= HISTORIA (MG NUEVO: relevos)
    ficha("Cincuenta y cinco mil vistas", "Tutoriales de IA en Skyrim", "*55 580* y *48 608* vistas", "Este canal · hace dos años", dur=5.0),
    pant("mantella", "El truco de entonces se llamaba Mantella", ("Antes, en dos mil veintitrés", -.2), pan=(0, 0, 0, -.04)),
    ficha("ya existía Herika", "Herika", "Seguidora que hablaba con *ChatGPT*", "Nexus Mods · abril de 2023", dur=4.4),
    pant("skyrimnet", "como CHIM y SkyrimNet", ("Pero casi todos funcionan", -.2)),
    mg(T.relevos("Cómo contestan casi todos", [("Tu voz", "micrófono"), ("Texto", "un programa la escucha"),
                                               ("Respuesta", "una IA la escribe"), ("Voz", "otro programa la lee")]),
       "Pero casi todos funcionan", ("te quedas mirando a un nórdico callado|fin", .4),
       ["Primero, un programa escucha", "la convierte en texto", "Luego, una inteligencia artificial", "Y al final, otro programa"],
       "relevos"),
    com("Fernando nos escribió", FERNANDO, dur=8.4),
    dict(tipo="mg", fn=T.mision("Loquendo leía", "Esto contesta"), en="Esto contesta", dur=2.6, y=.30, sale=.4, nombre="MG contesta", ver=1.4),

    # ================= CÓMO FUNCIONA (relevos → llamada · MG NUEVO: nota)
    mg(T.relevos("La prueba de hoy", [("Tu voz", "micrófono"), ("Texto", "reconocimiento"), ("Respuesta", "IA"), ("Voz", "texto a voz")],
                 ("Una llamada", "escucha, piensa y habla en un solo lugar")),
       "La prueba de hoy cambia", ("el final de la frase|fin", .3),
       [("La prueba de hoy cambia", .1), ("La prueba de hoy cambia", .3), ("La prueba de hoy cambia", .5),
        ("La prueba de hoy cambia", .7), "por una llamada telefónica"], "llamada"),
    mg(T.nota("La nota que el juego le manda a la IA", [("Lugar", "Posada El gigante dormido"), ("Hora", "12:33"),
                                                         ("Salud de Crónicas", "100%"), ("Cerca", "Embry, 2 m · Orgnar, 6 m")],
              pie="Texto real que manda el juego, cada vez que hablas"),
       "Cada vez que hablas", ("y a cuántos metros|fin", .6), ["dónde estás", "qué hora es", "cuánta salud tienes", "quién está cerca"],
       "nota"),
    ficha("Y los personajes pueden actuar", "Lo que pueden hacer", "*6* órdenes · *35* gestos",
          "Unirse, esperar, inventario · reír, bailar, beber", dur=7.0),
    mapa("La tienda de los Valerius", [pt(RIVERWOOD, "Cauce Boscoso · la tienda", "meta", "tienda_riverwood")],
         "Entro a la tienda de los Valerius", ("Y saludo. Escucha|fin", -.1), ["Entro a la tienda de los Valerius"], "tienda"),

    # ================= LA TIENDA
    pv("Embry, que me sigue", "embry_cara", "Embry · me sigue", dur=3.4, x=.18, y=.60, tam=360),
    pv("y Camilla, la de la tienda", "camilla_cara", "Camilla Valerius", dur=3.4, x=.82, y=.60, tam=360, marco="carta"),
    ficha("Camilla abrió el mostrador", "Nadie apretó un botón", "La IA *decidió* abrirlo · y *se lo ordenó al juego*",
          "Orden: intercambiar objetos", dur=6.0),
    pv("el queso no se toma", "queso", "Queso", dur=3.0, x=.20, y=.62, tam=320, entrada="vuela"),
    com("Pappa nos escribió", PAPPA, dur=7.0),
    ficha("Es que hablen cinco", "Cinco voces", "Cada uno con *su voz* · y sabe *quién es*", "En la misma plática", dur=4.4),
    pv("Frodnar es un niño", "frodnar_cara", "Frodnar", dur=3.6, x=.18, y=.60, tam=360),
    pv("Camilla me saludó con la mano", "camilla", "Camilla Valerius", dur=3.4, x=.80, y=.60, tam=360, marco="polaroid"),
    com("Jan Droyt nos escribió", JAN, dur=6.4),

    # ================= VELOCIDAD (MG NUEVO: cronometro) · MEDIDA (MG NUEVO: latencias)
    pv("Le pedí a Lucan", "lucan_cara", "Lucan Valerius", dur=3.6, x=.80, y=.60, tam=360, marco="carta"),
    dict(tipo="mg", fn=T.cronometro("Prueba de velocidad", 10.6, 11.95, sub="Lucan Valerius · sin cortes"), en=en_post("velocidad"),
         dur=15.0, x=.76, y=.24, sale=.4, nombre="MG cronómetro Lucan", ver=1.0),
    dict(tipo="mg", fn=T.mision("Medido en la onda", "1,35 segundos"), en="Uno coma tres segundos", dur=2.4, y=.30, sale=.4,
         nombre="MG 1,35", ver=1.4),
    mg(T.latencias("Todas las respuestas de la tienda, sin cortes", TIENDA, 3.0, remate=("No es instantáneo", 2)),
       "Medimos todas las respuestas", ("con la plática ya andando|fin", .4),
       ["Medimos todas las respuestas", "Y la mitad, en tres segundos", "No es instantáneo"], "latencias"),
    ficha("lo puedes interrumpir", "Interrupción", "Le hablas encima · y *se calla*", "Como a una persona", dur=4.4),
    pv("le corto la frase a Dorthe", "dorthe_cara", "Dorthe", dur=3.0, x=.18, y=.60, tam=340),

    # ================= COSTO (MG NUEVO: creditos)
    ficha("se fueron veintisiete mil cuatrocientos", "61 minutos de pruebas", "*27 425* créditos · unos *450 por minuto*",
          "Créditos de voz", dur=5.6),
    mg(T.creditos("Un plan de 131 000 créditos al mes", 131000, 447, sello="SALDO AGOTADO"),
       "Un plan de ciento treinta y un mil", ("si no lo usas para nada más|fin", .6),
       ["Un plan de ciento treinta y un mil", "Y eso si no lo usas", ("si no lo usas para nada más|fin", .1)], "créditos"),
    ficha("Con los mods de antes", "Voces en tu computadora", "*Gratis* · pero *mucho más lentas*", "Los mods de antes", dur=5.0, rojo=True),
    pv("Embry no sabe qué es el saldo", "embry_cara", "Embry", dur=3.2, x=.80, y=.60, tam=340, entrada="vuela"),
    com("Andrés nos escribió", ANDRES, dur=6.0),
    pv("todas las noches, en la posada", "gigante_dormido", "El Gigante Dormido · la posada de Embry", dur=3.4, x=.78, y=.56, tam=420,
       marco="polaroid"),

    # ================= RECARGA Y AFUERA (cronómetro de Gerdur · MG NUEVO: tira_tiempos)
    ficha("Así que recargamos", "Recarga", "*10 dólares* · *55 000* créditos", "La misma tarde", dur=4.0),
    mapa("Afuera", [pt(RIVERWOOD, "Cauce Boscoso · la calle", "meta", "alvor")], "esto no depende de un cuarto",
         ("en cualquier rincón de Skyrim|fin", .4), ["Funciona en la calle"], "afuera"),
    pv("cuánto tarda Gerdur", "gerdur", "Gerdur", dur=3.4, x=.18, y=.60, tam=360, marco="polaroid"),
    dict(tipo="mg", fn=T.cronometro("Modo listo · afuera", 5.5, 11.25, sello="TARDA", sub="Gerdur · sin cortes"), en=en_post("lento"),
         dur=15.0, x=.76, y=.24, sale=.4, nombre="MG cronómetro Gerdur", ver=1.0),
    ficha("era un modelo grande", "Modo listo", "Un modelo *grande* · razona antes de hablar", "Más ingenioso · más lento",
          dur=5.0, rojo=True),
    ficha("lo cambió por uno más rápido", "Modo rápido", "Razona *menos* · contesta en *la mitad del tiempo*", "Un modelo ligero",
          dur=5.4, x=.24),
    mis("cada plática va completa", "De aquí en adelante", "Sin cortes", dur=3.2),
    cam(en_post("alvor", 1.0), "alvor", "Alvor · el herrero", dur=4.0, x=.84, y=.66, foco=(.5, .16, 2.2)),
    pv(en_post("alvor", 9.0), "embry_cara", "Embry", dur=4.0, x=.18, y=.60, tam=320),
    pv("cada personaje lleva la cuenta", "frodnar_cara", "Frodnar", dur=3.0, x=.80, y=.60, tam=320, marco="carta"),
    pv(en_post("zanahoria", 4.0), "frodnar_cara", "«Niña zanahoria»", dur=6.0, x=.82, y=.58, tam=360),
    pv(en_post("zanahoria", 23.5), "dorthe_cara", "«La niña repelente»", dur=5.6, x=.18, y=.58, tam=360, entrada="vuela"),
    mg(T.tira_tiempos("Cuánto tardan en contestar", [("Modo listo", "tienda · 9 respuestas", [v for _, v in TIENDA], T.SANGRE),
                                                     ("Modo listo", "afuera · Gerdur", [5.75], T.SANGRE),
                                                     ("Modo rápido", "afuera · 20 respuestas", RAPIDO, T.ORO)],
                      remate=("La mitad del tiempo", 3)),
       "Medimos veinte respuestas", ("Se siente como una plática|fin", .5),
       [("Medimos veinte respuestas", -.2), ("Medimos veinte respuestas", 1.4), "La más rápida, un segundo", "Ya no se siente"],
       "tira tiempos"),
    cam(en_post("faendal", .4), "faendal", "Faendal", dur=5.0, x=.84, y=.66, foco=(.5, .16, 2.2)),
    ficha("Faendal nunca contestó", "Faendal", "No contestó *nunca*", "¿Fallo de la primera versión… o elfo ofendido?", dur=6.4, rojo=True),
    pv(en_post("trabajo", 4.6), "alvor", "Alvor", dur=4.0, x=.82, y=.58, tam=340, marco="polaroid"),
    pv(en_post("trabajo", 15.5), "embry_cara", "Embry", dur=5.0, x=.18, y=.58, tam=340),
    mis("Nadie escribió ese chiste", "Improvisado", "Se lo inventaron entre ellos", dur=3.6),
    pv("propuso ir a la posada", "gigante_dormido", "El Gigante Dormido", dur=3.2, x=.80, y=.56, tam=400, marco="carta"),
    pv(en_post("millonario", 3.5), "embry_cara", "Embry", dur=4.0, x=.18, y=.58, tam=340, entrada="vuela"),
    pv(en_post("millonario", 38.0), "orgnar_cara", "Orgnar · el cantinero", dur=4.0, x=.82, y=.58, tam=340, marco="carta"),
    dict(tipo="mg", fn=T.mision("Sin cortes", "Ni una pausa incómoda"), en="Casi cincuenta segundos", dur=3.4, y=.30, sale=.4,
         nombre="MG sin pausas", ver=1.4),
    pv(en_post("pollo", .3), "gallina", "El pollo", dur=4.0, x=.80, y=.60, tam=360, marco="polaroid"),

    # ================= COMPARTIR
    mg(T.relevos("Dónde pasa todo", [("Tu PC", "solo corre Skyrim"), ("Internet", "lleva tu voz"),
                                      ("La nube", "escucha, piensa y habla")], remate=("Sin tarjeta de video", 3)),
       "no necesitas una computadora poderosa", ("te corre esto|fin", .3),
       ["no necesitas una computadora poderosa", "todo pasa en la nube", ("todo pasa en la nube", .6), "Si te corre Skyrim"], "nube"),
    ficha("usa un servicio de pago", "El precio", "No es barato · pagas *la velocidad*", "Servicio de pago", dur=4.6, rojo=True),
    ficha("Uno rápido, como el de la calle", "Modo rápido", "Mediana *1,55 s*", "Razona menos", dur=4.6, x=.24),
    ficha("otro más inteligente", "Modo listo", "Mediana *3 s* o más", "Razona más", dur=3.6, rojo=True),
    ficha("Esta es la primera versión", "Primera versión", "Hecha *en una tarde* · con fallas", "Va a mejorar", dur=6.0),
    mis("darles órdenes con tu voz", "Lo siguiente", "Órdenes con tu voz", dur=4.4),
    pv("ataquen al pollo", "gallina", "Objetivo: el pollo", dur=3.0, x=.80, y=.60, tam=340, entrada="vuela"),
    mis("Qué habitante de Skyrim quieres", "Te toca", "¿Quién habla primero?", dur=4.0),

    # ================= FUTURO
    pant("nvidia_ace", "Nvidia presentó compañeros", ("Ubisoft enseñó un experimento", -.2)),
    pant("teammates", "Ubisoft enseñó un experimento", ("Y Todd Howard", -.2), zoom=(1.12, 1.18), pan=(0, -.04, 0, -.04)),
    ficha("Y Todd Howard", "Todd Howard", "«*Increíblemente cautelosos*» · no la usan *para generar nada*", "Bethesda · 2026", dur=8.0,
          x=.50, y=.84),   # abajo: tapa el logo del programa y deja ver a Todd (recuadro arriba a la derecha)
    mis("no esperes a The Elder Scrolls Seis", "Ya existe", "En un juego de 2011", dur=4.4),
    com("Xelian nos escribió", XELIAN, dur=6.4),
    mg(T.nota("La personalidad de Embry", [("Eres", "Embry, el borracho de Cauce Boscoso"), ("Carácter", "Borracho alegre, flojo y gorrón"),
                                           ("Valor", "Valiente solo cuando ya tomaste"), ("Cómo hablas", "Respuestas cortas, de 1 a 3 frases")],
              pie="Página real que lee la IA antes de hablar"),
       "La personalidad de Embry", ("Solo le presta la voz|fin", .4), ["La personalidad de Embry", "borracho, gorrón", "valiente solo",
                                                                       "La IA no inventa"], "personalidad"),
    com("Y Brian nos escribió", BRIAN, dur=6.0),
    aba([("tienda_riverwood", "Una tienda"), ("embry_cara", "Cinco vecinos"), ("queso", "Un queso")], "Hubo una tienda",
        ("y un queso|fin", .8), ["Hubo una tienda", "cinco vecinos", "y un queso"], "tienda vecinos queso", x=.30),

    # ================= CIERRE
    mis("suscríbete", "Camino de diez mil", "Suscríbete", dur=3.6),
    ficha("un segundo canal", "Nuevo canal", "Gameplays *con IA*", "Muy pronto · lo anunciamos aquí", dur=6.0),
    pv("que no falte el hidromiel", "hidromiel", "Hidromiel", dur=3.0, x=.80, y=.60, tam=300, entrada="vuela"),
    mis("Nos vemos en Tamriel", "Crónicas de Tamriel", "Nos vemos en Tamriel", dur=3.0),
]

ROTULOS = [
    dict(texto="ESTO CONTESTA", en="Esto contesta", tam=140, color="amarillo", y=.78),
]

# ---- el AUDIO de cada bloque de gameplay (OBS; `_cortar_audio.py`) a nivel de voz: la música se agacha
PISTAS = [dict(sfx="g_" + b, en=en_post(b), vol=1.0, voz=True) for b in POST]
# ---- SFX del JUEGO (banco nucleo/datos/sfx_juego/skyrim/), solo en momentos clave
PISTAS += [dict(sfx="monedas", en="Diez dólares", vol=.26), dict(sfx="lugar_descubierto", en="Y salimos de la tienda", vol=.22),
           dict(sfx="subir_nivel", en="lo cambió por uno más rápido", vol=.22),
           dict(sfx="mision_completada", en="Pero va a mejorar mucho", vol=.20),
           dict(sfx="mision_iniciada", en="un segundo canal", vol=.20)]
SFX = {}

import json as _json  # noqa: E402

_AJ = os.path.join(_AQUI, "_ajustes.json")
if os.path.exists(_AJ) and not os.environ.get("FAB_SIN_AJUSTES"):
    for _k, _v in sorted(_json.load(open(_AJ, encoding="utf-8")).items(), key=lambda kv: -int(kv[0])):
        _d = FX[int(_k)]
        if _v.get("quitar"):
            FX.pop(int(_k))
            continue
        if "retraso" in _v:
            _e = _d["en"]
            _d["en"] = (_e[0], _e[1] + _v["retraso"]) if isinstance(_e, tuple) else (_e, _v["retraso"])
        if "dur" in _v:
            _d["dur"] = _v["dur"]
