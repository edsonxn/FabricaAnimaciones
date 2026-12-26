# -*- coding: utf-8 -*-
"""GUION v1 (24-dic-2026) — «15 FARMEOS de ORO del 1 al 30 en WoW Forever» (Crónicas de Warcraft).
Datos: videos/_investigacion_wow_oro_1_30_videos.md (cifras medidas, con video y minuto) y _precios.md (precios del 24-dic, EE. UU. PvE,
«Data by Umbral Market»; fichas de Wowhead Forever). Nombres es-MX: fichas de Forever y tabla AreaTable del cliente.
La cuenta sube por oro/hora MEDIDO en los puestos 5-1; 12, 9, 8, 7 y 6 no tienen hora medida y la voz lo dice o no da cifra por hora.
p4 y p2 son de la beta y la voz lo dice. p3 y p1: media hora x2, guerrero ~30, valor de subasta; la voz lo dice.
p12: el costo de las mascotas es del juego original (sin comprobar en Forever); la voz lo dice.
Voz: UNA, el Profeta (plano). R22: sin «según». SIN Overgear. Sin bloque de reglas. ~25-26 min, Atlas <= 30 %.
COMENTARIOS (<= 10 días al 29-dic; texto real en canales/comentarios/cronicas_warcraft.json):
gracias → p10 @joseito4618 (Ugx_Lw0TTF_Um4yHHXt4AaABAg) · p4 @treeko20 (UgxZSZH2BV0xSoKBdxJ4AaABAg) · p2 @FSENTINEL (Ugzl-j0R3N3mQKjOm4F4AaABAg) ·
broma a favor → p11 @poolas91 (UgyVdCNvF7wFR0tZdEZ4AaABAg).
Críticas con burla (solo su lógica) → p12 @alemovo (UgyI8qtoJs_8kqzQFvF4AaABAg) · p7 @luisarellanoolivera4735 (UgzaZWx44jNhsAcH9394AaABAg) ·
p1 @gralerio3257 (Ugz9d0DhLfETr7n0Ffp4AaABAg).
"""
TITULO = "15 FARMEOS de ORO del 1 al 30 en WoW Forever"
ARCHIVO = "wow_oro_1_30"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ_APPLIO = dict(tts_voice="es-MX-JorgeNeural", rvc="RemyOriginal", pitch=0, rate=0)
VOZ_REMY_ELEVEN = "sm2N86ydG2QhV8LIVa9b"   # clon en ElevenLabs de la voz Applio (cuenta 3; la 2 tiene otro id y el pago fallido)
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX",   # 16-dic: el Profeta directo (como Runa), así sirve la cuenta 1
 modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"),
           ajustes_por_voz={"HNSF1CTQmub252yhXROX": dict(sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer",
                                                                       "happy", "mischiev", "giggl", "joy"))},
           referencia=r"C:\chatterbox_voices\RemyOriginal_applio.wav")

FONETICA = {}   # ElevenLabs: escritura normal
# 24-dic: transcripciones miradas una por una: homófonos o nombres propios (veta/beta, gnolls/nols, Rethban/Redban, poolas/Pulas, «dos y medio»/2,5)
CER_MAX_POR_FRASE = {"p13_9": .02, "p12_1": .04, "p12_4": .03, "p11_9": .06, "p9_5": .12, "p9_7": .02, "p7_1": .07, "p6_5": .02, "p5_7": .03,
                     "p4_10": .04, "p2_0": .02, "p1_0": .03, "p1_1": .03, "p1_4": .03, "cuentas_1": .05, "cuentas_4": .09}
