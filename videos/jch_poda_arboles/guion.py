# -*- coding: utf-8 -*-
"""Reel VERTICAL para el perfil personal de Facebook de Edson (Juchipila): la poda drástica (desmoche) de los árboles,
en especial la majagua de la banqueta. Crítica con datos: qué le pasa al árbol, la sombra, la ley de Zacatecas y qué pedir.
3D por código, acabado «arcilla al óleo suave» (prueba 1, `codigo/estilos.js`). Sin fotos de árboles podados (Edson, 1-dic).
Voz: el clon de Edson, PLANA (docs/voz.md § «Voz de Edson PLANA en los reels de Juchipila»). Sin subtítulos quemados.

FUENTES (detalle y enlaces en investigacion.md, consultadas el 1-dic-2026):
- Desmoche = práctica inaceptable (ANSI A300); el árbol compartimenta, no cicatriza; cortes gruesos → pudrición por hongos
  (Vitoria-Gasteiz; Purdue FNR-506; Shigo). Rebrotes numerosos, débiles y más altos (Arbor Day; Oklahoma Ag; Purdue).
- Árboles severamente desmochados tienden a enfermar y morir en ~10 años (Clemson HGIC).
- Zonas sin árboles: 2 a 5 °C más (UMSNH/CICY/Conacyt, síntesis Cámara de Diputados).
- Majagua (Hibiscus tiliaceus): rebrota con fuerza, se usa como seto (CTAHR Hawaii; NParks); flor amarilla → roja en el día.
- Ley para la Preservación, Fomento y Protección del Arbolado Urbano del Estado de Zacatecas (P.O. 30-sep-2023): art. 6 poda
  excesiva = más del 30 % del follaje; art. 61 infracción sin autorización; art. 3 aplica a públicos y privados; art. 31 dictamen
  técnico; art. 63 multa de 5 a 100 UMA por cada árbol; art. 20 ramas en cables = causa de riesgo.
"""

TITULO = "Juchipila: así dejan nuestros árboles cada año"
ARCHIVO = "jch_poda_arboles"
ESTILO_VISUAL = "documental"     # 3D propio (three.js) en arcilla al óleo suave + rótulos por código
FORMATO = "vertical"
DURACION = None
BPM = 240
GAP = 0.16
SUBTITULOS = False
TRANSICIONES = [("continua", 0.4)] * 10
MEZCLA = dict(musica=-21.0, sfx=-22.0, fx=-12.0)

