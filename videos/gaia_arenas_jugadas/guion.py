# -*- coding: utf-8 -*-
"""VERSIÓN 2 (22-dic-2026) HORIZONTAL de Gaia Eterna: sus mejores jugadas de Solo Shuffle (Sacerdote Disciplina) explicadas
para quien NUNCA ha jugado arena, comentadas por ELLA (voz clonada). Hilo: EL BOTÓN DEL TRINKET (uno lo tira, otro muere sin
él, otro lo usa perfecto y otro muere con él guardado). La v1 vertical está en `_v1/`.
El montaje vive en `montar_v2.py` (gameplay 16:9 + lupa de vida + telestrador + repeticiones del Kit Atlas).

DATOS leídos cuadro por cuadro en los marcos de arena (22-dic; s = segundo del clip en segmentos/clips/):
  j5 (B 50+s)   Jw controlado con 4.0 s en s=8.0; gasta el trinket en s≈8.9 con 1292 mil (vida llena) y 3 s de control por delante.
  j3 (B 203+s)  rana de Gaia hasta s≈11.5; Jw 617 mil (s 9) → 447 (13) → 267 (18) → 34 (19) → muerto (19.7), trinket gastado (1:35).
                Vibrationz NO estaba controlado en s=9.5 (la v1 leyó mal el rastreador de DR); lanza Ola de sanación en 11-13.4 y
                queda controlado 4.9 s desde s=13.5.
  error (B 431+s) aliados = Gaia + Jw + Kåpucchi; RIVALES = Hagarth, Peanutmage, Vibrationz (la v1 los pintó al revés).
                Aviso rojo desde s≈8.5; Sanación relámpago 8.75-9.55 ✔, 9.6-10.45 ✔, 10.5-11.15 ✖ («No conseguido»: muere en 11.2 con ~0.2 s por lanzar).
                Jw 26 % (s 8) → 18 (9) → 13 (10) → 6 (11) → muerto (12).
  j2 (B 512+s)  maga 516 mil (6.4) → 339 (9.7) → 246 (10.3) → 159 (11.5, 14 %); el chamán gasta su trinket en s≈11.7 y en
                s=11.9 la maga tiene 816 mil (74 %).
  j1 (C 485+s)  Chonn 1099 mil (4.0) → 699 (8.5) → 753 (10.3) → 347 (11.5) → muerto (12.0) CON su trinket disponible (la v1 decía «sin trinket»: falso).
"""

TITULO = "Me hicieron RANA y aun así GANÉ la arena"
CANAL = "gaia_eterna"
FORMATO = "horizontal"
ESTILO_VISUAL = "compilacion_vertical"
DURACION = None
GAP = 0.35

VOZ = dict(motor="elevenlabs", voice_id="BwV6RplmLHPGm7QVf6II", modelo="eleven_v4_turbo", idioma="es",
           por_cuenta={2: "BwV6RplmLHPGm7QVf6II", 4: "rSJsPLy2zPAYOmKjmoor"},
           referencia="C:/FabricaAnimaciones/videos/gaia_prueba_voz/muestras/19_mezcla_parrafo.mp3",
           tomas=2, stability=0.5)

