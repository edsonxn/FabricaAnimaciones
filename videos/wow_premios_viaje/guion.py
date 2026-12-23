# -*- coding: utf-8 -*-
"""GUION v1 (21-dic-2026) — «10 PREMIOS de WoW Forever que valen el VIAJE» (Crónicas de Warcraft).
Datos: premios.md (tabla) · premios_A.md / premios_B.md (fichas con URL: ForeverDB + tooltips de Wowhead Forever). Nombres es-MX.
12-14 min · ~50 % Atlas (gancho_3 → 90 %) · voz UNA, el Profeta · sin Overgear · atemporal · R22 sin «según».
COMENTARIOS (texto real en canales/comentarios/cronicas_warcraft.json; ≤ 10 días al 26-dic):
gracias → p10 @Felipe.Freire.Zenteno (UgzKvY76hW9wZLfpt9d4AaABAg) · p7 @ocatviolazcares (UgxtrdXj3H08LM7aDt54AaABAg) ·
p3 @Vycerion (UgyNDTArT9jhstPogDl4AaABAg) · cierre @polopol2023 (UgzEtlCjNb-2lkUfNQZ4AaABAg). Corrección honesta → p1 @edgarescalante8552 (Ugz2x-GWBF_qWuO8to14AaABAg; si sale el 27, QUITAR).
Críticas con burla (solo su lógica) → p5 @cocones333 (Ugzi_8hPjBoqbzFglQl4AaABAg) · p4 @miguelmolinasalta (UgyG2HIsvPlBa7SE09R4AaABAg).
"""
TITULO = "10 PREMIOS de WoW Forever que valen el VIAJE"
ARCHIVO = "wow_premios_viaje"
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
# 21-dic: comprobadas en eval.json; Whisper escribe distinto los nombres (Azeroth, Hyjal, Whirlbrew, Vycerion, Jintha'Alor, Smotts, fúrbolg, Lotwil)
CER_MAX_POR_FRASE = {"p5_6": 0.04, "cierre_4": 0.04, "p10_2": 0.04, "p1_1": 0.04, "p1_2": 0.04, "p3_7": 0.04, "p4_3": 0.04, "p4_7": 0.04, "p5_0": 0.04, "p5_3": 0.04, "p6_2": 0.04, "p7_2": 0.04, "p7_4": 0.04}
TAIL_MAX_POR_FRASE = {"p5_6": 0.6, "p10_0": 1.25, "p3_7": 1.25, "p5_7": 1.25, "p4_7": 1.0, "p4_3": 1.0}   # hablan hasta el último cuadro (ElevenLabs), texto completo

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
    # ---------- GANCHO (gameplay 0-22 s; Atlas desde gancho_3) ----------
    {"id": "gancho", "pre": 0.3, "frases": [
        "En la costa de Tuercespina hay un gigante que solo aparece si le sirves la cena en un bote. Y por matarlo te dan una brújula que encuentra cofres del tesoro.",
        "En la cima del Monte Hyjal te regalan una bolsa de dieciocho casillas. El trabajo consiste en repartir el correo.",
        "Hoy te traigo diez premios de World of Warcraft Forever que valen el viaje, escondidos en misiones muy fáciles de pasar por alto. Y ninguna te deja con las manos vacías.",
        "Este es el recorrido completo: catorce zonas, dos continentes, y el primer premio desde el nivel dieciocho.",
        "En cada parada te digo el nivel, la facción y para quién no merece la pena. Y la primera te la encarga una muerta.",
    ]},

    # ---------- N.º 10: GORGOJO GORDO Y FLOJO (25, ambas) ----------
    {"id": "p10", "post": 1.2, "frases": [
        "Número diez, desde el nivel veinticinco y para las dos facciones: el Gorgojo gordo y flojo. Se llama así. No es un insulto mío.",
        "En el Pantano de las Penas vive Amaryllis Webb, una no-muerta que colecciona bichos. Los llama la obra de su no vida.",
        "Te da un equipo de entomología y tres encargos: una tarántula en la Vega de Tuercespina, un gorgojo en las Tierras Altas de Arathi, y un recolector de carne en Desolace.",
        "Desolace está en el otro continente. Cruzas el mar entero para cazar un insecto.",
        "A cambio, uno de esos bichos se va contigo. No pega, no cura y no hace absolutamente nada. Es la mascota más honesta del juego.",
        "Mejor ve cerca del nivel treinta y cinco. Y si lo único que buscas es poder, esta parada te la puedes saltar sin culpa.",
        "Felipe Freire Zenteno no jugaba desde Legion. Volvió por Forever, y escribió que se ha emocionado al ver tanta gente en el mundo abierto, haciendo amigos de aventuras.",
        "Gracias, Felipe. Aquí tienes dos continentes para hacer amigos, y un gorgojo por si no sale bien.",
    ]},

    # ---------- N.º 9: FALTRIQUERA DE SEDA DE ARAÑA (23, Horda) ----------
    {"id": "p9", "post": 1.2, "frases": [
        "Número nueve, solo para la Horda y desde el nivel veintitrés: la Faltriquera de seda de araña, una bolsa de doce casillas.",
        "Está en Mulgore, la zona donde los tauren dan sus primeros pasos. Por eso es tan fácil no volver nunca.",
        "Al norte de Cima del Trueno, Forever tiene una meseta con arañas de nivel veintiocho.",
        "Yorn Tótem Siniestro te pide tres sedas cristalinas, y las sueltan más o menos la mitad de las arañas. Es una sola misión.",
        "Al entregarla eliges: la bolsa de doce, o una de diez que solo guarda componentes.",
        "La capa va aparte, de regalo. Si ya cargas bolsas de doce, esta parada no es para ti.",
    ]},

    # ---------- N.º 8: LUZ DE ELUNE (20, Alianza) ----------
    {"id": "p8", "post": 1.2, "frases": [
        "Número ocho, la respuesta de la Alianza, desde el nivel veinte: la Luz de Elune. Diez segundos en los que nada puede hacerte daño. Ni golpes, ni hechizos.",
        "El encargo sale del Refugio Brisa de Plata, en Vallefresno. Primero hay que bajar al lago y quitarles cinco brazales intactos a los elementales de agua.",
        "Y después toca salir del bosque y entrar en Los Baldíos, que es territorio de la Horda, para subir a una cima donde espera un brujo: Sarilus Fuenteviciosa.",
        "Tienes que volver con su cabeza, y él tiene elementales al lado. Mejor ve al nivel veinticinco.",
        "Ahora, la letra pequeña: en el juego original, la Luz de Elune se gastaba con un solo uso. Trátala como si aquí también.",
        "[deadpan] O sea: vas a guardarla para una emergencia. Y vas a llegar al sesenta con ella en el banco, como todo el mundo.",
    ]},

    # ---------- N.º 7: CRONÓMETRO INGENIOSO (35, ambas) ----------
    {"id": "p7", "post": 1.2, "frases": [
        "Número siete, para las dos facciones y desde el treinta y cinco: el Cronómetro ingenioso. Lo aprietas, y corres un cuarenta por ciento más rápido durante diez segundos.",
        "Se puede usar cada seis minutos. En el juego original había que esperar media hora.",
        "Aquí el viaje es a un solo sitio, las Tierras Inhóspitas, pero son ocho misiones. Lotwil Veriatus quiere estudiar los elementales de roca, y ha decidido que los estudies tú.",
        "El truco está en llegar con dos cosas ya en la bolsa: un aceite de Escarcha, que prepara un alquimista, y un girocronátomo, que es una pieza de ingeniero. Sin eso, la cadena se para en seco.",
        "Al final, Lotwil invoca a un guardián de nivel cuarenta y cinco. Ese también te toca a ti.",
        "Ocatviolazcares escribió que se sentía estancado en el treinta y cinco. Gracias por contarlo, y buenas noticias: en el treinta y cinco se abren tres paradas de esta lista.",
    ]},

    # ---------- N.º 6: RÉPLICA DE LA VARA DE DARTOL (18, Alianza) ----------
    {"id": "p6", "post": 1.2, "frases": [
        "Número seis, para la Alianza y desde el nivel dieciocho: la réplica de la vara de Dartol. Es un juguete que te convierte en fúrbolg durante tres minutos.",
        "La cadena es un clásico de Vallefresno, y Forever le ha puesto un premio nuevo al final. Son once pasos por todo el bosque.",
        "Y a mitad de camino pasa lo mejor. Raene Correlobo te entrega la vara original, y tienes que presentarte ante un fúrbolg llamado Krolg, convertido en uno de los suyos.",
        "El hombre oso te mira, se lo cree, y te da trabajo. Ni una sola pregunta.",
        "La vara de verdad se devuelve. La réplica se queda contigo, y se puede volver a usar al minuto.",
        "No sale de Vallefresno, pero lo cruza de punta a punta. Y termina contigo entrando en Ventormenta con forma de oso.",
    ]},

    # ---------- N.º 5: BRÚJULA DE SMOTTS (35, ambas) ----------
    {"id": "p5", "post": 1.2, "frases": [
        "Número cinco, para las dos facciones: la Brújula de Smotts. La usas al aire libre y te señala el cofre del tesoro más cercano. Cada tres minutos.",
        "Se abre al treinta y cinco, pero hay que matar a dos gigantes de élite, de nivel cincuenta y cincuenta y dos. Lleva amigos.",
        "No la empieza ningún personaje, sino un fajín con monogramas que suelta el primer gigante, Mok'rash, en la costa oeste de Tuercespina.",
        "El fajín es del capitán Smotts, que espera en Bahía del Botín y quiere recuperar su alfanje. Lo tiene el otro gigante, Negolash.",
        "Para que salga, hay que ir a un bote destrozado en la playa del sur y ponerle la mesa: diez alas de águila a la parrilla y cinco botellas de vino.",
        "[deadpan] Es la única emboscada de Azeroth que empieza con una reservación.",
        "Al volver, Smotts te da a elegir entre tres premios. Quédate con la brújula.",
        "Cocones escribió que irte hasta una mazmorra para gastar la experiencia azul es lo más absurdo: esperar al grupo, caminar hasta allí...",
        "Lo del grupo te lo concedo, cocones. Lo de caminar lo llevas peor: esta es la sexta caminata de diez, y además cocinas.",
    ]},

    # ---------- N.º 4: RUNA DEL CAPITÁN (46, Horda) / MEDALLÓN VILRAMA (40, Alianza) ----------
    {"id": "p4", "post": 1.2, "frases": [
        "Número cuatro, desde el cuarenta y seis: la Runa del capitán de la guardia. Es de la Horda, pero la Alianza tiene su gemela.",
        "Te da golpe y poder de ataque, y si estás en un bosque o en una pradera, esos números se multiplican por tres.",
        "En las Tierras del Interior, la Horda tiene un pueblo de trols en la costa, Poblado Sañadiente. Y a la entrada hay un cartel: se busca capitán de la guardia.",
        "La entrevista de trabajo es subir a Jintha'Alor, la ciudad en terrazas de los trols Vilrama, y matar a ochenta. Veinte de cada tipo. Esto se hace en grupo.",
        "Te pagan con dos abalorios, no con uno: la Runa para los que pegan, y la Joya para los que curan o lanzan hechizos. Y en el mismo pueblo, por quince tortugas, hay una caña con veinticinco de pesca.",
        "Si eres de la Alianza, busca el Medallón Vilrama purificado. Mismos números, desde el nivel cuarenta, pero su cadena pasa por la mazmorra de Zul'Farrak.",
        "Miguel Molina escribió que muy lindo todo, pero que use mi voz y no una inteligencia artificial, y que ahí tendré un suscriptor más.",
        "La voz es artificial, sí, y no se esconde. Pero aquí por matar ochenta trols te dan dos abalorios. Por cambiar de garganta, Miguel, me ofreces un suscriptor. Mejora la recompensa.",
    ]},

    # ---------- N.º 3: MORRAL DE EXPEDICIONARIO (35, ambas) ----------
    {"id": "p3", "post": 1.2, "frases": [
        "Número tres, para las dos facciones: el Morral de expedicionario, catorce casillas. Y el mejor viaje de toda la lista.",
        "Empieza sin que nadie te mande nada. En los barcos de los piratas Velasangre, al sur de Tuercespina, hay un pergamino con un acertijo. Es de un tal Cortello.",
        "La primera pista te lleva al Pantano de las Penas, debajo de un puente. Ahí hay otro pergamino, mojado, con otro acertijo.",
        "El segundo te manda al otro continente, al Marjal Revolcafango, al fondo de una cueva llena de raptores.",
        "Y el tercero te devuelve a los Reinos del Este, a la costa de las Tierras del Interior, donde una cascada enorme cae al mar. El cofre está abajo, en el fondo del agua.",
        "Un consejo gratis: no saltes por la cascada. El juego no lo cuenta como atajo, lo cuenta como caída.",
        "Se abre al treinta y cinco, pero la última parte es de nivel cincuenta y uno. Es un mapa del tesoro que te acompaña quince niveles.",
        "Vycerion escribió que juega desde hace quince años y todavía aprende con estos videos. Gracias. Ahora dime la verdad: ¿encontraste este cofre sin mirar una guía?",
    ]},

    # ---------- N.º 2: BOLSA ROJA (55, ambas) ----------
    {"id": "p2", "post": 1.2, "frases": [
        "Número dos, desde el cincuenta y cinco y para las dos facciones: la bolsa roja. Dieciséis casillas, y una historia sin ningún sentido hasta el final.",
        "En la playa del sur de Tanaris hay un robot medio enterrado en la arena. Lo ayudas, y te manda mar adentro, a nado, hasta una plataforma petrolífera.",
        "Antes te dan algo para nadar más rápido: úsalo, y no te desvíes. En ese mar, el cansancio también mata.",
        "De la plataforma te vas a la nieve, a Vista Eterna, en Cuna del Invierno. Ahí Nami te cuenta su problema: perdió una bolsa roja en un accidente de zepelín.",
        "¿Dónde? En las Estepas Ardientes. En el otro continente. Entre dragones y orcos Roca Negra.",
        "Subes hasta un campamento en la montaña, y la bolsa está ahí, encima de una mesa. Y no hay que devolverla: la misión se cobra ahí mismo, y te la quedas.",
        "[deadpan] Nami sigue esperando en la nieve. Nadie se lo ha dicho.",
        "Un aviso para pícaros y druidas felinos: si la llevas puesta, pierdes dos niveles de sigilo.",
    ]},

    # ---------- N.º 1: BOLSÓN POSTAL DE HYJAL (56, ambas) · desde el 90 % solo clips ----------
    {"id": "p1", "post": 1.2, "frases": [
        "Y número uno, desde el cincuenta y seis y para las dos facciones: el Bolsón postal de Hyjal. Dieciocho casillas, y viene con un segundo regalo.",
        "Al Monte Hyjal se entra por el sur de Cuna del Invierno, por una garganta llena de demonios de élite de nivel sesenta.",
        "Pero en Cuna del Invierno, Evie Whirlbrew te prepara una poción para pasar entre ellos. A cambio tienes que llevarle cinco pieles de quimera y cinco plumas de búho. No te hace invisible del todo, así que no te pares.",
        "Arriba, en la cima, la tabernera Sebelia lleva tiempo sin recibir el correo. Te manda a Vista Eterna, y allí descubres quién lo tiene: los yetis.",
        "Les quitas cuatro cartas, vuelves a subir la montaña, y Sebelia te paga con las dos cosas, sin elegir. La bolsa de dieciocho, y un abalorio que te hace correr y nadar un cinco por ciento más rápido.",
        "Si ya llegaste al cincuenta y seis y sigues con una bolsa de diez, esto es lo próximo que tienes que hacer.",
        "Y ya que estamos en Cuna del Invierno: Edgar Escalante preguntó si los gigantes de nuestro farmeo número cuatro son de élite. Lo son, de cincuenta y nueve y sesenta, y no lo avisé. Error mío, Edgar. Llévate a alguien.",
    ]},

    # ---------- CIERRE ----------
    {"id": "cierre", "frases": [
        "Diez premios, catorce zonas, y ninguno te lo van a llevar a la puerta.",
        "polopol dejó escrito que le encanta esta forma de contar los videos. Gracias, polopol: así da gusto caminar.",
        "Cuéntame cuál vas a buscar primero, y qué premio de misión no cambiarías por nada. Todos se leen.",
        "Si te ahorré una caminata, o te regalé diez, suscríbete al canal y manda esto a quien siga jugando con la mochila llena.",
        "Nos vemos en la próxima crónica. Y nos vemos en Azeroth.",
    ]},
]

TRANSICIONES = [("continua", 0.1)] * (len(ESCENAS) - 1)

LYRIA = dict(   # OST del juego con musica_wow.py (§R19): nunca Lyria
    estilo="Epic fantasy orchestral underscore like a classic high-fantasy MMORPG soundtrack, instrumental only, no vocals.",
    escenas={},
    tramos=[
        (['gancho'], 'Legends of Azeroth'), (['p10'], 'Bosque del Ocaso'), (['p9'], 'Baldíos'), (['p8'], 'Vallefresno'),
        (['p7'], 'Mil Agujas'), (['p6'], 'Posada'), (['p5'], 'Humedales'), (['p4'], 'Tierras del Interior'),
        (['p3'], 'Feralas'), (['p2'], 'Tanaris'), (['p1'], 'Garganta de Fuego'), (['cierre'], 'Legends of Azeroth'),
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

