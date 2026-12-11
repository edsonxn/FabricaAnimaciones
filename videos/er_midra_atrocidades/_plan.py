# -*- coding: utf-8 -*-
"""Plan de clips por frase de er_midra_atrocidades -> plan_frases.json (asignar_clips.py lo convierte en busquedas.json).

Uso (desde la carpeta del video):
    python _plan.py            escribe plan_frases.json y avisa de MISMO PLANO / YA USADO / PASA DEL FINAL / faltan-sobran
    python _plan.py --ver X    escribe la lista de comprobación (etiqueta id desde) para la hoja de 4 cuadros

MÉTODO (el de er_lugares_pisaste, no se negocia):
 1. Cada opción se eligió mirando sus cuadros (storyboards sb0 de YouTube y cuadros sueltos con ffmpeg) en
    hojas de 640x360; ningún clip se descargó.
 2. Hoja de comprobación final de TODAS las opciones: 4 cuadros por opción (+0,5 / +3 / +6 / +8 s), mirada
    entera; lo que salió con menú, negro, mapa, aviso («LOST GRACE DISCOVERED», nombre de zona), rótulo del
    autor, facecam, marca de agua o jugador desnudo/ridículo se cambió y se volvió a mirar.
 3. 2-3 opciones por frase (3 si dura > 9 s). Ningún momento (misma fuente ±9 s) en dos frases.
 4. Nada que ya usaron los demás videos/er_*/ (±3 s) en plan_frases.json o busquedas.json.
 5. Cada clip enseña la zona de su frase; todo es del DLC salvo lo que la frase lleva fuera (Capilla de la
    Espera, Rennala, Vyke). El Ensartado dorado de HomiesOGS es en Enir-Ilim (DLC).
 6. Fuentes sin comentarios o con el audio a sustituir; respetado SECUENCIA.yt.evitar_canales de guion.py.

LOS DOS «ESCÚCHALO» (opción 1 = misma fuente que el audio del diálogo, termina donde empieza el diálogo):
 - p1_1 (14,2 s): SS -7P1VNhon6E. «Leave now...» empieza en 70019,0 (subtítulo del juego ausente en 70018,5,
   presente en 70019,0); «Come no closer...» ~70024; «No closer I say—the madness wells!» ~70026-70032.
   desde = 70019,0 - 14,2 = 70004,8 -> 70004 (int). OJO: el diálogo dura ~13 s y el post de p1 es 7,5 s:
   se queda corto; para que se oiga entero, post ≈ 13,5.
 - p1b_4 (14,4 s): SS -7P1VNhon6E. Grito «The depths of your foolishness!» 71215; cinemática con Midra en
   el suelo desde ~71227; «Enough...» empieza en ~71238,7 (ausente en 71238, presente en 71239).
   desde = 71238,7 - 14,4 = 71224,3 -> 71224. El post de p1b (10,5 s) cubre «Enough. I have endured...».
 - Alma varada de bienvenida (p1b_1): SS 70046-70061 («I welcome you, O uninvited guest...»).

COMPROBACIONES DE RIGOR:
 A. Recuerdo del Señor de la Llama Frenética, interfaz en español: Bezker https://youtu.be/-nxlPhr7RfA s 1735
    (inventario). Se lee: «...Mientras las púas doradas se le clavaban, Midra recordaba la súplica de Nanaya:
    "Resiste".» y ahí acaba: NO aparece «La palabra era una maldición». Prueba en
    previews/comprobacion_A_recuerdo_es_BZ1735.jpg (y _hoja.jpg). LEYENDA ABATIDA en español en el s 1718.
 B. Ejecutados de la entrada de la Casa parroquial: Ape Knight Gaming https://youtu.be/h7ZzAk8YygY s 304,0:
    10 cuerpos de rodillas ensartados en púas doradas (6 a la izquierda del camino, 4 a la derecha).
    Coincide con la wiki (diez). Prueba en previews/comprobacion_B_diez_ejecutados_AK304.jpg (y _hoja.jpg).

NO ENCONTRADO EN VÍDEO (va el plano más cercano):
 - La pantalla de carga con Midra y Nanaya -> el cuadro de la casa con el mismo retrato (BV 150-163).
 - Enia cambiando el Recuerdo por el espadón (sin rótulos) -> Ensartado dorado en uso (SO, HO).
 - Fabricar la Llama frenética emergente / la receta en el menú -> intocables y su uva (OG), pasto del bosque.
 - El talismán Exaltación del anciano soltado por el intocable de la Iglesia en ruinas -> menú del talismán (EV 3).
 - Los Arcos dorados lanzados (Axiom no da cuadros; las demás guías con rótulos) -> inquisidoras y el
   destello dorado de la casa (SS 70112, SG 1462).
 - El texto inglés/japonés del Recuerdo con «The word was a curse» -> Midra y su cinemática.
 - Crafteo con los manuales -> recogida de cada manual (N1/N2/N3).

DESCARTADAS: Iras y CyberPirate (facecam), Wanni y LaserBolt (marca de agua), EmptyBoiz (desnudo),
FastDamoo (casco de farol), DadBod, Pain Phantom, Garden of Eyes, OnGame Tips, edepot, Only Guides (rótulos o
paneles), Gamer Guru (logo), Gameskeys 9-29 y 214-222 (rótulos), MercurialPhoenix 43-45 (aviso de suscribirse),
Original Gamer TZIViLgbFUU 138-178 (menús), TV FFM 0 (negro), Ape Knight Nanaya nvoNVzsdFLg (jugador con pelo
rosa enorme), Shirrako (evitar_canales), rVDBw3Hh0qE (restricción de edad), BonfireVN en visor de modelos
(29-39, 176-216, 244-290; 27-29 y 62-144 del intocable; p5_0 usa BU 21 porque la frase dura 4,1 s y el
visor empieza en 29), Captain Bus Yi_5FYh66jY (imagen lavada y cámara cenital rara), Project Git Gud clW2LeetbMM y
Axiom CUw9MZM0CZ4 (ffmpeg no saca cuadros), Original Gamer TZIViLgbFUU 17-25 (meme superpuesto en 23),
SS 62200-62260 / 66600 / 66640 / 67950 / 69708 / 71193 (menús), 68008 / 68300 / 68790 / 68960 / 69026 / 62150 (mapa),
66578 / 69238 / 71466 / SG 1348 / 1984 / 2188 (LOST GRACE), BV 64 / SS 68036 / 70025 / HO 0 (nombre de zona),
FG 22-24 y 74-82, RG 86-97 (negro). Los menús/carteles que SÍ quedan son lo que nombra la voz (talismán, Página
de diario, manuales, antorcha, Recuerdo en español, LEGEND FELLED/LEYENDA ABATIDA con runas y recuerdo).
"""
import json
import os

