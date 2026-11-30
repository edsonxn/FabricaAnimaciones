# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Qué pasó con el Yermo Capital DESPUÉS de Fallout 3» (SECUENCIA YT, Radio Yermo, 4.º largo, 30-nov-2026).
REGLA DE ORO (tes_secretos_40) con la receta de Tamriel: kit Pip-Boy `nucleo/mg_fo.py` + 3 animaciones NUEVAS (R48, 30-nov):
`F.anios` (línea de tiempo), `F.antes_despues` (registro FO3 → FO4 que se tacha y se actualiza), `F.holocinta` (lo que dice un
registro/personaje). Pegatinas `pv()` (peg_anim, tema "fo"), mapas REALES (coords = marcadores del mapa interactivo de la wiki,
`mapas/_coords.json`). Datos: `_investigacion.md`. Base: `efectos_ejemplo.py` (fo_enemigos_ocultos).
Reciclar poco: puesto/ficha/aviso vuelven con otra cabecera («CAPÍTULO», «REGISTRO») y otros usos (R48).
    python fab.py fo_yermo_capital fx --seco      FAB_FX_FINAL=1 python fab.py fo_yermo_capital fx hoja
"""
import json
import os

import mg_fo as F
import peg_estilos as PE

CAMARA = {}   # el recorte de los subtítulos del juego va en guion.SECUENCIA["recorte_por"] (CAMARA solo mueve imágenes fijas)
FUNDIDO = {}

_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
_MAP = os.path.join(_AQUI, "mapas")
TEMA_PEG = "fo"
TEMA_MAPA = "fo"
_FX, _FY = .76, .30
C = {j: {k: tuple(v["xy"]) for k, v in d.items()}
     for j, d in json.load(open(os.path.join(_MAP, "_coords.json"), encoding="utf-8")).items()}


def P(slug):
    return os.path.join(_PEG, slug + ".png")


def pv(en, slug, titulo, dur=4.0, x=.18, y=.60, tam=380, **anim):
    import peg_anim as PA
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, **anim)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def rel(en, slug, nombre=None, sub=None, dur=4.0, x=.76, y=.52, tam=520):
    return dict(tipo="mg", fn=PE.reliquia(P(slug), nombre, sub, tam, tema=TEMA_PEG), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.0, x=.16, y=.66, tam=300, foco=(.5, .2, 2.0)):
    """Camafeo de personaje: foco arriba (la CARA, R44)."""
    return dict(tipo="mg", fn=PE.camafeo(P(slug), nombre, tam, foco, tema=TEMA_PEG), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina " + slug, ver=1.0)


def mg(fn, de, a, marcas, nombre, x=.5, y=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def mg_en(fn, en, dur, nombre, x=.5, y=.5, marcas=None):
    d = dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)
    if marcas:
        d["marcas"] = list(marcas)
    return d


def cap(en, n, titulo, sub, y=.30):
    """Entrada de cada capítulo (DATOS > MISIONES del Pip-Boy, cabecera «QUÉ FUE DE…»)."""
    return mg_en(F.puesto(n, titulo, sub, total=14, cab="QUÉ FUE DE…"), en, 3.8, f"capítulo {n}", y=y)


def fi(en, nombre, filas, texto=None, cab=None, dur=4.4, x=_FX, y=_FY):
    return mg_en(F.ficha(nombre, filas, texto, cab), en, dur, "ficha " + nombre, x=x, y=y)


def ob(en, texto, sub=None, hecho=False, dur=3.6, x=.30, y=.20, marca=1.4):
    fn = F.objetivo(texto, sub, hecho=hecho)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG objetivo " + texto, ver=1.0,
                **({"marcas": [(en, marca)]} if hecho else {}))


def av(en, texto, sub=None, icono=None, dur=3.2, x=.30, y=.13):
    return mg_en(F.aviso(texto, sub, icono=icono), en, dur, "aviso " + texto, x=x, y=y)


def cont(en, valor, unidad, titulo, desde=0, dur=3.4, x=.76, y=.30):
    return mg_en(F.contador(valor, unidad, titulo, desde=desde), en, dur, "contador " + titulo, x=x, y=y)


def term(en, lineas, dur=5.0, titulo="ROBCO INDUSTRIES (TM) TERMLINK", y=.78, x=.5):
    return mg_en(F.terminal(lineas, titulo), en, dur, "terminal " + lineas[0], x=x, y=y)


def ad(en, nombre, antes, despues, dur=6.4, y=.30, x=.5, **kw):
    """NUEVA (30-nov): registro FO3 → FO4 que se tacha y se actualiza."""
    return mg_en(F.antes_despues(nombre, antes, despues, **kw), en, dur, "antes/después " + nombre, x=x, y=y)


def holo(en, titulo, lineas, autor=None, dur=6.0, y=.78, x=.5):
    """NUEVA (30-nov): holocinta que se reproduce con la transcripción (paráfrasis, nunca cita literal)."""
    return mg_en(F.holocinta(titulo, lineas, autor), en, dur, "holocinta " + titulo, x=x, y=y)


def _recorta(puntos, lado):
    xs, ys = [p[0] for p in puntos], [p[1] for p in puntos]
    L = max(lado, max(xs) - min(xs) + .14, max(ys) - min(ys) + .14)
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    x0, y0 = min(max(0.0, cx - L / 2), 1 - L), min(max(0.0, cy - L / 2), 1 - L)
    nue = [((p[0] - x0) / L, (p[1] - y0) / L) + tuple(p[2:]) for p in puntos]
    return (x0, y0, x0 + L, y0 + L), nue


def _recorte_disco(juego, rec):
    from PIL import Image
    d = os.path.join(_MAP, "_cache"); os.makedirs(d, exist_ok=True)
    f = os.path.join(d, f"{juego}_{'_'.join(f'{v:.4f}' for v in rec)}.png")
    if not os.path.exists(f):
        im = Image.open(os.path.join(_MAP, juego + ".png")).convert("RGB")
        W, H = im.size
        im = im.crop((int(rec[0] * W), int(rec[1] * H), int(rec[2] * W), int(rec[3] * H)))
        im.thumbnail((1600, 1600)); im.save(f)
    return f


def mapa(juego, titulo, puntos, de, a, marcas, sub, x=.70, y=.45, lado=.34, ancho=860, **kw):
    """Mapa REAL del juego en ventana, con cada lugar marcado (y su foto)."""
    import mg_mapa as MP
    rec, puntos = _recorta(puntos, lado)
    fn = MP.mapa(_recorte_disco(juego, rec), puntos, TEMA_MAPA, titulo=titulo, sub=sub, recorte=None, modo="ventana",
                 ancho=ancho, **kw)
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.35, nombre="mapa " + sub, ver=3.0)


def pt(juego, slug, nombre, tipo="meta", foto=None):
    x, y = C[juego][slug]
    return (x, y, nombre, tipo) + ((P(foto),) if foto else ())


def zoom(de, a, cuanto=1.15, cx=0.0, cy=0.0):
    return dict(tipo="zoom", de=de, a=a, cuanto=cuanto, entra=.6, sale=.4, cx=cx, cy=cy)


YC = "yermo_capital"
CW = "commonwealth"

FX = [
    # ================= GANCHO
    mg(F.radio(["Radio Yermo"], 0, "Transmitiendo desde lo que queda de Washington"), "Buenos días, Yermo",
       ("lo que queda de Washington|fin", .2), [], "radio saludo", y=.46),
    av("En julio, Bethesda confirmó", "Fallout 3 · REMASTER", "Confirmado en julio · sin fecha", dur=4.2),
    pv("Vamos a volver al Yermo Capital", "i_yermo", "El Yermo Capital", dur=3.8, x=.78, y=.60, tam=420),
    ob("¿qué pasó después?", "¿Qué pasó después?", "Fallout 3 · 2277", dur=4.2, y=.22),
    term("La respuesta está escondida", ["> BUSCAR: Yermo Capital", "Terminales de *Fallout 4*", "Diálogos · la serie"], dur=5.4, y=.72),
    cam("El jefe de la Hermandad se muere", "c1_owyn", "Elder Lyons", dur=2.8, x=.16, y=.62, tam=280),
    cam("Un niño de diez años", "c2_maxson", "Maxson", dur=2.8, x=.38, y=.62, tam=280),
    cam("Una científica que se pasa", "c5_li", "Doctora Li", dur=2.8, x=.62, y=.62, tam=280),
    pv("Y un villano supermutante", "c7_behemoth", "Supermutantes", dur=3.2, x=.84, y=.60, tam=320),

    # ================= LÍNEA DE TIEMPO (NUEVA: F.anios)
    mg(F.anios([(2277, "Fallout 3"), (2277, "Broken Steel"), (2287, "Fallout 4"), (2296, "La serie")], foco=0),
       "Primero, las fechas", ("contados a pedazos|fin", .3),
       ["Fallout tres pasa en el año", "Broken Steel, dos semanas", "Fallout cuatro, en dos mil", "Y la serie, en dos mil"],
       "línea de tiempo", y=.30),
    cont("Diecinueve años de historia", 19, "AÑOS", "DE HISTORIA DEL YERMO", dur=3.6, x=.50, y=.74),

    # ================= 1 · LOS LYONS
    cap("Capítulo uno", 1, "Los Lyons", "El Elder y la centinela"),
    cam("el Elder Owyn Lyons gana", "c1_owyn", "Elder Owyn Lyons", dur=3.6, x=.16, y=.64, tam=300),
    cam("la centinela Sarah Lyons", "c1_sarah", "Centinela Sarah Lyons", dur=3.6, x=.84, y=.64, tam=300),
    cam("hay una terminal del procurador Quinlan", "c1_quinlan", "Procurador Quinlan", dur=3.4, x=.16, y=.58, tam=300, foco=(.75, .35, 2.6)),
    term("Primero murió el Elder", ["> HISTORIA DE LA HERMANDAD", "Owyn Lyons: *fallecido*", "Sarah Lyons: Elder · *cae en batalla*",
                                     "Después: un Elder ineficaz tras otro"], dur=7.6),
    ad("No dice el año", "Familia Lyons", ["Owyn: *Elder*", "Sarah: *centinela*", "Héroe: Refugio 101"],
       ["Owyn: *muerto*", "Sarah: *caída en batalla*", "Héroe: *no aparece*"], dur=8.0, y=.32),
    zoom("Salvaste la capital", ("no sales|fin", .3), 1.12),

    # ================= 2 · ARTHUR MAXSON
    cap("Capítulo dos", 2, "Arthur Maxson", "Del escudero al Elder"),
    pv("es un escudero de diez años", "c2_maxson", "Arthur Maxson", dur=3.8, x=.80, y=.60, tam=400),
    holo("Fue solo un rozón", "Escudero Maxson", ["Salí de patrulla con Sarah…", "…y le disparé. Pero poquito."], "La Ciudadela, 2277",
         dur=4.0),
    # (sin terminal MG en «su diario cuenta»: el clip ya enseña la terminal real del diario y se encimaban)
    mg(F.anios([(2279, "2 saqueadores"), (2280, "Garra mortal"), (2282, "Shepherd"), (2283, "Elder")], "MAXSON · AÑO A AÑO", foco=3),
       "A los doce años mató", ("lo nombraron Elder|fin", .5),
       ["A los doce años mató", "A los trece mató solo", "A los quince mató a Shepherd", "A los dieciséis hizo las paces"],
       "Maxson año a año", y=.28),
    pv("A los trece mató solo a una garra mortal", "c2_garra", "Garra mortal", dur=3.4, x=.20, y=.66, tam=340),
    pv("hizo las paces con los Proscritos", "c2_proscritos", "Proscritos", dur=3.2, x=.82, y=.66, tam=300),
    fi("El más joven de toda la historia", "Arthur Maxson", [("Edad al ser Elder", "16"), ("En FO4 se traduce", "Maestre")],
       "El *más joven* de la historia", "HERMANDAD DEL ACERO", dur=5.0),
    av("cultos que lo adoraban", "Cultos a Maxson", "Erradicados en la Costa Oeste", dur=3.6),

    # ================= 3 · LA CIUDADELA Y EL PRYDWEN
    cap("Capítulo tres", 3, "La Ciudadela y el Prydwen", "De Adams a Boston"),
    pv("disparar el satélite del Enclave", "c3_ciudadela", "La Ciudadela", dur=3.6, x=.80, y=.60, tam=420),
    ob("sigue siendo el cuartel general", "La Ciudadela sigue en pie", "Cuartel general en 2287", hecho=True, dur=4.0),
    cam("Danse dice que la comisaría", "c3_danse", "Paladín Danse", dur=3.6, x=.16, y=.64, tam=300),
    mapa(CW, "Commonwealth", [pt(CW, "cambridge_police_station", "Comisaría de Cambridge", "inicio", "c3_cambridge"),
                              pt(CW, "the_prydwen", "El Prydwen", "meta", "c3_prydwen")],
         "El Prydwen salió de la Base", ("armándolo|fin", .2), ["El Prydwen salió de la Base"], "Boston", lado=.40, entrada="foco"),
    cam("La ingeniera Kells", "c3_kells", "Kells", dur=3.4, x=.16, y=.64, tam=280, foco=(.6, .35, 2.4)),
    cont("Cuarenta mil toneladas", 40000, "t", "EL PRYDWEN", dur=3.8, x=.30, y=.28),
    cam("la procuradora Ingram", "c3_ingram", "Procuradora Ingram", dur=3.2, x=.84, y=.64, tam=280, foco=(.5, .28, 3.0)),
    av("Danse grita que recuerden", "¡Recordad la Ciudadela!", "Nadie explica por qué", dur=3.8),
    pv("Lo logró. Con el logo equivocado", "c3_prydwen", "El Prydwen", dur=3.6, x=.78, y=.58, tam=440),

    # ================= 4 · PROYECTO PUREZA
    cap("Capítulo cuatro", 4, "El agua del Proyecto Pureza", "Jefferson Memorial"),
    mapa(YC, "Yermo Capital", [pt(YC, "the_citadel", "La Ciudadela", "inicio", "c3_ciudadela"),
                               pt(YC, "rivet_city", "Rivet City", "poder", "c5_rivet"),
                               pt(YC, "jefferson_memorial", "Proyecto Pureza", "meta", "c4_pureza")],
         "el purificador se enciende", ("por orden de Lyons|fin", .2), ["el purificador se enciende"], "Cuenca Tidal", lado=.30,
         entrada="foco"),
    pv("reparte el agua gratis", "c4_acuapura", "Acuapura", dur=3.0, x=.20, y=.66, tam=280),
    cam("describe al escriba Bigsley", "c4_bigsley", "Escriba Bigsley", dur=3.6, x=.16, y=.64, tam=300),
    cam("Deacon dice que extraña", "c4_deacon", "Deacon", dur=3.8, x=.84, y=.64, tam=300),
    fi("exporta agua purificada", "Yermo Capital", [("Exporta", "Agua purificada"), ("", "Tecnología decente"),
                                                    ("", "Una secta suicida")], None, "SEGÚN DEACON", dur=5.0, x=.70, y=.40),
    ob("nadie le echó el virus", "Agua limpia", "Sin el virus del Enclave", hecho=True, dur=3.6),
    zoom("La única prueba", ("cada semana|fin", .3), 1.12),

    # ================= 5 · MADISON LI
    cap("Capítulo cinco", 5, "La doctora Madison Li", "De Rivet City al Instituto"),
    pv("dirigía el laboratorio de Rivet City", "c5_rivet", "Rivet City", dur=3.6, x=.80, y=.60, tam=400),
    rel("La encuentras en Fallout cuatro", "c5_li", "Madison Li", "Sistemas Avanzados", dur=4.4, x=.76, y=.42, tam=480),
    ad("No confiaba en la Hermandad", "Madison Li", ["Rivet City", "Proyecto Pureza", "Hermandad del Acero"],
       ["El Instituto", "Sistemas Avanzados", "*Lejos* de la Hermandad"], dur=7.0, y=.30),
    cam("el doctor Zimmer", "c6_zimmer", "Doctor Zimmer", dur=3.4, x=.16, y=.56, tam=300),
    pv("Y diez años después", "c5_instituto", "El Instituto", dur=3.4, x=.80, y=.60, tam=320),

    # ================= 6 · RIVET CITY Y EL ANDROIDE
    cap("Capítulo seis", 6, "Rivet City y el androide", "Harkness, Zimmer y el Ferrocarril"),
    cam("En Fallout tres, Harkness", "c6_harkness", "Harkness", dur=3.6, x=.16, y=.64, tam=300),
    cam("Justin Ayo dirige su oficina", "c6_ayo", "Justin Ayo", dur=3.6, x=.84, y=.64, tam=300, foco=(.62, .33, 2.6)),
    term("Una terminal del Ferrocarril", ["> FERROCARRIL · REGISTRO", "Cazador de sintéticos rumbo al sur", "*Watts* se ofreció a seguirlos"],
         dur=6.0, y=.30),
    cam("Victoria Watts, la de Rivet City", "c6_watts", "Victoria Watts", dur=3.6, x=.84, y=.64, tam=300),
    fi("existe un tipo de voz para Zimmer", "Zimmer · Fallout 4", [("Tipo de voz", "Existe"), ("Líneas grabadas", "0")],
       "Iba a *volver*. Lo quitaron.", "CONTENIDO CORTADO", dur=5.0),
    pv("Danse también dice", "c3_danse", "Danse", dur=3.6, x=.80, y=.60, tam=360),

    # ================= 7 · SUPERMUTANTES
    cap("Capítulo siete", 7, "Los supermutantes", "Lo que dejó el Refugio 87"),
    mapa(YC, "Yermo Capital", [pt(YC, "little_lamplight", "Little Lamplight", "inicio", "c10_lamplight"),
                               pt(YC, "vault_87", "Refugio 87", "peligro", "c7_refugio87")],
         "Sacaste el kit G.E.C.K.", ("Pero los mutantes se quedaron|fin", .2), ["Sacaste el kit G.E.C.K."], "Refugio 87", lado=.30,
         entrada="foco"),
    pv("Sacaste el kit G.E.C.K.", "c7_geck", "G.E.C.K.", dur=3.0, x=.20, y=.66, tam=280),
    mg_en(F.enemigo("Shepherd", 1.0, 0.0, "Líder supermutante · solo en una terminal"), "Shepherd intentó reunir", 4.4, "enemigo Shepherd",
          y=.35),
    pv("una mininuke partió el risco", "c7_mininuke", "Mininuke", dur=3.0, x=.20, y=.66, tam=280),
    cont("Cayó treinta metros", 30, "m", "LA CAÍDA DE INGRAM", dur=3.4, x=.24),
    cam("y perdió las dos piernas", "c3_ingram", "Ingram", dur=3.4, x=.84, y=.64, tam=280, foco=(.5, .28, 3.0)),
    av("Danse perdió a su mejor amigo", "Cutler", "Mejor amigo de Danse", dur=3.6),
    pv("Tuvo que rematarlo", "c7_behemoth", "Supermutante", dur=3.2, x=.80, y=.62, tam=340),

    # ================= 8 · EL ENCLAVE
    cap("Capítulo ocho", 8, "El Enclave", "Lo que quedó tras Adams"),
    pv("la Hermandad arrasa la Base Aérea Adams", "c8_crawler", "Base móvil del Enclave", dur=3.8, x=.80, y=.60, tam=420),
    av("en un contenido oficial del Club", "Club de Creación", "Contenido oficial de Fallout 4", dur=3.6),
    pv("buscando una servoarmadura robada", "c8_x02", "Servoarmadura X-02", dur=3.6, x=.20, y=.62, tam=340),
    holo("Su terminal dice", "Remanentes del Enclave", ["Perdimos contacto…", "…con las fuerzas principales del Enclave en el Este."],
         "Commonwealth, 2287", dur=7.0),
    pv("el robot ED-E viene de Adams", "c8_ede", "ED-E", dur=3.4, x=.80, y=.60, tam=340),
    cont("Cruzó más de tres mil", 3000, "km", "DE ADAMS AL MOJAVE", dur=3.6, x=.30, y=.30),
    pv("Les quitaste la base", "c8_enclave", "El Enclave", dur=3.6, x=.80, y=.40, tam=380, marco="polaroid"),

    # ================= 9 · MEGATÓN Y LOS HIJOS DE ÁTOMO
    cap("Capítulo nueve", 9, "Megatón y los Hijos de Átomo", "La secta que exportó el Yermo"),
    mapa(YC, "Yermo Capital", [pt(YC, "vault_101", "Refugio 101", "inicio"), pt(YC, "megaton", "Megatón", "peligro", "c9_bomba")],
         "Megatón sigue en pie", ("cuál de las dos pasó|fin", .2), ["Megatón sigue en pie"], "Megatón", lado=.26, entrada="foco"),
    cam("por orden de Cromwell", "c9_cromwell", "Confesor Cromwell", dur=3.6, x=.16, y=.55, tam=300),
    pv("los Hijos de Átomo de la isla", "c9_tektus", "Sumo Confesor Tektus", dur=3.8, x=.80, y=.60, tam=380),
    pv("Y en el Cráter de Átomo", "c9_crater", "Cráter de Átomo", dur=3.6, x=.80, y=.60, tam=380),
    pv("Detrás del museo de brujería", "c9_museo", "Museo de brujería", dur=3.4, x=.80, y=.60, tam=360),
    term("hay una nota escondida", ["> NOTA EN UNA ROCA HUECA", "S: perdón por no verte en *Megatón*.", "La historia se repite. — E"],
         dur=6.4, y=.70),
    av("Es la única vez que Fallout cuatro", "Megatón en Fallout 4", "Una sola mención", dur=3.6),
    pv("Una ciudad construida alrededor", "c9_megaton", "Megatón", dur=3.6, x=.20, y=.60, tam=380),

    # ================= 10 · LITTLE LAMPLIGHT Y MACCREADY
    cap("Capítulo diez", 10, "Little Lamplight y MacCready", "El alcalde niño creció"),
    pv("es el alcalde de un pueblo", "c10_lamplight", "Little Lamplight", dur=3.8, x=.80, y=.40, tam=400),
    ad("En Fallout cuatro lo contratas", "Robert MacCready", ["Alcalde de *Little Lamplight*", "Niño", "Yermo Capital"],
       ["Mercenario en *Goodneighbor*", "Padre de Duncan", "Commonwealth"], dur=7.4, y=.30),
    cam("con la Hermandad mandando", "c10_maccready", "MacCready", dur=3.6, x=.16, y=.64, tam=300, foco=(.5, .35, 2.0)),
    pv("Conoció a Lucy", "c10_goodneighbor", "Goodneighbor", dur=3.4, x=.80, y=.60, tam=340),
    pv("Y en la iglesia Trinity", "c10_trinity", "Iglesia Trinity", dur=3.6, x=.80, y=.60, tam=380),
    av("Píramo y Tisbe", "Obra de teatro", "Little Lamplight · no salió nada bien", dur=3.6),

    # ================= 11 · MOIRA BROWN
    cap("Capítulo once", 11, "Moira Brown", "El libro que cruzó el continente"),
    cam("te usaba de conejillo de indias", "c11_moira", "Moira Brown", dur=3.8, x=.16, y=.45, tam=300),
    pv("la Guía de supervivencia del Yermo", "c11_guia", "Guía de supervivencia", dur=3.6, x=.80, y=.60, tam=340),
    ob("el libro se publicó", "El libro se publicó", "Final canónico: gurú de la supervivencia", hecho=True, dur=4.2, x=.70, y=.40),
    rel("hay revistas de la guía", "c11_revista", "La guía en 2287", "Defensa · caza · cultivo", dur=4.6, x=.74, y=.50, tam=500),

    # ================= 12 · THREE DOG
    cap("Capítulo doce", 12, "Three Dog y Galaxy News Radio", "La buena lucha"),
    cam("Three Dog seguía al aire", "c12_threedog", "Three Dog", dur=3.8, x=.16, y=.64, tam=300),
    cam("Travis, el locutor de la radio", "c12_travis", "Travis Miles", dur=3.6, x=.84, y=.64, tam=300),
    mg(F.radio(["Galaxy News Radio", "Radio Diamond City", "Radio Yermo"], 1, "Siempre hay que pelear la buena lucha"),
       "Es la frase de Three Dog", ("la emisora está apagada|fin", .2), [], "radio GNR", y=.40),
    av("contratan a la Compañía Talon", "Compañía Talon", "Contratada para tomar la emisora", dur=3.8),
    pv("contratan a la Compañía Talon", "c12_talon", "Compañía Talon", dur=3.8, x=.80, y=.60, tam=360),
    ob("te lleva de vuelta a Washington", "Vuelve a Washington", "La única misión de Fallout 4 que lo hace", dur=4.2),

    # ================= SUSCRIPCIÓN
    mg(F.radio(["Radio Yermo"], 0, "Parte de radio"), "Antes de los dos últimos", ("un parte de radio|fin", .2), [], "radio parte", y=.30),
    mg(F.rejilla("De cada 100 que escuchan Radio Yermo", 100, 3, "Solo 3 están suscritos"), "De cada cien personas",
       ("queda en el Yermo|fin", .3), ["tres están suscritas"], "rejilla subs", y=.46),
    ob("suscribirte es lo único gratis", "Suscríbete a Radio Yermo", "Lo único gratis del Yermo", dur=4.4, y=.72),

    # ================= 13 · EL DEL REFUGIO 101
    cap("Capítulo trece", 13, "El del Refugio 101", "¿Y tú?"),
    pv("El protagonista de Fallout tres", "c13_wanderer", "El del Refugio 101", dur=4.0, x=.80, y=.60, tam=420),
    ad("Lo único que confirman los juegos", "El del Refugio 101", ["Agua: *?*", "Ciudadela: *?*", "Libro de Moira: *?*", "Héroe: *?*"],
       ["Agua: *limpia*", "Ciudadela: *en pie*", "Libro de Moira: *publicado*", "Héroe: *sin datos*"], dur=8.0, y=.30),
    pv("hay una ventaja que se llama", "c13_ventaja", "Lone Wanderer", dur=3.6, x=.80, y=.60, tam=340),
    pv("Salvaste a toda la capital", "c13_refugio101", "Refugio 101", dur=3.6, x=.20, y=.60, tam=380),

    # ================= 14 · LIBERTY PRIME
    cap("Capítulo catorce", 14, "Liberty Prime", "Destruido, reconstruido… y en la serie"),
    rel("marcha sobre el Jefferson Memorial", "c14_prime", "Liberty Prime", "Fallout 3", dur=4.2, x=.76, y=.52, tam=480),
    cam("el escriba Rothchild", "c14_rothchild", "Escriba Rothchild", dur=3.6, x=.16, y=.64, tam=300),
    mg(F.anios([(2277, "Destruido"), (2287, "Mark II")], "LIBERTY PRIME", foco=1), "Tardaron diez", ("Ahora se llama Liberty Prime Mark dos|fin", .3),
       ["Tardaron diez", "Ahora se llama Liberty Prime"], "Prime años", y=.22),
    mapa(CW, "Commonwealth", [pt(CW, "boston_airport", "Aeropuerto de Boston", "meta", "c14_prime")],
         "lo reconstruye sin planos", ("en Alaska|fin", .2), ["lo reconstruye sin planos"], "Aeropuerto de Boston", lado=.30,
         entrada="foco", x=.72, y=.66, ancho=720),
    pv("los Caballeros de San Fernando", "c14_sanfernando", "Caballeros de San Fernando", dur=3.8, x=.20, y=.60, tam=360),
    av("Liberty Prime Alfa", "Planos: Liberty Prime Alfa", "Serie · temporada 2", dur=3.6),

    # ================= EPÍLOGO 2296
    mg(F.anios([(2277, "Fallout 3"), (2287, "Fallout 4"), (2296, "La serie")], "EPÍLOGO", foco=2), "Y el epílogo",
       ("apenas podía cuidarse sola|fin", .3), ["Y el epílogo"], "epílogo años", y=.28),
    ad("está partida en docenas", "Hermandad del Acero", ["*Disminuida*", "Manda: *Costa Oeste*", "Un dirigible"],
       ["*Docenas* de capítulos", "Manda: *la Commonwealth*", "Una *flota*"], dur=9.0, y=.30, cab_a="2277", cab_d="2296"),
    pv("Sus órdenes llegan en dirigibles", "ep_guerra", "La flota", dur=4.0, x=.78, y=.60, tam=440, marco="polaroid"),
    cam("su enviado se apellida Harkness", "ep_xander", "Xander Harkness", dur=3.6, x=.16, y=.64, tam=300, foco=(.55, .35, 2.6)),
    cam("la Elder de Yosemite", "ep_mcrae", "Elder McRae", dur=3.6, x=.84, y=.64, tam=300),
    ob("hay un Elder Maxson al frente", "Elder Maxson · 2296", "La serie no dice el nombre de pila", dur=4.6),
    zoom("Así que esa es la respuesta", ("una moto#2|fin", .4), 1.14),

    # ================= CIERRE
    ob("qué quieres ver en el remaster", "Comenta: ¿qué quieres en el remaster?", "Todos los comentarios se leen", dur=5.0),
    rel("el canal hermano es Crónicas", "tamriel_canal", "Crónicas de Tamriel", "El canal hermano", dur=5.0, x=.74, y=.50, tam=480),
    mg(F.radio(["Radio Yermo"], 0, "Fin de la transmisión"), "Esto fue Radio Yermo", ("siguen sonando|fin", .2), [], "radio despedida",
       y=.46),
]

# ---- SFX del JUEGO (banco nucleo/datos/sfx_juego/fallout4/ → sfx/*.mp3), solo en momentos clave
_NUM = ["uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce", "trece", "catorce"]
PISTAS = [dict(sfx="pipboy", en="Capítulo " + n, vol=.30) for n in _NUM]
PISTAS += [dict(sfx="terminal", en="La respuesta está escondida", vol=.30), dict(sfx="terminal", en="Primero murió el Elder", vol=.30),
           dict(sfx="terminal", en="Una terminal del Ferrocarril", vol=.30), dict(sfx="terminal", en="hay una nota escondida", vol=.30),
           dict(sfx="lugar_descubierto", en="El Prydwen salió de la Base", vol=.22),
           dict(sfx="lugar_descubierto", en="Sacaste el kit G.E.C.K.", vol=.22),
           dict(sfx="mision_completada", en="sigue siendo el cuartel general", vol=.22),
           dict(sfx="mision_completada", en="el libro se publicó", vol=.22),
           dict(sfx="geiger", en="Y en el Cráter de Átomo", vol=.30),
           dict(sfx="subir_nivel", en="lo nombraron Elder", vol=.24),
           dict(sfx="vats", en="A los trece mató solo", vol=.32)]
