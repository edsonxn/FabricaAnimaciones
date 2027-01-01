# Kit ATLAS 3D: referencia EXHAUSTIVA de capas, escena y cámara (atlas3d_capas.md)

Todo lo que se puede poner en una toma del kit, sacado de `nucleo/atlas3d/atlas.js` leído completo el 2-dic-2026 (1861 líneas, three.js r160), no de memoria ni del doc viejo. Cada valor por defecto de las tablas está comprobado contra el código. Si `atlas.js` cambia, se actualiza aquí en la misma sesión. **Revisión del 2-dic (críticos):** `atlas.js` ya tiene 1941 líneas y 26 tipos (+ `huellas`, `mirada`, `ventisca`, hechas para `videos/_atlas_tamriel`; §1, sección propia pendiente).

**Este documento es el DICCIONARIO de capas, no el recetario.** Los números de dirección tienen UNA fuente y aquí solo se citan:
- cámara por plano y desenfoque de la vista general → `docs/estilo_atlas3d.md` §8.8 + los umbrales de `nucleo/atlas3d/chequeo.py` (resumen en §4 de este archivo);
- la transición 2D → diorama → 2D → `docs/estilo_atlas3d.md` §3.3 (mismos números que `atlas3d_gramatica.md` §2.2; aquí §7 la traduce a claves sin cambiar una cifra).
Si una cifra de este archivo no coincide con esas fuentes, mandan ellas y se corrige aquí.

Documentos hermanos:
- `docs/estilo_atlas3d.md`: estilo, flujo de producción y lecciones.
- `docs/referencia_azeroth_mapped_out.md`: el lenguaje que copiamos, escena por escena. Aquí se cita como «ref. §n» o por segundo.
- `docs/reglas_globales_completas.md` § R51 (kit = base, Claude dirige), § R44 (cara en tarjeta, mapas originales), § R34 (lo nombrado se ve), § R48 (≥ 3 animaciones nuevas por video).

Ejemplos que se pueden copiar:
- `videos/_kit_atlas3d/tomas.py`: escritorio, mosaico con losas, relieve de Crestagrana, mundo real y modelos.
- `videos/wow_bandas_9dic/atlas/tomas.py`: helpers `MAPA`, `PAPEL`, `ZONA`, `POLZ`, `adentro`, `toma`, `polvo`, `bandera`, `flecha` y `crias` (líneas 1-210), y la toma `K10_guarida` al final, que es el ejemplo del estilo nuevo.
- `videos/wow_bandas_9dic/atlas/diorama/prueba_hyjal.json`: el diorama.

---

## 0. LAS REGLAS DEL USUARIO MANDAN SOBRE TODA ESTA REFERENCIA (2-dic-2026)

Este documento dice qué PUEDE hacer el motor. Lo que DEBE hacerse lo deciden estas reglas, citadas tal cual. Una capa que las contradiga no se usa aunque exista.

| # | Palabras del usuario | Qué significa con las capas |
|---|---|---|
| 1 | «Úsalos como lo usan aquí [youtu.be/7flHDUYyEo4]. El 3D no debe ser siempre, solo cuando sea necesario… fusiónalo con nuestro kit actual. Documenta el kit bien. Necesitamos calcar ese estilo.» | En la referencia, el 3D grande (`diorama` y `mundo`) ocupa ~5 % del video y cada tramo dura 2-14 s. Lo demás es `mapa` plano inclinado con `desenfoque`, `losa`, minis (`modelo` pequeño), `flecha` y la capa 2D. El 3D entra solo si la voz (a) presenta un lugar NUEVO o dice cómo es, (b) narra un suceso físico o (c) remata algo que hay que VER. Nunca sirve para ubicar (ref. §3). |
| 2 | Glow alrededor de las zonas con foco. El mapa de fondo es el ORIGINAL del juego, con sus letras gigantes (no se borran); el detalle y el 3D solo aparecen cuando se resalta una zona. | La base es una capa `mapa` con la pintura original, `relieve: 0` y `gris` .25-.3. La zona que se resalta va en `losa` con su `textura` de zona y su `brillo` (el glow está encendido por defecto). No se borran las letras del continente. |
| 3 | La transición 2D → 3D → 2D: al alejarse vuelve al mapa 2D ORIGINAL con su textura original. | `diorama` con `relieve` 0 → 1 → 0. Con relieve 0 es idéntico al mapa, así que no se ve la costura. En el modo mundo: `mapa` con `op` 1 → 0 → 1 contra `mundo` con `relieve`/`op`. |
| 4 | Dos modos: el diorama recreado del mapa pintado (como Riverglades) y el mundo REAL de wow.export (como el acercamiento a Villa del Lago del primer video del kit). | Capa `diorama` (§5.4) o capa `mundo` (§5.5). Nada más vale como 3D grande. |
| 5 | **REGLA DE ORO:** «debes de proponer siempre nuevas animaciones según el guion lo pida… el kit o estilo es la base pero Claude toma dirección… ese tipo de improvisaciones [la bandera de Farholde Keep] las necesito de ti: improvisar cada escena y que tú dirijas y decidas qué quedaría mejor y cómo». | Al menos 1 elemento propio por toma, sacado de la frase (R51), y al menos 3 animaciones nuevas por video (R48). Las capas de este documento son un vocabulario, no plantillas. Si falta la pieza que pide la voz, se programa una capa nueva (§9). |
| 6 | «No recicles escenarios… hablas de Illidan dentro de una montaña y no era así». Los modelos y PNJ del juego SÍ se repiten; la FORMA de una escena 3D (escenario, corte, composición, encuadre) NUNCA. | `corte` queda **PROHIBIDA COMO PLANTILLA** (§5.18). Ninguna toma copia la composición de otra, ni en el mismo video ni entre videos: ni misma caja de diorama con el mismo encuadre, ni mismo escritorio, ni misma secuencia de cámara. Cada lugar real toma su forma de su fuente (mapa del juego, mapa de mazmorra, wow.export). |
| 7 | En una tarjeta de personaje se le ve la cara. Los mapas son el original con un ícono en cada punto. | Retratos sacados del `modelo` con `--cuadros --png` y recortados desde arriba (R44). Cada cosa que se nombra en el mapa lleva su ícono, mini o pin con su rótulo. **El marcador por defecto NO es la `bandera`** (§5.11): esa solo cuando la voz habla de estandartes, de dueños o de una toma del lugar. |

**Antes de escribir una toma**, contestar dos preguntas: ¿qué tiene que VER el espectador en esta frase?, y ¿qué pieza propia la cuenta mejor? Después se eligen las capas.

---

## 1. Cómo funciona el motor (lo mínimo para no equivocarse)

- **Entrada.** `atlas.html?escena=/videos/.../toma.json`. `servidor.py` sirve la raíz `C:\FabricaAnimaciones`, así que todas las rutas del JSON empiezan por `/videos/...` o `/nucleo/...`. Además hace de puente a wow.zamimg.com en `/zam/...`, con caché en `E:\FabricaAnimaciones\cache_zam`.
- **Parámetros de la URL:**
  - `escena`, obligatorio.
  - `png=1`: fondo transparente; `cuadro()` devuelve PNG con alfa.
  - `vivo=1`: bucle en tiempo real desde `E.de`.
  - `t=<s>`: dibuja un solo cuadro.
- **Salida.** `window.cuadro(t)` dibuja el instante `t` y devuelve un dataURL (JPEG calidad .94, o PNG). `window.anclas()` da `{id: [x, y, visible]}` en píxeles del último cuadro. `window.LISTO` vale true al terminar de cargar; si algo falla, `window.ERROR` guarda la pila.
- **Determinista.** Todo depende solo de `t`: el azar sale de `rnd(semilla)`. Ningún reloj, ningún `Math.random`. Por eso `render.py` puede pedir cuadros en cualquier orden.
- **Render** (CLAUDE.md: «renders siempre con `fab.py`»; aquí, el script del kit):
  - `python nucleo/atlas3d/render.py <toma.json> <salida.mp4>` → el video (de `de` a `a`, 30 fps por defecto) y `<salida>.anclas.json` con las anclas de cada cuadro.
  - `--cuadros t1 t2 …` → JPEG sueltos para revisar.
  - `--png` → `_color.mp4` + `_alfa.mp4`.
  - `--url` → dirección para verla en vivo.
- **Unidades.** El mapa mide **100 unidades de ancho** (`MAPA`) y `D = 100 · alto/ancho` de fondo; sin mapa, D vale 66,7. 1 unidad = 1 % del ancho del mapa. `u, v` = fracción del mapa, con (0, 0) arriba a la izquierda (norte arriba). El eje x va a la derecha (u), el y hacia arriba y el z hacia el sur (v).
- **Orden de carga.** Las capas se cargan en el orden de la lista `capas` (con `await` las que cargan archivos). Tres excepciones o requisitos:
  - **`mapa` va PRIMERO**: fija `D`, la textura que heredan `losa` y `diorama` (`E._texturaMapa`) y el relieve (`alt`).
  - `escritorio` se aplaza al final aunque esté primero en la lista.
  - Las `anclas`/`anclasXYZ` de la escena se registran después de todas las capas: si un id se repite, pisa al `ancla` de la capa.
- **Despacho.** Un `if/else` por `c.tipo` al final de `atlas.js`. **Un `tipo` mal escrito se ignora EN SILENCIO**: no da error, la capa simplemente no sale. Revisar siempre con `--cuadros`.
- **Cada cuadro hace esto:** (1) corre todos los `actualizables` (una función por capa); (2) actualiza la luz día/noche; (3) coloca la cámara; (4) dibuja, con profundidad de campo si `desenfoque` > 0.05; (5) proyecta las anclas.

**Los 23 tipos de capa documentados aquí** (más 3 nuevos al final de la tabla, sin sección todavía):

| tipo | Qué es | Escala de uso en la referencia | Restricción del usuario |
|---|---|---|---|
| `mapa` | Plano del mapa: papel, zona o mazmorra; relieve opcional | Base del 90 % del video | Mapa ORIGINAL; vista general plana |
| `losa` | Zona recortada que sube con canto, sombra y glow | ~40 veces | ≤ 3 arriba a la vez; `tinteK .03` para ver el mapa de zona |
| `region` | Zona teñida pegada al relieve, con borde que late | Cerco o territorio | `opMax` ≤ .2 |
| `diorama` | La zona sube del papel como maqueta y vuelve | 3D grande, 2-14 s | Solo lugar nuevo o «cómo es» |
| `mundo` | El mundo REAL de wow.export alineado al papel | 3D grande, 2-14 s | Solo si importa la forma verdadera |
| `escritorio` | Mesa del cartógrafo con utilería del juego | Abrir y cerrar (~2 %) | Composición distinta en cada video |
| `vela` | Vela del juego con luz que titila y da sombras | Con el escritorio | — |
| `flecha` | Cinta 3D heráldica en arco, con punta de lanza | Rutas (~15) | Color por bando |
| `ruta` | Línea punteada que se dibuja sobre el terreno | Caminos recorridos | — |
| `luces` | Faroles que se encienden uno a uno por un camino | Noche | — |
| `bandera` | Asta 3D que sube del suelo y paño que ondea | **Ninguna:** el estandarte de Farholde es un ícono PLANO colgado a un lado (ref. §2E); la `bandera` 3D es adaptación nuestra | Solo si la voz habla de estandartes, dueños o una toma; nunca como pin genérico |
| `polvo` | Bocanadas y terrones cuando algo sale de la tierra | Acompaña a losas y modelos | — |
| `niebla` | Nubes que derivan | Bruma o tormenta | — |
| `arboles` | Bosque en un polígono: con `modelos` = árboles/rocas/utilería DEL JUEGO (§5.14 b, regla 8-dic); sin él, procedural solo para el diorama de papel | Close-up con relieve | — |
| `modelo` | Modelo glTF del juego (PNJ, criatura, edificio) | Minis todo el video | Nada de `fantasma`/`silueta`/`brillo` con personajes |
| `sello` | Círculo de runas que se enciende y gira | Pieza del 2-dic | Ejemplo de improvisación, no plantilla |
| `pozo` | Agua encendida con remolino | Pieza del 2-dic (sin estrenar) | Ídem |
| `arbol_mundo` | Árbol enorme que crece (Nordrassil) | Pieza del 2-dic (sin estrenar) | Ídem |
| `aliento` | Cono de fuego que barre | Pieza del 2-dic | Ídem |
| `huevos` | Nidada que tiembla y se abre | Pieza del 2-dic | Ídem |
| `nova` | Anillo de fuego que se abre y se repite | Pieza del 2-dic | Ídem |
| `corte` | Montaña genérica vista de lado con cámaras huecas | Ref. 7:40 de otro video | **PROHIBIDA COMO PLANTILLA** |
| `luz` | Luz puntual de color con halo | Se hizo para el corte | El borde del halo tira a morado (§5.17) |
| `huellas` | Pisadas de bota que aparecen por una ruta a paso constante (`ruta`, `t0`, `dur`, `paso`, `tam`, `lado`, `color`, `op`, `dy`, `fresca`) | Pieza del 2-dic (`_atlas_tamriel`: «siete mil pasos») | Ejemplo de improvisación, no plantilla. Sección pendiente: leer su cabecera en `atlas.js` |
| `mirada` | Rayo recto y fino de un punto alto a otro, con destello donde toca (`de`, `a`, `dyDe`, `dyA`, `t0`, `dur`, `t1`, `color`, `ancho`, `op`) | Pieza del 2-dic (`_atlas_tamriel`: «desde su cumbre se ve…») | Ídem |
| `ventisca` | Remolino de copos alrededor de un punto que en `abre` se aparta y aclara (`u`, `v`, `radio`, `alto`, `n`, `tam`, `t0`, `abre`, `vel`, `color`, `op`, `semilla`) | Pieza del 2-dic (`_atlas_tamriel`: «una ventisca que solo se abre con la Voz») | Ídem. `abre` es un tiempo: pasarlo a local (§8) |

---

## 2. `claves()`, `P(u, v, dy)` y `suelo()`: el idioma de todas las capas

### 2.1 `claves(k, t, def)`: valores animables

| Forma | Resultado |
|---|---|
| ausente (`undefined`/`null`) | el `def` que pone cada capa (por eso las tablas dan un valor por defecto) |
| número | constante |
| `[[t0, v0], [t1, v1], …]` | antes de `t0` vale `v0` y después del último, el último. Entre dos claves interpola con **suavizado por tramo** (smoothstep): **frena y arranca en CADA clave** |

- Las claves van **ordenadas por t**. Dos claves con la misma `t` dan un salto instantáneo: `[[2, 0], [2, 1]]` cambia de golpe en t = 2.
- Una lista que no sea de pares (`[0, 1]`, un texto) rompe la capa.
- La cámara NO usa `claves()`: tiene su propia curva sin frenos (§4).
- **Para un movimiento continuo, pocas claves.** Cada clave intermedia es una parada.
- Los tiempos son LOCALES a la toma: el JSON empieza en 0. Si `tomas.py` escribe en segundos globales del video, `toma()` tiene que convertir TODOS los tiempos (§8).

### 2.2 `P(u, v, dy)`: dónde se para cada cosa

`P(u, v, dy) = (x, y, z) = ((u − .5)·100, suelo(u, v) + dy, (v − .5)·D)`.

`suelo(u, v)` es la altura del terreno en ese punto: la más alta entre:
1. el relieve del `mapa` (`alt` × `relieve` en unidades) o, si hay `mundo`, el del mundo real;
2. cada `diorama` (su altura × su `relieve` 0-1, ver la trampa de §5.4);
3. **la cara de cualquier `losa` visible** (`op` > .01) que contenga el punto, salvo las que tienen `pisa: false`.

Por eso **lo que se coloca con `P()` sube con la losa, el diorama o el mundo**: `modelo` (con `u, v`), `bandera`, `ruta`, `luces`, `arboles`, `polvo`, `niebla`, `region`, `sello`, `pozo`, `arbol_mundo`, `aliento`, `huevos`, `nova`, los extremos de `flecha`, las anclas de escena `[u, v, dy]` y las anclas de `losa`, `region` y `bandera`.

**No usan `P()`:** `modelo` con `xyz`, `corte`, `luz`, `anclasXYZ`, `vela` y la utilería del `escritorio` (estas dos van a la altura de la mesa, y = −0,25).

Cuando una losa cambia de altura se incrementa `verSuelo`, y las flechas recalculan su arco solo en ese momento. Fuera de 0-1, `P()` sigue funcionando: x y z se extrapolan y la altura se queda en la del borde.

---

## 3. Claves de ESCENA (raíz del JSON)

| Clave | Tipo | Por defecto (código) | Efecto |
|---|---|---|---|
| `capas` | lista | obligatoria | las capas, en orden (§1) |
| `camara` | lista de claves | obligatoria | ver §4 |
| `de` | s | 0 | inicio del render (render.py) y del modo `vivo` |
| `a` | s | **obligatoria** en render.py | fin del render (tiempo absoluto, no duración) |
| `ancho`, `alto` | px | 1920, 1080 | tamaño del cuadro |
| `sol` | [x, y, z] | `[-40, 70, -30]` | posición del sol (apunta al origen). El de serie = luz desde arriba a la izquierda con la cámara en `giro` 0, como en la referencia (ref. §6). K10 usa `[-40, 70, 30]` |
| `noche` | claves 0-1 | 0 | sol y cielo de día → noche; el sol baja de 2,3 a 0,55 y el cielo de 1,55 a 0,5. El fondo va a `#05060c`. También enciende las `luces` |
| `luz` | número | 1 | multiplica la intensidad del sol y del cielo. **0 no funciona** (el código cambia 0 por 1); para oscurecer, usar 0,05 |
| `fondo` | color | `#1b160f` | color de fondo (se ignora con `png=1`) |
| `desenfoque` | claves, px a 1080p | 0 = apagado | profundidad de campo: radio máximo del desenfoque. La referencia la usa SIEMPRE (ref. §2D): **nunca 0** (sin clave = ERROR del chequeo; 0 durante ≥ 1 s = AVISO; máximo < 4 = AVISO). Vista general 6-8, rasante 8-10 (K10: 8), diorama 5 → 9 → 5 (§7, estilo §3.3). Si se anima con claves en segundos globales, `toma()` tiene que pasarlo a local (§8) |
| `focoRango` | fracción | .18 | franja nítida alrededor del punto al que mira la cámara (± fracción de su distancia) |
| `curva` | bool | true | false = cámara del modo viejo, que frena en cada clave |
| `anclas` | `{id: [u, v, dy]}` | — | puntos 3D (con `P`, siguen a losas y relieve) que se proyectan a píxeles para la capa 2D |
| `anclasXYZ` | `{id: [x, y, z]}` | — | ancla en coordenadas del mundo (corte, objetos con `xyz`) |

**Sombras del sol:** mapa de 4096 px y caja de ±70 unidades alrededor del origen (el `escritorio` la amplía a ±115). Fuera de esa caja no hay sombra del sol.

**Anclas:** `visible` = 1 si el punto está delante de la cámara y dentro del cuadro (con un margen del 20 %). **No hay prueba de oclusión**: un ancla detrás de una montaña sigue saliendo «visible», y el rótulo 2D se pinta encima del cerro. Comprobarlo en el cuadro.

---

## 4. CÁMARA (`camara`: lista de claves)

| Clave | Por defecto | Efecto |
|---|---|---|
| `t` | — | instante de la clave (local) |
| `u`, `v` | — (obligatorias en cada clave) | punto del mapa al que mira |
| `dist` | — (obligatoria) | distancia al punto, en unidades |
| `incl` | — (obligatoria) | **elevación** en grados sobre el horizonte: 90 = cenital, 0 = rasante horizontal |
| `giro` | 0 | rumbo de la cámara. 0 = la cámara está al SUR mirando al norte (mapa derecho). +90 = la cámara se pone al ESTE mirando al oeste (el norte queda a la derecha) |
| `fov` | 35 | campo de visión vertical |
| `y` | — | altura del punto mirado (fija) |
| `sobre` | — | mira a `suelo(u, v) + sobre`: el suelo exacto, que cuenta losas y diorama. Para un personaje en una cima |
| `lineal` | — | solo en el modo viejo: el tramo que llega a esta clave va lineal |

- Sin `y` ni `sobre`, la cámara mira a `sueloSuave`: el suelo promediado en un disco de radio `max(.02, dist·.006)` en u. Así no sube y baja con cada montaña.
- **Trampa:** sin relieve (papel plano, solo losas), `sueloSuave` devuelve 0 y la cámara mira al papel aunque la losa esté levantada. Si eso descuadra, usar `y` o `sobre`.
- **Curva** (por defecto, con más de 2 claves): interpolación monótona de Fritsch-Carlson por parámetro. Pasa por cada clave sin frenar ni pasarse de largo, y solo frena al principio y al final. **Cada clave necesita `u`, `v`, `dist` e `incl`**: si falta una, sale NaN y el cuadro se va a negro.
- Con 2 claves o `curva: false`: cada tramo va con smoothstep (frena en cada clave) o lineal si la clave de llegada lleva `lineal: true`.
- El foco de `desenfoque` = `dist` de la cámara en ese instante.
- **Orientar un modelo hacia la cámara:** los modelos de wow.export miran a +X, así que un modelo de cara a una cámara con `giro` g lleva `giro` g − 90 (± 30 para un 3/4).

