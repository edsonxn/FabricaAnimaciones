# -*- coding: utf-8 -*-
"""Qué pasa DENTRO de la botella al volar el CORCHO — largo HORIZONTAL de Kuriox (~5:30), ESTRENO DEL KIT 2.5D (acuarela en capas
con cámara 3D: nucleo/acuarela25d.py + nucleo/ambientes25d.py) con la vara de calidad §R75.

Por qué (22-dic): una sola pregunta «¿qué pasa DENTRO…?» = lo que mejor retiene en Kuriox (chicle 43,5 %, oxígeno 57,7 %; listas
23-28 %); fuera, el mito de la cucharita en el cava hizo 111 302 vistas en un canal de 200-1 350. Datos: investigacion.md (la voz
no cita fuentes §R22).

COMENTARIOS (§R18, §R46, §R50, §R74; ≤ 10 días al 22-dic; ninguno usado antes). Todos de BXen_8Px3-4 salvo Fate (N302b6sDWe0):
  agradecimientos (4):
    @649koki                        UgwaTFxWRPGQFQ2VdTt4AaABAg  18-dic «lo unico k servia era como municion»
    @miguelangelzenteno8564         UgwExSMI6p5ZUhlsQBB4AaABAg  18-dic «era para afilar espadas!!»
    @rhinox0077                     UgzmHmQfTn_zyUxO2LJ4AaABAg  17-dic «ahora que quiera conquistar Francia…»
    @Charlie_bullet_marques         UgyoK-rSyj_1fvBZY6x4AaABAg  21-dic «Servirá para remover tatuajes??»
  críticas con burla (3):
    @BrauliodeJesusDelpinoPuente    UgyUuQPJ5lt2R2lcqB14AaABAg  21-dic «Y LO VIENE A DECIR AHORA… CUANDO CASI NI SE USA»
    @raulpescio                     UgzLJmlThNi9FN5H_lB4AaABAg  21-dic «con escupitajo mojada es excelente…»
    @fatecallezno7306               Ugzo5RVHmTmFTB_cDxN4AaABAg  20-dic «no he visto ninguna butaca de color rojo…»
"""

TITULO = "Qué pasa DENTRO de la botella al volar el CORCHO"
ARCHIVO = "corcho_botella"
ESTILO_VISUAL = "documental"      # escenas que dibujan el cuadro entero (acuarela 2.5D; docs/estilo_kuriox_caricatura.md)
DURACION = None
BPM = 88
GAP = 0.3
FPS = 24                          # la tinta «hierve» a 12 fps (en dos)
# Voz del canal desde el 8-dic (Marto). Corchetes suaves: nunca susurros ni excitado.
VOZ = dict(motor="elevenlabs", voice_id="ojGau167OE7nUATM1xDa", modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=0.5,
           sin_etiquetas=("whisper", "excit"))
FONETICA = {}
ALIAS_QA = {"curie": "kuri", "kurri": "kuri", "curi": "kuri", "coki": "koki", "coqui": "koki", "feit": "fate", "rinox": "rhinox",
            "champagne": "champaña", "champan": "champán"}
MEZCLA = dict(musica=-22.0, sfx=-24.0, fx=-9.0)
SUBTITULOS = False
MUSICA = {}
# 22-dic: la toma remata fuerte en «dos días» y luego decae limpia a -91 dB (medido): no está cortada, CER 0.
TAIL_MAX_POR_FRASE = {"cuchara_1": 1.2}

# Música de la biblioteca (22-dic; piezas nunca usadas en otro video salvo WND, y ninguna de chile_picante/chicle/borratintas):
#   tramo 1 mariquitas_casa__lyria_tramo1 · tramo 2 doce_animales__lyria_tramo6 · tramo 3 arana_techo__lyria_tramo4_con_silencio
LYRIA = dict(
    estilo="Playful hand-made animated storybook score: pizzicato strings, marimba, felt piano, light brushes. Sparse, low in the mix for a narrator. Instrumental only.",
    escenas={
        "gancho": ("Curious festive question, tension of something about to burst.", 4),
        "dentro": ("Micro-world wonder, then an old cellar with a comic scare.", 4),
        "pop": ("The pop, slow motion wonder, cold and blue.", 5),
        "ojo": ("Careful and cheeky.", 4),
        "copa": ("Bubbly, tickly groove.", 4),
        "cuchara": ("Mock-serious lab test.", 4),
        "cierre": ("Warm and playful goodbye, short final chord.", 3),
    },
    tramos=[(["gancho", "dentro"], "Begin softly."), (["pop", "ojo"], "Same instrumentation."), (["copa", "cuchara", "cierre"], "Fade out at the end.")],
)
TRANSICIONES = [("continua", 0.3)] * 7    # plano secuencia: los cambios los dibuja escenas.py

