# -*- coding: utf-8 -*-
"""GUION — «Fallout 4: qué pasó con la Commonwealth DESPUÉS» (Radio Yermo, 6.º largo, 9-dic-2026).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Radio Yermo); receta y voz de `videos/fo_mojave_despues/guion.py`.
Datos: `_investigacion.md` (Nukapedia EN con la URL de cada dato; páginas de los 16 episodios de la serie; The Direct, Collider,
VGC/Push Square, Bethesda.net). Re-cotejados en el hilo el 9-dic con la API de la wiki (wk.py): cita de Xander (T2E3), Quintus
(T1E1), Sebastian Leslie y los 186 000 $, Off the Grid e Y7-38, DiMA y la cueva, «Minutemen Radio» (T1E7), ícono de Acadia (T2E3),
Shaun y «Elder Maxson likes me», cápsula vacía del 111, Jared, Barbara, Gage = Mark Rolston, líneas de necrófago de los Minutemen,
Filly y la guía n.º 5, Travis y «Confidence Man», Avery, Patriot 2283, finales (cara por defecto).
Nombres en español de fallout.fandom.com/es: «la Commonwealth», «synth» (la wiki-es no lo traduce: «Cazasynths»), «Maestre» (FO4)
y «Elder» (serie), «Mar Resplandeciente», «Señor Mañoso», «El Castillo», «Radio Libertad», «Artilleros», «Único Superviviente».
La voz NO cita fuentes; las frases de personajes van PARAFRASEADAS («algo así»): traducción propia, nada como cita literal.
NO SE DICE (YA CONTADO en fo_yermo_capital / fo_mojave_despues): vida de Maxson, Lyons, Madison Li, Harkness de Rivet City, Danse,
Shepherd, Enclave del Club, flota clase Prydwen, Área 51, Perlman. Solo alusión: «un Elder Maxson al frente».
SIN CONFIRMAR y dicho como tal: la amenaza de la Commonwealth (la serie no la dice), la teoría de Jorge Antonio, el ícono de Acadia
como pista (utilería real, significado abierto), que la T3 vaya a Boston (nada oficial). Fuera: Moldaver synth, «Synthia Marsh».
Comentarios (R18/R46/R50, ≤ 10 d, ninguno usado antes, uno por autor): 6 agradecimientos con remate dentro del capítulo que toca,
3 críticas con contraburla (del comentario, no de la persona), 2 pedidos/teorías con broma amable; «todos se leen» solo en el cierre.
Handles: gracias @gilgames9668 @stivenjaramillo4129 @Goenji_YT @Lucfallon99 @pabloguerrero2201 @Adangiles-v8y ·
burla @jesussoriano4812 @jesusmloralopez1970 @Techhudd · pedidos @ronaldoa5808 @jorgeantoniolopez1654.
Suscripción con la cifra real (3 205 de 102 636 vistas = 3,1 % de suscritos, `yt metricas` 8-dic), redactada distinta a Yermo/Mojave.
Promo de canal propio AL FINAL (R06): Crónicas de Tamriel. Guion atemporal (R61): fechas absolutas, nunca «el año pasado».
"""

