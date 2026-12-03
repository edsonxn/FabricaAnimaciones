# Gramática visual del Kit ATLAS 3D: recetario de dirección (2-dic-2026)

Qué es: la manera de presentar las cosas de «Azeroth Mapped Out» (`youtu.be/7flHDUYyEo4`, Riverglades) convertida en **recetas por TIPO DE FRASE**, para que Claude dirija cada toma del kit con esa calidad sin copiar la misma forma dos veces.
- **Docs hermanos:** `docs/estilo_atlas3d.md` (motor, capas, flujo y lecciones), `docs/referencia_azeroth_mapped_out.md` (análisis escena por escena, 41 técnicas; los segundos que se citan aquí salen de ahí) y RGC §R51, §R44, §R34 y §R48.
- **Código:** `nucleo/atlas3d/atlas.js` (capas 3D), `nucleo/mg_atlas.py` (capa 2D), ejemplo del estilo nuevo en `videos/wow_bandas_9dic/atlas/tomas.py` (ayudantes `PAPEL`, `ZONA`, `POLZ`, `adentro`, `bandera`, `flecha`, `crias` y la toma `K10_guarida`).
- **Método y límites:** las herramientas de video de NexLev no estaban disponibles el 2-dic: cuadros y «watch» dieron ACCESS DENIED en el plan FREE y la transcripción ya había agotado el límite semanal (se renueva el 7-dic). Todo lo de aquí sale de la medición cuadro a cuadro del 2-dic, hecha en el navegador integrado (`referencia_azeroth_mapped_out.md` § Método).
  - **≈** marca un valor estimado.
  - **[medir]** marca algo que falta comprobar en el video. Cuando se mida, se corrige aquí.

---

## 0. LAS REGLAS DEL USUARIO (2-dic-2026): leer antes de diseñar CUALQUIER toma

> «Úsalos como lo usan aquí [youtu.be/7flHDUYyEo4]. El 3D no debe ser siempre, solo cuando sea necesario… fusiónalo con nuestro kit actual. Documenta el kit bien. Necesitamos calcar ese estilo.»

> «Debes de proponer siempre nuevas animaciones según el guion lo pida… el kit o estilo es la base pero Claude toma dirección… ese tipo de improvisaciones [la bandera de Farholde Keep] las necesito de ti: improvisar cada escena y que tú dirijas y decidas qué quedaría mejor y cómo.»

> «No recicles escenarios… hablas de Illidan dentro de una montaña y no era así.»

| # | Regla | Qué significa en el kit |
|---|---|---|
| 1 | **El mapa de fondo es el ORIGINAL del juego, con sus letras gigantes** | `PAPEL()` (pergamino del continente, `papel.py` con `BORRAR_LETRAS=False`) o el mapa de zona o de mazmorra del juego. Las letras del continente NO se borran, aunque se vean cortadas. Nada de filtros que tiñan el mapa (§R44) |
| 2 | **Glow alrededor de la zona con foco** | `losa` con `brillo` (color) y `brilloAncho` (2.2-2.6). Resaltar = levantar y brillar, nunca oscurecer el resto. El glow nace con `elev` (con `elev` 0 no hay halo) y su halo se pinta EN EL PAPEL a altura fija: una losa dentro de otra losa levantada pierde el halo (§1.8) |
| 3 | **El detalle o el 3D solo cuando se resalta una zona** | La vista general queda plana (`relieve: 0`, `gris` .25-.3); solo sube la zona que nombra la voz (máximo 3 a la vez) |
| 4 | **2D → 3D → 2D: al alejarse vuelve al mapa 2D ORIGINAL con su textura original** | `diorama` con `relieve` 1 → 0, que funde la pintura de vuelta al mapa; o `mundo` con `relieve` 1 → 0 y `op` 1 → 0, y el papel con `op` 0 → 1 (claves en §2.3). El empalme NUNCA es un corte |
| 5 | **Dos modos de 3D**: diorama recreado del mapa pintado (Riverglades) o mundo REAL de wow.export (Villa del Lago en `_kit_atlas3d`) | §2.4 decide cuál |
| 6 | **REGLA DE ORO: Claude improvisa y dirige cada escena** | ≥ 1 elemento propio por toma, salido de la frase (§6). El kit es el piso, no el techo (§R48: ≥ 3 animaciones nuevas por video) |
| 7 | **Nunca se recicla la FORMA de una escena 3D** (escenario, corte, composición, encuadre), ni dentro del video ni entre videos | Los modelos y PNJ del juego SÍ se repiten. Un lugar real toma su forma de SU fuente (mapa del juego, wow.export, wiki), nunca de una plantilla. La capa `corte` genérica queda prohibida salvo que el lugar sea así de verdad |
| 8 | **Personaje en tarjeta = se le ve la CARA** (§R44) | `medallon()` con retrato recortado desde arriba (cara y hombros) |
| 9 | **Mapas = el original, con un ícono en cada punto** (§R44) | Cada cosa nombrada sobre el mapa lleva su ícono, su mini o su bandera |

**Qué cuenta como «3D» (para no engañarse con el presupuesto):** una toma renderizada con `atlas.js` NO es por fuerza «3D grande».
- **Papel** = el mapa plano inclinado con losas, minis, rutas y rótulos. Equivale al «2D» de la referencia (≈ 61 % de su video). Puede estar mucho rato en pantalla.
- **3D grande** = diorama, mundo real, maqueta con volumen, cámara rasante sobre relieve. En la referencia es ≈ 5 % del video, en tramos de 2 a 14 s, y siempre vuelve al papel. **Tope práctico: ≤ 5-8 % del video y ≤ 14 s por tramo.**
- **En canales SECUENCIA YT (Crónicas de Warcraft) también manda §R48:** como mucho ~20 s seguidos de animación sin un clip real. El plano de mapa largo de la referencia (20-60 s) se parte con insertos de clip, igual que ella lo parte con archivo y cinemáticas.
  - **Cómo se parte** (dos maneras, con sus ventanas `g0`/`g1`): §4.1.
  - **Cuenta la animación SEGUIDA, no la toma:** dos tomas pegadas (hueco < 3 s entre una y otra) suman. `chequeo.py` todavía NO lo mide: se cuenta a mano con `_lista.json` (propuesta para el chequeo en §8).
  - **Estado de `wow_bandas_9dic` (`_lista.json` del 2-dic; puede haber cambiado):** todavía no lo cumple. Tramos seguidos: K6c + K8 + K9 ≈ 142 s; K5 + K6a (hueco de 1,1 s) ≈ 110 s; K1 + K2 (hueco de 2,9 s) ≈ 61 s; K2b + K3 ≈ 29 s. Solo K4, K6b, K7 y K10 (≤ 20,4 s) quedan dentro.

---

## 1. TIPOS DE FRASE → CÓMO SE MUESTRAN

Chuleta. Primero se clasifica la frase y luego se busca su receta en la sección indicada.

| La voz dice… | Tipo | Receta base | § |
|---|---|---|---|
| «está en / al sur de / junto a / entre» | Ubicación | Zona en losa con glow y rótulos de los vecinos con su dirección escrita | 1.1 |
| «tiene tres… / más de 150…» | Conteo | Numerales o íconos que entran uno por palabra, o un contador | 1.2 |
| «tan grande como / del tamaño de» | Tamaño | Silueta conocida encima, o regla | 1.3 |
| «X, el líder de… / el jefe…» | Personaje o jefe | Medallón con cara + mini del juego + placa | 1.4 |
| «marchó a / huyó por / llevó X a» | Ruta o viaje | Flecha del color del bando que se dibuja, o minis que caminan | 1.5 |
| «en la Primera Guerra / años después» | Suceso histórico | Etiqueta de época + placa de capítulo + mapa de esa época | 1.6 |
| «¿hicieron bien?», «unos dicen… otros…» | Dilema u opinión | Artefacto inventado ★ (balanza, tablón, casillas) | 1.7 |
| «dentro de la zona, el castillo de…» | Lugar dentro de un lugar | Sublosa con glow + tarjeta-foto + línea punteada + ★. **La sublosa sube sobre el mapa de ZONA, no dentro de una losa levantada** (si no, queda enterrada y sin halo) | 1.8 |
| «antes era… ahora…», «la quemaron» | Cambio en el tiempo | Cortinilla, o el verbo le pasa al mapa | 1.9 |
| «atacaron / sitiaron / murieron» | Batalla o peligro | Rutas enfrentadas + minis + cerco; el clímax en 3D | 1.10 |
| remate, ironía | Humor | La interfaz del juego seca, o 3D corto del remate | 1.11 |
| «no, no es…», «falso» | Corrección | Tachón y la respuesta correcta | 1.12 |
| «según el libro / la misión dice» | Prueba o fuente | Ventana de misión, tooltip o cita con su fuente | 1.12 |
| «nadie sabe…» | Pregunta abierta | Tarjeta «?» o nota que se llena | 1.12 |

