# -*- coding: utf-8 -*-
"""GUION — «Las 3 BANDAS de WoW Forever que abren el 9 de DIC» (Crónicas de Warcraft, 2-dic-2026; mié 9-dic 09:00 CDMX).
Motor SECUENCIA YT (gameplay por beat) + PRIMERA FUSIÓN con el KIT ATLAS 3D (docs/estilo_atlas3d.md): mapa 2D original cuando
baste, mapa 3D (relieve, rutas, corte lateral, capa `mundo` real) cuando el guion lo pida. Copiado de wow_ajustes_macros.
Tema (Claude, 2-dic, con datos; el usuario: «hagamos tu recomendación»): las 3 bandas que abren el 9-dic, de menor a mayor
(10 → 20 → 40), dónde está cada una, cómo se llega, la sintonización de Onyxia como RUTA, cómo prepararse.
Investigación: videos/_investigacion_wow_bandas_9dic.md + _2.md (nada fuera de ahí; lo SIN CONFIRMAR no se dice como hecho).
Lore de dominio público del juego (Illidan preso bajo el Hyjal, Maiev, Batalla del Monte Hyjal, Lady Prestor = Onyxia).
OVERGEAR campaña 3, integración 4: http://overgear.s.gy/CRONICAS/9 · CRONICAS10 · texto = promo aprobado por Alice adaptado
(igual que wow_ajustes_macros), DESPUÉS del 1.er punto (min 4-5). Brief §7: «WoW Forever», nada de «temporada» ni «Classic»,
sin tier lists ni «mejor clase», sin BiS, sin prometer botín, tamaños fijos 10/20/40, NADA contra comprar oro.
VOZ: Remy ELEVEN entero (clon de la voz Applio en ElevenLabs, cuenta 3), eleven_v4_turbo, tono ORIGINAL sin semitonos (el usuario, 2-dic: eligió la 2 de la muestra Applio-Jorge / Remy Eleven / Johnny, probó -2 semitonos y prefirió el original). Antes Applio con base es-MX-JorgeNeural (Microsoft retiró fr-FR-RemyMultilingual). Corchetes sobrios en pocas frases; escritura normal. DURACIÓN: ~25 min.
Comentarios (≤ 10 días; `yt comentario` ya hizo sus tarjetas; ids en ESTADO.md): burla1 @bad.3lood · gracias1 @rubenaguilera2362
@hectorjaviersolorzano1906 · burla2 @cristianmuria8348 + @VillStutz + @JordiAmaya-y4i3h · gracias2 @lily_heen
@ZonaInterditada @Jornada_Casual · cierre @lordsolux. Ninguno junto a Overgear; sin anunciar la pausa.
"""

TITULO = "Las 3 BANDAS de WoW Forever que abren el 9 de DIC"
ARCHIVO = "wow_bandas_9dic"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ_APPLIO = dict(tts_voice="es-MX-JorgeNeural", rvc="RemyOriginal", pitch=0, rate=0)
VOZ_REMY_ELEVEN = "sm2N86ydG2QhV8LIVa9b"   # clon en ElevenLabs de la voz Applio (cuenta 3; la 2 tiene otro id y el pago fallido)
VOZ = dict(motor="elevenlabs", voice_id=VOZ_REMY_ELEVEN, modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"), por_cuenta={2: "Syrb04Gbt8V9UQZNUAmw", 3: VOZ_REMY_ELEVEN, 4: "85fXV7fDzTkc42RZ8wJT"},
           ajustes_por_voz={"HNSF1CTQmub252yhXROX": dict(sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer",
                                                                       "happy", "mischiev", "giggl", "joy"))},
           referencia=r"C:\chatterbox_voices\RemyOriginal_applio.wav")