F = {  # alias: (id, nota)
    "SS": ("-7P1VNhon6E", "SourceSpy91, longplay del DLC sin comentarios"),
    "SG": ("IoGzrNv5NB0", "SBG sin comentarios: Bosque del abismo y Casa parroquial 100 %"),
    "SB": ("HJ6EIysyst8", "SourceSpy91, longplay del juego base sin comentarios"),
    "AK": ("h7ZzAk8YygY", "Ape Knight Gaming: camino a la Casa parroquial (fila de ejecutados)"),
    "BV": ("ThyvVGUj8v4", "BonfireVN: Exploring Midra's Manse (sin HUD)"),
    "BU": ("WESbywfh9kg", "BonfireVN: el anciano intocable (sin HUD)"),
    "CC": ("9CVaLL-qA6U", "Coffee Conductor: parar y matar a un intocable"),
    "EV": ("7t0Go_Hlcx0", "Ervine Online: Exaltación del anciano"),
    "OG": ("TZIViLgbFUU", "Original Gamer: matar a un intocable"),
    "RD": ("RD6387W5yxA", "Ape Knight Gaming: agachado entre la hierba y un intocable"),
    "N1": ("jT-Y-Bj43rw", "NoSkill: Manual de artesano lunático 1"),
    "N2": ("-9Xep6MI4HM", "NoSkill: Manual de artesano lunático 2"),
    "N3": ("udciUJYchXM", "NoSkill: Manual de artesano lunático 3 (cuarto oscuro)"),
    "FQ": ("kItLeAPdA6w", "Farfetched Quest: Página de diario arrancada"),
    "GG": ("fq3ItjEnDuE", "Game Guides Channel: Casa parroquial 100 %"),
    "MP": ("75x7dbd-b84", "MercurialPhoenix: Antorcha de Nanaya"),
    "GK": ("PlXPh4MvpC0", "Gameskeys: Antorcha de Nanaya (balcón)"),
    "HO": ("_8I7rNO3O0E", "HomiesOGS: Ensartado dorado"),
    "SO": ("UBhuXdTMnpQ", "Solaire: Ensartado dorado"),
    "JM": ("N0BFM9dYAhI", "Jason's Video Games Source: invasor de la Mano enloquecida"),
    "FG": ("P8TcZgwRjmk", "Fog Gate Academy: Midra sin HUD"),
    "RG": ("EniqpfROl6w", "Ragny: Midra sin HUD"),
    "VL": ("jTMOQgJiwuc", "Veloketh: Midra (sin HUD)"),
    "MD": ("Cixb2nKmtHI", "The Mid Poser: Midra sin HUD"),
    "BZ": ("-nxlPhr7RfA", "Bezker: Midra con el juego en español"),
    "GT": ("ZiR0LH1T3dY", "Gigasthiccas: la Antorcha de Nanaya"),
    "TV": ("TRtiL1iNSX8", "FFM TV: Vyke"),
    "CV": ("x0huEeaAneo", "GamingVibesBD sin comentarios: Capilla de la Espera"),
    "CN": ("LMPxbx6kyqk", "GamerNitesh sin comentarios: Capilla de la Espera"),
}

