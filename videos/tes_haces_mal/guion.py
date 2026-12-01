# -*- coding: utf-8 -*-
"""GUION — «20 cosas que llevas AÑOS haciendo MAL en Skyrim» (Crónicas de Tamriel, 30-nov-2026, sale el mar 1-dic 12:10 CDMX).
Motor SECUENCIA YT (gameplay por beat; docs/estilo_secuencia_yt.md § REGLA DE ORO y § Tamriel). Datos de investigacion.md
(UESP + nombres de Fandom ES; la voz NO cita fuentes, R22). Tema elegido por el usuario entre 3 (R45:
canales/formula/cronicas_tamriel.md § Actualización 30-nov). Fuera por repetidos: barriles y cárcel (tes_cosas_nunca), entrenadores
(tes_exploits_rotos), ×15 de la daga (tes_armas_poderosas). Amuleto + bendición de Talos fuera (UESP y Fandom ES se contradicen).
Voz: SOLO EL PROFETA (cuenta 4), texto TAL CUAL sin FONETICA (docs/voz.md § DICCIONARIO, 12-nov). Turbo, sin [whispers]/[excited].
Comentarios (R18 + R46, ninguno usado antes; `fab.py yt repetidos tes_haces_mal`):
  críticas con contraburla: @juliachm5295 (cr1, «se completa al 99 %»), @estebanxmoreno4127 (cr2, «Pura IA»), @Petrusco2 (cr3, «tristísimo»);
  agradecimientos (≤ 10 días): @BaruchDeSpinoza-ik5td, @zack_6969, @dantemeira6720 (ag1), @JackMarston9, @a.warrior7l (ag2).
Campaña de suscripción antes del top 3 (13 de cada 100; 7 280 → 10 000). Radio Yermo en el cierre (R06). Autoburla en el n.º 1
(tes_builds_rotas recomendó la piedra del amante).
"""

TITULO = "20 cosas que llevas AÑOS haciendo MAL en Skyrim"
ARCHIVO = "tes_haces_mal"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {}   # ElevenLabs: texto tal cual (12-nov); solo se añade un nombre que se OIGA mal al revisar

