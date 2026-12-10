# -*- coding: utf-8 -*-
"""GUION de «Los 20 secretos CORTADOS de Black Ops 3 Zombies» (motor SECUENCIA YT, Expediente 141, 9-dic-2026).
Plantilla: videos/cod_zombies_eliminado/ y videos/cod_villanos_zombies/ (misma fórmula; variable H-9dic = alcance: un solo juego).
Investigación: investigacion.md (subagente Opus, 9-dic: documentos internos filtrados vistos en repasos largos, wiki de CoD por su API,
archivos del juego con Whisper, hojas de cuadros). Ángulo (R46): «lo que Treyarch planeó y tú nunca jugaste». Nightmares fuera.
Voz: DAMIÁN de ElevenLabs (BPwS5yO6aXvwg8auqNwS), eleven_v4_turbo, PLANA. Cuenta 4 (las 1-3 sin saldo el 9-dic).
REGLA DE ORO: cada frase nombra algo que SE VE; si la voz nombra un sonido, se OYE («post» = la voz calla y suena la cita).
La voz no cita fuentes (R22): «documentos internos filtrados», nunca «confirmado por Treyarch». Los documentos ajenos se rehacen
como MG propios (hoja de papel con la frase clave), no la hoja ajena a pantalla completa.
Personas reales: ninguna en pantalla ni en audio (la «cita de Blundell» era el narrador de TGR: retirada). Nada de niños ni suicidio; sin símbolos nazis (Der Eisendrache: solo cuadros ✔).
Tramos prohibidos (investigacion.md § E): LEhXKgjxxHo@8:08 · u6-m_hezO3Q desde 12:40 · -3ryJzQ_MMw@6:10 y desde 15:28 ·
NVTylsJHHnw desde 12:29, 9:50 y 11:40 · 2Dr7ipoQMTs@1:25.
"""

TITULO = "Los 20 secretos CORTADOS de Black Ops 3 Zombies"   # 47 caracteres (9-dic; tema 1 de la fórmula del 9-dic)
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="BPwS5yO6aXvwg8auqNwS", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "sigh", "annoy", "frustr"),
           referencia=r"C:\FabricaAnimaciones\canales\voces_prueba\cod_mw4\s0_damian.mp3")
FONETICA = {}
# Nombres alemanes con sonido alemán (se aplica en silencio; no se vuelve a enseñar ni a mencionar)
FONETICA.update({"Kino der Toten": "Kíno der Tóten", "Der Eisendrache": "Der Áisendraje", "Schuster": "Shúster", "Groph": "Grof"})
# Japonés, nórdico y nombres del juego que el modelo en español lee mal
FONETICA.update({"Zetsubou No Shima": "Tsetsubó no Shíma", "Fafnir": "Fáfnir", "Li'l Arnie": "Lil Árni", "Margwa": "Márgua",
                 "Nightmares": "Náitmers", "Blackstone": "Blákston"})
# Umbrales por frase: se fijan tras la primera pasada de `seleccionar` (hyp en voz/eval.json), como en cod_zombies_eliminado
# 9-dic (1.ª pasada, hyp en voz/eval.json revisadas a mano): solo nombres que Whisper escribe distinto (Morgue City, Groff,
# Gorod Krobi, Lil Army, Kino de toten, Der Eisendrage, Tetsubo, pre-alpha, Aaron, H por hache); p09_3 y p01_0 se regeneran
CER_MAX_POR_FRASE = {"intro_b_1": 0.11, "p19_0": 0.05, "p18_0": 0.10, "p18_1": 0.035, "p18_3": 0.035, "p17_1": 0.07, "p17_2": 0.06,
                     "p16_1": 0.03, "p15_3": 0.02, "crit1_0": 0.02, "crit1_1": 0.05, "p14_0": 0.03, "p13_1": 0.01, "p12_2": 0.035,
                     "p12_3": 0.05, "gracias2_0": 0.02, "gracias3_1": 0.02, "p08_1": 0.03, "p06_0": 0.07, "p05_0": 0.035,
                     "p04_0": 0.065, "p03_3": 0.04}
