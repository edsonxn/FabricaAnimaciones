# -*- coding: utf-8 -*-
"""Runa Caída — «5 atrocidades de Midra que ENCENDISTE tú sin saberlo» (10-dic-2026). Ángulo «el jugador es el culpable»
(investigar-video 9-dic; dossier _investigacion/dossier.md, 5 de 5 con texto o mecánica del juego). Midra es la VÍCTIMA:
«atrocidades de Midra» = de su historia. N.º 5 los ancianos intocables (uvas = ojos; la Página de diario = la parada) ·
4 el artesano ciego (receta con Uva hinchada) · 3 la condena dorada (Jori, ejecutados, Espadón de Maldición) ·
2 «Resiste» (Nanaya, antorcha de columna, línea del Recuerdo que falta en español) · 1 lo encendiste tú (avisos + «Basta»).
Motor SECUENCIA YT + Kit Atlas ≤ 15 % y solo al inicio (Tierra Sombría: mapa base videos/er_messmer_atrocidades/mapas/sombras.jpg).
≈ 21-22 min. Voz «el Profeta» de ElevenLabs, PLANA. Sin patrocinio. OST oficial (audio/ost). Promo al final: Crónicas de Tamriel.
Nombres es-ES (canal): Casa parroquial de Midra · Bosque del abismo · Catacumbas de Luz Oscura · Jori, inquisidor anciano.
Citas en español con texto es-ES verificado ([EG]/[ES-wiki]): Exaltación del anciano, Uva hinchada, Página de diario arrancada,
Manual de artesano lunático, Llama frenética emergente, Lanza bastón con pinchos, Arcos dorados, Espadón de Maldición,
Cuerno dorado, Mano enloquecida (p3c, reserva 1 del dossier; invasión al sur del Sendero boscoso), Antorcha de Nanaya, Recuerdo, La llama frenética de Midra, «Basta… Nanaya» (pelea). Verificado SOLO en inglés
(la voz TRADUCE, la tarjeta enseña el original EN): «Remembrance of the Elder Inquisitor» sin usar (p3_2, Unused Content
de la wiki EN; nombre ES inexistente → la voz dice «un recuerdo sin usar, el del inquisidor anciano»), avisos de entrada de Midra, las dos almas varadas, «eternal agony».
VERIFICAR ANTES DE `voz`: (1) captura del juego en español del Recuerdo: que termine en «"Resiste".» SIN «La palabra era una
maldición» (p2b_3/p2b_4; si sí aparece, reescribir p2b_3-4) · (2) contar en el clip la fila de ejecutados: la voz NO dice «diez».
NO decir: que el artesano huyó (solo «dos manuales acabaron en el bosque») · de quién es la columna · embarazo de Nanaya ·
inquisidoras «frenetizadas» · dónde está cada alma varada · el final del Señor de la Llama, Melina, la Aguja, el sello de Morgott ·
Hyetta / qué es una uva Shabriri (ya en Sinluz) · Vyke (solo el pedido de Eddyson) · que Midra se decapita (solo «se arranca la estaca»).
Comentarios (R50; ninguno usado antes; críticas reales sin usar = 0 → sin contraburla): @Gomita2000-m7r (introb) ·
@RaulMusic-24 corrección JUSTA (introc: en Lugares la Capilla de la Espera se marcó en «El primer paso», atlas/tomas.py T1/T2) ·
@JesúsLiraSantos (introc, pedido) · @jhonatantitoramosllanos2848 (p5b, solo) · @aldoarauz6811 + @alanreynoso50 (p4b) · @Rafael_E_Nocte + @jotanovis (p2c) ·
@LuiffRod (cierre) · @benblackbear3861 + @keibercastellano1515 + @eddyson93 (cierreb, pedidos con broma a su favor).
Sonidos nombrados = tramo audible con `post` (§R17): p1 avisos de Midra al entrar · p1b «Enough… dearest Nanaya».
"""

TITULO = "5 atrocidades de Midra que ENCENDISTE tú sin saberlo"
ARCHIVO = "er_midra_atrocidades"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 80
# el Profeta (ElevenLabs God - Deep, Powerful). Corchetes SOBRIOS: nada de risas ni alegría (el usuario, 11-nov-2026).
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {"Miquella": "Miquéla", "Luiff": "Luif"}   # ElevenLabs = nombres TAL CUAL (voz.md 12-nov); solo se añade lo que se oiga mal

