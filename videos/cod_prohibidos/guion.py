# -*- coding: utf-8 -*-
"""GUION de «Los 20 lugares PROHIBIDOS de los Zombies de CoD» (motor SECUENCIA YT, Expediente 141, 29-dic-2026).
Plantilla: videos/cod_perturbadores/. Tema elegido por Claude con datos (§R45/§R79): canales/formula/cronicas_cod.md § 29-dic.
investigacion.md = subagente Opus del 29-dic; comprobado además en el hilo: sombra del osito (wiki), «Login: Teddy» (oída + wiki, ronda 10 de
Nuketown), marines de Verrückt (Dempsey, Banana, Smokey, Gunner; McCain era el espía), alucinaciones por esporas (wiki).
Voz: DAMIÁN de ElevenLabs (BPwS5yO6aXvwg8auqNwS), eleven_v4_turbo, PLANA.
REGLA DE ORO: cada frase nombra algo que SE VE; «Escucha» = la voz calla («post») y suena el audio ORIGINAL (2 citas: p12, p06).
La voz no cita fuentes (R22), no dice «noclip» ni promete «toda la saga»: solo los clásicos. Sin símbolos nazis.
GANCHO (§R77): la celda con la cabeza en ≤ 6 s → «no es lo único» con 3 imágenes → anuncio en UNA frase con adelanto del n.º 20.
Comentarios DENTRO de los puestos y desde el min ~4. META: 1 310 el 29-dic → dos mil.
"""

TITULO = "Los 20 lugares PROHIBIDOS de los Zombies de CoD"   # 47 caracteres
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 84
VOZ = dict(motor="elevenlabs", voice_id="BPwS5yO6aXvwg8auqNwS", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "sigh", "annoy", "frustr"),
           referencia=r"C:\FabricaAnimaciones\canales\voces_prueba\cod_mw4\s0_damian.mp3")
FONETICA = {}
# Nombres alemanes e ingleses con grafía española (heredado de los videos anteriores del canal)
FONETICA.update({"Kino der Toten": "Kíno der Tóten", "Der Riese": "Der Ríse", "Richtofen": "Ríjtofen",
                 "Der Eisendrache": "Der Áisendraje", "Die Rise": "Dai Ráis", "Gorod Krovi": "Górod Krovi",
                 "Verrückt": "Ferrúkt", "Hoggatt": "Hógat", "Avogadro": "Avogadro"})
