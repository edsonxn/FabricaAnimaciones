# -*- coding: utf-8 -*-
"""Fuentes de clips REALES por escena para fo_mojave_despues (3-dic-2026).
Todo sale de `_banco.md` (tramos revisados a ojo); al cruzarlos con la voz se estrecharon mirando cuadros sueltos de `_ref/<id>.mp4`.
Estrechados al mirar (lo que el banco daba de más): Pip-Boy en Yysk_GSSfQM 361-364 y 629, AsszpwZXnaQ 159-162 y wsPFpL7s0S4 521-523; rótulos azules de Prime
(«Season Two, Episode N») en 40TAlRfMAQ8 2-4, VuYKsom2og8 2-4, KonFSx9KD3A 2-4 y FVn1ZWOPcio 2-4; título «AIN'T OVER YET»
en 6H4oq9NJDz8 119-120; logo «prime» en FVn1ZWOPcio 172-173; entrevistas en 0hKMusMQ7AE 132-133/137 y 155-156;
negros en uuiqt3U3i8E 80-82, BxOiVxTB0KY 192-193 y 6H4oq9NJDz8 59.
Notas: en los diálogos sale el subtítulo/las opciones del propio juego (inglés) — es del juego, no texto de youtuber.
El letrero vertical de 40TAlRfMAQ8 78-82 dice «WRANGLER» (Atomic Wrangler), no Silver Rush. El securitrón con cara dibujada
de la serie (etxxsCftJ1A 39-43 / V2desorHsY8 96-98) NO se puede asegurar que sea Víctor: no se usa como Víctor.
Los tráileres oficiales cortan cada 1-2 s: en un tramo de 6 s hay 3-4 planos (los MOMENTOS marcan el plano exacto).
MOMENTOS = (id, segundo, qué se ve, fragmento LITERAL de la voz de esa escena en guion.py) para clavar el clip en el beat.
`# SIN CLIP:` al final de cada escena = lo nombrado sin clip en el banco (va con mapa/pegatina).
`python _fuentes.py` comprueba que cada `hasta` ≤ duración − 10 s (los videos de > 45 min se bajaron solo hasta 2400 s)
y que cada escena suma ≥ 60 s.
"""

