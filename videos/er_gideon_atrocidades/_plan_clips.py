# -*- coding: utf-8 -*-
"""PLAN de clips de Runa (lo lee asignar_clips.py): frase → [(id de YouTube o «L:<video>/<medio>», ini, fin, qué se ve[, recorte x0,y0,x1,y1])].
«POR MIRAR» = nadie lo ha visto: el rango es donde BUSCAR; al bajarlo, mirar la hoja y cambiarlo por cortes ≤ 4 s. El plan viejo (solo «desde») quedó en plan_frases_31dic.json.
VENTANAS de clip real OBLIGATORIAS sobre tomas: 70.85-77.94 · 280.99-284.14 · 412.80-418.50 (ya descontadas de TAPA)."""
import os
M = "POR MIRAR: "; CRUDOS = []; CAJA = {}; GAMA = {}; ANCLAS = {}; COM = {}; RESPALDO = {}
TAPA = [(12.6, 18.5), (22.25, 48.62), (56.0, 70.55), (78.24, 122.38), (132.26, 148.25), (173.34, 186.99), (247.06, 280.69), (284.44, 289.87), (383.74, 412.5), (418.8, 430.63)]
RELLENO = []
PLAN = {
# 0.6-6.8 Acabas de contarle a Gideon dónde está Miquella. Escucha qué contento se pone.
 'intro_0': [('QiBbpaIssO0', 816, 831, M + 'VOZ DEL JUEGO: Gideon se alegra por Miquella; el clip y ambiente_por salen del MISMO segundo [cap]')],
# 12.6-27.3 Llevaba toda la partida buscándolo, y se lo encontraste tú. Te felicitó, te pagó, y tú te fuiste tan tranquilo. Lo que dijo después, cuando ya tenías 
 'introb_0': [('OKtLcC76vDo', 5, 20, M + 'Gideon recibe la noticia, otra toma [cap: segundo sin mirar]'), ('-5WmVZg9iEA', 2, 17, M + 'entra al estudio [er_]'), ('_RnAiV_mGZ4', 5, 20, M + 'Gideon habla de Miquella [cap: segundo sin mirar]')],
# 27.9-41.5 Hoy, cinco atrocidades de Sir Gideon Ofnir, el Omnisciente. El hombre de la armadura que te daba consejos detrás de un escritorio, en la Mesa Redonda.
 'introb_1': [('kZ4pC3lkIKU', 2, 17, M + 'Gideon tras el escritorio, 720p [er_]'), ('fYz6wYgdZfw', 2, 17, M + 'Gideon de cerca [er_]'), ('Huip3TdEOdU', 2100, 2115, M + 'la Mesa Redonda [er_]'), ('Huip3TdEOdU', 2480, 2495, M + 'Gideon en su despacho [er_]')],
# 42.2-48.7 Y al final vamos a volver a ese despacho. Y esta vez nos quedamos hasta que termine de hablar.
 'introb_2': [('lQE8TsVov68', 180, 195, M + 'el despacho [er_]'), ('kZ4pC3lkIKU', 20, 35, M + 'Gideon, plano cerrado [er_]')],
# 51.4-55.4 Número cinco. El refugio que dejó arder.
 'p5_0': [('0yndyIE4jdA', 2, 17, M + 'la Mesa Redonda en llamas [cap: segundo sin mirar]')],
# 55.7-69.7 La Mesa Redonda es tu casa. Ahí mejoras la espada, ahí gastas las runas, y ahí no puedes levantarle la mano a nadie. Es el único sitio de todo el jueg
 'p5_1': [('SaDOaZn0OQ0', 168, 183, M + 'salón de la Mesa Redonda [LOCAL]'), ('Huip3TdEOdU', 2216, 2231, M + 'Hewg en el yunque [er_]'), ('Huip3TdEOdU', 2156, 2171, M + 'Roderika sentada [er_]'), ('SaDOaZn0OQ0', 230, 245, M + 'pasillos [LOCAL]')],
# 70.0-81.9 Hasta que llegas a la Forja de los Gigantes, y el Árbol Áureo empieza a arder. Para eso habías subido. Y cuando vuelves a la Mesa Redonda, se está que
 'p5_2': [('-q7O-BrN5Jg', 88, 103, M + 'nieve, camino de la Forja [er_]'), ('L-7qooc9Lm0', 18, 33, M + 'la Forja [er_]'), ('L-7qooc9Lm0', 84, 99, M + 'el Árbol se incendia [er_]'), ('yr70M7htIyI', 20, 35, M + 'vuelta a la Mesa en llamas [er_]')],
# 82.2-94.6 Hay fuego en los pasillos y ceniza en el aire. Hewg, el herrero, sigue golpeando el metal. Roderika te pide que la ayudes a sacarlo de ahí, y él no se
 'p5_3': [('yr70M7htIyI', 30, 45, M + 'fuego en los pasillos [er_]'), ('yr70M7htIyI', 60, 75, M + 'Hewg golpea el metal con fuego [er_]'), ('yr70M7htIyI', 100, 115, M + 'Roderika pide ayuda [er_]'), ('yr70M7htIyI', 150, 165, M + 'Hewg rezando / no se va [er_]')],
# 94.9-104.9 Entonces entras al despacho de Gideon. El que lo sabe todo. Si en esta casa hay alguien con un plan para sacar a esa gente, tiene que ser él.
 'p5_4': [('0yndyIE4jdA', 12, 27, M + 'se entra al despacho con humo [cap: sin mirar]'), ('QiBbpaIssO0', 847, 862, M + 'Gideon, Mesa en llamas [cap]')],
# 105.2-116.8 Y te dice que no te preocupes. Que la Mesa Redonda ya cumplió con lo que tenía que hacer. Y que él se queda un rato más, porque todavía le faltan cosa
 'p5_5': [('0yndyIE4jdA', 30, 45, M + '«no te preocupes» [cap: sin mirar]'), ('QiBbpaIssO0', 861, 876, M + 'se queda a aprender [cap]')],
# 117.1-122.4 Se está quemando la casa, y el dueño de la biblioteca quiere terminar el capítulo.
 'p5_6': [('0yndyIE4jdA', 60, 75, M + 'Gideon y sus libros, fuego [cap: sin mirar]')],
# 123.5-131.3 Ahora, lo justo. Ese fuego lo llevaste tú. Y el juego no dice que Gideon abandonara a nadie.
 'p5b_0': [('d2FRpV9KrkY', 1586, 1601, M + 'la nieve y la Forja [er_]'), ('yr70M7htIyI', 40, 55, M + 'Mesa ardiendo [er_]')],
# 132.0-148.2 Pero al otro lado del pasillo hay un herrero que no se quiere ir, y una muchacha que no lo quiere dejar. El hombre que presume de enterarse de todo te
 'p5b_1': [('yr70M7htIyI', 70, 85, M + 'Hewg [er_]'), ('yr70M7htIyI', 180, 195, M + 'Roderika y Hewg [er_]'), ('yr70M7htIyI', 195, 210, M + 'Roderika [er_]'), ('0yndyIE4jdA', 45, 60, M + 'Gideon habla de sí mismo [cap: sin mirar]')],
# 148.8-172.4 Erwin nos escribió que, cuando hiciéramos a Gideon, no creía que pudiéramos contar solo cinco. Erwin, tenías razón. Se nos quedó fuera una aldea enter
 'p5b_2': [('U-IMQVYeI8s', 30, 45, M + 'la aldea, de lejos [er_]'), ('Ogs11ER9u34', 2120, 2135, M + 'la aldea en llamas [er_]'), ('U-IMQVYeI8s', 91, 106, M + 'cadáveres de albináuricos [er_]'), ('Ogs11ER9u34', 2280, 2295, M + 'la aldea [er_]')],
# 173.0-187.0 Más tarde vuelves, y el despacho está vacío. La silla, los libros, y nadie. No se despidió. Guárdate esa silla vacía, porque luego vamos a ver adónde 
 'p5b_3': [('rTz4PyJYphw', 224, 239, M + 'PROVISIONAL: hace falta el despacho VACÍO (grabarlo o buscarlo); si no hay clip lo hace T2 del Atlas, sin la figura [falta]')],
# 189.6-193.6 Número cuatro. La hija que escogió por ingenua.
 'p4_0': [('kEbyJcUMPGk', 3, 18, M + 'Nepheli, cara [er_]')],
# 194.0-206.2 Nepheli Loux. La guerrera de las dos hachas, la que puede pelear a tu lado contra Godrick en el Castillo de Velo Tormentoso. Ella misma te recomienda 
 'p4_1': [('kEbyJcUMPGk', 13, 28, M + 'Nepheli habla [er_]'), ('gNNFokXwZrY', 48, 63, M + 'pelea con Godrick [er_]'), ('Huip3TdEOdU', 300, 315, M + 'Godrick [er_]'), ('gNNFokXwZrY', 144, 159, M + 'Godrick, brazo de dragón [er_]')],
# 206.6-220.5 Ese padre es Gideon. Pero no es su padre de sangre. Ella había perdido la gracia, y él la recogió, y la adoptó. Suena a la única cosa buena que hizo e
 'p4_2': [('QiBbpaIssO0', 402, 417, M + 'Gideon habla de Nepheli [cap]'), ('kEbyJcUMPGk', 31, 46, M + 'Nepheli [er_]'), ('QiBbpaIssO0', 416, 431, M + 'Gideon [cap]')],
# 220.9-233.7 Así que un día se lo preguntas. Por qué a ella. Y te lo explica sin ninguna vergüenza. Porque era ingenua. Y una persona que se cree todo lo que le di
 'p4_3': [('QiBbpaIssO0', 427, 442, M + 'por qué la adoptó [cap]'), ('kEbyJcUMPGk', 58, 73, M + 'Nepheli [er_]')],
# 234.1-246.4 Además tenía con qué convencerla. Le prometió que, el día que él fuera Señor del Círculo, nadie volvería a pisotear a los débiles. Y ella se lo creyó.
 'p4_4': [('kEbyJcUMPGk', 67, 82, M + 'Nepheli habla de la promesa [er_]'), ('kEbyJcUMPGk', 77, 92, M + 'Nepheli [er_]')],
# 246.8-257.0 Más adelante la encuentras en la aldea de los albináuricos, furiosa, delante de los muertos. Los muertos eran un encargo de su padre.
 'p4_5': [('U-IMQVYeI8s', 10, 25, M + 'llega a la aldea [er_]'), ('10dpBUHsIyM', 36, 51, M + 'Nepheli en la aldea [er_]'), ('U-IMQVYeI8s', 121, 136, M + 'los muertos [er_]')],
# 257.4-277.7 Hay una anciana, una Lectora de Dedos, que lo cuenta sin dar nombres. Tienes que dejar que te lea las manos. Habla de uno que todo lo oye, y que mató,
 'p4_6': [('Ogs11ER9u34', 1640, 1655, M + 'la aldea [er_]'), ('Ogs11ER9u34', 1680, 1695, M + 'la aldea, otra casa [er_]'), ('U-IMQVYeI8s', 151, 166, M + 'cadáveres [er_]'), ('U-IMQVYeI8s', 181, 196, M + 'la aldea [er_]')],
# 278.1-290.0 Nepheli se enfrenta a los que lo hicieron. Eran peones de su padre, y él la echa. Gideon te lo resume así: empezó a sospechar, y ya no le servía.
 'p4_7': [('az2SBS2fFNU', 120, 135, M + 'Nepheli contra el Asesino de augurios [er_]'), ('10dpBUHsIyM', 64, 79, M + 'pelea [er_]'), ('QiBbpaIssO0', 454, 469, M + 'Gideon: ya no le sirve [cap]')],
# 291.4-308.1 La encuentras en la planta baja, más allá de la forja, sentada en el suelo, sin fuerzas ni para mirarte. Y el que la levanta de ahí eres tú. Le llevas
 'p4b_0': [('Z5gyQoYMAPE', 5, 20, M + 'Nepheli hundida junto a la forja [cap: sin mirar]'), ('Z5gyQoYMAPE', 40, 55, M + 'Nepheli hundida [cap: sin mirar]'), ('Z5gyQoYMAPE', 80, 95, M + 'le das las cenizas [cap: sin mirar]')],
# 308.4-318.3 Y después de vencer a Morgott, la verás gobernando en Velo Tormentoso, junto al trono de Godrick. La muchacha que no servía para nada.
 'p4b_1': [('wGXvqHpxaJM', 18, 33, M + 'Nepheli en el trono de Velo [er_]'), ('wGXvqHpxaJM', 36, 51, M + 'Nepheli y Kenneth [er_]')],
# 318.6-331.2 Cuando vuelves con Gideon, ya se ha enterado. Te aclara que él ya no es su padre, te da las gracias, y se disculpa. Contigo. Por el tiempo que te hizo
 'p4b_2': [('QiBbpaIssO0', 440, 455, M + 'Gideon: ya no es su padre [cap: mirar]'), ('fYz6wYgdZfw', 18, 33, M + 'Gideon [er_]')],
# 331.5-342.3 En el video del Sinluz, Reinier nos aclaró que esas atrocidades las cometes solo si quieres. Exacto, Reinier. Acabas de describir la parte grave.
 'p4b_3': [('U-hb0vL5sgg', 945, 960, M + 'el jugador ante Gideon [er_]')],
# 342.6-357.5 Y hay una versión todavía peor, porque el juego te permite matarla. Con su último aliento, Nepheli no te maldice. Le habla a él. Le pide a su padre qu
 'p4b_4': [('kEbyJcUMPGk', 45, 60, M + 'Nepheli de cerca; nadie la mata en pantalla [mirar]'), ('10dpBUHsIyM', 90, 105, M + 'Nepheli cansada [er_]')],
# 357.8-362.5 La recogió por ingenua. Y ella se muere votando por él.
 'p4b_5': [('eBgwPG84YFA', 45, 60, M + 'Nepheli [er_]')],
# 363.6-368.0 Número tres. El veneno que era para esa misma hija.
 'p3_0': [('j2pqoZYSy7E', 906, 921, M + 'Seluvis en su torre [er_]')],
# 368.5-382.9 Seluvis, el hechicero que trabaja para Ranni, te da un frasquito, y te pide que se lo hagas beber a Nepheli. La Poción de Seluvis. No hace falta ser O
 'p3_1': [('j1JNTud0RFw', 60, 75, M + 'la torre de Seluvis [er_]'), ('j2pqoZYSy7E', 940, 955, M + 'Seluvis, máscara [er_]'), ('j2pqoZYSy7E', 988, 1003, M + 'da la poción [er_]')],
# 383.4-395.5 Pero tú sabes quién es su padre, y sabes dónde tiene el despacho. Así que vas, y se lo enseñas. Alguien quiere envenenar a tu hija, y el veneno lo ten
 'p3_2': [('GUjCDZHlCaw', 3, 18, M + 'le enseñas la poción a Gideon [cap: sin mirar]'), ('QiBbpaIssO0', 478, 493, M + 'Gideon ante la poción [cap: mirar]')],
# 396.0-406.3 Un padre tiene muchas respuestas posibles. La de Gideon es que él no piensa meterse. Que en la Mesa Redonda no hay reglas para esas cosas.
 'p3_3': [('QiBbpaIssO0', 494, 509, M + 'no piensa meterse [cap]'), ('GUjCDZHlCaw', 20, 35, M + 'Gideon [cap: sin mirar]')],
# 406.8-423.1 Y después, como quien pide la sal, te pide el frasco. Que se lo dejes, que él se encarga. Y aquí mucha gente respiró tranquila. Nosotros también. En e
 'p3_4': [('n8nE4bihxeI', 5, 20, M + 'entregas el frasco [cap: sin mirar]'), ('QiBbpaIssO0', 508, 523, M + 'pide el frasco [cap: mirar]'), ('n8nE4bihxeI', 25, 40, M + 'Gideon con el frasco [cap: sin mirar]')],
# 423.6-430.9 Pues nos toca corregirnos, porque él mismo te dice para qué lo quiere. Para reírse de Seluvis.
 'p3_5': [('n8nE4bihxeI', 45, 60, M + 'se ríe de Seluvis [cap: sin mirar]')],
# 431.4-445.4 Y ya que estamos corrigiendo: Carlos nos corrigió el video de Rennala. La segunda fase de esa pelea no es ella. Es un hechizo de su hija Ranni. Tiene 
 'p3_6': [('vpBRYiQ5bio', 38, 53, M + 'Rennala, 2.ª fase [er_rennala]'), ('vpBRYiQ5bio', 66, 81, M + 'luna de Rennala [er_rennala]'), ('xzYdG6KV-wQ', 723, 738, M + 'Ranni [LOCAL]')],
# 447.6-462.8 Y ahora prueba a decirle que no. Si antes le habías preguntado por qué Nepheli está tan hundida, sale una frase que es muy fácil perderse. Se queja. D
 'p3b_0': [('QiBbpaIssO0', 522, 537, M + 'variante «no» [cap]'), ('GUjCDZHlCaw', 45, 60, M + 'Gideon se queja [cap: sin mirar]'), ('Z5gyQoYMAPE', 60, 75, M + 'Nepheli hundida [cap: sin mirar]')],
# 463.3-466.8 Vale más. Así se habla de un caballo.
 'p3b_1': [('GUjCDZHlCaw', 60, 75, M + 'Gideon [cap: sin mirar]')],
# 467.3-485.1 Y fíjate en esa palabra. Marioneta. El frasco no dice qué hace, y Seluvis tampoco. Pero Gideon reconoció la poción en cuanto se la enseñaste. O sea, q
 'p3b_2': [('dJdqBGe3-QU', 6, 21, M + 'marioneta de Nepheli [er_]'), ('dJdqBGe3-QU', 24, 39, M + 'marioneta de Nepheli [er_]'), ('NegxKs8hpVg', 45, 60, M + 'marionetas del sótano [er_]'), ('eBgwPG84YFA', 21, 36, M + 'se le ofrece la poción [er_]')],
# 485.6-500.2 En el sótano de Seluvis hay otra marioneta, la de Dolores, una arquera que fue crítica y amiga de Gideon. Por ella se enemistaron él y Seluvis. Hasta 
 'p3b_3': [('NegxKs8hpVg', 21, 36, M + 'sótano de Seluvis [er_]'), ('NegxKs8hpVg', 61, 76, M + 'marionetas [er_]'), ('NegxKs8hpVg', 93, 108, M + 'marioneta [er_]'), ('j2pqoZYSy7E', 1028, 1043, M + 'Seluvis [er_]')],
# 500.7-511.4 Lo justo: si le das el frasco, cumple. Nepheli no se lo bebe, y se salva. Se salva porque a su padre le caía peor el otro.
 'p3b_4': [('n8nE4bihxeI', 15, 30, M + 'le das el frasco [cap: sin mirar]'), ('kEbyJcUMPGk', 24, 39, M + 'Nepheli a salvo [mirar]')],
# 511.9-529.6 Jorge nunca ha jugado a Elden Ring, y aun así está aquí. Dice que es por la calidad del canal, o quizá solo porque es chismoso. Jorge, te enteras de t
 'p3b_5': [('SaDOaZn0OQ0', 280, 295, M + 'la Mesa Redonda desde la galería [LOCAL]'), ('Huip3TdEOdU', 2500, 2515, M + 'Gideon en el despacho [er_]')],
# 531.5-543.6 Y si piensas que esa frialdad era solo con su hija, mira al que le cuidaba la puerta. Ensha. El de la armadura de huesos dorados, que nunca te dirigió
 'p3c_0': [('3W_Is9Lz2G8', 16, 31, M + 'Ensha junto a la puerta [er_]'), ('3W_Is9Lz2G8', 26, 41, M + 'Ensha, armadura [er_]')],
# 544.2-559.2 En cuanto consigues medio medallón secreto, Ensha te ataca dentro de la Mesa Redonda, y tienes que matarlo. Gideon te pide disculpas. Lo despacha en u
 'p3c_1': [('gcxjsITgfBA', 56, 71, M + 'medio medallón [er_]'), ('aq7joLP1u8w', 58, 73, M + 'Ensha ataca en la Mesa [er_]'), ('DyGhuI1Qu4E', 5, 20, M + 'Gideon se disculpa [cap: sin mirar]'), ('QiBbpaIssO0', 545, 560, M + 'Gideon tras Ensha [cap]')],
# 559.8-574.6 Gideon dice que Ensha se adelantó por su cuenta. El juego no lo confirma. Pero cuando vuelves con el medallón completo, Gideon lo recuerda una última 
 'p3c_2': [('HJ6EIysyst8', 245106, 245121, M + 'el medallón completo; longplay de horas: bajar SOLO el tramo [er_]'), ('QiBbpaIssO0', 571, 586, M + 'Gideon recuerda a Ensha [cap]'), ('QiBbpaIssO0', 597, 612, M + '«has llegado más lejos» [cap]')],
# 575.1-580.9 Ese fue el funeral de su mano derecha. Una comparación, y te la ganaste tú.
 'p3c_3': [('DyGhuI1Qu4E', 50, 65, M + 'donde cayó Ensha [cap: sin mirar]')],
# 582.4-587.5 Número dos. Estaba todo roto, y te mandó a arreglarlo.
 'p2_0': [('Huip3TdEOdU', 2315, 2330, M + 'Enia y los Dos Dedos [er_]')],
# 587.8-600.3 Acuérdate del principio. Gideon te explicó cómo funcionaba esto. Reúne las Grandes Runas. Ve a escuchar a los Dos Dedos. Hablaba de ellos como se habl
 'p2_1': [('U-hb0vL5sgg', 965, 980, M + 'Gideon explica [er_]'), ('QiBbpaIssO0', 100, 115, M + 'Gideon [er_]'), ('QiBbpaIssO0', 140, 155, M + 'Gideon [er_]')],
# 600.6-611.5 Y tú fuiste. Mataste a un semidiós, te plantaste delante de dos dedos gigantes, y una anciana te fue traduciendo lo que el mundo esperaba de ti.
 'p2_2': [('gNNFokXwZrY', 276, 291, M + 'cae Godrick [er_]'), ('Huip3TdEOdU', 2465, 2480, M + 'los Dos Dedos [er_]'), ('Pu8C0kStHvk', 300, 315, M + 'Enia traduce [er_]')],
# 611.9-624.6 Ahora abre el inventario, y busca un encantamiento. La Fortaleza divina de señor. Te lo da el propio Gideon, cuando vences a Malenia y le hablas de la
 'p2_3': [('HJ6EIysyst8', 260150, 260165, M + 'Árbol Hierático, raíces; bajar SOLO el tramo [er_]'), ('CN9X0Yk6BqE', 15, 30, M + 'Árbol Hierático [er_]')],
# 624.9-640.0 Ofm la acaba de vencer en su octava partida, a base de parry y de puro sufrimiento, y nos lo contó. Ofm, enhorabuena, eso no lo hace cualquiera. Pero 
 'p2_4': [('kS5bYCb3ZRg', 135, 150, M + 'Malenia [er_]'), ('kS5bYCb3ZRg', 405, 420, M + 'Malenia, flor [er_]'), ('Cc6o9P9Vj-Y', 60, 75, M + 'Malenia, parry [er_]')],
# 640.3-661.3 La mayoría mira para qué sirve, ve que es una defensa, y lo guarda. Léelo. Cuenta que Gideon tuvo una audiencia larguísima con los Dos Dedos. Y que al
 'p2_5': [('Pu8C0kStHvk', 330, 345, M + 'los Dedos tiemblan [mirar]'), ('Huip3TdEOdU', 2340, 2355, M + 'los Dos Dedos [er_]'), ('L-7qooc9Lm0', 98, 113, M + 'el Árbol [mirar]'), ('QiBbpaIssO0', 120, 135, M + 'Gideon habla de los Dedos [cap]')],
# 661.6-666.7 El hombre que te mandó a escuchar a los Dedos acabó sabiendo que estaban rotos.
 'p2_6': [('Pu8C0kStHvk', 315, 330, M + 'los Dedos quietos [mirar]')],
# 667.0-677.5 El juego no dice qué día se enteró. Pudo ser antes de conocerte, o pudo ser después. Lo que sí sabemos es qué día te lo contó a ti.
 'p2_7': [('QiBbpaIssO0', 240, 255, M + 'Gideon [er_]'), ('QiBbpaIssO0', 340, 355, M + 'Gideon [er_]')],
# 678.5-690.3 Fue después de Morgott. Cuando ya habías derrotado al último rey de Leyndell, y el Árbol te había cerrado el paso con una pared de espinas. Cuando ya 
 'p2b_0': [('L4zVRGHc1yQ', 196, 211, M + 'cinemática de Morgott [er_]'), ('L4zVRGHc1yQ', 636, 651, M + 'muere Morgott [er_]'), ('L4zVRGHc1yQ', 666, 681, M + 'muro de espinas [er_]')],
# 690.8-707.2 Ahí lo admite. Los Dos Dedos están rotos, y desde hace mucho. Y te anima a cometer el mayor pecado que existe en ese mundo. Quemar el Árbol. Y allá va
 'p2b_1': [('QiBbpaIssO0', 381, 396, M + 'tras Morgott, lo admite [cap]'), ('QiBbpaIssO0', 392, 407, M + 'Gideon [cap]'), ('d2FRpV9KrkY', 1458, 1473, M + 'cruzando la nieve [er_]'), ('d2FRpV9KrkY', 1540, 1555, M + 'nieve, gigantes [er_]')],
# 707.7-720.5 ¿Te acuerdas de la silla vacía? Aquí es donde estaba. En la capital cubierta de ceniza, a unos pasos del trono. De pie, con el cetro en la mano. Esper
 'p2b_2': [('rTz4PyJYphw', 572, 587, M + 'Leyndell en ceniza, Árbol ardiendo [er_]'), ('Ctr0r9iuVJg', 12, 27, M + 'Gideon de pie en la ceniza; marca OHM: RECORTE .1 [LOCAL]'), ('qMPd4uoSsV0', 8, 23, M + 'Gideon, sin HUD [er_]')],
# 721.0-731.7 El mismo hombre que te enseñó el camino para ser Señor, te dice que nadie debe serlo. Que la reina Márika quiere que sigamos luchando. Para siempre.
 'p2b_3': [('QiBbpaIssO0', 902, 917, M + 'Gideon antes del combate [cap]'), ('IOlTRGAKUH8', 10, 25, M + 'Gideon, versión en español [cap: sin mirar]')],
# 732.2-751.9 Y empieza a lanzarte hechizos que conoces. El de Rykard. El de Malenia. El de Mohg. Se ha dicho mil veces que los aprendió de lo que tú le contabas. P
 'p2b_4': [('bVWauAYPe60', 110, 125, M + 'Rykard [er_]'), ('kS5bYCb3ZRg', 480, 495, M + 'Malenia, flor escarlata [er_]'), ('3h5IIdRbqGc', 150, 165, M + 'Mohg, sangre [er_]'), ('Ctr0r9iuVJg', 54, 69, M + 'Gideon lanza hechizos; RECORTE .1 [LOCAL]'), ('qMPd4uoSsV0', 52, 67, M + 'Gideon ataca [er_]')],
# 753.5-765.0 ¿Y por qué cambió de idea? Está escrito en la armadura que le quitas al cadáver. Cuenta que se asomó a la voluntad de la reina Márika. Y que lo que vi
 'p2c_0': [('Ctr0r9iuVJg', 128, 143, M + 'cae Gideon; RECORTE .1 [LOCAL]')],
# 765.6-775.1 Solo da una pista: un final que no debería ocurrir. El hombre que quería saberlo todo, una vez, supo de más.
 'p2c_1': [('rTz4PyJYphw', 650, 665, M + 'ceniza y Árbol ardiendo [er_]'), ('rTz4PyJYphw', 700, 715, M + 'ceniza [er_]')],
# 775.7-790.0 Víctor preguntó si este canal es para gente que, después de tanto tiempo, todavía no se sabe el lore. Víctor, en la Mesa Redonda también había uno que
 'p2c_2': [('rPHlsuPqZRM', 10, 25, M + 'PROVISIONAL Mesa Redonda [mirar]'), ('IOlTRGAKUH8', 80, 95, M + 'fin del combate con Gideon [cap: sin mirar]')],
# 792.5-803.9 Antes de la última, la fila. Ahí siguen Parches, Rellana, y la llama frenética. Escribe abajo cuál quieres. Aquí el informe sí se lee entero.
 'cierre_0': [('Jp0TOHlIOcA', 47, 62, M + 'Parches [LOCAL]'), ('WkvW9F93T9g', 65, 80, M + 'Rellana [LOCAL]'), ('pecrcqqbrNE', 147, 162, M + 'la llama frenética [er_]')],
# 804.6-811.2 Y suscríbete. Gideon te pagaría con un hechizo. Nosotros, con otro video en unos días.
 'cierre_1': [('qMPd4uoSsV0', 22, 37, M + 'Gideon sin HUD [mirar]')],
# 813.5-818.8 Número uno. Miquella, el semidiós que nadie encontraba.
 'p1_0': [('3h5IIdRbqGc', 18, 33, M + 'el capullo [er_]')],
# 819.3-835.2 Antes de esa pelea en la ceniza hay una conversación que puedes no ver nunca. Para que exista tienes que vencer a Mohg, el Señor de la Sangre, y volve
 'p1_1': [('rTz4PyJYphw', 400, 415, M + 'la ceniza [er_]'), ('3h5IIdRbqGc', 120, 135, M + 'pelea con Mohg [er_]'), ('Pqy93_M67Jg', 216, 231, M + 'Maliketh [er_]'), ('SaDOaZn0OQ0', 200, 215, M + 'la Mesa Redonda [LOCAL]')],
# 835.7-853.3 A Gideon le faltaban cuatro. De Radahn, de Rykard y de Morgott sabía. Pero el que más se le resistía era Miquella, el semidiós que nunca creció. En el
 'p1_2': [('8D_h_1cNz28', 96, 111, M + 'Radahn [er_]'), ('PjsA-1jRC98', 128, 143, M + 'Rykard [er_]'), ('0NXs2RvWdxA', 84, 99, M + 'Morgott [er_]'), ('dPTs7bb3keE', 710, 725, M + 'Árbol Hierático, el hueco vacío [er_]')],
# 853.8-859.9 Todos sus ojos, y todos sus oídos, y no daba con él. Tú sí.
 'p1_3': [('QiBbpaIssO0', 410, 425, M + 'Gideon [er_]')],
# 860.4-875.6 Bajaste al Palacio de Mohgwyn. Cruzaste el lago de sangre. Y al fondo, detrás de Mohg, viste el capullo, con un brazo seco colgando por fuera. Y fuist
 'p1_4': [('0TgCfhikJic', 336, 351, M + 'baja al Palacio de Mohgwyn [er_]'), ('0TgCfhikJic', 528, 543, M + 'lago de sangre [er_]'), ('3h5IIdRbqGc', 24, 39, M + 'Mohg y el capullo, el brazo [er_]'), ('3h5IIdRbqGc', 48, 63, M + 'el capullo de cerca [er_]')],
# 876.1-898.5 Haspi hace justo lo contrario. Cuando encuentra a Lusat, no se lo dice a Sellen. Se lo calla, y así su maestra no termina convertida en una bola de ca
 'p1_5': [('qrHVvsFSNJo', 149, 164, M + 'Lusat [er_sellen]'), ('MlJ1ZRr-8hI', 12, 27, M + 'Lusat [er_sellen]'), ('cBjnddYuLwA', 18, 33, M + 'Sellen, bola de cabezas [er_sellen]'), ('cBjnddYuLwA', 28, 43, M + 'la bola [er_sellen]')],
# 900.5-914.6 Gideon se pone contentísimo. Te felicita. Te entrega la Ley de causalidad, un encantamiento, y ahí se acaba el trato. Coges el premio, y te vas. Es lo
 'p1b_0': [('OKtLcC76vDo', 20, 35, M + 'se alegra y paga [cap: sin mirar]'), ('OKtLcC76vDo', 45, 60, M + 'Gideon [cap: sin mirar]')],
# 915.3-924.2 Pero si le hablas otra vez, sigue pensando en voz alta. Dice que, si Miquella sigue dormido en su capullo, todo irá bien.
 'p1b_1': [('OKtLcC76vDo', 80, 95, M + 'le hablas otra vez [cap: sin mirar]'), ('_RnAiV_mGZ4', 20, 35, M + 'Gideon [cap: sin mirar]')],
# 924.8-928.0 Y entonces dice esto. Escúchalo.
 'p1b_2': [('QiBbpaIssO0', 830, 845, M + 'VOZ DEL JUEGO: la duda; clip y ambiente_por del MISMO segundo; localizar la línea exacta al bajar [cap]')],
# 936.6-944.0 Que quizá sería más seguro destruirlo. Porque Miquella es lo único que sigue siendo un misterio para él.
 'p1c_0': [('OKtLcC76vDo', 110, 125, M + 'Gideon [cap: sin mirar]')],
# 944.3-956.9 Seamos exactos. No lo hizo. No mandó a nadie, y el juego no vuelve a hablar del asunto. Solo se lo planteó, delante de ti, medio minuto después de dar
 'p1c_1': [('OKtLcC76vDo', 130, 145, M + 'Gideon [cap: sin mirar]'), ('_RnAiV_mGZ4', 38, 53, M + 'Gideon [cap: sin mirar]')],
# 957.2-973.0 Y si jugaste la expansión, a lo mejor estás pensando que tenía razón. Puede ser. Pero Gideon no sabía nada de eso. No habló de lo que Miquella había h
 'p1c_2': [('3h5IIdRbqGc', 72, 87, M + 'el capullo [er_]'), ('3h5IIdRbqGc', 100, 115, M + 'Mohg ante el capullo [er_]')],
# 973.2-981.0 Y así encaja todo lo demás. Lo que ya no le sirve, que arda. Y lo que no entiende, mejor que no exista.
 'p1c_3': [('yr70M7htIyI', 10, 25, M + 'Mesa ardiendo [mirar]')],
# 981.3-991.6 Ese capullo llevaba muchísimo tiempo escondido debajo de la tierra. Y la dirección no se la dio ninguno de sus espías. Se la diste tú.
 'p1c_4': [('0TgCfhikJic', 648, 663, M + 'el palacio desde el lago [er_]'), ('0TgCfhikJic', 672, 687, M + 'el palacio [er_]')],
# 991.9-1002.2 Si te gustan los secretos que están escritos y nadie lee, en Crónicas de Tamriel, nuestro canal hermano, los sacamos de Skyrim. Te lo dejo aquí al fin
 'p1c_5': [],
# 1002.5-1014.0 Se hacía llamar el Omnisciente. Pero un hombre que lo sabe todo no necesita preguntar. Y Gideon, a ti, te preguntaba siempre.
 'p1c_6': [('kZ4pC3lkIKU', 10, 25, M + 'Gideon tras el escritorio [er_]'), ('QiBbpaIssO0', 780, 795, M + 'Gideon [er_]'), ('QiBbpaIssO0', 680, 695, M + 'Gideon [er_]')],
}

