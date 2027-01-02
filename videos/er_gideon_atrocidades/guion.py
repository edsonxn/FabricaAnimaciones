# -*- coding: utf-8 -*-
"""Runa Caída — «5 atrocidades de GIDEON en las que fuiste su ESPÍA» (31-dic-2026; meta mar 5-ene 12:00 CDMX). Quinto secundario con la
enmienda del 16-dic. Dossier: canales/analisis/runa_caida/dossier_gideon.md. Motor SECUENCIA YT + Kit Atlas 20-30 % al inicio (Gavilán).
19-20 min. Voz el Profeta PLANA. OST oficial. Promo al final: Crónicas de Tamriel. Única variable: el jugador le dio INFORMACIÓN.
Curva: ninguna tarjeta antes del puesto 5 (entrar antes de 1:30), fila y suscripción ANTES de la última revelación, y terminar en la
prueba más fuerte (Gideon se plantea destruir a Miquella después de que TÚ le dices dónde está).
"""

TITULO = "5 atrocidades de GIDEON en las que fuiste su ESPÍA"
ARCHIVO = "er_gideon_atrocidades"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 80
# el Profeta (ElevenLabs God - Deep, Powerful). Corchetes SOBRIOS: nada de risas ni alegría (el usuario, 11-nov-2026).
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {"Miquella": "Miquéla"}   # ElevenLabs = nombres TAL CUAL (voz.md 12-nov); solo se añade lo que se oiga mal


# las dos citas de Gideon (6,95-12,55 y 928,4-934,95): la música se agacha; a los 931,5 pega un golpe de orquesta que las tapaba
MEZCLA = dict(musica_curva=[(0, 0), (6.4, 0), (6.8, -12), (12.5, -12), (13.1, 0), (927.6, 0), (928.1, -17), (935.1, -17), (936.3, 0)])

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={"scene-001": 1.4, "scene-002": 1.4, "scene-124": 1.4},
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

