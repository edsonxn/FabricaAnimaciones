# -*- coding: utf-8 -*-
"""Reel VERTICAL (~80 s) para el perfil PERSONAL de Facebook de Edson: burla fina al patronato de la feria y a la presidencia
municipal de Juchipila (sin nombres). Rehace jch_feria_2027 (descartado). Voz = clon de Edson PLANA. Sin subtitulos quemados.
NO se publica sin su si. FUENTES frase por frase: investigacion.md."""
TITULO = "Tres días para armar una feria de dieciséis"
ARCHIVO = "jch_feria_tres_dias"
ESTILO_VISUAL = "documental"
FORMATO = "vertical"
DURACION = None
BPM = 240
GAP = 0.16
SUBTITULOS = False
TRANSICIONES = [("continua", 0.4)] * 9
MEZCLA = dict(musica=-21.0, sfx=-22.0, fx=-12.0)
VOZ = dict(motor="elevenlabs", voice_id="3QkWPKtPhtG7qje5lcqN",
           por_cuenta={2: "GUEeiSJYQQdbv0NJ86Im", 3: "hCU4QZdzzUliy58ezPBz", 4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0,
           sin_etiquetas=("laugh", "amused", "warm", "serious", "calm", "whisper", "excit"))
FONETICA = {}
CER_MAX_POR_FRASE = {}
# BORRADOR v2, 22-dic-2026 (v1 en guion_v1.txt: a Edson le gusto el tono, pero la burla iba muy de frente). No grabar hasta que lo apruebe
ESCENAS = [
    {"id": "gancho", "pre": 0.2, "frases": ["Si querías organizar la feria de Juchipila, este año sí hubo chance. De martes a viernes."]},
    {"id": "semana", "frases": [
        "La convocatoria salió el trece de octubre. El martes la lees. El miércoles consigues las bandas. El jueves, los juegos mecánicos. Y el viernes entregas antes de las dos, porque cierran.",
        "Y eso que esta vez fue con calma. La de dos mil veinticinco la firmaron un lunes y cerraba el martes.",
    ]},
    {"id": "cuatro", "frases": ["Tenían que llegar mínimo cuatro proyectos. Si no, el ayuntamiento te ahorraba la molestia y nombraba al patronato."]},
    {"id": "inspector", "frases": ["El cartel ya salió. El veintiocho viene Inspector. O por ahí: dice fecha pendiente."]},
    {"id": "vip", "frases": ["También avisaron que en el Teatro del Pueblo no va a haber zona VIP. Todos parejos. Nomás que La Arrolladora toca en la plaza de toros. Y ahí sí hay unos más parejos que otros."]},
    {"id": "dinero", "frases": ["En el presupuesto dos mil veintiséis vienen dos millones para el patronato de la feria, y poquito más de uno para calles. Yo recomiendo llegar a pie. Así vas calentando para el baile."]},
    {"id": "cierre", "frases": [
        "De la feria pasada busqué las cuentas y no las encontré. Seguro busqué mal.",
        "¿Y tú, a quién traerías? Piénsale con calma. Tienes hasta el viernes.",
    ]},
]
