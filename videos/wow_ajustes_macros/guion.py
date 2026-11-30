# -*- coding: utf-8 -*-
"""GUION — «30 AJUSTES y MACROS que DEBES poner en WoW Forever» (Crónicas de Warcraft, 30-nov-2026; vie 4-dic 09:00 CDMX).
Motor SECUENCIA YT (gameplay por beat). Flujo y reglas: docs/estilo_secuencia_yt.md (§ REGLA DE ORO, § KIT DE 4 ESTILOS y
§ CAMBIOS DEL USUARIO AL KIT del 25-nov). Copiado de wow_oro_30_50 (lo más nuevo).
Tema (Claude, 30-nov, con datos; el usuario pidió producirlo): AJUSTES del juego + MACROS, sin add-ons. Una variable sobre «20 ADD-ONS».
Investigación: videos/_investigacion_wow_ajustes_macros.md (nada fuera de ahí). Cambios respecto a su orden: #23 = venda a ti mismo
(C06; el [nobuff] de C08 no está probado en Forever) · #19 = Nova de Escarcha → Descarga de Escarcha («Lanza de hielo» sin comprobar)
· #9 solo Bengala ([@cursor] en áreas sin probar) · cámara = 2.6 · nombres de menú dudosos → «búscalo en el buscador».
La voz NO cita fuentes. Nada de capas, exploits ni automatización (un pulsado = una acción).
OVERGEAR campaña 3, integración 3: http://overgear.s.gy/CRONICAS/8 · CRONICAS10 · texto = promo aprobado por Alice adaptado (igual que
wow_oro_30_50), DESPUÉS del puesto 29 (regla del 25-nov: min 4-5). Brief §7: «WoW Forever», nada de «temporada», sin tier lists ni
«mejor clase», sin BiS, NADA contra comprar oro.
VOZ: Remy (Applio) entero. Frases < 200 caracteres, sin corchetes, nunca de 1-3 palabras. Cifras en letra. DURACIÓN: ~26-28 min.
Comentarios (≤ 10 días, ninguno usado antes; ids en ESTADO.md): gancho @IvanRodriguez-sp5dv (respuesta en el #4) · burla0 @ricardomolinazepeda7746 ·
gracias1 @danielicazatorres1438 @Jesusro95 · burla1 @luisitoblanch4277 · gracias2 @jonathansantosadventure2903 @AdamBlade-m8p @felipedis ·
burla2 @logospod-cast9574 · cierre @josemariamontiel17x.
Cada puesto cierra con "post": 6.5 = FICHA en pantalla (ruta del menú o texto de la macro): videos/wow_ajustes_macros/_fichas.json.
"""

TITULO = "30 AJUSTES y MACROS que DEBES poner en WoW Forever"
ARCHIVO = "wow_ajustes_macros"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ_APPLIO = dict(tts_voice="fr-FR-RemyMultilingualNeural", rvc="RemyOriginal", pitch=0, rate=0)
VOZ = dict(motor="applio", **VOZ_APPLIO, idioma="es", referencia=r"C:\chatterbox_voices\RemyOriginal_applio.wav")
# Grafía que lee Applio (grafías del canal: C:\googleimagenes\FONETICA_CHECKLIST.md); de la más larga a la más corta
FONETICA_APPLIO = {
    "World of Warcraft Forever": "uórld of uárcraft Foréver", "World of Warcraft": "uórld of uárcraft", "Forever": "Foréver",
    "Blizzard": "Blízard", "Overgear": "Óverguir", "CRONICAS10": "Crónicas diez", "Azeroth": "Azeróth", "Onyxia": "Oníxia",
    "ChatGPT": "chat yi pi tí", "JcJ": "jota ce jota", "add-ons": "ádons", "add-on": "ádon", "spameas": "espameas", "Jonathan": "Yónatan", "Adam": "Ádam", "Daniel, aquí": "Daniél, aquí", "la X, la C": "la equis, la ce",
    "Soyoyos": "Soyóyos", "Remy": "Rémi",
}
FONETICA = FONETICA_APPLIO
CER_MAX_POR_FRASE = {   # 30-nov: hyps leídas una a una: barra/vara, 2.6 en cifra, anda/andas, poción/posición (Whisper), «cambias objetivo»
    "p28_2": 0.03, "p27_1": 0.03, "p19_3": 0.04, "p08_2": 0.07, "p07_3": 0.03}
