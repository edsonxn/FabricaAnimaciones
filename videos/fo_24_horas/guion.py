# -*- coding: utf-8 -*-
"""GUION — «Fallout: los primeros 100 DÍAS después de la GUERRA» (Radio Yermo, 17-dic-2026; escrito en el hilo, sesión Tlacuache).
Carpeta fo_24_horas (título de trabajo); la investigación cambió el reloj a 100 días (24 h daba ~15 sucesos con hora).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Radio Yermo) + Kit Atlas Pip-Boy (20-30 %, al inicio):
T1 gancho Zion (destellos) · T2 Black Mountain · T3 Nellis/Clark Field/Strip · T4 mapa del Yermo Capital · T5 mapa de la
Commonwealth · T6 Zion (cueva de Randall + Caballos Muertos). Nada de Atlas en el último 30 %.
Datos: `investigacion.md` (Fallout Wiki EN por API, URL por dato). La voz NO cita fuentes; citas PARAFRASEADAS («algo así»).
NO SE DICE (ya contado o prohibido): House, 77 ojivas, láseres del Lucky 38, hongo, Sierra Madre/Searchlight/Big MT/Divisoria,
Vault 94/111 motín/12/75/11/106/87-FEV, Med-Tek, Dunwich, Croup, MacCready, Raul como prisionero de Tabitha.
Semicanon fuera: esposa de Maxson (Fallout Bible), FEV del Resplandor el día 0; fecha de la radio de Maxson con Taggerdy.
Comentarios (R18/R46/R50/R74; ≤ 10 d al publicar 20-dic; ninguno usado antes; uno por autor; tarjeta dentro del capítulo):
  gracias @Call_Me_BloodPoP (Ugy7bhEqyk9c3dXL-T14AaABAg) c1 · @darkestein (UgxPEyzyDmZxWMFEyXl4AaABAg) c3 ·
  @Lilpapadzul (UgxajOdWW02WuApMJHZ4AaABAg) c4 · @gabrieljames1403 (Ugw5Jz8EGWQPGocvQJl4AaABAg) c8 (con respeto) ·
  @moncayoguerreromiguelangel2032 (Ugz6nbIrRUT_Z39ggwp4AaABAg) subs
  anécdotas @atajate1988 (UgzVbw3jT5tJtD4N70N4AaABAg) c11 · @diefem (UgzhHtMcNS_QVP3j37J4AaABAg) c11
  burla/corrección @gatobosshunter382 (Ugz5mRTdVEclLNNcoAp4AaABAg) c5 — verificado 17-dic: flashback = dirigibles de antes de la
  guerra, no la Prydwen (Brotherhood_airship, Prydwen); sí: ningún final de FO4 confirmado · @Hyugadani (UgzLUr-5z2P0hU5Odwl4AaABAg)
  c11 — Vault_68/69: sin fuente del destino (solo Fallout Bible 0: 999/1).
  FUERA: críticas de IA (ya respondidas dos veces).
Suscripción con la cifra real (17-dic: 2 260). Promo de canal propio AL FINAL (R06): Crónicas de Tamriel. Guion atemporal (R61).
"""


