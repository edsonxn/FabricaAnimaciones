# Referencia «The Corpse of a Kingdom – Why Is It Called the Plaguelands?» (Azeroth Mapped Out), primer minuto

Pedido del usuario (7-dic-2026): mirar el primer minuto de `youtu.be/itdCdQPT9ug`, sobre todo los cuadros de 0:12 a 0:20 (el paso del MAPA a la ESCENA 3D), y listar TODO lo que ese kit hace y nuestro Atlas no, para implementarlo y aplicarlo a `wow_oro_60` (lo ya hecho y lo que falta) y a los videos siguientes.

- Material: `$TEMP/ref_itd/ref.mp4` (0-62 s, 1080p; temporal). Las hojas quedaron en `canales/arte/cronicas_warcraft/ref_plaguelands/`:
  - `hojaA_1.jpg` y `hojaA_2.jpg`: 0-60 s a 1 cuadro por segundo.
  - `hojaB_1.jpg` y `hojaB_2.jpg`: 0:12-0:20 a 4 cuadros por segundo.
- Complementa a `referencia_azeroth_mapped_out.md` (el video de Riverglades). Aquí solo va lo NUEVO. Lo que ya estaba en esa referencia (rótulo de lugar, tarjeta-foto con línea punteada, medallón, insignia de época, losa con glow) se marca como **[ya]**.
- Las reglas que salen de aquí están en `estilo_atlas3d.md` §3.6 (inmersión) y §8.13 (piezas nuevas).

---

## 1. LA TRANSICIÓN 0:12-0:20: del mapa a la ciudad en llamas en UNA toma

Es la pieza que pidió el usuario. Ocupa 8 s, va en UNA toma y no tiene ningún corte. **No es nuestro diorama** (§3.3: el bloque sube y vuelve): aquí **la cámara ENTRA al mundo** y la toma termina dentro.

| t (s) | Lo que se ve | Cámara | Qué capa hace falta |
|---|---|---|---|
| 12,0-12,8 | Mapa visto desde arriba, con niebla verde y viñeta. En el punto que nombra la voz (Andorhal / Lordaeron) **nace un resplandor naranja pequeño**, como una brasa bajo el papel | Cenital, empuje lento hacia el punto | `mapa` + resplandor radial (luz puntual naranja que crece, anclada a u,v) |
| 12,8-14,0 | El resplandor crece hasta un **estallido de luz**. Alrededor del punto, la textura plana del mapa **se convierte en relieve oscuro**: el revelado avanza en círculo desde el punto y no sube todo el mapa a la vez. En el centro asoma la silueta de la ciudad con fuego | Sigue el empuje; empieza a inclinarse | **Revelado radial** `mapa → mundo` con un radio animado y un borde de brasas (como papel que se quema hacia afuera) |
| 14,0-15,5 | Ya es paisaje 3D de noche: bosque oscuro, humo, **cielo naranja** y la muralla al fondo. En el borde del cuadro **todavía se ve el pergamino**: el mundo sale DEL mapa | Baja de cenital a ~35° y avanza | Capa `mundo` (wow.export) con luz de noche, niebla de color, cielo degradado y humo |
| 15,5-17,5 | Vuelo a ras de suelo hacia la puerta de la muralla; la cámara **cruza la puerta**: túnel en arco con rastrillo | Travelling bajo (2-4 m del suelo), recto, a velocidad constante | Recorrido de cámara por spline dentro del mundo (`viaje.py`), con colisión visual (que no atraviese paredes) |
| 17,5-19,5 | Sale a una calle de **casas de madera en llamas**: fuego animado en los tejados, chispas que suben, humo que tapa el cielo | Sigue avanzando y frena | **Partículas de fuego, chispas y humo** ancladas a los modelos (falta en el motor, §8.12) y luz que parpadea |
| 19,5-20 | Plano bajo que mira HACIA ARRIBA el edificio principal en llamas. Termina la frase | Se detiene e inclina hacia arriba (contrapicado) | — |

