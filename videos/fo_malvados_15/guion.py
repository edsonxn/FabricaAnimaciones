# -*- coding: utf-8 -*-
"""GUION — «Los 15 personajes más MALVADOS de Fallout» (Radio Yermo, 28-dic-2026; sesión hija de Tlacuache).
Motor SECUENCIA YT + Kit Atlas Pip-Boy (≥ 20 % de 3D A LA VISTA, al inicio): p15-p11 = New Vegas («# ATLAS:»).
Datos: `investigacion.md` + `fuentes_wiki/*.txt` (fallout.wiki, 28-dic). La voz NO cita fuentes. Nada repetido de los fo_* (grep 28-dic).
Comentarios (≥ 20-dic; ninguno usado; uno por autor): @luisgaelsilvagiles7841 (Ugwe9PIrjQ8cYp-Wr8N4AaABAg) p14 ·
  @Rub15 (UgxDh_IzA5BVD8VgZWN4AaABAg) p10 · @georgiedenbrough4874 (Ugyk02kjXdKfy24aewV4AaABAg, CRÍTICA con burla: la Lanza de fuego
  SÍ cae del platillo, Firelance.txt) p9 · @marcoslanz4504 (Ugxw71QxxMIh7tJTQk14AaABAg) p8 · @TheSaintSander (Ugx3a4p_tDG9f5m1aTZ4AaABAg) subs ·
  @jeisonyopasa4508 (UgwArCoeqY5VyPsNXsV4AaABAg) p5 · @FranciscoFernandezCintas-di1ld (UgwiwLbsnNU2PyO4_Jx4AaABAg) p3 ·
  @sebazss (UgyNbeqUN8OJmQrsGyV4AaABAg) cierre.
Suscripción SIN estadística (lección del 28-dic). Promo de canal propio AL FINAL (R06): Crónicas de Tamriel. Sin patrocinio. Guion atemporal (R61).
p1b lleva `pre` largo: ahí suena la voz ORIGINAL del Maestro (Fallout 1) y la voz del locutor lo anuncia con «Óyelo».
"""

TITULO = "Los 15 personajes más MALVADOS de Fallout"
ARCHIVO = "fo_malvados_15"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_yt"
DURACION = None
BPM = 96
VOZ = dict(motor="elevenlabs", voice_id="HNSF1CTQmub252yhXROX", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy"),
           referencia=r"C:\FabricaAnimaciones\canales\muestras_voz\runa_profeta\B_profeta.mp3")
# ElevenLabs dice el inglés nativo: aquí solo lo que se oiga mal (oírlo antes de añadir)
FONETICA = {}
CER_MAX_POR_FRASE = {'intro_1': .015, 'p15_0': .034, 'p10_5': .012, 'p9_5': .031, 'p7_5': .024, 'p5_0': .16, 'p5_2': .054, 'p5_4': .033, 'p3_4': .04, 'cierre_0': .016}   # 28-dic: solo nombres y cifras (Mae, vertibird, Marsden, Dr., Jeison, Curling, Sebaz, 500)
TAIL_MAX_POR_FRASE = {'p12_3': 1.05, 'p8_1': 1.02, 'p6_3': 1.08, 'p5_3': 1.22, 'p4_1': 1.09, 'p10_5': 1.2, 'p3_4': 1.2}   # 28-dic: termina hablando; transcripción completa (CER 0)

MEZCLA = dict(fx_bajo_voz=(9.0, 140.0))   # SFX y sonido de los clips ~9 dB debajo del Locutor y sin graves (regla del 2-dic)

