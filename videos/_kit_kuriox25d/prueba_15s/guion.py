# -*- coding: utf-8 -*-
"""PRUEBA DE 15 s del KIT 2.5D de Kuriox (Ajolote, 22-dic-2026). Acuarela del cachalote + vara §R75, ahora en CAPAS con
profundidad: las piezas pintadas viven en un espacio 3D (nucleo/acuarela25d.py) y la cámara se mueve entre ellas.
Proceso típico del canal (lo que pasa DENTRO de algo cotidiano): «¿Por qué revienta una palomita?».

Datos (verificados, los únicos que salen en pantalla):
  - Humedad ideal del grano ≈ 14 % (Gökmen 2004, «Effects of moisture content and popping method on popping characteristics of
    popcorn», J. Food Engineering 65:357-362: mejor volumen a 14 % entre 8 y 20 %).
  - El grano revienta a ≈ 180 °C (Virot y Ponomarenko 2015, «Popcorn: critical temperature, jump and sound», J. R. Soc. Interface
    12:20141247).
  - Mecanismo: el agua del endospermo se vuelve vapor, la presión rompe el pericarpio y el almidón gelatinizado se expande en
    espuma que se seca al instante.
"""

TITULO = "¿Por qué revienta una palomita? (prueba 2.5D)"
ARCHIVO = "kuriox25d_prueba"
FORMATO = "horizontal"
ESTILO_VISUAL = "documental"      # escenas que dibujan el cuadro entero (kit acuarela.py + acuarela25d.py)
DURACION = None
BPM = 96
GAP = 0.3
FPS = 24
VOZ = dict(motor="elevenlabs", voice_id="ojGau167OE7nUATM1xDa", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"))
FONETICA = {}
ALIAS_QA = {}
MEZCLA = dict(musica=-22.0, sfx=-24.0, fx=-9.0)
# «¡espuma!» termina fuerte y cae a cero en 0.3 s (medido 22-dic): no es corte, la transcripción termina completa
TAIL_MAX_POR_FRASE = {"palomita_2": 1.1}
SUBTITULOS = False
MUSICA = {}
TRANSICIONES = [("continua", 0.3)]
LYRIA = dict(estilo="Playful curious kitchen-science score, pizzicato and marimba, instrumental.",
             escenas={"palomita": ("Curious build that pops at the end.", 4)},
             tramos=[(["palomita"], "Begin softly, pop at the end.")])

ESCENAS = [
    {"id": "palomita", "pre": 0.3, "post": 0.9, "frases": [
        "¿Por qué revienta una palomita? Abramos un grano.",
        "Bajo la cáscara guarda agua: casi el catorce por ciento.",
        "A ciento ochenta grados el agua se hace vapor, la cáscara revienta… ¡y el almidón se infla como espuma!",
    ]},
]
