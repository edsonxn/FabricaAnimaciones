# -*- coding: utf-8 -*-
"""GUION v1 (12-dic-2026) — «15 TRUCOS para subir del 30 al 50 RÁPIDO en WoW Forever» (Crónicas de Warcraft).
Datos: SOLO videos/_investigacion_wow_16dic.md + canales/formula/cronicas_warcraft.md § FÓRMULA VIGENTE (12-dic).
Voz: UNA, el Profeta (plano; solo [deadpan] y [short pause]). Atemporal (nunca la fecha de salida); nunca «Classic».
R22: sin «según» ni nombres de creadores. PAUSA DE ORO: el video no promete oro.
CUENTA REGRESIVA 15→1 de TRUCOS (no zonas: no repetir RUTA 1-60, ERRORES 30-60 ni FARMEOS 30-50).
Overgear /10 (coaching) tras el n.º 13 (~min 4), entrada nueva («por qué tardas en matar»); nunca «sáltate el grind» ni
«subir es aburrido»; sin tier list ni «mejor clase». Guerrero = ajuste ANUNCIADO (n.º 9). Escudos: solo %.
COMENTARIOS (≤ 10 días al 12-dic, texto real cotejado en canales/comentarios/cronicas_warcraft.json):
gracias → p15 @poxe9768 (UgzSiYP6C0fHF7T7DRt4AaABAg) · p10 @Tamurah1 (UgwXKCq_Gt1A8frxRFp4AaABAg) · p6 @alexramos-qg9bz
(UgxCsEPflGYnQPRkp2d4AaABAg) · p3 @sskilld9620 (UgyKuFUynsPBtymk26Z4AaABAg). Peticiones con broma amable → p14 @EternalOracle23
(UgwSx9F_KGyyNc-AucF4AaABAg) · p12 @fermedroj (UgxR8mvrFF397BlVSAd4AaABAg). Críticas con burla (solo su lógica) → p9
@alexsaenz233 (UgwfEz8ZQt1JG33G9y54AaABAg) · p2 @setgold1 (UgxO35-pfXYQH11UG7h4AaABAg; solo contra «ni has jugado»).
"""
TITULO = "15 TRUCOS para subir del 30 al 50 RÁPIDO en WoW Forever"
ARCHIVO = "wow_16dic"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ_APPLIO = dict(tts_voice="es-MX-JorgeNeural", rvc="RemyOriginal", pitch=0, rate=0)
VOZ_REMY_ELEVEN = "sm2N86ydG2QhV8LIVa9b"   # clon en ElevenLabs de la voz Applio (cuenta 3; la 2 tiene otro id y el pago fallido)
VOZ = dict(motor="elevenlabs", voice_id=VOZ_REMY_ELEVEN, modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"), por_cuenta={2: "Syrb04Gbt8V9UQZNUAmw", 3: VOZ_REMY_ELEVEN, 4: "85fXV7fDzTkc42RZ8wJT"},
           ajustes_por_voz={"HNSF1CTQmub252yhXROX": dict(sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer",
                                                                       "happy", "mischiev", "giggl", "joy"))},
           referencia=r"C:\chatterbox_voices\RemyOriginal_applio.wav")