TAIL_MAX_POR_FRASE = {"p13_1": 1.1}   # ElevenLabs: habla hasta el último cuadro (tail 1,0017), sin basura

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    # (izq, arriba, der, abajo): logos TGR!, «#n» de ThatWasAwesome, «Patreons» de KrazyRabb1t, webcam de XRAYZ (se llena tras `medios`)
    recorte_por={   # hojas medios_01-05 revisadas 9-dic (izq, arriba, der, abajo)
        "scene-005": (0, .27, .25, 0), "scene-080": (0, .27, .25, 0), "scene-081": (0, .27, .25, 0),   # «#15»/«#16» arriba a la derecha
        "scene-009": (0, .10, .22, 0),                                   # rótulo «Footlight District Box Locations»
        "scene-018": (0, .10, .10, 0),    # logo DALEK.D (098 se rehízo con Kino de Wii) arriba a la derecha
        "scene-022": (.16, .10, 0, 0),                                   # marca «JIMBOTHY» arriba a la izquierda
        "scene-058": (.12, 0, 0, .10),                                   # firma del canal abajo a la izquierda
        "scene-068": (0, .10, .10, 0),                                   # logo TGR arriba a la derecha
        "scene-069": (.04, .16, .22, 0),                                 # rótulo «Wolf» y barra verde arriba
        "scene-073": (0, .10, .14, 0),                                   # «ON AIR» arriba a la derecha
        "scene-016": (.10, 0, 0, .10),                                   # firma «PTG» abajo a la izquierda (rehecho)
        "scene-057": (0, .06, .06, 0),                                   # contador ajeno arriba a la derecha (rehecho)
        "scene-079": (.04, .14, 0, 0),                                   # rótulo «FOOTLIGHT» arriba a la izquierda (rehecho)
        "scene-092": (0, .09, 0, 0),                                     # banda de redes de Madgaz arriba (rehecho)
        "scene-084": (0, .10, .18, 0),                                   # logo rojo arriba a la derecha
        "scene-086": (.06, .05, .06, .14),                              # mascota del canal abajo al centro (rehecho)
        "scene-056": (0, 0, 0, .16),                                     # subtítulo borroso del youtuber bajo la herramienta
        "scene-027": (0, .12, .15, 0),                                   # cronómetro de speedrun arriba a la derecha
        "scene-064": (0, .08, .10, 0),                                   # cronómetro arriba a la derecha
        "scene-036": (0, .06, .05, 0), "scene-053": (0, .06, .05, 0), "scene-089": (0, .06, .05, 0),   # contador ajeno arriba a la derecha
    },
    yt=dict(sufijo="Black Ops 3 Zombies", min_s=60, max_min=240, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 70
LYRIA = None   # OST oficial de los Zombies de Black Ops 3 (audio/ost/), nunca Lyria

# Pausas con la voz callada (citas a medir con _citas.py; «post» provisional = duración + margen):
#   p17 Dempsey «Good to see you, Mark III.» DMEh_O-T-sU@29:30 · p09 cacareos de los archivos Q2JyUIeT2DI@2:51-3:17 (3-4 s) ·
#   (p03 Blundell RETIRADA 9-dic: _citas.py mostró que -3ryJzQ_MMw@22:19 es el youtuber de TGR contándolo, no Blundell) ·
#   p01 voz apoticón del Siervo «Kormarath akkol…» vFkADNoWASQ@1:31-1:57 (recortar: el youtuber habla antes y después).
# Comentarios (≤ 10 días a la publicación, ninguno usado; `yt repetidos` antes de la voz; ids en ESTADO.md):
#   @rhp664 + @danielzunigazaragoza2382 (gracias, tras p19) · @christianbarrios2276 + @LuisArturoAngulo (contraburla, crit1, min ~5) ·
#   @flexedplace2087 (gracias con dato, tras p12) · @JohnOropeza-ky4ow + @aronchavi9004 (gracias, tras p10) ·
#   @titeritorealg8554 (Nightmares, tras p08) · @emiliosieck6429 + @darkscavenger313 (gracias / broma amable, tras p06) ·
#   @operacionandroid5345 (pregunta abierta, cierre) · «todos se leen» solo en el cierre.
ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[serious] Esta arma está viva. Tiene nombre, y te habla. Y según los documentos internos de Treyarch, también iba a tener pareja.",
        "Si dos jugadores la llevaban, se llamaban con un canto de apareamiento. Y si uno moría, la otra guardaba luto.",
        "No es lo único. Una Caja Misteriosa que te tragaba. Un traje de combate que bajaba del cielo, pieza a pieza. Y una gallina, en el último mapa de la saga.",
    ]},
    {"id": "intro_b", "frases": [
        "Expediente ciento cuarenta y uno. Veinte secretos cortados de los Zombies de Black Ops 3. Documentos de desarrollo filtrados, versiones alfa y archivos del juego. Nada de esto lo jugaste.",
        "Empezamos en Morg City.",
    ]},
    {"id": "p20", "frases": [
        "Número veinte. La caja que te tragaba.",
        "En Shadows of Evil, la Caja Misteriosa iba a ser algo más que una tómbola. En el arte conceptual, la caja se abre como una boca.",
        "Y una nota de desarrollo lo explica: la caja podía comerse al jugador, y mandarlo diez segundos a una dimensión de bolsillo. Después, te escupía.",
        "[deadpan] En el juego final, la caja solo se traga tus novecientos cincuenta puntos. Como siempre.",
    ]},
    {"id": "p19", "frases": [
        "En el diecinueve, un calendario maya en plena Morg City.",
        "Un tablero de piedra con ciento ocho gemas, repartidas en tres categorías de desafíos.",
        "La recompensa: un deslizamiento que mataba de un golpe y soltaba una onda de choque. Y se podía repetir, para ganar daño permanente.",
        "[deadpan] Ciento ocho gemas. Shadows of Evil salió con cero.",
    ]},
    {"id": "gracias1", "frases": [
        "Rhp escribió quince minutos después del último expediente: espero que no piense que soy un acosador. Soy el suscriptor trescientos treinta y seis.",
        "[deadpan] No lo pensábamos, Rhp. Ahora un poco. [short pause] Y Daniel ya se vio todos los videos del canal, desde Matamoros. Daniel, aquí tienes uno más. Sin excusas para dormir.",
    ]},
    {"id": "p18", "frases": [
        "Número dieciocho. Li'l Arnies en frascos.",
        "En el juego final, el Li'l Arnie es una granada: lo lanzas, y su pequeño monstruo hace el resto.",
        "En la nota de desarrollo, primero había que cazarlos, como en el juego de golpear topos, y guardarlos en un frasco de cristal.",
        "Al lanzarlo, el frasco se rompía y el Arnie se escapaba. A la ronda siguiente, a cazarlo otra vez. [deadpan] Una granada con fecha de caducidad.",
    ]},
    {"id": "p17", "post": 3.4, "frases": [
        "En el diecisiete, un reencuentro que nunca pasó.",
        "La Ray Gun Mark Tres, el arma maravilla de Gorod Krovi, iba a volver en Revelations, el último mapa.",
        "No volvió. En Revelations están la Ray Gun y la Mark Dos. Pero Dempsey dejó grabado el saludo, para un arma que nunca iba a encontrar. Escucha.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. Tres dificultades, y ropa por experiencia.",
        "En la pre-alfa, el menú de Zombies tenía tres dificultades: Superviviente, Cazador y Exterminador.",
        "Y trajes para tus personajes, que se desbloqueaban con experiencia. En ese menú, Nero todavía se llamaba Blackstone.",
        "[deadpan] Black Ops 3 salió con una sola dificultad. Las dificultades volvieron en Black Ops 4. Los trajes, no.",
    ]},
    {"id": "p15", "frases": [
        "En el quince, munición que nunca llegó al Pack-a-Punch.",
        "Black Ops 3 salió con cinco municiones especiales: la de fuego, la de rayo, la de fuegos artificiales, la del muro de viento, y la que convierte a un zombi en tu aliado.",
        "En los documentos había más. Disco Inferno, que ponía a bailar a los zombis. Dead Paint. Skymall. Y Honey Business: abejas.",
        "[deadpan] Abejas contra zombis. Lo único que quedó de ellas son unos archivos olvidados.",
    ]},
    {"id": "crit1", "frases": [
        "Christian escribió que los videos del efecto, cito, Manuela, fueron echos por gente que nunca jugó.",
        "[deadpan] Christian, Manuela es la vecina. El efecto se llama Mandela. Y hechos lleva hache. Nosotros jugamos. Tú, al ahorcado.",
        "Y Luis dice que la miniatura del expediente anterior lo engañó, y que ya no va a mirar esa imagen. [deadpan] Luis, la Torre Eiffel de la miniatura salía en el puesto tres. Si te engañó, te fuiste en el cuatro.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. El jardín asesino de Zetsubou No Shima.",
        "En la isla japonesa cultivas plantas con agua. Pero los documentos describen una trampa: tanques de ciento quince líquido, aspersores sobre un jardín y, al activarla, plantas carnívoras gigantes brotando del suelo.",
        "Se comían a los zombis. Y a ti, si te quedabas dentro.",
        "[deadpan] Hoy el invernadero solo da plantas. Mucho más seguro. Mucho más aburrido.",
    ]},
    {"id": "p13", "frases": [
        "En el trece, botas para correr por las paredes.",
        "Der Eisendrache, el castillo. Los documentos hablan de unas botas absorbentes: pisabas un charco de ciento quince, y podías correr por las paredes un rato, como en el multijugador.",
        "Y de caminos de escombros que se elevaban y se armaban solos, para abrir rutas nuevas.",
        "[deadpan] De eso quedó un puente roto, flotando junto al inicio. Míralo bien: es el fantasma de un camino.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. El Pack-a-Punch de Frankenstein.",
        "En el castillo, el Pack-a-Punch se arma con los pilones de la tormenta. El plan original: juntar cinco piezas, una de ellas dentro del tranvía, subir en elevador al tejado, y que un rayo despertara la máquina.",
        "Y el villano de ese castillo no iba a ser Groph. Iba a ser otro doctor: Schuster.",
        "[deadpan] Groph se quedó con el papel. Y Schuster, ni con la radio.",
    ]},
    {"id": "gracias2", "frases": [
        "Flex añade que el cuarto pack de World at War no era solo París: el teatro acabó siendo Kino der Toten. [deadpan] Coincidimos, Flex: tres mapas, un teatro, una costa y París. Y hoy, otra vez, el teatro tiene un secreto.",
    ]},
    {"id": "p11", "frases": [
        "En el once, una dimensión paralela en Revelations.",
        "Salas duplicadas. Lo que hacía un jugador en una, el otro lo veía como un fantasma. Y allí, los zombis iban diez rondas por delante.",
        "Los Apoticones del cielo también iban a tener macho y hembra. A la hembra la derribabas con un arpón, armado con piezas de cuatro islas, y luego cruzabas por su cuerda, como en una tirolesa.",
        "[deadpan] En el juego final, los Apoticones solo pasan volando. Y no son los únicos de esta lista que iban a tener género.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. Una trampa de crías de dragón.",
        "En Gorod Krovi, en Stalingrado, los dragones son de verdad. Y los documentos tenían una trampa: un faro que atraía a un enjambre de crías, que despedazaban todo a su paso, como pirañas.",
        "El fuego del dragón también iba a ser un recurso: munición de magma.",
        "[deadpan] Las crías nunca nacieron. El dragón se quedó hijo único.",
    ]},
    {"id": "gracias3", "frases": [
        "John dice que estos videos le recuerdan su infancia con los Zombies, y que son tremendas ediciones para un canal en desarrollo. Y Aron, que tarde o temprano se harán populares.",
        "[deadpan] Aron, anotamos la profecía. Si se cumple, sales en el video del millón. Si no, en el de los mil.",
    ]},
    {"id": "p09", "post": 4.0, "frases": [
        "En el nueve, la gallina de Revelations.",
        "En los archivos del último mapa hay un icono de una gallina, y una veintena de sonidos suyos: cacareos y aleteos.",
        "Iba a ser un cebo, como el de la araña de Zetsubou No Shima, mezclado con la gallina de Dead Ops Arcade. En el gallinero del mapa hay dos huevos que solo se ven a través del portal de Kino.",
        "Y así cacareaba la gallina de los archivos.",
    ]},
    {"id": "p08", "frases": [
        "Número ocho. El escudo equivocado.",
        "En un tráiler y en las primeras partidas de Revelations aparecía el Escudo Cohete, el de Der Eisendrache.",
        "En el juego final lo cambiaron por el Guard of Fafnir, el escudo de Gorod Krovi.",
        "[deadpan] Un mapa hecho con trozos de otros mapas. Y aun así, cambiaron el trozo.",
    ]},
    {"id": "p08b", "frases": [
        "Titerito recuerda una campaña de zombis en Black Ops 3, que empieza con un helicóptero. Existe: se llama Nightmares, y salió en el juego.",
        "[deadpan] Por eso no está en esta lista, Titerito. Aquí solo entra lo que nunca jugaste.",
    ]},
    {"id": "p07", "frases": [
        "En el siete, arañas que caían de los árboles.",
        "En Zetsubou No Shima, las arañas salen de agujeros. En los documentos, bajaban por su hilo desde las copas de los árboles y los tejados.",
        "Podían envolverte en un capullo. Y había huevos, y una araña madre con la marca de la viuda negra, rodeada de sus crías.",
        "[deadpan] Si odias las arañas de esta isla, dale las gracias a quien recortó esto.",
    ]},
    {"id": "p06", "frases": [
        "Número seis. Los arcos de Der Eisendrache, en Revelations.",
        "Revelations recicla trozos de todos los mapas. Y en él está el soporte de los arcos del castillo. De adorno: no hace nada.",
        "Según los documentos, los cuatro arcos elementales iban a volver, ganados en peleas contra minijefes, y usados contra el Hombre Sombra.",
        "[deadpan] Se quedó el soporte. Los arcos se perdieron en el viaje.",
    ]},
    {"id": "gracias4", "frases": [
        "Emilio, nuevo en el canal, discrepa con los villanos: en Black Ops 2 la culpa no es solo de Maxis, Richtofen también la tiene. [deadpan] Emilio, en los Zombies nadie es inocente.",
        "Y Dark asegura que todo buen zombero sabe que Cold War, Black Ops 6 y Black Ops 7 nunca debieron existir. [deadpan] Tranquilo, Dark. Hoy es Black Ops 3: estás en zona segura.",
    ]},
    {"id": "p05", "frases": [
        "En el cinco, el teatro de Kino der Toten, pero a oscuras.",
        "En Revelations se iba a entrar por una grieta a una versión en sombras del teatro: la Arena Oscura.",
        "Un jugador hacía desafíos de runas, de luz, fuego, electricidad, arma, sombra y sangre, mientras los demás lo ayudaban desde el mundo real. Si tardaba, la arena se volvía mortal.",
        "[deadpan] Algo de su arte y sus efectos acabó en la pelea final. El resto, a oscuras.",
    ]},
    {"id": "p04", "frases": [
        "Número cuatro. Morg City por los tejados.",
        "En las maquetas, la ciudad de Shadows of Evil era más grande: tejados por donde caminar en dos barrios, canales jugables junto al inicio, y tres túneles de metro hasta el andén del Pack-a-Punch.",
        "Una nota de desarrollo lo deja claro: esta sección está cortada; el jugador entrará por una puerta de portal oculto.",
        "[deadpan] Y quedó una pista: hay paredes invisibles justo donde la versión alfa tenía barreras de madera.",
    ]},
    {"id": "p03", "frases": [
        "En el tres, el Hombre Sombra gigante.",
        "En Revelations, al Hombre Sombra lo vences en una pelea corta. En los documentos de la gran pascua, eso era solo la primera fase.",
        "Después surgía una versión gigante junto a una isla, saltando de isla en isla, lanzando lluvias de cohetes que tenías que desviar contra él, y soltando minijefes en cadena.",
        "La recompensa iba a ser un súper Pack-a-Punch del doctor Monty. [deadpan] Nada de eso salió. El final de toda la saga se quedó en la primera fase.",
    ]},
    {"id": "p02", "frases": [
        "Número dos. Un traje de poder, en Stalingrado.",
        "En Gorod Krovi, los mechs rusos son enemigos. En los documentos, el mech eras tú.",
        "Juntabas el casco, el peto, un cañón de rayos y un lanzamisiles. Te ponías en una estación, flotabas, y las piezas bajaban del cielo a armarse sobre ti, como la armadura de un superhéroe de cómic.",
        "Funcionaba con diésel, tenía mejoras como un puñetazo cohete y un gancho, y era obligatorio para vencer al dragón. [deadpan] Lo recortaron. Y te dejaron enfrente al que sí lo lleva puesto.",
    ]},
    {"id": "p01", "post": 6.0, "frases": [
        "Y el número uno. El arma que se enamoraba.",
        "El Siervo Apoticón, el arma maravilla de Shadows of Evil, es una criatura viva. En cada partida tiene un nombre distinto, y habla en su propio idioma. Así.",
    ]},
    {"id": "p01b", "frases": [
        "En los documentos iba mucho más lejos. Tenía género: dos, y un tercero, de atracción. Si dos jugadores la llevaban, se llamaban con un canto de apareamiento, y combinaban sus ataques.",
        "Y si moría el otro portador, guardaba luto.",
        "La mejora era colgarla en un capullo, y darle el corazón de un Margwa. Y ese corazón está en el juego: al final de la pascua aparece un corazón de Margwa muerto. Que no sirve para nada.",
        "[deadpan] Lleva ahí desde dos mil quince. Ahora ya sabes para quién era.",
    ]},
    {"id": "cierre", "post": 1.5, "frases": [
        "Expediente cerrado. Veinte cosas que Black Ops 3 planeó, y que nunca te dejó jugar.",
        "Y una pregunta. Operación Android dice que oyó a Samantha anunciar la Fire Sale en el Kino de Wii, jugando en un emulador. No encontramos ningún registro. Si alguien tiene el clip de la Wii, que lo mande.",
        "Todos los comentarios se leen, y los mejores salen en el siguiente expediente. Y en el canal tienes las veinte cosas eliminadas de los Zombies. Suscríbete. [short pause] Retírate, soldado.",
    ]},
]
