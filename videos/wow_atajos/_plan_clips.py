# -*- coding: utf-8 -*-
"""PLAN de clips (lo lee asignar_clips.py): frase → [(video, ini, fin, qué se ve[, recorte x0,y0,x1,y1])]. Segundos del video ORIGINAL.
«POR MIRAR» = nadie lo ha visto: el rango es donde hay que BUSCAR, no un corte (cortar lo salta). Al bajarlo: _hoja.py <id>, y cambiar por cortes ≤ 4 s.
Lo «visto» sale de los crudos de wow_premios_ocultos, SOLO segundos que no se colocaron en ese video, o que allá quedaron tapados del todo por el Atlas (cotejado con su plan y con su MASTER el 31-dic). Todo es WoW Forever.
Prohibidos de esos crudos: cw3ULEHdSbA (es de 2019, no es Forever) · KhTf8XBownA 59-67 (logo) · sQDAyCKK66Q 22-24, 42-45 y 69-73 (rótulos en alemán del autor)."""
M = "POR MIRAR: "; FON = "fondo neutro: "
CRUDOS = ["../wow_premios_ocultos/bodega/_crudo"]
XK = "_xKv0JIPoRM"; OI, FQ, KY, L2, SQ, KH, PR, XZ = "Oin1fK3-iNo", "FqX4iqC5o4U", "KY6uK4GaF8c", "L2khCHrHFX0", "sQDAyCKK66Q", "KhTf8XBownA", "pRgsxe7eRrg", "XztAXwcfKME"
CAJA = {"L:wow_premios_ocultos/scene-020": (.17, .10, .78, .71), XK: (.08, .02, .92, .86), SQ: (.12, 0, .88, .76), PR: (.03, .055, .97, .905)}   # 1-ene §R92: cuadro completo con el HUD del juego; solo se quitan el marco del canal (PR), su web (XK) y su Discord (SQ)
GAMA = {SQ: 1.35, OI: 1.15, FQ: 1.2, KH: 1.2}
# lo que tapa del todo una toma del Atlas (efectos.py / atlas/reparto.py, segundos del video). Si una toma se mueve o se cae, cambiarlo aquí y volver a colocar.
TAPA = [(0, 13.7), (25.4, 36.7), (55.8, 63.0), (67.5, 74.0), (105.7, 116.4), (145.3, 157.2), (160.8, 177.2), (180.7, 185.9), (206.0, 216.6), (224.2, 243.9), (257.9, 268.4), (271.1, 288.2), (318.3, 331.5), (376.6, 385.5), (441.6, 452.1)]
RELLENO = [(PR, 44, 48, "relleno bajo las tomas del Atlas: no se ve")]
ANCLAS = {"p2_1": {2: "La otra"}, "p1_6": {2: "Los guardias"}}
COM = {"p11_4": "UgwAmZTqNw-0jynQJrx4AaABAg", "p9_0": "Ugya-OlKRZraoTMHN2t4AaABAg", "p8_4": "UgxY42JikVnQKprZMkJ4AaABAg", "p6_4": "UgwMWrnqjFFZCsUW3bB4AaABAg", "p3_5": "Ugy0J59oRjfWZKzP-uV4AaABAg"}
RESPALDO = {}
TM, VA, DA, OR, GN, CO, CR, TA, MA, PB, RN, GR, LO, GU, PI, HY, AB = ("7nVmZ7kHpvQ", "EYNfcDPzp44", "BDBN-lKdJFU", "4LlbemDSS7Y", "MUgKRsYcpsw", "Sr1_S8sqdKg", "behXfa938x0", "V_vp_xNu2tI", "OScWdIDTYc4", "PDgNRVrlVTc", "Cvi6NtI0Jto", "T9yfN-4dIo8", "wvmrYTmvYcs", "G6Y5vRFKM4k", "Haa4swSQ1GI", "t5ujsTeTkl8", "FN9hnVGRATs")
PLAN = {
 "gancho_1": [(GR, 40, 75, M + "el mundo en gris, de fantasma"), (TA, 40, 125, M + "Tanaris, junto al muelle")],
 "gancho_3": [(KH, 248, 251.9, "caminando por el sendero, de noche (el camino largo)"), (KH, 259, 263.9, "sigue por el sendero (el camino largo)"), (PR, 48, 51.9, "a pie entre las colinas de Loch Modan")],
 "p12_0": [(GU, 10, 85, M + "en el guiverno, vuelo de ruta (quitar franjas)")], "p12_2": [(GU, 10, 85, M + "el guiverno en vuelo (solo hacen falta 4,5 s)")], "p12_3": [(GU, 10, 85, M + "el guiverno en vuelo y al aterrizar (la voz dice «grifo»: mejor si sale un grifo)")],
 "p11_0": [(PI, 0, 24, M + "brujos en el portal de invocación")], "p11_1": [(PI, 0, 24, M + "la piedra de encuentro de afuera, si se ve")],
 "p11_3": [(SQ, 26, 28.9, "tres jugadores juntos peleando en la mina"), (SQ, 32, 35.6, "el grupo avanza por la mina"), (SQ, 39.2, 41.8, "el grupo reunido en la mina"), (PI, 0, 24, M + "el grupo en la puerta, con el brujo")],
 "p11_4": [(XZ, 375, 378.8, FON + "por el camino de Vallefresno"), (PR, 60, 63.9, FON + "Loch Modan"), (PR, 107, 110, FON + "Loch Modan"), (XZ, 407, 409.8, FON + "Vallefresno"), (XZ, 950, 952.9, FON + "Vallefresno, de noche")],
 "p10_0": [(XK, 16.5, 18.2, "la Garganta de Fuego"), (XK, 20.6, 21.9, "la Garganta de Fuego"), (LO, 45, 85, M + "Montaña Roca Negra y la Garganta de Fuego (4,8 s)")], "p10_2": [(LO, 45, 85, M + "las Tierras Inhóspitas (solo 3,6 s: lo demás es Atlas)")], "p10_4": [(LO, 45, 85, M + "la Garganta por dentro (solo 3,6 s: lo demás es Atlas)")],
 "p9_0": [(KH, 252, 255.9, FON + "Costa Oscura de noche, tierra de la Alianza"), (KH, 256.2, 257.8, FON + "Costa Oscura de noche"), (PR, 33, 36.9, FON + "Loch Modan, el lago")],
 "p9_1": [(CO, 100, 185, M + "el barco de Menethil a Costasur"), ("9DrcK9-4dTs", 10, 75, M + "otro barco: es OTRA ruta, solo apoyo")], "p9_3": [(CO, 100, 185, M + "el barco llega a Costasur (solo 7,6 s: lo demás es Atlas)")],
 "p8_0": [(CR, 0, 61, M + "entrando a los Claros del Río desde Crestagrana")], "p8_2": [("L:wow_premios_ocultos/scene-020", 1, 3.9, "la playa de Tanaris, al mar"), (TA, 40, 125, M + "el muelle de Tanaris y el barco (solo 2,7 s: lo demás es Atlas)")],
 "p8_4": [(KH, 54, 57.9, FON + "una zancadora rara, encontrada al pasar"), (KH, 98, 101.9, FON + "la zancadora con sus crías"), (PR, 167, 170.9, FON + "vagando por Loch Modan"), (PR, 103, 106.5, FON + "Loch Modan")],
 "p7_0": [(GN, 30, 140, M + "Gnomeregan por dentro (quitar franjas)")], "p7_1": [(GN, 30, 140, M + "Gnomeregan, el jefe si sale (hay pegatina `electrocutor`)")], "p7_3": [(GN, 30, 140, M + "el grupo en Gnomeregan")], "p7_4": [(GN, 30, 140, M + "Gnomeregan, pasillos")],
 "p6_0": [(FQ, 37, 39.2, "pelea en una sala de piedra de Roca Negra"), (OI, 29, 32.9, "las ruinas rojas de Roca Negra"), (OI, 139, 142.9, "las ruinas rojas, un enano junto a su cañón"), (PB, 270, 445, M + "Profundidades de Roca Negra")],
 "p6_1": [(OI, 13, 16.9, "dentro de la Montaña Roca Negra: la lava y las cadenas"), (FQ, 56, 57.95, "la cadena sobre la lava"), (RN, 65, 105, M + "interior de la montaña, camino a la tumba de Franclorn")],
 "p6_3": [(FQ, 50, 53, "las salas de ladrillo de Roca Negra"), (FQ, 40.2, 43.4, "dentro de la Montaña Roca Negra"), (PB, 270, 300, M + "Profundidades de Roca Negra"), (PB, 415, 445, M + "Profundidades, puertas"), (OI, 35, 38.9, "las ruinas rojas de Roca Negra, de cerca")],
 "p6_4": [(PR, 65, 68.9, FON + "Loch Modan, en combate"), (PR, 52, 55.9, FON + "Loch Modan")], "p6_5": [(FQ, 77.1, 80.9, FON + "las ruinas rojas de Roca Negra"), (FQ, 80.9, 83.9, FON + "lo mismo")],
 "p5_0": [(MA, 175, 300, M + "la entrada de Maraudon")], "p5_1": [(MA, 175, 300, M + "Maraudon por dentro (hay pegatina `theradras`)")], "p5_2": [(MA, 175, 300, M + "Maraudon por dentro (hay pegatinas `vara`, `diamante`, `celebras`)")], "p5_4": [(MA, 175, 300, M + "el portal de Maraudon y las cascadas")],
 "p4_0": [(OR, 76, 79.6, "pisa la plataforma y aparece en Gnomeregan"), (OR, 80.4, 84, "ya adentro de Gnomeregan"), (OR, 84.2, 86.7, "la plataforma de llegada")], "p4_1": [(GN, 30, 140, M + "Gnomeregan o Dun Morogh"), (OR, 45, 47.7, "vuela hacia el otro continente")], "p4_2": [(OR, 4, 7.9, "calle de Orgrimmar"), (OR, 9, 12, "entra al taller"), (OR, 12.2, 15.9, "Nogg con la exclamacion"), (OR, 21.8, 24, "acepta la mision")], "p4_3": [(OR, 27, 30.8, "Sovik en el taller"), (OR, 48, 51.8, "Bahia del Botin"), (OR, 53, 55, "Scooty junto a la plataforma"), (OR, 64, 66.4, "Scooty entrega el aparato")], "p4_4": [(OR, 68, 71.8, "Scooty y la plataforma"), (OR, 72, 74.8, "el aparato en la bolsa")], "p4_5": [(OR, 55.2, 59, "la plataforma goblin"), (OR, 61, 64, "Scooty la calibra"), (OR, 42.1, 45, "vuelo sobre la costa")],
 "p3_0": [(XZ, 388.6, 392.4, FON + "Vallefresno"), (XZ, 427.3, 431.2, FON + "Vallefresno")], "p3_6": [(PR, 40, 42.9, FON + "Loch Modan"), (PR, 56, 58.9, FON + "Loch Modan"), (PR, 98, 100.9, FON + "Loch Modan")],
 "p3_2": [(TA, 40, 125, M + "Gadgetzan / Tanaris"), (HY, 60, 160, M + "Vista Eterna o Cuna del Invierno, si sale")],
 "p3_5": [(PR, 37, 39.9, FON + "Loch Modan"), (PR, 69, 71.9, FON + "Loch Modan")],
 "p2_0": [(GR, 40, 75, M + "el mundo en gris, de fantasma")], "p2_2": [(GR, 40, 75, M + "de fantasma, corriendo de regreso")],
 "p2_1": [(L2, 9, 11.95, "Cuna del Invierno, el camino nevado a Vista Eterna"), (KY, 22, 24.3, "Monte Hyjal, el bosque desde un tronco"), (KY, 62, 64.9, "Monte Hyjal, entre los árboles")],
 "p2_3": [(KY, 64.9, 67.9, "Monte Hyjal, llega al claro del bosque"), (KY, 81, 83.1, "Monte Hyjal, sube por el bosque"), (KY, 48.8, 50.7, "Monte Hyjal, entre los árboles"), (HY, 60, 160, M + "Hyjal: la entrada")], "p2_4": [(KY, 12.2, 14.9, "Monte Hyjal, trepando un tronco"), (KY, 7, 10.9, "Monte Hyjal, sobre el camino"), (KY, 33, 35.4, "Monte Hyjal, desde un tronco"), (HY, 60, 160, M + "Hyjal")],
 "p1_0": [(VA, 92.5, 96, "la Isla Zephras flotando, desde el barco"), (VA, 97.5, 100.4, "la isla con el letrero de sus muelles")], "p1_1": [(VA, 60.3, 63.9, "el barco sale de Valanaar, con sus terrazas"), (VA, 76.6, 80.2, "el letrero de Valanaar"), (VA, 84.2, 87.2, "el barco en el cielo")], "p1_2": [(VA, 88, 91.4, "las torres de Valanaar en el aire"), (VA, 123.2, 126.4, "el letrero de Mulgore: llega el barco"), (DA, 45, 130, M + "Dalaran y su muelle"), (TM, 40, 240, M + "la torre de Mulgore")],
 "p1_3": [(VA, 105.8, 109.4, "la isla queda atras"), (VA, 114, 117.6, "las columnas de nubes"), (VA, 127.6, 131.4, "ya en Kalimdor: el barco gira")], "p1_4": [(DA, 45, 130, M + "sube al barco en Dalaran"), (VA, 66, 69.6, "a bordo, saliendo del pueblo"), (VA, 233.6, 236.9, "cruza el muelle hacia el otro barco"), (TM, 40, 240, M + "el otro barco")], "p1_5": [(VA, 222.2, 226, "los dos barcos en los muelles"), (AB, 65, 125, M + "a bordo del barco volador, de noche")],
 "p1_6": [(VA, 184.6, 188.4, "baja por la rampa en Mulgore"), (VA, 194, 197.8, "camina hacia las tiendas tauren"), (VA, 200.2, 203.4, "llega a la tienda, con gente adentro"), (TM, 40, 240, M + "la cubierta y la llegada a Mulgore"), (SQ, 15, 18.4, "Mulgore de noche, orilla del bosque"), (SQ, 18.4, 21.2, "Mulgore de noche: jugadores de la Horda"), (SQ, 75, 78.9, "Mulgore de noche, el camino de piedra")],
 "p1_7": [(AB, 65, 125, M + "a bordo, en el cielo"), (VA, 101.2, 105, "Valanaar y su isla en medio del cielo"), (VA, 110.4, 113.8, "solo cielo y la isla al fondo"), (VA, 190, 191.9, "el barco en el muelle")],
 "cierre_0": [(PI, 0, 24, M + "el portal del brujo"), (VA, 118, 119.8, "la isla Zephras: las columnas")], "cierre_1": [(GU, 10, 85, M + "vuelo de ruta"), (VA, 133.2, 137, "el barco sobre Mulgore"), (VA, 171.6, 175, "el barco llega al muelle")],
 "cierre_2": [("RVakV_CVtGk", 4, 4.95, FON + "un camino entre colinas"), (KH, 73.2, 76.6, FON + "la zancadora de cerca"), (PR, 88, 90.9, FON + "Loch Modan")],
 "cierre_3": [(KH, 50, 53.9, "la zancadora rara (de los premios ocultos)"), (KH, 102, 104, "la zancadora de frente"), (XZ, 439.2, 443.1, "pelea en Vallefresno (esos segundos los tapó el Atlas en premios ocultos)")],
}

