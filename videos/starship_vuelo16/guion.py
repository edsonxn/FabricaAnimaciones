# -*- coding: utf-8 -*-
"""El vuelo 16 de Starship: la DOBLE captura, en 3D (~13-14 min, horizontal). 6.º largo del canal T Menos Cero (`t_menos_cero`).
Kit LÍNEA 3D (`nucleo/linea3d.py` + `linea3d_starship.py`) + video REAL de SpaceX y medios con capas encima + 3 animaciones nuevas
(`nuevas.py`: marcador de capturas, reloj de 22 horas, lo que se tira). Voz ElevenLabs «Alberto Rodríguez». Sin subtítulos quemados.

Datos y fuentes: `datos.md` (investigación del 19-dic-2026; línea de tiempo OFICIAL de SpaceX leída de
content.spacex.com/api/spacex-website/missions/starship-flight-16). Lista NO DECIR en datos.md § 6.
  - Vuelo 16: dom 20-dic-2026, ventana de 75 min desde las 15:00 CT (= 15:00 CDMX), Pad 2 de Starbase. B23 + S43 (V3).
    24 Starlink V3 (3 con cámaras). Meta oficial: «first full recovery of an orbital launch system». 2.º intento de doble captura.
  - Cambios tras el vuelo 15: más combustible de reserva para el regreso y el aterrizaje del propulsor; MECO 1 s antes (2:18).
  - T+ oficiales: Max Q 0:58 · MECO 2:18 · separación 2:20 · boostback 2:25-3:02 · aterrizaje/captura del propulsor 6:04-6:29 ·
    SECO 8:08 · inserción 25:56-26:16 · despliegue 34:47-1:15:10 · controles 1:27:36 (Hawái), 7:02:53 (Chile), 20:38:32 (Hawái) ·
    salida de órbita 21:35:27-21:35:37 · entrada 22:10:01 · transónico 22:29:07 · subsónico 22:29:47 · aterrizaje 22:31:51 ·
    giro 22:31:52 · 3→2 22:32:01 · 2→1 22:32:08 · CAPTURA de la nave 22:32:09.
  - Historia: propulsores atrapados = B12 (vuelo 5, 13-oct-2024), B14 (vuelo 7), B15 (vuelo 8), todos V1; vuelo 6 abortado por la
    torre; vuelos 9-14 sin intento; vuelo 15: B22 abortó (poca masa de combustible), S42 atrapada (14-nov-2026, 1.ª nave).
    B14 y B15 volvieron a volar (vuelos 9 y 11). Falcon 9: récord B1067 = 37 vuelos (25-ago-2026) → «más de treinta y cinco».
  - B24 ya está en Florida: será el primero en despegar desde el LC-39A (la plataforma de las misiones Apolo).
PREVIA (cambio del 19-dic tarde): este alias se publica ANTES del despegue (gancho/minuto/riesgos/cierre nuevos);
las escenas POST van a un video aparte (`starship_vuelo16_captura`).
ESCENAS marcadas «# POST» se escriben tras el despegue (ascenso y propulsor) o tras la captura de la nave (gancho, regreso, cierre).
"""

TITULO = "Starship vuelo 16: la DOBLE captura explicada en 3D"
ARCHIVO = "starship_vuelo16"
ESTILO_VISUAL = "documental"     # kit linea3d (3D de líneas blancas sobre negro) + video real con capas
DURACION = None
BPM = 240
GAP = 0.42
SUBTITULOS = False
MEZCLA = dict(musica=-24.0, sfx=-22.0, fx=-17.0)
VOZ = dict(motor="elevenlabs", voice_id="l1zE9xgNpUTaQCZzpNJa", modelo="eleven_v4_turbo", idioma="es", tomas=1,
           stability=0.5)
CER_MAX_POR_FRASE = {"importa_1": 0.08, "minuto_6": 0.03}   # Whisper escribe «Saturno V» y «21 horas» (cifras): tomas oídas correctas