**De la referencia a números** (ref. §2D: la referencia mide «grados desde la vertical» y aquí `incl` = 90 − ese valor). **Fuente única:** `estilo_atlas3d.md` §8.8 (vista general) y §3.3 (diorama), más los umbrales de `chequeo.py` (`INCL_MIN, INCL_MAX = 45, 70`; `INCL_MIN_3D = 30`; `INCL_HORIZONTE = 25`; `INCL_CENITAL = 80`; `DESENFOQUE_MIN = 4`). Esta tabla los resume; no los cambia.

| Situación | En la referencia | En el kit (`dist` · `incl` · `desenfoque`) |
|---|---|---|
| Continente o mundo DE CERCA (contexto: la zona ocupa el 15-25 % del ancho) | 35-45° de la vertical | `incl` 45-55, `desenfoque` 6-8. Si la prueba magenta enseña el vacío, acercar o subir hacia 60 |
| **Vista general amplia** (continente o mundo enteros: rutas largas, varias zonas a la vez) | — | `dist` ≤ 90 · `incl` 60-70 · `desenfoque` 6-8, **nunca 0**. Más de 70 solo si la prueba magenta lo exige (el chequeo da AVISO por encima de 70 durante ≥ 1 s y ERROR por encima de 80 durante ≥ 2 s). `orla .35` siempre |
| Mapa de zona | 20-30° de la vertical | `incl` 60-70 |
| Interior de mazmorra sobre su mapa original (K10) | — | `dist` 34-46 · `incl` 50-58 · `desenfoque` 8, `focoRango` .2 |
| Rasante del diorama | — | `incl` 34-40, solo mientras `relieve` ≈ 1 (el chequeo admite hasta 30 con 3D grande) |
| Vuelta del 3D al papel | ≈ 20° de la vertical | `incl` 68-72 (§7) |
| Cenital | casi nunca | Solo el empalme de cambio de mapa (`incl` 88-89, menos de 2 s). Más de 80 durante ≥ 2 s = ERROR |

**Antiejemplos pendientes de arreglo** (chequeo del 2-dic sobre `videos/wow_bandas_9dic/atlas/tomas/`): `K7_cruce`, `K8_horda_mundo` y `K9_craneos`, las únicas rutas por el mundo del código, van **sin `desenfoque`** (ERROR) y con la vista general a `dist` 88-94 e `incl` 70-76 sostenida (K9: de 12 a 65 s; AVISO «muy cenital»). No copiarlas: el modelo es el ejemplo trabajado de §7 C.

- La zona protagonista ocupa del 50 al 70 % del ancho del cuadro.
- Deriva lentísima: 2-5 % del cuadro cada 4 s.
- Casi quieta mientras se lee un rótulo.

---

## 5. LAS CAPAS, una por una

Para cada capa: para qué sirve, cuándo usarla según la referencia, la tabla de parámetros (por defecto = lo que pone el código), lo que se anima con claves, cómo se lleva con suelo, losas, dioramas y anclas, y sus trampas. «Claves» = acepta `[[t, v], …]`.

### 5.1 `mapa`: la base de todo

**Para qué:** el plano del mapa ORIGINAL: el papel del continente, el mapa de zona o el mapa de mazmorra (K10: el mapa de la Guía de mazmorras, zamimg `2159-1` ×4). Con `altura` y `relieve`, el relieve SUBE desde el propio dibujo (close-up de una zona, como la toma B de Crestagrana).

**Cuándo (ref. §2A, §7.1):**
- El fondo SIEMPRE es un mapa original del juego, inclinado y con `desenfoque`.
- Vista general = papel del continente PLANO (`relieve 0`) y algo apagado (`gris` .25-.3); en `wow_bandas_9dic` es el helper `PAPEL()`.
- **No se borran las letras gigantes del continente** (en `papel.py`, `BORRAR_LETRAS = False`).
- El relieve va solo en una toma aparte de close-up, nunca en la vista general.

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `textura` | url | obligatoria | imagen del mapa. Fija `D` por su proporción y la heredan `losa` y `diorama` |
| `altura` | url PNG | sin relieve | canal rojo = altura 0-1 (`preparar.py alturas`); se lee a ≤ 1024 px de ancho |
| `suavizar` | px | apagado | desenfoca el PNG de altura antes de leerlo (quita grumos y burbujas); 3-6 |
| `aplanar` | `[[u, v, radio, h?]]` | — | explanadas bajo ciudades: el radio va en unidades y se funde hasta 1,6·radio; `h` 0-1 opcional (si no, la media del disco). Solo con `altura` |
| `relieve` | claves, **UNIDADES** | 0 | altura máxima del relieve en unidades del mundo (Crestagrana: 6,5). **No es 0-1** como en `diorama`/`mundo` |
| `segs` | entero | 400 | subdivisiones a lo ancho (× (1 + 2·orla)). Para papel plano bastan 64 |
| `orla` | fracción | 0 | el mapa sigue más allá de su borde, en espejo, gris y oscurecido, y con el relieve cayendo: la cámara nunca ve el vacío. Usar .3-.35 |
| `falda` | color o `false` | `#3a3122` | plano 6× más grande bajo el mapa (y −0,05); `false` la quita (con escritorio) |
| `tinte` | color | `#ffffff` | color del tinte |
| `tinteK` | claves 0-1 | 0 | tiñe el mapa según su luminosidad |
| `gris` | claves 0-1 | 0 | desatura hacia sepia (solo fuera del `foco`, si lo hay) |
| `oscuro` | claves 0-1 | 0 | oscurece (solo fuera del `foco`) |
| `sat` | claves | 1 | saturación: 0 = blanco y negro, > 1 = más color |
| `foco` | url PNG | — | máscara de `preparar.py foco`: lo blanco NO se agrisa ni se oscurece |
| `focoK` | claves | 1 | fuerza de esa máscara |
| `quema` | claves 0-1 | **1 con `escritorio`**, 0 sin él | borde del papel raído y quemado con ruido (lo de fuera se descarta) |
| `op` | claves | sin manejo (opaco) | solo si se da: opacidad del mapa y de la falda. Por debajo de .5 deja de escribir profundidad |
| `sombra_propia` | bool | false | el relieve se hace sombra a sí mismo |

**Animable:** `relieve`, `quema`, `op`, `gris`, `oscuro`, `tinteK`, `focoK`, `sat`.

**Suelo:** su `alt` × `relieve` es el suelo de `P()`. Si hay una capa `mundo`, este mapa NO aplica su relieve (se queda plano) y el suelo pasa a ser el del mundo. Con `escritorio`, el papel ondula según la clave `papel` del escritorio.

**Trampas:**
- Va primera en `capas`.
- Con `relieve` > 0, una `losa` plana se entierra: usar `region` o una toma aparte.
- `gris`, `oscuro`, `sat` y `tinteK` del mapa **no pasan a `losa` ni a `diorama`** (cada una tiene su material). Un mapa con `gris` .28 y un diorama encima en relieve 0 dejan la zona más viva que el resto (§5.4).
- Cada vez que `relieve` cambia se recalculan todos los vértices: lento con `segs` 400 + orla.
- **Dos capas `mapa`** (un fundido de escala, ref. 333-336 s) sí se pueden. Pero `D` lo fija la última, las dos están a la misma altura (se pelean en profundidad mientras ambas son opacas) y `E._texturaMapa` cambia a la última. Fundir con `op`.
- `papel.py` todavía borra los rótulos del MAR (inpaint); las letras del continente se quedan.

### 5.2 `losa`: resaltar = levantar (con GLOW)

**Para qué:**
- La zona de la que habla la voz se recorta con su contorno real y sube con canto, sombra y un **halo de luz** alrededor (el glow del usuario).
- Con `textura` = mapa de zona en las mismas u,v, es «el mapa de zona encima del papel del continente» (ref. §2C.2).
- Con `tinte` + `tinteK` .3-.5 es un territorio de facción coloreado (ref. 64-68 s, 829-848 s).

**Cuándo (ref. §2C.1, unas 40 veces):**
- Cada vez que se nombra un lugar o se compara a las facciones.
- La losa sube en la palabra (en la referencia entra en ~0,15 s con un destello del borde) y se hunde cuando la voz pasa a otra cosa.
- **Máximo 3 arriba a la vez.**
- El resto del mapa no se oscurece mucho: «resaltar es levantar, no oscurecer».

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `poligono` | `[[u, v]]` | obligatoria | contorno REAL (`preparar.py zona`, `mosaico.py`, `papel.py` → `zonas.json`, `cv2.findContours` como `SALA_POL` en K10). Nunca a ojo |
| `textura` | url | la del mapa | otra imagen EN LAS MISMAS u,v (mapa de zona sobre el papel) |
| `grosor` | unidades | 1,2 | alto del bloque. El bisel suma .12·grosor arriba y abajo, así que la cara queda a 1,12·grosor sobre la base |
| `elev` | claves, unidades | 0 | sube la losa entera |
| `sale` | claves 0-1 | 1 | 0 = hundida (oculta); 1 = asoma su grosor |
| `op` | claves | 1 | opacidad |
| `tinte` | color | `#ffffff` | color de facción |
| `tinteK` | claves | **.5** | ¡el valor por defecto lava el mapa! `.03` = se ve el mapa original (la regla); .3-.5 con `tinte` = facción |
| `gris`, `oscuro` | claves | 0 | apagar la losa (una zona que «pierde») |
| `canto` | color | `#2a2418` | paredes |
| `brillo` | color o `false` | `#ffc65a` | **GLOW**: cinta de luz aditiva en el papel alrededor del borde + filete de luz en la cara de arriba + canto que brilla un poco. `false` lo apaga |
| `brilloAncho` | unidades | 2,2 | ancho del halo en el papel |
| `brilloK` | claves | 1 | multiplicador del glow |
| `ancla` | id | — | punto sobre el centro de la cara (+0,3) |
| `centro` | [u, v] | centroide | dónde va el ancla |
| `pisa` | bool | true | false = no cuenta como suelo |

**Animable:** `elev`, `sale`, `op`, `tinteK`, `gris`, `oscuro`, `brilloK`.

**Cómo se enciende el glow:** intensidad = `op` × (`elev` / mayor `elev` de sus claves) × `brilloK` × un pulso de .85 a 1. Llega al máximo cuando la losa llega a su elevación más alta. **Con `elev` 0 no hay glow.**

**Suelo:** la cara (`elev` − grosor·(1 − `sale`) + 1,12·grosor) es suelo dentro del polígono mientras `op` > .01. Todo lo que va con `P()` encima sube con ella. Un pin en la frontera se mete en su zona con `adentro()` (`tomas.py` de wow_bandas).

**Trampas:**
- **Bisel de losa hundida:** con `sale` 0 la cara todavía queda .12·grosor por encima del papel. Si no se escondiera, el bisel asomaría como una línea negra. Por eso la losa se oculta sola cuando `sale` ≤ .002 u `op` ≤ .01. Para que salga desde el papel: `sale` 0 → 1 y `elev` 0 → x (`ZONA()` ya lo hace: `sale` 0 → 1 en .45 s y `elev` en .8 s).
- Mientras `op` > .01, una losa oculta por `sale` 0 sigue contando como suelo a .12·grosor. Bajar `op` a 0 cuando se hunde.
- El halo del glow se dibuja a **y = 0,9 fija** y no sigue al relieve: está pensado para papel plano. En un mapa con relieve queda enterrado o flotando.
- La losa es plana: con relieve se entierra (usar `region`).
- **Con cámara rasante (incl ≲ 30°) el GLOW pinta puntos negros en el filete de la cara** (comprobado en `_atlas_tamriel` G_cerro, comparando con `brillo: false`). En vistas rasantes: `brillo: false` y `canto` claro.
- En el mapa del mundo va más baja (`elev` 1,3, `grosor` .8).
- Acompañarla con `polvo` en su `poligono` al subir: `ZONA()` lo pone solo.

### 5.3 `region`: zona teñida pegada al relieve

**Para qué:** marcar un territorio o un cerco cuando el mapa tiene relieve (una losa plana se enterraría). Una malla copia la altura del suelo dentro del polígono, con color translúcido de borde suave y una línea de contorno que late.

**Cuándo:**
- Cerco rojo alrededor de un lugar sitiado (ref. 608 s).
- Área de influencia sobre relieve.
- En papel plano es mejor la `losa`, que es lo que hace la referencia.

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `poligono` | `[[u, v]]` | obligatoria | contorno |
| `color` | color | `#c0302a` | relleno |
| `borde` | color | `#ffd27a` | línea del contorno (late entre .75 y 1) |
| `opMax` | número | .45 | opacidad máxima del relleno. Usar **≤ .2** |
| `op` | claves | 1 | encendido y apagado |
| `elev` | claves, unidades | 0 | la despega del suelo (se suma a +0,15) |
| `suma` | bool | false | mezcla aditiva (brilla en vez de teñir) |
| `segs` | entero | 90 | resolución |
| `ancla`, `centro` | id, [u, v] | —, centroide | ancla sobre el centro (+1 + elev) |

**Animable:** `op`, `elev`.

**Suelo:** sigue a `suelo()` en cada cuadro, así que se sube a losas, diorama y mundo.

**Trampas:**
- De cerca es una sábana de color y sus bordes cruzan la cámara: apagarla antes de un acercamiento.
- Reconstruye la malla en cada cuadro: no abusar.

### 5.4 `diorama`: modo 1 del 3D grande (Riverglades)

**Para qué:**
- La zona de la que se habla SUBE del mapa como maqueta pintada y al alejarse VUELVE a ser el mapa original.
- Es una malla propia sobre `caja`, con la MISMA textura del papel en el mismo sitio: con `relieve` 0 es idéntica al mapa.
- Al subir: el suelo crece desde las alturas del dibujo dentro del `poligono`, la zona sube un `zocalo` como bloque con paredes de ESTRATOS, y la textura se funde con la `pintura` (colores del mapa sin letras ni íconos): roca a franjas en las laderas, agua azul que se mueve, prados con luz.
- Los árboles brotan en lo verde, llano y seco.

**Cuándo (ref. §2B, §3, §7.5-7.6):**
- La voz presenta una zona NUEVA o dice cómo es: «apareció un valle».
- 2-14 s, una vez por lugar.
- **Sube lento (~5 s) con la cámara bajando a rasante y orbitando 30-40°; se queda ~3 s; vuelve rápido (~1,2 s)** a una cámara más cenital (`incl` 68-72), y ahí aparecen los marcadores. Receta con números: §7 A (= `estilo_atlas3d.md` §3.3).
- El mar de papel nunca sube.
- `desenfoque` sube con el relieve (5 → 9) y vuelve a 5, nunca a 0.

Preparar: `python nucleo/atlas3d/preparar.py diorama <mapa_original.jpg> u0,v0,u1,v1 <carpeta/base> [--lado 1024] [--montes 1] [--agua .6] [--detalle .35]` (valores del código) → `_alt.png`, `_pin.png`, `_agua.png`, `_mont.png` y `_rec.jpg`. Revisar `_mont.png`: en blanco tiene que quedar SOLO la montaña dibujada.

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `caja` | [u0, v0, u1, v1] | obligatoria | rectángulo del mapa base (el mismo que en `preparar.py`) |
| `altura` | url | obligatoria | `<base>_alt.png`; se lee a ≤ 768 px |
| `pintura` | url | obligatoria | `<base>_pin.png` |
| `aguaMapa` | url | `pintura` con `_pin.png` → `_agua.png` | máscara del agua (si no carga, no hay agua) |
| `textura` | url | la del mapa | la que se ve con relieve 0 |
| `poligono` | `[[u, v]]` | la caja metida .01 | forma de la zona (pared del bloque) |
| `relieve` | claves **0-1** | 0 | la subida, que también funde la textura |
| `pinturaK` | claves 0-1 | = `relieve` | separa el fundido de color de la subida |
| `alto` | unidades | 7 | altura de las montañas |
| `zocalo` | unidades | .9 | bloque con paredes (0 es válido) |
| `exagera` | potencia | 1,15 | exageración de las alturas |
| `suavizar` | px | 1,2 | desenfoque de las alturas |
| `borde` | px | 2,2 | desenfoque de la máscara: chico = pared vertical |
| `segs` | entero | 420 | resolución |
| `estratos` | frecuencia | 1,6 | franjas de roca |
| `roca`, `agua` | color | `#7a5234`, `#3f7fb4` | colores |
| `tinte` | color | `#ffffff` | — |
| `op` | claves | 1 | **solo esconde** (> .001); no funde |
| `arboles` | objeto | sin árboles | `{n: 500, tam: .5, semilla: 11, coniferas: .8, manchas: 2.2, pendiente: .5, color: '#35582c', color2: '#7d7a2e'}`; `manchas` = bosquecillos (más alto, más juntos) |

**Animable:** `relieve`, `pinturaK`, `op`.

**Árboles:** brotan entre `relieve` .55 y ~1, cada uno a su tiempo, y se encogen al bajar.

**Suelo:** su altura cuenta en `suelo()`, así que modelos, banderas y flechas se paran encima.

**Trampas:**
- **Desfase durante la subida:** la malla sube con `suave(relieve)` y `suelo()` con `relieve` lineal. A medio camino, lo que va encima flota (relieve < .5) o se hunde (> .5), hasta ~10 % del alto (los árboles, entre .55 y .9). Coincide en 0 y en 1: meter los modelos y banderas cuando el relieve llega a 1.
- No hereda `gris`, `oscuro`, `sat` ni `quema` del mapa. Con un mapa base apagado (`gris` > 0), la zona del diorama se ve más viva aunque esté en 0 (eso marca la costura). En la toma del diorama: mapa sin `gris`, o asumirlo como foco.
- `op` no funde: para salir, `relieve` → 0.
- La `caja` y los PNG tienen que salir del mismo recorte.

Ejemplo de los CAMPOS (no de la dirección): `prueba_hyjal.json` (relieve `[[1.4, 0], [4.2, 1], [8.6, 1], [10.6, 0]]`, desenfoque `[[1.2, 0], [4.2, 9], [8.8, 9], [10.6, 0]]`, cámara de `incl` 88 → 38 → 34 → 88, `giro` 0 → −14 → −4 → 0). **Es una prueba técnica y NO se copia su dirección:** el chequeo del 2-dic le da 2 ERROR (plano cenital `incl` 88 durante 2,5 s al principio y al final) y 2 AVISO (desenfoque 0 al principio y al final); además orbita solo 14°, no 30-40°. La dirección buena es la de §7 A.

### 5.5 `mundo`: modo 2 del 3D grande (el mundo REAL de wow.export)

**Para qué:** el terreno, los WMO y los M2 reales del juego (un GLB armado por `mundo_glb.py`), escalados y centrados para que **sus u,v coincidan con las del mapa de papel**. Así sirven los mismos modelos, pines y cámaras.

**Cuándo (ref. 40-46, 74-76, 96-102, 196-200 s):**
- Cuando importa la forma verdadera: una ciudad, un pueblo, una fortaleza en la costa, la entrada de una mazmorra, unas ruinas.
- 2-6 s y de vuelta al papel.
- Nunca como fondo de una vista general (ref. §7.1).

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `gltf` | url | obligatoria | GLB de `mundo_glb.py` |
| `marco` | [x0, x1, z0, z1] | caja del terreno | rectángulo del mapa de papel en coordenadas del juego (WorldMapArea; Crestagrana `[-1570.83, -3741.67, -8575, -10022.92]`). **Sin marco, el mundo sale girado 180°** respecto al papel. Un marco invertido espeja ese eje |
| `giro` | grados | 0 | gira el GLB (norte arriba) |
| `exag` | número | 1 | exagera la altura |
| `relieve` | claves 0-1 | (sin animar) | solo si se da: el mundo crece desde plano (el paso papel → mundo) |
| `op` | claves | 1 | opacidad de todos los materiales |

**Animable:** `relieve`, `op`.

**Suelo:** reemplaza el suelo de toda la toma por una rejilla de 512 sacada de los vértices del terreno. `P()`, los modelos, las flechas y `sueloSuave` de la cámara caen sobre el suelo real. Las losas siguen contando encima.

**Receta del paso papel ↔ mundo** (kit, toma B):
- `mapa` sin `altura`, con `op` `[[9.6, 1], [10.8, 0], [37.8, 0], [38.7, 1]]`.
- `mundo` con `relieve` `[[8.9, .002], [9.3, .002], [11.8, 1], [37.4, 1], [38.9, .002]]` y `op` `[[9.3, 0], [10.4, 1], [38.0, 1], [38.8, 0]]`.

**Trampas:**
- Poner el `mapa` antes, para que `D` salga del papel.
- Carga en ~7 s; un GLB de 12 casillas pesa ~115 MB.
- Lo que cae fuera de la planta del terreno, o muy bajo tierra, se esconde solo.
- Las crestas reales tapan lo que camina: cámara alta (`incl` ≥ 65) o claros reales.
- Sobran las casas, árboles y faroles hechos a mano.
- El modo de mezcla del juego viaja en el nombre del material (`_B3`/`_B4` aditivo; `_B5`/`_B6` se esconden).
- El comentario del código menciona `luzK`, pero **no está implementado**.

