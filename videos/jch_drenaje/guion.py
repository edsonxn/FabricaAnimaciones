# -*- coding: utf-8 -*-
"""Reel VERTICAL (~60 s) para el perfil PERSONAL de Facebook de Edson: queja del olor a drenaje en Juchipila (institución, sin nombres ni partidos).
Voz = clon de Edson PLANA. Sin subtítulos quemados. FUENTES frase por frase: investigacion.md.
ESTADO DEL GUION: v1 EN ESPERA DEL SÍ DE EDSON → no grabar la voz antes. Publicar necesita OTRO sí."""
TITULO = "Juchipila huele a drenaje"
ARCHIVO = "jch_drenaje"
ESTILO_VISUAL = "documental"
FORMATO = "vertical"
DURACION = None
BPM = 240
GAP = 0.16
SUBTITULOS = False
TRANSICIONES = [("continua", 0.4)] * 5
MEZCLA = dict(musica=-21.0, sfx=-22.0, fx=-12.0)
VOZ = dict(motor="elevenlabs", voice_id="3QkWPKtPhtG7qje5lcqN",
           por_cuenta={2: "GUEeiSJYQQdbv0NJ86Im", 3: "hCU4QZdzzUliy58ezPBz", 4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0,
           sin_etiquetas=("laugh", "amused", "warm", "serious", "calm", "whisper", "excit"))
FONETICA = {}
CER_MAX_POR_FRASE = {}
ESCENAS = [
    {"id": "gancho", "pre": 0.2, "frases": ["En Juchipila ya no ocupas reloj. A ciertas horas, el drenaje te avisa."]},
    {"id": "diario", "frases": ["Y no es que un día amaneció feo. Es diario. Vas por la calle, muy a gusto, y de repente te llega el olor."]},
    {"id": "tubos", "frases": ["Hay alcantarillas abiertas. Hay tubería al aire libre, y tal vez hasta rota. Y el olor hace lo que hacemos todos aquí: sale a dar la vuelta a la plaza."]},
    {"id": "plan", "frases": ["Y no lo digo nomás yo. Este gobierno lo escribió en su propio plan: la tubería del drenaje ya está muy deteriorada. Y puso de meta arreglar cuarenta redes."]},
    {"id": "informe", "frases": ["O sea que ya saben. En su primer informe presumen que arreglaron unos tramos. Pues a mi nariz no le ha llegado el informe. Le llega otra cosa."]},
    {"id": "cierre", "frases": ["¿A ti también te llega? Coméntame en qué calle y a qué hora. A ver cuántos somos.", "Porque el servicio no sé, pero el olor sí nos llega parejo a todos."]},
]
SFX_ELEVEN = {}