# ---- 1-ene: respaldo con capturas del juego (Wowpedia, _wiki_fotos.py → _fotos.py) y Vista Eterna/Orgrimmar de crudos propios. Al bajar el video de una frase, sus planos reales sustituyen a estos.
def _f(n, a, b, ve): return (f"FOTO_{n}", a, b, "foto: " + ve)
_R = {
 "gancho_1": [_f("gris", 0, 4, "el sanador de espíritus, mundo en gris"), _f("gris_b", 0, 4, "el sanador, de cerca"), _f("puerto", 0, 4, "el muelle de Tanaris"), _f("tanaris", 0, 3, "las dunas de Tanaris")],
 "p12_0": [_f("grifo", 0, 4, "el grifo de la Alianza"), _f("guiver", 0, 4, "el guiverno de la Horda")], "p12_2": [_f("grifo_s", 0, 4, "grifo con jinete al atardecer"), _f("guiver_b", 0, 2, "el guiverno")],
 "p12_3": [_f("guiver_b", 2, 6, "el guiverno"), _f("grifo_s", 4, 8, "el grifo, hacia la cabeza"), _f("grifo_b", 0, 4, "el grifo, de cerca"), _f("grifo", 4, 7, "el grifo")],
 "p11_0": [_f("piedra_b", 0, 3.9, "la piedra de encuentro")], "p11_1": [_f("piedra", 0, 4, "gente junto a la piedra de encuentro"), _f("piedra", 4, 8, "la piedra de encuentro, arriba")],
 "p10_0": [(XK, 16.5, 18.2, "la Garganta de Fuego"), (XK, 20.6, 21.9, "la Garganta de Fuego"), _f("garganta", 0, 2, "la Garganta de Fuego")], "p10_2": [_f("tierras", 0, 4, "las Tierras Inhóspitas")], "p10_4": [_f("garganta_b", 0, 4, "la Garganta de Fuego")],
 "p9_1": [_f("elune", 0, 4, "el barco en el muelle"), _f("mene", 0, 4, "el puerto de Menethil"), _f("elune", 4, 7, "el barco, hacia la vela")], "p9_3": [_f("costa", 0, 4, "Costasur y su muelle"), _f("costa_b", 0, 4, "Costasur desde la loma")],
 "p8_0": [_f("crest", 0, 4, "las Montañas Crestagrana"), _f("crest_p", 0, 4, "el puente de Villa del Lago"), _f("crest_c", 0, 4, "el camino de Crestagrana"), _f("crest", 4, 6, "Crestagrana")],
 "p8_2": [("L:wow_premios_ocultos/scene-020", 1, 3.9, "la playa de Tanaris, al mar")],
 "p7_0": [_f("gn_ent", 0, 3, "la entrada de Gnomeregan"), _f("gn_pas", 0, 3, "pasillos de Gnomeregan")], "p7_1": [_f("electro", 0, 4, "el Electrocutor 6000"), _f("electro_b", 0, 4, "el Electrocutor 6000, de cerca")],
 "p7_3": [_f("gn_dorm", 0, 4, "el dormitorio de Gnomeregan"), _f("gn_tren", 0, 4, "la estación del tren de Gnomeregan"), _f("gn_dorm_b", 0, 4, "el dormitorio de Gnomeregan")],
 "p7_4": [_f("gn_ent", 4, 8, "bajando a Gnomeregan"), _f("gn_pas", 3, 7, "pasillos de Gnomeregan"), _f("gn_sala", 0, 4, "la sala de máquinas"), _f("gn_sala_b", 0, 3, "la sala de máquinas")],
 "p5_0": [_f("ma_ent", 0, 4, "la entrada de Maraudon"), _f("ma_ent_b", 0, 2, "la puerta de Maraudon")], "p5_1": [_f("ma_ent_b", 2, 6, "la puerta de Maraudon"), _f("ma_hueco", 0, 3, "las cuevas de Maraudon"), _f("thera", 3, 7, "la princesa Theradras")],
 "p5_2": [_f("ma_vyle", 0, 4, "el trono de Lenguavil"), _f("ma_hueco", 4, 8, "las cuevas de Maraudon"), _f("cele", 2, 6, "Celebras el Redimido"), _f("ma_vyle", 4, 8, "ruinas dentro de Maraudon")],
 "p5_4": [_f("casc", 0, 4, "las Cascadas del Canto de la Tierra"), _f("casc_b", 0, 4, "las cascadas"), _f("casc", 4, 8, "las cascadas, hacia arriba"), _f("thera_cas", 0, 2, "el fondo de Maraudon")],
 "p4_1": [(OR, 45, 47.7, "vuela hacia el otro continente"), _f("gn_ent", 3, 7, "Dun Morogh, tierra de enanos")],
 "p3_1": [(OR, 38.5, 41.8, "sale del taller de ingeniería"), _f("gadget", 4, 8, "Gadgetzan"), _f("puerto_b", 0, 4, "casas goblin junto al mar"), _f("everlook_n", 0, 4, "Vista Eterna de noche")],
 "p3_2": [_f("gadget", 0, 4, "Gadgetzan desde arriba"), _f("gadget_b", 0, 4, "Gadgetzan"), (L2, 12, 15.5, "entra a Vista Eterna"), (L2, 15.6, 17.9, "dentro de Vista Eterna"), _f("gadget_b", 4, 7, "Gadgetzan"), _f("tanaris", 3, 6, "las dunas de Tanaris")],
 "p3_3": [(L2, 18, 20.4, "los puestos de Vista Eterna"), _f("puerto_b", 4, 7, "casas goblin"), _f("everlook", 0, 4, "Vista Eterna"), _f("everlook", 4, 7, "Vista Eterna, de cerca")],
 "p3_4": [_f("everlook_n", 4, 7, "Vista Eterna de noche"), _f("puerto", 4, 8, "el muelle goblin de Tanaris"), _f("winter_l", 4, 7, "Cuna del Invierno")],
 "p2_0": [_f("gris", 4, 8, "el sanador de espíritus, mundo en gris"), _f("gris_c", 0, 4, "el sanador de espíritus"), _f("gris_b", 4, 6, "el sanador de espíritus")],
 "p2_2": [_f("sanador", 0, 4, "el sanador de espíritus"), _f("sanador", 4, 7, "el sanador, de cerca"), _f("winter", 0, 4, "Cuna del Invierno"), _f("winter_l", 0, 4, "el lago de Cuna del Invierno")],
 "cierre_0": [_f("grifo_b", 4, 6, "el grifo"), _f("piedra_b", 4, 6, "la piedra de encuentro"), _f("osprey", 0, 2, "un barco"), _f("gn_sala_b", 3, 5, "Gnomeregan"), _f("gris_c", 4, 6, "el sanador de espíritus"), (VA, 128, 129.9, "la isla Zephras: las columnas")],
}
PLAN = {**PLAN, **{k: v + [x for x in PLAN.get(k, []) if x[3].startswith(M)] for k, v in _R.items()}}
ANCLAS.update({"gancho_1": {3: "Y hay un abalorio"}, "p12_3": {2: "El grifo sí"}, "p9_1": {2: "Este es solo"}, "p5_1": {3: "la princesa"}, "p5_2": {3: "Luego ayudas"}, "p7_0": {}, "p4_1": {2: "es cruzar"}, "p3_2": {3: "El otro es", 5: "Sí, el primero"},
               "p2_2": {3: "cerca de la entrada"}, "cierre_0": {2: "un brujo", 3: "un barco", 4: "dos llaves", 5: "dos fantasmas", 6: "y una isla"}})

