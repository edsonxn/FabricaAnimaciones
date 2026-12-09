# -*- coding: utf-8 -*-
"""Fuentes de clips REALES por escena para fo_commonwealth_despues (9-dic-2026).
Todo sale de `_banco.md` (tramos revisados a ojo en las hojas); al cruzarlos con la voz se estrecharon mirando cuadros sueltos de `_ref/<id>.mp4`.
Estrechados al mirar (lo que el banco daba de más):
- Logo en B0wSCFBJcSs 9-11 (por eso son tres tramos).
- Allen Lee en us8Kx7ED_WE 38 (la capitana Avery va en dos tramos).
- El Necrófago en 6ahtwwObguA 55+ (Thaddeus solo hasta 55).
- La pelea en etxxsCftJ1A 80-99 (Xander con el casco abierto, 100-106).
- El jugador en 0MSlOl8mwD0 238 (Deacon, 222-236).
- El aviso «Defeat Alduin» en aBL0ann5c0w 1866-1867.
- El personaje volando con trampa en 7C-lKLzL2hE 39-210 (solo el Prydwen, 240-290).
- La pelea y las sillas de TkpH7SKu1jg (Hank en la consola, 58-68).
Comprobado en cuadros sueltos:
- El letrero «DETECTIVE» de la agencia de Nick está en z1eYyM5-PZw 567-572, al pasar Nick de noche (no antes).
- La explosión del Instituto vista desde el vertibird está en 6a9DKTkl2ig 1120-1130.
- El Prydwen ardiendo está en KiV0S-eHV_Y 430-458.
- El detonador y el hongo están en dvBvgzMNBbE 75 y 88; Preston mirando, en 95.
- El dirigible de la serie está en Cnwa2PWdsEQ 76-84 y en Nj7ivPkCthA 51. Su nombre NO se lee a 360p: revisarlo en la copia buena antes de rotularlo.
- La muerte de Xander a supermartillazos NO sale en ninguna fuente: nsOp6dBDyow 180-216 son servoarmaduras, Maximus y los niños.
  etxxsCftJ1A 111-134 (golpes de supermartillo contra el securitrón) es solo un relleno DUDOSO.
Notas:
- En los diálogos sale el subtítulo del propio juego (inglés; español en kCoTIKifpnw). Es del juego, no texto de youtuber.
- Las fuentes del canal Full Game Journey (FGJ) llevan su marca arriba a la izquierda: recortarla.
- Tienen algo que tapar o recortar:
  - QpWOe_fNnlc: recuadro pixelado a la izquierda.
  - cXeXwNYU5ec: marca «RajmanGamingHD» abajo a la izquierda.
  - 6a9DKTkl2ig: logo triangular arriba a la derecha.
  - b745uMjSw88: contador arriba a la izquierda.
- Los tráileres oficiales cortan cada 1-2 s: en un tramo de 6 s hay 3-4 planos (los MOMENTOS marcan el plano comprobado).
MOMENTOS = (id, segundo, qué se ve, fragmento LITERAL de la voz de esa escena en guion.py) para clavar el clip en el beat.
`# SIN CLIP:` al final de cada escena = lo nombrado sin clip en el banco (va con mapa/pegatina/foto).
`python _fuentes.py` comprueba que cada `hasta` ≤ duración − 10 s (los videos de > 45 min se bajaron solo hasta 2400 s;
jsJ50m689lU, solo hasta 1559 s) y que cada escena suma ≥ 60 s con ≥ 2 fuentes.
"""

