# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «20 cosas que NUNCA debes hacer en Fallout» (SECUENCIA YT, Radio Yermo, 6-ene-2027).
Kit Pip-Boy `nucleo/mg_fo.py` + 6 animaciones NUEVAS (R48) de `nucleo/mg_fo_nunca.py`: `medidor` (p17), `llavero` (p15), `diario` (p8),
`urna` (p7), `dial` (p6) y `nucleos` (p3); datos en mg_datos.py. Tomas de mapa = Kit ATLAS 3D (atlas/final); `NV` = capa de p20, p18, p16,
p14, p12 y p10 que se quita sola donde una toma la cubre; `FX` = lo que va siempre. Fuentes: dossier.md. FO3 y FO4 = contado por
nosotros (sin cita oficial); New Vegas sí lleva texto oficial. «fx --seco» libre; «fx hoja» en turno.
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


_ZOOM = dict(p20_max=1.6, p18_dhatri=1.6, p17_scarlett=1.6, p17_vadim=1.6, p1_dean=1.7, p6_agatha=1.7, p16_ricky=3.0, p1_sinclair=1.7, p3_dara=2.0, jack_cabot=1.7)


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
    zoom = _ZOOM.get(slug, zoom)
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


def puesto(en, n, titulo, sub, dur=3.4, y=.20):
    return mg_en(F.puesto(n, titulo, sub, 20, cab="NUNCA LO HAGAS"), en, dur, f"puesto {n}", y=y)


def av(en, texto, sub=None, icono=None, dur=3.2, x=.70, y=.13):
    return mg_en(N.con_placa(F.aviso(texto, sub, icono=icono)), en, dur, "aviso " + texto, x=x, y=y)


def cont(en, valor, unidad, titulo, desde=0, dur=3.4, x=.76, y=.30):
    return mg_en(F.contador(valor, unidad, titulo, desde=desde), en, dur, "contador " + titulo, x=x, y=y)


def cons(en, lineas, dur=5.6, cab=None, sello="SOLO CONSOLA", marcas=None):
    return mg_en(F.consola(lineas, sello=sello, cab=cab), en, dur, "consola " + lineas[0][0], y=.17, marcas=marcas)


def fic(en, nombre, filas, texto=None, cab="EXPEDIENTE", dur=4.6, x=.74, y=.46, marcas=None):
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
    if m == "polaroid" and len(titulo) > 17: m = "monitor" if False else "cristal"   # la letra a mano de un título largo no se lee
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, marco=m, entrada=_FE[i % len(_FE)], estancia=_FS[i % len(_FS)], salida="funde")
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def nueva(en, cual, marcas, dur, x=.5, y=.5):
    return mg_en(MD.CASOS[cual](), en, dur, "NUEVA " + cual, x=x, y=y, marcas=marcas)


NV = [
    # ================= 20 · REÍRTE DE LA PISTOLA DE JUGUETE
    cam("un niño llamado Max", "p20_max", "Max", dur=3.6, x=.18, y=.57, tam=390),
    rel("No es de juguete", "p20_pistola", "Euclid's C-Finder", "Apunta un láser del cielo", dur=4.0),
    foto("HELIOS One", "p20_helios", "HELIOS ONE", dur=3.6, x=.26, tam=640),
    # ================= 18 · APUNTAR A LA CABEZA
    cam("el comandante Dhatri", "p18_dhatri", "Comandante Dhatri", dur=3.6, x=.18, y=.57, tam=390),
    cam("Violet, el conductor Nephi", "p18_violet", "Violet", dur=3.0, x=.82, y=.57, tam=380),
    cont("Cabeza reconocible", 250, "chapas", "CABEZA RECONOCIBLE", desde=0, dur=3.4, x=.76, y=.34),
    # ================= 16 · RICKY
    cam("Ahí está Ricky", "p16_ricky", "Ricky", dur=3.6, x=.18, y=.57, tam=390),
    foto("los Patas Blancas matan", "p16_zion", "ZION", dur=3.6, x=.74, tam=640),
    # ================= 14 · LA ESTRELLA
    rel("cincuenta chapas con una estrella", "p14_estrella", "Chapa con estrella", "Sunset Sarsaparilla", dur=4.0),
    foto("Festus, el vaquero robot", "p14_festus", "FESTUS", dur=3.6, x=.26, tam=640),
    rel("mil quinientas chapas", "p14_pew", "Pew Pew", "El premio", dur=4.0),
    # ================= 12 · TABITHA
    foto("Black Mountain", "p12_black", "BLACK MOUNTAIN", dur=3.4, x=.26, tam=640),
    cam("Las dos voces las hace Tabitha", "p12_tab", "Tabitha", dur=4.0, x=.82, y=.57, tam=400),
    foto("Rhonda existe", "p12_rhonda", "RHONDA", dur=3.6, x=.26, tam=620),
    # ================= 10 · MOBIUS
    foto("el doctor Mobius", "p10_mobius", "DOCTOR MOBIUS", dur=3.8, x=.74, tam=640),
    rel("El villano era el carcelero", "p10_escorpion", "Roboescorpión", "El guardia de la jaula", dur=4.0),
]

