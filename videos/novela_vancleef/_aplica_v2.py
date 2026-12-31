import re
p='libreto.py'; s=open(p,encoding='utf-8').read()
def c(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
def linea(i,nueva):            # cambia (o borra) la línea con ese id
    global s
    m=re.findall(r'^    \("%s", .*\n'%i,s,re.M); assert len(m)==1,(i,len(m))
    fin='))' if m[0].rstrip().endswith('))') else '),'
    s=s.replace(m[0], ('    '+nueva+fin[1:]+'\n') if nueva else '')
def escena(k,texto):           # sustituye una escena entera
    global s
    m=re.search(r'^esc\("%s".*?(?=^esc\(|^# ═|^if __name__)'%k,s,re.M|re.S); assert m,k
    s=s[:m.start()]+texto.strip('\n')+'\n'+s[m.end():]
c('de calzas remendadas, llega al final de la fila.", 4.0','de calzas remendadas, llega al final de la fila. En la manga de un hombre de la fila asoma un hilo rojo.", 4.0')
linea('c6','("c6", "edwin", "[warmly] A Ventormenta. Por mar, que por tierra ya nos conocen.", .5)')
linea('d6','("d6", "nuevo", "[surprised, soft] Uy. [short pause] Déjame me acuerdo.", 1.0)')
linea('d8','("d8", "nuevo", "[tired] Cuando me tiemblan, cuento. Despacito, hasta cien. Me lo enseñó tu papá, el día que entré. Dice que antes de cien… siempre se pasa.", .5)')
linea('e4','("e4", "edwin", "[bitter] Nos la dieron quemada, hija. La subimos piedra por piedra, siete años, y en esos andamios se me murieron amigos que no te voy a contar cómo.", .6)')
linea('e7','("e7", "edwin", "[deadpan] Nada más.", 1.2)')
linea('e11','("e11", "edwin", "[tense] Ese reloj se queda aquí.", 1.0, "Lo guarda en el cajón. En el cajón hay más relojes.")')
linea('f3',None); c('"[tired] Fue mi mejor amigo.", .3)','"[tired] Fue mi mejor amigo.", 1.4, "Don Mamporro lo mira. No dice nada, y se nota.")')
linea('f4','("f4", "edwin", "[tired] Se quedó en la ciudad. Le dieron oficina. Con ventana.", .7)')
c('esc("despedida", "LA ESCALERA DEL BARCO, MADRUGADA.','''esc("orden", "EL CAMAROTE, un rato después. Nuevo en la puerta, sin entrar. En la litera, Vanessa tiene los ojos abiertos.", 2.0, 2.4,
    ("q1", "edwin", "[calm] Mañana, la del molino.", .8),
    ("q2", "nuevo", "[nervous] Jefe, es que… en la de los Cejade había gente. Adentro, digo. No es que uno se fije, pero gritaban.", .7),
    ("q3", "edwin", "[calm] Se les dejó aviso.", .7),
    ("q4", "nuevo", "[nervous] No sabían leer.", 2.2, "Edwin tarda. La niña no parpadea."),
    ("q5", "edwin", "[cold] Pues a éstos se lo lees.", 1.6))
esc("despedida", "«DOS NOCHES DESPUÉS». LA ESCALERA DEL BARCO, MADRUGADA.''')
linea('g4','("g4", "nuevo", "[sad] La del molino… se los leí. Dos veces. [short pause] Tenían una niña. Así, de tu tamaño.", 1.0)')
linea('g9','("g9", "nuevo", "[sad] Si oyes la campana, métete donde no quepa nadie más.", 1.4)')
linea('h3','("h3", "gryan", "[tired] ¿Conoces de otro? Once fincas me lleva quemadas. Y tráiganme la cabeza; sin cabeza no me lo firman.", .5)')
linea('h10','("h10", "sombra", "[casually] Propongo dados. De uno a cien. El que saque más, escoge.", .5)')
linea('h12','("h12", "sombra", "[annoyed] Sombra. Quedamos en que en el trabajo soy Sombra.", 1.4, "Marda sigue leyendo. Es la única. Le da la vuelta a la hoja.")')
c('No miente. Eso es lo peor. El guante','Le sostiene la mirada: no miente. El guante')
linea('i4','("i4", "fen", "[casually] ¿Alguien quiere pan? Lo acabo de hacer. Es mágico; al rato desaparece.", .4)')
linea('i5','("i5", "ines", "[tired] ¿Y el hambre?", .4)')
linea('i6','("i6", "fen", "[deadpan] Ésa se queda.", 1.0, "Le da uno a Nuevo. Nuevo lo mira y no se lo come.")')
linea('i7',None); linea('i8',None)
linea('i10','("i10", "nuevo", "[tired] Porque mañana toca otra finca. Y porque ya no me alcanza el cien.", 1.2)')
c('Cuando termina, Nuevo ya va corriendo lejos.','Cuando termina, Nuevo ya va lejos.')
linea('i13','("i13", "marda", "[loud] ¿Una qué? ¡Oye! ¿Hay una qué?", 2.6, "Nuevo voltea. Abre la boca. La cierra. Se va.")')
linea('i16','("i16", "fen", "[hopeful] Una letrina. Ojalá.", 1.2, "Marda se queda mirando el camino. Luego entra.")')
linea('j4','("j4", "edwin", "[calm] Vendí unos relojes.", .8)')
c('    ("j5", "nina"','''    ("j4b", "nina", "[serious] ¿El de los Cejade también?", 1.6, "Edwin mueve un montón que ya estaba derecho. En el cajón abierto solo queda la carta, sellada."),
    ("j4c", "nina", "[serious] Nuevo se fue.", .5),
    ("j4d", "edwin", "[confident] Fue por pan. Mañana cobra, y mañana vuelve. Así es la gente cuando le pagan.", .8),
    ("j5", "nina"''')
c('Mira los planos del cañón. Por primera vez no tiene la medida.','Mira los planos del cañón. Agarra la regla y la vuelve a soltar.')
c('la rampa se dobla. Nadie dice un chiste.','la rampa se dobla. Al fondo, Edwin pelea de espaldas: no quiere ganar, quiere llegar al camarote.')
linea('l7','("l7", "edwin", "[loud, defiant] ¡Nadie puede enfrentarse a la Hermandad! ★", 7.0, "Lo grita hacia el ropero, para tapar la voz de la niña. Acero. Una sombra cruza la rendija. Otra. Los golpes se comen los números.")')
c('    ("l12", "olmo"','''    ("l11b", "sombra", "[breathless] Treinta montones.", .4),
    ("l11c", "olmo", "[sincere] Somos cinco.", .4),
    ("l11d", "sombra", "[breathless] Seis y seis.", 1.0, "Monedas a los costales. Inés saca una carta del cajón."),
    ("l11e", "olmo", "[sincere] ¿Qué dice?", .3),
    ("l11f", "ines", "[tired] Que está cerrada.", 1.2),
    ("l11g", "nina", "[barely audible] Noventa y siete.", 1.2, "Solo los labios, junto a la rendija."),
    ("l12", "olmo"''')
c('"[casually] Sesenta.", 2.6, "Los dados ruedan hasta','"[casually] Sesenta.", 2.6, "Tira Marda. Sus dados ruedan hasta'); c('Marda se agacha por ellos.','Se agacha por ellos.')
c('Los pasos bajan la escalera. En la mesa queda un pan de Fendrel, entre treinta montones de monedas regadas.','Los cuatro bajan con los costales; uno no lo traían. Marda es la última: ve los dos platos en la mesa. Uno es chico. Todavía echa humo. No dice nada y sale. Quedan un pan de Fendrel y una moneda en el piso.')
linea('n2','("n2", "nina", "[flat] ¿Tú les dijiste dónde… Nuevo?", 3.0)')
linea('n3','("n3", "nuevo", "[broken voice] Si les decía de ti… no entraban.", 2.2)')
linea('n4','("n4", "nina", "[flat] Entonces sí te acordaste de mí.", 3.0, "Muerde el pan. El pan se deshace en luz azul. Cierra las manos y no hay nada. Sigue caminando.")')
escena('cocina','''
esc("cocina", "FINCA DE SALDEAN, COCINA, NOCHE. Una niña cubierta de ceniza está en el piso, junto al fogón. SALMA ya la está cobijando; el granjero SALDEAN sigue con la cuchara en el aire.", 3.0, 2.4,
    ("o1", "salma", "[warmly] ¿Cómo te llamas, mi vida? ¿De dónde vienes así?", 2.4, "Vanessa abre los ojos. Mira el fogón, la mesa, las tres sillas. Mira la puerta."),
    ("o2", "nina", "[flat] No sé.", 1.8),
    ("o3", "saldean", "[calm] ¿No sabe o no quiere?", .5),
    ("o4", "salma", "[firm] Tiene hambre. Lo demás es chisme.", 2.4, "Le sirve sopa hasta el borde. No tira ni una gota. La niña come."),
    ("o5", "saldean", "[confused] Es que entró, me vio… y se cayó.", .5),
    ("o6", "salma", "[warmly] A mí me pasó igual contigo.", 1.2),
    ("o7", "saldean", "[calm] De algún modo hay que decirle.", .8),
    ("o8", "salma", "[warmly] Hope.", .5),
    ("o9", "saldean", "[confused] ¿Y eso qué es?", .3),
    ("o10", "salma", "[warmly] Esperanza. Así le decía mi abuela.", .5),
    ("o11", "saldean", "[confused] ¿A la esperanza?", .4),
    ("o12", "salma", "[warmly] A la vaca.", 2.2, "La niña casi se ríe. Casi. Sus labios siguen contando."))
esc("tomas", "«CINCO AÑOS DESPUÉS». COLINA DEL CENTINELA, OTRO DÍA, LLUVIA. Hope sirve sopa. TOMÁS, flaco y canoso, esconde un trapo rojo en la manga.", 3.0, 2.0,
    ("r1", "tomas", "[tired] Yo conocí un guiso mejor. Bueno, mejor no. Más misterioso.", .6),
    ("r2", "hope", "[calm] ¿La receta era secreta?", 2.0, "Tomás levanta la cara, despacio."),
    ("r3", "tomas", "[shocked, soft] Tú estabas debajo de la mesa.", 1.2),
    ("r4", "hope", "[calm] ¿Cuántos quedan?", .7),
    ("r5", "tomas", "[sad] De los de antes, cuatro. Pero mira la fila. Cada año es más larga.", 1.0),
    ("r6", "hope", "[calm] ¿Alguien les ha pagado?", 1.2, "Le llena el plato hasta el borde. Él entiende. Se baja la manga."))
''')
i=s.index('    ("p7", "marda"'); f=s.index('if __name__')
s=s[:i]+'''    ("p7", "marda", "[broken voice] Había un ropero. [short pause] Y dos platos.", 1.8),
    ("p8", "marda", "[broken voice] Yo pregunté. Te lo juro. Pregunté quién más había.", .8),
    ("p9", "hope", "[curious] ¿Y qué te contestaron?", 2.2, "Marda voltea hacia la torre. Gryan está en la escalera; oyó todo."),
    ("p10", "gryan", "[shocked] ¿VanCleef… tenía una hija?", 1.8),
    ("p11", "hope", "[calm, cold] No decía.", 2.6, "Se amarra el pañuelo. En la fila, Tomás se amarra el suyo. Luego otro. Luego todos."),
    ("p12", "marda", "[scared] ¿Y la gente de la torre?", .9),
    ("p13", "hope", "[calm, cold] Se les dejó aviso.", 2.2, "La misma cara de su padre. La primera antorcha se enciende."),
    ("p14", "marda", "[broken voice] ¿Me vas a matar?", 1.8),
    ("p15", "hope", "[calm] No. Tú preguntaste. [short pause] Cierra los ojos y cuenta hasta cien.", 2.4, "Marda cierra los ojos. CORTE A NEGRO."),
    ("p16", "marda", "[scared] Noventa y ocho. [long pause] Noventa y nueve.", 3.0, "Sobre negro. El cien no llega. CRÉDITOS."))

'''+s[f:]
c('libreto (versión 1)','libreto (versión 2)')
open(p,'w',encoding='utf-8').write(s)
