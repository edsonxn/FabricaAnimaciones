# -*- coding: utf-8 -*-
"""Runa Caída — «5 atrocidades del Zampaheces que AYUDASTE a cometer» (18-dic-2026). Segundo secundario con la ENMIENDA del
16-dic (canales/formula/runa_caida.md: ángulo «tú» con texto + ≥ 10 pedidos de ≥ 6 autores). Cumple la promesa de Bayle
(guion l. 166: «el Zampaheces ya está a un pedido de entrar»; el pedido llegó el 18-dic). Dossier: dossier.md. Motor SECUENCIA YT
+ Kit Atlas 20-30 % al inicio (sesión vinculada atlas-zampaheces). 21-23 min. Voz el Profeta PLANA. OST oficial. Promo al final:
Crónicas de Tamriel. Lecciones de retención del 16-dic: puesto 5 antes de 2:00, una tarjeta por puesto a media explicación,
votación y suscripción ANTES de la última revelación, sin resumen, terminar en la cita más fuerte.
"""

TITULO = "5 atrocidades del Zampaheces que AYUDASTE a cometer"   # dossier 18-dic: «ayudaste» con texto o mecánica en 5 de 5. B para el A/B: «5 atrocidades del ZAMPAHECES que ignoraste»
ARCHIVO = "er_zampaheces_atrocidades"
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
    recorte_por={   # (izq, arriba, der, abajo) · 18-dic: subtítulos del juego abajo + franjas de cinemática arriba (texto_clips_recorte.json); 075/077/102 = HUD del juego, sin recorte
        "scene-001": (0.000, 0.000, 0.000, 0.150),
        "scene-002": (0.000, 0.000, 0.000, 0.155),
        "scene-003": (0.000, 0.000, 0.000, 0.150),
        "scene-004": (0.000, 0.155, 0.000, 0.175),
        "scene-005": (0.000, 0.000, 0.000, 0.150),
        "scene-006": (0.000, 0.000, 0.000, 0.150),
        "scene-009": (0.000, 0.000, 0.000, 0.150),
        "scene-012": (0.000, 0.000, 0.000, 0.150),
        "scene-013": (0.000, 0.000, 0.000, 0.150),
        "scene-015": (0.000, 0.000, 0.000, 0.150),
        "scene-016": (0.000, 0.000, 0.000, 0.150),
        "scene-017": (0.000, 0.000, 0.000, 0.150),
        "scene-018": (0.000, 0.190, 0.000, 0.175),
        "scene-019": (0.000, 0.150, 0.000, 0.175),
        "scene-021": (0.000, 0.160, 0.000, 0.150),
        "scene-022": (0.000, 0.000, 0.000, 0.150),
        "scene-023": (0.000, 0.000, 0.000, 0.150),
        "scene-024": (0.000, 0.000, 0.000, 0.150),
        "scene-025": (0.000, 0.000, 0.000, 0.150),
        "scene-026": (0.000, 0.165, 0.000, 0.150),
        "scene-027": (0.000, 0.000, 0.000, 0.150),
        "scene-028": (0.000, 0.000, 0.000, 0.150),
        "scene-029": (0.000, 0.000, 0.000, 0.150),
        "scene-030": (0.000, 0.000, 0.000, 0.150),
        "scene-031": (0.000, 0.000, 0.000, 0.150),
        "scene-032": (0.000, 0.000, 0.000, 0.150),
        "scene-033": (0.000, 0.000, 0.000, 0.150),
        "scene-034": (0.000, 0.000, 0.000, 0.150),
        "scene-043": (0.000, 0.000, 0.000, 0.150),
        "scene-045": (0.000, 0.000, 0.000, 0.150),
        "scene-049": (0.000, 0.000, 0.000, 0.150),
        "scene-050": (0.000, 0.000, 0.000, 0.150),
        "scene-054": (0.000, 0.000, 0.000, 0.170),
        "scene-061": (0.000, 0.000, 0.000, 0.190),
        "scene-062": (0.000, 0.000, 0.000, 0.150),
        "scene-063": (0.000, 0.000, 0.000, 0.150),
        "scene-064": (0.000, 0.000, 0.000, 0.150),
        "scene-065": (0.000, 0.000, 0.000, 0.150),
        "scene-066": (0.000, 0.000, 0.000, 0.150),
        "scene-068": (0.000, 0.000, 0.000, 0.150),
        "scene-069": (0.000, 0.000, 0.000, 0.150),
        "scene-073": (0.000, 0.000, 0.000, 0.150),
        "scene-079": (0.000, 0.000, 0.000, 0.190),
        "scene-082": (0.000, 0.000, 0.000, 0.150),
        "scene-083": (0.000, 0.000, 0.000, 0.155),
        "scene-084": (0.000, 0.000, 0.000, 0.155),
        "scene-085": (0.000, 0.000, 0.000, 0.150),
        "scene-086": (0.000, 0.000, 0.000, 0.150),
        "scene-087": (0.000, 0.000, 0.000, 0.150),
        "scene-088": (0.000, 0.000, 0.000, 0.150),
        "scene-089": (0.000, 0.000, 0.000, 0.150),
        "scene-090": (0.000, 0.000, 0.000, 0.150),
        "scene-091": (0.000, 0.000, 0.000, 0.150),
        "scene-092": (0.000, 0.000, 0.000, 0.150),
        "scene-093": (0.000, 0.000, 0.000, 0.150),
        "scene-094": (0.000, 0.000, 0.000, 0.150),
        "scene-095": (0.000, 0.000, 0.000, 0.150),
        "scene-096": (0.000, 0.000, 0.000, 0.150),
        "scene-097": (0.000, 0.000, 0.000, 0.150),
        "scene-098": (0.000, 0.000, 0.000, 0.150),
        "scene-103": (0.000, 0.000, 0.000, 0.150),
        "scene-104": (0.000, 0.000, 0.000, 0.150),
        "scene-105": (0.000, 0.000, 0.000, 0.150),
        "scene-106": (0.000, 0.000, 0.000, 0.150),
        "scene-107": (0.000, 0.000, 0.000, 0.150),
        "scene-110": (0.000, 0.175, 0.000, 0.155),
        "scene-111": (0.000, 0.000, 0.000, 0.155),
        "scene-112": (0.000, 0.180, 0.000, 0.155),
        "scene-113": (0.000, 0.180, 0.000, 0.155),
        "scene-114": (0.000, 0.175, 0.000, 0.155),
        "scene-115": (0.000, 0.000, 0.000, 0.150),
        "scene-116": (0.000, 0.000, 0.000, 0.150),
        "scene-117": (0.000, 0.000, 0.000, 0.150),
        "scene-118": (0.000, 0.000, 0.000, 0.155),
        "scene-119": (0.000, 0.000, 0.000, 0.150),
        "scene-120": (0.000, 0.000, 0.000, 0.150),
        "scene-121": (0.000, 0.000, 0.000, 0.150),
        "scene-122": (0.000, 0.000, 0.000, 0.150),
        "scene-123": (0.000, 0.000, 0.000, 0.150),
        "scene-124": (0.000, 0.000, 0.000, 0.150),
        "scene-125": (0.000, 0.000, 0.000, 0.150),
        "scene-130": (0.000, 0.180, 0.000, 0.155),
        "scene-131": (0.000, 0.000, 0.000, 0.150),
        "scene-132": (0.000, 0.000, 0.000, 0.150),
        "scene-133": (0.000, 0.000, 0.000, 0.150),
        "scene-127": (0.000, 0.000, 0.000, 0.170),   # 18-dic: cEw6@382 «No... I am... the Dung Eater»
        "scene-134": (0.000, 0.000, 0.000, 0.150),
        "scene-139": (0.000, 0.000, 0.000, 0.150),
        "scene-140": (0.000, 0.000, 0.000, 0.150),
        "scene-142": (0.000, 0.000, 0.000, 0.150),
        "scene-143": (0.000, 0.000, 0.000, 0.180),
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


# Guion v1 (18-dic). Nombres es-ES del dossier: Zampaheces, Mesa Redonda, Maldición del semillero, Llave de la prisión de las
# alcantarillas, Subsuelo de los marginados, Leyndell, Afueras de la capital, foso de la muralla, Trasno Terrible (Granuja),
# Cabaña del marisquero, Gambón cocido, Mansión fortificada, Mansión del Volcán, Elphael, Catedral de los Desamparados,
# Alcoba de la reina, Roderika, Runa reparadora de la Maldición de los Caídos, Casco/Armadura de augurio, Espada de Milos.
# Citas es-ES verificadas ([EG]/[ES-wiki]): Llave de la prisión, Maldición del semillero, Máscara de hierro de granuja,
# 2.ª mitad de la Runa reparadora, Casco y Armadura de augurio, narración del final. DIÁLOGOS (Zampaheces, Trasno, Roderika):
# ES NO VERIFICADO → la voz TRADUCE y la tarjeta enseña el original EN (como en Bayle/Midra).
# NO decir (ya contado o sin fuente): la Marioneta («asesinó a miles…»), la Poción de Seluvis/Nepheli, la 1.ª mitad de la runa
# («…serán sus pústulas», Sinluz l. 221), el Párvulo maldito (Morgott/Godfrey), quién ató al Zampaheces a la silla, la película
# de A24, nada de Gideon salvo que su estudio está al lado. Nunca «ya lo contamos en…» (pierde retención, lecciones 16-dic).
# Comentarios (§R18/§R46/§R74; publica 20-dic → ventana desde el 10-dic; ninguno citado antes, revisado con `yt comentarios`):
# @josemanueltorresgrande2642 UgzGcxTT-Kn-7WiAhAZ4AaABAg (introb, el pedido que faltaba) · @Brianh3478 Ugzpxy-BEYSrA_RMqzp4AaABAg
# (p5b) · @the-rich UgyvmtyKuzTrP_3wLjt4AaABAg (p4b) · @CesarIvan74 UgxqAn9pqB_3rIrUAKN4AaABAg (p3c, burla a su lógica) ·
# @Okami_Bepbop UgzCXT3hRIKs9YhaL5B4AaABAg (p3c) · @scarlettenorio6811 Ugz97qcbvRpL8TUu1Ud4AaABAg (p2b) · @CarlosGarcias-l6x
# Ugx6Vh6x-5s15CiGb1J4AaABAg (p1) · @joseluisdelavegaestrada5503 Ugym4cwk5JtNniXYaS94AaABAg + @demoledor9051
# UgxXPqbxIEE-nfRQbf14AaABAg + @wolfDS0998 UgwA8JFzR6mt1shnOdB4AaABAg (cierre, pedidos con cariño). Críticas reales nuevas en la
# ventana: ninguna (las de la IA ya se usaron) → solo una burla (César), §R18 enmienda 5-dic: si faltan, se ponen menos.
ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "Lo viste en el primer minuto del juego. Antes de crear a tu personaje. Antes de elegir tu clase. Un hombre colgado de una cadena, a contraluz, en una horca.",
        "La cinemática lo presenta con dos palabras: el repugnante. [short pause] Y casi nadie se acuerda de él, porque la siguiente vez que lo ves está sentado en el suelo de un cuarto cerrado, en la Mesa Redonda, rodeado de cadáveres. Y no te ataca.",
        "No puede. Hay algo que lo detiene. [short pause] Y ese algo que lo detiene, al final del camino, se lo quitas tú con tus propias manos.",
    ]},
    {"id": "introb", "frases": [
        "Hoy, cinco atrocidades del Zampaheces. El asesino que no se conforma con matar: siembra algo en los cadáveres para que sus almas nunca vuelvan a casa.",
        "Y en las cinco hay alguien más. Alguien que le abrió la puerta, le llevó lo que pedía, y acabó haciendo con sus propias manos lo que él no podía hacer. [short pause] Lleva tu equipo.",
        "En el video de Bayle dijimos que el Zampaheces estaba a un solo pedido de entrar. Y José Manuel lo mandó al día siguiente, con cinco caritas llorando. José Manuel, el pedido que faltaba fue el tuyo. Lo que pase a partir de aquí también es culpa tuya.",
    ]},
    {"id": "introc", "frases": [
        "Empezamos donde empieza todo. En el único sitio donde estaba quieto.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. [short pause] La tregua que rompiste.",
        "La Mesa Redonda es el refugio de los Sinluz. Ahí duermes, compras, mejoras tus armas. Y al fondo, junto al estudio de Gideon, hay una puerta que no se abre. Se abre sola cuando tocas un lugar de gracia en la Meseta Altus.",
        "Detrás hay una biblioteca. Y al fondo de la biblioteca, cadáveres apilados. Encima de ellos, un fantasma rojo, sentado en el suelo. La primera vez te desprecia y te pide que te vayas.",
        "Casi todo el mundo se va. Pero si le hablas otra vez, te explica por qué no te ha matado ya. [serious] Te pedí que no me molestaras. Da gracias a la paz de la Mesa Redonda. Es lo único que te salva de la muerte y de la profanación.",
        "Lo único. En la Mesa Redonda no se pelea. Esa es la regla. Y el Zampaheces la respeta, no por respeto, sino porque no le queda otra. [short pause] Está ahí atrapado, como un perro atado en la puerta de una casa.",
        "Y entonces llegas tú. Con algo en la bolsa que recogiste de un cadáver, sin saber qué era. Una Maldición del semillero. Y en cuanto entras, la huele.",
        "[serious] Espera. Has sentido la maldición. La huelo en ti. Mi semillero está maduro y esperando. Ha sido un respiro muy breve, eso tengo que decirlo. Ahora ve y libera mi carne. Está encerrada en la prisión de las alcantarillas, bajo la capital.",
        "Un respiro breve. Para él, la paz de la Mesa Redonda era una pausa en su trabajo. [short pause] Y la pausa la terminaste tú, con un objeto que ni siquiera habías leído.",
    ]},
    {"id": "p5b", "frases": [
        "Te da una llave. La Llave de la prisión de las alcantarillas. Su descripción empieza con una palabra: asquerosa. Asquerosa llave recibida del Zampaheces. Abre la puerta de la prisión que parece haber en las alcantarillas del subsuelo de Leyndell.",
        "Y aquí viene lo que casi nadie escuchó. En la misma Mesa Redonda está Roderika, la chica que sobrevivió al taller de injertos de Godrick. Si eliges la opción de contarle algo, te dice que lo oye desde allí.",
        "[serious] Oigo los aullidos de los espíritus que temen una maldición. Tanto sufrimiento, infligido a quién sabe cuántas almas. Ni siquiera el injerto causó algo así. Deberías mantenerte alejado.",
        "Lo dice ella. La que vio cómo injertaban a sus compañeros. Para Roderika, lo que hay detrás de esa puerta es peor que eso. [short pause] Y te dijo que te alejaras.",
        "Brian nos escribió que le encanta cuando contestamos a la gente con cosas del juego, y que como no va leyendo cada objeto, aquí se entera del lore. Brian, esta es para ti: Roderika te lo dijo en voz alta, sin que tuvieras que leer nada. Y aun así, casi todos nos guardamos la llave.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. [short pause] La firma.",
        "Para seguir con su historia necesitas más Maldiciones del semillero. Y el juego te las va dejando en cadáveres, repartidos por el mapa. En la capital. En la Mansión del Volcán. En Elphael, el tutor del Árbol Hierático.",
        "Las recoges como quien recoge runas. Pero fíjate en cómo están esos cadáveres. [short pause] Casi todos están sentados en una silla. Y algunos, atados a ella.",
        "No es un decorado al azar. Es una firma. El Zampaheces no deja los cuerpos tirados donde caen. Los sienta. Los ata. Y luego hace su trabajo con calma.",
        "La descripción de la Maldición lo cuenta en español sin rodeos. [serious] Maldición aparecida en un cuerpo eliminado y profanado por el Zampaheces. Se trata de una plaga que afecta a los cuernos de los augurios. El Zampaheces cultiva la maldición del semillero en los cadáveres.",
        "Cultiva. [short pause] No dice que los mata. Dice que los cultiva. Para él un cadáver es tierra, y la maldición es lo que siembra. Por eso se llama semillero.",
        "Hasta su nombre lo delata. En japonés se llama el abominable comeheces. Y esa palabra, abominable, comparte su primer carácter con el nombre de los augurios, los nacidos malditos. [short pause] Desde el nombre, el juego ya lo pone del lado de los que quiere fabricar.",
    ]},
    {"id": "p4b", "frases": [
        "Ahora, el detalle que casi nadie vio. La Mesa Redonda no es un edificio cualquiera. Es una copia de la Mansión fortificada de Leyndell, la que cruzas en la capital. Las mismas salas, el mismo trazado.",
        "Y si en la Mansión fortificada vas hasta el final de la biblioteca, justo en la sala que equivale a su cuarto en la Mesa Redonda, encuentras un cadáver. Atado a una silla. Con una Maldición del semillero encima.",
        "El fantasma de la Mesa Redonda está sentado en la copia de una habitación donde, en el mundo real, dejó un muerto atado. [short pause] Como si no se hubiera movido nunca.",
        "Y hay dos más en Elphael. El Árbol Hierático de Miquella fue el refugio de los marginados, de los que nadie quería. Esas dos maldiciones están ahí lo liberes o no. Es decir, ya había pasado por ahí antes de conocerte. Fue a matar al único sitio que acogía a los repudiados.",
        "Y tú las recoges. Las cinco. Porque la misión lo pide. Le quitas a cada muerto lo que él le sembró, y se lo llevas de vuelta, como quien devuelve la cosecha al granjero.",
        "Rich nos escribió desde Brasil que está aprendiendo español con estos videos, y que le impresionó el guion y la narración. Rich, muchas gracias. Y aquí va la palabra del día: semillero. Un lugar donde se siembra algo para que crezca. Ojalá la aprendas con un ejemplo mejor que este.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. [short pause] Sal de tu cárcel.",
        "Con la llave en la mano bajas a las alcantarillas de Leyndell, al Subsuelo de los marginados. Un laberinto de túneles, flores que te duermen y augurios encerrados que nadie quiere ver. Al fondo, pasada una mano gigante enterrada, hay una celda.",
        "Dentro está su cuerpo. El de verdad. Dándose cabezazos contra la pared. Y en cuanto te acercas, grita.",
        "[serious] ¡Sácame! ¡Sácame de aquí! ¡Tengo que comer más! ¡Profanar más! Todo lo que te importa. Por generaciones. ¡Soy el Zampaheces! El azote de los vivos.",
        "Hasta aquí no hay nada que no sepas ya: es un loco encerrado en una celda. Pero el juego te da a elegir. Y la opción de liberarlo no se llama abrir la puerta. Se llama, literalmente, sal de tu cárcel.",
        "Y si la eliges, antes de salir, te explica lo que va a hacer. Con calma. Sin gritar.",
        "[serious] Ya llevo aquí bastante tiempo. Volveré a matar. Y profanaré cada cadáver con cuidado. Para asegurarme de que, cuando renazcan, estén malditos. Ellos, y sus hijos, y los hijos de sus hijos, por siempre jamás.",
    ]},
    {"id": "p3b", "frases": [
        "Te lo dijo. Antes de salir, te leyó su plan. Y tú le abriste.",
        "Cuando vuelves a la Mesa Redonda, el cuarto está vacío. Y Roderika se ha dado cuenta. Ya no oigo las voces de los espíritus. El Zampaheces debe de haberse ido de la Mesa Redonda. Solo rezo para que no pase nada malo.",
        "En su sitio ha dejado un mensaje. [short pause] Te profanaré a ti después. Ven al foso de la muralla.",
        "Y lo peor no es eso. Después de liberarlo, su señal de invocación aparece en dos de las peleas más importantes del juego. Contra Mohg, en la Catedral de los Desamparados. Y contra Morgott, en la Alcoba de la reina.",
        "Puedes llamarlo y puedes pelear a su lado, como si fuera uno más. Contra Morgott, el rey de los augurios, que pasó la vida protegiendo el Árbol Áureo, tienes al asesino que quiere que todos nazcan malditos cubriéndote la espalda. [short pause] Y el juego no te recuerda a quién estás llamando.",
        "Si lo matas cuando te invade, te deja su espada. La Espada de Milos, hecha con la columna de un gigante. Su descripción dice que Milos era pequeño para ser un gigante, por lo que se consideraba que estaba mancillado y que era terriblemente grotesco. [short pause] Hasta su arma está hecha de alguien a quien los demás despreciaron.",
    ]},
    {"id": "p3c", "frases": [
        "Okami nos escribió que Millicent solo tiene una atrocidad: invadirnos mientras intentamos no morir en el pantano. Okami, el Zampaheces también invade. Pero él tiene la decencia de avisarte por escrito, y de decirte dónde.",
        "Y César nos escribió: Runa caída, eres mi fan, mándame un saludo. César, el orden es al revés. Los fans piden saludos. Los que los mandan son a los que admiran. [short pause] Pero no queremos que quedes mal. Un saludo, César. De parte de tu fan.",
        "Y ahora, el foso de la muralla. Porque ahí te espera alguien a quien seguramente le compraste la cena.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. [short pause] El que vendía gambones.",
        "En Liurnia, en la Cabaña del marisquero, hay un tipo grandote con una máscara de hierro. Te vende Gambones cocidos y Cangrejos cocidos. Le dicen el Granuja, y su nombre es Trasno Terrible. Es un ladrón, un preso, un tramposo. Y es de los personajes más queridos del juego.",
        "Si le compras gambones, Trasno se muda. Termina en las Afueras de la capital, junto al foso de la muralla de Leyndell. Ahí sigue vendiendo su marisco. Y si le preguntas, te cuenta algo que no le contó a nadie.",
        "[serious] ¿Has oído hablar del Zampaheces? Es un loco. Va a por todos. Los maldice. Si lo ves, mantente bien lejos. Estuve en la misma cárcel que él. Es un monstruo dejado de la mano de los dioses. No un matón de poca monta como yo.",
        "Y luego sigue. [serious] Mata a la gente y maldice sus almas. Les hace de todo a los cadáveres, para que sigan malditos para siempre. Nunca he visto nada más asqueroso. Y nunca he tenido más miedo. Me quedé clavado en el sitio. Mientras le hacía todo eso a mi amigo.",
        "Trasno lo vio. Vio al Zampaheces profanar a un amigo suyo en la cárcel, y no pudo moverse. [short pause] Y te lo cuenta para que tú no cometas el mismo error.",
    ]},
    {"id": "p2b", "frases": [
        "Si ya lo habías liberado, Trasno lo sabe, y te lo dice asustado: lo he vuelto a ver aquí, y he visto lo que les hace a los cuerpos. Era él, sin duda. Ese monstruo anda rondando por aquí.",
        "Te vas. Descansas. Vuelves. [long pause] Y Trasno está atado a una silla.",
        "La misma silla. La misma firma. El hombre que te vendía la cena, profanado, a la orilla del foso. Y todavía habla. Bien merecido me lo tengo. Un final apropiado para un desgraciado con grandes ideas.",
        "[serious] Ayúdame, amigo. No quiero que me maldigan. Déjame morir. No quiero vivir así. Por favor.",
        "En japonés la frase es otra. Trasno no dice que no quiere vivir así. Dice: morir está bien, pero esta vez quiero nacer como es debido. [short pause] Un ladrón que sabe que va a renacer, y lo único que pide es nacer limpio la próxima vez.",
        "De su cuerpo sale una Maldición del semillero. Y su máscara, la Máscara de hierro de granuja, dice que lo volvió mucho más amenazante, y que le ayudó a conseguir lo que quería. No obstante, también es un reflejo de su vacío.",
    ]},
    {"id": "p2c", "frases": [
        "Ahora cuenta. Trasno se mudó al foso porque tú le compraste gambones. Si no se los compras hasta acabar con el Zampaheces, Trasno sobrevive. El Zampaheces salió porque tú le abriste la celda, después de que Trasno te pidiera que te alejaras. [short pause] Y la maldición que sale de su cuerpo, ¿a quién se la llevas?",
        "Al Zampaheces. Es una de las cinco que necesitas. Le das el alma de tu amigo al hombre que lo mató.",
        "Scarlet nos escribió: al fin, gracias Profeta, Gran Runa. Scarlet, gracias a ti. Y que conste: a ti el Profeta te da las gracias. A Trasno solo le dimos gambones.",
    ]},
    {"id": "p1", "frases": [
        "Número uno. [short pause] Tú eres el Zampaheces.",
        "Después de lo de Trasno, el Zampaheces te invade ahí mismo, en el foso. Y si lo vences, vuelve a la Mesa Redonda, a su cuarto. Ya no te desprecia. Ahora te mira distinto.",
        "[serious] Ahí estás. Rechazaste mi bendición. Aunque la maldición se agita dentro de ti. Nadie lo había conseguido antes. ¿Cómo?, pensé. Y entonces lo entendí. Que tú eres, de hecho, yo. Y yo soy el Zampaheces. Es mi carne la que debe recibir la bendición.",
        "Tú eres yo. [short pause] Para él no eres un enemigo que lo venció. Eres el único que puede terminar su trabajo.",
        "Y te pide algo. [serious] Dame tu bendición. Profana mi carne con la maldición del semillero. Una y otra vez. Hasta que esté hecho. Hasta que se forme un anillo maldito que algún día profane la Orden misma.",
        "Vuelves a la celda. Su cuerpo ya no se da cabezazos. Ahora está sentado. Atado a una silla. [short pause] Como Trasno. Como los cadáveres de la capital. Como su firma. Y la única opción que te da el juego es usar la maldición del semillero.",
        "Una vez. Sales. Vuelves a entrar. Otra vez. Cinco veces. [short pause] Lo que él les hizo a incontables cadáveres, ahora lo haces tú con el suyo. Él no puede hacerlo solo. Por eso te necesitaba.",
        "Carlos nos escribió que cada vez que juega arrasa con todo, que en este juego no hay inocentes. Carlos, tienes razón. Y en este video, el menos inocente de todos lleva tu nombre.",
    ]},
    {"id": "cierre", "frases": [
        "Antes de la última parte, la fila. José Luis espera a Parches, y quiere que sea el mejor de todos. Demoledor nos recuerda que nos faltan las atrocidades de Sellen. Y Wolf espera atrocidades en Bloodborne. Wolf, aquí no hay sangre de Yharnam, pero lo apuntamos con cariño.",
        "Dinos en los comentarios quién va ahora: Parches, Sellen o Rennala. Cada comentario se lee, uno por uno, y con ellos se decide lo que viene. Y si este video te hizo mirar distinto a la Mesa Redonda, suscríbete. Estamos en mil novecientos. Faltan cien para los dos mil.",
    ]},
    {"id": "p1b", "frases": [
        "Ahora sí. Cuando terminas, el Zampaheces muere en la silla. Y te deja la Runa reparadora de la Maldición de los Caídos. Su descripción termina con una línea que casi nadie leyó hasta el final.",
        "[serious] Si la Orden se profana al completo, la profanación ya no será tal, y por cada maldición habrá una bendición maldita. [long pause] Si todo está maldito, nada lo está, y ese era su plan desde el principio.",
        "Y ya te había hecho las cuentas. [serious] He matado a incontables. Y he profanado a incontables. Pronto darán fruto. Cientos renacerán malditos, y tendrán miles de hijos malditos, que tendrán decenas de miles más. Y algunos nacerán como yo, y matarán, y profanarán, y bendecirán en mi lugar. Necios podridos. Mi destino era el más grande, el más brillante de todos.",
        "En japonés, esa última palabra no es destino. Es guía. La misma palabra de la Guía de la Gracia, la luz dorada que te señala el camino durante todo el juego. [short pause] Él también se sentía guiado.",
        "Al recargar, junto a su cuerpo, está su armadura. El Casco de augurio dice que recuerda a un augurio con los cuernos cortados. El corazón de un augurio atrapado en un cuerpo humano. No podría haber una existencia más cruel. ¿Qué importa, pues, si la maldición puede con todo?",
        "Y la Armadura de augurio lleva un medallón en forma de sol. Representa tanto a la guía que vio en su momento como al Círculo al que esta un día conducirá. [short pause] El Círculo al que conduce es el que reparas tú, con su runa.",
        "Y en la Mesa Redonda, Roderika ya no oye las voces. Pero algo es distinto. Casi estoy segura de que los espíritus han escapado de su encierro. [long pause] ¿Tuviste tú algo que ver?",
        "Si te gustan los secretos que el juego no te cuenta, en Crónicas de Tamriel, nuestro canal hermano, hacemos lo mismo con Skyrim. Te lo dejo aquí al final.",
        "Tú le abriste la celda. Tú le llevaste las maldiciones. Tú las usaste. Y él lo dijo antes que nadie. [long pause] Tú eres, de hecho, yo.",
    ]},
]

