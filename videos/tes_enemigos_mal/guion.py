# -*- coding: utf-8 -*-
"""GUION — «15 enemigos de Skyrim que llevas AÑOS matando MAL» (Crónicas de Tamriel, escrito el 29-dic-2026; ATEMPORAL, R61).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Tamriel) + KIT ATLAS 3D 20-30 % al inicio (§R64).
Datos de investigacion.md (wikitexto de UESP leído el 29-dic, en _uesp/; nombres ES de Fandom ES). Juego base y sus DLC, SIN parche no oficial.
La voz NO cita fuentes (R22). Voz: SOLO EL PROFETA, texto tal cual, UNA toma por frase (cuenta 4).
No repite tes_cosas_nunca (gigantes, almas de dragón, vampirismo) ni tes_haces_mal (oso de espaldas, golpe de escudo, dos manos).
Cada puesto: el error en la 1.ª frase, el porqué, lo que funciona, remate. Primeros puestos <= 45 s; ningún comentario antes del min 3.

COMENTARIOS (27 a 29-dic; `fab.py yt repetidos tes_enemigos_mal`). Tarjetas DENTRO del punto, uno por puesto:
  gracias: @thunderking2888 UgxG3yJ8SNW2D8Rg0x54AaABAg (p10, paladín vampírico) · @Milo1192 UgyqL7f4YW8xFNb_njt4AaABAg (p9, la gallina)
  · @pirulotropical6680 Ugy56Ho5m7rJs4L0qP54AaABAg (p4, panes gallegos) · @andresriascos7013 UgysZFG_5_8lQ1Ap8jV4AaABAg (campaña)
  · @pablo1245 UgyJk8lJOgBB1BwITd94AaABAg (p1, pidió el tema) · @zuko5239 UgwPoor6ebMbW4ADUmx4AaABAg (cierre, Serana);
  críticas con burla a SU lógica: @gotikkk Ugzx-GokQKJufJ8KPFp4AaABAg (p8, «copy paste maderfuker») · @gavy75
  Ugzf-5t7M2gX6XeEgvB4AaABAg (p7, «detectar cuando un video es AI») · @Ozzymandiazz23 UgwWs6vk3fFawfd5Uf14AaABAg (p6, «esa voz»).
Campaña antes del n.º 3 · 8 750 → 10 000. Promo de canal propio AL FINAL (R06): Radio Yermo (seguidores_nunca llevó Runa Caída).
"""

TITULO = "15 enemigos de Skyrim que llevas AÑOS matando MAL"
ARCHIVO = "tes_enemigos_mal"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {}   # ElevenLabs: texto tal cual (12-nov)

