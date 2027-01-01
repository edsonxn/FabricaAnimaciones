# -*- coding: utf-8 -*-
"""GUION — «20 MAZMORRAS de WoW Forever y lo que ESCONDEN» (Crónicas de Warcraft; jue 7-ene-2027 9:00 CDMX; escrito el 1-ene; dirige Tlacuache). ATEMPORAL (R61), 20-28 min (R91).
Datos, fuentes y lo que NO se puede afirmar: dossier.md. La voz NO cita fuentes (R22). Coordenadas en PLACAS, nunca en la voz. Sin Overgear (no hay campaña activa).
COMENTARIOS (28-dic a 1-ene; `fab.py yt repetidos wow_mazmorras_secretos`): @flownranger Ugw9ttspjHPX5ad82K94AaABAg (CRÍTICA) critica ·
  @josufernandez1905 UgwDqPFfVMWOv9Yf1nh4AaABAg p7 · @ElHaxeador01 UgwEi7YS4_jGegL6N1Z4AaABAg p6 · @jonathansancheztoledano5424 Ugx_7X7m9cLu8T4E77F4AaABAg p3 ·
  @kirebor Ugy-5Dn3kz3vS6P6tGF4AaABAg p3 · @frezzer33 UgzpbR4oW8Our0QFu394AaABAg p2 · @AlejandroGarciaMartinez-b2i1f UgwX3n5O6hJA5xts90R4AaABAg p1.
Falla/Ebru/Nalpak (p19), antorcha de Ribalimpia (p16), reja del Bancal (p9) y Vaelastrasz (p10): mirar los clips y corregir si no coinciden."""

