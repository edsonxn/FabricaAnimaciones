import re
p='libreto.py'; s=open(p,encoding='utf-8').read()
def quita(k):
    global s
    m=re.search(r'^esc\("%s".*?(?=^esc\(|^# ═|^if __name__)'%k,s,re.M|re.S); assert m,k
    s=s[:m.start()]+s[m.end():]
for k in('proa','reloj','carta','orden'): quita(k)
nuevo='''esc("obra", "LA CALA, DÍA. Edwin cruza el barco en obra dando órdenes con la mano; Vanessa va detrás y le pasa cada herramienta antes de que la pida. Suben andamios, se agachan bajo las vigas, brincan cuerdas. La cámara va con ellos: nadie se queda quieto.", 2.0, 1.4,
    ("c1", "nina", "[curious] ¿Va a flotar?", .3),
    ("c2", "edwin", "[amused] Yo hice una catedral.", .4),
    ("c3", "nina", "[serious] ¿Y flota?", .7),
    ("c4", "edwin", "[laughs] Pásame el martillo.", .4, "Ella ya lo traía en la mano."),
    ("c5", "nina", "[curious] ¿Y ese cañón?", .4, "Pasan por debajo: es más grande que la casa de cualquiera."),
    ("c6", "edwin", "[deadpan] Es el recibo. Se lo vamos a llevar a Ventormenta. Por mar, que por tierra ya nos conocen.", .7),
    ("c7", "nina", "[curious] ¿Y esto? Tiene nombre atrás. Cejade.", 1.2, "Le enseña el reloj. Edwin se detiene por primera vez. Detrás de él, la obra sigue."),
    ("c8", "edwin", "[bitter] Esa ciudad nos la dieron quemada, hija. La subimos piedra por piedra. Se me murieron amigos en esos andamios.", .4),
    ("c9", "edwin", "[bitter] Y cuando pusimos la última, los nobles nos dieron las gracias.", .6),
    ("c10", "nina", "[curious] ¿Y qué más?", .4),
    ("c11", "edwin", "[deadpan] Nada más.", .9),
    ("c12", "nina", "[serious] ¿Y los Cejade eran nobles?", 1.2),
    ("c13", "edwin", "[firm] Le venden trigo al rey.", .5),
    ("c14", "nina", "[curious] ¿Y el rey sí les paga?", 1.3, "Un martillazo a destiempo. Edwin le quita el reloj, sin brusquedad."),
    ("c15", "edwin", "[tense] Éste se queda conmigo.", .8, "Lo echa a un cajón. En el cajón hay más relojes."))
esc("carta", "EL CAMAROTE, NOCHE. Edwin escribe. Don Mamporro lee por encima de su hombro; por la altura, no le cuesta nada. En la litera, un bulto con botas.", 1.6, 2.0,
    ("f1", "mam", "[deadpan] Pusiste «querido Baros» y «traidor» en el mismo renglón.", .4),
    ("f2", "edwin", "[tired] Fue mi mejor amigo. Se quedó en la ciudad. Le dieron oficina. [short pause] Con ventana.", .6),
    ("f6", "edwin", "[hesitant] Si a mí me pasa algo…", 1.0, "Los dos miran la litera."),
    ("f7", "mam", "[calm] Mándala.", .4),
    ("f8", "edwin", "[firm] Mañana.", .6, "La sella. La mete al cajón, con los relojes."),
    ("f9", "mam", "[deadpan] Igual que la paga.", .8, "Tocan. Nuevo, en la puerta, no entra."),
    ("q1", "edwin", "[calm] Mañana, la del molino.", .6),
    ("q2", "nuevo", "[nervous] Jefe, es que… en la de los Cejade había gente. Adentro, digo. No es que uno se fije, pero gritaban.", .6),
    ("q3", "edwin", "[calm] Se les dejó aviso.", .6),
    ("q4", "nuevo", "[nervous] No sabían leer.", 2.0, "Edwin tarda. En la litera, dos ojos abiertos."),
    ("q5", "edwin", "[cold] Pues a éstos se lo lees.", 1.2))
'''
m='esc("despedida"'; assert s.count(m)==1; s=s.replace(m,nuevo+m)
a='LA BODEGA. Nuevo, solo, se talla el hollín de las manos. No sale. Vanessa se le sienta enfrente.'
assert s.count(a)==1; s=s.replace(a,'LA BODEGA. Nuevo sube barriles de pólvora por una rampa, rápido, sin parar. Las manos negras le resbalan; se le va uno y Vanessa lo detiene con el pie.')
s=s.replace('libreto (versión 2)','libreto (versión 3)')
a='print("%-10s %5.1f s" % (k, d))'; assert a in s
s=s.replace(a,'hab = sum(len(re.sub(r"\\s+", " ", re.sub(r"\\[[^\\]]*\\]", "", l[2])).strip()) for l in e["lineas"]) / LET; print("%-10s %5.1f s · habla %2.0f %% · mayor silencio %.1f" % (k, d, 100 * hab / d, max([e["entra"]] + [l[3] for l in e["lineas"]])))')
open(p,'w',encoding='utf-8').write(s)
for q in('ESTADO.md',):
    e=open(q,encoding='utf-8').read(); m='- Sigue: prueba del camarote'; assert e.count(m)==1
    e=e.replace(m,'''- ★ **Edson, 26-dic: «El cap 1 hubo escenas que se sintieron lentas y algo aburridas para que lo tomes en cuenta para el cap 2».** No dijo cuáles. Medido en el 1: los cortes no son lentos (2,1-3,4 s por plano); lo sospechoso son (a) pláticas largas de gente quieta (cementerio 111 s, puesto 95 s, choza6 138 s) y (b) 13:13-16:43 con solo 31-44 % de habla y silencios de hasta 8 s, además de choza3, taller y tumba (23 %).
- ✔ `libreto.py` versión 3 por ese motivo: seis escenas de dos personas en un cuarto quedaron en cuatro; proa + reloj = «obra», caminando por el barco; carta + orden de quema en una sola; menos pausas. Versión 2 en `_libreto_v2.py`.
- ◐ Prueba del camarote encargada a la sesión `camarote-vancleef` (local_b7b3b7f8-4986-4ee9-a4b1-7d62e6fd548b). Al volver: comprobar video y medición antes de decirle a Edson si el 31 es posible.
'''+m)
    open(q,'w',encoding='utf-8').write(e)
q='../../canales/formula/nadie_lee_la_mision.md'; e=open(q,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in e else '\n'
m='- **Quien camina, mueve los pies**'; assert e.count(m)==1
e=e.replace(m,'''- **Ritmo (Edson, 26-dic): «hubo escenas que se sintieron lentas y algo aburridas».** Metas de Claude, por comprobar con la retención: ninguna plática de gente quieta pasa de 60 s; nunca dos seguidas; quien habla hace algo o camina; silencios de más de 3 s solo si pasa algo en pantalla; cada escena cambia la situación. Medir en el libreto antes de grabar (`python libreto.py` del capítulo 2 da duración, % de habla y mayor silencio).'''+nl+m)
open(q,'w',encoding='utf-8',newline='').write(e)
