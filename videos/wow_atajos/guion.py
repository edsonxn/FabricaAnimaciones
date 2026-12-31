# -*- coding: utf-8 -*-
"""GUION: 12 ATAJOS de WoW Forever que te ahorran HORAS (cronicas_warcraft, lun 4-ene-2027 09:00 CDMX).
Fuentes: canales/formula/_expedientes/wow_4ene.md (fichas es-MX de Wowhead Forever + notas oficiales de Blizzard del 18-dic, releídas el 31-dic).
Son ATAJOS, no «secretos»: nunca «nadie lo sabe» ni minutos exactos ahorrados. Coordenadas en PLACAS, no en la voz. Sin Overgear (no hay campaña).
Voz: el Profeta. Atlas 20-30 % al inicio (12, 10, 9, 8 y adelanto del 1); último 30 % solo clips."""

TITULO = "12 ATAJOS de WoW Forever que te ahorran HORAS"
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
# cotejadas con voz/eval.json (31-dic): lo único distinto es cómo ESCRIBE el revisor los nombres (Saimon, vanfors, Gnomeregan, Zephras, Valanaar, Nogg…)
CER_MAX_POR_FRASE = {"p11_4": .02, "p9_2": .15, "p9_3": .045, "p8_4": .03, "p7_0": .03, "p7_1": .015, "p5_1": .015, "p4_0": .02, "p4_2": .02, "p4_5": .025,
                     "p1_0": .06, "p1_1": .035, "p1_2": .03, "cierre_1": .03}
