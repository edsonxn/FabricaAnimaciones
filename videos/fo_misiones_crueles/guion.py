# -*- coding: utf-8 -*-
"""GUION — «Las 15 MISIONES más CRUELES de Fallout» (Radio Yermo; estreno sáb 2-ene-2027 12:05 CDMX; dirige Tlacuache).
Motor SECUENCIA YT + Kit Atlas Pip-Boy (20-30 % de 3D A LA VISTA, al inicio): intro y p15-p9 = New Vegas («# ATLAS:»).
Datos: `misiones.md` (fichas con fuente, 29-dic). La voz NO cita fuentes. Los 15 villanos de fo_malvados_15 no protagonizan nada.
Citas de New Vegas = texto oficial en español; las de Fallout 1, 3 y 4 son paráfrasis (nunca con comillas ni rótulo de cita).
Omitido a propósito: toda rama de suicidio (Danse, Sutton, Frank), edades de menores, la muerte del perro.
NO afirmar: que el Refugio 34 cayó por culpa de Chris · que el Roger real murió · que con Marie sale la cura.
Comentarios (≥ 27-dic; ninguno usado; uno por autor): @gastongarcia9667 (Ugw4-fE6eHxHDta9bCh4AaABAg) p15 ·
  @sebacastillo3973 (UgwWsdOOXwh8_YFud3N4AaABAg) p10 ·
  @oOniichanUwU (Ugwks8_kXTzEsqSO5yV4AaABAg) p8 · @danielsoto4667 (Ugy3BpO2RWkTirEzwgN4AaABAg, CRÍTICA) subs ·
  @alexo175 (UgyI1y5yBh-RJoFHLkp4AaABAg, queja de spoilers, broma amable) p5 · @Gauchito.gil777 (UgyfgMVxZJbIFxLNaux4AaABAg, CRÍTICA) p2 ·
  @albertocanosa873 (UgwbwISpJzwnA_rtYbF4AaABAg) cierre.
Suscripción dentro de un comentario y sin estadística (lección del 28-dic). Promo de canal propio AL FINAL (R06): Tamriel. Guion atemporal (R61).
Ninguna frase manda ESCUCHAR nada: no hay voces del juego prometidas (lección de er_fia_atrocidades, 29-dic).
"""