### 5.6 `escritorio`: la mesa del cartógrafo

**Para qué:**
- Mesa de madera con relieve (normal y rugosidad), utilería DEL JUEGO (tomos, copa y botella de wow.export) más tintero y pluma procedurales, sombras de contacto, viñeta y polvo en el aire.
- El mapa se vuelve papel ondulado con el borde quemado mientras está sobre la mesa.

**Cuándo (ref. 0-3, 1196-1204, 1372-1380 s; ~2 %):** abrir y cerrar el video (y el bonus). La cámara arranca en un picado de 3/4 y baja hasta el papel. **R51: cada video con otra composición** (otra utilería, otro encuadre, otra luz), nunca la misma mesa.

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `utileria` | lista | `UTILERIA_DEF` (2 pilas de tomos, copa, botella, tintero, pluma) | cada pieza: `{gltf` o `tipo: libro/vela/tintero/pluma/copa/botella, u, v, giro, alto` o `escala, dy, respaldo, sombra: false, boca}`. `u, v` pueden salir de 0-1 (fuera del papel) |
| `papel` | claves 0-1 | 1 → 0 antes de que suba la primera losa (`[[0, 1], [t1 − .6, 1], [t1 − .1, 0]]`); 1 si no hay losas animadas | ondulación del papel y esquinas levantadas |
| `vineta` | claves | .55 | viñeta (× (.45 + .55·papel)) |
| `polvo` | bool | true | motas en el aire mientras hay papel |
| `semilla` | entero | 5 | vetas de la madera |

**Animable:** `papel`, `vineta`.

**Suelo:** la mesa está en y = −0,25, fuera del suelo de `P()`. Activa `E._papel`, que hace ondular el `mapa` y sube su `quema` por defecto a 1. Amplía la caja de sombra del sol a ±115.

**Trampas:**
- Se procesa al final aunque esté primero.
- Necesita la capa `mapa`, con `falda: false`: la falda (y −0,05) queda más alta que la mesa (y −0,25) y la taparía.
- El comentario habla de `luz` en la utilería, pero **no está implementado**: para una vela encendida, capa `vela`. `tipo: 'vela'` en la utilería es una vela de cera SIN luz.
- `papel` solo se calcula solo si alguna losa tiene `sale` o `elev` como lista.

### 5.7 `vela`: la vela del juego con luz real

**Para qué:** `bigcandle` de wow.export con su llama aditiva (duplicada en cruz para que se vea de lado), halo y una luz cálida que titila y PROYECTA SOMBRAS. Si el GLB no carga, usa una vela procedural de respaldo.

**Cuándo:** con el escritorio (ref. «luz de vela cálida»).

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `gltf` | url | `/videos/_kit_atlas3d/wx/utileria/bigcandle.glb` | modelo |
| `alto` | unidades | 5,2 × `escala` | tamaño |
| `escala` | número | 1 | — |
| `u`, `v` | fracción | 0, 0 | sitio sobre la mesa |
| `xyz` | [x, y, z] | — | sitio absoluto (pisa u, v) |
| `giro` | grados | 0 | — |
| `sombra` | bool | true | mancha de contacto |
| `intensidad` | claves | 60 | luz (el kit: 260 → 60 al bajar al mapa) |
| `op` | claves | 1 | — |

**Trampas:** va a la altura de la MESA (y = −0,25) y no sigue al terreno. Sin escritorio queda medio enterrada: usar `xyz`. Con `u, v` sin dar, cae en la esquina (0, 0).

### 5.8 `flecha`: la ruta heráldica 3D (v2)

**Para qué:**
- Cinta en arco de A a B que se dibuja, con cola afilada, degradado a lo largo, bisel (lomo claro, caídas oscuras), filete dorado y borde oscuro, canto con grosor y sombra REAL en el mapa.
- Punta de lanza heráldica y un destello que viaja con la punta y después la recorre cada `cada` s.

**Cuándo (ref. §2E «Rutas», unas 15 veces):**
- Marchas, huidas, vuelos y rutas largas, con COLOR POR BANDO: rojo `#b3261e` Horda, azul `#2f5fb5` Alianza o Ventormenta, morado `#6b3fb8` culto, naranja `#d9662a` caballeros.
- Se dibuja en 1-2 s con curva suave.
- Una decisión = dos flechas desde el mismo punto con `curva` opuesta (ref. 400-404 s).
- Si la ruta es supuesta, se dice en el rótulo 2D («routes schematic»).
- En los fundidos de escala, las flechas se quedan quietas mientras el papel de abajo cambia.

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `de`, `a` | [u, v] | obligatorias | extremos |
| `t0`, `dur` | s | 0, 1,2 | se dibuja de t0 a t0 + dur |
| `curva` | fracción | .18 | curvatura en planta (0 = recta; el signo cambia el lado) |
| `arco` | unidades | 1,2 | altura del arco; crece solo para librar el relieve |
| `holgura` | unidades | .6 | margen sobre el relieve |
| `dy` | claves | 1 | altura extra sobre la recta entre los dos suelos |
| `sigue` | bool | false | true = pegada al terreno (el modo de antes: copia cada bache) |
| `ancho` | unidades | 1,4 | ancho de la cinta |
| `grosor` | unidades | .2 × ancho | canto |
| `largoPunta` | unidades | 2 × ancho | largo de la punta |
| `cabeza` | fracción | — | v1: largo de la punta como fracción del total (pisa `largoPunta`) |
| `color` | color | `#3f74d8` | — |
| `brillo` | color | el color aclarado en HSL | color claro hacia la punta |
| `oro` | color | `#f2c862` | filete |
| `borde` | color | `#0b1020` | contorno |
| `cola` | bool | true | cola afilada que se desvanece |
| `destello` | bool | true | destello que recorre la flecha |
| `cada` | s | 3,2 | tiempo entre destellos |
| `sombra` | bool | true | sombra proyectada (solo con `op` > .45) |
| `op` | claves | 1 | — |

**Animable:** `op`, `dy` (más `t0`/`dur`).

**Suelo:** los extremos van al `suelo()` de cada punto (losas incluidas). El arco se recalcula solo cuando cambia `relieve` o alguna losa.

**Trampas:**
- No tiene ancla: para un rótulo, usar un ancla de escena.
- La punta tiene tamaño fijo en unidades: en una flecha corta, bajar `ancho`.

### 5.9 `ruta`: línea punteada que se dibuja

**Para qué:** camino recorrido a pie o sendero, con una cabeza luminosa que avanza.

**Cuándo:** el camino exacto (túnel de K10, ruta entre dos puertas). Para rutas de bando largas, mejor `flecha`.

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `ruta` | `[[u, v]]` | obligatoria | puntos |
| `t0`, `dur` | s | 0, 2 | se dibuja de t0 a t0 + dur |
| `color`, `borde` | color | `#b3261e`, `#3a0d08` | guion y su contorno (1,8 × ancho) |
| `ancho` | unidades | .32 | — |
| `guion`, `hueco` | unidades | 1,3, .8 | ritmo del punteado |
| `dy` | unidades | 0 (se suma a .35) | altura sobre el suelo |
| `punta` | bool | true | cabeza luminosa |
| `op` | claves | 1 | — |

**Animable:** `op`.

**Trampas:**
- **La cabeza luminosa siempre es ROJA** (`rgba(255,90,70)`), sea cual sea `color`. En rutas azules o doradas, `punta: false` (K1 la dejó roja sobre una ruta azul).
- Cada guion es un plano horizontal: en laderas se mete en el terreno. Subir `dy`.
- No tiene ancla.

### 5.10 `luces`: faroles que se encienden uno a uno

**Para qué:** puntos de luz (núcleo + halo) por un camino, que se encienden en orden durante `dur`. Brillan más de noche.

**Cuándo:** cuando anochece en la escena («una noche de tormenta», ref. 40-46 s; Farhold con luces).

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `ruta` | `[[u, v]]` | obligatoria | camino |
| `paso` | unidades | 1,6 | distancia entre faroles |
| `t0`, `dur` | s | 0, 2 | encendido progresivo |
| `tam` | unidades | 1,1 | tamaño (el halo, 3,2 ×) |
| `nucleo` | texto `rgba(r,g,b,a)` | `rgba(255,236,170,1)` | color del núcleo (formato rgba) |
| `op` | claves | 1 | — |

**Animable:** `op`. La intensidad depende de `noche` (escena).

**Trampas:**
- De día brillan a medias (el núcleo, al 55 %) y solo llegan al máximo con `noche` 1: van con `noche`.
- **El color es cálido sí o sí:** el degradado del núcleo termina en `rgba(255,150,40,0)` fijo y el halo grande es siempre naranja (`rgba(255,190,90,.9)` → `rgba(255,140,30,0)`), dé lo que dé `nucleo`. Un `nucleo` azul o verde sale con borde anaranjado. Para luces frías hace falta tocar `capaLuces` (pendiente), o usar otra capa.
- **Pone un farol cada `paso` a lo largo de TODA la ruta.** Una ruta que une varios pueblos con `paso` chico da una raya de luz entre ellos. Para un farol por sitio, una capa `luces` por punto, con una ruta de dos puntos casi iguales (helper `faroles()` de `videos/_atlas_tamriel/atlas/tomas.py`).

### 5.11 `bandera`: estandarte que sube y ondea

**Para qué:** un asta sube del suelo en .8 s y su paño (cola de golondrina, orla dorada y emblema) ondea.

**Lo que hace la referencia (no es esto):** el estandarte de Farholde Keep que el usuario puso de ejemplo de improvisación es un **ícono PLANO, 2D, colgado a un lado del cuadro**, junto a la sublosa y sin taparla (ref. §1, 30-40 s: «estandarte colgante con cabezas de caballo a la derecha», columna «ícono de estandarte»; ref. §2E: «Íconos planos: estandarte colgante con el emblema de la facción»). Salió UNA vez porque la voz decía «estandartes». No sube del suelo ni levanta polvo. La lección es el MÉTODO (el sustantivo de la frase se vuelve objeto), no la pieza. Su versión fiel es 2D: una pieza `estandarte()` para `mg_atlas.py`, que **todavía no existe** (§6, lista de piezas que faltan). La entrada y el vaivén exactos siguen **[medir]** (30-40 s de la referencia, con el mismo método de canvas del navegador integrado que se usó para el análisis).

**Cuándo (la capa 3D):**
- **Solo** cuando la voz habla de estandartes, de quién es un lugar o de una facción que lo toma, y la toma pide un objeto 3D sobre el terreno.
- **El marcador por defecto de un punto NO es la bandera:** es su ícono, una mini del juego (`modelo`) o un pin, con su rótulo 2D (`mg_atlas.rotulo`/`medallon` en su ancla).
- **Antiejemplo vigente:** en `videos/wow_bandas_9dic/atlas/tomas.py`, el helper `bandera()` se llama 15 veces en 7 tomas (K1, K3, K4, K5, K7, K8, K9; en K9, una dentro de un bucle de 4) como pin de cada lugar. Es la improvisación convertida en plantilla que R51 prohíbe. Pendiente de revisar en ese video. `atlas3d_flujo.md` §0 regla 8 todavía pone «bandera con emblema» como primer marcador: hay que corregirlo allá (este archivo no lo toca).

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `u`, `v` | fracción | obligatorias | — |
| `alto` | unidades | 4 | asta (el paño mide .42 × .62 del alto). En vistas generales, 4,5-6 |
| `color`, `orla` | color | `#8e1b14`, `#d8a63a` | paño y orla |
| `emblema` | `montana`, `leon` u `ojo` | ninguno | emblema pintado |
| `emblemaColor` | color | `#16110c` | color de la montaña |
| `giro` | grados | 0 | — |
| `t0`, `t1` | s | 0, 1e9 | ventana de aparición |
| `dy` | claves | 0 | altura extra |
| `ancla` | id | — | punta del asta (+1,05 × alto); sigue a la bandera |

**Animable:** `dy`.

**Suelo:** usa `P()`, así que sube con la losa.

**Trampas:**
- Ya sube sola en .8 s desde `t0`. El helper `bandera()` de wow_bandas además anima `dy` desde −alto: la subida se duplica, sin daño.
- Los emblemas son toscos: `leon` = un círculo dorado. Para una facción real, mejor el estandarte del juego como `modelo`, o un emblema nuevo.

### 5.12 `polvo`: bocanadas y terrones

**Para qué:** polvo que se abre y se desvanece, y terrones que saltan con gravedad, cuando algo SALE de la tierra (el usuario: «esos efectos sencillos son los que dan la diferencia»).

**Cuándo:**
- En el borde de cada losa que sube.
- En el área de un relieve que crece.
- En un anillo donde alguien brota o aterriza.

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `poligono` | `[[u, v]]` | — | emite por el BORDE (losa que sube) |
| `area` (+ `areaPol`) | [u0, v0, u1, v1] | — | emite DENTRO (relieve que crece), opcionalmente dentro de un polígono |
| `u`, `v`, `radio` | fracción | radio .02 | ANILLO alrededor de un punto (si no hay `poligono` ni `area`) |
| `t0`, `dur` | s | 0, .8 | ventana de emisión |
| `n` | entero | 46 | bocanadas |
| `tam`, `vel`, `sube`, `vida` | — | 2,2, 1,6, 1,1, 1,8 | tamaño, empuje hacia fuera, subida, vida |
| `color` | color | `#d9c7a3` | polvo |
| `trozos` | entero | 0 | terrones (0 en anillos chicos: los grandes tapan la cámara) |
| `tamTrozo`, `colorTierra` | — | .16, `#4a3520` | terrones |
| `dy` | claves | 0 | altura de emisión |
| `op` | **número** | .85 | opacidad máxima |
| `semilla` | entero | 11 | — |

**Animable:** `dy`.

**Suelo:** usa `P()`; los terrones no bajan del suelo.

**Trampa:** **`op` es un NÚMERO, no claves**. Con una lista da NaN y el polvo no se ve.

### 5.13 `niebla`: nubes que derivan

**Para qué:** bruma baja que se arrastra.

**Cuándo:**
- La bruma morada del culto sobre unas ruinas (ref. 101 s), tormenta, cánticos de noche.
- Solo en tomas 3D: la referencia no pone partículas sobre el mapa 2D (ref. §6).

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `n` | entero | 40 | nubes |
| `poligono` | `[[u, v]]` | todo el mapa | dónde NACEN (luego derivan fuera) |
| `color` | color | `#9fb0c8` | — |
| `tam` | unidades | 14 | tamaño |
| `alto` | unidades | 1,5 (+ hasta 1,5 al azar) | altura (0 no funciona: el código lo cambia por 1,5) |
| `deriva` | [du, dv] por s | `[.004, .001]` | viento |
| `op` | claves | **.6** | opacidad (por defecto no es 1) |
| `semilla` | entero | 3 | — |

**Animable:** `op`.

### 5.14 `arboles`: bosque procedural

**Para qué:** copas facetadas con tronco, que crecen escalonadas.

**Cuándo:** close-up de una zona con relieve (Crestagrana B). En un diorama, usar su propio `arboles`; con `mundo` sobran (ya están los del juego).

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `poligono` | `[[u, v]]` | obligatoria | dónde |
| `huecos` | lista de polígonos | — | sin árboles (pueblo, camino) |
| `n` | entero | 900 | cantidad |
| `tam` | escala | .9 | tamaño |
| `color` | color | `#2f4a26` | copas (variación por árbol) |
| `crecer` | [t0, t1] | [0, 0] = ya crecidos | crecen escalonados |
| `op` | claves | 1 | encoge hasta desaparecer |
| `semilla` | entero | 7 | — |

**Animable:** `op` (más `crecer`).

**Suelo:** usa `P()`.

#### 5.14 b · `arboles` con `modelos`: árboles, rocas y utilería DEL JUEGO (REGLA del usuario, 8-dic-2026)

> «los árboles y objetos que uses en las escenas 3D tienen que ser del mismo juego; haz una librería completa que también funcione para futuros videos».

→ El bosque procedural de arriba (copas facetadas) queda SOLO para el diorama pintado de papel. Todo árbol, arbusto, roca, cristal o utilería suelta que se vea en 3D sale de la **biblioteca del juego**: `nucleo/atlas3d/biblioteca.py` + índice `nucleo/datos/wow_utileria/indice.json` (1 886 GLB exportados con wow.export el 8-dic: Kalimdor por zona, Lordaeron entero, Forjaz/Dun Morogh, Loch Modan, parte de Azeroth y Khaz Modan, y `world/generic/` por raza).

```python
sys.path.insert(0, ".../nucleo/atlas3d"); from biblioteca import modelos
dict(tipo="arboles", poligono=POL, huecos=[…], n=70, alto=7.0, crecer=[1.2, 2.8], semilla=23,
     modelos=modelos("ungoro", "arbol"))                                   # bioma, tipo
dict(tipo="arboles", puntos=[[u, v, alto, giro°], …], alto=1.6,               # a mano, uno por uno
     modelos=modelos("ungoro", "roca", incluir="crystal_(green|yellow)"))
```

| Parámetro extra | Tipo | Efecto |
|---|---|---|
| `modelos` | lista de rutas web GLB | con esto la capa usa modelos del juego (InstancedMesh, modo de mezcla del juego, alpha recortado y sombra con la forma de la hoja) |
| `pesos` | lista | cuánto sale cada modelo (por defecto igual) |
| `alto` | unidades | altura media (cada uno varía ×0,7-1,3); el devilsaurio mide 3,4 |
| `puntos` | `[[u, v, alto?, giro°?]]` | en vez de `poligono`/`n`: colocados a mano |
| `medida` | `'alto'` / `'mayor'` | `alto` mide la altura (árboles, rocas); con `'mayor'` mide el lado más largo: OBLIGATORIO en lo plano (huellas, charcos, tablones), que escalado por su altura sale gigante |

**No usar quietos** los modelos que en el juego viven de su animación de partículas o burbujas (p. ej. `ungoroblackbubble`: quietas son bolas negras flotando). Probado el 8-dic en la pelea de Un'Goro: `ungorotreebreak*` (troncos rotos) a `alto` ≤ 3, nunca 7 (tapan la cámara).

**Tipos** (los decide el nombre del archivo y, si no dice, su carpeta): `arbol`, `arbusto`, `roca` (incluye cristales), `cerca`, `utileria`. **Biomas** = la zona de la carpeta del juego (`ungoro`, `elwynn`, `plagueland`, `winterspring`…) o `generic_<raza>` (`generic_human`, `generic_orc`, `generic_dwarf`…).

```
python nucleo/atlas3d/biblioteca.py biomas                 # qué hay por bioma
python nucleo/atlas3d/biblioteca.py bioma ungoro arbol     # nombres de un bioma/tipo (para `incluir`)
python nucleo/atlas3d/biblioteca.py indexar                # tras exportar más
```