CER_MAX_POR_FRASE = {"p20_3": .03, "cr1_1": .03, "p11_1": .04, "p2_5": .03, "p1_4": .08}   # 30-nov: cifras con dígitos, Lidia, «cerrería» (texto correcto)
TAIL_MAX_POR_FRASE = {"p20_3": .70, "p11_1": .62, "p2_5": .48, "p1_4": .75}   # 30-nov: terminan hablando hasta el final; transcripción completa

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={"scene-102": 0.8, "scene-124": 0.9},
    recorte_por={},
    yt=dict(sufijo="", min_s=40, max_min=240, alto=1080,
            evitar_canales=["Beyond The Guitar", "Charmed", "CxmeronHD", "D'Bears", "Down the Rabbit Hole", "Helgen Bear", "MKIceAndFire", "Mitten Squad", "No commentary - Havoc 40", "TP666", "Turretguy", "theWelshWizard", "Wyrmstooth", "Vress Games", "JORI Thoughts", "MagicHead0108", "Jake", "Side Quest Saloon", "Gaming Exploits", "Kelly Murphy", "Classic Gaming by HASHY", "TheNotoriousNomad", "insane0hflex", "Play Made Simple", "Björn Erlendur", "Magical Meadmaking Serie", "ElderFall101", "MrGamingMeme", "GoLuB", "The Tavern Vibe", "T.E.S.S. and S.Y.N.", "Haunet", "Rynotastic", "2ndL00ZER", "TheGamer", "mikefoolery", "RamenFerno", "BeliSaurus Gaming", "Capt. Panda", "F2 Walkthrough", "Samyoline", "Nichstaroni", "PrettyTigerlilly", "BLUxCHEESE", "TIMENG", "The Glitch Report", "Swezz Cheese", "Barrett Knives",
                            "Saika", "Max Modded", "Ero-sama", "OrcCorp", "DCARR GAMING",
                            "Spoiler Alert Theater", "PIXEL STORYZ", "Pixel Storyz", "Syzleaf", "RGR29", "Xander Rey Gaming",
                            "AtariGen 75", "NOB NO13", "Zephyr", "A Bard's Ballad", "Cameron Marks", "Gameplay Only", "Zboy896 Twitch Stream",
                            "Ambou", "StraightUpIrish", "Imperial Knowledge", "Unique Fantasy Battles", "FudgeMuppet", "Camelworks NEW", "Systill", "VGM Vega", "Anna Castiglioni", "Mike Is Modding", "ARCTIC", "Swtor Nerd Gaming", "Magicka Addict", "StillLearning1981", "Leminox", "Master Neloth", "Ritchromatic", "TheGrizzlyNinja", "Pysix", "ThePostalGamer", "Jim", "Gaming 2 Relax"]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Skyrim (Jeremy Soule; armar_musica_ost.py), sin pistas con canto

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] Llevas años durmiendo cada noche en Skyrim. Y casi nunca te ha servido de nada.",
        "Llevas años lanzando hechizos con las dos manos, bebiéndote tres pociones iguales, y dándole tus mejores flechas a Lydia.",
        "Hoy, las veinte cosas que llevas años haciendo mal en Skyrim. Sin mods y sin trucos: solo lo que el juego hace de verdad, y cómo hacerlo bien.",
        "[sarcastic] Y quédate hasta el número uno, porque es un error que te recomendé yo. En este mismo canal.",
    ]},
    {"id": "p20", "frases": [
        "Número veinte. Dejar al mercader sin una moneda.",
        "Le vendes todo el botín de la cripta a la misma tienda, hasta que el tendero se queda sin oro. Y ahí lo dejas, regalando el resto.",
        "Lo que casi nadie sabe: el oro de cada mercader vuelve solo. Cada cuarenta y ocho horas de juego, la caja se llena otra vez.",
        "Y con setenta de Elocuencia está la ventaja Inversor: le das quinientas monedas a un tendero, y desde ese día tiene quinientas más. Para siempre.",
        "Con cien, Maestro comerciante: mil monedas más en casi todas las tiendas.",
        "Cómo hacerlo bien: reparte la venta entre varias tiendas, y vuelve a los dos días.",
        "[deadpan] Belethor no está en quiebra. Solo está esperando a que vuelvas pasado mañana.",
    ]},
    {"id": "cr1", "frases": [
        "Y esto va para Julia, que escribió: «Skyrim se completa al noventa y nueve por ciento. Punto».",
        "[deadpan] Tiene razón. El uno por ciento que falta son las diecinueve cosas que vienen ahora.",
    ]},
    {"id": "p19", "frases": [
        "Número diecinueve. Huir de espaldas.",
        "Un oso te persigue. Y tú retrocedes sin dejar de mirarlo, para disparar, o para ver venir el golpe.",
        "Correr hacia atrás es casi la mitad de lento que correr hacia delante. Y hacia atrás no se puede esprintar.",
        "Con el arco tensado es peor: vas a paso de tortuga, a menos que tengas Montaraz, la ventaja de Arquería de nivel sesenta.",
        "Cómo hacerlo bien: date la vuelta, esprinta, y gírate a disparar cuando tengas distancia.",
        "[sarcastic] El oso no tiene ventajas. Pero corre de frente.",
    ]},
    {"id": "p18", "frases": [
        "Número dieciocho. Subir la dificultad para ganar más experiencia.",
        "La experiencia de combate no depende de la dificultad. Un golpe con tu espada da lo mismo en Novato que en Legendario: lo que marca el daño base del arma.",
        "Lo único que cambia es el daño. En Legendario, tus golpes hacen la cuarta parte, y los suyos, el triple.",
        "Y hay una trampa: Destrucción sube más lento por encima de Adepto.",
        "[deadpan] O sea, el mago que pone Legendario para subir más rápido, sube más lento. Y además se muere.",
        "Cómo hacerlo bien: elige la dificultad con la que te diviertas. La experiencia no te la va a regalar ninguna.",
    ]},
    {"id": "p17", "frases": [
        "Número diecisiete. Dejar las habilidades en cien.",
        "Cuando una habilidad llega a cien, el juego te deja hacerla legendaria. Y mucha gente no lo hace, por miedo a perderla.",
        "Al hacerla legendaria vuelve a quince. Pero te devuelve todos los puntos que gastaste en sus ventajas, y puedes volver a subirla.",
        "Sin eso, el nivel máximo es el ochenta y uno. Con eso, no hay techo: a nivel doscientos cincuenta y dos tienes puntos para todas las ventajas del juego.",
        "Cómo hacerlo bien: haz legendaria la que ya no usas, y pon esos puntos donde te falten.",
        "[sarcastic] Herrería a cien después de forjarte la armadura de dragón es el ejemplo perfecto. Ya no la necesitas. Recicla.",
    ]},
    {"id": "ag1", "frases": [
        "Antes de seguir, gracias a los que comentan. Esta semana llegaron muchos jugadores nuevos.",
        "Baruch de Spinoza es nuevo en el juego, y dice que no sabía ninguna. Zack acaba de llegar a Skyrim, y dice que estos videos le han ayudado muchísimo. Y Dante Meira va a ir con cuidado en su próxima partida.",
        "[deadpan] Baruch, con ese nombre, la filosofía ya la traes. Lo que te falta es dormir bien. Que es justo el siguiente.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. Dormir en cualquier saco.",
        "Cuando duermes, el juego te da una bonificación de experiencia a todas las habilidades durante ocho horas de juego. Pero depende de dónde duermas.",
        "En un saco de una cueva, o en una cama ajena: Descansado, un cinco por ciento.",
        "Si duermes en tu propia casa, o en una cama alquilada en la posada: Bien descansado, un diez por ciento.",
        "Y si estás casado y duermes en la casa donde está tu pareja: un quince por ciento.",
        "Y esperar sentado en una silla te cura igual, pero no te da nada.",
        "Cómo hacerlo bien: antes de una sesión de subir habilidades, una cama en la posada. Y si puedes, cásate.",
        "[sarcastic] El amor en Skyrim existe. Y se mide en experiencia.",
    ]},
    {"id": "p15", "frases": [
        "Número quince. Encantar con gemas grandes para subir Encantamiento.",
        "Cada vez que encantas algo, ganas la misma experiencia. Da igual el objeto, el encantamiento, o el tamaño del alma.",
        "Una daga de hierro con una gema insignificante sube lo mismo que una armadura daédrica con una gran gema de alma.",
        "Y encima, esa daga encantada se vende por más de lo que te costó.",
        "Cómo hacerlo bien: para subir, dagas de hierro y gemas pequeñas. Las grandes, para el equipo final, cuando la habilidad ya esté alta.",
        "[deadpan] Gastar una gran gema de alma para subir lo mismo que con una pequeña es como pagar la posada con un diamante.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. Soltar la flecha antes de tiempo.",
        "Disparas a medio tensar para ir más rápido. Y le quitas a la flecha hasta dos tercios del daño.",
        "Y apuntar a la cabeza no sirve de nada: en Skyrim no hay daño extra por tiro a la cabeza. Solo fallas más.",
        "La flecha, además, sube un poco a media distancia: hay que apuntar algo más abajo. Y muy lejos, cae.",
        "Cómo hacerlo bien: tensa hasta el final, apunta al pecho, y recoge las flechas del cadáver.",
        "[sarcastic] El tiro a la cabeza es para las películas. En Skyrim, el pecho paga lo mismo y es más grande.",
    ]},
    {"id": "cr2", "frases": [
        "Por cierto, Esteban Moreno escribió: «Pura IA en este video. Qué pena».",
        "[deadpan] Pena da soltar la flecha a medio tensar, Esteban. Aquí, por lo menos, se tensa hasta el final.",
    ]},
    {"id": "p13", "frases": [
        "Número trece. Gastar puntos en Experimentador.",
        "Para saber qué hace un ingrediente, te lo comes, y te muestra su primer efecto. Para ver los demás, mucha gente compra Experimentador, la ventaja de Alquimia.",
        "Pero entre ella y las ventajas que pide antes, se te van seis puntos. Y no cambia nada de tus pociones.",
        "Todos los efectos de un ingrediente existen aunque no los conozcas. Si mezclas dos que comparten uno, sale la poción, y lo descubres igual.",
        "Y el juego te marca en gris las combinaciones que ya probaste.",
        "Cómo hacerlo bien: mezcla de dos en dos, y guarda esos seis puntos para algo que sí mate.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. Beberte dos pociones iguales.",
        "Llega el jefe, y te bebes tres pociones de resistir fuego, para ir sobrado.",
        "Los efectos de las pociones no se suman entre sí. Solo cuenta la más fuerte. Las otras dos te las bebiste para nada.",
        "Lo que sí se suma es la poción con los encantamientos: un anillo de resistir fuego y una poción, sí van juntos.",
        "Y las pociones de reforzar Restauración mejoran tus hechizos de curación. No tus pociones de curación.",
        "Cómo hacerlo bien: una poción por efecto, y el resto de la ayuda, en el equipo.",
        "[deadpan] Tres pociones de fuego. Una funciona. Las otras dos son agua cara.",
    ]},
    {"id": "p11", "frases": [
        "Número once. Mejorar sin la ventaja del material.",
        "Subes Herrería a cien, vas a la piedra de afilar con tu espada, y no pasa de Perfecto. Y no entiendes por qué.",
        "Sin la ventaja de ese material, a cien te quedas en Perfecto. Con la ventaja, llegas a Legendario desde noventa y uno.",
        "Y si el arma ya está encantada, no puedes mejorarla sin Herrería arcana, la ventaja de nivel sesenta.",
        "Cómo hacerlo bien: mejora el material del que tengas la ventaja, mejora antes de encantar, y bébete una poción de reforzar herrería antes de tocar la piedra.",
        "[deadpan] Cien de Herrería, y la espada todavía te pide un papel. Como un trabajo que pide experiencia para el primer empleo.",
    ]},
    {"id": "ag2", "frases": [
        "Y gracias también a Jack Marston, que le tiene cariño a este juego desde dos mil once: fue el primero que jugó en su Xbox trescientos sesenta. Un regalo de cumpleaños.",
        "[deadpan] Jack, si juegas desde dos mil once, este video es para ti. Son quince años haciéndolo mal.",
        "Y gracias también al guerrero de los comentarios, A Warrior, que nos pidió que sigamos con nuestro trabajo. Aquí seguimos.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. Apilar resistencia a la magia sin control.",
        "Anillo, collar, escudo y poción, todo de resistir magia, hasta pasarte del cien.",
        "La resistencia a la magia tiene un tope: ochenta y cinco por ciento. Lo que pongas encima, se pierde.",
        "Pero hay un detalle: la resistencia al fuego se aplica después. Una bola de fuego de cien, con ochenta y cinco de magia, se queda en quince. Y con ochenta y cinco de fuego encima, en dos y cuarto.",
        "Eso es casi un noventa y ocho por ciento menos de daño.",
        "Cómo hacerlo bien: no pases de ochenta y cinco en ninguna, y reparte entre la mágica y la del elemento de tu enemigo.",
        "[sarcastic] El dragón de fuego escupe. Y tú, como si lloviera.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. Malgastar las gemas de alma.",
        "Llevas una gran gema vacía, le lanzas Trampa de alma a un conejo, y lo matas.",
        "El alma entra siempre en la gema vacía más pequeña donde quepa. Si solo llevas grandes, el alma del conejo se queda con una gran gema entera.",
        "Y vale lo mismo que una insignificante.",
        "La Estrella de Azura, igual: es una gran gema que se puede reutilizar, y se gasta igual con un alma pequeña.",
        "Cómo hacerlo bien: lleva gemas pequeñas vacías para los bichos pequeños, y guarda las grandes para los grandes.",
        "[deadpan] Un conejo en una gran gema. Como un señor solo en un autobús de cincuenta plazas.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. Lanzar con las dos manos.",
        "Pones la misma bola de fuego en las dos manos, y disparas a la vez. Para hacer más daño, o para subir más rápido.",
        "Sin la ventaja de lanzamiento doble de esa escuela, es lo mismo que lanzar dos veces.",
        "Con la ventaja, haces dos veces y pico el efecto, pero gastas casi el triple de magia. Un diez por ciento más de daño, por un cuarenta por ciento más de coste.",
        "Y la experiencia: un lanzamiento doble da lo mismo que uno con una sola mano.",
        "Lo único bueno es el aturdimiento de Impacto, la ventaja de Destrucción de nivel cuarenta.",
        "Cómo hacerlo bien: para subir, una mano y después la otra. El doble, solo cuando necesites tumbar a alguien.",
    ]},
    {"id": "cr3", "frases": [
        "Y Petrusco dice que el video es muy gracioso, pero que la voz de IA es tristísima.",
        "[sarcastic] Gracias por lo de gracioso. Tristísimo es gastar casi el triple de magia por un diez por ciento más de daño. Y encima, sin subir más rápido.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. Ir sobrecargado.",
        "Te pasaste del peso, no puedes viajar rápido, y caminas media hora hasta Carrera Blanca. A paso de procesión.",
        "Montado a caballo, puedes viajar rápido aunque vayas sobrecargado.",
        "Y beberte una poción de reforzar aguante para cargar más no sirve: la carga sale de tu aguante base. La que sí sirve es la Poción de fuerza.",
        "Y La piedra del corcel, al noroeste de Soledad: cien de carga más, y la armadura que llevas puesta no pesa nada.",
        "Cómo hacerlo bien: caballo, Poción de fuerza, o la piedra del corcel si vas con armadura pesada.",
        "[deadpan] Y no. Esas cuarenta espadas de hierro no te van a hacer rico.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. El ataque furtivo con un martillo.",
        "Te agachas detrás del bandido, con tu martillo de guerra a dos manos, esperando el golpe del siglo.",
        "Un arma a dos manos multiplica el ataque furtivo por dos. Siempre. No hay ninguna ventaja que lo suba. Es lo mismo que un puñetazo.",
        "Una espada de una mano hace el triple, y seis veces con Puñalada por la espalda. El arco, el doble, y el triple con Puntería mortífera.",
        "Y el veneno y el encantamiento no se multiplican: solo el daño del arma.",
        "Además, cualquier arma que no sea una daga hace ruido al atacar.",
        "Cómo hacerlo bien: para entrar sin que te vean, arma de una mano o arco. El martillo, para cuando ya te vieron.",
        "[sarcastic] Agacharse con un martillo de guerra no es sigilo. Es una amenaza con aviso.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. Leer los libros de habilidad en cuanto los encuentras.",
        "Cada libro de habilidad te sube un nivel en esa habilidad. Uno. Sin importar si la tienes a quince o a noventa.",
        "Pero subir de quince a dieciséis cuesta muy poco. De noventa a noventa y uno, unas treinta y tres veces más.",
        "Leído al principio, el libro te regala casi nada. Leído al final, te ahorra horas.",
        "Y no puedes guardarlo sin leer: al cogerlo del mundo, se lee solo. El truco es que lo recoja tu seguidor.",
        "Cómo hacerlo bien: pídele a tu seguidor que coja los libros, y léelos cuando la habilidad esté alta. Mejor aún, bien descansado.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. Ponerte una diadema.",
        "Te quitas el casco porque la diadema encantada se ve mejor. O mezclas una pieza ligera con tres pesadas.",
        "Bien pertrechado, en armadura pesada, y A medida, en ligera, te dan un veinticinco por ciento más de armadura. Pero solo con cabeza, pecho, manos y pies del mismo tipo.",
        "Y Conjunto, a nivel setenta, otro veinticinco por ciento si las cuatro piezas son del mismo material.",
        "Una diadema no es armadura. Sin casco, pierdes las dos.",
        "Cómo hacerlo bien: cuatro piezas del mismo tipo y del mismo material. Y el encantamiento de la diadema, ponlo en el casco.",
        "[deadpan] La diadema te queda preciosa. Al dragón también le va a gustar.",
    ]},
    {"id": "campana", "frases": [
        "Un momento. De cada cien personas que ven este canal, solo trece están suscritas.",
        "Somos casi siete mil trescientos, y vamos camino de diez mil. Si este video te salvó una partida, suscribirte es gratis. Y no se puede hacer mal.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. No usar el golpe con escudo.",
        "Solo bloqueas, o solo pegas. Y te comes el ataque poderoso del draugr una y otra vez.",
        "Con el bloqueo pulsado, si atacas, das un golpe con el escudo. Aturde, e interrumpe los ataques poderosos.",
        "Y en los dragones, los ataques poderosos son los gritos. Si está en el suelo y toma aire, el golpe con escudo le corta el grito.",
        "Funciona también con un arma a dos manos, sin escudo. Y con una antorcha en la mano, el golpe prende fuego.",
        "Cómo hacerlo bien: espera a que el enemigo cargue el golpe, y golpéale tú primero.",
        "[sarcastic] Cortarle el grito a un dragón con un escudo de madera. Eso es Skyrim.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. Darle tu mejor equipo al seguidor.",
        "Le das a Lydia doscientas flechas de ébano, tu espada mejorada a Legendario, y un anillo de reforzar a una mano. Y crees que lo usa.",
        "Todo seguidor lleva un arco de caza escondido, con flechas de hierro que no ves. Y si le das una sola flecha, la dispara para siempre. Es un fallo del juego que nunca se arregló sin parches de la comunidad.",
        "Elige él lo que se pone, y muchas veces escoge la versión sin mejorar. Y los encantamientos de reforzar habilidad no le sirven de nada.",
        "Cómo hacerlo bien: dale una flecha buena y quédate las otras ciento noventa y nueve. Y en vez de reforzar habilidad, dale armadura y resistencias.",
        "[deadpan] Lydia no necesita doscientas flechas. Necesita una. Y que no te pongas delante.",
    ]},
    {"id": "p1", "pre": 0.8, "frases": [
        "Y el número uno. La piedra del amante.",
        "Tiene fama de ser la mejor piedra guardiana: todas tus habilidades suben un quince por ciento más rápido.",
        "Pero mientras la tienes activa, dormir deja de darte bonificación. Ni Descansado, ni Bien descansado. Nada.",
        "Haz la cuenta. La piedra del ladrón da un veinte por ciento a las habilidades de sigilo. Con Bien descansado encima, treinta. Y un diez en todo lo demás.",
        "Y si estás casado y duermes en casa: treinta y cinco por ciento en lo tuyo, y quince en todo lo demás. Lo mismo que la del amante, y más del doble en lo que de verdad usas.",
        "La del amante solo compensa a los hombres lobo, que ya no reciben nada por dormir.",
        "Cómo hacerlo bien: la piedra guardiana de tu estilo, el guerrero, el mago o el ladrón, y una cama propia.",
        "[deadpan] Y sí. En el video de las builds rotas, yo te mandé a la piedra del amante. Llevamos años haciéndolo mal. Tú y yo.",
    ]},
    {"id": "cierre", "frases": [
        "Este es el top. De un tendero sin oro, a una piedra que te roba el descanso.",
        "Ahora te toca a ti. ¿Cuántas hacías mal? ¿Y cuál te dolió más? Déjalo en los comentarios: los leo todos.",
        "Y suscríbete, que vamos camino de diez mil.",
        "[deadpan] Y si prefieres un mundo donde todos lo hicieron mal, empezando por las bombas, Radio Yermo, nuestro canal hermano, es todo Fallout. Nos vemos en Tamriel.",
    ]},
]
