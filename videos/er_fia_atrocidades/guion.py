# -*- coding: utf-8 -*-
"""Runa Caída — «5 atrocidades de FIA que ABRAZASTE sin saberlo» (28-dic-2026; sale 30-dic 12:01 CDMX). Cuarto secundario con la
ENMIENDA del 16-dic (12 autores la pidieron desde la votación de Sellen). Dossier: dossier.md. Motor SECUENCIA YT + Kit Atlas
20-30 % al inicio (Gavilán). 18-20 min. Voz el Profeta PLANA. OST oficial. Promo al final: Crónicas de Tamriel.
Curva: ninguna tarjeta antes del puesto 5 (entrar antes de 1:30), tarjetas sueltas dentro del puesto, fila y suscripción ANTES de
la última revelación, terminar en la prueba más fuerte (la criatura «habrá heredado tu calor»).
"""

TITULO = "5 atrocidades de FIA que ABRAZASTE sin saberlo"
ARCHIVO = "er_fia_atrocidades"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 80
# el Profeta (ElevenLabs God - Deep, Powerful). Corchetes SOBRIOS: nada de risas ni alegría (el usuario, 11-nov-2026).
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {"Miquella": "Miquéla"}   # ElevenLabs = nombres TAL CUAL (voz.md 12-nov); solo se añade lo que se oiga mal