TAIL_MAX_POR_FRASE = {"p8_4": 1.2, "p4_6": 1.1}   # el final apaga natural (medido: -23 a -65 dB en 360 ms), no está cortado

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={},
    # clips SOLO del juego original o de Forever (R61): fuera expansiones, retail, SoD y servidores privados
    # 9-dic: canales con cara de streamer, avatar o rótulos propios encima en TODO el video (revisión de las hojas de medios)
    yt=dict(sufijo="World of Warcraft", min_s=90, max_min=240, alto=1080,
            evitar_canales=["Bulwark", "BulwarkTTV", "Unoptimized Builds", "Mobalytics and Crix", "Respawn Report", "ogrezquest", "Azeroth After Dark", "Good Game Azeroth", "DoubleZug", "MyBigBlaze", "Guzu", "Ryan Geldun", "Medieval Marty", "Injected Clarity", "Recoil Mojo", "Combats Gaming Den", "Saltii", "MrGM", "WoW Forever Insider", "QualityGameGuides", "BenjaTheMaker", "Chase Sommer", "WowItsHard", "Dalo", "OneAzerothTV", "Burnout Dad", "QBREZGAME", "WiseWizard", "Pixel & Profit", "Frostadamus", "Xaryu", "Kaghoegaming", "Nightman", "The Noticer", "Toga", "Doofus Mcdooface", "GraysfordaysTV", "Victory", "VasaTVnow", "SirSkown", "Pakotu", "Snacky", "Lutar TV", "Akrilman Gaming", "WrainTNT", "Creatures Of War", "Classic Gaming BOSS", "studenTV", "Streamer Clips", "Shobek", "Xaryu Clips", "Payolol", "Dactylion", "Shaggymatico", "OHO", "Questing with Shurt", "Azeroth Quest Library", "Questalot", "Boophie", "Zanjutsu", "Duugu Duugu", "Therobbtv", "Halong", "Xate", "Jezaited", "Classic Hardcore Mak'gora", "LCRR", "CubitTV", "Cubit", "Gira The Rogue", "JustKitt", "robinsch", "Coolcoolcool", "David Allaire", "Merlin 23", "RainGame", "Dingus", "Shane Towns", "boredseer",
                            "Classic Hardcore Moments", "Exploring World of Warcraft", "Solheim", "NoobToBoss", "philljj", "ASM.r Coder", "BudChin", "JirenTheRet", "Jurpi", "Reed Tutorials", "ATD", "ATDWOW", "Preach", "Nutri", "mtknext", "IdleXP", "GuideMMO", "Porkzzilla", "RestedXP"],
            evitar_palabras=["reaction", "react", "podcast", "tier list", "news", "shorts", "#shorts", "trailer reaction",
                             "ai cine", "ai movie", "ai generated", "tbc", "burning crusade", "wotlk", "wrath", "lich king",
                             "cataclysm", "mists of pandaria", "mop ", "legion", "draenor", "dragonflight", "war within",
                             "shadowlands", "battle for azeroth", "retail", "season of discovery", " sod ", "sod phase",
                             "turtle wow", "turtle-wow", "private server", "epoch", "ascension", "warmane", "anniversary realm",
                             "7.3.5", "8.3", "10.2", "11.0", "cataclysm classic", "mists of pandaria classic", "pandaria", "1-90", "benchmark", "fps test", " ai ", "ai art", "midjourney", "lore"],
            fecha_min="20190515",   # 10-dic: nada antes de la beta de Classic (privados con «Classic» en el título)
            evitar_videos=["CocRRyd-mis", "GQrlAHLmkUE", "lgt2gfgD0l8", "b6YexIONxYo", "ZquXUhh9cnQ", "yocMsRqRScg", "75S8_45CTpc", "Vqa0IOVn38M", "iIgyiCA3vlU", "2E25EUOtI6s", "WN6yXXOm6bE", "TSBBPmBl4ac", "hluNnUw8Ui4", "gLKbHGs6mSw", "qSUlpPsKmpY", "drGoKHQ7iGM", "dKQQABVhGXw", "fu8c6C6bPkY", "Om59SnxBmeY", "NxYry1_2ZqA", "OfU2VxWCSo8", "G2dq7zL-O5g", "LYWqDuKxm9c", "vningyPuHYk", "S3q9m_jz8WM",   # 12-dic wow_16dic: mascota de otro canal (sacerdote) y cara a pantalla completa
                          # 10-dic: revisión de hojas (privados 2017-19, Cataclysm, retail, webcams, textos encima)
                          "TzjwlmF61bk", "ABVORY6zeJE", "IiygxvsKO2M", "pe5uAiKapEY", "63meNagdDr8", "JzJKYvZwU9E", "XmADOUqryjo", "XPviyFIE19E", "QFnYZL0sLxA", "WD_3Ryp3CME", "RvFMYA7_TIg", "i1AH3kxGBLo", "89XoCevbpFg", "H4pC05Gdzs8", "rQNxQVcPGyI", "6Ong6r0ZJyU", "zrHNRAgwSkM", "fPVAoqI_t9U", "NBkIBxZCyME", "BAFR657FzTk",
                          "sC6sJCQjvyw", "eaB0MgkGRKE", "LH0zrYcUOiQ", "FFRGo5ajCnE", "kSrkjmEoFFk", "LBhSusS50zc", "GDd6SfZVqzY", "hfm9HPn9uwk", "Xs0Ch-ecOOc", "LW1veoIJasc", "7oTqZMhRcAM", "7UUDw-fMNHI", "gJD03H11xis", "fiDCXWSf68o", "CB0ryd3UmNs", "UtGH5xI37fc", "ZLZA0fZt6ow", "nDQG4NWig-I", "47W3v5g_SWo", "ATIiwrReLCk", "Vg1n8xv2TjA", "7QbE9J5VtdA", "i_-O6yVWrgQ", "rfZik_H2jzQ", "9tkVnhM-36Q", "ek512EFxpPI", "YTnLxsYOj8w", "69CfADo1ruM", "rJU4PkcrRuk", "yqtBANQBuGc", "CRQ6kDVJBzc", "FKDUC4a7QFY", "QFahL5imNbs", "Cj7nDmA0MNE", "rdtBa_t4qbk", "zaab81rXazw", "ol9p__sjD6U", "_2w3elcReFk",
                          "UY7emMTgW9Y", "kaZMF6pov04", "lI_h3CNRKY0", "jJJoiCH1m-k", "Ifd6qGnfG6M", "I1cRioLHEuY",
                           "BRqokqe3Dy8", "SPbmki7Zmag", "ZnWtI-okG3c", "dS-N0wgjrvU", "sWtyLZuYTrM", "_qJu2YcL-Lk",
                           "dVRlgNZ_UP8", "AgQbzEhXsNg", "5_HO3i_RXCI", "3MgHksRhxa8", "1LoRQAyIAjs", "4a4qKhSgtYg",
                           "A4Drc852Rrg", "PMJ7MxcoEUI", "0fDnZbJHL-8", "U6m1bEeUCko", "Zn2TpdgTd5c", "9YN9WNBQHME",
                           "Bru6cPTWEdY", "Topk2oH18XY", "cqVQt-oJX9E", "cgXz-VFU5do", "20qFJayDW4M",
                           "y5B4vEk92Bw", "msvWmdrYCvg", "jh9MV2G0X_k",
                           # 9-dic, revisión de hojas: cara de streamer, avatar, memes, rótulos ajenos, Azshara/Un'Goro en vez de
                           # la Peste del Este, tráiler, retail
                           "R4li-9fYRmo", "yT2XALHxIZs", "YkwrcidFZ68", "xa-dmkYMAZ0", "7GwYJB_SaPc", "jIfsa8xe8Fc", "I7yA4U9xcm0",
                           "7jZheqeJgWA", "3aaQwvdaLNM", "uzSBpMd_xmI", "jJMjHiO83oQ", "1ECW058nqh8", "c9aanvcveqM", "TZdaTAXNO1E",
                           "buMUOX_pZhA", "1wpA97AycA8", "981rRtoxESQ", "P2PUtKvewbY", "IzvzQL5-a-c", "QtOKTy3a_aQ", "tM0sXQw9GTs",
                           "y1Bl2EE7nIU", "7x5cC6_KfO4", "sLF5tbVqUpg", "V0lKEIwjySo", "BjzXZkJ8RlU", "pghzLbaXHwM", "AiAlWAYNKIE",
                           "xRM-fp9ovoA", "aCdunKp3fp8", "a6PlNhOEO_s", "MtPbU-Qi7rE", "1MbFYHCK1lM", "sQVU81yKZIs", "9meYfN9umAY",
                           "gFYzgFCEdzE", "usIAQ-G8nic", "DqNidDpBCNI", "R-lKGQcJ3hk", "L0IYrYQadO8", "Er2Sj8vu3Yg", "LRsjplI0Oio",
                           "yXJTeWkVIn0", "sbnjYrMg0-c", "tpKc-BjFbkk",
                           # 9-dic, 2.ª revisión: retail, infografías, webcams, overlays de stream, tráiler, machinima, zona equivocada
                           "6OYdS_tVQf0", "S36NBKFlTvQ", "tqx-WVgCCG8", "xCz6TLpjr-s", "JDCQRqhH5gs", "Ou85BCMk8I0", "797F2uFIBJE",
                           "67l15QWRRgY", "KjOHddsuH4c", "BAs3fi51LR8", "kyNSAiPvK-w", "oH99ASPSARg", "6tHtt5Ng62Q", "-SOPEYgCDyQ",
                           "pPy2Uroiwh4", "LsNUq9GBB_s", "PDgNRVrlVTc", "_Q_BS8i-icY", "nS2fylFpEoo", "mbjDey1w8dY", "Ttk60mc9fWU",
                           "cs5v9-S4pq0", "Y3MpHgntYGs", "cg0QuHjuflo", "uahDBuph0u0", "QyB3bT2H1z4", "cfU7RWfUgSY", "JwmSr-4rmyk",
                           "k1VmHdTK6ek", "GJXz32bFLmc", "DkuqasYBUJw", "8qN8VfqPerc", "EnKBsbY6MQ0", "B9De6Aq4aFs", "0vd0E01nCFE",
                           "wQCkWW0smaY", "LzKuN2bquQk", "Ei_UvBe14h4", "VHc7snZEDHQ",
                           # 10-dic (raros): subidos antes de la beta oficial de Classic (15-may-2019) = privados, o de 2011/WotLK
                           "aKOUJbjx1PI", "SrN2j_cPw0I", "WqZND1gJwt4", "aooG_m7jQPU", "CGPhQILRDio", "9_KT692_-4s", "A1535Tk94F8",
                           "xKO-1U2d05o", "RXSH0CAPU8Q", "eBXxGB1jLBg", "4ucvipV7A9s", "RqXvfvyduwo", "cb8gP3GjIbs", "8ccdhTrnj_M", "9cMPshPWB5Q", "eUHCRkoKuc4", "aIV_yElJwjY", "FyKFF5eGUyM", "Fa-m_rCbNyo", "vV0OHasPhSg", "_K7CLYSfzEg", "4FLX4y8lQJw", "4a_08CRJ5no", "hKqKpAzapV0", "ikIxztMQb3Y", "_MZTyPca0z0", "J5OtlhkrJhg", "a1syoyFHhFU", "W-tO0kiMU2M", "Rw6HrO7bUR4", "p_z1fCfSAvI", "b-nbY7KpBmE", "ptyhu1dDpRc", "bS6XKVQeszY", "8bB1afXU0tE", "1DN_T3zL84U", "hcm_pqWvybE", "BUBn8TzRpaI", "v9-TQCES4YQ", "9O4Bfp7adQ0", "gGcPyP-iq50", "M3F5Tt1vVAQ", "RBGd2qMWKOk", "lKF7CpD8IPg", "3Gc3jWTvq8o"]),  # 9-dic: paladín no-muerto (no vanilla), vuelo, grabación de Cataclysm
)

