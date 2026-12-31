# Plan del Kit Atlas 3D — er_gideon_atrocidades (31-dic-2026 · PROPUESTA, nada renderizado)
Tiempos PROVISIONALES de `../_tl_prov.json` (largo real de cada toma de voz + hueco medio de 0,77 s; total ≈ 16:45 = 1 005 s). Tras `tiempo` se vuelven a sacar de `timeline.json`.

| Toma | Frases | Tramo aprox. | Dura | Clip real que la tapa | 3D a la vista |
|---|---|---|---|---|---|
| T1 El capullo y el despacho | introb_0 → introb_2 | 0:12–0:48 | 36,5 s | 6 s | 30,5 s |
| T2 La casa arde | p5_1 → p5_6 | 0:53–2:02 | 69 s | 10 s | 59 s |
| T3 El pasillo y la silla (dos tramos) | p5b_1 · p5b_3 | 2:11–2:27 · 2:49–3:03 | 30,5 s | 0 | 30,5 s |
| T4 El encargo de la aldea | p4_5 → p4_7 | 4:03–4:47 | 44 s | 5 s | 39 s |
| T5 El frasco | p3_2 → p3_5 | 6:21–7:09 | 48 s | 6 s | 42 s |
| T6 Dos dedos que tiemblan | p2_1 (final) → p2_2 | 9:44–10:08 | 24 s | 4 s | 20 s |
| **Total** | | | **252 s = 25 %** | 31 s | **221 s = 22 %** |

- §R64: 25 % (entre 20 y 30), a la vista 22 % (piso 20); T1 en el primer minuto; 180 de 252 s = 71 % antes del 35 % (5:52); acaba al 60 % (tope 70 %). **Margen corto:** si se añaden más de 20 s de clip encima, se cae del piso. Correr `python nucleo/atlas3d/cuota.py videos/er_gideon_atrocidades`.
- El capullo NO puede tener toma en el N.º 1 (13:28 en adelante, ya es el último 30 %): se gasta en el gancho y el final va con clips + 2D.
- Máquina: con el ritmo de Fia (~14 s por segundo de toma) ≈ 1 h de GPU + horneado del estudio (31-40 s por grupo de luz). Solo por `turno.py`, cuando acaben los dos videos con plazo. Medir de nuevo tras la 1.ª toma.
- Si el tiempo no da, se cae T6 (quedan 228 s = 22,7 %, ~201 s a la vista: justo en el piso) y nunca T1, T2 ni T5.

## Escenarios: qué se fabrica y qué técnica se reutiliza
Base = kit de escenarios de Runa del 29-dic (`nucleo/atlas3d/runa/`: `escenas_runa.py` → `hornear.py` → `escenario_runa.js`), el que Edson aprobó; no las cajas de `escenarios_fi.js`. De Fia se toma la TÉCNICA, ninguna escena ni recorrido suyo.

| Escenario | Tomas | Referencia real | Técnica reutilizada | Lo nuevo |
|---|---|---|---|---|
| `estudio_gideon` | T1 T2 T3 T5 | `er_fia_atrocidades/atlas/_ref/mr_estudio.png` | piezas de `escenas_runa.py` (`libros`, `silla`, `papeles`, `candelabro`, `lena`) y luz horneada por grupos (chimenea, velas, frío) | sala entera: escritorio con libros en pilas, tres arcos, libreros, chimenea grande a la derecha, mesita redonda, suelo de tablas lleno de hojas; grupo de luz nuevo `incendio` |
| Salón de la Mesa Redonda | T2 | `mr_mesa.png`, `mr_balcon.png` | escena `salon` ya horneada; `apaga` y claves de luz; fuego por shader (`matFuego` de `mesa_redonda_fi`) | incendio: fuego en vigas y tapices, ceniza, humo pegado al techo, la gracia encendida en medio |
| Pasillo y forja | T3 | `mr_norte.png`, `mr_este.png` | arcos con ancho distinto en cada cara (los parches blancos de la T8 venían de dos caras en el mismo plano) | pasillo largo con el yunque a un lado y el despacho al fondo |
| Mapa + aldea | T4 | `ti_mundo_8k.jpg`; aldea en (.248, .663); `../pantallas/aldea.jpg` | relieve que brota sobre su dibujo (como `velo_fi`) | aldea de casas en pilotes; NO repetir la T6 de `er_lugares_pisaste`, que ya la mostró |
| Cámara de los Dos Dedos | T6 | `mr_dedos.png`; `../pantallas/dos_dedos.jpg` es arte conceptual, solo de apoyo | luz fría + velas como grupos separados | los dos dedos modelados con temblor de malla, escalones y alfombra raída |
| Capullo de Miquella | T1 | `../pantallas/capullo.jpg` y `palacio_mohgwyn.jpg`; en `ti_rios_8k.jpg` la gracia del capullo está en (.576, .7455) | agua y raíces de `raigambre_fi` (solo material) | capullo fibroso, sangre en vez de agua, estrellas falsas del techo |

