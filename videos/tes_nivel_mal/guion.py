# -*- coding: utf-8 -*-
"""GUION — «15 cosas que haces MAL al subir de NIVEL en Skyrim» (Crónicas de Tamriel, escrito el 24-dic-2026; ATEMPORAL, R61).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Tamriel) + KIT ATLAS 3D 20-30 % al inicio (§R64).
Datos de investigacion.md (wikitexto de UESP leído el 24-dic; nombres ES de Fandom ES). Juego base SIN parche no oficial.
La voz NO cita fuentes (R22). Voz: SOLO EL PROFETA, texto tal cual, UNA toma por frase (cuenta 4).
Ningún punto repite tes_haces_mal, builds_rotas, builds_trampa, recompensas_nunca, pierdes_siempre ni exploits_rotos
(p12 corrige a propósito lo de las legendarias de haces_mal: Abrir cerraduras es la excepción).
Análisis §R77 del 24-dic: gameplay + promesa y Atlas a los ~20 s; primeros puestos cortos con el error en la 1.ª frase;
cero «cómo hacerlo bien»; ningún comentario antes del min 3; cierre sin resumen.

COMENTARIOS (15-dic en adelante; `fab.py yt repetidos tes_nivel_mal`). Tarjetas DENTRO del punto, uno por puesto:
  agradecimientos: @RobeFirius69 Ugyj4gBlYe41YTvkoH94AaABAg (p10, platinando) · @UnUsuarioMas-97 UgzU-FnenLP0HA7CcAx4AaABAg (p9, pidió el tema)
  · @haroldjimmy5817 UgwzZMb1jwHCDzLPjxB4AaABAg (p8, seguidores que escalan) · @johanfujiwara1152 UgxXWiAAvyExv5KfbjJ4AaABAg (p6, nuevo)
  · @EONJESUS Ugy7NQU8ANwanjm5XId4AaABAg (p5, su gato; con respeto, sin burla) · @RomediReloj UgxJ-Erp11Bx9MKU6A54AaABAg (cierre, saludo a su gatita);
  críticas con burla a SU lógica: @ronaldcastelo6212 UgyMIN27Vk5uQdYeBjl4AaABAg + @MagicLleida UgxutMUuo9_DO7hlEbR4AaABAg (p7, un solo chiste:
  «hace 84 años» y «en 2027») · @ApocrifoLeyendas UgzTA_OBXh5pgqH9z9l4AaABAg (p4).
Campaña antes del n.º 3: «de cada siete, seis no están suscritos» (343 571 / 399 518 = 86 %; métricas 90 d del 24-dic) · 8 240 → 10 000.
Promo de canal propio AL FINAL (R06): Radio Yermo (builds llevó Runa Caída).
"""

TITULO = "15 cosas que haces MAL al subir de NIVEL en Skyrim"
ARCHIVO = "tes_nivel_mal"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {}   # ElevenLabs: texto tal cual (12-nov); solo se añade un nombre que se OIGA mal al revisar