P = {
    "intro_0": "SS 69962, AK 284, GG 19",
    "intro_1": "SS 70240, GG 123, SG 1365",
    "intro_2": "FG 110, MD 100, SS 71320",
    "introb_0": "FG 130, SG 2095, MD 60",
    "introb_1": "SS 70145, SG 1760, FG 140",
    "introb_2": "SS 68800, SG 1189, SS 69400",
    "introc_0": "SB 338, CV 395, CN 450",
    "introc_1": "SS 70500, SG 1590, GG 200",
    "introc_2": "SS 68014, SG 522",
    "p5_0": "SG 436, BU 21",
    "p5_1": "SG 425, SS 68045, OG 0",
    "p5_2": "RD 0, SG 913, SS 68312",
    "p5_3": "EV 3, SG 925, SG 900",
    "p5_4": "EV 79, SG 712",
    "p5b_0": "SG 937, OG 118, RD 28",
    "p5b_1": "SG 949, EV 56, RD 19",
    "p5b_2": "FQ 0, SG 1475, SG 1450",
    "p5b_3": "GG 106, FQ 38, FQ 52",
    "p5b_4": "CC 0, SG 446, EV 35",
    "p5b_5": "SG 961, OG 98, RD 10",
    "p5b_6": "SS 68820, SG 1110, SS 69500",
    "p5b_7": "N1 38, N2 78",
    "p4_0": "BV 117, SS 70160",
    "p4_1": "GG 78, SG 1400, SS 70330",
    "p4_2": "N3 62, N2 69, N1 20",
    "p4_3": "N2 55, N1 9, N3 45",
    "p4_4": "GK 226, SS 70275, SG 1710",
    "p4b_0": "SS 68640, SG 1730, SS 70220",
    "p4b_1": "SS 70130, BV 188, SG 1600",
    "p4b_2": "OG 197, SS 69040, SG 1440",
    "p4b_3": "SG 973, OG 217, SS 68860",
    "p4b_4": "SS 62009, SS 62040, SG 1268",
    "p4b_5": "SS 66545, SS 66610, SS 67800",
    "p3_0": "SS 67828, SS 67864",
    "p3_1": "SS 66650, SS 67815, SS 66620",
    "p3_2": "SS 67846, SS 66660, SS 66680",
    "p3_3": "SS 67837, SS 67855, SS 67873",
    "p3_4": "AK 298, SS 69983, SG 1320",
    "p3_5": "SG 1462, SS 70112, SS 70121",
    "p3b_0": "RG 48, FG 29",
    "p3b_1": "HO 5, SO 8, VL 165",
    "p3b_2": "RG 57, FG 47, VL 59",
    "p3b_3": "SS 71105, SS 71130, SG 1960",
    "p3c_0": "BV 70, SS 70888",
    "p3c_1": "BV 79, SS 70600, GG 220",
    "p3c_2": "SS 70700, GG 250, SG 1620",
    "p3c_3": "JM 160, JM 200, JM 230",
    "p3c_4": "JM 262, JM 248, SG 110",
    "p3c_5": "SO 20, HO 16, HO 30",
    "p3c_6": "HO 40, SO 29, HO 52",
    "p2_0": "SS 69600, SS 69220, SG 1290",
    "p2_1": "BV 160, RG 102",
    "p2_2": "BV 232, SG 1640, MP 15",
    "p2_3": "BV 150, BV 88, GG 140",
    "p2_4": "MP 33, GT 0, GT 98",
    "p2_5": "GT 27, GT 49, GT 147",
    "p2_6": "MP 24, SG 1652, GK 236",
    "p2b_0": "FG 266, SG 2140, BZ 1690",
    "p2b_1": "BZ 1731, RG 39",
    "p2b_2": "SG 2045, RG 150, BZ 1650",
    "p2b_3": "RG 75, MD 70, BZ 1660",
    "p2b_4": "SG 2110, RG 200, VL 250",
    "p2b_5": "GT 172, GT 196, GT 221",
    "p2c_0": "SS 68400, SG 594, SS 68340",
    "p2c_1": "SS 69690, BV 9, SG 1227",
    "p2c_2": "AK 312, GG 30",
    "p1_0": "FG 101, VL 132",
    "p1_1": "SS 70004.6, GG 150, SG 1380",
    "p1b_0": "SS 70027, GG 180",
    "p1b_1": "SS 70040, SG 1355, GG 165",
    "p1b_2": "SS 70905, SS 71088",
    "p1b_3": "SS 71209, MD 0",
    "p1b_4": "SS 71224.1, RG 19, FG 3",
    "p1c_0": "SS 71238, VL 29",
    "p1c_1": "FG 38, MD 9, VL 38",
    "p1c_2": "SS 71252, FG 57",
    "p1c_3": "SS 71305, FG 160, MD 40",
    "p1c_4": "RG 120, SS 71290",
    "p1d_0": "RG 66, VL 88",
    "p1d_1": "FG 85, VL 100, MD 110",
    "p1d_2": "SS 71440, MD 130, BZ 1716",
    "p1d_3": "BV 100, AK 270, GG 613",
    "cierre_0": "SS 71350, FG 230, SG 1680",
    "cierre_1": "SG 2160, RG 262, GG 290",
    "cierre_2": "SS 69520, SS 68900, SG 1250",
    "cierreb_0": "SS 61920, FG 200, VL 180",
    "cierreb_1": "SB 77070, SB 77108, SB 77135",
    "cierreb_2": "TV 23, TV 82",
    "cierreb_3": "SS 71400, SG 2125, FG 250",
    "cierreb_4": "SS 68990, SG 1150, SS 69800",
    "cierreb_5": "SS 69945, GG 40",
}
NOTAS = {k: v.split(" | ") for k, v in {  # qué se ve en cada opción, en orden
    "intro_0": "bosque oscuro del abismo camino de la casa | bosque oscuro con hierba dorada | bosque, jugador con antorcha",
    "intro_1": "interior de la casa: libros y escombros | pasillos de la casa | pelea dentro de la casa",
    "intro_2": "Midra transformado en el Señor de la Llama Frenética | Midra en llamas | la llama se desata (sin el 1.er cuadro de fuego)",
    "introb_0": "pelea con Midra, Señor de la Llama Frenética | pelea con Midra | pelea con Midra",
    "introb_1": "inquisidora cornamentada con candelabro | inquisidoras en la casa | Midra lanza llama",
    "introb_2": "pasto naranja del bosque | bosque del abismo | pasto naranja",
    "introc_0": "Capilla de la Espera (inicio del juego) | Capilla de la Espera, Injertado | Capilla de la Espera por fuera",
    "introc_1": "fantasmas de la casa | casa por dentro | escalera de la casa",
    "introc_2": "bosque del abismo con niebla | bosque, jugador agachado",
    "p5_0": "anciano intocable | anciano intocable de cerca (solo 4 s: luego visor)",
    "p5_1": "intocable en el bosque | bosque del abismo | intocable con su báculo",
    "p5_2": "jugador agachado entre la hierba | intocable cerca | bosque en penumbra",
    "p5_3": "menú del talismán Exaltación del anciano (lo que cita la voz) | intocable rondando | intocable entre la hierba",
    "p5_4": "intocable de cerca | intocable atacando",
    "p5b_0": "intocable y su uva | intocable cayendo | parada a un intocable",
    "p5b_1": "intocable rondando | intocable en el pasto | intocable entre la hierba",
    "p5b_2": "golpe al cuadro que esconde el cadáver | casa por dentro | casa por dentro",
    "p5b_3": "Página de diario arrancada en el menú (en inglés) | recogida de la página | detrás del cuadro",
    "p5b_4": "parada y muerte de un intocable | parada a un intocable | intocable",
    "p5b_5": "muerte de intocable | parada al intocable | agachado entre la hierba",
    "p5b_6": "pasto naranja | bosque del abismo | pasto alto",
    "p5b_7": "cadáver con el Manual 1 en el bosque | cadáver con el Manual 2 en el bosque",
    "p4_0": "cuarto oscuro con cadáver | casa por dentro",
    "p4_1": "escalera hacia la casa | pasillos de la casa | casa por dentro",
    "p4_2": "Manual 3 en el cuarto oscuro | Manual 2 en el bosque | camino del Manual 1",
    "p4_3": "cadáver del Manual 2 en el bosque | camino del Manual 1 en el bosque | cuarto oscuro del Manual 3",
    "p4_4": "no-muerto lanzando llama frenética | casa por dentro | casa por dentro",
    "p4b_0": "pasto naranja | casa por dentro | casa por dentro",
    "p4b_1": "inquisidora cornamentada | figura con vela | escalera de la casa",
    "p4b_2": "intocable | pasto del bosque | casa por dentro",
    "p4b_3": "intocable en el pasto | intocable | pasto naranja",
    "p4b_4": "Bayle el Temible | Bayle el Temible | bosque",
    "p4b_5": "Catacumbas de Luz Oscura | Catacumbas de Luz Oscura | catacumbas",
    "p3_0": "Jori, inquisidor anciano | Jori",
    "p3_1": "catacumbas | entrada a Jori | catacumbas",
    "p3_2": "Jori | catacumbas | catacumbas",
    "p3_3": "Jori y su lanza | Jori | Jori",
    "p3_4": "fila de ejecutados en la entrada | fila de ejecutados | puerta de la casa",
    "p3_5": "destello dorado en la casa | inquisidora | inquisidora",
    "p3b_0": "Midra tendido con la estaca | Midra tendido con la estaca",
    "p3b_1": "Ensartado dorado | Ensartado dorado | Midra",
    "p3b_2": "estaca en el ojo de Midra | púas del pecho | estaca y púas",
    "p3b_3": "biblioteca: inquisidora | biblioteca | inquisidora con candelabro",
    "p3c_0": "alma varada | casa con fantasmas",
    "p3c_1": "alma varada con candelabro | casa por dentro | casa por dentro",
    "p3c_2": "casa por dentro | escalera | casa por dentro",
    "p3c_3": "invasor de la Mano enloquecida | invasor | invasor lanzando fuego",
    "p3c_4": "recogida de la Mano enloquecida | invasor | invasor en llamas",
    "p3c_5": "Ensartado dorado (arena del DLC) | Ensartado dorado (Enir-Ilim) | Ensartado dorado (Enir-Ilim)",
    "p3c_6": "Ensartado dorado | Ensartado dorado con púas | Ensartado dorado",
    "p2_0": "pasto naranja | bosque | bosque",
    "p2_1": "retrato de Nanaya en la casa | Midra",
    "p2_2": "Nanaya muerta en su silla | casa con Nanaya | balcón de la casa",
    "p2_3": "retrato de Midra (cuadro de la casa; no hay pantalla de carga en vídeo) | cuadro de la casa | casa por dentro",
    "p2_4": "menú de la Antorcha de Nanaya | la antorcha | la antorcha",
    "p2_5": "la antorcha | la antorcha | la antorcha",
    "p2_6": "recogida de la antorcha | recogida de la antorcha | no-muerto con llama frenética",
    "p2b_0": "LEGEND FELLED y el recuerdo | pelea con Midra | pelea con Midra (en español)",
    "p2b_1": "descripción del Recuerdo EN ESPAÑOL (acaba en «Resiste») | Midra tendido",
    "p2b_2": "pelea con Midra | pelea con Midra | pelea con Midra (en español)",
    "p2b_3": "estaca de Midra | pelea con Midra | pelea con Midra",
    "p2b_4": "pelea con Midra | pelea con Midra | pelea con Midra",
    "p2b_5": "la antorcha en uso | la antorcha en uso | la antorcha en uso",
    "p2c_0": "bosque | bosque con niebla | bosque",
    "p2c_1": "pasto | bosque | bosque",
    "p2c_2": "puerta de la casa | bosque",
    "p1_0": "Midra transformado | Midra en llamas",
    "p1_1": "puerta de la casa; acaba donde empieza «Leave now» | casa por dentro | casa por dentro",
    "p1b_0": "dentro de la casa tras la puerta (aviso de zona antes de 70027) | casa por dentro",
    "p1b_1": "alma varada de bienvenida | casa por dentro | casa por dentro",
    "p1b_2": "casa por dentro | escalera",
    "p1b_3": "Cámara de debate: Midra débil | entrada a la Cámara de debate",
    "p1b_4": "pelea débil; acaba donde empieza «Enough» | pelea débil | pelea débil",
    "p1c_0": "Midra tendido | Midra tendido",
    "p1c_1": "Midra tendido | pelea débil | Midra tendido",
    "p1c_2": "se arranca la estaca | se arranca la estaca",
    "p1c_3": "transformación | Midra en llamas | Midra en llamas",
    "p1c_4": "transformación | transformación",
    "p1d_0": "estaca | transformación",
    "p1d_1": "Midra se levanta | transformación | Midra en llamas",
    "p1d_2": "LEGEND FELLED, runas y recuerdo | pelea final | LEYENDA ABATIDA en español",
    "p1d_3": "cuadro de la casa | bosque | pelea con Midra",
    "cierre_0": "pelea con Midra | pelea con Midra | casa por dentro",
    "cierre_1": "pelea con Midra | pelea con Midra | casa por dentro",
    "cierre_2": "pasto naranja | pasto | bosque",
    "cierreb_0": "Bayle el Temible | Midra | Midra",
    "cierreb_1": "Rennala (cinemática) | Rennala y el huevo de ámbar | pelea con Rennala",
    "cierreb_2": "Vyke | Vyke",
    "cierreb_3": "pelea con Midra | pelea con Midra | pelea con Midra",
    "cierreb_4": "pasto alto | bosque | bosque",
    "cierreb_5": "bosque | bosque",
}.items()}
DIALOGO = {"p1_1": "SS", "p1b_4": "SS"}

