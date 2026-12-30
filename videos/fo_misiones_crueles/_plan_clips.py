# -*- coding: utf-8 -*-
"""Plan de clips POR FRASE (no por beat): cada plano entra en la palabra que lo nombra. Escribe cortes.json para _cortar.py.
  python _plan_clips.py            valida y escribe cortes.json (necesita timeline.json y beats.json)
  python _tl_prov.py && python _plan_clips.py --prov [todo] [hoja]     solo valida con los tiempos provisionales de los wav
PLAN[frase] = [(ancla o "", id de YouTube o archivo del banco sin ia_, segundo, fin útil[, duración si el SIGUIENTE no lleva ancla]), …]   · «=» al final de la nota: repetición a propósito"""
import glob, json, os, re, subprocess, sys, unicodedata
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
PLAN = {
 # ---- intro (ventana de la toma 3D)
 "intro_0": [("", "9XS8UvhSm3M", 32.0, 34.5), ("una anciana", "fbyr7SQrhUs", 162.5, 170), ("toma rey", "fbyr7SQrhUs", 222.5, 228.5), ("y rey viene", "fbyr7SQrhUs", 152.9, 157)],
 # ---- p15 Vuela conmigo
 "p15_0": [("", "xHpCCOxdy3Q", 40.0, 49)],
 "p15_1": [("", "AU5VC3ASVTk", 308.4, 312), ("una secta", "AU5VC3ASVTk", 60.0, 90), ("el mecánico", "9XS8UvhSm3M", 40.5, 46), ("a ti te dice", "Ww57Y7i_kDw@330-560", 22.0, 34), ("porque él", "9XS8UvhSm3M", 2.2, 9)],
 "p15_2": [("", "9XS8UvhSm3M", 50.0, 54)],
 "p15_3": [("", "lOpbwztgdak@1870-2060", 160.5, 164), ("se le empezó", "9XS8UvhSm3M", 53.7, 58.4), ("un compañero", "S9mR0rXQYHY", 166.0, 175), ("no hizo caso", "Ww57Y7i_kDw@330-560", 25.6, 28)],
 "p15_4": [("", "AU5VC3ASVTk", 100.0, 120), ("lo necesitan", "AU5VC3ASVTk", 124.0, 143), ("y el día", "bu_eGWtls1I", 50.0, 72), ("con un premio", "Ww57Y7i_kDw@1765-1890", 18.0, 40)],
 "p15_5": [("", "Rx31aSbj2_E", 98.5, 104), ("luego puedes", "Rx31aSbj2_E", 15.5, 24), ("la cueva", "daW4y-Lb4jI", 13.7, 17), ("gastón aun", "9XS8UvhSm3M", 23.0, 27.3)],
 "p15_6": [("", "AU5VC3ASVTk", 130.0, 142), ("para enterarse", "9XS8UvhSm3M", 45.0, 50)],
 # ---- p14 Blues Hard Luck
 "p14_0": [("", "V2Jz7maT5n8", 385.1, 388.6)],
 "p14_1": [("", "lOpbwztgdak@36-200", 147.4, 151.5), ("y abajo", "lOpbwztgdak@1870-2060", 0.3, 4)],
 "p14_2": [("", "lOpbwztgdak@36-200", 13.5, 26), ("porque se les", "lOpbwztgdak@36-200", 34.5, 41), ("sigues el rastro", "lOpbwztgdak@36-200", 88.0, 100), ("hasta ese", "V2Jz7maT5n8", 98.0, 104), ("adentro", "V2Jz7maT5n8", 388.1, 392.5)],
 "p14_3": [("", "lOpbwztgdak@1870-2060", 5.0, 12), ("mi familia", "lOpbwztgdak@1870-2060", 72.0, 78), ("detrás de esas", "lOpbwztgdak@1870-2060", 155.3, 159.5)],
 "p14_4": [("", "lOpbwztgdak@1870-2060", 116.5, 124), ("cierras los", "lOpbwztgdak@1870-2060", 139.0, 150), ("y se salva", "siLTU9WGHaQ", 36.5, 42), ("con la familia", "lOpbwztgdak@1870-2060", 178.2, 180.4), ("o les pasas", "lOpbwztgdak@1870-2060", 126.0, 135), ("y salen vivos", "S9mR0rXQYHY", 162.6, 175), ("y los campos", "0rp5DNroxCE", 168.0, 176)],
 "p14_5": [("", "siLTU9WGHaQ", 71.5, 79), ("y su líder", "siLTU9WGHaQ", 104.0, 130)],
 "p14_6": [("", "siLTU9WGHaQ", 43.0, 52)],
 # ---- p13 La del perro
 "p13_0": [("", "XvmyoU-KhCc", 485.2, 498)],
 "p13_1": [("", "XvmyoU-KhCc", 481.8, 485.2), ("el jefe", "XvmyoU-KhCc", 388.0, 402), ("le falla", "fbyr7SQrhUs", 373.6, 384), ("y el doctor", "fbyr7SQrhUs", 8.0, 20), ("otro cerebro", "fbyr7SQrhUs", 298.0, 306), ("de otro perro", "JdSXXBjkWw0@14-82", 16.4, 18.5)],
 "p13_3": [("", "JdSXXBjkWw0@14-82", 18.5, 30), ("pero ya está", "fbyr7SQrhUs", 174.0, 182), ("setecientas", "fbyr7SQrhUs", 182.5, 192)],
 "p13_4": [("", "fbyr7SQrhUs", 206.0, 221), ("le dices que", "JdSXXBjkWw0@14-82", 33.0, 44), ("que si de verdad", "JdSXXBjkWw0@14-82", 46.0, 53), ("y ella contesta", "JdSXXBjkWw0@14-82", 55.0, 60)],
 "p13_5": [("", "fbyr7SQrhUs", 386.0, 398), ("y el jefe", "JdSXXBjkWw0@355-480", 103.0, 111), ("le han puesto", "fbyr7SQrhUs", 488.0, 506)],
 "p13_6": [("", "JdSXXBjkWw0@14-82", 14.8, 18), ("y el dueño", "XvmyoU-KhCc", 418.0, 432), ("a uno de", "fbyr7SQrhUs", 512.0, 520)],
 # ---- p12 Pheeble Will
 "p12_0": [("", "OsfjbTeoI3E", 47.8, 54)],
 "p12_1": [("", "OsfjbTeoI3E", 73.6, 79), ("un magnate", "AjOLkS1uLAs", 360.0, 372), ("y vinieron", "OsfjbTeoI3E", 318.0, 332)],
 "p12_2": [("", "zXmCQ4GQ3AU", 344.0, 356), ("su hijo", "AjOLkS1uLAs", 384.0, 396), ("lo tienen", "KUU_RJEfpUI@415-812", 6.0, 18), ("y es para", "zXmCQ4GQ3AU", 138.0, 145)],
 "p12_3": [("", "OsfjbTeoI3E", 140.0, 156), ("uno pensaría", "OsfjbTeoI3E", 192.0, 200), ("walter le pone", "AjOLkS1uLAs", 442.0, 455), ("su vida", "AjOLkS1uLAs", 490.0, 502), ("en cualquier", "AjOLkS1uLAs", 526.0, 545)],
 "p12_4": [("", "AjOLkS1uLAs", 505.0, 511), ("quinientas", "KUU_RJEfpUI@415-812", 13.0, 17), ("mil por el", "zXmCQ4GQ3AU", 366.0, 380), ("y mil", "AjOLkS1uLAs", 646.0, 653)],
 "p12_5": [("", "KUU_RJEfpUI@415-812", 34.0, 42), ("dejas las", "KUU_RJEfpUI@415-812", 127.4, 130), ("y avisas", "KUU_RJEfpUI@415-812", 197.0, 218), ("heck muere", "KUU_RJEfpUI@415-812", 257.0, 273)],
 "p12_6": [("", "KUU_RJEfpUI@415-812", 356.0, 363)],
 # ---- p11 Un asunto de familia
 "p11_0": [("", "s2iATBrIXrA", 158.8, 162.5)],
 "p11_1": [("", "s2iATBrIXrA", 68.2, 72.2), ("se llama", "OracYMmSbMA@835-1200", 1.0, 6), ("su marido", "OracYMmSbMA@835-1200", 55.0, 64), ("y no hay", "OracYMmSbMA@835-1200", 66.0, 76), ("te pide que", "OracYMmSbMA@835-1200", 98.0, 107), ("que se pone", "OracYMmSbMA@835-1200", 126.0, 134)],
 "p11_2": [("", "OracYMmSbMA@835-1200", 138.0, 143), ("el marido", "OracYMmSbMA@835-1200", 154.0, 161), ("y te pide", "OracYMmSbMA@835-1200", 162.0, 167)],
 "p11_3": [("", "s2iATBrIXrA", 303.0, 312), ("le mientes", "OracYMmSbMA@835-1200", 305.0, 310), ("y si le mientes", "OracYMmSbMA@835-1200", 311.5, 317), ("ella sigue", "OracYMmSbMA@835-1200", 18.0, 30)],
 "p11_4": [("", "9Jo36FgCLzw", 201.0, 208), ("si le mentiste", "OracYMmSbMA@835-1200", 323.5, 338), ("si le dijiste", "9Jo36FgCLzw", 348.0, 356), ("y se vuelve", "9Jo36FgCLzw", 360.0, 369)],
 "p11_5": [("", "OracYMmSbMA@835-1200", 192.0, 206)],
 # ---- p10 Señales mezcladas
 "p10_0": [("", "v4ivApUwO_0@960-1135", 3.0, 8.5)],
 "p10_1": [("", "i0TVd1-Z8f4", 359.0, 370), ("seba aquí", "XAo7WNSobEo@940-1045", 9.0, 18), ("dando órdenes", "XAo7WNSobEo@940-1045", 20.0, 32)],
 "p10_2": [("", "XAo7WNSobEo@940-1045", 66.0, 68), ("a christine", "i0TVd1-Z8f4", 12.0, 26), ("ya no puede", "i0TVd1-Z8f4", 176.0, 186), ("contesta con", "i0TVd1-Z8f4", 319.0, 330)],
 "p10_3": [("", "i0TVd1-Z8f4", 1093.0, 1098.5), ("a un cuarto", "v4ivApUwO_0@960-1135", 143.5, 149), ("lleno de", "i0TVd1-Z8f4", 877.0, 884), ("ella se niega", "i0TVd1-Z8f4", 1113.0, 1117.5)],
 "p10_4": [("", "i0TVd1-Z8f4", 1080.5, 1085), ("le dices que", "i0TVd1-Z8f4", 1117.5, 1121.6), ("que pase ella", "i0TVd1-Z8f4", 1114.8, 1117.6), ("el juego te", "i0TVd1-Z8f4", 1121.4, 1130), ("y avanza", "i0TVd1-Z8f4", 1131.5, 1135.5)],
 "p10_5": [("", "v4ivApUwO_0@960-1135", 16.2, 19)],
 "p10_6": [("", "vNZFR68Fqjc@25-260", 5.0, 14), ("atrapada en", "vNZFR68Fqjc@25-260", 165.0, 175), ("apenas podía", "vNZFR68Fqjc@25-260", 175.0, 190)],
 "p10_7": [("", "i0TVd1-Z8f4", 1164.0, 1176), ("esta solo", "v4ivApUwO_0@960-1135", 149.5, 160)],
 # ---- p13_2 los tres donantes
 "p13_2": [("", "fbyr7SQrhUs", 22.0, 34), ("violetta", "RVaBme-HL5I", 14.0, 48), ("lupa", "a_7UuP_am2I@525-601", 3.0, 6.5), ("y rey", "09rc-uljBa8", 0.2, 2.8), ("la vieja", "zRJP8JxpQfk", 8.0, 14), ("a las dos", "ggAtzVqSb2s", 71.0, 74.3), ("al tercero", "fbyr7SQrhUs", 193.0, 204)],
 # ---- p9 Left My Heart
 "p9_0": [("", "qxuvaAjXstE", 229.0, 238)],
 "p9_1": [("", "qxuvaAjXstE", 74.0, 86), ("la legión se", "qxuvaAjXstE", 206.0, 213), ("y él salió", "qxuvaAjXstE", 104.0, 109.5), ("te pide que", "qxuvaAjXstE", 110.0, 118)],
 "p9_2": [("", "qxuvaAjXstE", 219.0, 228), ("en una jaula", "qxuvaAjXstE", 484.0, 490), ("con collares", "-418-k19pEs", 62.0, 68), ("el esclavista", "qxuvaAjXstE", 377.0, 384), ("dice que a", "qxuvaAjXstE", 397.0, 412)],
 "p9_3": [("", "qxuvaAjXstE", 453.0, 466), ("y le das", "qxuvaAjXstE", 251.0, 256.5), ("y se asusta", "hRjGZZ35Ht8@205-520", 34.5, 42), ("ese hombre", "hRjGZZ35Ht8@205-520", 26.0, 34.5)],
 "p9_4": [("", "-418-k19pEs", 37.0, 48)],
 "p9_5": [("", "qxuvaAjXstE", 536.0, 545), ("quiere saber", "qxuvaAjXstE", 552.0, 566), ("y si le dices", "qxuvaAjXstE", 946.0, 952.7), ("contesta que", "qxuvaAjXstE", 952.8, 956.4)],
 "p9_6": [("", "qxuvaAjXstE", 86.5, 92)],
 # ---- p8 Lazos de sangre (FO3)
 "p8_0": [("", "aPhY1_i4yJA@85-270", 120.0, 127)],
 "p8_1": [("", "aPhY1_i4yJA@85-270", 28.0, 35), ("y te da una", "aPhY1_i4yJA@85-270", 71.0, 75), ("viven en", "aPhY1_i4yJA@85-270", 128.0, 134), ("encima de", "aPhY1_i4yJA@85-270", 88.3, 94)],
 "p8_2": [("", "aPhY1_i4yJA@840-905", 15.0, 21.5), ("muertos en", "aPhY1_i4yJA@840-905", 22.6, 26), ("con mordidas", "aPhY1_i4yJA@840-905", 33.0, 45), ("falta el", "KqGrSO4fVXw@45-300", 60.0, 66), ("y todos", "aPhY1_i4yJA@85-270", 178.5, 184.5), ("y que vive", "iu1MeTSQcco@440-780", 89.0, 96)],
 "p8_3": [("", "iu1MeTSQcco@440-780", 97.0, 112), ("pues hoy", "iu1MeTSQcco@440-780", 124.0, 130), ("hay vampiros", "iu1MeTSQcco@440-780", 212.0, 222)],
 "p8_4": [("", "KqGrSO4fVXw@45-300", 2.0, 14), ("y nadie", "KqGrSO4fVXw@45-300", 46.0, 58), ("que no", "KqGrSO4fVXw@45-300", 82.0, 92), ("los vampiros", "iu1MeTSQcco@440-780", 298.0, 312)],
 "p8_5": [("", "KqGrSO4fVXw@485-535", 8.0, 18), ("le dijo que", "KqGrSO4fVXw@485-535", 32.0, 44), ("y luego se", "aPhY1_i4yJA@85-270", 38.0, 46)],
 "p8_6": [("", "KqGrSO4fVXw@45-300", 238.0, 250), ("nada más", "KqGrSO4fVXw@45-300", 6.0, 12)],
 # ---- p7 final de Fallout 1 (y el juicio, Fallout 2)
 "p7_0": [("", "DDc-b8lJ0yA", 83.0, 93)],
 "p7_1": [("", "trPm3z0IF48", 198.0, 212), ("y te mandan", "JFEJJjnLrS4", 8.0, 14), ("te mandan contra", "trPm3z0IF48", 512.0, 530), ("y acabas", "NEBOLr22b6Q", 19.95, 21.85), ("vuelves a", "trPm3z0IF48", 606.0, 620), ("y el supervisor", "DDc-b8lJ0yA", 5.5, 11), ("con la puerta", "JFEJJjnLrS4", 72.4, 75.1)],
 "p7_2": [("", "DDc-b8lJ0yA", 11.5, 28), ("los jóvenes", "DDc-b8lJ0yA", 32.0, 46), ("nos salvaste", "DDc-b8lJ0yA", 58.0, 80), ("te tienes que", "DDc-b8lJ0yA", 99.5, 106)],
 "p7_3": [("", "DDc-b8lJ0yA", 106.0, 122), ("y en fallout", "ZdNKtDKqr3g@1400-1424", 4.0, 20), ("lo juzgaron", "DDc-b8lJ0yA", 46.0, 57)],
 "p7_4": [("", "JFEJJjnLrS4", 60.5, 65.4)],
 # ---- p6 Chapita en un pajar (Nuka-World)
 "p6_0": [("", "SpcRZqyj1q0", 5.5, 14)],
 "p6_1": [("", "k8LSiUSh8OQ", 35.0, 40), ("sierra petrovita", "k8LSiUSh8OQ", 58.0, 63), ("es la fan", "k8LSiUSh8OQ", 108.0, 119), ("y quiere", "k8LSiUSh8OQ", 120.0, 129), ("hay que", "P3dQbj1AzF8@281-295", 4.4, 12), ("el premio", "k8LSiUSh8OQ", 130.0, 138)],
 "p6_2": [("", "SpcRZqyj1q0", 0.0, 5), ("y el inventor", "SpcRZqyj1q0", 14.0, 23), ("su cabeza", "SpcRZqyj1q0", 62.0, 70)],
 "p6_3": [("", "SpcRZqyj1q0", 76.0, 92), ("y el ejército", "SpcRZqyj1q0", 26.0, 34), ("el general", "SpcRZqyj1q0", 108.0, 124)],
 "p6_4": [("", "SpcRZqyj1q0", 135.6, 143), ("y te pide", "SpcRZqyj1q0", 152.0, 174), ("que apagues", "SpcRZqyj1q0", 198.0, 214), ("y ella", "SpcRZqyj1q0", 188.0, 197)],
 "p6_5": [("", "SpcRZqyj1q0", 233.0, 246), ("si no", "SpcRZqyj1q0", 278.0, 294), ("contestando", "SpcRZqyj1q0", 364.0, 398)],
 "p6_6": [("", "SpcRZqyj1q0", 342.0, 358), ("y hay otros", "SpcRZqyj1q0", 216.0, 229)],
 # ---- p5 Traición ciega
 "p5_0": [("", "HtL4fpKOQD4", 37.6, 44), ("alexo se", "HtL4fpKOQD4", 72.5, 83), ("el paladín danse", "9XGensO3O8M", 17.0, 34), ("aviso", "HtL4fpKOQD4", 111.2, 118)],
 "p5_1": [("", "HtL4fpKOQD4", 96.0, 103), ("del acero", "HtL4fpKOQD4", 5.4, 9), ("y te enseñó", "HtL4fpKOQD4", 129.0, 143), ("y un día", "K-TjO2bFBf4", 82.0, 100), ("te manda matarlo", "K-TjO2bFBf4", 120.0, 134)],
 "p5_2": [("", "9XGensO3O8M", 0.0, 5), ("y no se", "9XGensO3O8M", 5.0, 11), ("está de acuerdo", "9XGensO3O8M", 40.0, 47), ("soy un", "9XGensO3O8M", 52.0, 63), ("se lo enseñaron", "9XGensO3O8M", 66.0, 82)],
 "p5_3": [("", "9XGensO3O8M", 332.0, 340), ("o lo ejecutas", "9XGensO3O8M", 512.4, 518), ("con buena", "K-TjO2bFBf4", 726.0, 737), ("solo lo destierre", "K-TjO2bFBf4", 763.0, 775), ("y si la", "K-TjO2bFBf4", 777.0, 789)],
 "p5_4": [("", "9XGensO3O8M", 486.0, 500), ("te ascienden", "K-TjO2bFBf4", 886.0, 917), ("te dan el", "K-TjO2bFBf4", 922.0, 940), ("su cuarto", "EDJi_-mXuNU", 30.3, 34), ("y su servoarmadura", "HtL4fpKOQD4", 167.0, 174)],
 "p5_5": [("", "EDJi_-mXuNU", 62.9, 67.8)],
 # ---- p4 Mano de obra gratis (The Pitt)
 "p4_0": [("", "TAdvhH21Uvk", 1.0, 8)],
 "p4_1": [("", "8-WMFFExLuU", 838.0, 850), ("una ciudad", "d9TiGzQERwI", 436.0, 444), ("wernher", "EyIvylR3Nic", 47.0, 57), ("te pide", "8-WMFFExLuU", 726.0, 738), ("con ella", "TAdvhH21Uvk", 54.0, 68)],
 "p4_2": [("", "8-WMFFExLuU", 611.3, 618), ("peleas en", "TAdvhH21Uvk", 292.0, 298), ("llegas al", "d9TiGzQERwI", 475.4, 482), ("abres el", "d9TiGzQERwI", 850.0, 855.5), ("y hay una", "d9TiGzQERwI", 969.3, 973.6)],
 "p4_3": [("", "d9TiGzQERwI", 966.0, 969.2), ("la hija de", "d9TiGzQERwI", 687.0, 710), ("es inmune", "d9TiGzQERwI", 901.5, 932), ("wernher lo", "EyIvylR3Nic", 59.0, 68), ("porque te habrías", "EyIvylR3Nic", 82.0, 94)],
 "p4_4": [("", "3T8rNNs5Tn0", 9.0, 23), ("o te vas", "d9TiGzQERwI", 450.0, 460)],
 "p4_5": [("", "d9TiGzQERwI", 829.0, 831.6), ("ashur guarda", "zmaz0EWhpJc", 110.0, 128), ("está grabado", "zmaz0EWhpJc", 142.0, 164), ("dice que", "zmaz0EWhpJc", 176.0, 200)],
 "p4_6": [("", "JdXzzYSsmQ8", 44.0, 60), ("a buscar", "3T8rNNs5Tn0", 33.0, 43)],
 # ---- p3 Oasis
 "p3_0": [("", "sW2ce8ORFGI@460-560", 52.5, 58)],
 "p3_1": [("", "3Tf0Ld62844@340-362", 13.0, 21), ("hay un bosque", "sW2ce8ORFGI@460-560", 74.0, 79), ("la gente de", "sW2ce8ORFGI@460-560", 84.0, 97), ("un dios que", "3Tf0Ld62844@88-106", 0.5, 6), ("te dejan pasar", "sW2ce8ORFGI@460-560", 48.0, 52), ("y el dios", "3Tf0Ld62844@88-106", 7.0, 16.5)],
 "p3_2": [("", "sW2ce8ORFGI@880-1180", 20.0, 45), ("que echó raíces", "sW2ce8ORFGI@880-1180", 184.0, 206), ("y te pide", "sW2ce8ORFGI@880-1180", 158.0, 168)],
 "p3_3": [("", "sW2ce8ORFGI@460-560", 8.0, 21), ("pensaron que", "sW2ce8ORFGI@460-560", 88.5, 97), ("su sacerdote", "sW2ce8ORFGI@880-1180", 262.0, 279), ("buscándole", "sW2ce8ORFGI@460-560", 26.0, 34)],
 "p3_4": [("", "sW2ce8ORFGI@880-1180", 238.0, 258), ("y hay otra", "3Tf0Ld62844@835-852", 1.8, 4.1), ("una niña", "yQz0C4XX7dc", 49.0, 63), ("al fuego", "3Tf0Ld62844@835-852", 4.2, 16), ("te lo dice", "yQz0C4XX7dc", 69.0, 78)],
 "p3_5": [("", "3Tf0Ld62844@672-704", 0.5, 31), ("tanto me necesitan", "3Tf0Ld62844@593-607", 2.0, 13)],
 "p3_6": [("", "3Tf0Ld62844@420-440", 1.0, 19)],
 # ---- p2 Los Warwick (el plan del Instituto, en su terminal real)
 "p2_0": [("", "8vI_jVn2Cyc@1950-1990", 8.0, 11.5), ("para verla", "8vI_jVn2Cyc@100-136", 2.0, 22)],
 "p2_1": [("", "8vI_jVn2Cyc@1950-1990", 27.0, 32), ("el papá roger", "dO_gtvPeRt4", 804.0, 811.5), ("y un día", "dO_gtvPeRt4", 770.0, 783), ("y quiere", "8vI_jVn2Cyc@1950-1990", 33.0, 39)],
 "p2_2": [("", "dO_gtvPeRt4", 901.5, 908.5)],
 "p2_3": [("", "dO_gtvPeRt4", 812.5, 819), ("el instituto", "8vI_jVn2Cyc@100-136", 28.0, 36), ("lo interrogó", "xot6j-NakUM@2198-2345", 72.0, 82), ("y puso un", "dO_gtvPeRt4", 834.5, 841), ("para probar", "8vI_jVn2Cyc@1950-1990", 12.0, 17)],
 "p2_4": [("", "dO_gtvPeRt4", 1070.0, 1074), ("anda diciendo", "dO_gtvPeRt4", 1100.0, 1107), ("y a ti", "dO_gtvPeRt4", 1134.0, 1142)],
 "p2_5": [("", "dO_gtvPeRt4", 1167.0, 1182), ("y en una", "xot6j-NakUM@2198-2345", 104.0, 112), ("recuperar al", "xot6j-NakUM@2198-2345", 113.0, 125)],
 "p2_6": [("", "8vI_jVn2Cyc@1950-1990", 2.0, 8), ("qué alivio", "8vI_jVn2Cyc@1950-1990", 17.0, 21), ("nos lo hubieras", "dO_gtvPeRt4", 784.0, 799)],
 "p2_7": [("", "dO_gtvPeRt4", 851.0, 866)],
 # ---- p1 La capitana Avery (Far Harbor)
 "p1_0": [("", "avEeK46nIEM@1265-1660", 104.0, 114)],
 "p1_1": [("", "avEeK46nIEM@1265-1660", 119.5, 130), ("hay gente", "avEeK46nIEM@1265-1660", 300.0, 316), ("y la capitana", "avEeK46nIEM@1265-1660", 57.0, 64)],
 "p1_2": [("", "bfSvn3rODMM", 0.5, 9), ("hasta el sótano", "bfSvn3rODMM", 17.0, 21), ("escarbas y", "ESOE-pEPBUc", 0.5, 4), ("encuentras a", "ESOE-pEPBUc", 8.3, 12.1), ("un relicario", "ESOE-pEPBUc", 20.5, 23.5), ("y una cinta", "ESOE-pEPBUc", 26.5, 34)],
 "p1_3": [("", "z8z0GL3nmqI", 0.2, 2.6), ("se lo enseñas", "z8z0GL3nmqI", 46.6, 50.6), ("reconoce el", "z8z0GL3nmqI", 10.8, 17), ("entonces le", "ESOE-pEPBUc", 12.2, 16)],
 "p1_4": [("", "bfSvn3rODMM", 189.0, 200), ("la que tienes", "z8z0GL3nmqI", 37.6, 42), ("y no lo", "z8z0GL3nmqI", 43.0, 46.5), ("te dice", "z8z0GL3nmqI", 19.8, 26.5)],
 "p1_5": [("", "ESOE-pEPBUc", 35.0, 43), ("es del día", "bfSvn3rODMM", 109.0, 123), ("y lo que", "bfSvn3rODMM", 152.0, 159), ("tenía que morir", "bfSvn3rODMM", 159.0, 166), ("se ve tan", "bfSvn3rODMM", 193.0, 200)],
 "p1_6": [("", "avEeK46nIEM@1265-1660", 246.0, 256), ("y después", "bfSvn3rODMM", 168.0, 180)],
 "p1_7": [("", "avEeK46nIEM@1265-1660", 348.6, 356), ("en esta", "z8z0GL3nmqI", 49.8, 56)],
 # ---- cortes de la radio (Travis en Diamond City Radio, Fallout 4) y cierre
 "subs_0": [("", "DwMXJGm_5xY@446-500", 0.5, 11.5), ("daniel escribió", "DwMXJGm_5xY@446-500", 14.5, 24), ("daniel viste", "a_BHl_W69rQ", 196.0, 205), ("en esta radio", "a_BHl_W69rQ", 250.0, 262)],
 "subs_1": [("", "DwMXJGm_5xY@446-500", 25.0, 33)],
 "cierre_0": [("", "HtL4fpKOQD4", 97.6, 103), ("cuál de", "K-TjO2bFBf4", 128.0, 134), ("alberto confiesa", "_tDdlpBTbmo", 63.0, 80), ("de todos los", "_tDdlpBTbmo", 199.0, 212), ("alberto gracias", "DwMXJGm_5xY@446-500", 34.0, 53)],
 "cierre_1": [("", "sW2ce8ORFGI@460-560", 62.5, 67), ("pásate por", "sW2ce8ORFGI@880-1180", 283.0, 298)],
 "cierre_2": [("", "DwMXJGm_5xY@446-500", 44.0, 53), ("y si una", "fbyr7SQrhUs", 198.0, 206)],
 # ---- resto del gancho
 "intro_1": [("", "JdSXXBjkWw0@14-82", 38.6, 44), ("tú le acabas", "fbyr7SQrhUs", 186.0, 192), ("y el enfermo", "fbyr7SQrhUs", 390.0, 398)],
 "intro_2": [("", "XvmyoU-KhCc", 432.0, 440), ("esto es radio", "DwMXJGm_5xY@446-500", 8.8, 12.6), ("y estas son", "sW2ce8ORFGI@880-1180", 60.0, 78), ("más crueles", "HtL4fpKOQD4", 78.4, 82), ("en la número", "ESOE-pEPBUc", 15.0, 20.5)],
 #PLAN#
}
CONT = set()   # archivos que se repiten a propósito
prov = "--prov" in sys.argv
TL = json.load(open("_tl_prov.json" if prov else "timeline.json", encoding="utf-8"))
ATL = list(json.load(open("atlas/tomas/_lista.json", encoding="utf-8")).values()) if os.path.exists("atlas/tomas/_lista.json") and "todo" not in sys.argv else []   # «todo» = valida y enseña también lo que tapan las tomas 3D
VEN = [v for t in json.load(open("atlas/tomas/_ventanas.json", encoding="utf-8")).values() for v in t] if os.path.exists("atlas/tomas/_ventanas.json") else []   # ratos en que el clip SÍ se ve dentro de una toma