FUENTES = {   # escena: [(id, desde_s, hasta_s)]
    "intro": [
        ("i0KkETc28Vc", 255, 300),     # el letrero RED ROCKET con su cohete al atardecer (sin HUD)
        ("jsJ50m689lU", 30, 60),       # cámara fija: una calle del centro de Boston con escombros, luz de mañana (sin HUD)
        ("etxxsCftJ1A", 100, 106),     # serie T2: Xander con el casco abierto, gritando
        ("3YiZfygJDJ0", 23, 33),       # serie T1: EL DIRIGIBLE llega sobre la base con vertibirds
        ("6c30ifBwC28", 1000, 1040),   # muelle con el skyline de Boston y el PRYDWEN en el cielo rosado (sin HUD)
        # SIN CLIP: el ícono escondido en el tablero (se ve en c7, tampoco hay clip) · la canción (es audio: va en la mezcla)
    ],
    "linea": [
        ("6E2-4Dj324s", 80, 135),      # la cápsula congelada, con escarcha
        ("swvfG9WfV_Y", 91, 116),      # la puerta engranaje del Refugio 111 se abre
        ("swvfG9WfV_Y", 213, 230),     # la Superviviente con el mono del refugio sale a la luz y mira el Yermo
        ("sIKrrgp6-4E", 25, 30),       # serie T1: Lucy
        ("sIKrrgp6-4E", 127, 132),     # serie T1: servoarmadura en el desierto con vertibirds
        # SIN CLIP: las fechas 2287 / 2296 (van como rótulo o línea del tiempo)
    ],
    "c1": [
        ("OusfLpK_VV8", 2, 26),        # la cinemática final en blanco y negro: la cuna vacía, Sanctuary antes, la cocina
        ("wH56WysPIFA", 25, 100),      # MAMÁ MURPHY en su silla en Sanctuary
        ("wH56WysPIFA", 640, 700),     # Mamá Murphy con la Vista (luz verde)
        ("55ItsicJR2A", 26, 100),      # Mamá Murphy de perfil, hablando, al atardecer
        ("UQ_7CpUPBic", 720, 780),     # tirador saqueador en Concord (HUD)
        ("UQ_7CpUPBic", 1150, 1165),   # Mamá Murphy en el Museo de la Libertad (HUD)
        ("qccK-SqKKm0", 3, 50),        # Mamá Murphy en su silla, de noche
        # SIN CLIP: Jared · la silla de ruedas y el Señor Mañoso flotante (contenido cortado)
    ],
    "c2": [
        ("UO8wQugFTBQ", 115, 150),     # la sala de cápsulas del Refugio 111, con la fila de cápsulas abiertas (HUD)
        ("T02sKA7_ikA", 100, 160),     # SANCTUARY de día, plano fijo sin HUD
        ("T02sKA7_ikA", 1150, 1190),   # el puente de Sanctuary al atardecer rosa
        ("9SaQyzZcn5A", 5, 60),        # CODSWORTH se acerca flotando por Sanctuary y habla con la Superviviente
        ("yqEhvtY7aZw", 10, 22),       # serie T1E6: Matt Berry como Bartholomew Codsworth (saco amarillo)
        ("yqEhvtY7aZw", 90, 122),      # serie T1E6: Matt Berry, de nuevo
        ("c9JP01UIP0M", 55, 120),      # Codsworth y el Superviviente hablando
        # SIN CLIP: el parque histórico de Concord real (foto) · la terminal de la cápsula «no aplica»
    ],
    "c3": [
        ("i0KkETc28Vc", 1255, 1300),   # DIAMOND CITY desde arriba (sin HUD)
        ("bkmmkBxkU7A", 130, 170),     # el alcalde McDONOUGH con Piper
        ("QpWOe_fNnlc", 30, 90),       # McDonough da su discurso en el escenario (DUDOSA: recortar recuadro pixelado)
        ("TGMBT7dh6Bw", 300, 315),     # la oficina del alcalde; McDonough apunta con su pistola (305-312)
        ("DthCBNHDAxs", 300, 360),     # el mercado de Diamond City, cámara fija sin HUD
        ("JAXY6WIKuCY", 5, 60),        # TRAVIS MILES, el locutor, nervioso frente a su consola de radio
        # SIN CLIP: el director del Instituto en la radio · la invasión cortada · la guía n.º 5 en Filly ·
        #           las banderas de facción en la ciudad
    ],
    "c4": [
        ("eCAkad6I17c", 60, 120),      # GOODNEIGHBOR de noche con lluvia y neones (sin HUD)
        ("eCAkad6I17c", 885, 930),     # el balcón y el letrero del Third Rail
        ("tWJsEQZiiuc", 60, 90),       # HANCOCK de cerca (tricornio, cara de necrófago)
        ("tWJsEQZiiuc", 118, 145),     # Hancock hablando
        ("QjcNhl-CnHw", 15, 50),       # Hancock junto a la ventana, hablando de su hermano
        ("LN6iOBxx8o8", 38, 100),      # McDonough desenmascarado encañona a Geneva (HUD)
        ("YwlJIeAwovY", 0, 10),        # serie T1: THADDEUS
        ("YwlJIeAwovY", 30, 128),      # serie T1: el charlatán, el frasco del ELIXIR, el charlatán medio necrófago
        ("6ahtwwObguA", 40, 55),       # serie T1: Thaddeus en el taller oscuro
        # SIN CLIP: la droga experimental de radiación
    ],
    "c5": [
        ("z1eYyM5-PZw", 205, 280),     # NICK en su escritorio de la agencia de detectives (HUD, marca FGJ)
        ("z1eYyM5-PZw", 562, 573),     # Nick pasa de noche junto al letrero de neón DETECTIVE de su agencia
        ("94O3FhAdANQ", 905, 920),     # Nick en la luz roja
        ("xB2R6uDmytg", 35, 80),       # Far Harbor: DiMA (35-50) y Nick (55-80)
        ("xB2R6uDmytg", 100, 140),     # DiMA de cerca
        ("ZorYs799eIk", 850, 880),     # CODSWORTH en Sanctuary (HUD, marca FGJ)
        # SIN CLIP: Humphrey Bogart · Stephen Russell · el Nick humano de las primeras ideas
    ],
    "c6": [
        ("7d8Q7m8MR_g", 100, 128),     # la plataforma del refugio y LA BOMBA: destello y onda (sin HUD)
        ("b745uMjSw88", 14, 75),       # en servoarmadura por la niebla amarilla del MAR RESPLANDECIENTE (60: «CRATER OF ATOM»)
        ("olXY9ILcmLo", 645, 720),     # el doctor VIRGIL (supermutante) en su cueva (HUD, marca FGJ)
        ("pUuCAg7tPI0", 660, 760),     # el LABORATORIO FEV del Instituto, viejo y oxidado (HUD)
        # SIN CLIP: el cartel de «se busca» de la serie
    ],
    "c7": [
        ("B0wSCFBJcSs", 4, 8),         # tráiler oficial: el muelle de FAR HARBOR en la niebla
        ("B0wSCFBJcSs", 12, 24),       # tráiler: cartel en la niebla, el pueblo, el bosque
        ("B0wSCFBJcSs", 28, 62),       # tráiler: de noche, Longfellow, niebla verde, los Hijos del Átomo, la isla
        ("qF93O3H_cXU", 40, 120),      # DiMA de cerca, sin HUD
        ("us8Kx7ED_WE", 15, 35),       # la CAPITANA AVERY junto a la lámpara
        ("us8Kx7ED_WE", 40, 60),       # Avery, de nuevo
        ("bfSvn3rODMM", 95, 150),      # los quirófanos verdes donde cambiaron a Avery
        ("Plgr4QxiIGY", 6, 31),        # serie T2: el VERTIBIRD de Xander aterriza en el hangar
        ("xB2R6uDmytg", 0, 30),        # la sala de ACADIA
        # SIN CLIP: el ícono de Acadia en el mapa del tablero · el año de DiMA en la cueva
    ],
    "c8": [
        ("DIneiOpuS2M", 12, 40),       # tráiler oficial: el parque, el robot, un incursor bebiendo, el boliche «Nuka Rollers»
        ("DIneiOpuS2M", 47, 66),       # tráiler: incursora, la Zona Galáctica, Dry Rock Gulch, incursores
        ("DIneiOpuS2M", 88, 92),       # tráiler: la PUERTA de Nuka-World
        ("6HwF3H2x6WM", 80, 140),      # la PUERTA de Nuka-World, plano fijo sin HUD
        ("6HwF3H2x6WM", 1000, 1040),   # el castillo de KIDDIE KINGDOM
        ("Y43q_OVHZlk", 170, 240),     # PORTER GAGE en el Fizztop Grille, con vista al parque (sin HUD)
        ("S8T0Qd7LnEA", 640, 700),     # MAGS BLACK, jefa de los Operadores (HUD, marca FGJ)
        ("S8T0Qd7LnEA", 820, 880),     # MASON, jefe de la Manada
        ("vDclL_cKdxQ", 30, 100),      # la CABEZA del fundador en su frasco con la máquina
        # SIN CLIP: el Whac-a-Commie de Janey (la única fuente trae webcam) · el rifle de los legionarios · Luc y las chapas
    ],
    "c9": [
        ("UQ_7CpUPBic", 295, 360),     # PRESTON GARVEY en el Museo de la Libertad (HUD, marca FGJ)
        ("LyNmNgYwyb4", 20, 60),       # EL CASTILLO de noche
        ("G6ep0u7r7LE", 50, 97),       # la ARTILLERÍA del Castillo dispara, con la bandera de los Minutemen (sin HUD)
        ("6c30ifBwC28", 1500, 1560),   # muelle con barcos varados y el PRYDWEN al fondo (sin HUD)
        ("DeOHq6ZxsWE", 450, 500),     # Preston con los colonos de Tenpines
        ("zfmybM8QO60", 38, 95),       # Preston junto al transmisor de RADIO LIBERTAD, de noche
        ("lwaIDnE4K38", 705, 725),     # colonos y un niño en El Castillo
        # SIN CLIP: la masacre de Quincy · el violín de Carl en la serie · los Minutemen necrófagos (cortados)
    ],
    "subs": [
        ("pHUGyLOut0g", 720, 775),     # el medallón «Freedom Trail» del muro: la puerta escondida del Ferrocarril
        ("0MSlOl8mwD0", 222, 236),     # DEACON (sombrero, lentes) en la niebla
    ],
    "c10": [
        ("mxzGXMD6n9w", 2, 64),        # el jardín del INSTITUTO, Z1-14 y LIAM BINET (Patriot) de espaldas
        ("pHUGyLOut0g", 920, 975),     # DESDEMONA, líder del Ferrocarril
        ("6a9DKTkl2ig", 1108, 1150),   # el INSTITUTO ESTALLA visto desde el vertibird (1120-1130) y la columna de humo
        ("6a9DKTkl2ig", 1360, 1395),   # el cuartel del Ferrocarril al atardecer
        ("KiV0S-eHV_Y", 425, 465),     # el PRYDWEN EXPLOTA en llamas sobre el aeropuerto
        ("05u9wLG2biU", 316, 335),     # el Prydwen ardiendo en el cielo de noche
        ("4qo-hPgq7xQ", 17, 36),       # el ELDER MAXSON frente al búnker
        ("4qo-hPgq7xQ", 45, 70),       # Maxson muere (50-70, con sangre)
        ("6bXDohPOnUI", 14, 42),       # el Prydwen llega de noche con reflectores
        # SIN CLIP: los mensajes cifrados de Patriot
    ],
    "c11": [
        ("T5HaWDK1Oqw", 189, 260),     # los dos frente al espejo con la CARA POR DEFECTO (sin HUD)
        ("YjFmaYR5diE", 5, 14),        # la silueta del Superviviente con el TRAJE DEL REFUGIO frente a la explosión
        ("YjFmaYR5diE", 78, 85),       # el Superviviente con traje del refugio y Albóndiga se alejan
        ("SO0lKGhklBE", 7, 42),        # SHAUN SYNTH en el laboratorio del Instituto
        ("ochMuiYY1uY", 40, 90),       # PADRE en su cama
        ("9Slv_fLThE8", 3, 39),        # Shaun en el PRYDWEN («Did you really blow up the Institute?»)
        ("9TyTf-6NkUo", 47, 83),       # Shaun afuera, junto a un Minuteman
        ("eb3SKlKZ58Y", 20, 50),       # la cara de Shaun synth de cerca
        ("kCoTIKifpnw", 2, 42),        # el Superviviente con traje del refugio y Shaun en la niebla (subtítulos en español)
    ],
    "c12": [
        ("wxKlqhMe74I", 2, 52),        # LIBERTY PRIME hackeado (2-22), el teletransporte (32-37), el PRYDWEN EXPLOTA (42-52)
        ("dvBvgzMNBbE", 70, 110),      # el detonador, el INSTITUTO ESTALLA, Preston mira el hongo
        ("lwaIDnE4K38", 285, 310),     # el REACTOR del Instituto brillando
        ("2nQ8GO8V8bc", 17, 50),       # serie T2E8: Lucy y un hombre frente a la pantalla «SIGNAL LOST»
        ("KCPVj1NXTWU", 5, 27),        # serie T1: Lucy despliega la bandera de la RNC en el aula del refugio
        ("cXeXwNYU5ec", 62, 100),      # el CRIOLATOR disparando hielo (DUDOSA: recortar la marca de abajo a la izquierda)
        ("nI_sPsUI28E", 400, 460),     # explosión de una bomba (405) y Liberty Prime caminando
        ("TkpH7SKu1jg", 58, 68),       # serie T2: HANK en la consola del BOTÓN ROJO
        ("pUuCAg7tPI0", 95, 112),      # una sala blanca del INSTITUTO con consolas
        # SIN CLIP: el tema de Fallout 4 (audio: va en la mezcla) · el vigía con la guía · el escudero con el arma ·
        #           la bomba de Hank · Techhudd
    ],
    "c13": [
        ("Cnwa2PWdsEQ", 72, 100),      # serie T1: los escuderos ven ATERRIZAR EL DIRIGIBLE; luego miran arriba
        ("3YiZfygJDJ0", 66, 78),       # serie T1: la tienda con el clérigo y el escriba; el papel «TARGET»
        ("Plgr4QxiIGY", 44, 74),       # serie T2: XANDER HARKNESS baja de su vertibird; los mayores y los escuderos
        ("L6CMYxmp2Cc", 2, 14),        # serie T2: Xander con la servoarmadura abierta
        ("Nj7ivPkCthA", 45, 56),       # serie T2: EL DIRIGIBLE con un vertibird en el cielo
        ("Nj7ivPkCthA", 94, 140),      # serie T2: el CONSEJO DE MAYORES a la mesa, bajo el estandarte
        ("6VxH6gK0udY", 82, 133),      # serie T2E4: dos mayores de la Hermandad conversan
        ("6VxH6gK0udY", 232, 243),     # serie T2E4: el desierto con vertibirds y una explosión, la guerra civil
        ("nsOp6dBDyow", 79, 103),      # serie T2E3: Xander con el casco abierto y los NIÑOS NECRÓFAGOS
        ("nsOp6dBDyow", 127, 175),     # serie T2E3: servoarmaduras entre los niños
        ("eX7_Gfj95YU", 52, 71),       # serie T2: los niños necrófagos
        ("etxxsCftJ1A", 111, 134),     # serie T2E3: golpes con el SUPERMARTILLO (DUDOSA: es contra el securitrón)
        ("mWk7AnyR41E", 22, 70),       # el PRYDWEN llega de día con vertibirds y cielo rosado
        ("MK8zgi9UiH0", 15, 60),       # el ELDER MAXSON da su discurso en el puente del Prydwen
        ("MK8zgi9UiH0", 136, 166),     # Maxson, de nuevo
        # SIN CLIP: el nombre «Prydwen» legible en el casco (revisar Cnwa2PWdsEQ 76-84 en 1080p) · Maximus mata a Xander ·
        #           la fusión fría · Jorge Antonio
    ],
    "mundo": [
        ("dRpy9SYCxuk", 9, 14),        # tráiler de la Edición Aniversario: el Superviviente sale del refugio
        ("dRpy9SYCxuk", 30, 62),       # tráiler: autopista, el PRYDWEN y el Superviviente mirándolo, servoarmadura, «WELCOME»
        ("ivStn8l6_9w", 11, 58),       # tráiler de lanzamiento: Nora y la cuna, el refugio, ruinas, el PRYDWEN (54), servoarmadura (56)
        ("ivStn8l6_9w", 72, 76),       # tráiler de lanzamiento: calles y DIAMOND CITY de noche (74)
        ("i8qRasXF2pY", 40, 45),       # tráiler de la serie: tarjeta «…video game creator TODD HOWARD»
        ("i8qRasXF2pY", 126, 143),     # tráiler de la serie: Los Ángeles, la bomba estalla (134), el logo
        ("4XVSp81uDJc", 14, 22),       # serie T2E1: el camión de Vault-Tec y el cameo de Todd Howard (21-22) (DUDOSA: grabado de pantalla)
        # SIN CLIP: las ventas +7 500 % (va como dato en pantalla) · Aaron Paul y la tercera temporada · el robot de Adán
    ],
    "cierre": [
        ("z1eYyM5-PZw", 300, 320),     # Nick en su escritorio
        ("eb3SKlKZ58Y", 200, 220),     # la cara de Shaun synth
        ("7C-lKLzL2hE", 240, 290),     # solo el PRYDWEN desde abajo, con vertibirds y Boston (DUDOSA: canal de mods; aquí no se ve el mod)
        ("6c30ifBwC28", 2080, 2140),   # velero hundido con el PRYDWEN en la niebla dorada (sin HUD)
        ("aBL0ann5c0w", 1868, 1881),   # SKYRIM: Alduin sobrevuela entre picos con niebla
        ("aBL0ann5c0w", 2380, 2400),   # SKYRIM: Alduin en el cielo de Sovngarde
        # SIN CLIP: lo que tiene a la Hermandad contra las cuerdas (nadie lo sabe: va con pregunta en pantalla)
    ],
}

