# -*- coding: utf-8 -*-
"""GUION de «Los 20 CAMBIOS de los Zombies de Call of Duty» (motor SECUENCIA YT, Expediente 141, 18-dic-2026).
Plantilla: videos/cod_sin_resolver/ (misma fórmula). Tema elegido por Claude con datos (§R45/§R79): tema 2 de la fórmula del
17-dic («CAMBIOS», 5.º de la familia «recuerdas mal»; el tema 1 ya salió y H-MITOS proyecta ✓). investigacion.md = subagente
Opus del 18-dic: 31 candidatos con fuente, 20 + 11 reservas.
UNA variable contra MITOS: el mecanismo (recuerdo falso → cambio REAL entre versiones, las dos en pantalla).
Voz: DAMIÁN de ElevenLabs (BPwS5yO6aXvwg8auqNwS), eleven_v4_turbo, PLANA.
REGLA DE ORO: cada frase nombra algo que SE VE; si la voz manda escuchar algo, se OYE («post» = la voz calla y suena la cita).
La voz no cita fuentes (R22) ni nombra youtubers. Personas reales: ninguna en pantalla (George Romero = el zombi del juego).
Sin símbolos nazis: Nacht, Verrückt, Kino y Der Riese de WaW/BO1 solo con cuadros limpios; el n.º 1 se cuenta con el TÍTULO
de la intro (texto) y con cuadros de la versión de BO3, nunca con una bandera.
Orden del investigador con cambios (análisis §R77 del 18-dic: 20-18 = Zombies clásicos reconocibles con veredicto rápido; lo
técnico al medio): 20 letrero del PaP · 19 Thompson · 18 mono del iPhone · 17 Springfield · 16 relojes · 15 Deadshot de PC ·
14 neveras de Die Rise · 13 Nacht mudo (cita) · 12 PhD → Widow's Wine (reserva R3; sube por el n.º 12 del investigador, Gorod
Krovi en PC, fuente única y sin video de PC confirmado) · 11 Wii · 10 Alcatraz · 9 The Giant · 8 Moon solo · 7 Classified ·
6 Call of the Dead móvil · 5 Wunderwaffe · 4 Kino del iPhone · 3 meteorito · 2 DS · 1 «Nazi Zombies».
GANCHO (§R77: prueba visual en ≤ 6 s + «no es lo único» con 3 imágenes + anuncio en UNA frase con adelanto del n.º 20):
meteorito rojo → azul; Nacht → Die Maschine y Der Riese con nieve en el Kit Atlas (Gavilán, ≤ 10 %, solo aquí); Alcatraz sin
puente (clip).
META DEL CANAL: suscriptores para monetizar (577 el 18-dic) → meta con cifra a la MITAD (meta1) y al CIERRE, sin anunciar pausa.
"""

TITULO = "Los 20 CAMBIOS de los Zombies de Call of Duty"   # 45 caracteres
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="BPwS5yO6aXvwg8auqNwS", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "sigh", "annoy", "frustr"),
           referencia=r"C:\FabricaAnimaciones\canales\voces_prueba\cod_mw4\s0_damian.mp3")
FONETICA = {}
# Nombres alemanes con sonido alemán (heredado de MITOS y Mandela Zombies; se aplica en silencio)
FONETICA.update({"Nacht der Untoten": "Najt der Úntoten", "Kino der Toten": "Kíno der Tóten", "Verrückt": "Ferrúkt",
                 "Der Riese": "Der Ríse", "Wunderwaffe": "Vúnderváfe", "Die Maschine": "Di Maschíne", "Shi No Numa": "Shi no Núma",
                 "Richtofen": "Ríjtofen"})
FONETICA.update({"Deadshot Daiquiri": "Dédshot Daikíri", "PhD Flopper": "Pi Eich Di Flóper", "Die Rise": "Dai Ráis",
                 "Kar98k": "Kar noventa y ocho ka"})