TITULO = "20 MAZMORRAS de WoW Forever y lo que ESCONDEN"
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
# 1-ene: leídas T contra H una por una: solo nombres propios, cifras o puntuación
CER_MAX_POR_FRASE = {'p18_1': 0.06, 'p17_4': 0.06, 'p16_4': 0.06, 'p14_0': 0.06, 'p13_2': 0.06, 'p13_4': 0.06, 'critica_0': 0.06, 'p12_0': 0.06, 'p12_1': 0.06, 'p12_2': 0.06, 'p12_3': 0.06, 'p12_4': 0.06, 'p11_0': 0.06, 'p11_4': 0.06, 'p10_3': 0.06, 'p8_1': 0.06, 'p8_5': 0.06, 'p7_0': 0.06, 'p3_4': 0.06, 'p1_5': 0.06, 'p5_1': 0.06}
GAP_MAX_POR_FRASE = {"p9_1": 0.8, "p5_1": 0.75}
TAIL_MAX_POR_FRASE = {'gancho_2': 1.2, 'p13_3': 1.2, 'p16_3': 1.2, 'p1_9': 1.2, 'p2_3': 1.2, 'p3_1': 1.2, 'p3_5': 1.2}   # cola medida: −62 dB o menos, nada cortado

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
    # ATLAS: Argénteos; castillo, molino y cloacas se levantan; un libro negro viaja, se vuelve azul y cae en el tercero
    {"id": "gancho", "pre": 0.3, "frases": [
        "En la última sala del Castillo de Colmillo Oscuro hay un libro sobre una mesa. Casi todos lo dejan ahí. O se lo llevan, y luego lo borran para hacer espacio.",
        "Ese libro abre un jefe. En otra mazmorra. Ocho niveles después.",
        "Esto es World of Warcraft Forever. Veinte mazmorras, y en cada una, algo que tu grupo se salta por ir con prisa. El del libro es el número uno.",
    ]},
    {"id": "p20", "post": 1.0, "frases": [
        "Número veinte: el Salón de Señores Feudales. Alianza, niveles bajos, y adentro de Forjaz. Se entra por un pasillo con telarañas, a un lado de la sala del rey.",
        "Cae el último jefe, el grupo reparte, y todos se van. Pero esa sala redonda tiene varias puertas de bóveda. Y detrás de una hay una tablilla.",
        "La tocas, y empieza una misión que nadie te había ofrecido: El Tratado del entendimiento. Se le entrega al rey Magni, que está a unos pasos de la salida. Más de dos mil quinientos de experiencia, por caminar un pasillo.",
        "Y ahí sigue, detrás de la puerta. Es la bóveda mejor cuidada de los enanos: la protege que ya todos se fueron a repartir el botín.",
    ]},
    # ATLAS: Los Baldíos; el oasis brota en losa, la cueva abajo y la cornisa arriba; la cámara sube en vez de entrar
    {"id": "p19", "post": 1.0, "frases": [
        "Número diecinueve: las Cuevas de los Lamentos.",
        "El jefe final no está en ningún lado. Puedes limpiar la mazmorra completa, y no verlo. Primero tienes que matar a los cuatro señores del Colmillo.",
        "Luego regresas a la entrada, hablas con el discípulo de Naralex, y lo acompañas hasta el fondo. Entonces sí, del agua sale Mutanus el Devorador.",
        "Mutanus suelta un fragmento que brilla, y ese fragmento es una misión. El que lo quiere de verdad se llama Falla, y no está en ningún pueblo. Está arriba de la montaña. Encima de la mazmorra donde acabas de estar.",
        "Y no está solo. En una cueva sobre la entrada hay otros dos personajes, con más misiones. Para llegar, subes el cerro y te dejas caer a una repisa.",
        "Llevan años ahí arriba, viendo pasar grupos que se quejan de que nadie les explica la mazmorra.",
    ]},
    {"id": "p18", "post": 1.0, "frases": [
        "Número dieciocho: las Cavernas de Brazanegra.",
        "Hay un jefe opcional que es un múrloc, Gelihast. Los que lo matan, recogen y siguen. Y dejan atrás una piedra.",
        "Está justo detrás de él. Cuando muere, se puede tocar, y te da la Bendición de Brazanegra. Una bendición gratis, para el resto del camino.",
        "La Horda tiene otra piedra, pero bajo el agua. Esa no bendice. Al tocarla sale el Barón Aquanis, y cuando cae, cada uno del grupo tiene que volver a hacer clic, para llevarse su parte.",
        "Si nada más hace clic uno, la misión es de uno. Así se descubre quién de tus amigos avisa, y quién se queda callado nadando.",
    ]},
    # ATLAS: Los Humedales; el guardián de piedra apagado; se enciende el panel y se ilumina el valle
    {"id": "p17", "post": 1.0, "frases": [
        "Número diecisiete: el Sitio de Excavación de Los Humedales.",
        "Aquí el jefe final sí está. Es un gigante de piedra, el Guardián de reliquias. El problema es que está apagado. No le puedes pegar, no te mira, y más de un grupo pensó que era decoración.",
        "A su derecha, junto a una columna, hay un panel de los titanes. Lo tocas, y se enciende.",
        "Suelta la Reliquia de titán, que abre una misión distinta para cada facción. La de la Alianza sigue en Forjaz. La de la Horda, en Cima del Trueno.",
        "Y a la Horda le queda un pendiente. Otra misión de ahí te deja un mapa manchado de sangre, escrito en enano, con una equis. Y todavía no está claro para qué sirve.",
        "Un mapa del tesoro, en un idioma que no lees. O sea, como las instrucciones de cualquier mueble.",
    ]},
    {"id": "p16", "post": 1.0, "frases": [
        "Número dieciséis: la Catedral del Monasterio Escarlata.",
        "Todos van por Mograine y Melenablanca. Y a la derecha del altar hay una antorcha que se puede tocar.",
        "Se abre un cuarto oculto. Adentro hay un jefe que casi nadie busca, el Alto inquisidor Ribalimpia. Cuando le queda poca vida se cura, así que guarda una interrupción.",
        "Pero fíjate en qué es. La Cruzada Escarlata existe para acabar con los no-muertos. Queman, torturan, sospechan hasta de su vecino.",
        "Y Ribalimpia es un no-muerto. Lo tenían en su propia iglesia, detrás de una antorcha.",
        "Es la única orden del juego que barre la basura debajo de la alfombra, y además la bendice.",
    ]},
    {"id": "p15", "post": 1.0, "frases": [
        "Número quince: la Cumbre inferior de Roca Negra.",
        "Hay un ogro, Urok Aullasino, que no existe hasta que lo llamas. Para eso necesitas dos cosas. La cabeza de otro jefe de ahí mismo, Omokk. Y una pica de hierro, que está recargada en una pared, del otro lado del puente.",
        "Ese es el detalle que se pierden. La pica está antes, y el lugar donde se usa, mucho después. Si no la agarraste, te regresas.",
        "Pones la cabeza junto al montón de calaveras, y llegan ogros en oleadas. Pero la pica sigue sirviendo: cada treinta segundos, puedes matar a uno al instante.",
        "Es la única fila del juego que avanza más rápido si traes un palo.",
        "Y la misión de Urok, que te da Warosh, se acepta desde el nivel cincuenta y cinco. Son casi veinte mil de experiencia, y un amuleto.",
    ]},
    # ATLAS: Pantano; el lago se abre, el foso en picada y las seis estatuas se encienden en orden
    {"id": "p14", "post": 1.0, "frases": [
        "Número catorce: el Templo de Atal'Hakkar. Toma captura, que aquí sí hay que aprenderse algo.",
        "En el foso hay seis estatuas de serpiente, en seis balcones. Hay que tocarlas en orden. Y el orden es este.",
        "Sur. Norte. Suroeste. Sureste. Noroeste. Y noreste.",
        "Si lo haces bien, aparece Atal'alarion, el guardián del ídolo. Y cuando cae, ya puedes tocar el ídolo de Hakkar, que está detrás, en el agua. Con eso terminas una de las misiones del templo.",
        "Si te equivocas, te cae una maldición. Y no saltes al foso desde arriba, para ahorrarte la escalera. Lo que te vas a ahorrar es el resto de la mazmorra.",
        "En todo grupo hay alguien que dice: yo me sé el orden. Ese es el que trae la maldición.",
    ]},
    # ATLAS: Tanaris; la pirámide y la puerta: dos caminos, el goblin primero o Bly primero
    {"id": "p13", "post": 1.0, "frases": [
        "Número trece: Zul'Farrak. Aquí te puedes quedar sin jefe por hablar con la persona equivocada.",
        "Sobrevives a la batalla de la pirámide, junto al sargento Bly y su banda. Y el que te pide la misión es Bly. Así que todos corren a hablar con él.",
        "No lo hagas todavía. Primero habla con Weegli, el goblin. Es el de los explosivos, y es quien vuela la puerta.",
        "Si hablas antes con Bly, se pelean contigo. Todos. También el goblin. Lo matas, y la puerta se queda cerrada. Y detrás de esa puerta estaba el Jefe Ukorz Cabellarena.",
        "Ukorz suelta una espada que se junta con otra, y entre las dos forman una sola, de dos manos. Y tú te la pierdes por educado, por saludar primero al jefe.",
    ]},
    {"id": "critica", "post": 0.6, "frases": [
        "Una pausa, que llegó correo. Flownranger nos escribió en inglés. Dice que los tiempos de la voz están raros, y que así le cuesta trabajo escuchar.",
        "Flownranger, entraste a un canal en español, a exigir en inglés que pronunciáramos mejor. Es como regresar la sopa porque el mesero tiene acento.",
        "Este video trae su pista en inglés, en el engrane, abajo a la derecha. Es el secreto número veintiuno, y ni siquiera hay que matar a nadie. Si tú sí entendiste todo esto a la primera, suscríbete, que ya vas ganando.",
    ]},
    {"id": "p12", "post": 1.0, "frases": [
        "Número doce: Scholomance. Con dos jefes que tu tanque prefiere no mencionar.",
        "La primera es Jandice Barov. Su cámara está cerrada, y se abre con una antorcha, en la pared sur, abajo de la sala de las crías de dragón.",
        "Jandice se copia a sí misma. Márcala antes de empezar, porque después vas a tener una sala llena de Jandices, y a cinco personas pegándole a la que no es. Puede soltar una espada de dos manos que te cura con el daño que haces.",
        "El segundo es Kirtonos. Ese baja volando. Sales al balcón, pones Sangre inocente en el brasero, y esperas.",
        "Hay guías para tanques que enseñan a saltarse a Jandice, para acabar más rápido. Es como ir al cine, y salirte antes del villano, para agarrar buen lugar en el estacionamiento.",
    ]},
    {"id": "p11", "post": 1.0, "frases": [
        "Número once: el Bastión de Krol'dok, una de las mazmorras nuevas.",
        "A medio camino hay una fragua, con un ogro herrero que se llama Tunk. Una de cada dos veces suelta un molde. Y el molde inicia una misión.",
        "Se lo llevas a un herrero de tu facción, en los Claros del Río. Te pide cuatro cueros gruesos, y doce barras de hierro. Y él te hace una copia de la llave.",
        "Desde ese día, para ti la mazmorra tiene atajo.",
        "Casi nadie la tiene todavía, porque el molde parece basura de ogro. Ah, y otra cosa. En Krol'dok puedes ir montado. Adentro. Con techo y todo.",
        "Después de tantos años de bajarte del caballo en cada puerta, los ogros resultaron ser los más modernos.",
    ]},
    {"id": "p10", "post": 1.0, "frases": [
        "Número diez: la Cumbre superior de Roca Negra.",
        "Para entrar necesitas el Sello de ascensión. Es un anillo. Hace poco les conté que con que lo traiga uno del grupo, basta. Lo que no les conté es lo otro.",
        "El anillo llama a un dragón. Y el texto del objeto no lo dice.",
        "Te lo pones, llegas a la pelea contra Rend Puño Negro, y le das clic derecho. Entonces aparece Vaelastrasz, y cura a todo tu grupo.",
        "Un consejo: espera a que Rend se baje de su montura. En Classic, si lo llamabas antes, el dragón a veces se iba a otra sala.",
        "Casi todos abren la puerta, y guardan el anillo en el banco. Tienen un dragón en la bolsa, y lo usan de llavero.",
    ]},
    {"id": "p9", "post": 1.0, "frases": [
        "Número nueve: el Bancal del Creador, en el Cráter de Un'Goro.",
        "Al norte, pasando un edificio de los titanes, hay una zona de cascadas. Empiezo por lo útil. Para terminar la mazmorra te hace falta un panel azul, y está en la cueva que hay detrás de la cascada izquierda.",
        "Y ahora lo raro. En esa misma zona hay una reja, y está cerrada. Del otro lado se ve un portal. Pero no de mazmorra. De banda.",
        "¿Cuál banda? No se sabe. No hay anuncio, no hay nombre, no hay fecha. Hay un portal encendido, y una reja que no abre.",
        "Puede ser el plan de un parche futuro. O puede ser que alguien de Blizzard se fue a comer, y dejó la luz prendida.",
    ]},
    # ATLAS: Tierras Inhóspitas; medallón y bastón se juntan sobre la sala del mapa; la puerta de Hierraya se abre
    {"id": "p8", "post": 1.0, "frases": [
        "Número ocho: Uldaman. Y aquí el secreto lo tienes enfrente, y te saluda.",
        "Al principio hay tres enanos. Baelog, Eric el Veloz, y Olaf. Uno tira con arco, otro embiste con la cabeza, y el tercero trae un escudo.",
        "Son los protagonistas de The Lost Vikings, un juego que esta misma compañía sacó antes de Warcraft. Tres vikingos perdidos que nada más querían volver a su casa. No volvieron. Terminaron aquí.",
        "Por eso el escudo de Olaf hace lo que hacía en aquel juego: con él, caes más lento.",
        "Ahora, si eres de la Alianza, son tus amigos. Si eres de la Horda, son jefes, y los tienes que matar. A tres personajes con más años que el juego donde los matas.",
        "Y no te vayas sin abrir el cofre que cuidan. Tiene un medallón. Lo juntas con el bastón de Revelosh, el otro jefe, y con eso se abre la puerta de Hierraya.",
    ]},
    {"id": "p7", "post": 1.0, "frases": [
        "Número siete: el Bastión Faucenegra. Aquí el secreto es una planta, y tiene hambre.",
        "Está junto a un estanque, entre dos jefes, con un signo de interrogación azul. Es una planta carnívora. Y lo que come es Carne corrupta, que es justo lo que sueltan los monstruos de ahí.",
        "Un mercader te paga esa carne a dos de plata. Por eso todos la venden. Pero si se la das a la planta, mastica, lo piensa, y te escupe una vaina.",
        "Adentro casi siempre vienen hierbas de nivel alto. Y con suerte, una mascota: un retoño de azotador marchito. Y se repite, cuantas veces quieras.",
        "Josu nos contó que juntó cincuenta y cuatro oros en el nivel veinticinco, sin ponerse a farmear, recogiendo nada más las plantas que le quedaban de paso.",
        "Josu, gracias por el dato. Y cuando llegues a esta, ojo, que es al revés. Aquí la que recoge cosas de paso es la planta.",
    ]},
    {"id": "p6", "post": 1.0, "frases": [
        "Número seis: Profundidades de Roca Negra, y la Cámara Negra.",
        "Hay doce puertas chiquitas en la pared, y cada una se abre con una llave de las que sueltan los enanos. Casi todos abren dos o tres, con las que juntaron, y se van contentos.",
        "Junta doce. Ábrelas todas. Y entonces las estatuas de la sala despiertan.",
        "Cuando caen, entra el vigilante a ver qué está pasando. Y detrás de todo eso se abre una caja fuerte que no estaba. Adentro está El corazón de la montaña, que te pide una misión en Las Estepas Ardientes. Y una pieza azul al azar.",
        "Una de ellas es un anillo con doce de agilidad. Nos escribió alguien que dice: yo seré un cazador. Así, sin más, como quien anuncia su destino. Pues ese anillo es para ti, cazador.",
        "Y antes de irte, mira junto a la puerta. Hay un retrato. Se abre. Y detrás sale otro guardián, con la llave del arca grande. En esa cámara, hasta los cuadros traen botín.",
    ]},
    {"id": "p5", "post": 1.0, "frases": [
        "Número cinco: Stratholme.",
        "Cae el Barón Osahendido. Y los cinco miran lo mismo: si salió el caballo. No salió. Nunca sale. Y se van, sin voltear.",
        "Si voltean, verían que en la plaza se abrió una reja. Pasas, y hay otra. Esa no se abre. Pero al fondo, del otro lado, se alcanza a ver un portal de banda.",
        "Iba a ser la entrada de Naxxramas. Ese era el plan original: que la fortaleza de Kel'Thuzad se abriera por aquí, por la ciudad que él mismo condenó. Después cambiaron de idea, y la pusieron a flotar.",
        "El portal se quedó. Lleva más de veinte años esperando a cuarenta personas.",
        "Y tú, enojado, porque llevas tres corridas esperando un caballo.",
    ]},
    {"id": "p4", "post": 1.0, "frases": [
        "Número cuatro: La Ciudad Anegada. Esta mazmorra está hecha con una isla que borraron.",
        "En la versión alfa del juego, antes del estreno, había una isla al sur del mapa, la Isla de Gillijim. La quitaron, y nunca llegó a los jugadores. En Forever regresó, pero hundida, y con jefes adentro.",
        "Y uno de esos jefes no aparece solo. Al final del primer pasillo de los nagas, a la izquierda, hay un estanque. Métete.",
        "Nadas hasta una cámara redonda, con trols flotando. Son las ofrendas. Tienes que acabar con todas. Y cuando no queda ninguna, sale el Elemental primitivo.",
        "Trae una toga con quince de aguante, una capa, y un abalorio para los que lanzan hechizos. Lleva con qué respirar bajo el agua, porque a tu sanador también se le acaba el aire.",
        "Borraron la isla, la hundieron, y le escondieron un jefe. Hay gente que nada más no supera a su ex.",
    ]},
    {"id": "p3", "post": 1.0, "frases": [
        "Número tres: las Ruinas de Lordaeron. Dos jefes escondidos, y una cabeza con historia.",
        "En una casa quemada hay una chimenea. Se puede tocar. Salen cinco oleadas, y después Viktor, el Vil. Y en el patio hay una estatua, a la que le brillan los ojos. La tocas, tres oleadas, y sale El Abandonado.",
        "Ninguna de las dos trae un signo encima. Jonathan nos contó que muchas de las otras misiones las hizo gracias a un addon. Jonathan, gracias. Para esta, el addon eres tú: hay que andar tocando chimeneas.",
        "Ahora, la cabeza. Si eres de la Horda, el barón puede soltar una cabeza abominable. Y la cabeza inicia una misión. Un boticario te manda por el resto del cuerpo, que está colgado de un gancho en Entrañas.",
        "Lo juntas, y descubres de quién es. Othmar. El gran mariscal Garithos, de Warcraft tres. El que despreció tanto a los elfos de sangre, que los echó de la Alianza.",
        "Y aquí Kirebor se va a acomodar en su silla. Nos escribió que es Horda por los elfos de sangre, y que al final aprendió a odiar a la Alianza. Kirebor, tu motivo tiene nombre. Y ahora también tiene gancho.",
    ]},
    {"id": "p2", "post": 1.0, "frases": [
        "Número dos: la Prisión de Alcaz. Aquí lo más caro que puedes hacer es matar al primer jefe que ves.",
        "Apenas entras, está El interrogador. Ahí, a la mano. No lo mates todavía. Sigue hasta la última sala.",
        "En una celda hay un preso, el Mampostero Connery. Habla con él, y te da la misión. Ahora sí, regresas por El interrogador, le quitas la llave de los grilletes, y lo sueltas.",
        "A cambio te dice dónde escondió algo. En Arroyo de la Luna, en los Páramos de Poniente. En la posada, segundo piso, debajo de una tabla suelta del suelo. Hay una caja con documentos, y un mercader te la paga a veinticinco de oro.",
        "Hasta hace poco, había que volver a cruzar la prisión para hablar con él. Ahora, ya libre, te espera en la entrada. Sirve para las dos facciones, desde el nivel cuarenta y ocho.",
        "Por cierto. Una prisión en una isla, y un preso que se llama Connery. Es La Roca, la película. Frezzer nos contó que vio la de Warcraft dos veces, la segunda con su novia. Frezzer, para la tercera cita, esta. También sale gente encerrada, pero por gusto.",
        "Y antes de irte, mira en el suelo, junto al último jefe. Hay una nota perfumada. Habla de cierto rey que muchos creyeron que estaba preso ahí. Lo que dice, no te lo voy a contar. Es una carta privada.",
    ]},
    {"id": "p1", "post": 1.0, "frases": [
        "Y número uno. La Ciudad de Dalaran. El jefe más escondido de esta lista, porque la llave para verlo está en otra mazmorra.",
        "Empieza en el Castillo de Colmillo Oscuro. Matas a Arugal, y subes la escalera del fondo de su sala. Hay una mesa llena de frascos. Y ahí está el libro: el Tomo oscuro.",
        "No lo lleves todavía a Dalaran, que así no hace nada. Primero ve al Molino Ámbar, ahí mismo, en el Bosque de Argénteos. En la casa grande hay un cristal azul. Usas el libro junto al cristal, y se convierte en el Tomo de Dalaran.",
        "Ahora sí, a las cloacas. Pasas a Atrexis, el caballero de la Muerte, y cerca de la salida del drenaje hay un cuarto cuadrado. Vacío. Con un círculo pintado en el suelo.",
        "Ese cuarto lo ven todos. Dicen: qué raro, aquí no hay nada. Y siguen.",
        "Abres el libro encima del círculo. Y sale Lyn, el Ignorado.",
        "Puede soltar un escudo, unos guantes de cuero con nueve de agilidad, o una daga para quien lanza hechizos. Todo de nivel veintiocho, justo cuando más te sirve.",
        "Y lo bonito es que los tres lugares están en el mismo mapa. El castillo, el molino y las cloacas. Te puedes ir caminando de uno a otro. Nada más necesitas la llave de las cloacas, que sale de una misión, distinta para cada facción.",
        "Alejandro nos pidió que lo mencionáramos mientras escucha. Alejandro, buenas noches, o buenos días. Te guardé el lugar junto a Lyn, el Ignorado. Para que se sepa que aquí, a ti, no.",
        "El libro dice para qué sirve. Viene escrito ahí mismo, en su descripción. El secreto mejor guardado de Warcraft sigue siendo el de siempre: hay que leer.",
    ]},
    {"id": "cierre", "frases": [
        "Veinte mazmorras. Dos antorchas, dos portales que no abren, una planta con hambre, y un libro que seguramente ya borraste.",
        "Dime en los comentarios cuál hiciste primero. Y si conoces un secreto de mazmorra que no salió aquí, escríbelo. Los mejores van en la próxima lista, con tu nombre.",
        "Si vas a viajar por todas, te dejo aquí los doce atajos, para que no lo hagas a pie. Suscríbete, y nos vemos en la próxima crónica. Nos vemos en Azeroth.",
    ]},
]