# ---- 1-ene: completar las cortas (clips propios de wow_bandas_9dic copiados a bodega/_crudo/BANDA_*, más cortes de VA y PR)
_C = {"128": (.12, .10, .88, .86), "121": (.30, .05, .88, .63), "099": (.10, .10, .86, .86), "122": (.02, .20, .80, .98), "026": (.30, .08, .84, .62), "042": (.10, .10, .84, .66), "043": (.20, .14, .80, .70)}
def _b(n, a, b, ve): return (f"BANDA_{n}", a, b, ve)   # 1-ene §R92: a cuadro completo
_MAS = {  # frase: (posición, planos)
 "p11_0": [(0, _b("128", .5, 3.5, "un grupo montado sale de Ventormenta"))], "p11_1": [(9, _b("099", 1, 4.2, "el grupo sigue de largo"))], "p11_3": [(9, _b("121", 2, 5, "el grupo a la salida de la cueva"))],
 "p8_4": [(9, (PR, 34, 36.5, FON + "a la orilla de Loch Modan"))],
 "p6_0": [(1, _b("063", 3, 6, "Profundidades de Roca Negra: la lava"))], "p6_1": [(9, _b("124", 1, 4.9, "los pasillos de Roca Negra"))], "p6_3": [(9, _b("136", 5, 8.5, "una puerta de Profundidades de Roca Negra"))],
 "p6_4": [(9, (PR, 25, 27.9, FON + "Loch Modan, de camino"))], "p6_5": [(9, _b("010", 1, 4, FON + "Profundidades de Roca Negra"))],
 "p3_5": [(1, (PR, 91.5, 94.9, FON + "Loch Modan, entre colinas"))], "p3_6": [(9, (PR, 106.6, 109.9, FON + "Loch Modan")), (1, (PR, 29.5, 32.5, FON + "Loch Modan, entre colinas"))],
 "p2_1": [(1, _b("026", 1, 4, "Cuna del Invierno, sobre la nieve"))], "p2_4": [(1, _b("043", 1, 4.5, "Cuna del Invierno, a pie"))],
 "p1_2": [(1, (VA, 92, 95.9, "las torres de Valanaar y la isla")), (1, (VA, 80.5, 83.5, "el barco entra a Valanaar"))], "p1_4": [(0, (VA, 72, 75.5, "a bordo, saliendo del pueblo")), (9, (VA, 142, 145.9, "el siguiente barco, ya sobre Mulgore"))],
 "p1_5": [(9, (VA, 228.6, 231.5, "el pasajero y el barco en el muelle"))], "p1_7": [(0, (VA, 105.8, 109.6, "a bordo, entre las nubes"))],
 "cierre_1": [(0, _f("guiver", 4, 8, "el guiverno de la Horda"))], "cierre_2": [(9, (PR, 95, 97.5, FON + "Loch Modan"))], "cierre_3": [(9, _b("122", 3.5, 7, "la ciudad, de despedida"))],
}
for k, L in _MAS.items():
    q = [x for x in PLAN[k] if not x[3].startswith(M)]; r = [x for x in PLAN[k] if x[3].startswith(M)]
    for i, x in L: q.insert(i, x)
    PLAN[k] = q + r
