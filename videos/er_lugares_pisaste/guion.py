# -*- coding: utf-8 -*-
"""Runa Caída — «5 atrocidades de Elden Ring que PISASTE sin saberlo» (4-dic-2026). Ángulo «el mapa es la escena del crimen»
(investigar-video 4-dic; dossier _investigacion/dossier.md): 5 lugares que el jugador cruza, cada uno con la PRUEBA que no leyó
(texto de objeto o diálogo entero, filtro R46) y su culpable. N.º 5 Capilla de la Espera (sustituye a Gransax, débil y en la
misma región que Dominula) · 4 Dominula · 3 Nokron · 2 Castillo de Sól · 1 Aldea de los albináuricos (Gideon).
Motor SECUENCIA YT + ≈ 30 % KIT ATLAS 3D (atlas/tomas.py: mapa ORIGINAL de las Tierras Intermedias, dioramas del mapa pintado).
≈ 21-22 min. Voz «el Profeta» de ElevenLabs, PLANA. Sin patrocinio. OST oficial (audio/ost). Promo al final: Crónicas de Tamriel.
Citas: en español solo las descripciones con texto es-ES verificado (Hoja dactilocida, lágrima mimética, Prótesis de veterano,
Shotel del eclipse); el resto (Dedo, traje y grasa festivos, alma de Dominula, capucha Nox, yelmo de Iji, almas de Sól, hoz) se
verificó en INGLÉS → la voz lo TRADUCE y la tarjeta enseña el texto original en inglés.
NO decir: quién mató a la doncella (PREGUNTA) · que el festival desollaba gente (PREGUNTA) · que Astel destruyó Nokron · que la
lágrima mimética «es» un señor · quién es el camarada sin alma (Godwyn reservado) · que Ensha es el rey sin alma · que Latenna
muere por tu culpa · que el perfumista era de Gideon · la cita del Bloodclot (Mohg) · «Sacrodermo = piel de dios» (Maliketh).
Comentarios (R50 + regla 4-dic «críticas que lo dejan en ridículo»): @gabonerdo (introb) · @oscarpulgar8297 (introc, crítica) ·
@Arian26-d5y (p4b) · @AndresCopaEspinoza-s3r + @johncastillo5031 (p2c, crítica) · @adriansorianovalero962 (p1d, pedido Gideon) ·
@EDMAS_Mx (cierre) · @johncali4411 + @alucard-senpai + @lavidadelax6621 (cierreb).
Sonidos nombrados = tramo audible con `post` (regla 31-oct / regla 10; sfx/_fuentes.txt): p1 s_albus · p1b s_tragedia ·
p1c s_padre_expulsa · p1d s_latenna.
"""

TITULO = "5 atrocidades de Elden Ring que PISASTE sin saberlo"
ARCHIVO = "er_lugares_pisaste"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 80
# el Profeta (ElevenLabs God - Deep, Powerful). Corchetes SOBRIOS: nada de risas ni alegría (el usuario, 11-nov-2026).
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {"Miquella": "Miquéla", "Gideon": "Guídeon", "Iji": "Íyi", "Nokron": "Nókron", "Sellen": "Sélen", "Ymir": "Ímir"}