**Sumar un bioma que falta:** wow.export → Models → filtro `world/<continente>/<zona>/passivedoodads` → seleccionar todo (subir la lista arrastrando el pulgar de la barra, clic en la 1.ª fila y Shift+clic en la última o Shift+↓; ver el contador «N selected») → **Export GLB** (sale a `E:/FabricaAnimaciones/wowexport/<ruta del juego>`) → `biblioteca.py indexar`. Más de ~100 a la vez: por tandas (Shift+↑ desde la última fila). `modelos()` NUNCA toma de otro bioma: si falta, falla y dice qué exportar. **Pendiente (8-dic):** Tuercespina `passivedoodads` completo (sus árboles de jungla y helechos, que Un'Goro también usa) y Los Humedales (57; hoy 6).

### 5.15 `modelo`: minis, PNJ, criaturas y edificios del juego

**Para qué:** cualquier glTF de wow.export con su textura y animación: personajes con equipo (adelgazados con `adelgazar.py`), criaturas y edificios WMO.

**Cuándo (ref. §2E «Minis», §7.11):**
- Los personajes VIVEN en el mapa como **minis de 5-8 % del alto del cuadro** (`alto` ~1,2-2,2 con la cámara a 30-45).
- Columnas que marchan (`camina`).
- El nombre o el medallón van en la capa 2D con su `ancla` (y la cara se ve, R44).
- Los edificios grandes, solo si la voz los presenta.

| Parámetro | Tipo | Por defecto | Efecto |
|---|---|---|---|
| `gltf` | url | obligatoria | se cachea por url (varias copias, una carga) |
| `u`, `v` | fracción | — | sitio (con `P()`) |
| `xyz` | [x, y, z] | — | sitio absoluto (no sigue al suelo) + `suelo` (y de la mancha) |
| `alto` | unidades | — | normaliza la altura |
| `ancho` | unidades | — | edificios: lado mayor de la planta, centrado en su planta (manda sobre `alto`) |
| `escala` | número | 1 | si no hay `alto` ni `ancho` |
| `centrar` | bool | false | centra en XZ sin reescalar |
| `hunde` | unidades | 0 | lo baja (cimientos) |
| `giro` | grados | 0 | rumbo (frente = +X → `giro` g − 90 para mirar a una cámara con `giro` g) |
| `anim` | índice o nombre | 0 | clip: primero nombre exacto, luego uno que lo contenga, si no el primero |
| `vel` | número | 1 | velocidad de la animación |
| `t0`, `t1` | s | −1e9, 1e9 | ventana. La animación cuenta desde t0: para cambiar de clip, dos capas del mismo modelo con t0/t1 |
| `entra` | `sube`, `cae`, `escala` o `crece` | — | sube de bajo tierra (.7 s), cae desde +6 (.5 s), escala (.45 s), crece con rebote (`durEntra`) |
| `durEntra` | s | .6 | para `crece` |
| `camina` | `[[t, u, v], …]` | — | recorrido; mira hacia donde avanza (`frente`) y conserva el rumbo antes y después |
| `frente` | grados | −90 | corrección del rumbo al caminar |
| `vuela` | [amp, vel] | — (vel 2,2) | balanceo vertical; + `fase` |
| `dy` | claves | 0 | altura sobre el suelo |
| `zoom` | claves | 1 | escala animada |
| `op` | claves | 1 | opacidad de todos sus materiales |
| `mancha` | `false` o número | ancho × 1,3 o alto × .9 (× .7 si vuela) | sombra de mancha bajo los pies; un número = diámetro |
| `aro` | color | — | aro en el suelo (selección) |
| `ancla` | id | — | sobre la cabeza (alto × 1,08 × zoom) |
| `opaco` | bool | false | quita el recorte por alfa (si salen agujeros) |
| `tono` | color | — | color de los materiales SIN textura (un WMO gris) |
| `adjuntos` | `false`, `'tal cual'` o `{hombroL, hombroR, manoR, manoL, cabeza}` | se cuelgan solos | hombreras, armas y casco de wow.export (salen sueltos) colgados de su hueso; el objeto da puntos propios [x, y, z] en reposo |
| `soloSombra` | bool | false | invisible, pero su SOMBRA cruza el mapa (K10: la dragona que pasa por encima) |
| `fantasma` | bool o color | false | translúcido azul o del color dado |
| `silueta` | color | — | color plano |
| `brillo` | color | — | emisivo (+ `brilloK`, .35) |

**Animable:** `dy`, `zoom`, `op` (más `t0`/`t1`/`camina`).

**Suelo:** con `u, v` va sobre `suelo()` (losa, diorama, mundo); con `xyz`, no.

**Trampas:**
- **Alfa de las texturas (PNG o WEBP de piel):** en WoW el alfa NO es transparencia, es una máscara de brillo. El código respeta el modo del glTF; si salen agujeros, `opaco: true`.
- **`fantasma`, `silueta` y `brillo` NO se usan con personajes** (el usuario: «se ven transparentes / morados / con filtro amarillo»).
- Los dragones en el aire con `Fly`, nunca `Stand`.
- Sin `t0`, `entra` no se ve (cuenta desde −1e9).
- `camina` y `t0` en tiempo local (§8).
- Cada copia lleva su propio material: un brillo u opacidad ya no se contagia.
- Un personaje entero pesa 100 MB: pasarlo por `adelgazar.py`.
- Las claves de `adjuntos` son `manoR`/`manoL`; `mano`/`manoI` no existen (una versión vieja de `estilo_atlas3d.md` las ponía; ya está corregido allá).

### 5.16 Piezas «dirigidas por la voz» del 2-dic (`sello`, `pozo`, `arbol_mundo`, `aliento`, `huevos`, `nova`)

Se hicieron para `wow_bandas_9dic` (K10: «con el amuleto, la guarida» → sello en el portal; «huevos que se abren si te acercas» → nidada que se abre al paso de la ruta; «cuatro guardas con nova de fuego» → 4 novas; «aliento de llamas quema lo que tenga enfrente» → aliento que barre). **Son EJEMPLOS de improvisación (R51), no plantillas.** Se pueden reutilizar cambiando color, tamaño, tiempo y combinación, nunca con la misma composición. Si la voz pide otra cosa, se programa otra pieza (§9).

Las seis son discos u objetos colocados con `P()`, así que suben con las losas. Los discos (`sello`, `pozo`, `nova`) son PLANOS y horizontales: en una ladera se meten en el terreno, así que van en suelo llano o con `dy`. En `sello`, `pozo`, `nova` y `aliento`, **`dy` 0 no funciona** (`||`): poner .01. `arbol_mundo` y `huevos` no tienen `dy`. Para apagar: `sello`, `pozo`, `arbol_mundo` y `huevos` usan `op` (claves); `aliento` se apaga solo al final de `dur` y `nova` en `t1`.

#### `sello`: círculo de runas que se enciende y gira
Una prisión, un portal, un sello de acceso, un ritual. Corona de runas en un canvas, halo y una columna de luz opcional hacia arriba o hacia ABAJO (a lo enterrado).

| Parámetro | Por defecto | Efecto |
|---|---|---|
| `u`, `v` | obligatorias | — |
| `radio` | 4 | unidades (el halo, 1,9 ×) |
| `color` | `#7dffb0` | runas, halo y haz |
| `semilla` | 3 | glifos |
| `t0`, `dur` | 0, 1,2 | encendido (crece de .6 a 1) |
| `gira` | 4 | vueltas por minuto (0 vale) |
| `haz` | sin haz | alto de la columna; negativo = hacia abajo |
| `op` | 1 | claves |
| `dy` | .12 | — |

#### `pozo`: agua encendida
El Pozo de la Eternidad, un pozo lunar, una fuente mágica. Disco con un remolino que late, halo de 3 × y una luz puntual. **Sin estrenar en ninguna toma.**

| Parámetro | Por defecto | Efecto |
|---|---|---|
| `u`, `v` | obligatorias | — |
| `radio` | 2,5 | — |
| `color`, `color2` | `#7f5cff`, `#7fe8ff` | remolino; luz y halo |
| `t0`, `dur` | 0, 1,2 | encendido |
| `intensidad` | 60 | luz (0 no funciona; usar `op`) |
| `op` | 1 | claves |
| `dy` | .15 | — |

#### `arbol_mundo`: árbol enorme que crece (Nordrassil)
Tronco retorcido, raíces en abanico y copa en tres pisos, con halo dorado. **Sin estrenar.**

| Parámetro | Por defecto | Efecto |
|---|---|---|
| `u`, `v` | obligatorias | — |
| `alto` | 22 | unidades |
| `color`, `colorTronco` | `#4f7d3a`, `#5b4330` | — |
| `semilla` | 5 | — |
| `crecer` | [0, 1] | [t0, t1] del crecimiento (las copas salen al final) |
| `brillo` | `#ffe9a8` | halo de la copa; `false` lo quita |
| `op` | 1 | claves (solo esconde y apaga el halo) |

Trampa de la **escala s0 de las copas**: cada copa es un icosaedro de radio 1 escalado en cada cuadro por `userData.s0 × crecimiento`. Si se le agregan piezas, guardar su escala base y multiplicarla; nunca `scale.setScalar(k)` a secas, porque las copas saldrían de radio 1 × k (gigantes o deformes).

#### `aliento`: cono de fuego que barre
Un dragón que quema lo que tiene enfrente. Cono aditivo con ruido de llamas desde `de` hacia `a`, que barre de lado a lado. Lleva luz.

| Parámetro | Por defecto | Efecto |
|---|---|---|
| `de`, `a` | obligatorias | [u, v] de la boca y del objetivo |
| `t0`, `dur` | 0, 2,5 | sube en 15 %, se apaga en el último 18 % |
| `largo` | distancia de-a | unidades |
| `ancho` | 22 | grados de apertura |
| `barrido` | 0 | grados a cada lado |
| `dy` | 1,2 | boca a dy; objetivo a dy × .3 |
| `color` | `#ff7a1a` | — |
| `intensidad` | 90 | luz |

#### `huevos`: nidada que tiembla y se abre
Huevos de dragón negros con vetas que se encienden; tiemblan 1,2 s, se abren en `abre` uno detrás de otro y sueltan un destello.

| Parámetro | Por defecto | Efecto |
|---|---|---|
| `puntos` | obligatoria | [[u, v]] |
| `tam` | .8 | (± 20 % cada uno) |
| `color` | `#2a1f2e` | cáscara |
| `vetas` | `#ff5a1a` (destello `#ff9a4a` si no se da) | brillo de las vetas |
| `abre` | **1e9 = nunca** | s (local) en que se abre el primero |
| `cada` | .12 | s entre huevo y huevo |
| `semilla` | 9 | — |
| `op` | 1 | claves (solo esconde) |

**Trampa:** `abre` es un tiempo y hay que pasarlo a local. El `toma()` de `wow_bandas_9dic/atlas/tomas.py` no lo convierte: en K10 quedó `abre` = 1335,3 s en una toma de 20 s, así que **los huevos nunca se abren** (§8).

#### `nova`: anillo de fuego que se abre y se repite
La nova de fuego de un guardia, una onda expansiva, una explosión que se repite.

| Parámetro | Por defecto | Efecto |
|---|---|---|
| `u`, `v` | obligatorias | — |
| `radio` | 4 | — |
| `t0`, `t1` | 0, 1e9 | ventana |
| `cada` | 1,6 | s entre novas (cada una dura min(cada, 1,1) s) |
| `color` | `#ff6a1a` | — |
| `intensidad` | 50 | luz |
| `dy` | .15 | — |

### 5.17 `luz`: luz puntual de color con halo

**Para qué:** una luz de color animada en un punto del mundo (la luz morada del corte, una hoguera sin modelo, un brillo mágico).

| Parámetro | Por defecto | Efecto |
|---|---|---|
| `xyz` | `[0, 10, 5]` | coordenadas del mundo (no u, v) |
| `color` | `#a060ff` | — |
| `intensidad` | 40 | claves; parpadeo de ± 6 % |
| `dist`, `decae` | 60, 1,2 | alcance y caída |
| `halo` | — | texto `rgba(…)`: añade un halo (sprite) |
| `haloTam`, `haloMax` | 18, 80 | tamaño; intensidad con la que el halo llega a opacidad 1 |

**Trampas:**
- No proyecta sombras y no sigue al suelo. Para un punto del mapa, calcular x = (u − .5)·100 y z = (v − .5)·D.
- **El borde del halo tira a MORADO, sea cual sea el color.** `capaLuz` arma el halo con `texturaRadial(c.halo, 'rgba(120,60,255,0)')`: el último color del degradado es morado fijo con alfa 0, y el canvas interpola el color SIN premultiplicar el alfa, así que el anillo exterior del halo vira hacia `#783cff` aunque `halo` sea naranja o verde (con mezcla aditiva se nota como franja violeta). Además, `color` solo tiñe la luz puntual, no el halo: el color del halo sale de `halo`.
- `halo` tiene que ir en formato `rgba(r,g,b,a)`: el código cambia su alfa a .55 en el 25 % del radio con una expresión regular; con `#rrggbb` ese paso no ocurre.
- Arreglo pendiente en `atlas.js` (no hecho): que el color final salga de `c.halo` con alfa 0 (p. ej. `c.halo.replace(/[\d.]+\)$/, '0)')`). Mientras, `halo` solo en tonos morados o violetas; para otro color, `luz` sin `halo` y mirar el cuadro.

### 5.18 `corte`: montaña genérica vista de lado. **PROHIBIDA COMO PLANTILLA (REGLA DE ORO, 2-dic)**

**Qué hace:** extruye un contorno de montaña `montana` [[x, y]] con huecos `camaras` en coordenadas del MUNDO (x a la derecha, y arriba; el plano del corte es z = 0 y las cámaras van hacia −z). La cara del corte es clara con estratos; dentro hay una pared del fondo oscura, vigas y faroles con luz. Los modelos se paran con `xyz`.

**Por qué está restringida:**
- Se repitió en 6 tomas de `wow_bandas_9dic` (Cavernas, Cima del Hyjal, Roca Negra ×3, Guarida de Onyxia). El usuario: «me las has reciclado mucho… hablas de Illidan dentro de una montaña y no era así».
- Solo vale si el lugar REAL es de verdad así (forma sacada de su mapa o de wow.export), y nunca dos veces.
- La Guarida de Onyxia se rehízo en su mapa original de mazmorra (K10). Ese es el camino: **mapa original del lugar + piezas dirigidas por la voz**.

| Parámetro | Por defecto | Efecto |
|---|---|---|
| `montana` | obligatoria | contorno [[x, y]] |
| `camaras` | obligatoria | lista de huecos [[x, y]] |
| `profundo` | 14 | fondo de la extrusión |
| `cara`, `interior`, `fondoRoca` | `#8a6a44`, `#4a3524`, `#2e2118` | colores |
| `vigas` | — | [[x, y, h]] |
| `faroles` | — | [[x, y]] (luz de 30, alcance 26) |
| `faroles_k` | 1 | claves |

**Trampas:**
- Los huecos no pueden tocarse, superponerse ni salir del contorno: la triangulación se rompe.
- No hay `u, v` ni suelo: la cámara necesita `y` explícita.

### 5.19 Piezas de la prueba de Skyrim (`huellas`, `mirada`, `ventisca`; `videos/_atlas_tamriel`, 2-dic)

Las tres van con `P()` en cada cuadro, así que siguen a losas y diorama. Ninguna tiene ancla: el 2D se ancla con `anclas` de la escena.

#### `huellas`: pisadas que avanzan por una ruta
**Frase:** «si caminas siete mil pasos desde Alto Hrothgar… terminas en la plaza de Carrera Blanca».

Pisadas de bota, izquierda y derecha, que aparecen a VELOCIDAD CONSTANTE de `t0` a `t0 + dur`. Así un contador 2D puede ir con ellas.

| Parámetro | Por defecto | Efecto |
|---|---|---|
| `ruta` | obligatoria | `[[u, v]]` |
| `t0`, `dur` | 0, 2 | de la primera a la última pisada |
| `paso` | .9 | unidades entre pisadas |
| `tam` | .55 | largo de la pisada |
| `lado` | .22 | separación de los pies |
| `color` | `#2a1a0e` | tinta |
| `op` | 1 | claves |
| `dy` | .06 | sobre el suelo |
| `fresca` | .5 s | la pisada nueva entra 25 % más grande y más clara, y se asienta |

**Trampa:** con los valores por defecto, en un plano de región no se ven. En la demo: `paso` .62, `tam` .72, color rojo oscuro y la cámara cerca.

#### `mirada`: rayo de luz de un punto alto a otro
**Frase:** «desde su cumbre se alcanzan a ver Soledad, Ventalia…».

Cilindro fino aditivo (núcleo más halo de 3,5×) que crece de `de` hasta `a` en `dur`, con una chispa que late donde toca.

| Parámetro | Por defecto | Efecto |
|---|---|---|
| `de`, `a` | obligatorios | `[u, v]` |
| `dyDe`, `dyA` | 6, .6 | alturas de los extremos |
| `t0`, `dur` | 0, .8 | crecimiento |
| `t1` | — | desde ahí se apaga en .4 s |
| `color` | `#fff2c8` | — |
| `ancho` | .12 | — |
| `op` | 1 | claves |

Una capa por destino, escalonando los `t0` con las palabras.

#### `ventisca`: remolino de copos que se abre
**Frase:** «tras una ventisca que solo se abre con la Voz».

Puntos que giran alrededor de `u, v` (los de dentro, más rápido). En `abre` se apartan hacia afuera (radio × 2,8), bajan un poco y se desvanecen en 1,2 s: es el Cielo Despejado.

| Parámetro | Por defecto | Efecto |
|---|---|---|
| `u`, `v` | obligatorios | centro |
| `radio`, `alto` | 5, 6 | tamaño del remolino |
| `n` | 900 | copos |
| `tam` | .28 | tamaño del copo (con perspectiva) |
| `t0` | 0 | entra en .8 s |
| `abre` | — | segundo en que se abre |
| `vel` | 1,4 | giro |
| `color` | `#eef4ff` | — |
| `op` | 1 | claves |
| `semilla` | 9 | — |

**Trampas:**
- Sobre el papel claro, blanco sobre hueso no se ve. En la demo: `n` 1800, `tam` .42, `radio` 3, y `oscuro` .42 en el `mapa` mientras dura.
- `abre` es un tiempo: hay que pasarlo a local en `toma()` (§8).
- No la juntes con `niebla`: sale una mancha gris.

### 5.20 U17: el VIAJE mapa → escena y las formas de presentar de la segunda referencia (3-dic-2026)
Regla y medidas en `estilo_atlas3d.md` U17. Nada de esto es una capa nueva de `atlas.js`: la cámara sale de
`nucleo/atlas3d/viaje.py` y la mezcla y las piezas 2D de `nucleo/mg_atlas.py`. Primer uso: `videos/_demo_atlas_poniente/`.

**El VIAJE (~1 s) = dos pasadas de la MISMA toma + mezcla 2D.**
1. Cámara: `viaje(t0, destino=(u, v), desde=(u, v), dist0, dist1, incl0=56, incl1=34, giro0, giro1, dur=1.0)` → 9 claves
   densas: la distancia cae en progresión geométrica con ease-in (la zona crece ~×4 en la segunda mitad: compruébalo con
   `factor_zoom(claves, t_a, t_b)`), la inclinación baja hacia rasante y el centro llega al destino en la primera mitad.
   Bajar de incl 45 solo vale porque al final hay 3D grande (U1): la pasada B lleva `mundo` o `diorama`.
2. Pasada A = la toma con el papel solo; pasada B = la misma toma con el `mundo` (marco de la zona) o el `diorama`
   encima, `op` 1 desde el principio del viaje. Las dos con el mismo `camara`, la misma `desenfoque` y un ancla en el
   destino (`anclas: {destino: [u, v, 0]}`).
3. Mezcla por cuadro: `mg_atlas.destapa(frA, frB, xy_destino, k)`, con k de 0 a 1 entre el 20 % y el 80 % del viaje.
   La máscara NACE en el destino, lenta al principio (k^1,6) y con un borde suave y algo ondulado (ruido fijo, no
   parpadea); fuera de ella siguen el papel y sus letras.
4. Corte al clip: `mg_atlas.niebla_corte(fr, k)` durante 0,1-0,2 s, con el corte en k = .5 (niebla casi opaca, color
   hueso claro, textura que deriva). El clip arranca en un plano a ras de suelo del mismo lugar (U13).
5. Regreso: `regreso(...)` (frena con ease-out) + `destapa(fr3D, frPapel, xy_del_lado_contrario, k)`: la capa 3D se
   disuelve empezando por el lado opuesto al destino. El rótulo de zona vuelve con `rotulo` cuando ya se ve el papel.
- **Retroceso que endereza:** `endereza(t0, uv, dist0, dist1, incl0=40, incl1=54, dur=.6)` (ease-out); las rutas
  (`ruta`) se dejan 0,2 s más que el resto al apagar.
- **Minis escalonados:** `escalonar(capas, t0, paso=.1, campo="t0")` (o `"entra"` en `modelo`).

**Piezas 2D nuevas (`mg_atlas.py`, todas `f(img, t, …)` sobre PIL RGBA 1920x1080 salvo las de cuadro):**
| Pieza | Para qué |
|---|---|
| `Anclas(ruta).P(t, id)` | Lee `<toma>.anclas.json` fuera del motor SECUENCIA: `(x, y)` o None |
| `tarjeta_foto(img, t, xy, foto, titulo, sub, caja, ancho, dur, giro)` | REQUISITO §7.4: captura con marco crema y línea punteada al lugar (xy None = sin línea) |
| `placa_nombre(img, t, xy, nombre, sub, dur=3, color=VERDE_PNJ)` | REQUISITO §7.4: placa verde del juego (FRIZQT con contorno) sobre la mini; `AMARILLO_PNJ` / `ROJO_PNJ` para neutral u hostil; se apaga sola a los ~3 s |
| `pildora_epoca(img, t, texto, color="naranja"\|"cian")` | REQUISITO §7.4: época en píldora arriba a la izquierda (naranja = pasado, cian = hoy) |
| `cintilla_fuente(img, t, texto, mini)` | REQUISITO §7.4: «FUENTE · …» abajo a la izquierda con miniatura |
| `tarjeta_video(img, t, cuadro, titulo, sub, dur)` | Tarjeta con VIDEO dentro arriba a la izquierda (~40 % del ancho), filo dorado; el cuadro lo pasa quien llama |
| `placa_veredicto(img, t, xy, texto)` | Losas de pertenencia: caja oscura, minúsculas, franja roja |
| `icono_dato(img, t, xy, icono, texto)` | El ícono crece en 0,1 s y el texto le sigue |
| `comparador(img, t, antes, despues, etiquetas, caja, sostener=2)` | Antes/después: entra 0,5 s, divisor en 85 %, barre a 20 % en 1 s, sale 0,3 s |
| `destapa(frA, frB, xy, k)` · `niebla_corte(fr, k)` · `funde(frA, frB, k)` · `regradua(fr, k, estilo)` | Sobre cuadros BGR de OpenCV: el viaje, la niebla del corte, el corte-fundido de 0,3 s y el mapa de época |

---

## 6. Qué capa para qué frase (de la referencia al kit)

| Lo que dice la voz o pide la escena | En la referencia | En el kit |
|---|---|---|
| Ubicar un lugar | mapa 2D + rótulo | `mapa` plano + ancla + `mg_atlas.rotulo`. **Nunca 3D** |
| Marcar cada punto nombrado (marcador por defecto) | ícono plano, mini del juego o número romano, con su rótulo | ancla + `rotulo`/`medallon` 2D, o una mini (`modelo` chico). **No la `bandera`** |
| Se nombra una zona | losa levantada con destello | `losa` con `textura` de zona, `tinteK .03`, `brillo` y `polvo` |
| Territorios de facciones | losas de colores + leyenda | `losa` con `tinte` de facción y `tinteK` .3-.5 (leyenda 2D) |
| Cerco o asedio | cerco rojo | `region` (`suma`, `opMax` ≤ .2) |
| Ruta de un ejército o una huida | flecha que se dibuja, color por bando | `flecha` |
| Camino exacto recorrido | línea punteada | `ruta` (`punta: false` si no es roja) |
| Columna en marcha | minis en fila | `modelo` con `camina` (helper `marcha()` del kit) |
| Un personaje | mini + placa verde o medallón | `modelo` chico + ancla → 2D (`medallon`, cara visible) |
| La voz dice «estandartes» (Farholde) | estandarte colgante PLANO a un lado del cuadro, junto a la sublosa (ref. §2E) | 2D: pieza `estandarte()` de `mg_atlas` (por hacer). La `bandera` 3D solo si la toma pide el objeto sobre el terreno |
| Un dueño, o una facción que toma un lugar | — | `bandera` 3D (o el estandarte del juego como `modelo`), una vez y por esa frase |
| Apareció un lugar nuevo, «cómo es» | papel → relieve → papel | `diorama` |
| La forma real de una ciudad o entrada | mundo 3D del juego | `mundo` (o `modelo` WMO con `ancho`) |
| Noche, tormenta | mundo de noche | escena `noche` + `luces` + `niebla` |
| Bruma mágica | bruma morada | `niebla` morada |
| Un suceso físico (fuego, ritual, nacimiento) | recreación en el motor | improvisar: `aliento`, `nova`, `huevos`, `sello`… o una pieza NUEVA |
| Abrir o cerrar el video | mesa del cartógrafo | `escritorio` + `vela` (otra composición cada video) |
| Algo grande pasa por encima | — (improvisado en K10) | `modelo` con `soloSombra` |
| Profundidad de maqueta | DOF siempre | escena `desenfoque` |

**Lo que la referencia hace y el motor todavía NO tiene** (candidatos a capa nueva, §9):
- conos de montaña de tinta (15-20 s);
- losa que se quema, con centro carbonizado y borde de brasa (173 s; `quema` del mapa solo quema el borde del papel);
- estatuas de mármol (`modelo` con material de yeso; hoy solo hay `silueta`, color plano);
- lluvia, chispas y fogata (pedido del usuario para los dioramas con PNJ);
- antes/después con cortinilla;
- regla de distancia;
- **estandarte colgante plano** (2D, `estandarte()` en `mg_atlas.py`): el ícono de Farholde (ref. 30-40 s), colgado a un lado con el emblema de la facción. Entrada y vaivén **[medir]**.

Las tarjetas-foto, rótulos, medallones, sellos y ventanas de misión son 2D (`mg_atlas.py`) colocados con las anclas.

---

## 7. Recetas en claves: los dos modos de 3D y la ruta por el mundo

### 7 A. DIORAMA (receta CANÓNICA = `estilo_atlas3d.md` §3.3, con los mismos números que `atlas3d_gramatica.md` §2.2)

Aquí solo se traduce a claves de capa; **no se cambia ninguna cifra**. Si estilo §3.3 cambia, se cambia aquí. Medida en la ref. §2B (18-31 s). **Sube lento, baja rápido.**

Tres marcas amarradas a la voz con `W()`: `t0` = la palabra que presenta lo nuevo («apareció»); `tV` = la palabra del contenido («valle», «bosque», «río»); `t1` = el fin de la frase del lugar.

| Fase | Ventana | Cámara | Capas (claves) |
|---|---|---|---|
| 0. Papel | antes de `t0` | inclinada: `incl` 48-55 (mapa de zona 60-70), deriva lenta | `mapa` ORIGINAL con sus letras e íconos; `desenfoque` 5-8 |
| 1. Limpieza | `t0` − .3 → `t0` | casi quieta | rótulos 2D, losas y flechas fuera, JUNTOS (≈ 0,3 s); la `insignia` cambia en `t0` |
| 2. Sube el bloque | `t0` → `t0` + 1,5 (easeOut) | arranca la órbita: **Δ`giro` de 30-40°** entre `t0` y `t0` + 3 que desacelera (el signo elige el lado), `dist` × .7, `incl` hacia 34-40 (nunca menos de 34: la pared tapa el valle; la ref. incluso sube un poco, las dos valen) | `relieve` `[[t0, 0], [t0+.5, .35], [t0+1.5, .55], …`; `zocalo` .9 y `estratos` 1,6 dan el bloque con paredes; `desenfoque` `[[t0, 5], [t0+1.5, 9], …`; `polvo` con `area` |
| 3. Bloque → diorama | `t0` + 1,5 → `tV` + .5 (≈ 3 s) | sigue la órbita | `relieve` `… [tV-.2, .6], [tV+.5, 1]`; al pasar .55 brotan los árboles; `pinturaK` más lento que `relieve` suaviza el arranque |
| 4. Diorama | `tV` + .5 → `t1` (≈ 3 s) | empuje lentísimo (`dist` −5 a −10 %) | rótulo de zona serif dorado (2D anclado) y UN elemento del juego donde lo pida la voz (edificio, criatura), metido cuando `relieve` ya vale 1 (desfase de §5.4) |
| 5. Vuelta | `t1` → `t1` + 1,2 (**la fase entera dura ≈ 1,2 s**) | sube a casi cenital, **`incl` 68-72**, y deshace el giro en 1,2 s | `relieve` `[[t1+.3, 1], [t1+1.0, 0]]`: dentro de la fase, primero se mueve la cámara y a los 0,3 s se aplana en 0,7 s y la pintura vuelve al mapa ORIGINAL (ref. 28,8-29,2 cámara, 29,2-29,8 aplanado y fundido); `desenfoque` `[[t1, 9], [t1+1.2, 5]]`; rótulo fuera en `t1` + 1,0 |
| 6. Papel otra vez | desde `t1` + .6 | deriva | marcadores (I, II, III o pines); primer resaltado ≈ 0,8 s después (sublosa + tarjeta-foto + línea, como Farholde) |

Las claves completas, para copiar:
```
diorama.relieve   [[t0, 0], [t0+.5, .35], [t0+1.5, .55], [tV-.2, .6], [tV+.5, 1], [t1+.3, 1], [t1+1.0, 0]]
escena.desenfoque [[t0, 5], [t0+1.5, 9], [t1, 9], [t1+1.2, 5]]            (nunca 0; pasar a local en toma(), §8)
camara            t0: incl 48-55, giro g · t0+3: giro g ± 30-40, dist × .7, incl 34-40 · t1: dist −5 a −10 % · t1+1.2: incl 68-72, giro g
```
- Las claves van ordenadas por `t`: si `tV` − .2 cae antes de `t0` + 1,5, quitar la clave `[tV-.2, .6]`.
- **Lo que no se negocia:** la órbita de 30-40° que desacelera, el papel plano alrededor, la vuelta rápida a casi cenital y el final en el mapa ORIGINAL.
- **La fila «Opacidad: `op [[t0, .4], [t0+1.4, 1]]`» de `atlas3d_gramatica.md` §2.2 NO hace nada:** el `op` del diorama solo esconde (`malla.visible = op > .001` en `capaDiorama`). El bloque semitransparente de la ref. (21,1-22,5 s) queda PENDIENTE DEL MOTOR; mientras, `pinturaK` más lento que `relieve`.
- Lo que dice el chequeo de esta receta: `incl` 34-40 con 3D grande pasa (admite hasta 30); `incl` 68-72 en la vuelta da como mucho un AVISO breve (> 70 durante ≥ 1 s); `desenfoque` 5-9 pasa. La versión anterior de esta tabla (tiempos relativos a «valle», `desenfoque` 0 → 9 → 0, vuelta a `incl` 70-88, «`giro` −14 (órbita de 30-40°)») venía de la prueba técnica `prueba_hyjal.json`, chocaba con el chequeo (88 durante ≥ 2 s = ERROR; desenfoque 0 = AVISO) y con estilo §3.3: se sustituyó el 2-dic.

### 7 B. MUNDO REAL (kit, toma B; detalle en `estilo_atlas3d.md` §3.4)
- El papel `op` 1 → 0 en ~1,2 s mientras `mundo.relieve` .002 → 1 en ~2,5 s y `mundo.op` 0 → 1. Al volver, al revés en ≈ 1,2 s, con la cámara subiendo como en la fase 5 de §7 A.
- Las cámaras van sin `y` (miran al suelo real).
- Cámara alta (`incl` ≥ 65) para seguir lo que camina entre las crestas; plano bajo (`incl` 30-35) para enseñar cómo es el lugar.
- `desenfoque` siempre (6-9), nunca 0.

### 7 C. RUTA POR EL MUNDO en papel (ejemplo trabajado; NO es 3D grande)

Para «marcharon / cruzaron / volaron de A a B» entre zonas lejanas. Es el papel del mundo (el «2D» de la referencia): no gasta presupuesto de 3D. Corrige lo que K7, K8 y K9 hacen mal (§4: sin desenfoque y con la vista general a `dist` 88-94 e `incl` 72-76 sostenida).

```python
MR = "mundo_ruta"                                                          # papel del mundo: pinturas ORIGINALES alineadas (papel.py)
A, B = UV(MR, "bolvar"), UV(MR, "haleh")                                   # pines reales; adentro() si caen en la frontera
ZM = dict(elev=1.3, grosor=.8)                                             # en el mapa del mundo la losa va BAJA
capas  = [PAPEL(MR)]                                                       # plano, letras gigantes, gris .28, orla .35
capas += ZONA(MR, "elwynn", [(g0 - 1, tB + .4)], puntos=[A], **ZM)         # el origen, arriba; se hunde al llegar la flecha
capas += ZONA(MR, "cuna_invierno", [(tB - .2, None)], puntos=[B], **ZM)    # el destino sube EN su palabra (glow + polvo)
capas += [flecha(A, B, tB - .2, AZUL, dur=2.4, ancho=1.6, arco=9, curva=-.08)]   # color del bando; arco que libra el mar
capas += [...]                                                             # ★ de ESTA frase (abajo); no una bandera por defecto
cam = [dict(t=g0, u=A[0] - .06, v=A[1] - .08, dist=36, incl=56, giro=0),             # contexto, cerca del origen
       dict(t=tB + .6, u=.57, v=.46, dist=86, incl=66, giro=-2),                     # vista general: dist ≤ 90 e incl ≤ 70
       dict(t=g1, u=B[0], v=B[1] + .06, dist=32, incl=54, giro=-12)]                 # baja al destino
toma("ruta_mundo", g0, g1, capas, cam, sol=[-40, 80, 30], desenfoque=7, focoRango=.2,
     anclas=dict(origen=[*A, 2.0], destino=[*B, 2.0]))
# 2D (mg_atlas) en las anclas: rotulo(destino, "CUNA DEL INVIERNO", "ruta · esquema"); si la ruta es supuesta, el rótulo lo dice
```
- **`desenfoque` constante (7):** el `toma()` de `wow_bandas_9dic` no pasa a local las claves de `desenfoque` (§8). Si se anima, completar `toma()` antes.
- **Prueba del vacío (magenta)** en la clave de vista general (`estilo_atlas3d.md` §4.1): si enseña el vacío, acercar (`dist` menor) antes que subir `incl` por encima de 70.
- **El ★ sale de la frase, no del ejemplo:** «zarpan» → un barco del juego (si hay modelo en `wx/`) que recorre la flecha con `camina`; «a pie, N pasos» → `huellas` con contador 2D; «desde allí se ve» → `mirada`; «quién manda allí» → entonces sí una `bandera`. Si la frase no pide nada, el ícono o la mini del destino con su rótulo.
- Las flechas se quedan quietas encima si cambia la escala del papel (empalme de 0,6 s, ref. 333-336 s).

---

## 8. Tiempos globales → locales (`toma()`)

`render.py` y `atlas.js` leen tiempos LOCALES (0 = inicio de la toma). Si las tomas se escriben en segundos globales del video, anclados a las palabras con `W()` (lo correcto), `toma()` tiene que restar `g0` a **todos** estos campos:

| Dónde | Campos de tiempo |
|---|---|
| Escena | `noche`, `desenfoque` (claves) |
| Cámara | `t` de cada clave |
| Cualquier capa | `t0`, `t1`, `abre`, `crecer` [t0, t1], `camina` [[t, u, v]] |
| Mapa | `relieve`, `gris`, `oscuro`, `tinteK`, `sat`, `focoK`, `quema`, `op` |
| Losa | `elev`, `sale`, `op`, `tinteK`, `gris`, `oscuro`, `brilloK` |
| Diorama | `relieve`, `pinturaK`, `op` |
| Mundo | `relieve`, `op` |
| Modelo | `dy`, `zoom`, `op` |
| Otras capas | `op` de las capas con claves (no la de `polvo`, que es un número); `dy` de `polvo`, `bandera` y `flecha`; `intensidad` de `vela` y `luz`; `papel` y `vineta` de `escritorio`; `faroles_k` de `corte` |

El `toma()` de `wow_bandas_9dic` (2-dic) convierte `t0`, `t1`, `t`, `camina`, `crecer`, `noche` y las listas de `relieve`, `elev`, `sale`, `op`, `gris`, `tinteK`, `dy`, `intensidad`, `zoom` y `oscuro`. **Le faltan** `abre` (K10: los huevos nunca se abren; lo mismo pasaría con `ventisca`), `desenfoque` de la escena, `pinturaK`, `brilloK`, `focoK`, `sat`, `quema`, `papel`, `vineta` y `faroles_k`. Al copiarlo a un video nuevo, completarlo.

---

## 9. Cómo agregar una capa nueva (la forma de cumplir la REGLA DE ORO)

Cuando la frase pide algo que no está, se programa. El patrón, en `atlas.js`:

```js
// NOMBRE (fecha, video): qué cuenta y para qué frase se hizo. Campos: u, v, … (con sus valores por defecto)
function capaXxx(c) {                       // async si carga archivos (glTF, texturas): entonces `await` en el despacho
  const r = rnd(c.semilla || 1);            // azar DETERMINISTA; nunca Math.random ni relojes
  const m = new THREE.Mesh(geo, mat); scene.add(m);
  if (c.ancla) anclasDef[c.ancla] = () => m.position.clone().add(new THREE.Vector3(0, 2, 0));   // para la capa 2D
  actualizables.push(t => {
    const op = claves(c.op, t, 1), k = suave5((t - (c.t0 ?? 0)) / (c.dur ?? 1));
    m.visible = op > .01 && k > .01;        // oculto = no se dibuja (nada de opacidad 0 con bordes que asoman)
    m.position.copy(P(c.u, c.v, c.dy ?? .1));   // P() en CADA cuadro: así sigue a losas, diorama y mundo
  });
}
// en el despacho:  else if (c.tipo === 'xxx') capaXxx(c);      (con await si es async)
```

1. **Colocar con `P()` en cada cuadro**, no una vez al crearla: así sube con las losas y el diorama.
2. **Si la capa es SUELO** (otras cosas se paran encima), registrarla:
   - como losa: `losasPisables.push({pol, op, cara, caja})`, y `verSuelo++` cuando cambie su cara o su visibilidad;
   - o como relieve: `dioramas.push((u, v) => altura)`.

   Así `suelo()`, `P()` y las flechas la cuentan.
3. **Valores por defecto con `??`** cuando 0 es un valor válido (`dy`, `t0`, `curva`); `||` solo cuando 0 no tiene sentido. Varias capas viejas usan `||` y por eso no aceptan 0.
4. **Animables con `claves()`** y tiempos `t0`/`dur`/`t1` locales. Agregar sus campos de tiempo a la lista de `toma()` (§8).
5. **Materiales de efecto:** `transparent: true, depthWrite: false`, `AdditiveBlending` para luz, y `renderOrder` según la tabla de abajo. Para la sombra de algo recortado: `customDepthMaterial` con `alphaTest`.
6. **Probar** con `render.py <toma> <carpeta> --cuadros …` (sin vigilar renders largos) y mirar las hojas reducidas.
7. **Documentar en la misma sesión:** comentario de cabecera en `atlas.js`, su sección en este archivo (tabla con valores por defecto comprobados), su línea en `estilo_atlas3d.md` y la nota en el `ESTADO.md` del video (§ «Animaciones nuevas», R48).

**`renderOrder` en uso** (lo transparente se dibuja en este orden):

| renderOrder | Qué |
|---|---|
| 1 | diorama, sombras de contacto |
| 3 | llama de la vela |
| 4 | region |
| 5 | aura de la losa, halos de sello y pozo, borde de la ruta |
| 6 | sello, pozo, ruta |
| 7 | haz del sello, nova, línea de la region, canto de la flecha |
| 7,5 | sombra de la punta de la flecha |
| 8 | cuerpo de la flecha, aliento |
| 9 | punta de la flecha, polvo |
| 9999 | viñeta del escritorio |

---

## 10. Historial del 2-dic-2026: lo que faltaba en `estilo_atlas3d.md` (YA APLICADO; no «corregir» estilo hacia atrás)

Esta sección era una lista de diferencias entre el código y `docs/estilo_atlas3d.md`. **Todo se aplicó en estilo el mismo 2-dic** (comprobado contra estilo en la revisión de los críticos). Se conserva solo como historial: si algo de aquí parece contradecir a estilo, manda estilo, que es el actual.

| Lo que decía la lista | Estado en `estilo_atlas3d.md` |
|---|---|
| Faltaban las capas `sello`, `pozo`, `arbol_mundo`, `aliento`, `huevos` y `nova` | En su tabla de capas (§7.3); el detalle está en §5.16 de este archivo |
| Faltaban parámetros de escena (`luz`, `fondo`, `anclasXYZ`, `desenfoque` con claves), de cámara (`fov`, `lineal`) y de casi todas las capas (el GLOW de la losa y su `tinteK` .5 por defecto, `relieve` del mapa en UNIDADES, `soloSombra`, `op` numérico del polvo…) | Estilo §7.3 los resume y remite a §3-§5 de este archivo, que tiene las tablas completas |
| `modelo.adjuntos` decía `mano`/`manoI` | Corregido: `manoR`/`manoL` (estilo §7.3 y §8.6) |
| Decía que `papel.py` borraba las letras del continente | Corregido: **las letras del continente se quedan** (`BORRAR_LETRAS = False`); solo se borran los rótulos del mar (estilo §3.2) |
| `preparar.py diorama` con `--lado 2048 --detalle .6` | Corregido: valores del código `--lado 1024 --detalle .35` y `--agua .6`; `--lado 2048` desde el `_4k` como opción (estilo §3.3) |
| Campos que los comentarios del código citan y **no existen**: `luzK` en `mundo` y `luz` en la utilería del `escritorio` | Anotado en estilo §8.2 (sigue siendo cierto: §5.5 y §5.6 de este archivo) |

---

## 11. Modo 3 INMERSIÓN (7-dic-2026): `revela`, `brasa`, `fuego`, `ambiente`, `near`/`far`, `sobreSuelo`

Gramática: papel → brasa naranja → mundo real revelado en círculo → vuelo rasante (2-4 m) → contrapicado → vuelta sin corte. Ejemplo: `videos/_kit_atlas3d/inmersion.py` → `tomas/I_inmersion.json` (60 s).
- **Escena (E):** `near` (def. .1) y `far` (def. 2000) de la cámara (rasante: near .01); `sobreSuelo` (unidades; .07 ≈ 1,3 m): si la cámara quedaría bajo el terreno del mundo, sube a esa altura (rayo contra las mallas de terreno). `atlas.js` `camaraSobreSuelo`.
- **`mundo.revela`** `{centro:[u,v], borde, radio:[[t,r]] (en unidades de mapa, 0 = oculto, ≥1.6 = todo), brillo:[[t,k]]}`: shader por `onBeforeCompile` que descarta fuera del círculo (borde con ruido) y pinta un anillo de brasa. Con `revela` el relieve se sube .03 sobre el papel (sin z-fighting).
- **`brasa`** `{u,v,dy,tam,int:[[t,k]],op,luz,luzDist,semilla}`: sprites aditivos + PointLight sobre un punto del papel.
- **`fuego`** `{puntos:[[u,v,esc,dy]],op,semilla,llamas,chispas,humo,luz,luzInt,luzDist,viento,chispaTam}`: llamas billboard, halo, humo, chispas y luz que parpadea, ancladas al techo/suelo del mundo por raycast; todo determinista (`rnd`, `ruidoDet`).
- **`ambiente`** `{cielo:{arriba,abajo,op}, niebla:{color,densidad:[[t,k]]}, relleno:{arriba,abajo,int}}`: cúpula de cielo degradado que sigue a la cámara (NO transparente: si lo fuera se pintaría sobre el mundo), `FogExp2` y luz hemisférica.
- Cámara rasante: `dist` 2-3 y `sobre` .33-.7 evitan meterse en muros; pegarse a edificios/árboles tapa el cuadro.

---

## 12. Capas y mejoras AAA del Kit Atlas 3D (21-dic-2026 · `[Neon 21-dic-2026]` · Rondas 1, 2 y 3)

El acabado nuevo entra **solo si la escena lo pide** (`E.calidad: 'aaa'`) o la capa lo pide (`aaa: true/false` manda sobre la escena).
Corrección del 21-dic (Tlacuache): la 1.ª versión SÍ cambiaba tomas viejas (aura de losa, `nova`, `niebla`/`texturaNube`, bruma sobre el
cielo y degradado de `ambiente.cielo`); ya quedaron detrás de `esAAA()`. Comprobado con 9 cuadros de 4 tomas viejas (CoD, Runa ×2, Warcraft)
contra el motor anterior: iguales. **Sigue cambiado para todos:** el aspecto de `placa()` y `sello()` de `mg_atlas.py`.
Estándar de uso: `docs/estilo_atlas3d.md` §14.

### 12.1 Escena (`E`) y postprocesado natural
- `calidad`: `'aaa'` activa micro-relieve normal map de pergamino en mapas/losas, canto de piedra PBR + filete de bronce envejecido en losas y llama/halo orgánico en velas.
- `tonemap`: `true` activa compresión suave **solo de altas luces (`> 0.78`)** preservando la paleta natural sobria del pergamino (cero saturación roja).
- `bloomUmbral` (def. `.76`), `bloomRadio` (def. `14–16`), `bloom` (número o claves).
- `ambientacion`: añade `solTinte` (def. `.05–.06`, cuánto tiñe el sol al pergamino), `tonemap: true`, y `rim: {color, int (número o claves), pos: [x,y,z]}` (luz de contorno direccional).

### 12.2 Mejoras opt-in sobre capas existentes
- **`escritorio`**: `sombraDinamica: true` (mantiene ajuste dinámico de sombras en zoom 3D), `vis` (claves: oculta mesa y utilería durante vuelos rasantes). Props procedurales nuevos en `utileria`: `tipo: 'brujula' | 'pergaminos' | 'monedas' | 'tachuela' | 'botella'` (vidrio verde oscuro translúcido), además de `inclina: [rx, rz]` en grados.
- **`losa`**: `cantoPbr: true` (o `E.calidad === 'aaa'`), `bordeMetal: '#9b7c48'` (filete perimetral superior de bronce con `TubeGeometry` + sombra de levitación de 3 capas).
- **`modelo`**:
  - `mancha: 'auto'` (sombra de contacto ajustada automáticamente al `Box3` real del modelo).
  - `luz: {color, intensidad, dist, decae, dy, parpadeo, halo, haloTam, haloOp}` (luz práctica anclada al modelo: faroles, forjas, antorchas, edificios iluminados).
  - `espectral: {color, borde, op, int}` (modo fantasma Fresnel compatible con `SkinnedMesh` animados).
  - `realce: true`, `realceK` (realce sutil en modelos oscuros sobre mapa).
- **`ambiente`**:
  - `cielo` (ahora con `depthTest: true, depthWrite: false, transparent: true`, nunca pinta sobre los modelos): añade `horizonte`, `nubes`, `nubeColor`, `astro: {dir, color, tam, int}` (luna con mares/cráteres fBm), y `horizonteSilueta: {estilo: 'bosque'|'montana'|'yermo', altura, color, color2}` (silueta 360° en 2 capas + bruma al pie).
  - `nieblaBaja: {u, v, radio, dy, pasoY, color, vel, op}` (3 planos circulares con shader fBm sin bordes cuadrados).
- **`region`**: `estilo: 'tinta'` (lavado cartográfico orgánico con borde doble suave).
- **`nova`**: `estilo: 'runa'` (anillo doble cartográfico con marcas de brújula) · `'sobria'` (el mismo anillo limpio sin marcas) · `'simple'` o nada = la onda de siempre.
- **`E.brumaCielo`**: `true` = la bruma de distancia también cubre el cielo (lo de siempre); `false` = lo respeta (lo normal con `'aaa'`).
- **`vela`**: `suave: true` (o `E.calidad === 'aaa'`: llama orgánica + halo exponencial). Usar `op` (claves) para ocultar el candelabro completo junto con `escritorio.vis` en planos rasantes.
- **`niebla`**: `texturaNube` usa máscara radial `destination-in` y `fog: false` (elimina bordes cuadrados).

### 12.3 Capas nuevas reutilizables (Rondas 2 y 3)

| `tipo` | Parámetros principales (y defaults) | Qué hace y `renderOrder` |
|---|---|---|
| **`almas`** | `u, v, dy(0), t0(0), t1(1e9), color('#d8e8f8'), radio(1.2), alto(4.8), n(18), tam(.34), haz(true), hazDur(1.5), hazRadio(.09), hazInt(.85), opMax(.78), vel(.45), op, semilla` | Haz vertical Fresnel que se disipa + espiral de motas ascendentes (`renderOrder 8`). Almas Hardcore, Sitios de Gracia, portales, balizas. |
| **`agua`** | `poligono([[u,v],...]), segs(96), color('#21475c'), colorClaro('#52879e'), espuma('#d4e2e6'), dy(.22, claves), op(.62, claves), escala(1.0), vel(1.0), brillo(.85), bordeSuave(1.4)` | Rejilla subdividida con distancia exacta al perímetro del polígono: ondas fBm, cáusticas, reflejo especular solar y espuma orgánica en orilla (`renderOrder 3`). `op ≈ .56–.60` deja ver letras del mapa. |
| **`aves`** | `u, v, radio(7.0), alto(6.5), n(14), tam(.62), color('#181412'), ala('#26201c'), vel(1.0), aleteo(8.5), rangoY(2.8), t0(0), t1(1e9), op, semilla` | Bandada de aves/cuervos 3D con alas articuladas, alternancia determinista de aleteo/planeo e inclinación en curva. |
| **`rayos`** *(proyectil)* | `estilo:'proyectil', color('#ff9e3d'), colorCola('#d8441c'), tam(.68), chispaTam(.28), luzInt(10), luzDist(9), op, disparos:[{de:[u,v], a:[u,v], t0, dur(1.35), cada(0), t1, arco, dyDe(.8), dyA(.3), cola(.28), impTam(2.6), luz(true)}]` | Andanadas parabólicas incendiarias con estela continua de 26 sprites solapados, luz móvil, destello y chispas al impactar (`renderOrder 18–21`). |
| **`rayos`** *(arcano)* | `estilo:'arcano', u, v, dy(.2), color('#a96bff'), nucleo('#f0dcff'), rayos(5), radio(2.8), alto(3.4), runaDy(.22), orbeTam(2.4), luzInt(16), luzDist(12), t0(0), t1(1e9), op` | Rayos quebrados animados + círculo rúnico giratorio en shader + orbe + PointLight parpadeante (`renderOrder 16–21`). |
| **`humo_columna`** | `puntos:[[u,v,esc,dy],...], color('#2b2522'), brasa(true), brasaColor('#ff7a28'), viento([.65,-.25]), alto(7.5), capas(14), chispas(14), chispaTam(.18), opMax(.42), op, semilla` | Columnas volumétricas de humo moldeadas con viento (cero bordes cuadrados) + brillo cálido en base + chispas ascendentes (`renderOrder 9–12`). |
| **`nubes_mapa`** | `alto(17), escala(2.6), vel([.022,.009]), color('#f2eadc'), op(.18, claves)` | Velo atmosférico de nubes fBm traslúcidas deslizándose sobre los picos del mapa con fundido suave en bordes (`renderOrder 14`). |

### 12.4 Piezas 2D nuevas en `nucleo/mg_atlas.py`
- **`placa(...)`**: placa forjada con degradado vertical, bisel metálico y remaches en las esquinas.
- **`resolver_colisiones(cajas, fijas=None, limites=...)`**: separa iterativamente cajas `(cx, cy, w, h)` evitando superponerse entre sí ni contra zonas reservadas `fijas` (lista de 4-tuplas `(x0, y0, x1, y1)` como banners de título).
- **`placa_dato(..., solo=None)`**: placa de métrica con barra de proporción, pin de latón y soporte de 2 pasadas (`solo="linea"` primero, `solo="placa"` después).
- **`titulo_epico(img, t, titulo, sub="", dur=4.5, pos="arriba")`**: cartela heráldica forjada con filete + rombo central y barrido metálico (`sheen`).
- **`marcador_tactico(img, t, xy, titulo, sub="", faccion="alianza", ancla_xy=None, dur=1e9, solo=None)`**: marcador táctico por facción (`alianza` / `horda` / `arcano` / `neutral`) con franja heráldica, pin de latón y soporte de 2 pasadas (`solo="linea"` / `"placa"`).
- **`sello(...)`**: sello heráldico oscuro forjado con barrido metálico (sin lavado rosa pastel).

**Ejemplo completo en producción (las 5 capas nuevas + HUD 2D + relieve esculpido):** `videos/wow_hardcore_reglas/atlas/asedio_crestagrana/escena.py` y `render_asedio.py`.

---

## 13. Capas PRO: revelado de cine (21-dic-2026 · Tlacuache) — módulo `nucleo/atlas3d/capas_pro.js`

Se enciende por escena: `modulos: ["/nucleo/atlas3d/capas_pro.js"]` + una capa `pro`. Sin eso no toca nada. Ejemplo completo y afinado:
`videos/_kit_pro/tomas.py` («La noche que se quedó», 10 s) · cuadros + hoja: `videos/_kit_pro/cuadros.py <carpeta> <s> <s> …` (en `turno.py`).

| Capa | Qué hace | Claves |
|---|---|---|
| **`pro`** | Sustituye el revelado de la escena: suma `muestras` (24-48) por cuadro = lente real + movimiento + sombras suaves + bordes limpios, y encima luz, bloom y color | `muestras, lente, niebla, frente, viento, brota, ventanas, ventanaK, sombraNubes, sol, bloom, ao, aoRadio, color, fundido` |
| **`suelo_vivo`** | El papel se vuelve tierra con caminos y hojas alrededor de `u,v` | `u, v, radio, segs, tierra, caminos, anchoCamino, hoja, hoja2, op, conFrente` (≤ 24 tramos de camino) |
| **`farol`** | Luz que se enciende sola cuando llega el frente | `u, v, dy, color, int, dist, halo, haloEn:[u,v,dy], retraso, t0, parpadeo, ancla` (≤ 10) |

- **`lente`** `{obturador, apertura (px), foco, sol}`: `apertura` 6-7 en vista general y **4-5 a ras** (con 8-9 se emborrona el sujeto y se ve la trama).
- **`niebla`** `{densidad, base, alto, dia, color, colorNoche, rayo, rayoNoche, rayos, horizonte, max, grumos, g, alcanceFarol}`: volumétrica, usa el mapa de sombras
  (los techos cortan la luz). A ras **.034-.046**; más de .05 lava el cuadro. `horizonte` .9 funde el borde del mundo con el cielo (sin raya).
- **`frente`** `{desde, hasta, avance, ancho, ruido, sol, solK, cielo, cieloK, muro…}`: línea que cruza el mapa y cambia día → noche; `brota: true` hace
  crecer `arboles` y modelos a su paso. Sirve para nieve, plaga, radiación o ceniza cambiando los colores.
- **`ventanas`**: expresión que busca el material (`"wnd_ext|duskwoodlantern"` en las casas y faroles del Bosque del Ocaso) + `ventanaK`.
- **`color.exposicion`** por claves: subirla (~1.5) mientras la noche se ve desde arriba y bajarla (~1.1) a ras.

Trampas: `duskwoodbush01/02/03/06` salen como pirámides opacas (usar `duskwoodbush07`); los `duskwoodtreecanopy*` y `duskwoodtree07` enseñan el
tronco pelado con la luna (usar `duskwoodtree06` y `spookless01`); los edificios traen `housesmoke` como cono gris → `oculta: "housesmoke"`; dejar un
pasillo sin árboles por donde baja la cámara; `halo` del farol .012-.02 (con .08 quema la calle); las hojas van sin
brillo especular (salían como papelitos blancos) y los árboles con `oculta: "_B4$"` (destellos aditivos que se recortan en disco sobre los faroles). El obturador de `E.obturador` y la capa `pro` hacen lo
mismo con el movimiento: usar uno u otro.

## 14. Capas de ACCIÓN: personajes, tiempo bala y línea de visión (21-dic-2026 · `capas_accion.js`)
`"modulos": ["/nucleo/atlas3d/capas_pro.js", "/nucleo/atlas3d/capas_accion.js"]`. Opt-in: sin estas capas, ninguna toma vieja cambia. Van DESPUÉS de `mundo`; los hechizos y `vision`, después de sus jugadores. Ejemplo: `videos/gaia_arenas_jugadas/atlas/prueba10/toma.py`. Ayudante en yardas: `nucleo/atlas3d/arenas.py`.

| Capa | Qué hace | Campos |
|---|---|---|
| `jugador` | Personaje animado del juego. La zancada sale de la distancia (no patina), pisa el piso REAL del GLB (rayo hacia abajo: sirve dentro de un WMO), gira hacia donde corre o hacia su rival, aro y contorno del bando, silueta detrás de los muros, polvo al correr, ficha con ícono y vida que se acomoda sola | `id, gltf, color, camina [[t,u,v]], yg, mira (id, [u,v] o grados), altoYd, nombre, icono, vida [[t,0-1]], acciones [[t, anim, vel, bucle]], reposo, correr, zancada (4.7 yd), muere, ropa {sat, tinte, luz}, contorno, rayosX, polvo, ficha` |
| `reloj` | Tiempo bala: la acción se frena o se detiene y la cámara sigue. Vale para TODAS las capas de la toma (chispas y llamas incluidas); `real: true` en una capa la deja fuera | `claves [[t_video, t_acción]]`, `rotulo` (franjas negras) |
| `luces_mundo` | Busca por nombre antorchas, braseros y velas del escenario y les pone llama, halo y luz que titila | `busca, salvo (regex), centro, radio (yd), max (luces de verdad), color, int, dist, llama, y` |
| `hechizo` | `corte`, `proyectil`, `haz`, `escudo`, `cura` entre dos jugadores; el impacto da chispas, onda, luz, destello en el golpeado y sacudida | `forma, de, a, t, color, fuerza, vuelo, dur, incl, cura` |
| `vision` | Línea de visión CALCULADA contra las paredes: verde si pasa, roja desde donde se corta. Imprime `[vision] A → B: LIMPIA / TAPADA` | `de, a, t0, t1, textoSi, textoNo, dy` |
| `camara_viva` | Vaivén de cámara en mano y sacudida con cada impacto (cero durante el tiempo detenido) | `mano, sacudida, op` |
| `rotulo` | Letrero nítido sobre el desenfoque | `t0, t1, texto, sub, color, x, y, px` |
| `etiqueta` | Placa opaca con línea hacia un jugador: dice qué es lo que se ve (p. ej. «ESCUDO DIVINO» en la burbuja) | `a, t0, t1 (VIDEO), texto, color, dx, dy, px, hueco` |

**Tiempos:** `jugador`, `hechizo` y `luces_mundo` van en tiempo de ACCIÓN; cámara, `vision`, `rotulo` y `reloj`, en tiempo de VIDEO.
**`vision` no es un adorno:** si el dibujo dice «tapada» y la consola dice «LIMPIA», manda la consola: se mueve al jugador o se cambia la frase.
**La vegetación no cuenta** (regex `BLANDO`: bush, grass, vine, web…): ni tapa la visión ni sube el piso, como en el juego. Aun así, no parar a nadie dentro de un arbusto: se le ven los pies como silueta. Revisar antes con `videos/gaia_arenas_jugadas/atlas/prueba10/cerca.py x z radio` (objetos cercanos) y `alturas.py` (piso).
**Fichas que no confunden (4 rondas de revisor):** la línea sale del borde de la ficha y termina sobre el hueso `bone_Head` del modelo, sin bolita (tapaba la cara), siempre detrás de las fichas. Si se amontonan, se apartan a mano en tiempo de VIDEO: `fichaDx=[[t, px]]` y `fichaDy=[[t, px]]` en `jugador`; `sobreCabeza` (fracción de su altura, .17 por defecto) acerca la punta. Nunca dejar que la línea cruce los pies o el aro de otro del MISMO color: se lee como suya. **Ficha puesta a mano = se queda donde se puso:** con `fichaDx`/`fichaDy` distintos de 0 el acomodo automático ya no la mueve (antes la trepaba encima de otra con una línea larguísima).
**Línea de visión tapada:** recta y PUNTEADA (con ondas parecía un rayo); la limpia va continua.
**Congelar un golpe:** mirar antes la animación por fases (cuadros sueltos cada 0,1 s) y poner el congelado donde el arma se ve en alto; `acciones` = `[t, animación, velocidad, bucle]` (el 4.º NO es velocidad: repite la animación esos segundos). Fases del guerrero orco (1 s cada golpe): `Attack1H` pega en .45-.50 y enseña el hacha entera en .56-.64; `Attack2H` pega en .45-.50. El `hechizo` corte va en inicio + .45.
**Clases (`arenas.CLASES`, 11):** guerrero, paladín, sacerdote, mago, caballero de la muerte, druida, pícaro y, PROVISIONALES con el PNJ del disco que más se parece, cazador, chamán, brujo y monje. Faltan de exportar cazador de demonios y evocador (iconos ya bajados: `clase_demonhunter`, `clase_evoker`). Hoja de todas: `prueba10/clases.py`.
**Letreros:** `vision` acepta `dx/dy` y `rotulo` acepta `x` (0-1) y `y` (px).
**Revisar en movimiento antes del revisor:** borrador con 2 muestras de `pro` (≈ 60-80 s de render) + `prueba10/tira.py video hoja.jpg t0 t1 paso`: los brincos de las fichas no se ven en cuadros sueltos.
**Consola de Windows:** nada de «→» en `console.warn/log` de un módulo: `render.py` corre en cp1252 y se cae.

### 14.1 Explicar una jugada: capas y claves nuevas (22-dic-2026 · Gavilán)
Ejemplo entero: `videos/gaia_arenas_jugadas/atlas/tomas_v2.py` (T0 presentar equipos; R1-R3 repeticiones que abren y cierran en la cámara de la partida).

| Capa | Qué hace | Campos |
|---|---|---|
| `flecha_ataque` | Arco de quien pega a quien recibe | `de, a, t0, t1, color, alto (yd), ancho, punta (false = lazo punteado), hueco, entra` |
| `regla` | Mide en el piso, con marcas y un número que corre y se clava | `de, a, t0, t1, metros (lo que dice la voz), corre, texto, dx, dy` |
| `foco_jugador` | Oscurece todo menos a uno o varios, con columna de luz | `a (id o lista), t0, t1, color, sombra, radio, columna (luz, .30)` |
| `senal` | Placa con flecha sobre un jugador o un punto. Sin `sep` se posa ENCIMA de su ficha y nunca la tapa | `a` o `u, v, yg; t0, t1, texto, color, px, sube` |
| `hielo` | Bloque de cristales alrededor de alguien | `a, t0, t1 (ACCIÓN)` |

**En `jugador`:** `marcas [t0,t1]` (fuera de ahí, ni aro ni ficha: pose limpia del juego) · `fichaT [[t0,t1]]` (la ficha solo sale cuando la voz la necesita; el aro sigue) · `rol` + `rolT` · `miraT` · `gris` · `vuela` + `alas` · `fichaEsc`. Todo en tiempo de VIDEO salvo `vuela`, `miraT` y `gris`.
**En la raíz de la toma:** `crece [[t, factor]]` (las figuras se agrandan al explicar y vuelven a su tamaño en la pose del juego; 1.3-1.45 basta) · `relleno` y `contorno` (que no queden siluetas negras de noche) · `poseJuego: true` · `arena: true` (sin mapa de papel: `chequeo.py` baja a AVISO «mapa girado» y «3D > 14 s»). `repetidos.py` trata estas capas como gramática.
**En `hechizo` proyectil:** `opaco: true` cuando el fondo es claro o brilla (la luz se suma y desaparece: los disparos no se veían sobre la peste verde) y `bulto` para agrandar la bala.
**La ficha calla el nombre** cuando la `senal` de encima ya lo dice; el aro del impacto se dibuja sobre lo más alto que pisa (los adoquines lo mordían) y la silueta de rayos X no pinta nada bajo el piso.
**En `mundo`:** `oculta` = regex de mallas del GLB que estorban (three quita los puntos de los nombres: escribir `.?`); `recorte [[x0,x1,z0,z1,yMin]]` quita lo que tape la cámara.
**Lecciones:** (1) cada personaje en su COLUMNA de pantalla (≥ 2 yd entre vecinos vistos desde la cámara) o las fichas brincan; (2) el nombre va casi blanco con un toque del bando: en rojo oscuro no se lee; (3) la cámara entra por el lado donde nadie tapa al que se nombra; (4) palabra → letrero con ≤ 0,2 s de diferencia, y la cámara llega antes que la palabra; (5) posición desconocida = no se dibuja, se dice con un letrero. (6) **`jugador` sin `vida` dice «100 %»:** en una jugada real, poner SIEMPRE la vida que marca el juego en ese cuadro (el espectador la ve justo antes del fundido); si no se lee, `ficha: false`.

### 14.2 Personajes de Retail con ropa y armas (`nucleo/atlas3d/wowexport/`)
wow.export 0.2.21 exporta el PNJ desnudo; `parche_equipo.py` (sobre una COPIA, nunca la instalación buena) le agrega armas, hombreras y casco, y deja `<modelo>.adj.json` con los puntos de anclaje de verdad. Orden: copiar la app a `C:/tmp_gavilan/wowexport` → `parche_equipo.py` → `puente.py abrir` (127.0.0.1, puerto propio, clave por sesión) → `criaturas.py lista.json salida/` → `puente.py cerrar` → borrar la carpeta. Usar el CDN de Retail: a la instalación local le faltan archivos. Se come la memoria: cerrarlo antes de un render.
**Clases (`arenas.CLASES`, corrige lo de arriba):** las 13 de Retail tienen modelo, más variantes por raza (`guerrero_tauren`, `monje_humano`, `monje_tejedor`) y `rana` (Maleficio). Los GLB están en `wx/npc_ok/ar_*` y no se versionan.

### 14.3 Las 16 arenas de Retail (`arenas.ARENAS`, 23-dic-2026)
Todas con sus objetos y sus luces, en `wx/mundo/` (no se versionan). **Hoja:** `videos/_kit_atlas3d/arenas/hoja_arenas.jpg` (se rehace con `turno.py … "python nucleo/atlas3d/arenas_hoja.py [clave]"`).
Claves: `lordaeron, maldraxxus, dalaran, nagrand, filospada, tolviron, pico_tigre, torre_grajo, ashamane, punta_gancho, mugambala, robodromo, empireo, enigma, nokhudon, carniceria`; `nombre` = el oficial en español. Fuera: 559 y 562 (las viejas Nagrand y Filospada, retiradas del juego).
**Uso:** `A = Arena("nagrand")` → `A.mundo()` (ya trae su `oculta` y su `recorte`), `A.luces()`, `A.jugador(…)`, `A.cam(…)`; el centro de la pelea es `A.d["centro"]` y el suelo `A.d["piso"]`. Si se pasa otra `oculta`, sustituye a la de la arena: copiar la suya y sumarle.
**Trampas:** (1) coordenada del GLB = (32 − casilla) × 533,33 yd en los dos ejes; (2) el origen del edificio NO es el centro de la arena (en Torre Oscura está a 210 yd): buscar las gradas, puertas o antorchas; (3) puede haber un piso de pruebas debajo (Robódromo: el bueno está a 70 yd de altura); (4) `techo` corta lo de arriba en las techadas; para una vista a ras con techo, pasar `recorte=[]`; (5) polvo, brasas, haces y telarañas salen como recortes de papel: van en `oculta`; (6) el agua de los charcos (Punta Garfio, Torre Oscura) es un color plano: que no sea el centro del plano; (7) Crisol Enigmático no tiene nada que arda: no lleva `luces`.
**Arena nueva:** `wowexport/arenas_export.py <clave>` (Carnicería tardó 35 min) → `arenas_glb.py <clave>` dentro de `turno.py` (arma el GLB CON interiores y mide el piso con `medir_arena.py`) → fila en `ARENAS` → `arenas_hoja.py <clave>` y mirarla.

### 14.4 Capas de Minecraft (`minecraft/capas_mc.js`, 23-dic-2026 · Ajolote)
`aire_mc` (cielo, sol, nubes de bloques, bruma y luz por hora), `vida_mc` (viento, agua, variación por bloque) y `texto_mc` (letras de
bloques dentro del mundo). Se ponen con `minecraft/aire.py`; uso y cuándo: `estilo_atlas3d.md` §11.5.

## 15. Capas de NOVELA: personajes actuados (21-dic-2026 · Ajolote · `nucleo/atlas3d/capas_novela.js` + `novela.py`) — PRUEBA, no es regla
Escenas con personajes que hablan, se miran, pelean y caminan dentro de un escenario del juego, SIN mapa. Módulo aparte: no cambia ninguna toma existente.
Ejemplo completo: `videos/_kit_atlas3d/ajolote/2026-12-21_novela_lore/toma.py` (4 escenarios, 30 s). Todo se escribe en segundos del VIDEO (`de`/`a` en el JSON).
```python
from novela import Escena, WX
e = Escena(WX + "mundo/ventormenta_trono.glb", [x0, x1, z0, z1], yg, t0, t1)      # escenario, marco en coordenadas del GLB, altura desde la que se busca el piso
e.actor("bolvar", "nov_bolvar", [(0, (x, z), "solomon")], altoYd=2.16, voz=[(14.2, V["b1"])], ve=[[0, "solomon"], [15.3, dict(hacia="solomon", gira=42)]],
        acciones=[[20.35, "EmoteTalk", .9]], oculta="Main-hand")
e.plano(14.05, "bolvar", "solomon", ang=-22, lejos=1.45, h=.88, fov=34, hasta=dict(lejos=1.2))                                  # plano de «bolvar» visto desde «solomon»
e.libre(8.6, x, z, yg, dist, incl, giro, fov, hasta=dict(dist=31))                                                              # plano de situación
e.json("trono.json", alto=1080, luz=dict(clave=…, contra=…), capas_extra=[…, pro])
```
| capa | qué hace |
|---|---|
| `actor` | modelo animado del juego: `tramos` (dónde está o por dónde camina, a quién mira), `acciones` (animaciones del modelo, se funden solas y manda la más NUEVA), `ve` (la cabeza sigue a otro actor o `{hacia, gira, baja}`), `boca` (quijada según el volumen de la voz), parpadeo propio, `prestado` (arma de otro GLB), `sueltaArma`, `oculta`, `ropa`, `ojos` encendidos, sombra de contacto en pies y cuerpo |
| `planos` | cámara de cine: `ang` desde el eje entre dos actores (0 = ojos del otro, 20-35 = contraplano, 90 = plano de dos), `lejos` en yardas, `hasta` = empuje lento; luz clave (con sombra) y contraluz que siguen al que habla; avisa en consola si un muro tapa la cara |
| `chispazo` | choque de armas: chispas, luz y sacudida · `motas` polvo o brasas · `llano` agua (`ondas`) o campo bajo un escenario recortado |
| `adornos` / `telon` | `e.adorno((glb, pos, quat, escala), …)` pone modelos con la posición y el giro que traen en el WMO del juego (MODD: así salieron las estatuas de Ventormenta) · `telon` cierra una puerta que da al vacío (con `puerta` = imagen de una hoja) |
| `sombra_viva` | lámpara cuyo haz lleva la silueta animada de un modelo: una persona proyecta la sombra de OTRA cosa sobre la pared real |

**Lo que costó aprender:** los párpados del GLB en reposo vienen CERRADOS · la malla `EyeGlow` tapa los ojos de blanco (se oculta sola) · los cortes van en medio cuadro (`corte()`), o el obturador de `pro`
mezcla dos planos · los emotes del modelo mueven la cabeza: sumados a `ve` dan la nuca; girar ≤ 45° respecto al interlocutor · las armas bajan con el brazo: mirar el cuadro del choque ·
**el render lo mandan las PIEZAS del escenario, no el exterior: Villa del Lago casi entera (7 859 piezas, 1,2 M de triángulos) = 1,97 s por cuadro; Ventormenta (247) 0,29; el trono (67) 0,16 → recortar lo que no se ve y juntar mallas por material ANTES de dirigir** ·
`node --check` NO revisa módulos `.js`: copiar a `.mjs` · elegir la pose de una sombra con `siluetas.py` (sin GPU) antes de renderizar · los WMO recortados tienen puertas al vacío: cielo oscuro en interiores, `llano` afuera (`recorta_wmo.py` lista y recorta grupos) ·
hablan solo con quijada (no hay formas de labios): mejor 3/4 que de frente, y frases ≤ 4 s por plano.

### 15.1 Vestir un escenario ya hecho (23-dic-2026 · Ajolote · `nucleo/atlas3d/viste.py`)
Abre un escenario terminado, le suma capas de cerca, medio y fondo SIN mover lo que ya estaba y lo guarda aparte. Todo se funde en una malla por textura: ~500 piezas = 30-60 mallas y ~20 mil triángulos.
Ejemplo completo: `videos/novela_ermitano/viste_sets.py` (choza, alcaldía, plaza, camino, cementerio).

| Función de `Viste` | Para qué |
|---|---|
| `sobre(glb, x, z, desde, giro, esc)` | apoya la pieza en lo primero que haya debajo de `desde` (repisa, mesa, piso): así nada flota |
| `pon(glb, x, y, z, giro, esc, incl, tinte)` | a mano: cuadros, cosas colgadas |
| `regados(glbs, n, alt, zona, semilla, …)` | maleza y hierba en manchas, nunca parejas |
| `lejos(glbs, n, alt, r0, r1, …)` | última línea de árboles en tarjetas pintadas del propio modelo |
| `luces([(x, y, z, giro)], w, h, color)` | ventanas encendidas a lo lejos |
| `tarjeta(glb, …)` | foto rápida de un modelo, para armar catálogos sin GPU |

- **Los modelos miran a +x:** giro 0 = al oriente, −90 = al sur (+z), 90 = al norte, 180 = al poniente. Los cuadros también.
- **Nada crece entre la cámara y la persona:** `pasillos()` saca las líneas de TODAS las tomas del escenario y ahí no se siembra; luego `cam_aj.py tapa <glb> <tomas>` lo comprueba con 0 avisos antes de gastar GPU.
- **El fondo claro salía de la bruma, no del cielo:** `pro.niebla.color` (y `colorNoche`) pinta el horizonte. Ocaso, noche y amanecer apagado: `CIELO` en `toma_aj.py`.
- Lo que cuenta la historia manda: antes de vestir, lista de pistas que no se tapan (rasguños, abrigo, repisa) y de lo que cambia entre visitas.
- **Se viste lo que VE cada cámara, no el cuarto (v2 de la choza):** la v1 llenó rincones que casi nadie ve y los planos que más se repiten salieron iguales. Orden: sumar segundos por encuadre (`cam_aj.camaras`), sacar con `rayos_aj.py <set> <toma> <s>` los puntos del muro que caen en cuadro, y vestir ahí a media altura y a los lados.
- **Sombreritos:** `Esc.corona(x, y, z)` da los segundos que un punto queda pegado a la silueta de una cabeza en planos de cerca. Con muchas cámaras siempre sale algo: se quita lo que pasa de ~19 s y todo utensilio con punta junto a la cara.
- **Paredes inclinadas:** un cuadro puesto en la x del zócalo se hunde en la pared más arriba; medirla a la altura del cuadro con `rayos_aj.py` y dejar ~0,3 yd.
- **Costo medido (1080p, 24 cuadros por escena, 23-dic, v1):** choza 0,54 → 0,67 s/cuadro; plaza igual; puesto del camino 0,88 → 0,75.
- Copiar los modelos a una carpeta local antes de producir (`wxc/`): el disco externo se desconectó a media jornada.

### 15.2 Suelo nítido y noche negra (24-dic-2026 · Ajolote · `nucleo/atlas3d/capas_suelo.js` + `texturas_finas.py`)
Para escenas a la altura de los ojos, donde el piso era una foto estirada. Todo opt-in; `atlas.js` no se tocó. Ejemplo completo: `videos/novela_ermitano/suelo_aj.py` (`aplica(d, escena)`).
- **`suelo_fino`** (después de `mundo`; `E.modulos += '/nucleo/atlas3d/capas_suelo.js'`): `{tipo, malla:'^suelo$', marco:[x0,x1,z0,z1], mascara:'….png', capas:{tierra, tierra2, pasto, camino}}`, cada capa `{url, yd: yardas por loseta, tinte, bulto: relieve en yardas}`. Repinta la malla ya cargada con losetas del juego en mosaico, sin repetición visible, mezcladas por altura y con relieve. No mueve vértices: nadie flota ni se hunde.
  - Máscara: R = camino · G = pasto · B = sombra al pie de las cosas. **La fila 0 es z0** (el módulo carga sin voltear; con el volteo de fábrica de three.js todo el suelo salió al revés de norte a sur y nadie lo notó hasta que una letra trazada en tierra cayó en piedra). Probarla con algo de sitio conocido.
  - Empedrado: relieve ≤ .06. El módulo lo suaviza solo a menos de 7 yd; más fuerte parece plástico.
- **`filo`**: `{tipo, lista:[{de, a, u, v, yg, desde:[dx, dz, dy] en yardas, color, int, abre}]}` = luna por detrás de UNA figura que se pierde en lo negro, sin aclarar el fondo.
- **`texturas_finas.py`** (GPU: en `turno.py`): `glb` reescala ×4 las texturas chicas dentro de un GLB · `--losetas` prepara las del suelo · `madera` cambia la madera borrosa de un poste por otra del mismo escenario, con la veta a lo largo · `monticulo` cambia el montículo de tumba de 26 vértices por tierra suelta cuya falda muere en el piso (subdividirlo lo dejaba como piedra de río).
- **Noche negra** (el usuario, 24-dic: «los fondos blancos quedan mejor negros ahi»): cielo, niebla y `fondo` casi negros, `rayos` ≤ .07 (su ámbar pintaba una franja café en el horizonte). Lo que se pierda se alumbra a ELLO (farol, contraluz, `filo`), nunca subiendo el fondo.
- **Piedras y matas sueltas:** a ≥ 2 yd de gente y de la utilería que cuenta la historia (una mata tapó las costillas de la pista) y lejos de las cámaras; regenerarlas si alguien mueve una cámara.
- **Costo medido:** `final` 0.216 → 0.232 s/cuadro, `plaza` 0.221 → 0.245. Bosque y cementerio, sin medir.

### 15.3 Cuerpo, manos, materiales mate y ventana de misión (25-dic-2026 · Ajolote · `capas_novela2.js`, `cuerpo.js`, `materiales_novela.js`, `nucleo/mg_mision_juego.py`)
Notas de Edson al capítulo 1 («Siete costillas»). Todo opt-in; `atlas.js` y `capas_novela.js` no se tocaron. Ejemplo completo: `videos/novela_ermitano/cuerpo_aj.py` (`aplica(d, escena)`, una sola vez, al final, sobre la toma terminada).
- **Actores:** en vez de `capas_novela.js`, cargar `/nucleo/atlas3d/capas_novela2.js` (los mismos actores, más lo de abajo).
- **`E.piernas = true`**: camina mientras habla. El gesto mueve solo torso, brazos y cabeza; cadera y piernas siguen el camino. El paso se ajusta a la zancada natural del modelo, que imprime el registro (`ZANCADA`). `E.midePies = true` mide cuánto resbala el pie que pisa: caminando, menos de 0.5 yd/s. Corriendo la medida no sirve (hay momentos sin pie en el suelo): se mira en movimiento.
- **`E.manos = true` + `lleva: [{gltf | papel, agarra: {modo, mano, punto, eje, cara}}]`**: `puno` (espada, cuchillo, costilla), `cuelga` (farol, bolsa: a plomo y fuera de las piernas), `apoya` (pala contra el piso), `pinza` (hoja tomada por la orilla de abajo). `eje` es el del mango EN EL MODELO: medirlo antes (la espada lo trae en X, el farol en Y).
- **Cartas y notas:** la hoja se toma con el pulgar delante y los otros dedos detrás; el cálculo usa la piel real de cada yema, no el hueso (el hueso decía que estaba detrás y la yema asomaba por el papel). Revisarlo en el acercamiento donde se lee la carta, no en el plano abierto.
- **Candado:** `cuerpo_aj.aplica` se detiene si la escena carga un módulo de actores sin estos arreglos. Al sumar una variante de `capas_*.js`, ponerla en `VIGENTES`.
- **`E.mate = true` + `materiales_novela.js` como último módulo y `{tipo:'materiales', contra, noche}` como última capa**: todo mate menos metal, vidrio, agua y ojos (Edson: «el pasto no debería ser un material reflejante»). La luz de contra toca solo a los personajes. `contra`: 1.7 afuera, 1.0 adentro (a 1.7 pintaba de azul cuchillas y nucas). `noche`: luz pareja y sin tinte para que el suelo no se vaya a negro; se usa 1.5 / `E.luz` en exteriores con `luz` < .6.
- **Arma negra = le falta su textura:** el exportador la dejó solo con la capa de reflejo (`armorreflect…`). Revisar los materiales del GLB; se vuelve a sacar pasando el número de la textura a `M2Exporter`.
- **Ventana de misión** (`nucleo/mg_mision_juego.py`): piezas originales del juego y cursor que acepta. Solo con texto real de la misión, nunca de relleno.
- **Repaso antes de renderizar:** `repaso_aj.py arma | hojas` saca un cuadro por plano de todas las escenas y arma las hojas.

### 15.5 ESCENARIO COMPLETO: fondo, interiores, vida y rutas (27-dic-2026 · RGC §R87) — OBLIGATORIO antes de dirigir
Lista por escenario, con un cuadro real hacia cada lado que use la cámara:
- **Fondo:** exportar también las casillas VECINAS del terreno (no solo la del lugar), con sus cerros y árboles; si aun así queda horizonte pelón, siluetas de montaña de la zona con neblina. `lugar.py` puede dejar fuera piezas con `fuera=(…)`: revisar qué se quitó y que no deje un hueco (así perdió su interior la entrada de las Minas).
- **Sin cielo entre los árboles (Edson, 28-dic-2026; OBLIGATORIO en Nadie Lee la Misión, `docs/img_asi_no_cielo.jpg`):** los bosques del juego son ralos y por debajo de las copas se cuela el cielo aunque estén todos los árboles reales. Se cierra con tres cinturones de modelos de la MISMA zona alrededor de la acción: copas enormes (cada ~15 yd), árboles medianos y pinos (cada 7-9) y arbustos sueltos (cada 8; más juntos parecen barda), de 26-33 yd hasta 110-150, más neblina del color del bosque para que se separen las capas. Función lista: `bosque(...)` en `videos/novela_comica_prueba/lugar_c.py` (`limpio` = zona de acción, `conos` = vista que no se tapa, `sol` = lado sin copas para no apagar la escena); cuesta ~200 mil triángulos. Medidor: `python nucleo/atlas3d/hueco_cielo.py toma.json [--cuadros …] [--hoja x.jpg]`, tope 3 % del cuadro. Medido en la prueba: de 31 % a 0 %.
- **Roca de cueva:** malla con salientes y textura nítida del juego, en café-gris; faroles que la rocen de lado; vigas y pasarelas pegadas. Una mancha lisa azul se lee como cielo nocturno.
- **Bocas y huecos:** detrás de cada puerta, ventana, casco roto o techo abierto se pone lo que de verdad hay ahí. Nunca un degradado.
- **Fauna y utilería viva:** animación de reposo del modelo, desfasada; fuego, humo, vapor y telas en movimiento.
- **Rutas:** comprobador en CPU de cuerpos y pies contra la geometría, en todos los cuadros; validarlo primero con un caso que se sepa malo.
- **Gestos:** tira de 6-8 cuadros por segundo de cada gesto DESDE la cámara del plano (un brazo que va a la nuca desaparece visto de frente); el comprobador avisa de muñecas y codos detrás o dentro del torso.
- **Objeto en la mano:** se comprueba el agarre en un cuadro a 1080p con luz real, al subir, arriba y al bajar (no basta la tira); y que siga en la mano en el plano siguiente.
- **Orden:** escenario aprobado → rutas sin choques → tomas → revisor aparte → render.
### 15.4 Albion «vestir»: escenario, elenco, cámara y nombres del mapa (26-dic-2026 · Ajolote · `nucleo/atlas3d/albion/vestir.py`, `vestir.js`, `vestuario_tomas.js`)
Se aplica encima de una toma de Albion ya hecha: `E = vestir.viste(E, 'T1')`. No toca tiempos ni acciones y todas las piezas son del juego. Ejemplo y qué conviene en cada toma: `videos/_kit_atlas3d/ajolote/2026-12-26_albion/COMO_USARLO.md`.
- **`alb_viste {toma, paleta?, ajuste?, sombras?, silueta?, plata?}`**: cinco paletas (`salon`, `boveda`, `tarde`, `yermo`, `noche`), siempre luz fría contra cálida. La receta de cada toma vive en `vestuario_tomas.js`. Herramientas para una toma nueva: `mueble`, `grupo` (almacén, taberna, armería, ruina, campamento…), `lumbre`, `rayo`, `motas`, `terreno`, `cielo`, `quita`, `mueve`, `regula` (baja las luces de la toma), `gira` (voltea a los de espaldas) y `protagonista` (luz de cara que lo sigue).
- **`alb_nombres {centro, S, desde, hasta, zonas, region}`**: nombres oficiales sobre el mapa. Se pintan después del desenfoque, por eso nunca salen borrosos.
- **`E.elenco = {papel: 'pj3/…'}`**: cambia el traje de un papel sin tocar la toma. **`E.reposo = 1`**: baja los brazos abiertos cuando cuelgan; no toca un gesto con la mano arriba.
- **`alb_elenco {gente}`**: hoja para ver los trajes juntos antes de repartirlos.
- **Trampas:** los libreros van con `ry 90` (con −90 se ven por detrás) · los muros del castillo tienen la cara desplazada: se corrigen con `mueve` · un aro que suma luz desaparece sobre arena clara, ahí va como pintura · hay trajes de pechera sin botas: ponerlas con `zap` en `elenco_v2.py` · las piezas de mujer traen 31 huesos y se emparejan por huella.
### 15.6 KIT CÓMICO: comedia exagerada con efectos (28-dic-2026 · Tlacuache + Ajolote · `capas_comica.js`, `capas_comica_fx.js`, `comica_post.py` en `nucleo/atlas3d/`)
Para gags de Nadie Lee la Misión al ritmo del Capitán Grim (se copia el oficio, nunca un chiste, un personaje ni un cuadro suyo). Edson, 28-dic: «le faltan efectos para verse mejor como el video de referencia». Ejemplo completo: `videos/novela_comica_prueba/` (`base.py` = luz y revelado, `toma.py` = actuación y efectos, `post.py` = golpes de cámara, `mezcla.py` = sonido; `FX=0` lo hace sin efectos para comparar). Módulos, en este orden: `capas_accion`, `capas_vancleef`, `capas_pro`, `materiales_novela`, `capas_comica`, `capas_comica_fx`.

**Qué hace que la referencia se vea bien (en este orden):** 1) luz: brillo suave en lo claro, contraste alto, fondo más oscuro que el personaje; 2) lente: fondo desenfocado en todo acercamiento; 3) el golpe dura 2-4 cuadros y luego TODO se congela; 4) plano abierto quieto contra cara pegada a la cámara; 5) la interfaz del juego como remate. Los adornos van al final.

