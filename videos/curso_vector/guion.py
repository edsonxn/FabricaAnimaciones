# -*- coding: utf-8 -*-
"""PIEZA DE EJEMPLO DEL CURSO «Videofábrica IA», estilo vector. NO va a ningún canal: no se sube ni se programa.
Imagen: escena.js con nucleo/curso2d (no usa escenas.py).

DATOS VERIFICADOS (27-dic-2026):
- Conjetura del panal: Varrón la menciona en el 36 a. C.; Thomas C. Hales la demostró en 1999 (arXiv math/9906042, «The Honeycomb Conjecture»).
- Perímetro para la misma área A: triángulo 4,559·√A; cuadrado 4·√A; hexágono 3,722·√A → el hexágono gasta 6,9 % menos que el cuadrado y 18,4 % menos que el triángulo (cuenta propia; la pared se comparte igual en los tres).
- La cera cuesta mucha miel (alrededor de 8 a 1, cifra común sin fuente primaria: la voz no da el número; NPR, «What is it about bees and hexagons?»).
"""
TITULO = 'Por qué las abejas hacen hexágonos'
ARCHIVO = "curso_vector"
ESTILO_VISUAL = "curso2d_vector"
DURACION = None
BPM = 110
SUBTITULOS = False
VOZ = dict(motor="elevenlabs", voice_id="3QkWPKtPhtG7qje5lcqN", por_cuenta={4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0)
FONETICA = {}
MEZCLA = dict(musica=-22.0, sfx=-21.0)
ESCENAS = [
    {"id": "p", "pre": 0.35, "post": 1.6, "frases": [
        'Las abejas usan una forma que a las matemáticas les costó dos mil años justificar.',
        'Fabricar cera les cuesta carísimo, así que la pared que sobra es comida perdida.',
        'Con círculos quedan huecos. Con triángulos, cuadrados o hexágonos, no.',
        'Pero para guardar la misma miel, el hexágono gasta siete por ciento menos pared que el cuadrado, y dieciocho menos que el triángulo.',
        'Un romano ya lo sospechaba en el año treinta y seis antes de Cristo. La prueba completa llegó en mil novecientos noventa y nueve: no hay forma mejor.',
    ]},
]