MOMENTOS = {   # escena: [(id, segundo, qué se ve, fragmento LITERAL de la voz)]
    "intro": [
        ("i0KkETc28Vc", 290, "el letrero RED ROCKET al atardecer", "transmitiendo desde el techo de una parada Red Rocket"),
        ("jsJ50m689lU", 45, "una calle del centro de Boston en ruinas", "con vista a lo que queda de Boston"),
        ("etxxsCftJ1A", 103, "Xander con el casco abierto", "un paladín de la Hermandad le confiesa a Maximus"),
        ("3YiZfygJDJ0", 28, "el dirigible llega sobre la base", "el nombre de un dirigible pintado en su casco"),
        ("6c30ifBwC28", 1005, "muelle con Boston y el Prydwen en el cielo", "Hoy recorremos la Commonwealth lugar por lugar"),
    ],
    "linea": [
        ("swvfG9WfV_Y", 220, "la Superviviente sale a la luz del Yermo", "cuando sales del Refugio ciento once"),
        ("6E2-4Dj324s", 100, "la cápsula congelada", "después de doscientos diez años congelado"),
        ("sIKrrgp6-4E", 28, "Lucy, de la serie", "La serie pasa en dos mil doscientos noventa y seis"),
        ("sIKrrgp6-4E", 130, "servoarmadura y vertibirds en el desierto", "de lo que la serie esconde en el fondo de cada plano"),
    ],
    "c1": [
        ("OusfLpK_VV8", 10, "la cinemática final: Sanctuary antes de la guerra", "la escena final solo cambia según la misión con que acabes"),
        ("wH56WysPIFA", 50, "Mamá Murphy en su silla", "las visiones de Mamá Murphy"),
        ("wH56WysPIFA", 660, "Mamá Murphy con la Vista", "que ve el futuro con químicos"),
        ("55ItsicJR2A", 50, "Mamá Murphy de perfil al atardecer", "A los Minutemen les ve una tierra con esperanza otra vez"),
        ("UQ_7CpUPBic", 750, "tirador saqueador en Concord", "los saqueadores que atacan Concord al principio vienen por ella"),
        ("qccK-SqKKm0", 25, "Mamá Murphy sola en su silla, de noche", "ni ella vio venir que la dejarían sin robot"),
    ],
    "c2": [
        ("UO8wQugFTBQ", 130, "la fila de cápsulas del Refugio 111", "En la sala donde congelaron a tu familia hay una cápsula de más"),
        ("T02sKA7_ikA", 130, "Sanctuary de día", "Y Sanctuary está sobre un terreno real"),
        ("9SaQyzZcn5A", 8, "Codsworth se acerca flotando", "su vecino más famoso: Codsworth"),
        ("yqEhvtY7aZw", 15, "Matt Berry de saco amarillo", "Matt Berry hace de un actor de antes de la guerra"),
        ("c9JP01UIP0M", 80, "Codsworth hablando", "dile a tu Codsworth lo que valía su voz"),
        ("T02sKA7_ikA", 1170, "el puente de Sanctuary al atardecer", "Doscientos diez años después, Sanctuary sigue igual"),
    ],
    "c3": [
        ("i0KkETc28Vc", 1270, "Diamond City desde arriba", "Capítulo tres. Diamond City"),
        ("bkmmkBxkU7A", 162, "McDonough de cerca", "el alcalde McDonough es un synth del Instituto"),
        ("QpWOe_fNnlc", 60, "McDonough en el escenario", "Ganó con un discurso contra los necrófagos"),
        ("TGMBT7dh6Bw", 308, "la oficina del alcalde", "matabas en la oficina del alcalde"),
        ("JAXY6WIKuCY", 30, "Travis Miles nervioso en su consola", "al locutor tienes que hacerle una misión para que se tenga confianza"),
        ("DthCBNHDAxs", 330, "el mercado de Diamond City", "La Gran Joya Verde: protegida por murallas"),
    ],
    "c4": [
        ("eCAkad6I17c", 90, "Goodneighbor de noche con neones", "Goodneighbor y el hermano del alcalde"),
        ("tWJsEQZiiuc", 75, "Hancock de cerca", "Hancock, el alcalde necrófago de Goodneighbor"),
        ("QjcNhl-CnHw", 30, "Hancock junto a la ventana", "Es el hermano del alcalde de Diamond City"),
        ("LN6iOBxx8o8", 60, "McDonough desenmascarado", "cuando desenmascaras al alcalde"),
        ("YwlJIeAwovY", 5, "Thaddeus", "lo más parecido es Thaddeus"),
        ("YwlJIeAwovY", 100, "el frasco del elixir", "con el elixir de un charlatán"),
        ("eCAkad6I17c", 900, "el letrero del Third Rail", "Hasta los rencores, allá en Goodneighbor"),
    ],
    "c5": [
        ("z1eYyM5-PZw", 240, "Nick en su escritorio", "Nick Valentine, el synth más viejo de la Commonwealth"),
        ("94O3FhAdANQ", 912, "Nick en la luz roja", "Lleva los recuerdos de un policía de Boston de antes de la guerra"),
        ("xB2R6uDmytg", 40, "DiMA", "DiMA, el de Far Harbor"),
        ("xB2R6uDmytg", 70, "Nick frente a DiMA", "Se llaman hermanos"),
        ("ZorYs799eIk", 865, "Codsworth", "Nick, DiMA y Codsworth tienen la misma voz"),
        ("z1eYyM5-PZw", 570, "Nick pasa junto al letrero DETECTIVE", "nadie sabe si la agencia de detectives sigue abierta"),
    ],
    "c6": [
        ("7d8Q7m8MR_g", 120, "la bomba vista desde la plataforma", "La bomba que cayó sobre Boston"),
        ("b745uMjSw88", 60, "el cráter en la niebla amarilla", "Es la zona cero"),
        ("olXY9ILcmLo", 680, "Virgil en su cueva", "Ahí se esconde el doctor Virgil"),
        ("pUuCAg7tPI0", 700, "el laboratorio FEV oxidado", "los supermutantes de la Commonwealth salen de ese laboratorio"),
    ],
    "c7": [
        ("B0wSCFBJcSs", 6, "el muelle de Far Harbor en la niebla", "La Isla de Far Harbor está en la costa de Maine"),
        ("qF93O3H_cXU", 60, "DiMA de cerca", "ahí vive DiMA, el hermano de Nick"),
        ("us8Kx7ED_WE", 25, "la capitana Avery", "mató a la capitana Avery, de Far Harbor"),
        ("bfSvn3rODMM", 120, "los quirófanos verdes", "y la cambió por un synth"),
        ("Plgr4QxiIGY", 20, "el vertibird de Xander aterriza", "en el tablero del vertibird del paladín de la Commonwealth"),
        ("xB2R6uDmytg", 15, "la sala de Acadia", "el de Acadia, el refugio de synths de DiMA"),
        ("B0wSCFBJcSs", 40, "la isla en la niebla verde", "En Far Harbor eso no es una crisis"),
    ],
    "c8": [
        ("DIneiOpuS2M", 15, "el parque Nuka-World", "El parque de Nuka-Cola"),
        ("DIneiOpuS2M", 23, "un incursor bebiendo", "cae en manos de saqueadores"),
        ("Y43q_OVHZlk", 200, "Porter Gage en el Fizztop", "Porter Gage junta a tres bandas para gobernarlo"),
        ("S8T0Qd7LnEA", 670, "Mags Black", "o matas a los jefes de las bandas"),
        ("6HwF3H2x6WM", 1020, "el castillo de Kiddie Kingdom", "el parque es una copia de Disneylandia"),
        ("vDclL_cKdxQ", 60, "la cabeza del fundador en su frasco", "con todo y la leyenda de su cabeza congelada"),
        ("DIneiOpuS2M", 33, "el boliche Nuka Rollers", "un juego de feria del parque"),
        ("6HwF3H2x6WM", 100, "la puerta de Nuka-World", "El lugar más alegre del mundo"),
    ],
    "c9": [
        ("UQ_7CpUPBic", 320, "Preston Garvey", "Cuando conoces a Preston Garvey"),
        ("LyNmNgYwyb4", 40, "El Castillo de noche", "recuperas El Castillo"),
        ("G6ep0u7r7LE", 72, "la artillería dispara", "y su artillería"),
        ("6c30ifBwC28", 1530, "el Prydwen al fondo del muelle", "si el Prydwen sigue en el cielo o cae"),
        ("DeOHq6ZxsWE", 470, "Preston con colonos", "otro asentamiento necesita tu ayuda"),
        ("zfmybM8QO60", 60, "el transmisor de Radio Libertad", "Es la melodía de Radio Libertad"),
        ("lwaIDnE4K38", 715, "colonos en El Castillo", "la milicia de los Minutemen sigue"),
    ],
    "subs": [
        ("pHUGyLOut0g", 745, "el medallón del Freedom Trail", "hacen como el Ferrocarril: están aquí, pero escondidas"),
        ("0MSlOl8mwD0", 228, "Deacon en la niebla", "Un botón, y sales de las sombras"),
    ],
    "c10": [
        ("mxzGXMD6n9w", 45, "Liam Binet en el jardín del Instituto", "un científico del Instituto con el nombre clave de Patriot"),
        ("pHUGyLOut0g", 945, "Desdemona", "el Ferrocarril descifró sus mensajes"),
        ("6a9DKTkl2ig", 1125, "el Instituto estalla visto desde el vertibird", "el Ferrocarril vuela el Instituto"),
        ("KiV0S-eHV_Y", 440, "el Prydwen explota", "y también el Prydwen"),
        ("4qo-hPgq7xQ", 60, "Maxson muere", "tienes que matar al Maestre Maxson"),
        ("6bXDohPOnUI", 28, "el Prydwen de noche con reflectores", "hay un Prydwen en el cielo"),
        ("05u9wLG2biU", 325, "el Prydwen ardiendo de noche", "Si ganó el Ferrocarril"),
        ("6a9DKTkl2ig", 1380, "el cuartel del Ferrocarril al atardecer", "en la serie nadie salvó al Ferrocarril"),
    ],
    "c11": [
        ("T5HaWDK1Oqw", 220, "el espejo con la cara por defecto", "Te pasas horas creando tu personaje"),
        ("YjFmaYR5diE", 10, "la silueta con el traje del refugio", "el juego te pone la cara por defecto y el traje del refugio"),
        ("9TyTf-6NkUo", 60, "Shaun afuera", "Y Shaun, el hijo synth, no puede envejecer"),
        ("ochMuiYY1uY", 60, "Padre en su cama", "Padre lo mandó hacer por capricho"),
        ("SO0lKGhklBE", 25, "Shaun en el laboratorio del Instituto", "En el Instituto, quiere ser director cuando crezca"),
        ("9Slv_fLThE8", 15, "Shaun en el Prydwen", "Y en el Prydwen dice algo así"),
        ("eb3SKlKZ58Y", 35, "la cara de Shaun", "tiene la misma cara de niño de diez años"),
        ("kCoTIKifpnw", 20, "el Superviviente y Shaun en la niebla", "la serie no nombra a ninguno de los dos"),
        ("YjFmaYR5diE", 82, "el Superviviente se aleja", "la cara que no elegiste"),
    ],
    "c12": [
        ("wxKlqhMe74I", 10, "Liberty Prime hackeado", "un synth hackea a Liberty Prime"),
        ("wxKlqhMe74I", 47, "el Prydwen explota sobre el aeropuerto", "derriba el Prydwen sobre el aeropuerto"),
        ("dvBvgzMNBbE", 88, "el hongo del Instituto", "En los otros tres finales"),
        ("lwaIDnE4K38", 295, "el reactor del Instituto", "con su propio reactor"),
        ("2nQ8GO8V8bc", 30, "Lucy frente a la pantalla SIGNAL LOST", "en dieciséis episodios de la serie"),
        ("KCPVj1NXTWU", 12, "Lucy despliega la bandera", "cuando Lucy despliega la bandera de la RNC en el aula del Refugio cuatro"),
        ("cXeXwNYU5ec", 80, "el Criolator disparando", "un escudero carga un arma igual al Criolator"),
        ("nI_sPsUI28E", 405, "la explosión de la bomba", "la Mark veintiocho que lanza Liberty Prime"),
        ("TkpH7SKu1jg", 62, "Hank en la consola del botón rojo", "la consola del botón rojo, en la bóveda de Las Vegas"),
        ("pUuCAg7tPI0", 100, "consolas del Instituto", "se parece mucho a las del Instituto"),
    ],
    "c13": [
        ("Cnwa2PWdsEQ", 80, "el dirigible aterriza", "un dirigible aterriza en la base de la Hermandad en San Fernando"),
        ("3YiZfygJDJ0", 72, "el clérigo en su tienda", "nuestra misión viene de los más altos clérigos de la Commonwealth"),
        ("3YiZfygJDJ0", 78, "el papel TARGET", "la del científico y su reliquia"),
        ("Plgr4QxiIGY", 50, "Xander baja de su vertibird", "llega el paladín Xander Harkness, enlace de la Commonwealth"),
        ("L6CMYxmp2Cc", 5, "Xander con la servoarmadura abierta", "le presta a Maximus una servoarmadura de repuesto"),
        ("Nj7ivPkCthA", 100, "el consejo de mayores", "los capítulos que se aliaron contra Boston empiezan a dudar"),
        ("6VxH6gK0udY", 238, "vertibirds y explosión en el desierto", "por miedo a una represalia"),
        ("eX7_Gfj95YU", 60, "los niños necrófagos", "llama bebés abominación a unos niños necrófagos"),
        ("etxxsCftJ1A", 120, "golpes con el supermartillo (relleno dudoso)", "Maximus lo mata con su propio supermartillo"),
        ("mWk7AnyR41E", 40, "el Prydwen llega de día", "Si el Prydwen sigue en el cielo"),
        ("MK8zgi9UiH0", 40, "Maxson en el puente del Prydwen", "y hay un Elder Maxson al frente"),
        ("MK8zgi9UiH0", 150, "Maxson de cerca", "Arthur Maxson nació en dos mil doscientos sesenta y siete"),
        ("Nj7ivPkCthA", 51, "el dirigible en el cielo", "Solo pintó un nombre en un casco"),
    ],
    "mundo": [
        ("ivStn8l6_9w", 54, "el Prydwen desde abajo al atardecer", "la Commonwealth también volvió a la vida"),
        ("dRpy9SYCxuk", 40, "el Superviviente mira el Prydwen", "fue el juego más vendido de la región"),
        ("i8qRasXF2pY", 42, "la tarjeta con Todd Howard", "Todd Howard dijo que Fallout cinco va a existir"),
        ("4XVSp81uDJc", 21, "el cameo de Todd Howard en la serie", "en un mundo donde lo de la serie pasó"),
        ("i8qRasXF2pY", 141, "el logo de la serie", "De la tercera temporada solo hay datos sueltos"),
    ],
    "cierre": [
        ("z1eYyM5-PZw", 310, "Nick en su escritorio", "Nick sigue sin cameo"),
        ("eb3SKlKZ58Y", 210, "la cara de Shaun", "Shaun sigue sin crecer"),
        ("7C-lKLzL2hE", 260, "el Prydwen desde abajo", "manda desde un dirigible con nombre de leyenda"),
        ("aBL0ann5c0w", 1875, "Alduin en vuelo", "los dragones vuelan igual"),
        ("6c30ifBwC28", 2110, "el Prydwen en la niebla dorada", "el futuro siempre lo decide alguien desde el cielo"),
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
