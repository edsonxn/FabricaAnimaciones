# -*- coding: utf-8 -*-
"""GUION — Kuriox: «12 útiles ESCOLARES y el secreto que NADIE te explicó» (8-dic-2026).
Por qué: la goma azul (BXen_8Px3-4) EXPLOTÓ 5 meses después por Inicio (95,5 %, CTR 7 %, público 45+, TV 31 %, ES/AR/MX):
canales/formula/kuriox.md § FÓRMULA VIGENTE (8-dic). Este video es la secuela del estuche entero, ~15 min, estilo PLANO de la
goma (fondo amarillo, hoja blanca, mano de caricatura, letreros rojos con contorno negro, «¡NO…!» gigante) por código, MEZCLADO
con clips reales (fábricas, máquina de escribir, anuncio de Liquid Paper, Monkees, clip de Sandvika…; R48).
Cada punto: mito → verdad con dibujo → remate; la respuesta llega pronto; lo mejor (el clip noruego) al final.
Vocabulario neutro para ES/AR/MX («goma», «bolígrafo», «tiza o gis»).
Fuentes (la voz NO las cita; van a la descripción):
- Lápiz/grafito: en.wikipedia.org/wiki/Pencil · en.wikipedia.org/wiki/Borrowdale_graphite · eprints.lancs.ac.uk/id/eprint/170025
  (moldes de balas de cañón) · Scheele 1779 carbono · Werner 1789 «grafito».
- Goma de máquina de escribir con cepillo: patentes US2386948 (1945) y US2130963.
- Pan → caucho: en.wikipedia.org/wiki/Eraser (Priestley 15-abr-1770; Nairne; «se cuenta» lo del pan; Goodyear 1839).
- Borratintas: en.wikipedia.org/wiki/Ink_eraser (sulfito, colorante triarilmetano de la tinta azul real).
- BIC: ISO 11540 (tapas con paso de aire) · kit de prensa BIC Cristal 75 años (agujero del cuerpo = presión).
- Lápiz amarillo: Koh-i-Noor Hardtmuth 1890 (algunas fuentes 1889); el porqué del amarillo NO está comprobado.
- Tiza/gis: en.wikipedia.org/wiki/Chalk (la de pizarrón suele ser yeso) · dle.rae.es/gis («Del lat. gypsum 'yeso'»).
- Pizarrón verde: mentalfloss.com/article/504699 (esmalte de porcelana sobre acero, años 30; auge en los 60; menos reflejo).
- Pupitre con tintero: patente US459438A; plumilla; bolígrafo popular en los 40-50.
- Crayola: crayola.com FAQ (Alice Binney, craie + oleaginous, 1903).
- Liquid Paper: en.wikipedia.org/wiki/Bette_Nesmith_Graham · uspto.gov «Perseverance, thy name is Bette» (cocina y cochera,
  Mistake Out 1956, Liquid Paper 1958, Gillette 1979 por 47,5 M USD; su hijo Michael Nesmith, The Monkees).
- Clip: en.wikipedia.org/wiki/Johan_Vaaler (patentes 1901, diseño inferior; Gem británico sin patente; clips en la solapa en la
  Noruega ocupada; clip gigante de Sandvika 1989 = tipo Gem).
Comentarios (todos del video de la goma, 2 a 8-dic, ≤ 10 días; ninguno usado antes): agradecimientos @ninguno1756 (pedido),
@miguelito-l5b, @FranciscoDacostaRosano, @ragveliz, @feth7747, @diegonarvaez7487, @EspejuelosRotos, @electricbassist8009;
críticas con burla @drakonolus7922 (ironía ligera), @heromir_73 (ligera), @teresakippes1262 (ironía), @KBni_in (ácida).
Voz: Marto (ojGau167OE7nUATM1xDa), la del reel de publicidad de Click N Business (pedido del usuario 8-dic; Zabra PROHIBIDA en todos los proyectos; la de Kuriox quedó en voz_kuriox_respaldo), eleven_v4_turbo, corchetes sobrios, sin susurros ni excitado.
"""