# Coordenadas ESCRITAS en la placa de cada puesto (nunca en la voz)
PLACAS = {
    "p20": [("Salón de Señores Feudales · Forjaz", "43.5, 52.0 · Nv 13-20")],
    "p19": [("Cuevas de los Lamentos · Los Baldíos", "46.0, 36.3 · Nv 15-24")],
    "p18": [("Cavernas de Brazanegra · Vallefresno", "14.5, 14.6 · Nv 24-32")],
    "p17": [("Sitio de Excavación · Los Humedales", "camino en 53.9, 65.4 · Nv 26-33")],
    "p16": [("Monasterio Escarlata, Catedral · Claros de Tirisfal", "85.1, 31.4 · Nv 38-46")],
    "p15": [("Cumbre inferior de Roca Negra · Las Estepas Ardientes", "33.0, 25.2 · Nv 55-60")],
    "p14": [("Templo de Atal'Hakkar · Pantano de las Penas", "77.3, 35.9 · Nv 50-60")],
    "p13": [("Zul'Farrak · Tanaris", "38.7, 19.9 · Nv 44-54")],
    "p12": [("Scholomance · Tierras de la Peste del Oeste", "69.0, 73.0 · Nv 58-60")],
    "p11": [("Bastión de Krol'dok · Claros del Río", "37.5, 37.5 · Nv 40-47"), ("Alphonse Dumas · Alianza", "64.4, 82.1"), ("Kreza Espinoscura, Rog'mar · Horda", "59.9, 45.9")],
    "p10": [("Cumbre superior de Roca Negra", "33.0, 25.2 · Nv 59-60")],
    "p9": [("El Bancal del Creador · Cráter de Un'Goro", "48.1, 6.1 · Nv 58-60")],
    "p8": [("Uldaman · Tierras Inhóspitas", "44, 12 · Nv 41-51")],
    "p7": [("Bastión Faucenegra · Azshara", "38.7, 33.4 · Nv 55-60")],
    "p6": [("Profundidades de Roca Negra · La Garganta de Fuego", "27.1, 72.5 · Nv 52-60")],
    "p5": [("Stratholme · Tierras de la Peste del Este", "26.1, 10.4 · Nv 58-60")],
    "p4": [("La Ciudad Anegada · Vega de Tuercespina", "21.4, 27.9 · Nv 35-42")],
    "p3": [("Ruinas de Lordaeron · Claros de Tirisfal", "72.4, 11.6 · Nv 15-22"), ("El cuerpo · Entrañas", "46.0, 62.1")],
    "p2": [("Prisión de Alcaz · Marjal Revolcafango", "75.5, 13.7 · Nv 48-55"), ("Posada de Arroyo de la Luna · Páramos de Poniente", "43.4, 67.8")],
    "p1": [("Castillo de Colmillo Oscuro", "44.5, 68.0"), ("Molino Ámbar, casa grande", "63.4, 64.3"), ("Cloacas de Dalaran", "69.3, 45.6 · Nv 28-35")],
}

