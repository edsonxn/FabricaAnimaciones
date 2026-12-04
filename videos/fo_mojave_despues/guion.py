# -*- coding: utf-8 -*-
"""GUION — «Fallout New Vegas: qué pasó con el Mojave DESPUÉS» (Radio Yermo, 5.º largo, 3-dic-2026).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Radio Yermo); receta y voz de `videos/fo_yermo_capital/guion.py`.
Datos: `_investigacion.md` (Nukapedia EN con la URL de cada dato; páginas de los 8 episodios de la T2; PC Gamer / GamesRadar /
Bethesda.net para lo de los creadores). Nombres en español de fallout.fandom.com/es; «Shady Sands» se queda así (FNV en español
no lo traduce). La voz NO cita fuentes; las frases de personajes van PARAFRASEADAS («algo así como»): la serie tiene doblaje
y el juego solo subtítulos, nada entre comillas como cita literal.
SIN CONFIRMAR y dicho como tal: el mapa de Quintus (Gran Vacío / la Divisoria), Joshua Graham y Lanius en la T3 (filtraciones de
rodaje). La fecha de Shady Sands se cuenta como contradicción (2277 / «justo después» / 2291 / «más de veinte años»).
Referencia: ghoul explains (fórmula del 2-dic, tema 1). Orden: de lo pequeño a lo grande, la Legión y House al final.
Comentarios (R18/R46/R50, ≤ 10 d, ninguno usado antes): 5 agradecimientos con remate dentro del capítulo que toca y 3 críticas
con contraburla (del comentario, no de la persona); «todos se leen» solo en el cierre.
Handles: gracias @orionesquivel9334 @rrrlll4549 @josephnina9786 @guanaguaro-lo1xh @Hertt · burla @mauritole @cristiannicolas5914 @jorge-bxvnw.
Suscripción con la cifra real (32 de 1 282 vistas = 2,5 %, `yt metricas` 2-dic), redactada distinta a fo_yermo_capital.
"""

TITULO = "Fallout New Vegas: qué pasó con el Mojave DESPUÉS"
ARCHIVO = "fo_mojave_despues"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {}
CER_MAX_POR_FRASE = {"c2_2": 0.015, "c3_1": 0.04, "c3_5": 0.016, "c4_1": 0.017, "c4_2": 0.062, "c6_0": 0.037, "c6_1": 0.048,
                     "c6_3": 0.016, "c8_6": 0.022, "c10_1": 0.045, "c11_4": 0.027, "c11_6": 0.042, "c13_6": 0.031, "cierre_3": 0.028}   # 3-dic: solo nombres (Whisper: Gulf/Prim/Can/Cannes/Novak/Query/Ven y/Good Springs/Yulises/McLean/Janie/Voltec/Hurt/Loki)