TAIL_MAX_POR_FRASE = {"p9_3": 1.15}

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
    {"id": "gancho", "pre": 0.3, "frases": [
        "En World of Warcraft Forever hay un sitio donde cambias de continente caminando. Te bajas de un barco volador, cruzas de un muelle a otro, y el siguiente te deja del otro lado del mundo.",
        "Hay una llave que te ahorra media mazmorra, y para conseguirla tienes que estar muerto. Y hay un abalorio que te lleva a Tanaris sin haber tocado un barco en tu vida.",
        "Los creadores del juego hicieron el viaje largo a propósito. Dicen que el camino es parte de la aventura. Se nota que ellos no van tarde a la mazmorra.",
        "Estos son doce atajos para saltarte ese camino. Casi todos sirven para las dos facciones. Y el primero lo puedes tener hoy mismo.",
    ]},
    {"id": "p12", "post": 1.0, "frases": [
        "Número doce: Volador frecuente. Es un talento de Legado, así que no depende de tu clase.",
        "Todas las rutas de vuelo te cuestan la mitad. Y además, la montura vuela un veinte por ciento más rápido.",
        "El descuento es lo que todos leen. La velocidad es lo que vale. Piensa cuántas veces vas a volar en una semana, y quítale una parte a cada viaje.",
        "Es el único atajo de la lista que funciona solo. Lo tomas una vez, y no vuelves a pensar en él. El grifo sí. El grifo ahora trabaja más rápido y cobra la mitad.",
    ]},
    {"id": "p11", "post": 1.0, "frases": [
        "Número once: el brujo. Y esto va para quien viene de otras versiones del juego.",
        "Afuera de las mazmorras hay unas piedras de encuentro. Las ves, te acercas, haces clic, y no invocan a nadie. En Forever están de adorno.",
        "Quien sí te trae es un brujo de nivel veinte o más. Gasta un fragmento de alma, abre el portal, y dos compañeros le ayudan a sostenerlo.",
        "Así que, para armar un grupo, no busques primero al tanque. Busca tres personas que ya estén en la puerta, y que una sea brujo. Los demás llegan solos.",
        "Saimon nos mandó un abrazo desde Brasil. Gracias, Saimon. Es la invocación más larga que hemos recibido, y no gastó ni un fragmento de alma.",
    ]},
    {"id": "p10", "post": 1.0, "frases": [
        "Número diez: La Garganta de Fuego, sin llave.",
        "Casi todos conocen la entrada de Loch Modan. Tiene una reja. Y esa reja te pide una llave que solo consigue la Alianza, o un pícaro que sepa abrir cerraduras.",
        "Pero hay otra manera, y está abierta todo el día. En las Tierras Inhóspitas, vete hasta el borde oeste, al sur de Kargath. Ahí hay un paso estrecho entre las rocas.",
        "Lo cruzas, y ya estás en la Garganta. Sin llave, sin pícaro y sin pedir permiso.",
        "Sirve para las dos facciones. La reja se queda ahí, cerrada, cuidando una zona que tiene la puerta de atrás abierta.",
    ]},
    {"id": "p9", "post": 1.0, "frases": [
        "Número nueve. Jorge nos reclamó que aquí casi todo es exclusivo de la Horda, y casi nada de la Alianza.",
        "[deadpan] Jorge, tienes razón, y lo arreglamos hoy. Este es solo para la Alianza. Es un barco que va en sentido contrario al que tú necesitas.",
        "Sale del puerto de Menethil, para en Costasur, sigue a Auberdine, y regresa a Menethil. Siempre en ese orden. Nunca al revés.",
        "De Menethil a Costasur es una sola parada, y te ahorras cruzar a pie los Humedales y las Tierras Altas de Arathi. Pero de Costasur a Menethil no hay regreso directo. Te lleva primero a Auberdine. En otro continente.",
        "Así que el atajo es este: mira hacia dónde gira el barco antes de subirte. Quien no lo sabe, sale a comprar pan a la esquina, y vuelve por Kalimdor.",
    ]},
    {"id": "p8", "post": 1.0, "frases": [
        "Número ocho, para las dos facciones: los Claros del Río. Casi todo el mundo los trata como una zona para hacer misiones. Míralos como un cruce de caminos.",
        "Tocan cuatro zonas a la vez. Las Montañas Crestagrana, las Tierras Inhóspitas, el Pantano de las Penas y las Estepas Ardientes.",
        "Y además hay un barco que llega desde Tanaris. O sea que terminas tus misiones en el desierto, te subes, y bajas en medio de los Reinos del Este, con cuatro zonas a un lado.",
        "Antes, para ir de una a otra, había que rodear media montaña. Ahora atraviesas un río.",
        "vanfors nos escribió, en ruso, que casi todos los objetos de la otra lista los encontró así, vagando por el mundo. Gracias, vanfors. Este video es para los demás: los que se pierden y no encuentran nada.",
    ]},
    {"id": "p7", "post": 1.0, "frases": [
        "Número siete: la Llave de taller, para Gnomeregan.",
        "La suelta el Electrocutor seis mil, uno de los jefes de adentro. Cae más o menos dos de cada tres veces.",
        "Con ella abres la puerta de atrás, y entras directo a la mitad de la mazmorra. Te saltas toda la primera parte, que es donde los grupos se pierden, se caen, y se pelean por quién conocía el camino.",
        "Si alguien del grupo ya la tiene, entran todos. Pregunta antes de empezar. Es la única vez que «¿alguien trae llave?» no es una pregunta tonta.",
        "Y la primera vez, pues sí, te toca el recorrido completo. Para tener el atajo, antes hay que sufrir el camino. Como casi todo en esta mazmorra.",
    ]},
    {"id": "p6", "post": 1.0, "frases": [
        "Número seis: la Llave de Forjatiniebla. Es la llave maestra de Profundidades de Roca Negra. Y quien te la da no habla con los vivos.",
        "Se llama Franclorn Forjador, y es un fantasma. Está dentro de la Montaña Roca Negra. Si llegas vivo, no te dice nada.",
        "Tienes que morirte cerca, y volver a buscarlo en forma de espíritu. Entonces sí te habla, y te ofrece la misión.",
        "Te manda a matar a Finoso Virunegro, y a recuperar un martillo que se llama Ferrovil. A cambio, la llave. Con ella abres las puertas que separan media mazmorra.",
        "Arnoldo nos contó que va a jugar en modo Extremo, con un paladín humano. Con miedo, dice, pero sin aburrirse.",
        "Arnoldo, gracias por escribir. Y sáltate este número. En Extremo, este atajo se usa una sola vez.",
    ]},
    {"id": "p5", "post": 1.0, "frases": [
        "Número cinco: el Cetro de Celebras, para Maraudon.",
        "Maraudon es enorme. Y lo que casi todos quieren está hasta el fondo, donde vive la princesa Theradras.",
        "El cetro se arma con dos piezas, la vara y el diamante, y las dos salen dentro de la mazmorra. Luego ayudas a Celebras el Redimido a juntarlas, y te lo quedas.",
        "A partir de ahí, abres un portal, y apareces en las Cascadas del Canto de la Tierra. Del otro lado de todo lo que no querías caminar.",
        "Y no es solo para ti. El portal lo usa el grupo entero. Por eso, quien tiene el cetro nunca pasa mucho rato buscando grupo. El grupo lo busca a él.",
    ]},
    {"id": "p4", "post": 1.0, "frases": [
        "Número cuatro, solo para la Horda: el Transpondedor goblin. Un teletransporte desde Bahía del Botín, hasta la entrada de Gnomeregan.",
        "Sin él, para un orco, llegar a esa mazmorra es cruzar tierra de enanos con cara de turista.",
        "Se empieza en Orgrimmar, desde el nivel veinticinco. Habla con Nogg, y acepta la misión de las guerras de la plataforma. No hace falta terminarla. Con tenerla basta.",
        "Después habla con Sovik, que está ahí junto. Él te manda con Scooty, el ingeniero jefe, en Bahía del Botín. Y Scooty te da el aparato.",
        "Un aviso: cada quien necesita el suyo. Si solo lo trae uno, se va solo.",
        "Y no te pide ser ingeniero. Te subes a la plataforma, y confías en un goblin. Que, bien pensado, da más miedo que Gnomeregan.",
    ]},
    {"id": "p3", "post": 1.0, "frases": [
        "Número tres, desde el nivel cincuenta y cinco y para cualquier clase. Este es nuevo de Forever.",
        "Los ingenieros siempre han tenido sus propios teletransportes, y siempre los han presumido. Pues en Forever hay dos abalorios de esos que ya puede usar cualquiera, aunque no sepa ni apretar un tornillo.",
        "Uno se llama Transportador de campo para tontos, y te lleva a Gadgetzan. El otro es el Desgarrador de emergencia, y te lleva a Vista Eterna. Sí, el primero se llama así. Es la manera en que un ingeniero te dice: de nada.",
        "Se buscan en la subasta. Tienen tres cargas, y hay que esperar cuatro horas entre una y otra. Úsalos para cuando ya gastaste tu piedra de hogar.",
        "La última vez que miramos, andaban por los veintitantos oros. Y casi nadie en el nivel sesenta los llevaba puestos.",
        "Y como jano nos corrigió que la bolsa roja, la de la otra lista, pide nivel cincuenta y cinco, lo digo despacio.",
        "[deadpan] Este abalorio pide nivel cincuenta y cinco. La bolsa roja, también. Lo dijimos en aquel video, jano, y fue lo primero que dijimos de la bolsa. Pero nunca sobra que alguien lo repita.",
    ]},
    {"id": "p2", "post": 1.0, "frases": [
        "Número dos. El atajo más raro de todos, porque lo maneja un muerto, y solo le sirve a otro muerto.",
        "Las Cavernas del Túmulo son una banda con dos entradas. Una está en Cuna del Invierno. La otra, en el Monte Hyjal.",
        "Si tu grupo muere adentro, los espíritus tienen que correr de regreso. Pero ahora, cerca de la entrada de Cuna del Invierno, hay un guardián fantasma.",
        "Hablas con él, siendo espíritu, y te manda directo a la entrada de Hyjal. Sin cruzar la nieve.",
        "Llegó en un parche, sin hacer ruido. Así que en cada banda hay dos clases de jugadores: los que hablan con el fantasma, y los que llegan cuando ya repartieron la comida.",
    ]},
    {"id": "p1", "post": 1.0, "frases": [
        "Y número uno, para las dos facciones: el puente de la Isla Zephras.",
        "Zephras es la isla donde empiezan los cielonatos. Casi todos creen que, si no eres uno de ellos, ahí no hay nada para ti.",
        "Pero en su pueblo, Valanaar, paran dos barcos voladores. El del muelle este viene de Dalaran, en las Montañas de Alterac. El del muelle oeste va a Mulgore.",
        "Lee otra vez el mapa. Uno está en los Reinos del Este. El otro está en Kalimdor. Y entre los dos, lo único que hay es una caminata por el pueblo.",
        "Te subes en Dalaran. Bajas en la isla. Cruzas de un muelle al otro. Y el siguiente barco te deja en el otro continente.",
        "Funciona en los dos sentidos, y con cualquier raza. Y los barcos pasan cada pocos minutos.",
        "Una advertencia. El barco acepta a los dos bandos. Los guardias que te esperan abajo no prometieron nada. Si eres de la Alianza y te bajas en Mulgore, no te quedes a saludar.",
        "Durante años, cambiar de continente fue elegir un puerto, y esperar. Ahora hay un pueblo a la mitad del cielo, y casi todos lo ven como una zona de principiantes.",
    ]},
    {"id": "cierre", "frases": [
        "Doce atajos: un talento, un brujo, un barco testarudo, dos llaves, dos fantasmas, y una isla que en realidad es un pasillo.",
        "Si solo te vas a quedar con uno, que sea Volador frecuente, porque trabaja desde hoy. Y si te quedas con dos, aprende el camino de Zephras.",
        "Dime cuál no conocías. Y si tú tienes uno que no salió, escríbelo. Los mejores van en la próxima lista.",
        "Con lo que te vas a ahorrar en viajes, tienes tiempo para los diez premios ocultos. Te los dejo aquí. Suscríbete, y nos vemos en la próxima crónica. Nos vemos en Azeroth.",
    ]},
]

