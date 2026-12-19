# -*- coding: utf-8 -*-
"""GUION — «10 BUILDS de Skyrim tan rotas que parecen TRAMPA» (Crónicas de Tamriel, escrito el 18-dic-2026; ATEMPORAL, R61).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Tamriel) + KIT ATLAS 3D 20-30 % al inicio (§R64).
Datos de investigacion.md (subagente Opus, wikitexto de UESP leído el 18-dic; nombres ES de Eliteguías / Fandom ES).
Juego base SIN parche no oficial (los bugs que arregla el USKP/USSEP siguen en el juego base). La voz NO cita fuentes (R22).
Voz: SOLO EL PROFETA, texto tal cual, UNA toma por frase (cuenta 4: 115 013 créditos al empezar).
Cero builds de tes_builds_rotas. Nombres ES sin confirmar NO se dicen (Gian the Fist → «un boxeador imperial»; Soul Cairn →
«guerreros espectrales»; Ancient Dragonborn → «el espíritu de un antiguo Sangre de Dragón»; Pilgrim's Trench no se nombra).
Fuera por no verificado: pergamino infinito del lobo, Furia pegada al arma, «el lobo no abre puertas».
Cambios del análisis semanal (§R77, 17-dic): gancho con gameplay + promesa (Atlas a los ~20 s), primer puesto ≤ 45 s,
comentarios UNO por puesto (nunca en bloque), cierre sin resumen de la lista.

COMENTARIOS (≤ 10 días al 18-dic; ninguno ✗; `fab.py yt repetidos tes_builds_trampa`). Tarjetas DENTRO del punto, uno por puesto:
  agradecimientos: @Pokethor1 UgzYBWxDqNdCPU455jd4AaABAg (p8, roles) · @litleDavimelo8335 Ugz4fzIhRNVn2e5MPpx4AaABAg (p7, Brasil)
  · @rey_martillo Ugx76SB8fqlgGnbtN0Z4AaABAg (p6) · @xavierzuritajuan281 UgxtBsp4RUNQQaswXiV4AaABAg (p3, Corona etérea)
  · @virginiaolivera5660 UgwDwZrBtAeXm1Anl_Z4AaABAg (p2, el Profeta) · @arpegiusmcconel2986 Ugw2jd9yV4dtngHRbkN4AaABAg (campaña);
  críticas con burla a SU lógica: @marianogio9401 UgxLeE0SzPvCzhZsGy14AaABAg (p9, «casarse es perder el tiempo»; NUNCA lo del
  «personal femenino») · @franciscomanuelgutierrezji5682 UgwiYukNM3_BGstJf3F4AaABAg (p5, nos corrige con la sala de trucos).
Campaña antes del n.º 3: «de cada siete que ven esto, seis no están suscritos» (308 995 / 359 171 = 86 %; métricas 90 d del 18-dic) · 7 900 → 10 000.
Promo de canal propio AL FINAL (R06): Runa Caída (parejas llevó Radio Yermo).
"""

TITULO = "10 BUILDS de Skyrim tan rotas que parecen TRAMPA"
ARCHIVO = "tes_builds_trampa"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {}   # ElevenLabs: texto tal cual (12-nov); solo se añade un nombre que se OIGA mal al revisar

