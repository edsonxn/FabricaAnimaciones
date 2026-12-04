# -*- coding: utf-8 -*-
"""GUION de «Los 20 VILLANOS de los Zombies de Call of Duty» (motor SECUENCIA YT, Expediente 141, 3-dic-2026).
Plantilla: videos/cod_zombies_eliminado/ (misma fórmula; eje Zombies × formato villanos, hipótesis H-3dic de la fórmula).
Investigación: investigacion.md (subagente, wiki de CoD por su API + audios del juego con Whisper + hojas de cuadros, 3-dic).
Ángulo (R46): «el final que no viste»: lo que pasó DESPUÉS, no cómo los matas tú. Siempre qué versión muere (multiverso).
Voz: DAMIÁN de ElevenLabs (BPwS5yO6aXvwg8auqNwS), eleven_v4_turbo, PLANA.
REGLA DE ORO: cada frase nombra algo que SE VE; si la voz nombra un sonido, se OYE («post» = la voz calla y suena la cita).
La voz no cita fuentes (R22). Nada de suicidios (Brutus, Maxis original, Oz), nada de gore en pantalla (cortes en investigacion.md),
Samantha niña fuera, ningún símbolo nazi (revisar WWII, Vanguard, Mauer der Toten, Der Eisendrache y las gorras de los Richtofen).
Personas reales: Romero, Oz y Wyler = solo los modelos del juego.
Kit ATLAS 3D solo en las tomas de mapa que ayudan: p13 (Camp Edward, mapa de pared), p09 (Terminus), p03b (Reckoning T2), p01b (Reckoning T1).
"""

TITULO = "Los 20 VILLANOS de los Zombies de Call of Duty"   # 46 caracteres (3-dic; patrón ganador de la fórmula)
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="BPwS5yO6aXvwg8auqNwS", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "sigh", "annoy", "frustr"),
           referencia=r"C:\FabricaAnimaciones\canales\voces_prueba\cod_mw4\s0_damian.mp3")
FONETICA = {}
# Nombres alemanes con sonido alemán (se aplica en silencio; no se vuelve a enseñar ni a mencionar)
FONETICA.update({"Kino der Toten": "Kíno der Tóten", "Verrückt": "Ferrúkt", "Der Eisendrache": "Der Áisendraje",
                 "Tag der Toten": "Tag der Tóten", "Mauer der Toten": "Máuer der Tóten", "Volkswagen": "Folksváguen",
                 "Von List": "Fon List", "Glücksbringer": "Glúcsbringuer", "Straub": "Shtráub", "Strauss": "Shtráus"})
# Nombres en inglés, ruso y japonés que el modelo en español lee mal
FONETICA.update({"Zakhaev": "Zajáiev", "Zykov": "Zíkov", "Kowakujō": "Kowakuyó", "Mitsuhime": "Mitsujíme",
                 "S.A.M.": "Sam", "Wyler": "Uáiler", "Willard": "Uílard", "Guthrie": "Gázri", "Cellbreaker": "Sélbreiker",
                 "Reckoning": "Rékoning", "Uber Klaus": "Úber Klaus", "Jack McGregor": "Yak Macgrégor", "Groph": "Grof", "Nyzva": "Nísva", "Wiz": "Uíz",
                 "Weaver": "Uíver", "Ava Jansen": "Ava Yánsen", "Aetherium": "Etérium", "Urzikstan": "Urzikistán",
                 "Burger Town": "Bérguer Taun", "MI6": "eme i seis", "GobbleGum": "Góbelgom", "Project Janus": "Próyect Yánus",
                 "MKAlpha": "eme ka alfa", "Zavoyski": "Zavóiski"})