CER_MAX_POR_FRASE = {"p10_5": 0.029, "p15_1": 0.038, "p10_4": 0.023, "p8_2": 0.105, "p8_4": 0.027, "p8_6": 0.028, "p7_5": 0.023, "p6_2": 0.024, "p5_5": 0.036, "p2_2": 0.017, "p2_4": 0.04, "p2_6": 0.037, "p1_2": 0.025, "cierre_2": 0.072}   # 24-dic: Whisper oye mal los nombres (Belethor→Vélezor, Jorrvaskr→Horváscar, J'zargo→Hazargo, Miraak→Mirak, Kynareth→Kínared, khajiita→callita); texto correcto
GAP_MAX_POR_FRASE = {}
TAIL_MAX_POR_FRASE = {}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={},
    yt=dict(sufijo="", min_s=40, max_min=240, alto=1080,
            evitar_canales=["Beyond The Guitar", "Charmed", "CxmeronHD", "D'Bears", "Down the Rabbit Hole", "Helgen Bear", "MKIceAndFire", "Mitten Squad", "No commentary - Havoc 40", "TP666", "Turretguy", "theWelshWizard", "Wyrmstooth", "Vress Games", "JORI Thoughts", "MagicHead0108", "Jake", "Side Quest Saloon", "Gaming Exploits", "Kelly Murphy", "Classic Gaming by HASHY", "TheNotoriousNomad", "insane0hflex", "Play Made Simple", "Björn Erlendur", "Magical Meadmaking Serie", "ElderFall101", "MrGamingMeme", "GoLuB", "The Tavern Vibe", "T.E.S.S. and S.Y.N.", "Haunet", "Rynotastic", "2ndL00ZER", "TheGamer", "mikefoolery", "RamenFerno", "BeliSaurus Gaming", "Capt. Panda", "F2 Walkthrough", "Samyoline", "Nichstaroni", "PrettyTigerlilly", "BLUxCHEESE", "TIMENG", "The Glitch Report", "Swezz Cheese", "Barrett Knives",
                            "Saika", "Max Modded", "Ero-sama", "OrcCorp", "DCARR GAMING",
                            "Spoiler Alert Theater", "PIXEL STORYZ", "Pixel Storyz", "Syzleaf", "RGR29", "Xander Rey Gaming",
                            "AtariGen 75", "NOB NO13", "Zephyr", "A Bard's Ballad", "Cameron Marks", "Gameplay Only", "Zboy896 Twitch Stream",
                            "Ambou", "StraightUpIrish", "Imperial Knowledge", "Unique Fantasy Battles", "FudgeMuppet", "Camelworks NEW", "Systill", "VGM Vega", "Anna Castiglioni", "Mike Is Modding", "ARCTIC", "Swtor Nerd Gaming", "Magicka Addict", "StillLearning1981", "Leminox", "Master Neloth", "Ritchromatic", "TheGrizzlyNinja", "Pysix", "ThePostalGamer", "Jim", "Gaming 2 Relax",
                            # 17-dic (tes_parejas_nunca, §R71): logo/rótulo/cara encima o pantalla grabada
                            "GameFront", "FUS RO DAH!", "TheReviewDemon", "renn explains", "Pertinax", "Ns Jones", "bizlychannel", "ShadowNightPack", "A Storied Pixel", "EpicNate", "TheSplundPopper",
                            "Kimber | Trying Not To Die Gaming", "¥ JARL SWEET JOEL ¥", "Joesferatu", "Master Cheesey", "Hail Sithis", "GhostyTreat", "wickedwind", "Big Dan Gaming", "StewiePlaysPC", "TwistyVixen", "Sam \"The Man\"",
                            # 18-dic (tes_builds_trampa, §R71): foto de banco, mods, rótulos/subtítulos, cara+chat, pantalla grabada, Oblivion, botón animado
                            "The Spiffing Brit", "Brodual", "Fevvy", "JustMeegz", "AWE me", "Hbaba's Chronicle", "Geta92", "Marshall Jack", "Swordz", "Dash Star Games", "Markzy - Skyrim Build Guides", "ImperialAgent1992モッド", "Nate Gaming", "AHS12", "Bo Duke", "hXc Hector", "NeverForged", "slyellow2 Gameplay", "crazy man", "IGN", "Fahluaan", "Click4Gameplay", "RogueRanks", "Gaming Is Culture", "Playing Gaemz", "Hermaeus Mora", "MajorSlackAttack", "Hugo Baes Jr.", "Caedo", "Ace AJ", "Nox's Library", "MedioCore",
                            # 24-dic (tes_nivel_mal, §R71): cara, rótulos/subtítulos, logo, mods, bordes negros o pantalla grabada
                            "Rayshawn Gibson", "Calm Loremaster", "TIMMATE", "MrEdxwx", "PINORim", "GGLifeHD", "Arif KULPU", "Simon's Gaming Channel", "xlaZuRelx", "Jeto", "Elykiin", "Orpheolus", "PDElite Games", "PIKAMASTA", "LLLOOOLLL", "HITMIX HYEPOCK", "Typical Pirate", "Shadowstep", "eddie20haskell", "echo1 eyesonly", "TUFF gamer", "illlusive", "Salmagros", "KoleMars", "RedoranGuard's-SkyrimBattles"]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Skyrim (Jeremy Soule; armar_musica_ost.py), sin pistas con canto

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] En Skyrim hay una habilidad que puedes subir de quince a cien, y tus ataques no hacen ni un punto más de daño.",
        "Hay un entrenador que te cobra, te da la clase, y no te sube nada. Y hay una curación completa que tiras a la basura cada vez que subes de nivel.",
        "Hoy, quince cosas que haces mal al subir de nivel en Skyrim. Sin mods y sin consola: así funciona el juego por dentro.",
        "Vamos a cruzar el mapa entero: de los campamentos de gigantes al Colegio de Hibernalia, y de ahí hasta Solstheim.",
        "[sarcastic] Y quédate hasta el número uno, porque es probable que tu mago lleve cien horas entrenando para nada.",
    ]},
    {"id": "p15", "frases": [
        "Número quince. Vender todo de golpe.",
        "Le vendes a Belethor ochenta y nueve platos en un solo montón. Tu Elocuencia gana la experiencia de vender uno.",
        "Véndelos de uno en uno, sin salir del menú, y cuentan los ochenta y nueve.",
        "[deadpan] Belethor vendería a su hermana. Tú le vendiste la vajilla entera, y no aprendiste nada.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. Curarte con la vida llena.",
        "Tus hechizos de curación solo enseñan si curan daño de verdad. Los lanzas por el camino, con la barra llena, y ganas cero.",
        "Los que saben hacen algo peor: se meten de un salto en la fragua de Carrera Blanca. La fragua quema, ellos se curan, y la habilidad sube.",
        "[deadpan] Para aprender a curar, primero te tienes que prender fuego. La medicina nórdica es así.",
    ]},
    {"id": "p13", "frases": [
        "Número trece. Invocar al aire.",
        "En el Colegio de Hibernalia te venden los hechizos de Conjuración, pero nadie te explica esto: si invocas y no aparece ningún enemigo, no ganas nada.",
        "Tiene que haber pelea antes de que la criatura desaparezca. Un cangrejo del barro enfadado ya cuenta.",
        "Y el arma importa. Por un error del juego, la espada vinculada enseña más de cuatro veces lo que enseña el arco vinculado.",
        "[sarcastic] El cangrejo no te quiere matar. Te está dando clases particulares.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. Hacer legendaria la habilidad de Abrir cerraduras.",
        "En este canal te dijimos que hicieras legendarias las habilidades que ya no usas. Esta no. Y nos tocaba corregirlo.",
        "Cada cerradura del juego te enseña una sola vez. Si se vuelve a cerrar y la abres de nuevo, ya no te da nada.",
        "Vuelves a quince, y el mundo se va quedando sin cerraduras nuevas. Al final, solo aprendes rompiendo ganzúas, o pagando.",
        "[deadpan] Eres el único ladrón de Skyrim que necesita que la gente compre más candados.",
    ]},
    {"id": "p11", "frases": [
        "Número once. Mezclar armadura ligera y pesada.",
        "Casco de acero, botas de cuero, guantes de lo que salga. Cuando te golpean, solo aprende una de las dos habilidades. La otra, nada.",
        "Y cuantas más piezas del mismo tipo lleves, más ganas con cada golpe. Con cuatro, más que con tres.",
        "Por eso los campamentos de gigantes son una escuela: la experiencia depende de lo fuerte que pega el enemigo, no de lo que te llega a doler.",
        "Pero no levantes el escudo. Lo que bloqueas sube Bloquear, y tu armadura se queda sin clase.",
        "[deadpan] El gigante cobra poco: si te equivocas, solo te manda a la luna.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. Subir Sigilo con el arco.",
        "Una flecha por la espalda queda preciosa. Pero un ataque furtivo cuerpo a cuerpo te da doce veces más experiencia. Doce.",
        "Y es una cantidad fija. No importa el daño: lo mismo da una daga daédrica que una de hierro.",
        "Otra cosa: el bandido dormido enseña menos que el despierto. El juego no lo considera un enemigo, lo considera un señor en su cama.",
        "[deadpan] O sea, que Skyrim premia el riesgo, y castiga matar gente en pijama.",
        "Robe Firius está platinando Skyrim con estos videos. Muchas gracias por contarlo. Y si te falta Sigilo, guarda el arco y acércate. Más. Un poquito más.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. Forjar cosas grandes.",
        "Con cinco lingotes de hierro puedes hacer una armadura, o cinco dagas. La armadura da noventa y cuatro puntos de Herrería. Las dagas, ciento noventa y dos.",
        "El secreto es que cada objeto terminado te regala veinticinco puntos fijos, valga lo que valga. Muchas cosas baratas ganan a una cosa cara.",
        "Y mejor que la daga es el anillo de oro: de un lingote salen dos, no pide ninguna ventaja, y rinde un treinta y cuatro por ciento más por cada mineral.",
        "Lo que no da nada es fundir el mineral, ni curtir las pieles. Puedes fundir toda una mina, y sigues siendo aprendiz.",
        "Este video lo pidió Un Usuario Más: subir de nivel sin que te toquen las recompensas débiles. Gracias, y ahí va tu respuesta: primero sube aquí, en la fragua, y después ve por la recompensa.",
        "[sarcastic] Los herreros de Skyrim forjan espadas para la guerra. Tú, bisutería. Y vas ganando.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. Llevar siempre al mismo seguidor.",
        "Tu seguidor sube de nivel contigo, hasta que un día deja de subir. Y el juego no te avisa.",
        "En Jorrvaskr, Athis, Ria, Njada y Torvar se quedan en el nivel veinticinco. Faendal, en treinta. Jenassa, en cuarenta. Y Lydia, en cincuenta.",
        "Tú vas por el sesenta y cinco, y ella lleva quince niveles cargando tus cosas sin aprender nada.",
        "En el Colegio de Hibernalia hay uno que no tiene tope: J'zargo. Sus compañeros se paran en treinta, y a él se les olvidó ponerle límite. Y en Solstheim, Frea tampoco tiene.",
        "Harold llegó aquí por casualidad, y pidió un top de seguidores que suben de nivel contigo. Harold, gracias: ya tienes los dos primeros.",
        "[deadpan] J'zargo siempre decía que iba a ser el mejor mago del Colegio. Y tenía razón, por un error de programación.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. Hacer pociones baratas.",
        "Alquimia no aprende por cantidad: aprende por precio. Cuanto más vale la poción, más sube la habilidad.",
        "El ingrediente que lo cambia todo lo llevan los gigantes: el dedo del gigante. Una poción de reforzar salud normal dura un minuto. Con el dedo, cinco. Y vale casi seis veces más.",
        "¿Y dónde hay gigantes? En doce campamentos repartidos por todo Skyrim. La Cuenca del Viento Lúgubre y el Campamento del Árbol Somnoliento están cerca de Carrera Blanca.",
        "Y con Hearthfire hay algo mejor: las huevas de salmón. Tienes que cazar al salmón mientras salta. Sus pociones valen más del doble que las del gigante.",
        "Ronald dice que esta voz es de Loquendo, y que pasó de moda hace ochenta y cuatro años. Y Magic pregunta: ¿Loquendo en dos mil veintisiete?",
        "[deadpan] Uno escribe desde los años cuarenta, y el otro desde el futuro. Cuando se pongan de acuerdo en el siglo, el Profeta los atiende.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. Olvidarte de los entrenadores.",
        "Cada nivel te da cinco clases pagadas. Si subes sin usarlas, se pierden: no se guardan para el siguiente.",
        "Los maestros te llevan hasta noventa. Eorlund, en la Forja del Cielo, Herrería. Danica, en el templo de Kynareth, Restauración. Falion, en Morthal, Conjuración. Y Faralda, en el Colegio, Destrucción.",
        "Pero hay una trampa. Si la habilidad está justo a cero de progreso, a veces pagas, gastas la clase, y no sube. Al juego le falta un pelo para llenar la barra.",
        "Dale un par de usos antes de pagar, y ese pelo ya está puesto.",
        "Johan acaba de empezar en Skyrim, y se apoya en este canal. Bienvenido, Johan, y muchas gracias. Apunta esto: tu Elocuencia no rebaja ni una moneda las clases.",
        "[deadpan] Un maestro que te cobra, que no te enseña nada, y que tampoco te devuelve el dinero. En Skyrim también hay academias así.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. Entrenar con tu mejor espada.",
        "La mejoraste en la piedra de afilar, le pusiste fuego, y tienes todas las ventajas. Pega muchísimo más. Y no aprendes ni un punto más.",
        "La experiencia sale del daño base del arma, el que trae de fábrica. Lo que tú le añades, no cuenta.",
        "Y es peor: como el enemigo se muere antes, le das menos golpes. Tu espada perfecta te hace subir más lento.",
        "Ni los ataques de poder dan más. Pegan más fuerte, y enseñan lo mismo.",
        "Eon se va a hacer un khajiita igual a su gato, que murió el año pasado, para que recorra Skyrim como un héroe. Eon, gracias por contarlo. Que ese gato dome dragones.",
        "[deadpan] Así que para entrenar, espada buena, sin afilar y sin encantar. La otra, para cuando quieras ganar.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. Exprimir siempre la misma habilidad.",
        "Tu personaje sube con la suma de tus habilidades. Pasar de quince a dieciséis te da dieciséis puntos. Pasar de noventa a noventa y uno, noventa y uno.",
        "Parece que conviene la alta. Pero esa subida cuesta treinta y tres veces más uso. Haces treinta y tres veces el trabajo, por menos de seis veces el premio.",
        "Si estás atascado de nivel, no le pegues a mil draugr más. Levanta esa habilidad que llevas abandonada en veinte desde Helgen.",
        "[deadpan] Tienes la espada en cien, y Alteración en quince. No eres un guerrero: eres un señor que no hizo la tarea.",
        "Apócrifo dice que, para que lo nombremos, hay que criticarnos, o lamernos una parte que no se nombra en un templo de Mara. Apócrifo, enhorabuena: elegiste la primera, y funcionó. La segunda la dejamos para otro.",
    ]},
    {"id": "campana", "frases": [
        "Un momento. Somos ocho mil doscientos cuarenta, camino de diez mil. Y de cada siete personas que ven esto, seis no están suscritas.",
        "[sarcastic] Suscribirte no te sube ninguna habilidad. Pero es gratis, y es lo único de este video que no puedes hacer mal.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. Subir de nivel en cuanto te avisa.",
        "Sale el aviso, abres el menú, eliges salud, y sigues caminando. Acabas de tirar la mejor poción del juego.",
        "Al subir de nivel, la salud, la magia y el aguante se llenan enteros. Al instante. Y también en mitad de un combate.",
        "Y no hay prisa: el nivel te espera hasta que abras el menú de habilidades. Se guarda, sin peso y sin caducar.",
        "Imagínalo: el dragón te deja con un hilo de vida, y tú, en vez de beber, subes de nivel. Te levantas entero, y encima con diez puntos más.",
        "[deadpan] El dragón ha visto muchas cosas en mil años. Pero nunca a alguien curarse por méritos propios.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. Empezar de cero por gastar mal los puntos.",
        "Ochenta horas, veinte ventajas en cosas que no usas, y borras la partida. No hacía falta.",
        "En Solstheim, en el Templo de Miraak, hay un libro negro: Sueños en vigilia. Cuando derrotas a Miraak, al final de la historia de Dragonborn, ese libro te abre una sala con todos tus árboles de habilidades.",
        "Por un alma de dragón, vacías el árbol que quieras y recuperas los puntos. Sin bajar la habilidad. Y las veces que quieras.",
        "Y Miraak, al morir, te deja por lo menos seis almas. Seis árboles, gratis.",
        "Lo único que no te devuelve son los puntos que pusiste en salud, magia y aguante. Esos sí son para siempre.",
        "[deadpan] Hermaeus Mora, el dios de los secretos prohibidos, trabaja aquí de atención al cliente. Y es el mejor de todo Skyrim.",
    ]},
    {"id": "p1", "pre": 0.8, "frases": [
        "Y el número uno. Subir Destrucción para hacer más daño.",
        "Eres mago. Llevas cien horas lanzando fuego, y tu habilidad ya está en cien. Tu proyectil ígneo hace veinticinco puntos de daño.",
        "[deadpan] El mismo proyectil ígneo, el primer día, hacía veinticinco.",
        "Subir Destrucción solo abarata los hechizos. El daño no se mueve en ochenta y cinco niveles. Con las espadas no pasa: cada nivel de A una mano suma medio punto por ciento de daño.",
        "Mientras tanto, los enemigos suben contigo, y cada vez tienen más vida. Por eso sientes que tu mago se hace más débil. Porque se hace más débil.",
        "El daño está en otra parte. Dos ventajas por elemento, que suman la mitad. Las pociones de reforzar Destrucción. Y sobre todo, hechizos nuevos: de los veinticinco del proyectil ígneo, a los sesenta de los de nivel experto.",
        "Y lanzar con las dos manos a la vez, el hechizo doble, enseña lo mismo que lanzarlo con una. Pagas mucha más magia, y aprendes igual.",
        "[sarcastic] O sea: la escuela que se llama Destrucción, lo único que destruye es el precio.",
    ]},
    {"id": "cierre", "frases": [
        "Subiste de nivel durante años. Hoy ya sabes cómo se hacía.",
        "¿Cuál de estas estabas haciendo? Déjalo abajo, que yo los leo todos, uno por uno.",
        "Un saludo a Romedi, y a su gatita, que por ella juega siempre con khajiitas.",
        "Suscríbete, que vamos camino de diez mil.",
        "[deadpan] Y si prefieres subir de nivel con radiación, Radio Yermo, nuestro canal hermano, es todo Fallout. Nos vemos en Tamriel.",
    ]},
]
