# -*- coding: utf-8 -*-
"""GUION — «Las 15 ARMAS de Fallout que NUNCA debiste tener» (Radio Yermo, 19-dic-2026; sesión hija de Tlacuache).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Radio Yermo) + Kit Atlas Pip-Boy (20-30 %, al inicio;
sesión Gavilán `yermo-atlas`): puestos 15-9 = NV y FO3 (lugares marcados con «# ATLAS:»), FO4 al final con clips.
Datos: `investigacion.md` + `fuentes_wiki/*.txt` (fallout.wiki, wikitexto crudo bajado el 19-dic; URL fallout.wiki/wiki/<página>).
La voz NO cita fuentes. Nombres ES confirmados: Granada fragmentación sagrada, Lanza de fuego, Baliza de seguimiento, Tom el
Chapuzas, Forastero Misterioso, Yermo Salvaje; los no confirmados van en inglés (Liberty Laser, Wazer Wifle, AX90 Fury, Debug
MegaPistol, The Disintegrator, The Faderator, Mentats Test Level, Powder Gangers) o descritos («la artillería de Nellis»).
Filtro §R46 por arma en investigacion.md («¿lo sabía el jugador normal? NO»). Ya usadas en el canal y FUERA: bláster alienígena y
YCS/186 de NV, K9000, hachas protónicas, pistola alienígena de FO4, Artefacto de Lorenzo (Zeta de reserva).
Análisis §R77 (19-dic): gancho = caso concreto sin explicar el formato; tarjetas sueltas dentro del puesto; n.º 1 el mejor y
cierre ≤ 30 s sin resumen.
Comentarios (R18/R46/R50/R74; ≤ 10 d al 23-dic = desde el 13-dic; ninguno usado antes; uno por autor; tarjeta dentro del puesto):
  gracias/anécdota @jair12mex (Ugy3MM3uxKK1c5mAia54AaABAg, 13-dic) p14 · @Cristian_Gerardo (Ugx1gwrNDPIU8kh-hSd4AaABAg, 15-dic) p13 ·
  @MRskuuull (UgyLDpTRDVgVw5A9kSp4AaABAg, 13-dic) p12 · @dave1029-1 (Ugxd4I9CaZL1jIUk-Kt4AaABAg, 18-dic) p11 ·
  @paulguzman1893 (Ugyyl4xhEPY_qz_9lcx4AaABAg, 18-dic) p10 · @SergeantDornan18 (UgxwcM0H0SXezgq6Vg94AaABAg, 18-dic) subs ·
  @oscarherrejon8281 (Ugwnuaf4pX4Qo4Qzzvx4AaABAg, 18-dic) cierre.
  Críticas: NINGUNA real en la ventana (las de IA no se contestan: ya van dos; «WOKE» es sobre la serie) → 0, mejor que inventar (§R18).
Suscripción con la cifra real (yt metricas 28 d del 19-dic: 2 470 subs; 10 642 de 247 045 vistas de suscritos = 4 %).
Promo de canal propio AL FINAL (R06): Crónicas de Tamriel. Sin patrocinio (§R80 no aplica). Guion atemporal (R61).
"""