TITULO = "Fallout: los primeros 100 DÍAS después de la GUERRA"
ARCHIVO = "fo_24_horas"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {}
CER_MAX_POR_FRASE = {'c10_0': 0.074, 'c10_1': 0.022, 'c11_3': 0.025, 'c11_5': 0.023, 'c11_7': 0.042, 'c3_1': 0.016, 'c3_6': 0.021, 'c3_8': 0.028, 'c3_9': 0.044, 'c5_0': 0.039, 'c5_8': 0.029, 'c6_0': 0.043, 'c7_1': 0.026}   # 17-dic: nombres que Whisper escribe distinto (Reeve, Macra, Giugadani, Dieffen, Voltec…); transcripción completa
TAIL_MAX_POR_FRASE = {'c10_1': 0.75, 'c11_3': 0.96, 'c11_5': 0.96, 'c1_5': 1.07, 'c3_1': 1.16, 'c3_6': 0.86, 'c3_8': 0.52, 'c3_9': 0.59, 'c7_1': 0.67}   # 17-dic: ElevenLabs termina hablando; transcripción completa
GAP_MAX_POR_FRASE = {'c1_5': 0.73, 'c3_6': 0.63}   # 17-dic: pausa tras «más o menos así» a propósito

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={"scene-021": 0.10, "scene-115": 0.10},   # franjas de cine (detectores 17-dic)
    yt=dict(sufijo="Fallout", min_s=40, max_min=240, alto=1080,
            evitar_canales=["AdayCanarioWTF", "chrom3rat", "Lone Wolfhound", "Len Gamer Wolf",
                            # 17-dic §R71 revisión de medios: webcam (ValuedPrism6, tommunist), logo/marca de agua (Video Mash, DanQ8000, Jonlaw, Mavros100),
                            # «LIKE AND SUBSCRIBE» (ThatGuyNitty), meme de Breaking Bad (Orange Squeasy), noticiero real (Inside Edition), mods (kylemarshiku, InfiniteGamerOdyssey)
                            "ValuedPrism6", "tommunist", "Video Mash", "DanQ8000", "Jonlaw", "Mavros100", "ThatGuyNitty", "Orange Squeasy",
                            "Inside Edition", "kylemarshiku", "InfiniteGamerOdyssey",
                            # 17-dic, 2.ª vuelta: tarjetas/flechas de guía (Caedo, SimplyVaulted, Delikuzz), marca de agua (GameWalk Tutor, LegacyHorizon, Pitchingace88),
                            # chat de directo (Professor Chops), película real (MagicHead0108), video real de paracaidismo (Jeff Bowron)
                            "Caedo", "SimplyVaulted", "Delikuzz", "GameWalk Tutor", "LegacyHorizon", "Pitchingace88", "Professor Chops",
                            "MagicHead0108", "Jeff Bowron (BowronMusic)", "Fallout Myth", "TheRealTDT"],   # Fallout Myth: tramos largos de la tabla de perks; TheRealTDT: marca de agua
            evitar_videos=["h5zqBJI_5fg", "3Vdh21zrlDA", "ftRIp7ouPxg", "uMYd0QScrJ8", "7iDoVXGRweg", "gKOLoA_KZpU", "lDAxWegFQ_8",
                           "3S0r0PUo3uk", "-4TBRisM-D8", "rvozGK0Ko0s", "m51j9Byx_nI", "OnuM9c8iG4s", "elg-uRKlQXQ", "JQki7SY1ttA",
                           "Wl5oUzya-iM", "5qFFvJ1hHQQ", "tdeuqmatxWA", "vxkWD656jek", "J3kkLcWzE8o",
                           "7vmSCH6V6wo", "unV3EaTXltY", "t7Lc4xkXmtk", "yJq_ZhpU17o", "7Z37wYOqErc"]),   # 15-dic: Safari de Plik (no Point Lookout) · diapositivas de Dead Money · lore de Red Rock   # 15-dic §R71: webcam, mods, texto, letras, otro juego   # webcam fija · Tale of Two Wastelands · mods
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Fallout NV / 3 / 4 y sus DLC (armar_musica_ost.py)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] Buenos días, Yermo. Aquí Radio Yermo, y hoy la transmisión empieza con un reloj.",
        "El veintitrés de octubre de dos mil setenta y siete, un soldado llamado Randall Clark volvía de acampar por una carretera de Utah, a una hora de su casa. De pronto, el motor de su camión se murió. Y el del auto de al lado, también.",
        "Supo enseguida lo que era. Miraba hacia el sur, y eso le salvó los ojos. En los siete minutos siguientes contó doce destellos más. Y con cada uno, dieciocho segundos después, temblaba el suelo.",
        "Randall sobrevivió. Y escribió un diario, día por día, desde una cueva.",
        "Hoy ponemos el reloj en cero y lo dejamos correr: los primeros cien días después de la Gran Guerra, contados por los que estaban ahí. Casi todo sale de terminales y cintas que casi nadie lee.",
    ]},
    # ---------------------------------------------------------------- EL MINUTO CERO (Kit Atlas: Black Mountain, Nellis, Strip)
    {"id": "c1", "frases": [
        "Capítulo uno. Minuto cero.",
        "En Fallout cuatro, en una instalación secreta de Boston, hay una terminal militar que guardó esa mañana completa, minuto a minuto.",
        "Pasada la medianoche, la Flota del Pacífico reporta tres objetos sumergidos sin identificar frente a California. A las tres y media, aviones a gran altura sobre el estrecho de Bering. Posiblemente chinos.",
        "A las nueve y trece, cuatro lanzamientos probables: DEFCON dos. Cuatro minutos después, misiles en el aire: DEFCON uno. A las nueve y veintiséis, la Casa Blanca autoriza la respuesta.",
        "A las nueve y cuarenta y dos, primer impacto confirmado. Y a las nueve y cuarenta y siete, la terminal ya solo escribe dos palabras, una y otra vez: fuera de línea.",
        "Mientras, en el Mojave, en la estación de Black Mountain, alguien del personal escribía su registro, más o menos así: Dios mío, está pasando de verdad. Lanzamientos por todas partes. La computadora dice que faltan dos minutos para el primer impacto.",
        "El registro siguiente casi no se lee: apenas puedo escribir; la montaña nos protegió de la explosión, pero hay demasiada radiación. Y la última letra se repite, hasta que se acaba la nota.",
        "Desde la base Nellis despegaron cazas y bombarderos para responder al ataque. Ninguno volvió. Varias ojivas cayeron sobre la base, y Clark Field, con su planta de energía, quedó convertido en una fuga radiactiva.",
        "Y en Las Vegas pasó algo peor. Las defensas de la ciudad derribaron casi todo lo que venía, y la gente salió a las calles a celebrar.",
        "Después, el viento trajo la lluvia radiactiva de todas las bombas que estallaron alrededor. Los que celebraban murieron igual.",
        "BloodPoP nos escribió que cada vez que camina por el Mojave, lleva esta emisora puesta. Gracias por la compañía, BloodPoP. Y si un día oyes sirenas en el Strip, quédate adentro: festejar es lo que menos sobrevive.",
        "[deadpan] Cinco minutos. Eso duró la mañana más larga de la historia. Y el reloj apenas marca cero.",
    ]},
    # ---------------------------------------------------------------- LA PRIMERA HORA (Kit Atlas: mapa del Yermo Capital)
    {"id": "c2", "frases": [
        "Capítulo dos. La primera hora, en la capital.",
        "En Washington tuvieron un lujo que la costa oeste no tuvo: un aviso. Lo cuenta Carol, una necrófaga de Fallout tres: se enteraron cuando California ya no estaba.",
        "Su padre se detuvo a ayudar a una familia a entrar al refugio. Hubo un destello. Carol despertó horas después, y encontró la sombra de su padre marcada en el concreto. La ciudad ardió durante semanas, quizá meses.",
        "Fort Bannister era uno de los blancos más importantes de la zona. Recibió varios impactos directos, y su superficie quedó convertida en un cráter.",
        "En Germantown, una unidad sanitaria había sido movilizada la tarde anterior, por amenaza de ataque chino. A las enfermeras no se lo dijeron, para que no desertaran. El registro siguiente dice: esto no puede haber pasado. Alcanzaron Washington. Más bombas.",
        "Y cerca de ahí, en unas cavernas turísticas llamadas Lamplight, media escuela primaria estaba de excursión. Ochenta y dos niños. Ya recogían para irse, cuando la cueva tembló y se fue la luz.",
        "Un maestro salió a ver qué pasaba, y volvió con una sola palabra: nubes. Nubes en forma de hongo.",
        "Y sobre Point Lookout, un piloto de la Marina reportaba destellos en el horizonte. Sin combustible, sin visibilidad. Su caja negra dice, más o menos: estoy ciego aquí afuera. Su paracaídas sigue colgado de un árbol.",
        "[deadpan] Ochenta y dos niños en una cueva, un piloto ciego y una sombra en la pared. Y el reloj apenas marca la primera hora.",
    ]},
    # ---------------------------------------------------------------- LA PRIMERA SEMANA (Kit Atlas: mapa de la Commonwealth)
    {"id": "c3", "frases": [
        "Capítulo tres. La primera semana, en Boston.",
        "En Boston, casi nadie hizo caso a las sirenas. En una empacadora de pescado del puerto, la Mahkra, alguien escribió algo así: todos oyen las sirenas, ¿verdad? No nos dejan salir. Y Dave, si subes, tráeme una Nuka-Cola.",
        "Esa misma tarde, en el estadio Fenway, se iba a jugar el séptimo partido de la Serie Mundial. Hoy, ahí está Diamond City.",
        "Los aviones caían del cielo. La caja negra del vuelo mil seiscientos sesenta y cinco se corta en una frase: ¿qué demonios es eso? Una luz, desde el norte.",
        "En Concord, un vertibird del ejército se estrelló contra el techo del Museo de la Libertad por el pulso electromagnético. Sí: el mismo techo donde, doscientos diez años después, encuentras tu primera servoarmadura.",
        "El copiloto murió en el choque, y el piloto, al día siguiente. Al segundo día, unos sobrevivientes asustados mataron a tiros a dos soldados más. Otro huyó, y el sargento desertó rumbo a Boston. Si ese concepto, escribió, todavía existe.",
        "Ese mismo día dos, en la casa Cabot, un empleado decidió que la mansión ahora era suya, y echó a la hija y a la madre. La hija, Emogene, lo mató. Semanas después escribió que era lo más divertido que había vivido.",
        "Al séptimo día, en el Club Boylston, los socios más ricos de Boston brindaron con vino envenenado. El brindis, algo así: por el mundo que fue. La humanidad no volverá a ver algo igual.",
        "Y en Nuka-World, los empleados de Kiddie Kingdom tenían un plan: se encerraron en los túneles con los visitantes que salvaron de la estampida, y a la semana derrumbaron la entrada al resto del parque.",
        "Darkestein quiere un mod de Fallout cuatro con esta emisora y su locutor. Gracias, Darkestein: la radio se apunta. Solo prométenos que nunca la vas a sintonizar en el Club Boylston.",
        "[deadpan] Una semana. Eso tardó Boston en pasar de pedir refrescos por la escalera, a brindar con veneno en su club más caro.",
    ]},
    # ---------------------------------------------------------------- (clips + MG)
    {"id": "c4", "frases": [
        "Capítulo cuatro. El búnker del Whitespring.",
        "En los Apalaches, bajo el hotel Whitespring, había un búnker para el gobierno. El presidente de la Cámara nunca llegó, el secretario del Interior murió en la enfermería, y el mando pasó al secretario del Tesoro.",
        "Al segundo día, a los congresistas que no estaban en una lista, una voz les dijo algo así: damas y caballeros, el Enclave les agradece su servicio a este país. Y después, la ráfaga.",
        "Durante cuarenta y ocho horas mandaron el código cifrado a Raven Rock y a la plataforma Poseidon, y nadie les contestó nunca, porque no podían hacerlo, o porque no querían hacerlo.",
        "Al séptimo día murió el secretario del Tesoro, al parecer por radiación. Un tal Thomas Eckhart tomó el mando según las reglas de sucesión, y se deshizo de los que se oponían.",
        "Arriba, en el hotel, el empleado más antiguo quedó como subgerente en funciones, reprogramó a los robots para que solo lo obedecieran a él, y selló las puertas. Los ejecutivos que tramaban algo se volvieron unos caballeros, en cuanto vieron que los robots le hacían caso.",
        "Lil nos contó que, casi al final de New Vegas, la Legión lo buscaba hasta en el baño. Gracias por escribir, Lil. Y alégrate: en el búnker del Whitespring, a los que buscaban no les daban ni tiempo de ir al baño.",
        "[deadpan] Una semana después del fin del mundo, el gobierno ya tenía una lista, un búnker, y un jefe que nadie votó.",
    ]},
    {"id": "c5", "frases": [
        "Capítulo cinco. El éxodo de Maxson.",
        "En California, en la base militar Mariposa, el capitán Roger Maxson ya había desertado. Días antes descubrió los experimentos del ejército, ejecutó a los científicos, y metió a las familias de sus soldados en la base.",
        "El día de las bombas escribió en su diario, más o menos: no puedo creer que al fin lo hicieron. Le estábamos sacando la verdad a un científico, cuando perdimos todo contacto.",
        "Al segundo día, un sargento salió con servoarmadura a medir el aire. La radiación aún no llegaba. Si se hubiera contaminado, lo habrían exiliado: no tenían cómo descontaminarlo.",
        "Al tercer día, Maxson convenció a sus hombres de enterrar a los científicos. Y escribió: Dios mío, ¿en qué me he convertido?",
        "Al cuarto día salieron rumbo a un viejo búnker del gobierno, en Lost Hills. Ahí nacería la Hermandad del Acero.",
        "Pero no todos llegaron. Un grupo se separó para saquear los laboratorios de West Tek, en el Resplandor. Su disco dice: llegamos tras veinte días de infierno. A uno lo hizo tiras la seguridad, que seguía viva. Otro se fue balbuceando, y se llevó toda la medicina antirradiación.",
        "Gatobosshunter nos corrigió: dice que un flashback de la serie muestra la Prydwen antes de la guerra. Los flashbacks muestran dirigibles de antes de la guerra, sí. La Prydwen, no. Y en la primera temporada el casco dice Prydwen, con letras bastante grandes. Donde sí tiene razón: ningún final de Fallout cuatro es oficial. Y la serie lo dejó así a propósito.",
        "[deadpan] Así nació la Hermandad del Acero: con un desertor, un diario, y unas tumbas que nadie quería cavar.",
    ]},
    # ---------------------------------------------------------------- (Kit Atlas: Zion, Honest Hearts)
    {"id": "c6", "frases": [
        "Capítulo seis. La cueva de Zion.",
        "Randall Clark llegó a Zion a pie, cinco días después. Al sexto día le escribió una carta a su esposa, que murió con su hijo en el primer destello.",
        "Ahí confiesa lo que pasó en la carretera: los dos ancianos del auto de al lado quedaron ciegos. Los sentó contra el auto, les dijo que iba por ayuda, y les ahorró lo que venía. Con una sola bala.",
        "Se refugió en una cueva que había usado un equipo de geólogos. Se fueron al caer las bombas, y dejaron todo. Randall supone que tenían familias a las que volver.",
        "Al octavo día cayó lluvia negra, y el contador Geiger empezó a saltar. Aun así, embotelló agua del fondo de la cueva.",
        "Al día diez, el Geiger marcaba letal a cuatro metros y medio de la entrada. Él mismo hizo la cuenta: o baja la radiación antes de que se acabe el agua, o nunca sale de esa cueva.",
        "Y no muy lejos, en la nación navajo, el día de las bombas se quedó varado un grupo de turistas extranjeros. Se mezclaron con los navajos, y de ahí salió una tribu: los Caballos Muertos de Honest Hearts. Por eso su idioma mezcla inglés, navajo, y alemán.",
        "[deadpan] Diez días en Zion: un soldado contando su agua gota a gota, y unos turistas que nunca volvieron del viaje.",
    ]},
    # ---------------------------------------------------------------- EL PRIMER MES (clips + MG)
    {"id": "c7", "frases": [
        "Capítulo siete. El refugio que no sabía.",
        "En los Apalaches, Vault-Tec tenía una universidad, con un refugio de simulación para la tesis de un estudiante supervisor. Un experimento: nada era de verdad.",
        "Al tercer día, un morador murió de un infarto. La autopsia culpó a la pasta experimental que el supervisor les daba de comer: tapaba las arterias. Al sexto día, solo quedaban dos días de raciones normales.",
        "Al octavo día, el supervisor decidió cancelar el experimento, y pidió ayuda afuera. Nadie contestó. Él no sabía que había habido una guerra.",
        "Los moradores creyeron que mentía. Al décimo día intentaron asaltar su oficina, y murieron frente a las cerraduras con temporizador.",
        "[deadpan] Un refugio de mentira, para una tesis. Y aun así terminó como uno de verdad.",
    ]},
    {"id": "c8", "frases": [
        "Capítulo ocho. El rancho Hidalgo.",
        "En New Vegas, el mecánico necrófago Raul te cuenta su vida, si se gana tu confianza. Él estaba en México.",
        "Unos días después de que la Ciudad de México quedara vaporizada, empezaron a llegar refugiados al rancho de su familia. Su padre empezó a rechazarlos, y la cosa se puso violenta.",
        "Esa noche, unas dos docenas de personas atrancaron las puertas y quemaron la casa. Murieron sus padres, su abuela, dos hermanos y dos hermanas. Solo escaparon él y su hermanita Rafaela, por una ventana.",
        "Después, entre las ruinas de la ciudad, Raul se puso un traje de vaquero de una tienda de disfraces. Y así nació el fantasma vaquero.",
        "Gabriel nos escribió que, hace dieciséis años, New Vegas lo ayudó a salir de una depresión muy fuerte, y que agradece que haya sido un juego y no otra cosa. Gracias por contarlo, Gabriel. Como Raul, saliste de entre las ruinas. Y esta emisora sigue al aire para ti.",
        "[deadpan] Doscientos años después, Raul sigue reparando cosas en el Mojave. Lo único que nunca pudo reparar fue ese rancho.",
    ]},
    {"id": "c9", "frases": [
        "Capítulo nueve. Los niños de Lamplight.",
        "En las cavernas de Lamplight, al cuarto día, una niña salió a explorar y no volvió. Un adulto salió a buscarla, y tampoco.",
        "Al mes, un niño de diez años llamado Jason escribió en su diario: hace un mes vino una guerra grande y todo se destruyó, menos nosotros. La maestra salió a buscar ayuda y no volvió. Ahora solo quedamos los niños. Nadie más quiere mandar, así que voy a intentarlo yo.",
        "A los dos meses escribió algo peor. En las cavernas había una puerta de refugio: la del Refugio ochenta y siete. Todos los días la golpeaban. Oían gente del otro lado. Y una vez, alguien les contestó que ellos ya estaban muertos.",
        "[deadpan] Ochenta y dos niños tocando a una puerta. Y del otro lado, alguien que prefirió no abrir.",
    ]},
    # ---------------------------------------------------------------- LOS DOS MESES (clips + MG)
    {"id": "c10", "frases": [
        "Capítulo diez. Los gemelos de Reeb.",
        "En el puerto de Reeb, en la Commonwealth, dos gemelos llegaron a los diez días para arreglar un bote y huir. Uno de ellos, Eugene, quería ir hacia el sur, y su hermano Malcolm quería ir hacia el norte. Y Eugene odiaba cómo sorbía el café su hermano.",
        "El doce de diciembre, Eugene escribió que Malcolm había sorbido su café por última vez, y que le tenía una sorpresa de cumpleaños con el robot de seguridad.",
        "El diecisiete, Malcolm escribió: mañana es nuestro cumpleaños. Eugene quiere enterrar el hacha, y yo se la voy a enterrar en la espalda.",
        "El dieciocho cumplieron años. Y los dos murieron, cada uno por la trampa del otro.",
        "[deadpan] Sobrevivieron a la bomba. No sobrevivieron a una taza de café.",
    ]},
    {"id": "c11", "frases": [
        "Capítulo once. Navidad bajo tierra.",
        "En el Refugio ciento once, el personal de seguridad pasó la Navidad solo. El mejor regalo fue un pastelito Fancy Lads no tan rancio. Los científicos y el supervisor no vinieron a la fiesta, y un guardia escribió: ¿nos están ocultando algo? Faltan pocos meses para la señal de que todo está despejado.",
        "Justo arriba de ese refugio, doscientos diez años después, Atajate convirtió Sanctuary en un próspero punto de comercio, y puso su base en la gasolinera de al lado. Buen reporte, Atajate. Ese guardia del ciento once habría cambiado su pastelito por tu Navidad.",
        "Hyugadani tenía entendido que en los Refugios sesenta y ocho y sesenta y nueve, el único hombre acabó de esclavo de las mujeres, y la única mujer de reina de los hombres. De esos dos refugios solo se sabe cuántos hombres y cuántas mujeres metieron. Ningún juego cuenta cómo terminaron. Ese final no viene de Vault-Tec, Hyugadani. Viene de un foro. Y en los foros, los experimentos son todavía peores.",
        "En el Whitespring, el subgerente hizo inventario: comida para años, quizá una década. Y como la promoción de Nuka-Cola seguía activa, los robots le entregaban las corcholatas que juntaban. Él las repartía entre los huéspedes para comprar. Lo llamó, algo así, un sistema de racionamiento.",
        "Diefem nos contó que él juega de buena gente, y no necesita corcholatas: paga todo con agua purificada. Buena idea, Diefem. El subgerente del Whitespring inventó un sistema de racionamiento con tapitas. Tú inventaste uno que además quita la sed.",
        "Y al día siguiente de Navidad, bajo ese mismo hotel, el Enclave de Eckhart tomó su decisión: seguir la guerra total contra China, con el sistema automático de lanzamiento de los Apalaches.",
        "[deadpan] Feliz Navidad, Yermo: pastelitos rancios abajo, corcholatas arriba, y más misiles en el sótano.",
    ]},
    # ---------------------------------------------------------------- DÍA CIEN (clips + MG; el último 30 % va sin Atlas, §R64)
    {"id": "c12", "frases": [
        "Capítulo doce. Año nuevo, monstruos nuevos.",
        "El primer invierno fue el más frío en un siglo. En los Apalaches, la nieve no se derritió hasta julio.",
        "El tres de enero, a las diez y cuarenta y dos de la mañana, una terminal de West Tek lanzó un informe especial: el sujeto de prueba AM cincuenta y dos rompió la contención. Extremadamente peligroso. Matar o recapturar. Era el snallygaster.",
        "Y el veintiséis de enero, en Lamplight, un diario celebra: llevamos tres meses, y algunos dicen que somos como una ciudad nueva. Una ciudad de niños, que hoy se llama Little Lamplight, y que gobiernan ellos solos.",
        "Votaron en secreto. Al día siguiente le dirían a Jason que era el primer alcalde.",
        "[deadpan] En noventa y cinco días, los adultos fundaron un Enclave. Los niños, una democracia.",
    ]},
    {"id": "subs", "frases": [
        "[deadpan] Interrumpimos la transmisión. Esta emisora ya pasó los dos mil doscientos oyentes suscritos.",
        "Miguel Ángel lo dijo mejor que nosotros: se tenía que suscribir, porque no podía ver esta joya gratis. Gracias, Miguel Ángel. La señal es gratis. Suscribirse es lo que mantiene la antena encendida.",
        "Si llegaste hasta el día noventa y cinco, solo falta uno: el de Randall.",
    ]},
    {"id": "cierre", "frases": [
        "Volvamos a Zion. El primero de enero, Randall escribió: dos meses en la cueva, y afuera sigue siendo letal. No lo entiendo: en el ejército decían que la lluvia radiactiva se limpia en dos a cuatro semanas.",
        "Le quedaba agua para menos de un mes. Secaba la humedad de las paredes, y exprimía la camisa en botellas. Y escribió: gracias, geólogos.",
        "A los diez días, dos días de viento fuerte, y la radiación bajó. El quince se asomó, y vio nieve. Una nieve que brillaba verde.",
        "El veintiocho, la radiación por fin le dejó salir un rato, y el arroyo de la cueva ya se podía beber, con medicina antirradiación.",
        "Y el treinta de enero de dos mil setenta y ocho, el día noventa y nueve, salió de la cueva, miró alrededor, y escribió una sola línea: no hay nada vivo allá afuera.",
        "Se equivocaba. Ese mismo invierno había niños votando a su alcalde, un hotel pagando con corcholatas, y una Hermandad naciendo en un búnker. Randall no podía saberlo.",
        "¿Y tú, qué habrías hecho en esos cien días? ¿Abrir la puerta, o cerrarla como el Refugio ochenta y siete? Dímelo en los comentarios. Todos se leen, y los mejores salen en la próxima transmisión.",
        "Y si lo tuyo es Skyrim, en Crónicas de Tamriel contamos lo que el juego no te dice. Allá el fin del mundo lo trae un dragón, y tampoco avisa.",
        "[deadpan] Esto fue Radio Yermo. El reloj sigue corriendo. Suscríbete, y si oyes sirenas, no salgas a celebrar.",
    ]},
]

# ------------------------------------------------------------------ filtro de radio (modo B, nucleo/voz_fx.py → mezcla)
VOZ_FX_DEFECTO = "tinte"                     # los datos: narrador cerca del micrófono con un toque de radio
VOZ_FX = {"intro_0": "radio+sintonia", "subs_0": "radio+sintonia", "subs_1": "radio",
          "cierre_8": "radio+sintonia"}
for _e in ESCENAS:                            # el remate de cada capítulo sale por la radio del Yermo
    if _e["id"].startswith("c") and _e["id"][1:].isdigit():
        VOZ_FX[f"{_e['id']}_{len(_e['frases']) - 1}"] = "radio"
