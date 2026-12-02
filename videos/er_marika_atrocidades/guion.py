# -*- coding: utf-8 -*-
"""Runa Caída — «5 atrocidades de Márika que el juego te ESCONDIÓ» (1-dic-2026). RENOVACIÓN del video viejo del usuario
(KKxhcwon2kg, 5:54, 18-sep): sus 5 puestos (Godfrey, Gigantes, cloacas, cornamentados, Círculo roto) ya están contados en los
videos largos → aquí 5 NUEVOS (dossier _investigacion/dossier.md; filtro R46).
Motor SECUENCIA YT (gameplay de Elden Ring por beat + pegatinas + pantallas + MG de mg_er; docs/estilo_secuencia_yt.md).
≈ 25 min. Voz «el Profeta» de ElevenLabs, PLANA. Sin patrocinio. OST oficial (bajar_ost.py). Empaque nuevo (título rotado).
Citas textuales en español = descripciones de objeto ([EG]); diálogos de Hewg, Roderika, Ansbach, el Cornamentado, Melina (eco)
solo verificados en inglés → PARAFRASEADOS y se OYEN en inglés.
NO decir: que Ansbach nombra a Márika (PREGUNTA), qué confesó en la trenza (PREGUNTA), que la Bendición se la dio a los
Centinelas (PREGUNTA), que el «pecado del Árbol Áureo» nombra a Márika, que Márika maldijo a Maliketh con hambre (sin texto),
«Puñales Negros» en la voz (→ Cuchillos Negros; tarjeta es-ES una vez).
Comentarios (R50: dentro del punto, sin anunciar pausa, ≤ 25 s, gancho al siguiente): @mandraque7 (introb, pedido) ·
@CharlieMaan (introc, crítica) · @kaelisaac6114 + @JohnMaldonado-f8g9i + @Alexander-0009 (p4c) · @razaelnozaczerreitug4744
(p3c, crítica) · @frikisdg586 (p2b) · @CaluSeet (p1, corrección) · @cesarleon9933 (p1c) ·
@Aldahirxf + @leere2586 (cierrec).
Sonidos nombrados = tramo audible con `post` (regla 31-oct / regla 10): intro s_dios_maldito · p4 s_dectus · p3 s_ansbach ·
p3b s_cornamentado · p1 s_plegaria · p1b s_ella_lo_desea · p1c s_roderika (sfx/_fuentes.txt).
"""

