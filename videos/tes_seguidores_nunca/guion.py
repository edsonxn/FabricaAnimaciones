# -*- coding: utf-8 -*-
"""GUION — «15 SEGUIDORES de Skyrim que NUNCA debes llevar contigo» (Crónicas de Tamriel, escrito el 25-dic-2026; ATEMPORAL, R61).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Tamriel) + KIT ATLAS 3D 20-30 % al inicio (§R64).
Datos de investigacion.md (wikitexto de UESP leído el 25-dic; nombres ES de Fandom ES). Juego base SIN parche no oficial.
La voz NO cita fuentes (R22). Voz: SOLO EL PROFETA, texto tal cual, UNA toma por frase (cuenta 4).
Ningún puesto repite tes_parejas_nunca (Onmund, Brelyna, Mjoll, Benor, Jordis, Uthgerd, Vilkas, Muiri…), tes_nivel_mal p8 (topes de
Jorrvaskr, Faendal, Lydia, Jenassa, J'zargo, Frea), tes_cosas_nunca (esperar 72 h, trampas, fuego) ni tes_haces_mal (equipo de Lydia).
Análisis §R77 del 24-dic: gameplay + promesa y Atlas a los ~20 s; primeros puestos cortos con el defecto en la 1.ª frase; ningún
comentario antes del min 3 y uno por puesto; cierre sin resumen. En pantalla, cada seguidor con su TOPE de nivel (lo pidió @julisimoKnoledge).

COMENTARIOS (18-dic en adelante; `fab.py yt repetidos tes_seguidores_nunca`). Tarjetas DENTRO del punto, uno por puesto:
  agradecimientos: @rodro5986 UgzMEP35piu4ClO44tZ4AaABAg (p11, pidió el tema) · @julisimoKnoledge UgyT9KrxcoQkRKaq3H94AaABAg (p9, cómo saber el
  límite) · @kereika UgxU8_soV90yF3RUp_14AaABAg (p7, sus gatos; con respeto) · @MeryMary-ro2qt UgwYYNUKG3FTwwR41KB4AaABAg (p6, pollitos)
  · @ianhermosilla8617 Ugz5VqfMVOxqHygFuA94AaABAg (p4, Iona) · @alejandrovel4535 UgzE5c7u0ZS83n6GKVV4AaABAg (p1, Serana perfecta)
  · @HamsterCenturionDwemer Ugzdk2ZKuTLmUHL30BZ4AaABAg (cierre, chambeador);
  críticas con burla a SU lógica: @RobertoGutierres-s8d Ugx8KqxQDlHma5w6AoF4AaABAg (p8, «nunca ha jugado») · @elterrestresinmanos5078
  UgwoNiAmUDrZV6C5mvl4AaABAg (p5, «IA slop») · @AventoAretino UgzdiGlQ1RtmH1mYHIh4AaABAg (p3, «publicidad y parloteo»; se llama como el niño).
Campaña antes del n.º 3 · 8 310 → 10 000. Promo de canal propio AL FINAL (R06): Runa Caída (nivel_mal llevó Radio Yermo).
"""

TITULO = "15 SEGUIDORES de Skyrim que NUNCA debes llevar contigo"
ARCHIVO = "tes_seguidores_nunca"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {}   # ElevenLabs: texto tal cual (12-nov)

