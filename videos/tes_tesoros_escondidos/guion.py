# -*- coding: utf-8 -*-
"""GUION — «15 tesoros ESCONDIDOS de Skyrim que NUNCA encontraste» (Crónicas de Tamriel, escrito el 8-dic-2026; guion ATEMPORAL, R61).
Motor SECUENCIA YT (gameplay por beat; docs/estilo_secuencia_yt.md § REGLA DE ORO y § Tamriel) + KIT ATLAS 3D ≤ 30 % (pedido del
usuario 8-dic; base videos/_atlas_tamriel/, doc estilo_atlas3d.md §10). Datos de investigacion.md, re-cotejados en el hilo el 8-dic
contra UESP (action=raw) y Fandom ES (nombres oficiales y textos del juego en español); la voz NO cita fuentes (R22).
Tema elegido por el usuario el 3-dic y confirmado por la investigación R45 del 8-dic (canales/formula/cronicas_tamriel.md § FÓRMULA VIGENTE).
Voz: SOLO EL PROFETA (cuenta 4), texto TAL CUAL sin FONETICA (docs/voz.md, 12-nov). Turbo, sin [whispers]/[excited]. 2 622 palabras
(≈ 135 ppm medidos en tes_haces_mal y tes_pierdes_siempre → ≈ 18-19 min).

ATLAS ≤ 30 % (≈ 4-5 min): en cada puesto, la frase «dónde está» = toma de mapa (papel UESP original, losa de la comarca con glow,
marcador en el punto) y el resto = clip real de cómo se llega (U13). Tomas grandes: intro (los 15 puntos sobre Skyrim), p13 (ruta
submarina al cofre), p11 (choza → cascada), p5 (gemas repartidas por Solstheim), p4 (ruta de costa a costa, Hibernalia → Haafingar).
GANCHO = la mejor animación del video (R61): vuelo a Falkreath + la estantería que gira (p15 es el 2.º más fuerte; el n.º 1 se promete).

COMENTARIOS (R18 + R46 + R50, cotejados con su texto real en canales/comentarios/cronicas_tamriel.json el 8-dic; ninguno usado antes;
`fab.py yt repetidos tes_tesoros_escondidos`). Tarjetas DENTRO del punto, sin anunciar la pausa:
  agradecimientos: @javieraliagaperez110 (p14, gallina de Cauce Boscoso «eran vegetarianos»), @juancarloshermosillo3510 (p12, «Soy nuevo
  y jugando añoooos»), @dantestone546 (p9, guía de mods), @Manyacds-c4p (p8, «encontré oro… gracias algoritmo»), @marcoadasmecruz795 (p6),
  @fabrizio917 (entrada de cr1, «anulación de haters y elevación de lovers»);
  críticas con burla a SU lógica: @rinakawaii4023 (cr1, «ni un miligramo de criterio»), @edatronash1903 (cr2, encantar da más XP si es
  más caro: FALSO, UESP Skyrim:Enchanting «unaffected by item value, enchantment used, or soul level… 1 base XP for each enchantment»;
  @DarganLord27 dijo lo mismo y NO se contesta dos veces), @juanpexlou2581 (cr3, «Cansa tanta IA»; Radiant AI, respuesta nueva);
  pedidos = broma amable a su favor: @pacholenycocusulew3631 (p3, objetos que se nivelan o se pierden), @StampidaSao (p2, perdibles de
  verdad), @titomedeii7435 (cierre, «faltan capítulos de crónicas»).
Campaña antes del top 3: «casi nueve de cada diez» (86,6 % no suscritos; el «13 de cada 100» ya se usó) · 7 590 → 10 000.
Promo de canal propio AL FINAL (R06): Runa Caída (Radio Yermo fue la del video anterior de la serie de listas).

LO QUE NO SE DICE (sin verificar o repetido): la Gema extraña de Guarda Pineda (piedra de Barenziah, ya contada) · objetos concretos
de los cofres nivelados (mapas VIII y IX, túmulo de Kjenstag) · «el mapa que más lejos te manda» (no medido contra los demás) ·
«Ballena, Halcón, Serpiente» (solo Fandom) · que Raleth murió a manos de sus saqueadores (UESP solo dice que está muerto en su tienda) ·
que Lorenzo comía al morir · «el draugr más poderoso de Skyrim» (opinión de la wiki) · el nombre «Ruinas de los pilares» (sin nombre ES
oficial: en pantalla «ruinas sin marcar · Barleydark Farm») · nombres de las otras ruinas de las gemas (Nchardak/Fahlbtharz: Mzund ya salió).
Lugares ya usados con OTRO tesoro (cambiar encuadre): Punta de la Arpía (p10: balcón y cascada exteriores, no el trono) y la Gruta del
Hombre Hinchado (p1: estatua de Talos, no el claro de Sinding).
"""

