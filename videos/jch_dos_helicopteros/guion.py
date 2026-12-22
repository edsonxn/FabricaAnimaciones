# -*- coding: utf-8 -*-
"""Reel VERTICAL (~75 s) para el perfil PERSONAL de Facebook de Edson: burla fina de las cuentas del gobierno de Zacatecas.
Voz = clon de Edson PLANA. Sin subtítulos quemados. NO se publica sin su sí. Kit Face 3D, plató «Cañón». Tono aprobado por él el 21-dic-2026.
FUENTES: docs/analisis_politico/2026-12-21_verificacion_reel.md (frase por frase) y 2026-12-21_zacatecas.md."""
TITULO = "Ya tenemos dos helicópteros"
ARCHIVO = "jch_dos_helicopteros"
ESTILO_VISUAL = "documental"
FORMATO = "vertical"
DURACION = None
BPM = 240
GAP = 0.16
SUBTITULOS = False
TRANSICIONES = [("continua", 0.4)] * 8
MEZCLA = dict(musica=-21.0, sfx=-22.0, fx=-12.0)
VOZ = dict(motor="elevenlabs", voice_id="3QkWPKtPhtG7qje5lcqN",
           por_cuenta={2: "GUEeiSJYQQdbv0NJ86Im", 3: "hCU4QZdzzUliy58ezPBz", 4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0,
           sin_etiquetas=("laugh", "amused", "warm", "serious", "calm", "whisper", "excit"))
FONETICA = {}
CER_MAX_POR_FRASE = {}
ESCENAS = [
    {"id": "dos", "pre": 0.2, "frases": ["Buenas noticias, Zacatecas: ya tenemos dos Black Hawk."]},
    {"id": "precio", "frases": [
        "El primero lo compraron usado, en ciento cinco millones.",
        "El segundo llegó este mes. En agosto lo calculaban en ciento diez. En diciembre, en ciento treinta. Y eso que todavía ni llegaba.",
    ]},
    {"id": "quincena", "frases": [
        "Este mismo mes, maestros y administrativos del Conalep bloquearon el bulevar porque no les llegaba la quincena. Ese día les pagaron. Para cerrar el año, faltaban como seis millones.",
        "Que quede claro: son partidas distintas. Una llega volando. La otra, después de seis horas de bloqueo.",
    ]},
    {"id": "piso", "frases": [
        "También prometieron que no habría obras faraónicas. Y cumplieron: el segundo piso lo cancelaron.",
        "Nomás que ya habían dado quinientos cuarenta millones de anticipo. Y no le ha pasado ni una bicicleta.",
    ]},
    {"id": "canon", "frases": [
        "Acá en el cañón sí nos arreglaron la carretera. Para que dure por lo menos quince años, dijeron. Y la están cuidando muy bien: el gobernador vino por arriba.",
    ]},
    {"id": "encuesta", "frases": [
        "En la encuesta de noviembre, el gobernador salió en el lugar treinta de treinta y dos. En abril era el último. O sea que va subiendo. Como el helicóptero.",
    ]},
    {"id": "cierre", "frases": ["¿Ustedes en qué se gastarían ciento treinta millones? Los leo."]},
]
SFX_ELEVEN = {
    "rotor": dict(prompt="Heavy military helicopter hovering close, deep steady rotor chop, outdoors, no music", seg=5.0, bib=False),
    "rotor_pasa": dict(prompt="Black Hawk helicopter flies fast overhead from far to close to far, rotor wash, realistic", seg=4.0, bib=False),
    "arranque": dict(prompt="Helicopter turbine engine starting up, whine rising, blades begin to turn slowly", seg=3.5, bib=False),
    "lona": dict(prompt="Large billboard canvas flapping hard in strong wind, close", seg=2.0, bib=False),
    "monedas": dict(prompt="Big pile of heavy coins pouring onto a wooden table, bright metallic cascade", seg=2.5, bib=False),
    "moneda": dict(prompt="Single heavy coin dropped on stone, one clear ring", seg=0.8, bib=False),
    "etiqueta": dict(prompt="Price board flip mechanical clack, quick wooden flap, close and dry", seg=0.6, bib=False),
    "sello": dict(prompt="Heavy rubber stamp slammed on a desk, single deep thud with paper", seg=0.7, bib=False),
    "timbre": dict(prompt="Old bicycle bell rung twice, ring ring, close, outdoors quiet street", seg=1.2, bib=False),
    "protesta": dict(prompt="Small street protest crowd murmuring and light whistles, outdoors, no words intelligible", seg=4.0, bib=False),
    "troca": dict(prompt="Old pickup truck driving by on a rural road, engine hum and tires on asphalt", seg=3.5, bib=False),
    "viento": dict(prompt="Lonely wind over an empty rural road, a faint cricket, quiet", seg=3.0, bib=False),
}
