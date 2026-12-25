# -*- coding: utf-8 -*-
"""Runa Caída — «5 atrocidades de SELLEN, la maestra que ELEGISTE» (24-dic-2026; sale 26-dic 12:01 CDMX). Tercer secundario con
la ENMIENDA del 16-dic (16 autores la pidieron en 21 días). Dossier: dossier.md. Motor SECUENCIA YT + Kit Atlas 20-30 % al
inicio (sesión vinculada atlas-sellen). 19-21 min. Voz el Profeta PLANA. OST oficial. Promo al final: Crónicas de Tamriel.
Lecciones 24-dic: ninguna tarjeta antes del puesto 5 (entrar antes de 1:30), tarjetas sueltas dentro del puesto, votación
≤ 10 s y última revelación después, terminar en la línea más fuerte.
"""

TITULO = "5 atrocidades de SELLEN, la maestra que ELEGISTE"   # el «tú» vale en las 5 (ella misma pide elegir bien maestro); no repite AYUDASTE. B: «5 atrocidades de Sellen que TÚ hiciste posibles»
ARCHIVO = "er_sellen_atrocidades"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 80
# el Profeta (ElevenLabs God - Deep, Powerful). Corchetes SOBRIOS: nada de risas ni alegría (el usuario, 11-nov-2026).
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {"Miquella": "Miquéla"}   # ElevenLabs = nombres TAL CUAL (voz.md 12-nov); solo se añade lo que se oiga mal

