# Producción rápida y barata SIN perder calidad (secuencia YT + Kit Atlas) — desde el 3-dic-2026

Pedido del usuario (3-dic-2026): «documenta lo necesario para que los videos así salgan más rápido y baratos, sin perder
calidad». Aquí va SOLO lo que ahorra tiempo o dinero medido en un video real; nada de esto baja una regla de calidad.
Caso medido: `videos/wow_bandas_9dic/` (Crónicas de Warcraft, 29 min, 202 beats, 248 efectos, 37 rótulos, 15 tomas 3D).

## 0. CARRILES: qué corre a la vez (9-dic-2026, balance de `wow_oro_60`)

Pregunta del usuario (9-dic): «¿se puede paralelizar procesos para agilizar la creación sin perder calidad?». Sí, pero solo
lo que no pelea por el mismo recurso. **El límite duro es la RTX 4060 de 8 GB: UNA cosa de GPU a la vez** (Whisper de
`seleccionar`/`idioma_voz`/`chequeo`/`verificar`, voz local, render de tomas Atlas). `turno.py` ya pone en fila lo de Whisper.
En oro_60 lo que más tiempo se comió NO fue la falta de paralelo: fue el RETRABAJO (v1 rehecho entero, 3 datos corregidos el
día de salida, 67 de 186 clips vetados). Paralelizar no arregla eso; RGC §R61 20-25 sí.

**Los 5 carriles**

| Carril | Qué corre ahí | Regla |
|---|---|---|
| **GPU** | tomas Atlas (sesión vinculada), Whisper, voz local | una a la vez; nunca voz Chatterbox + render |
| **CPU / red** | `beats`, `busquedas`, `bajar -j 4`, `medios`, `texto_clips`, `fx --seco`, hojas, `_promesas.py`, `musica`/`sfx`/`ambiente`/`mezcla`, `video_paralelo --n 4` | en segundo plano con log, sin vigilar (§R56); `FAB_HILOS` si hay otro proceso pesado |
| **API** | voz ElevenLabs, SFX, Flow (miniatura) | no usa la GPU: puede ir mientras la GPU trabaja |
| **Hilo director (Claude)** | guion, efectos, MG nuevos, revisar hojas, `promesas.md`, publicación | nunca espera a la máquina: escribe lo siguiente mientras corre |
| **Usuario** | visto bueno por la tele/carrusel o el chat (toma de prueba, avances, MASTER); Rayo solo si él lo pide (§R67, 9-dic) | se le manda en tandas y se sigue trabajando mientras contesta |

**Orden por fases (lo que va en paralelo dentro de cada una)**

1. **Investigación → guion** (hilo, Opus). Aquí no se paraleliza nada: el guion manda sobre todo lo demás. Sale con la tabla
   de nombres es-MX, la **unidad de cada cifra** y el «Lo suelta / Pescado en» de cada objeto (§R61-20/21). Lo que se
   ahorra aquí se paga triple después.
2. **Voz (API) ∥ diseño del gancho.** Mientras ElevenLabs genera, la sesión de tomas diseña la toma del GANCHO (la mejor
   pieza: pelea de farmeo, §R57). No depende de los segundos exactos; se ajusta tras `tiempo`. Luego `seleccionar` →
   `idioma_voz` → `tiempo` (GPU, en fila).
3. **Tras `tiempo`, tres carriles a la vez:**
   - **GPU:** render de la toma del gancho → se **mide el ritmo** (segundos de Atlas por hora, dirigir + chequeo + render)
     → con eso se fija la lista de tomas que caben antes de la fecha (≤ 30 %, cargadas al inicio, §R64) → el resto de franjas
     se diseña en 2D DESDE YA, no el día de salida (§R61-24).
   - **CPU/red:** `beats` → `busquedas` (primero tramos FIJOS comprobados con yt-dlp, cada beat con la ZONA de su frase,
     §R61-22) → `bajar -j 4` → `medios` → `texto_clips`.
   - **Hilo:** `efectos.py` base + los ≥ 3 MG nuevos (con las cifras exactas de la voz) + `promesas.md` (sale del guion:
     copiar `videos/wow_bandas_9dic/_promesas.py` y `--md`).
   - **Usuario:** visto bueno de la toma de prueba por la tele o el chat (§R54; Rayo solo si él lo pide, §R67).
4. **Revisión de clips por ZONA ∥ siguientes tomas Atlas.** El hilo mira las hojas de `medios` (o UN subagente Opus si son
   > 10 hojas) mientras la GPU renderiza; lo vetado se re-baja de inmediato (`bajar … --rehacer -j 4`).