ESCENAS = [
    {"id": "gancho", "frases": [
        "Una torre de lanzamiento va a intentar atrapar dos veces el mismo cohete.",
        "Primero el propulsor, a los seis minutos y medio del despegue. Y casi veintidós horas y media después, la nave.",
        "Si lo logra, será la primera vez que un cohete orbital vuelve completo. La última vez, una de las dos piezas terminó en el mar.",
    ]},
    {"id": "presenta", "frases": [
        "Domingo veinte de diciembre, tres de la tarde, en Starbase, Texas, a pocos kilómetros de la frontera con México.",
        "En la plataforma dos espera el cohete más grande que se ha construido, listo para su vuelo dieciséis.",
        "Abajo, el propulsor Super Heavy número veintitrés, con sus treinta y tres motores Raptor.",
        "Arriba, la nave número cuarenta y tres. Las dos piezas son de la tercera versión de Starship.",
        "Puestas una sobre otra miden unos ciento veinticuatro metros: más que la Estatua de la Libertad con todo y pedestal.",
        "En su bodega viajan veinticuatro satélites Starlink de nueva generación.",
        "Y junto al cohete, la torre con dos brazos gigantes, los palillos, que hoy tienen doble trabajo.",
    ]},
    {"id": "plan", "frases": [
        "Porque esto ya se intentó hace cinco semanas, en el vuelo quince.",
        "Aquella vez, la nave volvió de órbita y la torre la atrapó. Fue la primera nave atrapada de la historia.",
        "Pero el propulsor se quedó corto de combustible, abortó la captura y terminó en el golfo de México.",
        "Así que para este vuelo, SpaceX cambió dos cosas.",
        "El propulsor carga más combustible de reserva para volver.",
        "Y apaga sus motores un segundo antes que la vez pasada, para no gastar esa reserva.",
        "Además, la nave lleva dos satélites menos: veinticuatro en lugar de veintiséis.",
        "El plan es el mismo: el propulsor regresa a los seis minutos y medio, la nave casi un día después.",
        "Y la misma torre tiene que atrapar a los dos.",
    ]},
    {"id": "minuto", "frases": [
        "Así va a ser el día, minuto a minuto, según el plan de SpaceX.",
        "Casi al minuto de vuelo, el cohete pasa por el punto de máxima presión del aire.",
        "A los dos minutos y dieciocho segundos, el propulsor apaga casi todos sus motores, y la nave enciende los suyos para separarse en caliente.",
        "El propulsor da media vuelta, enciende motores para regresar, y a los seis minutos y veintinueve segundos debería estar en los brazos de la torre.",
        "La nave sigue subiendo. Apaga motores a los ocho minutos, y a los treinta y cinco empieza a soltar los veinticuatro satélites; tres llevan cámaras para revisar su escudo térmico.",
        "Luego pasa casi un día dando vueltas a la Tierra, con tres revisiones antes de volver: sobre Hawái, sobre Chile y otra vez sobre Hawái.",
        "Si todo está sano, a las veintiún horas y media enciende un motor diez segundos para salir de órbita.",
        "Entra a la atmósfera envuelta en plasma, cae de panza frenando contra el aire, y al final se pone de pie.",
        "Pasa de tres motores a dos, de dos a uno, y a las veintidós horas, treinta y dos minutos y nueve segundos, la torre debería cerrar los brazos otra vez.",
    ]},
    {"id": "historial", "frases": [
        "Atrapar un propulsor con una torre no es nuevo. Lo nuevo es hacerlo con este.",
        "La primera vez fue en octubre de dos mil veinticuatro, en el vuelo cinco: el propulsor doce, atrapado al primer intento.",
        "Un mes después, en el vuelo seis, la propia torre canceló la captura, y el propulsor trece terminó en el mar.",
        "En los vuelos siete y ocho, los propulsores catorce y quince volvieron a los brazos.",
        "Y dos de esos propulsores atrapados despegaron otra vez, en vuelos posteriores.",
        "Luego vinieron seis vuelos seguidos sin intentar ninguna captura.",
        "SpaceX estrenó la tercera versión, más alta y con más combustible, y sus propulsores terminaron en el agua, sin intentar la captura.",
        "El primero de esa nueva versión en intentar volver a la torre fue el veintidós, en el vuelo quince. Y no lo logró.",
        "Y naves atrapadas, solo una: la cuarenta y dos, hace cinco semanas.",
    ]},
    {"id": "importa", "frases": [
        "¿Y por qué tanto empeño en atrapar las dos partes?",
        "El Saturno cinco, el cohete que llevó astronautas a la Luna, se tiraba entero en cada lanzamiento.",
        "El transbordador espacial recuperaba la nave y sus dos cohetes laterales, pero el enorme tanque naranja se perdía en cada vuelo.",
        "El Falcon nueve recupera su primera etapa, y algunas ya volaron más de treinta y cinco veces. Pero la segunda etapa se tira siempre.",
        "Starship quiere que no se tire nada: ni el propulsor, ni la nave.",
        "Para los ingenieros de cohetes, ese es el santo grial: un cohete que se reutiliza entero y rápido, como un avión al que solo se le vuelve a cargar combustible.",
        "Y no es solo cuestión de dinero. La NASA cuenta con una versión de esta nave para llevar astronautas a la superficie de la Luna.",
    ]},
    {"id": "riesgos", "frases": [
        "Pero cualquiera de las dos capturas se puede cancelar hasta el último momento.",
        "Para atrapar un propulsor tienen que cumplirse miles de condiciones, del cohete y de la torre.",
        "Si una sola falla, se cancela y el propulsor se desvía al mar. Así se perdieron el trece y el veintidós.",
        "La nave solo vuelve a la torre si sus sistemas para entrar a la atmósfera y aterrizar están sanos.",
        "Por eso estrena un escudo térmico reforzado: losetas curvas en las juntas y más anclajes para sujetarlas.",
        "Y está el reloj: la ventana dura setenta y cinco minutos. Si el domingo no despega, hay intentos el lunes y el martes; si no, hasta el cuatro de enero.",
    ]},
    {"id": "futuro", "frases": [
        "Y hay otra pieza moviéndose.",
        "En Florida ya espera el propulsor veinticuatro.",
        "Será el primer Starship en despegar desde la plataforma treinta y nueve A, la misma desde la que salieron las misiones Apolo.",
    ]},
    {"id": "cierre", "frases": [
        "Así que el domingo puede pasar algo que nunca se ha logrado: un cohete orbital que vuelve completo a casa.",
        "Cuando la nave vuelva a la torre, lo vamos a reconstruir todo en 3D. Si no quieres perdértelo, suscríbete.",
        "Y cuéntame en los comentarios: ¿crees que esta vez atrapan las dos?",
    ]},
]