# PLAN B: capturas oficiales en movimiento (_fotos.py). Solo entra en la frase cuyo PLAN sigue TODO «POR MIRAR»; en cuanto un clip real se mira y se escribe en PLAN, gana el clip.
FOTOS = {
 'p5_0': 'sala 0-4, norte 0-3.5', 'p5_2': 'forja_g 0-3.5, forja 0-3.5, cen_l 0-3.5', 'p5b_0': 'niev1 0-4, forja 3.5-7.5, forja_g 3.5-7',
 'p5b_2': 'ald 0-4, ald_g 0-3.5, ald_l 0-3.5, ald_b 0-4, ald 4-8, ald2 0-4, ald_g 3.5-7', 'p5b_3': 'desp 0-4', 'introb_2': 'desp_c 3-7',
 'p4_1': 'nep_velo_b 0-4, velo 0-4, godrick 0-4, godrick 4-7', 'p4b_1': 'velo 4-8, velo_b 0-4, nep_velo 3-7',
 'p3_0': 'selalt 0-4, selu 0-3.5', 'p3_1': 'selu 3.5-7, selalt 4-8, selalt_b 0-4, ran_c 0-4', 'p3_6': 'bola 0-4, ren1 0-4, ren2 0-4, ren2_b 0-4, ran_c 3-7',
 'p3c_0': 'este 0-3.5, ensha 0-4, ensha 4-7, este 3.5-7', 'p2_0': 'dedos 0-4, dedos_b 0-3', 'p2_2': 'godrick 0-3.5, dedos 4-8, enia 0-4',
 'p2_3': 'hier 0-4, male 0-3.5, hier 4-7, gid_pel 0-4', 'p2_4': 'male 0-4, aeo 0-4, male 4-7, aeo 4-7',
 'p2_5': 'desp_b 0-4, dedos_art 0-4, dedos_b 0-4, dedos_art 4-7, arb 0-4, enia_b 0-4', 'p2_6': 'dedos_b 2-6, dedos 0-3',
 'p2b_0': 'morg 0-4, morg 4-7, esp 0-4, esp_m 0-4', 'p2b_1': 'desp_c 0-4, arb 4-8, niev2 0-4, niev3 0-4, niev1 4-8', 'p2b_2': 'desp_d 0-3.5, cen_c 0-4, gid_cen 0-4, gid_cen_b 0-4',
 'p2b_4': 'ryk 0-3.5, male 0-3.5, mohg_a 0-3.5, gid_pel 0-4, gid_pel_b 0-4, ryk 3.5-7', 'p2c_1': 'cen_l 3-7, cen_s 0-4, cen_t 0-4',
 'p1_0': 'cap 0-4, cap_b 0-4', 'p1_1': 'cen_c 3-7, mohg_b 0-4, malk2 0-4, mesa 0-4, cen_t_b 0-4', 'p1_2': 'desp 4-8, rad 0-4, ryk 0-4, morg 0-4, hier 0-4',
 'p1_4': 'pal 0-4, pal_b 0-4, mohg_a 3-7, cap_b 3-7', 'p1c_2': 'miqdlc 0-3.5, miqdlc 3.5-7, cap_c 0-4, cap 4-8, mohg_c 0-4', 'p1c_3': 'cen_t_b 2-6, cap 0-4, cap_b 3-7', 'p1c_4': 'pal 4-8, pal_b 2-6, cap_c 2-6'}