# Clon de la voz de Edson (memoria «voz-clonada-el-jefe»), PLANA como en los reels de Juchipila: stability 1.0, style 0, sin emoción
VOZ = dict(motor="elevenlabs", voice_id="hCU4QZdzzUliy58ezPBz", por_cuenta={2: "GUEeiSJYQQdbv0NJ86Im", 3: "hCU4QZdzzUliy58ezPBz"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0,
           sin_etiquetas=("laugh", "amused", "warm", "serious", "calm", "whisper", "excit"))
FONETICA = {}
# cables_0 termina completo («quitarlas.», cae a silencio; revisado 1-dic): su cola pasa de 0.35
TAIL_MAX_POR_FRASE = {"cables_0": .5}
# Whisper escribe «Mahagua» por «majagua» en cables_0 (oído completo, 1-dic)
CER_MAX_POR_FRASE = {"cables_0": .03}

ESCENAS = [
    {"id": "gancho", "pre": 0.4, "frases": [
        "Juchipila, ¿ya vieron cómo dejan nuestros árboles cada año?",
    ]},
    {"id": "majagua", "frases": [
        "Esta es una majagua. Sus flores abren amarillas en la mañana, se ponen naranjas, y en la tarde terminan rojas.",
    ]},
    {"id": "desmoche", "frases": [
        "Y así la dejan. Sin una sola rama. A eso le llaman desmoche.",
    ]},
    {"id": "herida", "frases": [
        "Un árbol no cicatriza como nosotros: encierra sus heridas.",
        "Pero un corte así de grueso no lo alcanza a cerrar, y por ahí entran hongos que lo pudren por dentro.",
    ]},
    {"id": "rebrote", "frases": [
        "Luego rebrota con muchas ramitas débiles, mal pegadas, que crecen más rápido y más alto.",
        "El árbol queda más peligroso que antes.",
    ]},
    {"id": "hambre", "frases": [
        "Y sin hojas no puede hacer su alimento.",
        "Año con año se debilita. Si lo desmochan una y otra vez, en unos 10 años se enferma y se muere.",
    ]},
    {"id": "cables", "frases": [
        "Ojo: la majagua aguanta más que otros, y hay ramas que sí tocan los cables. Esas hay que quitarlas.",
        "Pero una cosa es quitar esas ramas, y otra dejarlo pelón.",
    ]},
    {"id": "sombra", "frases": [
        "Además perdemos la sombra. Donde no hay árboles se siente de 2 a 5 grados más calor, y aquí en el cañón eso se nota.",
    ]},
    {"id": "ley", "frases": [
        "Y la ley de Zacatecas es clara: quitarle a un árbol más del 30 por ciento de su follaje es poda excesiva.",
        "Se necesita permiso y un dictamen técnico, y la multa va de 5 a 100 UMAS por cada árbol. Eso también aplica al gobierno.",
    ]},
    {"id": "bien", "frases": [
        "No estoy en contra de la poda. Estoy en contra de podar mal: hay que quitar solo lo necesario, y con alguien que sepa.",
    ]},
    {"id": "cierre", "post": 2.5, "frases": [
        "¿Tú qué opinas? ¿Los dejamos pelones otro año? Te leo en los comentarios.",
    ]},
]

# Música Lyria a la medida (1-dic): la biblioteca solo ofrecía piezas épicas de Warcraft. Tramo único (99.7 s, timeline.json apretado).
LYRIA = dict(
    estilo="Intimate, reflective acoustic score for a short civic video about the trees of a small Mexican canyon town: "
           "nylon-string guitar, soft marimba, warm cello and gentle strings, light hand percussion. Humble and honest, "
           "never epic, never comedic; a quiet sadness that turns into warm hope at the end.",
    escenas={
        "gancho": ("Quiet, curious opening: a lone nylon-string guitar figure over a soft low string pad, a question in the air.", 3),
        "majagua": ("Tender and luminous: guitar arpeggios with soft marimba, like morning sun on flowers, gently blooming.", 3),
        "desmoche": ("Sudden drop: the melody stops, low cello and dry percussive hits, heavy and sad.", 6),
        "herida": ("Somber and slow: sustained cello and muted guitar, a slow dark descending line.", 4),
        "rebrote": ("Uneasy time-lapse feel: a ticking marimba ostinato, restless plucked strings, slightly tense.", 5),
        "hambre": ("Melancholic decline: the ostinato slows and thins out, falling notes, fading energy.", 4),
        "cables": ("Calm and thoughtful: neutral guitar chords, balanced and reasonable, a fresh start.", 4),
        "sombra": ("Warm, hazy afternoon heat: shimmering strings, slow guitar, a bit heavy.", 4),
        "ley": ("Firm and steady: a clear pulse in low strings and hand percussion, determined, serious but not aggressive.", 5),
        "bien": ("Hopeful turn: guitar and marimba melody returns, brighter harmony, gentle lift.", 5),
        "cierre": ("Warm, uplifting ending at sunset: full but soft ensemble, resolving to a sustained final chord.", 6),
    },
    tramos=[(["gancho", "majagua", "desmoche", "herida", "rebrote", "hambre", "cables", "sombra", "ley", "bien", "cierre"],
             "Begin softly from near silence. End on a held, resolved warm chord that fades out naturally.")],
)

# SFX (1-dic): biblioteca primero, ElevenLabs lo demás; los coloca y mezcla codigo/mezcla.py (no fab sfx: el video es por código propio)
SFX_ELEVEN = {
    "motosierra": dict(prompt="Chainsaw revving and cutting through a thick tree branch outdoors, close", seg=2.4, variantes=2),
    "crujido": dict(prompt="Thick tree branch cracking and snapping loudly before it falls", seg=1.2, variantes=2),
    "cae_rama": dict(prompt="Large leafy tree branch crashing onto a concrete sidewalk, leaves rustling", seg=2.0, variantes=2),
    "rebobinar": dict(prompt="Fast tape rewind, reverse whoosh with a soft click at the end", seg=1.0),
    "calle": dict(prompt="Quiet small Mexican town street at midday, distant birds, a far dog bark, light breeze, no traffic", seg=12),
    "viento": dict(prompt="Strong wind gust rushing through tree branches and leaves", seg=3.0),
    "chasquido": dict(prompt="Thin green tree shoot snapping in the wind and falling to the ground", seg=1.2),
    "brotar": dict(prompt="Soft magical rising rustle of plants sprouting quickly, time-lapse growth", seg=3.0),
    "tictac": dict(prompt="Fast soft clock ticking speeding up, time passing, gentle", seg=4.0),
    "hongos": dict(prompt="Small soft squishy pops of mushrooms sprouting one after another", seg=1.2),
    "sello": dict(prompt="Rubber stamp hitting paper hard, single thud", seg=0.7, variantes=2),
    "zumbido": dict(prompt="Electric power line buzzing hum with small sparks crackling", seg=3.0),
    "serrucho": dict(prompt="Small hand pruning saw cutting a thin branch, a few strokes, then a light snap", seg=1.8),
    "chicharras": dict(prompt="Hot dry summer afternoon, cicadas buzzing loudly, heat", seg=5.0),
    "monedas": dict(prompt="A few coins dropping onto a wooden desk", seg=1.0),
    "atardecer": dict(prompt="Warm evening in a small town, birds chirping softly, gentle breeze, calm", seg=8.0),
    "pop": dict(prompt="Soft clay pop, a small text label appearing, light and short", seg=0.4, variantes=3),
}