# Coordenadas ESCRITAS en la placa de cada parada (nunca en la voz)
PLACAS = {
    "p10": [("Paso a La Garganta de Fuego · Tierras Inhóspitas", "1, 62 (al sur de Kargath)")],
    "p4": [("Nogg y Sovik · Orgrimmar", "76, 25"), ("Scooty · Bahía del Botín", "27, 77")],
    "p1": [("Muelle de Dalaran · Montañas de Alterac", "12.5, 51.8"), ("Muelle de Mulgore", "34.3, 25.8 (subida 40.3, 17.6)"),
           ("Valanaar, muelle este (a Dalaran)", "65.9, 83.5"), ("Valanaar, muelle oeste (a Mulgore)", "57.9, 80.9")],
}

TRANSICIONES = [("continua", 0.1)] * (len(ESCENAS) - 1)

LYRIA = dict(   # OST del juego con musica_wow.py (§R19): nunca Lyria
    estilo="Epic fantasy orchestral underscore, instrumental only, no vocals.", escenas={},
    tramos=[(['gancho'], 'Legends of Azeroth'), (['p12'], 'Elwynn'), (['p11'], 'Vallefresno'), (['p10'], 'Garganta de Fuego'), (['p9'], 'Humedales'),
            (['p8'], 'Trabalomas'), (['p7'], 'Dun Morogh'), (['p6'], 'Garganta de Fuego'), (['p5'], 'Feralas'), (['p4'], 'Baldíos'),
            (['p3'], 'Trabalomas'), (['p2'], 'Dun Morogh'), (['p1'], 'Mulgore'), (['cierre'], 'Legends of Azeroth')],
)

PROFETA = "HNSF1CTQmub252yhXROX"   # una sola voz en todo el video
VOZ_POR_FRASE = {f"{_e['id']}_{_i}": PROFETA for _e in ESCENAS for _i in range(len(_e["frases"]))}
