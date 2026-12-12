# -*- coding: utf-8 -*-
"""GUION de «Los 20 MITOS de los Zombies de Call of Duty» (motor SECUENCIA YT, Expediente 141, 12-dic-2026).
Plantilla: videos/cod_bo3_cortado/ (misma fórmula). Tema del usuario (12-dic): Zombies con la fórmula de Mandela Zombies +
ELIMINADAS; ángulo de Claude con datos: MITOS que todos creímos (= «lo que recuerdas mal», sin «parte 2»).
Investigación: investigacion.md (subagente Opus 12-dic: videos de myth busting transcritos, wiki de CoD por su API, hojas de cuadros).
Voz: DAMIÁN de ElevenLabs (BPwS5yO6aXvwg8auqNwS), eleven_v4_turbo, PLANA. Cuenta 4 (1-3 sin saldo).
REGLA DE ORO: cada frase nombra algo que SE VE; si la voz manda escuchar algo, se OYE («post» = la voz calla y suena la cita).
La voz no cita fuentes (R22) ni nombra youtubers. Personas reales: ninguna en pantalla (Kennedy/Nixon/Castro solo como modelos
del juego). Nada de niños (Samantha niña: fuera) ni suicidio; sin símbolos nazis (Kino/Der Riese: solo cuadros limpios).
META DEL CANAL (usuario 12-dic): suscriptores para monetizar → la meta con cifra a la MITAD (meta1) y al CIERRE, sin anunciar pausa.
Tramos prohibidos (investigacion.md § E): ICGVewBx0xU@40 y 600-720 salvo recortado, ≥ 742 · Qwv09QPEW_I 180-192 y 228 ·
l-39eQi0naU 105-120, 165, 195 · F38oDZd6DX0@75 · ItgjmNZgxjA ≥ 112 · lr-qA28Mz9Y 118-122 y 286 · _HDZqb3YhTI entero.
"""

TITULO = "Los 20 MITOS de los Zombies de Call of Duty"   # 43 caracteres (12-dic; revisar_titulo OK)
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="BPwS5yO6aXvwg8auqNwS", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "sigh", "annoy", "frustr"),
           referencia=r"C:\FabricaAnimaciones\canales\voces_prueba\cod_mw4\s0_damian.mp3")
FONETICA = {}
# Nombres alemanes con sonido alemán (se aplica en silencio; no se vuelve a enseñar ni a mencionar)
FONETICA.update({"Kino der Toten": "Kíno der Tóten", "Der Riese": "Der Ríse", "Wunderwaffe": "Vúnderváfe", "Die Maschine": "Di Mashíne",
                 "Shi No Numa": "Shi no Núma"})
FONETICA.update({"Deadshot Daiquiri": "Dédshot Daikíri", "PhD Flopper": "Pi Eich Di Flóper", "Die Rise": "Dai Ráis",
                 "Rezurrection": "Resurrékshon", "Eviscerator": "Evíscereitor", "Marlton": "Márlton", "Ultimis": "Últimis"})
# 12-dic: oídas en voz/eval.json: Whisper solo cambia nombres en inglés (TranZit→Transit, Buried→Bury It, Time Bomb→Time Bond,
# Miu→Mew, zombis→zombies, «%») o la cola de ElevenLabs (frase que acaba hablando): el audio dice el guion completo.
CER_MAX_POR_FRASE = {k: 0.06 for k in ("p20_2", "p19_2", "gracias1_0", "gracias1_1", "p17_2", "p15_2", "p15_3", "p14_3", "p09_3",
                                       "p07_2", "p06_2", "p01_0", "p01_3", "p09_2")}
