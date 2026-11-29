# -*- coding: utf-8 -*-
"""GUION de «Las 20 cosas ELIMINADAS de los Zombies de Call of Duty» (motor SECUENCIA YT, Expediente 141, 29-nov-2026).
Plantilla: videos/cod_protagonistas/ y videos/cod_mandela_zombies/ (misma fórmula; eje Zombies × secretos DE VERDAD, R46).
Investigación: investigacion.md (subagente, wiki de CoD por su API + código + Reddit arctic-shift + hojas de cuadros, 29-nov).
Voz: DAMIÁN de ElevenLabs (BPwS5yO6aXvwg8auqNwS), eleven_v4_turbo, PLANA (queja justa de un espectador en cod_mandela2: nada de voz «frustrada»).
REGLA DE ORO: cada frase nombra algo que SE VE; si la voz nombra un sonido, se OYE («post» = la voz calla y suena la cita).
La voz no cita fuentes (R22): los datos van a secas; las fuentes, en la descripción.
Personas reales: Blundell (p03) solo AUDIO; Zielinski (making-of de TranZit) fuera de cuadro; JFK/Nixon/Monty/Romero = modelos del juego.
"""

TITULO = "Las 20 cosas ELIMINADAS de los Zombies de Call of Duty"   # 54 caracteres (29-nov)
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="BPwS5yO6aXvwg8auqNwS", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "sigh", "annoy", "frustr"),
           referencia=r"C:\FabricaAnimaciones\canales\voces_prueba\cod_mw4\s0_damian.mp3")
FONETICA = {}
# Nombres alemanes con sonido alemán, no francés (crítica de un espectador en cod_mandela2; no se vuelve a enseñar ni a mencionar)
FONETICA.update({"Nacht der Untoten": "Najt der Úntoten", "Kino der Toten": "Kíno der Tóten", "Verrückt": "Ferrúkt",
                 "Der Riese": "Der Ríse", "Der Eisendrache": "Der Áisendraje", "Wunderwaffe": "Vúnderváfe",
                 "Der Wunderfizz": "Der Vúnderfiz"})