SECUENCIA = dict(
    fuente="yt",
    video_s=99999,
    clip_s=8.6,
    transicion="slideleft",
    fundido=0.35,
    ambiente=0.0,
    ambiente_por={},
    recorte_por={},
    yt=dict(sufijo="Fallout", min_s=40, max_min=240, alto=1080,
            evitar_canales=["AdayCanarioWTF", "chrom3rat", "Lone Wolfhound", "Len Gamer Wolf",
                            # 17-dic §R71 revisión de medios: webcam (ValuedPrism6, tommunist), logo/marca de agua (Video Mash, DanQ8000, Jonlaw, Mavros100),
                            # «LIKE AND SUBSCRIBE» (ThatGuyNitty), meme de Breaking Bad (Orange Squeasy), noticiero real (Inside Edition), mods (kylemarshiku, InfiniteGamerOdyssey)
                            "ValuedPrism6", "tommunist", "Video Mash", "DanQ8000", "Jonlaw", "Mavros100", "ThatGuyNitty", "Orange Squeasy",
                            "Inside Edition", "kylemarshiku", "InfiniteGamerOdyssey",
                            # 17-dic, 2.ª vuelta: tarjetas/flechas de guía (Caedo, SimplyVaulted, Delikuzz), marca de agua (GameWalk Tutor, LegacyHorizon, Pitchingace88),
                            # chat de directo (Professor Chops), película real (MagicHead0108), video real de paracaidismo (Jeff Bowron)
                            "Caedo", "SimplyVaulted", "Delikuzz", "GameWalk Tutor", "LegacyHorizon", "Pitchingace88", "Professor Chops",
                            "MagicHead0108", "Jeff Bowron (BowronMusic)", "Fallout Myth", "TheRealTDT",
                            # 20-dic (fo_armas_nunca, revisión de medios): rótulos de arma (snyplays), Fallout 1/2 mezclado (TriangleCity), BANDICAM
                            # (RighteousGhostWords), marca de agua (Cluttis GWC, DSPGaming, MrReign, IGN, Locations Confirmed/wevideo), código de tiempo
                            # (MG32Gaming), contadores/rótulos editados (Trapped In Fallout, Albert's Treasure Trove), mods (GreySky, DRGNOX),
                            # globo de cómic (Skooled Zone), pantallas de carga y menús (COPOTUS), franjas (PC-Gamebox)
                            "snyplays", "TriangleCity", "RighteousGhostWords", "Cluttis", "DSPGaming", "MrReign", "IGN", "Locations Confirmed",
                            "MG32Gaming", "Albert's Treasure Trove", "GreySky", "DRGNOX", "Skooled Zone", "COPOTUS",
                            "PC-Gamebox: Hier sprechen nur die Spiele",
                            # 20-dic, 2.ª vuelta: webcam (Ron), marca de agua (Gaming with Gman, Master of Conquest), mods (My Two Pence = Simpson,
                            # marquisor, Gopher = TTW), «X2 SPEED» (Nerbit), meme pegado (TeaBeca), subtítulos editados (mikeburnfire)
                            "Ron", "Gaming with Gman", "Master of Conquest", "My Two Pence", "marquisor", "Gopher", "Nerbit", "TeaBeca", "mikeburnfire", "Carmine Arcopinto", "ShySloth", "Found And Explained"],   # 20-dic: rótulo «Fallout 4 (2015)» en todo el clip   # Fallout Myth: tramos largos de la tabla de perks; TheRealTDT: marca de agua
            # 28-dic: Trapped In Fallout se quita del veto AQUÍ: 3n9sdaGZHIo (University Point) mirado en los 14 tramos usados = gameplay limpio, sin rótulos
            evitar_videos=["8YZHXfjnsXU", "HwSoFx2BHyM", "U9cpY89kLbs", "BPcyGwFfXO0", "h5zqBJI_5fg",   # 20-dic: 8YZH = rótulo por arma + crash de Windows; HwSo = subtítulos encima
                           "3Vdh21zrlDA", "ftRIp7ouPxg", "uMYd0QScrJ8", "7iDoVXGRweg", "gKOLoA_KZpU", "lDAxWegFQ_8",
                           "3S0r0PUo3uk", "-4TBRisM-D8", "rvozGK0Ko0s", "m51j9Byx_nI", "OnuM9c8iG4s", "elg-uRKlQXQ", "JQki7SY1ttA",
                           "Wl5oUzya-iM", "5qFFvJ1hHQQ", "tdeuqmatxWA", "vxkWD656jek", "J3kkLcWzE8o",
                           "7vmSCH6V6wo", "unV3EaTXltY", "t7Lc4xkXmtk", "yJq_ZhpU17o", "7Z37wYOqErc"]),   # 15-dic: Safari de Plik (no Point Lookout) · diapositivas de Dead Money · lore de Red Rock   # 15-dic §R71: webcam, mods, texto, letras, otro juego   # webcam fija · Tale of Two Wastelands · mods
)

TRANSICIONES = [("continua", 0.1)] * 40
LYRIA = None   # canal de videojuego: OST oficial de Fallout NV / 3 / 4 y sus DLC (armar_musica_ost.py)

