# -*- coding: utf-8 -*-
"""Short VERTICAL de Gaia Eterna (~2 min): sus mejores jugadas de Solo Shuffle (Sacerdote Disciplina) en el Coliseo de
Maldraxxus y las Ruinas de Lordaeron, comentadas por ELLA (voz clonada) con humor: aciertos suyos, errores de los rivales
y un error propio. Datos de `analisis/rotaciones.md` y `analisis/jugadas.json` (leídos de la pantalla; no hay combat log).
El montaje vive en `montar.py` (compilación vertical + telestrador + tomas del Kit Atlas), no en el motor de beats.

Fuentes (E:\\Gaia Eterna\\ARENAS):  B = 2026-12-19 18-31-58.mkv (Maldraxxus)  ·  C = 2026-12-19 18-54-44.mkv (Lordaeron)
"""

TITULO = "Me hicieron RANA y aun así gané la arena"
CANAL = "gaia_eterna"
FORMATO = "vertical"
ESTILO_VISUAL = "compilacion_vertical"
DURACION = None
GAP = 0.35

# Narradora = voz clonada de la dueña del canal: cuenta 2 (original) y cuenta 4 (copia con la misma muestra, 20-dic-2026,
# con el OK del usuario: la 2 quedó en 0 créditos; `_clonar_cuenta4.py`).
VOZ = dict(motor="elevenlabs", voice_id="BwV6RplmLHPGm7QVf6II", modelo="eleven_v4_turbo", idioma="es",
           por_cuenta={2: "BwV6RplmLHPGm7QVf6II", 4: "rSJsPLy2zPAYOmKjmoor"},
           referencia="C:/FabricaAnimaciones/videos/gaia_prueba_voz/muestras/19_mezcla_parrafo.mp3",
           tomas=2, stability=0.5)

# Cada bloque = un tramo del montaje (montar.py lo empata por id con su jugada).
ESCENAS = [
    {"id": "gancho", "pre": 0.3, "frases": [
        "[amused] Me aturdieron, me durmieron, me convirtieron en rana...",
        "y aun así los mandé al cementerio.",
    ]},
    {"id": "arena", "frases": [
        "Esto es Solo Shuffle: seis jugadores, seis rondas, y tus compañeros cambian cada ronda.",
        "Yo soy la sacerdotisa Disciplina. [deadpan] O sea, a la que todos quieren matar primero.",
    ]},
    {"id": "j5", "frases": [
        "Número cuatro. Me aturden y me meten un Ciclón: nueve segundos sin poder jugar.",
        "[sarcastic] ¿Y el guerrero rival? Usa su trinket... con la vida llena.",
        "¿Contra quién, amigo? ¿Contra el aire?",
    ]},
    # j4 (brujo sin trinket) RETIRADA el 20-dic: repetía el chiste del trinket de j5 y con las repeticiones 3D el video pasaba de 2:30.
    {"id": "j3", "frases": [
        "Número tres. Aquí estoy yo... de rana. [laughs softly]",
        "Desde arriba: su chamán, a diecisiete metros y con visión... pero controlado por mi equipo. [deadpan] Ni una cura para su guerrero.",
        "De un millón a cero. Y sin trinket, porque ya lo había gastado dos veces.",
    ]},
    {"id": "error", "frases": [
        "[sighs] Para ser justa, ahora me toca a mí.",
        "Mi guerrero al dieciséis por ciento, y yo queriendo lanzar una cura lenta... caminando.",
        "[deadpan] Llegó medio segundo tarde. Ahí tocaba algo instantáneo. Anotado.",
    ]},
    {"id": "j2", "frases": [
        "Número dos. Penitencia definitiva: subo volando y reparto luz.",
        "El mago al trece por ciento, el druida en rojo...",
        "[sarcastic] y el mago vuelve con vida en un segundo. Claro que sí.",
    ]},
    {"id": "j1", "frases": [
        "Y el número uno. Salgo de un sueño de cinco segundos, despego otra vez...",
        "y el monje, sin trinket y sin curas, se queda abajo.",
        "Ronda ganada en treinta y siete segundos.",
    ]},
    # Frases de las REPETICIONES 3D (van intercaladas por montar.py: error_r dentro de «error», j1_r dentro de «j1»).
    # Comprobadas en el 3D por Gavilán (atlas/render/R1-R3.json, 20-dic) y en cuadros: R2 línea de visión libre; «No puedes hacer eso en movimiento» en B 440.3.
    {"id": "error_r", "frases": [
        "Desde arriba: el pilar no me tapaba nada. Visión limpia a mi guerrero. [deadpan] El problema... fui yo.",
    ]},
    {"id": "j1_r", "frases": [
        "Desde arriba: yo en el aire, el monje abajo con mi compañero encima... [sarcastic] y su sanador, muy ocupado durmiéndome a mí.",
    ]},
    {"id": "cierre", "frases": [
        "Al final: tres ganadas, tres perdidas, y cuatro puntos más.",
        "[amused] ¿Empate? Yo le digo victoria moral. Si quieres la parte dos, suscríbete.",
    ]},
]

MEZCLA = dict(musica=-22.0, sfx=-20.0)
SUBTITULOS = False
ALIAS_QA = {"trinquet": "trinket", "trinke": "trinket", "ciclon": "ciclon", "sufle": "shuffle", "shufle": "shuffle"}
# «Anotado.» cierra la frase con más fuerza que el cuerpo: cola alta por diseño (4 tomas con CER 0, 20-dic)
TAIL_MAX_POR_FRASE = {"error_2": 1.5}