FX = [
    # ================= INTRO
    cam("El hombre que la puso", "p1_dean", "Dean Domino", dur=4.6, x=.82, y=.56, tam=420),
    av("hasta te da experiencia", "GANASTE EXPERIENCIA", "Por hablar bonito", "ok", dur=3.0, x=.30),
    foto("uno de los dos no sale del teatro", "p1_teatro", "EL TEATRO", dur=3.0, x=.30, tam=680),
    mg_en(F.contador(20, "errores", "QUE PARECEN BUENA IDEA"), "Estos son veinte", 4.4, "contador veinte errores", x=.5, y=.40),
    # ================= PUESTOS
    puesto("Número veinte. Reírte", 20, "Reírte de la pistola de juguete", "New Vegas · Freeside", dur=3.0),
    puesto("Número diecinueve", 19, "Dispararle al guardia", "Fallout 3 · la Declaración"),
    puesto("Número dieciocho", 18, "Apuntarle a la cabeza", "New Vegas · los buscados", dur=3.0),
    puesto("Número diecisiete", 17, "Darle confianza al locutor", "Fallout 4 · Diamond City"),
    puesto("Número dieciséis", 16, "Destapar a Ricky", "New Vegas · rumbo a Zion", dur=3.0),
    puesto("Número quince", 15, "Cobrarle a Crowley por cabeza", "Fallout 3 · Underworld"),
    puesto("Número catorce", 14, "Juntar las cincuenta estrellas", "New Vegas · Sunset Sarsaparilla", dur=3.0),
    puesto("Número trece", 13, "Vender el huevo", "Fallout 4 · Salem", dur=3.2),
    puesto("Número doce", 12, "Callar la radio de la montaña", "New Vegas · Black Mountain", dur=3.0),
    puesto("Número once", 11, "Avisarle al sheriff y quedarte mirando", "Fallout 3 · Megatón"),
    puesto("Número diez", 10, "Ir por el villano", "New Vegas · Old World Blues", dur=3.0),
    puesto("Número nueve", 9, "Darle un buen consejo a Verónica", "New Vegas · Hermandad del Acero"),
    puesto("Número ocho", 8, "Molestar al cisne", "Fallout 4 · Boston"),
    puesto("Número siete", 7, "Llevarle la democracia a Dave", "Fallout 3 · la República de Dave"),
    puesto("Número seis", 6, "Vender el violín de Agatha", "Fallout 3 · el Stradivarius"),
    puesto("Número cinco", 5, "Matar al mago", "Fallout 4 · Nuka-World", dur=3.0),
    puesto("Número cuatro", 4, "Olvidarte de la cinta", "Fallout 3 · el Statesman", dur=3.0),
    puesto("Número tres. Poner", 3, "Poner el cuarto núcleo", "Fallout 4 · los Hubologistas"),
    puesto("Número dos. Irte", 2, "Irte sin revisar la oficina", "Fallout 4 · The Slog"),
    puesto("Número uno. Ganarle", 1, "Ganarle la discusión a Dean Domino", "New Vegas · Dead Money"),
    # ================= 19 · EL GUARDIA DE LA DECLARACIÓN
    cam("Abraham Washington", "p19_abraham", "Abraham Washington", dur=4.0, x=.82, y=.57, tam=400),
    foto("debajo de los Archivos Nacionales", "p19_archivos", "ARCHIVOS NACIONALES", dur=3.6, x=.27, tam=660),
    foto("Cree que es Button Gwinnett", "p19_robot", "«BUTTON GWINNETT»", dur=5.0, x=.75, tam=680),
    rel("tú eres Thomas Jefferson", "p19_peluca", "Peluca", "Muy buen disfraz, señor", dur=5.0, x=.27),
    mg_en(F.objetivo("Entregar la Declaración original", "O una copia: paga igual", cab="MISIÓN"), "él mismo te hace una copia", 4.6, "objetivo copia falsa", x=.32, y=.24),
    cont("cuatrocientas chapas", 400, "chapas", "ORIGINAL O COPIA", dur=2.2, x=.74, y=.36),
    foto("El documento más importante", "p19_dentro", "EL BÚNKER", dur=4.0, x=.27, tam=660),
    # ================= 17 · TRAVIS
    foto("En la radio de Diamond City", "p17_radio", "RADIO DIAMOND CITY", dur=3.0, x=.27, tam=640),
    cam("que tartamudea", "p17_travis", "Travis", dur=4.6, x=.82, y=.57, tam=420),
    nueva("Un día le habla", "medidor", ["si me están escuchando", "Por favor, no me maten|fin"], 9.4, x=.5, y=.52),
    cam("El cantinero te propone", "p17_vadim", "Vadim", dur=3.4, x=.18, y=.57, tam=390),
    av("Una pelea arreglada", "PLAN PARA TRAVIS", "Una pelea, una cita, un rescate", dur=4.0),
    mg_en(F.antes_despues("TRAVIS", ["Tartamudea", "Pide perdón"], ["Voz de galán", "Para siempre"], cab_a="ANTES", cab_d="DESPUÉS DE TI"), "Travis vuelve al micrófono", 4.7, "Travis antes y después", y=.72, marcas=["voz de galán", "para siempre"]),
    foto("un niño que vendía agua", "p17_sheng", "SHENG", dur=2.3, x=.27, tam=600),
    av("Él está contento", "TRAVIS, MÁS SEGURO", "Y el de antes, perdido", dur=4.4),
    com("Adrian escribió", "UgzdBk4hnqJouQkJxet4AaABAg", dur=8.6, x=.66, y=.30),
    cam("a mí nadie me ha conseguido", "p17_scarlett", "Scarlett", dur=3.2, x=.18, y=.57, tam=380),
    # ================= 15 · CROWLEY
    cam("el señor Crowley te da", "p15_crowley", "Señor Crowley", dur=5.0, x=.82, y=.57, tam=420),
    cont("cien chapas por cada tiro", 100, "chapas", "POR TIRO EN LA CABEZA", dur=3.2, x=.28, y=.36),
    nueva("De los cuatro, solo uno", "llavero", ["Tenpenny, el de la torre", "Los otros tres tienen", "una llave cada uno", "Y Crowley lo que quiere", "son las llaves"], 11.4, y=.44),
    foto("Abren un fuerte", "p15_fuerte", "FORT CONSTANTINE", dur=3.0, x=.27, tam=640),
    foto("una servoarmadura de antes", "p15_t51", "T-51b", dur=3.4, x=.75, tam=600),
    cam("se llama Dave", "p15_dave", "Dave", dur=4.4, x=.18, y=.57, tam=400),
    com("Gaspar nos saluda", "UgwoV-xERVPbzScV2ph4AaABAg", dur=8.4, x=.66, y=.30),
    cam("Gaspar, tú presentas", "p15_roy", "Roy Phillips", dur=4.0, x=.18, y=.57, tam=390),
    cont("cobraste trescientas chapas", 300, "chapas", "TRES INOCENTES", dur=4.4, x=.72, y=.36),
    # ================= 13 · EL HUEVO
    foto("Museo de Brujería de Salem", "p13_museo", "MUSEO DE BRUJERÍA", dur=4.0, x=.27, tam=660),
    av("Les habían pagado por robar", "CONTRATO", "Robar un nido de sanguinario", dur=4.0),
    mg_en(F.holocinta("La última grabación", ["Hola, mamá.", "¿Buscabas esto?"], "EL SARGENTO"), "Lo último que grabó", 6.0, "holocinta sargento", y=.5, marcas=["Hola, mamá", "Buscabas esto"]),
    rel("Queda un huevo entero", "p13_huevo", "Huevo de sanguinario", "Uno, sin romper", dur=3.6, x=.27),
    foto("Es un robot mayordomo", "p13_wellingham", "WELLINGHAM", dur=3.4, x=.75, tam=620),
    mg_en(F.ramas("EL HUEVO", [("VENDERLO", "Desayuno del mayordomo", P("p13_wellingham"), False), ("DEVOLVERLO", "No te ataca", P("p13_huevo"), True)], cab="DECISIÓN"), "O caminas hasta el nido", 10.4, "ramas huevo", y=.52, marcas=["O caminas hasta", "Dejas el huevo en su lugar"]),
    av("La criatura más peligrosa", "TE PERDONÓ", "Sanguinaria de la Commonwealth", dur=4.2),
    cam("ni siquiera te invita", "p13_wellingham", "Ni las gracias", dur=3.0, x=.82, y=.57, tam=380),
    # ================= 11 · EL SHERIFF
    foto("En la cantina de Megatón", "p11_megaton", "MEGATÓN", dur=2.6, x=.27, tam=640),
    cam("el señor Burke, te ofrece", "p11_burke", "Señor Burke", dur=4.2, x=.82, y=.57, tam=410),
    cam("Vas con el sheriff", "p11_simms", "Lucas Simms", dur=4.0, x=.18, y=.57, tam=410),
    foto("Simms va a arrestarlo", "p11_duelo", "EN LA CANTINA", dur=5.4, x=.74, tam=700),
    cam("el sheriff tenía un hijo", "p11_harden", "Harden Simms", dur=6.6, x=.18, y=.57, tam=420),
    foto("si desarmas la bomba", "p11_bomba", "LA BOMBA", dur=3.6, x=.75, tam=640),
    av("Te paga el niño", "PAGA HARDEN SIMMS", "Lo que su papá te prometió", "ok", dur=4.2, x=.30),
    mg_en(F.terminal(["> EPÍLOGO SIN USAR", "20 años después", "*Otro sheriff Simms*", "Culpa a un forastero"], titulo="RADIO YERMO: LO QUE NO SALIÓ"), "Hay un epílogo escrito", 11.0, "terminal epílogo", y=.5, marcas=["Hay un epílogo", "Pasaron veinte años", "hay otro sheriff", "por culpa de un forastero"]),
    foto("te faltó acompañarlo", "p11_casa", "LA CASA DE LOS SIMMS", dur=2.6, x=.27, tam=620),
    # ================= 9 · VERÓNICA
    cam("Verónica es de la Hermandad", "p9_veronica", "Verónica", dur=4.6, x=.18, y=.57, tam=420),
    foto("encerrada en un búnker", "p9_bunker", "EL BÚNKER", dur=4.0, x=.75, tam=660),
    foto("los Seguidores del Apocalipsis", "p9_seguidores", "LOS SEGUIDORES", dur=4.0, x=.27, tam=640),
    av("Que vuelva mañana", "VUELVA MAÑANA", "Clínica de los Seguidores", dur=3.4),
    cam("Los paladines de la Hermandad", "p9_todd", "Paladín", dur=4.6, x=.82, y=.57, tam=400),
    av("Esos médicos no sabían", "NO SABÍAN NADA", "Solo le abrieron la puerta", dur=4.6, x=.30),
    mg_en(F.objetivo("Dejar la Hermandad", "Renuncia rechazada", cab="MISIÓN FALLIDA"), "Hay trabajos que no aceptan", 5.0, "objetivo renuncia", x=.68, y=.26),
    # ================= 8 · EL CISNE
    foto("En un parque de Boston", "p8_estanque", "EL ESTANQUE", dur=3.6, x=.27, tam=660),
    foto("y el cisne se levanta", "p8_sale", "EL CISNE", dur=5.6, x=.73, tam=720),
    nueva("Lo que se quedó sin leer", "diario", ["Lo que se quedó sin leer", "Al sexto día pregunta", "Se vuelve un genio", "su mente llegó al máximo", "yendo muy rápido|fin"], 30.4, x=.72, y=.52),
    foto("barría pisos en el Instituto", "p8_log1", "SU DIARIO", dur=4.8, x=.24, tam=600),
    foto("Pide entrar al equipo", "p8_log2", "SUS CUATRO PÁGINAS", dur=4.6, x=.24, tam=600),
    com("Danniv cuenta", "UgyomT8mFMvdQE7S7ch4AaABAg", dur=8.4, x=.34, y=.30),
    foto("Lo que ruge cuando te ataca", "p8_grita", "EDGAR SWANN", dur=5.4, x=.5, y=.5, tam=860),
    # ================= 7 · DAVE
    cam("Dave tiene una granja", "p15_dave", "Dave, presidente", dur=5.4, x=.18, y=.57, tam=420),
    foto("y la declaró país", "p7_dave", "REPÚBLICA DE DAVE", dur=4.6, x=.75, tam=600),
    nueva("Y las hacen", "urna", ["Con urna y todo", "Y siempre gana Dave", "saque sus papeletas"], 8.6, y=.53),
    av("anexar Old Olney", "NUEVA REPÚBLICA DE DAVE", "Población: Dave", dur=4.4, x=.68),
    foto("Old Olney está lleno", "p7_olney", "OLD OLNEY", dur=3.6, x=.73, tam=700),
    mg_en(F.ramas("DAVE SE VA CAMINANDO", [("LO ESCOLTAS", "Funda su país y te corre", None, True), ("VA SOLO", "Gobierno corto", None, False)], cab="POLÍTICA EXTERIOR"), "Si lo escoltas y llega vivo", 12.6, "ramas Dave", y=.5, marcas=["funda su país", "Si lo dejas ir solo"]),
    foto("En su caja fuerte quedó", "p7_capitolio", "EL CAPITOLIO", dur=4.6, x=.27, tam=660),
    # ================= 6 · AGATHA
    cam("Agatha es una anciana", "p6_agatha", "Agatha", dur=4.6, x=.18, y=.57, tam=420),
    rel("Un Stradivarius", "p6_violin", "El Soil Stradivarius", "Refugio 92", dur=4.8, x=.75),
    cam("el mismo coleccionista", "p19_abraham", "El coleccionista", dur=2.8, x=.82, y=.57, tam=390),
    cont("doscientas chapas por él", 200, "chapas", "OFERTA POR EL VIOLÍN", dur=3.2, x=.28, y=.36),
    cam("Tú sabías lo que significaba", "p6_agatha", "Agatha", dur=6.0, x=.18, y=.57, tam=430),
    av("te echa de su casa", "AGATHA YA NO TE RECIBE", None, dur=1.9),
    nueva("Si se lo entregas, desde", "dial", ["Si se lo entregas", "una estación más"], 10.4, y=.5),
    com("Quema Ruedas nos escucha", "Ugyfkl7SDKQk9vART-p4AaABAg", dur=8.6, x=.34, y=.30),
    foto("Eso costaba apagar", "p6_refugio", "REFUGIO 92", dur=4.6, x=.73, tam=660),
    # ================= SUSCRIPCIÓN
    cam("liberas a Lorenzo Cabot", "s_lorenzo", "Lorenzo Cabot", dur=3.6, x=.18, y=.57, tam=410),
    com("Thor contesta", "Ugx_OTnNCgsV7vfmcI54AaABAg", dur=9.4, x=.66, y=.30),
    cam("La esposa, la hija", "wilhelmina", "La esposa", dur=4.6, x=.16, y=.56, tam=330),
    cam("la hija y el hijo", "s_emogene", "La hija", dur=4.2, x=.38, y=.56, tam=330),
    cam("y el hijo, a cambio", "jack_cabot", "El hijo", dur=3.8, x=.62, y=.56, tam=330),
    rel("de un frasquito", "s_suero", "Un frasquito", None, dur=3.4, x=.85, y=.54, tam=360),
    av("suscríbete. Aquí no", "RADIO YERMO", "Suscríbete", "ok", dur=3.8, x=.5),
    # ================= 5 · OSWALD
    foto("El parque de los niños", "p5_parque", "EL REINO DE LOS NIÑOS", dur=4.4, x=.27, tam=660),
    cam("Oswald el Extravagante", "p5_oswald", "Oswald", dur=3.6, x=.82, y=.57, tam=420),
    foto("Eran sus compañeros", "p5_ghoul", "EL ELENCO", dur=4.6, x=.27, tam=640),
    cam("Y se quedó a cuidarlos", "p5_oswald", "Dos siglos ahí", dur=2.6, x=.82, y=.57, tam=400),
    mg_en(F.objetivo("Esperar a Rachel", "Salió hace 200 años", cab="MISIÓN DE OSWALD"), "También espera a Rachel", 6.0, "objetivo Rachel", x=.32, y=.24),
    foto("Cuando Rachel cruce", "p5_castillo", "EL CASTILLO", dur=5.0, x=.73, tam=680),
    mg_en(F.holocinta("Para Oswald", ["No hay cura.", "Vete de Nuka-World.", "Te amo."], "RACHEL"), "Dejó una cinta para él", 7.4, "holocinta Rachel", y=.5, marcas=["Dice que no hay cura", "que se vaya", "Y que lo ama"]),
    rel("Te deja su espada", "p5_espada", "Su espada", None, dur=4.2, x=.28, tam=460),
    rel("su sombrero de copa", "p5_sombrero", "Su sombrero", None, dur=3.6, x=.74, tam=440),
    foto("Dos siglos sosteniendo", "p5_nukaworld", "NUKA-WORLD", dur=5.0, x=.5, y=.5, tam=820),
    # ================= 4 · SYDNEY
    foto("del robot que cuidaba", "p19_robot", "¿TE ACUERDAS?", dur=3.6, x=.27, tam=600),
    cam("Se llama Sydney", "p4_sydney", "Sydney", dur=5.0, x=.82, y=.57, tam=420),
    foto("Si salen vivos", "p19_dentro", "ARCHIVOS NACIONALES", dur=3.8, x=.27, tam=600),
    av("Le decía mi rayito", "«MI RAYITO DE LUNA»", "Así le decía su papá", dur=3.0, x=.30),
    foto("En un hotel en ruinas", "p4_hotel", "HOTEL STATESMAN", dur=4.6, x=.27, tam=680),
    mg_en(F.holocinta("Una cinta junto a la cama", ["Perdón por haberte dejado así.", "Papá te quiere mucho.", "Adiós."], "SU PAPÁ"), "Habla un hombre", 10.5, "holocinta papá", y=.5, marcas=["Perdón por haberte", "Papá te quiere", "Adiós"]),
    foto("No la abandonó", "p4_hotel2", "NUNCA SALIÓ DEL HOTEL", dur=3.6, x=.73, tam=660),
    rel("Si no atas los cabos", "p4_nota", "La cinta", "Nadie te avisa de ella", dur=5.0, x=.5, tam=420),
    cam("Es su voz, dice", "p4_sydney", "Sydney", dur=4.4, x=.18, y=.57, tam=420),
    rel("te regala su metralleta", "p4_arma", "La metralleta de Sydney", "Ya no la necesita", dur=4.6, x=.75),
    av("el suyo lo traías tú", "SU TESORO", "En tu mochila", "ok", dur=3.0, x=.5),
    # ================= 3 · HUBOLOGISTAS
    foto("encontró la nave", "p3_nave", "LA NAVE", dur=5.0, x=.73, tam=700),
    cam("Su líder es Dara Hubbell", "p3_dara", "Dara Hubbell", dur=5.4, x=.18, y=.57, tam=420),
    foto("Se lo prometió el Padre", "p3_dara2", "LA CASETA DE ARRANQUE", dur=3.0, x=.75, tam=600),
    nueva("Con tres núcleos", "nucleos", ["Con tres núcleos", "funcionó. De verdad", "Y ahí sigue, vacía", "Si lo pones, gira"], 14.2, y=.5),
    foto("No se movieron del depósito", "p3_hub", "YA DE REGRESO", dur=5.6, x=.27, tam=660),
    mg_en(F.objetivo("Poner el cuarto núcleo", "No se puede deshacer", cab="RANURA 4"), "Y ahí sigue, vacía", 11.0, "objetivo cuarto núcleo", x=.70, y=.24),
    cam("la única religión", "p3_dara", "Dara Hubbell", dur=4.6, x=.18, y=.57, tam=410),
    # ================= 2 · ARLEN GLASS
    foto("En The Slog", "p2_slog", "THE SLOG", dur=3.2, x=.27, tam=640),
    cam("Arlen Glass", "p2_arlen", "Arlen Glass", dur=4.0, x=.82, y=.57, tam=420),
    rel("un poni mecánico", "p2_piezas", "Piezas de Buttercup", None, dur=3.6, x=.27, tam=460),
    rel("Ese poni lo inventó él", "p2_poni", "Buttercup", "Invento de Arlen Glass", dur=2.4, x=.75),
    cont("treinta y cinco años a la empresa", 35, "años", "EN LA JUGUETERÍA", dur=4.0, x=.28, y=.36),
    mg_en(F.terminal(["> ARLEN GLASS", "Se negó a fabricar minas", "*Despedido: 21-oct-2077*", "Caen las bombas: 23-oct-2077"], titulo="RESUMEN DE RADIO YERMO"), "Hasta que la empresa quiso", 13.4, "terminal despido", y=.5, marcas=["Hasta que la empresa", "él dijo que no", "Era el veintiuno", "Las bombas cayeron"]),
    foto("la sede de la juguetería", "p2_sede", "WILSON ATOMATOYS", dur=4.2, x=.27, tam=660),
    mg_en(F.holocinta("Mensaje de Marlene", ["Hola, papi. ¿Cuándo vienes a casa?", "Trabajas demasiado.", "Quiero que me leas otra vez.", "Buttercup también te quiere."], "MARLENE"), "un mensaje de su hija", 11.2, "holocinta Marlene", y=.5, marcas=["Hola, papi", "Trabajas demasiado. Quiero", "Quiero que me leas", "Buttercup dice"]),
    cam("Él dice que pensó", "p2_arlen", "Arlen Glass", dur=7.0, x=.18, y=.57, tam=430),
    rel("Dejó un poni arreglado", "p2_poni", "Buttercup", "Para un niño que lo necesite", dur=5.4, x=.5, y=.5, tam=560),
    av("el juego no te avisa", "MISIÓN COMPLETADA", "O eso crees", "ok", dur=4.4),
    # ================= 1 · DEAN DOMINO
    cam("Dean es un cantante", "p1_dean", "Dean Domino", dur=4.6, x=.82, y=.56, tam=430),
    av("Pues es una bomba", "NO TE LEVANTES", "La silla es una bomba", "rad", dur=2.5, x=.30),
    mg_en(F.terminal(["> [TRUEQUE]", "*Por tus habilidades negociadoras,*", "*asumo que partes desde una*", "*posición de fuerza.*"], titulo="RESPUESTA DISPONIBLE"), "Y te aparece una respuesta", 8.4, "terminal Trueque", y=.60, marcas=["una respuesta de Trueque", "Por tus habilidades", "asumo que partes", "una posición"]),
    av("Y a ti te dan experiencia", "GANASTE EXPERIENCIA", "Le ganaste a Dean", "ok", dur=4.0, x=.30),
    mg_en(F.contador(-1, "punto", "LO QUE PIENSA DEAN DE TI"), "el juego te resta un punto", 5.0, "contador menos uno", x=.5, y=.36),
    com("Ángel escribió", "UgxXe7DXQ4RB_rKDeK54AaABAg", dur=11.0, x=.66, y=.30),
    cam("el hombre al que condenas", "p1_dean", "Dean Domino", dur=3.6, x=.18, y=.56, tam=420),
    cam("A Sinclair, el dueño", "p1_sinclair", "Sinclair", dur=5.4, x=.82, y=.57, tam=360),
    foto("en su propia trampa", "p1_cartel", "LA ESTRELLA DEL CASINO", dur=1.9, x=.27, tam=600),
    mg_en(F.ramas("EL TEATRO", [("LO HUMILLASTE", "Toca matarlo", P("p1_cartel"), False), ("FUISTE HUMILDE", "Dean vive", P("p1_dean"), True)], cab="POR LO QUE DIJISTE EN LA SILLA"), "Se vuelven a ver en el teatro", 16.6, "ramas teatro", y=.52, marcas=["Si lo fuiste humillando", "Si fuiste humilde"]),
    mg_en(F.terminal(["> [RESPUESTA SIN BRILLO]", "*Voy a cooperar. ¿Qué quieres?*"], titulo="LA BUENA ERA ESTA"), "La respuesta buena era", 5.6, "terminal cooperar", y=.55, marcas=["La respuesta buena", "Voy a cooperar"]),
    cam("En Fallout se sobrevive", "p1_dean", "Dean Domino", dur=5.0, x=.18, y=.56, tam=420),
    foto("tener la última palabra", "p1_fin", "DEAD MONEY", dur=3.4, x=.73, tam=680),
    # ================= CIERRE
    av("cuál de los veinte hiciste", "¿CUÁL DE LOS 20 HICISTE?", "Dilo en los comentarios", dur=3.4, x=.68),
    com("Rotten Hernández confiesa", "Ugx4JG-SFOgj7MpdWrd4AaABAg", dur=8.6, x=.34),
    com("Y Miguel les recomendó", "UgxCgr6OPgYg07MMjXV4AaABAg", dur=7.6, x=.66),
    rel("te espero en Crónicas", "tamriel_canal", "Crónicas de Tamriel", "Nuestro canal hermano", dur=4.4, x=.28, y=.50, tam=480),
    cam("si alguien te ofrece una silla", "p1_dean", "Dean Domino", dur=4.4, x=.82, y=.56, tam=420),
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
PISTAS = [dict(sfx="pipboy", en="Número " + n, vol=.80) for n in ("veinte. Reírte", "diecinueve", "dieciocho", "diecisiete", "dieciséis", "quince", "catorce", "trece",
          "doce", "once", "diez. ", "nueve", "ocho", "siete", "seis", "cinco", "cuatro", "tres. Poner", "dos. Irte", "uno. Ganarle")]
PISTAS += [dict(sfx="terminal", en=e, vol=.9) for e in ("Hay un epílogo escrito", "Hasta que la empresa quiso", "Y te aparece una respuesta", "La respuesta buena era")]

# ---- SONIDO DE LAS TOMAS 3D (atlas/sonidos.py: medido uno por uno contra la voz; mp3 copiados a sfx/)
_SON = os.path.join(_AQUI, "atlas", "tomas", "_sonidos.json")
if os.path.exists(_SON) and TOMAS:
    PISTAS += json.load(open(_SON, encoding="utf-8"))["PISTAS"]