La Mesa Redonda no está en el mapa: se llega saliendo del papel por el borde, como en Fia, pero con otra transición (aquí, una carta que se desliza bajo una puerta).

## Tomas
**T1 · El capullo y el despacho.** Mapa subterráneo con letras; «buscándolo» = decenas de hilos dorados tantean el papel y mueren en blanco; «se lo encontraste TÚ» = uno llega a Mohgwyn, la zona brota con acantilado y la cámara baja a ras del lago de sangre hasta el capullo, de lejos y a contraluz (el brazo se guarda para el N.º 1). «Te pagó» = clip real. «Sir Gideon Ofnir» = el hilo sale del papel y entra en el despacho; Gideon de pie tras el escritorio, de 3/4. «En las cinco apareces TÚ» = cinco informes caen en abanico, cada uno con su lacre. «volver a ese despacho» = la puerta se entorna y queda una raya de luz.
**T2 · La casa arde.** Un recorrido continuo por la misma casa en dos estados. En calma: yunque, gracia, armas que se apoyan solas en la pared («no puedes levantarle la mano a nadie»). Clip real de la Forja y del Árbol. De vuelta, la luz pasa de dorada a naranja de izquierda a derecha y el fuego prende por donde pasó la cámara. «entras al despacho» = se cruza la puerta entre humo; al fondo, él leyendo. «ya cumplió» = se desploma una viga detrás de él y no levanta la vista. «terminar el capítulo» = pasa la página con el borde ardiendo.
**T3 · El pasillo y la silla.** a) Cámara en medio del pasillo: a un lado, Hewg y Roderika a la luz del yunque; al otro, el despacho. Cada vez que Gideon habla «de sí mismo» se enciende una vela de SU lado; el otro se queda a oscuras («ni una palabra»). b) Mismo despacho, frío: ceniza en vez de luz, silla vacía, travelling lento alrededor; la última hoja cae sobre el asiento. Ni huella ni pista de adónde fue (se paga en p2b_2 con clip).
**T4 · El encargo de la aldea.** Mapa ORIGINAL de Liurnia. Un sobre lacrado cae en la aldea y, donde cae, brota. Nepheli llega cuando el humo ya subió. «Lectora de Dedos» = la cámara baja a su puerta; en el suelo se dibuja una mano y las líneas se vuelven el camino del encargo, que se borra antes de llegar al nombre (el juego no lo dice: no apuntar a Gideon). «peones de su padre» = clip real; «ya no le servía» = el sobre siguiente llega sin lacre y se quema.
**T5 · El frasco.** Cámara a la altura del frasco sobre el escritorio; Gideon se ve a través del vidrio, deformado. «se lo enseñas» = el frasco se desliza y todas las velas se inclinan hacia él; «no piensa meterse» = Gideon desenfocado, foco en el frasco; «te pide el frasco» = su guantelete entra por el borde y lo arrastra; «para reírse de Seluvis» = la sombra del frasco en la pared es la máscara de Seluvis.
**T6 · Dos dedos que tiemblan.** Subida por los escalones entre velas. Los Dedos gesticulan y Enia traduce: cada gesto deja un trazo de luz ilegible que se recompone en palabras paradas. En «lo que el mundo esperaba de ti» se congelan un instante de más: el temblor queda sembrado para p2_5 sin explicarlo.

## Sonido (cada toma se entrega con su `_sfx.json`; inicio a 1/30 s)
T1 papel, gota densa, puerta · T2 crepitar que crece, viga, página · T3 yunque lejano, vela, viento con ceniza · T4 lacre, brasas · T5 vidrio sobre madera, guantelete · T6 roce de piel seca, velas.

## Antes de renderizar
1. Una sola toma de prueba (T5: estrena el estudio, base de cuatro tomas) y comparar con `mr_estudio.png` lado a lado; el cuarto al nivel de los personajes.
2. Escenario visto por sus cuatro lados (§R87), `hueco_cielo.py`, cuadros cada ~2 s y en cada ancla (§R78), revisor aparte (`docs/revisor_atlas.md`), `chequeo.py` y `repetidos.py` con 0 ERROR; ver el mp4 completo.
3. Figuras: `pegatinas/_orig/` tiene los recortes originales. Falta comprobar cuáles sirven de cuerpo entero (Gideon, Hewg, Roderika, Nepheli) y sin pies cortados.