# 29-dic: revisadas una por una contra lo que oyó Whisper: solo cambian nombres propios (Zetsubou, Verrückt, Avogadro, TranZit, Five),
# números escritos con cifra o la puntuación. Las dudosas de verdad (intro_0, p13_4, p15_3, p19_3) tienen 2.ª toma y `_oye.py`.
TAIL_MAX_POR_FRASE = {"p07_3": 1.1, "p13_4": 1.2}
CER_MAX_POR_FRASE = {"p11_4": .02, "intro_0": .04, "p19_3": .08, "p16_0": .03, "p15_3": .05, "p15_4": .07, "p14_0": .07, "p13_0": .05, "p13_4": .03, "meta1_0": .02,
                     "p07_0": .15, "p06_0": .04, "p06_1": .02, "p03_0": .18, "p03_4": .04, "p02_4": .02, "cierre_0": .34}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={"scene-035": (.14, 0, 0, .14), "scene-105": (0, .05, .05, 0), "scene-108": (0, .05, .05, 0), "scene-109": (.06, .12, .06, 0),
           # (izq, arriba, der, abajo): quita «#N», «noclip» y la garra de otros canales
        "scene-011": (0.2, 0.11, 0, 0.09),
        "scene-001": (0.2, 0.11, 0, 0.09), "scene-004": (0.2, 0.11, 0, 0.09), "scene-012": (0.2, 0.11, 0, 0.09), "scene-013": (0.2, 0.11, 0, 0.09),
        "scene-014": (0.2, 0.11, 0, 0.09), "scene-015": (0.2, 0.11, 0, 0.09), "scene-024": (0.21, 0.12, 0, 0.09), "scene-028": (0.21, 0.12, 0, 0.09), "scene-029": (0.16, 0.09, 0, 0.07),
        "scene-032": (0.16, 0.09, 0, 0.07), "scene-034": (0.16, 0.09, 0, 0.07), "scene-037": (0.165, 0.09, 0, 0.075), "scene-038": (0.165, 0.09, 0, 0.075),
        "scene-040": (0.16, 0.09, 0, 0.07), "scene-042": (0.16, 0.09, 0, 0.07), "scene-043": (0.16, 0.09, 0, 0.07), "scene-046": (0.165, 0.13, 0, 0.035), "scene-047": (0.165, 0.13, 0, 0.035),
        "scene-048": (0.165, 0.13, 0, 0.035), "scene-049": (0.165, 0.13, 0, 0.035), "scene-050": (0, 0.1, 0.18, 0.08), "scene-055": (0.165, 0.13, 0, 0.035), "scene-056": (0.165, 0.13, 0, 0.035),
        "scene-057": (0.165, 0.13, 0, 0.035), "scene-058": (0.165, 0.13, 0, 0.035), "scene-062": (0.165, 0.13, 0, 0.035), "scene-066": (0.16, 0.09, 0, 0.07), "scene-067": (0.16, 0.09, 0, 0.07),
        "scene-085": (0.165, 0.09, 0, 0.075), "scene-087": (0.21, 0.12, 0, 0.09), "scene-092": (0.165, 0.09, 0, 0.075), "scene-093": (0.165, 0.09, 0, 0.075), "scene-094": (0.165, 0.09, 0, 0.075),
        "scene-095": (0.165, 0.09, 0, 0.075), "scene-100": (0.16, 0.09, 0, 0.07), "scene-103": (0.165, 0.09, 0, 0.075), "scene-106": (0.165, 0.09, 0, 0.075),
        "scene-107": (0.165, 0.09, 0, 0.075), "scene-113": (0.165, 0.09, 0, 0.075), "scene-114": (0.165, 0.09, 0, 0.075), "scene-115": (0.165, 0.09, 0, 0.075), "scene-116": (0.165, 0.09, 0, 0.075),
        "scene-120": (0.1, 0.135, 0.285, 0.25), "scene-121": (0.1, 0.135, 0.285, 0.25), "scene-123": (0, 0.06, 0.16, 0.1), "scene-124": (0.1, 0.135, 0.285, 0.25), "scene-125": (0, 0.06, 0.16, 0.1),
        "scene-126": (0.21, 0.12, 0, 0.09), "scene-127": (0.21, 0.12, 0, 0.09), "scene-128": (0.21, 0.12, 0, 0.09), "scene-129": (0.21, 0.12, 0, 0.09), "scene-130": (0.21, 0.12, 0, 0.09),
        "scene-141": (0.2, 0.11, 0, 0.09), "scene-142": (0.2, 0.11, 0, 0.09), "scene-143": (0.2, 0.11, 0, 0.09), "scene-144": (.2, .15, .25, .30), "scene-145": (0.2, 0.11, 0, 0.09),
        "scene-146": (0.2, 0.11, 0, 0.09),
    },
    yt=dict(sufijo="Call of Duty Zombies", min_s=60, max_min=240, alto=1080, evitar_canales=[]),
)

SFX_ELEVEN = {}
TRANSICIONES = [("continua", 0.1)] * 70
LYRIA = None   # OST oficial de Zombies (audio/ost/), nunca Lyria

