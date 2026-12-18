# -*- coding: utf-8 -*-
"""El BORRATINTAS nunca borró tu tinta — largo HORIZONTAL de Kuriox (~4,5 min), ACUARELA PINTADA A MANO POR CÓDIGO
(la del cachalote) con la vara de calidad §R75 (mano = MITÓN + pulgar, piezas de videos/chile_dentro/).

Por qué (métricas 14-dic): la goma azul (BXen_8Px3-4, 4:06, UN objeto escolar + «te mintieron») = 228 k vistas, 56 % visto;
la lista de útiles (15 min) = 14 %. → UN objeto nostálgico, corto, respuesta antes del segundo 45.

Datos (investigacion.md, 15-dic, cada uno con su fuente; la voz no cita fuentes §R22):
  - Tinta azul de pluma escolar = colorante TRIARILMETANO (azul de metilo / Acid Blue 93). El sulfito/bisulfito (o el OH⁻) se
    pega al CARBONO CENTRAL → la molécula deja de ser plana → ya no absorbe luz visible = forma incolora (chemie.de; de.wikipedia
    Tintenlöscher). Hoja de seguridad Pelikan (2018): hidróxido de sodio 0,5-2 % + ditionito de sodio 1-2,5 %, pH 9-10.
  - No borra la azul-negra de hierro ni la negra (pelikan-collectibles 4001).
  - Punta que reescribe: el residuo sigue en el papel; una tinta borrable encima también se borraría → la otra punta es un
    rotulador de tinta que el borrador no ataca (en.wikipedia Ink eradicator; US7452146B2). Pelikan EP0032653 (1980): tinta con
    0,1-10 % de ácido débil que neutraliza el álcali y deja volver a escribir con la misma tinta.
  - «Tintentod» anunciado el 18-oct-1876; en 1906 lo usaban escolares; Pelikan, estuche de dos frascos hacia 1930.
  - 1972: «Tinten-Killer» = KREUZER (Bonn), patente DE2216951; Pelikan respondió: Tintentiger (1972) → Tintenblitz (1974) →
    Super-Pirat (1977), el más vendido de Alemania (pelikanpens.co.uk).
  - Pelikan US5006171 (1988): 2-50 % de AZÚCAR (sorbitol, xilitol, sacarosa) porque el sulfito se oxida con el aire y el
    borratintas se echaba a perder.
  - Cheques: patente US1296858 (1918-19) de «safety writing ink», tinta de seguridad contra los quitatintas.
  - La tinta NO se destruye: vuelve con calor, con vapores de ácido y con los años, tenue, en cuadernos viejos (de.wikipedia,
    chemie.de).
  - Saliva/agua: la azul es «lavable»; la saliva la corre, no la decolora (probable → «lo más probable»).
  - Pelikan en Argentina desde 1933, filiales en España y México.
  - «video» sin tilde = forma usada y correcta en América; «vídeo» en España (RAE, Diccionario panhispánico de dudas).

COMENTARIOS (§R18, §R46, §R50, §R74; todos de BXen_8Px3-4, ≤ 10 días al 18-dic; ninguno usado antes — `yt repetidos`):
  agradecimientos (5):
    @jdas8513               UgwXT-md8R-DCWrAhwN4AaABAg  8-dic  tinta especial que se borra con su borrador (lo guardó cocina_oculta para ESTE tema)
    @vickyticona3950        UgxPB6jDZd4Z2SRjfTh4AaABAg  14-dic agua en la punta, la maestra arrancó la hoja
    @rollins800             UgxlMJpcWRHd4UIVBZN4AaABAg  13-dic delineante: tinta china, hoja de afeitar y la goma
    @fernandovaldivia9745   UgxkqBkiNDhVgzzH9MZ4AaABAg  16-dic «si te equivocabas muchas veces… aprendías más»
    @lisanarea              Ugzl5bGo9E9yZyL73Et4AaABAg  14-dic «Y yo a los 63!!!»
  críticas con burla (3):
    @el_vaiper              UgwcC4ukwwyu1wm2-lN4AaABAg  9-dic  «Te voy a dar la respuesta… pero antes… No gracias»
    @JulesAcoustics         Ugwn2adctQ7suK0SXQx4AaABAg  13-dic «se escribe y se pronuncia vídeo, con tilde»
    @joseluisjorge5382      UgwwlhWmsNYTVdDgXGF4AaABAg  15-dic «perder 5 min… algo de conocimiento general»
  corrección amable: @irenegarcia4373 UgykNjGliijCN0WRKvl4AaABAg 12-dic «con tantita saliva rápido lo borra»
  NO: @ManuelJordan317 (7-dic = 11 días, §R18 ≤ 10).
"""