ESCENAS = [
    # ---------- GANCHO (gameplay + promesa con cifra; el Atlas entra a los 20-30 s, en la frase 3) ----------
    {"id": "gancho", "pre": 0.3, "frases": [
        "En Mulgore hay un tauren que se quedó en el nivel uno a propósito. Y en menos de nueve horas de juego juntó diez monedas de oro.",
        "Y en una cueva de Crestagrana, otro jugador sacó más de cuatro de oro en media hora, con un pico de minero en la bolsa.",
        "Los dos juegan World of Warcraft Forever. Y ninguno de los dos necesitó llegar al nivel cuarenta para dejar de ser pobre.",
        "Hoy recorremos el mapa del uno al treinta: quince maneras de ganar oro, con el lugar exacto, el nivel, y cuánto paga cada una.",
        "Del que menos rinde al que más. Y el número uno está en una zona por la que todos pasan corriendo.",
    ]},

    # ---------- N.º 15: LIQUEN CON VOLANTES (Mulgore, nivel 1) ----------
    {"id": "p15", "post": 1.5, "frases": [
        "Número quince, desde el nivel uno: el Liquen con volantes.",
        "Volvamos con nuestro tauren. Se puso una regla: no subir al nivel dos hasta tener diez de oro. Y lo difícil no fue el oro, fue no subir.",
        "Con matar ocho zancudos ya eres nivel dos. Así que no peleó. Recogió hierbas y picó cobre por la Mesa de la Nube Roja y por todo Mulgore.",
        "Vendió doscientas noventa y nueve de Hojaplata, y con todas juntas ganó poco más de un oro.",
        "Pero por el camino encontró tres líquenes. Tres. Y le dieron casi lo mismo que las otras doscientas noventa y nueve hierbas.",
        "El Liquen con volantes es un material nuevo de Forever. Sale por sorpresa al recoger hierbas, desde la Raíz de tierra en adelante.",
        "Lo piden los alquimistas para el Tinte cerúleo, y hoy cada uno se anuncia entre cincuenta y setenta y cinco de plata.",
        "Es poco oro por hora, alrededor de uno. Pero se puede hacer con el personaje recién creado.",
        "Lo que más le pagó, de hecho, fueron las barras de cobre: doscientas cuarenta y cuatro, por tres y medio de oro. Fundir tus menas antes de venderlas ya es un oficio.",
        "Y sirve en las dos facciones: hierbas y cobre hay en todas las zonas iniciales. Mulgore solo tiene menos cosas que te quieran comer.",
        "[deadpan] Así que si recoges uno en el nivel tres, no se lo vendas al vendedor. Te daría treinta cobres, y las gracias.",
    ]},

    # ---------- N.º 14: JABALÍES DE DUROTAR ----------
    {"id": "p14", "post": 1.5, "frases": [
        "Número catorce, para la Horda, del seis al doce: los jabalíes de Durotar.",
        "La ruta sale de las puertas de Orgrimmar, baja por la costa este y termina en Cerrotajo. Jabalí tras jabalí, sin una sola pausa.",
        "Un mago de nivel doce la cronometró: cuarenta y dos trozos de carne en quince minutos. Son ciento sesenta y ocho por hora.",
        "Y aquí viene la lección más importante de todo el video. Ese día, cada trozo se vendía a tres platas y media.",
        "Dos días después, otro jugador miró su subasta, y la misma carne estaba a cuarenta cobres. El farmeo era idéntico. Lo que cambió fue el precio.",
        "Hoy, en la Horda, se pide a poco más de una plata. A ese precio, la ruta deja casi dos de oro por hora.",
        "La compran los cocineros que están empezando, y esos nunca se acaban.",
        "No hace falta profesión, ni equipo, ni grupo. Y mientras tanto subes: en esos quince minutos, el mago ganó medio nivel.",
        "Si eres de la Alianza, tus jabalíes están en Elwynn y en Dun Morogh. La carne es la misma, pero ahí se pide a la mitad.",
        "Antes de salir a farmear cualquier cosa de esta lista, abre la subasta y mírala. Tardas diez segundos.",
        "[deadpan] El jabalí también lo agradecería.",
    ]},

    # ---------- N.º 13: COBRE EN ELWYNN ----------
    {"id": "p13", "post": 1.5, "frases": [
        "Número trece, para la Alianza, del uno al doce: el circuito del cobre en el Bosque de Elwynn.",
        "La mayoría de los jugadores busca el cobre dándole la vuelta completa al bosque. Un jugador hizo eso veinticinco minutos, hasta que se dio cuenta de algo.",
        "Junto a Villadorada hay una colina pequeña. Le das la vuelta, y salen dos vetas.",
        "Bajas al Embarcadero de Jerod, junto al río, y ahí salen otras dos. Cuando vuelves a la colina, las primeras ya están otra vez.",
        "Dos puntos. Nada más. Ida y vuelta, ida y vuelta.",
        "Lo midió dos veces, una hora cada una. Las dos pasaron de dos de oro, y la segunda, cuando no había nadie más, fue la mejor.",
        "También probó los lobos del este del bosque, por la carne. Uno por hora. La mitad. Y los lobos muerden, y las piedras no.",
        "¿Y por qué cobre, y no hierbas? Porque Blizzard duplicó las hierbas que da cada planta, y los precios se fueron al suelo.",
        "El Cardopresto pasó de casi ocho platas a menos de dos en dos semanas. El cobre, en cambio, sigue en una plata, y lo piden todos los herreros y todos los ingenieros que empiezan.",
        "La Horda tiene el suyo en Durotar y en Mulgore. Y ahí la mena se pide todavía más cara.",
    ]},

    # ---------- N.º 12: MASCOTAS DE VENDEDOR ----------
    {"id": "p12", "post": 1.5, "frases": [
        "Número doce, para cualquier nivel y sin matar a nadie: vender conejos.",
        "En la Granja de Semperámbar, en Dun Morogh, vive Yarlyn. Vende un conejo de las nieves dentro de un cajón.",
        "En el juego original costaba unas veinte platas. Y en la subasta de Forever se vende, de media, por más de sesenta.",
        "¿Quién paga el triple por un conejo? Quien no quiere cruzar medio continente por él. No vendes una mascota: vendes el viaje.",
        "Y no es la única. En Elwynn, Donni Anthania vende gatos. En Entrañas, Jeremiah Payson vende cucarachas. Y en Cima del Trueno, Halpa vende perritos de la pradera.",
        "Ese último es el mejor negocio de la Horda: se vende por alrededor de un oro.",
        "También puedes mandarlas a la otra facción, por la subasta neutral de Bahía del Botín. Se pagan mejor, pero esa casa se queda el quince por ciento, y el camino a nivel bajo es una excursión con tigres.",
        "alemovo escribió en otro video: «Nel, si se ocupa habilidad». [deadpan] Tranquilo, alemovo. Este puesto consiste en comprar un conejo.",
        "Ahora, la letra pequeña. Se venden una o dos al día, no veinte. Compra una de cada, ponlas en la subasta, y repón solo la que se vaya.",
        "Y pregunta el precio al vendedor antes de llenarte la bolsa de animales.",
    ]},

    # ---------- N.º 11: COYOTES ----------
    {"id": "p11", "post": 1.5, "frases": [
        "Número once, del diez al doce: los coyotes de los Páramos de Poniente.",
        "Están por todo el norte de la zona, justo al entrar desde Elwynn. Todo el mundo los mata de camino a otra cosa, y casi nadie mira lo que sueltan.",
        "Sueltan Carne de coyote. El vendedor te da diez cobres por ella. En la subasta de la Alianza se pide a más de cinco platas.",
        "Son cincuenta veces más, por no vendérsela al primero que pasa.",
        "Si puedes elegir, ve primero por los Coyotes líderes, que son los que más carne dejan. A los demás, mátalos de paso.",
        "Y si tienes desuello, el cuero va aparte. Es de los pocos lugares donde subes la profesión y cobras a la vez.",
        "La carne la piden para subir Cocina, así que se vende en cualquier cantidad: de una en una, o por montones de veinte.",
        "A ese precio, cien coyotes son unos tres de oro.",
        "Y en la Horda la misma carne se pide a más de dieciocho platas. Tiene sentido: los coyotes viven en territorio de la Alianza.",
        "poolas dejó escrito: «Ojalá valdría diez oros la dual espec». [deadpan] Pues con diez serían unos trescientos coyotes, poolas.",
        "Pero cuesta cincuenta. Son más de mil seiscientos. Yo también firmaría esa petición, y los coyotes la firmarían todavía más rápido.",
    ]},

    # ---------- N.º 10: PEZ DESCARRIADO ----------
    {"id": "p10", "post": 1.5, "frases": [
        "Número diez, desde el nivel diez: el Pez descarriado de Los Baldíos.",
        "En medio de la zona más seca de Kalimdor hay tres oasis: Las Charcas del Olvido, el Oasis Aguaverde y El Oasis Estancado.",
        "Y en sus aguas nada un pez que no debería existir. Lo corrompió la misma pesadilla que llenó de monstruos las Cuevas de los Lamentos.",
        "Si lo cocinas con la receta correcta, te convierte en pirata o en ninja. Por eso se vende: la gente paga por disfrazarse.",
        "Pero no compres la receta, que cuesta un oro o más. El pescado crudo se vende casi al mismo precio que el cocinado.",
        "Un jugador lo probó media hora, con la caña de siempre y sin encontrar un solo banco de peces. Sacó casi un oro. Son unos dos por hora, sentado.",
        "Y como a la Alianza le queda lejos, ahí se pide todavía más caro. Los de la Alianza pueden llegar en barco, desde Bahía del Botín hasta Trinquete.",
        "joseito va a entrar al Hardcore por primera vez, con un mago no-muerto, y espera llegar al menos al cuarenta.",
        "Gracias por estar aquí, joseito. Este puesto es para ti: a un pescador no lo persigue nadie.",
        "[deadpan] Bueno. Casi nadie. Mira hacia atrás de vez en cuando, que en Los Baldíos también viven los raptores.",
    ]},

    # ---------- N.º 9: LIBRANZAS ----------
    {"id": "p9", "post": 1.5, "frases": [
        "Número nueve, desde el nivel diez: las Libranzas lacradas. Un sobre cerrado que casi todos venden sin abrir.",
        "Caen de los enemigos, por todo el mapa. Lo abres, y dentro hay un pedido: alguien, en algún lugar del mundo, encargó algo a un artesano y nunca le llegó.",
        "Tú lo fabricas, o lo compras en la subasta, y se lo llevas.",
        "Son objetos normales de profesiones: una poción, una llave de plata, una toga de aprendiz. Algunos cuestan muy poco en la subasta.",
        "Antes pagaban una miseria. Blizzard las cambió en diciembre: la de oficial paga ahora hasta un oro. El doble.",
        "Y la de experto, desde el nivel veinte, hasta dos y medio.",
        "El truco es que cada encargo se cobra una sola vez por personaje. Ya no son diarios. Así que no hay prisa, pero tampoco los tires.",
        "Hay dos misiones que te ayudan a empezar. En la Horda las da Dokimi, junto a El Cruce. En la Alianza, Marcy Baker, en Tres Caminos, en Crestagrana.",
        "Te piden llenar tres cajas de suministros y entregar tres libranzas, y te devuelven un sobre nuevo como premio.",
        "Y si te toca un pedido imposible, el sobre cerrado se vende a otros jugadores por unas treinta platas.",
        "Antes de aceptar, haz una sola cuenta: lo que cuesta el objeto, contra lo que paga el sobre. Si sales perdiendo, que lo entregue otro.",
    ]},

    # ---------- N.º 8: DIABLOS DE POLVO ----------
    {"id": "p8", "post": 1.5, "frases": [
        "Número ocho, del dieciocho al veinte: los Diablos de polvo de los Páramos de Poniente.",
        "Son esos remolinos que giran solos entre los campos de trigo. Los has visto cien veces, y seguro que los esquivaste cien veces.",
        "Llevan encima Polvo mágico. Sobre el papel lo sueltan casi cuatro de cada diez, aunque quien los farmea jura que son menos.",
        "El Polvo mágico duerme a un enemigo hasta treinta segundos. Lo puede usar cualquier clase. Por eso los que pelean contra otros jugadores lo compran sin preguntar.",
        "A mediados de noviembre costaba diecisiete platas en la Alianza. Hoy se pide a cuarenta. Y en la Horda, a más de un oro.",
        "¿Dónde está la trampa? En que hay unos treinta en toda la zona, y están muy repartidos.",
        "Hay un grupo en el centro, al oeste de la Colina del Centinela, y otros sueltos por el sur. Un solo punto no basta: hay que moverse.",
        "Por eso vas a ver algo muy raro: jugadores de nivel sesenta, con montura épica, persiguiendo remolinos de nivel dieciocho.",
        "[deadpan] Años de entrenamiento, para acabar compitiendo por el viento.",
        "Y en el juego original también soltaban, muy de vez en cuando, Aire elemental. Si te cae uno, hoy se vende por casi setenta platas.",
        "No te sientes a esperarlos. Haz tus misiones, y cada vez que un remolino se cruce en tu camino, ya sabes lo que lleva dentro.",
    ]},

    # ---------- N.º 7: CRÍAS CARMESÍ ----------
    {"id": "p7", "post": 1.5, "frases": [
        "Número siete, del veinticuatro al veintisiete: las crías de dragón de Los Humedales.",
        "Están en las colinas del este, camino de Grim Batol. Las rojas pequeñas: la Cría perdida, la carmesí y la escupefuego.",
        "Lo que buscas es la Glándula de llamas pequeña. Y su historia es la mejor de toda la lista.",
        "En noviembre valía seis platas. Hoy se pide a casi cuarenta. Seis veces más, en mes y medio.",
        "¿Qué pasó? Que la gente llegó a las bandas. La glándula es lo que hace picante el Ají aliento de dragón, y los jugadores de nivel sesenta lo comen antes de cada jefe.",
        "O sea: una cría de nivel veinticinco está pagando la cena de una banda entera.",
        "No todas la sueltan, y nadie ha publicado una hora bien medida, así que no te voy a inventar una cifra.",
        "Lo que sí sabemos es que con desuello ganas dos veces: el cuero medio, y las escamas de cría roja, que piden los peleteros.",
        "Y que la Alianza lo tiene más fácil: el Puerto de Menethil está en la misma zona. La Horda tiene que venir andando desde Arathi.",
        "Pero hay premio mayor. Muy de vez en cuando cae la propia cría, como mascota. En noviembre se vendía por once de oro.",
        "luisarellano escribió que a nuestra guía de Hardcore le faltaba la regla dieciséis: no cambiar la voz original del canal.",
        "[deadpan] Revisé los casi tres millones de muertes, Luis. Hay múrlocs, hay caídas, hay ahogados. La voz del narrador no mató a nadie. Todavía.",
    ]},

    # ---------- N.º 6: PLANOS DE CAMPAMENTO ----------
    {"id": "p6", "post": 1.5, "frases": [
        "Número seis, desde el diecisiete: los planos de campamento. La lotería del nivel bajo.",
        "Forever trajo los campamentos, y con ellos, trece planos que sueltan los jefes de las mazmorras.",
        "El que todos quieren es el de la hoguera de oficial. Lo lleva Lord Serpentis, en las Cuevas de los Lamentos, aquí mismo, en Los Baldíos.",
        "Se vende, de media, por unos doce de oro. En el nivel veinte, eso es una fortuna.",
        "Y Zarpador el Carnicero, en el Castillo de Colmillo Oscuro, lleva el del expositor de curtido. Ronda los diez.",
        "El de pesca lo suelta Gelihast, en las Cavernas de Brazanegra, y se vende por casi catorce.",
        "La probabilidad ronda el siete por ciento en los tres casos. Uno de cada catorce, más o menos. Y son cinco para repartir.",
        "Así que esto no es un sueldo. Es un billete de lotería que te regalan por hacer una mazmorra que ibas a hacer igual.",
        "Lo que sí es sueldo es el desuello. Alguien contó todo lo que sacó de una vuelta completa a los Lamentos, desollando cada bicho: casi tres de oro.",
        "Y si te cae el plano, respira. No lo aprendas por accidente. [deadpan] Hay gente que ha encendido una hoguera de doce monedas de oro.",
    ]},

    # ---------- N.º 5: MINA DE LA COSTA DEL ORO ----------
    {"id": "p5", "post": 1.5, "frases": [
        "Número cinco, para la Alianza, del catorce al dieciocho: la Mina de la Costa del Oro.",
        "Con ese nombre, era difícil que no estuviera aquí. Está al oeste de los Páramos de Poniente, mirando al mar.",
        "Un jugador se propuso medir la zona entera. Una hora en cada sitio, siempre con el mismo personaje.",
        "Los pájaros de la costa, poco más de uno y medio. Los múrlocs del faro, casi igual. Los Dentosangres, con desuello, cerca de dos. Los gnolls del sur, dos y medio.",
        "Y la mina: tres de oro la primera hora. Casi cuatro la segunda. Más de tres y medio la tercera, y esa vez ni siquiera la terminó.",
        "Dentro hay cobre, estaño y plata, y la mena de plata se pide a nueve platas la pieza.",
        "Necesitas Minería en sesenta y cinco para el estaño, y en setenta y cinco para la plata.",
        "Los gnolls que viven dentro son de nivel catorce y quince. Entra pegado a la pared, y límpialos de uno en uno.",
        "Lo que dejan ellos también cuenta: tela, monedas y algún objeto verde. Y de vez en cuando, un cofre al fondo de un túnel.",
        "Y si ves a otro minero picando una veta, busca la siguiente. Hay para los dos, y pelearse por una piedra es muy de enano.",
    ]},

    # ---------- N.º 4: DURNHOLDE ----------
    {"id": "p4", "post": 1.5, "frases": [
        "Número cuatro, para las dos facciones, del veinte al veinticuatro: el Castillo de Durnholde, en las Laderas de Trabalomas.",
        "Aquí creció Thrall, como esclavo, entrenando para pelear en una arena. Hoy lo ocupa la Hermandad: los nobles caídos de Alterac, convertidos en bandidos con muy buena tela.",
        "Lana y seda. Eso es lo que vienes a buscar. Y las dos se venden el mismo día, porque todo el mundo sube Sastrería y Primeros auxilios.",
        "La seda es la importante. A este nivel casi nada la suelta todavía, y por eso todo el mundo la compra.",
        "Un pícaro lo midió durante dos horas seguidas y salió con diez y medio de oro. Más de cinco por hora.",
        "Si eres pícaro, roba el bolsillo antes de matar. Sin eso, las monedas se quedan en la mitad.",
        "Para las demás clases sigue valiendo la pena: la tela cae igual, y además salen objetos verdes para desencantar o vender.",
        "El peligro son los Magos oscuros. Te echan una maldición que te hace daño a ti cada vez que pegas. Interrúmpelos, siempre, y mátalos primero.",
        "Y un secreto del lugar: arriba, por detrás del castillo, hay un vendedor escondido. Vacías la bolsa ahí mismo y sigues.",
        "Te aviso de algo: eso se midió en la beta, cuando los enemigos volvían más rápido. Hoy puede que tardes un poco más.",
        "treeko llegó al canal siendo nivel veintidós y dice que aprendió mucho. Gracias, treeko. Llegas justo a tiempo: este castillo es exactamente de tu nivel.",
    ]},

    # ---------- N.º 3: CÓNDORES TEMIBLES ----------
    {"id": "p3", "post": 1.5, "frases": [
        "Número tres, del diecisiete al veinte: los Cóndores temibles de las Montañas Crestagrana.",
        "En Villa del Lago, la chef Breanna prepara el estofado más famoso de la Alianza. Y para darte la receta te pide ingredientes.",
        "Todos los jugadores de la zona necesitan cinco trozos de carne de cóndor. Y el cóndor es el que menos suelta.",
        "Así que muchos se rinden, y la compran. Ahí entras tú.",
        "Un jugador los cazó media hora por el sur del lago y salió con dos de oro y setenta platas. A ese ritmo, más de cinco por hora.",
        "Y eso con la carne a seis platas. Hoy, en la Alianza, se pide a casi nueve. En la Horda, a treinta.",
        "Un detalle honesto: ese jugador iba por el nivel treinta. Con dieciocho vas a tardar más en cada pájaro.",
        "Guarda también las Plumas ligeras. Las compran los sacerdotes para levitar, los magos para caer despacio, y los cazadores para sus flechas nuevas.",
        "Aquí va un truco: no te quedes en el mismo lugar donde están todos los demás. Quien más los ha farmeado dice que, cuando alguien mata cóndores junto al pueblo, los del sur vuelven antes.",
        "[deadpan] Ellos hacen la misión. Tú haces el negocio.",
    ]},

    # ---------- N.º 2: BAEL MODAN ----------
    {"id": "p2", "post": 1.5, "frases": [
        "Número dos, para la Horda, del veintiuno al veinticinco: Bael Modan, en el extremo sur de Los Baldíos.",
        "Los enanos de Forjaz abrieron ahí una excavación enorme, en tierra de los tauren. No pidieron permiso. Tú tampoco lo vas a pedir.",
        "Los Excavadores y los Supervisores sueltan lana y seda. Y entre ellos, por todas partes, hay estaño.",
        "Un minero de la Horda aguantó dos horas: catorce de oro. Unos siete por hora, sin contar los objetos raros, que esa tarde fueron dos.",
        "Las vetas salen casi todas de estaño, y alguna de plata. Cuando terminaba una vuelta, la primera ya estaba esperando.",
        "Y solo el estaño fueron cinco. Si no tienes Minería, quítale más de un tercio a la cuenta.",
        "También es de la beta, igual que el castillo. Y en aquellos días los enanos volvían tan rápido que a veces te caían cinco encima.",
        "Por eso, dos consejos. Pelea siempre cerca de la salida. Y a los Fusileros, que disparan de lejos, tápales la vista con una esquina.",
        "FSENTINEL contó que juega monje desde Pandaria. Gracias por pasarte, FSENTINEL. En Forever los monjes todavía no existen.",
        "[deadpan] Pero enanos con cerveza hay de sobra. Es lo más parecido que te puedo ofrecer.",
    ]},

    # ---------- N.º 1: CAVERNAS DE RETHBAN ----------
    {"id": "p1", "post": 1.5, "frases": [
        "Y número uno, del dieciocho al veintidós: las Cavernas de Rethban, en las Montañas Crestagrana.",
        "Están en la esquina noroeste, detrás de los gnolls. La mayoría entra una vez, por una misión, y no vuelve nunca.",
        "Es lógico. Está lejos del pueblo, está llena de enemigos, y no hay nada bonito que mirar. Justo lo que quieres cuando buscas oro.",
        "Pero dentro de esa cueva pasa algo que casi nadie comenta: sale más estaño que cobre.",
        "Y cada veta está custodiada por gnolls, que sueltan lana, objetos verdes y monedas. Matas para llegar a la veta, y la veta te paga por haber matado.",
        "Un jugador puso el cronómetro: media hora. Cuatro de oro y veintiséis platas, contando todo a precio de subasta.",
        "De monedas sueltas, solo veinticinco platas. Todo lo demás son vetas, tela y piezas para la subasta.",
        "A ese ritmo son ocho y medio por hora. Casi cuatro veces lo que deja el circuito del cobre.",
        "Fundió el estaño con el cobre para hacer bronce, porque ese día valía más. Y la plata la vendió sin fundir, porque valía menos en barra.",
        "Ahora, la verdad completa: era un guerrero, y rondaba el nivel treinta. Con veinte vas a sacar menos. Pero la cueva es la misma, y las vetas también.",
        "Y aquí tengo que hablar con gralerio, que para el Hardcore escogería todas las clases, menos el guerrero.",
        "[deadpan] El récord de esta lista lo tiene un guerrero, gralerio. Con un pico. En una cueva llena de gnolls. Y salió vivo.",
        "Si eres de la Horda, aquí estás en territorio enemigo. Tu número uno es Bael Modan, y no tiene nada que envidiarle.",
    ]},

    # ---------- CUENTAS ----------
    {"id": "cuentas", "post": 1.2, "frases": [
        "Y ahora, la cuenta que importa. En el nivel cuarenta, la montura te va a costar cien de oro.",
        "Con el circuito del cobre son casi cincuenta horas. Con las Cavernas de Rethban, unas doce.",
        "Si eres paladín o brujo, la equitación te sale gratis con tu misión, y puedes gastarte ese oro en presumir.",
        "Así que no hagas los quince. Haz uno por tramo. Del uno al diez, cobre o jabalíes. Del diez al veinte, la mina de Poniente o los oasis.",
        "Y del veinte al treinta, Durnholde, Bael Modan o Rethban, según tu bandera.",
        "Y en todos, la misma costumbre: primero miras la subasta, y después sacas la espada.",
    ]},

    # ---------- AVANCE (el usuario, 26-dic: «más que un tráiler, un avance, invitando a la gente a ver el capítulo completo al nuevo canal») ----------
    # post = 42 s de «Siete costillas» en dos trozos: choza2 (d9-d14) y alcaldía (a4-a8), sin Eliza ni la pared (pedido del autor) (con su propio audio; aquí la música del video calla) + aire
    {"id": "trailer", "post": 43.0, "frases": [
        "Y ya que llevas media hora haciendo cuentas, un descanso. Estrenamos canal hermano, y se llama Nadie Lee la Misión.",
        "Toma esas misiones que aceptaste corriendo para cobrar la recompensa, y te cuenta lo que decían, como una serie.",
        "La primera pasa en el Bosque del Ocaso, se llama Siete costillas, y el enlace está en la descripción. Mira.",
    ]},
    {"id": "invita", "post": 1.2, "frases": [
        "Y hasta ahí te la dejo. El capítulo completo dura veintidós minutos, y ya está en el canal nuevo, Nadie Lee la Misión.",
        "Lo tienes en la descripción, y también en la pantalla final. Ve a averiguar para quién eran las costillas. Y por una vez en tu vida, lee la misión.",
    ]},

    # ---------- CIERRE ----------
    {"id": "cierre", "post": 2.5, "frases": [
        "Cuando llegues al treinta, la siguiente guía ya te está esperando: quince farmeos, del treinta al cincuenta. Te la dejo aquí al final.",
        "Cuéntame en qué nivel vas, cuánto oro llevas, y cuál de estos quince vas a probar esta noche. Todos se leen.",
        "Si este mapa te ahorra una tarde de dar vueltas, suscríbete, y mándaselo a ese amigo que siempre te pide para la montura.",
        "Nos vemos en la próxima crónica. Y nos vemos en Azeroth.",
    ]},
]