TITULO = "Fallout 4: qué pasó con la Commonwealth DESPUÉS"
ARCHIVO = "fo_commonwealth_despues"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {}
CER_MAX_POR_FRASE = {"c3_1": 0.042, "c3_4": 0.037, "c3_5": 0.019, "c5_5": 0.019, "c6_2": 0.026, "c8_4": 0.061, "c8_5": 0.021, "c8_6": 0.024, "c10_2": 0.023, "c10_3": 0.017, "c11_0": 0.065, "c11_2": 0.029, "c11_3": 0.017, "c13_5": 0.02, "c13_8": 0.017}   # 9-dic: solo nombres/números (Whisper: MacDonald/Philly/Cotsworth/Maxon/Sean/Luke/Janie/2287); c10_2/c11_3 «maestro» = dice Maestre (oído por el usuario 9-dic)
TAIL_MAX_POR_FRASE = {"c9_3": 1.06, "c11_3": 1.09, "c12_2": 1.13}   # 9-dic: terminan hablando; transcripción completa

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    # (izq, arriba, der, abajo): quita los subtítulos/diálogos del juego en inglés de cada clip (OCR de nucleo/texto_clips.py).
    recorte_por={   # (izq, arriba, der, abajo) · rev. de medios 9-dic (subagente): franjas, logo prime, marcas, subtítulos y HUD
        "scene-146": (0.00, 0.00, 0.00, 0.29),   # pausa: subtítulos del juego abajo
        "scene-147": (0.000, 0.000, 0.000, 0.395),   # pausa 9-dic: resto de scene-054
        "scene-150": (0.13, 0.14, 0.13, 0.14),   # pausa 9-dic: serie, franjas de cine
        "scene-108": (0.00, 0.00, 0.26, 0.14),   # menú del creador a la derecha
        "scene-002": (0.08, 0.08, 0.08, 0.08),   # chequeo 9-dic: franjas de cine 16 %
        "scene-011": (0.13, 0.13, 0.13, 0.13),   # franjas 26 %
        "scene-067": (0.08, 0.08, 0.08, 0.08),   # franjas 16 %
        "scene-003": (0.15, 0.14, 0.13, 0.14),
        "scene-005": (0.13, 0.14, 0.13, 0.14),
        "scene-010": (0.13, 0.14, 0.13, 0.14),
        "scene-013": (0.14, 0.00, 0.14, 0.28),
        "scene-014": (0.14, 0.00, 0.14, 0.28),
        "scene-015": (0.30, 0.00, 0.00, 0.30),
        "scene-017": (0.16, 0.12, 0.18, 0.22),
        "scene-018": (0.30, 0.00, 0.00, 0.30),
        "scene-019": (0.160, 0.120, 0.180, 0.250),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-020": (0.25, 0.00, 0.03, 0.28),
        "scene-021": (0.33, 0.00, 0.00, 0.33),
        "scene-029": (0.25, 0.00, 0.03, 0.28),
        "scene-036": (0.05, 0.00, 0.22, 0.27),
        "scene-039": (0.02, 0.00, 0.38, 0.40),
        "scene-042": (0.20, 0.00, 0.20, 0.40),
        "scene-043": (0.25, 0.00, 0.15, 0.40),
        "scene-045": (0.15, 0.14, 0.13, 0.14),
        "scene-046": (0.15, 0.14, 0.13, 0.14),
        "scene-047": (0.15, 0.14, 0.13, 0.14),
        "scene-051": (0.15, 0.00, 0.15, 0.30),
        "scene-052": (0.20, 0.00, 0.20, 0.40),
        "scene-053": (0.10, 0.00, 0.20, 0.30),
        "scene-055": (0.200, 0.000, 0.100, 0.260),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-056": (0.160, 0.120, 0.160, 0.255),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-058": (0.20, 0.05, 0.12, 0.27),
        "scene-059": (0.200, 0.000, 0.160, 0.395),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-063": (0.20, 0.05, 0.12, 0.27),
        "scene-065": (0.15, 0.00, 0.15, 0.30),
        "scene-066": (0.25, 0.05, 0.10, 0.30),
        "scene-068": (0.10, 0.00, 0.18, 0.28),   # 2.ª mirada 9-dic: subtítulos + texto abajo a la derecha
        "scene-099": (0.12, 0.02, 0.12, 0.42),   # casco de servoarmadura: solo el Prydwen ardiendo
        "scene-100": (0.160, 0.120, 0.160, 0.255),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-136": (0.160, 0.200, 0.100, 0.280),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-062": (0.00, 0.00, 0.20, 0.14),   # rev. hoja 9-dic: HUD «Institute Pistol» a la derecha
        "scene-069": (0.10, 0.00, 0.18, 0.28),
        "scene-075": (0.10, 0.00, 0.18, 0.28),
        "scene-081": (0.30, 0.04, 0.00, 0.26),
        "scene-082": (0.30, 0.04, 0.00, 0.26),
        "scene-090": (0.16, 0.12, 0.16, 0.12),
        "scene-092": (0.25, 0.10, 0.11, 0.30),
        "scene-095": (0.34, 0.00, 0.16, 0.50),
        "scene-101": (0.05, 0.00, 0.13, 0.18),
        "scene-102": (0.05, 0.00, 0.13, 0.18),
        "scene-105": (0.28, 0.00, 0.00, 0.28),
        "scene-107": (0.150, 0.000, 0.150, 0.365),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-110": (0.15, 0.00, 0.15, 0.30),
        "scene-111": (0.25, 0.00, 0.15, 0.40),
        "scene-113": (0.13, 0.14, 0.13, 0.14),
        "scene-114": (0.13, 0.14, 0.13, 0.14),
        "scene-115": (0.12, 0.10, 0.12, 0.14),
        "scene-116": (0.15, 0.14, 0.13, 0.14),
        "scene-119": (0.13, 0.14, 0.13, 0.14),
        "scene-120": (0.13, 0.14, 0.13, 0.14),
        "scene-121": (0.13, 0.14, 0.13, 0.14),
        "scene-122": (0.13, 0.14, 0.13, 0.14),
        "scene-123": (0.09, 0.09, 0.09, 0.09),
        "scene-124": (0.13, 0.14, 0.13, 0.14),
        "scene-125": (0.13, 0.14, 0.13, 0.14),
        "scene-126": (0.13, 0.14, 0.13, 0.14),
        "scene-127": (0.15, 0.14, 0.13, 0.14),
        "scene-128": (0.15, 0.14, 0.13, 0.14),
        "scene-131": (0.25, 0.00, 0.15, 0.40),
        "scene-137": (0.08, 0.04, 0.14, 0.18),
        "scene-144": (0.12, 0.06, 0.14, 0.20),
        "scene-008": (0.000, 0.000, 0.000, 0.200),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-016": (0.000, 0.000, 0.000, 0.280),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-022": (0.000, 0.000, 0.000, 0.275),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-023": (0.000, 0.000, 0.000, 0.275),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-025": (0.000, 0.000, 0.000, 0.400),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-027": (0.000, 0.000, 0.000, 0.275),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-033": (0.000, 0.000, 0.000, 0.280),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-035": (0.000, 0.000, 0.000, 0.280),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-044": (0.000, 0.000, 0.000, 0.280),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-048": (0.000, 0.000, 0.000, 0.225),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-049": (0.000, 0.000, 0.000, 0.280),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-050": (0.000, 0.000, 0.000, 0.360),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-054": (0.000, 0.000, 0.000, 0.395),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-061": (0.000, 0.000, 0.000, 0.255),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-071": (0.000, 0.000, 0.000, 0.280),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-076": (0.000, 0.000, 0.000, 0.285),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-078": (0.000, 0.000, 0.000, 0.280),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-086": (0.08, 0.08, 0.00, 0.26),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-087": (0.000, 0.000, 0.000, 0.280),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-089": (0.000, 0.000, 0.000, 0.360),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-093": (0.000, 0.000, 0.000, 0.275),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-094": (0.08, 0.08, 0.00, 0.325),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-096": (0.000, 0.000, 0.000, 0.275),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-104": (0.000, 0.000, 0.000, 0.280),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-117": (0.000, 0.000, 0.000, 0.275),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-130": (0.000, 0.000, 0.000, 0.275),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
        "scene-139": (0.08, 0.08, 0.00, 0.255),   # OCR texto_clips 9-dic (subtítulos/diálogo del juego)
    },
    yt=dict(sufijo="Fallout 4", min_s=40, max_min=240, alto=1080,
            evitar_canales=["AdayCanarioWTF", "chrom3rat", "Lone Wolfhound"]),   # webcam fija · Tale of Two Wastelands · mods
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Fallout 4 (armar_musica_ost.py, audio/ost/_ids.json)
MEZCLA = dict(fx_bajo_voz=(9.0, 140.0))   # SFX y sonido de los clips ~9 dB debajo del Locutor y sin graves (regla del 2-dic)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] Buenos días, Commonwealth. Aquí Radio Yermo, transmitiendo desde el techo de una parada Red Rocket, con vista a lo que queda de Boston.",
        "En la segunda temporada de la serie, un paladín de la Hermandad le confiesa a Maximus, en pleno vuelo, algo así: allá en casa estamos contra las cuerdas. Si perdemos la Commonwealth, la civilización no va a durar mucho.",
        "Y nunca dice qué la amenaza.",
        "Los creadores de la serie dijeron que no podían comprometerse con un solo final de Fallout cuatro. Pero dejaron pistas: el nombre de un dirigible pintado en su casco, un ícono escondido en un tablero, y una canción que suena donde nadie la esperaba.",
        "Hoy recorremos la Commonwealth lugar por lugar, para ver qué quedó en pie nueve años después.",
    ]},
    {"id": "linea", "frases": [
        "Primero, las fechas. Fallout cuatro empieza el veintitrés de octubre de dos mil doscientos ochenta y siete, cuando sales del Refugio ciento once después de doscientos diez años congelado.",
        "La serie pasa en dos mil doscientos noventa y seis: la primera temporada en junio, la segunda en julio. Nueve años de hueco.",
        "Y en medio, nada. Ningún juego ni libro oficial cuenta qué pasó entre esos dos años. Todo sale del juego, de la serie, y de lo que la serie esconde en el fondo de cada plano.",
    ]},
    {"id": "c1", "frases": [
        "Capítulo uno. Mamá Murphy, la única que vio el final.",
        "Fallout cuatro no tiene diapositivas al terminar: la escena final solo cambia según la misión con que acabes, y la narras tú.",
        "Lo más parecido a un epílogo son las visiones de Mamá Murphy, la anciana de Sanctuary que ve el futuro con químicos. Tiene una para cada facción.",
        "A los Minutemen les ve una tierra con esperanza otra vez. A la Hermandad, una tierra asegurada y contenida. Al Ferrocarril, un mundo que nunca sabrá de tu sacrificio.",
        "Y al Instituto, una tierra marcada como un gran experimento: no te amarán, pero salvarás a la humanidad. Como sea que la definas.",
        "Y aquí va algo que casi nadie sabe: los saqueadores que atacan Concord al principio vienen por ella.",
        "Años antes, Mamá Murphy le vio el futuro a un niño llamado Jared: lo iban a secuestrar y se volvería un monstruo. Pasó. Y Jared, ya jefe de los saqueadores, la persigue desde entonces.",
        "Al principio iba a ir en silla de ruedas. Como no podía subir escaleras, la sentaron sobre un Señor Mañoso flotante. Lo quitaron porque distraía.",
        "[deadpan] La única vidente de la Commonwealth, y ni ella vio venir que la dejarían sin robot.",
    ]},
    {"id": "c2", "frases": [
        "Capítulo dos. Sanctuary y el Refugio ciento once.",
        "En la sala donde congelaron a tu familia hay una cápsula de más. La primera a la izquierda, entrando. Está vacía, y su terminal dice que el ocupante no aplica. Ninguna explicación.",
        "Y Sanctuary está sobre un terreno real: el parque histórico de Concord, en Massachusetts, donde empezó la guerra de independencia de Estados Unidos.",
        "Ningún final dice qué pasa con Sanctuary. Pero la serie sí habló de su vecino más famoso: Codsworth.",
        "En la primera temporada, Matt Berry hace de un actor de antes de la guerra que interpretaba a un mayordomo llamado Bartholomew Codsworth. Vendió su voz a la empresa de los robots por ciento ochenta y seis mil dólares, antes de impuestos.",
        "Gil nos saludó desde Sanctuary Hills, y dice que esta radio le enseñó más que la propia serie. Saludos de vuelta, Gil. Y dile a tu Codsworth lo que valía su voz. Que deje de limpiar gratis.",
        "[deadpan] Doscientos diez años después, Sanctuary sigue igual: con su cápsula vacía, con su robot fiel, y sin nadie que explique nada.",
    ]},
    {"id": "c3", "frases": [
        "Capítulo tres. Diamond City y la invasión que nunca jugaste.",
        "En el juego, el alcalde McDonough es un synth del Instituto. Ganó con un discurso contra los necrófagos, los echó de la ciudad, y soñaba con ascender a cazasynths. Sus jefes lo consideraban desechable.",
        "Al final, en Diamond City ondean las banderas de la facción que ganó. Y si gana el Instituto, su director habla por la radio de la ciudad: estamos aquí, y somos el futuro.",
        "Pero hubo una misión que se cortó. Si te volvías enemigo del Instituto, este invadía Diamond City.",
        "Tú volvías con un ejército, matabas en la oficina del alcalde al cazasynths que mandaba la guarnición, y tu facción se quedaba de guardia en la ciudad.",
        "La serie no llega a Boston. Pero en el segundo episodio, en Filly, alguien lee la Guía de supervivencia del Yermo de la Commonwealth. El número cinco: la guía de Diamond City.",
        "Stiven nos escribió que prefiere esta radio a Radio New Vegas. Gracias, Stiven. Y eso que no la comparaste con la de aquí: en la Radio de Diamond City, al locutor tienes que hacerle una misión para que se tenga confianza.",
        "[deadpan] La Gran Joya Verde: protegida por murallas, gobernada por un robot, y a una misión cortada de caer.",
    ]},
    {"id": "c4", "frases": [
        "Capítulo cuatro. Goodneighbor y el hermano del alcalde.",
        "Hancock, el alcalde necrófago de Goodneighbor, en realidad se llama John McDonough. Es el hermano del alcalde de Diamond City.",
        "Se fue cuando su hermano echó a los necrófagos, y se volvió necrófago a propósito, con una droga experimental de radiación.",
        "Si lo llevas contigo cuando desenmascaras al alcalde, dice algo así: así que el Instituto sí lo cambió por un synth. ¿Cuántos años estuve enojado con ese desgraciado por las razones equivocadas?",
        "En la serie, lo más parecido es Thaddeus: en la primera temporada se vuelve necrófago con el elixir de un charlatán. Igual que Hancock, pero sin querer.",
        "Jesús nos escribió que los chistes y las frases finales de esta radio son horribles. Jesús, esta va dedicada a ti.",
        "[deadpan] Hancock pasó años odiando a su hermano, y su hermano ni siquiera era su hermano. Hasta los rencores, allá en Goodneighbor, son de segunda mano.",
    ]},
    {"id": "c5", "frases": [
        "Capítulo cinco. Nick Valentine, el synth más viejo de la Commonwealth.",
        "Ronaldo nos pidió saber más de los synths. Pues empezamos por el abuelo.",
        "Nick es un prototipo que el Instituto hizo hace más de un siglo, para probar si un synth aguantaba pensar por su cuenta. Lleva los recuerdos de un policía de Boston de antes de la guerra.",
        "Y hubo otro prototipo de la misma tanda: DiMA, el de Far Harbor. Se llaman hermanos.",
        "En las primeras ideas del juego, Nick ni siquiera era un synth: era un detective humano, inspirado en Humphrey Bogart.",
        "Y un dato para los oídos: Nick, DiMA y Codsworth tienen la misma voz, la de Stephen Russell.",
        "Y la serie, en dos temporadas, no dice absolutamente nada de él: nueve años después, nadie sabe si la agencia de detectives sigue abierta.",
        "[sarcastic] El synth con más de cien años de experiencia, y la serie no lo contrató ni para un cameo.",
    ]},
    {"id": "c6", "frases": [
        "Capítulo seis. El Mar Resplandeciente.",
        "Es la zona cero. La bomba que cayó sobre Boston el veintitrés de octubre de dos mil setenta y siete estalló aquí, y el hongo se vio desde Sanctuary.",
        "Ahí se esconde el doctor Virgil, que dirigía el laboratorio de supermutantes del Instituto. En febrero de dos mil doscientos ochenta y siete pidió cerrarlo, se lo negaron, destruyó lo que pudo y se inyectó el virus para huir.",
        "Por él sabes que los supermutantes de la Commonwealth salen de ese laboratorio.",
        "Y en la serie, en una cabaña de barbacoa de la primera temporada, hay un cartel de se busca. El supermutante del dibujo es como los del Instituto, no como los del oeste.",
        "[deadpan] El Instituto fabricaba monstruos en el sótano, y el que quiso apagar la máquina terminó viviendo en el lugar más radiactivo del mapa.",
    ]},
    {"id": "c7", "frases": [
        "Capítulo siete. Far Harbor.",
        "La Isla de Far Harbor está en la costa de Maine, al norte. Y ahí vive DiMA, el hermano de Nick.",
        "Cuando escapó del Instituto, DiMA pasó casi un año sentado en una cueva sin hacer nada, hasta que se le ocurrió que podía decidir su propio camino. Y lo decidió a lo grande: mató a la capitana Avery, de Far Harbor, y la cambió por un synth.",
        "Lo nuevo está en la serie.",
        "En la segunda temporada, en el tablero del vertibird del paladín de la Commonwealth, hay un mapa con íconos del juego. Y uno es el de Acadia, el refugio de synths de DiMA.",
        "Puede ser un guiño de utilería. O puede ser que la Hermandad ya sepa dónde se esconden.",
        "Goenji se suscribió desde Cuba, y nos confesó que si hubiera visto antes nuestro video de errores de Fallout cuatro, Far Harbor seguiría existiendo en su partida.",
        "Bienvenido, Goenji. DiMA tardó un año en decidir qué hacer con su vida. Tú decidiste lo de una isla entera en una tarde.",
        "[deadpan] Un año en una cueva para encontrarse a sí mismo. En Far Harbor eso no es una crisis, es un plan de vida.",
    ]},
    {"id": "c8", "frases": [
        "Capítulo ocho. Nuka-World.",
        "El parque de Nuka-Cola cae en manos de saqueadores en abril de dos mil doscientos ochenta y seis, y Porter Gage junta a tres bandas para gobernarlo.",
        "Su final es simple: o la Commonwealth se llena de puestos de saqueadores, o matas a los jefes de las bandas.",
        "Y el parque es una copia de Disneylandia: la oficina del fundador imita la suite privada de Walt Disney, con todo y la leyenda de su cabeza congelada.",
        "En la serie, Nuka-World no sale. Pero en la segunda temporada, Janey juega a Whac-a-Commie, un juego de feria del parque. Y unos legionarios cargan un rifle artesanal de Nuka-World.",
        "Luc nos escribió que con Nuka-World te llenas de chapas, y que conviene hacerlo después de conseguir la ventaja de Preston, porque esa no se pierde.",
        "Gracias, Luc. Primero le sacas el favor al general, y luego le llenas la Commonwealth de saqueadores. Eso se llama planificación.",
        "[sarcastic] El lugar más alegre del mundo, ahora con cobro de entrada a punta de pistola.",
    ]},
    {"id": "c9", "frases": [
        "Capítulo nueve. Los Minutemen y El Castillo.",
        "Cuando conoces a Preston Garvey, los Minutemen casi no existen: los Artilleros los masacraron en Quincy ese mismo año. Si los levantas, recuperas El Castillo y su artillería.",
        "Y es el final más flexible: el único donde tú decides si el Prydwen sigue en el cielo o cae. Destruir a la Hermandad, con los Minutemen, es opcional.",
        "Pablo nos escribió que Preston no hace nada, que solo se lamenta y pide favores, y que ni Piper se queja tanto. Gracias, Pablo. Por cierto, otro asentamiento necesita tu ayuda. Te lo marco en el mapa.",
        "En la serie, la palabra Minutemen nunca se dice. Pero en la primera temporada, cuando Carl toca el violín en la estación de radio, la lista de música del episodio bautiza esa pieza como la radio de los Minutemen. Es la melodía de Radio Libertad.",
        "Y algo que se cortó: hay frases grabadas con voz de necrófago para Minutemen sin nombre. Iban a poder ser necrófagos.",
        "[deadpan] Y así, dos siglos más tarde, la milicia de los Minutemen sigue como siempre: a un minuto de distancia, y con la voz en la radio.",
    ]},
    {"id": "subs", "frases": [
        "[deadpan] Interrumpimos la transmisión con un dato del departamento de estadística del Yermo.",
        "De cada cien personas que escuchan esta radio, solo tres están suscritas. Las otras noventa y siete hacen como el Ferrocarril: están aquí, pero escondidas. Un botón, y sales de las sombras.",
    ]},
    {"id": "c10", "frases": [
        "Capítulo diez. El Ferrocarril.",
        "En dos mil doscientos ochenta y tres, un científico del Instituto con el nombre clave de Patriot empezó a sacar synths a escondidas. Al año siguiente, el Ferrocarril descifró sus mensajes.",
        "Su final es el más radical: el Ferrocarril vuela el Instituto y también el Prydwen. Y para llegar ahí, tienes que matar al Maestre Maxson.",
        "Por eso es el final que peor encaja con la serie: en dos mil doscientos noventa y seis hay un Prydwen en el cielo y un Elder Maxson al frente. Si ganó el Ferrocarril, alguien reconstruyó todo muy rápido.",
        "Jesús nos escribió que él no dio la orden de evacuar el Instituto, y que al Ferrocarril solo le faltó hacerle un desfile.",
        "Jesús, lo que contamos pasa en la ruta de los Minutemen: ahí el Ferrocarril se vuelve hostil. Si a ti casi te hacen un desfile, será porque ibas con ellos, y la bomba la pusiste tú.",
        "[sarcastic] El Ferrocarril salva synths, pero en la serie nadie salvó al Ferrocarril. Ni una mención.",
    ]},
    {"id": "c11", "frases": [
        "Capítulo once. El Superviviente y Shaun.",
        "Te pasas horas creando tu personaje, y en todos los finales el juego te pone la cara por defecto y el traje del refugio. Como si nunca hubieras salido.",
        "Y Shaun, el hijo synth, no puede envejecer. Padre lo mandó hacer por capricho, y te pide en una holocinta que le des una oportunidad de ser parte del futuro.",
        "Dice cosas distintas según con quién viva. En el Instituto, quiere ser director cuando crezca, aunque no pueda crecer. Y en el Prydwen dice algo así: creo que al Maestre Maxson no le caigo bien. Nunca sonríe.",
        "Si sigue vivo en dos mil doscientos noventa y seis, tiene la misma cara de niño de diez años. Y la serie no nombra a ninguno de los dos: nombrar al Superviviente sería elegir su final.",
        "[deadpan] Doscientos diez años congelado, cientos de horas de partida, y lo único que el juego recuerda de ti es la cara que no elegiste.",
    ]},
    {"id": "c12", "frases": [
        "Capítulo doce. El Instituto, la palabra que la serie no dice.",
        "Si ganas con el Instituto, un synth hackea a Liberty Prime, y el robot gigante derriba el Prydwen sobre el aeropuerto. En los otros tres finales, el Instituto vuela con su propio reactor.",
        "Ahora lo raro: en dieciséis episodios de la serie, nadie dice synth, ni Instituto, ni Ferrocarril, ni Minutemen. Ni una vez.",
        "Pero la utilería sí habla. En la primera temporada, cuando Lucy despliega la bandera de la RNC en el aula del Refugio cuatro, suena bajito el tema principal de Fallout cuatro.",
        "En la segunda, un vigía de la Hermandad lee una guía de supervivencia de la Commonwealth, un escudero carga un arma igual al Criolator, y la bomba de Hank se parece a la Mark veintiocho que lanza Liberty Prime.",
        "Y la consola del botón rojo, en la bóveda de Las Vegas, se parece mucho a las del Instituto.",
        "Techhudd nos dijo que contamos cosas muy básicas. Techhudd: una canción de fondo, una revista en manos de un extra y una consola en un sótano. Si esto es lo básico, te esperamos en los comentarios con lo avanzado.",
        "[deadpan] La serie no nombra al Instituto. Pero dejó sus muebles por todas partes.",
    ]},
    {"id": "c13", "frases": [
        "Capítulo trece. La Hermandad de la Commonwealth.",
        "En el primer episodio de la serie, un dirigible aterriza en la base de la Hermandad en San Fernando. En el casco lleva pintado un nombre: Prydwen.",
        "Y el que manda ahí lo dice algo así: nuestra misión viene de los más altos clérigos de la Commonwealth. O sea, que la cacería de toda la primera temporada, la del científico y su reliquia, la ordenaron desde Boston.",
        "En la segunda temporada llega el paladín Xander Harkness, enlace de la Commonwealth. Pilota su propio vertibird, le presta a Maximus una servoarmadura de repuesto, y le cuenta que allá en el este los clérigos no mandan. Mandan los soldados.",
        "Viene por una fuente de fusión fría, y la quiere para no perder la Commonwealth. Mientras, en el oeste, los capítulos que se aliaron contra Boston empiezan a dudar, por miedo a una represalia.",
        "Xander termina mal: en una embotelladora llama bebés abominación a unos niños necrófagos y quiere matarlos. Maximus lo mata con su propio supermartillo.",
        "Jorge Antonio tiene una teoría: que la Hermandad de la Commonwealth sea el Instituto disfrazado, como un caballo de Troya. Nadie la ha confirmado, Jorge. Pero un paladín con armaduras de sobra, que viene por fusión fría, da qué pensar.",
        "Si el Prydwen sigue en el cielo y hay un Elder Maxson al frente, solo dos finales encajan: el de la Hermandad, o el de los Minutemen sin tocar el dirigible.",
        "Arthur Maxson nació en dos mil doscientos sesenta y siete: en la serie tendría veintinueve años.",
        "[deadpan] La serie no eligió final. Solo pintó un nombre en un casco, y dejó que lo leyéramos.",
    ]},
    {"id": "mundo", "frases": [
        "Y fuera del juego, la Commonwealth también volvió a la vida.",
        "Cuando salió la serie, en abril de dos mil veinticuatro, las ventas de Fallout cuatro en Europa subieron más de siete mil quinientos por ciento en una semana, y fue el juego más vendido de la región.",
        "Adán nos contó que conoció Fallout por el cuatro, y que apenas hizo su robot. Bienvenido, Adán: eres de los de ese siete mil quinientos por ciento. Y tranquilo, que el robot no te va a juzgar; el que sí te va a juzgar es Codsworth.",
        "Todd Howard dijo que Fallout cinco va a existir en un mundo donde lo de la serie pasó, o está pasando.",
        "De la tercera temporada solo hay datos sueltos: Aaron Paul se suma al reparto, no hay fecha de estreno, y nada oficial dice que vaya a la Commonwealth.",
    ]},
    {"id": "cierre", "frases": [
        "Así que esta es la respuesta. Nueve años después, Nick sigue sin cameo, Shaun sigue sin crecer, y la Hermandad de la Commonwealth manda desde un dirigible con nombre de leyenda. Pero algo la tiene contra las cuerdas.",
        "¿Qué es? La serie no lo dice. ¿Lo que quedó del Instituto, los supermutantes del Mar Resplandeciente, o algo que aún no conocemos? Dímelo en los comentarios, y dime con qué facción terminaste tú Fallout cuatro.",
        "Todos los comentarios se leen, y los mejores salen en la próxima transmisión.",
        "Y si lo tuyo es Skyrim, en Crónicas de Tamriel también contamos lo que el juego no te dice. Allá no hay dirigibles, pero los dragones vuelan igual.",
        "[deadpan] Esto fue Radio Yermo. Suscríbete, deja a Codsworth en paz, y recuerda: en la Commonwealth, el futuro siempre lo decide alguien desde el cielo.",
    ]},
]

# ------------------------------------------------------------------ filtro de radio (modo B, nucleo/voz_fx.py → mezcla)
VOZ_FX_DEFECTO = "tinte"                     # los datos: narrador cerca del micrófono con un toque de radio
VOZ_FX = {"intro_0": "radio+sintonia", "subs_0": "radio+sintonia", "subs_1": "radio",
          "cierre_0": "radio", "cierre_4": "radio+sintonia"}
for _e in ESCENAS:                            # el remate de cada capítulo sale por la radio del Yermo
    if _e["id"].startswith("c") and _e["id"][1:].isdigit():
        VOZ_FX[f"{_e['id']}_{len(_e['frases']) - 1}"] = "radio"
