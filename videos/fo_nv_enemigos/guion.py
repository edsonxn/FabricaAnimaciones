# -*- coding: utf-8 -*-
"""GUION — «15 ENEMIGOS ocultos de New Vegas que casi nadie vio» (Radio Yermo, 7.º largo, 10-dic-2026).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Radio Yermo); receta y voz de `videos/fo_enemigos_ocultos/guion.py`
(lista) y Kit Atlas Pip-Boy como `videos/fo_mojave_despues/` (sesión vinculada; pedido en ESTADO.md § «Tomas Atlas (pedido)»).
Datos: `investigacion.md` (Fallout Wiki EN = tablas del GECK, Nukapedia ES para los nombres; URL de cada dato). Mr. New Vegas = IA de
House: fallout.fandom.com/wiki/Mr._New_Vegas (blog de Bethesda; el juego nunca lo dice) — cotejado en el hilo el 10-dic.
Nombres en español (Nukapedia ES): Rey acechador del lago, Supervisora, Geco de fuego legendario, Roedor de tamaño poco corriente,
Hormiga gigante reina, Espécimen 73, Reina excarvadora, Acechador nocturno legendario, Mutascorpius reina (la wiki ES llama así al
de NV), Arnés de lesiones maestro del Y-17, Atracadoras de Maud, El fantasma de Ella, Royez, Gaius Magnus; rasgo «Yermo Salvaje»
(Wild Wasteland); «la Divisoria» como en fo_enemigos_ocultos. Sin nombre ES confirmado → en inglés: Ironbelly. Lugares en inglés
como salen en el Pip-Boy de NV (Guardian Peak, Fire Root, Bloodborne Cave, Cerulean Robotics, Long 15, Dry Wells, Ghost Den).
NO REPETIR (ya en fo_enemigos_ocultos): cazador legendario (solo comparación), Stripe, Gabe, sanguinario legendario, Rawr, tochomosca.
La voz NO cita fuentes; lo de Josh Sawyer va parafraseado («algo así»).
Comentarios (R18/R46/R50, ≤ 10 d al 13-dic, ninguno usado antes, uno por autor; tarjetas dentro del punto, sin anunciar pausa):
gracias @krisalonzo4643 (Ugx3M909ohFE_0VyAA14AaABAg) · @TITANEX-ju7wl (UgytrLOxkDRGUyDYVM94AaABAg) ·
@brunomarticorena8061 (UgzcmKGNN8MKVDo0UKV4AaABAg) · @darwinleonardomartinezcara9217 (UgzsTGUSw3_URd5URvh4AaABAg) ·
@mekatemeoperoteamo (Ugx_UVJAi5Z4QYwcjDp4AaABAg, pidió el Fantasma de Ella) · @DRIVERxPRx422 (Ugwtl_H2CsaOF80myOt4AaABAg, viene de Tamriel)
burla @Clfontana (UgxdE_NaddoB9FC8szl4AaABAg) · @joeljosuelopezchanaga7047 (UgxQGm7PnB2lGdprCjd4AaABAg) ·
@antoineeduardopozogonzalez1486 (UgzCnvCAvsY1nHOmnxp4AaABAg). FUERA: @belmont4559 (nido, 1-dic = 12 días al publicar).
Suscripción con la cifra real (`yt metricas` 10-dic: 1 610 suscriptores; 3 982 de 133 620 vistas de suscritos = 3 %), redactada
distinta a Commonwealth. Promo de canal propio AL FINAL (R06): Crónicas de Tamriel. Guion atemporal (R61).
"""

