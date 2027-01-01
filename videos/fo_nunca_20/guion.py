# -*- coding: utf-8 -*-
"""GUION — «20 cosas que NUNCA debes hacer en Fallout» (Radio Yermo; estreno mié 6-ene-2027 12:05 CDMX; escrito el 1-ene; dirige Tlacuache). ATEMPORAL (R61), 20-25 min (R91).
Datos, citas y lo que NO se puede afirmar: dossier.md. La voz NO cita fuentes (R22). New Vegas = texto oficial en español; Fallout 3 y 4 = traducción nuestra, contada (sin rótulo de cita en pantalla).
Omitido a propósito: cómo murió Rachel · lo de la madre de Sydney · la adicción de Ricky · los crímenes de Cocinillas · de qué murió Allen Marks.
COMENTARIOS (27 a 30-dic; `fab.py yt repetidos fo_nunca_20`): @adrianwagner2819 UgzdBk4hnqJouQkJxet4AaABAg p17 · @Gaspar22-A UgwoV-xERVPbzScV2ph4AaABAg p15 ·
  @D4NN1V UgyomT8mFMvdQE7S7ch4AaABAg p8 · @Quema_Ruedas Ugyfkl7SDKQk9vART-p4AaABAg p6 · @thor_add Ugx_OTnNCgsV7vfmcI54AaABAg (CRÍTICA) subs ·
  @angelmorales9529 UgxXe7DXQ4RB_rKDeK54AaABAg (CRÍTICA) p1 · @rottenhernandez Ugx4JG-SFOgj7MpdWrd4AaABAg cierre · @MiguelGonzalez-117 UgxCgr6OPgYg07MMjXV4AaABAg cierre.
Suscripción dentro de un comentario, sin estadística. Promo de canal propio AL FINAL (R06): Tamriel. Ninguna frase manda ESCUCHAR nada.
"""

TITULO = "20 cosas que NUNCA debes hacer en Fallout"
ARCHIVO = "fo_nunca_20"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {}
CER_MAX_POR_FRASE = {'p10_1': 0.03, 'p11_2': 0.02, 'p12_1': 0.02, 'p12_5': 0.02, 'p14_4': 0.03, 'p15_0': 0.08, 'p15_2': 0.02, 'p18_1': 0.04, 'p20_3': 0.05, 'p2_1': 0.02, 'p3_1': 0.02, 'p7_4': 0.07, 'p8_4': 0.03, 'p2_5': 0.014}   # 1-ene: cotejadas una por una: solo nombres (Mobius, Simms, Rhonda, Marks, Tenpenny, Dhatri, Olney, Danniv) y cifras
TAIL_MAX_POR_FRASE = {'intro_2': 1.3, 'p12_1': 1.3, 'p12_4': 1.3, 'p14_3': 1.3, 'p19_1': 1.3, 'p1_2': 1.3, 'p20_1': 1.3, 'p3_2': 1.3, 'p8_3': 1.3, 'subs_0': 1.3}   # 1-ene: texto completo y los últimos 60 ms a -59 dB o menos: no están cortadas