FUENTES = {   # escena: [(id, desde_s, hasta_s)]
    "intro": [
        ("mKCo33w_BVs", 530, 550),     # amanecer de cielo morado: el Mensajero (mono del 21, gorra roja) por las vías (sin HUD)
        ("mKCo33w_BVs", 650, 670),     # las vías entre paredes de roca, de día (sin HUD)
        ("BxOiVxTB0KY", 3, 11),        # cinemática: la luna, la aguja del Lucky 38 y su casino
        ("BxOiVxTB0KY", 32, 40),       # cinemática: el Strip de noche con el letrero del 38
        ("6H4oq9NJDz8", 42, 48),       # serie T2: el skyline de New Vegas a lo lejos (42-45) y el Lucky 38 de noche (46-48)
        ("BxOiVxTB0KY", 119, 127),     # cinemática: la bandera de la RNC y un soldado de la RNC junto a la valla
        ("BxOiVxTB0KY", 163, 171),     # cinemática: el estandarte del toro de la Legión
        ("BxOiVxTB0KY", 177, 183),     # cinemática: soldado disparando y legionarios en la escalinata
        ("JpZmnRa-9J8", 30, 51),       # la cara del señor House en su pantalla
        ("0hKMusMQ7AE", 20, 23),       # serie: Dinky (20) y el logo «Fallout New Vegas» de la serie (21-23)
        ("6H4oq9NJDz8", 25, 31),       # serie T2: rocas, el cartel «Las Vegas 23 miles» (27-29) y el Necrófago (30-31)
        ("6H4oq9NJDz8", 60, 64),       # serie T2: el Strip desde el ático del Lucky 38
        ("KonFSx9KD3A", 117, 123),     # serie T1: Lucy y Maximus ante el skyline en ruinas de Shady Sands
        ("zb6sW63F7JA", 251, 257),     # Víctor, el securitrón vaquero, en la puerta del Lucky 38 (480p)
        ("FVn1ZWOPcio", 102, 118),     # serie T2: el campamento de la Legión; el Legado (Macaulay Culkin, 112-114)
        # SIN CLIP: «o nadie» (final independiente) va con la tragaperras/mapa
    ],
    "linea": [
        ("BxOiVxTB0KY", 236, 268),     # cinemática: Benny y dos Khans en el cementerio de Goodsprings; saca la pistola (261)
        ("bRKGXqiYf7k", 1167, 1173),   # las colinas de Goodsprings de día (sin HUD; la colina del cementerio de noche sale casi negra)
        ("O3v8XRkz5Nc", 1857, 1869),   # las colinas de Goodsprings de día (1873+ diálogo y 1889 menú: FUERA)
        ("-PPN1acZ8k8", 64, 70),       # explosión en la presa Hoover, con legionarios
        ("mpaNGzC0wqY", 117, 150),     # combate en la presa Hoover
        ("6H4oq9NJDz8", 2, 6),         # serie T2: dos figuras cruzando el desierto
        ("V2desorHsY8", 17, 23),       # serie T2: hoguera de noche y Lucy entre rocas (21)
        ("VuYKsom2og8", 5, 27),        # serie T2: Maximus en servoarmadura y el Necrófago en New Vegas
        # SIN CLIP: Fallout 4 y Fallout 76 (logos); el anuncio de Bethesda del remake de New Vegas (julio)
    ],
    "c1": [
        ("KonFSx9KD3A", 13, 19),       # serie T1: el cartel «SHADY SANDS» con Lucy y Maximus
        ("KonFSx9KD3A", 5, 8),         # serie T1: las ruinas de Shady Sands desde lo alto
        ("BxOiVxTB0KY", 105, 113),     # cinemática: un pueblo de la RNC con su emblema (sepia)
        ("iiDDH2CFGAg", 40, 46),       # el vertibird del presidente Kimball llega sobre la presa (480p, HUD)
        ("iiDDH2CFGAg", 72, 82),       # la plataforma de la presa con tropas de la RNC (83 trae un negro con texto: FUERA)
        ("c3iZ0w5YdhU", 264, 267),     # serie T1: la sede «New California Republic» con Moldaver (265-266); humo sobre un pueblo (267)
        ("uuiqt3U3i8E", 40, 43),       # serie T2: el laboratorio (40), Hank MacLean (41), Lucy (42-43)
        ("KonFSx9KD3A", 23, 81),       # serie T1: Lucy y Maximus por las calles en ruinas de Shady Sands
        ("KonFSx9KD3A", 128, 134),     # serie T1: la ladera del cráter y el letrero de la biblioteca
        ("KonFSx9KD3A", 138, 175),     # serie T1: Lucy y Maximus al borde del cráter
        ("KonFSx9KD3A", 180, 196),     # serie T1: recuerdo, Maximus niño junto al refrigerador (180-182) y entre escombros
        ("V2desorHsY8", 50, 58),       # serie T2: el Necrófago con sombrero (52, 58)
        ("bphNgY5kFvs", 1375, 1385),   # el Campamento McCarran por fuera (HUD)
        ("bphNgY5kFvs", 1500, 1530),   # McCarran: francotirador de la 1.ª de Reconocimiento en el barracón
        # SIN CLIP: el caravanero con la mente controlada y la bomba; la pizarra del Refugio 4; Todd Howard; la web oficial
        #           de la T2; la Guía de supervivencia del Yermo (Orion); el jefe de científicos de McCarran y su cálculo del hambre
    ],
    "c2": [
        ("jEX-d0yuxGk", 38, 44),       # final de la RNC: la RNC honra al Mensajero (diapositiva)
        ("-IF_eH-_k-s", 15, 51),       # el general Lee Oliver en la presa al atardecer
        ("GtGriHCFsGQ", 429, 435),     # diapositiva: «Chief Hanlon personally directed the evacuation of the rangers…» (480p)
        ("gSeOAcrmYBM", 10, 55),       # el jefe Hanlon en el Campamento Golf
        ("Yysk_GSSfQM", 206, 212),     # el campamento de la RNC frente a Primm (sargento de la RNC, 210)
        ("Yysk_GSSfQM", 130, 136),     # soldado de la RNC camino de Primm
        ("c3iZ0w5YdhU", 317, 319),     # serie T1: Lucy y el Necrófago al atardecer
        ("FVn1ZWOPcio", 22, 40),       # serie T2: Lucy rodeada de legionarios en una tienda
        ("BxOiVxTB0KY", 47, 55),       # cinemática de New Vegas: el ranger apunta (47-48), explosión y el cartel de New Vegas
        ("40TAlRfMAQ8", 106, 112),     # serie T2: ranger de la RNC con casco de ojos rojos, dispara (111-112)
        ("5WXId8R-cMo", 56, 90),       # serie T2: ranger (56), Freeside desde arriba (61) y la RNC marchando por Freeside
        ("40TAlRfMAQ8", 154, 170),     # serie T2: tropas de la RNC con un ranger; una oficial al frente (168)
        # SIN CLIP: la capitana Rodríguez, el ranger y Biff en el puesto de Primm (serie); en los créditos: la oficina de
        #           reclutamiento, el ayuntamiento nuevo y el cartel de viales para necrófagos
    ],
    "c3": [
        ("Sy58YlIngAI", 27, 63),       # el securitrón de la puerta del Strip, de noche (480p, HUD)
        ("E67xVGE-W10", 92, 98),       # el Strip de día con la torre del Lucky 38 y securitrones
        ("Sy58YlIngAI", 115, 139),     # los letreros de los casinos del Strip, de noche
        ("V2desorHsY8", 129, 131),     # serie T2: calle de New Vegas con un securitrón parado
        ("uuiqt3U3i8E", 76, 79),       # serie T2: el Strip de noche desde el ático del Lucky 38
        ("fXObqeo8ZxY", 13, 20),       # la fachada de Gomorra de noche, con las siluetas de neón
        ("40TAlRfMAQ8", 78, 82),       # serie T2: hombre con rifle sobre el letrero vertical del Atomic Wrangler («WRANGLER… CASINO»)
        ("QgdvUs_OWFE", 185, 221),     # Quarry Junction: la cantera con la dragalina
        ("QgdvUs_OWFE", 140, 146),     # Quarry Junction: garra mortal acercándose
        ("-PPN1acZ8k8", 831, 840),     # oficial de la RNC al atardecer
        ("rpEY_kz-z30", 611, 617),     # centurión de la Legión con penacho rojo
        ("JpZmnRa-9J8", 91, 130),      # el ejército de securitrones en el búnker del Fuerte
        ("VuYKsom2og8", 98, 113),      # serie T2: garras mortales en la plaza de New Vegas (104, 113)
        ("QgdvUs_OWFE", 275, 281),     # garra mortal de cerca
        ("VuYKsom2og8", 42, 46),       # serie T2: garra mortal de cerca
        # SIN CLIP: los securitrones hechos pedazos y los Reyes de Freeside convertidos en necrófagos salvajes (serie);
        #           el cantinero Shotgun Jeff
    ],
    "c4": [
        ("UbSLOQ54f5g", 4, 50),        # Papa Khan en su cabaña de Red Rock cuenta la historia de los Khans (subtítulos del juego)
        ("AsszpwZXnaQ", 135, 156),     # Red Rock Canyon de día (HUD; 159-162 Pip-Boy: FUERA)
        ("aYi5-KD1OW0", 694, 700),     # diapositiva: el estandarte de los Khans («…into the plains of Wyoming»)
        ("uPfofjGQh4A", 790, 815),     # Papa Khan anuncia que los Khans se van del Mojave
        ("V2desorHsY8", 99, 101),      # serie T2: Lucy dispara (99) y Lucy junto al letrero de Novac (100)
        ("KC1mFKPj4mM", 533, 539),     # Novac: junto a Dinky
        ("6H4oq9NJDz8", 115, 118),     # serie T2: desde la boca de Dinky sobre Novac (115), Dinky entre escombros (116), el Necrófago (117)
        ("pB9q7KC0d7Q", 2, 8),         # Dinky el T-Rex de día, visto desde abajo
        ("pB9q7KC0d7Q", 13, 19),       # dentro de la boca de Dinky
        ("pB9q7KC0d7Q", 155, 172),     # desde lo alto de Dinky: sus dientes y el Yermo
        ("KC1mFKPj4mM", 843, 870),     # Boone (boina roja y gafas)
        ("GtGriHCFsGQ", 355, 361),     # diapositiva: un tirador en lo alto (Boone)
        ("zXOdMbH58Do", 1137, 1143),   # Khans sentados a una mesa
        ("AsszpwZXnaQ", 782, 788),     # el laboratorio de drogas de Red Rock con Khans
        # SIN CLIP: los otros finales de los Khan (Idaho, reserva de la RNC, bajo la Legión); el Necrófago colgado en la
        #           alberca del motel de Novac; su territorio hasta Los Ángeles en guerra con la Legión
    ],
    "c5": [
        ("E67xVGE-W10", 159, 205),     # Víctor, el securitrón vaquero (de 209 en adelante, otra escena)
        ("O3v8XRkz5Nc", 1137, 1143),   # Goodsprings de día (la calle)
        ("mpaNGzC0wqY", 36, 42),       # final de House: su cara en la pantalla verde
        ("uuiqt3U3i8E", 62, 66),       # serie T2: Cooper Howard (62-63) y el Lucky 38 de noche antes de la guerra (64-66)
        ("39A0BBji4-4", 49, 64),       # serie T2: Cooper Howard con House en Las Vegas, antes de la guerra
        ("6H4oq9NJDz8", 66, 70),       # serie T2: House en su consola (67-68) y Cooper Howard (69-70)
        ("Rl4mLof2kLo", 38, 44),       # serie T2: Robert House (Justin Theroux), traje azul y corbata roja
        ("E67xVGE-W10", 349, 400),     # Víctor en el ático del Lucky 38
        # SIN CLIP: Víctor en el Campamento Golf (serie); los securitrones destrozados en la entrada del Strip (serie);
        #           el final de House con Víctor en Goodsprings
    ],
    "c6": [
        ("BxOiVxTB0KY", 240, 268),     # cinemática: Benny levanta el dedo (243), saca la pistola (261) y apunta (267)
        ("BxOiVxTB0KY", 225, 231),     # cinemática: la mano sale de la tumba
        ("O3v8XRkz5Nc", 417, 420),     # la casa del doctor Mitchell, con él dentro (420+ trae el Vit-o-Matic con texto)
        ("bRKGXqiYf7k", 1050, 1110),   # la torre de agua de Goodsprings de día, con nubes (sin HUD)
        ("O3v8XRkz5Nc", 1617, 1621),   # el Mensajero junto a la torre de agua de Goodsprings (1622 combate con «+XP»)
        ("Yysk_GSSfQM", 19, 60),       # el Mensajero camino de Primm, de día
        ("Yysk_GSSfQM", 623, 627),     # Primm de día (629 trae Pip-Boy: FUERA)
        ("mj3zJYPyoIQ", 408, 416),     # diapositiva de Primm: el bisonte Steve y el «Lucky Casino»
        ("VuYKsom2og8", 83, 90),       # serie T2: el Necrófago y Maximus en servoarmadura
        ("bRKGXqiYf7k", 870, 900),     # la torre de agua de Goodsprings al atardecer
        # SIN CLIP: el Mojave Express y el Protectrón con sombrero (créditos del E1); Primm Slim; el Goodsprings real de
        #           Nevada, su fiesta de fans y la visita de Walton Goggins y Aaron Moten
    ],
    "c7": [
        ("BxOiVxTB0KY", 148, 156),     # cinemática: la presa Hoover soltando agua
        ("-PPN1acZ8k8", 112, 160),     # caminando sobre la presa de día
        ("wsPFpL7s0S4", 501, 519),     # combate sobre la presa (ruta de la RNC, HUD azul; 521-523 Pip-Boy: FUERA)
        ("rpEY_kz-z30", 660, 690),     # combate en la presa (ruta de la Legión)
        ("mpaNGzC0wqY", 1134, 1160),   # final de House: el general Oliver se rinde con securitrones detrás
        ("niw5xOOYdRw", 1079, 1085),   # final de Sí Señor: Sí Señor en su securitrón
        ("niw5xOOYdRw", 1141, 1147),   # securitrones al atardecer
        ("bphNgY5kFvs", 1375, 1385),   # el Campamento McCarran por fuera
        ("niw5xOOYdRw", 402, 440),     # la presa por dentro: turbinas y pasillos
        ("-PPN1acZ8k8", 289, 295),     # legionario tras los sacos terreros
        ("rpEY_kz-z30", 520, 526),     # la presa con sus torres
        # SIN CLIP: el cartel borroso y la bola de nieve con la presa (serie); los créditos del E4 con esqueletos
    ],
    "c8": [
        ("3Z2OECpwzSU", 29, 35),       # llegada a «HIDDEN VALLEY», de día
        ("3Z2OECpwzSU", 864, 928),     # pasillos del búnker de la Hermandad
        ("3Z2OECpwzSU", 224, 250),     # el anciano McNamara
        ("j7lqtfpD9Fk", 1602, 1608),   # paladín en servoarmadura ante el emblema amarillo
        ("aYi5-KD1OW0", 598, 604),     # diapositiva: la puerta del búnker de la Hermandad
        ("GtGriHCFsGQ", 108, 114),     # diapositiva: Verónica ante el emblema de la Hermandad (480p)
        ("jEX-d0yuxGk", 92, 98),       # diapositiva: servoarmadura, tregua oficial entre la Hermandad y la RNC
        ("3Z2OECpwzSU", 157, 163),     # el paladín Ramos en servoarmadura
        ("c3iZ0w5YdhU", 282, 284),     # serie T1: servoarmadura de la Hermandad
        ("etxxsCftJ1A", 12, 36),       # serie T2: servoarmaduras en penumbra
        ("6H4oq9NJDz8", 74, 77),       # serie T2: vertibird en vuelo (74-76) y el dirigible sobre las dunas (77)
        ("6H4oq9NJDz8", 106, 111),     # serie T2: explosión y servoarmadura
        ("Xhv8obbxmkw", 1182, 1200),   # pasillos del búnker de Hidden Valley (1206 aro amarillo, 1225 aviso: fuera)
        ("j7lqtfpD9Fk", 1275, 1286),   # el búnker: intercomunicador y pasillo con el emblema (1287 negro, 1290+ diálogo)
        # SIN CLIP: HELIOS One; el Área 51 y los cuatro capítulos del oeste; el Elder Maxson y el niño de Fallout 3 que
        #           llegó a Elder; Josh Sawyer; Mothership Zeta
    ],
    "c9": [
        ("QPtsAYJEYXc", 1, 11),        # la presa de día y el B-29 de los Boomers acercándose y pasando por encima (9-11)
        ("GtGriHCFsGQ", 454, 460),     # diapositiva: los Boomers en la mesa luminosa
        ("RelkrhF4UeM", 94, 130),      # el mural del museo de Nellis con la historia de los Boomers
        ("JRrPUQszE1w", 14, 20),       # la puerta del Fuerte Mormón de día
        ("JRrPUQszE1w", 125, 131),     # el patio del Fuerte con gente
        ("MrOx-ihS6W0", 82, 110),      # Julie Farkas, de los Seguidores
        ("28ZqP0KtABs", 20, 50),       # César de día en su tienda
        ("aYi5-KD1OW0", 646, 652),     # diapositiva: el Fuerte Mormón
        ("niw5xOOYdRw", 30, 34),       # la cara sonriente de Sí Señor en un monitor (28-29 «Connection Lost»)
        ("-_JOGFKKakU", 339, 380),     # Sí Señor en la suite del Tops
        ("RSzeeSAM-9Y", 279, 292),     # el Mensajero con guardapolvo cruzando el Yermo (sin HUD; 275 Pip-Boy: FUERA)
        ("mj3zJYPyoIQ", 233, 260),     # diapositivas del final de Sí Señor (securitrón, 256)
        ("GtGriHCFsGQ", 470, 483),     # el Mensajero sobre las vías: «And so the Courier's road came to an end… for now.»
        # SIN CLIP: Edward Sallow de niño con los Seguidores
    ],
    "c10": [
        ("-iteGR83an8", 35, 110),      # Ulises con su máscara en el templo del silo (logo pequeño del canal arriba a la izquierda)
        ("mMgQzqiPHoM", 1497, 1501),   # la División con una tormenta roja (1497-1499) y sus ruinas
        ("mMgQzqiPHoM", 1977, 2040),   # ED-E ante el sol en la División
        ("mMgQzqiPHoM", 1017, 1060),   # ED-E entre las ruinas de la División (sepia)
        ("7Aoy8JYz2uU", 140, 151),     # Lonesome Road: dos hongos nucleares en el horizonte, de noche
        # SIN CLIP: Joshua Graham, el Hombre Quemado; el Gran Vacío; la Sierra Madre; el mapa de Quintus con Jacobstown;
        #           el director del juego (Josh Sawyer); las fotos filtradas del rodaje con el grafiti; el Gran Cañón
    ],
    "c11": [
        ("Sy58YlIngAI", 188, 210),     # fachada con techo rosa junto al letrero vertical «Vault 21 Hotel», de noche (480p)
        ("Sy58YlIngAI", 214, 246),     # la entrada del Ultra-Luxe en el Strip, de noche
        ("Sy58YlIngAI", 258, 300),     # el Strip de noche: torre con el letrero «HOTEL», casinos y farolas
        ("6H4oq9NJDz8", 49, 56),       # serie T2: Las Vegas de noche antes de la guerra, coche con neones, un cuarto
        ("uuiqt3U3i8E", 38, 43),       # serie T2: la bóveda en penumbra (38-39), el laboratorio (40), Hank MacLean (41)
        ("uuiqt3U3i8E", 94, 96),       # serie T2: el cartel de Vault-Tec «You never know until it's too late», antes de la guerra
        ("zb6sW63F7JA", 393, 410),     # el casino del Lucky 38 por dentro, abandonado (480p)
        ("zb6sW63F7JA", 419, 430),     # el bar del Lucky 38 con su logo (411-415 terminal: fuera)
        # SIN CLIP: Sarah Weintraub; el letrero «Vault 21 Hotel» de antes de la guerra en la serie; la bóveda de gestión
        #           (trampas, chips de control mental); Biff; las cápsulas de Barb y Janey Howard y la postal de Colorado;
        #           el Refugio 22 y sus plantas mutantes
    ],
    "subs": [
        ("mKCo33w_BVs", 1010, 1050),   # el Mensajero por las vías del Mojave de día, con brahmanes
        ("E67xVGE-W10", 400, 440),     # Víctor en el ático del Lucky 38
    ],
    "c12": [
        ("mpaNGzC0wqY", 150, 196),     # combate en la presa (final de House)
        ("niw5xOOYdRw", 93, 160),      # combate en la presa (final de Sí Señor; subtítulo amarillo del juego en 155)
        ("VuYKsom2og8", 156, 159),     # serie T2: garras mortales en la plaza de New Vegas
        ("uuiqt3U3i8E", 83, 88),       # serie T2: Robert House con luz verde
        ("39A0BBji4-4", 24, 33),       # serie T2: House en su despacho con pantallas verdes
        ("BxOiVxTB0KY", 61, 69),       # cinemática narrada por Ron Perlman: el Lucky 38 de noche y una silueta
        ("jEX-d0yuxGk", 146, 152),     # diapositiva: Freeside, la RNC deja a los Seguidores atender a los refugiados
        ("7ExDFK0TDDA", 198, 204),     # diapositiva del final de la Legión: legionario
        ("7ExDFK0TDDA", 230, 235),     # diapositiva del final de la Legión: grupo con estandarte
        ("jEX-d0yuxGk", 516, 532),     # el Mensajero sobre las vías: «Because war… war never changes.» (532)
        # SIN CLIP: los Remanentes del Enclave en su búnker; la bóveda de Las Vegas y el complejo del Enclave en las
        #           Montañas Rocosas; la iglesia de adobe con las letras de la RNC tachadas y el supermutante encapuchado;
        #           Ron Perlman (foto)
    ],
    "c13": [
        ("6dvxYAGz8Tc", 762, 819),     # César de cerca en su tienda (cortinas rojas)
        ("7ExDFK0TDDA", 167, 173),     # diapositiva del final de la Legión: hombre calvo entre legionarios
        ("EBAHzsqBmCA", 2, 60),        # el legado Lanius de cerca, con máscara y penacho, al atardecer
        ("rpEY_kz-z30", 159, 203),     # el legado Lanius con su máscara en la tienda
        ("FVn1ZWOPcio", 84, 87),       # serie T2: un César con corona de laurel y capa de plumas (84, 87), Lucy entre legionarios
        ("FVn1ZWOPcio", 121, 125),     # serie T2: plano general del campamento de la Legión en las colinas
        ("FVn1ZWOPcio", 104, 116),     # serie T2: un oficial de la Legión con Lucy, la cruz (110) y el Legado (Macaulay Culkin, 112-114)
        ("FVn1ZWOPcio", 42, 80),       # serie T2: Lucy entre legionarios en la tienda; el Legado (62)
        ("FVn1ZWOPcio", 167, 171),     # serie T2: silueta de un crucificado a contraluz
        ("MF3CeBqQnLE", 297, 303),     # el Fuerte de la Legión de día (tiendas, estandartes)
        ("z81ra5x7S-4", 57, 74),       # Nipton ardiendo y los crucificados
        # SIN CLIP: César muerto; el esqueleto de Edward Sallow con su armadura; la nota con el nombre del sucesor; el
        #           laurel dorado; la marcha sobre New Vegas; el cartel de Lanius en las fotos filtradas del rodaje
    ],
    "c14": [
        ("BxOiVxTB0KY", 49, 55),       # cinemática: explosión y el cartel «Welcome to Fabulous New Vegas»
        ("39A0BBji4-4", 124, 130),     # serie T2: House con el casco de electrodos encendido
        ("39A0BBji4-4", 162, 168),     # serie T2: House con el casco
        ("Sy58YlIngAI", 97, 103),      # la aguja del Lucky 38, de abajo arriba
        ("BxOiVxTB0KY", 194, 200),     # cinemática: el letrero del Lucky 38
        ("GtGriHCFsGQ", 9, 40),        # diapositiva del final de House: el Strip con un securitrón («New Vegas continued to shine…»)
        ("E67xVGE-W10", 603, 680),     # la cara de House en su gran pantalla
        ("_VR0AV2uypQ", 368, 460),     # la cámara del Lucky 38: la cápsula cerrada (368-408), se abre entre niebla (416) y el cuerpo del verdadero House (424-456)
        ("Rl4mLof2kLo", 96, 114),      # serie T2: Robert House de carne y hueso, antes de la guerra
        ("mpaNGzC0wqY", 349, 355),     # pared de pantallas con la cara de House
        ("_VR0AV2uypQ", 621, 624),     # el Lucky 38 y sus puertas con el «38» (625 menú, 627 negro)
        ("V2desorHsY8", 113, 115),     # serie T2: legionario con casco
        ("VuYKsom2og8", 116, 119),     # serie T2: el Necrófago con sombrero
        # SIN CLIP: los cañones láser derribando ojivas; el Necrófago conecta el diodo en el Lucky 38; House como IA en la
        #           serie; la fusión fría; House parpadeando con la señal perdida y el Pip-Boy rumbo a Colorado
    ],
    "cierre": [
        ("5WXId8R-cMo", 81, 86),       # serie T2: tropas de la RNC en Freeside
        ("FVn1ZWOPcio", 112, 114),     # serie T2: el Legado (Macaulay Culkin)
        ("JpZmnRa-9J8", 213, 240),     # la cara de House («The House Always Wins» completada)
        ("VuYKsom2og8", 91, 95),       # serie T2: garras mortales en New Vegas
        ("mj3zJYPyoIQ", 418, 434),     # el Mensajero de espaldas sobre las vías hacia el ocaso rojo, sin texto
        ("zb6sW63F7JA", 20, 26),       # el Strip de noche con la torre del Lucky 38 (480p)
        ("_VR0AV2uypQ", 48, 54),       # el Mensajero (boina roja) por el Strip al atardecer
        ("mKCo33w_BVs", 1970, 2050),   # las vías al atardecer con carteles de carretera
        # SIN CLIP: Crónicas de Tamriel (Skyrim) va como tarjeta de promo
    ],
}

