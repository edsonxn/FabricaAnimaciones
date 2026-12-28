# -*- coding: utf-8 -*-
"""PIEZA DE EJEMPLO DEL CURSO «Videofábrica IA», estilo kurz. NO va a ningún canal: no se sube ni se programa.
Imagen: escena.js con nucleo/curso2d (no usa escenas.py).

DATOS VERIFICADOS (27-dic-2026):
- Año de Venus 224,7 días; rotación 243 días, retrógrada (NASA Venus Fact Sheet, NSSDCA; NASA Science «Venus Facts»). «Día» = vuelta sobre sí mismo (día sideral); el de amanecer a amanecer dura 117.
- Sol saldría por el oeste (NASA). Superficie ≈ 464 °C (NASA Fact Sheet); el plomo funde a 327,5 °C.
- Venera 13, 1-mar-1982, al menos 127 minutos (Guinness World Records; Space.com; NSSDCA).
"""
TITULO = 'En Venus, un día dura más que un año'
ARCHIVO = "curso_kurz"
ESTILO_VISUAL = "curso2d_kurz"
DURACION = None
BPM = 100
SUBTITULOS = False
VOZ = dict(motor="elevenlabs", voice_id="3QkWPKtPhtG7qje5lcqN", por_cuenta={4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0)
FONETICA = {}
MEZCLA = dict(musica=-22.0, sfx=-21.0)
ESCENAS = [
    {"id": "p", "pre": 0.35, "post": 1.6, "frases": [
        'En Venus, un día dura más que un año.',
        'Le da la vuelta al Sol en doscientos veinticinco días. Pero gira tan lento que una sola vuelta sobre sí mismo le toma doscientos cuarenta y tres.',
        'Y además gira al revés: si pudieras ver el amanecer, el Sol saldría por el oeste.',
        'Pero no lo verías. Las nubes lo tapan todo, y abajo hace más de cuatrocientos cincuenta grados. Ahí el plomo se derrite.',
        'La sonda Venera trece aterrizó en mil novecientos ochenta y dos. Aguantó poco más de dos horas.',
    ]},
]
