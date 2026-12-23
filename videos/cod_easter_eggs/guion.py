# -*- coding: utf-8 -*-
"""GUION de «Los 20 EASTER EGGS más difíciles de los Zombies de CoD» (motor SECUENCIA YT, Expediente 141, 22-dic-2026).
Plantilla: videos/cod_cambios_zombies/ (misma fórmula). Tema elegido por Claude con datos (§R45/§R79): SIN RESOLVER 12 091 vistas a
≈4 d (≈2,9× MITOS) → su hermano «lo que costó resolver». investigacion.md = subagente Opus del 22-dic: 33 candidatos, 20 + 3 suplentes.
UNA variable contra SIN RESOLVER: el desenlace (abierto → resuelto con fecha y días).
Voz: DAMIÁN de ElevenLabs (BPwS5yO6aXvwg8auqNwS), eleven_v4_turbo, PLANA.
REGLA DE ORO: cada frase nombra algo que SE VE; la voz no manda escuchar nada que no se oiga (sin «escúchalo» en este video).
La voz no cita fuentes (R22) ni nombra youtubers (los primeros equipos van como «los primeros», «dos jugadores»).
Sin símbolos nazis (Der Riese WaW, Final Reich: cuadros limpios) y sin Samantha/Eddie niños en cuadro (cinemática de Origins).
Orden (análisis §R77 del 18-dic: 20-18 = clásicos reconocibles con veredicto rápido; lo técnico al medio): 20 Fly Trap · 19 Moon ·
18 Origins · 17 Call of the Dead · 16 TranZit · 15 Radioactive Thing · 14 Shaolin Shuffle · 13 Gorod Krovi · 12 Shangri-La ·
11 Die Rise · 10 Voyage of Despair · 9 Final Reich · 8 Der Eisendrache · 7 Ascension · 6 Ashes of the Damned · 5 Buried ·
4 Blood of the Dead · 3 Shadows of Evil · 2 Revelations · 1 Classified.
GANCHO (§R77: prueba visual en ≤ 6 s + «no es lo único» con 3 imágenes + anuncio en UNA frase con adelanto del n.º 20):
Classified y la ronda 150 → Shadows of Evil (Kit Atlas, Morg City, Gavilán, ≤ 10 %) · Revelations · Ashes of the Damned.
META DEL CANAL: suscriptores para monetizar (908 el 22-dic) → meta a la MITAD (meta1) y al CIERRE, sin anunciar pausa.
"""

TITULO = "Los 20 EASTER EGGS más difíciles de los Zombies de CoD"   # 54 caracteres
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="BPwS5yO6aXvwg8auqNwS", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "sigh", "annoy", "frustr"),
           referencia=r"C:\FabricaAnimaciones\canales\voces_prueba\cod_mw4\s0_damian.mp3")
FONETICA = {}
# Nombres alemanes con sonido alemán (heredado de MITOS, Mandela Zombies y CAMBIOS; se aplica en silencio)
FONETICA.update({"Kino der Toten": "Kíno der Tóten", "Der Riese": "Der Ríse", "Wunderwaffe": "Vúnderváfe",
                 "Richtofen": "Ríjtofen", "Der Eisendrache": "Der Áisendraje"})
FONETICA.update({"Die Rise": "Dai Ráis", "Ol' Tessie": "Ol Tési", "Gorod Krovi": "Górod Krovi"})
# 22-dic (idioma_voz: p06_0 y p17_0 sonaron en inglés): títulos ingleses con grafía española
FONETICA.update({"Ashes of the Damned": "Áshes of de Dámned", "Call of the Dead": "Col of de Ded"})
# 22-dic: transcripción de Whisper con nombres (Der Riese→«The Rise/Reise», TranZit→«Transit», Gersch→«Gertz», Juggernog→
# «juggernaut», Margwas→«marguas», Danni→«Dani», Favio→«Fabio»): el resto de la frase sale exacto → se aceptan
CER_MAX_POR_FRASE = {"intro_b_1": .03, "p20_0": .03, "p20_2": .035, "p19_7": .05, "p16_0": .03, "p16_3": .02, "p07_3": .05,
                     "p02_2": .05, "p02_6": .02,
                     "p04_2": .09}   # p04_2: «seis, seis, seis» → Whisper escribe «666»