5. **Efectos completos ∥ audio ∥ Atlas.** Hilo (o 1 subagente/sesión para una parte) escribe efectos; CPU corre `fx --seco`,
   `FAB_FX_FINAL=1 fx hoja`, `_promesas.py` (hojas), `musica`/`sfx`/`ambiente`/`mezcla`; la GPU sigue con las tomas.
6. **MASTER.** Con TODAS las tomas listas: `chequeo` (0 ⛔) → `fx --sin-montaje` → `mezcla` (sin ella `final` cae: falta `audio/final.wav`; 9-dic, `mario64_eliminado`) → `video_paralelo --n 4` → `final` →
   `verificar` (+ `citas_audio.mp3` si la voz manda escuchar). **Mientras renderiza:** `youtube.json`, capítulos, miniatura
   en Flow, comentario fijado; y nadie abre el MASTER en VLC hasta que `final` termine (§R61-25).
7. **Subir + programar + monetizar** (§R43, §R07): `yt subir` ya no sube sin promesas (`candados_entrega.py`).

**Lo que NO se paraleliza (medido)**
- Dos cosas de GPU a la vez, ni voz Chatterbox con render.
- Más de 1-2 sesiones vinculadas o enjambres de subagentes: el consumo diario subió ×4,5 (4-dic, §R52).
- Sonnet para «ir más rápido»: hundió la investigación y las tomas de oro_60 v1 (§R56). Todo en Opus.
- Nada que dependa de un dato sin comprobar: un clip o una toma hechos sobre una frase que luego cambia = retrabajo
  (36 de plata, Azshara, Sables de hielo en oro_60).

**Dos videos a la vez (9-dic, RGC §R65):** cada sesión lanza lo pesado dentro de `turno.py --yo <video>` (el hook
`hook_candado_turno.py` bloquea lo que vaya fuera); la fila los turna por orden de llegada y la otra sesión trabaja
mientras tanto los carriles API e hilo. Ejemplo Yermo + Tamriel con la voz hecha en ambos: el primero que pide
`seleccionar` va; el segundo escribe efectos base, `_clips.py`/búsquedas y promesas hasta que le toca.

## 1. Dónde se va el tiempo (medido)

| Paso | Tiempo | Quién trabaja | Nota |
|---|---|---|---|
| `texto_clips` (OCR de los 202 clips) | 7 min | CPU | solo hace falta tras bajar/rehacer clips |
| `fx --seco` | ~4 min | CPU | importar `efectos.py` ya tarda ~60 s (marcos oro del kit) |
| `apoyos` (tarjetas + hoja normal) | ~7 min | CPU + Chromium | la hoja normal es la mayor parte (ver §3) |
| `FAB_FX_FINAL=1 fx hoja` | ~4 min | CPU | la que exige la regla de oro (8) |
| `_promesas.py` (192 frases, 16 hojas) | ~4 min | CPU | |
| `fab.py <v> chequeo` | 10 min | CPU + Whisper | 9 de esos 10 min = `idioma_voz.py` otra vez, porque `voz/final` cambió (§3) |
| `fx --sin-montaje` (solo `audio/fx.wav`) | 70 s | CPU | lo único que el MASTER necesita de `fx` |
| `fx` con Montaje del panel | ~40-45 min | CPU, UN proceso | **no es el MASTER**: es la vista previa del panel (§2) |
| `ambiente` + `mezcla` | 0,5 + 3,8 min | CPU | |
| `video --tramo a-b` de 3-4 s | 6-22 s | CPU | para comprobar un arreglo (§3) |
| `video` (`secuencia.video`) | ~55 min | CPU, UN proceso | 52 000 cuadros en un solo Python (§2) |
| `final` + `verificar` | 3,6 + 4,4 min | CPU + Whisper | `final` = mux + pantalla final (+20,6 s); `verificar` = Whisper de toda la mezcla (CER) y hoja; los dos pasan por `turno.py` y esperan si otra sesión usa Whisper |
| tomas 3D del kit (cada una) | ~10-15 min | GPU | lo único que de verdad usa la RTX 4060 |

Lo que MÁS costó en el día no fue la máquina: fue el **retrabajo** tras `revisar-antes-de-render` (40 hallazgos → 2 tomas 3D
re-renderizadas, 6 ventanas de clip real nuevas, 17 beats re-bajados, sonidos cambiados). §4 dice cómo evitarlo.

## 2. Render: la CPU estaba casi ociosa

