# -*- coding: utf-8 -*-
"""Reel VERTICAL para el perfil personal de Facebook de Edson: el exceso de topes en la carretera federal 54, de El Remolino
a Juchipila, Apozol, San Isidro y El Tule. Crítica con datos: desgaste, gasolina, tiempo, ambulancias, qué dice la norma,
cómo pedir que los corrijan y una solución real. Misma fórmula que `jch_poda_arboles` (3D por código, arcilla al óleo suave).
Voz: el clon de Edson, PLANA (docs/voz.md § «Voz de Edson PLANA en los reels de Juchipila»). Sin subtítulos quemados.

FUENTES (detalle y enlaces en investigacion.md y investigacion/*.md, consultadas el 3-dic-2026):
- «Más de 50 topes»: dicho de Edson («yo una vez los conté y es algo que ya se sabe», 3-dic). OSM no tiene ninguno.
- Tramo El Remolino → El Tule ≈ 18.3 km sobre la MEX 54 (OSM, fuente/ruta54.json).
- Gasolina: 6 a 24 mL por tope (Daham/Leeds 2005; Shwaly 2024; Kiran 2020); Magna 24 $/L en Juchipila/Apozol (3-dic).
  50 topes → 0.3-1.2 L → 7 a 29 pesos por pasada (cálculo propio).
- Tiempo: 9.3 a 17.5 s por tope → 7.8 a 14.6 min por pasada con 50 topes (cálculo propio).
- Desgaste: balatas en cada frenada; TRL 614: un tope bien hecho pasado despacio casi no daña, a velocidad alta desalinea.
- Tráfico: SICT Datos Viales 2026, estación Apozol km 129.28: 4,251 vehículos/día. Piso de 10 topes × 6 mL → 255 L/día
  → miles de litros al mes (cálculo propio, conservador).
- Ambulancia: con paciente crítico 9.6 s por tope (Austin 1996, recogido por Bunte 2000) → 50 topes ≈ 8 min (cálculo).
  Los casos graves de la zona se trasladan a Zacatecas o Aguascalientes (Página 24 Zacatecas 2019; Pulso del Sur 2026).
- Norma: NOM-034-SCT2/SEDATU-2022 §7.10: en carreteras, reductores solo en «casos excepcionales», con estudio de ingeniería
  de tránsito, señales SP-41 y SR-9 y marca amarilla. La 54 es federal (LCPAF art. 2; SICT).
- Petición (investigacion/peticion_firmas.md): la 54 es federal → Centro SICT Zacatecas (LCPAF arts. 5, 8 fr. IX y 28; NOM-034
  §14.1); art. 8 constitucional: sin mínimo de firmas, escrito respetuoso, la autoridad está obligada a contestar (no a
  conceder; sin plazo fijo para la SICT). Quitar un tope por tu cuenta = infracción (LCPAF art. 74 fr. II).
- Solución: topes sí reducen atropellos de niños (OR 0.47); cojines: < 1 s de retraso a la ambulancia (Portland P-442, ITE 2018).
"""

TITULO = "Más de 50 topes en la 54: lo que nos cuestan"
ARCHIVO = "jch_topes_54"
ESTILO_VISUAL = "documental"     # 3D propio (three.js) en arcilla al óleo suave + rótulos por código
FORMATO = "vertical"
DURACION = None
BPM = 240
GAP = 0.16
SUBTITULOS = False
TRANSICIONES = [("continua", 0.4)] * 10
MEZCLA = dict(musica=-21.0, sfx=-22.0, fx=-12.0)

