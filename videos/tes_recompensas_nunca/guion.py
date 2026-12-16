# -*- coding: utf-8 -*-
"""GUION — «15 recompensas de Skyrim que NUNCA debes tomar pronto» (Crónicas de Tamriel, escrito el 16-dic-2026; ATEMPORAL, R61).
Motor SECUENCIA YT (docs/estilo_secuencia_yt.md § REGLA DE ORO y § Tamriel) + KIT ATLAS 3D 20-30 % al inicio (§R64).
Datos de investigacion.md (subagente Opus, cifras de UESP www.uesp.net leídas el 16-dic; nombres ES de la wiki de Fandom en español).
La voz NO cita fuentes (R22). Voz: SOLO EL PROFETA, texto tal cual, UNA toma por frase (saldo: cuenta 4, 4 036 créditos).
GANCHO = Desgarradora gélida 5 → 30 de escarcha (×6) + teaser de Saarthal; cierre p1 Saarthal genera las 4 mazmorras de Gauldur.
NO SE REPITE (R28, ya en tes_armas_poderosas): Hoja de Ruiseñor 46+ no se mejora (solo una línea de remisión), bug del Azote 27-35,
récord de la Espada de Miraak 60+, robo de la Desgarradora como algo bueno (aquí es la trampa). Bolar NO es nivelada (va a «falsos»).

COMENTARIOS (≤ 10 días al 16-dic; ninguno ✗; `fab.py yt repetidos tes_recompensas_nunca`). Tarjetas DENTRO del punto:
  agradecimientos: @charlyreyz UgztphkuHpIpkdPcyGZ4AaABAg (p13) · @vexxjess UgyoVSJAH8V4VecmwqF4AaABAg (p8)
  · @jesusalejandroreyessegnini995 UgwbmHJjSenaoG733vp4AaABAg (p7) · @fafebb UgyuaAx2gZ0z75XMUmB4AaABAg (p6)
  · @joseoyer8094 UgxbcNgYVhiNLNomC494AaABAg (p3);
  pedido con broma amable: @hugoaguilar4222 UgwhuW39diyoBtnlmpt4AaABAg (p14, «marcarlo en el mapa»);
  críticas con burla a SU lógica: @saragoetia UgwRfKdnZhOELP6URxx4AaABAg (cr1, «todo esto era súper obvio») ·
  @fernandopalomo5298 UgwMhlwlpNAPmpFl-914AaABAg (cr2, «métele voz»);
  pedidos (cierre): @eumirponcedeleonalcaraz4585 Ugyy-3dXcNNgYQG7rVd4AaABAg (esposos) · @darianmcgabrain6690 Ugx_mo382poPMKXaA394AaABAg (mods).
Campaña antes del top 6: «de cada siete que ven esto, seis no están suscritos» (298 528 / 345 626 = 86 %; métricas 16-dic) · 7 800 → 10 000.
Promo de canal propio AL FINAL (R06): Runa Caída (diálogos llevó Radio Yermo).
"""

TITULO = "15 recompensas de Skyrim que NUNCA debes tomar pronto"
ARCHIVO = "tes_recompensas_nunca"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
FONETICA = {}   # ElevenLabs: texto tal cual (12-nov); solo se añade un nombre que se OIGA mal al revisar

# 11-dic: transcripciones de las 3 tomas leídas una a una; solo difieren nombres propios (Elsweyr/Elsewhere, Jorrvaskr, Morthal/Falion,
# esnobismo, Oldmandan, Harkon, Neloth/Nelod, Shor/sure, Tsun/Zoom/Zun, Kuray, ALMSIVI) y cifras en dígitos
# 16-dic: transcripciones leídas una a una; solo difieren nombres propios (Brinjolf, Huffingar, Charlie, Mirac/Mirak, Apocrifa,
# Carlia, Vexches, Irkzand, Fafeb, Galdur/Galdursson, Jigdys, Folgunzur, Gial, Sarthal/Sartal) y cifras en dígitos
CER_MAX_POR_FRASE = {"p15_1": .08, "p14_1": .03, "p13_5": .03, "p10_0": .07, "p10_4": .07, "p8_1": .03, "p8_4": .045, "p6_1": .07,
                     "p6_5": .02, "p5_0": .04, "p5_1": .03, "p5_4": .05, "p2_1": .085, "p1_1": .02, "p1_3": .025, "p1_4": .02}