# Comentarios (≤ 10 días al 31-dic; ninguno usado ni autor citado; `yt repetidos` antes de la voz):
#   p14 @josevillegas352 (aporte, comprobado) · p13 @deathgun1557 (CORRECCIÓN a medias) · p11 @kughar5667 (teoría sin confirmar, dicha como teoría) ·
#   meta1 @wallace9177, @LEKIIBI, @deaththeluis · p09 @JoseSandi-b4m (pista sin comprobar) · p04 @antiflow1148 ·
#   p03 @emmanuelpazsilva3875 (corrección) · p02 @Nikolai_073 (contraburla)
ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[serious] En Mob of the Dead hay una celda con una cabeza en el lavabo. Y nunca pudiste entrar.",
    ]},
    {"id": "intro_b", "frases": [
        "Y no es lo único. Kino der Toten tiene cuartos enteros flotando afuera del teatro. En Gorod Krovi, todas las claves secretas están tiradas en el piso de una torre. Y debajo de la primera puerta de Shadows of Evil hay cuatro gusanos, esperando.",
        "[deadpan] Expediente ciento cuarenta y uno: los veinte lugares prohibidos de los Zombies clásicos, y el veinte estaba detrás de la primera ventana de Five.",
    ]},
    {"id": "p20", "frases": [
        "Número veinte. Los archiveros de Five.",
        "Detrás de la ventana del primer cuarto hay una sala entera, llena de archiveros. Por ahí salían los zombis. Tú nunca entraste.",
        "Cada cajón tiene su etiqueta. Secreto alto. Secreto medio. Y secreto bajo.",
        "El primero existe. Los otros dos se los inventaron.",
        "[deadpan] Alguien escribió un chiste en el Pentágono, lo guardó donde nadie podía leerlo, y se fue a su casa tranquilo.",
    ]},
    {"id": "p19", "frases": [
        "En el diecinueve, los buzones de Nuketown.",
        "Los que alcanzas a ver dicen Woods y Mason, los de la campaña. Pero sigue la calle hacia afuera del mapa, y hay más buzones, con otros nombres: Hoggatt, Hammond, O'Brien, Reno.",
        "Son los que hicieron el juego. Adam Hoggatt es el diseñador que creó Nuketown.",
        "Y dentro de uno de esos buzones flota una palabra enorme, en inglés, que no hemos podido explicar: Wrecks. O sea, chatarra.",
        "[deadpan] Diseñaron el barrio, se pusieron buzón, y luego le tiraron la bomba. Eso es confiar en el seguro.",
    ]},
    {"id": "p18", "frases": [
        "Número dieciocho. Las puertas secretas de Buried.",
        "En la mansión hay un librero que se mueve. Ese lo conoces. Lo que no sabías es que hay otros dos, detrás de las paredes. Y los dos funcionan: te acercas, dan la vuelta, y se deslizan.",
        "Uno está en un cuartito donde se puede caminar. El otro no da a ningún lado: cruzas, y te caes al vacío.",
        "Quizá la mansión iba a ser más grande. Nadie lo ha confirmado.",
        "[deadpan] Una puerta tan secreta, que no le avisaron ni al que hizo el cuarto.",
    ]},
    {"id": "p17", "frases": [
        "En el diecisiete, los cuartos que rodean Kino der Toten.",
        "Cuando usabas el teletransporte del teatro, aparecías unos segundos en un quirófano. O en un dormitorio rojo, con un oso gigante. O junto a un cohete.",
        "No eran visiones. Son cuartos de verdad, y están todos ahí, al mismo tiempo, sueltos en la nada, alrededor del teatro.",
        "Y el túnel morado del viaje son cuatro cajas negras, una por jugador, con la animación siempre encendida. A una le falta el techo.",
        "[deadpan] El viaje en el tiempo más famoso de los Zombies te llevaba… al estacionamiento.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. El cuarto gemelo de Der Eisendrache.",
        "En un paso del Easter egg, el cuarto del teletransporte se pone en blanco y negro. Parece un filtro.",
        "No es un filtro. Es otro cuarto. Copiaron el original completo, le quitaron el color, y lo pusieron justo al lado.",
        "Y más lejos, bajo la montaña que está detrás de la iglesia, está escondida la arena del jefe final: una cúpula, metida en una caja negra. Adentro ya está nevando. Aunque no haya nadie.",
        "[deadpan] Se fueron, y dejaron la nieve prendida.",
    ]},
    {"id": "p15", "frases": [
        "En el quince, el cielo de Nuketown.",
        "En ese mapa, las máquinas de ventajas caen del cielo, una cada tantas rondas. Pero ¿dónde estaban antes de caer?",
        "Ahí arriba. Todas, flotando, junto al Pack-a-Punch, esperando su turno.",
        "Cuando le toca a una, desaparece de su lugar, aparece en medio de la explosión nuclear, y se deja caer.",
        "[deadpan] Tú, rezando para que cayera Juggernog. Y Juggernog, allá arriba, viéndote rezar.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. El jefe de Zetsubou No Shima.",
        "Bajo el búnker hay una arena que solo se abre al final del Easter egg. Pero si alguien atraviesa las paredes y baja antes de tiempo, el jefe ya está ahí. Moviéndose. Solo.",
        "No le puedes hacer nada, porque todavía no es su turno. Pero el cuarto sabe que entraste. Y empiezan a llegar los zombis.",
        "Villegas nos contó que en esta isla, si respiras demasiadas esporas, empiezas a ver sangre en las paredes. Es cierto: el gas te hace alucinar, y hasta le pusieron sonidos de susto. [deadpan] Gracias, Villegas. Yo pensaba que era la ronda treinta.",
    ]},
    {"id": "p13", "frases": [
        "En el trece, el arsenal de Verrückt.",
        "Debajo del patio, en la oscuridad, flotan en fila las ametralladoras del mapa: la BAR, la Browning, la FG42, la MG42.",
        "Y bajo la fuente, otra más, montada sobre un bloque negro. Es lo que queda de una torreta automática que cortaron antes de salir. La idea volvió después, en Kino.",
        "[deadpan] Tú, arriba, pagando novecientos cincuenta puntos por un osito. Y el arsenal, gratis, bajo tus botas.",
        "Death Gun nos corrige a los marines de este mapa. Dice que los otros dos eran Dempsey y McCain. Dempsey, sí. McCain era el espía al que iban a rescatar; el cuarto se llamaba Gunner. [deadpan] Media corrección, Death Gun. Te debemos media medalla.",
    ]},
    {"id": "p12", "post": 9.0, "frases": [
        "Número doce. El osito de Der Riese.",
        "Desde una de las barreras se ve en la pared la sombra de un osito. Parece pintada. No lo es. A la vuelta, donde salen los zombis, hay un osito de verdad, con un cuchillo, flotando delante de una luz.",
        "Y hay un cuarto cerrado que solo se mira por una ventanita. Del techo cuelgan las piernas de un soldado. Y en la pared, a mano, alguien escribió que Teddy es un mentiroso. Cuatro palabras, y nada más.",
        "Guarda esa frase. Porque años después, en la radio de Nuketown, se oye a Richtofen entrando a una computadora. Escucha su contraseña.",
    ]},
    {"id": "p12b", "frases": [
        "Usuario: Teddy. Contraseña: es un mentiroso. Y dice que por eso nadie la va a adivinar.",
        "[deadpan] El hombre que tomó el control de los zombis tenía la contraseña escrita en la pared. Como cualquier oficina.",
    ]},
    {"id": "p11", "frases": [
        "En el once, los gusanos de Shadows of Evil.",
        "Debajo de la primera puerta que abres están guardadas las piezas del Easter egg. Entre ellas, los cuatro gusanos que te cuestan cuatro rituales. Desde el primer segundo.",
        "Se pueden recoger sin hacer ninguno, y tu personaje hasta les habla. Pero al llevarlos al lugar sagrado, el juego contesta: todavía no es la hora.",
        "[deadpan] Cuatro rituales, cuatro sacrificios. Y estaban debajo de la puerta, como la llave de la casa.",
        "Kughar ya tiene sospechoso para la cara que te asusta en Alcatraz: Nero, el mago de Shadows of Evil. No está confirmado, y lo dice él mismo. [deadpan] Una teoría de internet, que avisa que es teoría. Ese sí es un misterio.",
    ]},
    {"id": "meta1", "frases": [
        "Wallace fue el suscriptor número mil, y calcula cien mil para el año que viene. Lekiibi llegó apenas veintitrés lugares después. Hoy ya somos más de mil trescientos.",
        "Luis insiste en que este canal debería llamarse Expediente ciento quince. [deadpan] Luis, el ciento quince infecta todo lo que toca. Aquí nada más pedimos que te suscribas.",
        "La meta: dos mil. Si llegas hoy, deja tu número abajo.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. La Tierra de Moon.",
        "El Área cincuenta y uno y la base lunar están en el mismo mapa, una al lado de la otra. Si pudieras volar, llegarías de la Tierra a la Luna sin teletransporte, y sin que cambiara la gravedad.",
        "¿Y ese planeta que ves en el cielo? Tampoco es parte del fondo. Es un objeto, y se puede llegar hasta él. Tardas muchísimo. Y cuando por fin lo tocas, lo atraviesas.",
        "Es una imagen. Plana. Colgada en la nada.",
        "[deadpan] La Tierra es plana. Pero solo si vives en la Luna.",
    ]},
    {"id": "p09", "frases": [
        "En el nueve, el piso que falta en Die Rise.",
        "Empiezas en lo alto de un rascacielos. Y el elevador del principio puede bajar un piso más de los que tú conoces.",
        "Ahí abajo no hay luz, ni un solo mueble. Pero hay paredes. No se ven: chocas con ellas. Un pasillo aquí. Un cuarto allá. Un piso entero, invisible.",
        "Y en otro edificio hay otro piso escondido, con alfombra, con parada de elevador, y con un pasillo que termina en el aire.",
        "Sandi nos manda a buscar unas botellas escondidas dentro de esos elevadores. No las encontramos en ningún registro. Si alguien las ha visto, que lo diga abajo. [deadpan] Yo a ese elevador no me subo a comprobarlo.",
    ]},
    {"id": "p08", "frases": [
        "Número ocho. Lo que esconde Town.",
        "Town es un mapa chiquito: una calle, un bar, un banco, y lava. Pero si sales de ahí, y sigues caminando, TranZit todavía existe. Entero.",
        "La cafetería está en su sitio. La puerta todavía se compra, por setecientos cincuenta puntos. Y adentro hay una caja misteriosa, descompuesta.",
        "La central eléctrica está llena de bloques negros. Son los muebles que el juego apagó. Ya no se ven, pero todavía te tropiezas con ellos.",
        "[deadpan] Te dieron un pueblo. Y detrás venía escondido el estado completo.",
    ]},
    {"id": "p07", "frases": [
        "En el siete, la casa del doctor Monty.",
        "Revelations empieza junto a una casa donde no te dejan entrar. Y adentro hay de todo: sótano, planta baja, segundo piso.",
        "La hicieron para la escena de introducción. Pero hay cuartos que no salen ni ahí.",
        "El de Samantha sí se visita, con un paso secreto. Los demás están vacíos. Y uno quedó a medio terminar: quizá, el del propio Monty.",
        "[deadpan] El hombre que controla el universo. Y no ha terminado de amueblar.",
    ]},
    {"id": "p06", "post": 8.0, "frases": [
        "Número seis. El prisionero de TranZit.",
        "Todos creímos que Avogadro aparecía al encender la energía. No aparece. Ya estaba ahí.",
        "Está encerrado en el núcleo de la central desde el primer segundo de la partida, repitiendo el mismo movimiento, una y otra vez. El de cuando lo sueltan.",
        "Si alguien cruza la pared y lo acuchilla, recibe la descarga. A él no le pasa nada. Escucha cómo suena lo que hay ahí adentro.",
    ]},
    {"id": "p06b", "frases": [
        "Cada vez que llegaste a esa central, eso ya estaba detrás del cristal, practicando su salida.",
        "[deadpan] Y tú, preocupado por encontrar la palanca.",
    ]},
    {"id": "p05", "frases": [
        "En el cinco, las cabezas de los gigantes de Origins.",
        "Te subes por el pie del robot, y apareces en su cabeza. Eso nos hicieron creer.",
        "La cabeza del robot está vacía. Tú estás en otro lado: en un cuarto escondido bajo una montaña, fuera del mapa. Son tres, uno junto al otro: Freya, Thor y Odín.",
        "Y cuando el gigante sale del mapa, no se detiene. Se va hundiendo en la tierra, paso a paso, como si bajara una escalera, hasta desaparecer.",
        "[deadpan] El arma más grande de la guerra. Y se retira por la escalera de servicio.",
    ]},
    {"id": "p04", "frases": [
        "Número cuatro. La torre de Gorod Krovi.",
        "Este mapa está lleno de mensajes en clave, escondidos por todo Stalingrado. Y todos estaban en un solo cuarto.",
        "En el fondo de la torre del reloj, tirados en el piso: una hoja rota en pedazos, una página de puros códigos, puntos como de braille, y una máquina de escribir.",
        "El mapa salió en julio de dos mil dieciséis. Esa misma semana, alguien cruzó la pared, miró hacia abajo, y los encontró juntos.",
        "Antiflow nos agradece la importancia que le damos a los detalles más pequeños. [deadpan] Antiflow, hay gente que leyó un papel roto en el fondo de una torre cerrada. Nosotros somos los normales.",
    ]},
    {"id": "p03", "frases": [
        "En el tres, el cuarto tapiado de Five.",
        "En una pared del Pentágono cuelga un retrato de Richtofen. Lo que nadie te dijo es lo que hay detrás de esa pared.",
        "Un cuarto terminado. Con sillas. Con un periódico sobre la mesa. Con una ventana, para que entraran los zombis. Y con otro retrato, que no mira a nadie: el de Tank Dempsey.",
        "Lo terminaron, le pusieron una puerta encima, y lo cerraron para siempre.",
        "Emmanuel nos recordó que Dempsey era uno de los marines de Verrückt, al que capturaron para experimentar con él. [deadpan] Primero le borran la memoria. Luego le tapian el retrato. Alguien tenía algo personal contra ese hombre.",
    ]},
    {"id": "p02", "frases": [
        "Número dos. El que flota afuera de Kino.",
        "En la versión de Black Ops 3, el teatro tiene una puerta que da a una pared lisa. Y del otro lado, en un hueco, hay alguien.",
        "Un zombi. Sin cabeza. Con los brazos abiertos, suspendido en el aire. No camina. No ataca. No forma parte de nada que hayas visto.",
        "Nadie ha explicado qué hace ahí.",
        "Nikolai dice que lo del proyector de Kino no era ningún misterio: que son restos de producción, y ya. [deadpan] Muy bien, Nikolai. Entra tú, y dile en la cara que es un resto. Bueno. En la cara no.",
    ]},
    {"id": "p01", "frases": [
        "Y el número uno. Las celdas que nadie abre.",
        "En Mob of the Dead, casi todas las celdas que quedan fuera de tu alcance están vacías. Casi todas.",
        "Unas pocas, no. Alguien les puso velas, y cráneos en los estantes. Sangre en las paredes. Pedazos de cuerpo. Y en el lavabo, una cabeza.",
        "Si le quitas las sombras al juego, los ojos le siguen brillando. En rojo.",
        "No hay llave. No hay paso secreto. No hay premio. Nadie iba a entrar ahí jamás. Y aun así, alguien se sentó a decorar la escena de un crimen, gota por gota.",
        "[serious] Los cuatro presos de este mapa viven la misma noche, una y otra vez. Así que quizá la pregunta no es por qué no te dejaron entrar. Es a quién no dejaron salir.",
    ]},
    {"id": "cierre", "post": 1.5, "frases": [
        "A estos lugares les pusieron una pared. A los secretos de este otro expediente, nadie ha podido ponerles una explicación. Y si te suscribes, deja tu número abajo: vamos por los dos mil.",
        "[short pause] Expediente cerrado. Retírate, soldado.",
    ]},
]
