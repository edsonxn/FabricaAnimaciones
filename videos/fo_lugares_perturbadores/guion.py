# -*- coding: utf-8 -*-
"""GUION — «Los 25 lugares más PERTURBADORES de Fallout» (Radio Yermo, 15-dic-2026; v1 escrito en el hilo).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Radio Yermo); estructura y voz de `videos/fo_nv_enemigos/guion.py`;
Kit Atlas Pip-Boy (sesión vinculada local_6ef4edbf-…; solo New Vegas tiene .esm instalado → los puestos 25-16 son de NV).
GANCHO = el casino Sierra Madre (intro, frase 1: toma Atlas de la villa/casino, 1 073 piezas) → vuelve en p20 (la Villa) y p16 (el casino).
Datos: `investigacion.md` (Fallout Wiki EN por API, URL por dato) + 7 lugares leídos en el hilo el 15-dic (wikitext por API):
Black_Mountain · Fortification_Hill · Villa · The_Cloud · Ghost_people · Grandchester_Mystery_Mansion · Covenant · SAFE_test · Human_Error.
CAMBIOS frente a investigacion.md (no repetir datos de videos anteriores del canal, cotejado con grep en videos/fo_*/guion.py):
  X-8/Gabe (fo_enemigos_ocultos y fo_nv_enemigos) → Black Mountain · Y-17 y el arnés (fo_nv_enemigos p5) → Fuerte de César ·
  Stone Bones/Randall Clark (fo_refugios_25 p19) → la Villa de la Sierra Madre · El Núcleo/DiMA-Avery (fo_commonwealth_despues) →
  Mansión Grandchester · Parsons/Lorenzo Cabot (fo_nunca_f4 p2) → Covenant. Dunwich Borers: NADA del pozo inundado ni del Diente
  de Kremvh (fo_nunca_f4 p3). Sin refugios (fo_refugios_25). Royez/Gaius Magnus solo nombrados (sus datos están en fo_nv_enemigos).
Nombres: los de NV como salen en su Pip-Boy (inglés: Bitter Springs, Black Mountain, Ultra-Luxe, Nipton, Hopeville, Fortification Hill);
«la Divisoria» y «Campamento Searchlight» como en videos anteriores; FO3/FO4 con la forma española de la wiki ES.
La voz NO cita fuentes. Números en letra. Sin [whispers]/[excited]. Guion atemporal (R61).
Comentarios (R18/R46/R50/R74; ≤ 10 d al publicar ~18-dic; ninguno usado antes; uno por autor; tarjeta dentro del punto, sin anunciar):
  gracias @jorgealvarez6724 (UgyBJoO74esqnfThMOh4AaABAg) p24 · @ELYISUS259 (UgxXPG9WxqUZArFfqfB4AaABAg) p23 ·
  @federicocataldo1447 (UgyjOynDz_K-1KDye454AaABAg) p22 · @emanuelmedina6927 (UgxLG7bRCmrnV0gZZrR4AaABAg) p21 ·
  @Ranger_de_desierto_2076 (UgxCo5uIkvN_Rjn1Vu54AaABAg) p19 · @Mike.Revan69 (Ugz5mTZUJoXsWaXuP_N4AaABAg) p11 ·
  @odyntxo1759 (UgzyiZPCFZSfQBfeLDt4AaABAg) p10 · @marcokhan5587 (UgzMFb2zZ-GVHBK66Ql4AaABAg) p9
  burla @ZeonicFenrir (UgyT6unBwHEegiFiOix4AaABAg) p7 · @Drackmack117 (Ugz1IyltsspRb2HvT6l4AaABAg) p5
  FUERA: críticas de «guion con IA» (@karimmedina1613, @fedealfaro3857): ya respondidas dos veces → reportadas al usuario.
Suscripción con la cifra real (15-dic: 2 170 suscriptores), redactada distinta a fo_nv_enemigos y fo_refugios_25.
Promo de canal propio AL FINAL (R06): Crónicas de Tamriel.
"""