# terminan hablando hasta el final y la transcripción acaba completa
# terminan hablando hasta el final y la transcripción acaba completa
TAIL_MAX_POR_FRASE = {"p14_1": 1.2, "p5_2": 1.2, "p5_3": 1.2, "p3_2": 1.2}

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={"scene-037": 0.125, "scene-084": 0.125, "scene-086": 0.125, "scene-095": 0.04},   # 4:3 con laterales negros (detectores 16-dic)
    yt=dict(sufijo="", min_s=40, max_min=240, alto=1080,
            evitar_canales=["Beyond The Guitar", "Charmed", "CxmeronHD", "D'Bears", "Down the Rabbit Hole", "Helgen Bear", "MKIceAndFire", "Mitten Squad", "No commentary - Havoc 40", "TP666", "Turretguy", "theWelshWizard", "Wyrmstooth", "Vress Games", "JORI Thoughts", "MagicHead0108", "Jake", "Side Quest Saloon", "Gaming Exploits", "Kelly Murphy", "Classic Gaming by HASHY", "TheNotoriousNomad", "insane0hflex", "Play Made Simple", "Björn Erlendur", "Magical Meadmaking Serie", "ElderFall101", "MrGamingMeme", "GoLuB", "The Tavern Vibe", "T.E.S.S. and S.Y.N.", "Haunet", "Rynotastic", "2ndL00ZER", "TheGamer", "mikefoolery", "RamenFerno", "BeliSaurus Gaming", "Capt. Panda", "F2 Walkthrough", "Samyoline", "Nichstaroni", "PrettyTigerlilly", "BLUxCHEESE", "TIMENG", "The Glitch Report", "Swezz Cheese", "Barrett Knives",
                            "Saika", "Max Modded", "Ero-sama", "OrcCorp", "DCARR GAMING",
                            "Spoiler Alert Theater", "PIXEL STORYZ", "Pixel Storyz", "Syzleaf", "RGR29", "Xander Rey Gaming",
                            "AtariGen 75", "NOB NO13", "Zephyr", "A Bard's Ballad", "Cameron Marks", "Gameplay Only", "Zboy896 Twitch Stream",
                            "Ambou", "StraightUpIrish", "Imperial Knowledge", "Unique Fantasy Battles", "FudgeMuppet", "Camelworks NEW", "Systill", "VGM Vega", "Anna Castiglioni", "Mike Is Modding", "ARCTIC", "Swtor Nerd Gaming", "Magicka Addict", "StillLearning1981", "Leminox", "Master Neloth", "Ritchromatic", "TheGrizzlyNinja", "Pysix", "ThePostalGamer", "Jim", "Gaming 2 Relax"]),
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Skyrim (Jeremy Soule; armar_musica_ost.py), sin pistas con canto

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] Si entraste en la casa de Mercer Frey antes del nivel once, tu Desgarradora gélida congela con cinco puntos. Quien esperó al cuarenta y seis congela con treinta. Seis veces más. Para siempre.",
        "Skyrim tiene recompensas que se quedan con el nivel que tenías el día que las tocaste. Y el juego no te avisa nunca.",
        "Hoy, quince recompensas de Skyrim que nunca debes tomar pronto: cuándo se fijan, qué pierdes, y a qué nivel conviene ir por ellas.",
        "[sarcastic] Y quédate hasta el número uno: hay una misión del Colegio de Magos que te arruina dos armas que todavía ni has visto.",
    ]},
    {"id": "p15", "frases": [
        "Número quince. El Amuleto de la articulación: la trampa al revés.",
        "Cuando llegas a jefe del Gremio de Ladrones, Brynjolf te regala este amuleto. Hay siete versiones: la peor mejora el habla un cinco por ciento; la mejor, un treinta y cinco.",
        "Y aquí no manda tu nivel. Es puro azar, igual de probable a nivel diez que a nivel ochenta.",
        "Así que esperar no sirve de nada: guarda la partida justo antes de hablar con Brynjolf, y si te toca la mala, carga y vuelve a hablarle.",
        "[deadpan] Un amuleto para convencer a la gente. Que se consigue cargando la partida hasta convencer al juego.",
    ]},
    {"id": "p14", "frases": [
        "Número catorce. Las armas de thane.",
        "Cada jarl que te nombra thane te regala un arma con el nombre de su comarca: la Hoja de Falkreath, la de Haafingar, la del Pálido, la de Hibernalia.",
        "No son armas fijas: el material y el encantamiento salen según tu nivel. A nivel bajo, hierro con un encantamiento flojito. Muy arriba, ébano o daédrica.",
        "Y la de la Grieta, directamente, nunca llega: el juego te da un arma cualquiera, sin nombre. Te hacen thane en Riften, y te pagan en negro.",
        "Hugo nos preguntó por qué no lo marcamos en el mapa del juego. Hugo, aquí tienes las nueve comarcas, cada una con su arma. Menos la que se perdió por el camino en Riften.",
    ]},
    {"id": "p13", "frases": [
        "Número trece. El Hacha de Carrera Blanca.",
        "Es de las primeras recompensas del juego: después de tu primer dragón, Balgruuf te nombra thane y te la regala.",
        "Pero el hacha también va por tu nivel. A esa altura del juego, lo normal es hierro o acero: lo daédrico no aparece hasta el nivel cuarenta y siete.",
        "El truco: Balgruuf ya lleva el hacha encima. Róbale antes de ir a la Atalaya, mira cuál te va a tocar, y si no te gusta, carga la partida.",
        "[deadpan] Robarle al jarl en su propio salón, para ver qué te va a regalar. Muy de thane.",
        "Charly se va a comprar Skyrim estas navidades, para Xbox trescientos sesenta. Su primera vez, y sin tiempo para mil horas. Charly, regalo de bienvenida: cuando Balgruuf te nombre thane, ya sabes a quién mirarle los bolsillos.",
    ]},
    {"id": "p12", "frases": [
        "Número doce. El Escudo de Soledad.",
        "En Soledad, Falk Barba de Fuego te encarga despertar y volver a dormir a la Reina Loba, en el Palacio Azul. Al terminar, te da el escudo.",
        "A nivel bajo, diez por ciento de resistencia a la magia. A partir del nivel cuarenta, treinta. El triple.",
        "Y entre el treinta y dos y el treinta y nueve, el escudo es idéntico al del tramo anterior. Si llegas en ese tramo, esperar no te dio nada.",
        "Lo escondido: la carta de Falk no llega cuando quieres. Después de El hombre que lloró lobo, tienes que subir un nivel fuera de Soledad.",
        "[deadpan] El juego te obliga a subir de nivel antes de darte el escudo. Lo justo para que siga siendo poco.",
    ]},
    {"id": "p11", "frases": [
        "Número once. El Azote de dragones.",
        "Está en la armería del Templo de Refugio Celestial, encima de una mesa. Y aquí no eliges cuándo: la historia principal te lleva al templo en El muro de Alduin.",
        "La katana se fija la primera vez que entras. Contra dragones, veinte puntos extra antes del nivel diecinueve. Cuarenta desde el cuarenta y seis. Contra todo lo demás, diez de descarga, en cualquier nivel.",
        "Si la quieres buena, la única forma es pausar la historia principal antes del muro de Alduin, y subir de nivel por tu cuenta.",
        "[deadpan] El juego te da la espada contra dragones justo cuando empiezas a matar dragones. Y justo cuando todavía no tienes nivel para merecerla.",
    ]},
    {"id": "cr1", "frases": [
        "Sara nos escribió: «¿En serio alguien hace algo mal? Pensé desde hace quince años todo esto era súper obvio».",
        "[deadpan] Sara, quince años, y todo obvio. Entonces, una pregunta fácil: ¿a qué nivel entraste en la casa de Mercer Frey? Si no te acuerdas, tu Desgarradora sí. Se quedó con ese número. Lo obvio, a veces, congela con cinco puntos.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. La espada y la máscara de Miraak.",
        "Al final de Dragonborn, matas a Miraak en Apocrypha. Su espada y su máscara son niveladas, con tres tramos: hasta el cuarenta y cuatro, del cuarenta y cinco al cincuenta y nueve, y del sesenta en adelante.",
        "La máscara es la única de sacerdote dragón que cambia con tu nivel. Y te toca ligera o pesada, según cuál de las dos habilidades tengas más alta.",
        "Y el dato que salva partidas: se fijan cuando aparece el cadáver de Miraak. Puedes hacer todo Dragonborn, todo, y dejar solo la pelea final para el nivel sesenta.",
        "[deadpan] Miraak lleva siglos esperando en Apocrypha. Unos niveles más, no le van a importar.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. El Filo Lívido.",
        "Está en la Cripta del Páramo Gélido, en el Pálido: es la espada de la misión La Dama Pálida.",
        "Por debajo del nivel seis: cinco puntos de escarcha, y asusta a enemigos de hasta nivel cinco. Desde el veintisiete: veinticinco de escarcha, y asusta hasta el nivel dieciséis.",
        "Y lo que casi nadie sabe es que, si la vuelves a dejar en su pedestal, se recarga gratis. Para siempre.",
        "[deadpan] La única espada de Skyrim con cargador incluido. Lo malo es que el cargador está al fondo de una cripta.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. La Hoja de Ruiseñor.",
        "Te la da Karliah en Respuestas difíciles, la misión del Gremio en Hibernalia. Y se fija ahí, en el momento en que te la da.",
        "A nivel bajo, absorbe cinco de salud y cinco de aguante por golpe, y la carga da para diecisiete golpes. En su tramo alto, veinticinco y veinticinco, y cincuenta y cuatro golpes.",
        "En este canal ya contamos que la versión del cuarenta y seis te la juega en la forja. Así que aquí, la meta es el treinta y seis.",
        "Vexxjess ya va por el nivel setenta y seis, y quiere llegar al ochenta para el Guerrero de ébano. Vexxjess, a ese nivel, todo lo de esta lista te sale en su mejor versión. Menos esta, que te sale en la de la trampa.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. La armadura de Ruiseñor.",
        "Coraza, guantes, capucha y botas. La armadura es la misma en todos los niveles: lo que cambia son los encantamientos. Resistencia a la escarcha, de quince a cincuenta. La ganzúa, de quince a veinticinco por ciento.",
        "Y aquí el momento es traicionero: el set se fija al empezar La vuelta del triunvirato, no cuando te lo pones. Llega al máximo en el nivel treinta y dos.",
        "Y las botas: a nivel bajo valen doscientas noventa y cinco monedas. En el tramo alto, cinco mil cuatrocientas treinta y cuatro. Dieciocho veces más. Más que todo el resto del set junto.",
        "Jesús volvió a Skyrim por el canal, en modo supervivencia, y aprendió por las malas a querer la armadura ligera. Jesús, esta es ligera, y abriga contra la escarcha. En supervivencia, eso es un abrigo.",
    ]},
    {"id": "cr2", "frases": [
        "Fernando dice que es una pena que todo sea IA, y nos pide: «métele amor, métele voz».",
        "[deadpan] Fernando, métele voz. A un video. Que lleva casi nueve minutos hablándote. Lo del amor lo apunto. Lo de la voz, ya lo estás oyendo.",
    ]},
    {"id": "campana", "frases": [
        "Un momento. Somos siete mil ochocientos, camino de diez mil. Y de cada siete personas que ven esto, seis no están suscritas.",
        "Suscribirte no se nivela: vale lo mismo a nivel uno que a nivel ochenta. Es la única recompensa de esta lista que conviene tomar pronto.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. El Arco de Ruiseñor.",
        "Es el final del Gremio de Ladrones: en Irkngthand, Karliah te lo da al terminar Percepción ciega. Y se fija en ese momento.",
        "Antes del nivel diecinueve: doce de daño, diez de escarcha y cinco de descarga. Desde el cuarenta y seis: diecinueve de daño, treinta de escarcha y quince de descarga.",
        "Y lo que casi nadie nota: para el juego, no es un arco silencioso. Suena como uno normal, y te delata cuando disparas a escondidas.",
        "[deadpan] El arco del gremio del sigilo. Y hace ruido.",
        "Fafebb nos escribe desde Brasil: dice que nuestro trabajo llegó hasta allí. Obrigado, Fafebb. Que un canal de Skyrim en español llegue a Brasil sin hacer ruido ya es más sigilo que el de este arco.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. El Arco negro de Gauldur.",
        "Se lo quitas a Sigdis Gauldurson, en la Sala de Geirmund, en el lago Geir, en la Grieta. El hermano que se multiplica en clones.",
        "Antes del nivel doce: ocho de daño, y diez de drenar magia. Desde el treinta y seis: catorce de daño, y treinta de drenar magia. Y el daño ya salta a catorce en el nivel diecinueve.",
        "Y aquí viene lo raro: el arco no se fija cuando lo recoges, ni cuando entras en la sala. Se fija la primera vez que el juego genera la mazmorra. Y eso lo provoca algo que no tiene nada que ver. Lo verás en el número uno.",
        "[deadpan] Sigdis se multiplica en clones. Y su arco, en versiones.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. El Aro de mago.",
        "Es la recompensa más temprana de esta lista: te lo da Savos Aren en el Colegio de Hibernalia, en Buenas intenciones, una de las primeras misiones del colegio.",
        "Sube cada cinco niveles: del uno al cuatro, veinte puntos de magia. A partir del veinticinco, setenta. Tres veces y media más.",
        "Y el mago que va directo al colegio lo recibe con muy poco nivel. Justo cuando más falta le hace la magia, le toca la peor versión.",
        "[deadpan] El colegio de magos premia a sus alumnos nuevos con un aro de alumno nuevo. Para siempre.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. La Desgarradora gélida.",
        "La espada de cristal de Mercer Frey, en una vitrina de la Hacienda Bosque de la Grieta, en Riften. Y aquí está la trampa: no se fija cuando la coges. Se fija la primera vez que entras en la casa.",
        "Si entras a nivel doce, y vuelves a nivel veintisiete, te llevas la de nivel doce. Cinco puntos de escarcha antes del once, treinta desde el cuarenta y seis. Y la carga, de catorce usos a cuarenta y uno.",
        "Y ese truco famoso, saltar al tejado desde el templo de Mara para robarla antes de tiempo, a nivel bajo te condena a la versión débil.",
        "[deadpan] Mercer Frey le robó todo al gremio. Y su espada te sigue robando a ti, desde el día que le pisaste la casa.",
        "José se bajó Skyrim al terminar Oblivion: un bretón de nivel uno, recién salido de la primera cueva. José, en Oblivion la Desgarradora ya cambiaba con el nivel, y en Skyrim sigue igual. Así que a la casa de Mercer, cuanto más tarde, mejor.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. La Espada negra de Gauldur.",
        "Se la quitas a Mikrul Gauldurson en Folgunthur, en la Marca de Hjaal, durante Leyenda prohibida.",
        "Antes del nivel doce, absorbe cinco puntos de salud por golpe. Desde el treinta y seis, veinticinco. Cinco veces más.",
        "Y un truco: al final de la misión, en la Roca de la Cuenca, los espíritus de los hermanos vuelven a pelear. Si los saqueas antes de que desaparezcan, te llevas otra espada negra y otro arco negro. Dos de cada.",
        "[deadpan] Dos espadas de nivel bajo siguen siendo de nivel bajo. Pero dobles.",
    ]},
    {"id": "p1", "pre": 0.8, "frases": [
        "Y el número uno. Saarthal: la misión que te arruina dos armas que no has visto.",
        "Las armas de los Gauldur no se fijan al recogerlas. Se fijan la primera vez que el juego genera sus mazmorras. Y las cuatro se generan a la vez: Folgunthur, la Sala de Geirmund, la Roca de la Cuenca, y Saarthal.",
        "Basta con leer el libro Leyendas perdidas de Skyrim, o con acercarte a una de ellas. A Saarthal, por ejemplo.",
        "Y Saarthal es la segunda misión del Colegio de Hibernalia: En las entrañas de Saarthal. El colegio te manda ahí casi nada más llegar.",
        "Entras al colegio a nivel ocho, vas a Saarthal, y la Espada negra y el Arco negro se quedan en su versión de nivel ocho. Sin que hayas oído hablar de Gauldur en tu vida.",
        "[deadpan] Y al volver, Savos Aren te da el aro de alumno. El Colegio de Hibernalia te cobra tres recompensas en una tarde, y encima te da las gracias.",
    ]},
    {"id": "cierre", "frases": [
        "Este es el top. Del amuleto de Brynjolf a la tumba de Saarthal: quince recompensas que se quedan con el nivel que tenías el día que las tocaste.",
        "Para tu próxima partida: pausa el Gremio de Ladrones antes de Respuestas difíciles hasta el nivel cuarenta y seis, y no pises Saarthal antes del treinta y seis. Con eso, casi toda esta lista te sale al máximo.",
        "Y ojo con los falsos: la Hoja de ébano y la Hoja del juramento de Bolar no cambian con tu nivel. Y el Bastón de Miraak tiene tres versiones con el mismo efecto: esperar al nivel sesenta solo te sube el precio. Y las armas lunares del Campamento de las Lunas Silenciosas sí se nivelan, pero vuelven a aparecer: esas, cógelas cuando quieras.",
        "¿Cuál de estas tomaste demasiado pronto? Déjalo en los comentarios, que yo los leo todos, uno por uno.",
        "Eumir pregunta por el video de los mejores esposos, y Darian pide videos de mods. Apuntados los dos. Los esposos, por cierto, no se nivelan: te los quedas como vienen.",
        "Suscríbete, que vamos camino de diez mil.",
        "[deadpan] Y si te gustan los juegos donde todo depende de cuándo llegas, Runa Caída, nuestro canal hermano, es todo Elden Ring. Ahí el único que se nivela eres tú, a base de morir. Nos vemos en Tamriel.",
    ]},
]
