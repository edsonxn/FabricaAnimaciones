# -*- coding: utf-8 -*-
"""GUION — Mil por Minuto, 6.º video: cómo se fabrica la PASTA COLGATE + las rayas + el cuadrito + el negocio (18-dic-2026).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md) + kit nucleo/mg_planta.py (plano + contador) + nucleo/mg_docu.py + 3D nucleo/pasta3d.py.
Datos: investigacion.md (cada cifra con su fuente; lo «NC» no se dice como hecho). Gancho de CURIOSIDAD (fórmula vigente 18-dic):
¿cómo le meten las rayas? (Colgate 2021: una sola cámara, «rebanadas de pizza», no se mezclan por lo espesas) + el cuadrito + el
llenado al revés. Variable que se prueba: categoría NO comestible (cuidado personal). SIN Atlas.
No hay metraje público de la línea de Colgate en México: la línea la cuentan el plano y el 3D (RECONSTRUCCIÓN); clips reales =
Morristown (TNECD), Colgate oficial, CNN (Aquafresh: rayas en tubos de prueba), máquinas de la industria (Norden, IWK, Kalix),
comerciales de archivo. Contador: 9 000 millones de tubos al año (Bloomberg 2022) = 285,4 por segundo.
Voz: Brian C de ElevenLabs (cálido, sin prisa, de quien recorrió la planta), eleven_v4_turbo, sin [whispers]/[excited]/[shouts].
La voz no cita fuentes. Comentarios: 0 nuevos en 21 días → sin agradecimientos ni críticas (§R18: nunca inventar).
"""

TITULO = "Así se FABRICA Colgate: 9,000 millones de tubos al año"
ARCHIVO = "mpm_colgate"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="Czw3Dn181ypdrCOnPfif", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"),
           referencia=r"C:\FabricaAnimaciones\videos\_muestras_voz_fallout\04_brian.mp3")
FONETICA = {}
CER_MAX_POR_FRASE = {"negocio_6": 0.03}   # Whisper escribe «&» por «and»
TAIL_MAX_POR_FRASE = {"origen_1": 1.5, "trivia_0": 1.3, "rayas_8": 1.4, "mitos_4": 1.1, "negocio_6": 0.85}   # terminan hablando hasta el final (speech_dur ≈ dur, sin murmullo)
GAP_MAX_POR_FRASE = {"origen_1": 1.0, "trivia_0": 1.1, "rayas_8": 0.9, "mitos_4": 1.1}   # [short pause] a propósito

