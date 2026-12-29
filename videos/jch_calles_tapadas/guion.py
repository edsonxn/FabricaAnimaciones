# -*- coding: utf-8 -*-
"""Reel VERTICAL (~60 s) para el perfil PERSONAL de Facebook de Edson: queja de las calles tapadas todas a la vez en Juchipila (institución, sin nombres ni partidos).
Voz = clon de Edson PLANA. Sin subtítulos quemados. FUENTES frase por frase: investigacion.md.
ESTADO DEL GUION: v1 EN ESPERA DEL SÍ DE EDSON → no grabar la voz antes. Publicar necesita OTRO sí."""
TITULO = "Juchipila: todas las calles tapadas a la vez"
ARCHIVO = "jch_calles_tapadas"
ESTILO_VISUAL = "documental"
FORMATO = "vertical"
DURACION = None
BPM = 240
GAP = 0.16
SUBTITULOS = False
TRANSICIONES = [("continua", 0.4)] * 6
MEZCLA = dict(musica=-21.0, sfx=-22.0, fx=-12.0)
VOZ = dict(motor="elevenlabs", voice_id="3QkWPKtPhtG7qje5lcqN",
           por_cuenta={2: "GUEeiSJYQQdbv0NJ86Im", 3: "hCU4QZdzzUliy58ezPBz", 4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0,
           sin_etiquetas=("laugh", "amused", "warm", "serious", "calm", "whisper", "excit"))
FONETICA = {}
CER_MAX_POR_FRASE = {}
ESCENAS = [
    {"id": "gancho", "pre": 0.2, "frases": ["En Juchipila ya no manejas. Juegas al laberinto."]},
    {"id": "todas", "frases": ["Que arreglen una calle, qué bueno. El problema es cuando las tapan todas a la vez."]},
    {"id": "mapa", "frases": ["Mira. Constitución y Santa María: cerradas, mínimo un par de meses. Y luego me tocó que también taparan Bonifacio Falcón y Quezada Escobedo. O sea, taparon la calle, y también el desvío."]},
    {"id": "manana", "frases": ["Ahora hazlo en la mañana, con todo el mundo rumbo a la escuela y al trabajo. Y a pie, peor. La norma pide un metro ochenta de paso para el peatón. Aquí el paso seguro es persignarse."]},
    {"id": "plan", "frases": ["En su plan, este gobierno prometió un reglamento de movilidad. Y movilidad sí hay: nos traen dando vueltas."]},
    {"id": "idea", "frases": ["Yo digo: acaben una y luego abran la otra. Y si a fuerza tienen que ser dos, que la segunda no sea por donde nos mandaron a dar la vuelta."]},
    {"id": "cierre", "frases": ["¿Cuál calle está tapada por tu casa, y desde cuándo? Coméntala. A ver si entre todos encontramos la salida."]},
]
SFX_ELEVEN = {}