ESCENAS = [
    {"id": "gancho", "pre": 0.4, "frases": [
        "Dentro de esta botella hay como tres veces más presión que en la llanta de tu coche. [short pause] Y lo único que la detiene es un corcho... y un alambre.",
        "Y cuando ese corcho sale, durante un parpadeo, el gas del cuello se enfría casi hasta el récord de la Antártida.",
        "¿Qué está pasando ahí dentro? Kuri se va a meter a verlo.",
        "Y al final vas a saber por qué la cucharita en el cuello... lleva toda la vida tomándote el pelo.",
    ]},
    {"id": "dentro", "frases": [
        "Mira el líquido. Sidra, cava, champán: parece tranquilo, pero está repleto de gas escondido. Disuelto, como el azúcar en el café.",
        "¿De dónde sale? En el cava y en el champán, de unas levaduras encerradas con azúcar. Comen, sueltan gas... y no hay salida. En muchas sidras se mete a presión, como al refresco.",
        "En una botella de champán hay unos cinco litros de gas. Son casi siete botellas llenas de puro gas, apretadas dentro de una.",
        "Y todo eso empuja el corcho con más de diez kilos. Por eso lleva esa jaulita de alambre: no es adorno, es la cárcel.",
        "En el siglo diecinueve, las botellas reventaban solas en la bodega, y los trabajadores entraban con careta de alambre.",
    ]},
    {"id": "pop", "frases": [
        "Ahora sí: fuera el alambre... [short pause] y pop. Vamos a verlo en cámara lenta.",
        "El corcho sale a casi cuarenta kilómetros por hora si la botella está fría. Y a casi cincuenta y cinco si la dejaste tibia.",
        "Koki nos escribió que la goma azul solo le servía como munición. Gracias, Koki: tu goma acaba de perder el puesto.",
        "Pero el corcho es lo de menos: se lleva apenas el cinco por ciento de la energía. Detrás sale el gas, más rápido que el sonido, con ondas de choque, como el escape de un cohete.",
        "Y al estirarse de golpe, se congela. [short pause] Pasa de veinte grados... a casi noventa bajo cero.",
        "Una parte se vuelve hielo seco, en cristales tan chiquitos que la nube sale azul. Azul por lo mismo que el cielo. Y si la botella está fría, sale blanca.",
        "Fate nos escribió que no ha visto una butaca roja en ninguna parte. Calma, Fate: una nube azul en una botella tampoco la habías visto, y mira.",
    ]},
    {"id": "ojo", "frases": [
        "Ojo, y nunca mejor dicho: de la botella a tu cara, el corcho tarda menos de cinco centésimas de segundo. No te da tiempo ni de parpadear.",
        "Así que ábrela bien fría, inclinada a cuarenta y cinco grados y sin apuntarle a nadie. Una mano en el corcho, con un trapo... y lo que giras es la botella.",
        "El corcho tiene que suspirar, no tronar.",
        "Braulio nos reclamó que lo de la goma se lo venimos a decir ahora, cuando casi ni se usa. Pues esta vez te avisamos antes, Braulio. Si te da el corcho, ya no es culpa nuestra.",
        "¿Y los que la abren con un sable? No cortan nada. El golpe rompe el borde del cuello, y la presión hace el resto.",
        "Miguel Ángel nos contó que para él la goma azul era para afilar espadas. Gracias, Miguel Ángel: para esto, ni filo hace falta.",
    ]},
    {"id": "copa", "frases": [
        "Ya está servida. ¿Ves esos hilitos de burbujas? No nacen del vidrio. [short pause] Nacen de una pelusa.",
        "Son fibras de trapo o de polvo, huecas como un popote, con una bolsita de aire adentro. El gas se mete, la bolsita crece y suelta una burbuja. Y otra. Hasta treinta por segundo.",
        "Raúl nos escribió que la goma, mojada con un escupitajo, es excelente. [short pause] Muy bien, Raúl. El día del brindis, la copa la limpia otro.",
        "Si dejas la copa quieta, salen como un millón de burbujas. Al reventar arriba, lanzan gotitas... y esas son las cosquillas en la nariz.",
        "¿Y por qué no hay que agitarla? Porque llenas el líquido de burbujitas, y cada una es una puerta de salida. Al abrir, sale todo de golpe.",
    ]},
    {"id": "cuchara", "frases": [
        "Y ahora sí, la cucharita. Dicen que si la cuelgas en el cuello, el gas no se escapa.",
        "En mil novecientos noventa y cuatro lo midieron en la mera región de Champaña: botellas abiertas, botellas con cuchara de plata, con cuchara de acero, y botellas bien tapadas. Y a esperar dos días.",
        "Las abiertas perdieron la mitad de la presión. Las de la cuchara... [short pause] también la mitad. Las tapadas, solo una décima parte.",
        "La cuchara no hace nada. El mérito era del refri: el líquido frío suelta el gas más despacio.",
        "Rhinox nos contó que, si quiere conquistar Francia, ya puede usar su goma azul. Gracias, Rhinox. Pero lleva un tapón: allá ya saben lo de la cuchara.",
    ]},
    {"id": "cierre", "post": 1.5, "frases": [
        "Entonces: mucho gas escondido, un corcho que lo aguanta, un frío de la Antártida que dura un parpadeo... y una cuchara que no sirve para nada.",
        "Charlie nos preguntó si la goma azul servirá para quitar tatuajes. No, Charlie. Pero gracias por preguntar antes de probar.",
        "Cuéntanos: [short pause] ¿en tu casa ponían la cucharita? ¿Y dónde acabó el último corcho?",
        "Suscríbete, y compártelo con quien todavía guarda las burbujas con una cuchara.",
    ]},
]
