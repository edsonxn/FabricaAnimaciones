# -*- coding: utf-8 -*-
"""GUION v1 (10-dic-2026) — «20 MOBS RAROS del 20 al 50 que DEBES cazar en WoW Forever» (Crónicas de Warcraft).
Datos: SOLO videos/_investigacion_wow_raros_20_50.md (tooltips de Wowhead Forever es-MX, % de botín de Wowhead Forever, precios
Umbral Market 10-dic 12:00 UTC). Voz: UNA, el Profeta (plano; solo [deadpan] y [short pause]). Atemporal; nunca «Classic».
R22: sin «según» ni nombres de creadores. Objetos sin traducción oficial (es ?) = la voz los DESCRIBE en minúsculas (capa verde
de escamas de serpiente alada, caña de pescar destrozada, botas, hombreras de Mosh'gra, rodela, NO «Carne podrida»); en pantalla
el nombre del tooltip (inglés si Wowhead no lo traduce). Facción de Mosh'gra (Orgrimmar) y de la Avanzada (Darnassus) = del tooltip.
Muestras pequeñas (Jade 12, Diente partido 5, Humar 18): la voz no da su %. Reaparición: solo Humar «reportan 12-18 h».

CUENTA REGRESIVA 20→1 (de menos a más valioso). Overgear /9 (repesca) tras el n.º 18 (palabra ~586 ≈ min 4).
LEYENDA DEL MAPA (escena `regla`, se respeta en todo el video): DORADO = raro normal · ROJO = élite raro · HUELLA = domesticable.
Cada raro: mapa ORIGINAL de su zona (tecla M) con ícono en su punto y coordenadas de Wowhead Forever; FICHA (nivel, élite, huella)
+ tooltip real de Wowhead del objeto estrella + clip real del raro (tomas en la investigación § 3). Atlas solo de gancho (≤ 30 %).
  p20 Señor Pescador (Marjal 54.4,62.6) · p19 Bestia de cloaca (canales de Ventormenta 47.1,59.5) · p18 Supervisor Rigger (Espolón
  64.4,50.6; suplente S1, entra por Panzatroz, que no tiene clip) · p17 Mosh'gra (Claros del Río 62.2,35.8) · p16 Viejo Saltariscos
  (Interior 15.6,53; SIN clip) · p15 Trepazoso (Trabalomas 23.4,53.8) · p14 Lupos (Ocaso 21.8,26 / 33.8,29.8) · p13 Narillasanz
  (Trabalomas 50.2,59.2 + Alterac 47.2,22.6) · p12 Gólem de asedio (Inhóspitas 12.2,64.4 / 34.9,44.1) · p11 Escaldaron (Claros del Río
  30.4,72.2) · p10 Krazzilak (Tanaris 36.8,24.6 / 42.4,23) · p9 Wyrmak (Penas, patrulla 43,53.4 → 57.8,48) · p8 Alma de Tanaris
  (48.8,38; SIN clip) · p7 Latimillo (Espolón 61.4,50.8) · p6 Cuorevaja (Mil Agujas 15,39.6) · p5 Diente partido (Inhóspitas 44.4,36.6
  / 53.4,17.2) · p4 Jade (Penas 69.2,55.6) · p3 Arash-ethis (Feralas 39,22.4) · p2 Avanzada de la Alianza (Baldíos ~45-46,61-70)
  · p1 Humar (Baldíos 62,33.4) + Velocrín (60,30.4) + Takk (57,5.6).
COMENTARIOS (≤ 10 días al 12-dic; ninguno usado antes, grep en videos/*/guion.py el 10-dic): gracias → p16 @PsicRockoZombie
(UgywniOrkcVDD-bjMu54AaABAg) · p15 @mauricioramirez4705 (UgwszumJ_ehLAa_H9Z54AaABAg) · p14 @Neuropsi1min (Ugwf1OE0lUIwumR9u994AaABAg)
· p11 @TH3satogames (UgzQtbKbVPh1cZPrfIx4AaABAg) · p3 @Márcio-Ford (UgxgFbdX0h4NDLBepC94AaABAg). Peticiones con broma amable → p9
@luisgerardovivancoanaya113 (UgwGT51QPfhopLzmJW94AaABAg) · p5 @capi9410 (UgwAiEbXwu0qrp-51lx4AaABAg) · p4 @ramsessepulveda7711
(UgwLBYSIqGAZ03IIIL54AaABAg). Críticas con burla (solo su lógica) → p13 @schicksal912 (UgxPHmXfNLt-fEWjk9x4AaABAg; @srperiss ya se usó en oro_60) · p6 @Dwien-GG
(Ugw3Xf4D1bjncX6I4394AaABAg).
"""