ESCENAS = [
    {"id": "v2_gancho", "pre": 0.3, "frases": [
        "[amused] Me aturdieron, me durmieron, me convirtieron en rana...",
        "y aun así los mandé al cementerio. Te lo explico como si nunca hubieras pisado una arena.",
    ]},
    {"id": "v2_arena", "frases": [          # toma 3D T0: quién es quién
        "Tres contra tres. En verde, mi equipo. En rojo, los que me quieren matar.",
        "Cada equipo lleva dos que pegan y uno que cura. En el mío, la que cura soy yo.",
        "Y la regla de oro es: apaga a quien cura, y los demás se caen solos. [deadpan] Adivina a quién le pegan todos.",
    ]},
    {"id": "v2_reglas", "frases": [         # gameplay: marcos de vida
        "Estas tres barras son la vida de los rivales. Se vacía una, y ganaste la ronda.",
        "Son seis rondas, y en cada una te cambian de compañeros. El que ahorita me cuida, al rato me persigue.",
    ]},
    {"id": "v2_j5", "frases": [
        "Número cuatro. Aquí estoy aturdida: no puedo mover ni un dedo.",
        "Para eso existe el trinket: un botón que te libera al instante. Pero lo gastas, y son dos minutos sin él.",
        "Ahora mira al guerrero rival. Vida llena, le faltan tres segundos para soltarse... y lo aprieta.",
        "[sarcastic] Tres segundos, amigo. Guárdate ese dato, porque le va a salir carísimo.",
    ]},
    {"id": "v2_j3", "frases": [
        "Número tres, misma ronda. ¿Ves esa ranita? [laughs softly] Soy yo.",
        "Desde arriba. Su guerrero está aquí, en medio, con mi paladín y mi maga encima. Su chamán, el que cura, está a diecisiete metros. [deadpan] Y su gran idea fue... volverme rana.",
        "Cuando por fin quiere curarlo, mi equipo lo apaga: cinco segundos sin poder hacer nada.",
        "Mira la barra del guerrero. Baja, baja... ¿y el botón? Gastado. Adiós.",
    ]},
    {"id": "v2_error", "frases": [
        "[sighs] Para ser justa, ahora me toca a mí. Otra ronda, y ese mismo guerrero ya es mi compañero.",
        "Le queda una cuarta parte de la vida, y a mí me toca salvarlo.",
        "Desde arriba se ve clarito: está a dieciséis metros, y el pilar no me tapa nada. Lo tengo enfrente. [deadpan] El problema... fui yo.",
        "Quise curarlo... caminando. Y el juego me regañó en rojo: no puedes hacer eso en movimiento.",
        "Ya quieta, le lancé tres curas. Entraron dos. A la tercera le faltó un suspiro... y se me fue. Ahí tocaba algo instantáneo. Anotado.",
    ]},
    {"id": "v2_j2", "frases": [
        "Número dos. Esto se llama Penitencia definitiva: subo volando y disparo luz como metralleta.",
        "Fíjate en la maga rival: media vida... una cuarta parte... catorce por ciento.",
        "Un golpecito más y se acaba. Pero su chamán, que estaba controlado, aprieta su botón...",
        "[sarcastic] y en un parpadeo, la maga vuelve con tres cuartos de vida. Así sí se usa, amigo guerrero.",
    ]},
    {"id": "v2_j1", "frases": [
        "Y el número uno. Cambiamos de arena: Ruinas de Lordaeron. El objetivo es este monje.",
        "Desde arriba: yo, en el aire, disparando. El monje, allá abajo, con mi compañero encima. [sarcastic] ¿Y su sanador? Ni en la foto.",
        "Todavía le queda más de la mitad... un tercio... y se acabó.",
        "Y fíjate en su botón: ahí sigue, nuevecito. [amused] Es de los que guardan las pociones para el jefe final.",
        "Ronda ganada en treinta y siete segundos.",
    ]},
    {"id": "v2_cierre", "frases": [
        "Al final: tres ganadas, tres perdidas, y cuatro puntos más. ¿Empate? Yo le digo victoria moral.",
        "Si te llevas algo de aquí: el botón no se tira, y las curas lentas no se lanzan caminando.",
        "[amused] ¿Cuál jugada te gustó más? Dímelo en los comentarios, y suscríbete, que la rana promete volver.",
    ]},
]

MEZCLA = dict(musica=-22.0, sfx=-20.0)
SUBTITULOS = False
ALIAS_QA = {"trinquet": "trinket", "trinke": "trinket", "ciclon": "ciclon", "sufle": "shuffle", "shufle": "shuffle"}
# colas medidas: bajan solas a -76…-90 dB y Whisper oye la última palabra (la frase termina hablando)
TAIL_MAX_POR_FRASE = {"v2_error_4": 1.5, "v2_j3_3": 2.0}