# Grafía que lee Applio (grafías del canal: C:\googleimagenes\FONETICA_CHECKLIST.md); de la más larga a la más corta
FONETICA_APPLIO = {
    "Lady Prestor": "Léidi Préstor",
    "World of Warcraft Forever": "Wórld of Wárcraft Foréver", "World of Warcraft": "Wórld of Wárcraft", "Forever": "Foréver",
    "Blizzard": "Blízard", "Overgear": "Óverguir", "CRONICAS10": "Crónicas diez", "Azeroth": "Azeróth", "Onyxia": "Oníxia",
    "Warcraft tres": "Wárcraft tres", "Illidan": "Ilidán", "Hyjal": "Jáyal", "Nordrassil": "Nordrásil", "Malfurion": "Malfúrion",
    "Drakkisath": "Drákisaz", "Rexxar": "Réksar", "Vermiothalak": "Vermiótalak", "Omokk": "Ómok", "Voone": "Vún", "Eitrigg": "Éitrig",
    "Archimonde": "Árchimond", "Mazthoril": "Mázzoril", "Khalith": "Kálit", "Amethrax": "Amétrax", "Darlissa": "Darlísa",
    "Del'lynar": "Del línar", "Kathris": "Kátris", "Gharalis": "Garális", "Nythus": "Nítus", "Nelanna": "Nelána",
    "Argelmach": "Árguelmach", "Nazgrim": "Násgrim", "Windsor": "Uíndsor", "Maxwell": "Máxuel", "Bolvar": "Bólvar",
    "Prestor": "Préstor", "Katrana": "Katrána", "Maiev": "Máiev", "Zarpanudo": "Zarpanúdo", "Interditada": "Interditáda",
    "Solux": "Sólux", "Haleh": "Jálej", "Umbrinoth": "Umbrínoz", "Taldramir": "Taldramír", "Chronalis": "Cronális",
    "Axtroz": "Áxtroz", "Nozdormu": "Nozdórmu", "Sylvestris": "Silvéstris", "Kargath": "Kárgaz", "Nefarian": "Nefárian",
    "Thrall": "Tral", "Vord'anaar": "Vordanár", "Thaurissan": "Táurisan", "Cataclysm": "Cataclísm", "Naxxramas": "Naxrámas",
    "Burning Crusade": "Bérning Cruséid", "Grim Batol": "Grim Batól", "Orgrimmar": "Órgrimar", "Stutz": "Stuts", "slop": "eslop", "Remy": "Rémi", "Microsoft": "Máicrosoft",
}
FONETICA = {}   # ElevenLabs: escritura normal (FONETICA_APPLIO queda solo de respaldo)
CER_MAX_POR_FRASE = {   # falsas alarmas de Whisper (nombres, cifras), revisadas a mano el 2-dic
    'h_jefes_4': 0.032, 'h_rey_4': 0.039, 'gracias1_0': 0.03, 'gracias2_0': 0.033,
    't_donde_1': 0.03, 't_donde_2': 0.043, 't_donde_3': 0.035, 't_lore_2': 0.052, 't_jefes_0': 0.07, 't_jefes_1': 0.066, 't_puerta_4': 0.05, 't_puertab_4': 0.034, 't_puertab_5': 0.038, 'h_donde_0': 0.036, 'h_donde_1': 0.038, 'h_donde_2': 0.043, 'h_lore_0': 0.028, 'h_lore_1': 0.051, 'h_jefes_0': 0.045, 'h_jefes_1': 0.046, 'h_jefes_2': 0.076, 'h_jefes_5': 0.059, 'o_alianza2_2': 0.034, 'o_alianza2_7': 0.038, 'o_alianza2b_0': 0.039, 'o_horda_1': 0.065, 'o_horda_2': 0.092, 'o_horda_4': 0.051, 'o_horda_6': 0.026, 'o_hordab_2': 0.029, 'o_hordab_3': 0.034, 'o_hordab_5': 0.033, 'burla2_0': 0.027, 'burla2_1': 0.031, 'burla2_3': 0.024, 'relevo_9_0': 0.023, 'o_fases_1': 0.034, 'prep_1': 0.062, 'cierre_0': 0.041,
    'gracias1_1': 0.02, 'gracias2_1': 0.02,   # 3-dic, Oliver: Whisper escribe Natgrim/Lili (nombres bien dichos)
    'voces_1': 0.4,   # 4-dic: cita francesa por PISTAS voz_francesa; comprobada en el MASTER: CER 0,04 aislada / 0,0 en contexto
    't_puerta_2': 0.026,   # 3-dic, Oliver: las 4 tomas = «Aula gelada, la giladora» (aspira la H de Hiladora; R20: sin fonética en ElevenLabs)
}
TAIL_MAX_POR_FRASE = {}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={"scene-166": 1.0},   # cita ORIGINAL «Many whelps! Now, handle it!» (l7GoGIwLvhg, solo 1421,25-1424,85 s; _cita_whelps.py)
    # 4-dic (revisar-master #3): scene-032 trae la marca «Fragmentations» en la barra de abajo (~8 s) → fuera la franja inferior
    recorte_por={"scene-032": (0, 0, 0, .17)},   # se mide con las hojas de clips (previews/_rec), como en wow_ajustes_macros
    yt=dict(sufijo="World of Warcraft", min_s=90, max_min=240, alto=1080, evitar_canales=[]),
)

# 4-dic (revisar-master #6): bajo Oliver (251-261,6 s) la música de Cuna del Invierno iba solo ~3,8 dB por debajo → -5 dB ahí
MEZCLA = dict(musica_curva=[(0, 0), (250.3, 0), (250.8, -5), (261.7, -5), (262.2, 0), (1770, 0)])

