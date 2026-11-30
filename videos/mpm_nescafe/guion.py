# -*- coding: utf-8 -*-
"""GUION — Mil por Minuto, 4.º video: cómo se fabrica el NESCAFÉ + el pleito de Nestlé con los cafeticultores de Chiapas (30-nov-2026).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md) + kit nucleo/mg_planta.py (plano de línea con íconos de café) + nucleo/mg_docu.py
(R48: ticket, balanza y embudo de merma, nuevos). Datos: investigacion.md (cada cifra con su fuente; lo «NC» no se dice como hecho).
Gancho: noticia caliente (desmentido de Nestlé del 29-nov sobre el comunicado FALSO de Honduras + la marcha de Tapachula del 23-nov).
Lo que dicen los productores se dice COMO LO DICEN ELLOS («denuncian», «dicen recibir»), nunca como hecho de la empresa.
Ni villana ni heroína: la cuenta 43 contra 580 se hace con la conversión real (grano verde → soluble).
Voz: Brian C de ElevenLabs (cálido, sin prisa), eleven_v4_turbo, sin [whispers]/[excited]/[shouts]. La voz no cita fuentes.
"""

TITULO = "Así se FABRICA el Nescafé y el PLEITO con Chiapas"
ARCHIVO = "mpm_nescafe"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="Czw3Dn181ypdrCOnPfif", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"),
           referencia=r"C:\FabricaAnimaciones\videos\_muestras_voz_fallout\04_brian.mp3")
