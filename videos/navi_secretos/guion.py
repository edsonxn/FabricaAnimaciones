# -*- coding: utf-8 -*-
"""Crónicas del gaming — «NAVI: 10 secretos que Zelda NUNCA te contó» (18-dic-2026). Fórmula del 18-dic
(canales/formula/cronicas_gaming.md, tema 1 ★): la búsqueda n.º 1 del canal sin video («navi zelda»), veredicto por punto.
Datos: investigacion.md (Iwata Asks OoT 3D 1/3, entrevista de 1999 en shmuplations, IGN Z-Files 1997, TCRF Unused Text, decomp
zeldaret/oot z_actor.c, Zelda Wiki: Navi, Tatl, Navi Trackers, Hero's Spirit; Ask the Developer vol. 24 parte 4).
Lección del análisis §R77 (canales/analisis/cronicas_gaming/2026-12-18.md): SIN bloque de contexto/reglas tras el gancho; el
sello se entiende solo sobre la imagen. §R28: nada de la Navi roja/triángulo, la medalla-Navi, el «¡Hey!» del remake.
Comentarios: 1 nuevo usable (@GastonBerjano, 14-dic, Spyro 2) → tarjeta dentro del n.º 5 con remate; 0 críticas (no se inventan).
"""

TITULO = "NAVI: 10 secretos que Zelda NUNCA te contó"
ARCHIVO = "navi_secretos"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 88
# Voz del canal: Carlos Aguilar (ElevenLabs), turbo. Sin [whispers] ni [excited] (regla 2-nov).
VOZ = dict(motor="elevenlabs", voice_id="8MeTTgXVwMEhRVfblXOj", modelo="eleven_v4_turbo", idioma="es",
           referencia="C:/FabricaAnimaciones/videos/_muestras_voz_gaming/05_carlos_aguilar.mp3", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"))
VOZ_POR_FRASE = {}
FONETICA = {"Mizuhashi": "Mizujashi", "Keese": "Kis"}
CER_MAX_POR_FRASE = {"p10_6": .03, "p10_7": .025, "p9_3": .02, "p7_1": .03}   # 18-dic: Whisper oye «hylian»→Gilean/Heian, «sin hada»→«sin nada», «Keese»(Kis)→Kiss, «es Taya»→«estalla»; el resto de la frase exacto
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
    # marcos de cada fuente (fuentes_clips.RECORTE): borde N64, medallones de KH, overlay del streamer en NTR (§R71)
    recorte_por={'scene-001': (0.0, 0.06, 0.0, 0.06), 'scene-003': (0.0, 0.06, 0.0, 0.06), 'scene-004': (0.0, 0.06, 0.0, 0.06), 'scene-007': (0.0, 0.06, 0.0, 0.06), 'scene-008': (0.0, 0.06, 0.0, 0.06), 'scene-009': (0.0, 0.06, 0.0, 0.06), 'scene-012': (0.0, 0.06, 0.0, 0.06), 'scene-013': (0.0, 0.06, 0.0, 0.06), 'scene-014': (0.0, 0.06, 0.0, 0.06), 'scene-015': (0.135, 0.0, 0.135, 0.0), 'scene-016': 0.06, 'scene-017': 0.06, 'scene-018': (0.0, 0.115, 0.34, 0.0), 'scene-019': (0.0, 0.115, 0.34, 0.0), 'scene-020': (0.0, 0.06, 0.0, 0.06), 'scene-021': (0.0, 0.06, 0.0, 0.06), 'scene-022': (0.0, 0.06, 0.0, 0.06), 'scene-023': (0.0, 0.06, 0.0, 0.06), 'scene-025': (0.0, 0.06, 0.0, 0.06), 'scene-027': (0.0, 0.06, 0.0, 0.06), 'scene-028': (0.0, 0.06, 0.0, 0.06), 'scene-029': (0.0, 0.06, 0.0, 0.06), 'scene-030': (0.0, 0.06, 0.0, 0.06), 'scene-031': (0.0, 0.06, 0.0, 0.06), 'scene-032': (0.0, 0.06, 0.0, 0.06), 'scene-033': (0.0, 0.06, 0.0, 0.06), 'scene-034': (0.0, 0.06, 0.0, 0.06), 'scene-039': (0.0, 0.06, 0.0, 0.06), 'scene-040': (0.0, 0.06, 0.0, 0.06), 'scene-042': (0.0, 0.06, 0.0, 0.06), 'scene-043': (0.0, 0.06, 0.0, 0.06), 'scene-044': (0.0, 0.06, 0.0, 0.06), 'scene-052': (0.0, 0.06, 0.0, 0.06), 'scene-057': (0.0, 0.06, 0.0, 0.06), 'scene-058': (0.0, 0.06, 0.0, 0.06)},
    yt=dict(sufijo="", min_s=30, max_min=1300, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 40
# Sin Lyria: banda sonora OFICIAL de Ocarina of Time (armar_musica_ost.py -> audio/musica.wav), regla del 23-oct.
LYRIA = dict(estilo="", escenas={})


# 18-dic §R17: "pausas" = 1,3 s de silencio tras la frase que cita el «¡Hey! ¡Escucha!» → ahí grita Navi (sfx/navi_*.mp3) sin
# encimarse con el narrador (Whisper sobre la mezcla no la oía). p4_3 «Navi lo sabía» se oía «Nadie lo sabía» → «Tu hada lo sabía».
ESCENAS = [
    {"id": "intro", "pre": 0.3, "pausas": {0: 1.3}, "frases": [
        "[serious] Esta hada te gritó «¡Hey! ¡Escucha!» durante todo Ocarina of Time. [short pause] Y su propio creador quería borrarla del juego.",
        "[curious] Veintiocho años después, Nintendo buscó voces para el remake a ciegas, sin ver los nombres. Y sin saberlo, volvió a elegir a alguien de 1998.",
        "[mischievously] Y eso ni siquiera es lo más raro que esconde Navi. Empecemos por el bosque donde la conociste.",
    ]},
    {"id": "p10", "frases": [
        "Número 10. Las hadas del Bosque Kokiri fueron un truco.",
        "[curious] La Nintendo 64 no podía con muchos personajes a la vez. Así que a cada niño Kokiri le pusieron un hada, una lucecita que se ve desde lejos.",
        "El niño aparece cuando te acercas. De lejos, solo ves su hada.",
        "[thoughtful] Y de ese truco salió la historia. Si todos los niños tienen hada, el protagonista es el único que no. Así nació el Link sin hada del principio.",
        "Hasta su nombre salió de la oficina. El que diseñó el sistema para fijar enemigos lo llamó Sistema de Navegación de Hadas. Un compañero lo resumió al instante: Navi.",
        "[deadpan] Él quería una niña hada preciosa. La consola le dio una bola de luz con alas.",
        "[serious] Y Link ni siquiera es Kokiri. El Retoño del Árbol Deku te cuenta que su madre, una hylian herida en una guerra, lo dejó de bebé en el bosque.",
        "[deadpan] El niño sin hada no era un Kokiri raro. Era un hylian adoptado. Real.",
    ]},
    {"id": "p9", "frases": [
        "En el 9, el color de Navi.",
        "Cuando fijas algo, Navi cambia de color. Y dentro del código del juego, la tabla es cortísima.",
        "Amarillo para los enemigos. Azul para la gente con la que puedes hablar. Y verde para todo lo demás. Puertas, cofres, interruptores.",
        "[amused] Y los jefes no tienen color propio. El Rey Dodongo brilla exactamente del mismo amarillo que un Keese.",
        "[deadpan] Para Navi, el jefe de una mazmorra y un murciélago son el mismo trámite. Real.",
    ]},
    {"id": "p8", "frases": [
        "Número 8. El juego de Navi en el que Navi no sale.",
        "En Japón y Corea, Four Swords Adventures de GameCube traía un modo extra llamado Navi Trackers. Conectabas varios Game Boy Advance, y era una búsqueda del tesoro.",
        "[amused] Y la que narra todo, con voz completa, es Tetra, la pirata de Wind Waker. Al principio el modo hasta se llamaba Tetra's Trackers.",
        "Lo de Navi viene de navegador, igual que el hada. [deadpan] Pero el hada no aparece por ningún lado. Real.",
    ]},
    {"id": "p7", "frases": [
        "En el 7, la teoría de que Taya es Navi.",
        "En Majora's Mask tu hada es Taya. Y en internet se repite que es Navi con otro nombre, o Navi sin memoria.",
        "Pero Taya tiene un hermano, Tael. Y ya andaba con el Skull Kid antes de que Link llegara a Termina.",
        "[amused] Y lo mejor está en Ciudad Reloj. Los niños de la banda de los Bombers la conocen por su nombre, y te preguntan qué hace Taya contigo.",
        "[deadpan] Taya tiene familia, amigos, y mala fama en su barrio. Navi no. Falso.",
    ]},
    {"id": "p6", "frases": [
        "Número 6. La pelea donde Navi te deja solo.",
        "En lo alto del Castillo de Ganon, contra Ganondorf, Navi te avisa que no puede acercarse. Que las ondas de oscuridad no la dejan.",
        "[serious] Y eso cambia la pelea más de lo que parece. En Ocarina, fijar a un enemigo depende del hada. Sin Navi, no hay a quién fijar.",
        "[amused] Y en cuanto llega la pelea contra Ganon, la bestia, vuelve como si nada. «Esta vez peleamos juntos». Real.",
    ]},
    {"id": "p5", "pausas": {3: 1.3}, "frases": [
        "En el 5, el hombre que quería borrarla. Shigeru Miyamoto.",
        "En una entrevista de 1999 dijo que el sistema de consejos de Navi era el punto más débil de todo el juego.",
        "[amused] Y que la dejaron tonta a propósito. Él la quería quitar entera, pero sin ella el juego habría sido todavía menos amable.",
        "[deadpan] O sea, cada «¡Hey! ¡Escucha!» que te desesperó estaba diseñado para desesperarte un poquito menos.",
        "Años después, Eiji Aonuma la defendió. Dijo que viajar solo es solitario y aburrido.",
        "[warm] Y hablando de saber cuándo hablar. Gastón Berjano nos dejó esto en el video de Spyro 2. «Qué buen video, te felicito».",
        "[playful] Gastón, gracias. Cinco palabras, y ninguna fue «¡Hey! ¡Escucha!». [short pause] Lo de Miyamoto, real.",
    ]},
    {"id": "p4", "frases": [
        "Número 4. Lo que Navi te iba a decir, y nunca oíste.",
        "Dentro del cartucho hay frases de Navi que el juego jamás te enseña.",
        "En el Templo de las Sombras, antes de la barca, había un aviso. «Si vas a subir, cuidado. Se ve muy vieja. ¿Quién sabe cuándo se hundirá?»",
        "[deadpan] Y se hunde. Tu hada lo sabía, y nunca te lo dijo.",
        "En la Caverna de Hielo, la pista de una sala quedó tapada por una escalera que pusieron encima. Y en el Templo del Fuego, el punto que la activa quedó un poquito demasiado alto.",
        "[amused] Y hay una frase que nadie sabe dónde iba. «Link, ¿qué tanto estás mirando?»",
        "[deadpan] Navi hablaba de más, y aun así se quedó callada justo donde servía. Real.",
    ]},
    {"id": "p3", "frases": [
        "En el 3, la despedida que nadie explicó.",
        "Al final de Ocarina, Zelda te regresa a tu infancia. Y en el Templo del Tiempo, Navi sale volando por la ventana. Nintendo nunca explicó por qué.",
        "Lo único que se sabe viene de Majora's Mask. Su prólogo cuenta que Link se fue en un viaje secreto y personal, buscando a un amigo querido.",
        "[thoughtful] Ese amigo era Navi. La historia oficial de Zelda dice que Link vagó meses buscándola, hasta perderse en el bosque que lleva a Termina.",
        "¿Y la encontró? Ningún juego lo dice. Es un cabo suelto que Nintendo dejó abierto hace veintiséis años.",
        "[serious] Que la buscó, real. Que la encontró, nadie lo sabe. A medias.",
    ]},
    {"id": "p2", "frases": [
        "Número 2. Navi estaba celosa de Zelda.",
        "En 1997, a Miyamoto le preguntaron si Link tenía novia. Y contestó que Navi estaba celosa de Zelda. Que dentro de la historia, Navi sentía algo por Link.",
        "[curious] Y en el manga oficial de Ocarina, cuando se despiden, Navi se lo dice. «Link, te quiero».",
        "[thoughtful] Ahora vuelve a ver la escena del jardín del castillo, cuando conoces a Zelda, con Navi dando vueltas encima de ti.",
        "[deadpan] El juego nunca lo dice en voz alta. El creador, sí. A medias.",
    ]},
    {"id": "p1", "pausas": {4: 1.3}, "frases": [
        "[serious] Y el número 1. [short pause] La voz que volvió sin que nadie lo supiera.",
        "Para el remake de Switch 2, Nintendo hizo las audiciones de las voces japonesas a ciegas. Escuchaban sin saber quién era cada actor.",
        "[impressed] Y cuando vieron los nombres, uno de los elegidos había hecho el mismo personaje en la Nintendo 64. Aonuma contó que nadie lo vio venir.",
        "En esa misma charla dijeron que el «¡Escucha!» de Navi era de lo que absolutamente no querían cambiar.",
        "[curious] Nintendo nunca dijo de qué personaje se trataba. Pero los fans compararon las voces, y apuntan a una sola. Kaori Mizuhashi, la de los gritos de Navi en 1998.",
        "[deadpan] Que una voz de 1998 volvió, real. Que sea Navi, Nintendo no lo ha confirmado. A medias.",
        "[thoughtful] Pero si es ella, después de veintiocho años, Navi por fin regresó.",
    ]},
    {"id": "cierre", "frases": [
        "[curious] Ahora te toca a ti. ¿Navi era insoportable, o la extrañaste en Majora's Mask? Te leo en los comentarios.",
        "[playful] Y si quieres más de Ocarina, aquí tienes los 12 mitos del recreo que resultaron ser reales. Suscríbete, que Hyrule todavía esconde muchas cosas. Nos vemos pronto.",
    ]},
]
