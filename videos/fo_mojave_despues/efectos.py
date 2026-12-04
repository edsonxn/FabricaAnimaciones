# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Fallout New Vegas: qué pasó con el Mojave DESPUÉS» (SECUENCIA YT, Radio Yermo, 5.º largo, 3-dic-2026).
REGLA DE ORO (tes_secretos_40) + receta del canal: kit Pip-Boy `nucleo/mg_fo.py` con 3 animaciones NUEVAS (R48, 3-dic):
`F.escala` (DATOS > REPUTACIÓN hecha regla: cómo estaba en 2281 → cómo está en 2296), `F.tragaperras` (rodillos de un casino
del Strip: qué final es canon, en qué año cayó Shady Sands) y `F.divisas` (lo que vale cada victoria en 2296).
Tomas de mapa = Kit ATLAS 3D (atlas/tomas.py → atlas/final/<n>.mp4 con el HUD), intercaladas con clips reales (U13).
Del kit vuelven con cambios (nunca idénticas a fo_yermo_capital / fo_enemigos_ocultos): radio con las emisoras de New Vegas,
cabecera «15 AÑOS DESPUÉS», botín para los créditos y la suscripción, terminal de House, objetivos que se cumplen.
    python fab.py fo_mojave_despues fx --seco      FAB_FX_FINAL=1 python fab.py fo_mojave_despues fx hoja