MEZCLA = dict(musica_curva=[(0, 0), (328.5, 0), (330.0, 5), (352.5, 5), (355.0, 0), (99999, 0)])   # 5-dic: la música de la fiesta de Dominula se oye (§R17)

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={  # 5-dic: subtítulos en inglés del juego fuera (previews/texto_clips_recorte.json); 016/023/030/114 = HUD del juego, se quedan
        "scene-004": (0, 0.125, 0, 0.15), "scene-011": (0, 0, 0, 0.15), "scene-014": (0, 0, 0, 0.155),
        "scene-046": (0, 0, 0, 0.15), "scene-062": (0, 0, 0, 0.15), "scene-063": (0, 0, 0, 0.15),
        "scene-064": (0, 0, 0, 0.15), "scene-065": (0, 0, 0, 0.15), "scene-074": (0, 0, 0, 0.15),
        "scene-075": (0, 0, 0, 0.15), "scene-076": (0, 0, 0, 0.15), "scene-077": (0, 0, 0, 0.15),
        "scene-078": (0, 0, 0, 0.15), "scene-090": (0, 0, 0, 0.155), "scene-091": (0, 0, 0, 0.15),
        "scene-094": (0, 0, 0, 0.15), "scene-098": (0, 0, 0, 0.15), "scene-100": (0, 0, 0, 0.15),
        "scene-101": (0, 0, 0, 0.15), "scene-103": (0, 0, 0, 0.15), "scene-108": (0, 0, 0, 0.15),
        "scene-109": (0, 0, 0, 0.15), "scene-111": (0, 0, 0, 0.15), "scene-112": (0, 0, 0, 0.15),
        "scene-113": (0, 0, 0, 0.15), "scene-117": (0, 0.105, 0, 0.15), "scene-119": (0, 0, 0, 0.15),
        "scene-120": (0, 0, 0, 0.15), "scene-121": (0, 0, 0, 0.15), "scene-123": (0, 0, 0, 0.15),
        "scene-124": (0, 0, 0, 0.15), "scene-125": (0, 0, 0, 0.155), "scene-126": (0, 0, 0, 0.15),
        "scene-127": (0, 0, 0, 0.15), "scene-130": (0, 0, 0, 0.155), "scene-133": (0, 0, 0, 0.075),
        "scene-134": (0, 0, 0, 0.075), "scene-135": (0, 0, 0, 0.15), "scene-136": (0, 0, 0, 0.15),
        "scene-137": (0, 0, 0, 0.155),
    },
    yt=dict(sufijo="Elden Ring", min_s=45, max_min=1500, alto=1080,
            evitar_canales=["Fextralife", "Lance McDonald", "IGN", "ConCon", "PowerPyx", "FP Good Game", "Erudur Gaming", "GAMER ZONE",
                            "Horizon Gaming", "Zullie the Witch", "Winter Valis", "Mage Infa", "Nate Sandhart", "Shaded Grin", "cad5150",
                            "Taveris the Red", "Cravotato", "NeoJetty", "VaatiVidya", "Ambient Souls", "Gamerpillar", "Shirrako", "pgp",
                            "Stelazios", "Maxitous", "Pinopinisimo"]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(   # sin uso: la música es la OST oficial (regla del 23-oct-2026, audio/ost/ + armar_musica_ost.py)
    estilo="Dark gothic fantasy orchestral underscore, instrumental only.",
    escenas={},
)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "En Liurnia, al pie de un acantilado, hay un pueblo destrozado. Casas rotas, vasijas que hablan, y unos seres pálidos que salen a tu encuentro en cuanto pones un pie dentro.",
        "Casi todo el mundo pasa por ahí, mata al jefe y sigue su camino. Pero el hombre que ordenó destrozar ese pueblo no está ahí. Está en la Mesa Redonda, y te da consejos desde el primer día.",
        "Y en algún momento, sin que te des cuenta, te da también la dirección del pueblo. [short pause] Para que vayas tú a terminar el trabajo.",
    ]},
    {"id": "introb", "frases": [
        "Elden Ring está lleno de sitios así. Los cruzas con prisa, mirando el mapa para saber a dónde vas, y nunca te preguntas qué pasó ahí antes de que llegaras.",
        "Hoy el mapa es la escena del crimen. Cinco lugares que pisaste. En cada uno, una prueba escondida en la descripción de un objeto, o en la boca de alguien a quien casi nadie escucha hasta el final. Y detrás de cada uno, un culpable.",
        "Gabo nos contó que empezó Elden Ring en septiembre, y que lo terminó sin terminar de entender el lore. Gabo, eso le pasa a casi todos. Lo bueno es que hoy no te va a hacer falta entender el lore. Te va a bastar con mirar al suelo.",
    ]},
    {"id": "introc", "frases": [
        "Y antes de empezar, la reseña de Óscar, en el video de Márika. Dale chance a los personajes secundarios. Los empíreos son los protagonistas, y uno sabe ligeramente las cosas que hacen.",
        "Ligeramente. Quince videos contando lo que hacen, con la fuente en pantalla. Pero ligeramente. [short pause] Óscar, te hicimos caso. Hoy los protagonistas son tan secundarios que ni siquiera hablan. Son el suelo que pisaste.",
        "En otros dos comentarios, Óscar nos pidió a Ymir. Lo tenemos apuntado. Ymir, por su parte, todavía no ha pedido ni un video de Óscar.",
        "Empezamos por el primer sitio del juego. El que pisaste en el minuto uno.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. [short pause] La Capilla de la Espera.",
        "Es lo primero que ves al empezar. Despiertas en el suelo de una capilla de piedra, a los pies de la estatua de una doncella. Sales por la puerta, y el juego empieza.",
        "Lo que casi nadie ve está en la pared sur, a tu espalda. Una doncella de los Dedos, tirada contra el muro, en un charco de su propia sangre. Es tu doncella. La que te tocaba a ti.",
        "En el video de Mohg ya salió su cadáver, porque sirve para una misión. Lo que no contamos es lo que llevaba encima.",
    ]},
    {"id": "p5b", "frases": [
        "Su cuerpo guarda un dedo. Ese dedo arrugado que usas todo el juego para escribir mensajes en el suelo. Lo llevas en el inventario desde el primer minuto, y su descripción dice esto.",
        "Un dedo de cera de cadáver, tan consumido que se le ve el hueso. Es una reliquia de los que vinieron antes, dejada para ayudar a los que vendrían después.",
        "Los que vinieron antes. [short pause] A esta capilla ya habían llegado otros antes que tú. Y lo único que queda de ellos es un dedo para escribir en el suelo.",
        "Y en el suelo, al lado de tu doncella muerta, hay un mensaje. Dice que, aunque el camino esté roto y sea incierto, reclames tu lugar como Señor del Círculo.",
        "Te despiertas junto a un cadáver, con el dedo de un muerto en el bolsillo, y lo primero que te dicen es que vayas a por la corona. Nadie te dice quién la mató. Ni cuántos despertaron ahí antes que tú.",
        "Y nadie vuelve a preguntarlo, porque para regresar a esa capilla hace falta un portal escondido en Liurnia y una llave que casi nadie se molesta en usar.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. [short pause] Dominula, la aldea del molinar.",
        "Al oeste de la Meseta Altus. Molinos que giran, flores por todas partes y unas mujeres con capa azul que bailan en corro a tu alrededor. Hasta que el baile se convierte en una emboscada. Y en el centro del pueblo te espera un Apóstol Sacrodermo.",
        "Es uno de los sitios más bonitos del juego. Hasta que lees la ropa.",
        "El traje de las bailarinas tiene descripción. Dice que es la vestimenta ceremonial de las que bailan en las fiestas de Dominula, la aldea de los molinos. Y termina con tres palabras. [short pause] Ligeramente manchado de sangre.",
        "Ligeramente. Como quien dice que una fiesta salió un poco movida.",
    ]},
    {"id": "p4b", "frases": [
        "Luego está la grasa festiva, la que se unta en las armas durante la fiesta. Se prepara mezclando, entre otras cosas, trozos de hueso. Y su descripción explica por qué nadie la prohibió.",
        "Esta alegre fiesta es una tradición antigua. Tan antigua, que el Árbol Áureo toleraba en silencio que siguiera celebrándose.",
        "El Árbol Áureo. La fe de la Reina Márika. Lo sabían. Y miraban para otro lado.",
        "Y al sur del pueblo hay un alma varada, de esas que solo hablan si te acercas a tocarlas. Oye la música de la fiesta y empieza a suplicar. Ay, oigo una melodía festiva. No, no, no me desuellen. Mi pellejo está sucio, lo juro.",
        "Oye la música. Y lo primero que pide es que no le arranquen la piel.",
        "Del Apóstol y de su túnica ya hablamos en el video de Maliketh. Lo nuevo es lo de alrededor. Un traje con sangre. Una grasa de huesos. Un alma que tiembla con la música. Y un árbol sagrado que lo toleraba. ¿Qué se celebraba en Dominula? El juego no lo dice. Pero las bailarinas siguen bailando.",
        "Arian nos escribió que estos videos le ahorran mucho tiempo, porque no tiene ganas de leer los objetos ni los diálogos. Arian, para eso estamos. Ya ves lo que te perdías por no leer un traje. Y el Zampaheces, que ya nos pediste tres veces, queda apuntado.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. [short pause] Nokron, la Ciudad Eterna.",
        "Bajo Necrolimbo hay otro mundo. Bajas a un río subterráneo, y te encuentras con algo que no debería estar ahí. Un cielo estrellado. Bajo tierra.",
        "Casi todos lo recuerdan como un paisaje bonito. Ruinas, estrellas, unos monjes con yelmos de espejo, y la lágrima mimética, ese espíritu que te copia y pelea a tu lado.",
        "Pero ese cielo no es un adorno. La capucha de los monjes Nox lo explica.",
        "Hace mucho tiempo, los Nox se ganaron la ira de la Voluntad Mayor, y fueron desterrados a lo más profundo de la tierra. Ahora viven bajo un falso cielo nocturno, a la espera eterna de su señor.",
        "Desterrados, bajo un cielo falso. Y en la versión japonesa del juego es más duro todavía. No dice solo que los desterraron. Dice que los destruyeron.",
    ]},
    {"id": "p3b", "frases": [
        "¿Y qué hicieron los de Nokron para merecer semejante castigo? Las cenizas de la lágrima mimética lo dicen, en la versión española del juego. Las lágrimas miméticas son el resultado del intento de la Ciudad Eterna de forjar a un señor.",
        "Un pueblo que quiso fabricarse su propio señor, sin pedir permiso a los dioses. Y por eso lo enterraron, con un cielo pintado encima, para que siguiera creyendo que era de noche.",
        "Y hay una prueba más. Esta pasa por tus manos. La Hoja dactilocida. En este canal la llamamos la Hoja matadedos: la que le llevas a Ranni. Su descripción dice esto.",
        "Esta hoja supuestamente nacida de un cadáver es el tesoro oculto de la Ciudad Eterna de Nokron. Este amuleto manchado de sangre es la prueba de la alta traición cometida por las ciudades eternas, y simboliza su caída.",
        "La prueba de la alta traición. Lo que le entregas a Ranni no es un arma cualquiera. Es la prueba del crimen por el que enterraron a una ciudad entera. Y ella la quiere para lo que dice su nombre.",
    ]},
    {"id": "p3c", "frases": [
        "Su consejero, Iji, lleva un yelmo de espejo como el de los Nox. Su descripción dice que lo visten los que se comprometen con la alta traición, porque los protege de la intervención de la Voluntad Mayor. Y termina así.",
        "Iji tenía miedo. Estaba aterrado de su propia traición.",
        "Aterrado. Sabía muy bien qué les había pasado a los últimos que lo intentaron. Una ciudad entera bajo tierra, esperando a un señor que nunca vuelve, bajo unas estrellas que no son de verdad.",
        "Y la próxima vez que bajes a ese río a contemplar el cielo, acuérdate: no lo estás mirando. Estás dentro de la celda.",
    ]},
    {"id": "p2", "frases": [
        "Antes del número dos: hoy somos casi mil quinientos en el canal, y vamos por los dos mil. Para llegar no hace falta enterrar a nadie bajo un cielo falso. Basta con el botón de suscribirse.",
        "Número dos. [short pause] El Castillo de Sól.",
        "En los Picos de los gigantes, camino del Campo sacroníveo. Un castillo enterrado en la nieve, con el Comandante Niall esperándote arriba con su pierna de metal. Y en una iglesia del castillo, sobre un altar, el Shotel del eclipse.",
        "La mayoría sube a por la otra mitad del medallón que hay ahí, porque es la llave del Árbol Hierático de Miquella. La coges y te vas.",
        "Pero en esa iglesia hay un alma varada. Si te acercas, reza. Oh, gran sol. Frío sol de Sól. Entrégate al eclipse. Da vida a los huesos sin alma.",
        "Rezaban para que el eclipse se tragara al sol. Y con eso, darle vida a unos huesos que no tenían alma.",
    ]},
    {"id": "p2b", "frases": [
        "Y arriba, en la azotea, hay otra alma. La última. Y esta le habla a alguien. Señor Miquella, perdóname. El sol no ha sido tragado. Nuestras plegarias no bastaron. Tu camarada sigue sin alma. Ya nunca podré verlo. Tu divino Árbol Hierático.",
        "Señor Miquella. Un castillo entero rezando a un sol helado, por encargo de Miquella, para devolverle el alma a un camarada suyo. No funcionó. Y el último que queda se muere pidiéndole perdón.",
        "¿Quién era ese camarada sin alma? El juego no lo dice. Tenemos un sospechoso. Pero ese, para otro video.",
        "Y luego está el comandante. La Prótesis de veterano, su pierna de metal, dice esto en la versión española.",
        "El Comandante Niall, veterano del Castillo de Sól, ofreció su prótesis a cambio de las vidas de los caballeros derrotados y apresados, a quienes reunió en un ejército apátrida.",
        "En la versión japonesa no ofrece la prótesis. Ofrece su pierna. Se quedó sin pierna para comprar la vida de sus hombres. La cuchilla de metal con la que te patea es lo que le pusieron en su lugar.",
        "Y en Sól, dice el Shotel del eclipse, el eclipse infunde un gran temor, pero no es posible apartar la mirada ante tal fenómeno. Un castillo aterrado de lo que pedía en sus rezos. Y rezándolo igual, una y otra vez.",
    ]},
    {"id": "p2c", "frases": [
        "Andrés nos escribió que siempre respondemos los comentarios con elocuencia y respeto. Gracias, Andrés. Lo de la elocuencia lo mantenemos.",
        "Porque hablando de rezar dos veces lo mismo, John. En el video de Messmer nos escribió: te faltan las atrocidades de Sellen. Seis días después, en el de Márika, otra vez, letra por letra: te faltan las atrocidades de Sellen. Esta vez con puntos suspensivos, como quien ya va perdiendo la fe.",
        "John, el alma de la azotea de Sól por lo menos variaba un poco su plegaria. Tú la rezas igualita, palabra por palabra. [short pause] Y eso, John, ya es pura devoción.",
        "Sellen está apuntada, John. Tu plegaria, a diferencia de la de Sól, sí se escuchó.",
        "Y esa mitad del medallón que bajas de Sól tiene una historia. La otra mitad, la primera, venía de un pueblo. Y para el número uno hay que volver a él.",
    ]},
    {"id": "p1", "post": 8.9, "frases": [
        "Número uno. [short pause] La Aldea de los albináuricos.",
        "Al suroeste de Liurnia, bajo los acantilados de la meseta del Altar. Un pueblo hecho pedazos. Los albináuricos que quedan se esconden dentro de vasijas para que no los encuentren. Y en el centro del pueblo te espera un Asesino de augurios.",
        "Ya los perseguían de antes. La descripción de la vasija albináurica empieza con una sentencia de los caballeros de Cuclillo: contemplad vuestra sangre profanada.",
        "Si hablas con una de esas vasijas, sale un viejo. Albus. Y te dice esto. Escúchalo.",
    ]},
    {"id": "p1b", "post": 10.1, "frases": [
        "Estamos acabados. Todo el pueblo está acabado. Esos sembradores de maldiciones lo han destruido todo.",
        "Albus te entrega media medalla del Árbol Hierático de Miquella. Te dice que a los albináuricos les espera una tierra elegida, y que ese medallón es la llave de la ciudad.",
        "El refugio de Miquella. Su gente murió defendiendo la llave de un sitio al que nunca llegó. Hasta sus hoces de marfil lo dicen: devoción al Árbol Hierático, aunque nunca estuvieron en su presencia.",
        "¿Y quién mandó a los que arrasaron el pueblo? Te lo cuenta una testigo que estuvo allí: Nepheli, la guerrera que te encuentras en la cuesta de la aldea. Si sigues su historia hasta el final, en la Mesa Redonda, te lo cuenta. Escúchalo.",
    ]},
    {"id": "p1c", "post": 9.0, "frases": [
        "Ya no puede confiar en su padre. Pensar que ordenó a sus hombres semejante tragedia. ¿Dónde está la justicia que él predica?",
        "Su padre. Nepheli es la hija de Sir Gideon Ofnir, el Omnisciente. El hombre de la Mesa Redonda que te da consejos desde el primer día.",
        "Y cuando vuelves a hablar con ella, te confirma lo peor. Escúchalo.",
    ]},
    {"id": "p1d", "post": 13.8, "frases": [
        "Su padre la echó. Por dejarse llevar por sus emociones. Por olvidar la misión. Castigo por quitar de en medio a sus peones.",
        "Sus peones. Los que arrasaron la aldea. El Asesino de augurios que mataste con la ayuda de Nepheli, en el centro del pueblo.",
        "Y aquí entras tú. En la Mesa Redonda, si llevas media medalla encima, te embosca Ensha. El subordinado de Gideon. Lo matas.",
        "Y Gideon, tan tranquilo, te da la dirección exacta de la otra mitad. Si tienes la izquierda: busca el pueblo de los albináuricos, al suroeste de Liurnia, bajo los acantilados del Altar; algunos viejos del pueblo escondieron ahí la otra mitad. Si tienes la derecha: busca a la mujer albináurica, la que se esconde en una cueva al oeste de las ruinas de Laskyar.",
        "Adrián nos lo pidió en el video de Márika: que sacáramos a la luz los oscuros secretos de Gideon, el Omnisciente, porque de santo no tiene nada. Adrián, aquí los tienes. Y lo peor no es lo que hizo él. Es lo que te hizo hacer a ti.",
        "La mujer de la cueva es Latenna, la albináurica. Vive con su lobo, Lobo, al que llama su mejor mitad. Y cuando llegas, antes de saber quién eres, te recibe así. Escúchalo.",
    ]},
    {"id": "p1e", "frases": [
        "Le dijo a ese bruto que todo lo oye que ella no tiene ningún medallón. ¿O vienes a quitarle más? ¿No le bastó con su otra mitad?",
        "Un bruto que todo lo oye. Otro Sinluz como tú, que llegó antes, buscando el mismo medallón. Y en todo el juego hay uno solo que presume de saberlo todo. Gideon, el Omnisciente.",
        "Esa es la atrocidad que pisaste. Un pueblo arrasado por un medallón. Una guerrera que lo vio, y a la que echaron por llorarlo. Una mujer interrogada en su cueva. Y un recadero que llegó después, con la dirección exacta, a terminar el trabajo.",
        "El recadero eras tú.",
    ]},
    {"id": "cierre", "frases": [
        "Esa es la lista. Una capilla donde despiertas junto al cadáver de tu doncella. Una aldea de molinos con trajes manchados de sangre. Una ciudad enterrada bajo un cielo falso. Un castillo que rezaba por un eclipse. Y un pueblo que te mandaron a terminar.",
        "Cinco lugares. Y si los marcas en el mapa, verás que no están escondidos. Están en el camino. Pasaste por todos. [short pause] El mapa de Elden Ring no es un paisaje. Es un expediente.",
        "Edmas nos preguntaba si alguien en Elden Ring es realmente inocente, y decía que quería creer que Boc. Edmas, después de hoy, la lista de inocentes no ha crecido. Boc, de momento, se salva. Tú, en cambio, ya sabes lo que hiciste en Liurnia.",
    ]},
    {"id": "cierreb", "frases": [
        "Y dos comentarios para despedir. John dice que nos sigue desde que los videos duraban mucho menos, y que con las atrocidades la rompimos. Y Alucard nos va a escuchar en sus largos turnos. Alucard, este dura poco más de veinte minutos. Para tus turnos, casi un descanso.",
        "Gracias a los dos. Y a todos: cada comentario se lee, uno por uno, los buenos y los otros, y con ellos se decide lo que viene. Ahora mismo, los que más piden son Bayle y Midra, el Señor de la Llama Frenética, que ya va por el día tres de súplicas. Dinos cuál va primero.",
        "En el canal tienes las atrocidades de Márika, Radagon, Miquella, Malenia, Ranni, Melina, Radahn, Morgott, Mohg, Godrick, Godfrey, Rykard, Messmer, Maliketh, y las tuyas. Suscríbete, que vamos por los dos mil.",
        "Y si te gustan estos lugares con secretos, Crónicas de Tamriel, nuestro canal hermano, cuenta los de Skyrim. Te lo dejo aquí al final.",
        "Y la próxima vez que empieces una partida nueva, cuando despiertes en la capilla, date la vuelta. [long pause] Tu doncella sigue ahí.",
    ]},
]

