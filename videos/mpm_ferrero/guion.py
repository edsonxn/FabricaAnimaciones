# -*- coding: utf-8 -*-
"""GUION — Mil por Minuto, 5.º video: cómo se fabrica el FERRERO ROCHER + la temporada + la avellana + el negocio (10-dic-2026).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md) + kit nucleo/mg_planta.py (plano + contador) + nucleo/mg_docu.py + 3D nucleo/fabrica3d.py.
Datos: investigacion.md (cada cifra con su fuente; lo «NC» no se dice como hecho). Gancho de CURIOSIDAD (fórmula vigente 10-dic):
6 de cada 10 Rocher se venden en oct-dic (Guardian 2015: 61 %) + la pausa de verano en Alemania (t-online 2026) + la planta sin cámaras.
NO hay metraje público de la línea de Rocher: la línea la cuentan el plano y el 3D (marcados RECONSTRUCCIÓN, con las patentes de la
empresa en pantalla); clips reales = avellana/Turquía, Alba, anuncios oficiales, tiendas, otras plantas Ferrero (solo si la voz habla de la empresa).
Contador: 24 M/día en Alba en temporada alta (Guardian 2015) = 277,8 por segundo (se dice «en plena temporada», «una sola planta»).
Voz: Brian C de ElevenLabs (cálido, sin prisa, de quien recorrió la planta), eleven_v4_turbo, sin [whispers]/[excited]/[shouts]. La voz no cita fuentes.
Comentario de @argomcia6405 (3-dic, Nescafé) = ÚLTIMA frase de «avellana» (avellana_11): caduca el 13-dic; si el video sale después, se quita.
"""

TITULO = "Así se FABRICA el Ferrero Rocher que regalas en NAVIDAD"
ARCHIVO = "mpm_ferrero"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="Czw3Dn181ypdrCOnPfif", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"),
           referencia=r"C:\FabricaAnimaciones\videos\_muestras_voz_fallout\04_brian.mp3")
FONETICA = {}
# Umbrales por frase (10-dic, tras leer voz/eval.json): transcripción completa y correcta; Whisper escribe «Roche/roché» por
# «Rocher» (se oye bien); la trivia y mitos_4 hablan hasta el final del archivo.
CER_MAX_POR_FRASE = {"negocio_10": .03, "mitos_4": .02, "mapa_2": .02}
TAIL_MAX_POR_FRASE = {"trivia_0": 1.3, "mitos_4": 1.1}

