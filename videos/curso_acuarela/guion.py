# -*- coding: utf-8 -*-
"""PIEZA DE EJEMPLO DEL CURSO «Videofábrica IA», estilo acuarela. NO va a ningún canal: no se sube ni se programa.
Imagen: escena.js con nucleo/curso2d (no usa escenas.py).

DATOS VERIFICADOS (27-dic-2026):
- Dos corazones branquiales y uno sistémico (Live Science, «How many hearts does an octopus have?»; Smithsonian Magazine, «Ten curious facts about octopuses»).
- El corazón sistémico se interrumpe por momentos durante el nado a chorro (Wells et al., 1987, Journal of Experimental Biology; Live Science). Por eso «hace pausas», no «se apaga todo el nado».
- Nadar lo cansa y prefiere andar por el fondo (Smithsonian).
- Hemocianina con cobre = sangre azul; la hemoglobina humana lleva hierro (Smithsonian). Invertebrado: sin huesos.
"""
TITULO = 'El pulpo tiene tres corazones'
ARCHIVO = "curso_acuarela"
ESTILO_VISUAL = "curso2d_acuarela"
DURACION = None
BPM = 90
SUBTITULOS = False
VOZ = dict(motor="elevenlabs", voice_id="3QkWPKtPhtG7qje5lcqN", por_cuenta={4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0)
FONETICA = {}
MEZCLA = dict(musica=-22.0, sfx=-21.0)
ESCENAS = [
    {"id": "p", "pre": 0.35, "post": 1.6, "frases": [
        'Un pulpo tiene tres corazones. Y cuando nada, uno se le detiene.',
        'Dos mandan la sangre a las branquias, a buscar oxígeno. El tercero, el más grande, la reparte por todo el cuerpo.',
        'Justo ese es el que hace pausas cuando el pulpo sale disparado. Nadar lo agota; por eso prefiere caminar.',
        'Y su sangre no es roja: es azul. La tuya lleva el oxígeno con hierro. La del pulpo, con cobre.',
        'Tres corazones, sangre azul… y ni un solo hueso.',
    ]},
]
