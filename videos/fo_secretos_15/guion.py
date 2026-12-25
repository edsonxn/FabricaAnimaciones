# -*- coding: utf-8 -*-
"""GUION — «Los 15 SECRETOS de Fallout que se te pasaron» (Radio Yermo, 24-dic-2026; sesión hija de Tlacuache).
Motor SECUENCIA YT + Kit Atlas Pip-Boy (24-25 % de tomas, piso 20 % de 3D A LA VISTA, al inicio): p15-p10 = New Vegas («# ATLAS:»).
Datos: `investigacion.md` + `fuentes_wiki/*.txt` (fallout.wiki, 24-dic); p1 = PC Gamer (DLC03MetroCarArmor). La voz NO cita fuentes.
Filtro §R46 por puesto en investigacion.md; nada repetido de los fo_* (grep 24-dic).
Comentarios (≥ 16-dic; ninguno usado; uno por autor): @Insurgent1999 (UgwfRE4CAk5PWX1n4yN4AaABAg) p15 ·
  @AprillJean (UgyNzrsB1839grUAFPZ4AaABAg) p13 · @nekogameru (UgxC6Xpfv2bZz5UVngF4AaABAg) p9 ·
  @DarkRonin-90 (UgxwRw99T-7XADZIn094AaABAg, corrección con razón) p7 · @PhilipMorgan4898 (Ugw8sc1TutJ-aANAbl94AaABAg) p6 ·
  @BigDAngeloWhite (UgzaSYjvCuuRvhZOZUJ4AaABAg, CRÍTICA con burla) p3 · @Paladin_Styr (UgzH5hz6W2w9mGY8Ho14AaABAg) subs ·
  @NukeArmageddon (UgxP-8Z_hVXn4tk_QqZ4AaABAg) cierre.
Suscripción con cifra real (yt metricas 28 d del 24-dic: 2 800 subs; 13 933 de 280 167 vistas = 5 %).
Promo de canal propio AL FINAL (R06): Crónicas de Tamriel. Sin patrocinio. Guion atemporal (R61).
"""

TITULO = "Los 15 SECRETOS de Fallout que se te pasaron"
ARCHIVO = "fo_secretos_15"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {}
CER_MAX_POR_FRASE = {'p15_0': .12, 'p14_1': .02, 'p8_0': .051, 'p8_2': .013, 'p8_3': .026, 'p7_4': .043, 'p5_0': .122, 'p5_1': .029, 'p4_0': .072, 'p3_4': .02}   # 24-dic: solo nombres (Mr. House, cans=Khans, Rocópolis, Tempeny, Voltec, Dark Running, Turret, Fence)
TAIL_MAX_POR_FRASE = {'p14_1': 1.04, 'p8_2': .67, 'p8_3': .86, 'p7_4': .78, 'subs_0': 1.08, 'subs_1': 1.03, 'p5_1': .71, 'p2_3': 1.1}   # 24-dic: ElevenLabs termina hablando; transcripción completa

