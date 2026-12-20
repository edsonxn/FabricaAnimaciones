# -*- coding: utf-8 -*-
"""¿Qué pasa DENTRO de ti si comes el chile MÁS picante? — largo HORIZONTAL de Kuriox (~5 min), ACUARELA PINTADA A MANO POR
CÓDIGO (la del cachalote) con la vara de calidad §R75 (mano = MITÓN + pulgar). Gancho = la prueba videos/chile_dentro/ (14-dic).

Por qué (19-dic): chicle en acuarela («¿qué pasa DENTRO…?», una pregunta) 43,7 % visto; listas 22-35 %; fuera rompen los «qué pasa
dentro de tu cuerpo» (Por Dentro De Todo ×87/×38). Análisis §R77 (18-dic): una pregunta, 4-6 min, el MECANISMO con imagen justo
tras el gancho, nada de reglas ni enciclopedia antes, tarjetas DENTRO del punto con remate.

Datos: investigacion.md (19-dic, cada uno con su fuente; la voz no cita fuentes §R22). Descartados: hipo, endorfinas, «ni un grado»,
«la caseína atrapa», «la cerveza calma», «los receptores se cansan», 16 M de la capsaicina pura.

COMENTARIOS (§R18, §R46, §R50, §R74; todos de BXen_8Px3-4, ≤ 10 días al 19-dic; ninguno usado antes):
  agradecimientos (4):
    @amritkaurkhalsa5345    UgwBZ-czqPP6YQy5w0t4AaABAg  15-dic «Nunca la mordí, no era idio…»
    @jorgecastillejo2338    Ugyb7EYe6v1rw8qzK-l4AaABAg  11-dic «todos lo probamos, a nadie nos funcionó»
    @maverickcuellar7737    UgzqxpKbcfOn5cOmqFl4AaABAg  13-dic «Mi mujer lo usa como exfoliante»
    @hectorrioslagarde6308  UgwoIfHwu1PDYCuza1d4AaABAg  19-dic «hasta ahora supe por qué el color azul de esa goma»
  críticas con burla (3):
    @LinomoisesMandujanov   UgytYfJP3-5H1jilslh4AaABAg  18-dic «no explicas con precisión»
    @DonFlecoMascotasTel    UgyZwGSzftLENPGLKLh4AaABAg  19-dic «el objetivo es el dinero… no aprendemos más»
    @santaclaus179          UgxVdf12mYhD7a0nWHt4AaABAg  15-dic «una vil porquería… no entiendo cómo Pelikan…»
"""

