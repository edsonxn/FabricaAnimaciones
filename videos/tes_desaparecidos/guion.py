# -*- coding: utf-8 -*-
"""GUION — «15 DESAPARECIDOS de Skyrim que NUNCA fuiste a buscar» (Crónicas de Tamriel, escrito el 31-dic-2026; ATEMPORAL, R61).
Datos y lo que NO se puede afirmar: dossier.md (UESP + Fandom; nombres ES de Fandom ES). La voz NO cita fuentes (R22). Voz: Profeta, texto tal cual, UNA toma (cuenta 4).
Orden cambiado respecto al dossier: 13 = Valdr (visual), 11 = Fura, 10 = Derkeeto (para que su comentario caiga tras el min 5).
Dudas anotadas: que Varona muera POR hablarle lo dice solo UESP (guion de la misión); Firir y Eydis: no se afirma que sean pareja.

COMENTARIOS (25 a 30-dic; `fab.py yt repetidos tes_desaparecidos`). Tarjetas DENTRO del punto, uno por puesto:
  gracias: @OrlandoGonzalez-xr6hb Ugykcu1av5z_yigcdRN4AaABAg (p11, skooma) · @jaguar7mx964 UgyYtN83qis2Cvvp3Ad4AaABAg (p10, Derkeeto) · @GabrielVelez-un6of UgyLw2RrV7FluNNHkHZ4AaABAg (p8, Solstheim)
  · @CosmicAngel26 UgwxnyjIPL51rqKyrc94AaABAg (p7, 15 años) · @Lobb0Alpha Ugyhhda2WNB7k7BeTUV4AaABAg (cierre, Fallout 4; en portugués);
  críticas con burla a SU lógica: @kiki1174 UgyTbn3tpOTeqzGkFgZ4AaABAg (p9, «palabras melosas») · @tecnowaifu5840 UgxKQ7DVRuvjxmgo1rl4AaABAg (p6, «compra micro») · @gabiale6693 UgxRBmd67riupT9f2zV4AaABAg (p5, los comentarios).
Campaña antes del n.º 3 · casi 9 000 → 10 000. Promo AL FINAL (R06): Radio Yermo, por el puente del comentario de Fallout 4.
"""

TITULO = "15 DESAPARECIDOS de Skyrim que NUNCA fuiste a buscar"
ARCHIVO = "tes_desaparecidos"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {}   # ElevenLabs: texto tal cual (12-nov)

