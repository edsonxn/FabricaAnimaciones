# -*- coding: utf-8 -*-
"""Runa Caída — «5 atrocidades de RENNALA …» (19-dic-2026). Personaje GRANDE (portadora de Gran Runa, nota del 12-dic) con la
receta de Bayle (ganó su hipótesis: 10 625 a ~58 h, 30→40 % = 4,8 pts). Dossier: dossier.md. Motor SECUENCIA YT + Kit Atlas
20-30 % al inicio (sesión vinculada runa-atlas). 21-23 min. Voz el Profeta PLANA. OST oficial. Promo al final: Radio Yermo.
Lecciones de retención del 16-dic: puesto 5 antes de 2:00, una tarjeta por puesto a media explicación, votación y suscripción
ANTES de la última revelación, sin resumen, terminar en la cita más fuerte.
"""

TITULO = "5 atrocidades de RENNALA que ignoraste al renacer"   # dossier 19-dic: «tú» con texto solo en 2 de 5 → título de la serie. B para el A/B: «5 atrocidades de RENNALA escondidas en su huevo»
ARCHIVO = "er_rennala_atrocidades"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 80
# el Profeta (ElevenLabs God - Deep, Powerful). Corchetes SOBRIOS: nada de risas ni alegría (el usuario, 11-nov-2026).
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {"Miquella": "Miquéla"}   # ElevenLabs = nombres TAL CUAL (voz.md 12-nov); solo se añade lo que se oiga mal