for _f, _s in FOTOS.items():
    if all(x[3].startswith("POR MIRAR") for x in PLAN.get(_f, [])):
        PLAN[_f] = [(f"FOTO_{n}", *map(float, r.split("-")), "captura: " + n) for n, r in (q.split() for q in _s.split(", "))]
if os.path.exists("bodega/_crudo/FOTO_mesa@0-8.mp4"): RELLENO = [("FOTO_mesa", 0.0, 7.5, "relleno bajo las tomas")]

# ==== 1-ene 13:50: CLIPS REALES MIRADOS (R92: nada de fotos de relleno). Gana a PLAN y a FOTOS; lo que falta sigue «POR MIRAR».
_G = (0, 0, .8, .8)            # n8nE: quita la marca KIGA y el subtítulo (864 líneas)
_N, _N2 = (.15, .05, .95, .85), (.2, .1, .95, .85)   # kEby: quita el subtítulo
_Y = (.12, .06, .92, .86)      # yr70: quita el subtítulo
_a = lambda a, t="Gideon tras el escritorio": ("n8nE4bihxeI", a, a + 3.9, t, _G)
_s = lambda a, t="Seluvis en su torre": ("n8nE4bihxeI", a, a + 3.9, t, _G)
_n = lambda a, t="Nepheli hundida en el suelo", c=_N, d=3.9: ("kEbyJcUMPGk", a, a + d, t, c)
_m = lambda a, t, d=3.9, c=None: ("yr70M7htIyI", a, a + d, t) + ((c,) if c else ())
_c = lambda a, t="el capullo de Miquella", d=3.9: ("3h5IIdRbqGc", a, a + d, t)
_l = lambda a, t, d=3.9: ("L-7qooc9Lm0", a, a + d, t)
_v = lambda a, t, d=3.9: ("10dpBUHsIyM", a, a + d, t)
_u = lambda n, a, b, t: ("LUG_" + n if "_" not in n else n, a, b, t)
_P = lambda f: [x for x in _O[f] if x[3].startswith("POR MIRAR") and x[0] not in {c.split("@")[0] for c in os.listdir("bodega/_crudo")}]
_O = {k: [x for x in v if not x[0].startswith("FOTO_")] for k, v in PLAN.items()}
PLAN.update({
 'p5_2': [_l(18, 'la Forja de los Gigantes'), _l(97, 'el Árbol Áureo arde'), _m(80, 'vuelta a la Mesa Redonda en llamas')],
 'p5b_0': [_l(101, 'el fuego del Árbol'), _m(84, 'la Mesa Redonda ardiendo')],
 'p5b_2': [_v(35.5, 'llega a la aldea'), _v(39.6, 'la pira de la aldea'), _v(99.5, 'la aldea, la pira')] + _P('p5b_2'),
 'p4_0': [_n(4, 'Nepheli')],
 'p4_1': [_u('nep', 0, 3.5, 'Nepheli Loux')] + _P('p4_1'),
 'p4_2': [_a(6), _n(9, 'Nepheli', _N2), _a(10), _n(13, 'Nepheli')],
 'p4_3': [_a(14)] + _P('p4_3') + [_n(18, 'Nepheli', _N2)],
 'p4_4': [_a(18), _n(40, 'Nepheli'), _n(44, 'Nepheli se lo creyó', _N2)],
 'p4_7': [_v(60, 'pelea con el Asesino de augurios'), _v(66, 'pelea con el Asesino de augurios')],
 'p4b_0': [_n(1, 'llegas hasta Nepheli', None, 3.2), _n(24, 'sin fuerzas', _N2), _n(62, 'le llevas las cenizas'), _n(70, 'se acuerda de quién es', _N2)] + _P('p4b_0'),
 'p4b_2': [_u('desp', 0, 2.9, 'vuelves con Gideon'), _u('desp2', 0, 2.9, 'Gideon')] + _P('p4b_2'),
 'p4b_5': [_n(75, 'Nepheli')],
 'p3_0': [_s(33, 'Seluvis')],
 'p3_1': [_s(37), ("REN_selu", .5, 4.4, 'la torre de Seluvis'), _s(41, 'Seluvis te da el frasco'), _s(45)],
 'p3_4': [_a(22, 'Gideon pide el frasco'), _a(25.7, 'Gideon con el frasco')],
 'p3b_2': _P('p3b_2') + [_s(49, 'Seluvis no dice qué hace')],
 'p3b_3': _P('p3b_3') + [_s(53, 'Seluvis')],
 'p3b_5': [_u('ZAM_mesa', 0, 2.9, 'la Mesa Redonda')] + _P('p3b_5'),
 'p3c_1': _P('p3c_1') + [_u('ensha', 1.2, 2.9, 'Ensha ataca')],
 'p2_5': _P('p2_5') + [_l(105, 'el Árbol Áureo')],
 'p2b_1': _P('p2b_1') + [_l(88, 'el dios caído arde'), _l(22.5, 'la Forja, antes del fuego')],
 'p2b_4': _P('p2b_4') + [_c(147, 'Mohg, sangre')],
 'p2c_1': [_l(92, 'las llamas')] + _P('p2c_1'),
 'p1_0': [_c(18.5)],
 'p1_1': [_c(112, 'pelea con Mohg')] + _P('p1_1'),
 'p1_3': [_u('desp3', 0, 1.9, 'Gideon')] + _P('p1_3'),
 'p1_4': _P('p1_4') + [_c(54, 'el lago de sangre', 3.6), _c(32, 'el capullo, el brazo seco'), _c(36)],
 'p1_5': [("SEL_lus", 0, 3.9, 'Lusat'), ("SEL_sel", 0, 3.9, 'Sellen')] + _P('p1_5') + [("SEL_sel2", 0, 3.9, 'Sellen')],
 'p1b_1': [_c(22.5), _c(26.5)] + _P('p1b_1'),
 'p1c_0': [_c(40), _c(44)],
 'p1c_2': [_c(61, 'Mohg sale de la sangre'), _c(65, 'Mohg'), _c(69, 'Mohg ante el capullo'), _c(97, 'Mohg')],
 'p1c_3': [_m(166, 'la Mesa Redonda arde'), _c(48)],
 'p1c_4': _P('p1c_4') + [_c(101, 'el palacio de Mohgwyn')],
})
GAMA.update({"kEbyJcUMPGk": 1.35, "LUG_nep": 1.35})
ANCLAS.update({'p5_2': {2: 'empieza a arder', 3: 'Y cuando vuelves'}, 'p4_2': {2: 'Pero no es su padre', 3: 'y él la recogió'}})
PLAN = {k: [x for x in v if x[2] - x[1] > .2] for k, v in PLAN.items()}
# Del banco (er_fia_atrocidades, §R93): Parches, Rellana, Ranni, la Mesa Redonda y Leyndell en cenizas
PLAN.update({
 'cierre_0': [("BAN_121", 4.5, 7.9, 'Rellana'), ("BAN_120", .3, 4.2, 'Parches'), ("BAN_121", .3, 4.2, 'Rellana')] + [x for x in _O['cierre_0'] if x[0] == 'pecrcqqbrNE'],
 'p3_6': [x for x in _O['p3_6'] if x[0] == 'vpBRYiQ5bio'] + [("BAN_079", 1.5, 5.4, 'Ranni'), ("BAN_079", 5.4, 9.3, 'Ranni')],
 'p3b_5': [("BAN_060", .2, 4.1, 'la Mesa Redonda'), ("BAN_060", 4.1, 8, 'la Mesa Redonda, la forja')] + PLAN['p3b_5'],
 'p2c_1': PLAN['p2c_1'] + [("BAN_045", .2, 4.1, 'Leyndell en cenizas')],
})
# 1-ene 14:20: más del banco (ZAH = Zampaheces, RNL = Rennala; origen en _banco_ids.json) y crudos nuevos: Gideon con la poción (GUjC), Mohg (3h5I), la nieve (-q7O)
_g = lambda a, t="Gideon en su despacho", d=3.9: ("GUjCDZHlCaw", a, a + d, t)
_z = lambda n, a, t, d=3.9: ("ZAH_" + n, a, a + d, t)
_r = lambda n, a, t, d=3.9: ("RNL_" + n, a, a + d, t)
_F = lambda f, *n: [x for x in _O_F.get(f, []) if x[0][5:] in n]
_O_F = {f: [(f"FOTO_{n}", *map(float, r.split("-")), "captura: " + n) for n, r in (q.split() for q in s.split(", "))] for f, s in FOTOS.items()}
PLAN.update({
 'introb_2': [_g(1.3, 'el despacho de Gideon')],
 'p5_0': [_z('012', 1.2, 'la Mesa Redonda'), _z('012', 5.2, 'la Mesa Redonda')],
 'p5b_2': [_v(35.5, 'llega a la aldea'), _v(39.6, 'la pira de la aldea'), _v(46, 'pelea en la aldea'), _v(50, 'pelea en la aldea'), _v(56, 'pelea en la aldea'), _v(99.5, 'la aldea, la pira')],
 'p4b_1': [_z('045', 3.4, 'Morgott, vencido'), _z('045', 7.4, 'Morgott', 2)] + _F('p4b_1', 'nep_velo'),
 'p3_6': [_r('040', .4, 'Rennala, segunda fase'), _r('056', .3, 'Rennala, segunda fase'), _r('056', 4.3, 'Rennala, segunda fase'), ("BAN_079", 1.5, 5.4, 'Ranni'), ("BAN_079", 5.4, 9.3, 'Ranni')],
 'p3b_0': [_g(59.2, 'le dices que no'), _n(28, 'Nepheli, hundida', _N2), _g(5.3, 'Gideon se queja'), _n(32, 'Nepheli', _N)],
 'p3b_1': [_g(63.3, 'Gideon')],
 'p3b_2': [_r('032', 3.9, 'Seluvis'), _s(49, 'Seluvis no dice qué hace'), _g(9.3, 'le enseñas la poción'), _g(13.3, 'Gideon la reconoce'), _g(17.3, 'Gideon')],
 'p3b_3': [_r('031', .8, 'hacia la torre de Seluvis'), _r('031', 4.4, 'la torre de Seluvis', 3.6), _r('035', 2.6, 'escaleras abajo', 3.3), _s(53, 'Seluvis')],
 'p3b_4': [_g(21.3, 'le das el frasco'), _n(50, 'Nepheli se salva', _N2), _g(25.3, 'Gideon')],
 'p3b_5': [("BAN_060", .2, 4.1, 'la Mesa Redonda'), ("BAN_060", 4.1, 8, 'la Mesa Redonda, la forja'), _u('ZAM_mesa', 0, 2.9, 'la Mesa Redonda'), _z('013', .3, 'la Mesa Redonda'), _g(29.3, 'el señor que te contrataría')],
 'p3c_0': [_g(33.3, 'Gideon')] + _F('p3c_0', 'ensha'),
 'p3c_1': [_u('ensha', 1.2, 2.9, 'Ensha ataca'), _g(37.3, 'Gideon pide disculpas'), _g(41.3, 'Gideon')] + _P('p3c_1'),
 'p2_0': [_z('035', .3, 'Leyndell, rota'), _z('035', 4.2, 'Leyndell, rota')],
 'p2_2': [_z('072', .3, 'matas a un semidiós')] + _F('p2_2', 'dedos', 'enia'),
 'p2_3': [_g(67.3, 'te lo da Gideon')] + _F('p2_3', 'male') + [_z('051', .3, 'el Árbol Hierático'), _z('052', .3, 'el Árbol Hierático')],
 'p2_4': _F('p2_4', 'male') + [_z('051', 4.3, 'el Árbol Hierático'), _z('052', 4.3, 'el Árbol Hierático'), _n(80, 'POR MIRAR relleno')][:2],
 'p2_5': [_l(83.5, 'las llamas'), _z('014', .3, 'POR MIRAR')][:1] + [_l(27.5, 'la Forja')] + _P('p2_5'),
 'p2b_0': [_z('073', .3, 'contra Morgott'), _z('073', 4.3, 'contra Morgott'), _z('045', .2, 'Morgott', 2.9)] + _F('p2b_0', 'esp'),
 'p2b_1': [_l(88, 'el dios caído arde'), ("-q7O-BrN5Jg", 86.3, 90.2, 'cruzando la nieve'), ("-q7O-BrN5Jg", 90.3, 94.2, 'cruzando la nieve'), _l(22.5, 'la Forja, antes del fuego')],
 'p2b_4': [_u('pelea', 0, 2.4, 'Gideon en la ceniza'), _z('053', .3, 'la Mansión del Volcán, Rykard'), _c(150, 'Mohg, sangre'), _c(154, 'Mohg'), _c(158, 'Mohg, sangre'), _z('074', .3, 'Mohg')],
 'p2c_1': PLAN['p2c_1'] + [("BAN_045", 4.2, 8.1, 'Leyndell en cenizas')],
 'p1_0': [_c(18.5), _c(74, 'el brazo del capullo')],
 'p1_1': [_c(110, 'contra Mohg'), _c(114, 'contra Mohg'), _c(118, 'contra Mohg'), _z('013', 6.5, 'la Mesa Redonda')],
 'p1_2': _F('p1_2', 'rad') + [_z('036', .3, 'los dominios de Rykard'), _z('073', 8, 'Morgott', 3.6), _c(78, 'el capullo'), _c(90, 'el brazo seco')],
 'p1_4': [_c(54, 'el lago de sangre', 3.6), _c(105, 'detrás de Mohg'), _c(32, 'el capullo, el brazo seco'), _c(36)],
 'p1c_4': [_c(82, 'el capullo'), _c(94, 'el brazo seco', 3), _c(101, 'el palacio de Mohgwyn')],
})
PLAN = {k: [x for x in v if "POR MIRAR" not in x[3] or x[0] not in ("ZAH_014",)] for k, v in PLAN.items()}
_q = lambda s, a, b, t: (f"L:tes_desaparecidos/scene-{s}", a, b, t)
PLAN.update({
 'p1c_5': [_q('022', 2, 5.9, 'Skyrim: el valle de los falmer'), _q('051', 2.5, 6.3, 'Skyrim: el hermano de Wulf'), _q('012', 6.3, 7.6, 'Skyrim: el fantasma'), _q('056', .3, 2.2, 'Skyrim')],
 'p2_6': [_g(71.2, 'Gideon', 2.6), _a(3, 'Gideon')],
})
# 1-ene 14:45 · llegó QiBbpaIssO0 (todas las charlas de Gideon, 1080p) y Huip3TdEOdU. Cada frase lleva la charla donde él lo dice.
# _b(a, t) = plano abierto; _bz(a, t) = el mismo despacho de cerca (recorte .75 = 810 líneas reales, sin los subtítulos en inglés)
_Z = (.125, .03, .875, .78)
_b = lambda a, t, d=3.9: ("QiBbpaIssO0", a, a + d, t)
_bz = lambda a, t, d=3.9: ("QiBbpaIssO0", a, a + d, t, _Z)
_h = lambda a, t, d=3.9: ("Huip3TdEOdU", a, a + d, t)
_nh = lambda a, t, d=3.9: ("eBgwPG84YFA", a, a + d, t)
_s = lambda a, t, d=3.9: ("SaDOaZn0OQ0", a, a + d, t)
_w = lambda a, t, d=3.9: ("_RnAiV_mGZ4", a, a + d, t)
PLAN.update({
 'intro_0': [("QiBbpaIssO0", 809.55, 822.4, 'VOZ DEL JUEGO: «Ahh, I see! So Miquella was…» (816,5)')],
 'introb_0': [_bz(828, 'te felicita'), _b(833, 'Gideon')],
 'p5_6': [_b(847, 'el despacho en llamas')],
 'p4_1': PLAN['p4_1'] + [_bz(403.5, '«es mi hija»'), _b(408.5, 'Gideon habla de Nepheli')],
 'p4_3': PLAN['p4_3'] + [_b(416, 'le preguntas por ella'), _bz(423, 'por qué a ella')],
 'p4b_0': PLAN['p4b_0'][:4] + [_nh(34, 'Nepheli en el suelo')],
 'p4b_2': PLAN['p4b_2'][:2] + [_b(452, 'te da las gracias, ya no es su padre'), _bz(456, 'Gideon', 3.3)],
 'p4b_3': [_b(100, 'Gideon, primera charla'), _bz(104, 'Gideon'), _b(108.2, 'Gideon')],
 'p4b_4': [_nh(22, 'Nepheli'), _nh(26, 'Nepheli'), _b(429, 'Gideon habla de ella'), _bz(435, 'Gideon habla de ella')],
 'p4b_5': PLAN['p4b_5'] + [_b(442, 'Gideon')],
 'p3_0': PLAN['p3_0'] + [_nh(30, 'Nepheli', 3.8)],
 'p3c_1': PLAN['p3c_1'][:3] + [_b(546, 'se disculpa por Ensha'), _bz(550, 'se disculpa por Ensha')],
 'p3c_2': [_b(554.2, 'Ensha actuó por su cuenta'), _bz(562, 'Gideon'), _b(597.3, 'con el medallón completo'), _bz(601.3, 'lo recuerda por última vez')],
 'p3c_3': [_b(605.4, 'el funeral de Ensha'), _s(200, 'la Mesa Redonda')],
 'p2_1': [_b(121.5, 'miembro de la Mesa'), _bz(130, 'cómo funciona'), _b(140, 'Gideon explica'), _bz(149, 'las Grandes Runas')],
 'p2_2': [PLAN['p2_2'][0], _h(2324.6, 'los dos dedos', 3.4), _h(2313, 'la anciana traduce')],
 'p2_5': [_b(838, 'te enseña el rito'), _bz(842, 'te enseña el rito', 3.6), _h(2330.2, 'la Lectora de Dedos'), _h(2336, 'la Lectora de Dedos'), _h(2344, 'la Lectora de Dedos'), _h(2466, 'la Lectora de Dedos'), *PLAN['p2_5'][:1]],
 'p2_7': [_b(383.8, 'el día que te lo cuenta: los Dos Dedos'), _bz(390, 'los Dos Dedos perdieron el rumbo'), _b(396.5, 'Gideon')],
 'p2b_2': [_b(900.6, 'la capital en ceniza, a unos pasos del trono'), _b(904.5, 'Gideon te espera', 3.9)] + PLAN['p2b_2'][1:],
 'p2b_3': [_b(908.5, 'nadie debe ser Señor'), _b(912.4, 'nadie debe ser Señor', 3.5)] + PLAN['p2b_3'],
 'p2c_2': [_b(345, 'Gideon en la Mesa Redonda'), _bz(352, 'Gideon'), _b(360, 'Gideon'), _bz(366, 'Gideon'), _b(373, 'Gideon')],
 'cierre_1': [_b(778.1, 'Gideon'), _bz(782.1, 'Gideon'), _b(786.1, 'Gideon', 2.5)],
 'p1_3': PLAN['p1_3'] + [_b(790, 'no daba con él'), _bz(686, 'Gideon, el Árbol Hierático')],
 'p1b_0': [_b(824, 'le das la noticia'), _w(10, 'te felicita'), _w(32.4, 'la Ley de causalidad'), _b(806, 'tu recompensa', 3.5)],
 'p1b_1': PLAN['p1b_1'][:2] + [_w(39.5, 'le hablas otra vez')],
 'p1c_1': [_w(14, 'Gideon'), _b(794.5, '«quizá valga la pena investigarlo»'), _w(19, 'Gideon'), _bz(798.6, 'se queda pensando')],
 'p1c_6': [_b(238.2, 'Gideon pregunta'), _bz(242.4, 'Gideon pregunta'), _b(248.5, 'Gideon pregunta'), _b(679, 'Gideon pregunta'), _bz(689.9, 'Gideon pregunta')],
})
ANCLAS.update({'p3c_1': {4: 'te pide disculpas'}, 'p3c_2': {3: 'Pero cuando vuelves'}, 'p2_2': {2: 'te plantaste', 3: 'y una anciana'}, 'p1b_0': {3: 'Te entrega'}})
PLAN['p1b_0'] += [_s(203, 'coges el premio y te vas')]; ANCLAS['p1b_0'] = {3: 'Te entrega', 5: 'Coges el premio'}
PLAN['p3c_2'].insert(1, _bz(558.2, 'Gideon habla de Ensha', 3.7)); ANCLAS['p3c_2'] = {4: 'Pero cuando vuelves'}
ANCLAS['p3c_2'] = {3: 'Pero cuando vuelves'}
# 1-ene 14:50: demasiadas veces el despacho en el mismo ángulo; donde la frase no depende de Gideon, recorrido por la Mesa Redonda
PLAN.update({
 'p2c_2': [_h(2194.3, 'la Mesa Redonda'), _s(206, 'los pasillos'), _bz(352, 'el que ya se lo sabía todo'), _s(214, 'los pasillos'), _h(2203, 'el pasillo de Hewg')],
 'p4b_3': [_s(218.5, 'la Mesa Redonda'), _bz(104, 'Gideon'), _s(223, 'la Mesa Redonda')],
 'cierre_1': [_h(2124, 'la chimenea de la Mesa Redonda'), _bz(782.1, 'Gideon'), _s(210, 'la Mesa Redonda', 2.5)],
 'p2_1': [_b(121.5, 'miembro de la Mesa'), _bz(130, 'cómo funciona'), _h(298.3, 'pelear por las runas'), _h(2317.2, 'ir a escuchar a los Dos Dedos')],
 'p1c_6': [_b(238.2, 'Gideon pregunta'), _s(192, 'la mesa de las espadas'), _bz(242.4, 'Gideon pregunta'), _s(228, 'la Mesa Redonda'), _bz(689.9, 'Gideon pregunta')],
})
PLAN['p2_2'] = [PLAN['p2_2'][0], _h(2326.7, 'los Dos Dedos', 3.6), _h(2313, 'la anciana traduce')]
PLAN['p2_5'] = PLAN['p2_5'][:6] + [_h(2327.3, 'los Dedos tiemblan', 3.4)]; ANCLAS['p2_5'] = {7: 'Los Dedos, que ya solo'}
PLAN['p1b_0'][-1] = _s(232, 'coges el premio y te vas'); PLAN['p2c_2'][1] = _s(204.5, 'los pasillos')
# 1-ene 15:15 · rTz4PyJYphw (capital en ceniza, pelea con Gideon, Árbol ardiendo) y j2pqoZYSy7E (torre de Seluvis y el frasco)
_t = lambda a, t, d=3.9: ("rTz4PyJYphw", a, a + d, t)
_j = lambda a, t, d=3.9: ("j2pqoZYSy7E", a, a + d, t)
PLAN.update({
 'p2b_2': [_b(900.6, 'aquí estaba: Gideon en la ceniza', 3.8), _t(398.3, 'la capital cubierta de ceniza'), _t(402.3, 'hacia el trono'), _b(904.5, 'Gideon te espera')],
 'p2b_3': [_b(908.5, 'nadie debe ser Señor', 3.8), _b(912.4, 'nadie debe ser Señor', 3.5), _t(225.8, 'Gideon pelea para impedirlo')],
 'p2c_0': [_t(229.8, 'la pelea con Gideon'), _t(233.8, 'la pelea con Gideon'), _t(407.3, 'la alcoba de la reina Márika')],
 'p2c_1': [_t(575.6, 'el Árbol arde'), *[x for x in PLAN['p2c_1'] if x[0] == 'BAN_045']],
 'p2b_1': [PLAN['p2b_1'][0], _h(2347, 'los Dos Dedos, rotos'), _t(571.5, 'el Árbol ardiendo'), *[x for x in PLAN['p2b_1'] if x[0].startswith('-q7O')]],
 'p1_1': [_t(222.2, 'la pelea en la ceniza', 3.5), _c(110, 'contra Mohg'), _c(114, 'contra Mohg'), _c(118, 'contra Mohg'), _z('013', 6.5, 'la Mesa Redonda')],
 'p3_1': [_j(923, 'Seluvis'), _j(954.3, 'te da el frasco'), _j(959, 'busca a Nepheli'), _j(943, 'Seluvis en su torre')],
 'p3b_3': [_j(904.3, 'hacia la torre de Seluvis'), _j(914, 'la torre de Seluvis'), *[x for x in PLAN['p3b_3'] if x[0] == 'RNL_035'], _j(988, 'Seluvis'), _j(1009, 'Seluvis')],
})
ANCLAS.update({'p2b_2': {2: 'En la capital', 4: 'De pie'}, 'p2c_0': {3: 'la voluntad de la reina'}, 'p2b_1': {3: 'Quemar el', 4: 'Y allá vas'}, 'p3_1': {2: 'te da un'}})
PLAN['p2_5'] = PLAN['p2_5'][:2] + [_h(2331.4, 'la Lectora de Dedos'), _h(2336, 'la Lectora de Dedos'), _h(2340.2, 'la Lectora de Dedos'), _h(2466, 'la Lectora de Dedos'), _h(2327.3, 'los Dedos tiemblan', 3.4)]   # provisional: repite p2_2; cambiar cuando baje Pu8C0kStHvk 298-344
# 1-ene 15:13 · huecos chicos que no dependen de bajar nada
PLAN['p2c_0'] = PLAN['p2c_0'] + [_t(411.2, 'la alcoba de la reina Márika', 2.7)]
PLAN['p2_5'] = PLAN['p2_5'][:-1] + [_h(2472, 'la Lectora de Dedos'), PLAN['p2_5'][-1]]
PLAN['p2b_1'] = PLAN['p2b_1'][:2] + [(PLAN['p2b_1'][0][0], 22.5, 26.4, 'la Forja, antes del fuego')] + PLAN['p2b_1'][2:]
ANCLAS['p2b_1'] = {4: 'Quemar el', 5: 'Y allá vas'}
ANCLAS['p2_5'] = {8: 'Los Dedos, que ya solo'}
# 1-ene 15:33 · qMPd4uoSsV0 (hechizos robados, mirados cuadro por cuadro) y Ctr0r9iuVJg (Gideon te espera; su armadura)
_q = lambda a, t, d=3.9: ("qMPd4uoSsV0", a, a + d, t)
_r = lambda a, t, d=3.9: ("Ctr0r9iuVJg", a, a + d, t)
PLAN.update({
 'p2b_4': [_r(52, 'Gideon lanza hechizos', 3.2), _q(47.4, 'las calaveras de Rykard', 3.4), _q(21, 'la flor escarlata de Malenia', 3.9), ("3h5IIdRbqGc", 154, 157.9, 'Mohg, sangre'),
           _r(13.5, 'Gideon habla en la ceniza'), _q(59.6, 'otra vez la flor de Malenia', 3.9), _q(41, 'hechizos de Gideon')],
 'p2b_2': [_b(900.6, 'aquí estaba: Gideon en la ceniza', 3.8), _t(398.3, 'la capital cubierta de ceniza'), _t(402.3, 'hacia el trono'), _r(22.2, 'Gideon te espera en la escalinata')],
 'p2c_0': [_r(126.2, 'cae Gideon', 2.4), _r(131, 'su armadura'), _t(407.3, 'la alcoba de la reina Márika'), _t(411.2, 'la alcoba de la reina Márika', 2.7)],
 'cierre_1': [PLAN['cierre_1'][0], _q(54, 'el hechizo de Gideon', 3.6), PLAN['cierre_1'][2]],
})
ANCLAS.update({'p2b_4': {2: 'El de Rykard', 3: 'El de Malenia', 4: 'El de Mohg', 5: 'Se ha dicho'}, 'p2c_0': {2: 'la armadura', 3: 'la voluntad de la reina'}, 'cierre_1': {2: 'Gideon te pagaría'}})
PLAN['p2b_4'].insert(1, _r(48.2, 'la pelea con Gideon', 3.4))
ANCLAS['p2b_4'] = {3: 'El de Rykard', 4: 'El de Malenia', 5: 'El de Mohg', 6: 'Se ha dicho'}
PLAN['cierre_1'][2] = _s(210, 'la Mesa Redonda'); PLAN['cierre_1'].append(_r(139, 'con las cenizas en la espalda', 1.8))
PLAN['p3b_0'] = PLAN['p3b_0'][:3] + [("NegxKs8hpVg", 71.5, 75.4, 'el cuarto de las marionetas de Seluvis')]
ANCLAS['p3b_0'] = {2: 'Si antes le habías', 3: 'Se queja', 4: 'convertida en'}
PLAN['p3b_0'].insert(2, ("Z5gyQoYMAPE", 53.5, 57.2, 'le das la poción a Gideon')); ANCLAS['p3b_0'] = {2: 'Si antes le habías', 4: 'Se queja', 5: 'convertida en'}
# 1-ene 15:36 · Melina arde (d2FRpV9KrkY), lago de sangre (0TgCfhikJic), albináurico (Ogs11ER9u34) y repeticiones chicas
_m = lambda a, t, d=3.9: ("d2FRpV9KrkY", a, a + d, t)
_l = lambda a, t, d=3.9: ("0TgCfhikJic", a, a + d, t)
_kn = lambda a, t, d=3.9: ("kEbyJcUMPGk", a, a + d, t)
PLAN['p5b_0'] = [_m(1561.5, 'Melina enciende el Árbol'), _m(1596, 'el fuego del Árbol'), *PLAN['p5b_0'][1:]]
PLAN['p5b_2'] = PLAN['p5b_2'] + [("Ogs11ER9u34", 2286.5, 2290.4, 'un albináurico de la aldea')]
PLAN['p1_4'] = [_l(648.5, 'bajas al Palacio de Mohgwyn'), _l(527, 'el lago de sangre'), _l(533, 'el lago de sangre'), *PLAN['p1_4'][1:]]
ANCLAS['p1_4'] = {2: 'Cruzaste el lago', 4: 'Y al fondo'}
PLAN['p4_1'].append(("eBgwPG84YFA", 27, 30.9, 'Nepheli en la Mesa Redonda'))
PLAN['p4_4'].insert(1, ("fYz6wYgdZfw", 8, 11.9, 'Gideon tras el escritorio'))
PLAN['p4_0'].append(("eBgwPG84YFA", 20, 22, 'Nepheli'))
PLAN['p4_2'].insert(2, _kn(48, 'Nepheli', 3))
ANCLAS['p4_2'] = {2: 'Pero no es su padre', 4: 'y él la recogió'}
PLAN['p3b_5'].insert(3, _s(214, 'la Mesa Redonda'))
PLAN['p2b_2'].append(_r(16, 'Gideon te espera'))
PLAN['p2_5'].append(_m(1541.5, 'el Árbol Áureo')); ANCLAS['p2_5'] = {8: 'Los Dedos, que ya solo', 9: 'Y el Árbol Áureo'}
PLAN['p2b_4'].append(_r(56.5, 'la pelea con Gideon en la ceniza'))

