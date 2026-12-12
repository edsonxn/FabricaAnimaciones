# -*- coding: utf-8 -*-
"""GUION — «Los 20 DIÁLOGOS de Skyrim que cambian por lo que HICISTE» (Crónicas de Tamriel, escrito el 11-dic-2026; ATEMPORAL, R61).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Tamriel) + KIT ATLAS 3D ≤ 30 % al inicio (§R64; sesión
atlas-dialogos). Datos de investigacion.md (subagente Opus, citas EN y condiciones leídas en UESP el 11-dic). Las citas en la voz
son TRADUCCIÓN NUESTRA (no se verificó el doblaje castellano): en pantalla, la cita EN original de UESP. La voz NO cita fuentes (R22)
y nunca dice «escucha» (las frases no se reproducen con el audio del juego; si un clip trae la línea audible, mejor).
Voz: SOLO EL PROFETA, texto tal cual. 2 599 palabras (≈ 19 min, como tesoros: 2 622 → 19:25).
GANCHO = guardia + armadura Penitus Oculatus (p9; señal KriK «si asesinas al emperador»); cierre p1 Galmar/Ulfric en Sovngarde.

COMENTARIOS (≤ 10 días al 13-dic; ninguno ✗; `fab.py yt repetidos tes_dialogos_cambian`). Tarjetas DENTRO del punto:
  agradecimientos: @soltecno1 (p20) · @cesarurena189 pedido esposas (p14) · @benjaminmolina1936 (p12) · @spatandeacero (entrada cr1)
  · @kurayaxblack557 (p7) · @DanielMeneses-ot9hy (p6, ALMSIVI) · @CesarGarcia-pq9xy (p5, Rigel);
  críticas con burla a SU lógica: @oldmandan4244 (cr1, cinco insultos sin un dato; «falso») · @elmagodragon (cr2, «te ardes rápido con
  los comentarios» y ese día dejó cinco, uno con su propia serie);
  pedidos (broma amable): @locodelcocoenrique.m.b170 (subir de nivel) y @La0rdenXII (mods), en el cierre.
  Descartado: @Dovahkid14 («la 18 es falsa»): UESP Light Armor «armor skill increases are based on incoming damage» → tiene parte de razón.
Campaña antes del top 7: «más de seis no suscritos por cada suscriptor» (281 477 / 43 344 = 6,5; métricas 11-dic) · 7 690 → 10 000.
Promo de canal propio AL FINAL (R06): Radio Yermo (tesoros llevó Runa Caída).
LO QUE NO SE DICE: nombres ES sin verificar (Aegisbane, clan Shatter-Shield, Vulwulf Snow-Shod, Ragged Flagon) → se describen.
"""

TITULO = "Los 20 DIÁLOGOS de Skyrim que cambian por lo que HICISTE"
ARCHIVO = "tes_dialogos_cambian"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {}   # ElevenLabs: texto tal cual (12-nov); solo se añade un nombre que se OIGA mal al revisar

# 11-dic: transcripciones de las 3 tomas leídas una a una; solo difieren nombres propios (Elsweyr/Elsewhere, Jorrvaskr, Morthal/Falion,
# esnobismo, Oldmandan, Harkon, Neloth/Nelod, Shor/sure, Tsun/Zoom/Zun, Kuray, ALMSIVI) y cifras en dígitos
CER_MAX_POR_FRASE = {"p20_4": .035, "p17_1": .045, "p17_2": .03, "cr1_2": .025, "p16_3": .045, "p15_0": .035, "p15_4": .015,
                     "p7_4": .015, "p6_0": .075, "p6_4": .015, "p3_4": .06, "p2_0": .13, "p2_1": .02, "p19_3": .02}
