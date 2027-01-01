# -*- coding: utf-8 -*-
"""GUION — «20 OBJETOS de Skyrim que NUNCA debes vender» (Crónicas de Tamriel, escrito el 1-ene-2027; ATEMPORAL, R61; 20-22 min, R91).
Datos y lo que NO se puede afirmar: dossier.md (archivos del juego + Fandom). La voz NO cita fuentes (R22). Cifras = VALOR BASE. Voz: Profeta, UNA toma (cuenta 4).
COMENTARIOS (29-dic a 1-ene; `fab.py yt repetidos tes_nunca_vender`). Tarjetas DENTRO del punto, ninguna antes del min 3:
  gracias: @PequenoCuento UgyvnvCSTUH4TKyxEQx4AaABAg (p14, la casa de Ysolda) · @yohualfey9085 UgyiBQlahmfVKRqRyuZ4AaABAg (p11, la mariposa) · @hectorgamer2130 UgxRANSqwdRh2B7DqYF4AaABAg (p5, armaduras)
  · @elgatitodelfinal UgzxOlg0ZCBCSVpS9zB4AaABAg (p1, archimago) · @maximilianoroldan3654 Ugz9jjzPiYrOBGadDRJ4AaABAg (cierre, Radio Yermo);
  críticas con burla a SU lógica: @MafiaxXx94 Ugy3BYI9IporpXc5HBx4AaABAg (p15, «sigilo + flecha») · @juliet.guzman UgylCLwJ0kvp0z7yM3J4AaABAg (p10, «nadie me dice») · @alesan251 UgxnTqiHMaXMsWdxzXx4AaABAg (p8, la voz).
Campaña antes del n.º 3 · más de 9 000 → 10 000. Promo AL FINAL (R06): Radio Yermo, por el puente de Maximiliano.
"""

TITULO = "20 OBJETOS de Skyrim que NUNCA debes vender"
ARCHIVO = "tes_nunca_vender"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {}   # ElevenLabs: texto tal cual (12-nov)

