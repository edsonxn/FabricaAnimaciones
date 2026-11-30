# -*- coding: utf-8 -*-
"""GUION — «Qué pasó con el Yermo Capital DESPUÉS de Fallout 3» (Radio Yermo, 4.º largo, 30-nov-2026).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Radio Yermo); receta y voz de `videos/fo_enemigos_ocultos/guion.py`.
Datos: Nukapedia EN (texto fuente con sus citas) → `_investigacion.md` (con URL de cada dato); nombres en español comprobados en
fallout.fandom.com/es el 30-nov: «Elder» en FO3 y «Maestre» en FO4, «Hermandad del Acero», «Tropa de Lyons», «El Prydwen»,
«Hijos de Átomo», «Guía de supervivencia del Yermo», «Base Aérea Adams», «La Ciudadela». Cicatriz de Maxson por la garra mortal,
«flesh wound» de Sarah y lo de los riñones: comprobados en el artículo de Arthur Maxson (30-nov). La voz NO cita fuentes; las
frases de personajes van PARAFRASEADAS (FO4 en español solo trae subtítulos: nada entre comillas como cita literal).
Lo del Club de Creación se dice como tal («un contenido oficial del Club de Creación»), no como canon duro (§ Avisos de la investigación).
Referencia: ghoul explains «What Happened To The Capital Wasteland After Fallout 3?» ×9,2 (lista y orden propios).
Orden: cronológico de lo que pasa después (Lyons → Maxson → Prydwen…), cierre = la serie en 2296. Capítulos 1-14 (no cuenta atrás).
Canal sin comentarios (0 en 10 d): sin agradecimientos ni críticas. Suscripción con la cifra real (3 de cada 100, `yt metricas` 30-nov).
"""

