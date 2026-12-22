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
# BORRADOR 22-dic-2026: no grabar hasta que Edson lo apruebe
ESCENAS = [
    {"id": "gancho", "pre": 0.2, "frases": ["¿Te animas a organizar la feria de Juchipila? Cualquiera podía. Nomás tenías tres días."]},
    {"id": "convoca", "frases": [
        "La presidencia municipal sacó la convocatoria el martes trece de octubre. Cerraba el viernes, a las dos de la tarde.",
        "Y pedían el proyecto completo: presupuesto, proveedores con sus papeles y hasta los juegos mecánicos. Tres días, para una feria de dieciséis.",
        "Pero no se quejen, que ya mejoraron. Para la feria de dos mil veinticinco dieron un día.",
    ]},
    {"id": "cuatro", "frases": ["Y si no llegaban cuatro proyectos, el ayuntamiento escogía a quien quisiera. ¿Cuántos llegaron? No lo encontré publicado. Han de seguir contándolos."]},
    {"id": "inspector", "frases": ["¿Se notó la prisa? En el cartel oficial, Inspector trae fecha pendiente. Viene, pero quién sabe cuándo."]},
    {"id": "vip", "frases": [
        "Eso sí, el patronato y la presidencia presumieron que no va a haber zona VIP. En el Teatro del Pueblo.",
        "Porque en la noche de La Arrolladora sí hay, y está pegada al escenario. ¿Cuánto cuesta? La gente lo pregunta desde noviembre.",
    ]},
    {"id": "dinero", "frases": ["En el presupuesto dos mil veintiséis, el municipio apartó dos millones para el patronato de la feria. Para calles, un millón ciento cuarenta y seis mil. O sea, para bailar sí alcanza. El chiste es llegar."]},
    {"id": "cierre", "frases": ["¿Y las cuentas de la feria pasada? Las busqué y no las encontré. Pero hay que tener fe: a lo mejor las publican un lunes y las quitan el martes. ¿Tú qué feria armarías en tres días? Te leo."]},
]