**Regla de variación:** cada receta trae 2-4 variaciones. Dentro de un video, la misma variación no puede salir dos veces seguidas para el mismo tipo de frase; entre videos del canal, la toma tiene que cambiar de forma (§R51). Las piezas marcadas **FALTA** no existen todavía en el kit: al construirlas cuentan como animación nueva (§R48) y se anotan en `estilo_atlas3d.md`.

### 1.1 Ubicación: «se ubica en / al sur de / junto a»
**La referencia:**
- **76-81 s:** el mapa del mundo clásico, inclinado, con la zona encajada como LOSA de su mapa de zona detallado. Los vecinos se quedan con el color plano del pergamino.
- **81-87 s:** los rótulos de los vecinos entran uno a uno, con fundido y subida de ≈ 5 px, uno cada ≈ 0,7 s. Cada rótulo se apoya SOBRE el vecino y lleva la dirección escrita en la línea dorada de abajo (equivalente a «al oeste»).
- **87-92 s, si está lejos:** flecha de color hacia allá, regla vertical de distancia, y la cámara hace un paneo de ida y vuelta.
- **30,8 s, para la subzona:** losa naranja con un destello del borde de ≈ 0,15 s, sobre el mapa de ZONA. En el kit todavía no hay destello: §4.

**No usa brújula ni flechas cardinales.** La dirección la dan la posición real del vecino y la palabra escrita en el rótulo.

**En el kit:**
- `PAPEL(rect)` + `ZONA(rect, zona, [(t_sube, t_baja)])` con el mapa de zona como textura y `brillo`.
- `mg_atlas.rotulo(xy_vecino, NOMBRE, "al oeste", lado=…)`.
- Para lo lejano, `flecha()` 3D o `mg_atlas.conector()`.
- **FALTA** `regla()`: corchete con topes y un rótulo como «ASÍ DE CERCA» o «MUCHO MÁS AL NORTE».

**Variaciones:**
- **a)** Losa con glow + rótulos en abanico sobre los vecinos (la de la referencia).
- **b)** **Escala sin corte:** del continente a la zona con zoom continuo y fundido de textura (pergamino → mosaico → mapa de zona). Al llegar brota la bandera o el emblema del lugar con `polvo`.
- **c)** **Distancia:** regla o corchete entre los dos puntos y paneo de ida y vuelta. Sirve cuando la frase dice «cerca» o «lejos».
- **d)** ★ propia, no está en la referencia: brújula de latón sobre el papel que gira hasta apuntar. Una vez por video como mucho.

### 1.2 Conteo: «X tiene N cosas»
**La referencia:**
- **29,4-31 s:** numerales romanos I, II y III sobre cada lago, cada uno cuando la voz lo cuenta.
- **1232 s:** tres círculos que luego (1236 s) se vuelven una sola zona.
- **1248 s:** contador grande de misiones.
- **Desde los 168 s:** el rosario de sellos I-X arriba a la derecha se va llenando (un conteo de la cronología).

**En el kit:**
- Numerales: `anclas` + `rotulo()` corto, o texto en la 2D anclado a cada punto.
- Rosario: `mg_atlas.capitulos(n, activo)`.
- **FALTA** `contador()`: número que corre hasta N y se estampa con un sello.

**Variaciones:**
- **a)** Numerales dorados sobre cada elemento del mapa, uno por palabra.
- **b)** N minis o íconos del juego que brotan en fila con `polvo` y terminan en un número grande.
- **c)** Contador que corre + sello, para cifras grandes.
- **d)** N círculos que se funden en uno, cuando el número CAMBIA («eran tres, quedó una»).

### 1.3 Comparación de tamaño
**La referencia:**
- **1240-1244 s:** la silueta de una zona conocida se posa encima de la zona nueva, semitransparente y con contorno.
- **1232-1236 s:** el plan de tres zonas chicas se vuelve una sola grande.
- No usa escala gráfica.

**En el kit:**
- **FALTA** `silueta()`: el polígono de otra zona (`POLZ`), trasladado encima con contorno punteado y relleno al 25 %.

**Variaciones:**
- **a)** Silueta conocida que se desliza y se posa (la de la referencia).
- **b)** Dos losas lado a lado que suben a la vez, con altura proporcional a la cifra (barra 3D sobre el mapa).
- **c)** ★ Un modelo del juego como unidad de medida («N dragones de largo»), con minis en fila.
- **d)** Regla con topes y cifra.

### 1.4 Personaje o jefe
**La referencia:**
- **Medallón** de retrato con aro dorado y placa de nombre y cargo (357, 524-552 s). Puede VIAJAR por la ruta (357-359 s).
- **Mini** del juego sobre el mapa con la placa de nombre VERDE del juego encima (740, 1052, 1092 s).
- **Jefe:** ficha oscura estilo descripción del juego (888 s).
- **Duelo:** diorama con un medallón y una placa sobre cada rival. El estado se actualiza cuando la voz lo cambia (262-320 s).
- **Muertos:** estatuas blancas de mármol con placa de inscripción. El desaparecido va en gris (589, 620, 653-690 s).

**En el kit:**
- `mg_atlas.medallon(xy, retrato, nombre, cargo)`: **la cara tiene que verse** (§R44).
- Mini = `modelo` con `entra:"sube"` + `polvo`.
- `tooltip()` / `carta()` para la ficha.
- **FALTA:** placa de nombre verde del juego sobre la mini (FRIZQT verde con contorno) y material `marmol` para estatuas.

**Variaciones:**
- **a)** Medallón anclado + mini (la estándar).
- **b)** **Jefe:** la mini sube con polvo + ficha con su habilidad. Si la voz describe el ataque, se ve FUNCIONANDO (§R34): `aliento`, `nova`, `sello`, como en K10.
- **c)** **Estado que cambia:** placa que se reescribe en su sitio («libre → encadenado», «vivo → caído»).
- **d)** **Caídos:** estatua blanca o gris con inscripción, la frase clave resaltada como texto seleccionado.

**Prohibido:** `fantasma`, `silueta` o `brillo` en personajes (el usuario: «se ven transparentes / morados / con filtro amarillo»).

### 1.5 Ruta o viaje
**La referencia:**
- **235-239 s:** flecha curva que se dibuja de origen a destino en 1-2 s, con un rótulo que avisa que es esquema.
- **320-336 s:** abanico de flechas desde un punto.
- **357-404 s:** el medallón viaja, la línea azul se dibuja, una columna de minis marcha sobre la ruta y al final la ruta se BIFURCA en una decisión.
- **1064-1092 s:** un objeto viaja por una ruta punteada hasta la tarjeta del destino.
- **924 s:** si sale del cuadro, la cámara se aleja a escala de mundo y dibuja un arco.

**Color por bando:**

| Color | Bando |
|---|---|
| Rojo | Horda o huida |
| Azul | Alianza o Ventormenta |
| Morado | Culto u ogros |
| Naranja | Caballeros |

**En el kit:**
- `flecha()`: cinta 3D con filete de oro, punta de lanza, destello y sombra.
- `ruta` (punteada pegada al terreno, `t0`, `dur`).
- `modelo` con `camina`.
- `mg_atlas.vuela(icono)` y `conector()`.

**Variaciones:**
- **a)** Flecha del color del bando + rótulo «esquema».
- **b)** Columna de minis que caminan por la ruta (un ejército o una caravana).
- **c)** Objeto o ícono que viaja por la punteada hasta la tarjeta destino (un encargo o una entrega).
- **d)** Bifurcación con dos ramas de color y rótulos-pregunta, cuando hay una decisión.
- **e)** Alejarse a escala de mundo con un arco, cuando el destino queda fuera.

Mientras la ruta se dibuja, la cámara se queda quieta o sigue la punta, nunca las dos cosas.

### 1.6 Suceso histórico (época)
**La referencia:**
- **Etiqueta de ÉPOCA** arriba a la izquierda, que cambia con un fundido en la palabra que salta de época (107, 232, 556 y 708 s). Punto NARANJA = pasado, CIAN = hoy.
- **Segunda línea arriba a la izquierda:** la FUENTE (título · detalle y la portada si es un libro).
- **Abajo a la izquierda:** la procedencia del dato (lore nuevo, lore viejo, novela).
- **Placa de capítulo** dorada abajo a la izquierda (103-111 y 232 s) y el **rosario I-X** arriba a la derecha.
- **El mapa de esa época:** diorama de losetas del mapa del WC1 (111-115 s) o metraje del juego viejo en tarjeta con su etiqueta de fuente (115-158 s).