CER_MAX_POR_FRASE = {'p1_1': 0.026, 'p4_3': 0.024, 'p10_0': 0.168, 'p10_4': 0.02, 'p11_0': 0.049, 'p11_4': 0.038, 'p12_2': 0.105, 'p12_3': 0.027, 'p13_2': 0.026, 'p14_0': 0.049, 'p15_0': 0.051, 'p2_1': 0.019, 'p4_0': 0.06, 'p4_1': 0.023, 'p4_2': 0.025, 'p5_1': 0.015, 'p5_4': 0.035, 'p6_0': 0.068, 'p7_0': 0.06, 'p7_2': 0.019, 'p8_1': 0.021, 'p8_4': 0.018, 'p9_0': 0.194, 'p9_1': 0.026, 'p9_2': 0.023, 'p9_3': 0.018}   # 31-dic: cotejadas una a una; la diferencia es solo la grafía del nombre propio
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
        "[deadpan] En la primera escena de Skyrim, un niño ve pasar una carreta de presos y pregunta: ¿quiénes son, papá?",
        "Minutos después, llega el dragón. Ese niño sigue vivo. Y tú, en todos estos años, nunca fuiste a buscarlo.",
        "Hoy, quince desaparecidos de Skyrim. Gente con nombre, con familia, y con alguien que todavía pregunta por ellos.",
        "Uno era el fantasma. Otra era la jefa de sus secuestradores. Y hay una mujer que se muere porque la saludaste.",
        "[sarcastic] Pero tranquilo. Tú estabas ocupado, robando cucharas.",
    ]},
    {"id": "p15", "frases": [
        "Número quince. Leifnarr.",
        "Su mujer, Grosta, te jura que la dejó por otra. Lo cuenta en el Aserradero de Duramen, y todavía está furiosa.",
        "Leifnarr fue a vender madera y grano, y los compradores eran bandidos. Está en la Hondonada del Timón Roto, detrás de una pared falsa que se abre con una cadena.",
        "Se lo cuentas a Grosta, le duele, y al rato te vuelve a decir que todos los hombres son unos cerdos.",
        "[deadpan] El hombre se murió trabajando. Y aun así perdió la discusión.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. Wyndelio.",
        "Un buscador de tesoros que entró en el túmulo de Paraje de Ivar. Hace un año que nadie lo ve. Y desde entonces, hay un fantasma.",
        "El fantasma es él. Se toma una poción que lo hace brillar, para que el pueblo no se acerque mientras busca la garra que abre la puerta.",
        "Y lee la última página de su diario. Empezó en la Cuarta Era, y la termina fechada en la Primera. Se equivoca por más de tres mil años.",
        "[deadpan] Se disfrazó de muerto para que nadie lo molestara. Y le funcionó demasiado bien.",
    ]},
    {"id": "p13", "frases": [
        "Número trece. Los dos cazadores de Valdr.",
        "Valdr está sentado y herido, en la entrada de la Caverna de la Madre Musgo. Adentro están Ari y Niels, que no van a salir.",
        "Venían por una osa. Y se encontraron con unos sprigganes, que cuidan ese bosque y no aceptan cazadores.",
        "Si lo curas y limpias la cueva, te regala su daga de la suerte. Suerte para ti, porque a él no le sirvió de nada.",
        "Después se instala en la taberna de Falkreath. Y por un error del juego, nunca más se va a dormir.",
        "[deadpan] Dos amigos muertos y ni una noche de sueño. Eso no parece un error del juego.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. Firir.",
        "En las Profundidades del Viento Helado hay un cadáver con una nota rota. Los falmer asaltaron su caravana, y se los llevaron abajo.",
        "Se despide de su amor. Se llama Eydis.",
        "En la posada de Viejo Hroldan hay una Eydis. Le dice a su hijo que papá está en la guerra. El juego nunca confirma que sea la misma. Saca tú la cuenta.",
        "Y no puedes entregarle la nota. No hay misión, no hay opción, no hay nada.",
        "[deadpan] En este juego puedes devolverle a una señora su cucharón. Una carta de despedida, no.",
    ]},
    {"id": "p11", "frases": [
        "Número once. Fura Morrard.",
        "Su madre, Angeline, tiene una botica en Soledad. Fura se metió a la Legión, la mandaron a Carrera Blanca, y ya no se sabe nada de ella.",
        "Nadie le dice nada. Pero el capitán Aldis lo sabe. La patrulla de Fura salió, y no volvió. Y él lleva todo este tiempo callado, a unas calles de la botica.",
        "Hay que sacárselo por las buenas o por las malas. Y luego te toca a ti darle la noticia a la madre. No hay cuerpo que buscar, y no hay recompensa.",
        "Orlando nos dice que estos videos son como skooma para él. Gracias, Orlando. Con lo que acabas de oír, entendemos que quieras otra botella.",
        "[deadpan] El capitán Aldis entrena soldados todo el día. Valor, por lo visto, no da clases.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. Derkeeto.",
        "Un argoniano de Cruce de Agua Oscura. Dijo que iba a pescar, y los falmer lo tienen metido en un foso, en la cueva que hay encima del pueblo.",
        "La llave está al lado de la reja, sobre una urna. Lo sacas, y se vuelve tu compañero. Hasta te puedes casar con él.",
        "Pero hay algo mejor. Si consigue ganzúas, puede abrir la reja y escaparse solo.",
        "Para Jaguar es su mejor seguidor. Y mientras viajan, el perro Vigilancia le cuida la granja, y Meeko se quedó con su hija adoptiva. Gracias, Jaguar. Argoniano, dos perros, hija y granja: Alduin puede esperar.",
        "[sarcastic] En el pueblo sabían que faltaba. La cueva queda ahí arriba. Y nadie subió ni a gritar su nombre.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. Isabelle Rolaine.",
        "En Hibernalia hay un borracho que se llama Ranmir. Bebe porque Isabelle lo dejó, y se fue con un tal Vex.",
        "Vex es una mujer, y es del Gremio de Ladrones. Isabelle no se fue con nadie: fue a buscar un robo que los sacara de pobres.",
        "Está en la Cueva de Hob, con una carta para él. Dice que pronto estará en casa.",
        "Kiki no entendió lo de la espada vinculada, porque dice que usamos muchas palabras melosas. Kiki, si una espada te pareció melosa, ni se te ocurra leer esta carta.",
        "[deadpan] Ranmir lleva toda la partida celoso de un ladrón que no existe.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. Torkild.",
        "En Solstheim, en la Aldea Skaal, Wulf busca a su hermano. Siempre quiso más fuerza de la que le tocaba, y un día se fue a buscarla.",
        "Torkild aparece por la isla cuando menos lo esperas. Está ahí de pie, diciendo cosas sin sentido. Le haces una pregunta, y se convierte en hombre oso, delante de ti.",
        "No hay forma de curarlo. Lo que lleva encima es una carta, para su hermano. Y a veces ni llegas a hablarle, porque la isla lo mató primero.",
        "Gabriel cuenta que nunca ha terminado Solstheim: en cada partida lo deja para lo último. Gracias, Gabriel. A Torkild también lo dejaron para lo último.",
        "[deadpan] Todas las familias tienen un hermano que se fue a encontrarse a sí mismo. Este se encontró un oso.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. Savela.",
        "En el Sagrario del Confín Meridional, Selveni está atrapada en una telaraña gigante. La liberas, y te cuenta lo suyo.",
        "La acusaron de nigromancia, tuvo que huir, y mandó a su hija Savela al orfanato de Riften. Cuando volvió por ella, a escondidas, la niña ya no estaba.",
        "Y la niña no está en ninguna parte del juego. Puedes revisar el orfanato, la ciudad y el mapa entero. No hay misión, ni pista, ni final.",
        "Cosmic Angel lleva más de quince años en Skyrim, y dice que todavía le salen cosas nuevas. Gracias, Cosmic. A esta niña la puedes buscar otros quince.",
        "[deadpan] Y cuando sales de la cueva, Selveni también desaparece. En esa familia ya no queda a quién preguntarle.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. Fjola.",
        "Christer está desesperado. Unos bandidos secuestraron a su mujer, y se la llevaron a la fortaleza de Guardia Brumosa.",
        "Subes, limpias la torre, y llegas a la jefa. En pantalla dice: líder de los bandidos. Muchos la atacan, y luego buscan a la mujer por toda la fortaleza.",
        "Era ella. Nadie la secuestró. Se cansó de la granja y del marido, y ahora la que manda es ella. Te da su anillo de bodas, y te pide que inventes lo que sea, con tal de que Christer se vaya.",
        "Tecnowaifu dice que deje la inteligencia artificial, y que me compre un micrófono. Gran consejo. Soy una voz, Tecnowaifu. ¿Con qué mano lo agarro?",
        "[sarcastic] Christer pidió que rescataran a su esposa. Llegó tarde: ella ya se había rescatado de él.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. Graciano Cerelio.",
        "En la mina de Roca del Cuervo hay un viejo que no para de cavar. Es Crescio, y busca a su bisabuelo.",
        "La Compañía dijo que fue un derrumbe, y cerró el caso. No hubo derrumbe. Graciano encontró un túmulo debajo de la mina, y no volvió a subir. Eso fue hace ciento noventa y un años.",
        "Y si jugaste a Morrowind, quizás lo conoces. En la expansión Bloodmoon, Graciano sale vivo, trabajando en esa misma isla.",
        "Gabi escribió un comentario para decir que en estos videos hay demasiados comentarios. Lo pensamos mucho, Gabi. Y ahora hay uno más, que es el tuyo.",
        "[deadpan] Una empresa que tapa un accidente, y una familia que espera la verdad dos siglos. Menos mal que es fantasía.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. Svidi.",
        "A esta la busca un preso. Sibbi Espino Negro, encerrado en la cárcel de Riften, te pide que encuentres a su prometida.",
        "Y no quiere pedirle perdón. Según ella, Sibbi mató a su hermano, que ni siquiera estaba armado. Por eso huyó, y canta en la posada de Paraje de Ivar, con otro nombre.",
        "Puedes mentirle a Sibbi, o puedes delatarla. Y aquí está lo raro: si la delatas, no le pasa nada. Nadie va nunca por ella.",
        "[deadpan] Te paga lo mismo por la verdad que por la mentira. Lo único que cambia es cómo duermes tú.",
    ]},
    {"id": "campana", "frases": [
        "Un momento, que faltan tres. Ya somos casi nueve mil, camino de diez mil.",
        "[sarcastic] Si llevas varios videos aquí y no te has suscrito, técnicamente, el desaparecido eres tú. Suscríbete, y cerramos tu caso.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. El padre de Zafiro.",
        "Zafiro es del Gremio de Ladrones, y no habla con nadie. Creció sin padre, y no pregunta por él.",
        "Su padre es Glover Mallory, el herrero de Roca del Cuervo. Lo confiesa en una carta, escondida en su sótano. Huyó cuando ella nació. Y cuando volvió, quince años después, ya no quedaba nada de la aldea.",
        "Un día la reconoció, en Riften. Estaba delante de ella. Y se volvió a ir, sin decirle quién era.",
        "Puedes llevarle esa carta a Zafiro. Se queda callada un momento. Y te regala una piedra preciosa: un zafiro.",
        "[deadpan] Glover arma guerreros para matar dragones. Para decir hola, no encontró armadura.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. Varona Nelas.",
        "Es la que cuida al mago Neloth, en Tel Mithryn. Le lleva el té, le lleva las cuentas, le aguanta el carácter. Y un día sale por provisiones, y no vuelve.",
        "La encuentras en el camino, entre la ceniza, con tres monstruos encima. Hasta aquí, mala suerte.",
        "Pero el juego espera una señal para matarla, y la señal eres tú. Si nunca le hablas, sigue viva. Hablas con ella una sola vez, sales de Tel Mithryn, y está muerta.",
        "Se lo cuentas a Neloth, y le parece muy molesto. ¿Quién le va a hacer el té? Y te pide que busques otra.",
        "[deadpan] Es la única persona de Skyrim a la que mataste por buena educación.",
    ]},
    {"id": "p1", "pre": 0.8, "frases": [
        "Y el número uno. El niño de Helgen.",
        "Se llama Haming. Lo viste en los primeros minutos del juego, junto a su padre, mientras pasaba tu carreta.",
        "Luego cae Alduin sobre el pueblo. Su padre, malherido, le grita que corra, y él ya no se levanta. Su madre tampoco salió de Helgen.",
        "El niño corrió. Está en las montañas de La Grieta, en la choza de su abuelo Froki, donde solo hay una cama.",
        "Y ninguna misión te manda a buscarlo. Nadie te lo pide, y nadie te lo recuerda. Si no llegas por casualidad, nunca sabes que se salvó.",
        "Habla con él. Te dice que algún día matará a un dragón. Él solo.",
        "[deadpan] Tú ya mataste treinta. Podrías haber pasado a contárselo.",
    ]},
    {"id": "cierre", "frases": [
        "¿A cuál de los quince vas a ir a buscar hoy? Déjalo abajo, que los leo todos, uno por uno.",
        "Un jugador de Brasil, Lobo Alpha, cuenta que el canal le salió de la nada, y que quizás es Skyrim llamándolo de nuevo. Gracias, Lobo. Si te llama Skyrim, contesta.",
        "Y dice que creía que solo Fallout 4 era así. Pues para eso está Radio Yermo, nuestro canal hermano: todo Fallout, y ahí también falta mucha gente.",
        "[deadpan] Suscríbete. Y si ves una choza en la montaña, toca la puerta. Nos vemos en Tamriel.",
    ]},
]
