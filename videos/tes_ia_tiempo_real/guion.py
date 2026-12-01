# -*- coding: utf-8 -*-
"""GUION — «SKYRIM con IA en tiempo real» (Crónicas de Tamriel, 1-dic-2026).
Video HÍBRIDO: gameplay PROPIO del dueño del canal (OBS E:\\videos grabados\\2026-12-01 13-34-02.mp4, 5:40, una sola pista
mic + juego) con su prueba técnica de IA en Skyrim (SIN NOMBRE: el usuario, 1-dic: «no lo nombres Edda»; es una prueba técnica
suya, primera versión, hecha en una tarde, la va a compartir advirtiendo que es caro) + el Profeta con datos y el futuro.
Cada bloque de gameplay = escena con `post` (voz callada) + PISTA voz=True con el audio original (efectos.py) + clips de OBS
alineados (`_obs.py`). Tiempos de respuesta MEDIDOS en la onda (investigacion.md § Latencia): 1,35 a 4,0 s, mediana 3,0 s.
Voz: SOLO EL PROFETA (biblioteca; la cuenta 4 está vacía hasta el 16-dic → sale de la 3). Texto TAL CUAL, turbo.
Comentarios (≤ 10 días, ninguno usado; `fab.py yt repetidos tes_ia_tiempo_real`):
  agradecimientos: @fernandorubio2574 (Loquendo), @Pappa-1991 (saludó y nada), @ar-xelian2757 (IA herramienta), @brianlozano3270 (más que tops)
  críticas con contraburla: @J4nDr0yt144p («las voces me matan»), @andresiwuar2213 («juego basura, bugueado»)
Cierre: suscripción (7 280 → 10 000) + anuncio del canal de gameplays con IA (el usuario, 1-dic); Radio Yermo solo en la pantalla final.
"""

TITULO = "SKYRIM con IA en tiempo real: los NPC me CONTESTAN"
ARCHIVO = "tes_ia_tiempo_real"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {}
# Whisper escribe distinto los nombres y las cifras (Dorthe→Dorth/Dorte, Jan Droyt→Droid, Pappa→Papa, Xelian→Shelian, Herika→Jerica,
# Loquendo→lo cuento, «uno coma tres»→1,3, Seis→VI); transcripciones revisadas una por una el 1-dic (voz/eval.json): el resto de cada frase OK
CER_MAX_POR_FRASE = {"costo_0": .03, "cr1_0": .04, "futuro_4": .03, "futuro_5": .03, "grupo2_1": .02, "historia_2": .02,
                     "historia_7": .07, "medida_0": .22, "medida_1": .04, "medida_5": .04, "queso_2": .02, "queso_3": .02}
TAIL_MAX_POR_FRASE = {"historia_0": 1.1, "como_4": 1.1, "historia_2": 1.1}   # ElevenLabs no alucina colas: CER 0, termina hablando hasta el final