**En el kit:**
- `insignia(texto)`. **FALTA** el color del punto por época (hoy es rojo y late) y la segunda línea de fuente.
- `capitulos()`, `tarjeta_capitulo()`, `banner()`, `esquematico()`.
- Rótulos en español: «HOY · WOW: FOREVER», «LA PRIMERA GUERRA», «AÑOS DESPUÉS», «LORE ANTIGUO», «NUEVO EN FOREVER».

**Variaciones:**
- **a)** Cambio de etiqueta de época + placa de capítulo + mapa limpio 0,5-1 s.
- **b)** El mapa de ESA época (Classic, WC2, WC1) se funde con el actual en su sitio.
- **c)** Tarjeta de archivo (cinemática, manual, partida vieja) que crece a pantalla completa (337 y 1220 s).
- **d)** Un sello del rosario que se estampa en el salto de época.

### 1.7 Dilema u opinión (siempre ★)
**La referencia:** cada dilema recibe UN artefacto inventado para él, que no se repite.
- **445-461 s:** balanza que se inclina despacio durante 15 s mientras habla el personaje.
- **436 s:** dos rótulos opuestos con el emblema en medio.
- **420-432 s:** nota con casillas.
- **400-404 s:** la ruta se bifurca.
- **476, 516 y 1152 s:** tablón de corcho con fichas numeradas que va creciendo, con sellos de veredicto.
- **1144 s:** cintas de acusación sobre cada bando.

**Familias para inventar el tuyo** (sin copiar el del video anterior):
- **a)** **Objeto que pesa o decide:** balanza, moneda al aire, dado, reloj de arena.
- **b)** **Estructura que crece:** tablón con fichas que vuelve dos o tres veces en el video, cada vez con una ficha más.
- **c)** **Dos lecturas de un mismo acto:** rótulos opuestos con el emblema en medio.
- **d)** **Casillas que se marcan,** o una lista que se cumple línea a línea (1116-1120 s).

El artefacto vive en una tarjeta o en una mesa encima del mapa, con el mismo acabado (madera, papel, latón, cera) y con su animación lenta y continua. **Es la pieza que más se recuerda: invertirle tiempo.**

### 1.8 Lugar dentro de un lugar (subzona, castillo, cueva)
**La referencia** (Farholde Keep, el ejemplo que mandó el usuario):

| Seg. | Qué pasa |
|---|---|
| 30,8-30,9 | La isla se levanta como sublosa naranja con un destello del borde (≈ 0,15 s) y queda con su glow |
| 31,1-31,2 | La tarjeta-foto entra con un fundido. Marco crema de 6-8 px, girada 1-3°, pie con el nombre y la época, arriba a un lado sin tapar la losa |
| 31,3-31,6 | La línea de guía, oscura, fina y punteada, se dibuja de la esquina de la tarjeta hasta el lugar |
| ≈ 32-38 | Segunda foto y, a la derecha, el **estandarte colgante** de la orden, porque la voz habla de estandartes. Entrada y vaivén: **[medir]** |
| 188 y 192 | Mismo patrón para Meadowsbrook y Farholde: cada lugar con su losa y su foto |
| 1220 | La foto crece a pantalla completa cuando el lugar ES el tema |

**En el kit:**
- La sublosa es una `losa` con `brillo` y el contorno del lugar. **TRAMPA DE ALTURA (comprobada en `capaLosa` y `auraLosa` de `atlas.js`):**
  - `elev` es ABSOLUTA, medida desde el papel (`g.position.y = elev − grosor·(1 − sale)`). La losa NO se apoya en la losa de debajo: `suelo()` sube lo que se posa encima (banderas, modelos, rutas, flechas, anclas), pero no a otra losa.
  - La cara de una losa queda en `elev + 1,12·grosor` (bisel incluido). Con el `ZONA()` por defecto (`elev` 2.0, `grosor` 1.2), la cara de la zona está a ≈ 3,34.
  - El halo del glow se pinta en el papel a una altura FIJA (y = 0,9). Solo el filete del borde sigue a la cara.
  - Una sublosa con `elev` menor que la cara de la zona queda ENTERRADA dentro de ella. Aunque la supere, su halo queda escondido bajo la losa de la zona y solo se ve el filete.
- **Cómo se hace bien** (de mejor a peor):
  - **B (la de la referencia, por defecto):** la toma del lugar usa el mapa de ZONA como base (`mapa` con el mapa de zona, plano) y la sublosa sube desde el papel, con su halo entero. Así es en la referencia: a los 30,8 s la isla sube sobre el mapa de zona, no sobre el continente. Del continente a la zona se llega con zoom continuo y fundido de textura (§1.1 b, §3 «Empalmes»).
  - **A:** hundir la losa de la zona (`elev`, `sale` y `op` → 0) ANTES de que suba la sublosa, y darle a la sublosa la textura del mapa de zona.
  - **C (sin halo, solo el filete):** `elev_sub > elev_zona + 1,12·grosor_zona + 0,3`. Con el `ZONA()` por defecto eso pide `elev_sub` de 3,7 a 4,0. Por encima de 4, `chequeo.py` la cuenta como 3D grande (`losa_alta`). Con la losa baja del mapa del mundo (`elev` 1.3, `grosor` .8, cara ≈ 2,2) basta con `elev_sub` de 2,5 a 2,6.
  - **FALTA en el motor:** que el halo siga a `suelo()` (la cara de la losa de debajo) en vez de quedarse a y = 0,9. Al programarlo, esta trampa desaparece.
- **FALTA** `tarjeta_foto(img, xy_lugar, nombre, época)` en `mg_atlas` (marco, giro, sombra, pie y línea punteada que se dibuja). Hoy se arma a mano con `pegar` + `sombra` + `conector`.

**Variaciones:**
- **a)** Sublosa con glow sobre el mapa de zona (receta B) + tarjeta-foto + línea + el ★ que diga la voz (estandarte, ícono, criatura).
- **b)** **Mundo real:** zoom continuo del papel al lugar con `mundo` (Villa del Lago en `_kit_atlas3d`, tomas B y F).
- **c)** **Interior:** el MAPA ORIGINAL del lugar (mapa de mazmorra de la guía del juego), inclinado, con su ruta interna y la sala en losa con glow (K10). Nunca un corte de montaña genérico.
- **d)** La foto crece a pantalla completa y se corta a un clip.

### 1.9 Cambio en el tiempo (antes y después)
**La referencia:**
- **20-23 s:** la etiqueta de versión pasa de «CLASSIC» a «FOREVER» en ≈ 0,25 s y el mapa cambia debajo.
- **76-81 s:** recuadro antes/después con una cortinilla vertical que corre de derecha a izquierda y destapa lo nuevo.
- **173-175 s:** la losa SE QUEMA: el centro se carboniza, con borde de brasa, y solo queda la torre.
- **300-320 s:** las placas de estado se reescriben.
- **1232-1236 s:** tres pasan a ser una.

**En el kit:**
- `mapa` con `quema` (solo el borde del papel).
- **FALTA:** la cortinilla antes/después y los efectos que le pasan a una losa (quemar, inundar, helar, corromper).

**Variaciones:**
- **a)** Cortinilla antes/después en un recuadro.
- **b)** **El verbo le pasa al mapa:** la losa se quema, se inunda, se congela o se pudre en su sitio.
- **c)** La etiqueta de versión cambia mientras la textura del mapa se funde de la vieja a la nueva.
- **d)** Placa de estado que se reescribe.

### 1.10 Batalla o peligro
**La referencia:**
- **Asedio sobre el mapa de zona (556-608 s), unas 14 cosas en 52 s:**
  - rótulos de facción;
  - rutas enfrentadas;
  - minis;
  - sello «nadie sobrevivió»;
  - **cerco rojo** alrededor del lugar sitiado (608 s);
  - flecha que corta el camino de regreso (176-196 s).
- **Clímax (632-646 s, 14 s):** maqueta 3D del lugar + la carga recreada con modelos.
- **Duelo con fichas** (262-320 s).
- **Amenaza ambiental:** el lugar de noche con un brillo de color (960-966 s).

**En el kit:**
- `modelo` con animaciones de combate, `flecha` y `region` (tinte con borde que late = cerco; `opMax` ≤ .2).
- `aliento`, `nova`, `huevos`, `sello`, `luz`, `noche` y `polvo`.

**Variaciones:**
- **a)** **Mapa (barato, la que más se usa):** rutas de dos colores enfrentadas + minis + cerco rojo + sello.
- **b)** **Clímax:** diorama o mundo real con modelos animados. **Una vez por video.**
- **c)** **Duelo:** dos minis sobre el terreno con medallón y placa de estado encima.
- **d)** **La amenaza funcionando:** el aliento barre la sala, las novas salen de los guardas (K10).