ANCLAS.update({"p2_1": {3: "La otra"}, "p1_4": {3: "Cruzas", 4: "el siguiente barco"}, "p1_2": {5: "oeste va a Mulgore"}, "cierre_1": {2: "aprende el camino"}})

# ---- 1-ene 11:12: correcciones tras mirar las hojas (letrero ajeno, nombre encima, Theradras sin cabeza, tramos repetidos, el globo raro de Vista Eterna)
def _cambia(k, viejo, nuevo): PLAN[k] = [y for x in PLAN[k] for y in (nuevo if (x[0], x[1]) == viejo else [x])]
_cambia("p6_4", (PR, 25), [(PR, 59, 60, FON + "Loch Modan")]); _cambia("p6_0", ("BANDA_063", 3), [_b("063", 5.7, 8.7, "Profundidades de Roca Negra: la lava")])
_cambia("p5_4", ("FOTO_thera_cas", 0), [_f("thera", 0, 2.9, "el fondo de Maraudon, con Theradras")]); _cambia("p8_0", ("FOTO_crest_c", 0), [_f("crest_p", 4, 7, "el puente de Villa del Lago")])
_cambia("p1_2", (VA, 92), [(VA, 69.7, 72, "el barco, junto a las terrazas de Valanaar")]); _cambia("p1_7", (VA, 105.8), [(VA, 177.5, 181.2, "el barco, parado en el muelle: esperar")])
_cambia("p3_3", ("FOTO_everlook", 0), [(L2, 39.3, 42.4, "las calles de Vista Eterna")]); _cambia("p3_3", ("FOTO_everlook", 4), [(L2, 20.5, 22.4, "los puestos de Vista Eterna, de cerca"), _f("winter", 4, 7, "Cuna del Invierno")])
_cambia("p1_4", (VA, 233.6), [(VA, 231.6, 234.9, "cruza el muelle hacia el otro barco")]); _cambia("p1_5", (VA, 228.6), [(VA, 226.1, 228.9, "el pasajero rodea el muelle")])
_cambia("cierre_0", (VA, 128), [(VA, 118, 119.8, "la isla Zephras: las columnas")]); _cambia("cierre_0", ("FOTO_osprey", 0), [_f("elune", 6.1, 7.9, "el barco de la Alianza")])
# ---- 1-ene 11:20: las frases que repetían clips
_cambia("p12_2", ("FOTO_guiver_b", 0), [_f("guiver_b", .2, 2.2, "el guiverno, de cerca")])
PLAN["p12_3"] = [_f("guiver_b", 2.2, 6, "el guiverno"), _f("grifo", 4, 7.3, "el grifo"), _f("grifo_s", 4, 8, "el grifo, hacia la cabeza"), _f("grifo_b", 0, 3.5, "el grifo, de cerca")]; ANCLAS["p12_3"] = {3: "El grifo sí"}
PLAN["p9_4"] = [_f("auber", 1, 4, "Auberdine, en Kalimdor")]; PLAN["p2_4"].insert(3, _b("042", .5, 3.5, "Cuna del Invierno, entre los pinos"))
_cambia("cierre_0", ("FOTO_grifo_b", 4), [_f("grifo_b", 3.5, 6, "el grifo")]); PLAN["cierre_0"].append((VA, 218.3, 221.8, "los dos barcos en sus muelles: el pasillo"))
PLAN["cierre_1"].insert(1, _f("grifo_c", 0, 4, "el jinete del grifo")); ANCLAS["cierre_1"] = {3: "aprende el camino"}