- **`fx` = audio de efectos + Montaje del panel.** `secuencia_fx.audio()` (unos segundos) arma `audio/fx.wav`, que es lo
  único que necesita el MASTER. Lo demás (~40 min) pinta los 76 tramos del Montaje del panel a 960 px, uno tras otro. Con
  la regla «directo al MASTER» (5-nov), primero `fab.py <v> fx --sin-montaje` y el Montaje (`python -m secuencia_fx
  montaje` desde la carpeta del video, o `fab.py <v> fx` de nuevo) DESPUÉS del MASTER, mientras corre la revisión y la
  subida. La regla del 19-oct (el Montaje siempre enseña los MG) se sigue cumpliendo, solo que no bloquea el render.
- **MODO TURBO (30-dic, Edson: «que aproveche todo el poder»):** interruptor «🚀 Modo turbo» en ⚡ Máquina = `fab.py potencia on|off`.
  (1) energía al máximo y los programas de acompañamiento detrás de la fábrica; (2) cada toma del Atlas de ≥ 240 cuadros se reparte entre
  hasta 4 navegadores (`nucleo/atlas3d/turbo.py`; medido: 20 s de `novela_vancleef/cien` en 132 s contra 177 s, imagen igual, PSNR 45,6);
  si una unión no coincide la rehace al modo de siempre; `"sinTurbo": true` o `FAB_TURBO=0` lo apagan por toma; (3) el video por tramos
  sube de 4 a 7 a la vez si hay memoria (aún SIN medir con un MASTER). Lo que no usa GPU va aparte en `carril_cpu.py`.
  (4) **el render va primero:** lo que una sesión lanza por fuera de `turno.py` y gasta procesador baja solo de prioridad (`nucleo/cede_paso.py`,
  lo mueve el panel en cada vuelta): con el procesador al 100 % por scripts sueltos, el render de `ropero` bajó de 2,6 a ~1,1 cuadros por segundo.
  El panel relee solo los videos que se mueven (`nucleo/estado_ligero.py`: 19 % → 3 % del procesador). Vigilante diario: `docs/vigilante_rendimiento.md`.
  Si el turbo dice «la unión en el cuadro N no coincide»: `videos/_kit_atlas3d/turbo_prueba/memoria.py <toma.json> N 3 desde0` (en `carril_cpu.py`,
  sin tarjeta) lista la pieza que se acuerda del cuadro anterior. `ropero` (30-dic): la mirada se calculaba en el primer cuadro dibujado → cada
  navegador nace en el cuadro 0.
- **`video` en paralelo: `python nucleo/video_paralelo.py <v> --n 4`** (dentro de `turno.py --yo <v>`). Parte el video en
  12 tramos (3 por proceso; `--tramos N` o `--cortes 0,40,435,…` a mano) y los pasa en cola por 4 procesos a la vez, así
  los pesados (intro, Overgear, tomas 3D) no frenan a los demás. Es REANUDABLE: si se corta, se vuelve a correr y solo
  rehace los tramos incompletos. Cada tramo es un `fab.py <v> video --tramo a-b` (cortes en segundos enteros = cuadros
  contiguos, mismo x264 crf 18) y los une con `concat -c copy` en
  `salida/video_sin_audio.mp4`. Mismos píxeles que el render de un proceso. Luego `ambiente` (si no se hizo) → `mezcla` →
  `final` → `verificar` como siempre. Con < 4 GB libres por tramo, `--n 2`. Panel (9-dic): la tarjeta «Render en vivo»
  enseña el video ENTERO con los 12 tramos y la hora de término de toda la cola (`docs/panel.md` § «Render en PARALELO»);
  antes enseñaba un solo tramo de 2:14 porque los 4 procesos se pisaban el archivo de avance. Tiempo medido: ver §6. La cola automática (12 tramos en 4 procesos) ya corrió de punta a punta sola el 4-dic (wow_bandas_9dic, 29:29): 32,9 min, tramos de 6-17 min (el de 444-592 s, con Overgear, el más lento), unión y `LISTO` sin tocar nada.
- **Pocos hilos por tramo o no gana nada (medido 3-dic).** La 1.ª prueba con 4 tramos SIN límite de hilos iba a 2-4
  cuadros/s por tramo (≈ 9 en total, PEOR que un solo proceso) con el 39 % del CPU en el núcleo del sistema: cada tramo
  abría OpenCV, numba y x264 con los 16 hilos. `video_paralelo.py` ahora pone `FAB_HILOS=1` (OpenCV/numba/BLAS) y
  `FAB_X264_HILOS` = núcleos/n − 1, que `secuencia.video` respeta (igual que `render.py`, «1 hilo por proceso»): 9-12
  cuadros/s por tramo y el núcleo del sistema al 22 %.