TITULO = "Qué pasó con el Yermo Capital DESPUÉS de Fallout 3"
ARCHIVO = "fo_yermo_capital"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {}
CER_MAX_POR_FRASE = {"c1_0": 0.059, "c1_1": 0.024, "c2_4": 0.021, "c3_0": 0.036, "c3_2": 0.021, "c4_2": 0.021, "c5_0": 0.071, "c5_4": 0.05, "c6_5": 0.035, "c7_1": 0.025, "c7_2": 0.047, "c7_4": 0.04, "c8_5": 0.048, "c10_0": 0.033, "c14_2": 0.042, "c14_3": 0.025, "epilogo_4": 0.019}   # 30-nov: solo nombres (Whisper: Lions/Owen/Danz/Pridwen/Lee/Simmer/Shepard/Maxon/Bixley/GSK/birdie birds/Mark II)
TAIL_MAX_POR_FRASE = {}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    # (izq, arriba, der, abajo): quita los subtítulos/diálogos del juego en inglés de cada clip (OCR de nucleo/texto_clips.py,
    # 30-nov). CAMARA de efectos.py solo mueve imágenes fijas: en clips el recorte va aquí.
    recorte_por={"scene-005": (0, 0, 0, 0.153),
        "scene-011": (0, 0, 0, 0.394),
        "scene-012": (0, 0, 0, 0.363),
        "scene-016": (0, 0, 0, 0.285),
        "scene-018": (0, 0, 0, 0.324),
        "scene-019": (0, 0, 0, 0.31),
        "scene-020": (0, 0.194, 0, 0),
        "scene-021": (0, 0, 0, 0.342),
        "scene-023": (0, 0, 0, 0.285),
        "scene-024": (0, 0, 0, 0.242),
        "scene-025": (0, 0, 0, 0.285),
        "scene-027": (0, 0, 0, 0.286),
        "scene-031": (0, 0, 0, 0.4),
        "scene-032": (0, 0, 0, 0.363),
        "scene-035": (0, 0, 0, 0.351),
        "scene-037": (0, 0, 0, 0.242),
        "scene-041": (0, 0.03, 0, 0.31),
        "scene-042": (0, 0.03, 0, 0.28),
        "scene-043": (0, 0, 0, 0.242),
        "scene-044": (0, 0, 0, 0.333),
        "scene-045": (0, 0.03, 0, 0.295),
        "scene-046": (0, 0, 0, 0.242),
        "scene-047": (0, 0, 0, 0.324),
        "scene-048": (0, 0, 0, 0.329),
        "scene-049": (0, 0, 0, 0.429),
        "scene-050": (0, 0, 0, 0.242),
        "scene-051": (0, 0, 0, 0.37),
        "scene-054": (0, 0.085, 0, 0.285),
        "scene-059": (0, 0, 0, 0.242),
        "scene-060": (0, 0.085, 0, 0.285),
        "scene-061": (0, 0.085, 0, 0.285),
        "scene-063": (0, 0, 0, 0.107),
        "scene-064": (0, 0, 0, 0.367),
        "scene-068": (0, 0, 0, 0.31),
        "scene-075": (0.3, 0, 0, 0.4),
        "scene-076": (0, 0, 0.05, 0.31),
        "scene-077": (0, 0, 0.05, 0.345),
        "scene-081": (0, 0, 0, 0.285),
        "scene-082": (0, 0, 0, 0.4),
        "scene-083": (0, 0, 0, 0.296),
        "scene-084": (0, 0, 0, 0.329),
        "scene-085": (0, 0, 0, 0.387),
        "scene-087": (0, 0, 0, 0.281),
        "scene-088": (0, 0, 0, 0.346),
        "scene-089": (0, 0, 0, 0.242),
        "scene-091": (0, 0, 0, 0.291),
        "scene-094": (0, 0, 0, 0.351),
        "scene-097": (0, 0.359, 0, 0),
        "scene-098": (0, 0, 0, 0.333),
        "scene-099": (0, 0, 0, 0.296),
        "scene-100": (0, 0, 0, 0.291),
        "scene-105": (0, 0, 0, 0.242),
        "scene-106": (0, 0, 0, 0.363),
        "scene-107": (0, 0, 0, 0.285)},
    yt=dict(sufijo="Fallout", min_s=40, max_min=240, alto=1080,
            evitar_canales=["AdayCanarioWTF", "chrom3rat", "Lone Wolfhound"]),   # webcam fija · Tale of Two Wastelands · mods
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial (armar_musica_ost.py)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] Buenos días, Yermo. Aquí Radio Yermo, transmitiendo desde lo que queda de Washington.",
        "En julio, Bethesda confirmó que está rehaciendo Fallout tres. Vamos a volver al Yermo Capital con gráficos nuevos.",
        "Pero hay una pregunta que el juego nunca contesta: ¿qué pasó después? Cuando sales de la Ciudadela, con el agua limpia corriendo, ¿qué fue de toda esa gente?",
        "La respuesta está escondida en terminales de Fallout cuatro, en diálogos que casi nadie escucha, y en la serie. Y no es un final feliz.",
        "El jefe de la Hermandad se muere y nadie anota la fecha. Un niño de diez años que acaba mandando sobre toda la Hermandad. Una científica que se pasa al enemigo. Y un villano supermutante que nadie ha visto nunca.",
    ]},
    {"id": "linea", "frases": [
        "Primero, las fechas. Fallout tres pasa en el año dos mil doscientos setenta y siete. Broken Steel, dos semanas después.",
        "Fallout cuatro, en dos mil doscientos ochenta y siete: diez años más tarde. Y la serie, en dos mil doscientos noventa y seis.",
        "Diecinueve años de historia del Yermo Capital, contados a pedazos. Vamos a juntarlos.",
    ]},
    {"id": "c1", "frases": [
        "Capítulo uno. Los Lyons.",
        "Al final de Fallout tres, el Elder Owyn Lyons gana la guerra contra el Enclave, y su hija, la centinela Sarah Lyons, sobrevive al purificador.",
        "Diez años después, en el Prydwen, hay una terminal del procurador Quinlan con la historia oficial de la Hermandad. Ahí está todo, en tres líneas.",
        "Primero murió el Elder Owyn Lyons. Sarah lo sucedió como Elder, y cayó en batalla poco después. Y la Hermandad pasó años con un líder ineficaz tras otro.",
        "No dice el año, ni dónde murió Sarah, ni contra quién. Y fíjate en lo que falta: esa crónica oficial empieza con el Enclave ya derrotado. El héroe del Refugio ciento uno ni siquiera aparece.",
        "[deadpan] Salvaste la capital, encendiste el agua, mataste al presidente. Y en el libro de historia, no sales.",
    ]},
    {"id": "c2", "frases": [
        "Capítulo dos. Arthur Maxson.",
        "En Fallout tres es un escudero de diez años, tímido, que vive en la Ciudadela. Te cuenta, muy orgulloso, que una vez salió de patrulla con Sarah Lyons y le disparó. Pero poquito. Fue solo un rozón.",
        "Y en una terminal de la Ciudadela, su diario cuenta que Sarah le enseñó a matar a la gente apuñalándola en los riñones.",
        "Funcionó. A los doce años mató a dos saqueadores y salvó a la escolta que debía cuidarlo a él. A los trece mató solo a una garra mortal, y de ahí le quedó la cicatriz de la cara.",
        "A los quince mató a Shepherd, un líder supermutante. A los dieciséis hizo las paces con los Proscritos, los devolvió a la Hermandad, y lo nombraron Elder. En Fallout cuatro lo traducen como Maestre. El más joven de toda la historia de la orden.",
        "Y la misma terminal dice que en la Costa Oeste tuvieron que acabar con cultos que lo adoraban como a un dios. A él le ofendía.",
        "[sarcastic] El niño que le disparó a su maestra terminó con su propia religión. La Hermandad sí sabe reconocer el talento.",
    ]},
    {"id": "c3", "frases": [
        "Capítulo tres. La Ciudadela y el Prydwen.",
        "En Broken Steel puedes disparar el satélite del Enclave contra la Ciudadela. Pero en Fallout cuatro sigue en pie: sigue siendo el cuartel general.",
        "Danse dice que la comisaría de Cambridge no impone tanto como la Ciudadela, allá en el Yermo Capital. Y las cartas de los caídos se mandan de vuelta a la Ciudadela.",
        "El Prydwen salió de la Base Aérea Adams. La ingeniera Kells cuenta que, tras derrotar al Enclave, quedó una cantidad enorme de chatarra. Pasaron dos años solo juntando piezas, y el resto del tiempo armándolo.",
        "El primer dirigible construido después de la Gran Guerra. Cuarenta mil toneladas que la procuradora Ingram mantiene en el aire desde hace cinco años.",
        "Y en combate, Danse grita que recuerden la Ciudadela. Ningún juego explica qué pasó ahí para que se convirtiera en grito de guerra.",
        "[deadpan] El Enclave quería gobernar América desde el aire. Lo logró. Con el logo equivocado.",
    ]},
    {"id": "c4", "frases": [
        "Capítulo cuatro. El agua del Proyecto Pureza.",
        "Al final de Fallout tres el purificador se enciende, y en Broken Steel la Hermandad reparte el agua gratis, por orden de Lyons.",
        "La guía oficial describe al escriba Bigsley al borde de un colapso nervioso, con una fila de gente en su puerta. Y al resto de la Hermandad, harta de hacer de repartidora.",
        "Diez años después, en la Commonwealth, Deacon dice que extraña el Yermo Capital, porque allá sí te puedes tomar el agua.",
        "Y resume la región así: exporta agua purificada, tecnología decente, y una secta suicida que adora la radiación.",
        "Eso confirma que el agua quedó limpia, y que nadie le echó el virus modificado del Enclave.",
        "[sarcastic] La única prueba de que el agua del Yermo es potable la da Deacon. El que se cambia de cara y de historia cada semana.",
    ]},
    {"id": "c5", "frases": [
        "Capítulo cinco. La doctora Madison Li.",
        "Ella dirigía el laboratorio de Rivet City, ayudó con Liberty Prime y con el purificador. Y en Broken Steel, de repente, ya no está.",
        "La encuentras en Fallout cuatro, en el Instituto. Es la jefa de Sistemas Avanzados.",
        "No confiaba en la Hermandad, no le gustaba que tomaran el purificador por la fuerza, y temía que la vieran como un riesgo de seguridad. Así que se fue antes de que tú despertaras del coma.",
        "Lo mejor: el Instituto ya la conocía. En dos mil doscientos setenta y siete, el doctor Zimmer, el que buscaba a su androide, se instaló en el laboratorio de Li en Rivet City. Y ella se negó a hablar con él.",
        "[deadpan] Le cerró la puerta al Instituto. Y diez años después, el Instituto le dio una oficina.",
    ]},
    {"id": "c6", "frases": [
        "Capítulo seis. Rivet City y el androide.",
        "En Fallout tres, Harkness, el jefe de seguridad de Rivet City, resulta ser un androide escapado del Instituto. Tú decides si lo entregas o lo proteges.",
        "En Fallout cuatro, el Instituto existe, y Zimmer sigue fuera. Justin Ayo dirige su oficina de forma interina, porque Zimmer anda recuperando unidades de alto perfil.",
        "Una terminal del Ferrocarril dice que vieron a un cazador de sintéticos rumbo al sur, y que Watts se ofreció a seguirlos. Victoria Watts, la de Rivet City, era agente del Ferrocarril.",
        "Y en los archivos de Fallout cuatro existe un tipo de voz para Zimmer, sin una sola línea grabada. Iba a volver, y lo quitaron.",
        "[sighs] Danse también dice que creció en Rivet City, con un puesto de chatarra. Y luego resulta que Danse es un sintético. Así que hasta sus recuerdos del Yermo pueden ser de fábrica.",
    ]},
    {"id": "c7", "frases": [
        "Capítulo siete. Los supermutantes.",
        "Sacaste el kit G.E.C.K. del Refugio ochenta y siete, de donde salían todos los mutantes de la capital. Pero los mutantes se quedaron.",
        "Shepherd intentó reunir a los que quedaban, hasta que Maxson lo mató. Shepherd solo existe en esa terminal: un villano que no aparece en ningún juego.",
        "Después hubo una gran ofensiva supermutante contra la base principal de la Hermandad. Una mininuke partió el risco donde estaba Ingram. Cayó treinta metros dentro de una servoarmadura, y perdió las dos piernas.",
        "Danse perdió a su mejor amigo, Cutler. Desapareció en una patrulla, y Danse lo encontró convertido en supermutante. Tuvo que rematarlo él mismo.",
        "[deadpan] El Refugio ochenta y siete se cerró. El problema, no.",
    ]},
    {"id": "c8", "frases": [
        "Capítulo ocho. El Enclave.",
        "En Broken Steel la Hermandad arrasa la Base Aérea Adams. En el Yermo Capital, el Enclave no vuelve a aparecer.",
        "Pero en un contenido oficial del Club de Creación de Fallout cuatro, aparece un grupo de remanentes del Enclave en la Commonwealth, buscando una servoarmadura robada.",
        "Su terminal dice que perdieron contacto con las fuerzas principales del Enclave en el Este. Es decir: en dos mil doscientos ochenta y siete todavía habría un Enclave principal en la costa este. Nadie dice dónde.",
        "Y en New Vegas, el robot ED-E viene de Adams. Cruzó más de tres mil kilómetros hasta el Mojave.",
        "[sarcastic] Les quitaste la base, los vertibirds y el presidente. Y el Enclave sigue ahí, como la radiación: no se va, solo se esconde.",
    ]},
    {"id": "c9", "frases": [
        "Capítulo nueve. Megatón y los Hijos de Átomo.",
        "En Fallout tres, Megatón sigue en pie, o la vuelas con la bomba. Ningún juego posterior dice cuál de las dos pasó.",
        "Lo que sí salió de ahí fue la secta. En Far Harbor, los Hijos de Átomo de la isla llegaron desde Megatón a evangelizar, por orden de Cromwell, al que llaman su gran profeta.",
        "Y en el Cráter de Átomo, en el Mar Brillante, el Último Hijo de Átomo dice que sirvió a Cromwell en Megatón.",
        "Detrás del museo de brujería, en Fallout cuatro, hay una nota escondida en una roca hueca. Alguien firmado como E se disculpa con un tal S por no verlo en Megatón, y dice que la historia se repite.",
        "Es la única vez que Fallout cuatro nombra Megatón. Y nadie sabe qué historia se repite.",
        "[deadpan] Una ciudad construida alrededor de una bomba, y lo más peligroso que exportó fue la iglesia.",
    ]},
    {"id": "c10", "frases": [
        "Capítulo diez. El pueblo de los niños, Little Lamplight, y su alcalde, MacCready.",
        "En Fallout tres, MacCready es el alcalde de un pueblo donde solo viven niños, y te recibe de malas en cuanto llegas.",
        "En Fallout cuatro lo contratas en Goodneighbor. Creció. Se fue de Little Lamplight a los dieciséis, y dejó el Yermo porque, con la Hermandad mandando, los mercenarios se quedaron sin trabajo.",
        "En la Commonwealth trabajó con los Artilleros y los dejó. Conoció a Lucy, que murió por un ataque de necrófagos en una estación de metro. Y su hijo, Duncan, está enfermo.",
        "Y en la iglesia Trinity, frente a la utilería de teatro, recuerda que en Little Lamplight intentaron montar una obra de Píramo y Tisbe. Y que no salió nada bien.",
        "[sighs] Era el alcalde más malhablado del Yermo. Ahora es papá, y sigue igual de malhablado.",
    ]},
    {"id": "c11", "frases": [
        "Capítulo once. Moira Brown.",
        "En Megatón te usaba de conejillo de indias para escribir la Guía de supervivencia del Yermo. Su libro tiene varios finales.",
        "New Vegas y Fallout cuatro dejan claro cuál fue el bueno: el libro se publicó, y llegó lejos.",
        "En cuatro años ya estaba en el Mojave. Y en la Commonwealth de dos mil doscientos ochenta y siete hay revistas de la guía con números de defensa, de caza y de cultivo.",
        "Por culpa de un libro, la dueña de la tienda de Megatón casi te mata. Y ese libro llegó más lejos que cualquier ejército del Yermo.",
    ]},
    {"id": "c12", "frases": [
        "Capítulo doce. Three Dog y Galaxy News Radio.",
        "Three Dog seguía al aire al final de Fallout tres, hablando de pelear la buena lucha.",
        "En Fallout cuatro, Travis, el locutor de la radio de Diamond City, dice que un viejo amigo le enseñó que siempre hay que pelear la buena lucha. Es la frase de Three Dog.",
        "Y en un contenido oficial del Club de Creación, la historia se pone fea. En dos mil doscientos ochenta y siete Three Dog ha desaparecido, y la emisora está apagada.",
        "Cuando el grueso de la Hermandad se va en el Prydwen, contratan a la Compañía Talon para tomar la emisora. Es la única misión de Fallout cuatro que te lleva de vuelta a Washington.",
        "[deadpan] Desapareció el mejor locutor del Yermo. Pero tranquilo, que la radio quedó en buenas manos: en las nuestras.",
    ]},
    {"id": "subs", "frases": [
        "[deadpan] Antes de los dos últimos, un parte de radio. De cada cien personas que escuchan esta emisora, tres están suscritas.",
        "Las otras noventa y siete escuchan, se llevan las chapas y se van. Si llegaste hasta aquí, suscribirte es lo único gratis que queda en el Yermo.",
    ]},
    {"id": "c13", "frases": [
        "Capítulo trece. El del Refugio ciento uno.",
        "¿Y tú? El protagonista de Fallout tres sobrevive al coma en Broken Steel. Y a partir de ahí, nada.",
        "En Fallout cuatro nadie lo nombra. En la serie, tampoco. Y la historia oficial de la Hermandad se lo salta.",
        "Lo único que confirman los juegos son sus decisiones: el agua quedó limpia, la Ciudadela quedó en pie, y el libro de Moira se publicó. Del héroe no queda nada.",
        "Bueno, algo sí: en Fallout cuatro hay una ventaja que se llama Lone Wanderer. Y hasta una marca de motos con ese nombre.",
        "[sighs] Salvaste a toda la capital, y lo único que quedó de ti en Boston es una moto.",
    ]},
    {"id": "c14", "frases": [
        "Capítulo catorce. Liberty Prime.",
        "En Fallout tres marcha sobre el Jefferson Memorial. En Broken Steel lo destruye un ataque orbital, y el escriba Rothchild dice que eso los atrasa años.",
        "Tardaron diez. En Fallout cuatro, la procuradora Ingram lo reconstruye sin planos en el aeropuerto de Boston. Ahora se llama Liberty Prime Mark dos, y su misión sigue siendo liberar Anchorage, en Alaska.",
        "Y en la segunda temporada de la serie, los Caballeros de San Fernando consiguen los planos de un Liberty Prime Alfa. Casi idéntico.",
        "[deadpan] Doscientos años después de la guerra, el robot sigue queriendo liberar Alaska. Alguien debería decirle que ya no queda nadie a quién liberar.",
    ]},
    {"id": "epilogo", "frases": [
        "Y el epílogo. Dos mil doscientos noventa y seis, en la serie.",
        "En Fallout tres, Rothchild decía que la Hermandad apenas podía cuidarse sola. Diecinueve años después, la Hermandad está partida en docenas de capítulos rivales.",
        "Y el que manda sobre todos ya no es el de la Costa Oeste. Es el capítulo de la Commonwealth. El que salió de la Ciudadela de Washington.",
        "Sus órdenes llegan en dirigibles de la clase Prydwen. Ya no es un dirigible: es una flota. Y su enviado se apellida Harkness, como el androide de Rivet City, aunque no es el mismo.",
        "Y en la serie, la Elder de Yosemite dice que espera que el Elder Maxson los recuerde mejor en el futuro. Diecinueve años después, hay un Elder Maxson al frente. La serie no dice el nombre de pila.",
        "[deadpan] Así que esa es la respuesta. Del Yermo Capital salió agua, una secta y un niño que acabó mandando en todo el continente. Y del héroe, una moto.",
    ]},
    {"id": "cierre", "frases": [
        "Ahora dime en los comentarios qué quieres ver en el remaster de Fallout tres. Todos los comentarios se leen, y los mejores salen en la próxima transmisión.",
        "Y si te gusta Skyrim, el canal hermano es Crónicas de Tamriel. Misma receta, otro fin del mundo.",
        "[deadpan] Esto fue Radio Yermo. Suscríbete, bebe agua del Potomac mientras siga limpia, y recuerda: en el Yermo, los héroes se olvidan, pero las emisoras siguen sonando.",
    ]},
]

# ------------------------------------------------------------------ filtro de radio (modo B, nucleo/voz_fx.py → mezcla)
VOZ_FX_DEFECTO = "tinte"                     # los datos: narrador cerca del micrófono con un toque de radio
VOZ_FX = {"intro_0": "radio+sintonia", "subs_0": "radio+sintonia", "subs_1": "radio",
          "epilogo_5": "radio", "cierre_2": "radio+sintonia"}
for _e in ESCENAS:                            # el remate de cada capítulo sale por la radio del Yermo
    if _e["id"].startswith("c") and _e["id"][1:].isdigit():
        VOZ_FX[f"{_e['id']}_{len(_e['frases']) - 1}"] = "radio"
