# -*- coding: utf-8 -*-
"""Crónicas del gaming — «Ocarina of Time: 12 cosas que Nintendo BORRÓ» (10-dic-2026). Video 1 del enfoque Zelda
(canales/formula/cronicas_gaming.md § FÓRMULA VIGENTE 10-dic, tema 1 ★): la beta de N64 con sello por punto.
Datos (candado en candado.md, citas literales en fuentes_tcrf/ e investigacion.md): TCRF (Late 1997 Overdump: Text, 3D Maps,
Unused Textures; Unused Shop Data; Unused Actors & Objects; Unused Cutscenes; copias de web.archive.org), Iwata Asks OoT 3D
(1/3, 1/4, 4/2), encuesta al equipo de The 64 Dream n.º 31 (Morita, Arwing), GlitterBerri (capturas de 1997) y los cuadros del
remake de Switch 2 (Looygi Bros. b_TDCpB2QHw: Sheik con espada, Navi roja). §R28: nada de lo ya contado en zelda_oot,
majora_mask, oot_remake_*, oot_mitos_reales (primera persona, castillo de Ganon, fijado Z/Toei, 64DD, símbolo Gerudo, Templo de
la Luz, salto del remake…). Sellos: BORRADO · SOBREVIVIÓ · VOLVIÓ EN EL REMAKE.
Comentarios: `yt comentarios cronicas_gaming 10` el 10-dic = 0 nuevos y los vigentes ya usados → este video no lleva tarjetas;
pregunta fuerte al cierre (nunca se inventan).
"""

TITULO = "Ocarina of Time: 12 cosas que Nintendo BORRÓ"
ARCHIVO = "oot_borro"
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
CER_MAX_POR_FRASE = {  # 12-dic: Whisper escribe mal los nombres (Sheik->Shake, Bombchus->Bumchus, Arwing->Arwen, Din->Dean, bumerán->boomerang) o se come la «Y» inicial; texto comprobado a mano
    "p10_3": .04, "p10_5": .02, "p6_2": .04, "p6_3": .055, "p3_4": .045, "p2_2": .045, "p2_4": .03, "p1_4": .025, "p1_5": .025}
