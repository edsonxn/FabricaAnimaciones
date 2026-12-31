# -*- coding: utf-8 -*-
"""GUION: 10 PREMIOS OCULTOS de WoW Forever y dónde están (cronicas_warcraft, dom 3-ene-2027).
Fichas con fuentes: premios.md, premios_mundo.md (M), premios_misiones.md (Q). Coordenadas en PLACAS.
La voz NO se graba antes de leer las 48 h de LI6kwQJiw-I (jue 31-dic 09:00)."""

TITULO = "10 PREMIOS OCULTOS de WoW Forever y dónde están"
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
# 31-dic: cotejadas a mano con lo que oyó Whisper; solo cambian nombres propios (Arathi/Arati, pOLroma/Paul Roma, Zippie/Sipi…), z/s y números
CER_MAX_POR_FRASE = dict(gancho_1=.028, p10_1=.014, p10_2=.013, p9_1=.035, p9_6=.077, p8_0=.016, p8_1=.028, p8_4=.017, p7_5=.02, p7_6=.017,
                         p6_1=.026, p4_2=.023, p3_0=.027, p2_2=.034, p2_4=.03)
TAIL_MAX_POR_FRASE = dict(p6_3=1.01, cierre_2=1.14)   # termina hablando hasta el final; texto idéntico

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
    # ---------- GANCHO: dos premios imposibles + promesa ----------
    {"id": "gancho", "pre": 0.3, "frases": [
        "En Profundidades de Roca Negra hay un puente que todo el mundo cruza corriendo. Debajo hay una cornisa, y en la cornisa, un hombre que te da algo para dejarles mensajes a otros jugadores.",
        "En las Tierras Altas de Arathi, un ogro quiere ser chef. Si le ayudas con la receta, te paga con una maza de fuego que se llama Shawarmagedón.",
        "Los dos están en World of Warcraft Forever, y casi todo el mundo pasa de largo.",
        "Hoy son diez premios escondidos, desde el nivel cinco hasta el cincuenta y cuatro, y el lugar exacto de cada uno sale en pantalla.",
        "El primero lo tiene un lobo.",
    ]},

    # ---------- N.º 10: SILBATO DE LOBO (19, ambas) · M2 ----------
    {"id": "p10", "post": 1.2, "frases": [
        "Número diez, desde el nivel diecinueve y para las dos facciones: el Silbato de lobo. Lo soplas, y aparece un lobo que te protege durante diez minutos. No hace falta ser cazador.",
        "Lo lleva Aullanieblas, un lobo raro de nivel veintidós que ronda el noroeste de Vallefresno.",
        "El problema es que Aullanieblas es un lobo gris, en un bosque lleno de lobos grises. Y no se queda quieto.",
        "Los cazadores lo buscan para domarlo. Tú lo buscas para quitarle el silbato. No preguntes qué hacía un lobo con un silbato para llamar lobos.",
        "Tiene cinco usos, y hay que esperar media hora entre uno y otro. Guárdalo para cuando una misión te quede grande y no haya nadie cerca.",
        "Si ya eres cazador, esta parada no es para ti. Tú ya tienes perro.",
    ]},

    # ---------- N.º 9: HUEVO TEMBLOROSO + PROLE DE ZANCAALTA (ambas) · M5, M4 ----------
    {"id": "p9", "post": 1.2, "frases": [
        "Número nueve: dos mascotas que casi nadie recoge. Están en tierras de la Alianza, pero esos bichos los puede matar cualquiera.",
        "La primera sale de un huevo tembloroso, en Loch Modan. Lo suelta Lord Condar, un buitre raro de nivel dieciséis, más o menos una de cada cinco veces.",
        "Puede aparecer en cuatro sitios distintos, al sureste de la zona. Si en uno solo encuentras buitres normales, ve al siguiente.",
        "La segunda es una cría de zancaalta, y es nueva de Forever. La suelta Zancador Madrezarpa, en la punta sur de Costa Oscura, más o menos una de cada tres.",
        "En combate, lo único que hacen las dos es mirar. Igual que el último pícaro que invitaste a una mazmorra.",
        # com: UgyBJXjqj5l54Sgnw7t4AaABAg @bbcbeat (correccion nuestra)
        "Y hablando de lugares exactos: bbcbeat preguntó hacia dónde hay que nadar en la misión de la bolsa roja, la de la lista anterior. Tiene razón, no lo dije.",
        "Desde el robot de la playa de Tanaris, nada hacia el suroeste. La plataforma está en cincuenta y cinco, noventa y cinco. Por esa pregunta, hoy todas las coordenadas salen escritas.",
    ]},

    # ---------- N.º 8: HOJA SUELTA DE TALACLAROS (5, Horda) · Q5 ----------
    {"id": "p8", "post": 1.2, "frases": [
        # com: UgzM79uxKwnHgMSS9u14AaABAg @pOLroma (critica 1)
        "Número ocho. pOLroma escribió, sobre la lista anterior, que es solo para la Horda. De aquellos diez premios, seis eran para las dos facciones, y dos eran solo de la Alianza.",
        "[deadpan] Pero aquí se escucha al público, pOLroma. Este sí es solo para la Horda. Ya puedes tener razón.",
        "Es la Hoja suelta de Talaclaros, y se consigue en Mulgore desde el nivel cinco. La lanzas una vez por minuto: cuarenta de daño, y setenta y dos más de sangrado.",
        "A ese nivel, es tirarle un aserradero a un jabalí.",
        "Todo empieza en la mina de la Venture Co., con unos papeles que lleva encima el supervisor Fizsprocket. Juntas las páginas, y se las llevas a Morin Acechanubes.",
        "Morin te manda de vuelta por una llave, que lleva una trituradora de élite de nivel doce. La propia misión te aconseja que juntes gente, así que en el nivel cinco no vayas solo.",
        "Al final te quedas con la sierra y con la llave. La llave no abre nada: se funde, y salen tres barras de bronce.",
    ]},

    # ---------- N.º 7: ANILLO DEL PANTANO + COLLAR DE HYJAL (34 y 52, ambas) · M7, M8 ----------
    {"id": "p7", "post": 1.2, "frases": [
        "Número siete, para las dos facciones: dos joyas que te hacen correr más. Pero cada una, solo en su sitio.",
        "La primera es un anillo, desde el nivel treinta y cuatro. Te da un tres por ciento más de velocidad en el Marjal Revolcafango y en el Pantano de las Penas. Son botas para el lodo, pero en un dedo.",
        "Lo suelta Drogoth el Vagabundo, al noroeste del Marjal, más o menos una de cada cinco veces. Y no se liga hasta que te lo pones, así que también lo puedes buscar en la subasta.",
        "La segunda es un collar, desde el cincuenta y dos: un cuatro por ciento más rápido en el Monte Hyjal. Y este está mucho mejor escondido.",
        "Lo lleva Oxidaullido anciano, un lobo de élite que vive en una cornisa, al sur del Santuario de Aviana. No hay camino que llegue. Se baja dejándose caer desde la montaña de arriba.",
        # com: Ugxv67r_W7AeUhX0ClZ4AaABAg @Boxeur (gracias 1)
        "Conviene ir acompañado. Aunque Boxeur nos escribió, en ruso, que hizo él solo el número cinco de la lista anterior, el de los dos gigantes de élite. Es un druida feral, e iba en el nivel cuarenta y ocho.",
        "Gracias por contarlo, Boxeur. Al lobo de la cornisa ya le avisé que no se confíe.",
    ]},

    # ---------- N.º 6: PICHEL DE BAEL'DUN (22, Horda; Alianza por subasta) · M1 ----------
    {"id": "p6", "post": 1.2, "frases": [
        "Número seis, desde el veintidós: el Pichel de Bael'dun. Una jarra que nunca se acaba. Te sientas, bebes, y recuperas mil seiscientos setenta y nueve de maná. Cada diez minutos, y gratis.",
        "La lleva Malgin Cebadiz, un enano de la fortaleza de Bael Modan, al sur de Los Baldíos. Su puesto es oficial de moral. Y la moral la guarda en barriles.",
        "Y aquí viene lo bueno. Para la Horda, Malgin es un enemigo raro. Para la Alianza, es el señor que vende el alcohol.",
        "Así que matarlo es cosa de la Horda, y suelta la jarra más o menos una de cada cinco veces. Si eres de la Alianza, búscala en la subasta. Se ha visto por menos de un oro.",
        "Si tu clase no usa maná, cómprala igual y regálasela a tu sanador. Es la única persona del grupo a la que te conviene ver bebiendo.",
    ]},

    # ---------- N.º 5: HOJA PROPULSORA OXIDADA (54, Alianza) · Q6 ----------
    {"id": "p5", "post": 1.2, "frases": [
        "Número cinco, solo para la Alianza y desde el cincuenta y cuatro: la Hoja propulsora oxidada. Es una espada de dos manos. Y también es una hélice.",
        "La activas, saltas desde donde quieras, y durante quince segundos caes despacio. Al aterrizar, golpeas a todos los enemigos que tengas alrededor.",
        "Es decir: por fin, tirarse por un barranco es una estrategia.",
        "Se consigue al oeste del Monte Hyjal. Ahí está Fenwick Togglespring, un piloto que sigue colgado de un árbol, y que te pide ayuda con su cargamento.",
        "Pero el premio no lo tiene él. Está muy cerca, en una mochila tirada entre los arbustos. La abres, esperas a que termine una cuenta atrás de seguridad, y ahí mismo te deja elegir: la espada, unos guantes o unos pantalones.",
        "Un aviso importante: la hélice funciona una vez cada quince minutos. Míralo antes de saltar. Sin hélice, el barranco vuelve a ser un barranco.",
    ]},

    # ---------- N.º 4: LAZO INFERNAL (45 para empezar, 50 para usarlo) · Q3 ----------
    {"id": "p4", "post": 1.2, "frases": [
        "Número cuatro: el Lazo infernal. Un abalorio que quema a tu enemigo durante doce segundos, con quinientos cuatro de Fuego en total. Y si es un demonio o una bestia, además lo deja clavado en el suelo seis segundos.",
        "La cadena se abre en el nivel cuarenta y cinco, aunque el lazo no te lo puedes poner hasta el cincuenta. Y no te la da ningún personaje.",
        "En La Garganta de Fuego hay un grabado en la piedra, medio borrado por el tiempo. Si te paras a leerlo, te manda a las Tierras Devastadas, con la maga sangrienta Lynnore.",
        "Ella quiere cinco eslabones infernales. Y después quiere a Calefactus, una bestia de élite de nivel cincuenta que se pasa el día caminando. Lleva a alguien, y prepárate para perseguirla.",
        "Son tres misiones en total. La más difícil es la primera, porque hay que fijarse en una piedra.",
        # com: Ugwoa8iAzAPDNtIaNFV4AaABAg @crovax.d6555 (gracias 2)
        "crovax escribió que va en el nivel cuarenta y que piensa hacer las misiones de la lista anterior. Gracias, crovax. Apunta también esta, para dentro de cinco niveles. La piedra no se va a ir.",
    ]},

    # ---------- N.º 3: SHAWARMAGEDÓN (32) · Q4 ----------
    {"id": "p3", "post": 1.2, "frases": [
        "Número tres, desde el treinta y dos: la maza Shawarmagedón. Sí, ese es su nombre oficial en español.",
        "La enciendes, y durante medio minuto cada golpe quema siete puntos más. No es el arma más fuerte del juego. Pero es la única que huele a cena.",
        "Los ogros Puño de Roca, en Arathi, sueltan una receta ilegible. Mucha gente la recoge, y no sabe a quién enseñársela.",
        "Enséñasela a Skonk. Es un ogro que vive solo, al final de un sendero con antorchas, junto a la fortaleza. Su oficio es chef principiante.",
        "Skonk te manda de compras: un anca de grifo salvaje, en las Laderas de Trabalomas, y una mezcla de especias que está en un barril, dentro de un barco hundido.",
        "La última misión es la cata. Skonk se come el plato, dice que se siente raro, y se te echa encima. Aguanta la pelea hasta que se le pase. Luego se disculpa a su manera: te paga.",
        # com: UgwFMtQ_u9-zCOvVKEx4AaABAg @camilichos93 (critica 2; tarjeta con la groseria tapada)
        "Hablando de gustos: camilichos noventa y tres dejó su crítica del canal en dos palabras. La primera es: videos. La segunda no la puedo leer en voz alta.",
        "[deadpan] Un ogro te da la lista de ingredientes, el lugar y el orden. camilichos tenía el teclado entero, y se quedó en dos palabras. Skonk es principiante, pero al menos termina las recetas.",
    ]},

    # ---------- N.º 2: LOCALIZADOR DE SACERDOTE + ROBOT DE ENTREGAS (50 + Honorable) · M9 ----------
    {"id": "p2", "post": 1.2, "frases": [
        "Número dos, desde el cincuenta y para las dos facciones: el Localizador de sacerdote con paracaídas. Lo usas, y del cielo baja un sacerdote que ayuda a curar a tus aliados durante quince segundos.",
        "Viene cada cinco minutos. No tira dados por el botín, no le echa la culpa al tanque, y se va sin despedirse. Es el mejor sanador que vas a conocer.",
        "Lo vende Zippie Pernochispa en Vista Eterna, la ciudad goblin de Cuna del Invierno, por unos siete oros y medio.",
        "Pero si vas ahora, puede que ni lo veas en la tienda. Te pide reputación Honorable con Vista Eterna, y ningún enemigo te la da directamente.",
        "El truco es este: de toda la reputación que ganes con Bahía del Botín, con Gadgetzan o con Trinquete, Vista Eterna te suma la mitad.",
        "Solo matando, la cuenta sale en unas siete mil muertes. Por eso conviene hacer antes todas las misiones goblin que tengas pendientes. O querer muchísimo a ese sacerdote.",
        "En la misma tienda está el Robot de entregas: marcas a un enemigo, le das entre seis y ocho golpes, y le llegan cuatrocientos sesenta y siete de Fuego. En la nieve, con la mitad de golpes.",
        "Solo puedes llevar puesto uno de los dos. O te curan, o te hacen el envío.",
    ]},

    # ---------- N.º 1: SÍMBOLOS DE VIAJANTE (48) · Q1 · desde el 90 % solo clips ----------
    {"id": "p1", "post": 1.2, "frases": [
        "Y número uno, desde el cuarenta y ocho: los Símbolos de viajante. Pones una nota en el suelo, eliges un mensaje, y durante una hora la pueden leer los demás jugadores.",
        "Puedes avisar de una trampa mortal. Puedes decir que hay un secreto cerca, o que ese es un buen sitio para acampar. Y también puedes mentir. El juego no lo comprueba.",
        "Volvamos al puente del principio. Está en Profundidades de Roca Negra, sobre la lava, cerca del Anillo de la Ley.",
        "Asómate por el lado izquierdo. Abajo hay una cornisa, y hay que tirarse. Ve con la vida llena, porque la caída es larga, y hay quien no llega vivo.",
        "Ahí te espera un viajero. Aceptas su misión y la entregas en el mismo sitio, sin moverte. Lleva tres huecos libres en la bolsa, porque te da tres cosas.",
        "Los símbolos, algo de comida, y una camisa que, al usarla, te gira hacia tu objetivo. Para quien pelea mirando a la pared.",
        "Y avisa a tu grupo antes de saltar. Porque lo que van a ver ellos es a un compañero que se tira de un puente sin decir nada.",
        # com: UgwhQLqeKk6cUerfJn54AaABAg @migueltomey6705 (gracias 3, el mejor)
        "Miguel Tomey nos escribió. Tiene sesenta y cuatro años, jugó a World of Warcraft hace más de veinte, y ha vuelto con Forever por su nieto, que tiene catorce.",
        "Intentó seguirle el ritmo, y no hubo manera. Así que decidió jugar a su paso, sin prisas, y cuenta que está disfrutando otra vez.",
        "Gracias, Miguel. El número uno es para ti. Consigue los símbolos, y deja una nota en un sitio por donde tu nieto siempre pase corriendo. Que esta vez sea él quien tenga que pararse.",
    ]},

    # ---------- CIERRE ----------
    {"id": "cierre", "frases": [
        "Un silbato, un ogro cocinero, un sacerdote en paracaídas y una nota debajo de un puente. Todo eso ya estaba ahí.",
        "Y una corrección mía: en otro video dije que nadie había terminado el secreto del Dawn Waker. Ya lo resolvieron, y hacen falta cinco jugadores con el mismo anillo. Si quieres verlo completo, pídelo.",
        # com: Ugy_11G3ke9kKdm28FZ4AaABAg @juansandoval2735 (gracias 4)
        "Juan Sandoval escribió: mira, mamá, salí en el video. Lo dijo de broma, y aquí está, saliendo en el video. Gracias, Juan, y saludos a tu mamá.",
        "Dime cuál vas a buscar primero, y qué mensaje dejarías tú debajo de ese puente.",
        "Y si conoces un premio escondido que no salió hoy, suscríbete y escríbelo. De ahí sale la próxima lista.",
        "Nos vemos en la próxima crónica. Y nos vemos en Azeroth.",
    ]},
]