ESCENAS = [
    {"id": 'intro', "pre": 0.3, "frases": [
        'El nueve de diciembre, World of Warcraft Forever abre tres bandas el mismo día. Una para diez jugadores, una para veinte, y una para cuarenta.',
        'Dos de ellas son nuevas, y nadie las ha jugado: no estuvieron en la beta, ni están en el reino de pruebas.',
        '[short pause] La tercera es la dragona que todo veterano recuerda: Onyxia. Y para verla, cada uno de los cuarenta necesita un amuleto que no se compra.',
        'En una de las nuevas hay una puerta que muy pocos van a cruzar la primera semana. Y en los archivos del juego aparece un nombre que no está en ninguna lista de jefes.',
        'Así que hoy te llevo a las tres, en el mapa: dónde está cada entrada, cómo llegas, qué necesitas antes de entrar, y cómo prepararte para la primera noche.',
        'Vamos de la más pequeña a la más grande. Y la de cuarenta tiene una cadena de misiones que deja a medio grupo afuera.',
    ]},
    # ---------------- 1. LAS CAVERNAS DEL TÚMULO (10) ----------------
    {"id": 't_donde', "post": 2.0, "frases": [
        'Primera banda: las Cavernas del Túmulo. Diez jugadores y ocho jefes. Es la primera banda de diez que tiene World of Warcraft Forever.',
        'Están debajo del Monte Hyjal, en el norte de Kalimdor. Y tienen algo que ninguna otra banda del juego tiene: tres entradas.',
        'Una, desde el propio Monte Hyjal. Otra, desde Cuna del Invierno, la tierra nevada que queda al noreste de la montaña.',
        'Y la tercera, desde Bastión Faucenegra, la mazmorra de los furbolgs en el norte de Azshara. Una de las puertas a la banda está detrás de su último jefe.',
        'Y Faucenegra no es una mazmorra pequeña: según sus creadores, ocupa más terreno que las Profundidades de Roca Negra.',
        'Lo bueno: las Cavernas no piden sintonización. Llegas a cualquiera de las tres puertas, con tu grupo de diez, y entras.',
    ]},
    {"id": 't_lore', "frases": [
        'Y no es una cueva cualquiera. Ahí abajo estuvo encerrado Illidan Tempestira durante diez mil años.',
        'Malfurion encerró a su propio hermano después de la Guerra de los Ancestros, por crear un nuevo Pozo de la Eternidad en la cima del Hyjal.',
        'Y lo dejó al cuidado de Maiev y de sus carceleras. Si jugaste Warcraft tres, ya bajaste aquí: la banda está inspirada en la misión Hermanos de sangre.',
        "La de sacar a Illidan de su celda. Por eso el corazón de la banda tiene nombre propio: la Prisión de Vord'anaar.",
        'Y los guardianes de esa red de prisiones bajo tierra siguen ahí. Se llaman los Vigías, son carceleros de los elfos de la noche, y su trabajo es que nada se escape.',
        'De ellos depende la llave de la mitad de esta banda. Pero primero, los jefes.',
    ]},
    {"id": 'voces', "frases": [
        'Y si la voz te suena un poco distinta hoy, no es tu imaginación. La voz de siempre tuvo un problema que no fue culpa de nadie aquí.',
        'Se hacía con un programa que partía de una voz de Microsoft. Y Microsoft la retiró: ahora esa voz lee el español con acento francés.',
        'Así que hay tres opciones, y tú decides cuál se queda. La primera soy yo: Remy, el mismo de siempre, pero hecho de nuevo en ElevenLabs.',
        'Y yo soy la segunda opción: Remy en el programa de siempre, pero sobre una voz mexicana. Me parezco más a la de antes, aunque no soy igual.',
        'Y la tercera soy yo, el Profeta. Más grave, más profundo, y sin ninguna prisa. Elegir no es difícil.',
        'Y para que compares, hoy las tres narramos este video por turnos. Vota en los comentarios: uno, dos o tres. La que gane narra el siguiente.',
    ]},
    # 3-dic (el usuario): un pedazo corto con SU voz clonada («el Humano tras el Telón», nunca «el jefe»)
    {"id": 'humano', "frases": [
        '[sighs] Ya sé que les da pereza, y que no les gusta para nada elegir una voz nueva.',
        'Pero nos quitaron la voz original, y después de secarnos las lágrimas, toca elegir una de las opciones. La que gane la votación se queda. Y esto solo pasa en este video.',
    ]},
    {"id": 'relevo_1', "frases": [
        'Y para que puedas comparar, el veterano abre con los jefes. Todo tuyo, Remy de siempre.',
        'Gracias, Remy nuevo. Yo llevo años diciendo nombres de jefes en este canal, así que esto es como volver a casa.',
    ]},
    # 3-dic (el usuario): «la voz de Remy Applio con Jorge está muy chafa»: en el minuto 4 lo interrumpe Oliver (opción 2 nueva)
    {"id": 'intruso', "frases": [
        '[sighs] No, no, no, espérate tantito. ¿Esa es la voz de siempre? [laughs] Suena a GPS con gripa leyendo el directorio telefónico. Mira, mejor hablo yo por ti: aquí la gente vino a oír jefes, no un contestador descompuesto. Mucho gusto, soy Oliver. Y desde aquí, sigo yo.',
    ]},
    {"id": 't_jefes', "frases": [
        'Los ocho jefes, con el nombre que usa el juego en español. Aullahelada, Khalith la Hiladora de pavor, Amethrax, y Ravus y Darlissa, que van en pareja.',
        "Luego, el Anciano Zarpanudo, el Pozo de lamento, Del'lynar Xilocanto, y Sonya Santoscuro.",
        'Y hay una pista de quién cierra la banda. De las Cavernas, el juego solo lleva la cuenta de muertes de una jefa: Sonya Santoscuro.',
        'Esa estadística suele guardarse para el jefe final. Blizzard no lo ha confirmado, así que tómalo como pista, no como hecho.',
        'De sus peleas no se sabe nada más. Nadie ha visto estas bandas por dentro todavía.',
        'Lo que sí dijeron sus creadores es la dificultad: un poco más dura que el Núcleo de Magma, más cerca de la Guarida Alanegra. Y el que llegue confiado, se va a llevar una sorpresa.',
    ]},
    {"id": 't_puerta', "frases": [
        'Y aquí está el truco de esta banda. Cerca de la entrada hay una puerta enorme que lleva a la parte más profunda de la prisión. Y no se abre sola.',
        'Primero tienes que vencer a cinco jefes. Y en los datos del juego hay exactamente cinco fragmentos corruptos, cada uno con el nombre de un jefe.',
        'Aullahelada, la Hiladora de pavor, Zarpanudo, el Pozo de lamento y Amethrax. Si los fragmentos dicen la verdad, esos son los cinco de antes de la puerta.',
        'Los cinco fragmentos se juntan en una gema corrupta. Y esa gema se lleva a los Vigías, a su campamento en Cuna del Invierno.',
        "Con eso, y con suficiente reputación con los Vigías, se forja el Broche de los Celadores: la llave de la Prisión de Vord'anaar.",
        'El problema es la reputación. Hoy solo se conoce una forma de subirla: una estatuilla de búho, de piedra y con dos ojos de zafiro, que se encuentra dentro de las mismas Cavernas.',
    ]},
    {"id": 'relevo_2', "frases": [
        'Y ahora llega la parte de la puerta, que es la más enredada de esta banda. Profeta, ¿sigues tú?',
        'Me animo a todo. Hablas como si una puerta pudiera detenerme. Sigamos.',
    ]},
    {"id": 't_puertab', "post": 1.5, "frases": [
        'Y cuánta reputación pide el broche, Blizzard todavía no lo ha dicho. Una pieza de la misión pide Honorable, pero eso no garantiza que el broche pida lo mismo.',
        'A cambio, los Vigías venden cuatro líneas de anillos, una por rol: para cuerpo a cuerpo y cazadores, para lanzadores, para sanadores y para tanques.',
        '[sighs] O sea: lo más probable es que la primera semana muchos grupos se queden frente a esa puerta. La reputación no se salta, se sube.',
        '[curious] Y detrás de la puerta, ¿qué hay? Blizzard solo dice que lo tendrá que descubrir cada grupo.',
        'Pero en los archivos del juego hay un nombre que no aparece en la lista de los ocho: Umbrinoth. Un demonio, con dos colmillos que hacen daño de Sombrallama.',
        '[thoughtful] Sus creadores ya dijeron que habrá jefes ocultos. Si Umbrinoth es uno de ellos, nadie lo sabe todavía. Tómalo como rumor, y guárdalo.',
    ]},
    # ---------------- OVERGEAR (min 4-5; texto aprobado adaptado) ----------------
    {"id": 'overgear', "post": 2.6, "frases": [
        'Y antes de subir a la cima del Hyjal, algo que ningún mapa te enseña: cómo jugar tu clase dentro de una banda. Para eso existe el patrocinador de hoy.',
        'Este video lo patrocina Overgear, con su coaching para World of Warcraft Forever.',
        'Son sesiones individuales por horas, por voz o por texto. Y juegas tú con tu personaje todo el tiempo.',
        'Un coach mira tus talentos, tu rotación y tus propios errores, con la versión del juego que está activa hoy.',
        'Porque las guías no siempre van al día. Una rama de talentos escrita antes del último ajuste ya puede estar desfasada.',
        'Y si todavía vas camino del sesenta, también te ayudan con eso.',
        'Y para las bandas del nueve de diciembre: resistencia al fuego para la Guarida de Onyxia, consumibles, y qué equipo previo a la banda vale la pena buscar.',
        'En un video de bandas, esto cuenta doble: tu primera noche en una banda se aprende más rápido con alguien que ya sabe qué mirar.',
        'Si reservas dos horas o más, ahorras un cinco por ciento, con reembolso en cada pedido. Y lo que aprendes se queda contigo para la siguiente banda.',
        'El enlace está en la descripción, y hay un código para ti.',
        'Usa el código CRONICAS10 y te llevas un diez por ciento de descuento.',
    ]},
    # ---------------- 2. CIMA HYJAL (20) ----------------
    {"id": 'relevo_3', "frases": [
        'La cima del Hyjal es una montaña, y las montañas me quedan bien. Pero se la dejo al nuevo. Que aprenda.',
        '[amused] Gracias por la confianza, Profeta. Y tranquilo, que aprendo rápido.',
    ]},
    {"id": 'h_donde', "post": 2.0, "frases": [
        'Segunda banda: la Cima Hyjal. Veinte jugadores, y trece jefes. Es la que más jefes tiene de las tres.',
        'Está arriba, en la cumbre del Monte Hyjal, junto a Nordrassil, el Árbol del Mundo. Justo encima de la prisión de la que te acabo de hablar.',
        'En el Monte Hyjal hay dos maestros de vuelo: Bluebell, al sur de la montaña, y Fayran Elthas, más hacia el este. La primera vez, como siempre, toca llegar a pie.',
        'Y arriba no se vuela. La cumbre se recorre a pie, y sus creadores la describen como mucho más salvaje que la versión que vimos en Cataclysm.',
        'Tampoco pide sintonización. Y la banda se abre con un combate contra un guardián antiguo, en la puerta.',
        'Dentro, el camino no es un pasillo: va por la superficie de la montaña, y también por debajo, por túneles.',
    ]},
    {"id": 'h_lore', "frases": [
        'Y esa cumbre tiene historia. Ahí se libró la Batalla del Monte Hyjal: elfos de la noche, humanos y orcos, juntos contra la Legión Ardiente.',
        'Archimonde cayó a los pies del Árbol del Mundo. Y Nordrassil se sacrificó para detenerlo.',
        'Con ese sacrificio, los elfos de la noche perdieron su inmortalidad. Acuérdate de esa palabra, porque vuelve en un minuto.',
        'Y ojo: esta no es la banda de Burning Crusade, la de viajar al pasado para pelear contra Archimonde. En Forever, Archimonde ya está muerto. Esta cumbre cuenta otra historia.',
    ]},
    {"id": 'relevo_4', "frases": [
        'Y ahora vienen trece nombres seguidos. Oliver, ya que te colaste, esto es lo tuyo.',
        'Trece nombres, y ninguno va a sonar a GPS con gripa. Eso te lo prometo.',
    ]},
    {"id": 'h_jefes', "frases": [
        'Los trece jefes. Bandalar, el Batallón Perdido en el Tiempo, el Antiguo acechador penumbroso, Kathris la Atormentada, y el Ancestro Minderel.',
        'Después, el Consejo de Espinas, El Rey Salvaje, el Anciano de la descomposición, y Sylvestris Cantocaso.',
        'Y cierran Gharalis el Abisal, Anara Viento Gélido, el Rastreador Ventoleve, y Nythus el Atasueños.',
        'Y de esos trece, los archivos del juego ya dejan ver un par de pistas, todavía sin confirmar.',
        'Sylvestris Cantocaso tendría la vida compartida con otro ser. Si es así, lo que le quitas a uno se lo quitas a los dos.',
        'Y Kathris la Atormentada tiene hechizos de montura: parece que monta algo, o que algo la lleva encima.',
    ]},
    {"id": 'burla1', "frases": [
        'Trece nombres en español, uno por uno. Y en los comentarios, alguien resumió este canal como IA slop.',
        '[deadpan] Te traje trece jefes con su nombre completo, y tú me dejaste dos palabras en inglés. Me parece un intercambio justo. Y ahora, el jefe que más importa de los trece.',
    ]},
    {"id": 'h_rey', "frases": [
        'De todos, el que más llama la atención es El Rey Salvaje. Blizzard lo dice claro: busca recuperar su inmortalidad, y la que alguna vez tuvieron los elfos de la noche.',
        'Sí, la misma inmortalidad que se perdió en esta cumbre. Y recuperarla, dice Blizzard, tendrá un costo devastador.',
        'Y otra pista: de toda la banda, el juego solo cuenta las muertes del Rey Salvaje. Igual que con Sonya abajo. Todo apunta a que es el jefe final, aunque nadie lo ha confirmado.',
        'Hay hasta un objeto de misión con su nombre: el Amuleto del Rey Salvaje. Y su descripción bromea con que el collar parece un oso, un ciervo y un águila a la vez.',
        '[chuckles] Un cieraguiloso, lo llama el propio juego. Blizzard también tiene sentido del humor.',
        'Ahora, el legendario. Blizzard dijo que estas dos bandas nuevas preparan el terreno para encuentros, conjuntos nuevos, y una recompensa legendaria.',
    ]},
    {"id": 'relevo_5', "frases": [
        'Un legendario merece una voz a su altura. Profeta, adelante, que tú sí suenas a bastón de dos manos.',
        'Lo tomo como un cumplido. Ese legendario, entonces.',
    ]},
    {"id": 'h_reyb', "frases": [
        'Ese legendario ya tiene nombre: Taldramir, el Bosque Susurrante, un bastón a dos manos. Pero su misión está anunciada para la primavera de dos mil veintisiete.',
        '[sighs] O sea: el nueve de diciembre no sale. Y todavía nadie sabe de qué jefe sale, ni lo que hace. El que te diga lo contrario, lo está adivinando.',
    ]},
    # ---------------- 3. GUARIDA DE ONYXIA (40) ----------------
    {"id": 'o_guarida', "post": 2.0, "frases": [
        'Y la tercera es la que muchos estaban esperando. La Guarida de Onyxia, para cuarenta jugadores.',
        'Está en el Marjal Revolcafango, al sur de Theramore. Y Blizzard dice que vuelve como la recuerdas.',
        'Onyxia es la hermana menor de Nefarian. Una dragona del Vuelo Negro que protege a su camada mientras manipula a las razas mortales.',
        '[serious] Pero antes de que te emociones, el detalle que deja a medio grupo afuera: para entrar, cada jugador necesita el Amuleto Pirodraco en sus bolsas.',
        'No hace falta ponérselo, solo llevarlo. Y de paso da quince puntos de resistencia al fuego. Contra Onyxia, eso no sobra.',
        'Ese amuleto no se compra. Se gana con una cadena de misiones larga, que es distinta para la Alianza y para la Horda.',
    ]},
    {"id": 'o_prestor', "frases": [
        'Para entender la cadena, primero un secreto a voces. En la corte de Ventormenta hay una consejera, Lady Katrana Prestor, que tiene al regente Bolvar convencido de todo.',
        'Lady Prestor es Onyxia disfrazada. La hija de Alamuerte, gobernando un reino humano desde la silla de al lado.',
        'Y toda la cadena de la Alianza va de eso: de quitarle el disfraz.',
    ]},
    {"id": 'o_alianza1', "frases": [
        'Alianza. Todo empieza en las Estepas Ardientes, en la Vigilia de Morgan, con Helendis Rivacuerno y su misión: La amenaza de los dragonantes.',
        'Te pide limpiar la zona: quince estirpes negras, diez dragauros negros, cuatro vermintes negros y un draco negro. El Vuelo Negro está demasiado cerca.',
    ]},
    {"id": 'relevo_6', "frases": [
        'La Alianza camina mucho para esta cadena. Que la camine el nuevo. Yo no camino.',
        '[sighs] Claro, Profeta. Tú solo apareces. Bueno, seguimos con la Alianza.',
    ]},
    {"id": 'o_alianza1b', "frases": [
        'Luego viene lo raro: seis misiones de Los verdaderos maestros, que te mandan de ida y vuelta entre el Magistrado Solomon, en Villa del Lago, y Bolvar, en Ventormenta.',
        'Solomon pide ayuda para Crestagrana, que vive bajo asedio. Y en Ventormenta nadie le hace caso. Adivina quién está al lado de Bolvar cuando dice que no.',
        'Exacto: Lady Prestor. En una de las seis tienes que hablar con ella. Y te despacha con toda la calma del mundo.',
        'Al final de las seis, el Mariscal Maxwell te manda con John Andrajoso, que vive en una cueva al norte de las Ruinas de Thaurissan. Él sabe qué pasó con Windsor.',
    ]},
    {"id": 'o_alianza2', "frases": [
        'Después, El mariscal Windsor. Hay que entrar a las Profundidades de Roca Negra y averiguar qué le pasó. Lo encuentras preso, en una celda.',
        'Esperanza perdida, Una nota arrugada y Una brizna de esperanza: en esas tres juntas lo que Windsor necesita.',
        'La nota cae de los enemigos de Roca Negra. Y la información perdida la tienen dos jefes de la mazmorra: el Señor Gólem Argelmach y el general Forjainquina.',
        'Luego, La fuga de la prisión: escoltas a Windsor mientras recupera su equipo y libera a sus amigos.',
        'En Tienes una cita en Ventormenta, el Escudero Rowe te espera en las puertas de la ciudad. Y en La gran farsa escoltas a Windsor hasta el castillo.',
        'Al llegar, Lady Prestor se revela como Onyxia delante de toda la corte, y llama a sus guardias dragonantes. Spoiler de veinte años: a Windsor no le va muy bien.',
        'Un detalle que ahorra dolores: ahí puedes dejar que los guardias de la ciudad peleen, y basta con tocar a los enemigos para que te cuente.',
        'Con eso, El Ojo del Dragón: Haleh, en Cuna del Invierno, al fondo de la cueva de Mazthoril. Una runa al final de la cueva te lleva hasta ella.',
        'Sí, para cerrar la cadena de la Alianza hay que cruzar a Kalimdor.',
    ]},
    {"id": 'relevo_7', "frases": [
        'El final de la cadena de la Alianza se lo dejo a Oliver. Total, ya se coló una vez.',
        'Y me quedo. Nadie me invitó, pero tampoco nadie me ha corrido. Vamos con el final de la cadena.',
    ]},
    {"id": 'o_alianza2b', "post": 2.0, "frases": [
        'Y la última, el Amuleto Pirodraco: necesitas la sangre del General Drakkisath, al fondo de la parte alta de Cumbre de Roca Negra.',
        'Para abrir esa parte, alguien del grupo necesita el Sello de ascensión. Con que lo tenga uno, basta.',
        'Dieciséis misiones, de las Estepas Ardientes a Cuna del Invierno, con dos mazmorras de por medio.',
    ]},
    {"id": 'gracias1', "frases": [
        'Rubén nos escribió que le gusta que aquí nada se toma personal, y que esa actitud el General Nazgrim la llamaría honorable.',
        'Rubén, si a Nazgrim le parece bien, ya tenemos más honor que Lady Prestor en toda la cadena.',
        'Y Héctor ya compró la doble especialización y la montura, va en el nivel cincuenta, y sigue ahorrando para el sesenta. Héctor, guarda algo para las reparaciones: Onyxia también cobra.',
    ]},
    {"id": 'o_horda', "frases": [
        'Horda. Y aquí World of Warcraft Forever trae la única novedad de las dos cadenas: una misión nueva al principio, Sangre y truenos.',
        'Te la da el Señor de la guerra Dientegore, en Kargath, en las Tierras Inhóspitas. Con ella entras a la Fuerza Expedicionaria de Kargath.',
        'Luego, La orden del Señor de la Guerra: en la parte baja de Cumbre de Roca Negra tienen que caer Omokk, Voone y Vermiothalak.',
        'Y hay que recuperar unos documentos importantes de Roca Negra, que aparecen en uno de cuatro lugares al azar. Paciencia.',
        'Después, La sabiduría de Eitrigg, que te lleva a ver a Thrall, en la capital de la Horda. Y Por la Horda, que te pide la cabeza del Jefe de Guerra Rend Puño Negro, en la parte alta de la Cumbre.',
        'Lo que trae el viento es el relato de Thrall. Y El Campeón de la Horda te manda a buscar a Rexxar, que camina por Desolace, entre Sierra Espolón y Feralas.',
        'Con El testimonio de Rexxar vas a ver a Myranda la Fada, en las Tierras de la Peste del Oeste. Y en Ilusiones oculares te pide veinte ojos de dragauro negro.',
    ]},
    {"id": 'relevo_8', "frases": [
        'Y ahora llega la prueba de los cráneos, con cuatro dragones. Profeta, esos son de tu tamaño.',
        'Los dragones me escuchan con respeto. Sus cráneos, todavía más.',
    ]},
    {"id": 'o_hordab', "post": 2.0, "frases": [
        'Con esos ojos, Myranda te prepara un disfraz: el Amuleto de Subversión Dracónica. Y disfrazado vas al Marjal Revolcafango, a ver a Brasaliza, un dragón negro.',
        '[amused] Y aquí viene la mejor parte de la cadena. Para convencer a un dragón negro de que la Horda es digna, tienes que cazar a un campeón de cada uno de los otros vuelos.',
        'La prueba de los cráneos son cuatro misiones. Arúspice, del Vuelo Azul, en Mazthoril. Somnus, del Vuelo Verde, en el Pantano de las Penas.',
        'Chronalis, del Vuelo Bronce, el hijo de Nozdormu, que custodia las Cavernas del Tiempo en Tanaris. Y Axtroz, del Vuelo Rojo, en Grim Batol, en los Humedales.',
        '[short pause] Las cuatro se hacen en el orden que quieras, pero todas piden grupo.',
        'Y cierras con El ascenso, y La sangre de dragón Negro Campeón. El campeón es el mismo Drakkisath, al fondo de la Cumbre. Con su sangre, el amuleto apagado se enciende.',
        'Quince misiones, de las Tierras Inhóspitas a Desolace, a la Peste del Oeste, al Marjal, y a cuatro rincones del mundo. La Horda viaja más.',
    ]},
    {"id": 'burla2', "frases": [
        'Cristian nos preguntó si es tan difícil grabar un audio con voz propia.',
        '[amused] Difícil no es. Difícil es decir Myranda la Fada, Brasaliza y Vermiothalak en la misma frase sin trabarse. Y lo logramos.',
        'Y Vill, desde Suiza, dice que su única crítica es el bot del audio, pero que son de las mejores guías que ha visto.',
        '[deadpan] Vill, el bot leyó tu comentario. Y una sola crítica en todo el video, la cuenta como victoria.',
        '[amused] Jordi dice que las respuestas a los críticos son lo mejor. Jordi, estas tres fueron para ti. Y ahora, adentro de la guarida.',
    ]},
    {"id": 'relevo_9', "frases": [
        'Las fases de Onyxia piden calma. Por eso se las doy al nuevo: así aprende a tenerle miedo a algo.',
        '[deadpan] Muy amable, Profeta. Entremos a la guarida.',
    ]},
    {"id": 'o_fases', "post": 3.6, "frases": [   # pausa: se oye el audio original «Many whelps! Handle it!» (regla de oro 10)
        'Ya con el amuleto, la guarida. En el túnel de entrada hay huevos que se abren si te acercas, y antes de Onyxia, cuatro guardas onyxianos con nova de fuego.',
        'Y Onyxia tiene tres fases. En la primera, del cien al sesenta y cinco por ciento de vida, pelea en el suelo.',
        'Su aliento de llamas quema todo lo que tenga enfrente, y su barrido de cola derriba todo lo que tenga detrás. Si no eres el tanque, ni delante ni detrás.',
        'Y no se le puede provocar. Así que el daño tiene que entrar despacio, o se va contra el que más pega.',
        'Ojo con la cola: un barrido mal parado puede mandar a alguien a la cueva de las crías. Y de ahí, más de una vez, ha salido la banda entera muerta.',
        'En la segunda, del sesenta y cinco al cuarenta, se va al aire. El cuerpo a cuerpo ya no la alcanza, y lanza bolas de fuego al que tenga más amenaza.',
        'Esa bola salpica a los que estén cerca, y le borra la amenaza al que la recibe.',
        'Y la más temida: el aliento profundo. Lo anuncia, y cruza la sala en línea recta. El que esté en el camino, muere.',
        'Es el único cambio que sus creadores han confirmado: lo arreglaron para que Onyxia lo use de forma fiable. Ya no hay suerte que te salve.',
        'Y de las cuevas de los lados salen sus crías: una oleada grande al empezar la fase, y grupos más pequeños después.',
        'Es la fase de uno de los audios más famosos de la historia del juego: el líder de banda gritando muchas crías, encárguense.',
    ]},
    # 3-dic (revisar-master #1/#8): el rugido y la lava quedaban 13 dB bajo la voz → se oyen SOLOS en una pausa tras su frase
    {"id": 'o_fasesb', "pre": 0.3, "post": 1.5, "pausas": {0: 2.6, 1: 1.8}, "frases": [
        'En la tercera, del cuarenta por ciento al final, baja otra vez. Vuelven las habilidades del suelo, y se suma el rugido.',
        'El rugido asusta a toda la banda cada pocos segundos, y avisa con un temblor de pantalla. Y mientras todos corren, el suelo de la cueva escupe lava por las grietas.',
        'Por eso, para Onyxia, la resistencia al fuego importa. Contra su aliento y sus bolas de fuego, cada punto ayuda.',
    ]},
    # ---------------- 4. CÓMO PREPARARTE ----------------
    {"id": 'relevo_10', "frases": [
        'Y para prepararte, que hable el que llegó sin avisar. Oliver, tuyo.',
        'Prepararse es lo mío. Yo hasta ensayé la interrupción del minuto cuatro.',
    ]},
    {"id": 'prep', "frases": [
        'Y ahora, cómo llegar preparado al nueve de diciembre. Cuatro cosas.',
        'Primera, los consumibles. Desde el arreglo del primero de diciembre, la comida, las vendas y las pociones curan un veinticinco por ciento más.',
        'Y las bebidas devuelven un veinticinco por ciento más de maná. O sea: la misma bolsa de pociones que tenías la semana pasada ahora rinde más.',
        'Llénala antes del nueve. Y no solo de pociones: también de comida y de vendas.',
        'Segunda, el aguante. Cada punto por encima de veinte ya da quince de vida, y no diez. Para los tanques, eso es una noticia enorme.',
        'Y el aviso: los enemigos de exteriores pegan un veinte por ciento más, y en las mazmorras de nivel cincuenta en adelante, un diez por ciento más.',
        'Así que el equipo previo a la banda, el que sacas de esas mazmorras, va a costar más de lo que esperabas.',
    ]},
    {"id": 'gracias2', "frases": [
        'Y si esta va a ser tu primera banda, no eres la única persona. Lily empezó en World of Warcraft con Forever, y ve nuestros videos con su esposo, que lleva años jugando.',
        'Lily, el nueve de diciembre te toca enseñarle algo a él: que el Amuleto Pirodraco no se salta.',
        'Y desde Brasil, Zona Interditada y Jornada Casual nos escribieron en portugués que ya se suscribieron. Obrigado a los dos. La resistencia al fuego se dice casi igual en portugués.',
    ]},
    {"id": 'prep2', "frases": [
        'Tercera, el reinicio. Por ahora, Blizzard tiene planeado un reinicio semanal. O sea: una oportunidad por semana en cada banda, con el mismo personaje.',
        'Y la hora de apertura todavía no está publicada. Lo que sí se sabe es que las bandas abren a la vez en todo el mundo.',
        'En Asia, Blizzard ya anuncia el diez de diciembre. Así que en América, lo más probable es que abran la tarde o la noche del nueve.',
    ]},
    {"id": 'relevo_11', "frases": [
        'Y el último punto es el botín. Profeta, cuéntales tú, que a mí me da tristeza no poder prometer nada.',
        'Yo no hago promesas, yo hago anuncios. Y esto es lo que se sabe del botín.',
    ]},
    {"id": 'prep2b', "frases": [
        'Y cuarta, el botín. Blizzard decidió que las estadísticas de los objetos nuevos se vean solo cuando alguien los encuentra.',
        'Cada jefe tiene una probabilidad baja de soltar un objeto codiciado. Y la idea es que sea la comunidad la que descubra qué es lo mejor.',
        'Así que hoy nadie te puede decir qué sueltan estos jefes. El que te lo prometa, se lo está inventando.',
        'Y los tamaños son fijos: diez, veinte y cuarenta. Si son nueve, toca buscar al décimo. Y hay una sola dificultad, la misma para todos.',
        'Sus creadores dicen que apuntan a la dificultad de un encuentro típico de Naxxramas. Y que las peleas no se van a acabar en cuarenta y cinco segundos.',
    ]},
    {"id": 'cierre', "frases": [
        'Y esas son las tres bandas que abren el nueve de diciembre: las Cavernas del Túmulo, la Cima Hyjal y la Guarida de Onyxia.',
        'Lord Solux, desde Cali, pidió salir en el próximo video, y aquí está. Dice que la voz le da un poco de pereza, pero que por el trabajo se aguanta.',
        '[amused] Gracias por aguantar, Lord Solux. Es justo lo que vas a necesitar en la fase dos de Onyxia.',
        'Todos los comentarios se leen. Cuéntame cuál de las tres vas a hacer primero, si ya tienes el amuleto, y quién crees que es Umbrinoth.',
        'Y no olvides la votación de la voz: uno, Remy de ElevenLabs; dos, Oliver, el que se coló en el minuto cuatro; tres, el Profeta.',
        'Vota por el dos. Me colé en el minuto cuatro, y pienso quedarme en todos los que siguen.',
        'Vota por el tres. O no votes. Al final, la voz más grave siempre se queda con la última palabra.',
        'Si este video te ahorra una noche perdida frente a una puerta cerrada, suscríbete y compártelo con tu hermandad.',
        '[mischievously] Y si tu líder de banda todavía cree que Onyxia se hace sin amuleto, ya sabes a quién mandárselo.',
        'Nos vemos en la próxima crónica. Y nos vemos en Azeroth.',
    ]},
]

