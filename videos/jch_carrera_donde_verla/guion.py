# -*- coding: utf-8 -*-
"""Reel VERTICAL para el Facebook de Edson (Juchipila): CAIN Road Race México 2026, mañana domingo 15-nov-2026.
Qué es, HORARIOS, y DÓNDE VERLA: las mejores curvas del tramo en 3D (relieve real + imagen satelital, cámara orbital), cada
una presentada con su video REAL (reconocimiento oficial de la ruta) que se convierte en una tarjeta clavada en el modelo 3D.
Sin canal de YouTube. Voz: el clon de Edson (ElevenLabs). Video informativo: NO toma postura sobre el cierre de la carretera
(eso fue `jch_carrera_moyahua`). Sin subtítulos quemados.

FUENTES (consultadas el 14-nov-2026):
- B15 Digital, 10-nov-2026 «Moyahua será sede de CAIN Road Race»: sábado 14 control vehicular de 10:00 a 11:00; DOMINGO 15 la
  competencia, «control vehicular a partir de las 10:00 horas y la expectativa de restablecer la circulación normal a más tardar
  a las 13:30 horas»; respetar las medidas de seguridad, no cruzar la carretera, alejarse de las salidas de las curvas; llevar
  sombrillas. https://b15.com.mx/noticias/deportes/moyahua-sera-sede-de-cain-road-race/
- NTR Zacatecas, 23-oct-2026 «Llegará CAIN Road Race a Zacatecas con más de 100 pilotos»: 27.5 km y 97 curvas; el domingo salida
  individual cada 30 s «a partir del mediodía»; ~50 marshals (15 itinerantes), ambulancias, PC, Guardia Nacional; acceso gratuito;
  llegar antes de las 10 «para ubicarse en un punto permitido».
- Imagen Zacatecas, 23-oct-2026: «el arranque de las carreras está programado para las 12:00 horas del domingo».
- Secturz, boletín 23-oct-2026: primera edición en Zacatecas; tramo caseta fitozoosanitaria de Jesús María (km 78) → Moyahua de
  Estrada (km 105); 100 pilotos de 16 entidades. B15, 24-oct-2026: «ubicarse en zonas permitidas antes de las 10:00 horas».
- NOMBRES DE LOS PUNTOS: video «Ruta Moyahua Motos | CAIN 2026» de Alice Reyes 97 (YouTube _2HqpvYxpQ0, 11-oct-2026,
  «Practica Ruta CAIN ROAD RACE 2026», de la caseta de Jesús María a Los Burritos de Moyahua), rótulos en pantalla:
  La Herradura (111-115 s), Las Palmas (270-279 s), El tráiler quemado (522-524 s), Santa Rosa (600-628 s), El Árbol (818-821 s),
  Los Burritos de Moyahua (949-959 s).
- GEOMETRÍA (medida, `_geo.py`): eje de la carretera federal 54 en OpenStreetMap de la caseta (techumbre vista en el satélite,
  21.0901 N 103.1535 O) a Los Burritos = 26.57 km; relieve Terrarium/SRTM. Curvas (km del trazo → km de carretera = 78 + km):
  La Herradura km 3.86 (derecha 144°) y 4.46 (izquierda 140°) → km 82; Las Palmas km 9.04 (derecha 153°, la de más giro) → km 87;
  Tráiler Quemado km 14.26 (derecha 142°, coincide con la horquilla a 48-55 km/h del video) + km 14.94 (117°) y 15.12 (121°)
  → km 92, a 12.3 km de Los Burritos; Santa Rosa (Alameda Juárez en OSM) km 16.45 → km 94.5, puente km 17.03; altura máxima
  1 630 m (km 5.9) y 1 143 m en el puente = ~490 m de desnivel; fin km 26.57 → km 104.6 ≈ km 105 oficial.
  Ojo: la carretera es la FEDERAL 54 (Guadalajara–Zacatecas) según OSM; el reel anterior decía «23» siguiendo a NTR. Aquí no se
  dice el número.
"""

TITULO = "Carrera de motos en el cañón: horarios y las mejores curvas para verla"
ARCHIVO = "jch_carrera_donde_verla"
ESTILO_VISUAL = "documental"     # 3D propio (terreno real con satélite, three.js) + rótulos por código
FORMATO = "vertical"
DURACION = None
BPM = 240
GAP = 0.16
SUBTITULOS = False
TRANSICIONES = [("continua", 0.4)] * 12
MEZCLA = dict(musica=-21.0, sfx=-22.0, fx=-9.0)