TITULO = "20 RAROS del 20 al 50 que DEBES cazar en WoW Forever"
ARCHIVO = "wow_raros_20_50"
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
# 10-dic: falsas alarmas de Whisper revisadas frase por frase (transcripción contra el texto): nombres (Rigger→Rieger, Psic→Zeke,
# Trepazoso→Trepasoso, Neuropsi→Neuropsy, Schicksal→Shixal, Krazzilak→Krasilak, Wyrmak→Weermak, Latimillo→latinillo, Cuorevaja→Cuarebaja,
# Dwien→Dwayne/Bien, Thora→Zora, Humar→Umar, Takk→Tac, zhebras→cebras) y coordenadas escritas en cifra pegada («6451» = sesenta y cuatro, cincuenta y uno).
CER_MAX_POR_FRASE = {"p18_0": 0.131, "p17_4": 0.026, "p16_4": 0.026, "p16_5": 0.041, "p15_0": 0.098, "p15_5": 0.026, "p14_3": 0.025, "p14_5": 0.022, "p13_3": 0.082, "p13_4": 0.05, "p12_0": 0.118, "p11_0": 0.035, "p11_2": 0.029, "p10_0": 0.02, "p10_3": 0.027, "p9_2": 0.046, "p7_0": 0.094, "p7_1": 0.032, "p6_0": 0.025, "p6_3": 0.031, "p6_4": 0.022, "p2_3": 0.04, "p1_0": 0.021, "p1_2": 0.035, "p1_4": 0.039}
TAIL_MAX_POR_FRASE = {}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={f"scene-{n:03d}": (0.23, 0.0, 0.0, 0.23) for n in range(65, 71)} | {"scene-032": (0.22, 0.0, 0.0, 0.22), "scene-022": (0.055, 0.0, 0.055, 0.0)},   # 10-dic: Lupos de BobMaddog04, webcam abajo a la izq.
    # clips SOLO del juego original o de Forever (R61): fuera expansiones, retail, SoD y servidores privados
    # 9-dic: canales con cara de streamer, avatar o rótulos propios encima en TODO el video (revisión de las hojas de medios)
    yt=dict(sufijo="World of Warcraft", min_s=90, max_min=240, alto=1080,
            evitar_canales=["WiseWizard", "Pixel & Profit", "Frostadamus", "Xaryu", "Kaghoegaming", "Nightman", "The Noticer",
                            "Classic Hardcore Moments", "Exploring World of Warcraft"],
            evitar_palabras=["reaction", "react", "podcast", "tier list", "news", "shorts", "#shorts", "trailer reaction",
                             "ai cine", "ai movie", "ai generated", "tbc", "burning crusade", "wotlk", "wrath", "lich king",
                             "cataclysm", "mists of pandaria", "mop ", "legion", "draenor", "dragonflight", "war within",
                             "shadowlands", "battle for azeroth", "retail", "season of discovery", " sod ", "sod phase",
                             "turtle wow", "turtle-wow", "private server", "epoch", "ascension", "warmane", "anniversary realm",
                             "7.3.5", "8.3", "10.2", "11.0", "cataclysm classic", "mists of pandaria classic", "pandaria", "1-90", "benchmark", "fps test", " ai ", "ai art", "midjourney", "lore"],
            fecha_min="20190515",   # 10-dic: nada antes de la beta de Classic (privados con «Classic» en el título)
            evitar_videos=[# 10-dic: revisión de hojas (privados 2017-19, Cataclysm, retail, webcams, textos encima)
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
                           "xKO-1U2d05o", "RXSH0CAPU8Q", "eBXxGB1jLBg", "4ucvipV7A9s", "RqXvfvyduwo", "cb8gP3GjIbs", "8ccdhTrnj_M"]),  # 9-dic: paladín no-muerto (no vanilla), vuelo, grabación de Cataclysm
)


