# -*- coding: utf-8 -*-
"""Crónicas del gaming — «Película de ZELDA: lo que REVELA su primer tráiler» (título provisional, 19-dic-2026).
Radar 19-dic (urgencia 7/10) + el usuario: «sí, prepara el video de Zelda». Fórmula vigente 18-dic
(canales/formula/cronicas_gaming.md): Zelda + VEREDICTO por punto + SIN bloque de contexto tras el gancho.
Datos: investigacion.md (subagente Opus 19-dic; cada dato con fuente y OFICIAL/PRENSA/RUMOR). Solo se dice como hecho lo OFICIAL;
lo de Deadline va como «según Deadline»; los rumores de las filtraciones, como pistas que el tráiler confirma o no.
Hecho: Nintendo Direct de la película el mar 22-dic 6:00 PT (8:00 CDMX), anunciado por Nintendo of America en X (18-dic).

DOS TIEMPOS:
  · BASE (se voza el 19-21 dic): escenas «fans_*», «quienes», «equipo», «fechas», «intentos», «cierre».
    Cada «fans_*» termina en su planteamiento; el VEREDICTO (1-2 frases) se AÑADE AL FINAL de su lista el 22-dic (índices
    nuevos: no cambia el texto de las frases ya vozadas, tts_gen salta lo existente).
  · DIRECT (22-dic, tras verlo): «intro» (gancho = la mejor imagen del tráiler) y «d1…dN» (lo que reveló, con sello FIEL/
    CAMBIÓ/NUEVO frente al juego) van ANTES de las base; ver PENDIENTE_DIRECT abajo.
§R28: nada repetido de navi_secretos/oot_*; §R46: comentarios nuevos se revisan el 22-dic (0 nuevos el 19-dic).
"""