CER_MAX_POR_FRASE.update({"p10_0": 0.08, "p02_0": 0.09})   # «Dai Rice» y «Kino Der Thun»: la voz dice bien el nombre
TAIL_MAX_POR_FRASE = {"p09_2": 1.25, "p05_3": 1.25, "p01_2": 1.25}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    # sonidos que nombra la voz (§R17): el audio del clip sube donde es del juego y sin comentario (Vd6eEvV2vXM 0:31-0:43 y 3:43-4:10)
    ambiente_por={"scene-003": 0.6, "scene-079": 0.6, "scene-084": 0.8, "scene-085": 0.8},
    # (izq, arriba, der, abajo): rótulo blanco de ttzach arriba a la izquierda en TODOS sus cuadros, chat de Twitch, logos…
    recorte_por={
        # hojas medios_01-06 revisadas 12-dic
        "scene-006": (.12, .25, .12, 0), "scene-007": (.12, .25, .12, 0), "scene-008": (.12, .25, .12, 0), "scene-009": (.12, .25, .12, 0), "scene-010": (.12, .25, .12, 0), "scene-015": (.12, .25, .12, 0),
        "scene-016": (.12, .25, .12, 0), "scene-019": (.12, .25, .12, 0), "scene-020": (.12, .25, .12, 0), "scene-021": (.12, .25, .12, 0), "scene-023": (.12, .25, .12, 0), "scene-025": (.12, .25, .12, 0),
        "scene-035": (.12, .25, .12, 0), "scene-039": (.12, .25, .12, 0), "scene-040": (.12, .25, .12, 0), "scene-043": (.12, .25, .12, 0), "scene-044": (.12, .25, .12, 0),   # rótulos MYTH/BUSTED de ttzach
        "scene-089": (0, .10, .16, 0),            # GAME OVER de Kino: bandera arriba a la derecha fuera
        "scene-005": (0, .06, 0, .14), "scene-024": (0, 0, .12, .12), "scene-034": (.08, 0, .08, .16),   # chat, logo R, rótulo Wii
        "scene-049": (0, 0, .14, .14), "scene-050": (0, 0, .14, .14), "scene-051": (0, 0, .14, .14),   # logo TGJ
        "scene-064": (.12, .14, 0, 0), "scene-066": (.12, .14, 0, 0), "scene-067": (.12, .14, 0, 0),   # avatar del youtuber
        "scene-068": (0, 0, .16, .16), "scene-072": (0, 0, .16, .16),   # marca GAWLEY HD
        "scene-075": (0, .12, .12, 0), "scene-076": (0, .12, .12, 0), "scene-077": (0, .12, .12, 0),   # logo DALEK
        "scene-090": (0, .07, 0, 0), "scene-091": (0, .07, 0, 0),   # ULTERIOR COVERT
        "scene-092": (.24, .08, 0, .06), "scene-093": (.24, .08, 0, .06), "scene-094": (.24, .08, 0, .06), "scene-096": (.24, .08, 0, .06), "scene-099": (.24, .08, 0, .06),   # chat de Twitch
        "scene-095": (0, .06, .14, 0), "scene-102": (0, .06, 0, 0),   # «Strat Tester», «Musical Parts»
        "scene-038": (0, .10, .18, 0), "scene-036": (0, .10, .18, 0),   # logo IOWAGAMING
        "scene-056": (0, .11, 0, .11), "scene-058": (0, .11, 0, .11),   # franjas de cine del tráiler de 2008
    },
    yt=dict(sufijo="Call of Duty Zombies", min_s=60, max_min=240, alto=1080, evitar_canales=[]),
)

# SFX que nombra la voz (ElevenLabs, una vez; fab.py <v> sfx): el timbre del teléfono rojo y el cuchillo en la escotilla
SFX_ELEVEN = {
    "s_telefono": dict(prompt="Old red Soviet rotary telephone ringing loudly, mechanical metal bell, two long rings, in a concrete bunker",
                       seg=3.0),
    "s_escotilla": dict(prompt="Knife blade striking a heavy steel bunker hatch three times, metallic clang, then a faint muffled man's "
                        "voice calling from below", seg=3.5),
}

TRANSICIONES = [("continua", 0.1)] * 70
LYRIA = None   # OST oficial de Zombies (Kevin Sherwood, audio/ost/), nunca Lyria