TITULO = "15 tesoros ESCONDIDOS de Skyrim que NUNCA encontraste"
ARCHIVO = "tes_tesoros_escondidos"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {}   # ElevenLabs: texto tal cual (12-nov); solo se añade un nombre que se OIGA mal al revisar

# 9-dic: transcripciones leídas una a una; solo difieren nombres propios (trols/trolls, Bern/Byrne, Hjaal, Kagrumez, Sithis,
# Haafingar, Hadrir, Bolar/volar, Manyacds), cifras en dígitos, ciervo/siervo y caces/cases (homófonos)
CER_MAX_POR_FRASE = {"p14_0": .045, "p14_1": .02, "p14_2": .04, "p14_3": .025, "p14_4": .02, "p13_4": .035, "p9_1": .03,
                     "p9_4": .025, "p8_2": .025, "p8_3": .025, "p8_4": .05, "p8_7": .075, "p5_1": .025, "p5_5": .025,
                     "p4_2": .02, "p3_1": .035, "p3_2": .025, "p2_0": .03, "p2_1": .02, "p1_0": .03, "p1_7": .025, "cierre_2": .03,
                     "cr3_0": .02, "p8_6": .025, "p8_3": .035,   # Juan Pe/P., Bern/Vern/Byrne, Hadrir/Jadrir
                     "p10_0": .02}   # 3 tomas distintas y Whisper siempre escribe «10.»: con palabras sí oye «Número» (0-0,42 s)