MOMENTOS = {   # escena: [(id, segundo, "qué se ve", "fragmento literal de la voz")]
    "intro": [
        ("BxOiVxTB0KY", 36, "el Strip de noche", "con vista al Strip"),
        ("BxOiVxTB0KY", 122, "soldado de la RNC", "quién se quedaba con todo: la RNC"),
        ("BxOiVxTB0KY", 166, "estandarte de la Legión", "la Legión de César"),
        ("JpZmnRa-9J8", 40, "la cara de House", "el señor House, o nadie"),
        ("0hKMusMQ7AE", 22, "logo «Fallout New Vegas» de la serie", "la serie de Prime Video volvió"),
        ("6H4oq9NJDz8", 28, "cartel «Las Vegas 23 miles» (serie)", "volvió a New Vegas"),
        ("6H4oq9NJDz8", 62, "el Strip desde el ático del Lucky 38 (serie)", "qué quedó en pie"),
        ("KonFSx9KD3A", 120, "skyline en ruinas de Shady Sands (serie)", "Una capital borrada por una bomba"),
        ("zb6sW63F7JA", 254, "Víctor, el securitrón vaquero", "Un robot que pasó diez años"),
        ("FVn1ZWOPcio", 113, "el Legado (serie)", "una nota de César que alguien"),
    ],
    "linea": [
        ("BxOiVxTB0KY", 261, "Benny saca la pistola", "le disparan al Mensajero en Goodsprings"),
        ("mpaNGzC0wqY", 130, "combate en la presa Hoover", "la Segunda Batalla de la Presa Hoover"),
        ("6H4oq9NJDz8", 4, "dos figuras cruzando el desierto (serie T2)", "La segunda temporada de la serie"),
        ("VuYKsom2og8", 14, "el Necrófago y Maximus (serie)", "todo lo que sigue sale de la serie"),
    ],
    "c1": [
        ("KonFSx9KD3A", 14, "cartel «Shady Sands» (serie)", "Shady Sands, la capital perdida"),
        ("BxOiVxTB0KY", 108, "un pueblo de la RNC (cinemática)", "Shady Sands es la capital de la RNC"),
        ("iiDDH2CFGAg", 43, "vertibird de la RNC sobre la presa", "lo que la RNC tiene en el Mojave"),
        ("c3iZ0w5YdhU", 265, "la sede de la RNC en la serie", "En la serie ya no existe"),
        ("uuiqt3U3i8E", 41, "Hank MacLean", "Hank MacLean manda al centro"),
        ("KonFSx9KD3A", 181, "Maximus niño junto al refrigerador", "mete a su hijo en un refrigerador"),
        ("KonFSx9KD3A", 194, "Maximus adulto", "años después, es Maximus"),
        ("V2desorHsY8", 52, "el Necrófago", "el Necrófago dice que pasó"),
        ("bphNgY5kFvs", 1379, "el Campamento McCarran", "en el Campamento McCarran, el jefe"),
        ("KonFSx9KD3A", 160, "Lucy y Maximus al borde del cráter", "La bomba no mató a la RNC"),
    ],
    "c2": [
        ("jEX-d0yuxGk", 41, "diapositiva del final de la RNC", "En su mejor final, la RNC"),
        ("-IF_eH-_k-s", 25, "el general Oliver en la presa", "la RNC gana la presa"),
        ("GtGriHCFsGQ", 432, "Hanlon dirige la evacuación (diapositiva)", "se repliega a la frontera"),
        ("gSeOAcrmYBM", 20, "el jefe Hanlon en el Campamento Golf", "el Campamento Golf está abandonado"),
        ("Yysk_GSSfQM", 209, "campamento de la RNC frente a Primm", "cerca de Primm queda un puesto"),
        ("c3iZ0w5YdhU", 318, "el Necrófago (serie)", "el Necrófago vende su posición"),
        ("FVn1ZWOPcio", 30, "Lucy entre legionarios (serie)", "a cambio de Lucy"),
        ("40TAlRfMAQ8", 109, "ranger de la RNC apuntando (serie)", "un ranger veterano dispara con un rifle"),
        ("BxOiVxTB0KY", 47, "el ranger de la cinemática apunta", "igual que en la intro de New Vegas"),
        ("5WXId8R-cMo", 81, "la RNC marchando por Freeside (serie)", "entra una columna de la RNC"),
        ("5WXId8R-cMo", 61, "Freeside desde arriba (serie)", "Freeside ya tiene oficina de reclutamiento"),
    ],
    "c3": [
        ("Sy58YlIngAI", 40, "el securitrón de la puerta del Strip", "vigilaban la puerta del Strip"),
        ("Sy58YlIngAI", 127, "los casinos del Strip iluminados", "adentro todo brillaba"),
        ("V2desorHsY8", 130, "securitrón en una calle de New Vegas (serie)", "En la serie, esos Securitrones"),
        ("uuiqt3U3i8E", 77, "el Strip desde el Lucky 38 (serie)", "el Strip está vacío e irradiado"),
        ("fXObqeo8ZxY", 16, "la fachada de Gomorra", "de Gomorra sale una garra mortal"),
        ("40TAlRfMAQ8", 80, "letrero del Atomic Wrangler (serie)", "En el Atomic Wrangler, el cantinero"),
        ("QgdvUs_OWFE", 200, "la cantera de Quarry Junction", "subieron de Quarry Junction, la cantera"),
        ("-PPN1acZ8k8", 835, "oficial de la RNC", "otro cambio de gerencia: primero la RNC"),
        ("rpEY_kz-z30", 614, "centurión de la Legión", "luego la Legión"),
        ("JpZmnRa-9J8", 100, "el ejército de securitrones", "un ejército de robots"),
        ("VuYKsom2og8", 104, "garra mortal en la plaza de New Vegas (serie)", "Ahora, garras mortales"),
        ("QgdvUs_OWFE", 278, "garra mortal de Quarry Junction", "Quarry Junction con nivel cinco"),
        ("VuYKsom2og8", 43, "garra mortal de cerca (serie)", "Ahora la casa tiene garras"),
    ],
    "c4": [
        ("UbSLOQ54f5g", 20, "Papa Khan", "Los Grandes Khan"),
        ("uPfofjGQh4A", 800, "Papa Khan anuncia que se van del Mojave", "les daba siete finales a los Khan"),
        ("aYi5-KD1OW0", 697, "diapositiva de los Khans rumbo a Wyoming", "con los Seguidores en Wyoming"),
        ("V2desorHsY8", 100, "Lucy junto al letrero de Novac (serie)", "una banda de Khan ocupa Novac"),
        ("6H4oq9NJDz8", 115, "desde la boca de Dinky (serie)", "Lucy les dispara desde la boca"),
        ("pB9q7KC0d7Q", 14, "Dinky de día", "Dinky, el dinosaurio"),
        ("pB9q7KC0d7Q", 165, "el nido de francotirador en lo alto de Dinky", "El mismo nido de francotirador"),
        ("KC1mFKPj4mM", 850, "Boone", "donde Boone esperaba en New Vegas"),
        ("zXOdMbH58Do", 1140, "Khans a una mesa", "como las cucarachas, siempre sobreviven"),
        ("AsszpwZXnaQ", 785, "Khans en el laboratorio de Red Rock", "Muy Khan, la verdad"),
    ],
    "c5": [
        ("E67xVGE-W10", 170, "Víctor, el securitrón vaquero", "el Securitrón vaquero que te vigila"),
        ("O3v8XRkz5Nc", 1140, "Goodsprings de día", "desde que despiertas en Goodsprings"),
        ("mpaNGzC0wqY", 39, "la cara de House (final de House)", "en el final de House"),
        ("uuiqt3U3i8E", 62, "Cooper Howard (serie)", "Víctor saluda a Cooper Howard"),
        ("uuiqt3U3i8E", 65, "el Lucky 38 antes de la guerra (serie)", "en el Lucky treinta y ocho"),
        ("Rl4mLof2kLo", 41, "Robert House (Justin Theroux)", "Justin Theroux, el actor de House"),
        ("39A0BBji4-4", 55, "Cooper Howard (serie)", "a partir de Cooper Howard"),
        ("E67xVGE-W10", 380, "Víctor en el ático", "El robot más leal del Mojave"),
    ],
    "c6": [
        ("BxOiVxTB0KY", 261, "Benny saca la pistola", "Benny le dispara al Mensajero"),
        ("BxOiVxTB0KY", 228, "la mano sale de la tumba", "y despiertas en la casa"),
        ("O3v8XRkz5Nc", 418, "la casa del doctor Mitchell", "la casa del doctor Mitchell"),
        ("bRKGXqiYf7k", 1080, "la torre de agua de Goodsprings", "Goodsprings no sale ni una vez"),
        ("Yysk_GSSfQM", 40, "el camino de Primm", "Primm sí, en los créditos"),
        ("mj3zJYPyoIQ", 412, "diapositiva de Primm: el bisonte Steve", "el Bison Steve, el Mojave Express"),
        ("VuYKsom2og8", 85, "el Necrófago y Maximus (serie)", "el Necrófago y Maximus, en el pueblo"),
        ("bRKGXqiYf7k", 885, "la torre de agua al atardecer", "salir de Goodsprings cuanto antes"),
    ],
    "c7": [
        ("BxOiVxTB0KY", 152, "la presa Hoover soltando agua", "luz y agua para el Mojave"),
        ("wsPFpL7s0S4", 510, "combate de la RNC sobre la presa", "gana la RNC"),
        ("rpEY_kz-z30", 675, "combate de la Legión en la presa", "gana la Legión"),
        ("mpaNGzC0wqY", 1145, "Oliver rendido ante los securitrones de House", "gana House, o te la quedas"),
        ("niw5xOOYdRw", 1082, "Sí Señor en su securitrón", "tú con tus robots"),
        ("bphNgY5kFvs", 1380, "el Campamento McCarran", "Lo más cerca es el Campamento McCarran"),
        ("niw5xOOYdRw", 420, "las turbinas de la presa", "de las seis turbinas solo funcionan"),
        ("-PPN1acZ8k8", 292, "legionario enmascarado", "los legionarios llevan máscara"),
    ],
    "c8": [
        ("3Z2OECpwzSU", 32, "llegada a Hidden Valley", "el búnker de Hidden Valley"),
        ("3Z2OECpwzSU", 237, "el anciano McNamara", "el capítulo del Mojave vive escondido"),
        ("aYi5-KD1OW0", 601, "diapositiva: la puerta del búnker", "enterrado bajo los escombros"),
        ("jEX-d0yuxGk", 95, "diapositiva de la tregua Hermandad-RNC", "en tregua con la RNC"),
        ("3Z2OECpwzSU", 160, "el paladín Ramos", "Ni un paladín"),
        ("etxxsCftJ1A", 20, "servoarmaduras de la Hermandad (serie T2)", "La Hermandad desentierra el Área"),
        ("6H4oq9NJDz8", 77, "el dirigible sobre las dunas (serie)", "con un dirigible derribado"),
        ("6H4oq9NJDz8", 110, "explosión y servoarmadura (serie)", "una guerra civil dentro de la Hermandad"),
        ("Xhv8obbxmkw", 1190, "pasillos del búnker de Hidden Valley", "se escondió tan bien"),
    ],
    "c9": [
        ("QPtsAYJEYXc", 9, "el B-29 de los Boomers pasa sobre la presa", "se les ve volar"),
        ("RelkrhF4UeM", 110, "el mural de los Boomers", "Los Boomers: en su mejor final"),
        ("JRrPUQszE1w", 17, "la puerta del Fuerte Mormón", "Los Seguidores del Apocalipsis, que criaron"),
        ("28ZqP0KtABs", 35, "César en su tienda", "el futuro César"),
        ("aYi5-KD1OW0", 649, "diapositiva del Fuerte Mormón", "el nuevo César los extermina"),
        ("niw5xOOYdRw", 31, "la cara de Sí Señor", "el robot que le dice que sí"),
        ("RSzeeSAM-9Y", 280, "el Mensajero", "el gran desaparecido: el Mensajero"),
        ("mj3zJYPyoIQ", 245, "diapositivas del final", "Quince diapositivas finales con medallas"),
        ("GtGriHCFsGQ", 471, "«the Courier's road came to an end… for now»", "el camino del Mensajero había llegado"),
    ],
    "c10": [
        ("-iteGR83an8", 60, "Ulises con su máscara", "Ulysses y la Divisoria"),
        ("mMgQzqiPHoM", 1498, "la División con la tormenta roja", "la Divisoria más al noroeste"),
    ],
    "c11": [
        ("Sy58YlIngAI", 200, "el letrero «Vault 21 Hotel»", "el Refugio veintiuno es un hotel"),
        ("6H4oq9NJDz8", 51, "Las Vegas de noche antes de la guerra (serie)", "ya aparece antes de la guerra"),
        ("uuiqt3U3i8E", 40, "el laboratorio de la bóveda (serie)", "una bóveda de gestión de Vault-Tec"),
        ("uuiqt3U3i8E", 41, "Hank MacLean (serie)", "Ahí trabaja Hank MacLean"),
        ("uuiqt3U3i8E", 95, "cartel de Vault-Tec (serie)", "siempre hay alguien de Vault-Tec"),
    ],
    "subs": [
        ("E67xVGE-W10", 410, "Víctor", "más rato que Víctor en el Campamento Golf"),
    ],
    "c12": [
        ("mpaNGzC0wqY", 170, "combate en la presa", "una última vez para la batalla"),
        ("uuiqt3U3i8E", 85, "Robert House (serie)", "House revela quién las soltó"),
        ("VuYKsom2og8", 158, "garra mortal en New Vegas (serie)", "las garras mortales del Strip"),
        ("BxOiVxTB0KY", 65, "la cinemática que narra Ron Perlman", "es la de Ron Perlman"),
        ("jEX-d0yuxGk", 530, "«Because war… war never changes.»", "te dice que la guerra nunca cambia"),
        ("jEX-d0yuxGk", 149, "diapositiva del final", "narra tus diapositivas del final"),
    ],
    "c13": [
        ("6dvxYAGz8Tc", 780, "César en su tienda", "si César sobrevive, entra al Strip"),
        ("7ExDFK0TDDA", 170, "diapositiva del final de la Legión", "como en un triunfo romano"),
        ("EBAHzsqBmCA", 20, "Lanius", "quién es el sucesor: Lanius"),
        ("FVn1ZWOPcio", 84, "un César con laurel y capa de plumas (serie)", "dos Césares, y cada uno"),
        ("FVn1ZWOPcio", 123, "el campamento de la Legión (serie)", "Entre los dos campamentos"),
        ("FVn1ZWOPcio", 113, "el Legado (Macaulay Culkin)", "el Legado que interpreta Macaulay Culkin"),
        ("rpEY_kz-z30", 180, "Lanius con su máscara", "¿Y Lanius? En la serie"),
        ("z81ra5x7S-4", 60, "Nipton ardiendo", "Un imperio que prometía durar"),
    ],
    "c14": [
        ("BxOiVxTB0KY", 50, "explosión sobre New Vegas", "cabezas nucleares venían hacia Las Vegas"),
        ("39A0BBji4-4", 127, "House con el casco de electrodos (serie)", "House desactivó cincuenta y nueve"),
        ("Sy58YlIngAI", 100, "la aguja del Lucky 38", "los cañones láser del Lucky"),
        ("GtGriHCFsGQ", 20, "diapositiva: el Strip con un securitrón", "calles ordenadas y frías"),
        ("E67xVGE-W10", 620, "la cara de House en su pantalla", "aparece House en la pantalla"),
        ("_VR0AV2uypQ", 390, "la cápsula cerrada de House", "muere o se queda encerrado"),
        ("_VR0AV2uypQ", 430, "el cuerpo del verdadero House en su cápsula", "Justo las formas de matarlo"),
        ("Rl4mLof2kLo", 100, "Robert House de carne y hueso (serie)", "El House de carne murió"),
        ("mpaNGzC0wqY", 352, "pared de pantallas con la cara de House", "poner su cara en un monitor"),
        ("V2desorHsY8", 114, "legionario con casco (serie)", "la Legión entra a New Vegas"),
        ("VuYKsom2og8", 117, "el Necrófago (serie)", "el bolsillo de un necrófago"),
    ],
    "cierre": [
        ("5WXId8R-cMo", 83, "tropas de la RNC (serie)", "la RNC recluta necrófagos"),
        ("FVn1ZWOPcio", 113, "el Legado (serie)", "la Legión se come sus papeles"),
        ("JpZmnRa-9J8", 220, "la cara de House", "House vive en un Pip-Boy"),
        ("VuYKsom2og8", 93, "garras mortales (serie)", "el Strip es de las garras mortales"),
        ("mj3zJYPyoIQ", 425, "el Mensajero hacia el ocaso", "con qué final terminaste tú"),
        ("zb6sW63F7JA", 23, "el Strip con la torre del Lucky 38", "no le apuestes al Lucky"),
    ],
}