# ---- 1-ene 16:15 (§R95): el mismo tramo no sale dos veces en el video
def _otra(k, n, *nuevo): PLAN[k] = [tuple(nuevo) if i == n else x for i, x in enumerate(PLAN[k])]
_otra("p3c_0", 0, "SaDOaZn0OQ0", 169.8, 173.7, "la Mesa Redonda, junto al fuego")
_otra("p2c_2", 3, "SaDOaZn0OQ0", 180, 183.9, "platicando en la Mesa Redonda")
_otra("p4b_4", 1, "eBgwPG84YFA", 37.5, 39.9, "Nepheli en el suelo")
PLAN["p4b_4"].append(("QiBbpaIssO0", 440, 443.9, "Gideon habla de ella"))
PLAN["p1b_0"].append(("SaDOaZn0OQ0", 196, 199.9, "te vas por el pasillo"))
PLAN["p2_5"] = [(x[0], 2323.6, 2326.6, *x[3:]) if x[1] == 2327.3 else x for x in PLAN["p2_5"]]

# ---- 1-ene 17:50: llegaron 0P6s22aqOnc (Gideon dice la frase que mandamos escuchar) y U-hb0vL5sgg
_GP, _GU = "0P6s22aqOnc", "U-hb0vL5sgg"
PLAN["p1b_2"] = [(_GP, 45.8, 49.7, "Gideon piensa en voz alta"), (_GP, 49.7, 53.6, "Gideon: «But perhaps it would be safer to destroy it»"), (_GP, 53.6, 55.6, "Gideon: «Miquella is the one thing…»"), (_GP, 56.5, 59.4, "Gideon, de cerca")]
PLAN["p1_2"] = [(_GP, 123.6, 127, "Gideon: «There are four more demigods yet to be located»"), *[("ZAH_073", 7.5, 11.3, x[3]) if x[0] == "ZAH_073" else x for x in PLAN["p1_2"]]]
ANCLAS["p1_2"] = {2: "De Radahn", 3: "de Rykard", 4: "y de Morgott", 5: "Pero el que más", 6: "En el Árbol"}
PLAN["p2_2"].append((_GU, 963, 966.9, "Gideon: eres nuestra mejor esperanza"))
PLAN["p2_4"] = [PLAN["p2_4"][0], *PLAN["p2_4"][2:], (_GU, 945.5, 949.4, "Gideon: «Wonderful! You are a worthy fellow»")]; ANCLAS["p2_4"] = {4: "Pero cuéntaselo"}
PLAN["cierre_0"] = [*PLAN["cierre_0"][:3], (_GU, 951, 954.9, "Gideon en su escritorio")]; ANCLAS["cierre_0"] = {4: "Aquí el informe"}
PLAN["p1c_2"].insert(2, (_GP, 130, 133.9, "Gideon no sabía nada de eso")); ANCLAS["p1c_2"] = {3: "Pero Gideon"}
PLAN["p3c_0"].insert(1, (_GU, 976.4, 978.9, "sales del despacho hacia la puerta")); ANCLAS["p3c_0"] = {k + (k > 1): v for k, v in (ANCLAS.get("p3c_0") or {}).items()}
PLAN["p3_1"].append(("j2pqoZYSy7E", 962.9, 964.9, "busca a Nepheli"))
_x = PLAN["p1_2"]; PLAN["p1_2"] = [*_x[:4], (_GP, 126.2, 129.9, "Gideon: «Miquella of the Haligtree»"), _x[4], ("ZAH_051", 0.3, 4.2, "el Árbol Hierático"), _x[5]]
ANCLAS["p1_2"] = {2: "De Radahn", 3: "de Rykard", 4: "y de Morgott", 5: "Pero el que más", 6: "el semidiós que nunca", 7: "En el Árbol", 8: "solo quedaba"}