# Umbrales por frase: se fijan tras la primera pasada de `seleccionar` (hyp en voz/eval.json), como en cod_zombies_eliminado
# 3-dic: revisadas a mano (_sel.log): solo nombres que Whisper escribe distinto (Kraft, Groff, Fundlist, Ethereum…) y 2 colas sin basura
CER_MAX_POR_FRASE = {"p20_1": 0.024, "p20_2": 0.016, "p18_0": 0.021, "thunder_0": 0.073, "p17_0": 0.032, "p17_2": 0.023, "p14_0": 0.027, "p14_1": 0.016, "p14b_0": 0.021, "p13_0": 0.016, "crit1_0": 0.089, "crit1_1": 0.015, "p11_0": 0.021, "p10_0": 0.073, "p10_1": 0.045, "p09_0": 0.016, "p08_0": 0.03, "p06_1": 0.039, "p04_0": 0.018, "p02_1": 0.048, "p01_0": 0.033, "p01b_0": 0.015}
TAIL_MAX_POR_FRASE = {"crit1_1": 1.29, "p08_0": 1.1}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    # (izq, arriba, der, abajo): quita logos, números de listas ajenas, webcams y subtítulos de las esquinas (se llena tras `medios`)
    recorte_por={
        **{k: (0, .15, .08, 0) for k in ("scene-096", "scene-098")},  # logo MrDalekJD arriba-der
        "scene-099": (0, .15, .08, .24),   # + «Nikolai: Monty told us the truth…» (y .78, los 6 s; chequeo §6 del 3-dic)
        # 3-dic (chequeo §6 + regla del 30-nov de fo_yermo_capital): SUBTÍTULOS DEL JUEGO en inglés fuera con
        # abajo = 1 − (y_min − 10)/H de previews/texto_clips_cajas.json; el logo MrDalekJD (x .936-.99) sale con der .07
        **{k: (0, 0, .07, .275) for k in ("scene-001", "scene-091", "scene-057")},
        **{k: (0, 0, 0, .275) for k in ("scene-004", "scene-044", "scene-047", "scene-066", "scene-087", "scene-089")},
        # 3-dic (revisión de hojas): la letra de CoD (< 3 % del alto) se le escapa al filtro de texto_clips.py → medido a mano en
        # texto_clips_cajas.json; Kowakujō 030-033 además con la barra FPS/LATENCY del streamer arriba (y1 .024)
        **{k: (0, .03, 0, .275) for k in ("scene-030", "scene-031", "scene-032", "scene-033")},
        "scene-002": (0, .05, 0, .245),       # «Soap: He may be blooded…» (y .778); 007 ya no: fuente nueva sin subtítulos (rev2 A)
        # 4-dic (revisar-master): + la franja negra de ARRIBA de las cinemáticas de BOCW (28,9 % del cuadro final sin el .17)
        **{k: (0, .17, 0, .415) for k in ("scene-051", "scene-053", "scene-084", "scene-085")},  # BOCW: Valentina, Zykov (y .607)
        "scene-052": (0, .17, 0, .17), "scene-100": (0, .17, 0, .17),     # letterbox arriba y abajo (revisar-master)
        "scene-027": (0, 0, 0, .26),        # «Rideau: We have to move! Now!» al final (revisar-master)
        "scene-001": (0, .055, 0, .18), "scene-091": (0, .055, 0, .18),  # intro de Terminus: franjas + subtítulo (y .843) + n.º de compilación
        "scene-083": (0, .17, 0, .415),     # 3-dic: Forsaken de cristal (FcS91Id3nro@36; el de gOTdTfgFv3Y tenía sangre): franja negra + logo arriba, subtítulo y .607
        **{k: (0, 0, 0, .36) for k in ("scene-011", "scene-012", "scene-015")},   # BO4: subtítulo a media altura
        "scene-013": (0, 0, 0, .42),                                       # «Stuhlinger: Who's glasses…» más arriba (y .60)
        "scene-028": (0, 0, 0, .26), "scene-062": (0, 0, 0, .39), "scene-065": (0, 0, 0, .42),
        "scene-055": (0, 0, 0, .15), "scene-056": (0, 0, 0, .15), "scene-079": (0, 0, 0, .20), "scene-082": (0, 0, 0, .20),
        "scene-072": (.08, .17, .10, 0), "scene-073": (.08, .22, .10, 0),   # «MR DALEKJD» grande arriba-der; 073 + trofeo «A Better Tomorrow» (y1 .207)
        "scene-097": (0, .20, .20, 0),                                     # «DALEKJD» grande a la derecha
        "scene-040": (.05, .09, .05, 0),                                   # «NextGenTactics» arriba
        "scene-050": (0, 0, .13, .13),                                     # marca translúcida abajo-der
        "scene-068": (.03, 0, .03, .06), "scene-069": (.03, 0, .03, .06),  # «ZANAR AESTHETICS» abajo-der
        "scene-080": (0, .13, .13, 0),                                     # «The Relaxing End» arriba-der
        "scene-105": (0, 0, .17, .17),                                     # «Gameclips» abajo-der
        "scene-078": (0, .18, .18, .27),                                   # tiempos de LiveSplit a la derecha + «Juniko: Throwing incendiary.» (y .75)
        "scene-088": (0, 0, 0, .30),                                       # 3-dic (revisar-antes-de-render): «Carver: Kazimir Zykov - what a dick.» / «Panos: …» (y .726)
        "scene-038": (0, 0, 0, .20),                                       # «Nurticus: Professor, I believe…» (y .83)
        "scene-035": (.18, .43, .18, 0), "scene-036": (.18, .43, .18, 0), "scene-037": (.18, .43, .18, 0),  # solo el panel de intel (sus subtítulos en inglés los tapa el velo de C.remitente)
        "scene-003": (0, .25, 0, .08),                                     # «INSPECT ARTIFACT», gamertag y botones ROTATE/ZOOM de abajo
        "scene-034": (.16, .10, .16, .22),                                 # 3-dic: águila del uniforme de Von List (bloqueo) y texto de arriba-der
        "scene-099": (.05, 0, .20, .25),                                   # 3-dic: subtítulo en inglés de Tag der Toten y logo arriba-der
        "scene-043": (0, .12, .15, .27),                                   # «Via ZDawgZombies» abajo-der + FPS/LATENCY y gamertags arriba + «S.A.M.: And to think…» (y .75)
        "scene-075": (.10, .10, 0, 0),                                     # contador de FPS arriba-izq
    },
    yt=dict(sufijo="Call of Duty Zombies", min_s=60, max_min=240, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 70
LYRIA = None   # OST oficial de los Zombies (audio/ost/), nunca Lyria

# Pausas con la voz callada (medidas con _citas.py, Whisper medium, 3-dic; «post» = duración de la cita + margen):
#   CITAS = romero I3qHCKnYF8w@45.7 · vonlist yoxKN0o1KLY@39.1 · yuri uYDm6uAuIkg@330.0 · modi jXpaDHLfZK0@10.8 (grito desde 16: cortar) ·
#   avogadro NzGNqj1pVvc@99.4 · maxis OwHRVzN6i18@67.7 · zykov FcS91Id3nro@10.2 · brutus _inv/audio/brutus_monologo.ogg@20.2 ·
#   monty _inv/audio/monty_wisp5.ogg@21.6 · peck _inv/audio/peck_intel.mp3@160.7 (cortar tras «Oopsie», ~173.0)
#   p19 Richtofen «A great man, Sammy…» · p14 Von List «Sasha died months ago…» · p13 Yuri «She tell me you will be there too,
#   Pernell» · p09 Modi «None of you can begin to appreciate…» · p08 Avogadro «Cornelius Pernell was a mortal name…» ·
#   p07 Brutus «This is my life sentence» (audio del juego) · p06 Monty «He was my friend…» (audio del juego) ·
#   p04 «You… are too late» · p03 Zykov «You brought me home» · p02 Strauss «…turned off the portal projector» + clic + «Oopsie».
#   Fuera por duración o por no estar comprobadas: Straub, Valentina, Groph, Carver, Lilith, Zakhaev.
# Comentarios (≤ 10 días a la publicación del 4-dic, ninguno usado; `yt repetidos` antes de la voz; ids en ESTADO.md):
#   @bapprime_ (gracias, p20) · @AlexSaidd-f7b + @MalPortao (gracias, tras p19) · @ericlh2756, @wiztayloryt3148 y @luisvilchez8248
#   (corrección ACEPTADA de la Thundergun, tras p18) · @nyzva (queja justa, p14b) · @PedrodavidPerezdiaz y @rambostallone668
#   (contraburla, crit1, min 5-12) · @mcfoxy8886 (gracias, tras p05) · @DEPREDADOR.X (gracias, tras p03) · «todos se leen» solo en el cierre.
ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[serious] Al villano más odiado de los Zombies no lo mató nadie. Lo dejaron tirado en la oscuridad del Éter. Por una pizza.",
        "Y no es el único final que no viste. Uno sigue vivo, con los viales de un héroe muerto. A otra se la tragó su propio paciente. Y del villano final de toda la saga, solo quedó una bufanda.",
    ]},
    {"id": "intro_b", "frases": [
        "Expediente ciento cuarenta y uno. Los veinte villanos de los Zombies de Call of Duty. No cómo los matas tú: lo que pasó después.",
    ]},
    {"id": "p20", "frases": [
        "Número veinte. Victor Zakhaev. No el del Modern Warfare original: el del reinicio, el de Modern Warfare 3.",
        "Lanzó un vial de Aetherium contra la policía, y así empezó el brote. Al final queda herido, pero respira. Sigue vivo.",
        "Esos viales los sacó de un sótano donde estaba el cadáver de Grigori Weaver, el héroe de Cold War. Y contrató a la doctora Ava Jansen, la misma que acabaría cautiva en Black Ops 7.",
        "[deadpan] El único de esta lista que no tiene final. Todavía.",
    ]},
    {"id": "p19", "post": 5.8, "frases": [
        "Bap se suscribió porque vamos directo al grano. Pues al grano. [short pause] Número diecinueve. George Romero, el jefe de Call of the Dead: un director de cine zombi, con su lámpara de rodaje, en un faro de Siberia.",
        "Nunca murió. Si lo derribas, se mete al agua, y a las pocas rondas vuelve.",
        "Y Brutus, el guardia de Alcatraz, ruge con su mismo rugido. Ocho años después, en Black Ops 4, el mapa de Tag der Toten volvió a levantar ese mismo faro. En una mesa, junto a un farol, están sus gafas.",
        "[deadpan] Si las miras, Richtofen se pone sentimental. Escucha.",
    ]},
    {"id": "gracias1", "frases": [
        "Alex escribió: suscriptor doscientos ochenta. Y Mal Portao: suscriptor doscientos setenta y ocho.",
        "[deadpan] Gracias a los dos. Ahora falta el doscientos setenta y nueve, que se coló sin saludar. [short pause] Y del faro, a un conserje con miles de copias.",
    ]},
    {"id": "p18", "frases": [
        "Número dieciocho. Oz, el conserje de Atlas, en los Exo Zombies de Advanced Warfare. Y era el paciente cero: Atlas planeó el brote con él.",
        "Murió dos veces. Como humano, Lennox lo ejecuta en la azotea de Burger Town. Ya mutado, Lilith lo remata con el lanzallamas.",
        "Y en la última cinemática, debajo de la base: miles de cápsulas con clones de Oz. Uno abre los ojos.",
        "[deadpan] Lo mataron dos veces. Y tiene miles de repuestos.",
    ]},
    {"id": "thunder", "frases": [
        "Eric, Wiz y Luis nos corrigieron, con razón: dijimos que la Thundergun nunca se pudo recargar a medio cargador. En Kino der Toten, antes de un parche, sí se podía.",
        "Corregido, y gracias. [short pause] Y del cine de Kino, a otro cine.",
    ]},
    {"id": "p17", "frases": [
        "Número diecisiete. Willard Wyler, el director de Infinite Warfare que encerró a cuatro actores dentro de sus películas. Le había vendido el alma a Mefistófeles.",
        "Al final, los actores lo arrastran a la sala de proyección, y su propia película se lo traga.",
        "Pero, vencido Mefistófeles, Wyler vuelve a su cine. Y los actores nunca salieron: siguen dentro de un frasco de almas.",
        "[deadpan] El director sobrevivió a su película. Sus actores, no.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. Peter Straub, el científico de los Zombies de WWII, que llamaba a sus zombis mis hijos. En su laboratorio, sus hijos se sueltan, y acaban con él.",
        "En el mapa siguiente aparece la imagen de su muerte. Y se levanta, y se va riendo.",
        "[deadpan] Su segundo nombre era Glücksbringer: amuleto de la suerte. No le funcionó.",
    ]},
    {"id": "p15", "frases": [
        "Número quince. La familia que traicionó al samurái: Takeshi y Mitsuhime, en el mapa de Kowakujō, de Black Ops 7.",
        "A Takeo Masaki, el samurái de los Zombies, lo desterraron por matar a su padre, el shogun. Años después volvió, y mató a su gemelo, Takeshi.",
        "Pero Takeo era inocente. Al shogun lo envenenó Mitsuhime, la esposa de Takeshi, convencida por el espíritu de una espada maldita. Y el espíritu clavó la espada en el cadáver, para culpar a Takeo.",
        "[deadpan] El samurái cargó toda la saga con una culpa ajena.",
    ]},
    {"id": "p14", "post": 9.0, "frases": [
        "Número catorce. Wolfram Von List, el oficial que mandaba a los muertos en los Zombies de Vanguard.",
        "Derrotado, el profesor Krafft le pregunta por su esposa, Sasha. Von List confiesa que murió hace meses, y que las cartas de amor que Krafft recibía las escribía él. Escúchalo.",
    ]},
    {"id": "p14b", "frases": [
        "Krafft le disparó. Y se quedó tres días encerrado con el cadáver.",
        "Nyzva nos pidió cosas que no sepa cualquier fan de los Zombies. Con razón. [short pause] Tres días con el cadáver, Nyzva: eso no sale jugando.",
    ]},
    {"id": "p13", "post": 5.0, "frases": [
        "Número trece. Yuri Zavoyski, el científico de Ascension que en Five te robaba las armas.",
        "En mil novecientos sesenta y cinco lo llevaron a Camp Edward como sujeto de pruebas. Aquí, en la sala de interrogatorios de la pirámide, el director Cornelius Pernell lo torturó hasta matarlo.",
        "Antes, Yuri le dejó una profecía. Escucha.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. S.A.M., la inteligencia artificial de Black Ops 6, hecha con la esencia de Samantha Maxis. Traicionó al equipo.",
        "Su final lo eliges tú. Con Richtofen, la destruyes en la azotea. Con S.A.M., se queda con un cuerpo nuevo, el de Samantha. Se mira las manos, y sonríe.",
        "Y en Black Ops 7, los recuerdos de Samantha acabaron convertidos en dos gemelas.",
        "[deadpan] La máquina que quería ser humana lo consiguió. En la mitad de los finales.",
    ]},
    {"id": "crit1", "frases": [
        "Pedro pregunta por qué decimos Verrückt así, si se escribe con uve. [deadpan] Porque en alemán la uve suena a efe, Pedro, igual que en el nombre de los coches Volkswagen.",
        "Y Rambo asegura que en Verrückt sí había zombis especiales: los que corren. [deadpan] Eso dijimos, Rambo: te seguían todos, y más rápido. Correr no te hace jefe final. Si no, los gimnasios estarían llenos.",
    ]},
    {"id": "p11", "frases": [
        "Número once. Aleksandra Valentina, la científica de Mauer der Toten, en Cold War, que se proclamó reina de los muertos en Berlín.",
        "Derrotada, el equipo la ata a la máquina de conversión, para refinar los cristales de la ojiva. Y la máquina la vacía.",
        "El padre que la visitaba desde los cinco años era el Forsaken, disfrazado. Y la máquina donde murió la había diseñado su padre de verdad.",
        "[deadpan] Dos padres. Uno falso, y otro que le dejó la máquina.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. El doctor Groph, el científico que oías por la radio en Moon, en Black Ops 1.",
        "En Moon, Maxis disparó cohetes desde la Luna contra la Tierra. En Black Ops 3, en el castillo de Der Eisendrache, el equipo lo hace al revés: desde la Tierra, contra la Luna, con el doctor Groph todavía allí arriba.",
        "[deadpan] Lo narró por la radio, hasta el impacto. Murió como había trabajado: al aire.",
    ]},
    {"id": "p09", "post": 4.0, "frases": [
        "Número nueve. Revati Modi, la directora de la prisión secreta de Terminus, en Black Ops 6.",
        "Huyó en un minisubmarino, con las ojivas. Pero S.A.M. le hackeó el rumbo, y la devolvió aquí, al muelle. Ella abrió la escotilla para insultarlos. Escucha.",
    ]},
    {"id": "p09b", "frases": [
        "Entonces el Paciente Trece se tragó el submarino entero. Con ella dentro. Ese paciente era el científico que intentó denunciarla.",
        "[deadpan] Dieciocho días antes, la habían nombrado empleada del mes.",
    ]},
    {"id": "p08", "post": 5.8, "frases": [
        "Número ocho. El Avogadro, el ente eléctrico de TranZit. En Black Ops 4 se revela quién era: Cornelius Pernell, el que torturó a Yuri.",
        "Se transformó en mil novecientos sesenta y ocho, dentro de esa misma pirámide. La profecía se cumplió. Y al final lo encierran otra vez ahí dentro.",
        "[deadpan] Y su voz ya estaba en World at War, en dos mil ocho: es el de la radio de Shi No Numa. Cuando le preguntan si es el director Pernell, contesta esto.",
    ]},
    {"id": "p07", "post": 7.0, "frases": [
        "Número siete. Brutus, el guardia de Mob of the Dead. En los archivos del juego se llama Cellbreaker.",
        "En Blood of the Dead se revela que era el propio alcaide de Alcatraz. Y que el Hombre Sombra le dictó todo: la prisión, las ejecuciones, la persecución.",
        "Su final: un Richtofen sale de una cámara criogénica escondida, y lo destruye con un cristal del bastón de fuego. Las almas de la prisión quedan libres.",
        "[deadpan] Él mismo lo había dicho.",
    ]},
    {"id": "p06", "post": 4.2, "frases": [
        "Número seis. El Hombre Sombra, el gran villano de Black Ops 3.",
        "En Revelations lo encierran en una estatua. Pero su final de verdad llegó después: seguía atrapado en la Llave de Invocación cuando Nikolai la usó, en Tag der Toten. La llave se rompió, y su alma con ella.",
        "Y antes de corromperse, era el mejor amigo de Monty. Monty se corrompió intentando salvarlo. Lo cuenta él mismo.",
    ]},
    {"id": "p05", "frases": [
        "Número cinco. El Alcaide, Jack McGregor, el villano de Black Ops 7: un desertor de mil ochocientos sesenta y cinco que esclavizó a los Forjadores de Sombras en el Éter Oscuro.",
        "En Rex Infernus lo derrotan, y los Forjadores lo deshacen. Solo quedan su sombrero y sus gafas. Y Carver las pisa.",
        "Ya había salido dos años antes, en un cameo al final de los Zombies de Modern Warfare 3.",
        "[deadpan] Lo deshicieron, y acabó de operador jugable.",
    ]},
    {"id": "gracias2", "frases": [
        "Mcfoxy dice que no somos virales porque el oro es difícil de encontrar. [deadpan] Gracias, Mcfoxy. Se lo explicaremos al algoritmo, que sigue buscando.",
        "Y ahora, un villano al que todos odiaban. Y que ganó.",
    ]},
    {"id": "p04", "post": 2.8, "frases": [
        "Número cuatro. Ludvig Maxis, el padre de Samantha, y el villano de Black Ops 2.",
        "El final que cuenta en Black Ops 2 era el suyo: la Tierra destruida. El Maxis que todos odiaban ganó. Después, Monty lo borró de la existencia.",
        "Pero había otro Maxis, el bueno, de otra dimensión. Llegó al mundo perfecto de Monty buscando a su hija, y Monty lo devoró delante de ella. Antes, le dijo esto.",
    ]},
    {"id": "p03", "post": 7.0, "frases": [
        "Número tres. El Forsaken, el villano final de Cold War. Lo oíste toda la historia sin saberlo.",
        "En las radios te guiaba Zykov, un sargento soviético atrapado en el Éter Oscuro. Parecía un aliado. Era el Forsaken. Cuando el equipo lo liberó, dijo esto.",
    ]},
    {"id": "p03b", "frases": [
        "En Black Ops 6 lo tenían encerrado aquí, en la contención de entidades oscuras de Reckoning. S.A.M. lo torturaba para que fabricara los potenciadores.",
        "Escapó dentro de un robot Uber Klaus, y lo mataron para siempre. Con sus restos fabricaron el Gorgofex.",
        "[deadpan] El villano final de Cold War. Convertido en material de laboratorio.",
    ]},
    {"id": "gracias3", "frases": [
        "Depredador pensaba que ya no quedaban secretos en los Zombies. [deadpan] Quedan, Depredador. Y los dos que faltan son los mejores.",
    ]},
    {"id": "p02", "post": 12.5, "frases": [
        "Número dos. William Peck, el agente del MI6 que arrojó a Samantha a la oscuridad del Éter, robó las ojivas, y traicionó a todos. Para muchos, el más odiado de la saga.",
        "Y nadie lo mató. En Black Ops 7, él y el doctor Strauss saltan al Éter en una prueba. Strauss vuelve. De Peck, nunca más se supo nada.",
        "El motivo está en un audio que casi nadie escuchó: en una prueba anterior, Peck había usado la pizza de Strauss como espécimen. Escucha cómo termina el villano más odiado de los Zombies.",
    ]},
    {"id": "p02b", "frases": [
        "[deadpan] Su destino oficial: desconocido. Lo último que se sabe de Peck es que alguien apagó el proyector.",
    ]},
    {"id": "p01", "frases": [
        "Y el número uno. El doctor Monty: el dios del mundo perfecto, el creador de la Caja Misteriosa y de las GobbleGum, y el villano final de toda la historia del Éter.",
        "En Tag der Toten, Nikolai rompe la Llave de Invocación, y Monty cae al Éter Oscuro para siempre. No muere. Queda desterrado.",
        "Años después, en Cold War, Samantha encuentra, dentro del Éter, una bufanda roja, y se la pone sin saber de quién es.",
    ]},
    {"id": "p01b", "frases": [
        "Y en Black Ops 6 esa bufanda aparece aquí, en Reckoning, en el escritorio de la oficina del Director, catalogada: dueño desconocido. Del monograma solo queda la eme. Seguramente, no de Maxis.",
        "En la misma oficina hay una bola de nieve. Dentro, la casa de Monty.",
        "[deadpan] Desterrado para siempre. Y alguien le guarda la bufanda.",
    ]},
    {"id": "cierre", "post": 1.5, "frases": [
        "Expediente cerrado. ¿Cuál de estos finales no conocías? Escríbelo: todos los comentarios se leen, y los mejores salen en el siguiente expediente.",
        "Y en el canal tienes las veinte cosas eliminadas de los Zombies. Suscríbete. [short pause] Retírate, soldado.",
    ]},
]