### 1.11 Humor
**La referencia:**
- **972-976 s:** descripción de objeto del juego imitada, con el texto real absurdo como remate.
- **Leones:**
  - 1272 s: minis;
  - 1288 s: 3D de cerca, 3 s, con el medallón clavado en el 3D;
  - 1296 s: cinta de papel «broma, no lore».
- **1340 s:** cenital del puente con el agujero del chiste.
- **901-905 s:** subtítulos opuestos en las dos cabezas.

**El principio:** el remate se dice SECO, con la interfaz del juego o enseñando la cosa. El 3D de remate dura 2-3 s y vuelve.

**Variaciones:**
- **a)** Tooltip u objeto del juego imitado con el texto real gracioso.
- **b)** 3D corto (2-3 s) que ENSEÑA lo gracioso y vuelve al papel.
- **c)** Cinta o sello seco pegado sobre el mapa.
- **d)** Dos minis que «discuten» con subtítulos opuestos.

### 1.12 Corrección, prueba y pregunta abierta
- **Corrección:** el rótulo-pregunta con la idea falsa y una línea roja que lo tacha (89-90 s); luego la flecha y el rótulo con lo correcto. **FALTA** `tachon()`.
- **Prueba o fuente:**
  - ventana de misión imitada con el texto REAL (752-1112 s) → `mg_atlas.mision()`;
  - descripción de objeto → `tooltip()` / `carta()`;
  - cita abajo al centro, en versalitas crema con la fuente en oro (46-58 y 224 s) → `cita()`;
  - libro del juego o página de manual que desliza sobre el mapa oscurecido (212-220 s).
- **Pregunta abierta:** tarjeta con un «?» enorme y cintas de respuesta (928-934 s), o una nota que se llena línea a línea (1360-1372 s).

---

## 2. LA TRANSICIÓN PAPEL → 3D → PAPEL

### 2.1 Medida en la referencia (20-30 s)
**Cada fase cae en la palabra que la nombra.** La subida es lenta y la bajada es rápida.

| Seg. | Fase | Qué se ve | Curva |
|---|---|---|---|
| 20,25-20,5 | Limpieza | Rótulos, conos y línea se apagan JUNTOS en ≈ 0,3 s | Lineal |
| 20,75-21,0 | Etiqueta | Cambia la etiqueta de versión (≈ 0,25 s); el papel queda limpio un instante | Fundido |
| 21,0-21,1 | Tierra plana | El área nueva aparece como textura sombreada de relieve al 30-50 % sobre el papel; las letras del continente siguen visibles | Fundido |
| 21,1-22,5 | Extrusión | El bloque crece desde altura 0, con paredes de estratos en el borde; opacidad de ≈ 0,4 a 1 | easeOut ≈ 1,4 s |
| 21-24 | Cámara | Órbita a la derecha de 30-40° con una subida leve, el bloque en el centro | Desacelera |
| 22,5-25,5 | Bloque macizo | Opaco, relieve exagerado (×3-5); el mar de papel sigue PLANO alrededor | Empuje lento |
| 25,5-26,0 | Bloque → diorama | La pared de delante se disuelve (≈ 0,5 s): prados, coníferas, cascada, ríos hundidos | Fundido |
| 26,3-27 | Rótulo de zona | Serif dorado con contorno (la fuente de entrada a zona del juego), flotando | Fundido ≈ 0,4 s |
| 26,5-28,8 | Diorama | Castillo, árboles, luz cálida desde la izquierda, fondo borroso; casi nada nuevo entra (es el «silencio» visual) | Empuje lentísimo |
| 28,8-29,2 | Vuelta (1) | La cámara sube y se endereza a casi cenital (≈ 20° desde la vertical) | easeInOut |
| 29,2-29,5 | Vuelta (2) | La altura baja a 0; árboles y castillo se desvanecen; empieza el numeral II (29,4) | Rápida |
| 29,5-29,8 | Vuelta (3) | Los colores 3D se funden al mapa pintado ORIGINAL; el rótulo baja al 30 % | Fundido |
| 29,8-30,0 | Papel limpio | Solo el mapa de zona con sus numerales; la cámara sigue a la deriva | — |
| 30,8 → | Primer resaltado | Sublosa con glow, tarjeta-foto, línea (§1.8) | — |

**Duraciones:** subida ≈ 5 s, diorama ≈ 3 s, bajada ≈ 1,2 s, primer resaltado ≈ 0,8 s después de la bajada.

### 2.2 La misma transición en el kit (capa `diorama`)
**Preparación:** `preparar.py diorama` saca `_alt`, `_pin`, `_agua` y `_mont`. Ejemplo que ya existe: `videos/wow_bandas_9dic/atlas/diorama/prueba_hyjal.json`.
- **`claves()` suaviza cada tramo** (smoothstep). Para un easeOut se meten claves cargadas al principio: `[[t,0],[t+.5,.6],[t+1.5,1]]`.
- **Las fases se anclan a palabras:** con `W(frase, "palabra")`, `t0` = la palabra que presenta lo nuevo («apareció») y `tV` = la palabra que nombra el contenido («valle», «bosque», «río»).

| Fase | Claves (ejemplo) |
|---|---|
| Limpieza 2D | Los `dur` de los rótulos de `mg_atlas` terminan en `t0` (salida ≈ 0,3 s) |
| Etiqueta | `insignia` cambia de texto en `t0` |
| Extrusión | `relieve: [[t0, 0], [t0+.5, .35], [t0+1.5, .55], [tV-.2, .6], [tV+.5, 1]]`, solo si `tV − .2 > t0 + 1.5` (es decir, si «valle» cae más de 1,7 s después de «apareció»). Si no, se quitan las dos claves de en medio: `[[t0, 0], [t0+.5, .35], [tV+.5, 1]]`. Por debajo de .55 se ve el bloque con estratos (`zocalo` .9, `estratos` 1.6); al pasar .55 brotan los árboles en «valle» |
| Opacidad | **No hay fundido de opacidad en el diorama.** En `capaDiorama`, `op` solo apaga la malla (`op` ≤ .001) y multiplica el TAMAÑO de los árboles: con `op` .4 el bloque sale 100 % opaco y los árboles al 40 %. La «textura semitransparente» de la referencia (21,1-22,5 s) es **FALTA** (§8). Lo más cercano hoy: `pinturaK` más lento que el `relieve`, para que el bloque suba con la textura del mapa original y la pintura entre después (`pinturaK` va en segundos LOCALES, ver abajo) |
| Desenfoque | `desenfoque: [[t0, 5], [t0+1.5, 9], [t1, 9], [t1+1.2, 5]]`, con `focoRango` .18-.2, **en segundos LOCALES de la toma** (restando `g0` a mano: `[[t0-g0, 5], …]`). `toma()` no pasa a local el `desenfoque` de la escena; copiado tal cual, se queda en su primer valor y `chequeo.py` lo marca como tiempo FUERA de la toma (ERROR «segundo GLOBAL» cuando cae lejos del final de la toma) |
| Cámara (subida) | `t0`: la del papel (`incl` 48-55). De `t0` a `t0+3`: `giro` +30-40, `dist` × .7, `incl` sube un poco o se mantiene (no bajar de 34, porque la pared tapa el valle) |
| Diorama | De `tV+.5` a `t1`: empuje lento (`dist` −5 a −10 %), un solo rótulo de zona (`rotulo` grande o Morpheus dorado) y un solo elemento del juego donde lo pida la voz |
| Vuelta | `t1` = fin de la frase del lugar. Cámara a `incl` ≈ 70 (66-72; por encima de 70 durante ≥ 1 s `chequeo.py` avisa, y aquí se acepta) y `giro` de vuelta en 1,2 s; `relieve: [[t1+.3, 1], [t1+1.0, 0]]`, que también funde la pintura al mapa original; numerales o pines desde `t1+.6`; rótulo de zona fuera en `t1+1.0` |

- **Claves SIEMPRE en orden creciente de tiempo.** `claves()` (atlas.js) recorre la lista en orden y no la ordena: si una clave queda antes que la anterior, el valor salta de golpe. Pasa con facilidad al anclar a dos palabras cercanas (`tV − .2` antes que `t0 + 1.5`). Al armar claves con `W()`, comprobar el orden o quitar las intermedias. `chequeo.py` solo revisa el orden de las claves de CÁMARA; las de las capas y de la escena, no (propuesta en §8): mirarlas a mano.
- **Qué pasa a local `toma()` y qué no** (detalle en `atlas3d_flujo.md` §5.8). Sí: `t0`, `t1`, `t` y las claves de `relieve`, `elev`, `sale`, `op`, `gris`, `tinteK`, `dy`, `intensidad`, `zoom` y `oscuro`. No: `desenfoque`, `pinturaK`, `brilloK`, `focoK`, `sat`, `quema`, `papel` y `abre`. Esos van restando `g0` a mano.
- La prueba de Hyjal baja a `incl` 34-38 en el diorama. La referencia sube un poco. Las dos valen.
- **Lo que no se negocia:**
  - órbita de 30-40° que desacelera;
  - mar o papel plano alrededor;
  - vuelta rápida a casi cenital;
  - termina en el mapa ORIGINAL.

