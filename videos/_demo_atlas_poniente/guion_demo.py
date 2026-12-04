# -*- coding: utf-8 -*-
"""Guion de la DEMO «Páramos de Poniente» del Kit Atlas 3D (3-dic-2026). Voz Remy Eleven (narracion.py).
Datos comprobados en _investigacion.md (lo NO VERIFICADO no entra). La voz no cita fuentes (R22); escritura normal, sin
fonética (R23); corchetes de actuación de v4 sin [whispers]/[excited]/[shouts].
Cada frase lleva al lado qué se VE (toma Atlas o clip real, U13) — el detalle de cada toma está en atlas/tomas.py.
"""

INICIO = 1.6          # la primera frase arranca aquí (el video abre con el mapa M ya en pantalla)

FRASES = [
    # A · mapa M de los Reinos del Este → Poniente sube en losa con su mapa M (U14/U15) + molinos y granjas (U16)
    "Al oeste del Bosque de Elwynn, a un paso de Ventormenta, están los Páramos de Poniente: el granero del reino.",
    # A · tarjeta con VIDEO (U17): campos y molinos de verdad
    "Molinos, granjas de familia y campos hasta el mar. [short pause] O eso eran.",
    # B · zona Poniente (mapa M de la zona): la Granja de Molsen tomada, gólems de la cosecha
    "Hoy los bandidos ocupan la Granja de Molsen, y por los campos rondan gólems de la cosecha que cazan a los propios granjeros.",
    # B · la Plantación de Calabazas de Cejade: el reloj olvidado (ícono de dato en su sitio real)
    "Los Cejade huyeron tan rápido que dejaron atrás el reloj de bolsillo: el regalo de bodas del padre de Verna.",
    # B · la Finca de Saldean y la torre de la Colina del Centinela (sube con polvo); placa de Gryan
    "Solo los Saldean se negaron a irse. [short pause] Y en el centro resiste una torre de piedra: la Colina del Centinela, donde Gryan Mantorrecio armó la Milicia Popular.",
    # B · los campos arden y se salan; la guardia vuelve a Ventormenta (flecha de retirada)
    "La Hermandad quemó los campos y saló la tierra para que nada volviera a crecer. [short pause] Y la guardia de Ventormenta se retiró: le salía demasiado caro.",
    # clip: bandidos Defias con su pañuelo rojo
    "[deadpan] ¿Y quiénes son esos bandidos del pañuelo rojo? Albañiles.",
    # C · mapa de ÉPOCA (regradúa): Ventormenta arrasada; la levantan piedra por piedra
    "La Horda arrasó Ventormenta en la Primera Guerra, y después la Hermandad de los Albañiles la reconstruyó piedra por piedra, con Edwin VanCleef a la cabeza.",
    # C · losas de PERTENENCIA: los nobles contra los albañiles, placa de veredicto; Tiffin
    "Cuando terminaron, los nobles se negaron a pagarles. Hubo un motín, y en los disturbios una piedra mató a la reina Tiffin Wrynn.",
    # C · flecha de Ventormenta a Poniente: el exilio y la venganza
    "[sighs] VanCleef sacó a los albañiles de la ciudad, juró venganza y fundó en Poniente la Hermandad Defias: si el reino no les pagaba, se lo iban a cobrar.",
    # C · Poniente roja: granjeros fuera, minas de oro tomadas, gnolls Zarparrío en sus zonas reales
    "Así que VanCleef echó a los granjeros, se quedó con las minas de oro y contrató a los gnolls Zarparrío para el trabajo sucio.",
    # D · VIAJE (U17): del mapa M a Arroyo de la Luna → mundo real → niebla → clip del pueblo
    "Su guarida está bajo un pueblo fantasma, Arroyo de la Luna: [short pause] las Minas de la Muerte.",
    # E · mapa de la mazmorra (guía) con utilería (U16): túneles, vagonetas, goblins, la puerta
    "Fue la mina de oro más rica de los humanos. Hoy tiene túneles, vagonetas, goblins que trabajan para los Defias, y al fondo, una puerta enorme que se abre a cañonazos.",
    # E/clip · el cañón
    "[deadpan] Con su propio cañón, que apunta a su propia puerta.",
    # clip · la Cala del Acorazado y el barco
    "Detrás está la Cala del Acorazado: un barco de guerra enorme, construido en secreto bajo tierra para destruir Ventormenta desde el mar.",
    # E2 · vuelve el mapa de la mazmorra: la puerta de la cala y la salida al mar
    "[deadpan] Y ese barco ni siquiera tiene nombre en el juego. [short pause] La puerta gigante está hecha para que zarpe en cuanto lo terminen.",
    # clip · VanCleef en la cubierta
    "Y arriba, en el barco, espera Edwin VanCleef. [short pause] El albañil que se volvió pirata.",
    # F · la carta sin enviar viaja de las Minas a Ventormenta (a Baros Alexston)
    "Al vencerlo cae una carta sin enviar para Baros Alexston, su antiguo compañero albañil, al que hicieron arquitecto de la ciudad para que no lo siguiera.",
    # F · la cabeza de VanCleef llega a la torre de la Colina del Centinela: Gryan
    "Y cuando le llevas su cabeza a Gryan Mantorrecio, te lo dice: es el comienzo del fin de la Hermandad Defias.",
    # F · REGRESO (U17) a la zona y al mapa M: cierre
    "Por eso Poniente está así: no la arrasó un dragón ni la Plaga. [deadpan] La arruinó una factura sin pagar.",
]
PAUSA = [0.0, .5, .6, .5, .5, .5, .55, .7, .45, .5, .4, .6, .9, .45, 1.0, .5, .6, .6, .5, .9]    # silencio ANTES de cada frase (s)
assert len(PAUSA) == len(FRASES)
