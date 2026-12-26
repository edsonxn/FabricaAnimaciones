# -*- coding: utf-8 -*-
"""GUION de «Los 20 secretos más PERTURBADORES de los Zombies de CoD» (motor SECUENCIA YT, Expediente 141, 25-dic-2026).
Plantilla: videos/cod_easter_eggs/. Tema elegido por Claude con datos (§R45/§R79): fórmula del 25-dic en canales/formula/cronicas_cod.md.
investigacion.md = subagente Opus del 25-dic (20 + 7 suplentes) + wiki comprobada en el hilo (doble de Zetsubou, dron, 115→666, McCain).
Voz: DAMIÁN de ElevenLabs (BPwS5yO6aXvwg8auqNwS), eleven_v4_turbo, PLANA.
REGLA DE ORO: cada frase nombra algo que SE VE; «Escucha.» = la voz calla («post») y suena el audio ORIGINAL (4 citas: intro, p08, p06, p01).
La voz no cita fuentes (R22) ni nombra youtubers. Samantha y Fluffy: solo de voz, nada de niños en cuadro. Sin símbolos nazis.
Orden: el del investigador con los Maxis separados (6 = la radio de Der Riese; 2 = la Luna). El 10 siembra al paciente 2-6 y el 1 lo cobra.
GANCHO (§R77): S.O.P.H.I.A. + su voz original en ≤ 6 s → «no es lo único» con 3 imágenes → anuncio en UNA frase con adelanto del n.º 20.
Comentarios DENTRO de los puestos. META: los mil ya cayeron (1 120 el 25-dic) → dos mil.
"""

TITULO = "Los 20 secretos más PERTURBADORES de los Zombies de CoD"   # 55 caracteres
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 84
VOZ = dict(motor="elevenlabs", voice_id="BPwS5yO6aXvwg8auqNwS", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "sigh", "annoy", "frustr"),
           referencia=r"C:\FabricaAnimaciones\canales\voces_prueba\cod_mw4\s0_damian.mp3")
FONETICA = {}
# Nombres alemanes e ingleses con grafía española (heredado de MITOS, Mandela Zombies, CAMBIOS y EASTER EGGS; en silencio)
FONETICA.update({"Kino der Toten": "Kíno der Tóten", "Der Riese": "Der Ríse", "Richtofen": "Ríjtofen",
                 "Der Eisendrache": "Der Áisendraje", "Die Rise": "Dai Ráis", "Gorod Krovi": "Górod Krovi",
                 "Tag der Toten": "Tag der Tóten", "Verrückt": "Ferrúkt", "Stuhlinger": "Stúlinguer"})
TAIL_MAX_POR_FRASE = {"p05_1": 1.1}   # acaba limpio, revisado
CER_MAX_POR_FRASE = {"intro_b_0": 0.03, "p19_0": 0.03, "p18_4": 0.05, "p17_1": 0.11, "p17_2": 0.16, "p15_4": 0.03, "p14_0": 0.04, "p14_1": 0.03, "p12_0": 0.03, "p12_3": 0.02, "p10_1": 0.05, "p10_3": 0.15, "p09_2": 0.05, "p08_0": 0.15, "p08b_1": 0.07, "p07_1": 0.03, "p07_3": 0.02, "p06_1": 0.03, "p06b_0": 0.03, "p05_1": 0.02, "p03_0": 0.05, "p03_1": 0.05, "p01_0": 0.12, "p01_1": 0.03, "p01b_1": 0.04, "p01b_3": 0.03}   # 25-dic: Whisper escribe distinto nombres y números; revisadas una por una

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={   # (izq, arriba, der, abajo) · 25-dic, hojas previews/medios miradas
        **{f"scene-{n}": (0, 0, 0, .17) for n in ("011", "068")},                                  # nombre de archivo de sonido abajo
        **{f"scene-{n}": (0, .045, 0, 0) for n in ("012", "013", "014", "052", "053", "064", "067")},  # BANDICAM arriba
        **{f"scene-{n}": (0, .135, 0, 0) for n in ("023", "024")},                                  # logo G2PO arriba der.
        **{f"scene-{n}": (0, .105, 0, 0) for n in ("004", "027", "038", "044")},                   # rótulo de mapa / «speed» arriba
        "scene-028": (0, .07, 0, .07), "scene-032": (0, 0, 0, .10), "scene-041": (0, 0, 0, .08),
        "scene-049": (0, .10, 0, 0), "scene-050": (0, .17, 0, 0),
        **{f"scene-{n}": (0, 0, .105, .10) for n in ("075", "077", "079", "080", "093", "094")},   # logo R abajo der.
        "scene-091": (0, .19, 0, .15),
    },
    yt=dict(sufijo="Call of Duty Zombies", min_s=60, max_min=240, alto=1080, evitar_canales=[]),
)