### 2.3 Papel → mundo real → papel (capa `mundo`)
- **Las tres animaciones van juntas** (claves de la toma B de `videos/_kit_atlas3d/tomas.py` y de `atlas3d_flujo.md` §5.5 B):
  - `mapa` (el papel, sin `altura`): `op: [[t0+.7, 1], [t0+1.9, 0], [t1-1.2, 0], [t1-.3, 1]]`;
  - `mundo`, relieve: `relieve: [[t0, .002], [t0+.4, .002], [t0+2.9, 1], [t1-1.6, 1], [t1-.1, .002]]`;
  - `mundo`, opacidad: `op: [[t0+.4, 0], [t0+1.5, 1], [t1-1.0, 1], [t1-.2, 0]]`.
- **El `op` del mundo NO es opcional.** En `capaMundo`, `op` vale 1 si no se da. El `relieve` se recorta a un mínimo de .002 (escribir 0 equivale a .002). Sin `op`, el mundo plano, con la textura horneada del terreno (distinta de la pintura del mapa), tapa el papel desde el primer cuadro de la toma: un salto, no un fundido.
- Como `marco` (WorldMapArea) hace coincidir las u,v, sirven los mismos pines, modelos y cámaras.
- **Cámara:**
  - para enseñar CÓMO es el lugar: `incl` 30-35, plano general bajo y paneo leve (la referencia en 196-200 s, «cámara baja», sin ángulo medido). Entre 25 y 30 `chequeo.py` avisa, y por debajo de 25 da ERROR;
  - para seguir a alguien: `incl` ≥ 65 (las crestas reales tapan).
- **Vuelta:** igual que en el diorama, en ≈ 1,2 s. La cámara sube a casi cenital, el `mundo` baja `relieve` y `op` y el papel vuelve con `op` 0 → 1 (las claves de arriba).

### 2.4 ¿Diorama, mundo real, mapa interior o nada?
1. **¿La frase solo dice DÓNDE?** → nada de 3D: papel + losa (§1.1).
2. **¿Presenta un lugar NUEVO, cuenta un suceso físico o remata algo que hay que VER?** → 3D grande (2-14 s). Si no, papel.
3. **¿Importa la forma VERDADERA** (una ciudad, un pueblo, la entrada de una mazmorra, un puente o una fortaleza reales)? → **mundo real** (`mundo_glb.py`; ≈ 11 min y ≈ 115 MB por 12 casillas: planearlo antes).
4. **¿Se cuenta la zona EN GENERAL** (valles, bosques, montañas), es una zona sin terreno exportable o tiene que volver al mismo papel? → **diorama**.
5. **¿Es un INTERIOR** (mazmorra, banda, cueva con mapa en la guía del juego)? → **el mapa original del interior**, inclinado, con su ruta, la sala en losa con glow y las amenazas funcionando (K10_guarida). Nunca el `corte` genérico.
6. **¿Es una escena con personajes** (fogata, reunión, duelo)? → clip real primero (§R34). Si no hay clip, el diorama con modelos en pose (pendiente en el motor: fuego, chispas y lluvia).

---

## 3. CÁMARA

**Convención del kit:** `incl` = grados SOBRE el horizonte (90 = cenital). «X° desde la vertical» de la referencia equivale a `incl` = 90 − X.

**Esta es LA tabla de cámara del kit** (a la que remite `estilo_atlas3d.md` §1, regla 6). Sale de la referencia (mapa del continente rasante, 35-45° desde la vertical, con las letras en perspectiva; mapa de zona, 20-30°) y dice, plano por plano, qué hace `chequeo.py` con esos valores. Dos planos chocan hoy con el chequeo (la mesa y el empalme); sus excepciones están propuestas en §8. Si `atlas3d_flujo.md` §5.7, `atlas3d_capas.md` §4 o `estilo_atlas3d.md` §8.8 dan otra cifra, manda esta.

**Ancho visible:** con el `fov` 35 del kit y cuadro 16:9, el ancho que se ve a la altura del punto de mira es ≈ **1,12 × `dist`** (el mapa mide 100 de ancho). Para que una zona ocupe un % del ancho: `dist` ≈ ancho_de_la_zona ÷ (1,12 × %).

| Plano | `incl` | `dist` | Encuadre | `desenfoque` | Qué dice `chequeo.py` | Uso |
|---|---|---|---|---|---|---|
| Mesa del cartógrafo | 35-50 | 90-150 (toma A del kit: 150 → 88) | Mapa entero sobre la mesa; picado de 3/4 | 6-8 | Hoy: por debajo de 45 sin 3D grande, AVISO «rasante» (se acepta en la mesa; excepción «mesa» propuesta en §8) | Abrir, cerrar y el bonus: empuje rápido de ≈ 2 s hasta el papel (0-3 s) |
| Continente (papel) | 45-55 | La que deje la zona al 15-25 % del ancho; tope 90 | Vecinos y costa enteros; letras del continente en perspectiva | 6-8 | Normal: 45-70 | Ubicación, rutas largas, distancias |
| Región (mosaico) | 55-65 | Según el ancho de las zonas | Varias zonas | 5-7 | Normal | Rutas regionales |
| Zona (mapa de zona) | 60-70 | La que deje la zona al 50-70 % del ancho | La zona protagonista domina el cuadro | 5-8 | Normal | Base del 60 % del tiempo |
| Interior (mapa de mazmorra) | 50-58 | 34-46 (K10) | Recorrido del jugador | 8 | Normal | §2.4, punto 5 |
| Primer plano de un punto | 45-55 | 16-28 | Un lugar, una mini | 8-10 | Por debajo de 45 sin 3D grande, AVISO | Cerca del borde del mapa, nunca menos de 44 (se ve el cielo) |
| Diorama | 34-55, en órbita | 40-52 en su punto alto | Bloque centrado | 8-10 | Con 3D grande (`relieve` > .5) se permite hasta 30 | El momento de lo nuevo |
| Mundo real | 30-35 «cómo es»; ≥ 65 para seguir a alguien | 7-20 | — | 6-9 | Con 3D grande, hasta 30; de 25 a 30, AVISO; por debajo de 25, ERROR | Lugar verdadero |
| Casi cenital | 66-70 | — | — | 3-5 | Por encima de 70 durante ≥ 1 s, AVISO. Si ese tramo por encima de 70 dura ≥ 2 s y llega a más de 80, ERROR | Solo en la vuelta del 3D y en revelaciones («el corazón del valle», 204 s). Nunca como base |
| Empalme cenital | 88-89 | La de una toma × la escala entre los dos mapas | — | — | Hoy no tiene excepción: la toma A del kit (por encima de 70 de 6,2 a 8,9 s, pico 89) da ERROR «plano CENITAL». Para no darlo, que el tramo por encima de 70 dure < 2 s por toma (subir de ≈ 66 a 89 en ≈ 1,2 s y fundir en 0,6 s): queda en AVISO. Excepción «empalme» propuesta en §8 | Cambio de mapa (`CENITAL_A`/`CENITAL_B`, ver «Empalmes») |

- **El vacío al borde del mapa se arregla con `orla` (.35 en todos los mapas) y acercando la cámara o moviendo `u,v` hacia dentro, NUNCA subiendo la inclinación a 70-76.** Subirla aleja el plano del de la referencia, que va rasante con las letras en perspectiva. Antiejemplo: K9 de `wow_bandas_9dic` (continente a `incl` 70-76 con `dist` 84-94). Antes del render final, la prueba magenta (`estilo_atlas3d.md` §8.8).

**Movimiento:**
- **Deriva o empuje continuo:** 2-5 % del cuadro cada 4 s (≈ 0,5-1,2 % por segundo).
- **Mientras se lee un rótulo:** casi quieta (< 0,3 % por segundo).
- **Órbita del diorama:** 10-13° por segundo, desacelerando.
- **Cambios de escala (continente ↔ zona):** zoom continuo de 1,5-3 s + fundido de textura de 0,6 s. **Nunca un corte.**
- **Curva del kit:** Fritsch-Carlson por defecto: pasa por cada clave sin frenar y solo frena al principio y al final de la toma. No meter claves de más, porque cada clave es un cambio de intención.

**Profundidad de campo:** SIEMPRE. Del 15 al 30 % del borde borroso, con la zona nítida. En los acercamientos fuertes solo el rótulo queda nítido (1304 s).

