# -*- coding: utf-8 -*-
"""GUION de «Los 20 misterios de los Zombies que NADIE ha resuelto» (motor SECUENCIA YT, Expediente 141, 17-dic-2026).
Plantilla: videos/cod_mitos_zombies/ (misma fórmula). Tema elegido por Claude con datos (§R45/§R79): fórmula del 17-dic,
tema 1 condicionado a ≥ 20 candidatos limpios con fuente → ALCANZA (26 limpios; investigacion.md, subagente Opus 17-dic).
UNA variable contra MITOS: el ángulo («lo que recuerdas mal» → «lo que NADIE ha resuelto»).
Voz: DAMIÁN de ElevenLabs (BPwS5yO6aXvwg8auqNwS), eleven_v4_turbo, PLANA.
REGLA DE ORO: cada frase nombra algo que SE VE; si la voz manda escuchar algo, se OYE («post» = la voz calla y suena la cita).
La voz no cita fuentes (R22) ni nombra youtubers. Personas reales: ninguna en pantalla (AJ y el de Sledgehammer solo se nombran
por su papel). Nada de niños (gemelas de BO7, Samantha niña, llantos de bebé de Kino: fuera), sin símbolos nazis (Kino, Der
Riese, Final Reich, Der Eisendrache: solo cuadros limpios).
Orden reajustado por Claude sobre el del investigador: fuera n.º 19 (radio de Venus, BAJA y poco visual) y n.º 13 (estandartes de
IX, BAJA); entran la máquina de Pruebas de Cold War (cifrado sin confirmar, clip limpio) y la estantería rota (Lemponaut) y los
locutores ocultos de Revelations (CZHQ); la fuente del león (sin clip) queda de suplente. Juegos repartidos (Final Reich ×3).
META DEL CANAL: suscriptores para monetizar (532 el 17-dic) → meta con cifra a la MITAD (meta1) y al CIERRE, sin anunciar pausa.
"""

TITULO = "Los 20 misterios de los Zombies que NADIE ha resuelto"   # 53 caracteres
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="BPwS5yO6aXvwg8auqNwS", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "sigh", "annoy", "frustr"),
           referencia=r"C:\FabricaAnimaciones\canales\voces_prueba\cod_mw4\s0_damian.mp3")
FONETICA = {}
# Nombres alemanes con sonido alemán (heredado de MITOS; se aplica en silencio)
FONETICA.update({"Kino der Toten": "Kíno der Tóten", "Der Eisendrache": "Der Áisendraje", "Totenreich": "Tótenraij",
                 "Mittelburg": "Mítelburg", "Kronorium": "Kronórium"})
CER_MAX_POR_FRASE = {k: 0.08 for k in ("intro_2", "p20_0", "p19_1", "p16_3", "p15_1", "p10_1", "p09_1", "gracias2_0", "p08_0",
                                         "p06_1", "p06_3", "gracias3_1", "p05_2", "p04_1", "p04_2", "gracias4_1")}   # cifras en dígitos, nombres (barF0G, MxReMex, Kronorium): la voz los dice bien
TAIL_MAX_POR_FRASE = {}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    # sonidos que nombra la voz (§R17): se rellenan tras `beats` (p03 susurros y p02 canto de la grieta, WqIxO8-dzhg)
    ambiente_por={"scene-082": 0.9, "scene-086": 0.9},   # susurros tras la puerta de Kino (p03) y canto de la grieta de Moon (p02)
    # (izq, arriba, der, abajo): se rellena tras revisar las hojas de medios (logo CZHQ en 7zqecIZDYqs: (0, 0, .12, .14))
    recorte_por={
        # hojas medios_01-05 revisadas 17-dic
        "scene-019": (0, .19, .16, 0), "scene-052": (0, .19, .16, 0),   # logo COD ZOMBIES HQ arriba a la derecha
        "scene-023": (0, .10, 0, 0), "scene-024": (0, .10, 0, 0), "scene-025": (0, .10, 0, 0),   # barra de arriba de oZ9OALvmtR8
        "scene-041": (0, .125, 0, .125), "scene-044": (0, .125, 0, .125),   # franjas negras del video (detectores 17-dic, 24 %)
        "scene-061": (0, .06, 0, 0),   # barra «FPS / LATENCY» del streamer arriba (OCR 17-dic)
    },
    yt=dict(sufijo="Call of Duty Zombies", min_s=60, max_min=240, alto=1080, evitar_canales=[]),
)