# ---- 1-ene 17:55: llegó Malenia en movimiento (S7_XlGFe7ZE): fuera su foto, que era lo repetido
_ML = "S7_XlGFe7ZE"
PLAN["p2_3"] = [(_ML, 104.9, 108.8, "Malenia entre las flores") if x[0] == "FOTO_male" else x for x in PLAN["p2_3"]]
PLAN["p2_4"] = [(_ML, 100, 103.9, "Malenia, de cerca") if x[0] == "FOTO_male" else (_ML, 252, 255.9, "Malenia al ataque") if x[0] == "ZAH_051" else (_ML, 258, 261.9, "peleando contra Malenia") if x[0] == "ZAH_052" else x for x in PLAN["p2_4"]]
PLAN["p1_2"] = [("ZAH_051", 4.9, 8.8, "el Árbol Hierático") if x[0] == "ZAH_051" else x for x in PLAN["p1_2"]]
PLAN["p4b_1"].append((_GU, 967, 969.9, "Gideon, que sí la mandó por ahí"))
CAJA[_GP] = (.0325, 0, .9675, 1)      # trae barras negras de 60 px a los lados mientras habla
# 1-ene 18:20 · dos entradas que brincaban hacia atrás al salir de la toma (no había material antes del clip)
PLAN['p4b_0'] = [(x[0], 86.0, 89.2, *x[3:]) if x[0] == "kEbyJcUMPGk" and x[1] == 1 else x for x in PLAN['p4b_0']]
PLAN['p3_6'] = [(x[0], 1.7, 5.6, *x[3:]) if x[0] == "RNL_040" else x for x in PLAN['p3_6']]
# 1-ene 19:00 · YouTube cerró (3 rechazos): p1_5 con lo que hay. La bola de cabezas es captura real de la misión de Sellen (3,5 s).
PLAN['p1_5'] = [("SEL_lus", 0, 3.9, 'Lusat'), ("SEL_sel", 0, 4.9, 'Sellen'), ("FOTO_bola", 2.5, 6.0, 'Sellen acabó en esa bola de cabezas'),
                ("LIM_corre", 0, 3.9, 'un Sinluz cruza las Tierras Intermedias'), ("LIM_corre", 3.9, 7.6, 'sigue de largo sin contarle a nadie'), ("_RnAiV_mGZ4", 23.2, 28.4, 'los demás, contándoselo a Gideon')]