# 1-ene: oídas por transcripción; solo cambian nombres propios (Paarthurnax, Jorrvaskr, Crescio, Fethis…) y cifras en número
CER_MAX_POR_FRASE = {"p17_1": 0.05, "p16_3": 0.05, "p14_6": 0.05, "p13_1": 0.05, "p13_3": 0.05, "p9_5": 0.05, "p8_5": 0.05, "p7_0": 0.05, "p7_1": 0.05, "p7_4": 0.05, "p6_1": 0.05, "p6_2": 0.05, "p6_3": 0.05, "p6_4": 0.05, "p6_6": 0.05, "p3_0": 0.09, "p3_2": 0.05, "p3_3": 0.05, "p2_2": 0.05, "p2_3": 0.05, "p2_4": 0.05, "p2_5": 0.05, "p1_3": 0.05, "p11_5": 0.05}
GAP_MAX_POR_FRASE = {"p11_5": 0.8}
TAIL_MAX_POR_FRASE = {"p5_3": 1.1, "p9_5": 1.1, "p3_3": 1.1, "p1_3": 1.1}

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
        "[deadpan] Vuelves de una mazmorra cargado, abres la tienda, y vendes todo lo que no conoces. Todos lo hacemos.",
        "Ese día vendiste la llave de un portal, el veneno de un emperador, y un disfraz para colarte en la casa de tus enemigos.",
        "Hoy, veinte objetos de Skyrim que nunca debes vender. Y la persona que los estaba esperando.",
        "[sarcastic] Hay uno que vale cero monedas. Y recuperarlo te cuesta cuatro mil.",
    ]},
    {"id": "p20", "frases": [
        "Número veinte. La escoba.",
        "Vale una moneda, y está tirada en casi doscientos sitios de Skyrim. Nadie la mira dos veces.",
        "Debajo del Colegio de Hibernalia, en El Podridero, hay una fragua que no trabaja el metal. Trabaja lo que le dejes en la caja de ofrendas.",
        "Una escoba, una gema de alma superior, un lingote de oricalco y sales de vacío. Y te entrega un bastón que invoca a un atronach de la tormenta.",
        "Con otros ingredientes, la misma escoba te da el bastón de las llamas, o el de la escarcha.",
        "[deadpan] Tú la vendiste por una moneda. Y ni siquiera barriste.",
    ]},
    {"id": "p19", "frases": [
        "Número diecinueve. El libro estropeado.",
        "Está quemado, no se puede leer, y lo dejas tirado en todas las cuevas. Hay casi dos mil.",
        "Esa misma fragua los convierte en hechizos. Libro estropeado, sales de fuego, lengua de dragón y piel de oso: sale el tomo para invocar a un atronach de las llamas.",
        "Con sal, una gema de alma, y el tórax de una luciérnaga, sale el de trampa de almas.",
        "Y todo esto pasa debajo de la biblioteca de Urag, el orco que te advierte que no trates mal a ninguno de sus libros.",
        "[deadpan] Abajo los están echando al fuego. Pero tú no hagas ruido, que es una biblioteca.",
    ]},
    {"id": "p18", "frases": [
        "Número dieciocho. Las pieles de oso.",
        "Temba tiene un aserradero en Paraje de Ivar, y está en guerra con todos los osos del país. Arañan los árboles, le arruinan la madera, y ella quiere diez pieles.",
        "Sirven las de oso, las de oso de cueva y las de oso polar, todas revueltas. Hasta las puedes comprar.",
        "Pero llévale diez justas. Si traes quince, se queda con las quince, y te da las gracias por diez.",
        "A cambio te da un arma encantada. Y si ya la habías ayudado antes, hasta te puedes casar con ella.",
        "[sarcastic] Jura que, si algo más le sale mal, le prende fuego al aserradero. Felicidades a los novios.",
    ]},
    {"id": "p17", "frases": [
        "Número diecisiete. El pico mellado.",
        "En lo más alto de La Garganta del Mundo, más arriba que los Barbas Grises, y más arriba que Paarthurnax, hay un pico clavado en la piedra.",
        "Parece uno cualquiera, de minero. Y es el único que hay.",
        "Te sube la herrería cinco puntos, y cada golpe suelta una descarga de rayo. El mercader lo va a poner junto a los otros picos, y en la montaña no hay repuesto.",
        "Es un guiño a Notch, el creador de Minecraft. El juego nunca te lo dice.",
        "[deadpan] Subes siete mil escalones buscando la sabiduría de un dragón. Y arriba hay una herramienta, por si quieres trabajar.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. Los dientes de espectro del hielo.",
        "Marise vende comida en el mercado de Riften, y presume que la suya siempre está fresca, como recién recogida.",
        "Tiene un truco. Muele dientes de espectro del hielo, y los usa de conservante. Te pide cinco, y te da un tomo de hechizo.",
        "Y no hace falta pelear con ningún espectro. Hay tres en los aposentos del archimago, y cuatro en el cuarto de Aela, en Jorrvaskr. Esos cuatro, eso sí, tienen dueña.",
        "En la tienda te dan unas monedas por cada uno, y se acabó.",
        "[deadpan] Medio Riften cena carne con dientes de monstruo. Y nadie ha preguntado por qué cruje.",
    ]},
    {"id": "p15", "frases": [
        "Número quince. El hacha de cazador furtivo.",
        "Vale tan poco que la dejas en el suelo. La descripción dice: tres puntos de daño adicional contra animales.",
        "Lo que nadie revisa es a quién llama animal este juego. El trol es un animal. El mamut también. Y el cauro, y la araña congeladora, y todos los osos.",
        "Hay una en el Campamento de Arroyo Estancado, al norte de Carrera Blanca, junto a la piedra de afilar. Ahí los bandidos descuartizan mamuts.",
        "Y si la llevas a un encantador, aprendes el efecto, y se lo pones a un arma de verdad.",
        "Mafia nos resumió un video entero en una línea: sigilo, flecha, y que nunca te alcancen. Dice que le ahorró a la gente quince minutos. Gracias, Mafia. Con ese método, Skyrim completo cabe en dos palabras: te agachas.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. El colmillo de mamut.",
        "En ese mismo campamento hay ocho. Y antes de venderlos, hay dos personas que preguntan por ellos.",
        "Madesi, el joyero argoniano de Riften, quiere uno para las incrustaciones de sus amuletos. También te pide dos zafiros perfectos y mineral de oro, y te paga con una joya.",
        "Ysolda, en Carrera Blanca, quiere otro, para entrar en el negocio de las caravanas. Te dice que conseguirlo es más fácil decirlo que hacerlo.",
        "Y hay un colmillo dentro de su propia casa. Ha estado ahí todo este tiempo.",
        "Pequeño Cuento dice que Ysolda es chida, porque si se muere te quedas con su casa. Gracias, Pequeño. Con la casa, y con el colmillo. Nos diste miedo.",
        "[deadpan] Ysolda te avisa que tengas cuidado con los mercaderes que dan gato por liebre. Y te lo dice de frente.",
    ]},
    {"id": "p13", "frases": [
        "Número trece. Las sales de fuego.",
        "La fragua de Balimund, en Riften, no vive del carbón. Consume sales de fuego, y él te pide diez para no perder el negocio.",
        "Te advierte que no le traigas otra cosa, porque la fragua reconoce la diferencia.",
        "Hay cincuenta repartidas por el mundo, y los atronachs de las llamas también las sueltan. Se las llevas, te paga, y queda tan agradecido que te puedes casar con él.",
        "Y son las mismas sales que piden las escobas y los libros quemados. El que vende esto, pierde por tres lados.",
        "[sarcastic] Un herrero enamorado, por diez bolsitas de sal. En Riften, eso ya es una historia de amor.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. Los guanteletes de Mano Férrea.",
        "Al este de Carrera Blanca está la Guardia del río Blanco. Hay un bandido vigilando la entrada, y te pregunta: ¿quién está ahí? Rodulf, ¿eres tú?",
        "Es ciego. Se llama Ulfr, y delante tiene un libro con las páginas en blanco. Le dices que sí, que eres Rodulf, y te deja pasar.",
        "Lo pusieron de vigía porque es el tío del jefe.",
        "El jefe es Hajvarr Mano Férrea, y te espera arriba con los guanteletes puestos. Quince por ciento más de daño con armas a dos manos, desde el principio del juego.",
        "Cuando encuentres otros mejores, tampoco los vendas. Se pueden desencantar, y el efecto se lo pones a los nuevos.",
        "[deadpan] Un ciego, de vigía, leyendo un libro en blanco. Y todavía hay quien dice que en Skyrim no hay trabajo para la familia.",
    ]},
    {"id": "p11", "frases": [
        "Número once. Tres hierbas: raíz de nirn, belladama, y campanilla de la muerte.",
        "Las vendes en la primera botica, porque valen casi nada. Y en Riften hay una muchacha que quiere veinte de cada una.",
        "Es Ingun Espino Negro, hija de la mujer más temida de la ciudad. Aprende alquimia en Elixires de Elgrim, y lo que le gusta son los venenos.",
        "Te paga, pero eso es lo de menos. Te da la llave de su cofre de suministros. Tomas lo que quieras, y ella lo repone cada pocos días. Ingredientes gratis, toda la partida.",
        "La que más duele vender es la raíz de nirn. Ella misma te lo dice: una vez que la coges, no vuelve a crecer.",
        "Yohualfey nos confesó que les niega el descanso eterno a los muertos, solo porque ya no le cabe otra mariposa en el inventario. Gracias, Yohualfey. Ingun quiere conocerte.",
        "[deadpan] Si le dices que no la vas a ayudar, solo contesta: qué decepción. Con esa familia, yo empezaría a probar la comida.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. La garra de dragón de coral.",
        "Birna, en Hibernalia, te la vende por cincuenta monedas. Y vale ciento cincuenta. Parece el negocio del año.",
        "Hasta que la quieres vender. Sin elocuencia, los mercaderes pagan la tercera parte. Un tercio de ciento cincuenta son cincuenta. Cruzaste la nieve para quedar igual.",
        "Y acabas de vender una llave. Esa garra abre la puerta del Túmulo de Yngol. Adentro está su yelmo, con treinta por ciento de resistencia al frío.",
        "Juliet nos escribió: a mí nadie me dice qué hacer, o qué no hacer. Tienes razón, Juliet. Entonces véndela. Es una orden.",
        "[deadpan] Birna la llama basura inútil, y te avisa que, si te matan por culpa de eso, no es culpa suya. La vendedora más honrada de Skyrim, y vive de milagro.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. El corazón de daedra.",
        "Vale doscientas cincuenta, y por eso termina en la tienda. Pero lo están esperando tres personas.",
        "Moth, herrero en Markarth, tiene que enfriar en sangre la espada nueva del jarl. Él preferiría usar agua, pero así lo quiere el jarl.",
        "Atub, en la fortaleza orca de Largashbur, lo necesita de inmediato. Le preguntas dónde se consigue uno, y te contesta: en un daedra, por supuesto.",
        "Y el mago Neloth, en Solstheim, porque eso no lo puede cultivar en su jardín. Cruzas el mar, se lo entregas, y te dice que está un poco seco.",
        "Los tres se lo quedan. Y cada pieza de armadura daédrica pide otro. Hay dos en el Templo de la Visita Nocturna, y uno en el laboratorio de Sinderion, allá abajo, en Cañón Negro.",
        "[deadpan] Le arrancas el corazón a un demonio, y el cliente se queja de que no está jugoso.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. El corazón de piedra.",
        "Otro corazón, y otra isla. Este sale de las vetas de Solstheim, con cualquier pico.",
        "Lo gasta un hechizo que invoca a un guardián de ceniza. Y tiene letra pequeña: si lo lanzas sin un corazón de piedra en la bolsa, el guardián aparece igual. Y te ataca a ti.",
        "Le pasó a Talvas, el aprendiz de Neloth. Hay un monstruo suelto en Tel Mithryn, la cocinera se encerró en la cocina, y él solo piensa en que su maestro lo va a matar.",
        "Lo ayudas, y si sabes bastante de conjuración, te enseña el hechizo y te regala un corazón. Vender ese corazón es vender el seguro.",
        "Alesan dice que el contenido está bueno, pero que mi voz suena arrogante y pretenciosa, y que ponga una amistosa. Claro que sí, Alesan, corazón. De piedra, pero corazón.",
        "[deadpan] Neloth usa a su aprendiz de sujeto de pruebas. Al lado de él, yo soy tu abuelita.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. La túnica thalmor con capucha.",
        "Mataste a un thalmor en el camino, le quitaste la ropa, y la vendiste con lo demás. Era un disfraz.",
        "En la Embajada de Thalmor, si la llevas puesta, los guardias te dejan caminar entre ellos. Pero todo depende de tu raza.",
        "Si eres alto elfo, pasas como en tu casa. Si eres elfo oscuro, o elfo del bosque, te descubren a unos dos metros.",
        "Si eres nórdico, imperial, bretón o guardia rojo, a unos cuatro. Y si eres orco, khajiita o argoniano, no se lo cree nadie.",
        "Hay que caminar, no correr. Sin armas, sin hechizos, y sin joyas. Y como a la fiesta no entras con tus cosas, la túnica se la tienes que dar antes a Malborn.",
        "Adentro hay otras dos, es verdad. Pero las traen puestas, y nadie se las quita para prestártelas.",
        "[deadpan] Un lagarto de dos metros, con capucha y cola. Y tú, ofendido porque te miraron raro.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. El antiguo pico nórdico.",
        "En Roca del Cuervo, Glover Mallory está furioso, porque su vecino Crescio le volvió a quitar el pico.",
        "Vas con Crescio, y te dice que seguro Glover se lo robó a los skaal. Vuelves con Glover, y te explica que no lo robó. Que lo cambió, por algunos artículos.",
        "Se lo devuelves, y te lo regala. Vale quinientas, así que muchos lo venden esa misma tarde.",
        "Y es el pico que saca el stalhrim, el hielo encantado de Solstheim. Sin él, todas las vetas de la isla son decoración. En la aldea Skaal venden otro, pero ese ya lo pagas tú.",
        "Ahora, lo que casi nadie junta: golpea la veta con el pico en la mano, y usa el grito Furia elemental. También acelera el trabajo.",
        "[deadpan] Crescio manda decir que ojalá se le caiga en el pie. Dos viejos peleados por un pico que ninguno compró.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. El hueso y la escama de dragón.",
        "El hueso vale quinientas, y la escama, doscientas cincuenta. Pesan muchísimo, así que los vendes todos para poder caminar.",
        "Guarda uno de cada. En el Templo del Refugio Celestial, después de reclutar a tres Cuchillas, y de la primera caza, Esbern te pide justo eso.",
        "Con ellos te prepara una poción. Y no cura nada. Te la tomas una sola vez, y para siempre recibes veinticinco por ciento menos de daño de los dragones, cuerpo a cuerpo. Del aliento no te salva.",
        "Y aquí viene el segundo error. La poción vale doscientas cincuenta, no dice nada espectacular, y hay quien también la vende.",
        "Héctor nos reclamó que por qué no le salió antes el video de las armaduras, que ya había perdido varias. Perdón, Héctor. Esta vez llegamos a tiempo: suelta ese hueso.",
        "[deadpan] Una poción de dragón molido, preparada por un viejo que vivía en una alcantarilla. Hasta el fondo.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. Los modelos de perfección.",
        "En el Valle Olvidado hay gigantes de escarcha que cargan unas gemas enormes. Amatista, rubí, zafiro, esmeralda y diamante. Solo el diamante vale dos mil.",
        "Parecen joyas caras, y son llaves.",
        "Hay un estrado donde las colocas, y cada una abre un portal distinto. El zafiro te lleva a una bóveda con tres cofres.",
        "La esmeralda, a un mirador escondido, con otro cofre, y un libro que se llama, literalmente, Libro desconocido.",
        "Y el diamante abre una zona cerrada de la Grieta Glacial. O sea que el más caro, el que más ganas da de vender, también es una puerta.",
        "[deadpan] Gelebor juró proteger ese valle hasta el día de su muerte. Y tú vendiste las llaves, porque brillaban.",
    ]},
    {"id": "campana", "frases": [
        "Un momento, que faltan tres. Ya pasamos de nueve mil, camino de diez mil.",
        "[sarcastic] Suscribirte vale cero monedas, no pesa, y es lo único de este video que no le puedes vender a Belethor. Hazlo ahora, que después se te olvida.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. La raíz de jarrin.",
        "Vale diez monedas. Y hace doscientos puntos de daño.",
        "Te la da Astrid, de la Hermandad Oscura, para el guiso del emperador. Solo crece en la isla de Stros M'Kai, y te da una. Ella misma te avisa que no se te ocurra probarla.",
        "La cocinera, Gianna, sospecha poquísimo. Le dices que le eche una moneda de oro al guiso, y le parece delicioso. Le dices que polvo de vampiro, y resulta que tiene un poco a mano.",
        "Ahora, lo que casi nadie prueba. No eches la raíz. La misión sigue igual. Y tú te quedas con ella.",
        "Mezclada con otros venenos, el daño se dispara, y la untas en el arma que más te guste. O la confundes con una hierba cualquiera, y se la dejas a un boticario por unas monedas.",
        "[deadpan] El veneno de un emperador, en el estante de las especias, junto al ajo. Alguien lo va a comprar para la sopa.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. El colgante del Imperio Oriental.",
        "En Solstheim hay treinta y tres cajas fuertes, y en cada una, un colgante viejo. Vale veinticinco. Parece chatarra, y se va a la tienda con la chatarra.",
        "Fethis Alor, un comerciante de Roca del Cuervo, te paga quinientas por cada uno. Ya no los hacen, y él tiene un comprador.",
        "Treinta y tres, por quinientas. Dieciséis mil quinientas monedas, en baratijas.",
        "Hay dos en la mina, uno en El Baluarte, otro en la mansión de Morvayn, y otro en casa del herrero.",
        "Y hay uno en la casa del propio Fethis. Se lo sacas de su caja, sales a la calle, se lo ofreces, y te da quinientas monedas por su colgante.",
        "[deadpan] Y todavía te felicita: dice que eres bastante útil, para ser alguien que no es de aquí.",
    ]},
    {"id": "p1", "pre": 0.8, "frases": [
        "Y el número uno. El Pergamino antiguo.",
        "Ya contamos que vale cero, y que Urag, el bibliotecario, te da dos mil por él. Lo que no contamos es la humillación que viene después.",
        "Se lo ofreces, y cree que es una broma de Enthir. Luego lo ve, te paga, y te promete que te recordarán durante generaciones.",
        "Y un día empiezas Dawnguard, y lo necesitas otra vez. Vuelves a la biblioteca, y te recibe así: por fin has entrado en razón, ¿eh?",
        "Te pide cuatro mil. Te quejas, y te contesta que, si no te gusta, compres tus Pergaminos antiguos en otra parte.",
        "Si lo convences, baja a tres mil. Y si eres el archimago, es decir, su jefe, le puedes ordenar que sean dos mil. Acepta, y se queja de que así no hay negocio que aguante.",
        "Piénsalo. Eres la máxima autoridad del Colegio, el edificio es tuyo, y lo mejor que consigues es quedar a mano.",
        "El Gato Andino nos escribió desde la cordillera, y firma como archimago de los Andes. Un abrazo, Gato. A ti también te cobra dos mil.",
        "[deadpan] Ha sido un placer hacer negocios contigo, te dice al final. Y por una vez, un mercader dice la verdad.",
    ]},
    {"id": "cierre", "frases": [
        "¿Cuál de los veinte ya vendiste? Pon el número abajo. Los leo todos, y prometo reírme poco.",
        "Maximiliano se acaba de suscribir, y pregunta si soy pariente de Radio Yermo, porque la voz es muy parecida. Gracias, Maximiliano. Somos familia. A él le tocó la bomba.",
        "Es nuestro canal hermano, todo Fallout, y ahí también venden cosas que no deberían.",
        "[deadpan] Suscríbete. Y la próxima vez que Belethor te sonría, cierra la bolsa. Nos vemos en Tamriel.",
    ]},
]
