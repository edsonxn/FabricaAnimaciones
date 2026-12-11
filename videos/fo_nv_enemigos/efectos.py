# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «15 ENEMIGOS ocultos de New Vegas que casi nadie vio» (SECUENCIA YT, Radio Yermo, 7.º largo, 10-dic-2026).
REGLA DE ORO (tes_secretos_40) + receta del canal: kit Pip-Boy `nucleo/mg_fo.py` con 4 animaciones NUEVAS (R48, 10-dic):
`F.tamanos` (criaturas a escala sobre una regla: geco ×2, reina más grande que un Corvega), `F.interruptor` (la casilla
YERMO SALVAJE que enciende lo que solo existe con el rasgo y tacha lo de sin él), `F.brujula` (barra de brújula del HUD donde
la madriguera no tiene marcador) y `F.ramas` (árbol de consecuencias de los misiles de la Divisoria: Royez / Gaius Magnus).
Tomas de mapa = Kit ATLAS 3D (atlas/tomas.py → atlas/final/<n>.mp4 con el HUD); sin MG encima de ellas (llevan su HUD).
Del kit vuelven con cambios (nunca idénticas a fo_mojave_despues / fo_commonwealth_despues): puesto con cabecera «SIN
MARCADOR», radio con frecuencias nuevas, antes/después «PRIMERA LISTA → ESPÉCIMEN 73», terminal de archivos recortados.
    python fab.py fo_nv_enemigos fx --seco      FAB_FX_FINAL=1 python fab.py fo_nv_enemigos fx hoja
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
    return mg_en(F.puesto(n, titulo, sub, cab="SIN MARCADOR"), en, 3.8, f"puesto {n}", y=y)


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
    # ================= GANCHO (intro_1..intro_3 = toma Atlas T1, sin MG encima)
    mg(F.radio(["Radio Yermo", "Mr. New Vegas", "Black Mountain", "Frecuencia sin nombre"], 0, "Transmitiendo desde Black Mountain"),
       "Buenos días, Mojave", ("para no despertar a nadie|fin", .2), [], "radio saludo", y=.46),
    cam("una cabeza de oso disecada", "e2_royez", "Coronel Royez", dur=3.6, x=.82, y=.62),
    term("quince enemigos ocultos", ["> BUSCAR: ENEMIGOS SIN MISIÓN", "> RESULTADOS: 15", "> REPETIDOS DE LA PRIMERA LISTA: 0"],
         dur=5.2, titulo="RADIO YERMO · ARCHIVO", y=.70),

    # ================= 15 · REY ACECHADOR DEL LAGO (p15_1..p15_2 = Atlas T2)
    pu("Número quince", 15, "El rey acechador del lago", "Cuevas de Camp Guardian"),
    av("entran en frenesí", "FRENESÍ", "Los acechadores se atacan entre ellos", icono="rad", dur=3.4),
    rel("Muere el rey", "e15_rey_rec", "Rey acechador del lago", "Nivel 18 · 300 PS", dur=4.6, x=.78, y=.50),

    # ================= 14 · SUPERVISORA DEL REFUGIO 34 (p14_1..p14_2 = Atlas T3)
    pu("Número catorce", 14, "La Supervisora del Refugio 34", "Despacho del supervisor"),
    cam("La Supervisora del Refugio treinta y cuatro", "e14_supervisora_cara", "La Supervisora", dur=2.8, x=.82, y=.62, zoom=1.2),
    fi("Tiene novecientos puntos de vida", "Supervisora del Refugio 34",
       [("PS", "900"), ("Ataque", "Explosión de radiación"), ("Cura", "+1 PS cada 10 rads")],
       "Más vida que *cualquier* otro necrófago del Mojave", dur=6.0),
    cam("Doscientos años después", "e14_supervisora_rec", "La Supervisora", dur=3.8, x=.18, y=.64, zoom=2.6),

    # ================= 13 · GECO DE FUEGO LEGENDARIO (p13_1 = Atlas T4)
    pu("Número trece", 13, "El geco de fuego legendario", "Caverna Fire Root"),
    # NUEVA: tamanos — el normal en silueta y el legendario al doble
    mg(F.tamanos("Geco de fuego legendario", [(P("e13_geco_rec"), .5, "geco de fuego", True),
                                               (P("e13_geco_rec"), 1.0, "legendario", False)], nota="×2"),
       "uno de los cinco legendarios", ("los normales|fin", .3), ["un geco de fuego", "el doble", "los normales"],
       "tamaños geco", y=.42),
    fi("Nivel veinticinco", "Geco de fuego legendario", [("Nivel", "25"), ("PS", "385"), ("Mordisco", "115")], dur=4.2),
    botin("si lo matas, ocho de cada diez", "Geco de fuego legendario", ["Piel de geco de fuego legendario"], dur=3.6),
    cont(("ocho de cada diez", .4), 80, "%", "Suelta su piel", dur=3.0, x=.24, y=.30),
    pv("un gnomo de jardín malvado", "e13_gnomo", "Gnomo malvado", dur=3.6, x=.20, y=.62, tam=360),
    com("Antoine nos dejó su reseña", "UgzCnvCAvsY1nHOmnxp4AaABAg", dur=9.0),
    rel("El geco es el jefe", "e13_geco_rec", "El jefe de la cueva", None, dur=3.6, x=.78, y=.52, tam=480),
    pv("el gnomo es el que da miedo", "e13_gnomo", "El que da miedo", dur=3.2, x=.24, y=.55, tam=460),   # sin clip del gnomo (§R69): pegatina GRANDE

    # ================= 12 · ROEDORES DE TAMAÑO POCO CORRIENTE
    pu("Número doce", 12, "Roedores de tamaño poco corriente", "Solo con Yermo Salvaje"),
    # NUEVA: interruptor del rasgo
    mg(F.interruptor(["Roedores de tamaño poco corriente"], ["Ratas gigantes de siempre"]),
       "Solo existen si", ("nunca los vas a ver|fin", .3), ["elegiste el rasgo Yermo Salvaje", "Wild Wasteland"],
       "interruptor ratas", y=.40),
    pv("Viven en la cueva Broc Flower", "e12_cueva", "Cueva Broc Flower", dur=3.4, x=.20, y=.62, tam=380),
    mg_en(F.escala("Roedor de tamaño poco corriente", ["rata gigante", "×1,5", "×2"], 0.0, 1.0, cab="TAMAÑO",
                   sub_a="Normal", sub_b="Hasta el doble"), "una vez y media", 3.0, "escala roedor", y=.30,
          marcas=[("una vez y media", .2)]),
    fi("Nivel doce", "Roedor de tamaño poco corriente", [("Nivel", "12"), ("PS", "125"), ("Mordisco", "50")], dur=4.4),
    holo("La princesa prometida", "ARCHIVO: HOMENAJE",
         ["La princesa prometida (1987)", "R.O.U.S.: *Rodents Of Unusual Size*", "El pantano de fuego"], dur=6.2),
    com("Kris nos contó", "Ugx3M909ohFE_0VyAA14AaABAg", dur=9.5),
    pv("A alguien en el estudio", "e12_rata", "Rata gigante", dur=3.4, x=.78, y=.60, tam=420),

    # ================= 11 · HORMIGA GIGANTE REINA (p11_1..p11_2 = Atlas T5)
    pu("Número once", 11, "La hormiga gigante reina", "Granja al sur del campamento McCarran"),
    av("feromonas de hormiga reina", "Feromonas de hormiga reina", "Solo las suelta ella", icono="ok", dur=3.6),
    rel(("ningún otro bicho tiene", -.2), "e11_reina_rec", "Hormiga gigante reina", "Nivel 17 · 450 PS", dur=3.8, x=.78, y=.52),
    com("TITANEX escribió", "UgytrLOxkDRGUyDYVM94AaABAg", dur=9.0),
    pv("vive debajo de una granja", "e11_hormiguero", "El hormiguero", dur=3.6, x=.20, y=.62, tam=400),

    # ================= 10 · ESPÉCIMEN 73
    pu("Número diez", 10, "Espécimen 73", "Old World Blues · Big MT"),
    pv("laboratorio de empalme", "e10_lab", "Laboratorio Z-14", dur=3.6, x=.20, y=.62, tam=400),
    pv("hay un cazador encerrado", "e10_cazador", "Cazador", dur=3.0, x=.80, y=.60, tam=380),
    mg_en(F.antes_despues("Cazador", ["Cazador legendario", "*400* PS", "Nivel 25"], ["Espécimen 73", "*675* PS", "Nivel 50"],
                          cab_a="PRIMERA LISTA", cab_d="OLD WORLD BLUES"), "En nuestra primera lista", 11.6,
          "antes/después cazador", y=.32, marcas=[("Este tiene", 0), ("Nivel cincuenta", .2)]),
    av("una mejora para el autodoc", "Implante M-5", "Mejora para el autodoc", icono="ok", dur=3.2),
    botin("la pieza con el nombre más largo", "Espécimen 73", ["Oscilador triradial de valencia atómica"], dur=4.4),
    rel("un oscilador triradial", "e10_oscilador_rec", None, None, dur=3.6, x=.22, y=.56, tam=420),
    com("Clfontana nos corrigió", "UgxdE_NaddoB9FC8szl4AaABAg", dur=10.0),

    # ================= 9 · REINA EXCARVADORA
    pu("Número nueve", 9, "La reina excarvadora", "Lonesome Road · la Divisoria"),
    pv("la Cueva del Abaddon", "e9_cueva", "Cueva del Abaddon", dur=3.6, x=.20, y=.62, tam=400),
    fi("la única reina de los excarvadores", "Reina excarvadora", [("Nivel", "45"), ("PS", "475")], dur=4.2),
    pv("la única reina de los excarvadores", "e9_excarvador", "Su especie: excarvador", dur=3.4, x=.22, y=.60, tam=340),
    cont("ciento setenta y cinco de daño", 175, "de daño", "Un solo golpe", dur=3.6, x=.74, y=.32),
    term("Abaddon es el nombre", ["> ABADDON", "> «El ángel del abismo»", "> Apocalipsis 9:11"], dur=5.0, titulo="BIBLIOTECA DE LA DIVISORIA"),

    # ================= 8 · ACECHADOR NOCTURNO LEGENDARIO
    pu("Número ocho", 8, "El acechador nocturno legendario", "Bloodborne Cave"),
    pv("En Bloodborne Cave", "e8_cueva", "Bloodborne Cave", dur=3.6, x=.20, y=.62, tam=400),
    ob("hay una llave", "Recoge la llave junto a la hoguera", dur=3.2),
    fi("el legendario con menos vida", "Acechador nocturno legendario", [("PS", "250"), ("Mordisco", "100"), ("Veneno", "60 s")],
       "El legendario con *menos* vida del juego", dur=6.0),
    pv("Amigo de los animales", "e8_amigo", "Amigo de los animales", dur=3.6, x=.22, y=.58, tam=400),
    av(("no te ataca", -.4), "No te ataca", "Ventaja: Amigo de los animales", icono="ok", dur=3.0, x=.70, y=.13),
    rel("basta con caerle bien", "e8_acechador_rec", "Acechador nocturno legendario", None, dur=3.6, x=.78, y=.52, tam=480),

    # ================= 7 · MUTASCORPIUS REINA (p7_1 = Atlas T6)
    pu("Número siete", 7, "La Mutascorpius reina", "Lecho seco al sur de Nipton Road"),
    # NUEVA: brújula del HUD sin marcador
    mg(F.brujula([(140, "Nipton Road"), (205, "Nipton")], (172, "Madriguera"), rumbo_de=110),
       "Es una madriguera", ("más grande que un Corvega", -.3), [("Es una madriguera", .6)], "brújula madriguera", y=.16),
    mg(F.tamanos("Mutascorpius reina", [(P("e7_corvega_rec"), .34, "Corvega", False), (P("e7_reina"), 1.0, "reina", False)],
                 cab="ESCALA DEL YERMO", nota="2 en el Mojave"),
       "más grande que un Corvega", ("durante una misión|fin", .2), [("más grande que", 0), "un Corvega"], "tamaños reina", y=.44),
    fi("es de nivel nueve", "Mutascorpius reina", [("Nivel", "9"), ("PS", "200"), ("Veneno", "10 s")], "Tanto tamaño, y nivel *nueve*",
       dur=5.4),
    pv("los mutascorpios albinos", "e7_albino", "Mutascorpio albino (Fallout 3)", dur=3.6, x=.80, y=.60, tam=360),
    com("Joel nos escribió", "UgxQGm7PnB2lGdprCjd4AaABAg", dur=8.0),
    term("si compraste Broken Steel", ["> MUTASCORPIO ALBINO", "> FALLOUT 3 + BROKEN STEEL: SÍ", "> FALLOUT 3 SIN EXPANSIÓN: 0",
                                       "> NEW VEGAS: 0"], dur=6.0, titulo="CENSO DE CRIATURAS"),

    # ================= 6 · IRONBELLY
    pu("Número seis", 6, "Ironbelly", "Old World Blues · estación X-17"),
    pv("Señor Agallas con nombre propio", "e6_ironbelly", "Ironbelly", dur=3.8, x=.20, y=.60, tam=420),
    fi("Nivel cincuenta, seiscientos setenta y cinco", "Ironbelly", [("Nivel", "50"), ("PS", "675"), ("Armas", "Lanzallamas + plasma")],
       dur=5.0),
    botin("siempre suelta un arma rarísima", "Ironbelly", ["Hacha arrojadiza de inversión protónica (5)"], dur=4.0),
    rel("inversión protónica", "e6_hacha_rec", None, None, dur=2.0, x=.24, y=.56, tam=440),
    com("Bruno dijo", "UgzcmKGNN8MKVDo0UKV4AaABAg", dur=8.5),

    # ================= 5 · ARNÉS DEL Y-17
    pu("Número cinco", 5, "Arnés de lesiones maestro del Y-17", "Old World Blues · centro X-12"),
    ob("los pisos de abajo solo se abren", "Consigue la mejora en otro laboratorio", dur=3.6),
    pv("el señor Harris", "e5_arnes", "El señor Harris", dur=4.0, x=.20, y=.60, tam=420),
    holo("Harris se atragantó", "REGISTRO DEL Y-17",
         ["Harris se atraganta con una semilla de calabaza", "El arnés toma el control de su cuerpo", "Ataca a sus compañeros"],
         dur=8.0),
    rel("la pistola ciberperro", "e5_k9000_rec", "Pistola ciberperro K9000", "Dispara ladridos", dur=4.4, x=.76, y=.50),

    # ================= SUSCRIPCIÓN
    cont("mil seiscientos oyentes", 1600, "oyentes", "Suscritos", dur=3.6, x=.74, y=.30),
    mg_en(F.rejilla("De cada 100 oyentes", 100, 3, "97 no están suscritos · un botón"), "de cada cien personas", 5.4,
          "rejilla oyentes", y=.42),

    # ================= 4 · ATRACADORAS DE MAUD
    pu("Número cuatro", 4, "Las atracadoras de Maud", "Freeside · solo con Yermo Salvaje"),
    pv("Cerulean Robotics", "e4_cerulean", "Cerulean Robotics", dur=3.4, x=.80, y=.60, tam=380),
    pv("te asaltan tres abuelitas", "e4_abuelas", "Maud, Ruth e Ida", dur=4.6, x=.22, y=.60, tam=440),
    fi("Se llaman la malvada Maud", "Las atracadoras de Maud",
       [("Maud", "la malvada"), ("Ruth", "la rencorosa"), ("Ida", "la colérica")], dur=4.6),
    term("en los archivos del juego", ["> ARCHIVOS DEL JUEGO", "> MAUD ........ OK", "> RUTH ........ OK", "> IDA ......... OK",
                                       "> CATTY CLARA . RECORTADA"], dur=5.4, titulo="GECK · ARCHIVOS"),
    av("un sketch de Monty Python", "Homenaje", "«Hell's Grannies» · Monty Python", dur=3.6),
    com("Darwin nos defendió", "UgzsTGUSw3_URd5URvh4AaABAg", dur=8.5),
    pv("Mr. New Vegas es una inteligencia artificial", "e4_mrnewvegas", "Mr. New Vegas", dur=3.6, x=.20, y=.62, tam=320),
    cam("que creó el señor House", "e4_house", "Señor House", dur=3.4, x=.80, y=.64),

    # ================= 3 · EL FANTASMA DE ELLA
    pu("Número tres", 3, "El fantasma de Ella", "Honest Hearts · cañón Zion"),
    com("Mekate nos reclamó", "Ugx_UVJAi5Z4QYwcjDp4AaABAg", dur=7.0),
    pv("En el cañón Zion", "e3_zion", "Cañón Zion", dur=3.4, x=.20, y=.62, tam=380),
    pv("té de datura sagrada", "e3_datura", "Raíz de datura sagrada", dur=2.0, x=.80, y=.60, tam=320),
    fi("Nivel treinta y cinco", "El fantasma de Ella", [("Nivel", "35"), ("PS", "550"), ("Al dispararle", "Se divide")], dur=5.0),
    holo("La leyenda dice", "LEYENDA DE LOS SORROWS",
         ["Una niña murió en la cueva", "antes de recibir su nombre", "La tribu cree que la niña y el oso son uno"], dur=7.0),
    cam("Josh Sawyer, el director del juego", "e3_sawyer", "Josh Sawyer", dur=4.0, x=.18, y=.62),
    rel("Lo del fuego ya es cosa tuya", "e3_fantasma", "El fantasma de Ella", None, dur=3.6, x=.76, y=.50, tam=500),

    # ================= 2 · CORONEL ROYEZ / GAIUS MAGNUS
    pu("Número dos", 2, "El coronel Royez", "Lonesome Road · Long 15"),
    cam("Ulises te deja elegir", "e2_ulises", "Ulises", dur=2.0, x=.16, y=.64, zoom=1.6),
    # NUEVA: ramas — los misiles y sus dos jefes
    mg(F.ramas("Misiles de la Divisoria", [("Contra la RNC", "Long 15: coronel Royez", P("e2_royez"), True),
                                          ("Contra la Legión", "Dry Wells: Gaius Magnus", P("e2_magnus"), True),
                                          ("No lanzar", "Ninguno de los dos", None, False)]),
       "lanzar los misiles nucleares", ("con toda su unidad|fin", .2), [("lanzar los misiles", .4), ("de la Divisoria", 0), ("o no", 0)],
       "ramas misiles", y=.44),
    fi("setecientos noventa puntos", "Coronel Royez", [("Nivel", "50"), ("PS", "790"), ("Arma", "Lanzaplasma")],
       "Se regenera con la radiación", dur=5.4, x=.26, y=.36),
    rel("la Sierra Abrasada", "e2_sierra_rec", "Sierra Abrasada", "Servoarmadura única", dur=4.4, x=.78, y=.50),
    cam("el centurión Gaius Magnus", "e2_magnus", "Gaius Magnus", dur=3.6, x=.80, y=.64),

    # ================= 1 · LOS ALIENÍGENAS
    pu("Número uno. Los alienígenas", 1, "Los alienígenas del Mojave", "Colina al norte de la granja Horowitz"),
    pv("Mothership Zeta", "e1_zeta", "Mothership Zeta (Fallout 3)", dur=3.6, x=.78, y=.60, tam=480),
    pv("esperan tres alienígenas", "e1_alien", "Alienígena", dur=3.6, x=.20, y=.60, tam=360),
    fi("su capitán, de nivel veinte", "Capitán alienígena", [("Nivel", "20"), ("PS", "400")], dur=4.0),
    rel("bláster alienígena y más", "e1_blaster_rec", "Bláster alienígena", "+100 células alienígenas", dur=4.4, x=.76, y=.48),
    av("Te dispara con una pistola láser", "Pistola láser", "El arma que de verdad usa", dur=3.0),
    av("No hablan", "Sin voz · sin pasos", "Los únicos alienígenas del juego", dur=3.4, x=.70, y=.13),
    # NUEVA (2.º uso, otra cara): interruptor con premio a cada lado
    mg(F.interruptor(["Tres alienígenas", "Bláster alienígena"], ["Cuatro mercenarios", "Rifle Gauss YCS/186"], enciende=False),
       "sin el rasgo", ("Nunca las dos cosas|fin", .3), ["sin el rasgo", "cuatro mercenarios", "el YCS"], "interruptor alienígenas",
       y=.40),
    mg_en(F.antes_despues("Capitán alienígena", ["*Bláster* alienígena", "+100 células"], ["*Pistola* láser", "la de repuesto"],
                          cab_a="LO QUE LLEVA", cab_d="LO QUE USA"), "el arma más poderosa del universo", 4.6, "arsenal capitán", y=.42,
          marcas=[("y pelean", 0), ("de repuesto", 0)]),

    # ================= CIERRE
    ob("cuántos encontraste tú", "Comenta: ¿cuántos encontraste?", "¿Con Yermo Salvaje o sin él?", dur=5.0),
    com("DRIVER nos escribió", "Ugwtl_H2CsaOF80myOt4AaABAg", dur=7.5),
    av("en Crónicas de Tamriel", "Crónicas de Tamriel", "Lo que Skyrim no te dice", dur=4.0, x=.70, y=.13),
    pv("si una abuelita te sonríe", "gen_wildwasteland", "Yermo Salvaje", dur=4.0, x=.78, y=.58, tam=360),
]