TITULO = "5 atrocidades de Márika que el juego te ESCONDIÓ"
ARCHIVO = "er_marika_atrocidades"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 80
# el Profeta (ElevenLabs God - Deep, Powerful). Corchetes SOBRIOS: nada de risas ni alegría (el usuario, 11-nov-2026).
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {"Miquella": "Miquéla", "Messmer": "Mésmer", "Maliketh": "Málikez", "Hewg": "Jiug", "Queelign": "Cuílin"}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    # franjas negras de origen (131 px de 1080 = 12 %) en el tráiler de la historia (TRN, K_03kFqWfqs: 024/031/033/035) y
    # en el del DLC (TR, 6uT8wGtB3yQ: 009/014/086) → .13 por lado. Marca de agua «GAMING WITH ABYSS» de hBhUUbpOAxg (032/037):
    # ocupa la franja de abajo de x≈50 % a 98 % (y 93-98,5 %), así que se quita por ABAJO (8 %), no por la derecha (1-dic-2026).
    recorte_por={**{s: .13 for s in ('scene-009', 'scene-014', 'scene-024', 'scene-031', 'scene-033', 'scene-035',
                                     'scene-086')},
                 **{s: (0.0, 0.0, 0.0, .08) for s in ('scene-032', 'scene-036', 'scene-037')},
                 # logo del canal (cuadrito arriba-dcha., y ≤ 5,7 %) en 100% Guides (iKCoZEBuqPI): 107/110/111
                 **{s: (0.0, .07, 0.0, 0.0) for s in ('scene-107', 'scene-110', 'scene-111')}},
    yt=dict(sufijo="Elden Ring", min_s=45, max_min=1500, alto=1080,
            evitar_canales=["Fextralife", "Lance McDonald", "IGN", "ConCon", "PowerPyx", "FP Good Game", "Erudur Gaming", "GAMER ZONE",
                            "Horizon Gaming", "Zullie the Witch", "Winter Valis", "Mage Infa", "Nate Sandhart", "Shaded Grin", "cad5150",
                            "Taveris the Red", "Cravotato", "NeoJetty", "VaatiVidya", "Ambient Souls", "Gamerpillar", "Shirrako", "pgp"]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(   # sin uso: la música es la OST oficial (regla del 23-oct-2026, audio/ost/ + armar_musica_ost.py)
    estilo="Dark gothic fantasy orchestral underscore, instrumental only.",
    escenas={},
)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "post": 12.8, "frases": [
        "En la Mesa Redonda hay un viejo encadenado a un yunque. Te arregla las armas y te las mejora.",
        "Pero si te quedas cerca un rato, lo oyes hablar solo mientras golpea el metal. Y lo que dice no es de un herrero cualquiera. Escúchalo.",
    ]},
    {"id": "introb", "frases": [
        "Tiene que matar a un dios. A un maldito dios. [short pause] ¿A cuál? Eso lo vas a saber en el número uno. Y te adelanto que la respuesta no te va a gustar nada.",
        "Esta es la Reina Márika la Eterna. La diosa de las Tierras Intermedias, la que fundó la Orden Dorada, la que hoy está rota y clavada dentro del Árbol Áureo.",
        "Hace unos meses, este canal hizo un video corto con sus cinco peores atrocidades. El exilio de Godfrey. La guerra contra los gigantes de fuego. Sus hijos escondidos en las cloacas. Los cornamentados. El Círculo de Elden hecho pedazos.",
        "Desde entonces, cada una de esas cinco la hemos contado entera, en el video de cada uno de sus hijos. Así que hoy no se repite ni una.",
        "Hoy van las que el juego escondió. Una luz que mentía. Una orden de exterminio dicha con su propia voz. Una puerta hecha de cadáveres. Un mechón de pelo con una confesión. [short pause] Y un herrero que reza.",
        "Mandraque nos lo recordó ayer mismo: creo que tienes pendiente atrocidades de Márika. Pendiente saldado, Mandraque.",
    ]},
    {"id": "introc", "frases": [
        "Y Charlie, en el video de Messmer, nos dejó su reseña completa. Ahí la tienes: Elden Ring, versión basura de inteligencia artificial. Y Ring, escrito con dos enes.",
        "Charlie, la voz es de inteligencia artificial, eso nunca lo hemos escondido. Pero Elden Ring se escribe con una sola ene. [short pause] Hasta la máquina lo sabe.",
        "Y ahora sí. Empezamos por la luz que llevas viendo desde el primer minuto del juego.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. [short pause] La Gracia era un engaño.",
        "Desde que sales de la Capilla de la Espera, te guía una luz dorada. Los sitios de gracia donde descansas. Los rayos que te señalan el camino. Todo el juego te dice que esa luz es buena, que es la bendición de la reina.",
        "Ya lo dice su nombre: la Gracia de Márika. Ella la dio, y ella te la quitó. Los Sinluz son eso: gente a la que la Gracia abandonó.",
        "En la expansión, en el Reino de las Sombras, hay un objeto que casi nadie lee, porque es de una misión y se entrega enseguida. Se llama Iris de la Gracia. Y su descripción dice esto.",
        "En el Reino de las Sombras, este artificio fue empleado por los sacerdotes del Árbol Áureo para calmar, de forma muy efectiva, los temores de su rebaño.",
        "Su rebaño. Así llama el juego a la gente: rebaño. Y la Gracia era el artificio para tenerlo tranquilo.",
    ]},
    {"id": "p5b", "frases": [
        "Pero hay un segundo iris, hermano del primero. El Iris de la Ocultación. Mismos sacerdotes, mismo artificio. Y esta vez, la descripción dice que se usaba para intensificar los temores de su rebaño.",
        "Uno calma el miedo. El otro lo aviva. [short pause] Los mismos sacerdotes, con los dos ojos, según les conviniera.",
        "Y en japonés es todavía más duro. Las dos descripciones terminan con la misma frase, que en la versión española desapareció: era un engaño. Y por eso era eficaz.",
        "En el video de Messmer viste a Queelign recibir ese iris. Lo que no te contamos es lo que pone en la letra pequeña.",
        "Y la Gracia viene de una sola persona. La Runa de Márika lo dice: restos dorados de la Gracia concedida personalmente por la reina Márika a los héroes que se unieron a la cruzada por ella. El brillo de la Gracia de la reina Márika ciega hasta a los más hábiles.",
        "Ciega. [short pause] Lo pone la propia runa.",
    ]},
    {"id": "p5c", "frases": [
        "Y a los que ella elegía de verdad, los marcaba. La Marca cicatrizada de Márika es un ojo grabado con una Runa de Elden. Se dice que es el sello de la Reina Márika, y que representa el deber de por vida de los elegidos por los dioses.",
        "Su hermana mayor, la Marca ulcerada, termina la frase: la pesada carga carcome al portador, como una maldición de la que no es posible librarse.",
        "Así que esto es lo que te ofrecía la reina. Una luz que calma o que asusta, según convenga. Y a sus favoritos les dejaba un ojo grabado que ya no se quita nunca.",
        "Si la Gracia era el palo y la zanahoria, ahora toca ver qué pasaba con los que no querían ni lo uno ni lo otro.",
    ]},
    {"id": "p4", "post": 18.9, "frases": [
        "Número cuatro: la orden de matarlos a todos, hasta el último.",
        "Para subir a la meseta de Altus hay un ascensor gigante, el Gran Ascensor de Dectus. Casi todo el mundo lo activa y sube sin mirar atrás.",
        "Pero si descansas en la gracia que hay al lado y esperas, aparece Melina. Y te recita, palabra por palabra, unas palabras que dejó grabadas la propia Márika. Escúchalo.",
    ]},
    {"id": "p4b", "frases": [
        "Y lo que dice es esto: el Árbol Áureo lo gobierna todo. La elección es tuya. Únete a la Orden, o despójate de ella, y arrástrate por los márgenes como un advenedizo sin poder.",
        "Únete o arrástrate. Ese era el trato. Y el clérigo Corhyn, en la Mesa Redonda, te explica en qué consiste la Orden: se funda en el principio de que Márika es el único dios verdadero.",
        "Ahora mira lo que la Orden hacía con los que no encajaban. En el video de Maliketh conociste a D, el cazador de quienes viven en la muerte. Hoy toca lo que dice cuando le hablas varias veces.",
        "Dice que esos muertos que caminan quedan fuera de los principios de la Orden Dorada. Que su mera existencia mancha la guía del oro. Y que por eso hay que exterminar a esas alimañas. Hasta el último.",
        "Alimañas. Y el juego te da el arma para hacerlo. La Letanía de una muerte digna, un encantamiento de los fundamentalistas de la Orden Dorada. Su descripción acaba así: la función de estos cazadores es erradicar la causa profanada. Todo por la perfección de la Orden Dorada.",
        "Todo por la perfección. [short pause] Así habla un exterminio cuando tiene buena caligrafía.",
    ]},
    {"id": "p4c", "frases": [
        "Y ahora la parte que casi nadie conecta. ¿De dónde salen quienes viven en la muerte? De una raíz que brota bajo el Árbol Áureo, la raíz mortuoria. Y esa raíz crece del cadáver de Godwyn, el Dorado. El primer semidiós en morir, la Noche de los Cuchillos Negros.",
        "Godwyn era hijo de Márika. [short pause] La Orden de su madre manda exterminar a los que nacen del cuerpo de su hijo.",
        "Por cierto, John lleva nueve días escribiendo: esperando a Godwyn, que el Príncipe de la Muerte sea vengado. Aquí lo tienes, John. Muerto, pero lo tienes.",
        "Y Kaelisaac, desde México, nos dijo que lo de la Noche de los Puñales Negros se escuchaba raro. Tiene su explicación: en España el juego la llama así, Puñales. Pero a las asesinas de esa misma noche las llama de los Cuchillos Negros. Así que, a partir de hoy, Cuchillos. Ni el propio juego se ponía de acuerdo.",
        "Y Alexander nos cuenta que, ahora que conoce sus historias, ve a cada enemigo con otros ojos, y matarlos le resulta más placentero. Alexander, la Orden Dorada pensaba exactamente igual.",
    ]},
    {"id": "p4d", "frases": [
        "Pero no todos en la Mesa Redonda pensaban como el cazador. Rogier, el hechicero, te lo dice sin rodeos: esas almas no han cometido ningún delito. Tienen todo el derecho a vivir. Solo tuvieron la mala suerte de tocar un fallo de la Orden.",
        "Un fallo de la Orden. No un crimen suyo. Un fallo del sistema de Márika, y los que pagaban eran ellos.",
        "Y Fia, la Consorte de los Finados, te pide lo mismo con otras palabras: que detengas la persecución de quienes viven en la muerte. Y a los de la Orden los llama brutos dogmáticos.",
        "La reina que te ofrecía la Gracia también firmaba las listas de los que había que borrar. [short pause] Y para eso no hacía falta ser un monstruo. Bastaba con no encajar.",
        "Y ahora vamos a ver de dónde sacó ella su divinidad. Porque para eso también hizo falta una pila de cuerpos.",
    ]},
    {"id": "p3", "post": 15.5, "frases": [
        "Número tres. [short pause] Un dios que conocemos demasiado bien.",
        "En el Reino de las Sombras hay una torre gigantesca, la de los cornamentados, los que el juego llama Hornsent. En lo alto está Enir-Ilim, su ciudad sagrada. Y al final de la escalinata, una puerta enorme: la Puerta de la Divinidad.",
        "Desde lejos parece de piedra. De cerca, no. Las columnas están hechas de cadáveres, innumerables cuerpos prensados y fundidos unos con otros hasta formar el marco.",
        "Ahí es donde Miquella intenta convertirse en dios, eso ya lo contamos en el video de Radahn. Lo que no contamos es lo que dice Ansbach, el viejo caballero de Mohg, cuando te habla de esa puerta en confianza. Escúchalo.",
    ]},
    {"id": "p3b", "post": 7.0, "frases": [
        "Y lo que dice es esto: la torre de las sombras guarda una puerta divina. Era un secreto bien guardado. Esa puerta fue una vez la cuna de un dios. De un dios que conocemos demasiado bien.",
        "Un dios que conocemos demasiado bien. [short pause] Ansbach no dice el nombre. Ojo con esto, porque el juego no lo confirma. Pero en todo Elden Ring hay muy pocos dioses que conozcamos. Y solo una nació en ese reino.",
        "Márika era de ahí. En la expansión se descubre que nació en una aldea de chamanas del Reino de las Sombras, una aldea que los cornamentados maltrataban.",
        "Y lo que hizo después ya lo contamos en el video de Messmer: mandó a su hijo a quemar a los cornamentados. Pero hay alguien que lo resume en una sola línea. El Cornamentado, el que te acompaña en la expansión. Escúchalo.",
    ]},
    {"id": "p3c", "frases": [
        "Y lo que dice es esto: el Árbol Áureo es el enemigo de mi pueblo. Traicionados por Márika durante mucho tiempo, y luego entregados a las llamas.",
        "Traicionados. No vencidos: traicionados. Primero la traición, luego el fuego. Y al final de su historia, cuando su odio se cumple, le habla a ella directamente: tu señor ha caído. Y tú eres la siguiente, Márika.",
        "Así que esta es la pregunta que el juego deja en el aire: ¿subió Márika a esa puerta de cadáveres para hacerse diosa, y luego quemó a los que la habían construido?",
        "Por cierto, Razael nos escribió en el video de Messmer: me causa intriga, pero el de Malenia estaba lleno de falacias, sesgos y errores de lore, y me puedo esperar lo mismo de este.",
        "Razael, en este video, cada cita sale de una descripción o de un diálogo del juego, y lo que no está confirmado lo decimos como pregunta. Si encuentras una falacia, trae el objeto. Nosotros ya llevamos tres.",
        "Y un dato antes del número dos: hoy somos mil cuatrocientos sesenta en el canal, y el siguiente objetivo son dos mil. Para llegar no hace falta ninguna puerta de cadáveres. Basta con el botón de suscribirse.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. [short pause] La confesión que nadie oyó.",
        "Volvamos a la aldea donde nació. Se llama la Aldea del Chamán, y casi nadie la ha visto, porque está escondida.",
        "Detrás de la Fortaleza sombría, junto a una de sus gracias, hay una estatua de Márika. Si haces delante de ella el gesto de Oh, madre, se abre el camino. Si no, nunca sabes que existe.",
        "Y en la entrada te esperan dos Centinelas agrestes, los caballeros dorados que guardan los caminos del Árbol. Cada uno lleva una Bendición de Márika.",
        "Ese objeto lo conocimos en el video de Messmer, y su descripción dice: creada por Márika para Messmer. Fue la única que preparó.",
        "La única. [short pause] Entonces, ¿qué hacen dos guardianes de su aldea natal con ella? El juego no lo explica. Y no es lo más raro de este sitio.",
    ]},
    {"id": "p2b", "frases": [
        "Dentro, entre campos de flores, hay un tronco enorme. Y dentro del tronco, un talismán pequeño: la Trenza dorada.",
        "Su descripción dice esto. Una trenza de cabello dorado cortada. La ofrenda de la reina Márika a la Matriarca. [short pause] La Matriarca es la anciana del pueblo; en japonés, la Gran Madre.",
        "Y termina así. ¿Cuál fue su plegaria? ¿Su deseo, su confesión? No queda nadie para responder, y Márika nunca regresó a casa.",
        "Una confesión. En japonés la palabra es la de la confesión religiosa, la del pecador ante el sacerdote. La diosa de la Orden Dorada volvió una vez a su pueblo, dejó un mechón de pelo, confesó algo, y no volvió jamás.",
        "En el video de Melina vimos que también bañó su aldea en oro, a sabiendas de que allí ya no quedaba nadie a quien sanar. Primero el oro, para nadie. Luego la confesión, ante nadie.",
        "Frikis nos cuenta que se ha pasado el juego y la expansión más de diez veces, y que aun así sigue descubriendo cosas en estos videos. Frikis, una pregunta: en esas diez partidas, ¿cuántas veces le hiciste el gesto a la estatua?",
    ]},
    {"id": "p2c", "frases": [
        "¿Y qué confesó? Ojo, que esto el juego no lo dice. Pero en Nightreign, el juego hermano, hay una runa que habla de una tribu que vio lo que no debía ver. Y lo que vieron fue, palabra por palabra, el pecado del Árbol Áureo. Por esa intrusión, fueron castigados.",
        "El pecado del Árbol Áureo. No nombra a Márika. Pero el Árbol Áureo es su Orden, y el que lo vio, lo pagó.",
        "Así que hay un pecado que no se podía ver. Y una diosa que fue a confesar algo en secreto, a la aldea de la que salió, y que escondió el camino detrás de un gesto.",
        "Lo que sea que confesó, se lo llevó la Matriarca. [short pause] Y ahora vamos con alguien que no pudo esconder nada, porque lo tienen encadenado a la vista de todos.",
    ]},
    {"id": "p1", "post": 18.1, "frases": [
        "Número uno. [short pause] El herrero que reza.",
        "Antes de empezar, una corrección. Calu nos escribió que Márika maldijo a Maliketh con el hambre eterna, y que lo engañó para dejarlo atrapado en Farum Azula.",
        "Calu, eso no lo dice ningún texto del juego. Lo único escrito es que ella lo traicionó, y eso ya lo contamos. Pero si buscas a alguien a quien Márika sí maldijo, con su nombre en la frase, está aquí al lado. En la Mesa Redonda.",
        "Es el Maestro herrero Hewg, el viejo del yunque del principio. Él mismo te lo dice si le preguntas: es un prisionero. Esas son sus cadenas. Atrapado en la Mesa Redonda, sin poder morir, forjando armas para necios como tú.",
        "Y cuando le preguntas por qué sigue, contesta que forjar le ayuda a olvidar. A olvidar el terror que le da ella.",
        "Ella. No dice el nombre. Pero si te acercas a su espalda sin que te vea, lo oyes rezar. Escúchalo.",
    ]},
    {"id": "p1b", "post": 14.5, "frases": [
        "Y lo que dice es esto: su divinidad, tened piedad y concededme el perdón. El camino aún es largo. Un dios no cae fácilmente. Pero un día, sin falta, tendréis vuestro deseo. Así que, por favor, perdonadme, reina Márika.",
        "Le pide perdón a Márika. [short pause] Por no haber matado todavía a un dios.",
        "Y si le pillas rezando, se enfada: esas palabras no eran para ti, sus plegarias son suyas y de nadie más. Nadie tenía que saberlo.",
        "Pero la frase que lo explica todo llega al final. Cuando le llevas un arma y la sube al máximo, Hewg por fin la da por buena. Escúchalo.",
    ]},
    {"id": "p1c", "post": 11.1, "frases": [
        "Y lo que dice es esto: ahora empúñala, y mátalos. A los semidioses. Y a su dios. La propia reina Márika lo desea.",
        "Márika encadenó a un herrero que no puede morir, para que fabricara, sin descanso, las armas que iban a matar a sus hijos. Y a ella misma.",
        "Y no lo decimos nosotros. Roderika, la chica que trabaja a su lado, lo sabe. Dice que a Hewg le hicieron un encargo: forjar un arma capaz de matar a un dios. Y que ella no puede verlo como otra cosa que una maldición. Una maldición terrible, que le puso la reina Márika.",
        "Y al final, cuando todo se rompe, Roderika te pide una sola cosa. Escúchalo.",
    ]},
    {"id": "p1d", "frases": [
        "Y lo que dice es esto: así que mátala, con las armas que él forjó. Mata al dios. A Márika, que nos maldijo a todos.",
        "Ahí está el dios del principio. [short pause] El maldito dios que Hewg tiene que matar es Márika. Y fue Márika la que se lo mandó.",
        "César nos cuenta que trabaja en un barco, encerrado veinticuatro horas, cinco meses seguidos, y que estos videos lo han mantenido cuerdo. César, Hewg lleva encerrado en esa mesa desde antes de que tú nacieras. Y nadie le puso ni un video.",
        "Cuando Hewg muere, al final del juego, sus últimas palabras no son para ti. Dice que uses su obra maestra para matar a un dios. Y que cumplas su promesa. Su promesa a la reina Márika.",
        "Hasta el último aliento. El prisionero murió cumpliendo la voluntad de la diosa que lo encadenó. [short pause] Y la voluntad de la diosa era morir.",
    ]},
    {"id": "cierre", "frases": [
        "Esa es la lista. Una luz que calmaba o asustaba al rebaño, según conviniera. Una orden de exterminio dicha con su propia voz. Una puerta de cadáveres en la torre de un pueblo traicionado. Una confesión que nadie oyó. Y un herrero encadenado para fabricar la muerte de su propia reina.",
        "Y queda una última cosa. En Leyndell, ya convertida en ceniza, en el dormitorio de la reina, hay otro eco de Márika. Casi nadie se para a leerlo, porque llegas ahí con prisa, justo antes del final.",
        "Habla con Radagon, su otra mitad. Le llama perro leal de la Orden Dorada. Le dice que todavía no se ha convertido en ella. Que todavía no es un dios. Y termina así: rompámonos los dos, mi otro yo.",
        "Rompámonos los dos. [short pause] La diosa que encadenó a un herrero para que la matara también se quería romper a sí misma. Puede que eso fuera lo que confesó.",
    ]},
    {"id": "cierreb", "frases": [
        "Y dos comentarios para despedir. Desde la sección de abajo nos escribió Aldahir: ya me suscribí, gracias a ti he aprendido el lore del juego mientras lo juego. Y Leere dice que el contenido es de primera clase, que es sublime.",
        "Gracias a los dos. Y a todos: cada comentario se lee, uno por uno, y con ellos se decide lo que viene. Ahora mismo, los que más piden son el Zampaheces y Midra, el Señor de la Llama Frenética. Dinos cuál va primero.",
        "En el canal tienes las atrocidades de Radagon, Miquella, Malenia, Ranni, Melina, Radahn, Morgott, Mohg, Godrick, Godfrey, Rykard, Messmer, Maliketh, y las tuyas. Suscríbete, que vamos por los dos mil.",
        "Y si te gustan estas historias de dioses con las manos sucias, Crónicas de Tamriel, nuestro canal hermano, cuenta los secretos de Skyrim. Te lo dejo aquí al final.",
        "Y la próxima vez que Hewg te mejore un arma, fíjate en lo que dice al devolvértela. [long pause] No la está forjando para ti.",
    ]},
]

