# -*- coding: utf-8 -*-
"""PILOTO «Aves conscientes»: la paloma blanca de la plaza cuenta en 1.ª persona cómo ve el mundo (~2 min).
Experimento SIN CANAL (30-nov-2026): no se sube. Estilo ÓLEO POR CÓDIGO (muestra D de prueba_aves_conscientes):
three.js + Kuwahara + pinceladas instanciadas (oleo/pintura.js); las tomas leen timeline.json y se anclan a palabras.
Dinámica de la serie: monólogo interior con humor seco; cada bloque = un sentido o costumbre que ellas tienen y nosotros no.

Datos verificados (DOI en Crossref, 30-nov; la voz NO cita fuentes):
  - Campo visual casi completo; hueco ciego detrás de unos 40° (±160-180°): Kano et al. 2022, Sci Rep, 10.1038/s41598-022-21931-9.
    «340°» NO verificado → la voz dice «casi todo alrededor».
  - Zona binocular estrecha, 20-37° según el estudio: Martin & Young 1983 (10.1016/0042-6989(83)90061-5);
    McFadden & Reymond 1985 (10.1016/0042-6989(85)90147-6) → «una franjita al frente, como de 30 grados».
  - Dos zonas finas por ojo: fóvea central a los lados (~±75°, lejos) y «área roja» al frente-abajo (suelo, < 50 cm): Kano 2022.
  - Ultravioleta: ve 320-380 nm, conos con picos 393/448/503/559 nm (Kawamura 1999, 10.1093/genetics/153.4.1839);
    «al menos tetracromática» (Emmerton & Delius 1980, 10.1007/BF00611877).
  - Cabeceo: fase «hold» con la cabeza fija en el espacio y fase «thrust»; en caminadora (el entorno no se mueve) NO cabecea:
    Frost 1978, J Exp Biol 74:187 (10.1242/jeb.74.1.187); Troje & Frost 2000 (10.1242/jeb.203.5.935).
  - Parpadeo: ~75 Hz por conducta vs humano 50-100 Hz → ventaja pequeña o dudosa (Boström 2016, 10.1371/journal.pone.0151099).
    El mito «ve los focos parpadear» se usa como burla.
  - Reconocen a la persona que las espanta aunque cambien de bata: Belguermi 2011, Anim Cogn (10.1007/s10071-011-0420-7).
    NO prueba que sea la cara → la voz dice «me acuerdo de usted», no «de su cara».
  - Luz polarizada: FALSO (Coemans 1994; Vos Hzn 1995) → no se usa.
"""

TITULO = "Soy una paloma y acabo de cobrar conciencia"
ARCHIVO = "aves_paloma_piloto"
ESTILO_VISUAL = "documental"       # el cuadro entero lo pinta oleo/piloto.js (three.js) y entra como video a pantalla completa
DURACION = None
BPM = 84
GAP = 0.18
SUBTITULOS = False
# Marto (biblioteca pública de ElevenLabs, mexicano cálido y conversacional; ningún canal la usa). Corchetes suaves.
VOZ = dict(motor="elevenlabs", voice_id="ojGau167OE7nUATM1xDa", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5)
MEZCLA = dict(musica=-21.0, sfx=-22.0, fx=-9.0)
ALIAS_QA = {}
# Remate fuerte en la última palabra («escoba», «adelante», «Mentira»): Whisper las oye completas (CER 0), no es basura de cola.
TAIL_MAX_POR_FRASE = {"zonas_0": 1.7, "cabeceo_1": 1.4, "parpadeo_0": 1.3}
MUSICA = {}
TRANSICIONES = [("continua", 0.3)] * 10

ESCENAS = [
    {"id": "gancho", "pre": 0.8, "frases": [
        "[deadpan] Buenos días. Soy la paloma blanca de la plaza.",
        "Ayer, a las 4 de la tarde, cobré conciencia. [short pause] Y lo primero que noté... es que ustedes ven poquito.",
    ]},
    {"id": "campo", "frases": [
        "Yo veo casi todo alrededor, sin mover la cabeza. Arriba, a los lados, casi hasta atrás.",
        "Me falta nada más un huequito detrás de la nuca. [short pause] Y justo ahí, siempre, se para un niño.",
        "[sighs] Con los dos ojos juntos solo veo una franjita al frente, como de 30 grados.",
        "Por eso, cuando quiero verlo bien a usted, volteo la cabeza y le pongo un solo ojo encima. [short pause] No es desconfianza. [amused] Bueno, también.",
    ]},
    {"id": "zonas", "frases": [
        "Cada ojo tiene dos zonas finas. Una mira lejos, hacia los lados: halcones, gatos, señores con escoba.",
        "La otra mira abajo y al frente, a menos de medio metro. Esa es para las migajas.",
    ]},
    {"id": "uv", "frases": [
        "Y veo un color que ustedes no tienen: el ultravioleta.",
        "Ustedes ven con 3 tipos de conos. Yo, con 4. [short pause] Por lo menos.",
        "El mundo para mí tiene un color más, y ustedes ni siquiera tienen nombre para él. [deadpan] Qué pena me dan.",
    ]},
    {"id": "cabeceo", "frases": [
        "Y no, no camino así por coqueta.",
        "Cuando doy el paso, mi cabeza se queda clavada en el aire, quietecita, mientras el cuerpo la alcanza. Luego, empujón adelante.",
        "Así la imagen no se me mueve. [short pause] Póngame en una caminadora y dejo de cabecear.",
    ]},
    {"id": "parpadeo", "frases": [
        "Dicen por ahí que yo veo los focos parpadear. [short pause] [sarcastic] Mentira.",
        "Veo un poquito más rápido que ustedes, nada más. El foco de la plaza me aburre igual que a usted.",
    ]},
    {"id": "memoria", "frases": [
        "Ah, y otra cosa: me acuerdo de usted.",
        "Del señor del suéter verde que nos corretea. Aunque mañana venga de camisa a cuadros... [short pause] yo sé quién es.",
    ]},
    {"id": "cierre", "post": 1.6, "frases": [
        "Y eso es solo lo que veo. [short pause] Lo que oigo... es otra historia.",
    ]},
]
