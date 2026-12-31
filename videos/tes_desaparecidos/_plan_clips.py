# -*- coding: utf-8 -*-
"""PLAN de clips (lo lee asignar_clips.py): frase → [(video, ini, fin, qué se ve[, recorte x0,y0,x1,y1])]. Segundos del video ORIGINAL.
«POR MIRAR» = nadie lo ha visto todavía: el rango es donde hay que BUSCAR, no un corte (asignar_clips.py cortar lo salta). Al bajarlo: _hoja.py <id>, y cambiar por cortes ≤ 4 s.
«L:<video>/scene-NNN» = clip que ya está en disco en otro video nuestro (segundos dentro de ese archivo)."""
N8, D1 = "nHiT_AB9jJ4", "Dm0oFT4rwxc"; S = "L:tes_seguidores_nunca/scene-"; F = "L:fo_misiones_crueles/scene-"
WULF = (.40, .02, .88, .50); HAM = (.13, 0, .87, .74); HEL = (.23, .04, 1, .81); ARR = (.11, 0, .89, .78)   # ARR quita el subtítulo nativo en inglés
CAJA = {D1: HAM}
GAMA = {S + "050": 1.5, S + "054": 1.25}
ANCLAS = {"p3_2": {2: "en una carta", 3: "escondida", 5: "Huyó"}, "p13_2": {3: "unos sprigganes"}, "p3_3": {3: "Y se volvió a ir"}, "p3_4": {3: "Y te regala"}}
M = "POR MIRAR: "
V3, V4, V5 = "VPfz_jQi_fw", "94I44JiU-cY", "5DEHF4o_fhQ"   # V3: PROHIBIDO 2:49-3:54
ZAF = (.13, .02, .87, .76); ZC = (.27, .04, .73, .50); GLO = (.13, .02, .87, .76); VAL = (.22, .08, .82, .68); PIE = (.2, .06, .8, .66)
GAMA.update({V3: 1.35, V4: 1.2, V5: 1.6})
# material DESCARTADO de otros videos nuestros: nunca salió publicado (cotejado cuadro a cuadro con sus medios y, los S+, con el MASTER, 31-dic)
RS, RN, RE = "L:tes_seguidores_nunca/_respaldo/scene-", "L:tes_nivel_mal/_respaldo/scene-", "L:tes_enemigos_mal/_respaldo/scene-"
VIN = (.25, .12, .90, .77); GAN = (.02, 0, .88, .86); BUZ = (.06, .10, .94, .98); PER = (0, 0, .86, .86)
FON = "fondo neutro bajo la tarjeta: "
PLAN = {
 "cierre_0": [(RN + "015_1798130451", 0, 3.6, "sales a caminar por La Grieta"), (RN + "015_1798130451", 3.6, 7.2, "sales a caminar por La Grieta")],
 "p5_4": [(RE + "039_1798559083", 0, 3.8, FON + "mamuts junto al río"), (RE + "039_1798559083", 3.8, 7.6, FON + "mamuts junto al río"), (RE + "039_1798559083", 7.6, 10.4, FON + "mamut de cerca")],
 "p6_4": [(RS + "005_1798253850", 0, 3.1, FON + "llanura al atardecer"), (RS + "005_1798253850", 3.1, 6.2, FON + "llanura al atardecer"), (RS + "005_1798253850", 6.2, 9.3, FON + "llanura al atardecer")],
 "p7_4": [(RN + "033_1798128488", 0, 3.8, FON + "entrando a Carrera Blanca"), (RN + "033_1798128488", 3.8, 7.6, FON + "Carrera Blanca"), (RN + "048_1798129858", 0, 3.4, FON + "camino de piedra")],
 "p11_4": [(RE + "078_1798559659", 0, 4, FON + "caminando por el bosque"), (RE + "078_1798559659", 4, 8, FON + "caminando por el bosque"), (RE + "078_1798559659", 8, 10.7, FON + "caminando por el bosque")],
 "intro_2": [(RN + "018_1798128226", .2, 4, "Skyrim: a caballo hacia el pueblo (fondo de la animación)"), (RN + "018_1798128226", 4.8, 8.7, "Skyrim: Carrera Blanca a lo lejos (fondo de la animación)")],
 "intro_0": [("qJo9TbU63sY", 90, 200, M + "carreta entrando a Helgen y el niño en el porche con su padre")],
 "intro_1": [("qJo9TbU63sY", 200, 420, M + "llega Alduin sobre Helgen"), (D1, 0, 3.6, "Helgen en pleno ataque: el niño agachado y Hadvar", HEL), (D1, 8, 10, "Haming vivo, sentado en la choza", (0, 0, 1, 1)), (D1, 10.5, 14, "Haming de cerca")],
 "intro_3": [("FlrDYxSkZwU", 0, 600, M + "Wyndelio como fantasma"), ("bdmUKclM9TE", 0, 558, M + "Fjola, jefa de los bandidos"), ("V3eTrg0fU8k", 0, 31, M + "Tel Mithryn / Varona")],
 "intro_4": [(RN + "102_1798129220", 0, 3.3, "saqueando un cofre (+ pegatina cuchara)"), (RN + "102_1798129220", 3.3, 6.6, "llevándose lo del cofre (+ pegatina cuchara)")],
 "p15_0": [("zn4r_lUYxpE", 0, 189, M + "cadáver de Leifnarr en el cuarto de tortura")],
 "p15_1": [("dsX0lN0yPZM", 0, 352, M + "Grosta en el Aserradero de Duramen")],
 "p15_2": [("zn4r_lUYxpE", 0, 189, M + "Hondonada del Timón Roto, cadena y pared falsa"), ("H9eBD3yOCW8", 0, 420, M + "lo mismo, alternativa")],
 "p15_3": [("dsX0lN0yPZM", 0, 352, M + "se le da la noticia a Grosta")],
 "p15_4": [("H9eBD3yOCW8", 0, 420, M + "cadáver de Leifnarr")],
 "p14_0": [("FlrDYxSkZwU", 0, 600, M + "Wyndelio fantasma")], "p14_1": [("FlrDYxSkZwU", 0, 600, M + "Paraje de Ivar, Wilhelm y entrada del túmulo")],
 "p14_2": [("FlrDYxSkZwU", 0, 600, M + "el fantasma ataca, poción, puerta de la garra")], "p14_3": [("FlrDYxSkZwU", 0, 600, M + "diario de Wyndelio")], "p14_4": [("FlrDYxSkZwU", 0, 600, M + "Wyndelio muerto")],
 "p13_0": [(V5, 24, 28, "Valdr sentado y herido", VAL)], "p13_1": [(V5, 30, 34, "Valdr sentado junto a la caverna", VAL), (V5, 82, 86, "entrada de la Caverna de la Madre Musgo"), (V5, 95.9, 97.7, "uno de los cazadores muerto en el suelo (el otro, 150.9-151.7, casi no se distingue: pegatina)", (.33, .3, 1, .97))],
 "p13_2": [(V5, 142.6, 146.4, "la osa envuelta en fuego", (.2, 0, .95, .75)), (V5, 148.3, 150.7, "la osa cae"), (V5, 112.8, 115.8, "spriggan de frente", (.32, .02, .92, .62)), (V5, 179.6, 183.4, "spriggan muere entre hojas verdes")], "p13_3": [(V5, 60, 63, "«Completed: Heal Valdr's injuries»", (.15, 0, .85, .7)), (V5, 221.9, 224.9, "Valdr llega; «Completed: Clear out Moss Mother Cavern»", PIE), (V5, 231, 234.4, "arriba sale «Valdr's Lucky Dagger added»", (.15, 0, .85, .7))],
 "p13_4": [(V5, 225, 229, "Valdr de pie", PIE), (V5, 238, 242, "Valdr de pie", PIE)], "p13_5": [(V5, 36, 39.5, "Valdr solo, sentado", VAL), (V5, 242.5, 246, "Valdr de pie", PIE)],
 "p12_0": [(V4, 350.6, 352.35, "se abre la jaula: el cadáver de Firir"), (V4, 354.7, 355.7, "la nota rota sobre su cuerpo")], "p12_1": [(V4, 346.4, 349.9, "Profundidades del Viento Helado, chozas falmer"), (V4, 330.2, 333.4, "falmer en el corral", (.1, 0, .9, .8)), (V4, 340.2, 343.4, "un falmer sale de su choza y ataca", (.1, .05, .9, .85))], "p12_2": [(V4, 357, 361, "la nota rota de cerca: «Eydis, my love… forgive me»", (.28, .12, .80, .64))],
 "p12_3": [("cfvaKiAXQyk", 0, 330, M + "Viejo Hroldan, Eydis y Skuli")], "p12_4": [(V4, 361.5, 365.5, "la nota rota abierta sobre el cadáver"), (V4, 366, 369.5, "la nota rota de cerca", (.28, .12, .80, .64))],
 "p11_0": [("YiYf9Obxj1A", 98, 142, M + "Angeline en su botica")],
 "p11_1": [("YiYf9Obxj1A", 98, 142, M + "Angeline 1:38-2:22"), (S + "004", 0, 3.8, "calle de Soledad entrando por el arco"), (RS + "073_1798253437", 0, 3.7, "Carrera Blanca entera, a lo lejos", BUZ), (RS + "073_1798253437", 3.7, 7.4, "Carrera Blanca entera, a lo lejos", BUZ)],
 "p11_2": [("ye94uvQWfOg", 0, 214, M + "capitán Aldis en Soledad"), (S + "004", 3.8, 7.4, "calle de Soledad, casas altas"), (S + "013", 5.6, 8.4, "Soledad, calle hacia el mercado", (0, .12, .88, 1))],
 "p11_3": [("YiYf9Obxj1A", 15, 142, M + "convencer a Aldis y noticia a Angeline")], "p11_5": [("ye94uvQWfOg", 0, 214, M + "Aldis entrenando soldados")],
 "p10_0": [("zJhcHybyGeg", 372, 420, M + "Derkeeto en el foso (muy azul)")],
 "p10_1": [("zJhcHybyGeg", 315, 372, M + "Derkeeto en el foso"), (S + "029", 4.4, 8.2, "Cruce de Agua Oscura: una vecina y su tienda (segundos que no se usaron)", ARR), (V4, 297, 300, "un falmer"), (V4, 321, 323.5, "cueva con agua")],
 "p10_2": [("zJhcHybyGeg", 333, 420, M + "reja 5:33, urna, Derkeeto 6:12")], "p10_3": [(RN + "019_1798128253", 0, 3.3, "forzando una cerradura con ganzúas", GAN), (RN + "019_1798128253", 3.3, 6.5, "forzando una cerradura con ganzúas", GAN), ("zJhcHybyGeg", 330, 372, M + "la reja del foso 5:33")],
 "p10_4": [(RS + "053_1798254691", 0, 3.6, "el perro Vigilancia sentado de frente"), (RS + "050_1798253872", 2.2, 6, "el perro Vigilancia estirándose", PER), (RS + "053_1798254691", 3.6, 7.2, "el perro Vigilancia sentado de frente"), (RS + "050_1798253872", 7, 10.4, "el perro Vigilancia estirándose", PER), ("ZRfTLoAAiNc", 0, 88, M + "Meeko")],
 "p10_5": [("zJhcHybyGeg", 670, 705, M + "la cueva por fuera 11:26, o el pueblo")],
 "p9_0": [("Fo9C9xiZghI", 378, 400, M + "cadáver de Isabelle")], "p9_1": [(RN + "101_1798130231", 7, 11, "el mapa del juego: Hibernalia"), (RN + "101_1798130231", 3, 7, "el mapa del juego: se acerca a Hibernalia"), ("Fo9C9xiZghI", 115, 150, M + "Ranmir 2:10")], "p9_2": [("Fo9C9xiZghI", 291, 305, M + "Vex 4:51-5:05")],
 "p9_3": [("Fo9C9xiZghI", 363, 400, M + "Cueva de Hob 6:03, carta 6:32")], "p9_4": [(RN + "087_1798129052", 0, 2.6, "espada vinculada en la mano", VIN), (RN + "087_1798129052", 6.2, 7.2, "espada vinculada en la mano", VIN)], "p9_5": [("Fo9C9xiZghI", 451, 490, M + "Ranmir al final")],
 "p8_0": [(N8, 90.5, 94, "Torkild de pie, de cerca")],
 "p8_1": [(N8, 30, 33.5, "mapa de Solstheim del juego"), (N8, 171, 174.8, "Aldea Skaal"), (N8, 206, 210, "Wulf de frente", WULF)],
 "p8_2": [(N8, 84.5, 88.3, "Torkild a lo lejos en el hielo"), (N8, 95, 99, "Torkild de cerca, cara visible"), (N8, 104.5, 108.4, "se retuerce y empieza a transformarse"), (N8, 108.4, 112, "se convierte en hombre oso")],
 "p8_3": [(N8, 117.5, 121.5, "el hombre oso cae muerto"), (N8, 122, 126, "se registra al hombre oso: en el inventario sale «Torkild's Letter to Wulf»"), (N8, 211, 214.6, "Wulf escucha qué quedó de su hermano", WULF)],
 "p8_4": [(N8, 60.5, 64, "costa helada de Solstheim"), (N8, 66, 70, "costa de Solstheim"), (N8, 133, 135.3, "costa de Solstheim al irse"), (N8, 138.5, 141, "mapa de Solstheim")],
 "p8_5": [(N8, 100, 103.5, "Torkild humano"), (N8, 112.5, 116.5, "Torkild ya hombre oso")],
 "p7_0": [("SdwLN33OWvE", 0, 616, M + "Selveni; de Savela NO existe imagen (no aparece en el juego)")], "p7_1": [("SdwLN33OWvE", 0, 616, M + "Selveni en la telaraña")], "p7_2": [("SdwLN33OWvE", 0, 616, M + "Selveni contando lo suyo"), ("LyOt979dv7g", 0, 420, M + "orfanato de Riften")],
 "p7_3": [("LyOt979dv7g", 0, 420, M + "orfanato de Riften"), (RS + "088_1798253606", 0, 3.4, "el mapa del juego, zona de Riften"), (RS + "088_1798253606", 3.4, 6.9, "el mapa del juego, zona de Riften")], "p7_5": [("SdwLN33OWvE", 0, 616, M + "salida de la cueva")],
 "p6_0": [("bdmUKclM9TE", 0, 558, M + "Fjola")], "p6_1": [("bdmUKclM9TE", 0, 558, M + "Christer y Guardia Brumosa por fuera")], "p6_2": [("bdmUKclM9TE", 0, 558, M + "torre y «Bandit Leader»")], "p6_3": [("bdmUKclM9TE", 0, 558, M + "Fjola habla y da el anillo")], "p6_5": [("bdmUKclM9TE", 0, 558, M + "Christer al final")],
 "p5_0": [("yD9NAzKU2Lc", 455, 468, M + "esqueleto de Graciano 7:41")], "p5_1": [("urzFU81__OE", 0, 260, M + "Crescio cavando en la mina")], "p5_2": [("yD9NAzKU2Lc", 445, 575, M + "túmulo, cuerpo 7:41, energía roja 8:11, puerta 8:40")],
 "p5_3": [("AEgCPjeN77A", 0, 60, M + "Morrowind Bloodmoon, Roca del Cuervo (fuera de _tramos.txt: buscar segundos)")], "p5_5": [("urzFU81__OE", 0, 260, M + "la mina y Crescio")],
 "p4_0": [("PBqEp0CVdZ0", 0, 89, M + "Svidi / Lynly")], "p4_1": [("NQ4eI9ra1do", 0, 106, M + "Sibbi en su celda")], "p4_2": [("M-WQSqRlLJA", 0, 81, M + "Lynly canta en Vilemyr")], "p4_3": [("PBqEp0CVdZ0", 0, 89, M + "delatarla")], "p4_4": [("4BxR8hJ6w6I", 0, 240, M + "Sibbi paga")],
 "campana_0": [(RS + "005_1798253982", .6, 3.6, "paisaje de Skyrim con caballo"), (RS + "005_1798253982", 5, 8, "paisaje de Skyrim con caballo")], "campana_1": [(RN + "001_1798127976", 0, 4, "jinete solo en la nieve"), (RN + "001_1798127976", 4.4, 8.4, "jinete que se aleja en la nieve")],
 "p3_0": [(V3, 135.3, 139, "Zafiro de frente en Riften", ZAF)], "p3_1": [(V3, 162.6, 166.6, "Zafiro: «no conozco a nadie aquí»", ZAF), (V3, 148.6, 152.6, "Zafiro, cara de cerca", ZC)], "p3_2": [(V3, 6, 10, "Glover Mallory de frente, Roca del Cuervo", GLO), (V3, 110, 113.6, "la carta: «My dearest daughter Sapphire»", (.16, .02, .86, .72)), (V3, 36.8, 39.2, "bajando al sótano de Glover"), (V3, 105, 108.4, "la carta junto al cofre, en el sótano"), (V3, 13.6, 17.4, "Glover hablando", GLO), (V3, 18, 22, "Glover hablando", GLO)],
 "p3_3": [(V3, 142.2, 145.8, "Zafiro, cara de cerca, en Riften", ZC), (V3, 145.8, 148.6, "Zafiro en Riften", ZAF), (V3, 27.1, 29.2, "Glover se da la vuelta y se va"), (V3, .4, 2.3, "Glover de espaldas", GLO)], "p3_4": [(V3, 139, 142, "«Creo que esto es tuyo»: se le da la carta", ZAF), (V3, 153, 157, "Zafiro: «toma, me daba suerte»", ZC), (V3, 157, 160.8, "entrega el zafiro («Sapphire added»)", (0, 0, .77, .77))], "p3_5": [(V3, 22.2, 25.2, "Glover de frente", GLO), (V3, 57, 61, "la armadura de Blackguard guardada en su sótano")],
 "p2_0": [("V3eTrg0fU8k", 0, 31, M + "Tel Mithryn")], "p2_1": [(RS + "035_1798252585", 0, 3.7, "Neloth en Tel Mithryn, de frente"), (RS + "038_1798252668", 0, 3.6, "la ceniza de Solstheim, hongos gigantes"), (RS + "038_1798252668", 3.6, 7.1, "el camino de ceniza hacia Tel Mithryn")], "p2_2": [(RS + "038_1798252668", 7.1, 10.6, "el camino entre la ceniza, junto a Tel Mithryn"), ("BMeWP1AqLCE", 0, 68, M + "cuerpo de Varona con los tres engendros")],
 "p2_3": [("00bGHac-Ndg", 0, 185, M + "Varona")], "p2_4": [(RS + "035_1798252585", 3.7, 7.3, "Neloth, de frente"), ("V3eTrg0fU8k", 125, 140, M + "Neloth 2:05-2:20")], "p2_5": [("BMeWP1AqLCE", 0, 68, M + "cuerpo de Varona")],
 "p1_0": [(D1, 4, 7.6, "el niño agachado entre las ruinas de Helgen", HEL)],
 "p1_1": [(D1, 14.5, 18, "Haming de cerca"), ("qJo9TbU63sY", 90, 200, M + "la carreta pasa y el niño está con su padre")],
 "p1_2": [("qJo9TbU63sY", 200, 560, M + "Alduin, Torolf herido y Haming corriendo"), (RN + "029_1798128390", 0, 8.8, M + "YA EN DISCO y visto: dentro del fuerte de Helgen, sale «Escape Helgen» (recorte .13,.02,.87,.76); sirve para «Su madre tampoco salió de Helgen», pero falta Alduin")],
 "p1_3": [("4uplWn0fBBM", 0, 150, M + "Choza de Froki por fuera"), (D1, 46, 48, "Haming en la choza"), (D1, 48.6, 52, "el abuelo Froki")],
 "p1_4": [(D1, 52.5, 56.5, "Froki hablando"), (D1, 64, 65.6, "Haming a la mesa, oso disecado al fondo", (0, 0, 1, 1)), (D1, 19, 22.8, "Haming escuchando"), (D1, 57, 60.5, "Froki")],
 "p1_5": [(D1, 32.5, 36, "Haming habla de sus padres"), (D1, 40.5, 44, "Haming habla del dragón de Helgen")],
 "p1_6": [(RE + "061_1798559501", 0, 3.9, "un dragón volando encima, en pelea")],
 "cierre_1": [(RE + "016_1798558646", .2, 3.4, "paisaje de Skyrim"), (RE + "016_1798558646", 3.4, 6.6, "paisaje de Skyrim"), (RE + "016_1798558646", 6.6, 9.6, "paisaje de Skyrim"), (RE + "057_1798559244", 4.2, 7, "jinete en la montaña")],
 "cierre_2": [(RE + "107_1798560010", 0, 2.4, "Fallout 4: dentro de la servoarmadura"), (RE + "107_1798560010", 2.4, 4.7, "Fallout 4: dentro de la servoarmadura")],
 "cierre_3": [("4uplWn0fBBM", 0, 150, M + "Choza de Froki por fuera"), (D1, 24, 27.5, "Haming en la choza")],
}
COM = {"p11_4": "Ugykcu1av5z_yigcdRN4AaABAg", "p10_4": "UgyYtN83qis2Cvvp3Ad4AaABAg", "p9_4": "UgyTbn3tpOTeqzGkFgZ4AaABAg", "p8_4": "UgyLw2RrV7FluNNHkHZ4AaABAg", "p7_4": "UgwxnyjIPL51rqKyrc94AaABAg", "p6_4": "UgxKQ7DVRuvjxmgo1rl4AaABAg", "p5_4": "UgxRBmd67riupT9f2zV4AaABAg", "cierre_1": "Ugyhhda2WNB7k7BeTUV4AaABAg", "cierre_2": "Ugyhhda2WNB7k7BeTUV4AaABAg_b"}
# imagen de respaldo por puesto mientras no haya clip (pegatinas/<x>.png · pantallas/<x>.jpg)
RESPALDO = {"p15": "pantallas/aserradero pantallas/timon_roto pegatinas/leifnarr", "p14": "pantallas/vilemyr pegatinas/wyndelius pegatinas/wilhelm pegatinas/garra_zafiro pegatinas/pocion_filtro", "p13": "pantallas/madre_musgo pantallas/madre_musgo_int pegatinas/valdr pegatinas/ari pegatinas/spriggan pegatinas/oso pegatinas/daga_valdr",
 "p12": "pantallas/hroldan pantallas/hroldan2 pegatinas/firir pegatinas/eydis pegatinas/skuli pegatinas/cucharon", "p11": "pantallas/botica pegatinas/angeline pegatinas/aldis pegatinas/skooma", "p10": "pantallas/darkwater pegatinas/derkeethus pegatinas/falmer pegatinas/ganzua pegatinas/vigilancia pegatinas/meeko",
 "p9": "pantallas/hob pegatinas/isabelle pegatinas/ranmir pegatinas/vex pegatinas/carta_isabelle", "p8": "pantallas/skaal pegatinas/torkild pegatinas/wulf pegatinas/hombre_oso", "p7": "pantallas/southfringe pantallas/orfanato pegatinas/selveni pegatinas/constance", "p6": "pantallas/guardia_brumosa pegatinas/christer pegatinas/fjola pegatinas/anillo_fjola",
 "p5": "pantallas/bloodmoon_mina pegatinas/crescio pegatinas/graciano_esqueleto pegatinas/graciano_bloodmoon", "p4": "pantallas/vilemyr pegatinas/sibbi pegatinas/lynly", "p3": "pegatinas/zafiro pegatinas/glover pegatinas/gema_zafiro", "p2": "pegatinas/tel_mithryn pegatinas/varona pegatinas/neloth pegatinas/engendro_ceniza pegatinas/canis",
 "p1": "pantallas/froki_choza pantallas/froki2 pegatinas/haming pegatinas/torolf pegatinas/froki pegatinas/alduin", "cierre": "pantallas/froki_choza pegatinas/radio_yermo", "intro": "pegatinas/haming pegatinas/alduin pegatinas/wyndelius pegatinas/fjola pegatinas/varona pegatinas/cuchara"}