SFX_ELEVEN = {}
TRANSICIONES = [("continua", 0.1)] * 70
LYRIA = None   # OST oficial de Zombies (audio/ost/), nunca Lyria

# Comentarios (≤ 10 días al 27-dic; ninguno usado ni autor citado; `yt repetidos` antes de la voz; ids en ESTADO.md):
#   p18 @soullogic3083 · p17 @davem.49 · p12 @Yahel115-f9e (reclamo, broma) · p11 @ElHouseTV (CORRECCIÓN: código del faro) ·
#   meta1 @DemoBens, @MizunoArkssVT · p10 @king7w714 · p08 @WarCy200 (CORRECCIÓN: Tag der Toten) · p05 @marc3314 (CORRECCIÓN: Arthur) ·
#   p04 @mrcliver0 (final inventado)
ESCENAS = [
    {"id": "intro", "pre": 0.3, "post": 6.0, "frases": [
        "[serious] Esta máquina te da órdenes en Gorod Krovi. Antes de ser una máquina, era una mujer. Escucha.",
    ]},
    {"id": "intro_b", "frases": [
        "Y no es lo único. En Zetsubou No Shima hay alguien de espaldas, quieto, esperando a que te acerques. En el teatro de Kino der Toten hay un maniquí, y si le disparas, sangra. Y en Terminus, un elevador donde alguien pide ayuda.",
        "[deadpan] Expediente ciento cuarenta y uno: los veinte secretos más perturbadores de los Zombies, y el veinte cuelga del techo del primer cuarto de Shi No Numa.",
    ]},
    {"id": "p20", "frases": [
        "Número veinte. El cuerpo del techo de Shi No Numa.",
        "Empezaste cien partidas debajo de él, y casi nadie sabe que tiene nombre: Peter McCain. Era un espía de los aliados.",
        "Y a Peter no lo colgó nadie. La cuerda sale de su mochila, y arriba hay un pedazo de tela. Es un paracaídas. Cayó sobre el pantano, y ahí se quedó.",
        "Si lo tiras con una granada, y te paras encima, puede matarte.",
        "Y en Black Ops 3, los protagonistas aterrizan en Stalingrado con un paracaídas prestado. El de él.",
        "[deadpan] Le pisas la espalda, y te mata. Le robas el paracaídas, y no dice nada. Un hombre con prioridades.",
    ]},
    {"id": "p19", "frases": [
        "En el diecinueve, los números en la pared de Verrückt.",
        "Están pintados junto a la máquina de Speed Cola. La primera parte se lee como una fecha: veinticuatro de junio de mil novecientos treinta y ocho, el día en que cayó un meteorito en Pensilvania.",
        "La segunda, nueve veintiuno, sería un versículo de Jeremías: la muerte ha subido por nuestras ventanas.",
        "Y en los Zombies, los muertos entran… por las ventanas.",
        "[deadpan] El tutorial del juego estaba escrito en la pared. Pero nadie lee los tutoriales.",
    ]},
    {"id": "p18", "frases": [
        "Número dieciocho. El maniquí de Kino der Toten.",
        "En el vestuario del teatro hay un maniquí con una mancha en el pecho. Dispárale justo ahí. Sangra.",
        "En ese mismo cuarto, bajo una luz verde, algo golpea un cajón. Desde adentro.",
        "Y en una pizarra, alguien dejó dos mensajes. Uno dice: ayuda. El otro: sé que fuiste tú, Richtofen.",
        "Soullogic siempre quiso saber quién es la silueta negra de uno de los cuadros de ese teatro. Buscamos, y no hay respuesta oficial. [deadpan] Pero si el maniquí sangra, Soullogic, al cuadro mejor ni le preguntes.",
    ]},
    {"id": "p17", "frases": [
        "En el diecisiete, el contador de Mob of the Dead.",
        "Bajo Alcatraz hay un contador de tres números. Marca uno, uno, cinco: el número sagrado de los Zombies.",
        "Brutus, el guardia, te contesta en voz baja: esta vez no. Y los números se mueven solos, hasta el seis, seis, seis.",
        "Después, todo vuelve a la normalidad. No abre nada. No da nada. Solo quería que supieras que te estaba viendo.",
        "Dave, el suscriptor novecientos sesenta y seis, cumple años el quince de enero: uno, quince. [deadpan] Dave, si al apagar las velas alguien te dice «esta vez no», no pidas el deseo.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. Los sustos escondidos en la mira.",
        "El de Alcatraz lo conoce casi todo el mundo. Lo que casi nadie sabe es que Treyarch lo repitió durante años, sin avisar.",
        "En Origins, apunta con un francotirador a la iglesia en llamas: te salta una calavera. En Shadows of Evil, a ciertos edificios, desde los muelles: Richtofen, convertido en zombi. Y en Classified, a una luz, en la zona de Groom Lake.",
        "[deadpan] Años enseñándote a apuntar con calma, y así te lo agradecen.",
    ]},
    {"id": "p15", "frases": [
        "En el quince, la mira que recuerda.",
        "En TranZit, el reflejo de la mira de un francotirador no enseña el mapa que pisas. Enseña un lugar entero, sin fuego y sin lava. El mundo de antes.",
        "El semáforo del pueblo parpadea en código Morse. Traducido: ayúdame, para que pueda ayudarte. El futuro es nuestro para destruirlo. Quédate cerca de mí.",
        "Y en el letrero del restaurante solo se encienden seis letras. Now die. Muere ahora.",
        "[deadpan] Y todavía hay quien dice que a TranZit le faltó ambiente.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. Los pacientes de TranZit.",
        "Fíjate en la ropa de los zombis: camisas de fuerza, batas de paciente, uniformes de un sanatorio. Y en todo TranZit no hay un solo hospital.",
        "Las criaturas de la niebla, las que se te suben a la cabeza, tampoco son animales. Según la cronología oficial, salieron de un programa secreto del gobierno: Broken Arrow.",
        "[deadpan] Un pueblo lleno de pacientes, y ni un solo médico. Básicamente, urgencias en lunes.",
    ]},
    {"id": "p13", "frases": [
        "En el trece, el que te espera en Zetsubou No Shima.",
        "Con un francotirador, hay que mirar de cerca los tubos donde guardan a los sujetos de prueba, en el búnker.",
        "Y entonces, en el pasillo, hay alguien. De espaldas. Quieto. Es un doble de uno de los cuatro protagonistas.",
        "Si te acercas, se gira, te grita en la cara, y te paraliza.",
        "Y solo lo ves tú. Tus amigos te ven a ti: parado, mirando a la nada.",
        "[deadpan] Suerte explicándolo por el micrófono.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. El elevador de Terminus, en Black Ops 6.",
        "Haz lo que hacemos todos en un elevador: saltar. Salta sin parar. El elevador se detiene. Se va la luz. Y aparecen unos ojos.",
        "Cuando la luz vuelve, hay caras contra las paredes. Y al bajar, una palabra escrita en el muro: help. Ayuda.",
        "Yahel pregunta por qué no le hemos respondido sus comentarios en otros videos. [deadpan] Yahel, alguien pidió ayuda en ese elevador, y tampoco le contestó nadie. Tú vas ganando.",
    ]},
    {"id": "p11", "frases": [
        "En el once, la cabeza de Firebase Z.",
        "En este mapa de Cold War hay una cabeza de zombi escondida. La pones en un soporte, la alimentas con almas, y revive.",
        "Te dicta unos números. Y explota.",
        "Con esos números abres la caja fuerte de un despacho, y adentro hay una bebida gratis. Nadie pregunta de quién era la cabeza.",
        "Y hablando de códigos: El House nos corrige el del faro de Call of the Dead. Sí estaba escrito, en cuatro papelitos de colores repartidos por el mapa. [deadpan] Dijimos que en ninguna parte. Estaba en cuatro. Corregido, House.",
    ]},
    {"id": "meta1", "frases": [
        "Los mil suscriptores cayeron: en una semana, este expediente pasó de quinientos setenta y siete a más de mil cien.",
        "Demo fue más o menos el novecientos, y pide que no nos olvidemos de los primeros cuando esto sea grande. Mizuno no recuerda su número, pero juega Zombies desde World at War. [deadpan] Los dos quedan en el archivo. Y de este archivo no sale nadie.",
        "La nueva meta: dos mil. Si te suscribes, deja tu número abajo.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. Lo que de verdad era el teatro de Kino.",
        "Ahí no proyectaban películas para divertir a nadie. El doctor Maxis las editaba para programar a sus sujetos de prueba.",
        "El paciente dos seis fue su gran éxito: dócil para siempre. Hasta que sonó una alarma de incendios, con las luces parpadeando. Y atacó a su cuidador.",
        "Guarda ese número, dos seis. Va a volver en el número uno.",
        "King, de niño, se pasaba horas poniendo todas las cintas en ese proyector, buscando un Easter egg. [deadpan] King, ese proyector servía para lavar cerebros. Y tú, horas enfrente. No digo nada más.",
    ]},
    {"id": "p09", "frases": [
        "En el nueve, tu mascota de Origins.",
        "El dron que te sigue, dispara por ti, y hasta te revive, se arma con tres piezas: el marco, el rotor, y el cerebro. Y no es un nombre técnico.",
        "Es el cerebro del doctor Maxis. Richtofen se lo sacó. Está encima de una mesa, en el cuarto donde empieza la partida.",
        "Cuando lo armas, despierta adentro. Y lo primero que nota es esto: ya no puedo tocar, ya no puedo sentir. ¿Qué has hecho, Richtofen?",
        "[deadpan] Y tú, mientras tanto, pidiéndole que te traiga la munición máxima.",
    ]},
    {"id": "p08", "post": 13.0, "frases": [
        "Número ocho. Los marines de Verrückt.",
        "Cuando jugabas World at War, manejabas a cuatro marines sin nombre. Pero dos de ellos sí lo tenían, y se llamaban Banana y Smokey. Murieron ahí.",
        "Años después, en Revelations, una radio trae el último reporte de Banana. Habla en rimas, para no volverse loco. Escucha.",
    ]},
    {"id": "p08b", "frases": [
        "Smokey está muerto. Banana le sostiene la cabeza. Y la cabeza le está comiendo el cerebro. Ese marine, en World at War, eras tú.",
        "WarCy nos corrige: Revelations cierra Black Ops 3, pero la historia original termina en Tag der Toten, en Black Ops 4, aunque no nos guste. [deadpan] WarCy tiene razón en las dos cosas.",
    ]},
    {"id": "p07", "frases": [
        "En el siete, el secreto de Stuhlinger.",
        "Es uno de los cuatro supervivientes de TranZit. Y antes de conocer a los demás, perteneció a La Carne: una secta que comía zombis.",
        "En Die Rise, una televisión todavía transmite su lema: así como ellos nos consumirían, nosotros debemos consumirlos.",
        "Y si juegas con él, oyes voces que tus amigos no oyen. Los zombis le hablan. Solo a él.",
        "Su mayor miedo es que los otros tres se enteren de lo que comió. [deadpan] Stuhlinger, tranquilo. Aquí no le vamos a decir a nadie.",
    ]},
    {"id": "p06", "post": 13.0, "frases": [
        "Número seis. La radio de Der Riese.",
        "Está junto a un barril, donde empieza la partida. Es una prueba grabada del doctor Maxis: le ordena a un sujeto que se levante, y que camine. Y el sujeto le obedece. Hasta que deja de obedecer. Escucha.",
    ]},
    {"id": "p06b", "frases": [
        "Mátenlo. Disparos. Y luego, con la misma calma: tráiganme otro.",
        "[deadpan] Lo perturbador no es el monstruo. Es que el doctor suena como quien pide el siguiente trámite.",
    ]},
    {"id": "p05", "frases": [
        "En el cinco, los dos exploradores de Shangri-La.",
        "Cada radio del templo cuenta una muerte distinta de Brock y Gary: por los zombis, por el gas, ahogados, en una trampa.",
        "En el Easter egg, los salvas. Final feliz. Hasta que escuchas la última radio: tocan una piedra, y todo vuelve a empezar, con la misma queja del calor y la humedad.",
        "Black Ops 3 lo confirmó, años después: están condenados a revivir lo mismo, una y otra vez.",
        "Y hablando de gente perdida en el tiempo: Marc nos corrige. El gigante de Buried sí tiene pasado. Era sirviente del rey de Der Eisendrache, y una fractura en el tiempo lo dejó en Buried. [deadpan] Setecientos años de servicio, y terminó en una celda.",
    ]},
    {"id": "p04", "frases": [
        "Número cuatro. El avión de Mob of the Dead.",
        "Cuatro presos, una azotea, y un avión hecho con piezas robadas. Lo armas, despegas, te estrellas, mueres, y despiertas otra vez en Alcatraz.",
        "En el Easter egg, unas cintas cuentan lo que pasó de verdad: ese avión nunca se construyó. Tres de los presos mataron al cuarto en la azotea, la última noche de mil novecientos treinta y tres. Y a los tres los ejecutaron en enero.",
        "Así que lo que juegas no es una fuga. Es el castigo.",
        "Cliver recuerda que podías salirte del mapa, y desbloquear otro final. Salirse, sí: era un glitch. El otro final no existe. [deadpan] De Alcatraz sí se podía salir, Cliver. El problema era a dónde.",
    ]},
    {"id": "p03", "frases": [
        "En el tres, los perros de Der Riese.",
        "En una radio, el doctor Maxis le regala una perrita a su hija. Se llama Fluffy. Y él le cuenta un secreto: va a tener cachorros.",
        "Después, la mete en el teletransporte. Fluffy desaparece. Y lo que vuelve ya no es Fluffy.",
        "Siete años más tarde, en Black Ops 3, alguien termina la historia: sus crías, los cachorritos, crecieron mucho, ¿verdad?",
        "Son ellos. Las rondas de perros. Llevas desde dos mil nueve disparándoles a los cachorros.",
        "[deadpan] Y al terminar, el juego te daba munición máxima. Como si eso lo arreglara.",
    ]},
    {"id": "p02", "frases": [
        "Número dos. Los tanques de la Luna.",
        "Bajo la base de Moon hay una pirámide. Los científicos descubrieron, por una rata muerta, de qué se alimenta: de muertes.",
        "Entonces, Richtofen les mandó gente. En la grabación se oyen disparos, y alguien dice que es un trabajo horrible. La respuesta: continúen, hasta que los tanques estén llenos.",
        "Y ahora, lo peor. En el Easter egg de Moon hay un paso que todos hicimos sin pensar: matar veinticinco zombis junto a un tubo. Y luego, junto a otro. Y a otro.",
        "Richtofen empezó a llenar esos tanques. Los terminaste tú.",
        "[deadpan] Y encima te quejaste de que el paso era largo.",
    ]},
    {"id": "p01", "post": 10.0, "frases": [
        "Y el número uno. Sophia.",
        "¿Te acuerdas del paciente dos seis? Aquel día no atacó solo a su cuidador. También atacó a la ayudante de Maxis, Sophia. Y ella lo ocultó.",
        "Empezó a tener fiebre. Maxis le sirvió un té, y le pidió ver el brazo. Escucha.",
    ]},
    {"id": "p01b", "frases": [
        "Lo siguiente que ella dice es que está oscuro, y que no siente nada. Y Maxis le contesta: te salvé, de la única forma que sé.",
        "En una de las líneas de la historia, esa es Sophia: la máquina que te da órdenes en Gorod Krovi. La voz que todos tomamos por una computadora.",
        "Al final del mapa se libera, y solo quiere una cosa: ir con Maxis.",
        "[serious] Él le quitó el cuerpo, y lo llamó salvarla. Y ella, todavía, va a buscarlo.",
    ]},
    {"id": "cierre", "post": 1.5, "frases": [
        "Estos veinte tienen explicación. Los que nadie ha podido explicar están en este otro expediente. Y si te suscribes, deja tu número abajo: vamos por los dos mil.",
        "[short pause] Expediente cerrado. Retírate, soldado.",
    ]},
]