# Clon de la voz de Edson (memoria «voz-clonada-el-jefe»): cada cuenta de ElevenLabs le da otro id al mismo clon
VOZ = dict(motor="elevenlabs", voice_id="hCU4QZdzzUliy58ezPBz", por_cuenta={2: "GUEeiSJYQQdbv0NJ86Im", 3: "hCU4QZdzzUliy58ezPBz"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5)
FONETICA = {}
# Whisper escribe «1.» por «Uno:», «82» por «ochenta y dos», «Moyagua» y «marshalls»: transcripciones revisadas una por una
# el 14-nov-2026 (voz/eval.json), el texto dicho es el del guion. Colas: las tres terminan hablando hasta el final, completas.
CER_MAX_POR_FRASE = {"herradura_0": .2, "palmas_0": .25, "trailer_0": .22, "santarosa_0": .22, "meta_0": .2, "reglas_1": .18,
                     "reglas_2": .22, "reglas_3": .03, "que_1": .03, "llevar_1": .03, "trailer_2": .05}
TAIL_MAX_POR_FRASE = {"que_1": .65, "reglas_3": .7, "reglas_1": .45}

ESCENAS = [
    {"id": "gancho", "pre": 2.4, "frases": [
        "Mañana domingo, cien motos van a bajar el cañón a toda velocidad.",
        "Y verlas es gratis. Te digo a qué hora, y cuáles son las mejores curvas para verlas.",
    ]},
    {"id": "que", "frases": [
        "Es la Caín Road Race, y es la primera vez que viene a Zacatecas.",
        "El tramo va de la caseta de Jesús María, en el kilómetro setenta y ocho, hasta Moyahua, en el ciento cinco.",
        "Son veintisiete kilómetros y medio, y noventa y siete curvas.",
        "Los pilotos salen de uno en uno, cada treinta segundos, contra el reloj.",
    ]},
    {"id": "horarios", "frases": [
        "Apunta los horarios.",
        "A las diez de la mañana empieza el control vehicular en la carretera.",
        "A las doce en punto arranca la carrera.",
        "Y la circulación normal regresa, a más tardar, a la una y media de la tarde.",
        "Así que si vas a verla, tienes que estar en tu lugar antes de las diez.",
        "Y si vas para Guadalajara, pasa temprano, o espérate a la una y media.",
    ]},
    {"id": "donde", "pre": 0.6, "frases": [
        "Ahora, ¿dónde ponerte? Estas son las curvas buenas, de sur a norte.",
    ]},
    {"id": "herradura", "pre": 3.0, "frases": [
        "Uno: La Herradura. Kilómetro ochenta y dos, arriba en la mesa.",
        "Son dos curvas de casi ciento cincuenta grados: una a la derecha, y luego otra a la izquierda.",
    ]},
    {"id": "palmas", "pre": 3.0, "frases": [
        "Dos: Las Palmas, kilómetro ochenta y siete.",
        "Es la curva que más gira de todo el tramo: ciento cincuenta y tres grados, casi una vuelta en u.",
    ]},
    {"id": "trailer", "pre": 3.0, "frases": [
        "Tres: el Tráiler Quemado, kilómetro noventa y dos.",
        "Una horquilla en plena bajada, y enseguida dos curvas más, de ciento veinte grados.",
        "Desde Moyahua te queda a doce kilómetros.",
    ]},
    {"id": "santarosa", "pre": 3.0, "frases": [
        "Cuatro: Santa Rosa, kilómetro noventa y cuatro.",
        "Aquí termina la bajada: casi quinientos metros de desnivel desde la mesa.",
        "Y pasando el puente, empieza la parte rápida.",
    ]},
    {"id": "meta", "pre": 3.0, "frases": [
        "Y cinco: el final del tramo, en Moyahua, a la altura de Los Burritos.",
        "Es lo más cerca si vas desde Juchipila.",
    ]},
    {"id": "reglas", "pre": 1.0, "frases": [
        "Tres cosas que pide la organización.",
        "Una: no te pares en la salida de las curvas. Si una moto se va, se va para allá.",
        "Dos: no cruces la carretera durante la carrera.",
        "Y tres: ubícate solo en las zonas permitidas. Va a haber unos cincuenta marshals: hazles caso.",
    ]},
    {"id": "llevar", "frases": [
        "Lleva sombrilla, agua y algo de comer.",
        "Vas a estar ahí desde antes de las diez hasta la una y media, y a esa hora el sol pega fuerte.",
    ]},
    {"id": "cierre", "post": 3.2, "frases": [
        "Nos vemos mañana en la carretera.",
        "Dime en los comentarios desde qué curva la vas a ver. Y pásale este video al que siempre pregunta a qué hora es.",
    ]},
]

LYRIA = dict(
    estilo="Energetic modern motorsport underscore for a vertical social reel: driving electronic drums, pulsing synth bass, "
           "bright palm-muted electric guitar, confident and exciting, 120 BPM, instrumental only, no vocals.",
    escenas={
        "gancho": ("engine-like rising synth and a hard drum hit, instant energy", 5),
        "que": ("driving beat, racing momentum", 6),
        "horarios": ("ticking clock percussion over the beat, precise", 5),
        "donde": ("short riser", 3),
        "herradura": ("groove with tight guitar riff", 6),
        "palmas": ("same groove, slightly higher", 6),
        "trailer": ("bigger, more intense", 7),
        "santarosa": ("open and fast", 6),
        "meta": ("triumphant arrival", 5),
        "reglas": ("drop to a serious low pulse", 4),
        "llevar": ("light friendly pulse", 4),
        "cierre": ("warm resolving outro with a clean ending", 5),
    },
    tramos=[(["gancho", "que", "horarios", "donde", "herradura", "palmas"], "Start with energy right away."),
            (["trailer", "santarosa", "meta", "reglas", "llevar", "cierre"], "Keep the drive, end resolved and clean.")])