# 29-dic: la musica baja 7 dB mientras se oye a Fia (Edson: «dices que escuche y hay silencio»)
MEZCLA = dict(musica_curva=[(0, 0), (5.6, 0), (5.95, -7), (8.75, -7), (9.4, 0), (1088.2, 0), (1088.6, -7), (1093.5, -7), (1094.3, 0)])

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={"scene-001": 0.9, "scene-128": 0.9},
    recorte_por={"scene-042": 0.14, "scene-045": 0.05, "scene-046": 0.05, "scene-047": 0.05, "scene-061": 0.04, "scene-062": 0.04, "scene-065": 0.04, "scene-068": 0.04, "scene-104": 0.04, "scene-105": 0.04, "scene-106": 0.04, "scene-109": 0.04, "scene-110": 0.04, "scene-118": 0.04, "scene-119": 0.04, "scene-129": 0.04, "scene-130": 0.04},
    luz_por={"scene-111": [0.03, 1.25], "scene-114": [0.03, 1.25], "scene-006": [0.03, 1.45], "scene-073": [0.03, 1.45], "scene-074": [0.03, 1.45], "scene-075": [0.03, 1.45], "scene-080": [0.03, 1.45], "scene-083": [0.03, 1.45], "scene-084": [0.03, 1.4], "scene-085": [0.03, 1.4], "scene-099": [0.03, 1.4], "scene-100": [0.03, 1.4], "scene-101": [0.03, 1.45], "scene-102": [0.03, 1.45], "scene-103": [0.03, 1.45], "scene-107": [0.03, 1.35], "scene-108": [0.03, 1.3], "scene-112": [0.03, 1.3], "scene-113": [0.03, 1.3], "scene-115": [0.03, 1.45], "scene-116": [0.03, 1.45], "scene-117": [0.03, 1.45], "scene-126": [0.03, 1.45], "scene-127": [0.03, 1.45], "scene-128": [0.03, 1.45], },   # Raíz Profunda se ve casi negra
    yt=dict(sufijo="Elden Ring", min_s=45, max_min=1500, alto=1080,
            evitar_canales=["Segiri", "Gamer Guru", "BonfireVN", "Jason's Video Games Source", "Visualize The Win Gaming", "gosunoob", "V&C", "LunarGaming", "Fextralife", "Lance McDonald", "IGN", "ConCon", "PowerPyx", "FP Good Game", "Erudur Gaming", "GAMER ZONE",
                            "Horizon Gaming", "Zullie the Witch", "Winter Valis", "Mage Infa", "Nate Sandhart", "Shaded Grin", "cad5150",
                            "Taveris the Red", "Cravotato", "NeoJetty", "VaatiVidya", "Ambient Souls", "Gamerpillar", "Shirrako", "pgp",
                            "Stelazios", "Maxitous", "Pinopinisimo", "Its Shatter", "Dangoheart Animation", "Asmongold Clips"]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(   # sin uso: la música es la OST oficial (regla del 23-oct-2026, audio/ost/)
    estilo="Dark gothic fantasy orchestral underscore, instrumental only.",
    escenas={},
)

# Guion v1 (28-dic). Nombres es-ES (dossier §4): Consorte de los Finados, Bendición del baldaquino, Daga desgastada, Fondo de Raíz
# Profunda, Noche de los Puñales Negros, Sello maldito de la Muerte, media rueda del ciempiés, Sueño de los Finados, Runa reparadora del
# Príncipe de la Muerte, Era de los nacidos en la oscuridad, Epitafio dorado, Conjunto siamés, Vestido de la Consorte de los Finados.
# TODO parafraseado (nunca con comillas ni rótulo de cita). Las dos veces que se manda ESCUCHAR suena la voz del juego (intro y p1c).
# NO decir: que el abrazo se acumula, que Fia no avisa (avisa; calla el OBJETO), que enfermó a Rogier, cómo mató a D, quién le dio la
# daga, que D la odiaba (no la nombra), qué le pasa al mundo en su final, que el muchacho del Epitafio es Miquella.
# INTERPRETACIÓN marcada: Fortissax última defensa (p2b), el calor dentro de la runa (p1d). WIKI marcada: copias de jugadores (p4b).
# YA CONTADO en otros videos (media frase): murió el alma de Godwyn y el cuerpo de Ranni · amistad de Fortissax y Godwyn.
# Comentarios (§R18/§R46/§R74; publica 30-dic → desde el 20-dic): @HankDeimon Ugxkz8McdWCxTHpximt4AaABAg (p5b) · @Elliot_Español
# UgzgtvzudfiUbsPxW094AaABAg (p4) · @RaúlVargas-m1n Ugw9DCGNrk0qUxWZvbN4AaABAg (p4b, burla) · @axioguajas
# Ugyva3BBIthPxyQ-M2x4AaABAg (p3b) · @neltherkeplert8796 UgybuzsNrE5sEhe1GO54AaABAg (p2b, burla) · @bryanlopez4924
# Ugw2kOnbqipXo_xFUMF4AaABAg (p1c) · @ederreyes8562 UgzvOb8BN1tr8r0fG-J4AaABAg (cierre)
ESCENAS = [
    {"id": "intro", "pre": 0.3, "post": 2.9, "frases": [
        "La primera vez que Fia te abraza, te dice algo al oído. [short pause] Escúchala.",
    ]},
    {"id": "introb", "frases": [
        "Que estás caliente. Muy caliente. [short pause] Suena a cariño. Es un recibo.",
        "Porque en ese abrazo te quitó algo, y antes te lo dijo a la cara. Quería un poco de tu fuerza vital, y un poco de tu voluntad. Y tú pulsaste que sí. Como todos.",
        "Hoy, cinco atrocidades de Fia, la Consorte de los Finados. La mujer de negro que te esperaba sentada en una cama de la Mesa Redonda. En las cinco apareces tú.",
        "Y al final vas a saber para qué quería tu calor. [short pause] Lo dijo ella misma. Casi nadie se quedó a escucharla.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. [short pause] El abrazo que te cobró.",
        "Mesa Redonda. Al fondo hay un cuarto con chimenea, y una mujer sentada en el borde de la cama. No te vende nada. No te manda matar a nadie. [short pause] Te pide permiso para abrazarte.",
        "Te pregunta si te parece algo vulgar. Porque en su tierra, dice, es un acto sagrado. Te tiene un momento entre sus brazos, y a cambio te deja un regalo. La Bendición del baldaquino.",
        "Ábrela en el inventario. Habla de una alcoba que es un templo. Habla de aguantar los golpes, y de olvidarse del dolor. Dice que en la muerte hay paz, porque allí ya no se siente nada. [short pause] Es una descripción preciosa. Y le falta un renglón.",
        "El renglón que falta es este. Mientras lleves esa bendición encima, tu vida máxima baja un cinco por ciento.",
        "El objeto no te lo dice. Lo único que avisa es un cuadrito rojo, muy pequeño, al lado de tus barras. Sin texto. Sin explicación. Hubo quien jugó horas y horas con ese cuadrito encendido, sin saber de dónde había salido.",
        "Y no, no se acumula. Diez abrazos no te quitan media vida, por mucho que lo jure tu primo. Es un cinco, una sola vez. Y se quita de la forma más tonta: gastando la bendición. [short pause] Pero para gastarla tendrías que saber que te está costando algo.",
    ]},
    {"id": "p5b", "frases": [
        "Ella sí lo sabe. Si vuelves a su cuarto con el regalo sin usar, te lo nota. Te dice que todavía arde dentro de ti. Y te pregunta si quieres otro abrazo, de todas formas.",
        "Hank nos escribió que puso uno de estos videos para dormir, y que terminó viendo el canal entero, hasta que salió el sol. Hank, alguien te ofrece descanso, tú aceptas encantado, y amaneces con menos vida que anoche. [short pause] Ya conoces a Fia.",
        "Ahora, lo justo. Fia no te engañó. Te avisó, antes del primer abrazo, de lo que iba a tomar. Lo que nadie le preguntó es lo otro. [short pause] Para qué lo quería.",
        "Y la respuesta estaba ahí mismo. Mientras te tiene en brazos aparece una opción que casi nadie toca: Hablar en secreto. Si la eliges, te cuenta su oficio. En su tierra recibía el calor y la vida de muchos campeones, uno detrás de otro. Y luego se acostaba junto al cadáver de un noble, y se lo daba todo, para que volviera a vivir.",
        "Esa vez no pudo terminar. La gracia la despertó antes de que el muerto abriera los ojos, y la echaron de su tierra. [short pause] Así que cuando la conoces, a Fia le faltan dos cosas. Un muerto. Y campeones.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. [short pause] Los que la abrazaron antes que tú.",
        "En el Fondo de Raíz Profunda, delante del Trono del Príncipe de la Muerte, te salen al paso cinco guerreros. Primero uno. Luego otro. Luego tres a la vez. Los Campeones de Fia. Casi todo el mundo los mata, cobra cuarenta mil runas, y sigue adelante.",
        "Pero mira bien al segundo. El sombrero. El estoque. [short pause] Es Rogier.",
        "El hechicero amable del Castillo de Velo Tormentoso. El que pudiste llamar para que te ayudara contra Margit. El que después encontraste en la Mesa Redonda, sentado en un balcón, sin poder mover las piernas.",
        "Rogier también pasó por ese cuarto. Fia sabe de la Noche de los Puñales Negros porque se la contaba él, en la cama. Y te dice que lloraba.",
        "Él ya no podía salir a investigar, así que siguieron contigo. Una de las pistas te la da ella. Los viajes los haces tú. Y cuando todo sale bien, Fia te da las gracias por ayudarlo. Te dice que para él eres un campeón. Y que para ella, también. [short pause] Quédate con esa palabra.",
        "Elliot nos pidió este video, con una explicación amplia de D y de Rogier. Lo escribió mientras escuchaba Radio Yermo, nuestro canal de Fallout. Elliot, te damos las dos cosas. Pero primero hay que limpiar un nombre.",
        "Porque a Fia la acusan de haber enfermado a Rogier. Y es falso. Lo que lo está matando sale del cadáver que hay debajo de Velo Tormentoso. Lo cuenta él mismo. [short pause] De esa muerte, ella es inocente.",
    ]},
    {"id": "p4b", "frases": [
        "El de la armadura redonda es Lionel, el Corazón de León. A él también lo conocías. Es uno de los que puedes invocar en el Festival de Radahn. Peleó a tu lado.",
        "Cuando Fia fue expulsada, ese caballero enorme la conoció, y le dijo que desde ese día él sería su padre. [short pause] Y tú lo mataste por unas runas.",
        "¿Quieres saber dónde está su cuerpo de verdad? En Leyndell, en la Iglesia inferior de la capital. Seco. Acostado en una cama. De ahí te llevas su armadura.",
        "Y sobre esa misma cama hay un vestido blanco. El Vestido de la Consorte de los Finados. Es el uniforme de su oficio, hecho para abrazar a los muertos sin romperlos. El juego no explica qué pasó ahí dentro. Te deja la cama, el padre y el vestido, y que cada uno saque la cuenta.",
        "Quedan tres campeones sin nombre. Y aquí viene lo raro. Según los jugadores que lo han estudiado, si estás en línea, esos tres no son personajes del juego. Son copias de otros jugadores. Gente que también se dejó abrazar.",
        "FromSoftware nunca lo ha confirmado. Pero si es así, ahora mismo puede haber una copia tuya, con tu armadura, defendiendo a Fia en la partida de un desconocido.",
        "Raúl nos dejó su reseña completa: narración con IA, guácala. Raúl, acabas de enterarte de que tu personaje puede estar peleando y muriendo en la consola de otro, sin que tú toques un botón. Y lo que te da asco es la voz.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. [short pause] La daga que entregaste tú.",
        "Durante uno de esos abrazos, Fia te pide un favor. Tiene una Daga desgastada. Dice que alguien se la regaló, y que su dueño le tenía mucho aprecio. Quiere que lo encuentres, y se la devuelvas.",
        "No te dice cómo se llama. Y es raro, porque basta con mirarla. Oro y plata, entrelazados, y un tajo negro que se la está comiendo. En toda la Mesa Redonda hay un solo hombre vestido de oro y plata.",
        "D, el cazador de los muertos. Cuando se la enseñas, la reconoce en el acto. Dice que da igual cómo la conseguiste, que sabe muy bien de quién es, y que ya se encarga él de devolverla. [short pause] Y te felicita por habérsela traído.",
        "Descansas. Vuelves a la Mesa Redonda. Y más allá de la forja de Hewg hay una puerta abierta. Una que siempre había estado cerrada.",
        "D está en el suelo, sobre su propia sangre. Y a su lado, de pie, tranquila, está Fia.",
        "No buscaba dinero. Celebra que por fin ha recuperado lo que le habían quitado a su noble. Una marca en la carne, con forma de media rueda, como un ciempiés. La marca que quedó en la carne de Godwyn el Dorado la noche que lo mataron. [short pause] Ya tiene la primera mitad.",
    ]},
    {"id": "p3b", "frases": [
        "Axioguajas nos preguntó cómo pudo Fia matar a D, si en la Mesa Redonda no se puede hacer daño. Axioguajas, la respuesta honesta es que el juego no lo cuenta. Ningún texto dice cómo lo hizo. Lo que sí sabemos es que esa casa tiene excepciones, porque en la sala de abajo te invade un hombre, y nadie lo detiene. [short pause] La regla te frena a ti.",
        "Lo que sí está claro es el camino de esa daga. D no nombra a Fia en toda la partida. Ni una sola vez. El único hilo que une a esos dos eres tú.",
        "Antes de irse, Fia te deja un mensaje para toda la Mesa Redonda. Que dejen en paz la muerte de Godwyn. Que los que viven en la muerte esperan a su señor. Y pregunta quién puede reprocharles a los débiles que quieran un rey propio.",
        "Y tiene un hechizo propio. La Niebla de Fia. Te lo llevas al vencer a sus campeones. Está hecho contra la Mesa Redonda, y solo afecta a los Sinluz. [short pause] O sea, a la misma gente que se sentaba en su cama.",
        "Y lo peor llega mucho después. La encuentras otra vez en el fondo del mundo, y te avisa de que quizá tenga que volver a ensuciarse las manos. Volver. [short pause] Y acto seguido, te pregunta si aun así la dejarías abrazarte.",
        "Con esas manos. [long pause] Y la dejaste.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. [short pause] El amigo al que mataste dentro de un sueño.",
        "Al noble de su tierra se lo habían impuesto. A este lo escogió ella. Godwyn el Dorado, el semidiós al que le mataron el alma y le dejaron el cuerpo. Sigue ahí abajo, enorme, deforme, creciendo sin nadie dentro.",
        "Pero a Fia le falta media marca. Porque esa misma noche murió también el cuerpo de Ranni, y el sello de la Muerte se partió en dos. Una mitad quedó en la carne de Godwyn. La otra, en la de ella.",
        "La otra mitad está en Liurnia, en lo más alto de la Torre sagrada. Un cadáver reseco, tirado, que nadie fue a enterrar. El cuerpo que Ranni desechó. Subes hasta allí, te agachas, y le quitas el sello.",
        "Y se lo llevas a Fia. Fíjate cómo te llama. Empieza a decir: mi campeón. Se detiene. Y se corrige: nuestro campeón. [short pause] Ya no habla solo por ella. Habla por todos los que viven en la muerte.",
        "Entonces se acuesta junto a él, y se duerme. Y el juego te pregunta si quieres entrar en el Sueño de los Finados.",
    ]},
    {"id": "p2b", "frases": [
        "Dentro del sueño hay un dragón. Fortissax. El que fue amigo de Godwyn. Rayos rojos, alas podridas, y una pelea que casi todos recuerdan como un jefe más.",
        "Y la descripción de su recuerdo parece darte la razón. En español dice que Fortissax luchó por la muerte de su compañero. [short pause] Por la muerte. Un monstruo, entonces.",
        "Pues esa línea está mal traducida.",
        "En japonés y en inglés dice otra cosa. Dice que luchó contra la Muerte. Dentro de su amigo. Durante muchísimo tiempo. [short pause] Que no podía ganar. Y que al final, la Muerte también se lo comió a él.",
        "Ese dragón no era el guardián de la podredumbre. Todo apunta a que era lo último que seguía peleando por Godwyn. Y tú entraste en el sueño a quitarlo de en medio. [short pause] Seguramente con invocaciones.",
        "Y no era el único. En ese mismo fondo del mundo hay una anciana, una Lectora de Dedos, que llora por su señorito. Dice que Godwyn debió morir de verdad, y no pasar por esta vergüenza. Y hay una espada hecha para recordarlo, el Epitafio dorado, que guarda la oración de un muchacho. Que su hermano reciba, por fin, una muerte verdadera.",
        "Los que querían a Godwyn no pedían otra vida para él. Pedían que lo dejaran terminar.",
        "Nelther nos escribió que ya está harto de canales hechos con IA, que siempre es lo mismo. Nelther, Fortissax peleaba contra la Muerte y no podía salir del sueño. Tú peleas contra un botón que dice: siguiente video. [short pause] Y también vas perdiendo.",
    ]},
    {"id": "p1", "frases": [
        "Número uno. [short pause] La criatura.",
        "Cuando el dragón cae, Fia sigue dormida. Y sobre su cuerpo hay algo que antes no estaba. La Runa reparadora del Príncipe de la Muerte. La recoges, y la guardas como lo que parece: una pieza para desbloquear otro final.",
        "Ella nunca la llamó pieza. [short pause] La llamó hijo.",
        "Te lo había explicado antes de dormirse. Iba a acostarse junto a Godwyn, y a concebir la nueva vida de él. Pero no nacería como un niño. Nacería como una runa. Y te pidió a ti que la llevaras en la mano, y que fueras Señor.",
        "La Orden Dorada empezó encerrando a la Muerte. Esa runa hace lo contrario. La mete otra vez en el Círculo de Elden, para todos. Y tu final se llama la Era de los nacidos en la oscuridad.",
        "¿Y qué le pasa al mundo? El juego no lo enseña. Cambia el nombre de la era, te sienta en el trono, y se calla.",
    ]},
    {"id": "p1b", "frases": [
        "Pero hay algo que sí enseña. Coge la runa, descansa, y vuelve al lado de Fia.",
        "D tenía un hermano gemelo. Dos cuerpos, dos mentes, y una sola alma para los dos. Jamás se vieron. Jamás se hablaron.",
        "Estaba en un acueducto, cerca de Nokron, encogido en el suelo, casi sin voz. Rogier te lo contó en una carta, la que dejó al morir. Y tú, que llevabas encima la armadura del muerto, se la diste. Lo único que consigue decir es el nombre de su hermano.",
        "Así que cuando vuelves a por Fia, él está de pie sobre el cadáver, con la armadura puesta y la espada en alto. Se burla del Príncipe de la Muerte. Grita que la bruja no dará a luz a nadie más. [short pause] Que la madre ha muerto.",
        "Luego se calma. Te habla en paz. Y al rato te deja la espada y la armadura, para que te las quedes.",
        "D murió por una daga que llevaste tú. Fia murió por una armadura que llevaste tú. [short pause] Y cobraste las dos veces.",
        "Ella, en cambio, nunca peleó contra ti. Si la atacas, no se defiende. Salen unas calaveras que van a por ti, y ella le pregunta a Godwyn si es él. Y antes de morir, pregunta si nunca vamos a parar de arrasar a los débiles.",
        "Bryan es nuevo en el canal, y pidió este video con una advertencia: no acepta que digan que Fia es malvada. Bryan, te damos media razón. Nunca te levantó la mano, te avisó de lo que iba a tomar, y pidió por gente a la que nadie quería. [short pause] La otra media está en el suelo de la Mesa Redonda, y se llamaba D.",
    ]},
    {"id": "cierre", "frases": [
        "Antes de la última, la fila. Eder pide a Parches, y avisa que su gato se llama igual. Eder, cuenta tus runas esta noche. ¿Quién sigue? ¿Parches, Rellana, o Gideon? Escríbelo abajo.",
        "Y suscríbete. Aquí también te pedimos un poco de tu vida, pero avisamos del porcentaje.",
    ]},
    {"id": "p1c", "post": 6.0, "frases": [
        "Ahora sí. Para qué quería tu calor.",
        "Acuérdate del secreto que te contó mientras te abrazaba. Recibía el calor de los campeones, uno detrás de otro. Lo guardaba. Y luego se acostaba junto a un muerto, y se lo daba todo para hacer una vida.",
        "Te dijo que estabas muy caliente. Te llamó campeón. Te ofreció otro abrazo. Y otro. [short pause] No era una costumbre. Era el trabajo.",
        "Y cuando ya va a acostarse con Godwyn, te habla de la criatura que va a nacer. Y te dice una última cosa sobre ella. [short pause] Escúchala.",
    ]},
    {"id": "p1d", "frases": [
        "Que heredará tu calor. [long pause] El tuyo.",
        "Esa runa no era solo de Godwyn y de Fia. También llevaba algo de ti. Se la quitaste a una madre dormida, y con ella cambiaste el mundo.",
        "Si te gustan los secretos que el juego no te cuenta, en Crónicas de Tamriel, nuestro canal hermano, hacemos lo mismo con Skyrim. Te lo dejo aquí al final.",
        "La primera vez que te abrazó, te dijo que estabas muy caliente. [long pause] No era un cumplido. [short pause] Era el ingrediente.",
    ]},
]

# 28-dic: solo nombres propios que Whisper escribe distinto (Roger, Raban, Hugh, Godwin, Rani, Fortisax, Nelter, Nocron, Reyana), mirados uno por uno
CER_MAX_POR_FRASE = {"p4_2": .022, "p4_4": .02, "p4b_0": .017, "p3_4": .030, "p2_2": .015, "p2_4": .015, "p2b_0": .018, "p2b_6": .016, "p2b_7": .017, "cierre_0": .016}
# la toma acaba en silencio (≤ −58 dB en los últimos 50 ms, medido): remate dicho con fuerza, no corte
TAIL_MAX_POR_FRASE = {k: 1.5 for k in ("p5_3", "p5b_2", "p4_2", "p4b_0", "p3_3", "p3b_2", "p1b_2", "cierre_0")}