**La gramática (lo que no se negocia):**
1. **Lo dispara la palabra.** El resplandor nace en la sílaba del lugar, no antes.
2. **El 3D sale DEL punto del mapa.** Es un revelado radial que se expande, no un fundido de toda la pantalla.
3. **El borde del mapa sigue a la vista** mientras la cámara baja: el espectador entiende que «entró» al mapa.
4. **La cámara nunca corta.** Pasa de cenital a ras de suelo en ~3 s y sigue con un travelling continuo.
5. **El ambiente cuenta el suceso:** noche, cielo naranja, humo y fuego vivo. No es un mundo «limpio» de wow.export.
6. **Remata con un contrapicado** del edificio clave, que es lo que la voz nombra al cerrar la frase.
7. **Cómo sale:** en la referencia corta a la siguiente escena (sobre otro asunto). Nuestra regla U4 pide volver al papel sin corte. Se hace así: la cámara sube recta, el revelado se cierra en círculo hacia el punto y deja una brasa que se apaga. Es la inversa de la entrada y dura ≈ 1,2 s, porque se sube lento y se baja rápido (§3.3).

**En qué se diferencia de lo que ya tenemos:**
- **§3.3 diorama:** el bloque sube del papel y vuelve. Aquí no hay bloque: el mapa SE CONVIERTE en mundo desde un punto.
- **§3.4 mundo real:** hoy se entra con zoom o con un fundido entre tomas, sin revelado radial, sin brasa y sin ambiente de suceso.
- **Partículas:** no hay fuego, chispas ni humo en `atlas.js`, y tampoco luz que parpadee.

---

## 2. TODO LO QUE USA EN EL PRIMER MINUTO (lo que el Atlas no hace va en **negritas**)

### 2.1 El tablero y el ambiente
1. **El mapa es un TABLERO FÍSICO sobre una mesa:** se ve el canto del pergamino y la madera alrededor cuando la cámara se aleja. Nosotros: papel infinito con `orla` y `desenfoque`, sin mesa.
2. **Utilería 3D en primer plano, sobre la mesa:** una bolsa de cuero, un muñeco de madera (maniquí de pintor) y un cofre o telón rojo que entra en cuadro. Está muy desenfocada; da escala y la sensación de un escritorio de cartógrafo.
3. **Niebla de color baja sobre el mapa:** verde en la Peste. Es una capa de volumen que se mueve despacio y entre la que asoman las letras. Nosotros: `polvo` (motas) y nada de niebla teñida.
4. **Partículas flotando** (ceniza o esporas) delante de la cámara, con poca profundidad de campo. Nosotros: `polvo`, solo en el borde de la losa.
5. **Viñeta oscura fuerte y gradación por tema** (verde enfermo). Nosotros: `gradacion()` cálida igual en todo el video.
6. **La zona del tema DESATURADA (gris) y el resto del mapa a color**, al revés que la losa con glow: la Peste «muerta» frente a los reinos vivos. Después **sube una losa teñida de verde** con el contorno de la zona (tinte de suceso, no de facción). Nosotros: `gris` para todo el papel y `tinteK` .03. No hay gris por zona ni tinte de «corrupción» que la invada.

### 2.2 La transición al 3D
7. **Revelado radial mapa → mundo con borde de brasa** (§1).
8. **Mundo de noche con cielo naranja, humo y fuego vivo** (§1).
9. **Recorrido a ras de suelo que cruza una puerta o túnel** (§1). Hoy `viaje.py` solo hace vuelos altos.
10. **Contrapicado final** del edificio que nombra la voz.