# ---- 1-ene 12:40 (§R92): clips reales en lugar de fotos. Guiverno, Maraudon y Gnomeregan traen franjas negras: solo se recortan ellas
GV, FA = "G6Y5vRFKM4k", "T9yfN-4dIo8"; _CG = (.128, .1285, .872, .8715); _CL = (.145, .1445, .855, .8525)
def _g(a, b, ve): return (GV, a, b, ve, _CG)
def _ma(a, b, ve): return (MA, a, b, "Maraudon: " + ve, _CL)
def _gn(a, b, ve): return (GN, a, b, "Gnomeregan: " + ve, _CL)
_REAL = {
 "gancho_1": ([(FA, 50.5, 54.4, "de fantasma, sobre la cadena de Roca Negra"), (FA, 68.2, 71.5, "de fantasma, en la tumba de Forjador")], {}),
 "p12_0": ([_g(13, 16.9, "vuelo de ruta en guiverno"), _g(20, 23.9, "el guiverno, sobre la sabana")], None),
 "p12_2": ([_g(28, 31.9, "el guiverno, entre las palmeras"), _g(36, 39.9, "el guiverno, sobre el río")], None),
 "p12_3": ([_g(43, 46.9, "el guiverno, junto a la montaña"), _g(50, 53.9, "el guiverno, entre las torres"), _f("grifo", 4, 7.3, "el grifo"), _g(62, 65.9, "el guiverno llega a la ciudad")], {3: "El grifo sí"}),
 "p9_1": ([(CO, 100, 103.9, "a bordo del barco de la Alianza"), (CO, 107, 109.2, "la orilla, desde el barco"), (CO, 110.5, 114, "los pasajeros en cubierta"), (CO, 116.5, 119.9, "el barco, mar adentro")], {2: "Este es solo"}),
 "p9_3": ([(CO, 150.5, 154.4, "el barco de la Alianza, lleno"), (CO, 160, 163.9, "los acantilados, desde el barco")], None),
 "p9_4": ([(CO, 168.5, 172, "el barco sigue su ruta")], None),
 "p7_0": ([_gn(40.4, 44.4, "el pasillo de la entrada"), _gn(48.6, 50.4, "las pasarelas")], {}),
 "p7_1": ([_gn(117.3, 121, "el Electrocutor 6000, en plena pelea"), _gn(121.6, 125.4, "la sala del jefe")], None),
 "p7_3": ([_gn(90, 93.2, "los dormitorios"), _gn(52.2, 56.1, "el túnel de los engranes"), _gn(105.4, 109.2, "la sala de lanzamiento")], None),
 "p7_4": ([_gn(79.6, 83.5, "pasillo tras pasillo"), _gn(83.6, 87.4, "pasillo tras pasillo"), _gn(133.2, 136.6, "las rampas")], None),
 "p5_0": ([_ma(178.8, 182.6, "los cristales morados"), _ma(182.8, 185, "la cueva de los cristales")], None),
 "p5_1": ([_ma(194.5, 198.4, "el túnel"), _ma(276.6, 280.5, "las aguas del fondo"), _ma(284.6, 288.2, "la cascada, camino a Theradras")], {2: "la princesa"}),
 "p5_2": ([_ma(206.5, 210.4, "los enemigos del camino"), _ma(214.5, 218.4, "las ruinas"), _ma(220, 223.9, "la sala morada"), _ma(228, 230.4, "el grupo sigue")], {3: "Luego ayudas"}),
 "p5_4": ([_ma(232.5, 236.4, "el grupo, peleando"), _ma(240, 243.9, "el grupo cruza el agua"), _ma(250, 253.9, "el grupo en la roca")], None),
 "p6_1": ([(FA, 40, 43.9, "el portón de la Montaña Roca Negra, de fantasma"), (FA, 63, 66.9, "la tumba de Forjador, de fantasma"), (OI, 13, 16.9, "dentro de la Montaña Roca Negra")], None),
 "p2_0": ([(FA, 45, 48.9, "de fantasma, todo gris"), (FA, 55, 58.9, "de fantasma, sobre la cadena")], None),
 "p1_2": ([(VA, 88, 91.4, "las torres de Valanaar en el aire"), (VA, 69.7, 72, "el barco, junto a las terrazas de Valanaar"), (DA, 83, 86.9, "el barco llega al muelle de Dalaran"), (VA, 123.2, 126.4, "el letrero de Mulgore: llega el barco")], {3: "El del muelle este", 4: "oeste va a Mulgore"}),
 "p1_4": ([(DA, 92.5, 96.4, "sube al barco en Dalaran"), (VA, 80.5, 83.5, "el barco entra a Valanaar"), (VA, 231.6, 234.9, "cruza el muelle hacia el otro barco"), (VA, 142, 145.9, "el siguiente barco, ya sobre Mulgore")], {2: "Bajas en la isla", 3: "Cruzas", 4: "el siguiente barco"}),
}
def _pon(D):
    for k, (L, an) in D.items():
        PLAN[k] = L
        if an is not None: ANCLAS[k] = an
        elif k in ANCLAS: del ANCLAS[k]