TRANSICIONES = [("continua", 0.1)] * (len(ESCENAS) - 1)

LYRIA = dict(
    estilo="Epic fantasy orchestral underscore like a classic high-fantasy MMORPG soundtrack, instrumental only, no vocals.",
    escenas={},
    tramos=[   # OST de WoW (musica_wow.py; solo temas ya bajados en audio/wow): se ajusta con la timeline de `tiempo`; cada tramo <= 175 s
        (['intro', 't_donde'], 'Legends of Azeroth'),
        (['t_lore', 'voces', 'humano', 'relevo_1'], 'Feralas'),
        (['intruso', 't_jefes'], 'Cuna del Invierno'),
        (['t_puerta', 'relevo_2', 't_puertab'], 'Humedales'),
        (['overgear'], 'Posada'),
        (['relevo_3', 'h_donde', 'h_lore', 'relevo_4', 'h_jefes'], 'Tierras del Interior'),
        (['burla1', 'h_rey', 'relevo_5', 'h_reyb'], 'Bosque del Ocaso'),
        (['o_guarida', 'o_prestor', 'o_alianza1', 'relevo_6', 'o_alianza1b'], 'Trabalomas'),
        (['o_alianza2', 'relevo_7', 'o_alianza2b'], 'Estepas Ardientes'),
        (['gracias1', 'o_horda'], 'Baldíos'),
        (['relevo_8', 'o_hordab'], 'Tanaris'),
        (['burla2', 'relevo_9', 'o_fases'], 'Garganta de Fuego'),
        (['o_fasesb', 'relevo_10', 'prep', 'gracias2'], 'Mil Agujas'),
        (['prep2', 'relevo_11', 'prep2b'], 'Tuercespina'),
        (['cierre'], 'Legends of Azeroth'),
    ],
    reemplazos={"overgear": dict(archivo=r"medios\_overgear\musica_promo.mp3", desde=0.3, db=0, cruce=1.5)},
)