SECUENCIA = dict(
    fuente="yt",
    recorte_por={"scene-062": 0.07, "scene-023": 0.11, "scene-125": 0.11},   # franjas de cine + «ASC code» del anuncio (10-dic)
    video_s=99999,
    clip_s=7.5,             # canal de fábricas: cortes algo más rápidos que los de juegos
    transicion="slideleft",
    fundido=0.30,
    ambiente=0.0,
    ambiente_por={},
    yt=dict(sufijo="", min_s=60, max_min=240, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(
    estilo="Modern documentary underscore about a luxury chocolate factory and big family business at Christmas: warm strings, "
           "light celesta and soft bells, gentle mechanical percussion like a confectionery line ticking, elegant and curious, "
           "instrumental only, no vocals, unobtrusive under narration.",
    escenas={
        "intro": ("golden and curious, a soft sparkle then building momentum", 4),
        "origen": ("warm post-war Italian village nostalgia, accordion-like warmth, humble beginnings growing", 3),
        "suscripcion": ("light and friendly, the pulse keeps going", 3),
        "proceso": ("precise mechanical rhythm, ovens and moulds, fascinating and warm", 4),
        "trivia": ("playful quiz pulse, light ticking", 3),
        "proceso_2": ("high-speed confectionery line, chocolate flowing, steady and elegant", 4),
        "temporada": ("festive Christmas sparkle with a cheeky summer contrast, elegant", 3),
        "avellana": ("earthy, serious and calm, Black Sea orchards, restrained tension", 2),
        "negocio": ("ambitious and rising, family empire, bigger drums", 4),
        "mitos": ("investigative and playful, slightly mischievous", 3),
        "mapa": ("expansive, travelling, wide", 3),
        "cierre": ("resolved and warm, gentle festive outro", 2),
    },
    tramos=[(["intro"], "Begin with a soft golden sparkle. Keep a steady pulse to the end."),
            (["origen", "suscripcion"], "Warm and nostalgic, then growing, then friendly. End on a held tone."),
            (["proceso"], "Mechanical and precise from the start. Keep the pulse; end flowing."),
            (["trivia", "proceso_2"], "Playful quiz first, then an elegant high-speed line."),
            (["temporada"], "Festive and sparkling, with a light cheeky turn. End on a held tone."),
            (["avellana"], "Earthy, calm and serious, restrained, respectful. End softly."),
            (["negocio"], "Ambitious and rising throughout; end on a strong held chord."),
            (["mitos", "mapa"], "Playful investigation, then wide and travelling."),
            (["cierre"], "Resolved, warm and festive, ending softly in the last seconds.")],
)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[curious] Una esfera dorada. Un papel que cruje. Y adentro, una avellana entera.",
        "De cada diez Ferrero Rocher que se venden en el año, seis se venden en los últimos tres meses. [short pause] Navidad, básicamente.",
        "Y en Alemania pasa algo todavía más raro: cuando llega el verano, la propia empresa lo saca de las tiendas. A propósito.",
        "La fábrica donde nace tampoco ayuda: casi nunca deja entrar cámaras. [short pause] Ni celulares. Ni una libreta.",
        "Así que lo vamos a armar pieza por pieza, con lo que sí se sabe: sus patentes, su etiqueta y lo que contaron los pocos que entraron.",
        "Un horno de treinta y cinco metros. Una hoja de barquillo llena de medias esferas. Una de cada cuatro avellanas del mundo. Y un gobierno entero investigando cuánto paga por esa avellana.",
        "Abrimos el papel dorado.",
        "[amused] Y mira la esquina: ese contador son los Ferrero Rocher que salen de una sola planta, en plena temporada, desde que empezó este video.",
    ]},
    {"id": "origen", "frases": [
        "Todo empieza en Alba, un pueblo del norte de Italia, en 1946.",
        "Acaba de terminar la guerra y el cacao es un lujo. [short pause] Un pastelero, Pietro Ferrero, hace lo que haría cualquiera con poco dinero: usar lo que sobra en su región.",
        "Y en el Piamonte, lo que sobra son avellanas.",
        "Mezcla avellana con un poco de cacao y hace una barra de pasta dulce. Le pone el nombre de un personaje del carnaval de su tierra, y la envuelve en papel de aluminio.",
        "[short pause] Guarda ese detalle del papel brillante. Vuelve más adelante.",
        "Su hijo Michele convierte esa pasta en algo que conoces muy bien: en 1964 sale el primer frasco de Nutella.",
        "Después llegan los chocolates Kinder, los Tic Tac y el huevo Kinder Sorpresa.",
        "Y en 1982 llega a las tiendas la esfera dorada: Ferrero Rocher.",
        "Rocher, en francés, significa roca.",
        "Se cuenta que el nombre viene de la gruta de Lourdes, en Francia, donde según la tradición se apareció la Virgen. Michele era tan devoto que ponía una imagen de la Virgen en cada fábrica y en cada oficina.",
        "[thoughtful] Murió en 2015. [short pause] Un 14 de febrero, el día de San Valentín. Para un hombre que vendió millones de chocolates de regalo, no deja de ser curioso.",
        "La empresa sigue siendo de la familia. Nunca ha salido a la bolsa. Y arriba de todo está su hijo, Giovanni Ferrero.",
    ]},
    {"id": "suscripcion", "frases": [
        "Antes de entrar a la planta: casi nadie de los que ven Mil por Minuto está suscrito. Si te gusta saber cómo se hace lo que compras, suscríbete. Es gratis, y nos ayuda a abrir la siguiente fábrica.",
        "[amused] Ahora sí. Ponte la cofia. Sin reloj, sin anillos y sin celular.",
    ]},
    {"id": "proceso", "frases": [
        "Estación uno: las avellanas.",
        "Llegan por toneladas, y lo primero es separarlas por tamaño. La del centro tiene que medir justo lo que debe. [short pause] Si es más grande o más chica, el bocado ya no cruje igual.",
        "Estación dos: el horno. Un tostador de treinta y cinco metros, por el que la avellana avanza a un metro por minuto.",
        "Haz la cuenta: cada avellana pasa unos treinta y cinco minutos ahí dentro.",
        "No es para que se vea bonita. El tostado le saca el sabor y la deja lista para durar fresca en la caja.",
        "Las avellanas enteras más parejas se apartan para el centro. Las demás terminan picadas o molidas.",
        "Estación tres: el barquillo. [short pause] Y aquí está el truco que casi nadie conoce.",
        "La esfera no se hace de una en una. En una patente de la empresa se ve cómo: la masa se hornea en una placa con filas y columnas de huecos, y sale una hoja crujiente llena de medias esferas, todas pegadas entre sí.",
        "[amused] Como una caja de huevos, pero de oblea.",
        "Estación cuatro: la crema. Cada media esfera se llena de crema de avellana y cacao.",
        "Y aquí hay un problema de ingeniería: el barquillo odia la humedad. Si el relleno tuviera agua, en unos días la oblea estaría blanda.",
        "Por eso la crema es grasa y casi sin agua, y las orillas se sellan con chocolate. Otra patente de la empresa, de los años ochenta, lo explica justo así.",
        "Estación cinco: el corazón. En la crema se hunde una avellana entera, ya tostada.",
        "Estación seis: el cierre. Dos hojas de medias esferas se juntan, una contra la otra, como si cerraras la caja de huevos. [short pause] Se recorta lo que sobra, y quedan las bolas.",
    ]},
    {"id": "trivia", "frases": [
        "Pregunta rápida, y la respuesta va al final. [short pause] ¿Cuántas personas trabajan a la vez en la línea principal de Rocher de la planta de Alba? ¿A, sesenta y cuatro? ¿B, seiscientas cuarenta? ¿O C, mil doscientas?",
        "Déjala en los comentarios antes de que te la diga.",
    ]},
    {"id": "proceso_2", "frases": [
        "Estación siete: la primera capa. La bola recibe un baño de chocolate y se cubre de avellana picada. Esa es la costra rugosa que ves por fuera.",
        "Estación ocho: el baño final, de chocolate con leche, que amarra todo.",
        "Y ese chocolate también lo controla la empresa: en Estados Unidos abrió su propia fábrica de chocolate en 2024, para el Rocher y otras de sus marcas.",
        "Estación nueve: se enfría, para que el chocolate quede firme antes de tocar el papel.",
        "Estación diez: la revisión. En esta empresa hay más de dos mil catadores certificados: gente entrenada para probar y decir si algo sabe exactamente como debe.",
        "Estación once: el papel dorado.",
        "Cada pieza se envuelve en papel dorado y se sienta en un capacillo café, como un pastelito. [short pause] ¿Te acuerdas del papel de aluminio de 1946? Es el mismo instinto: que brille antes de que lo pruebes.",
        "Estación doce: la caja. La de dieciséis, la de veinticuatro, la pirámide de Navidad. Todas transparentes: este bombón se vende con la vista.",
        "Al final, lo que tienes en la mano pesa doce gramos y medio. Y más de la cuarta parte es avellana: unos tres gramos y medio.",
        "La marca dice que en cada Rocher van más de tres avellanas en total.",
        "Ahora, la escala. Cuando unos periodistas entraron a Alba en 2015, en plena temporada la planta sacaba hasta veinticuatro millones al día.",
        "Eso son unos dieciséis mil setecientos por minuto. [amused] Este canal se llama Mil por Minuto, y aquí se quedaría corto casi diecisiete veces.",
        "En otra visita, en 2024, se habló de doce millones de piezas diarias en total. Las cifras cambian según la temporada y lo que cuente cada quien, pero el tamaño no: son millones, todos los días.",
        "Y la línea principal de Rocher la mueve muy poca gente. [short pause] Cuánta, exactamente, te lo digo al final.",
    ]},
    {"id": "temporada", "frases": [
        "¿Y por qué tanta producción se amontona al final del año?",
        "Porque el Rocher casi no se compra para uno. Se regala. [short pause] Por eso seis de cada diez se venden entre octubre y diciembre.",
        "Y luego está el verano.",
        "En Alemania, cada año, el Rocher desaparece de los anaqueles en los meses de calor, junto con otros chocolates de la marca. La empresa lo llama su pausa de verano.",
        "La razón que da: el calor puede cambiar el sabor y la textura, y en el camión o en la bodega no siempre se puede garantizar el frío. [short pause] Prefieren no venderlo a venderlo derretido.",
        "Regresa a finales de agosto. Y la fecha no la pone el calendario: la pone el termómetro.",
        "Los anuncios hicieron el resto. En Reino Unido, en 1993, salió un comercial de una fiesta elegante en la casa de un embajador, con una pirámide de Rocher.",
        "Se volvió tan famoso que una televisora británica lo puso entre los mejores anuncios de la historia de ese país. [amused] Y lo parodiaron durante años.",
        "En México, a mediados de los dos mil, la cara de la Navidad de Rocher fue nada menos que Luis Miguel.",
        "La idea siempre fue la misma: un regalo que parece caro, y que cabe en el carrito del súper.",
    ]},
    {"id": "avellana", "frases": [
        "Ahora sigamos la materia prima más importante: la avellana.",
        "Esta empresa se queda con alrededor de una de cada cuatro avellanas que se cosechan en el mundo.",
        "Y la mayoría sale de un solo país: Turquía. En la costa del Mar Negro se produce alrededor de seis de cada diez avellanas del planeta.",
        "Cuando un comprador es tan grande, cualquier movimiento suyo mueve el precio.",
        "En 2022, la autoridad de competencia de Turquía abrió una investigación: los productores se quejaban de que la empresa les pagaba poco.",
        "El caso se cerró en 2024 con condiciones: la empresa no puede pagar menos del precio de referencia, y no puede comprar más de cien mil toneladas por temporada.",
        "[serious] Y hay una parte más incómoda. En 2019, varios reportajes documentaron jornaleros, incluidos niños, cosechando avellana en Turquía con jornadas largas y paga muy baja, en huertos que terminaban surtiendo a la cadena de la empresa.",
        "La empresa respondió que quiere eliminar el trabajo infantil de toda su cadena, se alió con la Organización Internacional del Trabajo, y dice que ya puede rastrear el noventa y siete por ciento de sus avellanas hasta el agricultor que las cosechó.",
        "También compró una procesadora de avellana en Turquía en 2014, y tiene sus propias fincas de avellano en varios países, como Chile, donde son más de cuatro mil hectáreas.",
        "Y aun así, el clima manda: en 2025, después de unas heladas en Turquía, el precio de la avellana se duplicó en unos meses.",
        "Por cierto: en el video del Nescafé, un espectador nos escribió que el problema de fondo casi nunca está en el escándalo, sino en los contratos. [short pause] Tenía razón. Aquí el pleito más grande no fue por una nota roja: fue por un precio y un contrato.",
    ]},
    {"id": "negocio", "frases": [
        "Ahora, el dinero.",
        "En el año fiscal que terminó en agosto de 2025, el grupo Ferrero facturó diecinueve mil trescientos millones de euros.",
        "Tiene casi cuarenta y nueve mil empleados y treinta y seis plantas.",
        "Y eso es solo una parte. Arriba hay otra empresa de la familia que lo junta todo: sumando, son veintidós mil trescientos millones de euros y sesenta y cuatro plantas.",
        "Esa empresa de arriba es, al cien por ciento, de un solo hombre: Giovanni Ferrero. [short pause] Su fortuna ronda los cuarenta y ocho mil millones de dólares. Es uno de los dos hombres más ricos de Italia.",
        "¿Y cómo se crece así sin vender acciones en la bolsa? [short pause] Comprando.",
        "En 2018 se quedó con los dulces de Nestlé en Estados Unidos, por dos mil ochocientos millones de dólares. En 2019, con las galletas de Kellogg. Y en 2025, con los cereales de WK Kellogg, por tres mil cien millones.",
        "Con la compra de los dulces de Nestlé pasó a ser la tercera dulcera más grande de Estados Unidos.",
        "¿Y en México? La propia empresa dice que tiene alrededor del treinta por ciento del mercado de chocolates.",
        "Tiene una planta en San José Iturbide, Guanajuato, desde hace más de diez años. Ahí hace Kinder y Nutella: más de treinta y cinco mil toneladas al año.",
        "[short pause] Pero no Rocher. El que compras aquí viene importado.",
        "Una caja grande de treinta y dos piezas, en una tienda de membresía, sale en unos trescientos noventa pesos. [short pause] Más o menos doce pesos por bombón.",
        "Doce pesos por doce gramos y medio. Por peso, el Rocher cuesta casi mil pesos el kilo.",
    ]},
    {"id": "mitos", "frases": [
        "Ahora, los mitos. Vamos a separarlos con datos.",
        "Primero: ¿un Rocher tiene siete capas? [short pause] Nadie en la empresa da ese número. Lo que sí se puede contar son cinco partes: la avellana entera, la crema, el barquillo, la costra de chocolate con avellana picada y el baño final de chocolate con leche.",
        "Segundo: ¿lleva aceite de palma? [short pause] Sí, está en la lista de ingredientes. La empresa dice que desde 2015 usa solo aceite de palma certificado, separado del convencional y rastreable hasta el molino.",
        "Tercero: ¿la avellana del centro siempre es entera? [short pause] Eso promete la marca: una entera, del tamaño justo. Por eso las separan por medida desde la primera estación.",
        "Cuarto: ¿hay Rocher falsos? [short pause] Sí, y muchos. En China, la empresa pasó unos cinco años en tribunales contra una imitación dorada que costaba un tercio, y ganó en 2008.",
        "Y en 2017, la policía de ese país encontró una fábrica con trescientos mil Rocher falsos.",
        "Quinto: ¿en verano no se vende en ningún lado? [short pause] Tampoco. La pausa de verano es de algunos países, como Alemania. No es una regla mundial.",
    ]},
    {"id": "mapa", "frases": [
        "Hagamos el mapa completo.",
        "En Italia, en Alba: la planta más grande de la empresa. Tan grande, que ahí trabaja alrededor de una de cada cinco personas del pueblo.",
        "En Polonia y en Canadá, otras plantas que también hacen Rocher. La de Canadá surte a Norteamérica.",
        "En Turquía, en la costa del Mar Negro, los huertos de avellana. Y en Chile, sus propias fincas.",
        "En Illinois, su fábrica de chocolate. Y en Guanajuato, su planta mexicana.",
        "Y de ahí, la caja dorada viaja hasta el anaquel del súper, justo a tiempo para diciembre.",
    ]},
    {"id": "cierre", "frases": [
        "Así que la próxima vez que abras uno, piensa en todo lo que pasó para llegar ahí.",
        "Una avellana que viajó desde el Mar Negro. Media hora en un horno de treinta y cinco metros. Una hoja de barquillo que se cerró como caja de huevos. Dos baños de chocolate. Y un papel dorado que empezó como papel de aluminio en 1946.",
        "La respuesta de la trivia: [short pause] la A. En la línea principal de Rocher de Alba trabajan unas sesenta y cuatro personas a la vez. Y casi todas están ahí para revisar, no para fabricar.",
        "Y el contador de la esquina: mientras veías este video, en plena temporada, esa planta sacó más de doscientos mil Rocher.",
        "Si quieres que entremos a la fábrica de otra marca, dime cuál en los comentarios. Y suscríbete a Mil por Minuto: aquí desarmamos lo que compras todos los días.",
    ]},
]