# terminan hablando hasta el final y la transcripción acaba completa («…argoniana», «…Nos vemos en Tamriel»)
TAIL_MAX_POR_FRASE = {"p11_2": 1.2, "cierre_4": 1.2}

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
        "[deadpan] En Skyrim hay una choza junto al camino que casi todos hemos visto. Y casi nadie ha bajado a su sótano.",
        "Ahí abajo hay un botón en la pared. Y detrás, una cueva entera, con un tesoro que el mapa no marca.",
        "Hoy, quince tesoros escondidos de Skyrim que nunca encontraste: dónde están, cómo se llega, y por qué casi nadie los ve.",
        "[sarcastic] Y quédate hasta el número uno: la espada del último superviviente de un templo de los Cuchillas. Que no aparece si llegas por la misión de siempre.",
    ]},
    {"id": "p15", "frases": [
        "Número quince. Guarda Pineda.",
        "Está en Falkreath, entre los pinos, al oeste de Helgen. Desde fuera es una choza más, con cerradura de nivel adepto.",
        "En el sótano, junto a una estantería, hay un botón en la pared. Púlsalo, y la estantería se abre a un túnel.",
        "Abajo hay una guarida de bandidos con muros de tumba nórdica. Su jefa, Rigel Brazo Fuerte, lleva la llave de la sala del tesoro: cerradura de maestro, dardos y lanzas.",
        "Dentro, en un sarcófago: lingotes de oro y de plata, mena de ébano, gemas, un yelmo encantado y el Molde de plata curioso.",
        "Y en una carta, su padre le contesta: «¡Usa esos brazos recios que tienes, chica! ¡Y deja de mandarme dinero!».",
        "[deadpan] La única bandida de Skyrim que asalta caminos para mantener a su papá. Y su papá no quiere.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. Azote de trols.",
        "En la Cuenca, al oeste de la Torre Cuna de Piedra, hay un risco que el mapa no marca. Y ahí viven dos trols.",
        "Entre cráneos y huesos hay un cadáver con nombre: Frofnir Azote de Trols.",
        "Lleva un martillo de guerra de acero que se llama, cómo no, Azote de trols. Quema con quince puntos de fuego. Pero solo a los trols.",
        "[deadpan] Un hombre con el arma, el apellido y la vocación. Y los trols, que no leyeron nada de eso, siguen vivos.",
        "Javier nos contó que hizo pollo frito con una gallina de Cauce Boscoso, y el pueblo le dejó claro que eran vegetarianos. Javier, estos dos no lo son. Lleva fuego.",
    ]},
    {"id": "cr1", "frases": [
        "Fabrizio dice que lo que más le gusta del canal es la sección de anulación de haters y elevación de lovers. Considérate elevado, Fabrizio. Ahora, la otra mitad.",
        "Rina escribió que dejar que un canal como este te diga lo que debes hacer es no tener ni un miligramo de criterio.",
        "[deadpan] Rina, hoy no te digo qué hacer. Te digo dónde está el oro. Lo que hagas con él ya depende de tu miligramo.",
    ]},
    {"id": "p13", "frases": [
        "Número trece. Los cofres hundidos del Martillo del Mar.",
        "Al noroeste de Lucero del Alba hay un barco encallado. Sale en el mapa, y casi todos lo saquean y se van.",
        "En el camarote, un esqueleto en su cama, aplastado por un cofre. Eso es lo fácil.",
        "Lo escondido está mar adentro. Desde la punta noroeste de la lengua de tierra donde encalló, nada recto al norte, siguiendo el fondo.",
        "Junto a una roca sumergida hay un cofre de cerradura experta, lleno de botín, con el libro «Sithis», que te sube Alteración.",
        "[deadpan] Del barco no se sabe ni de dónde venía ni a dónde iba. Solo queda un muerto aplastado por su propio cofre. Que también es una forma de cuidar el tesoro.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. El tesoro del muerto.",
        "Muy al noreste de Hibernalia, más allá del naufragio del Guerra de Invierno, hay un islote en el mar helado. Sin nombre y sin marcador.",
        "Sigue la orilla al norte desde el naufragio, y rodea a nado unas rocas de hielo, por la derecha.",
        "Bajo una bandera hay un esqueleto, seis lingotes de oro, una daga encantada, y el libro «Mendigo», que sube Carterismo.",
        "[deadpan] Alguien enterró su tesoro, plantó una bandera para encontrarlo, y se murió encima. El plan salió a medias.",
        "Juan Carlos dice que es nuevo en el canal, pero que lleva años jugando. Juan Carlos, este islote también lleva años ahí. Y nadie le ha hecho caso.",
    ]},
    {"id": "p11", "frases": [
        "Número once. Lorenzo el afortunado.",
        "En la Marca Oriental, en la orilla del río Blanco, frente a la Prisión abandonada, hay una choza destrozada.",
        "Dentro está Lorenzo, un bandido. Le cayó un árbol encima, en su propia casa. En el bolsillo lleva el Mapa del tesoro nueve. Y «La sensual doncella argoniana».",
        "El mapa te manda a una cascada junto a la Hondonada del Timón Roto, al sureste de Riften.",
        "El truco: ese cofre no aparece hasta que recoges el mapa. Puedes pasar cien veces por esa cascada, y ahí no hay nada.",
        "[deadpan] Lorenzo el afortunado: un árbol en la cabeza, y ese libro en el bolsillo. En Skyrim, hasta los apodos tienen sentido del humor.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. El botín de Punta de la Arpía, que te llevas sin entrar.",
        "En la Cuenca, al oeste de Puente del Dragón, Punta de la Arpía son unas ruinas tomadas por un cuervo sombrío. Casi todos entran por la puerta. Lo mejor está fuera.",
        "Trepa la ladera a la izquierda de la puerta hasta lo alto de la cascada: ahí están Gracia de depredador, unas botas que apagan tus pasos, y un cofre.",
        "Luego ve hacia la izquierda por la colina, y salta a la plataforma.",
        "En la mano de una bruja muerta está Espina sangrienta: una daga que atrapa almas. Y que además drena salud, aunque su descripción no lo diga.",
        "[deadpan] Una daga que miente en su propia ficha. Y era de una bruja. Qué sorpresa.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. El Laberinto de Shalidor.",
        "En la Marca de Hjaal, a la entrada de Laberintia, hay un laberinto de muros de piedra. Casi todos pasan corriendo, camino de la misión del Colegio.",
        "Dentro hay un cadáver calcinado, con una nota:",
        "«Entra dos veces, sal solo una. La alteración te llevará a la destrucción. Solo la ilusión te mostrará la senda de la restauración. No conjures, intenta ser conjurado».",
        "No es poesía: es la solución. Cada muro lleva el sigilo de una escuela, y se abre con un hechizo de esa escuela, en ese orden. En la última prueba, te conjuran a ti un dremora y sus atronachs.",
        "El premio es la Diadema de sabio: los hechizos de las cinco escuelas te cuestan un cinco por ciento menos de magia.",
        "[deadpan] El de la entrada tenía la nota en la mano. Leerla, la leyó. Entenderla, ya vemos que no.",
        "Dante es novato con los mods, y pide una guía para instalarlos. Anotado, Dante. Este tesoro no necesita ninguno: solo leer mejor que el de la entrada.",
    ]},
    {"id": "cr2", "frases": [
        "Y Edatronash escribió que en el video de las cosas que haces mal me equivoqué: que encantar da más experiencia cuanto más caro es el encantamiento.",
        "Lo volví a mirar. Al encantar, el juego da la misma experiencia por cada objeto: no importan el valor, ni el efecto, ni el tamaño del alma. Lo que sí cambia según el efecto es desencantar.",
        "[deadpan] Edatronash, gastar un alma grande para subir Encantamiento es pagar un chicle con un billete grande. Te dan el mismo chicle, y el billete se queda en la tienda.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. La Mina de la Posibilidad Fugaz.",
        "En la Grieta, al este de Riften, hay una mina abandonada. Y según su propio diario, dentro no hay nada.",
        "El diario es de Hadrir. Su compañero Bern llegó con el título de una vieja mina de oro, y excavaron tres semanas sin sacar ni una veta.",
        "Y Bern insistía, una y otra vez: «Solo un poco más, Hadrir». «Estamos muy cerca, Hadrir».",
        "Un día, Hadrir volvió de Riften, y Bern ya no estaba. Lo último que escribió: «Bern, si encuentras esto, esperaba más de ti».",
        "Ahora sube a la repisa que hay detrás de la cascada de la mina. Al fondo de un pasillo corto: tres vetas de oro. Y un esqueleto bajo un derrumbe, abrazado a su pico.",
        "[deadpan] Bern nunca se largó. Encontró el oro, y se le vino el techo encima. Y Hadrir lo maldijo sin saber que estaba detrás del agua.",
        "Manyacds no sabe cómo llegó al canal, pero dice que encontró oro. Gracias, algoritmo. Bern también encontró oro, Manyacds. Tú, por lo menos, sigues aquí para contarlo.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. El hacha detrás del trono.",
        "En Hibernalia, al suroeste de la ciudad, está el Túmulo de la Cuaderna del Hierro. Al fondo espera el Señor de la guerra Gathrik, en un trono que da la espalda a la entrada.",
        "Lo matas, abres su cofre, y te vas por el atajo. Y nunca miras detrás del trono.",
        "Ahí está el Hacha de combate de acero de alma exaltada. Su encantamiento es único: quema y atrapa almas, las dos cosas a la vez.",
        "Y si la desencantas, aprendes ese encantamiento doble para tus propias armas.",
        "[deadpan] Un señor de la guerra que guarda su mejor arma detrás de la silla. Como el control remoto, pero con fuego.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. La granja que borraron del juego.",
        "En Carrera Blanca, al sureste del Campamento del Árbol Somnoliento, hay unas ruinas sin nombre: piedras enormes, y tres pilares giratorios con una serpiente, una ballena y un águila.",
        "En el editor del juego, el lugar sí tiene nombre: la granja Barleydark, una granja que se empezó y nunca se terminó.",
        "La solución está en las piedras de alrededor. Gira los pilares, tira de la palanca, y se abre una reja: abajo, un esqueleto y un cofre.",
        "Pero si te equivocas y tiras de la palanca, tienes que esperar treinta días del juego para volver a intentarlo.",
        "[deadpan] Una granja sin casa, sin granjero y sin cosecha. Lo único que terminaron fue el cofre. Prioridades.",
        "Marco dice que pasan los años y no deja de aprender algo nuevo de Skyrim. Marco, de esta granja ni sus constructores se acuerdan.",
    ]},
    {"id": "cr3", "frases": [
        "Por cierto, Juan Pe escribió que cansa tanta inteligencia artificial.",
        "Juan, lo escribiste en un canal de Skyrim, un juego donde guardias, tenderos y bandidos se mueven con un sistema que Bethesda llamó Radiant AI.",
        "[deadpan] O sea, que la IA te cansa desde hace más de diez años. Pero aquella te mete a la cárcel por un tenedor. Esta, por lo menos, te dice dónde está el oro.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. El Arco negro enano del destino.",
        "En Solstheim, al sur del Templo de Miraak, están las ruinas enanas de Kagrumez. Al fondo, una puerta que, según quien la encontró, nadie ha abierto desde los tiempos de los enanos.",
        "Para abrirla necesitas cuatro de las cinco gemas de resonancia. Dos las lleva un saqueador muerto en las ruinas. Las otras, el juego las repartió por media isla.",
        "Cada combinación de gemas abre una arena llena de autómatas enanos. Tres arenas después, la puerta cede.",
        "Dentro, diamantes, y el arco: cada flecha tiene la mitad de probabilidades de robar salud, aguante y magia, cada una por separado.",
        "[deadpan] Raleth Eldri, el que encontró la puerta, escribió que contrataría a gente que solo se moviera por el tesoro. Él está muerto en su tienda. Su saqueador, muerto dentro. Con dos gemas en el bolsillo.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. El mapa del tesoro que te cruza medio Skyrim.",
        "En la costa helada de Hibernalia, al sureste de la Cueva de la Costa Lúgubre, hay dos cazadores muertos, dos horkers muertos, y un horker vivo.",
        "Uno de los cazadores, a veces tapado por un horker, lleva el Mapa del tesoro ocho. Y el mapa te manda al otro extremo del norte: a Puente del Dragón, en Haafingar.",
        "La llave está en un morral, al pie de uno de cinco árboles al sur del puente. Y el cofre, con cerradura de maestro, bajo el agua del río Karth.",
        "[deadpan] Dos cazadores contra tres horkers. Ganaron los horkers. Y el que sobrevivió se quedó de guardia. Por si vuelves.",
    ]},
    {"id": "campana", "frases": [
        "Un momento. Casi nueve de cada diez personas que ven este canal no están suscritas.",
        "Somos siete mil quinientos, camino de diez mil. Si hoy te llevas un tesoro, suscribirte es gratis. Y, a diferencia del cofre del río, no necesita llave.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. El arco que no está a la venta.",
        "En Solstheim, al sur de Kagrumez, hay un puesto comercial en ruinas. De día, vacío. Entre la medianoche y las cinco de la mañana aparece un mercader dunmer, Falas Selvayn, con el Arco de cristal del príncipe ciervo.",
        "Es un arco que crece contigo: te da cinco de salud y de aguante, y cinco más por cada veinte animales que caces con él, hasta veinticinco. El príncipe ciervo es Hircine, el daedra de la caza.",
        "El problema: Falas no lo vende. Y es esencial: no puede morir.",
        "Con la ventaja de Carterismo Dirección errónea, se lo robas. Sin ella, le metes un arma en el bolsillo: se la equipa, suelta el arco, y ya se lo puedes comprar.",
        "[deadpan] Un mercader que abre a medianoche, en unas ruinas, con un arco que no vende. Falas, eso no es una tienda, es una coartada.",
        "Y Pacholeny pidió objetos que se pierden o que se nivelan. Este se nivela contigo. Y el número uno, se pierde.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. El fantasma de las Ruinas de Kjenstag.",
        "En la Marca de Hjaal, al este de Morthal, hay unas ruinas con un sarcófago. Si llegas de noche, entre las ocho y las cinco, un fantasma sale corriendo. No ataca: quiere que lo sigas.",
        "Te lleva a un túmulo sin marcar, junto al campamento de los Capas de la Tormenta, donde dos bandidos saquean una tumba: un draugr momificado, un arma, una joya y un escudo.",
        "Pero si encuentras el túmulo antes, de día, y abres la trampilla, el fantasma ya no aparece.",
        "Y lo más oscuro: si matas al fantasma por el camino, de sus cenizas sacas una armadura nórdica antigua completa.",
        "[deadpan] Un fantasma te pide ayuda, y la mejor recompensa es matarlo. Skyrim, en una frase.",
        "Stampida pidió cosas perdibles de verdad, no solo difíciles de encontrar. Stampida, este fantasma es las dos. Y tu lista queda apuntada.",
    ]},
    {"id": "p1", "pre": 0.8, "frases": [
        "Y el número uno. La Hoja del juramento de Bolar.",
        "En Falkreath, al norte de la ciudad, está la Gruta del Hombre Hinchado: un valle escondido con una estatua de Talos al fondo. A sus pies, una katana akaviri, y una nota: el Escrito de Bolar.",
        "«Quien lea esto debe saber que yo, Acilius Bolar, último de los Cuchillas superviviente al ataque al templo del Soberano de las Nubes, me he refugiado aquí… Los Thalmor han venido a por mí… Si eres digno, toma mi espada y haz tú lo mismo».",
        "El templo del Soberano de las Nubes es el mismo que visitaste en Oblivion. Bolar sobrevivió a su caída, y se escondió aquí, junto a Talos.",
        "La espada vale más de mil monedas. Cada golpe quita veinticinco de aguante, y espanta a los enemigos más débiles durante treinta segundos.",
        "El problema: casi todos llegan a esta gruta por Emboscada nocturna, la misión del daedra de la caza. Y durante esa misión, la gruta cambia entera, y la espada no está.",
        "Si ya empezaste la misión sin cogerla, solo queda matar a Sinding, y no volver a entrar en un mes del juego. Entonces la gruta vuelve a ser la de antes.",
        "[deadpan] Bolar sobrevivió a la caída de su templo y a los Thalmor. Y medio Skyrim pasa por su gruta persiguiendo a un hombre lobo, sin mirar a la estatua.",
    ]},
    {"id": "cierre", "frases": [
        "Este es el top. De una choza con un botón en el sótano, a una espada que espera al pie de Talos.",
        "¿Cuántos habías encontrado? ¿Y cuál vas a buscar primero? Déjalo en los comentarios, que yo los leo todos, uno por uno.",
        "Y Tito, que dice que faltan capítulos de crónicas: hoy fueron quince. Y casi todos acaban con un esqueleto.",
        "Suscríbete, que vamos camino de diez mil.",
        "[deadpan] Y si te gustan los juegos que esconden lo mejor, Runa Caída, nuestro canal hermano, es todo Elden Ring. Ahí no te esconden un tesoro: te esconden el juego entero. Nos vemos en Tamriel.",
    ]},
]
