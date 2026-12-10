# -*- coding: utf-8 -*-
"""Crónicas del gaming — «Super Mario 64: 12 cosas que Nintendo ELIMINÓ» (9-dic-2026).
Investigación R45 del 9-dic (canales/formula/cronicas_gaming.md § FÓRMULA VIGENTE, tema 1 ★): nuestro «Lo que Nintendo ELIMINÓ del
REMAKE» ×12,4 (formato) + Mario 64 ×1,5 (juego con público). Variable que cambia: el juego. Elegido por Claude (§R66).
Datos: TCRF (Unused Objects, Development/Levels, Stars & Object Placements, Regional Differences, Prerelease/Early Development,
Shoshinkai 1995 Demo, Unused Text) y la entrevista oficial de 1996 de la guía japonesa (traducción Shmuplations). Copias en el
scratchpad de la sesión (tcrf/). NADA de lo que dijo la voz en mario64_secretos (Luigi/«L is real», «So long King Bowser»,
enemigos borrados, Shoshinkai 32→15, primer prototipo, voz de Mario); el Yoshi del tejado se cuenta al revés (el premio de
consolación de un evento borrado).
Sellos de cada puesto: BORRADO · QUEDA EN EL CÓDIGO · VOLVIÓ.
Comentarios (pegatinas/com_*.png, ≤ 10 días): gracias @Cristopher-t4k4p (pide más secretos y Rare) y @carlosodd23 (Klungo:
la wiki dice que el orden de sus pociones es al azar; se cuenta así). Sin críticas reales: no se inventan.
"""