# Comentarios (≤ 10 días a la publicación del 13-dic, ninguno usado; `yt repetidos` antes de la voz; ids en ESTADO.md):
#   @miuthugam3rotv739 (gracias1) · @Eldelosbonais38 (su recuerdo ES el mito 15) · @Viride13 «sub 373» (meta1 y cierre) ·
#   @ricardoarias5563 + @IJNLoverraa (gracias2) · @DavidLoredoMartinez + @lisperoza (gracias3).
#   Críticas reales: solo «AI slop» = voz IA (en «Evitar» de la fórmula) → ninguna contraburla (§R18 5-dic: se ponen menos).
# Citas: NINGUNA. La de Kennedy por el teléfono rojo (p03) NO la confirmó Whisper (12-dic: voces de auricular ilegibles) → fuera
#   la frase y su «post» antes de la voz (regla 10: lo que la voz manda escuchar SE OYE).
ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[serious] En dos mil once, más de cinco millones de personas vieron este video: cómo escapar de Kino der Toten en la ronda cincuenta.",
        "Hoy vas a ver cómo terminaba.",
        "Un teléfono rojo que suena en una base soviética. Un perro astronauta en la Luna. Y una ronda en la que los zombis vuelven a morir de un tiro.",
    ]},
    {"id": "intro_b", "frases": [
        "Expediente ciento cuarenta y uno. Veinte mitos de los Zombies que todos nos creímos, en el patio, en los foros y en YouTube. Unos eran mentira. Otros, para sorpresa de todos, eran verdad.",
        "Empezamos en Buried.",
    ]},
    {"id": "p20", "frases": [
        "Número veinte. La bomba que abría Buried gratis.",
        "El truco sonaba a mentira de patio: saca todo del banco, abre todas las puertas, y luego explota la Time Bomb.",
        "La Time Bomb te regresa a la ronda en que la plantaste: tus armas, tus perks y tus puntos. Y si esos puntos salieron del banco, vuelven al banco.",
        "Lo que no regresa es lo que abriste. Las puertas y las barreras se quedan abiertas. [deadpan] Era verdad: el pueblo entero, gratis. Primer mito, y ya salió cierto.",
    ]},
    {"id": "p19", "frases": [
        "En el diecinueve, el cerdo del Pentágono.",
        "En la sala inicial de Five cuelga un cerdo vivo de una grúa. Y en el patio se decía que, si lo matabas, el mapa se enfurecía: más zombis, y más rápidos.",
        "Se puede matar. Y no cambia nada. Misma ronda, mismo ritmo, los mismos zombis con bata de laboratorio.",
        "[deadpan] El cerdo solo es parte de una sala de pruebas. Lo único que se enfurece, es el cerdo.",
    ]},
    {"id": "gracias1", "frases": [
        "Miu escribió en el último expediente: algún día apareceré en un video por comentar rápido.",
        "[deadpan] Miu, hoy es ese día. Y para que conste: no fuiste el más rápido. Te elegimos por la fe.",
    ]},
    {"id": "p18", "frases": [
        "Número dieciocho. El mono en la ventana.",
        "Si tirabas una Monkey Bomb dentro de una barricada, la ronda siguiente te regalaba un Max Ammo. Eso juraban en todos los foros.",
        "Los potenciadores no se fijan en el mono. Salen de un ciclo: cada uno entra en una lista, y hasta que no salen todos, no vuelve a empezar.",
        "Lanzas el mono en la ventana de Shi No Numa, pasa la ronda, [short pause] y ningún Max Ammo. [deadpan] El mono, como siempre, solo vino a tocar los platillos.",
    ]},
    {"id": "p17", "frases": [
        "En el diecisiete, la nevera de la granja.",
        "En la casa de la granja de TranZit hay una nevera. El rumor: le tiras una granada, metes tu arma, y sale mejorada, como en el Pack-a-Punch.",
        "Falso. Pero lo que hace es casi igual de raro: guarda tu arma para la siguiente partida. Y te la puedes llevar a otro mapa: de TranZit a Die Rise, o a Buried.",
        "[deadpan] Y justo las armas con Pack-a-Punch, no se pueden guardar. La nevera que iba a mejorar armas, odia las armas mejoradas.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. La ruta B del autobús.",
        "En la estación de TranZit, el cartel de rutas tiene una A y una B. Y media comunidad buscó la forma de que el autobús tomara la segunda.",
        "No hay segunda. El autobús repite el mismo circuito para siempre: la estación, el restaurante, la granja, la central eléctrica y el pueblo. Y vuelta a empezar.",
        "[deadpan] La ruta B era decorado. Como el conductor: un robot que nunca te dejó elegir.",
    ]},
    {"id": "p15", "frases": [
        "En el quince, un recuerdo que nos mandó un espectador.",
        "Eldelosbonais escribe que, en el game over de Buried, los zombis se reían. Y que años después volvió a jugar, y ya no se reían.",
        "Buscamos las grabaciones más viejas del tema de Buried, subidas en dos mil trece. Ninguna tiene risa. La risa estaba en los primeros mapas de Black Ops 2, como TranZit, y desde Die Rise los game over ya no la llevan.",
        "Las versiones de Buried con risas que circulan son ediciones de fans, de años después. [deadpan] No te la quitaron en un parche. Tu memoria la trajo de TranZit.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. Double Tap, el doble de daño.",
        "Doble tiro, doble daño. Por eso nadie jugaba sin ella.",
        "El Double Tap original solo sube la cadencia: dispara un treinta y tres por ciento más rápido. El daño, igual. Y vacía el cargador antes.",
        "El que de verdad duplica las balas es Double Tap dos punto cero, que llegó con Black Ops 2. [deadpan] Y en Black Ops 6 volvió a ser solo cadencia. Doce años después, otra vez el mito.",
    ]},
    {"id": "p13", "frases": [
        "En el trece, la perk del tiro a la cabeza.",
        "Deadshot Daiquiri. Todo el mundo pensaba que multiplicaba el daño de los disparos a la cabeza.",
        "No sube el daño. Reduce la dispersión, quita el balanceo al apuntar, y mueve el apuntado automático del pecho a la cabeza.",
        "Por eso, en la versión de PC de Black Ops 1, donde con ratón no hay apuntado automático, costaba mil puntos en vez de mil quinientos. [deadpan] El propio juego te hacía descuento.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. No recojas el Max Ammo, que el juego te lo guarda.",
        "Si lo dejabas desaparecer, decían, el juego te lo devolvía más tarde, cuando de verdad lo necesitaras.",
        "Los potenciadores cuentan en cuanto aparecen, no cuando los recoges. Parpadean a los veinte segundos, y a los treinta, adiós. Si no lo coges, lo pierdes.",
        "[deadpan] Hubo veteranos que se lo creyeron hasta Black Ops 3. El Max Ammo no se guarda. Se va, como tu racha.",
    ]},
    {"id": "p11", "frases": [
        "En el once, la escalera de Kino der Toten.",
        "Junto al escenario del teatro hay una escalera que no se puede subir. Y arriba, contaban, esperaba una Wunderwaffe secreta.",
        "Hubo quien voló hasta arriba con trucos de consola. La pasarela está vacía: ni Wunderwaffe, ni nada.",
        "[deadpan] La escalera no lleva a ninguna parte. Como las discusiones del patio sobre ella.",
    ]},
    {"id": "meta1", "frases": [
        "Viride escribió que era el suscriptor trescientos setenta y tres. Hoy el expediente tiene cuatrocientos veintiuno.",
        "Para monetizar el canal hacen falta mil. Faltan unos quinientos ochenta. [deadpan] Si ya te creíste alguno de estos mitos, el botón de suscribirte es de lo poco que funciona a la primera.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. Una máquina de PhD Flopper, en el mapa de Die Rise.",
        "Desde el ascensor del inicio de Die Rise se ve una máquina de PhD Flopper, al fondo de un pasillo. Y todos buscaban la forma de llegar.",
        "Hubo videos enteros intentando arreglar ese ascensor para alcanzarla. Todos terminaban igual: se ve, pero no se compra.",
        "[deadpan] Lleva ahí desde dos mil trece. Tan cerca, que duele.",
    ]},
    {"id": "p09", "frases": [
        "En el nueve, el mensaje oculto de los mapas.",
        "Las iniciales de los cuatro packs de mapas de Black Ops 1, puestas en fila, forman la palabra FEAR. Miedo.",
        "Y con la última letra de los mapas de Black Ops 2 salía TEDD: TranZit, Die Rise, Mob of the Dead y Buried. Faltaba una Y. Témele al osito. Y todos esperaban un último mapa terminado en Y.",
        "El último mapa fue Origins. Termina en S. [deadpan] Fear Tedds. El osito no daba miedo. Daba una errata.",
    ]},
    {"id": "p08", "frases": [
        "Número ocho. Las armas fantasma de Der Riese.",
        "En World at War, la lista de armas de Der Riese incluía dos que nadie encontraba: el Type 99 y una escopeta recortada.",
        "Se decía que salían al terminar la trampa de moscas: disparar al panel con un arma mejorada, y buscar ositos por el mapa. Lo único que da, es un logro.",
        "El Type 99 nunca estuvo. En los archivos quedó su nombre mejorado, The Eviscerator, que solo aparece si fuerzas el arma por consola. [deadpan] Miles de tardes, buscando un arma que solo existía en un archivo.",
    ]},
    {"id": "gracias2", "frases": [
        "Ricardo dice que nunca hay que olvidar lo bueno que fue Black Ops 3, y que el canal va a crecer mucho. Y IJN lo encontró por casualidad, y no se cree que tenga tan poco tiempo.",
        "[deadpan] Ricardo, lo de crecer está en tus manos, y en las de quinientos ochenta más. IJN, esa casualidad se llama algoritmo. De nada.",
    ]},
    {"id": "p07", "frases": [
        "En el siete, la escopeta que se convertía en Ray Gun.",
        "En Black Ops 2 corría un truco: compras la Olympia de la pared, y te sale una Ray Gun. Sonaba a mentira de primo.",
        "Era verdad. Es una mejora oculta de TranZit, Die Rise y Buried. Matas cinco zombis seguidos sin tiros a la cabeza, sin cuchillo y sin reparar barreras.",
        "Y si nunca has pasado de la ronda diez en un mapa de Black Ops 2, la Olympia de la pared te da una Ray Gun, por el mismo precio. Al llegar a la diez, se pierde. [deadpan] Los primos tenían razón. Por una vez.",
    ]},
    {"id": "p06", "frases": [
        "Número seis. Los rituales de la caja.",
        "Dispararle al signo de interrogación. Acuchillarla cuatro veces. Girar, tirarse al suelo. Hubo videos de millones prometiendo la Ray Gun cada vez.",
        "La caja no mira lo que haces. Pero sí tiene reglas que casi nadie sabía: el osito nunca sale en los tres primeros usos de la caja en un sitio. Del cuarto al séptimo hay un quince por ciento, luego un treinta, y luego la mitad.",
        "Y en Shi No Numa, la Ray Gun no puede salir hasta que la caja se mueve. [deadpan] Todo ese ritual, para una máquina que solo sabe contar hasta tres.",
    ]},
    {"id": "gracias3", "frases": [
        "David se alegra de que la comunidad de Black Ops 3 siga viva, como en sus tiempos de preparatoria. Y Lis es nueva en el canal, y dice que le voló la cabeza.",
        "[deadpan] David, sigue viva, y se queja igual que en la prepa. Lis, bienvenida: aquí las cabezas vuelan. Con Deadshot, ya sabes que no.",
    ]},
    {"id": "p05", "frases": [
        "En el cinco, el perro de la Luna.",
        "En Moon se decía que, si hacías algo, aparecía un perro astronauta. En Black Ops 1 nadie lo vio jamás, y se dio por falso.",
        "Pero en la versión de Moon de Black Ops 3, matas a un perro infernal en el Área 51, disparas a todos los ositos de la caja,",
        "y aparece el perro del espacio. [deadpan] El bulo se volvió pascua. Tardó años, pero llegó a la Luna.",
    ]},
    {"id": "p04", "frases": [
        "Número cuatro. Alguien encerrado en el búnker de Nuketown.",
        "En Nuketown Zombies hay una escotilla de búnker que no se abre. Si la acuchillas, se oye a alguien dentro. La comunidad dijo que era Marlton, el de TranZit, y que algún día se podría entrar.",
        "La voz era de Marlton. Y la escotilla tardó seis años en abrirse: en Alpha Omega, de Black Ops 4, se baja al búnker, y a Marlton se le oye ahí dentro.",
        "[deadpan] Seis años encerrado. Ni en Alcatraz.",
    ]},
    {"id": "p03", "frases": [
        "En el tres, los teléfonos de Ascension.",
        "Mucha gente recuerda a medias un teléfono rojo en la base soviética, donde se oía algo. Otros lo daban por inventado.",
        "Es verdad. Hay tres teléfonos rojos que suenan cada pocos minutos. Si contestas, oyes a los personajes de Five, desde el Pentágono, en plena partida.",
        "Y en la versión de Black Ops 3, las llamadas cambian: ahora se oye a los Ultimis, atrapados en Call of the Dead. [deadpan] La línea roja de la Guerra Fría, convertida en el contestador de los Zombies.",
    ]},
    {"id": "p02", "frases": [
        "Número dos. La salida secreta de Kino der Toten.",
        "Enero de dos mil once. Se sube un video: la ronda cincuenta de Kino, con la salida secreta. Hoy tiene más de cinco millones de vistas.",
        "Llega a la ronda cincuenta, se mete en el fuego, y aparece la salida: Game Over. Sobreviviste cincuenta rondas.",
        "Ningún mapa de aquella época tenía salida. Pero Treyarch la hizo real: en Black Ops Cold War existe la extracción, y en Die Maschine, desde la ronda diez, un helicóptero te saca. [deadpan] Cinco millones esperando un helicóptero. Llegó nueve años tarde.",
    ]},
    {"id": "p01", "frases": [
        "Y el número uno. La ronda en la que los zombis vuelven a morir de un tiro.",
        "En los foros se decía que, más allá de la ronda ciento sesenta, había rondas en las que todo moría de un disparo. Sonaba a cuento.",
        "Es verdad, y por un error de código. La vida de los zombis crece un diez por ciento cada ronda, desde la décima. En la ronda ochenta y tres ya pasa del millón. En la ciento sesenta y dos, de dos mil millones.",
        "En la ciento sesenta y tres se pasa del tope: dos mil ciento cuarenta y siete millones. El número se vuelve negativo, y el juego, que no acepta zombis con vida negativa, los saca con la vida de la ronda uno.",
    ]},
    {"id": "p01b", "frases": [
        "Black Ops 2 y 3 lo taparon poniendo un tope en la ronda ciento sesenta y dos. Y Black Ops 4 lo devolvió en modo Hardcore, con efectos aún más raros: con vida negativa, la bomba nuclear ya no los mata.",
        "[deadpan] El mito más loco de la lista era verdad. Ciento sesenta y tres rondas, para que el juego se rinda antes que tú.",
    ]},
    {"id": "cierre", "post": 1.5, "frases": [
        "Expediente cerrado. Veinte mitos: unos eran mentira, y unos cuantos, verdad.",
        "Viride fue el trescientos setenta y tres. Para llegar a los mil y monetizar el expediente faltan unos quinientos ochenta. Si te suscribes, deja tu número en los comentarios: todos se leen, y los mejores salen en el siguiente.",
        "Y si quieres más recuerdos que nunca pasaron, aquí tienes los veinte efectos Mandela de los Zombies. [short pause] Retírate, soldado.",
    ]},
]