TRANSICIONES = [("continua", 0.1)] * (len(ESCENAS) - 1)

LYRIA = dict(   # OST del juego con musica_wow.py (§R19): nunca Lyria
    estilo="Epic fantasy orchestral underscore, instrumental only, no vocals.", escenas={},
    tramos=[(['gancho'], 'Legends of Azeroth'), (['p20'], 'Dun Morogh'), (['p19'], 'Mulgore'), (['p18'], 'Vallefresno'), (['p17'], 'Humedales'),
            (['p16'], 'Trabalomas'), (['p15'], 'Garganta de Fuego'), (['p14'], 'Feralas'), (['p13'], 'Tanaris'), (['critica'], 'Posada'),
            (['p12'], 'Trabalomas'), (['p11'], 'Humedales'), (['p10'], 'Garganta de Fuego'), (['p9'], 'Feralas'), (['p8'], 'Dun Morogh'),
            (['p7'], 'Vallefresno'), (['p6'], 'Garganta de Fuego'), (['p5'], 'Trabalomas'), (['p4'], 'Feralas'), (['p3'], 'Orgrimmar'),
            (['p2'], 'Elwynn'), (['p1'], 'Legends of Azeroth'), (['cierre'], 'Legends of Azeroth')],
)

PROFETA = "HNSF1CTQmub252yhXROX"   # una sola voz en todo el video
VOZ_POR_FRASE = {f"{_e['id']}_{_i}": PROFETA for _e in ESCENAS for _i in range(len(_e["frases"]))}
