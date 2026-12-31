# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Las 15 MISIONES más CRUELES de Fallout» (SECUENCIA YT, Radio Yermo, 2-ene-2027).
Kit Pip-Boy `nucleo/mg_fo.py` + 6 animaciones NUEVAS (R48) de `nucleo/mg_fo_misiones.py`: `palanca` (p14), `etiqueta` (p13), `menu` (p12),
`placa` (p5), `borrado` (p2) y `relicario` (p1); datos en mg_datos.py. Tomas de mapa = Kit ATLAS 3D (atlas/final); `NV` = capa de
intro y p15-p9 que se quita sola donde una toma la cubre; `FX` = lo que va siempre (rótulos, comentarios, animaciones nuevas).
Fuentes: misiones.md. «fx --seco» y «fx hoja» en turno.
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


_ZOOM = {k: 1.6 for k in ("p13_gibson", "p11_nube", "p11_daniel", "p10_elijah", "p9_frank", "p9_esposa", "p9_sammy", "p9_kenny", "p7_super4", "p6_sierra",
                          "p5_danse", "p4_wernher", "p3_harold", "p3_birch", "p3_yew", "p2_janey", "p2_june", "p12_ted", "p12_heck", "p12_walter", "p13_violetta", "p13_lupa")}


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
    return mg_en(F.puesto(n, titulo, sub, 15, cab="LAS MÁS CRUELES"), en, dur, f"puesto {n}", y=y)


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
    # ================= INTRO
    cam("una anciana llama a su perro", "p13_gibson", "Vieja Gibson", dur=4.0, x=.80, y=.56, tam=400),
    foto("Y Rey viene corriendo", "p13_rey", "REY", dur=3.4, x=.27, tam=640),
    foto("Y el enfermo era otro perro", "p13_rex2", "REX", dur=3.2, x=.74, tam=640),
    # ================= 15 · VUELA CONMIGO
    foto("En un centro de cohetes", "p15_repconn", "REPCONN", dur=3.8, x=.74, tam=680),
    foto("una secta de necrófagos", "p15_secta", "LA SECTA", dur=3.6, x=.26, tam=620),
    cam("El mecánico se llama", "p15_chris", "Chris Haversam", dur=5.0, x=.82, y=.57, tam=390),
    av("Es calvo", "DIAGNÓSTICO: CALVO", "Necrófago: negativo", dur=3.4, x=.5, y=.16),
    foto("Trabajaba con el reactor", "p14_reactor", "REFUGIO 34", dur=4.0, x=.27, tam=640),
    cam("toda la secta sabe", "p15_bright", "Jason Bright", dur=4.6, x=.18, y=.57, tam=380),
    foto("Y el día del viaje", "p15_listos", "LOS PASAJEROS", dur=4.0, x=.72, tam=720),
    foto("Dos años con la secta", "p15_cohete", "SIN LUGAR PARA CHRIS", dur=4.4, x=.20, tam=660),
    # ================= 14 · BLUES HARD LUCK
    foto("El refugio que dejó Chris", "p14_puerta", "REFUGIO 34", dur=3.8, x=.74, tam=660),
    pv("Unos campesinos de la República", "p14_bandera", "REPÚBLICA DE NUEVA CALIFORNIA", dur=4.0, x=.22, y=.55, tam=500),
    foto("los vecinos ya son", "p14_pasillo", "ADENTRO", dur=3.6, x=.74, tam=640),
    mg_en(F.terminal(["> MENSAJE DEL REFUGIO 34", "Mi familia y algunos más están", "atrapados detrás de esas puertas.", "*Ayuda, por favor.*"]), "Y en una terminal hay un mensaje", 8.4, "terminal SOS", y=.5,
          marcas=["Y en una terminal", "Mi familia y algunos", "atrapados detrás", "Ayuda, por favor"]),
    foto("acaban en un campo de refugiados", "p14_oficina", "YA NO HAY CASA", dur=4.0, x=.26, tam=620),
    # ================= 13 · LA DEL PERRO
    pv("El enfermo es Rex", "p13_rex_rec", "REX", dur=4.0, x=.24, y=.55, tam=520),
    cam("el perro mecánico del Rey", "p13_king", "El Rey", dur=4.0, x=.82, y=.57, tam=380),
    cam("Y el doctor Henry", "p13_henry", "Doctor Henry", dur=4.0, x=.18, y=.57, tam=370),
    cam("Violetta, la perra", "p13_violetta", "Violetta", dur=10.5, x=.18, y=.50, tam=330),
    cam("Lupa, la madre", "p13_lupa", "Lupa", dur=8.0, x=.50, y=.50, tam=330),
    cam("Y Rey, que vive", "p13_rey", "Rey", dur=5.4, x=.82, y=.50, tam=330),
    cam("La anciana te dice", "p13_gibson", "Vieja Gibson", dur=5.0, x=.82, y=.57, tam=390),
    foto("Rex se cura", "p13_final", "REX, CURADO", dur=3.8, x=.72, tam=760),
    # ================= 12 · PHEEBLE WILL
    cam("dos viejitos, Walter", "p12_walter", "Walter", dur=5.0, x=.18, y=.57, tam=360),
    cam("y Ethel", "p12_ethel", "Ethel", dur=4.4, x=.40, y=.57, tam=330),
    cam("Un magnate, Heck", "p12_heck", "Heck Gunderson", dur=4.4, x=.82, y=.57, tam=390),
    foto("El magnate está a unos pasos", "p12_ultra", "ULTRA-LUXE", dur=3.8, x=.74, tam=660),
    cam("Su hijo desapareció", "p12_ted", "Ted, el hijo", dur=3.4, x=.18, y=.57, tam=370),
    foto("Lo tienen en un congelador", "p12_beef", "EL CONGELADOR", dur=3.8, x=.72, tam=660),
    av("Heck muere acusado", "CULPABLE EQUIVOCADO", "Sin disparar una bala", dur=4.0),
    # ================= 11 · UN ASUNTO DE FAMILIA
    foto("En el cañón de Zion", "p11_zion", "CAÑÓN DE ZION", dur=3.8, x=.74, tam=680),
    cam("Se llama Nube Despierta", "p11_nube", "Nube Despierta", dur=4.6, x=.18, y=.57, tam=390),
    cam("le preguntes a Daniel", "p11_daniel", "Daniel", dur=4.8, x=.82, y=.57, tam=390),
    mg_en(F.objetivo("Que no lo sepa", "Lo pide Daniel, el misionero", cab="SECRETO"), "Y te pide que no se lo digas", 4.0, "objetivo Daniel", x=.30, y=.20),
    foto("pone a parte de su tribu", "p11_fin_nube", "SI LE MENTISTE", dur=4.4, x=.74, tam=780),
    foto("Daniel es misionero", "p11_fin_daniel", "DANIEL", dur=4.0, x=.80, tam=640),
    # ================= 10 · SEÑALES MEZCLADAS
    cam("Seba, aquí lo tienes", "p10_holo", "Padre Elijah", dur=4.6, x=.82, y=.57, tam=400),
    foto("En la Sierra Madre", "p10_casino", "SIERRA MADRE", dur=3.6, x=.20, tam=640),
    cam("Ya no puede hablar", "p10_christine", "Christine", dur=4.4, x=.18, y=.57, tam=390),
    av("Que pase ella primero", "ELLA TE CREE", "Sube al ascensor", dur=5.0),
    cam("Tiempo después recupera", "p10_christine2", "Christine", dur=5.0, x=.82, y=.57, tam=400),
    # ================= 9 · LEFT MY HEART
    cam("Frank Weathers llora", "p9_frank", "Frank Weathers", dur=4.6, x=.82, y=.57, tam=390),
    cam("se llevó a su esposa", "p9_esposa", "Señora Weathers", dur=4.4, x=.18, y=.57, tam=350),
    foto("Los encuentras junto al río", "p9_cala", "COTTONWOOD COVE", dur=3.8, x=.74, tam=660),
    cam("con collares explosivos", "p9_sammy", "Sammy", dur=4.4, x=.18, y=.57, tam=330),
    cam("El esclavista no te puede", "p9_runner", "El esclavista", dur=4.6, x=.82, y=.57, tam=380),
    cont("Pagas trescientas chapas", 300, "CHAPAS", "POR LOS TRES", dur=3.8, x=.76, y=.30),
    cam("Y se asusta más", "p9_esposa", "Señora Weathers", dur=5.6, x=.18, y=.57, tam=400),
    cam("Regresas, y Frank", "p9_frank", "Frank", dur=5.0, x=.82, y=.57, tam=390),
]