# Clon de la voz de Edson (memoria «voz-clonada-el-jefe»; 3-dic: clonado también en la cuenta 4 con su OK), PLANA como en los reels de Juchipila: stability 1.0, style 0, sin emoción
VOZ = dict(motor="elevenlabs", voice_id="hCU4QZdzzUliy58ezPBz", por_cuenta={2: "GUEeiSJYQQdbv0NJ86Im", 3: "hCU4QZdzzUliy58ezPBz", 4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0,
           sin_etiquetas=("laugh", "amused", "warm", "serious", "calm", "whisper", "excit"))
FONETICA = {}
# ambulancia_0 termina completa («…por esta carretera.», cae a silencio en 6.1 s; revisado 3-dic): su cola pasa de 0.35
TAIL_MAX_POR_FRASE = {"ambulancia_0": .6}
# Whisper oye «o Aguascalientes» por «o a Aguascalientes» en ambulancia_0 (la «a» se funde; cer 0.0125, 3-dic)
CER_MAX_POR_FRASE = {"ambulancia_0": .02}

ESCENAS = [
    {"id": "gancho", "pre": 0.4, "frases": [
        "Desde El Remolino hasta El Tule, pasando por Juchipila y Apozol, hay más de cincuenta topes. Yo una vez los conté.",
    ]},
    {"id": "serrucho", "frases": [
        "En dieciocho kilómetros: frenas, brincas, aceleras... cincuenta veces.",
    ]},
    {"id": "desgaste", "frases": [
        "Cada frenada gasta balatas, y un tope mal hecho o pasado rápido golpea llantas y suspensión, y te desalinea el carro.",
    ]},
    {"id": "gasolina", "frases": [
        "Cada tope quema de seis a veinticuatro mililitros de gasolina: de siete a veintinueve pesos por pasada.",
    ]},
    {"id": "tiempo", "frases": [
        "Y de ocho a quince minutos más, nomás por los topes.",
        "Pasan más de cuatro mil vehículos al día: miles de litros al mes, tirados.",
    ]},
    {"id": "ambulancia", "frases": [
        "Y lo peor: los casos graves de aquí se trasladan a Zacatecas o a Aguascalientes por esta carretera.",
        "Con un paciente grave, la ambulancia pierde casi diez segundos por tope: hasta ocho minutos, cuando cada minuto cuenta.",
    ]},
    {"id": "ley", "frases": [
        "Y la norma nos da la razón: la cincuenta y cuatro es federal, y en carretera los topes van solo en casos excepcionales, con estudio, señales y pintados de amarillo.",
        # Edson (3-dic, a media producción): «muchos topes ni siquiera están pintados y no tienen una forma regular… unos más altos»
        "Y aquí muchos ni pintados están, y cada uno está hecho a su modo: unos más altos que otros.",
    ]},
    {"id": "solucion", "frases": [
        "No digo que quiten todos: donde cruzan niños, que se queden, pero bien hechos.",
        "Y en lo demás hay reductores que dejan pasar a la ambulancia casi sin frenar.",
    ]},
    # Edson (3-dic): invitar, con respeto, a una petición formal con firmas → investigacion/peticion_firmas.md
    # (Centro SICT Zacatecas; art. 8 constitucional: sin mínimo de firmas, obligados a CONTESTAR, no a conceder; sin plazo fijo)
    {"id": "peticion", "frases": [
        "Por eso propongo algo: pedirle a la SICT, por escrito y con respeto, que los revise uno por uno.",
        "No hace falta un mínimo de firmas, pero entre más seamos, más pesa. Y tienen que contestar.",
    ]},
    {"id": "cierre", "post": 2.5, "frases": [
        "¿Tú qué opinas? Si estás de acuerdo, comenta «yo firmo», y la armamos juntos. Te leo en los comentarios.",
    ]},
]

# Música: biblioteca primero (`fab.py biblioteca sugerir jch_topes_54`); si no hay nada que encaje, Lyria con esto.
LYRIA = dict(
    estilo="Intimate, grounded acoustic score for a short civic video about too many speed bumps on a rural Mexican highway: "
           "nylon-string guitar, soft marimba, upright bass, warm cello, light hand percussion. Honest and a bit wry, "
           "never epic, never comedic; steady road rhythm that turns into calm hope at the end.",
    escenas={
        "gancho": ("Curious opening over a valley: a lone nylon-string guitar figure with a soft low pad, a question in the air.", 3),
        "serrucho": ("Stop-and-go rhythm: a marimba ostinato that halts and restarts with small bass bumps, slightly comic tension.", 4),
        "desgaste": ("Mechanical and tense: muted plucked strings, ticking percussion, low cello pulses like worn parts.", 4),
        "gasolina": ("Dripping, counting feel: soft marimba droplets over a steady bass, money slipping away.", 4),
        "tiempo": ("Clock-like ostinato, restless and repetitive, building a little weight with each bar.", 5),
        "ambulancia": ("Serious and urgent but restrained: low strings and a steady heartbeat-like pulse, no melody, tense.", 7),
        "ley": ("Firm and steady: a clear pulse in low strings and hand percussion, determined, serious but not aggressive.", 5),
        "solucion": ("Hopeful turn: guitar and marimba melody returns, brighter harmony, gentle lift.", 5),
        "peticion": ("Purposeful and practical: guitar chords with a light forward pulse, a plan forming.", 4),
        "cierre": ("Warm ending at sunset: full but soft ensemble, resolving to a sustained final chord.", 5),
    },
    tramos=[(["gancho", "serrucho", "desgaste", "gasolina", "tiempo", "ambulancia", "ley", "solucion", "peticion", "cierre"],
             "Begin softly from near silence. End on a held, resolved warm chord that fades out naturally.")],
)

# SFX: biblioteca primero, ElevenLabs lo demás (pop, monedas, tictac y atardecer copiados de jch_poda_arboles para ahorrar créditos); los coloca y mezcla codigo/mezcla.py (el video es por código propio)
SFX_ELEVEN = {
    "tope": dict(prompt="Car driving over a speed bump: suspension thud, tires bumping twice, front then rear", seg=1.4, variantes=3),
    "frenar": dict(prompt="Car braking firmly on asphalt, soft brake squeal, short", seg=1.2),
    "acelerar": dict(prompt="Small car engine accelerating from slow speed after braking, passing by", seg=2.0),
    "carretera": dict(prompt="Rural Mexican highway ambience at midday, distant cars and trucks passing, light wind, birds", seg=12),
    "sirena": dict(prompt="Ambulance siren wailing approaching on a highway, Mexican style siren", seg=5.0),
    "monitor": dict(prompt="Heart monitor beeping steadily, hospital ECG beep", seg=4.0),
    "gota": dict(prompt="Single drop of liquid falling into a container, close, clean", seg=0.6),
    "monedas": dict(prompt="A few coins dropping onto a wooden desk", seg=1.0),
    "tictac": dict(prompt="Fast soft clock ticking speeding up, time passing, gentle", seg=4.0),
    "sello": dict(prompt="Rubber stamp hitting paper hard, single thud", seg=0.7, variantes=2),
    "hundir": dict(prompt="Soft clay sinking into the ground with a muffled low thump, satisfying", seg=0.8),
    "ninos": dict(prompt="Children laughing and chatting crossing a street near a school, small Mexican town", seg=4.0),
    "metal": dict(prompt="Car suspension spring creaking and a metallic clunk underneath a car", seg=1.0),
    "atardecer": dict(prompt="Warm evening in a small town, birds chirping softly, gentle breeze, calm", seg=8.0),
    "pop": dict(prompt="Soft clay pop, a small text label appearing, light and short", seg=0.4, variantes=3),
}