MEZCLA = dict(fx_bajo_voz=(9.0, 140.0))   # SFX y sonido de los clips ~9 dB debajo del Locutor y sin graves (regla del 2-dic)

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={},
    yt=dict(sufijo="Fallout", min_s=40, max_min=240, alto=1080,
            evitar_canales=["AdayCanarioWTF", "chrom3rat", "Lone Wolfhound", "Len Gamer Wolf",
                            # 17-dic §R71 revisión de medios: webcam (ValuedPrism6, tommunist), logo/marca de agua (Video Mash, DanQ8000, Jonlaw, Mavros100),
                            # «LIKE AND SUBSCRIBE» (ThatGuyNitty), meme de Breaking Bad (Orange Squeasy), noticiero real (Inside Edition), mods (kylemarshiku, InfiniteGamerOdyssey)
                            "ValuedPrism6", "tommunist", "Video Mash", "DanQ8000", "Jonlaw", "Mavros100", "ThatGuyNitty", "Orange Squeasy",
                            "Inside Edition", "kylemarshiku", "InfiniteGamerOdyssey",
                            # 17-dic, 2.ª vuelta: tarjetas/flechas de guía (Caedo, SimplyVaulted, Delikuzz), marca de agua (GameWalk Tutor, LegacyHorizon, Pitchingace88),
                            # chat de directo (Professor Chops), película real (MagicHead0108), video real de paracaidismo (Jeff Bowron)
                            "Caedo", "SimplyVaulted", "Delikuzz", "GameWalk Tutor", "LegacyHorizon", "Pitchingace88", "Professor Chops",
                            "MagicHead0108", "Jeff Bowron (BowronMusic)", "Fallout Myth", "TheRealTDT",
                            # 20-dic (fo_armas_nunca, revisión de medios): rótulos de arma (snyplays), Fallout 1/2 mezclado (TriangleCity), BANDICAM
                            # (RighteousGhostWords), marca de agua (Cluttis GWC, DSPGaming, MrReign, IGN, Locations Confirmed/wevideo), código de tiempo
                            # (MG32Gaming), contadores/rótulos editados (Trapped In Fallout, Albert's Treasure Trove), mods (GreySky, DRGNOX),
                            # globo de cómic (Skooled Zone), pantallas de carga y menús (COPOTUS), franjas (PC-Gamebox)
                            "snyplays", "TriangleCity", "RighteousGhostWords", "Cluttis", "DSPGaming", "MrReign", "IGN", "Locations Confirmed",
                            "MG32Gaming", "Albert's Treasure Trove", "GreySky", "DRGNOX", "Skooled Zone", "COPOTUS",
                            "PC-Gamebox: Hier sprechen nur die Spiele",
                            # 20-dic, 2.ª vuelta: webcam (Ron), marca de agua (Gaming with Gman, Master of Conquest), mods (My Two Pence = Simpson,
                            # marquisor, Gopher = TTW), «X2 SPEED» (Nerbit), meme pegado (TeaBeca), subtítulos editados (mikeburnfire)
                            "Ron", "Gaming with Gman", "Master of Conquest", "My Two Pence", "marquisor", "Gopher", "Nerbit", "TeaBeca", "mikeburnfire", "Carmine Arcopinto", "ShySloth", "Found And Explained"],   # 20-dic: rótulo «Fallout 4 (2015)» en todo el clip   # Fallout Myth: tramos largos de la tabla de perks; TheRealTDT: marca de agua
            # 28-dic: Trapped In Fallout se quita del veto AQUÍ: 3n9sdaGZHIo (University Point) mirado en los 14 tramos usados = gameplay limpio, sin rótulos
            evitar_videos=["8YZHXfjnsXU", "HwSoFx2BHyM", "U9cpY89kLbs", "BPcyGwFfXO0", "h5zqBJI_5fg",   # 20-dic: 8YZH = rótulo por arma + crash de Windows; HwSo = subtítulos encima
                           "3Vdh21zrlDA", "ftRIp7ouPxg", "uMYd0QScrJ8", "7iDoVXGRweg", "gKOLoA_KZpU", "lDAxWegFQ_8",
                           "3S0r0PUo3uk", "-4TBRisM-D8", "rvozGK0Ko0s", "m51j9Byx_nI", "OnuM9c8iG4s", "elg-uRKlQXQ", "JQki7SY1ttA",
                           "Wl5oUzya-iM", "5qFFvJ1hHQQ", "tdeuqmatxWA", "vxkWD656jek", "J3kkLcWzE8o",
                           "7vmSCH6V6wo", "unV3EaTXltY", "t7Lc4xkXmtk", "yJq_ZhpU17o", "7Z37wYOqErc"]),   # 15-dic: Safari de Plik (no Point Lookout) · diapositivas de Dead Money · lore de Red Rock   # 15-dic §R71: webcam, mods, texto, letras, otro juego   # webcam fija · Tale of Two Wastelands · mods
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Fallout NV / 3 / 4 y sus DLC (armar_musica_ost.py)