TITULO = "15 ENEMIGOS ocultos de New Vegas que casi nadie vio"
ARCHIVO = "fo_nv_enemigos"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {}
CER_MAX_POR_FRASE = {'p15_0': 0.035, 'p13_0': 0.035, 'p13_5': 0.025, 'p12_4': 0.03, 'p10_5': 0.035, 'p6_4': 0.03, 'p5_0': 0.025, 'p4_3': 0.025, 'p3_1': 0.025, 'p3_2': 0.045, 'p3_6': 0.022, 'p2_0': 0.032, 'p2_2': 0.027, 'p1_1': 0.025, 'p1_2': 0.022}   # 10-dic: nombres y números que Whisper escribe distinto (Gecko, 15, Kathy Clara, BeatMT); oídas completas
TAIL_MAX_POR_FRASE = {'p12_4': 0.75, 'p10_5': 0.55, 'p7_2': 1.06, 'p6_4': 0.7, 'p4_3': 0.74, 'p3_1': 0.8, 'p3_2': 0.9, 'p2_2': 0.67, 'p1_1': 0.9, 'p1_2': 0.77}   # 10-dic: ElevenLabs termina hablando; transcripción completa

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={},
    yt=dict(sufijo="Fallout New Vegas", min_s=40, max_min=240, alto=1080,
            evitar_canales=["AdayCanarioWTF", "chrom3rat", "Lone Wolfhound"]),   # webcam fija · Tale of Two Wastelands · mods
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de New Vegas y sus DLC (armar_musica_ost.py)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] Buenos días, Mojave. Aquí Radio Yermo, transmitiendo desde la antena de Black Mountain, con el volumen bajo para no despertar a nadie.",
        "En New Vegas hay un coronel de la RNC con una cabeza de oso disecada en la armadura. Y solo existe si tú le lanzas misiles nucleares a la RNC.",
        "En una colina del norte hay tres alienígenas. El capitán lleva un bláster alienígena, y no sabe usarlo.",
        "Y en un cañón de Utah vive un oso en llamas que se multiplica cuando le disparas. El director del juego dijo que no todo lo que ves de ese oso es real.",
        "Hoy, quince enemigos ocultos de New Vegas y sus expansiones. Ninguno repetido de nuestra primera lista, y casi nadie los vio.",
    ]},
    {"id": "p15", "frases": [
        "Número quince. El rey acechador del lago.",
        "En Guardian Peak, junto al lago Mead, hay unas cuevas que no pertenecen a ninguna misión. Casi nadie las recorre hasta el final.",
        "Al fondo, en una sala llena de nidos de huevos, está el rey de los acechadores del lago. Nivel dieciocho, trescientos puntos de vida y setenta de daño por golpe.",
        "Y tiene un detalle raro: cuando lo matas, los demás acechadores de la cueva entran en frenesí y se atacan entre ellos.",
        "[deadpan] Muere el rey, y la corte se pelea por el trono. Lo más humano que vas a ver en el Mojave.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. La Supervisora del Refugio treinta y cuatro.",
        "El Refugio treinta y cuatro, al suroeste de la Base Nellis, está inundado de radiación, y casi nadie lo recorre entero.",
        "En el despacho del supervisor, sobre una plataforma con dos torretas debajo, te espera ella: una necrófaga salvaje de color naranja, mezcla de resplandeciente y segador.",
        "Tiene novecientos puntos de vida, más que cualquier otro necrófago del Mojave. Lanza explosiones de radiación, y por cada diez rads que absorbe, se cura un punto.",
        "[sarcastic] Doscientos años después, sigue en su despacho. Nadie en el Mojave se toma tan en serio su trabajo.",
    ]},
    {"id": "p13", "frases": [
        "Número trece. El geco de fuego legendario.",
        "Al sur del mapa, cerca de la mina Searchlight East, está la caverna Fire Root. Ninguna misión te lleva ahí.",
        "Dentro vive uno de los cinco legendarios del juego: un geco de fuego que mide el doble que los normales. Nivel veinticinco, trescientos ochenta y cinco puntos de vida, y un mordisco de ciento quince.",
        "Escupe fuego, y si lo matas, ocho de cada diez veces suelta su piel. En la misma cueva hay escondido un gnomo de jardín malvado.",
        "Antoine nos dejó su reseña de Fallout cuatro: tres emojis de asco. En un video de Fallout cuatro, que abrió él solito. Eso no es odio, Antoine. Eso es una relación tóxica.",
        "[deadpan] El geco es el jefe de la cueva. Pero el gnomo es el que da miedo.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. Los roedores de tamaño poco corriente.",
        "Solo existen si al crear tu personaje elegiste el rasgo Yermo Salvaje, Wild Wasteland en inglés. Sin él, nunca los vas a ver.",
        "Viven en la cueva Broc Flower y en las alcantarillas de New Vegas: ratas gigantes de una vez y media a dos veces más grandes. Nivel doce, ciento veinticinco puntos de vida, y un mordisco de cincuenta.",
        "Son un homenaje a la película La princesa prometida, donde unas ratas enormes atacan en el pantano de fuego.",
        "Kris nos contó que acaba de comprar Fallout tres y New Vegas, y que siempre había querido jugarlos. Kris, cuando crees a tu mensajero, marca Yermo Salvaje. Ya sabes lo que te espera en las alcantarillas.",
        "[deadpan] El Yermo ya tenía ratas gigantes. A alguien en el estudio le parecieron pequeñas.",
    ]},
    {"id": "p11", "frases": [
        "Número once. La hormiga gigante reina.",
        "Al sur del campamento McCarran, a pocos minutos de la Franja, hay una granja en ruinas con un hormiguero. Casi nadie entra.",
        "Abajo vive la única reina del juego, la criatura más grande de todo el Mojave. Nivel diecisiete, cuatrocientos cincuenta puntos de vida, y un aliento de fuego que te sigue quemando cinco segundos.",
        "Y suelta algo que ningún otro bicho tiene: feromonas de hormiga reina.",
        "TITANEX escribió que es una belleza ver un canal que hace contenido de calidad, y lo firmó con un emoji de cigarrillo. TITANEX, gracias. Ese cigarrillo va directo a la colección del sanguinario mítico.",
        "[deadpan] La criatura más grande del Mojave vive debajo de una granja, a un paseo de los casinos. El mercado inmobiliario del Yermo no tiene lógica.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. El Espécimen setenta y tres, en Old World Blues.",
        "En Big MT, al fondo del laboratorio de empalme de ADN Pepsinae Z catorce, detrás de unas puertas dobles, hay un cazador encerrado.",
        "En nuestra primera lista contamos el cazador legendario, con cuatrocientos puntos de vida. Este tiene seiscientos setenta y cinco. Nivel cincuenta, y más rápido.",
        "Al lado guarda una mejora para el autodoc, el implante M cinco. Y si lo matas, suelta la pieza con el nombre más largo del Yermo: un oscilador triradial de valencia atómica.",
        "De esa primera lista, Clfontana nos corrigió que el Red Death de Far Harbor no es una misión oculta. Clfontana, nadie dijo misión oculta. Dijimos enemigo oculto. Y lo escondimos tan bien, que lo escuchaste y aun así te lo perdiste.",
        "[sarcastic] Los científicos de Big MT crearon al cazador perfecto, y lo dejaron detrás de una puerta. Es lo único sensato que hicieron.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. La reina excarvadora, en Lonesome Road.",
        "En la Divisoria, al noroeste de la torre Sunstone, está la Cueva del Abaddon. Mucha gente nunca terminó esta expansión, y todavía menos entró a esa cueva.",
        "Ahí vive la única reina de los excarvadores. Nivel cuarenta y cinco y cuatrocientos setenta y cinco puntos de vida.",
        "Pero lo que asusta es el golpe: ciento setenta y cinco de daño. Suficiente para matar a un sanguinario.",
        "[deadpan] Abaddon es el nombre del ángel del abismo en la Biblia. Nadie puede decir que no avisaron.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. El acechador nocturno legendario.",
        "En Bloodborne Cave, entre las rocas rojas al este del búnker de la Hermandad del Acero, al fondo de la cueva, junto a una hoguera, hay una llave. Y lo hay a él.",
        "Es el legendario con menos vida del juego, doscientos cincuenta puntos. Pero muerde a cien, y su veneno te debilita durante un minuto entero.",
        "Y tiene algo que ningún otro legendario: si tienes la ventaja Amigo de los animales, no te ataca.",
        "[sarcastic] El legendario más peligroso del norte, y basta con caerle bien. Ojalá funcionara igual con la Legión.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. La Mutascorpius reina, y su nido.",
        "Al sur de la parada de Nipton Road, en el lecho seco, hay un agujero en el suelo que no aparece en tu Pip-Boy. Ni marcador, ni nombre.",
        "Es una madriguera, y abajo vive una mutascorpius reina, más grande que un Corvega. Solo hay dos en todo el Mojave: esta, y otra que sale en el parque de bomberos de Searchlight durante una misión.",
        "Y ahora lo gracioso. Tanto tamaño, y es de nivel nueve, con doscientos puntos de vida. Eso sí, su picadura te envenena diez segundos.",
        "Hablando de escorpiones. Joel nos escribió que los mutascorpios albinos de la primera lista no deberían contar como raros. Joel, tienes razón a medias: a nivel alto salen por todas partes, si compraste Broken Steel. Sin esa expansión hay cero. Y en New Vegas, también cero.",
        "[deadpan] Raro no es, Joel. Exclusivo, sí. Como tu razón, que sí la tienes, pero solo si pagas la expansión.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. Ironbelly, en Old World Blues.",
        "En la estación meteorológica X diecisiete de Big MT hay un Señor Agallas con nombre propio, que nadie te anuncia.",
        "Nivel cincuenta, seiscientos setenta y cinco puntos de vida, un lanzallamas en un brazo y una pistola de plasma en el otro.",
        "Y es el único enemigo del juego que siempre suelta un arma rarísima: cinco hachas arrojadizas de inversión protónica.",
        "Bruno dijo que, para ser un canal nuevo, este video sí se escucha bien. Gracias, Bruno. Ironbelly también se escucha muy bien. Justo antes de prenderte fuego.",
        "[sarcastic] Un robot militar que guarda hachas para lanzarlas. En Big MT ni las armas tienen sentido.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. El arnés de lesiones maestro del Y diecisiete.",
        "En el centro de investigación X doce de Big MT, los pisos de abajo solo se abren con una mejora que consigues en otro laboratorio.",
        "Abajo camina un cadáver de antes de la guerra: el señor Harris, metido en un arnés médico que se mueve solo.",
        "Harris se atragantó con una semilla de calabaza. El arnés tomó el control de su cuerpo, y atacó a sus compañeros.",
        "El que venía a detenerlo traía la pistola ciberperro K nueve mil, la que dispara ladridos. Se resbaló, y la soltó. Ahora la lleva el cadáver.",
        "[deadpan] Lo mató una semilla de calabaza, y lo resucitó su equipo médico. Big MT, en resumen.",
    ]},
    {"id": "subs", "frases": [
        "[deadpan] Interrumpimos la transmisión. Esta radio ya tiene mil seiscientos oyentes suscritos.",
        "Y aun así, de cada cien personas que la escuchan, noventa y siete no lo están. Si te sirve, un botón. Quedan cuatro, y el número uno no es de este planeta.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. Las atracadoras de Maud.",
        "Otra vez, solo con Yermo Salvaje. La primera vez que sales de Cerulean Robotics, en Freeside, te asaltan tres abuelitas.",
        "Con vestidos rosas de primavera, rodillos de amasar y navajas. Se llaman la malvada Maud, la rencorosa Ruth y la colérica Ida.",
        "Llevan encima chapas de los atracos anteriores. Y en los archivos del juego hay una cuarta abuela que recortaron: Catty Clara.",
        "Son un homenaje a un sketch de Monty Python, Hell's Grannies, las abuelas del infierno.",
        "Darwin nos defendió de los que se quejan de la voz de esta radio: dice que el locutor de Radio New Vegas también era una inteligencia artificial. Y tiene razón: Mr. New Vegas es una inteligencia artificial que creó el señor House. Gracias por la defensa, Darwin. En el Mojave, la radio nunca necesitó pulso.",
        "[sarcastic] Sobreviviste a la Legión, a los cazadores y a los sanguinarios. Y te asalta una abuela con un rodillo.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. El fantasma de Ella, en Honest Hearts.",
        "Mekate nos reclamó en la primera lista que faltó uno muy destacado: un oso yao guai envuelto en llamas. Tenía razón. Aquí está.",
        "En el cañón Zion, en la cueva Ghost Den, vive un yao guai que la tribu de los Sorrows teme. Solo lo enfrentas en una misión secundaria, Rito de iniciación, después de beber un té de datura sagrada.",
        "Nivel treinta y cinco, quinientos cincuenta puntos de vida, el cuerpo envuelto en llamas, y cuando le disparas, se divide en varias copias.",
        "La leyenda dice que una niña de los Sorrows murió en esa cueva antes de recibir su nombre, y la tribu cree que la niña y el oso son uno.",
        "Josh Sawyer, el director del juego, lo explicó algo así: el oso es real, pero todo lo que ves del oso, puede que no. Las llamas y las copias serían cosa de la datura.",
        "[deadpan] Mekate, tenías razón: el oso existe. Lo del fuego ya es cosa tuya y del té.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. El coronel Royez, en Lonesome Road.",
        "Al final de la expansión, Ulises te deja elegir: lanzar los misiles nucleares de la Divisoria, o no.",
        "Si los lanzas contra la RNC, en Long quince, entre los restos de tres vertibirds estrellados, aparece el coronel Royez, convertido en hombre marcado, con toda su unidad.",
        "Nivel cincuenta, setecientos noventa puntos de vida, un lanzaplasma, y una servoarmadura única, la Sierra Abrasada, con una cabeza de oso disecada. Y se regenera con la radiación del cráter.",
        "Y si los lanzas contra la Legión, su gemelo aparece en Dry Wells: el centurión Gaius Magnus, con la armadura de la Tribu ochenta y siete.",
        "[sarcastic] Dos jefes que solo existen si tú cometes un crimen de guerra. El Mojave sabe premiar las malas decisiones.",
    ]},
    {"id": "p1", "frases": [
        "Número uno. Los alienígenas del Mojave.",
        "Con el rasgo Yermo Salvaje, al norte de la granja Horowitz, en una colina, hay un platillo volador estrellado. Es igual a las naves de Mothership Zeta, la expansión de Fallout tres.",
        "Al lado esperan tres alienígenas. Dos de nivel quince, con rifles láser de triple haz, y su capitán, de nivel veinte y cuatrocientos puntos de vida.",
        "El capitán lleva un bláster alienígena y más de cien células de energía alienígena. Y no lo usa. Te dispara con una pistola láser.",
        "Son los únicos alienígenas del juego. No hablan, y no hacen ruido al caminar. Si matas al capitán sin que te vean, los otros dos se quedan mirándote, en silencio.",
        "Y aquí está la trampa: sin el rasgo, en esa misma colina hay cuatro mercenarios, y uno lleva un rifle Gauss único, el YCS ciento ochenta y seis. O los alienígenas, o el rifle. Nunca las dos cosas.",
        "[deadpan] Cruzaron la galaxia con el arma más poderosa del universo, y pelean con la pistola de repuesto.",
    ]},
    {"id": "cierre", "frases": [
        "Esos son los quince. Ahora dime en los comentarios cuántos encontraste tú, y si jugaste con Yermo Salvaje o sin él.",
        "DRIVER nos escribió que viene de tierras lejanas, llamadas Crónicas de Tamriel, para ser un nuevo oyente de la radio. Bienvenido, DRIVER. Y el camino es de ida y vuelta: si lo tuyo es Skyrim, en Crónicas de Tamriel contamos lo que el juego no te dice. Allá también hay osos, pero no arden.",
        "Todos los comentarios se leen, y los mejores salen en la próxima transmisión.",
        "[deadpan] Esto fue Radio Yermo. Suscríbete, elige Yermo Salvaje por lo menos una vez, y recuerda: si una abuelita te sonríe en Freeside, corre.",
    ]},
]

# ------------------------------------------------------------------ filtro de radio (modo B, nucleo/voz_fx.py → mezcla)
VOZ_FX_DEFECTO = "tinte"                     # los datos: narrador cerca del micrófono con un toque de radio
VOZ_FX = {"intro_0": "radio+sintonia", "subs_0": "radio+sintonia", "subs_1": "radio",
          "cierre_3": "radio+sintonia"}
for _e in ESCENAS:                            # el remate de cada puesto sale por la radio del Yermo
    if _e["id"].startswith("p") and _e["id"][1:].isdigit():
        VOZ_FX[f"{_e['id']}_{len(_e['frases']) - 1}"] = "radio"