MIN_SEP = 9
DUR = {"SS": 84896, "SB": 292441, "SG": 2190, "AK": 332, "BV": 329, "BU": 172, "CC": 16, "EV": 158, "OG": 287, "RD": 42,
       "N1": 48, "N2": 87, "N3": 72, "FQ": 63, "GG": 713, "MP": 50, "GK": 245, "AN": 180, "HO": 73, "SO": 38, "JM": 346,
       "CB": 180, "FG": 290, "RG": 290, "VL": 394, "MD": 267, "BZ": 1765, "PG": 184, "GT": 389, "TV": 181, "CV": 422, "CN": 1036}


def lista():
    """[(alias, segundo, clave)] de todo el plan."""
    return [(a, float(s), k) for k, v in P.items() for a, s in (t.split() for t in v.split(","))]


def opciones():
    out = {}
    for k, v in P.items():
        ops = []
        for i, t in enumerate(v.split(",")):
            a, s = t.split()
            vid, nota = F[a]
            n = nota + (" · " + NOTAS[k][i] if k in NOTAS and i < len(NOTAS[k]) and NOTAS[k][i] else "")
            if i == 0 and DIALOGO.get(k) == a:
                n = "DIÁLOGO: " + n
            ops.append({"url": f"https://youtu.be/{vid}", "desde": int(float(s)), "nota": n})
        out[k] = ops
    return out


