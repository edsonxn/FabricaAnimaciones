# -*- coding: utf-8 -*-
"""PIEZA DE EJEMPLO DEL CURSO «Videofábrica IA», estilo cuaderno. NO va a ningún canal: no se sube ni se programa.
Imagen: escena.js con nucleo/curso2d (no usa escenas.py).

DATOS VERIFICADOS (27-dic-2026):
- Cuenta propia con hoja de 0,1 mm: 2^7 = 12,8 mm · 2^10 = 10,2 cm (ancho de una mano) · 2^27 = 13 422 m (Everest: 8 849 m) · 2^42 = 439 805 km (Luna: 384 400 km de media, NASA).
- Britney Gallivan, 27-ene-2002, 12 dobleces, papel de 1 219 m (Guinness World Records; Science News, «Folding Paper in Half—Twelve Times»). Grupos posteriores llegaron a 13 pegando rollos: por eso «el récord famoso».
"""
TITULO = 'Dobla una hoja 42 veces y llegas a la Luna'
ARCHIVO = "curso_cuaderno"
ESTILO_VISUAL = "curso2d_cuaderno"
DURACION = None
BPM = 105
SUBTITULOS = False
VOZ = dict(motor="elevenlabs", voice_id="3QkWPKtPhtG7qje5lcqN", por_cuenta={4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0)
FONETICA = {}
MEZCLA = dict(musica=-22.0, sfx=-21.0)
ESCENAS = [
    {"id": "p", "pre": 0.35, "post": 1.6, "frases": [
        'Si pudieras doblar esta hoja cuarenta y dos veces, llegarías a la Luna.',
        'Cada doblez duplica el grosor. Con siete, ya es del tamaño de un cuaderno.',
        'Con diez, mide lo que tu mano. Con veintisiete, le gana al Everest.',
        'Y con cuarenta y dos son cuatrocientos cuarenta mil kilómetros. Te pasaste de la Luna.',
        '¿Y en la vida real? El récord famoso es de doce dobleces. Lo logró una estudiante, con más de un kilómetro de papel de baño.',
    ]},
]