SFX_ELEVEN = {}
TRANSICIONES = [("continua", 0.1)] * 70
LYRIA = None   # OST oficial de Zombies (audio/ost/), nunca Lyria

# Comentarios (≤ 10 días al 18-dic, ninguno usado; `yt repetidos` antes de la voz; ids en ESTADO.md):
#   @diegolupercio393 (gracias1) · @barF0G (gracias2) · @xJavole 441 + @eltrapitouwu5424 501 + @ivanr4778 520 (meta1) ·
#   @elspiterman-l3j (gracias3) · @MxReMex (gracias4) · @AshleyVT92 (cierre: su jefe secreto de Kino, sin prueba = el «misterio 21»).
#   Críticas reales: 0 en la ventana (solo «AI slop» = voz IA, va al usuario) → ninguna contraburla (§R18 5-dic: se ponen menos).
ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[serious] En Origins caminan tres robots gigantes. Pero fuera del mapa, entre la niebla, hay un cuarto. Tirado en el suelo.",
        "Nadie sabe quién lo derribó.",
        "Una pantalla que marca ochocientos cuarenta y siete punto cero uno. Un dibujo que pregunta: ¿quién demonios eres? Y una ciudad entera en blanco y negro, que nadie sabe devolver al color.",
    ]},
    {"id": "intro_b", "frases": [
        "En septiembre de dos mil veintiséis cayeron los últimos cifrados confirmados de los Zombies. El de The Giant llevaba tres mil novecientos cincuenta y ocho días sin romperse.",
        "[deadpan] Así que ya no queda nada por resolver. Error. Expediente ciento cuarenta y uno: veinte misterios que siguen ahí, en el juego, a la vista. Y que NADIE ha resuelto.",
    ]},
    {"id": "p20", "frases": [
        "Número veinte. El zombi verde de Black Ops 7.",
        "En algunas rondas especiales, un zombi que estaba dormido, o comiendo, despierta envuelto en un brillo y un humo verdes. Y empieza a correr un temporizador de treinta segundos.",
        "Lo han matado con todo tipo de armas. Lo han perseguido por el mapa. Lo han dejado vivir hasta el final. Cuando el reloj llega a cero, no pasa nada.",
        "[deadpan] Treyarch no lo ha explicado. El zombi, tampoco.",
    ]},
    {"id": "p19", "frases": [
        "En el diecinueve, las pantallas de Five.",
        "En la sala de guerra del Pentágono, si apagas a la fuerza la luz del mapa, las pantallas rojas muestran una cifra: ochocientos cuarenta y siete punto cero uno.",
        "Se ha probado como coordenada, como fecha y como frecuencia de radio. Ninguna encaja.",
        "[deadpan] Dieciséis años después, es el número más visto, y menos entendido, del Pentágono.",
    ]},
    {"id": "p18", "frases": [
        "Número dieciocho. El panel vacío de The Final Reich.",
        "En los Zombies de la Segunda Guerra Mundial, las piezas del arma Tesla se esconden detrás de paneles en las paredes de Mittelburg. En la plaza del pueblo hay uno igual. Y no tiene nada.",
        "Un jugador le preguntó a un desarrollador si ese panel escondía algo. Contestó que no le iba a arruinar el hallazgo a la comunidad.",
        "[deadpan] Nueve años después, el hallazgo sigue sin arruinarse.",
    ]},
    {"id": "p17", "frases": [
        "En el diecisiete, la película que nadie ha podido proyectar.",
        "En el último mapa de Black Ops 3, Revelations, flota un pedazo del viejo Kino der Toten. Su proyector y su pantalla tienen animación y efectos preparados en los archivos del juego.",
        "Pero justo delante del proyector, dos árboles tapan el haz de luz. Y nadie ha encontrado lo que lo enciende.",
        "[deadpan] Treyarch construyó un cine, y le plantó un bosque enfrente.",
    ]},
    {"id": "gracias1", "frases": [
        "Diego llegó al canal por casualidad, y dice que se quedó enganchado por la voz seductora del locutor.",
        "[deadpan] Gracias, Diego. Haré como que no me sonrojé. Los locutores no se sonrojan.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. La moneda de Blood of the Dead.",
        "En Black Ops 4, dentro de la máquina Brew de Blood of the Dead, hay una moneda. La misma máquina sale en Classified, y ahí no hay moneda.",
        "Además, en la pasarela salen entre ocho y diez brazos que se pueden golpear. Un probador del juego llegó a confirmar que había una misión secundaria.",
        "Nadie ha hecho que la moneda sirva para algo, ni ha dado con el orden de los brazos. [deadpan] Una moneda en una prisión, y nadie sabe en qué gastarla.",
    ]},
    {"id": "p15", "frases": [
        "En el quince, el blanco y negro de Shadows of Evil.",
        "Detrás del ring de boxeo de Morg City hay una pared con fotos de boxeadores. Le disparas a una, la recoges del suelo, y la ciudad entera se vuelve en blanco y negro.",
        "Los textos del juego hablan de una forma de quitarlo. En nueve años, nadie la ha encontrado.",
        "[deadpan] Shadows of Evil ya era cine negro. Ahora es cine negro para siempre.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. La máquina de Pruebas de Cold War.",
        "En Black Ops Cold War, la máquina de Pruebas va pasando por una serie de pantallas. Y una parte de la comunidad cree que, entre ellas, hay un cifrado.",
        "Pero nadie ha podido confirmar ni siquiera eso. Si es un cifrado, es el último que queda en los Zombies. Si no lo es, es una pantalla de carga muy sospechosa.",
        "[deadpan] El primer misterio de la lista en el que no se sabe ni cuál es la pregunta.",
    ]},
    {"id": "p13", "frases": [
        "En el trece, los dos secretos del desarrollador.",
        "Un desarrollador de los Zombies de Infinite Warfare contó que escondió dos Easter eggs que nadie ha encontrado. Uno en el mapa ochentero del campamento en el bosque, y otro en el de la bestia del más allá.",
        "Dijo que eran cortos, de uno o dos pasos, y caprichosos. El mensaje donde lo contó ya no existe.",
        "[deadpan] La comunidad ha resuelto Easter eggs de veinte pasos. Estos tienen dos. Y siguen ganando.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. La estantería rota.",
        "En Town, de Black Ops 2, hay una estantería rota. Si cuentas cuántas veces aparece en un mapa tan pequeño, son diez.",
        "Y la misma estantería, rota igual, sale en los juegos de Zombies de Treyarch desde World at War, en dos mil ocho, hasta Black Ops 4, en dos mil dieciocho.",
        "[deadpan] Diez años con el mismo mueble roto. O es pereza, o es una firma. Treyarch nunca lo aclaró.",
    ]},
    {"id": "p11", "frases": [
        "En el once, las armas que están en el juego, y que nadie puede tener.",
        "En los archivos de los Zombies de la Segunda Guerra Mundial hay una Tesla mejorada, con el nombre de ACAC, y una versión más potente de la Bloodthirst. Ninguna de las dos se puede conseguir.",
        "Y en la mesa del Tesla, de todas sus luces, la del arma base es la única que está apagada.",
        "[deadpan] Nueve años de jugadores mirando un foco apagado. Ni así se enciende.",
    ]},
    {"id": "meta1", "frases": [
        "Javole se suscribió, y fue el número cuatrocientos cuarenta y uno. Trapito fue el quinientos uno, el día que, según él, el algoritmo le sonrió. E Iván, el quinientos veinte.",
        "[deadpan] El algoritmo no sonríe, Trapito. Pero hoy el expediente va por quinientos treinta y dos. Para monetizar hacen falta mil: faltan unos cuatrocientos setenta. Ese misterio, sí lo podemos resolver.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. El castillo que sobra.",
        "Todos los Easter eggs oficiales de Der Eisendrache están resueltos. Y aun así, el castillo está lleno de pistas que no llevan a ninguna parte.",
        "Tres espadas y una ballesta, con números romanos del uno al tres. Cabezas de ciervo en la biblioteca, y una de ellas es una calavera. Cuervos que miran a la izquierda y a la derecha. Y números del uno al cuatro en el reloj de la torre.",
        "[deadpan] O es un acertijo que nadie ha visto, o es la decoración más sospechosa de Black Ops 3.",
    ]},
    {"id": "p09", "frases": [
        "En el nueve, los locutores ocultos de Revelations.",
        "Cada vez que sale un potenciador, una voz lo anuncia. En los archivos de Revelations hay dos voces más, grabadas para anunciarlos: la del doctor Monty, y la del Hombre Sombra.",
        "Están terminadas. Y nada en el mapa las activa.",
        "[deadpan] Dos locutores con contrato, y sin turno.",
    ]},
    {"id": "gracias2", "frases": [
        "barF0G dice que los videos son adictivos, que se suscribió para apoyar, y que el canal se vería mejor si se llamara Expediente ciento quince.",
        "[deadpan] Lo pensamos. Pero el ciento quince vuelve loco a quien lo toca. El ciento cuarenta y uno, solo a quien lo edita.",
    ]},
    {"id": "p08", "frases": [
        "Número ocho. La torre del reloj de Mittelburg.",
        "En lo alto de la torre hay cuatro bobinas Tesla. En el pueblo, cuatro casas con una teja de cobre cada una. Y tres candelabros: en la juguetería, en la torre y en el pararrayos.",
        "Nada de eso se enciende. Un responsable de Sledgehammer llegó a hablar de una posible versión del director, con lo que se cortó del mapa. Nunca salió.",
        "[deadpan] Los Zombies de la Segunda Guerra Mundial nunca tuvieron un gran Easter egg final. Las bobinas siguen esperando la corriente.",
    ]},
    {"id": "p07", "frases": [
        "En el siete, la mujer de ceniza.",
        "Durante el Easter egg de Paradox Junction, el mapa de Black Ops 7, una figura de mujer, de rodillas y hecha de ceniza, guarda la tiza mágica. Al acercarte, se deshace. Sin un solo sonido.",
        "La teoría más popular dice que era lo que quedaba de Samantha Maxis. Pero nadie la nombra en el juego, ni en la intel.",
        "[deadpan] Treyarch no dice quién era. Y ella, ya no puede.",
    ]},
    {"id": "p06", "frases": [
        "Número seis. Los dibujos de la Comadreja.",
        "Albert Arlington, la Comadreja, dibujaba. En su celda de Blood of the Dead hay un retrato de Richtofen, el de los Ultimis, con una frase en inglés que pregunta: ¿quién demonios eres?",
        "En su historia, nunca lo había visto. Y ya en Mob of the Dead nombraba a Nikolai, sin conocerlo.",
        "[deadpan] Ni el Kronorium sabe cuándo los conoció. La Comadreja, sí. Y no lo cuenta.",
    ]},
    {"id": "gracias3", "frases": [
        "Spiterman cuenta que él y su hermano llegaron a la ronda cuarenta de Black Ops 3, a punto del ritual final, y el juego se reinició solo. A un amigo de su hermano le pasó lo mismo, y lo grabó. Pero el video se le borró.",
        "[deadpan] Spiterman, bienvenido a los misterios sin resolver: la única prueba siempre se borra.",
    ]},
    {"id": "p05", "frases": [
        "En el cinco, Arthur, el gigante de Buried.",
        "En Buried vive un gigante, Arthur, que obedece a quien le da caramelos. Puede cambiar un potenciador por otro, convertir un Max Ammo en un Insta-Kill, y hacer que la caja misteriosa vuelva a girar.",
        "El Kronorium, la historia oficial de los Zombies, solo dice de él que fue sirviente de un rey.",
        "[deadpan] De dónde salió, y cómo le hace trampa a la caja, nadie lo sabe. Con caramelos, por lo visto, basta.",
    ]},
    {"id": "p04", "frases": [
        "Número cuatro. Los soldados muertos de Shangri-La.",
        "En el templo de Shangri-La hay cadáveres de soldados del Grupo novecientos treinta y cinco. Una mina de Elemento ciento quince. Cápsulas de zombis, como las de Kino. Y una caja con escritura asiática.",
        "El Kronorium no dice ni una palabra de qué hizo el Grupo novecientos treinta y cinco en ese templo.",
        "[deadpan] Una expedición entera muerta en la selva, y ni un informe. Para ser científicos, documentaban fatal.",
    ]},
    {"id": "gracias4", "frases": [
        "MxReMex recuerda que en Verrückt mucha gente se asustaba con los sonidos de las cabinas donde guardaban los cuerpos.",
        "[deadpan] Es un manicomio, MxReMex. Lo raro sería que las cabinas estuvieran calladas.",
    ]},
    {"id": "p03", "post": 5.0, "frases": [
        "En el tres, lo que hay detrás de la puerta de Kino.",
        "Solo en la versión de Zombies Chronicles, si te acercas a una puerta marrón del teatro, se oye a alguien al otro lado. Mueve cosas. Y susurra. Escucha.",
    ]},
    {"id": "p03b", "frases": [
        "La teoría más popular dice que es otro Maxis. Nadie lo ha confirmado. Y la puerta no se abre.",
        "[deadpan] En el teatro más famoso de los Zombies, el que más trabaja es el único que no sale en pantalla.",
    ]},
    {"id": "p02", "post": 5.0, "frases": [
        "Número dos. El canto de la Luna.",
        "Junto a la grieta del exterior de Moon se oye un sonido grave, y largo. Como el canto de una ballena. Escucha.",
    ]},
    {"id": "p02b", "frases": [
        "En el vacío no debería oírse nada. Y ese sonido no estaba en el Moon original de dos mil once: apareció en la versión de Zombies Chronicles.",
        "La teoría más popular habla de un Apoticón. Treyarch nunca lo explicó. [deadpan] En el espacio nadie puede oírte gritar. Cantar, por lo visto, sí.",
    ]},
    {"id": "p01", "frases": [
        "Y el número uno. El cuarto robot de Origins.",
        "Origins tiene tres robots gigantes en marcha: Freya, Odin y Thor. Pero fuera del mapa, a la derecha del camino de Thor, entre la niebla, hay un cuarto. Derribado.",
        "Según los planes del Grupo novecientos treinta y cinco, eran cuatro: Odin, Freya, Thor, y Tyr. Y Tyr reaparece, años después, en Black Ops 7, en el mapa de Totenreich.",
        "Pero ningún mapa, ninguna intel, ni el Kronorium, dice quién tiró al cuarto robot de Origins, ni cuál de los cuatro es. [deadpan] Un robot gigante en el suelo, y nadie pregunta quién lo empujó. Nosotros, sí.",
    ]},
    {"id": "cierre", "post": 1.5, "frases": [
        "Expediente abierto. Veinte misterios, y ninguna respuesta. Ashley jura que en Kino había un jefe secreto, si disparabas a las cajas eléctricas en cierto orden. Si alguien tiene la prueba, ese es el misterio veintiuno.",
        "Del cuatrocientos cuarenta y uno al quinientos treinta y dos en cuatro días. Para monetizar el expediente faltan unos cuatrocientos setenta. Si te suscribes, deja tu número en los comentarios: los mejores salen en el siguiente.",
        "Y si quieres más, aquí tienes los veinte efectos Mandela de los Zombies. [short pause] Retírate, soldado.",
    ]},
]