# 4-dic: falsas alarmas de Whisper por nombres (Nókron, Nefeli, la Atena, Nile, Sélen, Rami…) y colas largas de ElevenLabs:
# oídas en la transcripción, CER real 0 → umbral por frase (como Márika). p3_5 se REGENERA (se comió «Desterrados…»).
CER_MAX_POR_FRASE = {"p4b_2": 0.02, "p4b_3": 0.012, "p4b_5": 0.012, "p3_0": 0.036, "p3_3": 0.021, "p3b_2": 0.019, "p3c_0": 0.012, "p2b_0": 0.012, "p2b_4": 0.017, "p2c_1": 0.012, "p2c_3": 0.012, "p1c_1": 0.022, "p1d_1": 0.023, "p1d_5": 0.018, "cierre_1": 0.012, "cierreb_2": 0.072}
GAP_MAX_POR_FRASE = {"p4b_2": 0.65, "p4b_3": 0.65, "p4b_5": 0.69, "p3_0": 0.78, "p3_3": 0.65, "p3b_2": 0.65, "p3c_0": 0.65, "p2b_0": 0.65, "p2b_4": 0.65, "p2c_1": 0.65, "p2c_3": 0.65, "p1c_1": 0.65, "p1d_1": 0.65, "p1d_5": 0.65, "cierre_1": 0.93, "cierreb_2": 0.65}
TAIL_MAX_POR_FRASE = {"p4b_2": 1.0, "p4b_3": 1.12, "p4b_5": 1.08, "p3_0": 1.0, "p3_3": 1.0, "p3b_2": 1.06, "p3c_0": 1.18, "p2b_0": 1.09, "p2b_4": 1.0, "p2c_1": 1.07, "p2c_3": 1.06, "p1c_1": 1.0, "p1d_1": 1.0, "p1d_5": 1.0, "cierre_1": 1.06, "cierreb_2": 1.04}
