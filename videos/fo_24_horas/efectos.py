# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Fallout: los primeros 100 DÍAS después de la GUERRA» (SECUENCIA YT, Radio Yermo, 17-dic-2026).
REGLA DE ORO (tes_secretos_40) + receta del canal: kit Pip-Boy `nucleo/mg_fo.py` con 4 animaciones NUEVAS (R48, 17-dic):
`F.reloj_dias` (RELOJ DEL YERMO: el día rueda y la aguja corre por la regla de 100 días; abre cada capítulo = hilo conductor),
`F.defcon` (tablero DEFCON 5→1 con el registro militar minuto a minuto y «FUERA DE LÍNEA» en rojo), `F.sucesion` (orden de
sucesión del búnker: cargos tachados hasta Eckhart, sello TOMA EL MANDO) y `F.carrera` (agua contra radiación en la cueva de
Randall, con el día en que sale). Además 6 capas NUEVAS del Kit Atlas (destellos_horizonte, onda_sombra, lluvia_viento,
sombra_nuclear, linternas, geiger). Tomas de mapa = Kit ATLAS 3D (atlas/tomas.py → atlas/final/<n>.mp4 con el HUD); sin MG
encima de ellas. Revisión: «fx --seco» y «fx hoja» con FAB_FX_FINAL=1, siempre por turno.py.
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
_CJ = os.path.join(_PEG, "_caras.json")
_CARAS = json.load(open(_CJ, encoding="utf-8")) if os.path.exists(_CJ) else {}
AGUA = (120, 200, 255)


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
    """Tarjeta del comentario (R18/R50/R74): el id va junto al nombre que lee la voz (guion.py, cabecera)."""
    return dict(tipo="mg", fn=F.pegatina(P("com_" + id_com), None, 760, giro=giro), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina com_" + id_com, ver=1.0)


def mg(fn, de, a, marcas, nombre, x=.5, y=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def mg_en(fn, en, dur, nombre, x=.5, y=.5, marcas=None):
    d = dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)
    if marcas:
        d["marcas"] = list(marcas)
    return d


def reloj(en, dia, titulo, sub=None, de=None, hora=None, dur=3.6, y=.24):
    """Apertura de capítulo: el RELOJ DEL YERMO avanza del día anterior al de este capítulo."""
    return mg_en(F.reloj_dias(dia, titulo, sub, de=dia if de is None else de, hora=hora), en, dur, f"reloj día {dia}", y=y)


def ob(en, texto, sub=None, hecho=False, dur=3.6, x=.70, y=.20, marca=1.4):
    fn = F.objetivo(texto, sub, hecho=hecho)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG objetivo " + texto, ver=1.0,
                **({"marcas": [(en, marca)]} if hecho else {}))


def av(en, texto, sub=None, icono=None, dur=3.2, x=.70, y=.13):
    return mg_en(F.aviso(texto, sub, icono=icono), en, dur, "aviso " + texto, x=x, y=y)


def cont(en, valor, unidad, titulo, desde=0, dur=3.4, x=.76, y=.30):
    return mg_en(F.contador(valor, unidad, titulo, desde=desde), en, dur, "contador " + titulo, x=x, y=y)


def term(en, lineas, dur=5.0, titulo="ROBCO INDUSTRIES (TM) TERMLINK", y=.74, x=.5):
    return mg_en(F.terminal(lineas, titulo), en, dur, "terminal " + lineas[0], x=x, y=y)


def holo(en, titulo, lineas, autor=None, dur=6.0, y=.76, x=.5):
    return mg_en(F.holocinta(titulo, lineas, autor), en, dur, "holocinta " + titulo, x=x, y=y)