**Revelado** (`L["rev"]` en `base.py`): `ap` desenfoque en px por plano (abierto 5-7, medio 9-11, acercamiento 14), `bloom` .8-.9 con `umbral` .55, `con` 1.2, `vin` .5, sombras azules y luces cálidas. `exp` con claves baja a .6-.8 mientras hay aura: así la luz del efecto manda. `corta((t, v), …)` da un valor por plano sin transición.

**Actor** (`comico`): todo con claves (reloj de cada animación, aplastar, vuelco, huesos). Nuevo: `borde: [color, fuerza]` (filo de luz que lo despega del fondo, 1.5-1.8) y `sombra: [radio, opacidad]` (contacto con el piso). Fantasmas: `fantasma`, sin `borde`.

| Efecto 3D | Para qué | Claves |
|---|---|---|
| `fx_aura` | se cree héroe: llamarada, luz, chispas y piedras que flotan | `actor, k [[t, 0-1]], color, color2, alto, ancho, brillo, luz, frente, hueco, chispas, piedras` (plano abierto: `hueco .75, frente .05`, o se come al personaje) |
| `fx_estela` | cinta de luz de un arma que sigue su punta real | `actor, cosa` (cuál de `lleva`)`, t [[a, b]], dura, color, color2, k, de` |
| `fx_onda` | anillo en el piso, cráter de tierra y piedras que saltan | `lista [{t, x, y, z, r, dur, piedras, fuerza, grieta, queda, tam, color, tierra}]` |
| `fx_gota` | sudor que resbala por la frente | `actor, lista [{t, dur, der, arr, fre, baja, r}]` (yardas desde la cabeza, vistas por la cámara) |
| `fx_aire` | polvo brillante y hojas con viento | `x, y, z, radio, alto, motas, hojas, viento, color, sube` |
| `fx_haces` | rayos de sol o de luna entre los árboles | `lista [{x, y, z, ancho, largo, inc, op, a}], color, k` (op ≤ .17; más se ve como reflector) |
| `fx_resplandor` | luz puntual con claves | `actor` o `x, y, z`; `int, color, dist` |