- **Los tramos NO cuestan lo mismo: corta por peso, no por duración.** En wow_bandas_9dic, a los 18 min tres tramos iban
  al 51-55 % y el de 435-870 s al 28 %: ahí está el bloque de Overgear (fondo en bucle + tarjetas con croma, que se
  recortan cuadro a cuadro) y las tomas K4/K5. Se mató ese tramo y se relanzó en 3 piezas. Para el próximo: más tramos
  (`--n 6`) o tramos más cortos alrededor de Overgear y del intro. El intro (0-52 s, toma K1 + muchos MG) también es lento.
- **El render en tramos solo gana si la CPU está libre.** `turno.py` coordina la GPU, no la CPU: el 3-dic, a la vez que
  los 4 tramos, otra sesión corría `texto_clips.py cod_villanos_zombies -j 4` (4 procesos OCR de ~2,3 núcleos cada uno)
  y un `bajar -j 4`. Con eso los tramos iban a 0,06-0,18× tiempo real cada uno. Antes de lanzar `video_paralelo.py` mira
  `Get-Process python` (CPU) y, si hay OCR/bajadas de otra sesión, espera o usa `--n 2`.
- **`turno.py` da el turno por ORDEN DE LLEGADA (3-dic).** Antes ganaba el primero que viera la GPU libre, y lo propio
  (`--yo`) no contaba como ocupado. Por eso Radio Yermo, con su `idioma_voz` corriendo desde hacía 75 min, se coló delante
  de Expediente 141, que esperaba desde una hora antes. Ahora cada turno espera también a todo turno vivo que llegó antes
  (`inicio` en `nucleo/datos/maquina/cola/`) y sigue «esperando». Una cadena (`video_paralelo` → `final` → `verificar`)
  no pierde el lugar entre comandos. Un turno lanzado dentro de un trabajo que ya tiene la GPU (python de render u otro
  `turno.py` entre sus padres) no hace cola, para no trabarse esperando a los de detrás. Probado aislado con turnos falsos.
  Lo urgente se lanza TEMPRANO: nadie se puede colar.
- **`montaje.py` propios de un video (demos del Kit Atlas, campaña DC…) en paralelo: `nucleo/pinta_paralelo.py` (4-dic).**
  Esos scripts dibujan con `for i in range(n): componer(i / FPS, …)` en UN proceso (≈ 8 % de CPU, 30+ min) y x264
  espera. Cambio en el montaje: la función de cuadro y la de estado a nivel de módulo, y `video()` llama a
  `PP.pintar(n, _cuadro, destino, fps=FPS, preparar=_estado, x264=[…los mismos…])` (ejemplo completo en el docstring).
  Por omisión `modo="tramos"`: tramos seguidos (3 por proceso, ≥ 10 s) en cola, cada hijo con su x264 y unión
  `concat -c copy` (como `video_paralelo.py`); `FAB_HILOS=1` en los hijos. Comprobado en una copia del montaje de
  `_demo_atlas_poniente` (8-38 s): los cuadros crudos de 4 procesos son IDÉNTICOS a los de 1 (md5 de los 900);
  30 s en 1,4 min contra 2,2 min (10,4 contra 6,8 cuadros/s = 1,5×, con el arranque de los hijos dentro; cada hijo va
  a ~3,3 cuadros/s con 1 hilo y el de un proceso usaba OpenCV con todos), MP4 con el mismo crf 17 y PSNR 48,5 dB contra
  el de un proceso (no son los mismos bytes: cada tramo es otro x264). En un video entero (12 tramos, sin arranque que
  pese) debería acercarse a 2×; 6 u 8 procesos aún no se midieron. El modo `"cuadros"` (UN solo ffmpeg, tandas de 8
  cuadros con `Pool.imap`) da un MP4 idéntico bit a bit, pero en ese montaje NO escaló (1 → 6,6 cuadros/s; 4 → 8,6; 6 → 8,4; 8 → 7,9): cada hijo lee las tomas y clips
  de corrido y tiene que decodificar también los cuadros de las tandas de los demás (899 `VideoCapture.read` de 26 ms
  para 88 cuadros propios). Úsalo solo si `componer` no lee videos. Antes de usarlo en un montaje nuevo, compara 10-30 s
  con `PP.comparar(…)` (md5 de todos los cuadros crudos, 1 contra N): lo que dependa del cuadro anterior (acumuladores,
  `random` sin semilla) se rompe y tiene que calcularse desde `i`. `FAB_PINTA_PROCESOS=1` vuelve al bucle de siempre.
- La GPU solo sirve para el Kit Atlas (three.js) y Whisper; NVENC está descartado (límite de sesiones, ver
  `flujo_produccion.md` § «Velocidad del render»).

