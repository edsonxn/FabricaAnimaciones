# -*- coding: utf-8 -*-
"""Starship vuelo 16: qué pasó con la DOBLE captura. 7.º largo de T Menos Cero (`t_menos_cero`). Segunda parte de `starship_vuelo16` (previa).
Kit LÍNEA 3D + video real de la retransmisión. Voz ElevenLabs «Alberto Rodríguez». Datos: `datos.md`.
Escenas FIJAS (ya ocurrido el 21-dic): intento, segundo, motor, cuarta, relevo, orbita, futuro.
Escenas POST (resultado de la nave): gancho, regreso, captura, cierre: se AÑADEN con ids propios."""

TITULO = "Starship vuelo 16: qué pasó con la DOBLE captura"
ARCHIVO = "starship_vuelo16_captura"
ESTILO_VISUAL = "documental"
DURACION = None
BPM = 240
GAP = 0.42
SUBTITULOS = False
MEZCLA = dict(musica=-24.0, sfx=-22.0, fx=-17.0)
VOZ = dict(motor="elevenlabs", voice_id="l1zE9xgNpUTaQCZzpNJa", modelo="eleven_v4_turbo", idioma="es", tomas=1,
           stability=0.5)

_FIJAS = {
    "intento": [
        "El domingo veinte de diciembre no despegó. Faltaban unos veintiún minutos cuando una fuga en la plataforma, no en el cohete, canceló el lanzamiento.",
        "Al día siguiente, la cuenta sí llegó a cero.",
        "Poco después de las tres de la tarde, treinta y tres motores levantaron de Texas un cohete de ciento veinticuatro metros.",
    ],
    "segundo": [
        "Al propulsor anterior no le alcanzó el combustible para volver a la torre. Así que este llevaba un cambio diminuto.",
        "Apagar casi todos sus motores un segundo antes.",
        "Parece nada. Pero con treinta y tres motores a toda potencia, un segundo son veinticinco toneladas de combustible.",
        "La nave encendió sus motores y se separó en caliente. El propulsor dio media vuelta sobre el golfo de México.",
        "Aquí fue donde se arruinó el vuelo quince: el encendido de regreso se cortó antes de tiempo. Esta vez terminó completo.",
    ],
    "motor": [
        "El propulsor cayó de cola, más rápido que el sonido, de regreso a la torre.",
        "A los seis minutos tenía que encender trece motores para frenar. Encendieron doce.",
        "Uno de los tres motores del centro no arrancó. Y los del centro son los que lo sostienen al final, cuando casi está quieto en el aire.",
        "La computadora no canceló. Escogió un motor sano del anillo de en medio y lo dejó trabajando en lugar del que faltaba.",
        "Bajó con cinco motores, y en los últimos segundos se quedó con solo dos. Así se metió entre los brazos, y la torre los cerró.",
        "Seis minutos y medio después de despegar, estaba de vuelta en el mismo lugar.",
    ],
    "cuarta": [
        "La torre ya había atrapado tres propulsores, pero el último fue en marzo de dos mil veinticinco. Y todos eran de la primera versión.",
        "Este es el primero de la tercera: más alto y con más combustible.",
        "Y llegó después de una mala racha: los cuatro vuelos anteriores de dos mil veintiséis perdieron su propulsor.",
    ],
    "relevo": [
        "Pero la torre no podía descansar. Tenía otra cita al día siguiente.",
        "Más o menos una hora después, los brazos bajaron el propulsor a la plataforma, y en la noche se lo llevaron al hangar.",
        "Al amanecer, la niebla se levantó sobre una torre vacía.",
    ],
    "orbita": [
        "Mientras tanto, la nave cuarenta y tres hacía su parte. Un solo motor, unos veinte segundos, y quedó en órbita.",
        "Por una ranura soltó veinticuatro satélites Starlink, uno tras otro, como dulces de un dispensador.",
        "Tres llevaban cámaras. Y su primer trabajo fue voltear a ver a la nave que los acababa de soltar.",
        "Le revisaron el escudo térmico desde afuera, porque de ese escudo dependía el regreso.",
        "Después, casi un día dando vueltas a la Tierra. Y en tres puntos del viaje, la misma pregunta: ¿sigue, o la mandamos al mar?",
        "En el primer control, cerca de Hawái, la nave sigue su camino. En el segundo, frente a las costas de Chile, todo está bien y sigue adelante. Y en el tercero, otra vez cerca de Hawái, la nave sigue rumbo a la torre.",
    ],
    "futuro": [
        "Lo que viene ya está en Florida. El propulsor veinticuatro hizo su primera prueba de carga en la plataforma treinta y nueve A, la misma de las misiones Apolo.",
        "Todavía le faltan sus motores, y la nave que irá encima sigue en Texas. Ese despegue no llegará antes de finales de enero.",
        "Y después viene algo que nadie ha intentado: juntar dos Starship en órbita y pasar combustible helado de una a la otra.",
        "Sin eso, Starship no sale de las cercanías de la Tierra. Con eso, puede ir a la Luna, que es para lo que la contrató la NASA.",
    ],
}
_POST = {      # resultado comprobado el 22-dic 13:51 (datos.md § RESULTADO)
    "gancho": [
        "En menos de veinticuatro horas, una misma torre en Texas atrapó en el aire las dos mitades de un cohete.",
        "Primero cayó el propulsor. Al día siguiente, la nave, que venía de dar vueltas a la Tierra.",
        "Nunca se había recuperado completo un cohete que llegara a la órbita. Y eso que, en la primera captura, uno de los motores que debían frenar la caída no encendió.",
    ],
    "regreso": [
        "Para volver, la nave se puso de cola y encendió un solo motor durante diez segundos. Con eso bastó para empezar a caer.",
        "Unos treinta y cinco minutos después tocó el aire, a veintiséis mil kilómetros por hora, de panza y con el escudo por delante.",
        "La protegen del calor casi diecinueve mil losetas. En la primera revisión, solo faltaban dos.",
        "Cruzó el norte de México y el sur de Texas frenando con puro aire, sin un solo motor encendido.",
        "Sus cámaras vieron pasar la península de Baja California y, siete minutos después, la costa del golfo de México.",
    ],
    "captura": [
        "A un kilómetro del suelo todavía caía acostada. Entonces encendió tres motores y se puso de pie.",
        "Apagó uno, bajó con los otros dos hasta quedar entre los brazos, y los brazos la sostuvieron.",
        "Veintidós horas y media después de despegar, la nave estaba de vuelta en la misma torre.",
        "Visto por partes: cae de panza para que el aire la frene, y en unos segundos pasa de acostada a parada. Primero con tres motores, luego con dos, y al final con uno.",
        "En noviembre ya habían atrapado una nave, pero ese día perdieron el propulsor. Las dos mitades en el mismo vuelo, eso nunca había pasado.",
    ],
    "cierre": [
        "El lunes, el propulsor. El martes, la nave. El cohete completo está de vuelta en el lugar de donde salió.",
        "Ahora falta lo que de verdad lo hace barato: cargarlo de combustible y volver a lanzarlo.",
        "¿Qué te parece más difícil: atrapar un propulsor con un motor menos, o una nave que viene del espacio? Cuéntamelo en los comentarios.",
        "Y suscríbete, porque el próximo sale de Florida y aquí vamos a seguir la cuenta.",
    ],
}

