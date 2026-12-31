p='guion.py'; s=open(p,encoding='utf8').read()
def linea(ini,nueva):
    global s
    L=s.split('\n'); I=[i for i,x in enumerate(L) if x.strip().startswith('"'+ini)]
    assert len(I)==1,(ini,len(I)); 
    if nueva is None: r=L.pop(I[0]).strip()
    else: r=L[I[0]].strip(); L[I[0]]='        "'+nueva+'",'
    s='\n'.join(L); return r
def cambia(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
linea('Pero si le hablas otra vez','Pero si le hablas otra vez, sigue pensando en voz alta. Dice que, si Miquella sigue dormido en su capullo, todo irá bien.')
linea('Que quizá sería más seguro','Que quizá sería más seguro destruirlo. Porque Miquella es lo único que sigue siendo un misterio para él.')
cambia('sigue golpeando el metal, y ya no se acuerda ni de quién eres. Roderika está a su lado, y no lo quiere dejar solo.','sigue golpeando el metal. Roderika te pide que la ayudes a sacarlo de ahí, y él no se quiere ir.')
cambia(' Ni siquiera los menciona. [short pause] Y ahí está el detalle. Ni siquiera los menciona.','')
cambia('Un herrero encadenado y una muchacha asustada, al otro lado del pasillo.','Pero al otro lado del pasillo hay un herrero que no se quiere ir, y una muchacha que no lo quiere dejar.')
cambia('Esa ya tiene su propio video.','Esa ya la contamos en otro video.')
cambia('Si le preguntas por su padre, te habla de él con orgullo.','Ella misma te recomienda que vayas a conocer a su padre.')
cambia(' Nepheli no trabajaba por dinero. Trabajaba por esa promesa.',' Y ella se lo creyó.')
cambia('Y por esa promesa la encuentras en la aldea','Más adelante la encuentras en la aldea')
linea('Cuando Nepheli ata los cabos','Nepheli se enfrenta a los que lo hicieron. Eran peones de su padre, y él la echa. Gideon te lo resume así: empezó a sospechar, y ya no le servía.')
cambia('Si además ayudaste a Kenneth Haight, la verás gobernando','Y después de vencer a Morgott, la verás gobernando')
linea('Entonces vas a contárselo a Gideon','Cuando vuelves con Gideon, ya se ha enterado. Te aclara que él ya no es su padre, te da las gracias, y se disculpa. [short pause] Contigo. Por el tiempo que te hizo perder.')
r=linea('Reinier nos aclaró',None)
L=s.split('\n'); i=[k for k,x in enumerate(L) if x.strip().startswith('"Y hay una versión todavía peor')][0]
L.insert(i,'        "En el video del Sinluz, Reinier nos aclaró que esas atrocidades las cometes solo si quieres. Exacto, Reinier. Acabas de describir la parte grave.",'); s='\n'.join(L)
linea('Y fíjate en lo que se le','Y fíjate en esa palabra. Marioneta. El frasco no dice qué hace, y Seluvis tampoco. Pero Gideon reconoció la poción en cuanto se la enseñaste. [short pause] O sea, que sabía muy bien qué le iba a pasar a su hija cuando te contestó que no pensaba meterse.')
linea('En el sótano de Seluvis','En el sótano de Seluvis hay otra marioneta, la de Dolores, una arquera que fue crítica y amiga de Gideon. Por ella se enemistaron él y Seluvis. Hasta dónde supo Gideon, el juego no lo dice.')
cambia('El juego no aclara si Ensha iba por su cuenta o si cumplía órdenes.','Gideon dice que Ensha se adelantó por su cuenta. El juego no lo confirma.')
cambia('cuando le llevas noticias de Malenia.','cuando vences a Malenia y le hablas de las raíces del Árbol Hierático.')
linea('El hombre que te mandó a escuchar','El hombre que te mandó a escuchar a los Dedos acabó sabiendo que estaban rotos.')
cambia('Ahí lo admite. Está roto, y hace mucho.','Ahí lo admite. Los Dos Dedos están rotos, y desde hace mucho.')
linea('No dice qué vio','Solo da una pista: un final que no debería ocurrir. El hombre que quería saberlo todo, una vez, supo de más.')
cambia('que ya se lo sabía todo. [short pause] Le quitamos el casco al cadáver hace un minuto.','que ya se lo sabía todo. [short pause] Y mira cómo acabó el informe.')
# Carlos pasa a la corrección de p3
linea('Y nosotros, desde luego',None)
linea('Pues nos toca corregirnos','Pues nos toca corregirnos, porque él mismo te dice para qué lo quiere. [short pause] Para reírse de Seluvis.')
L=s.split('\n'); i=[k for k,x in enumerate(L) if x.strip().startswith('"Pues nos toca corregirnos')][0]
L.insert(i+1,'        "Y ya que estamos corrigiendo: Carlos nos corrigió el video de Rennala. La segunda fase de esa pelea no es ella. Es un hechizo de su hija Ranni. Tiene razón, y varios más nos lo dijeron. Gracias, Carlos.",'); s='\n'.join(L)
cambia('Siguen empatados Parches, Rellana, y la llama frenética.','Ahí siguen Parches, Rellana, y la llama frenética.')
cambia('A Gideon le faltaba uno. De Radahn sabía. De Rykard, de Malenia y de Morgott, también. Pero Miquella, el semidiós que nunca creció, no aparecía por ninguna parte.','A Gideon le faltaban cuatro. De Radahn, de Rykard y de Morgott sabía. Pero el que más se le resistía era Miquella, el semidiós que nunca creció.')
cambia('antes de quemar el Árbol. Si te adelantaste','antes de vencer a Maliketh. Si te adelantaste')
linea('Y así encaja todo lo demás','Y así encaja todo lo demás. Lo que ya no le sirve, que arda. Y lo que no entiende, mejor que no exista.')
cambia('llevaba siglos escondido','llevaba muchísimo tiempo escondido')
open(p,'w',encoding='utf8').write(s)
