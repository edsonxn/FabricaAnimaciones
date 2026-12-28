# -*- coding: utf-8 -*-
"""VIDEO DEMO DEL CURSO «Videofábrica IA» (D:\\CursoFabrica). NO VA A NINGÚN CANAL: no se sube, no se programa, no entra
al panel de publicados. Animación 2D de curiosidades, plana y limpia (tipo Kurzgesagt), SIN mascotas ni nada que
identifique a un canal nuestro (nada de kuri, ni pájaro de sol_apagado). 16:9, ~2:15, voz clonada de Edson (cuenta 4).

Una clase por escena en escenas.py (mismo paisaje para intro, cielo y cierre); transiciones suaves entre escenas.

DATOS VERIFICADOS (15-dic-2026):
- La luz del Sol parece blanca pero trae todos los colores; un prisma la separa (Newton, Opticks, 1704; experimentos 1666).
- Longitudes de onda: rojo ≈ 620-750 nm («unos setecientos»), azul ≈ 450-495 nm («unos cuatrocientos cincuenta»).
- El aire es ≈ 78 % nitrógeno y 21 % oxígeno; una molécula de N2 mide ≈ 0,3 nm → «más de mil veces más pequeñas» que 450 nm.
- Dispersión de Rayleigh ∝ 1/λ⁴: (700/450)^4 = 5,86 → «casi seis veces más que el rojo».
- Por qué no violeta: el Sol emite menos violeta que azul y el ojo es mucho menos sensible al violeta
  (conos; NOAA/SciJinks, Met Office). (No se dice lo de la absorción en la alta atmósfera: discutible.)
- Masa de aire en el horizonte ≈ 38 veces la del cenit (Kasten y Young, 1989) → «casi cuarenta veces más aire».
- Luna: sin atmósfera, cielo negro de día (NASA). Marte: polvo fino → cielo de día color caramelo y atardeceres
  azulados (NASA/JPL, Curiosity 2015).
- John William Strutt, lord Rayleigh, 1871: «On the light from the sky, its polarization and colour», Phil. Mag.
"""

TITULO = "Por qué el cielo es AZUL y no violeta"
ARCHIVO = "curso_cielo2"
ESTILO_VISUAL = "curso2d_kurz"
DURACION = None
BPM = 100
SUBTITULOS = False
VOZ = dict(motor="elevenlabs", voice_id="3QkWPKtPhtG7qje5lcqN",
           por_cuenta={4: "3QkWPKtPhtG7qje5lcqN"},
           modelo="eleven_v4_turbo", idioma="es", tomas=1, stability=1.0, style=0.0,
           sin_etiquetas=("laugh", "amused", "warm", "serious", "calm", "whisper", "excit"))
FONETICA = {}
MEZCLA = dict(musica=-21.5, sfx=-22.5)
TRANSICIONES = [("zoom_suave", 0.8), ("zoom_suave", 0.8), ("fundido", 0.7), ("iris", 0.8), ("fundido", 0.7),
                ("paneo", 0.8), ("fundido", 0.8)]
MUSICA = {
    "intro": dict(sabor="espacio"),
    "luz": dict(sabor="esperanza"),
    "aire": dict(sabor="tension"),
    "cielo": dict(sabor="esperanza", raiz=43),
    "violeta": dict(sabor="vacio"),
    "atardecer": dict(sabor="esperanza", raiz=38),
    "mundos": dict(sabor="espacio", raiz=40),
    "cierre": dict(sabor="esperanza"),
}

ESCENAS = [
    {"id": "intro", "pre": 0.4, "frases": [
        "Mira hacia arriba en un día despejado: el cielo es azul.",
        "Pero la luz que nos manda el Sol es blanca. ¿De dónde sale tanto azul?",
    ]},
    {"id": "luz", "frases": [
        "Si pasas esa luz blanca por un prisma, se abre en todos los colores del arcoíris.",
        "Cada color es una onda, y lo único que cambia es su tamaño.",
        "El rojo tiene ondas largas, de unos setecientos nanómetros. El azul, ondas cortas, de unos cuatrocientos cincuenta.",
    ]},
    {"id": "aire", "frases": [
        "Ahora, el aire. Está hecho sobre todo de nitrógeno y oxígeno: moléculas más de mil veces más pequeñas que esas ondas.",
        "Cuando la luz choca con ellas, una parte sale rebotada en todas direcciones. Eso se llama dispersión.",
        "Y aquí está el truco: las ondas cortas rebotan muchísimo más que las largas.",
        "El azul se dispersa casi seis veces más que el rojo.",
    ]},
    {"id": "cielo", "frases": [
        "Así que el azul rebota de molécula en molécula hasta llenar todo el cielo, y te llega desde cualquier lado al que mires.",
        "El rojo y el amarillo, en cambio, pasan casi derecho.",
        "Por eso el cielo se ve más azul justo encima de ti, y más pálido cerca del horizonte.",
    ]},
    {"id": "violeta", "frases": [
        "Entonces, ¿por qué no es violeta? El violeta tiene ondas todavía más cortas.",
        "Pero el Sol manda menos violeta que azul, y tus ojos lo captan mucho peor.",
        "Tu cerebro mezcla todo eso, y el resultado es este azul.",
    ]},
    {"id": "atardecer", "frases": [
        "Al atardecer, la luz entra de lado y cruza casi cuarenta veces más aire.",
        "En un camino tan largo, el azul se dispersa y se pierde antes de llegar a ti.",
        "Lo que sobrevive son los naranjas y los rojos.",
    ]},
    {"id": "mundos", "frases": [
        "En la Luna no hay aire, así que su cielo es negro incluso de día.",
        "Y en Marte pasa al revés: el polvo pinta el día color caramelo, y los atardeceres, de azul.",
    ]},
    {"id": "cierre", "post": 1.2, "frases": [
        "Lord Rayleigh lo explicó en mil ochocientos setenta y uno.",
        "Así que cada vez que veas el cielo azul, estás viendo luz del Sol rebotando en el aire.",
    ]},
]