ESCENAS = [
    # ---------- GANCHO ----------
    {"id": "gancho", "pre": 0.3, "frases": [
        "En el juego original, matar a un monstruo raro casi siempre terminaba igual: un objeto verde que nadie quería y una caminata larga de regreso.",
        "En World of Warcraft Forever, Blizzard metió cientos de objetos nuevos en el botín de los raros. Casi cada raro viejo trae ahora uno con su propio nombre.",
        "Hay un conjunto que solo sale de tres raros de Los Baldíos. Hay un dragón nuevo con una cabeza que vale una misión. Y hubo un raro que, por un error, no podía soltar su botín.",
        "Son veinte monstruos raros del nivel veinte al cincuenta, de menos a más valioso, cada uno con su zona, sus coordenadas y lo que suelta.",
        "[short pause] Y el número uno tiene truco: el premio grande de esa lista se consigue sin matar al raro más famoso de todos.",
    ]},

    # ---------- CÓMO LEER EL MAPA ----------
    {"id": "regla", "post": 1.2, "frases": [
        "Antes de empezar, cómo leer el mapa. Dorado es un raro normal, que puedes matar solo. Rojo, un élite raro: ve con cuidado o con alguien. Y la huella marca a los que un cazador puede domesticar.",
        "Los raros aparecen en varios puntos de su zona y muchos patrullan. Blizzard no publica sus tiempos de reaparición, así que si alguien te jura una hora exacta, desconfía.",
        "Y los porcentajes de botín salen de lo que registran los jugadores en Forever. Cuando la muestra es pequeña, te lo digo.",
    ]},

    # ---------- N.º 20: SEÑOR PESCADOR ----------
    {"id": "p20", "post": 1.5, "frases": [
        "Número veinte: el Señor Pescador, en el Marjal Revolcafango, nivel cuarenta y cuatro. Lo encuentras cerca de cincuenta y cuatro, sesenta y tres.",
        "Es un raro normal, sin élite, así que cualquier clase de ese nivel lo tumba sola.",
        "Y su tesoro es una caña de pescar destrozada. Blanca, de calidad común. Y cae casi la mitad de las veces.",
        "[deadpan] Lo gracioso es que, destrozada y todo, da más quince de pesca. Es decir: la caña rota de este señor pesca mejor que la tuya.",
        "Y la descripción del objeto lo admite sin vergüenza: sigue siendo sorprendentemente resistente.",
        "Si subes pesca mientras subes de nivel, este es de los raros más fáciles de aprovechar. Y si no pescas, por lo menos te llevas la anécdota.",
    ]},

    # ---------- N.º 19: BESTIA DE CLOACA ----------
    {"id": "p19", "post": 1.5, "frases": [
        "Número diecinueve: la Bestia de cloaca, nivel cincuenta. Y no vive en un pantano lejano: vive en los canales de Ventormenta.",
        "Sí. La capital de la Alianza tiene un crocolisco raro de nivel cincuenta nadando debajo de sus puentes, y la guardia de la ciudad lo considera un detalle decorativo.",
        "Ronda por el centro de los canales, cerca de cuarenta y siete, sesenta, y se mueve mucho: tiene decenas de puntos de aparición.",
        "En Forever suelta una mascota de compañía, la Cría de crocolisco, casi nueve de cada diez veces.",
        "Y para los cazadores es una de las pocas bestias raras domesticables que te puedes encontrar camino al banco.",
        "No te sube un solo punto de daño. Pero es el único raro de esta lista que puedes cazar en pantuflas.",
    ]},

    # ---------- N.º 18: SUPERVISOR RIGGER ----------
    {"id": "p18", "post": 1.5, "frases": [
        "Número dieciocho: el Supervisor Rigger, en la Sierra Espolón, cerca de sesenta y cuatro, cincuenta y uno. Élite raro de nivel veinticuatro.",
        "Suelta el Yelmo de supervisor, un casco azul de malla con fuerza, aguante… y más cinco de minería.",
        "Un casco que te ayuda a minar. El supervisor de una mina que, al morir, te hereda el puesto.",
        "Cae alrededor de un tercio de las veces, se liga al recogerlo y pide nivel veintiuno.",
        "Si eres guerrero o paladín y llevas minería, este casco te acompaña muchos niveles. Y ojo: es élite, así que a nivel veintiuno no entres de frente sin vendas.",
    ]},

    # ---------- OVERGEAR (tras el n.º 18, min ~4,5; ningún comentario pegado) ----------
    {"id": "overgear", "post": 2.6, "frases": [
        "Y si un élite como el Supervisor te tumba dos veces seguidas, a veces el problema no es el raro: es cómo estás jugando la pelea. Para eso existe el patrocinador de hoy.",
        "Este video lo patrocina Overgear, con su coaching para World of Warcraft Forever.",
        "Son sesiones individuales por horas, por voz o por texto. Y el que juega eres tú, con tu personaje, todo el tiempo.",
        "Un coach mira tus talentos, tu rotación y tus errores, con la versión del juego que está activa hoy.",
        "Porque las guías no siempre van al día, y una rama de talentos escrita antes del último ajuste ya puede estar desfasada.",
        "Y si todavía vas camino del sesenta, también te ayudan a llegar.",
        "Contra un élite raro, esto se nota: una rotación limpia es la diferencia entre llevarte su botín o pagar la reparación.",
        "Si reservas dos horas o más, ahorras un cinco por ciento, con reembolso en cada pedido.",
        "El enlace está en la descripción, y hay un código para ti.",
        "Usa el código CRONICAS10 y te llevas un diez por ciento de descuento.",
    ]},

    # ---------- N.º 17: MOSH'GRA ----------
    {"id": "p17", "post": 1.5, "frases": [
        "Número diecisiete: Mosh'gra, nivel cuarenta y uno, en los Claros del Río. Una zona que el juego original no tenía: es nueva de Forever, de nivel treinta y seis a cuarenta y cuatro, y en disputa.",
        "Mosh'gra pertenece a la facción de Orgrimmar, así que es presa de la Alianza. Lo encuentras cerca de sesenta y dos, treinta y seis.",
        "Y tiene la historia más triste de la lista. En las primeras semanas, un error le impedía soltar su botín raro. Nunca. Ni una vez.",
        "Blizzard lo arregló con un ajuste oficial, y por fin el mundo pudo ver el tesoro que guardaba con tanto celo.",
        "[deadpan] Unas hombreras verdes de cuero. Agilidad y un poco de aguante.",
        "Caen una de cada cinco veces y se pueden vender, porque se ligan al equiparlas. Para un pícaro o un druida de esos niveles, cumplen. Para la leyenda, no tanto.",
    ]},

    # ---------- N.º 16: VIEJO SALTARISCOS ----------
    {"id": "p16", "post": 1.5, "frases": [
        "Número dieciséis: el Viejo Saltariscos, un lobo raro de nivel cuarenta y dos en las Tierras del Interior, por quince, cincuenta y tres. Los cazadores lo pueden domesticar.",
        "Suelta unas botas verdes de cuero con agilidad y una propiedad muy rara: reducen el daño de las caídas.",
        "Unas botas para saltar riscos, que suelta un lobo que se llama Saltariscos. En Blizzard alguien se divirtió mucho ese día.",
        "La mala noticia: caen muy poco, menos de una de cada diez veces. La buena: se venden, y en algunos reinos hay quien las pone a más de diez de oro.",
        "PsicRockoZombie escribió que aún hay muchísimo por explorar, que no entiende a la gente que corre detrás de la mejor opción, y que se consumió los videos del canal como un degenerado.",
        "Gracias, Psic. Este raro es para ti: no es lo más eficiente del juego, pero es la clase de cosa que solo encuentra quien se detiene a mirar el mapa.",
    ]},

    # ---------- N.º 15: TREPAZOSO ----------
    {"id": "p15", "post": 1.5, "frases": [
        "Número quince: Trepazoso, una araña rara de nivel veinticuatro en las Laderas de Trabalomas. Su punto central está cerca de veintitrés, cincuenta y cuatro, pero patrulla una zona enorme.",
        "Suelta el Enjambre de arañas, la mitad de las veces: un objeto con cinco usos que invoca un enjambre de arañas que te protege durante diez minutos.",
        "Diez minutos de escolta de arañas, cada media hora. Para un personaje de nivel veintiuno que sube solo, es como contratar guardaespaldas con ocho patas.",
        "Y si las arañas no te alcanzan y te envenenan, Mauricio Ramírez tenía razón: en el video de los ajustes faltó la macro para limpiarte a ti mismo aunque tengas un foco puesto.",
        "Queda anotado, Mauricio. Los sacerdotes y los paladines te lo agradecen, y las arañas no.",
        "Y para los cazadores, Trepazoso también se puede domesticar.",
    ]},

    # ---------- N.º 14: LUPOS ----------
    {"id": "p14", "post": 1.5, "frases": [
        "Número catorce: Lupos, el lobo raro del Bosque del Ocaso, nivel veintitrés. Aparece hacia el oeste del bosque, entre veintidós, veintiséis y treinta y cuatro, treinta.",
        "Un clásico de siempre, pero con algo nuevo: su Bastón de Nocturno, en Forever, trae más dieciocho de daño y sanación con hechizos, que antes no tenía.",
        "Sale una de cada cuatro veces, pide nivel veinte y se puede vender. Para un brujo, un mago o un sacerdote que pasa por el Ocaso, es un salto enorme.",
        "Neuropsi nos contó que juega WoW por primera vez a sus cuarenta y un años, con una bruja de nivel veintidós y sin conocer a nadie.",
        "Para la misión de su súcubo cruzó medio mundo a pie, murió muchísimas veces por culpa de tigres y gorilas, y se escondió de la Horda en el camarote de un barco.",
        "Cuatro horas de estrés y una reparación completa, dos veces. [deadpan] Neuropsi, tu bruja tiene nivel para este bastón. Y Lupos, a diferencia de los tigres, solo es uno.",
    ]},

    # ---------- N.º 13: NARILLASANZ ----------
    {"id": "p13", "post": 1.5, "frases": [
        "Número trece: Narillasanz, un dragonante élite raro de nivel cuarenta y cuatro. Aparece en las Laderas de Trabalomas, cerca de sesenta y seis, ocho, junto al río, y también en las Montañas de Alterac.",
        "Suelta la Marca del Vuelo Rojo, un abalorio azul que da poder de ataque contra dragonantes y, al usarlo, absorbe setecientos trece de daño de fuego y te cura lo que absorbió.",
        "Sale casi una de cada cinco veces, y es de los pocos abalorios de esos niveles que te salvan la vida en vez de solo sumar números.",
        "Schicksal preguntó por qué leemos la última sílaba de Hydra como si fuera aguda.",
        "[deadpan] Schicksal, en un juego donde este dragón se llama Narillasanz y otro raro se llama Dro'zem el Blasfemo, el acento de Hydra es el menor de nuestros problemas. Pero anotado.",
        "Y un consejo: Narillasanz es élite y pega con fuego. Si vas solo, que sea con el nivel de sobra.",
    ]},

    # ---------- N.º 12: GÓLEM DE ASEDIO ----------
    {"id": "p12", "post": 1.5, "frases": [
        "Número doce: el Gólem de asedio, un élite raro de nivel cuarenta en las Tierras Inhóspitas. Tiene dos zonas de aparición, al oeste, cerca de doce, sesenta y cuatro, y al centro, por treinta y cinco, cuarenta y cuatro.",
        "Suelta el Cañón rompeasedios, un arma de fuego azul que al acertar dispara una bala en llamas que quema al enemigo durante nueve segundos.",
        "Cae más de un tercio de las veces y pide nivel treinta y siete.",
        "Para un cazador de esos niveles, un arma de fuego azul sin pisar una mazmorra es un regalo.",
        "[deadpan] Y el chiste se cuenta solo: para tener un cañón de asedio, tienes que desarmar al asedio.",
    ]},

    # ---------- N.º 11: ESCALDARON ----------
    {"id": "p11", "post": 1.5, "frases": [
        "Número once: Escaldaron, un dragón élite raro de nivel cuarenta y tres. Y este sí es nuevo de Forever: vive en una cueva de los Claros del Río, cerca de treinta, setenta y dos.",
        "Suelta una rodela azul de escamas de dragón, con mil cuatrocientos diez de armadura, aguante, resistencia al fuego y defensa. Cae más de una de cada cuatro veces.",
        "Pero lo bueno es la cabeza. La Cabeza de Escaldaron cae cuatro de cada diez veces e inicia una misión élite.",
        "Matas al dragón, le quitas la cabeza y alguien te da experiencia y recompensa por presumirla. El ciclo de la vida en Azeroth.",
        "TH3satogames escribió que estos videos son una chimba, que le entretienen resto y que los chistacos le gustan.",
        "Gracias, parcero. Este dragón es para ti: tiene su cabeza, su misión y su escudo. Lo único que no tiene es piedad.",
    ]},

    # ---------- N.º 10: LÍDER DE GUERRA KRAZZILAK ----------
    {"id": "p10", "post": 1.5, "frases": [
        "Número diez: el Líder de guerra Krazzilak, élite raro de nivel cuarenta y cinco en Tanaris. Aparece al norte de la zona, entre treinta y siete, veinticinco y cuarenta y dos, veintitrés.",
        "Suelta el Sello de líder de guerra, un anillo azul con doce de fuerza y seis de aguante. Cae más de un tercio de las veces.",
        "Un anillo de doce de fuerza a nivel cuarenta y dos es mucho, sobre todo cuando las alternativas son anillos verdes con nombres que nadie recuerda.",
        "Si eres guerrero o paladín de esos niveles, Krazzilak es una parada obligada camino a cualquier misión de Tanaris.",
        "[deadpan] Y guárdate el anillo: más adelante, en esta misma zona, hay otro raro que también quiere tu atención.",
    ]},

    # ---------- N.º 9: LORD CAPITÁN WYRMAK ----------
    {"id": "p9", "post": 1.5, "frases": [
        "Número nueve: el Lord capitán Wyrmak, un dragonante élite raro de nivel cuarenta y cinco en el Pantano de las Penas.",
        "No tiene un punto fijo: patrulla el pantano entero, con cientos de puntos registrados, de cuarenta y tres, cincuenta y tres hasta cincuenta y ocho, cuarenta y ocho.",
        "Suelta la Loriga de Wyrmak, un peto azul de placas con nueve de fuerza y veintiuno de aguante. Cae casi una de cada tres veces.",
        "Luis Gerardo preguntó si no hay nada para guerrero.",
        "Luis Gerardo, aquí tienes un peto de placas con veintiuno de aguante, que te suelta un capitán de dragones. [deadpan] Si esto no es para guerrero, el guerrero eres tú.",
        "Y como patrulla, no lo busques: deja que él te encuentre mientras haces misiones en el pantano.",
    ]},

    # ---------- N.º 8: ALMA DE TANARIS ----------
    {"id": "p8", "post": 1.5, "frases": [
        "Número ocho: de vuelta en Tanaris, el Alma de Tanaris. Un elemental élite raro de nivel cincuenta y uno, el más alto de esta lista, por el centro del desierto, cerca de cuarenta y nueve, treinta y ocho.",
        "Suelta Vientos de Tanaris, un abalorio azul con poder de ataque y resistencia a la naturaleza. Y su efecto es de los nuevos que dependen del lugar.",
        "Al usarlo, ralentiza a los enemigos cercanos un cincuenta por ciento durante diez segundos. Y en un desierto, un ochenta por ciento.",
        "Un abalorio que se vuelve más fuerte cuanta más arena haya alrededor. Y Tanaris, por si no lo notaste, es casi toda arena.",
        "Cae cuatro de cada diez veces. Para un cazador o un pícaro que va al sesenta, es un seguro de vida con cinco minutos de reutilización.",
    ]},

    # ---------- N.º 7: CAPATAZ LATIMILLO ----------
    {"id": "p7", "post": 1.5, "frases": [
        "Número siete: el Capataz Latimillo, élite raro de nivel veintidós en la Sierra Espolón, cerca de sesenta y uno, cincuenta y uno.",
        "Es el raro más bajo de esta lista, y suelta una de las mejores armas: el Abrasadermo de Latimillo.",
        "Una daga azul que, al acertar, puede quemar al enemigo con entre sesenta y siete y ciento uno de daño de fuego. Y pide nivel diecinueve.",
        "Una daga así, a ese nivel, normalmente te obliga a hacer una mazmorra entera con un grupo de desconocidos. Aquí basta con un capataz y un poco de paciencia.",
        "Cae un tercio de las veces. Para un pícaro, un chamán o un guerrero de nivel veinte, pocas cosas le ganan en todo Kalimdor.",
        "[deadpan] Y el nombre ya te avisa de su carácter: un capataz llamado Latimillo no está ahí para negociar horarios.",
    ]},

    # ---------- N.º 6: CUOREVAJA ----------
    {"id": "p6", "post": 1.5, "frases": [
        "Número seis: Cuorevaja, un dracoleón élite raro de nivel treinta y dos en Mil Agujas, al oeste del cañón, cerca de quince, cuarenta.",
        "Suelta la Sortija de corazón de dracoleón: un anillo azul con cinco de agilidad, cinco de aguante y quince de poder de ataque. Y pide nivel veintinueve.",
        "Quince de poder de ataque en un anillo de ese nivel es una barbaridad. Y cae una de cada tres veces, con más de cien muertes registradas.",
        "Dwien escribió que nuestros videos te hacen perder el tiempo, que los mejores métodos no están, y que claro, los mejores no interesa compartirlos.",
        "[deadpan] Dwien, aquí tienes un anillo que mucha gente ni sabe que existe, con coordenadas, nivel y porcentaje. Si quieres, también te paso la contraseña del wifi.",
        "Y para la próxima: si sabes los mejores métodos, compártelos tú. Los comentarios están abiertos y nosotros sí los leemos.",
    ]},

    # ---------- N.º 5: DIENTE PARTIDO ----------
    {"id": "p5", "post": 1.5, "frases": [
        "Número cinco: Diente partido, el felino raro de nivel treinta y siete en las Tierras Inhóspitas. Aparece cerca de cuarenta y cuatro, treinta y siete, y al norte, por cincuenta y tres, diecisiete.",
        "Para los cazadores es leyenda: una de las mascotas que más rápido atacan en todo el juego. Por eso siempre hay alguien esperándolo.",
        "Y en Forever trae algo nuevo: el Pellejo de diente partido, un peto verde de cuero con agilidad y aguante, que se puede vender.",
        "La descripción del objeto dice: la piel de un amigo caído. O sea, mientras un cazador lo domestica para que sea su mejor amigo, el pícaro de al lado se lo pone de chaleco.",
        "Capi preguntó por algo para el nivel treinta o cuarenta, para la montura.",
        "Capi, este pellejo se vende por unas cuantas monedas de oro: para la montura entera no alcanza. Pero si te sale, ya tienes la piel del gato. Solo te falta el caballo.",
    ]},

    # ---------- N.º 4: JADE ----------
    {"id": "p4", "post": 1.5, "frases": [
        "Número cuatro: Jade, un dragón verde élite raro de nivel cuarenta y siete en el Pantano de las Penas, al este, cerca de sesenta y nueve, cincuenta y seis.",
        "Suelta el Bastón onírico de vigía esmeralda: un bastón azul con diecinueve de intelecto, diecinueve de espíritu y cincuenta y seis de daño y sanación con hechizos.",
        "Cincuenta y seis de poder con hechizos a nivel cuarenta y cuatro. Hay bastones de nivel sesenta que te miran con envidia.",
        "Ojo: los registros de su botín todavía son pocos, así que el porcentaje puede cambiar. Pero se ha visto caer más de una vez.",
        "Ramsés pidió una guía para mago que no sea limpiar mazmorras.",
        "Ramsés, aquí tienes un bastón para mago, a nivel cuarenta y cuatro, y ni una sola mazmorra. Solo un dragón. [deadpan] Que, para un mago, es básicamente lo mismo que una mazmorra, pero con alas.",
    ]},

    # ---------- N.º 3: ARASH-ETHIS ----------
    {"id": "p3", "post": 1.5, "frases": [
        "Número tres: Arash-ethis, una serpiente alada rara de nivel cuarenta y nueve en Feralas, al norte, cerca de treinta y nueve, veintidós. Los cazadores la pueden domesticar.",
        "En Forever suelta una capa verde de escamas de serpiente alada, con diez de agilidad y un poco de golpe.",
        "Y aquí está el detalle: se liga al equiparla, así que se vende. Y para ser verde, se paga muy bien: entre doce y treinta y tres de oro, según el reino.",
        "Cae una de cada cuatro veces. Un raro normal, sin élite, que te puede pagar un buen pedazo de la montura en una sola muerte.",
        "Márcio Ford, que nos escribe desde Brasil, es cazador de la Horda de nivel cuarenta y seis y estaba buscando dónde farmear.",
        "Márcio, en tres niveles tienes una serpiente para domesticar y una capa para vender. Obrigado, y que la serpiente no te muerda primero.",
    ]},

    # ---------- N.º 2: AVANZADA DE LA ALIANZA ----------
    {"id": "p2", "post": 1.5, "frases": [
        "Número dos: no es un raro. Son cuatro. La Avanzada de la Alianza: cuatro élites raros de nivel veinticuatro y veinticinco que patrullan juntos por el sur de Los Baldíos.",
        "Pertenecen a Darnassus, así que son presa de la Horda. Y en el juego original solo soltaban un objeto de misión.",
        "En Forever, cada uno suelta un arma azul con su nombre. Marcus Bel, un bastón con veintiocho de daño y sanación con hechizos.",
        "Thora Plumaluna, una espada con agilidad y poder de ataque. Hannah Filohoja, una vara de sanación para la mano izquierda. Y Aean Río Veloz, un arco.",
        "Es lo más parecido a un jefe de mazmorra en mitad del mundo: cuatro élites a la vez, con un botín que compite con muchas mazmorras de esos niveles.",
        "[deadpan] Así que si eres de la Horda y ves a cuatro aventureros de la Alianza paseando juntos por Los Baldíos, no los saludes. Junta a tu grupo.",
    ]},

    # ---------- N.º 1: HUMAR Y LA BENDICIÓN DE KALIMDOR ----------
    {"id": "p1", "post": 1.5, "frases": [
        "Y número uno: Humar el Señor Orgulloso, el felino negro de Los Baldíos, élite raro de nivel veintitrés, cerca de sesenta y dos, treinta y tres. El sueño de todo cazador.",
        "En Forever suelta la Marca de líder de la manada, un amuleto azul, en los primeros registros casi siempre. Y esa marca es una pieza de un conjunto nuevo: la Bendición de Kalimdor.",
        "Las otras dos piezas las sueltan otros dos raros de la zona: Velocrín, con su Sello de las zhebras, y Takk el Saltarín, con su Capa de pellejo de raptor. Las dos caen casi siempre.",
        "Con dos piezas puestas, el conjunto te da un cinco por ciento de velocidad de movimiento en Los Baldíos y en la Sierra Espolón. A nivel veinte, sin montura, eso es oro.",
        "Y aquí está el truco que prometí: el bono pide dos piezas, no tres. Velocrín y Takk te lo dan solos. Humar es opcional.",
        "Lo cual es una suerte, porque los jugadores reportan entre doce y dieciocho horas entre una aparición de Humar y la siguiente. Y hay quien lleva más de cincuenta sin verlo.",
        "[deadpan] Hubo quien mató cinco veces a Velocrín mientras esperaba a Humar. Y los anillos sobrantes acabaron en el comerciante. Esa es la verdadera economía de Los Baldíos.",
    ]},

    # ---------- CIERRE ----------
    {"id": "cierre", "frases": [
        "Veinte raros, del nivel veinte al cincuenta, de los dos continentes. Y en casi todos, algo que el juego original no tenía.",
        "Todos los comentarios se leen. Cuéntame cuál de estos te salió a la primera, y cuál llevas días esperando.",
        "Si esta lista te ahorra una tarde de vueltas, suscríbete y compártela con tu hermandad.",
        "[deadpan] Y si ves a alguien parado junto al árbol de Humar desde hace seis horas, no le preguntes nada. Solo déjale agua.",
        "Nos vemos en la próxima crónica. Y nos vemos en Azeroth.",
    ]},
]
# CUENTA (10-dic, v1): 24 escenas · 3 382 palabras ≈ 22-24 min con el Profeta · Overgear empieza en la palabra 586 (~min 4)