| Golpe de cámara (`comica_post.Efectos`, sin volver a dibujar el 3D) | Cuándo |
|---|---|
| `golpe` acercón que rebota con estallido | todo choque; fuerza según el peso (.3 la espada, 1.25 el manotazo) |
| `impacto` 2 cuadros de tinta | UNA vez por gag, en EL madrazo. Nunca parpadeos seguidos |
| `lineas` líneas de concentración | cuando presume o carga poder |
| `barrido` latigazo montado en el corte | cambios de lugar o susto; no en todos los cortes |
| `velocidad`, `destello`, `oscuro`, `congela` | carrera, chispazo, apagar el mundo, peso del golpe |

**Regla de comedia:** el efecto grande va donde el personaje SE CREE grande y se apaga en seco donde falla (aura, torbellino y música al tope → sale un «1» chiquito). Si todo brilla, nada da risa. En la cara inocente, el silencio y la fila de fantasmas no hay efectos de golpe.
**Lo que enseñó el crítico a ciegas (28-dic; escogió la versión con efectos):** el dato del remate (el «1») va GRANDE, separado del cuerpo, ~1 s y sin ningún efecto alrededor · un personaje jorobado visto de espaldas parece decapitado: que ya venga volteando cuando entra el corte · el que sale volando se ve irse, hacerse chiquito y acabar en un brillito · nadie se queda 2 s sin gesto (el ángel suspira y niega) · se acaba en una REACCIÓN de cerca (el gnomo voltea a cámara con la fila detrás), nunca en el plano abierto.
**Sonido:** cada efecto con el suyo, del juego (`exp/son_fx.py` baja por número de archivo: carga sagrada, Avatar, Torbellino, Ola de choque, Atronar), y se corta con el efecto.
**Trampas:** los tipos `aura` y `gota` ya existen en `atlas.js` con otro sentido: por eso el `fx_` · los `fx_` con `actor` van DESPUÉS de su `comico` · las piedras del aura se esconden a menos de 2.4 yd de la cámara (se atravesaban) · el corte de cámara se ve un cuadro antes de lo escrito: las ventanas `ve` empiezan .05 antes · no poner `estrella` encima de un `impacto` · probar los golpes sobre un video ya hecho con `ve_imp.py`, sin GPU.
**Antes de dar por bueno:** `borrador.sh` (540p, unos 3 min de máquina) mide el cielo, saca tiras por gesto y dos hojas sin nombre (antes y después) para el crítico a ciegas.