CER_MAX_POR_FRASE = {"p15_0": 0.057, "p14_0": 0.054, "p14_1": 0.074, "p12_0": 0.129, "p12_1": 0.056, "p11_1": 0.024, "p10_0": 0.092, "p10_3": 0.037, "p9_0": 0.044, "p8_0": 0.071, "p8_5": 0.019, "p6_4": 0.033, "p5_0": 0.067, "p5_5": 0.033, "p4_0": 0.091, "p4_1": 0.033, "p4_2": 0.018, "p4_5": 0.021, "cierre_2": 0.021}   # 25-dic: Whisper oye mal los nombres (Kharjo→Carjo, Sylgja→Silvia, Teldryn→Teldrin, Illia→Ilia, khajiita→callita); texto cotejado, voz correcta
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
        "[deadpan] En Skyrim hay un mercenario que te cobra quinientas monedas por pelear con espada y con magia. Y no se sabe ni un solo hechizo de ataque.",
        "Hay otro que se queda agachado para siempre. Y hay una que carga con todas tus cosas, y un día las borra.",
        "Hoy, quince seguidores que nunca debes llevar contigo en Skyrim. Sin mods: así vienen de fábrica.",
        "Vamos a buscarlos uno por uno, por todo el mapa: de las posadas de Soledad a las cenizas de Solstheim. Y de cada uno te enseño el nivel exacto en el que deja de crecer.",
        "[sarcastic] Quédate hasta el número uno, porque es la favorita de casi todos. Y seguramente la llevas detrás ahora mismo.",
    ]},
    {"id": "p15", "frases": [
        "Número quince. Golldir.",
        "Lo encuentras en la Tumba de Hillgrund. Le ayudas a vengar a su tía, y se ofrece a acompañarte.",
        "El problema: puede quedarse agachado, y ya no se levanta. Ni agachándote tú, ni terminando su misión.",
        "[deadpan] Caminas por Skyrim como un héroe de leyenda, y detrás viene un señor en cuclillas.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. Belrand.",
        "Está en El Skeever Travieso, en Soledad, y se anuncia como dos por uno: espada y hechizo. Quinientas monedas.",
        "Su mejor habilidad es Destrucción. Hasta tiene una ventaja de hielo. Y no conoce ni un hechizo de Destrucción. Cero.",
        "Lleva coraza pesada, y su talento es la ligera. Todo lo que trae puesto, está mal.",
        "[deadpan] Pagaste por un dos por uno, y te dieron la mitad de uno.",
    ]},
    {"id": "p13", "frases": [
        "Número trece. Sven.",
        "El bardo de Cauce Boscoso. De todas las personas que te pueden acompañar, solo hay dos con el tope tan bajo: nivel veinte, y ahí se queda.",
        "Y mira lo que mejor se le da: Alquimia, Encantamiento y Herrería. Tres cosas que no le va a hacer a nadie en mitad de un combate.",
        "Pero lo peor es la flauta. A veces se para, se pone a tocar, y deja de seguirte. Para que avance, tienes que chocar con él corriendo.",
        "[sarcastic] Un dragón quemando el pueblo, y tu escolta en el puente, dando un concierto.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. Kharjo.",
        "Es el guardia de una caravana khajiita. Recuperas el amuleto que le dio su madre, y se va contigo.",
        "El problema es que su casa camina. La caravana va y viene entre Lucero del Alba y Riften. Lo despides con tus cosas encima, y él vuelve a la caravana. Esté donde esté.",
        "Así que persigues por medio Skyrim a unos comerciantes, para pedirle a un gato que te devuelva tu espada.",
        "[deadpan] Y ojo: el amuleto de su madre se lo puedes volver a quitar. El juego te deja. Pero yo te estoy viendo.",
    ]},
    {"id": "p11", "frases": [
        "Número once. Stenvar.",
        "Mercenario de Ventalia, en El calor de la vela. Quinientas monedas, como todos. La diferencia es que Stenvar cobra siempre.",
        "Otros mercenarios, si los despediste hace poco, vuelven gratis. Él también tenía esa frase grabada: esta va por mi cuenta. Pero una condición mal puesta hace que nunca la diga.",
        "Cinco despedidas, dos mil quinientas monedas. Y si lo llevas cuando los Compañeros te obligan a ir con uno de los suyos, puede desaparecer del juego.",
        "Rodro preguntó si ya había un video de seguidores. Rodro, gracias: aquí lo tienes. Lo pediste para elegir uno, y te vamos a quitar quince.",
        "[deadpan] Stenvar quería invitarte. Fue Bethesda la que le dijo que no.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. Annekke Saltadora de Riscos.",
        "Exploradora retirada, en Cruce de Agua Oscura. Le haces un favor, deja la mina, deja a su marido, y se va contigo.",
        "Dale dos espadas, y no sabe usarlas a la vez. Dale una espada y un pico, y entonces sí: pelea con un pico de minero en la mano izquierda.",
        "Y tiene una hija, Sylgja, con la que te puedes casar. Haz la cuenta. Tu seguidora, la que te carga las cosas, es tu suegra.",
        "[deadpan] Y puede atacarte sin motivo, dentro o fuera de la mina. En eso, el juego fue muy realista.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. Talvas Fathryon.",
        "Aprendiz de mago en Tel Mithryn, en Solstheim. Todos los demás seguidores suben contigo, hasta su tope. Talvas no sube nunca.",
        "Está fijo en el nivel veinticinco. Lo conoces con nivel diez, y te parece un genio. Llegas al sesenta, y sigue siendo el becario.",
        "Y como también es tendero, lo que le das a cargar puede acabar en su tienda. En lugar de la mercancía. Tus cosas, a la venta.",
        "Julisimo pregunta cómo saber cuándo un compañero llegó a su límite. Buena pregunta, y gracias. El juego no te lo dice nunca: ni un número, ni un aviso. Por eso lo ves en la ficha de cada uno. Si lo pasas de nivel, ya no crece.",
        "[deadpan] Talvas es el único que te lo pone fácil: ya venía terminado.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. Illia.",
        "Una maga de hielo en la Torre de Luz Oscura. Te pide ayuda para matar a su madre, que quiere convertirse en cuervo bruja. Fin de la entrevista de trabajo.",
        "Y es muy buena. Demasiado. Cerca del nivel veinte aprende la tormenta de hielo, y la lanza a cada rato. La tormenta atraviesa a los enemigos, y te atraviesa a ti.",
        "Si peleas con espada, tú estás justo en medio. Te hiela, te frena, y te quita el aguante. Y todo eso te lo hace tu propia escolta.",
        "Roberto dice que el que publica esto nunca ha jugado, y que es más fanático de los likes que de Skyrim. Roberto, yo llevo ocho seguidores con su nivel exacto. Tú trajiste tres caritas de risa y un muñequito encogido de hombros.",
        "[deadpan] Illia te pidió ayuda para matar a su madre. No sé por qué esperabas que a ti te cuidara.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. Vigilancia.",
        "Es un perro de guerra, en los establos de Markarth. Cuesta quinientas monedas. Y su dueño deja caer con qué lo alimentó de cachorro: con gente.",
        "Si lo despides, o lo dejas esperando más de dos días, vuelve al establo. Y para recuperarlo, pagas otra vez las quinientas.",
        "Tampoco puede cargar nada. Y si vas en sigilo, él no. Ve a un enemigo, sale corriendo, y le ladra a toda la cueva que ya llegaste.",
        "Kereika recreó en Skyrim a su gata, que murió hace un tiempo, y al gato negro de su novia. Ahora viven grandes aventuras juntos. Gracias por contarlo, Kereika. Esos dos sí que son buena compañía.",
        "[deadpan] A cambio, Vigilancia llega hasta el nivel cincuenta, treinta más que Sven. Y te recuerdo que Vigilancia es un perro.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. Eola.",
        "La caníbal de Markarth. Para llevártela, primero tienes que aceptar su invitación a cenar. Y el plato principal es un sacerdote.",
        "Y después de todo eso, Eola se queda muda. Le pides algo, y no suena nada. Su tipo de voz no tiene grabadas las frases de seguidora.",
        "Y en combate puede hacer algo peor: se pone en alerta, mira al enemigo, y no ataca. Se queda ahí. Y deja de crecer en el nivel treinta.",
        "Mery cuenta que se llevaba de aventuras a los hermanos de Jorrvaskr, y que se le morían como pollitos de colores. Mery, gracias por la imagen. No me la puedo quitar de la cabeza.",
        "[sarcastic] Eola no dice nada, y no hace nada. Pero cuando hay cadáveres, siempre se queda la última. Tú sabrás.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. Durak.",
        "El orco que te recluta para la Guardia del Alba. Y sobre el papel es buenísimo: ballesta, y sin tope de nivel. Crece contigo para siempre.",
        "Pero su moral es estricta, y su carácter es agresivo. Junta las dos cosas: si tu recompensa en La Grieta es alta, puede atacarte él.",
        "Robas unos quesos en Riften, los guardias te buscan, y el que te clava el virote en la espalda es tu propio compañero.",
        "El Terrestre Sin Manos nos dejó una crítica que cabía en dos palabras, y todavía le sobró una. La inteligencia artificial, por lo menos, termina las frases.",
        "[deadpan] Durak tampoco discute. Pero apunta mejor.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. Teldryn Sero.",
        "Roca del Cuervo, en Solstheim. Se presenta como el mejor espadachín de Morrowind, y casi hay que creerle: llega al nivel sesenta, más que ningún otro mercenario del juego.",
        "Lo primero que hace en cada pelea es invocar un atronach de las llamas. Y ahí está la trampa.",
        "Si le das a Teldryn un golpe, aunque sea un roce, él te lo perdona. Su atronach, no. Se vuelve contra ti, en mitad del combate.",
        "Ian convirtió a su edecán Iona en Cuchilla. Y cuando mató a Alduin y volvió a la montaña, la vio venir corriendo a recibirlo. Gracias, Ian. Eso no lo programó nadie a propósito, y es lo más bonito del juego.",
        "[deadpan] Con Teldryn también viene alguien corriendo a recibirte. Pero en llamas.",
    ]},
    {"id": "campana", "frases": [
        "Un momento. Somos ocho mil trescientos, camino de diez mil. Y la mayoría de los que ven esto, todavía no se ha suscrito.",
        "[sarcastic] Suscribirte es gratis, no cobra quinientas monedas, y no te ataca por la espalda. Ya es mejor que cualquiera de esta lista.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. Los Iniciados de la Hermandad Oscura.",
        "En el santuario de Lucero del Alba, cuando terminas la historia. Son inmortales, y suben contigo hasta el nivel cien. Los seguidores perfectos.",
        "Hasta que abres su inventario, y está vacío. Su equipo se puede reiniciar. Y lo que les diste, el arco, la armadura, las gemas, se pierde para siempre.",
        "Y si les dices que esperen, esperan. A cualquier otro se le acaba la paciencia, y vuelve a casa. A ellos, no. Si olvidas dónde los dejaste, no puedes contratar a nadie más.",
        "Avento Aretino nos puso un dislike, por tanta publicidad y parloteo. Con ese nombre, hijo, lo raro es que no hayas encendido unas velas y pedido un asesino. Aunque para eso hay que hablar bastante más rato que yo.",
        "[deadpan] Asesinos de élite. Entrenados para que las cosas desaparezcan. Y empezaron por las tuyas.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. Cicerón.",
        "El bufón de la Hermandad. Le perdonas la vida, y te lo agradece de la peor manera posible: siguiéndote.",
        "Se te pega demasiado, y repite sus saludos una y otra vez. Le ordenas algo, lo hace, y en cuanto le hablas, lo deja a medias.",
        "Si le cortas la frase, puede ignorar que le digas que espere. O que se vaya a su casa. Solo hay una orden que siempre cumple bien: atacar.",
        "¿Y si te cansas de él? No puedes. Como seguidor, Cicerón es inmortal. Tu única oportunidad de matarlo era en la misión en la que lo perdonaste.",
        "[deadpan] Tuviste la daga en la mano, y elegiste la bondad. Que te sirva de lección.",
    ]},
    {"id": "p1", "pre": 0.8, "frases": [
        "Y el número uno. Serana.",
        "Ya sé. Tiene más vida que ningún otro seguidor, no se puede morir, y es la mejor escrita del juego. Por eso la llevas. Y por eso nunca miraste lo que te hace.",
        "Serana levanta cadáveres. Todos los que puede, hasta los que están detrás de la pared. Y cuando el hechizo termina, se vuelven ceniza. Si eres nigromante, te quita los muertos. Si eres hombre lobo, te deja menos tiempo para cenar.",
        "Con sol, no recupera ni salud, ni magia, ni aguante. Y el fuego le hace la mitad más de daño.",
        "Si te cruzas en su hechizo de drenar vida, puedes acabar con debilidad al fuego, sin ser vampiro. Y no te lo avisa nadie.",
        "Y la peor. Si la despides, puede que la opción de volver contigo no aparezca nunca más.",
        "Alejandro dice que estos videos son casi tan buenos como Serana, pero que ella es perfecta. Alejandro, gracias. Perder contra Serana es lo más digno que me ha pasado.",
        "[deadpan] Pasó siglos encerrada en una cripta. Y tú, que la sacaste, eres el que ya no puede dejarla sola.",
    ]},
    {"id": "cierre", "frases": [
        "Ya viste a los quince seguidores, y ninguno te avisó de nada.",
        "¿A quién llevas tú detrás? Déjalo abajo, que yo los leo todos, uno por uno. Y si es Serana, no me lo discutas: cuéntame qué te hizo.",
        "El Hámster Centurión Dwemer nos llama chambeadores, por sacar video cada tres días. Gracias, centurión. Aquí nadie cobra quinientas monedas.",
        "Suscríbete, que vamos camino de diez mil.",
        "[deadpan] Y si prefieres viajar solo y morir más seguido, Runa Caída, nuestro canal hermano, es todo Elden Ring. Nos vemos en Tamriel.",
    ]},
]