TITULO = "12 útiles ESCOLARES y el secreto que NADIE te explicó"
ARCHIVO = "utiles_escolares"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 100
VOZ = dict(motor="elevenlabs", voice_id="ojGau167OE7nUATM1xDa", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"))
FONETICA = {}
# 8-dic: nombres propios que Whisper escribe distinto (Binney→Vinnie, Bette→Beth, Koh-i-Noor→coinor) y etiquetas de actuación; revisado con _revisar_voz
CER_MAX_POR_FRASE = {'pan_9': 0.016, 'borratintas_6': 0.015, 'borratintas_7': 0.033, 'borratintas_9': 0.015, 'amarillo_1': 0.027, 'crayola_1': 0.04, 'crayola_2': 0.034, 'corrector_1': 0.016, 'corrector_2': 0.038, 'clip_1': 0.016, 'clip_8': 0.058, 'clip_9': 0.042, 'clip_10': 0.052}
GAP_MAX_POR_FRASE = {'borratintas_6': 0.59, 'borratintas_9': 1.23, 'crayola_1': 0.55, 'corrector_2': 0.54, 'clip_8': 0.69, 'clip_10': 0.88}
TAIL_MAX_POR_FRASE = {'pan_9': 0.44, 'amarillo_1': 0.58, 'crayola_1': 0.42, 'crayola_2': 0.54, 'corrector_1': 0.49, 'corrector_2': 0.49, 'clip_8': 1.01, 'clip_9': 0.61}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=7.5,
    transicion="slideleft",
    fundido=0.30,
    ambiente=0.0,
    ambiente_por={},
    # 8-dic: texto ajeno que se ve (OCR texto_clips): subtítulos 086, marcas de agua 093/094/115, marco Prelinger 095
    recorte_por={"scene-086": (0, 0, 0, 0.15), "scene-093": (0, 0.11, 0, 0), "scene-094": (0, 0, 0, 0.095),
                 "scene-115": (0, 0, 0, 0.155), "scene-095": (0.19, 0.055, 0.19, 0.115),
                 "scene-103": (0.125, 0, 0.125, 0)},
    yt=dict(sufijo="", min_s=60, max_min=240, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(
    estilo="Playful light documentary underscore for a curious explainer about school supplies: pizzicato strings, "
           "marimba, light claps, whistling-free, warm and nostalgic, instrumental only, no vocals, unobtrusive under narration.",
    escenas={
        "intro": ("curious and bouncy, a little mischievous", 3),
        "lapiz": ("nostalgic classroom curiosity", 3),
        "goma_redonda": ("retro office, gentle typewriter rhythm", 3),
        "pan": ("old-world eighteenth-century charm, harpsichord touches", 3),
        "borratintas": ("light chemistry-lab sparkle", 3),
        "bic": ("clean and thoughtful", 3),
        "amarillo": ("elegant European, a little grand", 3),
        "gis": ("dusty classroom, calm wonder", 3),
        "pizarron": ("calm, a bit ironic", 3),
        "crayola": ("colorful and childlike", 3),
        "pupitre": ("old-school mischief", 3),
        "corrector": ("1950s office swing, upbeat", 4),
        "clip": ("Nordic, warm and dignified, building to a reveal", 4),
        "cierre": ("warm resolution", 2),
    },
)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[curious] La goma de dos colores. Toda la vida pensaste que la parte azul borraba tinta.",
        "Y hace unos días, miles de ustedes descubrieron con nosotros que no: lijaba el papel. [short pause] Y en los comentarios llovieron confesiones de hojas rotas.",
        "Así que hoy vamos por el estuche entero: doce útiles escolares que tuviste en las manos durante años, y que esconden algo que casi nadie te explicó.",
        "Un lápiz que nunca tuvo plomo. Un agujero en tu bolígrafo que existe para salvarte la vida. La mamá de una estrella de rock que se hizo millonaria con pintura blanca.",
        "[short pause] Y un monumento gigante a un inventor que no inventó lo que dice el monumento.",
        "Empecemos por el más famoso de todos.",
    ]},
    {"id": "lapiz", "frases": [
        "[thoughtful] Mina de plomo. Así le decimos todavía, y así nos lo decían en la escuela: no muerdas el lápiz, que tiene plomo.",
        "Pues un lápiz nunca ha tenido plomo por dentro. Ni uno solo.",
        "A mediados del siglo dieciséis, en Borrowdale, al norte de Inglaterra, apareció un mineral negro, brillante y tan puro que se podía cortar en barritas y escribir con ellas.",
        "Lo vieron gris y que manchaba, y lo bautizaron como lo que parecía: plomo negro.",
        "Era tan valioso que se usaba para los moldes de las balas de cañón, y la mina terminó vigilada por guardias.",
        "Tuvieron que pasar más de doscientos años para que un químico, en 1779, demostrara que esa cosa no era plomo. [short pause] Era carbono.",
        "Diez años después le pusieron el nombre que tiene hoy: grafito, de una palabra griega que significa escribir.",
        "[amused] O sea: es primo del diamante, no del plomo. Lo único que en algunos lápices viejos sí llevaba plomo era la pintura de afuera. Por dentro, siempre fue grafito con arcilla.",
        "Así que quien te diga mina de plomo te está hablando desde el siglo dieciséis.",
    ]},
    {"id": "goma_redonda", "frases": [
        "Y hablando de borrar: Ninguno, así firma, nos pregunta por aquella goma redonda, como una rueda, con un remache de metal en el centro. Dice que nunca supo si se usaba con algún aparato.",
        "Pues tu intuición era buena: sí había un aparato. [short pause] La máquina de escribir.",
        "Esa rueda era una goma para máquina de escribir. Era dura y algo abrasiva, porque tenía que quitar la tinta de la cinta, no el lápiz.",
        "Su forma de disco tenía un truco: el filo delgado te dejaba borrar una sola letra sin tocar las de al lado.",
        "Y muchas traían en un extremo un cepillito. ¿Para qué? Para barrer las migajas de goma antes de que cayeran dentro de la máquina, entre las palancas de las letras.",
        "[amused] Así que no estabas loco: era una herramienta de oficina que terminó en tu estuche. Ninguno, una pregunta tan buena merece un nombre más grande.",
    ]},
    {"id": "pan", "frases": [
        "[curious] Ahora, ¿con qué borraba la gente antes de que existiera la goma? [short pause] Con pan.",
        "Migajón apretado entre los dedos y frotado sobre el papel. Durante siglos, así se borraba el grafito.",
        "Miguelito nos escribió: quién no habrá borrado con miga de pan cuando se acababa la goma. [short pause] Miguelito, usabas tecnología del siglo dieciocho. Y funcionaba.",
        "Y a Francisco su mamá le enseñó a difuminar dibujos con migajón. Francisco, tu mamá sabía de arte: así lo hacían los dibujantes desde hace siglos.",
        "El cambio llegó en 1770. Un científico inglés, Joseph Priestley, notó que un material que llegaba de América, la goma elástica, quitaba las marcas de lápiz frotándolas.",
        "Por eso en inglés a la goma de borrar le dicen rubber: literalmente, la que frota.",
        "Un fabricante de Londres empezó a venderla en cubitos, y se cuenta que descubrió el truco por accidente: agarró un trozo de caucho creyendo que era su pan.",
        "[sighs] Pero el caucho natural, con calor, se ponía pegajoso, y con frío, duro como piedra.",
        "La solución llegó en 1839, cuando Charles Goodyear descubrió que, cocinado con azufre, el caucho se volvía estable. [short pause] Sí, el apellido de las llantas, aunque esa empresa ni siquiera era suya.",
        "Y Drakonolus no está de acuerdo: dice que la parte azul borra el lápiz mejor que la roja.",
        "[deadpan] Y tiene razón. Borrar con la parte azul funciona igual que quitar una mancha de la mesa con una lija: la mancha sí se va. [short pause] La mesa también.",
    ]},
    {"id": "suscripcion", "frases": [
        "Si estos datos te están gustando, suscríbete a Kuriox: aquí abrimos las cosas de todos los días para ver qué tienen dentro.",
        "Y ahora sí, el borrador que borraba tinta de verdad. [short pause] Más o menos.",
    ]},
    {"id": "borratintas", "frases": [
        "[curious] Tal vez lo tuviste: una pluma con dos puntas. Una blanca, y otra que escribía.",
        "Pasabas la punta blanca sobre la tinta azul de la pluma fuente, y la palabra desaparecía como por arte de magia.",
        "Lo que había dentro era química. Esa punta llevaba sulfito de sodio, que reacciona con el colorante de la tinta azul.",
        "Ese colorante solo se ve azul mientras su molécula está entera. El sulfito le cambia la forma y se vuelve transparente. [amused] O sea: la tinta no se borraba. [short pause] Seguía ahí, invisible.",
        "Y la otra punta escribía con una tinta que el borrador ya no podía atacar: con esa corregías encima.",
        "Y con la tinta aceitosa de un bolígrafo, al borrador le daba igual.",
        "Ragveliz nos escribió: me siento estafado por mis padres, cuántas hojas rompí con esa goma azul.",
        "[amused] Ragveliz, tu caso es sólido: te regañaban por usar mal algo que nadie te explicó.",
        "Feth se enteró a los cincuenta y tres años, y lo explica: en aquellos tiempos te tomabas una foto y pasaban meses para verla. [short pause] Con ese ritmo, lo de la goma llegó puntual.",
        "Y Heromir terminó el video sin saber para qué sirve la parte azul. Heromir, en una línea: para tinta, raspando la capa de arriba del papel. [short pause] Las hojas rotas de los comentarios son las pruebas.",
    ]},
    {"id": "bic", "frases": [
        "[thoughtful] Ahora toma un bolígrafo de plástico transparente, de los de toda la vida. Tiene dos agujeros que casi nadie mira.",
        "El primero está en la tapa. [short pause] Y no es para que se seque la tinta.",
        "Es por seguridad. Si un niño se traga la tapa y se le atora en la garganta, ese agujero deja pasar el aire mientras llega la ayuda.",
        "Hay hasta una norma internacional que lo pide.",
        "El segundo está en el cuerpo: un agujerito diminuto a un lado. Ese sirve para que la presión del aire dentro y fuera sea la misma.",
        "Sin él, la tinta no bajaría pareja, y con un cambio de presión, por ejemplo en un avión, podría salirse.",
        "[amused] Así que, cuando mordías la tapa en clase, estabas mordiendo un dispositivo de seguridad. [short pause] Por si alguien te pregunta qué hiciste hoy.",
    ]},
    {"id": "amarillo", "frases": [
        "[curious] Volvamos al lápiz, porque tiene otro secreto. ¿Por qué casi todos son amarillos?",
        "En 1890, una fábrica europea, Koh-i-Noor, lanzó un lápiz de lujo, hecho con su mejor grafito. Y para que destacara, lo pintó de amarillo.",
        "El nombre lo tomaron de un diamante famoso. El color, [short pause] nadie sabe con certeza por qué.",
        "Unos dicen que era el amarillo de la bandera imperial de Austria, donde estaba la fábrica. Otros, que recordaba a China, de donde se decía que venía el mejor grafito. Ninguna de las dos está comprobada.",
        "Lo que sí pasó es que fue un éxito, y las demás fábricas lo copiaron: amarillo era decir mi lápiz es de los buenos.",
        "[amused] Así que tu lápiz amarillo de la tienda de la esquina va disfrazado de lujo desde hace más de un siglo.",
    ]},
    {"id": "gis", "frases": [
        "[thoughtful] Ahora pasa al pizarrón. Ese palito blanco que en unos países se llama tiza y en México, gis.",
        "La tiza de verdad es una roca. Está hecha de esqueletos microscópicos de algas marinas que se acumularon en el fondo del mar durante millones de años. Los acantilados blancos de Dover, en Inglaterra, son eso: tiza.",
        "Pero el palito de tu salón, muchas veces, no es tiza. [short pause] Es yeso. El mismo mineral de las paredes de tablaroca.",
        "[amused] Y lo más curioso: en México lo dijimos siempre sin darnos cuenta. La palabra gis viene del latín gypsum. [short pause] Que significa yeso.",
        "O sea, mientras medio mundo le dice tiza a algo que muchas veces es yeso, los mexicanos le dicen yeso. Y le atinan.",
    ]},
    {"id": "pizarron", "frases": [
        "Y el pizarrón también tiene su trampa. Se llama pizarra porque los primeros eran de pizarra de verdad, una roca negra que se parte en láminas.",
        "En inglés le dicen blackboard: tablero negro. [short pause] Pero, ¿de qué color era el de tu salón?",
        "Verde. Desde los años treinta empezaron a fabricarse pizarrones de acero cubierto de esmalte de porcelana, y el verde se puso de moda en los sesenta.",
        "¿Por qué verde? Porque refleja menos la luz, cansa menos la vista que el negro brillante, y el gis se lee igual de bien.",
        "Y aquí entra Teresa, que nos preguntó: ¿quién necesita que le digan lo que está a la vista y sucede siempre?",
        "[deadpan] Teresa, lo que está a la vista es un tablero negro que es verde, de una roca que ya no lleva, donde se escribe con tiza que es yeso. [short pause] Todo a la vista. Nadie lo vio.",
    ]},
    {"id": "crayola", "frases": [
        "[curious] Ahora abre la caja de colores. Si tuviste Crayola, tuviste un nombre en francés sin saberlo.",
        "En 1903, una empresa de Nueva York, Binney y Smith, sacó su primera caja de crayones de cera. Y el nombre lo inventó Alice Binney, la esposa de uno de los dueños, que había sido maestra.",
        "Juntó dos palabras francesas: craie, que es tiza, y ola, de oleaginosa: aceitosa.",
        "[amused] Crayola significa, literalmente, tiza aceitosa. [short pause] Y ni siquiera es tiza: es cera de parafina con pigmento.",
        "Diego recuerda unas gomas con olor tan rico que daban ganas de masticarlas, y que en su salón muchas tenían mordidas.",
        "Diego, tu salón no era el único: si una goma huele a fresa, la mitad de los niños del mundo la va a morder. [short pause] Es casi una ley de la física.",
    ]},
    {"id": "pupitre", "frases": [
        "[thoughtful] Si te tocó un pupitre de madera viejo, tal vez tenía un agujero redondo en la esquina de arriba. [short pause] Y no era para el vaso.",
        "Era para el tintero. Antes del bolígrafo se escribía con plumilla, una punta de metal que había que mojar en tinta cada pocas palabras.",
        "Por eso los pupitres de finales del siglo diecinueve venían con su agujero de fábrica, y un tintero de vidrio encajado ahí.",
        "Con el bolígrafo, en los años cuarenta y cincuenta, los tinteros desaparecieron. Los pupitres viejos se quedaron con su agujero vacío.",
        "[amused] Y de ahí la broma de las películas viejas: mojar en el tintero la trenza de la niña de adelante.",
        "Hablando de armas escolares: EspejuelosRotos dice que la parte azul de la goma era para destrozar la hoja del examen, como protesta. Y Electricbassist asegura que con ella Superman se hacía la manicura.",
        "[amused] Los dos tienen más sentido que el instructivo original.",
    ]},
    {"id": "corrector", "frases": [
        "[curious] Y llegamos al corrector líquido. Ese frasquito blanco con su pincel. [short pause] Lo inventó una secretaria.",
        "Bette Nesmith Graham trabajaba en un banco de Dallas en los años cincuenta. Las máquinas eléctricas hacían letras tan nítidas que borrar dejaba la hoja hecha un desastre.",
        "Bette también pintaba. Y pensó: los pintores no borran. Pintan encima.",
        "Así que puso pintura blanca a base de agua en un frasquito, llevó un pincel a la oficina, y empezó a tapar sus errores a escondidas.",
        "Las otras secretarias le pidieron frasquitos, y lo empezó a mezclar en su cocina y a embotellar en la cochera. En 1956 lo vendía como Mistake Out: quita errores. Dos años después, Liquid Paper.",
        "En 1979 le vendió la empresa a Gillette por cuarenta y siete millones y medio de dólares.",
        "[amused] Y el dato final: su hijo se llamaba Michael Nesmith. [short pause] Guitarrista de The Monkees, una de las bandas de moda de los sesenta. El hijo se hizo famoso cantando, y la mamá se hizo millonaria tapando errores.",
    ]},
    {"id": "clip", "frases": [
        "[thoughtful] Y dejamos el mejor para el final. El clip. El de alambre doblado dos veces.",
        "Si buscas quién lo inventó, en muchos lugares te dirán lo mismo: un noruego, Johan Vaaler.",
        "Y Noruega le hizo un monumento. En 1989, en Sandvika, cerca de Oslo, levantaron un clip gigante de casi siete metros en su honor.",
        "[short pause] Solo hay un problema.",
        "Vaaler sí patentó un sujetapapeles en 1901, pero era otro diseño, sin el doble óvalo. Sujetaba peor, y casi nadie lo fabricó.",
        "El clip que tú conoces se llamaba Gem, ya se fabricaba en Gran Bretaña y nunca se patentó. Nadie sabe bien quién lo inventó.",
        "¿Y de dónde salió el mito? En la Segunda Guerra Mundial, con Noruega ocupada por los nazis, los noruegos empezaron a llevar un clip en la solapa. Era una forma silenciosa de decir: estamos unidos.",
        "Era una protesta que te podía meter en problemas. Y con los años, ese símbolo querido se volvió orgullo nacional: el clip era noruego.",
        "[amused] Y aquí viene lo mejor. Ese clip gigante de Sandvika, el monumento al inventor noruego, [short pause] tiene la forma del clip Gem. El que él no inventó.",
        "KBni nos reclamó los títulos de te han mentido, y preguntó si creemos que fue un complot de todos los humanos para engañarlo.",
        "[deadpan] KBni: de todos los humanos, no. [short pause] De un país entero, con monumento de siete metros incluido, ya ves que sí.",
    ]},
    {"id": "cierre", "frases": [
        "Así que la próxima vez que abras un estuche, míralo bien: un lápiz sin plomo, una goma que antes era pan, un bolígrafo con agujeros salvavidas, un gis de yeso y un clip con el monumento equivocado.",
        "Todos los comentarios se leen, y muchos de ustedes terminan dentro del video, como hoy. Así que cuéntanos: ¿cuál de estos útiles usaste mal toda tu vida?",
        "Y si quieres más cosas de todos los días abiertas por dentro, suscríbete a Kuriox. [short pause] Nos vemos en el siguiente.",
    ]},
]