# Guion v1 (31-dic). TODO parafraseado (nunca con comillas ni rótulo de cita). Las dos veces que se manda ESCUCHAR suena la voz del juego
# (intro = su alegría, T324075; p1b = la duda, T324076020). Citar como mucho una línea del juego en pantalla.
# NO decir: «quería matar a Miquella» (se lo PLANTEÓ) · que usa tu información contra ti en la pelea (depende de a quién mataste) · que ya
# sabía que todo estaba roto cuando te recibió (el juego no dice cuándo) · que mandó a Ensha · que abandonó a Hewg y Roderika a propósito.
# YA CONTADO (media frase): aldea de los albináuricos y emboscada de Ensha (er_lugares_pisaste) · poción y Dolores (er_sinluz) · espía (er_rykard).
# Comentarios (§R18/§R46/§R74; publica 5-ene → desde el 26-dic; tarjeta = la que LEE la voz, frase clave_índice):
#   @erwinarnold96 UgydDuxh2jJbwmueMBd4AaABAg (p5b_2) · @reiniercuni7332 UgyjlJ2fQ1srGnq9AYp4AaABAg (p4b_3, a mitad del bloque; burla) ·
#   @CarlosGonzalez-pz2yx UgxB7ecNVEJ2MT4dT3h4AaABAg (p3_6, corrección de Rennala) · @Jorge-de-mirrah UgxfmMKhljlVUyVAebB4AaABAg (p3b_5) ·
#   @ofm_vzla UgxSce-DL3vkrzFpxLF4AaABAg (p2_4) · @victorvillanueva1266 Ugx7TJS6JJFXK1vpbyt4AaABAg (p2c_2, burla; caduca el 5-ene) ·
#   @haspi4082 UgyylfETJgIVveSthTt4AaABAg (p1_5)
ESCENAS = [
    {"id": "intro", "pre": 0.3, "post": 4.5, "frases": [
        "Acabas de contarle a Gideon dónde está Miquella. [short pause] Escucha qué contento se pone.",
    ]},
    {"id": "introb", "frases": [
        "Llevaba toda la partida buscándolo, y se lo encontraste tú. Te felicitó, te pagó, y tú te fuiste tan tranquilo. [short pause] Lo que dijo después, cuando ya tenías tu premio en la mano, casi nadie lo oyó.",
        "Hoy, cinco atrocidades de Sir Gideon Ofnir, el Omnisciente. El hombre de la armadura que te daba consejos detrás de un escritorio, en la Mesa Redonda. En las cinco apareces tú.",
        "Y al final vamos a volver a ese despacho. [short pause] Y esta vez nos quedamos hasta que termine de hablar.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. [short pause] El refugio que dejó arder.",
        "La Mesa Redonda es tu casa. Ahí mejoras la espada, ahí gastas las runas, y ahí no puedes levantarle la mano a nadie. Es el único sitio de todo el juego donde te sientas a salvo.",
        "Hasta que llegas a la Forja de los Gigantes, y el Árbol Áureo empieza a arder. Para eso habías subido. Y cuando vuelves a la Mesa Redonda, se está quemando también.",
        "Hay fuego en los pasillos y ceniza en el aire. Hewg, el herrero, sigue golpeando el metal. Roderika te pide que la ayudes a sacarlo de ahí, y él no se quiere ir.",
        "Entonces entras al despacho de Gideon. El que lo sabe todo. Si en esta casa hay alguien con un plan para sacar a esa gente, tiene que ser él.",
        "Y te dice que no te preocupes. Que la Mesa Redonda ya cumplió con lo que tenía que hacer. [short pause] Y que él se queda un rato más, porque todavía le faltan cosas por aprender.",
        "Se está quemando la casa, y el dueño de la biblioteca quiere terminar el capítulo.",
    ]},
    {"id": "p5b", "frases": [
        "Ahora, lo justo. Ese fuego lo llevaste tú. Y el juego no dice que Gideon abandonara a nadie.",
        "Pero al otro lado del pasillo hay un herrero que no se quiere ir, y una muchacha que no lo quiere dejar. El hombre que presume de enterarse de todo te habla del edificio, y te habla de sí mismo. De ellos, ni una palabra.",
        "Erwin nos escribió que, cuando hiciéramos a Gideon, no creía que pudiéramos contar solo cinco. Erwin, tenías razón. Se nos quedó fuera una aldea entera. La de los albináuricos, que arrasaron sus hombres. Esa ya la contamos en otro video. [short pause] Si una aldea entera se quedó fuera de la lista, ya te puedes imaginar cómo está la lista.",
        "Más tarde vuelves, y el despacho está vacío. La silla, los libros, y nadie. No se despidió. [short pause] Guárdate esa silla vacía, porque luego vamos a ver adónde se fue.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. [short pause] La hija que escogió por ingenua.",
        "Nepheli Loux. La guerrera de las dos hachas, la que puede pelear a tu lado contra Godrick en el Castillo de Velo Tormentoso. Ella misma te recomienda que vayas a conocer a su padre.",
        "Ese padre es Gideon. Pero no es su padre de sangre. Ella había perdido la gracia, y él la recogió, y la adoptó. [short pause] Suena a la única cosa buena que hizo en su vida.",
        "Así que un día se lo preguntas. Por qué a ella. Y te lo explica sin ninguna vergüenza. Porque era ingenua. Y una persona que se cree todo lo que le dicen resulta muy útil.",
        "Además tenía con qué convencerla. Le prometió que, el día que él fuera Señor del Círculo, nadie volvería a pisotear a los débiles. Y ella se lo creyó.",
        "Más adelante la encuentras en la aldea de los albináuricos, furiosa, delante de los muertos. [short pause] Los muertos eran un encargo de su padre.",
        "Hay una anciana, una Lectora de Dedos, que lo cuenta sin dar nombres. Tienes que dejar que te lea las manos. Habla de uno que todo lo oye, y que mató, y mató, y no sacó nada de ello. El juego no dice quién es. [short pause] Tampoco hay tantos candidatos.",
        "Nepheli se enfrenta a los que lo hicieron. Eran peones de su padre, y él la echa. Gideon te lo resume así: empezó a sospechar, y ya no le servía.",
    ]},
    {"id": "p4b", "frases": [
        "La encuentras en la planta baja, más allá de la forja, sentada en el suelo, sin fuerzas ni para mirarte. Y el que la levanta de ahí eres tú. Le llevas las cenizas del Rey de los halcones tormentosos, y ella se acuerda de quién es.",
        "Y después de vencer a Morgott, la verás gobernando en Velo Tormentoso, junto al trono de Godrick. La muchacha que no servía para nada.",
        "Cuando vuelves con Gideon, ya se ha enterado. Te aclara que él ya no es su padre, te da las gracias, y se disculpa. [short pause] Contigo. Por el tiempo que te hizo perder.",
        "En el video del Sinluz, Reinier nos aclaró que esas atrocidades las cometes solo si quieres. Exacto, Reinier. Acabas de describir la parte grave.",
        "Y hay una versión todavía peor, porque el juego te permite matarla. Con su último aliento, Nepheli no te maldice. Le habla a él. Le pide a su padre que llegue a ser Señor del Círculo.",
        "La recogió por ingenua. [short pause] Y ella se muere votando por él.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. [short pause] El veneno que era para esa misma hija.",
        "Seluvis, el hechicero que trabaja para Ranni, te da un frasquito, y te pide que se lo hagas beber a Nepheli. La Poción de Seluvis. No hace falta ser Omnisciente para sospechar que no es un jarabe.",
        "Pero tú sabes quién es su padre, y sabes dónde tiene el despacho. Así que vas, y se lo enseñas. Alguien quiere envenenar a tu hija, y el veneno lo tengo yo.",
        "Un padre tiene muchas respuestas posibles. [short pause] La de Gideon es que él no piensa meterse. Que en la Mesa Redonda no hay reglas para esas cosas.",
        "Y después, como quien pide la sal, te pide el frasco. Que se lo dejes, que él se encarga. Y aquí mucha gente respiró tranquila. Nosotros también. En el video del Sinluz dijimos que dárselo a Gideon era la opción decente.",
        "Pues nos toca corregirnos, porque él mismo te dice para qué lo quiere. [short pause] Para reírse de Seluvis.",
        "Y ya que estamos corrigiendo: Carlos nos corrigió el video de Rennala. La segunda fase de esa pelea no es ella. Es un hechizo de su hija Ranni. Tiene razón, y varios más nos lo dijeron. Gracias, Carlos.",
    ]},
    {"id": "p3b", "frases": [
        "Y ahora prueba a decirle que no. Si antes le habías preguntado por qué Nepheli está tan hundida, sale una frase que es muy fácil perderse. Se queja. Dice que esa muchacha vale más entera que convertida en marioneta.",
        "Vale más. [short pause] Así se habla de un caballo.",
        "Y fíjate en esa palabra. Marioneta. El frasco no dice qué hace, y Seluvis tampoco. Pero Gideon reconoció la poción en cuanto se la enseñaste. [short pause] O sea, que sabía muy bien qué le iba a pasar a su hija cuando te contestó que no pensaba meterse.",
        "En el sótano de Seluvis hay otra marioneta, la de Dolores, una arquera que fue crítica y amiga de Gideon. Por ella se enemistaron él y Seluvis. Hasta dónde supo Gideon, el juego no lo dice.",
        "Lo justo: si le das el frasco, cumple. Nepheli no se lo bebe, y se salva. [short pause] Se salva porque a su padre le caía peor el otro.",
        "Jorge nunca ha jugado a Elden Ring, y aun así está aquí. Dice que es por la calidad del canal, o quizá solo porque es chismoso. Jorge, te enteras de todo sin haber pisado el sitio. [short pause] En la Mesa Redonda hay un señor que te contrataría hoy mismo.",
    ]},
    {"id": "p3c", "frases": [
        "Y si piensas que esa frialdad era solo con su hija, mira al que le cuidaba la puerta. Ensha. El de la armadura de huesos dorados, que nunca te dirigió la palabra.",
        "En cuanto consigues medio medallón secreto, Ensha te ataca dentro de la Mesa Redonda, y tienes que matarlo. Gideon te pide disculpas. Lo despacha en un momento. Y para compensarte, te dice dónde buscar la otra mitad.",
        "Gideon dice que Ensha se adelantó por su cuenta. El juego no lo confirma. Pero cuando vuelves con el medallón completo, Gideon lo recuerda una última vez. [short pause] Para decirte que tú has llegado más lejos que él.",
        "Ese fue el funeral de su mano derecha. Una comparación, y te la ganaste tú.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. [short pause] Estaba todo roto, y te mandó a arreglarlo.",
        "Acuérdate del principio. Gideon te explicó cómo funcionaba esto. Reúne las Grandes Runas. Ve a escuchar a los Dos Dedos. Hablaba de ellos como se habla de una autoridad.",
        "Y tú fuiste. Mataste a un semidiós, te plantaste delante de dos dedos gigantes, y una anciana te fue traduciendo lo que el mundo esperaba de ti.",
        "Ahora abre el inventario, y busca un encantamiento. La Fortaleza divina de señor. Te lo da el propio Gideon, cuando vences a Malenia y le hablas de las raíces del Árbol Hierático.",
        "Ofm la acaba de vencer en su octava partida, a base de parry y de puro sufrimiento, y nos lo contó. Ofm, enhorabuena, eso no lo hace cualquiera. Pero cuéntaselo también a Gideon. [short pause] Él paga.",
        "La mayoría mira para qué sirve, ve que es una defensa, y lo guarda. Léelo. Cuenta que Gideon tuvo una audiencia larguísima con los Dos Dedos. Y que allí lo entendió. Todo llevaba mucho tiempo roto. Los Dedos, que ya solo temblaban. Y el Árbol Áureo también.",
        "El hombre que te mandó a escuchar a los Dedos acabó sabiendo que estaban rotos.",
        "El juego no dice qué día se enteró. Pudo ser antes de conocerte, o pudo ser después. Lo que sí sabemos es qué día te lo contó a ti.",
    ]},
    {"id": "p2b", "frases": [
        "Fue después de Morgott. Cuando ya habías derrotado al último rey de Leyndell, y el Árbol te había cerrado el paso con una pared de espinas. Cuando ya no te quedaba otra.",
        "Ahí lo admite. Los Dos Dedos están rotos, y desde hace mucho. Y te anima a cometer el mayor pecado que existe en ese mundo. Quemar el Árbol. [short pause] Y allá vas tú, cruzando la nieve, con su bendición.",
        "¿Te acuerdas de la silla vacía? Aquí es donde estaba. En la capital cubierta de ceniza, a unos pasos del trono. De pie, con el cetro en la mano. Esperándote a ti.",
        "El mismo hombre que te enseñó el camino para ser Señor, te dice que nadie debe serlo. Que la reina Márika quiere que sigamos luchando. Para siempre.",
        "Y empieza a lanzarte hechizos que conoces. El de Rykard. El de Malenia. El de Mohg. Se ha dicho mil veces que los aprendió de lo que tú le contabas. [short pause] Pues no. Depende de a quién hayas matado, se lo cuentes o no. A esas alturas ya ni siquiera necesitaba preguntarte.",
    ]},
    {"id": "p2c", "frases": [
        "¿Y por qué cambió de idea? Está escrito en la armadura que le quitas al cadáver. Cuenta que se asomó a la voluntad de la reina Márika. Y que lo que vio lo hizo temblar.",
        "Solo da una pista: un final que no debería ocurrir. El hombre que quería saberlo todo, una vez, supo de más.",
        "Víctor preguntó si este canal es para gente que, después de tanto tiempo, todavía no se sabe el lore. Víctor, en la Mesa Redonda también había uno que ya se lo sabía todo. [short pause] Y mira cómo acabó el informe.",
    ]},
    {"id": "cierre", "frases": [
        "Antes de la última, la fila. Ahí siguen Parches, Rellana, y la llama frenética. Escribe abajo cuál quieres. [short pause] Aquí el informe sí se lee entero.",
        "Y suscríbete. Gideon te pagaría con un hechizo. Nosotros, con otro video en unos días.",
    ]},
    {"id": "p1", "frases": [
        "Número uno. [short pause] Miquella, el semidiós que nadie encontraba.",
        "Antes de esa pelea en la ceniza hay una conversación que puedes no ver nunca. Para que exista tienes que vencer a Mohg, el Señor de la Sangre, y volver a la Mesa Redonda antes de vencer a Maliketh. Si te adelantaste, la perdiste.",
        "A Gideon le faltaban cuatro. De Radahn, de Rykard y de Morgott sabía. Pero el que más se le resistía era Miquella, el semidiós que nunca creció. En el Árbol Hierático, donde debía estar, solo quedaba un cascarón vacío.",
        "Todos sus ojos, y todos sus oídos, y no daba con él. [short pause] Tú sí.",
        "Bajaste al Palacio de Mohgwyn. Cruzaste el lago de sangre. Y al fondo, detrás de Mohg, viste el capullo, con un brazo seco colgando por fuera. Y fuiste a contárselo, como un buen alumno.",
        "Haspi hace justo lo contrario. Cuando encuentra a Lusat, no se lo dice a Sellen. Se lo calla, y así su maestra no termina convertida en una bola de cabezas. Haspi, eres la única persona de las Tierras Intermedias que ha entendido para qué sirve un secreto. [short pause] Los demás fuimos a contarlo.",
    ]},
    {"id": "p1b", "post": 6.0, "frases": [
        "Gideon se pone contentísimo. Te felicita. Te entrega la Ley de causalidad, un encantamiento, y ahí se acaba el trato. Coges el premio, y te vas. Es lo que hace casi todo el mundo.",
        "Pero si le hablas otra vez, sigue pensando en voz alta. Dice que, si Miquella sigue dormido en su capullo, todo irá bien.",
        "Y entonces dice esto. [short pause] Escúchalo.",
    ]},
    {"id": "p1c", "frases": [
        "Que quizá sería más seguro destruirlo. Porque Miquella es lo único que sigue siendo un misterio para él.",
        "Seamos exactos. No lo hizo. No mandó a nadie, y el juego no vuelve a hablar del asunto. Solo se lo planteó, delante de ti, medio minuto después de darte las gracias.",
        "Y si jugaste la expansión, a lo mejor estás pensando que tenía razón. Puede ser. Pero Gideon no sabía nada de eso. No habló de lo que Miquella había hecho, ni de lo que iba a hacer. [short pause] Habló de que no lo entendía.",
        "Y así encaja todo lo demás. Lo que ya no le sirve, que arda. Y lo que no entiende, mejor que no exista.",
        "Ese capullo llevaba muchísimo tiempo escondido debajo de la tierra. Y la dirección no se la dio ninguno de sus espías. [short pause] Se la diste tú.",
        "Si te gustan los secretos que están escritos y nadie lee, en Crónicas de Tamriel, nuestro canal hermano, los sacamos de Skyrim. Te lo dejo aquí al final.",
        "Se hacía llamar el Omnisciente. Pero un hombre que lo sabe todo no necesita preguntar. [long pause] Y Gideon, a ti, te preguntaba siempre.",
    ]},
]

# 31-dic: cotejadas palabra por palabra con _coteja.py: solo cambia la ortografía de los nombres propios
CER_MAX_POR_FRASE = {'introb_1': 0.018, 'p5_3': 0.037, 'p4_1': 0.046, 'p4_7': 0.022, 'p4b_1': 0.023, 'p4b_3': 0.021, 'p4b_4': 0.018, 'p3_1': 0.049, 'p3_5': 0.017, 'p3_6': 0.017, 'p3b_2': 0.02, 'p3b_3': 0.018, 'p3b_4': 0.026, 'p2b_0': 0.026, 'p1_2': 0.039, 'p1_4': 0.025}
TAIL_MAX_POR_FRASE = {'p5_3': 1.16, 'p5b_1': 1.05, 'p5b_2': 1.04, 'p3b_5': 1.07, 'p2_1': 1.07, 'p2_5': 1.16, 'cierre_0': 1.06, 'p1_4': 1.11, 'p1c_2': 1.07}