CER_MAX_POR_FRASE = {'introb_5': 0.054, 'introc_0': 0.018, 'introc_1': 0.019, 'p5b_3': 0.036, 'p5b_4': 0.016, 'p4b_1': 0.023, 'p4c_1': 0.014, 'p4d_1': 0.015, 'p3_1': 0.002, 'p3_3': 0.019, 'p2_3': 0.018, 'p2c_1': 0.015, 'p1_1': 0.018, 'p1_3': 0.019, 'p1b_3': 0.021, 'p1c_2': 0.021, 'p1c_3': 0.019, 'p1d_1': 0.035, 'p1d_3': 0.016, 'cierre_1': 0.015, 'cierreb_1': 0.014, 'cierreb_2': 0.068, 'cierreb_4': 0.036}
GAP_MAX_POR_FRASE = {'introb_5': 0.46, 'introc_0': 0.43, 'introc_1': 0.62, 'p5b_3': 0.58, 'p5b_4': 0.57, 'p4b_1': 0.46, 'p4c_1': 0.91, 'p4d_1': 0.46, 'p3_1': 0.63, 'p3_3': 0.56, 'p2_3': 0.49, 'p2c_1': 0.51, 'p1_1': 0.62, 'p1_3': 0.64, 'p1b_3': 0.61, 'p1c_2': 0.6, 'p1c_3': 0.5, 'p1d_1': 0.91, 'p1d_3': 0.6, 'cierre_1': 0.59, 'cierreb_1': 0.51, 'cierreb_2': 0.23, 'cierreb_4': 1.22}
TAIL_MAX_POR_FRASE = {'introb_5': 0.53, 'introc_0': 0.66, 'introc_1': 0.62, 'p5b_3': 0.73, 'p5b_4': 0.74, 'p4b_1': 0.69, 'p4c_1': 0.3, 'p4d_1': 0.53, 'p3_1': 1.04, 'p3_3': 0.62, 'p2_3': 0.61, 'p2c_1': 0.56, 'p1_1': 0.74, 'p1_3': 0.9, 'p1b_3': 0.75, 'p1c_2': 0.89, 'p1c_3': 0.4, 'p1d_1': 0.57, 'p1d_3': 0.99, 'cierre_1': 0.8, 'cierreb_1': 0.91, 'cierreb_2': 0.9, 'cierreb_4': 0.59}
