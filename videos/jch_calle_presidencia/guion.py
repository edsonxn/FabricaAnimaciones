# -*- coding: utf-8 -*-
"""Reel VERTICAL (~75 s) para el perfil PERSONAL de Facebook de Edson: burla fina a la presidencia municipal de Juchipila (institución, sin nombres).
Voz = clon de Edson PLANA. Sin subtitulos quemados. NO se publica sin su si. FUENTES frase por frase: investigacion.md.
ESTADO DEL GUION: v2 APROBADA para grabar («sí, grábalo», 23-dic, vía Tlacuache); publicar necesita OTRO sí. La v1 (fuente/guion_v1.txt) la rechazó el 23-dic: sonaba a favor del gobierno.
OJO: el blanco es «este gobierno», sin nombres ni partidos (el ayuntamiento es del PT, no de Morena). No decir cuánto lleva el bache: no está comprobado."""
TITULO = "El bache de la puerta"
ARCHIVO = "jch_calle_presidencia"
ESTILO_VISUAL = "documental"
FORMATO = "vertical"
DURACION = None
BPM = 240
GAP = 0.16
SUBTITULOS = False
TRANSICIONES = [("continua", 0.4)] * 7
MEZCLA = dict(musica=-21.0, sfx=-22.0, fx=-12.0)
VOZ = dict(motor="elevenlabs", voice_id="3QkWPKtPhtG7qje5lcqN",
           por_cuenta={2: "GUEeiSJYQQdbv0NJ86Im", 3: "hCU4QZdzzUliy58ezPBz", 4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0,
           sin_etiquetas=("laugh", "amused", "warm", "serious", "calm", "whisper", "excit"))
FONETICA = {"Amoxóchitl": "Amosóchil"}  # corrección de Edson (23-dic): «lo dice mal»; en pantalla sigue Amoxóchitl
CER_MAX_POR_FRASE = {}
ESCENAS = [
    {"id": "gancho", "pre": 0.2, "frases": ["El gobierno de Juchipila por fin vio el bache de la calle de la presidencia. El veintitrés de diciembre. En pleno tianguis navideño."]},
    {"id": "cierres", "frases": ["Ya había calles cerradas por el tianguis desde el día catorce. Y según Al Día Juchipila, otras cerradas por obras. ¿Qué le faltaba al centro? Que cerraran otra. Pues la cerraron."]},
    {"id": "plan", "frases": ["Este gobierno entró en septiembre de dos mil veinticuatro. Tuvo más de ochocientos días para escoger, y escogió la víspera de la Nochebuena. Y eso que el plan urbano del municipio, de dos mil diez, dice que las zonas críticas se bachean todo el año. No dice: espérense al tianguis."]},
    {"id": "vuelta", "frases": ["Eso sí, en su página presumen los baches que tapan: en El Paisano, en Mezquitera Sur, en Amoxóchitl, en San José. Le dieron la vuelta a todo el municipio, y no vieron el que tenían afuera de la oficina."]},
    {"id": "obras", "frases": ["Para la obra de teatro de ese mismo día sí hubo cartel. Para avisar que cerraban la calle, busqué en su página y no encontré nada. El teatro lo anuncian. El tráfico es sorpresa."]},
    {"id": "cierre", "frases": [
        "Y si así atienden el bache que pisan ellos, imagínate cuándo le toca al tuyo.",
        "¿Cuántas navidades lleva el de tu calle?",
    ]},
]
# Sonidos propios (se generan al grabar la voz; los demás salen de reels anteriores y de la biblioteca)
SFX_ELEVEN = {
    "revolvedora": dict(prompt="Small concrete mixer drum turning with gravel tumbling inside and a small engine, close, steady", seg=4.0, variantes=1),
    "cinta": dict(prompt="Metal tape measure being pulled out fast, clicking steel ribbon, close and dry", seg=1.4, variantes=1),
    "clic": dict(prompt="Tape measure lock button snapping shut, one sharp plastic clack, dry", seg=0.5, variantes=1),
    "dado": dict(prompt="Single die rolling and settling on a cardboard board game, close and dry", seg=1.2, variantes=1),
    "telon": dict(prompt="Heavy theater curtain opening, fabric swoosh with small rings on a rail", seg=1.2, variantes=1),
    "foto": dict(prompt="Phone camera shutter snap with a tiny flash pop, close and dry", seg=0.6, variantes=1),
    "grillo": dict(prompt="Lonely cricket chirping twice in awkward silence, comic, close", seg=1.6, variantes=1),
    "freno": dict(prompt="Small pickup truck braking short on asphalt, brief tire squeak, close", seg=1.0, variantes=1),
}