MEZCLA = dict()

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={"scene-132": 0.9},
    recorte_por={"scene-018": 0.045, "scene-020": 0.045, "scene-027": 0.1, "scene-044": 0.045, "scene-048": 0.045, "scene-050": 0.045, "scene-059": 0.045, "scene-061": 0.09, "scene-113": 0.09, "scene-125": 0.045, "scene-137": 0.045, "scene-138": 0.045, "scene-082": 0.03, "scene-086": 0.03, "scene-088": 0.03, "scene-089": 0.03, "scene-093": 0.03, "scene-099": 0.03, "scene-100": 0.03},
    yt=dict(sufijo="Elden Ring", min_s=45, max_min=1500, alto=1080,
            evitar_canales=["Segiri", "Gamer Guru", "BonfireVN", "Jason's Video Games Source", "Visualize The Win Gaming", "gosunoob", "V&C", "LunarGaming", "Fextralife", "Lance McDonald", "IGN", "ConCon", "PowerPyx", "FP Good Game", "Erudur Gaming", "GAMER ZONE",
                            "Horizon Gaming", "Zullie the Witch", "Winter Valis", "Mage Infa", "Nate Sandhart", "Shaded Grin", "cad5150",
                            "Taveris the Red", "Cravotato", "NeoJetty", "VaatiVidya", "Ambient Souls", "Gamerpillar", "Shirrako", "pgp",
                            "Stelazios", "Maxitous", "Pinopinisimo"]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(   # sin uso: la música es la OST oficial (regla del 23-oct-2026, audio/ost/)
    estilo="Dark gothic fantasy orchestral underscore, instrumental only.",
    escenas={},
)



# Guion v1 (24-dic). Nombres es-ES (dossier §4): Ruinas de una posta, Lunático calabezudo, Ruinas de la Perdición de la Bruja,
# Escondrijo de Sellia, Aldea del ermitaño, Bruja Tallada, Señor del Círculo, piedra refulgente (atávica), corriente primigenia,
# Talismán de amalgama de magos, Cabeza de piedra refulgente de Azur/Lusat, Esquirlas de luz estelar, Cometa Azur.
# CITAS: descripciones y diálogos van PARAFRASEADOS (nunca con comillas ni rótulo de «cita oficial»). La ÚNICA frase literal es
# la de Sellen a Jerren (dp80fQFBVYk, s 1032, español de España): p2_5, su eco en p2b_0 y la última línea del video.
# NO decir: que Sellen hizo todas las bolas o la primera, quién la convirtió, de quién era el cuerpo, quién la atormenta, que
# Jerren acabó en una bola, que mató a Thops. Lo ya contado (Radahn, Sinluz, Rennala) va en media frase y sin «ya lo contamos».
# Comprobado (24-dic): sin decirle dónde está Lusat no se convierte = wiki EN (dos ramas de diálogo) + GameWith.
# Comentarios (§R18/§R46/§R74; publica 26-dic → desde el 16-dic): @NSC006 UgxrnJru-yT_PZsV57R4AaABAg (p5b) · @rey_martillo
# UgwL6iNBtiADRiKIIgR4AaABAg (p4b) · @rafalopez4739 Ugw2iMqWUQXasjG4nch4AaABAg (p3b, burla) · @themainman2827
# UgzKpAkNUO1Cn8JRhz54AaABAg (p2b, burla) · @Scottdtauro UgzGiEGdGIulqJHFDe94AaABAg (p2b) · @xcasterx9352
# UgzQ5uoVAMBUxgmtU954AaABAg (p1b) · @sayooev6052 Ugy9gQa78S4pj-sZ3SJ4AaABAg + @Subatomicoplays UgzY4P2OS8frRoOHnR54AaABAg (cierre)
ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "Si terminaste la misión de Sellen, puede que lleves puesta la cabeza de un hombre. [short pause] No un casco. Una cabeza.",
        "El juego te lo dice en el nombre: Cabeza de piedra refulgente de Lusat. La recogiste del suelo de una cueva, viste que subía el daño de tus hechizos, y te la pusiste.",
        "Ese hombre te había regalado uno de los mejores hechizos del juego. Seguía vivo cuando lo encontraste. Y alguien necesitaba su cuerpo. [short pause] Tú le dijiste dónde estaba.",
    ]},
    {"id": "introb", "frases": [
        "Hoy, cinco atrocidades de Sellen. La maestra amable del sótano. La primera que te enseñó hechicería, y una de las pocas personas que te habló con cariño en todo el viaje.",
        "Ella misma te lo advirtió el primer día: hay que saber elegir maestro. [short pause] Y tú la elegiste. En las cinco apareces tú. En unas más que en otras. Y cuando no sea culpa tuya, también lo vamos a decir.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. [short pause] Lo que no te contó.",
        "Ruinas de una posta, en Necrolimbo. Arriba, flores gigantes que escupen veneno. Abajo, un Lunático calabezudo que te aplasta con la cabeza. Y detrás de él, una puerta, un cuarto con velas, y una mujer con la cara de piedra.",
        "Esa cara es una máscara. En toda su historia nunca ves lo que hay debajo. [short pause] Y cuando le pides clases, Sellen es muy honesta. Te dice que la expulsaron de la Academia de Raya Lucaria. Que allí la consideran una bruja y una apóstata. Y te pregunta si aun así quieres aprender de ella.",
        "Casi todo el mundo pulsa que sí sin leer. Querías el hechizo.",
        "Más adelante, cuando encuentras a su primer maestro, te explica por qué la echaron. Según ella, por intentar restaurar la corriente primigenia, una hechicería antigua que la Academia no quiere ver ni en pintura. Quiere una magia sin tabúes. Y añade algo que suena a profesora apasionada: que no importa lo que haya que dar a cambio.",
        "En japonés, esa misma línea es más dura. Ahí ya no habla de dar. Habla de sacrificios. Y dice que ninguno la va a hacer retroceder.",
        "Fíjate en lo que falta. Te habla de ideas. Te habla de la Academia. [short pause] No menciona ni a una sola víctima.",
        "Quien sí las menciona es Thops. El hechicero calvo que está sentado en una iglesia en ruinas, en la orilla de Liurnia, y que te pide una llave para volver a la Academia. Casi todo el mundo habla con él una vez, le consigue la llave, y se olvida.",
    ]},
    {"id": "p5b", "frases": [
        "Pero si Sellen ya es tu maestra, Thops tiene algo más que decirte. Estudió en la misma escuela, y la admiraba de lejos. Para él era la hechicera más prometedora que había pisado la Academia.",
        "Y entonces te cuenta de qué la acusaron. De hacerles algo impensable a otros hechiceros. Y te da el nombre con el que la señalaban: la Bruja Tallada. [short pause] Guarda ese nombre. Va a volver.",
        "¿Y qué hace Thops después de contártelo? La defiende. Dice que no se lo cree. Que la gran Sellen jamás haría una cosa así.",
        "NSC cero cero seis acaba de llegar a este canal, y nos escribió que necesitaba la historia de Sellen. NSC, llegaste el día de la presentación. La maestra cae bien, ¿verdad? Pues ese es exactamente el problema.",
        "Porque justo después de hablarte de su magia sin tabúes, te hace la pregunta. Necesita tu ayuda para restaurar esa corriente, y te propone recorrer el camino juntos. [short pause] Nadie te obliga. Es una opción de diálogo. Y desde que la pulsas, ya no eres solo su aprendiz. Eres su cómplice.",
        "Sellen no te mintió. Te contó la mitad. [short pause] La otra mitad la tenía un admirador que no quiso creérsela. Y tú, que la escuchaste entera, tampoco.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. [short pause] El cuerpo de otra persona.",
        "La mujer del sótano no está en el sótano. Es una proyección. [short pause] Llevas medio juego tomando clases con una imagen.",
        "Su cuerpo de verdad está al sur, en la Península del Llanto, debajo de las Ruinas de la Perdición de la Bruja. Encadenado, con los grilletes que le puso la Academia. Ella misma te da la dirección, y te pide que vayas.",
        "Y hay algo que casi nadie ha visto, porque hay que bajar antes de que te lo pida. Tu maestra ya está ahí, colgada de las cadenas. Y les habla a los que la atormentan. Les jura que no les va a servir de nada. [short pause] El juego nunca explica quiénes son.",
        "Cuando muere Radahn y las estrellas vuelven a moverse, a Sellen se le acaba la suerte. Cree que vienen a matarla. Y te pide que saques algo de su cuerpo antes de que lleguen.",
        "La Piedra refulgente atávica de Sellen. Búscala en tu inventario y léela despacio. Parece que está viva. Por dentro tiene vasos sanguíneos. Y lo que guardas ahí, entre las flores y las flechas, es en esencia el alma de una hechicera. Si la pones en otro cuerpo compatible, vuelve a la vida.",
        "Y al final de la descripción pasa algo rarísimo para un objeto. Te habla ella. [short pause] Te pregunta si te da asco.",
    ]},
    {"id": "p4b", "frases": [
        "El otro cuerpo está en Liurnia, en las Tres Hermanas. Unas ruinas cerca de la Torre de Ranni. Un suelo falso. Una bodega llena de gente quieta. Y detrás de una pared que no existe, una marioneta sentada, con la misma máscara que tu maestra. Esperando.",
        "Es la bodega de Seluvis, el mago que convierte a la gente en muñecos. [short pause] Y cuando Sellen recibe una carta suya, te dice que no quería volver a oír ese nombre. Suena a que lo detesta. Suena a que no tienen nada que ver.",
        "Ahora, la prueba. En Liurnia hay un comerciante solitario que vende una nota por mil doscientas runas. Se llama El secreto del preceptor. Quien la compra la usa para encontrar la bodega, y ya. Pero la nota cuenta otra cosa. Cuenta quién visita ese lugar a menudo.",
        "La Bruja Tallada. [long pause] El nombre que te dio Thops.",
        "Sellen conocía esa bodega. Iba y venía. Y a ti te habló como si no quisiera saber nada de su dueño.",
        "Rey Martillo nos contó que al Zampaheces le da la poción de Seluvis, para convertirlo en su títere. Rey Martillo, saluda a los vecinos. Tu títere y el cuerpo nuevo de tu maestra salen de la misma bodega.",
        "¿Y de quién era ese cuerpo? El juego no lo dice. Solo sabemos lo que Sellen celebra al abrir los ojos. Que es joven. Que está lleno de vigor. Que le queda a la medida. Y te da las gracias por ayudarla a llenar un cuerpo nuevo, una vez más.",
        "Una vez más. [short pause] No era la primera.",
        "Jerren, el cazador de brujas, se lo olía. Cuando encuentra el cadáver encadenado, le parece una cáscara vacía. Y te confiesa que le revuelve el estómago pensar que Sellen aparezca por ahí, dentro de otro cuerpo. [short pause] Te lo dice a ti. Con la piedra en tu bolsillo. Y tú no dijiste nada.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. [short pause] Los maestros que se volvieron material.",
        "En la Aldea del ermitaño, en el Monte Gelmir, hay un hombre sentado entre cristales verdes. No habla. No se levanta. Te acercas, y te regala el Cometa Azur, el rayo que borra jefes enteros de un solo disparo.",
        "Es Azur. Uno de los fundadores de la hechicería de piedras refulgentes. Y el primer maestro de Sellen. Miró tan lejos dentro de esa corriente que encontró la oscuridad, y ahí se quedó, hechizado y muerto de miedo.",
        "El otro se llama Lusat. Está en Caelid, en el Escondrijo de Sellia, una cueva de cristal morado, encerrado detrás de un sello. Y el objeto que rompe ese sello te lo da ella.",
        "Ahora escucha para qué lo quiere. No te pide que lo rescates. No te dice que quiera aprender de él. Te dice que necesita su cuerpo. Porque ese cuerpo está a punto de convertirse en un hijo de las estrellas.",
        "Y cuando vuelves y le cuentas dónde está, Sellen lo celebra. Por fin la Academia podrá admitir los cuerpos de los dos. [short pause] Los cuerpos. Así los llama. Y te aclara que es gracias a tu trabajo.",
        "Hasta te paga. Unas Esquirlas de luz estelar, de las que se gastan para recuperar magia. [short pause] Entregaste a un hombre vivo a cambio de un consumible.",
    ]},
    {"id": "p3b", "frases": [
        "Cuando termines su misión, haz una cosa. Vuelve a la Aldea del ermitaño. Donde estaba Azur ya no hay nadie. Queda su ropa, tirada en el suelo. Y queda su cabeza.",
        "Vuelve a la cueva de Sellia. Lo mismo. La ropa de Lusat. Y la cabeza de Lusat.",
        "No es una manera de hablar. Según la descripción, la piedra había ocupado el lugar del cerebro y del cráneo. Debajo de ese turbante no había nada más. El cristal era él. Y ahora que se lo quitaron al cuerpo, el juego dice que está prácticamente muerto.",
        "Prácticamente. [long pause] O sea, que todavía no.",
        "Rafa nos escribió que este parece buen video, pero que es una lástima que todo sea IA. Rafa, te gustó, y te dio pena que te gustara. A la Academia le pasó lo mismo con Azur: gran hechicero, lástima de método. Lo echaron, y terminó de sombrero en la cabeza de un desconocido. Nosotros nos conformamos con tu visita.",
        "El juego no enseña quién separó esas cabezas. Lo que sí sabemos es que una sola persona dijo en voz alta que necesitaba los cuerpos. Y que los cuerpos son justo lo que falta.",
        "Y aquí entras tú. Rompiste el sello con el objeto que te dio. Entregaste la dirección. Y después volviste, recogiste lo que a ella no le servía, y te lo pusiste. [short pause] Porque sube el daño.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. [short pause] El único que venía a pararla.",
        "Academia de Raya Lucaria. Delante de la Gran Biblioteca aparecen dos señales en el suelo, casi pegadas. Una dorada, para pelear junto a tu maestra. Una roja, para pelear contra ella. El juego te lo pregunta así de claro.",
        "Del otro lado está Jerren. El viejo del festival de Radahn. Le había jurado a la familia real cariana que acabaría con ella. Y a diferencia de Thops, él sí se creyó la acusación. Para él, Sellen es la hechicera más peligrosa que ha salido de la Academia, y lleva la cuenta de los magos que han muerto por su mano: incontables.",
        "La mayoría toca la dorada. Es tu maestra. Te ha enseñado durante cuarenta horas. Y Jerren es un viejo con un gorro ridículo que apenas conoces.",
        "Entras en la pelea. Y antes de matarlo, Sellen le da las gracias, por haberla librado de sus grilletes. Le avisa que su trabajo ha terminado. Y se despide de él con una frase que suena a castigo de colegio.",
        "[serious] Únete a la escuela para reflexionar sobre tu error.",
        "Únete a la escuela. [short pause] Suena a burla. Pero en japonés es todavía más raro. No le dice que entre a la clase. Le dice que pase a formar parte de ella. [short pause] Quédate con eso. En el número uno deja de sonar a burla.",
    ]},
    {"id": "p2b", "frases": [
        "The Main Man nos escribió: Sampajeses, con interrogación. Dice que a la voz la traiciona la IA. Main Man, medio continente lleva quinientos años pronunciando la zeta como ese. No es un error de la máquina, se llama español de América. [short pause] Únete a la escuela, para reflexionar sobre tu error.",
        "Cuando Jerren cae, Sellen ocupa la biblioteca. Era el plan desde el principio. Te lo contó el mismo día que estrenó cuerpo: volver a la Academia, expulsar a la familia real cariana, y devolverle la corriente primigenia.",
        "¿Y la reina? Rennala, la que perdió a su marido y la razón, y vive abrazada a un huevo. Tu maestra la da por acabada y la aparta como a un mueble. La encuentras en un rincón, detrás de una estantería, llamando a sus niños. [short pause] Una enferma, echada de su propia cama. Y la puerta la abriste tú.",
        "Scott nos escribió que este juego está diseñado para no tener felicidad. Que hasta cuando crees que haces bien, hiciste mal. Scott, aquí ni siquiera hay trampa. Te pusieron las dos señales juntas. Una era del que avisaba, y otra de la que regalaba hechizos. Y todos hicimos la misma cuenta.",
        "Sellen te lo agradece por todo lo alto. Ya te ve como Señor del Círculo, y te promete la lealtad de la Academia entera. Y si no llegas a gobernar, también hay plan. Puedes volver con ella. Porque hasta sus alumnos más torpes, dice, tendrán siempre un sitio a su lado.",
        "Dicho por una maestra, es ternura. [short pause] Dicho por la Bruja Tallada, conviene preguntar qué clase de sitio.",
    ]},
    {"id": "p1", "frases": [
        "Número uno. [short pause] La escuela.",
        "Las has visto por medio mapa. Una bola enorme de cabezas de piedra, que rueda hacia ti y hace llover magia del cielo. Casi todo el mundo la archiva igual: un monstruo raro. Una escultura que se mueve.",
        "En la Academia, en una sala escondida detrás de una pared falsa, hay un talismán con esa misma forma. El Talismán de amalgama de magos. Aumenta la potencia de los hechizos. Así que te lo pones, y sigues. [short pause] Y nunca lees lo que llevas colgado.",
        "Son magos. Hechiceros de verdad, reunidos y moldeados hasta darles forma de semilla estelar. Y para los leales a la corriente primigenia, eso no es un crimen. Es un método más de investigación científica.",
        "Una semilla de estrella. [short pause] Hecha de gente.",
        "Mira las caras de cerca. Son las mismas máscaras de piedra que llevan los hechiceros contra los que peleas en los pasillos de la Academia. Son sus compañeros de clase.",
        "Y en inglés, ese talismán no dice amalgama. Dice escuela. Graven School. La escuela tallada. [long pause] Únete a la escuela.",
        "Ahora, el nombre. En España se tradujo como Bruja Tallada. En Latinoamérica, como Bruja Escultora. Los dos suenan a artista. Pero en japonés no esculpe nada. Es la bruja de la masa. La bruja del amasijo. [short pause] La misma palabra que llevan los talismanes de las bolas.",
        "Nunca fue un apodo. Era la acusación.",
    ]},
    {"id": "p1b", "frases": [
        "Vuelve a la Península del Llanto, a las ruinas donde la tenían encadenada. Esta vez no bajes. Mira lo que hay arriba, encima de su celda, entre el veneno y los soldados marioneta. [short pause] Una bola de cabezas.",
        "Y aquí hay que ser justos. Ningún texto dice que Sellen hiciera todas esas bolas. Ni que hiciera la primera. Las antiguas no son culpa tuya, y puede que muchas tampoco sean de ella. Pero la acusaron de hacerles algo impensable a otros hechiceros, con un nombre que significa exactamente esto. Y su sueño era la única escuela que lo llama ciencia.",
        "Xcaster nos escribió que le intriga saber todo lo que ha hecho Sellen para terminar así. Xcaster, elegiste las dos palabras exactas. Terminar así. [short pause] Porque falta una bola. Y a esa sí la conoces.",
    ]},
    {"id": "cierre", "frases": [
        "Antes, la fila. Sayoo pidió este video con dos palabras: venga, Sellen. Así de fácil se entra. ¿Quién sigue? ¿Parches, Rellana, o Fia? Escríbelo abajo. Cada comentario se lee.",
        "Y Subatómico empezó viendo una sola de las atrocidades, y se quedó. Haz lo mismo y suscríbete. Aquí el maestro no te pide que le saques nada del pecho.",
    ]},
    {"id": "p1c", "frases": [
        "Ahora sí. Jerren está muerto. Sellen está en la biblioteca, con su cuerpo nuevo, y tiene todo lo que pidió. La Academia. La reina en un rincón. Y si le dijiste dónde estaba Lusat, los dos cuerpos.",
        "Sal de la biblioteca. Descansa. Y vuelve a entrar.",
        "Rennala está otra vez en el centro, como si no hubiera pasado nada. Sellen no aparece. Pero a un lado de la sala hay algo que antes no estaba. Una bola de cabezas. [short pause] Acércate. El juego te deja hablar con ella.",
    ]},
    {"id": "p1d", "post": 8.0, "frases": [
        "Escúchala.",
    ]},
    {"id": "p1e", "frases": [
        "Es Sellen. Te llama aprendiz. Intenta decirte algo de sí misma. [short pause] Y no consigue terminar la frase.",
        "El juego no dice quién se lo hizo. No hay culpable, ni escena, ni nota. Solo hay una condición. Si nunca le cuentas dónde está Lusat, esto no pasa. Se queda en la biblioteca, entera, esperando ese cuerpo. [short pause] La última pieza la pusiste tú.",
        "Y todavía le puedes comprar hechizos. La tienda sigue abierta. Le das tus runas, y desde dentro de la bola, tu maestra te sigue enseñando.",
        "Si te gustan los secretos que el juego no te cuenta, en Crónicas de Tamriel, nuestro canal hermano, hacemos lo mismo con Skyrim. Te lo dejo aquí al final.",
        "Quiso una magia sin tabúes, costara lo que costara. Gastó a sus maestros. Se rio del hombre que vino a pararla. Y acabó en la única clase de la que nadie se gradúa. [long pause] Únete a la escuela, para reflexionar sobre tu error.",
    ]},
]

# 24-dic: falsas alarmas leidas una por una: Whisper escribe Selen/Topps/Yeren/Celia/Radan y la voz dice bien el guion
CER_MAX_POR_FRASE = {'p4b_5': 0.027, 'p3_3': 0.03, 'p2_1': 0.013, 'p5b_2': 0.033, 'p5b_3': 0.062, 'p4_4': 0.016, 'p4b_1': 0.013, 'p4b_3': 0.03, 'p4b_4': 0.027, 'p4b_8': 0.015, 'p3b_1': 0.035, 'p2_2': 0.024, 'p2_4': 0.02, 'p2b_0': 0.027, 'p1b_2': 0.021, 'cierre_0': 0.024, 'p1c_0': 0.021, 'p1c_2': 0.013, 'p1e_0': 0.014}
TAIL_MAX_POR_FRASE = {'p5_6': 1.1, 'p4b_5': 1.1, 'p3_3': 1.1, 'p2_1': 1.1, 'p4b_1': 1.03, 'p3_5': 1.07, 'p3b_3': 1.12, 'p2_6': 1.04, 'p2b_3': 1.02, 'p1_1': 1.07}