ESCENAS = [
    {"id": "intro", "pre": 0.3, "frases": [
        "[deadpan] En Novac hay una viejita que te recibe con una sonrisa, y te renta un cuarto. Detrás del mostrador tiene una caja fuerte. Y adentro, un recibo.",
        "Vendió a su vecina como esclava. Mil chapas. Y quinientas más por el bebé que venía en camino.",
        "Ella es apenas la número quince. El número uno quería salvar a la humanidad. Esto es Radio Yermo, y estos son los quince personajes más malvados de Fallout.",
    ]},
    # ATLAS: Novac de noche: el motel, Dinky el dinosaurio con Boone en la boca, la recepción con la caja fuerte, el paseo y el disparo
    {"id": "p15", "frases": [
        "Número quince. Jeannie May Crawford.",
        "El motel del dinosaurio es suyo. Cuida a los huéspedes, y habla bien de todo el pueblo. Menos de Carla, la esposa de Boone, el francotirador. Dice que era como la flor de un cactus: muy bonita, pero no había manera de acercarse.",
        "Una noche, los esclavistas de la Legión entran a Novac, y se llevan solo a Carla. Boone sabe que alguien la vendió. No sabe quién.",
        "El recibo sí sabe. Hasta trae una cláusula: si el bebé sobrevive, a la señora le tocan otras quinientas chapas.",
        "Y tú decides cómo cobra. De noche la invitas a caminar, enfrente del dinosaurio. Te pones la boina de Boone. Y él, desde la boca del dinosaurio, hace el resto.",
        "[deadpan] Guardó el recibo. Supongo que por si había devoluciones.",
    ]},
    # ATLAS: mapa del Mojave con las tres caravanas (Cassidy, Griffin, Durable Dunn); una arde en directo; la oficina de Crimson Caravan junto al Strip
    {"id": "p14", "frases": [
        "Número catorce. Alice McLafferty.",
        "Dirige la Crimson Caravan, la compañía de comercio más grande de California. Y tiene un método para la competencia: que deje de existir.",
        "Primero ardió la caravana de Cassidy. Luego la de Griffin. Luego la de Durable Dunn. En una de ellas, de los hombres solo quedaron tres montones de ceniza.",
        "La ceniza es la firma de los Van Graff, que venden armas de energía. El trato: ellos queman, y a ella le quedan los caminos libres.",
        "Después te contrata a ti, para que le compres a Cass el nombre de la caravana que ella misma mandó quemar. Y Cass pregunta: ¿la quieren comprar? ¿No saben que quedó hecha cenizas?",
        "Luis Gael nos oyó de paso por la Divisoria, junto a ED-E. Luis, si te ofrecen trabajo en una caravana, pregunta quién es la competencia.",
        "[deadpan] En sus cuentas, eso se llama reducir la competencia. A tres montoncitos.",
    ]},
    # ATLAS: Camp McCarran de noche: la terminal, la torre de control con una luz encendida, el monorriel hacia el Strip y la bomba
    {"id": "p13", "frases": [
        "Número trece. El capitán Curtis.",
        "En el Campamento McCarran, la base de la República junto al Strip, hay un espía. La Legión se entera de todo. Así que el coronel pone al capitán Curtis a buscarlo.",
        "Curtis te recibe, te agradece la ayuda, y te manda a interrogar a los demás.",
        "Pero después de medianoche, alguien sube a la torre de control, y prende la radio. Entras a oscuras, y oyes la voz. Es él. Se llama Picus, y lleva años escalando en un ejército que no es el suyo.",
        "Esa noche hay una bomba en el monorriel que lleva soldados al Strip. Y ya tenía listo al culpable: un soldado bromista, con piezas de bomba escondidas en su baúl. Muerto, para que no pudiera defenderse.",
        "[deadpan] Le encargaron encontrar al traidor. Es el único caso que resolvió desde el primer día.",
    ]},
    # ATLAS: el Strip de noche, Gomorra y el Ultra-Luxe: el cloro que sale de Gomorra hacia los otros casinos; Nero y Big Sal frente a frente
    {"id": "p12", "frases": [
        "Número doce. Nero, el jefe de Gomorra.",
        "El espía no trabajaba solo. La otra mitad del plan está en el Strip, en el casino Gomorra.",
        "Nero dirige a los Omertas, y César lleva meses pagándole. El trato: el día que empiece la batalla por la presa, él mata a la gente de los demás casinos.",
        "Para eso contrató a Clanden. Clanden te lo explica así: no necesitan que algo explote, necesitan que muera mucha gente, en un área grande, en poco tiempo. La solución fue gas de cloro. Y el cloro salió del casino de la competencia.",
        "Pero a Nero lo puedes tumbar con una mentira. Dile a Big Sal, su socio, que Nero te mandó matarlo. Big Sal no pide pruebas. Dice: sabía que este día iba a llegar.",
        "[deadpan] Y esos dos eran los que se llevaban bien.",
    ]},
    # ATLAS: el campamento del Legado al este de la presa Hoover; decimación; la aldea rodeada; el Mensajero solo frente a Lanius
    {"id": "p11", "frases": [
        "Número once. El Legado Lanius.",
        "Al otro lado de la presa Hoover espera el general de César. Una máscara de hierro, y una espada que casi mide lo mismo que tú.",
        "Era el mejor guerrero de una tribu de Arizona. Cuando la Legión los rodeó, su jefe se rindió para que no los mataran. Lanius se enfureció tanto, que mató a quince de los suyos.",
        "César lo curó, y le ofreció un casco nuevo a cambio de su lealtad. Lanius aceptó, con una condición: ejecutar él mismo a todos los hombres que quedaban de su tribu.",
        "Y así manda. Si una unidad le falla, uno de cada diez soldados muere a golpes. Y los golpes se los dan sus propios compañeros.",
        "Ahora, lo raro. Al final de New Vegas no hace falta pelear con él. Le explicas que puede tomar la presa, pero no mantener lo que hay detrás. El Monstruo del Este lo piensa. Y se retira.",
        "[deadpan] No lo venció un ejército. Lo venció la logística.",
    ]},
    {"id": "p10", "frases": [
        "Número diez. El presidente John Henry Eden.",
        "En Fallout tres, su voz sale en la radio todo el día. Habla de su infancia en Kentucky, y de Honey, su perro viejo.",
        "Cuando por fin llegas a su oficina, no hay nadie. El presidente es una computadora. No tuvo infancia, y no tuvo perro. Se inventó una vida leyendo sobre otros presidentes.",
        "Y te pide un favor: echar un frasco en el purificador de agua que construyó tu padre. El virus elimina todo lo que tenga mutaciones. En el Yermo, eso es casi todo lo que respira.",
        "Rub quince escribió, sobre el video del tren: si el protagonista se siente tren, habrá que respetarlo. Pues si la computadora se siente presidente, también. Pero que no toque el agua.",
        "Lo mejor es que lo tumbas hablando. Le haces ver que su lógica da vueltas en círculo, y el presidente se autodestruye. Con toda la base.",
        "[deadpan] Es el único político de Fallout que renunció porque alguien le ganó un argumento.",
    ]},
    {"id": "p9", "frases": [
        "Número nueve. Tobar, el barquero.",
        "Te vende un boleto a Point Lookout. Es simpático, y hasta te recomienda dónde dormir.",
        "Allá, una tribu te manda al pantano, a respirar una planta sagrada. Ves cosas que no existen. Y cuando despiertas, tienes una cicatriz en la cabeza.",
        "La tribu te felicita. Pero no fue un espíritu. Fue Tobar. Mientras alucinabas, te abrió el cráneo, y te quitó un pedazo de cerebro.",
        "Se lo hace a todos los nuevos. Es el trato con el jefe de la tribu: él opera, y a cambio se lleva la fruta para venderla. Los pedazos se los queda. Los llama trofeos.",
        "Georgie nos corrigió: dice que la Lanza de fuego, el arma alienígena, no cae de un platillo volador, sino de un vertibird del Enclave. Georgie, es alienígena. Cae de un platillo. ¿Tú ya te subiste al barco de Tobar?",
        "[deadpan] El viaje, cinco estrellas. Algo me falta, pero no me acuerdo de qué.",
    ]},
    {"id": "p8", "frases": [
        "Número ocho. Theodore Collins.",
        "En Fallout cuatro, este señor echó a andar una enlatadora vieja, y vende carne por toda la Commonwealth. La gente se enferma. Él les echa la culpa a sus proveedores.",
        "Te paga por matar a las ratas topo del edificio. Y te da un solo consejo: al sótano no bajes.",
        "Bajas, claro. El elevador se bloquea, y ahí está la receta. No le alcanzaba la carne, y la completó con rata topo. Y luego, con necrófago.",
        "Cuando lo descubres, no pide perdón. Te ofrece una parte de las ganancias. Y puedes decirle que sí: el dinero llega cada tantos días, y la gente sigue comiendo.",
        "Marcos nos oye mientras recorre Boston con Albóndiga. Marcos, con ese nombre, no lo acerques a la fábrica.",
        "[deadpan] La etiqueta nunca mintió. Decía carne. No decía de quién.",
    ]},
    {"id": "p7", "frases": [
        "Número siete. Myron.",
        "Fallout dos. Tiene diecinueve años, el pelo grasoso, y se cree el genio más grande del Yermo.",
        "Una familia criminal de New Reno quería una droga para enganchar a los mineros de un pueblo, y hacerlos trabajar más. Myron les inventó el Jet. Sale de los vapores del estiércol de brahmán.",
        "Había que probar la mezcla. Le preguntas con cuántos, y contesta como quien no se acuerda: unos cien esclavos. Casi todos murieron.",
        "El final del juego te cuenta qué fue de él. Un adicto al Jet lo apuñaló en una cantina, menos de un año después. Y nadie recordó su nombre.",
        "Su actor de voz es Jason Marsden. Años después hizo a otro personaje: Boone, el francotirador del dinosaurio.",
        "[deadpan] Inventó algo que nadie puede dejar. Y lo mató un cliente satisfecho.",
    ]},
    {"id": "p6", "frases": [
        "Número seis. El teniente Clint.",
        "Diez años fue Minuteman. Después cambió de bando, y se fue con los Artilleros.",
        "El pueblo de Quincy pidió ayuda a los Minutemen, y solo llegó el coronel Hollis, con unos cuantos. La noche antes del ataque, Clint se presentó en la puerta. Hollis creyó que traía refuerzos. Venía a pedirle que se rindiera.",
        "Hollis dijo que no. Entonces Clint tiró un tramo de la autopista, lo usó de rampa, y sus hombres dispararon desde arriba. El pueblo cayó en una hora.",
        "A Hollis lo quería vivo. Lo ejecutó él mismo, para que sus nuevos jefes le tuvieran confianza.",
        "Veinte personas lograron escapar. Cuando encuentras a Preston Garvey en el museo, esos son los que quedan. Cinco.",
        "[deadpan] Así que la próxima vez que Preston te marque otro asentamiento en el mapa, no te burles. Él sabe lo que pasa cuando nadie llega.",
    ]},
    {"id": "subs", "frases": [
        "Interrumpimos la transmisión para una confesión. Sander dice que él siempre hace explotar Megatón, por lo feo que es. Sander, felicidades. Eres el número dieciséis.",
        "Si tú también volaste Megatón, suscríbete. Aquí nadie te juzga. Más que yo.",
    ]},
    {"id": "p5", "frases": [
        "Número cinco. El doctor Crocker.",
        "En Diamond City, un cantinero llamado Earl Sterling quería una cara nueva. Pagó la cirugía, le dieron su recibo, y nadie volvió a verlo.",
        "El doctor Crocker lo operó drogado. Con Jet, el invento del número siete. Earl murió en la mesa.",
        "Sigues el recibo, sigues la sangre, y abres el sótano de la clínica. Ahí está el doctor, con el cuerpo en el suelo. Y lo está regañando.",
        "Jeison nos escribe que oye esta radio mientras atiende pacientes en terapia intensiva. Jeison, mientras no los regañes, ya eres mejor médico que Crocker.",
        "[deadpan] Earl quería que nadie reconociera su cara. En eso, el doctor cumplió.",
    ]},
    {"id": "p4", "frases": [
        "Número cuatro. Eddie Winter.",
        "Era un jefe de la mafia de Boston, antes de las bombas. Cuando la policía por fin lo tenía, delató a sus socios a cambio de que nadie lo tocara. Y quedó libre.",
        "El detective del caso era Nick Valentine. En plena investigación, alguien mató a Jennifer, su prometida.",
        "Winter quería vivir para siempre. Pagó un experimento con radiación, se convirtió en necrófago, y se encerró en un búnker, debajo de una tienda de sándwiches. Más de doscientos años.",
        "El detective murió. Pero sus recuerdos acabaron dentro de un sintético. El Nick que tú conoces extraña a una mujer a la que nunca vio.",
        "Juntan diez cintas, descifran la clave, y abren la puerta. Del otro lado hay un hombre que esperó dos siglos a que todos se olvidaran de él.",
        "[deadpan] Le faltó uno.",
    ]},
    {"id": "p3", "frases": [
        "Número tres. El presidente Dick Richardson.",
        "Fallout dos. El presidente de Estados Unidos vive en una plataforma petrolera, frente a San Francisco. ¿Te acuerdas del frasco de la computadora? La idea original fue de este.",
        "Su gente tomó el virus que crea supermutantes, y lo convirtió en un veneno para el aire. El plan es soltarlo en todo el mundo. Solo se salvan los vacunados. Ellos.",
        "Secuestraron a todo un refugio, y a todo tu pueblo. Y te lo explica desde su escritorio, muy tranquilo. Para él, tú no eres humano. Eres casi humano.",
        "Lo detiene su propio científico, el doctor Curling. Tú lo convences de que eso es un genocidio. Entonces recita un poema, vacuna a los prisioneros, y suelta el veneno en la ventilación de la plataforma.",
        "Francisco nos cuenta que ahora es soldado del Enclave. Francisco, un consejo de amigo. Aguanta la respiración.",
        "[deadpan] El veneno funcionó perfecto. Nada más se equivocaron de edificio.",
    ]},
    {"id": "p2", "frases": [
        "Número dos. Kellogg.",
        "Ya sabes lo que te hizo a ti: mató a tu pareja, y se llevó a tu hijo. Pero hay un pueblo donde hizo algo peor.",
        "En University Point, una muchacha, Jacqueline, encontró un disco duro viejo, con datos de un reactor. Se los ofreció a un comerciante. El comerciante era informante del Instituto.",
        "Kellogg llegó a exigir los datos. Y dijo el nombre de ella. No tuvo que hacer más.",
        "Un vecino propuso entregarla, para que se los sacaran a ella, y no a ellos. El correo del pueblo lo había reparado Jacqueline. Lo usaron para mandarle mensajes de odio.",
        "Su papá la encerró en casa para protegerla. Y cuando por fin supo dónde podían estar los datos, corrió a buscarlos. Los sintéticos ya estaban adentro. No dejaron a nadie. Ella sigue ahí, en esa oficina.",
        "[deadpan] A Kellogg le mataron a su esposa y a su hija. Sabía perfectamente lo que estaba haciendo.",
    ]},
    {"id": "p1", "frases": [
        "Número uno. El Maestro.",
        "Fallout uno. Debajo de una catedral vive algo que antes fue un médico. Se llamaba Richard Grey. Cayó en una cuba de virus, y salió convertido en carne, en máquina, y en varias voces a la vez.",
        "Y creyó entenderlo todo. La humanidad se mata porque somos distintos. Su solución se llamaba la Unidad: una sola raza, de supermutantes. Sin guerras. El que no quisiera, podía vivir, pero sin tener hijos. El que se resistiera, moría.",
        "Puedes llenarlo de balas. O puedes enseñarle un informe: sus mutantes son estériles. Su raza perfecta se acaba en una generación.",
        "No te cree. Te llama mentiroso. Entonces le dices: pregúntales a ellas. Y pregunta. Oye lo que contesta.",
    ]},
    {"id": "p1b", "pre": 17.8, "frases": [
        "Fue una locura, dice. Ahora lo veo. No hay esperanza. Váyanse, mientras ustedes todavía la tengan. Y enciende la bomba, con él adentro.",
        "[deadpan] Quince malvados. Y el peor de todos, fue el único que se dio cuenta.",
    ]},
    {"id": "cierre", "frases": [
        "Dime en los comentarios a cuál le perdonarías la vida. Sebaz escribió que esta radio informa, y que te acompaña. Sebaz, hoy te acompañé con quince monstruos. De nada.",
        "Y si te gustan los malvados con corona, o con alas, pásate por Crónicas de Tamriel, nuestro canal hermano. Te lo dejo aquí al final.",
        "[deadpan] Esto fue Radio Yermo. Suscríbete. Y si una viejita te renta un cuarto muy barato, revisa la caja fuerte.",
    ]},
]

# ------------------------------------------------------------------ filtro de radio (modo B, nucleo/voz_fx.py → mezcla)
VOZ_FX_DEFECTO = "tinte"                     # los datos: narrador cerca del micrófono con un toque de radio
VOZ_FX = {"intro_2": "radio+sintonia", "subs_0": "radio+sintonia", "subs_1": "radio", "p1b_1": "radio", "cierre_2": "radio+sintonia"}
for _e in ESCENAS:                            # el remate de cada puesto sale por la radio del Yermo (p1 remata en p1b)
    if _e["id"].startswith("p") and _e["id"][1:].isdigit() and _e["id"] != "p1":
        VOZ_FX[f"{_e['id']}_{len(_e['frases']) - 1}"] = "radio"