TAIL_MAX_POR_FRASE = {}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    # (izq, arriba, der, abajo): se rellena tras revisar las hojas de medios
    recorte_por={   # 23-dic, hojas previews/medios revisadas (revisor Opus + mirada en previews/medios/marcas.jpg)
        **{f"scene-{n}": (0, 0, 0, .08) for n in ("001", "002", "108", "109", "110", "111", "112", "113", "114")},  # marca «MK…» abajo der. (Classified)
        "scene-017": (0, 0, 0, .19),                                                   # logo + URL GameFront abajo
        **{f"scene-{n}": (0, .07, 0, 0) for n in ("019", "020", "022", "023", "024", "027")},          # YOTESLAYA / NextGenTactics arriba der.
        "scene-051": (0, .06, 0, 0),                                                   # cronómetro de speedrun arriba der.
        **{f"scene-{n}": (0, .10, 0, 0) for n in ("054", "055", "056", "057")},                 # logo ToPro arriba izq.
        **{f"scene-{n}": (0, .13, 0, 0) for n in ("102", "103", "107")},                        # logo DALEK D arriba der.
    },
    yt=dict(sufijo="Call of Duty Zombies", min_s=60, max_min=240, alto=1080, evitar_canales=[]),
)

SFX_ELEVEN = {}
TRANSICIONES = [("continua", 0.1)] * 70
LYRIA = None   # OST oficial de Zombies (audio/ost/), nunca Lyria

