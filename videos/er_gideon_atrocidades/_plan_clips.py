# -*- coding: utf-8 -*-
"""PLAN de clips de Runa (lo lee asignar_clips.py): frase → [(id de YouTube o «L:<video>/<medio>», ini, fin, qué se ve[, recorte x0,y0,x1,y1])].
«POR MIRAR» = nadie lo ha visto: el rango es donde BUSCAR; al bajarlo, mirar la hoja y cambiarlo por cortes ≤ 4 s. El plan viejo (solo «desde») quedó en plan_frases_31dic.json.
VENTANAS de clip real OBLIGATORIAS sobre tomas: 70.85-77.94 · 280.99-284.14 · 412.80-418.50 (ya descontadas de TAPA)."""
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
