# -*- coding: utf-8 -*-
"""GUION — Kuriox: «10 cosas de tu COCINA y para qué sirven REALMENTE» (11-dic-2026).
Por qué: investigación R45 del 11-dic (canales/formula/kuriox.md § FÓRMULA VIGENTE 11-dic): objeto de casa que el público 45+
tuvo en la mano + «para qué sirve» + respuesta visual en los primeros 30-45 s + cada objeto cierra su revelación, 6-9 min.
Fuera: Brittany Vasseur ×7 y Bright Side ×3,4 con listas de objetos con función escondida (largo). La goma ya no se repite
(útiles escolares dio esas respuestas, §R46). Candidatos (23, 17 pasan el filtro «¿lo sabía el espectador normal?»):
videos/_investigacion/kuriox_cocina_candidatos.md. Estilo PLANO de la goma (nucleo/mg_estuche.py, mano rehecha 11-dic) +
kit de cocina nuevo + clips reales (secuencia_yt). Vocabulario neutro ES/AR/MX: la 1.ª vez se dicen los tres nombres.
Fuentes (la voz NO las cita; van a la descripción):
- Mica del microondas (cubierta de la guía de ondas): GE Appliances contentId=17958 · subzero-wolf.com «Waveguide cover
  replacement» · support.swan-brand.co.uk «What is a waveguide cover».
- Tapón de la licuadora = vaso medidor (2 oz ≈ 60 ml) que se quita con el motor en marcha; con líquidos calientes, quitarlo
  para que salga el vapor: manuales Oster Versa (manualslib 631055 p. 5) y Oster Master Series (manualowl 526701 p. 5).
- Chaira: endereza el filo, no lo crea: Wüsthof «The importance of a sharp knife» · Victorinox «Honing at home» · America's
  Test Kitchen «How to use a honing rod».
- Cajón de verduras: Samsung «Controlling the humidity in your vegetable crisper drawers» · Michigan State University
  Extension «Refrigerator humidity effects on produce quality» (etileno).
- Triángulo con número: ASTM D7611 (código de identificación de resina; triángulo macizo desde 2013) · ASTM Standardization
  News «Modernizing the Resin Identification Code».
- Botón de la tapa del frasco: patentes US2194004 (1940, «Preserving jar cap and indicator») y US4765498 (vacuum-indicating
  closure).
- Agujerito del refrigerador: GE Appliances contentId=19367 (Drain tubes) · Samsung UK (bandeja sobre el compresor).
- Tijeras de cocina: Pampered Chef Foundations Kitchen Shears (pamperedchef.com/shop/1593) · Shun Multi-Purpose Shears.
- Tapón de sobrepresión de la olla exprés: manual Presto 01370 (gopresto.com/uploads/0137005.pdf).
- Termopar (vigilancia de llama): Miele GasStop · patente ES1058228Y «Termopar de seguridad de llama» · norma EN 125.
  NO afirmar que sea obligatorio en todos los quemadores: «en muchas cocinas».
Comentarios (videos de la goma, 5 a 11-dic; ≤ 10 días al 13-dic; ninguno usado antes, `yt repetidos` antes de `voz`):
agradecimientos @elimpostor (RAM y cartuchos), @forkenskummeL (Famicom, discos ATA), @danielillo673 (guerra de gomas),
@migueldossetti5928 (cromados), @RubenSerranoCHEK (trastes de guitarra); críticas con burla @mariogallo3614 (contra su
«¿y ya para qué?»), @FernandoRamirez-sg9ll (ironía amable), @alejandrovega7660 (ironía; en pantalla se tapa su groseria).
@ManuelJordan317 y @jdas8513 se GUARDAN para el tema «tinta borrable».
Voz: Marto (ojGau167OE7nUATM1xDa), como utiles_escolares; eleven_v4_turbo, corchetes sobrios, sin susurros ni excitado.
"""

