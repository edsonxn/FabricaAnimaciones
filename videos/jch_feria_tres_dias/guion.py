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
# BORRADOR v3, 22-dic-2026 (v1 muy de frente, v2 demasiado escondida: guion_v1.txt y guion_v2.txt). No grabar hasta que Edson lo apruebe
ESCENAS = [
    {"id": "gancho", "pre": 0.2, "frases": ["Si querías organizar la feria de Juchipila, la presidencia municipal sí te dio chance. Tres días."]},
    {"id": "semana", "frases": [
        "La convocatoria salió un martes. El martes la lees. El miércoles consigues las bandas. El jueves, los juegos mecánicos. Y el viernes a las dos entregas todo, con presupuesto y proveedores. Tres días, para una feria de dieciséis.",
        "Y no se quejen, que la de dos mil veinticinco la firmaron un lunes y cerraba el martes. Un día. Más se tarda uno en escoger las botas para el baile.",
    ]},
    {"id": "cuatro", "frases": ["Y tenían que llegar mínimo cuatro proyectos. Si no, el ayuntamiento nombraba al patronato. Cuatro ferias completas, en tres días. Facilísimo."]},
    {"id": "inspector", "frases": ["Ya salió el cartel oficial. El veintiocho viene Inspector, pero dice: fecha pendiente. O sea, está confirmado que no está confirmado."]},
    {"id": "vip", "frases": ["También avisaron que no va a haber zona VIP, para que todos estemos parejos. Pero eso es en el Teatro del Pueblo. En la noche de La Arrolladora sí hay, y está pegada al escenario. Todos parejos, nomás que unos más adelantito."]},
    {"id": "dinero", "frases": ["En el presupuesto dos mil veintiséis hay dos millones para el patronato de la feria. Para calles, poquito más de uno. Así que mejor llega a pie al baile. No vayas a gastar la calle, que para eso hay menos."]},
    {"id": "cierre", "frases": [
        "¿Y las cuentas de la feria pasada? Las busqué y no las encontré publicadas. Han de estar como Inspector: con fecha pendiente.",
        "¿Y tú, a quién traerías? Piénsale bien, sin presiones. Tienes hasta el viernes.",
    ]},
]