TAIL_MAX_POR_FRASE = {"p24_2": 1.1}   # 30-nov: acaba en «la V», la cola es habla

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    # recorte_por medido a tamaño real (subagente A, 30-nov; previews/_rec/*.jpg): (izq, arriba, der, abajo) para quitar la cámara
    # del creador, logos (SOLE, Shadowfang «Longplay»), el rótulo de Bellular/Drygos con el nombre del ajuste, las franjas negras
    # de iQz1/Qp524 y el texto de música de 0F-A0. Fuentes y motivo: _fuentes_meta.json / _rehacer.txt
    recorte_por={
        "scene-001": (0.05, 0.05, 0.05, 0.05),
        "scene-003": (0.3, 0, 0, 0.32),
        "scene-006": (0.3, 0, 0, 0.32),
        "scene-009": (0.07, 0, 0.07, 0.13),
        "scene-010": (0, 0, 0.15, 0.15),
        "scene-011": (0.28, 0, 0, 0.28),
        "scene-012": (0.28, 0, 0, 0.28),
        "scene-015": (0.05, 0.05, 0.05, 0.05),
        "scene-016": (0.21, 0, 0, 0.21),
        "scene-019": (0.25, 0, 0, 0.25),
        "scene-021": (0.05, 0.05, 0.05, 0.05),
        "scene-022": (0.28, 0, 0, 0.28),
        "scene-033": (0.07, 0, 0.07, 0.13),
        "scene-034": (0.05, 0, 0.05, 0.1),
        "scene-036": (0.21, 0, 0, 0.21),
        "scene-037": (0.21, 0, 0, 0.21),
        "scene-038": (0.12, 0, 0.12, 0.28),
        "scene-044": (0.28, 0, 0, 0.28),
        "scene-045": (0.28, 0, 0, 0.28),
        "scene-046": (0.28, 0, 0, 0.28),
        "scene-048": (0.21, 0, 0, 0.21),
        "scene-050": (0.21, 0, 0, 0.21),
        "scene-052": (0.21, 0, 0, 0.21),
        "scene-053": (0.05, 0, 0.05, 0.1),
        "scene-056": (0.21, 0, 0, 0.21),
        "scene-057": (0.04, 0, 0.04, 0.08),
        "scene-060": (0.07, 0, 0.07, 0.13),
        "scene-062": (0.16, 0, 0, 0.16),
        "scene-064": (0.21, 0, 0, 0.21),
        "scene-065": (0.12, 0, 0.12, 0.28),
        "scene-070": (0.27, 0, 0, 0.27),
        "scene-071": (0.05, 0, 0.05, 0.1),
        "scene-072": (0.21, 0, 0, 0.21),
        "scene-076": (0.04, 0, 0.04, 0.08),
        "scene-079": (0.05, 0, 0.05, 0.1),
        "scene-080": (0.07, 0, 0.07, 0.13),
        "scene-081": (0.21, 0, 0, 0.21),
        "scene-082": (0.21, 0, 0, 0.21),
        "scene-085": (0.25, 0, 0, 0.25),
        "scene-086": (0.265, 0, 0, 0.265),
        "scene-087": (0, 0, 0.31, 0.31),
        "scene-088": (0.265, 0, 0, 0.265),
        "scene-089": (0.3, 0, 0, 0.32),
        "scene-092": (0.07, 0, 0.07, 0.13),
        "scene-093": (0.07, 0, 0.07, 0.13),
        "scene-094": (0.05, 0, 0.05, 0.1),
        "scene-096": (0, 0, 0.28, 0.28),
        "scene-098": (0, 0, 0.28, 0.28),
        "scene-101": (0.05, 0, 0.05, 0.1),
        "scene-103": (0.07, 0, 0.07, 0.13),
        "scene-104": (0.2, 0, 0, 0.2),
        "scene-108": (0.1, 0.11, 0.1, 0),
        "scene-109": (0, 0, 0.32, 0.32),
        "scene-114": (0.05, 0, 0.05, 0.1),
        "scene-118": (0.15, 0, 0.15, 0.32),
        "scene-119": (0.28, 0, 0, 0.28),
        "scene-120": (0, 0, 0.31, 0.31),
        "scene-121": (0.3, 0, 0, 0.32),
        "scene-126": (0.07, 0, 0.07, 0.13),
        "scene-127": (0.12, 0, 0.12, 0.28),
        "scene-128": (0.21, 0, 0, 0.21),
        "scene-130": (0.23, 0, 0, 0.3),
        "scene-131": (0.28, 0, 0, 0.28),
        "scene-132": (0.25, 0, 0, 0.25),
        "scene-135": (0.1, 0, 0.1, 0.2),
        "scene-136": (0.15, 0, 0.15, 0.3),
        "scene-138": (0.04, 0, 0.04, 0.08),
        "scene-141": (0.05, 0, 0.05, 0.1),
        "scene-143": (0.15, 0, 0.15, 0.3),
        "scene-145": (0.2, 0, 0, 0.2),
        "scene-149": (0.28, 0, 0, 0.28),
        "scene-150": (0.05, 0, 0.05, 0.1),
        "scene-151": (0.26, 0, 0, 0.26),
        "scene-152": (0.12, 0, 0.12, 0.28),
        "scene-153": (0.26, 0, 0, 0.26),
        "scene-154": (0.12, 0, 0.12, 0.28),
        "scene-156": (0.05, 0.05, 0.05, 0.05),
        "scene-157": (0.05, 0.05, 0.05, 0.05),
        "scene-158": (0.12, 0, 0.12, 0.28),
        "scene-159": (0.08, 0, 0.17, 0.25),
        "scene-160": (0.12, 0, 0, 0.12),
        "scene-165": (0.05, 0, 0.05, 0.1),
        "scene-169": (0.28, 0, 0, 0.28),
        "scene-170": (0.28, 0, 0, 0.28),
        "scene-171": (0.2, 0, 0, 0.2),
        "scene-173": (0.05, 0, 0.05, 0.1),
        "scene-174": (0.05, 0, 0.05, 0.1),
        "scene-175": (0.15, 0, 0.15, 0.32),
        "scene-176": (0.05, 0, 0.05, 0.1),
        "scene-178": (0.3, 0, 0, 0.32),
        "scene-179": (0.3, 0, 0, 0.32),
        "scene-180": (0.3, 0, 0, 0.32),
        "scene-181": (0.3, 0, 0, 0.32),
        "scene-182": (0.3, 0, 0, 0.32),
        "scene-183": (0.3, 0, 0, 0.32),
        "scene-185": (0.3, 0, 0, 0.32),
        "scene-186": (0.2, 0, 0, 0.2),
    },
    yt=dict(sufijo="World of Warcraft", min_s=90, max_min=240, alto=1080, evitar_canales=[]),
)