FONETICA = {}
CER_MAX_POR_FRASE = {"intro_3": .09, "origen_3": .07, "negocio_9": .05}   # cifras escritas con $ y dígitos por Whisper
TAIL_MAX_POR_FRASE = {"origen_3": .8, "origen_4": 1.2, "trivia_1": 1.15, "negocio_1": 1.1, "negocio_8": 1.2, "negocio_9": 1.15}   # habla hasta el final del archivo

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=7.0,
    transicion="slideleft",
    fundido=0.30,
    ambiente=0.0,
    ambiente_por={},
    yt=dict(sufijo="", min_s=60, max_min=240, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 40

LYRIA = dict(
    estilo="Modern documentary underscore about a coffee factory and a price dispute: warm marimba and nylon guitar textures from "
           "southern Mexico over a tight industrial pulse, curious and investigative, instrumental only, no vocals, unobtrusive under narration.",
    escenas={
        "intro": ("intriguing newsroom tension, a soft hit then building curiosity", 4),
        "pleito": ("serious and grounded, steady pulse, respectful of farmers", 4),
        "falso": ("mischievous investigative mood, light suspense", 3),
        "suscripcion": ("light and friendly, the pulse keeps going", 2),
        "origen": ("warm 1930s Swiss-laboratory nostalgia, gentle and curious", 3),
        "proceso": ("precise mechanical rhythm, roasting drums and steam, fascinating", 4),
        "trivia": ("playful quiz pulse, light ticking", 2),
        "plantas": ("ambitious industrial scale, wide and confident", 3),
        "negocio": ("focused analytical tension, numbers ticking, restrained", 4),
        "mapa": ("expansive, travelling, wide", 3),
        "cierre": ("resolved and warm, gentle outro", 2),
    },
    tramos=[(["intro"], "Begin with a soft hit. Keep a steady curious pulse to the end."),
            (["pleito", "falso"], "Serious and grounded, then lightly mischievous. End on a held tone."),
            (["suscripcion", "origen"], "Friendly, then warm vintage nostalgia."),
            (["proceso"], "Mechanical and precise from the start. Keep the pulse; end flowing."),
            (["trivia", "plantas"], "Playful quiz first, then wide industrial scale."),
            (["negocio"], "Focused and analytical, restrained tension throughout; end on a held chord."),
            (["mapa", "cierre"], "Wide and travelling, then resolved and warm, ending softly in the last seconds.")],
)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[curious] Este fin de semana, Nestlé México tuvo que salir a desmentir un comunicado que nunca escribió.",
        "El papel decía que, por la presión de los cafetaleros de Chiapas, Nestlé iba a comprar en Honduras todo el café de sus fábricas en México. [short pause] Era falso.",
        "Pero el pleito que lo hizo creíble es muy real. En Chiapas, los productores dicen que Nestlé les paga cuarenta y tres pesos por kilo de café.",
        "Y en el súper, el kilo de Nescafé puede costar más de quinientos sesenta pesos.",
        "Así que hoy vamos a seguir ese grano. Del cafetal a la fábrica, y de la fábrica al frasco. [short pause] Y vamos a hacer la cuenta, con datos: a dónde se va la diferencia.",
        "Mira la esquina de tu pantalla: Nestlé dice que en el mundo se toman más de cinco mil quinientas tazas de Nescafé por segundo. Ese contador las va sumando desde que empezó este video.",
    ]},
    {"id": "pleito", "frases": [
        "Empecemos por la noticia. El lunes veintitrés de noviembre, cientos de cafeticultores de unos veinte municipios marcharon en Tapachula, en el Soconusco, la región de Chiapas que hace frontera con Guatemala.",
        "Ahí se cultiva sobre todo café robusta: la variedad fuerte y amarga que se usa para el café soluble. Y su comprador más grande es Nestlé.",
        "Denuncian que el precio les bajó de sesenta pesos por kilo a cuarenta y tres. Y que producir ese kilo les cuesta alrededor de cuarenta y cinco. [short pause] Es decir: dicen que venden con pérdida.",
        "Piden entre cincuenta y cinco y sesenta pesos. Y hablan de unas ciento sesenta y cinco mil familias en juego.",
        "Y Chiapas no es cualquier estado cafetalero: es el primer productor de café del país. Más de un tercio de todo el café de México sale de ahí.",
        "El veinticinco de noviembre, Nestlé respondió. Dijo que en la cosecha que viene le dará prioridad al café mexicano, que comprará más que el año pasado, y que pagará por encima de los precios de las bolsas de Londres y Nueva York.",
        "Lo que no dijo fue cuánto.",
        "Esa misma semana, la presidenta Claudia Sheinbaum dijo que los productores tienen razón en pedir un pago justo.",
        "El viernes veintisiete hubo una mesa en Tapachula con la Secretaría de Agricultura. Duró más de seis horas. [short pause] Y terminó sin precio. Solo acordaron hacer un padrón único de cafeticultores.",
        "La siguiente reunión es este miércoles.",
    ]},
    {"id": "falso", "frases": [
        "Y en medio de todo eso, empezó a circular en redes el famoso comunicado.",
        "Tenía el logo de Nestlé, la forma de un boletín de prensa, y una frase que encendió a todos: un acuerdo para traer de Honduras el cien por ciento del café de sus plantas en México.",
        "Nestlé lo desmintió en sus redes: dijo que es falso, y que el diálogo con los productores mexicanos y con las autoridades sigue.",
        "Pero el rumor tocó un nervio. Porque la pregunta de fondo es justa: ¿cuánto vale el grano, y cuánto vale el frasco?",
        "Para responderla, primero hay que entender cómo se hace un café que se disuelve en agua.",
    ]},
    {"id": "suscripcion", "frases": [
        "[short pause] Antes de entrar a la fábrica: en Mil por Minuto desarmamos cómo se fabrican las marcas que compras todos los días, y el negocio que hay detrás.",
        "Si te gusta saber qué hay detrás de las cosas, suscríbete. Es gratis, y la mayoría de quienes ven estos videos todavía no lo está.",
    ]},
    {"id": "origen", "frases": [
        "Esta historia empieza con un problema: café de sobra. En los años treinta, Brasil tenía tanto café que no sabía qué hacer con él.",
        "Le pidió ayuda a Nestlé, en Suiza: algo que conservara el café sin que se echara a perder.",
        "El encargado fue un químico, Max Morgenthaler. Su equipo tardó años, y en 1937 dio con la fórmula.",
        "El primero de abril de 1938, salió a la venta en Suiza. El nombre juntaba dos palabras: Nestlé y café.",
        "Al año siguiente ya se fabricaba en Inglaterra, Francia y Estados Unidos. Y en la Segunda Guerra Mundial viajó en las raciones de los soldados estadounidenses, que lo regaron por medio mundo.",
        "En México, el Nescafé se fabrica en Toluca, en el Estado de México. Y en 2022 Nestlé abrió una segunda planta, en Veracruz.",
    ]},
    {"id": "proceso", "frases": [
        "Ahora sí. Así se fabrica un frasco de Nescafé.",
        "Estación uno: el grano verde. En el cafetal se cosecha una fruta roja, la cereza. Se le quita la pulpa y la cáscara, se seca, y lo que queda es el grano verde, el café oro. Así llega a la fábrica, en costales.",
        "Estación dos: la limpieza. Se le quitan piedras, ramitas y polvo, y se revisa que el grano venga sano.",
        "Estación tres: el tostado. Aquí nace todo: el color, el sabor y el aroma. En grandes tambores que giran, el grano verde se vuelve café oscuro.",
        "Algunas mezclas se tuestan en dos lotes distintos, que luego se juntan, para lograr el sabor de la marca.",
        "Estación cuatro: la molienda. Se muele grueso. Nada que ver con el polvo fino del frasco.",
        "Estación cinco: la extracción. Y esta es la parte que casi nadie se imagina.",
        "El café molido entra a una fila de columnas enormes, como cafeteras gigantes. Por ellas pasa agua muy caliente, a presión, que sale de una columna y entra en la siguiente.",
        "En el fondo, es lo mismo que haces en tu cocina. Solo que a escala industrial, y sacándole al grano todo lo que se pueda.",
        "En el camino se atrapan los aromas, que son lo primero que se pierde. Se guardan aparte, y se le devuelven al café justo antes de envasarlo.",
        "Estación seis: el concentrado. Al café líquido se le quita buena parte del agua, hasta que queda espeso.",
        "Estación siete: el secado. Y aquí hay dos caminos.",
        "El primero, el del Nescafé Clásico: el concentrado se rocía desde lo alto de una torre llena de aire caliente. Cada gotita se seca antes de llegar al fondo, y lo que cae es polvo.",
        "Ese polvo se humedece un poco y se junta en granitos, para que se disuelva mejor y no haga terrones.",
        "El segundo camino es el de las versiones más caras: el liofilizado. El café se congela, se rompe en pedacitos, y al vacío el hielo se evapora sin derretirse.",
        "Estación ocho: el envasado. El polvo recupera sus aromas, entra al frasco o al sobre, y el frasco se sella.",
        "Y lo que sobra, el café ya usado, no se tira: se quema como combustible. En Toluca, ese bagazo de café da más de la mitad de la energía de la planta.",
    ]},
    {"id": "trivia", "frases": [
        "Una pregunta, y la respuesta te la doy al final.",
        "¿Qué país produce más café robusta en el mundo, el que se usa para el soluble? ¿A, Brasil? ¿B, México? ¿O C, Vietnam? [short pause] Déjalo en los comentarios.",
    ]},
    {"id": "plantas", "frases": [
        "La planta de Veracruz costó trescientos cuarenta millones de dólares. Se inauguró en julio de 2022, en Santa Rita, en el municipio de Veracruz.",
        "Con ella, México se volvió el país donde Nestlé produce más café en todo el mundo.",
        "Y en Toluca, en 2013, Nestlé invirtió mil seiscientos millones de pesos, y la presentó como la fábrica de café soluble más grande del mundo.",
        "Dos plantas gigantes, que necesitan muchísimo grano. Y mucho de ese grano sale de Chiapas.",
    ]},
    {"id": "negocio", "frases": [
        "Ahora sí: la cuenta.",
        "Los productores dicen recibir cuarenta y tres pesos por kilo. En el súper, hoy, un frasco de doscientos veinticinco gramos de Nescafé Clásico cuesta ciento cincuenta y nueve pesos. Eso es más de setecientos pesos el kilo. [short pause] El frasco de cuatrocientos gramos sale en unos quinientos sesenta.",
        "Parece que alguien se queda con más de diez veces lo que paga. [short pause] Pero esa comparación hace trampa.",
        "Porque un kilo de grano no hace un kilo de Nescafé. Para un kilo de café soluble hacen falta unos dos kilos seiscientos gramos de café verde. Y para cada kilo de café verde, unos cinco kilos de cereza recién cortada.",
        "O sea: detrás de cada kilo de Nescafé hay unos trece kilos de fruta que alguien cortó a mano.",
        "Ahora, el precio del grano. El robusta tiene precio mundial: se cotiza en la bolsa de Londres. El viernes veintisiete cerró en unos dos mil novecientos dólares la tonelada. Unos cincuenta y siete pesos el kilo de café verde.",
        "A ese precio, el grano que lleva un kilo de Nescafé cuesta unos ciento cincuenta pesos.",
        "Ciento cincuenta de grano, contra quinientos sesenta o setecientos en el anaquel. [short pause] La diferencia ya no es de diez veces. Pero sigue siendo grande.",
        "Y en esa diferencia va todo lo demás: el tostado, la extracción, la torre de secado, el frasco, la tapa, el camión, la tienda, los impuestos. Y la ganancia.",
        "Nestlé no publica cuánto se queda de cada frasco. Lo que sí se sabe es que el precio del grano es lo que más se mueve: a principios de noviembre, el robusta estaba arriba de tres mil doscientos dólares. En tres semanas bajó a menos de tres mil.",
        "Y cuando el precio mundial baja, quien lo siente primero es quien cortó la cereza.",
        "Por eso el pleito no es por el precio del frasco. Es por el precio del kilo en Chiapas: los productores dicen que con cuarenta y tres pesos no les alcanza ni para cubrir lo que les cuesta producirlo.",
    ]},
    {"id": "mapa", "frases": [
        "Hagamos el mapa completo.",
        "En Chiapas, en el Soconusco: los cafetales de robusta, junto a la frontera con Guatemala.",
        "En Veracruz, en Santa Rita: la planta nueva, la que convirtió a México en el mayor productor de café de Nestlé.",
        "En el Estado de México, en Toluca: la planta de soluble que Nestlé llamó la más grande del mundo.",
        "Y en Honduras: el país del comunicado falso. Un acuerdo que nunca existió.",
        "De esas fábricas, el frasco sale a las tiendas de todo el país. Y Toluca también exporta: a Estados Unidos, Centroamérica, el Caribe, Medio Oriente y Japón.",
    ]},
    {"id": "cierre", "frases": [
        "Así que la próxima vez que abras un frasco, piensa en todo lo que pasó para llegar ahí.",
        "Una cereza roja cortada en Chiapas. Un grano verde en un costal. Un tambor de tostado. Columnas de agua caliente. Una torre donde cada gota se vuelve polvo. [short pause] Y un precio que este miércoles se vuelve a discutir.",
        "La respuesta de la trivia: [short pause] la C. Vietnam produce cerca del cuarenta por ciento de todo el robusta del mundo. Brasil gana en café en general, pero en robusta manda Vietnam.",
        "Y el contador de la esquina: mientras veías este video, en el mundo se tomaron más de tres millones de tazas de Nescafé.",
        "Si quieres que entremos a la fábrica de otra marca, dime cuál en los comentarios. Y suscríbete a Mil por Minuto: aquí desarmamos lo que compras todos los días.",
    ]},
]
