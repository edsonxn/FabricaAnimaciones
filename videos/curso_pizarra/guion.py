# -*- coding: utf-8 -*-
"""PIEZA DE EJEMPLO DEL CURSO «Videofábrica IA», estilo pizarra. NO va a ningún canal: no se sube ni se programa.
Imagen: escena.js con nucleo/curso2d (no usa escenas.py).

DATOS VERIFICADOS (27-dic-2026):
- Eratóstenes, jefe de la biblioteca de Alejandría, c. 240 a. C.; 7,2° = 1/50 de círculo; 5 000 estadios entre Siena y Alejandría → 250 000 estadios (American Physical Society, «This Month in Physics History», jun-2006).
- El largo del estadio se discute: con el egipcio (157,2 m; 515,7 pies) son ≈ 39 300-39 400 km; con el olímpico (176-185 m), 44 000-46 000 km. Por eso la voz dice «si usó el estadio egipcio, unos cuarenta mil».
- Circunferencia polar de la Tierra: 40 008 km (WGS84; NASA Earth Fact Sheet, radio polar y ecuatorial).
"""
TITULO = 'Medir la Tierra con un palo'
ARCHIVO = "curso_pizarra"
ESTILO_VISUAL = "curso2d_pizarra"
DURACION = None
BPM = 100
SUBTITULOS = False
VOZ = dict(motor="elevenlabs", voice_id="3QkWPKtPhtG7qje5lcqN", por_cuenta={4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0)
FONETICA = {}
MEZCLA = dict(musica=-22.0, sfx=-21.0)
ESCENAS = [
    {"id": "p", "pre": 0.35, "post": 1.6, "frases": [
        'Hace más de dos mil años, un bibliotecario midió la Tierra entera con un palo.',
        'Eratóstenes sabía que en Siena, un mediodía al año, el Sol cae tan derecho que ilumina el fondo de los pozos. Ahí, un palo no hace sombra.',
        'Pero ese mismo día, en Alejandría, el palo sí hacía sombra: unos siete grados.',
        'Siete grados caben cincuenta veces en un círculo. Entonces la Tierra mide cincuenta veces la distancia entre las dos ciudades.',
        'Le salieron doscientos cincuenta mil estadios. Si usó el estadio egipcio, son unos cuarenta mil kilómetros.',
        'Hoy, con satélites, medimos cuarenta mil ocho.',
    ]},
]