for _e in ESCENAS:
    _e.setdefault("pre", 0.5)
    _e.setdefault("post", 0.5)
TRANSICIONES = [("continua", 0.5)] * (len(ESCENAS) - 1)

LYRIA = dict(
    estilo="Cinematic space-launch underscore: deep pulsing analog synth bass, ticking countdown percussion, wide airy pads, "
           "minimal and precise like a rocket launch webcast, instrumental only, no vocals.",
    escenas={e["id"]: ("", 0) for e in ESCENAS},
    tramos=[(["gancho", "presenta", "plan"], "biblioteca"), (["minuto"], "biblioteca"), (["historial", "importa"], "biblioteca"),
            (["riesgos", "futuro", "cierre"], "biblioteca")])

SFX_ELEVEN = {
    "hud": dict(prompt="Short soft digital interface beep, mission control telemetry readout, clean and quiet", seg=0.5, variantes=4),
    "tic": dict(prompt="Very short soft digital tick, a data row appearing on a screen", seg=0.3, variantes=3),
    "whoosh": dict(prompt="Deep smooth cinematic whoosh, camera pulling far away", seg=1.3, variantes=3),
    "brazos": dict(prompt="Giant mechanical steel arms closing on a launch tower: hydraulic whine and heavy metal clank", seg=2.5),
    "toque": dict(prompt="Huge metal rocket settling onto steel arms: deep metallic thud and creak, engine hiss fading", seg=2.5),
    "pulso": dict(prompt="Low cinematic sub bass hit with short reverb tail, dramatic title impact", seg=2.0),
}