_ORDEN = ["gancho", "intento", "segundo", "motor", "cuarta", "relevo", "orbita", "regreso", "captura", "futuro", "cierre"]
_TODAS = {**_FIJAS, **_POST}
ESCENAS = [{"id": i, "frases": _TODAS[i], "pre": 0.5, "post": 0.5} for i in _ORDEN if i in _TODAS]
TRANSICIONES = [("continua", 0.5)] * (len(ESCENAS) - 1)

LYRIA = dict(
    estilo="Cinematic space-launch underscore: deep pulsing analog synth bass, ticking countdown percussion, wide airy pads, "
           "minimal and precise like a rocket launch webcast, instrumental only, no vocals.",
    escenas={"gancho": ("bold opening", 8), "intento": ("curious", 6), "segundo": ("tense", 7), "motor": ("driving", 8), "cuarta": ("tense", 8),
             "relevo": ("release", 5), "orbita": ("wide, floating", 5), "regreso": ("building", 7), "captura": ("epic peak", 9),
             "futuro": ("hopeful", 5), "cierre": ("warm, epic", 7)},
    tramos=[(["gancho", "intento", "segundo"], "biblioteca"), (["motor", "cuarta"], "biblioteca"), (["relevo", "orbita"], "biblioteca"),
            (["regreso", "captura"], "biblioteca"), (["futuro", "cierre"], "biblioteca")])

SFX_ELEVEN = {
    "hud": dict(prompt="Short soft digital interface beep, mission control telemetry readout, clean and quiet", seg=0.5, variantes=4),
    "tic": dict(prompt="Very short soft digital tick, a data row appearing on a screen", seg=0.3, variantes=3),
    "whoosh": dict(prompt="Deep smooth cinematic whoosh, camera pulling far away", seg=1.3, variantes=3),
    "brazos": dict(prompt="Giant mechanical steel arms closing on a launch tower: hydraulic whine and heavy metal clank", seg=2.5),
    "toque": dict(prompt="Huge metal rocket settling onto steel arms: deep metallic thud and creak, engine hiss fading", seg=2.5),
    "pulso": dict(prompt="Low cinematic sub bass hit with short reverb tail, dramatic title impact", seg=2.0),
}