CER_MAX_POR_FRASE = {"p15_0": .06, "p10_4": .03, "p8_4": .035, "p7_4": .02, "p6_4": .07, "p4_0": .06, "p4_2": .02, "p4_5": .02, "p4_6": .02, "campana_1": .02, "intro_4": .015}   # 29-dic: Whisper escribe distinto los nombres (draugr→Drauger, trol→troll, Farkas→Farcas, Gavy→Gaby); cotejado
GAP_MAX_POR_FRASE = {}
TAIL_MAX_POR_FRASE = {"p10_4": 1.1}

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
        "[deadpan] En Skyrim hay un enemigo completamente ciego. Y tú apagas la antorcha para que no te vea.",
        "Hay otro que se cura cada vez que te alejas a tomarte una poción. Y hay un gigante de metal al que se le gana pegándose a sus piernas.",
        "Hoy, quince enemigos de Skyrim que llevas años matando mal. Sin mods, y sin subir ni un nivel: solo con saber dónde ponerte.",
        "Están por todo el mapa: del Túmulo de las Cataratas Lúgubres a la Última Vigilia. Y de cada uno te llevas dos cosas: lo que haces, y lo que funciona.",
        "[sarcastic] Quédate hasta el número uno, porque ese lo has matado cien veces. Y las cien, desde el peor sitio posible.",
    ]},
    {"id": "p15", "frases": [
        "Número quince. El draugr.",
        "Se abre el ataúd, y tú haces lo educado: esperas a que salga.",
        "Error. Mientras se levanta, no puede atacar, y tampoco puede defenderse. Te está regalando los primeros golpes.",
        "Y guarda el veneno, que ya está muerto: a casi ninguno le hace nada. Y el hielo, la mitad.",
        "[deadpan] Lleva siglos acostado. Otro ratito no le va a molestar.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. El atronach de las llamas.",
        "Le das el último espadazo, te quedas a ver cómo cae, y explota. Contigo al lado.",
        "No fue mala suerte: explota siempre que muere. Y tu bola de fuego no le hace nada, porque está hecho de fuego.",
        "Hielo, que es lo que más le duele. Y el último golpe, de lejos: con arco o con magia.",
        "[deadpan] Hasta para morirse, tiene que ser el centro de atención.",
    ]},
    {"id": "p13", "frases": [
        "Número trece. La madre fatua.",
        "Ves unas lucecitas flotando en la nieve, y les pegas. Ellas no te habían hecho nada.",
        "Son pacíficas. Y lo que hace salir a la madre es justo eso: tu espadazo.",
        "¿Ya salió? No la persigas a ella. Apaga primero las luces. Con ellas, se copia a sí misma todas las veces que quiera. Sin ellas, no puede.",
        "[sarcastic] Les pegaste a las niñas, y salió la madre. En cualquier pueblo del mundo, eso es culpa tuya.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. El cascarudo.",
        "Es un bicho gigante que escupe veneno, así que te alejas. Y le das justo la distancia que necesita para escupirte.",
        "El escupitajo te sigue quemando siete segundos. De cerca, con las pinzas, te envenena mucho menos.",
        "¿No quieres acercarte? Busca agua. No le gusta cruzarla, ni aunque le llegue a las rodillas. Y desde la otra orilla, arco.",
        "[deadpan] Insecto blindado, veneno mortal, vive en la oscuridad. Y le da miedo un charco.",
    ]},
    {"id": "p11", "frases": [
        "Número once. La esfera enana.",
        "Todo el mundo te dijo lo mismo: a los robots enanos, rayo.",
        "Pues no. El rayo le hace exactamente lo mismo que el fuego, y los dos llegan recortados: la esfera resiste una cuarta parte de toda la magia.",
        "Lo que sí es verdad es lo que nunca sirve, que son el hielo y el veneno. Cero. Es una bola de metal, no se va a resfriar.",
        "Y su prima, la araña enana, también explota al morir. En eso los enanos y los atronachs tuvieron la misma idea.",
        "[deadpan] Años cargando un bastón de rayos por media ruina. Buen ejercicio.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. El vampiro.",
        "Y vas bien preparado, con veneno en la espada y ajo en el bolsillo.",
        "El veneno no le hace nada. Es inmune. Y el ajo, tampoco: en Skyrim hay un vampiro que vende ingredientes de alquimia, y el ajo te lo despacha él mismo.",
        "Lo que funciona es el fuego. Y la plata: cualquier arma de plata le hace veinte puntos más en cada golpe.",
        "Thunderking no piensa dejar a Serana. Se presenta como paladín vampírico, renegado, que juró limpiar Tamriel de los vampiros malos. Gracias, Thunderking. Empieza por el que vende ajo.",
        "[deadpan] Le compraste el ajo a un vampiro. Y te cobró caro.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. El gato sable.",
        "Sales corriendo en línea recta, delante de uno de los animales más rápidos del juego.",
        "Corre muchísimo, pero gira fatal. No huyas: rodéalo. Pasa de largo, y le pegas en el costado mientras da la vuelta.",
        "Y si tienes un río cerca, todavía mejor, porque al final es un gato y a los gatos no les gusta el agua.",
        "Milo convenció a su novia de jugar Skyrim. Hizo su personaje, llegó a Cauce Boscoso, atacó a una gallina, y no volvió a jugar nunca. Gracias, Milo. Esa gallina ha retirado a más aventureros que Alduin.",
        "[deadpan] Al gato sable, por lo menos, lo puedes rodear. A la gallina la defiende el pueblo entero.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. El spriggan.",
        "Casi lo tienes. Se agacha, empieza a brillar, y tú le pegas más fuerte. Más rápido. Con todo.",
        "Y no le estás haciendo casi nada. Mientras se cura, de cada golpe solo le entra la décima parte.",
        "Para. Recupera el aliento, y espera, porque curarse de verdad solo puede hacerlo una vez en toda la pelea. Cuando termine, fuego: es un árbol.",
        "Gotik nos dice que este guion es copia y pega. Y lo remata con un insulto en inglés, escrito tal como le sonó. Gotik, ahí sí te creo: eso no lo copiaste de ningún lado.",
        "[deadpan] Y si oyes un oso detrás, viene con él. El spriggan llama a los animales. Así que a ti también te toca traer a un amigo.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. El falmer.",
        "Apagas la antorcha, te arrimas a la pared, y cruzas la cueva a oscuras, para que no te vea.",
        "No te ve nunca. Es ciego. Lo único que conseguiste es que ahora los ciegos sean dos.",
        "Lo que hace es oírte. Y lo que te delata es correr, y el peso de la armadura que llevas puesta. Camina, y consigue el encantamiento de Amortiguar.",
        "Gavy escribe que es durísimo saber detectar cuándo un video lo hace una inteligencia artificial. Gavy, tengo voz de estatua, y no he respirado en todo el video. Hay falmer que lo notaron antes que tú.",
        "[deadpan] Enciende la antorcha, camina despacio, y míralo a la cara. Él no va a poder decir lo mismo.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. El sacerdote dragón.",
        "Lo persigues. Y él flota hacia atrás, sin parar, y te va lanzando hechizos. Llevas años corriendo detrás de una túnica.",
        "Retrocede muy rápido, y no se detiene nunca. Así que no lo persigas: arrincónalo. Contra una pared, se le acaba el truco.",
        "El veneno no le hace nada. Y no te asomes al sarcófago: la tapa sale volando en cuanto te acercas.",
        "Ozzymandiaz nos pide que cambiemos esta voz sexual, por Dios. Ozzymandiaz, yo estaba leyendo cuánto aguanta un perro. Lo que sentiste, lo pusiste tú.",
        "[deadpan] Miles de años encerrado en una caja. Y lo primero que hace al verte es alejarse.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. El centurión enano.",
        "Lo ves despertar, das unos pasos hacia atrás, muy prudente, y ahí te alcanza el chorro de vapor.",
        "Haz lo contrario. Pégate a él, hasta tocarle las piernas. No puede bajar los brazos, y no puede agachar la cabeza. Lo rodeas, y no te encuentra.",
        "Y si todavía está colgado en su andamio, prueba el grito de Fuerza implacable. A veces se queda apagado un rato, y le puedes pegar gratis.",
        "[deadpan] Hasta mil puntos de salud, brazos como columnas, y nadie le enseñó a mirar hacia abajo.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. El trol.",
        "Le pegas, te alejas, te tomas una poción, y vuelves. Y está como nuevo.",
        "El trol se cura solo, todo el rato. Cada descanso que te tomas tú, él lo aprovecha mejor.",
        "Fuego. Le duele más, y además le frena la curación. Con un arma ligera y rápida, sin soltarlo. ¿No tienes fuego? Un veneno de los que duran hace el mismo trabajo.",
        "Pero ojo: la frena, no la apaga. Si paras de pegarle, vuelve a curarse.",
        "Pirulo Tropical lleva a Farkas, porque mete unos mandoblazos como panes gallegos. Gracias, Pirulo. De una espada, un trol se cura. De un pan gallego, no se levanta nadie.",
        "[deadpan] El trol tiene tres ojos. Y con los tres vio cómo te ibas a descansar.",
    ]},
    {"id": "campana", "frases": [
        "Un momento. Somos ocho mil setecientos, camino de diez mil. Y Andrés nos escribió: ya de tanto ver que me suscriba, me suscribí.",
        "[sarcastic] Gracias, Andrés. Con los trols, no parar funciona. Contigo, también. Los demás: vamos a seguir.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. La gárgola.",
        "Ves una estatua, ya no te fías de nadie, y le pegas tú primero. Treinta golpes. Y ni un rasguño.",
        "Mientras es de piedra, no se le puede hacer daño. Ninguno. Se despierta cuando ella quiere, y para entonces tú ya estás sin aliento.",
        "El truco es Trampa de alma. Lánzasela a la estatua: el hechizo distingue a una gárgola dormida de una piedra cualquiera.",
        "Y cuando despierte, nada de veneno, y nada de parálisis. Es inmune a los dos.",
        "[deadpan] Llevas años peleándote con la decoración. Y de vez en cuando, la decoración aceptaba.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. El guerrero de ébano.",
        "Te busca cuando llegas al nivel ochenta, y te pide una muerte digna. Subes a la Última Vigilia, y le sueltas el golpe más fuerte que tienes.",
        "Y el que se muere eres tú, y encima te mueres de tu propio golpe. Sus ventajas le permiten devolverte el daño de los ataques poderosos.",
        "Las flechas no las devuelve. Así que escóndete, prepara una poción de arquería, y arco.",
        "Y queda la vía rápida: la Cuchilla de Mehrunes. En cada golpe tiene, más o menos, un dos por ciento de probabilidad de matar en el acto. A él también.",
        "[deadpan] Esperó toda la vida una muerte gloriosa. Y le tocó la lotería.",
    ]},
    {"id": "p1", "pre": 0.8, "frases": [
        "Y el número uno. El dragón.",
        "Aterriza, corres hacia él, y te plantas justo delante de la boca. Porque así se ve épico.",
        "Ahí es donde te escupe el fuego, y ahí es donde muerde con todos los dientes. Y si te queda poca vida, ahí mismo te agarra, te sacude en el aire, y se acabó. Con todas las pociones encima.",
        "Ponte a un lado. Y fíjate en lo que escupe: al de fuego le duele el hielo, y al de hielo le duele el fuego.",
        "Cuando le quitas la mitad de la vida, baja, y casi siempre ya no vuelve a volar. Ahí es donde se gana la pelea. No antes.",
        "Y no esperes que lo mate tu compañero. Los dragones reciben la mitad del daño de cualquiera que no seas tú.",
        "Pablo nos pidió los enemigos más fuertes del juego. Cuenta que el dragón legendario lo aterró la primera vez que le apareció. Gracias, Pablo. Ya sabes de qué lado ponerte la segunda.",
        "[deadpan] Sangre de dragón, héroe de la profecía. Y llevas años metiéndole la cabeza en la boca.",
    ]},
    {"id": "cierre", "frases": [
        "Quince enemigos, y a casi todos se les gana moviendo los pies.",
        "¿Con cuál llevabas años haciéndolo mal? Déjalo abajo, que yo los leo todos, uno por uno.",
        "Zuko dice que nos faltó una cosa que Serana les hace a todos: robarles el corazón. Gracias, Zuko. Para eso no hay ninguna resistencia.",
        "Suscríbete, que vamos camino de diez mil.",
        "[deadpan] Y si prefieres monstruos con más radiación, Radio Yermo, nuestro canal hermano, es todo Fallout. Nos vemos en Tamriel.",
    ]},
]
