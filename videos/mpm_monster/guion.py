# -*- coding: utf-8 -*-
"""GUION — Mil por Minuto, 3.er video: cómo se fabrica MONSTER ENERGY + lo que hay dentro de la lata + el negocio (29-nov-2026).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md) + kit nucleo/mg_planta.py + escenas 3D de LATAS (nucleo/fabrica3d.py --producto lata).
Datos: investigacion.md (cada cifra con su fuente; lo «NC» no se dice como hecho). Gancho de CURIOSIDAD (fórmula vigente 29-nov):
«Monster no llena la mayoría de sus propias latas» (10-K 2025: «outsource the manufacturing… for the majority») — nunca «sin fábricas».
Contador: 958.96 M cajas de 192 oz en 2025 × 12 = latas EQUIVALENTES de 473 ml ≈ 365 por segundo (se dice «equivalentes»).
Voz: Brian C de ElevenLabs (cálido, sin prisa, de quien recorrió la planta), eleven_v4_turbo, sin [whispers]/[excited]/[shouts]. La voz no cita fuentes.
"""

TITULO = "Así se FABRICA Monster y lo que hay DENTRO de la lata"
ARCHIVO = "mpm_monster"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="Czw3Dn181ypdrCOnPfif", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"),
           referencia=r"C:\FabricaAnimaciones\videos\_muestras_voz_fallout\04_brian.mp3")
FONETICA = {}
# Umbrales por frase (29-nov): transcripción completa y correcta; CER por cifras («666», «33.8») y nombres (Sacks, Athy); cola alta
# porque la voz habla hasta el final del archivo (comprobado por energía de los últimos 2 s).
CER_MAX_POR_FRASE = {"origen_3": .03, "proceso_2_3": .03, "dentro_6": .06, "mitos_1": .11, "mapa_2": .03, "mapa_3": .06}
TAIL_MAX_POR_FRASE = {"origen_3": .7, "proceso_9": 1.25, "trivia_1": 1.15, "proceso_2_3": 1.0, "dentro_6": 1.0, "mitos_1": 1.3, "mapa_2": .5}

