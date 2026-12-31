# -*- coding: utf-8 -*-
"""GUION de «Los 20 secretos de las ARMAS de los Zombies de CoD» (motor SECUENCIA YT, Expediente 141, 31-dic-2026).
Tema elegido por Claude con datos (§R45/§R79): canales/formula/cronicas_cod.md § 31-dic; fuentes: canales/formula/_expedientes/cod_4ene.md.
Comprobado además en el hilo el 31-dic con la wiki y las fotos del juego (pegatinas/_orig): «Остережение» y «解毒薬» (antídoto) leídos en imagen;
letra completa de la canción del Pack-a-Punch y disco 4 de Jeb (audio original en sfx/_orig). Cambios sobre el expediente: salen el letrero de la
Sliquifier (sin prueba) y las dos Mark III del tráiler; entran PM63 «Tokyo & Rose», Wave Gun y dispositivo Gersh; Five va en un solo puesto.
Voz: DAMIÁN de ElevenLabs, eleven_v4_turbo, PLANA. «Escucha» = la voz calla («post») y suena el audio ORIGINAL (p18, p02, p01).
La KT-4 (p04) va en serio: sin burla. La voz no cita fuentes (R22). Lo no confirmado se dice como teoría (p05, p10). Sin símbolos nazis.
GANCHO: lo que se tragó el Pack-a-Punch en ≤ 6 s → 3 imágenes → anuncio en UNA frase. META: 1 390 el 31-dic → dos mil.
"""

TITULO = "Los 20 secretos de las ARMAS de los Zombies de CoD"   # 50 caracteres
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 84
VOZ = dict(motor="elevenlabs", voice_id="BPwS5yO6aXvwg8auqNwS", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "sigh", "annoy", "frustr"),
           referencia=r"C:\FabricaAnimaciones\canales\voces_prueba\cod_mw4\s0_damian.mp3")
FONETICA = {}
# Nombres alemanes e ingleses con grafía española (heredado de los videos anteriores del canal)
FONETICA.update({"Kino der Toten": "Kíno der Tóten", "Der Riese": "Der Ríse", "Wunderwaffe": "Vúnderváfe", "Die Rise": "Dai Ráis",
                 "Die Glocke": "Di Glóke", "Tag der Toten": "Tag der Tóten", "Richtofen": "Ríjtofen"})
TAIL_MAX_POR_FRASE = {}
# cotejadas con voz/eval.json (31-dic): solo difieren en cómo escribe el revisor nombres propios, letras y números
CER_MAX_POR_FRASE = {"p19_2": 0.026, "p16_1": 0.018, "p16_4": 0.036, "p15_2": 0.026, "p12_4": 0.069, "p11_0": 0.069, "p11_1": 0.042, "p11_2": 0.078, "p11_3": 0.08, "p10_1": 0.115, "p10_3": 0.058, "p08_1": 0.071, "p08_4": 0.02, "p05_2": 0.04, "p04_2": 0.126, "p04_3": 0.056, "p02b_2": 0.087, "p01b_1": 0.026}

SECUENCIA = dict(
    fuente="yt", video_s=99999, clip_s=8.6, transicion="slideleft", fundido=0.35, ambiente=0.0, ambiente_por={}, recorte_por={},
    yt=dict(sufijo="Call of Duty Zombies", min_s=60, max_min=240, alto=1080, evitar_canales=[]),
)

SFX_ELEVEN = {}
TRANSICIONES = [("continua", 0.1)] * 70
LYRIA = None   # OST oficial de Zombies (audio/ost/), nunca Lyria