TRANSICIONES = [("continua", 0.1)] * (len(ESCENAS) - 1)

LYRIA = dict(
    estilo="Epic fantasy orchestral underscore like a classic high-fantasy MMORPG soundtrack, instrumental only, no vocals.",
    escenas={},
    tramos=[   # OST de WoW por ZONA del raro (10-dic; temas en audio/wow, cada tramo <= 175 s)
        (['gancho', 'regla'], 'Legends of Azeroth'),
        (['p20'], 'Humedales'),                  # Marjal Revolcafango: pantano (tema de los Humedales)
        (['p19'], 'Ventormenta'),
        (['p18'], 'Mil Agujas'),                 # Sierra Espolón: cañones de Kalimdor
        (['overgear'], 'Posada'),
        (['p17'], 'Trabalomas'),                 # Claros del Río (Forever): bosque y ríos del norte de los Reinos del Este
        (['p16'], 'Tierras del Interior'),
        (['p15'], 'Trabalomas'),
        (['p14'], 'Bosque del Ocaso'),
        (['p13'], 'Trabalomas'),                 # Trabalomas / Alterac
        (['p12'], 'Garganta de Fuego'),          # Tierras Inhóspitas: roca y fuego
        (['p11'], 'Bosque del Ocaso'),           # cueva de Escaldaron: sombrío
        (['p10'], 'Tanaris'),
        (['p9'], 'Humedales'),                   # Pantano de las Penas
        (['p8'], 'Tanaris'),
        (['p7', 'p6'], 'Mil Agujas'),
        (['p5'], 'Garganta de Fuego'),
        (['p4'], 'Humedales'),
        (['p3'], 'Feralas'),
        (['p2', 'p1'], 'Baldíos'),
        (['cierre'], 'Legends of Azeroth'),
    ],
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