_pon(_REAL)

# segunda vuelta (1-ene 12:50): lo que ya estaba bajado y era mejor que una foto (en BANDA_010/124 el jugador es un fantasma dentro de Roca Negra)
B26, B43, B10, B124, B136 = "BANDA_026", "BANDA_043", "BANDA_010", "BANDA_124", "BANDA_136"
PLAN["gancho_1"] += [(B136, .3, 4.2, "un fantasma ante las puertas de Roca Negra")]
PLAN["p2_0"] += [(FA, 59, 61.9, "de fantasma, por la cadena de Roca Negra")]
PLAN["p5_1"].insert(0, _ma(190.7, 194.4, "la bajada")); ANCLAS["p5_1"] = {3: "la princesa"}
PLAN["p5_4"].append(_ma(254.1, 257.9, "el grupo sigue bajando"))
PLAN["p7_4"].append(_gn(125.5, 127.4, "otro pasillo"))
PLAN["p2_2"] = [(B10, 1.2, 5, "un espíritu corre por Roca Negra"), (B124, .3, 3.9, "un espíritu, dentro de la mazmorra"), (B43, 5, 8.9, "la nieve de Cuna del Invierno"), (B26, 4.6, 8.5, "Cuna del Invierno, de noche")]
PLAN["cierre_0"] = [_g(70, 72.4, "un vuelo de ruta"), _f("piedra_b", 4, 6, "la piedra de encuentro"), (CO, 172.1, 174.6, "el barco de la Alianza"), _gn(109.3, 111, "la sala de Gnomeregan"), (FA, 72, 74, "de fantasma"), (VA, 118, 119.8, "la isla Zephras: las columnas"), (VA, 218.3, 221.8, "los dos barcos en sus muelles: el pasillo")]
ANCLAS["cierre_0"] = {2: "un brujo", 3: "un barco", 4: "dos llaves", 5: "dos fantasmas", 6: "y una isla"}
PLAN["cierre_1"] = [_g(74, 77.9, "vuelo de ruta"), _g(79.5, 83.4, "el guiverno, sobre la ciudad"), (VA, 133.2, 137, "el barco sobre Mulgore"), (VA, 171.6, 175, "el barco llega al muelle")]

