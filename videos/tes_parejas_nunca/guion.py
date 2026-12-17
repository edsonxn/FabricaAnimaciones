# -*- coding: utf-8 -*-
"""GUION — «15 PAREJAS de Skyrim con las que NUNCA debes casarte» (Crónicas de Tamriel, escrito el 17-dic-2026; ATEMPORAL, R61).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Tamriel) + KIT ATLAS 3D 20-30 % al inicio (§R64).
Datos de investigacion.md (subagente Opus, wikitexto de UESP leído el 17-dic; nombres ES de la wiki de Fandom en español).
Juego base SIN parche no oficial (los bugs que arregla el USKP/USLEEP siguen en el juego base). La voz NO cita fuentes (R22).
Voz: SOLO EL PROFETA, texto tal cual, UNA toma por frase (cuenta 1: 8 827 créditos al empezar).
Cambios del análisis semanal (§R77, 17-dic): gancho con gameplay + promesa (Atlas a los ~20 s), intro corta, primer puesto ≤ 45 s,
comentarios UNO por puesto (nunca en bloque), cierre sin resumen de la lista.
GANCHO = no hay divorcio ni segunda boda (el código existe y nunca lo conectaron) + teaser del n.º 1 (Muiri: matar a alguien por ella).
Sin la palabra «suicidio» (monetización): Tova «no lo supera» y deja una carta de despedida.

COMENTARIOS (≤ 10 días al 17-dic; ninguno ✗; `fab.py yt repetidos tes_parejas_nunca`). Tarjetas DENTRO del punto, uno por puesto:
  agradecimientos: @nicolascancino777 UgyLzXu2e4TJX5b67_d4AaABAg (p15, ya hizo Saarthal) · @AnderFont UgxagOY3i0MgsdLWpTN4AaABAg (p14)
  · @abrahamherrera7288 UgzDiPCIShcN8WG6_JZ4AaABAg (p13, Morrowind) · @josechuy8761 UgzMoEx_tPOT0XXV9DV4AaABAg (p11, Xbox 360)
  · @racingsoul28 UgzodWWmCbGVYpfkq0B4AaABAg (p10) · @MarioAlvarez-r7n Ugx9Rs1raSx79QLt6op4AaABAg (p9, nuevo);
  críticas con burla a SU lógica: @robertotrevino9125 Ugy0DANC0-JBGaPL0zt4AaABAg (cr1, «Basura de IA») ·
  @crimsonbide4162 UgzRafq9bpg9_1jW3Hh4AaABAg (cr2, «responder comentarios con IA… no tiene nada que ver con el puesto») ·
  @CarlosLobo-c3c Ugyy2tOvG-AQQMrzXpR4AaABAg (p3, «¿curarme de ser hombre lobo… por el miserable bonus de dormir con tu esposa?»).
Pedido de esposos: lo pidieron @cesarurena189 (ya citado en diálogos) y @eumirponcedeleonalcaraz4585 (ya citado en recompensas) →
  NO se nombran otra vez (R46); se dice «nos lo pidieron» sin nombres.
Campaña antes del n.º 5: «de cada siete que ven esto, seis no están suscritos» (136 390 / 160 039 = 85 %; métricas 28 d del 17-dic) · 7 860 → 10 000.
Promo de canal propio AL FINAL (R06): Radio Yermo (recompensas llevó Runa Caída).
"""

TITULO = "15 PAREJAS de Skyrim con las que NUNCA debes casarte"
ARCHIVO = "tes_parejas_nunca"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {}   # ElevenLabs: texto tal cual (12-nov); solo se añade un nombre que se OIGA mal al revisar

