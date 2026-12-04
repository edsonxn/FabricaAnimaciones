# Producción rápida y barata SIN perder calidad (secuencia YT + Kit Atlas) — desde el 3-dic-2026

Pedido del usuario (3-dic-2026): «documenta lo necesario para que los videos así salgan más rápido y baratos, sin perder
calidad». Aquí va SOLO lo que ahorra tiempo o dinero medido en un video real; nada de esto baja una regla de calidad.
Caso medido: `videos/wow_bandas_9dic/` (Crónicas de Warcraft, 29 min, 202 beats, 248 efectos, 37 rótulos, 15 tomas 3D).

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
| `final` + `verificar` | ~8-10 min | CPU | |
| tomas 3D del kit (cada una) | ~10-15 min | GPU | lo único que de verdad usa la RTX 4060 |

Lo que MÁS costó en el día no fue la máquina: fue el **retrabajo** tras `revisar-antes-de-render` (40 hallazgos → 2 tomas 3D
re-renderizadas, 6 ventanas de clip real nuevas, 17 beats re-bajados, sonidos cambiados). §4 dice cómo evitarlo.

## 2. Render: la CPU estaba casi ociosa

- **`fx` = audio de efectos + Montaje del panel.** `secuencia_fx.audio()` (unos segundos) arma `audio/fx.wav`, que es lo
  único que necesita el MASTER. Lo demás (~40 min) pinta los 76 tramos del Montaje del panel a 960 px, uno tras otro. Con
  la regla «directo al MASTER» (5-nov), primero `fab.py <v> fx --sin-montaje` y el Montaje (`python -m secuencia_fx
  montaje` desde la carpeta del video, o `fab.py <v> fx` de nuevo) DESPUÉS del MASTER, mientras corre la revisión y la
  subida. La regla del 19-oct (el Montaje siempre enseña los MG) se sigue cumpliendo, solo que no bloquea el render.
- **`video` en paralelo: `python nucleo/video_paralelo.py <v> --n 4`** (dentro de `turno.py --yo <v>`). Parte el video en
  12 tramos (3 por proceso; `--tramos N` o `--cortes 0,40,435,…` a mano) y los pasa en cola por 4 procesos a la vez, así
  los pesados (intro, Overgear, tomas 3D) no frenan a los demás. Es REANUDABLE: si se corta, se vuelve a correr y solo
  rehace los tramos incompletos. Cada tramo es un `fab.py <v> video --tramo a-b` (cortes en segundos enteros = cuadros
  contiguos, mismo x264 crf 18) y los une con `concat -c copy` en
  `salida/video_sin_audio.mp4`. Mismos píxeles que el render de un proceso. Luego `ambiente` (si no se hizo) → `mezcla` →
  `final` → `verificar` como siempre. Con < 4 GB libres por tramo, `--n 2`. Tiempo medido: ver §6.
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

## 5. Lo que NO se recorta (aunque tarde)

Las revisiones de las reglas de oro se quedan: hoja FINAL de efectos, promesas visuales, `revisar-antes-de-render` y
`revisar-master` (Whisper de las citas sobre la mezcla FINAL). Lo que se gana es que corran en PARALELO al render o en
subagentes, no que se salten.

## 6. Medidas por video (añadir una línea por video)

| Fecha | Video | Duración | Efectos | `fx` (solo audio) | `video` | `final`+`verificar` | Notas |
|---|---|---|---|---|---|---|---|
| 3-dic-2026 | wow_bandas_9dic | 29 min | 248 | 70 s | 39 min (4 a la vez, 9 piezas a mano) | (midiendo) | 1.er intento sin límite de hilos: 26 min perdidos a ~9 cuadros/s; con `FAB_HILOS`: 4 tramos sanos 33 min, Overgear (435-580 s) partido en 4 piezas; otra sesión con OCR -j 4 y un render 3D a la vez |