# Bloques de gameplay propio: (segundo de inicio, segundo de fin) en la grabación de OBS. Los usa _obs.py y efectos.py.
OBS = r"E:\videos grabados\2026-12-01 13-34-02.mp4"
GAMEPLAY = {
    "frio": (143.6, 165.3),       # Dorthe diagnostica a Embry; Embry: «¡Qué dependencia ni qué nada, sabionda!»
    "tienda": (41.6, 58.3),       # «Hola amigos, ¿cómo están?» → Embry + Camilla (4,0 s)
    "queso": (58.3, 88.1),        # queso → Camilla abre el mostrador (menú de compra a ~70 s) → Embry «el queso no se toma, se come»
    "frodnar": (113.6, 133.0),    # Frodnar se presenta → Embry: «niño malcriado, te escondes hasta de las gallinas»
    "camilla": (166.9, 195.1),    # «¿por qué estás enviando un beso?» → Camilla: «solo te saludaba» → Embry: «se te seca el cerebro»
    "velocidad": (239.0, 257.8),  # prueba de velocidad: «una, dos, tres» → Lucan a 1,35 s
    "corte": (269.7, 298.8),      # Embry «¿Que si puedo hablarte?» → Dorthe «con H» → el jugador le corta la frase
    "saldo": (214.8, 234.2),      # falsa alarma: «¿Saldo? ¿Qué es eso, jefe? Yo te oigo clarito»
    "final": (316.0, 331.2),      # el saldo se acaba de verdad: «¿No me escuchan? ¿Por qué?»
    # --- tras recargar, AFUERA (1-dic): 3.er elemento = grabación (OBS2 modo listo/Sonnet, OBS3 modo rápido/Haiku)
    "lento": (59.9, 80.1, "OBS2"),        # Sonnet: «necesitamos hablar contigo» → Gerdur tarda 5,75 s
    "alvor": (55.5, 75.6, "OBS3"),        # Haiku: «pasen amigos, Alvor, unas preguntas» → Alvor, Embry, Frodnar
    "zanahoria": (117.7, 147.5, "OBS3"),  # «niña zanahoria» → Frodnar ofendido → «la niña repelente» → Dorthe
    "faendal": (169.9, 203.3, "OBS3"),    # Faendal nunca contesta → «maldito elfo» → Embry: «¿qué esperabas?»
    "trabajo": (285.0, 311.8, "OBS3"),    # «herrero, ¿qué haces?» → «trabajo» → Embry: «lo mío es la cantina»
    "millonario": (398.5, 445.8, "OBS3"), # a la posada → «yo soy millonario» → polillas, deudas con Orgnar, pan de centeno
    "pollo": (449.9, 479.3, "OBS3"),      # «¿y si matamos a este pollo?» → «el pollo me miró feo»
}
OBS2 = r"E:\videos grabados\2026-12-01 14-09-38.mp4"   # modo listo (Sonnet) afuera: lento (descartada salvo «lento»)
OBS3 = r"E:\videos grabados\2026-12-01 14-14-49.mp4"   # modo rápido (Haiku) afuera: mediana 1,55 s
FUENTE = {"OBS": OBS, "OBS2": OBS2, "OBS3": OBS3}


def bloque(nom):
    """(fuente, inicio, fin) de un bloque de GAMEPLAY."""
    g = GAMEPLAY[nom]
    return FUENTE[g[2] if len(g) > 2 else "OBS"], g[0], g[1]