**Empalmes entre escenas:**
1. **Entre capas de mapa:** fundido encadenado con la cámara EN MOVIMIENTO. Las flechas, rutas y rótulos se quedan quietos encima mientras cambia la textura de abajo (333-336 s).
   - **En el kit hoy:** «empalme» de 0,6 s con `CENITAL_A`/`CENITAL_B` (`videos/_kit_atlas3d/tomas.py`), las dos cámaras a `incl` 89, con `dist` multiplicada por la escala entre los dos mapas (`D_EMPALME × ESC_CREST`) e `y` = la altura de lo que se ve en cada una (la cara de la losa en A, el papel en B). El cenital dura lo justo al final de una toma y al principio de la otra. Ojo: hoy la toma A da ERROR en `chequeo.py` (ver la fila «Empalme cenital» de la tabla).
   - **La referencia empalma INCLINADA.** Para calcarla: la misma `incl` y el mismo `giro` en las dos tomas, `dist` multiplicada por la escala, `y` = la altura de lo que se ve en cada mapa y `u,v` convertidas al otro mapa. Con los dos mapas planos (`relieve` 0) la imagen coincide igual que en cenital. **[probar]:** no se ha hecho todavía en el kit.
2. **Del 3D al papel:** siempre por aplanado (§2), nunca por corte.
3. **Corte seco:** solo al cambiar de tipo de imagen (clip, cinemática, arte) o de tono (una cita dramática), y de vuelta al mapa.
4. **Del mapa al archivo:** una tarjeta sobre el mapa que crece a pantalla completa (337 y 1220 s).
5. **«Zambullida»** (zoom-blur de 0,45 s): es nuestra, no de la referencia. Máximo 1-2 por video.

---

## 4. RITMO

| Medida | Valor de la referencia | Regla para nosotros |
|---|---|---|
| Algo nuevo entra en el cuadro | Cada 2-4 s (556-608 s: 14 cosas en 52 s) | Planear los eventos sobre las palabras de `timeline.json`. Un plano de papel sin nada nuevo en > 5 s = relleno |
| Duración de un plano de mapa | 20-60 s si va creciendo | En SECUENCIA YT, partirlo con clips (≤ ~20 s seguidos de animación, §R48): receta en §4.1 |
| Cambio de plano o de capa | Cada 8-15 s de media | — |
| Insertos (archivo, arte, 3D) | 4-15 s | — |
| 3D grande | 2-14 s por tramo, ≈ 5 % del total (≈ 15 tramos en 23 min) | ≤ 5-8 % del video; el clímax en 3D, una vez |
| Limpieza entre ideas | Mapa limpio 0,5-1 s (72, 352, 1064 s) | Apagar los rótulos de la idea anterior ANTES de que entre la siguiente |
| Escalonado de rótulos | ≈ 0,7 s | — |
| Entradas | Losa ≈ 0,15 s con destello del borde (30,8-30,9 s); tarjeta 0,1-0,2 s; línea guía 0,3-0,4 s; ruta 1-2 s; rótulo ≈ 0,3 s con subida de ≈ 5 px | Son la META, no lo que hace el kit hoy. Losa: ver la nota de abajo |
| Salidas | Fundido de ≈ 0,3 s, todo junto al cerrar la idea | Nada sale «de golpe» a media frase |
| Silencios visuales | El diorama aguanta ≈ 3 s con solo un empuje y un rótulo; la balanza aguanta 15 s con un solo movimiento lento | Después de un golpe fuerte, 1-3 s sin nada nuevo. Un ★ lento puede aguantar toda una cita |

**Estructura de un capítulo en la referencia:**
1. Mapa (dónde).
2. Archivo o cinemática (la prueba).
3. Mapa (la consecuencia).
4. Artefacto ★ (el dilema).
5. Mapa.

**Cómo se pasa de una idea a la siguiente:**
1. Limpieza del mapa.
2. Placa de capítulo.
3. Cambio de la etiqueta de época.
4. Cambio de capa con fundido y zoom.

**La entrada de la losa: la meta y lo que hace el kit hoy** (comprobado en `capaLosa` y en `ZONA()` de `videos/wow_bandas_9dic/atlas/tomas.py`):
- **Referencia:** sube en ≈ 0,15 s con un destello del borde y se queda con su glow. Si después el glow late o se queda fijo: **[medir]** (30,8-31 s).
- **Kit hoy:**
  - el glow crece en proporción a la elevación (`op × elev/elev_máx × brilloK`);
  - late SIEMPRE, entre 0,70 y 1,00 (un seno de 2,4 rad/s, un ciclo cada ≈ 2,6 s), y no hay forma de dejarlo fijo;
  - no hay destello de entrada;
  - `ZONA()` sube `elev` en 0,8 s y `sale` en 0,45 s, más lento que la referencia.
- **Para acercarse sin tocar el motor** (**[probar]** en un cuadro antes de usarlo en serio):
  - subida corta: `elev: [[a, 0], [a+.3, elev]]` y `sale: [[a-.05, 0], [a+.2, 1]]`;
  - destello con `brilloK`, que no tiene tope y el halo es aditivo: `brilloK: [[a+.2, 1], [a+.3, 1.8], [a+.45, 1]]`, en segundos LOCALES (`toma()` no lo convierte).
- **FALTA** (§8):
  - en `capaLosa`: un `destello` de entrada (el filete al máximo ≈ 0,15 s al llegar) y un `pulso` configurable (0 = fijo);
  - que `ZONA()` suba en 0,25-0,3 s cuando pase al kit (`atlas3d_flujo.md` §10).

### 4.1 Partir un plano largo con clips (SECUENCIA YT, §R48)
**De qué se parte:** en SECUENCIA YT la capa de abajo es la secuencia de clips reales de `beats.json`. Las tomas del Atlas entran en `efectos.py` como FX `video` a cuadro entero (`TOMAS`, al principio de `FX`) y la tapan. Lo que va DESPUÉS en la lista `FX` se dibuja encima (`atlas3d_flujo.md` §7.1).

**Dónde cortar:**
- en la frase que nombra algo que tiene clip real (un jefe, una cinemática, una misión), por §R34;
- el inserto dura ≥ 3 s (en la referencia, 4-15 s);
- cada tramo de animación seguida dura ≤ ~20 s.

**Manera 1, la preferida (toma todavía sin render): partir la toma en `tomas.py`.**
- **Dos llamadas a `toma()`** que dejan el hueco del clip: `toma("K5a", g0, c0, capas_a, cam_a)` y `toma("K5b", c1, g1, capas_b, cam_b)`. `c0` = el principio del inserto (la palabra − .2) y `c1` = su final. `_lista.json` recibe las dos ventanas y `efectos.py` arma los dos FX solo, cada uno con su fundido (`entra`/`sale` .4). Los nombres nuevos se añaden a `_LUGARES` de `efectos.py` (hoja de promesas visuales).
- **En el hueco `[c0, c1]` se ve el beat de abajo.** Si no es el clip que nombra la voz, se pone un FX `video` con el clip correcto en esa ventana, después de `TOMAS`.
- **Cada ventana lleva solo sus capas.** Lo que entra después de `c0` va solo en K5b; si no, `chequeo.py` dice «FUERA de la toma» o «segundo GLOBAL».
- **Continuidad:** volver del clip al mapa es un corte seco permitido (§3, «Empalmes», punto 3), así que K5b puede abrir con otro encuadre.
  - Para que parezca el MISMO plano que siguió vivo: la primera clave de cámara de K5b = donde estaría la de K5a en `c1` siguiendo su deriva.
  - Lo que estaba arriba en K5a ya está arriba desde el primer cuadro de K5b, sin volver a entrar. Una losa: `ZONA(mapa, zona, [(c1 - 2, t_baja)])`. Sus claves quedan 1-2 s en el pasado, `claves()` devuelve el valor final y su polvo ya terminó. Con claves más de 5 s en el pasado, `chequeo.py` avisa «muy negativo»: mejor un valor fijo.

**Manera 2 (toma ya renderizada, sin volver a renderizar): el clip ENCIMA, en `efectos.py`.**
- Un FX `video` con el clip a cuadro entero (sin `ancho`), puesto DESPUÉS de `TOMAS` en `FX`, con `de`/`a` = la ventana del inserto y `entra`/`sale` .3-.4. Es la única pieza a cuadro entero que va encima de una toma, y a propósito.
- **La toma sigue corriendo debajo:** lo que pase en ella durante el clip NO se ve. En esa ventana la toma solo debe tener deriva de cámara (nada de losas, banderas, rutas o rótulos que entren). La capa 2D anclada (`atlas3d_flujo.md` §7.2) también se corta en esa ventana.
- Al acabar el clip, la toma reaparece más adelante: un corte seco de vuelta al mapa (permitido).
- **Lo que cuesta:** segundos de render tirados, y `chequeo.py` ve ahí un hueco sin nada nuevo (punto 2) porque no sabe del clip: ese aviso sobra.