MEZCLA = dict()

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={   # (izq, arriba, der, abajo) · 20-dic: subtítulos del juego abajo (previews/texto_clips_recorte.json) + marcas de agua (R71); menús y rótulos de zona = HUD del juego, sin recorte
        "scene-001": (0.000, 0.000, 0.000, 0.150),   # Tobecomeasweeting,rebornofmybelovedegg
        "scene-002": (0.000, 0.000, 0.000, 0.150),   # Adondehuisteis,queridos? + YUNGBOTT
        "scene-003": (0.000, 0.000, 0.000, 0.155),   # Tobecomeasweetingrebornofmybelovedegg
        "scene-004": (0.000, 0.000, 0.000, 0.150),   # Deseasser comomis amados,renacidos demia + YUNGBOTT
        "scene-005": (0.000, 0.000, 0.000, 0.150),   # subtítulos Stratek
        "scene-006": (0.000, 0.000, 0.000, 0.150),   # subtítulos Stratek
        "scene-012": (0.000, 0.045, 0.000, 0.110),   # ：Lugares de Gracia ：Mostrar estado multi + YUNGBOTT
        "scene-016": (0.000, 0.000, 0.000, 0.100),   # OHM
        "scene-019": (0.000, 0.000, 0.000, 0.050),   # YUNGBOTT
        "scene-022": (0.000, 0.000, 0.000, 0.080),   # burgerarcade
        "scene-032": (0.000, 0.000, 0.000, 0.145),   # Beggingfor another lessonso soon?
        "scene-036": (0.000, 0.000, 0.000, 0.050),   # YUNGBOTT
        "scene-038": (0.000, 0.000, 0.000, 0.050),   # YUNGBOTT
        "scene-041": (0.000, 0.000, 0.000, 0.100),   # OHM
        "scene-049": (0.000, 0.000, 0.000, 0.100),   # OHM
        "scene-051": (0.000, 0.000, 0.000, 0.145),   # Come,Oath-sworngiant! + OHM
        "scene-053": (0.000, 0.000, 0.000, 0.150),   # Thy fate lieth undermy moon.
        "scene-054": (0.000, 0.000, 0.000, 0.150),   # Had toworkforit,but it‘s done.
        "scene-055": (0.000, 0.000, 0.000, 0.150),   # You don't knowhow hardit isnot tobreakan
        "scene-060": (0.000, 0.000, 0.000, 0.145),   # Iwouldbirththee as asweeting,fairandfine
        "scene-061": (0.000, 0.000, 0.000, 0.150),   # Comeout,fromwhenceyehide.Therearebooks a
        "scene-062": (0.000, 0.000, 0.000, 0.150),   # Now,bear this sweetingintolife anew.
        "scene-071": (0.000, 0.000, 0.000, 0.040),   # KA 2022
        "scene-076": (0.000, 0.030, 0.000, 0.000),   # FPS/LIVE
        "scene-077": (0.000, 0.030, 0.000, 0.000),   # FPS/LIVE
        "scene-084": (0.000, 0.000, 0.000, 0.150),   # Where didyeflee,my sweetings?
        "scene-085": (0.000, 0.000, 0.000, 0.100),   # OHM (TXKs)
        "scene-086": (0.000, 0.000, 0.000, 0.150),   # Orvillyebegravestones?Tobebetterl
        "scene-087": (0.000, 0.000, 0.000, 0.100),   # OHM
        "scene-089": (0.000, 0.000, 0.000, 0.190),   # Where didyeflee,my sweeting?
        "scene-090": (0.000, 0.000, 0.000, 0.190),   # Wheredidyefee,mysweetings? / ：Touch bloo
        "scene-091": (0.000, 0.000, 0.000, 0.190),   # Mybelovedeggiswithus.ComeoutIprithee. / 
        "scene-092": (0.000, 0.000, 0.000, 0.150),   # Andif thouwertborn anewoncemore,thouwoul
        "scene-093": (0.000, 0.000, 0.000, 0.150),   # My thanks.Forbeingborn of mybeloved egg,
        "scene-094": (0.000, 0.000, 0.000, 0.190),   # Uosconvertireis en tumbas?,pararenacerme + YUNGBOTT
        "scene-095": (0.000, 0.000, 0.000, 0.150),   # Where didye flee.my sweetings?
        "scene-096": (0.000, 0.000, 0.000, 0.150),   # Orwillyebegravestones?Tobebetterbornanew
        "scene-097": (0.000, 0.000, 0.000, 0.050),   # YUNGBOTT
        "scene-099": (0.000, 0.000, 0.000, 0.100),   # OHM (TXKs)
        "scene-100": (0.000, 0.000, 0.000, 0.050),   # YUNGBOTT
        "scene-102": (0.000, 0.000, 0.000, 0.100),   # OHM
        "scene-115": (0.000, 0.000, 0.000, 0.100),   # OHM
        "scene-116": (0.000, 0.000, 0.000, 0.150),   # Illsoon birth thee anewsweetingfreshand 
        "scene-117": (0.000, 0.000, 0.000, 0.150),   # I'll soonbirththee anewa sweetingfreshan
        "scene-118": (0.000, 0.000, 0.000, 0.145),   # Come,sweetings,timetobeborn,anew.
        "scene-121": (0.000, 0.000, 0.000, 0.190),   # Comeout,fromwhenceyehide.Therearebooksan
        "scene-122": (0.000, 0.000, 0.000, 0.150),   # IamMiriel,stewardof thissacredchamber.
        "scene-123": (0.000, 0.000, 0.000, 0.200),   # Take this opportunity to learn tomastery
        "scene-124": (0.000, 0.000, 0.000, 0.150),   # Well,that isa shame.But who can blame yo
        "scene-128": (0.000, 0.000, 0.000, 0.150),   # I'll soon birth heeaneysweeting freshand + OHM
        "scene-129": (0.000, 0.000, 0.000, 0.150),   # I'll soonbirththee anew,a sweetingfresh 
        "scene-132": (0.000, 0.000, 0.000, 0.145),   # Pronto teharerenacer,seras una criarurit + YUNGBOTT
        "scene-136": (0.000, 0.000, 0.000, 0.150),   # Is it thy wish to yet againbeborn anew?
    },
    yt=dict(sufijo="Elden Ring", min_s=45, max_min=1500, alto=1080,
            evitar_canales=["Segiri", "Gamer Guru", "BonfireVN", "Jason's Video Games Source", "Visualize The Win Gaming", "gosunoob", "V&C", "LunarGaming", "Fextralife", "Lance McDonald", "IGN", "ConCon", "PowerPyx", "FP Good Game", "Erudur Gaming", "GAMER ZONE",
                            "Horizon Gaming", "Zullie the Witch", "Winter Valis", "Mage Infa", "Nate Sandhart", "Shaded Grin", "cad5150",
                            "Taveris the Red", "Cravotato", "NeoJetty", "VaatiVidya", "Ambient Souls", "Gamerpillar", "Shirrako", "pgp",
                            "Stelazios", "Maxitous", "Pinopinisimo"]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(   # sin uso: la música es la OST oficial (regla del 23-oct-2026, audio/ost/)
    estilo="Dark gothic fantasy orchestral underscore, instrumental only.",
    escenas={},
)


# Guion v1 (19-dic). Nombres es-ES del dossier (EliteGuías = localización de España, como en los videos anteriores): Academia de
# Raya Lucaria, Gran Biblioteca, Liurnia de los Lagos, Mansión de los Caria, Los cuatro campanarios, Iglesia del cuco, Torre sagrada
# de Liurnia, Luna Llena de Rennala, Reliquia de la astrónoma, Casco de caballero cariano, Represalia de los Caria, Espada de caballero
# trol, Lágrima larvaria, Vaina de lágrima plateada, Nokron Ciudad Eterna, Cuadro «Resurrección», Cabaña del artista, Túnica de
# erudito juvenil. Citas ES verificadas [EG]: Luna Llena, Casco cariano, Represalia, Espada trol, Lágrima larvaria, Vaina, Cuadro,
# Túnica. DIÁLOGOS de Rennala (y «Come, Blaidd, my child!», audio cortado) = ES NO VERIFICADO → la voz TRADUCE y la tarjeta enseña
# el original EN (como en Bayle/Zampaheces).
# NO decir (ya contado en er_radagon/er_sinluz): Radagon la abandona y su corazón se va con él, el Huevo de ámbar regalo de Radagon,
# «renacidos frágiles y de vida efímera», boda y conquista de Liurnia, la academia la encerró. Solo media frase de contexto.
# Comentarios (§R18/§R46/§R74; publica 23-dic → ventana desde el 13-dic; ninguno citado antes, revisado con `yt comentarios` y grep):
# @elneky UgxScZnBLoqc1YYC5h94AaABAg (introb, burla amable a su lógica) · @oscaradriangon UgzlWAV6z__7knyP5hh4AaABAg (p5b) ·
# @CilantroA_100 Ugwy34w4G_XtzLPHwR94AaABAg (p4b) · @alexandersiles2668 Ugx4kvNpPefiVLgTagR4AaABAg (p3b) · @cass2325
# Ugxvw2JaVWv8QQIOvwt4AaABAg (p2b) · @bloodseeker5627 Ugy5PYD-G5gRCXADtgl4AaABAg (cierre, pedido con cariño). Críticas reales nuevas
# en la ventana: ninguna sin usar (las de la IA ya salieron; @AlanGG7986 grosero) → una sola burla (Neky), §R18 enmienda 5-dic.
# Los que pidieron a Rennala (Keiber, la Gran Chinponpuya, Ben, Cristian, d....424) YA salieron en otros videos → sin nombrarlos.
ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "Le llevas una lágrima. Ella la recibe sin mirarte, abrazada a un huevo de ámbar, y con una voz de madre te promete que vas a renacer. Más hermoso. Una y otra vez.",
        "Casi todos lo hicimos. Para cambiar de arma, para arreglar los errores de la primera partida. Un menú, un número que sube y otro que baja. [short pause] Y casi nadie se pregunta qué les pasó a los primeros que aceptaron lo mismo que tú.",
        "Uno de ellos acabó en un cementerio, detrás de la casa de la reina. Y lo que dejó junto a las lápidas explica por qué los demás ya no se acuerdan de nada.",
    ]},
    {"id": "introb", "frases": [
        "Hoy, cinco atrocidades de Rennala, Reina de la Luna Llena. La señora de la Academia de Raya Lucaria, en Liurnia de los Lagos. La que casi todos recuerdan como una madre triste, sentada entre sus libros.",
        "En el video del Zampaheces la pusimos a votación con Parches y con Sellen. Pero la reina ya iba primera en la fila, con devotos que llevan semanas contando los días.",
        "Y Neky, en el de Bayle, nos dejó una orden muy clara: ya lo vi, sube otro. [short pause] Neky, aquí está el otro. Tienes unos veinte minutos antes de volver a escribirlo.",
    ]},
    {"id": "introc", "frases": [
        "Empezamos por lo primero que hizo con su poder. Mirar al cielo, y quedarse con lo que vio.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. [short pause] La reina que hechizó una escuela.",
        "La Academia de Raya Lucaria es la escuela de hechiceros más importante de las Tierras Intermedias. Un castillo de piedra azul en medio de un lago, con una luna enorme detrás. Entras con una llave robada, cruzas los tejados, peleas contra el lobo rojo, y al final de todo la encuentras a ella.",
        "En la segunda fase del combate, Rennala se levanta gigante, flotando sobre un mar de estrellas, y te lanza una luna llena. Es el momento que todo el mundo recuerda de esta pelea.",
        "Si la vences, su recuerdo se canjea por ese mismo hechizo, la Luna Llena de Rennala. Y su descripción cuenta, en una sola línea, cómo llegó al poder.",
        "[serious] La reina Rennala descubrió esta cautivadora luna cuando era joven y, más tarde, acabó hechizando toda la Academia.",
        "Hechizando. [short pause] No dice que la Academia la eligiera. Ni que la respetara. Dice que la luna la hechizó. Según la Reliquia de la astrónoma, que espera en lo alto de la Torre sagrada de Liurnia, Rennala empezó como una joven astróloga que caminaba mirando el cielo. Y terminó al frente de la escuela entera.",
        "Y no la descubrió sola. En el Reino de las Sombras, el hechizo de su hermana pequeña, las Lunas gemelas de Rellana, dice que de niñas las dos conocieron estas lunas, acurrucadas la una junto a la otra. [short pause] Rellana se fue lejos, a servir en otra tierra. Rennala se quedó con la luna, y con todo lo que la luna le daba.",
        "Y no fue lo único que hechizó. Dentro de la Academia, cerca de la Iglesia del cuco, hay un cadáver con una armadura azul. Casi todo el mundo lo saquea sin leer lo que se lleva. El Casco de caballero cariano.",
        "[serious] Casco de los caballeros hechizados que en su día sirvieron a la familia real cariana. Los caballeros hechizados, ungidos por la Reina de la Luna, fueron héroes dignos de los más altos honores, pero cayeron en desgracia con el declive de la familia real.",
        "Caballeros hechizados. Héroes mientras la reina brillaba. Y cuando su casa se vino abajo, cayeron con ella. [short pause] Uno de ellos sigue ahí, tirado dentro de la misma escuela que su reina tenía hechizada.",
    ]},
    {"id": "p5b", "frases": [
        "Lo más revelador viene de su propia familia. Seluvis, el mago que sirve a Ranni en las Tres Hermanas, te vende un hechizo llamado Represalia de los Caria. Y su descripción confiesa algo que la reina nunca dijo en voz alta.",
        "[serious] Esta era la manera en la que, en secreto, la familia real cariana se preparaba contra la deslealtad en la Academia. La luna y las estrellas tomarían un día caminos diferentes.",
        "La familia real sabía que esa lealtad era prestada. Que la escuela que la luna había hechizado tarde o temprano se le iba a volver en contra. [short pause] Y en vez de ganarse esa lealtad, preparó en secreto un hechizo para castigarla.",
        "Óscar Adrián nos propuso un tema que casi nadie toca, porque es de los más difíciles de armar: el lore de los sets de armaduras y de las armas. Óscar, mira lo que acabas de ver. Un casco tirado y un hechizo de tienda acaban de contar cómo una reina se quedó con una escuela. Tu tema no va aparte. Es la mitad de este canal.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. [short pause] El juramento que no se acaba con la muerte.",
        "En la segunda fase, Rennala no pelea sola. Agita el báculo y llama a sus espíritus. Una manada de lobos. Un caballero con cabeza de sabueso. Un dragón de piedra brillante. Y un trol gigante que aparece aplastando todo lo que pilla.",
        "Al llamar al trol, la reina grita una frase que casi nadie escucha en mitad de la pelea. En inglés dice: ven, gigante juramentado.",
        "Juramentado. [short pause] El trol no está ahí porque quiera. Está porque juró. Y la Espada de caballero trol, que sueltan los trols fantasma que todavía patrullan Liurnia, explica de qué juramento se trata.",
        "[serious] Arma de los trols al servicio de la familia real cariana. Los trols fueron llamados al servicio cuando la reina invocó el juramento que hicieron. Son tratados como auténticos caballeros de Caria y luchan como iguales junto a sus camaradas humanos.",
        "Como iguales. Suena bonito. Pero esos trols los encuentras convertidos en espectros azules. En el camino a Los cuatro campanarios, al norte del lago. Y en la Mansión de los Caria, la casa de la familia, plantados en el patio. Muertos, y todavía de guardia.",
        "En esa misma mansión, al final del camino, te espera Loretta, la caballero real, montada a caballo. Y también es un espectro. [short pause] En la casa de la reina, hasta los guardianes de la puerta siguen sirviendo después de muertos.",
        "Y cuando la reina pelea contigo, ni siquiera los deja descansar. Los saca de donde estén para que te aplasten en su biblioteca. [short pause] Un juramento hecho en vida que, para ella, no se termina nunca.",
    ]},
    {"id": "p4b", "frases": [
        "Y lo peor no llegó al juego. En los archivos de Elden Ring, la dataminera Zullie the Witch encontró un audio de Rennala que nunca se usó. Una invocación con nombre propio.",
        "[serious] Ven, Blaidd. Hijo mío.",
        "Blaidd. El lobo que sirve a Ranni. Según Iji, el herrero gigante que la protege, Blaidd creció junto a Ranni como un hermano, con el visto bueno de la reina. [short pause] Para Rennala, era un hijo más.",
        "Y en una versión del juego, la madre lo iba a sacar contra ti en mitad de su biblioteca. Lo que quedó en su lugar es ese caballero sabueso que aparece sin decir una sola palabra. Según Zullie, tiene toda la pinta de un reemplazo de última hora.",
        "Cilantro nos escribió que ya toca ver la historia de Blaidd. Cilantro, aquí tienes un adelanto. Hasta su propia madre adoptiva lo tenía apuntado en la lista de invocaciones.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. [short pause] El precio del renacer.",
        "Después de la pelea, Rennala se queda sentada en el centro de la biblioteca, abrazada a su huevo. Le hablas y te ofrece renacer: repartir de nuevo todos tus atributos. Para eso tienes que darle una Lágrima larvaria. Casi todo el mundo lo vive como un menú más.",
        "Pero lee lo que le estás entregando. [serious] Entrañas de una criatura mimética conocida como lágrima plateada. Es a la vez sustancia y organismo vivo. Material requerido por el huevo ámbar acunado por Rennala, Reina de la Luna Llena, para usar el poder del renacimiento.",
        "Entrañas. [short pause] No es una gema. No es un cristal. Es lo de dentro de un ser vivo. Y el huevo lo requiere. Sin entrañas, no hay renacer.",
        "Las lágrimas plateadas viven en Nokron, la Ciudad Eterna, bajo tierra. Son esas masas brillantes que se deforman y copian la forma del que tienen delante. Y la Vaina de lágrima plateada, la piel que dejan al mudar, cuenta qué son en realidad.",
        "Al fondo de Nokron, una de ellas te espera en un charco de plata, y en cuanto entras se convierte en una copia exacta de ti. Tu armadura, tus armas, tus hechizos. Casi todo el mundo la recuerda como el jefe que te copia. Pocos se paran a pensar que es la misma criatura que le llevas a la reina en el bolsillo.",
        "[serious] La lágrima plateada se burla de la vida al renacer una y otra vez mediante la imitación. Puede que, algún día, renazca como señor.",
        "Unas criaturas que también renacen. Que sueñan con llegar a ser señores algún día. [short pause] Y el huevo de la reina se alimenta de sus entrañas para que tú puedas cambiar de arma.",
    ]},
    {"id": "p3b", "frases": [
        "¿Y quién se las lleva? Rennala no sale nunca de su biblioteca. Las lágrimas las cazas tú, por todo el mapa. En Necrolimbo, junto a la charca de Agheel, hay un noble paseando que, cuando lo golpeas, se convierte en un oso rúnico. Y al morir suelta una.",
        "En el Reino de las Sombras salen de noche, dentro de círculos de lápidas azules. Y allí su descripción dice que viven una existencia fugaz. Ni carne ni espíritu, sino algo intermedio.",
        "Cada vez que reparte tus atributos, una de esas criaturas termina dentro del huevo. [short pause] Y la reina ni siquiera te pregunta de dónde la sacaste.",
        "Alexander nos escribió que Ranni y Melina te usan las dos para sus ambiciones, y que tú también las usas a ellas para tener más poder. Alexander, te faltó una en la lista. La madre de Ranni también te usa. Y encima te cobra por adelantado, en entrañas.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. [short pause] Lápidas, o renacer.",
        "Cuando entras en la Gran Biblioteca, la pelea no empieza con un grito de guerra. Rennala flota en el centro, rodeada de alumnos, envuelta en una burbuja de luz. Y llama a alguien. Pero no te llama a ti.",
        "En inglés, la frase dice así. Te la traducimos. [serious] ¿Adónde huisteis, mis criaturas? Salid de donde os escondéis. Aquí hay libros y luz de sobra. No tardéis. Salid, os digo.",
        "Y luego viene la línea que casi nadie oye, porque a esas alturas ya le está cayendo una lluvia de libros encima. [serious] ¿O preferís ser lápidas? ¿Para renacer mejor?",
        "Lápidas. [short pause] Sus criaturas se le esconden. Y ella les da dos opciones: salir, o morir para volver a nacer mejor hechas. La que todo el mundo recuerda como una madre rota amenaza con la tumba a los que huyen de ella.",
        "Y ni derrotada deja de buscarlas. Si haces la misión de Sellen, al final la ves escondida detrás de una estantería, todavía llamándolas en voz baja. [serious] No temáis a la oscuridad. Mi amado huevo está con nosotros. Salid, os lo ruego.",
    ]},
    {"id": "p2b", "frases": [
        "Y a ti también te mete en la lista. La primera vez que renaces con ella, te despide así. [serious] Y si renacieras otra vez, serías aún más hermoso. Nacerás incontables veces, para siempre.",
        "Para siempre. [short pause] No te ofrece una segunda oportunidad. Te ofrece no terminar nunca. Y si vuelves muchas veces, hasta te da las gracias. [serious] Gracias. Por nacer de mi amado huevo, una y otra vez.",
        "Lo que para ti es cambiar de build, para ella es otro hijo que vuelve a casa. [short pause] Y tú vuelves. Cada vez que te equivocas de arma.",
        "Cass nos escribió que en Elden Ring nuestro personaje es una especie de terapeuta familiar, que aplica el método de los golpes para que todos liberen tensión. Cass, con Rennala la terapia sale al revés. Tú le das la sesión de golpes. Y luego la paciente es la que te rehace a ti, una y otra vez.",
    ]},
    {"id": "p1", "frases": [
        "Número uno. [short pause] Los que olvidan.",
        "Los alumnos que flotan alrededor de Rennala llevan túnica amarilla y una gorra puntiaguda. Casi todos los ven como un escudo que hay que romper para llegar a ella. Su ropa se puede conseguir. Pero no se la quitas a ninguno de ellos.",
        "En la primera fase, Rennala está metida en una burbuja que no se rompe a golpes. Para tirarla tienes que buscar a los alumnos que brillan, y golpearlos uno por uno. [short pause] Los niños, literalmente, son su escudo. Y casi nadie se pregunta quiénes son.",
        "Para tenerla hay que resolver un cuadro. En la Cabaña del artista, al este de Liurnia, hay una pintura llamada Resurrección. Y su descripción explica qué pintaba ese artista.",
        "[serious] Se dice que este pintor captó los paisajes que los acogidos por el abrazo de la muerte ven en sus últimos momentos. Tanto el alma del pintor como los vestigios de los últimos momentos del muerto se pueden descubrir visitando el lugar representado en él, incluso a día de hoy.",
        "El lugar es un cementerio. Detrás de la Mansión de los Caria, la casa de la reina, al que solo llegas después de vencer a Loretta. Te plantas donde se pintó el cuadro, y aparece un espíritu sentado entre las lápidas.",
        "Y junto a él quedan los vestigios del muerto. Una gorra amarilla. Una túnica. Y una Lágrima larvaria. [short pause] La ropa de uno de los alumnos de Rennala.",
        "La Túnica de erudito juvenil cuenta quién la llevaba. [serious] Túnica que llevan los jóvenes eruditos, los infantes que renacieron gracias al huevo ámbar de la Reina Rennala, quien presidía la Academia de Raya Lucaria.",
        "Infantes. [short pause] No son alumnos. Son niños. Y la descripción sigue. [serious] Sin embargo, su renacer no está carente de imperfecciones y, por tanto, repiten el proceso hasta llegar a tener una dependencia total y absoluta de él.",
        "Una dependencia total. Renacen mal, vuelven a renacer, y no pueden parar. Y la última frase de la túnica es la más cruel de toda esta historia. Hay que leerla despacio.",
        "[serious] Para ellos, renacer es como dormir. [long pause] Y, con cada despertar, la memoria cae en el olvido.",
        "Cada vez que renacen, olvidan. Y por eso vuelven a ella, porque al despertar es lo único que tienen delante. [short pause] Los niños que te tiran libros para protegerla no saben cuántas veces la han protegido antes.",
        "Ahora junta las piezas. Uno de ellos acabó en un cementerio, detrás de la casa de la reina, con una Lágrima larvaria a su lado. Lo que sirve para renacer, junto a alguien que ya no renació. [short pause] Y esa lágrima, ¿a quién se la llevas?",
        "A Rennala. Para renacer tú. Con la lágrima que dejó uno de sus niños.",
    ]},
    {"id": "cierre", "frases": [
        "Antes de la última parte, la fila. Sellen y Parches siguen esperando. Y Bloodseeker pide las atrocidades del papa tortuga. Bloodseeker, Miriel, el pastor de los votos, es de los pocos en Liurnia que no le ha hecho daño a nadie. Pero lo vamos a investigar, por si acaso.",
        "Dinos en los comentarios quién va ahora: Sellen, Parches, o Rellana, la hermana de Rennala. Cada comentario se lee, uno por uno, y con ellos se decide lo que viene. Y si este video te hizo mirar distinto a ese huevo, suscríbete. Estamos a punto de llegar a los dos mil, si no es que ya llegamos mientras ves esto.",
    ]},
    {"id": "p1b", "frases": [
        "Ahora sí. El huevo. Ella lo abraza durante toda la pelea, y después, sentada en la biblioteca. Pero en los archivos del juego hay otra versión de ese huevo. La que se preparó para las cinemáticas.",
        "Zullie the Witch la abrió en dos mil veintidós. Y dentro había tres eruditos juveniles, del tamaño de un bebé, encogidos como fetos. [long pause] Tres de sus niños. Dentro del huevo que nunca suelta.",
        "No es una teoría de foro. Es un modelo que alguien en el estudio hizo, con sus manos y sus caras, y lo metió dentro del huevo. Y luego decidió que nadie lo viera jugando.",
        "Ese modelo no llegó al juego final. Según la misma investigación, el huevo que ves en pantalla solo conserva unos mechones de su pelo. [short pause] El huevo que le das de comer con tus lágrimas es el mismo que los guardaba dentro.",
        "Si te gustan los secretos que el juego no te cuenta, en Radio Yermo, nuestro canal hermano, hacemos lo mismo con Fallout. Te lo dejo aquí al final.",
        "Le llevaste las lágrimas. Aceptaste el abrazo. Y volviste, una y otra vez. [long pause] Para ellos, renacer es como dormir. Y, con cada despertar, la memoria cae en el olvido.",
    ]},
]

# 19-dic (seleccionar): FALSAS ALARMAS comprobadas en voz/eval.json (§R79). CER por nombres propios que Whisper escribe
# distinto (Zampajeses, Selen, Neki/Bale, Selubis/Rania, troll, Zully/Renala, Blythe = Blaidd, Igi, Aguil, «Arrenala» =
# «A Rennala»); cola apenas sobre 1.0 en frases que acaban hablando (ElevenLabs no alucina colas).
CER_MAX_POR_FRASE = {"introb_1": 0.03, "introb_2": 0.03, "p5b_0": 0.02, "p4_3": 0.02, "p4b_0": 0.03, "p4b_1": 0.26,
                     "p4b_2": 0.075, "p4b_4": 0.03, "p3b_0": 0.02, "p1_13": 0.04, "p1b_1": 0.02}
TAIL_MAX_POR_FRASE = {"p5b_3": 1.05, "p4b_2": 1.15, "p3_1": 1.08, "p2_1": 1.12, "p2b_3": 1.05, "p1b_0": 1.05}