TAIL_MAX_POR_FRASE = {"p12_4": 1.15, "p7_3": 1.05, "p4_1": 1.05, "p3_3": 1.15}  # ElevenLabs no alucina colas (12-dic)
GAP_MAX_POR_FRASE = {}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={'scene-029': 0.55},   # 029 = se OYE la Canción de Epona (LP 23186): «la ocarina se quedó con su trabajo» (sonido nombrado en el 9)
    # 12-dic, mirado en medios_01-04: 009 «ARIA»+fuente del youtuber, 011 «The real restoration», 045/051/052 «(3) Zelda 64» arriba, 010 «Spinout's Attempt», 017 «Zpinal X», 064 franjas, 037 = LP (POR_BEAT)
    recorte_por={'scene-002': (0.0, 0.2, 0.0, 0.2), 'scene-006': 0.125, 'scene-007': 0.125, 'scene-008': 0.125, 'scene-009': (0.0, 0.0, 0.27, 0.14), 'scene-010': (0.15, 0.29, 0.15, 0.0), 'scene-011': (0.12, 0.0, 0.12, 0.3), 'scene-014': 0.125, 'scene-015': 0.125, 'scene-016': 0.125, 'scene-017': (0.125, 0.0, 0.125, 0.09), 'scene-018': 0.125, 'scene-019': 0.125, 'scene-020': (0.0, 0.12, 0.45, 0.12), 'scene-025': (0.0, 0.13, 0.0, 0.13), 'scene-028': 0.125, 'scene-029': 0.131, 'scene-030': 0.125, 'scene-031': 0.125, 'scene-032': 0.125, 'scene-033': 0.125, 'scene-034': 0.131, 'scene-035': (0.2, 0.0, 0.2, 0.36), 'scene-037': 0.131, 'scene-040': 0.125, 'scene-041': 0.131, 'scene-043': 0.125, 'scene-045': (0.05, 0.07, 0.05, 0.08), 'scene-046': (0.03, 0.03, 0.33, 0.03), 'scene-047': 0.131, 'scene-048': 0.131, 'scene-049': 0.125, 'scene-050': 0.131, 'scene-051': (0.1, 0.07, 0.1, 0.22), 'scene-052': (0.05, 0.07, 0.05, 0.05), 'scene-055': 0.131, 'scene-056': 0.131, 'scene-057': 0.131, 'scene-060': 0.125, 'scene-064': (0.0, 0.13, 0.0, 0.13), 'scene-067': 0.131},
    yt=dict(sufijo="", min_s=30, max_min=1300, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 40
# Sin Lyria: banda sonora OFICIAL de Ocarina of Time (armar_musica_ost.py -> audio/musica.wav), regla del 23-oct.
LYRIA = dict(estilo="", escenas={})


ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[serious] En enero de 2021 salió a la luz lo que había dentro de un cartucho de pruebas de F-Zero X. Un juego de carreras. [short pause] Pero en el espacio que le sobraba, había otra cosa.",
        "[curious] Un pedazo de Ocarina of Time de finales de 1997, un año antes de salir. Con sus mapas, sus dibujos, y todos sus textos.",
        "Y en esos textos hay una medalla que te convertía en Navi. Una posada que atendía Ingo. Y minas que explotaban al pisarlas.",
        "[deadpan] Nada de eso llegó a tu Nintendo 64.",
        "[serious] Hoy te traigo 12 cosas que Nintendo borró de Ocarina of Time, contadas por sus creadores, y por lo que se quedó escondido en el código.",
    ]},
    {"id": "contexto", "frases": [
        "Cada una se lleva un sello. Borrado, si ya no queda nada. Sobrevivió, si un pedazo se quedó escondido. Y volvió en el remake, si Nintendo la recuperó casi treinta años después.",
        "[mischievously] Empezamos por una mujer que nadie sabe quién era. Y terminamos con unas medallas que eran mucho más que un adorno.",
    ]},
    {"id": "p12", "frases": [
        "[curious] Número 12. [short pause] La mujer sin nombre.",
        "En las primeras imágenes de Zelda sesenta y cuatro, de 1996 y 1997, aparece una mujer hylian que no sale en el juego.",
        "[serious] Su modelo sigue dentro del cartucho final. Y está hecho con un formato más viejo, más parecido a los personajes de Super Mario 64 que a los de Ocarina.",
        "Por eso el juego no la puede cargar. Los fans tuvieron que rearmarla, con su esqueleto y sus animaciones, para verla moverse.",
        "[amused] La llaman Aria, por unas entrevistas a un supuesto infiltrado de Nintendo que nadie pudo confirmar. [short pause] El nombre es dudoso. El cuerpo es de verdad. Sobrevivió.",
    ]},
    {"id": "p11", "frases": [
        "[playful] En el 11, una Saria que no te conocía.",
        "En el juego final, Saria es tu amiga de toda la vida. La que te regala su ocarina cuando sales del bosque.",
        "[curious] Pero en el texto de la demo de 1997, Saria te recibe como a un turista. Bienvenido al Bosque Kokiri. Soy Saria, de los Kokiri. ¡Mucho gusto!",
        "[amused] Era la guía de la feria. Y en japonés terminaba sus frases con un jara, igual que los Goron terminan las suyas con un goro.",
        "Ese bosque tampoco era el que conoces. En la filtración de 2020 apareció un Bosque Kokiri más antiguo, enorme y con niebla, tan a medio hacer que Link se cae al vacío.",
        "[deadpan] Tu amiga de la infancia empezó de recepcionista. Borrado.",
    ]},
    {"id": "p10", "frases": [
        "[serious] Número 10. [short pause] El inventario perdido.",
        "En aquel cartucho de 1997 venían objetos que nunca tuviste. Como las minas terrestres.",
        "Se ponían en un botón C y explotaban al tocarlas. [short pause] O las lanzabas. Y se vendían a ocho por ochenta rupias.",
        "[curious] Seguramente las reemplazaron los Bombchus, que en esa versión todavía no existían.",
        "También había flechas de seis colores, una por medalla. Las verdes, las negras y las amarillas se borraron, y las blancas se pintaron de amarillo. Son tus flechas de luz.",
        "[amused] Y para un contenedor de corazón hacían falta ocho piezas, no cuatro. [short pause] Ocho. Borrado, por el bien de todos.",
    ]},
    {"id": "p9", "frases": [
        "[curious] En el 9, la hierba para llamar al caballo.",
        "Antes de la Canción de Epona, Link no tocaba la ocarina para llamar a su yegua. [short pause] Silbaba con una hoja de hierba.",
        "El texto de 1997 lo dice tal cual. Conseguiste la hierba del caballo. Ponla en un botón C, y sóplala cuando quieras montar.",
        "[thoughtful] La idea no se perdió. Ocho años después volvió en Twilight Princess, con unas hierbas en forma de herradura que soplas para llamar a Epona.",
        "[deadpan] En Ocarina, la hierba se fue, y la ocarina se quedó con su trabajo. Borrado.",
    ]},
    {"id": "p8", "frases": [
        "[serious] Número 8. [short pause] Otro mapa de Hyrule.",
        "El Valle Gerudo de 1997 tenía un segundo camino al otro lado del puente, que bajaba a un desierto lleno de Leevers. Esa arena se podía recorrer.",
        "[curious] En el juego final cerraron el hueco en la roca, y el desierto se quedó detrás de la fortaleza.",
        "Las tiendas de campaña gerudo eran más, y llevaban escrita en su idioma una oración a Din, la diosa del poder.",
        "Y en ese mismo cartucho apareció un mapa de pruebas para disparar flechas a caballo, con los arbustos planos, como en Super Nintendo.",
        "[deadpan] El Hyrule que tú recorriste era la versión recortada. Borrado.",
    ]},
    {"id": "p7", "frases": [
        "[mischievously] Número 7. [short pause] Ingo, el posadero.",
        "En el juego final, Ingo se queda con el Rancho Lon Lon cuando llega Ganondorf. Pero en el texto de 1997 tenía otro trabajo.",
        "Atendía una posada en la ciudad del castillo. Hola, bienvenido a la Posada Preciosa. Yo soy el encargado, Ingo. Y tenía una socia, la dueña, llamada Karma.",
        "[curious] La posada se borró. Pero en los datos de las tiendas del juego final quedó otra cosa. La tienda de Ingo.",
        "Vende leche Ingo y huevos Ingo, a diez mil rupias cada uno. [short pause] La cartera más grande del juego llega a quinientas.",
        "[amused] Una tienda donde no puedes comprar nada. Ingo ya era Ingo. Sobrevivió.",
    ]},
    {"id": "p6", "frases": [
        "[serious] En el 6, la espada de Sheik.",
        "Impa, la guardiana de Zelda, lleva una espada corta a la espalda. Y fue ella la que entrenó a Zelda para hacerse pasar por Sheik.",
        "[curious] En el arte oficial de Ocarina, Sheik pelea al lado de Link con una espada así en la mano. Y en un boceto anterior, la sostiene de otra forma.",
        "Pero en el juego, Sheik nunca saca un arma. Toca el arpa, y desaparece con un destello.",
        "[impressed] Casi treinta años después, en el remake, Sheik pelea con espada contra el monstruo que escapa del pozo de Kakariko.",
        "[deadpan] Lo que se quedó en el papel, por fin se movió. Volvió en el remake.",
    ]},
    {"id": "p5", "frases": [
        "[serious] Número 5. [short pause] Un duelo a caballo, y un rancho en llamas.",
        "Miyamoto quería que, ya que Link montaba a caballo, pudiera disparar flechas al galope, y pelear uno contra uno, montado.",
        "Lo primero entró. [short pause] El duelo a caballo no. Llegó ocho años después, en Twilight Princess.",
        "[ominous] Y para la huida del rancho, Miyamoto imaginó algo más fuerte. Ingo, enloquecido, le prendía fuego al Rancho Lon Lon, y Epona saltaba entre las llamas.",
        "[thoughtful] Lo descartó porque Link tiene que volver a ese rancho después. Y no puedes volver a un rancho que ya quemaste.",
        "[deadpan] Así que Ingo pasó de pirómano a posadero, y de posadero a capataz. Borrado.",
    ]},
    {"id": "p4", "frases": [
        "[curious] Número 4. [short pause] La Navi roja.",
        "Al principio, para fijar a un enemigo, encima le salía un triángulo al revés. Al diseñador no le gustó, y lo cambió por un hada que volaba hasta él. Así nació Navi, de navegación.",
        "[serious] En las imágenes de mayo de 1997, Navi se ponía roja cuando había un enemigo cerca. Y la mira también era roja.",
        "En el juego final, las dos se volvieron amarillas.",
        "[impressed] Y en el remake, cuando peleas, Navi vuelve a brillar en rojo. Más suave, pero rojo. Y la flecha de la mira también. Volvió en el remake.",
    ]},
    {"id": "p3", "frases": [
        "[serious] Número 3. [short pause] Las piedras que se apagaban.",
        "En el plan de 1997, al sacar la Espada Maestra y despertar siete años después, las tres piedras espirituales perdían su brillo.",
        "Y sin su poder, la Puerta del Tiempo se cerraba. [short pause] El Link adulto no podía volver a ser niño.",
        "[curious] Para recargarlas, tenía que conseguir las medallas del Bosque, del Fuego y del Agua. El texto lo dice clarito. Las piedras están en su sitio, pero perdieron su brillo. La puerta no se abre.",
        "En el juego final, no vuelves al pasado hasta que Sheik te enseña el camino, después del Templo del Bosque.",
        "[deadpan] Pero las escenas de las piedras recuperando su luz siguen en el código. Sobrevivió.",
    ]},
    {"id": "p2", "frases": [
        "[mischievously] Número 2. [short pause] Un Arwing en Hyrule.",
        "Dentro del cartucho de Ocarina hay una nave de Star Fox sesenta y cuatro. Completa. Con su voltereta, sus láseres y su explosión.",
        "[serious] Si la cargas con trucos, entra dando una vuelta, te dispara, y cae con tres tiros de la resortera, o con el bumerán.",
        "[curious] Los programadores la usaron para probar cómo volaba Volvagia, el dragón del Templo del Fuego. Y en una versión del código, el Arwing salía al abrir un cofre.",
        "[thoughtful] Uno de los programadores contó que llegaron a planear un duelo de verdad entre Link y el Arwing en la Pradera de Hyrule. Lo rechazaron.",
        "[deadpan] El duelo se canceló, pero el piloto nunca se fue a casa. Sobrevivió.",
    ]},
    {"id": "p1", "frases": [
        "[serious] Y el número 1. [short pause] Las medallas eran hechizos.",
        "En el juego final, las seis medallas de los sabios no las usas. Las coleccionas, y se quedan en tu menú.",
        "[curious] En 1997 se equipaban en un botón C, como un arma. La de Fuego lanzaba un hechizo de fuego. La de Hielo congelaba todo, tan duro que hasta el fuego se apagaba. Y la de Viento te teletransportaba cuando estabas en peligro.",
        "La de Luz iluminaba lo oscuro. La de Sombra lo volvía todo negro, para que los enemigos no te vieran.",
        "[impressed] Y la del Espíritu te convertía en Navi. [short pause] Podías volar por ahí como el hada.",
        "[thoughtful] La de Hielo y la de Viento acabaron llamándose del Agua y del Bosque. Y el fuego y el teletransporte suenan mucho a lo que luego fueron el Fuego de Din y el Viento de Farore.",
        "[deadpan] Las medallas pasaron de ser el arma más poderosa del juego, a un adorno en el menú. Borrado.",
    ]},
    {"id": "cierre", "frases": [
        "[curious] Ahora te toca a ti. ¿Cuál de estas 12 te habría gustado jugar? ¿La medalla que te volvía Navi, o la leche de diez mil rupias? [short pause] Te leo en los comentarios.",
        "[playful] Y si quieres ver lo que Nintendo le quitó al remake, aquí tienes ese video. Suscríbete, que a Ocarina todavía le quedan muchos secretos. Nos vemos pronto.",
    ]},
]