def nz(s):
    s = unicodedata.normalize("NFD", s.lower()); return re.sub(r"[^a-z0-9 ]+", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


NOM = lambda n: n if os.path.exists(f"bodega/{n}.mp4") else "ia_" + n   # YouTube va con su id; archive.org con ia_
pista, malas = [], []
fr = [(f"{e['id']}_{i}", f) for e in TL["escenas"] for i, f in enumerate(e["frases"])]
for n, (k, f) in enumerate(fr):
    if not PLAN.get(k): malas.append(f'{k}: SIN PLAN'); PLAN[k] = []; pista_fin = fr[n + 1][1]['t0'] - .12 if n + 1 < len(fr) else 0; continue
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
def _ini(n): return sum(float(p) * 60 ** i for i, p in enumerate(reversed(n.split("@")[1].split("-")[0].split(":")))) if "@" in n else 0.0
USADO = {}   # tramos ya usados en otros videos fo_*: id de YouTube → [(desde, hasta, video)]
for p in glob.glob("../fo_*/fuentes.json"):
    v = p.replace("\\", "/").split("/")[1]
    if v == os.path.basename(D): continue
    for r in json.load(open(p, encoding="utf-8")).values():
        if isinstance(r, dict) and r.get("video"): USADO.setdefault(r["video"], []).append((r.get("desde") or 0, (r.get("desde") or 0) + 9, v))
for p in glob.glob("../fo_*/cortes.json"):
    v = p.replace("\\", "/").split("/")[1]
    if v == os.path.basename(D): continue
    for c in json.load(open(p, encoding="utf-8")).values():
        for r in ([c + [9]] if isinstance(c[0], str) else c): USADO.setdefault(r[0].split("@")[0], []).append((_ini(r[0]) + r[1], _ini(r[0]) + r[1] + r[2], v))
for a, b, f, s, e, k in vis:
    x, y = _ini(f) + s, _ini(f) + s + b - a
    for u, w, v in USADO.get(f.split("@")[0], []):
        if min(y, w) - max(x, u) > .3: malas.append(f"{k}: {f} {x:.0f}-{y:.0f} ya usado en {v} ({u:.0f}-{w:.0f})"); break
print(f"{len(pista)} planos, {len(vis)} a la vista · {len(malas)} avisos"); print("\n".join(malas))
SOLO = next((a[5:].split(",") for a in sys.argv if a.startswith("hoja=")), None)   # hoja=p15,p14 → solo esas misiones
if "hoja" in sys.argv or SOLO:
    if SOLO: vis = [v for v in vis if v[5].split("_")[0] in SOLO or v[5] in SOLO]
    from PIL import Image, ImageDraw, ImageFont
    from concurrent.futures import ThreadPoolExecutor
    from _cortar import FIL; from _uno import uno
    fo = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 15)
    def cu(s):
        a, b, f, i, e, k = s; o = []
        for q in (.12, .5, .88):
            p = subprocess.run(["ffmpeg", "-v", "error", "-threads", "4", "-ss", f"{i + (b - a) * q:.2f}", "-i", f"bodega/{f}.mp4", "-frames:v", "1", "-vf", FIL(f, i) + ",scale=304:171", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            o.append(Image.frombytes("RGB", (304, 171), p) if len(p) == 304 * 171 * 3 else Image.new("RGB", (304, 171), "red"))
        return o
    with uno(), ThreadPoolExecutor(1) as ex: CU = list(ex.map(cu, vis))
    tx = dict((k, f["texto"]) for k, f in fr)
    for n in range(0, len(vis), 20):
        H = Image.new("RGB", (1836, (len(vis[n:n + 20]) + 1) // 2 * 193)); d = ImageDraw.Draw(H)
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