**Modelos de VANILLA para la comedia (Edson, 28-dic: «los de vanilla dan más risa»).** La cara vieja y tiesa, pegada a la lente, ES el chiste; los modelos nuevos actúan demasiado bien.
1. `python nucleo/atlas3d/wowexport/classic.py` abre la copia propia de wow.export con Classic Era y deja lista la pestaña de personajes.
2. `videos/novela_comica_prueba/exp/vanilla.py ver|saca <clave>` viste y exporta jugadores (cara, pelo y armadura en `exp/elenco.json`) con 40 animaciones; `vanilla2.py`, criaturas y armas. ~3-5 MB cada uno.
3. Cerrar al final: `python nucleo/atlas3d/wowexport/puente.py cerrar`. Nunca pedirle la lista completa de archivos por el puente: se atora; buscar nombres en `C:/tmp_gavilan/datos/Default/casc/listfile/listfile-strings.dat`.
4. La quijada (`Jaw`) se mueve con el volumen de la voz: `voces_v2.py` → `boca(quien)`. La misma tabla de frases alimenta boca y mezcla, así nunca se desfasan.

**Receta de humor (mecanismo, no chistes; `referencia_grim.md` § «Los dos videos de Edson»):** jugadores en llamada, no personajes · cada uno con UNA terquedad y seguro de tener la razón · lo épico tocado en serio para una estupidez · cara tiesa 1.5-3.5 s · corte al inútil · el desastre, lejos o en negro · los muertos siguen discutiendo · el remate lo da la interfaz con el texto exacto del juego · alguien a quien querer. Prueba antes de animar: ¿le pasó a cualquiera que jugó?