TITULO = "Las 15 ARMAS de Fallout que NUNCA debiste tener"
ARCHIVO = "fo_armas_nunca"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {}
CER_MAX_POR_FRASE = {'p14_4': 0.029, 'p13_4': 0.026, 'p12_1': 0.029, 'p12_2': 0.033, 'p12_3': 0.064, 'p7_0': 0.053, 'p7_3': 0.034, 'p7_4': 0.07, 'subs_0': 0.031, 'p3_1': 0.023}   # 20-dic: solo nombres que Whisper escribe distinto (Mirrorlurks, Yair, Christian, Sean, Biwi, Sargent Dornan, R)
TAIL_MAX_POR_FRASE = {'intro_2': 1.03, 'p14_4': 0.87, 'p13_2': 1.03, 'p13_4': 0.59, 'p12_1': 0.74, 'p12_2': 1.14, 'p12_3': 0.79, 'p9_3': 1.07, 'p7_3': 0.38, 'subs_0': 0.77, 'p3_1': 0.46}   # 20-dic: ElevenLabs termina hablando; transcripción completa (cotejada)

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={"scene-028": 0.035, "scene-048": 0.035, "scene-079": 0.055, "scene-080": 0.055, "scene-081": 0.055, "scene-003": 0.13},   # 20-dic: viñeta (marcos_clips) + franjas laterales (079/080) y 4:3 (003)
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
                            "MG32Gaming", "Trapped In Fallout", "Albert's Treasure Trove", "GreySky", "DRGNOX", "Skooled Zone", "COPOTUS",
                            "PC-Gamebox: Hier sprechen nur die Spiele",
                            # 20-dic, 2.ª vuelta: webcam (Ron), marca de agua (Gaming with Gman, Master of Conquest), mods (My Two Pence = Simpson,
                            # marquisor, Gopher = TTW), «X2 SPEED» (Nerbit), meme pegado (TeaBeca), subtítulos editados (mikeburnfire)
                            "Ron", "Gaming with Gman", "Master of Conquest", "My Two Pence", "marquisor", "Gopher", "Nerbit", "TeaBeca", "mikeburnfire", "Carmine Arcopinto", "ShySloth", "Found And Explained"],   # 20-dic: rótulo «Fallout 4 (2015)» en todo el clip   # Fallout Myth: tramos largos de la tabla de perks; TheRealTDT: marca de agua
            evitar_videos=["8YZHXfjnsXU", "HwSoFx2BHyM", "U9cpY89kLbs", "BPcyGwFfXO0", "h5zqBJI_5fg",   # 20-dic: 8YZH = rótulo por arma + crash de Windows; HwSo = subtítulos encima
                           "3Vdh21zrlDA", "ftRIp7ouPxg", "uMYd0QScrJ8", "7iDoVXGRweg", "gKOLoA_KZpU", "lDAxWegFQ_8",
                           "3S0r0PUo3uk", "-4TBRisM-D8", "rvozGK0Ko0s", "m51j9Byx_nI", "OnuM9c8iG4s", "elg-uRKlQXQ", "JQki7SY1ttA",
                           "Wl5oUzya-iM", "5qFFvJ1hHQQ", "tdeuqmatxWA", "vxkWD656jek", "J3kkLcWzE8o",
                           "7vmSCH6V6wo", "unV3EaTXltY", "t7Lc4xkXmtk", "yJq_ZhpU17o", "7Z37wYOqErc"]),   # 15-dic: Safari de Plik (no Point Lookout) · diapositivas de Dead Money · lore de Red Rock   # 15-dic §R71: webcam, mods, texto, letras, otro juego   # webcam fija · Tale of Two Wastelands · mods
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Fallout NV / 3 / 4 y sus DLC (armar_musica_ost.py)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] Buenos días, Yermo. Aquí Radio Yermo, con la señal limpia y el arsenal cerrado con llave.",
        "Un programador de New Vegas se hizo un cuarto escondido dentro del juego, con un rifle que dispara ciento sesenta y ocho veces por segundo.",
        "Se le olvidó quitarlos. El cuarto, y el rifle. Y el rifle lleva su apellido.",
        "Hoy, quince armas de Fallout que el juego nunca quiso que tuvieras. La de ese programador es la número uno. Empezamos con una granada bendita.",
    ]},
    # ATLAS: Campamento Searchlight (NV), sótano de la iglesia; la granada en su caja
    {"id": "p15", "frases": [
        "Número quince. La granada fragmentación sagrada.",
        "En Campamento Searchlight, en New Vegas, hay una iglesia. En el sótano, vigiladas por dos gecos dorados, hay una caja con tres granadas que llevan una cruz blanca pintada. Son las únicas de todo el juego.",
        "Solo aparecen si al crear tu personaje elegiste el rasgo Yermo Salvaje. Sin él, en esa caja encuentras dos minibombas nucleares, y te vas contento sin saber lo que te perdiste.",
        "Cuando la lanzas, no estalla como una granada. Estalla como una bomba atómica: ochocientos de daño de explosión. Es un homenaje a la Santa Granada de Antioquía de los Monty Python.",
        "Y con ciertas ventajas, aunque la lances lo más lejos que puedas, no escapas de tu propia explosión.",
        "[deadpan] Lo santo no quita lo radiactivo.",
    ]},
    # ATLAS: Yermo Capital (FO3), el ovni que estalla en el cielo y las piezas regadas
    {"id": "p14", "frases": [
        "Número catorce. La Lanza de fuego.",
        "En Fallout tres, mientras caminas por el Yermo Capital, un platillo volador puede estallar justo encima de tu cabeza. Llueven piezas, y entre ellas caen la Lanza de fuego y veinticuatro células de energía alienígena, regadas por el suelo.",
        "Pasa una sola vez por partida, en un punto al azar del mapa. El arma puede quedar atorada en lo alto de un tanque de agua, o la recoge cualquier enemigo que pase por ahí. Lo mejor es mandar a Albóndiga a buscarla.",
        "Es una variante del bláster alienígena: hace veinte de daño menos, pero prende fuego a lo que toca. Y junto al Experimental MIRV, es el arma que más rápido se rompe de todo el juego.",
        "Jair nos pidió un top de armas únicas. Jair, esta es tan única que cae del cielo una vez en la vida. Y casi siempre, en la cabeza de otro.",
        "[deadpan] Un ovni revienta sobre tu cabeza, y lo que te llevas es un arma que se rompe. Así es el Yermo.",
    ]},
    # ATLAS: Jacobstown (NV), la montaña nevada; Lily con su espada de rotor
    {"id": "p13", "frases": [
        "Número trece. La espada de vertibird de Lily.",
        "En Jacobstown, el refugio de los supermutantes en la montaña, vive Lily: una abuela nightkin que se puede unir a ti como compañera.",
        "Su espada es el rotor de un vertibird, atado a un palo con correas de cuero. Si le preguntas, te cuenta que lo sacó de un vertibird derribado cerca de Klamath, el pueblo de Fallout dos, y que Leo le enseñó a armarla.",
        "Con ella, a veces tumba al enemigo de un golpe. Y no hay forma de quitársela: no sale de su inventario, y si la matas, la espada no aparece en su cadáver. Solo existe en sus manos.",
        "Cristian nos pidió un video de objetos únicos de New Vegas. Este es tan único, Cristian, que ni matando a una abuela lo consigues. Y créeme, no quieres intentarlo.",
        "[deadpan] La abuela del Mojave no presta su espada. Ni muerta.",
    ]},
    # ATLAS: Monumento de Anchorage (FO3), túneles inundados; la granada que no atrae a nadie
    {"id": "p12", "frases": [
        "Número doce. La granada cebo para mirelurks.",
        "En Fallout tres, Moira Brown te manda al monumento de Anchorage a probar cosas para su Guía de supervivencia del Yermo. Y el juego le tenía preparado un juguete: una granada que atrae a los mirelurks.",
        "Sigue en los archivos, y solo sale por consola. Por fuera es una granada de fragmentación normal, y explota como una. Pero hace cero de daño. Y los mirelurks la ignoran.",
        "MRskuuull quiere que en Fallout cinco podamos tener mutascorpios de mascota. Y una reina. Con esta granada, ni los mirelurks te hacen caso. Empieza por algo más pequeño. Una rata topo.",
        "[deadpan] El cebo perfecto: no atrae a nadie y no lastima a nadie. Igualito que mis primeras transmisiones de radio.",
    ]},
    # ATLAS: Base aérea de Nellis (NV), los obuses de los Boomers apuntando al camino
    {"id": "p11", "frases": [
        "Número once. La artillería de Nellis.",
        "En la base aérea de Nellis viven los Boomers, una tribu que recibe a todo el que se acerca de la misma forma: a cañonazos. La puerta la vigila de día y de noche un equipo con un obús.",
        "En los archivos del juego hay un arma que dispara esos mismos proyectiles: la artillería de Nellis, en versión de mano. Es casi igual al Fat Man, y es la única arma que usa proyectiles de artillería de Nellis.",
        "Nadie sabe para qué la hicieron. Solo sale por consola.",
        "Dave nos escucha desde el Mojave mientras mata saqueadores, y promete dedicarnos el siguiente bandido. Dave, ahí va tu saludo. Y si los bandidos se ponen pesados, ya sabes dónde hay un cañón sin dueño.",
        "[deadpan] Un cañón sin propósito, en un juego sobre una guerra sin propósito. Por lo menos es honesto.",
    ]},
    # ATLAS: Cuartel de los Reguladores (FO3); Sonora en su rincón oscuro
    {"id": "p10", "frases": [
        "Número diez. La pistola de Sonora Cruz.",
        "En Fallout tres, en el cuartel de los Reguladores, en un rincón oscuro del piso de arriba, está Sonora Cruz, la jefa. Ella te paga por cada dedo de los malvados que mates en el Yermo.",
        "En la funda lleva una pistola de diez milímetros única, que hace cien de daño por disparo. Y nunca la usa: en cuanto empieza un tiroteo, Sonora huye.",
        "La única forma oficial de tenerla es la consola. Pero unos jugadores encontraron otra, sin trampas, con ayuda de Albóndiga.",
        "Paul nos escucha mientras recorre el Yermo con Albóndiga. Paul, aquí tienes una misión para él. Que te traiga la pistola de la jefa.",
        "[deadpan] La jefa de la ley en el Yermo, con la mejor pistola de la zona. Y lo único que hace con ella es correr.",
    ]},
    # ATLAS: la Ciudadela (FO3); Liberty Prime disparando el láser
    {"id": "p9", "frases": [
        "Número nueve. El láser de Liberty Prime.",
        "En Fallout tres, el robot gigante de la Hermandad del Acero dispara rayos por los ojos. Y ese rayo está programado como un arma más del juego.",
        "Se llama Liberty Laser, y vale nueve millones seiscientas setenta y cuatro mil chapas.",
        "Si lo sacas por consola, en tus manos es invisible: disparas rayos con la mano vacía. Y en automático, cuando el robot solo dispara de uno en uno.",
        "[deadpan] Nueve millones de chapas, y ni siquiera se ve. Como los impuestos de antes de la guerra.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. El prototipo del rifle del Ferrocarril.",
        "En Fallout cuatro, la primera vez que entras al cuartel del Ferrocarril, Tom el Chapuzas está probando su invento con un agente, Terry.",
        "Ese prototipo solo existe durante la prueba. Si se lo robas a Terry antes de que se levante del suelo, es tuyo. Si tardas, desaparece para siempre.",
        "¿El premio? Uno de daño. Dispara más lento que el rifle normal, solo carga un clavo, y no acepta ninguna modificación.",
        "[deadpan] El arma más difícil de robar del Ferrocarril. Y la peor. El Ferrocarril tiene ese efecto.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. El Wazer Wifle.",
        "En Fallout cuatro, cuando ya terminaste la historia con cualquier facción, tu propio hijo, el niño sintético, te pide tres favores. Y ninguno de los tres aparece en tu lista de misiones.",
        "El premio es un rifle láser que nunca hay que recargar: el cargador no se acaba.",
        "Y no es la primera vez. En Fallout tres, en Little Lamplight, el pueblo de los niños, Biwwy te vende un rifle láser con el mismo nombre por quinientas chapas.",
        "[deadpan] Son dos juegos distintos, con dos niños distintos, y la misma forma de no pronunciar la erre.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. El AX noventa Fury.",
        "La guía oficial impresa de Fallout cuatro menciona un rifle de plasma único: el AX noventa Fury. Automático, treinta y seis cargas por cargador, y un cincuenta por ciento más de daño contra los supermutantes.",
        "Lo buscas en el juego, y no está. En ningún lugar. Solo existe en los archivos, y se saca por consola.",
        "[deadpan] Te vendieron el mapa del tesoro. Y el tesoro no venía en la caja.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. El revólver del Forastero Misterioso.",
        "Con la ventaja Forastero Misterioso, a veces, en pleno V.A.T.S., aparece un tipo de gabardina, remata a tu enemigo de un disparo, y se va.",
        "Su revólver Mágnum cuarenta y cuatro hace nueve mil de daño por disparo, en Fallout tres y en New Vegas. Y en New Vegas, encima, el arma nunca se desgasta.",
        "Por consola lo puedes tener. Pero si se lo das a cualquier otro personaje, no hace nada de daño: solo mata en la mano del Forastero. Y si lo sueltas, ya no lo puedes recoger. El juego no te deja.",
        "[deadpan] Hay armas que solo funcionan con gabardina.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. Las armas de prueba de New Vegas.",
        "Los que hicieron el juego tenían sus propias armas para probarlo. Y siguen en los archivos.",
        "La Debug MegaPistol parece la pistola de nueve milímetros más común del Mojave. Hace nueve mil novecientos noventa y nueve de daño por bala.",
        "Y The Disintegrator: un rifle láser con mil de daño por disparo, más de tres mil ochocientos de daño por segundo, y siempre crítico. Lo que toca, queda hecho un montón de ceniza.",
        "[deadpan] Así se prueba un juego: disparándole a todo, hasta que no quede nada que probar.",
    ]},
    {"id": "subs", "frases": [
        "Interrumpimos la transmisión. SergeantDornan propone que esta radio salude así: Hola, Yermo, aquí su radio favorita.",
        "Para ser su favorita nos falta un detalle: de cada cien personas que la escuchan, solo cuatro están suscritas. Si ya llevas doce armas con nosotros, la que sigue es gratis: el botón de suscribirte.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. La baliza de seguimiento.",
        "En Fallout cuatro, en el muelle de detrás del Shamrock Taphouse, un niño, Donny Kowalski, jura que hay un monstruo marino en el puerto. Que le vio el ojo asomarse del agua y mirar alrededor.",
        "El ojo es un periscopio cubierto de algas: el del Yangtze, un submarino chino. Si ayudas al capitán Zao a sacarlo de ahí, te regala tres balizas.",
        "Tiras una, y una ojiva nuclear del submarino cae justo donde aterrizó. Funciona aunque Zao esté muerto, funciona en Far Harbor y en Nuka-World. Y si se la metes en el bolsillo a un enemigo, también funciona.",
        "[deadpan] Un niño vio un monstruo, nadie le creyó, y ahora tienes un submarino nuclear con servicio a domicilio. Escucha a los niños.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. El cañón nuclear.",
        "En los archivos de Fallout cuatro hay un cañón idéntico al Broadsider, el cañón de barco que te regalan los robots del Constitution.",
        "Pero no dispara balas de cañón. Dispara misiles nucleares, de muy corto alcance. Dos mil trescientos cuarenta y nueve de daño.",
        "En el juego nunca se usó. Solo está en un cofre de una sala de pruebas, o en la consola.",
        "[deadpan] Un misil nuclear de muy corto alcance. Lo diseñaron para que el último en enterarse fueras tú.",
    ]},
    {"id": "p1", "frases": [
        "Número uno. The Faderator, el rifle del programador.",
        "Jason Fader trabajó en New Vegas. Y para probar sus cosas, se hizo una sala escondida dentro del juego: el Mentats Test Level.",
        "Un salón como de refugio, con ratas gigantes, mantis, ocho brahmanes cargadores de agua, y tres Powder Gangers que no pelean: solo huyen. Si intentas salir por cualquier puerta, el juego te regresa al principio.",
        "Y en las mesas, hasta seis copias de su rifle. Por fuera es un rifle Gauss normal. Por dentro, ciento sesenta y ocho disparos por segundo, de tres en tres, como una escopeta. Veinte mil ciento sesenta de daño por segundo. Y la munición nunca baja.",
        "Cada expansión grande de New Vegas trajo su propia copia, idéntica. Jason Fader se olvidó de quitar la sala. Y se olvidó de quitar el rifle.",
        "[deadpan] Hay quien deja su firma en los créditos. Jason Fader la dejó en un rifle que no se acaba.",
    ]},
    {"id": "cierre", "frases": [
        "Si alguna vez tuviste una de estas sin consola, eres más raro que ellas. Cuéntalo en los comentarios: todos se leen, y los mejores salen en la próxima transmisión.",
        "Óscar nos escribió que le encantan estas transmisiones de Fallout y las de Skyrim. Las de Skyrim salen en Crónicas de Tamriel, nuestro canal hermano. Te lo dejo aquí al final.",
        "[deadpan] Esto fue Radio Yermo. Suscríbete, y si encuentras una sala con brahmanes y ninguna salida, no toques nada.",
    ]},
]

# ------------------------------------------------------------------ filtro de radio (modo B, nucleo/voz_fx.py → mezcla)
VOZ_FX_DEFECTO = "tinte"                     # los datos: narrador cerca del micrófono con un toque de radio
VOZ_FX = {"intro_0": "radio+sintonia", "subs_0": "radio+sintonia", "subs_1": "radio",
          "cierre_2": "radio+sintonia"}
for _e in ESCENAS:                            # el remate de cada puesto sale por la radio del Yermo
    if _e["id"].startswith("p") and _e["id"][1:].isdigit():
        VOZ_FX[f"{_e['id']}_{len(_e['frases']) - 1}"] = "radio"