TRANSICIONES = [("continua", 0.1)] * (len(ESCENAS) - 1)

LYRIA = dict(   # OST del juego con musica_wow.py (§R19): nunca Lyria
    estilo="Epic fantasy orchestral underscore like a classic high-fantasy MMORPG soundtrack, instrumental only, no vocals.",
    escenas={},
    tramos=[
        (['gancho'], 'Legends of Azeroth'), (['p15'], 'Mulgore'), (['p14'], 'Orgrimmar'), (['p13'], 'Elwynn'), (['p12'], 'Dun Morogh'),
        (['p11'], 'Páramos'), (['p10'], 'Baldíos'), (['p9'], 'Posada'), (['p8'], 'Páramos'), (['p7'], 'Humedales'),
        (['p6'], 'Baldíos'), (['p5'], 'Elwynn'), (['p4'], 'Trabalomas'), (['p3'], 'Tierras del Interior'), (['p2'], 'Mil Agujas'),
        (['p1'], 'Trabalomas'), (['cuentas', 'trailer', 'invita'], 'Posada'), (['cierre'], 'Legends of Azeroth'),
    ],
)

# --- VOZ: UNA sola, el Profeta, en todo el video (el usuario, 9-dic, desde oro_60)
PROFETA = "HNSF1CTQmub252yhXROX"   # «el Profeta» (God - Deep, Powerful), plano como en Tamriel/Runa
VOCES = {"Remy Eleven": VOZ_REMY_ELEVEN, "el Profeta": PROFETA}
LEMAS = {"Remy Eleven": "Remy", "el Profeta": "el Profeta"}
_REMY = set()
_POR_ESCENA = {_e['id']: ('Remy Eleven' if _e['id'] in _REMY else 'el Profeta') for _e in ESCENAS}
_POR_FRASE = {}
NARRA = {f"{_e['id']}_{_i}": _POR_FRASE.get(f"{_e['id']}_{_i}", _POR_ESCENA[_e['id']])
         for _e in ESCENAS for _i in range(len(_e["frases"]))}
VOZ_POR_FRASE = {k: VOCES[v] for k, v in NARRA.items() if v != "Remy Eleven"}

PANTALLA_FINAL = "avance/pantalla_final.mp4"   # 26-dic: CAPÍTULO COMPLETO (izq.) · ORO DEL 30 AL 50 (der.)