ESCENAS = [
    {"id": 'intro', "pre": 0.3, "frases": [
        'Pulsas tu mejor hechizo en una mazmorra de World of Warcraft Forever y tu personaje te contesta: no tengo suficiente maná. Lo pulsas otra vez, y otra vez lo mismo.',
        'Mientras tanto, tu sanador se quedó sin maná y nadie lo vio, porque el juego esconde ese dato detrás de un ajuste que viene apagado.',
        'Y el bicho que te tocaba controlar rompió su oveja, porque no tenías dónde ver cuánto le quedaba.',
        'Nada de eso se arregla subiendo de nivel. Se arregla en el menú de opciones y en el editor de macros, y casi todo viene apagado de fábrica.',
        'Hoy van treinta ajustes y macros que debes poner en World of Warcraft Forever. Sin instalar ningún add-on: todo viene dentro del juego.',
        'Del que menos cambia tu partida al que más. Y el número uno, te adelanto, es algo que el World of Warcraft original de dos mil cuatro ni siquiera tenía.',
    ]},
    {"id": 'reglas', "frases": [
        'Antes, una pregunta que nos dejó un espectador, Iván: cuál es el chat global para buscar mazmorras, porque el chat se siente vacío.',
        'Iván, tu respuesta está en el número cuatro, y no es la que esperas. Primero, tres cosas para que todo esto te sirva.',
        'Primera: el menú de opciones tiene un buscador arriba a la derecha. Los nombres cambian un poco según tu idioma, así que si no encuentras algo, escríbelo ahí.',
        'Segunda: las macros se hacen en el menú, en la parte de Macros. Le das un nombre, eliges un ícono, pegas el texto y la arrastras a tu barra.',
        'Y si tu juego está en español, la macro lleva los nombres de los hechizos en español. Si los escribes en inglés, el botón no hace nada.',
        'Tercera: todas estas macros son de las que Blizzard permite. Un pulsado, una acción. Nada juega por ti.',
        'Y al final de cada puesto vas a tener su ficha: dónde está el ajuste, o el texto de la macro, listo para copiar. Todas las macros van también en la descripción.',
    ]},
    {"id": 'p30', "post": 6.5, "frases": [
        'Número treinta: apagar la voz que te repite no tengo suficiente maná.',
        'Cada vez que pulsas un botón sin maná, sin ira o fuera de alcance, tu personaje lo dice en voz alta. En una mazmorra lo oyes cientos de veces.',
        'Un jugador lo resume así: si ahora no te molesta, al nivel sesenta te va a molestar mucho más.',
        'Se apaga en Opciones, Audio, en la parte de Diálogo: le quitas la palomita a Sonidos de error.',
        'El aviso sigue saliendo en letras rojas arriba de la pantalla. Solo se calla la voz. Cinco segundos, y tus oídos te lo agradecen.',
    ]},
    {"id": 'p29', "post": 6.5, "frases": [
        'Número veintinueve, para sacerdotes, magos, brujos y cazadores: la varita y el disparo automático que ya no se apagan solos.',
        'El botón de Disparar funciona como un interruptor. Si lo pulsas dos veces, la varita se apaga, y te quedas parado mirando al bicho.',
        'Pasa mucho cuando spameas el botón en una mazmorra, o cuando juegas con algo de ping desde Latinoamérica.',
        'La macro lleva un signo de exclamación pegado a Disparar. Ese signo hace que el botón solo encienda la varita, y que nunca la apague.',
        'Para el cazador es lo mismo, con Disparo automático. Las dos las tienes en la ficha para copiarlas.',
    ]},
    {"id": 'overgear', "post": 2.6, "frases": [
        'Y antes del número veintiocho, algo que ningún ajuste arregla solo: saber usar todo esto con tu personaje. Para eso existe el patrocinador de hoy.',
        'Este video lo patrocina Overgear, con su coaching para World of Warcraft Forever.',
        'Son sesiones individuales por horas, por voz o por texto. Y juegas tú con tu personaje todo el tiempo.',
        'Un coach mira tus talentos, tu rotación y tus propios errores, con la versión del juego que está activa hoy.',
        'Porque las guías no siempre van al día. Una rama de talentos escrita antes del último ajuste ya puede estar desfasada.',
        'Y si todavía vas camino del sesenta, también te ayudan con eso.',
        'Y para las bandas del nueve de diciembre: resistencia al fuego para la Guarida de Onyxia, consumibles, y qué equipo previo a la banda vale la pena buscar.',
        'En un video de ajustes y macros, esto cuenta doble: de nada sirve una barra perfecta si no sabes en qué orden pulsarla.',
        'Si reservas dos horas o más, ahorras un cinco por ciento, con reembolso en cada pedido. Y lo que aprendes se queda contigo para el siguiente ajuste.',
        'El enlace está en la descripción, y hay un código para ti.',
        'Usa el código CRONICAS10 y te llevas un diez por ciento de descuento.',
    ]},
    {"id": 'p28', "post": 6.5, "frases": [
        'Número veintiocho: ver tu vida y tu maná en números, y los segundos que le faltan a cada botón.',
        'En World of Warcraft Forever, el texto de la vida y del maná viene oculto. Solo ves la barra, y una barra llena engaña.',
        'Un jugador lo explica así: la barra dice que estás a tope, pero si tu vida total es poca, dos golpes te tumban. Con el número lo ves venir.',
        'Se pone en Opciones, Interfaz, Texto de estado, y eliges Ambos: el número y el porcentaje a la vez.',
        'Y la barra del enemigo también te enseña su porcentaje. Si eres guerrero, sabes justo cuándo empieza a servir Ejecutar.',
        'Y en Opciones, Barras de acción, la última casilla: mostrar números para los tiempos de reutilización. Cada botón te cuenta los segundos que le faltan.',
    ]},
    {"id": 'burla0', "frases": [
        'Y aquí va un comentario. En el video de la ruta del uno al sesenta, un espectador, Ricardo, nos escribió que es nuevo y que no le entendió al video.',
        'Y que si fuera más pausado y con imágenes, sería perfecto.',
        'Ricardo, hoy va más pausado: cada puesto termina con una ficha quieta en pantalla, con la ruta del menú o la macro. Y si así tampoco se entiende, la culpa ya es del menú de opciones.',
    ]},
    {"id": 'p27', "post": 6.5, "frases": [
        'Número veintisiete, para todas las clases: tus pociones de vida en un solo botón, de la mejor a la peor.',
        'Del treinta al cuarenta y cinco cambias de poción varias veces, y cada vez hay que buscar la nueva en la bolsa y arrastrarla a la barra.',
        'En esta macro escribes una línea por poción, con la mejor arriba. El botón usa la mejor que tengas, y cuando se acaba, pasa sola a la siguiente.',
        'Por ejemplo: Poción de sanación superior en la primera línea, y Poción de sanación en la segunda.',
        'Las pociones comparten el mismo tiempo de espera, así que cada pulsado gasta solo una. No hay forma de tomarte dos de golpe.',
    ]},
    {"id": 'p26', "post": 6.5, "frases": [
        'Número veintiséis, y este casi nadie lo conoce. Abres tu personaje y dejas pulsada la tecla Alt con el ratón encima de una ranura.',
        'Por ejemplo, encima de los guantes. Si en tus bolsas traes otros guantes, aparecen ahí mismo, al lado de la ranura.',
        'Y con Alt y clic, te los pones. Sin abrir cinco bolsas llenas de verdes buscando uno.',
        'Del treinta al cuarenta y cinco, las bolsas se llenan de piezas de las misiones. Así sabes en un segundo si traes algo mejor que lo que llevas puesto.',
    ]},
    {"id": 'p25', "post": 6.5, "frases": [
        'Número veinticinco: la señal con una tecla, para avisarle a tu grupo sin escribir nada.',
        'En World of Warcraft Forever puedes señalar un punto o un bicho, y todo tu grupo ve la señal. Se le asigna una tecla en Atajos de teclado, en la parte de marcas.',
        'Y si dejas pulsada la tecla, sale una rueda con cuatro avisos: en camino, atacar, ayuda y advertencia.',
        'En mazmorras con desconocidos que no escriben, esto vale oro: señalas al bicho que va primero, y todos saben a cuál pegarle.',
    ]},
    {"id": 'gracias1', "frases": [
        'Y gracias a quienes nos escriben. Un espectador, Daniel, nos dijo que los videos están llenos de información valiosa, que el sarcasmo le termina gustando, y que se nota la dedicación.',
        'Y pidió salir en el siguiente video. Daniel, aquí estás. Y otro, Jesús, nos cuenta que casi no juega, pero que nos ve al llegar del trabajo, mientras cocina.',
        'Jesús, gracias por dejarnos entrar a tu cocina. Todos los comentarios se leen, y si este video te está sirviendo, suscríbete, que los mejores vienen al final.',
    ]},
    {"id": 'p24', "post": 6.5, "frases": [
        'Número veinticuatro: las barras de acción, y cuarenta y ocho botones sin estirar la mano.',
        'En Opciones, Barras de acción, enciendes las barras dos, tres, cuatro y cinco. Ya tienes sitio para todo.',
        'Luego eliges doce teclas cómodas alrededor de tu mano: del uno al cuatro, la Q, la E, la R, la F, la Z, la X, la C y la V.',
        'Cada una con Mayúsculas, con Control y con Alt. Doce teclas por cuatro, son cuarenta y ocho botones.',
        'Y un consejo de un jugador que lleva más de quince años en esto: la montura, en Mayúsculas y Espacio.',
        'Ojo, que World of Warcraft Forever salió con un cambio en las teclas: la A y la D ya no giran a tu personaje. Ahora lo mueven de lado.',
    ]},
    {"id": 'p23', "post": 6.5, "frases": [
        'Número veintitrés, sobre todo para guerreros y pícaros: vendarte a ti mismo sin soltar al enemigo.',
        'Si usas la venda con un compañero seleccionado, la venda se va para él. Y tú te quedas sangrando.',
        'Esta macro le dice al juego que la venda es siempre para ti, tengas a quien tengas seleccionado.',
        'Del treinta al cuarenta y cinco, la que toca es la Venda de seda. Cuando cambies de venda, solo cambias el nombre en la macro.',
    ]},
    {"id": 'p22', "post": 6.5, "frases": [
        'Número veintidós: la cámara que deja de regresarse sola detrás de ti.',
        'Por defecto, la cámara siempre vuelve a la espalda de tu personaje. Si corres y quieres ver quién te persigue, el juego te la regresa.',
        'Se cambia en Opciones, Controles, Estilo de seguimiento de cámara: nunca ajustar la cámara.',
        'Así puedes correr hacia un lado mirando hacia otro. Un jugador dice que es obligatorio, y otro, que la cámara automática se ve y se siente horrible.',
    ]},
    {"id": 'p21', "post": 6.5, "frases": [
        'Número veintiuno, para cazadores: tu mascota, en un solo botón.',
        'Curar a tu mascota, llamarla y revivirla son tres hechizos y tres botones. Con esta macro son uno.',
        'Si tu mascota está contigo, el botón la cura con Aliviar mascota. Y si no está, la llama.',
        'Y si lo pulsas con Mayúsculas, la revive. Los nombres van en español, tal como los ves en la ficha.',
    ]},
    {"id": 'p20', "post": 6.5, "frases": [
        'Número veinte: las placas de nombre que te avisan cuando un bicho te está pegando a ti.',
        'En World of Warcraft Forever, las placas de nombre tienen su propia sección en Opciones. Y el aviso de amenaza viene apagado.',
        'Lo enciendes, y la barra del bicho cambia de color cuando va por ti. Si no eres el tanque, que nunca esté en rojo. Si eres el tanque, que siempre lo esté.',
        'Y de paso, elige Apilar, para que en un grupo grande las placas no se encimen, y activa el color de clase.',
    ]},
    {"id": 'burla1', "frases": [
        'Y otro comentario. Un espectador, Luisito, nos preguntó si los comentarios se los pasamos a ChatGPT para que los responda, porque solo nos faltan los emoticonos.',
        'Tienes razón, Luisito, nos faltan los emoticonos. Te debemos una carita sonriente, y una macro para ponerla. Esa todavía no la encontramos.',
    ]},
    {"id": 'p19', "post": 6.5, "frases": [
        'Número diecinueve, para magos: dos hechizos con la misma tecla, uno detrás del otro.',
        'Es la macro de secuencia. Primer pulsado: Nova de Escarcha, y el bicho se queda congelado. Segundo pulsado, con la misma tecla: Descarga de Escarcha.',
        'La secuencia solo avanza cuando tú pulsas y el hechizo sale. Si te lo interrumpen, se queda en el mismo paso.',
        'Y si pasan seis segundos, o cambias de objetivo, vuelve sola al principio.',
        'Sirve para cualquier clase que haga siempre lo mismo en el mismo orden: primero esto, y luego aquello.',
    ]},
    {"id": 'p18', "post": 6.5, "frases": [
        'Número dieciocho, y este es de los escondidos: ver el maná de tu sanador.',
        'Si eres tanque, tienes que saber si tu sanador tiene maná antes de jalar el siguiente grupo. Y World of Warcraft Forever esconde ese dato.',
        'En los marcos de grupo normales, la opción de mostrar las barras de poder no hace nada. Solo funciona con el estilo de banda.',
        'Así que entras al Modo de edición, pones los marcos de grupo con estilo de banda, y luego, en Opciones, enciendes las barras de poder y los colores de clase.',
        'Desde ese momento, el maná del sanador está a la vista de todos, y nadie jala un grupo con el sanador en cero.',
    ]},
    {"id": 'p17', "post": 6.5, "frases": [
        'Número diecisiete: el hechizo que se busca objetivo solo, y que nunca le pega a tu amigo.',
        'Al limpiar un campamento, matas a un bicho y te quedas seleccionando un cadáver. O tienes seleccionado a un compañero, y el hechizo no sale.',
        'Esta macro suelta a tu objetivo si está muerto o si es un aliado, agarra al enemigo más cercano, y lanza el hechizo. Todo con un solo pulsado tuyo.',
        'El ejemplo de la ficha es de mago, con Descarga de Escarcha, pero sirve con el hechizo principal de cualquier clase.',
        'Solo un aviso: no la pongas en tus botones de curar, porque te cambiaría al aliado por un enemigo.',
    ]},
    {"id": 'p16', "post": 6.5, "frases": [
        'Número dieciséis: saber a quién le está pegando el bicho.',
        'Junto al marco de tu objetivo puede salir otro más pequeño: el objetivo de tu objetivo. Y viene apagado.',
        'Se enciende en Opciones, en la parte de Combate. Y en una mazmorra sabes al instante si el bicho dejó al tanque y va por ti, o por el sanador.',
        'Un jugador dice que es vital para cualquier contenido, y que debería venir encendido. No le falta razón.',
    ]},
    {"id": 'gracias2', "frases": [
        'Y gracias también a Jonathan, que va en el doscientos cinco de herrería, con minería, al nivel cuarenta, y nos cuenta que le sirvió saber dónde farmear el mitril.',
        'Y a Adam, que descubrió mucha información nueva para subir cualquier profesión. Y a Felipe, que volvió al juego después de quince años, y solo puede jugar dos o tres horas a la semana.',
        'Felipe, este video es para ti: los ajustes se ponen una sola vez, y esas tres horas rinden más.',
    ]},
    {"id": 'p15', "post": 6.5, "frases": [
        'Número quince, para guerreros: la actitud y la habilidad en un solo botón.',
        'Abrumar solo se puede usar en Actitud de batalla. Si estás en otra actitud, la pulsas y no pasa nada.',
        'Con esta macro, si no estás en la actitud correcta, el primer pulsado te cambia, y el segundo lanza Abrumar. Y empiezas a atacar sin otra tecla.',
        'La segunda macro de la ficha es la del pánico: te pone en Actitud defensiva, con el arma de una mano y el escudo, en medio del combate.',
        'Solo tienes que escribir el nombre exacto de tu arma y de tu escudo, tal como salen en el juego.',
    ]},
    {"id": 'p14', "post": 6.5, "frases": [
        'Número catorce: dos cosas que antes eran add-ons, y que World of Warcraft Forever ya trae dentro. El temporizador de golpes y el medidor de daño.',
        'El temporizador es una barra que te dice cuándo cae tu próximo golpe automático. Al guerrero le dice cuándo llega la ira, y al cazador, cuándo moverse sin cortar el disparo.',
        'El medidor te dice cuánto daño o cuánta sanación haces tú, y cada uno de tu grupo.',
        'Los dos están en las opciones avanzadas. Si no los encuentras, escribe su nombre en el buscador.',
        'Y luego, en el Modo de edición, los haces pequeños y los dejas solo para el combate.',
    ]},
    {"id": 'p13', "post": 6.5, "frases": [
        'Número trece: el botón de emergencia que corta lo que estés lanzando.',
        'Estás a media Descarga de las Sombras, y un bicho se te pega. Necesitas el Miedo ya, y el hechizo que estás lanzando no te deja.',
        'Con esta macro, la primera línea corta lo que estés lanzando, y la segunda lanza el Miedo. Un solo botón, y sin moverte.',
        'El mago la usa con Nova de Escarcha o con Contrahechizo. Y cualquier clase que lance hechizos tiene uno de emergencia para ponerle.',
    ]},
    {"id": 'burla2', "frases": [
        'Y el último comentario. En el video de la ruta, un espectador nos escribió que en la práctica esas rutas no se pueden hacer en un reino JcJ, por culpa de los camperos de la Horda.',
        'Tienes razón, la ruta no traía a los camperos incluidos. Para eso está el número ocho, que viene enseguida: alejar la cámara, y ver al campero antes de que él te vea a ti.',
    ]},
    {"id": 'p12', "post": 6.5, "frases": [
        'Número doce: tus habilidades importantes, en medio de la pantalla.',
        'Es el gestor de reutilizaciones. Pone junto a tu personaje los tiempos de espera de las habilidades que tú elijas, y también lo que le queda a cada efecto.',
        'El brujo, por ejemplo, ve cuánto les queda a sus hechizos de daño en el tiempo, sin mirar la barra del bicho.',
        'Se enciende en las opciones avanzadas, y se coloca con el Modo de edición. Y Blizzard lo sigue puliendo: lo ajustó en cuatro correcciones de noviembre.',
        'Así no te pasa lo que cuenta un jugador: me morí, y tenía la burbuja lista.',
    ]},
    {"id": 'p11', "post": 6.5, "frases": [
        'Número once, para sacerdotes, y para cualquier hechizo canalizado: la Tortura mental que no se corta a sí misma.',
        'Si spameas el botón mientras canalizas, el juego reinicia la canalización, y pierdes el daño que te faltaba.',
        'Esta macro le dice al juego: si ya estoy canalizando Tortura mental, no hagas nada.',
        'Así puedes pulsar todo lo que quieras. Solo se corta si te mueves o si lanzas otra cosa. Y sirve igual para cualquier canalización, cambiando el nombre.',
    ]},
    {"id": 'p10', "post": 6.5, "frases": [
        'Número diez: una decisión que creías que era para siempre.',
        'Al empezar World of Warcraft Forever, el juego te pregunta si quieres los modelos de personaje originales de dos mil cuatro, o los actualizados.',
        'Y esa elección no es para siempre. Se cambia cuando quieras, en Opciones, Gráficos, Modelos de personaje.',
        'Y ahí mismo está el campo de visión. Si lo subes al máximo, ves más de lo que hay a tu alrededor sin mover la cámara.',
    ]},
    {"id": 'p09', "post": 6.5, "frases": [
        'Número nueve, para cazadores: la Bengala que cae justo donde está tu ratón.',
        'Normalmente, la Bengala te pone un círculo en el suelo, y tienes que hacer clic para soltarla.',
        'Con esta macro de una sola línea, cae al instante donde apuntas con el ratón. Sin círculo y sin clic de más.',
        'Cuando necesitas la Bengala, la necesitas ya. Y ese medio segundo de menos cuenta.',
    ]},
    {"id": 'p08', "post": 6.5, "frases": [
        'Número ocho: alejar la cámara más de lo que te deja el menú.',
        'En Opciones, Controles, la distancia máxima de la cámara tiene un tope. Pero hay un comando de consola que la aleja todavía más.',
        'Lo escribes en el chat, tal como lo ves en la ficha, con el número dos punto seis. Y la cámara se va hacia atrás.',
        'Así ves a la patrulla antes de que ella te vea a ti. Porque en World of Warcraft Forever, si te rodean los bichos, te matan.',
    ]},
    {"id": 'p07', "post": 6.5, "frases": [
        'Número siete: encontrar a un bicho por su nombre, aunque lo tengas a la espalda.',
        'En el megaservidor, los bichos de misión están rodeados de jugadores, y tabulando seleccionas a todos menos al tuyo.',
        'Esta macro lleva escrito el nombre del bicho. Al pulsarla, lo selecciona aunque no lo estés mirando, le pone la calavera, y lo señala con una marca.',
        'Y sirve igual para un raro: si anda cerca, lo encuentras con un botón.',
        'Ojo, no hace nada sola. No rastrea ni avisa de nada. Solo trabaja cuando tú la pulsas.',
    ]},
    {"id": 'p06', "post": 6.5, "frases": [
        'Número seis: una sola tecla para todo. Hablar, saquear, minar, y recoger objetos de misión.',
        'Es la tecla de interacción. Se enciende en Opciones, Controles, y se le asigna una tecla en Atajos de teclado. El cinco, por ejemplo, o un botón del ratón.',
        'Con ella hablas con el personaje más cercano, abres el buzón, o sacas la hierba o la veta, sin apuntar con el ratón.',
        'Y en el megaservidor, donde todos pelean por el mismo objeto de misión, si la pulsas mientras corres hacia él, puede que lo agarres antes que otro jugador.',
        'Ponle al lado el despojar automáticamente, y ya no haces ni un clic de más.',
    ]},
    {"id": 'p05', "post": 6.5, "frases": [
        'Número cinco, para sacerdotes, druidas, paladines y chamanes: pegar y curar con el mismo botón.',
        'Con un enemigo seleccionado, el botón le pega. Con un aliado seleccionado, o contigo, el botón cura.',
        'Y si pones el ratón encima de la barra de vida de un compañero, lo cura a él, sin soltar al enemigo que tienes seleccionado.',
        'Para el sacerdote: Sanación relámpago y Punición. Para el druida: Rejuvenecimiento y Fuego lunar. Un jugador lo resume en dos palabras: cine absoluto.',
        'Un botón, tres cosas. Y en una mazmorra donde también te toca pegar, es la diferencia entre ayudar y quedarte mirando.',
    ]},
    {"id": 'p04', "post": 6.5, "frases": [
        'Número cuatro, y aquí está la respuesta para Iván: el chat que se siente vacío.',
        'En World of Warcraft Forever, el chat general va por capa. Si tu capa está vacía, tu chat también. Y muchos jugadores cuentan que el de buscar grupo y el de comercio, igual.',
        'Blizzard no ha anunciado un canal global. Lo que sí existe es la herramienta de Buscar grupo, que Blizzard corrigió el veinte de noviembre.',
        'No te mete en una cola automática. Publicas tu papel y la mazmorra, o miras los grupos que ya están publicados, y susurras para entrar.',
        'Y el ajuste escondido: en Opciones, Idioma y social, está el Idioma preferido. Ese ajuste guía a qué capa te mandan.',
        'Un jugador lo tenía en francés sin saberlo, y el juego lo juntaba con franceses. Creía que había poca gente. Lo que había eran pocos hispanos en su capa.',
        'Ponlo en español, y tu capa y su chat van a tener más gente que habla como tú.',
    ]},
    {"id": 'p03', "post": 6.5, "frases": [
        'Número tres, para todos los que hacen daño en una mazmorra: pegarle siempre a lo que le pega el tanque.',
        'Primero pones al tanque de foco. Cómo se pone el foco, te lo cuento en el número uno.',
        'Y luego, esta macro de una línea: ayudar al foco. Al pulsarla, seleccionas el bicho que tiene el tanque.',
        'Así nunca le pegas al bicho equivocado, ni rompes el control de otro jugador. Y sirve igual en los campos de batalla.',
    ]},
    {"id": 'p02', "post": 6.5, "frases": [
        'Número dos: todo lo de las macros de ratón, pero sin escribir ni una sola macro.',
        'En Opciones, Combate, hay tres ajustes nuevos para quien viene del juego original: lanzamiento sobre el ratón, tecla de lanzamiento al foco, y autolanzamiento.',
        'Con el primero, cualquier botón de tu barra cae sobre el compañero o el bicho que tengas bajo el ratón.',
        'Un jugador lo llama una bendición: el brujo les pone sus maldiciones a varios bichos sin cambiar de objetivo.',
        'Con la tecla de foco, por ejemplo Mayúsculas, cualquier hechizo va a tu foco. Pero ojo: si esa combinación ya tiene otra cosa asignada, gana la otra.',
        'Y si no encuentras los nombres, escribe ratón, o foco, en el buscador de opciones.',
    ]},
    {"id": 'p01', "post": 6.5, "frases": [
        'Y el número uno. Algo que el World of Warcraft original no tenía, y que World of Warcraft Forever sí trae: el foco.',
        'El foco es un segundo objetivo. Tienes seleccionada la calavera para pegarle, y además vigilas a otro bicho en su propio marco.',
        'Se pone con una macro de una sola palabra, que ves en la ficha. Con un bicho seleccionado, lo pone de foco. Sin nada seleccionado, lo quita.',
        'Y la segunda macro: Polimorfia al foco. Le pones la oveja al bicho del foco sin soltar la calavera, y ves su barra, y cuánto le queda a tu oveja.',
        'Lo mismo sirve para el Miedo del brujo, la Trampa congelante del cazador, o la interrupción de cualquier clase.',
        'Un jugador que lleva años en esto dice que el foco no existía en el juego original, y que traerlo a World of Warcraft Forever fue una gran decisión.',
        'Y el nueve de diciembre abren las bandas. Si en un jefe te toca controlar a un bicho, lo pones de foco, y sabes antes de que se rompa.',
    ]},
    {"id": 'cierre', "frases": [
        'Y esos son los treinta ajustes y macros que debes poner en World of Warcraft Forever, de la voz que no te deja en paz al foco que el juego original no tenía.',
        'Todas las macros están en la descripción, listas para copiar. Y si eres como José María, que pone nuestras guías en otro monitor mientras juega, este es para dejarlo abierto.',
        'Cuéntame en los comentarios cuál de los treinta no conocías, y cuál es tu macro secreta.',
        'Si este video te ahorra veinte clics por mazmorra, suscríbete y compártelo con tu hermandad. Y si tu tanque nunca ve el maná del sanador, ya sabes a quién mandárselo.',
        'Nos vemos en la próxima crónica. Y nos vemos en Azeroth.',
    ]},
]