### 2.3 Placas y etiquetas
11. **[ya, parcial] Placa de época** arriba a la izquierda: «• TODAY · WOW: FOREVER» y «• THE THIRD WAR». Lo que falta es el **punto de color que cambia** (cian = hoy, naranja = pasado) y el **fundido al saltar de época** dentro de la misma toma. `mg_atlas.insignia` es de un solo color.
12. **VENTANA DE CLIP con marco dorado y leyenda debajo:** «WOW: FOREVER · EASTERN PLAGUELANDS – TODAY». El clip del juego va en un marco fino dorado, sobre el mapa desenfocado y no a pantalla completa, y la leyenda va en versalitas debajo. Nosotros: `VENTANAS` aparta la toma y pone el clip a pantalla completa, sin marco ni leyenda.
13. **CLIP DE ARCHIVO (Warcraft III) con bordes difuminados en azul**: el clip flota con los bordes fundidos a un halo de color y lleva **placa de personaje y juego** («UTHER THE LIGHTBRINGER · WARCRAFT III») y el **logo del juego** en una esquina. Nosotros: sin clips de otra entrega con su placa.
14. **Título dorado centrado sobre el mapa con preguntas apiladas debajo** («¿Por qué se llama…?», «¿Qué pasó…?»), que entran una por una. Es la tesis del video en pantalla. Nosotros: `banner()` solo tiene título y subtítulo.
15. **Rótulo «QUEST ACCEPTED»** (misión aceptada) con la pregunta del video y un subtítulo: el video se presenta como una misión que el espectador acepta. Nosotros: `mision()` es la ventana de texto de la misión; no hay rótulo de «aceptada» con su sonido.
16. **[ya, parcial] Placa de capítulo en pergamino abajo al centro** («CHAPTER 1 · THE PLAGUELANDS TODAY»). `tarjeta_capitulo` va a la izquierda y no es de pergamino.
17. **BARRA DE LÍNEA DE TIEMPO** arriba a la derecha: una línea fina con marcas, un **punto verde** que se desplaza y la etiqueta «TODAY». Dice en qué momento de la historia estamos. Nosotros: `rastreador_capitulos` (lista de capítulos), sin eje de tiempo.