TITULO = "El BORRATINTAS nunca borró tu tinta: la verdad"
ARCHIVO = "borratintas"
ESTILO_VISUAL = "documental"      # escenas que dibujan el cuadro entero (kit acuarela.py; docs/estilo_acuarela_pincel.md)
DURACION = None
BPM = 88
GAP = 0.3
FPS = 24                          # la tinta «hierve» a 12 fps (en dos)
# Voz del canal desde el 8-dic (Marto). Corchetes suaves: nunca susurros ni excitado.
VOZ = dict(motor="elevenlabs", voice_id="ojGau167OE7nUATM1xDa", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"))
FONETICA = {"jdas": "jota das"}   # 18-dic: «jdas» salió «Jotas»; lo demás, texto tal cual (docs/voz.md, 12-nov)
# Whisper escribe «al Viper», «dicionito», «Kreutzer/Pelican», «Rawlings», «borratinta»: el audio está bien (CER < 4 %)
CER_MAX_POR_FRASE = {"gancho_3": 0.03, "quimica_2": 0.03, "historia_3": 0.04, "historia_5": 0.03, "mitos_4": 0.04,
                     "puntas_4": 0.05}
ALIAS_QA = {"curie": "kuri", "kurri": "kuri", "curi": "kuri", "vaipe": "vaiper", "viper": "vaiper", "jotadas": "jdas"}
MEZCLA = dict(musica=-22.0, sfx=-24.0, fx=-9.0)
SUBTITULOS = False
MUSICA = {}
TRANSICIONES = [("continua", 0.3)] * 6    # plano secuencia: los cambios los dibuja escenas.py

LYRIA = dict(
    estilo="Nostalgic hand-made watercolour storybook score: felt piano, celesta, music box, light pizzicato strings, a little "
           "school-bell glockenspiel and a playful bassoon; curious, cheeky and warm. Sparse, low in the mix for a narrator.",
    escenas={
        "gancho": ("Nostalgic school-desk music-box motif, a cheeky 'magic trick' sting, then a curious mystery.", 3),
        "quimica": ("Curious lab wonder: plucky pizzicato, glassy celesta, a soft 'fold' motif.", 4),
        "puntas": ("Playful back-and-forth, two-voice comic dialogue between bassoon and clarinet.", 3),
        "historia": ("Old-time European comic march, 1900s gramophone flavour, then a 1970s groovy bounce.", 5),
        "mitos": ("Mysterious and a bit spooky-comic: hidden ink coming back, warm reveal.", 5),
        "cierre": ("Warm nostalgic recap ending on a tender playful final chord.", 3),
    },
    tramos=[(["gancho", "quimica", "puntas"], "Begin softly. Clear changes of mood at each section boundary."),
            (["historia", "mitos", "cierre"], "Continue the same instrumentation. End on a short playful final chord.")],
)

ESCENAS = [
    {"id": "gancho", "pre": 0.4, "frases": [
        "Si fuiste a la escuela antes del dos mil, seguro tuviste uno: [short pause] el borratintas.",
        "Te equivocabas con la pluma, pasabas la punta blanca... y la tinta azul desaparecía. Como magia.",
        "Pues te tengo una noticia: [short pause] nunca borró nada. Tu tinta sigue ahí, en tus cuadernos viejos. Solo se volvió invisible.",
        "Y como a el vaiper no le gusta que le den vueltas, aquí va la respuesta primero.",
        "El borratintas no quita la tinta: le cambia la forma a sus moléculas, y una molécula con otra forma ya no tiene color.",
    ]},
    {"id": "quimica", "frases": [
        "Mira de cerca. La tinta azul de las plumas escolares está hecha de un colorante con una molécula muy plana, como una hélice de tres aspas.",
        "Esa forma plana es la que se come los colores de la luz que le llega, menos el azul. Por eso la ves azul.",
        "El borratintas lleva sosa y un compuesto de azufre, el ditionito, en un líquido muy alcalino.",
        "Un pedacito de ese azufre se pega justo en el centro de la molécula... y la dobla. Deja de ser plana, como un paraguas que se cierra.",
        "Y una molécula doblada ya no se come la luz: la deja pasar entera. [short pause] Ya no tiene color. Pero sigue ahí, pegada al papel.",
        "Por eso solo funcionaba con la tinta azul de pluma. Con la azul negra, la de hierro, o con la tinta negra, podías tallar toda la tarde.",
    ]},
    {"id": "puntas", "frases": [
        "Ahora, ¿por qué tenía otra punta para escribir? [short pause] Porque la química se quedaba en el papel.",
        "Si escribías encima con la misma pluma, la tinta nueva también se apagaba. Así que la otra punta traía una tinta que el borrador no puede apagar.",
        "Por eso lo que corregías ya no se podía volver a borrar. Tenías una sola oportunidad.",
        "Fernando Valdivia lo resumió perfecto: si te equivocabas muchas veces, pues aprendías más. Gracias, Fernando: con este plumón, equivocarse dos veces en el mismo lugar era imposible.",
        "Y jdas, que pidió este tema, recordaba tintas especiales que solo se iban con su propio borrador. Gracias, jdas: aquí está el que sí se metía con la tinta de verdad.",
    ]},
    {"id": "historia", "frases": [
        "Y es más viejo que tus abuelos. En mil ochocientos setenta y seis ya se anunciaba en Alemania un quitatintas llamado Tintentod. [short pause] La muerte de la tinta.",
        "En mil novecientos seis ya lo usaban los escolares, y hacia mil novecientos treinta Pelikan lo vendía en un estuche de dos frasquitos.",
        "Y ya en mil novecientos dieciocho se patentaba una tinta de seguridad para cheques, hecha justo para que ningún quitatintas la pudiera borrar.",
        "El plumón llegó en mil novecientos setenta y dos, y no fue de Pelikan: fue de Kreuzer, con su Tinten-Killer, el asesino de tinta.",
        "Pelikan contestó con el Tintentiger, luego el Tintenblitz y, en mil novecientos setenta y siete, el Super-Pirat, el más vendido de Alemania.",
        "Y si alguna vez tu borratintas se secó y ya no borraba, no era tu culpa: el azufre se echa a perder con el aire. Por eso, a finales de los ochenta, Pelikan patentó una fórmula con azúcar.",
    ]},
    {"id": "mitos", "frases": [
        "Ahora, lo que nadie te dijo: la tinta puede regresar.",
        "Como la molécula sigue ahí, con calor, con vapores de ácido o simplemente con los años, se vuelve a enderezar. Y tus errores reaparecen, clarito, en los cuadernos viejos.",
        "Vicky Ticona probó otro método: un poco de agua en la punta. Salió peor, la maestra arrancó la hoja... y la ortografía mejoró, aunque con tristeza. Gracias, Vicky, eso sí es aprender a la mala.",
        "Irene García dice que a ella le funcionaba con tantita saliva. Lo más probable es que la tinta solo se corriera: el agua la mueve, pero no le quita el color.",
        "Rollins, que fue delineante, nos contó que borraba la tinta china raspando con una hoja de afeitar y luego pulía con la goma. Eso ya no es borrar: es cirugía. Gracias, maestro.",
    ]},
    {"id": "cierre", "post": 1.5, "frases": [
        "Jules Acoustics nos corrigió que se dice vídeo, con tilde. [short pause] En España, sí. En América, video sin tilde es igual de correcto. Así que tranquilo, Jules: aquí la tilde también se borró... con borratintas.",
        "José Luis Jorge dice que perdió cinco minutos con algo de conocimiento general. Malas noticias, José Luis: este también dura unos minutos. Buenas noticias: lo del azúcar no era conocimiento general.",
        "Y a lisanarea, que todavía usaba la goma a los sesenta y tres: gracias. Aquí nadie es demasiado grande para un útil escolar.",
        "Tus comentarios los leemos todos. Cuéntanos: [short pause] ¿tú usabas borratintas, o en tu escuela estaba prohibido?",
        "Y si te gustó, suscríbete, que para el próximo objeto de tu estuche nos faltan muy poquitos.",
    ]},
]
