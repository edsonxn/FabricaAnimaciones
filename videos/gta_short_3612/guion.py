# -*- coding: utf-8 -*-
"""SHORT vertical (≤ 60 s) para Neon Swamp Files (EN): el búnker del código 3612. Fuentes: videos/_investigacion_gta6_secretos.md C1.
CONFIRMADO: puerta, código, cuerpos, Merle vivo en el baño del club. TEORÍA (se pregunta, no se afirma): que sean clones.
Gameplay real (Postmode iK8_QUbQKGU, BenedictPlays K5QPdfXQjrc) + tomas 3D propias; nada de archivos del juego ni sus radios."""
TITULO = "NEVER Enter Code 3612 in GTA 6"   # 30 caracteres
FORMATO = "vertical"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 104   # 6 compases = 13,85 s: el gancho cierra justo tras su voz (con 88 quedaban 2,7 s mudos)
# la voz del canal (la misma de gta_secretos_leonida), aquí en su idioma nativo
VOZ = dict(motor="elevenlabs", voice_id="K3TeN3ZVK8WnOeJ0NYqZ", modelo="eleven_v4_turbo", idioma="en", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"), referencia=r"C:\FabricaAnimaciones\videos\_muestras_voz_gaming\06_david_misterio.mp3")
FONETICA = {}
# cotejadas con lo que oyó Whisper: solo cambia «3612» en cifras y «Dr.» abreviado
CER_MAX_POR_FRASE = {"g_0": .22, "b_3": .055, "b_1": .065}
TAIL_MAX_POR_FRASE = {"b_2": 1.2}   # «good as new.» termina con fuerza (1,13); Whisper la oye completa, CER 0
SECUENCIA = dict(fuente="yt", video_s=99999, clip_s=4.0, transicion="slideup", fundido=0.2, ambiente=0.0, ambiente_por={},
                 yt=dict(sufijo="GTA 6", min_s=60, max_min=240, alto=1080, evitar_canales=[]))
TRANSICIONES = [("continua", 0.1)] * 10
LYRIA = dict(estilo="Dark synthwave suspense underscore, instrumental only, no vocals.", escenas={}, tramos=[(["g", "b", "c"], "biblioteca: polybius__lyria_tramo1")])
ESCENAS = [
    {"id": "g", "pre": 0.1, "frases": [
        "[serious] Never type three six one two into this door in GTA 6. Not until you know whose body is down there.",
        "It's on the Frampton Islands, at the very top of the map. No bridge. You need a boat, or a helicopter."]},
    {"id": "b", "frases": [
        "Behind the door, a ladder drops straight into the dark. And at the bottom, there's a body.",
        "[curious] Now find a bathroom poster that says: Stop, don't flush. It leads you to Doctor Merle.",
        "He swears there's a machine under the water plant that copies people. He gets in. Then, you get in. And you wake up back home, good as new.",
        "So go back to the bunker. Now there are three. A bald man nobody can identify. Doctor Merle. And you."]},
    {"id": "c", "post": 1.7, "frases": [
        "But Merle is alive. He's in a nightclub bathroom, and he has no idea who you are.",
        "[serious] So if your body is still in that bunker, who have you been playing as?"]},
]