TITULO = "10 cosas de tu COCINA y para qué sirven REALMENTE"
ARCHIVO = "cocina_oculta"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 100
# Whisper escribe distinto: Curiox, tupper, express, ojalatera, «Daniel y yo» (= Danielillo, oído en la toma)
CER_MAX_POR_FRASE = {"suscripcion_0": 0.02, "triangulo_0": 0.035, "triangulo_2": 0.03, "olla_0": 0.02, "olla_7": 0.04, "cierre_2": 0.02}
VOZ = dict(motor="elevenlabs", voice_id="ojGau167OE7nUATM1xDa", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"))
FONETICA = {}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=7.5,
    transicion="slideleft",
    fundido=0.30,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={"scene-011": (0, 0, 0, 0.215), "scene-080": (0.2, 0.26, 0, 0), "scene-071": (0, 0, 0, 0.11), "scene-047": (0.1, 0.1, 0, 0.18), "scene-041": (0, 0, 0, 0.16), "scene-033": (0, 0, 0, 0.08)},  # 11-dic: marcas de agua RepairClinic y Queen of Clean (OCR)
    yt=dict(sufijo="", min_s=20, max_min=240, alto=1080, evitar_canales=[]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = dict(
    estilo="Playful light documentary underscore for a curious explainer about everyday kitchen objects: pizzicato strings, "
           "marimba, light percussion, warm and homey, instrumental only, no vocals, unobtrusive under narration.",
    escenas={
        "intro": ("curious and bouncy, a little mischievous", 3),
        "microondas": ("electric hum, light tension, then relief", 3),
        "licuadora": ("busy and playful kitchen rhythm", 3),
        "chaira": ("butcher-shop swagger, a bit ironic", 3),
        "verduras": ("fresh and green, gentle", 3),
        "suscripcion": ("bright short sting", 2),
        "triangulo": ("ironic, slightly detective", 3),
        "frasco": ("suspense with a little pop", 3),
        "agujero": ("calm discovery, water drops", 3),
        "tijeras": ("quirky and crunchy", 3),
        "olla": ("steam building, comic pressure", 3),
        "perilla": ("warm, protective, building to a reveal", 4),
        "cierre": ("warm resolution", 2),
    },
)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[curious] Abre tu microondas. En una de las paredes de adentro hay un cuadrito que parece de cartón.",
        "Mucha gente lo arranca pensando que es un protector que venía de la fábrica. [short pause] Y es el error más caro de esta lista.",
        "Hoy abrimos tu cocina: diez cosas que usas todos los días, y para qué sirven de verdad.",
        "Un tapón que en realidad es un vasito medidor. Un palo de afilar que no afila. Un botón que te avisa cuándo no debes comer algo.",
        "[short pause] Y una perilla que aprietas cada mañana sin saber que está vigilando el fuego por ti.",
        "Empecemos por ese cartón.",
    ]},
    {"id": "microondas", "frases": [
        "[thoughtful] No es cartón. Es mica: un mineral que se separa en láminas finitas y que aguanta muy bien el calor.",
        "Y no está de adorno: tapa la boca de un túnel por donde llega la energía del magnetrón, la pieza escondida que calienta tu comida.",
        "Las microondas atraviesan la mica como si nada. Pero la grasa, el vapor y las salpicaduras de la salsa, no: se quedan pegados en el cuadrito.",
        "Si lo arrancas, la suciedad se mete directo al túnel. Y si la placa se llena de grasa o se quema, aparecen chispas dentro del horno.",
        "[deadpan] Por eso los fabricantes son muy claros: no la quites, y no uses el microondas sin ella. Si está rota o quemada, se cambia.",
        "Mario nos preguntó, sobre el video de la goma: ¿y ya para qué?",
        "[amused] Mario: para que no tengas que comprar otro microondas. [short pause] Que eso sí cuesta más que lo que nos paga YouTube.",
    ]},
    {"id": "licuadora", "frases": [
        "Ahora la licuadora, o la batidora de vaso, como le dicen en España. En el centro de la tapa hay un tapón.",
        "La mayoría lo deja ahí para siempre. Y muchos lo pierden en el primer mes.",
        "Pero ese tapón es un vasito medidor. En las licuadoras Oster, por ejemplo, le caben unos sesenta mililitros.",
        "Y está hecho para quitarse con el motor andando: así echas el aceite, el hielo o la leche poco a poco, sin abrir la tapa y sin pintar la cocina.",
        "[thoughtful] Y tiene un segundo trabajo. Cuando licúas algo caliente, el vapor empuja la tapa hacia arriba.",
        "El fabricante pide quitar ese tapón para que el vapor salga por ahí, y no por la tapa entera con la sopa detrás.",
    ]},
    {"id": "chaira", "frases": [
        "En casi todos los juegos de cuchillos viene un palo largo de metal, con mango. La chaira.",
        "Y todos hemos visto al carnicero pasarle el cuchillo a toda velocidad, para afilarlo.",
        "[short pause] Pues la chaira casi no afila.",
        "El filo de un cuchillo, visto con microscopio, es una tira de metal finísima. Con el uso, esa tira se dobla hacia un lado, como el borde de una hoja de papel.",
        "La chaira lo endereza, y por eso el cuchillo parece afilado otra vez.",
        "Pero cuando ese filo ya se gastó, la chaira no puede hacer nada: ahí hace falta una piedra o un afilador de verdad.",
        "Fernando nos avisó que no nos iba a dar like ni a suscribirse, porque derrumbamos lo que aprendió de niño en la primaria.",
        "[amused] Fernando, perdón: hoy te tocó la chaira. [short pause] Si te consuela, el carnicero tampoco lo sabía.",
    ]},
    {"id": "verduras", "frases": [
        "Ahora abre el refrigerador. O la heladera. O la nevera, según dónde vivas.",
        "Abajo están los cajones de las verduras, y muchos tienen una palanquita que nadie mueve desde el día que llegó a casa.",
        "Esa palanquita controla la humedad del cajón.",
        "Cerrada, guarda la humedad: ahí van las hojas verdes, como la lechuga o la espinaca, que se marchitan cuando se secan.",
        "Abierta, deja salir el aire. Y eso sirve para las frutas, como la manzana o la pera, que sueltan un gas llamado etileno.",
        "[thoughtful] Ese gas madura todo lo que tiene al lado. Por eso, si guardas la manzana con la lechuga, la lechuga se pone fea antes de tiempo.",
        "Lo ideal: un cajón cerrado para las hojas, y otro abierto para la fruta.",
    ]},
    {"id": "suscripcion", "frases": [
        "Si ya fuiste a revisar tu refrigerador, suscríbete a Kuriox: aquí abrimos las cosas de todos los días.",
        "Y todavía faltan seis, incluida la perilla que vigila el fuego.",
    ]},
    {"id": "triangulo", "frases": [
        "Voltea cualquier táper de plástico. En el fondo hay un triángulo con un número adentro.",
        "Casi todos creemos que ese triángulo quiere decir reciclable.",
        "[short pause] No. Ese número dice de qué plástico está hecho. El uno es el de las botellas de refresco, el cinco es el de muchos tápers.",
        "Sirve para separarlos en la planta. Pero que tenga triángulo no quiere decir que en tu ciudad alguien lo vaya a reciclar.",
        "[amused] Era tan confuso que en 2013 cambiaron el dibujo: quitaron las flechitas y pusieron un triángulo macizo, para que nadie lo confundiera con reciclaje.",
        "Alejandro nos dijo que nos pusiéramos un parche y contáramos una de piratas.",
        "[deadpan] Alejandro: aquí tienes una. Un dibujo de flechas que se hizo pasar por reciclaje durante décadas. [short pause] Ese sí era pirata.",
    ]},
    {"id": "frasco", "frases": [
        "Ahora un frasco de mermelada o de conservas. En el centro de la tapa hay un círculo un poco hundido.",
        "Hay quien lo aprieta por gusto, para oír el clic.",
        "Ese botón es un indicador de vacío. Cuando el frasco se cierra en la fábrica, adentro queda menos aire que afuera, y eso jala el botón hacia abajo.",
        "Si el sello se rompe, porque alguien ya lo abrió, o porque la comida de adentro empezó a echar gas al echarse a perder, el botón sube.",
        "[thoughtful] Por eso la regla es simple: si un frasco nuevo hace clic antes de que lo abras, no te lo comas.",
    ]},
    {"id": "agujero", "frases": [
        "De vuelta al refrigerador. Asómate al fondo, en la pared de atrás, abajo. ¿Ves un agujerito o una canaleta?",
        "Mucha gente cree que es un defecto. Y hay quien lo tapa para que no se escape el frío.",
        "Es un desagüe. En los refrigeradores que se descongelan solos, la pared de atrás se cubre de gotitas de agua.",
        "Esas gotas bajan por ese agujero, salen por un tubo y caen en una bandeja que está encima del motor, abajo y por fuera.",
        "[amused] Y el calor del motor las evapora. Nadie tiene que vaciar nada: el refrigerador se seca solo.",
        "Pero si ese agujero se tapa, el agua se queda adentro y aparece el charco debajo de los cajones.",
    ]},
    {"id": "tijeras", "frases": [
        "Las tijeras de cocina. Mira entre los mangos: muchas tienen un hueco con dientes, como una boquita.",
        "Casi todos pensamos que es parte del diseño, para que se vean más profesionales.",
        "Es una herramienta extra. Sirve para agarrar la tapa de rosca de un frasco que no abre, para romper nueces, o la cáscara de un marisco.",
        "Y la muesca de las hojas sirve para cortar huesitos de pollo sin que la tijera se resbale.",
        "[short pause] Y muchas tienen otro secreto: si las abres del todo, se separan en dos piezas, para lavarlas bien por dentro.",
        "No todas lo traen. Si las tuyas tienen la boquita, ya sabes para qué es.",
    ]},
    {"id": "olla", "frases": [
        "La olla exprés, u olla a presión. Todos conocemos la válvula de arriba, la que silba y da vueltas.",
        "Pero en la tapa hay otra pieza que casi nadie mira: un taponcito de goma.",
        "Es la segunda salida de emergencia.",
        "Si cocinas frijoles, lentejas o pasta, hacen espuma, y esa espuma puede tapar la válvula principal.",
        "[thoughtful] Entonces la presión sigue subiendo, sin salida. Y antes de que pase algo peor, empuja ese taponcito hacia fuera, y el vapor escapa por ahí.",
        "Por eso el fabricante pide cambiarlo junto con la goma de la tapa, y nunca quitarlo.",
        "Danielillo nos contó que en su escuela el uso más destacado de las gomas era la guerra de gomas, tirándoselas a la cabeza a los compañeros.",
        "[amused] Danielillo: el taponcito de la olla es lo mismo, pero con frijoles detrás. Mejor que salga él a que salga la tapa.",
    ]},
    {"id": "perilla", "frases": [
        "Y dejamos el mejor para el final. La estufa de gas, o la cocina, o la hornalla.",
        "Prendes el quemador y, en muchas cocinas, tienes que mantener la perilla apretada unos segundos. Si la sueltas antes, la llama se apaga.",
        "Casi todos pensamos que es porque la cocina es vieja, o para que agarre la chispa.",
        "Mira junto a la llama: hay dos piezas. Una blanca, de cerámica, que hace la chispa. Y una varilla de metal. Esa varilla es un termopar.",
        "Cuando la llama la calienta, el termopar produce una corriente eléctrica chiquitita, y esa corriente mantiene abierta la válvula del gas.",
        "Por eso tienes que esperar unos segundos: es lo que tarda en calentarse.",
        "[thoughtful] Y aquí está lo importante. Si la leche hierve y se derrama, o una corriente de aire apaga la llama, la varilla se enfría.",
        "La corriente se corta, la válvula se cierra, [short pause] y el gas deja de salir solo. Sin que tú estés ahí.",
        "Y hablando de corrientes chiquitas: El Impostor nos contó que el lado azul de la goma limpia los contactos de los cartuchos y de la memoria RAM: les quita el óxido y la corriente vuelve a pasar.",
        "Y Forkenskummel lo confirma: así limpiaba sus cartuchos de Famicom y de Super Nintendo. [amused] La goma azul ya tiene más trabajos que nosotros.",
    ]},
    {"id": "cierre", "frases": [
        "Así que la próxima vez que entres a tu cocina, mírala bien: un cartón que es mineral, un palo que no afila, un triángulo que no recicla y una perilla que vigila el fuego.",
        "Y para terminar en la cocina: Miguel nos escribió que la goma azul sirve para pulir cromados, como la llave del fregadero. Y Rubén la usa para pulir los trastes de su guitarra.",
        "[amused] Entre los dos, la goma que no borraba tinta terminó de hojalatera y de músico.",
        "Todos los comentarios se leen, y muchos terminan dentro del video, como hoy. Así que cuéntanos: ¿cuál de estas diez usabas mal?",
        "Y si quieres más cosas de todos los días abiertas por dentro, suscríbete a Kuriox. [short pause] Nos vemos en el siguiente.",
    ]},
]