CER_MAX_POR_FRASE = {"p10_1": 0.043, "p9_2": 0.019, "p8_3": 0.027, "p7_1": 0.041, "p7_5": 0.034, "p6_3": 0.024, "p6_5": 0.018, "p6_6": 0.018, "p4_5": 0.022, "p4_6": 0.017, "campana_1": 0.022, "p3_1": 0.029, "p3_4": 0.023, "p1_0": 0.078, "p1_1": 0.032, "p1_2": 0.018, "p1_3": 0.021, "p1_7": 0.109}   # 18-dic: Whisper oye mal los nombres (khajiita→cayita, Hircine→Hirsin, Dawnguard→Dungard, Kolbjorn→Colbjorn, Ahzidal→Acidal, Konahrik→Conaric, Peryite→Perite, Sinding→Sindin); texto correcto
GAP_MAX_POR_FRASE = {"p3_1": 0.85}   # 18-dic: pausa tras el punto («…escudo. El Anulador…»)
TAIL_MAX_POR_FRASE = {"p1_1": 1.1}   # 18-dic: cola de respiración de eleven_v4_turbo (≤ 1.2, como parejas)

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={"scene-082": 0.06, "scene-067": 0.06, "scene-018": 0.05, "scene-020": 0.09},   # 19-dic: franjas negras laterales (~5 %)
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
                            "The Spiffing Brit", "Brodual", "Fevvy", "JustMeegz", "AWE me", "Hbaba's Chronicle", "Geta92", "Marshall Jack", "Swordz", "Dash Star Games", "Markzy - Skyrim Build Guides", "ImperialAgent1992モッド", "Nate Gaming", "AHS12", "Bo Duke", "hXc Hector", "NeverForged", "slyellow2 Gameplay", "crazy man", "IGN", "Fahluaan", "Click4Gameplay", "RogueRanks", "Gaming Is Culture", "Playing Gaemz", "Hermaeus Mora", "MajorSlackAttack", "Hugo Baes Jr.", "Caedo", "Ace AJ", "Nox's Library", "MedioCore"]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Skyrim (Jeremy Soule; armar_musica_ost.py), sin pistas con canto

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Skyrim (Jeremy Soule; armar_musica_ost.py), sin pistas con canto

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] En Skyrim hay un error de suma. Juntas dos ventajas de velocidad, y el juego las suma mal: tus espadas van más rápido de lo que el propio juego permite.",
        "Hay un escudo que para entero el aliento de un dragón. Y un hombre lobo que se transforma envuelto en llamas, todas las veces que quiera.",
        "Hoy, diez builds de Skyrim tan rotas que parecen trampa. Sin mods y sin consola: todo está dentro del juego.",
        "Y cada una empieza en un lugar de Skyrim que casi nadie visita.",
        "[sarcastic] Quédate hasta el número uno: es la bestia más fuerte del juego, y conserva cosas que, según el propio juego, no debería tener.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. El gato boxeador.",
        "Un khajiita sin armas. El juego dice que sus garras pegan cuatro veces más que un puño humano. Mentira: pegan cinco veces y media.",
        "Bajo Riften, en La Ratonera, un boxeador imperial lleva los Guantes del púgil: diez de daño extra en cada puñetazo.",
        "Con Puños de acero, el guantelete daédrico suma dieciocho más. Cincuenta por golpe, cien en sigilo. Y nadie te puede desarmar: ni el grito de los draugr.",
        "Y un truco: con una daga en la mano izquierda, el puño derecho golpea a velocidad de daga.",
        "[deadpan] Eso sí: las ventajas de A una mano no sirven para los puños. Si las compraste para tu monje, tiraste los puntos.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. El berserker.",
        "Un orco con hacha a dos manos. Su poder racial, la Ira del berserk: durante sesenta segundos haces el doble de daño y recibes la mitad.",
        "En Solstheim, en el Túmulo de Kolbjorn, hay un libro negro de Hermaeus Mora. Uno de sus secretos: treinta segundos en los que los ataques de poder no gastan aguante.",
        "Súmale Limpieza, el ataque de poder lateral que golpea a todos los que tienes alrededor. Medio minuto girando el hacha al doble de daño, y la barra verde ni se mueve.",
        "Y un error que nadie arregló: con hacha orca, el sangrado de Desmembramiento dura ocho segundos. El doble que con cualquier otro material.",
        "Mariano dice que casarse en Skyrim es perder el tiempo. Mariano, dormir junto a tu pareja te hace aprender un quince por ciento más rápido. El que pierde el tiempo es el soltero.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. El arsenal de Oblivion.",
        "Un bretón con Arco vinculado. Lo invocas de la nada, no pesa, y trae cien flechas que pegan lo mismo que las daédricas.",
        "El tomo está en la prisión del Fuerte Amol, en Paraje del Este. Dentro de un cubo, debajo de una linterna. Y lo cuidan cinco magos.",
        "Con Vinculación mística, cada disparo hace cuarenta y ocho. Al nivel uno. Y funciona donde te quitan todo: en la cárcel, en la mina Cidhna, en la embajada thalmor.",
        "Y después de invocarlo, le puedes equipar flechas de hueso de dragón. El arco gratis las dispara igual.",
        "[deadpan] Y sin el parche no oficial, el arco espanta a los no muertos aunque no tengas la ventaja.",
        "Pokethor se ofreció a hacernos una lista de veinte roles para jugar Skyrim. Pokethor, gracias. Apunta este en tu lista: el preso armado.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. El cazador del Alba.",
        "Con Dawnguard llegan las ballestas. Y la más básica ya pega diecinueve: lo mismo que un arco daédrico.",
        "En el Fuerte Guardia del Alba, al este de Riften, Sorine Jurard te pide piezas enanas. Repites su encargo seis veces, y Gunmar te forja la ballesta enana mejorada.",
        "Cada virote ignora la mitad de la armadura del enemigo. Y con Disparo poderoso, tres de cada cuatro lo tiran al suelo.",
        "[deadpan] Para aguantarla como si nada, un guerrero necesitaría el doble de la armadura máxima que sirve en el juego.",
        "Davi nos escribe desde Brasil, en portugués, que en Guarda Pineda hay un molde de plata y una gema de la corona de Barenziah. Davi, gracias, de verdad. Y que conste: Brasil es el país que más se queda viendo estos videos.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. El petrificador.",
        "Un alto elfo con Parálisis masiva, el hechizo maestro de Alteración. Con la ventaja Estabilidad, toda la sala cae al suelo durante veintidós segundos.",
        "Y si te falta magia: la piedra ofidia, en una isla de hielo del Mar de los Fantasmas, al este del Colegio de Hibernalia. Una vez al día, paraliza a distancia.",
        "Y en Solstheim, la armadura de Ahzidal paraliza siete segundos a quien te golpee cuerpo a cuerpo. Cinco veces de cada cien.",
        "Lo que nadie te dijo: mientras se levantan, les puedes robar lo que sea. Aunque tengas cero por ciento de probabilidad.",
        "[deadpan] Pero dragones, autómatas, fantasmas y esqueletos son inmunes. Medio Skyrim te mira y se ríe.",
        "Rey Martillo cuenta que, antes de hablar con el primer jarl, ya va por encima de setenta. En modo supervivencia. Rey, a ese nivel el jarl no te da una misión: te pide protección.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. El ejército del Sangre de Dragón.",
        "En la Vigilia de Saering, en Solstheim, está la primera palabra de Someter voluntad. Con las tres, doblegas a un dragón, y te montas en él.",
        "Y si no lo montas, no se va: se queda volando sobre ti, peleando a tu lado.",
        "Súmale a Durnehviir, el dragón no muerto, que a su vez invoca a tres guerreros espectrales. Y con Aspecto de dragón, al bajar de la mitad de salud, aparece el espíritu de un antiguo Sangre de Dragón. Sin ocupar hueco de invocación.",
        "Y la piedra ritual, al este de Carrera Blanca, levanta a los muertos para que peleen por ti. Seis o siete aliados a la vez, sin una sola ventaja de Conjuración.",
        "[deadpan] Su punto débil: si un draugr le grita a tu dragón, te caes al vacío.",
        "Francisco dice que nos equivocamos con las gemas de alma. Y para demostrarlo, propone entrar en la sala de trucos y tomarse una poción de reforzar encantamiento de diez mil.",
        "[deadpan] Francisco, eso no es una prueba: es la build número cero de este video. Y al final avisa que luego lo va a probar él. Nos corrige con un experimento que todavía no hace.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. La voz.",
        "Los Barbas Grises meditan años entre grito y grito. Esta build espera dieciocho segundos.",
        "Tres cosas le restan un veinte por ciento cada una a la espera: el Amuleto de Talos, la bendición de Talos, y la tercera palabra de Aspecto de dragón. Juntas, sesenta por ciento menos.",
        "Y la bendición, en su descripción, dice cero por ciento. Es un error del texto: sí resta veinte.",
        "Y la máscara Morokei debía acelerar tus gritos. Un error se lo quitó, y en el juego base nunca lo hace.",
        "En Laberintia, con las ocho máscaras de los sacerdotes dragón, viajas al pasado por Konahrik, la máscara dorada. Cuando tu salud baja del quince por ciento, a veces explota, te envuelve en llamas y te cura.",
        "[deadpan] Y con un libro negro de Solstheim, tu Fus Ro Dah desintegra a los enemigos. Cada dieciocho segundos.",
    ]},
    {"id": "campana", "frases": [
        "Un momento. Somos siete mil novecientos, camino de diez mil. Y de cada siete personas que ven esto, seis no están suscritas.",
        "Arpegius volvió a jugar Skyrim por estos videos, y se suscribió. Sé como Arpegius: suscribirte no es trampa, y no lo arregla ningún parche.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. El muro.",
        "Un imperial con escudo. El Anulador de hechizos es la recompensa de Peryite: lo ganas matando a Orchendor en Bthardamz, una ruina enana de El Confín.",
        "Al bloquear, levanta una custodia de cincuenta puntos, sin gastar magia. Y el aliento de un dragón no es un golpe grande: son muchos golpes pequeños. Por eso una custodia así lo para entero.",
        "Contra lo físico: armadura al tope y Piel de dragón, noventa y seis por ciento menos daño sin bloquear. Y si además bloqueas, de cada mil puntos de daño te entran seis.",
        "Y el Fus Ro Dah de los draugr choca contra tu custodia, y ni siquiera te mueve del sitio.",
        "[deadpan] Su punto débil: matas a la velocidad de una tortuga con escudo. Aquí lo que te mata es el aburrimiento.",
        "Xavier nos recuerda que con la corona etérea llevas dos piedras guardianas a la vez. Xavier, el muro te lo agradece: la del corcel, para que la armadura no pese, y la de la dama, para curarte más rápido.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. El torbellino.",
        "Un guardia rojo con dos espadas, y la ventaja Ráfaga doble: hasta un treinta y cinco por ciento más rápido.",
        "En el Cráter del Diente de Dragón, en El Confín, junto a un dragón, está la primera palabra de Furia elemental: hasta un setenta por ciento más rápido durante quince segundos.",
        "Y aquí está la trampa: juntas las dos, y el juego suma mal. Deberías quedarte en el doble de velocidad. El juego te da el triple.",
        "Con el amuleto y la bendición de Talos, la Furia se recarga en dieciocho segundos y dura quince. Tres segundos de pausa.",
        "[deadpan] Y el juego solo revisa tu mano izquierda: la derecha puede ir encantada con fuego, y la Furia sigue funcionando.",
        "Virginia dice que no hagamos caso a lo que dicen de las voces, que a ella le encanta la del Profeta. Virginia, el Profeta te lo agradece. Y el Profeta no agradece casi nada.",
    ]},
    {"id": "p1", "pre": 0.8, "frases": [
        "Y el número uno. El lobo de Hircine.",
        "Al norte de Falkreath, en la Gruta del Hombre Hinchado, termina la cacería de Hircine. Si te pones del lado de Sinding, te quedas su anillo: transformaciones ilimitadas al día.",
        "Y si primero salvas a Sinding, y después lo matas, te quedas también la Piel del salvador.",
        "Con todas las ventajas de la bestia, el zarpazo pasa de ochenta a ciento sesenta. Y con el Anillo de sed de sangre, de Solstheim, a doscientos cuarenta.",
        "La forma dura dos minutos y medio. Cada cadáver que devoras le suma treinta segundos. Y con el anillo, cuando se acaba, te vuelves a transformar.",
        "Lo que nadie sabe: la bestia conserva lo que tenías encendido al transformarte. El manto de llamas. La Piel de ébano. La piedra del noble. Y el Aspecto de dragón.",
        "Un hombre lobo en llamas, con escamas de dragón, que se transforma cuantas veces quiere. Y los crímenes que comete en esa forma no se le atribuyen.",
        "[deadpan] Y la ironía: el khajiita del número diez, aquí, pega menos. La bestia no tiene garras de khajiita.",
    ]},
    {"id": "cierre", "frases": [
        "Ya habíamos hecho las diez builds más rotas. Estas son las que se quedaron fuera, y varias son peores.",
        "¿Cuál es tu build? ¿Y cuál de estas te parece trampa de verdad? Déjalo abajo, que yo los leo todos, uno por uno.",
        "Suscríbete, que vamos camino de diez mil.",
        "[deadpan] Y si te gusta que un juego te mate de formas creativas, Runa Caída, nuestro canal hermano, es todo Elden Ring. Nos vemos en Tamriel.",
    ]},
]