# terminan hablando hasta el final y la transcripción acaba completa
TAIL_MAX_POR_FRASE = {"p19_3": 1.3, "p14_5": 1.1, "p3_4": 1.1, "p17_1": 1.3}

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
                            "Ambou", "StraightUpIrish", "Imperial Knowledge", "Unique Fantasy Battles", "FudgeMuppet", "Camelworks NEW", "Systill", "VGM Vega", "Anna Castiglioni", "Mike Is Modding", "ARCTIC", "Swtor Nerd Gaming", "Magicka Addict", "StillLearning1981", "Leminox", "Master Neloth", "Ritchromatic", "TheGrizzlyNinja", "Pysix", "ThePostalGamer", "Jim", "Gaming 2 Relax"]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Skyrim (Jeremy Soule; armar_musica_ost.py), sin pistas con canto

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] En Skyrim puedes matar al Emperador, quitarle la armadura a uno de sus guardaespaldas, y pasearte con ella por la ciudad.",
        "Y un guardia te para, te mira de arriba abajo, y te dice: «¿Eres de la escolta del Emperador? No eres muy bueno en tu trabajo, ¿verdad?».",
        "Hoy, veinte diálogos de Skyrim que cambian por lo que hiciste. Frases que están en el juego, y que casi nadie ha oído, porque solo salen si juegas en un orden raro.",
        "[sarcastic] Y quédate hasta el número uno: dos hombres que mataste te esperan en el más allá, y uno de ellos todavía tiene algo que decirte.",
    ]},
    {"id": "p20", "frases": [
        "Número veinte: Hadvar sabe perfectamente de dónde vienes.",
        "Al principio del juego, al bajar de la carreta en Helgen, Hadvar lee la lista de presos y te pregunta quién eres. Su frase cambia con tu raza. Hay diez.",
        "A un nórdico: «Escogiste mal momento para volver a casa, pariente». A un elfo oscuro: «¿Otro refugiado? Los dioses de verdad abandonaron a tu pueblo».",
        "Y luego viene el pésame. Al nórdico le dice: «Al menos morirás en tu tierra». A los demás les promete devolver sus restos a su provincia.",
        "[deadpan] El Imperio tiene presupuesto para mandar tu cadáver hasta Elsweyr. Pero no para revisar la lista de presos. Tú no estabas en ella, y te ejecutan igual.",
        "Soltecno nos contó que de los tesoros del video anterior solo había encontrado la espada de la Cuchilla, y que ya tiene excusa para otra partida. Soltecno, aquí tienes nueve más: una por cada raza.",
    ]},
    {"id": "p19", "frases": [
        "Número diecinueve. Brynjolf te cuenta las monedas.",
        "En el mercado de Riften, Brynjolf te para con una oferta de trabajo. Lo que te dice primero depende de cuánto oro llevas.",
        "Con quinientas monedas o más: «Nunca has trabajado honradamente un día en tu vida, con todo ese dinero encima, ¿eh?». Con menos: «¿Andas un poco corto de bolsillo?».",
        "Y si en ese primer encargo arreglas el asunto a cuchilladas, te regaña: «¿Estás loco? ¡Esto no es la Hermandad Oscura! Aquí no matamos a nadie, nunca».",
        "[deadpan] Brynjolf no adivina nada: cuenta. Es el único ladrón de Skyrim que hace una auditoría antes de robarte.",
    ]},
    {"id": "p18", "frases": [
        "Número dieciocho. El nórdico que te quita la patria.",
        "En La Abeja y el Aguijón, la posada de Riften, hay un nórdico con la jarra en la mano y mucho odio por el Imperio. Si eres nórdico, te abraza: «¡Un hermano! Confío en que le estés plantando cara al Imperio».",
        "Si eres imperial: «Sé breve; solo aguanto tu peste un rato». Y te despide con un insulto.",
        "Lo escondido: para el juego, el vampirismo cuenta como una raza aparte. Si eres nórdico y te muerde un vampiro, este hombre, y otro en Falkreath, dejan de reconocerte como nórdico.",
        "[deadpan] Te muerde un vampiro, y Skyrim te quita el pasaporte. Ni un trámite. Ni una ventanilla.",
    ]},
    {"id": "p17", "frases": [
        "Número diecisiete. Aela no quiere curarse.",
        "En Jorrvaskr, con los Compañeros, ya sabes que el Círculo son hombres lobo. Farkas y Vilkas quieren curarse. Kodlak también. Pregúntale a Aela.",
        "«¿Cura? Ja. Hablas como el viejo. No es una maldición: nos hace los mejores cazadores de esta tierra».",
        "Y si además eres vampiro, y sigues en los Compañeros, Aela te mira y suelta: «Algo ha cambiado en las lunas, hermano».",
        "[deadpan] Es la única del Círculo que leyó la letra pequeña de la maldición. Y le gustó.",
    ]},
    {"id": "cr1", "frases": [
        "Spatandeacero dice que la edición ha mejorado una barbaridad. Gracias. Ahora, el que no está de acuerdo.",
        "Oldmandan nos escribió que somos ignorantes, estúpidos, y otras tres cosas que no pasarían el filtro de un guardia de Carrera Blanca. Y que todo esto es falso.",
        "[deadpan] Oldmandan, en Skyrim los diálogos cambian según lo que hiciste. El tuyo no: cinco insultos seguidos, con la misma estructura. Hasta Nazeem tiene más variedad. Y falso: cada frase de este video está en el juego. Tu comentario no trae ni una que se pueda comprobar.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. Isran y el pequeño accidente.",
        "Llegas al Fuerte de la Guardia del Alba, el cuartel de los cazavampiros, en la Grieta, cerca de Riften. Casi todos entran humanos. Pero si ya eres vampiro, se abre una misión que solo existe para ti.",
        "Isran, el jefe, te mira y dice: «Parece que tenemos un problema. Como podrías haberme atacado antes, voy a suponer que esto fue un pequeño accidente».",
        "Y te da una oportunidad: ve a Morthal, busca a Falion, y cúrate.",
        "[deadpan] El hombre que caza vampiros ve a uno en su salón, y lo llama pequeño accidente. Como quien pisa un charco.",
    ]},
    {"id": "p15", "frases": [
        "Número quince. Harkon, el vampiro esnob.",
        "En el Castillo Volkihar, la isla al oeste de Soledad, Harkon te ofrece su sangre. Si llegas ya convertido en algo, tiene una frase para ti.",
        "Si eres vampiro por una enfermedad que te pegaron en una cueva: «Contrajiste una enfermedad, quizá, pero no eres un verdadero vampiro».",
        "Si eres hombre lobo: «Sí, lo huelo en ti. El poder de mi sangre purgará esa inmundicia».",
        "[deadpan] El esnobismo vampírico existe. Para Harkon, si te contagiaste en una cueva, eres vampiro de imitación.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. Serana te pregunta si estás casado.",
        "Frente al Castillo Volkihar, en el muelle, antes de entrar, puedes charlar con Serana de familias. Y en un momento te pregunta: «¿Te sientes solo? ¿Hay gente en tu vida?».",
        "Si estás casado, puedes hablarle de tu pareja. Si no lo estás, aparece una opción que dice: «Estoy casado. Mentira».",
        "Y Serana se lo cree: «Oh, ni lo sabía. ¿Es un hogar feliz?».",
        "[deadpan] El juego registra que le mentiste sobre tu matrimonio a una vampira de miles de años. Y te deja.",
        "César preguntó si ya hablamos de las esposas de Skyrim y cuál es la mejor. César, Serana no es una de ellas. Pero te pregunta por la tuya. Y queda apuntado.",
    ]},
    {"id": "p13", "frases": [
        "Número trece. Heimskr confiesa.",
        "En Carrera Blanca, junto a la estatua de Talos, Heimskr predica a gritos todo el día; todos lo oyen, pero casi nadie le habla.",
        "Pero si los Capas de la Tormenta toman Carrera Blanca, celebra que la ciudad ha sido liberada. Y si le preguntas si los imperiales intentaron arrestarlo, confiesa.",
        "«Oh, sí, muchas veces. Pero el gran Talos fue mi guardián. De no ser por Talos, y unos modestos sobornos a los carceleros adecuados, no estaría hoy ante ti, resplandeciente en mi fe».",
        "[deadpan] Fe inquebrantable. Con un poquito de ayuda de la caja chica.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. Paseas desnudo.",
        "Quítate la ropa en un pueblo, y los vecinos tienen una frase distinta para ti según el tipo de voz de cada uno.",
        "El borracho: «O estoy borracho, o vas desnudo, o puede que sean las dos cosas a la vez». Los niños: «¡Desnudo! ¡Desnudo, desnudo, desnudo!». Y un comandante te grita: «Ponte algo de ropa, maldito idiota».",
        "Y el elfo oscuro no se escandaliza. Te hace una crítica estética: «No eres tan atractivo como te crees».",
        "Benjamín nos dice que ve estos videos mientras come, o mientras va caminando por la calle. Benjamín, camina, pero vestido. Que ya oíste al elfo.",
    ]},
    {"id": "p11", "frases": [
        "Número once. El guardia que resuelve un caso que ya cerraste.",
        "Muiri te pide un encargo de la Hermandad Oscura: matar a Alain, el estafador que la engañó. Alain lleva encima un martillo, la reliquia de una de las grandes familias.",
        "Quédatelo, y entra con él a Ventalia. Los guardias lo reconocen: «Ese martillo es la reliquia del clan. Lo último que supe es que lo robaron un par de estafadores. Alain y... Muiri. Sí».",
        "[deadpan] El guardia acaba de resolver el robo. Y tú lo cerraste antes que él: matando a un cómplice, por encargo de la otra.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. Delvin y los amigos de todas partes.",
        "Si eres del Gremio de Ladrones y a la vez estás con la Hermandad Oscura, en cierto punto te toca hablar con Delvin, en la guarida del Gremio, bajo Riften.",
        "Y Delvin entiende de qué va todo: «Ya veo. Pues vaya, estás haciendo amigos por todas partes, ¿no es así? ¿Y qué tal le va a la buena de Astrid últimamente? Dile que pase un día, y nos tomamos algo».",
        "Y es que Delvin y Astrid tienen un acuerdo de siempre.",
        "[deadpan] El crimen organizado de Skyrim es una oficina pequeña: todos se conocen, y todos se deben favores.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. La armadura del Emperador.",
        "Antes de matar al Emperador, si llevas la armadura de su escolta, la Penitus Oculatus, los guardias te dicen: «¿Eres de la escolta del Emperador? No te envidio el trabajo».",
        "Después del asesinato, la frase cambia: «¿Eres de la escolta del Emperador? No eres muy bueno en tu trabajo, ¿verdad?».",
        "Y en Soledad hay otra todavía: «Espera, te conozco. Entraste en la Torre del Emperador, justo antes de que mataran a su doble».",
        "[deadpan] El guardia te regaña por no proteger al Emperador. Al que mataste tú. Y técnicamente, el guardia tiene razón.",
    ]},
    {"id": "cr2", "frases": [
        "Mago Dragón nos escribió: «Te ardes rápido con los comentarios, te va a pasar factura».",
        "[deadpan] Pues mira, Mago Dragón: ese mismo día nos dejaste cinco comentarios seguidos. Y en uno, nos recomendabas tu propia serie de videos. Si alguien aquí se arde con los comentarios, ya sabemos quién lleva la cuenta.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. Las obras del santuario.",
        "Si te quedas con la Hermandad, puedes pagar a Delvin para reformar el santuario de Lucero del Alba. Entrada secreta, cámara de tortura, la de cinco mil monedas.",
        "Y Delvin se emociona: «Esa es la Hermandad que conozco y quiero. ¿Esto es por trabajo, o es por placer? Bueno, qué más da, ya me encargo yo».",
        "Mientras, en el pueblo, un guardia mira la puerta negra del santuario y dice: «Ha entrado y salido mucha gente por esa puerta. Y se oyen ruidos; yo diría que son obras, pero eso sería una locura, ¿verdad?».",
        "[deadpan] Los asesinos más temidos de Tamriel contratan a un ladrón de albañil. Y el guardia lo nota todo, y aun así decide que no puede ser.",
    ]},
    {"id": "campana", "frases": [
        "Un momento. Por cada suscriptor que ve este canal, hay más de seis personas que no lo son.",
        "Somos más de siete mil seiscientos, camino de diez mil. Suscribirte no cambia ningún diálogo. Pero aquí, el canal sí se acuerda de lo que hiciste.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. Maven te nombra thane.",
        "Casi todos conocen a Maven Espino Negro como la villana de Riften. Pero si el Imperio se queda con la Grieta, Maven pasa a ser la jarl.",
        "Y si le haces unos encargos, te nombra thane, a su manera: «Si crees que puedes robarme el trono ganándote al pueblo, te equivocas. Pero como no me convendría hacerte desaparecer, prefiero tenerte de mi lado».",
        "[deadpan] El único nombramiento de Skyrim que viene con una amenaza de muerte incluida. Y aun así, es de lo más amable que ha dicho Maven.",
        "Kuray nos contó que por culpa de este canal volvió a jugar a Skyrim, y que ahora quiere perderse en las secundarias. Kuray, empieza por Riften. Ahí hasta los ascensos dan miedo.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. Neloth y el Archimago.",
        "En Solstheim, en su torre de Tel Mithryn, Neloth te pregunta de dónde vienes. Una de tus respuestas depende de cómo vas en el Colegio de Hibernalia.",
        "Si ya eres Archimago: «¿Hibernalia? ¿Ese colegito que se está cayendo al Mar de los Fantasmas? Recuperaste el Bastón de Magnus. Impresionante. Talvas terminará su aprendizaje en un par de décadas. Ven a verme entonces».",
        "[deadpan] Eres la máxima autoridad mágica de Skyrim, y Neloth te pone en lista de espera. Detrás de su becario.",
        "Daniel nos sigue desde el principio, desde las publicaciones en Face, y se despide con un ALMSIVI. Daniel, Neloth es de los que vivieron aquello. Y como ves, no se le ha pegado nada de humildad.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. La boda orca.",
        "Si te casas con un orco, en el Templo de Mara, en Riften, y le hablas en mitad de la ceremonia, tu pareja tiene una frase.",
        "Antes de la boda te dice: «Nunca pensé que me casaría bajo un dios nórdico. Pero contigo, se siente bien».",
        "Y en la boda: «Esta ceremonia es muy distinta a una boda orca: aquí corre mucha menos sangre».",
        "[deadpan] Lo dice con nostalgia.",
        "César García nos contó que él se casó con Rigel, la bandida del video anterior. César, una bandida con llave de tesoro: esa boda sí tuvo la sangre de antes.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. El guardia que estaba enfermo.",
        "Casi todos se unen a la Hermandad Oscura. Pero puedes denunciarla, y arrasar su santuario. Si lo haces, los guardias de todo Skyrim tienen frases nuevas.",
        "Uno te llama héroe. Y otro te cuenta: «Sabes, yo podría haber entrado en ese santuario y acabar con todos. Pero ese día estaba... enfermo».",
        "[deadpan] La flecha en la rodilla tiene un primo: el resfriado oportuno.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. «Soy asesino».",
        "Para adoptar en Riften, primero alguien tiene que matar a Grelod, la directora del orfanato. Ese es justo el primer contrato con el que empieza la Hermandad Oscura.",
        "Luego Constance, la nueva cuidadora, te pregunta a qué te dedicas. Y las respuestas dependen de lo que hiciste: Sangre de dragón, aventurero, y si eres de la Hermandad, asesino.",
        "Dile que eres asesino: «¿Qué? ¿Qué clase de broma es esta? No me hagas perder el tiempo. Vuelve cuando quieras hablarlo en serio».",
        "Dile que eres Sangre de dragón: «¿Qué? Espera. ¡Por Shor, lo dices en serio!».",
        "[deadpan] El único requisito para adoptar en Riften es que alguien asesine a la directora. Y cuando le dices a Constance que fuiste tú, no te cree. Que eres el elegido de los dioses, eso sí.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. Tsun te pide el currículum.",
        "En Sovngarde, el paraíso nórdico, Tsun guarda el puente de hueso de ballena que lleva al Salón del Valor. Y te pregunta con qué derecho quieres pasar.",
        "Además de Sangre de dragón, aparecen respuestas por lo que hayas terminado antes: Heraldo de los Compañeros, Archimago, Escucha de la Hermandad Oscura, o Ruiseñor del Gremio.",
        "Al Escucha: «Invades este lugar, caminante de las sombras. Shor no te conoce». Y al ladrón: «No confundas el botín robado y no ganado con el saqueo de un guerrero en batalla honrosa».",
        "[deadpan] Llegas al paraíso, y el portero te pide el currículum. Y si eres ladrón, te lo rompe en la cara.",
    ]},
    {"id": "p1", "pre": 0.8, "frases": [
        "Y el número uno. Los enemigos que mataste te esperan en Sovngarde.",
        "Casi todos terminan la historia principal antes de la guerra civil. Pero si haces lo contrario, y ganas la guerra del lado del Imperio, en la batalla de Ventalia mueren Ulfric y Galmar.",
        "Y cuando llegas a Sovngarde, entre la niebla de Alduin, ahí están. Galmar te reconoce: «Sangre de dragón, ¿hasta en la muerte me sigues los pasos? Maldito sea tu nombre por todos los hijos de Skyrim».",
        "Ulfric, en cambio, entiende tarde: «Y así, en la muerte, demasiado tarde, aprendo la verdad: alimentado por la guerra, creció el poder de Alduin».",
        "Pero cuando derrotas a Alduin, Galmar cambia otra vez: «En vida fuimos enemigos, pero la eternidad es demasiado larga para guardar rencor. Héroe de los nórdicos te nombro, Sangre de dragón».",
        "[deadpan] Ulfric descubre en el más allá que su guerra solo engordó al dragón. Y Galmar, que juró odiarte por toda la eternidad, te perdona esa misma tarde.",
    ]},
    {"id": "cierre", "frases": [
        "Este es el top. De la carreta de Helgen, al puente de Sovngarde: veinte frases que solo oyes si juegas distinto.",
        "¿Cuántas habías oído? ¿Y cuál vas a provocar en tu próxima partida? Déjalo en los comentarios, que yo los leo todos, uno por uno.",
        "Y Enrique pide trucos para subir rápido de nivel, y La Orden doce, un tutorial de mods. Apuntados los dos. Con la diferencia de que a ustedes no les pido el currículum.",
        "Suscríbete, que vamos camino de diez mil.",
        "[deadpan] Y si te gusta un juego de Bethesda donde todos tienen algo que decirte, Radio Yermo, nuestro canal hermano, es todo Fallout. Ahí también te juzgan todo el rato, solo que con radiación de por medio. Nos vemos en Tamriel.",
    ]},
]