# 18-dic-2026: Whisper escribe mal los nombres (Najt der Úntoten → «Neicht de untoten», Der Ríse → «Derrize», Die Rise → «Dai Rice»,
# Ferrúkt → «Ferruct», Juggernog → «Juggernaut», Zinedine → «Simedín», Azumi → «asumí»); transcripción completa y bien terminada
# comprobada en voz/eval.json → se aceptan con CER ≤ 0,10 y cola ≤ 0,85 (ElevenLabs corta justo al final de la frase).
_NOMBRES = ("intro_b_0", "p20_4", "p19_0", "p18_2", "p18_4", "p17_0", "p17_2", "p16_4", "p15_1", "p14_0", "p14_5", "p13_1",
            "p09_4", "p08_1", "p06_4", "p05_1", "p05_5", "p04_1", "p01_1", "p01_4", "p01_5")   # renumeradas tras ampliar el guion
CER_MAX_POR_FRASE = {k: 0.10 for k in _NOMBRES}
TAIL_MAX_POR_FRASE = {k: 0.85 for k in _NOMBRES}
# frases nuevas con nombres (Dempsey/Nikolai/Takeo, Spas doce, Dead Ops Arcade): solo CER; la cola se comprueba al elegir
TAIL_MAX_POR_FRASE["p01_1"] = 0.92   # 18-dic: termina bien («…en dos mil ocho»), cola 0,86
CER_MAX_POR_FRASE.update({k: 0.10 for k in ("p13b_1", "p06_2", "p04_2", "p07_4", "p14_3")})   # p14_3: «Transit»

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    # sonidos que nombra la voz (§R17): se rellenan tras `beats` (p13: los Ultimis hablando en el Nacht de BO1) — ANTES de `bajar`
    ambiente_por={"scene-040": 1.6},   # p13: los cuatro hablando en el Nacht de Black Ops (szhGQHMCNXk 94 s, «Will rush it…»)
    # (izq, arriba, der, abajo): se rellena tras revisar las hojas de medios
    recorte_por={
        # cropdetect 19-dic: iPhone con franjas a los lados (154 px de 1920)
        "scene-016": (.085, 0, .085, 0), "scene-017": (.085, 0, .085, 0), "scene-018": (.085, 0, .085, 0), "scene-019": (.085, 0, .085, 0), "scene-020": (.085, 0, .085, 0),
        # hojas medios_01-09 revisadas 18-dic (revisor Opus): marcas de agua, contadores, franjas, rótulos
        "scene-012": (0, .05, 0, 0),                                  # BANDICAM arriba
        "scene-030": (0, 0, 0, .19), "scene-033": (0, 0, 0, .19),     # marca GameFront abajo (2 renglones: logo + URL; .10 dejaba el logo, 19-dic MASTER)
        "scene-068": (0, .16, 0, 0), "scene-067": (0, .16, 0, 0), "scene-053": (0, .13, 0, 0), "scene-069": (0, .16, 0, 0), "scene-070": (0, .16, 0, .02),  # contador de speedrun / logo GAMERZ CREED (Moon, fx_04-05)
        "scene-071": (0, .19, 0, .04),                                  # logo GAMERZ CREED (.13 dejaba «CREED», 19-dic MASTER)
        "scene-073": (0, 0, 0, .13),                                  # rótulo «Classified Hellhound Round» abajo
        "scene-077": (0, .15, 0, .14), "scene-081": (0, .14, 0, .14), "scene-099": (0, .18, 0, .18), # franjas de cinemática
        "scene-080": (.165, .055, .165, .055),                            # iPhone con franjas a los lados
        "scene-082": (0, .14, 0, 0), "scene-083": (0, .14, 0, 0), "scene-084": (0, .14, 0, 0), "scene-086": (0, .14, 0, 0),     # «Vanilla Survival» arriba
        "scene-096": (0, 0, .27, 0), "scene-097": (0, 0, .27, 0), "scene-098": (0, 0, .27, 0), "scene-100": (0, 0, .27, 0),  # rótulo DS / facecam a la derecha
    },
    yt=dict(sufijo="Call of Duty Zombies", min_s=60, max_min=240, alto=1080, evitar_canales=[]),
)

SFX_ELEVEN = {}
TRANSICIONES = [("continua", 0.1)] * 70
LYRIA = None   # OST oficial de Zombies (audio/ost/), nunca Lyria