SECUENCIA = dict(
    fuente="yt",
    recorte_por={},
    video_s=99999,
    clip_s=7.5,             # canal de fábricas: cortes algo más rápidos que los de juegos
    transicion="slideleft",
    fundido=0.30,
    ambiente=0.0,
    ambiente_por={},
    yt=dict(sufijo="", min_s=20, max_min=240, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(
    estilo="Modern documentary underscore about a huge toothpaste factory: clean bright synths, light marimba and soft plucks, "
           "gentle mechanical percussion like a filling line ticking, fresh and curious, instrumental only, no vocals, "
           "unobtrusive under narration.",
    escenas={
        "intro": ("fresh and curious, a clean sparkle then building momentum", 4),
        "origen": ("old New York workshop nostalgia, warm and humble, growing", 3),
        "suscripcion": ("light and friendly, the pulse keeps going", 3),
        "proceso": ("precise mechanical rhythm, mixers and tanks, fascinating and clean", 4),
        "trivia": ("playful quiz pulse, light ticking", 3),
        "rayas": ("mysterious then satisfying, a reveal, smooth and clever", 3),
        "proceso_2": ("high-speed filling line, steady and elegant", 4),
        "escala": ("big and rising, huge numbers", 4),
        "negocio": ("ambitious and corporate, bigger drums", 4),
        "mexico": ("warm, proud, Mexican colour without cliché, travelling", 3),
        "mitos": ("investigative and playful, slightly mischievous", 3),
        "cierre": ("resolved and fresh, gentle outro", 2),
    },
    tramos=[(["intro"], "Begin with a clean fresh sparkle. Keep a steady pulse to the end."),
            (["origen", "suscripcion"], "Warm and nostalgic, then growing, then friendly. End on a held tone."),
            (["proceso"], "Mechanical and precise from the start. Keep the pulse; end flowing."),
            (["trivia", "rayas"], "Playful quiz first, then a mysterious build to a satisfying reveal."),
            (["proceso_2"], "High-speed elegant line; steady to the end."),
            (["escala", "negocio"], "Big numbers rising, then ambitious; end on a strong held chord."),
            (["mexico"], "Warm and proud, travelling. End softly."),
            (["mitos"], "Playful investigation throughout."),
            (["cierre"], "Resolved, warm and fresh, ending softly in the last seconds.")],
)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[curious] Aprietas el tubo, y sale una tira perfecta: blanca, con rayas de color, todas derechitas.",
        "Y alguna vez te preguntaste cómo le meten las rayas.",
        "Lo lógico sería pensar que el tubo tiene compartimentos. Uno para cada color. [short pause] Pues no. Si lo cortas a lo largo, adentro hay un solo hueco.",
        "Ese es apenas el primer truco. El tubo también se llena al revés, por la parte de abajo. Y el cuadrito de color que tiene en la punta no significa lo que te contaron.",
        "Y todo esto pasa a una escala absurda: esta marca fabrica unos nueve mil millones de tubos al año.",
        "Hoy entramos a ver cómo se hace la pasta Colgate. Y el negocio que hay detrás de algo que usas dos veces al día.",
        "[amused] Y mira la esquina: ese contador son los tubos que esta empresa ha fabricado desde que empezó este video.",
    ]},
    {"id": "origen", "frases": [
        "Todo empieza en Nueva York, en 1806.",
        "Un joven, William Colgate, abre un negocio en una calle del sur de Manhattan. [short pause] No vende pasta de dientes. Vende jabón y velas. Años después, también almidón.",
        "Durante más de sesenta años, Colgate fue una empresa de jabón.",
        "La primera pasta llega hasta 1873. Y no venía en tubo: venía en un frasco, de esos que se quedaban abiertos en el baño.",
        "En 1896 llega la idea que lo cambió todo: la pasta en tubo plegable. Colgate no inventó el tubo; un dentista de Connecticut ya lo usaba unos años antes. Pero Colgate fue quien lo llevó a todas las casas.",
        "Y aquellos primeros tubos eran de metal. De estaño, y luego de plomo.",
        "En 1928 se une con otra jabonera famosa, la del jabón Palmolive. De ahí sale el nombre que hoy ves en la caja: Colgate-Palmolive.",
        "Y dos años después empieza a cotizar en la bolsa de Nueva York. Hoy es una de las empresas más antiguas de esa bolsa.",
    ]},
    {"id": "suscripcion", "frases": [
        "Antes de entrar a la planta: casi nadie de los que ven Mil por Minuto está suscrito. Si te gusta saber cómo se hace lo que compras, suscríbete. Es gratis, y nos ayuda a abrir la siguiente fábrica.",
        "[amused] Ahora sí. Cofia, bata y zapatos de seguridad. Vamos a la línea.",
    ]},
    {"id": "proceso", "frases": [
        "Estación uno: los ingredientes.",
        "Llegan como polvos y como líquidos, en tolvas de acero que se mueven por toda la planta.",
        "Y aquí viene la primera sorpresa. Si lees la etiqueta de una Colgate Triple Acción, el ingrediente número uno no es el flúor. [short pause] Es agua.",
        "El número dos es carbonato de calcio. Básicamente, piedra caliza molida muy fina. Es lo que pule el diente sin rayar el esmalte.",
        "Estación dos: el pesado. Cada ingrediente se pesa antes de entrar al tanque, porque una receta así no se hace al tanteo.",
        "Estación tres: la base líquida. Primero va el agua, junto con sorbitol o glicerina.",
        "Esos dos están ahí para algo muy simple: que la pasta no se seque ni se ponga dura dentro del tubo.",
        "Estación cuatro: el espesante. Es una goma, de celulosa o xantana, y es la que hace que la pasta salga del tubo en una tira y se quede quieta sobre el cepillo.",
        "Pero tiene mala fama en la planta: si entra de golpe, se hace grumos que ninguna paleta deshace. Por eso se mezcla primero aparte.",
        "Estación cinco: los activos. Aquí entra el flúor, que es el que de verdad cuida el diente, y la sacarina, que la endulza sin azúcar.",
        "Estación seis: el abrasivo, el polvo que pule. Entra después, poco a poco, porque cuesta mojarlo y tiende a hacer bolas.",
        "Estación siete: la mezcla. [short pause] Y aquí hay un detalle que casi nadie conoce: se mezcla al vacío.",
        "Todos los polvos traen aire. Si lo dejas adentro, la pasta se llena de burbujas. Así que se le saca el aire al tanque, y las burbujas suben y desaparecen.",
        "Al final, con la paleta girando despacio, entran el sabor a menta y el detergente. [short pause] Sí, detergente. Es el que hace la espuma. Va al último y despacio, para que no se haga una montaña de espuma dentro del tanque.",
    ]},
    {"id": "trivia", "frases": [
        "Pregunta rápida, y la respuesta va al final. [short pause] ¿Cuántos tubos de pasta de dientes se venden en el mundo cada año? ¿A, dos mil millones? ¿B, veinte mil millones? ¿O C, doscientos mil millones?",
        "Déjala en los comentarios antes de que te la diga.",
    ]},
    {"id": "rayas", "frases": [
        "Ahora sí: las rayas.",
        "Cada color se prepara en su propio tanque, con su propio colorante. Y se mantienen separados hasta el último momento.",
        "El primer truco para rayar la pasta lo patentó un inventor estadounidense en 1955. Era un tubito escondido dentro de la boquilla.",
        "Primero se cargaba el color junto a la boca del tubo, y luego la pasta blanca. Al apretar, la blanca pasaba por el tubito y empujaba la de color por unos canales, y la pintaba por fuera justo al salir.",
        "La propia Colgate patentó su versión en 1990: un cono dentro de la boquilla, con ranuras para dos colores.",
        "Pero hoy, según la empresa, ya no usa nada de eso. [short pause] Ni tubitos, ni compartimentos, ni trucos en la tapa.",
        "Lo que hace es más simple y más elegante: llena el tubo con los colores a la vez, acomodados como rebanadas de pizza vistas desde arriba.",
        "¿Y por qué no se revuelven? Porque la pasta es tan espesa que no fluye como un líquido: avanza en bloque. Lo que está pegado a la pared sale pegado a la pared.",
        "Por eso, cuando aprietas, las rayas salen por fuera, en su lugar. Parece que se van a mezclar. [short pause] Pero no.",
        "En una planta de otra marca de pasta con rayas, en Inglaterra, llenan tubos transparentes de prueba solo para revisar que los colores queden acomodados a lo largo.",
        "[amused] Y si aprietas el tubo hasta el último gramo, al final sí sale todo revuelto, medio gris. Ya lo habías visto. Ahora sabes por qué.",
    ]},
    {"id": "proceso_2", "frases": [
        "Volvamos a la línea. Estación ocho: el tubo.",
        "El tubo clásico se hace de una lámina con capas de plástico y una capa delgadísima de aluminio. Se imprime, se enrolla en un cilindro y se suelda la orilla.",
        "Y ese tubo llega a la llenadora ya con la tapa puesta. [short pause] Con el fondo abierto.",
        "Estación nueve: el cuadrito.",
        "Cada tubo gira en su lugar hasta que un sensor de luz encuentra ese cuadrito de color impreso en la orilla. Así la máquina sabe exactamente dónde cortar y sellar, y que el sello quede derecho con el dibujo.",
        "Si el sensor no lo encuentra, el tubo se va para afuera.",
        "Estación diez: el llenado. Los tubos van de cabeza, con la tapa hacia abajo, y una boquilla los llena desde arriba, por el extremo abierto.",
        "Por eso te dije que se llenan al revés: la parte plana que aprietas al final del tubo es lo último que se hace en la fábrica.",
        "Estación once: el sellado. Aire caliente derrite la orilla, unas mordazas la aplastan, y en ese mismo sello queda grabado el código del lote.",
        "Estación doce: la caja. Cada tubo entra a su caja de cartón, las cajas a otras cajas, y un robot las acomoda en tarimas.",
        "Una de las plantas de la marca está en Morristown, Tennessee. Su gobierno dice que ahí se hacen miles de libras de pasta por hora, suficiente para surtir a toda Norteamérica.",
    ]},
    {"id": "escala", "frases": [
        "Ahora, la escala.",
        "Nueve mil millones de tubos al año, solo de esta marca. [short pause] Son unos diecisiete mil tubos por minuto.",
        "[amused] Con ese ritmo, este canal tendría que cambiarse el nombre a Diecisiete Mil por Minuto.",
        "Y de todo el dinero que se gasta en pasta de dientes en el planeta, alrededor de cuarenta y uno de cada cien dólares terminan en esta empresa.",
        "En 2018, una consultora que mide lo que hay en las alacenas de todo el mundo la puso como la segunda marca más elegida del planeta. Solo detrás de Coca-Cola.",
        "Y con un dato que ninguna otra tenía: estaba en seis de cada diez hogares del mundo.",
        "Desde entonces bajó un lugar: en el ranking de 2025, un detergente la pasó. [short pause] Pero sigue en el podio.",
    ]},
    {"id": "negocio", "frases": [
        "Ahora, el dinero.",
        "En 2025, Colgate-Palmolive vendió veinte mil trescientos ochenta y dos millones de dólares.",
        "Casi la mitad de eso, cuarenta y cuatro de cada cien, sale de la boca: pasta, cepillos y enjuague.",
        "Y aquí va un dato que casi nadie sabe: la segunda parte más grande del negocio no es el jabón. [short pause] Es comida para perro y gato. La empresa es dueña de la marca Hill's, que vendió más de cuatro mil seiscientos millones de dólares.",
        "Lo más interesante es el margen. De cada cien dólares que vende, unos sesenta le quedan después de pagar lo que cuesta fabricar.",
        "Ojo: de ahí todavía tiene que pagar publicidad, sueldos e impuestos. Pero da una idea de cuánto vale una marca que todo el mundo reconoce.",
        "Su gran rival es Crest, de Procter and Gamble, que en todo el cuidado de la boca dice tener casi treinta de cada cien dólares del mundo.",
        "¿Y en Latinoamérica? Vendió casi cuatro mil ochocientos millones de dólares. Y el país que más empujó ese crecimiento fue México.",
    ]},
    {"id": "mexico", "frases": [
        "Porque en México, esta marca es casi de la familia.",
        "En 2026 cumplió cien años en el país.",
        "Y la propia empresa dice que su planta de Guanajuato es la más grande que tiene en el mundo.",
        "En San José Iturbide, Guanajuato, también tiene su centro de distribución más grande del planeta: cien mil metros cuadrados, por donde sale la mitad de todo lo que vende en México.",
        "De México incluso sale pasta para Estados Unidos.",
        "Y en muchas casas de México a la pasta ni siquiera se le dice pasta: se le dice la Colgate, aunque sea de otra marca.",
        "En 1988, uno de sus comerciales en México lo protagonizó nada menos que Hugo Sánchez.",
        "[serious] Y también ha tenido sus sustos. En agosto de 2025, la autoridad sanitaria de México pidió retirar una sola presentación, la Colgate Total Clean Mint, por quejas de irritación en encías y boca.",
        "La empresa defendió que su producto es seguro. En Uruguay, su gobierno atribuyó los casos a un saborizante nuevo. El resto de las pastas de la marca no entró en ese aviso.",
    ]},
    {"id": "mitos", "frases": [
        "Ahora, los mitos. Vamos a separarlos con datos.",
        "Primero, el famoso cuadrito. [short pause] En internet circula que el verde significa natural, el azul natural con medicina, el rojo natural con químicos y el negro puro químico.",
        "Falso. Es la marca para el sensor de la máquina, la que vimos en la línea. La propia empresa lo explica, y lo de los colores es un rumor viejo.",
        "Segundo: ¿las rayas van en compartimentos separados? [short pause] Hoy, no. Un solo hueco, y la física hace el resto.",
        "Tercero: ¿por qué el jugo de naranja sabe horrible después de lavarte los dientes? [short pause] Por el detergente de la espuma. Apaga por un rato lo dulce en tu lengua y deja pasar lo amargo. Esta sí es cierta, y la explica la misma marca.",
        "Cuarto: ¿ocho de cada diez dentistas recomiendan Colgate? [short pause] En Reino Unido, en 2007, le prohibieron ese anuncio: en la encuesta los dentistas podían elegir varias marcas, y otra salió casi igual de recomendada.",
        "Y el famoso cuatro de cada cinco dentistas ni siquiera es de pasta. Es de unos chicles sin azúcar.",
        "Quinto: en los años cincuenta, los anuncios presumían un escudo invisible llamado Gardol. [short pause] Sonaba a ciencia ficción. Era, otra vez, un tipo de detergente.",
        "Y sexto: en la Segunda Guerra Mundial, en Estados Unidos, para comprar pasta tenías que entregar el tubo viejo. El metal hacía falta para la guerra.",
    ]},
    {"id": "cierre", "frases": [
        "Así que la próxima vez que aprietes el tubo, piensa en todo lo que pasó para llegar ahí.",
        "Agua y piedra caliza molida. Un tanque al que le sacan el aire. Colores acomodados como rebanadas de pizza. Un tubo que se llena de cabeza. Y un cuadrito que solo existe para que una máquina sepa dónde cortar.",
        "La respuesta de la trivia: [short pause] la B. En el mundo se venden unos veinte mil millones de tubos al año. Y casi la mitad salen de esta sola marca.",
        "Y el contador de la esquina: mientras veías este video, esta empresa fabricó más de doscientos mil tubos.",
        "Si quieres que entremos a la fábrica de otra marca, dime cuál en los comentarios. Y suscríbete a Mil por Minuto: aquí desarmamos lo que compras todos los días.",
    ]},
]