# tercera vuelta (1-ene 13:05): hojas miradas. Fuera pantallas de carga, zooms de chat y círculos dibujados; Maraudon se corre a la izquierda
# para no cortar el minimapa; entran Tanaris (TA), Vista Eterna (HY) y los Claros del Río (CR), recién bajados
_CL2 = (.115, .1445, .825, .8525)
def _m2(a, b, ve): return (MA, a, b, "Maraudon: " + ve, _CL2)
for _k in ("p5_0", "p5_1", "p5_2", "p5_4"): PLAN[_k] = [(x[0], x[1], x[2], x[3], _CL2) if x[0] == MA else x for x in PLAN[_k]]
PLAN["p5_1"][0] = _m2(263.3, 267, "el grupo baja"); PLAN["p5_2"][2] = _m2(221.7, 225.6, "la sala morada")
PLAN["p7_0"] = [_gn(41.7, 44.5, "el pasillo de la entrada"), _gn(48.6, 51.6, "las pasarelas")]
PLAN["p7_1"] = [_gn(117.3, 121, "el Electrocutor 6000, en plena pelea"), _gn(127.6, 131.4, "los pasillos, en combate")]
PLAN["p7_3"] = [_gn(90, 93.2, "los dormitorios"), _gn(52.2, 54.4, "el túnel de los engranes"), _gn(68.2, 70.1, "una pelea en la caverna"), _gn(105.4, 109.2, "la sala de lanzamiento")]
PLAN["p3_1"] = [(OR, 38.5, 41.8, "sale del taller de ingeniería"), (HY, 101.3, 105.2, "Vista Eterna, pueblo goblin"), (TA, 100.7, 104.6, "el barco goblin, frente a Tanaris"), (HY, 126.6, 130.5, "las casas de Vista Eterna")]
PLAN["p3_2"] = [_f("gadget", 0, 4, "Gadgetzan desde arriba"), (TA, 96.7, 100.6, "la costa de Tanaris, desde el barco"), (L2, 12, 15.5, "entra a Vista Eterna"), (L2, 15.6, 17.9, "dentro de Vista Eterna"), (TA, 82.2, 85.7, "la costa de Tanaris"), (TA, 53, 56, "en la cubierta del barco")]
PLAN["p3_3"] = [(L2, 18, 20.4, "los puestos de Vista Eterna"), (HY, 105.3, 109.2, "la puerta de Vista Eterna"), (L2, 39.3, 42.4, "las calles de Vista Eterna"), (L2, 20.5, 22.4, "los puestos de Vista Eterna, de cerca")]
PLAN["p3_4"] = [(HY, 109.3, 113.1, "sale a Cuna del Invierno"), (HY, 140.8, 144.5, "las calles de Vista Eterna, montado"), (HY, 151.5, 154.5, "Vista Eterna, con las bolsas abiertas")]
PLAN["p8_0"] = [(CR, .3, 4.2, "el camino de Crestagrana"), (CR, 33.5, 37.4, "entra a los Claros del Río"), (CR, 48.5, 52.4, "los Claros del Río"), (CR, 54, 57.9, "los Claros del Río, por el camino")]
PLAN["p8_2"] = [("L:wow_premios_ocultos/scene-020", 1, 3.9, "la playa de Tanaris, al mar"), (TA, 46.2, 50.1, "el barco llega al muelle")]
PLAN["cierre_0"][3] = _gn(66.2, 67.9, "la caverna"); PLAN["cierre_0"][5] = (VA, 116.9, 118.7, "la isla Zephras: las columnas")
# 1-ene 13:10, tras mirar las hojas: óvalo verde, ventana de talentos y cubierta del barco repetida
PLAN["p5_1"][0] = _m2(264.7, 267.9, "el grupo baja"); PLAN["p3_4"][1] = (HY, 142.5, 145.6, "las calles de Vista Eterna, montado")
PLAN["p3_1"][2] = (TA, 56.2, 59, "el barco llega a la costa de Tanaris")
# ---- 1-ene 13:30: un segundo menos de foto de Gadgetzan (tope 5 %, R92)
_cambia("p3_2", ("FOTO_gadget", 0), [_f("gadget", 0, 2.6, "Gadgetzan desde arriba"), ("V_vp_xNu2tI", 92.5, 93.9, "la costa de Tanaris, al llegar")])
ANCLAS["p3_2"] = {4: 'El otro es', 6: 'Sí, el primero'}