MEZCLA = dict()

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={f"scene-{n:03d}": (0.04, 0.075, 0.04, 0.0) for n in (7, 10, 16, 22, 23, 27, 32, 33, 46, 75, 98, 103, 115, 136, 148, 150)} | {f"scene-{n:03d}": (0.065, 0.0, 0.065, 0.13) for n in (64, 70, 84, 100, 101, 120, 123, 124, 141, 144)} | {f"scene-{n:03d}": (0.0, 0.0, 0.24, 0.24) for n in (40, 41)},   # subtítulos ingleses del juego abajo;   # 10-dic: marca «SHARVBITGAMING» arriba a la derecha (canal SBG IoGzrNv5NB0),
    yt=dict(sufijo="Elden Ring Shadow of the Erdtree", min_s=45, max_min=1500, alto=1080,
            evitar_canales=["Fextralife", "Lance McDonald", "IGN", "ConCon", "PowerPyx", "FP Good Game", "Erudur Gaming", "GAMER ZONE",
                            "Horizon Gaming", "Zullie the Witch", "Winter Valis", "Mage Infa", "Nate Sandhart", "Shaded Grin", "cad5150",
                            "Taveris the Red", "Cravotato", "NeoJetty", "VaatiVidya", "Ambient Souls", "Gamerpillar", "Shirrako", "pgp",
                            "Stelazios", "Maxitous", "Pinopinisimo"]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(   # sin uso: la música es la OST oficial (regla del 23-oct-2026, audio/ost/)
    estilo="Dark gothic fantasy orchestral underscore, instrumental only.",
    escenas={},
)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "En lo más hondo del Reino de las Sombras hay un bosque tan oscuro que casi no ves tu propia mano. Y al fondo de ese bosque, una casa. Cuando cruzas la puerta, una voz te habla desde dentro. Te dice que te vayas.",
        "Te lo dice tres veces. Que te marches. Que no te acerques. Que la locura brota. [short pause] Y tú haces lo que hace todo el mundo en Elden Ring cuando alguien le pide que se vaya. Sigues caminando.",
        "Lo que había al final de esa casa no era un jefe esperándote. Era un hombre que llevaba una eternidad aguantando. Y lo que aguantaba salió cuando llegaste tú.",
    ]},
    {"id": "introb", "frases": [
        "Hoy, cinco atrocidades de la historia de Midra, el Señor de la Llama Frenética. Y desde ya te aviso: el que menos culpa tiene en esta lista es Midra.",
        "Las cometieron unos verdugos con cuernos, una esposa con una sola palabra y una llama que se come los ojos. [short pause] Y alguien más, que en las cinco puso algo de su parte sin saberlo. Lo vas a reconocer. Lleva tu equipo.",
        "Gomita nos contó que veía a su novio jugar Elden Ring, que pensaba que era un juego de matar monstruos, y que ahora que conoce su historia le va a pedir que la deje jugar. Gomita, pídele el control. Y cuando llegues a esta casa y una voz te pida que te vayas, hazle caso. Vas a ser la primera.",
    ]},
    {"id": "introc", "frases": [
        "Y una corrección, que es justa. Raúl nos escribió que en el video de los lugares, la Capilla de la Espera no estaba donde la marcamos. Tiene razón. La pusimos en el Primer paso, que es a donde te manda el juego cuando caes ante el primer jefe. La capilla está aparte. Gracias, Raúl. La de hoy la marcamos con lupa.",
        "Y Jesús nos pidió: Profeta, lee mis comentarios, no me dejes como las plegarias ignoradas de las almas. Jesús, leído. Y hoy te va a gustar, porque este video está lleno de almas que piden cosas. Ninguna pide con tu constancia.",
        "Empezamos en el bosque. Ese que todo el mundo cruzó agachado.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. [short pause] Los ancianos que maduran ojos.",
        "Para llegar a la casa de Midra hay que cruzar el Bosque del abismo. Y por él rondan unos viejos con báculo y la cabeza como un racimo de uvas. Los ancianos intocables.",
        "Si te alcanzan, la locura te llena hasta matarte. Casi todo el mundo cruzó ese bosque igual: agachado, escondido entre los árboles, rezando para que no lo vieran.",
        "Y de todos los que rondan el bosque, uno solo lleva un talismán: el que vaga más cerca de la Iglesia en ruinas, al sureste. La Exaltación del anciano. Su descripción dice que representa al anciano cuya cabeza se asemeja a un racimo de uvas maduras. Y luego cita lo que les dicen a ellos.",
        "Entrega tu locura a nuestro señor. Bendice a nuestros hermanos con uvas. Asegúrate de que maduren del todo.",
    ]},
    {"id": "p5b", "frases": [
        "Uvas. Y la uva que sueltan tiene nombre. Uva hinchada. Globo ocular de la llama frenética que se ha hinchado desde dentro. Ostenta quemaduras de dactilograma: lo tocaron directamente los Tres Dedos.",
        "Que esas uvas son ojos ya lo vimos en el video del Sinluz. Lo nuevo es esto: aquí nadie las arranca. Las cuidan, como fruta, hasta que maduran del todo. Y luego las regalan.",
        "Y ahora, lo que te toca a ti. En la casa de Midra, detrás de un cuadro, hay un cadáver con una Página de diario arrancada. Escrita, dice, por una mano temblorosa.",
        "Lo he tocado, pero solo una vez. Cuando me puso el bastón en la cara, se lo aparté. Fue entonces cuando lo toqué. Al anciano intocable.",
        "Apartarle el bastón de la cara. [short pause] Eso, en Elden Ring, tiene nombre. Se llama parada. Y es la única forma de hacerle daño a un intocable. El que escribió esa página lo tocó una vez, y lo contó temblando.",
        "Tú no lo cuentas. Tú los paras, uno tras otro, y te llevas sus uvas. Ellos se pasan la vida cuidando que maduren. Y tú llegas a la cosecha.",
        "Jhonatan nos escribió que, al que no le guste la inteligencia artificial, puede buscar otros videos, que no somos el único canal de lore, y que sigamos adelante. Gracias, Jhonatan. Seguimos. Y tranquilo: aquí nadie le pide a nadie que se vaya. Eso, hoy, solo lo hace Midra.",
        "Y esa cosecha tiene un uso. Lo inventó alguien que ya no podía ver.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. [short pause] La servidumbre que se quedó ciega.",
        "Aquella casa al fondo del bosque es la Casa parroquial de Midra. Y una casa así tenía servidumbre. Uno de ellos era su artesano. Dejó tres manuales, y los tres empiezan con el mismo párrafo.",
        "Registro sobre las técnicas de creación de un artesano que servía a Midra, maestro de la casa parroquial, y a Nanaya, su señora. La llama frenética le quemó los ojos.",
        "Casi todo el mundo abre esos manuales para ver qué frasco desbloquea. Nadie lee el párrafo de arriba. Y fíjate dónde están: dos de los tres, en cadáveres tirados en el bosque, fuera de la casa. Solo el tercero se quedó dentro, en un cuarto oscuro lleno de ratas.",
        "El juego no dice cómo salieron. Solo que su dueño ya no veía. [short pause] Y la casa sigue habitada. Sus muertos siguen dentro, lanzando la misma llama que lo dejó ciego. Y las primeras llamas que fabricas con sus manuales las recoges de un cadáver en un balcón de la casa, justo donde uno de esos muertos te la lanza a la cara.",
    ]},
    {"id": "p4b", "frases": [
        "Lo que enseñan esos manuales es a fabricar fuego de locura. Uno de los objetos, la Llama frenética emergente, es una piedra espiritual quemada con esa llama. Y su descripción dice esto.",
        "Los espíritus son eternos y, aun así, la llama frenética acaba derritiéndolos. No es de extrañar que los cornamentados prohíban su uso.",
        "Algo eterno, derretido. Por eso estaba prohibida. Y ahora, lo tuyo: para fabricarla con la técnica de un criado al que la llama le quemó los ojos, la receta te pide una piedra espiritual. [short pause] Y una Uva hinchada.",
        "Un ojo. Para usar lo que inventó un ciego, tienes que poner tú un ojo. Y la Uva hinchada, dice su descripción, es sumamente difícil de encontrar. No se encuentra. Se cosecha. Del racimo que cosechaste en el número cinco.",
        "Aldo nos escribió que está suscrito desde el primer video de atrocidades, que somos un buen ejemplo de cómo usar la inteligencia artificial, y que espera el de Bayle el Temible. Gracias, Aldo. Bayle tendrá que resistir un poco más. Y hoy vas a ver lo que cuesta pedirle a alguien que resista.",
        "Y Alan nos dijo que siempre hay un albináurico involucrado en las historias. Alan, esta vez te equivocas de sospechoso. Hoy el que siempre está involucrado eres tú. Y para ver cómo entraste en este bosque, hay que bajar a unas catacumbas.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. [short pause] La condena dorada.",
        "Para entrar en el Bosque del abismo hay que bajar a las Catacumbas de Luz Oscura. Al fondo te espera Jori, inquisidor anciano. El bosque estaba prohibido, y él guardaba el paso. Lo matas y pasas.",
        "Y un detalle que el juego no enseña: en sus archivos quedó un recuerdo sin usar, el del inquisidor anciano. Jori iba a ser un jefe de recuerdo, como Midra. Lo dejaron fuera. Y se quedó guardando la puerta de un bosque que nadie debía cruzar.",
        "Su arma es la Lanza bastón con pinchos. Dice que las púas doradas de la punta simbolizan la tortura de la inquisición. [short pause] Púas: acuérdate de esa palabra, porque vuelve.",
        "Al llegar a la casa de Midra, lo primero que ves en la entrada es una fila de cuerpos. Decapitados. Con el cuello ensartado en púas doradas. Casi todo el mundo la cruza corriendo para llegar a la gracia.",
        "Púas doradas otra vez. Y los Arcos dorados, un encantamiento de los cornamentados, lo dicen claro: los arcos recuerdan a púas, un símbolo conocido de los interrogatorios coactivos.",
    ]},
    {"id": "p3b", "frases": [
        "Los cornamentados no mataron a Midra. Hicieron algo peor. Lo cuenta el Espadón de Maldición.",
        "Espadón dorado que, en una ocasión, perforó el cuerpo de Midra, maestro de la casa parroquial. Lo usaron los cornamentados en una maldición sin igual. Las púas que perforan a la víctima desde el interior serpentean suavemente alrededor de la hoja.",
        "Desde el interior. Le clavaron una espada que abre púas por dentro, y lo dejaron vivo. Por eso, cuando lo encuentras, tiene una estaca atravesándole el ojo y unas púas saliéndole del pecho como ramas de un árbol.",
        "Y a las inquisidoras que hacían ese trabajo se les pagaba con monedas de cuerno. Lo dice el Cuerno dorado: antaño se otorgaba a las inquisidoras como un honor. [short pause] Torturar era un honor. Y en la biblioteca de la casa, arriba, todavía hay inquisidoras. Con sus candelabros. Como si el interrogatorio no hubiera terminado.",
    ]},
    {"id": "p3c", "frases": [
        "En la casa hay un alma varada que les suplica a esos verdugos. Dice esto.",
        "Te lo ruego, para. ¿No he sufrido bastante? ¿No somos hermanos, del mismo linaje? Y aun así, solo nos das crueldad. Yo pregunto: ¿qué crimen cometió el gran Midra?",
        "Hermanos. Del mismo linaje. Los que lo condenaron eran de su propio pueblo. Y ni su propia gente sabe qué crimen cometió.",
        "No fueron los únicos. En ese mismo bosque te invade alguien con un guante. Lo matas, y el guante es tuyo. La Mano enloquecida. Guante cosido con la piel desollada de las víctimas de un terrible baño de sangre. Fabricado a partir del oscuro impulso de venganza de aquellos que fueron perseguidos como herejes por sus propios hermanos.",
        "Perseguidos por sus hermanos. Lo mismo que pregunta el alma de la casa. Y ese guante, cosido con piel humana, acaba en tu mano. Como todo lo demás.",
        "Y ahora, lo que te toca a ti. Cuando derrotas a Midra, Enia te cambia su recuerdo por ese mismo espadón. Con su habilidad, Ensartado dorado: saltas, ensartas al enemigo desde arriba, y las púas se abren para atormentarlo desde dentro.",
        "Y la descripción termina con una frase. La imagen recuerda extrañamente a la Orden Dorada. [short pause] Mataste al inquisidor para poder entrar. Y sales de la casa con su instrumento de tortura en la mano. El nuevo inquisidor eres tú.",
    ]},
    {"id": "p2", "frases": [
        "Antes del número dos: ya pasamos de mil seiscientos en el canal, y vamos por los dos mil. Midra tuvo que resistir una eternidad. A ti te basta con un botón.",
        "Número dos. [short pause] Resiste.",
        "Midra no vivía solo. Arriba, en un balcón del ala oeste de la casa, está Nanaya, la señora de la casa. Muerta en su silla. Y en los brazos acuna algo.",
        "A los dos los has visto mil veces sin saberlo. Midra y Nanaya salen retratados en las pantallas de carga del juego. Los mirabas mientras esperabas a que cargara el mapa, sin saber quiénes eran.",
        "Es una antorcha. La Antorcha de Nanaya. Su descripción dice que vincula una llama moribunda de frenesí a una pequeña columna vertebral. Y sigue.",
        "En una tierra distante, de un pasado olvidado, nació un hombre incapaz de ser el Señor de la Llama Frenética. Lo único que queda de él está al cuidado de Nanaya.",
        "Una columna vertebral. Lo único que queda de un hombre que fracasó. De quién era, el juego no lo dice. Y tú se la quitas de los brazos, porque es un arma.",
    ]},
    {"id": "p2b", "frases": [
        "Pero lo peor de Nanaya no es lo que acuna. Es lo que dijo. Está en el Recuerdo del Señor de la Llama Frenética, ese que casi todo el mundo cambia por un arma sin leerlo.",
        "[serious] Mientras las púas doradas se le clavaban, Midra recordaba la súplica de Nanaya. [short pause] Resiste.",
        "Resiste. Con una espada abriéndose por dentro. Y Midra resistió. En español, el texto solo dice que las púas se le clavaban. En inglés dice más: agonía eterna.",
        "Y el texto inglés, y el japonés, terminan con una línea más. Una que en la versión española no aparece. [short pause] La palabra era una maldición.",
        "Si jugaste en español, nunca la leíste. Nanaya le pidió que aguantara. Y esa palabra fue su condena: aguantar. Por eso seguía ahí cuando llegaste.",
        "Y la antorcha que le quitaste tiene una habilidad. Llama frenética debilitante. Enloquece a todos los que quedan en su área. Incluido el que la usa. [short pause] La empuñas, y la locura también te toca a ti.",
    ]},
    {"id": "p2c", "frases": [
        "Rafael nos contó que se pone estos videos cuando se va la luz, y que al menos es mejor que vivir en las Tierras Intermedias. Rafael, confirmado. Y después de hoy, tampoco te recomiendo el Reino de las Sombras.",
        "Y Jotanovis nos dijo que le encanta este formato de lore con gameplay, mientras se pasa el juego por cuarta vez. Jotanovis, cuarta vez. Cuando llegues a la casa de Midra, prueba algo que nunca has hecho: hazle caso, y vete.",
        "Porque el número uno es lo que pasa cuando no te vas.",
    ]},
    {"id": "p1", "post": 13.5, "frases": [
        "Número uno. [short pause] Lo encendiste tú.",
        "La Casa parroquial de Midra. Libros quemados, muebles volcados, inquisidoras con candelabros en la biblioteca. Y desde que cruzas la puerta, una voz. La de Midra. Escúchalo.",
    ]},
    {"id": "p1b", "post": 12.5, "frases": [
        "Márchate. No te acerques. ¡No te acerques, te digo! La locura brota.",
        "Y un alma varada de la casa te da la bienvenida. Dice esto. Te saludo, invitado no deseado. Pero debo advertirte, ahora que entras: escucha las palabras de nuestro gran amo, Midra. No te acerques a la locura, o sucumbirás.",
        "Tres avisos de Midra. Uno de su sirviente. [short pause] Y tú sigues subiendo. Como todos.",
        "Arriba, en la Cámara de debate, te recibe con un grito. ¡El abismo de tu insensatez!",
        "Y ahí lo encuentras. Encorvado, débil, con la estaca en la cabeza. Tan débil que se tambalea con nada. Le pegas. Y cuando ya no puede más, por fin habla. Escúchalo.",
    ]},
    {"id": "p1c", "frases": [
        "Basta. He resistido. Más que suficiente. Te pido que me perdones, mi querida Nanaya.",
        "Resistió. Por la palabra de Nanaya. Con las púas dentro. Y lo que por fin lo hizo rendirse no fue el dolor de una eternidad. Fuiste tú.",
        "Se arranca la estaca. Y lo que sale ya no es el sabio Midra. Es el Señor de la Llama Frenética.",
        "Su encantamiento, La llama frenética de Midra, dice a qué viene. El Señor de la Llama Frenética usará su tormento y desesperación, su aflicción, cada pecado y maldición. Y lo quemará todo.",
        "Pero termina así. Midra, al igual que otros antes que él, era muy débil para llegar a señor.",
    ]},
    {"id": "p1d", "frases": [
        "Muy débil. Por eso resistía. Mientras él aguantaba, con una espada dentro, esa llama no salía.",
        "Te pidió tres veces que te fueras. Lo encontraste débil. Le pegaste hasta que no pudo más. Y la llama que lo quemará todo nació delante de ti, porque tú no te fuiste.",
        "Y encima, a ti te pagan. Cuatrocientas diez mil runas y su recuerdo. El que le cambias a Enia por el espadón con el que lo torturaron.",
        "Esa es la atrocidad número uno. Una casa que aguantó una eternidad para que una llama no saliera. [short pause] Y un invitado no deseado que la encendió.",
    ]},
    {"id": "cierre", "frases": [
        "Esa es la lista. Unos ancianos que cuidan ojos, y tú cosechándolos. Un artesano ciego, y tú poniendo el ojo para su receta. Un hombre ensartado por los suyos, y tú saliendo con el espadón. Una esposa con una sola palabra, y tú quitándole lo que acunaba. Y una llama contenida una eternidad. [short pause] Hasta que llegaste.",
        "La antorcha de Nanaya guarda lo que queda de un hombre que no pudo ser señor, en una tierra distante. El encantamiento de Midra dice que él también fracasó, al igual que otros antes que él. Otros antes. [short pause] Y uno después. El que sale de esa casa con su recuerdo en el bolsillo.",
        "Luiff nos escribió que no sabe si alguna vez volverá a sentir lo que sintió al jugar Elden Ring por primera vez. Luiff, puede que no. Pero la próxima vez que una voz te pida que te vayas, vas a sentir algo nuevo. Culpa.",
    ]},
    {"id": "cierreb", "frases": [
        "Y la votación. Bayle o Midra, preguntamos en el video de los lugares. Ganó Midra, con ocho personas pidiéndolo una y otra vez, como quien suplica que alguien resista. Bayle queda primero en la fila.",
        "Y la fila sigue. Keiber pide las atrocidades de Rennala, y dice que ya perdió la cuenta de las veces. Ben, que dice que contamos esto como un profeta, también la pide, porque su destino yace bajo su luna. Ben, buen ojo. No se lo digas a los intocables. Keiber, sigue contando: Rennala ya tiene dos devotos.",
        "Y Eddyson, en su quinto comentario, pide a Vyke. Eddyson, cinco veces. Midra se rindió con menos.",
        "Cada comentario se lee, uno por uno, y con ellos se decide lo que viene. En el canal tienes las atrocidades de Márika, Radagon, Miquella, Malenia, Ranni, Melina, Radahn, Morgott, Mohg, Godrick, Godfrey, Rykard, Messmer, Maliketh, las tuyas, y los lugares que pisaste. Suscríbete, que vamos por los dos mil.",
        "Y si te gustan los secretos que el juego no te cuenta, en Crónicas de Tamriel, nuestro canal hermano, hacemos lo mismo con Skyrim. Te lo dejo aquí al final.",
        "Y la próxima vez que entres en esa casa, y una voz te pida que te marches. [long pause] Márchate.",
    ]},
]

CER_MAX_POR_FRASE = {"p5b_6": 0.02, "cierreb_0": 0.014, "cierreb_1": 0.009, "cierreb_2": 0.094, "cierreb_3": 0.03, "p3b_0": 0.014}   # 10-dic: nombres (Bale, Renala, Vaik, «a Amidra»), oídos
GAP_MAX_POR_FRASE = {"p4b_2": 0.73, "p3b_3": 0.74}
TAIL_MAX_POR_FRASE = {"p4b_3": 1.05, "cierreb_1": 1.03, "p3b_3": 1.16, "p2_2": 1.18, "p3c_1": 1.13, "p4b_2": 1.03}