### 2.4 Lo que va sobre el mapa
18. **[ya] Medallones** redondos con retrato y aro dorado, etiquetados («A CULT · KEL'THUZAD», «A PRINCE · ARTHAS»). Lo nuevo es que van **UNIDOS POR UNA LÍNEA** que se dibuja de uno a otro (la relación entre los dos) y que la etiqueta es **rol · nombre**. Tenemos `conector()`, pero nunca se ha usado entre medallones.
19. **CUADROS ENMARCADOS «COLGADOS» sobre el tablero:** capturas con marco de madera o dorado, con perspectiva, como si estuvieran de pie sobre el mapa y proyectaran sombra. No son la tarjeta-foto plana de §2E: aquí son objetos 3D en la escena.
20. **[ya] Nombre de zona dorado**. Lo nuevo es el **«(Contested Territory)»** en una segunda línea más pequeña, debajo.
21. **NOMBRES DE RÍOS escritos sobre el mapa**: cursiva fina que sigue la curva del río, como tinta.
22. **ZONAS VECINAS en placa negra pequeña** («TIRISFAL GLADES»): rótulo secundario, más chico y oscuro que el de la zona del tema. Sitúa sin competir con el protagonista.
23. **Personajes y objetos 3D sobre el mapa** (lo que pidió el usuario): figuras del juego de pie sobre el tablero, del tamaño de una pieza de ajedrez, con sombra en el papel y la niebla alrededor, y edificios en miniatura. Las minis ya las tenemos (§2E). Lo nuevo es cómo se integran: sombra de contacto, **niebla de color que las envuelve** y una **luz puntual** propia (la brasa o la antorcha) que las ilumina desde el mapa.

### 2.5 Ritmo y transiciones
24. **Transición por desenfoque + alejamiento:** la cámara se aleja, todo se desenfoca y vuelve a enfocar ya en la mesa, en el siguiente encuadre. Hace de «corte» sin corte.
25. **Un elemento nuevo cada 1-2 s** en el primer minuto (placa, medallón, línea, cuadro, rótulo). Más denso que nuestro mínimo de ~3 s (§R27).

---

## 3. PLAN DE IMPLEMENTACIÓN (qué pieza, dónde y en qué orden)

Prioridad por lo que pidió el usuario: primero la transición (§1), después lo 3D sobre el mapa y luego las placas 2D. Al construir cada pieza, cuenta como animación nueva (§R48) y se apunta en `estilo_atlas3d.md` §8.13.

| # | Pieza | Dónde | Cómo | Prioridad |
|---|---|---|---|---|
| P1 | `revelado` (radial mapa → mundo) | `atlas.js`, capa `mundo` o capa nueva `inmersion` | Uniforme `radio(t)` y `centro u,v`. En el fragment shader del mundo, `alpha = smoothstep(r-borde, r, dist)`. Bajo el borde, la textura del mapa; encima, el mundo. Anillo de emisión naranja en el borde (brasa) y desplazamiento vertical × `smoothstep` para que el relieve «crezca» desde el punto | 1 |
| P2 | Brasa / resplandor puntual | `atlas.js` | Sprite aditivo naranja + `PointLight` anclada a u,v, con `int(t)` animada (crece → estallido → se queda en tono bajo) | 1 |
| P3 | Partículas `fuego`, `chispas` y `humo` | `atlas.js` (ya pendiente en §8.12) | Sprites con `rnd(semilla)` (determinista) y posiciones ancladas a un modelo o a u,v; fuego = billboards animados por atlas de cuadros; chispas = puntos que suben con deriva; humo = sprites grandes oscuros, lentos, con `op` decreciente | 1 |
| P4 | Ambiente de suceso | `atlas.js` | `cielo: {arriba, abajo}` en degradado, `niebla: {color, densidad}` (la de three.js), luz de luna fría + luz de fuego cálida que parpadea con ruido determinista | 1 |
| P5 | Recorrido rasante con puerta | `viaje.py` | Spline de cámara a 2-4 m del suelo sobre la malla del mundo, con mirada hacia adelante y contrapicado al final (`incl` negativa). El chequeo tiene que admitir la `incl` baja cuando hay `mundo` con revelado completo | 2 |
| P6 | Niebla de color sobre el papel | `atlas.js` | 2-3 planos de niebla con ruido (textura en movimiento lento), teñidos y con `op` ≤ .35, entre la cámara y el papel | 2 |
| P7 | Zona desaturada / tinte que invade | `atlas.js`, capa `zona` | `gris` por máscara de zona (la del tema gris, el resto a color) y `tinte` con avance radial (la corrupción se extiende) | 2 |
| P8 | Mesa y utilería | `atlas.js` + modelos | Plano de madera bajo el papel (se ve al alejarse) y 1-3 objetos M2/GLB desenfocados en primer plano (bolsa, pluma, tintero, dados, figura). Nunca tapan las letras de la zona del tema | 3 |
| P9 | Cuadro enmarcado colgado | `atlas.js` | Plano con textura (captura) y un marco extruido, de pie sobre u,v, con sombra en el papel. Entra girando 90° → 0° | 3 |
| P10 | `ventana_clip(img, t, clip, leyenda)` | `mg_atlas.py` + `efectos.py` | El clip a ~62 % del cuadro, con marco dorado de 3 px, sombra, leyenda en versalitas debajo y el mapa visible (desenfocado) alrededor. Alternativa a `VENTANAS` de pantalla completa | 1 |
| P11 | `clip_archivo(img, t, clip, placa, logo)` | `mg_atlas.py` | Bordes fundidos a un halo de color (máscara con degradado de ~60 px), placa «PERSONAJE · JUEGO» y logo en una esquina | 2 |
| P12 | `insignia` con punto de color y cambio de época | `mg_atlas.py` | `insignia(img, t, [(t0,"HOY · WOW: FOREVER","cian"), (t1,"LA TERCERA GUERRA","naranja")])` con fundido de 0,3 s | 1 |
| P13 | `linea_tiempo(img, t, marcas, punto)` | `mg_atlas.py` | Arriba a la derecha: eje fino, marcas con año o etapa y un punto de color que se desliza con easeInOut a la etapa que cuenta la voz | 2 |
| P14 | `mision_aceptada(img, t, pregunta, sub)` | `mg_atlas.py` | Rótulo «MISIÓN ACEPTADA» con la tipografía del juego, en dorado, + la pregunta y el subtítulo; con el SFX del juego (aceptar misión) | 2 |
| P15 | `titulo_preguntas(img, t, titulo, preguntas)` | `mg_atlas.py` | Título dorado centrado y las preguntas que entran apiladas, una cada 0,8 s | 3 |
| P16 | `rotulo_rio(img, t, puntos, texto)` | `mg_atlas.py` | Texto en cursiva que sigue la polilínea del río, anclado con `fx_anclas` | 3 |
| P17 | `rotulo_vecina(img, t, xy, texto)` | `mg_atlas.py` | Placa negra pequeña, versalitas grises, sin dato | 3 |
| P18 | Medallones enlazados | `mg_atlas.py` (`medallon` + `conector`) | Etiqueta «ROL · NOMBRE» y línea que se dibuja de uno a otro en 0,5 s | 2 |
| P19 | Transición por desenfoque y alejamiento | `efectos.py` | Desenfoque de la toma que sale (0 → 12 px) + leve alejamiento y enfoque de la que entra (12 → 0), solapadas 0,5 s. Para cuando el papel cambia de encuadre sin que haya continuidad de cámara | 2 |

**Qué falta en el motor, en una línea:** P1-P9 son trabajo en `atlas.js` y `viaje.py`, con render de prueba. P10-P19 son 2D o de `efectos.py` y se hacen sin GPU.

---

## 4. APLICARLO A `wow_oro_60` (martes 8-dic, tras el reinicio de la cuota)

La lista paso a paso está en `videos/wow_oro_60/ESTADO.md` § «Kit Plaguelands: aplicar». En resumen:
- **Tomas ya hechas** (sil_1, sil_3, ung_1, fer_1, tue_1, cuna_1): sin volver a renderizar el 3D, sumarles las piezas 2D (P10, P12, P13, P17, P18, P21 donde haya ríos nombrados) y las ventanas con marco (P10) en lugar de las `VENTANAS` de pantalla completa donde el clip dure ≤ 6 s.
- **Tomas que faltan** (cuna_3, peste_1, strat_1, oeste_1, est_1, roca_1): nacen con niebla de color (P6) y zona desaturada (P7) si el tema lo pide.
- **UNA inmersión** (P1-P5) en el lugar que pide el guion, la que más lo merezca: **peste_1** (Tierras de la Peste: la ciudad en ruinas y la peste) es el calco natural de la referencia. Hay que hacer primero la prueba con su visto bueno (regla del Kit: UNA toma de prueba antes de las demás, §R54).
- **Regla anti-calco (U7):** se copia la GRAMÁTICA (la brasa, el revelado radial, entrar, el contrapicado), no la escena. Ni Andorhal ni el mismo recorrido: el lugar, el ambiente y el ★ salen de nuestra frase.

---

## 5. MINUTOS 0-5 COMPLETOS (8-dic-2026): el PDF y la regla que sale de él

El usuario pidió ampliar el estudio a los primeros 5 minutos y verlo en PDF (una ficha por animación con su cuadro, cómo se mueve y si ya está en el kit). Generador: `canales/arte/cronicas_warcraft/ref_plaguelands/hacer_pdf_5min.py` (el PDF y los cuadros son estudio interno: no se versionan ni se publican).

Lo que enseñan los 5 minutos y ya es regla (U21 · RGC §R60):
- **Reparto medido** (cuadros cada 2 s): mapa 2D con placas y ventanas ≈ 62 % · mapa + minis 3D ≈ 20 % · mundo 3D completo ≈ 7 % (0:12-0:20 y 1:29-1:42) · mesa 3D ≈ 5 % · clip casi a pantalla completa ≈ 3 %.
- El mapa cuenta con colores (gris = peste, verde = antes de la plaga, azul = el reino, morado = el culto).
- Fuentes del juego en pantalla con resaltado que avanza al ritmo de la voz (ventana del PNJ, «Annals of Darrowshire», página del manual).
- Medallones de reparto que se quedan en las esquinas y cambian de estado (a gris al exiliarse; de cara a calavera).
- Minis que actúan (caminan, aparecen, una torre se derrumba, un ejército corre por una ruta roja).
- Interfaz fija: barra de capítulos arriba a la derecha, pestaña del capítulo arriba a la izquierda, cintilla de fuente abajo a la izquierda; 3 capítulos en 5 min.
- Transiciones siempre suaves (desenfoque + alejamiento; el papel que se quema y deja salir el 3D).
- Ellos SÍ repiten formatos (ventana de PNJ 3 veces, placa de capítulo 3); nosotros no (U19).