TITULO = "Super Mario 64: 12 cosas que Nintendo ELIMINÓ"
ARCHIVO = "mario64_eliminado"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 88
# Voz del canal: Carlos Aguilar (ElevenLabs), turbo. Sin [whispers] ni [excited] (regla 2-nov).
VOZ = dict(motor="elevenlabs", voice_id="8MeTTgXVwMEhRVfblXOj", modelo="eleven_v4_turbo", idioma="es",
           referencia="C:/FabricaAnimaciones/videos/_muestras_voz_gaming/05_carlos_aguilar.mp3", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"))
VOZ_POR_FRASE = {}
FONETICA = {}
# 9-dic: Whisper escribe «Cupa» (Koopa) y «Clumbo» (Klungo): falsas alarmas de nombres; p1_4 cola 1,08 y com2_1 pausa 0,42 = naturales
CER_MAX_POR_FRASE = {"p5_1": .10}
TAIL_MAX_POR_FRASE = {"p1_4": 1.15}
GAP_MAX_POR_FRASE = {"com2_1": .5}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={'scene-001': (0.16, 0.05, 0.16, 0.06), 'scene-002': (0.16, 0.05, 0.16, 0.06), 'scene-003': 0.131, 'scene-005': 0.131, 'scene-006': 0.131, 'scene-007': 0.131, 'scene-008': 0.131, 'scene-009': 0.125, 'scene-010': 0.131, 'scene-011': 0.12, 'scene-012': 0.125, 'scene-013': 0.125, 'scene-014': 0.131, 'scene-015': 0.131, 'scene-016': 0.131, 'scene-017': 0.125, 'scene-018': 0.131, 'scene-019': 0.131, 'scene-020': 0.125, 'scene-021': (0.16, 0.05, 0.16, 0.06), 'scene-022': 0.131, 'scene-023': 0.125, 'scene-024': 0.125, 'scene-025': 0.131, 'scene-026': (0.0, 0.0, 0.25, 0.0), 'scene-027': (0.0, 0.0, 0.25, 0.0), 'scene-028': 0.125, 'scene-030': 0.131, 'scene-031': (0.75, 0.6, 0.0, 0.0), 'scene-032': 0.131, 'scene-033': 0.131, 'scene-034': (0.125, 0.0, 0.125, 0.3), 'scene-035': 0.131, 'scene-036': 0.125, 'scene-037': 0.131, 'scene-038': 0.131, 'scene-039': 0.131, 'scene-040': 0.131, 'scene-042': 0.131, 'scene-043': 0.131, 'scene-044': 0.131, 'scene-045': (0.5, 0.05, 0.02, 0.05), 'scene-047': 0.131, 'scene-048': 0.131, 'scene-049': 0.131, 'scene-050': 0.125, 'scene-051': (0.125, 0.0, 0.125, 0.1), 'scene-053': 0.12, 'scene-054': 0.131, 'scene-055': 0.131, 'scene-056': 0.12, 'scene-057': 0.131, 'scene-058': 0.131, 'scene-059': 0.131, 'scene-060': 0.131, 'scene-063': 0.131, 'scene-064': 0.131, 'scene-065': 0.125, 'scene-068': (0.0, 0.0, 0.0, 0.17), 'scene-069': 0.131, 'scene-070': 0.131, 'scene-071': 0.131},
    yt=dict(sufijo="", min_s=30, max_min=1300, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 40
# Sin Lyria: banda sonora OFICIAL de Super Mario 64 (bajar_ost.py + armar_musica_ost.py -> audio/musica.wav), regla del 23-oct.
LYRIA = dict(estilo="", escenas={})


ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[serious] Dentro de cada cartucho japonés de Super Mario 64 hay una llave. Un dibujito escondido entre los íconos del marcador, que el juego nunca te enseña.",
        "[curious] En la versión europea, esa llave se convirtió en una letra que no se usa en ningún texto. Y en la americana quedó hecha un garabato.",
        "[deadpan] Nintendo la borró, pero se le olvidó tirar la basura.",
        "[serious] Y no es lo único. Hoy te traigo 12 cosas que Nintendo eliminó de Super Mario 64, contadas por sus propios creadores, y por lo que sobrevivió dentro del código.",
    ]},
    {"id": "contexto", "frases": [
        "Cada una se lleva un sello. Borrado, si ya no queda nada. Queda en el código, si sobrevivió un pedazo. Y volvió, si Nintendo se arrepintió.",
        "[mischievously] Empezamos por un nivel que tuvo nombre antes que forma. Y terminamos con un personaje al que Nintendo despidió del juego, y luego subió al tejado.",
    ]},
    {"id": "p12", "frases": [
        "[curious] Número 12. [short pause] El segundo volcán.",
        "Rainbow Ride, el nivel de las alfombras voladoras sobre las nubes, no siempre fue de nubes.",
        "En el código, su carpeta y unas notas del castillo lo llaman fire bubble dos. Y en japonés, Lethal Lava Land se llama Fire Bubble Land.",
        "[amused] O sea, el nivel más alto del juego iba a ser el segundo nivel de lava.",
        "[deadpan] Cambiaron el fuego por un arcoíris, y a las carpetas no les avisaron. Queda en el código.",
    ]},
    {"id": "p11", "frases": [
        "[curious] En el 11, un nivel que no existe, pero tiene canción.",
        "En los archivos del juego hay un nivel sin usar, el número 38. Es un octágono de arena, con un techo para colgarse, un espejo, y dos monedas que te teletransportan de una a otra.",
        "Su nombre en el código es Cave Dungeon, la mazmorra de la cueva.",
        "[serious] Y ese nombre sigue vivo en un lugar que todos escuchamos. En el disco oficial de la banda sonora, la música subterránea se llama así, Cave Dungeon.",
        "[deadpan] El nivel se borró. Su música se quedó a trabajar en Hazy Maze Cave.",
    ]},
    {"id": "p10", "frases": [
        "[playful] Número 10. [short pause] La máquina de peluches bajo el agua.",
        "En la lista de estrellas de la filtración, una estrella de Dire, Dire Docks no tiene coordenadas. Solo una nota, con el nombre que en Japón le dan a las máquinas de peluches, las de la garra que nunca agarra nada.",
        "Y en el código hay un objeto acuático borrado, llamado U F O.",
        "[curious] Puede que esa idea terminara en los postes que suben y bajan junto al submarino, los de las monedas rojas.",
        "[amused] Y en Jolly Roger Bay había cajas de Gorra de Metal en el fondo del mar, que no se podían abrir bajo el agua. Borradas, con toda razón.",
    ]},
    {"id": "p9", "frases": [
        "[curious] En el 9, el cuadro que cambiaron de un país a otro.",
        "En la versión japonesa, el cuadro de Jolly Roger Bay es agua con burbujas, y no tiene marco dorado.",
        "[serious] En Estados Unidos lo cambiaron por un barco hundido con marco. Y la razón está en el código. Ese cuadro de burbujas tiene el mismo nombre interno que Dire, Dire Docks. Seguramente era de ese otro nivel.",
        "[amused] Y en Japón, la estrella del pilar de piedra estaba a la vista. En Occidente la metieron dentro de una caja.",
        "[deadpan] Super Mario 64 DS volvió a poner las burbujas. Volvió.",
    ]},
    {"id": "com1", "frases": [
        "[warm] En el video de los cincuenta secretos de Banjo-Tooie, alguien escribió que conocía muy pocos y que le sorprendieron, y pidió más secretos de los juegos de Rare.",
        "[amused] Gracias. Y tranquilo, que con tantos videos de Banjo este canal ya es medio de Rare. [short pause] La otra mitad es de Nintendo, que hoy viene a dar explicaciones.",
    ]},
    {"id": "p8", "frases": [
        "[serious] Número 8. [short pause] El minimapa.",
        "En la feria de Nintendo de 1995, la demo de Super Mario 64 tenía un minimapa en la esquina de arriba, como el que tendría Ocarina of Time. Se podía prender y apagar.",
        "[curious] Mario empezaba con dos vidas, no con cuatro. Y el marcador era plano, con dibujitos sencillos.",
        "Al final, Nintendo quitó el minimapa y lo cambió por la vista del nivel en la pausa.",
        "[deadpan] En 2004, Super Mario 64 DS lo puso en la pantalla de abajo. Volvió.",
    ]},
    {"id": "p7", "frases": [
        "[curious] En el 7, el pastel.",
        "Recuerdas la carta de Peach al empezar el juego. Ven al castillo, te hice un pastel.",
        "[serious] Entre los textos borrados del juego, justo entre The Secret Aquarium y Castle Secret Stars, queda un título en japonés. Pastel delicioso.",
        "Está asignado al mismo espacio que la pantalla final del pastel. Y ese espacio tiene su propio mapa de choques, como un nivel donde se camina.",
        "[amused] El pastel de Peach iba a ser un nivel extra. [short pause] Y no es el único texto escondido. Otro dice que las estrellas de cien monedas te iban a sacar del nivel.",
        "[deadpan] Nos prometieron un pastel. Nos dieron una pantalla. Queda en el código.",
    ]},
    {"id": "p6", "frases": [
        "[playful] Número 6. [short pause] La pandilla de monos.",
        "En la entrevista de la guía oficial japonesa de 1996, Takashi Tezuka contó que había más monos, en más zonas, y que se podía perseguirlos.",
        "[amused] Miyamoto añadió que si había tres juntos, se burlaban de Mario. Y Tezuka remató. Si Mario atrapaba a uno, podía tirarlo por un barranco muy alto.",
        "[serious] Dentro del juego sobrevive una animación sin usar. Ukiki saliendo volando. Su nombre interno es monky down.",
        "[deadpan] Hoy solo queda un mono que te roba la gorra. Y ya te cae mal así. Queda en el código.",
    ]},
    {"id": "p5", "frases": [
        "[curious] En el 5, la carrera contra el conejo.",
        "Esa carrera de Koopa el Rápido, la de la cima de la montaña, no iba a ser contra Koopa.",
        "[serious] Miyamoto lo contó en esa misma entrevista. La idea original era competir contra un conejo. Pero un conejo es tan rápido, que resultaba demasiado estresante. Y era más divertido perder contra una tortuga.",
        "[amused] Y había más. Al principio, Mario también podía lanzar al conejo. Con un mes más, dijo Miyamoto, le habrían puesto la animación de lanzarlo por las orejas.",
        "En el cartucho siguen el código y la animación de MIPS siendo lanzado. Queda en el código.",
    ]},
    {"id": "com2", "frases": [
        "[warm] Hablando de jefes que cambian. En ese mismo video de Banjo-Tooie, alguien escribió que las peleas contra Klungo cambian de una partida a otra. Y él mismo aclaró que es bastante conocido.",
        "[amused] Y sí. Klungo tiene tres pociones, una para crecer, otra para volverse invisible y otra para clonarse, y el orden te toca al azar.",
        "[warm] Gracias por el dato. Y por la honestidad, que en internet escasea.",
    ]},
    {"id": "p4", "frases": [
        "[serious] Número 4. [short pause] Un nivel entero.",
        "En un video promocional japonés de 1995 se ve un castillo de piedra que no está en el juego. En el código se llama stage uno, castle.",
        "[curious] Y hay una copia de ese nivel en otra carpeta, usada como nivel de prueba, con monedas sueltas y una estrella arriba de una plataforma azul.",
        "[amused] Esa estrella se podría alcanzar, si funcionara un objeto que también borraron. El huevo de Hoot, el búho.",
        "[deadpan] Un nivel borrado, con una estrella que solo alcanzas con un huevo borrado. Queda en el código.",
    ]},
    {"id": "p3", "frases": [
        "[mischievously] Número 3. [short pause] Mario lanzaba fuego.",
        "En el código hay un ataque del jugador que nunca se usa. Se llama player fire.",
        "[serious] Aparece trescientas unidades delante de Mario, y daña a todo lo que toca. Lo más parecido a una bola de fuego, como en los juegos de antes.",
        "[curious] Nadie sabe cómo se veía, porque se borró el dibujo. Solo quedó la parte que hace daño.",
        "[deadpan] En Super Mario 64 nunca hubo flor de fuego. Pero el fuego llegó a programarse. Queda en el código.",
    ]},
    {"id": "p2", "frases": [
        "[serious] Número 2. [short pause] Las llaves de Boo.",
        "En los primeros videos del juego, al derrotar a un Big Boo, no salía una estrella. Salía una llave. Y había un contador de llaves.",
        "[curious] Según la cronología del desarrollo, las llaves se cancelaron en marzo de 1996, tres meses antes de que saliera el juego.",
        "Hay dos versiones de la llave en el código. Y en la casa embrujada hay un librero que se mueve para abrirte paso. Al restaurar la llave en el juego, todo apunta a que ese librero se abría con ella.",
        "[deadpan] Y aquí vuelve el ícono del principio. En Japón sigue completo. En Europa lo taparon con una letra alemana. Y en América, con un garabato. Sigue en tu cartucho.",
    ]},
    {"id": "p1", "frases": [
        "[serious] Y el número 1. [short pause] El evento de Yoshi.",
        "Si sacas las 120 estrellas y subes al tejado del castillo, te espera Yoshi. Te da cien vidas y un salto especial. Y se va.",
        "[thoughtful] En la entrevista de 1996 le preguntaron a Miyamoto si alguna vez pensaron poner a Yoshi dentro de los niveles.",
        "[serious] Y respondió que sí. Que había un evento con Yoshi, que no les gustó cómo quedó, y que lo quitaron. Pero que sería un desperdicio no usar el modelo que ya habían hecho. Así que lo pusieron al final.",
        "En la filtración apareció un modelo más viejo de Yoshi, sin texturas, que podría ser de ese evento. Y el huevo sin usar que todos creían de Yoshi, en realidad era del búho.",
        "[deadpan] Así que ese Yoshi del tejado no es un premio. Es un personaje despedido, al que dejaron saludar en la salida. Borrado.",
    ]},
    {"id": "cierre", "frases": [
        "[curious] Ahora te toca a ti. ¿Cuál de estas 12 cosas te habría gustado jugar? [short pause] Te leo en los comentarios.",
        "[playful] Si quieres más cosas que Nintendo borró, aquí tienes lo que eliminó del remake de Ocarina. Suscríbete, que todavía quedan cartuchos por abrir. Nos vemos pronto.",
    ]},
]