TITULO = "Las 15 MISIONES más CRUELES de Fallout"
ARCHIVO = "fo_misiones_crueles"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {}
CER_MAX_POR_FRASE = {'intro_0': 0.014, 'p15_1': 0.014, 'p13_0': 0.027, 'p13_1': 0.033, 'p13_5': 0.025, 'p12_0': 0.097, 'p12_4': 0.031, 'p8_3': 0.037, 'p5_1': 0.031, 'p5_4': 0.023, 'p4_1': 0.017, 'p2_5': 0.014, 'p10_3': 0.03}   # 30-dic: cotejadas una por una: solo nombres (Novac, Haversam, Danse, Pheeble, Wernher, Oniichan), «Dr.» y cifras
TAIL_MAX_POR_FRASE = {'p6_2': 1.02, 'p6_4': 1.02, 'p4_2': 1.02, 'p3_4': 1.1, 'cierre_0': 1.05}   # 30-dic: CER 0 y la cola baja a -60 dB o menos: no están cortadas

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
    # ATLAS: la chatarrería de Gibson, al norte de Novac: la anciana llama, el perro corre hacia ella; corte ANTES de cualquier daño
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] Cerca de Novac, una anciana llama a su perro. ¡Toma, Rey! Mami tiene algo para ti. Y Rey viene corriendo.",
        "Lo que tiene para él es la muerte. Tú le acabas de pagar setecientas chapas por su cerebro. [short pause] Y el enfermo era otro perro.",
        "Eso es una misión secundaria. Hasta te da experiencia. Esto es Radio Yermo, y estas son las quince misiones más crueles de Fallout. En la número uno, el regalo es una calavera.",
    ]},
    # ATLAS: REPCONN junto a Novac: los cohetes salen, y un hombre calvo se queda mirando desde abajo
    {"id": "p15", "frases": [
        "Número quince. Vuela conmigo.",
        "En un centro de cohetes, junto a Novac, una secta de necrófagos se quiere ir de este mundo. El mecánico se llama Chris Haversam. A ti te dice pielsuave, con desprecio. Porque él también es un necrófago.",
        "No lo es. [short pause] Es calvo.",
        "Trabajaba con el reactor de su refugio, se le empezó a caer el pelo, y sacó sus conclusiones. Un compañero le dijo que una cosa no tenía que ver con la otra. No hizo caso.",
        "Lo cruel es que toda la secta sabe que es humano. Lo necesitan para despegar. Y el día del viaje lo piensan dejar en tierra, con un premio de consolación: lo nombran santo.",
        "Gastón nos cuenta que, si haces esta misión, luego puedes encontrar una de las naves justo arriba de la cueva del Acechador Nocturno Legendario. Gastón, aun así, llegó más lejos que Chris.",
        "[deadpan] Dos años con la secta, arreglando cohetes, para enterarse de que no venía en la lista de pasajeros.",
    ]},
    # ATLAS: corte del Refugio 34 bajo el mapa: la familia tras la puerta inundada; arriba, los campos; una de las dos luces se apaga
    {"id": "p14", "frases": [
        "Número catorce. Blues Hard Luck.",
        "El refugio que dejó Chris es el treinta y cuatro. Y abajo quedó gente.",
        "Unos campesinos de la República te contratan, porque se les mueren las cosechas. Sigues el rastro de la radiación hasta ese refugio. Adentro, los vecinos ya son necrófagos salvajes.",
        "Y en una terminal hay un mensaje. Mi familia y algunos más están atrapados detrás de esas puertas. Ayuda, por favor.",
        "La solución de los dos problemas está en la misma computadora, y solo alcanza para uno. Cierras los respiraderos, y se salva la cosecha, con la familia adentro. O les pasas el control, y salen vivos, y los campos se pierden.",
        "Si los salvas, acaban en un campo de refugiados. Y su líder te dice que ojalá se hubieran quedado en el refugio.",
        "[deadpan] La República, por cierto, solo te premia si escoges las verduras.",
    ]},
    # ATLAS: mapa del Mojave con los tres perros (Violetta, Lupa, Rey) y la ruta de Freeside a Jacobstown a Novac
    {"id": "p13", "frases": [
        "Número trece. Nothin' But a Hound Dog. La del perro.",
        "El enfermo es Rex, el perro mecánico del Rey, el jefe de los imitadores de Elvis. Le falla el cerebro. Y el doctor Henry te da la receta: otro cerebro. De otro perro.",
        "Hay tres donantes. Violetta, la perra de una jefa de los Maníacos. Lupa, la madre de los perros de la Legión. Y Rey, que vive con la vieja Gibson en una chatarrería. A las dos primeras hay que ganárselas peleando. Al tercero te lo venden.",
        "La anciana te dice que es como de la familia. Pero ya está mayor, y tiene otros perros que cuidar. Setecientas chapas.",
        "Y si eres bueno regateando, gratis. Le dices que a Rey le ofreces casi la inmortalidad. Que si de verdad le va a poner precio. [short pause] Y ella contesta: perfecto.",
        "Rex se cura. Y el jefe más temido de Freeside le habla como a un bebé: ¿le han puesto a mi Rexie un cerebro nuevo?",
        "[deadpan] El perro se llamaba Rey. Y el dueño del otro perro, también. A uno de los dos le fue mejor.",
    ]},
    # ATLAS: el Strip de noche: dos viejitos en una banca, el Ultra-Luxe enfrente, y las chapas que suben
    {"id": "p12", "frases": [
        "Número doce. Pheeble Will.",
        "En una banca del Strip hay dos viejitos, Walter y Ethel. Un magnate, Heck Gunderson, les quitó el rancho. Y vinieron hasta New Vegas a cobrárselo.",
        "El magnate está a unos pasos, en un casino, desesperado. Su hijo desapareció. Lo tienen en un congelador, y es para la cena.",
        "Tú vas y se lo cuentas al viejito. Uno pensaría que se le ablanda el corazón. [short pause] Walter le pone precio al muchacho. Su vida o la de su hijo, dice. En cualquier caso, yo gano.",
        "Regateando, son quinientas por el hijo, mil por el padre, y mil quinientas por los dos.",
        "Y hay una forma más fina. Matas al hijo, dejas las pruebas en la suite de su papá, y avisas a la seguridad. Heck muere acusado de asesinar a la persona que estaba buscando.",
        "[deadpan] Lo dejaron en la ruina. Pero para el paquete familiar, sí le alcanzaba.",
    ]},
    # ATLAS: el cañón de Zion: ella camina delante, el pañuelo de él atrás; Daniel junto a la fogata
    {"id": "p11", "frases": [
        "Número once. Un asunto de familia.",
        "En el cañón de Zion, una comadrona pelea a tu lado. Se llama Nube Despierta. Su marido se fue a proteger a los niños, y no hay noticias. Te pide que le preguntes a Daniel, el misionero, que se pone triste cuando ella lo menciona.",
        "Daniel sí sabe. El marido murió defendiendo a esos niños. Y te pide que no se lo digas.",
        "Así que tú decides: se lo dices, le mientes, o te callas. Y si le mientes, no pasa nada. Ella sigue caminando contigo.",
        "La cuenta llega en el final del juego. Si le mentiste, se entera igual, y pone a parte de su tribu en contra de Daniel. Si le dijiste la verdad, lo perdona. Y se vuelve a casar, con un hombre al que le puso una condición: que no se aleje de casa.",
        "[deadpan] Daniel es misionero. El mandamiento de no mentir le tocaba explicarlo a él.",
    ]},
    # ATLAS: la Villa de la Sierra Madre: el ascensor baja con ella adentro y la luz se queda arriba
    {"id": "p10", "frases": [
        "Número diez. Señales mezcladas.",
        "Seba nos escucha desde Yharnam, y le sorprendió no ver al padre Elijah entre los malvados. Seba, aquí lo tienes. Dando órdenes por radio.",
        "En la Sierra Madre, a Christine la encerraron en una máquina médica que le abrió la garganta. Ya no puede hablar. Contesta con gestos.",
        "Y Elijah te manda bajarla en un ascensor, a un cuarto diminuto, lleno de aparatos que suenan igual que aquella máquina. Ella se niega.",
        "No hace falta amenazarla. Le dices que van a subir, a ver si hay otra manera. Que pase ella primero. [short pause] El juego te describe su cara: sonríe levemente, con alivio, y avanza hacia el ascensor.",
        "Y la mandas abajo.",
        "Tiempo después recupera la voz, y no se le olvidó. Atrapada en esa habitación, a oscuras. Apenas podía respirar, te dice. Y mucho menos gritar.",
        "[deadpan] Hay mentiras que sostienes toda la vida. Esta solo tenía que durar hasta que cerraran las puertas.",
    ]},
    # ATLAS: Cottonwood Cove desde el río: la jaula, los tres collares parpadeando; la ruta de vuelta a Aerotech
    {"id": "p9", "frases": [
        "Número nueve. Left My Heart.",
        "Frank Weathers llora en un campo de refugiados. La Legión se llevó a su esposa y a sus hijos, y él salió corriendo. Te pide que los traigas de vuelta.",
        "Los encuentras junto al río, en Cottonwood Cove. En una jaula, con collares explosivos. El esclavista no te puede decir quiénes son: dice que a los capturados se les quita el nombre.",
        "Pagas trescientas chapas, y le das a ella la buena noticia: vienes de parte de Frank. [short pause] Y se asusta más que con la Legión. ¿Ese hombre sabe dónde estamos? Y yo que pensaba que las cosas no podrían ir peor.",
        "Cuando la Legión los capturó, ya iban huyendo. De él.",
        "Regresas, y Frank quiere saber dónde están. Se lo puedes decir. Y si le dices que murieron, contesta que él no se merecía esto.",
        "[deadpan] Él.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. Lazos de sangre.",
        "Fallout tres. Lucy West no sabe nada de su familia, y te da una carta para ellos. Viven en Arefu, un pueblito encima de un puente roto.",
        "Llegas, y los padres están muertos en su cama, con mordidas en el cuello. Falta el hermano, Ian. Y todos culpan a una banda que se cree vampira, y que vive en el metro.",
        "Oniichan escribe que, con nuestra radio, nunca está solo en los peligrosos túneles del Yermo Capital. Pues hoy menos. Ahí abajo hay vampiros.",
        "Encuentras a Ian. Vivo. Y nadie lo secuestró. ¿Que no entiendes?, te dice. Los maté yo. Los vampiros cargaron con la culpa para protegerlo.",
        "Y falta lo peor. Su hermana ya sabía lo que le pasaba. Le dijo que guardara el secreto, que ella lo iba a ayudar. Y luego se mudó a otro pueblo.",
        "[deadpan] Así que la carta sí era importante. Nada más que llegó tarde.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. El final de Fallout uno.",
        "Tu refugio se queda sin agua, y te mandan por un chip. Lo traes. Te mandan contra los mutantes, y acabas con ellos. Vuelves a casa. Y el Supervisor te está esperando afuera, con la puerta cerrada.",
        "Te da las gracias. Dice que eres un héroe, y que por eso no puedes entrar. Los jóvenes van a querer ser como tú, y se van a ir. Nos salvaste, te dice. Pero nos vas a matar. Lo siento. Te tienes que ir.",
        "Y no sirvió de nada. Muchos se fueron detrás de ti. Y en Fallout dos te cuentan qué pasó con el Supervisor: lo juzgaron por eso, y lo condenaron a muerte.",
        "[deadpan] Es el único empleado del mes al que le cambiaron la cerradura.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. Chapita en un pajar.",
        "Nuka-World, en Fallout cuatro. Sierra Petrovita es la fan más grande de la Nuka-Cola, y quiere terminar un concurso de antes de la guerra. Hay que encontrar las mascotas escondidas del parque. El premio es conocer en persona al inventor.",
        "Lo terminan. Se abre la puerta. Y el inventor está ahí, doscientos años después. [short pause] Bueno. Su cabeza. En un frasco.",
        "John-Caleb Bradberton pidió que lo hicieran inmortal, y el ejército se lo cumplió. El general se burlaba de él: sería una lástima desperdiciar ese ego.",
        "Desde entonces está solo, mirando la misma pared. Y te pide un favor, delante de su fan: que apagues la máquina. Y ella te ruega que no.",
        "Si la apagas, le rompes el corazón a la única que todavía lo quiere. Si no, se queda encendido, para siempre, contestando preguntas sobre refrescos.",
        "[deadpan] Hay ídolos que es mejor no conocer. Y hay otros que es mejor no desenchufar.",
    ]},
    {"id": "subs", "frases": [
        "Interrumpimos la transmisión. En el video de las quince cosas que nunca debes hacer, Daniel escribió que él las hizo todas, porque la voz con IA le cae mal. [short pause] Daniel. Viste el video, tomaste nota, y jugaste horas para llevarme la contraria. En esta radio nadie me había hecho tanto caso.",
        "Si a ti también te cae mal esta voz, suscríbete. Así te enteras primero de qué no hacer.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. Traición ciega. Alexo se quejó de que no avisamos antes de los spoilers. Alexo, el paladín Danse es un sintético. [short pause] Aviso: este video tiene spoilers.",
        "Danse te metió en la Hermandad del Acero, te entrenó, y te enseñó a odiar a los sintéticos. Y un día, el jefe, Maxson, te manda matarlo.",
        "Lo encuentras escondido en un búnker. Y no se defiende. Está de acuerdo con la orden: soy un sintético, así que hay que destruirme. Se lo enseñaron tan bien como a ti.",
        "Si lo dejas vivir, afuera está Maxson. O lo ejecutas tú, o lo hago yo. Con buena labia, consigues que solo lo destierre. Y si la Hermandad lo vuelve a ver, le dispara.",
        "Pero hay algo que no cambia, decidas lo que decidas. Te ascienden. Te dan el rango de Danse, su cuarto, y su servoarmadura.",
        "[deadpan] Las sábanas, supongo que también.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. Mano de obra gratis.",
        "The Pitt, en Fallout tres. Una ciudad de esclavos y de enfermos. Wernher, que se escapó de ahí, te pide que entres a robar la cura. Con ella, los esclavos van a ser libres.",
        "Te dejas encadenar. Peleas en un foso. Llegas al palacio del jefe, abres el laboratorio. [short pause] Y hay una cuna.",
        "La cura es Marie, la hija de Ashur, el jefe de los esclavistas. Es inmune. Wernher lo sabía. ¿Y por qué no te avisó? Porque te habrías puesto a lloriquear.",
        "Así que eliges: o le quitas una bebé a sus padres, o te vas, y dejas a la ciudad encadenada.",
        "En su caja fuerte, Ashur guarda un diario. Está grabado para ella, para dentro de diez años. Dice que ojalá lo esté oyendo sentada en sus rodillas.",
        "[deadpan] Y elijas a quien elijas, los dos bandos te ponen a trabajar en lo mismo. A buscar osos de peluche.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. Oasis.",
        "Al norte del Yermo Capital, donde no crece nada, hay un bosque verde. La gente de ahí adora a un dios que habla. Te dejan pasar a verlo. Y el dios te pide un favor.",
        "Es Harold. Un viejo mutante con un árbol en la cabeza, que echó raíces hace más de veinte años. No se puede mover. Y te pide que lo dejes descansar.",
        "Ya se lo había pedido a sus fieles. Pensaron que era una parábola. Su sacerdote, cuenta Harold, se puede pasar una semana buscándole el significado oculto.",
        "Le puedes hacer caso, o dejarlo ahí. Y hay otra salida. Una niña del pueblo te confiesa a qué le tiene miedo Harold: al fuego. Te lo dice porque cree que eres su amigo.",
        "Y si le dices que no, Harold no se enoja. Se disculpa. ¿Tanto me necesitan? Qué egoísta de mi parte.",
        "[deadpan] Es el único dios de Fallout que habla claro. Y nadie le entendió.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. Producir una mejor cosecha. Para verla, hay que trabajar con el Instituto.",
        "Los Warwick tienen una granja en la Commonwealth. El papá, Roger, bebía todo el día, y no trabajaba. Y un día cambió. Dejó la botella, trabaja hasta la noche, y quiere a sus hijos.",
        "Y su hijo le pregunta otra cosa. Papá, ¿por qué ya no duermes?",
        "Roger no cambió. Lo cambiaron. El Instituto se llevó al verdadero, lo interrogó para aprenderse a su familia, y puso un sintético en su lugar. Para probar semillas de calabaza.",
        "Solo un hombre se dio cuenta: el capataz. Anda diciendo que ese no es Roger. Tiene razón. Y a ti te mandan a callarlo.",
        "Si lo callas, la familia se queda con el mejor papá que ha tenido. Y en una computadora del Instituto está escrita la última etapa del plan: recuperar al sintético, y borrar toda evidencia en la superficie.",
        "Gauchito nos dejó su reseña: que solo decimos cosas obvias. Gauchito, qué alivio que ya supieras lo de las calabazas. Nos lo hubieras contado.",
        "[deadpan] El papá del año, en la Commonwealth, es un experimento agrícola.",
    ]},
    {"id": "p1", "frases": [
        "Número uno. Como la vida debería ser.",
        "Far Harbor. En esa isla hay gente que quiere quemar el refugio de los sintéticos. Y la capitana Avery es la que los calma.",
        "Tú sigues unos recuerdos borrados, hasta el sótano de una fábrica de refrescos. Escarbas, y encuentras a una mujer enterrada. Con ella hay un relicario, y una cinta.",
        "Vuelves al muelle, y se lo enseñas todo a la capitana. Reconoce el relicario. Es suyo, lo perdió en un incendio. [short pause] Entonces le enseñas la calavera.",
        "La mujer del sótano es Avery. La que tienes enfrente es la sintética que la reemplazó. Y no lo sabe. Te dice: yo soy yo. Me acuerdo de todo.",
        "Queda la cinta. Es del día del cambio. Ahí habla la mujer que aceptó tomar el lugar de otra. Y lo que pregunta es por el cuerpo. ¿Tenía que morir? Se ve tan tranquila, ahí acostada.",
        "Era ella. Le dio pena. Y después le borraron también eso.",
        "[deadpan] En catorce misiones te tocó decidir a ti. En esta, ella ya había decidido. Y no se acuerda.",
    ]},
    {"id": "cierre", "frases": [
        "Dime en los comentarios cuál de las quince hiciste sin remordimiento. Alberto confiesa que tenía la costumbre de matar a los locutores de todos los Fallout, pero que a mí me toca la partida con buen karma. Alberto, gracias. Igual voy a cerrar con llave.",
        "Y si te gustan las malas decisiones con dragones, pásate por Crónicas de Tamriel, nuestro canal hermano. Te lo dejo aquí al final.",
        "[deadpan] Esto fue Radio Yermo. Suscríbete. Y si una anciana te vende algo barato, pregunta primero cómo se llama.",
    ]},
]

# ------------------------------------------------------------------ filtro de radio (modo B, nucleo/voz_fx.py → mezcla)
VOZ_FX_DEFECTO = "tinte"                     # los datos: narrador cerca del micrófono con un toque de radio
VOZ_FX = {"intro_2": "radio+sintonia", "subs_0": "radio+sintonia", "subs_1": "radio", "cierre_2": "radio+sintonia"}
for _e in ESCENAS:
    if _e["id"].startswith("p") and _e["id"][1:].isdigit():
        VOZ_FX[f"{_e['id']}_{len(_e['frases']) - 1}"] = "radio"