## 3. Trampas que costaron un reintento (cada una ya tiene arreglo)

- **Consola cp1252:** todo script que imprima «», ✓, ★ o acentos fuera de `fab.py` revienta con UnicodeEncodeError
  (`atlas/tomas.py`, `texto_clips.py`, `_ventanas_clips.py`, `rev_antes`). Siempre `PYTHONIOENCODING=utf-8 python …`
  (`fab.py` ya lo pone a sus hijos). Arreglo de raíz pendiente de su OK: variable de usuario `PYTHONUTF8=1`.
- **`tar(…, "<slug de pegatina>", …)` sin ícono de Wowhead salía con un cuadro NEGRO** (la tarjeta se arma con
  `set_content` y no carga `file://`). Arreglado el 3-dic en `nucleo/apoyos.py` (`_icono` incrusta el PNG en base64) y en
  `wow_bandas_9dic/efectos.py` (`tar` pasa la ruta del PNG). Copia ese `tar` en los `efectos.py` nuevos.
- **`fx hoja` falla si falta una tarjeta** («falta la imagen apoyos\tarjeta_….png»): corre antes `fab.py <v> apoyos`.
  Para generar SOLO las tarjetas sin rehacer la hoja normal (~7 min), desde la carpeta del video:
  `python -c "import sys,os;sys.path[:0]=[os.getcwd(),'../../nucleo'];import efectos,apoyos;[print(d) for d,_ in apoyos.generar(list(efectos.APOYOS),False)]"`
  (el orden de `sys.path` importa: si `nucleo` va primero, importa `nucleo/efectos.py` y no hay `APOYOS`).
- **`fx hoja` normal y FINAL escriben los mismos `previews/fx_NN.jpg`.** La que pide la regla es la FINAL: no gastes
  la normal antes. Si la normal dio más hojas, las sobrantes (fx_13…) quedan viejas: ignóralas.
- **Caída de internet a mitad de `_ventanas_clips.py`:** yt-dlp falla con «Failed to resolve www.youtube.com» y el log
  calla (búfer). Mira la hora de `medios/scene-NNN.mp4` y relanza SOLO los beats que no se rehicieron.
- **`chequeo` re-pasa Whisper por TODA la voz (≈ 9 min) si `voz/final` es más nuevo que `voz/idioma.json`.** Si tocas
  la voz (p. ej. silenciar un tramo de `voces_1`), corre `python nucleo/idioma_voz.py <v>` en segundo plano en ese
  momento, no justo antes del render.
- **`turno.py` lanzado desde la herramienta Bash se saltaba la fila de llegada (4-dic, ARREGLADO en `f54d3a2`).**
  Imprimía «turno dentro de un trabajo que ya tiene la GPU: no hago cola por orden de llegada»: `heredado()` tomaba por
  un python la línea de `bash.exe` que lo lanzó (contiene «python … turno.py»). Ahora solo cuentan los padres cuyo
  EJECUTABLE es python; comprobado: desde Bash → no heredado (hace fila), dentro de un python con turno.py → heredado.
  Si vuelves a ver ese mensaje lanzando un turno suelto, es este fallo otra vez.
- **`--yo <v>` no cuenta como ocupado NADA con ese nombre**, tampoco el `montaje.py` de ese video que esté corriendo otra
  sesión. Para una prueba sobre un video ajeno usa una etiqueta propia (`--yo prueba_<algo>`): así espera al render real.
- **Esperas:** `sleep` largo está bloqueado; usa Bash en segundo plano con `until …; do sleep 20; done` o `turno.py`.

- **Comprobar un arreglo = `fab.py <v> video --tramo a-b` de 2-4 s (6-22 s cada uno; se pueden lanzar 5 a la vez con `&`
  y `wait`) y sacar un cuadro con ffmpeg.** No rehagas la hoja entera (4-7 min) por 3 cambios. Borra luego `salida/tramo_*.mp4`.
- **Revisión de hojas FINAL y de promesas: dos subagentes a la vez** (9-12 min) mientras corren `fx --sin-montaje`,
  `ambiente` y `mezcla`. Al hilo solo vuelven los defectos (3 graves y 2 dudosas en wow_bandas_9dic).

## 4. Orden que evita el retrabajo (lo que más tiempo ahorra)

1. **Cámaras de las tomas 3D: calcula el borde visible ANTES de renderizar.** Posición = objetivo + dist·(cos incl·sin giro,
   sin incl, cos incl·cos giro), fov 35, MAPA = 100, D = 100·alto/ancho de la textura: con eso se sabe si el encuadre se
   sale del mapa (K6c salió con 14 % de negro y hubo que re-renderizarla). Re-render de una toma = 10-15 min de GPU.