TITULO = "¿Qué pasa DENTRO de ti si comes el chile MÁS picante?"
ARCHIVO = "chile_picante"
ESTILO_VISUAL = "documental"      # escenas que dibujan el cuadro entero (kit acuarela.py; docs/estilo_acuarela_pincel.md)
DURACION = None
BPM = 88
GAP = 0.3
FPS = 24                          # la tinta «hierve» a 12 fps (en dos)
# Voz del canal desde el 8-dic (Marto). Corchetes suaves: nunca susurros ni excitado.
VOZ = dict(motor="elevenlabs", voice_id="ojGau167OE7nUATM1xDa", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"))
FONETICA = {}
ALIAS_QA = {"curie": "kuri", "kurri": "kuri", "curi": "kuri", "pepperx": "pepper x", "peperx": "pepper x", "curry": "currie",
            "ambrit": "amrit"}
# 19-dic: gancho_2 CER 0 y frase completa («…es un engaño.»), solo termina pegada al corte
TAIL_MAX_POR_FRASE = {"gancho_2": 1.3}
MEZCLA = dict(musica=-22.0, sfx=-24.0, fx=-9.0)
SUBTITULOS = False
MUSICA = {}
TRANSICIONES = [("continua", 0.3)] * 7    # plano secuencia: los cambios los dibuja escenas.py

LYRIA = dict(
    estilo="Playful hand-made animated storybook score: marimba, pizzicato strings, felt piano, light Mexican guitar and a "
           "comic tuba; curious and cheeky, watercolour cartoon feel. Sparse, low in the mix for a narrator. Instrumental only.",
    escenas={
        "gancho": ("Cheeky Mexican kitchen comedy that heats up, a comic freeze, then a curious dive.", 4),
        "lengua": ("Curious micro-world wonder: plucky pizzicato, glassy celesta, a sneaky 'false key' motif.", 4),
        "escala": ("Old-time lab tasting comedy, then a rising comic build.", 3),
        "alarma": ("Comic fire-alarm panic, then a calm milky resolve.", 4),
        "viaje": ("Descending journey through tunnels, a little ominous, then a comic exit.", 4),
        "gusto": ("Warm, cheeky and light: birds, fields, a Mexican guitar.", 3),
        "cierre": ("Warm recap ending on a tender playful final chord.", 3),
    },
    tramos=[(["gancho", "lengua", "escala"], "Begin softly. Clear changes of mood at each section boundary."),
            (["alarma", "viaje"], "Continue the same instrumentation."),
            (["gusto", "cierre"], "Continue the same instrumentation. End on a short playful final chord.")],
)

ESCENAS = [
    {"id": "gancho", "pre": 0.4, "frases": [
        "Imagina que muerdes el chile más picante del mundo. [short pause] Uno que pica cientos de veces más que un jalapeño.",
        "En dos segundos te arde la boca, te lloran los ojos, te escurre la nariz y sudas como si estuvieras dentro de un horno.",
        "Pero aquí viene lo raro: [short pause] tu boca no se está quemando. No hay fuego: es química. Es un engaño.",
        "Y para descubrir quién te está engañando, Kuri se va a meter en tu lengua.",
        "El culpable se llama capsaicina. [short pause] Y no quema nada: trae una llave falsa de tus alarmas de calor.",
    ]},
    {"id": "lengua", "frases": [
        "Mira de cerca. En tu lengua hay nervios llenos de cerraduras diminutas. Son tus alarmas de calor.",
        "Cada cerradura se abre sola cuando algo pasa de unos cuarenta y tres grados, la temperatura que ya te quema.",
        "Y la capsaicina tiene la forma de una llave falsa. Se mete en la cerradura y la abre... sin nada de calor.",
        "El nervio no sabe la diferencia. Manda la señal, y tu cerebro entiende lo único que conoce: [short pause] fuego.",
        "Esa cerradura la descubrió David Julius justamente usando capsaicina, y por eso se llevó el Nobel de Medicina en dos mil veintiuno.",
        "Amrit nos escribió que nunca mordió la goma azul, porque no era... bueno, ya sabes. Muy bien, Amrit. Lo malo es que hay gente que muerde llaves falsas a propósito.",
    ]},
    {"id": "escala", "frases": [
        "¿Y cómo se mide cuánto miente un chile? En mil novecientos doce, Wilbur Scoville lo midió con lenguas humanas.",
        "Disolvía el chile en agua con azúcar, una y otra vez, hasta que sus catadores ya no sentían nada.",
        "A un jalapeño hay que diluirlo unas ocho mil veces, como mucho. Al Pepper X, el récord del mundo, unos dos millones setecientas mil.",
        "A Ed Currie, su creador, le ardió tres horas y media. Y lo que pica no son las semillas: es la parte blanca de adentro.",
        "Lino nos escribió que aquí no explicamos con precisión. Ahí va, Lino: dos millones seiscientas noventa y tres mil unidades Scoville, de promedio. Si quieres más precisión, muérdelo tú.",
    ]},
    {"id": "alarma", "frases": [
        "Ahora, tu cerebro cree que hay un incendio en tu boca, así que activa el protocolo de emergencia.",
        "Te escurre la nariz, te suda la frente, se te pone roja la cara... y si el picante llega a la nariz, lloras. Todo contra un fuego que no existe.",
        "Y entonces haces lo que todos: un vaso de agua. [short pause] Error.",
        "Jorge Castillejo nos contó de la goma azul: todos lo probamos y a nadie nos funcionó. Gracias, Jorge, porque con el vaso de agua pasa exactamente lo mismo.",
        "La capsaicina se porta como aceite: el agua no se la lleva, solo la pasea por toda la boca.",
        "En una prueba con setenta y dos personas, lo que mejor funcionó fue la leche: en diez segundos, el ardor bajó a la mitad. Y no hace falta que sea entera.",
        "Y el alcohol es peor: hace que tus alarmas se disparen a unos treinta y cuatro grados... menos que tu propio cuerpo.",
    ]},
    {"id": "viaje", "frases": [
        "Kuri sigue bajando. Primera parada, el estómago. [short pause] Y aquí hay buenas noticias: el picante no causa úlceras. Esas las causa sobre todo una bacteria.",
        "Pero con los chiles más bravos sí ha habido sustos. A un hombre, tras un Carolina Reaper en un concurso, se le apretaron por un rato las arterias del cerebro.",
        "Otro vomitó tan fuerte, tras un reto con chile fantasma, que se le rompió el esófago. Y en dos mil veintitrés se retiró de las tiendas un reto de una sola botana picante.",
        "Don Fleco nos escribió que al final todo es por dinero. Pues mira, Don Fleco: los que se apuntan a esos retos pagan por sufrir. Ahí el negocio no es de nosotros.",
        "Y la última parada... también tiene cerraduras de calor. Por eso el chile arde dos veces. Los médicos, medio en broma, hasta le pusieron nombre: [short pause] jalaproctitis.",
    ]},
    {"id": "gusto", "frases": [
        "¿Y por qué alguien querría sufrir así? Tiene nombre: masoquismo benigno. El cuerpo grita peligro, la cabeza sabe que no lo hay, y se disfruta como una montaña rusa.",
        "Y se entrena: en un estudio, dos semanas de enjuagues con capsaicina bajaron el ardor casi una cuarta parte. Por eso a quien come chile a diario le pica menos.",
        "La capsaicina hasta acabó en parches para quitar el dolor. Y Maverick nos contó que su esposa usa la goma azul como exfoliante. Gracias, Maverick: aquí todo lo que raspa o arde termina en el botiquín.",
        "Y hay alguien a quien el chile no le hace nada: los pájaros. Su cerradura es distinta y la llave falsa no entra. Se comen los chiles, no sienten nada y siembran las semillas por todos lados.",
        "Los biólogos creen que el chile se volvió picante para eso: para que lo comieran las aves y no los ratones, que destruyen sus semillas. Luego lo domesticamos en México... y le arruinamos el plan.",
    ]},
    {"id": "cierre", "post": 1.5, "frases": [
        "Santaclaus nos escribió que la goma azul es una vil porquería. Duras palabras, viniendo de alguien que solo trabaja una noche al año.",
        "Y a Héctor Ríos, que hasta ahora supo para qué era el azul de su goma de la primaria: gracias. Nunca es tarde. Hoy también supiste por qué te lloran los ojos con la salsa.",
        "Tus comentarios los leemos todos. Cuéntanos: [short pause] ¿cuál es el chile más picante que te has comido, y qué tomaste después?",
        "Y si te gustó, suscríbete, y compártelo con quien todavía apaga el chile con agua.",
    ]},
]