# Comentarios (≤ 10 días al 22-dic, ninguno usado ni autor citado; `yt repetidos` antes de la voz; ids en ESTADO.md):
#   p20 @topillo79 · p19 @Dannitete7 (CORRECCIÓN aceptada a CAMBIOS p15: la Deadshot de PC sí cerraba la mira y quitaba el balanceo;
#   wiki Deadshot_Daiquiri) · p18 @simonbarahona2782 (Origins, bastón de hielo: CIERTO) · p07 @Peterhollandoficial (CRÍTICA: burla al
#   argumento, nunca al insulto) · p02 @favioosmarsaraonolasco4918 · p02 @juanemmanuelnunezcelaya9899 (pidió las búsquedas más largas)
#   · meta1: @yjuanqui2272 842, @NeoSwitch1 884, @CHIMIGOD_30 (desde el día uno), @FabiánMartínez-f1c (100 mil).
ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[serious] Veinticuatro días. Eso tardó la comunidad en terminar el Easter egg de Classified. Y al final, no había ningún acertijo.",
        "Había que llegar a la ronda ciento cincuenta, en un juego que se cerraba mucho antes. Y no es lo único.",
    ]},
    {"id": "intro_b", "frases": [
        "En Shadows of Evil, sin cuatro jugadores no hay final. Revelations aguantó nueve días sin que nadie lo terminara. Y en Black Ops 7, el primer equipo del mundo ganó la carrera, y anuló su propia victoria.",
        "[deadpan] Expediente ciento cuarenta y uno: veinte Easter eggs que sí se resolvieron, pero costaron días, semanas y algo de dignidad, y el veinte se esconde en la fábrica de Der Riese.",
    ]},
    {"id": "p20", "frases": [
        "Número veinte. La trampa para moscas de Der Riese.",
        "Con un arma mejorada en el Pack-a-Punch, le disparas a un panel escondido en un callejón, junto al laboratorio. Ocho objetos salen volando, y se esconden en tres sitios.",
        "Un osito de peluche con un cuchillo, en una ventana alta. Otro osito, con una botella de Juggernog. Y un mono bomba, dentro de un horno.",
        "Nada en el mapa te decía que ese panel existía. Aun así, la comunidad lo sacó en uno o dos días.",
        "[deadpan] El premio en World at War fue un logro. Y te lo daban solo por empezarlo.",
        "En Black Ops 3, en The Giant, los objetos cambiaron de sitio. Y ahí sí pagaba: con un Annihilator.",
        "Topillo dice que el video le apareció en el baño. [deadpan] Topillo, era una trampa para moscas. Funcionó.",
    ]},
    {"id": "p19", "frases": [
        "En el diecinueve, la Luna.",
        "El gran plan de Richtofen, en el último mapa del primer Black Ops, pedía escoltar una bola flotante hasta una antena, y derribarla con la Wave Gun.",
        "La Wave Gun salía de la caja. Así que, antes de salvar el mundo, había que tener suerte.",
        "Y después, un Simón dice de colores, tres veces seguidas: con tres colores, con cuatro, y con cinco.",
        "Aun así, cayó el mismo día del estreno, el veintitrés de agosto de dos mil once.",
        "Y si tu equipo había hecho los Easter eggs anteriores de Black Ops, el premio eran las ocho bebidas, para siempre.",
        "Y hablando de bebidas: Danni nos corrige la Deadshot del expediente anterior. En PC sí ayudaba: cerraba la mira y quitaba el balanceo. Lo que no tenía era el apuntado automático a la cabeza, y por eso costaba quinientos puntos menos.",
        "[deadpan] Tiene razón, Danni. Corregido. Y sin esperar un parche.",
    ]},
    {"id": "p18", "frases": [
        "Número dieciocho. Origins.",
        "Para el final había que construir los cuatro bastones elementales, fuego, hielo, rayo y viento, y mejorarlos todos. Cada bastón es una búsqueda aparte.",
        "Y un paso te pedía lanzar granadas de ataque aéreo fuera del mapa, y meterte dentro de un robot gigante, a pulsar un botón rojo.",
        "Los tres robots tienen nombre de dioses nórdicos: Freya, Odín y Thor. La comunidad lo terminó en dos días.",
        "Simón se reporta desde Colombia para el Easter egg de Origins, armado con el bastón de hielo, y sin miedo a los Panzer.",
        "Bien elegido: el de hielo es obligatorio, y los Panzer salen desde la ronda ocho. [deadpan] El miedo, Simón, llega con las granadas.",
    ]},
    {"id": "p17", "frases": [
        "En el diecisiete, el faro del mapa Call of the Dead, en Black Ops.",
        "Los cuatro personajes de siempre están encerrados en un cuarto oscuro. Para sacarlos: fusibles, radios que se encienden en orden, el timón del barco a las cinco en punto, y en el faro, un código de cuatro diales.",
        "Dos, siete, cuatro, seis. No está escrito en ninguna parte.",
        "Y no se puede hacer solo: el de un jugador es otro Easter egg distinto.",
        "Cayó en un día. Y desde entonces, el zombi de George Romero, al morir, ya no suelta una Death Machine: suelta un rayo.",
        "[deadpan] Rescatas a cuatro leyendas de un cuarto oscuro. Y el premio es que el jefe cambie de regalo.",
    ]},
    {"id": "p16", "frases": [
        "Número dieciséis. TranZit, del lado de Maxis.",
        "El Easter egg tiene dos caminos: el de Richtofen y el de Maxis. Y el de Maxis solo funciona con la electricidad del mapa apagada.",
        "Sin luz no hay bebidas. Y un paso pedía lanzar granadas EMP a cuatro farolas distintas. Las EMP solo salían de la caja.",
        "Lo resolvieron en dos días. Pero TranZit era solo el primer tercio: el final de verdad pedía hacer TranZit, Die Rise y Buried del mismo lado. Los cuatro jugadores.",
        "[deadpan] En la niebla, sin luz, y obedeciendo a una computadora. Así empezaba la historia de Black Ops 2.",
    ]},
    {"id": "p15", "frases": [
        "En el quince, el examen de química de Infinite Warfare.",
        "Attack of the Radioactive Thing es un mapa de mil novecientos cincuenta y tres. Uno de sus pasos te pedía mezclar el compuesto químico correcto.",
        "Las guías tuvieron que publicar una tabla con quince compuestos posibles.",
        "Y otro paso pedía cambiar el filtro de color de todo el mapa, al color que salía de un número escondido.",
        "El mapa salió el seis de julio de dos mil diecisiete. Tres días después ya había un video con el cangrejo gigante derrotado.",
        "[deadpan] Querías matar zombis, y terminaste haciendo la tarea de química.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. Shaolin Shuffle.",
        "Un teléfono público del metro transmitía mensajes en código Morse. No se leían en ninguna parte: se oían, entre zombis.",
        "El objetivo era recuperar una pieza de la Llave del Alma, y acabar con una plaga de ratas.",
        "El mapa salió en PlayStation cuatro el dieciocho de abril de dos mil diecisiete. Dos días después, ya estaba resuelto.",
        "En Xbox y en PC salió un mes más tarde. Cuando llegó, el acertijo ya tenía solución.",
        "[deadpan] Treinta días de ventaja. Los de Xbox llegaron al examen con las respuestas.",
    ]},
    {"id": "p13", "frases": [
        "En el trece, Gorod Krovi.",
        "Dragones en Stalingrado, un huevo que hay que incubar, un generador que hay que alimentar, y un paso de cilindros con luces que cambian de orden en cada partida.",
        "Casi nadie resuelve los cilindros sin una página web hecha por los fans.",
        "Aun así, lo terminaron al día siguiente del estreno.",
        "Y si lo completas en menos de ciento quince minutos, te regalan todas las bebidas. Ciento quince: el número favorito de los Zombies.",
        "[deadpan] El elemento ciento quince. Ahora, también en cronómetro.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. Shangri-La.",
        "Desde el primer paso, los cuatro jugadores tenían que pulsar cuatro diales a la vez, en el cuarto del inicio, para torcer el tiempo.",
        "Sin cuatro personas, imposible. Y después venían paneles en el puente, el meteorito del pasado, y la dinamita de un explorador.",
        "El Easter egg cuenta la historia de dos exploradores, Brock y Gary, que despertaron el eclipse por accidente.",
        "Lo sacaron en dos días. [deadpan] Lo difícil no era el acertijo. Era que cuatro amigos se conectaran a la misma hora.",
    ]},
    {"id": "p11", "frases": [
        "En el once, Die Rise.",
        "Un rascacielos en ruinas. Primer paso: los cuatro jugadores, parados a la vez sobre cuatro anillos dorados, encima de cuatro ascensores.",
        "Y al final, golpear una torre de radio con unas nudilleras eléctricas, en el orden que marcan unas fichas de mahjong. Ocho fichas, en once sitios posibles.",
        "Solo en dificultad original, y con cuatro jugadores, sí o sí.",
        "Dos días. [deadpan] El único Easter egg donde perder al mahjong te costaba el fin del mundo.",
    ]},
    {"id": "meta1", "frases": [
        "Juanqui fue el suscriptor ochocientos cuarenta y dos, y dice que ya casi llegamos a los mil. Neo, el ochocientos ochenta y cuatro, pidió salir en este video. Ya saliste, Neo.",
        "Fabián dice que pronto llegaremos a los cien mil. [deadpan] Fabián, primero los mil. Para monetizar el expediente hacen falta mil, y cuando grabé esto íbamos en novecientos ocho.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. El Titanic de Black Ops 4.",
        "Voyage of Despair pedía encontrar símbolos y relojes por todo el barco, y copiarlos en los diales del puente y de la popa.",
        "Otro paso: matar zombis especiales junto a unos enchufes. Solo uno por ronda. Así que había que esperar, ronda tras ronda.",
        "Y a mitad de partida, el barco se hunde, y el recorrido cambia.",
        "Los primeros lo terminaron en directo, cuatro días después del estreno.",
        "[deadpan] El Titanic de verdad se hundió en una noche. Este tardó cuatro días.",
    ]},
    {"id": "p09", "frases": [
        "En el nueve, The Final Reich, de WWII.",
        "El mapa tiene dos Easter eggs: el normal, y el hardcore, que se hace a la vez que el primero.",
        "El hardcore pedía construir las cuatro versiones de la pistola Tesla, poner un disco en un gramófono, y matar entre treinta y cincuenta zombis con un arma concreta. Nadie te decía cuántos.",
        "Después, una luz parpadeaba en verde. Cada racha de parpadeos era un número. El código no se leía: se contaba.",
        "Tres días después del estreno, ya había guía.",
        "[deadpan] Contar parpadeos mientras te muerden. La versión hardcore del código Morse.",
    ]},
    {"id": "p08", "frases": [
        "Número ocho. Der Eisendrache, el castillo del dragón en los Alpes.",
        "Un castillo, cuatro arcos elementales, y cada arco mejorado es una búsqueda completa.",
        "El final exigía un arco mejorado por cada jugador de la partida. Con cuatro jugadores, cuatro búsquedas.",
        "Salió el dos de febrero de dos mil dieciséis. Tres días después ya había cinemática final. Y al día siguiente, alguien lo terminó solo.",
        "¿El premio? Richtofen manda volar la Luna.",
        "[deadpan] Cuatro arcos, un castillo, y la Luna en pedazos. El fin de semana más productivo de la historia.",
    ]},
    {"id": "p07", "frases": [
        "En el siete, Ascension. Tres días: el más lento del primer Black Ops.",
        "Un paso exigía que los cuatro jugadores pulsaran cuatro interruptores al mismo tiempo, durante una ronda de monos espaciales.",
        "Mientras contaban hasta tres, los monos se llevaban las bebidas.",
        "¿Y el premio? Gersch te daba las gracias, y te regalaba una Death Machine durante noventa segundos.",
        "[deadpan] Tres días de trabajo. Noventa segundos de gloria.",
        "Peter dice que la edición es decente, pero que no hace falta que hable así. [deadpan] Peter, esto es un expediente militar, no una fiesta. Si quieres gritos, ahí tienes la ronda de los monos.",
    ]},
    {"id": "p06", "frases": [
        "Número seis. El estreno de los Zombies en Black Ops 7, el mapa Ashes of the Damned.",
        "El primer Easter egg de Black Ops 7 pedía mejorar del todo el autobús, Ol' Tessie, y el guantelete Necrofluid, y reactivar al robot Klaus.",
        "Y había premio para todos: el primer equipo del mundo en terminarlo desbloqueaba un modo nuevo para todos los jugadores.",
        "La carrera duró más de once horas. Y el primer equipo en llegar descubrió que un error había vuelto invisible a uno de sus compañeros: los zombis lo ignoraban.",
        "Su respuesta fue: mi victoria no cuenta. Pidieron esperar a otro equipo, y Treyarch arregló el error en un parche.",
        "[deadpan] Once horas sin dormir, y renunciaron al primer lugar. En internet. Ese sí es un Easter egg difícil de encontrar.",
    ]},
    {"id": "p05", "frases": [
        "En el cinco, Buried, y el final de Black Ops 2.",
        "Cada lado pedía cuatro jugadores. Y un código en cifrado de tres en raya te daba tres carteles de los túneles, elegidos al azar entre cinco.",
        "Pero para ver el final de la historia, los cuatro tenían que haber completado TranZit, Die Rise y Buried, del mismo lado.",
        "Doce Easter eggs entre cuatro personas, sin que nadie cambiara de bando.",
        "Buried cayó en dos días. Y trece años después, en agosto de dos mil veintiséis, dos jugadores dijeron haber hecho el de cuatro, entre dos, y sin mods.",
        "[deadpan] Trece años tardaron en descubrir que sobraban dos amigos.",
    ]},
    {"id": "p04", "frases": [
        "Número cuatro. Blood of the Dead: la vuelta a Alcatraz.",
        "Un paso pedía encontrar un pájaro espectral que solo se ve con el escudo, en unos cuarenta sitios posibles. Cuatro veces.",
        "Otro, un mensaje en código Morse en la central eléctrica. Y el cuarto secreto del director de la prisión se abre con una cuchara, o marcando seis, seis, seis en un teclado de los túneles.",
        "Black Ops 4 salió el doce de octubre de dos mil dieciocho. Este tardó más de cinco días, y lo sacó un grupo de jugadores en directo.",
        "[deadpan] Escaparse de Alcatraz, otra vez. Y ahora, persiguiendo a un pájaro.",
    ]},
    {"id": "p03", "frases": [
        "En el tres, Shadows of Evil.",
        "Cuatro pecadores, y un ritual para cada uno, con su ofrenda escondida por la ciudad. La pluma del abogado cuelga de una grúa, y solo cae si la Bestia electrifica un medidor.",
        "Y al final, el Hombre Sombra. Pero el último paso solo se activa si hay cuatro jugadores en la partida.",
        "Es el único Easter egg de Black Ops 3 que no se puede terminar solo.",
        "Tardaron seis días. El más lento de la saga, hasta entonces.",
        "[deadpan] Seis días. Y todo empezaba con una pluma colgada de una grúa.",
    ]},
    {"id": "p02", "frases": [
        "Número dos. Revelations, el récord.",
        "El final de la historia original. Un paso pedía dispararles a unas lápidas con los nombres de los personajes, en el orden en que murieron. Nada en el mapa te decía ese orden.",
        "Otro: matar nueve Margwas.",
        "Salió el seis de septiembre de dos mil dieciséis. Una semana después, nadie lo había terminado.",
        "Al noveno día, cayó. Y no lo hizo un equipo de cuatro: lo hicieron dos jugadores.",
        "Nueve días. El récord de la saga, durante dos años.",
        "Favio es nuevo en los Zombies, y pregunta para cuándo la historia explicada. [deadpan] Favio, este es el final. Empezaste por la última página.",
        "Y Juan Emmanuel pidió las búsquedas más largas. Esta fue la segunda. La primera duró veinticuatro días… y buscaban algo que no existía.",
    ]},
    {"id": "p01", "frases": [
        "Y el número uno. Classified.",
        "El remake de Five, el Pentágono, en Black Ops 4. Al salir, la comunidad buscó su Easter egg, cuarto por cuarto, durante semanas.",
        "No había misión. La cinemática final salía sola, al llegar a la ronda ciento cincuenta.",
        "El problema: el juego se cerraba. Casi todo el que lo intentaba sufría un cuelgue, y había partidas que se caían pasada la ronda sesenta.",
        "El cinco de noviembre de dos mil dieciocho, veinticuatro días después, tres jugadores llegaron a la cinemática. Usando exploits.",
        "Rompieron el récord de Revelations. Y los fans se enojaron: casi nadie iba a ver ese final jugando limpio.",
        "[deadpan] El Easter egg más difícil de los Zombies no tenía pasos. Solo había que sobrevivir… al juego.",
    ]},
    {"id": "cierre", "post": 1.5, "frases": [
        "Si quieres los que todavía nadie ha resuelto, aquí tienes el expediente. Y si te suscribes, deja tu número abajo: vamos por los mil.",
        "[short pause] Expediente cerrado. Retírate, soldado.",
    ]},
]
