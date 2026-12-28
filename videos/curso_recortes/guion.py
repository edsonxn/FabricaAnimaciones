# -*- coding: utf-8 -*-
"""PIEZA DE EJEMPLO DEL CURSO «Videofábrica IA», estilo recortes. NO va a ningún canal: no se sube ni se programa.
Imagen: escena.js con nucleo/curso2d (no usa escenas.py).

DATOS VERIFICADOS (27-dic-2026):
- «Guerra del emú», Australia Occidental (Campion), 2-nov a 10-dic-1932: ~20 000 emús en el trigo (Australian Geographic; National Geographic History; Wikipedia «Emu War»).
- Mayor G. P. W. Meredith, sargento S. McMurray y artillero J. O'Halloran = tres militares; 2 ametralladoras Lewis; 10 000 cartuchos.
- Informe de Meredith: 9 860 balas y 986 muertes confirmadas = exactamente 10 por ave (es SU reporte: por eso la voz dice «el reporte habla de»).
- Emú: casi 50 km/h (Encyclopaedia Britannica, «emu»). No hubo declaración formal de guerra: la voz dice «mandó al ejército».
"""
TITULO = 'La guerra que ganaron los emús'
ARCHIVO = "curso_recortes"
ESTILO_VISUAL = "curso2d_recortes"
DURACION = None
BPM = 100
SUBTITULOS = False
VOZ = dict(motor="elevenlabs", voice_id="3QkWPKtPhtG7qje5lcqN", por_cuenta={4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0)
FONETICA = {}
MEZCLA = dict(musica=-22.0, sfx=-21.0)
ESCENAS = [
    {"id": "p", "pre": 0.35, "post": 1.6, "frases": [
        'En mil novecientos treinta y dos, Australia mandó al ejército contra unos pájaros. Y ganaron los pájaros.',
        'Veinte mil emús se habían metido a los campos de trigo.',
        'Así que mandaron a tres militares, dos ametralladoras y diez mil balas.',
        'El plan era sencillo: juntarlos y disparar. Pero un emú corre a casi cincuenta kilómetros por hora, y al primer ruido, cada quien jala para su lado.',
        'El reporte final habla de casi diez mil balas para novecientos ochenta y seis emús. Diez balas por pájaro.',
        'El ejército se fue a su casa. Los emús siguen ahí.',
    ]},
]