2. **Identidad y color de cada entidad del 3D contra la wiki ANTES de modelar** (Axtroz es ROJO: K9 se re-renderizó).
3. **Ventanas de clip real (U13) en el diseño de la toma, no después de la revisión.** Buscar los clips de cada jefe o
   suceso por bando (Horda, Alianza, banda) en una sola pasada con su recorte (`C_* = (x0, y0, w)`) que quite la interfaz
   y la barra del streamer; mirar 5 cuadros por beat en UNA hoja (ver `previews/atlas_rev/mm3/ony_*.jpg`).
4. **Comentarios ≤ 25 s (§R50) se miden en el GUION, antes de `voz`.** Después, acortar uno obliga a re-cortar todos los
   beats que vienen detrás (gracias2: 25 beats) y se queda como excepción.
5. **Tarjeta pergamino (`tarjc`, kit de 4 estilos) ≥ 3,3 s en pantalla:** escribe el título de 0,9 a 1,7 s y el subtítulo
   hasta 2,6 s y se quema a dur − 0,7: con 1,75 s salió en blanco (Illidan). Si el hueco es corto, que entre ANTES (en la
   palabra anterior), no que dure menos.
6. **Antes de subir un MG a la franja de arriba, mira los `ROTULOS` de esos segundos** (los títulos grandes van en y=.12):
   el panel de fases de Onyxia subido a y=.19 tapó dos títulos; se bajaron a y=.78.
7. **Sonidos del juego originales en vez de SFX de ElevenLabs** (mejor y gratis, §R16/§R17): los archivos de WoW Classic
   están en `https://wow.zamimg.com/sound-ids/classic/enus/<n>/<id>/<nombre>.ogg` (curl directo; `wowhead.com` da 403 a
   curl: la lista de sonidos de un PNJ/hechizo se saca con `fetch` desde una pestaña de Chrome en wowhead). Guardar en
   `nucleo/datos/sfx_juego/wow/<tema>/` con `_fuentes.json` y mezclar con ffmpeg (amix + loudnorm); `sfx_eleven` no pisa
   un `sfx/<nombre>.mp3` que ya existe, así que el prompt de `SFX` queda solo de respaldo.

## 4b. Cambiar voces o meter escenas DESPUÉS del MASTER (3-dic, wow_bandas_9dic: Applio → Oliver + el Humano tras el Telón)

Cadena que funcionó, sin rehacer el video desde cero: `voz --solo` de las frases nuevas → `seleccionar` → `idioma_voz`
completo en segundo plano → `tiempo` → `reajustar` → `atlas/tomas.py` → recorrer tiempos absolutos → beats nuevos → música
→ `fx --sin-montaje` → ambiente → mezcla → chequeo → hoja FINAL → re-render solo de lo que cambió.

- **Whisper en CPU si la GPU tiene cola.** `turno.py` esperaba a otras tres sesiones (idioma_voz, informe, reescalado) más
  de una hora; `FAB_WHISPER_CPU=1 python fab.py <v> seleccionar` fuera de turno tardó 15-20 min y no estorba a nadie.
- **`idioma_voz` COMPLETO justo después de `seleccionar`, en segundo plano, no `--solo`.** `--solo k1,k2…` deja en
  `voz/idioma.json` SOLO esas claves, y `chequeo` vuelve a pasar Whisper por las 195 frases si `voz/final` es más nuevo
  (lo hace él mismo, en la GPU y sin turno). Se perdió una espera en cola por un `--solo` que luego sobraba.
- **Qué tomas 3D re-renderizar:** tras `atlas/tomas.py`, compara cada `atlas/tomas/*.json` con el viejo SIN las semillas;
  solo cambian las tomas cuyos tiempos locales se movieron (3 de 12: K6b, K6c, K8). Las demás se restauran del respaldo.
  Re-render = 10-15 min de GPU cada una, así que esto ahorró ~1,5 h.
- **Tiempos absolutos (ventanas de clip, `tarjc(t,…)`, capítulos): mapearlos por PALABRAS**, igual que `reajustar`: cada
  tiempo se ancla a la palabra que tenía delante en el timeline viejo (frase igual = exacto; si no, proporcional). Plantilla:
  `videos/wow_bandas_9dic/_recorrer_3dic.py` (ensayo y `--aplicar`; control contra `_lista.json` de las tomas). Respaldar
  antes `timeline.json`, `beats.json`, `atlas/tomas/` y `ventanas*.json` en `_antes_<cambio>/`.