MEZCLA = dict(fx_bajo_voz=(9.0, 140.0))   # SFX y sonido de los clips ~9 dB debajo del Locutor y sin graves (regla del 2-dic)

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={},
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
        "[deadpan] Buenos días, Yermo. Aquí Radio Yermo, con la señal limpia y la boca floja.",
        "En Fallout tres te subes a un tren. Se cierran las puertas, arranca, y cruzas la ciudad por debajo.",
        "Pues ese tren no existe. Es una prenda de ropa. Y el que la lleva puesta eres tú.",
        "Hoy, quince secretos de Fallout que se te pasaron. El tren es el número uno. Empezamos con un jefe que mandó tapiar los baños.",
    ]},
    # ATLAS: H&H Tools Factory (North Vegas): la fábrica, las torretas, los baños tapiados; al fondo el Lucky 38
    {"id": "p15", "frases": [
        "Número quince. El hermano de Mister House.",
        "Al norte de New Vegas hay una fábrica de herramientas, H&H Tools. Era de Anthony House, el medio hermano del dueño del Strip. Cuando murió el padre, Anthony le robó a Robert toda la herencia.",
        "Y se pasó la vida esperando la venganza. Mandó tapiar los baños, puso torretas en las oficinas, y pedía a sus empleados frascos de sangre, para encontrar el gen del traidor.",
        "Estaba prohibido mirarlo a los ojos. Y hablar con masones, con carpinteros, con extraterrestres, o con flamencos. Los de Flandes.",
        "Insurgent escribió, sobre el fin del mundo: bueno, al menos no hay que ir a trabajar. Insurgent, tú estuviste en esa fábrica.",
        "Su último mensaje termina así: si eres mi hermano, nos vemos en el infierno. Y Robert House nunca le hizo nada. Se dedicó a hacerse rico.",
        "[deadpan] Toda una vida esperando una venganza. La venganza era esa.",
    ]},
    # ATLAS: Tribal Village y la tumba de Chance, al norte de Goodsprings; cazadores alrededor
    {"id": "p14", "frases": [
        "Número catorce. La tumba de Chance.",
        "New Vegas empieza con un tiro en la cabeza. El tuyo. Junto a Benny hay unos Grandes Khans. Pero del grupo que salió a buscarte, faltaba uno.",
        "Al norte de Goodsprings, entre unas rocas, hay una tumba sin marcar en el mapa. Es de Chance, un Khan que no hablaba desde la matanza de Bitter Springs. Su historia no está en el juego: está en un cómic oficial que se llama All Roads.",
        "De camino a emboscarte, se toparon con una banda de Demonios. Chance cargó contra ellos él solo, y dobló con las manos el cañón de un lanzallamas. Quedó malherido. Y Benny le dejó a mano una droga, para que terminara él mismo.",
        "Si llevas una pala, y sobrevives a los cazadores que rondan por ahí, en la tumba está su cuchillo. Todavía tiene la sangre de esa pelea.",
        "[deadpan] Benny enterró a dos ese viaje. Tú fuiste el que salió.",
    ]},
    # ATLAS: Lone Wolf Radio, remolque con antenas al sur de Goodsprings; interior con el graffiti
    {"id": "p13", "frases": [
        "Número trece. La radio del lobo solitario.",
        "Este me toca de cerca. Al sur de Goodsprings hay un remolque viejo, lleno de antenas. Se llama Lone Wolf Radio, y adentro hay equipo de radio, botellas vacías, y una pared pintada.",
        "Dice: todos se han ido. Estoy completamente solo. Que todo termine.",
        "Por internet corrió la leyenda de una misión borrada, con un asesino en serie. El director del juego contestó: es completamente inventado.",
        "La verdad es más rara. La diseñadora se inspiró en un hombre real, que cada sábado se paraba en una esquina de su universidad, con micrófono y bocina, a contar conspiraciones del gobierno.",
        "April nos saluda desde Goodsprings, nueva en el Yermo. April, estás a un paseo de ese remolque. Si oyes a alguien hablando solo, no soy yo.",
        "[deadpan] Un hombre solo, en un cuarto, hablándole a nadie por un micrófono. No sé de qué me suena.",
    ]},
    # ATLAS: El Dorado Dry Lake, billboard de Sunset Sarsaparilla; el Drifter con su guitarra y la sombra del Forastero
    {"id": "p12", "frases": [
        "Número doce. El hijo del Forastero Misterioso.",
        "Junto a un anuncio de Sunset Sarsaparilla, en un lago seco, hay un músico sentado con su guitarra. Se llama Lonesome Drifter, y casi todos lo contratan para el casino, y se van.",
        "Pero si le preguntas, te cuenta de su padre. Un tipo misterioso, que los abandonó a él y a su madre. Solo le dejó dos cosas: la guitarra, y una Mágnum cuarenta y cuatro.",
        "El juego nunca dice el nombre. No hace falta: ese señor aparece, le salva la vida a cualquier desconocido, y se va. A su hijo, ni una carta.",
        "El director del juego quería algo más: que si le apuntabas al músico en V.A.T.S., apareciera el Forastero, y te matara a ti. No les dio tiempo.",
        "Y cuando el Drifter canta en el casino, la voz es de ese mismo director, Josh Sawyer.",
        "[deadpan] El mejor ángel de la guarda del Yermo. Y el peor padre.",
    ]},
    # ATLAS: Wolfhorn Ranch, al este de Nipton: molino, casa, bandera y la tumba que susurra
    {"id": "p11", "frases": [
        "Número once. El rancho de Ulises.",
        "Al este de Nipton pasas junto a un rancho abandonado, con un molino. Entras, saqueas, y sigues.",
        "Acabas de saquear la casa de Ulises, el mensajero que te espera al final de Lonesome Road. El que rechazó llevar el chip de platino, y por eso te tocó a ti.",
        "En la versión en inglés se llama Wolfhorn Ranch, y no te enteras de nada. En la versión en español, el mapa dice Campamento Ulises. El traductor nos contó el secreto, y no le hicimos caso.",
        "Y en la colina hay una tumba. Si te acercas, se oyen susurros. No es él. Ulises iba a ser tu compañero, y lo cortaron por falta de espacio. Esa tumba es la despedida de los que lo escribieron.",
        "[deadpan] Le hicieron un funeral antes de presentártelo.",
    ]},
    # ATLAS: la Nube roja saliendo de la Sierra Madre y cubriendo el mapa del Mojave; cohete contra la presa Hoover
    {"id": "p10", "frases": [
        "Número diez. El final en el que tú destruyes el Mojave.",
        "En Dead Money, la expansión del casino Sierra Madre, al final bajas a la bóveda, y el Padre Elijah llega por ti. Casi todos lo matan, o lo dejan encerrado. Pero hay una tercera salida: decirle que sí.",
        "Si te unes a él, la partida se acaba ahí.",
        "Años después, una nube roja empieza a cubrir el Mojave. Nadie sabe de dónde salió. Dentro hay fantasmas a los que no les hacen nada las balas, y luces que salen de Helios Uno.",
        "Y para terminar, un cohete de REPCONN se estrella contra la presa Hoover y suelta la nube encima de todos. La República y la Legión se retiran.",
        "Solo quedan dos personas vivas ahí dentro. Elijah, y tú.",
        "[deadpan] Al final, la guerra por la presa la ganaron un viejo y un cartero.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. La otra voz de Galaxy News Radio.",
        "En Fallout tres, Three Dog es la voz del Yermo Capital. Y el juego te deja matarlo.",
        "La radio no se apaga. Alguien más agarra el micrófono: Margaret, la técnica. Y está de un humor de perros.",
        "Dice: solo les voy a poner música, porque soy la técnica, y un imbécil mató a nuestro locutor. Hurra. El imbécil eres tú, por cierto.",
        "Y nunca la vas a ver. No tiene cuerpo en el juego: solo existe en la radio.",
        "Neko andaba por la Commonwealth con Piper, y se suscribió para no perder esta radio dentro de los refugios. Margaret nunca tuvo un oyente así. Se le nota.",
        "[deadpan] Por favor, no maten a los locutores. No lo digo por nadie en especial.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. Rockopolis.",
        "En la radio de Three Dog pasan una radionovela: las aventuras de Herbert Dashwood y Argyle, su mayordomo necrófago. Y hablan de una ciudad secreta, escondida detrás de una roca.",
        "Suena a cuento para niños, pero el señor Dashwood existe de verdad: es un viejito que vive en la Torre Tenpenny. Y la ciudad también. Al oeste del mapa, sin marcador, hay una pared de piedra con banderines de colores. La roca es la puerta.",
        "Adentro ya no hay ciudad. Los esclavistas se la llevaron entera. Solo queda un cuerpo, junto a un cabezón de Vault-Tec: es Argyle. Nunca salió de ahí.",
        "Y Dashwood sigue esperándolo. Puedes volver a la torre, y contárselo.",
        "[deadpan] Te da la llave de su caja fuerte. Es la recompensa más triste de Fallout.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. Las cartas de amor del señor Burke.",
        "Burke es el tipo del sombrero que te paga por volar Megatón con todos adentro. Puedes aceptar, puedes denunciarlo, o puedes enamorarlo.",
        "Si juegas con una mujer y tienes la ventaja Viuda Negra, lo convences de perdonar al pueblo. Burke se va. Y días después empiezan a llegar cartas a la cantina de Moriarty.",
        "Son cuatro. En la primera promete mandar por ti. En la segunda, el dolor lo paraliza. En la tercera te llama su pajarito cantor. Y en la cuarta te deja: dice que está muy ocupado construyendo un mundo mejor para la humanidad.",
        "Y hablando de ventajas, DarkRonin nos corrigió, y con toda la razón del mundo: con la de corazón de niño, el Wazer Wifle te lo dan gratis.",
        "[deadpan] El hombre que quería borrar un pueblo con una bomba atómica, terminó contigo por carta. Hay niveles de cobardía.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. La iglesia enterrada.",
        "En Fallout cuatro, en la orilla del Mar Resplandeciente, donde casi se acaba el mapa, asoma un techo en la arena. Debajo hay una iglesia completa.",
        "No tiene puerta. Un árbol cayó y rompió el techo, y se entra bajando por ahí. Adentro te esperan los fieles. Necrófagos, todos.",
        "Pero la trampa está afuera. En cuanto entras, el juego hace aparecer un sanguinario arriba, junto a la salida.",
        "Philip nos escucha con su servoarmadura T sesenta puesta. Philip, para esta misa no te la quites.",
        "[deadpan] Entras por el techo, y sales rezando.",
    ]},
    {"id": "subs", "frases": [
        "Interrumpimos la transmisión. El caballero Styr, de la Hermandad del Acero, quiere patrullar con el Faderator, el rifle prohibido. Solo espera que la Elder no se enoje. Styr, este mensaje lo oye todo el Yermo. Suerte con la Elder.",
        "Y ya que confesamos: de cada cien personas que oyen esta radio, solo cinco están suscritas. Ese es el secreto peor guardado de la lista. Se arregla con un botón.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. La hermana de Red Tourette.",
        "Hay dos bandas de saqueadores en Fallout cuatro que seguro limpiaste sin leer nada. La de Red Tourette, en un almacén de raciones. Y la de Tower Tom, en la cervecería Beantown.",
        "Pero lee las terminales. Tom secuestró a Lily, la hermana de Red, y pedía comida a cambio de mantenerla viva.",
        "Un día Lily se soltó. Tom le quiso dar en la pierna, y la mató. Y siguió escribiendo cartas, haciéndose pasar por ella, para que la comida siguiera llegando.",
        "El cuerpo lo escondió en los tanques de cerveza. Anotó que mejoró el sabor.",
        "Red nunca lo supo. Si matas a Tom primero, en la terminal de ella verás que cree que Lily logró escapar.",
        "[deadpan] Lo más amable que puedes hacer es no contárselo. Y no pedir cerveza.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. El Fantasma de Fens.",
        "A la vuelta de Diamond City, en un callejón, hay una alcantarilla. Abajo, antes de la guerra, un asesino en serie montó su museo.",
        "Esqueletos acomodados: uno pescando con un cráneo en el anzuelo, otro con cabeza de brahmán y sombrero de hongo. En la pared, cruces de gis. Es la cuenta de los muertos.",
        "Y cuatro cintas, dedicadas al detective que lo perseguía. En la primera, lo invita a bajar solo.",
        "En la última dice: yo no quería hacerte daño, detective. Ahora estás aquí conmigo, y tenemos todo el tiempo del mundo para conocernos.",
        "[deadpan] El detective resolvió el caso. Nadie se enteró, porque sigue allá abajo.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. El hombre que te sigue desde el principio.",
        "Deacon, el espía del Ferrocarril, te lo presentan en su cuartel secreto. Pero tú ya lo habías visto. Varias veces.",
        "Era un guardia de Diamond City, cuando Piper discute con el alcalde. Era un vagabundo en Goodneighbor, oyendo el discurso de Hancock. Era un cliente en la Guarida de los Recuerdos. Y era un caravanero en Bunker Hill.",
        "Cambia de ropa y de peinado. Lo que nunca se quita son los lentes oscuros. Llevaba todo el juego investigándote.",
        "Y hablando de cuentos. Big D Angelo dice que el AX noventa, ese rifle que no está en el juego, él sí lo tiene. Que se lo dio un necrófago. Claro que sí. Deacon también quiere hacerse pasar por el presidente. Pero él es espía.",
        "[deadpan] El mejor espía de la Commonwealth. Y su disfraz son unos lentes de sol. Bajo techo.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. Los cuervos.",
        "En Fallout cuatro hay cuervos por todas partes. Nadie los mira. No salen en la brújula, y no los puedes apuntar en V.A.T.S.",
        "Algunos no son cuervos. Son sintéticos. El Instituto los llama vigilantes: pájaros fabricados, que mandan lo que ven, en vivo, a su oficina de seguridad.",
        "Deacon te lo advierte de pasada, y suena a paranoia. Pero en los archivos del juego quedó una lista que nunca se usó, con los puntos que espiaban. Había cuatro en Diamond City, tres en Goodneighbor, y uno en Covenant.",
        "Fíjate en los ojos. Los de verdad los tienen grises. Los del Instituto, rojos.",
        "[deadpan] Llevas cientos de horas buscando al Instituto. El Instituto te vio llegar desde una rama.",
    ]},
    {"id": "p1", "frases": [
        "Número uno. El tren que llevas puesto.",
        "En Broken Steel, la expansión de Fallout tres, reparas el metro presidencial, debajo de la Casa Blanca. Te subes al vagón, le das al botón, y el tren te lleva hasta la base aérea Adams.",
        "Internet cuenta que ese vagón es un sombrero, en la cabeza de un personaje que corre escondido bajo las vías. Es una historia buenísima, pero es falsa.",
        "Cuando alguien abrió los archivos, encontró el tren entre la ropa. Es una pieza de armadura. Y no va en la cabeza: va en el brazo.",
        "Tampoco la lleva ningún personaje escondido. Cuando le das al botón, el juego te viste con el vagón, y te mueve a ti por el túnel, con la cámara fija. No vas en el tren. Tú eres el tren.",
        "En los archivos se llama armadura del vagón de metro. Está guardado junto a los guantes y los sombreros.",
        "[deadpan] El viaje más largo de Fallout tres. Y lo hiciste con un tren en la manga.",
    ]},
    {"id": "cierre", "frases": [
        "Nuke nos escribió que con estos videos le volvieron las ganas de jugar. Pues ya tienes quince razones para volver a entrar. Dime en los comentarios cuál no sabías: todos se leen.",
        "Y si tus secretos favoritos llevan dragones, pásate por Crónicas de Tamriel, nuestro canal hermano. Te lo dejo aquí al final.",
        "[deadpan] Esto fue Radio Yermo. Suscríbete. Y si un cuervo se te queda viendo, salúdalo de mi parte.",
    ]},
]

# ------------------------------------------------------------------ filtro de radio (modo B, nucleo/voz_fx.py → mezcla)
VOZ_FX_DEFECTO = "tinte"                     # los datos: narrador cerca del micrófono con un toque de radio
VOZ_FX = {"intro_0": "radio+sintonia", "subs_0": "radio+sintonia", "subs_1": "radio",
          "cierre_2": "radio+sintonia"}
for _e in ESCENAS:                            # el remate de cada puesto sale por la radio del Yermo
    if _e["id"].startswith("p") and _e["id"][1:].isdigit():
        VOZ_FX[f"{_e['id']}_{len(_e['frases']) - 1}"] = "radio"