**Cómo se comprueba hoy:** `chequeo.py` todavía no mide la animación seguida. A mano, con `atlas/tomas/_lista.json` (ventanas globales): se juntan las tomas pegadas (hueco < 3 s entre el final de una y el principio de la siguiente) y se mira que ningún tramo pase de ~20 s sin un inserto de clip (manera 1 o 2). La propuesta para que lo haga el chequeo está en §8.

---

## 5. ACABADO: tipografía, paleta, luz, materiales y etiquetas

**Mapa de la pantalla (dónde va cada cosa):**
```
┌───────────────────────────────────────────────────────────────┐
│ • ÉPOCA (naranja pasado / cian hoy)       VERSIÓN DEL MAPA o  │
│   FUENTE: título · detalle [portada]      ROSARIO DE SELLOS   │
│ [tarjeta-foto]                               [tarjeta-foto]   │
│              rótulos junto a su lugar, con línea              │
│                 LA ZONA (50-70 % del ancho)                    │
│ PLACA DE CAPÍTULO /                          LEYENDA (≥ 3     │
│ PROCEDENCIA (lore viejo/nuevo)  «CITA» + fuente  colores) /   │
│                                               logo del archivo │
└───────────────────────────────────────────────────────────────┘
```

**Tipografía:**
- **Rótulos y etiquetas:** serif romana en VERSALITAS (Cinzel Black) en crema `#efe3c8`, con una línea de relación debajo en minúscula DORADA (`#c9a45a`) y más chica. Siempre nombre + dato, nunca el nombre solo. `mg_atlas.rotulo` hoy pinta el subtítulo en crema: **ajustarlo a oro**.
- **Rótulo de entrada a zona y placa de nombre de las minis:** la fuente del juego (FRIZQT o MORPHEUS, dorada con contorno; la placa de nombre va en verde).
- **Tarjetas de papel y citas:** serif de libro. Las citas, abajo al centro con su fuente en oro.
- **La narración no lleva subtítulos.**

**Paleta:**

| Uso | Color |
|---|---|
| Caja de rótulo | Marrón casi negro `#1e140c` al 85-90 % de opacidad |
| Filo de la caja | Dorado `#c9a45a`, 1-2 px |
| Texto | Crema `#efe3c8` |
| Caballeros o la orden | Naranja `#d9662a` |
| Horda | Rojo `#b3261e` |
| Culto o vacío | Morado `#6b3fb8` |
| Ogros | Cuero `#9a6a3c` |
| Alianza o Ventormenta | Azul `#2f5fb5` |
| Etiqueta «HOY» | Cian (el ÚNICO color frío de la interfaz) |

Nada de neón, hologramas ni tintes sobre el mapa (§R44).

**Luz:**
- **Sol:** una luz direccional cálida desde arriba a la izquierda (`sol` ≈ [-40…-50, 60-70, …]) que NO cambia durante la toma. Sombras paralelas suaves bajo losas, tarjetas y minis.
- **Noche:** solo cuando la voz cuenta algo de noche (tormenta, cánticos).
- **Viñeta:** marcada en las 4 esquinas, más oscura arriba (`gradacion`).

**Materiales:**
- **Losa:** la textura del PROPIO mapa (`tinteK` .03) + canto oscuro + sombra.
- **Minis:** el material del juego. Estatuas de mármol o yeso blanco (**FALTA**).
- **Diorama:** color del mapa proyectado desde arriba + estratos en las pendientes.
- **Mesa:** madera, utilería real del juego y vela con sombras.

**Partículas:** `polvo` cada vez que algo sale de la tierra (losa, bandera, mini que sube); el usuario: «esos efectos sencillos son los que dan la diferencia». No hay motas flotando sobre el mapa (solo en la mesa).

**Límites:**
- máximo 3 losas arriba;
- rótulos o sellos separados ≥ 300 px;
- leyenda de colores en cuanto hay ≥ 3 facciones en losas;
- `region` con `opMax` ≤ .2 y apagada antes de un acercamiento;
- banderas de 4.5-6 en las vistas generales.

**Lo inseguro se dice en pantalla:**
- «esquema» en rutas y lugares deducidos;
- tachón para lo falso;
- cinta «broma, no lore».

---

## 6. CÓMO IMPROVISA EL AUTOR Y CÓMO IMPROVISA CLAUDE

### 6.1 Catálogo de ★ de la referencia y por qué funciona cada una
De sus 41 técnicas, ≈ 22 salen UNA sola vez. El kit fijo (rótulo, losa, tarjeta, ruta, medallón, mini, etiquetas) es solo el idioma; cada idea fuerte se lleva su propio artefacto.

| ★ (seg.) | La frase pedía… | El artefacto | Principio |
|---|---|---|---|
| Estandarte de Farholde Keep (30-38) | «los estandartes de los caballeros» | Estandarte de tela colgado junto a la sublosa, sin taparla | **El sustantivo concreto se vuelve objeto** (el que el usuario puso de ejemplo) |
| Conos de montaña con línea roja (15-20) | «un muro de montañas» | Conitos de tinta en fila sobre la costa + línea roja | La metáfora se hace literal sobre el papel |
| Del papel al relieve (20-30) | «apareció un valle» | El mapa viejo levanta la tierra nueva | **Lo nuevo nace de lo viejo**, en su sitio |
| Cortinilla antes/después (76-81) | «empujó la costa» | Recuadro con dos estados y una barra | El cambio = dos estados comparables |
| Tachón (89-90) | «no, no son las Tierras Altas» | Rótulo-pregunta tachado | **Se adelanta al error del espectador** |
| Diorama del mapa del WC1 (111-115) | «una aldea del primer Warcraft» | Losetas del mapa de 1994 en 3D | Hace tangible un mapa viejo |
| Losa que se quema (173-175) | «la Horda la quema» | La losa se carboniza y solo queda la torre | **El verbo le pasa al mapa** |
| Duelo con fichas (262-320) | quién venció y en qué estado quedó | Dos modelos con placa de estado que cambia | El estado como juego de mesa |
| Bifurcación (400-404) | «¿le sigues o defiendes al pueblo?» | La ruta se parte en dos colores | **La decisión ES una ruta** |
| Rótulos opuestos (436) | dos lecturas del mismo acto | Dos rótulos y el emblema en medio | Simetría = controversia |
| Balanza (445-461) | ¿juramento o pueblo? | Balanza que se inclina despacio | **Lo abstracto se vuelve objeto de mesa**, con tiempo |
| Tablón de versiones (476 → 1152) | versiones que se contradicen | Fichas que se clavan, con sellos | Crece en el video: la memoria del espectador |
| Estatua con inscripción (589, 620) | una frase grabada, un héroe | Mármol y la frase resaltada | Memoria y cita en un objeto |
| Hilera memorial (653-690) | la lista de los caídos | Estatuas una a una; el desaparecido en gris | **Estado de cada uno, de un vistazo** |
| Descripción de objeto con remate (972-976) | un ojo de jefe «blandito» | Tooltip del juego con el texto real | **El juego cuenta el chiste** |
| Losas apiladas con leyenda (829-848) | tres bandos que no se tocan | Tres colores juntos + leyenda | Territorio = relación |
| Letras resaltadas (901-905) | el parecido de dos nombres | Se encienden las letras comunes | La pista se ve, no se explica |
| Arco a otro continente (924) | «navegó a Kalimdor» | Se aleja y dibuja el arco | La escala sale del cuadro |
| Cifrado con candado (948) | información que no se puede leer | Glifos + candado | Lo oculto, literal |
| Lista que se marca (1116-1120) | la pista que se cumplió | Casillas que se marcan una a una | La recompensa del espectador atento |
| Cintas de acusación (1144) | cada bando acusa al otro | Cintas de papel sobre cada bando | La opinión pegada al territorio |
| Tarjetas de proceso (1328-1348) | cómo se diseñó | «Idea» → «Prueba» | El detrás de cámara como documento |

**Los 8 principios de improvisación** (para sacar los tuyos):
1. **El sustantivo concreto se vuelve objeto** (estandarte, cabeza en caja, ojo, barcos). Si existe en el juego, se usa el modelo o el ícono REAL.
2. **El verbo le pasa al mapa:** quemar, inundar, partir, cercar, helar, sembrar, cortar el camino.
3. **La relación abstracta se vuelve objeto de mesa:** balanza, tablón, lista, estatua, moneda.
4. **La interfaz del juego es la prueba o el remate:** misión, tooltip, libro, placa verde.
5. **Lo nuevo nace de lo viejo, en su sitio:** sin corte, con transformación.
6. **El estado cambia en su sitio:** placas que se reescriben, la estatua gris.
7. **Adelantarse al error del espectador:** tachón y corrección.
8. **La escala sale del cuadro cuando la historia sale del lugar:** alejarse, arco, regla.

