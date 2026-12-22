# -*- coding: utf-8 -*-
"""Reel VERTICAL (~90 s) para el perfil PERSONAL de Facebook de Edson: análisis y crítica del cartel de la Feria Regional
Juchipila 2027. Voz = clon de Edson PLANA. Sin subtítulos quemados. NO se publica sin su sí. Kit Face 3D (nucleo/face3d).
FUENTES: cartel oficial (Facebook «Feria Regional Juchipila 2027», 20-dic-2026) · «sin zona VIP» (misma página, 12-dic-2026)
· cartel falso (Al Día Juchipila, 19-dic-2026: «supuesto cartel») · Colotlán: fenapi.colotlan.gob.mx (1-may-2026) · programa y costo 2026: ver investigacion.md."""
TITULO = "Le pongo calificación al cartel de la Feria de Juchipila 2027"
ARCHIVO = "jch_feria_2027"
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
# solo nombres propios que Whisper escribe distinto (Julión→Julián, Puers→Puerz, Bely→Belly, «los Sagitarios»→«los agitarios» por la ese pegada); lo demás salió idéntico (21-dic)
CER_MAX_POR_FRASE = {"gancho_0": 0.02, "gancho_1": 0.02, "mujeres_0": 0.03, "repite_0": 0.025}
ESCENAS = [
    {"id": "gancho", "pre": 0.2, "frases": [
        "Banda MS, Julión Álvarez y Calibre Cincuenta, en la feria de Juchipila. ¿A poco?",
        "Es falso. Ese cartel se brinca el día veintisiete y anuncia el «Teatro del Puers».",
    ]},
    {"id": "oficial", "frases": [
        "El oficial es este: dieciséis días, del dieciséis al treinta y uno de enero. Y hoy lo vamos a calificar.",
    ]},
    {"id": "favor", "frases": [
        "A favor: de los dieciséis, solo uno dice evento de paga. Los otros quince son en el Teatro del Pueblo.",
        "Y esta vez no hay zona VIP al frente: las mesas se van a los lados, y adelante va la gente.",
    ]},
    {"id": "paga", "frases": [
        "El de paga es La Arrolladora, en la plaza de toros. ¿Cuánto cuesta? El cartel no dice. En Colotlán, en mayo, cobraron desde seiscientos pesos. Y aquí cae en jueves: el viernes, el arrollado eres tú.",
    ]},
    {"id": "repite", "frases": [
        "En contra: Inspector y Los Sagitarios ya estuvieron en la feria pasada. Los Sagitarios son de aquí, se les perdona.",
        "Pero a Inspector lo anuncian con fecha pendiente. O sea, sí viene, pero quién sabe cuándo.",
    ]},
    {"id": "mujeres", "frases": [
        "Ahora busca cuántas mujeres encabezan una noche. Yo encontré una: Bely, la de Bely y Beto.",
        "En la feria pasada vino Camila Fernández. En esta, mujeres solistas: cero.",
    ]},
    {"id": "dinero", "frases": [
        "El Teatro del Pueblo pasado costó cuatro millones y medio, y dos los puso el municipio. El costo de esta feria no lo encontré publicado.",
    ]},
    {"id": "nota", "frases": [
        "¿Mi calificación? Un siete. Una sola noche de paga y sin VIP, pero repite y le faltan mujeres.",
    ]},
    {"id": "cierre", "frases": [
        "¿Tú cuánto le pones, del uno al diez? Y dime a quién hubieras traído. Que no sea Banda MS.",
    ]},
]
SFX_ELEVEN = {
    "rasga": dict(prompt="Large paper poster torn off a wall in one quick rip, close, dry", seg=1.0, bib=False),
    "cohete": dict(prompt="Single small-town festival firework rocket, short whistle then a distant boom, night, light echo", seg=2.0, bib=False),
    "publico": dict(prompt="Small-town festival crowd bursts into cheering and whistles, outdoors at night, short", seg=2.5, bib=False),
    "mazo": dict(prompt="Big wooden carnival mallet hits a padded strength tester, deep punchy thump", seg=0.8, bib=False),
    "campana": dict(prompt="Carnival high striker bell hit once, bright loud metal ding with ring", seg=1.6, bib=False),
}
_T = "Zacatecas tamborazo brass band underscore: tuba bass line, bass drum with cymbal, snare, light clarinets and trombones"
LYRIA = dict(estilo="Playful, cheeky fairground underscore for a sarcastic opinion video about a Mexican small-town festival, in the style of a traditional " + _T[0:].lower() + ". Original melody, not based on any existing song. Medium tempo around 100 bpm, warm, humorous, melody kept sparse.",
             escenas={"gancho": ("suspicious sneaky tuba and pizzicato, then a comic stop", 5), "oficial": ("festive brass opens up, proud", 7),
                      "favor": ("cheerful tamborazo groove", 6), "paga": ("bullring paso-doble hint, comic", 6), "repite": ("sneaky tuba and snare", 4),
                      "mujeres": ("thinner, a lonely clarinet", 3), "dinero": ("ticking snare, plucky curiosity", 4), "nota": ("drum roll into a brass hit, then groove", 7), "cierre": ("festive full tamborazo, clean ending", 7)})