ESCENAS = [
    # GANCHO (sin Atlas): la silla de Dean; su nombre se guarda para el n.º 1
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] Te sientas en una silla. La silla es una bomba. El hombre que la puso te quiere chantajear, tú le ganas la discusión, y el juego hasta te da experiencia.",
        "Horas después, ese hombre todavía se acuerda. [short pause] Y uno de los dos no sale del teatro.",
        "Esto es Radio Yermo. En Fallout hay errores que parecen buena idea. Estos son veinte, del tres, de New Vegas y del cuatro. El de la silla es el número uno.",
    ]},
    # ATLAS: Max apunta en Freeside; la cámara sube, pasa por HELIOS One y el rayo cae sobre el Mojave
    {"id": "p20", "frases": [
        "Número veinte. Reírte del niño de la pistola.",
        "En Freeside, un niño llamado Max corretea a una niña, Stacey, y le dispara con una pistola de juguete. Te la presume: la mejor pistola de toda la galaxia. Pagó un millón de chapas por ella. Y ni siquiera era nueva.",
        "Te la vende en mil chapas. O regateas, y te la deja en veinte. Él le echa la culpa a Stacey, porque hace como si no le hubiera dado.",
        "No es de juguete. Es el apuntador de un arma que está en órbita. Primero hay que ir a la planta solar, HELIOS One, y mandar toda la energía a un sistema que se llama Arquímedes dos.",
        "Después apuntas, y baja un láser del cielo. Una vez al día.",
        "[deadpan] Max lleva toda la partida disparándole a esa niña con un arma orbital. Y Stacey sigue viva porque nadie había conectado la luz.",
    ]},
    {"id": "p19", "frases": [
        "Número diecinueve. Dispararle al guardia de la Declaración.",
        "Fallout tres. Un coleccionista de Rivet City, Abraham Washington, te manda por la Declaración de Independencia. La original. Está en un búnker, debajo de los Archivos Nacionales, y la cuida un robot muy educado.",
        "El robot no sabe que es robot. Cree que es Button Gwinnett, uno de los hombres que firmaron el papel. Si le disparas, despiertan los demás.",
        "Pero le puedes decir que tú eres Thomas Jefferson. [short pause] Y se lo cree. Dice que es un honor, señor, y te la entrega.",
        "Y hay algo mejor. Si le traes tinta de una biblioteca, él mismo te hace una copia falsa. Se la llevas al coleccionista, y te paga lo mismo: cuatrocientas chapas.",
        "[deadpan] El documento más importante del país está a salvo. Lo cuida el único que todavía cree que la guerra era contra Inglaterra.",
    ]},
    # ATLAS: McCarran al centro y tres retratos alrededor; cada uno vuelve como recibo: 250, 250, 50
    {"id": "p18", "frases": [
        "Número dieciocho. Presumir puntería.",
        "New Vegas. En el campamento McCarran, el comandante Dhatri le puso precio a tres jefes de los Maníacos: Violet, el conductor Nephi, y Cocinillas. Y quiere pruebas. Las cabezas.",
        "Te lo advierte muy claro. Nada de pegar tiros en la cabeza. Para ir sobre seguro, apúntales al pecho.",
        "Pero tú traes mira telescópica, y llevas horas practicando. Le das entre los ojos, y regresas orgulloso. ¿Este es Cocinillas?, pregunta el comandante. Le has dejado la cara hecha un cuadro.",
        "Cabeza reconocible, doscientas cincuenta chapas. Cabeza destrozada, cincuenta. Y si aceptas la ayuda de los francotiradores de la República, cuidado, que ellos también suelen apuntar arriba.",
        "[deadpan] Es el único trabajo del Mojave donde te descuentan por hacerlo demasiado bien.",
    ]},
    {"id": "p17", "frases": [
        "Número diecisiete. Darle confianza al locutor. Este me toca de cerca.",
        "Fallout cuatro. En la radio de Diamond City trabaja Travis, que tartamudea, se disculpa, y le tiene miedo a todo. Un día le habla a la Hermandad del Acero, al aire: si me están escuchando, seguro que son muy amables. Por favor, no me maten.",
        "El cantinero te propone ayudarlo. Una pelea arreglada, una cita, un rescate. Y funciona. Travis vuelve al micrófono con voz de galán, para siempre.",
        "Él está contento. Pero el muchacho nervioso que te acompañaba en el camino no regresa. Y si Travis se te muere, lo releva un niño que vendía agua.",
        "Adrian escribió que me tienen que contratar de locutor para el Fallout cinco. Adrian, muchas gracias. Depende de cuánto le paguen a Travis.",
        "[deadpan] Y que conste que a mí nadie me ha conseguido una cita.",
    ]},
    # ATLAS: la caravana baja de Paso Norte a Zion y la emboscan en la entrada; segunda pasada: Ricky se queda atrás, vivo
    {"id": "p16", "frases": [
        "Número dieciséis. Ser amable con Ricky.",
        "New Vegas. Una caravana va a salir hacia el cañón de Zion, y busca gente. Ahí está Ricky, presumiendo que se crio en un refugio. Trae el traje azul. Trae el PipBoy en el brazo.",
        "Le preguntas en cuál, y no le salen las cuentas. Se defiende: nunca dije que se me dieran bien los números. El traje y el aparato eran de un muerto.",
        "Lo puedes dejar en paz, y que vaya. O lo desenmascaras, y se queda sin trabajo. Se va furioso, y te desea que disfrutes llevando a la expedición a una emboscada segura.",
        "[short pause] Y tenía razón. En la entrada de Zion, los Patas Blancas matan a la caravana completa. Si Ricky va, él también cae. Y todavía te reclama: ¿por qué me contrataste?",
        "[deadpan] La peor vergüenza de su vida fue lo más amable que alguien hizo por él.",
    ]},
    {"id": "p15", "frases": [
        "Número quince. Cobrarle por cabeza al señor Crowley.",
        "Fallout tres. En Underworld, la ciudad de los necrófagos, el señor Crowley te da cuatro nombres. Dice que odian a los suyos, y paga cien chapas por cada tiro en la cabeza.",
        "Tú piensas: por fin, una buena causa. [short pause] De los cuatro, solo uno los odia. Tenpenny, el de la torre. Los otros tres tienen una llave cada uno. Y Crowley lo que quiere son las llaves.",
        "Abren un fuerte donde quedó guardada una servoarmadura de antes de la guerra. Y se consiguen hablando. Uno de esos tres se llama Dave. Acuérdate de Dave, que al rato vuelve.",
        "Gaspar nos saluda desde Rivet City, y nos cuenta que él metió a Roy Phillips a la torre de Tenpenny, por las buenas. Y que a los pocos días ya no quedaba ni un vecino. Gaspar, tú presentas a Crowley con alguien, y nos quedamos sin mapa.",
        "[deadpan] Mataste a tres inocentes, cobraste trescientas chapas, y encima le saliste más barato que un cerrajero.",
    ]},
    # ATLAS: la sede de Sunset Sarsaparilla se abre como casa de muñecas: Festus, el pasillo, la puerta y Marks detrás
    {"id": "p14", "frases": [
        "Número catorce. Matar por una chapa con estrella.",
        "New Vegas. La fábrica de Sunset Sarsaparilla le promete un gran premio a quien junte cincuenta chapas con una estrella. Y un hombre te advierte: cuidado con un tal Allen Marks. Ya ha matado a varias personas por ellas.",
        "No es el único. En el desierto, dos que se acababan de conocer terminaron a tiros por un collar de chapas. Uno había escrito en su diario que ese collar era de la suerte.",
        "Juntas las cincuenta. Y Festus, el vaquero robot de la entrada, te da el premio. [short pause] Es un cuento. Si te quejas, hay otro. Al final del pasillo, dice, habrá un ayudante que te entregará tu premio directamente.",
        "Se abre la puerta. Y el ayudante es Allen Marks. Llegó primero, se quedó encerrado, y ahí sigue, muerto, con la placa puesta. A un lado hay una pistola láser única, y unas mil quinientas chapas.",
        "[deadpan] Festus no te mintió. El premio sí te lo entrega él. Nada más que hay que agacharse.",
    ]},
    {"id": "p13", "frases": [
        "Número trece. Vender el huevo.",
        "Fallout cuatro. En el Museo de Brujería de Salem hay un sanguinario suelto, y unos mercenarios muertos. Les habían pagado por robar un nido. Y la madre los siguió hasta ahí.",
        "Lo último que grabó el sargento es para ella. Hola, mamá. ¿Buscabas esto?",
        "Queda un huevo entero. Y el comprador te espera en un salón elegante de Diamond City. Es un robot mayordomo, y no lo quiere para criarlo. [short pause] Lo quiere para el desayuno.",
        "O caminas hasta el nido, y lo devuelves. Ahí hay otra sanguinaria. Te ve llegar. Dejas el huevo en su lugar. Y no te ataca.",
        "[deadpan] La criatura más peligrosa de la Commonwealth te deja ir en paz. El mayordomo te da unas chapas, y ni siquiera te invita a la mesa.",
    ]},
    # ATLAS: Tabitha y Rhonda bajan la ladera de Black Mountain y los mutantes bajan las armas
    {"id": "p12", "frases": [
        "Número doce. Callar el programa de Tabitha.",
        "New Vegas. En la cima de Black Mountain, una supermutante llamada Tabitha tiene un programa de radio con su mejor amiga. Rhonda, pregunta, ¿has oído eso? Y Rhonda contesta: ¿si he oído el qué?",
        "Las dos voces las hace Tabitha.",
        "Lo fácil es subir, matarla, y bajar con el botín. Pero Rhonda existe. Es un robot, y está ahí mismo, descompuesta. Y la puedes reparar.",
        "Y la que gobernaba la montaña a balazos se queda sin palabras. ¿Rhonda? ¿Eres tú? Te da las gracias, y se van las dos, caminando, ladera abajo. Se acabó su reino, sin un solo tiro.",
        "Ahora, si primero la matas, y después reparas al robot, Rhonda pregunta por ella. [short pause] Y luego va por ti.",
        "[deadpan] Hacía las dos voces para no estar sola. Yo nada más hago una, y ya me dicen que parezco robot.",
    ]},
    {"id": "p11", "frases": [
        "Número once. Avisarle al sheriff, y quedarte mirando.",
        "Fallout tres. En la cantina de Megatón, un hombre de traje, el señor Burke, te ofrece dinero por volar el pueblo. Y tú haces lo correcto. Vas con el sheriff, Lucas Simms, y se lo cuentas.",
        "Simms va a arrestarlo él solo. Y Burke lo mata, ahí mismo, a menos que tú dispares primero.",
        "Esa parte la conocen muchos. Pero el sheriff tenía un hijo, Harden. Presumía que un día iba a ser sheriff, igual que su papá.",
        "Y si desarmas la bomba del pueblo, alguien te tiene que pagar lo que Simms te prometió. [short pause] Te paga el niño. Mi papá se habría puesto muy contento, te dice. Gracias.",
        "Hay un epílogo escrito, que no sale en el juego. Pasaron veinte años, y hay otro sheriff Simms. Cuando se emborracha, cuenta que a su padre lo mataron por culpa de un forastero.",
        "[deadpan] Hiciste lo correcto. Nada más te faltó acompañarlo.",
    ]},
    # ATLAS: el cráter de Big MT; los roboescorpiones forman un cerco y giran hacia adentro
    {"id": "p10", "frases": [
        "Número diez. Hacerles caso a los cerebros.",
        "New Vegas, en el cráter de Big Mountain. Unos científicos que ya nada más son cerebros con pantallas te mandan contra un villano, el doctor Mobius. Amenaza por los altavoces, y suelta escorpiones robot.",
        "Cruzas el cráter, llegas a su cúpula, y te encuentras a otro cerebro, viejito y despistado. Dice que normalmente no usa la violencia. Excepto cuando la usa.",
        "Entonces te explica. Los escorpiones no eran para invadir a nadie. Eran para que los otros no salieran nunca de ahí. Eran mis amigos, dice, pero a veces iban demasiado lejos. Y el mundo no está preparado para ir tan lejos.",
        "El villano era el carcelero. Y los que te mandaron, los presos.",
        "Si sabes de reparaciones, le arreglas el visor, y te vas en paz. Y él mismo te da otra idea: matarlo, y mentir sobre ello. Le parece interesante.",
        "[deadpan] Es el único jefe final que te ayuda a decidir si lo matas.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. Darle un buen consejo a Verónica.",
        "New Vegas. Verónica es de la Hermandad del Acero, y ve que su gente se está apagando, encerrada en un búnker. Y tú le dices lo que le diría cualquier amigo: vete de ahí.",
        "Te hace caso. Quiere trabajar con los Seguidores del Apocalipsis, que curan a quien llegue. En la clínica la reciben bien. Pero el que reparte las tareas no está. Que vuelva mañana.",
        "Regresan al otro día. [short pause] Y los médicos están muertos. Los paladines de la Hermandad llegaron antes. Para ellos, contarles secretos a los de afuera es la peor de las traiciones.",
        "Esos médicos no sabían ningún secreto. Nada más le habían abierto la puerta.",
        "[deadpan] Hay trabajos que no aceptan la renuncia. Este se la cobra a la empresa nueva.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. Molestar al cisne.",
        "Fallout cuatro. En un parque de Boston hay un lago, con una barca en forma de cisne. Te acercas, y el cisne se levanta. Es un mutante gigante, con las barcas puestas de armadura. Hasta ahí, lo conocen todos.",
        "Lo que se quedó sin leer es el diario. Está en una caseta, ahí junto. Ese monstruo barría pisos en el Instituto, y se llamaba Edgar Swann. Por robarse unos cigarros, lo castigaron con un mes de experimento. Y él, feliz: es mejor que tallar pisos.",
        "Al sexto día pregunta qué le hicieron. Y entonces pasa algo raro. Se vuelve un genio. Pide entrar al equipo de científicos. Y como ya es tan listo, entiende lo que le está pasando: su mente llegó al máximo hace dos días, y se está yendo muy rápido.",
        "Danniv cuenta que recomendó Fallout, y le dijeron que no tenía historia. Y que él les contestó que leyeran las notas y las terminales. Danniv, mándales esta. Son cuatro páginas, y no trae parkour.",
        "[deadpan] Lo que ruge cuando te ataca es su apellido. Es lo último que no se le olvidó.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. Llevarle la democracia a Dave. Te dije que volvía.",
        "Fallout tres. Dave tiene una granja en la esquina del mapa, y la declaró país. Él es el presidente. El pueblo es su familia. Y tú llegas con una idea: que hagan elecciones.",
        "Y las hacen. Con urna y todo. Y siempre gana Dave. [short pause] A menos que alguien saque sus papeletas de la urna.",
        "Si pierde, no lo toma bien. Anuncia que se va a anexar Old Olney, para fundar la Nueva República de Dave. Y que no trates de detenerlo. Y se va caminando, sin ejército.",
        "Old Olney está lleno de sanguinarios.",
        "Si lo escoltas y llega vivo, funda su país entre las ruinas. Y te corre, por extranjero. Si lo dejas ir solo, lo más probable es que su gobierno dure lo que tarda en llegar.",
        "[deadpan] En su caja fuerte quedó un rifle único. Así que tú también le sacaste algo a la democracia.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. Vender el violín de Agatha.",
        "Fallout tres. Agatha es una anciana que vive sola, y te pide un favor. Encontrar un violín que fue de una antepasada suya. Un Stradivarius. Lo dejaron en el Refugio noventa y dos.",
        "Lo sacas, y el mismo coleccionista de la Declaración te ofrece doscientas chapas por él.",
        "Si lo vendes, Agatha se entera. Tú sabías lo que significaba para mí, te dice. No puedo creer que apuñales por la espalda a una vieja. Y te echa de su casa.",
        "Si se lo entregas, desde entonces hay una estación más en tu radio. Una señora sola, en su casa, tocando el violín para todo el Yermo.",
        "Quema Ruedas nos escucha mientras duerme a su bebé. Para eso, la buena es Agatha. Con estas historias, yo no respondo por lo que sueñe.",
        "[deadpan] Doscientas chapas. Eso costaba apagar la única emisora que no da malas noticias.",
    ]},
    {"id": "subs", "frases": [
        "Interrumpimos la transmisión. En el video de Fallout cuatro les conté que, si liberas a Lorenzo Cabot, mata a su propia familia. Thor contesta que él sí lo liberó, porque así le dan una dosis cada cierto tiempo. Y que, además, es lo justo. [short pause] Thor. La esposa, la hija y el hijo, a cambio de un frasquito. Qué bueno que no pediste la caja.",
        "Si tú también tienes un sentido de la justicia así de flexible, suscríbete. Aquí no juzgamos. Nada más lo leemos al aire.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. Matar al mago.",
        "Nuka-World, en Fallout cuatro. El parque de los niños está lleno de necrófagos, y de trampas. Y hay un mago que se burla de ti, Oswald el Extravagante.",
        "Pero los que te atacan no son sus soldados. Eran sus compañeros. Trabajaban juntos en el parque, y la radiación les fue quitando la cabeza. A él no. Y se quedó a cuidarlos.",
        "También espera a Rachel, su novia, que salió a buscar una cura hace doscientos años. Y te lo dice muy seguro. Cuando Rachel cruce esas puertas, con la cura en la mano, ya verás.",
        "Rachel murió en Bradberton, cerca de ahí. Dejó una cinta para él. Dice que no hay cura, que se vaya de Nuka-World. Y que lo ama.",
        "Se la llevas a Oswald, y se acaba la función. Te deja su espada, su sombrero de copa, y se va en paz.",
        "[deadpan] Dos siglos sosteniendo el espectáculo, por si ella regresaba. Y tú venías nada más a limpiar el parque.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. Olvidarte de la cinta.",
        "¿Te acuerdas del robot que cuidaba la Declaración? En ese edificio hay una mujer que busca lo mismo que tú. Se llama Sydney, es cazatesoros, y nunca suelta su metralleta.",
        "Si salen vivos los dos, pregúntale por su papá. Un día se fue, y ya no volvió. Le decía mi rayito de luna.",
        "En un hotel en ruinas, el Statesman, hay un esqueleto, y junto a él una cinta. Habla un hombre. Mi queridísimo rayito de luna, dice. Perdón por haberte dejado así. Papá te quiere mucho. Adiós.",
        "No la abandonó. Estaba tratando de volver.",
        "Si no atas los cabos, esa cinta se queda contigo, y ella sigue enojada con un muerto. Si se la llevas, lo reconoce. Es su voz, dice. De verdad es él. Y te regala su metralleta, porque ya no la va a necesitar.",
        "[deadpan] Se pasó la vida buscando tesoros. Y el suyo lo traías tú en la mochila.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. Poner el cuarto núcleo.",
        "Nuka-World, otra vez. Un grupo de creyentes, los Hubologistas, encontró la nave que los va a llevar a las estrellas. Es un juego mecánico de feria. Su líder es Dara Hubbell, descendiente del fundador, y no tiene ninguna duda. Se lo prometió el Padre Estelar.",
        "Se suben todos, muy serios, y te piden que le pongas energía. Con tres núcleos de fusión, aquello empieza a girar. Dara grita que algo anda mal, que lo apagues. Y se bajan, mareados. [short pause] Y ella dice: funcionó. De verdad funcionó.",
        "No se movieron del depósito de chatarra. Pero para ellos, ya fueron y volvieron.",
        "Y ahí sigue, vacía, la ranura del cuarto núcleo. Si lo pones, gira más rápido, y no se baja nadie. Y una vez puesto, ya no lo puedes sacar.",
        "[deadpan] Es la única religión de Fallout que le cumplió a sus fieles. Siempre que a nadie se le ocurra mejorarla.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. Irte sin revisar la oficina.",
        "Fallout cuatro. En The Slog, una granja de necrófagos, hay un señor que arregla juguetes, Arlen Glass. Te pide piezas de un poni mecánico, Buttercup. Se las das, y te vas.",
        "Ese poni lo inventó él. Le dio treinta y cinco años a la empresa, y casi no veía a su familia. Hasta que la empresa quiso fabricar minas, y él dijo que no. Lo echaron. [short pause] Era el veintiuno de octubre de dos mil setenta y siete. Las bombas cayeron dos días después. De su casa quedó un cráter.",
        "Ahora regresa a la sede de la juguetería, y busca su oficina. Ninguna misión te lo pide. En la computadora hay un mensaje de su hija, Marlene. Hola, papi. ¿Cuándo vienes a casa? Trabajas demasiado. Quiero que me leas otra vez. Ah, y Buttercup dice que también te quiere.",
        "Se lo llevas. Él dice que pensó que nunca volvería a oír esas voces. Y que ella tenía razón, que sí trabajaba demasiado.",
        "Tiempo después, Arlen ya no está. Dejó un poni arreglado, con una nota: para un niño que lo necesite.",
        "[deadpan] Y si nunca entraste a esa oficina, el juego no te avisa. Tú te fuiste convencido de que ya lo habías ayudado.",
    ]},
    {"id": "p1", "frases": [
        "Número uno. Ganarle la discusión a Dean Domino.",
        "New Vegas, la Villa de la Sierra Madre. Dean es un cantante de antes de la guerra, ya necrófago, y te invita a sentarte. ¿Ves esa silla en la que te has sentado?, dice. Pues es una bomba.",
        "Y te aparece una respuesta de Trueque, finísima. Por tus habilidades negociadoras, asumo que partes desde una posición de fuerza. Le ganas. Dean admite que al final le echaron la soga al cuello. Y a ti te dan experiencia.",
        "Lo que no te enseñan: en ese mismo instante, el juego te resta un punto con Dean. Y por ahí empieza todo.",
        "Ángel escribió que le suena ilógico que, en un mundo postapocalíptico, la habilidad del habla resuelva tantos problemas del yerno. Ángel. Del Yermo, puede ser. Para los del yerno, no hay Habla que alcance. Pero hoy te traje justo el caso contrario: el hombre al que condenas por hablar bonito.",
        "Porque Dean no perdona. A Sinclair, el dueño del casino, le arruinó la vida nada más porque no soportaba verlo feliz. Y tú acabas de ganarle en su propia trampa.",
        "Se vuelven a ver en el teatro. Si lo fuiste humillando, te dice que si te crees que vas a ocupar su lugar. Y toca matarlo. Si fuiste humilde desde la silla, dice otra cosa: no me has amenazado nunca, ni siquiera cuando llegaste a la villa. Y vive.",
        "La respuesta buena era la menos lucida. Voy a cooperar. ¿Qué quieres?",
        "[deadpan] En Fallout se sobrevive a las bombas, a la radiación y a los sanguinarios. A lo que no siempre se sobrevive es a tener la última palabra.",
    ]},
    {"id": "cierre", "frases": [
        "Dime en los comentarios cuál de los veinte hiciste. Rotten Hernández confiesa que, de la lista de Fallout cuatro, hizo casi todas, pero en diferentes partidas. Rotten, eso ya no son errores. Eso es una carrera.",
        "Y Miguel les recomendó Fallout a sus alumnos de preparatoria. Miguel, al que te entregue un resumen de la Sierra Madre, lo pasas directo. Y si prefieres arruinarte la partida con dragones, te espero en Crónicas de Tamriel, nuestro canal hermano.",
        "[deadpan] Esto fue Radio Yermo. Suscríbete. Y si alguien te ofrece una silla, tú di que estás bien de pie.",
    ]},
]

# ------------------------------------------------------------------ filtro de radio (modo B, nucleo/voz_fx.py → mezcla)
VOZ_FX_DEFECTO = "tinte"                     # los datos: narrador cerca del micrófono con un toque de radio
VOZ_FX = {"intro_2": "radio+sintonia", "subs_0": "radio+sintonia", "subs_1": "radio", "cierre_2": "radio+sintonia"}
for _e in ESCENAS:
    if _e["id"].startswith("p") and _e["id"][1:].isdigit():
        VOZ_FX[f"{_e['id']}_{len(_e['frases']) - 1}"] = "radio"