TAIL_MAX_POR_FRASE = {"c13_4": 1.3}   # 3-dic: la frase corta final («No nombró a nadie.»), igual en 2 tomas

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    # (izq, arriba, der, abajo): quita los subtítulos/diálogos del juego en inglés de cada clip (OCR de nucleo/texto_clips.py).
    # CAMARA de efectos.py solo mueve imágenes fijas: en clips el recorte va aquí.
    recorte_por={   # subtítulos del juego: abajo = 1 − (y_min − 10)/H del OCR (_recorte.py, 3-dic)
        # 4-dic revisar-master #4/#14: marca de agua de otro youtuber arriba a la izquierda (mpaNGzC0wqY, rpEY_kz-z30) y
        # «Quicksaving…» arriba a la izquierda en 068
        "scene-010": (0.20, 0.12, 0, 0),
        "scene-064": (0.20, 0.12, 0, 0),
        "scene-068": (0.15, 0.10, 0, 0),
        "scene-104": (0.20, 0.12, 0, 0),
        "scene-105": (0.20, 0.12, 0, 0),
        "scene-004": (0, 0, 0, 0.344),
        "scene-005": (0, 0.13, 0, 0.357),   # franja arriba + subtítulo abajo
        "scene-006": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-009": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-011": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-012": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-014": (0, 0.082, 0, 0.082),   # franja de cine 900-904 px
        "scene-015": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-016": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-017": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-018": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-019": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-020": (0, 0, 0.10, 0.36),
        "scene-022": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-023": (0, 0, 0, 0.381),
        "scene-024": (0, 0.13, 0, 0.13),   # Golf abandonado (serie): franja de cine fuera
        "scene-025": (0, 0, 0, 0.311),
        "scene-026": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-027": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-028": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-029": (0, 0.13, 0.34, 0.13),   # créditos E8: franja fuera y recorte por la DERECHA (quedan el cartel FREE VIALS y el puesto JOIN THE NCR de la izquierda; fuera los nombres de los créditos)
        "scene-030": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-032": (0, 0.082, 0, 0.082),   # franja de cine 900-904 px
        "scene-033": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-036": (0, 0, 0, 0.415),
        "scene-037": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-039": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-041": (0, 0, 0, 0.311),
        "scene-046": (0.30, 0, 0, 0.326),
        "scene-047": (0.30, 0, 0, 0.324),
        "scene-048": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-050": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-051": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-052": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-059": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-060": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-065": (0, 0, 0.30, 0.206),
        "scene-069": (0, 0, 0, 0.38),
        "scene-070": (0, 0, 0, 0.313),
        "scene-073": (0, 0, 0.30, 0.296),
        "scene-074": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-076": (0, 0, 0, 0.206),
        "scene-080": (0, 0, 0, 0.343),
        "scene-086": (0.25, 0, 0, 0.293),
        "scene-087": (0, 0, 0, 0.346),
        "scene-088": (0, 0, 0, 0.346),
        "scene-089": (0, 0, 0, 0.387),
        "scene-090": (0, 0, 0, 0.311),
        "scene-091": (0, 0, 0, 0.33),   # subtítulos del diálogo de Joshua Graham (y su rótulo arriba-der. sale por los lados)
        "scene-092": (0, 0, 0, 0.33),   # subtítulos del diálogo de Joshua Graham
        "scene-095": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-097": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-098": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-101": (0, 0.128, 0, 0.404),   # franja arriba + subtítulo abajo
        "scene-102": (0.30, 0, 0, 0.324),
        "scene-103": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-106": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-107": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-108": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-109": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-110": (0, 0, 0, 0.38),
        "scene-111": (0, 0, 0, 0.381),
        "scene-112": (0, 0, 0, 0.2),
        "scene-113": (0, 0, 0, 0.246),
        "scene-114": (0, 0, 0, 0.389),
        "scene-115": (0, 0, 0, 0.289),
        "scene-117": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-118": (0, 0.082, 0, 0.082),   # franja de cine 900-904 px
        "scene-119": (0, 0.082, 0, 0.082),   # franja de cine 900-904 px
        "scene-120": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-121": (0, 0, 0.30, 0.206),
        "scene-123": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-127": (0, 0, 0, 0.204),
        "scene-128": (0, 0, 0, 0.311),
        "scene-130": (0, 0, 0, 0.265),
        "scene-131": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-132": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-133": (0, 0.1, 0, 0.1),   # franja de cine 864 px
        "scene-134": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-135": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-136": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-137": (0, 0, 0.18, 0.344),
        "scene-138": (0, 0.13, 0, 0.13),   # franja de cine de origen (+ «prime» abajo-izq.) fuera (rev. 3-dic, hallazgo 2)
        "scene-140": (0, 0, 0, 0.376),
        "scene-141": (0, 0, 0, 0.38),   # pausa de Perlman (mismo video y subtítulo que scene-110)
    },
    yt=dict(sufijo="Fallout New Vegas", min_s=40, max_min=240, alto=1080,
            evitar_canales=["AdayCanarioWTF", "chrom3rat", "Lone Wolfhound"]),   # webcam fija · Tale of Two Wastelands · mods
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de New Vegas (armar_musica_ost.py, audio/ost/_ids.json)
MEZCLA = dict(fx_bajo_voz=(9.0, 140.0))   # SFX y sonido de los clips ~9 dB debajo del Locutor y sin graves (regla del 2-dic)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] Buenos días, Mojave. Aquí Radio Yermo, transmitiendo desde una colina con vista al Strip. O a lo que queda de él.",
        "En Fallout New Vegas, tú decidías quién se quedaba con todo: la RNC, la Legión de César, el señor House, o nadie. Cuatro finales, y el juego nunca dijo cuál era el bueno.",
        "Quince años después, la serie de Prime Video volvió a New Vegas. Y sus creadores lo dijeron así: quince años más tarde, cada facción puede creer que ganó.",
        "Pero la serie sí enseña qué quedó en pie. Y no es lo que esperabas.",
        "Una capital borrada por una bomba, en un año que ni la propia serie se sabe. Un robot que pasó diez años creyendo que era una máquina de refrescos. Y una nota de César que alguien se comió para quedarse con el trono.",
    ]},
    {"id": "linea", "frases": [
        "Primero, las fechas. New Vegas pasa en dos mil doscientos ochenta y uno: le disparan al Mensajero en Goodsprings, y la Segunda Batalla de la Presa Hoover decide de quién es el Mojave.",
        "La segunda temporada de la serie pasa en julio de dos mil doscientos noventa y seis. Quince años de hueco. Y en medio, ni Fallout cuatro ni Fallout setenta y seis dicen una sola palabra del Mojave.",
        "Así que todo lo que sigue sale de la serie. Y conviene repasarlo: en julio, Bethesda confirmó que está rehaciendo New Vegas.",
    ]},
    {"id": "c1", "frases": [
        "Capítulo uno. Shady Sands, la capital perdida.",
        "En New Vegas, Shady Sands es la capital de la RNC: casi treinta y cinco mil habitantes. Nunca la pisas, pero de ahí sale todo lo que la RNC tiene en el Mojave.",
        "En la serie ya no existe. Hank MacLean manda al centro a un caravanero con la mente controlada y una bomba nuclear. Antes de que estalle, un mecánico mete a su hijo en un refrigerador. Y ese niño del refrigerador, años después, es Maximus.",
        "¿Y cuándo pasó? Una pizarra del Refugio cuatro dice dos mil doscientos setenta y siete: antes de New Vegas, cuando en el juego la ciudad sigue en pie. Todd Howard dijo que fue justo después del juego. La web oficial de la temporada dos dice dos mil doscientos noventa y uno. Y el Necrófago dice que pasó hace más de veinte años.",
        "Orion nos escribió que la Guía de supervivencia del Yermo no lo preparó para esto. Tranquilo, Orion: a los guionistas tampoco.",
        "Y un detalle del propio juego: en el Campamento McCarran, el jefe de científicos de la RNC ya calculaba que la república pasaría hambre hacia dos mil doscientos noventa y uno.",
        "[deadpan] La bomba no mató a la RNC. Solo le ahorró la espera.",
    ]},
    {"id": "c2", "frases": [
        "Capítulo dos. La RNC.",
        "En su mejor final, la RNC gana la presa, se queda con todo el Mojave y negocia anexarse el Strip. En los demás, se repliega a la frontera.",
        "Quince años después, el Campamento Golf está abandonado. Y cerca de Primm queda un puesto de la RNC con tres soldados: la capitana Rodríguez, un ranger, y Biff, que lleva veinticinco años en el mismo puesto.",
        "Y el Necrófago vende su posición a la Legión, a cambio de Lucy.",
        "Pero la república no está muerta. En el último episodio, un ranger veterano dispara con un rifle antimaterial desde el techo del Silver Rush, igual que en la intro de New Vegas. Y por la puerta este entra una columna de la RNC, con Rodríguez al frente.",
        "En los créditos, Freeside ya tiene oficina de reclutamiento, un ayuntamiento nuevo, y un cartel que ofrece viales gratis a los reclutas necrófagos.",
        "[sarcastic] La república más grande del Oeste, reclutando necrófagos con regalos. Eso no es una recuperación: es una oferta de temporada.",
    ]},
    {"id": "c3", "frases": [
        "Capítulo tres. El Strip.",
        "En New Vegas, los Securitrones del señor House vigilaban la puerta del Strip, y adentro todo brillaba.",
        "En la serie, esos Securitrones están hechos pedazos en la entrada, junto a Reyes de Freeside convertidos en necrófagos salvajes. Adentro, el Strip está vacío e irradiado. Y de Gomorra sale una garra mortal.",
        "Hay cuatro. En el Atomic Wrangler, el cantinero Shotgun Jeff dice que subieron de Quarry Junction, la cantera del sur. Para él es otro cambio de gerencia: primero la RNC, luego la Legión, luego un ejército de robots. Ahora, garras mortales.",
        "Y no llegaron solas: alguien las soltó sobre Las Vegas. Quién, lo vas a oír más adelante.",
        "Mauri nos escribió que todos los enemigos son muy fáciles, que si dominas el juego es pan comido. Mauri, date una vuelta por Quarry Junction con nivel cinco. Y luego nos cuentas qué tal el pan.",
        "[deadpan] En Las Vegas, la casa siempre gana. Ahora la casa tiene garras.",
    ]},
    {"id": "c4", "frases": [
        "Capítulo cuatro. Los Grandes Khan.",
        "New Vegas les daba siete finales a los Khan: irse a Idaho, acabar en una reserva de la RNC, desaparecer bajo la Legión, o fundar un imperio con los Seguidores en Wyoming.",
        "La serie no eligió ninguno. En el primer episodio, una banda de Khan ocupa Novac y cuelga al Necrófago en la alberca del motel.",
        "Y Lucy les dispara desde la boca de Dinky, el dinosaurio. El mismo nido de francotirador donde Boone esperaba en New Vegas.",
        "La descripción oficial de la temporada los resume así: como las cucarachas, siempre sobreviven. Y ya tienen territorio hasta Los Ángeles, en guerra con la Legión.",
        "[sarcastic] Siete finales escritos para ellos, y acabaron donde nadie los mandó. Muy Khan, la verdad.",
    ]},
    {"id": "c5", "frases": [
        "Capítulo cinco. Víctor, el robot vaquero.",
        "Víctor es el Securitrón vaquero que te vigila desde que despiertas en Goodsprings. Si ayudaste al pueblo, en el final de House se queda ahí como regalo de su jefe. Y como espía.",
        "Quince años después, aparece en el Campamento Golf abandonado. Y dice algo así: me pasé los últimos diez años creyendo que era una máquina de refrescos.",
        "A sus hermanos les fue peor: en la entrada del Strip hay Securitrones destrozados por todos lados. Y en un recuerdo de antes de la guerra, Víctor saluda a Cooper Howard en el Lucky treinta y ocho.",
        "Y Justin Theroux, el actor de House, cree que Víctor se diseñó a partir de Cooper Howard: un vaquero de la tele, convertido en robot.",
        "[deadpan] El robot más leal del Mojave, confundido con una expendedora. Y ni así le dieron cambio.",
    ]},
    {"id": "c6", "frases": [
        "Capítulo seis. Goodsprings y Primm.",
        "Justo ahí, en ese cementerio, empezó todo, cuando Benny le dispara al Mensajero el once de octubre, y despiertas en la casa del doctor Mitchell el diecinueve, a las ocho de la mañana. Ocho días en coma.",
        "En la serie, Goodsprings no sale ni una vez. Primm sí, en los créditos del primer episodio: el Bison Steve, el Mojave Express, y un Protectrón con sombrero vaquero.",
        "Un guiño a Primm Slim, el robot sheriff tan lento que en un final se le escapan los ladrones.",
        "Pero el Goodsprings de verdad existe, en Nevada. Desde dos mil veintidós, ahí se hace una fiesta de fans de Fallout. Y en noviembre del año pasado se aparecieron sin avisar Walton Goggins y Aaron Moten: el Necrófago y Maximus, en el pueblo del juego.",
        "[deadpan] En el juego, todo el mundo quería salir de Goodsprings cuanto antes. En la vida real, hasta el Necrófago fue de visita.",
    ]},
    {"id": "c7", "frases": [
        "Capítulo siete. La Presa Hoover.",
        "Toda la guerra de New Vegas era por esto: luz y agua para el Mojave. La Segunda Batalla tiene cuatro desenlaces: gana la RNC, gana la Legión, gana House, o te la quedas tú con tus robots.",
        "¿Y en la serie? Nada. La presa solo aparece en un cartel borroso y dentro de una bola de nieve. Nadie dice quién la controla en dos mil doscientos noventa y seis.",
        "Lo más cerca es el Campamento McCarran, en los créditos del cuarto episodio: la RNC contra la Legión, con esqueletos en el suelo.",
        "Y dos detalles del juego que casi nadie vio: de las seis turbinas solo funcionan cuatro, y en la batalla final los legionarios llevan máscara para que el juego ahorrara memoria.",
        "[sarcastic] Toda una guerra por la presa, y quince años después cabe en una bola de nieve.",
    ]},
    {"id": "c8", "frases": [
        "Capítulo ocho. La Hermandad del Acero.",
        "En New Vegas, el capítulo del Mojave vive escondido en el búnker de Hidden Valley, después de perder Helios One contra la RNC. Y en sus finales acaba enterrado bajo los escombros, expulsado, o en tregua con la RNC.",
        "En la serie, el capítulo del Mojave no aparece. Ni un paladín.",
        "La Hermandad desentierra el Área cincuenta y uno, y ahí se reúnen cuatro capítulos del oeste. Sin invitar a la Commonwealth.",
        "Hasta que estalla una guerra civil dentro de la Hermandad, con un dirigible derribado. Todo por ganarse el reconocimiento del Elder Maxson, allá en el este.",
        "Un oyente nos escribió que esta radio tenía contenido para rato si metía a los otros Fallout. Tenía razón: hace poco contamos cómo un niño de Fallout tres llegó a Elder. Ahora el oeste entero se mata por caerle bien.",
        "¿Y por qué el Área cincuenta y uno no estaba en New Vegas? Josh Sawyer, el director del juego, dijo que el camino no tenía nada interesante, y que los aliens ya estaban en Mothership Zeta.",
        "[sarcastic] La Hermandad del Mojave se escondió tan bien, que ni la serie la encontró.",
    ]},
    {"id": "c9", "frases": [
        "Capítulo nueve. Los desaparecidos.",
        "Hay facciones que la serie ni menciona. Los Boomers: en su mejor final, se les ve volar de vez en cuando sobre el desierto.",
        "Los Seguidores del Apocalipsis, que criaron a un niño llamado Edward Sallow: el futuro César. En un final, el nuevo César los extermina por contar de dónde salió el viejo. Y la serie, ya lo verás, tiene César nuevo.",
        "Servibot, el robot que le dice que sí a todo, tampoco sale.",
        "Lo contrario de Cristian, que nos escribió: otro canal bodrio con IA. Gracias por el otro, Cristian: quiere decir que ya viste varios, y aquí sigues escuchando.",
        "Y el gran desaparecido: el Mensajero. Tú. Quince diapositivas finales con medallas, oro y lujos. Y en la serie no aparece ni tu nombre. Lo más parecido sale al final de este programa.",
        "[deadpan] El juego terminaba diciendo que el camino del Mensajero había llegado a su fin, por ahora. Quince años después, sigue en el por ahora.",
    ]},
    {"id": "c10", "frases": [
        "Capítulo diez. Los DLC.",
        "Joshua Graham, el Hombre Quemado. Ulysses y la Divisoria. El Gran Vacío. La Sierra Madre.",
        "En el tercer episodio, el mapa de un tal Quintus marca el Gran Vacío al oeste de Jacobstown, y la Divisoria más al noroeste. Pero ese mapa parece copiado del de un fan, y el director del juego dejó esos lugares en el aire a propósito.",
        "Joseph nos felicitó por la investigación minuciosa, y se suscribió. Pues aquí va lo minucioso: un mapa de fondo, unos segundos en pantalla. No lo damos por canon hasta que la serie lo confirme.",
        "De Joshua Graham solo hay fotos filtradas del rodaje de la tercera temporada, con un grafiti que lo menciona. Si sale o no, está por verse.",
        "[sarcastic] Lo quemaron vivo, lo tiraron al Gran Cañón, sobrevivió. Y lo más cerca que ha estado de la serie es una pared pintada.",
    ]},
    {"id": "c11", "frases": [
        "Capítulo once. Los refugios de Las Vegas.",
        "En New Vegas, el Refugio veintiuno es un hotel. Sarah Weintraub te avisa que no siempre lo fue: House lo selló y lo convirtió en negocio.",
        "La serie le dio la vuelta: el letrero de Refugio veintiuno Hotel ya aparece antes de la guerra.",
        "Y debajo de la ciudad, a media milla de profundidad, hay algo que el juego nunca enseñó: una bóveda de gestión de Vault-Tec, con trampas y chips de control mental.",
        "Ahí trabaja Hank MacLean, ahí le lavan el cerebro a Biff, y ahí aparecen las cápsulas vacías de Barb y Janey Howard, con una postal: Colorado fue buena idea.",
        "Guanaguaro se fijó en otro refugio: el veintidós, el de las plantas mutantes. En la serie no hay ni rastro de ellas, y cree que el Mensajero quizá nunca pasó por ahí. Si no fue, hizo bien: en ese refugio, las plantas te atacan.",
        "[deadpan] En Las Vegas, hasta los refugios tienen sótano. Y en el sótano, siempre hay alguien de Vault-Tec.",
    ]},
    {"id": "subs", "frases": [
        "[deadpan] Interrumpimos la transmisión para un parte de audiencia.",
        "De cada cien personas que escuchan Radio Yermo, ni tres están suscritas. Si ya llevas aquí más rato que Víctor en el Campamento Golf, aprieta el botón. A él nadie le apretó nada.",
    ]},
    {"id": "c12", "frases": [
        "Capítulo doce. El Enclave.",
        "En New Vegas, los Remanentes del Enclave son unos veteranos escondidos en un búnker, que salen una última vez para la batalla de la presa. Y después, desaparecen.",
        "En la serie, el Enclave es el que paga todo. La bóveda de Las Vegas se construyó para ellos, y Hank responde a un complejo del Enclave en las Montañas Rocosas.",
        "¿Y las garras mortales del Strip? House revela quién las soltó sobre Las Vegas: los inversores. El Enclave.",
        "Pero alguien se les va a plantar. En el sexto episodio, en una iglesia de adobe con las letras de la RNC tachadas, un supermutante encapuchado anuncia que se acerca la guerra contra el Enclave.",
        "Y la voz de ese supermutante es la de Ron Perlman. El narrador de casi toda la saga. El que en New Vegas te dice que la guerra nunca cambia, y el que narra tus diapositivas del final.",
        "[deadpan] El hombre que contó tu final ahora es un supermutante que declara guerras. La guerra nunca cambia. El narrador, sí.",
    ]},
    {"id": "c13", "frases": [
        "Capítulo trece. La Legión de César.",
        "En New Vegas, si César sobrevive, entra al Strip como en un triunfo romano. Si muere, el Legado se corona como el nuevo César. Y el juego te dice quién es el sucesor: Lanius.",
        "En la serie, César está muerto, y no se sabe de qué. La Legión está en guerra civil: dos Césares, y cada uno llama falso al otro.",
        "Entre los dos campamentos está el esqueleto de Edward Sallow, con su armadura. Y en la mano, una nota con el nombre de su sucesor.",
        "En el último episodio, el Legado que interpreta Macaulay Culkin la lee, y dice algo así: yo soy César, yo soy la Legión, termina conmigo. O sea, que no nombró a nadie.",
        "Así que el Legado se come la nota, apuñala al legionario que la vio, toma el laurel dorado y se proclama César. Y marcha sobre New Vegas.",
        "Hertt nos dijo que encontró oro, y que no le importa si es IA. El Legado también se encontró oro: el laurel dorado de César. Solo que Hertt no tuvo que apuñalar a nadie para quedárselo.",
        "¿Y Lanius? En la serie, ni una palabra. Solo un cartel en fotos filtradas del rodaje de la tercera temporada.",
        "[sarcastic] Un imperio que prometía durar mil años, y no aguantó quince sin comerse sus propios papeles.",
    ]},
    {"id": "c14", "frases": [
        "Capítulo catorce. El señor House.",
        "El día de la Gran Guerra, setenta y siete cabezas nucleares venían hacia Las Vegas. House desactivó cincuenta y nueve, y los cañones láser del Lucky treinta y ocho derribaron otras nueve.",
        "En su final del juego, House gobierna New Vegas con calles ordenadas y frías. En los otros tres, muere o se queda encerrado.",
        "En la serie, el Necrófago entra al Lucky treinta y ocho, conecta un diodo, y aparece House en la pantalla, como inteligencia artificial.",
        "Y House cuenta cómo murió su cuerpo: envenenado, baleado y apaleado con una palanca, por unos viajeros errantes que tenían algo que demostrar. Justo las formas de matarlo que te daba New Vegas.",
        "El House de carne murió. Lo que volvió es una copia, alimentada con la fusión fría que compró antes de la guerra.",
        "Jorge nos pidió ponerle al locutor una cara animada con el traje del ciento uno, o lo haría él. Jorge, mira cómo le fue a House por poner su cara en un monitor. Esto es una radio. Y si quieres tu propia emisora, en el Yermo sobran frecuencias.",
        "Al final de la temporada, House parpadea en un monitor con la señal perdida, y el Necrófago se lo lleva dentro de un Pip-Boy, rumbo a Colorado. Mientras, la Legión entra a New Vegas. La tercera temporada todavía no tiene fecha.",
        "[deadpan] El hombre que salvó Las Vegas de setenta y siete bombas, ahora cabe en el bolsillo de un necrófago.",
    ]},
    {"id": "cierre", "frases": [
        "Así que esa es la respuesta. Quince años después, la RNC recluta necrófagos, la Legión se come sus papeles, House vive en un Pip-Boy y el Strip es de las garras mortales. Todas creen que ganaron. Ninguna ganó.",
        "Ahora dime en los comentarios: ¿con qué final terminaste tú New Vegas? Todos los comentarios se leen, y los mejores salen en la próxima transmisión.",
        "Y si lo tuyo es Skyrim, en Crónicas de Tamriel le pasamos la misma lupa. Allá el mundo también se acaba, pero con dragones.",
        "[deadpan] Esto fue Radio Yermo. Suscríbete, no le apuestes al Lucky treinta y ocho, y recuerda: en el Mojave, la casa siempre gana. Aunque la casa sea un Pip-Boy.",
    ]},
]

# ------------------------------------------------------------------ filtro de radio (modo B, nucleo/voz_fx.py → mezcla)
VOZ_FX_DEFECTO = "tinte"                     # los datos: narrador cerca del micrófono con un toque de radio
VOZ_FX = {"intro_0": "radio+sintonia", "subs_0": "radio+sintonia", "subs_1": "radio",
          "cierre_0": "radio", "cierre_3": "radio+sintonia"}
for _e in ESCENAS:                            # el remate de cada capítulo sale por la radio del Yermo
    if _e["id"].startswith("c") and _e["id"][1:].isdigit():
        VOZ_FX[f"{_e['id']}_{len(_e['frases']) - 1}"] = "radio"