TITULO = "Película de ZELDA: lo que REVELA su primer tráiler"
ARCHIVO = "zelda_pelicula"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 88
# Voz del canal: Carlos Aguilar (ElevenLabs), turbo. Sin [whispers] ni [excited] (regla 2-nov).
VOZ = dict(motor="elevenlabs", voice_id="8MeTTgXVwMEhRVfblXOj", modelo="eleven_v4_turbo", idioma="es",
           referencia="C:/FabricaAnimaciones/videos/_muestras_voz_gaming/05_carlos_aguilar.mp3", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"))
VOZ_POR_FRASE = {}
FONETICA = {}
CER_MAX_POR_FRASE = {"fans_ganon_3": .02, "d3_1": .02}   # 22-dic d3_1: Whisper escribe «sheika»/«Beetle»   # 19-dic: Whisper oye «Zelda» → «celda»; el resto exacto
TAIL_MAX_POR_FRASE = {}
GAP_MAX_POR_FRASE = {}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={'scene-002': 0.04, 'scene-003': 0.04, 'scene-010': 0.04, 'scene-019': (0.0, 0.06, 0.0, 0.06), 'scene-020': 0.04, 'scene-028': 0.04, 'scene-029': 0.04, 'scene-032': 0.04, 'scene-033': (0.0, 0.24, 0.0, 0.0), 'scene-034': (0.0, 0.24, 0.0, 0.0), 'scene-038': 0.04, 'scene-040': 0.04, 'scene-042': 0.04, 'scene-045': (0.0, 0.06, 0.0, 0.06), 'scene-047': (0.0, 0.06, 0.0, 0.06), 'scene-049': 0.04, 'scene-053': (0.19, 0.122, 0.11, 0.183), 'scene-054': (0.0, 0.12, 0.125, 0.108), 'scene-056': 0.04, 'scene-057': 0.04},   # 22-dic de plan_clips.py (048 cambió a CINE: sin recorte)
    yt=dict(sufijo="", min_s=30, max_min=1300, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 40
# Sin Lyria: banda sonora OFICIAL de Zelda (regla del 23-oct).
LYRIA = dict(estilo="", escenas={})

# 22-dic, tras ver el Direct (orden final: intro → d1..dN → fans_* → quienes → equipo → fechas → intentos → cierre):
PENDIENTE_DIRECT = [   # HECHO el 22-dic: escenas intro, d1, d2, d3 y veredictos al final de cada fans_*
    "intro: la imagen más fuerte del tráiler + «tú la viste hoy» + promesa (qué es fiel y qué cambió); sin contexto.",
    "d1..dN: cada revelación con minuto del Direct, comparada con el juego (sello FIEL / CAMBIÓ / NUEVO).",
    "veredicto al final de cada fans_* (CUMPLIÓ / NO / SIGUE EN EL AIRE).",
    "quienes: 1 frase de cómo se ven Link y Zelda en el tráiler.",
    "fechas: si el Direct cambia o confirma el 30 de abril.",
]

ESCENAS = [
    # ---------------- DIRECT (22-dic; fuente: Direct oficial vCSXGgZgC1g, subtítulos + cuadros en medios/direct/) ----------------
    {"id": "intro", "frases": [
        "[serious] Un castillo blanco en medio del valle. Una Luna de Sangre. Y un Link rubio, de orejas puntiagudas, con la espada en la mano.",
        "[impressed] Nintendo por fin enseñó el primer tráiler de la película de Zelda. Y Miyamoto lo presentó en persona.",
        "[curious] Te digo qué sacaron del juego tal cual, qué es nuevo, y qué contestó de lo que los fans llevan años preguntando.",
    ]},
    {"id": "d1", "frases": [   # Direct 3:00-3:20 (Miyamoto); tráiler 2:00-2:20 (la voz en off)
        "[serious] Lo más importante no salió en el tráiler. Lo dijo Miyamoto justo después.",
        "La Trifuerza representa tres virtudes: sabiduría, poder y valor. Y en la película, cada una es un personaje. Sabiduría es Zelda, poder es Ganondorf, y valor es Link.",
        "[thoughtful] Según Miyamoto, la película cuenta cómo despierta cada uno de los tres. Y eso viene directo de los juegos: desde Ocarina of Time, la Trifuerza se parte justo entre ellos.",
    ]},
    {"id": "d2", "frases": [   # tráiler 0:58-2:50 (cuadros revisados en medios/direct/hoja_*.jpg)
        "[impressed] Lo segundo: el mundo. En dos minutos de tráiler caben pedazos de casi todo Hyrule.",
        "Una Luna de Sangre, roja, igual a la de Breath of the Wild. Y una espada clavada en su pedestal, en medio de unas ruinas.",
        "[curious] Y ojo aquí: islas de roca flotando entre las nubes. Eso no es de un Zelda cualquiera: viene directo del último juego, el de las islas en el cielo.",
        "Y desfilan los pueblos: un goron de piedra, un rito de plumas rojas, la ciudad de los zora, toda de agua y azul, y un desierto lleno de ruinas.",
    ]},
    {"id": "d3", "frases": [   # Direct 4:25-6:20 (Wes Ball y Miyamoto)
        "[serious] Lo tercero: caras nuevas. Wes Ball, el director, presentó a los que salen en el tráiler.",
        "Impa, la sheikah que protege a Zelda, es Dichen Lachman. Y Beedle, el mercader de la mochila gigante, es Simon Helberg, el Howard de The Big Bang Theory.",
        "[playful] Y en el tráiler pasa un mercader con una mochila enorme por en medio del mercado. Tú dime si no es él.",
        "[serious] Y el rey Rhoam, el mismo nombre del rey de Breath of the Wild, lo interpreta Sam Neill, el de Jurassic Park. Miyamoto contó que murió después de terminar el rodaje, y le dedicó unas palabras de respeto.",
    ]},
    # ---------------- BASE: lo que esperaban los fans (veredicto al final de cada una, 22-dic) ----------------
    {"id": "fans_voz", "frases": [
        "[serious] El miedo número uno de los fans: que Link hable.",
        "[thoughtful] En casi cuarenta años de juegos de Nintendo, Link nunca ha dicho una frase completa. Gritos, suspiros, y ya. Eres tú quien habla por él.",
        "[curious] Y no lo dice cualquiera. Takaya Imamura, el que fue director de arte de Majora's Mask, escribió que si Link habla, la magia de Zelda se podría esfumar.",
        "[deadpan] Wes Ball, el director, contestó la pregunta con tantas vueltas que cada quien entendió lo que quiso.",
        "[deadpan] ¿Y en el tráiler? Link corre, pelea y pone cara seria. Pero no dice ni una palabra en cámara. Esa sigue en el aire.",
    ]},
    {"id": "fans_juego", "frases": [
        "[curious] La segunda gran pregunta: ¿qué juego están adaptando?",
        "Miyamoto dijo que es una película original, hecha con las historias e ideas de cuarenta años de la saga.",
        "[mischievously] Pero en noviembre de 2025, unos curiosos grabaron el rodaje desde lejos en Nueva Zelanda. Y los fans se pusieron a buscar pistas cuadro por cuadro.",
        "Primera pista: Zelda vestida de aventurera, toda de azul, como en Breath of the Wild. Segunda: Link con la túnica verde clásica. Y tercera: una silla de montar con la Trifuerza grabada.",
        "[deadpan] Dos días después, Nintendo publicó sus propias fotos, y Miyamoto pidió que los dejaran trabajar en paz. Traducción: ya bájenle.",
        "[impressed] Y el tráiler le da la razón a Miyamoto: no adapta un solo juego. Mezcla Breath of the Wild, Tears of the Kingdom y el Hyrule de siempre. Y la pista del rodaje se cumplió: Zelda sale de azul.",
    ]},
    {"id": "fans_ganon", "frases": [
        "[serious] La tercera: el villano.",
        "Durante meses, Nintendo no dijo quién sería Ganondorf. Pero se filtró un nombre: Uli Latukefu, un actor australiano de casi dos metros.",
        "[curious] Y la pista más grande la dio el propio Miyamoto: la Trifuerza tiene un papel en la historia.",
        "[thoughtful] Y en cualquier Zelda, si aparece la Trifuerza, aparece el que la quiere completa.",
        "[serious] Y en el Direct se confirmó con todas sus letras: Wes Ball presentó a Uli Latukefu como su poderoso Ganondorf gerudo.",
    ]},
    {"id": "fans_musica", "frases": [
        "[curious] La cuarta pregunta no se ve, se oye.",
        "[thoughtful] Esta melodía la reconoces en tres notas. La compuso Koji Kondo en 1986.",
        "[serious] Y Nintendo no ha dicho quién hace la música de la película. Ni siquiera si va a sonar el tema de siempre.",
        "[thoughtful] ¿Y en el Direct? Ni una palabra sobre la música. Esta sigue en el aire.",
    ]},
    # ---------------- BASE: quiénes son ----------------
    {"id": "quienes", "frases": [
        "[serious] Ahora, la pareja que vas a ver en abril.",
        "Zelda es Bo Bragason, actriz inglesa de la serie Renegade Nell. Y de niña ya había pisado un videojuego: hizo la captura de movimiento de Luna niña en Kingsglaive, la película de Final Fantasy quince.",
        "Y a Link lo interpreta un chavo inglés, Benjamin Evan Ainsworth. Y ya trabajó para Disney: fue Pinocho en la película de imagen real.",
        "[playful] Tenía ocho años cuando salió Breath of the Wild. Y conoció la saga viendo partidas en YouTube. Como tú, pero con contrato.",
        "[deadpan] Cuando se anunciaron, internet hizo lo de siempre. Que si Zelda parecía campesina, que si Link sin peluca rubia no era Link.",
        "[playful] Pues para los que se quejaron: en el tráiler Link sale rubio y de orejas puntiagudas. Y Zelda, de trenza y vestido azul.",
    ]},
    # ---------------- BASE: quién la hace ----------------
    {"id": "equipo", "frases": [
        "[serious] Detrás de cámaras, la apuesta es seria.",
        "La dirige Wes Ball, el de Maze Runner y El reino del planeta de los simios. Cuando lo contrataron, dijo que su sueño era hacer un Miyazaki de imagen real.",
        "[impressed] La producen Miyamoto y Avi Arad, el productor de Iron Man. Y aquí está lo raro: Nintendo paga más de la mitad. Sony pone el resto y la lleva a los cines.",
        "[thoughtful] Se filmó en Nueva Zelanda, el país de El Señor de los Anillos. De noviembre de 2025 a abril de 2026.",
    ]},
    # ---------------- BASE: la fecha y la vara de Mario ----------------
    {"id": "fechas", "frases": [
        "[curious] Y la fecha ya bailó dos veces.",
        "Primero era el 26 de marzo de 2027. Luego la mandaron al 7 de mayo, para hacerla lo mejor posible. Y en mayo de 2026 la adelantaron una semana.",
        "[playful] Se estrena el 30 de abril de 2027 en todo el mundo. En México, justo el Día del Niño. Buena excusa para llevar a tus hijos, o para que te lleven a ti.",
        "[serious] Y la vara está altísima. La película de Mario recaudó unos mil trescientos sesenta millones de dólares, y la de Super Mario Galaxy pasó los mil millones.",
        "[thoughtful] Pero esas eran animadas. Zelda es la primera vez que Nintendo se juega todo con actores de carne y hueso.",
        "[serious] Y el tráiler lo deja en pantalla: 30 de abril de 2027, en cines y en IMAX.",
    ]},
    # ---------------- BASE: cuarenta años de intentos ----------------
    {"id": "intentos", "frases": [
        "[curious] Y no es el primer intento. Es el primero que llega.",
        "En 1989 Link tuvo caricatura, y su frase más famosa era un «Excuse me, princess» que todavía da pena ajena.",
        "En 2007, un estudio le enseñó a Nintendo una película animada por computadora. Nintendo dijo que no.",
        "[mischievously] En 2008, un tráiler de imagen real le dio la vuelta al mundo. Era una broma del primero de abril.",
        "[deadpan] Y en 2015 se habló de una serie de Netflix. Iwata, el presidente de Nintendo, dijo que esa información no era correcta.",
        "[thoughtful] Así que este Direct es la primera vez, en casi cuarenta años, que Nintendo te enseña a Link de carne y hueso, en movimiento.",
    ]},
    {"id": "cierre", "frases": [
        "[curious] Ahora te toca a ti. ¿Link debe hablar en la película, sí o no? Te leo en los comentarios.",
        "[playful] Y si quieres saber qué esconde el hada que lo acompañaba, aquí tienes los secretos de Navi. Suscríbete, que de aquí a abril esto apenas empieza. Nos vemos pronto.",
    ]},
]