# Coordenadas que van ESCRITAS en la placa de cada parada (correccion de @bbcbeat, 26-dic). Fuente: premios_mundo.md / premios_misiones.md
PLACAS = {
    "p10": [("Aullanieblas · Vallefresno", "25.8, 26.0 (ronda la zona)")],
    "p9": [("Lord Condar · Loch Modan", "77.7, 74.9 · 74.7, 66.9 · 74.6, 70.8 · 62.6, 78.5"), ("Zancador Madrezarpa · Costa Oscura", "34.8, 87.3"),
           ("Bolsa roja · Tanaris", "robot 59.2, 91.5 → plataforma 55.3, 95.5")],
    "p8": [("Notas de Saltatuercas · Mulgore", "58.7, 47.4 · 61.7, 47.2 · 59.1, 46.5"), ("Morin Acechanubes", "52.6, 63.7"), ("Llave", "57.4, 43.4")],
    "p7": [("Drogoth el Vagabundo · Marjal Revolcafango", "39-41, 16-22 (ocho puntos)"), ("Oxidaullido anciano · Monte Hyjal", "54.6, 67.8")],
    "p6": [("Malgin Cebadiz · Los Baldíos", "49.6, 84.3")],
    "p5": [("Fenwick Togglespring · Monte Hyjal", "25.3, 76.2"), ("Mochila", "25.5, 74.6")],
    "p4": [("Grabado · La Garganta de Fuego", "14.5, 36.3"), ("Lynnore · Tierras Devastadas", "50.7, 14.3"), ("Eslabones", "39.3, 32.0"),
           ("Calefactus (camina)", "47.1, 35.1 → 45.3, 35.3")],
    "p3": [("Skonk · Tierras Altas de Arathi", "57.6, 74.6"), ("Grifos · Laderas de Trabalomas", "79.1, 33.3"), ("Barril · Arathi", "21.5, 84.0")],
    "p2": [("Zippie Pernochispa · Cuna del Invierno", "61.4, 38.6")],
    "p1": [("Profundidades de Roca Negra", "puente cerca del Anillo de la Ley, lado izquierdo")],
}

TRANSICIONES = [("continua", 0.1)] * (len(ESCENAS) - 1)

LYRIA = dict(   # OST del juego con musica_wow.py (§R19): nunca Lyria. Los tramos se eligen al armar la musica.
    estilo="Epic fantasy orchestral underscore like a classic high-fantasy MMORPG soundtrack, instrumental only, no vocals.",
    escenas={},
    # 31-dic: un tema por zona, de los ya bajados (Teldrassil → Feralas, Cuna del Invierno → Dun Morogh, Roca Negra → Garganta de Fuego)
    tramos=[
        (['gancho'], 'Legends of Azeroth'),
        (['p10'], 'Vallefresno'),
        (['p9'], 'Elwynn'),
        (['p8'], 'Mulgore'),
        (['p7'], 'Humedales'),
        (['p6'], 'Baldíos'),
        (['p5'], 'Feralas'),
        (['p4'], 'Garganta de Fuego'),
        (['p3'], 'Trabalomas'),
        (['p2'], 'Dun Morogh'),
        (['p1'], 'Garganta de Fuego'),
        (['cierre'], 'Legends of Azeroth'),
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