- **Escena nueva en medio:** `reajustar` estira sobre ella el beat de al lado. Se parte con un script que corta ese beat en
  la primera palabra de la escena y mete beats con ids nuevos (scene-301…) anclados a palabras. Plantilla:
  `videos/wow_bandas_9dic/_beats_oliver.py` (se puede repetir: parte de la copia sin partir).
- **Clips de personaje gratis y reales: el video «All <raza> Emotes» en 4K** + recorte que quite el rótulo del autor y la
  interfaz (`crop`) + `delogo` para los íconos sueltos. Si al beat le falta material, alarga la última pieza con el reposo
  que sigue al emote (el personaje respira) en vez de congelar; mira que el original no mueva la cámara al final.
- **Hojas de cuadros de un 4K AV1: ffmpeg `fps=2,crop=…,scale=240:135`** (2 min para 100 s); OpenCV saltando cuadro a
  cuadro en AV1 4K se quedó colgado.
- **Música tras cambiar el timeline:** `musica_wow.py` → `fab.py <v> musica` → `musica_wow.py aparta` (UNA vez) = 2-3 min.
- **Palabras en inglés citadas (un comentario, un meme): DENTRO de la oración, nunca tras «:».** «…en dos palabras: ia slop.» hizo que Oliver (ElevenLabs) cortara y dijera «IA slop» como oración aparte en inglés (p(es) 0,00 → `chequeo` bloquea); con coma, igual. «…resumió este canal como IA slop.» pasó en las 3 tomas (p(es) 0,98). Antes de `seleccionar`, prueba las tomas candidatas oración por oración (lógica de `idioma_voz.py` sobre `voz/cands/*.wav`, en CPU, ~1 min).
- **Una frase regenerada no mueve el video si cabe en la holgura de su escena:** cada escena dura compases enteros; mira `t1 − t0 − mínimo` antes de regenerar (burla1: +0,31 s / −2,2 s). Más corta = solo se re-anclan los beats de esa escena (4 cortes a mano); más larga que la holgura = todo lo de después se corre un compás (2,5 s).
- **`idioma_voz --solo` + unir:** con una sola frase cambiada, `--solo <clave>` (en CPU, 1 min) y unir su resultado al `idioma.json` completo de antes; así `chequeo` no repite Whisper sobre las 195 frases.

### 4c. Arreglos visuales tras `revisar-master` SIN re-renderizar todo (4-dic, wow_bandas_9dic)
`fab.py <v> video --rehacer` solo existe en el motor viejo (render.py con `segmentos/`): en SECUENCIA, ocho arreglos chicos
(árboles de una toma 3D, 2 tooltips, una marca de agua, 4 rótulos/tarjetas) costaban los 29 min enteros (33 min con
`video_paralelo`). Ahora:
```
python nucleo/rehacer_tramos.py <v> 44.4-46 107.8-123 462.8-520.6 … --seco     # qué rangos (estirados a keyframes) y cuántos s
python nucleo/atlas3d/turno.py --yo <v> "python nucleo/rehacer_tramos.py <v> 44.4-46 107.8-123 … --n 4"
python fab.py <v> final        # toma salida/video_sin_audio.mp4 + audio/final.wav y vuelve a anexar la pantalla final
```
Parte de la pista de video que ya existe (`video_sin_audio.mp4`, o la del MASTER si `final` la borró), estira cada rango a
sus keyframes (IDR; x264 con GOP cerrado), dibuja SOLO esos rangos con `video --tramo` (cuadro exacto) y vuelve a unir
viejo/nuevo con `segment`/`concat -c copy`: lo de fuera queda bit a bit igual. Aquí: 8 rangos = 176 s de 1769 s.
- **Rangos = lo que cambia EN PANTALLA**, con el `de`/`a` resuelto de cada elemento (anclas por palabra de `timeline.json`).
  Un elemento que antes duraba más también cuenta: re-renderiza desde el inicio viejo hasta el fin viejo y el nuevo.
- **Si cambias la DURACIÓN de un elemento con zoom/paneo (mapa, `pant` con `zoom=`), el rango empieza donde EMPIEZA ese
  elemento**, no donde está el cambio: su movimiento se reparte en toda la duración y cada cuadro sale distinto. Con el
  `mapa` del intro estirado 0,3 s, el borde en 43,67 s saltaba (PSNR viejo[k-1]→nuevo[k] = 31 contra 45 de un paso normal).
- **Comprobar los bordes antes de `final`** (2 min): PSNR de viejo[k-1]→viejo[k] contra viejo[k-1]→nuevo[k] en cada borde
  (`ffmpeg -ss … -i video_sin_audio.mp4 -ss … -i MASTER … psnr`; ojo, `-ss t` da el primer cuadro con pts ≥ t y el MASTER
  lleva +0,021 s de `start_time` en el video). Parecidos = sin salto.
