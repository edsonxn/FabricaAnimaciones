# -*- coding: utf-8 -*-
"""Plan de clips POR FRASE (no por beat): cada plano entra en la palabra que lo nombra. Escribe cortes.json para _cortar.py.
  python _plan_clips.py            valida y escribe cortes.json (necesita timeline.json y beats.json)
  python _plan_clips.py --prov     solo valida con atlas/_tl_prov.json
PLAN[frase] = [(ancla o "", id de YouTube o archivo del banco sin ia_, segundo, fin útil[, duración si el SIGUIENTE no lleva ancla]), …]   · «=» al final de la nota: repetición a propósito"""
import json, os, re, subprocess, sys, unicodedata
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
PLAN = {
 # ---------- INTRO
 "intro_0": [("", "rIzaGBFA0o8", 3, 7.4), ("con una sonrisa", "rIzaGBFA0o8", 21.2, 29), ("Detrás del mostrador", "rIzaGBFA0o8", 128, 131.6), ("Y adentro", "hHfu5ZPvMBI", 116.2, 119.4)],
 "intro_1": [("", "rIzaGBFA0o8", 29.5, 36), ("Mil chapas", "Y-3w3D_Os-c", 136.6, 141), ("Y quinientas", "rIzaGBFA0o8", 39.8, 49)],
 "intro_2": [("", "rIzaGBFA0o8", 53.8, 62), ("El número uno", "RaJ9RI1xDDU", .5, 5), ("Esto es Radio Yermo", "yermo_fo3_1", 5.3, 9), ("y estos son", "qwi6Bv6WhIg", 4, 10, 1.4), ("", "4Ep2kJHSuYk", 43.5, 50, 1.4), ("", "JeasQhmirn0", 262, 268, 1.4), ("", "TT9DmP4IZUA", 308.3, 314)],
 # ---------- 15 · Jeannie May Crawford (T1)
 "p15_0": [("", "Y-3w3D_Os-c", 30, 40)],
 "p15_1": [("", "hHfu5ZPvMBI", 10, 17.5), ("Cuida a los huéspedes", "rIzaGBFA0o8", 83.5, 108), ("Menos de Carla", "hHfu5ZPvMBI", 44, 55), ("el francotirador", "hHfu5ZPvMBI", 57, 61.5), ("Dice que era", "rIzaGBFA0o8", 111.5, 124)],
 "p15_2": [("", "Y-3w3D_Os-c", 171.5, 182), ("y se llevan solo", "Y-3w3D_Os-c", 227, 232.5), ("Boone sabe que", "hHfu5ZPvMBI", 71, 83)],
 "p15_3": [("", "hHfu5ZPvMBI", 119.4, 121.9), ("Hasta trae", "rIzaGBFA0o8", 140.3, 155), ("a la señora", "Y-3w3D_Os-c", 78.5, 92)],
 "p15_4": [("", "rIzaGBFA0o8", 160, 183), ("De noche la invitas", "hHfu5ZPvMBI", 144, 147.6), ("enfrente del dinosaurio", "hHfu5ZPvMBI", 155, 159.4), ("dinosaurio Te pones", "Y-3w3D_Os-c", 349, 374), ("desde la boca", "hHfu5ZPvMBI", 160.4, 163), ("hace el resto", "hHfu5ZPvMBI", 166.5, 170.5)],
 "p15_5": [("", "rIzaGBFA0o8", 195.5, 214)],
 # ---------- 14 · Alice McLafferty (T2)
 "p14_0": [("", "B00dy2uy_a8", 6.5, 13)],
 "p14_1": [("", "B00dy2uy_a8", 13.5, 19), ("la compañía de comercio", "B00dy2uy_a8", 121.2, 122.95), ("más grande de", "B00dy2uy_a8", 148, 151.5), ("Y tiene un método", "B00dy2uy_a8", 151.5, 157.5)],
 "p14_2": [("", "B00dy2uy_a8", 69.3, 80), ("Luego la de Durable", "nv_mojave_e3_3", 19, 40), ("de los hombres", "nv_mojave_e3_2", 34.5, 41)],
 "p14_3": [("", "epOrYksZ8ao", 210.3, 216.4), ("ellos queman", "B00dy2uy_a8", 125.4, 133)],
 "p14_4": [("", "B00dy2uy_a8", 166, 172), ("para que le compres", "7uTKeK0XnRc", 55.4, 60.8), ("Y Cass pregunta", "7uTKeK0XnRc", 76, 92)],
 "p14_5": [("", "nv_divide_1", 12.2, 16.8), ("junto a ED-E", "xCjOuDI03jE", 30, 44), ("Luis si te ofrecen", "nv_divide_1", 17, 23.4), ("pregunta quién", "nv_mojave_e3_2", 4, 18)],
 "p14_6": [("", "B00dy2uy_a8", 19, 27)],
 # ---------- 13 · Curtis (T3)
 "p13_0": [("", "d10gMWTwGI4", 72.8, 93)],
 "p13_1": [("", "VqqgtQR6AtU", 62.1, 68.3), ("hay un espía", "VqqgtQR6AtU", 70, 76.4), ("Así que el coronel", "VqqgtQR6AtU", 81.5, 90)],
 "p13_2": [("", "VqqgtQR6AtU", 92, 111), ("y te manda", "VqqgtQR6AtU", 135.5, 164)],
 "p13_3": [("", "d10gMWTwGI4", 174.5, 192), ("y prende la radio", "d10gMWTwGI4", 194, 198), ("Entras a oscuras", "d10gMWTwGI4", 202.4, 206.2), ("Es él", "d10gMWTwGI4", 229, 238.5)],
 "p13_4": [("", "VqqgtQR6AtU", 334.4, 338.2), ("que lleva soldados", "d10gMWTwGI4", 278.2, 284.6), ("con piezas de bomba", "VqqgtQR6AtU", 386, 420), ("Muerto", "VqqgtQR6AtU", 402, 420)],
 "p13_5": [("", "VqqgtQR6AtU", 114.5, 132)],
 # ---------- 12 · Nero (T4)
 "p12_0": [("", "dUb9tpcOWrA", 27.3, 33.2)],
 "p12_1": [("", "nv_strip_e3_1", 5, 13), ("La otra mitad", "dUb9tpcOWrA", 61.2, 66.6), ("en el casino Gomorra", "dUb9tpcOWrA", 68, 71.8)],
 "p12_2": [("", "dUb9tpcOWrA", 102.3, 108), ("y César lleva", "utsJ5YYIiKI", 52.5, 62), ("El trato", "nv_strip_e3_2", 6, 16), ("él mata a la gente", "nv_strip_e3_1", 14, 30)],
 "p12_3": [("", "utsJ5YYIiKI", 141, 148), ("no necesitan que", "dUb9tpcOWrA", 538, 552), ("La solución fue", "utsJ5YYIiKI", 213, 220), ("Y el cloro salió", "cpIFjRJU73g", 307, 311.6)],
 "p12_4": [("", "1hVLOzic9Vo", 7.8, 10), ("con una mentira", "1hVLOzic9Vo", 12.85, 14.3), ("Dile a Big Sal", "cpIFjRJU73g", 337, 353), ("Big Sal no pide", "1hVLOzic9Vo", 84, 95)],
 "p12_5": [("", "utsJ5YYIiKI", 478, 484.5)],
 # ---------- 11 · Lanius (T5)
 "p11_0": [("", "qwi6Bv6WhIg", 0, 4)],
 "p11_1": [("", "nv_presa_1", 17.3, 30), ("Una máscara de hierro", "qwi6Bv6WhIg", 14.3, 18), ("y una espada", "qwi6Bv6WhIg", 64, 71)],
 "p11_2": [("", "qwi6Bv6WhIg", 18, 30), ("Cuando la Legión", "EjZ6JZh0cAw", 2, 11.6), ("Lanius se enfureció", "EjZ6JZh0cAw", 74, 92)],
 "p11_3": [("", "qwi6Bv6WhIg", 30, 44), ("Lanius aceptó", "EjZ6JZh0cAw", 110, 125), ("ejecutar él mismo", "EjZ6JZh0cAw", 281.2, 286.8), ("que quedaban de su", "qwi6Bv6WhIg", 44, 56)],
 "p11_4": [("", "qwi6Bv6WhIg", 50, 63), ("Y los golpes", "EjZ6JZh0cAw", 131, 143)],
 "p11_5": [("", "EjZ6JZh0cAw", 54, 58.7), ("Al final de New", "qwi6Bv6WhIg", 80, 95), ("pero no mantener", "EjZ6JZh0cAw", 160.2, 166), ("El Monstruo del Este", "qwi6Bv6WhIg", 100, 115)],
 "p11_6": [("", "EjZ6JZh0cAw", 165.6, 175)],
 # ---------- 10 · Eden
 "p10_0": [("", "s29GiGj3P48", 4, 13)],
 "p10_1": [("", "yermo_fo3_2", 24, 33), ("Habla de su infancia", "f7epxfdkvPk", 20, 40)],
 "p10_2": [("", "OAru_uY8noo", 240, 246), ("no hay nadie", "OAru_uY8noo", 248.5, 253), ("El presidente es", "s29GiGj3P48", 15.5, 22), ("No tuvo infancia", "f7epxfdkvPk", 44, 60), ("Se inventó", "s29GiGj3P48", 43, 54)],
 "p10_3": [("", "f7epxfdkvPk", 90, 110), ("echar un frasco", "f7epxfdkvPk", 508, 511.6), ("que construyó tu padre", "s29GiGj3P48", 55, 67), ("El virus elimina", "s29GiGj3P48", 85, 93), ("En el Yermo", "yermo_fo3_1", 9, 17.9)],
 "p10_4": [("", "metro_viaje_1", 4, 11), ("si el protagonista", "metro_viaje_1", 12, 17.4), ("Pues si la computadora", "f7epxfdkvPk", 200, 230), ("Pero que no toque", "yermo_fo3_2", 6, 15)],
 "p10_5": [("", "f7epxfdkvPk", 300, 330), ("Le haces ver", "s29GiGj3P48", 22, 37), ("y el presidente se", "s29GiGj3P48", 126.8, 131.6), ("Con toda la base", "s29GiGj3P48", 131.6, 135)],
 "p10_6": [("", "s29GiGj3P48", 135.3, 141), ("porque alguien", "f7epxfdkvPk", 400, 430)],
 # ---------- 9 · Tobar
 "p9_0": [("", "mk1HQNvYG5c", 86, 100)],
 "p9_1": [("", "mk1HQNvYG5c", 1, 12), ("Es simpático", "RmlBL6xd438", 682, 698)],
 "p9_2": [("", "X4d9Z6Xm0m0", 189.5, 197), ("a respirar una", "X4d9Z6Xm0m0", 25, 28), ("Ves cosas que", "X4d9Z6Xm0m0", 312.6, 315.4), ("Y cuando despiertas", "X4d9Z6Xm0m0", 566, 573), ("tienes una cicatriz", "X4d9Z6Xm0m0", 583, 592)],
 "p9_3": [("", "X4d9Z6Xm0m0", 575, 579), ("Pero no fue", "X4d9Z6Xm0m0", 197, 203.8), ("Fue Tobar", "mk1HQNvYG5c", 90, 100), ("Mientras alucinabas", "X4d9Z6Xm0m0", 474, 477.6), ("te abrió el cráneo", "RmlBL6xd438", 662.5, 665.4), ("y te quitó", "9fhwbWyPd0o", 249.6, 253.6)],
 "p9_4": [("", "RmlBL6xd438", 653, 656.4), ("Es el trato con", "RmlBL6xd438", 700, 716), ("y a cambio", "X4d9Z6Xm0m0", 33, 41), ("Los pedazos", "RmlBL6xd438", 755.6, 767), ("Los llama trofeos", "mk1HQNvYG5c", 120, 124.6)],
 "p9_5": [("", "yermo_fo3_3", 8, 17), ("no cae de un", "s29GiGj3P48", 145.8, 152.4), ("Georgie es alienígena", "AgzFESlmEDY", 27.6, 33), ("Cae de un platillo Tú", "AgzFESlmEDY", 63.5, 68), ("Tú ya te subiste", "mk1HQNvYG5c", 14, 33)],
 "p9_6": [("", "RmlBL6xd438", 778.6, 800), ("pero no me acuerdo", "mk1HQNvYG5c", 94, 100)],
 # ---------- 8 · Theodore Collins
 "p8_0": [("", "Cs7F9iJLTcg", 114, 134)],
 "p8_1": [("", "Cs7F9iJLTcg", 29, 60), ("y vende carne", "Cs7F9iJLTcg", 293, 303), ("La gente se enferma", "Cs7F9iJLTcg", 38, 60), ("Él les echa la culpa", "Cs7F9iJLTcg", 139, 150)],
 "p8_2": [("", "Cs7F9iJLTcg", 216.3, 224), ("Y te da un", "Cs7F9iJLTcg", 152, 174), ("al sótano no", "TRpipZWeOrI", 1.5, 4.3), ("no bajes", "TRpipZWeOrI", 9.8, 12)],
 "p8_3": [("", "TRpipZWeOrI", 12, 17.4), ("El elevador", "TRpipZWeOrI", 54.2, 58.6), ("y ahí está", "Cs7F9iJLTcg", 238.6, 245.6), ("y la completó", "Cs7F9iJLTcg", 305, 320), ("Y luego con", "Cs7F9iJLTcg", 409, 423)],
 "p8_4": [("", "TRpipZWeOrI", 65, 73), ("Te ofrece una", "TRpipZWeOrI", 85.5, 91.6), ("el dinero llega", "Cs7F9iJLTcg", 160, 174), ("y la gente sigue", "Cs7F9iJLTcg", 844.6, 856)],
 "p8_5": [("", "lago_fo4_1", 2.6, 14.5), ("con Albóndiga", "-EUgb1u81nQ", 542.6, 545.9), ("no lo acerques", "Cs7F9iJLTcg", 226.3, 230)],
 "p8_6": [("", "Cs7F9iJLTcg", 122, 134), ("No decía de quién", "Cs7F9iJLTcg", 327.8, 333)],
 # ---------- 7 · Myron
 "p7_0": [("", "JeasQhmirn0", 5, 20)],
 "p7_1": [("", "euoHJqgEGjM", 9, 13.8), ("el pelo grasoso", "ouYsDgA8vKo", 12, 60), ("y se cree el", "JeasQhmirn0", 24, 60)],
 "p7_2": [("", "77R5p2jOKkU", 826, 831.5), ("quería una droga", "MP_0xf2nJ5Q@0-600", 241.6, 244.6), ("para enganchar a", "77R5p2jOKkU", 1012, 1018), ("y hacerlos trabajar", "JeasQhmirn0", 40, 90), ("Myron les inventó", "ouYsDgA8vKo", 30, 60), ("Sale de los vapores", "JeasQhmirn0", 100, 150)],
 "p7_3": [("", "ouYsDgA8vKo", 72, 110), ("y contesta como", "JeasQhmirn0", 200, 235), ("unos cien esclavos", "JeasQhmirn0", 240, 246)],
 "p7_4": [("", "ouYsDgA8vKo", 90, 130), ("Un adicto al Jet", "77R5p2jOKkU", 935.5, 943), ("menos de un año", "ouYsDgA8vKo", 160, 166), ("Y nadie recordó", "77R5p2jOKkU", 943.2, 948)],
 "p7_5": [("", "ouYsDgA8vKo", 166, 172), ("Años después hizo", "JeasQhmirn0", 120, 150), ("Boone", "hHfu5ZPvMBI", 203, 226)],
 "p7_6": [("", "JeasQhmirn0", 180, 199), ("Y lo mató un", "JeasQhmirn0", 250, 261)],
 # ---------- 6 · Clint
 "p6_0": [("", "TZmVzpePdyc", 8.8, 12.3)],
 "p6_1": [("", "TZmVzpePdyc", 147, 151), ("y se fue con", "TZmVzpePdyc", 104.5, 112)],
 "p6_2": [("", "lF5Ul7fQN2s", 8.8, 12), ("y solo llegó el", "lF5Ul7fQN2s", 145, 155), ("La noche antes", "lF5Ul7fQN2s", 207.3, 209.6), ("Clint se presentó", "TZmVzpePdyc", 169.5, 173), ("Hollis creyó que", "lF5Ul7fQN2s", 599.5, 607), ("Venía a pedirle", "TZmVzpePdyc", 152.5, 160)],
 "p6_3": [("", "lF5Ul7fQN2s", 154, 163), ("Entonces Clint tiró", "TZmVzpePdyc", 133.5, 140), ("lo usó de rampa", "TZmVzpePdyc", 114, 125), ("y sus hombres", "lF5Ul7fQN2s", 99, 104.6), ("El pueblo cayó", "lF5Ul7fQN2s", 330, 340)],
 "p6_4": [("", "TZmVzpePdyc", 173, 179.4), ("para que sus", "lF5Ul7fQN2s", 403, 407.4)],
 "p6_5": [("", "TZmVzpePdyc", 25, 45), ("Cuando encuentras a", "WlxO7u3QBG0", 3.2, 10.2), ("esos son los", "WlxO7u3QBG0", 183.5, 196), ("Cinco", "WlxO7u3QBG0", 129, 150)],
 "p6_6": [("", "WlxO7u3QBG0", 74.5, 90), ("no te burles", "WlxO7u3QBG0", 204.5, 215), ("Él sabe lo", "WlxO7u3QBG0", 248.5, 259)],
 # ---------- pausa de suscripción
 "subs_0": [("", "threedog_1", 29, 42), ("Sander dice que", "megaton_bomba_3", 5, 9.2), ("explotar Megatón", "megaton_explosion_1", 5.2, 9), ("Sander felicidades", "megaton_explosion_1", 9, 13), ("Eres el número", "threedog_1", 33.5, 42)],
 "subs_1": [("", "megaton_explosion_1", 17, 23.5), ("Aquí nadie te", "threedog_1", 37, 42)],
 # ---------- 5 · Crocker
 "p5_0": [("", "ZTPZT3ocgK0", 298.5, 304)],
 "p5_1": [("", "diamond_puerta_2", .3, 6.4), ("quería una cara", "TT9DmP4IZUA", 33.4, 36.4), ("Pagó la cirugía", "ZTPZT3ocgK0", 168.3, 177), ("le dieron su recibo", "TT9DmP4IZUA", 226.9, 228.4), ("y nadie volvió", "ZTPZT3ocgK0", 417.5, 423)],
 "p5_2": [("", "TT9DmP4IZUA", 316, 324), ("Con Jet", "JeasQhmirn0", 70, 95), ("Earl murió", "TT9DmP4IZUA", 344, 357)],
 "p5_3": [("", "ZTPZT3ocgK0", 143, 145.4), ("sigues la sangre", "TT9DmP4IZUA", 273.6, 276.4), ("el sótano de", "TT9DmP4IZUA", 279.4, 281.7), ("Ahí está el doctor", "TT9DmP4IZUA", 293, 301), ("Y lo está regañando", "ZTPZT3ocgK0", 305, 315)],
 "p5_4": [("", "diamond_mercado_2", 28, 33.5), ("Jeison mientras no", "TT9DmP4IZUA", 415.2, 421), ("ya eres mejor", "TT9DmP4IZUA", 325, 333)],
 "p5_5": [("", "TT9DmP4IZUA", 38.6, 41.7), ("En eso", "ZTPZT3ocgK0", 309, 315)],
 # ---------- 4 · Eddie Winter
 "p4_0": [("", "4Ep2kJHSuYk", 26.5, 37)],
 "p4_1": [("", "4Ep2kJHSuYk", 52.5, 65), ("Cuando la policía", "e1YZ6UHR6Zg", 287, 291.8), ("a cambio de que", "4Ep2kJHSuYk", 45.5, 50.2), ("Y quedó libre", "4Ep2kJHSuYk", 30, 37)],
 "p4_2": [("", "e1YZ6UHR6Zg", 44, 56), ("alguien mató a", "e1YZ6UHR6Zg", 56, 69)],
 "p4_3": [("", "4Ep2kJHSuYk", 67.3, 78), ("Pagó un experimento", "e1YZ6UHR6Zg", 511, 517), ("se convirtió en", "e1YZ6UHR6Zg", 519, 532), ("y se encerró", "e1YZ6UHR6Zg", 427, 445), ("Más de doscientos", "e1YZ6UHR6Zg", 541, 555)],
 "p4_4": [("", "e1YZ6UHR6Zg", 103.5, 112.5), ("dentro de un", "e1YZ6UHR6Zg", 150, 170), ("El Nick que tú", "e1YZ6UHR6Zg", 818.5, 827)],
 "p4_5": [("", "e1YZ6UHR6Zg", 446, 449), ("descifran la clave", "e1YZ6UHR6Zg", 486, 491), ("y abren la puerta", "e1YZ6UHR6Zg", 494.6, 497), ("Del otro lado", "e1YZ6UHR6Zg", 498.6, 501), ("dos siglos a que", "e1YZ6UHR6Zg", 545, 555)],
 "p4_6": [("", "4Ep2kJHSuYk", 73, 78)],
 # ---------- 3 · Richardson
 "p3_0": [("", "xd5pAsB6d2M", 4, 20)],
 "p3_1": [("", "MwsQ0rp31oA", 5, 20), ("en una plataforma", "aLGPsDAhQXA", 8, 40), ("Te acuerdas del frasco", "f7epxfdkvPk", 440, 480), ("La idea original", "xd5pAsB6d2M", 40, 60)],
 "p3_2": [("", "aLGPsDAhQXA", 46, 60), ("y lo convirtió en", "aLGPsDAhQXA", 137.8, 150), ("El plan es soltarlo", "MwsQ0rp31oA", 40, 60), ("Solo se salvan", "aLGPsDAhQXA", 160, 170)],
 "p3_3": [("", "aLGPsDAhQXA", 172, 200), ("Y te lo explica", "aLGPsDAhQXA", 129, 133.6), ("muy tranquilo", "xd5pAsB6d2M", 100, 115), ("Para él tú", "MwsQ0rp31oA", 80, 100)],
 "p3_4": [("", "aLGPsDAhQXA", 52.5, 60), ("Tú lo convences", "aLGPsDAhQXA", 142, 150), ("Entonces recita un", "xd5pAsB6d2M", 200, 220), ("vacuna a los", "aLGPsDAhQXA", 112, 123), ("y suelta el veneno", "aLGPsDAhQXA", 186.8, 204)],
 "p3_5": [("", "OAru_uY8noo", 176, 205), ("Francisco un consejo", "s29GiGj3P48", 96, 101.5), ("Aguanta la", "OAru_uY8noo", 365.6, 367.8)],
 "p3_6": [("", "MwsQ0rp31oA", 200, 220), ("Nada más se", "aLGPsDAhQXA", 213.5, 226)],
 # ---------- 2 · Kellogg
 "p2_0": [("", "V_CoZ8IzKpI", 4, 11)],
 "p2_1": [("", "HMXdux5jRo8", 884, 887.5), ("mató a tu pareja", "HMXdux5jRo8", 894, 898), ("y se llevó a", "HMXdux5jRo8", 905.5, 909.6), ("Pero hay un pueblo", "3n9sdaGZHIo", .5, 18)],
 "p2_2": [("", "3n9sdaGZHIo", 191.5, 206), ("Jacqueline", "3n9sdaGZHIo", 63, 74), ("con datos de un", "3n9sdaGZHIo", 319.3, 326), ("Se los ofreció", "3n9sdaGZHIo", 26, 30.2), ("El comerciante era", "3n9sdaGZHIo", 119, 137)],
 "p2_3": [("", "V_CoZ8IzKpI", 21, 35), ("Y dijo el nombre", "V_CoZ8IzKpI", 48, 58), ("No tuvo que", "qB07u4zJ5BU", 38, 58)],
 "p2_4": [("", "3n9sdaGZHIo", 291.5, 304), ("y no a ellos", "3n9sdaGZHIo", 459, 473), ("El correo del", "3n9sdaGZHIo", 475, 486), ("Lo usaron para", "3n9sdaGZHIo", 84, 94)],
 "p2_5": [("", "3n9sdaGZHIo", 366.5, 376), ("Y cuando por fin", "3n9sdaGZHIo", 407, 420), ("corrió a buscarlos", "3n9sdaGZHIo", 500, 520), ("Los sintéticos", "V_CoZ8IzKpI", 105.3, 112.2), ("No dejaron a", "3n9sdaGZHIo", 592, 630), ("Ella sigue ahí", "3n9sdaGZHIo", 549, 566)],
 "p2_6": [("", "HMXdux5jRo8", 464.5, 472), ("Sabía perfectamente", "qB07u4zJ5BU", 70, 95)],
 # ---------- 1 · El Maestro
 "p1_0": [("", "6-UUTGamYp8", 20, 60)],
 "p1_1": [("", "QTQ2BwChL4w", 9, 11), ("Debajo de una", "QTQ2BwChL4w", 881.3, 890), ("Se llamaba Richard", "RaJ9RI1xDDU", 5.2, 10.8), ("Cayó en una cuba", "6-UUTGamYp8", 60, 90), ("y salió convertido", "RaJ9RI1xDDU", 20, 60), ("en máquina", "6-UUTGamYp8", 70, 100)],
 "p1_2": [("", "RaJ9RI1xDDU", 40, 60), ("La humanidad se", "QTQ2BwChL4w", 15.5, 34), ("Su solución se", "6-UUTGamYp8", 100, 130), ("una sola raza", "RaJ9RI1xDDU", 70, 100), ("El que no quisiera", "QTQ2BwChL4w", 63, 78), ("El que se resistiera", "6-UUTGamYp8", 130, 160)],
 "p1_3": [("", "RaJ9RI1xDDU", 110, 130), ("O puedes enseñarle", "6-UUTGamYp8", 150, 170), ("Su raza perfecta", "RaJ9RI1xDDU", 140, 160)],
 "p1_4": [("", "6-UUTGamYp8", 172, 185), ("Entonces le dices", "RaJ9RI1xDDU", 165, 180), ("Oye lo que", "6-UUTGamYp8", 192, 222, 6.2), ("", "6-UUTGamYp8", 198.3, 222, 6.4), ("", "6-UUTGamYp8", 205, 222)],
 "p1b_0": [("", "6-UUTGamYp8", 240, 300), ("Váyanse mientras", "6-UUTGamYp8", 260, 300), ("Y enciende la bomba", "x3xLocKhi9w", 9.9, 14.1)],
 "p1b_1": [("", "qB07u4zJ5BU", 80, 95), ("Y el peor de", "6-UUTGamYp8", 320, 420)],
 # ---------- cierre
 "cierre_0": [("", "rIzaGBFA0o8", 238, 248), ("Sebaz escribió que", "yermo_fo3_3", 24.5, 32), ("Sebaz hoy te", "threedog_1", 26, 29.5), ("con quince monstruos", "qwi6Bv6WhIg", 126, 140)],
 "cierre_1": [("", "MwsQ0rp31oA", 120, 200), ("pásate por Crónicas", "nv_mojave_e3_3", 1, 18)],
 "cierre_2": [("", "yermo_fo3_2", 15.5, 24), ("Y si una viejita", "rIzaGBFA0o8", 254.5, 273)],
}
CONT = set()   # archivos que se repiten a propósito
prov = "--prov" in sys.argv
TL = json.load(open("atlas/_tl_prov.json" if prov else "timeline.json", encoding="utf-8"))
ATL = list(json.load(open("atlas/tomas/_lista.json", encoding="utf-8")).values()) if os.path.exists("atlas/tomas/_lista.json") and "todo" not in sys.argv else []   # «todo» = valida y enseña también lo que tapan las tomas 3D
VEN = [v for t in json.load(open("atlas/tomas/_ventanas.json", encoding="utf-8")).values() for v in t] if os.path.exists("atlas/tomas/_ventanas.json") else []   # ratos en que el clip SÍ se ve dentro de una toma


