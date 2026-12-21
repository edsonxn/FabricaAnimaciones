# -*- coding: utf-8 -*-
"""GUION v1 (16-dic-2026) — «15 REGLAS para SOBREVIVIR al Hardcore de WoW Forever» (Crónicas de Warcraft).
Datos: reglas oficiales worldofwarcraft.blizzard.com/news/24319210 (16-dic) · hotfix 1-dic (us.forums.blizzard.com/en/wow/p/31138095) ·
cifras de Blizzard del Hardcore de 2023 (outof.games/news/6698, 6578; mmobomb first-week) · registros de la comunidad >1 M
(conquestcapped.com/guides/wow-forever/hardcore-dangerous-zones, 9-dic) · nombres de Wowhead Classic ES (16-dic).
Toda cifra de «aquel primer Hardcore» es de 2023 y se dice así; nunca como dato de Forever. Atemporal: sin la fecha de salida.
Voz: UNA, el Profeta (plano). R22: sin «según». SIN Overgear (campaña 3 cerrada). PAUSA DE ORO.
Retención (análisis 16-dic): promesa con número en 20 s; sin bloque de reglas; comentarios dentro de su ítem; cierre corto.
COMENTARIOS (≤ 10 días al 21-dic = desde el 11-dic; texto real en canales/comentarios/cronicas_warcraft.json):
gracias → p14 @javierfuentesrodriguez7045 (Ugx49E7siBwDjkfU2r94AaABAg) · p11 @Tu.gnomo.favorito (UgzfeaAq_fXt4uNmRNN4AaABAg) ·
p7 @ValentinCabreraDelgado (UgyDYtCJ_uWgwbXlLYB4AaABAg) · p6 @shukenzeleider (Ugy18BRABolyX834gaJ4AaABAg).
Pregunta con respuesta amable → p5 @Rykant (UgyuZtXv7-NpQbF79oh4AaABAg).
Críticas con burla (solo su lógica) → p11 @Binchilling575 (UgwMjG7iWOMWBHFdz-94AaABAg) · p2 @Maironqt (Ugxi-k2Lw9baH24ONOl4AaABAg).
"""
TITULO = "15 REGLAS para SOBREVIVIR al Hardcore de WoW Forever"
ARCHIVO = "wow_hardcore_reglas"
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
# 16-dic: oídas en eval.json; Whisper escribe cifras, nombres (Woe, MacGora, Kobolds, Elwin) y nicks distinto; el texto se dice bien
CER_MAX_POR_FRASE = {"gancho_4": 0.06, "p13_3": 0.06, "p12_1": 0.06, "p11_5": 0.06, "p11_6": 0.06, "p11_7": 0.06, "p9_3": 0.06, "p9_4": 0.06, "p7_1": 0.06, "p6_1": 0.06, "p6_2": 0.06, "p6_6": 0.06, "p2_3": 0.06, "p2_4": 0.06, "p2_8": 0.06, "p1_0": 0.06}
TAIL_MAX_POR_FRASE = {"p7_1": 1.2}   # 16-dic: habla hasta el último cuadro (ElevenLabs), CER 0

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={"scene-066": (0.09, 0.09, 0.09, 0.09), "scene-068": (0.09, 0.09, 0.09, 0.09), "scene-072": (0.09, 0.09, 0.09, 0.09), "scene-074": (0.09, 0.09, 0.09, 0.09), "scene-113": (0.125, 0.125, 0.125, 0.125), "scene-116": (0.125, 0.125, 0.125, 0.125), "scene-119": (0.05, 0.05, 0.05, 0.05), "scene-120": (0.05, 0.05, 0.05, 0.05), "scene-007": (0.125, 0.125, 0.125, 0.125), "scene-096": (0.125, 0.125, 0.125, 0.125), "scene-098": (0.125, 0.125, 0.125, 0.125), "scene-126": (0.125, 0.125, 0.125, 0.125), "scene-137": (0.125, 0.125, 0.125, 0.125)},   # franjas de cine del clip de Primeros auxilios y overlay del 113 (chequeo 16-dic)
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
    # ---------- GANCHO (gameplay + promesa con número en los primeros 20 s; Atlas entra a los 20-30 s) ----------
    {"id": "gancho", "pre": 0.3, "frases": [
        "Cuando Blizzard abrió sus primeros reinos Hardcore, en dos meses murieron para siempre casi tres millones de personajes.",
        "Y lo que más mató no fue un jefe, ni un dragón, ni otro jugador. Lo verás en el número uno.",
        "Ahora el Hardcore llega a World of Warcraft Forever: una sola vida, sin resurrección y sin vuelta atrás.",
        "Y el mapa es casi el mismo. Los sitios donde murieron esos tres millones siguen ahí, esperando.",
        "Son quince reglas para sobrevivir al Hardcore de WoW Forever, de menos a más importante.",
    ]},

    # ---------- N.º 15: LA MUERTE ES DE VERDAD ----------
    {"id": "p15", "post": 1.5, "frases": [
        "Número quince: la muerte es de verdad, y ninguna clase la esquiva.",
        "Blizzard lo escribió sin rodeos: la muerte en Hardcore es permanente. No vuelves a tu cuerpo, y ningún hechizo te levanta.",
        "Eso incluye a las dos clases que siempre tenían plan B. La Piedra de alma del brujo y la Reencarnación del chamán aquí no sirven de nada.",
        "Si mueres, sigues en el mundo como fantasma. Solo para despedirte, avisar a tus amigos o pasarle a alguien el mando de la hermandad.",
        "Después puedes llevar a ese personaje a otro modo de juego y resucitarlo allí, como siempre. Pero el camino de vuelta al Hardcore queda cerrado.",
        "[deadpan] Así que el brujo que juega sabiendo que tiene una piedra en la bolsa tiene que desaprender diez años de costumbre en una tarde.",
    ]},

    # ---------- N.º 14: SELF-FOUND SE DECIDE EN EL NIVEL 1 ----------
    {"id": "p14", "post": 1.5, "frases": [
        "Número catorce: decide en el nivel uno si juegas solo de verdad. Después ya no hay marcha atrás.",
        "El Hardcore de Forever trae un modo opcional, el de autosuficiente. Se enciende al crear el personaje, en el nivel uno.",
        "Con él no puedes mandar ni recibir correo de otros jugadores, ni comprar o vender en la subasta, ni comerciar de ninguna forma. Ni un objeto, ni un encantamiento.",
        "A cambio, al sesenta te llevas un título propio, distinto del de los que sí comerciaron.",
        "Y aquí está la trampa: lo puedes apagar en cualquier capital, pero una vez apagado no se vuelve a encender.",
        "Así que no lo actives por orgullo en el nivel uno para quitártelo en el veinte porque te falta una venda. Esa decisión se toma antes de dar el primer paso.",
        "javierfuentesrodriguez escribió que ya no tiene prisa por el cuarenta, que ahora le apetece subir la pesca y buscar recetas.",
        "Gracias, Javier. En autosuficiente esa calma vale oro: lo que no pescas, cocinas o fabricas tú, no lo tienes.",
    ]},

    # ---------- N.º 13: JcJ SOLO SI TÚ QUIERES ----------
    {"id": "p13", "post": 1.5, "frases": [
        "Número trece: el combate contra otros jugadores solo pasa si tú lo pides. Y se puede pedir sin querer.",
        "En aquel primer Hardcore, los demás jugadores mataron a casi treinta y cinco mil personajes. Fue la séptima causa de muerte de todo el juego.",
        "En Forever, los campos de batalla están apagados por completo, igual que sus maestros de batalla.",
        "Para que otro jugador te pueda atacar, tienes que escribir barra pe ve pe. Pero hay otra forma de marcarte, y esa es la peligrosa.",
        "Si atacas a un personaje de la facción contraria controlado por el juego, un guardia o un vendedor, quedas marcado para el combate entre jugadores.",
        "Un hechizo de área mal puesto junto a un campamento enemigo, y de pronto cualquiera de la otra facción puede venir a terminar tu partida.",
        "[deadpan] En Hardcore no hay accidentes. Hay marcas que no viste.",
    ]},

    # ---------- N.º 12: MAK'GORA ----------
    {"id": "p12", "post": 1.5, "frases": [
        "Número doce: el duelo a muerte se acepta leyendo, no por impulso.",
        "Se llama Mak'gora. Se pide con clic derecho en el retrato del otro, o escribiendo barra makgora.",
        "Los dos tienen que leer una advertencia y escribir a mano que están de acuerdo. El que pierde, muere para siempre.",
        "En Forever, el trofeo del ganador, una ristra de orejas, solo sale si los dos son de nivel diecinueve o más y no se llevan más de cinco niveles.",
        "En la primera semana de aquel Hardcore, alguien ganó quince duelos seguidos. Y el personaje más alto que murió en uno era de nivel cuarenta.",
        "Un nivel cuarenta. Semanas de juego, tiradas en un duelo por orgullo.",
        "Si te retan y dudas, la respuesta es no. Nadie recuerda al que rechazó un duelo. Todos recuerdan al cuarenta que lo aceptó.",
    ]},

    # ---------- N.º 11: LAS MAZMORRAS SE PAGAN UNA VEZ AL DÍA ----------
    {"id": "p11", "post": 1.5, "frases": [
        "Número once: cada mazmorra es una sola entrada al día, así que entra con el grupo correcto.",
        "Por debajo del nivel sesenta, todas las mazmorras tienen un bloqueo de al menos veinticuatro horas.",
        "Un jugador de nivel sesenta no puede entrar en una mazmorra de nivel bajo con jugadores que no lo sean. Y si en tu grupo va alguien de nivel muy alto, los enemigos dan una experiencia casi nula.",
        "Se acabó repetir la misma mazmorra veinte veces, y también se acabó que un amigo de nivel alto te suba ahí dentro. Cada entrada cuenta, y una entrada mal hecha es un día perdido, o peor todavía, una vida perdida.",
        "Por eso el tanque vale más que nunca: un metro de tanque es lo único que hay entre tu grupo y la muerte.",
        "Tu.gnomo.favorito escribió que se ahorró uno o dos días gracias a un video nuestro, y que es guerrero gnomo y tanque en mazmorras.",
        "Gracias, gnomo. Y en Hardcore, tu grupo te lo va a agradecer más que yo.",
        "Binchilling escribió la guía más corta de la historia: háganse un mago, súbanlo al sesenta, se van al Monasterio Escarlata, fin.",
        "[deadpan] En Hardcore esa guía sigue siendo corta. Solo que ahora termina en el Monasterio. Una entrada al día, una vida, y un mago con armadura de tela.",
    ]},

    # ---------- N.º 10: HUIR HACIA EL BORDE (DANGER LEASHED) ----------
    {"id": "p10", "post": 1.5, "frases": [
        "Número diez: si huyes, huye hacia el borde de la zona del enemigo.",
        "Esta versión del juego trae una regla nueva que cambia la forma de escapar: la mayoría de los enemigos vuelven a su zona cuando sales de ella.",
        "Antes, un bicho podía perseguirte medio mapa y arrastrar a todos los que encontraba por el camino.",
        "Ahora la huida tiene una meta: salir de su zona. Antes de pelear, mira por dónde vas a salir y hacia dónde vas a correr.",
        "Y no huyas hacia lo que no has limpiado. Huir hacia otro grupo de enemigos no es escapar: es cambiar de muerte.",
        "Mientras corres, no ataques ni te cures si no hace falta: cada golpe tuyo le recuerda al bicho que sigues ahí.",
        "Y cuidado con que te peguen por la espalda. Un golpe por detrás te puede dejar aturdido, más lento, justo cuando lo único que necesitas es correr.",
        "Por eso los que más saben de Hardcore nunca le dan la espalda a un enemigo hasta que deciden huir. Y cuando deciden, lo hacen pronto, con media vida, no con la última gota.",
        "La huida que funciona es la que empieza antes de que haga falta. La que empieza con un diez por ciento de vida casi nunca termina bien.",
    ]},

    # ---------- N.º 9: CUEVAS ----------
    {"id": "p9", "post": 1.5, "frases": [
        "Número nueve: nunca entres a una cueva sin saber cómo sales.",
        "En las cuevas los enemigos reaparecen detrás de ti, y la salida que despejaste hace diez minutos ya no está despejada.",
        "La tercera causa de muerte de aquel Hardcore fue el esbirro abisario de una cueva de Durotar, la que se llama Aquelarre del Filo Ardiente, con casi cuarenta y cinco mil personajes.",
        "Una cueva de nivel diez. En la zona de inicio de los orcos y los trols.",
        "Y no es la única. En el Bosque de Elwynn, las minas de los kóbolds, la Mina Abisal y la Cantera de Jaspe, son el mismo problema: pasillos estrechos, enemigos que reaparecen y una sola salida.",
        "En una cueva no puedes huir hacia el borde de nada. Solo hay un camino, y casi siempre tiene a alguien encima.",
        "Entra con un plan: cuántos hay, por dónde patrullan y por dónde sales si se tuerce. Si no lo sabes, no es una cueva. Es una trampa.",
        "Y si la misión te pide algo del fondo, limpia el camino de vuelta antes de tocarlo. Lo último que quieres es descubrir, con la misión ya hecha, que la salida volvió a llenarse.",
    ]},

    # ---------- N.º 8: AGUANTE ANTES QUE DAÑO ----------
    {"id": "p8", "post": 1.5, "frases": [
        "Número ocho: en Forever, el aguante vale el doble que el daño.",
        "Blizzard cambió algo que en Hardcore lo cambia todo: cada punto de aguante ahora da quince puntos de vida, no diez.",
        "Al mismo tiempo, los enemigos del mundo pegan un veinte por ciento más. Y en las mazmorras de nivel cincuenta o más, un diez.",
        "En el juego normal, el aguante te ahorra comida. En Hardcore te compra los dos segundos que necesitas para escapar.",
        "Así que, entre dos piezas parecidas, la que da aguante gana. Un poco de vida de más no luce en las estadísticas. Pero luce mucho cuando lo que estás comparando es seguir vivo.",
        "Y no olvides lo que se cura fuera de la pelea. En Forever, las vendas, la comida y las pociones curan un veinticinco por ciento más que en el juego original.",
        "Sube Primeros auxilios desde el principio. Una venda cura en segundos lo que la comida tarda medio minuto, y en Hardcore lo que importa es estar lleno antes de que llegue el siguiente bicho.",
        "Porque los venenos y los sangrados te siguen quitando vida cuando la pelea ya terminó. Mucha gente murió así: con el enemigo muerto a sus pies, sentada, comiendo.",
    ]},

    # ---------- N.º 7: TU BOTÓN DE ESCAPE ----------
    {"id": "p7", "post": 1.5, "frases": [
        "Número siete: conoce tu botón de escape antes de necesitarlo.",
        "Cada clase tiene uno. El cazador tiene Fingir muerte; el pícaro, Esfumar; el mago, Nova de escarcha y Traslación; el guerrero, Grito intimidador.",
        "El tauren tiene Pisotón de guerra, y el elfo de la noche se esconde con Fusión de las sombras.",
        "Y hay escapes que no dependen de la clase. Una Poción de acción libre te salva de que un enemigo te deje clavado en el sitio. Y con Ingeniería, un Muñeco-diana atrae a los enemigos mientras tú te alejas.",
        "Ponlos en la barra, en un botón que puedas pulsar sin mirar. Un escape que tienes que buscar en la bolsa llega tarde.",
        "Y el paladín tiene Escudo divino, pero con una trampa: en Forever no puede usar la Piedra de hogar mientras está dentro de la burbuja.",
        "El truco más famoso del paladín, ponerse la burbuja y volver a casa, aquí está prohibido.",
        "Y el cazador, más que nadie, tiene que dominar el suyo: en el primer mes de aquel Hardcore murieron más de cuatrocientos mil cazadores, más que de ninguna otra clase.",
        "Aunque también era la clase que más gente jugaba.",
        "ValentinCabreraDelgado, cazador de la Alianza, escribió que nunca había visto un contenido mejor.",
        "Gracias, Valentín. Este punto es tuyo: practica Fingir muerte hasta que te salga sin pensar. Que un cazador fingiendo muerte sigue siendo mejor que uno de verdad.",
    ]},

    # ---------- N.º 6: LOS ÉLITES QUE PATRULLAN ----------
    {"id": "p6", "post": 1.5, "frases": [
        "Número seis: aprende el nombre de los élites que patrullan, porque ellos ya saben el tuyo.",
        "Hogger, el gnoll de Elwynn, es un élite de nivel once. Se recomienda ir a por él con dos o tres jugadores, o volver cuando tengas catorce.",
        "En el Bosque de Argénteos, el Hijo de Arugal, otro élite, mató a más de siete mil personajes.",
        "Y en el Bosque del Ocaso hay dos élites de nivel treinta y cinco que caminan por los caminos: Mor'Ladim y Tiritas. Cada uno, más de dos mil muertos.",
        "No están en una cueva esperando: van por el camino que usas para entregar tus misiones.",
        "Antes de entrar a una zona, mira qué élites caminan por ella. Si uno aparece, no se pelea: se le deja pasar.",
        "shukenzeleider escribió que le gustan mucho las animaciones en el mapa de nuestros videos.",
        "Gracias. Esta te la dedicamos: así se ve en el mapa un élite que te viene a buscar.",
    ]},

    # ---------- N.º 5: NADA NARANJA NI ROJO ----------
    {"id": "p5", "post": 1.5, "frases": [
        "Número cinco: en Hardcore, una misión naranja o roja no se hace. Se deja para después.",
        "El color de la misión te dice su nivel. Si sale naranja o roja, los enemigos te van a esquivar más, te van a pegar más fuerte y van a resistir más tus hechizos.",
        "En el juego normal, eso es una pelea difícil. En Hardcore, es una moneda al aire con tu personaje encima.",
        "Rykant escribió que va a mapas de nivel treinta y solo le salen misiones de treinta y seis o treinta y nueve, y que no las puede hacer.",
        "Haces bien en no hacerlas, Rykant. Lo que te falta no es valor: es una zona de tu nivel. Busca otra zona para tu tramo y vuelve cuando esas misiones se pongan amarillas.",
        "En Hardcore, saltarse una misión no es perder el tiempo. Es la forma más barata de no perder el personaje.",
    ]},

    # ---------- N.º 4: EL AGUA ----------
    {"id": "p4", "post": 1.5, "frases": [
        "Número cuatro: el agua mata casi tanto como los jugadores.",
        "En aquel primer Hardcore, más de treinta y tres mil personajes murieron ahogados. Fue la octava causa de muerte de todo el juego.",
        "Bajo el agua tienes una barra de respiración. Cuando se acaba, empiezas a perder vida, y un bicho que te persigue ahí abajo te quita el tiempo que no tienes.",
        "Nunca bajes a recoger algo sin un plan de respiración. Y si vas a pasar tiempo sumergido, lleva un Elixir de respiración acuática.",
        "Y el peor sitio para que se te caiga la conexión es bajo el agua: tu personaje sigue ahí, sin respirar, mientras tú miras la pantalla de inicio.",
        "Y ojo con las aguas profundas. Si nadas demasiado lejos de la costa aparece otra barra, la de fatiga, y cuando se vacía también te quita vida.",
        "La regla es sencilla: el agua es para cruzarla cerca de la orilla, no para explorarla. Si una misión te manda al fondo, ve con la barra llena y vuelve antes de la mitad.",
    ]},

    # ---------- N.º 3: LA CONEXIÓN NO TE PERDONA ----------
    {"id": "p3", "post": 1.5, "frases": [
        "Número tres: tu conexión es parte de tu personaje.",
        "En aquel Hardcore, Blizzard no devolvía personajes muertos por una desconexión o un error del juego.",
        "Solo abrió una excepción, a su criterio, cuando un ataque masivo a sus servidores tumbó a muchos jugadores a la vez. Y aun así, a su criterio.",
        "Así que lo que en el juego normal es una molestia, aquí es una amenaza: el wifi que se corta, la actualización que arranca a media pelea, el portátil sin cargar.",
        "Juega con cable si puedes. Y si la conexión hace cosas raras, sal a una ciudad y deja de jugar ese día.",
        "[deadpan] Que perder una noche de juego duele. Pero menos que perder sesenta niveles por culpa del router.",
    ]},

    # ---------- N.º 2: LOS PRIMEROS NIVELES SON LOS MÁS LETALES ----------
    {"id": "p2", "post": 1.5, "frases": [
        "Número dos: los primeros niveles son los más peligrosos del juego.",
        "En la primera semana de aquel Hardcore, la muerte promedio fue a nivel diez.",
        "La zona que más mató fue el Bosque de Elwynn, la de inicio de los humanos: casi ciento veintiocho mil personajes, la mitad de nivel siete o menos.",
        "Y el enemigo número uno de todo el juego, después del suelo, fue el minero kóbold de esas minas: casi sesenta y ocho mil muertes.",
        "Detrás vienen el trampero Defias de los Páramos de Poniente, con más de cuarenta mil, y el wendigo de Dun Morogh, con treinta y cinco mil.",
        "Y en Teldrassil, la isla de los elfos de la noche, un solo enemigo con nombre propio, el jefe de una misión de nivel bajo, se llevó a más de ocho mil quinientos.",
        "Las cinco zonas de inicio y los Baldíos suman más muertes que todo lo que viene después del nivel veinte.",
        "¿Por qué? Porque al principio vas con prisa, sin vendas, sin escape, y crees que nada de nivel cinco te puede matar.",
        "Maironqt escribió en otro video que nuestros datos están inflados.",
        "Las causas de muerte las publicó Blizzard, Maironqt, y las zonas salen de más de un millón de muertes que registraron los propios jugadores. [deadpan] Si te parecen inflados, entra en una mina de kóbolds a nivel cinco y nos cuentas. Si sales.",
    ]},

    # ---------- N.º 1: EL SUELO ----------
    {"id": "p1", "post": 1.5, "frases": [
        "Y número uno: respeta las alturas. Lo que más mata en Hardcore no es ningún enemigo. Es el suelo.",
        "En aquel primer Hardcore, más de setenta y cuatro mil personajes murieron por caídas. Más que cualquier bicho, jefe o jugador.",
        "Los ascensores de Cima del Trueno y de Entrañas: un paso antes de que llegue la plataforma, y no hay plataforma.",
        "Las Mil Agujas: casi cuatro de cada diez muertes en esa zona no las causó ningún enemigo. Las causó el mundo.",
        "Y es lo más fácil de evitar del juego. Baja por el camino. Espera el ascensor quieto. Y no saltes para ahorrarte veinte segundos.",
        "Y si eres cielonato, la raza nueva de Forever, tienes algo que nadie tenía en aquel Hardcore: una habilidad de caída lenta, diez segundos cada dos minutos.",
        "Úsalo. Y aun así, no te fíes: dos minutos es mucho tiempo para estar en lo alto de una montaña.",
    ]},

    # ---------- CIERRE (≤ 15 s de pantalla final) ----------
    {"id": "cierre", "frases": [
        "Quince reglas para que tu personaje llegue al sesenta con la misma vida con la que empezó.",
        "Cuéntame en los comentarios qué clase vas a llevar al Hardcore. Todos se leen.",
        "Si esta lista te salva una vida, suscríbete al canal y compártela con la persona que vaya a jugar contigo.",
        "[deadpan] Y si mueres igual, que sea con una buena historia. No por un ascensor.",
        "Nos vemos en la próxima crónica. Y nos vemos en Azeroth.",
    ]},
]

TRANSICIONES = [("continua", 0.1)] * (len(ESCENAS) - 1)

LYRIA = dict(
    estilo="Epic fantasy orchestral underscore like a classic high-fantasy MMORPG soundtrack, instrumental only, no vocals.",
    escenas={},
    tramos=[   # OST de WoW por lo que se VE en cada regla (16-dic; cada tramo <= 175 s)
        (['gancho'], 'Legends of Azeroth'),
        (['p15'], 'Bosque del Ocaso'),
        (['p14'], 'Ventormenta'),
        (['p13'], 'Baldíos'),
        (['p12'], 'Estepas Ardientes'),
        (['p11'], 'Trabalomas'),
        (['p10'], 'Mil Agujas'),
        (['p9'], 'Orgrimmar'),
        (['p8'], 'Humedales'),
        (['p7'], 'Feralas'),
        (['p6'], 'Bosque del Ocaso'),
        (['p5'], 'Tierras del Interior'),
        (['p4'], 'Tanaris'),
        (['p3'], 'Posada'),
        (['p2'], 'Elwynn'),
        (['p1'], 'Mil Agujas'),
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