def usados_antes():
    """url+segundo que ya usaron los demás videos del canal (videos/er_*/plan_frases.json y busquedas.json)."""
    import glob
    u = []
    for f in sorted(glob.glob("../er_*/plan_frases.json") + glob.glob("../er_*/busquedas.json")):
        if "er_midra" in f:
            continue
        try:
            d = json.load(open(f, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        pila = [d]
        while pila:
            x = pila.pop()
            if isinstance(x, dict):
                if x.get("url") and x.get("desde") is not None:
                    u.append((x["url"][-11:], float(x["desde"]), os.path.basename(os.path.dirname(f))))
                pila.extend(x.values())
            elif isinstance(x, list):
                pila.extend(x)
    return u


def verificacion(ruta):
    """Filas [etiqueta, id, desde] para la hoja de comprobación (4 cuadros por clip a +0,5/+3/+6/+8 s)."""
    filas = [[f"{k}#{i + 1} {a} {s}", F[a][0], s] for k, v in P.items()
             for i, (a, s) in enumerate((t.split()[0], int(float(t.split()[1]))) for t in v.split(","))]
    json.dump(filas, open(ruta, "w", encoding="utf-8"), ensure_ascii=False)
    return len(filas)


if __name__ == "__main__":
    import sys
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    if len(sys.argv) > 2 and sys.argv[1] == "--ver":
        print(verificacion(sys.argv[2]), "filas")
        sys.exit()
    out = opciones()
    json.dump(out, open("plan_frases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    usos = lista()
    for i, a in enumerate(usos):
        for b in usos[i + 1:]:
            if F[a[0]][0] == F[b[0]][0] and a[2] != b[2] and abs(a[1] - b[1]) < MIN_SEP:
                print("  MISMO PLANO:", a, b)
    antes = usados_antes()
    for a, s, k in usos:
        for vid2, s2, f in antes:
            if F[a][0] == vid2 and abs(s - s2) <= 3:
                print("  YA USADO EN", f, ":", k, a, s, "~", s2)
    for a, s, k in usos:
        d = DUR.get(a)
        if d and s + 9 > d:
            print("  PASA DEL FINAL:", k, a, s, "dur", d)
    tl = json.load(open("timeline.json", encoding="utf-8"))
    dur = {f["key"]: f["t1"] - f["t0"] for e in tl["escenas"] for f in e["frases"]}
    for k, v in out.items():
        if dur.get(k, 0) > 9 and len(v) < 3:
            print("  FRASE LARGA CON < 3 OPCIONES:", k, round(dur[k], 1))
        if len(v) < 2:
            print("  < 2 OPCIONES:", k)
    import guion
    claves = [f"{e['id']}_{i}" for e in guion.ESCENAS for i in range(len(e["frases"]))]
    print(sum(len(v) for v in out.values()), "opciones;", len({F[a][0] for a, _, _ in usos}), "fuentes")
    print(len(out), "frases con plan; faltan:", [c for c in claves if c not in out], "sobran:", [c for c in out if c not in claves])