FX = [
    # ================= GANCHO (intro_1..3 = toma Atlas T1, sin MG encima)
    av("Buenos días, Yermo", "RADIO YERMO · EN EL AIRE", "Hoy: el reloj del fin del mundo", icono="rad", dur=3.6),
    reloj("Hoy ponemos el reloj en cero", 0, "Los primeros 100 días", "Contados por los que estaban ahí", dur=5.2, y=.26),
    term("Casi todo sale de terminales", ["> FUENTES: TERMINALES, HOLOCINTAS, DIARIOS", "> FALLOUT 1 · 3 · NEW VEGAS · 4 · 76",
                                          "> DÍAS CUBIERTOS: 0 → 99"], dur=4.6, titulo="RADIO YERMO · ARCHIVO", y=.74),
    pv("después de la Gran Guerra", "i_granguerra", "La Gran Guerra", dur=3.2, x=.82, y=.58, tam=380),

    # ================= CAP. 1 · MINUTO CERO (c1_5..c1_9 = T2 y T3)
    reloj("Capítulo uno", 0, "Minuto cero", "23 de octubre de 2077", hora="09:42"),
    pv("en una instalación secreta de Boston", "c1_switchboard", "The Switchboard", dur=3.0, x=.84, y=.34, tam=340),
    term("hay una terminal militar", ["> INSTALACIÓN SECRETA · BOSTON", "> REGISTRO: 23-OCT-2077", "> MINUTO A MINUTO"],
         dur=4.4, titulo="TERMINAL MILITAR", y=.72),
    mg(F.defcon([("00:15", None, "Flota del Pacífico: 3 objetos sumergidos sin identificar · California"),
                 ("03:30", 3, "Aviones a gran altura sobre el estrecho de Bering: ¿chinos?"),
                 ("09:13", 2, "4 lanzamientos probables"),
                 ("09:17", 1, "Misiles en el aire"),
                 ("09:26", None, "La Casa Blanca autoriza la respuesta"),
                 ("09:42", None, "Primer impacto confirmado")], fallo="FUERA DE LÍNEA"),
       "Pasada la medianoche", ("fuera de línea|fin", .6),
       ["Pasada la medianoche", "A las tres y media", "A las nueve y trece", "Cuatro minutos después", "A las nueve y veintiséis",
        "A las nueve y cuarenta y dos", "a las nueve y cuarenta y siete"], "tablero DEFCON", y=.46),
    com("BloodPoP nos escribió", "Ugy7bhEqyk9c3dXL-T14AaABAg", dur=8.0),
    av("Y si un día oyes sirenas", "Consejo de la radio", "Quédate adentro", dur=4.0),
    cont("Cinco minutos", 5, "MIN", "La mañana más larga", dur=3.4),

    # ================= CAP. 2 · LA PRIMERA HORA (c2_2..c2_7 = T4 y T6)
    reloj("Capítulo dos", 0, "La primera hora", "Washington D. C.", hora="10:42"),
    av("un aviso", "AVISO RECIBIDO", "California ya no estaba", icono="rad", dur=3.6),
    pv("En Washington", "c2_washington", "Washington", dur=3.0, x=.82, y=.58, tam=380),
    cam("Lo cuenta Carol", "c2_carol", "Carol", dur=4.0, x=.16, y=.64),
    holo("Su caja negra dice", "CAJA NEGRA · MARINA", ["«Estoy ciego aquí afuera».", "SIN COMBUSTIBLE · SIN VISIBILIDAD"],
         "Piloto de la Marina · Point Lookout", dur=5.6),

    # ================= CAP. 3 · LA PRIMERA SEMANA (c3_2..c3_5 = T5)
    reloj("Capítulo tres", 7, "La primera semana", "Boston", de=0),
    holo("alguien escribió algo así", "MAHKRA · EMPACADORA DE PESCADO", ["«Todos oyen las sirenas, ¿verdad?»",
                                                                        "«No nos dejan salir».", "«Dave, si subes, tráeme una Nuka-Cola»."],
         "Terminal del puerto", dur=8.0),
    rel("la Mahkra", "c3_mahkra", "Mahkra Fishpacking", "Empacadora del puerto", dur=3.0, x=.78, y=.36, tam=440),
    pv("tráeme una Nuka-Cola", "c3_nukacola", "Nuka-Cola", dur=3.0, x=.84, y=.34, tam=320),
    rel("en la casa Cabot", "c3_cabot", "Casa Cabot", "Día 2", dur=3.4, x=.78, y=.50),
    cam("La hija, Emogene", "c3_emogene", "Emogene Cabot", dur=4.0, x=.16, y=.64),
    rel("los socios más ricos de Boston", "c3_boylston", "Club Boylston", "Día 7 · el brindis", dur=4.2, x=.76, y=.50),
    pv("Y en Nuka-World", "c3_nukaworld", "Nuka-World", dur=3.0, x=.18, y=.60, tam=380),
    pv("Kiddie Kingdom", "c3_kiddie", "Kiddie Kingdom", dur=3.6, x=.82, y=.60, tam=380),
    com("Darkestein quiere un mod", "UgxPEyzyDmZxWMFEyXl4AaABAg", dur=8.0),

    # ================= CAP. 4 · EL BÚNKER DEL WHITESPRING
    reloj("Capítulo cuatro", 7, "El búnker del Whitespring", "Los Apalaches", de=0),
    pv("En los Apalaches, bajo el hotel", "c4_apalaches", "Los Apalaches", dur=2.4, x=.18, y=.62, tam=360),
    rel("bajo el hotel Whitespring", "c4_whitespring", "Hotel Whitespring", "Y el búnker de abajo", dur=3.2, x=.78, y=.52),
    rel("reprogramó a los robots", "c4_bunker", "El Whitespring, sellado", "Los robots solo obedecen al subgerente", dur=4.4, x=.76, y=.50),
    mg(F.sucesion([("", "PRESIDENTE DE LA CÁMARA", "NUNCA LLEGÓ"), ("", "SECRETARIO DEL INTERIOR", "MURIÓ EN LA ENFERMERÍA"),
                   ("", "SECRETARIO DEL TESORO", "")], 2, sello="RECIBE EL MANDO"),
       "El presidente de la Cámara", ("al secretario del Tesoro|fin", .8),
       ["nunca llegó", "murió en la enfermería", "pasó al secretario del Tesoro"], "orden de sucesión (1)", y=.44),
    rel("el Enclave les agradece", "c4_enclave", "El Enclave", "Día 2 · la lista", dur=3.6, x=.78, y=.50),
    pv("a Raven Rock", "c4_ravenrock", "Raven Rock", dur=3.0, x=.16, y=.36, tam=340),
    pv("la plataforma Poseidon", "c4_poseidon", "Plataforma Poseidon", dur=3.0, x=.84, y=.36, tam=340),
    mg(F.sucesion([("DÍA 7", "SECRETARIO DEL TESORO", "MURIÓ · RADIACIÓN"), ("SEGÚN LAS REGLAS DE SUCESIÓN", "THOMAS ECKHART", "")], 1),
       "Al séptimo día murió el secretario", ("se deshizo de los que se oponían|fin", .4),
       ["al parecer por radiación", "Thomas Eckhart tomó el mando"], "orden de sucesión (2)", y=.40),
    cam("Un tal Thomas Eckhart", "c4_eckhart", "Thomas Eckhart", dur=4.0, x=.86, y=.80),
    term("mandaron el código cifrado", ["> TRANSMITIENDO CÓDIGO CIFRADO…", "> RAVEN ROCK ......... SIN RESPUESTA",
                                        "> PLATAFORMA POSEIDON .. SIN RESPUESTA", "> 48 HORAS · 0 RESPUESTAS"],
         dur=6.0, titulo="BÚNKER DEL WHITESPRING · COMUNICACIONES", y=.72),
    com("Lil nos contó", "UgxajOdWW02WuApMJHZ4AaABAg", dur=8.0),

    # ================= CAP. 5 · EL ÉXODO DE MAXSON
    reloj("Capítulo cinco", 4, "El éxodo de Maxson", "California", de=0),
    rel("en la base militar Mariposa", "c5_mariposa", "Base Mariposa", "California · 2077", dur=3.2, x=.78, y=.50),
    cam("el capitán Roger Maxson", "c5_maxson", "Roger Maxson", dur=4.0, x=.16, y=.64),
    pv("salió con servoarmadura", "c3_servo", "Servoarmadura", dur=3.4, x=.82, y=.56, tam=400),
    pv("en Lost Hills", "c5_losthills", "Lost Hills", dur=2.6, x=.18, y=.60, tam=360),
    rel("Ahí nacería la Hermandad", "c5_hermandad", "Hermandad del Acero", "Día 4 · el éxodo", dur=3.6, x=.78, y=.50),
    pv("los laboratorios de West Tek", "c5_westtek", "West Tek", dur=2.6, x=.18, y=.36, tam=320),
    pv("en el Resplandor", "c5_glow", "El Resplandor", dur=2.6, x=.82, y=.36, tam=320),
    pv("toda la medicina antirradiación", "c5_radaway", "Rad-Away", dur=3.0, x=.82, y=.40, tam=320),
    holo("El día de las bombas escribió", "DIARIO DEL CAPITÁN MAXSON", ["«No puedo creer que al fin lo hicieron».",
                                                                "«…cuando perdimos todo contacto»."], "Base Mariposa · día 0", dur=6.4),
    holo("Y escribió: Dios mío", "DIARIO DEL CAPITÁN MAXSON", ["«Dios mío, ¿en qué me he convertido?»"], "Base Mariposa · día 3", dur=4.6),
    holo("Su disco dice", "DISCO DE LOS DESERTORES · WEST TEK", ["«Llegamos tras veinte días de infierno»."], "El Resplandor", dur=5.0),
    com("Gatobosshunter nos corrigió", "Ugz5mRTdVEclLNNcoAp4AaABAg", dur=9.0),
    rel("el casco dice Prydwen", "c5_prydwen", "La Prydwen", "Temporada 1", dur=3.6, x=.78, y=.52),

    # ================= CAP. 6 · LA CUEVA DE ZION (c6_1..c6_6 = T7)
    reloj("Capítulo seis", 10, "La cueva de Zion", "Utah", de=4),
    pv("un soldado contando su agua", "c6_cueva", "Fallen Rock Cave", dur=3.4, x=.82, y=.58, tam=380),

    # ================= CAP. 7 · EL REFUGIO QUE NO SABÍA
    reloj("Capítulo siete", 10, "El refugio que no sabía", "Universidad Vault-Tec", de=10),
    rel("Vault-Tec tenía una universidad", "c7_vtu", "Vault-Tec University", "Fallout 76", dur=3.6, x=.78, y=.50),
    term("solo quedaban dos días de raciones", ["> DÍA 3: 1 MORADOR · INFARTO", "> CAUSA: PASTA EXPERIMENTAL", "> DÍA 6: RACIONES NORMALES = 2 DÍAS"],
         dur=5.0, titulo="REFUGIO DE SIMULACIÓN · REGISTRO DEL SUPERVISOR", y=.72),
    av("pidió ayuda afuera", "SOLICITUD DE AYUDA", "Nadie contestó", dur=3.4),
    rel("frente a las cerraduras con temporizador", "c7_simulacion", "El refugio de simulación", "Día 10", dur=3.6, x=.76, y=.50),

    # ================= CAP. 8 · EL RANCHO HIDALGO
    reloj("Capítulo ocho", 10, "El rancho Hidalgo", "México", de=10),
    cam("el mecánico necrófago Raul", "c8_raul", "Raul Tejada", dur=4.0, x=.16, y=.64),
    av("Solo escaparon él y su hermanita", "RANCHO HIDALGO", "Sobrevivieron: Raul y Rafaela", dur=3.6),
    rel("un traje de vaquero", "c8_traje", "El traje de vaquero", "El fantasma vaquero", dur=3.8, x=.78, y=.50),
    com("Gabriel nos escribió", "Ugw5Jz8EGWQPGocvQJl4AaABAg", dur=9.0),

    # ================= CAP. 9 · LOS NIÑOS DE LAMPLIGHT
    reloj("Capítulo nueve", 30, "Los niños de Lamplight", "Cavernas de Lamplight", de=10),
    rel("En las cavernas de Lamplight", "c9_lamplight", "Cavernas de Lamplight", "Día 4", dur=3.2, x=.78, y=.50),
    holo("llamado Jason escribió", "DIARIO DE JASON · 10 AÑOS", ["«Hace un mes vino una guerra grande».",
                                                                            "«Ahora solo quedamos los niños».", "«Voy a intentarlo yo»."],
         "Little Lamplight · día 30", dur=9.0),
    rel("la del Refugio ochenta y siete", "c9_vault87", "Refugio 87", "La puerta que no se abrió", dur=4.0, x=.78, y=.50),

    # ================= CAP. 10 · LOS GEMELOS DE REEB
    reloj("Capítulo diez", 50, "Los gemelos de Reeb", "Commonwealth", de=30),
    rel("En el puerto de Reeb", "c10_reeb", "Puerto Reeb", "Día 10", dur=3.4, x=.78, y=.50),
    holo("El doce de diciembre, Eugene escribió", "TERMINAL DE EUGENE", ["«Malcolm sorbió su café por última vez».",
                                                                       "«Sorpresa de cumpleaños: el robot de seguridad»."],
         "Puerto Reeb · 12-dic", dur=7.0),
    holo("El diecisiete, Malcolm escribió", "TERMINAL DE MALCOLM", ["«Mañana es nuestro cumpleaños».",
                                                                   "«Yo se la voy a enterrar en la espalda»."], "Puerto Reeb · 17-dic", dur=7.0),
    av("El dieciocho cumplieron años", "18 DE DICIEMBRE", "Dos trampas · dos muertos", dur=3.6),

    # ================= CAP. 11 · NAVIDAD BAJO TIERRA
    reloj("Capítulo once", 63, "Navidad bajo tierra", "25 de diciembre de 2077", de=50),
    rel("En el Refugio ciento once", "c11_vault111", "Refugio 111", "Navidad 2077", dur=3.2, x=.78, y=.50),
    pv("un pastelito Fancy Lads", "c11_fancylads_rec", "Fancy Lads", dur=3.2, x=.18, y=.60, tam=360),
    pv("Justo arriba de ese refugio", "c11_sanctuary", "Sanctuary", dur=2.8, x=.82, y=.58, tam=380),
    pv("en la gasolinera de al lado", "c11_redrocket", "Red Rocket", dur=3.0, x=.82, y=.58, tam=380),
    com("Atajate convirtió Sanctuary", "UgzVbw3jT5tJtD4N70N4AaABAg", dur=8.0),
    com("Hyugadani tenía entendido", "UgzLUr-5z2P0hU5Odwl4AaABAg", dur=9.0),
    av("Ningún juego cuenta cómo terminaron", "REFUGIOS 68 Y 69", "999 + 1 · ningún juego los enseña", dur=5.0),
    pv("De esos dos refugios", "c11_vault69", "Refugio 69", dur=3.6, x=.82, y=.62, tam=380),
    pv("le entregaban las corcholatas", "c11_corcholatas_rec", "Corcholatas", dur=3.4, x=.82, y=.58, tam=340),
    com("Diefem nos contó", "UgzhHtMcNS_QVP3j37J4AaABAg", dur=8.0),
    pv("paga todo con agua purificada", "c11_agua_rec", "Agua purificada", dur=3.4, x=.84, y=.62, tam=340),
    cam("el Enclave de Eckhart", "c11_eckhart", "El Enclave de Eckhart", dur=4.0, x=.16, y=.64),

    # ================= CAP. 12 · AÑO NUEVO, MONSTRUOS NUEVOS
    reloj("Capítulo doce", 72, "Año nuevo, monstruos nuevos", "3 de enero de 2078", de=63),
    term("lanzó un informe especial", ["> INFORME ESPECIAL · 03-ENE-2078 10:42", "> SUJETO AM-52: CONTENCIÓN ROTA",
                                       "> EXTREMADAMENTE PELIGROSO", "> MATAR O RECAPTURAR"], dur=6.0, titulo="WEST TEK · INVESTIGACIÓN", y=.72),
    rel("Era el snallygaster", "c12_snallygaster", "Snallygaster", "Sujeto AM-52", dur=3.8, x=.78, y=.46),
    av("Los niños, una democracia", "LITTLE LAMPLIGHT", "Sin adultos · alcalde por votación", dur=4.0),
    rel("que hoy se llama Little Lamplight", "c12_littlelamplight", "Little Lamplight", "Día 95", dur=4.0, x=.78, y=.50),
    av("Votaron en secreto", "ELECCIÓN EN LITTLE LAMPLIGHT", "Primer alcalde: Jason", dur=4.4),

    # ================= SUSCRIPCIÓN
    cont("dos mil doscientos oyentes", 2200, "OYENTES", "Radio Yermo", desde=2000, dur=3.6),
    com("Miguel Ángel lo dijo", "Ugz6nbIrRUT_Z39ggwp4AaABAg", dur=8.0),

    # ================= CIERRE · DÍA 99
    reloj("Volvamos a Zion", 70, "Dos meses en la cueva", "1 de enero de 2078", de=63),
    pv("Volvamos a Zion", "f_zion", "Zion", dur=3.0, x=.84, y=.62, tam=360),
    mg(F.carrera((70, 100), [("AGUA", AGUA, [(70, .55), (78, .42), (86, .28), (94, .14), (99, .06)]),
                             ("RADIACIÓN", F.ROJO, [(70, .95), (78, .93), (80, .52), (86, .45), (96, .30), (97, .18), (99, .15)])],
                 cruce=(97, "SALE · DÍA 97")),
       "Le quedaba agua", ("con medicina antirradiación|fin", .3), ["Le quedaba agua", "la radiación bajó", "El veintiocho"],
       "carrera agua contra radiación", y=.46),
    reloj("Y el treinta de enero", 99, "«No hay nada vivo allá afuera»", "30 de enero de 2078", de=97, dur=5.6),
    av("Una nieve que brillaba verde", "DÍA 15 · ZION", "Nieve radiactiva", icono="rad", dur=4.0),
    pv("una Hermandad naciendo en un búnker", "c5_losthills", "Lost Hills", dur=3.0, x=.82, y=.58, tam=360),
    pv("como el Refugio ochenta y siete", "f_vault87", "Refugio 87", dur=3.4, x=.82, y=.58, tam=380),
    av("en Crónicas de Tamriel", "CRÓNICAS DE TAMRIEL", "Lo que Skyrim no te dice", dur=4.0),
]