FX = [
    foto("En la número uno, el regalo", "p1_craneo", "EL REGALO", dur=3.6, x=.76, y=.5, tam=460),
    puesto("Número quince. Vuela", 15, "Vuela conmigo", "New Vegas · el centro de cohetes"),
    com("Gastón nos cuenta", "Ugw4-fE6eHxHDta9bCh4AaABAg", dur=7.6),
    puesto("Número catorce", 14, "Blues Hard Luck", "New Vegas · Refugio 34"),
    nueva("La solución de los dos problemas", "palanca", ["Cierras los respiraderos", "O les pasas el control", "los campos se pierden"], 16.5),
    puesto("Número trece", 13, "Nothin' But a Hound Dog", "New Vegas · la del perro"),
    nueva("Pero ya está mayor", "etiqueta", ["Setecientas chapas#2", "gratis. Le dices"], 11.0, x=.27, y=.5),
    puesto("Número doce", 12, "Pheeble Will", "New Vegas · el Strip"),
    nueva("Regateando, son quinientas", "menu", ["Regateando, son", "quinientas por el hijo", "mil por el padre", "mil quinientas por los dos"], 7.6),
    puesto("Número once", 11, "Un asunto de familia", "New Vegas · Honest Hearts"),
    puesto("Número diez", 10, "Señales mezcladas", "New Vegas · Dead Money"),
    com("Seba nos escucha", "UgwWsdOOXwh8_YFud3N4AaABAg", dur=7.0),
    puesto("Número nueve", 9, "Left My Heart", "New Vegas · Cottonwood Cove"),
    # ================= 8 · LAZOS DE SANGRE
    puesto("Número ocho", 8, "Lazos de sangre", "Fallout 3 · Arefu"),
    cam("Lucy West no sabe nada", "p8_lucy", "Lucy West", dur=4.6, x=.82, y=.57, tam=380),
    foto("Viven en Arefu", "p8_arefu", "AREFU", dur=3.8, x=.27, tam=680),
    foto("Y todos culpan a una banda", "p8_familia", "LOS «VAMPIROS»", dur=4.4, x=.73, tam=700),
    com("Oniichan escribe", "Ugwks8_kXTzEsqSO5yV4AaABAg", dur=7.0),
    foto("Pues hoy menos", "p8_metro", "EL METRO", dur=3.4, x=.20, tam=620),
    cam("Encuentras a Ian", "p8_ian", "Ian West", dur=5.4, x=.18, y=.57, tam=400),
    cam("Los vampiros cargaron", "p8_vance", "Vance", dur=4.2, x=.82, y=.57, tam=370),
    cam("Su hermana ya sabía", "p8_lucy", "Lucy", dur=5.6, x=.82, y=.57, tam=400),
    av("Nada más que llegó tarde", "CARTA ENTREGADA", "Destinatarios: ninguno", dur=3.6, x=.30),
    # ================= 7 · FALLOUT 1
    puesto("Número siete", 7, "El final de Fallout 1", "Fallout 1 · Refugio 13"),
    foto("y te mandan por un chip", "p7_super", "EL CHIP DE AGUA", dur=3.6, x=.74, tam=560),
    foto("Vuelves a casa", "p7_final", "LA PUERTA CERRADA", dur=4.6, x=.27, tam=620),
    cam("Te da las gracias", "p7_super4", "El Supervisor", dur=6.4, x=.82, y=.56, tam=420),
    foto("Te tienes que ir", "p7_final2", "TÚ, YA AFUERA", dur=4.0, x=.27, tam=680),
    av("y lo condenaron a muerte", "SENTENCIA: MUERTE", "Lo juzgó su propia gente", dur=4.0),
    # ================= 6 · CHAPITA EN UN PAJAR
    puesto("Número seis", 6, "Chapita en un pajar", "Fallout 4 · Nuka-World"),
    cam("Sierra Petrovita es la fan", "p6_sierra", "Sierra Petrovita", dur=4.8, x=.82, y=.57, tam=390),
    pv("Hay que encontrar las mascotas", "p6_cappy2", "LA MASCOTA ESCONDIDA", dur=4.2, x=.23, y=.55, tam=480),
    foto("Su cabeza. En un frasco", "p6_brad", "EL INVENTOR", dur=4.2, x=.73, tam=680),
    fic("John-Caleb Bradberton pidió", "J.-C. BRADBERTON", [("Inventó", "La Nuka-Cola"), ("Pidió", "Vivir para siempre"), ("Le dieron", "Un frasco")], cab="EXPEDIENTE", dur=5.4, x=.25, y=.46),
    mg_en(F.objetivo("Apágame", "No lo apagues", cab="DOS PETICIONES A LA VEZ"), "que apagues la máquina", 5.0, "objetivo Bradberton", x=.32, y=.22),
    # ================= SUSCRIPCIÓN
    com("Daniel escribió que él", "Ugy3BpO2RWkTirEzwgN4AaABAg", dur=8.4, x=.77, y=.28),
    # ================= 5 · TRAICIÓN CIEGA
    puesto("Número cinco", 5, "Traición ciega", "Fallout 4 · Hermandad del Acero"),
    com("Alexo se quejó", "UgyI1y5yBh-RJoFHLkp4AaABAg", dur=6.6, y=.62),
    cam("Danse te metió", "p5_danse", "Paladín Danse", dur=5.0, x=.82, y=.57, tam=400),
    cam("Maxson, te manda matarlo", "p5_maxson", "Maxson", dur=3.6, x=.18, y=.57, tam=380),
    foto("Lo encuentras escondido", "p5_bunker", "EL BÚNKER", dur=3.6, x=.74, tam=640),
    cam("soy un sintético", "p5_danse2", "Danse", dur=5.6, x=.18, y=.57, tam=400),
    cam("afuera está Maxson", "p5_maxson", "Maxson", dur=5.0, x=.82, y=.57, tam=400),
    nueva("Pero hay algo que no cambia", "placa", ["Te ascienden", "Te dan el rango", "el rango de Danse", "su cuarto", "su servoarmadura"], 11.0, y=.84),
    # ================= 4 · MANO DE OBRA GRATIS
    puesto("Número cuatro", 4, "Mano de obra gratis", "Fallout 3 · The Pitt"),
    cam("Wernher, que se escapó", "p4_wernher", "Wernher", dur=5.0, x=.82, y=.57, tam=390),
    foto("Y hay una cuna", "p4_marie", "LA CURA", dur=4.4, x=.20, y=.5, tam=680),
    cam("la hija de Ashur", "p4_ashur", "Ashur", dur=4.4, x=.18, y=.57, tam=390),
    cam("Wernher lo sabía", "p4_wernher", "Wernher", dur=5.6, x=.82, y=.57, tam=400),
    av("Así que eliges", "NINGUNA ES BUENA", "Una bebé o una ciudad", dur=4.6),
    foto("En su caja fuerte", "p4_oficina", "LA OFICINA DE ASHUR", dur=4.6, x=.27, tam=680),
    foto("A buscar osos de peluche", "p4_oso", "TU SIGUIENTE TRABAJO", dur=4.0, x=.80, tam=620),
    # ================= 3 · OASIS
    puesto("Número tres. Oasis", 3, "Oasis", "Fallout 3 · el bosque verde"),
    foto("Es Harold", "p3_harold2", "HAROLD", dur=5.0, x=.80, tam=620),
    cam("Y te pide que lo dejes", "p3_harold", "Harold", dur=4.2, x=.18, y=.57, tam=410),
    cam("Su sacerdote, cuenta", "p3_birch", "Padre Abedul", dur=5.6, x=.82, y=.57, tam=390),
    cam("Una niña del pueblo", "p3_yew", "Retoño Tejo", dur=5.6, x=.18, y=.57, tam=380),
    cam("Tanto me necesitan", "p3_harold", "Harold", dur=5.0, x=.82, y=.56, tam=430),
    # ================= 2 · UNA MEJOR COSECHA
    puesto("Número dos. Producir", 2, "Producir una mejor cosecha", "Fallout 4 · el Instituto"),
    foto("Los Warwick tienen una granja", "p2_granja", "LA GRANJA WARWICK", dur=3.8, x=.78, tam=660),
    mg_en(F.antes_despues("ROGER WARWICK", ["Bebía todo el día", "No trabajaba"], ["Trabaja hasta la noche", "Quiere a sus hijos"], cab_a="ANTES", cab_d="AHORA"), "El papá, Roger", 10.6, "Roger antes y ahora", y=.72,
          marcas=["Y un día cambió", "y quiere a sus hijos"]),
    cam("por qué ya no duermes", "p2_wally", "Wally", dur=4.0, x=.18, y=.57, tam=400),
    cam("Roger no cambió", "p2_roger", "«Roger»", dur=5.0, x=.82, y=.57, tam=400),
    foto("Para probar semillas", "p2_calabaza", "LAS CALABAZAS", dur=4.0, x=.19, tam=600),
    cam("Solo un hombre se dio cuenta", "p2_bill", "Bill Sutton", dur=5.4, x=.82, y=.57, tam=390),
    cam("la familia se queda con", "p2_janey", "Janey", dur=4.0, x=.18, y=.57, tam=360),
    nueva("Y en una computadora del Instituto", "borrado", ["Y en una computadora", "recuperar al sintético", "toda evidencia en la superficie"], 10.0),
    com("Gauchito nos dejó", "UgyfgMVxZJbIFxLNaux4AaABAg", dur=7.6),
    # ================= 1 · COMO LA VIDA DEBERÍA SER
    puesto("Número uno. Como la vida", 1, "Como la vida debería ser", "Fallout 4 · Far Harbor"),
    foto("Far Harbor. En esa isla", "p1_muelle", "FAR HARBOR", dur=3.8, x=.20, tam=620),
    cam("Y la capitana Avery", "p1_avery", "Capitana Avery", dur=4.2, x=.82, y=.57, tam=410),
    foto("hasta el sótano de una fábrica", "p1_vim", "LA FÁBRICA DE REFRESCOS", dur=3.8, x=.73, tam=680),
    foto("y encuentras a una mujer enterrada", "p1_calavera", "EN EL SÓTANO", dur=5.0, x=.5, y=.5, tam=900),
    nueva("Reconoce el relicario", "relicario", ["Entonces le enseñas", "La mujer del sótano es", "la sintética que la reemplazó"], 15.0),
    cam("yo soy yo", "p1_avery", "«Avery»", dur=4.4, x=.18, y=.57, tam=410),
    mg_en(F.holocinta("El día del cambio", ["¿Tenía que morir?", "Se ve tan tranquila,", "ahí acostada."], "SIN NOMBRE"), "Queda la cinta", 14.6, "holocinta Avery", y=.5,
          marcas=["Tenía que morir", "Se ve tan tranquila", "ahí acostada"]),
    # ================= CIERRE
    com("Alberto confiesa", "UgwbwISpJzwnA_rtYbF4AaABAg", dur=8.6, x=.23),
    rel("pásate por Crónicas de Tamriel", "tamriel_canal", "Crónicas de Tamriel", "Nuestro canal hermano", dur=4.6, x=.76, y=.50, tam=480),
    cam("Y si una anciana te vende", "p13_gibson", "Vieja Gibson", dur=5.0, x=.82, y=.56, tam=420),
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
PISTAS = [dict(sfx="pipboy", en="Número " + n, vol=.80) for n in ("quince. Vuela", "catorce", "trece", "doce", "once", "diez", "nueve", "ocho",
                                                                  "siete", "seis", "cinco", "cuatro", "tres", "dos", "uno. Como la vida")]
PISTAS += [dict(sfx="terminal", en=e, vol=.9) for e in ("Y en una terminal hay un mensaje", "Y en una computadora del Instituto")]

# ---- SONIDO DE LAS TOMAS 3D (atlas/sonidos.py: medido uno por uno contra la voz; mp3 copiados a sfx/)
_SON = os.path.join(_AQUI, "atlas", "tomas", "_sonidos.json")
if os.path.exists(_SON) and TOMAS:
    PISTAS += json.load(open(_SON, encoding="utf-8"))["PISTAS"]
