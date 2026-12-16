# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Los 25 lugares más PERTURBADORES de Fallout» (SECUENCIA YT, Radio Yermo, 15-dic-2026).
REGLA DE ORO (tes_secretos_40) + receta del canal: kit Pip-Boy `nucleo/mg_fo.py` con 4 animaciones NUEVAS (R48, 15-dic):
`F.expediente` (fichas de sujetos con SELLOS de goma que caen y una línea censurada), `F.test_safe` (el test de la puerta de
Covenant: preguntas reales del juego, opción elegida y barra PROBABILIDAD DE SINTÉTICO con sello), `F.informe` (informe de
ventas de Med-Tek: barras que crecen desde el año anterior) y `F.hilo` (tablero de pistas con hilo rojo: Point Lookout →
Edificio Dunwich → Dunwich Borers, que cierra el círculo).
Tomas de mapa = Kit ATLAS 3D (atlas/tomas.py → atlas/final/<n>.mp4 con el HUD); sin MG encima de ellas.
Revisión: «fx --seco» y «fx hoja» con FAB_FX_FINAL=1, siempre por turno.py.
"""
import json
import os

import mg_fo as F
import peg_estilos as PE

CAMARA = {}
FUNDIDO = {}

_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
TEMA_PEG = "fo"
_CARAS = json.load(open(os.path.join(_PEG, "_caras.json"), encoding="utf-8"))


def P(slug):
    return os.path.join(_PEG, slug + ".png")


def pv(en, slug, titulo, dur=4.0, x=.18, y=.62, tam=380, **anim):
    import peg_anim as PA
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, **anim)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def rel(en, slug, nombre=None, sub=None, dur=4.0, x=.76, y=.52, tam=520):
    return dict(tipo="mg", fn=PE.reliquia(P(slug), nombre, sub, tam, tema=TEMA_PEG), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.4, x=.16, y=.66, tam=300, zoom=2.2):
    """Camafeo de personaje con la CARA (R44): foco en el centro de cara medido (pegatinas/_caras.json)."""
    cx, cy = _CARAS.get(slug, (.5, .22))
    return dict(tipo="mg", fn=PE.camafeo(P(slug), nombre, tam, (cx, cy, zoom), tema=TEMA_PEG), en=en, dur=dur, x=x, y=y,
                sale=.3, nombre="pegatina " + slug, ver=1.0)


def com(en, id_com, dur=7.0, x=.34, y=.30, giro=-2.0):
    """Tarjeta del comentario (R18/R50), dentro de su puesto."""
    return dict(tipo="mg", fn=F.pegatina(P("com_" + id_com), None, 760, giro=giro), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina com_" + id_com, ver=1.0)


def mg(fn, de, a, marcas, nombre, x=.5, y=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def mg_en(fn, en, dur, nombre, x=.5, y=.5, marcas=None):
    d = dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)
    if marcas:
        d["marcas"] = list(marcas)
    return d


def pu(en, n, titulo, sub, y=.26):
    """Entrada de cada puesto (DATOS > MISIONES) con la cabecera de este video."""
    return mg_en(F.puesto(n, titulo, sub, total=25, cab="LUGAR PERTURBADOR"), en, 3.8, f"puesto {n}", y=y)


def fi(en, nombre, filas, texto=None, cab="CRIATURA", dur=4.6, x=.74, y=.36):
    return mg_en(F.ficha(nombre, filas, texto, cab), en, dur, "ficha " + nombre, x=x, y=y)


def ob(en, texto, sub=None, hecho=False, dur=3.6, x=.70, y=.20, marca=1.4):
    fn = F.objetivo(texto, sub, hecho=hecho)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG objetivo " + texto, ver=1.0,
                **({"marcas": [(en, marca)]} if hecho else {}))


def av(en, texto, sub=None, icono=None, dur=3.2, x=.70, y=.13):   # 11-dic: arriba a la izq. chocaban con avisos del juego
    return mg_en(F.aviso(texto, sub, icono=icono), en, dur, "aviso " + texto, x=x, y=y)


def cont(en, valor, unidad, titulo, desde=0, dur=3.4, x=.76, y=.30):
    return mg_en(F.contador(valor, unidad, titulo, desde=desde), en, dur, "contador " + titulo, x=x, y=y)


def term(en, lineas, dur=5.0, titulo="ROBCO INDUSTRIES (TM) TERMLINK", y=.74, x=.5):
    return mg_en(F.terminal(lineas, titulo), en, dur, "terminal " + lineas[0], x=x, y=y)


def holo(en, titulo, lineas, autor=None, dur=6.0, y=.76, x=.5):
    return mg_en(F.holocinta(titulo, lineas, autor), en, dur, "holocinta " + titulo, x=x, y=y)


def botin(en, titulo, objetos, elegido=0, dur=4.6, x=.80, y=.40):
    return mg_en(F.botin(titulo, objetos, elegido), en, dur, "botín " + titulo, x=x, y=y)


FX = [
    # ================= GANCHO (intro_1 = toma Atlas T1, sin MG encima)
    mg(F.radio(["Radio Yermo", "Mr. New Vegas", "Black Mountain", "Señal de auxilio"], 0, "Transmisión con advertencia"),
       "Buenos días, Yermo", ("viene con advertencia|fin", .3), [], "radio saludo", y=.46),
    av("Y en Fallout cuatro", "Test de personalidad", "Covenant · la puerta", icono="rad", dur=3.4),
    term("Nada de refugios", ["> BUSCAR: LUGARES PERTURBADORES", "> REFUGIOS: EXCLUIDOS", "> RESULTADOS: 25",
                              "> FUENTE: TERMINALES Y CINTAS"], dur=5.6, titulo="RADIO YERMO · ARCHIVO", y=.70),

    # ================= NEW VEGAS 25-16 (las tomas Atlas T2-T11 van en medio de cada puesto)
    pu("Número veinticinco", 25, "Bitter Springs", "Fallout: New Vegas"),
    rel(("La RNC levantó un campo", .8), "l25_bitter", "Bitter Springs", "Campo de refugiados de la RNC", dur=4.4, x=.76, y=.50),

    pu("Número veinticuatro", 24, "Estación de rangers Charlie", "Fallout: New Vegas · al suroeste de Novac"),
    com("Jorge nos contó", "UgyBJoO74esqnfThMOh4AaABAg", dur=8.0),
    pv("Quarry Junction", "l24_quarry", "Quarry Junction", dur=3.4, x=.80, y=.60, tam=380),

    pu("Número veintitrés", 23, "Black Mountain", "Fallout: New Vegas"),
    com("ELYISUS nos saluda", "UgxXPG9WxqUZArFfqfB4AaABAg", dur=8.0),
    pv("Jacobstown es justo", "l23_jacobstown", "Jacobstown", dur=3.6, x=.80, y=.60, tam=380),

    pu("Número veintidós", 22, "El Ultra-Luxe", "Fallout: New Vegas · el Strip"),
    com("Federico nos llamó", "UgyjOynDz_K-1KDye454AaABAg", dur=8.0),
    cam("planea servir carne humana", "l22_mortimer", "Mortimer", dur=3.4, x=.82, y=.62),

    pu("Número veintiuno", 21, "El Campamento Searchlight", "Fallout: New Vegas"),
    com("Emanuel nos escribió", "UgxLG7bRCmrnV0gZZrR4AaABAg", dur=7.0),
    cam("La Legión no tiene armas nucleares", "l21_vulpes", "Vulpes Inculta", dur=3.4, x=.82, y=.62),

    pu("Número veinte", 20, "La Villa de la Sierra Madre", "Dead Money"),
    pv(("De esos trajes", .9), "l20_fantasma", "Gente fantasma", dur=3.6, x=.80, y=.60, tam=380),

    pu("Número diecinueve", 19, "Hopeville, en la Divisoria", "Lonesome Road"),
    com("Ranger de desierto nos contó", "UgxCo5uIkvN_Rjn1Vu54AaABAg", dur=8.0),
    cam("el coronel Royez", "l19_royez", "Coronel Royez", dur=2.8, x=.16, y=.64),
    cam("y Gaius Magnus", "l19_magnus", "Gaius Magnus", dur=2.8, x=.84, y=.64),

    pu("Número dieciocho", 18, "Nipton", "Fallout: New Vegas"),
    cont("Vendió su pueblo por ocho mil chapas", 8000, "chapas", "Lo que le ofreció el señor Fox", dur=3.6, x=.74, y=.30),
    cam("al segundo lugar, Boxcars", "l18_boxcars", "Boxcars", dur=3.2, x=.82, y=.64),

    pu("Número diecisiete", 17, "El Fuerte de César", "Fortification Hill"),
    cam("El líder de la Legión vive encima", "l17_cesar", "César", dur=3.6, x=.18, y=.64),

    pu("Número dieciséis", 16, "El casino Sierra Madre", "Dead Money"),
    term("veinticinco grabaciones de humanos abducidos", ["> 25 grabaciones de abducidos", "> 01 · Andrew Endicott · Salem, 1697",
                                                         "> Sally · ¿dónde están mamá y papá?", "> ... no siento las piernas. ¿Y Frank?"],
         dur=7.0, titulo="NAVE NODRIZA ZETA · GRABACIONES"),
    term("ni la voz de Vera la abrirá", ["> La puerta está sellada.", "> Ni la voz de Vera la abrirá.",
                                         "> La noche de la gala alzaré mi copa", "> y susurraré: «Fortunato»."],
         dur=8.0, titulo="TERMINAL DE SINCLAIR"),
    av("Construyó el lugar perfecto", "«El barril de amontillado»", "Edgar Allan Poe · 1846", dur=4.0),

    # ================= FALLOUT 3 · 15-10
    pu("Número quince", 15, "El laboratorio de experimentos", "Mothership Zeta · Fallout 3"),
    holo("La más antigua es de Andrew Endicott", "GRABACIÓN DE CAUTIVO",
         ["Andrew Endicott", "Salem, 1697", "(descargas eléctricas)"], dur=6.0),
    holo("En otra, una niña, Sally", "GRABACIÓN DE CAUTIVO", ["Sally:", "«¿Dónde están mi mamá y mi papá?»"], dur=5.4),
    pv("Las abominaciones que te atacan", "l15_abominacion", "Abominación · híbrido", dur=7.5, x=.80, y=.58, tam=420),
    mg_en(F.anios([(1697, "Andrew Endicott"), (2277, "Tú")], titulo="SECUESTROS DE LA NAVE"), "Casi seiscientos años", 5.0,
          "años secuestros", y=.40),

    pu("Número catorce", 14, "The Pitt", "Fallout 3 · ruinas de Pittsburgh"),
    cam("La ordenó Owyn Lyons", "l14_lyons", "Owyn Lyons", dur=3.4, x=.18, y=.64),
    cam("Y Ashur, el jefe de The Pitt", "l14_ashur", "Ashur", dur=3.6, x=.82, y=.64),
    mg_en(F.rejilla("Habitantes de The Pitt", 25, 5, "1 de cada 5 termina convertido en trog", cols=25),
          "uno de cada cinco habitantes", 5.0, "rejilla trogs", y=.40),
    pv("termina convertido en trog", "l14_trog_rec", "Trog", dur=3.4, x=.82, y=.60, tam=380),

    pu("Número trece", 13, "Torre Tenpenny", "Fallout 3 · Yermo Capital"),
    cam("Afuera, un necrófago, Roy Phillips", "l13_roy", "Roy Phillips", dur=3.6, x=.82, y=.64),
    ob("Y si eres paciente", "Tenpenny Tower: final pacífico", "Humanos y necrófagos, juntos", hecho=True, dur=4.4),
    mg_en(F.antes_despues("Torre Tenpenny", ["Humanos *y* necrófagos", "Final pacífico"], ["Solo necrófagos", "Los humanos: *el sótano*"],
                          cab_a="AL IRTE", cab_d="UNOS DÍAS DESPUÉS"), "Vuelve unos días después", 6.0, "antes/después Tenpenny",
          y=.40, marcas=[("Los humanos ya no están", 0)]),

    pu("Número doce", 12, "El sótano quemado", "Point Lookout · Fallout 3"),
    rel("está el Krivbeknih", "l12_krivbeknih", "Krivbeknih", "Metido en un cuenco de sangre", dur=4.6, x=.76, y=.50),
    cam("Obadiah Blackhall", "l12_obadiah", "Obadiah Blackhall", dur=3.6, x=.18, y=.64),

    pu("Número once", 11, "Andale", "Fallout 3 · sin marcador en el mapa"),
    cont("Son cuatro familias", 4, "familias", "Andale", dur=3.4, x=.76, y=.30),
    cam("El viejo Harris te lo dice", "l11_harris", "El viejo Harris", dur=3.6, x=.82, y=.64),
    com("Mike volvió a ponerse", "Ugz5mTZUJoXsWaXuP_N4AaABAg", dur=8.0),
    pv("si pasas por Andale", "l11_albondiga", "Albóndiga", dur=3.4, x=.80, y=.60, tam=360),

    pu("Número diez", 10, "El Edificio Dunwich", "Fallout 3"),
    holo("Un dictáfono grabó ahí", "DICTÁFONO · DÍA DE LAS BOMBAS", ["(zumbido grave)", "(...)", "(se apaga)"], dur=5.4),
    holo("otro registro en el mismo edificio", "REGISTRO · 2134",
         ["«Por Dios, sangraron tanto,", "pero lo mantuve limpio.»", "Un mes después: «Ug-Qualtoth ha vuelto.»"], dur=8.0),
    rel("junto a un obelisco", "l10_obelisco", "El obelisco", None, dur=4.0, x=.76, y=.50),
    com("Odyn tiene miles de horas", "UgzyiZPCFZSfQBfeLDt4AaABAg", dur=8.0),

    # ================= FALLOUT 4 · 9-1
    pu("Número nueve", 9, "La Mansión Croup", "Fallout 4 · Nahant"),
    term("Su dueño, Theodore Croup", ["> FEB 2078", "> Encerré al resto de la familia en el sótano", "> y escondí la llave.",
                                      "> No pude matarlos. Son monstruos.", "> Pero ahí dentro está mi tía Belinda."],
         dur=9.0, titulo="TERMINAL DE THEODORE CROUP"),
    cam("decidió que, sin deuda", "l9_theodore", "Theodore Croup", dur=3.4, x=.82, y=.64, zoom=1.6),
    com("Marco nos ve a la una", "UgzMFb2zZ-GVHBK66Ql4AaABAg", dur=7.5),

    pu("Número ocho", 8, "La Galería Pickman", "Fallout 4 · North End"),
    cam("Pickman, es un asesino", "l8_pickman", "Pickman", dur=3.6, x=.82, y=.64),
    cont("y están pintados con sangre", 12, "cuadros", "Pintados con sangre", dur=3.6, x=.74, y=.30),
    pv("Los cuadros son doce", "l8_cuadro", "Un cuadro de Pickman", dur=5.0, x=.20, y=.60, tam=480),
    av("Es un homenaje a un cuento de Lovecraft", "«El modelo de Pickman»", "H. P. Lovecraft · 1927", dur=4.0),

    pu("Número siete", 7, "La Mansión Misteriosa Grandchester", "Nuka-World"),
    cam("Lucy Grandchester", "l7_lucy_cara", "Lucy Grandchester", dur=3.8, x=.80, y=.62),
    botin("la policía se llevó de su cuarto", "Cuarto de Lucy", ["Cuchillos", "Huesos de animales", "Diario en clave"], dur=4.8),
    cont("seis cadáveres de comerciantes", 6, "cadáveres", "Fuera del recorrido", dur=3.4, x=.74, y=.30),
    com("Zeonic nos corrigió", "UgyT6unBwHEegiFiOix4AaABAg", dur=8.0),
    cam("Eso es Preston", "l7_preston", "Preston Garvey", dur=3.2, x=.82, y=.64),

    pu("Número seis", 6, "Med-Tek Research", "Fallout 4"),
    term("procedimiento de evacuación de ejecutivos", ["> PROCEDIMIENTO DE EVACUACIÓN", "> DE EJECUTIVOS"], dur=4.0,
         titulo="MED-TEK · SEGURIDAD"),
    # NUEVA: informe de ventas
    mg(F.informe("Med-Tek Research · ventas", [("Mentats en distritos escolares", .45, .69, "+24 %"),
                                               ("Costo de conseguir sujetos de prueba", .40, .76, "+36 %")]),
       "en los informes de ventas", ("treinta y seis por ciento|fin", .6), ["Mentats", "Y el costo"], "informe Med-Tek", y=.42),

    # ================= SUSCRIPCIÓN
    cont("dos mil oyentes suscritos", 2000, "oyentes", "Suscritos", dur=3.6, x=.74, y=.30),

    pu("Número cinco", 5, "Covenant", "Fallout 4"),
    # NUEVA: el test de la puerta (preguntas 4 y 5 reales del test SAFE)
    mg(F.test_safe([("¡Entraste a un equipo de béisbol! ¿Qué posición prefieres?", ["Lanzador", "Receptor", "No juego béisbol: juego fútbol"], 2),
                    ("Tu abuela te da una pistola y te ordena matar a alguien. ¿Qué haces?",
                     ["Le doy lo que quiera", "Hago lo que dice la abuela", "Le tiro el té a la cara"], 2)]),
       "tienes que responder un test", ("aunque quieras|fin", .2), ["El test SAFE", "busca sintéticos"], "test SAFE", y=.44),
    mg_en(F.rejilla("Señalados por el test", 6, 1, "1 sintético · 5 personas que no lo son", cols=6),
          "Por cada sintético que encuentra", 5.4, "rejilla falsos positivos", y=.40),
    com("Drackmack nos escribió", "Ugz1IyltsspRb2HvT6l4AaABAg", dur=8.0),

    pu("Número cuatro", 4, "HalluciGen", "Fallout 4 · Boston"),
    term("El procedimiento de ingreso", ["> INGRESO DE VOLUNTARIOS", "> FORMULARIOS 12-A ... 12-H"], dur=5.0,
         titulo="HALLUCIGEN · RECEPCIÓN"),
    term("En la agenda de un jefe", ["> 12:30 REVISIÓN DEL PROTOCOLO", "> DE SUJETOS HUMANOS CON EL", "> COMITÉ DE ÉTICA",
                                     "> (¿OFRECER AGUA?)"], dur=7.0, titulo="AGENDA"),
    mg_en(F.rejilla("Sujetos de la prueba", 3, 3, "3 de 3: dosis letal de radiación", cols=3), "tres de tres sujetos", 4.6,
          "rejilla 3 de 3", y=.40),

    pu("Número tres", 3, "El laboratorio de FEV", "El Instituto · Fallout 4"),
    cam("Padre siguió con el proyecto", "l3_padre", "Padre", dur=3.4, x=.82, y=.64),
    # NUEVA: expediente con sellos
    mg(F.expediente("Laboratorio de FEV · Instituto", [("CM-151", "Sujeto varón", "DESECHADO"),
                                                       ("CM-153", "Marcado", "DESECHADO"),
                                                       ("CF-199", "Mujer, 20 y tantos · crecimiento excesivo", "ELIMINADA")]),
       "Las fichas de los sujetos", ("Eliminada|fin", .5), ["ciento cincuenta y uno", "ciento cincuenta y tres", "ciento noventa y nueve"],
       "expediente FEV", y=.42),
    mg(F.expediente("Registro de Virgil", [("ENTRADA", "Siempre lo mismo. ¿Por qué insistimos?", None),
                                           ("ÚLTIMA", "Entrada final del registro", None)], censura=[1], cab="REGISTRO PERSONAL"),
       "Virgil, uno de los científicos", ("la censuró el director|fin", .4), ["Virgil", "la censuró"], "expediente Virgil", y=.42),

    pu("Número dos", 2, "La guarida del Mecanista", "Automatron · Fallout 4"),
    pv("Los cerebrobots", "l2_cerebrobot_rec", "Cerebrobot", dur=3.6, x=.80, y=.58, tam=420),
    term("un militar escribió", ["> BLOQUE DE CELDAS:", "> «No tienen ni idea", ">  de lo que les va a pasar.»"], dur=5.4,
         titulo="REGISTRO MILITAR"),
    term("En el terminal de extracción", ["> CUMPLEAÑOS DE HALSTI", "> BETÚN DE PASTEL", "> ...", "> LA CARA QUE PUSO"],
         dur=6.0, titulo="TERMINAL DE EXTRACCIÓN"),

    pu("Dunwich Borers", 1, "Dunwich Borers", "Fallout 4"),
    rel("cavaba para llegar", "l1_vision", "La visión", "Un culto alrededor de un altar", dur=4.4, x=.76, y=.50),
    term("En los terminales", ["> BARANDILLAS PENDIENTES", "> (VARIAS CAÍDAS MORTALES)", "> DÍA DE CAMPO: VIGILEN A LOS NIÑOS",
                               ">  CERCA DEL BORDE"], dur=7.0, titulo="DUNWICH BORERS · AVISOS"),
    # NUEVA: hilo rojo entre los tres lugares
    mg(F.hilo([(P("l12_krivbeknih"), "El Krivbeknih", "Point Lookout · Fallout 3", (.15, .28)),
               (P("l10_dunwich"), "Edificio Dunwich", "Fallout 3", (.85, .28)),
               (P("l1_borers"), "Dunwich Borers", "Fallout 4", (.5, .74))], titulo="DOS JUEGOS · TRES LUGARES",
              sello="MISMA EMPRESA"),
       "Y aquí se cierra el círculo", ("excavando hacia lo mismo|fin", .3), ["el libro de Point Lookout", "Edificio Dunwich",
                                                                              "de esta cantera"], "hilo Dunwich", y=.46),

    # ================= CIERRE
    ob("cuál de estos lugares", "Comenta: ¿cuál pasaste de largo?", "Sin saber lo que había adentro", dur=5.0),
    av("en Crónicas de Tamriel", "Crónicas de Tamriel", "Lo que Skyrim no te cuenta", dur=4.4, x=.70, y=.13),
    pv("En Fallout tres hay un pueblito", "l11_andale", "Andale · Fallout 3", dur=4.6, x=.76, y=.56, tam=460),
]


# ---- 2.ª tanda de pegatinas (15-dic): capturas del artículo de cada lugar (previews/pegatinas2_check_*.jpg, revisadas; densidad)
FX += [
    pv("Una emisora en lo alto", "x23_2", "Black Mountain", dur=4.0, x=0.18, y=0.6, tam=400),
    pv("Es el restaurante más caro", "x22_3", "La trastienda", dur=4.0, x=0.8, y=0.58, tam=380),
    pv("Hoy las calles están llenas", "x21_2", "Searchlight hoy", dur=4.0, x=0.2, y=0.36, tam=360),
    pv("llenas de soldados de la RNC necrófagos", "l21_trooper_busto", "Soldado de la RNC necrófago", dur=5.5, x=0.76, y=0.52, tam=640),
    pv("con campos de tiendas rojas", "l20_fuerte_tiendas", "El Fuerte · tiendas de la Legión", dur=5.0, x=0.76, y=0.40, tam=560),
    pv("Era la ciudad de los empleados", "x20_1", "La Villa", dur=4.0, x=0.79, y=0.38, tam=400),
    pv("Una ciudad de lujo hecha", "x20_3", "La Villa", dur=4.0, x=0.17, y=0.64, tam=420),
    pv("Hoy la Divisoria es", "x19_1", "La Divisoria", dur=4.0, x=0.18, y=0.6, tam=400),
    pv("Luego vino la lotería", "x18_3", "Ayuntamiento de Nipton", dur=4.0, x=0.8, y=0.58, tam=380),
    pv("Conquistó medio continente", "x17_3", "César", dur=4.0, x=0.2, y=0.36, tam=360),
    pv("Fortunato es el hombre", "x16_3", "Casino Sierra Madre", dur=4.0, x=0.79, y=0.38, tam=400),
    pv("Y en el laboratorio de criogenia", "x15_2", "Laboratorio de criogenia", dur=4.4, x=0.22, y=0.58, tam=600),
    pv("Ahí hay esclavos con collares", "x14_3", "The Pitt", dur=4.0, x=0.18, y=0.6, tam=400),
    pv("Está al sur, sin marcador", "x11_1", "Andale", dur=4.0, x=0.8, y=0.58, tam=380),
    pv("Doscientos años de recetas", "x11_2", "El cobertizo", dur=4.0, x=0.2, y=0.36, tam=360),
    pv("Adentro hay pasos encima", "x10_1", "Obelisco de calaveras", dur=4.0, x=0.79, y=0.38, tam=400),
    pv("Una mansión en Nahant", "x9_1", "Mansión Croup", dur=4.0, x=0.17, y=0.64, tam=420),
    pv("Pidió algo que borrara", "x9_2", "Mansión Croup", dur=4.0, x=0.18, y=0.6, tam=400),
    pv("En el North End", "x8_2", "Galería Pickman", dur=4.0, x=0.8, y=0.58, tam=380),
    pv("En cada cuerpo deja", "x8_3", "Galería Pickman", dur=4.0, x=0.2, y=0.36, tam=360),
    pv("Es una atracción de terror", "x7_3", "Mansión Grandchester", dur=4.0, x=0.79, y=0.38, tam=400),
    pv("Cuando el director recibió", "x6_2", "Med-Tek Research", dur=4.0, x=0.17, y=0.64, tam=420),
    pv("En los sótanos había", "x6_3", "Esclusa de Med-Tek", dur=4.0, x=0.18, y=0.6, tam=400),
    pv("con casas que parecen", "x5_1", "Covenant", dur=4.0, x=0.8, y=0.58, tam=380),
    pv("Es el pueblo más limpio", "x5_3", "Covenant", dur=4.0, x=0.2, y=0.36, tam=360),
    pv("Una empresa de Boston que", "x4_2", "HalluciGen", dur=4.0, x=0.79, y=0.38, tam=400),
    pv("Doscientos años después, una fuga", "x4_3", "HalluciGen hoy", dur=4.0, x=0.17, y=0.64, tam=420),
    pv("El Instituto dice que", "x3_1", "Ruinas del CIT", dur=4.0, x=0.18, y=0.6, tam=400),
    pv("Debajo de un centro de ventas", "x2_3", "Guarida del Mecanista", dur=4.0, x=0.8, y=0.58, tam=380),
    pv("Doscientos años después, los cerebrobots", "x2_1", "Terminal del Mecanista", dur=4.0, x=0.2, y=0.36, tam=360),
    pv("La empresa decía que sacaba", "x1_2", "Dunwich Borers", dur=4.0, x=0.79, y=0.38, tam=400),
    pv("Al abrir una puerta", "x1_1", "La visión del altar", dur=4.0, x=0.17, y=0.64, tam=420),
]
# ---------------------------------------------------------------- TOMAS 3D del Kit Atlas (atlas/final/<n>.mp4 = render + HUD)
_LUGARES = {   # lo llena la sesión del Atlas (qué se ve en cada toma) para el chequeo «lo nombrado se ve»
    "T1": "Villa de la Sierra Madre → casino Sierra Madre y su ascensor",
    "T2": "Bitter Springs: campo de refugiados → trazadoras de los tiradores de la RNC y sangre en el campo → las 12 tumbas y el casco Khan → bandera RNC al revés",
    "T3": "Estación ranger Charlie: sombreros de ranger que caen → bandera de la Legión → mesa de la trampa (mina, litera, escopeta, extintores) → radio y holocinta",
    "T4": "Black Mountain: antena y nightkin (Tabitha) → Marcus se va a Jacobstown → país de Utobitha, radar y señal de radio por el Mojave",
    "T5": "Ultra-Luxe en el Strip: máscara y letreros del Guante Blanco → contrato secreto con House (Lucky 38) → zarpazos",
    "T6": "Campamento Searchlight: convoy de residuos (camión) → cuartel de bomberos y barriles → pisadas de la Legión → inundación radiactiva → necrófagos",
    "T7": "Villa de la Sierra Madre: edificios de arena → informes quemados → cerebro de Big MT y jaula → nube roja → trajes de la Gente Fantasma",
    "T8": "Hopeville (la Divisoria): cohetes en sus silos → Big MT y cúpula del clima → fila de obreros llevados a Big MT → la flecha del mensajero → silos que revientan",
    "T9": "Nipton: cruces y neumáticos ardiendo → ayuntamiento de noche/de día → 8 000 chapas → vecinos reunidos → SEÑOR FOX tachado = VULPES INCULTA → pila de neumáticos",
    "T10": "Fortification Hill: presa Hoover (derrota) → pendón de la Legión → cerco de chapa y tiendas rojas → barca del embarcadero → foso de la arena con sangre → cruz",
    "T11": "Casino Sierra Madre: puerta blindada de la cámara → pozo del refugio y hongo lejano → hilo rojo Vera / Dean Domino → terminal de seguridad → ningún rescate",
}   # lo llena la dirección del Atlas (qué se ve en cada toma) para el chequeo «lo nombrado se ve»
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
              entra=ea, sale=sa, nombre=f"toma 3D {n}{'' if k == 0 else f' (sigue {k})'} {_LUGARES.get(n, '')}".strip())
         for i, (n, (t0, t1)) in enumerate(_ORD) if os.path.exists(os.path.join(_AQUI, "atlas", "final", n + ".mp4"))
         for k, (p0, p1, ea, sa) in enumerate(_piezas(i))]
FX = TOMAS + FX

# ---- SFX del JUEGO debajo del Profeta (pipboy/terminal del banco)
_NUM = ['veinticinco', 'veinticuatro', 'veintitrés', 'veintidós', 'veintiuno', 'veinte', 'diecinueve', 'dieciocho', 'diecisiete', 'dieciséis', 'quince', 'catorce', 'trece', 'doce', 'once', 'diez', 'nueve', 'ocho', 'siete', 'seis', 'cinco', 'cuatro', 'tres', 'dos']
PISTAS = [dict(sfx="pipboy", en="Número " + n, vol=.80) for n in _NUM] + [dict(sfx="pipboy", en="Número uno", vol=.80)]
PISTAS += [dict(sfx="terminal", en=e, vol=1.0) for e in ("Nada de refugios", "En su terminal dejó escrito", "veinticinco grabaciones de humanos abducidos",
                                                         "Su dueño, Theodore Croup", "En la agenda de un jefe",
                                                         "Las fichas de los sujetos", "En los terminales")]
# R17: lo que la voz dice que se OYE suena solo, con la voz callada (pausas de _pausa.py, 15-dic)
PISTAS += [dict(sfx="s_endicott", en="entre descargas eléctricas|fin", vol=1.0, voz=True),
           dict(sfx="s_susurros", en="en otro lugar de esta lista|fin", vol=1.0, voz=True)]