# Comentarios (≤ 10 días al 21-dic, ninguno usado; `yt repetidos` antes de la voz; ids en ESTADO.md):
#   @ArmandoGarcia-c8j (p18) · @lopezzinedine1213 (p16, Nacht → Die Maschine) · @AzumiAndreaSantacruz (p14, CORRECCIÓN aceptada
#   a MITOS: la nevera sí guarda armas con Pack-a-Punch) · @soloalaya (p11) · meta1: @josegaiming5225 567, @sorciagonzalezsigfridrafae914
#   560 (pide tutoriales), @djf3r497 556 (Honduras). Críticas reales: 0 en la ventana (las de «voz IA» van al usuario) → ninguna contraburla.
ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[serious] Fuera de Shi No Numa hay un meteorito gigante. En dos mil nueve era rojo. Hoy es azul.",
        "Nadie te avisó. Y no es lo único.",
    ]},
    {"id": "intro_b", "frases": [
        "El primer mapa de la historia, el viejo búnker de Nacht der Untoten, hoy no es más que la superficie de otro mapa. La fábrica de Der Riese amaneció con nieve, y su caja ya no te espera junto a la palanca. Y Alcatraz perdió su puente.",
        "[deadpan] Lo jugaste mil veces. Pero solo una versión. Expediente ciento cuarenta y uno: veinte cambios que nadie anunció, y el veinte está en la máquina que más has mirado.",
    ]},
    {"id": "p20", "frases": [
        "Número veinte. El letrero del Pack-a-Punch.",
        "En World at War, en Der Riese, las letras de la máquina van sobre cuadrados de colores vivos.",
        "Desde Black Ops, son rombos de colores desteñidos, en todas las versiones que vinieron después.",
        "Es lo que miras cada vez que esperas tu arma mejorada. Lo miraste cientos de veces, y nunca lo leíste.",
        "Y la máquina nació justo ahí, en Der Riese: en Nacht, Verrückt y Shi No Numa, en dos mil ocho, no existía.",
        "[deadpan] La máquina más famosa de los Zombies se cambió el logo. Y nadie firmó la queja.",
    ]},
    {"id": "p19", "frases": [
        "En el diecinueve, la oferta del primer mapa de todos.",
        "En el Nacht de World at War, la pared del Thompson dice mil quinientos puntos. Lo compras, y te cobra mil doscientos.",
        "En la versión de Black Ops lo corrigieron: el letrero y el precio, por fin, dicen lo mismo.",
        "En la ronda uno, cada tabla que ponías en una ventana te daba diez puntos. Esos trescientos de diferencia eran treinta tablas.",
        "Era el arma de la primera pared, la que casi todos compraban. Y casi nadie miraba cuánto le descontaban.",
        "[deadpan] Trescientos puntos de descuento, en el primer mapa de la historia. La única oferta que los Zombies te han dado.",
    ]},
    {"id": "p18", "frases": [
        "Número dieciocho. El mono del iPhone.",
        "En consola, el mono se lanza lejos. En los Zombies para iPhone de dos mil nueve, no: lo activas, y se te cae a los pies.",
        "Atrae también a los perros. Y si explota, te tumba aunque tengas Juggernog.",
        "Y en el Nacht del iPhone, el armario de arriba no vendía lo de siempre: vendía un lanzallamas, por dos mil puntos.",
        "Y en el Shi No Numa del iPhone, la Wunderwaffe no salía de la caja: se ganaba cavando una tumba.",
        "Armando dice que siempre cena con estos videos. [deadpan] Buen provecho, Armando. Pero si el mono es de iPhone, aleja el plato.",
    ]},
    {"id": "p17", "frases": [
        "En el diecisiete, el rifle equivocado de Verrückt.",
        "El manicomio está partido en dos: armas americanas de un lado, alemanas del otro. En el juego de dos mil ocho, esa pared del lado americano vendía un rifle Springfield.",
        "En la versión de Black Ops, esa misma pared vende un Kar98k.",
        "Un rifle de cerrojo por otro, en la primera pared. Y como casi nadie compra rifles de cerrojo, casi nadie lo vio.",
        "[deadpan] El lado americano, armado con un rifle alemán. En un manicomio, nadie lo cuestionó.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. El reloj de los potenciadores.",
        "En el Nacht de dos mil ocho, cuando agarrabas un Insta-Kill o un Doble Puntos, el juego te ponía un temporizador con los segundos que te quedaban.",
        "En Black Ops se lo quitaron. Solo queda el icono que parpadea. [deadpan] Te quitaron el reloj, para que corrieras más.",
        "Y en esa misma versión, la caja de Nacht empezó a dar la Thundergun y los monos.",
        "Zinedine ama cómo pronuncio los mapas en alemán, y recuerda un mapa que estiraba Nacht hacia el fondo. No lo soñaste: es Die Maschine, de Cold War. Nacht es solo su superficie.",
    ]},
    {"id": "p15", "frases": [
        "En el quince, la Deadshot de los de PC.",
        "En Black Ops, la Deadshot Daiquiri cuesta mil quinientos puntos en consola. En PC, mil.",
        "En PC, la bebida no te ayudaba a apuntar, así que te la dejaban más barata.",
        "Si jugaste en PC, pagaste quinientos puntos menos, y nunca supiste por qué.",
        "En Black Ops 2 y en Black Ops 3, volvió a costar mil quinientos en todas las plataformas.",
        "[deadpan] Lo único en los Zombies con descuento por no funcionar.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. Las neveras de Die Rise.",
        "En TranZit, una nevera te guardaba un arma para la siguiente partida, y un banco te guardaba los puntos. Die Rise salió en dos mil trece sin ninguno de los dos.",
        "Llegaron después, con un parche: el casillero es una nevera de la sala de la luz. Y el banco, son dos regaderas.",
        "Mientras tanto, los puntos que tenías ahorrados en el banco de TranZit no tenían a dónde ir.",
        "Y hablando de neveras: en los mitos dijimos que la de TranZit no guardaba armas con Pack-a-Punch. Azumi nos corrigió, y tiene razón: las mejoradas sí se guardan. Las que no entran son las armas maravilla.",
        "[deadpan] Gracias, Azumi. Hasta este expediente recibió su parche.",
    ]},
    {"id": "p13", "post": 5.0, "frases": [
        "En el trece, el Nacht que se quedó callado.",
        "En el Nacht de Black Ops, los cuatro personajes hablan sin parar, con frases de Der Riese. Escúchalos tú mismo.",
    ]},
    {"id": "p13b", "frases": [
        "En la versión de Black Ops 3 son los mismos cuatro. Y no dicen ni una palabra.",
        "[deadpan] Por fin, un Richtofen que no dice ni una sola palabra.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. La bebida que desapareció.",
        "La PhD Flopper te protegía de tus propias explosiones.",
        "Estaba en Ascension, Shangri-La y Moon de Black Ops: te tirabas de panza, y explotabas.",
        "En sus versiones de Black Ops 3, la máquina ya no está. En su lugar está Widow's Wine, la de las telarañas.",
        "Widow's Wine también te protege, pero a su manera: si un zombi te toca, lo atrapa en una telaraña.",
        "Y Double Tap, de paso, se convirtió en Double Tap dos.",
        "[deadpan] Cambiaron la explosión por una telaraña. Del soldado kamikaze, a la araña.",
    ]},
    {"id": "p11", "frases": [
        "En el once, el Pack-a-Punch de la Wii.",
        "En PlayStation, Xbox y PC, el arma mejorada sale con su camuflaje de siempre. En la Wii, salía pintada de amarillo y azul.",
        "Y en el Kino de la Wii había un arma en la pared que ninguna otra consola tuvo: una AUG, junto a la trampa del escenario.",
        "Costaba mil doscientos puntos, y la máquina del Pack-a-Punch de la Wii tenía colores más chillones que en las demás consolas.",
        "Y la Thundergun de la Wii se podía recargar a medio cargador.",
        "[deadpan] La Wii no tenía los mejores gráficos. Pero tenía la AUG.",
        "Soloalaya preguntó si podía salir en el siguiente video. [deadpan] Petición aprobada. Este cambio, por lo menos, sí lo anunciamos.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. Alcatraz, sin puente.",
        "Mob of the Dead, en Black Ops 2, termina en el puente Golden Gate. Su remake de Black Ops 4, Blood of the Dead, lo borró entero, y dejó solo medio tejado.",
        "Era el gran escape de Alcatraz, en la noche de año nuevo de mil novecientos treinta y tres.",
        "Era el puente donde se decidía el final del Easter egg. En la versión nueva no queda ni rastro de él.",
        "Y la Mule Kick del muelle ya no está. El muelle está destruido. Y de vez en cuando, la grúa saca su máquina del agua.",
        "A cambio, abrieron una entrada nueva a la sala del inicio.",
        "[deadpan] Ahí tienes tu tercera arma. En el fondo de la bahía.",
    ]},
    {"id": "meta1", "frases": [
        "José fue el suscriptor quinientos sesenta y siete. Sorcia fue el quinientos sesenta, y pregunta si haremos tutoriales de los Easter eggs. Y desde Honduras llegó el quinientos cincuenta y seis.",
        "[deadpan] Sorcia, el único tutorial que te debo es este: para monetizar el expediente hacen falta mil, y vamos en quinientos setenta y siete. Faltan unos cuatrocientos veinte. Paso uno, el botón rojo. No hay paso dos.",
    ]},
    {"id": "p09", "frases": [
        "En el nueve, la fábrica con nieve.",
        "Der Riese, en World at War, no tenía nieve. Su remake de Black Ops 3, The Giant, sí. Y la caja, que siempre empezaba junto a la palanca de la luz, ahora sale donde quiere.",
        "En Xbox One, ni la nieve llegó a tiempo: The Giant estuvo sin nevar hasta un parche de febrero de dos mil dieciséis.",
        "El arreglo llegó el ocho de febrero, tres meses después del lanzamiento.",
        "Las bebidas cambian de sitio en cada partida. Y los zombis, ahora, tienen los ojos rojos.",
        "Es la misma fábrica, ladrillo por ladrillo. Por eso casi nadie miró dos veces.",
        "[deadpan] Un parche para que nevara. Hasta el invierno tuvo que actualizarse.",
    ]},
    {"id": "p08", "frases": [
        "Número ocho. El apocalipsis para un jugador.",
        "En el Moon de Black Ops, el gran plan de Richtofen pedía jugar en equipo, y cumplir requisitos previos. En la versión de Black Ops 3 se puede hacer solo, y sin requisitos.",
        "Y si lo juegas solo, siempre eres Richtofen.",
        "Por primera vez, el final más grande de la saga no dependía de que tus amigos se conectaran.",
        "Era el final de la primera gran historia de los Zombies: la Tierra en llamas, vista desde la Luna.",
        "[deadpan] En dos mil once, para destruir la Tierra necesitabas tres amigos. En dos mil diecisiete, bastabas tú.",
    ]},
    {"id": "p07", "frases": [
        "En el siete, el Pentágono cambió de ronda especial.",
        "En Five, la ronda especial era la del ladrón del Pentágono, que te robaba el arma. Hace unos expedientes te dijimos que Five nunca tuvo perros.",
        "En su remake de Black Ops 4, Classified, el ladrón ya no está. Llegan los perros. Y el edificio creció: archivos, oficinas, y una sala de servidores.",
        "Y las ventanas del laboratorio ya no se abren al dar la luz.",
        "Y no era el primer parche silencioso de Five: en el cuarto del Pack-a-Punch, una revista con el gorila de Dead Ops Arcade quedó tapada por otra, con el cohete de Ascension.",
        "[deadpan] Siete años después, al Pentágono le llegaron los perros. Y al ladrón, el despido.",
    ]},
    {"id": "p06", "frases": [
        "Número seis. Call of the Dead, ya sin estrellas de cine.",
        "En el primer Black Ops, al mapa Call of the Dead lo juegan cuatro actores famosos de Hollywood, con el zombi de George Romero de jefe. En la versión para celular de dos mil doce, los actores desaparecen, y juegas con los cuatro de siempre.",
        "Los cuatro de siempre: Dempsey, Nikolai, Takeo y Richtofen. Y el mapa también cambió un poco.",
        "Se llamó la versión del director. Y sin los actores, también desapareció su Easter egg.",
        "[deadpan] George sí se quedó. El presupuesto alcanzó para el zombi. Para los actores, no.",
    ]},
    {"id": "p05", "frases": [
        "En el cinco, el arma maravilla que te robaba la vida.",
        "En el Der Riese de World at War, si la descarga de tu propia Wunderwaffe te alcanzaba, un error te quitaba el efecto del Juggernog para siempre. El icono seguía en pantalla. La vida extra, no.",
        "Y nadie lo notaba, porque el icono te decía que seguías protegido.",
        "En Black Ops lo arreglaron. Y de paso, la Wunderwaffe mejorada dejó sus circuitos rojos, y salió dorada.",
        "Mientras tanto, en World at War, morías de dos golpes, y le echabas la culpa a tu puntería.",
        "[deadpan] Dos mil quinientos puntos de Juggernog, convertidos en una calcomanía.",
    ]},
    {"id": "p04", "frases": [
        "Número cuatro. El Kino del iPhone.",
        "Black Ops Zombies para iPhone salió en dos mil once con Kino der Toten, y sin Ray Gun. La Ray Gun llegó dos meses después, con una actualización.",
        "Con esa misma actualización llegaron también los monos, y la escopeta Spas doce.",
        "Y la actualización trajo algo más: puntos que se compraban con dinero real, para abrir puertas, comprar bebidas, o revivir.",
        "En el iPhone, además, no había límite de bebidas. Y la Thundergun no mandaba a volar a los zombis: los hacía ceniza.",
        "[deadpan] El primer Zombies donde la ronda cien se pagaba en el banco. En el de verdad.",
    ]},
    {"id": "p03", "frases": [
        "En el tres, el meteorito del principio.",
        "Fuera de Shi No Numa, junto al camino al almacén, hay un meteorito gigante de Elemento ciento quince. Tanto en World at War como en el primer Black Ops, la piedra es roja.",
        "En la versión de Black Ops 3 es azul. Igual que el fragmento que sale en la intro de Origins: el remake cambió la piedra para que encajara con la historia nueva.",
        "Cuatro años antes, Origins había enseñado el Elemento ciento quince en azul. Y el meteorito de Shi No Numa se quedó del color equivocado.",
        "[deadpan] Cuando la historia no cuadra, se pinta la piedra.",
    ]},
    {"id": "p02", "frases": [
        "Número dos. Los Zombies del DS.",
        "Black Ops también salió en Nintendo DS. Y tenía Zombies. Pero con cuatro mapas que no existen en ningún otro Call of Duty: una casa, un mirador, un templo y unas instalaciones.",
        "En consola, la partida empieza con la pistola de siempre. En el DS, con una Makarov, y nada más.",
        "Sin bebidas, sin Pack-a-Punch y sin armas maravilla. Empiezas con una Makarov, y los zombis te matan de un golpe, desde la ronda uno.",
        "Lo hizo otro estudio, con el mismo nombre en la caja. Y casi nadie lo jugó.",
        "[deadpan] El Zombies más difícil de la saga cabía en un bolsillo.",
    ]},
    {"id": "p01", "frases": [
        "Y el número uno. El nombre del modo.",
        "La intro del primer mapa, en World at War, terminaba con el título del modo: Nazi Zombies. Así se llamó en dos mil ocho.",
        "En la versión de Black Ops 3, de dos mil diecisiete, la misma intro dice: Call of Duty Zombies. Y en los ocho mapas remasterizados se borraron la palabra, las banderas y los símbolos.",
        "En su lugar quedaron cruces de hierro y emblemas del ejército alemán. Y no era la primera vez: el Kino del iPhone ya había cambiado esos símbolos por águilas en dos mil once.",
        "Solo se salvaron dos cosas: la ficha de misión de Verrückt, y la radio que la lee.",
        "[deadpan] Los zombis son los mismos. Solo les cambiaron el uniforme, y el apellido.",
    ]},
    {"id": "cierre", "post": 1.5, "frases": [
        "Si quieres más, aquí tienes los veinte efectos Mandela de los Zombies. Y si te suscribes, deja tu número abajo: faltan unos cuatrocientos veinte.",
        "[short pause] Expediente cerrado. Retírate, soldado.",
    ]},
]

# 19-dic (MASTER): en la mezcla final los cuatro personajes de p13 («Escúchalos tú mismo») quedaban bajo la OST (Whisper oía
# «Thanks for watching!» = nada). La OST se agacha 14 dB en el hueco sin voz de scene-040 y el clip sube a 1.6.
MEZCLA = dict(musica_curva=[(0.0, 0.0), (335.6, 0.0), (336.4, -14.0), (342.4, -14.0), (343.4, 0.0), (1000.0, 0.0)])