# Comentarios (≤ 10 días al 4-ene; ninguno usado ni autor citado; `yt repetidos` antes de la voz):
#   p18 @creeperanonimus3253 (aporte) · p16 @stneyder (corrección sin prueba: con cariño) · p12 @icebergmon1 · meta1 @k1omi_Akun, @danielibarra6718,
#   @miguelgiovannygonzalezcast3114 · p05 @jesusmontero3237 · p08 @JACKJP100 (reclamo; lo del mono, dicho como suyo)
ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[serious] El Pack-a-Punch, la máquina que mejora tus armas, se tragó a una mujer. Y tú ya la conociste.",
    ]},
    {"id": "intro_b", "frases": [
        "Y no es lo único que te escondían tus armas. La Thundergun lleva pintada una advertencia sacada de un cuento infantil. Una pistola de World at War te insulta con números. Y el nombre de la Baby Gun, leído como coordenadas, cae en el Himalaya.",
        "[deadpan] Expediente ciento cuarenta y uno: los veinte secretos de las armas de los Zombies. Y el veinte lo llevabas en las manos.",
    ]},
    {"id": "p20", "frases": [
        "Número veinte. La advertencia de la Thundergun.",
        "En los tubos del arma, medio borradas, hay letras rusas. La primera palabra se alcanza a leer: precaución. Y los que tradujeron la frase completa encontraron esto: precaución, lobo feroz.",
        "El de los tres cochinitos. El que soplaba, y soplaba, y la casa derribaba. Que es justo lo que hace la Thundergun: sopla.",
        "[deadpan] Los soviéticos inventaron el viento que mata. Y le pusieron un cuento para dormir.",
    ]},
    {"id": "p19", "frases": [
        "En el diecinueve, la pistola que te insulta.",
        "La Colt del principio es la primera arma que tienes, y la primera que sueltas. Pero en Der Riese, si la metes al Pack-a-Punch, sale disparando granadas. Y con otro nombre.",
        "Parece un número de serie. No lo es. Cambia los números por letras: el uno es una i, el tres es una e, y el cinco es una ese.",
        "Te queda una grosería en inglés, que aquí no voy a leer.",
        "[deadpan] Te pasaste diez rondas burlándote de esa pistola. Ella nada más te contestó.",
    ]},
    {"id": "p18", "post": 13.0, "frases": [
        "Número dieciocho. El mono que grita.",
        "El mono bomba toca los platillos, baila, y explota. Pero en Der Riese hay un horno encendido. Si se lo tiras ahí adentro, la musiquita no suena. Escucha.",
    ]},
    {"id": "p18b", "frases": [
        "Grita. Y cuando por fin revienta, una niña te regaña: ¿por qué eres tan cruel con el señor Mono? Él solo quería jugar.",
        "Creeper nos dejó la pista de este, con otro detalle: si lo tiras fuera del mapa, a veces se oye una risa. Es la misma de cuando se va la caja. [deadpan] Gracias, Creeper. Ya somos dos los que le debemos una disculpa al mono.",
    ]},
    {"id": "p17", "frases": [
        "En el diecisiete, lo que de verdad es la Wave Gun.",
        "El arma de Moon infla a los zombis hasta que revientan. ¿Por qué los infla, en vez de quemarlos? Porque no es un láser. En los archivos del juego, el arma tiene otro nombre: microondas.",
        "Y hay un detalle que lo confiesa. Justo cuando el zombi explota, suena un timbre. El mismo que te avisa que ya está tu comida.",
        "[deadpan] El arma del futuro, en la Luna, para salvar a la humanidad. Y es para recalentar.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. La frase que le borraron a la Jet Gun.",
        "Armarla en TranZit era un castigo: cuatro piezas, regadas entre la niebla. Y cuando por fin la tenías en la mesa, el juego festejaba contigo. El letrero empezaba con un: ¡oh, sí!",
        "Luego llegó un parche, y la fiesta desapareció. Hoy solo dice qué botón apretar.",
        "[deadpan] Y si la usas demasiado, se sobrecalienta, y se te deshace en las manos. Con razón le quitaron el entusiasmo.",
        "Stneyder insiste en que TranZit sí tiene otra ruta, bloqueada, y que se ve cuando quitas la niebla. [deadpan] Stneyder, si la encuentras, avísale al chofer. Lleva desde dos mil doce dando la misma vuelta.",
    ]},
    {"id": "p15", "frases": [
        "En el quince, la mordida del perro.",
        "El bastón del rayo de Origins, mejorado, se llama la mordida de Kimat. Y en casi todos lados vas a leer que Kimat es un dios.",
        "No. Sale de una leyenda de Filipinas, del pueblo tinguian. El dios del cielo se llama Kadaklan. Y Kimat es su perro.",
        "Cuando el dios se enoja, lo suelta, y Kimat baja a morder lo que encuentre, sea un árbol, una casa o un campo entero. Eso, para ellos, era un rayo.",
        "[deadpan] Así que el arma más elegante de Origins es, en realidad, un perro bravo amarrado a un palo.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. El hombre que siempre vuelve.",
        "La V-R11, la del mapa Call of the Dead, es un arma que no mata a nadie. Le disparas a un zombi, y lo conviertes en humano. Pero fíjate en quién aparece.",
        "Traje. Corbata. Lentes. Dispárale a otro zombi. El mismo hombre. Y a otro. Él, otra vez. Cures a quien cures, siempre regresa la misma persona.",
        "Y si lo curas mientras rompía una ventana, sigue rompiéndola. Ya curado.",
        "[deadpan] Va de traje, hace algo que no sirve para nada, y no sabe por qué. No es un experimento. Es un oficinista.",
    ]},
    {"id": "p13", "frases": [
        "En el trece, las escopetas de la cocinera.",
        "La HS-10 entra al Pack-a-Punch, y salen dos. Y el nombre también viene partido, porque una se llama Typhoid y la otra se llama Mary. Tifoidea, y María.",
        "Existió. Mary Mallon, cocinera en Nueva York, hace más de cien años. Nunca se sintió enferma. Y sin saberlo, fue contagiando de tifoidea a las familias para las que cocinaba.",
        "La encerraron en una isla. Salió, volvió a cocinar, y la encerraron otra vez. Hasta que murió.",
        "[deadpan] Repartía la muerte de casa en casa. Igualito que la escopeta. Pero con mejor sazón.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. La bomba que no era una bomba.",
        "El dispositivo Gersh, de Ascension, abre un agujero negro que se traga a todos. Pero las grabaciones del mapa cuentan otra cosa: lo inventaron para viajar. Era un teletransporte de bolsillo.",
        "Por eso, si saltas adentro, no te mueres. Apareces en otro lado. Y los monos espaciales, cuando lo ven, corren, y brincan solitos.",
        "¿Y Gersh, el inventor? Su propio compañero se lo activó encima, y lo dejó atrapado adentro. [deadpan] Los monos entendieron el aparato mejor que él.",
        "Iceberg encontró estos expedientes el día de Navidad, y sospecha que fue cosa del doctor Monty. [deadpan] Iceberg, el doctor Monty no hace regalos. Vende chicles.",
    ]},
    {"id": "p11", "frases": [
        "En el once, el rifle con nombre de hiena.",
        "El Scavenger, el francotirador de Call of the Dead, mejorado se llama Hyena Infra-dead. Y no es por el animal. Es por el hombre que lo construyó: el doctor Harvey Yena.",
        "Junta la inicial con el apellido: hache, Yena. En inglés, se lee hiena.",
        "Y Yena guardaba un secreto más grande que un rifle. Trabajaba para los alemanes del Grupo nueve treinta y cinco. Y al mismo tiempo, los espiaba para Estados Unidos.",
        "[deadpan] Un espía encubierto. Que le puso su nombre al arma.",
    ]},
    {"id": "meta1", "frases": [
        "Kiomi es el suscriptor mil trescientos ochenta y nueve, y siente que llegó muy tarde. Daniel fue el setecientos setenta y uno, y pide que no lo olvidemos. [deadpan] Daniel, tenemos tu nombre, tu número y tu confesión por escrito. Estás a salvo.",
        "Y Miguel se quejó de que no había aparecido. [deadpan] Miguel, esto es una aparición. No asustes a nadie.",
        "La meta: dos mil. Suscríbete, y deja tu número abajo.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. La firma en la Wunderwaffe.",
        "El arma de rayos de Der Riese se llama DG-2. La mejoras, y se vuelve la DG-3, jota, zeta. El tres se entiende: es la versión nueva. ¿Pero la jota y la zeta?",
        "No son alemán. Son las iniciales de Jimmy Zielinski, uno de los que trabajaron en los Zombies originales.",
        "Y la D y la G, quizá, vienen de Die Glocke: La Campana.",
        "[deadpan] El arma secreta más temida de la guerra. Con las iniciales puestas, como lonchera de primaria.",
    ]},
    {"id": "p09", "frases": [
        "En el nueve, la voz de la radio.",
        "La PM63, mejorada, también se parte en dos: Tokyo, y Rose. Tokyo Rose era como les decían los soldados a las locutoras de la propaganda japonesa. Les ponían música de su tierra, y entre canción y canción, les recordaban que iban a perder.",
        "Todos hablaban de ella como si fuera una sola mujer. Eran varias.",
        "Y hay otro detalle, grabado en la propia arma: la fecha en que la fabricaron. Mil novecientos setenta y dos. La campaña donde la usas pasa en los años sesenta.",
        "[deadpan] Teletransportes, elemento ciento quince, un grupo secreto. Y la prueba del viaje en el tiempo estaba en la etiqueta.",
    ]},
    {"id": "p08", "frases": [
        "Número ocho. La mejora que nunca te dieron.",
        "La Sliquifier, de Die Rise, dispara un líquido que hace resbalar a los zombis. Y no se puede meter al Pack-a-Punch.",
        "Pero en los archivos del juego hay una versión mejorada. Con nombre propio, escrito con números, y con un charco que dura el doble.",
        "¿Por qué la guardaron? No lo dijeron. Pero al principio, el disparo directo de la normal ya hacía daño infinito, en cualquier ronda. Un parche se lo quitó.",
        "[deadpan] Así, sin mejorar, ya era demasiado. Mejorada, los zombis habrían renunciado.",
        "Jack nos reclama que en el Call of Duty de dos mil diecisiete los secretos sí sirven de algo: dice que en The Darkest Shore se pueden mejorar los monos. [deadpan] Aquí no nos dejaron mejorar ni la Sliquifier. Y allá ya le dieron un ascenso al mono.",
    ]},
    {"id": "p07", "frases": [
        "En el siete, el arma que está viva.",
        "En el coliseo de Black Ops 4 puedes cargar un escorpión gigante, encadenado a un mango, que tira rayos por las pinzas. Se llama la muerte de Orión.",
        "Y el nombre es exacto. En la mitología griega, Orión era el gran cazador. Y lo mató un escorpión.",
        "Mejorada, se llama el beso de Serket. Serket es la diosa egipcia de los escorpiones.",
        "[deadpan] El mejor cazador del mundo antiguo, vencido por algo que tú sacas de una caja, por novecientos cincuenta puntos.",
    ]},
    {"id": "p06", "frases": [
        "Número seis. El cuarto de armas de Five.",
        "En los laboratorios del Pentágono hay una sala de pruebas. Ahí están la Ray Gun, la Winter's Howl, la Death Machine. Y acostada en un estante de metal, la Thundergun. Las ves. Te acercas. Y no puedes tomar ninguna.",
        "Pero la Thundergun no estaba de adorno. En los archivos del juego quedaron grabadas las frases que Kennedy, Nixon, McNamara y Castro iban a decir al recibirla.",
        "Iba a salir en ese mapa. La quitaron. Y dejaron el arma ahí, a la vista.",
        "[deadpan] El presidente de Estados Unidos, encerrado con el arma más temible de la Unión Soviética. Y con un letrero invisible, de: favor de no tocar.",
    ]},
    {"id": "p05", "frases": [
        "En el cinco, el nombre de la Baby Gun.",
        "El arma que encoge zombis en Shangri-La tiene un nombre que nadie se aprende: puros números, y tres letras en medio. Está grabado en el costado, con signos raros.",
        "Y hay quien cree que es una dirección. Cambia cada letra por su lugar en el abecedario: la jota es el diez, la ge es el siete, la be es el dos. Y el nombre se convierte en coordenadas.",
        "¿A dónde llevan? A las montañas del Himalaya. Y en la novela donde nació Shangri-La, el paraíso estaba escondido entre las montañas del Tíbet.",
        "Nadie lo ha confirmado. [deadpan] Pero si es casualidad, es la única arma del juego con código postal.",
        "Jesús extraña la época en que todos inventábamos teorías locas de los zombis. [deadpan] Jesús, esa época no se acabó. Nada más le pusimos número de expediente.",
    ]},
    {"id": "p04", "frases": [
        "[serious] Número cuatro. Lo que está escrito en la KT-4.",
        "En Zetsubou No Shima construyes un arma biológica, con veneno de araña y una planta. En la culata lleva una bolsa, con tres letras japonesas: antídoto.",
        "Y en el costado, otra frase. Habla de un centro de investigación de guerra bacteriológica. Y trae un número: siete, tres, uno.",
        "Ese número es real. La Unidad siete treinta y uno fue un grupo secreto del ejército japonés, que en la Segunda Guerra experimentó con personas vivas. Murieron miles.",
        "Cuando acabó la guerra, a varios de sus jefes no los juzgaron. Entregaron los resultados, a cambio.",
        "De todos los horrores de esa isla, el único que existió es el que está escrito en el arma.",
    ]},
    {"id": "p03", "frases": [
        "En el tres, la Ray Gun que nadie pidió.",
        "World at War era un juego serio, de la Segunda Guerra. Y a un artista de Treyarch, Maxwell Porter, se le ocurrió hacer una pistola de marcianos.",
        "Nadie se la encargó. La hacía a ratos, una hora al día, pensando en los juguetitos que venían en las cajas de cereal.",
        "Y terminó en el único rincón del juego donde nadie le iba a pedir que fuera realista: el modo de los zombis. Por eso, mejorada, se llama Porter's X2. Lleva su apellido.",
        "[deadpan] La próxima vez que tu jefe te vea perdiendo el tiempo, dile que estás haciendo la Ray Gun.",
    ]},
    {"id": "p02", "post": 16.0, "frases": [
        "Número dos. La canción completa del Pack-a-Punch.",
        "La tonada de la máquina la has oído mil veces, y dura unos segundos. Pero hay una versión larga, de más de dos minutos, que nunca pusieron en la máquina. Y empieza contando una historia. Escucha.",
    ]},
    {"id": "p02b", "frases": [
        "El viejo Jeb Brown, el herrero, vio morir a su madre. Luego bajaron unos ángeles, y le dijeron qué construir: el Pack-a-Punch.",
        "Durante años, la gente creyó que era nada más una canción.",
        "Pasaron diez años. Y en el último mapa de la historia original, Tag der Toten, de Black Ops 4, alguien contó el resto.",
    ]},
    {"id": "p01", "post": 16.0, "frases": [
        "[serious] Y el número uno. Lo que Jeb metió en la máquina.",
        "En Tag der Toten hay unos discos viejos. El que habla en ellos es Jeb.",
        "Cuenta que en mil ochocientos ochenta y cinco, un minero infectado atacó a su madre en la puerta de la casa. Jeb la enterró. Después construyó la máquina: metes algo, y sale más fuerte.",
        "Y una noche, borracho, y sin poder con la pena, fue al cementerio. Escucha.",
    ]},
    {"id": "p01b", "frases": [
        "La desenterró. La llevó a su taller, y la metió en el Pack-a-Punch, para ver si se la devolvía.",
        "De la máquina no salió nada. Pero cuando Jeb llegó a su casa, ahí estaba ella. Más joven. Flotando. Tocando el piano.",
        "Tú conoces esa casa. Es la mansión de Buried. Y conoces a esa mujer: es el fantasma que te persigue por los pasillos, y te roba los puntos.",
        "[serious] Le disparaste cientos de veces. Con armas que mejoraste en la misma máquina que la dejó así.",
    ]},
    {"id": "cierre", "post": 1.5, "frases": [
        "Esa mansión, por cierto, tiene puertas secretas que nunca viste abrirse. Están en este otro expediente, el de los lugares prohibidos. Y si te suscribes, deja tu número abajo: vamos por los dos mil.",
        "[short pause] Expediente cerrado. Retírate, soldado.",
    ]},
]