# ---- 1-ene 16:10 (Edson: «ese clip se repite un montón de veces»): pRgsxe7eRrg (Loch Modan) salía 26 planos / 61 s en 8 momentos → fuera;
# entran Mulgore (TB), el barco de Ventormenta (BV), y del banco: playa de la bolsa roja y el paladín humano. Cada tramo sale UNA vez (python _rep.py)
TB, BV, RQ, GQ = "7nVmZ7kHpvQ", "9DrcK9-4dTs", "RVakV_CVtGk", "uWDpryWfG_Y"
_V, _H = "L:wow_premios_viaje/scene-", "L:wow_hardcore_reglas/scene-"
PLAN["gancho_3"] = [(KH, 248, 251.9, "caminando por el sendero, de noche (el camino largo)"), (TB, 95, 98.9, "a lomos del lobo, por Mulgore (el camino largo)"), (TB, 110, 113.9, "sigue por el paso entre las montañas")]
PLAN["p11_4"] = [x for x in PLAN["p11_4"] if x[0] != "pRgsxe7eRrg"]
PLAN["p11_4"][1:1] = [(TB, 50, 53.9, "fondo neutro: los elevadores de Cima del Trueno"), (GQ, 211, 214.9, "fondo neutro: entre los cerros")]
PLAN["p9_0"] = [(KH, 252, 255.9, "fondo neutro: Costa Oscura de noche, tierra de la Alianza"), (BV, 18, 21.9, "el barco de la Alianza en el muelle"), (BV, 42, 45.9, "el barco de la Alianza, zarpando")]
PLAN["p8_4"] = [(KH, 54, 57.9, "fondo neutro: una zancadora rara, encontrada al pasar"), (KH, 98, 101.9, "fondo neutro: la zancadora con sus crías"), (RQ, 7, 10.9, "fondo neutro: vagando entre las rocas"), (RQ, 11.5, 15.4, "fondo neutro: el paso entre las paredes"), (GQ, 217, 220.9, "fondo neutro: otro rincón del bosque")]
PLAN["p6_4"] = [(_H + "081", 0, 3.9, "un paladín humano, en plena pelea"), (_H + "081", 4, 7.9, "el paladín humano sigue peleando"), (_H + "083", 4, 7.9, "el paladín humano contra tres")]
PLAN["p6_5"][2] = (_H + "001", 4, 7.5, "una pelea de mazmorra en Extremo")
PLAN["p3_5"] = [(_V + "075", .2, 4.1, "la playa del robot: ahí empieza la bolsa roja"), (_V + "082", 2, 5.9, "la plataforma goblin frente a Tanaris"), (_V + "075", 4.3, 5.9, "el robot en la arena")]
PLAN["p3_6"] = [(_V + "076", 4.2, 8.1, "Vista Eterna, donde se consigue"), (_V + "080", .2, 4.1, "el camino de la misión de la bolsa roja"), (_V + "074", .2, 4.1, "la pelea de la misión"), (_V + "074", 5, 8.9, "la pelea de la misión, de cerca")]
PLAN["cierre_2"] = [(TB, 152, 155.9, "el muelle de los barcos voladores, en Cima del Trueno"), (TB, 184, 187.9, "a bordo, con Cima del Trueno al fondo")]
PLAN["cierre_3"].insert(2, (GQ, 121, 124.9, "el barco hundido (de los premios ocultos)"))
# repeticiones chicas: frases que daban una segunda vuelta a su primer clip
PLAN["p4_0"] = [(x[0], x[1], 85.6, *x[3:]) if x[1] == 84.2 else x for x in PLAN["p4_0"]] + [_gn(31, 34, "dentro de Gnomeregan")]
PLAN["p4_1"] = [(x[0], 44.2, 48, *x[3:]) if x[1] == 45 else x for x in PLAN["p4_1"]]
PLAN["p4_3"] = [(x[0], 48.3, 52, *x[3:]) if x[1] == 48 else x for x in PLAN["p4_3"]]
PLAN["p4_5"] = [(x[0], 40.9, 44.1, *x[3:]) if x[1] == 42.1 else x for x in PLAN["p4_5"]] + [("4LlbemDSS7Y", 5, 7.9, "POR MIRAR")]
PLAN["p1_7"].insert(3, ("FN9hnVGRATs", 96, 99.9, "a bordo, en mitad del cielo"))
PLAN["p7_1"].append(_gn(121.2, 124.8, "sigue la pelea"))
PLAN["p2_1"][0] = ("t5ujsTeTkl8", 146, 149.9, "Cuna del Invierno, el camino nevado")
PLAN["gancho_1"] = [(x[0], 68.2, 72.1, *x[3:]) if x[0] == "T9yfN-4dIo8" and x[1] == 68.2 else x for x in PLAN["gancho_1"]]
PLAN["p4_5"] = [x for x in PLAN["p4_5"] if x[3] != "POR MIRAR"]; PLAN["p4_5"].insert(1, ("4LlbemDSS7Y", 59, 60.9, "la plataforma goblin, sigue"))
PLAN["p1_2"].insert(3, ("BDBN-lKdJFU", 87, 89.5, "el barco, en el muelle de Dalaran")); ANCLAS["p1_2"] = {3: "El del muelle este", 5: "oeste va a Mulgore"}
# 16:05, tras mirar la hoja: fuera un mapa, la bolsa abierta, el zoom al chat y la tarjeta perforada
PLAN["p9_0"][1] = (BV, 24, 27.9, "el barco de la Alianza en el muelle")
PLAN["p4_0"][-1] = _gn(32, 35.5, "los pasillos")
PLAN["p7_1"][-1] = _gn(124, 125.4, "sigue la pelea")
PLAN["p4_5"][-1] = (PLAN["p4_5"][-1][0], 41.6, 44.1, *PLAN["p4_5"][-1][3:])
PLAN["p1_7"][3] = ("FN9hnVGRATs", 97, 100.9, "a bordo, en mitad del cielo")
PLAN["p2_1"][0] = (L2, 9, 11.95, "Cuna del Invierno, el camino nevado a Vista Eterna"); PLAN["p2_1"][1] = (PLAN["p2_1"][1][0], 1, 4.5, *PLAN["p2_1"][1][3:])
PLAN["p4_0"][-1] = _gn(32.8, 35.8, "los pasillos")

ABRE = ("EYNfcDPzp44", 145.9, CAJA.get("EYNfcDPzp44"))      # primer segundo: el barco volador, no el relleno

# ---- 1-ene 17:30 · tras las orillas: KH 250-252 salía en la intro y otra vez en el 9; fotos a < 5 %
PLAN["gancho_3"][0] = (KH, 244, 247.9, "caminando por el sendero, de noche (el camino largo)")
PLAN["cierre_0"] = [((t[0], t[1], t[1] + .9, *t[3:]) if t[0] == "FOTO_piedra_b" else t) for t in PLAN["cierre_0"]]
ANCLAS["p4_1"] = {2: "tierra de enanos"}      # la foto entra al nombrar la tierra de enanos (fotos < 5 %)

# ---- 1-ene 17:45 · Edson: «el clip de atrás debería mostrar al enano fantasma para aquellos que no lo ubican»
LENTO = {(FA, 93.9)}
PLAN["p6_1"] = [(FA, 93.9, 97.9, "Franclorn Forjador, el fantasma, sobre su tumba (con su nombre en verde)", (.35, .02, .85, .52)), (FA, 40, 43.9, "el portón de la Montaña Roca Negra, de fantasma"), (FA, 63, 66.9, "la tumba de Forjador, de fantasma")]
ANCLAS["p6_1"] = {2: "Está dentro", 3: "Si llegas vivo"}