FONETICA = {}   # ElevenLabs: escritura normal
CER_MAX_POR_FRASE = {"p15_6": 0.029, "p12_5": 0.038, "p12_6": 0.013, "p10_6": 0.034, "p5_1": 0.041, "p5_2": 0.035, "p5_4": 0.019, "p3_6": 0.088, "p3_7": 0.038, "p2_2": 0.05, "p2_6": 0.024, "p1_2": 0.025, "p1_3": 0.038, "cierre_3": 0.046}   # 12-dic: falsas alarmas revisadas una a una (nombres y cifras en dígitos)
TAIL_MAX_POR_FRASE = {"overgear_0": 1.1, "p12_6": 1.1, "p3_4": 1.1, "p1_3": 1.1}   # 12-dic: la voz acaba justo en el corte (RMS final < 0.005)

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={"scene-068": (0.05, 0.05, 0.05, 0.05), "scene-069": (0.05, 0.05, 0.05, 0.05), "scene-071": (0.05, 0.05, 0.05, 0.05),
                 "scene-122": (0.13, 0.13, 0.13, 0.13)},  # franjas laterales medidas con cropdetect (13-dic)
    # clips SOLO del juego original o de Forever (R61): fuera expansiones, retail, SoD y servidores privados
    # 9-dic: canales con cara de streamer, avatar o rótulos propios encima en TODO el video (revisión de las hojas de medios)
    yt=dict(sufijo="World of Warcraft", min_s=90, max_min=240, alto=1080,
            evitar_canales=["Bulwark", "BulwarkTTV", "Unoptimized Builds", "Mobalytics and Crix", "Respawn Report", "ogrezquest", "Azeroth After Dark", "Good Game Azeroth", "DoubleZug", "MyBigBlaze", "Guzu", "Ryan Geldun", "Medieval Marty", "Injected Clarity", "Recoil Mojo", "Combats Gaming Den", "Saltii", "MrGM", "WoW Forever Insider", "QualityGameGuides", "BenjaTheMaker", "Chase Sommer", "WowItsHard", "Dalo", "OneAzerothTV", "Burnout Dad", "QBREZGAME", "WiseWizard", "Pixel & Profit", "Frostadamus", "Xaryu", "Kaghoegaming", "Nightman", "The Noticer",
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
    # ---------- GANCHO (Atlas: las mazmorras del tramo en el mapa) ----------
    {"id": "gancho", "pre": 0.3, "frases": [
        "Cada bicho que matas dentro de una mazmorra de World of Warcraft Forever da ahora un cincuenta por ciento más de experiencia que al principio.",
        "Pero si metes a tu amigo de nivel sesenta para que te ayude, nadie del grupo gana ni un solo punto.",
        "Y del nivel treinta al cincuenta hay un millón ochocientos siete mil puntos de experiencia: tres veces y media todo lo que hiciste del uno al treinta, y casi la mitad de todo el juego.",
        "En ese tramo, Blizzard cambió media docena de reglas que lo acortan. O que lo alargan, si no las conoces.",
        "Son quince trucos para subir del treinta al cincuenta más rápido, de menos a más importante.",
        "[short pause] Y el número uno no es un sitio secreto: es algo que casi todos hacen, pero mal.",
    ]},

    # ---------- N.º 15: EL GRUPO NO REPARTE LA ENTREGA ----------
    {"id": "p15", "post": 1.5, "frases": [
        "Número quince: el grupo no te roba la experiencia de las misiones.",
        "Cuando matas en grupo, la experiencia de cada bicho se reparte. En un grupo de cinco, cada uno se lleva la quinta parte, con un pequeño extra por ir acompañado: un bicho que da cien, te deja veintiocho.",
        "Pero entregar una misión no se reparte. Cada uno cobra la misión entera, vaya solo o con cuatro más.",
        "Así que el grupo se arma para las misiones de élite y para las de matar tantos de algo: ahí lo que pesa es la entrega, y cinco matan más rápido que uno.",
        "Y en una misión de élite, el grupo no es un lujo: un élite de tu nivel tiene varias veces la vida de un bicho normal. Ir solo te cuesta tres viajes al ángel y media hora de tu vida.",
        "Para las de recoger objetos, mejor solo. Cada uno necesita los suyos, y cinco personas esperando la misma caja no es un grupo: es una fila.",
        "poxe escribió: gracias por enseñarnos a los nuevos.",
        "Gracias a ti, poxe. Y este va para los nuevos: el grupo no es para que te carguen, es para que la misión llegue antes.",
    ]},

    # ---------- N.º 14: ELIXIRES DE 1 H ----------
    {"id": "p14", "post": 1.5, "frases": [
        "Número catorce: los elixires de media hora ahora duran una.",
        "Blizzard sacó un ajuste con una meta que escribió tal cual: mejorar el leveo sin dar más poder al sesenta.",
        "Y una de sus líneas dice que todos los elixires de estadística que duraban treinta minutos pasan a durar una hora.",
        "En el juego original, el Elixir de la mangosta o el Elixir de sabiduría duraban media hora, y quien subía con ellos se pasaba la tarde abriendo la bolsa.",
        "Del treinta al cincuenta eso significa un elixir por cada hora de juego, no dos. La mitad de frascos, la mitad de viajes a la subasta y la mitad de veces que se te olvida tomarlo.",
        "Y no son de adorno: un elixir de agilidad o de fuerza del tramo te suma veinticinco puntos. Del treinta al cincuenta eso se nota en cada pelea, sobre todo ahora que los enemigos pegan más.",
        "Y la Alquimia sale más barata: varias recetas piden uno o dos materiales menos.",
        "EternalOracle23 pidió una guía de eso que se hace cada cuatro días con las profesiones.",
        "Queda anotado. [deadpan] Mientras tanto, con los elixires de una hora ya tienes algo que hacer cada sesenta minutos.",
    ]},

    # ---------- N.º 13: BRUJO, DRENAR VIDA ----------
    {"id": "p13", "post": 1.5, "frases": [
        "Número trece, si juegas brujo: el Drenar vida que usas del treinta al cuarenta y cinco ahora cura veinte por ciento más.",
        "Ese mismo ajuste subió un veinte por ciento los cuatro primeros rangos del Drenar vida. Y el cuarto rango se aprende al treinta y ocho.",
        "El tercer rango, el del nivel treinta, también entra. Así que del treinta al cuarenta y cinco, cada Drenar vida que canalizas te devuelve una quinta parte más de lo que te devolvía antes.",
        "El quinto, el del cuarenta y seis, solo sube un nueve. El Drenar vida que más mejoró es justo el que usas en este tramo.",
        "En la práctica, el brujo de estos niveles para menos a comer. Cada pelea termina con más vida, y la siguiente empieza antes.",
        "Y el tiempo que no pasas sentado comiendo es tiempo que pasas subiendo. [deadpan] Que comer está bien. Pero no veinte veces por hora.",
    ]},

    # ---------- OVERGEAR /10 (tras el n.º 13, ~min 4; ningún comentario pegado) ----------
    {"id": "overgear", "post": 2.6, "frases": [
        "Y si aun con un Drenar vida más fuerte cada pelea te dura el doble que a los demás, el problema casi nunca es la zona: es lo que haces en esos segundos. Para eso existe el patrocinador de hoy.",
        "Este video lo patrocina Overgear, con su coaching para World of Warcraft Forever.",
        "Son sesiones individuales por horas, por voz o por texto, y el que juega eres tú, con tu personaje, todo el tiempo.",
        "Un coach te ve jugar y te dice por qué tardas en matar: qué botón sobra, cuál llega tarde y cuándo estás perdiendo vida o maná sin darte cuenta.",
        "Y lo hace con el juego como está hoy, con los ajustes de clase más recientes ya puestos.",
        "Del treinta al cincuenta, cada segundo que le quitas a una pelea se repite cientos de veces. Es la forma de subir mejor y más rápido sin cambiar de ruta.",
        "Si reservas dos horas o más, ahorras un cinco por ciento, con reembolso en cada pedido.",
        "El enlace está en la descripción, y hay un código para ti.",
        "Usa el código CRONICAS10 y te llevas un diez por ciento de descuento.",
    ]},

    # ---------- N.º 12: VENDAS, COMIDA Y POCIONES +25 % ----------
    {"id": "p12", "post": 1.5, "frases": [
        "Número doce: las vendas, la comida y las pociones curan un veinticinco por ciento más. Y las bebidas devuelven un veinticinco por ciento más de maná.",
        "Blizzard lo hizo a la vez que subió un veinte por ciento el daño de los enemigos del mundo. Te pegan más, pero te curas más rápido entre pelea y pelea.",
        "La Venda de tejido mágico gruesa, que pide Primeros auxilios en ciento setenta y cinco, ahora cura mil trescientos ochenta y cuatro puntos en ocho segundos.",
        "Ocho segundos con una venda contra casi medio minuto comiendo. Del treinta al cincuenta, eso se repite después de cada pelea.",
        "Y lo que más se nota es en las bebidas: el mago, el sacerdote y el brujo pasan menos tiempo bebiendo, porque cada sorbo devuelve una cuarta parte más de maná.",
        "fermedroj preguntó por el mejor sitio para el cazador que ahora pelea cuerpo a cuerpo con dos armas y desuello.",
        "Esa guía te la debemos, fermedroj. Mientras tanto, este punto es para ti: si peleas cuerpo a cuerpo, los golpes te los llevas tú, no tu mascota. Lleva vendas.",
    ]},

    # ---------- N.º 11: SACERDOTE, PALABRA DE PODER: ESCUDO ----------
    {"id": "p11", "post": 1.5, "frases": [
        "Número once, si juegas sacerdote: la Palabra de poder: escudo absorbe un treinta por ciento más hasta el nivel cuarenta y uno.",
        "El mismo ajuste del leveo subió un treinta por ciento los seis primeros rangos del escudo. El quinto se aprende al treinta y el sexto al treinta y seis.",
        "Del cuarenta y dos al cuarenta y siete, el rango siete sube un veinte. Y del cuarenta y ocho en adelante, solo un quince.",
        "O sea, el escudo que más mejoró es el que tienes del treinta al cuarenta y uno. Justo el tramo donde el sacerdote sufre más, antes de la Forma de las Sombras.",
        "Traducido: el sacerdote que sube en solitario se pone el escudo, mata con la varita o con las sombras, y casi no toca su barra de vida.",
        "Menos daño recibido es menos tiempo bebiendo. Y el sacerdote de estos niveles bebe mucho.",
    ]},

    # ---------- N.º 10: LEGADO (GASTRONOMÍA, PERMANENCIA, MÉDICO DE CAMPO) ----------
    {"id": "p10", "post": 1.5, "frases": [
        "Número diez: tres ventajas de Legado que casi nadie elige para subir.",
        "El Legado es lo que tu cuenta va ganando con cada personaje, y se reparte en ventajas. La mayoría se van a lo de siempre: más descanso o más velocidad. Pero hay tres que trabajan para ti sin que te des cuenta.",
        "Gastronomía hace que la comida dure un treinta y tres por ciento más. Y la comida cocinada de Forever sube un cinco por ciento la experiencia por muertes mientras dura.",
        "Más minutos con la comida puesta son más minutos con ese cinco por ciento encima.",
        "Permanencia alarga un cincuenta por ciento los beneficios de descansar en un campamento y los bufos largos de grupo.",
        "Y Médico de campo le quita cinco segundos a la espera entre venda y venda, por cada rango. Se nota justo con las vendas del número doce.",
        "Tamurah escribió un comentario completo, de dos palabras: te quiero.",
        "[deadpan] Gracias, Tamurah. Es el comentario más corto que hemos recibido, y el único que nadie ha podido corregir.",
    ]},

    # ---------- N.º 9: GUERRERO (AJUSTE ANUNCIADO) ----------
    {"id": "p9", "post": 1.5, "frases": [
        "Número nueve, si juegas guerrero: Blizzard anunció un ajuste que cambia dos botones que usas del cuarenta en adelante.",
        "El Golpe mortal, el talento de Armas del nivel cuarenta, pasa de hacer el cien por ciento del daño del arma al ciento cincuenta.",
        "Y el Golpe de lanza, un talento propio de Forever, ya no cuesta quince de ira: ahora la genera.",
        "El Golpe de lanza hace el setenta y cinco por ciento del daño del arma, y el setenta y cinco por ciento más contra gigantes, dragonantes y enemigos montados. Y ahora, en vez de vaciarte la barra, te la llena.",
        "Para Furia, Enfurecer pasa a activarse también con los golpes normales que recibes, no solo con los críticos.",
        "Para el guerrero que sube, esto significa menos tiempo esperando ira al empezar la pelea. Y el guerrero de estos niveles se pasa media vida esperando ira.",
        "alexsaenz escribió que hacer la rotación es tan fácil como ver o leer guías gratis por internet.",
        "[deadpan] Claro, alex. Y todas esas guías gratis de guerrero escritas antes de este ajuste te dicen que el Golpe de lanza cuesta ira.",
        "Gratis, sí. Al día, no tanto. La rotación no se aprende una vez: se vuelve a aprender cada vez que Blizzard toca un número.",
    ]},

    # ---------- N.º 8: EL AGUANTE AHORA VALE 15 ----------
    {"id": "p8", "post": 1.5, "frases": [
        "Número ocho: el Aguante ahora da quince puntos de vida por punto, no diez.",
        "Blizzard calculó que los personajes que suben tienen alrededor de un veinticinco por ciento más de vida con este cambio.",
        "Eso cambia qué verde te pones. Un objeto con aguante rinde ahora la mitad más de vida que en el juego original.",
        "Y como los enemigos del mundo pegan un veinte por ciento más, esa vida extra es la diferencia entre encadenar dos bichos o ir corriendo al ángel.",
        "Y el cambio no es pequeño: un objeto verde con quince de aguante eran ciento cincuenta puntos de vida. Ahora son doscientos veinticinco.",
        "Del treinta al cincuenta, cuando dudes entre dos objetos del mismo nivel, el que trae aguante casi siempre te deja pelear más y descansar menos.",
    ]},

    # ---------- N.º 7: MAGO (BARRERA DE HIELO, ESCUDO DE MANÁ, RESGUARDOS) ----------
    {"id": "p7", "post": 1.5, "frases": [
        "Número siete, si juegas mago: el ajuste del leveo está hecho para tus niveles.",
        "La Barrera de hielo, el talento de Escarcha que se aprende al cuarenta, absorbe un veinte por ciento más en sus dos primeros rangos: los dos que vas a tener del cuarenta al cincuenta y uno.",
        "El Escudo de maná sube otro veinte por ciento hasta el rango cuatro, el del cuarenta y cuatro.",
        "El rango tres se aprende al treinta y seis, así que todo el tramo lo pasas con un Escudo de maná que aguanta una quinta parte más.",
        "Y los Resguardos contra el Fuego y contra la Escarcha absorben un treinta por ciento más en los rangos que usas hasta el cincuenta.",
        "La Barrera de hielo de Forever, además, te sube un quince por ciento el daño de Escarcha durante un minuto, y se puede volver a usar cada treinta segundos.",
        "En resumen: el mago que junta tres bichos y los congela ahora aguanta más el error. [deadpan] Que, seamos honestos, es casi siempre.",
    ]},

    # ---------- N.º 6: 5 MAZMORRAS POR HORA ----------
    {"id": "p6", "post": 1.5, "frases": [
        "Número seis: solo puedes entrar o reiniciar mazmorras cinco veces por hora. Blizzard lo bajó de diez a cinco.",
        "Si repites un ala del Monasterio Escarlata y alguien reinicia por cada pequeño fallo, a la cuarta vez el juego te deja en la puerta.",
        "Cinco entradas por hora es una cada doce minutos de media. Así que el grupo que repite una mazmorra tiene que entrar, terminar y salir sin prisas inútiles.",
        "El truco es simple: grupo fijo, nadie se va a mitad, y nadie reinicia porque se le escapó un bicho.",
        "alexramos escribió: chingón el video, trucazos.",
        "Gracias, alex. Este es de los trucazos que no se ven, hasta que el juego te deja afuera con el grupo armado.",
    ]},

    # ---------- N.º 5: MISIONES DE MAZMORRA EN DALARAN Y MULGORE ----------
    {"id": "p5", "post": 1.5, "frases": [
        "Número cinco: las misiones de las mazmorras ya no se buscan en la puerta. En Forever hay quien te las da todas juntas.",
        "En la Alianza, el Archimago Lan'dalock, en Dalaran, da misiones para mazmorras de todo el mapa, incluidas Zahúrda Rajacieno y Zul'Farrak.",
        "En la Horda, Mazu'kon, en Mulgore, hace lo mismo. Por ejemplo, la misión de traer la Cabeza de Zum'rah, el Médico brujo de Zul'Farrak.",
        "Una mazmorra sin sus misiones es solo media mazmorra. Con ellas, cada jefe que matas paga dos veces: lo que suelta, y lo que cobras al volver.",
        "Y no son las únicas. En Ventormenta, el arzobispo Benedictus te da Trae la Luz, para Zahúrda Rajacieno, pero no te la da antes del nivel treinta y nueve. Si llegas antes, vuelve después.",
        "Mazu'kon también te pide un ídolo gurubashi antiguo que se consigue dentro de La Ciudad Anegada. Una misión más para una mazmorra que quizá ibas a hacer de todos modos.",
        "Pasa por Dalaran o por Mulgore antes de cada mazmorra nueva. Son cinco minutos de vuelo, y la diferencia se cuenta en niveles.",
    ]},

    # ---------- N.º 4: EL AMIGO DE 60 = 0 XP ----------
    {"id": "p4", "post": 1.5, "frases": [
        "Número cuatro: el amigo de nivel sesenta ya no te sube. Te frena.",
        "Blizzard lo cambió así: si un enemigo de mazmorra es demasiado fácil para cualquiera del grupo, nadie del grupo gana experiencia por matarlo.",
        "Ni tú, ni tus amigos de tu nivel. Cero puntos.",
        "Y no es solo el de sesenta: basta con que un enemigo sea demasiado fácil para uno solo del grupo. Un nivel cincuenta en Cementerio ya le quita la experiencia a todos.",
        "Así que el clásico «te paso por la mazmorra en diez minutos» ahora te da el botín y te quita lo único que venías a buscar.",
        "Tu amigo de sesenta puede ayudarte de otra forma: con oro, con bolsas o con un consejo. [deadpan] O quedándose fuera.",
    ]},

    # ---------- N.º 3: EL DESCANSO SOLO DUPLICA MUERTES ----------
    {"id": "p3", "post": 1.5, "frases": [
        "Número tres: la experiencia de descanso solo duplica lo que ganas matando. Por eso conviene gastarla donde más se mata.",
        "Se acumula en posadas, en capitales y en la Bolsa de dormir: el cinco por ciento de un nivel cada ocho horas, hasta un nivel y medio de tope.",
        "Llenarlo tarda unos diez días sin jugar ese personaje. Por eso tener un segundo personaje ayuda: mientras juegas con uno, el otro se queda descansando en la posada.",
        "Pero no duplica las misiones ni la exploración. Si la gastas entregando misiones, se queda casi entera.",
        "La jugada es combinarla con lo que ahora más paga por muerte: las mazmorras. Llegas descansado, entras, y cada bicho te da el doble, encima del cincuenta por ciento extra.",
        "Al nivel cuarenta, un descanso lleno son ciento treinta y seis mil puntos de experiencia de regalo. Y casi nadie los gasta donde rinden.",
        "sskilld escribió: buen video.",
        "Gracias por escribirlo. Dos palabras, y las dos ciertas. [deadpan] Este punto también lo es.",
    ]},

    # ---------- N.º 2: MONTURA DEL 40 GRATIS ----------
    {"id": "p2", "post": 1.5, "frases": [
        "Número dos: al cuarenta, la montura te sale gratis. Lo que pagas es la equitación.",
        "La misión Aprendiendo a andar te lleva con el instructor de tu raza. Entrenas Aprendiz jinete por cien de oro, o noventa si eres Honorable con tu ciudad, y la primera montura te la regalan.",
        "La montura va un sesenta por ciento más rápido. Eso es un treinta y siete y medio por ciento menos de tiempo en cada camino que haces a pie.",
        "Del cuarenta al cincuenta, entre misión y misión, es probablemente el mayor ahorro de tiempo que vas a comprar en todo el juego.",
        "Y si eres cielonato, Blizzard arregló hace poco el descuento: ahora también te llega el diez por ciento de Honorable.",
        "setgold escribió que ni hemos jugado Forever, porque la equitación vale novecientos y la montura te la regalan.",
        "[deadpan] setgold, lo que te regalan es la montura del cuarenta, la de este punto. Los novecientos son la equitación del sesenta con Honorable.",
        "Y eso ya lo dijimos en el video del oro al sesenta: unos novecientos con Honorable. Lo dijimos nosotros, los que no hemos jugado.",
    ]},

    # ---------- N.º 1: UNA PASADA COMPLETA POR MAZMORRA ----------
    {"id": "p1", "post": 1.5, "frases": [
        "Y número uno: una pasada completa por cada mazmorra de tu rango, con todas sus misiones y con gente de tu nivel.",
        "Desde que Blizzard subió un cincuenta por ciento la experiencia por muerte dentro de las mazmorras, matar ahí dentro vuelve a pagar.",
        "Del treinta al cincuenta tienes las cuatro alas del Monasterio Escarlata, del Cementerio a la Catedral, luego Zahúrda Rajacieno, Uldaman, y Zul'Farrak a partir del cuarenta y cuatro.",
        "Los jugadores que han medido una pasada completa por Zul'Farrak, con sus misiones, hablan de unos ciento cuarenta mil puntos de experiencia. Al cuarenta y seis, eso es más de un nivel entero.",
        "Y las mazmorras de este tramo no se endurecieron: Blizzard subió el daño de los enemigos en las mazmorras de nivel cincuenta o más, pero dejó intactas las de menor nivel.",
        "Pero ojo con lo que casi todos hacen mal: repetir la misma mazmorra veinte veces. Aun con el cincuenta por ciento, misionar sigue rindiendo, y el límite de cinco por hora te frena.",
        "Una mazmorra repetida da cada vez menos misiones, y misiones es lo que más paga. Por eso la segunda pasada vale menos que la primera, y la décima casi nada.",
        "La fórmula es otra: llegas con el descanso lleno, con las misiones de Dalaran o de Mulgore, con un grupo de tu nivel y sin el amigo de sesenta. Haces la pasada entera, y vuelves a la zona.",
        "Una pasada bien hecha por cada mazmorra del tramo vale más que diez mal hechas en la misma.",
    ]},

    # ---------- CIERRE ----------
    {"id": "cierre", "frases": [
        "Quince trucos, del treinta al cincuenta, para subir mejor y más rápido: el tiempo que casi todos pierden sin darse cuenta.",
        "Todos los comentarios se leen. Cuéntame cuál de estos ya usabas, y cuál te habría ahorrado una semana.",
        "Si esta lista te acerca al cincuenta, suscríbete y compártela con tu hermandad.",
        "[deadpan] Y si tu amigo de sesenta se ofrece a pasarte Zul'Farrak, dale las gracias. Y luego dile que no.",
        "Nos vemos en la próxima crónica. Y nos vemos en Azeroth.",
    ]},
]

TRANSICIONES = [("continua", 0.1)] * (len(ESCENAS) - 1)

LYRIA = dict(
    estilo="Epic fantasy orchestral underscore like a classic high-fantasy MMORPG soundtrack, instrumental only, no vocals.",
    escenas={},
    tramos=[   # OST de WoW por lo que se VE en cada truco (12-dic; temas en audio/wow, cada tramo <= 175 s)
        (['gancho'], 'Legends of Azeroth'),
        (['p15'], 'Trabalomas'),                 # grupo en misiones de élite
        (['p14'], 'Ventormenta'),                # capital: Alquimia y subasta
        (['p13'], 'Bosque del Ocaso'),           # brujo
        (['overgear'], 'Posada'),
        (['p12'], 'Humedales'),
        (['p11'], 'Tierras del Interior'),
        (['p10'], 'Feralas'),                    # campamento y comida
        (['p9'], 'Baldíos'),                     # guerrero
        (['p8'], 'Tanaris'),
        (['p7'], 'Trabalomas'),
        (['p6'], 'Bosque del Ocaso'),            # Monasterio Escarlata
        (['p5'], 'Mil Agujas'),                  # Mulgore, Zahúrda Rajacieno
        (['p4'], 'Garganta de Fuego'),
        (['p3'], 'Ventormenta'),                 # posada y capital
        (['p2'], 'Baldíos'),                     # la primera montura
        (['p1'], 'Tanaris'),                     # Zul'Farrak
        (['cierre'], 'Legends of Azeroth'),
    ],   # OST de WoW por zona: se llena al cerrar el guion (cada tramo <= 175 s)
    reemplazos={"overgear": dict(archivo=r"medios\_overgear\musica_promo.mp3", desde=0.3, db=0, cruce=1.5)},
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

