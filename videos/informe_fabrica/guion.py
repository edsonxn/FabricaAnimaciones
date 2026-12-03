# -*- coding: utf-8 -*-
"""INFORME (sin canal, solo para el usuario): ¿por qué tarda tanto un video? — 90 s en 2D por código.

Caso real: `wow_ajustes_macros` («30 AJUSTES y MACROS que DEBES poner en WoW Forever», Crónicas de Warcraft), producido el
30-nov-2026 de 08:25 a 16:46 en UNA sesión de Claude Code (e7f04db1) con 5 subagentes. Datos medidos (no de memoria):
  - tokens: transcripciones .jsonl de la sesión y sus subagentes -> `datos_tokens.json` (817 pasos, 942 acciones,
    673 163 escritos, 150 092 675 leídos de caché, 3 471 861 escritos a caché; ≈ 63,13 USD a precio de API de Opus 5.5:
    $4 entrada / $20 salida / $0,20 lectura de caché / $5 escritura 5 min / $8 escritura 1 h).
  - tiempos de la PC: `videos/wow_ajustes_macros/_render.log`, `_voz*.log`, `_sel*.log`, `salida/progreso_render.json`.
  - lo que hizo el usuario: 3 mensajes (08:25, 08:30, 14:33).
Estilo: «infografía de fábrica» plana (fondo azul noche, formas redondeadas con sombra suave, 3 personajes: TÚ, CLAUDE y LA PC;
línea del día con carriles). Kit `pix.py` (pintor) + `fabrica.py` (personajes, carriles, contadores) + `escenas.py`.
"""

TITULO = "Por qué tarda tanto un video"
ARCHIVO = "informe_fabrica"
ESTILO_VISUAL = "documental"     # dibujado por código (kit propio), plano secuencia
FORMATO = "horizontal"
DURACION = None
BPM = 240                        # compás de 1 s: escenas pegadas a la voz
GAP = 0.2
SUBTITULOS = False
TRANSICIONES = [("continua", 0.5)] * 5     # los cambios de escena los dibuja escenas.py
MEZCLA = dict(musica=-24.0, sfx=-22.0, fx=-17.0)
VOZ = dict(motor="elevenlabs", voice_id="l1zE9xgNpUTaQCZzpNJa", modelo="eleven_v4_turbo", idioma="es", tomas=1,
           stability=0.5)
LYRIA = dict(
    estilo="Light curious explainer underscore: soft marimba and pizzicato plucks, gentle lo-fi drums, warm synth pads, "
           "playful but focused, like a friendly factory tour, 100 BPM, instrumental only, no vocals.",
    escenas={
        "gancho": ("starts with a curious ticking clock motif and a soft riser", 6),
        "equipo": ("friendly bouncy groove, three playful plucked themes", 6),
        "manana": ("bright morning energy, busy and productive, light percussion", 8),
        "tokens": ("thoughtful, counting, ticking arpeggio with a little suspense", 7),
        "tarde": ("slower afternoon groove, a tense drop when something breaks, then waiting, then steady building", 8),
        "cierre": ("warm resolving outro with a clean ending", 6),
    },
    tramos=[(["gancho", "equipo", "manana", "tokens", "tarde", "cierre"],
             "una sola pieza de la biblioteca: sopa_instantanea__lyria_tramo4 (curiosa, cálida, cuerdas y flauta)")],
)
CER_MAX_POR_FRASE = {"equipo_2": 0.3, "tokens_0": 0.3, "cierre_0": 0.06}     # «Claude»: Whisper lo escribe «Cloud»

SFX_ELEVEN = {
    "pop": dict(prompt="Soft cartoon pop, a small rounded shape appearing, clean and light", seg=0.4, variantes=3),
    "whoosh": dict(prompt="Soft smooth whoosh, a camera gliding sideways", seg=1.0, variantes=2),
    "tic": dict(prompt="Very short soft digital tick, a counter going up one step", seg=0.25, variantes=2),
    "reloj": dict(prompt="Fast mechanical clock hands spinning with quick ticking, cartoon time-lapse", seg=2.0),
    "puertas": dict(prompt="Big metal factory doors sliding open with a soft industrial rumble", seg=1.8),
    "burbuja": dict(prompt="Short friendly chat message notification bubble sound", seg=0.4, variantes=2),
    "teclas": dict(prompt="Fast soft keyboard typing, a few seconds", seg=2.0),
    "ventilador": dict(prompt="Computer fan spinning up and humming harder", seg=2.0),
    "pagina": dict(prompt="Book pages flipping quickly", seg=1.2),
    "monedas": dict(prompt="Small pile of coins dropping with a cash register ding", seg=1.2),
    "error": dict(prompt="Computer crash: short glitchy electronic error buzz and a low thud", seg=1.0),
    "espera": dict(prompt="Slow soft clock ticking in an empty waiting room", seg=3.0),
    "listo": dict(prompt="Bright short success chime, task completed", seg=0.8),
}

ESCENAS = [
    {
        "id": "gancho", "pre": 0.3,
        "frases": [
            "Este video de Warcraft dura 27 minutos.",
            "Y tardó 8 horas y 20 minutos en salir de la fábrica.",
            "[curious] ¿Por qué tanto? Vamos a abrirla.",
        ],
    },
    {
        "id": "equipo",
        "frases": [
            "Aquí trabajan tres.",
            "Tú, que en todo el día mandaste [short pause] solo tres mensajes.",
            "Claude, que piensa, escribe y revisa.",
            "Y la computadora, que hace lo pesado: la voz, los efectos y el render.",
        ],
    },
    {
        "id": "manana",
        "frases": [
            "La mañana es de Claude, con cinco ayudantes.",
            "En media hora elige el tema, investiga y escribe el guion.",
            "El ayudante que más tarda busca 190 clips reales del juego: casi tres horas.",
            "Mientras, la computadora fabrica la voz: 186 frases en una hora y cuarto.",
        ],
    },
    {
        "id": "tokens",
        "frases": [
            "[curious] ¿Y cuánto gasta Claude?",
            "Escribe unos 670 mil tokens: guion, código y órdenes.",
            "Pero en cada paso vuelve a leer todo su cuaderno.",
            "Fueron 817 pasos, [short pause] y 150 millones de tokens leídos.",
            "Si se pagara por uso, serían unos 63 dólares.",
        ],
    },
    {
        "id": "tarde",
        "frases": [
            "La tarde es de la computadora.",
            "Los efectos tardan casi una hora.",
            "[sighs] El primer render se cae: se acabó la memoria.",
            "Luego espera una hora y cuarto, porque otros videos ocupaban la máquina.",
            "Y el render bueno arma 49 mil cuadros en 55 minutos.",
        ],
    },
    {
        "id": "cierre", "post": 1.6,
        "frases": [
            "[thoughtful] En resumen: cuatro horas de Claude, dos de render, y una y media perdida en la fila.",
            "Lo más fácil de recortar es esa fila: que cada render tenga su turno y ninguno se caiga.",
        ],
    },
]