# --- VOCES: Remy Eleven narra; votación de 3 opciones (el usuario, 2-dic-2026: Microsoft retiró la base de Applio)
PROFETA = "HNSF1CTQmub252yhXROX"   # «el Profeta» (God - Deep, Powerful), plano como en Tamriel/Runa
OLIVER = "jfIS2w2yJi0grJZPyEsk"   # «Oliver» (biblioteca pública: Oliver Silk, británico, grave; el usuario eligió la id 2 el 3-dic; muestra audio/muestras_intruso/u2_oliver.mp3)
HUMANO = "3QkWPKtPhtG7qje5lcqN"   # clon del usuario en la cuenta 4 («el Humano tras el Telón»; las cuentas 1-3 dan voice_not_found y post() pasa a la 4)
VOCES = {"Remy Eleven": VOZ_REMY_ELEVEN, "Remy Applio": "applio", "el Profeta": PROFETA, "Oliver": OLIVER, "el Humano tras el Telón": HUMANO}
LEMAS = {"Remy Eleven": "Opción 1 · ElevenLabs", "Remy Applio": "Opción 2 · voz base mexicana", "el Profeta": "Opción 3",
         "Oliver": "Opción 2 · se coló en el minuto 4", "el Humano tras el Telón": "El que hace este canal"}