POST_EXTRA = 0.3

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={},
    yt=dict(sufijo="", min_s=40, max_min=240, alto=1080,
            evitar_canales=["Beyond The Guitar", "Charmed", "CxmeronHD", "D'Bears", "Down the Rabbit Hole", "Helgen Bear", "MKIceAndFire", "Mitten Squad", "TP666", "Turretguy", "theWelshWizard", "Wyrmstooth", "Vress Games", "JORI Thoughts", "Side Quest Saloon", "Gaming Exploits", "TheGamer", "RamenFerno", "Capt. Panda", "FudgeMuppet", "Max Modded", "Ero-sama", "OrcCorp"]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Skyrim, sin pistas con canto


def _post(e):
    _, a, b = bloque(e)
    return round(b - a + POST_EXTRA, 2)


ESCENAS = [
    {"id": "frio", "pre": 0.3, "gp": "frio", "post": _post("frio"), "frases": [
        "Nadie escribió lo que vas a oír. Ningún actor lo grabó.",
    ]},
    {"id": "intro", "frases": [
        "[deadpan] Una niña de Cauce Boscoso acaba de diagnosticarle a Embry una dependencia. Con su propia voz. Sin menú de diálogo. Y Embry se defendió solo.",
        "Esto es una prueba técnica que hizo el dueño de este canal. Todavía no tiene nombre.",
        "Le hablas al micrófono, y los habitantes de Skyrim te contestan. Con su voz, con su carácter, y sabiendo quién más está en el cuarto.",
        "Hoy vas a ver cómo funciona, cuánto tarda de verdad en contestar, con cronómetro, cómo bajamos ese tiempo a la mitad, cuánto cuesta cada minuto de plática, y hacia dónde va la inteligencia artificial en The Elder Scrolls.",
        "[sarcastic] Y quédate hasta el final, porque a media grabación alguien se quedó sin dinero. Y por una vez, no fue Embry.",
    ]},
    {"id": "historia", "frases": [
        "Este canal ya había estado aquí. Hace dos años, nuestros dos videos más vistos fueron tutoriales para jugar Skyrim con inteligencia artificial. Cincuenta y cinco mil vistas el primero. Cuarenta y ocho mil el segundo.",
        "El truco de entonces se llamaba Mantella: un mod que convierte a cualquier habitante de Skyrim en alguien con quien platicar.",
        "Antes, en dos mil veintitrés, ya existía Herika, una seguidora que hablaba con ChatGPT. Y después llegaron otros, como CHIM y SkyrimNet.",
        "Pero casi todos funcionan como una carrera de relevos. Primero, un programa escucha tu voz y la convierte en texto.",
        "Luego, una inteligencia artificial lee ese texto y escribe la respuesta. Y al final, otro programa convierte esa respuesta en voz.",
        "[deadpan] Cada corredor espera al anterior. Y tú, mientras, te quedas mirando a un nórdico callado.",
        "Fernando nos escribió que no hagamos caso a los que se quejan de las voces de IA, porque él todavía se acuerda de la época dorada de Loquendo.",
        "[deadpan] Fernando, Loquendo leía. Esto contesta.",
    ]},
    {"id": "como", "frases": [
        "La prueba de hoy cambia la carrera de relevos por una llamada telefónica.",
        "El juego se conecta a un servicio de agentes de voz, del mismo tipo que los asistentes que contestan el teléfono. Escucha, piensa y habla en un solo lugar, y en tiempo real.",
        "Y empieza a hablar mientras todavía está pensando el final de la frase.",
        "Cada vez que hablas, el juego le manda una nota: dónde estás, qué hora es, cuánta salud tienes, quién está cerca y a cuántos metros.",
        "Y los personajes pueden actuar. Seis órdenes, como unirse a tu grupo, esperar o abrir su inventario. Y treinta y cinco gestos: reír, bailar, beber, rascarse la cabeza.",
        "Entro a la tienda de los Valerius, en Cauce Boscoso. Y saludo. Escucha.",
    ], "gp": "tienda", "post": _post("tienda")},
    {"id": "tienda", "frases": [
        "Contestaron dos. Embry, que me sigue a todas partes, y Camilla, la de la tienda. Cada uno con su voz, y sin pisarse.",
        "Ahora le pido algo de verdad.",
    ], "gp": "queso", "post": _post("queso")},
    {"id": "queso", "frases": [
        "Camilla abrió el mostrador. Nadie apretó un botón: la inteligencia artificial decidió que eso era lo que tocaba, y se lo ordenó al juego.",
        "[deadpan] Y Embry aprovechó para aclarar que el queso no se toma.",
        "Pappa nos escribió que saludó en el video anterior, y nadie le contestó.",
        "Pappa, hoy te contestamos. Y si pasas por Cauce Boscoso, Embry también. Pero te va a pedir un trago.",
    ]},
    {"id": "grupo", "frases": [
        "Lo difícil no es que hable un personaje. Es que hablen cinco, y cada uno sepa quién es.",
        "Frodnar es un niño. Y en este pueblo, los niños también tienen opiniones.",
    ], "gp": "frodnar", "post": _post("frodnar")},
    {"id": "grupo2", "frases": [
        "[deadpan] Embry es un adulto. Y acaba de pelearse con un niño. Y no está claro quién ganó.",
        "Luego vino el malentendido. Camilla me saludó con la mano. Yo vi otra cosa.",
    ], "gp": "camilla", "post": _post("camilla")},
    {"id": "cr1", "frases": [
        "Jan Droyt nos escribió que el video estaba muy bien, pero que las voces lo matan.",
        "[sarcastic] Lo siento, Jan. Hoy narra solo el Profeta. Pero en esa tienda hablaron cinco, y ninguno pidió permiso.",
    ]},
    {"id": "velocidad", "frases": [
        "Ahora, lo que de verdad importa. El tiempo.",
        "Le pedí a Lucan una prueba de velocidad. Yo cuento hasta tres. Él contesta. Y el cronómetro corre.",
    ], "gp": "velocidad", "post": _post("velocidad")},
    {"id": "medida", "frases": [
        "Uno coma tres segundos.",
        "Medimos todas las respuestas de la grabación, sin cortar nada. La más rápida, uno coma tres segundos. La más lenta, cuatro. Y la mitad, en tres segundos o menos.",
        "No es instantáneo. Es la pausa de alguien que piensa antes de contestar.",
        "La más lenta fue el primer saludo, a todo el grupo a la vez. Y las más rápidas llegaron al final, con la plática ya andando.",
        "Pero hay algo que un cronómetro no muestra: lo puedes interrumpir. Como a una persona.",
        "Escucha cómo le corto la frase a Dorthe.",
    ], "gp": "corte", "post": _post("corte")},
    {"id": "costo", "frases": [
        "[deadpan] Dorthe se quedó a media palabra. Y no se ofendió. Todavía.",
        "Ahora, la parte que nadie cuenta. Esto no es gratis.",
        "Cada minuto de plática gasta créditos de voz. En sesenta y un minutos de pruebas, se fueron veintisiete mil cuatrocientos. Unos cuatrocientos cincuenta por minuto.",
        "Un plan de ciento treinta y un mil créditos al mes alcanza para casi cinco horas de plática. Y eso si no lo usas para nada más.",
        "Con los mods de antes podías usar voces que corren gratis en tu propia computadora. Más baratas. Pero mucho más lentas.",
        "Y en esta grabación, el saldo se terminó. Primero hubo una falsa alarma.",
    ], "gp": "saldo", "post": _post("saldo")},
    {"id": "saldo", "frases": [
        "[deadpan] Embry no sabe qué es el saldo. Nunca ha tenido.",
        "Unos minutos después, ya no fue falsa alarma.",
    ], "gp": "final", "post": _post("final")},
    {"id": "cr2", "frases": [
        "Andrés nos escribió que Skyrim es un juego basura, que se le buguea en la última parte.",
        "[sarcastic] Andrés, esto no fue un bug. Se acabó el dinero. Como a Embry, todas las noches, en la posada.",
    ]},
    # ---- ACTO NUEVO (1-dic, 2.ª y 3.ª grabación): recarga, afuera, modo listo lento → modo rápido sin cortes
    {"id": "recarga", "frases": [
        "Así que recargamos. Diez dólares. Y salimos de la tienda.",
        "Porque esto no depende de un cuarto. Funciona en la calle, en el bosque, en cualquier rincón de Skyrim.",
        "Pero afuera, algo cambió. Escucha cuánto tarda Gerdur en contestar.",
    ], "gp": "lento", "post": _post("lento")},
    {"id": "cambio", "frases": [
        "[deadpan] Casi seis segundos. Así no se platica. Así se espera el autobús.",
        "El cerebro de los personajes era un modelo grande, de los que razonan antes de hablar. Más ingenioso, pero más lento.",
        "Así que el dueño del canal lo cambió por uno más rápido. Razona menos. Pero contesta en la mitad del tiempo.",
        "Y para que lo juzgues tú, de aquí en adelante, cada plática va completa. Sin cortes.",
    ], "gp": "alvor", "post": _post("alvor")},
    {"id": "rapido1", "frases": [
        "Los nombres de Skyrim no son fáciles. Y aquí, cada personaje lleva la cuenta de cada error.",
        "[deadpan] Así que el jefe dejó de usar nombres.",
    ], "gp": "zanahoria", "post": _post("zanahoria")},
    {"id": "rapido2", "frases": [
        "Medimos veinte respuestas de esta plática, sin cortes. La más rápida, un segundo. La más lenta, menos de dos segundos y medio. Y la mitad, en uno y medio o menos.",
        "Ya no se siente como una llamada con retraso. Se siente como una plática.",
        "Aunque no todos quieren platicar.",
    ], "gp": "faendal", "post": _post("faendal")},
    {"id": "rapido3", "frases": [
        "[deadpan] Faendal nunca contestó. Puede ser un fallo de esta primera versión. O puede ser un elfo ofendido. Todavía no lo sabemos.",
        "Y hay algo que un cronómetro no mide: se hablan entre ellos.",
    ], "gp": "trabajo", "post": _post("trabajo")},
    {"id": "rapido4", "frases": [
        "Nadie escribió ese chiste. Se lo inventaron ahí mismo, entre ellos.",
        "Y luego, el jefe propuso ir a la posada.",
    ], "gp": "millonario", "post": _post("millonario")},
    {"id": "rapido5", "frases": [
        "[deadpan] Casi cincuenta segundos de plática, y ni una pausa incómoda. Salvo la de la cartera del jefe.",
        "Y para terminar, una pregunta seria.",
    ], "gp": "pollo", "post": _post("pollo")},
    {"id": "compartir", "frases": [
        "¿Y tú lo vas a poder probar? Sí.",
        "El dueño del canal la sigue desarrollando, y la va a compartir. Y no necesitas una computadora poderosa, ni una buena tarjeta de video: todo pasa en la nube. Si te corre Skyrim y tienes internet, te corre esto.",
        "Eso sí: usa un servicio de pago, y no es barato. Lo que pagas es la velocidad.",
        "Y vas a poder elegir entre dos modos. Uno rápido, como el de la calle. Y otro más inteligente, pero más lento.",
        "Esta es la primera versión. Salió en una tarde. Y se nota: a veces un personaje no contesta, a veces repite una frase, y a veces se queda sin saldo.",
        "Pero va a mejorar mucho. Lo siguiente: darles órdenes con tu voz. Ve y golpea a ese hombre. Siéntate allá. O, ataquen al pollo.",
        "Y tú decides por dónde empieza. ¿Qué habitante de Skyrim quieres que hable primero? Déjalo en los comentarios.",
    ]},
    {"id": "futuro", "frases": [
        "Y esto no es solo cosa de mods.",
        "En enero del año pasado, Nvidia presentó compañeros con inteligencia artificial para PUBG y para inZOI, que te escuchan y actúan por su cuenta.",
        "Ubisoft enseñó un experimento, Teammates: un juego de disparos donde a tus compañeros les das órdenes con tu voz.",
        "Y Todd Howard, el jefe de The Elder Scrolls, dijo este año que Bethesda está siendo increíblemente cautelosa con la inteligencia artificial, y que no la usa para generar nada.",
        "[deadpan] Así que si quieres platicar con un nórdico borracho en tiempo real, no esperes a The Elder Scrolls Seis. Ya lo hace un mod. En un juego de dos mil once.",
        "Xelian nos escribió que la IA hay que usarla como herramienta, no como creadora. Y aquí, es justo lo que pasa.",
        "La personalidad de Embry está escrita en una página: borracho, gorrón, valiente solo cuando ya tomó. La IA no inventa quién es. Solo le presta la voz.",
        "Y Brian nos escribió que Skyrim está lleno de historias que merecen más que tops.",
        "Pues hoy no hubo ningún top. Hubo una tienda en Cauce Boscoso, cinco vecinos de Skyrim, y un queso.",
    ]},
    {"id": "cierre", "frases": [
        "Todos los comentarios se leen. Incluso los que escribiría Embry, pidiendo una moneda.",
        "Si esto te voló la cabeza, suscríbete. Nos faltan menos de tres mil para los diez mil.",
        "Y un aviso rápido. Muy pronto, el dueño del canal va a abrir un segundo canal, solo de gameplays jugando con inteligencia artificial, como los que antes hacía aquí. Cuando esté listo, lo anunciamos.",
        "[deadpan] Embry ya pidió ser el primer invitado. Con una condición: que no falte el hidromiel. Nos vemos en Tamriel.",
    ]},
]