# ---------------------------------------------------------------- TOMAS 3D del Kit Atlas (atlas/final/<n>.mp4 = render + HUD)
_LUGARES = {
    "T1": "Utah, carretera 77 y Zion: camión de Randall y el auto de los ancianos se apagan con el pulso → 12 destellos en el horizonte → Randall a pie hasta la cueva de Roca Caída",
    "T2": "Black Mountain: terminal del personal, 8 lanzamientos y el primer impacto → onda de sombra → diorama de la montaña",
    "T3": "Nellis: cazas y bombarderos que despegan → misiles sobre Nellis y Clark Field → el Strip derriba ojivas y la gente celebra → lluvia radiactiva con el viento",
    "T4": "Washington: refugio y la familia de Carol → sombra nuclear del padre → Fort Bannister (cráter) → Germantown (literas)",
    "T5": "Boston: Fenway tachado = Diamond City → aviones que caen, vuelo 1665 y la luz del norte → vertibird sobre el Museo de la Libertad → tumbas y el sargento rumbo a Boston",
    "T6": "Little Lamplight: 82 linternas → el maestro y las nubes → Point Lookout: el avión sin combustible y la caja negra",
    "T7": "Zion: Randall a pie, la carta → el auto de los ancianos → la cueva de los geólogos, lluvia negra, Geiger y el círculo letal → los Caballos Muertos",
}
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
PISTAS = [dict(sfx="pipboy", en="Capítulo " + n, vol=.80) for n in ("uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho",
                                                                    "nueve", "diez", "once", "doce")]
PISTAS += [dict(sfx="terminal", en=e, vol=1.0) for e in ("hay una terminal militar", "mandaron el código cifrado", "lanzó un informe especial",
                                                          "Casi todo sale de terminales")]

# §R17 (17-dic): la voz nombra las sirenas de Boston → se oyen (sirena antiaérea de defensa civil de los 50, lejana, debajo de la voz)
SFX = {"sirena": ("1950s civil defense air raid siren wailing over a distant city, slow rise and fall, outdoor, no music", 7)}
PISTAS += [dict(sfx="sirena", en="casi nadie hizo caso a las sirenas", vol=.45, sale=1.5),
           dict(sfx="sirena", en="si oyes sirenas, no salgas", vol=.30, sale=1.5)]