if __name__ == "__main__":
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    dur = {}
    for l in open(os.path.join(here, "_meta.txt"), encoding="utf-8"):
        p = [x.strip() for x in l.split("|")]   # tema | id | título | canal | duración | altura
        if len(p) >= 6 and "ERR" not in l:
            d = float(p[-2])
            dur[p[1]] = min(d, 2400.0) if d > 2700 else d   # > 45 min: bajado solo de 0 a 2400 s
    mal = 0
    for esc, tr in FUENTES.items():
        tot = sum(h - d for _, d, h in tr)
        for i, d, h in tr:
            if i not in dur:
                print("SIN META", esc, i); mal += 1
            elif h > dur[i] - 10 or d >= h:
                print("FUERA", esc, i, d, h, "dur", dur[i]); mal += 1
        nf = len(set(i for i, _, _ in tr))
        print(f"{esc:8s} {nf} fuentes  {tot:5.0f} s" + ("  <60!" if tot < 60 else "") + ("  <2 fuentes!" if nf < 2 else ""))
        mal += (tot < 60) + (nf < 2)
    for esc, ms in MOMENTOS.items():
        for i, t, _, _ in ms:
            if i not in dur or t > dur[i] - 1:
                print("MOMENTO FUERA", esc, i, t); mal += 1
            elif not any(i == j and d <= t <= h for j, d, h in FUENTES.get(esc, [])):
                print("MOMENTO SIN TRAMO", esc, i, t); mal += 1
    print("OK" if not mal else f"{mal} problemas")