- **`verificar` con la GPU llena → `FAB_WHISPER_CPU=1 python fab.py <v> verificar`** (4-dic: dos Whisper large-v3 en 8 GB
  lo tumbaron tras 1,5 h con 0xC0000409; en CPU, sin cola de voz, tardó ~1 h 15 min para 29 min de voz y no estorba a nadie).
  Si el MASTER solo cambió en video y el audio a MENOS fondo, la subida puede ir en paralelo con `verificar`.
- **Audio aparte:** curva de música (`MEZCLA = dict(musica_curva=[(s, dB), …])` en guion.py) y PISTAS con `a=`/`sale=`
  solo piden `fx --sin-montaje` (2 min) + `mezcla` (4 min); no tocan el video.
- **Toma 3D: parchar SOLO su JSON** (`atlas/tomas/<K>.json`) además de `atlas/tomas.py`; correr `tomas.py` reescribe todas
  las tomas. Re-render de una toma de 15 s: 50 s de GPU.
- **turno.py lanzado desde el Bash de Claude se salta la fila** («turno dentro de un trabajo que ya tiene la GPU»): la línea
  de `bash -c "… python nucleo/atlas3d/turno.py …"` cuenta como padre python. Lánzalo desde un `.sh`
  (`bash videos/<v>/_turno_x.sh`) para que espere su turno por orden de llegada.
- **Miniatura que repite el título:** edición en Flow con la miniatura como ingrediente («Change ONLY the two texts…»), 1 envío,
  2 opciones, ~1 min. El logo real se pega con PIL. Receta en `videos/wow_bandas_9dic/prompt_miniatura.md` § v2.

## 5. Lo que NO se recorta (aunque tarde)

Las revisiones de las reglas de oro se quedan: hoja FINAL de efectos, promesas visuales, `revisar-antes-de-render` y
`revisar-master` (Whisper de las citas sobre la mezcla FINAL). Lo que se gana es que corran en PARALELO al render o en
subagentes, no que se salten.

## 6. Medidas por video (añadir una línea por video)

| Fecha | Video | Duración | Efectos | `fx` (solo audio) | `video` | `final`+`verificar` | Notas |
|---|---|---|---|---|---|---|---|
| 3-dic-2026 | wow_bandas_9dic | 29 min | 248 | 70 s | 39 min (4 a la vez, 9 piezas a mano) | 8 min (+3 min de espera en `turno.py` por Whisper de otra sesión) | 1.er intento sin límite de hilos: 26 min perdidos a ~9 cuadros/s; con `FAB_HILOS`: 4 tramos sanos 33 min, Overgear (435-580 s) partido en 4 piezas; otra sesión con OCR -j 4 y un render 3D a la vez |
| 4-dic-2026 | wow_bandas_9dic (arreglos tras revisar-master) | 29 min | 9 arreglos | 2 min + mezcla 4 min | **198 s redibujados en ~9 min** con `rehacer_tramos.py` (8 rangos a 4 a la vez = 5,9 min + 1 rango de 22 s = 2,1 min) en vez de 33 min | `final` 4 min; `verificar` > 1,5 h por compartir la GPU con otro Whisper large-v3 (subida lanzada en paralelo) | 1.er empalme falló por el corte 17 ms tarde (arreglado); borde del mapa del intro rehecho desde su arranque |
| 9-dic-2026 | wow_oro_60 v2 | 26:47 | 283 | — | `video_paralelo --n 4` (cadena en segundo plano) | `final` falló 1 vez por VLC (arreglado) | rehecho entero en ~13 h (guion 8-dic 23:10 → subido 9-dic 11:23); Atlas planeado ≥ 50 %, salió 9 % (3 tomas); director + 1 sesión de tomas con avisos por archivo |

## 4-dic-2026 · RGC §R54
- ~~Subagentes con `model` según la tarea (Sonnet para clips, hojas mecánicas, registro y Studio; Haiku para lo trivial; Opus para guion, 3D, código e identidad).~~ **Sustituido el 8-dic (§R56): TODO subagente en Opus, Sonnet prohibido.**
- Kit Atlas: una toma 3D de prueba aprobada antes de hacer las demás.
- `plan_frases` → `asignar_clips` → `bajar -j 4` en segundo plano en cuanto sale `tiempo`; el hilo escribe efectos mientras tanto.
- Conectores de investigación (vidIQ, Nexlev, Gmail, Drive, Calendar) apagados en las sesiones de producción.