TITULO = "Los 25 lugares más PERTURBADORES de Fallout"
ARCHIVO = "fo_lugares_perturbadores"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {}
CER_MAX_POR_FRASE = {'p25_1': 0.018, 'p23_3': 0.028, 'p22_0': 0.042, 'p22_5': 0.038, 'p19_2': 0.032, 'p19_6': 0.019, 'p18_2': 0.016, 'p15_0': 0.046, 'p14_0': 0.054, 'p14_3': 0.017, 'p14_5': 0.025, 'p12_2': 0.019, 'p10_3': 0.05, 'p10_4': 0.017, 'p10_5': 0.017, 'p9_0': 0.078, 'p9_2': 0.022, 'p9_5': 0.021, 'p8_0': 0.08, 'p7_0': 0.022, 'p6_0': 0.087, 'p5_5': 0.034, 'p4_0': 0.049, 'p2_4': 0.016}   # 15-dic: nombres que Whisper escribe distinto (Krupp, Ultralux, The Pit, DragMac, Utovita, Big Empty…); transcripción completa cotejada por Claude
TAIL_MAX_POR_FRASE = {'p23_3': 0.6, 'p22_5': 0.92, 'p19_2': 0.59, 'p19_6': 0.83, 'p18_2': 0.93, 'p15_0': 0.42, 'p14_3': 0.75, 'p14_5': 0.65, 'p12_2': 0.51, 'p11_5': 1.12, 'p10_3': 0.74, 'p10_4': 0.78, 'p10_5': 0.67, 'p9_2': 0.93, 'p9_5': 1.19, 'p5_5': 0.84, 'p2_4': 0.75}   # 15-dic: ElevenLabs termina hablando; transcripción completa
GAP_MAX_POR_FRASE = {'p19_6': 0.77}   # 15-dic: pausa tras punto a propósito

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
            evitar_canales=["AdayCanarioWTF", "chrom3rat", "Lone Wolfhound", "Len Gamer Wolf"],
            evitar_videos=["h5zqBJI_5fg", "3Vdh21zrlDA", "ftRIp7ouPxg", "uMYd0QScrJ8", "7iDoVXGRweg", "gKOLoA_KZpU", "lDAxWegFQ_8",
                           "3S0r0PUo3uk", "-4TBRisM-D8", "rvozGK0Ko0s", "m51j9Byx_nI", "OnuM9c8iG4s", "elg-uRKlQXQ", "JQki7SY1ttA",
                           "Wl5oUzya-iM", "5qFFvJ1hHQQ", "tdeuqmatxWA", "vxkWD656jek", "J3kkLcWzE8o",
                           "7vmSCH6V6wo", "unV3EaTXltY", "t7Lc4xkXmtk", "yJq_ZhpU17o", "7Z37wYOqErc"]),   # 15-dic: Safari de Plik (no Point Lookout) · diapositivas de Dead Money · lore de Red Rock   # 15-dic §R71: webcam, mods, texto, letras, otro juego   # webcam fija · Tale of Two Wastelands · mods
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Fallout NV / 3 / 4 y sus DLC (armar_musica_ost.py)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] Buenos días, Yermo. Aquí Radio Yermo, y hoy la transmisión viene con advertencia.",
        "En New Vegas hay un casino que un millonario construyó para salvar a la mujer que amaba. Cuando descubrió que ella lo traicionaba, hizo que el ascensor solo pudiera bajar.",
        "En Fallout tres hay un pueblito muy amable, donde los viajeros entran a cenar, y no vuelven a salir.",
        "Y en Fallout cuatro hay un pueblo con un test de personalidad en la puerta. Y si tus respuestas no le gustan a ese pueblo, la siguiente parada es una alcantarilla.",
        "Hoy, los veinticinco lugares más perturbadores de Fallout. Nada de refugios: esos ya tuvieron su propio programa. Y casi todo está escondido en terminales y cintas que casi nadie lee.",
    ]},
    # ---------------------------------------------------------------- FALLOUT: NEW VEGAS (Kit Atlas)
    {"id": "p25", "frases": [
        "Número veinticinco. Bitter Springs.",
        "Hoy es un campo de refugiados de la RNC. Pero aquí vivía una tribu de los Grandes Khans.",
        "Murieron cuatro soldados de la RNC, y la RNC mandó a sus tiradores. Por mala información, dispararon contra todos: guerreros, niños y ancianos.",
        "Al suroeste del campo hay doce tumbas, seis a cada lado de un camino, una con un casco de púas de los Khans encima.",
        "Y la bandera de la RNC ondea al revés: la señal de auxilio.",
        "[deadpan] La RNC levantó un campo de refugiados encima de los refugiados que ella misma hizo. Eso sí es aprovechar el terreno.",
    ]},
    {"id": "p24", "frases": [
        "Número veinticuatro. La estación de rangers Charlie.",
        "Es una base de la RNC al suroeste de Novac, fortificada con caravanas apiladas. La primera vez que pasas, los rangers te saludan.",
        "Si vuelves después de ciertas misiones, están todos muertos. La Legión entró, los mató, y debajo de dos cadáveres de la primera sala escondió una mina.",
        "En el dormitorio dejó otra trampa: un cable, una escopeta bajo las literas apuntando a dos extintores viejos, y una mina de chapa delante.",
        "Y en la radio dejó una cinta: la Legión firma la masacre y avisa que se llevó a un rehén.",
        "Y una vez que se activa la misión, no hay forma de salvarlos.",
        "Jorge nos contó que fue a Quarry Junction en nivel cinco o seis, con un rifle de caza, y que le costó, pero acabó con ellos. Jorge, los rangers de Charlie tenían caravanas blindadas y no duraron ni una misión. A ti te deberían dar la base.",
        "[deadpan] La Legión no deja prisioneros. Deja minas, y una cinta para que sepas a quién darle las gracias.",
    ]},
    {"id": "p23", "frases": [
        "Número veintitrés. Black Mountain.",
        "Antes de la guerra era una estación militar que vigilaba los satélites de China. Después llegaron los supermutantes de Marcus, buscando un refugio para los suyos.",
        "Con los años, una nightkin inestable, Tabitha, se proclamó profeta, y Marcus se fue para no partir a su gente en dos.",
        "Tabitha convirtió la antena en una fortaleza, fundó su propio país, el Estado de Utobitha, y dio una orden: a cualquier humano se le mata nada más verlo.",
        "Y usa la antena para lo más perturbador de todo: transmite su propio programa de radio por medio Mojave.",
        "Raul, un mecánico necrófago, subió a ver por qué se cortaba su radio favorita. Lo capturaron, y ahora repara robots para Tabitha, amenazado de ejecución todos los días.",
        "ELYISUS nos saluda desde Jacobstown, y dice que somos su nuevo canal favorito de Fallout. Gracias, ELYISUS. Jacobstown es justo el pueblo que fundó Marcus al irse de esta montaña: tú vives en el final feliz de esta historia.",
        "[deadpan] Una emisora en lo alto de una montaña, que mata a sus oyentes. Nosotros solo te quitamos el sueño.",
    ]},
    {"id": "p22", "frases": [
        "Número veintidós. El Ultra-Luxe.",
        "Es el casino más elegante del Strip de New Vegas: trajes blancos, máscaras, y un restaurante donde no entras sin reservación.",
        "Lo dirige la Sociedad del Guante Blanco, una antigua tribu que firmó un contrato con el señor House. Ellos dejaban de comer gente, y él nunca revelaba cómo se llamaba su tribu antes.",
        "Su creador dijo que estaban inspirados en lo que es Las Vegas en el fondo: un depredador escondido detrás del lujo.",
        "En una misión opcional, uno de los miembros, Mortimer, planea servir carne humana en el banquete de la Sociedad. Y ya mandó secuestrar al donante.",
        "Federico nos llamó Señor New Vegas, y se suscribió. Gracias, Federico, el ascenso se acepta. Pero Mister New Vegas te cuenta lo bonito del Strip. Nosotros, lo que sirven en el Ultra-Luxe.",
        "[deadpan] Es el restaurante más caro de todo el Mojave, y su menú prometió no incluirte. Por contrato.",
    ]},
    {"id": "p21", "frases": [
        "Número veintiuno. El Campamento Searchlight.",
        "El día que cayeron las bombas, la policía de Searchlight desvió un convoy de residuos nucleares que venía de San Onofre, y lo guardó en el cuartel de bomberos del pueblo. Ahí se quedaron los contenedores, más de doscientos años.",
        "Siglos después, la RNC convirtió el pueblo en base. Y aprovechando un hueco en las patrullas, unos legionarios de Vulpes Inculta entraron al cuartel y abrieron los contenedores.",
        "Los legionarios murieron al instante, y casi todos los soldados se volvieron necrófagos o murieron por la radiación.",
        "Hoy las calles están llenas de soldados de la RNC necrófagos, que todavía llevan el uniforme.",
        "Emanuel nos escribió que no hay nada mejor que sintonizar Radio Yermo en el trabajo. Gracias, Emanuel. Solo te pido que tu trabajo no sea en un cuartel de bomberos de Searchlight.",
        "[deadpan] La Legión no tiene armas nucleares. Pero sabe dónde las dejó la policía.",
    ]},
    {"id": "p20", "frases": [
        "Número veinte. La Villa de la Sierra Madre.",
        "Era la ciudad de los empleados de un casino de lujo. Pero el contratista, un tal señor Yesterday, estafaba al dueño: materiales baratos y cero medidas de seguridad.",
        "Los edificios eran de arena pegada con saliva y pegamento, y cuando hubo accidentes, los jefes destruyeron los informes médicos.",
        "Y había algo peor que el dueño no sabía. A cambio de su tecnología, los ejecutivos de Big MT usaron la Sierra Madre como campo de pruebas, y a sus trabajadores como cobayas.",
        "Cuando la ventilación barata se atascó, salió una nube roja: un tóxico experimental de Big MT. Les dieron trajes que nadie había probado, el polvo corroyó los cierres, y los hombres quedaron sellados adentro. Salieron cortándolos con cuchillos de carne.",
        "De esos trajes y de esa nube sale la gente fantasma que te persigue por la Villa.",
        "[deadpan] Una ciudad de lujo hecha de arena, saliva y cobayas. Lo único que sobraba en la Villa eran los cuchillos.",
    ]},
    {"id": "p19", "frases": [
        "Número diecinueve. Hopeville, en la Divisoria.",
        "Era un pueblo rodeado de silos nucleares, sobre un terreno que temblaba seguido.",
        "El Ejército hizo un trato con Big MT: usar Hopeville como campo de pruebas del control del clima. Y a la gente de la zona, como cobayas.",
        "Y a los obreros que protestaban, los mandaban a Big MT como sujetos de prueba.",
        "Siglos después, un mensajero entregó un paquete en Hopeville. Llevaba los códigos de lanzamiento. Los misiles estallaron dentro de sus silos sellados, y los temblores borraron la comunidad entera. Ese mensajero eras tú.",
        "Hoy la Divisoria es un cañón de tormentas que les arrancan la piel a los hombres marcados. Lo rojo que ves en ellos es músculo.",
        "Ranger de desierto nos contó que los que más le costaron fueron el coronel Royez y Gaius Magnus, los dos de este cañón, y que lo volvería a hacer. Ranger, la Divisoria es el lugar más castigado del Mojave, y tú quieres volver de vacaciones.",
        "[deadpan] Un pueblo que se llamaba Esperanza. Y lo borró un paquete que tú entregaste.",
    ]},
    {"id": "p18", "frases": [
        "Número dieciocho. Nipton.",
        "Todos ven las cruces y el pueblo quemado por la Legión. Casi nadie sabe que el pueblo lo vendieron.",
        "El alcalde, Joseph B. Steyn, servía a los soldados de la RNC de noche, y a los Powder Gangers de día. Un tal señor Fox le ofreció ocho mil chapas por reunirlos a todos a la vez. El señor Fox era Vulpes Inculta.",
        "Steyn tenía un escondite listo para huir hacia el oeste. La Legión lo sacó a rastras con todos los demás, y lo quemó vivo en la pila de neumáticos.",
        "Luego vino la lotería: a unos los decapitaron, a otros los crucificaron, a otros los esclavizaron, y al segundo lugar, Boxcars, le rompieron las piernas a martillazos.",
        "Vulpes te dice que nadie se resistió. Pero en el pueblo hay al menos cinco legionarios muertos, y armas junto a los vecinos. Así que el pueblo de Nipton sí se defendió.",
        "[deadpan] Vendió su pueblo por ocho mil chapas. Y la Legión le pagó con lo único que no se puede gastar: un lugar en la pila de neumáticos.",
    ]},
    {"id": "p17", "frases": [
        "Número diecisiete. El Fuerte de César, en Fortification Hill.",
        "Tras perderlo en la primera batalla de la presa Hoover, la Legión volvió y levantó una fortaleza de chapa, con campos de tiendas rojas.",
        "Solo se llega en la balsa de Cottonwood Cove.",
        "En el centro del campamento hay una arena: un foso de chatarra donde esclavos y soldados capturados de la RNC pelean a muerte, para divertir a los legionarios.",
        "Y entre las tiendas hay un soldado de la RNC crucificado.",
        "Y lo más perturbador no se ve. Debajo de esa misma colina, en la vieja estación meteorológica, el señor House escondió en secreto un búnker lleno de securitrones. El líder de la Legión vive encima del ejército que puede acabar con él, y no lo sabe.",
        "[deadpan] Conquistó medio continente, y no se le ocurrió revisar el sótano.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. El casino Sierra Madre.",
        "Frederick Sinclair construyó una villa, un casino y, en el sótano, una cámara acorazada casi imposible de abrir. Era su refugio para sobrevivir al fin del mundo con la mujer que amaba, la cantante Vera Keyes.",
        "Pero Vera planeaba robarle su fortuna con Dean Domino, y Sinclair lo descubrió.",
        "Hizo que el ascensor de la cámara solo pudiera bajar, y reprogramó los hologramas para que nunca llegara ningún rescate. Después Vera le confesó todo, y él quiso deshacerlo. Ya era tarde.",
        "En su terminal dejó escrito: la puerta está sellada, ni la voz de Vera la abrirá. La noche de la gala alzaré mi copa y susurraré: Fortunato.",
        "Fortunato es el hombre al que emparedan vivo en un cuento de Edgar Allan Poe.",
        "[deadpan] Construyó el lugar perfecto para sobrevivir al fin del mundo, y lo usó para que nadie sobreviviera.",
    ]},
    # ---------------------------------------------------------------- FALLOUT 3
    {"id": "p15", "frases": [
        "Número quince. El laboratorio de experimentos de la nave nodriza Zeta, en Fallout tres.",
        "En la nave hay veinticinco grabaciones de humanos abducidos. La más antigua es de Andrew Endicott, secuestrado en Salem en mil seiscientos noventa y siete, y se le oye entre descargas eléctricas.",
        "En otra, una niña, Sally, pregunta dónde están su mamá y su papá. En otra, alguien dice que no siente las piernas, y pregunta qué le hicieron a Frank, entre gruñidos.",
        "Las abominaciones que te atacan dentro de la nave son híbridos de humano y alienígena. En el laboratorio hay dos sobre mesas de operaciones, y a una le falta una pierna.",
        "Y en el laboratorio de criogenia diseccionan vivos a los abducidos congelados.",
        "[deadpan] Casi seiscientos años secuestrando humanos para estudiarlos. Y siguen sin entender por qué gritamos.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. The Pitt, en las ruinas de Pittsburgh.",
        "Ahí hay esclavos con collares, trabajando en una acería para unos asaltantes.",
        "Lo que el juego no te cuenta de frente es quién la arrasó primero. Hacia dos mil doscientos cincuenta y cinco, una expedición de la Hermandad del Acero casi exterminó a la población para llevarse su tecnología. Los de ahí la llaman la Plaga.",
        "La ordenó Owyn Lyons, el mismo Elder Lyons de Fallout tres, cuando todavía era paladín estelar. Y Ashur, el jefe de The Pitt, era un iniciado de esa expedición, al que la Hermandad dejó atrás.",
        "Ahí, uno de cada cinco habitantes termina convertido en trog. Y según Sandra, de la gente de Ashur, casi todos los niños que nacen ahí degeneran en semanas.",
        "[deadpan] Los héroes de la Hermandad saquearon The Pitt antes que los esclavistas. Los esclavistas, por lo menos, se quedaron.",
    ]},
    {"id": "p13", "frases": [
        "Número trece. La Torre Tenpenny.",
        "Una torre de lujo al oeste de Washington, donde los ricos del Yermo Capital viven protegidos, y donde a los necrófagos no los dejan entrar.",
        "Afuera, un necrófago, Roy Phillips, quiere entrar a la fuerza. Y si eres paciente y convences a todos de vivir juntos, la misión termina con el final más pacífico del juego: humanos y necrófagos, compartiendo la torre.",
        "Vuelve unos días después. Los humanos ya no están.",
        "Según los nuevos vecinos, hubo un desacuerdo, y Roy decidió sacar la basura. Los humanos están en el sótano: masacrados, saqueados y desnudos.",
        "[sarcastic] El acuerdo de paz más exitoso del Yermo Capital. Duró exactamente lo que tardaste en irte.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. El sótano quemado de una casa en ruinas, en Point Lookout.",
        "Debajo hay una cueva que rompe tumbas: los ataúdes salen de las paredes, y hay tótems hechos con restos humanos.",
        "Al fondo, sobre un altar, está el Krivbeknih, un libro, metido en un cuenco de sangre.",
        "Junto al libro hay un cuerpo mutilado, rodeado de estimulantes. No eran para curarlo: lo mantuvieron vivo lo más posible, mientras lo torturaban hasta la muerte.",
        "Ahí abajo se oyen unos susurros. Son los mismos que se oyen en otro lugar de esta lista.",
        "Y si le das el libro a Obadiah Blackhall, lo encuentras rezando en un altar bajo su casa, junto al vecino que acaba de decapitar.",
        "[deadpan] Le pusieron estimulantes para que durara más. Es la única vez que un estimulante empeora las cosas.",
    ]},
    {"id": "p11", "frases": [
        "Número once. El pueblito de Andale, en el Yermo Capital.",
        "Está al sur, sin marcador en el mapa, con casitas limpias y vecinos amables, como de mil novecientos cincuenta, donde los vecinos siempre te invitan a quedarte a comer.",
        "Son cuatro familias que sobrevivieron a la guerra en refugios caseros. Cuando se acabó la comida, empezaron a cazar viajeros.",
        "Lo justifican con su propia versión del cristianismo y del amor a la familia. Nadie se casa fuera de las cuatro familias, así que después de doscientos años todos son parientes, y cada boda queda más cerca de casa.",
        "El viejo Harris te lo dice de frente: la gente entra aquí, y no vuelve a salir.",
        "Mike volvió a ponerse el mono del refugio para recorrer el Yermo Capital con Albóndiga. Gracias, Mike. Un consejo: si pasas por Andale, Albóndiga se queda afuera. Por su seguridad.",
        "[deadpan] Doscientos años de recetas familiares. Y todas llevan visitantes.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. El Edificio Dunwich.",
        "Era la oficina de una empresa de taladros, Dunwich Borers. Recuerda ese nombre. Un dictáfono grabó ahí, el día de las bombas, solo un zumbido grave, hasta apagarse.",
        "Y en dos mil ciento treinta y cuatro, otro registro en el mismo edificio: por Dios, sangraron tanto, pero lo mantuve limpio.",
        "Un mes después: mi piel, apenas me queda. Ya soy uno de ellos. Ug-Qualtoth ha vuelto.",
        "Adentro hay pasos encima de ti, sin nadie, y puertas que se abren solas. Y junto a un obelisco, una voz repite un nombre: Alhazred, el autor del Necronomicón en los cuentos de Lovecraft.",
        "Odyn tiene miles de horas en todos los Fallout, y dice que aun así se sigue sorprendiendo. Gracias, Odyn. Apuesto a que nunca pusiste a sonar la grabación de dos mil ciento treinta y cuatro.",
        "[deadpan] El edificio grabó el fin del mundo, y luego siguió grabando. Ojalá se hubiera quedado sin pilas.",
    ]},
    # ---------------------------------------------------------------- FALLOUT 4
    {"id": "p9", "frases": [
        "Número nueve. La Mansión Croup, en Fallout cuatro.",
        "Una mansión en Nahant, llena de necrófagos salvajes. Casi todos disparan y se van, pero la historia está en un terminal.",
        "Su dueño, Theodore Croup, escribió en febrero de dos mil setenta y ocho: encerré al resto de la familia en el sótano y escondí la llave. No pude matarlos. Son monstruos, pero ahí dentro está mi tía Belinda.",
        "La familia debía una fortuna, y él había rezado por algo que borrara la deuda. Llegaron las bombas. Él se volvió necrófago, pero conservó la cabeza, y decidió que, sin deuda, la familia volvería a la cima.",
        "Su última entrada: cientos de años, y no me puedo morir. Quizá mi primo James ya distingue un tenedor de ensalada.",
        "Marco nos ve a la una de la mañana, y no se duerme hasta terminar el video. Marco, el señor Croup lleva doscientos años sin poder morirse y sigue en la lección del tenedor. Tú, por lo menos, ya vas en el número nueve.",
        "[deadpan] Pidió algo que borrara la deuda, y el universo se lo concedió. Con intereses.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. La Galería Pickman.",
        "En el North End de Boston hay una galería de arte. Su artista, Pickman, es un asesino en serie de asaltantes, y pinta las caras de horror de sus víctimas.",
        "Los cuadros son doce, y están pintados con sangre. En el sótano, delante del cuadro de un ojo enorme, todavía hay una lata llena.",
        "Eligió la casa porque debajo hay túneles de contrabando. Ahí abajo expone esculturas hechas con cadáveres.",
        "En cada cuerpo deja una tarjeta de visita, burlándose. Por eso la banda de asaltantes que encuentras adentro vino a vengarse.",
        "Es un homenaje a un cuento de Lovecraft, El modelo de Pickman, donde el pintor tampoco inventaba nada: pintaba del natural.",
        "[deadpan] Un artista que trabaja con materiales locales. Muy locales.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. La Mansión Misteriosa Grandchester, en Nuka-World.",
        "Es una atracción de terror para turistas. Pero la historia que cuenta el recorrido no es de mentira.",
        "Lucy Grandchester, la hija de la familia, supuestamente fue poseída y asesinó a sus padres. La internaron, escapó, y poco después de cumplir dieciocho años apareció muerta en el ático de la casa.",
        "Las placas cuentan que la policía se llevó de su cuarto cuchillos, huesos de animales y un diario en clave que nadie descifró. Y hay puertas que se abren a paredes lisas, para confundir a los espíritus.",
        "Y en el sótano, detrás de una puerta cerrada, hay seis cadáveres de comerciantes. Esos no son parte del recorrido.",
        "Zeonic nos corrigió: dice que exageramos con Nuka-World, porque aunque Preston te odie, te sigue dando misiones, y admite que eso lo hace parecer bipolar. Zeonic, tu defensa es que el líder de los Minutemen te desprecia y aun así te manda a otro asentamiento. Eso no desmiente nada. Eso es Preston.",
        "[deadpan] La única atracción de Nuka-World donde la historia de terror es lo más tranquilo del recorrido.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. Med-Tek Research.",
        "Cuando el director recibió el aviso del ataque nuclear, cerró el edificio para que no escapara ningún patógeno. Y el protocolo autorizaba fuerza letal contra cualquiera que intentara salir.",
        "Bueno, contra casi cualquiera. En el terminal aparece otra orden activada: procedimiento de evacuación de ejecutivos.",
        "En los sótanos había una prisión enorme, con docenas de sujetos de prueba. Solo escapó uno.",
        "Y en los informes de ventas: Mentats, veinticuatro por ciento más en distritos escolares. Y el costo de conseguir sujetos de prueba había subido treinta y seis por ciento.",
        "[deadpan] Vendía drogas en las escuelas y encerró a sus empleados para salvar a los jefes. Lo raro es que no le dieran un premio.",
    ]},
    {"id": "subs", "frases": [
        "[deadpan] Interrumpimos la transmisión. Esta radio ya pasó los dos mil oyentes suscritos.",
        "Si llegaste hasta aquí después de veinte lugares así, suscribirte es lo menos perturbador que vas a hacer hoy. Quedan cinco, y el número uno junta dos juegos en un mismo agujero.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. Covenant.",
        "Un pueblo amurallado, con casas que parecen de antes de la guerra y vecinos sonrientes. Para entrar, tienes que responder un test.",
        "El test SAFE. Oficialmente, es para no dejar pasar a indeseables. En realidad, busca sintéticos del Instituto. Y tú no lo puedes reprobar, aunque quieras.",
        "A los visitantes que el test marca como probables sintéticos, los secuestran y los bajan a unas alcantarillas cercanas, el Complejo. Ahí los interrogan, los torturan y los matan, para comprobar si el test acertó.",
        "Y el test falla. Por cada sintético que encuentra, señala a cuatro o cinco personas que no lo son. Las cosas de los secuestrados las vende la tienda del pueblo, con precios bajos a propósito, para atraer a más viajeros.",
        "Drackmack nos escribió que, curiosamente, no ha cometido ni uno solo de los errores que contamos. Drackmack, en Covenant alguien que contesta todo perfecto es justo lo que bajan a la alcantarilla. Ve practicando cómo equivocarte un poquito.",
        "[deadpan] Es el pueblo más limpio de toda la Commonwealth. Claro, porque todo lo sucio lo guardan en la alcantarilla.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. HalluciGen.",
        "Una empresa de Boston que probaba sus productos con voluntarios humanos. El procedimiento de ingreso pide que llenen los formularios del doce A al doce H. ¿Y para qué hacen falta tantos formularios? Para dar tiempo a que hagan efecto los sedantes del agua.",
        "En la agenda de un jefe: doce y media, revisión del protocolo de sujetos humanos con el Comité de Ética. Y entre paréntesis: ¿ofrecer agua?",
        "En la prueba de un producto, tres de tres sujetos recibieron dosis letales de radiación. Y después de cada prueba: llevar a los invitados importantes a una presentación de marketing, y limpiar del laboratorio sujetos, sangre y fluidos.",
        "Doscientos años después, una fuga de su gas hace que los Gunners que se metieron ahí se maten entre ellos.",
        "[deadpan] Sedaban hasta al Comité de Ética. Hay que reconocerles algo: eran muy constantes.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. El laboratorio de FEV del Instituto.",
        "De este laboratorio sale la mayoría de los supermutantes de la Commonwealth. Padre siguió con el proyecto, aunque llevaba más de diez años sin dar resultados.",
        "Las fichas de los sujetos están en un terminal. CM ciento cincuenta y uno: desechado. CM ciento cincuenta y tres: marcado, desechado. CF ciento noventa y nueve, una mujer de veintitantos: crecimiento excesivo, agresividad. Eliminada.",
        "Dos sujetos murieron sin querer en algo que llaman el Incidente Cinco. La orden: borrar sus datos de los informes.",
        "Virgil, uno de los científicos, dejó escrito: siempre lo mismo, ¿por qué insistimos? Y su última entrada la censuró el director.",
        "[deadpan] El Instituto dice que construye el futuro de la humanidad. Y cuando el experimento no le sale, lo tira a la Commonwealth.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. La guarida del Mecanista.",
        "Debajo de un centro de ventas de RobCo hay una instalación que hicieron juntos RobCo, General Atomics y el Ejército. Era una prisión.",
        "A los presos les extirpaban el cerebro, les borraban la memoria y los metían en robots. Los cerebrobots.",
        "Los presos venían de cárceles civiles, y un militar escribió sobre el bloque de celdas: no tienen ni idea de lo que les va a pasar. Los extractores funcionaban día y noche, durante semanas.",
        "En el terminal de extracción, un técnico cuenta que era el cumpleaños de un compañero, Halsti. Agarraron uno de los cerebros extraídos, lo cubrieron de betún de pastel... y la cara que puso al morderlo.",
        "Un empleado de limpieza dijo que llevar los restos al horno le parecía mal. El técnico respondió que a él no le molestaba.",
        "[deadpan] Doscientos años después, los cerebrobots siguen trabajando. Y ninguno se acuerda de su cumpleaños.",
    ]},
    {"id": "p1", "frases": [
        "Número uno. Dunwich Borers.",
        "¿Te acuerdas del Edificio Dunwich, el número diez? Era la oficina de esta empresa. Y esta es su cantera, en Fallout cuatro.",
        "La empresa decía que sacaba mármol. No buscaba piedra: cavaba para llegar a un templo antiguo, de dioses olvidados. Y sus cuatro jefes de estación muy probablemente fueron sacrificados. Siguen ahí abajo, convertidos en necrófagos.",
        "En los terminales: barandillas pendientes después de varias caídas mortales, y una nota de la empresa para el día de campo de las familias: si traen niños, vigílenlos cerca del borde, para no repetir el incidente del año pasado.",
        "Al abrir una puerta tienes una visión: un culto, alrededor de un altar. En los archivos del juego, el hombre del altar se llama el Carnicero.",
        "Y aquí se cierra el círculo: el libro de Point Lookout se destruye en el obelisco del Edificio Dunwich, la oficina de esta cantera. Dos juegos, tres lugares, y la misma empresa, excavando hacia lo mismo.",
        "[deadpan] El día de campo de la empresa tenía una sola regla: vigilar a los niños cerca del borde. Lo que había en el fondo, eso nadie lo vigiló.",
    ]},
    {"id": "cierre", "frases": [
        "Esos son los veinticinco. Ahora cuéntame en los comentarios cuál de estos lugares pasaste de largo, sin saber lo que había adentro.",
        "Y si te gustan los lugares que esconden algo debajo, en Crónicas de Tamriel bajamos a lo que Skyrim no te cuenta. Allá también hay libros que es mejor no abrir.",
        "Todos los comentarios se leen, y los mejores salen en la próxima transmisión.",
        "[deadpan] Esto fue Radio Yermo. Suscríbete, y si una familia muy amable de Andale te invita a cenar, di que ya comiste.",
    ]},
]

# ------------------------------------------------------------------ filtro de radio (modo B, nucleo/voz_fx.py → mezcla)
VOZ_FX_DEFECTO = "tinte"                     # los datos: narrador cerca del micrófono con un toque de radio
VOZ_FX = {"intro_0": "radio+sintonia", "subs_0": "radio+sintonia", "subs_1": "radio",
          "cierre_3": "radio+sintonia"}
for _e in ESCENAS:                            # el remate de cada puesto sale por la radio del Yermo
    if _e["id"].startswith("p") and _e["id"][1:].isdigit():
        VOZ_FX[f"{_e['id']}_{len(_e['frases']) - 1}"] = "radio"