### 6.2 MÉTODO: cómo dirige Claude cada toma (en orden, por cada frase)
1. **Subrayar la frase:** ¿cuál es el sustantivo concreto y cuál el verbo? ¿Qué tiene que VER el espectador en ESTE segundo (§R34)?
2. **Clasificar el tipo de frase** (§1) y sacar la receta base.
3. **¿Ya salió esa forma?** Revisar las tomas anteriores del video y la sección «Formas 3D» del `ESTADO.md` de los 2 videos anteriores del canal. Si sale igual, cambiar de variación o inventar.
4. **Buscar el ★:**
   - ¿hay un objeto que exista en el juego (modelo, ícono, doodad, estandarte, criatura)?
   - ¿hay un verbo que le pueda pasar al mapa?
   - ¿la idea es una relación (dilema, versiones, conteo, parecido, comparación) que pide un objeto de mesa?

   Elegir UNO por toma, el que mejor cuente ESA frase, y anotarlo.
5. **¿Hace falta 3D grande?** Solo si presenta un lugar nuevo, narra un suceso físico o remata algo que hay que ver. Si sí, decidir el modo con §2.4. Si no, papel.
6. **Forma del lugar desde su fuente:** el mapa del juego (zona, mazmorra), wow.export o la wiki. Contornos con `preparar.py zona` o con `cv2.findContours` sobre el mapa (K10). Nunca a ojo, nunca de plantilla.
7. **Coreografía sobre las palabras:** `W(frase, "palabra")` para cada entrada; limpieza antes de la idea siguiente; cámara quieta mientras se lee. Comprobar 1 evento cada 2-4 s sin amontonar.
8. **Comprobaciones:**
   - el mapa de fondo es el ORIGINAL, con sus letras;
   - glow en la zona con foco;
   - un ícono en cada punto nombrado;
   - se ve la CARA en cada medallón;
   - las fotos van ancladas con línea;
   - etiqueta de época y de fuente al día;
   - nada se entierra ni queda fuera de su losa (`ZONA(..., puntos=)`);
   - ninguna sublosa sube dentro de una losa levantada (§1.8: sobre el mapa de zona, o la losa de la zona hundida antes);
   - claves en orden creciente de tiempo, y `desenfoque`, `pinturaK` y `brilloK` en segundos LOCALES (§2.2);
   - un `mundo` lleva su `op` 0 → 1 → 0, además del `relieve` (§2.3);
   - en SECUENCIA YT, ningún tramo de animación seguida pasa de ~20 s sin clip (§4.1).
9. **Registrar:**
   - en el `ESTADO.md` del video, § **«Formas 3D»**, una línea por toma: modo · escenario · encuadre · ★;
   - en § **«Animaciones nuevas»** lo que se construyó (§R48);
   - en `estilo_atlas3d.md`, cada pieza nueva del kit.

### 6.3 Ejemplo resuelto: `K10_guarida` (wow_bandas_9dic)
- **Antes:** la Guarida de Onyxia salía con el corte lateral genérico de montaña, el mismo de otras 5 tomas. El usuario lo rechazó.
- **Fuente de la forma:** el mapa de la Guía de mazmorras del juego (zamimg `2159-1`, ×4), inclinado (`incl` 50-58), con `desenfoque` 8. El contorno real de la sala sale del mapa con `cv2`.
- **Dirección por frase:**

| La voz dice… | Lo que se ve |
|---|---|
| «amuleto» | El `sello` rojo se enciende en el portal (la llave de acceso) |
| «huevos que se abren si te acercas» | La `ruta` baja por el túnel y las nidadas (`huevos`) se abren a su paso; salen crías |
| «cuatro guardas con nova de fuego» | Cuatro `nova` en el pasillo (efecto funcionando, §R34) |
| «tres fases» | La sala sube en `losa` con glow rojo (`brillo`) y polvo; la sombra de la dragona (`soloSombra`) la rodea |
| «aliento… lo que tenga enfrente» | El `aliento` barre la sala |

- **Por qué funciona:** cada palabra tiene su imagen, el lugar tiene SU forma, y las amenazas se ven funcionando en vez de escritas. No se parece a ninguna otra toma del video.

---

## 7. ANTIPATRONES (cosas que el usuario ya rechazó)
- El mismo corte o maqueta en varias tomas («Illidan dentro de una montaña»).
- La vista general con todas las zonas levantadas y cada una de su color («se ve feo»).
- Borrar las letras del mapa o teñirlo (sepia, holograma).
- Usar el 3D para UBICAR.
- Losas con tinte fuerte que tapan el mapa.
- Personajes en fantasma, silueta o brillo.
- Tarjeta de personaje sin cara.
- Cambio de mapa brusco al entrar a una zona (tiene que ser empalme).
- Cámara que tiembla con el relieve.
- Banderas o casas enterradas.
- Regiones teñidas vistas de cerca.
- Flechas planas «básicas».
- Una mesa sin sombras y con utilería primitiva.

## 8. PIEZAS QUE FALTAN EN EL KIT (cada una cuenta como animación nueva al construirla, §R48)
- `mg_atlas.tarjeta_foto()`: marco crema de 6-8 px, giro de 1-3°, pie nombre/época, sombra y línea punteada que se dibuja de la tarjeta al lugar en 0,4 s.
- **Placa de nombre verde del juego** sobre las minis.
- `insignia`: punto naranja (pasado) o cian (hoy) y segunda línea de FUENTE con portada; procedencia abajo a la izquierda.
- `rotulo`: subtítulo en oro.
- `regla()` (corchete de distancia), `tachon()`, `silueta()` (comparación de tamaño), `contador()`, leyenda de colores.
- Cortinilla antes/después; efectos sobre la losa (quemar, inundar, helar, corromper).
- Material `marmol` para estatuas y caídos; cintas de papel y sellos de tinta en 3D sobre el mapa.
- Diorama con modelos en pose (fuego, chispas, lluvia, la fogata M2): ver `estilo_atlas3d.md` § Pendiente.
- En el motor (`atlas.js`), lo que estos recetarios piden y hoy no existe:
  - `capaLosa`: `destello` de entrada (≈ 0,15 s) y `pulso` configurable (0 = glow fijo); hoy late siempre entre 0,70 y 1,00 (§4);
  - `auraLosa`: que el halo siga a `suelo()` (la cara de la losa de debajo) en vez de quedarse a y = 0,9, para que una sublosa dentro de una losa levantada tenga halo (§1.8);
  - `capaDiorama`: `op` como fundido de verdad (material transparente con `opacity = op`, como en `capaMundo`), para la textura semitransparente del principio de la subida (§2.2);
  - `toma()` (al pasar al kit, `atlas3d_flujo.md` §10): que pase a local `desenfoque`, `pinturaK`, `brilloK`, `focoK`, `sat`, `quema`, `papel` y `abre`, y que `ZONA()` suba en 0,25-0,3 s.
- **Propuestas para `nucleo/atlas3d/chequeo.py`** (no hechas: el 2-dic otro flujo lo estaba reescribiendo y no se tocó):
  - **Punto 9, animación seguida (SECUENCIA YT, §R48):** en un video con `efectos.py` o `beats.json`, juntar las tomas pegadas de `_lista.json` (hueco < 3 s) y avisar dónde el tramo pasa de ~20 s (1 s de tolerancia), con el segundo local y global de los 20 s. Advertir que no ve los clips que `efectos.py` pone encima (§4.1, manera 2). Con `--secuencia` / `--sin-secuencia` para forzarlo o apagarlo.
  - **Claves desordenadas en capas y escena:** hoy solo revisa las de cámara. Una clave con un tiempo menor que la anterior = ERROR (`claves()` salta de golpe, §2.2).
  - **Excepción «mesa»:** en una toma con `escritorio`, sin aviso de «rasante» hasta `incl` 35 (tabla de §3).
  - **Excepción «empalme»:** un tramo cenital pegado al principio o al final de la toma, con ≤ 2 s por encima de 80, es el empalme del kit: sin ERROR (hoy la toma A de `_kit_atlas3d` lo da).
- **[medir]**, cuando haya herramientas de video (NexLev se renueva el 7-dic, o el método del navegador integrado):
  - entrada y vaivén del estandarte de Farholde (≈ 32-38 s);
  - si el glow de la sublosa late o se queda fijo;
  - la salida exacta de las tarjetas-foto;
  - la inclinación exacta del diorama a los 26-28 s.
