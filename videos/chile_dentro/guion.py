# -*- coding: utf-8 -*-
"""PRUEBA DE 30 s del estilo nuevo de Kuriox (14-dic-2026, RGC §R75): ACUARELA PINTADA A MANO POR CÓDIGO (la del cachalote,
videos/ballena_estomago/, docs/estilo_acuarela_pincel.md) con la vara de calidad de §R75: manos bien construidas, movimiento
con anticipación/arcos/asentamiento, efectos en capas. Es el GANCHO del siguiente largo:
«¿Qué pasa DENTRO de ti si comes el chile MÁS picante del mundo?».

Por qué este tema (métricas 90 d, 14-dic): la fórmula «¿qué pasa DENTRO de tu cuerpo si…?» en acuarela retiene 42,5 % (chicle_dentro)
contra 14 % del kit plano (utiles_escolares); oxígeno 57,8 %. Objeto cotidiano + mito (agua vs. leche) + público mexicano.

Datos (verificados):
  - Pepper X: chile más picante del mundo según Guinness (oct-2023), 2 693 000 unidades Scoville (Ed Currie, PuckerButt).
    Jalapeño: 2 500-8 000 SHU → Pepper X pica cientos de veces más.
  - La capsaicina no quema: activa el receptor TRPV1 de los nervios, el mismo que se enciende con calor de más de ~43 °C, y el
    cerebro lee «fuego» (Caterina et al., Nature 389:816, 1997, doi:10.1038/39807; Nobel de Medicina 2021, David Julius).
    La lengua no sube de temperatura.
  - Reacción: lagrimeo, moco, sudor y enrojecimiento = respuestas de defensa al «calor» falso.
"""

TITULO = "¿Qué pasa DENTRO de ti si comes el chile MÁS picante?"
ARCHIVO = "chile_dentro_prueba"
ESTILO_VISUAL = "documental"      # escenas que dibujan el cuadro entero (kit acuarela.py; docs/estilo_acuarela_pincel.md)
DURACION = None
BPM = 88
GAP = 0.3
FPS = 24                          # la tinta «hierve» a 12 fps (en dos)
# Voz del canal desde el 8-dic (Marto; el usuario la eligió entre 4 muestras). Corchetes suaves: nunca susurros ni excitado.
VOZ = dict(motor="elevenlabs", voice_id="ojGau167OE7nUATM1xDa", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"))
FONETICA = {}
ALIAS_QA = {"curie": "kuri", "kurri": "kuri", "curi": "kuri"}
MEZCLA = dict(musica=-22.0, sfx=-24.0, fx=-9.0)
SUBTITULOS = False
MUSICA = {}
TRANSICIONES = [("continua", 0.3)]

LYRIA = dict(
    estilo="Playful hand-made animated storybook score: marimba, pizzicato strings, felt piano, light Mexican guitar and a "
           "comic tuba; curious and cheeky, watercolour cartoon feel. Sparse, low in the mix for a narrator. Instrumental only.",
    escenas={"gancho": ("Cheeky Mexican kitchen comedy that heats up: spicy mariachi-flavoured build, a sudden comic freeze, "
                        "then a curious mysterious ending as we dive into the tongue.", 4)},
    tramos=[(["gancho"], "Begin softly. End on a curious suspended note.")],
)

ESCENAS = [
    {"id": "gancho", "pre": 0.4, "post": 1.2, "frases": [
        "Imagina que muerdes el chile más picante del mundo. [short pause] Uno que pica cientos de veces más que un jalapeño.",
        "En dos segundos te arde la boca, te lloran los ojos, te escurre la nariz y sudas como si estuvieras dentro de un horno.",
        "Pero aquí viene lo raro: [short pause] tu boca no se está quemando. Ni un solo grado. Es un engaño.",
        "Y para descubrir quién te está engañando, Kuri se va a meter en tu lengua.",
    ]},
]