# ---------------------------------------------------------------- TOMAS 3D del Kit Atlas (atlas/final/<n>.mp4 = render + HUD)
_LUGARES = {   # 10-dic, de la sesión del Atlas (ESTADO § Atlas)
    "T1_gancho": "Long 15 → colina N de la granja Horowitz → Zion (Ghost Den)",
    "T2_guardian": "Guardian Peak · lago Mead (cuevas de Camp Guardian)",
    "T3_refugio34": "Refugio 34 (despacho del Supervisor)",
    "T4_fireroot": "mina Searchlight East → caverna Fire Root",
    "T5_hormiguero": "sur de McCarran → hormiguero",
    "T6_agujero": "parada de Nipton Road → Ivanpah, lecho seco",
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

# ---- SFX del JUEGO debajo del Locutor (pipboy/terminal del banco; jingles ORIGINALES de New Vegas en sfx/nv_*.mp3)
_NUM = ["quince", "catorce", "trece", "doce", "once", "diez", "nueve", "ocho", "siete", "seis", "cinco", "cuatro", "tres", "dos",
        "uno"]
PISTAS = [dict(sfx="pipboy", en="Número " + n, vol=.80) for n in _NUM]
PISTAS += [dict(sfx="terminal", en="quince enemigos ocultos", vol=1.0), dict(sfx="terminal", en="Abaddon es el nombre", vol=1.0),
           dict(sfx="terminal", en="en los archivos del juego", vol=1.0),
           dict(sfx="geiger", en="se cura un punto", vol=1.0)]
PISTAS += [dict(sfx="nv_mision_actualizada", en="hay una llave", vol=1.0),
           dict(sfx="nv_mision_nueva", en="Rito de iniciación", vol=1.0),
           dict(sfx="nv_subir_nivel", en="feromonas de hormiga reina", vol=1.0),
           dict(sfx="nv_buena_reputacion", en="no te ataca", vol=1.0)]