"""
import json
import os

import mg_fo as F
import peg_estilos as PE

CAMARA = {}   # el recorte de los subtítulos del juego va en guion.SECUENCIA["recorte_por"]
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


def cam(en, slug, nombre=None, dur=3.2, x=.16, y=.66, tam=300, zoom=2.2):
    """Camafeo de personaje con la CARA (R44): foco en el centro de cara medido (pegatinas/_caras.json)."""
    cx, cy = _CARAS.get(slug, (.5, .22))
    return dict(tipo="mg", fn=PE.camafeo(P(slug), nombre, tam, (cx, cy, zoom), tema=TEMA_PEG), en=en, dur=dur, x=x, y=y,
                sale=.3, nombre="pegatina " + slug, ver=1.0)


def com(en, id_com, dur=7.0, x=.34, y=.30, giro=-2.0):
    """Tarjeta del comentario (R18/R50), dentro de su capítulo."""
    return dict(tipo="mg", fn=F.pegatina(P("com_" + id_com), None, 760, giro=giro), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina com_" + id_com, ver=1.0)


def mg(fn, de, a, marcas, nombre, x=.5, y=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def mg_en(fn, en, dur, nombre, x=.5, y=.5, marcas=None):
    d = dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)
    if marcas:
        d["marcas"] = list(marcas)
    return d


def cap(en, n, titulo, sub, y=.30):
    """Entrada de cada capítulo (DATOS > MISIONES del Pip-Boy) con la cabecera de este video."""
    return mg_en(F.puesto(n, titulo, sub, total=14, cab="15 AÑOS DESPUÉS"), en, 3.8, f"capítulo {n}", y=y)


def ob(en, texto, sub=None, hecho=False, dur=3.6, x=.30, y=.20, marca=1.4, **kw):
    fn = F.objetivo(texto, sub, hecho=hecho, **kw)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG objetivo " + texto, ver=1.0,
                **({"marcas": [(en, marca)]} if hecho else {}))


def av(en, texto, sub=None, icono=None, dur=3.2, x=.30, y=.13):
    return mg_en(F.aviso(texto, sub, icono=icono), en, dur, "aviso " + texto, x=x, y=y)


def cont(en, valor, unidad, titulo, desde=0, dur=3.4, x=.76, y=.30):
    return mg_en(F.contador(valor, unidad, titulo, desde=desde), en, dur, "contador " + titulo, x=x, y=y)


def term(en, lineas, dur=5.0, titulo="ROBCO INDUSTRIES (TM) TERMLINK", y=.76, x=.5):
    return mg_en(F.terminal(lineas, titulo), en, dur, "terminal " + lineas[0], x=x, y=y)


def ad(en, nombre, antes, despues, dur=6.4, y=.30, x=.5, **kw):
    return mg_en(F.antes_despues(nombre, antes, despues, cab_a="NEW VEGAS · 2281", cab_d="LA SERIE · 2296", **kw), en, dur,
                 "antes/después " + nombre, x=x, y=y)


def holo(en, titulo, lineas, autor=None, dur=6.0, y=.78, x=.5, **kw):
    return mg_en(F.holocinta(titulo, lineas, autor, **kw), en, dur, "holocinta " + titulo, x=x, y=y)


def botin(en, titulo, objetos, elegido, dur=5.0, x=.80, y=.40):
    return mg_en(F.botin(titulo, objetos, elegido), en, dur, "botín " + titulo, x=x, y=y)


def zoom(de, a, cuanto=1.15, cx=0.0, cy=0.0):
    return dict(tipo="zoom", de=de, a=a, cuanto=cuanto, entra=.6, sale=.4, cx=cx, cy=cy)


FX = [
    # ================= GANCHO
    mg(F.radio(["Radio Yermo", "Radio New Vegas", "Black Mountain"], 0, "Transmitiendo con vista al Strip"), "Buenos días, Mojave",
       ("O a lo que queda de él|fin", .2), [], "radio saludo", y=.46),
    # NUEVA: tragaperras — los cuatro finales y ninguno canon
    mg(F.tragaperras("¿Quién se quedó con el Mojave?", ["RNC", "LEGIÓN", "HOUSE", "NADIE"], ["?", "?", "?"],
                     sello="EL JUEGO NO LO DIJO"),
       "tú decidías quién se quedaba", ("cuál era el bueno|fin", .5), ["la Legión de César", "o nadie", "nunca dijo cuál"],
       "tragaperras finales", y=.40),
    # (3-dic) quitado pv «Pero la serie sí enseña» → i_serie_t2: el mismo póster ya sale en la toma T1 (25,4-27,7 s), 8 s antes
    # 3-dic (promesas): tam 340 → 440, la bomba se veía chica sobre el cartel del clip
    pv("Una capital borrada por una bomba", "c1_caida", "Shady Sands", dur=2.8, x=.20, y=.58, tam=600, marco="clasico", salida="funde"),  # 4-dic revisar-master #17: el hongo se veía de 65 px y el pergamino se rompía sobre el Necrófago
    cam("Un robot que pasó diez años", "c5_victor", "Víctor", dur=3.0, x=.30, y=.62, tam=290),
    pv("Y una nota de César", "c13_legado", "El Legado", dur=3.4, x=.82, y=.62, tam=290),

    # ================= LÍNEA DE TIEMPO (NUEVA: F.escala como regla de años)
    mg(F.escala("El Mojave", ["2281 · NEW VEGAS", "2287 · FALLOUT 4", "2296 · LA SERIE"], 0.0, 1.0, cab="FECHAS",
                sub_a="El Mensajero · la presa", sub_b="Temporada 2 · julio", sello="15 AÑOS DE HUECO"),
       "Primero, las fechas", ("Quince años de hueco|fin", .6), ["La segunda temporada de la serie", "Quince años de hueco"],
       "escala fechas", y=.80),   # hoja FINAL 2 (3-dic): y=.30 cruzaba las caras de Benny y los Khan
    # 3-dic (promesas): la voz nombra la batalla y el clip es Benny → foto de la batalla
    pv("la Segunda Batalla de la Presa Hoover", "l_batalla_presa", "2.ª Batalla de la Presa", dur=3.4, x=.90, y=.16, tam=360, estancia="flota"),  # 4-dic revisar-master #15: en y=.48 tapaba la cabeza del de la derecha
    av("ni Fallout cuatro ni Fallout setenta y seis", "Fallout 4 y 76: cero sobre el Mojave", "Ni una sola palabra", dur=3.6),
    # 3-dic (rev. 41): la fuente (nota de Bethesda, 17-jul-2026) dice «remaster», no «remake»
    pv("está rehaciendo New Vegas", "i_fnv", "New Vegas · REMASTER anunciado", dur=3.4, x=.78, y=.58, tam=400),

    # ================= 1 · SHADY SANDS (c1_1 = toma T2 del Atlas)
    cap("Capítulo uno", 1, "Shady Sands", "La capital perdida", y=.78),
    cam("Hank MacLean manda", "c1_hank", "Hank MacLean", dur=3.4, x=.16, y=.64),
    # (3-dic) quitado pv «un mecánico mete a su hijo» → c1_shady: la misma foto ya sale en la toma T2 (103-107 s) y aquí
    # corre el clip de la serie
    pv("es Maximus", "c1_maximus", "Maximus", dur=3.4, x=.84, y=.64, tam=330),
    # NUEVA: tragaperras — tres fuentes, tres fechas
    mg(F.tragaperras("¿Cuándo cayó Shady Sands?", ["2277", "2281", "DESPUÉS", "2291", "+20 AÑOS"], ["2277", "DESPUÉS", "2291"],
                     sello="NI LA SERIE SE LO SABE"),
       "¿Y cuándo pasó?", ("hace más de veinte años|fin", .6), ["Una pizarra del Refugio cuatro", "Todd Howard dijo",
                                                              "La web oficial de la temporada"], "tragaperras fechas", y=.34),
    # 3-dic (rev. 38): la pizarra de verdad (serie T1 E6, Fallout Wiki), GRANDE y abajo a la izquierda (el tragaperras va en y=.34)
    pv("Una pizarra del Refugio cuatro", "c1_pizarra", "Pizarra del Refugio 4 · serie T1 E6", dur=4.6, x=.22, y=.74, tam=600, marco="monitor", estancia="flota"),
    cam("Todd Howard dijo", "c1_todd", "Todd Howard", dur=2.8, x=.14, y=.74, tam=240),
    # 3-dic (rev. 38): la 4.ª fuente se ve cuando la voz la dice (+20 años), y más grande (240 → 340)
    pv("el Necrófago dice que pasó", "c1_necrofago", "El Necrófago · +20 años", dur=2.8, x=.84, y=.72, tam=340),
    com("Orion nos escribió", "UgwcA4lhXJoCYVhH-hh4AaABAg", dur=7.0, x=.22, y=.62),
    pv("la Guía de supervivencia del Yermo", "c1_guia", "Guía de supervivencia", dur=3.6, x=.80, y=.64, tam=330),
    pv("en el Campamento McCarran", "c7_mccarran", "Campamento McCarran", dur=3.2, x=.80, y=.62, tam=440, marco="clasico"),   # 3-dic (promesas)
    cam("el jefe de científicos de la RNC", "c1_hildern", "Jefe de científicos · RNC", dur=3.4, x=.16, y=.64),
    ob("pasaría hambre hacia dos mil", "La RNC pasará hambre hacia 2291", "Proyección · Campamento McCarran", dur=4.0, y=.22),
    zoom("La bomba no mató a la RNC", ("Solo le ahorró la espera|fin", .3), 1.12),

    # ================= 2 · LA RNC (c2_2 desde «Primm» + c2_3 = toma T3)
    cap("Capítulo dos", 2, "La RNC", "Lo que queda de la república", y=.78),
    # NUEVA: escala — la RNC de 2281 a 2296
    mg(F.escala("RNC", ["ANEXA EL STRIP", "GANA LA PRESA", "FRONTERA", "UN PUESTO"], .04, .80, cab="REPUTACIÓN · MOJAVE",
                sub_a="Su mejor final · 2281", sub_b="La serie · 2296", sello="CAMPAMENTO GOLF: ABANDONADO"),
       "En su mejor final, la RNC", ("está abandonado|fin", .5), ["Quince años después, el Campamento Golf", "está abandonado"],
       "escala RNC", y=.80),  # 4-dic revisar-master #6: en y=.30 cruzaba la cara de Maximus y la cabeza de Lucy
    # 3-dic (promesas): el clip es una diapositiva de final → foto del Campamento Golf; dur 2,7 = sale antes de T3 (202,8)
    pv("el Campamento Golf está abandonado", "c2_golf", "Campamento Golf · en el juego", dur=2.7, x=.80, y=.64, tam=340),
    # 3-dic (rev. 32/42): la voz habla de la SERIE y estas dos son del juego → rotuladas; y la comparación con la intro SE VE
    pv("un ranger veterano dispara", "c2_ranger_cara", "Ranger · en el juego", dur=3.2, x=.16, y=.64, tam=330),
    pv("desde el techo del Silver Rush", "c2_silver_rush", "Silver Rush · en el juego", dur=3.4, x=.82, y=.60, tam=340),
    dict(tipo="video", ruta=os.path.join(_AQUI, "apoyos", "intro_ranger.mp4"), en="igual que en la intro", dur=2.3, ancho=.44,
         x=.30, y=.50, entra=.2, nombre="clip intro de New Vegas: el Ranger veterano dispara (BxOiVxTB0KY)"),
    av("igual que en la intro", "INTRO DE NEW VEGAS", "2010 · el Ranger veterano", dur=2.3, x=.30, y=.13),
    cam("con Rodríguez al frente", "c2_rodriguez", "Capitana Rodríguez", dur=3.2, x=.84, y=.64),
    # 3-dic (rev. 39, 5/15): c2_freeside era una captura del JUEGO rotulada 2296 → Freeside en la serie (T2 E8, galería de la
    # Fallout Wiki) hasta que entran los insertos de los créditos REALES del ep. 8 (subagente de clips: reclutamiento, ayuntamiento)
    pv("Freeside ya tiene oficina", "c2_freeside_serie", "Freeside · la serie, ep. 8", dur=1.6, x=.20, y=.56, tam=620, marco="monitor", estancia="flota"),
    dict(tipo="video", ruta=os.path.join(_AQUI, "medios", "extra_cred_reclutamiento.mp4"), en="oficina de reclutamiento", dur=1.3, entra=.15,
         nombre="inserto créditos T2 E8: oficina de reclutamiento (serie)"),
    dict(tipo="video", ruta=os.path.join(_AQUI, "medios", "extra_cred_ayuntamiento.mp4"), en="un ayuntamiento nuevo", dur=1.8, entra=.15,
         nombre="inserto créditos T2 E8: ayuntamiento nuevo (serie)"),
    # el terminal arriba a la derecha (y=.76 tapaba el cartel FREE VIALS de los créditos reales del beat 029, abajo a la izq., 245,3 s)
    term("un ayuntamiento nuevo", ["> CRÉDITOS · ÚLTIMO EPISODIO", "Freeside: *oficina de reclutamiento*", "Ayuntamiento: *nuevo*",
                                    "Cartel: *viales gratis a reclutas necrófagos*"], dur=6.4, x=.64, y=.20),
    av("es una oferta de temporada", "OFERTA DE TEMPORADA", "Vial gratis al alistarte · solo necrófagos", dur=3.4),

    # ================= 3 · EL STRIP (c3_3 = toma T4)
    cap("Capítulo tres", 3, "El Strip", "Cambio de gerencia"),
    pv("los Securitrones del señor House", "c3_securitron", "Securitrón", dur=3.4, x=.80, y=.60, tam=340),
    pv("adentro todo brillaba", "c3_strip", "El Strip · 2281", dur=3.0, x=.20, y=.60, tam=360),
    # 3-dic (rev. 40, 4/14): el Rey del juego es un hombre de 2281 → el inserto REAL de la serie con los Reyes necrófagos (subagente
    # de clips) y el del juego chico y rotulado; después, el Strip vacío de la serie
    dict(tipo="video", ruta=os.path.join(_AQUI, "medios", "extra_reyes_necrofagos.mp4"), en="junto a Reyes de Freeside", dur=3.5, entra=.15,
         nombre="inserto Reyes de Freeside necrófagos (serie T2 E4)"),
    cam("junto a Reyes de Freeside", "c3_reyes", "El Rey · en el juego", dur=3.2, x=.16, y=.64, tam=260),
    dict(tipo="video", ruta=os.path.join(_AQUI, "medios", "extra_strip_vacio.mp4"), en="Adentro, el Strip está vacío", dur=3.3, entra=.15,
         nombre="inserto el Strip vacío (serie)"),
    av("vacío e irradiado", "EL STRIP · 2296", "Vacío e irradiado", dur=3.0, x=.70),
    # dur 3.6 / 3.4 → 2.95 (3-dic): pisaban los primeros ~.8 s de la toma T4 (entra en 286,9: contador y marcador EL STRIP)
    mg_en(F.enemigo("Garra mortal", 1.0, 1.0, sub="SALE DE GOMORRA"), "de Gomorra sale una garra mortal", 2.95, "enemigo garra",
          x=.50, y=.86),
    pv("de Gomorra sale", "c3_gomorra", "Gomorra", dur=2.95, x=.82, y=.62, tam=330),
    ob("alguien las soltó sobre Las Vegas", "¿Quién soltó las garras?", "Pendiente · más adelante", dur=4.2),
    com("Mauri nos escribió", "Ugzk5uIrrKbhgQh52zV4AaABAg", dur=7.2),
    pv("date una vuelta por Quarry Junction", "c3_quarry", "Quarry Junction", dur=3.6, x=.80, y=.62, tam=360),
    av("con nivel cinco", "QUARRY JUNCTION · NIVEL 5", "Buena suerte, Mauri", dur=3.2, x=.70, y=.22),
    zoom("En Las Vegas, la casa siempre gana", ("Ahora la casa tiene garras|fin", .3), 1.14),

    # ================= 4 · LOS GRANDES KHAN (c4_4 = toma T5)
    cap("Capítulo cuatro", 4, "Los Grandes Khan", "Como las cucarachas"),
    cam("New Vegas les daba siete finales", "c4_papakhan", "Papá Khan", dur=3.0, x=.16, y=.66),
    # 3-dic (rev. 8): entra con «irse a Idaho» (los finales se ven mientras la voz los dice) y tacha en «La serie no eligió ninguno»
    mg_en(F.antes_despues("Grandes Khan", ["Irse a *Idaho*", "Reserva de la RNC", "Bajo la Legión", "Imperio en *Wyoming*"],
                          ["*Ninguno*", "Ocupan *Novac*", "Hasta *Los Ángeles*"], cab_a="NEW VEGAS · 2281",
                          cab_d="LA SERIE · 2296", alfa=1.0, w=900),
          "irse a Idaho", 16.3, "antes/después Grandes Khan", y=.80, marcas=["La serie no eligió ninguno"]),  # 4-dic revisar-master #7: en y=.28 tapaba al encapuchado y a Lucy en Dinky
    pv("una banda de Khan ocupa Novac", "c4_novac", "Novac", dur=3.4, x=.86, y=.76, tam=330),
    pv("desde la boca de Dinky", "c4_dinky", "Dinky", dur=3.4, x=.80, y=.60, tam=360),
    cam("donde Boone esperaba", "c4_boone", "Boone", dur=3.2, x=.16, y=.64),
    zoom("Siete finales escritos para ellos", ("Muy Khan, la verdad|fin", .3), 1.12),

    # ================= 5 · VÍCTOR
    cap("Capítulo cinco", 5, "Víctor", "El robot vaquero"),
    pv("Víctor es el Securitrón vaquero", "c5_victor", "Víctor", dur=3.6, x=.16, y=.64, tam=330),
    mg_en(F.ficha("Víctor", [("Tipo", "Securitrón vaquero"), ("Base", "Goodsprings"), ("Final de House", "Regalo… y espía")],
                  cab="DATOS"), "Si ayudaste al pueblo", 5.0, "ficha Víctor", x=.74, y=.32),
    holo("Y dice algo así", "Víctor · Campamento Golf", ["Me pasé diez años…", "…creyendo que era una máquina de refrescos."],
         "Temporada 2 · paráfrasis", dur=6.2),
    # 4-dic (revisar-master #5): Lucy y Cooper ante «Welcome to the Strip» con restos de securitrones a los dos lados (serie T2 E4,
    # MosZTqWsFs4 211,0-213,6; el de 182,7 traía franjas y ningún securitrón). 3-dic (promesa 55): la entrada del Strip; el beat
    # sigue con Cooper para «Víctor saluda a Cooper». Plano corto: dur 2,3 = antes del corte a Lucy de cerca
    dict(tipo="video", ruta=os.path.join(_AQUI, "medios", "extra_entrada_strip.mp4"), en="Securitrones destrozados por todos lados",
         dur=2.3, entra=.15, nombre="clip entrada del Strip (serie)"),
    # 3-dic (rev. 20/37): Víctor de la SERIE en el recuerdo (T2 E5, Fallout Wiki) GRANDE; Cooper a la derecha; el Lucky 38 de
    # 2077 de la serie en vez de la captura del juego
    pv("Víctor saluda a Cooper Howard", "c5_victor_serie", "Víctor · recuerdo de 2077 (serie T2 E5)", dur=2.0, x=.14, y=.56,
       tam=480, marco="monitor", estancia="flota"),
    cam("Víctor saluda a Cooper Howard", "c5_cooper", "Cooper Howard", dur=2.0, x=.84, y=.62),
    pv("en el Lucky treinta y ocho", "c5_lucky38_serie", "Lucky 38 · 2077 (serie)", dur=1.9, x=.84, y=.56, tam=600, marco="monitor", estancia="flota"),
    cam("Y Justin Theroux", "c5_theroux", "Justin Theroux · el señor House", dur=3.4, x=.84, y=.64, tam=280),
    av("un vaquero de la tele", "Víctor = Cooper Howard", "La teoría de Justin Theroux", dur=3.4),
    zoom("El robot más leal del Mojave", ("Y ni así le dieron cambio|fin", .3), 1.12),

    # ================= 6 · GOODSPRINGS Y PRIMM (c6_1 desde «despiertas» = toma T6)
    cap("Capítulo seis", 6, "Goodsprings y Primm", "Donde empezó todo", y=.78),
    pv("en ese cementerio", "c6_cementerio", "Cementerio de Goodsprings", dur=3.0, x=.80, y=.60, tam=340),
    cam("cuando Benny le dispara", "c6_benny", "Benny", dur=3.2, x=.16, y=.64),
    av("Goodsprings no sale ni una vez", "GOODSPRINGS", "Apariciones en la serie: 0", dur=3.2),
    # 3-dic (rev. 6/43): quitada la captura del JUEGO de Primm: scene-056 ya es el clip de los créditos de la T2 E1 (Primm, Bison
    # Steve, Mojave Express) desde 473,65; el Protectrón con sombrero no sale en ese clip → su cuadro REAL de los créditos (Fallout
    # Wiki) en su palabra; el botín se queda de apoyo a la derecha
    botin("el Bison Steve, el Mojave Express", "Créditos · episodio 1", ["Bison Steve", "Mojave Express", "Protectrón vaquero"], 2,
          dur=5.2),
    pv("un Protectrón con sombrero", "c6_protectron_rec", "Protectrón vaquero · créditos ep. 1", dur=2.6, x=.45, y=.26, tam=620, marco="monitor", estancia="flota"),
    cam("Un guiño a Primm Slim", "c6_slim", "Primm Slim", dur=3.4, x=.16, y=.64),
    # 3-dic (promesa 66): foto REAL del pueblo (Pioneer Saloon, Wikimedia Commons, CC BY-SA 4.0); la del juego va abajo, rotulada
    pv("el Goodsprings de verdad existe", "c6_goodsprings_real", "Goodsprings, Nevada", dur=3.6, x=.78, y=.58, tam=420),
    av("una fiesta de fans de Fallout", "GOODSPRINGS, NEVADA", "Fiesta de fans desde 2022", dur=3.4),
    cam("Walton Goggins", "c6_goggins", "Walton Goggins", dur=3.0, x=.16, y=.64),
    pv("y Aaron Moten", "c6_moten", "Aaron Moten", dur=3.0, x=.84, y=.64, tam=330),
    pv("en el pueblo del juego", "c6_goodsprings", "Goodsprings · en el juego", dur=2.0, x=.50, y=.62, tam=330),
    # 3-dic: foto real de Goggins en la fiesta de Goodsprings (Fallout Wiki), con la cara (R44)
    cam("hasta el Necrófago fue de visita", "c6_goggins_gs", "Walton Goggins · Goodsprings 2025", dur=3.0, x=.80, y=.62),
    zoom("En el juego, todo el mundo quería salir", ("hasta el Necrófago fue de visita|fin", .3), 1.12),

    # ================= 7 · LA PRESA HOOVER (c7_2-3 = toma T7)
    cap("Capítulo siete", 7, "La Presa Hoover", "La guerra entera era por esto"),
    pv("luz y agua para el Mojave", "c7_presa", "Presa Hoover", dur=3.4, x=.80, y=.60, tam=380),
    term("La Segunda Batalla tiene cuatro desenlaces", ["> SEGUNDA BATALLA DE LA PRESA HOOVER", "Final 1: *gana la RNC*",
                                                         "Final 2: *gana la Legión*", "Final 3: *gana House*",
                                                         "Final 4: *te la quedas tú*"], dur=6.0),
    pv("de las seis turbinas", "c7_turbinas", "Turbinas", dur=3.6, x=.80, y=.60, tam=360),
    mg_en(F.rejilla("Turbinas de la presa", 6, 4, "Solo funcionan 4 de 6", cols=6, w=900), "solo funcionan cuatro", 3.6,
          "rejilla turbinas", x=.34, y=.26),
    cam("los legionarios llevan máscara", "c7_legionario", "Legionario", dur=3.4, x=.16, y=.64),
    zoom("Toda una guerra por la presa", ("cabe en una bola de nieve|fin", .3), 1.14),
    pv("cabe en una bola de nieve", "at_bola_e7", "Bola de nieve · serie T2 E7", dur=2.4, x=.78, y=.38, tam=440, marco="clasico", estancia="flota"),  # 4-dic revisar-master #18

    # ================= 8 · LA HERMANDAD DEL ACERO (c8_3-4 = toma T8)
    cap("Capítulo ocho", 8, "La Hermandad del Acero", "La del Mojave, desaparecida"),
    # NUEVA: escala — la Hermandad del Mojave de 2281 a 2296
    mg(F.escala("Hermandad · Mojave", ["HIDDEN VALLEY", "ENTERRADA", "EXPULSADA", "NO APARECE"], .06, .96,
                cab="REPUTACIÓN · MOJAVE", sub_a="New Vegas · 2281", sub_b="La serie · 2296", sello="NI UN PALADÍN"),
       # 3-dic (lote 2): cola .6 → 0, pisaba el fundido de entrada de la toma T8
       "el capítulo del Mojave vive escondido", ("Ni un paladín|fin", .0), ["el capítulo del Mojave no aparece", "Ni un paladín"],
       "escala Hermandad", y=.30),
    pv("el búnker de Hidden Valley", "c8_hidden", "Hidden Valley", dur=3.2, x=.18, y=.70, tam=300),
    pv("después de perder Helios One", "c8_helios", "Helios One", dur=3.2, x=.82, y=.70, tam=300),
    com("Un oyente nos escribió", "UgwVIgGg0WC9c90yVPJ4AaABAg", dur=7.0, x=.24),
    # 3-dic (lote 2): la toma T8 acaba de enseñar c8_maxson → aquí el Maxson NIÑO de Fallout 3 (Squire, 2277), que es lo que dice la voz
    cam("cómo un niño de Fallout tres llegó a Elder", "c8_maxson_nino", "Arthur Maxson · Fallout 3", dur=3.4, x=.84, y=.64),
    # 3-dic (lote 2): c8_area51 ya sale en la toma T8 → otra foto del Área 51 en la serie (galería de la Fallout Wiki)
    pv("por qué el Área cincuenta y uno", "c8_area51_dunas", "Área 51", dur=3.4, x=.80, y=.60, tam=360),
    cam("Josh Sawyer, el director", "c8_sawyer", "Josh Sawyer · director de New Vegas", dur=3.4, x=.16, y=.64),
    pv("ya estaban en Mothership Zeta", "c8_zeta", "Mothership Zeta", dur=3.4, x=.80, y=.60, tam=360),
    zoom("La Hermandad del Mojave se escondió", ("ni la serie la encontró|fin", .3), 1.12),

    # ================= 9 · LOS DESAPARECIDOS
    cap("Capítulo nueve", 9, "Los desaparecidos", "Ni los mencionan"),
    pv("Los Boomers", "c9_boomers", "Los Boomers", dur=3.6, x=.80, y=.60, tam=360),
    pv("Los Seguidores del Apocalipsis", "c9_seguidores", "Seguidores del Apocalipsis", dur=3.4, x=.20, y=.60, tam=340),
    cam("un niño llamado Edward Sallow", "c13_cesar", "Edward Sallow · César", dur=3.4, x=.84, y=.64),
    pv("Servibot, el robot", "c9_servibot", "Servibot", dur=3.4, x=.16, y=.64, tam=330),
    com("Lo contrario de Cristian", "UgypSmo0M9C7-ffaHFN4AaABAg", dur=7.0),
    cam("el gran desaparecido: el Mensajero", "c9_mensajero", "El Mensajero", dur=3.4, x=.84, y=.64),
    ad("Quince diapositivas finales", "El Mensajero", ["*15* diapositivas finales", "Medallas, oro y lujos"],
       ["Diapositivas: *0*", "Nombre: *ni mencionado*"], dur=6.6, y=.80, w=1000),  # 4-dic revisar-master #8: en y=.28 tapaba gafas y cara del Mensajero
    ob("había llegado a su fin, por ahora", "El camino del Mensajero", "…ha llegado a su fin, por ahora", dur=4.4),

    # ================= 10 · LOS DLC (c10_2 = toma T9)
    cap("Capítulo diez", 10, "Los DLC", "En el aire"),
    pv("Joshua Graham, el Hombre Quemado", "c10_graham", "Joshua Graham · en el juego", dur=2.6, x=.16, y=.64, tam=330),
    cam("Ulysses y la Divisoria", "c10_ulysses", "Ulysses", dur=2.4, x=.38, y=.64),
    pv("El Gran Vacío", "c10_gran_vacio", "El Gran Vacío", dur=2.4, x=.80, y=.30, tam=440),  # 4-dic revisar-master #15
    pv("La Sierra Madre", "c10_sierra", "La Sierra Madre", dur=2.8, x=.80, y=.70, tam=440),
    com("Joseph nos felicitó", "UgxPiCKYttBZfijY_Hp4AaABAg", dur=7.0),
    av("un mapa de fondo, unos segundos", "MAPA DE QUINTUS", "SIN CONFIRMAR", dur=6.4),   # 3-dic: entra cuando la voz lo nombra
    pv("un mapa de fondo, unos segundos", "at_quintus_mapa_e3", "El mapa de Quintus · episodio 3", dur=5.6, x=.70, y=.58, tam=620),   # hallazgo 18: el cuadro REAL del ep. 3 (Fallout Wiki)
    pv("De Joshua Graham solo hay fotos", "c10_graham", "Joshua Graham · en el juego", dur=3.4, x=.80, y=.62, tam=400, marco="clasico", estancia="flota"),  # 4-dic revisar-master #16   # 3-dic (promesas)
    av("fotos filtradas del rodaje", "TEMPORADA 3 · RODAJE", "Grafiti de Joshua Graham · sin confirmar", dur=3.8),
    # 3-dic (rev. 19/36): la foto filtrada de la T3 no está publicada en ninguna fuente → el grafiti y el mural del JUEGO, rotulados;
    # «Lo quemaron vivo»: el clip ya es Graham vendado de Honest Hearts (sin pegatina encima)
    pv("un grafiti que lo menciona", "c10_grafiti", "Grafiti del Hombre Quemado · en el juego", dur=3.0, x=.22, y=.60, tam=420),
    pv("una pared pintada", "c10_mural", "Mural del Hombre Quemado · en el juego", dur=2.6, x=.80, y=.72, tam=600, marco="clasico"),
    zoom("Lo quemaron vivo", ("es una pared pintada|fin", .3), 1.12),

    # ================= 11 · LOS REFUGIOS DE LAS VEGAS
    cap("Capítulo once", 11, "Los refugios de Las Vegas", "Hasta los refugios tienen sótano"),
    pv("el Refugio veintiuno es un hotel", "c11_refugio21", "Refugio 21", dur=3.4, x=.80, y=.60, tam=360),
    cam("Sarah Weintraub te avisa", "c11_weintraub", "Sarah Weintraub", dur=3.2, x=.16, y=.64),
    ad(("La serie le dio la vuelta", 3.2), "Refugio 21", ["Refugio *sellado*", "Después, *hotel* de House"],
       ["Letrero de *hotel*", "*Antes* de la guerra"], dur=4.6, x=.70, y=.20, w=1050),  # 4-dic revisar-master #12: el plano abierto (hasta 811,3) tenía las caras arriba
    # 3-dic (rev. 7/23): el letrero de verdad, encendido junto al Lucky 38 antes de la guerra (T2 E5, Fallout Wiki), GRANDE abajo
    pv("el letrero de Refugio veintiuno Hotel", "c11_vault21_letrero", "Letrero Vault 21 Hotel · antes de la guerra (serie)",
       dur=4.0, x=.76, y=.72, tam=520, marco="clasico"),
    pv("una bóveda de gestión de Vault-Tec", "c11_boveda", "Bóveda de Vault-Tec", dur=3.6, x=.20, y=.25, tam=460),
    cont("a media milla de profundidad", 805, "M", "BAJO LAS VEGAS · MEDIA MILLA", dur=3.4, x=.22, y=.84),  # 4-dic revisar-master #12: cruzaba los ojos de House
    cam("Ahí trabaja Hank MacLean", "c1_hank", "Hank MacLean", dur=2.6, x=.16, y=.64),
    # 3-dic (rev. 24/34): Biff atado en la bóveda (T2 E6, Fallout Wiki) GRANDE en su palabra; la cápsula vacía y la postal ya
    # las enseña el clip de la serie (scene-097/098) → sin pegatina encima; las caras de Barb y Janey, chicas a la derecha
    cam("le lavan el cerebro a Biff", "c2_biff", "Biff · lavado en la bóveda (T2 E6)", dur=2.9, x=.22, y=.50, tam=340),  # 4-dic revisar-master #13: el still de grupo no decía cuál era Biff y tapaba al Necrófago
    cam("las cápsulas vacías de Barb", "c11_barb", "Barb Howard", dur=2.2, x=.84, y=.34, tam=240),
    cam("y Janey Howard", "c11_janey", "Janey Howard", dur=1.8, x=.84, y=.72, tam=240),
    av("Colorado fue buena idea", "LA POSTAL", "«Colorado fue buena idea»", dur=2.9),
    com("Guanaguaro se fijó", "UgzZX7jSAX3XdG70D5p4AaABAg", dur=7.4, x=.76, y=.24),
    pv("el veintidós, el de las plantas", "c11_refugio22", "Refugio 22", dur=3.6, x=.15, y=.62, tam=360),
    # 3-dic (rev. 12/25/35): el portador de esporas NO es planta (es un humano invadido por el hongo) → la planta de esporas del
    # Refugio 22 (page:Spore plant (Fallout: New Vegas)), la que escupe púas y muerde
    pv("las plantas te atacan", "c11_planta", "Planta de esporas · Refugio 22", dur=3.0, x=.15, y=.36, tam=400, marco="clasico"),
    zoom("En Las Vegas, hasta los refugios", ("siempre hay alguien de Vault-Tec|fin", .3), 1.12),

    # ================= SUSCRIPCIÓN
    mg(F.radio(["Radio Yermo", "Radio New Vegas"], 0, "Parte de audiencia"), "Interrumpimos la transmisión",
       ("un parte de audiencia|fin", .2), [], "radio parte", y=.40),
    botin("De cada cien personas", "Radio Yermo · audiencia", ["100 oyentes", "Suscritos: menos de 3", "SUSCRIBIRSE"], 2,
          dur=8.0, x=.70, y=.42),
    cam("más rato que Víctor", "c5_victor", "Víctor", dur=3.0, x=.16, y=.66, tam=260),

    # ================= 12 · EL ENCLAVE
    cap("Capítulo doce", 12, "El Enclave", "Los que pagan"),
    pv("los Remanentes del Enclave", "c12_remanentes", "Remanentes del Enclave", dur=3.6, x=.80, y=.60, tam=380),
    pv("el Enclave es el que paga todo", "c12_vertibird", "El Enclave", dur=3.4, x=.20, y=.60, tam=360),
    av("en las Montañas Rocosas", "ENCLAVE · MONTAÑAS ROCOSAS", "Hank responde ante ellos", dur=3.6),
    cam("House revela quién las soltó", "c14_house_ia", "El señor House", dur=3.2, x=.16, y=.64),
    ob("los inversores. El Enclave", "¿Quién soltó las garras?", "Los inversores: el Enclave", hecho=True, dur=4.4, x=.74, y=.14),  # 4-dic revisar-master #9
    pv("un supermutante encapuchado", "c12_mutante", "Supermutante encapuchado", dur=3.6, x=.80, y=.60, tam=380),
    av("la guerra contra el Enclave", "SE ACERCA LA GUERRA", "Contra el Enclave · temporada 2", dur=3.4),
    cam("es la de Ron Perlman", "c12_perlman", "Ron Perlman", dur=3.6, x=.84, y=.64),
    av("te dice que la guerra nunca cambia", "«LA GUERRA NUNCA CAMBIA»", "Ron Perlman · narrador de la saga", dur=3.6),
    zoom("El hombre que contó tu final", ("El narrador, sí|fin", .3), 1.12),

    # ================= 13 · LA LEGIÓN DE CÉSAR (c13_2 desde «La Legión» + c13_3 = toma T10)
    cap("Capítulo trece", 13, "La Legión de César", "Dos Césares y una nota", y=.62),
    # 3-dic (rev. 1/11, BLOQUEABA): en el JUEGO el Legado que se corona es LANIUS, no el de Macaulay Culkin (ese es de la serie
    # y sale en «el Legado que interpreta»). Arriba: la escala de la Legión ocupa y=.70 de 969,4 a 987,5
    pv("si César sobrevive", "c13_cesar", "César", dur=3.0, x=.16, y=.30, tam=330),
    cam("el Legado se corona", "c13_lanius", "Legado Lanius · New Vegas", dur=7.0, x=.84, y=.30),
    av("el sucesor: Lanius", "SUCESOR DE CÉSAR", "Legado Lanius · así lo dice el juego", dur=2.6, x=.34, y=.13),
    # NUEVA: escala — la Legión de 2281 a 2296
    mg(F.escala("Legión de César", ["TRIUNFO EN EL STRIP", "NUEVO CÉSAR", "GUERRA CIVIL"], .05, .95, cab="REPUTACIÓN · MOJAVE",
                sub_a="New Vegas · 2281", sub_b="La serie · 2296", sello="CÉSAR: MUERTO"),
       # 3-dic (lote 2): cola .5 → 0, pisaba la entrada de la toma T10 (la losa roja sube en «La Legión»)
       "En New Vegas, si César sobrevive", ("y no se sabe de qué|fin", .0), ["En la serie", "está muerto"],
       "escala Legión", y=.77),
    cam("el Legado que interpreta Macaulay Culkin", "c13_legado", "El Legado · Macaulay Culkin", dur=3.4, x=.84, y=.64),
    # «#2» (3-dic, promesas): sin él caía en el «Y dice algo así» de Víctor (c5_2, 412 s), encima de su holocinta
    holo("y dice algo así#2", "La nota de César", ["Yo soy César. Yo soy la Legión.", "Termina conmigo."], "Temporada 2 · paráfrasis",
         dur=6.4, x=.28, y=.84, w=900),
    av("O sea, que no nombró a nadie", "SUCESOR NOMBRADO", "Ninguno", dur=3.0),
    ob("se proclama César", "Proclamarse César", "El Legado · se comió la nota", hecho=True, dur=4.0, x=.17, y=.20, w=520),   # 4-dic: en x=.80 le tapaba un ojo cuando gira a la derecha; arriba a la izquierda solo hay tienda
    com("Hertt nos dijo", "Ugzobnxh1Vr7qtpkxqF4AaABAg", dur=7.0, x=.72, y=.18),
    av("¿Y Lanius?", "LANIUS EN LA SERIE", "Ni una palabra · solo un cartel (fotos filtradas T3)", dur=4.0),
    # 3-dic (rev. 36): la foto filtrada no está publicada → el cartel de propaganda de la RNC con Lanius, del JUEGO, rotulado
    pv("Solo un cartel", "c13_cartel_lanius", "Cartel de Lanius · en el juego", dur=3.6, x=.78, y=.56, tam=360, marco="clasico"),
    zoom("Un imperio que prometía durar mil años", ("sin comerse sus propios papeles|fin", .3), 1.14),

    # ================= 14 · EL SEÑOR HOUSE (c14_1 = toma T11)
    cap("Capítulo catorce", 14, "El señor House", "De Las Vegas a un Pip-Boy", y=.78),
    # 3-dic (lote 2): entra con «House gobierna» y no con «En su final»: la toma T11 acaba de enseñar esta misma cara
    pv("House gobierna New Vegas", "c14_house", "Robert House", dur=3.4, x=.16, y=.64, tam=330),
    dict(tipo="video", ruta=os.path.join(_AQUI, "medios", "extra_diodo.mp4"), en="conecta un diodo", dur=1.8, entra=.15,
         nombre="inserto el Necrófago conecta el diodo (serie)"),
    term("aparece House en la pantalla", ["> LUCKY 38 · CONEXIÓN", "Diodo: *conectado*", "ROBERT HOUSE: *en línea*",
                                           "Modo: *inteligencia artificial*"], dur=5.4, x=.72, y=.17),   # 3-dic: abajo (y=.76) tapaba la boca de House en el monitor
    ob("envenenado", "Envenenado", None, hecho=True, dur=5.6, x=.75, y=.18, marca=.6),
    ob("baleado", "Baleado", None, hecho=True, dur=4.8, x=.75, y=.28, marca=.6),
    ob("apaleado con una palanca", "Apaleado con una palanca", None, hecho=True, dur=4.2, x=.75, y=.38, marca=.6),
    av("Justo las formas de matarlo", "LAS TRES FORMAS DE NEW VEGAS", "Tú elegías cuál", dur=3.4, x=.70, y=.13),
    cam("Lo que volvió es una copia", "c14_house_ia", "House · inteligencia artificial", dur=3.4, x=.84, y=.64),
    com("Jorge nos pidió", "UgyaZCRIMjcH5nMNB8V4AaABAg", dur=7.4, x=.72, y=.22),
    pv("dentro de un Pip-Boy", "c14_pipboy", "Pip-Boy", dur=3.4, x=.80, y=.60, tam=360),
    av("La tercera temporada todavía no tiene fecha", "TEMPORADA 3", "Sin fecha", dur=3.4),
    zoom("El hombre que salvó Las Vegas", ("el bolsillo de un necrófago|fin", .3), 1.14),
    pv("el bolsillo de un necrófago", "c14_pipboy", "House · en un Pip-Boy", dur=2.2, x=.78, y=.38, tam=420, marco="clasico"),  # 4-dic revisar-master #18

    # ================= CIERRE
    # NUEVA: divisas — lo que vale cada victoria en 2296
    mg(F.divisas("Lo que vale cada victoria · 2296", [("RNC", .90, .35, "Recluta necrófagos"),
                                                       ("Legión", .85, .20, "Se come sus papeles"),
                                                       ("House", 1.0, .15, "Vive en un Pip-Boy"),
                                                       ("El Strip", .90, 0.0, "De las garras mortales")]),
       "Así que esa es la respuesta", ("Ninguna ganó|fin", .6),
       ["la RNC recluta necrófagos", "la Legión se come sus papeles", "House vive en un Pip-Boy", "el Strip es de las garras"],
       "divisas victorias", y=.40),
    ob("¿con qué final terminaste tú", "Comenta: ¿con qué final terminaste?", "Todos los comentarios se leen", dur=5.0),
    rel("en Crónicas de Tamriel", "tamriel_canal", "Crónicas de Tamriel", "El canal hermano", dur=5.0, x=.74, y=.50, tam=480),
    # 3-dic (rev. 52): era idéntica a la de fo_yermo_capital → emisoras de New Vegas y el texto de esta despedida
    mg(F.radio(["Radio New Vegas", "Black Mountain", "Radio Yermo"], 2, "No le apuestes al Lucky 38"), "Esto fue Radio Yermo",
       ("Aunque la casa sea un Pip-Boy|fin", .2), [], "radio despedida", y=.46),
]

# ---------------------------------------------------------------- TOMAS 3D del Kit Atlas (atlas/final/<n>.mp4 = render + HUD)
_LUGARES = {   # lo llena la dirección (qué se ve en cada toma) para el chequeo «lo nombrado se ve»
    "T1_mojave_cuatro": "New Vegas, niebla de guerra, Presa Hoover (RNC), Fortification Hill (Legión), Lucky 38 (House), "
                        "Goodsprings (nadie)",
    "T2_shady_oeste": "Shady Sands (ciudad de luces fuera del mapa, esquema), Long 15 con el cursor del jugador que choca contra "
                      "el borde jugable, Mojave Outpost, I-15, Campamento McCarran, sitios de la RNC, nova naranja",
    "T3_rnc_tres": "Primm (losa) · puesto de la RNC cerca de Primm (bandera ámbar) · capitana Rodríguez, un ranger y Biff "
                   "(luces + caras; el ranger con la cara recortada) · 25 años en el mismo puesto (anillos + contador 0→25) · "
                   "el Necrófago · su posición → Legión (diana + flecha roja al este, aviso «POSICIÓN VENDIDA A LA LEGIÓN») · "
                   "a cambio de Lucy (flecha de vuelta + cara sobre su punta) · ventana de clip real (scene-026, Lucy entre legionarios) desde "
                   "«a cambio de Lucy» hasta el final de la toma",
    "T4_garras_quarry": "El Strip · Freeside (Atomic Wrangler) · Shotgun Jeff · Quarry Junction · I-15 · cuatro garras mortales · "
                        "gerencias RNC, Legión, robots (Securitrones)",
    "T5_khan_novac": "Novac · bandera de los Grandes Khan · radcucarachas · I-15 · Mojave Outpost · Los Ángeles (fuera del mapa) · "
                     "flechas y pendón de la Legión",
    "T6_mensajero": "cementerio de Goodsprings → casa del doctor Mitchell (Goodsprings) · 11 → 19 de octubre de 2281, 08:00 · "
                    "8 días en coma",
    "T7_presa_bola": "Presa Hoover (losa con su contorno real) · cartel borroso REAL del ep. 5 (foto de la serie, detrás de Fisto) · "
                     "bola de nieve REAL del ep. 7 (foto de la serie) + bola de cristal 3D con la presa dentro · asta vacía y los 4 "
                     "desenlaces (RNC, Legión, House, tú) girando sin posarse · ventana de clip real del combate en la presa "
                     "(scene-064) en el viaje · Campamento McCarran: foto REAL de los créditos del ep. 4 (terminal, letrero y muertos "
                     "de las dos facciones) · flechas RNC contra Legión · esqueletos en el suelo",
    "T8_hermandad_area51": "Área 51 fuera del mapa al NNO (esquema) · cohete de juegos, turbinas que salen de sus silos, "
                           "hangares de arco y torre que salen de la arena · el Caswennan (Caballeros de San Fernando) · "
                           "cuatro dirigibles de San Fernando, Coronado, Gran Cañón y Yosemite en mesa redonda · el puesto "
                           "de la Commonwealth vacío (sin invitar) · guerra civil: fuego cruzado ACERO contra ACERO · un "
                           "dirigible derribado que se estrella junto a la base (3D + foto REAL del derribo en el ep. 4) · Elder Maxson (cara) · "
                           "rumbo al este, a la "
                           "Commonwealth",
    "T9_dlc_quintus": "Jacobstown (ping + marcador, en el mapa del juego) · mapa de Quintus (foto REAL del ep. 3 con el mapa detrás de "
                      "Quintus) = hoja de calco con el Gran Vacío "
                      "(círculo al oeste de Jacobstown, fuera del borde) y la Divisoria (más al noroeste) · caras de Quintus "
                      "y Josh Sawyer · mapa de un fan (el mapa REAL de Plkp1830 + segunda hoja calcada) · las hojas salen volando "
                      "«en el aire»",
    "T10_legion_marcha": "orilla este del Colorado (tierra de la Legión) partida en dos por la guerra civil · dos pendones de "
                         "la Legión + las CARAS de los dos Césares de la serie · muro de tierra entre los dos campamentos (esquema) · "
                         "esqueleto de Edward Sallow con su armadura (3D + foto REAL del ep. 3) · la nota en su mano (3D + foto REAL "
                         "del ep. 3) con el nombre de su sucesor",
    "T11_house_77": "Las Vegas (losa, objetivo) · Gran Guerra, 23-oct-2077 (año 2296 → 2077) · 77 cabezas nucleares hacia Las "
                    "Vegas y sus alrededores (sin blancos rotulados) · Sr. House (cara en el monitor) · radar del Lucky 38 "
                    "que apaga 59 (contador 0 → 59) · Lucky 38 (foto) · cañones láser · 9 derribadas en el aire (1/9…9/9)",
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


# U13 (3-dic, lote 2): VENTANAS de clip real dentro de una toma (atlas/tomas/_ventanas.json, lo escribe atlas/tomas.py):
# en [a, b] la toma se aparta (fundido .3 s) y se ve el clip real del beat de debajo; después sigue donde iba (desde).
# T7: el salto de cámara presa → McCarran queda tapado por scene-064 (combate en la presa).
_VENT = os.path.join(_AQUI, "atlas", "tomas", "_ventanas.json")
VENTANAS = json.load(open(_VENT, encoding="utf-8")) if os.path.exists(_VENT) else {}
_FV = .3                                                    # fundido toma ↔ clip en cada ventana


def _piezas(i):
    """la toma i partida por sus ventanas: [(p0, p1, entra, sale)]; desde = p0 − t0."""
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
FX = TOMAS + FX   # las tomas van debajo de las pegatinas/MG que caigan encima (no deberían: cada toma lleva su propio HUD)

# ---- SFX del JUEGO, solo en momentos clave y debajo del Locutor (pipboy y terminal: banco nucleo/datos/sfx_juego/fallout4/;
# jingles: los ORIGINALES de New Vegas, sfx/nv_*.mp3). 3-dic (rev. 29/49): con vol .18-.28 quedaban 25-38 dB bajo la voz
# (inaudibles); los sfx/*.mp3 de este video llevan ganancia + limitador (pico .88) y van a vol 1.0 → ~9-10 dB bajo la voz
# medido como en `mezcla` (fx -6 dB, pasa-altos 140 Hz y agachado 9 dB: MEZCLA fx_bajo_voz)
_NUM = ["uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce", "trece", "catorce"]
PISTAS = [dict(sfx="pipboy", en="Capítulo " + n, vol=.45 if n == "seis" else .80) for n in _NUM]   # 4-dic revisar-master #19: en el 6 tapaba la G («Boot Springs»)
PISTAS += [dict(sfx="terminal", en="un ayuntamiento nuevo", vol=1.0), dict(sfx="terminal", en="La Segunda Batalla tiene cuatro", vol=1.0),
           dict(sfx="terminal", en="aparece House en la pantalla", vol=1.0),
           dict(sfx="geiger", en="vacío e irradiado", vol=1.0)]
# 3-dic (rev. 29/49): los jingles de FO4 (misión completada, subir de nivel, ubicación descubierta, VATS) → los ORIGINALES de
# New Vegas (sfx/nv_*.mp3, fuentes en sfx/_fuentes_nv.json); el VATS no tiene fuente de New Vegas → fuera (2 pistas).
# pipboy y terminal siguen del banco FO4: casan con la interfaz que se ve (mg_fo copia el Pip-Boy de FO4).
# Sin repetir el mismo jingle 4 veces: buena reputación / misión actualizada ×2 (a 4 min) / misión nueva.
PISTAS += [dict(sfx="nv_mision_completada", en="los inversores. El Enclave", vol=1.0),
           dict(sfx="nv_mision_completada", en="se proclama César", vol=1.0),
           dict(sfx="nv_buena_reputacion", en="el Goodsprings de verdad existe", vol=1.0),
           dict(sfx="nv_subir_nivel", en="cómo un niño de Fallout tres llegó a Elder", vol=1.0)]
# toma T3: aparece la bandera + marcador PUESTO DE LA RNC
PISTAS += [dict(sfx="nv_mision_actualizada", en="queda un puesto de la RNC", vol=1.0)]
# toma T7 (lote 2): llega a McCarran tras la ventana de clip → «misión actualizada» bajo «en los créditos»
PISTAS += [dict(sfx="nv_mision_actualizada", en="en los créditos del cuarto episodio", vol=1.0)]
# toma T8 (lote 2): con «desentierra» la base sale de la arena → «misión nueva» bajo el narrador
PISTAS += [dict(sfx="nv_mision_nueva", en="desentierra el Área cincuenta y uno", vol=1.0)]
# CITA (R17 / R04-10): la voz nombra la de Ron Perlman y «te dice que la guerra nunca cambia» → se OYE en la pausa de 5 s
# (_pausa.py 949.587, beat scene-141 = ese momento del final de New Vegas); voz=True = nivel de diálogo y la música se agacha
PISTAS += [dict(sfx="s_perlman", en="narra tus diapositivas del final|fin", vol=1.0, voz=True)]