_POR_ESCENA = {   # 4 partes por voz, por turnos (el usuario, 2-dic-2026); relevos y votación aparte
    'intro': 'Remy Eleven', 't_donde': 'Remy Eleven', 't_lore': 'Remy Eleven',
    'humano': 'el Humano tras el Telón', 'intruso': 'Oliver',
    't_jefes': 'Oliver', 't_puerta': 'Oliver',
    't_puertab': 'el Profeta', 'overgear': 'el Profeta',
    'h_donde': 'Remy Eleven', 'h_lore': 'Remy Eleven',
    'h_jefes': 'Oliver', 'burla1': 'Oliver', 'h_rey': 'Oliver',
    'h_reyb': 'el Profeta', 'o_guarida': 'el Profeta', 'o_prestor': 'el Profeta', 'o_alianza1': 'el Profeta',
    'o_alianza1b': 'Remy Eleven', 'o_alianza2': 'Remy Eleven',
    'o_alianza2b': 'Oliver', 'gracias1': 'Oliver', 'o_horda': 'Oliver',
    'o_hordab': 'el Profeta', 'burla2': 'el Profeta',
    'o_fases': 'Remy Eleven', 'o_fasesb': 'Remy Eleven',
    'prep': 'Oliver', 'gracias2': 'Oliver', 'prep2': 'Oliver',
    'prep2b': 'el Profeta', 'cierre': 'el Profeta',
}
_POR_FRASE = {"voces_3": "Remy Applio", "voces_4": "el Profeta", "cierre_4": "Remy Eleven", "cierre_5": "Oliver", "cierre_6": "el Profeta", "relevo_1_0": "Remy Eleven", "relevo_1_1": "Remy Applio", "relevo_2_0": "Oliver", "relevo_2_1": "el Profeta", "relevo_3_0": "el Profeta", "relevo_3_1": "Remy Eleven", "relevo_4_0": "Remy Eleven", "relevo_4_1": "Oliver", "relevo_5_0": "Oliver", "relevo_5_1": "el Profeta", "relevo_6_0": "el Profeta", "relevo_6_1": "Remy Eleven", "relevo_7_0": "Remy Eleven", "relevo_7_1": "Oliver", "relevo_8_0": "Oliver", "relevo_8_1": "el Profeta", "relevo_9_0": "el Profeta", "relevo_9_1": "Remy Eleven", "relevo_10_0": "Remy Eleven", "relevo_10_1": "Oliver", "relevo_11_0": "Oliver", "relevo_11_1": "el Profeta"}
NARRA = {f"{_e['id']}_{_i}": _POR_FRASE.get(f"{_e['id']}_{_i}", _POR_ESCENA.get(_e['id'], "Remy Eleven"))
         for _e in ESCENAS for _i in range(len(_e["frases"]))}
VOZ_POR_FRASE = {k: VOCES[v] for k, v in NARRA.items() if v != "Remy Eleven"}