def nz(s):
    s = unicodedata.normalize("NFD", s.lower()); return re.sub(r"[^a-z0-9 ]+", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


NOM = lambda n: n if os.path.exists(f"bodega/{n}.mp4") else "ia_" + n   # YouTube va con su id; archive.org con ia_
pista, malas = [], []
fr = [(f"{e['id']}_{i}", f) for e in TL["escenas"] for i, f in enumerate(e["frases"])]
for n, (k, f) in enumerate(fr):
    a = 0.0 if n == 0 else pista_fin
    fin = fr[n + 1][1]["t0"] - .12 if n + 1 < len(fr) else TL.get("total") or f["t1"] + 1.2
    W = [(nz(w["w"]), w["s"]) for w in f["words"]]; W = [w for w in W if w[0]]
    ts = []
    for j, p in enumerate(PLAN[k]):
        if j == 0: ts.append(a); continue
        prev = PLAN[k][j - 1]
        if p[0] == "": ts.append(ts[-1] + prev[4]); continue
        q = nz(p[0]).split(); t = next((W[i][1] for i in range(len(W)) if [w[0] for w in W[i:i + len(q)]] == q), None)
        if t is None: malas.append(f"{k}: no encuentro «{p[0]}»"); t = ts[-1] + 2
        ts.append(t - .1)
    for j, p in enumerate(PLAN[k]):
        b = ts[j + 1] if j + 1 < len(ts) else fin
        pista.append((ts[j], b, NOM(p[1]), p[2], p[3], k))
    pista_fin = fin
tapado = lambda a, b: any(x - .05 <= a and b <= y + .05 for x, y in ATL) and not any(a < v[1] and b > v[0] for v in VEN)
vis = [s for s in pista if not tapado(s[0], s[1])]
for a, b, f, s, e, k in vis:
    if not os.path.exists(f"bodega/{f}.mp4"): malas.append(f"{k}: falta {f}")
    if s + b - a > e + .15: malas.append(f"{k}: {f} se pasa: {s}+{b - a:.1f}={s + b - a:.1f} > {e}")
    if b - a > 8.5: malas.append(f"{k}: plano largo {b - a:.1f} s ({f})")
    if b - a < 1.0: malas.append(f"{k}: plano de {b - a:.1f} s ({f})")
for i, x in enumerate(vis):
    for y in vis[i + 1:]:
        if x[2] == y[2] and x[2].removeprefix('ia_') not in CONT:
            o = min(x[3] + x[1] - x[0], y[3] + y[1] - y[0]) - max(x[3], y[3])
            if o > .6: malas.append(f"repetido {o:.1f} s de {x[2]}: {x[5]} y {y[5]}")
print(f"{len(pista)} planos, {len(vis)} a la vista · {len(malas)} avisos"); print("\n".join(malas))
if "hoja" in sys.argv:
    from PIL import Image, ImageDraw, ImageFont
    from concurrent.futures import ThreadPoolExecutor
    from _cortar import FIL
    fo = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 15)
    def cu(s):
        a, b, f, i, e, k = s; o = []
        for q in (.12, .5, .88):
            p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{i + (b - a) * q:.2f}", "-i", f"bodega/{f}.mp4", "-frames:v", "1", "-vf", FIL(f, i) + ",scale=304:171", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            o.append(Image.frombytes("RGB", (304, 171), p) if len(p) == 304 * 171 * 3 else Image.new("RGB", (304, 171), "red"))
        return o
    with ThreadPoolExecutor(3) as ex: CU = list(ex.map(cu, vis))
    tx = dict((k, f["texto"]) for k, f in fr)
    for n in range(0, len(vis), 20):
        H = Image.new("RGB", (1836, 10 * 193)); d = ImageDraw.Draw(H)
        for j, (s, o) in enumerate(zip(vis[n:n + 20], CU[n:n + 20])):
            x, y = (j % 2) * 920, (j // 2) * 193
            anc = next((p[0] for p in PLAN[s[5]] if NOM(p[1]) == s[2] and p[2] == s[3]), "")
            d.text((x + 2, y + 2), f"{s[5]} {s[2].removeprefix('ia_')}@{s[3]} {s[1] - s[0]:.1f}s · {anc or tx[s[5]][:60]}", font=fo, fill="yellow")
            for c, im in enumerate(o): H.paste(im, (x + c * 305, y + 21))
        H.save(f"previews/plan_{n // 20 + 1}.jpg", quality=84); print("plan", n // 20 + 1)
if not prov:
    BE = json.load(open("beats.json", encoding="utf-8")); C = {}
    for b in BE:
        t1 = b["t1"] + (.4 if b is not BE[-1] else 0); tr = []
        for a, z, f, s, e, k in pista:
            x, y = max(a, b["t0"]), min(z, t1)
            if y - x > .04: tr.append([f, round(s + x - a, 2), round(y - x, 2)])
        C[int(b["id"][-3:])] = tr
    json.dump(C, open("cortes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0); print("cortes.json:", len(C), "beats")