# Whisper escribe distinto los nombres (Ferruct, Sabretooth 360, Jason por Yeison, Transit, abogadro, Shinonuma…; hyp en voz/eval.json, 29-nov)
# y estas frases acaban hablando hasta el final (palabra final completa en la hyp): umbrales por frase
_NOMBRES = """intro_1 p20_0 p20_1 p20_3 p19_0 p19_1 p18_0 p16_0 p16_2 crit1_0 crit1_1 crit1_2 p13_1 p12_1 p09_0 p09_2 p07_1 p07_3 p05_1 p05_2 p04_2 p02_2 p01b_0""".split()
CER_MAX_POR_FRASE = {k: 0.08 for k in _NOMBRES}
CER_MAX_POR_FRASE["p18_2"] = 0.15
TAIL_MAX_POR_FRASE = {k: 1.1 for k in _NOMBRES + ["p15_2"]}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    # (izq, arriba, der, abajo): quita logos, números de listas ajenas, webcams y subtítulos de las esquinas (hojas 29-nov)
    recorte_por={
        "scene-013": (.12, .10, 0, 0),                                   # rótulo arriba a la izquierda
        "scene-016": (0, .08, .10, 0),                                   # logo del mod arriba a la derecha
        "scene-023": (.03, .07, .03, .07), "scene-024": (.03, .07, .03, .07), "scene-026": (.03, .07, .03, .07),   # barra de tareas
        "scene-030": (0, .14, .16, 0), "scene-031": (0, .14, .16, 0),    # logo COD ZOMBIES HQ
        "scene-042": (.08, .17, .08, 0), "scene-043": (.08, .17, .08, 0),   # subtítulos en inglés arriba
        "scene-060": (.21, .26, 0, 0), "scene-061": (.21, .26, 0, 0), "scene-062": (.21, .26, 0, 0), "scene-063": (.21, .26, 0, 0),  # «#3»
        "scene-057": (.10, .15, .035, .08),                              # número «3» + marco turquesa difuminado + borde negro
        "scene-065": (.10, .17, 0, 0), "scene-075": (.10, .17, 0, 0),   # número de lista ajena (29-nov: .06/.10 dejaba un trozo)
        "scene-083": (.10, .17, .06, .08), "scene-084": (.10, .17, .05, .02),   # «2» + borde negro del recuadro
        "scene-078": (0, 0, .20, 0),                                     # webcam a la derecha
        "scene-079": (0, .20, .12, 0), "scene-080": (0, .20, .12, 0),    # rótulo de zona arriba + QR
    },
    yt=dict(sufijo="Call of Duty", min_s=60, max_min=240, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 60
LYRIA = None   # OST oficial (audio/ost/_catalogo.txt: 9 instrumentales de Zombies nuevas en el canal), nunca Lyria

# Pausas con la voz callada (citas medidas con _citas.py): p20 Nikolai «an ammo machine, what a brilliant idea!» ·
#   p19 jingle original de Juggernog · p17 Samantha «Attention zombie shoppers!…» · p14 JFK «I hate dogs!…» ·
#   p13 «Kaboom / Instakill» de las dos voces · p03 Blundell (solo audio) «…the Eiffel Tower and underneath that was a teleporter…»
# Comentarios (≤ 10 días, ninguno repetido, `yt comentarios cronicas_cod 10` del 29-nov): @yeisontorresgamboa2118 y
#   @elcatpan7221 (contraburla) en crit1 · @blacknoirmitico, @user-Geo_INFNT, @SLBr-r6i y @eduardogutierrez642 en gracias1 ·
#   @syphonfilterseductiongamep9304 (contraburla) en crit2 · @urielromero5532 (pregunta abierta) en el cierre
ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[serious] Expediente ciento cuarenta y uno. Asunto: lo que borraron de los Zombies.",
        "Esto es Verrückt. Pero mira el arma: es la Jet Gun, de Black Ops 2. Verrückt rehecho en el motor de Black Ops 2, terminado. Y nunca lo jugaste, porque lo cancelaron.",
        "No es lo único. Una motosierra que nunca llegó a la caja. Una Torre Eiffel encima de la base de la Luna. Un modo de zombis entero, escondido en un disco.",
    ]},
    {"id": "intro_b", "frases": [
        "Todo esto está en los archivos de los juegos, en versiones de desarrollo filtradas, o en boca de los propios desarrolladores. Nada de lo que viene lo viste jugando.",
        "Veinte cosas eliminadas de los Zombies de Call of Duty. Empezamos por una máquina que nadie llegó a usar.",
    ]},
    {"id": "p20", "post": 4.5, "frases": [
        "Número veinte. La Amm-O-Matic.",
        "Iba a ser una máquina más de World at War, para Shi No Numa y Der Riese. Y no te daba una bebida: te rellenaba la munición. Un Max Ammo, pero de pago.",
        "Nunca se instaló. En los archivos quedó su textura, con el lema Fresh Lead: plomo fresco. Años después le preguntaron por ella a un director de Zombies, y ni él sabía que existía.",
        "[deadpan] Y quedó algo mejor. Nikolai grabó su reacción a una máquina que jamás vio. Escúchalo.",
    ]},
    {"id": "p19", "post": 7.5, "frases": [
        "En el diecinueve, el jingle original de Juggernog.",
        "En los archivos de Verrückt hay una primera versión de la canción, con otra melodía y otra letra.",
        "Y la letra parecía un anuncio de autoayuda: la vida es dura, a veces cruel. ¿Qué hacer? Endurécete.",
        "[deadpan] Nunca sonó en ninguna máquina. Hasta hoy.",
    ]},
    {"id": "p18", "frases": [
        "Número dieciocho. La Sabertooth: una motosierra para los Zombies de Black Ops 1.",
        "Su cargador marcaba novecientos noventa y nueve, y la reserva, novecientos noventa y nueve mil. Munición infinita, en la práctica.",
        "Tenía hasta nombre para su versión del Pack-a-Punch: la Sabertooth tres sesenta.",
        "[deadpan] Pero nunca salió de la caja. En los archivos quedaron el modelo, sin textura, y sus animaciones. Hoy solo la empuñas con mods. Una motosierra, en un juego de zombis. Y la tiraron.",
    ]},
    {"id": "p17", "post": 14.0, "frases": [
        "En el diecisiete, la Fire Sale. Pero explicada por Samantha.",
        "En Kino der Toten, la Fire Sale reparte cajas misteriosas por todo el mapa, a diez puntos. Y suena una musiquita.",
        "En los archivos hay otra versión: Samantha anunciándola como en unos grandes almacenes, con risa y despedida incluidas.",
        "Escucha cómo iba a sonar.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. Los jefes de zombis de Blackout.",
        "El Battle Royale de Black Ops 4 tenía zombis en algunas zonas del mapa. Pero el plan era más grande.",
        "En los archivos están el Avogadro, el ente eléctrico de TranZit, y Brutus, el guardia de Alcatraz. Y el autobús de TranZit iba a recorrer el mapa.",
        "[deadpan] Cargado con herramientas, ahí está el Avogadro, flotando sobre Blackout. Nunca lo soltaron para los jugadores.",
    ]},
    {"id": "crit1", "frases": [
        "Antes del quince, dos comentarios del expediente anterior, de la misma semana. Yeison escribió: gran video, me gusta tu manera de editar.",
        "Y elcatpan lo resumió en tres palabras: que todo esto es slop de inteligencia artificial.",
        "[deadpan] Tres palabras, cero datos. Gracias, Yeison. Y elcatpan: aquí van otros quince datos, para que practiques contando.",
    ]},
    {"id": "p15", "frases": [
        "En el quince, el cohete de Revelations.",
        "Revelations cerró la historia del Éter en Black Ops 3. Y en su código hay cuatro órdenes que nunca se usan: abrir el panel del cohete, reparar el cohete, guardar la Llave de Invocación, y meter la llave en el cohete.",
        "Un paso entero del Easter egg, borrado. Y nadie sabe de qué mapa iba a salir ese cohete.",
        "[deadpan] Lo único seguro es que la llave iba a viajar. Y se quedó en tierra.",
    ]},
    {"id": "p14", "post": 8.2, "frases": [
        "Número catorce. Perros infernales en Five.",
        "El mapa del Pentágono, con Kennedy, Nixon, Castro y McNamara, nunca tuvo rondas de perros. Pero los cuatro tienen frases grabadas matándolos.",
        "Nixon habla de su propio perro, Checkers. Y otras frases apuntan a que también iba a estar la Wunderwaffe.",
        "Y Kennedy deja muy claro lo que opina de los perros. Escucha.",
    ]},
    {"id": "p13", "post": 6.0, "frases": [
        "En el trece, dos anunciadores que nunca hablaron.",
        "En Revelations, el doctor Monty y el Hombre Sombra grabaron las voces de los potenciadores: munición máxima, muerte instantánea, liquidación.",
        "Los dos villanos del final de la saga, cada uno con su propio Insta-Kill. Pero en el juego se quedó la voz demoníaca de siempre.",
        "Así sonaban.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. El Ingeniero.",
        "Un zombi enorme, con una llave inglesa, pensado como jefe de un mapa de Black Ops 1.",
        "El jefe de Call of the Dead acabó siendo George Romero, con su lámpara de rodaje. Y el Ingeniero se quedó en los archivos, con su modelo y sus sonidos.",
        "[deadpan] Hoy solo lo ves en Dead Ops Arcade, el minijuego, a partir de la ronda veintidós. Un jefe de verdad, degradado a maquinita.",
    ]},
    {"id": "p11", "frases": [
        "En el once, el choque que no fue. Black Ops 7.",
        "En Ashes of the Damned, Tessie, el autobús, iba a estrellarse contra la pirámide.",
        "Lo contó Kevin Drew, de Treyarch, en un directo de preguntas: lo quitaron porque llevaba la memoria del juego al límite, y porque había que rehacer la cabaña de Lakewood.",
        "[deadpan] Tessie sobrevivió al apocalipsis. Por falta de memoria.",
    ]},
    {"id": "gracias1", "frases": [
        "Un respiro antes del diez. Blacknoir dice que están chidos los videos. Geo, que es el video perfecto para comer. Y SLBr, que por esto paga el internet.",
        "[deadpan] SLBr, a partir de hoy esto cuenta como servicio esencial.",
        "Y Eduardo aclaró una del expediente anterior: que eso solo pasaba en World at War, que si te movías caías más rápido, y que los que lo recordaban son veteranos. [short pause] Anotado, veterano.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. Un modo entero, escondido en un disco.",
        "Cuando Black Ops 1 llegó a PlayStation 4, apareció en sus archivos un modo de zombis que nadie conocía: un modo de defensa de torres.",
        "Cámara desde arriba, el cementerio lleno de zombis, y tú colocando torretas. Tiene hasta su menú de selección de torretas, terminado. Rayos, torretas, oleadas: otro juego, dentro de Black Ops.",
        "[deadpan] Salió a la luz en julio de este año. Dieciséis años escondido en el disco, y nadie lo había visto.",
    ]},
    {"id": "p09", "frases": [
        "En el nueve, el TranZit original. Sin lava.",
        "En el making of oficial de Black Ops 2 se ve el pueblo de Town, de noche, y no hay ni una gota de lava.",
        "El primer TranZit tenía menos niebla, un mapa más grande, una ruta con casas, y una central eléctrica que parecía una fábrica. Tuvieron que condensarlo.",
        "[deadpan] El resultado ya lo conoces: niebla, lava, y caminar quemándote los pies.",
    ]},
    {"id": "p08", "frases": [
        "Número ocho. El Alcatraz que no te dejaron ver.",
        "Mob of the Dead iba a ser mucho más grande: una fuga en balsa, una zona de agua con tiburones que espantabas con un arpón, vagonetas de mina, y una góndola hasta el tejado.",
        "En la versión alfa hay una sala con una silla eléctrica, y túneles de mina que nunca salieron. Y en los bocetos, armas que no conociste: una Tesla enorme, una escopeta de cadena, y un cebo con cabeza de zombi.",
        "[deadpan] Una parte sí volvió: New Industries y la casa de máquinas reaparecieron cinco años después, en Blood of the Dead. Los tiburones, no.",
    ]},
    {"id": "p07", "frases": [
        "En el siete, el modo Zombies que Activision vetó.",
        "Infinity Ward hizo un prototipo de zombis para Modern Warfare dos mil diecinueve, con cientos de zombis a la vez. En el arte conceptual hay soldados paseando zombis con correa, como si fueran perros.",
        "Ganó Spec Ops. Y uno de sus desarrolladores lo contó sin filtro: les dijeron que los zombis no pertenecen a Modern Warfare.",
        "[deadpan] Cuatro años después, Modern Warfare 3 salió con zombis. Nadie le avisó al que puso la regla.",
    ]},
    {"id": "p06", "frases": [
        "Número seis. Las habitaciones cerradas de Black Ops 4.",
        "Casi todos los mapas de Zombies de Black Ops 4 tienen una sala escondida a la que no se puede entrar. En el código se llaman salas de la narrativa.",
        "Abierta con mods, la de Voyage of Despair tiene un pasillo, una puerta, y un libro lleno de símbolos. Y los bots del juego tienen rutas por dentro.",
        "[deadpan] La de Blood of the Dead sí la puedes pisar. Pero en el Alcatraz de Blackout, no en Zombies. La última apareció en Alpha Omega. Todo apunta a un Easter egg gigante que nunca se terminó.",
    ]},
    {"id": "p05", "frases": [
        "En el cinco, el mapa de Caos que nunca salió.",
        "La historia de Caos, en Black Ops 4, terminó en Ancient Evil. Pero en las listas de partidas del juego hay un mapa más, con el nombre interno zeta eme blue.",
        "En el código quedó hasta una sala del trono con cascada. Y el arma que iba a llevar, el Ojo de Apofis, acabó en Blackout y en el multijugador.",
        "[deadpan] El mapa nunca salió. El arma sí. Sin mapa.",
    ]},
    {"id": "p04", "frases": [
        "Número cuatro. Operation Requiem.",
        "Así se llamaba por dentro la primera versión de Outbreak, en Cold War: un solo mapa gigante en los montes Urales, cuyas zonas cambiaban después de cada extracción.",
        "En una versión de desarrollo se ve el menú con su nombre, y una Der Wunderfizz puesta en pleno mapa.",
        "[deadpan] Al final lo partieron en cinco: Golova, Ruka, Duga, Sanatorium y Alpine. Un mapa vivo, cortado en trozos.",
    ]},
    {"id": "crit2", "frases": [
        "Antes del podio, una corrección. Syphon dice que la Blundergat morada sí existe, pero solo en un mapa custom que rehízo Alcatraz, con cuatro Blundergat elementales.",
        "[deadpan] Entonces existe. Como mi Ferrari: en un mod. [short pause] Y viene al caso, porque el podio va justo de eso: cosas que sí existieron, y nunca llegaron a tu disco.",
    ]},
    {"id": "p03", "post": 8.5, "frases": [
        "Número tres. París.",
        "El cuarto pack de mapas de World at War iba a ser París: la Torre Eiffel, con un teletransportador debajo, y bajo eso, las catacumbas.",
        "Se canceló para terminar Black Ops 1. Y la idea de una tierra de nadie con teletransporte acabó en otro mapa: Moon. Las otras dos ideas del pack, una costa y un teatro, se convirtieron en dos mapas de Black Ops 1: el de la costa helada, y el del teatro.",
        "En Der Riese quedó la pista: en un tablón, la foto de un zombi con la Torre Eiffel al fondo. Y el director de Zombies lo contó así.",
    ]},
    {"id": "p02", "frases": [
        "En el dos, el Origins original.",
        "Antes de la excavación y los robots gigantes, Origins era un pueblo francés: un cementerio, una iglesia con el generador dentro, y cámaras subterráneas inundadas que se cruzaban con un traje de Panzer.",
        "Se saltaba al zepelín con un teletransportador. Y la intro era otra, como un guion animado.",
        "[deadpan] En la versión de desarrollo todavía recorres las casas del pueblo, bajo la tormenta. Un pueblo entero, borrado para poner robots.",
    ]},
    {"id": "p01", "frases": [
        "Y el número uno. El quinto pack de mapas de Black Ops 2.",
        "Nueve mapas clásicos rehechos en el motor de Black Ops 2: los cuatro de World at War y los cinco de Black Ops 1, desde el primer búnker hasta la Luna.",
        "Se canceló. Durante años fue un mito de foro. Hasta que en diciembre de dos mil veinticuatro se filtró la versión del diez de julio de dos mil trece, y se pudo jugar.",
    ]},
    {"id": "p01b", "frases": [
        "Ahí está Verrückt, con la Jet Gun. El primer búnker, con la Ballista en la pared. Shi No Numa, con su pantano. La caja de Der Riese. Five, con un arma dibujada con tiza en la pared. Y Moon, con el HUD de Black Ops 2.",
        "[deadpan] La idea volvió en Black Ops 3, y la vendieron como Zombies Chronicles. Pero ya estaba hecha. En un disco, desde dos mil trece.",
    ]},
    {"id": "cierre", "post": 1.5, "frases": [
        "Expediente cerrado. Veinte cosas que existieron, y que nunca llegaste a jugar.",
        "Y una pregunta para la comunidad. Uriel recuerda haber jugado en un ciber, en dos mil quince, un mapa de Black Ops 2 parecido a Origins: una torre, nevando, empezando con una Kar98, y los gigantes asomando por las ventanas. En Xbox 360.",
        "Nada de esta lista encaja. ¿Alguien lo reconoce? Escríbelo. Los mejores comentarios salen en el siguiente expediente.",
        "Y si te gustó, en el canal tienes los veinte efectos Mandela de los Zombies. Suscríbete. [short pause] Retírate, soldado.",
    ]},
]