TRANSICIONES = [("continua", 0.1)] * (len(ESCENAS) - 1)

LYRIA = dict(
    estilo="Epic fantasy orchestral underscore like a classic high-fantasy MMORPG soundtrack, instrumental only, no vocals.",
    escenas={},
    tramos=[   # OST de WoW (musica_wow.py); timeline del 30-nov (1633,75 s); cada tramo <= 175 s; solo temas ya bajados en audio/wow
        (['intro', 'reglas'], 'Legends of Azeroth'),      # 0-112,5
        (['p30', 'p29'], 'Trabalomas'),                   # 112,5-200
        (['overgear'], 'Posada'),                         # 200-275 (suena la música de Overgear)
        (['p28', 'burla0', 'p27'], 'Baldíos'),            # 275-400
        (['p26', 'p25', 'gracias1'], 'Tierras del Interior'),  # 400-512,5
        (['p24', 'p23', 'p22'], 'Mil Agujas'),            # 512,5-632,5
        (['p21', 'p20', 'burla1'], 'Feralas'),            # 632,5-725
        (['p19', 'p18', 'p17'], 'Humedales'),             # 725-855
        (['p16', 'gracias2', 'p15'], 'Tanaris'),          # 855-960
        (['p14', 'p13', 'burla2'], 'Tuercespina'),        # 960-1062,5
        (['p12', 'p11', 'p10'], 'Bosque del Ocaso'),      # 1062,5-1177,5
        (['p09', 'p08', 'p07'], 'Garganta de Fuego'),     # 1177,5-1285
        (['p06', 'p05'], 'Trabalomas'),                   # 1285-1380
        (['p04', 'p03'], 'Tierras del Interior'),         # 1380-1477,5
        (['p02', 'p01'], 'Estepas Ardientes'),            # 1477,5-1592,5
        (['cierre'], 'Legends of Azeroth'),               # 1592,5-1633,75
    ],
    reemplazos={"overgear": dict(archivo=r"medios\_overgear\musica_promo.mp3", desde=0.3, db=0, cruce=1.5)},
)

# --- VOCES: todo Remy (Applio)
VOCES = {"Remy": "applio"}
LEMAS = {"Remy": "La voz de siempre"}
NARRA = {f"{_e['id']}_{_i}": "Remy" for _e in ESCENAS for _i in range(len(_e["frases"]))}
VOZ_POR_FRASE = {k: "applio" for k in NARRA}