**Trampa del corte (28-dic):** `cam`/`libre` ya ponen el corte de cámara medio cuadro antes; pasarle `t - 1/60` lo adelanta un cuadro entero y sale un cuadro suelto con el plano nuevo y los personajes viejos. A la cámara, el tiempo tal cual y en múltiplos de 1/30; a los actores (`ve`, `pos`, `giro`), `t - 1/60`. Se comprueba con `videos/novela_comica_prueba/cortes.py`.

**Lecciones de actuación cómica (28-dic, `videos/novela_comica_prueba/toma2.py`):**
- **Pose fija:** el `Stand` de Hogger voltea solo; `Stand#1` se queda de frente. Un golpe congelado en lo alto = `Attack1H` detenido en 0.25 s.
- **Caminar parejo:** las posiciones llevan curva `"l"`; con la curva normal el personaje arranca y frena en cada clave.
- **Se ve quién habla:** cámara casi de frente (unos 30° de lado) y la cabeza girada hacia ella; las hombreras de vanilla tapan media cara desde cualquier otro lado.
- **El momento grande del personaje chico va en plano medio, nunca en el abierto.** Atrás se deja la consecuencia desenfocada (sus tres amigos tirados mientras él dice «¡Ay, gracias!»).
- **Mantener lados entre planos:** quien estaba a la derecha sigue a la derecha, y nadie desaparece entre dos planos seguidos.
- **Barbas de vanilla con hoyo:** al exportar, algunas barbas humanas no traen la pieza de la mejilla y se ve el fondo a través de la cara. Mirar la cabeza ampliada antes de animar; se cierra con `exp/patillas.py`.
- **Acortar sin mover todo:** `SALTO` y `sale()` quitan un tramo de la toma en letreros y sonido sin tocar los demás tiempos.
- **Voces:** los personajes grabados juntos (`platica.py`), y cada frase cortada por palabra (`voces_v2.py`) para que no se cuele la sílaba de la vecina.

**Cómo hace reír Gorak's Guide (28-dic, seis videos vistos cuadro por cuadro: `9CjN4hxOA6o`, `9s6vLcMgDWU` Herbalism, `ICngbsdfkPA`, `U-5xU3Rn__E`, `FfKEulrqlmk`, `IHyhXS4_TF8`; se copia el mecanismo, nunca un chiste):**
- **Arathi (1-ene, `hUDjMXh1Ycg`, 3 min medidos):** ~107 cortes, mediana 2,0 s, pero la cara tiesa aguanta 5-8 s; lo ruidoso a −11/−15 dB contra −42/−45 en lo callado, y silencio total pegado al golpe; plan perfecto contra realidad, el puesto que nadie quiere, tragedia en cadena, villanos que solo voltean a verse. Sin una sola voz grabada: pasos, golpes y gritos del juego.
- **Una regla del juego que todos sufrieron, tomada al pie de la letra.** Una cosa ridículamente chica le gana a un gigante (el guerrero que no puede arrancar una flor). UN solo problema por video; todo lo demás son intentos.
- **Escalera de intentos:** la mano → a jalones → el cuerpo entero → una herramienta → de cara al piso. Luego pasa otro y lo hace sin esfuerzo y FELIZ (lo más comentado del video). El final deshace el principio: mismo lugar, misma toma, premio tachado.
- **El letrero del juego es el remate:** el mismo texto blanco sobre el objeto, siempre igual; si insiste rápido, se apilan cinco.
- **Cámara QUIETA** (nada de acercamientos lentos): se repite el MISMO encuadre en cada intento, el objeto abajo en un tercio y el personaje llenando el resto. Fondo limpio.
- **Ritmo del movimiento:** aguanta la pose 1-1.5 s (tiembla, voltea al cielo) → el cambio ocurre en 2-3 cuadros → se queda tirado y quieto 1 s más. Brazos y piernas exagerados, el cuerpo sale y entra de cuadro.
- **Reacción = cara tiesa** del otro, sin moverse, 1-2 s; el cuerpo chistoso asomándose despacio por abajo del cuadro.
- **Números:** 44-66 cortes en 85-107 s (mediana 1.2-1.7 s) con 3-4 planos largos de 5-9 s; sonido bajito casi siempre (−30 dB) y golpes a −9: el contraste es el chiste. Casi sin auras, líneas de manga ni destellos.

**Comedia SIN voces: lo que se le sumó al kit con «La escolta» (28-dic, `videos/novela_escolta/`; Edson prefiere sonidos y movimiento a diálogo):**
- **Ojos saltones** `ojos=dict(p=[x, y, z], r=)` del `comico` y claves `[t, tamaño, pupila, mira a los lados, mira arriba]`: 0 = cara pintada de vanilla, y de golpe 1.3-1.6 = susto. El chiste es que salgan y se metan en seco. Ajustarlos con `exp/cara.py` (frente y 3/4): si la pupila no se ve, van demasiado adentro de la cabeza (subir `x`).
- **Manos que llegan** `agarra=dict(R=…, L=…)` y `mR`/`mL`: empujar, jalar, cargar, pellizcar. Los modelos sin nombre de hueso de brazo (gnolls) ya se resuelven solos. Lo que va en la mano sin girar con ella: `lleva[].firme`.
- **`fx_miradas`** (ojos que brillan y parpadean en lo oscuro), **`fx_monedas`** (lluvia que hace montón), **`fx_lazo`** (cuerda que cuelga entre actores), **`cosa.estira`** (papel que se desenrolla, cosas que se aplastan).
- **Un sonido como metrónomo:** el *tac* del bastón cae exacto en cada paso (`TAC`, `cicla`) y los cortes van sobre él; callarlo es el susto.
- **Vistazo barato antes de la fila:** `exp/mira.py <toma.json> salida.jpg t…` (procesador, 10 s) y `exp/mide.py <toma.json> actor hueso t…` (dónde quedó una mano o una cabeza, para apuntar la cámara y el brazo sin adivinar).
- **Trampas que costaron rato:** arbustos y cercas del lado de la cámara tapan TODO: `despeja()` en `lugar_e.py` · tijeretazo a una viga = pedazos flotando: se quita la pieza unida completa · huecos entre hojas o tablas: `con_telon()`, una pared con textura detrás del último árbol · `KneelLoop` deja al personaje doblado: enderezarlo con SpineLow +30 y SpineUp +26 · el `Stand` de Hogger mueve la cabeza media yarda: congelarlo con `k` en los acercamientos.
- **Cuadro fantasma en el corte (28-dic, La escolta):** si el plano anterior termina caminando, su última clave cae DESPUÉS del corte adelantado (t−1/60) y el personaje sale doble un cuadro; `cortes.py` no lo ve. `Actor.plano` ya borra lo que sobra; en un kit propio, recortar las claves viejas con t ≥ corte. **Cámara tras el hombro:** comprobar en `exp/mira.py` que el héroe no tape a quien presenta (el lobo salió escondido). Fondo de emergencia del bosque = verde monte (`_MONTE`), nunca azul.

## 16. Kit de escenarios de Runa: cuartos de Elden Ring con luz horneada (Ajolote, 29-dic-2026)

**Para qué:** interiores y patios construidos (Mesa Redonda, alcoba, cuarto de D, salón, iglesia) que estén al nivel de los personajes recortados. Nació de «parece un videojuego de Nintendo 64». Módulo propio y opt-in: `nucleo/atlas3d/runa/`; ni `atlas.js` ni `capas_pro.js` cambian.

**La cadena (cada paso deja un archivo y se repite solo):**
1. `texturas_runa.py` materiales por código en `videos/_kit_atlas3d/runa/tex/` (sillar, sillar claro, losa, tabla, roble, barro, lino, lana, metal, talla), con relieve, cavidad y desgaste.
2. `escenas_runa.py <escena>` arma la geometría (`malla.py`: muros con sillares que salen de verdad, dovelas, torno, telas simuladas con peso, relieves tallados, libros, velas).
3. `hornear.py` (Blender, Cycles) calcula la luz por GRUPOS (`velas`, `chimenea`, `frio`, `cama`, `sol`, `cielo`) y la oclusión (`ao`); la toma sube y baja cada grupo con claves sin volver a hornear.
4. `escenario_runa.js` pinta: `mesa_redonda_er`, `iglesia_er`, `figura_er` (personaje con la luz del cuarto, contraluz, sombra y pies que pisan), `sangre_er`.

`E.modulos` = [los de la toma…, `/nucleo/atlas3d/runa/escenario_runa.js`, `/nucleo/atlas3d/capas_pro.js`], el pro siempre al final. Ejemplo completo: `videos/er_fia_atrocidades/atlas/tomas_v2.py` (convierte las tomas viejas sin tocar cámara, anclas ni rótulos).

| Opción | Dónde | Qué hace |
|---|---|---|
| `zonas` | `mesa_redonda_er` | qué cuartos se cargan: `alcoba`, `cuarto_d`, `salon` |
| `luz {velas, frio, chimenea, cama}` · `{sol, velas, cielo, frio}` | mesa · iglesia | fuerza de cada grupo |
| `ambiente` (.03 mesa, .015 iglesia) | los dos | relleno parejo: levanta lo negro sin tocar velas ni sol |
| `ao [contacto, ancha]` ([2, .5] mesa, [2.5, .5] iglesia) | los dos | oclusión horneada; `[0, 0]` la apaga |
| `claro`, `luzPropia`, `asiento [x, z, ancho, fondo]`, `pisa` | `figura_er` | exposición del recorte, sombra sobre la cama, pies apoyados |

**Oclusión (Edson, 29-dic: «métele SSAO para que se vean mejor las orillas»): dos capas.** El cuarto la lleva HORNEADA en dos tamaños (contacto 13 cm y ancha 75 cm; en la iglesia 24 y 90): no tiene ruido, halo ni parpadeo posible. Lo que se mueve (personajes, portón, sillas) usa la del módulo final: `ao .90, aoRadio .15`. `ambientacion.ao` va en 0 para no oscurecer dos veces.

**Trampas que costaron rato:**
- Rearmar una escena obliga a hornearla otra vez: las cartas de luz cambian de lugar y salen parches de otro color. Nunca rearmar mientras su horneado corre o espera en la fila.
- Dos superficies a menos de 2 cm con `bulto` se atraviesan y dejan hoyos negros (interior de vasijas, relieve del altar).
- Un perfil de torno con puntos muy juntos se enreda al suavizarse: franja negra. Los anillos finos van en la textura.
- El sol entra solo por el arco gracias a una tapa invisible; el foco del sol es ancho y se apaga poco a poco, o el patio queda más oscuro que el umbral.
- Desenfocar con `filter` del lienzo en cada trazo se come la memoria (24 GB): se dibuja una vez y se desenfoca el conjunto.

**Aire, desorden y cera (29-dic, tarde):** `haz` (en `iglesia_er` y `mesa_redonda_er`: rebanadas de luz con polvo; .28 iglesia, .10 cuarto frío; más lava el cuadro) · `papeles`, `tiestos`, `hojarasca`, `suelo_suelto` en `escenas_runa.py` (lo que nadie barrió) · `cera_er` (después de `rito_fi`: poros, escurridos, hollín y mecha con brasa solo en la punta) · `vacio_er` (mar de bruma que gira despacio bajo una casa vista desde arriba; en vez de fondo liso).

**Comandos:** `cuadros_v2.py <tomas>` = hoja con letreros para el revisor · `entrega_v2.py <tomas>` = 3D + letreros + comparación de cuadros y anclas contra la toma vieja · `parpadeo_v2.py <toma> [t0 t1]` = temblor de la nueva contra la vieja · `lote.py` (`al_dia`) vuelve a hornear solo los cuartos rearmados.

**Lo que solo vio el revisor aparte (mirarlo siempre):** almohadas y cojines con la esquina en el aire (se asientan por su borde más bajo, no por el centro) · el recorte de una prenda trae puños sueltos y sombra pintada: se limpian antes de acostarla · un cuerpo tapado se tapa ENTERO, una cabeza de bola se lee como pelota · la tela de abajo nunca asoma por la de encima (se hunde donde está tapada) · junta de piedra = una tira de mortero del ancho de la junta (una caja entera escondida hornea negro) · dos pisos que se encuentran llevan escalón de piedra.

**Lo que solo se vio en el mp4 completo (mirar SIEMPRE los cruces de puerta a 12-15 cuadros por segundo antes de entregar):** dos cuartos vecinos con el arco de la MISMA medida pelean cara contra cara y salen parches blancos (el del segundo cuarto va 8 cm más ancho por lado) · una hoja de puerta no gira más de 82° mientras la cámara cruza (se mete en la piedra) y se abre del todo cuando ya pasó, o su argolla se queda asomada en la orilla · cera: base marfil, no amarilla (con luz naranja se ve de barro), y escurridos sumados suave, nunca con `max` (deja raya negra).

**Tiempos medidos (RTX 4060):** hornear alcoba 200 s, iglesia 250 s, salón 150 s, cuarto de D 100-150 s; cuadro de prueba 5 s; toma final 0,43 s por cuadro más 30 s de carga (14 s de toma = 209 s).