# 18-dic: umbrales por frase = FALSAS ALARMAS comprobadas en eval.json (Whisper escribe zampajeses/San Pajeses/Zampaeses,
# Roderica/Gauderica, Bale, Godric, Seyen, Renala, Demonedor; la frase dice lo que dice el guion). Los gaps largos son los
# [short pause]/[long pause]; las colas > 1 terminan bien en la transcripción. Permiso permanente del usuario (11-dic).
CER_MAX_POR_FRASE = {"introb_0": 0.02, "introb_1": 0.02, "introb_2": 0.02, "p5_4": 0.02, "p5b_1": 0.02, "p4_3": 0.02, "p4_4": 0.02,
                     "p3_3": 0.02, "p3b_1": 0.02, "p2_3": 0.02, "p2_5": 0.02, "p2c_0": 0.02, "p2c_1": 0.03, "p2c_2": 0.02,
                     "p1_0": 0.08, "p1_1": 0.02, "p1_2": 0.025, "cierre_0": 0.02, "cierre_1": 0.02, "p1b_0": 0.02, "p1b_6": 0.035}
GAP_MAX_POR_FRASE = {"introb_1": 1.05, "p5_4": 0.9, "p2_4": 0.9, "p2_5": 1.05, "p2c_0": 0.7, "p1_0": 0.8, "p1_2": 0.7, "p1b_6": 1.45}
TAIL_MAX_POR_FRASE = {"p3_2": 1.18, "p3_6": 1.06, "p2_1": 1.05, "p2_4": 1.12, "p2c_2": 1.12, "p1_2": 1.06, "p1_5": 1.06,
                      "cierre_1": 1.05, "p1b_6": 1.42}