SECUENCIA = dict(
    fuente="yt",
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
    estilo="Modern documentary underscore about factories and big business, edgy energy-drink attitude: pulsing dark synth bass, "
           "tight mechanical percussion like can lines clanking, confident and curious, instrumental only, no vocals, unobtrusive under narration.",
    escenas={
        "intro": ("punchy and curious, a fizzy hit then building momentum", 4),
        "origen": ("warm sunny California juice-stand nostalgia turning into a gritty start-up hustle", 3),
        "suscripcion": ("light and friendly, the pulse keeps going", 3),
        "proceso": ("precise mechanical rhythm, metal presses stamping, fascinating", 4),
        "trivia": ("playful quiz pulse, light ticking", 3),
        "proceso_2": ("high-speed canning line energy, steady and driving", 4),
        "dentro": ("curious laboratory mood, clean and precise", 3),
        "corazon": ("serious and calm, restrained tension, respectful", 2),
        "negocio": ("ambitious and rising, corporate growth, bigger drums", 4),
        "mitos": ("investigative and playful, slightly mischievous", 3),
        "mapa": ("expansive, travelling, wide", 3),
        "cierre": ("resolved and warm, gentle outro", 2),
    },
    tramos=[(["intro"], "Begin with a punchy hit. Keep a steady pulse to the end."),
            (["origen", "suscripcion"], "Warm and nostalgic, then hustling, then friendly. End on a held tone."),
            (["proceso"], "Mechanical and precise from the start. Keep the pulse; end flowing."),
            (["trivia", "proceso_2"], "Playful quiz first, then high-speed canning energy."),
            (["dentro"], "Clean laboratory curiosity, precise and light. End on a soft held tone."),
            (["corazon"], "Calm and serious, restrained, respectful. End softly."),
            (["negocio"], "Ambitious and rising throughout; end on a strong held chord."),
            (["mitos", "mapa"], "Playful investigation, then wide and travelling."),
            (["cierre"], "Resolved and warm, ending softly in the last seconds.")],
)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[curious] Una lata negra. Tres garras verdes. Y ese sonido cuando la abres.",
        "En 2025, esta marca vendió el equivalente a más de once mil quinientos millones de latas grandes. [short pause] Unas trescientas sesenta y cinco por segundo.",
        "Y aquí viene lo raro: Monster no llena la mayoría de sus propias latas.",
        "Lo que sí hace, y no suelta, es el sabor. El resto lo hacen otros. Muchos de ellos, en fábricas de Coca-Cola.",
        "Para que llegue a tu mano hay un rollo de aluminio de varias toneladas, una prensa que convierte un disco plano en una lata en un abrir y cerrar de ojos, un carrusel que llena miles por minuto, y un polvo blanco que se fabrica en plantas químicas.",
        "Y hay un ingrediente del que hablan los cardiólogos. [short pause] Ya llegaremos a eso, con datos.",
        "[thoughtful] Así que hoy abrimos la lata. ¿Cómo se fabrica realmente un Monster? ¿Y qué hay dentro?",
        "Mira la esquina de tu pantalla: ese contador va sumando las latas que vende Monster en el mundo desde que empezó este video. Al final te digo cuántas juntó.",
    ]},
    {"id": "origen", "frases": [
        "Esta historia no empieza con una bebida energética. Empieza con jugo.",
        "En 1935, en el sur de California, Hubert Hansen y sus tres hijos vendían jugos frescos de fruta y verdura.",
        "Con los años la familia pasó a los refrescos naturales y a los jugos de manzana. Pero el negocio se tropezó: en 1988, la empresa de los Hansen quebró.",
        "Y en 1992 entran los dos personajes de esta historia: uno se llama Rodney Sacks y el otro, su socio de toda la vida, se llama Hilton Schlosberg.",
        "Compraron el negocio de refrescos y jugos de Hansen's por unos catorce millones de dólares.",
        "Durante diez años vendieron jugos y refrescos naturales. [short pause] Bien, pero sin nada especial.",
        "Hasta 2002. Ese año lanzaron Monster Energy, una bebida nueva en una lata negra y grande, con una M que parecía arañada.",
        "Ese logo lo hizo un estudio de diseño de California, McLean Design. La idea era una M que se viera como las garras de un monstruo rasgando la lata.",
        "En 2003, la empresa vendía unos cincuenta millones de dólares en bebidas. En 2011, mil setecientos millones.",
        "Tanto creció la lata negra que en 2012 la compañía dejó de llamarse Hansen Natural. Desde entonces se llama Monster Beverage.",
        "[amused] Y aquí viene el dato que hace llorar a cualquiera que no compró a tiempo.",
        "Mil dólares en acciones de esta empresa en 1994 valían unos dos millones de dólares treinta años después. Fue una de las acciones con mejor rendimiento de todo el mercado de Estados Unidos.",
    ]},
    {"id": "suscripcion", "frases": [
        "[short pause] Antes de entrar a la fábrica: en Mil por Minuto desarmamos, pieza por pieza, cómo se fabrican las marcas que compras todos los días.",
        "Si te gusta saber qué hay detrás de las cosas, suscríbete. Es gratis, y la mayoría de quienes ven estos videos todavía no lo está.",
    ]},
    {"id": "proceso", "frases": [
        "Ahora sí. Y empezamos por lo primero que tocas: la lata.",
        "Estación uno: la bobina. La lata llega a la fábrica como un rollo de lámina de aluminio que puede pesar casi siete toneladas.",
        "Estación dos: la copa. Una prensa corta discos redondos de esa lámina y, en el mismo golpe, los dobla en forma de vasito chato.",
        "Salen cientos por minuto. Todavía no parece una lata. Parece una taza pequeña de metal.",
        "Estación tres: el estirado. Y esta es la parte que casi nadie se imagina.",
        "Un punzón empuja la copa a través de varios anillos, cada uno un poco más estrecho que el anterior.",
        "La pared se adelgaza, el metal no tiene a dónde ir, y la lata se estira hacia arriba. [short pause] Sin soldadura. Sin costura. De una sola pieza.",
        "En el mismo golpe se forma el domo del fondo, esa curva hacia adentro que aguanta la presión del gas.",
        "Una sola de estas máquinas hace entre trescientas veinte y cuatrocientas latas por minuto. Y una planta tiene varias, una al lado de la otra.",
        "Estación cuatro: la pintura. Se recorta el borde, la lata se lava en varias etapas, y una impresora le pone los colores, varios a la vez, en un instante.",
        "Por dentro también se pinta: lleva un barniz para que la bebida nunca toque el metal. Luego, todo se hornea.",
        "Estación cinco: el cuello. La boca de la lata se va cerrando poco a poco hasta quedar más angosta que el cuerpo, y se le forma una pestaña en el borde.",
        "Esa pestaña es importante. Va a ser la que abrace la tapa. Y antes de salir, cada lata se prueba, una por una, para ver que no tenga fugas.",
        "Hoy una lata pesa unos trece gramos. En 1970 pesaba un sesenta por ciento más. Y una sola empresa, Ball, hace unos cien millones de latas al día.",
    ]},
    {"id": "trivia", "frases": [
        "Vamos con una pregunta, y la respuesta te la doy al final.",
        "¿Qué tiene más cafeína? ¿A, una lata grande de Monster? ¿B, un café de filtro grande de cafetería? ¿O C, tienen lo mismo? [short pause] Déjalo en los comentarios.",
    ]},
    {"id": "proceso_2", "frases": [
        "Ya tenemos la lata. Ahora, lo que va adentro.",
        "Estación seis: el sabor. Y aquí está el corazón del negocio.",
        "Monster tiene su propia empresa de sabores. Los sabores principales se hacen en California y en Irlanda.",
        "Y la planta de Irlanda tiene su historia: está en Athy, y antes era una planta de Coca-Cola. Coca-Cola la cerró en 2018, y Monster se mudó ahí al año siguiente.",
        "Desde ahí sale el sabor para Europa, Medio Oriente y África. [short pause] Es lo único que Monster no le confía a nadie.",
        "Estación siete: la mezcla. En la planta envasadora, el concentrado se mezcla con agua tratada, azúcar y los demás ingredientes, en una proporción exacta.",
        "Estación ocho: el gas. La bebida se carbonata, y por eso cuando abres la lata suena.",
        "Estación nueve: el llenado. Y esta es la máquina más impresionante de toda la planta.",
        "Las latas vacías entran boca arriba a un carrusel que gira sin parar. Cada lata queda pegada a su propia válvula, y la válvula la llena mientras la rueda da la vuelta.",
        "Las llenadoras más rápidas de latas llegan a más de dos mil doscientas latas por minuto. [short pause] Más de treinta y seis por segundo, en una sola máquina.",
        "Estación diez: el engargolado. Apenas sale del carrusel, le cae la tapa encima, y unos rodillos enrollan la pestaña de la lata con el borde de la tapa.",
        "Se llama doble engargolado. No lleva pegamento ni soldadura: el metal queda doblado sobre sí mismo, y cierra tan bien que aguanta el gas por meses.",
        "Estación once: el código y la salida. Un láser le marca el lote y la fecha, las latas se agrupan en paquetes, los paquetes en tarimas, y las tarimas suben a los camiones.",
        "¿Y quién hace todo eso? En la mayoría de los casos, no es Monster. Son embotelladores de la red de Coca-Cola y empresas que envasan para otras marcas.",
        "Monster tiene pocas plantas propias. La más famosa es una que antes fue de su peor rival. Pero esa historia te la cuento en un momento.",
    ]},
    {"id": "dentro", "frases": [
        "Ahora sí: ¿qué hay dentro de la lata?",
        "La lata clásica de Estados Unidos, de cuatrocientos setenta y tres mililitros, trae ciento sesenta miligramos de cafeína y cincuenta y cuatro gramos de azúcar.",
        "Y no, esa cafeína no viene de granos de café molidos en la fábrica. La cafeína que se le agrega a las bebidas suele ser un polvo blanco hecho en plantas químicas. Algunas de las más grandes del mundo están en China.",
        "Luego viene lo que la marca llama su mezcla energética: taurina, ginseng, L-carnitina, guaraná, inositol y vitaminas del grupo B.",
        "La taurina es la que tiene peor fama. [short pause] Y la que tiene más mentiras alrededor. A esa volvemos en los mitos.",
        "En México hay una regla para todo esto. Una norma de 2012 dice que estas bebidas no pueden pasar de treinta y tres miligramos de cafeína por cada cien mililitros.",
        "Y aquí está lo curioso: la fórmula de Estados Unidos trae treinta y tres punto ocho. [short pause] Se pasaría del tope mexicano por un pelito.",
        "La misma norma obliga a poner cuántas latas al día como máximo, y una advertencia: no se recomienda para niños menores de doce años, embarazadas, ni mezclada con alcohol.",
        "Y desde 2020, el etiquetado mexicano le suma otra leyenda: contiene cafeína, evitar en niños.",
    ]},
    {"id": "corazon", "frases": [
        "[serious] Ahora, el tema que prometí: el corazón.",
        "En 2019, un estudio puso a jóvenes sanos a tomar casi un litro de bebida energética en una hora. Su presión subió, y el ritmo del corazón cambió un poco en el electrocardiograma.",
        "Otro estudio comparó la bebida contra la misma cantidad de cafeína sola. Con la bebida, el efecto fue mayor. [short pause] O sea, tal vez no es solo la cafeína. Pero todavía nadie ha probado cuál ingrediente es el culpable.",
        "En 2024, la Clínica Mayo revisó a ciento cuarenta y cuatro personas que sobrevivieron a un paro cardiaco. Siete habían tomado bebidas energéticas poco antes.",
        "Eso no prueba que la bebida lo causara. Pero sí muestra quién corre más riesgo: alrededor de una de cada doscientas personas tiene un problema del corazón de nacimiento, y la mayoría no lo sabe.",
        "[sighs] El caso más conocido fue el de Anais Fournier, una joven de catorce años en Maryland. Murió en 2011, después de tomar dos latas grandes en un día. Su familia demandó a Monster, y la empresa negó que la bebida fuera la causa.",
        "Desde entonces, el tema llegó al Senado de Estados Unidos. Y en México, en septiembre de 2025, los diputados aprobaron por unanimidad prohibir la venta de estas bebidas a menores de dieciocho años.",
        "El dato, sin exagerar: en dosis altas sube la presión y altera el ritmo del corazón. El riesgo real está en quien tiene un problema cardiaco oculto, y en mezclarla con alcohol. [short pause] Una lata no mata a cualquiera. Pero tampoco es agua.",
    ]},
    {"id": "negocio", "frases": [
        "Ahora, el negocio. Porque fabricar una lata es una cosa. Ponerla en cada refrigerador del planeta es otra.",
        "En 2014, Coca-Cola y Monster anunciaron un trato que cambió las dos empresas. Se cerró en 2015.",
        "Coca-Cola pagó unos dos mil ciento cincuenta millones de dólares por casi el diecisiete por ciento de Monster. Y luego intercambiaron marcas.",
        "Coca-Cola le dio a Monster sus propias bebidas energéticas, como NOS y Burn. [short pause] Y Monster le dio a Coca-Cola todo lo que no era energético.",
        "Incluida la marca con la que empezó todo: Hansen's. [amused] Los jugos de la familia Hansen hoy son de Coca-Cola.",
        "Hoy Coca-Cola es dueña de alrededor del veintiuno por ciento de Monster. Más o menos una de cada cinco acciones.",
        "Y lo más valioso del trato no fue el dinero. Fue la red: los camiones, las bodegas y los refrigeradores de los embotelladores de Coca-Cola en todo el mundo.",
        "En México, desde 2016, a Monster la reparten Arca Continental y Coca-Cola FEMSA. Por eso la ves junto a los refrescos, en la misma tienda y en el mismo refrigerador.",
        "En 2025, Monster vendió ocho mil doscientos noventa y cuatro millones de dólares, y ganó mil novecientos millones. Hoy la empresa vale cerca de ochenta y siete mil millones de dólares.",
        "Por cada lata grande que se vende, a Monster le llegan unos setenta centavos de dólar. Y lo que más le duele no es el azúcar ni la cafeína: es el precio del aluminio.",
        "El otro gran gasto es el ruido. Monster tiene compromisos por unos quinientos setenta millones de dólares en patrocinios y marketing: la UFC, MotoGP, el motocross, los deportes extremos.",
        "Y los videojuegos: en solo tres meses de 2025, salieron seiscientos cincuenta millones de latas con la marca de Call of Duty.",
        "Y ahora sí, la historia que te debía. Hace unos años, una marca llamada Bang le estaba quitando clientes a Monster con una supuesta creatina en la lata.",
        "Monster la demandó por publicidad engañosa. En 2022, un jurado ordenó a Bang pagarle unos doscientos noventa y tres millones de dólares.",
        "Bang quebró. [short pause] Y en 2023, Monster compró lo que quedaba de ella por trescientos sesenta y dos millones. Incluida su planta de Phoenix.",
        "Así que una de las pocas fábricas propias de Monster es la fábrica de su rival.",
    ]},
    {"id": "mitos", "frases": [
        "Con una marca así, también llegaron los mitos. Vamos a separarlos con datos.",
        "Primero: ¿el logo dice seis, seis, seis en hebreo? [short pause] No. El rumor dice que cada garra es una letra hebrea que vale seis. Pero tres letras juntas no forman ese número en hebreo.",
        "El rumor se hizo viral en 2014 por un video en internet. El logo, en realidad, es una M de garras.",
        "Segundo: ¿la taurina sale de toros? [short pause] Tampoco. La taurina de las bebidas se fabrica en laboratorio. Se llama así porque, en 1827, se descubrió en la bilis de un buey. Toro, en latín, es taurus.",
        "Tercero: ¿Monster le gana a todos con la palabra Monster? [short pause] Casi. En 2009 le exigió a una cervecería pequeña de Vermont cambiar el nombre de su cerveza: Vermonster.",
        "La gente se puso del lado de la cervecería, hubo boicot en redes, y al final llegaron a un acuerdo: la cerveza siguió llamándose Vermonster.",
    ]},
    {"id": "mapa", "frases": [
        "Hagamos el mapa completo.",
        "En California, en Corona: las oficinas de Monster. Y en el mismo estado, su empresa de sabores.",
        "En Irlanda, en Athy: la antigua planta de Coca-Cola que hoy hace el sabor para Europa, Medio Oriente y África.",
        "En Arizona, en Phoenix: la planta que era de Bang.",
        "Y de ahí, el sabor viaja a las envasadoras de cada país. En México sale en los camiones de los embotelladores de Coca-Cola, rumbo al refrigerador de la tienda de la esquina.",
        "Una marca vendida en más de ciento treinta países, que guarda el sabor y deja que otros hagan casi todo lo demás.",
    ]},
    {"id": "cierre", "frases": [
        "Así que la próxima vez que abras una lata negra, piensa en todo lo que pasó para llegar ahí.",
        "Un rollo de aluminio. Un disco que se estiró hasta ser lata. Un sabor que salió de Irlanda o de California. Un carrusel que no se detiene. Y una tapa que se cerró sin una gota de soldadura.",
        "La respuesta de la trivia: [short pause] la B. Un café de filtro grande de cafetería trae alrededor de trescientos diez miligramos de cafeína. Casi el doble que la lata.",
        "Y el contador de la esquina: mientras veías este video, Monster vendió en el mundo más de trescientas mil latas.",
        "Si quieres que entremos a la fábrica de otra marca, dime cuál en los comentarios. Y suscríbete a Mil por Minuto: aquí desarmamos lo que compras todos los días.",
    ]},
]