CER_MAX_POR_FRASE = {"cierre_1": 0.056, "p10_0": 0.097, "p10_1": 0.019, "p10_3": 0.04, "p10_4": 0.025, "p11_0": 0.069, "p14_0": 0.083, "p15_0": 0.173, "p15_1": 0.021, "p15_2": 0.023, "p15_3": 0.031, "p1_2": 0.028, "p1_5": 0.04, "p2_0": 0.139, "p2_2": 0.022, "p3_0": 0.069, "p3_1": 0.032, "p3_2": 0.02, "p4_0": 0.051, "p5_0": 0.113, "p6_3": 0.02, "p7_1": 0.036, "p8_1": 0.022, "p9_2": 0.038, "reglas_2": 0.033}   # 17-dic: Whisper oye mal los nombres (Onmund→Almond, Mjoll→Miol, Taarie→Taree); tomas oídas por transcripción, texto correcto
TAIL_MAX_POR_FRASE = {"cierre_7": 1.09, "p10_1": 0.58, "p10_3": 0.55, "p10_4": 0.9, "p11_5": 1.06, "p15_1": 0.89, "p15_2": 0.87, "p15_3": 0.65, "p1_2": 0.8, "p1_5": 0.94, "p2_2": 0.72, "p3_1": 0.44, "p3_2": 0.72, "p4_1": 1.12, "p8_1": 0.95, "p9_2": 0.76, "reglas_2": 0.51}   # 17-dic: cola de respiración de eleven_v4_turbo (≤ 1.2, como recompensas)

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
                            "Kimber | Trying Not To Die Gaming", "¥ JARL SWEET JOEL ¥", "Joesferatu", "Master Cheesey", "Hail Sithis", "GhostyTreat", "wickedwind", "Big Dan Gaming", "StewiePlaysPC", "TwistyVixen", "Sam \"The Man\""]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Skyrim (Jeremy Soule; armar_musica_ost.py), sin pistas con canto

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] En Skyrim no existe el divorcio. Y si tu pareja muere, no te puedes volver a casar. Nunca.",
        "El código para una segunda boda está dentro del juego. Lo escribieron, y nunca lo conectaron.",
        "Así que con quién te casas es la decisión más permanente de toda tu partida.",
        "Hoy, quince parejas de Skyrim con las que nunca debes casarte. Y al final, la única que sí.",
        "[sarcastic] Y quédate hasta el número uno: solo se casa contigo si antes matas a alguien por ella.",
    ]},
    {"id": "reglas", "frases": [
        "Todo empieza en Riften. Maramal, el sacerdote del templo de Mara, te vende el amuleto por doscientas monedas. Y aunque lo encuentres en otro sitio, nadie se casa contigo hasta que hablas con él.",
        "Lo que ganas: tu pareja abre una tienda que te da cien monedas al día, te cocina una vez al día, y si duermes a su lado, aprendes un quince por ciento más rápido durante ocho horas.",
        "Y si tu pareja muere, te llega una carta con su herencia. Con el impuesto del jarl ya cobrado.",
        "[deadpan] Apréndete esas tres cosas: tienda, comida y cama. Porque la mitad de esta lista te las quita.",
    ]},
    {"id": "p15", "frases": [
        "Número quince. Onmund.",
        "El mago nórdico del Colegio de Hibernalia. Le recuperas su amuleto, y se enamora.",
        "El problema: ya casado, cada vez que llegas a casa te saluda con lo mismo. «No debimos perturbar Saarthal». Y lo repite cada pocos minutos. Para siempre.",
        "Nicolás nos cuenta que ya hizo Saarthal, y que ya no tiene arreglo. Nicolás, Onmund tampoco. Él también estuvo ahí, y te lo va a recordar el resto de tu vida.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. Brelyna Maryon.",
        "También del Colegio. Para enamorarla, la dejas practicar hechizos contigo. El primero te deja la vista verde durante horas. Y si insistes, te convierte en caballo, en vaca y en perro.",
        "Y ya casada, cada vez que la despides, te dice que vuelve al Colegio. Aunque viva en tu casa.",
        "Y hasta que no terminas El Ojo de Magnus, te sigue hablando como si fuera tu compañera de clase.",
        "[deadpan] La relación empezó contigo convertido en vaca. Y ella ni siquiera se queda.",
        "Ander dice que tomó demasiado rápido las armas del Colegio, y que no volverá a cometer ese error. Ander, del Colegio también salen parejas. Y con esta, el error no se arregla esperando: se arregla siendo vaca.",
    ]},
    {"id": "p13", "frases": [
        "Número trece. Sondas Drenim.",
        "Un elfo oscuro del Cruce de Agua Oscura, en la Marca Oriental. Le entregas una carta a Quinto Navale en Ventalia, y ya puedes casarte con él.",
        "Lo que no te dicen: Sondas cuida de Hrefna, una niña del pueblo. Y la niña lo busca donde esté. Así que te casas, y de vez en cuando aparece una niña en tu casa. Que no adoptaste.",
        "Y Sondas habla de un amigo elfo llamado Meieran. Que no existe en ninguna parte del juego.",
        "Abraham estaba jugando a Morrowind cuando pensó en esto, y nos pregunta si hay más casos así. Abraham, hay quince. Y este viene de tu Morrowind, con hijastra y con un amigo imaginario.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. Angrenor Antaño Honrado.",
        "Es el único mendigo de Skyrim con el que te puedes casar, en Ventalia. Le das una moneda, y ya te quiere.",
        "La boda más barata del juego. Pero ya casado, te sigue pidiendo limosna. En tu propia casa.",
        "Y después de Inocencia perdida, lleva encima la llave de la casa Aretino, porque iba a mudarse ahí. Esa parte del guion se quedó a medias.",
        "[deadpan] Y su herida de guerra cambia según el día: unas veces le atravesaron el pecho, y otras, la espalda. Lo único que no cambia es la mano extendida.",
    ]},
    {"id": "cr1", "frases": [
        "Roberto nos dejó su crítica en tres palabras: «Basura de IA».",
        "[deadpan] Roberto, Angrenor también te pide con tres palabras. Pero por lo menos da las gracias. Y por una moneda, hasta se casa contigo.",
    ]},
    {"id": "p11", "frases": [
        "Número once. Ysolda.",
        "La chica del mercado de Carrera Blanca. Le llevas un colmillo de mamut, y está lista para casarse.",
        "Lo que casi nadie sabe: Ysolda trafica savia de Árbol Somnoliento. Si encuentras muerto a su proveedor, te la compra a ciento cincuenta monedas cada una.",
        "Y si la llevas a vivir contigo, después de la batalla por Carrera Blanca vuelve sola a su casa. Y la tienes que mudar otra vez.",
        "Y si ya es tu esposa, en Una noche inolvidable te sigue recordando el anillo que le compraste. Para casarte con otra. Con Moira, que resulta ser una bruja medio pájaro.",
        "José lleva jugando desde que le regalaron la Xbox trescientos sesenta, y dice que todavía no sabía muchas cosas. José, en todos esos años, la chica dulce del mercado vendía droga. Bienvenido al canal.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. Mjoll la leona.",
        "La guerrera de Riften. Le traes su espada, la Cercenadora sombría, y ya puedes casarte con ella.",
        "Pero no te casas con una persona: te casas con dos. Aerin, el que la rescató, la sigue a todas partes. Y si te la llevas a tu casa, Aerin se muda también.",
        "[deadpan] Y esa casa que ella tiene en Riften, en realidad, es la casa de Aerin. Él te entrega a la novia, y después se queda a cenar. Todas las noches.",
        "Racing escribe que después de tantas horas uno cree que ya lo sabe todo. Racing, ¿sabías que con Mjoll el paquete trae acompañante?",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. Camila Valerio.",
        "La de Cauce Boscoso, la primera que conoce casi todo el mundo. Le recuperas la garra dorada a su hermano Lucano, y ya puedes pedirle matrimonio.",
        "Viene con dos exnovios: Faendal y Sven. Y los dos la siguen visitando en tu casa.",
        "Si te quedas a vivir en Cauce Boscoso, puede no abrir nunca su tienda. Adiós a las cien monedas al día. Y si matas a Lucano para que ella herede el negocio, ya no se casa contigo.",
        "Y si tienes una casa construida de Hearthfire, puede negarse a mudarse. Y después ya no se lo puedes volver a pedir.",
        "Mario es nuevo en Skyrim, y dice que es un juego hermoso. Mario, Camila va a ser de las primeras personas que conozcas. Es hermosa. Pero lee este número dos veces.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. Anwen.",
        "Sacerdotisa del templo de Dibella, la diosa del amor, en Markarth. Te casas con ella después de El corazón de Dibella. Y con su compañera Orla pasa lo mismo.",
        "Le pides que se mude, y puede quedarse en el templo para siempre. Y en el templo no hay camas.",
        "[deadpan] Te casas con la sacerdotisa de la diosa del amor. Y nunca puedes dormir a su lado. Adiós al quince por ciento.",
        "Y en el mismo templo trabaja Senna, la que en Una noche inolvidable te cuenta que entraste borracho, balbuceando algo sobre una boda. O sobre una cabra.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. Benor.",
        "El guardia de Morthal. Le apuestas cien monedas a puñetazos, le ganas, y te respeta.",
        "Presume de ser un luchador increíble. Pero su casa es el cuartel de la guardia. Y en el cuartel no tiene llave para entrar, ni una cama libre para él.",
        "[deadpan] Le ganaste a golpes, te casaste, y vives con alguien que no tiene ni dónde dormir.",
    ]},
    {"id": "cr2", "frases": [
        "Crimson dice que la IA la aguanta, pero que respondemos los comentarios con ella, y que encima los metemos en un puesto que no tiene nada que ver.",
        "[deadpan] Crimson, tu comentario es del video anterior, y no tiene nada que ver con Benor. Y aquí está. Por cierto, Benor tampoco tiene nada que ver con su casa.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. Jordis la Espadachina.",
        "Tu edecán en Soledad, la de la Mansión Espira Orgullosa. Ya vive contigo. Ya te protege. Casarse parece lo más fácil del mundo.",
        "Y es la trampa: con tu propia edecán, el bono de dormir juntos se rompe. Decirle que vivan en tu casa no sirve. Tienes que elegir su casa. Que es la misma casa.",
        "Y si adoptaste niños con Hearthfire, la opción de vivir en su casa ni siquiera aparece.",
        "[deadpan] Te casas con tu guardaespaldas, y el juego no sabe de quién es la mansión.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. Uthgerd la Indómita.",
        "En La yegua abanderada, en Carrera Blanca. Le ganas a puñetazos, y te sigue.",
        "Nunca duerme en su propia casa, así que el bono de dormir juntos ahí es imposible. Y si cometes un crimen en Carrera Blanca, o estás cerca cuando muere un vecino en un ataque de dragón, puede atacarte al entrar a la posada.",
        "Y como seguidora, a veces desaparece. Y mientras tanto, no puedes llevar a nadie más.",
        "Lo bueno: su casa es de las primeras casas gratis del juego. Lo malo: ella no duerme ahí.",
        "[deadpan] Te ganó el corazón a golpes. Y te sigue ganando a golpes.",
    ]},
    {"id": "campana", "frases": [
        "Un momento. Somos siete mil ochocientos sesenta, camino de diez mil. Y de cada siete personas que ven esto, seis no están suscritas.",
        "Suscribirte es como casarte en Skyrim, pero sin trampa: si te arrepientes, sí te puedes ir.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. Revyn Sadri.",
        "El dueño de Artículos Usados de Sadri, en Ventalia. Para enamorarlo, tienes que entrar en su tienda y esconderle el anillo robado de Viola. Sí: un delito.",
        "Y es él o Viola. Si le plantas el anillo, Viola ya no se casa contigo. Y si le cuentas la verdad a Viola, Revyn tampoco.",
        "Ya casado, puede dejar de venderte cosas, y de entrenarte en Elocuencia. Y su tienda a veces está cerrada con llave en horario: si entras, es allanamiento.",
        "Y aunque viva contigo en otra casa, te sigue hablando como si estuviera detrás del mostrador.",
        "[deadpan] El entrenador de Elocuencia te convenció de cometer un delito para enamorarlo. Es buenísimo en lo suyo.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. Vilkas.",
        "Compañero de Jorrvaskr, en Carrera Blanca, y entrenador maestro de mandobles. Terminas la historia de los Compañeros, y te puedes casar con él.",
        "Vilkas es hombre lobo. Y aun así, si te transformas en hombre lobo cerca de él, puede atacarte.",
        "Y si vives en su casa, no puedes dormir en su cama. Y si tienes una recompensa, te persigue como un guardia. Aunque ya la hayas pagado.",
        "Carlos dice que ser hombre lobo es lo mejor de Skyrim, y que no se cura por el miserable bono de dormir con su esposa. Carlos, con Vilkas tienes las dos cosas resueltas: la cama no la puedes usar, y al primer aullido te ataca.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. Taarie.",
        "La sastra de Ropajes Radiantes, en Soledad. Es la única alta elfa con la que te puedes casar. Te pide que luzcas su ropa ante la jarl Elisif.",
        "Pero en el juego base, hacerle el favor no basta. Para casarte, necesitas la ventaja de Inversor, Elocuencia setenta, y quinientas monedas para su tienda.",
        "Y si antes invertiste con su hermana gemela, Endarie, que comparte la tienda, ya no puedes invertir con Taarie. Y nunca se casa contigo.",
        "Las dos gemelas tienen exactamente la misma cara. Y las dos te critican la ropa al saludarte.",
        "[deadpan] Y si te casas, esas quinientas monedas se pierden: van a un cofre de la tienda que ella deja de usar el día de la boda. Pagaste la dote. Al cofre equivocado.",
    ]},
    {"id": "p1", "pre": 0.8, "frases": [
        "Y el número uno. Muiri.",
        "Trabaja en la tienda de pociones de Markarth. Y es la cliente de una misión de la Hermandad Oscura: El lamento nunca llega.",
        "Te pide matar a Alain, el estafador que la engañó. Y hay un objetivo extra: matar también a Nilsine Escudo Quebrado, en Ventalia. Solo si haces el extra, Muiri se casa contigo.",
        "Nilsine era la única hija que le quedaba a Tova. La otra la mató el Carnicero de Ventalia. Tova no lo supera. La encuentras en su cuarto, con una carta de despedida.",
        "Y si no habías empezado Sangre y hielo, la misión del Carnicero, puede quedarse imposible de empezar. Y te quedas sin su recompensa.",
        "Aunque hay otra ruta para casarte con ella: destruir la Hermandad Oscura, esperar a que muera Bothela, la dueña de la tienda, e invertir con Muiri. Pero si esa muerte la provocas tú, Muiri te quiere menos.",
        "[deadpan] Hasta que la muerte nos separe. La de otros.",
    ]},
    {"id": "cierre", "frases": [
        "Y una última trampa, para todas: si tu pareja vive en una casa construida de Hearthfire, unos bandidos la pueden secuestrar. Y piden cinco mil monedas de rescate.",
        "¿Y con quién sí? Con Farkas.",
        "Farkas debía dejar de ser inmortal al terminar los Compañeros, y el juego nunca lo cambia. No se puede morir. Y si tu pareja no puede morir, nunca te quedas viudo para siempre.",
        "Es entrenador maestro de armadura pesada. Y como es tu seguidor, el oro que le pagas por entrenarte vuelve a su inventario. Se lo pides, y te lo devuelve.",
        "[deadpan] Un guerrero inmortal, que te entrena gratis. Su único defecto: le tiene miedo a las arañas.",
        "Nos pidieron este video en los comentarios. ¿Con quién te casaste tú, y de qué te arrepientes? Déjalo abajo, que yo los leo todos, uno por uno.",
        "Suscríbete, que vamos camino de diez mil.",
        "[deadpan] Y si te gusta que el mundo se acabe y la gente siga eligiendo mal a su pareja, Radio Yermo, nuestro canal hermano, es todo Fallout. Nos vemos en Tamriel.",
    ]},
]