ANCLAS['p1_5'] = {3: "termina convertida", 4: "Haspi, eres", 6: "Los demás fuimos"}
# 1-ene 19:12 · «Y si jugaste la expansión»: se ve a Miquella en la expansión, no el charco de Mohg
PLAN['p1c_2'][0] = ("FOTO_miqdlc", 0.5, 4.4, 'Miquella en la expansión')
# 1-ene 21:30 · aunque no fueran los mismos segundos, el capullo desde arriba salía 5 veces y Nepheli sentada 13: se ve repetido
_kf = lambda a, t, d=3.9: ("10dpBUHsIyM", a, a + d, t)
_otra('p4_2', 2, *_kf(89.3, 'Nepheli Loux pelea con sus hachas', 3)); _otra('p4_2', 4, *_kf(84.2, 'Nepheli Loux en la pelea'))
_otra('p4_4', 3, *_kf(76, 'Nepheli pelea a tu lado'))
_otra('p3b_4', 1, "FOTO_nep_velo_b", 1, 4.9, 'Nepheli a salvo, en el trono de Velo Tormentoso')
_otra('p1c_0', 0, "FOTO_cap_b", 1, 4.9, 'el capullo de Miquella, de cerca'); _otra('p1c_0', 1, "3h5IIdRbqGc", 48, 51.9, 'el capullo gotea sangre')
_otra('p1c_3', 1, "3h5IIdRbqGc", 53.5, 57.4, 'el charco de sangre frente al capullo')
for _k, _v, _a in (('p3c_3', 200, 201.7), ('p2c_2', 204.5, 205.8)):      # sin el medio segundo en negro ni el menú de la hoguera
    PLAN[_k] = [(x[0], _a, _a + 3.9, *x[3:]) if x[0] == "SaDOaZn0OQ0" and x[1] == _v else x for x in PLAN[_k]]
