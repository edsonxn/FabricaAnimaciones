# -*- coding: utf-8 -*-
"""«La flor que no se rindió»: video de Edson para el concurso Caxcan Pro 2027 (Cañón de Juchipila). Horizontal, ~2:50, 100 % 3D, su voz.

FUENTES (1-ene-2027):
- Las Ventanas: INAH, zona arqueológica (apogeo 700-1200 d. C.; ciudadela, terrazas, pirámide, juego de pelota, monolitos, muro del risco
  con huecos); última ocupación caxcana. Por eso la voz dice «hace más de ochocientos años» y no da un año.
- Mixtón: rebelión 1540-41, peñol entre Juchipila y Apozol; cayó a fines de 1541 o inicios de 1542 → «hace casi cinco siglos».
  Caxcanes esclavizados, pueblos arruinados; refundación hacia 1542-43 con los que bajaron de paz.
- Xúchitl: iniciativa de declaratoria, Gaceta Parlamentaria de Zacatecas 0162, 2-oct-2014, págs. 18-23: ofrenda de incienso y flores de
  xacalaxúchitl a Xochipilli; chirimía, huéhuetl y teponaztle; la inicia GENERALMENTE la mujer de mayor edad de la Hermandad, con el
  tlapaleoliztle, pañolón rojo cuadrado de un metro; baila en círculo y lo entrega a un varón, y así alternando; vestidos de manta blanca a
  media pierna con flores de xacalaxúchitl pintadas; xacalaxúchitl = la flor más llamativa y abundante de la región en junio; los
  naturales guardaron la tradición «bajo el manto de la clandestinidad». Explanada de la parroquia de San Francisco de Asís.
- xacalaxúchitl / cacaloxóchitl = Plumeria rubra, flor de mayo.
- El nombre de Juchipila: ligado a la flor; la traducción exacta se discute → «un pueblo con nombre de flor».
"""
TITULO = "La flor que no se rindió"
ARCHIVO = "caxcan_flor"
ESTILO_VISUAL = "documental"
DURACION = None
BPM = 240
GAP = 0.9
SUBTITULOS = False
MEZCLA = dict(musica=-17.0, sfx=-22.0, fx=-14.0)
VOZ = dict(motor="elevenlabs", voice_id="3QkWPKtPhtG7qje5lcqN",
           por_cuenta={2: "GUEeiSJYQQdbv0NJ86Im", 3: "hCU4QZdzzUliy58ezPBz", 4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0,
           sin_etiquetas=("laugh", "amused", "warm", "serious", "calm", "whisper", "excit"))
FONETICA = {"xacalaxúchitl": "sacalasúchitl"}      # 1-ene: suena igual que «Xúchitl» (súchitl), como se dice en el pueblo
CER_MAX_POR_FRASE = {"hoy_0": .08, "danza_1": .02, "danza_3": .04}   # solo cambia cómo se ESCRIBE lo oído: súchitl, teponastle
TAIL_MAX_POR_FRASE = {"hoy_1": .5, "danza_2": .52}

ESCENAS = [
    {"id": "hoy", "pre": 4.0, "post": 2.5, "frases": [
        "Cada junio, en el cañón de Juchipila, se abre una flor. Se llama xacalaxúchitl.",
        "Abajo va el río. A los lados, la sierra de Morones y la de Nochistlán. Y en medio, un pueblo con nombre de flor.",
    ]},
    {"id": "ciudad", "pre": 1.5, "post": 3.0, "frases": [
        "Pero la historia empieza allá arriba, en el Cerro de las Ventanas. Hace más de ochocientos años, ahí hubo una ciudad.",
        "Terrazas llenas de casas. Una pirámide. Un juego de pelota.",
        "Y en el risco, un muro de piedra con huecos que todavía miran al valle.",
    ]},
    {"id": "guerra", "pre": 1.5, "post": 4.0, "frases": [
        "Hace casi cinco siglos llegó la conquista. Los caxcanes se levantaron contra los abusos, y se hicieron fuertes en el peñol del Mixtón.",
        "Resistieron. Pero el peñol cayó.",
        "Quedaron pueblos en ruinas. A muchos se los llevaron como esclavos.",
        "Parecía que aquí ya no iba a florecer nada.",
    ]},
    {"id": "danza", "pre": 2.0, "post": 3.0, "frases": [
        "Los que quedaron bajaron al valle. Y guardaron su danza, a escondidas.",
        "Por eso, cada junio, vuelve a sonar la chirimía. Y le contesta el teponaztle.",
        "Casi siempre abre el baile la mujer de más edad. Levanta un pañolón rojo, da la vuelta, y lo entrega.",
        "Es el Xúchitl. La fiesta de las flores.",
    ]},
    {"id": "cierre", "pre": 1.0, "post": 7.0, "frases": [
        "La ciudad se cayó. La guerra se perdió. La danza sigue.",
        "Si naciste en este cañón, un día te va a tocar a ti el pañolón. No lo dejes caer.",
    ]},
]

# Musica NUEVA (la de caxcan_mixton ya salio en un video publico y el concurso pide obra inedita).
# Generarla cuando la toma completa tenga sus tiempos definitivos (2:40-2:50).
LYRIA = dict(
    estilo=("Intimate cinematic score for a poetic short film about a canyon in western Mexico and one flower falling through its "
            "history: chirimia-like folk oboe, clay flute, teponaztli and huehuetl log drums, rain stick, seed rattles, warm low "
            "strings. A simple five-note motif for the flower returns in every section. Earthy, human, never pop, no drum kit, "
            "no electronic beats; keep the middle calm so a narrator sits on top."),
    escenas={
        "hoy": ("Dawn over the canyon today: solo clay flute plays the five-note flower motif over warm quiet strings.", 3),
        "ciudad": ("An ancient city assembles stone by stone: teponaztli pulse builds layer by layer, proud and bright.", 6),
        "guerra": ("War and darkness: deep huehuetl heartbeat, cold low strings, the motif almost dies, one breath of silence at the end.", 5),
        "danza": ("The flower dance survives: chirimia and huehuetl in a joyful circular dance, rattles, the motif in full bloom.", 8),
        "cierre": ("Tender farewell: the dance softens, the clay flute plays the motif one last time and rests.", 3),
    },
)
